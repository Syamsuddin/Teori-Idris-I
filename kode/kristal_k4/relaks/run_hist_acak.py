import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import cepat_lib as cl
rng = np.random.default_rng(20261220); cs = [np.zeros(cl.NB, np.int64) for _ in range(3)]
for _ in range(160):
    for c, e in zip(cs, cl.eps_sgu(rng.uniform(0, 2 * np.pi, (100000, 3)))): c += np.bincount(np.minimum((e.ravel() / cl.HB).astype(np.int64), cl.NB - 1), minlength=cl.NB)
np.savez_compressed(os.path.dirname(__file__) + "/hist_acak.npz", s=cs[0], g=cs[1], u=cs[2], nq=16000000); open(os.path.dirname(__file__) + "/hist_acak.done", "w").write("ok")
