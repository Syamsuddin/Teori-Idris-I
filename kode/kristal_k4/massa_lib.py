
import numpy as np, itertools, sys
sys.path.insert(0, "/root/claude-science-work/claude-042486f3/.cache")
import kiral_lib as KL

def contact_m(cx, g, m):
    """Ground-state sums of each incidence term with weight sigma/E (mass m)."""
    TH, U, s, V = g["TH"], g["U"], g["s"], g["V"]; wgt = s / np.sqrt(s * s + m * m); St = np.zeros(len(cx["terms"]), complex)
    for ti, (r, c, coef, off) in enumerate(cx["terms"]):
        St[ti] = coef * np.sum(np.exp(1j * (TH @ np.array(off, float))) * np.einsum("kn,kn,kn->k", V[:, c, :], U[:, r, :].conj(), wgt))
    return St

def response_m(cx, g, mvec, m, xs=(0.0, 0.25, 1.0, 4.0), chunk=16384, St=None):
    """Vacuum polarisation of the filled negative sea of H + m S (S = +1 even, -1 odd). Reduces to KL.response at m = 0."""
    N, TH, U, s, V = g["N"], g["TH"], g["U"], g["s"], g["V"]; mvec = np.array(mvec, int)
    if St is None: St = contact_m(cx, g, m)
    thq = 2 * np.pi * mvec / N; q = np.linalg.solve(cx["T"], thq); W = KL.Wvecs(cx, q); qn = np.linalg.norm(q)
    Q = -np.einsum("ti,tj,t->ij", W.conj(), W, St); contact = -0.5 * (Q.conj().T + Q)
    idx = np.arange(N ** 3).reshape(N, N, N); idp = np.roll(idx, tuple(-mvec), axis=(0, 1, 2)).reshape(-1)
    no, ne = len(cx["rp"]), len(cx["cp"]); bub = {x: np.zeros((3, 3), complex) for x in xs}; Nk = N ** 3
    E = np.sqrt(s * s + m * m); co = np.sqrt((1 + m / E) / 2); si = np.sqrt((1 - m / E) / 2)
    for a in range(0, Nk, chunk):
        sl = slice(a, min(a + chunk, Nk)); ip = idp[sl]; th = TH[sl]; thp = th + thq; cs = len(th)
        Joe = np.zeros((3, cs, no, ne), complex); Jeo = np.zeros((3, cs, ne, no), complex)
        for ti, (r, c, coef, off) in enumerate(cx["terms"]):
            o = np.array(off, float); p1 = coef * np.exp(1j * (th @ o)); p2 = coef * np.exp(-1j * (thp @ o))
            for j in range(3):
                Joe[j, :, r, c] += 1j * W[ti, j] * p1; Jeo[j, :, c, r] += -1j * W[ti, j] * p2
        Uk, Vk, Up, Vp = U[sl], V[sl], U[ip], V[ip]
        A = np.matmul(np.matmul(Vp.conj().transpose(0, 2, 1)[None], Jeo), Uk[None]); B = np.matmul(np.matmul(Up.conj().transpose(0, 2, 1)[None], Joe), Vk[None])
        cc = co[ip][:, :, None] * co[sl][:, None, :]; ss = si[ip][:, :, None] * si[sl][:, None, :]
        M1 = ss[None] * B - cc[None] * A; M2 = cc[None] * B - ss[None] * A; S = E[ip][:, :, None] + E[sl][:, None, :]
        for x in xs:
            w = S / (S * S + x * qn * qn)
            bub[x] -= np.einsum("ikab,jkab,kab->ij", M1.conj(), M1, w, optimize=True) + np.einsum("ikab,jkab,kab->ij", M2.conj(), M2, w, optimize=True)
    return q, {x: (contact + bub[x]) / (Nk * cx["vol"]) for x in xs}

def sv_torus(cx, L, tau, mvec, a):
    T = cx["T"]; thq = 2 * np.pi * np.array(mvec) / L; q = np.linalg.solve(T, thq); a = np.asarray(a, complex)
    no, ne = len(cx["rp"]), len(cx["cp"]); cells = list(itertools.product(range(L), repeat=3)); ci = {c: i for i, c in enumerate(cells)}
    D = np.zeros((no * L ** 3, ne * L ** 3), complex); W = KL.Wvecs(cx, q) if np.any(a != 0) else None
    for ti, (r, c, coef, off) in enumerate(cx["terms"]):
        for R in cells:
            R2 = np.array(R) + np.array(off); wrap = R2 // L; R2m = tuple(int(x) for x in (R2 % L)); ph = float(np.dot(tau, wrap))
            if W is not None: ph += 2 * (np.dot(a, W[ti]) * np.exp(1j * (thq @ np.array(R, float)))).real
            D[r * L ** 3 + ci[R], c * L ** 3 + ci[R2m]] += coef * np.exp(1j * ph)
    return np.linalg.svd(D, compute_uv=False)

def Pi_bruteforce_m(cx, L, tau, mvec, m, h=0.02):
    en = lambda a: -np.sqrt(sv_torus(cx, L, tau, mvec, a) ** 2 + m * m).sum()
    E0 = en(np.zeros(3)); vol = L ** 3 * cx["vol"]; e = np.eye(3, dtype=complex)
    def E2(u):
        f = lambda hh: (en(hh * u) - E0) / hh ** 2
        return (4 * f(h / 2) - f(h)) / 3 / vol
    d = [E2(e[i]) for i in range(3)]; Pi = np.diag(d).astype(complex)
    for i in range(3):
        for j in range(i + 1, 3):
            re = E2((e[i] + e[j]) / np.sqrt(2)) - (d[i] + d[j]) / 2; im = (d[i] + d[j]) / 2 - E2((e[i] + 1j * e[j]) / np.sqrt(2))
            Pi[i, j] = re + 1j * im; Pi[j, i] = re - 1j * im
    return Pi

def Hm(cx, th, m):
    D = KL.bloch_D(cx, np.array([th], float))[0]; no, ne = D.shape
    return np.block([[m * np.eye(ne), D.conj().T], [D, -m * np.eye(no)]]), D

def chi_theory_diff(q, m1, m2, ND=2, n=20001):
    x = (np.arange(n) + 0.5) / n; k = x * (1 - x)
    return ND / (2 * np.pi ** 2) * np.mean(k * np.log((m2 * m2 + k * q * q) / (m1 * m1 + k * q * q)))

def mass_space(Gam, tol=1e-9):
    """Real basis of Hermitian M (n x n) with {M, Gam_i} = 0 for all i."""
    n = Gam[0].shape[0]; basis = []
    for i in range(n):
        for j in range(i, n):
            E_ = np.zeros((n, n), complex)
            if i == j: E_[i, i] = 1; basis.append(E_)
            else:
                E_[i, j] = E_[j, i] = 1 / np.sqrt(2); basis.append(E_); F_ = np.zeros((n, n), complex); F_[i, j] = -1j / np.sqrt(2); F_[j, i] = 1j / np.sqrt(2); basis.append(F_)
    rows = np.array([np.concatenate([np.concatenate([(b @ G_ + G_ @ b).real.ravel(), (b @ G_ + G_ @ b).imag.ravel()]) for G_ in Gam]) for b in basis]).T
    u, sv, vh = np.linalg.svd(rows); null = vh[(sv < tol * sv[0]).sum() * 0 + np.sum(sv > tol * sv[0]):]
    return [sum(c * b for c, b in zip(v, basis)) for v in null], basis

def span_dim(mats, tol=1e-9):
    if len(mats) == 0: return 0, []
    A = np.array([np.concatenate([M.real.ravel(), M.imag.ravel()]) for M in mats]); u, sv, vh = np.linalg.svd(A, full_matrices=False)
    r = int(np.sum(sv > tol * max(sv[0], 1e-300))) if sv[0] > 1e-12 else 0
    n = mats[0].shape[0]; out = [(vh[i][: n * n] + 1j * vh[i][n * n:]).reshape(n, n) for i in range(r)]
    return r, out


def response_multi(cx, g, mvec, masses, xs=(0.0,), chunk=16384, Sts=None):
    """Same as response_m for several masses at once; the mass-independent blocks A, B are built once per chunk."""
    N, TH, U, s, V = g["N"], g["TH"], g["U"], g["s"], g["V"]; mvec = np.array(mvec, int)
    thq = 2 * np.pi * mvec / N; q = np.linalg.solve(cx["T"], thq); W = KL.Wvecs(cx, q); qn = np.linalg.norm(q)
    idx = np.arange(N ** 3).reshape(N, N, N); idp = np.roll(idx, tuple(-mvec), axis=(0, 1, 2)).reshape(-1)
    no, ne = len(cx["rp"]), len(cx["cp"]); Nk = N ** 3; bub = {m: {x: np.zeros((3, 3), complex) for x in xs} for m in masses}; con = {}
    for m in masses:
        St = Sts[m] if Sts is not None else contact_m(cx, g, m); Q = -np.einsum("ti,tj,t->ij", W.conj(), W, St); con[m] = -0.5 * (Q.conj().T + Q)
    offs = np.array([t[3] for t in cx["terms"]], float); coefs = np.array([t[2] for t in cx["terms"]], float)
    for a in range(0, Nk, chunk):
        sl = slice(a, min(a + chunk, Nk)); ip = idp[sl]; th = TH[sl]; thp = th + thq; cs = len(th)
        P1 = coefs[None, :] * np.exp(1j * (th @ offs.T)); P2 = coefs[None, :] * np.exp(-1j * (thp @ offs.T))
        Joe = np.zeros((3, cs, no, ne), complex); Jeo = np.zeros((3, cs, ne, no), complex)
        for ti, (r, c, coef, off) in enumerate(cx["terms"]):
            for j in range(3):
                Joe[j, :, r, c] += 1j * W[ti, j] * P1[:, ti]; Jeo[j, :, c, r] += -1j * W[ti, j] * P2[:, ti]
        Uk, Vk, Up, Vp = U[sl], V[sl], U[ip], V[ip]
        A = np.matmul(np.matmul(Vp.conj().transpose(0, 2, 1)[None], Jeo), Uk[None]); B = np.matmul(np.matmul(Up.conj().transpose(0, 2, 1)[None], Joe), Vk[None])
        for m in masses:
            E = np.sqrt(s[sl] ** 2 + m * m); Ep = np.sqrt(s[ip] ** 2 + m * m)
            co, si = np.sqrt((1 + m / E) / 2), np.sqrt((1 - m / E) / 2); cop, sip = np.sqrt((1 + m / Ep) / 2), np.sqrt((1 - m / Ep) / 2)
            cc = cop[:, :, None] * co[:, None, :]; ss = sip[:, :, None] * si[:, None, :]; S = Ep[:, :, None] + E[:, None, :]
            M1 = (ss[None] * B - cc[None] * A).reshape(3, -1); M2 = (cc[None] * B - ss[None] * A).reshape(3, -1)
            for x in xs:
                w = (S / (S * S + x * qn * qn)).reshape(-1)
                bub[m][x] -= (M1.conj() * w) @ M1.T + (M2.conj() * w) @ M2.T
    return q, {m: {x: (con[m] + bub[m][x]) / (Nk * cx["vol"]) for x in xs} for m in masses}
