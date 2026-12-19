# Uji Kopling Kuat pada kompleks sel $K_4$: vakum memecah simetri sendiri, tetapi massanya bukan massa Dirac murni

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 6 klausul cacat rumusan (semuanya tertangkap sebelum tahap 2: 1 oleh gerbang, 4 oleh uji kering, 1 rumus pengecek); 1 butir diselesaikan tidak buta (parameter alat G7). Ditambah 1 galat kode (invers-semu), diperbaiki sebelum gerbang dinilai.

*18 Desember 2026, 07:05 WITA. Atas permintaan Pak Syams (06:44 WITA): "lanjutkan, kerjakan uji kopling kuat K4". Rancangan: `Rancangan_UjiKoplingKuat_K4_2026-12-17.md`. Beku dua tahap menurut `Daftar_Periksa_PraRegistrasi_2026-12-17.md`:*

- tahap 1 v1 `fc8994b2…` (06:48, tersalip), v2 `938adc2d…` (06:52, tersalip), **v3 `90171141…` (06:54, berlaku)**;
- **tahap 2 `ab801082…` (06:55)**, dibekukan sebelum besaran energi $K_4$ dihitung.

*Keempat berkas terunggah byte-identik. Belum dijahit ke dokumen master.*

## Abstrak

Uji Massa (A36, B35) menutup massa dari bahan yang ada dan menyisakan satu celah: pecah simetri spontan. Uji ini memeriksa celah itu pada batas kopling kuat elektrodinamika di kompleks sel $K_4$, orde nol. Di batas itu soalnya elektrostatika: dari semua cara mengisi separuh dari 20 orbital per sel, mana yang energi listriknya terendah. Tiga pilihan energi listrik diuji terpisah: fluks di ikatan berbobot sama (I-1), fluks di ikatan berbobot kebalikan panjang (I-$\ell$), dan medan kontinum Coulomb (II).

**Hasil 1 (vakum).** Di ketiga varian, vakumnya keadaan Néel: simpul dan muka terisi, sisi dan ubin kosong. Ia minimum global tunggal untuk semua supersel. Untuk I-1 dan I-$\ell$ ini teorema (Lema 44 dengan kriteria tanda terpenuhi); untuk II, numerik internal (sertifikat dual pada 2228 titik momentum). Jadi bahan yang dituntut Akibat 40 lahir sendiri dari foton teori ini, apa pun pilihan fotonnya di antara ketiganya.

**Hasil 2 (bentuk massa).** Potensial satu-partikel di vakum itu memberi dua suku, $aS+bR'$, bukan satu. Besaran penentunya $\beta'=1{,}405$ (I-1), $1{,}248$ (I-$\ell$), $0{,}598$ (II); massa Dirac murni berarti $\beta'=1$. Ketiganya di luar $[0{,}95;\ 1{,}05]$, jadi menurut aturan beku: **massa spontan orde nol bukan massa Dirac murni**. Kembar terbelah menjadi pasangan skalar dan pasangan vektor dengan nisbah massa $\beta'$.

**Catatan yang membatasi vonis.** $\beta'$ jatuh di kedua sisi 1 (I di atas, II di bawah). Pada pindai bobot (deskriptif), $\beta'$ melintasi 1 di antara $r=1/8$ dan $r=1/4$. Jadi massa murni tidak terlarang secara struktur; ia memerlukan penyetelan satu parameter.

## 1. Model

Semua butir di bawah adalah pasangan, bukan turunan dari PSI; hasilnya bersyarat padanya.

- **M1.** Foton dinamis rumusan Kogut–Susskind, batas $g^2\to\infty$, orde nol (tanpa lompatan).
- **M2.** Hukum Gauss dengan latar $\tfrac12$: $\rho_x=n_x-\tfrac12$ (Lema 41).
- **M3.** Tak-kompak.
- **Varian energi listrik:** I-1 $\mathcal E=\sum_bE_b^2$; I-$\ell$ $\mathcal E=\sum_b\ell_bE_b^2$; II medan kontinum dengan inti $1/4\pi r$, muatan titik di jangkar Bc, syarat batas tinfoil.

Energi orde nol per sel: $E_C=\tfrac12\rho^{\mathsf T}G\rho$ dengan $G=L_w^+$ (I) atau jumlah Ewald (II), satuan $g^2=1$. Keadaan Néel $\rho^*=\tfrac12S$.

## 2. Lema

**Lema 41 (netral lokal).** Di bawah V1, $\langle n_x\rangle=\tfrac12$ untuk setiap medan latar K-b.
*Bukti* di rancangan §4. *Status:* teorema. *Uji:* P0, simpangan $7{,}1\times10^{-15}$.

**Lema 42 (dua suku diagonal).** Dalam fase yang mempertahankan translasi, rotasi, balik-waktu, dan $\mathcal PC$ tetapi memecah $\mathcal P$, potensial setempat pada moda nol berbentuk $aS+bR'$. Pada kompleks kubik $b=0$ oleh translasi setengah kisi; pada $K_4$ $b$ tidak dilindungi.
*Status:* teorema (rancangan §4).

**Lema 43 (isi spin–rasa).** Untuk $H=\Gamma\cdot\mathbf q+aS+bR'$, energi di $\mathbf q=0$ adalah $\pm(a+b)$ sekali (derajat 0 dan 3) dan $\pm(a-b)$ tiga kali (derajat 1 dan 2). Untuk $b\ne0$ dispersinya tidak relativistik.
*Status:* hitungan aljabar, diulang di bawah beku (G5: simpangan $\le7\times10^{-15}$).

**Lema 44 (kriteria tanda).** Pada graf bipartit berbobot positif, bila $S_x\varphi^*_x>0$ di semua simpul, Néel minimum global tunggal di antara semua susunan netral $\pm\tfrac12$.
*Bukti* Perron–Frobenius, rancangan §4. *Status:* teorema. Kriteria ini hanya bermakna bila $G$ memuat suku diri (varian I); untuk II tidak dipakai (§5, butir 3).

**Lema 45 (Néel pada $K_4$, varian I).** Dengan bobot $(1,r,1)$ pada kelas ikatan (simpul–sisi, sisi–muka, muka–ubin) dan $W=10r$:
$$\varphi_v=\tfrac16-\tfrac1{12W},\qquad\varphi_f=\tfrac1{12W},\qquad\varphi_e=-\varphi_f,\qquad\varphi_t=-\varphi_v .$$
Kriteria tanda terpenuhi tepat bila $W>\tfrac12$.
*Status:* teorema. *Uji:* P1, P3.

~~**Akibat 46 (bentuk massa orde nol).** Nisbah $\varphi_f/\varphi_v=1/(2W-1)$ adalah nisbah suku massa; $1/19$ pada I-1.~~ *[Tersalip 18 Des 2026, sebelum beku tahap 2: $\varphi$ memuat interaksi muatan dengan dirinya. Untuk fermion tanpa spin, suku diri $\tfrac12G_{xx}\rho_x^2=\tfrac18G_{xx}$ konstan dan tidak masuk potensial satu-partikel. Sebagai pernyataan potensial energi, rumus nisbahnya tetap benar dan lolos uji P3. Bentuk massa diganti Lema 46.]*

**Lema 46 (potensial satu-partikel orde nol).** Pada keadaan hasil-kali Néel, potensial satu-partikel orbital $x$ adalah
$$\varphi'_x=\sum_{y\ne x}G_{xy}\rho^*_y=\varphi_x-G^{\rm ruang}_{xx}\rho^*_x ,$$
dengan $G^{\rm ruang}_{xx}$ fungsi Green kisi di titik asal (rerata zona Brillouin dari $[L(\mathbf q)^{-1}]_{xx}$). Suku massa pada moda nol: $a=\tfrac14[(\varphi'_v-\varphi'_t)+(\varphi'_f-\varphi'_e)]$, $b=\tfrac14[(\varphi'_v-\varphi'_t)-(\varphi'_f-\varphi'_e)]$. Massa murni $mS$ berarti
$$\beta'\equiv\frac{\varphi'_f-\varphi'_e}{\varphi'_v-\varphi'_t}=1 .$$
Rumus lewat selisih ini kebal terhadap pergeseran konstanta potensial, sehingga berlaku juga untuk II.
*Bukti.* $E=\tfrac12\sum_{x,y}G_{xy}\rho_x\rho_y$. Suku $x=y$ bernilai $\tfrac12G_{xx}(n_x-\tfrac12)^2=\tfrac18G_{xx}$ karena $n_x^2=n_x$, jadi konstan. Matriks kerapatan keadaan hasil-kali diagonal, sehingga suku tukar di luar diagonal nol. Turunan energi terhadap $n_x$ dengan suku diri dibuang adalah $\varphi'_x$. Proyeksi ke moda nol mengikuti Lema 42; selisih membuang konstanta. $\square$
*Status:* teorema (medan rata-rata Hartree–Fock untuk keadaan hasil-kali, eksak pada orde nol).

## 3. Gerbang tahap 1 (v3, semua lolos)

| kode | kontrol | hasil |
|---|---|---|
| G1 | kubik I-1: $E_C=1/96$ per orbital, $\lvert\varphi\rvert=1/24$, sertifikat, cari-habis 70 | selisih $5\times10^{-18}$ dan $6\times10^{-17}$; sertifikat: 1 nol di $q=0$, 0 di lain; minimum 2 susunan (±Néel), celah $0{,}0417$ |
| G2 | cincin Schwinger $N=16$: $E_C=N/32$, celah lompat $\tfrac14$ | selisih $1{,}1\times10^{-16}$ dan $6\times10^{-16}$; celah relaksasi $0{,}21875=\tfrac14-\tfrac1{2N}$ |
| G3 | kontrol negatif | Néel $50{,}75$ lawan minimum $0{,}75$; kriteria tanda gagal; $\lambda_{\min}=-101$ |
| G4 | Madelung NaCl, CsCl | $1{,}7475645946$ dan $1{,}7626747731$ (selisih $3\times10^{-11}$); sebaran $\alpha$ $6\times10^{-16}$ |
| G5 | aljabar Lema 43 | simpangan $\le7\times10^{-15}$; sebaran $E^2-q^2=1{,}46$ |
| G6 | Lema 41 pada kubik | $2{,}2\times10^{-15}$ |
| G7 | pencari cadangan | kubik 26/32 awal menemukan Néel, 0 di bawahnya; G3 berkala 32/32 turun di bawah Néel ($202\to5{,}9$) |
| G8 | uji kering kubik (I-1, I-$\ell$, II) | semua klausul berangka; II memberi $-M_{\rm NaCl}/2\pi$ tepat |
| G9 | geometri $K_4$ | 20 jangkar; ikatan (12, 60, 12); derajat (3, 12, 12, 3); jarak terkecil $>0{,}05$ |
| G10 | fungsi Green kubik di titik asal $=W_s/2=0{,}2527310098$ | $0{,}2527308591$ (selisih $1{,}5\times10^{-7}$) |
| G11 | $\beta'=1$ pada kubik (I-1, II) | $1+9\times10^{-16}$; $1$ |

**Riwayat tahap 1.**

- **v1 (06:48 WITA):** G7 gagal, 14 dari 32 awal (ambang 16) dengan 4000 langkah. Jumlah langkah tidak tertulis di berkas beku.
- **v2 (06:52 WITA):** langkah ditulis 20.000, ambang tetap. Ini satu-satunya butir yang disetel sesudah melihat hasil (kalibrasi alat). G1–G9 lolos.
- **v3 (06:54 WITA):** uji kering G8 membuka cacat di draf ramalan (§5), sehingga G10 dan G11 ditambahkan.

Pada putaran pertama v1 juga ada galat kode: `numpy.linalg.pinv` bawaan tidak membuang nilai eigen nol Laplacian supersel, sehingga energi Néel kubik $2\times2\times2$ keluar $0{,}67029$, bukan $2/3$. Diganti invers-semu berbasis nilai eigen.

Rumus Gamma yang saya tulis di G10 sebagai pengecek ternyata memberi $1{,}5163860592=3W_s$, bukan $W_s$. Nilai acuan gerbang ($W_s/2$) benar; hanya rumus pengeceknya yang salah atribusi.

## 4. Hasil tahap 2 pada $K_4$

| kode | ramalan | hasil | vonis |
|---|---|---|---|
| P0 | diag $C=\tfrac12$ | $7{,}1\times10^{-15}$ | lolos (uji kode) |
| P1 | I-1: fluks $\tfrac16,\tfrac1{60},\tfrac16$; $\varphi=(\tfrac{19}{120},-\tfrac1{120},\tfrac1{120},-\tfrac{19}{120})$; $E_C=\tfrac{41}{120}$ | $0{,}1583333$; $\mp0{,}0083333$; $0{,}3416667$; fluks tepat; selisih $\le6\times10^{-16}$ | lolos |
| P2 | I-1, I-$\ell$: Néel minimum global tunggal | sertifikat: $\lambda_{\min}\ge-5\times10^{-17}$, 1 nol di $q=0$, 0 di 6095 titik lain. Cari-habis 184.756 susunan: minimum tepat ±Néel, celah $0{,}0295$ (I-1), $0{,}0224$ (I-$\ell$) | lolos |
| P3 | nisbah $1/(20r-1)$; kriteria tepat untuk $k\ge-4$ | selisih $\le6\times10^{-14}$ di 17 nilai $k$; kriteria benar tepat untuk $k\ge-4$ | lolos |
| P4 | I-$\ell$: $\varphi_f/\varphi_v\in(0{,}09;\ 0{,}34)$ | $0{,}1548$ | lolos |
| P5a | II: Néel minimum global (sertifikat) | $\lambda_{\min}=-1{,}7\times10^{-17}$, 1 nol di $q=0$, 0 di 2227 titik lain; cari-habis: minimum ±Néel, celah $0{,}0871$ | lolos (numerik internal) |
| P5b | II: $\beta_{II}\in(0;\ 0{,}9)$ | $0{,}5985$ | lolos |
| P6 | celah lompat (deskriptif) | I-1: $\tfrac13$ (ve, ft), $0{,}483$ (ef). I-$\ell$: $0{,}118$; $0{,}452$–$0{,}484$. II, pindah Coulomb terdekat: $0{,}107$ (ve, ft, $d=0{,}354$), $0{,}160$ (fe, $d=0{,}935$). Semua positif | — |
| P7 | potensial konstan per kelas, antisimetri | sebaran $\le3\times10^{-15}$, antisimetri $\le1{,}1\times10^{-16}$ di ketiga varian; panjang ikatan ve dan ft sama ($0{,}35355=\ell/2$) | lolos (uji kode) |
| **P8** | $\beta'\notin[0{,}95;\ 1{,}05]$ di semua varian Néel | **I-1: $1{,}4053$; I-$\ell$: $1{,}2475$; II: $0{,}5985$** | **lolos** |

**Angka penunjang $\beta'$.**

| varian | $G_{xx}$ simpul/ubin | $G_{xx}$ sisi/muka | $\varphi'_v$ | $\varphi'_f$ | $a$ | $b$ |
|---|---|---|---|---|---|---|
| I-1 | $0{,}38321$ | $0{,}11017$ | $-0{,}03327$ | $-0{,}04675$ | $-0{,}04001$ | $+0{,}00674$ |
| I-$\ell$ | $0{,}16025$ | $0{,}08839$ | $-0{,}02910$ | $-0{,}03630$ | $-0{,}03270$ | $+0{,}00360$ |
| II | — | — | $-0{,}20837$ | $-0{,}12471$ | $-0{,}16654$ | $-0{,}04183$ |

Konvergensi $G_{xx}$: selisih mentah $N=48$ ke $64$ sebesar $9\times10^{-5}$ sebelum ekstrapolasi. Galat sesudah ekstrapolasi pada kontrol kubik $1{,}5\times10^{-7}$, jauh di bawah yang diperlukan untuk ambang 5%.

**Pindai bobot (P3, $\beta'$ deskriptif, tidak dibekukan sebagai ramalan).**

| $k$ ($r=2^k$) | −8 | −7 | −6 | −5 | −4 | −3 | −2 | −1 | 0 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kriteria tanda | × | × | × | × | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Néel minimum? | tidak | tidak | tidak | ya | ya | ya | ya | ya | ya | ya | ya | ya |
| $\beta'$ | −0,54 | −0,28 | 0,05 | 0,38 | 0,69 | 0,95 | 1,15 | 1,31 | 1,41 | 1,50 | 1,52 | 1,53 |

Untuk $k\le-5$ nasib Néel ditentukan cari-habis satu sel dan pencari cadangan $2\times2\times2$. Di $k=-5$ Néel masih minimum walau kriteria tanda gagal; kriteria itu memang cukup, tidak perlu. Di $k\le-6$ susunan lain lebih rendah (selisih $0{,}052$; $0{,}557$; $1{,}608$ per sel pada satu sel). $\beta'$ naik monoton dan melintasi 1 di antara $k=-3$ dan $k=-2$, di wilayah yang vakumnya Néel.

## 5. Perubahan dari draf rancangan (sebelum tahap 2)

Uji kering (G8) membuka lima perubahan. Semuanya dibekukan di tahap 2 sebelum besaran $K_4$ dihitung:

1. Besaran bentuk massa diganti $\beta'$ (Lema 46). Akibat 46 tersalip.
2. P5(b) memakai selisih, karena potensial Ewald hanya terdefinisi sampai konstanta.
3. Kriteria tanda tidak dipakai untuk II. Terlihat di uji kering: NaCl "gagal kriteria" padahal minimum.
4. P6 didefinisikan ulang. "Biaya balik satu orbital" dibuang karena melanggar netralitas.
5. P8 ditulis sebagai klausul eksplisit.

## 6. Vonis menurut aturan beku

**Vonis A (vakum): "vakum Néel kokoh terhadap pilihan foton", bersyarat M1–M3.**
- I-1: teorema (Lema 44 dan 45, kriteria terpenuhi), diperiksa mesin.
- I-$\ell$: teorema bersyarat pada potensial yang dihitung eksak (kriteria tanda terpenuhi, $\min S\varphi=0{,}0079$).
- II: numerik internal. Sertifikat pada kisi momentum hingga, tanpa kriteria analitik.

**Vonis B (bentuk massa): "massa spontan orde nol bukan $mS$ murni".**
- Usul entri neraca gugur: "massa Dirac murni lahir otomatis dari vakum Néel $K_4$ orde nol".
- Usul catatan pada A36: di fase ini kembar terbelah menjadi pasangan skalar (derajat 0 dan 3, massa $\lvert a+b\rvert$) dan pasangan vektor (derajat 1 dan 2, massa $\lvert a-b\rvert$), dengan nisbah massa $\beta'$.

## 7. Tafsir (disiplin tiga cabang)

**Cabang positif: Vonis A.** Ini temuan terkuat sejak Uji Massa. Celah "pecah simetri spontan" yang dicatat di Lema 37 ternyata terisi: foton teori ini sendiri, pada kopling kuat, memilih vakum yang membedakan sel kristal dari sel dual. Konjektur yang dinaikkan: vakum Néel bertahan sampai kopling berhingga, dan ada ambang $g_c^2$ tempat ia runtuh. Uji yang lebih keras: model efektif orde $t^2/g^2$ dan letak ambangnya.

**Cabang negatif: Vonis B.** Satu keluarga mekanisme tertutup: massa Dirac murni tidak keluar otomatis dari orde muatan setempat pada orde nol. Tetapi penutupnya lemah, karena dua alasan:
- $\beta'$ ada di kedua sisi 1 menurut pilihan foton;
- pada pindai bobot ia melintasi 1.

Jadi yang tertutup adalah "otomatis", bukan "mungkin".

**Yang belum diuji dan menentukan nasib Q1.** Bentuk massa di dekat ambang kopling, tempat massanya kecil. Orde nol hanya memberi massa seukuran $g^2$ (di sini $0{,}03$–$0{,}21\,g^2$ dalam satuan kisi).

## 8. Batas

1. Orde nol saja. Lompatan, dispersi, dan ambang kopling belum dihitung.
2. Tak-kompak saja. Versi kompak tidak diuji.
3. Ketiga varian energi listrik adalah pilihan saya. Tak satu pun diturunkan dari PSI. I menaruh 84 derajat kebebasan foton per sel, lebih banyak dari foton kontinum.
4. Sertifikat dihitung pada kisi momentum hingga ($16^3+2000$ untuk I, $12^3+500$ untuk II). Untuk I, Lema 44 membuat sertifikat tidak diperlukan. Untuk II, momentum di antara titik grid tidak dibuktikan; $\lambda_{\min}$ di luar $q=0$ adalah $2{,}5\times10^{-5}$, positif tetapi kecil, karena moda Néel di dekat $q=0$ berkelakuan $\propto q^2$.
5. II memakai syarat batas tinfoil. Susunan bermomen dipol per supersel bergantung pada pilihan itu.
6. Lema 46 adalah medan rata-rata Hartree–Fock untuk keadaan hasil-kali. Itu eksak pada orde nol, tetapi pembacaan $a,b$ sebagai massa Dirac (Lema 43) hanya bermakna di dekat ambang, saat lompatan tidak kecil.
7. Literatur dibaca lewat ringkasan otomatis teks lengkap (rancangan §1). Nomor persamaan perlu dicocokkan sebelum dikutip di makalah.

## 9. Usul jahitan (belum dikerjakan)

- **Neraca:**
  - A37 (lolos): vakum kopling kuat orde nol $K_4$ = Néel, tiga varian foton. Teorema (I) dan numerik internal (II), bersyarat M1–M3.
  - B36 (gugur): massa Dirac murni otomatis dari vakum Néel orde nol.
- **Register:** Lema 41–46; Akibat 46 tersalip.
- **Daftar Utang:**
  - U-Massa-Materi-Bermuatan mendapat jalan (d), pecah simetri spontan: sumber ada, bentuk belum.
  - U-Foton-Dinamis: pilihan foton kini mempengaruhi bentuk massa ($\beta'$ di kedua sisi 1).
  - U-Hierarki-Massa: massa kecil hanya di dekat ambang.
- **Makalah:** §4.50.

## Rujukan

1. M. C. Diamantini, P. Sodano, E. Langmann, G. W. Semenoff, *Nucl. Phys. B* 406 (1993) 595–630, [doi:10.1016/0550-3213(93)90003-8](https://doi.org/10.1016/0550-3213%2893%2990003-8). Dipakai untuk batas Coulomb orde nol (Pers. 62) dan rumusan Hamilton.
2. F. Berruto, G. Grignani, G. W. Semenoff, P. Sodano, *Phys. Rev. D* 57 (1998) 5070–5083, [doi:10.1103/physrevd.57.5070](https://doi.org/10.1103/physrevd.57.5070). Dipakai untuk energi vakum dan celah orde nol model Schwinger kisi (G2).
3. M. Salmhofer, E. Seiler, *Commun. Math. Phys.* 139 (1991) 395, [doi:10.1007/BF02352501](https://doi.org/10.1007/BF02352501) (belum dibaca utuh). Hanya latar.
4. Tetapan Madelung: arXiv:2612.10574 (Pers. 151, 154). Nilai integral Watson kubik sederhana $W_s=0{,}5054620197$ dari pengetahuan baku, dicocokkan mesin (G10).

**Berkas hasil:** `results/KoplingKuat_gerbang_v3.json`, `KoplingKuat_K4_I.json`, `KoplingKuat_K4_P3.json`, `KoplingKuat_K4_II.json`. Kode: `.cache/kuat_lib.py` (di ruang kerja, bukan Project).
