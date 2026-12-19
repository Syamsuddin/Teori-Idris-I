# Rancangan Uji Vakum Kopling Kuat pada kompleks sel $K_4$

*17 Desember 2026, 20:20 WITA. Atas "ya kerjakan" Pak Syams (20:04 WITA) untuk lintasan Q1 di `Telaah_ReverseEngineering_Unifisika_Putaran3_2026-12-17.md`. ~~**Status: rancangan.** Belum ada yang dibekukan~~ [tersalip 18 Des 2026 07:05 WITA: dibekukan dua tahap (tahap 1 v3 `90171141…`, tahap 2 `ab801082…`) dan dijalankan; hasil di `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md`. Akibat 46 di bawah tersalip sebagai pernyataan bentuk massa; P5(b), kriteria tanda untuk II, dan P6 diubah sebelum beku tahap 2.] Mengikuti `Daftar_Periksa_PraRegistrasi_2026-12-17.md` (beku dua tahap).*

> Catatan kesalahan (tahap rancangan): belum ada pembekuan, jadi belum ada adendum. Satu lema tergesa saya buang sesudah membaca sumber (§10, butir 1).

## Abstrak

Uji Massa menutup massa dari bahan yang ada dan menyisakan satu celah: pecah simetri spontan. Rancangan ini menguji celah itu pada titik yang paling murah dan paling tegas, yaitu batas kopling kuat elektrodinamika pada kompleks sel $K_4$, orde nol. Di batas itu soalnya menjadi elektrostatika murni: dari semua cara mengisi separuh dari 20 orbital per sel, mana yang energi listriknya terendah.

Kerja deduktif sudah memberi empat hasil tangan, yang semuanya masih harus dijatuhkan mesin:

1. **Lema 44 (kriteria tanda).** Pada graf bipartit berbobot mana pun, bila tiap muatan keadaan "satu subkisi penuh" (Néel) duduk di potensial bertanda sama dengan dirinya, keadaan itu minimum global yang tunggal. Ini memperumum batas Diamantini dkk. dari kisi kubik ke graf tak teratur.
2. **Lema 45.** Pada kompleks $K_4$ dengan fluks di ikatan insidensi dan bobot seragam, kriteria itu terpenuhi. Jadi vakum kopling kuatnya Néel: sel genap (simpul, muka) dan sel ganjil (sisi, ubin) terisi berbeda. Itu persis "bahan baru" yang dituntut Akibat 40, dan di sini ia lahir sendiri.
3. **Lema 42.** Fase itu mengizinkan **dua** suku diagonal, bukan satu: $S$ dan $R'$ (tanda $+,+,-,-$ menurut derajat sel). Akibat 40 perlu dipertajam.
4. **Akibat 46.** Kedua suku memang muncul. Potensial yang dirasakan simpul dan muka berbanding $19:1$ pada bobot seragam. Massa kembar terbelah menjadi pasangan skalar dan pasangan vektor, dan hukum energi–momentumnya tidak relativistik.

Jadi dugaan yang dibawa ke uji: **sumber pecah simetri ada, tetapi massa yang lahir bukan massa Dirac murni.** Yang masih buta: foton kontinum antar-jangkar (varian II), bobot sebanding panjang (varian I-$\ell$), dan spektrum eksitasi.

## 1. Yang dibaca

| sumber | bagian yang terbaca | cara baca |
|---|---|---|
| [Diamantini dkk. 1993](https://doi.org/10.1016/0550-3213%2893%2990003-8) (arXiv:hep-lat/9301014) | model, hukum Gauss, §3.1.1–3.2, §4 | ringkasan otomatis teks lengkap (ar5iv), tiga potong |
| [Berruto dkk. 1998](https://doi.org/10.1103/physrevd.57.5070) (arXiv:hep-lat/9710066) | §1 dan §2 sampai Pers. 2.50 | sama, dua potong |
| [Salmhofer–Seiler 1991](https://doi.org/10.1007/BF02352501) (belum dibaca utuh) | abstrak saja; ada ralat *CMP* 146 (1992) 637 yang belum dibuka | halaman penerbit |

Yang dipakai dari bacaan itu:

- **Model** (Diamantini dkk.): waktu kontinu, fermion *staggered*, $H=\tfrac{e^2}{2}\sum E^2+\sum t\,\psi^\dagger e^{iA}\psi+\text{h.c.}+$ suku magnet. Hukum Gauss $\nabla\!\cdot\!E+\psi^\dagger\psi-N_L/2=0$; pengurangan $N_L/2$ dibuat agar pembangkit gauge ganjil terhadap konjugasi muatan.
- **Satu rasa kisi** ($N_L=1$): energi Coulomb $\tfrac{e^2}{2}\rho\,(-\nabla^2)^{-1}\rho$ dibatasi dari bawah oleh $e^2/(32D)$ per situs (Pers. 62), dan batas itu dicapai tepat oleh $\rho(x)=\pm\tfrac12(-1)^{\sum x_i}$. Simetri kiral (geser satu situs) pecah; ini berlaku untuk semua $N_L$ ganjil di semua dimensi. QED kompak memberi sebaran muatan yang sama (§3.2).
- **Model Schwinger kisi** (Berruto dkk.): hukum Gauss $E_x-E_{x-1}+\psi^\dagger_x\psi_x-\tfrac12$ (Pers. 1.14); dua vakum, situs genap penuh atau situs ganjil penuh; energi orde nol $N/32$ (Pers. 2.25); celah orde nol $\tfrac14$ (sesudah Pers. 2.38).

Yang **tidak** jadi dibaca: makalah transisi tak-kompak ($\beta_c$). Rancangan ini tidak memakainya; ia baru diperlukan untuk uji lanjutan (§9).

## 2. Titik berdiri dari dokumen Project

- Kopling K-b dengan pengisian Bc: fase garis lurus antar-jangkar; transformasi gauge bekerja di jangkar tiap orbital (`PSI-SIG_UjiBocorKiralitas_K4`, §1). Bc memerlukan medan di dalam sel (U-Pengisian-Kanonik).
- V1 cakupan (a): vakum materi = laut Dirac terisi separuh, 10 dari 20 orbital per sel (PSI v1.1 §3c).
- Foton dinamis belum ada (U-Foton-Dinamis). **Uji ini harus memasang satu.**
- Lema 37: massa nol dilindungi $\{S,H_A\}=0$. Akibat 40: sumber massa harus memecah $S$ dan $\mathcal P$, menjaga $S\mathcal P$.
- Cacah insidensi kompleks $[10^3]$, per sel: 4 simpul, 6 sisi, 6 muka dekagon, 4 ubin. Tiap simpul di 3 sisi, tiap sisi punya 2 simpul dan terletak di 10 muka, tiap muka punya 10 sisi dan terletak di 2 ubin, tiap ubin punya 3 muka. Jadi ikatan per sel: 12 simpul–sisi, 60 sisi–muka, 12 muka–ubin; derajat $(3,12,12,3)$.

## 3. Model dan yang dipasang

Semua butir ini pasangan, bukan turunan dari PSI. Hasil uji bersyarat padanya.

- **M1. Foton dinamis rumusan Kogut–Susskind.** $H=\tfrac{g^2}{2}\,\mathcal E[E]+H_{\rm lompat}$; batas $g^2\to\infty$, orde nol. Lompatan tidak ikut di orde ini.
- **M2. Hukum Gauss dengan latar $\tfrac12$:** $\rho_x=n_x-\tfrac12$ di tiap orbital (didukung Lema 41).
- **M3. Tak-kompak:** fluks bernilai riil. Versi kompak tidak diuji.
- **M4. Tiga varian energi listrik**, sebagai variabel yang dipisah:
  - **I-1:** fluks di tiap ikatan insidensi, biaya sama: $\mathcal E=\sum_bE_b^2$.
  - **I-$\ell$:** sama, biaya sebanding panjang garis lurus antar-jangkar: $\mathcal E=\sum_b\ell_bE_b^2$ (bobot $w_b=1/\ell_b$).
  - **II:** medan kontinum, muatan titik di jangkar: $\mathcal E=\sum_{x\ne y}\rho_x\rho_y/(4\pi|\mathbf r_x-\mathbf r_y|)$. Ini yang paling dekat dengan K-b(Bc).

Dengan menyelesaikan hukum Gauss, energi orde nol adalah $E_C[\rho]=\tfrac{g^2}{2}\rho^{\mathsf T}G\rho$, $G=L_w^+$ (invers-semu Laplacian graf berbobot) untuk varian I dan inti Coulomb (jumlah Ewald) untuk varian II. Semua energi di bawah dalam satuan $g^2$ per sel primitif.

**Keadaan Néel:** $\rho^*=\tfrac12S$, $S=(-1)^{\rm derajat}$. Potensialnya $\varphi^*=G\rho^*$.

## 4. Lema rancangan

*Status semuanya: bukti tangan atau hitungan aljabar; belum dijatuhkan mesin pada $K_4$.*

**Lema 41 (netral lokal).** Di bawah V1, untuk setiap medan latar K-b, $\langle n_x\rangle=\tfrac12$ di tiap orbital. Jadi latar yang menetralkan vakum adalah $\tfrac12$ per orbital, dan itu satu-satunya latar yang ganjil terhadap konjugasi muatan $n\to1-n$.
*Bukti.* $C=(1-\operatorname{sgn}H_A)/2$. Karena $SH_AS=-H_A$, maka $S\operatorname{sgn}(H_A)S=-\operatorname{sgn}H_A$. $S$ diagonal, sehingga unsur diagonal $\operatorname{sgn}H_A$ sama dengan negatifnya sendiri, yaitu nol. $\square$

**Lema 42 (dua suku diagonal).** Dalam fase yang mempertahankan translasi, 24 rotasi, balik-waktu, dan $\mathcal PC$, tetapi memecah $\mathcal P$ dan $C$, potensial setempat yang diizinkan berdimensi dua: $V=\varphi_v(P_v-P_t)+\varphi_f(P_f-P_e)$. Pada delapan moda nol di $\Gamma$: $V=aS+bR'$, dengan $a=\tfrac12(\varphi_v+\varphi_f)$, $b=\tfrac12(\varphi_v-\varphi_f)$, $R'=\operatorname{diag}(+,+,-,-)$ menurut derajat. Pada kompleks kubik, translasi setengah-kisi menyamakan semua orbital sehingga $b=0$. Pada $K_4$ simpul (derajat 3) dan muka (derajat 12) tidak setara, jadi $b$ tak dilindungi.
*Bukti.* Tiap kelas sel satu orbit grup ruang, jadi potensial invarian adalah konstanta per kelas (empat angka). $C$ membalik tanda potensial setempat; $\mathcal P$ menukar simpul↔ubin dan sisi↔muka. Invarian $\mathcal PC$ menuntut $\varphi_t=-\varphi_v$, $\varphi_e=-\varphi_f$. Proyeksi ke moda nol mengikuti karena moda nol derajat $p$ hidup di sel berderajat $p$. $\square$

**Lema 43 (isi spin–rasa; hitungan aljabar pada $\Lambda(\mathbb R^3)$, run `run_zah0dhqv…`, bukan $K_4$).** Untuk $H=\Gamma\!\cdot\!\mathbf q+aS+bR'$, $\Gamma_i=i(e_i\wedge-\iota_i)$:
- di $\mathbf q=0$: energi $\pm(a+b)$ satu kali (derajat 0 dan 3, $j=0$) dan $\pm(a-b)$ tiga kali (derajat 1 dan 2, $j=1$);
- $b=0$: $E^2-q^2=a^2$ di semua cabang (relativistik, kembar);
- $b\ne0$: spektrum isotrop (sebaran antar-arah $2\times10^{-15}$), dua cabang transversal tetap $E^2-q^2=(a-b)^2$, dua cabang lain tidak tetap. Contoh $(a,b)=(1;0{,}3)$, $|q|=0{,}7$: $E^2-q^2=0{,}358;\ 0{,}49;\ 0{,}49;\ 1{,}822$.

Jadi bila $b\ne0$, isi bermassa bukan dua medan Dirac: ia pasangan skalar bermassa $|a+b|$ dan pasangan vektor bermassa $|a-b|$, dengan dispersi tak relativistik pada cabang campuran.

**Lema 44 (kriteria tanda).** Misalkan graf bipartit terhubung berbobot positif pada torus hingga, $\rho^*=\tfrac12S$ netral, $\varphi^*=L_w^+\rho^*$. Bila $S_x\varphi^*_x>0$ di semua simpul graf, maka untuk setiap $\rho$ dengan $\rho_x=\pm\tfrac12$ dan $\sum\rho=0$ berlaku $\rho^{\mathsf T}L_w^+\rho\ge\rho^{*\mathsf T}L_w^+\rho^*$, dengan kesamaan hanya pada $\rho=\pm\rho^*$.
*Bukti.* Tulis $u=S\varphi^*>0$, $D=\operatorname{diag}(2u)$, $Q=SL_wS$ (Laplacian tak-bertanda, unsurnya tak negatif). Dari $L_w\varphi^*=\rho^*$: $Qu=\tfrac12\mathbf 1=D^{-1}u$. Matriks $B=D^{1/2}QD^{1/2}$ tak negatif dan tak tereduksi, dengan vektor eigen positif $D^{-1/2}u$ bernilai eigen 1; menurut Perron–Frobenius itu jari-jari spektralnya dan tak merosot. Maka $Q\preceq D^{-1}$, sehingga $L_w\preceq D^{-1}$. Untuk $\rho$ netral, $\rho^{\mathsf T}L_w^+\rho=\max_x(2x^{\mathsf T}\rho-x^{\mathsf T}L_wx)\ge\max_x(2x^{\mathsf T}\rho-x^{\mathsf T}D^{-1}x)=\rho^{\mathsf T}D\rho=\tfrac14\operatorname{tr}D=\rho^{*\mathsf T}\varphi^*$. Kesamaan menuntut $SD\rho$ di ruang eigen Perron, yaitu $\rho=\pm\rho^*$. $\square$
*Catatan.* Pada graf teratur $u$ konstan dan lema ini kembali ke batas Diamantini dkk. (Pers. 62). Kriterianya cukup, tidak perlu.

**Lema 45 (Néel pada kompleks $K_4$, varian I).** Dengan bobot $w_{ve}=w_{ft}=1$ dan jumlah bobot sepuluh ikatan sisi–muka di satu sisi $=W$:
$$\varphi_v=\tfrac16-\tfrac1{12W},\qquad\varphi_f=\tfrac1{12W},\qquad\varphi_e=-\varphi_f,\qquad\varphi_t=-\varphi_v .$$
Kriteria tanda terpenuhi tepat bila $W>\tfrac12$. Untuk I-1 ($W=10$): fluks $\tfrac16,\tfrac1{60},\tfrac16$ pada ketiga kelas ikatan; $\varphi_v=\tfrac{19}{120}$, $\varphi_f=\tfrac1{120}$; $E_C=\tfrac{41}{120}$ per sel; **Néel minimum global tunggal**.
*Bukti.* Potensial konstan per kelas (simetri), jadi fluks di ikatan $b$ adalah $w_b$ kali beda potensial kelas. Hukum Gauss di simpul: $3(\varphi_v-\varphi_e)=\tfrac12$. Di sisi: $2(\varphi_v-\varphi_e)+W(\varphi_f-\varphi_e)=\tfrac12$, jadi $\varphi_f-\varphi_e=\tfrac1{6W}$. Antisimetri $\mathcal PC$ menutup sistemnya. Lalu Lema 44. $\square$

**Akibat 46 (bentuk massa orde nol).** *[Tersalip 18 Des 2026 sebagai pernyataan bentuk massa: potensial di bawah memuat suku diri yang konstan untuk fermion tanpa spin; diganti $\beta'$, Lema 46 naskah hasil. Rumus nisbah potensial energi tetap benar (P3 lolos). Hasil: $\beta'=1{,}405$ pada I-1, bukan $1/19$.]* Di varian I, nisbah potensial Hartree
$$\frac{\varphi_f}{\varphi_v}=\frac1{2W-1}.$$
Massa murni $mS$ ($b=0$) hanya pada $W=1$. Pada I-1 nisbahnya $1/19$, yaitu $b/a=0{,}9$. Saya tidak melihat alasan untuk $W=1$; angka itu dicatat di sini supaya tidak dipasang belakangan.

*Catatan tangan (belum diuji).* $S\mathcal P$ membalik tanda $R'$ sama seperti $S$, jadi Lema 39 (tanpa girotropi) tampaknya tetap berlaku di fase ini.

## 5. Tahap 1: gerbang (yang dibekukan lebih dulu)

Hanya kontrol. Tak ada besaran energi $K_4$ yang dihitung di tahap ini.

| kode | objek kontrol dan nilai yang diketahui | jenis | ambang | untuk apa |
|---|---|---|---|---|
| G1 | kompleks kubik, I-1: $E_C=\tfrac1{96}$ per orbital (Diamantini Pers. 62, $D=3$); $\lvert\varphi\rvert=\tfrac1{24}$ di semua kelas, nisbah $=1$; sertifikat (§6) nol hanya di Néel; cari-habis 1 sel (70 susunan) memberi Néel tunggal | teorema | $10^{-10}$ | penduga energi, potensial, nisbah; kontrol "nisbah tepat 1" |
| G2 | cincin Schwinger $N=16$: $E_C=N/32$; celah lompat satu ikatan $=\tfrac14$ (Berruto Pers. 2.25, 2.38) | nilai literatur | $10^{-10}$ | penduga eksitasi |
| G3 | kontrol negatif. Graf 8 simpul: genap $\{0,1,2,4\}$, ganjil $\{3,5,6,7\}$; ikatan $(0,3),(1,3),(2,3),(4,5),(4,6),(4,7)$ berbobot 1 dan $(0,5)$ berbobot $0{,}01$. Versi berkala: sel yang sama, ikatan antarsel $(7\to1')$ berbobot $0{,}01$ | dugaan tangan: Néel **bukan** minimum | cari-habis harus memberi bukan-Néel dengan selisih $>1$; kriteria tanda harus gagal; sertifikat harus negatif $<-10^{-3}$ | kepekaan: alat harus bisa berkata "bukan Néel" |
| G4 | jumlah Ewald: tetapan Madelung NaCl $1{,}7475645946$ dan CsCl $1{,}7626747731$ (arXiv:2612.10574, Pers. 151 dan 154) | nilai literatur | $10^{-8}$; bebas dari parameter pembagi Ewald sampai $10^{-10}$ | penduga varian II |
| G5 | aljabar Lema 43 dijalankan ulang di bawah beku | identitas (uji kode) | $10^{-10}$; pada $(1;0{,}3)$, $\lvert q\rvert=0{,}7$ sebaran $E^2-q^2>0{,}1$ | pembacaan nisbah sebagai isi spin–rasa |
| G6 | Lema 41 pada kompleks kubik: diagonal $C=\tfrac12$ | identitas (uji kode) | $10^{-12}$ | hukum Gauss M2 |
| G7 | pencari cadangan (pendinginan tiruan, tukar pasangan, 32 awal acak): pada kubik $2\times2\times2$ menemukan Néel di $\ge16$ awal; pada G3 berkala menemukan energi di bawah Néel | kemampuan alat | seperti tertulis | hanya dipakai bila sertifikat gagal |
| G8 | uji kering: seluruh kode tahap 2 dijalankan utuh pada kompleks kubik untuk I-1, I-$\ell$, II; tiap klausul menghasilkan angka. Pada II, jangkar kubik membentuk kisi NaCl, jadi energinya harus cocok dengan G4 | uji kering | $10^{-8}$ | Daftar Periksa §4 |
| G9 | geometri $K_4$, **posisi dan cacah saja**: 20 jangkar; ikatan (12, 60, 12); derajat (3, 12, 12, 3); jarak terkecil antar-jangkar $>0{,}05$. Panjang ikatan **tidak** dicetak di tahap ini, supaya P4 tetap buta | pemeriksaan premis | cacah harus tepat; bila jarak $\le0{,}05$ varian II tidak dijalankan | premis Lema 45; kelayakan II |

Catatan kalibrasi: "NaCl adalah susunan termurah pada kisi kubik" **tidak** dipakai sebagai gerbang karena saya tidak punya rujukan terperiksa untuknya; hasilnya di G8 dilaporkan sebagai pengamatan.

## 6. Tahap 2: ramalan (draf; dibekukan hanya sesudah semua gerbang lolos)

Draf ini dibekukan tanpa perubahan isi. Yang ditambahkan saat beku hanya sha256 tahap 1 dan hasil gerbangnya.

**Sertifikat dual.** $M(\mathbf q)=G(\mathbf q)-D$, $D_x=\varphi^*_x/\rho^*_x$. Bila $M(\mathbf q)\succeq0$ di seluruh zona (di $\mathbf q=0$: pada subruang netral) dan nolnya hanya moda Néel, maka Néel minimum global tunggal untuk semua supersel. Kisi: $16^3$ ditambah 2000 titik acak (I); $12^3$ ditambah 500 acak (II).

| kode | ramalan | jenis | wilayah sah | titik gugur |
|---|---|---|---|---|
| P0 | diagonal $C=\tfrac12$ pada $K_4$ | identitas (uji kode) | semua $\mathbf q$ | $>10^{-12}$: kode salah |
| P1 | I-1: fluks $\tfrac16,\tfrac1{60},\tfrac16$; $\varphi=(\tfrac{19}{120},-\tfrac1{120},\tfrac1{120},-\tfrac{19}{120})$ untuk (simpul, sisi, muka, ubin); $E_C=\tfrac{41}{120}$ | teorema bersyarat, angka tangan | orde nol, tak-kompak | selisih $>10^{-10}$: Lema 45 atau cacah saya salah |
| P2 | I-1 dan I-$\ell$: Néel minimum global tunggal. (a) sertifikat $\lambda_{\min}\ge-10^{-9}$, nol hanya di Néel; (b) cari-habis 1 sel (184.756 susunan): celah ke susunan berikutnya $>10^{-9}$ | teorema bersyarat (I-1); ramalan (I-$\ell$: kriteria tanda terpenuhi) | semua supersel | ada susunan berenergi $\le$ Néel: Lema 44/45 gugur |
| P3 | I, bobot $(1,r,1)$, $r=2^k$, $k=-8..8$: kriteria tanda terpenuhi tepat untuk $k\ge-4$ ($r>\tfrac1{20}$); nisbah $\varphi_f/\varphi_v=1/(20r-1)$ | teorema bersyarat | $k\ge-4$ | selisih $>10^{-9}$. Untuk $k\le-5$ tak ada ramalan: nasib Néel dilaporkan (cari-habis dan G7) |
| P4 | I-$\ell$: $\lvert\varphi_f\rvert/\lvert\varphi_v\rvert\in(0{,}09;\ 0{,}34)$ | ramalan numerik buta | orde nol | di luar rentang: dugaan geometri saya salah; $\lvert\ln\rvert\le0{,}05$: massa murni, kejutan |
| P5 | II: (a) Néel minimum global tunggal (sertifikat; bila gagal, cari-habis 1 sel dan G7 pada $2\times2\times2$); (b) $\lvert\varphi_f\rvert/\lvert\varphi_v\rvert\in(0;\ 0{,}9)$ | ramalan numerik buta | orde nol; hanya bila G9 mengizinkan | (a) ada susunan lebih rendah: Néel gugur di II; (b) di luar rentang |
| P6 | biaya balik satu orbital per kelas dan celah lompat per kelas ikatan, tiap varian | deskriptif | — | hanya kepositifan (ikut P2) |
| P7 | $\varphi_t=-\varphi_v$, $\varphi_e=-\varphi_f$; potensial konstan per kelas di bawah 24 rotasi | identitas (uji kode) | varian dengan bobot simetris $\mathcal P$ | $>10^{-10}$: kode atau simetri bobot. Bila panjang ikatan I-$\ell$ ternyata tak simetris $\mathcal P$ (diperiksa di tahap 2), hal itu dilaporkan dan klausul ini tak dipasang untuk I-$\ell$ |

Kepekaan klausul nisbah: kontrol bernilai tepat 1 (G1) dan nilai tangan $1/19$ (P1) mengapit rentangnya.

## 7. Aturan vonis (dibekukan bersama tahap 2)

**Vonis A, vakum.**
- I lolos (P1, P2) dan II Néel: *vakum Néel kokoh terhadap pilihan foton.* Sumber pecah simetri ada di teori sendiri, bersyarat pada M1–M3.
- I lolos, II bukan Néel: *bergantung pilihan foton* (sebagian); U-Foton-Dinamis yang memutuskan. Orde yang muncul di II dilaporkan.
- II "tak terbantah tanpa sertifikat": dicatat sebagai numerik internal tanpa bukti global.
- P1 atau P2 gagal pada I-1: lema tangan saya salah. Berhenti, laporkan, tak ada vonis fisika.

**Vonis B, bentuk massa** (pada varian yang vakumnya Néel).
- $\lvert\ln(\varphi_f/\varphi_v)\rvert>0{,}05$ di semua varian: *massa spontan orde nol bukan $mS$ murni.* Entri neraca gugur untuk "massa Dirac murni dari vakum Néel $K_4$ pada orde nol"; catatan pada A36 bahwa di fase ini kembar terbelah $2+6$, dengan harga hilangnya dispersi relativistik.
- $\le0{,}05$ di suatu varian: varian itu memberi massa murni. Hasil positif, dinaikkan menjadi konjektur dan diuji lebih keras.

## 8. Yang sudah terlihat dan yang tidak buta

- Angka P1 dan P3 diturunkan tangan dari cacah insidensi. Itu ramalan yang sah (ditulis sebelum mesin menghitung), tetapi bukan kejutan: yang diuji adalah benar-tidaknya penurunan saya.
- Lema 43 sudah dihitung pada aljabar luar (bukan $K_4$); G5 hanya pengulangan di bawah beku.
- Nilai $\chi$ foton terinduksi ($0{,}05$–$0{,}08$) sudah terlihat di Uji Massa. Uji ini tidak memakainya.
- Belum ada energi, potensial, atau jarak $K_4$ yang dihitung mesin untuk uji ini.

## 9. Sesudah uji (disiplin tiga cabang)

- **Vonis A positif:** uji yang lebih keras adalah ambang ketakstabilan pada kopling berhingga: $g_c^2$ dan nisbah $b/a$ **di ambang**, tempat massa kecil. Di sanalah Vonis B benar-benar menentukan nasib Q1. Makalah $\beta_c$ dibaca utuh sebelum itu.
- **Vonis B negatif:** satu keluarga mekanisme tertutup (massa Dirac murni lewat orde muatan setempat). Yang tersisa: orde ikatan (suku tukar), atau bobot dengan $W=1$ yang harus punya alasan dari PSI.
- **Bergantung foton:** tak ditafsirkan; menunggu U-Foton-Dinamis.

## 10. Batas dan catatan jujur

1. Saya sempat menulis lema "QED kompak mustahil pada kompleks ini karena paritas derajat". Diamantini dkk. §3.2 menunjukkan fluks kompak boleh bergeser pecahan ($\pm1/4D$). Lema itu saya buang sebelum masuk rancangan; versi kompak dinyatakan tak diuji.
2. Orde nol saja. Jauh di dalam kopling kuat semua 20 orbital bermassa seukuran $g^2$; hubungan dengan "dua medan Dirac bermassa kecil" hanya ada di dekat ambang, yang belum diuji.
3. Ketiga varian energi listrik adalah pilihan saya. Tak satu pun diturunkan dari PSI.
4. Lema 42 hanya mencakup potensial setempat. Orde pada ikatan belum ditelaah.
5. Sumber luar dibaca lewat ringkasan otomatis teks lengkap, bukan teksnya sendiri. Nomor persamaan dan angka perlu dicocokkan ke makalah sebelum dikutip di dokumen master.
6. Varian I menaruh medan gauge di 84 ikatan per sel, lebih banyak dari foton kontinum. Moda tambahannya belum diperiksa.

## Rujukan

1. M. C. Diamantini, P. Sodano, E. Langmann, G. W. Semenoff, *Nucl. Phys. B* 406 (1993) 595–630, [doi](https://doi.org/10.1016/0550-3213%2893%2990003-8). DOI diperiksa 17 Des 2026.
2. F. Berruto, G. Grignani, G. W. Semenoff, P. Sodano, *Phys. Rev. D* 57 (1998) 5070–5083, [doi](https://doi.org/10.1103/physrevd.57.5070). DOI diperiksa.
3. M. Salmhofer, E. Seiler, *Commun. Math. Phys.* 139 (1991) 395–431, [doi](https://doi.org/10.1007/BF02352501) (belum dibaca utuh). DOI diperiksa.
4. Tetapan Madelung: arXiv:2612.10574 (Pers. 151, 154), dibaca lewat cuplikan hasil telusur; arXiv:2003.03721 memberi angka yang sama sampai enam desimal.
