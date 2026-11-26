"""KMR1 — analisis TAMBAHAN (TIDAK dibekukan; dilabeli demikian di dokumen).
Memori DI DALAM satu realisasi: prefaktor linear a1(N)=J(0,01)/0,01, elastisitas kecil-eps (uji lema b),
stabilitas tanda lintas N, rentang linear, dan diagnostik mekanisme (derajat sumur, jarak sumur, f_fase)."""
import json, glob, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
NS = [250, 500, 1000, 2000, 4000]
EP = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28]
FAMS = ["kun", "ball", "sphere"]
FLOOR = 1e-12


def load():
    D = {}
    for f in FAMS:
        rows = []
        for p in sorted(glob.glob(os.path.join(HERE, "out", f"{f}_*.json"))):
            if p.endswith(".part.json"): continue
            r = json.load(open(p))
            if r.get("placeholder"): continue
            rows.append(r)
        D[f] = sorted(rows, key=lambda r: r["seed"])
    return D


def within(rows, Ekey="prim"):
    out = dict(seeds=[], a1=[], eta_small=[], lin_range=[], sign_keep=[], ratio=[], deg_w=[], dist_w=[], f_fase=[])
    for rw in rows:
        a1 = []; eta = []; lr = []
        for N in NS:
            Jd = rw["N"][str(N)]["J"][Ekey]
            J = np.array([Jd[str(e)] for e in EP])
            a = J[0] / EP[0]; a1.append(a)
            if abs(J[0]) > FLOOR and abs(J[1]) > FLOOR:
                eta.append(math.log(abs(J[1]) / abs(J[0])) / math.log(2))
            else:
                eta.append(float("nan"))
            ok = [e for e, j in zip(EP, J) if abs(a) > 0 and abs(j / (a * e) - 1) < 0.1]
            lr.append(max(ok) if ok else float("nan"))
        a1 = np.array(a1)
        out["seeds"].append(rw["seed"]); out["a1"].append(a1.tolist()); out["eta_small"].append(eta)
        out["lin_range"].append(lr)
        out["sign_keep"].append([bool(np.sign(x) == np.sign(a1[0])) if abs(x) > FLOOR / 0.01 else None for x in a1])
        out["ratio"].append((np.abs(a1) / abs(a1[0])).tolist() if abs(a1[0]) > 0 else [float("nan")] * len(NS))
        out["deg_w"].append([float(np.mean(rw["N"][str(N)]["diag"]["deg"])) for N in NS])
        out["dist_w"].append([float(np.mean([q["d"] for q in rw["N"][str(N)]["diag"]["pairs"]])) for N in NS])
        ff = []
        for N in NS:
            pr = rw["N"][str(N)]["diag"]["pairs"]; fr = [q["between"] / q["n_common"] for q in pr if q["n_common"] > 0]
            ff.append(float(np.mean(fr)) if fr else float("nan"))
        out["f_fase"].append(ff)
    return out


def summary(W):
    a1 = np.array(W["a1"]); ratio = np.array(W["ratio"]); eta = np.array(W["eta_small"], float)
    s = {}
    s["S"] = len(W["seeds"])
    s["ratio_med"] = [float(np.nanmedian(ratio[:, n])) for n in range(len(NS))]
    s["ratio_min"] = [float(np.nanmin(ratio[:, n])) for n in range(len(NS))]
    s["ratio_max"] = [float(np.nanmax(ratio[:, n])) for n in range(len(NS))]
    s["eta_med"] = [float(np.nanmedian(eta[:, n])) if np.any(np.isfinite(eta[:, n])) else float("nan") for n in range(len(NS))]
    s["eta_rentang"] = [float(np.nanmin(eta)), float(np.nanmax(eta))] if np.any(np.isfinite(eta)) else [float("nan")] * 2
    keep = W["sign_keep"]
    s["tanda_bertahan_4000"] = sum(1 for k in keep if k[-1] is True)
    s["tanda_terbalik_4000"] = sum(1 for k in keep if k[-1] is False)
    s["di_bawah_lantai_4000"] = sum(1 for k in keep if k[-1] is None)
    s["n_balik_lintasN"] = sum(1 for k in keep if any(v is False for v in k))
    s["sebaran_ln_a1_250"] = float(np.std(np.log(np.abs(a1[:, 0])), ddof=1))
    fin = np.abs(a1[:, -1]) > FLOOR / 0.01
    s["sebaran_ln_a1_4000"] = float(np.std(np.log(np.abs(a1[fin, -1])), ddof=1)) if fin.sum() > 2 else float("nan")
    s["deg_w_med"] = [float(np.median(np.array(W["deg_w"])[:, n])) for n in range(len(NS))]
    s["dist_w_med"] = [float(np.median(np.array(W["dist_w"])[:, n])) for n in range(len(NS))]
    s["f_fase_med"] = [float(np.nanmedian(np.array(W["f_fase"], float)[:, n])) for n in range(len(NS))]
    s["lin_range_med"] = [float(np.nanmedian(np.array(W["lin_range"], float)[:, n])) for n in range(len(NS))]
    # korelasi (dalam keluarga, lintas realisasi x N) antara ln rasio a1 dan ln (derajat sumur relatif)
    lr = []; ld = []
    for i in range(len(W["seeds"])):
        for n in range(1, len(NS)):
            if np.isfinite(ratio[i, n]) and ratio[i, n] > 0:
                lr.append(math.log(ratio[i, n])); ld.append(math.log(W["deg_w"][i][n] / W["deg_w"][i][0]))
    s["korelasi_lnrasio_lnderajat"] = float(np.corrcoef(lr, ld)[0, 1]) if len(lr) > 3 and np.std(ld) > 0 else float("nan")
    return s


if __name__ == "__main__":
    D = load(); res = {}
    for f in FAMS:
        if not D[f]: continue
        for Ekey in ["prim", "far"]:
            W = within(D[f], Ekey); res[f"{f}|{Ekey}"] = dict(rinci=W, ringkas=summary(W))
    json.dump(res, open(os.path.join(HERE, "KMR1_tambahan.json"), "w"), indent=1, default=float)
    for k, v in res.items():
        s = v["ringkas"]
        print(k, "S=", s["S"], "| rasio a1 median", np.round(s["ratio_med"], 4), "| eta", np.round(s["eta_med"], 3),
              "| tanda@4000 tetap/balik/lantai", s["tanda_bertahan_4000"], s["tanda_terbalik_4000"], s["di_bawah_lantai_4000"],
              "| deg_w", np.round(s["deg_w_med"], 1), "| dist_w", np.round(s["dist_w_med"], 2), "| r(lnrasio,lnderajat)", round(s["korelasi_lnrasio_lnderajat"], 3))
