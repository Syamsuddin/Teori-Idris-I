"""SINT-T5b: Transisi Idrisy pada integrasi akurat + uji mekanisme 2x2 (target x potensial).
Pra-registrasi: handoff/prereg_SINT_T5b.json (sha256 4a66c514)."""
import numpy as np, json, time, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from concurrent.futures import ProcessPoolExecutor

V = 12
T_END = 60.0
T_EVAL = np.round(np.arange(0.0, T_END + 1e-9, 0.25), 10)
SNAP6 = np.array([35., 40., 45., 50., 55., 60.])


def make_graph(seed):
    rng = np.random.default_rng(seed)
    E = [(i, i + 1) for i in range(V - 1)] + [(i, j) for i in range(V) for j in range(i + 2, V) if rng.random() < 0.25]
    L = np.zeros((V, V))
    for i, j in E:
        L[i, i] += 1; L[j, j] += 1; L[i, j] -= 1; L[j, i] -= 1
    lam, Q = np.linalg.eigh(L)
    return np.array(E), lam, Q


def energy(model, E, a, b):
    """a=x, b=y (target H2) atau b=w (target datar)."""
    I, J = E[:, 0], E[:, 1]
    dx = a[I] - a[J]; db = b[I] - b[J]
    if model in ("H2_sinh", "H2_quad"):
        c = 1.0 + (dx * dx + db * db) / (2.0 * b[I] * b[J])
        if model == "H2_sinh":
            return float(np.sum((c - 1.0) / 2.0))
        return float(np.sum(np.arccosh(np.maximum(c, 1.0)) ** 2) / 4.0)
    d = np.sqrt(dx * dx + db * db)
    if model == "R2_sinh":
        return float(np.sum(np.sinh(d / 2.0) ** 2))
    return float(np.sum(d * d) / 4.0)


def grad(model, E, a, b):
    I, J = E[:, 0], E[:, 1]
    dx = a[I] - a[J]; db = b[I] - b[J]
    ga = np.zeros(V); gb = np.zeros(V)
    if model in ("H2_sinh", "H2_quad"):
        yy = b[I] * b[J]; q = dx * dx + db * db
        cxi = dx / yy                       # dc/dx_i ; dc/dx_j = -cxi
        cyi = db / yy - q / (2.0 * yy * b[I])   # dc/dy_i
        cyj = -db / yy - q / (2.0 * yy * b[J])  # dc/dy_j
        if model == "H2_sinh":
            f = 0.5 * np.ones_like(dx)
        else:
            u = q / (2.0 * yy); c = 1.0 + u; d = np.arccosh(np.maximum(c, 1.0))
            ratio = np.where(u < 1e-8, 1.0 - u / 3.0, d / np.sqrt(np.maximum(c * c - 1.0, 1e-300)))
            f = 0.5 * ratio
        np.add.at(ga, I, f * cxi); np.add.at(ga, J, -f * cxi)
        np.add.at(gb, I, f * cyi); np.add.at(gb, J, f * cyj)
        return ga, gb
    d = np.sqrt(dx * dx + db * db)
    if model == "R2_sinh":
        f = 0.5 * np.where(d < 1e-8, 1.0 + d * d / 6.0, np.sinh(d) / np.maximum(d, 1e-300))
    else:
        f = 0.5 * np.ones_like(d)
    np.add.at(ga, I, f * dx); np.add.at(ga, J, -f * dx)
    np.add.at(gb, I, f * db); np.add.at(gb, J, -f * db)
    return ga, gb


def rhs_factory(model, E):
    def rhs(t, s):
        a, b, va, vb = s[:V], s[V:2 * V], s[2 * V:3 * V], s[3 * V:]
        ga, gb = grad(model, E, a, b)
        if model in ("H2_sinh", "H2_quad"):
            aa = 2 * va * vb / b - ga * b ** 2
            ab = (vb ** 2 - va ** 2) / b - gb * b ** 2
        else:
            aa = -ga; ab = -gb
        return np.concatenate([va, vb, aa, ab])
    return rhs


def total_energy(model, E, s):
    a, b, va, vb = s[:V], s[V:2 * V], s[2 * V:3 * V], s[3 * V:]
    kin = 0.5 * np.sum((va ** 2 + vb ** 2) / b ** 2) if model.startswith("H2") else 0.5 * np.sum(va ** 2 + vb ** 2)
    return kin + energy(model, E, a, b)


def init_state(model, Q, amp, pert, seed):
    q = Q[:, 1] / np.abs(Q[:, 1]).max()
    rng = np.random.default_rng(seed)
    x0 = amp * q + pert * rng.normal(size=V)
    w0 = amp * q + pert * rng.normal(size=V)
    b0 = np.exp(w0) if model.startswith("H2") else w0
    return np.concatenate([x0, b0, np.zeros(V), np.zeros(V)])


def coarse(Q, x, w):
    d = np.stack([x - x.mean(), w - w.mean()], 1)
    p = np.sum((Q.T @ d) ** 2, 1); p = p / p.sum()
    return float(p[V // 2:].sum())


def run_one(job):
    model, gseed, amp, member, rtol = job
    E, lam, Q = make_graph(gseed)
    s0 = init_state(model, Q, amp, 1e-6 if member > 0 else 0.0, 1000 + member)
    t0 = time.time()
    sol = solve_ivp(rhs_factory(model, E), (0.0, T_END), s0, method="DOP853", rtol=rtol, atol=1e-12, t_eval=T_EVAL)
    S = sol.y
    w_of = (lambda s: np.log(s[V:2 * V])) if model.startswith("H2") else (lambda s: s[V:2 * V])
    ks = np.array([coarse(Q, S[:V, k], w_of(S[:, k])) for k in range(S.shape[1])])
    Et = np.array([total_energy(model, E, S[:, k]) for k in range(S.shape[1])])
    pot = np.array([energy(model, E, S[:V, k], S[V:2 * V, k]) for k in range(S.shape[1])])
    m6 = np.isin(sol.t, SNAP6); md = sol.t >= 35.0
    return dict(model=model, gseed=gseed, amp=amp, member=member, rtol=rtol, status=int(sol.status),
                E0=float(Et[0]), drift=float(np.max(np.abs(Et - Et[0])) / Et[0]),
                k6=float(ks[m6].mean()), kd=float(ks[md].mean()), pot6=float(pot[m6].mean()),
                ymin=float(S[V:2 * V].min()) if model.startswith("H2") else None,
                nfev=int(sol.nfev), sec=round(time.time() - t0, 1))


def paper_step_error(amp, hs, tcheck=5.0):
    """Integrator skrip (setengah-tendangan kedua memakai v_{1/2}) vs DOP853 rtol 1e-12."""
    E, lam, Q = make_graph(5); model = "H2_sinh"
    s0 = init_state(model, Q, amp, 0.0, 0)
    ref = solve_ivp(rhs_factory(model, E), (0.0, tcheck), s0, method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
    out = []
    for h in hs:
        x, y, vx, vy = [s0[k * V:(k + 1) * V].copy() for k in range(4)]
        def acc(x, y, vx, vy):
            gx, gy = grad(model, E, x, y)
            return 2 * vx * vy / y - gx * y ** 2, (vy ** 2 - vx ** 2) / y - gy * y ** 2
        ax, ay = acc(x, y, vx, vy)
        for _ in range(int(round(tcheck / h))):
            vx += 0.5 * h * ax; vy += 0.5 * h * ay
            x += h * vx; y += h * vy
            ax, ay = acc(x, y, vx, vy)
            vx += 0.5 * h * ax; vy += 0.5 * h * ay
        st = np.concatenate([x, y, vx, vy])
        out.append(dict(h=h, err=float(np.linalg.norm(st - ref)), err_v=float(np.linalg.norm(st[2 * V:] - ref[2 * V:])),
                        err_x=float(np.linalg.norm(st[:2 * V] - ref[:2 * V]))))
    return out


def job_list(match):
    jobs = []
    for amp in [0.6, 1.0, 1.5, 2.0, 2.5, 3.0]:
        for mem in range(8):
            jobs.append(("H2_sinh", 5, amp, mem, 1e-11))
    for m in ["H2_quad", "R2_sinh", "R2_quad"]:
        for amp in [2.0, 3.0, match[m]]:
            for mem in range(8):
                jobs.append((m, 5, amp, mem, 1e-11))
    for amp in [2.0, 3.0]:                       # cek toleransi: anggota 0 pada rtol 1e-10
        jobs.append(("H2_sinh", 5, amp, 0, 1e-10))
    for gs in [6, 7, 8]:                          # ketahanan graf (tambahan, bukan beku)
        for amp in [0.6, 2.0, 3.0]:
            for mem in range(4):
                jobs.append(("H2_sinh", gs, amp, mem, 1e-11))
    return jobs


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "prep":
        t_start = time.time(); res = {}
        E5, lam5, Q5 = make_graph(5)
        res["graf"] = dict(nE=int(len(E5)), lam1=float(lam5[1]), lammax=float(lam5[-1]))
        inv = 1.0 / lam5[1:]
        res["garis_dasar"] = dict(acak_seragam=6 / 11, ekuipartisi=float(inv[5:].sum() / inv.sum()))
        res["orde"] = {str(a): paper_step_error(a, [0.004, 0.002, 0.001]) for a in [0.6, 2.0]}
        target = total_energy("H2_sinh", E5, init_state("H2_sinh", Q5, 3.0, 0.0, 0))
        match = {}
        for m in ["H2_quad", "R2_sinh", "R2_quad"]:
            f = lambda a: total_energy(m, E5, init_state(m, Q5, a, 0.0, 0)) - target
            match[m] = float(brentq(f, 0.05, 40.0))
        res["energi_target"] = float(target); res["amp_disamakan"] = match
        res["n_jobs"] = len(job_list(match)); res["detik"] = round(time.time() - t_start, 1)
        json.dump(res, open("t5b_prep.json", "w"), indent=1)
        print("prep:", res["n_jobs"], "run | amp disamakan", match, "| orde", {a: [round(r["err"], 9) for r in v] for a, v in res["orde"].items()}, flush=True)
    elif mode == "chunk":
        k, nch = int(sys.argv[2]), int(sys.argv[3])
        match = json.load(open("t5b_prep.json"))["amp_disamakan"]
        jobs = job_list(match)[k::nch]
        out = [run_one(j) for j in jobs]
        json.dump(out, open(f"t5b_chunk_{k}.json", "w"))
    elif mode == "merge":
        res = json.load(open("t5b_prep.json")); nch = int(sys.argv[2]); runs = []
        for k in range(nch):
            runs += json.load(open(f"t5b_chunk_{k}.json"))
        res["runs"] = runs
        json.dump(res, open("t5b_hasil.json", "w"), indent=1)
        print("merge:", len(runs), "run", flush=True)
