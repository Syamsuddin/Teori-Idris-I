"""Strong-coupling (order-zero) electrostatics on bipartite periodic cell complexes.
Conventions (frozen in prereg_KoplingKuat_K4_tahap1): rho_x = n_x - 1/2, Neel rho* = S/2,
E_C = 1/2 rho^T G rho per primitive cell (g^2 = 1). Variant I: G = pinv(L_w). Variant II: Ewald 1/(4 pi r), tinfoil.
Global orbital index: columns (even degree) first, then rows (odd degree)."""
import numpy as np, itertools, sys
from math import erfc, sqrt, pi
from scipy.special import erfc as verfc
sys.path.insert(0, "/root/claude-science-work/claude-042486f3/.cache")
import kiral_lib as KL

# ---------------- graph from a complex ----------------
def graph(cx, weights="1", classw=None):
    """bonds: list of (x, y, off, w): x = row orbital in cell 0, y = column orbital in cell `off`.
    weights: '1' all ones; 'ell' 1/length; 'class' uses classw[cls] with cls from bond_class."""
    ne, no = len(cx["cp"]), len(cx["rp"]); n = ne + no; T = cx["T"]
    seen = {};
    for (r, c, coef, off) in cx["terms"]:
        key = (ne + r, c, tuple(off))
        seen[key] = seen.get(key, 0) + 1
    bonds = []
    for (x, y, off), mult in seen.items():
        r = x - ne; ln = np.linalg.norm(cx["cp"][y] + np.array(off, float) @ T - cx["rp"][r])
        bonds.append(dict(x=x, y=y, off=np.array(off, float), mult=mult, len=ln, cls=None, w=1.0))
    pos = np.vstack([cx["cp"], cx["rp"]])
    S = np.array([1.0] * ne + [-1.0] * no)
    return dict(n=n, ne=ne, no=no, bonds=bonds, pos=pos, T=T, S=S, vol=abs(np.linalg.det(T)))

def set_weights(g, mode, classw=None, bond_class=None):
    for b in g["bonds"]:
        if mode == "1": b["w"] = 1.0
        elif mode == "ell": b["w"] = 1.0 / b["len"]
        elif mode == "class": b["w"] = float(classw[bond_class(b)])
    return g

def bloch_L(g, TH):
    TH = np.atleast_2d(TH); n = g["n"]; L = np.zeros((len(TH), n, n), complex)
    for b in g["bonds"]:
        x, y, w = b["x"], b["y"], b["w"]; ph = np.exp(1j * (TH @ b["off"]))
        L[:, x, x] += w; L[:, y, y] += w; L[:, x, y] -= w * ph; L[:, y, x] -= w * ph.conj()
    return L

def neutral_basis(n):
    Q, _ = np.linalg.qr(np.hstack([np.ones((n, 1)), np.eye(n)[:, : n - 1]])); return Q[:, 1:]

def pinv_sym(L, tol=1e-10):
    """Pseudo-inverse of a Hermitian matrix via eigh; eigenvalues below tol*max are treated as zero."""
    w, U = np.linalg.eigh(L); keep = np.abs(w) > tol * np.abs(w).max(); return (U[:, keep] / w[keep]) @ U[:, keep].conj().T

def G0_I(g):
    L0 = bloch_L(g, np.zeros(3))[0].real; return pinv_sym(L0)

# ---------------- Ewald (Bloch) for 1/(4 pi r) ----------------
def ewald_bloch(pos, T, K, alpha, include_G0_at_k0=False):
    """G[k]_{xy} = sum_R e^{i k.R} g(r_y + R - r_x), g = 1/(4 pi r), self (x=y,R=0) excluded.
    pos: (n,3) Cartesian; T rows = lattice vectors; K: (nk,3) Cartesian. At k = 0 the G = 0 term is dropped (tinfoil, neutral)."""
    K = np.atleast_2d(K); n = len(pos); V = abs(np.linalg.det(T)); B = 2 * np.pi * np.linalg.inv(T).T   # rows: reciprocal vectors
    d = pos[None, :, :] - pos[:, None, :]                       # d[x,y] = r_y - r_x
    dmax = np.abs(d).max() * np.sqrt(3); rc = 6.0 / alpha
    nmax = int(np.ceil((rc + dmax) / np.min(np.linalg.norm(T, axis=1) * 0 + 1 / np.linalg.norm(np.linalg.inv(T), axis=0)))) + 1
    rng = np.arange(-nmax, nmax + 1); Rint = np.array(list(itertools.product(rng, rng, rng)), float); R = Rint @ T
    keep = np.linalg.norm(R, axis=1) <= rc + dmax; R = R[keep]
    DR = d[None] + R[:, None, None, :]; r = np.linalg.norm(DR, axis=-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        A = np.where(r > 1e-12, verfc(alpha * r) / (4 * np.pi * r), 0.0)
    A[r > rc] = 0.0
    Greal = np.einsum("kR,Rxy->kxy", np.exp(1j * (K @ R.T)), A)
    pc = 2 * alpha * np.sqrt(38.0); kmax = np.linalg.norm(K, axis=1).max()
    mmax = int(np.ceil((pc + kmax) / np.min(1 / np.linalg.norm(np.linalg.inv(B), axis=0)))) + 1
    rng = np.arange(-mmax, mmax + 1); Gv = np.array(list(itertools.product(rng, rng, rng)), float) @ B
    Gv = Gv[np.linalg.norm(Gv, axis=1) <= pc + kmax]
    Ed = np.exp(1j * np.einsum("gi,xyi->gxy", Gv, d)).reshape(len(Gv), -1)
    P = Gv[None, :, :] - K[:, None, :]; p2 = (P ** 2).sum(-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        F = np.where(p2 > 1e-20, np.exp(-p2 / (4 * alpha ** 2)) / p2, 0.0) / V
    Grec = (F @ Ed).reshape(len(K), n, n) * np.exp(-1j * np.einsum("ki,xyi->kxy", K, d))
    G = Greal + Grec
    G[:, np.arange(n), np.arange(n)] -= alpha / (2 * np.pi ** 1.5)
    return G

# ---------------- energies, certificate, search ----------------
def energy(G, rho): return 0.5 * float(rho @ G @ rho)

def certificate(Gq_list, D, k0_index, tol0=1e-9):
    """Gq_list: (nk,n,n) Hermitian G(q); M = G - D. Returns lambda_min overall, zero counts at q=0 (neutral subspace) and elsewhere."""
    n = D.shape[0]; Q = neutral_basis(n); lmin, nz0, nzo, lmin_off = np.inf, 0, 0, np.inf
    for i, G in enumerate(Gq_list):
        M = G - D
        if i == k0_index:
            ev = np.linalg.eigvalsh(Q.T @ M.real @ Q); nz0 = int((np.abs(ev) < tol0).sum())
        else:
            ev = np.linalg.eigvalsh(M); nzo += int((np.abs(ev) < tol0).sum()); lmin_off = min(lmin_off, ev.min())
        lmin = min(lmin, ev.min())
    return dict(lmin=float(lmin), zeros_q0=nz0, zeros_other=nzo, lmin_off=float(lmin_off))

def exhaustive(G0):
    n = G0.shape[0]; combs = np.array(list(itertools.combinations(range(n), n // 2)))
    R = -0.5 * np.ones((len(combs), n)); R[np.arange(len(combs))[:, None], combs] = 0.5
    E = 0.5 * np.einsum("ci,ij,cj->c", R, G0, R)
    o = np.argsort(E); return E[o], R[o]

def supercell(g, dims):
    """Real Laplacian of a dims supercell (periodic)."""
    n = g["n"]; cells = list(itertools.product(*[range(d) for d in dims])); ci = {c: i for i, c in enumerate(cells)}
    N = n * len(cells); L = np.zeros((N, N))
    for c in cells:
        for b in g["bonds"]:
            c2 = tuple(int((c[i] + b["off"][i]) % dims[i]) for i in range(3))
            x, y, w = ci[c] * n + b["x"], ci[c2] * n + b["y"], b["w"]
            L[x, x] += w; L[y, y] += w; L[x, y] -= w; L[y, x] -= w
    S = np.tile(g["S"], len(cells)); return L, S, cells

def anneal(G, starts=32, steps=4000, seed=0, T0=None):
    rng = np.random.default_rng(seed); N = G.shape[0]; dg = np.diag(G); out = []
    for s in range(starts):
        rho = -0.5 * np.ones(N); rho[rng.permutation(N)[: N // 2]] = 0.5; phi = G @ rho
        Tt = T0 if T0 else max(1e-3, np.abs(G).max())
        for t in range(steps):
            Temp = Tt * (1e-4) ** (t / steps)
            P = np.flatnonzero(rho > 0); M = np.flatnonzero(rho < 0); x = P[rng.integers(len(P))]; y = M[rng.integers(len(M))]
            dE = 0.5 * (dg[x] + dg[y] - 2 * G[x, y]) + (phi[y] - phi[x])
            if dE < 0 or rng.random() < np.exp(-dE / Temp):
                rho[x], rho[y] = -0.5, 0.5; phi += G[:, y] - G[:, x]
        while True:                                                   # greedy descent over all swaps
            P = np.flatnonzero(rho > 0); M = np.flatnonzero(rho < 0)
            dE = 0.5 * (dg[P][:, None] + dg[M][None, :] - 2 * G[np.ix_(P, M)]) + (phi[M][None, :] - phi[P][:, None])
            i, j = np.unravel_index(np.argmin(dE), dE.shape)
            if dE[i, j] >= -1e-13: break
            x, y = P[i], M[j]; rho[x], rho[y] = -0.5, 0.5; phi += G[:, y] - G[:, x]
        out.append((energy(G, rho), rho.copy()))
    return out

def hop_gaps(g, phi):
    """Local hop gap per bond (other fluxes fixed): (1/2 - E_pm)/w, E_pm = flux from the + end to the - end."""
    res = []
    for b in g["bonds"]:
        x, y, w = b["x"], b["y"], b["w"]       # x odd (-), y even (+) in Neel
        E_pm = w * (phi[y] - phi[x]); res.append((0.5 - E_pm) / w)
    return np.array(res)

# ---------------- stage-2 pipeline (identical code for the cubic dry run and for K4) ----------------
def orbital_classes(cx, name):
    ne, no = len(cx["cp"]), len(cx["rp"])
    if name == "K4": lab = ["v"] * 4 + ["f"] * 6 + ["e"] * 6 + ["t"] * 4
    else:            lab = ["v"] + ["f"] * 3 + ["e"] * 3 + ["t"]
    assert len(lab) == ne + no; return np.array(lab)

def bond_class(lab):
    return lambda b: {"ve": "ve", "ev": "ve", "ef": "ef", "fe": "ef", "ft": "ft", "tf": "ft"}[lab[b["x"]] + lab[b["y"]]]

def lemma41(cx, npts=64, seed=3):
    rng = np.random.default_rng(seed); dev = 0.0
    for field in (False, True):
        ph = np.exp(1j * rng.uniform(0, 2 * np.pi, len(cx["terms"]))) if field else np.ones(len(cx["terms"]))
        TH = rng.uniform(0, 2 * np.pi, (npts, 3)); ne, no = len(cx["cp"]), len(cx["rp"])
        for th in TH:
            Dm = np.zeros((no, ne), complex)
            for ti, (r, c, coef, off) in enumerate(cx["terms"]): Dm[r, c] += coef * ph[ti] * np.exp(1j * th @ np.array(off, float))
            H = np.block([[np.zeros((ne, ne)), Dm.conj().T], [Dm, np.zeros((no, no))]]); w, U = np.linalg.eigh(H)
            C = (U * (0.5 * (1 - np.sign(w)))) @ U.conj().T; dev = max(dev, np.abs(np.diag(C) - 0.5).max())
    return float(dev)

def class_stats(vals, lab):
    return {c: [float(vals[lab == c].min()), float(vals[lab == c].max())] for c in ("v", "e", "f", "t")}

def run_I(cx, lab, mode, classw=None, Ngrid=16, nrand=2000, seed=11, do_cert=True, do_exh=True):
    g = KU_graph = graph(cx); set_weights(g, mode, classw, bond_class(lab))
    S = g["S"]; rs = 0.5 * S; G0 = G0_I(g); phi = G0 @ rs; E = energy(G0, rs)
    out = dict(mode=mode, classw=classw, E_C=E, phi=class_stats(phi, lab), crit=bool(np.all(S * phi > 0)), Sphi_min=float((S * phi).min()))
    pv, pf = phi[lab == "v"].mean(), phi[lab == "f"].mean(); out["ratio_fv"] = float(pf / pv)
    out["P7_dev"] = float(max(np.ptp(phi[lab == c]) for c in "vefo" if c in lab) if False else max(np.ptp(phi[lab == c]) for c in ("v", "e", "f", "t")))
    out["P7_anti"] = float(max(abs(phi[lab == "t"].mean() + pv), abs(phi[lab == "e"].mean() + pf)))
    bc = bond_class(lab); flux = {}
    for b in g["bonds"]:
        Epm = b["w"] * (phi[b["y"]] - phi[b["x"]]); flux.setdefault(bc(b), []).append(Epm)
    out["flux"] = {k: [float(min(v)), float(max(v)), len(v)] for k, v in flux.items()}
    hg = hop_gaps(g, phi); hgc = {}
    for b, h in zip(g["bonds"], hg): hgc.setdefault(bc(b), []).append(h)
    out["hop_gap"] = {k: [float(min(v)), float(max(v))] for k, v in hgc.items()}
    if do_cert:
        ax = 2 * np.pi * np.arange(Ngrid) / Ngrid; TH = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3)
        TH = np.vstack([TH, np.random.default_rng(seed).uniform(0, 2 * np.pi, (nrand, 3))]); D = np.diag(phi / rs); cert = dict(lmin=np.inf, zeros_q0=0, zeros_other=0, lmin_off=np.inf)
        for a in range(0, len(TH), 4096):
            L = bloch_L(g, TH[a:a + 4096]); Gq = np.array([pinv_sym(l) if (a + i) == 0 else np.linalg.inv(l) for i, l in enumerate(L)])
            c = certificate(Gq, D, 0 if a == 0 else -1)
            cert["lmin"] = min(cert["lmin"], c["lmin"]); cert["lmin_off"] = min(cert["lmin_off"], c["lmin_off"]); cert["zeros_q0"] += c["zeros_q0"]; cert["zeros_other"] += c["zeros_other"]
        out["cert"] = cert; out["cert_ok"] = bool(cert["lmin"] >= -1e-9 and cert["zeros_q0"] == 1 and cert["zeros_other"] == 0)
    if do_exh:
        Ex, Rx = exhaustive(G0); nmin = int((Ex < Ex[0] + 1e-9).sum()); isneel = all(np.allclose(np.abs(Rx[i] @ rs) * 4 / len(rs), 1) for i in range(nmin))
        out["exh"] = dict(n=len(Ex), E_min=float(Ex[0]), n_min=nmin, min_is_neel=bool(isneel), gap=float(Ex[nmin] - Ex[0]), E_neel_minus_min=float(E - Ex[0]))
    out["g"] = g
    return out

def run_II(cx, lab, Ngrid=12, nrand=500, seed=12, fs=(2.0, 2.5, 3.0), do_cert=True, do_exh=True):
    T = cx["T"]; pos = np.vstack([cx["cp"], cx["rp"]]); n = len(pos); S = np.array([1.0] * len(cx["cp"]) + [-1.0] * len(cx["rp"])); rs = 0.5 * S
    V = abs(np.linalg.det(T)); Es = []
    for f in fs:
        G0 = ewald_bloch(pos, T, np.zeros((1, 3)), f / V ** (1 / 3))[0]; Es.append(energy(G0.real, rs))
    G0 = ewald_bloch(pos, T, np.zeros((1, 3)), fs[1] / V ** (1 / 3))[0]; herm0 = float(np.abs(G0 - G0.conj().T).max()); G0 = G0.real
    phi = G0 @ rs; E = energy(G0, rs)
    out = dict(E_C=E, alpha_spread=float(np.ptp(Es) / abs(Es[1])), herm0=herm0, phi=class_stats(phi, lab), crit=bool(np.all(S * phi > 0)), Sphi_min=float((S * phi).min()))
    pv, pf = phi[lab == "v"].mean(), phi[lab == "f"].mean(); out["ratio_fv"] = float(pf / pv); out["absratio_fv"] = float(abs(pf) / abs(pv))
    out["P7_dev"] = float(max(np.ptp(phi[lab == c]) for c in ("v", "e", "f", "t"))); out["P7_anti"] = float(max(abs(phi[lab == "t"].mean() + pv), abs(phi[lab == "e"].mean() + pf)))
    out["mean_phi_class"] = {c: float(phi[lab == c].mean()) for c in ("v", "e", "f", "t")}
    if do_cert:
        ax = 2 * np.pi * np.arange(Ngrid) / Ngrid; TH = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3)
        TH = np.vstack([TH, np.random.default_rng(seed).uniform(0, 2 * np.pi, (nrand, 3))]); K = np.linalg.solve(T, TH.T).T
        D = np.diag(phi / rs); cert = dict(lmin=np.inf, zeros_q0=0, zeros_other=0, lmin_off=np.inf); hmax = 0.0
        for a in range(0, len(K), 256):
            Gq = ewald_bloch(pos, T, K[a:a + 256], fs[1] / V ** (1 / 3)); hmax = max(hmax, float(np.abs(Gq - Gq.conj().transpose(0, 2, 1)).max()))
            Gq = 0.5 * (Gq + Gq.conj().transpose(0, 2, 1)); c = certificate(Gq, D, 0 if a == 0 else -1)
            cert["lmin"] = min(cert["lmin"], c["lmin"]); cert["lmin_off"] = min(cert["lmin_off"], c["lmin_off"]); cert["zeros_q0"] += c["zeros_q0"]; cert["zeros_other"] += c["zeros_other"]
        cert["herm_max"] = hmax; out["cert"] = cert; out["cert_ok"] = bool(cert["lmin"] >= -1e-9 and cert["zeros_q0"] == 1 and cert["zeros_other"] == 0)
    if do_exh:
        Ex, Rx = exhaustive(G0); nmin = int((Ex < Ex[0] + 1e-9).sum()); isneel = all(np.allclose(np.abs(Rx[i] @ rs) * 4 / len(rs), 1) for i in range(nmin))
        out["exh"] = dict(n=len(Ex), E_min=float(Ex[0]), n_min=nmin, min_is_neel=bool(isneel), gap=float(Ex[nmin] - Ex[0]), E_neel_minus_min=float(E - Ex[0]))
    out["pos"], out["G0"] = pos, G0
    return out

def ewald_supercell(cx, dims, f=2.5):
    T = cx["T"]; pos = np.vstack([cx["cp"], cx["rp"]]); S = np.array([1.0] * len(cx["cp"]) + [-1.0] * len(cx["rp"]))
    cells = list(itertools.product(*[range(d) for d in dims])); P = np.vstack([pos + np.array(c, float) @ T for c in cells])
    Ts = np.diag(dims).astype(float) @ T; V = abs(np.linalg.det(Ts))
    G = ewald_bloch(P, Ts, np.zeros((1, 3)), f / V ** (1 / 3))[0].real; return G, np.tile(S, len(cells)), P

def coulomb_hops(G, S, P, rmax=1.0):
    rs = 0.5 * S; E0 = energy(G, rs); out = []
    plus = np.flatnonzero(S > 0); minus = np.flatnonzero(S < 0)
    for x in plus:
        d = np.linalg.norm(P[minus] - P[x], axis=1)
        for y in minus[d < rmax]:
            r2 = rs.copy(); r2[x], r2[y] = -0.5, 0.5; out.append((float(np.linalg.norm(P[y] - P[x])), energy(G, r2) - E0, x, y))
    return out

# ---------------- self-term and mass-form quantities (added with stage-1 v3) ----------------
def green_origin(g, Ns=(32, 48, 64), chunk=16384):
    """G_xx = Brillouin-zone mean of [L(theta)^{-1}]_xx on midpoint grids, extrapolated as G_inf + c1/N + c2/N^2."""
    vals = []
    for N in Ns:
        ax = 2 * np.pi * (np.arange(N) + 0.5) / N; TH = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3); acc = np.zeros(g["n"])
        for a in range(0, len(TH), chunk):
            Li = np.linalg.inv(bloch_L(g, TH[a:a + chunk])); acc += np.einsum("kii->i", Li).real
        vals.append(acc / len(TH))
    vals = np.array(vals); A = np.array([[1, 1 / N, 1 / N ** 2] for N in Ns]); coef = np.linalg.solve(A, vals)
    return coef[0], vals

def beta_prime(phi_prime, lab):
    m = {c: phi_prime[lab == c].mean() for c in ("v", "e", "f", "t")}
    return float((m["f"] - m["e"]) / (m["v"] - m["t"])), {"a": float(0.25 * ((m["v"] - m["t"]) + (m["f"] - m["e"]))), "b": float(0.25 * ((m["v"] - m["t"]) - (m["f"] - m["e"])))}, {c: float(v) for c, v in m.items()}
