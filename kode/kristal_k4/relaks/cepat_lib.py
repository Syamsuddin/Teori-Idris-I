"""Fast route for Driston relaxation (Lemma 77): eigenphases per sector from the Szegedy discriminant blocks.
Disc[y, x](q) = sum_flags sqrt(P Q) s exp(i q.tau); rows y: e 0-5, t 6-9; cols x: v 0-3, f 4-9. eps = 2 arcsin(singular value).
Sectors: s (scalar, edge-vertex block, 4), g (photon, nonzero part of edge-face block, 2), u (tile, tile-face block, 4)."""
import os, sys, pickle, math, numpy as np
C = os.environ["CS_WORKDIR"] + "/.cache/"
FL = pickle.load(open(C + "flags_k4.pkl", "rb"))
_t = sorted({tuple(tau) for (y, x, tau, s, t) in FL["inc"]}); TAUS = np.array(_t, float)
TERMS = [(y, x, _t.index(tuple(tau)), s * math.sqrt(p * q)) for (y, x, tau, s, t), p, q in zip(FL["inc"], FL["P"], FL["Q"])]
def half_grid(N):
    a, b, c = np.meshgrid(np.arange(N // 2), np.arange(N), np.arange(N), indexing="ij")
    return (2 * np.pi * np.stack([a, b, c], -1).reshape(-1, 3) + np.pi) / N
def eps_sgu(TH):
    ph = np.exp(1j * TH @ TAUS.T); n = len(TH)
    Dev = np.zeros((n, 6, 4), complex); Def = np.zeros((n, 6, 6), complex); Dtf = np.zeros((n, 4, 6), complex)
    for y, x, k, c in TERMS:
        if y < 6 and x < 4: Dev[:, y, x] += c * ph[:, k]
        elif y < 6: Def[:, y, x - 4] += c * ph[:, k]
        elif x >= 4: Dtf[:, y - 6, x - 4] += c * ph[:, k]
        else: raise ValueError("unexpected tile-vertex term")
    H = lambda M: M.conj().transpose(0, 2, 1)
    ls = np.linalg.eigvalsh(H(Dev) @ Dev); lg = np.linalg.eigvalsh(Def @ H(Def))[:, 4:]; lu = np.linalg.eigvalsh(Dtf @ H(Dtf))
    f = lambda l: 2 * np.arcsin(np.sqrt(np.clip(l, 0, 1)))
    return f(ls), f(lg), f(lu)
HB = 1e-6; NB = 2000000        # histogram bins on [0, 2.0)
def hist(N, chunk=100000):
    G = half_grid(N); cs = [np.zeros(NB, np.int64) for _ in range(3)]
    for a in range(0, len(G), chunk):
        for c, e in zip(cs, eps_sgu(G[a:a + chunk])): c += np.bincount(np.minimum((e.ravel() / HB).astype(np.int64), NB - 1), minlength=NB)
    return cs, len(G)
def F_from_hist(c, nq, T):
    """F(t) = q-average of sum_bands cos(2 eps t), from histogram counts."""
    nz = np.nonzero(c)[0]; e = (nz + 0.5) * HB; w = c[nz] / nq; t = np.arange(T + 1); F = np.empty(T + 1)
    for a in range(0, T + 1, 8): F[a:a + 8] = np.cos(2 * np.outer(t[a:a + 8], e)) @ w
    return F
def F_exact(N, T):
    G = half_grid(N); t = np.arange(T + 1)[:, None]; F = [np.zeros(T + 1) for _ in range(3)]
    for a in range(0, len(G), 4000):
        for Fi, e in zip(F, eps_sgu(G[a:a + 4000])): Fi += np.cos(2 * e.ravel()[None, :] * t).sum(1)
    return [Fi / len(G) for Fi in F]
def deltas(Fs, Fg, Fu):      # Lemma 77
    return dict(v=Fs / 8, e=-(Fs + Fg) / 12, f=(Fg + Fu) / 12, t=-Fu / 8)
T0L = (100, 115, 132, 152, 175, 200, 230, 265)
def alpha_long(d, t0s=T0L, T=400):
    A = []; tc = []
    for t0 in t0s:
        t1 = min(int(np.ceil(1.5 * t0)), T + 1); A.append(np.sqrt(np.mean(d[t0:t1] ** 2))); tc.append(np.sqrt(t0 * (t1 - 1)))
    return float(-np.polyfit(np.log(tc), np.log(A), 1)[0]), np.array(tc), np.array(A)
def periodogram(d, t0=100, t1=400, dw=0.0005):
    t = np.arange(t0, t1 + 1); x = t * d[t0:t1 + 1]; x = x - x.mean(); w = np.arange(dw, np.pi, dw); P = np.empty(len(w))
    for a in range(0, len(w), 500): P[a:a + 500] = np.abs(np.exp(-1j * np.outer(w[a:a + 500], t)) @ x) ** 2
    return w, P
DS = (4000, 8000, 16000, 32000)      # window half-widths in fine bins: 0.004 .. 0.032
def sing_scale(c, lo, hi, step=1000):
    """Sharpest feature of a density given as fine-bin counts c (bin width HB), normalised to unit area.
    J(eps; d) = |mean density on (eps, eps+d) - mean density on (eps-d, eps)|; location = argmax of J at d = 0.004 on a grid of step 0.001
    inside [lo, hi]; s = least-squares slope of ln J against ln d over d = 0.004, 0.008, 0.016, 0.032 (0: jump, 1/2: square root, 1: smooth)."""
    Cc = np.concatenate([[0.0], np.cumsum(c, dtype=float)]); Cc /= Cc[-1]
    i = np.arange(int(round(lo / HB)), int(round(hi / HB)) + 1, step); i = i[(i - DS[-1] >= 0) & (i + DS[-1] <= len(c))]
    J = lambda d, ii: np.abs(Cc[ii + d] + Cc[ii - d] - 2 * Cc[ii]) / (d * HB)
    ic = int(i[int(np.argmax(J(DS[0], i)))]); Js = np.array([float(J(d, ic)) for d in DS])
    return dict(eps_c=float(ic * HB), s=float(np.polyfit(np.log(np.array(DS) * HB), np.log(Js), 1)[0]), J=Js.tolist())
def fold(eps):     # tail frequency (rad per tick, folded to [0, pi]) of a singularity at eps under integer-time sampling
    return float(abs(((2 * eps + np.pi) % (2 * np.pi)) - np.pi))
