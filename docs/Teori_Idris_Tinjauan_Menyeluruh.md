# Tinjauan Teori Idris — capaian, hambatan, falsifikasi, dan kontribusi (10 Juli – 27 Oktober 2026)

*Tinjauan menyeluruh atas program PSI–SIG sejak artefak pertama sampai hari ini. Sumber: dokumen-master versi terkini — [Makalah v81]({{artifact:7d97111f-5221-427b-8e75-98dfd091b9d6}}), [Daftar-Utang v81]({{artifact:c610d748-f320-4cb1-8492-924549538768}}), [Daftar-Falsifikasi v36]({{artifact:481f01da-d4ca-4fbc-b2ba-34900e932b12}}) — ditambah papan-skor, [dokumen posisi]({{artifact:877643b3-5182-4897-88e1-b9ef4b16cbfe}}), [rangkuman-review terdahulu]({{artifact:a5a67091-677b-43dd-ae96-15f119e0f3b1}}), serta ke-36 versi Daftar-Falsifikasi. Cacah neraca dihitung dari **kolom-status** setiap baris, bukan dari label baris dan bukan dari kalimat ringkasan dokumen. Satu uji baru dijalankan dalam tinjauan ini (§4; pra-registrasi [prereg_TINJ_D.json]({{artifact:fdf0da56-6de1-4a1e-a9ea-627d32daee4c}}), sha256 `a1349d09`). Data observasi dikutip dari publikasi ACT DR6 dan DESI DR2 (§9).*

![Tinjauan Teori Idris: neraca berhenti tumbuh di sisi-lolos, dan D=0,035 tidak bertahan sebagai sifat penggaris-4D]({{artifact:art_064c5040-2f2a-45da-b17a-60876e80dd60}})

## 0. Vonis ringkas

Teori Idris telah membangun mesin falsifikasi yang bekerja, dan mesin itu kini memberi vonis yang konsisten: **setiap jembatan kuantitatif dari postulat ke observasi yang diuji di bawah protokol beku telah gugur atau kehilangan dasarnya.** Yang bertahan adalah kerangka-representasi yang mampu menampung struktur fisika yang sudah dikenal, sejumlah lema matematis yang benar (kebaruannya belum diperiksa), dan katalog hasil-negatif yang sungguh informatif.

| # | temuan | dasar |
|---|---|---|
| 1 | Neraca berisi 70 entri: 26 lolos, 23 difalsifikasi, 9 aktif-berisiko, 11 belum-diuji, 1 sebagian | kolom-status Daftar-Falsifikasi v36 |
| 2 | Ke-26 entri lolos **seluruhnya** tercatat sebelum pra-registrasi ber-hash pertama (30 Juli 2026). Sejak itu: nol entri lolos baru, sembilan entri difalsifikasi baru (B14–B22) | pelacakan ke-36 versi |
| 3 | Angka-andalan $\mathbb{D}=0{,}035$ **bukan sifat penggaris-4D**: limit definisi-estimator yang tertulis di makalah, pada torus-4D, adalah tepat $4$. A8 gugur oleh kriteria-gagalnya sendiri ($7{,}9\sigma$); relasi $n_s=5-d_s$ tak lagi punya titik-kerja yang cocok dengan data | uji baru, §4 |
| 4 | Utang inti — dimensi 4 yang **lahir** — tetap terbuka; dua uji-penentu yang sudah dibekukan program sendiri (KAP; tiga serangan-lokalisasi) belum pernah dijalankan | Daftar-Utang v81, arsip sesi |
| 5 | Kontribusi terhadap fisika modern saat ini **metodologis dan negatif**: tidak ada prediksi hidup yang sekaligus berhadapan dengan data, bernilai tanpa parameter bebas, dan belum gugur | §5.4, §7 |

## 1. Apa yang dibangun

**Postulat.** Makalah merumuskan empat pilar: informasi sebagai primitif relasional (P1), ketiadaan latar ruang-waktu (P2), proses generatif-timeless yang kovarian terhadap urutan-tumbuh (P3), dan determinisme (P4). Formalisasinya adalah graf informasi spektral (SIG) dengan operator $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$; observabel utamanya dimensi spektral $d_s$ dari jejak panas $K(t)=\mathrm{Tr}(e^{-tL_{\rm sym}})$.

**Skala.** 911 artefak, 239 dokumen `PSI-SIG_*`, makalah 81 versi, Daftar-Falsifikasi 36 versi, dan 25 pra-registrasi ber-hash sebelum tinjauan ini. Sebanyak 872 artefak (96%) dibuat pada Juli; Agustus, September, dan Oktober masing-masing menambah 16, 12, dan 11.

**Garis waktu.**

- **10–27 Juli** — konstruksi kerangka dan hampir seluruh entri neraca; Daftar-Falsifikasi v2 (19 Juli) berisi 9/13/7/7 (lolos / difalsifikasi / aktif / belum), puncak 27 lolos pada 2026-07-27.
- **30 Juli** — pra-registrasi ber-hash pertama.
- **31 Juli – 1 Agustus** — rangkaian diagnosis fase-blob (RE1, DK1, KOV, AK4, HUB1, DEG1), upaya dimensi-emergen EMG1, signature dari aljabar (CLIF); KAP dibekukan.
- **7–8 September** — dua kajian-review dari luar; lokalitas HC-M gugur (B21), cap-derajat memusnahkan struktur cover (B22); obstruksi-ekuivarians.
- **27 Oktober** — makalah Norma/Interferensi Idrisy dinilai, uji KP1 (dua klaim saya dicabut pasca-audit), dan tinjauan ini.

## 2. Capaian

### 2.1 Metodologi — capaian terkuat

- **Neraca falsifikasi yang dapat diaudit.** 23 entri difalsifikasi dibiarkan tercatat, tidak dihapus; reklasifikasi dicatat dengan catatan-pindah.
- **Pra-registrasi ber-hash.** Prediksi-terarah dan titik-gagal dibekukan sebelum data; ambang tidak digeser ketika hasil mengecewakan.
- **Gerbang kalibrasi wajib.** Estimator harus memulihkan dimensi yang diketahui sebelum dipercaya. Gerbang ini menggugurkan sedikitnya empat estimator dalam program: diameter link-graph pada causal set, $d_s$ spektral pada diagram Hasse sprinkling, celah spektral pada sprinkling, dan $d_{\rm embed}$ dari celah-mode yang ternyata sirkular.
- **Disiplin estimator-silang.** DK1 memperlihatkan Myrheim–Meyer $\sim3$ pada DAG kun adalah fatamorgana pengenceran-antichain, begitu disilangkan dengan dua estimator lain.
- **Pencabutan dicatat sebagai pencabutan** — contoh terbaru KP1.

Program spekulatif di wilayah ini jarang memelihara neraca falsifikasi yang dapat diaudit pihak lain. Ini satu-satunya capaian yang saya nilai siap dipakai pihak lain hari ini.

### 2.2 Hasil-negatif yang kokoh

- Dimensi **tidak terseleksi** oleh aliran Forman–Ricci, aksi variasional dua-suku maupun enam-fungsional, atau entropi kombinatorik (B2–B6); dan tak ada fungsional-informasi statik dari momen spektral rendah yang memilihnya tanpa penyetelan (A25).
- Mesin pertumbuhan-kun melahirkan fase small-world ("blob"), bukan manifold (B19, B20), dengan empat akar teridentifikasi: re-embed, span-benih tetap, pemilihan frontier non-kovarian, dan bentuk-wilayah Euclid versus kerucut.
- Lokalitas konstruksi HC-M ternyata **artefak kotak-berhingga** (B21: himpunan-tetangga wilayah-pusat runtuh ke Jaccard $0{,}046$ ketika domain diperluas pada kepadatan tetap), dan cap-derajat memusnahkan $80{,}9\%$ struktur cover (B22).
- **Obstruksi-ekuivarians:** dimensi ruang matriks-skew yang invarian di bawah $\mathrm{Aut}(K_6)$ adalah nol, sehingga panah-waktu program **wajib** bergantung pada urutan-lahir; menyertainya trilema ekuivarians-ketat / benih-simetris / pertumbuhan-satu-simpul.

Sebagian besar hasil ini menemukan-ulang rintangan yang sudah dikenal di program causal set dan CDT (masalah Kleitman–Rothschild, non-lokalitas causal set, fase crumpled). Penemuan-ulang secara mandiri adalah bukti bahwa metodenya sehat; ia bukan kontribusi fisika baru.

### 2.3 Lema matematis yang benar

- **CLIF-a:** $\mathrm{Cl}^0(p,q)\cong M_2(\mathbb{C})$ tepat untuk $(p,q)\in\{(3,1),(1,3)\}$. Benar, dan mengikuti dari klasifikasi aljabar Clifford baku. Kesimpulan "$3{+}1$" bersyarat pada premis-aljabar substrat $\cong M_2(\mathbb{C})$ (terbuka) dan pada realisasi lewat subaljabar-genap.
- **KOV-a** (kriteria kovarian dalam kerangka pertumbuhan sekuensial klasik Rideout–Sorkin), **T2c-a** (dikotomi representasi automorfisme), **DEG1c** (batas derajat mutual-cap), dan pembacaan non-Stokes pada **KP1** (fakta grup baku dengan bacaan fisis baru).

Tak satu pun diperiksa kebaruannya terhadap literatur secara sistematis.

### 2.4 Rekonstruksi struktur yang sudah dikenal

Sebagian besar dari 26 entri lolos termasuk di sini (§5.2): kerangka dapat menampung batas Tsirelson, komplementaritas, laju Lieb–Robinson, fermion Dirac–Kähler 16-komponen, spinor $SO(10)$ dengan $\sin^2\theta_W=3/8$, dan mekanisme domain-wall. Ini syarat perlu bagi kandidat ToE, bukan bukti baginya. Hasilnya sudah diketahui sebelum diuji, sehingga lolosnya tidak menambah bobot-bukti.

## 3. Hambatan

| hambatan | status | yang akan memutuskannya |
|---|---|---|
| Dimensi 4 yang **lahir** (pilar 1, utang inti) | terbuka; EMG1 memicu kedua skenario-gagal beku; kerucut-cahaya AK4 **dipasang**, bukan diturunkan; lokalitas HC-M gugur (B21) | kriteria-gagal program sendiri: tiga serangan-lokalisasi ber-pra-registrasi — **belum dijalankan** |
| Ansambel dinamik (mirip CDT) | plateau $4{,}20$ transien; fase crumpled tanpa kriteria berprinsip (U-Kriteria-Fase-Crumpled terbuka); C1 arah-gagal | tangga FSS dinamik pada cabang setimbang; $L\geq24$ di luar jangkauan komputasi yang tersedia |
| Konstanta $\mathbb{D}$ | gugur sebagai sifat penggaris (§4) | sudah diputus di tinjauan ini |
| Premis-aljabar $M_2(\mathbb{C})$ | terbuka; KAP dibekukan 1 Agustus 2026 | menjalankan KAP — **belum dijalankan** |
| Trilema ekuivarians | terbuka di tingkat postulat; medan $J_v$ menukar utang, tidak menghapusnya | keputusan postulat: kaki mana yang dilepas |
| Gauge, pengukuran, penyatuan | U9, U10, C5, C6 terbuka | — |

Pola yang berulang sejak Juli: setiap kali sebuah asumsi tersembunyi dicabut (kotak $\mathbb{R}^s$, kerucut cahaya, span-benih, re-embed), asumsi itu ternyata menanggung beban. Sejak Agustus, program lebih banyak menilai teks dari luar daripada menjalankan dua uji-penentu yang sudah ia bekukan sendiri. Itulah bentuk konkret kemandekan yang dirasakan.

## 4. Uji baru dalam tinjauan ini: apakah $\mathbb{D}=0{,}035$ milik penggaris-4D?

### 4.1 Kontradiksi internal yang memicu uji ini

Dokumen-master memperlakukan angka yang sama dengan tiga cara yang tak dapat sekaligus benar:

- **§4.23 makalah:** tangga statik torus-4 ($N=1.296$–$160.000$), fit bebas $d_\infty+cN^{-\omega}$ memberi $d_\infty=4{,}035$ dan disebut "turunan, bukan kalibrasi"; A8 memakai $d_\infty-4=0{,}035$ sebagai saksi-substrat yang cocok dengan $1-n_s$ Planck.
- **Tabel-status makalah:** kontrol statik pada torus yang "PASTI-4D" membaca $d_\infty=4{,}046$ dan disebut "BIAS-PROSEDUR $+0{,}046$".
- **Desain diferensial C1** mengurangkan kelebihan statik itu sebagai bias, sehingga kelebihan statik tidak lagi diperlakukan sebagai besaran fisis.

Torus-4 berdimensi tepat 4. Pertanyaannya: apakah $0{,}035$ adalah sifat definisi-estimator pada torus, atau artefak prosedur?

### 4.2 Pra-registrasi dan metode

Dibekukan 2026-10-27T15:08:22Z (sha256 `a1349d09`). **Prediksi beku saya:** fit-bebas pada rentang $N$ program, memakai spektrum eksak, memberi $\lvert d_\infty-4\rvert<0{,}01$. **Titik-gagal:** $\lvert d_\infty-4\rvert\geq0{,}03$ pada salah satu penggaris.

**Metode.** Spektrum eksak dari kisi-momentum (tanpa KPM) untuk dua penggaris: torus hiperkubik (8 tetangga) dan torus Kuhn (30 tetangga $\pm e_S$ untuk setiap subhimpunan tak-kosong $S$). $d_s$ adalah rerata $-2\ d\ln K/d\ln t$ pada jendela yang **tertulis di makalah** — `d_heat_robust`, $[0{,}12/\lambda_1,\ 0{,}45/\lambda_1]$. Torus hiperkubik diperluas sampai $L=4000$ lewat faktorisasi 4D yang diverifikasi terhadap kisi penuh pada $L=40$ (cocok sampai digit keenam).

### 4.3 Hasil

| $L$ | $N=L^4$ | $d_s$ hiperkubik | $d_s$ Kuhn |
|---|---|---|---|
| 6 | 1.296 | $2{,}9142$ | $1{,}7952$ |
| 10 | 10.000 | $4{,}4835$ | $4{,}0890$ |
| 12 | 20.736 | $4{,}6774$ | $4{,}9947$ |
| 16 | 65.536 | $4{,}5549$ | $5{,}5330$ |
| 20 | 160.000 | $4{,}3362$ | $5{,}1798$ |
| 36 | 1.679.616 | $4{,}0772$ | $4{,}1869$ |
| 40 | 2.560.000 | $4{,}0614$ | — |
| 160 | 655.360.000 | $4{,}0036$ | — |
| 1000 | $10^{12}$ | $4{,}0001$ | — |
| 4000 | $2{,}56\times10^{14}$ | $4{,}0000$ | — |

Kelebihan $d_s-4$ menurun sebagai $N^{-1/2}$: hasil kali $(d_s-4)L^2$ mendatar di $91{,}5$–$91{,}6$ untuk $L=640$–$4000$. Itu persis eksponen $\omega\approx0{,}52$ yang ditemukan program sendiri.

**Limit analitik.** Untuk graf periodik berlaku teorema limit-pusat lokal: $\lambda(k)\approx k^\top\Sigma k$ di dekat $k=0$, dan dengan penjumlahan Poisson jejak panas pada jendela berskala $x=t\lambda_1$ hanya menerima koreksi $\exp(-\pi^2\mu\ m^\top\Sigma^{-1}m/x)$ dari $m\neq0$. Di jendela program suku-suku itu $\leq3\times10^{-10}$ (hiperkubik) dan $\leq6\times10^{-16}$ (Kuhn). Limit kontinum terhitung: $3{,}999999995$ dan $4{,}000000000$. **Limit definisi tertulis pada torus-4D adalah 4, dengan selisih di bawah $10^{-8}$**; koreksi ukuran-hingga berorde $L^{-2}=N^{-1/2}$.

**Fit tiga-parameter pada data bebas-derau.** Fit yang sama dengan §4.23, diterapkan pada angka eksak:

| rentang fit | $d_\infty$ | $\omega$ | galat-formal $d_\infty$ |
|---|---|---|---|
| hiperkubik, $L=6$–$20$ (rentang $N$ program) | $4{,}560$ | $1{,}08$ | $0{,}1025$ |
| hiperkubik, $L=16$–$28$ | $3{,}902$ | $0{,}47$ | $0{,}0453$ |
| hiperkubik, $L=20$–$40$ | $4{,}021$ | $0{,}73$ | $0{,}0011$ |
| hiperkubik, $L=40$–$4000$ | $4{,}000$ | $0{,}52$ | $0{,}0000$ |
| Kuhn, $L=6$–$20$ (rentang $N$ program) | $6{,}308$ | $0{,}39$ | $0{,}8357$ |
| Kuhn, $L=20$–$36$ | $3{,}943$ | $0{,}73$ | $0{,}0694$ |

Asimptot berkisar $3{,}90$–$6{,}31$ bergantung pada rentang, dengan galat-formal yang jauh lebih kecil daripada bias sebenarnya. Pada rentang terpanjang ($L=40$–$4000$) fit baru mendarat di $4{,}0001$.

### 4.4 Prediksi saya gugur — dan apa yang tak boleh disimpulkan darinya

Secara harfiah prediksi beku saya **gugur**: pada rentang program fit memberi $4{,}56$ (hiperkubik) dan $6{,}31$ (Kuhn), jauh melewati ambang $0{,}03$. Saya juga membekukan tafsiran "maka $0{,}035$ milik definisi-estimator"; data menolak tafsiran itu juga, karena limit definisi itu sendiri adalah 4. Yang diperlihatkan data: **asimptot fit-bebas tiga-parameter pada rentang terbatas bukan pengukuran limit**, bahkan pada data tanpa derau.

### 4.5 Bila jendela produksi tidak berskala

Bila pipeline produksi memakai jendela yang tidak berskala dengan $L^2$ ($t$ tetap), limitnya adalah $d_s$ kisi tak-hingga pada $t$ itu. Untuk hiperkubik, $d_s(t)=2t(1-I_1(t/4)/I_0(t/4))\approx4+4/t$, sehingga $4{,}035$ menuntut $t\approx118$ dan $4{,}046$ menuntut $t\approx91$. Dengan jendela semacam itu $\mathbb{D}$ menjadi **konvensi pilihan-$t$**, bukan konstanta.

### 4.6 Yang tidak direplikasi

Angka mutlak program ($4{,}12$ pada $N=160.000$) tidak tereplikasi. Pada $L=20$ definisi tertulis memberi $4{,}336$ (hiperkubik) dan $5{,}180$ (Kuhn); pipeline produksi (KPM, mungkin dengan pembacaan plateau lain) berbeda dari definisi tertulis. Klaim uji ini karenanya mengikat definisi tertulis dan torus itu sendiri, bukan pipeline KPM. Namun pada torus-4D setiap limit $\neq4$ adalah bias prosedur menurut definisinya — persis seperti yang sudah dikatakan tabel-status makalah.

### 4.7 Konsekuensi untuk neraca — diusulkan, belum dijahit

| entri | kriteria tertulis | dengan penggaris terkoreksi | usulan |
|---|---|---|---|
| **A8** | gagal bila langit ($1-n_s$) $\neq$ substrat ($d_\infty-4$) di luar galat | substrat $0$; langit $0{,}0349\pm0{,}0044$ (Planck) $\Rightarrow7{,}9\sigma$ | **difalsifikasi** |
| **A7** | $w=-1+\mathbb{D}/3$ | $w=-1$ (ΛCDM): nilai-pembeda hilang. DESI DR2 justru menyukai $w_0>-1,\ w_a<0$ di atas ΛCDM pada $2{,}8$–$4{,}2\sigma$ | kehilangan-masukan |
| **D8** | $n_t=-\mathbb{D}$, $r=2/b$ | $n_t=0$; $r=2/b$ dengan $b$ bebas | kehilangan-masukan |
| **C1** | $n_s=5-d_s$ | dilema di bawah | tetap aktif, dilema dicatat |
| **U-Konvergensi-d∞** | "bila memberi $4{,}000$ eksak → teori terfalsifikasi oleh matematikanya-sendiri" | limit-pusat lokal + Poisson (teorema-impor) memberi $4$ eksak | **ditutup**, cabang-falsifikasi untuk klaim-penggaris |

**Dilema C1.** Relasi $n_s=5-d_s$ tidak lagi punya titik-kerja yang cocok dengan data:

- Bila gerbang-dinamik C2 benar ($\Delta\to0$), $d_s$ dinamik menuju $d_s$ statik $=4$, sehingga $n_s=1$ — tertolak $7{,}6$–$8{,}3\sigma$ oleh tabel ACT DR6.
- Bila C2 salah, batas-bawah C1 sendiri ($\Delta\geq0{,}159$) memberi $n_s\leq0{,}84$ — tertolak jauh lebih kuat.
- Supaya cocok dengan data, relasi ini kini menuntut $d_s$ intrinsik $=4{,}0257\pm0{,}0034$ (dari P-ACT-LB). Itu sebuah **sasaran**, bukan prediksi. Nilai lama $0{,}965$ sendiri kini berjarak $2{,}7$–$3{,}4\sigma$ dari gabungan ACT DR6:

| data (ΛCDM) | $n_s$ | jarak dari $0{,}965$ | jarak dari $1$ |
|---|---|---|---|
| Planck PR3 | $0{,}9651\pm0{,}0044$ | $0{,}0\sigma$ | $7{,}9\sigma$ |
| P-ACT | $0{,}9709\pm0{,}0038$ | $1{,}6\sigma$ | $7{,}7\sigma$ |
| P-ACT-LB (+DESI DR1) | $0{,}9743\pm0{,}0034$ | $2{,}7\sigma$ | $7{,}6\sigma$ |
| P-ACT-LB2 (+DESI DR2) | $0{,}9752\pm0{,}0030$ | $3{,}4\sigma$ | $8{,}3\sigma$ |


## 5. Neraca falsifikasi

### 5.1 Keadaan dan sejarah

Neraca kini berisi 26 lolos, 23 difalsifikasi, 9 aktif-berisiko, 11 belum-diuji, dan 1 sebagian (total 70). Pelacakan ke-36 versi (panel **a** figur) memperlihatkan sisi-lolos berhenti tumbuh pada 27 Juli: entri lolos terakhir yang masih bertahan adalah A26 (27 Juli, 06:28 UTC). A28 sempat masuk kelas lolos pada 29 Juli dan dikembalikan ke aktif pada 30 Juli 11:53 UTC, 29 menit sebelum pra-registrasi ber-hash pertama (30 Juli, 12:22 UTC); A27 berpindah lolos → sebagian → difalsifikasi pada 27 Juli. Sejak pra-registrasi pertama, sembilan entri baru masuk kelas difalsifikasi (B14–B22; cacah kelas itu naik 14 → 23) dan tak satu pun entri masuk kelas lolos.

**Apa artinya.** Tak satu pun dari 26 entri lolos diperoleh di bawah standar yang kini dipakai program sebagai standarnya sendiri. **Apa yang tidak berarti:** entri-entri itu tidak otomatis salah. Ada juga keberhasilan pasca-protokol, tetapi bentuknya lema (CLIF-a, KOV-a, obstruksi-ekuivarians) yang memang tidak dihitung neraca sebagai uji berisiko. Satu-satunya keberhasilan konstruktif pasca-protokol yang akan terhitung — empat syarat serentak pada HC-M/DEG1 — kemudian difalsifikasi (B21, B22).

### 5.2 Jenis ke-26 entri lolos (klasifikasi tinjauan ini, bukan kolom neraca)

| jenis | entri | catatan |
|---|---|---|
| berhadapan dengan data eksternal | A2, A7, A8 | A8 gugur (§4); A7 menjadi ΛCDM; A2 adalah non-deteksi yang juga diramalkan teori apa pun dengan invariansi Lorentz pada orde-linear |
| rekonstruksi struktur fisika yang sudah dikenal | A1, A3, A4, A5, A6, A9, A10, A11, A12, A17–A24 | A1 dan A4 sudah dikoreksi pasca-kajian (batas Tsirelson adalah identitas aljabar; derivasi Jacobson menuntut syarat tambahan) |
| hubungan empiris lepton (Koide) | A13, A14, A15 | lihat catatan di bawah |
| no-go dan teorema internal | A16, A25, A26 | — |

**Catatan Koide.** Dalam parametrisasi $\sqrt{m_k}=\mu(1+a\cos(\delta+2\pi k/3))$ berlaku $Q=(1+a^2/2)/3$, sehingga $Q=2/3$ **setara-aljabar** dengan $a=\sqrt2$. Jadi A13 ($Q=2/3$ dari struktur $Z_3$) dan A14 ($\sqrt2$ = ekuipartisi) adalah satu pernyataan, dan A15 (fase $2\pi/3$) adalah struktur $Z_3$ parametrisasi itu sendiri. Isi empirisnya bergantung sepenuhnya pada apakah "ekuipartisi" diturunkan dari P1–P4 atau dipilih. Fase $\delta$ — dan karenanya rasio massa — tidak diramalkan. §4.38 tidak saya audit di sini.

### 5.3 Falsifikasi yang paling informatif

- **Seleksi dimensi:** B1–B6, B13, B19, B20, A27 — dimensi 4 tidak muncul dari aliran, aksi lokal, entropi, maupun mesin-kun; plateau $L=20$ ternyata transien.
- **Lokalitas dan struktur kausal:** B21, B22 — capaian 4/4 HC-M runtuh pada uji perluasan-domain dan teorema-cover.
- **Materi dan generasi:** B9, B10, B11, B14, B15 — cacah-tiga generasi tidak diturunkan dari penguncian-Planck, aksi $R^2$, maupun spasi-tunneling; isolasi satu spinor chiral lokal mustahil.
- **Struktural:** B7, B8, B12, B16–B18.

### 5.4 Apa yang masih hidup

Dari 9 entri aktif, 11 belum-diuji, dan 1 sebagian, hanya sedikit yang berhadapan dengan data eksternal. C1 kini terjebak dilema (§4.7); D8 kehilangan masukannya, sementara $r=2/b$ dengan $b$ bebas belum menjadi angka; D3 (butir-waktu $\tfrac{\pi}{2}t_P$) belum punya uji. Sisanya — D1, D2, D4–D7, D9–D11, D12, C2–C8, A28 — bersifat internal terhadap model. **Setelah §4, saya tidak menemukan entri hidup yang sekaligus (i) berhadapan dengan data eksternal, (ii) memberi angka tanpa parameter bebas, dan (iii) belum gugur.**

## 6. Papan-skor tidak diturunkan dari neraca

Papan-skor memberi skor-diri $22/26$. Untuk setiap pilar, berikut entri neraca dan utang yang tidak cocok dengan skornya:

| pilar | skor | yang dikatakan neraca dan utang |
|---|---|---|
| 1 Ruang-waktu 4D | 2/3 | C4 aktif; B19–B22 dan A27 gugur; U-Dosir-Kelahiran4D terbuka |
| 2 Gravitasi Einstein | 3/3 | U-R5++b (graviton pada geometri terentang) terbuka; C6 aktif |
| 3 Mekanika kuantum | 3/3 | U3 (basis pointer) dan U10 (pengukuran) terbuka; C5 aktif |
| 4 Penyatuan QM+GR | 2/3 | C6 aktif; Waktu-b terbuka |
| 5 Materi dan partikel | 2/3 | U-Hierarki-Massa dan U-Asal-Celah-Spektral terbuka; D4–D6, D9–D11 belum-diuji |
| 6 Gaya gauge | 2/2 | U9 (gaya gauge EM/lemah/kuat) terbuka |
| 7 Konstanta fundamental | 3/3 | U-Asal-Celah-Spektral dan U-Hierarki-Massa terbuka; D9, D10 belum-diuji |
| 8 Kosmologi dan CMB | 2/3 | teks pilar masih "$n_s=5-d_s=0{,}965$, arc-lengkap"; C1 arah-gagal; A8 gugur (§4) |
| 9 Falsifiabilitas | 3/3 | konsisten — satu-satunya skor yang didukung neraca |

Figur yang pertama kali dilihat pembaca tidak boleh bertentangan dengan neracanya sendiri. Papan-skor sebaiknya dihitung mekanis dari neraca dan utang, atau dipensiunkan.

## 7. Kontribusi terhadap fisika modern

**Jawaban langsung.** Sampai titik ini Teori Idris belum menghasilkan hasil yang akan diakui fisika modern sebagai fisika baru. Tidak ada prediksi yang lolos uji berisiko, dan jembatan kuantitatif andalannya ($\mathbb{D}\to n_s,\ w,\ n_t$) kehilangan dasarnya di tinjauan ini. Itu tidak berarti program tanpa nilai. Nilainya terletak di tiga tempat:

1. **Metodologi.** Neraca falsifikasi, pra-registrasi ber-hash, dan gerbang kalibrasi yang diterapkan pada program geometri-emergen — layak ditulis sebagai makalah metode.
2. **Katalog kegagalan estimator dengan kontrol eksak.** Estimator dimensi yang sah pada satu kelas objek gagal di kelas lain: diameter link-graph, $d_s$ pada diagram Hasse, celah spektral, Myrheim–Meyer tanpa manifold-likeness, dan ekstrapolasi FSS tiga-parameter (§4). Berguna bagi komunitas causal set, CDT, dan graf-emergen; sebagian sudah dikenal di sana, jadi prioritasnya perlu diperiksa.
3. **Hasil-negatif tentang seleksi dimensi dan aturan-tumbuh.** Publikasi hasil-negatif yang jujur jarang, dan berharga.

**Hubungan dengan program mapan.** Causal set (pertumbuhan sekuensial, aksi Benincasa–Dowker, non-lokalitas), CDT (fase crumpled, aliran dimensi spektral), quantum graphity, geometri spektral, rekonstruksi kuantum (Hardy; Chiribella–D'Ariano–Perinotti; Masanes–Müller), dan termodinamika Jacobson. Hampir setiap rintangan yang ditemui program ini sudah dikenal di salah satu program itu.

**Apa yang akan mengubah penilaian ini.** Satu prediksi yang dibekukan lebih dulu, bernilai tanpa parameter bebas, lalu lolos melawan data eksternal dengan daya-pembeda terhadap ΛCDM atau Model Standar. Sampai itu ada, penilaian "metodologis dan negatif" berlaku.

## 8. Rekomendasi, berurut daya-putus

1. **Jahit §4 ke dokumen-master:** A8 ke kelas difalsifikasi; A7 dan D8 ditandai kehilangan-masukan; U-Konvergensi-d∞ ditutup dengan cabang yang ia tulis sendiri; dilema C1 dicatat; teks pilar 8 papan-skor diperbaiki.
2. **Jalankan kriteria-gagal program sendiri untuk dimensi:** tiga serangan-lokalisasi ber-pra-registrasi. Bila ketiganya runtuh, catat "emergensi-dimensi gugur untuk kelas aturan ini" sebagai entri neraca, bukan sebagai utang abadi.
3. **KAP:** jalankan, atau pensiunkan secara eksplisit.
4. **Entri lolos pra-protokol:** uji-ulang yang menanggung beban di bawah pra-registrasi, atau beri label "pra-protokol" di neraca.
5. **Papan-skor** diturunkan mekanis dari neraca dan utang.
6. **Tulis makalah metode dan hasil-negatif** (butir 7.1–7.3), dengan pemeriksaan literatur sebelum klaim kebaruan apa pun.

## 9. Batas tinjauan ini dan rujukan

- Pipeline produksi program (KPM) tidak dijalankan ulang; §4 mengikat definisi-estimator tertulis dan torus itu sendiri.
- Klasifikasi jenis entri lolos (§5.2) dan tabel pilar (§6) adalah penilaian tinjauan ini, bukan kolom neraca.
- §4.38 (arc-massa, Koide) tidak diaudit; catatan Koide hanya identitas aljabar parametrisasi.
- Kebaruan lema (§2.3) tidak diperiksa terhadap literatur.
- **ACT DR6:** Louis dkk., *The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters*, JCAP 11 (2025) 062, arXiv:2503.14452 — tabel parameter: Planck PR3, P-ACT, P-ACT-LB (+DESI DR1), P-ACT-LB2 (+DESI DR2).
- **DESI DR2:** *DESI DR2 results II: measurements of baryon acoustic oscillations and cosmological constraints*, Phys. Rev. D 112, 083515 (2025) — preferensi $w_0>-1,\ w_a<0$ atas ΛCDM pada $3{,}1\sigma$ (DESI+CMB) dan $2{,}8$–$4{,}2\sigma$ bila supernova disertakan.
- **Data tinjauan:** [TINJ_D_eksak.json]({{artifact:79a6af8f-2528-476e-ab87-d986da580422}}) (spektrum eksak dan fit), [neraca_sejarah.json]({{artifact:afc33ef9-e13c-4ffb-80ae-813979a68f23}}) (cacah neraca per versi).
