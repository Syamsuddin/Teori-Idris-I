# Pemilihan jalur serangan-T — perbandingan lima opsi, dengan pra-verifikasi inti-matematis

*Dosir keputusan. Klaim-matematis opsi-1 **sudah diverifikasi** di sesi ini (bagian 2) sebelum
direkomendasikan — bukan dijanjikan. Satu koreksi jujur atas premis dilaporkan di bagian 3.*

## 1. Lima opsi yang tersedia

| # | nama | menyerang | bentuk | prasyarat |
|---|---|---|---|---|
| 1 | **CLIF** | cacah-$d$ **DAN** signature | teorema-aljabar | premis-substrat (lihat §3) |
| 2 | **KAP** | derivasi mutual-cap dari kapasitas-informasi | lema $+$ uji-jatuh | tak ada |
| 3 | **ORD** | apakah PSI memaksa urutan-parsial (panah-1 HKM) | teorema-postulat | perumusan-PSI formal |
| 4 | **KONF2** | defisit $d_{MM}{=}3{,}47$ vs $4$-dipasang | komputasi | gerbang sudah lulus |
| 5 | **FRUS** | penskalaan frustrasi-kausal $12{,}4\%$ | komputasi | kontrol sudah lulus |

Opsi 4–5 adalah **komputasi**, bukan serangan-T. Kandidat-T sejati: CLIF, KAP, ORD.

## 2. Pra-verifikasi CLIF — dijalankan SEBELUM merekomendasikan

Klasifikasi subaljabar-**genap** $\mathrm{Cl}^0(p,q)$ untuk $p{+}q{=}4$, dihitung eksak
(basis-genap 8 elemen: $1$, enam $\gamma_a\gamma_b$, satu $\gamma_0\gamma_1\gamma_2\gamma_3$;
ketertutupan-real diverifikasi residu $=0$; pusat dihitung dari komutan):

| signature $(p,q)$ | $\dim_{\mathbb{R}}$ | pusat | $z^2$ | tipe |
|---|---|---|---|---|
| $(4,0)$ Euclidean | $8$ | $2$ | $+I$ | $A\oplus A$ — **dua-blok** |
| $(3,1)$ **Lorentzian** | $8$ | $2$ | $-I$ | $M_2(\mathbb{C})$ — **SIMPLE, pusat $\mathbb{C}$** |
| $(2,2)$ split | $8$ | $2$ | $+I$ | $A\oplus A$ — dua-blok |
| $(1,3)$ **Lorentzian** | $8$ | $2$ | $-I$ | $M_2(\mathbb{C})$ — **SIMPLE, pusat $\mathbb{C}$** |
| $(0,4)$ anti-Euclidean | $8$ | $2$ | $+I$ | $A\oplus A$ — dua-blok |

Dan $\dim_{\mathbb{R}}\mathrm{Cl}^0(p,q)=2^{p+q-1}$, sehingga $\dim{=}8$ **memaksa**
$p{+}q{=}4$ (bukan 3, bukan 5).

**Isi teoremanya:** bila aljabar-substrat adalah $M_2(\mathbb{C})\cong\mathbb{C}\otimes\mathbb{H}$
(real-dimensi $8$, **simple**, pusat $\mathbb{C}$), maka ia hanya dapat direalisasikan sebagai
$\mathrm{Cl}^0(p,q)$ dengan $p{+}q{=}4$ **dan** $|p-q|{=}2$ — yaitu **tepat signature Lorentzian
$3{+}1$ (atau $1{+}3$)**. Euclidean dan split **gugur** karena keduanya memberi aljabar
dua-blok (pusat $\mathbb{R}\oplus\mathbb{R}$), bukan simple.

Inilah inti-aljabar dari observasi-twistor pada teks-putaran-1 ("$4$ adalah satu-satunya tempat
struktur ini hidup"), dinyatakan sebagai klasifikasi yang bisa dihitung — bukan kebetulan yang
dikagumi. Ia juga akar $\mathrm{Spin}(3,1)\cong SL(2,\mathbb{C})$.

## 3. Koreksi jujur: premisnya BERSYARAT, bukan tegak

Audit-dokumen (bukan ingatan) menemukan yang **sebenarnya** terverifikasi di program ini
(`PSI-SIG_Analisis_MakalahImajiner.md`): *satu* $J^2{=}-I$ memberi komutan $U(1)$ saja; grup
$SU(2)$ **menuntut** struktur kuaternionik (tiga $J$ antikomut, $J_1J_2{=}J_3$). Itu hasil
**negatif-terverifikasi** — "satu-$J$ tak melahirkan grup-SM".

Langkah "maka substrat-PSI **adalah** $\mathbb{C}\otimes\mathbb{H}$" **belum diturunkan**; ia
inferensi bersyarat: *jika* grup-gauge SM harus muncul, *maka* substrat minimal kuaternionik.
Syarat itu adalah **masukan-empiris**, bukan konsekuensi postulat-informasi. Dosir-tinjauan
sebelumnya menuliskannya seolah tegak — **dikoreksi di sini.**

Konsekuensi untuk CLIF: hasilnya akan berbentuk **lema-bersyarat**, bukan teorema-tanpa-syarat,
dan wajib dinamai demikian (aturan protokol: hipotesis [TERBUKA] di rantai $\Rightarrow$
"lema-bersyarat").

## 4. Mengapa CLIF tetap optimal

1. **Satu-satunya opsi yang menyerang dua utang sekaligus.** Cacah-$d$ ($p{+}q{=}4$) dan
   signature ($|p{-}q|{=}2$) keluar dari **satu** premis-aljabar. KAP menyerang satu celah
   (derivasi cap); ORD menyerang satu panah.
2. **Inti-matematisnya sudah terverifikasi** (§2) — risiko-eksekusi rendah, dan nilainya tidak
   bergantung pada hasil komputasi baru.
3. **Ia mengubah bentuk utang, bukan hanya menggesernya.** Dua utang-geometris (mengapa 4,
   mengapa satu tanda-minus) menjadi **satu utang-aljabar** (mengapa $M_2(\mathbb{C})$) — dan
   utang-aljabar berhingga serta dapat diperiksa, sedangkan "turunkan dimensi dari dinamika"
   sudah tiga puluh tahun buntu (Pola-1 teks-putaran-1).
4. **Titik-gagalnya tajam dan sudah terdefinisi:** bila $\mathbb{C}\otimes\mathbb{H}$ ternyata
   dapat direalisasikan sebagai $\mathrm{Cl}^0$ pada signature non-Lorentzian, CLIF gugur
   seketika. (§2 menunjukkan tidak — pada $p{+}q{=}4$; generalisasi $p{+}q\ne4$ ditutup oleh
   argumen-dimensi.)
5. **Ia tidak menyentuh mesin.** Semua kegagalan sesi ini (EMG1 sirkular, gerbang-$\lambda_2$,
   $d_s$-magnetik) berasal dari estimator pada graf-tumbuh. CLIF berada di lapis-aljabar,
   di luar jangkauan mode-kegagalan itu.

**Yang CLIF TIDAK akan berikan** (wajib dinyatakan di muka): ia tak menurunkan
$M_2(\mathbb{C})$ dari postulat-informasi, tak menurunkan dinamika, dan tak menyentuh
capaian-4/4 HC-M. Ia memindahkan beban ke satu pertanyaan bernama.

## 5. Peringkat akhir

1. **CLIF** — lema-bersyarat; dua utang $\to$ satu; inti terverifikasi; tak bergantung mesin.
2. **KAP** — menutup celah "dipasang vs diturunkan" pada capaian-4/4; PSI-native; nilainya
   tinggi tapi lingkupnya satu-syarat.
3. **ORD** — paling fundamental (panah-1 HKM) tapi menuntut perumusan-PSI formal lebih dulu;
   risiko menjadi tak-falsifiabel paling besar dari ketiganya.
4. **KONF2 / FRUS** — komputasi, bukan-T; tetap bernilai sebagai kontrol atas capaian-4/4.

**Rekomendasi: CLIF, lalu KAP.** Setelah CLIF, pertanyaan "mengapa $M_2(\mathbb{C})$" menjadi
target tunggal — dan KAP (kapasitas-informasi) adalah kandidat-jawaban paling dekat untuk itu,
karena keduanya bertanya hal yang sama dari sisi berbeda: apa yang **memaksa** struktur, bukan
apa yang **cocok** dengannya.

## 6. Batas-keberlakuan dosir ini

Ini dosir-keputusan, bukan vonis-teori. Verifikasi §2 eksak untuk $p{+}q{=}4$ (5 signature,
representasi-$\gamma$ $4\times4$ eksplisit, ketertutupan-real residu $0$); klasifikasi
$\mathrm{Cl}^0$ untuk $p{+}q\ne4$ ditutup oleh argumen-dimensi $2^{p+q-1}$, tak dihitung
matriks-per-matriks. Premis-substrat berstatus [TERBUKA] (§3) — CLIF akan menjadi
lema-bersyarat. Tak ada entri Daftar-Falsifikasi lahir dari dosir ini.
