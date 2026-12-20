"""Stage A of the primordial-spectrum test: spectral dimension and vacuum-spectrum tilt from a dispersion relation.
K4 crystal: lattice vectors are the rows of Tm (Cartesian, cubic cell side 2, primitive cell volume 4); theta = Tm q."""
import os, sys, numpy as np, itertools
sys.path.insert(0, os.environ["CS_WORKDIR"] + "/.cache/relaks"); import cepat_lib as cl
Tm = np.array([[-1, 1, 1], [-1, 1, -1], [1, 1, -1]], float); ELL = 1 / np.sqrt(2)
B = 2 * np.pi * np.linalg.inv(Tm)                    # columns: reciprocal basis vectors
GS = np.array([B @ np.array(n, float) for n in itertools.product(range(-2, 3), repeat=3) if any(n)])
def fib_dirs(n):
    i = np.arange(n) + 0.5; z = 1 - 2 * i / n; ph = np.pi * (1 + 5 ** 0.5) * i; r = np.sqrt(1 - z * z); return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)
def k_bz(nh, G=None):
    """Distance from Gamma to the first-zone boundary along unit vectors nh (rows)."""
    G = GS if G is None else G; d = nh @ G.T; g2 = (G ** 2).sum(1)[None, :]; return np.where(d > 1e-12, g2 / (2 * np.where(d > 1e-12, d, 1)), np.inf).min(1)
def in_bz(q, G=None):
    G = GS if G is None else G; return np.all(q @ G.T <= (G ** 2).sum(1)[None, :] / 2 + 1e-12, axis=1)
def bands_k4(q):
    """Gapless branches of the D2 walk at Cartesian q (rows): lowest scalar band, and the two photon bands. Returns dict of arrays."""
    es, eg, eu = cl.eps_sgu(q @ Tm.T); return dict(skalar=es[:, 0], foton1=eg[:, 0], foton2=eg[:, 1])
def bands_sc(q):      # simple cubic control, lattice constant 1: omega = 2 sqrt(sum sin^2(q_i / 2))
    return dict(sc=2 * np.sqrt((np.sin(q / 2) ** 2).sum(1)))
G_SC = np.array([2 * np.pi * np.array(n, float) for n in itertools.product(range(-2, 3), repeat=3) if any(n)])
def ray_scan(bands, dirs, G=None, nk=400, fmin=1e-3, h=1e-4):
    """Along each direction: k log-spaced from fmin * k_BZ to k_BZ; tilt T = 3 - dln(omega)/dln(k) by central difference in ln k (one-sided at the zone boundary).
    Returns k [nd, nk], dict omega [nd, nk], dict T [nd, nk]."""
    kb = k_bz(dirs, G); f = np.logspace(np.log10(fmin), 0, nk); k = kb[:, None] * f[None, :]
    def ev(kk): return bands((kk[:, :, None] * dirs[:, None, :]).reshape(-1, 3))
    w0 = ev(k); wm = ev(k * np.exp(-h)); wp = ev(np.minimum(k * np.exp(h), kb[:, None])); den = np.log(np.minimum(k * np.exp(h), kb[:, None])) - np.log(k * np.exp(-h))
    om = {b: w0[b].reshape(k.shape) for b in w0}; T = {b: 3 - (np.log(wp[b]) - np.log(wm[b])).reshape(k.shape) / den for b in w0}
    return k, om, T
def longest_flat(k, T, tol=0.1):
    """Largest log10-width of a contiguous k-interval along one ray on which |T| <= tol; maximum over rays."""
    best = 0.0; start = None
    for i in range(T.shape[0]):
        ok = np.abs(T[i]) <= tol; j = 0
        while j < len(ok):
            if ok[j]:
                a = j
                while j + 1 < len(ok) and ok[j + 1]: j += 1
                wdt = float(np.log10(k[i, j] / k[i, a]))
                if wdt > best: best, start = wdt, float(k[i, a])
            j += 1
    return best, start
def ds_from_samples(eps, weights, s):
    """Spatial spectral dimension d_s(s) = -2 dlnP/dlns = 2 s <eps^2 exp(-s eps^2)> / <exp(-s eps^2)>."""
    out = []
    for si in np.atleast_1d(s):
        w = weights * np.exp(-si * eps ** 2); out.append(2 * si * (w * eps ** 2).sum() / w.sum())
    return np.array(out)
def ac_omega(k): return k * np.sqrt(1 + k ** 4)        # Amelino-Camelia et al. dispersion, units of the UV scale
def ac_ds(s):
    k = np.logspace(-8, 6, 400001); x = np.log(k); w2 = ac_omega(k) ** 2; out = []
    for si in np.atleast_1d(s):
        f = k ** 3 * np.exp(-si * w2); out.append(2 * si * np.trapezoid(f * w2, x) / np.trapezoid(f, x))
    return np.array(out)
