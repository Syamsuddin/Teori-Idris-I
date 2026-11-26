"""Dugaan: n=1, <N>_{v->w} = sinh^2(d_H/2), d_H = jarak Poincare antara z_v=S_v.i dan z_w=S_w.i."""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(3)
J0 = np.array([[0., -1.], [1., 0.]]); Om = J0

def mobius(S, z):
    a, b, c, d = S[0,0], S[0,1], S[1,0], S[1,1]
    return (a*z + b) / (c*z + d)

def d_hyp(z1, z2):
    return np.arccosh(1 + abs(z1 - z2)**2 / (2 * z1.imag * z2.imag))

def N_rel(Jv, Jw):
    gv, gw = -Om@Jv, -Om@Jw
    return 0.25*np.trace(gw @ np.linalg.inv(gv)) - 0.5

def rand_sl2(s):
    a, b = rng.normal(size=2)*s
    return expm(np.array([[a, b], [b, -a]]))

print(f"{'d_H':>8} {'sinh^2(d/2)':>12} {'<N> (Norma Idrisy)':>20} {'1/cosh(d/2)':>12} {'fidelitas':>10}")
for s in [0.2, 0.5, 0.8, 1.2]:
    Sv, Sw = rand_sl2(s), rand_sl2(s)
    Jv, Jw = Sv@J0@np.linalg.inv(Sv), Sw@J0@np.linalg.inv(Sw)
    zv, zw = mobius(Sv, 1j), mobius(Sw, 1j)
    d = d_hyp(zv, zw)
    N = N_rel(Jv, Jw)
    sig = lambda J: 0.5*np.linalg.inv(-Om@J)
    P = 1/np.sqrt(np.linalg.det(sig(Jv)+sig(Jw)))
    print(f"{d:8.5f} {np.sinh(d/2)**2:12.6f} {N:20.6f} {1/np.cosh(d/2):12.6f} {P:10.6f}")
