#!/usr/bin/env python
"""static_ruler.py — penggaris-statik d_s untuk mengadu konfig-dinamik vs 4,035.

Dua pengukuran, estimator IDENTIK (isolasi 'geometri' over-read):
  (A) torus-4 Kuhn REGULAR (kisi-awal, TANPA MC) tangga L=8,12,16,20 → FSS-fit → d_inf
  (B) konfig-DINAMIK-tersimpan L=20 (dari ckpt npz pents) → d_s di N-sama

Estimator: ds_plateau_kpm (SAMA dg run dinamik) + d_heat_kpm modul (probe-tinggi, robust).
Spektral-saja: adjacency + KPM heat-trace, ~menit. Tak perlu mesh-index MC.
"""
import sys, os, json, time
import numpy as np
import scipy.sparse as sp

WS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WS)
import tifpy_generative as tg
import tifpy_spectral as ts


def adjacency_from_pents(N, pents):
    """Adjacency sparse dari daftar pentachora (edge = pasangan-vertex dalam pent)."""
    from itertools import combinations
    r = []; c = []
    for p in pents:
        vs = list(p)
        for u, v in combinations(vs, 2):
            r.append(u); c.append(v); r.append(v); c.append(u)
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    A.data[:] = 1.0
    return (A > 0).astype(float)


def ds_plateau_kpm(A, tt, n_probe=96, seed=1, smooth=7):
    """PERSIS estimator run dinamik (run_ucdt_meshint.ds_plateau_kpm)."""
    K = np.maximum(ts.kpm_heat_trace(A, tt, n_probe=n_probe, seed=seed), 1e-12)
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


def measure(A, tt):
    """Dua estimator: (run) ds_plateau_kpm + (modul robust probe-tinggi) d_heat_kpm."""
    t0 = time.time()
    ds_run = ds_plateau_kpm(A, tt, n_probe=96, seed=1)
    ds_hi = ts.d_heat_kpm(A, n_probe=192, seed=1, npts=400)
    return dict(ds_run=float(ds_run), ds_hi=float(ds_hi), sec=time.time() - t0)


def build_regular(L):
    """Torus-4 Kuhn REGULAR (kisi-awal L=... sebelum MC)."""
    nvb, stets = tg.spatial_3torus(L)
    N, tvec, pents = tg.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
    return N, pents


def main():
    tt = np.logspace(-1.0, 2.3, 120)  # SAMA dg run dinamik
    out = dict(regular={}, dynamic={})

    # (A) tangga statik REGULAR
    for L in [8, 12, 16, 20]:
        N, pents = build_regular(L)
        A = adjacency_from_pents(N, pents)
        m = measure(A, tt)
        out['regular'][L] = dict(N=N, N4=len(pents), **m)
        print(f"[regular] L={L:2d} N={N:6d}: ds_run={m['ds_run']:.3f} ds_hi={m['ds_hi']:.3f} ({m['sec']:.0f}s)", flush=True)
        del A, pents

    # (B) konfig DINAMIK tersimpan L=20 (ckpt npz)
    ck = os.path.join(WS, "handoff", "vps_mi_ckpt_L20_fol.npz")
    if os.path.exists(ck):
        z = np.load(ck); pents = z['pents']; N = int(z['N'])
        A = adjacency_from_pents(N, [tuple(p) for p in pents])
        m = measure(A, tt)
        out['dynamic'][20] = dict(N=N, N4=len(pents), snap_done=int(z['snap_done']), **m)
        print(f"[dynamic] L=20 N={N:6d} (snap {int(z['snap_done'])}/3): ds_run={m['ds_run']:.3f} ds_hi={m['ds_hi']:.3f}", flush=True)
    else:
        print("[dynamic] ckpt L20 tak-ada", flush=True)

    json.dump(out, open(os.path.join(WS, "handoff", "static_ruler.json"), 'w'), indent=1)
    print("saved handoff/static_ruler.json", flush=True)


if __name__ == '__main__':
    main()
