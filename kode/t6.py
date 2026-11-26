"""SINT-T6: ireversibilitas 'dari pertumbuhan' vs asimetri protokol. Pra-registrasi handoff/prereg_SINT_T6.json (sha256 00e93fe9)."""
import numpy as np, json, sys
from scipy.integrate import solve_ivp


def hyper_rand(rng, z0, s):
    th = rng.uniform(0, 2 * np.pi); r = s * abs(rng.normal())
    u = np.tanh(r / 2) * np.exp(1j * th); z = 1j * (1 + u) / (1 - u)
    return z0.real + z0.imag * z.real + 1j * z0.imag * z.imag


def build(seed):
    rng = np.random.default_rng(seed)
    z = [hyper_rand(rng, 1j, 0.8) for _ in range(10)]
    E = [(k, j) for k in range(10) for j in range(k) if rng.random() < 0.4]
    if not E: E = [(1, 0)]
    births = []
    for tk in [3., 6., 9., 12., 15., 18.]:
        nV = 10 + len(births)
        nb = list(rng.choice(nV, 2, replace=False))
        births.append((tk, hyper_rand(rng, 1j, 0.8), [int(j) for j in nb]))
    return np.array([w.real for w in z]), np.array([w.imag for w in z]), E, births


def accel(x, y, vx, vy, E):
    V = len(x); gx = np.zeros(V); gy = np.zeros(V)
    if E:
        I, J = np.array(E).T; dx = x[I] - x[J]; dy = y[I] - y[J]; q = dx * dx + dy * dy; yy = y[I] * y[J]
        np.add.at(gx, I, dx / (2 * yy)); np.add.at(gx, J, -dx / (2 * yy))
        np.add.at(gy, I, dy / (2 * yy) - q / (4 * yy * y[I])); np.add.at(gy, J, -dy / (2 * yy) - q / (4 * yy * y[J]))
    return 2 * vx * vy / y - gx * y ** 2, (vy ** 2 - vx ** 2) / y - gy * y ** 2


def flow(state, E, T, integ, dt=0.002):
    x, y, vx, vy = [a.copy() for a in state]; V = len(x)
    if T <= 0: return [x, y, vx, vy]
    if integ == "dop":
        def rhs(t, s):
            ax, ay = accel(s[:V], s[V:2 * V], s[2 * V:3 * V], s[3 * V:], E)
            return np.concatenate([s[2 * V:3 * V], s[3 * V:], ax, ay])
        sol = solve_ivp(rhs, (0, T), np.concatenate([x, y, vx, vy]), method="DOP853", rtol=1e-12, atol=1e-13)
        s = sol.y[:, -1]; return [s[:V], s[V:2 * V], s[2 * V:3 * V], s[3 * V:]]
    n = int(round(T / dt)); ax, ay = accel(x, y, vx, vy, E)
    for _ in range(n):                                   # integrator skrip (setengah-tendangan kedua memakai v_{1/2})
        vx += 0.5 * dt * ax; vy += 0.5 * dt * ay; x += dt * vx; y += dt * vy; y = np.maximum(y, 1e-4)
        ax, ay = accel(x, y, vx, vy, E); vx += 0.5 * dt * ax; vy += 0.5 * dt * ay
    return [x, y, vx, vy]


def run(seed, proto, integ):
    x0, y0, E0, births = build(seed); E = list(E0)
    st = [x0.copy(), y0.copy(), np.zeros(10), np.zeros(10)]; t = 0.0
    evts = births if proto != "tetap" else []
    for tk, zk, nb in evts:                              # maju dengan kelahiran
        st = flow(st, E, tk - t, integ); t = tk
        st = [np.append(st[0], zk.real), np.append(st[1], zk.imag), np.append(st[2], 0.), np.append(st[3], 0.)]
        k = len(st[0]) - 1; E = E + [(k, j) for j in nb]
    st = flow(st, E, 20.0 - t, integ)
    st[2] = -st[2]; st[3] = -st[3]                       # balik kecepatan
    born = 0.0
    if proto == "cermin":
        s = 0.0
        for tk, zk, nb in reversed(evts):
            st = flow(st, E, (20.0 - tk) - s, integ); s = 20.0 - tk
            k = len(st[0]) - 1
            born = max(born, float(np.hypot(st[0][k] - zk.real, np.log(st[1][k] / zk.imag)) + np.hypot(st[2][k], st[3][k])))
            st = [a[:-1] for a in st]; E = [e for e in E if k not in e]
        st = flow(st, E, 20.0 - s, integ)
    else:
        st = flow(st, E, 20.0, integ)
    err = float(np.sqrt(np.mean((st[0][:10] - x0) ** 2 + (np.log(st[1][:10]) - np.log(y0)) ** 2)))
    return dict(err=err, born=born)


if __name__ == "__main__":
    out = {}
    for sd in [11, 12, 13, 14, 15]:
        for proto in ["tetap", "tumbuh", "cermin"]:
            for integ in ["dop", "skrip"]:
                r = run(sd, proto, integ); out[f"{sd}|{proto}|{integ}"] = r
                print(sd, proto, integ, f"galat={r['err']:.2e} lahir={r['born']:.1e}", flush=True)
    json.dump(out, open("t6_hasil.json", "w"), indent=1)
