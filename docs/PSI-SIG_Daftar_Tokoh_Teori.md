# Daftar Tokoh & Teori yang Dipakai dalam Teori Idris

*Disusun dari pemindaian-lengkap `Teori_Idris_Makalah.md` (v31, ~65 sitasi bernama). Setiap
baris: **tokoh/teorema** → **tahun-publikasi** → **sumbangan konkret bagi Teori Idris** → **titik-sitasi
(bagian makalah)**. Diurut per-kategori fungsional, bukan alfabetis, agar peran-struktural terlihat.*

---

## A. Jangkar-Teorema Formal (§3.2b/§3.2c — delapan Lema, tulang-punggung matematis)

Ini kategori **paling-kritis**: delapan-teorema-baku yang menjangkar sifat-operator $L_{\mathrm{sym}}$
dari "diamati-secara-numerik" menjadi "niscaya-secara-matematis".

| Tokoh/Teorema | Tahun | Sumbangan bagi Teori Idris | Sitasi |
|---|---|---|---|
| **Horn–Johnson** (*Matrix Analysis*) + **O. Knill** (Harvard Lec. 34–35) | 1985 | **Lema-1 Teorema-Spektral**: $L_{\mathrm{sym}}$ simetris-real → eigen-real + basis-ortonormal → $K(t)$ & observabel-kuantum terdefinisi-baik. Fondasi-paling-dasar seluruh operator-spektral teori. | §3.2b |
| **Perron–Frobenius** (via Knill Lec. 34) | 1907/1912 | **Lema-2**: lazy-walk irreducible-aperiodik → stasioner-unik + gap-spektral → $d_s(t)$ plateau-IR terdefinisi **per-konfigurasi**. Menjelaskan-formal kenapa lazy-walk (bukan walk-biasa) dipakai pada kisi-bipartit. | §3.2b |
| **F. Chung** (1997, *Spectral Graph Theory*, Lema 1.7) | 1997 | **Lema-3**: batas-spektral $\lambda\in[0,2]$ — satu-jangkar menopang **tiga** hasil-fisis sekaligus: kerucut Lieb–Robinson (§4.35b), butir-waktu Mandelstam–Tamm (§4.35a), dan KPM-skalabel (§3.3d). Jangkar **paling-load-bearing** di seluruh teori. | §3.2c |
| **M. Stone** (Teorema Stone, grup-satu-parameter uniter) | 1932 | **Lema-4**: $L_{\mathrm{sym}}$ Hermitian → $U(t)=e^{-itL_{\mathrm{sym}}}$ uniter untuk **setiap**-$t$ → norma-probabilitas kekal, revival-Loschmidt, pelestarian-$S_{\mathrm{vN}}$ semua **niscaya**, bukan pengamatan. Fondasi seluruh ranah-kuantum (R4a–c). | §3.2c |
| **B. Tsirelson** (1980, via identitas-Landau) | 1980 | **Lema-5**: batas-CHSH $S\le2\sqrt2$ dari identitas-operator $\mathcal{B}^2=4I-[A_1,A_2]\otimes[B_1,B_2]$. Menyegel "nol-pelanggaran dari 28.640 graf" jadi niscaya-teorema, bukan generalisasi-sampel (§4.29). | §3.2c |
| **J. J. Sylvester** (1852, hukum-inersia) | 1852 | **Lema-6**: signature tensor-metrik $(n_+,n_-,n_0)$ invarian-kongruensi. Menjangkar tanda $(-{+}{+}{+})$ sebagai **objektif-koordinat**, bukan artefak-basis (§4.28). | §3.2c |
| **J. Leinaas & J. Myrheim** (1977) + **E. Fadell & L. Neuwirth** (1962) | 1977/1962 | **Lema-7**: ruang-konfigurasi $n$-partikel di $d\ge3$ punya $\pi_1=S_n$ (hanya boson/fermion) vs $d=2$ punya $\pi_1=B_n$ (anyon-diizinkan). Menjangkar ketiadaan-anyon di substrat-4D lewat dua-jalur-independen (aljabar + topologi, §4.32). | §3.2c |
| **T. W. Judson** (*Abstract Algebra*) — Orbit-Stabilizer & Burnside | 1897/2009 | **Lema-8**: $|G|=|O_x||G_x|$ menjangkar **homogenitas-substrat** (aksi-translasi transitif → tak-ada titik-istimewa). Burnside's Counting Theorem dipakai sebagai alat-cacah-konfigurasi-distinct untuk ensembel-Pachner (§4.13, utang-terbuka). | §3.2c, §4.13 |

---

## B. Filsafat & Precursor "Informasi sebagai Fondasi"

| Tokoh/Teorema | Tahun | Sumbangan | Sitasi |
|---|---|---|---|
| **J. A. Wheeler** ("it from bit", 1989) | 1989 | Garis-keturunan filosofis: informasi sebagai substrat-fundamental. Teori Idris mengklaim kebaruan dengan menjadikannya **falsifiabel-komputasional** (SIG), bukan sekadar slogan. | §1.1 |
| **L. Bombelli, J. Lee, D. Meyer, R. Sorkin** (1987, *causal set*) | 1987 | Program-pembanding utama: ruang-waktu-sebagai-himpunan-diskret-berurut. Teori Idris diposisikan di antara causal-set dan CDT. | Referensi [2], §1 |
| **R. Landauer** (1961) + **A. Bérut dkk.** (2012, verifikasi-eksperimen) | 1961/2012 | Prinsip Landauer $E=k_BT\ln2$/bit — dasar kesetaraan informasi–energi; dipakai untuk membaca $1\text{ bit}=\ln2\cdot E_P$ pada skala-Planck. | §4.3 |
| **E. Verlinde** (2011, gravitasi entropik) | 2011 | Jalur-alternatif "gravitasi dari entropi" — diidentifikasi sebagai program-sejajar, sebagian dilunasi lewat U6/U7 (Jenjang-II). | §1, Daftar-Utang |
| **J. Bekenstein** (1981) + **S. Ryu & T. Takayanagi** (2006) | 1981/2006 | Batas entropi-ke-energi & entanglement-entropy holografik — kerangka-rujukan holografi-emergen di §4.3. | §4.3, Referensi [7] |
| **G. 't Hooft** (2016, interpretasi-deterministik seluler-otomata QM) | 2016 | Program-sejajar: determinisme-mendasari-QM. Teori Idris menempatkan diri sejalan (P4), dengan beban-Bell/Born sebagai titik-pertemuan-menantang. | §1, Referensi [14] |

---

## C. Geometri Kausal Diskret & Program CDT/EDT (jantung Fase-D/E, §4.4–4.17)

| Tokoh/Teorema | Tahun | Sumbangan | Sitasi |
|---|---|---|---|
| **J. Myrheim** (1978) + **D. A. Meyer** (1988, Myrheim–Meyer dimension) | 1978/1988 | Estimator-dimensi **asli-Lorentzian**: membongkar pembacaan-lama $d_s\sim2{,}3$ sebagai artefak-heat-trace; MM naik-monoton $2{,}34\to3{,}82$ pada ansambel-sama. | §4.17, Referensi [8],[9] |
| **J. Ambjørn, J. Jurkiewicz, R. Loll** (CDT/EDT, 2004–2005) | 2004/2005 | Program-pembanding utama kedua: Causal Dynamical Triangulations — dimensi-spektral bergantung-skala. Teori Idris memposisikan diri di antara CDT dan causal-set. | §1, Referensi [3] |
| **D. Benincasa & F. Dowker** (2010, kurvatur-skalar causal-set) | 2010 | d'Alembertian Benincasa–Dowker — dilaporkan **gagal-konvergen** di setting-SIG (kejujuran-negatif, bukan konfirmasi). | §4.9, Referensi [10] |
| **D. Kleitman & B. Rothschild** (1975, enumerasi-poset) | 1975 | Masalah Kleitman–Rothschild **memperkuat** hasil-negatif "dimensi tak-terseleksi oleh dinamika-lokal" (T5–T7). | §4.4, Referensi [13] |
| **H. Kuhn** (triangulasi Kuhn) | 1960 | `tifpy_kuhn.py`: triangulasi-simpleks kisi-hiperkubik $\mathbb{Z}^d$ — fondasi-konstruksi kisi-4-manifold seluruh uji-produksi (L=8...20). | §3.3, Lampiran-B |
| **T. Regge** (kalkulus-Regge) | 1961 | Kurvatur-Regge ($N_2$=simpleks-kodimensi-2) sebagai bahan aksi-EDT $S=\kappa_4N_4-\kappa_2N_2$ pada R5. | §4.13 |
| **N. Metropolis & W. K. Hastings** (algoritma-MCMC) | 1953/1970 | Motor Monte-Carlo-Pachner: bobot $e^{-S}$, setimbang-rinci, rasio-Hastings — mesin-komputasi ensembel-gravitasi-kuantum (R5). | §4.13 |
| **U. Pachner** (gerakan-Pachner, retriangulasi bistelah) | 1987/1991 | Mesin-kombinatorik ergodik-4-manifold: (2-4), (4-2), (3-3) — dasar seluruh program flip-Pachner (R3k, R5). | §4.10, §4.13 |
| **D. Malament** (1977) + **S. Hawking, A. King, P. McCarthy** (1976) | 1977/1976 | Teorema Malament–HKM: struktur-kausal+volume menentukan metrik-Lorentzian sampai faktor-konformal. Menjadikan "Makna-B" **setara-teorema** dengan "punya-metrik-Lorentzian". | §4.9, Referensi [23],[24] |
| **G. Perelman** (teorema-entropi, aliran-Ricci) | 2002 | Entropi naik-monoton sepanjang aliran-Ricci-diskret — jangkar Kuantifikasi-Jacobson (§4.26, $\delta U=T\delta S$ eksak). | §4.26 |
| **R. Forman** (2003) + **Y. Ollivier** (2009, kurvatur-Ricci-diskret) | 2003/2009 | Forman-Ricci (T5, hasil-negatif: tak-ada-attractor) vs Ollivier-Ricci (R3j, kondisi-Einstein-diskret via transpor-optimal) — dua-pendekatan kurvatur-graf yang dibandingkan langsung. | §4.2, §4.10 |
| **B. Chow & F. Luo** (2003, aliran-Ricci-kombinatorik) | 2003 | Konvergensi-aliran-Ricci **terbukti-baku** di permukaan-2D; di $d\ge3$ tetap konjektur-didukung-numerik — batas-kejujuran eksplisit R3j. | §4.10, Referensi [22] |
| **A. Chamseddine & A. Connes** (1997, prinsip-aksi-spektral) | 1997 | Kerangka aksi-spektral yang menginspirasi ekstraksi aksi-gravitasi dari koefisien-Seeley–DeWitt $a_1$ (U-K1, R3i). | §4.10, Referensi [21] |
| **P. Gilkey** + **R. Seeley** + **B. DeWitt** (koefisien heat-kernel $a_0,a_1,a_2$) | 1995/1967/1965 | Koefisien Seeley–DeWitt $a_1$ diekstrak sebagai aksi-Einstein–Hilbert (korelasi $+0{,}994$) — jembatan gravitasi-Einstein-lahir-dari-informasi. | §4.9, §4.10, Referensi [25] |
| **T. Jacobson** (1995, termodinamika-ruang-waktu) | 1995 | Program-rujukan-utama "gravitasi=persamaan-keadaan-termodinamika". Kuantifikasi-Jacobson (§4.26) mengukur $\delta U=T\delta S$ eksak — mengukur analogi-Jacobson, bukan sekadar mengulanginya. | §1, §4.26, Referensi [20] |
| **D. Eardley** (1974, ketakstabilan-white-hole) | 1974 | Ketakstabilan Eardley **tak-berlaku** di SIG karena tiada latar/luar (P2) — poin-orisinal pembeda dari white-hole-klasik. | §4.3, Referensi [11] |
| **H. Haggard & C. Rovelli** (2015, white-hole fireworks) | 2015 | Kerangka-rujukan white-hole-kuantum untuk benih-generatif SIG (§4.3). | §4.3, Referensi [12] |

---

## D. Teori Kuantum & Landasan Formal Ranah-Kuantum (R4a–R4c)

| Tokoh/Teorema | Tahun | Sumbangan | Sitasi |
|---|---|---|---|
| **W. Zurek** (envariance, decoherence, 2003/2005) | 2003/2005 | Kaidah-Born $\|\psi\|^2$ diturunkan lewat envariance-eksak + fine-graining + tipikalitas + dekoherensi-spesifik-SIG (R4b). Faktor-dekoherensi **identik** dengan amplitudo-kembali-Loschmidt — kebaruan Teori Idris. | §4.11, Referensi [26],[27] |
| **A. Gleason** (1957, teorema-Gleason) | 1957 | Menutup **measure-additivity** yang diandaikan (bukan diturunkan) dalam derivasi Born-rule R4b — kejujuran eksplisit tentang batas-derivasi. | §4.11, Referensi [27] |
| **O. Bohigas, M. Giannoni, C. Schmit** (1984) + **Y. Atas dkk.** (2013) + **F. Dyson** (1962) | 1984/2013/1962 | Statistik-teori-matriks-acak GOE→GUE: menempatkan SIG dalam kelas kuantum-kacau standar. Kebaruan: operator $K_{\mathrm{skew}}$ (dari panah-waktu, bukan medan-magnetik) sebagai pemicu-transisi. | §4.11, Referensi [28] |
| **R. Horodecki dkk.** (kriteria-CHSH-maksimal) | 1995 | Formula $S_{\max}=2\sqrt{\lambda_1+\lambda_2}$ dari matriks-korelasi — dipakai memvalidasi keterjeratan-eigenvektor-graf (§4.29). | §4.29 |
| **N. Margolus & L. Levitin** (1998) + **S. Mandelstam & I. Tamm** (1945) | 1998/1945 | Batas-kecepatan-kuantum: $\tau_{\mathrm{ML}}$ universal (floor, dari $\langle\lambda\rangle=1$) vs $\tau_{\mathrm{MT}}$ mengikat (dari $\sigma\le1$, Lema-3). Butir-waktu-sejati Teori Idris. | §4.35a |
| **E. Lieb & D. Robinson** (1972, kerucut-informasi) | 1972 | $\|L_{\mathrm{sym}}\|_{\mathrm{op}}\le2$ (Lema-3) → laju-front terkunci-independen-$N$ — jangkar $c$-universal (§4.35b). | §4.35b |

---

## E. Fisika Partikel, Model Standar & Kosmologi

| Tokoh/Teorema | Tahun | Sumbangan | Sitasi |
|---|---|---|---|
| **S. Weinberg** (sudut-Weinberg, elektrolemah) | 1967 | Struktur-gauge $SU(3)\times SU(2)\times U(1)$ lahir dari holonomi-cacat-SIG, termasuk pemuatan-konsisten Weinberg-angle. Batas: pemilihan-grup/rep-fermion belum-diturunkan. | §4.18 |
| **C. Jarlskog** (invarian-Jarlskog $J$) | 1985 | Rute-keempat cacah-3-generasi (non-geometrik): $J\ne0$ generik untuk $n=3$ di substrat-asli — memindahkan status dari "input-murni" ke "dipaksa-panah-waktu". | §4.34 |
| **M. Kobayashi & T. Maskawa** (teorema-KM, CP-violation) | 1973 | Teorema-baku: pelanggaran-CP mustahil kecuali $n\ge3$-generasi — dasar rantai-logika rute-Jarlskog. | §4.34 |
| **H. Nielsen & M. Ninomiya** (no-go, fermion-chiral-kisi) | 1981 | No-go Nielsen–Ninomiya: isolasi satu-spinor-Dirac-lokal-chiral **mustahil** dari SIG (multiplet-rasa $2^{d/2}=4$ lahir, tapi tak-bisa-diisolasi tanpa pemutus-simetri-eksternal). Hasil-negatif-jujur. | §4.22 |
| **E. Harrison & Ya. Zeldovich** (spektrum-skala-invarian) | 1970/1972 | Spektrum Harrison–Zeldovich ($n_s=1$) sebagai kasus-limit de-Sitter-eksak dari $\rho$-Friedmann TI — titik-jangkar prediksi-CMB. | §4.31 |
| **G. Amelino-Camelia** (2013, fenomenologi ruang-waktu-kuantum) | 2013 | Kerangka-rujukan dispersi-relasi-termodifikasi skala-Planck untuk uji-falsifikasi §5.2. | §5.2, Referensi [17] |
| **A. Abdo dkk.** (Fermi LAT/GBM, 2009, GRB 090510) | 2009 | Data-observasi riil: dispersi-linear skala-Planck **tertekan** oleh data GRB — uji-falsifikasi-eksternal yang Teori Idris lolos (dispersi-graf mendekati-linear, bukan superluminal). | §5.2, Referensi [18] |
| **W. Sierpinski** (fraktal-Sierpinski, validasi) | 1915 | Validasi relasi-Einstein $d_s=2d_H/d_w$ pada difusi-anomali graf (Sierpinski: $d_w{=}2{,}34$, $d_s{=}1{,}23$ vs $d_H{=}1{,}51$) — dasar pewarisan struktur $\rho$-Friedmann bukan ad-hoc. | §4.23, §4.31 |

---

## F. Karya Teori Idris Sendiri (rujukan-internal)

| Rujukan | Tahun | Sumbangan |
|---|---|---|
| **Naskah-kerja Teori Idris** (98 hal., 2025) — graf Ramanujan–Idris RJI-$N$, operator $L_I=3I-\tfrac23A$, era SD→WHI→SP→SE | 2025 | Perumusan-independen atas postulat-sama; dipakai sebagai **uji-silang-naskah** (R3-WHI, §4.7) untuk memvalidasi konsistensi operator non-Hermitian arah-waktu. |

---

## G. Audit-Pustaka-Eksternal (buku & makalah dianalisis — Lampiran-C makalah)

Sumber-eksternal yang diaudit-CAEM untuk memetakan-ke-PSI. **Bukan** dukungan-fisika-langsung; nilai = landasan-rigor / alat-teridentifikasi / kait-uji. Diurutkan menurun-nilai-bagi-PSI.

| Sumber | Tahun | Ranah | Sumbangan-terverifikasi bagi PSI |
|---|---|---|---|
| **J. Watrous**, *The Theory of Quantum Information* (Cambridge) | 2018 | teori-info-kuantum (inti) | Landasan-rigor: strong-subadditivity (Thm 5.36, verif 2000/2000) = pilar entropi-vN; Tsirelson $2\sqrt2$ (§6.3.2) = Lema-5; $\exp(S_{vN})$=eff-rank = Driston. Jembatan-terluas. |
| **M. Hitchman**, *Geometry w/ Intro to Cosmic Topology* | 2018 | kosmologi (inti) | Gauss-Bonnet-diskret (Thm 7.4.3)=Regge §4.19; Friedmann $\Omega$-sum=§4.25; circles-in-the-sky NULL → $r_{\rm inj}>24$ Gpc = kait-falsifikasi; target flat-4D. |
| **Y. Zhao**, *Graph Theory & Additive Combinatorics* (MIT) | 2023 | graf-spektral | Alon–Boppana + Cheeger → no-go §4.40 jadi berteorema; Cayley=Fourier → momen-terkunci $1{+}1/k$; koreksi graphon→Benjamini–Schramm. |
| **D. Guichard**, *Intro to Combinatorics & Graph Theory* | 2024 | kombinatorika | Alat-frontier: estimator Myrheim–Meyer (dimensi-kausal), digraph/DAG = bahasa aturan-tumbuh-kausal; uji-naif gagal $d{=}2$ (perluas no-go). |
| **Makalah "Struktur Imajiner…"** (FKI-SIL) | — | QM-geometrik | Konfirmasi-arah $J{=}K_{\rm skew}$ (§4.34); tapi rediscovery QM-geometrik (Kibble/Ashtekar tak-disitir) + overclaim-gauge (1-$J$→$U(1)$) + konflik-Wick. |
| **I.N. Herstein**, *Abstract Algebra* (3rd ed.) | 1996 | aljabar-abstrak | Landasan-baku (⊂ Judson, nilai-tertipis): field-hingga $GF(4)^*{=}\mathbb Z_3$ ↔ Koide §4.38f; Sylow/$S_n$ = konteks Lema-7/8; tak-punya Burnside-counting. |
| **Eisenbud–Grayson–Stillman–Sturmfels**, *Computations in Alg. Geom. w/ Macaulay 2* | 2002 | geometri-aljabar | Landasan-homologis-sempit: BGG/Koszul → $\Lambda^{\rm genap}(\mathbb C^5){=}16$ spinor-SO(10) §4.39d; Hilbert-series→$b_1$-Betti. Ranah-kontinu (nilai-tertipis). |

**Alat-baru-teridentifikasi untuk frontier-aktif:** Myrheim–Meyer (ukur-dimensi-kausal latar-bebas), Alon–Boppana/Cheeger (no-go-berteorema), Benjamini–Schramm (limit-graf-sparse-benar, koreksi-graphon).

---

## Ringkasan struktural

Tujuh-kategori di atas mencerminkan **arsitektur** Teori Idris:

1. **§A (delapan Lema)** adalah tulang-punggung-matematis — mengubah klaim-numerik jadi
   konsekuensi-teorema. Ini kategori dengan **densitas-kebaruan tertinggi**: setiap Lema
   punya batas-keberlakuan eksplisit yang mencegah overclaim.
2. **§B–C (filsafat + CDT/causal-set)** memposisikan Teori Idris di lanskap-riset — apa yang
   sudah-dikerjakan program-lain, dan di mana Teori Idris menyimpang/menambah.
3. **§D (kuantum)** menjangkar ranah-kuantum (R4a–c) yang lahir dari operator-spektral-sama
   yang melahirkan ruang-waktu — klaim "kemunculan-bersama" GR-QM, bukan penyatuan.
4. **§E (partikel/kosmologi)** adalah titik-temu dengan fenomenologi-terukur — prediksi
   falsifiabel ($n_s=5-d_s$, dispersi-GRB) yang bisa-diuji-lawan-data-nyata.
5. **§F** adalah satu-satunya rujukan-internal — bukti bahwa perumusan berasal dari
   sintesis-independen, bukan sekadar menyalin kerangka-lain.
6. **§G (audit-pustaka-eksternal)** adalah lapisan-verifikasi-mundur: enam-sumber (lima-unik)
   diaudit-CAEM untuk memetakan-mana yang **mengokohkan-fondasi** (Watrous/Zhao/Macaulay2 —
   bukti-baku untuk Lema-5/no-go/spinor), mana yang **menajamkan-frontier** (Guichard/Myrheim–Meyer,
   Hitchman/kait-uji), dan mana yang **mengkonfirmasi-arah** (makalah-Imajiner/$J{=}K_{\rm skew}$).
   Tak-satupun dukungan-fisika-langsung; audit-ini menegakkan disiplin-anti-overclaim secara-eksplisit.

**Catatan-kejujuran:** hampir semua tokoh-di-§B–E menyumbang **teorema-baku/kerangka-rujukan**
— kebaruan Teori Idris terletak pada **penerapan-ulang**-nya pada substrat-graf-informasi (SIG),
bukan pada penemuan-teorema-baru itu-sendiri. Delapan-Lema di §A adalah pengecualian yang paling-
dekat dengan kontribusi-matematis-orisinal (dalam arti *penjangkaran*, bukan penemuan-teorema).

*Sumber: pemindaian-penuh `docs/Teori_Idris_Makalah.md` v31 (art `852c73ba-3eab-4c33-9448-913a47382748`)
lintas Referensi [1]–[28] + sitasi-inline lintas-bagian.*