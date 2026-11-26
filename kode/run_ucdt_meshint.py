#!/usr/bin/env python
"""run_ucdt_meshint.py — U-CDT-Nbesar (uji-penentu #1) dgn PentMeshInt (hemat-RAM 3.7x).

Ganti PentMeshP->PentMeshInt (kunci-tuple + nilai-list, lean tanpa v2p/vadj).
Engine mesh-agnostik (pakai apex2_4/outer3_3 akses; BUKAN aritmetika-himpunan langsung),
tervalidasi BIT-IDENTIK vs referensi frozenset (d_s |Δ|=0 @ L=6/8).

Skalabilitas: refresh=N4//8 (scan LINEAR). Proyeksi L=20 = ~5.4 GB (dari 19.8) -> MUAT LOKAL.
CHECKPOINT MID-LENGAN: pents disimpan int32[N4,5] (.npz, ~76MB @L=20) tiap-snapshot ->
bisa-lanjut mid-lengan (chunk pakai seed=mcseed+s independen, jadi resume bersih).

Pemakaian:
    python run_ucdt_meshint.py --Ls 8,12,16 --flips_per 60 --arms fol,con --out handoff/ucdt_mi
"""
import sys, os, json, time, argparse, gc
import numpy as np
from itertools import combinations as _comb

WS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WS)
import tifpy_generative as tg
import tifpy_spectral as ts
from tifpy_meshint import PentMeshInt


def tdist(a, b, T):
    d = abs(int(a) - int(b)) % T
    return min(d, T - d)


def mc_production(M, tvec, T, iters, foliate=True, seed=0, refresh_frac=8):
    """Engine MC CDT-4D mesh-agnostik: kandidat insertion-order (deterministik),
    apex/outer via metode-akses (jalan utk kunci-tuple). Fisika identik mc_cdt4_scalable."""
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


def ds_plateau_kpm(A, tt, n_probe=96, seed=1, smooth=7):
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


def sandwich_cv(M, tvec, T):
    vol = np.zeros(T)
    for p in M.pents:
        labs = sorted(set(int(x) for x in tvec[list(p)]))
        vol[T - 1 if labs == [0, T - 1] else labs[0]] += 1
    return float(vol.std() / vol.mean())


def pents_to_array(M):
    return np.array([list(p) for p in M.pents], dtype=np.int32)


def ckpt_paths(prefix, L, arm):
    base = os.path.join(WS, f"{prefix}_ckpt_L{L}_{arm}")
    return base + ".npz", base + ".json"


def run_arm(L, foliate, flips_per, tt, prefix, snapshots=3, mcseed=1):
    """Satu lengan dg CHECKPOINT mid-lengan. Resume: muat pents+snaps, lanjut chunk berikut."""
    arm = 'fol' if foliate else 'con'
    npz_p, json_p = ckpt_paths(prefix, L, arm)
    nvb, stets = tg.spatial_3torus(L)
    N, tvec, pents = tg.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
    # --- resume? ---
    start_s = 0; snaps = []
    if os.path.exists(npz_p) and os.path.exists(json_p):
        z = np.load(npz_p)
        M = PentMeshInt(N, z['pents']); start_s = int(z['snap_done'])
        snaps = json.load(open(json_p))
        print(f"    [resume] L={L} {arm}: lanjut dari snapshot {start_s}/{snapshots}", flush=True)
    else:
        M = PentMeshInt(N, pents)
    N4_0 = len(pents)
    total = int(flips_per * N4_0); chunk = total // snapshots
    for s in range(start_s, snapshots):
        ar, fr = mc_production(M, tvec, L, chunk, foliate=foliate, seed=mcseed + s)
        A = M.adjacency(); deg = np.asarray(A.sum(1)).ravel()
        dsp = ds_plateau_kpm(A, tt)
        snaps.append(dict(flips_done=(s + 1) * chunk, ds=dsp, cv=sandwich_cv(M, tvec, L),
                          deg_max=int(deg.max()), accept=ar, manifold=bool(M.manifold_ok())))
        del A; gc.collect()
        # --- checkpoint mid-lengan ---
        np.savez_compressed(npz_p, pents=pents_to_array(M), snap_done=s + 1, N=N)
        json.dump(snaps, open(json_p, 'w'))
        print(f"    [ckpt] L={L} {arm} snap {s+1}/{snapshots}: d_s={dsp:.3f} "
              f"CV={snaps[-1]['cv']:.3f} deg_max={snaps[-1]['deg_max']}", flush=True)
    res = dict(L=L, N=N, N4=N4_0, foliate=foliate, flips_per=flips_per, snapshots=snaps,
               ds_final=snaps[-1]['ds'], cv_final=snaps[-1]['cv'], deg_max_final=snaps[-1]['deg_max'])
    del M; gc.collect()
    # bersihkan ckpt lengan-selesai (hemat disk)
    for pth in (npz_p, json_p):
        try: os.remove(pth)
        except OSError: pass
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--Ls', default='8,12,16,20')
    ap.add_argument('--flips_per', type=int, default=60)
    ap.add_argument('--snapshots', type=int, default=3)
    ap.add_argument('--arms', default='fol,con')
    ap.add_argument('--out', default='handoff/ucdt_mi')
    args = ap.parse_args()
    Ls = [int(x) for x in args.Ls.split(',')]
    arms = args.arms.split(',')
    os.makedirs(os.path.dirname(os.path.join(WS, args.out)) or '.', exist_ok=True)
    tt = np.logspace(-1.0, 2.3, 120)
    all_rows = []
    combined_path = os.path.join(WS, args.out + '_combined.json')
    if os.path.exists(combined_path):
        all_rows = json.load(open(combined_path))
        done = {(r['L'], r['foliate']) for r in all_rows}
        print(f"[resume] {len(all_rows)} lengan selesai: {sorted(done)}", flush=True)
    else:
        done = set()
    for L in Ls:
        for arm in arms:
            fol = (arm == 'fol')
            if (L, fol) in done:
                print(f"[skip] L={L} {arm} (sudah ada)", flush=True); continue
            t0 = time.time()
            print(f"[run] L={L} arm={arm} (N={L**4}, N4~{6*L**4}, flips_per={args.flips_per}) ...", flush=True)
            r = run_arm(L, fol, args.flips_per, tt, args.out, snapshots=args.snapshots)
            r['wall_s'] = time.time() - t0
            all_rows.append(r)
            json.dump(r, open(os.path.join(WS, f"{args.out}_L{L}_{arm}.json"), 'w'))
            json.dump(all_rows, open(combined_path, 'w'))
            print(f"    -> d_s={r['ds_final']:.3f} CV={r['cv_final']:.3f} "
                  f"deg_max={r['deg_max_final']} ({r['wall_s']:.0f}s)", flush=True)
    print(f"[done] {len(all_rows)} lengan -> {combined_path}", flush=True)


if __name__ == '__main__':
    main()
