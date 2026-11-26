"""KMR1 — penyelesaian langkah N=4000 keluarga kun dengan penyelesai PADAT (LAPACK, multi-utas).
DEVIASI-IMPLEMENTASI yang dicatat: pra-registrasi menyebut Schur 'via splu'. Pada graf kecil-dunia, faktorisasi
splu mengisi hampir penuh dan memakan ~1,5 jam per job pada 1 utas. Penyelesai padat memberi solusi yang sama
(keduanya penyelesai langsung); kesetaraan diverifikasi pada N=2000 sebelum dipakai (lihat 'cek_setara')."""
import os, sys, json, time, ctypes, glob
import numpy as np, scipy.sparse as sp, scipy.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
NTH = int(os.environ.get("KMR1_THREADS", "8"))
_ob = glob.glob(os.path.join(os.path.dirname(np.__file__), "..", "..", "..", "libopenblasp-r0.3.33.dylib"))[0]
_lib = ctypes.CDLL(_ob)
import run_kmr1 as R                      # (modul ini menyetel 1 utas saat diimpor)
_lib.openblas_set_num_threads(NTH)        # lalu dinaikkan untuk penyelesai padat


def J_for_dense(Hd, S, E, offu, offd):
    N = Hd.shape[0]; mask = np.ones(N, bool); mask[S] = False; B = np.where(mask)[0]
    HBB = Hd[np.ix_(B, B)] - E * np.eye(len(B)); HSB = Hd[np.ix_(S, B)]; HBS = Hd[np.ix_(B, S)]
    X = sla.solve(HBB, HBS, assume_a="gen", check_finite=False)
    Sig = HSB @ X; HSS = Hd[np.ix_(S, S)].copy()
    Mu = HSS.copy(); Md = HSS.copy()
    np.fill_diagonal(Mu, E - offu); np.fill_diagonal(Md, E - offd)
    return R.J_of(Mu - Sig, Md - Sig)


def step_N(A, W, dense_J=True):
    L, Kn, deg = R.ops(A)
    rec = dict(n_comp=int(sp.csgraph.connected_components(A)[0]), deg_max=float(deg.max()),
               deg_mean=float(deg.mean()), r={}, J={k: {} for k in R.ES}, diag=R.diag_wells(A, W))
    Ld = L.toarray(); Kd = Kn.toarray()
    for e in R.EPS:
        w = np.linalg.eigvalsh(Ld + 1j * e * Kd); rec["r"][str(e)] = R.r_stat(w)
    for k, E in R.ES.items():
        for e in R.EPS + R.EPS_NEG:
            Hd = Ld + 1j * e * Kd
            rec["J"][k][str(e)] = J_for_dense(Hd, W, E, R.OFF_U, R.OFF_D) if dense_J else None
    Hd = Ld + 1j * 0.16 * Kd
    rec["J2"] = J_for_dense(Hd, W[:2], R.ES["prim"], R.OFF_U[:2], R.OFF_D[:2])
    return rec


def cek_setara(seed=5):
    """Bandingkan J padat vs J splu tersimpan pada N=2000 (realisasi kun benih 5)."""
    part = json.load(open(os.path.join(R.os.path.dirname(R.__file__), "out", f"kun_{seed}.part.json")))
    A = R.spectral_grow(4000, seed=seed).tocsr()[:2000, :2000].tocsr()      # persis konstruksi prefiks asli
    W = part["wells"]; L, Kn, deg = R.ops(A); Ld = L.toarray(); Kd = Kn.toarray()
    dev = 0.0; rows = []
    for k, E in R.ES.items():
        for e in [0.01, 0.16, 1.28, -0.32]:
            jd = J_for_dense(Ld + 1j * e * Kd, W, E, R.OFF_U, R.OFF_D); js = part["N"]["2000"]["J"][k][str(e)]
            rel = abs(jd - js) / max(abs(js), 1e-300); dev = max(dev, rel); rows.append((k, e, js, jd, rel))
    return dev, rows


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); outdir = os.path.join(here, "out")
    t0 = time.time()
    if os.environ.get("KMR1_CEK", "1") == "1":
        dev, rows = cek_setara(5)
        for r_ in rows: print("cek-setara", r_, flush=True)
        print(f"cek-setara: deviasi relatif maks padat vs splu (N=2000) = {dev:.2e} ({time.time()-t0:.0f}s)", flush=True)
        json.dump(dict(deviasi_maks=dev, rinci=rows), open(os.path.join(here, "cek_setara_padat.json"), "w"), indent=1, default=float)
        assert dev < 1e-8, "penyelesai padat TIDAK setara — hentikan"
    else:
        while not os.path.exists(os.path.join(here, "cek_setara_padat.json")): time.sleep(5)
        assert json.load(open(os.path.join(here, "cek_setara_padat.json")))["deviasi_maks"] < 1e-8, "cek gagal"
    seeds = [int(s) for s in sys.argv[1].split(",")] if len(sys.argv) > 1 else [5, 6, 7, 8, 9, 10]
    for s in seeds:
        fn = os.path.join(outdir, f"kun_{s}.json"); part = os.path.join(outdir, f"kun_{s}.part.json")
        if os.path.exists(fn): print("lewati", s); continue
        res = json.load(open(part)); t1 = time.time()
        A = R.spectral_grow(4000, seed=s).tocsr()
        W = R.pick_wells(A[:250, :250].tocsr(), R.NSEED["kun"]); assert W == res["wells"], (W, res["wells"])
        assert all(str(N) in res["N"] for N in [250, 500, 1000, 2000]), res["N"].keys()
        rec = step_N(A, W); rec["catatan_solver"] = "Schur via LAPACK padat (deviasi-implementasi tercatat)"
        res["N"]["4000"] = rec
        json.dump(res, open(fn, "w"), indent=1); os.remove(part)
        print(f"SELESAI kun_{s} N=4000 {time.time()-t1:.0f}s", flush=True)
