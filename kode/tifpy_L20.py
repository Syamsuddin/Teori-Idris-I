"""
tifpy_L20.py — Modul-inti mandiri uji dimensi-spektral CDT-4D (Teori Idris / PSI-SIG).
=====================================================================================
Berisi SEMUA yang diperlukan untuk mereproduksi uji-L=20 di Jupyter, tanpa
ketergantungan eksternal selain numpy + scipy.

Isi (dari basis-kode tifpy asli, disatukan):
  1. GENERATIF   : spatial_3torus, cdt_stack_4d_slice  (kisi-Kuhn 4-torus)
  2. MESH        : PentMeshInt                          (mesh CDT hemat-RAM, 3 gerak-Pachner)
  3. MONTE-CARLO : mc_production, sandwich_cv           (evolusi CDT foliasi)
  4. SPEKTRAL    : kpm_heat_trace, ds_plateau_kpm, d_heat_kpm  (penggaris-dimensi KPM)
  5. PENGUKUR    : measure, adjacency_from_pents         (dua-estimator d_s)

Operator: L_sym = I - D^{-1/2} A D^{-1/2}  (spektrum [0,2], jejak=N, <lambda>=1).
Estimator d_s dari heat-trace K(t)=Tr exp(-t L_sym): d_s = -2 d ln K / d ln t (plateau).

Dipakai oleh notebook uji_L20.ipynb. Lisensi: riset-internal Teori Idris.
"""
import numpy as np
import scipy.sparse as sp
from itertools import combinations as _comb, permutations as _pm
from collections import defaultdict

# =====================================================================
# 1. GENERATIF — kisi-Kuhn 4-torus (T^3 x S^1), REGULER, isotropik, T=N^{1/4}
# =====================================================================
def spatial_3torus(L):
    """Lembar-ruang 3-torus triangulasi Kuhn-Freudenthal atas Z^3 (6 tet/kubus).
    REGULER, TERENTANG, TANPA hub (diameter~L). -> (nv=L^3, tets)."""
    def vid(x, y, z): return ((x % L) * L + (y % L)) * L + (z % L)
    E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; tets = []
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for perm in _pm(range(3)):
                    p = [x, y, z]; vs = [vid(*p)]
                    for d in perm:
                        p = [p[0] + E[d][0], p[1] + E[d][1], p[2] + E[d][2]]; vs.append(vid(*p))
                    t = tuple(sorted(set(vs)))
                    if len(t) == 4: tets.append(t)
    return L ** 3, tets


def cdt_stack_4d_slice(nvb, stets, T, periodic=True):
    """Stack lembar-3 (nvb, stets) T kali + sandwich pentachora (tangga-urutan-vertex).
    Dgn spatial_3torus & T=L => 4-torus KUBIK, isotropik. -> (N, tvec, pents)."""
    def vid(t, i): return (t % T) * nvb + i
    tvec = np.array([t for t in range(T) for _ in range(nvb)])
    pents = []; Ts = T if periodic else T - 1
    for t in range(Ts):
        for (i, j, k, l) in stets:
            b = [vid(t, x) for x in (i, j, k, l)]; p = [vid(t + 1, x) for x in (i, j, k, l)]
            pents += [frozenset(b[:m + 1] + p[m:]) for m in range(4)]
    return nvb * T, tvec, pents


# =====================================================================
# 2. MESH — PentMeshInt: mesh CDT-4D tuple-key + list-value (hemat-RAM ~3.8x)
# =====================================================================
def _key(vs):
    return tuple(sorted(int(v) for v in vs))

def _ladd(d, k, pk): d[k].append(pk)

def _lrem(d, k, pk):
    lst = d[k]; lst.remove(pk)
    if not lst: del d[k]


class PentMeshInt:
    """Mesh pentachora dgn indeks turunan (t2p/tri2p/e2p). Tiga gerak-Pachner CDT-4D
    (2-4, 4-2, 3-3) mengawetkan cacah-vertex & sifat-manifold (tiap-tet dibagi 2 pent)."""
    def __init__(self, nv, pents_iter, B=None):
        self.nv = int(nv)
        self.pents = set()
        self.t2p = defaultdict(list); self.tri2p = defaultdict(list); self.e2p = defaultdict(list)
        for p in pents_iter:
            self._add(_key(p))

    def _add(self, pk):
        self.pents.add(pk)
        for c in _comb(pk, 4): _ladd(self.t2p, c, pk)
        for c in _comb(pk, 3): _ladd(self.tri2p, c, pk)
        for c in _comb(pk, 2): _ladd(self.e2p, c, pk)

    def _rem(self, pk):
        self.pents.discard(pk)
        for c in _comb(pk, 4): _lrem(self.t2p, c, pk)
        for c in _comb(pk, 3): _lrem(self.tri2p, c, pk)
        for c in _comb(pk, 2): _lrem(self.e2p, c, pk)

    def move_2_4(self, tet):
        ps = list(self.t2p.get(tet, ()))
        if len(ps) != 2: return False
        tetset = set(tet)
        e = next(iter(set(ps[0]) - tetset)); f = next(iter(set(ps[1]) - tetset))
        if e == f or _key((e, f)) in self.e2p: return False
        tetv = sorted(tetset)
        new = [_key((*tri, e, f)) for tri in _comb(tetv, 3)]
        if len(set(new)) < 4 or any(t in self.pents for t in new): return False
        self._rem(ps[0]); self._rem(ps[1])
        for t in new: self._add(t)
        return True

    def move_4_2(self, edge):
        ps = list(self.e2p.get(edge, ()))
        if len(ps) != 4: return False
        e, f = edge; edgeset = {e, f}; outer = set()
        for p in ps: outer |= (set(p) - edgeset)
        if len(outer) != 4: return False
        tet = sorted(outer); tetk = tuple(tet)
        expect = {_key((*tri, e, f)) for tri in _comb(tet, 3)}
        if set(ps) != expect or tetk in self.t2p: return False
        new = [_key((*tet, e)), _key((*tet, f))]
        if any(t in self.pents for t in new): return False
        for p in list(ps): self._rem(p)
        for t in new: self._add(t)
        return True

    def move_3_3(self, tri):
        ps = list(self.tri2p.get(tri, ()))
        if len(ps) != 3: return False
        triset = set(tri); outer = set()
        for p in ps: outer |= (set(p) - triset)
        if len(outer) != 3: return False
        a, b, c = tuple(triset); d, e, f = tuple(outer)
        expect = {_key((a, b, c, e, f)), _key((a, b, c, d, f)), _key((a, b, c, d, e))}
        if set(ps) != expect: return False
        if _key(outer) in self.tri2p: return False
        new = [_key((d, e, f, b, c)), _key((d, e, f, a, c)), _key((d, e, f, a, b))]
        if any(t in self.pents for t in new): return False
        for p in list(ps): self._rem(p)
        for t in new: self._add(t)
        return True

    def apex2_4(self, tet):
        ps = self.t2p.get(tet)
        if ps is None or len(ps) != 2: return None
        tetset = set(tet)
        e = next(iter(set(ps[0]) - tetset)); f = next(iter(set(ps[1]) - tetset))
        return (int(e), int(f))

    def outer3_3(self, tri):
        ps = self.tri2p.get(tri)
        if ps is None or len(ps) != 3: return None
        triset = set(tri); outer = set()
        for p in ps: outer |= (set(p) - triset)
        if len(outer) != 3: return None
        return set(int(x) for x in outer)

    def adjacency(self):
        r = []; c = []
        for (u, v) in self.e2p:
            r += [u, v]; c += [v, u]
        return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(self.nv, self.nv)) > 0).astype(float)

    def manifold_ok(self):
        return all(len(ps) == 2 for ps in self.t2p.values())


# =====================================================================
# 3. MONTE-CARLO — evolusi CDT foliasi (gerak-Pachner 2-4/4-2/3-3)
# =====================================================================
def tdist(a, b, T):
    d = abs(int(a) - int(b)) % T
    return min(d, T - d)


def mc_production(M, tvec, T, iters, foliate=True, seed=0, refresh_frac=8):
    """Engine MC CDT-4D. Foliasi: hanya gerak yg menjaga lapse-temporal<=1 (kausal).
    Kembalikan (accept_rate, foliate_reject)."""
    rng = np.random.default_rng(seed)
    acc = 0; fr = 0; tets = edges = tris = None
    refresh = max(256, len(M.pents) // refresh_frac)
    for it in range(iters):
        if it % refresh == 0:
            tets = list(M.t2p.keys())
            edges = [e for e, ps in M.e2p.items() if len(ps) == 4]
            tris = [t for t, ps in M.tri2p.items() if len(ps) == 3]
        u = rng.random()
        if u < 0.34:
            if not tets: continue
            tet = tets[rng.integers(len(tets))]
            ef = M.apex2_4(tet)
            if ef is None: continue
            e, f = ef
            if foliate and tdist(tvec[e], tvec[f], T) > 1: fr += 1; continue
            if M.move_2_4(tet): acc += 1
        elif u < 0.67:
            if not edges: continue
            if M.move_4_2(edges[rng.integers(len(edges))]): acc += 1
        else:
            if not tris: continue
            tri = tris[rng.integers(len(tris))]
            outer = M.outer3_3(tri)
            if outer is None: continue
            if foliate and max(tdist(tvec[a], tvec[b], T) for a, b in _comb(sorted(outer), 2)) > 1:
                fr += 1; continue
            if M.move_3_3(tri): acc += 1
    return acc / max(iters, 1), fr


def sandwich_cv(M, tvec, T):
    """Koefisien-variasi volume-per-lapis-waktu (0=foliasi-seragam sempurna)."""
    vol = np.zeros(T)
    for p in M.pents:
        labs = sorted(set(int(x) for x in tvec[list(p)]))
        vol[T - 1 if labs == [0, T - 1] else labs[0]] += 1
    return float(vol.std() / vol.mean())


# =====================================================================
# 4. SPEKTRAL — penggaris-dimensi KPM (skalabel, tanpa eigendekomposisi)
# =====================================================================
def _Lsym_M(A):
    """Operator M = -D^{-1/2} A D^{-1/2} (spektrum [-1,1]); L_sym = I + M."""
    A = sp.csr_matrix(A.astype(float)); A.data[:] = 1.0
    deg = np.asarray(A.sum(1)).ravel(); deg[deg == 0] = 1.0
    D = sp.diags(1.0 / np.sqrt(deg))
    return (-(D @ A @ D)).tocsr()


def kpm_heat_trace(A, tvals, n_probe=64, seed=1):
    """K(t)=Tr e^{-t L_sym} via Chebyshev(M)+Hutchinson. SKALABEL: hanya M@v.
    Tervalidasi vs spektrum Kuhn eksak: galat rel <1% dgn n_probe=64."""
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


def ds_plateau_kpm(A, tt, n_probe=96, seed=1, smooth=7):
    """Estimator-RUN d_s: plateau paling-datar dari d_s(t)=-2 dlnK/dlnt (KPM)."""
    K = np.maximum(kpm_heat_trace(A, tt, n_probe=n_probe, seed=seed), 1e-12)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    dsm = np.convolve(ds, np.ones(smooth) / smooth, mode='same')
    lnt = np.log(tt); slope = np.abs(np.gradient(dsm, lnt))
    W = max(smooth, len(tt) // 8); ok = np.where((dsm > 1.5) & (tt > 2 * tt.min()))[0]
    if len(ok) < W:
        return (float(np.median(dsm[ok])) if len(ok) else float('nan'))
    best = None
    for s in range(ok[0], ok[-1] - W):
        r = slope[s:s + W].mean()
        if best is None or r < best[1]:
            best = (float(np.median(dsm[s:s + W])), r)
    return best[0]


def d_heat_kpm(A, n_probe=64, seed=1, npts=400):
    """Estimator-ROBUST d_s (probe-tinggi): plateau bebas-jendela via KPM."""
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


# =====================================================================
# 5. PENGUKUR — dua-estimator d_s dari daftar-pentachora
# =====================================================================
def adjacency_from_pents(N, pents):
    """Adjacency sparse dari daftar pentachora (edge = pasangan-vertex dalam pent)."""
    r = []; c = []
    for p in pents:
        vs = list(p)
        for u, v in _comb(vs, 2):
            r.append(u); c.append(v); r.append(v); c.append(u)
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    A.data[:] = 1.0
    return (A > 0).astype(float)


def measure(A, tt):
    """Dua estimator: (run) ds_plateau_kpm n_probe=96 + (robust) d_heat_kpm n_probe=192."""
    import time
    t0 = time.time()
    ds_run = ds_plateau_kpm(A, tt, n_probe=96, seed=1)
    ds_hi = d_heat_kpm(A, n_probe=192, seed=1, npts=400)
    return dict(ds_run=float(ds_run), ds_hi=float(ds_hi), sec=time.time() - t0)
