"""Domain walls between the two Neel vacua (order-zero strong coupling). Reuses kuat_lib conventions."""
import numpy as np, sys
sys.path.insert(0, "/root/claude-science-work/claude-042486f3/.cache")
import kuat_lib as KU

def thetas(L): return np.array([[2 * np.pi * j / L, 0.0, 0.0] for j in range(L)])

def G_bloch_I(g, L):
    out = []
    for j, Lq in enumerate(KU.bloch_L(g, thetas(L))):
        out.append(KU.pinv_sym(Lq) if j == 0 else np.linalg.inv(Lq))
    return np.array(out)

def G_bloch_II(cx, L, f=2.5):
    T = cx["T"]; pos = np.vstack([cx["cp"], cx["rp"]]); V = abs(np.linalg.det(T))
    K = np.linalg.solve(T, thetas(L).T).T; G = KU.ewald_bloch(pos, T, K, f / V ** (1 / 3))
    return 0.5 * (G + G.conj().transpose(0, 2, 1))

def energy_bloch(Gk, rho):
    """rho: (L, n) charges per cell along the supercell axis; Gk: (L, n, n)."""
    L = rho.shape[0]; th = thetas(L)[:, 0]
    rh = np.einsum("jm,mx->jx", np.exp(-1j * np.outer(th, np.arange(L))), rho)
    return float(np.real(np.einsum("jx,jxy,jy->", rh.conj(), Gk, rh)) / (2 * L))

def G_supercell(Gk):
    """Real-space supercell matrix G[(m,x),(m',y)] = (1/L) sum_j G(theta_j) e^{-i theta_j (m'-m)}."""
    L, n, _ = Gk.shape; th = thetas(L)[:, 0]; M = np.zeros((L * n, L * n))
    for m in range(L):
        for mp in range(L):
            M[m * n:(m + 1) * n, mp * n:(mp + 1) * n] = np.real(np.einsum("j,jxy->xy", np.exp(-1j * th * (mp - m)), Gk)) / L
    return M

def wall_rho(S, L):
    rs = 0.5 * S; return np.array([rs if m < L // 2 else -rs for m in range(L)])

def anneal_free(G, rho0, free, n, starts=16, steps=20000, seed=0, pflip=0.1):
    """Annealing restricted to `free` orbitals. Moves: pair swap (+,-) or sign flip of one whole free cell (cell = n consecutive orbitals,
    neutral, so the flip conserves charge). Then greedy descent over both move types."""
    rng = np.random.default_rng(seed); dg = np.diag(G); out = []; fr = np.flatnonzero(free)
    cells = [np.arange(m * n, (m + 1) * n) for m in range(len(rho0) // n) if free[m * n:(m + 1) * n].all()]
    def dE_flip(rho, phi, c):
        d = -2 * rho[c]; return float(d @ phi[c] + 0.5 * d @ G[np.ix_(c, c)] @ d)
    for s in range(starts):
        rho = rho0.copy(); vals = rho[fr].copy(); rng.shuffle(vals); rho[fr] = vals; phi = G @ rho
        Tt = max(1e-3, np.abs(G).max())
        for t in range(steps):
            Temp = Tt * (1e-4) ** (t / steps)
            if cells and rng.random() < pflip:
                c = cells[rng.integers(len(cells))]; dE = dE_flip(rho, phi, c)
                if dE < 0 or rng.random() < np.exp(-dE / Temp):
                    d = -2 * rho[c]; rho[c] = -rho[c]; phi += G[:, c] @ d
                continue
            P = fr[rho[fr] > 0]; M = fr[rho[fr] < 0]; x = P[rng.integers(len(P))]; y = M[rng.integers(len(M))]
            dE = 0.5 * (dg[x] + dg[y] - 2 * G[x, y]) + (phi[y] - phi[x])
            if dE < 0 or rng.random() < np.exp(-dE / Temp):
                rho[x], rho[y] = -0.5, 0.5; phi += G[:, y] - G[:, x]
        while True:
            P = fr[rho[fr] > 0]; M = fr[rho[fr] < 0]
            dE = 0.5 * (dg[P][:, None] + dg[M][None, :] - 2 * G[np.ix_(P, M)]) + (phi[M][None, :] - phi[P][:, None])
            i, j = np.unravel_index(np.argmin(dE), dE.shape); best = dE[i, j]
            fl = [dE_flip(rho, phi, c) for c in cells]
            if cells and min(fl) < best:
                if min(fl) >= -1e-13: break
                c = cells[int(np.argmin(fl))]; d = -2 * rho[c]; rho[c] = -rho[c]; phi += G[:, c] @ d; continue
            if best >= -1e-13: break
            x, y = P[i], M[j]; rho[x], rho[y] = -0.5, 0.5; phi += G[:, y] - G[:, x]
        out.append((0.5 * float(rho @ G @ rho), rho.copy()))
    return out
