#!/usr/bin/env python
"""
run_ucdt_nbesar.py — U-CDT-Nbesar: uji-penentu #1 (ruang-waktu 4D) ke LEVEL-3.

Ensembel-CDT-4D KUBIK dinamik (lembar 3-torus Kuhn, T=L=N^{1/4}, TANPA hub),
A/B foliasi-vs-kontrol, di volume BESAR sampai ambang-baca-d_s=4 terkalibrasi
(N_vertex ~160k = L=20). Membaca dimensi-spektral via KPM heat-trace (matrix-free,
tahan-hub) + pembaca plateau-terdatar.

HIPOTESIS (falsifiabel): pada N di atas ambang-terkalibrasi, lengan FOLIASI membaca
d_s -> 4 sementara kontrol tidak. Jika d_s-foliasi TAK naik ke 4 di L=20, #1 GAGAL
naik ke level-3 (bukan sekadar batas-skala).

Skalabilitas: mesin MC pakai penyegaran-kandidat PROPORSIONAL (refresh=N4//8) ->
biaya-scan LINEAR dlm N4 (bukan kuadratik). Memori ~4.9 MB/1000-pentachora.
Checkpoint tiap (L,arm) -> aman-interupsi & bisa-lanjut.

Pemakaian:
    python run_ucdt_nbesar.py --Ls 8,10,12,14 --flips_per 60 --out handoff/ucdt_nbesar

AMPLOP SUMBER-DAYA (terukur: N4=24*L^4, ~96.9 µs/percobaan, 4.9 MB/1000-pentachora):
    L=8  N4=98k   ~0.5 GB  ~10 min/lengan
    L=10 N4=240k  ~1.2 GB  ~23 min/lengan
    L=12 N4=498k  ~2.4 GB  ~48 min/lengan
    L=14 N4=922k  ~4.5 GB  ~1.5 jam/lengan   <- plafon lokal-layak (16 GiB)
    L=16 N4=1.57M ~7.7 GB  ~2.5 jam/lengan   (ketat di 16 GiB)
    L=20 N4=3.84M ~18.8 GB ~6.2 jam/lengan   <- AMBANG-BACA-d_s=4, BUTUH REMOTE (>16 GiB)
Ambang-baca-d_s=4 terkalibrasi (U-CDT-Volume) = N_vertex~160k = L=20. Uji-penentu level-3
MEMBUTUHKAN remote-compute (>=24 GiB RAM). Tangga lokal L<=14 memberi tren-dinamik parsial.
"""
import sys, os, json, time, argparse, gc
import numpy as np
from itertools import combinations as _comb

WS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WS)
import tifpy_generative as tg
import tifpy_spectral as ts


def tdist(a, b, T):
    d = abs(int(a) - int(b)) % T
    return min(d, T - d)


def mc_cdt4_scalable(M, tvec, T, kappa2, iters, foliate=True, seed=0, refresh_frac=8):
    """Mesin MC CDT-4D skalabel: refresh=N4//refresh_frac (PROPORSIONAL) -> scan LINEAR.
    Fisika identik pachner_mc_cdt4 (kandidat-basi swa-tolak di guard). -> (accept, fol_rej)."""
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
            tet = tets[rng.integers(len(tets))]; ps = list(M.t2p.get(tet, ()))
            if len(ps) != 2: continue
            e = next(iter(ps[0] - tet)); f = next(iter(ps[1] - tet))
            if foliate and tdist(tvec[e], tvec[f], T) > 1: fr += 1; continue
            if M.move_2_4(tet): acc += 1
        elif u < 0.67:
            if not edges: continue
            if M.move_4_2(edges[rng.integers(len(edges))]): acc += 1
        else:
            if not tris: continue
            tri = tris[rng.integers(len(tris))]; ps = list(M.tri2p.get(tri, ()))
            if len(ps) != 3: continue
            outer = set()
            for p in ps: outer |= (p - tri)
            if len(outer) != 3: continue
            if foliate and max(tdist(tvec[a], tvec[b], T) for a, b in _comb(sorted(outer), 2)) > 1:
                fr += 1; continue
            if M.move_3_3(tri): acc += 1
    return acc / max(iters, 1), fr


def ds_plateau_kpm(A, tt, n_probe=96, seed=1, smooth=7):
    """d_s(t) via KPM heat-trace + pembaca plateau-terdatar. -> (d_s_plateau, dsm_curve)."""
    K = np.maximum(ts.kpm_heat_trace(A, tt, n_probe=n_probe, seed=seed), 1e-12)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    dsm = np.convolve(ds, np.ones(smooth) / smooth, mode='same')
    lnt = np.log(tt); slope = np.abs(np.gradient(dsm, lnt))
    W = max(smooth, len(tt) // 8); ok = np.where((dsm > 1.5) & (tt > 2 * tt.min()))[0]
    if len(ok) < W:
        return (float(np.median(dsm[ok])) if len(ok) else float('nan')), dsm
    best = None
    for s in range(ok[0], ok[-1] - W):
        r = slope[s:s + W].mean()
        if best is None or r < best[1]:
            best = (float(np.median(dsm[s:s + W])), r)
    return best[0], dsm


def sandwich_cv(M, tvec, T):
    vol = np.zeros(T)
    for p in M.pents:
        labs = sorted(set(int(x) for x in tvec[list(p)]))
        vol[T - 1 if labs == [0, T - 1] else labs[0]] += 1
    return float(vol.std() / vol.mean())


def run_arm(L, foliate, flips_per, tt, snapshots=3, seed=0, mcseed=1):
    """Satu lengan: bangun kubik 4-torus, ekuilibrasi dg SNAPSHOT (cek-konvergensi),
    baca d_s + CV + hub di tiap snapshot. -> dict."""
    nvb, stets = tg.spatial_3torus(L)
    N, tvec, pents = tg.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
    M = tg.PentMeshP(N, pents); N4_0 = len(M.pents)
    total = int(flips_per * N4_0); chunk = total // snapshots
    snaps = []
    for s in range(snapshots):
        ar, fr = mc_cdt4_scalable(M, tvec, L, 1.0, chunk, foliate=foliate, seed=mcseed + s)
        A = M.adjacency(); deg = np.asarray(A.sum(1)).ravel()
        dsp, _ = ds_plateau_kpm(A, tt)
        snaps.append(dict(flips_done=(s + 1) * chunk, ds=dsp, cv=sandwich_cv(M, tvec, L),
                          deg_max=int(deg.max()), accept=ar, manifold=bool(M.manifold_ok())))
        del A; gc.collect()
    res = dict(L=L, N=N, N4=N4_0, foliate=foliate, flips_per=flips_per, snapshots=snaps,
               ds_final=snaps[-1]['ds'], cv_final=snaps[-1]['cv'], deg_max_final=snaps[-1]['deg_max'])
    del M; gc.collect()
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--Ls', default='8,12,16,20', help='daftar L (kubik, T=L, N=L^4)')
    ap.add_argument('--flips_per', type=int, default=60, help='flip Monte-Carlo per pentachoron')
    ap.add_argument('--snapshots', type=int, default=3, help='snapshot ekuilibrasi per lengan (cek-konvergensi)')
    ap.add_argument('--arms', default='fol,con', help='fol=foliasi, con=kontrol')
    ap.add_argument('--out', default='handoff/ucdt_nbesar', help='prefix output (JSON per-lengan + gabungan)')
    args = ap.parse_args()

    Ls = [int(x) for x in args.Ls.split(',')]
    arms = args.arms.split(',')
    os.makedirs(os.path.dirname(os.path.join(WS, args.out)) or '.', exist_ok=True)
    tt = np.logspace(-1.0, 2.3, 120)

    all_rows = []
    combined_path = os.path.join(WS, args.out + '_combined.json')
    # resume: load any already-done rows
    if os.path.exists(combined_path):
        all_rows = json.load(open(combined_path))
        done = {(r['L'], r['foliate']) for r in all_rows}
        print(f"[resume] {len(all_rows)} lengan sudah selesai: {sorted(done)}")
    else:
        done = set()

    for L in Ls:
        for arm in arms:
            fol = (arm == 'fol')
            if (L, fol) in done:
                print(f"[skip] L={L} {arm} (sudah ada)"); continue
            t0 = time.time()
            print(f"[run] L={L} arm={arm} (N={L**4}, N4~{6*L**4}, flips_per={args.flips_per}) ...", flush=True)
            r = run_arm(L, fol, args.flips_per, tt, snapshots=args.snapshots)
            r['wall_s'] = time.time() - t0
            all_rows.append(r)
            json.dump(r, open(os.path.join(WS, f"{args.out}_L{L}_{arm}.json"), 'w'))
            json.dump(all_rows, open(combined_path, 'w'))  # checkpoint gabungan
            print(f"    -> d_s={r['ds_final']:.2f} CV={r['cv_final']:.3f} deg_max={r['deg_max_final']} "
                  f"({r['wall_s']:.0f}s)", flush=True)
    print(f"[done] {len(all_rows)} lengan -> {combined_path}")


if __name__ == '__main__':
    main()
