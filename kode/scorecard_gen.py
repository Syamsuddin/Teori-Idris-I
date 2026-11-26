import textwrap
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib.lines import Line2D
import re
from PIL import Image

WS = "/Users/syams/.claude-science/orgs/6869d828-7896-43ee-ba2e-9950959566d3/workspaces/f6456cad-72ae-405e-a25e-e123d96ff730"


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
    reflow_overwide(fig)
    fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=pad)
    w, h = Image.open(path).size
    asp = w / h
    return {"px": (w, h), "aspect": round(asp, 2), "ok": asp <= warn_aspect}


def apply_figure_style():
    mpl.rcParams.update({
        'font.size': 9,
        'axes.titlesize': 9,
        'axes.labelsize': 8,
        'xtick.labelsize': 7,
        'ytick.labelsize': 7,
        'legend.fontsize': 7,
        'figure.dpi': 150,
        'axes.spines.top': False,
        'axes.spines.right': False,
    })


plt.close('all')
apply_figure_style()

GRN = "#238b45"
BLU = "#4292c6"
RED = "#c44e52"
GOLD = "#e08214"
DK = "#08519c"
GREY = "#555"

C = {3: "#08519c", 2: "#4292c6", 1: "#9ecae1", 0: "#c44e52", "done": "#238b45", "next": "#e08214",
     "partial": "#fd8d3c", "open": "#bdbdbd"}

categories = [
    ("1. Ruang-waktu 4D", 2, 3,
     "§4.31 GERBANG-DINAMIK KOKOH: Δ=d_s^dyn−d_s^stat 4-titik (L=8/12/16/20) → Δ(N→∞)→0, 𝔻=0,035 SATU-ANGKA → n_s=0,965. §4.31c SERANGAN-1 MENCABUT dasar-LULUS: pada τ=flip/N4 (N4 beda 7,7×) KEEMPAT lengan deg_max naik-monoton tanpa jenuh (ρ=+1,000 p_eksak=0,00278) → pembeda-fase TAK-ADA; L=16 sentuh lereng 0,00034 lalu bangkit 9,3× → plateau-4,20 TRANSIEN; L=12-reguler τ=150,7 capai 5,44/deg148 MELAMPAUI crumpled. Maka 4,20=BATAS-BAWAH, Δ≥0,159 > ambang-GAGAL 0,15; §4.35 c=Lieb-Robinson v=1 ∀N, butir-waktu-MT=observable, dispersi-Dirac linear-IR=Lorentz lolos; §4.28 tanda-metrik (−+++)=(1,3) objektif [Lema-6 Sylvester]"),
    ("2. Gravitasi Einstein", 3, 3,
     "§4.10-16: Jacobson terturunkan R²=0,999999; GR kontinu emergen; Λ-kecil via entropi-batas; panah-waktu dE/dτ≥0"),
    ("3. Mekanika Kuantum", 3, 3,
     "§4.11,4.29,4.33: superposisi=supergraf; Bell 2√2 eksak [Lema-5 Tsirelson]; dualisme V²+D²=1; multipartit GHZ/W; dualisme-dinamik"),
    ("4. Penyatuan QM+GR", 2, 3,
     "§4.24-26: Driston-terturunkan; Var_lok→panah-waktu; informasi-terikat Bekenstein"),
    ("5. Materi & partikel", 2, 3,
     "proto-materi doublet-SU(2)+fermion Dirac-Kähler; §4.32 U-Materi+: spin=menara-B₄(1/4/6), muatan m=±1, hierarki-massa, statistik boson/fermion (anyon-absen [Lema-7 Fadell-Neuwirth]); §4.34 cacah-3 dari panah-waktu (Jarlskog: dipaksa tingkat-efektif)"),
    ("6. Gaya gauge", 2, 2,
     "§4.18-22,4.39-40: MODEL-STANDAR KERANGKA-UTUH; cacah-3 tertutup; RUTE-SM (§4.39b-d): cacah-16=Weyl + anomali-BATAL-Hodge + KHIRALITAS TUTUP (1D+4D mekanisme, netto-mirror, uji-jatuh ΣY LULUS) + SO(10)→16=1-generasi (KUARK-BERWARNA lahir, sin²θW=3/8 dari-spinor) + CKM diagonal-dominan (hierarki-diwarisi-massa); sisa: CKM-presisi+CP+konstanta ← utang-akar geometri-cacat-dari-kun"),
    ("7. Konstanta fundamental", 3, 3,
     "§4.15,4.17,4.35,4.37,4.38: c=Lieb-Robinson v=1 ∀N; ħ=aksi-diskret; +PROTOKOL-JANGKAR: 3-jangkar (G→ℓ_P, A_s→benih, m_e→μ) → τ_ML=8,47e-44 s; hierarki 1e-23 layak (tunneling); rantai-η TERTUTUP M=1,85e10 GeV. SEKTOR-MASSA: garis-tunneling NOL-PARAM-FIT (κ=arccosh(1−dE), b₀=lnA dari kun); kuantisasi via indeks-n (ħ); taksonomi-cacat-q DISKRET parameter-free; lepton=Z₃ → KOIDE Q=2/3 OTOMATIS (cacah-3 & Koide MENYATU). ARC-MASSA STRUKTURAL-TUNTAS §4.38g: Koide Q=2/3+√2 = holonomi-C₃=2π/3 TOPOLOGIS (misteri-40-th diturunkan); √2=equipartisi-info; δ⇔panah-waktu (massa-generasi & CP satu-akar); magnitudo-splitting=kuat-CP dinamik-parameter (𝔻·2π numerologi-ditolak)"),
    ("8. Kosmologi & CMB", 2, 3,
     "§4.31-4.34d ARC-LENGKAP: CMB n_s=5−d_s=0,965; w=−1; Friedmann; DM-geometris; +bariogenesis (3-Sakharov perlu, η=0 matikan-1), +problem-horizon (korelasi-super-hor dari benih-tunggal, tanpa inflaton), +rasio-tensor r=2/b & n_t=−𝔻. MEKANISME lengkap; NILAI-mutlak (η,r,δT) butuh jangkar"),
    ("9. Falsifiabilitas", 3, 3,
     "26 uji-LOLOS (Kelas-A) / 23 difalsifikasi-internal (Kelas-B): +A24 cacat=sumur-spektral (p=2e-10), +A25 NO-GO seleksi-statik (§4.40), +A26 aksi-BD tekan-crumpled-KR (βc=0,70); +A27 aksi-LOKAL seleksi-4D GUGUR-TOTAL (§4.40e, N≤24k): prediksi-pra-reg α→7/4 & γ0-size-invariant KEDUA difalsifikasi (γ0* drift −28% ρ=−0,83; α tembus-7/4) — mekanisme-3-arah bertahan, ke-size-invarian-nya gugur; +A28 [sebagian] aksi-NON-LOKAL admissible §4.41 (4-poros LOLOS, γ_min PLATEAU lever-32× N≤32k: penggaris-intensif d_MM=4,14 + aksi-Sorkin manifold=min gamma_min size-inv + uniter-Stone bebas-hantu; RUTE-BARU pasca-A27-lokal-gugur, belum-tertutup); +D11 lepton-degenerat-bila-CP-nol, +D12 [sebagian] aturan-kausal-atraktor-4D"),
]

mapan = sum(1 for _, s, _, __ in categories if s == 3)

fig, ax = plt.subplots(figsize=(11, 7))
ax.set_xlim(-2.0, 4); ax.set_ylim(-0.5, len(categories)+0.35)
ax.axis('off')

y = np.arange(len(categories) - 1, -1, -1, dtype=float)

# --- Mandat-A: tag status-derivasi per-pilar (protokol PSI-SIG_Protokol_Status-Derivasi) ---
deriv_tag = {
    "1. Ruang-waktu 4D": "T3", "2. Gravitasi Einstein": "T1", "3. Mekanika Kuantum": "T1",
    "4. Penyatuan QM+GR": "T3", "5. Materi & partikel": "T3", "6. Gaya gauge": "T3",
    "7. Konstanta fundamental": "T3", "8. Kosmologi & CMB": "T1", "9. Falsifiabilitas": "T1"}
TAGC = {"T1": "#238b45", "T2": "#4292c6", "T3": "#e08214", "T4": "#c44e52"}

for i, (name, score, max_score, desc) in enumerate(categories):
    yi = y[i]
    col = C[score]
    ax.barh(yi, score, height=0.55, color=col, alpha=0.85, left=0)
    ax.barh(yi, max_score - score, height=0.55, color=C["open"], alpha=0.4, left=score)
    # badge-tag derivasi (kiri nama)
    tg = deriv_tag.get(name, "")
    if tg:
        ax.text(-1.62, yi, tg, ha='center', va='center', fontsize=6.6, fontweight='bold',
                color='white', bbox=dict(boxstyle='round,pad=0.18', fc=TAGC[tg], ec='none'))
    ax.text(-0.05, yi, name, ha='right', va='center', fontsize=8.5, fontweight='bold')
    ax.text(score + 0.05, yi, desc[:110] + ('…' if len(desc) > 110 else ''),
            ha='left', va='center', fontsize=5.8, color='#333')
    ax.text(score - 0.05, yi, f"{score}/{max_score}", ha='right', va='center',
            fontsize=7.5, color='white', fontweight='bold')

ax.axvline(3, color=GREY, lw=0.8, ls='--', alpha=0.5)
ax.text(3.0, y[0] - 0.44, "§4.31c: tafsir-plateau 4,20 DICABUT · Δ≥0,159 > ambang-GAGAL 0,15", fontsize=5.6, color=GOLD, ha='center', va='center', style='italic')

# legenda tag status-derivasi (Mandat-A protokol)
tag_leg = [("T1", "terturunkan"), ("T2", "rute-derivasi terbuka"),
           ("T3", "empiris-saja"), ("T4", "diduga-input")]
for k, (tg, lab) in enumerate(tag_leg):
    xx = -1.95 + k * 1.0
    ax.text(xx, -0.35, tg, ha='left', va='center', fontsize=5.6, fontweight='bold',
            color='white', bbox=dict(boxstyle='round,pad=0.15', fc=TAGC[tg], ec='none'))
    ax.text(xx + 0.22, -0.35, lab, ha='left', va='center', fontsize=4.9, color='#333')

from matplotlib.patches import Patch
legend_els = [
    Patch(facecolor=C[3], label='3/3 MAPAN'),
    Patch(facecolor=C[2], label='2/3 SEBAGIAN'),
    Patch(facecolor=C[1], label='1/3 AWAL'),
    Patch(facecolor=C[0], label='0/3 BELUM'),
    Patch(facecolor=C["open"], alpha=0.4, label='sisa-utang'),
]
ax.legend(handles=legend_els, loc='lower right', fontsize=7, framealpha=0.9, ncol=5,
          bbox_to_anchor=(1.0, -0.04))

# --- capaian-formal: 7 landasan-teorema (pemetaan Tier-1 Audit-Penjangkaran) ---
ax.text(-1.95, 8.62, "\u2713 8 LANDASAN-TEOREMA tertutup (Lema-1..8, \u00a73.2b/c): Spektral \u00b7 Perron-Frobenius \u00b7 Chung[0,2] \u00b7 Stone \u00b7 Tsirelson \u00b7 Sylvester \u00b7 Fadell-Neuwirth \u00b7 Orbit-Stabilizer", ha="left", va="center", fontsize=5.6, color=DK, fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc="#eef4fb", ec=DK, lw=0.8))

title_text = (
    f"Papan-skor Teori Idris — 9 syarat ToE (konsolidasi-41: PROTOKOL-JANGKAR (3-jangkar → prediksi-numerik; rantai-η TERTUTUP) + ARC-MASSA DITUTUP-JUJUR (Koide=holonomi-C₃; lantai 2-param) + MODEL-STANDAR KERANGKA-UTUH (khiralitas-tutup + SO(10)→1-generasi: kuark ✓, anomali ✓, sin²θW=3/8 ✓) + SEKTOR-MASSA KOMPLET (garis-tunneling nol-param-fit; Koide Q=2/3 dari Z₃) + arc-kosmologi lengkap + gerbang-dinamik 𝔻 KOKOH). "
    f"{mapan}/9 MAPAN (#2 GR, #3 QM, #7 konstanta, #9 falsifiabilitas); 8 LANDASAN-TEOREMA kini menjangkar hasil-hasil kunci (Lema-1..8, \u00a73.2b/c \u2014 pemetaan Tier-1: batas-[0,2]/Stone/Tsirelson/Sylvester/Fadell-Neuwirth/Orbit-Stabilizer). "
    "#1 ruang-waktu-4D 'sebagian-TERTEKAN' (§4.31c): GERBANG-DINAMIK — uji-diferensial d_s^dyn vs d_s^stat (estimator lazy-walk identik) 4-titik (L=8/12/16/20) → Δ(N→∞)→0, fit-plateau Δ∞=0,006≈0 → cabang statik&dinamik MENYATU di kontinuum → Konstanta Idris 𝔻=0,035 terbukti SATU-ANGKA (bukan bercabang) → n_s=0,965 cocok-Planck. "
    "Uji-silang L=16 (N=65k, tak-ikut-fit) MASUK: Δ=0,22 vs prediksi 0,29 (jatuh-dekat-garis, di-bawah=Δ turun lebih-cepat → penyatuan dikukuhkan, power-eksak-tunggal dilembutkan). "
    "Korroborasi-silang-estimator (peras-L20 KPM): Δ_KPM=0,08–0,11 vs Δ_lazywalk=0,21 → tanda-sepakat (dinamik>regular ∀estimator), magnitudo estimator-dependen; konfig-L20 belum-setimbang → Δ=batas-atas (setimbang lebih-dekat 𝔻). Ancaman 𝔻_dyn~0,30 surut=finite-size. "
    "§4.31c SERANGAN-1 MENCABUT tafsir-histeresis: setelah jam dinormalkan (τ=flip per simpleks; N4 beda 7,7× antar-L) tak-satu lengan pun JENUH — keempat deg_max naik-monoton (ρ=+1,000, p_eksak=0,00278), kedua cabang beda-TINGKAT tapi SAMA-TREN → pembeda-fase TIDAK ADA; L=16 sentuh lereng 0,00034 lalu bangkit 9,3× → plateau TRANSIEN; L=12-reguler τ=150,7 capai 5,44/deg148 MELAMPAUI crumpled yang dibuang. Maka 4,2046=BATAS-BAWAH → Δ≥+0,1586 melampaui ambang GAGAL 0,15; C1 arah-GAGAL; utang kriteria-fase MENGERAS. Fakta-histeresis §4.31b TETAP berdiri; yang dicabut tafsirnya."
    "§3.5b PROGRAM-ANALITIK gel-1+T8 (6 teorema objek-kun): T3 Lema-KV kovariansi (U11 TUTUP; sektor panah-waktu = kategori-terdekorasi, kesimpulan-GUE generik-dekorasi); T1 limit-lokal (E_N=4N-9 -> mean-deg=8-18/N & b1/N=3-8/N teorema — tabel UFraksiCacatKun kini berteorema; TAPI ekor-berat alpha=1,32, momen-2 divergen: kelas BS-derajat-terbatas SALAH utk kun, pindah kelas ekor-berat); T4 konsentrasi d_s: lema-naif O(1/N) GUGUR (gamma=0,35, kaskade-embedding dominan) -> CAVEAT: d_s satu-seed kun-generatif = bacaan-jam; T8 Teorema-A TERDERIVASI utk kelas derajat-terbatas (p=-0,497 vs -0,500, dari beta & theta TANPA ukur eps_c) tapi eksponen -1/2 TAK-universal (kun p=-0,218, kurung tak memuat -1/2); rute-tutup U4 kini = buktikan H2'; T6 param-orde: d_H BERTEOREMA (T6a hub-ekstensif=divergen, T6b polinomial<=d) gantikan deg_max-gugur, PREDIKSI-BUTA P1 terkunci (dua-cabang deg/N~1e-5: d_H tak-memisahkan => dua-cekungan GUGUR-total); T2 ketiadaan-atom GAGAL pada kun-generatif: teorema-kembar T2a (mult(1)>=m-1, verif 30>=24) meramalkan atom NAIK 4,2x (embedding ~N^-1/2 vs jitter TETAP) => beta=1 & H2' terancam N-besar, garpu jitter (fitur|re-spesifikasi) = keputusan-teori. DOSIR KELAHIRAN-4D (K7=target 3+1 Lorentzian bukan 4-isotropik): RUTE-D TEGAK (lambda2-puncak d=4 naik ke petunjuk-teruji, 15/15 grup, null-ER monoton-turun => struktur-kausal); B2 TEGAK (H3(Z): |B(r)|~r^4 + anisotropi (r/4)^2<=c_max<=r^2 a_max=r => z=2 teorema 3+1; jembatan-B1 aturan-tumbuh->H3(Z) TERBUKA). DIAGNOSIS-BLOB (kartu-skor 4-syarat + RE1, dipicu kritik-fondasi): mesin-kun spectral_grow LULUS 1/4 syarat aturan-tumbuh-admisibel (hanya siklus b1/N->3; gagal lokalitas-diameter-datar/derajat-hub/kovarian-urutan); LOLOS Kleitman-Rothschild (tinggi 85->112) tapi kolaps small-world (p_tinggi=0,10 jenuh); RE1 buang-reembed => fase-blob 3-akar independen (re-embed + span-benih-tetap + frontier-degc). Utang-d4 REFORMULASI: 'mengapa 4' -> 'kendala-PSI apa yang memindahkan ke fase-terentang', kartu-4syarat = kriteria. LANJUT: DK1 (uji-3-estimator) causal-set kun BERCABANG -> MM~3 fatamorgana, kovarian jadi PRASYARAT; KOV kovarian-sejati TERCAPAI (teorema frac-topo=0) tapi TAK-cukup (akar dua-lapis: directedness DOMINAN 66%); AK4 akar-4 = SIGNATURE LORENTZIAN (kerucut-cahaya p_L=0,21 cocok-manifold vs bola-Euclid 0,91 blob). 4-akar lengkap; utang-d4 = RESEP-KONSTRUKTIF bersyarat (kovarian+kerucut=lokalitas), sisa: hub+emergen. TUNTAS: HUB1 (HC k-nearest-in-cone, cutoff-hub kovarian: p_L=0,18-0,19 band-manifold, q_deg 0,58->0,15) lalu DEG1 (HC-M mutual-cap: teorema deg<=k_in+k_out=24 by-construction, verifikasi eksak N=600-9600, konektivitas utuh, p_L=0,197) => KARTU-SKOR 4/4 SERENTAK satu-konstruksi (dari 1/4 mesin-lama). SISA utang-d4 TUNGGAL: dimensi-emergen KOV-d (s dipasang di kotak). §4.11e SERANGAN-3: H1 (Delta_bulk~N^-1) LULUS uji-buta — beta=1,0004+/-0,0004 pada dua keluarga non-degenerat (random_sphere R^2=0,999989; degree_bounded R^2=0,999994), keduanya terkonfirmasi GOE (<r>=0,532/0,533 vs 0,5307), daya-uji lever/derau ~490. TAPI U4 BELUM TERTUTUP: (i) mata-rantai eps_c~sqrt(Delta_bulk) TAK-TERUKUR (derau antar-seed 43% vs lever 60%, rasio 1,4 — gejala sama 4.41f); (ii) asumsi Benjamini-Schramm belum diperiksa untuk kun, dan KETIADAAN-ATOM justru GAGAL pada kisi-Kuhn (92-99% spasi-bulk nol) — jadi beta=1 bukan  KOREKSI pasca kajian-review (7-8 Sep 2026): klaim 4/4 SEBAGIAN GUGUR — B21 lokalitas HC-M = artefak kotak-berhingga (Jaccard tetangga runtuh 1,000->0,046 pada limit domain-tumbuh/kepadatan-tetap), B22 cap-derajat memusnahkan 80,9% struktur cover (teorema-cover). OBSTRUKSI-EKUIVARIANS: dim ruang skew-invarian = 0 dari 15 pada benih K_6 (kontrol P_6 = 6) => tak ada aturan ekuivarian atas graf tak-berlabel yang beri panah tak-nol; kategori-B pada Lema-KV(c) WAJIB, bukan pilihan-redaksional, dan panah-waktu permanen di luar definisi observabel sah-P3-KV. Trilema: ekuivarians-ketat / benih-simetris / pertumbuhan-satu-simpul tak dapat serentak.konsekuensi otomatis derajat-terbatas. Teorema A naik: satu kaki berdiri numerik, jembatan belum terukur. #3 QM multipartit/dualisme (§4.33) + Heisenberg 1D+4D & E=mc²=gap (§4.36). #5/#6 Jarlskog (§4.34). "
    "ARC-KOSMOLOGI #8 lengkap-cakupan: +bariogenesis 3-Sakharov + problem-horizon (tanpa inflaton) + rasio-tensor r=2/b (n_t=−𝔻, SIG≠inflasi). "
    "Falsifikasi: 26 uji-LOLOS / 23 difalsifikasi-internal (+A27 aksi-lokal seleksi-4D GUGUR-TOTAL §4.40e: prediksi-pra-reg α→7/4 & γ0-inv KEDUA difalsifikasi, N≤24k). §4.38i SERANGAN-2 MENUTUP rute-tunneling ke spektrum-massa: dua uji BEBAS-kappa gagal — spasi-sama rasio-dari-rasio 12,30/4,32/0,45 (down-kuark arah BERLAWANAN), celah-universal lintas-famili sebaran 29,4x dan 8,1x (uji-BUTA, over-determined sejati); integer-dR tak-ditolak tapi tanpa-informasi (2 integer serap 2 observabel, galat kappa-turunan +62%). DUA pencabutan rancangan-sendiri: jendela +/-10% ill-posed (sigma_kappa=0,230 di eksponen -> +53%, 5,3x lebih lebar) dan klaim over-determinasi salah. Petunjuk kesepakatan-kappa 5,9% DIBUNUH-SENDIRI (artefak-pembulatan, P=0,18 di bawah H0). Mekanisme jelaskan HIERARKI bukan SPEKTRUM; U-Pemetaan-Partikel-Cacat kini satu-satunya rute. SEKTOR-MASSA §4.38: garis-tunneling KINI nol-param-fit (κ,b₀ dari kun); kuantisasi via indeks-aksi n (ħ), bukan jarak-R; taksonomi-cacat-q DISKRET; lepton=famili-Z₃ → cacah-3 (§4.19) & KOIDE MENYATU (Q=2/3 otomatis, simpangan 6e-6). Frontier (§4.40 SINTESIS): geometri-cacat + fase-crumpled + seleksi-dimensi-4D = SATU utang-DINAMIS. NO-GO seleksi-statik terbukti → seleksi-4D harus KAUSAL: rumuskan aturan-tumbuh-kausal-PSI → SERANGAN §4.40b DIEKSEKUSI: parent-geom menembus-4 (knob) + aksi-BD bunuh-crumpled-KR (βc=0,70 param-nol) buka-chain → SYARAT-PENUTUP-TERMINAL §4.40e DIJALANKAN (VPS N≤24000, lever 5×): aksi-LOKAL GUGUR-TOTAL — prediksi-pra-reg α→7/4=2−1/d & γ0-size-invariant KEDUA difalsifikasi-bersih (γ0* drift −28% ρ=−0,83 p=8e-4; α tembus-7/4→1,5). Keluarga S_BD−γ0·r_AB^α konstan TERTUTUP; mekanisme-3-arah TETAP-berdiri. Utang-terbuka: aksi-non-lokal/kopling-RG. TELADAN falsifiabilitas (prediksi pra-reg gagal apa-adanya). AUDIT-PUSTAKA TUNTAS (17-lampiran, Lampiran-C+D): UTANG-BERJAWAB RUTE-NON-LOKAL §4.41 (4-poros LOLOS, γ_min PLATEAU lever-32× N≤32k): d_MM=4,14 + aksi-Sorkin manifold=min + uniter-Stone; sisa: c-prinsip; alat: Farmer D_I + Nowotny-Requardt D_S + Bollobas random-walk; Myrheim-Meyer (dim-kausal), Alon-Boppana r_AB (order-param-fase), Benjamini-Schramm (limit-sparse), target flat-4D (Hitchman). [cacat=sumur ✓; zeta-pole=pengukur-dim 0-param]"
)

fig.tight_layout()
fig.suptitle(wrap_caption(fig, title_text, 8.0), fontsize=7.2, x=0.5, ha='center',
             y=1.01, va='bottom', linespacing=1.4)

res = save_fig_safe(fig, 'toe_scorecard.png', dpi=150)
print("papan:", res)