"""Cek: apakah pengurutan-ulang vektor-eigen yang ditambahkan di embed() (o = argsort(w)) pernah mengubah apa pun?
Bila eigsh SELALU sudah mengembalikan nilai-eigen menaik pada setiap pemanggilan selama pertumbuhan, pengurutan-ulang
adalah identitas, sehingga graf identik dengan definisi arsip (idx 15183) + v0 tetap."""
import sys, os, json
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
seed = int(sys.argv[1]); N_final = 4000; k_att = 4; d_embed = 4; reembed_every = 150
rng = np.random.default_rng(seed); n0 = k_att + 2
A = sp.lil_matrix((N_final, N_final))
for i in range(n0):
    for j in range(i + 1, n0): A[i, j] = 1; A[j, i] = 1
calls = []
def embed(n):
    Ac = A[:n, :n].tocsr(); deg = np.asarray(Ac.sum(1)).ravel(); deg[deg == 0] = 1
    Dm = sp.diags(1 / np.sqrt(deg)); L = sp.identity(n) - Dm @ Ac @ Dm
    k = min(d_embed + 1, n - 2)
    v0 = np.random.default_rng(12345).standard_normal(n)
    w, v = eigsh(L, k=k, sigma=-1e-6, which='LM', v0=v0)
    calls.append(bool(np.all(np.diff(w) >= 0)))
    o = np.argsort(w); v = v[:, o]
    out = np.zeros((n, d_embed)); got = v[:, 1:]; out[:, :got.shape[1]] = got; return out
pos = np.zeros((N_final, d_embed)); pos[:n0] = embed(n0)
degc = np.zeros(N_final, dtype=int)
for i in range(n0): degc[i] = n0 - 1
for i in range(n0, N_final):
    if (i - n0) % reembed_every == 0 and i > n0: pos[:i] = embed(i)
    front = np.argsort(degc[:i])[:max(3, i // 50)]
    anch = front[rng.integers(len(front))]
    pnew = pos[anch] + rng.standard_normal(d_embed) * 0.05
    d2 = ((pos[:i] - pnew) ** 2).sum(1); nbr = np.argsort(d2)[:k_att]
    for j in nbr:
        A[i, j] = 1; A[j, i] = 1; degc[i] += 1; degc[j] += 1
    pos[i] = pnew
print(json.dumps(dict(seed=seed, n_panggil=len(calls), semua_menaik=all(calls), n_tak_menaik=int(sum(not c for c in calls)))), flush=True)
