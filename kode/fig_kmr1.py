import json, numpy as np, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter
apply_figure_style(sizes=(8, 7, 6))
DK = "#08519c"; GRN = "#238b45"; GOLD = "#e08214"; GREY = "#555555"; LG = "#bdbdbd"
FC = {"kun": DK, "ball": GRN, "sphere": GOLD}
FL = {"kun": "akresi kun (utama)", "ball": "bola kulit-demi-kulit", "sphere": "bola-permukaan dihaluskan"}
NS = [250, 500, 1000, 2000, 4000]; EP = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28]
H = json.load(open("kmr1/KMR1_hasil.json")); T = json.load(open("kmr1/KMR1_tambahan.json"))
P = H["prim"]
c = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")

fig = plt.figure(figsize=(13.2, 8.6))
gs = fig.add_gridspec(2, 3, wspace=0.36, hspace=0.52, left=0.06, right=0.985, top=0.89, bottom=0.15)
ax = [[fig.add_subplot(gs[i, j]) for j in range(3)] for i in range(2)]
(aA, aB, aC), (aD, aE, aF) = ax

# ---- a: <r>(eps) kun per N ----
blues = mpl.colormaps["Blues"](np.linspace(0.35, 1.0, len(NS)))
v = P["kun"]
for n, N in enumerate(NS):
    y = [v["r0_mean"][n]] + list(v["r_mean"][n]); x = [0.005] + EP
    aA.plot(x, y, "-o", color=blues[n], lw=1.4, ms=3.2, zorder=3)
    s, ec = v["eps_c"][n]
    aA.plot([ec], [0.5 * (v["r0_mean"][n] + 0.5996)], marker="|", ms=10, mew=1.8, color=blues[n], zorder=5)
    aA.plot([], [], "-o", color=blues[n], lw=1.4, ms=3.2, label=f"$N={N}$")
for yv, lab, xx, va, dy in [(0.5307, "GOE (waktu simetris)", 0.12, "top", -0.0015), (0.5996, "GUE (waktu pecah)", 0.0056, "bottom", 0.0015)]:
    aA.axhline(yv, color=GREY, lw=0.8, ls="--", zorder=1)
    aA.text(xx, yv + dy, lab, fontsize=6, color=GREY, va=va)
aA.legend(loc="lower right", frameon=False, fontsize=6, bbox_to_anchor=(1.0, 0.12), handlelength=1.6)
aA.set_xscale("log"); aA.set_xlim(0.0045, 3.6); aA.set_ylim(0.515, 0.62)
aA.set_xticks([0.005, 0.01, 0.1, 1]); aA.set_xticklabels(["0", "0,01", "0,1", "1"]); aA.xaxis.set_minor_formatter(NullFormatter())
aA.set_xlabel("kemiringan $\\varepsilon$ (0 digambar di kiri)"); aA.set_ylabel("rasio jarak-tingkat $\\langle r\\rangle$")
aA.set_title("Krosover spektrum bergeser ke kemiringan lebih kecil", loc="left")

# ---- b: eps_c(N) tiga keluarga ----
xN = np.array(NS, float)
for f in ["sphere", "ball", "kun"]:
    ec = np.array([e for s, e in P[f]["eps_c"]]); p = P[f]["p"]; lo, hi = P[f]["p_ci"]
    aB.plot(xN, ec, "o", color=FC[f], ms=5, zorder=4)
    b = np.polyfit(np.log(xN), np.log(ec), 1)
    aB.plot(xN, np.exp(np.polyval(b, np.log(xN))), "-", color=FC[f], lw=1.6 if f == "kun" else 1.1, zorder=3)
    aB.text(4400, {"kun": 0.027, "ball": 0.0168, "sphere": 0.0104}[f], f"{FL[f].split(' (')[0]}\n$p={c(p)}$ [{c(lo)}; {c(hi)}]", color=FC[f], fontsize=6, va="center", ha="left")
for pp, lab, y0 in [(0.25, "$N^{-1/4}$ (ambang lema c1)", 0.075), (0.5, "$N^{-1/2}$", 0.11)]:
    aB.plot(xN, y0 * (xN / 250) ** (-pp), ":", color=GREY, lw=0.9, zorder=1)
    aB.text(262, y0 * 1.1, lab, fontsize=6, color=GREY, va="bottom")
aB.set_xscale("log"); aB.set_yscale("log"); aB.set_xlim(200, 30000); aB.set_ylim(0.008, 0.2)
aB.set_xticks([250, 1000, 4000]); aB.set_xticklabels(["250", "1k", "4k"]); aB.xaxis.set_minor_formatter(NullFormatter())
aB.set_yticks([0.01, 0.03, 0.1]); aB.set_yticklabels(["0,01", "0,03", "0,1"]); aB.yaxis.set_minor_formatter(NullFormatter())
aB.set_xlabel("ukuran substrat $N$"); aB.set_ylabel("skala krosover $\\varepsilon_c$")
aB.set_title("Skala krosover menyusut $\\propto N^{-p}$, $p>1/4$", loc="left")

# ---- c: R_r(N) per eps (kun) ----
R = np.array(v["Rr"]); marks = {0.02: "o", 0.04: "s", 0.08: "^", 0.16: "D"}
for e, mk in marks.items():
    k = EP.index(e); y = np.clip(R[:, k], 0, 60)
    col = DK if e < 0.1 else GOLD
    aC.plot(xN, y, "-" + mk, color=col, lw=1.3, ms=4.2, mfc="white" if e == 0.16 else col, zorder=3)
    aC.text(4400, y[-1] * (1.0 if e != 0.04 else 1.12), f"$\\varepsilon={c(e)}$", color=col, fontsize=6, va="center", ha="left")
aC.axhline(1.0, color=GREY, lw=0.9, ls="--", zorder=1)
aC.text(1150, 1.12, "$R=1$: terbaca dalam faktor $e$", fontsize=6, color=GREY, va="bottom")
aC.set_xscale("log"); aC.set_yscale("log"); aC.set_xlim(200, 9000); aC.set_ylim(0.12, 60)
aC.set_xticks([250, 1000, 4000]); aC.set_xticklabels(["250", "1k", "4k"]); aC.xaxis.set_minor_formatter(NullFormatter())
aC.set_yticks([0.2, 1, 10]); aC.set_yticklabels(["0,2", "1", "10"]); aC.yaxis.set_minor_formatter(NullFormatter())
aC.set_xlabel("ukuran substrat $N$"); aC.set_ylabel("ketakpastian $\\ln\\varepsilon$ dari satu realisasi, $R$")
aC.set_title("Di bawah krosover makin terbaca; di atasnya terlupa", loc="left")

# ---- d: R_J(N) eps=0,04, tiga keluarga ----
k = EP.index(0.04)
for f in ["sphere", "ball", "kun"]:
    y = np.array(P[f]["RJ"])[:, k]; fin = np.isfinite(y)
    aD.plot(xN[fin], y[fin], "-o", color=FC[f], lw=1.8 if f == "kun" else 1.2, ms=4.5, zorder=4)
    if (~fin).any():
        aD.plot(xN[~fin], [30] * (~fin).sum(), "^", color=FC[f], ms=6, zorder=4)
        aD.text(1700, 40, "di bawah lantai numerik\n($|J|<10^{-12}$)", fontsize=6, color=FC[f], ha="center", va="bottom")
    lab = {"kun": f"kun: {P[f]['verdict_J'].lower()}", "ball": f"bola: {P[f]['verdict_J'].lower()}", "sphere": f"dihaluskan: {P[f]['verdict_J'].lower()}*"}[f]
    yl = y[fin][-1] if fin.any() else 30
    aD.text(4400 if fin[-1] else 420, (yl if fin[-1] else 7.5) * (1.0 if f != "ball" else 0.9), lab, color=FC[f], fontsize=6, va="center", ha="left")
aD.axhline(1.0, color=GREY, lw=0.9, ls="--", zorder=1)
aD.set_xscale("log"); aD.set_yscale("log"); aD.set_xlim(200, 30000); aD.set_ylim(0.3, 150)
aD.set_xticks([250, 1000, 4000]); aD.set_xticklabels(["250", "1k", "4k"]); aD.xaxis.set_minor_formatter(NullFormatter())
aD.set_yticks([0.5, 1, 3, 10, 30]); aD.set_yticklabels(["0,5", "1", "3", "10", "30"]); aD.yaxis.set_minor_formatter(NullFormatter())
aD.set_xlabel("ukuran substrat $N$"); aD.set_ylabel("ketakpastian $\\ln\\varepsilon$ dari satu $J$, $R$")
aD.set_title("Keterbacaan $\\varepsilon$ dari satu $J$ bergantung cara tumbuh", loc="left")

# ---- e: a1(N)/a1(250) per realisasi (TAMBAHAN, tak dibekukan) ----
for f in ["sphere", "ball", "kun"]:
    W = T[f + "|prim"]["rinci"]; rat = np.array(W["ratio"], float)
    for row in rat:
        y = np.where(row > 1e-14, row, np.nan)
        aE.plot(xN, y, "-", color=FC[f], lw=0.6, alpha=0.35, zorder=2)
    med = np.nanmedian(np.where(rat > 1e-14, rat, np.nan), 0)
    aE.plot(xN, med, "-o", color=FC[f], lw=1.8, ms=4, zorder=4)
aE.text(4400, 2.6, "bola: tetap", color=GRN, fontsize=6, va="center", ha="left")
aE.text(4400, 0.012, "kun: melemah\n(derajat sumur\n10 → 43)", color=DK, fontsize=6, va="center", ha="left")
aE.text(240, 3e-12, "dihaluskan: sumur\nmenjauh (jarak 2 → 8)", color=GOLD, fontsize=6, va="center", ha="left")
aE.set_xscale("log"); aE.set_yscale("log"); aE.set_xlim(200, 30000); aE.set_ylim(1e-15, 30)
aE.set_xticks([250, 1000, 4000]); aE.set_xticklabels(["250", "1k", "4k"]); aE.xaxis.set_minor_formatter(NullFormatter())
aE.set_yticks([1e-12, 1e-8, 1e-4, 1]); aE.set_yticklabels(["$10^{-12}$", "$10^{-8}$", "$10^{-4}$", "1"]); aE.yaxis.set_minor_formatter(NullFormatter())
aE.set_xlabel("ukuran substrat $N$"); aE.set_ylabel("kuat jejak relatif $a_1(N)/a_1(250)$")
aE.set_title("Dalam satu semesta, jejak awet hanya bila sekitarnya membeku", loc="left")

# ---- f: C_J(N) koherensi tanda antar-realisasi ----
off = {"kun": -0.05, "ball": 0.0, "sphere": 0.05}
for f in ["sphere", "ball", "kun"]:
    y = np.array(P[f]["CJ"])[:, k]
    aF.plot(np.arange(5) + off[f] * 4, y, "o", color=FC[f], ms=5.5, zorder=4)
    aF.plot(np.arange(5) + off[f] * 4, y, "-", color=FC[f], lw=0.8, alpha=0.6, zorder=3)
aF.axhline(0.8, color=GREY, lw=0.9, ls="--", zorder=1)
aF.text(-0.35, 0.83, "syarat beku P-b: $C_J\\geq0{,}8$", fontsize=6, color=GREY, va="bottom")
for f, yy in [("kun", 0.70), ("ball", 0.64), ("sphere", 0.58)]:
    aF.text(4.35, yy, FL[f].split(" (")[0], color=FC[f], fontsize=6, ha="right", va="center")
aF.set_xticks(range(5)); aF.set_xticklabels(["250", "500", "1k", "2k", "4k"]); aF.set_xlim(-0.45, 4.45); aF.set_ylim(-0.05, 1.05)
aF.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0]); aF.set_yticklabels(["0", "0,2", "0,4", "0,6", "0,8", "1"])
aF.set_xlabel("ukuran substrat $N$"); aF.set_ylabel("koherensi tanda $J$ antar-realisasi, $C_J$")
aF.set_title("Tanda $J$ untuk kemiringan yang sama tidak universal", loc="left")

for a_, L in [(aA, "a"), (aB, "b"), (aC, "c"), (aD, "d"), (aE, "e"), (aF, "f")]:
    panel_letter(a_, L)
fig.suptitle("KMR1: kemiringan diingat, tetapi bukan sebagai angka universal — spektrum membacanya di jendela yang bergeser, "
             "$J$ menyimpannya bersama struktur lokasi generasi", x=0.06, ha="left", fontsize=8, fontweight="bold", y=0.975)
cap = ("Operator $H(\\varepsilon)=L_{\\rm sym}+i\\varepsilon K_n$, fase seragam $\\arctan\\varepsilon$ per sisi berorientasi-lahir. 10 realisasi per keluarga; "
       "sumur generasi (indeks sama) dipilih pada $N{=}250$ dan dipertahankan. a: keluarga kun, rerata 10 realisasi; garis tegak pendek = $\\varepsilon_c(N)$. "
       "b: $\\varepsilon_c$ = titik tengah antara $\\langle r\\rangle(0)$ dan GUE; kurung = selang bootstrap 5–95% atas realisasi. "
       "c, d: $R$ = sebaran antar-realisasi dibagi kemiringan kurva rerata (metrik beku); $R{=}\\infty$ digambar di atas sumbu. "
       "d–f: energi Schur primer, $\\varepsilon{=}0{,}04$ (d, f). e: analisis TAMBAHAN yang tidak dibekukan; garis tipis = realisasi, tebal = median; "
       "$a_1=J(0{,}01)/0{,}01$; elastisitas kecil-$\\varepsilon$ ($0{,}01\\to0{,}02$) $=1{,}000\\pm0{,}005$ di semua realisasi di atas lantai, menyimpang di $\\varepsilon\\geq0{,}32$ (rezim jenuh). "
       "*Vonis LUPA memakai kuantil bootstrap peringkat-terdekat (diubah setelah data terlihat); interpolasi linear mengubah sampel $\\gamma=+\\infty$ menjadi NaN dan memberi TAK-TERPUTUSKAN; ke-2000 sampel bernilai $+\\infty$. "
       "f: $C_J=|\\overline{\\mathrm{sign}\\,J}|$ atas 10 realisasi. Pra-registrasi prereg_KMR1.json (sha256 f3b069d7).")
import textwrap
cap = "\n".join(textwrap.wrap(cap, 235))
fig.text(0.06, 0.012, cap, ha="left", va="bottom", fontsize=5.4, color="#222")
fig._suptitle.set_wrap(True)
fig.savefig("kmr1/KMR1_vonis.png", dpi=200, bbox_inches=None, facecolor="white")
r_ = fig.canvas.get_renderer()
tx = [(t, t.get_window_extent(r_)) for t in fig.findobj(mpl.text.Text) if t.get_text().strip() and t.get_visible()]
tl = {t for a_ in fig.axes for t in a_.get_xticklabels() + a_.get_yticklabels()}
ov = [(a.get_text()[:18], b.get_text()[:18]) for i, (a, ba) in enumerate(tx) for b, bb in tx[i + 1:]
      if ba.overlaps(bb) and a.get_text() != b.get_text() and not ((a in tl) and (b in tl))]
out = [t.get_text()[:16] for t, b in tx if not (b.x0 >= -1 and b.y0 >= -1 and b.x1 <= fig.bbox.x1 + 1 and b.y1 <= fig.bbox.y1 + 1)]
print("overlap:", [o for o in ov if "mathdefault" not in o[0] and "mathdefault" not in o[1]][:12])
print("luar:", out)
