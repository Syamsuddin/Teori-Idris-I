#!/usr/bin/env python3
"""ds_walk_sub.py — Estimator d_s produksi BARU untuk tifpy: exact lazy-walk
return probability + SUBTRAKSI DISTRIBUSI STASIONER (bebas KPM-broadening,
bebas artefak saturasi ukuran-hingga).

Dipakai untuk mengulang tangga-dinamik L=8/12/16/20 dengan bacaan bersih,
lalu FSS-fit d_inf_dyn. Tervalidasi-silang pada L=20:
  statik regular : 4.138 (prediksi FSS modelB mereka di N=160k: 4.153, selisih 0.015)
  dinamik  MC    : 4.277 (jendela plateau t_walk = [27, 54], slope 0.124)

Pemakaian:
  from ds_walk_sub import ds_walk_sub
  hasil = ds_walk_sub(A)                       # A: scipy.sparse adjacency (csr)
  print(hasil['ds_plateau'], hasil['window'])

Atau CLI:
  python3 ds_walk_sub.py path/ke/config.npz    # npz berisi 'pents' dan 'N'
"""
import sys
import time
import numpy as np
import scipy.sparse as sp


def adjacency_from_pents(N, pents):
    """Adjacency dari daftar pentachora — vektorisasi penuh, aman utk 4M+ pent."""
    from itertools import combinations
    pents = np.asarray(pents, dtype=np.int64)
    pairs = list(combinations(range(5), 2))
    u = np.concatenate([pents[:, i] for i, j in pairs])
    v = np.concatenate([pents[:, j] for i, j in pairs])
    lo = np.minimum(u, v); hi = np.maximum(u, v); del u, v
    code = np.unique(lo * N + hi); del lo, hi
    lo = (code // N).astype(np.int32); hi = (code % N).astype(np.int32); del code
    r = np.concatenate([lo, hi]); c = np.concatenate([hi, lo]); del lo, hi
    return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))


def ds_walk_sub(A, n_src=24, Tmax=1600, seed=11, t_min=25, sig_floor=3e-6, W=6):
    """d_s dari return-probability lazy-walk eksak dengan subtraksi stasioner.

    Kunci metode:
    1. Lazy walk Wt = (I + A D^-1)/2 — spektrum di [0,1], tak ada osilasi paritas.
    2. P0(t) dihitung EKSAK (sparse matvec per langkah, semua sumber sekaligus).
    3. Subtraksi pi(src) = deg(src)/sum(deg): menghapus saturasi 1/N secara
       EKSAK, sehingga jendela IR memanjang dan 'transit palsu menembus d=4'
       (artefak saturasi) tidak mungkin muncul.
    4. Plateau = jendela ber-|slope| minimum pada t >= t_min dan sinyal > floor.

    Return dict: ds_plateau, slope, window (t_lo,t_hi), t, ds(t), Psub per sumber.
    """
    N = A.shape[0]
    deg = np.asarray(A.sum(axis=1)).ravel()
    rng = np.random.default_rng(seed)
    Wt = 0.5 * (sp.identity(N, format='csr') + (A @ sp.diags(1.0 / deg)))
    pi = deg / deg.sum()
    srcs = rng.integers(0, N, size=n_src)
    Pm = np.zeros((N, n_src)); Pm[srcs, np.arange(n_src)] = 1.0
    tlog = np.unique(np.round(np.logspace(0, np.log10(Tmax), 64)).astype(int))
    P0 = np.zeros((len(tlog), n_src)); k = 0
    t0 = time.time()
    for t in range(1, Tmax + 1):
        Pm = Wt @ Pm
        if k < len(tlog) and t == tlog[k]:
            P0[k] = Pm[srcs, np.arange(n_src)]; k += 1
    Psub = P0 - pi[srcs][None, :]              # subtraksi stasioner EKSAK
    Pbar = np.maximum(Psub.mean(axis=1), 1e-16)
    lt = np.log(tlog.astype(float))
    ds = -2.0 * np.gradient(np.log(Pbar), lt)
    # plateau: jendela slope-min (kriteria identik run produksi lama, data bersih)
    sl = np.abs(np.gradient(ds, lt))
    mask = (tlog >= t_min) & (Pbar > sig_floor)
    idxs = np.where(mask)[0]
    best = None
    if len(idxs) > W:
        for s in range(idxs[0], idxs[-1] - W):
            r = sl[s:s + W].mean()
            if best is None or r < best[1]:
                best = (float(np.median(ds[s:s + W])), float(r),
                        int(tlog[s]), int(tlog[s + W]))
    return dict(ds_plateau=(best[0] if best else float('nan')),
                slope=(best[1] if best else float('nan')),
                window=(best[2], best[3]) if best else (None, None),
                t=tlog, ds=ds, Psub=Psub, srcs=srcs,
                sec=time.time() - t0, N=N, deg_mean=float(deg.mean()))


if __name__ == '__main__':
    z = np.load(sys.argv[1])
    A = adjacency_from_pents(int(z['N']), z['pents'])
    h = ds_walk_sub(A)
    print(f"N={h['N']}  deg_mean={h['deg_mean']:.2f}  [{h['sec']:.0f}s]")
    print(f"d_s(plateau) = {h['ds_plateau']:.3f}  slope={h['slope']:.3f}  "
          f"jendela t_walk={h['window']}")


# ---------------------------------------------------------------------------
# Gold standard opsional: Weyl-IR via Lanczos k~64 (k=300 TIDAK konvergen
# wajar di N=160k — kluster nilai-eigen rapat; k=64 realistis).
# ---------------------------------------------------------------------------
def ds_weyl_ir(A, k=64, n_fit=(8, 56), tol=1e-7):
    """d_s dari cacah-modus IR eksak: N(lam) ~ lam^{d/2} => d = 2 dlnN/dln lam.

    Hitung k modus terendah L_sym via largest-eig P = D^-1/2 A D^-1/2,
    fit slope log-log pada modus [n_fit[0], n_fit[1]] (buang modus-nol dan
    ekor-k yang belum konvergen). Return dict ds, lam, gap lam1.
    """
    from scipy.sparse.linalg import eigsh
    deg = np.asarray(A.sum(axis=1)).ravel()
    dm12 = sp.diags(1.0 / np.sqrt(deg))
    P = dm12 @ A @ dm12
    mu, _ = eigsh(P, k=k, which='LA', tol=tol, maxiter=20000,
                  return_eigenvectors=True)
    lam = np.sort(1.0 - mu)
    i0, i1 = n_fit
    x = np.log(lam[i0:i1])                    # lam ke-n (n>=1, skip zero-mode)
    y = np.log(np.arange(i0, i1) + 1.0)       # N(lam) kumulatif
    slope = np.polyfit(x, y, 1)[0]
    return dict(ds=float(2.0 * slope), lam=lam, lam1=float(lam[1]))
