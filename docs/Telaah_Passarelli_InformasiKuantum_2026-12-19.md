# Telaah: arah Teori Idris dari *Physical Principles of Quantum Information* (Passarelli, arXiv:2612.28854)

*19 Desember 2026, 05:10 WITA. Atas permintaan Pak Syams: "Cari arah teori Idris dari pdf terlampir". Usulan arah, bukan hasil uji. Tidak ada yang dibekukan, tidak ada dokumen master yang diubah.*

## 0. Apa buku ini

Catatan kuliah tingkat magister, 334 halaman, Desember 2026, lisensi CC BY 4.0. Isinya pengantar baku: keadaan dan pengukuran, saluran dan persamaan Lindblad, lintasan kuantum, persiapan keadaan (adiabatik, kontradiabatik, disipatif), stabilizer dan *magic*, keterjeratan banyak-benda, jaringan tensor.

Tidak ada klaim fisika baru, dan tidak ada yang tentang gravitasi, graf spektral, atau elektrodinamika kisi. Jadi nilainya bagi Idris adalah **alat dan kriteria**, bukan teori target.

**Yang dibaca:** daftar isi lengkap; Bab 15 utuh (hal. 248–260); §10.10–10.12 (Kibble–Zurek); §12.9–12.10 (celah Liouville). Bab lain hanya lewat daftar isi.

## 1. Arah yang muncul, diurutkan menurut nilai

### R1 (terkuat). Kibble–Zurek pada vakum Néel → masalah dinding domain

**Sambungan.** Uji Kopling Kuat (18 Des) menemukan vakum Néel dengan **dua** keadaan dasar setara, ±Néel (P2: minimum tepat 2 susunan). Itu pecah simetri **diskret** $\mathbb Z_2$.

**Dari buku (§10.11).**
- Melewati titik kritis kontinu dengan laju berhingga, sistem "membeku" pada panjang korelasi $\hat\xi\sim\tau_Q^{\nu/(1+z\nu)}$.
- Kerapatan cacat yang tertinggal $n_{\rm ex}\sim\tau_Q^{-d\nu/(1+z\nu)}$.
- Ini hukum penskalaan, bukan peluang eksak, dan berlaku bila transisinya kontinu.

**Akibat bagi Idris [penilaian + literatur].** Bila alam semesta dini melewati $g_c$, wilayah-wilayah memilih +Néel atau −Néel secara mandiri, dipisahkan **dinding domain**.
- Ini masalah lama: pecah simetri diskret menghasilkan dinding domain yang energinya akhirnya mendominasi alam semesta, bertentangan dengan kosmologi Big Bang baku (Zel'dovich–Kobzarev–Okun 1974).
- Jalan keluar baku: simetri diskret itu juga pecah **tegas** dalam jumlah kecil, sehingga dinding tidak stabil.

Dengan tegangan dinding berorde skala kisi ($\sim g^2/\ell^2$), masalahnya ekstrem bagi Idris.

**Titik gugur yang dapat dibekukan.** Bila $\mathbb Z_2$ (±Néel) eksak di Idris dan transisi kontinu, ramalannya dinding domain berskala Planck, yang **gugur terhadap data**, kecuali ada pemecah tegas.

Calon pemecah dari dalam program: sektor panah waktu ($K_{\rm skew}$) atau sudut kiral $\theta$ (Q3). Jadi R1 mengubah Q3 dari "pilihan" menjadi "keharusan".

**Bonus.** Dinding antara $+mS$ dan $-mS$ memuat moda fermion tak bermassa yang terikat (mekanisme Jackiw–Rebbi [baku, belum diperiksa]). Dalam ruang 3D dinding itu 2D, jadi modanya 2+1 dimensi, **bukan** kiralitas 3+1. Kaitan ke U-Kiralitas-Cermin lemah; jangan dibesar-besarkan.

**Uji pertama yang murah.** Apakah ±Néel benar-benar berhubungan oleh simetri eksak teori (S, translasi, atau $\mathcal P$)? Itu hitungan aljabar.

### R2. Hukum luas di fase Néel bertentangan dengan C12

**Dari buku (§15.3).** Keadaan dasar bercelah mengikuti hukum luas; keterjeratan terkumpul di dekat batas.

**Ketegangan [hitung tangan].** C12 (Uji Entropi Vakum) mengunci $\ell/\ell_P=1{,}00$–$1{,}11$ lewat $\eta=0{,}250$–$0{,}311$, dihitung dari **laut Dirac bebas** (V1). Tetapi vakum Néel orde nol adalah keadaan hasil-kali, jadi entropi keterjeratannya **nol**. Koreksi baru muncul pada orde $t^2/g^2$.

Jadi $\eta$, dan bersamanya $G$ serta $\ell/\ell_P$, bergantung pada rezim kopling. V1 (laut Dirac bebas) dan vakum kopling kuat tidak bisa dipegang sekaligus tanpa menyebut di rezim mana alam berada.

**Titik gugur.** Bila $\eta(g)$ turun jauh di bawah $0{,}25$ di rezim yang memberi massa, C12 tidak lagi memberi $\ell\approx\ell_P$; hipotesis H-$\ell$ kembali menjadi anggapan bebas.

**Uji.** $\eta$ sebagai fungsi kopling, dengan teori gangguan orde $t^2/g^2$ pada kompleks $K_4$. Murah, dan memakai ulang kode Uji Entropi.

### R3. Lieb–Robinson sebagai definisi front yang benar (U-C-Front-VPS)

**Dari buku (§15.6.1).**
- Batas Lieb–Robinson mengurung pengaruh di dalam kerucut efektif, dengan ekor yang mengecil eksponensial.
- Laju $v_{LR}$ adalah **batas atas**. Korelasi, dukungan operator, dan keterjeratan bisa menyebar lebih lambat.

**Sambungan.** C10 berstatus "sebagian" karena front H-RW $1{,}055$ melampaui ambang $1{,}05$. Estimator front berbasis sebaran massa gelombang mencampur ekor dengan front.

Usul: ukur front dengan **norma komutator** (atau OTOC) antar-operator lokal dengan ambang $\varepsilon$, yaitu objek yang memang dibatasi Lieb–Robinson. Untuk proses waktu diskret D2 (jangkauan berhingga per langkah), kerucut bahkan **tegas**, tanpa ekor. Jadi ada teorema yang bisa dibuktikan: front ≤ jangkauan × langkah.

Status: alat ukur, bukan fisika baru. Uji ulang C10 dengan estimator ini berlabel tidak buta (hasil lama sudah terlihat).

### R4. Celah Liouville dan keadaan gelap: penurunan V1 lewat atraktor (U-Isi-Vakum)

**Dari buku (§12.3, §12.9–12.10).**
- Dinamika disipatif dapat menyiapkan keadaan sasaran sebagai atraktor tunggal.
- Waktu persiapan diatur oleh celah Liouville, $t_{\rm mix}\sim\Delta_L^{-1}\ln(C/\varepsilon)$.
- Ketahanan terhadap gangguan $\sim\eta/\kappa$.
- Bagian 12.6 memperingatkan bahwa "gelap" tidak sama dengan "disiapkan secara tunggal".

**Gagasan [penilaian].** V1 kini postulat. Ia bisa diturunkan bila ada generator Lindblad **lokal** yang dibangun dari graf, dengan V1 (atau Néel) sebagai satu-satunya keadaan stasioner. Pembenarannya: "informasi minimal" sebagai atraktor dinamika, bukan pilihan.

**Harga.** Disipasi berarti lingkungan; PSI VI′ uniter murni. Ini postulat baru, bukan penurunan, kecuali lingkungannya bagian dari graf. Arah panah waktu juga ikut (B23 menutup pembawa difusif, bukan dinamika Lindblad). Nilainya sedang dan spekulatif.

### R5 (rendah). Stabilizer, *magic*, dan transisi akibat pengukuran

- *Magic* (Bab 14) memberi ukuran kuantitatif "jauh dari stabilizer". Bisa dipakai menajamkan "informasi minimal" secara operasional, tetapi belum ada jembatan ke graf $K_4$.
- Transisi keterjeratan akibat pengukuran (§15.9) memerlukan pengukuran berulang yang tak ada di PSI.

Dicatat, tidak diusulkan.

### R6 (alat). MPS dan DMRG

Berguna untuk uji dekat ambang kopling (lanjutan Q1) bila direduksi ke rantai kuasi-1D. Untuk kompleks 3D penuh, diagonalisasi eksak klaster kecil dan teori gangguan lebih realistis.

## 2. Urutan yang diusulkan

1. **R1, langkah aljabar:** apakah ±Néel berhubungan oleh simetri eksak, dan apakah ada pemecah tegas di bahan yang ada. Bila $\mathbb Z_2$ eksak tanpa pemecah, catat sebagai pertentangan terbuka dengan kosmologi.
2. **R2:** $\eta(g)$ orde $t^2/g^2$. Menentukan apakah C12 dan vakum Néel cocok.
3. **R3:** estimator front Lieb–Robinson untuk U-C-Front-VPS (tidak buta).
4. R4 ditunda sampai Pak Syams memutuskan apakah disipasi boleh masuk postulat.

## 3. Batas

- Buku ini buku ajar. Klaim yang dipakai (Kibble–Zurek, hukum luas, Lieb–Robinson, celah Liouville) adalah hasil baku yang ia rujuk, bukan temuannya.
- Masalah dinding domain diperiksa lewat cuplikan hasil telusur (beberapa makalah yang merujuk Zel'dovich–Kobzarev–Okun), bukan makalah aslinya. Jackiw–Rebbi dari pengetahuan baku, belum diperiksa.
- Sifat transisi Néel di $K_4$ (kontinu atau orde pertama) belum diketahui. Kibble–Zurek hanya berlaku bila kontinu; bila orde pertama, dinding tetap terbentuk lewat nukleasi gelembung, tetapi penskalaannya lain.
- Pernyataan "entropi Néel orde nol = 0" benar untuk keadaan hasil-kali. Besar koreksinya belum dihitung.

## Rujukan

1. G. Passarelli, *Physical Principles of Quantum Information — Lecture Notes*, arXiv:2612.28854 (Des 2026), berkas dilampirkan Pak Syams. Dibaca: daftar isi, Bab 15, §10.10–10.12, §12.9–12.10.
2. Ya. B. Zel'dovich, I. Yu. Kobzarev, L. B. Okun, JETP (1974/75). Hanya dirujuk lewat cuplikan: arXiv:gr-qc/0005122, arXiv:1811.03077, arXiv:1102.4611.
3. Dokumen Project: `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md`, `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md` (C12), makalah §4.43 (C10, Proposisi 4.43.7).
