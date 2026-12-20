import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import cepat_lib as cl
N = int(sys.argv[1]); cs, nq = cl.hist(N)
np.savez_compressed(os.path.dirname(__file__) + f"/hist_N{N}.npz", s=cs[0], g=cs[1], u=cs[2], nq=nq); open(os.path.dirname(__file__) + f"/hist_N{N}.done", "w").write("ok")
