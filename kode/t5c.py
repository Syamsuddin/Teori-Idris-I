"""SINT-T5c: awal kaskade vs <N>_sisi awal lintas graf. Pra-registrasi handoff/prereg_SINT_T5c.json (sha256 212eb206)."""
import numpy as np, json, sys, os
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t5b

LEVELS = [0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 1.5, 2.5]
GRAPHS = [5, 6, 7, 8]


def edge_N(model, E, a, b):
    I, J = E[:, 0], E[:, 1]
    q = (a[I] - a[J]) ** 2 + (b[I] - b[J]) ** 2
    return q / (4.0 * b[I] * b[J])          # sinh^2(d_H/2) per sisi


def amp_for(g, level):
    E, lam, Q = t5b.make_graph(g)
    f = lambda a: t5b.total_energy("H2_sinh", E, t5b.init_state("H2_sinh", Q, a, 0, 0)) / len(E) - level
    return float(brentq(f, 0.01, 10.0))


def jobs():
    out = []
    for g in GRAPHS:
        for lv in LEVELS:
            a = amp_for(g, lv)
            for mem in range(4):
                out.append(("H2_sinh", g, a, mem, 1e-11, lv))
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "chunk":
        k, nch = int(sys.argv[2]), int(sys.argv[3]); res = []
        for (m, g, a, mem, rtol, lv) in jobs()[k::nch]:
            r = t5b.run_one((m, g, a, mem, rtol)); E, lam, Q = t5b.make_graph(g)
            s0 = t5b.init_state(m, Q, a, 0, 0); n0 = edge_N(m, E, s0[:12], s0[12:24])
            r.update(level=lv, nE=int(len(E)), N0_mean=float(n0.mean()), N0_max=float(n0.max()), lam1=float(lam[1]))
            res.append(r)
        json.dump(res, open(f"t5c_chunk_{k}.json", "w"))
    elif mode == "merge":
        nch = int(sys.argv[2]); runs = []
        for k in range(nch):
            runs += json.load(open(f"t5c_chunk_{k}.json"))
        json.dump(dict(runs=runs), open("t5c_hasil.json", "w"), indent=1)
        print("merge:", len(runs))
