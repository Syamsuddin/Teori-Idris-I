import json, re, numpy as np
G = json.load(open("handoff/SINT_ujijatuh_data.json"))
V = dict(FIG="430aec44-24c0-444a-9ae8-f51ae69ff44e", DATA="88d02e17-1990-4876-8dcd-40752e2e0b4d",
         P0="8f8775fa-12bc-4dac-9f02-bdd53bd66596", P5B="50057c1d-ed6b-463b-8a10-c38b6e23797c",
         P5C="09ecc632-4dc0-4448-a661-de46b76ad955", P6="70114065-79ea-4d41-914a-2dace2c22f65")
MK = lambda v: "{{" + "artifact:" + v + "}}"
m = lambda x, nd=2: f"{x:.{nd}f}".replace(".", "{,}")
t = lambda x, nd=2: f"{x:.{nd}f}".replace(".", ",")
def sci(x, nd=1):
    s = f"{x:.{nd}e}"; a, e = s.split("e"); return f"{a.replace('.', '{,}')}\\times10^{{{int(e)}}}"

# ---------- T1 ----------
T1 = G["T1_teorema4"]
mp_n1 = [h for h in T1["mpmath"] if h["n"] == 1]
mp_max = max(max(abs(h["marg_lo"]), abs(h["marg_hi"])) for h in mp_n1)
mp_err = max(h["err_double"] for h in T1["mpmath"])
# ---------- T2 ----------
F = G["T2_regulasi"]["faktorial"]; REP = G["T2_regulasi"]["reproduksi"]; CF = G["T2_tambahan_pembaur_durasi"]
def arm(key): return [F[f"{key}|{s}"] for s in [0, 1, 2]]
def rng_(vals, nd=2): return f"{t(min(vals), nd)}–{t(max(vals), nd)}" if abs(max(vals) - min(vals)) > 10 ** (-nd) else t(vals[0], nd)
rateB = [400 / F[f"kel+B|{s}"]["steps"] for s in [0, 1, 2]]
rows2 = [("kelengkungan, belah+hapus (aturan makalah)", "kel+B", "laju makalah"),
         ("acak, belah+hapus", "acak+B", "laju makalah"),
         ("kelengkungan, tanpa hapus", "kel+T", "laju sendiri (cepat)"),
         ("acak, tanpa hapus", "cepat", "laju cepat (= baris 3)"),
         ("acak, tanpa hapus", "acak+T", "laju makalah"),
         ("acak, tetangga acak, tanpa hapus (kontrol makalah, laju dikoreksi)", "acak+Tacak", "laju makalah")]
tab2 = "| # | seleksi dan operasi | laju | $P(\\langle N\\rangle_{\\rm sisi}>1)$ | derajat maks | langkah |\n|---|---|---|---|---|---|\n"
for k, (lab, key, lj) in enumerate(rows2, 1):
    if key == "cepat":
        p1 = [CF[str(s)]["p1"] for s in [0, 1, 2]]; dm = [CF[str(s)]["dmax"] for s in [0, 1, 2]]; st = [CF[str(s)]["steps"] for s in [0, 1, 2]]
    else:
        a_ = arm(key); p1 = [r["p1"] for r in a_]; dm = [r["dmax"] for r in a_]; st = [r["steps"] for r in a_]
    tab2 += f"| {k} | {lab} | {lj} | {rng_(p1, 3)} | {min(dm)}–{max(dm)} | {min(st)}–{max(st)} |\n"
dsB = [r["ds_small"] for r in arm("kel+B")] + [r["ds_small"] for r in arm("acak+B")]
# ---------- T3 ----------
T3 = G["T3_entropi"]; EQ = G["T3_tambahan_garis_dasar"]
tab3 = "| skenario | $S$ turun pada | penurunan terbesar | plato ($t\\geq60$) | medan acak iid | ekuipartisi (termal) |\n|---|---|---|---|---|---|\n"
for k, nm in [("A", "A injeksi konstan"), ("B", "B injeksi melemah"), ("C", "C + gesekan")]:
    r = T3[k]; e = EQ[k]
    tab3 += (f"| {nm} | {r['n_turun']} dari {r['n_interval']} interval | ${m(r['turun_maks'], 3)}$ | ${m(r['plato'], 3)}\\pm{m(r['plato_sd'], 3)}$ "
             f"| ${m(e['iid'], 3)}\\pm{m(e['iid_sd'], 3)}$ | ${m(e['eq'], 3)}\\pm{m(e['eq_sd'], 3)}$ |\n")
d_iid = [EQ[k]["plato"] - EQ[k]["iid"] for k in "ABC"]; d_eq = [EQ[k]["plato"] - EQ[k]["eq"] for k in "ABC"]
# ---------- T4 ----------
T4 = G["T4_laju"]["tabel"]; ciso = G["T4_laju"]["c_iso_manhattan"]
row4 = lambda e, T: [r for r in T4 if abs(r["eps"] - e) < 1e-12 and r["T"] == T][0]
tab4 = "| ambang $\\varepsilon$ | jendela $T$ | $c$ lemah ($A{=}0{,}05$) | $c$ kuat ($A{=}4$) | rasio kuat/lemah | $c$ teori linear |\n|---|---|---|---|---|---|\n"
for e, lab in [(1e-4, "$10^{-4}$"), (1e-3, "$10^{-3}$"), (1e-2, "$10^{-2}$")]:
    for T in [14, 24]:
        r = row4(e, T)
        tab4 += f"| {lab} | {T} | ${m(r['c_lemah'], 3)}$ | ${m(r['c_kuat'], 3)}$ | ${m(r['rasio'], 4)}$ | ${m(r['c_linear'], 3)}$ |\n"
dev_lin = max(abs(r["c_lemah"] - r["c_linear"]) / r["c_linear"] for r in T4)
# ---------- T5 / T5b ----------
L5 = G["T5_tangga_dt_skrip"]; R5 = G["T5b_akurat_dan_mekanisme"]; runs = R5["runs"]
def agg(model, g, amp, tol=1e-6):
    rr = [r for r in runs if r["model"] == model and r["gseed"] == g and abs(r["amp"] - amp) < tol and r["rtol"] == 1e-11]
    k = np.array([r["kd"] for r in rr]); k6 = np.array([r["k6"] for r in rr]); p6 = np.array([r["pot6"] for r in rr])
    return dict(kd=k.mean(), kd_se=k.std(ddof=1) / np.sqrt(len(k)), k6=k6.mean(), k6_sd=k6.std(ddof=1), p6=p6.mean(), n=len(rr), E0=rr[0]["E0"])
orde = R5["orde"]
rat = lambda v: [v[i]["err"] / v[i + 1]["err"] for i in range(2)]
r06 = rat(orde["0.6"]); r20 = rat(orde["2.0"])
tab5 = "| amplitudo | $dt=0{,}005$ (bawaan) | $dt=0{,}002$ | $dt=0{,}001$ | integrasi akurat | Tabel 4 makalah |\n|---|---|---|---|---|---|\n"
paper4 = {"2.0": (6.90, 0.197), "3.0": (21.6, 0.626)}
for a in ["2.0", "3.0"]:
    cells = [f"${m(L5[f'{a}|{d}']['kasar_rata'], 3)}$ (hanyut ${m(100 * L5[f'{a}|{d}']['hanyut'], 1)}\\%$)" for d in ["0.005", "0.002", "0.001"]]
    A_ = agg("H2_sinh", 5, float(a))
    acc = f"${m(A_['k6'], 3)}$" + (f" $\\pm{m(A_['k6_sd'], 3)}$ sd" if A_["k6_sd"] > 1e-3 else " (sd $<0{,}001$)")
    tab5 += f"| {t(float(a), 1)} | " + " | ".join(cells) + f" | {acc} | ${m(paper4[a][1], 3)}$ |\n"
N5 = {a: (L5[f"{a}|0.001"]["N_rata"], agg("H2_sinh", 5, float(a))["p6"]) for a in ["2.0", "3.0"]}
amps = [0.6, 1.0, 1.5, 2.0, 2.5, 3.0]
scan = " · ".join(f"{t(a, 1)}: ${m(agg('H2_sinh', 5, a)['kd'], 3)}$" for a in amps)
d32 = agg("H2_sinh", 5, 3.0)["kd"] - agg("H2_sinh", 5, 2.0)["kd"]; d32_6 = agg("H2_sinh", 5, 3.0)["k6"] - agg("H2_sinh", 5, 2.0)["k6"]
k06 = agg("H2_sinh", 5, 0.6)["kd"]
dg = {g: agg("H2_sinh", g, 3.0)["kd"] - agg("H2_sinh", g, 2.0)["kd"] for g in [6, 7, 8]}
gb = R5["garis_dasar"]; am = R5["amp_disamakan"]
mech = [("$\\mathbb{H}^2$ + $\\sinh^2(d/2)$ (model makalah)", "H2_sinh", 3.0), ("$\\mathbb{H}^2$ + $d^2/4$", "H2_quad", am["H2_quad"]),
        ("datar + $\\sinh^2(d/2)$", "R2_sinh", am["R2_sinh"]), ("datar + $d^2/4$ (linear)", "R2_quad", am["R2_quad"])]
ref = agg("H2_sinh", 5, 3.0)["kd"]
tabM = "| target + potensial | amplitudo (energi $63{,}8$) | fraksi kasar | terhadap model makalah | pada amplitudo sama $3{,}0$ |\n|---|---|---|---|---|\n"
for lab, mm, a in mech:
    A_ = agg(mm, 5, a); S_ = agg(mm, 5, 3.0)
    tabM += f"| {lab} | ${m(a, 3)}$ | ${m(A_['kd'], 3)}\\pm{m(A_['kd_se'], 3)}$ | ${m(A_['kd'] / ref, 2)}\\times$ | ${m(S_['kd'], 3)}$ |\n"
ratio_flat = agg("R2_sinh", 5, am["R2_sinh"])["kd"] / ref; ratio_hq = agg("H2_quad", 5, am["H2_quad"])["kd"] / ref
# ---------- T5c ----------
C = G["T5c_ambang"]; K = C["kerapuhan"]
tabC = "| graf | $\\lvert E\\rvert$ | $\\lambda_1$ | kurung grid | awal (interp. log, beku) | awal (interp. linear) | awal pada sisi tertegang | $r$ sisi tertegang |\n|---|---|---|---|---|---|---|---|\n"
rmax = []
for g in ["5", "6", "7", "8"]:
    c_ = C[g]; br = K["brackets"][g]; nm = "5 (makalah)" if g == "5" else g
    xs = np.array([r["N0_mean"] for r in c_["rows"]]); ys = np.array([r["kd"] for r in c_["rows"]])
    i = [k for k in range(len(ys) - 1) if ys[k] < 0.2 <= ys[k + 1]][0]
    lin = xs[i] + (0.2 - ys[i]) * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i])
    rr = float(np.arcsinh(np.sqrt(c_["N02_max"]))); rmax.append(rr)
    tabC += (f"| {nm} | {c_['nE']} | ${m(c_['lam1'], 3)}$ | $[{m(br[0], 1)};\\ {m(br[1], 1)}]$ | ${m(c_['N02_mean'], 3)}$ | ${m(lin, 3)}$ "
             f"| ${m(c_['N02_max'], 2)}$ | ${m(rr, 2)}$ |\n")
on = [C[g]["N02_mean"] for g in ["5", "6", "7", "8"]]
# ---------- T6 ----------
T6 = G["T6_panah_waktu"]; sd6 = [11, 12, 13, 14, 15]
def r6(p, ig): v = [T6[f"{s}|{p}|{ig}"]["err"] for s in sd6]; return min(v), max(v)
born = max(T6[f"{s}|cermin|dop"]["born"] for s in sd6)
tab6 = "| protokol | integrasi akurat (DOP853) | integrator skrip ($dt=0{,}002$) | nilai makalah (instans lain) |\n|---|---|---|---|\n"
for p, lab, pv in [("tetap", "graf tetap", "$7{,}9\\times10^{-3}$–$1{,}3\\times10^{-2}$"),
                   ("tumbuh", "tumbuh, mundur tanpa hapus (protokol makalah)", "$0{,}82$–$1{,}36$"),
                   ("cermin", "tumbuh, mundur dengan hapus-cermin", "—")]:
    a0, a1 = r6(p, "dop"); b0, b1 = r6(p, "skrip")
    fa = (f"${sci(a0)}$–${sci(a1)}$" if a1 < 1e-3 else f"${m(a0)}$–${m(a1)}$")
    fb = (f"${sci(b0)}$–${sci(b1)}$" if b1 < 0.5 else f"${m(b0)}$–${m(b1)}$")
    tab6 += f"| {lab} | {fa} | {fb} | {pv} |\n"

doc = r"""# Penilaian makalah *Teori Idris: Sintesis Terpadu Makalah I–IV* — uji-jatuh dan kelayakan jahit

*Protokol `analitik-matematis`. Ini dossier penilaian, bukan klaim-teori baru; tak satu pun dokumen-master diubah. Kesembilan skrip penulis dijalankan apa adanya, dan tabel makalah direproduksi pada benih bawaan (Tabel 5 pada ketiga benih, Tabel 6 pada dua benih). Enam uji-jatuh dibekukan dalam empat pra-registrasi sebelum datanya dihitung: __P0__ (sha256 `747aef24`), __P5B__ (`4a66c514`), __P5C__ (`212eb206`), __P6__ (`00e93fe9`). Semua angka di bawah dihitung dalam sesi ini dan tersimpan di __DATA__.*

![Uji-jatuh makalah Sintesis: delapan panel](__FIG__)

## 0. Vonis ringkas

Makalah ini dokumen paling disiplin dalam seri Idrisy. Ia memberi tabel tingkat-klaim, mencabut klaim lamanya sendiri (perlambatan $2{,}5\%$), menurunkan klaim yang sebelumnya terlalu kuat (Unruh, Hawking, Casimir ke Level 1; $d_s=2$ tidak diklaim), dan menyatakan terbuka bahwa ia tidak memuat gravitasi. Inti analitiknya benar. Lapisan numeriknya belum siap: tiga angka harus diganti, dua klaim ternyata terpasang oleh konstruksi atau oleh protokol, dan satu klaim melewati uji berisiko dengan kontrol yang sudah dikoreksi.

| # | klaim makalah | uji | hasil | status |
|---|---|---|---|---|
| 1 | Teorema 4 (a)–(d), Jarak Idrisy | lema dulu, lalu mpmath 50 digit | tegak; keluaran `False` skrip berasal dari pembulatan pada kasus kesetaraan $n=1$ | **tegak** (kebaruan belum diperiksa) |
| 2 | Prediksi 8, regulasi-diri | faktorial seleksi × operasi, laju disamakan | aturan kelengkungan $0$; acak dengan operasi dan laju yang sama __P1ACAK__ | **lolos uji berisiko**, internal-model |
| 3 | Tabel 4, Transisi Idrisy | integrasi akurat, ansambel, empat graf | angka Tabel 4 adalah artefak integrator; kaskade bergantung-amplitudo memang ada, tetapi landai dan bergantung-graf | **angka diganti**; "transisi" dilemahkan |
| 4 | penggerak kaskade $[m,m]\subseteq u$ | desain 2×2 target × potensial | kelengkungan target menjelaskan __HQ__ kaskade; potensial nonlinear di ruang datar __FLAT__ | **arah memihak makalah** |
| 5 | Proposisi 2, Ambang Idrisy | awal kaskade lintas empat graf | awal pada __ONLO__–__ONHI__ kuanta per sisi (rerata), $r\approx__RLO__$–$__RHI__$ pada sisi tertegang; tanpa ambang tajam | definisi sah; **keuniversalan tak terputuskan** |
| 6 | Postulat 6 dan Prediksi 6, entropi tak turun | keluaran skrip makalah sendiri dan dua garis-dasar | $S$ turun pada 12–13 dari 23 interval; plato tak terbedakan dari acak maupun termal | **gugur** untuk "tidak turun" |
| 7 | Prediksi 5 dan Postulat 6, panah dari pertumbuhan | protokol cermin, integrasi akurat | sistem kembali ke $10^{-12}$ bila pertumbuhan dicerminkan | **tautologis**: panah = asimetri protokol |
| 8 | Proposisi 3 dan Prediksi 7, universalitas $c$ | jendela tak-tersensor, teori linear eksak | tepi-depan universal (sifat generik); acuan "nilai teoretis 1" keliru; Gambar 5 masih memuat artefak jendela | **sebagian**; acuan diganti |

Untuk pertanyaan "bisakah dijahit": **bisa, sebagai sektor materi bersyarat, bukan sebagai pengganti kerangka.** Postulat 1 makalah mengubah ontologi P1 dan dinamikanya bertabrakan dengan P2–P4 di tiga titik. Karena itu penjahitan menuntut satu keputusan di tingkat postulat lebih dulu (§3).

## 1. Apa yang dibawa makalah

Objek tunggalnya adalah struktur kompleks lokal $J_v$ ($J^2=-I$) di setiap simpul, dihubungkan oleh transport simplektik $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$ pada sisi. Cacah partikel antar-vakum adalah Norma Idrisy defek $C_{vw}=J_wU_{vw}-U_{vw}J_v$; Teorema 4 menyatukan cacah partikel, fidelitas, kompleksitas sirkuit, dan jarak Siegel sebagai fungsi satu himpunan sudut pelintiran. Medan $J$ berevolusi sebagai sigma-model bernilai $\mathrm{Sp}(2n,\mathbb{R})/U(n)$. Waktu Idrisy adalah panjang lintasan hiperbolik total, rezim Planck didefinisikan sebagai $\langle N\rangle_{\rm sisi}\gtrsim1$, dan aturan kelahiran bersyarat-kelengkungan berperan sebagai regulator ultraviolet. Semua ini dirumuskan sebagai tujuh postulat dengan tabel tingkat-klaim (Level 1 dikenal, Level 2 dibuktikan atau numerik, Level 3 program).

Dua koreksi dari penilaian terdahulu sudah diadopsi penulis: catatan bahwa komposisi gencetan dua-tahap mungkin sudah dikenal di optika kuantum (Prediksi 1), dan penurunan Unruh, Hawking, Casimir ke Level 1.

## 2. Uji-jatuh

### 2.1 Teorema 4 (T1)

**Lema yang ditulis lebih dulu.** $f(u)=\sinh^2\sqrt u$ punya deret Taylor berkoefisien positif, sehingga cembung dengan $f(0)=0$. Dengan $u_i=r_i^2$ dan $\sum u_i=d^2/4$, Jensen memberi batas bawah dan superaditivitas memberi batas atas. Teoremanya benar secara analitik.

**Hasil.** Sampel skrip (2000, benih 42) direplikasi persis. Pelanggaran relatif terburuk adalah $__T1LO__$, terjadi pada $n=1$ dengan $\langle N\rangle\approx1{,}5\times10^4$, padahal untuk $n=1$ kedua batas *sama dengan* $\langle N\rangle$. Pada $n>1$ semua margin positif, terkecil $__T1N1__$. Perhitungan ulang 20 sampel terburuk dengan mpmath 50 digit memberi margin tepat $__MPMAX__$ untuk $n=1$; $\langle N\rangle$ presisi-ganda dan mpmath berselisih paling banyak $__MPERR__$ relatif. Jadi `False` dari skrip adalah artefak toleransi mutlak pada $\langle N\rangle$ besar. Butir (d) memberi margin relatif minimum $+2{,}85\times10^{-4}$, cocok dengan Tabel 2.

**Dua catatan.** (i) Tabel 2 menulis galat relatif butir (b) sebesar $-1{,}1\times10^{-9}$. Skrip tidak mencetak galat relatif sama sekali, dan perhitungan ulang dari sampel yang sama memberi $-2{,}0\times10^{-7}$. Angka itu tidak dapat direproduksi dari skrip yang disertakan. (ii) Prediksi beku saya (pelanggaran relatif presisi-ganda $\leq10^{-9}$) gugur secara harfiah karena perkiraan saya tentang besarnya pembulatan terlalu optimistis. Titik-gagalnya (contoh-tandingan yang bertahan pada mpmath) tidak terpicu.

**Status.** Tegak. Ketaksamaannya adalah konveksitas elementer (Jensen, AM–GM, $\sinh x\geq x$); kebaruannya belum diperiksa terhadap literatur.

### 2.2 Regulasi-diri (T2)

**Reproduksi.** Pada benih 0, aturan endogen memberi median $\langle N\rangle_{\rm sisi}=__RMED__$, $P(\langle N\rangle_{\rm sisi}>1)=__RP1__$, derajat maks __RDM__ dalam __RST__ langkah. Kontrol makalah memberi median $__CMED__$, $P=__CP1__$, derajat maks __CDM__ dalam __CST__ langkah. Kontrol itu **tidak** berlaju sama: skrip memakai `max(1, int(RATE))` dengan $\mathrm{RATE}=__RATE__$, sehingga kontrol melahirkan 1 simpul per langkah. Operasinya pun berbeda (tetangga acak, tanpa hapus, tanpa triangulasi). Kalimat "laju dan latar sama" di §9.2 tidak sesuai dengan apa yang dikerjakan skrip.

**Faktorial dengan laju disamakan** ($V=400$, tiga benih):

__TAB2__
**Vonis.** Titik-gagal beku (acak dengan belah+hapus pada laju makalah memberi $P\leq0{,}05$) **tidak terpicu**: baris 2 memberi __P1ACAK__. Atribusi makalah — yang meregulasi adalah aturan seleksi, bukan operasinya — bertahan terhadap kontrol yang sudah dikoreksi. Ini satu-satunya klaim makalah yang lolos uji berisiko ber-pra-registrasi, dan sifatnya internal-model (tidak berhadapan dengan data luar).

**Prediksi saya yang gugur.** Saya meramalkan penghapusan esensial bagi regulasi; baris 3 memberi $P=0$. Uji tambahan (tak dibekukan, baris 4) menunjukkan tafsirnya terbaur durasi: tanpa penghapusan, aturan kelengkungan mencapai $V=400$ dalam 75–161 langkah dengan hub derajat 119–134, dan pertumbuhan acak pada laju cepat yang sama juga teregulasi. Peran penghapusan tidak terpisahkan oleh desain ini. Catatan sampingan: operasi belah+hapus memberi $d_s\approx__DSB__$ dengan seleksi apa pun, menegaskan penafian makalah sendiri bahwa $d_s\approx2$ bukan khas Idrisy.

### 2.3 Tabel 4, Transisi Idrisy, dan penggeraknya (T5, T5b)

**Lema integrator.** Skrip memperbarui $v_{1/2}=v+\tfrac{h}{2}a(x,v)$, $x'=x+hv_{1/2}$, lalu $v'=v_{1/2}+\tfrac{h}{2}a(x',v_{1/2})$. Karena percepatan geodesik $\mathbb{H}^2$ bergantung pada kecepatan, ekspansi Taylor memberi galat lokal $\tfrac{h^2}{4}a_v a$: skema ini berorde **satu** dan tidak simetrik-waktu. Verifikasi: rasio galat setiap $h$ dibelah dua adalah $__R06__$ (amplitudo 0,6) dan $__R20__$ (amplitudo 2,0).

**Tangga $dt$ vs integrasi akurat** (fraksi moda kasar, rerata enam cuplikan $t=35$–$60$, graf makalah):

__TAB5__
Angka Tabel 4 cocok dengan $dt=0{,}001$, padahal bawaan skrip $0{,}005$ dan langkah waktunya tidak didokumentasikan. Nilai terkonvergensi (DOP853, hanyut energi $\leq10^{-10}$, ansambel 8 anggota) berbeda: pada amplitudo 2,0 dinamikanya reguler dan fraksi kasar sebenarnya $0{,}309$ (Tabel 4: $0{,}197$). Pada amplitudo 3,0 dinamikanya chaos; Tabel 4 memberi satu lintasan dengan hanyut energi $21\%$, dan rerata $\langle N\rangle$ terkonvergensi adalah $__N3ACC__$ (Tabel 4: $21{,}6$).

**Kaskade terhadap amplitudo** (rerata rapat $t\in[35,60]$): __SCAN__. Kriteria beku T5b (selisih amplitudo 3,0 dan 2,0 $\geq0{,}20$, serta nilai pada 0,6 $\leq0{,}08$) terpenuhi tipis: $__D32__$ (rerata enam cuplikan: $__D32_6__$) dan $__K06__$. Pada graf lain selisih itu $__DG6__$, $__DG7__$, $__DG8__$, jadi besarnya bergantung-graf. Bersama T5c (§2.4), datanya memperlihatkan krosover landai, bukan transisi tajam. Fraksi kasar terkonvergensi pada graf makalah tetap di bawah tingkat konfigurasi acak seragam ($__GBR__$) dan di atas ekuipartisi linear ($__GBE__$).

**Penggerak** (energi awal disamakan dengan model makalah pada amplitudo 3,0; 8 anggota):

__TABM__
Kontrol linear memberi nol tepat, sehingga kopling antar-moda memang berasal dari nonlinearitas. Prediksi saya (potensial nonlinear di ruang datar menghasilkan $\geq0{,}7\times$ kaskade, sehingga kelengkungan target tak diperlukan) **gugur**: hasilnya $__FLATR__\times$. Titik-gagal pihak makalah ($\leq0{,}3\times$) juga tidak tercapai secara ketat, karena potensial nonlinear sendiri menyumbang sebagian. Arah datanya jelas memihak makalah: target melengkung dengan potensial kuadratik mereproduksi $__HQR__\times$ kaskade. Karena $[m,m]\subseteq u$ adalah pernyataan kelengkungan ruang simetris, atribusi makalah didukung sebagai penggerak utama, bukan satu-satunya.

### 2.4 Ambang Idrisy (T5c)

Amplitudo dipilih per graf agar $\langle N\rangle_{\rm sisi}$ awal rerata tepat pada delapan tingkat ($0{,}05$–$2{,}5$), dengan 4 anggota per tingkat. "Awal kaskade" adalah titik fraksi kasar melewati $0{,}2$.

__TABC__
**Kokoh:** di keempat graf, kaskade mulai di bawah satu kuanta per sisi rerata (semua kurung-atas $\leq1$), dan fraksi kasar naik landai sepanjang satu setengah dekade $\langle N\rangle_{\rm sisi}$ tanpa ambang tajam. Pada sisi paling tegang, awalnya jatuh di $r\approx__RLO__$–$__RHI__$, sehingga pembacaan "kaskade dimulai di $r\sim1$" konsisten dalam orde besarnya bila diukur per sisi tertegang.

**Rapuh:** keuniversalan dalam $\langle N\rangle$ rerata. Metode beku (interpolasi linear dalam $\log N$) memberi sebaran $3{,}05$, tipis di atas ambang $3$ untuk "tidak universal". Interpolasi linear memberi $__SPLIN__$ (zona tak-terputuskan), dan kurung grid mengizinkan $__BRLO__$–$__BRHI__$. Bootstrap atas anggota ansambel tidak informatif, karena di dekat awal kaskade dinamikanya reguler dan semua anggota identik. **Vonis: tak terputuskan pada resolusi ini.** Sebagai definisi rezim Planck, Proposisi 2 sah; sebagai klaim ambang dinamik yang universal, ia belum didukung.

### 2.5 Entropi spektral (T3)

**Lema.** $S$ ternormalisasi invarian terhadap penskalaan seragam $p_k\to cp_k$, dan gesekan seragam $-\gamma v$ meredam semua moda dengan laju sama di rezim linear. Bagian "tidak turun meski diredam" dari Prediksi 6 karenanya terpasang oleh konstruksi.

__TAB3__
**Vonis.** Klaim "entropi spektral tidak pernah turun" (§8, Postulat 6) **gugur pada keluaran skrip makalah sendiri**: penurunan terjadi pada lebih dari separuh interval cuplikan di ketiga skenario. Kriteria beku untuk "diwariskan" (plato berjarak $>0{,}05$ dari medan acak) tidak terpenuhi: selisihnya __DIID__. Garis-dasar ekuipartisi (tambahan, tak dibekukan) juga berada dalam $0{,}05$ (__DEQ__). Pada $V=34$ statistik ini tidak membedakan medan acak dari keadaan termal, sehingga tafsir "bentuk termal diwariskan" belum dapat ditegakkan maupun disangkal.

### 2.6 Panah waktu dari pertumbuhan (T6)

**Lema.** $H=\tfrac12\sum_v\lvert\dot z_v\rvert^2_{\mathbb{H}}+\sum_{vw}\sinh^2(d_H/2)$ invarian terhadap balik-waktu $(z,\dot z)\to(z,-\dot z)$. Untuk protokol bergantung-waktu, aliran mundur dengan protokol yang *dicerminkan* (simpul dihapus pada waktu-cermin, urutan terbalik) memenuhi $\Phi_{\rm mundur}=T\circ\Phi_{\rm maju}^{-1}\circ T$ dan kembali tepat. Pada waktu-cermin, setiap simpul berada di keadaan-lahirnya, sehingga penghapusan tak membuang informasi. Uji pembalikan makalah berjalan mundur di atas graf yang sudah tumbuh tanpa menghapus apa pun, jadi Hamiltonian mundurnya bukan cermin dari yang maju.

__TAB6__
Saat penghapusan, setiap simpul berada di keadaan-lahirnya hingga $__BORN__$. Ketiga prediksi beku terpenuhi dan titik-gagal tidak terpicu.

**Vonis.** Pertumbuhan tidak membawa ireversibilitas apa pun di luar asimetri protokol (simpul ditambah, tak pernah dihapus). Prediksi 5 benar untuk *setiap* sistem Hamiltonian yang invarian-balik-waktu, sehingga ia bukan prediksi fisis yang dapat gagal. Galat $\sim10^{-2}$ yang makalah baca sebagai "reversibel" adalah artefak integrator yang tak simetrik-waktu; integrasi akurat memberi $10^{-13}$–$10^{-12}$. Kalimat makalah "panah waktu berasal dari pertumbuhan graf, bukan dari dinamika" tepat, tetapi isinya adalah **postulat**, bukan hasil numerik Level 2.

### 2.7 Universalitas laju rambat (T4)

**Lema.** Linearisasi $E=\sum\sinh^2(d/2)$ di sekitar $y=1$ memberi $\ddot x=-\tfrac12Lx$, sehingga laju kontinum Euclid adalah $1/\sqrt2$ per satuan kisi. Penaksir makalah (median waktu-tiba per jarak Manhattan) membaca gelombang isotropik berlaju itu sebagai $__CISO__$, bukan $1$.

__TAB4__
Teori linear eksak dengan detektor yang sama mereproduksi semua laju amplitudo-lemah hingga selisih relatif $__DEVLIN__$. **Vonis.** (i) Selisih dari "nilai teoretis 1" bukan efek ambang deteksi; acuan 1 tidak berlaku untuk normalisasi dan penaksir makalah. (ii) Kesamaan laju lemah dan kuat dalam $1\%$ berlaku pada tepi-depan ($\varepsilon\leq10^{-3}$, jendela $T\geq16$). Itu sifat generik setiap medan nonlinear yang linearisasinya punya laju grup maksimum, bukan ciri Idris. Pada $\varepsilon=10^{-2}$ rasionya $0{,}952$ di semua jendela. (iii) Selisih $2{,}6\%$ pada Gambar 5 (dari `kecepatan.py`, $T=14$) adalah artefak **jendela pengamatan**, bukan ambang: pada ambang yang sama, jendela $T=24$ memberi rasio $0{,}9987$. Diagnosis §13.3 perlu diperbaiki, dan Gambar 5 masih menampilkan efek yang sudah ditarik. Laju pada graf endogen ($0{,}482$ vs $0{,}477$) tidak diuji di sini.

### 2.8 Skrip lain

`uji_hiperbolik.py` mereproduksi $\langle N\rangle=\sinh^2(d_H/2)$ dan fidelitas $1/\cosh(d_H/2)$ tepat. `psi_jembatan.py` mereproduksi Kendala Kovariansi (transport gauge-murni memberi $3{,}4\times10^{-15}$) dan pendekatan Dirichlet yang hanya sah pada medan lemah (galat relatif $7{,}7\times10^{-4}$, $8{,}8\times10^{-2}$, $0{,}64$ pada $\varepsilon=0{,}02$, $0{,}1$, $0{,}3$). `idrisy_numerik.py` identik dengan skrip makalah Norma/Interferensi yang sudah dinilai.

## 3. Bisakah dijahit ke Teori Idris?

### 3.1 Kecocokan dengan empat pilar

| pilar master | makalah sintesis | status |
|---|---|---|
| P1 primitif relasional ("tidak ada benda; yang ada hanya pola keterhubungan") | Postulat 1: graf dengan $\Psi_v$, $J_v$, dan $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$ — data kontinu pada simpul dan sisi; $n$ dan target $\mathbb{H}^2$ dipilih | **perubahan ontologi** (P1 menjadi P1$'$) |
| P2 buta-latar | jadwal kelahiran (tiap 4 satuan), tendangan Planck tiap langkah, dan gesekan $\gamma$ berjalan dalam parameter waktu eksternal; makalah mengakui dua yang terakhir (Batas 2) | **konflik**; $\tau$ sendiri invarian-reparametrisasi |
| P3 kovarian urutan-tumbuh | aturan kelahiran dipicu agregat-berjalan $N_v$ dan memproses kandidat menurut urutan label dalam satu langkah | menurut kriteria KOV-a berada di kelas yang tak dijamin kovarian; **belum diuji** |
| P4 determinisme | tendangan Planck dan injeksi $J$ bersifat acak | **konflik**, kecuali ditafsir sebagai chaos deterministik ber-butir-kasar (belum disediakan) |

### 3.2 Titik-temu yang sungguh menjahit

1. **Trilema ekuivarians** (utang terbuka di Daftar-Utang). Postulat 1 sama dengan memilih kaki "panah hidup di medan $J_v$", yang sebelumnya terbukti memulihkan ruang-arah skew secara bertahap (dimensi $0\to15$ pada $K_6$). Makalah ini dengan demikian kandidat resolusi trilema, dengan harga yang sudah tercatat: $J_v$ adalah data baru di luar P1–P4.
2. **Panah waktu.** Kedua kerangka menaruh panah di arah pertumbuhan: master lewat ketergantungan urutan-lahir $K_{\rm skew}$ (wajib menurut obstruksi ekuivarians), sintesis lewat Postulat 6. Uji T6 memperlihatkan isinya postulat. Bila dijahit, keduanya sebaiknya disatukan sebagai satu postulat eksplisit "arah waktu = arah pertumbuhan", bukan dilaporkan sebagai hasil.
3. **Prinsip Seleksi Idrisy dan KAP.** Seleksi "tepat satu $J$" lewat komposabilitas tensor sejalan dengan rute tomografi-lokal pada KAP-b, dan keduanya bersandar pada postulat komposabilitas yang sudah dikenal di program rekonstruksi kuantum. "Satu $J$" memberi $\mathbb{C}$, bukan $\mathbb{H}$, sehingga tidak menutup premis P1 dari CLIF ($M_2(\mathbb{C})\cong\mathbb{C}\otimes\mathbb{H}$).
4. **Tidak menyentuh utang $d=4$.** Graf diberikan, tidak diturunkan; $d_s\approx2$ bukan khas (§2.2).
5. **Bebas dari vonis $\mathbb{D}$.** Makalah tidak memakai $\mathbb{D}=0{,}035$, $n_s$, atau $w$, sehingga tidak terdampak uji TINJ-D.

Pembagian kerja yang muncul cukup bersih: master adalah sektor geometri (graf menuju ruang-waktu; saat ini macet di utang $d=4$), sintesis adalah sektor vakum dan materi (medan $J$ di atas graf yang diberikan). Penjahitan berarti menambahkan sektor kedua secara **bersyarat pada** sektor pertama.

### 3.3 Dua opsi penjahitan

**Opsi A (saya rekomendasikan): sektor bersyarat P1$'$.**
1. *Makalah master:* bagian baru "Sektor medan-$J$ (bersyarat P1$'$)" yang hanya memuat yang tegak: Norma Idrisy, Teorema 4, Kendala Kovariansi, regulasi-diri (lolos uji berisiko, internal-model), dan arah penggerak kaskade.
2. *Daftar-Utang:* entri trilema diberi kandidat resolusi P1$'$ beserta harganya; empat utang baru: waktu eksternal (P2), aturan kelahiran kovarian (P3), asal deterministik tendangan (P4), dan integrator simetrik pengganti angka Tabel 4.
3. *Daftar-Falsifikasi:* entri baru hanya bila P1$'$ diadopsi. Regulasi-diri masuk LOLOS (berlabel internal). "Entropi tak turun" masuk DIFALSIFIKASI. Acuan $c=1$ masuk DIFALSIFIKASI sebagai klaim numerik. Ambang Idrisy masuk BELUM-TERPUTUSKAN. Prediksi 5 **tidak** dicatat sebagai uji, karena ia tautologis.

**Opsi B:** makalah sintesis tetap makalah pendamping yang terpisah; master hanya merujuk dossier ini. Opsi ini tidak menuntut perubahan P1, tetapi trilema ekuivarians tetap terbuka tanpa kandidat.

**Yang tidak boleh dijahit dalam opsi mana pun:** angka Tabel 4, "entropi tidak pernah turun", Prediksi 5 sebagai prediksi, "nilai teoretis 1", dan "Transisi" sebagai transisi tajam.

### 3.4 Koreksi untuk penulis sebelum makalah dikirim

1. Ganti Tabel 4 dengan nilai terkonvergensi (integrator simetrik atau DOP853 bertoleransi ketat); dokumentasikan integrator dan $dt$; laporkan sebaran ansambel pada amplitudo chaos.
2. Hapus "entropi spektral tidak pernah turun" dari §8 dan Postulat 6; nyatakan bahwa persistensi di bawah peredaman seragam terpasang oleh normalisasi.
3. Nyatakan Prediksi 5 sebagai konsekuensi definisi, dan tulis panah waktu sebagai postulat.
4. Ganti "nilai teoretis 1" dengan laju gelombang linear kisi beserta penaksirnya; perbaiki diagnosis §13.3 (jendela, bukan ambang); perbarui Gambar 5.
5. Perbaiki deskripsi kontrol §9.2 (laju 1 per langkah, operasi berbeda) dan laporkan kontrol yang lajunya disamakan, yang justru memperkuat klaim penulis.
6. Perbaiki entri (b) Tabel 2, atau tambahkan pencetakan galat relatif ke `uji_siegel.py`.
7. Sebut krosover alih-alih transisi sampai ada ciri tajam pada $V$ lebih besar; laporkan ketergantungan pada graf.
8. Periksa rujukan yang relevan: waktu sebagai ukuran perubahan (gagasan efemeris/Jacobi Barbour) untuk Waktu Idrisy, dan program rekonstruksi kuantum (Hardy; Masanes–Müller) untuk Prinsip Seleksi.

## 4. Batas penilaian

- Dinamika diuji untuk satu moda ($n=1$) pada graf 12 simpul (empat graf); regulasi pada $V=400$ (tiga benih); laju rambat hanya pada kisi $31\times31$. Laju pada graf endogen dan isotropi tidak diuji.
- Pernyataan tentang P3 (§3.1) adalah penggolongan menurut kriteria KOV-a, bukan hasil uji.
- Klaim Level 3 (tiga era, Aksi Idrisy sebagai dinamika fundamental, jembatan modular) tidak dinilai.
- Kebaruan Teorema 4 dan Prinsip Seleksi tidak diperiksa terhadap literatur; rujukan Barbour di §3.4 adalah penunjuk, bukan klaim kesetaraan.
- Uji tambahan yang tidak dibekukan (pembaur durasi T2, garis-dasar ekuipartisi T3, graf lain T5b, kerapuhan T5c) diberi label demikian di setiap tempat.
"""
rep = {"__P0__": f"[prereg_SINT.json]({MK(V['P0'])})", "__P5B__": f"[prereg_SINT_T5b.json]({MK(V['P5B'])})",
       "__P5C__": f"[prereg_SINT_T5c.json]({MK(V['P5C'])})", "__P6__": f"[prereg_SINT_T6.json]({MK(V['P6'])})",
       "__DATA__": f"[SINT_ujijatuh_data.json]({MK(V['DATA'])})", "__FIG__": "{{" + "artifact:art_" + V["FIG"] + "}}",
       "__P1ACAK__": rng_([r["p1"] for r in arm("acak+B")], 2),
       "__HQ__": f"${m(100 * ratio_hq, 0)}\\%$", "__FLAT__": f"${m(100 * ratio_flat, 0)}\\%$",
       "__ONLO__": t(min(on), 2), "__ONHI__": t(max(on), 2), "__RLO__": m(min(rmax), 2), "__RHI__": m(max(rmax), 2),
       "__T1LO__": sci(T1["rel_min"][0]), "__T1N1__": sci(min(T1["rel_min_ngt1"])), "__MPMAX__": m(mp_max, 0) if mp_max == 0 else sci(mp_max),
       "__MPERR__": sci(mp_err), "__RMED__": m(REP["endogen"]["med"], 3), "__RP1__": m(REP["endogen"]["p1"], 3), "__RDM__": str(REP["endogen"]["dmax"]),
       "__RST__": str(REP["endogen"]["steps"]), "__CMED__": m(REP["kontrol_asli"]["med"], 1), "__CP1__": m(REP["kontrol_asli"]["p1"], 3),
       "__CDM__": str(REP["kontrol_asli"]["dmax"]), "__CST__": str(REP["kontrol_asli"]["steps"]), "__RATE__": m(REP["RATE"], 3),
       "__TAB2__": tab2, "__DSB__": f"{m(min(dsB), 2)}$–${m(max(dsB), 2)}", "__R06__": f"{m(r06[0], 3)}$ dan ${m(r06[1], 3)}",
       "__R20__": f"{m(r20[0], 3)}$ dan ${m(r20[1], 3)}", "__TAB5__": tab5, "__N3ACC__": m(N5["3.0"][1], 1), "__SCAN__": scan,
       "__D32__": "+" + m(d32, 3), "__D32_6__": "+" + m(d32_6, 3), "__K06__": m(k06, 3),
       "__DG6__": m(dg[6], 3), "__DG7__": m(dg[7], 3), "__DG8__": m(dg[8], 3),
       "__GBR__": m(gb['acak_seragam'], 3), "__GBE__": m(gb['ekuipartisi'], 3), "__TABM__": tabM,
       "__FLATR__": m(ratio_flat, 2), "__HQR__": m(ratio_hq, 2), "__TABC__": tabC, "__SPLIN__": m(K["spread_lin"], 2),
       "__BRLO__": m(K["bracket_bounds"][0], 2), "__BRHI__": m(K["bracket_bounds"][1], 2), "__TAB3__": tab3,
       "__DIID__": f"$+{m(min(d_iid), 3)}$ sampai $+{m(max(d_iid), 3)}$", "__DEQ__": f"${m(max(d_eq), 3)}$ sampai ${m(min(d_eq), 3)}$",
       "__TAB6__": tab6, "__BORN__": sci(born), "__CISO__": m(ciso, 3), "__TAB4__": tab4, "__DEVLIN__": sci(dev_lin) if dev_lin > 0 else "0"}
for k, v in rep.items():
    doc = doc.replace(k, v)
left = re.findall(r"__[A-Z0-9_]+__", doc)
assert not left, left
assert "$$" not in doc, [doc[max(0,i-60):i+60] for i in [doc.find("$$")]]
