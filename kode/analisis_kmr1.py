"""Analisis KMR1 menurut kriteria beku (handoff/prereg_KMR1.json, sha256 f3b069d7)."""
import json, glob, os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NS = [250, 500, 1000, 2000, 4000]
EP = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28]     # grid positif
INT = list(range(1, 7))                                    # interior: 0,02 .. 0,64
R_GUE = 0.5996; THR = 0.15; NBOOT = 2000
FAMS = ["kun", "ball", "sphere"]


def load():
    D = {}
    for f in FAMS:
        rows = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, "out", f"{f}_*.json"))) if not p.endswith(".part.json")]
        rows = [r for r in rows if not r.get("placeholder")]
        D[f] = sorted(rows, key=lambda r: r["seed"])
    return D


def arrays(rows, Ekey):
    S = len(rows)
    r = np.array([[[rw["N"][str(N)]["r"][str(e)] for e in EP] for N in NS] for rw in rows])          # S x 5 x 8
    r0 = np.array([[rw["N"][str(N)]["r"]["0.0"] for N in NS] for rw in rows])
    J = np.array([[[rw["N"][str(N)]["J"][Ekey][str(e)] for e in EP] for N in NS] for rw in rows])
    return r, r0, J


def Rmap(T, valid=None):
    """T: S x 5 x 8 (nilai per benih). Kembalikan R: 5 x 8 (inf di tepi/tak-sah)."""
    S = T.shape[0]; R = np.full((len(NS), len(EP)), np.inf)
    for n in range(len(NS)):
        for k in INT:
            if valid is not None and not (valid[n, k - 1] and valid[n, k] and valid[n, k + 1]):
                continue
            slope = (T[:, n, k + 1].mean() - T[:, n, k - 1].mean()) / math.log(4)
            sd = T[:, n, k].std(ddof=1)
            R[n, k] = sd / abs(slope) if slope != 0 else np.inf
    return R


def gamma_of(R, elig):
    g = []
    x = np.log(NS)
    for k in elig:
        y = R[:, k]
        if np.any(~np.isfinite(y[1:])): g.append(np.inf); continue
        g.append(np.polyfit(x, np.log(y), 1)[0])
    return float(np.median(g)) if g else float("nan"), g


def verdict(g, lo, hi):
    if not np.isfinite(lo) and not np.isfinite(hi) and np.isnan(g): return "TAK-BERINFORMASI-SEJAK-AWAL"
    if lo >= THR: return "LUPA"
    if hi <= THR: return "INGAT"
    return "TAK-TERPUTUSKAN"


def eps_c(rmean, r0):
    """rmean: 8 (grid positif) ; r0 skalar. Interpolasi ln eps."""
    mid = 0.5 * (r0 + R_GUE); d = rmean - mid
    if d[0] >= 0: return ("<", EP[0])
    for k in range(len(EP) - 1):
        if d[k] < 0 <= d[k + 1]:
            t = -d[k] / (d[k + 1] - d[k])
            return ("=", float(math.exp(math.log(EP[k]) + t * (math.log(EP[k + 1]) - math.log(EP[k])))))
    return (">", EP[-1])


def p_fit(r, r0):
    ec = [eps_c(r[:, n, :].mean(0), r0[:, n].mean()) for n in range(len(NS))]
    pts = [(NS[n], v) for n, (s, v) in enumerate(ec) if s == "="]
    if len(pts) < 3: return float("nan"), ec
    x = np.log([a for a, _ in pts]); y = np.log([b for _, b in pts])
    return float(-np.polyfit(x, y, 1)[0]), ec


def analyse(D, Ekey="prim"):
    out = {}
    rng = np.random.default_rng(20261028)
    for f in FAMS:
        rows = D[f]; S = len(rows)
        if S == 0: continue
        r, r0, J = arrays(rows, Ekey)
        J0 = np.array([[rw["N"][str(N)]["J"][Ekey]["0.0"] for N in NS] for rw in rows])
        floor = max(1e-12, 100 * float(np.abs(J0).max()))
        above = (np.abs(J) > floor)                                  # S x 5 x 8
        valid = above.sum(0) >= math.ceil(0.8 * S)                   # 5 x 8
        TJ = np.log(np.where(above, np.abs(J), floor))
        Rr = Rmap(r); RJ = Rmap(TJ, valid)
        elig_r = [k for k in INT if Rr[0, k] <= 3]; elig_J = [k for k in INT if RJ[0, k] <= 3]
        gr, gr_list = gamma_of(Rr, elig_r); gJ, gJ_list = gamma_of(RJ, elig_J)
        p, ec = p_fit(r, r0)
        bs = {"gr": [], "gJ": [], "p": []}
        for _ in range(NBOOT):
            idx = rng.integers(0, S, S)
            Rr_b = Rmap(r[idx]); RJ_b = Rmap(TJ[idx], (above[idx].sum(0) >= math.ceil(0.8 * S)))
            bs["gr"].append(gamma_of(Rr_b, elig_r)[0] if elig_r else np.nan)
            bs["gJ"].append(gamma_of(RJ_b, elig_J)[0] if elig_J else np.nan)
            bs["p"].append(p_fit(r[idx], r0[idx])[0])
        def pct(v, q):
            # PERBAIKAN-IMPLEMENTASI (dicatat): nanpercentile berinterpolasi linear sehingga sampel bootstrap bernilai +inf
            # (kasus beku 'gamma = +tak-hingga') menjadi NaN. Kuantil peringkat-terdekat tanpa interpolasi mempertahankan +inf.
            a = np.asarray(v, float); a = a[~np.isnan(a)]
            return float(np.percentile(a, q, method="nearest")) if len(a) else float("nan")
        ci = {k: (pct(v, 5), pct(v, 95)) for k, v in bs.items()}
        def pct_lin(v, q):
            a = np.asarray(v, float); a = a[np.isfinite(a)]
            return float(np.percentile(a, q)) if len(a) == len(v) else float("nan")      # hanya bila semua hingga
        ci_lin = {k: (pct_lin(v, 5), pct_lin(v, 95)) for k, v in bs.items()}
        sign = np.sign(J)
        CJ = np.abs(sign.mean(0))                                    # 5 x 8
        eta = np.full((len(NS), len(EP)), np.nan)
        for n in range(len(NS)):
            for k in INT:
                e = (TJ[:, n, k + 1] - TJ[:, n, k - 1]) / math.log(4); eta[n, k] = float(np.median(e))
        AJ = [float(np.median(np.abs(J[:, n, 2]) / 0.04)) for n in range(len(NS))]
        dec = int(np.sum(np.abs(J[:, -1, 2]) < np.abs(J[:, 0, 2])))
        p_sign = float(sum(math.comb(S, j) for j in range(dec, S + 1)) / 2 ** S)
        ff = []
        for n, N in enumerate(NS):
            vals = []
            for rw in rows:
                pr = rw["N"][str(N)]["diag"]["pairs"]
                fr = [q["between"] / q["n_common"] for q in pr if q["n_common"] > 0]
                vals.append(np.mean(fr) if fr else np.nan)
            ff.append(float(np.nanmedian(vals)))
        WJ = [[EP[k] for k in INT if RJ[n, k] <= 1] for n in range(len(NS))]
        Wr = [[EP[k] for k in INT if Rr[n, k] <= 1] for n in range(len(NS))]
        vr = verdict(gr, *ci["gr"]) if elig_r else "TAK-BERINFORMASI-SEJAK-AWAL"
        vJ = verdict(gJ, *ci["gJ"]) if elig_J else "TAK-BERINFORMASI-SEJAK-AWAL"
        cj_ok = all(CJ[n, k] >= 0.8 for n in range(len(NS)) for k in INT if RJ[n, k] <= 1)
        sat = sum(1 for k in INT if EP[k] <= 0.32 and eta[-1, k] < 0.5) > 2.5
        out[f] = dict(S=S, floor=floor, Rr=Rr.tolist(), RJ=RJ.tolist(), Wr=Wr, WJ=WJ, elig_r=[EP[k] for k in elig_r],
                      elig_J=[EP[k] for k in elig_J], gamma_r=gr, gamma_r_list=gr_list, gamma_r_ci=ci["gr"],
                      gamma_J=gJ, gamma_J_list=gJ_list, gamma_J_ci=ci["gJ"], p=p, p_ci=ci["p"], eps_c=ec, ci_linear=ci_lin,
                      verdict_r_linear=verdict(gr, *ci_lin["gr"]) if elig_r else None,
                      verdict_J_linear=verdict(gJ, *ci_lin["gJ"]) if elig_J else None,
                      verdict_r=vr, verdict_J=vJ, CJ=CJ.tolist(), CJ_ok_in_WJ=cj_ok, eta=eta.tolist(), saturasi=bool(sat),
                      A_J=AJ, A_ratio_4000_250=AJ[-1] / AJ[0] if AJ[0] > 0 else np.nan,
                      A_ratio_4000_2000=AJ[-1] / AJ[-2] if AJ[-2] > 0 else np.nan,
                      n_turun_A=dec, p_tanda=p_sign, f_fase=ff,
                      r_mean=r.mean(0).tolist(), r0_mean=r0.mean(0).tolist(), absJ_med=np.median(np.abs(J), 0).tolist(),
                      deg_max=[float(np.median([rw["N"][str(N)]["deg_max"] for rw in rows])) for N in NS],
                      well_deg=[float(np.median([np.mean(rw["N"][str(N)]["diag"]["deg"]) for rw in rows])) for N in NS],
                      well_dist=[float(np.median([np.mean([q["d"] for q in rw["N"][str(N)]["diag"]["pairs"]]) for rw in rows])) for N in NS])
    return out


def controls(D):
    c = {}
    for f in FAMS:
        rows = D[f]
        if not rows: continue
        K1 = max(abs(rw["N"][str(N)]["J"][E]["0.0"]) for rw in rows for N in NS for E in ["prim", "far"])
        K2 = max(abs(rw["N"][str(N)]["J2"]) for rw in rows for N in NS)
        K3 = 0.0
        for rw in rows:
            for N in NS:
                for E in ["prim", "far"]:
                    for e in ["0.04", "0.32"]:
                        a = rw["N"][str(N)]["J"][E][e]; b = rw["N"][str(N)]["J"][E]["-" + e]
                        K3 = max(K3, abs(a + b) / max(abs(a), 1e-300))
        K4 = max(rw["N"][str(N)].get("K4", 0.0) for rw in rows for N in NS)
        comp = max(rw["N"][str(N)]["n_comp"] for rw in rows for N in NS)
        c[f] = dict(K1=K1, K2=K2, K3=K3, K4=K4, n_comp_maks=comp, lulus=bool(K1 < 1e-14 and K2 < 1e-14 and K3 < 1e-8 and K4 < 1e-9 and comp == 1))
    return c


if __name__ == "__main__":
    D = load()
    res = dict(kontrol=controls(D), prim=analyse(D, "prim"), far=analyse(D, "far"))
    json.dump(res, open(os.path.join(HERE, "KMR1_hasil.json"), "w"), indent=1, default=float)
    for f, v in res["prim"].items():
        print(f, "| r:", v["verdict_r"], f"gamma={v['gamma_r']:.3f} CI={np.round(v['gamma_r_ci'],3)}", "| J:", v["verdict_J"],
              f"gamma={v['gamma_J']:.3f} CI={np.round(v['gamma_J_ci'],3)}", f"| p={v['p']:.3f} CI={np.round(v['p_ci'],3)}")
