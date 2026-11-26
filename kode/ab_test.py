#!/usr/bin/env python
"""ab_setvs list.py — verifikasi set-engine BIT-IDENTIK + ukur speedup vs list-engine."""
import sys, os, time, shutil, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import tifpy_generative as tg
from run_ucdt_meshint import mc_production
from relax_2arm import p2a, lazy_walk_ds

def run(engine_mod, L, flips, seed):
    import importlib
    m = importlib.import_module(engine_mod)
    importlib.reload(m)
    PentMeshInt = m.PentMeshInt
    nvb, stets = tg.spatial_3torus(L)
    N, tvec, pents_reg = tg.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
    M = PentMeshInt(N, pents_reg)
    t0=time.time(); ar,fr=mc_production(M, tvec, L, flips, foliate=True, seed=seed); dt=time.time()-t0
    A=p2a(M.pents,N); ds=lazy_walk_ds(A)
    # canonical mesh signature: sorted tuple of sorted-pent-tuples hashed
    sig = hash(tuple(sorted(M.pents)))
    return dict(N4=len(M.pents), ds=float(ds), acc=float(ar), sig=sig, sec=dt, euler=M.euler())

L=8; FLIPS=300_000; SEED=7
print(f"=== A/B L={L} flips={FLIPS} seed={SEED} ===", flush=True)
rl = run("tifpy_meshint", L, FLIPS, SEED)
print(f"LIST: N4={rl['N4']} ds={rl['ds']:.6f} acc={rl['acc']:.4f} euler={rl['euler']} {rl['sec']:.1f}s sig={rl['sig']}", flush=True)
rs = run("tifpy_meshint_set", L, FLIPS, SEED)
print(f"SET:  N4={rs['N4']} ds={rs['ds']:.6f} acc={rs['acc']:.4f} euler={rs['euler']} {rs['sec']:.1f}s sig={rs['sig']}", flush=True)
print(f"\\nBIT-IDENTIK mesh (sig): {rl['sig']==rs['sig']}", flush=True)
print(f"ds identik: {abs(rl['ds']-rs['ds'])<1e-9}  (delta={abs(rl['ds']-rs['ds']):.2e})", flush=True)
print(f"N4 identik: {rl['N4']==rs['N4']}  acc identik: {abs(rl['acc']-rs['acc'])<1e-12}", flush=True)
print(f"SPEEDUP: {rl['sec']/rs['sec']:.2f}x  ({rl['sec']:.1f}s -> {rs['sec']:.1f}s)", flush=True)
