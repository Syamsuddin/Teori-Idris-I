# Uji D2: satu kerucut cahaya sama dengan satu metrik

*17 Desember 2026. Naskah hasil uji. Keputusan arah: Pak Syams menyetujui D2 (satu proses Hodge–Dirac untuk seluruh kompleks) dengan D4 sebagai pesaing, 17 Des 2026 10:35 WITA. Pra-registrasi `prereg_D2_satuKerucut_2026-12-17`, sha256 `663f94182370549151f582570d75177468122e362a95eb0e80b9be7f9ff9b417`, dibekukan 2026-12-17T02:38:29Z (UTC). Salinan byte-identik: `claude/prereg_D2_satuKerucut_2026-12-17.json`. Induk: `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md`, `Telaah_Unifisika_AturanGerak_D_2026-12-17.md`. Belum dijahit ke dokumen master.*

## Abstrak

Opsi D2 menggerakkan semua sektor kristal $K_4$ (simpul, sisi, muka, ubin) dengan satu operator Hodge–Dirac berbobot. Tiga hasil. **(1)** Sifat kompleks rantai ($d_1d_0=0$, $d_2d_1=0$) memisahkan sektor skalar dan foton tanpa campuran, sehingga kesamaan laju tidak otomatis. Ia setara dengan **satu relasi bobot**, $w_0w_2/w_1^2=1/64$ (Lema 16). **(2)** Bobot kombinatorik dari normalisasi derajat (jalan Szegedy, B1) memberi foton empat kali lebih cepat dari skalar (Lema 17); prinsip ini tertutup. **(3)** Bobot geometris, yaitu bintang Hodge dari realisasi standar kristal (B3), memenuhi relasi itu **tepat**: $w_0=1$, $w_1=4$, $w_2=1/4$. Kedua sektor berlaju 1, selisihnya $10^{-7}$, di bawah ambang $10^{-6}$. Ramalan buta yang menopangnya, bahwa luas vektor tiap dekagon tepat $\sqrt8$, lolos sampai $10^{-12}$. Kesimpulannya, di Teori Idris **satu kerucut cahaya sama dengan satu metrik**: semua sektor sepakat soal laju bila semua membaca geometri dari realisasi standar yang sama. Realisasi itu kanonik, jadi D2-B3 bebas parameter. Utang yang tersisa adalah langkah waktu diskret uniter yang membawa bobot itu.

## 1. Objek

- Kompleks $[10^3]$ kristal $K_4$: $V:E:F:C=4:6:6:4$ per sel, operator $d_0,d_1,d_2$ Bloch. Gerbang $\max|d_2d_1|=1{,}1\times10^{-15}$; ubin bertanda direkonstruksi ulang (4 kelas).
- Realisasi standar (barisentrik): volume sel $V=4$, $|r_e|^2=1/2$, konvensi translasi Uji J1.
- **D2 berbobot:** bobot diagonal seragam per lapis sel, $w_0,w_1,w_2$ (transitivitas menjamin satu bobot per lapis). Sektor skalar $\omega^2=(w_1/w_0)L_0$; sektor foton $\omega^2=(w_2/w_1)\,\mathrm{eig}(d_1^\dagger d_1)$.
- **B1:** jalan Szegedy pada graf bendera genap–ganjil, dengan bintang ternormalisasi derajat: simpul 3; sisi $2+10=12$; muka $10+2=12$; ubin 3.
- **B3:** bintang Hodge yang lolos uji tambalan (medan konstan berenergi benar): $w_0=V/4$, $w_1=3V/\sum_e|r_e|^2$, $w_2=3V/\sum_f|A_f|^2$, dengan $A_f$ luas vektor dekagon.

## 2. Lema

**Lema 16 (teorema).** Pada operator Hodge–Dirac berbobot diagonal mana pun di kompleks ini, sektor 0-bentuk dan sektor transversal 1/2-bentuk tidak bercampur. Laju IR keduanya sama bila dan hanya bila $w_0w_2/w_1^2=1/64$.

*Bukti.* $M^\dagger M$ berblok diagonal karena blok silangnya memuat $d_1d_0=0$ (cek numerik: $9\times10^{-18}$). Dari Lema 15, $L_0\simeq q^2/4$, jadi $c_s^2=(w_1/w_0)/4$. Dari Lema 14, $c^2_{\rm foton,mentah}=16$, jadi $c_p^2=16\,w_2/w_1$. Samakan keduanya. $\square$

**Lema 17 (teorema; diturunkan sebelum pembekuan, tidak buta).** Di bawah B1, $\theta=2\arcsin\sigma$, dengan $\sigma_s=\sqrt{L_0}/6$ dan $\sigma_p=\omega_{\rm mentah}/12$. Maka laju skalar $1/6$, foton $2/3$, rasio 4.

**Lema 18 (teorema bersyarat).** Di bawah B3, $c_s=c_p=1$ eksak di IR.
*Bukti.* Untuk gelombang bidang transversal panjang-gelombang besar, energi listrik $w_1\sum_e(\mathbf a\cdot r_e)^2=w_1|\mathbf a|^2\sum|r_e|^2/3$. Energi magnetik $w_2\sum_f((\mathbf q\times\mathbf a)\cdot A_f)^2=w_2|\mathbf q\times\mathbf a|^2\sum|A_f|^2/3$, memakai isotropi O dan teorema Stokes eksak untuk medan linear: fluks lewat poligon tertutup sama dengan $\mathbf B\cdot A_f$. Dengan bobot B3 kedua faktor sama dengan $V$, jadi $c_p=1$. Analog untuk skalar. $\square$ Syarat: Stokes berlaku untuk dekagon miring (benar, karena luas vektor terdefinisi untuk poligon tertutup) dan $\sum A_fA_f^T$ isotrop (R2).

## 3. Hasil

| | ramalan beku | hasil | vonis |
|---|---|---|---|
| R1 (buta) | $\lvert A_f\rvert^2=8$ untuk keenam dekagon | $8{,}000000000000$ (keenamnya) | **lolos** |
| R2 (buta) | $\sum A_fA_f^T=16\,I$ | $16\,I$ eksak | **lolos** |
| R3 (buta) | dengan bobot B3 dari geometri, laju foton = laju skalar = 1, selisih $<10^{-6}$ | skalar $0{,}99999998$, foton $0{,}99999990$, selisih $9{,}7\times10^{-8}$ | **lolos** |
| R4 (pemeriksaan Lema 17) | rasio B1 = 4 | percobaan pertama: rasio 1, **salah pilih cabang** (lihat bawah); sesudah perbaikan: $3{,}9999998$ | Lema 17 benar |

**Bobot B3 terhitung:** $w_0=1$, $w_1=4$, $w_2=1/4$; $w_0w_2/w_1^2=0{,}015625=1/64$ tepat.

**Catatan kesalahan dan perbaikan (aturan 3).** Pada percobaan pertama R4, kode memilih cabang "foton" sebagai nilai singular terkecil di antara vektor berbobot muka. Ruang muka memuat dua jenis moda: foton ($\mathrm{im}\,d_1$) dan moda ubin ($\mathrm{im}\,d_2^\dagger$), dan kode mengambil moda ubin. Perbaikannya memakai proyeksi eksplisit ke kedua subruang; perbaikan ini dirancang sesudah melihat hasil, jadi **tidak buta**. Hasil sampingannya: di bawah B1, sektor ubin (bentuk-3) berlaju persis sama dengan sektor skalar ($1/6$), cerminan dualitas kompleks dual-diri. Basis $\mathrm{im}\,d_2^\dagger$ di sel perbaikan memakai 3 dari 4 vektor; pemisahan tetap bersih (sebaran laju $10^{-8}$), tetapi dicatat.

## 4. Pembahasan

1. **"Satu kerucut cahaya" kini punya bentuk yang tepat di Teori Idris.** Bukan tuntutan tambahan, melainkan akibat dari satu prinsip: semua lapis sel membaca bobotnya dari realisasi geometris yang sama. Ini padanan diskret dari gagasan relativitas bahwa semua medan melihat satu metrik. Realisasi standar kristal $K_4$ kanonik (Kotani–Sunada: posisi yang meminimalkan energi), jadi tidak ada angka yang disetel.
2. **Prinsip kombinatorik murni tidak cukup.** Normalisasi derajat (B1), yang paling "informasi-minimal", memberi rasio 4. Ini hasil negatif yang menutup satu keluarga: penghitungan tetangga saja tidak menetapkan metrik.
3. **Konsistensi silang.** Angka $|A_f|^2=8$ yang diramalkan dari Lema 14 (aljabar $d_1$) cocok tepat dengan geometri realisasi standar. Aljabar kompleks sel dan geometri kristal saling mengunci.
4. **D4 tidak lagi dibutuhkan sebagai penyelamat.** Foton komposit tetap hipotesis pesaing yang sah, tetapi kesamaan laju sudah tercapai tanpa itu.

## 5. Sisa utang dan keputusan berikutnya

1. **Langkah waktu diskret (keputusan postulat).** Lema 18 berlaku untuk waktu kontinu. PSI VI′ menuntut proses uniter lokal tanpa parameter dengan langkah diskret. Jalan Szegedy biasa memaksa bobot B1, jadi perlu varian yang membawa bobot B3. Calon paling dekat: **Szegedy berbobot**, dengan peluang transisi bendera sebanding bobot Hodge. Bebas parameter karena bobotnya geometris; ramalan utamanya kesamaan laju dalam waktu diskret.
2. **Gerbang jalan Grover.** D2 mengubah dinamika sektor simpul. Laju skalar tidak lagi $1/\sqrt6$ langkah per langkah (di B1 menjadi $1/6$), jadi hasil yang bersandar pada jalan Grover (C10, eksponen $z$, intan kausal, Uji J1) harus diperiksa ulang di bawah proses baru. Struktur pita (trio spin-1, simpul di P) bergantung pada $\lambda(A)$ dan karena itu diperkirakan bertahan; laju dan waktu-tempuh tidak.
3. **Utang yang diwarisi dari QCA.** Proses linear hanya memberi medan bebas; interaksi belum turun dari prinsip.

## 6. Usulan entri (belum dijahit; keputusan Pak Syams)

| kode usulan | isi | status |
|---|---|---|
| A-baru | Lema 16: kesamaan laju antarsektor setara satu relasi bobot | teorema |
| B-baru | Bobot kombinatorik B1 (Szegedy, derajat bendera): rasio laju foton/skalar 4 | gugur sebagai prinsip satu kerucut |
| A-baru | Bobot Hodge realisasi standar B3: $w_0w_2/w_1^2=1/64$ tepat, satu kerucut $c=1$ (R1–R3, prereg `663f9418`) | lolos (teorema + numerik) |
| postulat | "Semua sektor membaca bintang Hodge dari realisasi standar" sebagai pelengkap PSI VI′ | usulan; keputusan Pak Syams |
| catatan | percobaan pertama R4 salah pilih cabang; diperbaiki, tidak buta | jejak |

## 7. Batas

- Lema 18 untuk waktu kontinu; versi waktu diskret belum dibangun.
- Kesamaan laju diuji hanya untuk sektor skalar, foton, dan ubin; sektor fermion (bila kelak lewat Dirac–Kähler) belum.
- B3 memakai uji tambalan, bukan pengukuran panjang atau luas dual secara langsung. Itu pilihan definisi yang standar dalam kalkulus eksterior diskret, dan tetap satu pilihan.
- Hanya kristal bebas tanpa interaksi.

## 8. Rekaman

- Pra-registrasi: `run_tzvknepp0tw9psb63s1g6ajcn2`.
- R1–R4: `run_s6d05717ywh6j8epbrjdbmmzbm` (`D2_hasil.json`); perbaikan R4: `run_g6nfrv7b0hjkqh13jzgeeb1saq`.
- Kompleks: `run_9bj5vaex8s2jw9tq3z01p52rke`; Lema 14–15: `run_t4wyeh25m6dwgad3xqpwhap057`.
- M. Szegedy, FOCS 2004 (jalan bipartit; B1). T. Kotani, T. Sunada (realisasi standar; dirujuk lewat PSI-0, tidak dibaca ulang).
