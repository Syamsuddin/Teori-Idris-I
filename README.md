<p align="center">
  <img src="assets/header.svg" alt="Teori Idris I: graf informasi acak yang menata diri menjadi struktur kisi" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Syamsuddin/Teori-Idris-I" alt="Lisensi GPL-3.0"></a>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white" alt="SciPy">
  <img src="https://img.shields.io/badge/status-arsip%20kerja%20berjalan-orange" alt="Status: arsip kerja berjalan">
  <br>
  <img src="https://img.shields.io/badge/prinsip-falsifiabilitas%20%3E%20keindahan-8A2BE2" alt="Prinsip: falsifiabilitas di atas keindahan">
  <a href="docs/PSI-SIG_Daftar_Falsifikasi.md"><img src="https://img.shields.io/badge/neraca%20v37-24%20lolos%20%C2%B7%2027%20gugur-informational" alt="Neraca v37: 24 lolos, 27 gugur"></a>
  <a href="INDEX.md#3-daftar-uji-ber-pra-registrasi"><img src="https://img.shields.io/badge/pra--registrasi-33%20beku-2ea44f" alt="33 pra-registrasi beku"></a>
  <img src="https://img.shields.io/github/last-commit/Syamsuddin/Teori-Idris-I" alt="Commit terakhir">
</p>

<p align="center">
  <a href="#ringkasan">Ringkasan</a> ·
  <a href="#status-program">Status</a> ·
  <a href="#mulai-dari-mana">Mulai dari mana</a> ·
  <a href="#metodologi">Metodologi</a> ·
  <a href="#temuan-yang-paling-bisa-dipakai">Temuan</a> ·
  <a href="#navigasi-arsip">Navigasi</a> ·
  <a href="#reproduksi">Reproduksi</a> ·
  <a href="#cara-mengutip">Kutipan</a>
</p>

---

## Ringkasan

> **Baca lebih dulu:** [`STATUS_KLAIM.md`](STATUS_KLAIM.md) menggolongkan setiap klaim utama arsip ini
> dalam satu halaman: teorema, bersyarat pada postulat PSI V, numerik internal, dibandingkan dengan
> data, atau gugur.

**Teori Idris I** adalah arsip kerja program riset fondasi fisika oleh **Syamsuddin B. Idris**,
peneliti independen fisika teoretis. Program ini menguji satu postulat: informasi adalah
substrat fundamental realitas, sedangkan ruang-waktu, materi, dan dinamika muncul dari
strukturnya.

Postulat itu disebut **Postulat Supremasi Informasi (PSI)** dan diformalkan sebagai
**Graf Informasi Spektral (SIG)**: sebuah graf dengan operator Laplacian ternormalisasi.
Hipotesis yang diturunkan darinya divalidasi secara komputasi, lewat simulasi numerik, uji
konvergensi spektral, dan analisis dimensi emergen dengan prototipe Python `tifpy`.

Prioritas metodologisnya adalah **falsifiabilitas di atas keindahan matematis**. Sejak 30 Juli
2026, kriteria lulus dan gugur sebuah uji dibekukan lebih dulu dalam berkas pra-registrasi
sebelum datanya dihitung; arsip memuat 33 berkas semacam itu. Uji sebelum tanggal itu tidak
berpra-registrasi, dan pra-registrasi yang dibekukan sesudah sebagian angka terlihat menyatakannya
sendiri. Hasil yang menggugurkan hipotesis disimpan setara dengan hasil yang
mendukungnya, termasuk hasil yang menggugurkan klaim program ini sendiri.

> **In brief (English).** A working archive of an independent research programme on the
> foundations of physics. It tests whether spacetime can emerge from a spectral information
> graph, using computation as the arbiter. From 30 July 2026 on, the archive holds 33
> pre-registrations with frozen pass/fail criteria; earlier tests were not pre-registered. The
> archive keeps its failures: the programme's own headline constant was falsified by its own
> exact recomputation, and the resulting negative-results manuscript, [*Pitfalls in claiming
> emergent four-dimensionality from finite graphs*](docs/Naskah_HasilNegatif_DimensiEmergen.md),
> is written in English for the discrete quantum-gravity community.

## Status program

Ini arsip kerja yang sedang berjalan, **bukan teori yang sudah selesai**. Neraca falsifikasi
menyatakan sendiri klaim mana yang masih berdiri dan mana yang sudah digugurkan oleh uji
program ini, termasuk beberapa yang semula diumumkan sebagai capaian.

<p align="center">
  <img src="assets/neraca.svg" alt="Neraca falsifikasi v37: 24 lolos, 27 difalsifikasi, 2 dicabut, 9 aktif-berisiko, 12 belum diuji, 1 sebagian diuji; perubahan sejak v36" width="100%">
</p>

Keadaan per 2 Desember 2026 (neraca v37):

- **Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 sudah gugur.** Pada torus-4D, limit estimator yang
  tertulis adalah 4 − 4,95×10⁻⁹. Angka 0,035 adalah ekor ukuran-hingga dari ekstrapolasi berlengan
  pendek, sehingga A8 gugur (7,9σ), A7 (w = −1 + 𝔻/3) dicabut, dan relasi n_s = 5 − d_s (C1)
  terjebak dilema: kedua cabangnya tertolak data.
- **Ke-24 entri lolos semuanya tercatat sebelum pra-registrasi pertama** (30 Juli 2026). Sesudah
  itu 14 entri baru masuk neraca: 12 difalsifikasi, 1 aktif-berisiko, 1 belum diuji, dan tak satu
  pun lolos. Menurut penggolongan di [`STATUS_KLAIM.md`](STATUS_KLAIM.md), 14 dari 24 entri lolos
  adalah teorema atau benar menurut konstruksi, 8 sifat numerik graf buatan program sendiri, dan 2
  dibandingkan dengan data.
- **Vonis tinjauan menyeluruh (27 Oktober 2026):** belum ada prediksi hidup yang sekaligus
  berhadapan dengan data eksternal, bernilai tanpa parameter bebas, dan belum gugur. Kontribusi
  program saat ini bersifat metodologis dan negatif. Entri baru D13 berhadapan dengan data
  eksternal: bila foton adalah eksitasi simpul spin-1 kristal K₄ bebas, polarimetri GRB menuntut
  sisi graf ℓ ≤ 2,5×10⁻¹⁵ ℓ_P pada arah terburuk. D13 masih memuat ℓ sebagai parameter bebas,
  jadi belum dapat gagal.
- **Arah aktif:** makalah PSI v1.0 menurunkan tiga dimensi ruang tanpa memasangnya, dan rantai
  derivasinya terverifikasi. Batasnya ikut dinyatakan: angka 3 ditanggung postulat PSI V, waktu
  belum menjadi dimensi, dan panah waktu dari pembawa difusif gugur pada uji KJ1.

Neraca v37 (2 Desember 2026) menjahit semua koreksi sesudah v36; riwayatnya ada di bagian
[Koreksi dan pembalikan](TIME_LINE.md#koreksi) pada garis waktu. Makalah-master, Daftar Utang, dan
papan skor belum diperbarui dan masih memuat klaim lama.

## Mulai dari mana

| tujuan | berkas |
|---|---|
| Menilai program secara adil (baca ini **lebih dulu**) | [`STATUS_KLAIM.md`](STATUS_KLAIM.md) · [`docs/PSI-SIG_Daftar_Falsifikasi.md`](docs/PSI-SIG_Daftar_Falsifikasi.md) · [`docs/Naskah_HasilNegatif_DimensiEmergen.md`](docs/Naskah_HasilNegatif_DimensiEmergen.md) |
| Vonis menyeluruh dan rekomendasi | [`docs/Teori_Idris_Tinjauan_Menyeluruh.md`](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| Arah aktif: tiga dimensi ruang dari graf | [`makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf`](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf) · [dosir penilaiannya](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) |
| Apa yang belum diturunkan dan penghalangnya | [`docs/PSI-SIG_Daftar_Utang_ToE.md`](docs/PSI-SIG_Daftar_Utang_ToE.md) |
| Buku: *Supremasi Informasi dan Asal-Usul Realitas* (98 halaman) | [`makalah/Teori-Idris.pdf`](makalah/Teori-Idris.pdf) |
| Sintesis terpadu Makalah I–IV | [`makalah/Teori_Idris_Sintesis_Terpadu.pdf`](makalah/Teori_Idris_Sintesis_Terpadu.pdf) |
| Makalah-master (dokumen teknis terpanjang) | [`docs/Teori_Idris_Makalah.md`](docs/Teori_Idris_Makalah.md) |
| Pengantar untuk pembaca umum | [`docs/Teori_Idris_Narasi_Populer.md`](docs/Teori_Idris_Narasi_Populer.md) |
| Urutan kerja per tanggal, dengan tautan ke setiap berkas | [`TIME_LINE.md`](TIME_LINE.md) |

## Metodologi

Metodologi induknya disebut **CAEM** (*computer-assisted / experimental mathematics*).
Komputasi menjawab *bahwa* sebuah angka keluar; derivasi menjawab *mengapa* ia harus begitu.
Kata "bukti" hanya dipakai untuk derivasi analitik.

```mermaid
flowchart LR
    P["Postulat PSI<br/>informasi sebagai substrat"] --> G["Graf SIG<br/>L = I − D⁻¹ᐟ² A D⁻¹ᐟ²"]
    G --> L["Lema dulu<br/>bukti manual"]
    L --> R["Pra-registrasi beku<br/>kriteria lulus/gugur + sha256"]
    R --> K["Kontrol berdimensi<br/>diketahui, pipeline identik"]
    K --> C["Komputasi<br/>seed eksplisit"]
    C --> V{"Vonis"}
    V -->|lolos| A["Neraca A"]
    V -->|gugur| B["Neraca B"]
    V -->|belum terputuskan| T["Neraca C"]
    A & B & T --> D["Dokumen hasil<br/>+ TIME_LINE"]
    D -.->|tag derivasi T1–T4,<br/>uji sirkularitas| P
```

Aturan yang mengikat setiap klaim "dimensi muncul", dari §8 naskah hasil-negatif:

1. **Kontrol berdimensi diketahui** dijalankan lewat pipeline yang sama, dan kurva ukuran-hingganya
   ditampilkan berdampingan dengan hasil.
2. **Plot (d_s − 4)L²** dan tunjukkan plateaunya sebelum mengutip asimtot apa pun.
3. **Konvensi jendela estimator dinyatakan**, dan konstanta ukuran-hingganya dikutip.
4. **Minimal dua estimator independen sepakat.** Sebaran di atas 1,0 dibaca sebagai tanda objeknya
   bukan manifold-like.
5. **Ada pembanding di dimensi lain**, yaitu d = 2, 3, 5, dan 6.
6. **Tidak ada target dimensi di mana pun**: tidak di aksi, penalti, koefisien, maupun embedding.
7. **Kriteria gagal dibekukan sebelum data.**

<p align="center">
  <img src="assets/fase.svg" alt="Sepuluh fase kerja dari 10 Juli sampai 2 Desember 2026, dengan penanda pra-registrasi pertama pada 30 Juli" width="100%">
</p>

## Temuan yang paling bisa dipakai

**Hukum ukuran-hingga eksak untuk dimensi spektral.** Kisi yang sungguh empat dimensi terbaca
d_s = 4,677 pada L = 12. Kelebihannya mengikuti (d_s − 4)L² → C = 2π²⟨1/c⟩, dan nilai C
bergantung pada jendela yang dipilih peneliti, bukan pada kisi. Fit tiga parameter pada kotak
kecil meleset 0,56 dari limit sejati, pada data tanpa derau.

<p align="center">
  <img src="figur/fss_trap.png" alt="Kisi empat dimensi terbaca d_s = 4,56 bila hanya kotak kecil yang dilihat; hukum ukuran-hingga eksak dan konstantanya yang bergantung jendela" width="100%">
</p>

**Audit neraca.** Sejak pra-registrasi pertama, tak satu pun entri baru lolos: di v37, 12 dari 14
entri baru gugur, satu tak terputuskan, dan satu belum diuji. Dari 24 entri lolos, tidak ada yang
merupakan ramalan baru yang dikonfirmasi pengamatan. Figur di bawah memotret keadaan v36 pada audit
2 November.

<p align="center">
  <img src="figur/audit_neraca.png" alt="Audit neraca falsifikasi: semua entri lolos tercatat sebelum pra-registrasi" width="100%">
</p>

**Tiga dimensi ruang dari ketahanan terhadap kegagalan (PSI v1.0).** Bibit graf minimum yang tahan
kehilangan satu simpul memberi rank siklus β₁ = 3, dan lantai β₁ ≥ 3 terbukti sebagai teorema.
Keluarga tanda-tangannya dapat dihitung, dan angka 4 tidak pernah muncul di dalamnya.

<p align="center">
  <img src="figur/verifikasi_makalah_psi.png" alt="Verifikasi makalah PSI: dimensi 3 adalah lantai yang diturunkan dari ketahanan-kegagalan" width="100%">
</p>

## Navigasi arsip

| alat | kegunaan |
|---|---|
| [`STATUS_KLAIM.md`](STATUS_KLAIM.md) | Status setiap klaim utama dalam satu halaman; diperbarui dalam komit yang sama dengan neraca |
| [`INDEX.md`](INDEX.md) | Peta seluruh dokumen dan artefak: titik masuk, 13 topik, daftar uji ber-pra-registrasi, indeks terbalik berkas → dokumen, konvensi nama |
| [`TIME_LINE.md`](TIME_LINE.md) | Garis waktu per tanggal, dengan status setiap dokumen dan neraca per entri |
| [`graphify-out/GRAPH_REPORT.md`](graphify-out/GRAPH_REPORT.md) | Laporan graf pengetahuan `docs/`, `kode/`, `makalah/`: 3.376 node, 6.365 edge |
| [`graphify-out/graph3d.html`](graphify-out/graph3d.html) | Graf pengetahuan 3D interaktif. GitHub tidak merender HTML: clone repo lalu buka berkasnya di browser |
| [`CLAUDE.md`](CLAUDE.md) | Instruksi kerja untuk agen AI yang membantu riset ini |

### Susunan repositori

```text
makalah/        5 berkas   buku dan makalah terbit (PDF)
docs/         277 berkas   makalah-master, neraca, dosir uji, bukti manual, kajian pustaka
figur/        269 berkas   figur hasil (PNG), masing-masing dengan keterangan metode di dalamnya
kode/          58 berkas   skrip uji dan modul tifpy (Python, LaTeX, notebook)
data/         201 berkas   33 pra-registrasi beku dan hasil terhitung (JSON, CSV)
assets/                    gambar README (dibangkitkan kode/build_readme_assets.py)
graphify-out/              graf pengetahuan dan tampilan 2D/3D-nya
```

### Konvensi yang berlaku di seluruh arsip

- **Operator:** L_sym = I − D^(−1/2) A D^(−1/2), spektrum di [0, 2], jejak = N, rerata nilai-eigen = 1.
- **Dimensi spektral:** d_s(t) = −2 d ln K / d ln t dari jejak panas K(t) = Tr e^(−t L_sym), dibaca
  pada plateau inframerah dengan jendela baku t ∈ [0,12; 0,45]/λ₁.
- **Dimensi dari satu estimator dianggap fatamorgana** sampai estimator independen lain setuju.
- **Pra-registrasi:** setiap uji punya `data/prereg_*.json` berisi kriteria lulus, kriteria gugur,
  larangan, dan sering kali ramalan penulis sendiri, dibekukan dengan sha256 sebelum data dihitung.
  Setiap penyimpangan dari rencana dinyatakan terbuka di dokumen hasilnya.
- **Bahasa:** dokumen program berbahasa Indonesia. Naskah hasil-negatif berbahasa Inggris karena
  pembacanya komunitas gravitasi-kuantum diskret.

## Reproduksi

Skrip di `kode/` hanya memerlukan `numpy`, `scipy`, dan `matplotlib` dengan Python 3.9 atau lebih
baru. Seed acak dinyatakan eksplisit di setiap skrip.

```bash
git clone https://github.com/Syamsuddin/Teori-Idris-I.git
cd Teori-Idris-I
python3 -m venv .venv
.venv/bin/pip install numpy scipy matplotlib
.venv/bin/python kode/tifpy_spectral.py   # validasi estimator pada kisi berdimensi diketahui
```

Data mentah besar (`.npz`, sekitar 56 MB) sengaja tidak disertakan karena dapat dibangkitkan ulang
dari skrip di `kode/`. Beberapa uji berat menyebutkan kebutuhan memorinya di dokumen yang
bersangkutan; uji L = 20, misalnya, memerlukan sekitar 10–12 GB RAM dan berjam-jam komputasi.

Berkas turunan dibangkitkan ulang dengan:

```bash
python3 kode/build_index.py           # INDEX.md dari TIME_LINE.md
python3 kode/build_readme_assets.py   # gambar SVG di assets/
python3 kode/build_graph3d.py         # graphify-out/graph3d.html dari graph.json
```

## Cara mengutip

Gunakan tombol **Cite this repository** di sidebar GitHub (dari [`CITATION.cff`](CITATION.cff)),
atau:

```bibtex
@misc{idris2026teoriidris,
  author       = {Idris, Syamsuddin B.},
  title        = {Teori Idris I: Postulat Supremasi Informasi dan Graf Informasi Spektral --- arsip kerja},
  year         = {2026},
  howpublished = {\url{https://github.com/Syamsuddin/Teori-Idris-I}},
  note         = {Arsip kerja riset fondasi fisika, termasuk neraca falsifikasi dan pra-registrasi}
}
```

## Berkontribusi

Kritik paling berguna bagi program ini adalah yang dapat menggugurkan sebuah klaim. Bila Anda
menemukan kesalahan derivasi, uji yang tidak memadai, atau hasil serupa di literatur yang belum
dirujuk, silakan buka [issue](https://github.com/Syamsuddin/Teori-Idris-I/issues) dengan merujuk
berkas dan baris yang bersangkutan. Usulan uji baru sebaiknya menyertakan kriteria gugurnya dan
kontrol berdimensi diketahui.

## Lisensi

Hak cipta © 2026 Syamsuddin B. Idris.

Repositori ini dilisensikan di bawah **GNU General Public License versi 3** (GPL-3.0). Teks lengkap
lisensi ada di [`LICENSE`](LICENSE). Karya ini disediakan tanpa jaminan apa pun, sebagaimana
dinyatakan pada bagian 15 dan 16 lisensi tersebut.
