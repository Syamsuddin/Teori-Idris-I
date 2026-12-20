
import numpy as np, pickle, itertools
CACHE = "/root/claude-science-work/claude-042486f3/.cache/"
Tm = np.array([[-1, 1, 1], [-1, 1, -1], [1, 1, -1]], float)
EPS = np.zeros((3, 3, 3)); EPS[0, 1, 2] = EPS[1, 2, 0] = EPS[2, 0, 1] = 1; EPS[0, 2, 1] = EPS[2, 1, 0] = EPS[1, 0, 2] = -1

def k4_complex(fill="Bc", flip=False):
    K = pickle.load(open(CACHE + "kompleks_k4.pkl", "rb")); E, F = K["E"], K["F"]
    TL = pickle.load(open(CACHE + "flags_k4.pkl", "rb"))["TL"]; G = pickle.load(open(CACHE + "geom_k4.pkl", "rb"))
    X, MID, FC, TC = [np.array(G[k], float) for k in ("X", "mid", "fc", "tc")]; w = (2.0, 0.25, 2.0); terms, keys = [], {}
    for k, (a, b, o) in enumerate(E): terms += [(k, a, -w[0], (0, 0, 0)), (k, b, w[0], tuple(int(x) for x in o))]
    for i, f in enumerate(F):
        for (k, t), s in f:
            keys[(i, k, tuple(int(x) for x in t))] = len(terms); terms.append((k, 4 + i, w[1] * float(s), tuple(-int(x) for x in t)))
    for c, tl in enumerate(TL):
        for fi, sh, s in tl: terms.append((6 + c, 4 + fi, w[2] * float(s), tuple(int(x) for x in sh)))
    FA = np.array([np.array(f["V"], float)[0] for f in G["faces"]])
    TA = np.array([FA[TL[c][0][0]] + np.array(TL[c][0][1], float) @ Tm for c in range(4)])
    if fill == "V": rp, cp = np.vstack([X[[e[0] for e in E]], TA]), np.vstack([X, FA])
    else: rp, cp = np.vstack([MID, TC]), np.vstack([X, FC])
    sg = -1.0 if flip else 1.0
    faces = [dict(V=sg * np.array(f["V"], float), order=f["order"]) for f in G["faces"]]
    return dict(rp=sg * rp, cp=sg * cp, terms=terms, T=sg * Tm, vol=4.0, keys=keys, faces=faces, fill=fill, ell=1 / np.sqrt(2), name="K4")

def cubic_complex(twist=0.0):
    e3 = np.eye(3, dtype=int); z3 = (0, 0, 0); t = []
    for j in range(3): t += [(j, 0, 1.0, tuple(e3[j])), (j, 0, -1.0, z3)]
    for fi, (j, k) in zip((1, 2, 3), ((0, 1), (0, 2), (1, 2))):
        t += [(j, fi, 1.0, z3), (j, fi, -1.0, tuple(-e3[k])), (k, fi, 1.0, tuple(-e3[j])), (k, fi, -1.0, z3)]
    t += [(3, 1, 1.0, tuple(e3[2])), (3, 1, -1.0, z3), (3, 2, -1.0, tuple(e3[1])), (3, 2, 1.0, z3), (3, 3, 1.0, tuple(e3[0])), (3, 3, -1.0, z3)]
    rp = np.array([[.5, 0, 0], [0, .5, 0], [0, 0, .5], [.5, .5, .5]]); cp = np.array([[0, 0, 0], [.5, .5, 0], [.5, 0, .5], [0, .5, .5]])
    for j in range(3): rp[j] = rp[j] + twist * np.eye(3)[(j + 1) % 3]
    return dict(rp=rp, cp=cp, terms=[(r, c, co, tuple(int(x) for x in o)) for r, c, co, o in t], T=np.eye(3), vol=1.0, keys={}, faces=[], fill="Bc", ell=1.0, name="kubik")

def Fx(x):
    x = complex(x)
    return (np.exp(1j * x) - 1) / (1j * x) if abs(x) > 1e-7 else 1 + 0.5j * x - x * x / 6
def line_w(p0, p1, q):                      # integral of exp(i q.x) dl along the straight segment p0 -> p1 (a vector)
    d = p1 - p0; return d * Fx(q @ d) * np.exp(1j * (q @ p0))

def Wvecs(cx, q):
    """theta_term(R) = a . W e^{i q.R} + c.c., R = Cartesian cell of the row orbital."""
    T, rp, cp, terms = cx["T"], cx["rp"], cx["cp"], cx["terms"]; W = np.zeros((len(terms), 3), complex)
    for ti, (r, c, coef, off) in enumerate(terms):
        Roff = np.array(off, float) @ T; W[ti] = line_w(cp[c] + Roff, rp[r], q)
    if cx["fill"] == "R":
        for i, fc in enumerate(cx["faces"]):
            V = fc["V"]; n = len(V); cen = V.mean(0); mids = [(V[j] + V[(j + 1) % n]) / 2 for j in range(n)]; wk = []
            for j in range(n):
                poly = [V[j], mids[j], cen, mids[j - 1]]; wk.append(sum(line_w(poly[s], poly[(s + 1) % 4], q) for s in range(4)))
            wk = np.array(wk); tot = wk.sum(0); Dl = np.zeros((n, 3), complex)
            for j in range(1, n): Dl[j] = Dl[j - 1] + (tot / n - wk[j])
            Dl -= Dl.mean(0)
            for j, g in enumerate(fc["order"]):
                ti = cx["keys"][(i, g["k"], tuple(int(x) for x in g["t"]))]; Roff = np.array(terms[ti][3], float) @ T
                W[ti] -= Dl[j] * np.exp(1j * (q @ Roff))
    return W

def bloch_D(cx, TH):
    no, ne = len(cx["rp"]), len(cx["cp"]); D = np.zeros((len(TH), no, ne), complex)
    for (r, c, coef, off) in cx["terms"]: D[:, r, c] += coef * np.exp(1j * (TH @ np.array(off, float)))
    return D

def grid(cx, N, tau=(np.pi, np.pi, np.pi)):
    n = np.arange(N); ax = [(2 * np.pi * n + tau[i]) / N for i in range(3)]
    TH = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3); Us, ss, Vs = [], [], []
    for a in range(0, len(TH), 65536):
        U, s, Vh = np.linalg.svd(bloch_D(cx, TH[a:a + 65536])); Us.append(U); ss.append(s); Vs.append(Vh.conj().transpose(0, 2, 1))
    U, s, V = np.concatenate(Us), np.concatenate(ss), np.concatenate(Vs); St = np.zeros(len(cx["terms"]), complex)
    for ti, (r, c, coef, off) in enumerate(cx["terms"]):
        St[ti] = coef * np.sum(np.exp(1j * (TH @ np.array(off, float))) * np.einsum("kn,kn->k", V[:, c, :], U[:, r, :].conj()))
    return dict(N=N, TH=TH, U=U, s=s, V=V, St=St, tau=tau)

def response(cx, g, mvec, xs=(0.0, 0.25, 1.0, 4.0), chunk=16384):
    N, TH, U, s, V, St = g["N"], g["TH"], g["U"], g["s"], g["V"], g["St"]; mvec = np.array(mvec, int)
    thq = 2 * np.pi * mvec / N; q = np.linalg.solve(cx["T"], thq); W = Wvecs(cx, q); qn = np.linalg.norm(q)
    Q = -np.einsum("ti,tj,t->ij", W.conj(), W, St); contact = -0.5 * (Q.conj().T + Q)
    idx = np.arange(N ** 3).reshape(N, N, N); idp = np.roll(idx, tuple(-mvec), axis=(0, 1, 2)).reshape(-1)
    no, ne = len(cx["rp"]), len(cx["cp"]); bub = {x: np.zeros((3, 3), complex) for x in xs}; Nk = N ** 3
    for a in range(0, Nk, chunk):
        sl = slice(a, min(a + chunk, Nk)); ip = idp[sl]; th = TH[sl]; thp = th + thq; cs = len(th)
        Joe = np.zeros((3, cs, no, ne), complex); Jeo = np.zeros((3, cs, ne, no), complex)
        for ti, (r, c, coef, off) in enumerate(cx["terms"]):
            o = np.array(off, float); p1 = coef * np.exp(1j * (th @ o)); p2 = coef * np.exp(-1j * (thp @ o))
            for j in range(3):
                Joe[j, :, r, c] += 1j * W[ti, j] * p1; Jeo[j, :, c, r] += -1j * W[ti, j] * p2
        Uk, Vk, Up, Vp = U[sl], V[sl], U[ip], V[ip]
        A = np.matmul(np.matmul(Vp.conj().transpose(0, 2, 1)[None], Jeo), Uk[None]); B = np.matmul(np.matmul(Up.conj().transpose(0, 2, 1)[None], Joe), Vk[None])
        M = 0.5 * (B - A); S = s[ip][:, :, None] + s[sl][:, None, :]
        for x in xs:
            w = 2 * S / (S * S + x * qn * qn); bub[x] -= np.einsum("ikab,jkab,kab->ij", M.conj(), M, w, optimize=True)
    return q, {x: (contact + bub[x]) / (Nk * cx["vol"]) for x in xs}

def analyze(q, Pi, ell):
    qq = q @ q; qh = q / np.sqrt(qq); G = np.einsum("ijk,k,ij->", EPS, q, Pi) / (2j * qq)
    PiT = (np.trace(Pi) - qh @ Pi @ qh).real / 2
    return dict(q=float(np.sqrt(qq)), G=float(G.real), G_im=float(G.imag), h=float(G.real / (ell * qq)), PiT=float(PiT), chi=float(PiT / qq),
                ward=float(np.linalg.norm(Pi @ q) / (np.linalg.norm(Pi) * np.sqrt(qq))), antiherm=float(np.linalg.norm(Pi - Pi.conj().T) / np.linalg.norm(Pi)))

def energy_torus(cx, L, tau, mvec, a):
    """Exact ground-state energy (minus the sum of singular values) on an L^3 torus with boundary twist tau, in the field a e^{iqx}+c.c."""
    T = cx["T"]; thq = 2 * np.pi * np.array(mvec) / L; q = np.linalg.solve(T, thq); a = np.asarray(a, complex)
    no, ne = len(cx["rp"]), len(cx["cp"]); cells = list(itertools.product(range(L), repeat=3)); ci = {c: i for i, c in enumerate(cells)}
    D = np.zeros((no * L ** 3, ne * L ** 3), complex); W = Wvecs(cx, q) if np.any(a != 0) else None
    for ti, (r, c, coef, off) in enumerate(cx["terms"]):
        for R in cells:
            R2 = np.array(R) + np.array(off); wrap = R2 // L; R2m = tuple(int(x) for x in (R2 % L))
            ph = float(np.dot(tau, wrap))
            if W is not None: ph += 2 * (np.dot(a, W[ti]) * np.exp(1j * (thq @ np.array(R, float)))).real
            D[r * L ** 3 + ci[R], c * L ** 3 + ci[R2m]] += coef * np.exp(1j * ph)
    return -np.linalg.svd(D, compute_uv=False).sum()

def Pi_bruteforce(cx, L, tau, mvec, h=0.02):
    E0 = energy_torus(cx, L, tau, mvec, np.zeros(3)); vol = L ** 3 * cx["vol"]; e = np.eye(3, dtype=complex)
    def E2(u):
        f = lambda hh: (energy_torus(cx, L, tau, mvec, hh * u) - E0) / hh ** 2
        return (4 * f(h / 2) - f(h)) / 3 / vol
    d = [E2(e[i]) for i in range(3)]; Pi = np.diag(d).astype(complex)
    for i in range(3):
        for j in range(i + 1, 3):
            re = E2((e[i] + e[j]) / np.sqrt(2)) - (d[i] + d[j]) / 2; im = (d[i] + d[j]) / 2 - E2((e[i] + 1j * e[j]) / np.sqrt(2))
            Pi[i, j] = re + 1j * im; Pi[j, i] = re - 1j * im
    return Pi
