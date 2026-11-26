"""KMR1 — apakah kemiringan diingat? Pra-registrasi handoff/prereg_KMR1.json (sha256 f3b069d7).
Satu job = (keluarga, benih): tumbuhkan substrat, amati pada tangga N, hitung <r>(eps) dan J(eps)."""
import os, sys, json, time, ctypes, glob
import numpy as np, scipy.sparse as sp
# Variabel lingkungan OPENBLAS_NUM_THREADS diabaikan di sandbox ini (terukur: tetap 8 utas) => paksa 1 utas via API
try:
    _ob = glob.glob(os.path.join(os.path.dirname(np.__file__), "..", "..", "..", "libopenblasp-r0.3.33.dylib"))[0]
    ctypes.CDLL(_ob).openblas_set_num_threads(1)
except Exception as _e:
    print("peringatan: gagal set utas OpenBLAS", _e, flush=True)
from scipy.sparse.linalg import eigsh, splu
from scipy.sparse.csgraph import shortest_path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tifpy_generative as tg

NS = [250, 500, 1000, 2000, 4000]
EPS = [0.0, 0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28]
EPS_NEG = [-0.04, -0.32]
EMAX = 1.28
ES = {"prim": -(EMAX + 0.35), "far": -(EMAX + 3.0)}
OFF_U = np.array([0.200, 0.250, 0.2267]); OFF_D = np.array([0.240, 0.210, 0.2333])
NSEED = {"kun": 6, "ball": 12, "sphere": 12}


def spectral_grow(N_final, k_att=4, d_embed=4, reembed_every=150, seed=0):
    """Definisi arsip sesi (idx 15183) dengan DUA perubahan: (1) v0 eigsh tetap agar reproducible; (2) pengurutan-ulang
    vektor-eigen menurut nilai-eigen (argsort). Perubahan (2) semula tak dinyatakan; cek_urutan_eigsh.py menunjukkan eigsh
    sudah menaik di 270/270 pemanggilan (10 benih), jadi (2) identitas pada semua run KMR1."""
    rng = np.random.default_rng(seed); n0 = k_att + 2
    A = sp.lil_matrix((N_final, N_final))
    for i in range(n0):
        for j in range(i + 1, n0): A[i, j] = 1; A[j, i] = 1
    def embed(n):
        Ac = A[:n, :n].tocsr(); deg = np.asarray(Ac.sum(1)).ravel(); deg[deg == 0] = 1
        Dm = sp.diags(1 / np.sqrt(deg)); L = sp.identity(n) - Dm @ Ac @ Dm
        k = min(d_embed + 1, n - 2)
        v0 = np.random.default_rng(12345).standard_normal(n)
        w, v = eigsh(L, k=k, sigma=-1e-6, which='LM', v0=v0)
        o = np.argsort(w); v = v[:, o]
        out = np.zeros((n, d_embed)); got = v[:, 1:]; out[:, :got.shape[1]] = got; return out
    pos = np.zeros((N_final, d_embed)); pos[:n0] = embed(n0)
    degc = np.zeros(N_final, dtype=int)
    for i in range(n0): degc[i] = n0 - 1
    for i in range(n0, N_final):
        if (i - n0) % reembed_every == 0 and i > n0: pos[:i] = embed(i)
        front = np.argsort(degc[:i])[:max(3, i // 50)]
        anch = front[rng.integers(len(front))]
        pnew = pos[anch] + rng.standard_normal(d_embed) * 0.05
        d2 = ((pos[:i] - pnew) ** 2).sum(1); nbr = np.argsort(d2)[:k_att]
        for j in nbr:
            A[i, j] = 1; A[j, i] = 1; degc[i] += 1; degc[j] += 1
        pos[i] = pnew
    return A.tocsr()


def graphs(fam, seed):
    if fam == "kun":
        Abig = spectral_grow(max(NS), seed=seed)
        return {N: Abig[:N, :N].tocsr() for N in NS}
    if fam == "ball":
        Abig = tg.intrinsic_ball_3d(11, seed=seed).tocsr()
        return {N: Abig[:N, :N].tocsr() for N in NS}
    if fam == "sphere":
        return {N: tg.degree_bounded_sphere(N, seed=seed).adjacency().tocsr() for N in NS}
    raise ValueError(fam)


def pick_wells(A, nseed):
    n = A.shape[0]; deg = np.asarray(A.sum(1)).ravel()
    D = shortest_path(A, unweighted=True, directed=False)
    cand = [x for x in range(nseed, n) if deg[x] >= 3]
    for a in cand:
        bs = [x for x in cand if x > a and D[a, x] == 2]
        for b in bs:
            cs = [x for x in cand if x > b and D[a, x] == 2 and D[b, x] == 2]
            if cs: return [a, b, cs[0]]
    raise RuntimeError("tak ada tripel sumur")


def ops(A):
    A = A.tocsr(); deg = np.asarray(A.sum(1)).ravel()
    Dm = sp.diags(1 / np.sqrt(deg)); N = A.shape[0]
    L = (sp.identity(N) - Dm @ A @ Dm).tocsr()
    K = (sp.triu(A, 1) - sp.tril(A, -1)).tocsr()          # +1 bila i (indeks kecil = lebih tua) ke j
    Kn = (Dm @ K @ Dm).tocsr()
    return L, Kn, deg


def r_stat(w):
    w = np.sort(w); N = len(w); w = w[int(0.1 * N):int(0.9 * N)]
    s = np.diff(w); a = s[:-1]; b = s[1:]; mx = np.maximum(a, b); mn = np.minimum(a, b)
    ok = mx > 0
    return float(np.mean(mn[ok] / mx[ok]))


def J_of(Mu, Md):
    _, Uu = np.linalg.eigh(Mu); _, Ud = np.linalg.eigh(Md)
    V = Uu.conj().T @ Ud
    return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))


def schur_sigma(H, S, E):
    N = H.shape[0]; mask = np.ones(N, bool); mask[S] = False; B = np.where(mask)[0]
    HBB = H[B][:, B]; HSB = H[S][:, B]; HBS = H[B][:, S]
    lu = splu((HBB - E * sp.identity(len(B), format='csr')).tocsc())
    X = lu.solve(np.asarray(HBS.toarray(), dtype=complex))
    return HSB @ X, H[S][:, S].toarray()


def J_for(H, S, E, offu, offd):
    Sig, HSS = schur_sigma(H, S, E)
    Mu = HSS.copy(); Md = HSS.copy()
    np.fill_diagonal(Mu, E - offu); np.fill_diagonal(Md, E - offd)
    return J_of(Mu - Sig, Md - Sig)


def diag_wells(A, W):
    A = A.tocsr(); deg = np.asarray(A.sum(1)).ravel()
    D = shortest_path(A, unweighted=True, directed=False, indices=W)
    nb = [set(A.indices[A.indptr[x]:A.indptr[x + 1]]) for x in W]
    pairs = []
    for i in range(3):
        for j in range(i + 1, 3):
            x, y = W[i], W[j]; cn = nb[i] & nb[j]
            pairs.append(dict(d=float(D[i, y]), n_common=len(cn), older=sum(1 for s in cn if s < x),
                              between=sum(1 for s in cn if x < s < y), younger=sum(1 for s in cn if s > y)))
    return dict(deg=[float(deg[x]) for x in W], pairs=pairs)


def job(fam, seed, outdir):
    t0 = time.time(); G = graphs(fam, seed)
    W = pick_wells(G[250], NSEED[fam]); res = dict(fam=fam, seed=seed, wells=W, N={})
    part = os.path.join(outdir, f"{fam}_{seed}.part.json")
    if os.path.exists(part):
        old = json.load(open(part))
        assert old["wells"] == W, (old["wells"], W)          # pertumbuhan deterministik: sumur harus sama
        res = old
    for N in NS:
        if str(N) in res["N"]: continue
        A = G[N]; L, Kn, deg = ops(A)
        rec = dict(n_comp=int(sp.csgraph.connected_components(A)[0]), deg_max=float(deg.max()),
                   deg_mean=float(deg.mean()), r={}, J={k: {} for k in ES}, diag=diag_wells(A, W))
        Ld = L.toarray(); Kd = Kn.toarray()
        for e in EPS:
            w = np.linalg.eigvalsh(Ld + 1j * e * Kd); rec["r"][str(e)] = r_stat(w)
            if e == 0.16 and N <= 1000:
                w2 = np.linalg.eigvalsh(Ld - 1j * e * Kd); rec["K4"] = float(np.max(np.abs(np.sort(w) - np.sort(w2))))
        del Ld, Kd
        for k, E in ES.items():
            for e in EPS + EPS_NEG:
                H = (L + 1j * e * Kn).tocsr()
                rec["J"][k][str(e)] = J_for(H, W, E, OFF_U, OFF_D)
        H = (L + 1j * 0.16 * Kn).tocsr()
        rec["J2"] = J_for(H, W[:2], ES["prim"], OFF_U[:2], OFF_D[:2])
        res["N"][str(N)] = rec
        json.dump(res, open(part + ".tmp", "w"), indent=1); os.replace(part + ".tmp", part)
        print(f"[{fam} s{seed}] N={N} selesai {time.time() - t0:.0f}s", flush=True)
    json.dump(res, open(os.path.join(outdir, f"{fam}_{seed}.json"), "w"), indent=1)
    if os.path.exists(part): os.remove(part)
    return f"{fam}_{seed}", time.time() - t0


if __name__ == "__main__":
    # mode potongan: python3 run_kmr1.py <k> <n>  -> kerjakan job ke-i dengan i % n == k (multiprocessing diblokir sandbox)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(outdir, exist_ok=True)
    k, n = int(sys.argv[1]), int(sys.argv[2])
    jobs = [(f, s) for s in range(1, 11) for f in ["kun", "ball", "sphere"]]
    for i, (f, s) in enumerate(jobs):
        if i % n != k or os.path.exists(os.path.join(outdir, f"{f}_{s}.json")): continue
        try:
            nm, dt = job(f, s, outdir); print("SELESAI", nm, f"{dt:.0f}s", flush=True)
        except Exception as exc:
            import traceback; print("GAGAL", f, s, repr(exc), traceback.format_exc(), flush=True)
