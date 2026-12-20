# Uji Front Lieb–Robinson: tepi gelombang D2 bulat dalam 2%, dan rasio 1,055 lama ternyata milik sebaran massa

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 1 klausul cacat rumusan (nilai F2 v1); 2 butir diselesaikan tidak buta (F2 v2; pemakaian $T=250$ untuk $p_\varepsilon=10^{-12}$ karena gerbang tepi gagal di $T=300$). Seluruh uji berlabel **tidak buta**, karena rasio front massa v4 sudah terlihat. Ditambah satu kegagalan jalan (bukan rumusan): proses keadaan (b) mati kehabisan memori saat dijalankan sejajar, lalu diulang sendirian dengan protokol yang sama.

*19 Desember 2026, 07:40 WITA. Atas "lanjut jalan pengembangan selanjutnya dari naskah PDF catatan kuliah" (06:47 WITA): arah R3 di `Telaah_Passarelli_InformasiKuantum_2026-12-19.md`. Beku:*

- tahap 1: v1 `8708b32c…` (tersalip), **v2 `24a63ee0…` (berlaku)**;
- **tahap 2 `de6139f6…`**.

*Ketiga berkas terunggah byte-identik. Belum dijahit ke dokumen master.*

## Abstrak

C10 (uji H-RW v4, proses D2) berstatus SEBAGIAN karena rasio front 99% kerucut 20° berhenti di $1{,}055$, sedikit di atas ambang $1{,}05$ PSI v1.1. Estimator itu mengukur **sebaran massa** gelombang. Batas Lieb–Robinson justru mengurung **tepi** pengaruh. Uji ini mengganti estimator dengan front-ε, yaitu jari-jari terjauh tempat peluang per sel masih $\ge p_\varepsilon$. Keduanya diukur pada simulasi yang sama ($L=150$, $T=300$) untuk dua keadaan awal.

**Hasil.**

1. **Front-ε isotrop dalam 2% dan terus membulat** pada kedua keadaan dan ketiga ambang. Untuk $p_\varepsilon=10^{-12}$: $1{,}052\to1{,}038\to1{,}023\to1{,}020\to1{,}016$ (keadaan a), $1{,}032\to1{,}027\to1{,}019\to1{,}014\to1{,}012$ (keadaan b), pada $T=100\ldots300$.
2. **Rasio massa 99% bergantung keadaan awal.** Keadaan a mengulang v4 ($1{,}0570$), tetapi keadaan acak b memberi $1{,}262$. Jadi angka $1{,}055$ lama adalah sifat keadaan awal, bukan sifat kerucut cahaya.
3. **Laju tepi turun menuju $2\kappa=0{,}3172$** (Proposisi 20): $r_\varepsilon/T$ untuk $p_\varepsilon=10^{-8}$ adalah $0{,}353\to0{,}326$ (a) dan $0{,}355\to0{,}325$ (b).

**Akibat.** Dengan estimator yang benar-benar dibatasi Lieb–Robinson, konjektur C-front ditopang (tidak buta). Apakah syarat front PSI VI′ boleh dibaca dengan estimator ini adalah **keputusan Pak Syams** lewat pra-registrasi baru, bukan pergeseran ambang uji lama.

## 1. Lema

**Lema 56 (kerucut tegas).** Satu langkah $U_{D2}$ menggeser amplitudo paling jauh $2\max_\tau|\tau T_m|=6{,}633$ satuan koordinat. Akibatnya $\langle y\rvert U^t\lvert x\rangle=0$ bila $|y-x|>6{,}633\,t$.

*Bukti.* $U_{D2}$ adalah komposisi dua pantulan; masing-masing memuat satu geseran $\pm\tau$ per flag (skrip v4: `roll` dengan $\tau$, lalu dengan $-\tau$). Panjang geser terbesar adalah $\max|\tau T_m|=3{,}317$ untuk himpunan 12 vektor $\tau$. Komposisi $t$ langkah dibatasi ketaksamaan segitiga. $\square$

*Status:* teorema; diperiksa F3. Batas ini benar tetapi **longgar sekitar 20 kali** terhadap laju fisis $2\kappa$. Kerucut "tegas" Lieb–Robinson untuk proses diskret memberi jaminan kausalitas, bukan laju cahaya.

**Konjektur 57 (tepi isotrop).** Untuk $p_\varepsilon$ tetap, $r_\varepsilon(\hat n,t)/t\to h(\hat n)=2\kappa$ untuk semua arah, sehingga rasio front-ε $\to1$.

*Dasar:* Proposisi 20 (supremum laju grup dicapai moda IR yang isotrop). *Status:* numerik internal (uji ini, tidak buta).

## 2. Gerbang

**Tahap 1 (v2 berlaku).**

| kode | kontrol | nilai diketahui | hasil |
|---|---|---|---|
| F1 | kulit bola sintetis, $p_\varepsilon=10^{-6}$ | rasio 1; $r=70{,}51$ | $1{,}0001$; $70{,}512$ |
| F2 v1 | kulit elipsoid 1,10 | 1,10 [salah rumus] | $1{,}0861$: **gagal** |
| F2 v2 (tidak buta) | sama | 1,0875 untuk estimator kerucut 20° | $1{,}0861$: lolos |
| F3 | L56, $t=1\ldots8$ | dukungan $\le6{,}633t$ | $3{,}32\ldots17{,}06$: lolos |

**Pelajaran F2.** Estimator kerucut 20° mengambil jari-jari terbesar di dalam kerucut, jadi ia **memampatkan anisotropi**: elipsoid 1,10 terbaca sebagai 1,087. Ini berlaku sama untuk semua angka v4.

**Gerbang tahap 2.**

| kode | syarat | hasil |
|---|---|---|
| K0 | keadaan a mengulang rasio massa v4 di $T=300$: $1{,}0570\pm0{,}001$ | $1{,}0570$: lolos |
| Knorm | $\lvert$norma $-1\rvert<10^{-4}$ | $8{,}7\times10^{-6}$; $1{,}8\times10^{-6}$: lolos |
| Ktepi | $r_\varepsilon$ ($10^{-12}$) di $T=300<101{,}07$ | $102{,}94$; $103{,}28$: **gagal** |

Akibat Ktepi gagal: titik $T=300$ untuk $p_\varepsilon=10^{-12}$ tidak sah. Vonis memakai $T=250$ (tidak buta), sama dengan penanganan G2 di v4.

## 3. Hasil

**Rasio front kerucut 20°** (maks/min atas 48 arah):

| $T$ | massa 99% (a) | massa 99% (b) | ε $10^{-8}$ (a/b) | ε $10^{-10}$ (a/b) | ε $10^{-12}$ (a/b) |
|---|---|---|---|---|---|
| 100 | 1,113 | 1,297 | 1,025 / 1,028 | 1,042 / 1,027 | 1,052 / 1,032 |
| 150 | 1,082 | 1,284 | 1,015 / 1,014 | 1,027 / 1,020 | 1,038 / 1,027 |
| 200 | 1,061 | 1,277 | 1,009 / 1,012 | 1,018 / 1,014 | 1,023 / 1,019 |
| 250 | 1,059 | 1,269 | 1,007 / 1,011 | 1,013 / 1,011 | 1,020 / 1,014 |
| 300 | 1,057 | 1,262 | 1,006 / 1,011 | 1,010 / 1,008 | 1,016\* / 1,012\* |

\* Gerbang tepi gagal; ditampilkan, tidak dipakai untuk vonis.

**Laju tepi** ($p_\varepsilon=10^{-8}$, maks/min atas arah, dibagi $T$), lawan $2\kappa=0{,}3172$:
- keadaan a: $0{,}353/0{,}344$ ($T=100$) turun ke $0{,}326/0{,}324$ ($T=300$);
- keadaan b: $0{,}355/0{,}345$ turun ke $0{,}325/0{,}322$.

**Dukungan tepat** ($p>0$): $83$ ($T=100$, a) jauh di bawah batas L56 ($663$). Pada $T\ge200$ dukungan memenuhi kotak periodik, tetapi amplitudo di sana di bawah ambang mana pun yang dipakai.

## 4. Vonis menurut aturan beku (tidak buta)

- **K1 (rasio $\le1{,}05$ untuk $10^{-10}$ dan $10^{-12}$, kedua keadaan): lolos.** $10^{-10}$ di $T=300$: $1{,}010$ / $1{,}008$. $10^{-12}$ di $T=250$: $1{,}020$ / $1{,}014$.
- **K2 (tidak naik dari $T=150$ ke $300$): lolos** pada kedua keadaan.

Dengan estimator yang dibatasi Lieb–Robinson, front proses D2 isotrop dalam 2% dan terus membulat. **Konjektur C-front ditopang** (tidak buta).

**Disiplin tiga cabang.**

- **Positif → konjektur lebih keras:** Konjektur 57. Uji yang lebih keras: rasio front-ε harus turun seperti $T^{-\alpha}$, dan laju tepi harus menuju $2\kappa$, pada kotak lebih besar dan keadaan awal lain.
- **Negatif (keluarga tertutup):** estimator massa 99% tidak layak sebagai ukuran isotropi kerucut, karena bergantung keadaan awal ($1{,}057$ lawan $1{,}262$).
- **Ambigu:** tidak ada yang tersisa di uji ini, selain ambang 1,05 yang memang keputusan postulat.

## 5. Kedudukan PSI VI′

Syarat PSI v1.1 §3 untuk menerapkan PSI VI′:
1. balistik: lolos ($z=0{,}9996$, v4);
2. dimensi intan kausal 3,85–4,15: lolos ($3{,}955$, v4);
3. rasio front $\le1{,}05$: tertahan di $1{,}055$ dengan estimator massa.

Uji ini menunjukkan estimator massa tidak mengukur kerucut. Dengan front-ε, syarat 3 terpenuhi ($\le1{,}02$).

**Yang harus diputuskan Pak Syams:** apakah syarat 3 dirumuskan ulang memakai front-ε, lewat pra-registrasi baru. Bila ya, PSI VI′ dapat diterapkan, dan Teorema 3+1 (§4.44) berdiri tanpa syarat front yang menggantung. Claude tidak menggeser ambang uji v4.

## 6. Batas

1. Satu ukuran kotak ($L=150$) dan $T\le300$ (ambang $10^{-12}$ sah sampai $T=250$).
2. Dua keadaan awal. Front-ε adalah batas bawah norma blok propagator, bukan norma operator penuh. Perbedaan faktor $O(1)$ pada amplitudo menggeser front sedikit saja, karena ekor di luar kerucut turun sangat cepat.
3. Presisi float32 (dikalibrasi di v4 G0). Ambang $10^{-12}$ dalam peluang setara $10^{-6}$ dalam amplitudo, masih di atas derau pembulatan.
4. Estimator kerucut memampatkan anisotropi (F2). Untuk ambang 1,05, anisotropi sejati elipsoid setara sekitar 1,06.

## 7. Usul jahitan (belum dikerjakan)

- **Neraca C10:** baris "front-ε (Lieb–Robinson)" dengan angka §3, vonis lolos (tidak buta), prereg `de6139f6`. Catatan pada baris v4: rasio massa bergantung keadaan awal.
- **Daftar Utang:** U-C-Front-VPS berubah menjadi "Konjektur 57 pada kotak besar"; utang lama (a) bukti analitik Proposisi 20 tetap.
- **Makalah:** §4.43 (Uji 4.43.6) mendapat catatan, dan §4.54 baru.
- **PSI v1.1 §3:** menunggu keputusan Pak Syams.

## Rujukan

1. G. Passarelli, arXiv:2612.28854, §15.6.1 (batas Lieb–Robinson; laju LR sebagai batas atas). Dibaca untuk bagian itu.
2. Dokumen Project: `PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md` (skrip, Proposisi 20, angka v4), `PSI_v1.1_Usulan_Revisi_Postulat.md` §3.

**Berkas:**
- hasil: `results/FrontLR_D2_hasil.json`;
- gambar: `results/front_LR_D2.png`;
- skrip: `.cache/lr/lr_front.py` (turunan `.cache/hrw_d2_f32.py`, langkah identik);
- gerbang: `.cache/lr/gates.json`.
