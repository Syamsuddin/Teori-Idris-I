import os, sys, numpy as np
C = os.environ["CS_WORKDIR"] + "/.cache/"; sys.path.insert(0, C + "cp"); sys.path.insert(0, C)
import cp_lib as cp
T = 72
C0 = np.diag([1.0] * 10 + [0.0] * 10); S = np.array([1.0] * 10 + [-1.0] * 10)
CLS = dict(v=[0, 1, 2, 3], f=[4, 5, 6, 7, 8, 9], e=[10, 11, 12, 13, 14, 15], t=[16, 17, 18, 19])
def half_grid(N):
    a, b, c = np.meshgrid(np.arange(N // 2), np.arange(N), np.arange(N), indexing="ij")
    return (2 * np.pi * np.stack([a, b, c], -1).reshape(-1, 3) + np.pi) / N
def occ_direct(th, T=T):
    """n_x(t) for one q by direct evolution C(t) = V^t C0 V^-t, V = Z diag(w) Z^dagger (w = -exp(-i eps); the sign cancels)."""
    Z, eps, U, W, UW = cp.heff_disc(th)
    t = np.arange(T + 1)[:, None]; P = np.exp(-1j * eps[None, :] * t)
    M = Z.conj().T @ C0 @ Z; Y = Z[None, :, :] * P[:, None, :]
    return np.sum((Y @ M) * Y.conj(), axis=2).real   # same formula as the einsum; BLAS matmul (changed 19 Dec before any lattice value was read)
def occ_ldos(th, T=T):
    """Lemma 76 route: n_x(t) = 1/2 + 1/2 S_x sum_a |Z_xa|^2 cos(2 eps_a t)."""
    Z, eps, U, W, UW = cp.heff_disc(th)
    t = np.arange(T + 1)[:, None]
    return 0.5 + 0.5 * S[None, :] * np.einsum("xa,ta->tx", np.abs(Z) ** 2, np.cos(2 * eps[None, :] * t))
def alpha_est(d, T=T, t0s=(12, 14, 17, 20, 24, 29, 35, 42, 48)):
    """Frozen exponent estimator: RMS over [t0, 1.5 t0), least-squares slope of ln A vs ln tc."""
    A = []; tc = []
    for t0 in t0s:
        t1 = min(int(np.ceil(1.5 * t0)), T + 1); seg = d[t0:t1]
        A.append(np.sqrt(np.mean(seg ** 2))); tc.append(np.sqrt(t0 * (t1 - 1)))
    return float(-np.polyfit(np.log(tc), np.log(A), 1)[0]), np.array(tc), np.array(A)
