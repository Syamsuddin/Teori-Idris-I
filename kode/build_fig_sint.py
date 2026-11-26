import json, numpy as np, matplotlib as mpl, matplotlib.pyplot as plt, sys
from matplotlib.ticker import NullFormatter
sys.path.insert(0, "sintesis")
apply_figure_style(sizes=(8, 7, 6))
GRN = "#238b45"; BLU = "#4292c6"; RED = "#c44e52"; GOLD = "#e08214"; DK = "#08519c"; GREY = "#555555"; PUR = "#8856a7"; LG = "#bdbdbd"
c = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")

R = json.load(open("sintesis/t5b_hasil.json")); runs = R["runs"]
T5L = json.load(open("handoff/SINT_T5.json"))
T5C = json.load(open("handoff/SINT_T5c.json"))
T2J = json.load(open("handoff/SINT_T2.json"))["faktorial"]
TB = json.load(open("handoff/SINT_tambahan.json")); CF = TB["pembaur_durasi"]; EQ = TB["garis_dasar_S"]
T3J = json.load(open("handoff/SINT_T3.json"))
T4J = json.load(open("handoff/SINT_T4.json"))["tabel"]
T6 = json.load(open("sintesis/t6_hasil.json"))
T1 = json.load(open("handoff/SINT_T1_samples.json"))

def agg(model, gseed, amp, tol=1e-6):
    rr = [r for r in runs if r["model"] == model and r["gseed"] == gseed and abs(r["amp"] - amp) < tol and r["rtol"] == 1e-11]
    k = np.array([r["kd"] for r in rr]); k6 = np.array([r["k6"] for r in rr])
    return dict(kd=k.mean(), kd_se=k.std(ddof=1) / np.sqrt(len(k)), k6=k6.mean(), k6_sd=k6.std(ddof=1), n=len(rr))

fig = plt.figure(figsize=(13.2, 12.6))
gs = fig.add_gridspec(3, 3, wspace=0.34, hspace=0.66, left=0.058, right=0.985, top=0.935, bottom=0.115)
axA = fig.add_subplot(gs[0, 0]); axB = fig.add_subplot(gs[0, 1]); axC = fig.add_subplot(gs[0, 2])
gsd = gs[1, 0].subgridspec(2, 1, hspace=0.12)
axD1 = fig.add_subplot(gsd[0]); axD2 = fig.add_subplot(gsd[1], sharex=axD1)
axE = fig.add_subplot(gs[1, 1]); axF = fig.add_subplot(gs[1, 2])
axG = fig.add_subplot(gs[2, 0:2]); axH = fig.add_subplot(gs[2, 2])

# ---------- a: tangga dt integrator skrip vs nilai konvergen ----------
dts = [0.005, 0.002, 0.001]
for amp, col, dy in [("2.0", BLU, -0.016), ("3.0", GOLD, 0.014)]:
    ys = [T5L[f"{amp}|{d}"]["kasar_rata"] for d in dts]
    axA.plot(dts, ys, "o-", color=col, lw=1.6, ms=5.5, zorder=4)
    a_ = agg("H2_sinh", 5, float(amp))
    axA.axhline(a_["k6"], color=col, lw=1.2, ls="--", zorder=3)
    if a_["k6_sd"] > 1e-3:
        axA.axhspan(a_["k6"] - a_["k6_sd"], a_["k6"] + a_["k6_sd"], color=col, alpha=0.15, lw=0, zorder=2)
    axA.text(0.00093, a_["k6"] - 0.012, f"konvergen {c(a_['k6'])}", color=col, fontsize=6, ha="left", va="top")
    axA.text(0.0056, ys[0], f"amp {c(float(amp), 1)}", color=col, fontsize=6, ha="left", va="center")
axA.plot([0.001, 0.001], [0.197, 0.626], ls="none", marker="*", ms=10, mfc="none", mec=RED, mew=1.1, zorder=6)
axA.text(0.00112, 0.648, "Tabel 4 makalah", color=RED, fontsize=6, ha="left", va="bottom")
axA.set_xscale("log"); axA.set_xticks(dts); axA.set_xticklabels(["0,005\n(bawaan)", "0,002", "0,001"])
axA.xaxis.set_minor_formatter(NullFormatter())
axA.set_xlim(0.00082, 0.0082); axA.set_ylim(0.13, 0.72)
axA.set_xlabel("langkah waktu $dt$ integrator skrip"); axA.set_ylabel("fraksi moda kasar (rerata 6 cuplikan)")
axA.set_title("Angka Tabel 4 bergantung pada $dt$ dan belum konvergen", loc="left")

# ---------- b: ambang kaskade lintas graf ----------
gcol = {"5": DK, "6": "#737373", "7": "#969696", "8": "#bdbdbd"}
glab = {"5": "graf makalah", "6": "graf 6", "7": "graf 7", "8": "graf 8"}
for g in ["8", "7", "6", "5"]:
    rows = T5C[g]["rows"]; xs = [r["N0_mean"] for r in rows]; ys = [r["kd"] for r in rows]
    axB.plot(xs, ys, "-o", color=gcol[g], lw=2.0 if g == "5" else 1.2, ms=4.2 if g == "5" else 3.2, zorder=5 if g == "5" else 3)
    axB.plot([T5C[g]["N02_mean"]], [0.2], marker="|", ms=11, mew=1.8, color=gcol[g], zorder=6)
    off = {"5": 0.0, "6": 0.0, "7": 0.012, "8": -0.012}[g]
    axB.text(2.85, ys[-1] + off, glab[g], color=gcol[g] if g != "8" else "#8c8c8c", fontsize=6, va="center", ha="left")
axB.axhline(0.2, color=GREY, lw=0.9, ls=":", zorder=1)
axB.text(0.047, 0.207, "kriteria awal kaskade", fontsize=6, color=GREY, va="bottom")
axB.axvline(1.0, color=RED, lw=1.1, ls="--", zorder=1)
axB.text(1.06, 0.03, "satu kuanta per sisi\n(Proposisi 2)", fontsize=6, color=RED, va="bottom")
axB.text(0.047, 0.47, "awal kaskade pada\n0,25–0,75 kuanta per sisi", fontsize=6, color="#222", va="bottom")
axB.set_xscale("log"); axB.set_xlim(0.038, 5.2); axB.set_ylim(0, 0.68)
axB.set_xticks([0.05, 0.1, 0.2, 0.5, 1, 2]); axB.set_xticklabels(["0,05", "0,1", "0,2", "0,5", "1", "2"])
axB.xaxis.set_minor_formatter(NullFormatter())
axB.set_xlabel("$\\langle N\\rangle_{\\rm sisi}$ awal (rerata)"); axB.set_ylabel("fraksi moda kasar (integrasi akurat)")
axB.set_title("Kaskade mulai di bawah satu kuanta per sisi dan naik landai", loc="left")

# ---------- c: mekanisme 2x2 pada energi disamakan ----------
models = [("H2_sinh", "$\\mathbb{H}^2$ + $\\sinh^2$\n(model makalah)", DK), ("H2_quad", "$\\mathbb{H}^2$ + $d^2/4$", BLU),
          ("R2_sinh", "datar + $\\sinh^2$", GREY), ("R2_quad", "datar + $d^2/4$\n(linear)", LG)]
ref = agg("H2_sinh", 5, 3.0)["kd"]
for k, (mm, lab, col) in enumerate(models):
    amp = 3.0 if mm == "H2_sinh" else R["amp_disamakan"][mm]
    a_ = agg(mm, 5, amp)
    axC.bar(k, max(a_["kd"], 0.004), width=0.62, color=col, zorder=3, yerr=a_["kd_se"], capsize=2, error_kw=dict(lw=0.8))
    axC.text(k, a_["kd"] + 0.02, c(a_["kd"]), ha="center", fontsize=6.4, zorder=5)
    axC.plot(k, agg(mm, 5, 3.0)["kd"], marker="D", ms=4.5, mfc="white", mec="#222", mew=0.9, zorder=6)
for f_, lab in [(0.7, "0,7× model makalah"), (0.3, "0,3× model makalah")]:
    axC.axhline(f_ * ref, color=GREY, lw=0.8, ls=":", zorder=1)
    axC.text(3.45, f_ * ref + 0.008, lab, fontsize=6, color=GREY, ha="right", va="bottom")
axC.plot([], [], marker="D", ls="none", ms=4.5, mfc="white", mec="#222", label="amplitudo sama (3,0)")
axC.bar([], [], color=LG, label="energi awal disamakan")
axC.legend(loc="upper right", frameon=False, fontsize=6)
axC.set_xticks(range(4)); axC.set_xticklabels([x[1] for x in models], fontsize=6)
axC.set_xlim(-0.55, 3.55); axC.set_ylim(0, 0.66); axC.set_ylabel("fraksi moda kasar")
axC.set_title("Kelengkungan target menjelaskan sebagian besar kaskade", loc="left")

# ---------- d: faktorial regulasi + pembaur durasi ----------
def get(cd, key):
    if cd == "cepat": return [CF[str(s)][key if key != "p1" else "p1"] for s in [0, 1, 2]]
    return [T2J[f"{cd}|{s}"][key] for s in [0, 1, 2]]
conds = [("kel+B", "kelengkungan\n(makalah)", GRN, True), ("acak+B", "acak", GREY, True),
         ("kel+T", "kelengkungan", GRN, False), ("cepat", "acak", GREY, False),
         ("acak+T", "acak", GREY, False), ("acak+Tacak", "kontrol\nmakalah", GREY, False)]
for xg, hdr in [(0.5, "belah + hapus\n(operasi makalah)"), (2.5, "tanpa hapus,\nlaju cepat"), (4.5, "tanpa hapus,\nlaju makalah")]:
    axD1.text(xg, 1.30, hdr, ha="center", va="top", fontsize=6, color="#222")
jit = np.array([-0.12, 0.0, 0.12])
for k, (cd, lab, col, filled) in enumerate(conds):
    p1 = get(cd, "p1"); dm = get(cd, "dmax")
    axD1.plot(k + jit, p1, "o", ms=4.6, mfc=col if filled else "white", mec=col, mew=1.0, zorder=4)
    axD1.plot([k - 0.22, k + 0.22], [np.median(p1)] * 2, color=col, lw=1.4, zorder=3)
    axD2.plot(k + jit, dm, "s", ms=4.2, mfc=col if filled else "white", mec=col, mew=1.0, zorder=4)
    axD2.plot([k - 0.22, k + 0.22], [np.median(dm)] * 2, color=col, lw=1.4, zorder=3)
for ax in (axD1, axD2):
    for xv in (1.5, 3.5): ax.axvline(xv, color=LG, lw=0.8, zorder=1)
axD1.set_ylim(-0.08, 1.34); axD1.set_yticks([0, 0.5, 1.0]); axD1.set_yticklabels(["0", "0,5", "1"])
axD1.set_ylabel("$P(\\langle N\\rangle_{\\rm sisi}>1)$")
axD1.tick_params(labelbottom=False)
axD1.set_title("Operasi makalah, laju sama: kelengkungan meregulasi, acak tidak", loc="left")
axD2.set_yscale("log"); axD2.set_ylim(7, 230); axD2.set_yticks([10, 30, 100]); axD2.set_yticklabels(["10", "30", "100"])
axD2.yaxis.set_minor_formatter(NullFormatter())
axD2.set_ylabel("derajat maks"); axD2.set_xticks(range(6)); axD2.set_xticklabels([x[1] for x in conds], fontsize=6)
axD2.set_xlim(-0.5, 5.5)

# ---------- e: entropi spektral ----------
sty = {"A": "#222222", "B": "#737373", "C": "#a6a6a6"}
si = np.mean([EQ[k]["iid"] for k in "ABC"]); si_sd = np.mean([EQ[k]["iid_sd"] for k in "ABC"])
se_ = np.mean([EQ[k]["eq"] for k in "ABC"]); se_sd = np.mean([EQ[k]["eq_sd"] for k in "ABC"])
axE.axhspan(si - si_sd, si + si_sd, color="#c6dbef", lw=0, zorder=1, alpha=0.9); axE.axhline(si, color=BLU, lw=1.0, zorder=2)
axE.axhspan(se_ - se_sd, se_ + se_sd, color="#dadaeb", lw=0, zorder=1, alpha=0.8); axE.axhline(se_, color=PUR, lw=1.0, ls="--", zorder=2)
axE.text(4, 0.988, "medan acak iid (garis biru) dan ekuipartisi (garis ungu putus),\nkeduanya pada graf akhir yang sama, ±1 sd", fontsize=6, color="#222", va="top")
for k in "ABC":
    t = np.array(T3J[k]["t"]); s_ = np.array(T3J[k]["S_series"])
    axE.plot(t, s_, "-o", color=sty[k], lw=1.3, ms=2.6, zorder=4)
    axE.text(122, s_[-1] + {"A": 0.035, "B": 0.0, "C": -0.035}[k], k, color=sty[k], fontsize=7, va="center")
axE.text(3, 0.415, "$S$ turun di 12–13 dari 23 interval pada tiap skenario A, B, C", fontsize=6, color="#222")
axE.set_xlim(0, 128); axE.set_ylim(0.40, 1.0)
axE.set_xlabel("waktu $t$"); axE.set_ylabel("entropi spektral ternormalisasi $S$")
axE.set_title("Entropi turun berulang; plato tak membedakan acak dari termal", loc="left")

# ---------- f: laju rambat ----------
eps = [1e-4, 1e-3, 1e-2]
row = lambda e, T: [r for r in T4J if abs(r["eps"] - e) < 1e-12 and r["T"] == T][0]
axF.plot(eps, [row(e, 24)["c_linear"] for e in eps], "-", color=GREY, lw=2.2, alpha=0.55, zorder=2)
axF.plot(eps, [row(e, 24)["c_lemah"] for e in eps], "o", ms=5.5, mfc="#222", mec="#222", zorder=4)
axF.plot(eps, [row(e, 24)["c_kuat"] for e in eps], "s", ms=5.5, mfc="white", mec="#222", mew=1.1, zorder=5)
r14 = row(1e-3, 14)
axF.plot([1e-3], [r14["c_lemah"]], "o", ms=6, mfc="none", mec=RED, mew=1.2, zorder=4)
axF.plot([1e-3], [r14["c_kuat"]], "s", ms=6, mfc="none", mec=RED, mew=1.2, zorder=4)
axF.annotate("jendela skrip $T{=}14$:\nselisih 2,6% muncul", xy=(1.1e-3, 0.883), xytext=(1.7e-3, 0.94), fontsize=6, color=RED,
             arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
axF.axhline(1.0, color=RED, lw=1.0, ls="--", zorder=1)
axF.text(1.4e-4, 1.006, "\"nilai teoretis 1\" (makalah)", fontsize=6, color=RED, va="bottom")
axF.plot([], [], "o", color="#222", ms=5, label="amplitudo lemah $A{=}0{,}05$")
axF.plot([], [], "s", mfc="white", mec="#222", ms=5, label="amplitudo kuat $A{=}4$")
axF.plot([], [], "-", color=GREY, lw=2.2, alpha=0.55, label="teori linear, detektor sama")
axF.legend(loc="lower left", frameon=False, fontsize=6, bbox_to_anchor=(0.0, 0.04))
axF.set_xscale("log"); axF.set_xticks(eps); axF.set_xticklabels(["$10^{-4}$", "$10^{-3}$", "$10^{-2}$"])
axF.xaxis.set_minor_formatter(NullFormatter())
axF.set_xlim(6e-5, 1.7e-2); axF.set_ylim(0.74, 1.04)
axF.set_xlabel("ambang deteksi $\\varepsilon$ (relatif terhadap $A^2$)"); axF.set_ylabel("laju muka (lompatan per satuan waktu)")
axF.set_title("Laju terukur sama dengan gelombang linear kisi, bukan 1", loc="left")

# ---------- g: panah waktu ----------
protos = [("tetap", "graf tetap"), ("tumbuh", "tumbuh, mundur tanpa hapus\n(protokol makalah)"), ("cermin", "tumbuh, mundur dengan\nhapus-cermin")]
seeds = [11, 12, 13, 14, 15]; jit5 = np.linspace(-0.06, 0.06, 5)
for k, (p, lab) in enumerate(protos):
    for integ, dx, col, mk, fill in [("dop", -0.17, DK, "o", True), ("skrip", 0.17, GREY, "s", False)]:
        v = [max(T6[f"{s}|{p}|{integ}"]["err"], 1e-14) for s in seeds]
        axG.plot(k + dx + jit5, v, mk, ms=4.8, mfc=col if fill else "white", mec=col, mew=1.0, zorder=4)
        axG.plot([k + dx - 0.1, k + dx + 0.1], [np.median(v)] * 2, color=col, lw=1.4, zorder=3)
paper = {"tetap": [7.9e-3, 1.3e-2, 9.2e-3], "tumbuh": [1.11, 0.82, 1.36]}
for k, p in [(0, "tetap"), (1, "tumbuh")]:
    axG.plot(k + 0.38 + np.array([-0.03, 0, 0.03]), paper[p], "*", ms=8, mfc="none", mec=RED, mew=1.0, zorder=5)
axG.axhline(1e-6, color=GREY, lw=0.8, ls=":", zorder=1)
axG.text(2.62, 1.5e-6, "ambang 'kembali' ($10^{-6}$)", fontsize=6, color=GREY, ha="right", va="bottom")
axG.plot([], [], "o", color=DK, ms=5, label="integrasi akurat (DOP853)")
axG.plot([], [], "s", mfc="white", mec=GREY, ms=5, label="integrator skrip, $dt{=}0{,}002$")
axG.plot([], [], "*", mfc="none", mec=RED, ms=8, label="nilai makalah (instans lain)")
axG.legend(loc="lower center", frameon=False, fontsize=6, bbox_to_anchor=(0.47, 0.04))
axG.set_yscale("log"); axG.set_ylim(3e-15, 30)
axG.set_yticks([1e-14, 1e-10, 1e-6, 1e-2, 1]); axG.set_yticklabels(["$10^{-14}$", "$10^{-10}$", "$10^{-6}$", "$10^{-2}$", "1"])
axG.yaxis.set_minor_formatter(NullFormatter())
axG.set_xticks(range(3)); axG.set_xticklabels([x[1] for x in protos], fontsize=6.4); axG.set_xlim(-0.6, 2.7)
axG.set_ylabel("galat kembali ke keadaan awal")
axG.set_title("Dengan integrasi akurat, pembalikan kembali eksak bila pertumbuhan dicerminkan: panah waktu = asimetri protokol", loc="left")

# ---------- h: Teorema 4 ----------
n = np.array(T1["n"]); N = np.array(T1["N"]); m = np.minimum(np.array(T1["rel_lo"]), np.array(T1["rel_hi"]))
pos = n > 1; one = n == 1
axH.axhspan(1e-17, 1e-6, color="#eeeeee", lw=0, zorder=0)
axH.text(1.5e-1, 3e-7, "rentang pembulatan double", fontsize=6, color=GREY, va="top")
axH.text(1.5e-1, 1.5e-8, "$n=1$ (○, × = negatif): kesetaraan eksak;\nmpmath 50 digit memberi margin 0", fontsize=6, color=GREY, va="top")
axH.plot(N[pos], m[pos], "o", ms=2.2, color=DK, alpha=0.55, mew=0, zorder=3)
neg = one & (m < 0); nn = one & (m >= 0)
axH.plot(N[nn], np.maximum(m[nn], 1e-17), "o", ms=2.6, mfc="none", mec=GREY, mew=0.6, zorder=3)
axH.plot(N[neg], np.abs(m[neg]), "x", ms=3.4, color=RED, mew=0.8, zorder=4)
axH.text(1.5e2, 1e-4, "$n>1$ (●):\nmargin $\\geq10^{-5}$", fontsize=6, color=DK, va="center")
axH.set_xscale("log"); axH.set_yscale("log"); axH.set_ylim(1e-17, 3)
axH.set_xlim(0.08, 4e4)
axH.set_xticks([1e-1, 1, 1e1, 1e2, 1e3, 1e4]); axH.set_xticklabels(["$10^{-1}$", "1", "$10$", "$10^{2}$", "$10^{3}$", "$10^{4}$"])
axH.xaxis.set_minor_formatter(NullFormatter()); axH.yaxis.set_minor_formatter(NullFormatter())
axH.set_xlabel("$\\langle N\\rangle$ sampel"); axH.set_ylabel("|margin relatif| batas terketat")
axH.set_title("Teorema 4 tegak; 'False' skrip = pembulatan di kasus $n{=}1$", loc="left")

for ax, L in [(axA, "a"), (axB, "b"), (axC, "c"), (axD1, "d"), (axE, "e"), (axF, "f"), (axH, "h")]:
    panel_letter(ax, L)
panel_letter(axG, "g", dx=-0.18 * axA.get_position().width / axG.get_position().width)
rate_B = [400 / T2J[f"kel+B|{s}"]["steps"] for s in [0, 1, 2]]
cap = ("a: integrator skrip dinamika_J.py (setengah-tendangan kedua memakai kecepatan setengah-langkah; berorde satu) pada tiga $dt$; garis putus = integrasi akurat DOP853 "
       "(hanyut energi $\\leq10^{-10}$), rerata ansambel 8 anggota dengan gangguan $10^{-6}$; pita = $\\pm1$ sd (amp 2,0: sd < 0,001). "
       "b: graf 5 adalah graf makalah, graf 6–8 dibangun dengan konstruksi yang sama; amplitudo dipilih agar $\\langle N\\rangle_{\\rm sisi}$ awal rerata tepat pada tiap tingkat; "
       "fraksi kasar = rerata rapat $t\\in[35,60]$, 4 anggota, galat-baku $\\leq0{,}017$; garis tegak pendek = titik silang 0,2 (interpolasi log). "
       "c: energi awal disamakan dengan model makalah pada amplitudo 3,0; 8 anggota. "
       f"d: $V{{=}}400$, tiga benih; laju makalah = {c(min(rate_B))}–{c(max(rate_B))} kelahiran per langkah (laju aturan kelengkungan dengan belah+hapus), "
       "laju cepat = 2,5–5,3 (laju aturan kelengkungan tanpa hapus); kontrol makalah = simpul dan tetangga acak, tanpa hapus, di sini dengan laju dikoreksi "
       "(aslinya 1 kelahiran per langkah). "
       "e: benih 0 skrip waktu_idrisy.py; termal = ekuipartisi linear; pita dari 2000 tarikan pada graf akhir ($V{=}34$). "
       "f: kisi $31{\\times}31$, satu run per amplitudo, jendela $T{=}24$; teori linear = dekomposisi-eigen eksak $\\ddot x=-\\frac{1}{2}Lx$ dengan detektor yang sama. "
       "g: 5 instans konstruksi balik() (10 simpul + 6 kelahiran); galat = RMS pada simpul asli. "
       "h: 2000 sampel uji_siegel.py (benih 42); 20 sampel terburuk dihitung ulang dengan mpmath 50 digit. "
       "Pra-registrasi: SINT 747aef24, T5b 4a66c514, T5c 212eb206, T6 00e93fe9.")
fig.text(0.058, 0.012, cap, ha="left", va="bottom", fontsize=5.3, color="#222", wrap=True)
fig.suptitle("Uji-jatuh makalah Sintesis: Teorema 4, regulasi-diri, dan arah mekanisme kaskade bertahan; angka Tabel 4, plato entropi, "
             "acuan $c{=}1$, dan panah waktu sebagai hasil numerik tidak", x=0.058, ha="left", fontsize=8, fontweight="bold", y=0.985)
fig.savefig("tex/SINT_ujijatuh.png", dpi=200, bbox_inches=None, facecolor="white")
r_ = fig.canvas.get_renderer()
tx = [(t, t.get_window_extent(r_)) for t in fig.findobj(mpl.text.Text) if t.get_text().strip() and t.get_visible()]
tl = {t for ax in fig.axes for t in ax.get_xticklabels() + ax.get_yticklabels()}
ov = [(a.get_text()[:18], b.get_text()[:18]) for i, (a, ba) in enumerate(tx) for b, bb in tx[i + 1:]
      if ba.overlaps(bb) and a.get_text() != b.get_text() and not ((a in tl) and (b in tl))]
out = [t.get_text()[:16] for t, b in tx if not (b.x0 >= -1 and b.y0 >= -1 and b.x1 <= fig.bbox.x1 + 1 and b.y1 <= fig.bbox.y1 + 1)]
print("overlap:", [o for o in ov if "mathdefault" not in o[0] and "mathdefault" not in o[1]][:12])
print("luar:", out)
tk_ov = []
for ax in fig.axes:
    tls = [(t, t.get_window_extent(r_)) for t in ax.get_xticklabels() if t.get_text().strip() and t.get_visible()]
    tk_ov += [(a.get_text()[:12], b.get_text()[:12]) for i, (a, ba) in enumerate(tls) for b, bb in tls[i + 1:] if ba.overlaps(bb)]
print("tabrakan tick-x:", tk_ov)
print("cek n=1: negatif", int(neg.sum()), "| maks |neg|", f"{np.abs(m[neg]).max():.1e}", "| n>1 min margin", f"{m[pos].min():.1e}")
