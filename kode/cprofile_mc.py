#!/usr/bin/env python
"""cprofile_mc.py — breakdown tingkat-fungsi di dalam mc_production."""
import sys, os, cProfile, pstats, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import tifpy_generative as tg
from tifpy_meshint import PentMeshInt
from run_ucdt_meshint import mc_production

L=8
nvb, stets = tg.spatial_3torus(L)
N, tvec, pents_reg = tg.cdt_stack_4d_slice(nvb, stets, L, periodic=True)
M=PentMeshInt(N, pents_reg)
print(f"L={L} N={N} N4={len(M.pents)}", flush=True)

pr=cProfile.Profile()
pr.enable()
ar,fr=mc_production(M, tvec, L, 200_000, foliate=True, seed=7)
pr.disable()
s=io.StringIO()
ps=pstats.Stats(pr, stream=s).sort_stats('tottime')
ps.print_stats(18)
print(s.getvalue(), flush=True)
print(f"acc={ar:.3f}", flush=True)
