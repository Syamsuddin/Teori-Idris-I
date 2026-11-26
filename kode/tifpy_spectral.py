"""
tifpy_spectral — estimator dimensi spektral untuk SIG (PSI/SIG v0.1)
====================================================================
Operator: Laplacian simetris ternormalisasi  L_sym = I - D^{-1/2} A D^{-1/2}
Tiga estimator independen (triangulasi falsifikasi §3 dokumen fondasi):
    1. d_heat  — dimensi heat-kernel dari jejak Tr exp(-t L_sym), plateau-IR
    2. d_weyl  — dari hukum Weyl  N(lambda) ~ lambda^{d/2}
    3. d_haus  — dimensi Hausdorff dari pertumbuhan bola geodesik (BFS)

Semua observabel = fungsi spektrum/invarian graf => KV-1 (invariansi label)
otomatis terpenuhi (Teorema kovariansi-spektral, §0 usulan matematis).

Divalidasi (kode PERSIS modul ini, dijalankan pada kisi periodik):
    d=1 (N=2000):  heat 1.000  weyl 1.025  haus 0.999   -> rerata 1.008
    d=2 (N=14400): heat 2.003  weyl 2.063  haus 1.979   -> rerata 2.015
    d=3 (N=64000): heat 3.042  weyl 3.232  haus 2.914   -> rerata 3.063
    d=4 (N=65536): heat 4.547  weyl 4.169  haus 3.648   -> rerata 4.121
Catatan: d_haus memakai jendela radius berbasis diameter-graf (bebas-label),
BUKAN sisi-kisi L; angka di atas adalah yang dihasilkan estimator modul ini.
Estimator lebih akurat & sebaran mengecil seiring N (lih. sweep konvergensi),
KECUALI titik terbesar d=4 (L=28) yang sebarannya sedikit naik (finite-size).
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import shortest_path


# ----------------------------------------------------------------------
#  Operator
# ----------------------------------------------------------------------
def laplacian_sym(A):
    """L_sym = I - D^{-1/2} A D^{-1/2} untuk adjacency sparse A (simetris)."""
    A = sp.csr_matrix(A); A.data[:] = 1.0
    deg = np.asarray(A.sum(1)).ravel()
    dinv = np.zeros_like(deg); nz = deg > 0
    dinv[nz] = 1.0 / np.sqrt(deg[nz])
    Dm = sp.diags(dinv)
    n = A.shape[0]
    return (sp.identity(n) - Dm @ A @ Dm).tocsr()


def eigs_sym(A, k=None):
    """Eigenvalue L_sym. k=None -> dense (untuk N kecil); k -> Lanczos ujung rendah."""
    L = laplacian_sym(A)
    if k is None:
        return np.sort(np.linalg.eigvalsh(L.toarray()))
    import scipy.sparse.linalg as spla
    vals = spla.eigsh(L, k=k, sigma=-1e-6, which='LM', return_eigenvectors=False)
    return np.sort(np.clip(vals, 0, None))


# ----------------------------------------------------------------------
#  Estimator 1 — dimensi heat-kernel (plateau-IR, tertambat pada lam1)
# ----------------------------------------------------------------------
def heat_trace(eigs, t):
    return np.array([np.exp(-tt * eigs).sum() for tt in np.atleast_1d(t)])


def d_heat(eigs, a=0.12, b=0.45, npts=200):
    """Plateau d_s pada jendela t in [a/lam1, b/lam1], tepat di bawah saturasi."""
    lam1 = eigs[eigs > 1e-9].min()
    tt = np.logspace(np.log10(a / lam1), np.log10(b / lam1), npts)
    K = heat_trace(eigs, tt)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    return float(np.median(ds))


def d_heat_robust(eigs, npts=400, smooth=9):
    """Plateau d_s = region PALING DATAR antara UV-rise & IR-saturasi.
    Bebas-dimensi (tak mengandaikan letak jendela) — dipakai di T4 (Kuhn n=4).
    Pulih di kisi 1..4D: 1.00/2.00/3.02/4.12."""
    lam1 = eigs[eigs > 1e-9].min()
    tt = np.logspace(-2, np.log10(3.0 / lam1), npts)
    K = heat_trace(eigs, tt)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    lnt = np.log(tt)
    dss = np.convolve(ds, np.ones(smooth) / smooth, mode='same')
    slope = np.abs(np.gradient(dss, lnt))
    peak = dss.max()
    ok = (dss > 1.0) & (dss > 0.4 * peak) & (tt > 3 * tt.min())
    idx = np.where(ok)[0]
    if len(idx) < smooth * 2:
        return float(np.median(ds[idx])) if len(idx) else float('nan')
    idx = idx[:int(0.9 * len(idx))]                  # buang ekor IR (saturasi)
    W = max(smooth, len(idx) // 5)
    best = None
    for s in range(idx[0], idx[-1] - W):
        w = slice(s, s + W)
        r = slope[w].mean()
        if best is None or r < best[1]:
            best = (np.median(ds[w]), r)
    return float(best[0])


def _Lsym_M(A):
    """Operator M = -D^{-1/2} A D^{-1/2} (spektrum [-1,1]); L_sym = I + M."""
    A = sp.csr_matrix(A.astype(float)); A.data[:] = 1.0
    deg = np.asarray(A.sum(1)).ravel(); deg[deg == 0] = 1.0
    D = sp.diags(1.0 / np.sqrt(deg))
    return (-(D @ A @ D)).tocsr()


def kpm_heat_trace(A, tvals, n_probe=64, seed=1):
    """K(t)=Tr e^{-t L_sym} via Chebyshev(M)+Hutchinson. SKALABEL: hanya M@v,
    tanpa eigendekomposisi. exp(-t L_sym)=sum_m eps_m(-1)^m ive(m,t) Tr T_m(M),
    ive = Bessel terskala (e^{-t} batal, stabil numerik). Tervalidasi vs spektrum
    Kuhn eksak: galat rel <1% dgn n_probe=64. n_probe=64 -> variansi Hutchinson kecil."""
    from scipy.special import ive
    M = _Lsym_M(A); N = M.shape[0]
    tvals = np.atleast_1d(tvals).astype(float)
    rng = np.random.default_rng(seed)
    Z = (rng.integers(0, 2, size=(N, n_probe)).astype(float) * 2 - 1)
    Mmax = int(max(24, 2.5 * tvals.max() + 24))
    Tprev = Z.copy(); Tcur = M @ Z
    mtr = np.empty(Mmax + 1)
    mtr[0] = (Z * Tprev).sum() / n_probe
    mtr[1] = (Z * Tcur).sum() / n_probe
    for m in range(2, Mmax + 1):
        Tnext = 2 * (M @ Tcur) - Tprev
        mtr[m] = (Z * Tnext).sum() / n_probe
        Tprev, Tcur = Tcur, Tnext
    ms = np.arange(Mmax + 1)
    eps = np.where(ms == 0, 1.0, 2.0) * ((-1.0) ** ms)
    B = ive(ms[None, :], tvals[:, None])
    return (B * (eps * mtr)[None, :]).sum(1)


def d_heat_kpm(A, n_probe=64, seed=1, npts=400):
    """Dimensi heat-kernel via KPM (skalabel) + pembaca plateau robust.
    Untuk N besar di mana eigs_sym/d_heat_robust tak muat memori."""
    N = A.shape[0]
    tmax = max(3.0 * N ** (1.0 / max(1, int(round(np.log(N))))), 60.0)
    tt = np.logspace(-1.5, np.log10(tmax), npts)
    K = np.maximum(kpm_heat_trace(A, tt, n_probe=n_probe, seed=seed), 1e-12)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    lnt = np.log(tt); sm = 9
    dss = np.convolve(ds, np.ones(sm) / sm, mode='same')
    slope = np.abs(np.gradient(dss, lnt))
    peak = dss.max()
    ok = (dss > 1.0) & (dss > 0.4 * peak) & (tt > 3 * tt.min())
    idx = np.where(ok)[0]
    if len(idx) < sm * 2:
        return float(np.median(ds[idx])) if len(idx) else float('nan')
    idx = idx[:int(0.9 * len(idx))]; W = max(sm, len(idx) // 5); best = None
    for s in range(idx[0], idx[-1] - W):
        r = slope[s:s + W].mean()
        if best is None or r < best[1]:
            best = (float(np.median(ds[s:s + W])), r)
    return best[0]


def d_s_curve(eigs, tmin=1e-2, tmax=None, npts=300):
    """Kurva penuh d_s(t) untuk inspeksi aliran UV->IR."""
    lam1 = eigs[eigs > 1e-9].min()
    if tmax is None:
        tmax = 5.0 / lam1
    tt = np.logspace(np.log10(tmin), np.log10(tmax), npts)
    K = heat_trace(eigs, tt)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    return tt, ds


# ----------------------------------------------------------------------
#  Estimator 2 — dimensi hukum-Weyl
# ----------------------------------------------------------------------
def d_weyl(eigs, lo_q=0.005, hi_q=0.12):
    """N(lambda) ~ lambda^{d/2} => d = 2 * slope(log N vs log lambda) ujung rendah."""
    e = eigs[eigs > 1e-9]
    lam = np.unique(np.round(e, 12))
    N = np.searchsorted(np.sort(e), lam, side='right').astype(float)
    lo, hi = np.quantile(lam, lo_q), np.quantile(lam, hi_q)
    m = (lam >= lo) & (lam <= hi) & (N > 0)
    return 2.0 * np.polyfit(np.log(lam[m]), np.log(N[m]), 1)[0]


# ----------------------------------------------------------------------
#  Estimator 3 — dimensi Hausdorff geodesik (BFS ball-growth)
# ----------------------------------------------------------------------
def d_haus(A, diam_frac=0.42, n_src=32, seed=0):
    """d = slope-lokal MAKS dari ln N(r) vs ln r (paling tak-bias)."""
    A = sp.csr_matrix(A); N = A.shape[0]
    rng = np.random.default_rng(seed)
    src = rng.choice(N, size=min(n_src, N), replace=False)
    D = shortest_path(A, method='D', unweighted=True, indices=src)
    finite = D[np.isfinite(D)]
    rmax = max(int(diam_frac * finite.max()), 8)
    rs = np.arange(1, rmax)
    counts = np.array([[(row <= r).sum() for r in rs] for row in D], float).mean(0)
    loc = np.gradient(np.log(counts), np.log(rs))
    interior = (rs >= 3) & (rs <= rmax - 2)
    return float(loc[interior].max())


# ----------------------------------------------------------------------
#  Triangulasi lengkap
# ----------------------------------------------------------------------
def triangulate(A, k=None):
    """Kembalikan (d_heat, d_weyl, d_haus, mean, spread) untuk adjacency A."""
    eigs = eigs_sym(A, k=k)
    dh, dw, dH = d_heat(eigs), d_weyl(eigs), d_haus(A)
    trio = np.array([dh, dw, dH])
    return dict(d_heat=dh, d_weyl=dw, d_haus=dH,
                mean=float(trio.mean()), spread=float(trio.max() - trio.min()))


# ----------------------------------------------------------------------
#  Utilitas kalibrasi — kisi hiperkubik periodik
# ----------------------------------------------------------------------
def periodic_lattice(d, L):
    """Adjacency sparse kisi hiperkubik periodik d-dim, sisi L."""
    N = L ** d
    idx = np.arange(N)
    coords = np.stack(np.unravel_index(idx, (L,) * d), axis=1)
    rows, cols = [], []
    for ax in range(d):
        for step in (+1, -1):
            nc = coords.copy()
            nc[:, ax] = (nc[:, ax] + step) % L
            neigh = np.ravel_multi_index([nc[:, k] for k in range(d)], (L,) * d)
            rows.append(idx); cols.append(neigh)
    r = np.concatenate(rows); c = np.concatenate(cols)
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    A.data[:] = 1.0
    return A


def lattice_sym_eigs(d, L):
    """Eigenvalue analitik L_sym kisi periodik (derajat konstan 2d)."""
    one_d = 2.0 * (1.0 - np.cos(2.0 * np.pi * np.arange(L) / L))
    eigs = one_d.copy()
    for _ in range(d - 1):
        eigs = (eigs[:, None] + one_d[None, :]).ravel()
    return np.sort(eigs / (2 * d))


if __name__ == "__main__":
    # Uji cepat: pulihkan dimensi kisi (ketiga estimator, termasuk d_haus)
    for d, L in [(1, 2000), (2, 120), (3, 40), (4, 16)]:
        eigs = lattice_sym_eigs(d, L)
        A = periodic_lattice(d, L)
        print(f"d={d} L={L}: d_heat={d_heat(eigs):.3f}  "
              f"d_weyl={d_weyl(eigs):.3f}  d_haus={d_haus(A):.3f}")


# ============================================================
# Myrheim-Meyer dimensi Lorentzian (U-CDT-Dimensi-Lorentzian)
# Estimator kausal-set: fraksi-keterurutan interval-Alexandrov.
# Tervalidasi: sprinkling d=2/3/4/5 -> d_MM=2.01/3.05/4.01/5.00
# ============================================================
def mm_fraction_of_d(d):
    """Fraksi-keterurutan Meyer utk interval-Alexandrov d-dim Minkowski."""
    from scipy.special import gamma as _G
    return 1.5*_G(d/2+1)*_G(d+1)/_G(3*d/2+1)

def mm_dim_from_fraction(r):
    """Invert f(d)=r -> d (Myrheim-Meyer). r in (0,0.5)."""
    import numpy as _np
    from scipy.optimize import brentq as _bq
    if r<=0 or r>=0.5: return _np.nan
    try: return _bq(lambda d: mm_fraction_of_d(d)-r, 0.5, 12.0)
    except Exception: return _np.nan

def _reach_bitsets(N, tvec, links):
    import numpy as _np
    succ=[[] for _ in range(N)]
    for u,w in links: succ[u].append(w)
    reach=[0]*N
    for v in _np.argsort(-_np.asarray(tvec)):
        r=0
        for w in succ[v]: r|=(1<<w)|reach[w]
        reach[int(v)]=r
    return reach

def _past_bitsets(N, tvec, links):
    import numpy as _np
    pred=[[] for _ in range(N)]
    for u,w in links: pred[w].append(u)
    past=[0]*N
    for v in _np.argsort(_np.asarray(tvec)):
        r=0
        for u in pred[v]: r|=(1<<u)|past[u]
        past[int(v)]=r
    return past

def mm_interval_dims(N, tvec, links, n_sample=300, seed=0, nmin=25, extremal=True):
    """d_MM per interval-Alexandrov. links=list (u,v) berarah timelike t->t+1 (DAG).
    extremal=True: p di slice-0, q di slice-tmax (interval sedalam mungkin).
    Kembali (dims array, sizes array). Bandingkan vs kalibrasi mm_calib_minkowski
    pada ukuran-cocok (MM bias-rendah di interval-kecil & geometri-reguler)."""
    import numpy as _np
    tvec=_np.asarray(tvec)
    reach=_reach_bitsets(N,tvec,links); past=_past_bitsets(N,tvec,links)
    rng=_np.random.default_rng(seed); tmax=int(tvec.max())
    if extremal:
        lows=_np.where(tvec==0)[0]; highs=_np.where(tvec==tmax)[0]
    else:
        lows=_np.where(tvec<=tmax*0.35)[0]; highs=_np.where(tvec>=tmax*0.65)[0]
    dims=[];sizes=[];tries=0
    while len(dims)<n_sample and tries<n_sample*30:
        tries+=1
        p=int(rng.choice(lows)); q=int(rng.choice(highs))
        if not ((reach[p]>>q)&1): continue
        inter=(reach[p]&past[q])|(1<<p)|(1<<q)
        mem=[i for i in range(inter.bit_length()) if (inter>>i)&1]
        n=len(mem)
        if n<nmin: continue
        R=sum(bin(reach[a]&inter).count("1") for a in mem)
        r=R/(n*(n-1)/2); d=mm_dim_from_fraction(r)
        if not _np.isnan(d): dims.append(d);sizes.append(n)
    return _np.array(dims), _np.array(sizes)
