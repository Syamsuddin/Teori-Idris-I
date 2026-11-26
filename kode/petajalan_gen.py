import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib.lines import Line2D
import re
import textwrap

WS = "/Users/syams/.claude-science/orgs/6869d828-7896-43ee-ba2e-9950959566d3/workspaces/f6456cad-72ae-405e-a25e-e123d96ff730"
sys.path.insert(0, WS)

try:
    from skill_figure_style import apply_figure_style, panel_letter, META_GREY
    apply_figure_style()
except ImportError:
    def apply_figure_style():
        mpl.rcParams.update({
            'font.size': 9,
            'axes.titlesize': 9,
            'axes.labelsize': 8,
            'xtick.labelsize': 7,
            'ytick.labelsize': 7,
            'legend.fontsize': 7,
            'figure.dpi': 100,
            'axes.spines.top': False,
            'axes.spines.right': False,
        })
    apply_figure_style()


def wrap_caption(fig, text, fontsize, width_frac=0.98):
    fig.canvas.draw()
    rr = fig.canvas.get_renderer()
    sample = text[:200] if len(text) >= 200 else text
    probe = fig.text(0.5, 0.5, sample, fontsize=fontsize)
    fig.canvas.draw()
    ppc = probe.get_window_extent(rr).width / max(1, len(sample))
    probe.remove()
    maxchars = max(20, int(fig.get_size_inches()[0] * fig.dpi * width_frac / ppc))
    return "\n".join(textwrap.fill(p, maxchars) for p in text.split("\n"))


def reflow_overwide(fig, thresh=0.99):
    fig.canvas.draw()
    rr = fig.canvas.get_renderer()
    figw = fig.get_size_inches()[0] * fig.dpi
    n = 0
    for t in fig.findobj(mpl.text.Text):
        s = t.get_text()
        if s and "\n" not in s and t.get_window_extent(rr).width > figw * thresh:
            t.set_text(wrap_caption(fig, s, t.get_fontsize()))
            n += 1
    fig.canvas.draw()
    return n


def save_fig_safe(fig, path, dpi=150, pad=0.05, warn_aspect=4.0):
    from PIL import Image
    reflow_overwide(fig)
    fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=pad)
    w, h = Image.open(path).size
    asp = w / h
    return {"px": (w, h), "aspect": round(asp, 2), "ok": asp <= warn_aspect}


C = {3: "#08519c", 2: "#4292c6", 1: "#9ecae1", 0: "#c44e52", "done": "#238b45", "next": "#e08214", "gray": "#d9d9d9"}

arcs = [
    ("Fondasi & benih", [("PSI/SIG", "d"), ("Planck", "d"), ("White-Hole", "d"), ("Info-Energi", "d")], ""),
    ("Dimensi (awet→lahir)", [("T3b·T4\nawet", "d"), ("T5–T7\ntak-seleksi", "x"), ("T8·T8d\nlahir 3D", "d"), ("Uji-tumpuk\n4D-Eukl", "d")], "diawetkan+dilahirkan"),
    ("Jembatan Lorentzian", [("R3b·R3c\nkerucut", "d"), ("R3-WHI\nsilang", "d"), ("R3f\n2D-lunas", "d"), ("R3g (3+1)=4", "d")], "#3+#1"),
    ("Gravitasi Einstein", [("R3i blok-4", "d"), ("R3j aliran-Ricci\n→Einstein", "d"), ("Jacobson δU=TδS\nR²=6angka", "d")], "#2 GR"),
    ("Mekanika kuantum", [("R4a uniter", "d"), ("R4b Born", "d"), ("R4c GOE→GUE", "d"), ("Bell S=2√2\neksak", "d"), ("gaya≠jerat", "d"), ("§4.11e H1 LULUS\nβ=1,0004±0,0004\nrantai ε_c tak-terukur", "p")], "#3 QM"),
    ("Gravitasi kuantum", [("U-K1 G=a²", "d"), ("R5 ansambel", "d"), ("R5++c graviton\nMERAMBAT", "d"), ("U6·U7 kunci-G", "d")], "#2·#4·#7 mapan"),
    ("Ruang-waktu 4D", [("CDT-3D/4D\ncrumpling-cure", "d"), ("CDT-Volume\nd_s→4 statik", "d"), ("Myrheim-Meyer\nartefak↓", "d"), ("L=16 d_s→4,25", "d"), ("FSS statik→4\nΔ=0,002", "d"), ("Makna-A tanda\n(−+++)=eigen", "d"), ("L=20 d_s=4,30\n(batas-atas)", "d"), ("transit-4,0\nARTEFAK (dicabut)", "d"), ("bias-prosedur\n+0,046 terukur", "d"), ("uji-DIFERENSIAL\nΔ(N)→0 ✓", "d"), ("𝔻 SATU-ANGKA\nn_s=0,965", "d"), ("L=16 uji-silang\nΔ=0,22 masuk ✓", "d"), ("peras-L20 KPM\nkorrob-2-estim ✓", "d"), ("L=20 histeresis\ncabang-fisis 4,20 ✓", "x"), ("§4.31c SERANGAN-1\nkriteria GAGAL\n4,20=batas-bawah", "x")], "#1 ⚠ TERTEKAN: Δ≥0,159 > ambang-GAGAL 0,15"),
    ("Kosmologi", [("Driston-Kosmo\nw=−1", "d"), ("Friedmann-form\nH²∝ρ diturunkan", "d"), ("Materi-gelap-b\npeta-sektor", "d"), ("CMB n_s=5−d_s\ntekanan-mereda", "p"), ("CMB-diferensial\nvs 4,046 (uji)", "p"), ("Bariogenesis\n3-Sakharov perlu", "d"), ("Problem-horizon\nkorelasi-super-hor", "d"), ("Rasio-tensor r\nr=2/b, n_t=−𝔻", "d"), ("rantai-η TERTUTUP\nM=1,85e10 GeV ✓", "d")], "#8·#12 ⚠"),
    ("Materi", [("proto-materi\ndoublet-SU(2)", "d"), ("Dirac-Kähler\nmode-nol", "d"), ("U-Materi+\nspin·muatan·stat", "d"), ("3-generasi\njalur-geometrik\n(3 tertutup)", "x"), ("cacah-3 panah-waktu\n§4.34 Jarlskog\n(dipaksa efektif)", "p"), ("hierarki-massa\ntunneling e^−1,67R\n(R=14/33)", "p"), ("garis-tunneling KUN\nκ=arccosh, b₀=lnA\nnol-param-fit", "d"), ("kuantisasi via n\nE_n=−V₀+Cn² (ħ)\nR=envelope", "d"), ("taksonomi-cacat q\nE_ikat diskret\n(parameter-free)", "d"), ("lepton Z₃→Koide\nQ=2/3 otomatis\ncacah-3 MENYATU", "d"), ("fase-Koide 3-lubang\n√2=equipartisi\nδ⇔panah-waktu", "d"), ("holonomi-C₃=2π/3\nKoide TOPOLOGIS\nsplitting=kuat-CP", "d"), ("LANTAI kuat-CP\nparameter-bebas\n(J∝g diturunkan)", "p"), ("§4.38i SERANGAN-2\nrasio-massa GAGAL\nH1 12,3× H2 29×", "x")], "#5 ⇈ (spektrum-massa tertutup)"),
    ("Gauge / Model Standar", [("U(1)·SU(2)·SU(3)\nnative-graf", "d"), ("fermion genuin\nDirac-Kähler full", "d"), ("cacah-gen 3-jalur\n(negatif-tepat)", "d"), ("rep-irreducible\nno-go lokal NN", "d"), ("cacah-16 = Weyl-SM\nb_p=(1,4,6,4,1) \u2713", "d"), ("anomali BATAL\notomatis (Hodge)\n\u03a3Y=\u03a3Y\u00b3=0", "d"), ("khiralitas TEROBOS\n1D+4D: L_sym=Wilson\nWeyl/dinding eksak", "d"), ("khiral-NETTO+\u03a3Y \u2713\nmirror-decoupling\nuji-jatuh LULUS", "d"), ("SO(10)\u219216=1-gen \u2713\nkuark+sin\u00b2\u03b8W=3/8", "d"), ("cacat=sumur ✓\nq_i terbaca\n(§4.40 derivasi)", "d"), ("aturan-kausal DIEKSEKUSI\nparent-geom+BD (§4.40b)\n4D belum-atraktor", "d"), ("aksi §4.40d-e: linier GUGUR\nnon-linier γ0 DRIFT −28%\n(lever N≤24k)", "x"), ("aksi-LOKAL GUGUR-TOTAL §4.40e\nprediksi α→7/4 & γ0-inv\nKEDUA difalsifikasi (N≤24k)", "x"), ("aksi-NON-LOKAL §4.41\n4-poros LOLOS + γ_min PLATEAU\nlever-32× (N≤32k) \n❌ Richardson: L=0.068≠1/9\nRancang-ulang syarat-4 (c-prinsip)", "d")], "#6 \u21c8"),
    ("QM lanjut", [("GHZ/W\nn=3→4 menskala", "d"), ("dualisme\nV²+D²=1", "d"), ("cluster-Clifford\nnon-native", "d"), ("uji-Jarlskog\ncacah-3 (§4.34)", "d"), ("Heisenberg 1D+4D\n[X,P]=iħ(I−L)", "d"), ("E=mc²\nmassa=gap", "d")], "#3 ⇈"),
    ("Falsifiabilitas", [("Ω_Λ=0\nnegatif-tepat", "d"), ("gaya-DM\nnegatif-tepat", "d"), ("cluster-Clifford\nnon-native", "d"), ("uji-Jarlskog\ncacah-3 (§4.34)", "d"), ("TEKANAN-CMB\nL=20", "x")], "#9"),
    ("Penjangkaran-teorema", [("Lema-1\nSpektral", "d"), ("Lema-2\nPerron-Frob", "d"), ("Lema-3\nChung[0,2]", "d"), ("Lema-4\nStone", "d"), ("Lema-5\nTsirelson", "d"), ("Lema-6\nSylvester", "d"), ("Lema-7\nFadell-Neuw", "d"), ("Lema-8\nOrbit-Stab", "d"), ("T3 Lema-KV\nkovariansi \u2713\nU11 TUTUP", "d"), ("T1 limit-kun\n3 teorema \u2713\nEKOR-BERAT \u03b1=1,32", "p"), ("T4 konsentrasi\n\u03b3=0,35\u22601: kaskade\nd_s 1-seed=jam", "x"), ("T8 Teorema-A\np=\u22120,497 TERDERIVASI\nkun p=\u22120,218 \u2260 \u22121/2", "p"), ("T6 param-orde fase\nd_H berteorema (T6a/b)\nP1-buta terkunci", "d"), ("T2 ketiadaan-atom\nGAGAL: kembar\u2192atom naik 4,2\u00d7\ngarpu jitter = keputusan", "x"), ("RUTE-D \u03bb2-puncak\nPETUNJUK-TERUJI d=4\nstruktur-kausal, bukan kerapatan", "d"), ("B2 Heisenberg\nr^4 + z=2 TEOREMA\njembatan-B1 terbuka", "p"), ("4-syarat+RE1+DK1+KOV+AK4\nfase-BLOB 4-akar\nkovarian teorema, Lorentzian", "x"), ("HUB1+DEG1 mutual-cap\nklaim 4/4 GUGUR: B21 lokalitas\n=artefak-kotak, B22 cap musnahkan\n80,9% cover", "x"), ("Obstruksi-ekuivarians\ndim skew-inv=0 pada K6 (kontrol P6=6)\nkategori-B WAJIB, bukan pilihan\ntrilema P3/benih/tumbuh", "p")], "Tier-1 \u2713 + dosir4D + blob-4-akar; kajian-review menggugurkan HC-M 4/4 (B21/B22); CLIF lema-bersyarat; obstruksi-ekuivarians: panah-waktu permanen kategori-B"),
]

node_col = {"d": C["done"], "x": "#c44e52", "p": C["next"], "n": "#aaaaaa"}
node_alpha = {"d": 1.0, "x": 0.55, "p": 0.85, "n": 0.35}

GRN = "#238b45"
BLU = "#4292c6"
RED = "#c44e52"
GOLD = C["next"]
DK = "#08519c"
GREY = "#555"

fig, ax = plt.subplots(figsize=(19.5, 12.4))
ax.set_xlim(-3.0, 20.6)
ax.set_ylim(-0.5, len(arcs) - 0.3)
ax.axis("off")

for row, (arc_name, nodes, badge) in enumerate(arcs):
    y = len(arcs) - 1 - row
    ax.text(-0.45, y, arc_name, fontsize=7.8, fontweight="bold", va="center",
            ha="right", color=DK, wrap=False)
    for col, (label, status) in enumerate(nodes):
        x = col
        fc = node_col.get(status, "#aaa")
        al = node_alpha.get(status, 0.5)
        circ = plt.Circle((x, y), 0.38, color=fc, alpha=al, zorder=3)
        ax.add_patch(circ)
        ax.text(x, y, label, fontsize=5.0, ha="center", va="center",
                color="white" if status in ("d", "x") else "#333",
                fontweight="bold" if status == "d" else "normal",
                linespacing=1.15, zorder=4)
    if badge:
        ax.text(len(nodes) + 0.1, y, badge, fontsize=6.5, va="center",
                color=GRN if "mapan" in badge or "⇈" in badge else
                      (GOLD if "⚠" in badge else DK),
                fontweight="bold")

berikut_text = ('▶ BERIKUT (pasca-§4.31c: #1 tertekan)\n'
                '✓ uji-DIFERENSIAL L=8/12/20: Δ(N)→0\n'
                '✓ uji-silang L=16: Δ=0,22 masuk (kokoh)\n'
                '✓ peras-L20 KPM: korroborasi-2-estimator\n'
                '✗ L=20 histeresis: tafsir-4,20 DICABUT §4.31c\n'
                '✓ 8 landasan-teorema tuntas (Lema-1..8)\n'
                '① tangga-FSS: butuh τ-panjang (2 titik sah, perlu ≥4)\n'
                '④ kriteria-fase berprinsip — deg_max GAGAL, coba d_H\n'
                '✗ rasio-massa via tunneling: DITUTUP §4.38i\n'
                '② gauge-turunan #6 spinor-SU(2)\n'
                '③ graviton spin-2 (r tensor/skalar)')
ax.text(10.5, 1.5, berikut_text, fontsize=6.8, color=GOLD, va="center",
        bbox=dict(boxstyle="round,pad=0.4", fc="#fff8ec", ec=GOLD, lw=1.2))

legend_items = [
    Line2D([0], [0], marker='o', color='w', markerfacecolor=C["done"], markersize=10, label="selesai (✓)"),
    Line2D([0], [0], marker='o', color='w', markerfacecolor=RED, markersize=10, alpha=0.55, label="negatif / tertutup (✗)"),
    Line2D([0], [0], marker='o', color='w', markerfacecolor=GOLD, markersize=10, alpha=0.85, label="sebagian / frontier (▶)"),
    Line2D([0], [0], marker='o', color='w', markerfacecolor="#aaa", markersize=10, alpha=0.35, label="berikut / belum (○)"),
]
ax.legend(handles=legend_items, loc="upper right", fontsize=6.5,
          framealpha=0.92, edgecolor="#ccc")

_ttl = "Peta Jalan Teori Idris — konsolidasi-41: PROTOKOL-JANGKAR §4.37 (3-jangkar, hierarki-massa tunneling-layak, rantai-η TERTUTUP M=1,85e10 GeV) + arc-kosmologi lengkap + ranah-kuantum penuh + GERBANG-DINAMIK 𝔻 KOKOH + 8 LANDASAN-TEOREMA, 13 arc riset menuju 9 syarat ToE\n"              "KERANGKA-SM UTUH. FRONTIER (\u00a74.40): utang-akar + fase-crumpled + seleksi-dimensi = SATU utang-DINAMIS. NO-GO seleksi-statik terbukti \u2192 seleksi-4D harus KAUSAL. AUDIT-PUSTAKA TUNTAS (17-lampiran, Lampiran-C+D): UTANG-BERJAWAB RUTE-NON-LOKAL §4.41 (4-poros LOLOS, γ_min PLATEAU lever-32× N≤32k): penggaris-intensif d_MM=4,14 + manifold=min + gamma_min=0,0166 PLATEAU + uniter-Stone; sisa-tunggal: c-dari-prinsip. Alat: Farmer D_I + Nowotny-Requardt D_S (teorema-non-lokal) + Bollobas random-walk-d_s + Erdos-Harary-Tutte (diagnostik); + Myrheim-Meyer (ukur-dimensi-kausal), Benjamini-Schramm (limit-sparse), Alon-Boppana r_AB (order-parameter-fase), target flat-4D (Hitchman r_inj>24Gpc) \u2192 SERANGAN-DIEKSEKUSI (\u00a74.40b): parent-geom d_MM menembus-4 (knob) + aksi-BD bunuh-crumpled-KR (\u03b2c=0,70 parameter-nol) tapi buka-chain \u2192 aksi-GABUNGAN (\u00a74.40c): r_AB pisah-3-fase (chain \u22120,05|KR 0,55|manifold 1,42), manifold=minimum-global \u2713 mekanisme-3-arah \u2192 SYARAT-PENUTUP-TERMINAL \u00a74.40e DIJALANKAN (VPS N\u226424000, lever 5\u00d7): aksi-LOKAL GUGUR-TOTAL. Prediksi-pra-registrasi \u03b1\u21927/4=2\u22121/d + \u03b3_0-size-invariant KEDUA difalsifikasi-bersih (\u03b3_0* drift \u221228% \u03c1=\u22120,83 p=8e-4; \u03b1 tembus-7/4\u21921,5). Keluarga S_BD\u2212\u03b3_0\u00b7r_AB^\u03b1 konstan TERTUTUP; mekanisme-3-arah TETAP-berdiri (yg-gugur ke-size-invarian-nya). Utang-tetap-terbuka: aksi-non-lokal / kopling-RG-berjalan. TELADAN-anti-tuning: prediksi pra-reg gagal apa-adanya."
import textwrap as _tw
_ttl_lines = []
for _seg in _ttl.split("\n"):
    _ttl_lines.extend(_tw.wrap(_seg, width=235) or [""])
ax.set_title("\n".join(_ttl_lines), fontsize=7.6, loc="left", pad=10)

fig.tight_layout()
res = save_fig_safe(fig, "peta_jalan.png", dpi=150)
print("peta:", res)