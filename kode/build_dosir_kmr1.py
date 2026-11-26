import json, re, math, os
import numpy as np
H = json.load(open("kmr1/KMR1_hasil.json")); T = json.load(open("kmr1/KMR1_tambahan.json")); CS = json.load(open("kmr1/cek_setara_padat.json"))
P = H["prim"]; F = H["far"]; K = H["kontrol"]; K5 = H["K5"]
FIG = "4c54cf46-f5fe-45a4-9ad3-72a12f08cdba"
V = dict(PRE="22c8f1b2-55d9-4c82-90e6-75fbbd61c33a", BUK="60e797dd-4c57-4758-8349-eb65533f7286", HAS="3f4cf850-4383-4061-8371-6ba87993f522",
         TAM="b9c575e2-2a0a-4d5e-ad2a-e9147e532de5", MEN="e7464306-14d8-4467-9745-26e302f00216", KMR0="1d882931-7307-47ed-8eda-8346861e74f4",
         KUNCI="0cb49b75-30c5-484e-a826-044741acb87c")
MK = lambda v: "{{" + "artifact:" + v + "}}"
m = lambda x, nd=2: f"{x:.{nd}f}".replace(".", "{,}")
def sci(x, nd=1):
    if x == 0: return "0"
    a, e = f"{x:.{nd}e}".split("e"); return f"{a.replace('.', '{,}')}\\times10^{{{int(e)}}}"
def ci(t, nd=2): return f"[{m(t[0], nd)};\\ {m(t[1], nd)}]" if all(np.isfinite(t)) else "[+\\infty;\\ +\\infty]"
NS = [250, 500, 1000, 2000, 4000]; EP = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28]; k04 = EP.index(0.04)
FN = {"kun": "akresi kun (utama)", "ball": "bola kulit-demi-kulit", "sphere": "bola-permukaan dihaluskan"}
VD = {"INGAT": "INGAT", "LUPA": "LUPA", "TAK-TERPUTUSKAN": "TAK-TERPUTUSKAN"}

# ---------- tabel keluarga ----------
tabF = "| keluarga | $\\varepsilon_c(250)$ | $\\varepsilon_c(4000)$ | $p$ [5–95%] | $\\gamma_r$ [5–95%] | vonis $\\langle r\\rangle$ | $\\gamma_J$ [5–95%] | vonis $J$ | vonis $J$ (energi sekunder) |\n|---|---|---|---|---|---|---|---|---|\n"
for f in ["kun", "ball", "sphere"]:
    v = P[f]; w = F[f]
    gJ = "+\\infty" if not np.isfinite(v["gamma_J"]) else m(v["gamma_J"], 3)
    tabF += (f"| {FN[f]} | ${m(v['eps_c'][0][1], 3)}$ | ${m(v['eps_c'][-1][1], 3)}$ | ${m(v['p'])}$ ${ci(v['p_ci'])}$ | ${m(v['gamma_r'], 3)}$ ${ci(v['gamma_r_ci'], 3)}$ "
             f"| **{v['verdict_r']}** | ${gJ}$ ${ci(v['gamma_J_ci'], 3)}$ | **{v['verdict_J']}**{'†' if v['verdict_J'] != v['verdict_J_linear'] else ''} | {w['verdict_J']}{'†' if w['verdict_J'] != w['verdict_J_linear'] else ''} |\n")

# ---------- tabel kontrol ----------
tabK = "| kontrol | syarat beku | kun | bola | dihaluskan |\n|---|---|---|---|---|\n"
for key, syarat in [("K1", "$\\lvert J(0)\\rvert<10^{-14}$"), ("K2", "$n{=}2$: $\\lvert J\\rvert<10^{-14}$"), ("K3", "$J(-\\varepsilon)=-J(\\varepsilon)$, relatif $<10^{-8}$"),
                    ("K4", "$\\mathrm{spec}\\ H(-0{,}16)=\\mathrm{spec}\\ H(0{,}16)$, $<10^{-9}$")]:
    tabK += f"| {key} | {syarat} | " + " | ".join(f"${sci(K[f][key]) if K[f][key] > 0 else '0'}$" for f in ["kun", "ball", "sphere"]) + " |\n"
tabK += f"| K5 | GOE $0{{,}}53\\pm0{{,}}01$, GUE $0{{,}}60\\pm0{{,}}01$ | GOE ${m(K5['GOE']['rerata'], 3)}$, GUE ${m(K5['GUE']['rerata'], 3)}$ (3 matriks $N{{=}}2000$; tak bergantung keluarga) | — | — |\n"

# ---------- angka J ----------
def rj_range(f):
    y = np.array(P[f]["RJ"])[:, k04]; fin = y[np.isfinite(y)]
    return fin.min(), fin.max(), int((~np.isfinite(y)).sum())
cj = {f: (float(np.min(np.array(P[f]["CJ"])[:, k04])), float(np.max(np.array(P[f]["CJ"])[:, k04]))) for f in P}
S = {k: v["ringkas"] for k, v in T.items()}
eta_all = [x for k in S for x in S[k]["eta_rentang"] if np.isfinite(x)]
gr = {f: dict(zip(P[f]["elig_r"], P[f]["gamma_r_list"])) for f in P}
two_p = {f: 2 * P[f]["p"] - 0.5 for f in P}
c1_match = sum(1 for f in P if np.sign(P[f]["gamma_r"]) == np.sign(two_p[f]))

doc = r"""# KMR1 — Apakah kemiringan diingat? Spektrum membacanya di jendela yang bergeser; $J$ menyimpannya bersama struktur lokasi generasi

*Protokol `analitik-matematis`. Pra-registrasi [prereg_KMR1.json](__PRE__) (sha256 `f3b069d7`, dibekukan 2026-10-31T14:35:56Z) dan bukti manual [KMR1_bukti.md](__BUK__) ditulis sebelum satu pun substrat dihitung. Data: [KMR1_hasil.json](__HAS__) (analisis beku), [KMR1_tambahan.json](__TAM__) (analisis tambahan yang TIDAK dibekukan; diberi label di setiap tempat), [KMR1_mentah.json](__MEN__) (30 realisasi). Induk: KMR0 ([KMR0_benih_K6.json](__KMR0__)) dan "postulat revisi makalah" ([catatan kunci](__KUNCI__)). Tak satu pun dokumen-master diubah.*

![KMR1: kemiringan diingat, tetapi bukan sebagai angka universal]({{artifact:art___FIG__}})

## 0. Vonis ringkas

| butir | kriteria beku | hasil | status |
|---|---|---|---|
| P-a (Anda): statistik spektrum melupakan $\varepsilon$ | $\langle r\rangle$ = LUPA pada suatu keluarga | $\langle r\rangle$ = INGAT di ketiga keluarga; kun $\gamma_r=__GRK__$ __GRKCI__ | **gugur** pada $N=250$–$4000$ |
| P-b (Anda): $J$ mengingat $\varepsilon$ | $J$ = INGAT dan $C_J\geq0{,}8$ di jendela-baca | kun TAK-TERPUTUSKAN ($\gamma_J=__GJK__$ __GJKCI__); jendela-baca kosong; $C_J\leq__CJMAX__$ di semua keluarga | **tidak terpenuhi** |
| syarat gugur (Anda): $J$ juga lupa | $J$ = LUPA pada keluarga kun | tidak terjadi | **tidak terpicu** |
| lema KMR1-a (simetri eksak) | K1–K4 | semua lulus, tepat nol atau $\leq__K2MAX__$ | tegak |
| lema KMR1-b (respons linear) | (tersirat) | elastisitas kecil-$\varepsilon$ ($0{,}01\to0{,}02$) $__ETALO__$–$__ETAHI__$ di semua realisasi di atas lantai; menyimpang di $\varepsilon\geq0{,}32$ | tegak pada kemiringan kecil (tambahan) |
| lema KMR1-c1 (lomba dua skala) | tanda $\gamma_r$ = tanda $(2p-\tfrac12)$ pada $\geq2$ dari 3 | __C1M__ dari 3 | **gugur** |
| prediksi P-c (bola membeku) | $J$ INGAT dan $\lvert A_J(4000)/A_J(2000)-1\rvert<0{,}10$ | INGAT, rasio $__PCR__$ | lulus |
| prediksi P-d (pengenceran kun) | $A_J$ turun pada $\geq9/10$ **dan** $f_{\rm fase}$ turun | turun __PDN__/10 ($p=__PDP__$), tetapi $f_{\rm fase}$ tetap $__FF__$ | **gugur** (hasil tegak, mekanisme salah) |
| prediksi P-e (bola dihaluskan) | $A_J$ turun pada $\geq9/10$ | __PEN__/10 | lulus, mekanisme berbeda dari dugaan |

Jawaban untuk pertanyaan Anda: **kemiringan diingat, tetapi bukan sebagai angka yang universal.** Kedua prediksi Anda tidak cocok dengan data, masing-masing dengan cara berbeda. Spektrum tidak melupakan $\varepsilon$ secara menyeluruh; ia membaca $\varepsilon$ hanya di sekitar skala krosover $\varepsilon_c(N)$, dan skala itu bergeser turun saat substrat tumbuh. $J$ tidak melupakan $\varepsilon$ di keluarga utama, tetapi ia juga tidak membawanya sebagai angka yang dapat dibaca kembali: $J=a_1\varepsilon$ dengan koefisien $a_1$ yang bergantung pada struktur di sekitar lokasi generasi, dan bahkan tandanya berbeda antar-realisasi.

## 1. Apa yang diukur

**Operator.** $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_n$ dengan $K_n=D^{-1/2}KD^{-1/2}$ dan $K_{ij}=+1$ bila $i\sim j$ dan $i$ lahir lebih dulu. Setiap sisi berorientasi-lahir membawa fase seragam $\arctan\varepsilon$, jadi $\varepsilon$ adalah satu angka kemiringan (KMR0). Bentuk mentah R4c tanpa normalisasi tidak diuji: di sana fase sisi bergantung pada derajat, sehingga $\varepsilon$ bukan satu angka.

**Tiga keluarga, sepuluh realisasi masing-masing**, diamati pada $N=250,500,1000,2000,4000$:
1. *Akresi kun* (keluarga utama; mesin produksi, definisi arsip dengan vektor awal eigsh tetap): kecil-dunia, sumur menjadi hub.
2. *Bola kulit-demi-kulit* (`intrinsic_ball_3d`): interior membeku setelah muka-tumbuh lewat.
3. *Bola-permukaan dihaluskan* (`degree_bounded_sphere`): derajat terbatas, setiap langkah membelah sisi lama.

**Sumur generasi.** Tiga situs pada jarak graf 2 satu sama lain, dipilih pada $N=250$ dan dipertahankan (indeks sama) di semua $N$. $J$ dihitung dengan resep G-1 (komplemen Schur menembus bulk) pada dua energi di bawah pita.

**Definisi "ingat".** $R$ = sebaran antar-realisasi dari observabel dibagi kemiringan kurva rerata terhadap $\ln\varepsilon$. Satuannya *e-fold*: $R\leq1$ berarti satu realisasi menentukan $\varepsilon$ dalam faktor $e$ tanpa mengetahui struktur mikronya. Tren $\gamma$ = kemiringan $\ln R$ terhadap $\ln N$; LUPA bila batas bawah selang bootstrapnya $\geq0{,}15$, INGAT bila batas atasnya $\leq0{,}15$.

## 2. Lema yang ditulis lebih dulu

1. **KMR1-a [TERBUKTI-di-sini].** $\mathrm{spec}\ H$ terletak di $[-\varepsilon,2+\varepsilon]$. $H(-\varepsilon)=\overline{H(\varepsilon)}$, sehingga setiap statistik spektrum genap dalam $\varepsilon$ (spektrum buta tanda). $J(-\varepsilon)=-J(\varepsilon)$, $J(0)=0$, dan $J\equiv0$ untuk dua generasi.
2. **KMR1-b [TERBUKTI-di-sini].** Pada satu graf tetap, $J(\varepsilon)=a_1\varepsilon+O(\varepsilon^3)$ dengan $a_1$ generik tak-nol, lewat identitas $\det[M_u,M_d]=2iJ\Pi_u\Pi_d$ dan ekspansi Schur orde pertama.
3. **KMR1-c1 [BERSYARAT; bentuk krosover diasumsikan].** Bila $\varepsilon_c\sim N^{-p}$ dan sisi-GUE mendekat seperti $-\kappa/\Lambda$, maka $R_r\sim\varepsilon^2N^{2p-1/2}$: spektrum melupakan $\varepsilon$ bila dan hanya bila $p>1/4$.
4. **KMR1-c2 [BERSYARAT; Combes–Thomas diwarisi].** Bila lingkungan sumur membeku, $J$ konvergen dalam $N$, sehingga tidak ada lupa.

## 3. Kontrol

__TABK__
Ketiga keluarga tersambung di semua $N$. Semua kontrol lulus sebelum vonis dibaca.

## 4. Sektor spektrum: jendela kepekaan yang bergeser

__TABF__
† Vonis ini bergantung pada perubahan metode kuantil bootstrap yang saya buat setelah hasil pertama terlihat (§7.3). Dengan interpolasi linear vonisnya TAK-TERPUTUSKAN, karena semua 2000 sampel bootstrap bernilai $\gamma=+\infty$ dan interpolasi $\infty-\infty$ memberi NaN.

**Vonis beku.** $\langle r\rangle$ INGAT di ketiga keluarga, jadi P-a gugur pada rentang yang diuji. Pada keluarga kun, $R_r$ di $\varepsilon=0{,}02$–$0{,}08$ turun dari $__RR0LO__$–$__RR0HI__$ ($N=250$) ke $__RR1LO__$–$__RR1HI__$ ($N=4000$).

**Mengapa (pembacaan pasca-hoc, bukan bagian kriteria beku).** Skala krosover menyusut cepat ($p=__PK__$, $__PB__$, $__PS__$, semuanya $>1/4$). Kemiringan yang semula di bawah krosover justru makin terbaca saat krosover mendekatinya dan derau $\langle r\rangle$ menyusut. Kemiringan di atas krosover terlupa: pada $\varepsilon=0{,}16$, $\gamma_r=__G16K__$ (kun) dan $__G16S__$ (dihaluskan), sesuai tanda yang diramalkan lema c1 untuk sisi GUE. Median atas kemiringan yang memenuhi syarat-baca di $N=250$ didominasi kelompok pertama, sehingga vonis beku menjadi INGAT dan uji tanda lema c1 gugur (__C1M__ dari 3).

Konsekuensinya: spektrum adalah pembaca yang **bergantung ukuran**. Untuk kemiringan tetap dan $N$ yang terus tumbuh, krosover pada akhirnya akan melewatinya, kecuali penyusutan $\varepsilon_c$ berhenti. Ini ekstrapolasi di luar rentang uji, bukan hasil.

## 5. Sektor $J$: jejak yang nyata, koefisien yang tidak universal

**Vonis beku.** Keluarga kun TAK-TERPUTUSKAN pada energi primer ($R_J=__RJKLO__$–$__RJKHI__$ di $\varepsilon=0{,}04$, tanpa tren yang terputuskan) dan INGAT pada energi sekunder. Bola INGAT dengan $R_J=__RJB__$ konstan di semua $N$. Bola dihaluskan LUPA: sejak $N=2000$, $|J|$ jatuh di bawah lantai numerik $10^{-12}$.

**Keterbacaan.** Di keluarga kun, jendela-baca ($R_J\leq1$) kosong di semua $N$: satu realisasi menentukan $\varepsilon$ hanya dalam faktor $e^{__RJKMED__}\approx__FAKT__$ (median atas $N$). Penyebabnya sebaran $\ln|a_1|$ antar-realisasi sebesar $__SDK250__$ di $N=250$ dan $__SDK4000__$ di $N=4000$. Di bola sebarannya $__SDB__$ dan tetap.

**Tanda.** Koherensi tanda antar-realisasi $C_J$ berada di $__CJLO__$–$__CJMAX__$ di semua keluarga. Untuk kemiringan yang sama, $J$ positif di sebagian realisasi dan negatif di sebagian lain. Di dalam satu realisasi, pembalikan $\varepsilon$ membalik $J$ secara eksak (K3), tetapi tanda $a_1$ ditentukan oleh susunan sumur, bukan oleh panah.

**Di dalam satu realisasi (TAMBAHAN, tidak dibekukan).**
- Respons linear berlaku pada kemiringan kecil: elastisitas dari $\varepsilon=0{,}01$ ke $0{,}02$ bernilai $__ETALO__$–$__ETAHI__$ di semua realisasi di atas lantai (lema b). Pada $\varepsilon\geq0{,}32$ elastisitas menyimpang jauh dari 1 (rezim jenuh), sesuai sifat lema b sebagai pernyataan kecil-$\varepsilon$.
- *Kun:* median $a_1(4000)/a_1(250)=__RKMED__$ (rentang $__RKMIN__$–$__RKMAX__$), berkorelasi dengan pertumbuhan derajat sumur ($__DW0__\to__DW1__$; $r=__CORP__$ energi primer, $__CORF__$ energi sekunder). Tanda $a_1$ berbalik di __FLIP__ dari 10 realisasi pada suatu $N$. Rentang linear menyempit dari $\varepsilon\approx__LR0__$ ke $__LR1__$.
- *Bola:* $a_1$ tetap hingga $__RBMED__$; lema c2 tegak.
- *Dihaluskan:* jarak sumur tumbuh $2\to__DS1__$ karena penghalusan membelah sisi di antaranya, dan kopling efektif meluruh eksponensial. Ini pemutusan kopling, bukan pengenceran.

**Mekanisme P-d gugur.** Saya meramalkan pengenceran lewat menyusutnya fraksi tetangga-bersama pembawa fase ($f_{\rm fase}$). Hasil pengenceran terjadi (__PDN__/10, uji tanda $p=__PDP__$), tetapi $f_{\rm fase}$ tetap $__FF__$ di semua $N$. Penjelasan yang sesuai data adalah normalisasi derajat: kopling ternormalisasi per sisi $\propto1/\sqrt{d_id_j}$ melemah saat sumur menjadi hub.

## 6. Apa artinya untuk "sidik jari" dan P5

1. **Satu angka $\varepsilon$ tidak cukup untuk dibaca kembali.** $J=a_1(\text{struktur},N)\cdot\varepsilon$, dan $\lvert a_1\rvert$ terbesar dan terkecil di antara sepuluh realisasi kun berselisih faktor $__A1R0__$ ($N=250$) sampai $__A1R1__$ ($N=4000$). Sidik jari yang dapat dibaca menuntut $a_1$ universal; tak satu pun dari tiga keluarga memperlihatkannya.
2. **Tanda asimetri tidak ditetapkan oleh panah saja.** Di substrat ini, arah panah yang sama memberi tanda $J$ yang berbeda di realisasi berbeda ($C_J\leq__CJMAX__$). Bunyi G-1b, "tanda $J$ mengikuti orientasi panah-waktu", benar di dalam satu realisasi (K3, eksak) tetapi tidak antar-realisasi. Ini catatan batas untuk §4.34 makalah master, belum dijahit.
3. **Koreksi atas pernyataan saya di KMR0.** "Statistik spektrum melupakan besarnya" terlalu kuat pada rentang ini: spektrum hanya melupakan kemiringan di atas krosover. "Yang mungkin tetap ingat adalah $J$" hanya benar di dalam satu realisasi, dan hanya bila lingkungan sumur membeku.
4. **P5 tidak terdampak.** P5 menuntut asimetri awal ada, bukan bahwa besarnya terbaca. KMR1 justru menunjukkan apa yang kurang untuk membuat besarnya menjadi angka fisis: mekanisme yang menyeragamkan $a_1$.

## 7. Deviasi dan perbaikan implementasi

1. Variabel lingkungan `OPENBLAS_NUM_THREADS` diabaikan di sandbox ini (terukur tetap 8 utas), sehingga putaran pertama berjalan kelebihan utas. Utas lalu dipaksa lewat API OpenBLAS dan sisa job dijalankan ulang. Hasil numerik tidak bergantung jumlah utas.
2. Langkah $N=4000$ keluarga kun memakai penyelesai padat LAPACK, bukan `splu` seperti tertulis di pra-registrasi. Pada graf kecil-dunia, faktorisasi `splu` terisi hampir penuh dan butuh sekitar 1,5 jam per job. Kesetaraan diverifikasi lebih dulu pada $N=2000$: deviasi relatif maksimum $__CSDEV__$.
3. Kuantil bootstrap memakai peringkat terdekat, bukan interpolasi linear. Perubahan ini saya buat **setelah** hasil pertama terlihat. Alasannya: interpolasi mengubah sampel $\gamma=+\infty$ (kasus yang aturan beku sebut eksplisit) menjadi NaN. Satu-satunya vonis yang berubah: $J$ bola dihaluskan, dari TAK-TERPUTUSKAN menjadi LUPA. Semua vonis lain identik di kedua metode.
4. Fungsi `embed()` pada mesin kun mengandung satu perubahan yang tidak saya nyatakan di kode maupun pra-registrasi: vektor-eigen diurutkan ulang menurut nilai-eigen (`argsort`). Cek terpisah ([cek_urutan_eigsh.json](__URUT__)) menunjukkan eigsh sudah mengembalikan urutan menaik pada __NURUT__ dari __NURUT__ pemanggilan di sepuluh benih, jadi pengurutan ulang itu identitas dan graf identik dengan definisi arsip ditambah $v_0$ tetap.
5. $R$ dihitung tak-hingga bila kurang dari 8/10 realisasi di atas lantai pada $\varepsilon_{k-1}$, $\varepsilon_k$, atau $\varepsilon_{k+1}$, karena kemiringan memakai titik tetangga. Ini sedikit lebih ketat dari teks beku.
6. **Dua kelemahan rancangan saya, ditemukan setelah data dan tidak diubah:** (i) agregasi median atas kemiringan yang memenuhi syarat di $N=250$ mencampur sisi GOE dan sisi GUE (§4); (ii) $C_J$ antar-realisasi mengukur keuniversalan tanda, bukan memori di dalam satu realisasi (§5).

## 8. Batas-keberlakuan

- $N\leq4000$, sepuluh realisasi per keluarga, tiga aturan tumbuh. Tidak ada klaim untuk $N\to\infty$.
- Hanya operator ternormalisasi $K_n$; satu tripel sumur berjarak 2 per realisasi; dua energi Schur; satu set kedalaman sumur.
- Hanya $J$ yang diuji sebagai observabel ganjil-CP; asimetri barion dan birefringensi tidak disentuh.
- Pembacaan jendela-bergeser (§4) dan seluruh analisis di dalam satu realisasi (§5) bersifat pasca-hoc.
- Implementasi kun adalah definisi arsip sesi (dengan $v_0$ tetap dan pengurutan ulang yang terbukti identitas), bukan modul tifpy.

## 9. Langkah berikut yang dituntun data

Saksi kedua dari KMR0 kini punya syarat yang lebih tajam: ia harus memakai **koefisien mikro yang sama** dengan $J$, sehingga rasio keduanya membatalkan $a_1$ dan menjadi universal. Kandidat alami adalah besaran ganjil-CP kedua yang dihitung di situs generasi yang sama. Uji itu dapat gagal: bila rasio tersebut juga bervariasi antar-realisasi, kemiringan tidak meninggalkan angka yang dapat dibaca, hanya keberadaan dan tanda lokalnya.
"""
rep = {"__PRE__": MK(V["PRE"]), "__BUK__": MK(V["BUK"]), "__HAS__": MK(V["HAS"]), "__TAM__": MK(V["TAM"]), "__MEN__": MK(V["MEN"]),
       "__KMR0__": MK(V["KMR0"]), "__KUNCI__": MK(V["KUNCI"]), "__FIG__": FIG,
       "__GRK__": m(P["kun"]["gamma_r"]), "__GRKCI__": f"${ci(P['kun']['gamma_r_ci'])}$",
       "__GJK__": m(P["kun"]["gamma_J"]), "__GJKCI__": f"${ci(P['kun']['gamma_J_ci'])}$",
       "__CJMAX__": m(max(v[1] for v in cj.values()), 1), "__CJLO__": m(min(v[0] for v in cj.values()), 1),
       "__K2MAX__": sci(max(K[f]["K2"] for f in K)), "__ETALO__": m(min(eta_all), 3), "__ETAHI__": m(max(eta_all), 3),
       "__C1M__": str(c1_match), "__PCR__": m(P["ball"]["A_ratio_4000_2000"], 3),
       "__PDN__": str(P["kun"]["n_turun_A"]), "__PDP__": m(P["kun"]["p_tanda"], 4), "__FF__": m(P["kun"]["f_fase"][0], 3),
       "__PEN__": str(P["sphere"]["n_turun_A"]), "__TABK__": tabK, "__TABF__": tabF,
       "__PK__": m(P["kun"]["p"]), "__PB__": m(P["ball"]["p"]), "__PS__": m(P["sphere"]["p"]),
       "__G16K__": m(gr["kun"][0.16]), "__G16S__": m(gr["sphere"][0.16]),
       "__RJKLO__": m(rj_range("kun")[0]), "__RJKHI__": m(rj_range("kun")[1]), "__RJB__": m(rj_range("ball")[0]),
       "__SDK250__": m(S["kun|prim"]["sebaran_ln_a1_250"]), "__SDK4000__": m(S["kun|prim"]["sebaran_ln_a1_4000"]),
       "__SDB__": m(S["ball|prim"]["sebaran_ln_a1_250"]),
       "__RKMED__": m(S["kun|prim"]["ratio_med"][-1], 3), "__RKMIN__": sci(S["kun|prim"]["ratio_min"][-1]), "__RKMAX__": m(S["kun|prim"]["ratio_max"][-1]),
       "__DW0__": m(S["kun|prim"]["deg_w_med"][0], 1), "__DW1__": m(S["kun|prim"]["deg_w_med"][-1], 1),
       "__CORP__": m(S["kun|prim"]["korelasi_lnrasio_lnderajat"]), "__CORF__": m(S["kun|far"]["korelasi_lnrasio_lnderajat"]),
       "__FLIP__": str(S["kun|prim"]["n_balik_lintasN"]), "__LR0__": m(S["kun|prim"]["lin_range_med"][0]), "__LR1__": m(S["kun|prim"]["lin_range_med"][-1]),
       "__RBMED__": m(S["ball|prim"]["ratio_med"][-1], 3), "__DS1__": m(S["sphere|prim"]["dist_w_med"][-1], 1),
       "__CSDEV__": sci(CS["deviasi_maks"]),
       "__URUT__": MK("9d904c49-feba-4aef-b674-7167437ed347"), "__NURUT__": str(json.load(open("kmr1/cek_urutan_eigsh.json"))["total_panggil"]),
       "__RR0LO__": m(np.min(np.array(P["kun"]["Rr"])[0, 1:4])), "__RR0HI__": m(np.max(np.array(P["kun"]["Rr"])[0, 1:4])),
       "__RR1LO__": m(np.min(np.array(P["kun"]["Rr"])[-1, 1:4])), "__RR1HI__": m(np.max(np.array(P["kun"]["Rr"])[-1, 1:4])),
       "__RJKMED__": m(float(np.median(np.array(P["kun"]["RJ"])[:, k04])), 1), "__FAKT__": m(float(np.exp(np.median(np.array(P["kun"]["RJ"])[:, k04]))), 0),
       "__A1R0__": m(float(np.abs(np.array(T["kun|prim"]["rinci"]["a1"])[:, 0]).max() / np.abs(np.array(T["kun|prim"]["rinci"]["a1"])[:, 0]).min()), 0),
       "__A1R1__": m(float(np.abs(np.array(T["kun|prim"]["rinci"]["a1"])[:, -1]).max() / np.abs(np.array(T["kun|prim"]["rinci"]["a1"])[:, -1]).min()), 0)}
for k_, v_ in rep.items():
    doc = doc.replace(k_, v_)
left = re.findall(r"__[A-Z0-9]+__", doc); assert not left, left
assert "$$" not in doc, [doc[max(0, i - 60):i + 60] for i in [doc.find("$$")]]

def md_math_lint(s):
    multi = re.findall(r"\$\$[^$]*?\n[^$]*?\$\$", s)
    bad = {mm: s.count(mm) for mm in ["\\bigl", "\\bigr", "\\Bigl", "\\Bigr", "\\overset", "\\;", "\\,", "\\mathsf", "\\substack", "\\tag", "\\begin{align", "\\begin{cases"] if s.count(mm)}
    return {"ok": (not multi) and (not bad), "multiline_blocks": len(multi), "macros": bad}
lint = md_math_lint(doc); assert lint["ok"], lint
assert doc.count("$") % 2 == 0
for blk in re.findall(r"((?:^\|.*\|\s*$\n?)+)", doc, re.M):
    rows_ = blk.strip().splitlines()
    nc = {len(re.findall(r"(?<!\\)\|", re.sub(r"\$[^$]*\$", "", r_))) for r_ in rows_}
    inner = [r_ for r_ in rows_ if any("|" in seg for seg in re.findall(r"\$([^$]*)\$", r_))]
    assert len(nc) == 1 and not inner, (rows_[0][:60], nc, inner[:1])
os.makedirs("docs", exist_ok=True)
open("docs/PSI-SIG_KMR1_MemoriKemiringan.md", "w", encoding="utf-8").write(doc)
print("lint:", lint, "| B:", len(doc))
