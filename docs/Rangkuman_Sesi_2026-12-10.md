# Rangkuman sesi 10 Desember 2026 — arah baru Teori Idris I

*Dokumen rangkuman, belum dijahit ke neraca, Daftar Utang, register status klaim, atau papan skor. Semua angka berasal dari sel
yang dijalankan di sesi ini. Berkas data disebut per butir.*

## 0. Titik berangkat

Program dinilai stagnan. Tinjauan atas register status klaim (neraca v37), Tinjauan Menyeluruh Oktober, Temuan Frontier v37,
Rekomendasi Pasca-Telaah, dan EE-K4 (3 Desember) memberi gambaran ini:

- Ke-24 entri lolos semuanya tercatat sebelum pra-registrasi pertama (30 Juli). Dari 14 uji sesudahnya, tak satu pun lolos.
- $\mathbb D=0{,}035$ gugur pada $7{,}9\sigma$.
- Dimensi 4 yang "lahir" dari graf gugur.

Gagasan Pak Syams: target dimensi 4 bukan turunan langsung, melainkan perlu lapisan perantara antara graf spektral dan kelahiran
dimensi.

## 1. Lapisan perantara: teori penutup graf dan pertumbuhan grup

Rantai teorema Varopoulos → Gromov/Trofimov → Bass–Guivarc'h: spektrum menentukan laju pertumbuhan, pertumbuhan polinomial
memaksa grup nilpoten, dan rumus Bass–Guivarc'h memberi dimensi berupa bilangan bulat.

**Uji penutup nilpoten** (`uji_penutup_nilpoten.json`):

| bibit dan grup | rumus | $d_s$ terukur |
|---|---|---|
| theta, $\mathbb Z^2$ | 2 | 1,995 |
| K4, $\mathbb Z^3$ (kristal K4) | 3 | 2,998 |
| theta, Heisenberg | 4 | 4,006 |
| K4, Heisenberg × Z | 5 | 5,1 (masih naik) |
| K4, nilpoten bebas | 9 | 5,3 pada langkah 28 (belum konvergen) |
| pohon (grup bebas) | ∞ | hampir 50 dan terus naik |

Kontrol grup bebas menjelaskan fase "blob" lama sebagai pertumbuhan eksponensial (analogi, belum diuji).

## 2. Uji memori lokal (prereg `ae273e29`; `uji_memori_lokal.json`)

- Tanpa memori, atau label kompak: dimensi 0.
- Arus bersih: dimensi = $\beta_1$ (theta 1,995; K4 2,998).
- Arus + pencacah luas tak terbatas: theta 4,006; K4 menuju 9.
- **Arus + luas sebagai fase kompak (mod 2, 3, 6): kembali ke $\beta_1$** (theta 1,994; K4 turun menuju 3).

**Temuan:** dimensi 4 di jalur grup butuh pencacah bilangan bulat tak terbatas, bukan fase. Dengan ketiga arus K4 dipertahankan
(PSI V), dimensi melompat dari 3 ke 5: **dimensi 4 mustahil di jalur grup**. Petunjuk: ruang dari grup, waktu dari sesuatu
yang lain.

## 3. Uji keunikan bibit (prereg `d04f993f`; `uji_keunikan_K4.json`)

Sampel 25 graf.

- Simetri penuh saja meloloskan 15 graf, dengan $\beta_1$ dari 2 sampai 11.
- Dengan $\beta_1=3$ diwajibkan, tinggal K4 dan dipol-4 (bibit intan), cocok dengan teorema Sunada.
- Syarat kiral menyisakan K4 dan K6; prinsip minimal menyisakan K4.

**Teorema (bukti umum di `PSI-0_Kiralitas_Graf_Lengkap.md`):** $\det_{H_1}(\pi)=\mathrm{sgn}(\pi)^n$, sehingga kristal $K_n$
kiral tepat bila $n$ genap. Dicek numerik untuk K4–K8. Akibatnya, kiralitas menyingkirkan K3 (satu dimensi).

## 4. Revisi postulat: PSI v1.1 (`PSI_v1.1_Usulan_Revisi_Postulat.md`)

**Koreksi:** di PSI v1.0, K4 sudah teorema (Proposisi 1 dari PSI III–IV), bukan postulat.

Yang ditambahkan:

- Proposisi 2: kiralitas.
- Proposisi 3: konvergensi tiga jalur seleksi ke K4.
- Proposisi 4: yang disingkirkan PSI V.
- PSI VI′ bersyarat.
- Prinsip jalur kedua diberi nama **"informasi minimal"** (keputusan Pak Syams; menggantikan "nol informasi").

PSI V tetap postulat.

## 5. Uji H-RW: tiga ruang dari grup, satu waktu dari proses

Jalan kuantum koin Grover pada kristal K4, standar realisasi Kotani–Sunada.

| | v1 (prereg `d3c176f9`, L=80) | v2 (prereg `93998250`, L=144, tidak buta) |
|---|---|---|
| U1 balistik, Grover z | 1,019 | 1,006 |
| U2 dimensi ruang-waktu, Grover | **3,678 (gugur, < 3,70)** | 3,805 (aman, di bawah prediksi 3,85) |
| U2, DFT | 3,408 | 3,627 (di bawah 3,70) |
| U3 rasio laju | estimator cacat (2,6, tidak sah) | 1,018 (front 99%) |
| kontrol klasik z / d | 2,0 / 2,493 | 2,0 / 2,488 |
| **vonis** | **GUGUR** | **SEBAGIAN** |

Eksplorasi v1 (L=120, `eksplorasi_H-RW.json`): kemiringan dimensi naik 3,65 → 3,79 → 3,84, dan lokalisasi pusat lenyap
(0,45 → 0,003).

**Catatan:**

- Dimensi 1+3 dari proses balistik di kisi 3D tidak terlalu berisiko.
- Isotropi 1,018 adalah tanda paling menarik, tetapi pembandingnya (1,155) memakai estimator lain. Perbandingan yang adil masih
  perlu dibuat.
- **PSI VI′ belum diterapkan.**

## 6. Keputusan Pak Syams hari ini

- Ganti titik berangkat; cari lapisan perantara dari teori graf.
- Pandangan asal alam: "terpaksa" (bukan dipilih, bukan acak).
- Revisi postulat ke PSI v1.1 (menambah dan menajamkan).
- Istilah "informasi minimal".
- Ketujuh aturan kerja Claude Science dijadikan instruksi Project (`Instruksi_Project_Teori_Idris.md`, ditempel manual oleh
  Pak Syams).

## 7. Usulan entri neraca (belum dijahit)

| usulan | golongan |
|---|---|
| Kiralitas kristal $K_n$ ⇔ $n$ genap | teorema |
| Menu dimensi jalur grup; 4 mustahil dengan PSI V | teorema (impor Bass–Guivarc'h) dan numerik internal |
| Keunikan K4 di bawah simetri + kiral + minimal | numerik internal (sampel) |
| H-RW v1 | gugur |
| H-RW v2 | sebagian, aktif-berisiko |

## 8. Langkah berikutnya yang tersedia

1. **Uji H-RW kotak besar.** Butuh VPS atau beberapa jam; ini keputusan Pak Syams.
2. **Perbandingan isotropi yang adil.** Estimator front yang sama untuk kristal waktu-kontinu dan jalan kuantum.
3. **Enumerasi lengkap graf kecil** untuk uji keunikan.
4. **Penelusuran literatur** atas kebaruan Proposisi 2–4.
5. **Penjahitan rangkuman ini ke dokumen master**, sesuai aturan 4.
