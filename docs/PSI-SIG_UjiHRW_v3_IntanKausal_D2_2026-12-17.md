# Uji H-RW v3: intan kausal di ruang nyata untuk proses D2-diskret

*17 Desember 2026. Pra-registrasi `prereg_HRW_v3_D2diskret_2026-12-17.json`, sha256 `0292e680ad4a3042994e4e44753d0da4f74e177821f5d445cc757ada0e98161d`, dibekukan 03:21 UTC sebelum simulasi. Induk: C10 (H-RW v2, prereg `93998250`; ambangnya dipakai ulang tanpa diubah) dan `PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md` (prereg `65e62002`).*

## Abstrak

Satu gelombang dilepas dari satu simpul kristal $K_4$, lalu dibiarkan berevolusi di bawah uniter D2-diskret (84 bendera per sel, tanpa parameter bebas). Pertanyaannya: apakah daerah yang dicapainya dari waktu ke waktu membentuk intan kausal berdimensi $1+3$?

Hasil:
- Sebaran balistik: $z=1{,}003$.
- Dimensi intan: $d=3{,}868$, masuk jendela lolos $[3{,}85;\,4{,}15]$. Kemiringan lokal naik menuju 4 ($3{,}69\to3{,}83\to3{,}91$).
- Front belum cukup bulat: rasio jari-jari front maks/min $=1{,}076$, di atas ambang lolos $1{,}05$ tetapi di bawah ambang gugur $1{,}15$.

**Vonis menurut aturan: SEBAGIAN.** Uji ulang tidak buta memisahkan variabel. Anisotropi front D2 turun dengan waktu ($1{,}151\to1{,}076$ dari $T=60$ ke $166$), sedangkan Grover mendatar sekitar $1{,}05$. Dengan estimator yang sama, Grover sendiri juga di atas $1{,}05$.

## 1. Rancangan

- **Uji utama:** $U_{D2}$ pada torus $\mathbb Z_{80}^3$ sel, $T\le166$ langkah. Panjang ini dipilih agar jari-jari front setara Grover pada $T=129$, karena laju D2 $2\kappa=0{,}317$ lebih lambat dari $1/\sqrt6=0{,}408$. Keadaan awal: bintang genap simpul 0.
- **Kontrol kuantum:** jalan Grover. Ia dibangun sebagai Szegedy simpul–sisi dengan $P=1/3$, $Q=1/2$, yang identik dengan koin Grover ditambah tukar-busur. Ukuran $L=144$, $T\le129$, sama seperti v2.
- **Kontrol klasik:** jalan acak sederhana pada simpul.
- **Estimator (rekonstruksi; kode v2 tidak tersedia):**
  - $N_{99}(t)$ = banyak situs terkecil yang memuat 99% massa.
  - $V(T)=\sum_{t\le T}N_{99}(t)$.
  - $d$ = kemiringan $\log V$ terhadap $\log T$ pada $[T_\max/2,T_\max]$.
  - $z$ dari $R_\text{rms}$.
  - Rasio front: 48 arah, kerucut 20°, jari-jari 99%.

## 2. Gerbang

| gerbang | syarat | hasil | status |
|---|---|---|---|
| G0 uniter | $\lvert\text{norma}-1\rvert<10^{-10}$ | D2 $4{,}9\times10^{-14}$; Grover $6{,}0\times10^{-15}$ | lolos |
| G1 kalibrasi Grover (simpul) | $z=1{,}006\pm0{,}03$; $d=3{,}805\pm0{,}06$ | $z=1{,}004$; $d=3{,}836$ | lolos |
| G1 kalibrasi klasik (simpul) | $z=2{,}0\pm0{,}1$; $d=2{,}49\pm0{,}08$ | $z=2{,}000$; $d=2{,}494$ | lolos |
| G2 tanpa lilitan torus | massa tepi $<10^{-6}$ | D2 $8{,}8\times10^{-8}$; Grover $0$ | lolos |

Estimator rekonstruksi memulihkan angka v2 untuk $z$ dan $d$, sehingga perbandingan dengan C10 sah. Rasio front tidak termasuk G1. Estimator kerucut 20° memberi Grover $1{,}057$, padahal v2 memberi $1{,}018$, jadi estimator front v2 berbeda dari rekonstruksi ini (catatan 3).

## 3. Hasil

| jalan | $z$ | $d$ (sel) | kemiringan lokal $[\tfrac14,\tfrac12],[\tfrac12,\tfrac34],[\tfrac34,1]$ | rasio front 20° |
|---|---|---|---|---|
| **$U_{D2}$** ($L=80,T=166$) | **1,003** | **3,868** | 3,694 · 3,833 · 3,906 | **1,076** |
| Grover ($L=144,T=129$) | 0,999 | 3,841 | 3,697 · 3,820 · 3,866 | 1,057 |
| klasik | 2,016 | 2,476 | — | — |

**Vonis per butir (ambang C10, tidak digeser):**
- $z$ lolos.
- $d$ lolos ($3{,}868\in[3{,}85;4{,}15]$).
- Rasio front tidak lolos ($1{,}076>1{,}05$), tetapi tidak gugur ($\le1{,}15$).
- Vonis keseluruhan: **SEBAGIAN**.

Untuk pertama kalinya di program ini, sebuah proses waktu masuk jendela lolos dimensi $1+3$. Proses D2 mencapai $d=3{,}868$, dengan kemiringan akhir $3{,}906$ yang masih naik. Grover pada estimator yang sama berhenti di $3{,}841$, dengan kemiringan akhir $3{,}866$.

## 4. Uji ulang tidak buta: anisotropi front terhadap waktu

Hasil front ambigu, jadi variabelnya dipisah (aturan 7). Rasio diukur pada beberapa waktu, dengan dua lebar kerucut, untuk jari-jari 99% dan jari-jari rata-rata.

| $U_{D2}$, $T$ | 60 | 100 | 140 | 166 |
|---|---|---|---|---|
| 99%, 20° | 1,151 | 1,113 | 1,087 | 1,076 |
| 99%, 30° | 1,095 | 1,086 | 1,063 | 1,053 |
| rata-rata, 20° | 1,203 | 1,122 | 1,126 | 1,122 |

| Grover, $T$ | 47 | 78 | 109 | 129 |
|---|---|---|---|---|
| 99%, 20° | 1,074 | 1,043 | 1,059 | 1,057 |
| 99%, 30° | 1,053 | 1,027 | 1,042 | 1,044 |
| rata-rata, 20° | 1,163 | 1,126 | 1,118 | 1,114 |

Bacaan:
1. Rasio front 99% pada D2 turun monoton terhadap $T$, kira-kira $\propto T^{-0{,}7}$ (empat titik, tidak dikalibrasi). Grover mendatar di sekitar $1{,}04$–$1{,}06$.
2. Kerucut yang lebih lebar menurunkan rasio, jadi sebagian anisotropi adalah derau sudut atau kisi dari estimator.
3. Jari-jari rata-rata anisotrop sekitar 12% pada kedua jalan. Ini sifat isi intan (pita UV yang lambat dan anisotrop), bukan sifat kerucutnya.
4. Tafsiran: kerucut cahaya IR isotrop, sesuai teorema D2-diskret ($a_4$ di orde $q^2$). Front berhingga masih membawa sisa pita UV yang meluruh perlahan.

**Konjektur C-front (tidak buta):** rasio front 99% D2 → 1 untuk $T\to\infty$, dan menembus 1,05 pada $T\sim300$ (ekstrapolasi kasar dari empat titik). Titik gugur: rasio berhenti turun di atas 1,05 pada $T\ge300$.

## 5. Kedudukan dalam program

- C10 (kandidat PSI VI′): untuk pertama kalinya, butir dimensi lolos jendela. Status C10 untuk proses D2: **SEBAGIAN (dimensi dan balistik lolos; isotropi front belum)**, naik dari SEBAGIAN v2 yang dimensinya di bawah jendela.
- PSI VI′ tetap **belum diterapkan**, karena syarat penerapannya (§3 PSI v1.1) menuntut ketiga butir lolos.
- Batas jujur:
  - Satu keadaan awal, satu ukuran kotak per jalan.
  - $d$ masih bergantung jendela fit.
  - Estimator front v2 tidak terekonstruksi.
  - Ekstrapolasi $T\sim300$ hanya empat titik.

## 6. Usulan entri dan utang (menunggu keputusan Pak Syams)

- **Neraca C10:** tambahkan baris v3-D2 dengan angka §3, vonis SEBAGIAN, prereg `0292e680`.
- **Utang U-HRW-Kotak-Besar** diperbarui:
  - D2 pada $L\approx150$, $T\approx330$ (sekitar 2,3 GB per vektor; perlu float32 atau VPS), dengan dua uji: $d$ tetap di jendela dan menuju 4, serta rasio front ≤ 1,05.
  - Ditambah beberapa keadaan awal (simpul, muka, ubin).
- **Utang U-Isotropi-Adil:** sebagian lunas. Estimator front yang sama kini dipakai untuk D2 dan Grover; perbandingan dengan kristal waktu-kontinu belum.

Berkas hitung (lingkungan cloud): `results/HRW_v3_hasil.json`, `results/prereg/prereg_HRW_v3_D2diskret.json`, deret di `.cache/hrw3_*.json`.
