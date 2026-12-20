import sys, os, numpy as np
sys.path.insert(0, os.environ["CS_WORKDIR"] + "/.cache/relaks"); import relaks_lib as rl
N = int(sys.argv[1]); out = sys.argv[2]; G = rl.half_grid(N); acc = np.zeros((rl.T + 1, 20))
for i, th in enumerate(G):
    acc += rl.occ_direct(th)
    if i % 5000 == 0: open(out + ".log", "a").write(f"{i}/{len(G)}\n")
np.savez(out, n=acc / len(G), N=N); open(out + ".done", "w").write("ok")
