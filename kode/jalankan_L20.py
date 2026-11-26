#!/usr/bin/env python
"""jalankan_L20.py — evolusi CDT-4D L=20 sebagai skrip-latar (nohup-able).
Pemakaian:
    nohup python jalankan_L20.py > L20.log 2>&1 &
    tail -f L20.log          # pantau
Checkpoint ckpt_L20.npz -> bisa-lanjut (jalankan lagi = resume).
"""
import numpy as np, time, os, gc, json
import tifpy_L20 as tp

L = 20
FLIPS_PER_SNAP = 76_800_000
SNAPSHOTS      = 3
CKPT = f"ckpt_L{L}.npz"
tt = np.logspace(-1.0, 2.3, 120)

nvb, stets = tp.spatial_3torus(L)
N, tvec, pents = tp.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
print(f"L={L}: N={N} N4={len(pents)}", flush=True)

if os.path.exists(CKPT):
    z = np.load(CKPT); M = tp.PentMeshInt(N, z['pents']); start = int(z['snap_done'])
    traj = list(z['traj_ds'].tolist()); print(f"[resume] snapshot {start}/{SNAPSHOTS}", flush=True)
else:
    M = tp.PentMeshInt(N, pents); start = 0; traj = []
del pents; gc.collect()

for s in range(start, SNAPSHOTS):
    t0 = time.time()
    ar, fr = tp.mc_production(M, tvec, L, FLIPS_PER_SNAP, foliate=True, seed=100+s)
    A = M.adjacency(); m = tp.measure(A, tt)
    cv = tp.sandwich_cv(M, tvec, L); deg_max = int(np.asarray(A.sum(1)).ravel().max())
    traj.append([s+1, m['ds_run'], m['ds_hi'], len(M.pents), deg_max, cv])
    del A; gc.collect()
    np.savez_compressed(CKPT, pents=np.array([list(p) for p in M.pents], np.int32),
                        snap_done=s+1, N=N, traj_ds=np.array(traj))
    json.dump(traj, open(f"traj_L{L}.json","w"), indent=1)
    print(f"[snap {s+1}] ds_run={m['ds_run']:.4f} ds_hi={m['ds_hi']:.4f} "
          f"N4={len(M.pents)} deg_max={deg_max} cv={cv:.4f} ({(time.time()-t0)/60:.0f}min)", flush=True)
print("DONE", flush=True)
