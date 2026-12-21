# INDEX — Peta dokumen dan artefak Teori Idris I

<!-- Dibangkitkan oleh kode/build_index.py dari TIME_LINE.md. Jangan disunting manual; ubah skripnya lalu jalankan ulang: python3 kode/build_index.py -->

Peta seluruh isi repositori: 329 dokumen, 5 PDF, 277 figur, 301 berkas data (84 pra-registrasi), dan 61 berkas kode. Status dan ringkasan tiap dokumen diambil dari [TIME_LINE.md](TIME_LINE.md), yang tetap menjadi rujukan lengkap per tanggal. Status adalah status **pada tanggal dokumen itu**; beberapa klaim kemudian dikoreksi (lihat [Koreksi dan pembalikan](TIME_LINE.md#koreksi)).

## Cara memakai indeks ini

| ingin mencari | buka bagian | atau grep |
|---|---|---|
| status terkini sebuah klaim | [§1 Titik masuk](#1-titik-masuk) → neraca | `grep -n 'A8\|C1' docs/PSI-SIG_Daftar_Falsifikasi.md` |
| semua dokumen tentang satu tema | [§2 Peta topik](#2-peta-topik) | `grep -n '^### ' INDEX.md` |
| berkas pra-registrasi, bukti, hasil, figur satu uji | [§3 Daftar uji ber-pra-registrasi](#3-daftar-uji-ber-pra-registrasi) | `grep -n 'KMR1' INDEX.md` |
| dokumen yang memakai figur/data/kode tertentu | [§4 Indeks terbalik](#4-indeks-terbalik-berkas--dokumen) | `grep -n 'fss_trap.png' INDEX.md` |
| arti awalan nama berkas (T3, R3g, U-…, B1′) | [§5 Konvensi nama](#5-konvensi-nama-berkas-dan-kode-uji) | — |
| apa yang terjadi pada tanggal tertentu | [TIME_LINE.md](TIME_LINE.md) | `grep -n '### 19 November' TIME_LINE.md` |

Label status: **GUGUR** 26, **LOLOS** 64, **SEBAGIAN** 17, **CAMPURAN** 94, **TAK-TERPUTUSKAN** 4, **TERKONFIRMASI** 11, **KOREKSI** 2, **RANCANGAN** 25, **KAJIAN** 59, **NASKAH** 22, **DOKUMEN-MASTER** 4, **CATATAN** 1. Definisinya ada di kepala [TIME_LINE.md](TIME_LINE.md). Penanda ✍ berarti dokumen ditulis pengguna, bukan keluaran sesi kerja.

## 1. Titik masuk

| pertanyaan | berkas |
|---|---|
| Gambaran program, konvensi, cara reproduksi | [README.md](README.md) |
| Arah dan peta akses untuk agen AI (semua agen) | [AGENTS.md](AGENTS.md) |
| Instruksi kerja lengkap untuk agen AI | [CLAUDE.md](CLAUDE.md) |
| Klaim mana yang lolos, gugur, masih berisiko (neraca) | [docs/PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) |
| Apa yang belum diturunkan dan penghalangnya | [docs/PSI-SIG_Daftar_Utang_ToE.md](docs/PSI-SIG_Daftar_Utang_ToE.md) |
| Vonis menyeluruh per 27 Oktober 2026; mengapa 𝔻 = 0,035 gugur | [docs/Teori_Idris_Tinjauan_Menyeluruh.md](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| Jebakan klaim dimensi emergen; hukum (d_s − 4)L² → 2π²⟨1/c⟩ | [docs/Naskah_HasilNegatif_DimensiEmergen.md](docs/Naskah_HasilNegatif_DimensiEmergen.md) |
| Arah aktif: PSI v1.0, tiga dimensi ruang tanpa dipasang | [makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf) |
| Penilaian dan verifikasi PSI v1.0 | [docs/PSI-SIG_Dosir_MakalahPSI_v1.md](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) |
| Panah waktu dan vonis KJ1 | [docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) |
| Tiga rute pasca-stagnasi yang tidak memasang jawabannya | [docs/PSI-SIG_ArahBaru_PascaStagnasi.md](docs/PSI-SIG_ArahBaru_PascaStagnasi.md) |
| Tag status derivasi T1–T4 dan uji sirkularitas | [docs/PSI-SIG_Protokol_Status-Derivasi.md](docs/PSI-SIG_Protokol_Status-Derivasi.md) |
| Daftar tugas teorema (limit, ensembel, estimator) | [docs/PSI-SIG_Program_Analitik_Matematika.md](docs/PSI-SIG_Program_Analitik_Matematika.md) |
| Makalah-master (dokumen teknis terpanjang) | [docs/Teori_Idris_Makalah.md](docs/Teori_Idris_Makalah.md) |
| Pengantar untuk pembaca umum | [docs/Teori_Idris_Narasi_Populer.md](docs/Teori_Idris_Narasi_Populer.md) |
| Buku: Supremasi Informasi dan Asal-Usul Realitas | [makalah/Teori-Idris.pdf](makalah/Teori-Idris.pdf) |
| Contoh pra-registrasi lengkap | [data/prereg_KMR1.json](data/prereg_KMR1.json) |
| Contoh bukti manual sebelum komputasi | [docs/KMR1_bukti.md](docs/KMR1_bukti.md) |
| Estimator dimensi spektral (d_heat, d_weyl, d_haus) | [kode/tifpy_spectral.py](kode/tifpy_spectral.py) |
| Papan skor (tidak diturunkan dari neraca, jangan dikutip sebagai bukti) | [figur/toe_scorecard.png](figur/toe_scorecard.png) |
| Neraca per entri dan riwayat perubahan statusnya | [TIME_LINE.md](TIME_LINE.md) |

**Makalah terbit (`makalah/`):**

- [Makalah_Norma_Interferensi_Idrisy.pdf](makalah/Makalah_Norma_Interferensi_Idrisy.pdf) — masuk arsip 27 Oktober 2026
- [PSI-SIG_R4_Kesatuan.pdf](makalah/PSI-SIG_R4_Kesatuan.pdf) — masuk arsip 13 Juli 2026
- [Teori-Idris.pdf](makalah/Teori-Idris.pdf) — masuk arsip 11 Juli 2026
- [Teori_Idris_Postulat_Supremasi_Informasi.pdf](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf) — masuk arsip 19 November 2026
- [Teori_Idris_Sintesis_Terpadu.pdf](makalah/Teori_Idris_Sintesis_Terpadu.pdf) — masuk arsip 27 Oktober 2026

## 2. Peta topik

Setiap dokumen muncul tepat di satu topik, berurutan menurut tanggal. Baris kedua tiap butir memuat ringkasan hasil (dipotong), baris ketiga artefak yang dirujuk dokumen itu (figur, data, kode). Ringkasan lengkap ada di entri TIME_LINE.md bertanggal sama.

| # | topik | dokumen |
|---|---|---|
| 2.1 | [Dokumen-master, neraca, dan protokol](#21-dokumen-master-neraca-dan-protokol) | 13 |
| 2.2 | [Tinjauan, sintesis, naskah, dan narasi](#22-tinjauan-sintesis-naskah-dan-narasi) | 14 |
| 2.3 | [Arah baru dan penilaian makalah pengguna](#23-arah-baru-dan-penilaian-makalah-pengguna) | 22 |
| 2.4 | [Bibit dan kristal K4, proses D2, dan sektor partikel (Desember 2026)](#24-bibit-dan-kristal-k4-proses-d2-dan-sektor-partikel-desember-2026) | 51 |
| 2.5 | [Dimensi emergen, estimator, dan seleksi dimensi](#25-dimensi-emergen-estimator-dan-seleksi-dimensi) | 25 |
| 2.6 | [Teorema keluarga graf kun dan diagnosis fase-blob](#26-teorema-keluarga-graf-kun-dan-diagnosis-fase-blob) | 36 |
| 2.7 | [Serangan aksi atas seleksi-4D](#27-serangan-aksi-atas-seleksi-4d) | 14 |
| 2.8 | [Lorentzian, kausalitas, CDT, dan uji L = 20](#28-lorentzian-kausalitas-cdt-dan-uji-l--20) | 32 |
| 2.9 | [Gravitasi](#29-gravitasi) | 13 |
| 2.10 | [Ranah kuantum](#210-ranah-kuantum) | 17 |
| 2.11 | [Materi, gauge, generasi, dan Model Standar](#211-materi-gauge-generasi-dan-model-standar) | 37 |
| 2.12 | [Waktu, Driston, kosmologi, dan skala Planck](#212-waktu-driston-kosmologi-dan-skala-planck) | 27 |
| 2.13 | [Kajian pustaka dan dosir bidang](#213-kajian-pustaka-dan-dosir-bidang) | 21 |
| 2.14 | [Proyek sampingan dan terapan](#214-proyek-sampingan-dan-terapan) | 7 |

### 2.1 Dokumen-master, neraca, dan protokol

*Rujukan status resmi program: makalah-master, neraca falsifikasi, daftar utang, protokol kerja.*

- **[CATATAN]** [onboarding-profile.md](docs/onboarding-profile.md) · 10 Jul ✍ — Onboarding profile
  <br>↳ Mencatat profil onboarding pengguna tentang bidang, metode, dan proyek riset saat ini
- **[NASKAH]** [Teori_Idris_Status_v1.md](docs/Teori_Idris_Status_v1.md) · 10 Jul — Teori Idris — Dokumen Status v1
  <br>↳ Estimator tervalidasi, dimensi stabil hingga d_s = 2.02 / 3.03 / 4.14; aliran geometrik (T5/T5b) dan fungsional variasional (T6) gagal menyeleksi d\*; klaim '4 terpilih' tetap …
  <br>⤷ `figur/sig_T3_kegagalan_aturan_lokal.png`, `figur/sig_T6_variational.png`, `figur/sig_T4_4manifold.png`, `figur/sig_T5b_dua_aliran.png`, `figur/sig_validasi_estimator.png`, `figur/sig_T3b_simpleks_sukses.png`, `figur/sig_T5_seleksi_dimensi.png` · `data/sig_validasi_hasil.csv`, `data/sig_T3_rezim.csv`, `data/sig_T6_variational.csv` · `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`, `kode/tifpy_simplicial.py` · `docs/PSI-SIG_Fondasi_v0.1.md`, `docs/PSI-SIG_T3b_temuan.md`, `docs/PSI-SIG_T5_seleksi_dimensi.md`, `docs/PSI-SIG_T4_4manifold_formal.md`, `docs/PSI-SIG_T5b_seleksi_lanjut.md`, `docs/PSI-SIG_T3_temuan.md`
- **[NASKAH]** [PSI-SIG_Ikhtisar_Master.md](docs/PSI-SIG_Ikhtisar_Master.md) · 11 Jul — PSI-SIG — Ikhtisar Master: Peta Perjalanan T3 → Uji Tumpukan
  <br>↳ Dinamika lokal tak memilih d=4 (T5-T7); dimensi lahir buta-latar: T8 d_heat=2.01, T8d d_heat 2.34→2.82; Uji Tumpukan capai d_s=4.02 namun tetap Euclidean, R3 belum terpenuhi
  <br>⤷ `figur/sig_Euclidean_vs_Lorentzian.png` · `kode/tifpy_generative.py`, `kode/tifpy_kuhn.py`, `kode/tifpy_simplicial.py` · `docs/PSI-SIG_Sintesis_benih.md`, `docs/PSI-SIG_T4_4manifold_formal.md`, `docs/PSI-SIG_UjiTumpukan_3plus1.md`, `docs/PSI-SIG_Info_Energi.md`, `docs/PSI-SIG_Planck.md`
- **[DOKUMEN-MASTER]** [Teori_Idris_Makalah.md](docs/Teori_Idris_Makalah.md) · 11 Jul — Teori Idris
- **[DOKUMEN-MASTER]** [PSI-SIG_Daftar_Utang_ToE.md](docs/PSI-SIG_Daftar_Utang_ToE.md) · 13 Jul — Daftar Utang Teori Idris — Peta Menuju Syarat *Theory of Everything
- **[TERKONFIRMASI]** [PSI-SIG_Neraca_Jembatan_Dimensi.md](docs/PSI-SIG_Neraca_Jembatan_Dimensi.md) · 13 Jul — Neraca Jembatan-Dimensi — Formalisasi Potongan U7
  <br>↳ det M = -2 ≠0; rasio pemulihan ketiga skala Planck vs CODATA 2018 = 1,0000000000; teori memfiksasi 2 dari 3 skala dimensi dasar
  <br>⤷ `figur/dimensional_bridge.png` · `docs/PSI-SIG_PanjangPlanck_Spektral.md`
- **[KAJIAN]** [PSI-SIG_Katalog_Temuan_Numerik.md](docs/PSI-SIG_Katalog_Temuan_Numerik.md) · 18 Jul — Katalog Temuan-Numerik Khas Teori Idris
  <br>↳ Katalog mencantumkan 38 temuan-numerik: 8 MAPAN, 19 SEBAGIAN, 4 TEGANGAN, 7 HASIL-NEGATIF; diklaim 38/38 angka-headline cocok teks-asli, nol halusinasi.
- **[RANCANGAN]** [PSI-SIG_Protokol_Status-Derivasi.md](docs/PSI-SIG_Protokol_Status-Derivasi.md) · 19 Jul — Protokol Status-Derivasi — Teori Idris (PSI/SIG)
  <br>↳ Protokol disahkan 19 Juli 2026; ditetapkan empat tag T1–T4; Mandat B menargetkan pembuktian Δ(N)→0 via koefisien heat-kernel/Seeley–DeWitt
- **[KAJIAN]** [PSI-SIG_Audit_Penjangkaran_Teorema.md](docs/PSI-SIG_Audit_Penjangkaran_Teorema.md) · 19 Jul — Audit Penjangkaran-Teorema Teori Idris
  <br>↳ Audit menemukan 5 peluang LANGSUNG belum dijangkar (Tier-1), 9 klaim LANGSUNG sudah terjangkar dengan sitasi benar (Tier-2), 4 JEMBATAN (Tier-3), dan 3 SUKAR (Tier-4).
- **[DOKUMEN-MASTER]** [PSI-SIG_Daftar_Tokoh_Teori.md](docs/PSI-SIG_Daftar_Tokoh_Teori.md) · 19 Jul — Daftar Tokoh & Teori yang Dipakai dalam Teori Idris
- **[DOKUMEN-MASTER]** [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · 19 Jul — Daftar Lengkap Falsifikasi Teori Idris — Status Terkini
- **[RANCANGAN]** [PSI-SIG_Utang_Falsifikasi_Terberbobot.md](docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md) · 19 Jul — Utang Falsifikasi Paling Berbobot — Analisis Pembobotan
  <br>↳ C1, C2, dan C4 disimpulkan satu utang berporos pada d∞^dyn; diusulkan ulang-ensembel-dinamik L=8/12/16 sebagai langkah berikutnya, belum dijalankan
- **[KAJIAN]** [PSI-SIG_Program_Analitik_Matematika.md](docs/PSI-SIG_Program_Analitik_Matematika.md) · 30 Jul — Program Analitik-Matematika Teori Idris — Analisis & Daftar Tugas
  <br>↳ Delapan lema impor sudah berstatus teorema; seluruh hasil khas teori masih berstatus pengukuran numerik, tidak satu pun dengan bukti; disusun 14 tugas berjenjang (T1–T14) untuk …

### 2.2 Tinjauan, sintesis, naskah, dan narasi

*Penilaian menyeluruh atas program, naskah siap baca, dan penjelasan populer.*

- **[LOLOS]** [Teori_Idris_Mengapa_4.md](docs/Teori_Idris_Mengapa_4.md) · 10 Jul — Teori Idris — "Mengapa 4?"
  <br>↳ β=−0.98 di d=4 (teori −1.0), ambang berpindah di d\*=4.03; slope-log S(n) 0.908→0.150→0.009; verdict: didukung (indikatif kuat)
  <br>⤷ `figur/sig_T7_intersection_criticality.png`, `figur/sig_T7b_graph_families.png` · `data/sig_T7b_graph_families.csv`, `data/sig_T7_intersection.csv`
- **[NASKAH]** [PSI-SIG_Rxx_BingkaiUtuh.md](docs/PSI-SIG_Rxx_BingkaiUtuh.md) · 12 Jul — Jembatan Lorentzian R3→R3h — Bingkai utuh, review menyeluruh, dan tiga gagasan frontier
  <br>↳ 2D: Σ defisit-sudut = 4π eksak untuk semua N; 3D: Σ defisit tumbuh 126→514, hub = spike defisit −27; ketiga gagasan R3i sendiri masih agenda rancangan
  <br>⤷ `figur/sig_Rxx_kurvatur.png`
- **[KAJIAN]** [PSI-SIG_Penjelasan_Populer_R3j.md](docs/PSI-SIG_Penjelasan_Populer_R3j.md) · 12 Jul — Bagaimana Gravitasi Einstein Lahir dari Informasi — penjelasan tingkat S1 Fisika
  <br>↳ Tiga bahan (Ollivier–Ricci, aliran Ricci, spektrum) teruji pada blok-4: χ=2 utuh, κ_std turun 88%, a₁/a₀ = +0,017; namun dimensi sempat turun 3,8→2,4
  <br>⤷ `figur/sig_R3j_penyatuan.png` · `kode/tifpy_generative.py` · `docs/PSI-SIG_Rxx_BingkaiUtuh.md`, `docs/PSI-SIG_R3j_penyatuan.md`
- **[NASKAH]** [PSI-SIG_Status_Penyeberangan.md](docs/PSI-SIG_Status_Penyeberangan.md) · 12 Jul — Status Penyeberangan: Euclidean → Lorentzian dalam Teori Idris
  <br>↳ Makna B (kausal) tercapai: R3b dim 2,17/2,96; R3c korelasi 1,0000; R3g (2+1)=3,00, (3+1)=4,15. Makna A belum: T8d hanya Riemannian; P2-murni 3D terhalang obstruksi hub (R3h).
  <br>⤷ `figur/sig_Euclidean_vs_Lorentzian.png` · `docs/PSI-SIG_R3WHI_kskew.md`, `docs/PSI-SIG_R3b_kerucut.md`, `docs/PSI-SIG_MetrikSpektral_T8d.md`, `docs/PSI-SIG_R3c_dinamika.md`, `docs/PSI-SIG_R3g_3plus1.md`
- **[KOREKSI]** [PSI-SIG_Status_Penyatuan.md](docs/PSI-SIG_Status_Penyatuan.md) · 12 Jul — Status Teori Idris — Kemunculan Bersama vs Penyatuan
  <br>↳ GR dan QM lahir terpisah dari operator spektral L_sym yang sama (kemunculan bersama); penyatuan sejati (gravitasi kuantum, R5) belum dikerjakan
  <br>⤷ `docs/PSI-SIG_Status_Penyeberangan.md`, `docs/PSI-SIG_Formalisme_Gravitasi.md`, `docs/PSI-SIG_Ranah_Kuantum.md`
- **[NASKAH]** [PSI-SIG_Sintesis_TekaTeki_Fisika.md](docs/PSI-SIG_Sintesis_TekaTeki_Fisika.md) · 16 Jul — Teori Idris — Sintesis Capaian & Sumbangannya pada Teka-Teki Fisika yang Belum Terpecahkan
  <br>↳ Sebagian kuat (signature 99,3%, G=a², Jacobson R²=0,999999, S=2√2 eksak), sebagian parsial (d∞=4,035), dan negatif-tegas pada cacah-3-generasi (tak-terturunkan)
  <br>⤷ `figur/tekateki_map.png`
- **[CAMPURAN]** [PSI-SIG_Makalah_Heisenberg.md](docs/PSI-SIG_Makalah_Heisenberg.md) · 21 Jul — Penurunan Prinsip Ketidakpastian Heisenberg dari Graf Informasi Spektral (SIG)
  <br>↳ Identitas [X,P]=iħ(I−L_sym) terverifikasi galat 1,1×10^-16; Heisenberg-baku pulih eksak di IR; koreksi GUP bertanda minus cocok-uji 10^-4; ħ tidak diturunkan, perluasan 4D masih …
- **[LOLOS]** [PSI-SIG_Makalah_Bariogenesis.md](docs/PSI-SIG_Makalah_Bariogenesis.md) · 25 Jul — Bariogenesis dari Graf Informasi Spektral (SIG)
  <br>↳ Mematikan CP, B-violation, atau non-ekuilibrium masing-masing memberi η_B=0,0 (eksak, 3/3); J(0)=0 eksak; κ=0,551, CV 0,0%
  <br>⤷ `figur/bariogenesis_teorema.png`
- **[KAJIAN]** [PSI-SIG_Posisi_Kandidat_ToE.md](docs/PSI-SIG_Posisi_Kandidat_ToE.md) · 30 Jul — Posisi Teori Idris sebagai Kandidat ToE — dan perbandingannya
  <br>↳ Dua vonis negatif tegas, satu kemajuan parsial: pilar ruang-waktu turun ke 2/3, front massa ditutup (+2 kelas-B), H1 lolos uji-buta β=1,0004±0,0004
- **[NASKAH]** [PSI-SIG_Naskah_Fondasi_Gelombang1.md](docs/PSI-SIG_Naskah_Fondasi_Gelombang1.md) · 30 Jul — Fondasi Analitik Keluarga Graf-Tumbuh Kun: Kovariansi Spektral, Limit Lokal Ekor-Berat, dan Kegagalan Konsentrasi Estimator Dimensi
  <br>↳ T3: audit-mesin lolos ketiga uji. T1: b1/N=3-8/N menjadi teorema, tetapi ekor derajat P(deg≥d)~d^-1,32 menempatkan kun di kelas ekor-berat. T4: γ=0,35 menggugurkan γ=1; H-KASKADE …
- **[NASKAH]** [Teori_Idris_Narasi_Populer.md](docs/Teori_Idris_Narasi_Populer.md) · 27 Agu — Ruang-Waktu dari Informasi: Perjalanan Teori Idris
  <br>↳ 28.640 graf: tak satu pun melampaui 2√2, eksak; R²=0,999999; signature (1,3) 99,3%; 26 lolos, 21 difalsifikasi; mesin lama lulus 1/4, konstruksi baru 4/4 syarat geometri
- **[NASKAH]** [Teori_Idris_Rangkuman_Review.md](docs/Teori_Idris_Rangkuman_Review.md) · 8 Sep — Teori Idris — Rangkuman Lengkap untuk Review Ahli
  <br>↳ Neraca kolom-status: 26 LOLOS, 21 DIFALSIFIKASI, 9 AKTIF-BERISIKO, 11 BELUM-DIUJI (+1 sebagian-diuji); hasil campuran lintas sektor kuantum, termodinamika, signature, dan materi
  <br>⤷ `figur/AUDIT_review.png` · `docs/PSI-SIG_Tanggapan_KajianReview.md`
- **[NASKAH]** [Teori_Idris_Tinjauan_Menyeluruh.md](docs/Teori_Idris_Tinjauan_Menyeluruh.md) · 27 Okt — Tinjauan Teori Idris — capaian, hambatan, falsifikasi, dan kontribusi (10 Juli – 27 Oktober 2026)
  <br>↳ Neraca 70 entri: 26 lolos, 23 difalsifikasi, 9 aktif-berisiko, 11 belum-diuji, 1 sebagian; D=0,035 bukan sifat penggaris-4D, limitnya tepat 4; A8 gugur pada 7,9σ
  <br>⤷ `figur/TINJAUAN_ringkas.png` · `data/neraca_sejarah.json`, `data/TINJ_D_eksak.json`, `data/prereg_TINJ_D.json`
- **[NASKAH]** [Naskah_HasilNegatif_DimensiEmergen.md](docs/Naskah_HasilNegatif_DimensiEmergen.md) · 3 Nov — Pitfalls in claiming emergent four-dimensionality from finite graphs: an exact finite-size law, a no-go for static selection, and five …
  <br>↳ ds=4,677 di L=12; fit tiga-parameter memberi d∞=4,560±0,103, melampaui nilai sejati 0,560; hukum eksak (ds−4)L²→C=2π²⟨1/c⟩ terverifikasi; empat konstruksi dan uji no-go gugur
  <br>⤷ `figur/fss_trap.png`, `figur/audit_neraca.png` · `data/fss_hiperkubik.json`

### 2.3 Arah baru dan penilaian makalah pengguna

*Usulan arah setelah stagnasi, makalah PSI v1.0 dan ramalan pelanggaran Lorentz kristal K4-nya (D13), kajian review pengguna, dan penilaian naskah kiriman.*

- **[KAJIAN]** [PSI-SIG_Analisis_Kerangka_Lain.md](docs/PSI-SIG_Analisis_Kerangka_Lain.md) · 15 Jul — Analisis lintas-kerangka — empat usulan ToE model-lain sebagai bahan
  <br>↳ K=βL_sym+lnZ terbukti eksak (residual 10^-16 di β=0,5/1/2); belah dua-waktu: suku modular Δ=0 (waktu-s), disipatif Δ=+0,034 (waktu-τ); D_H≈2,5 Qwen sejajar d_s→2 kita
  <br>⤷ `figur/toe_frameworks_analysis.png` · `data/toe_comparison.csv`
- **[KOREKSI]** [PSI-SIG_Analisis_Terobosan_Utang.md](docs/PSI-SIG_Analisis_Terobosan_Utang.md) · 17 Jul ✍ — Analisis Menyeluruh & Paket Terobosan Utang Teori Idris
  <br>↳ Transit menembus 4,0 adalah artefak saturasi; plateau sejati dinamik 4,277, statik 4,138, selisih terhadap FSS Pak Syams 0,015; baris CMB terkait dicabut
  <br>⤷ `figur/rediagnosis_L20.png` · `kode/estimator_walk_sub.py`
- **[NASKAH]** [PSI-SIG_Analisis_Terobosan_Utang(1).md](docs/PSI-SIG_Analisis_Terobosan_Utang%281%29.md) · 17 Jul ✍ — Analisis Menyeluruh & Paket Terobosan Utang Teori Idris
  <br>↳ Transit 4,0 terbukti artefak saturasi ukuran-hingga; plateau sejati dinamik 4,277, statik 4,138 (selisih FSS 0,015); J=0 untuk n=2, J≠0 97% untuk n=3
  <br>⤷ `figur/rediagnosis_L20.png` · `kode/estimator_walk_sub.py`, `kode/jarlskog_toy.py`
- **[NASKAH]** [PSI-SIG_Analisis_Terobosan_Utang(2).md](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) · 18 Jul ✍ — Analisis Menyeluruh & Paket Terobosan Utang Teori Idris
  <br>↳ Transit ke 4,0 terbukti artefak; plateau dinamik=4,277, statik=4,138 (selisih validasi 0,015); baris CMB dicabut; FSS statik d∞=4,046±0,006; Jarlskog n=2 nol, n=3 tak-nol (97%)
  <br>⤷ `figur/mesin_uji_gelombang2.png`, `figur/rediagnosis_L20.png` · `kode/estimator_walk_sub.py`, `kode/jarlskog_real.py`, `kode/jarlskog_toy.py`
- **[KAJIAN]** [PSI-SIG_Analisis_MakalahImajiner.md](docs/PSI-SIG_Analisis_MakalahImajiner.md) · 27 Jul — Analisis Makalah "Struktur Imajiner sebagai Orientasi Informasi Kuantum" (FKI-SIL)
  <br>↳ J²=-I dan cacat-graf C_vw terkonfirmasi (maks 1,36); tapi rediscovery tanpa-sitasi, gauge satu-J hanya U(1), dan konflik rotasi-Wick dengan PSI
  <br>⤷ `figur/imajiner_analysis.png`
- **[KAJIAN]** [PSI-SIG_Analisis_NaskahHamiltonian.md](docs/PSI-SIG_Analisis_NaskahHamiltonian.md) · 27 Jul — Analisis Naskah "PSI — Versi Hamiltonian Graf" (formalisasi-aksiomatik PSI-sendiri)
  <br>↳ Naskah = fondasi-ontologis bersih tetapi memilih L komb, Hermitian-murni, dan asumsi graf-reguler yang sudah dilampaui PSI-matang (L sym [0,2], K skew, no-go §4.40)
  <br>⤷ `figur/naskah_hamiltonian_analysis.png`
- **[KAJIAN]** [PSI-SIG_Analisis_Naskah6Terobosan.md](docs/PSI-SIG_Analisis_Naskah6Terobosan.md) · 27 Jul — Analisis Naskah "6 Terobosan Besar" (Ramanujan–Lindblad–5D)
  <br>↳ Dari enam: dua-rigor (T1, T2), dua-tegang/kontradiksi (T3, T6), dua-intuisi-benar-tak-terbukti (T4, T5); ide-inti selaras-PSI tapi register-overclaim dan satu-kontradiksi-mekanis.
  <br>⤷ `figur/naskah_6terobosan_analysis.png`
- **[KAJIAN]** [PSI-SIG_Dosir_TinjauanDimensiSignature.md](docs/PSI-SIG_Dosir_TinjauanDimensiSignature.md) · 31 Jul — Dosir — Sintesis dua teks-tinjauan pengguna: cacah-dimensi (putaran-1) dan struktur-$i$ (putaran-2)
  <br>↳ 87,6% siklus berholonomi nol; frustrasi kausal 12,4% siklus-terpendek lolos dua kontrol; tiga koreksi K1–K3 atas putaran-1; tak satu pun teks memberi mekanisme penurun …
  <br>⤷ `figur/KONF1_probe.png` · `docs/PSI-SIG_CLIF_SignatureAljabar.md`
- **[KAJIAN]** [Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md](docs/Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md) · 8 Sep ✍ — Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md
  <br>↳ Kajian menemukan beberapa klaim benar bersyarat, sebagian lebih kuat dari premis; angka 26 LOLOS dan 21 DIFALSIFIKASI diperlakukan sebagai laporan penulis, bukan reproduksi
  <br>⤷ `docs/Teori_Idris_Rangkuman_Review.md`
- **[CAMPURAN]** [PSI-SIG_Tanggapan_KajianReview.md](docs/PSI-SIG_Tanggapan_KajianReview.md) · 8 Sep — Tanggapan atas Kajian Review: sebelas temuan diterima, dua obstruksi baru terbukti, satu klaim saya dicabut
  <br>↳ Pemangkasan menaikkan d̂_MM (3,97→5,18), membatalkan mekanisme diusulkan; cover ground-truth hilang 80,9% di bawah cap; sumber defisit 3,44 tetap tak-terdiagnosis; HC-M dinyatakan …
  <br>⤷ `figur/AUDIT_review.png` · `data/AUDIT_pruning.json`, `data/AUDIT_verifikasi.json`, `data/AUDIT_struktural.json` · `docs/Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md`, `docs/PSI-SIG_Analisis_MakalahImajiner.md`
- **[RANCANGAN]** [Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md](docs/Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md) · 9 Sep ✍ — Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md
  <br>↳ Usulan arah penelitian pengguna (8 September 2026): geometri efektif didefinisikan lewat respons yang dapat diakses pengamat pada sebagian graf.
  <br>⤷ `docs/Teori_Idris_Rangkuman_Review.md`
- **[KAJIAN]** [PSI-SIG_Dosir_ArahBaru_ResponsAljabar.md](docs/PSI-SIG_Dosir_ArahBaru_ResponsAljabar.md) · 9 Sep — Dosir penilaian: usulan arah-baru (respons pengamat, aljabar efektif, kausalitas)
  <br>↳ Enam klaim (V1–V6) terkonfirmasi; ruang skew invarian K6 dan C8 berdimensi 0; obstruksi ekuivarians jadi fakta struktural; kriteria komutan dinilai paling berharga
  <br>⤷ `figur/ARAH_verifikasi.png` · `data/ARAH_verif1.json` · `docs/Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md`
- **[KAJIAN]** [PSI-SIG_Penilaian_MakalahNormaInterferensi.md](docs/PSI-SIG_Penilaian_MakalahNormaInterferensi.md) · 27 Okt — Penilaian makalah "Norma Idrisy dan Interferensi Idrisy"
  <br>↳ Ketiga teorema Level-2 tegak eksak: Teorema 2 galat maksimum 5,4×10⁻¹⁵ pada 240 percobaan; Teorema 4 galat maksimum 4,3×10⁻¹⁴ pada 65 titik; namun Teorema 4 diturunkan ke …
  <br>⤷ `figur/IDRISY_penilaian.png` · `data/IDRISY_verif.json` · `kode/verifikasi_idrisy.py` · `makalah/Makalah_Norma_Interferensi_Idrisy.pdf`
- **[KAJIAN]** [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md) · 28 Okt — Penilaian makalah *Teori Idris: Sintesis Terpadu Makalah I–IV* — uji-jatuh dan kelayakan jahit
  <br>↳ Inti analitik benar; tiga angka harus diganti, dua klaim terpasang oleh konstruksi atau protokol, satu klaim lolos uji berisiko; penjahitan mungkin hanya sebagai sektor materi …
  <br>⤷ `figur/SINT_ujijatuh.png` · `data/prereg_SINT.json`, `data/prereg_SINT_T6.json`, `data/SINT_ujijatuh_data.json`, `data/prereg_SINT_T5c.json`, `data/prereg_SINT_T5b.json` · `kode/uji_hiperbolik.py`, `kode/psi_jembatan.py`, `kode/uji_siegel.py`, `kode/kecepatan.py`, `kode/idrisy_numerik.py`
- **[NASKAH]** [PSI-SIG_Usulan_Postulat_dari_Sintesis.md](docs/PSI-SIG_Usulan_Postulat_dari_Sintesis.md) · 28 Okt — Usulan kontribusi makalah Sintesis ke postulat Teori Idris
  <br>↳ S1 mengubah P1 jadi P1′; S6 dipecah: τ ke P2, panah ke P5, entropi keluar (gugur); S2/S3 turun; T6 kembali hingga 10⁻¹³–10⁻¹²; T3 turun pada 12–13 dari 23 interval
  <br>⤷ `data/kunci_postulat_revisi_makalah.json` · `kode/planck.py`, `kode/t5b.py` · `docs/PSI-SIG_Penilaian_MakalahSintesis.md`
- **[RANCANGAN]** [PSI-SIG_ArahBaru_PascaStagnasi.md](docs/PSI-SIG_ArahBaru_PascaStagnasi.md) · 3 Nov — Arah baru pasca-stagnasi: tiga rute yang tidak memasang jawabannya
  <br>↳ Audit neraca: 26 entri lolos semuanya tercatat sebelum pra-registrasi pertama. §2 menghitung eksak eksponen lokal 1,50/1,00/0,50/0,08/0,00 untuk d=1..5. Uji dinamis Rute 1 belum …
  <br>⤷ `figur/perpotongan_marginal.png`, `figur/audit_neraca.png` · `data/perpotongan_Zd.json`
- **[KAJIAN]** [Lampiran — Rujukan Matematis per Postulat.md](docs/Lampiran%20%E2%80%94%20Rujukan%20Matematis%20per%20Postulat.md) · 3 Nov ✍ — Lampiran — Rujukan Matematis per Postulat
  <br>↳ Sembilan rujukan dipetakan: R1, R2, R3, R5 berkekuatan Formal; R4, R6, R7, R8 Struktural; R9 Motivasi; tujuh kebutuhan tambahan tidak dimuat buku Grinberg
- **[KAJIAN]** [PSI-SIG_Dosir_LampiranGrinberg.md](docs/PSI-SIG_Dosir_LampiranGrinberg.md) · 3 Nov — Dosir penilaian: Lampiran Rujukan Matematis per Postulat (Grinberg 2025)
  <br>↳ R4 gugur: langit-langit 0,557n, tiada plateau, terbaca 0,215n dalam jendela; R9 dikoreksi (βc≈0,70); R8 masih rancangan, belum dijalankan
  <br>⤷ `figur/hiperkubus_uji.png` · `docs/Lampiran — Rujukan Matematis per Postulat.md`
- **[KAJIAN]** [PSI-SIG_Dosir_MakalahPSI_v1.md](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) · 19 Nov — Dosir penilaian: makalah "Postulat Supremasi Informasi dan kemunculan geometri tiga dimensi serta jam relasional pada graf" (v1.0, 19 …
  <br>↳ Proposisi 1 terkonfirmasi eksak (0,0,0,1,86 untuk n=1..5); Tabel Uji 3 tereproduksi dalam 4×10⁻⁴; lema β₁≥3 terbukti; enam dari tujuh kriteria §8 terpenuhi
  <br>⤷ `figur/verifikasi_makalah_psi.png` · `data/uji_makalah_seleksi.json`
- **[GUGUR]** `KJ1` [PSI-SIG_ArsitekturDuaPanah_KJ1.md](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) · 19 Nov — Arsitektur dua-panah dan vonis KJ1: panah ruang berteorema, panah waktu gugur pada pembawa difusif
  <br>↳ Sebaran tiga estimator dimensi 1,80–2,65 dan melebar dengan n (ambang beku >1,0 = bukan manifold-like) → GUGUR; kriteria kembar-penuh lulus (0,00–0,05%), tetapi syarat HKM harfiah …
  <br>⤷ `figur/KJ1_vonis.png` · `data/KJ1_kalibrasi.json`, `data/prereg_KJ1.json`, `data/KJ1_hasil.json`
- **[RANCANGAN]** [PSI-SIG_LIV_K4_Ramalan.md](docs/PSI-SIG_LIV_K4_Ramalan.md) · 2 Des — D13 — Ramalan pelanggaran Lorentz dari simpul spin-1 kristal $K_4$ bebas
  <br>↳ Hukum c(n̂) = S₂(n̂)/8 eksak pada 4.000 arah (residu 3×10⁻¹⁶); tujuh kontrol lulus. Polarimetri GRB 160623A (|η| < 5,8×10⁻¹⁶, 95%) menuntut ℓ ≤ 2,5×10⁻¹⁵ ℓ_P pada arah terburuk …
  <br>⤷ `figur/LIV_K4.png` · `data/prereg_LIV_K4.json`, `data/LIV_K4_hasil.json` · `kode/liv_k4.py`, `kode/fig_liv_k4.py`
- **[RANCANGAN]** [Arah_Baru_Teori_Idris_2026-12-15.md](docs/Arah_Baru_Teori_Idris_2026-12-15.md) · 15 Des — Arah baru pengembangan Teori Idris I sesudah analisis graf
  <br>↳ D13 dan konjektur spin-1 memakai simpul pita yang sama untuk dua peran; roda-C₃ adalah subdivisi K₄; jalan Grover simetris balik-waktu sedangkan sektor K_skew menuntut sebaliknya.

### 2.4 Bibit dan kristal K4, proses D2, dan sektor partikel (Desember 2026)

*Jalur PSI III–V: kristal K4, jalan Grover, foton-siklus, proses Hodge–Dirac D2 dan versi waktu diskretnya, Teorema 3+1, kamus Planck, vakum dan kopling materi–foton, massa, vakum kopling kuat Néel, dinding domain, foton tautan kuantum, Driston, dan telaah arah yang menyertainya.*

- **[NASKAH]** [PSI-0_Kiralitas_Graf_Lengkap.md](docs/PSI-0_Kiralitas_Graf_Lengkap.md) · 10 Des — PSI-0 dan kiralitas graf lengkap — bukti umum dan rumusan postulat
  <br>↳ Kristal penutup abelian maksimal Kₙ kiral tepat bila n genap; dicek numerik untuk K₄–K₈. Kiralitas menyingkirkan K₃.
- **[RANCANGAN]** [PSI_v1.1_Usulan_Revisi_Postulat.md](docs/PSI_v1.1_Usulan_Revisi_Postulat.md) · 10 Des — Usulan revisi postulat — PSI v1.1
  <br>↳ Prinsip bibit dinamai "informasi minimal". PSI V tetap postulat. Kemudian ditambah PSI VI′-M (Prinsip Satu Metrik).
- **[NASKAH]** [Rangkuman_Sesi_2026-12-10.md](docs/Rangkuman_Sesi_2026-12-10.md) · 10 Des — Rangkuman sesi 10 Desember 2026 — arah baru Teori Idris I
  <br>↳ Dengan ketiga arus K₄ dipertahankan, dimensi melompat dari 3 ke 5, jadi dimensi 4 mustahil di jalur grup. H-RW v1 gugur (d = 3,678); v2 sebagian (z = 1,006, d = 3,805, rasio front …
- **[KAJIAN]** [Telaah_Teori_Terdekat.md](docs/Telaah_Teori_Terdekat.md) · 10 Des — Teori terdekat dengan Teori Idris: telaah dari sudut rekayasa balik
  <br>↳ Kiralitas kristal K₄ dan menu dimensi Bass–Guivarc'h sudah dikenal; yang mungkin baru hanya tafsiran fisisnya.
- **[KAJIAN]** [Telaah_Graf_Arah_Program_2026-12-10.md](docs/Telaah_Graf_Arah_Program_2026-12-10.md) · 10 Des — Telaah graf pengetahuan Teori Idris I — diagnosis stagnasi dan usulan arah
  <br>↳ Ke-18 entri sesudah pra-registrasi pertama jatuh di lima area dan tak satu pun lolos; klaster hijau belum pernah diserang. Diusulkan satu rantai kerja dan pembekuan enam jalur …
- **[KAJIAN]** [Telaah_ReverseEngineering_Unifisika_2026-12-13.md](docs/Telaah_ReverseEngineering_Unifisika_2026-12-13.md) · 13 Des — Rekayasa balik dari Unifisika: teori mapan sebagai keluaran utang Teori Idris
  <br>↳ Lima jalur lolos saringan (QCA, Hořava–Lifshitz, quantum graphity, Model 331, himpunan kausal). Klaim awal soal birefringen QCA tersalip sesudah makalah asli dibaca.
- **[CAMPURAN]** [PSI-SIG_UjiJ1_KristalK4_2026-12-13.md](docs/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md) · 13 Des — Uji J1 pada kristal K₄: graf Cayley, jalan skalar, dan dispersi jalan Grover
  <br>↳ Graf Cayley (lolos); jalan skalar tetangga-terdekat trivial (Lema 5, keluarga tertutup); dispersi genap (Lema 6), kerucut isotrop v = 1/√6 ber-Chern 0, trio spin-1 ber-Chern (−2 …
- **[KAJIAN]** [Analisis_Jalur_Teori_Idris_2026-12-15.md](docs/Analisis_Jalur_Teori_Idris_2026-12-15.md) · 15 Des — Analisis jalur graf pengetahuan Teori Idris I
  <br>↳ K_skew simpul paling sentral; tujuh klaim hidup bergantung pada 𝔻 yang gugur; 68 dari 90 observabel tanpa jalur dari postulat.
- **[KAJIAN]** [Telaah_ReverseEngineering_Unifisika_Putaran2_2026-12-17.md](docs/Telaah_ReverseEngineering_Unifisika_Putaran2_2026-12-17.md) · 17 Des — Rekayasa balik dari Unifisika, putaran kedua
  <br>↳ Lima lintasan L1–L5; orientasi dari bipartisi adalah gauge murni (Lema 7); model Kitaev pada kisi hiperoktagon memberi logam Majorana (literatur).
- **[KAJIAN]** [Telaah_Menyeluruh_Teori_Idris_2026-12-17.md](docs/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md) · 17 Des — Telaah menyeluruh Teori Idris I per 17 Desember 2026
  <br>↳ Penutup nilpoten langkah-2 dari K₄ bergirth 20 dan bertumbuh polinomial berderajat 9, jadi prinsip girth maksimum gugur (Lema 12). Dokumen master dinilai tidak selaras dengan …
  <br>⤷ `data/prereg_girth_nilpoten2_K4.json`
- **[LOLOS]** [PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md](docs/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md) · 17 Des — Uji L1–L3: foton-siklus tanpa birefringen
  <br>↳ Selisih cabang ≤ 3,8×10⁻¹⁴; Chern trio (2, 0, −2) untuk X dan (−2, 0, 2) untuk X*. Komponen j = 4 hukum D13 tak mungkin berasal dari medan gauge.
  <br>⤷ `data/prereg_L1_fotonSiklus_2026-12-17.json`, `data/L1_hasil.json`
- **[LOLOS]** [PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md](docs/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md) · 17 Des — Uji L1b: anisotropi dispersi foton-siklus
  <br>↳ α(n̂) = −13/80 + K₄/24; foton subluminal dengan E_QG,2 = 1,70–1,85 E_P di bawah ℓ = ℓ_P, lolos tanpa daya gugur.
  <br>⤷ `data/prereg_L1b_anisotropiFoton_2026-12-17.json`, `data/L1b_hasil.json`
- **[LOLOS]** [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md) · 17 Des — Uji L1c: bukti eksak degenerasi foton-siklus dan uji pemisah anisotropi
  <br>↳ Lema 13 kini teorema; dispersi foton adalah fonon BCC dua tetangga. Kesamaan a₄ juga muncul di intan, jadi konjektur C-a4 turun menjadi sifat generik.
  <br>⤷ `data/prereg_L1c_bukti_pemisah_a4_2026-12-17.json`, `data/U4_intan.json`
- **[KAJIAN]** [Telaah_Unifisika_AturanGerak_D_2026-12-17.md](docs/Telaah_Unifisika_AturanGerak_D_2026-12-17.md) · 17 Des — Telaah Unifisika untuk keputusan aturan gerak sektor siklus (D1–D3)
  <br>↳ D4 versi kerucut skalar tertutup; direkomendasikan D2 dengan D4 sebagai pesaing.
- **[LOLOS]** [PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) · 17 Des — Uji D2: satu kerucut cahaya sama dengan satu metrik
  <br>↳ |A_f|² = 8 tepat; bobot (1, 4, 1/4) memenuhi w₀w₂/w₁² = 1/64; kedua laju 1 dengan selisih 9,7×10⁻⁸. B1 memberi rasio laju 4 dan gugur sebagai prinsip.
  <br>⤷ `data/prereg_D2_satuKerucut_2026-12-17.json`, `data/D2_hasil.json`
- **[LOLOS]** [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) · 17 Des — Uji D2-diskret: jalan Szegedy berbobot Hodge
  <br>↳ Satu kerucut bertahan di waktu diskret: semua sektor berlaju 2κ = 0,3171614 (selisih 9,7×10⁻⁸). Vonis "gagal sebagian" pada R6 dikoreksi sore hari sebagai galat konvensi K₄ dalam …
  <br>⤷ `data/prereg_D2diskret_SzegedyHodge_2026-12-17.json`, `data/D2diskret_R1R4.json`, `data/D2diskret_R6.json`
- **[SEBAGIAN]** [PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md](docs/PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md) · 17 Des — Uji H-RW v3: intan kausal di ruang nyata untuk proses D2-diskret
  <br>↳ z = 1,003; d = 3,868 (masuk jendela lolos untuk pertama kali); rasio front 1,076 di atas ambang 1,05.
  <br>⤷ `data/prereg_HRW_v3_D2diskret_2026-12-17.json`, `data/HRW_v3_hasil.json`
- **[SEBAGIAN]** [PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md](docs/PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md) · 17 Des — Uji H-RW v4: kotak besar untuk proses D2-diskret
  <br>↳ d = 3,955 dan naik; z = 0,9996; rasio front turun sampai 1,055, masih di atas 1,05. Laju grup terbesar sama dengan laju IR 2κ, jadi kerucut terluar bulat.
  <br>⤷ `data/prereg_HRW_v4_D2_kotakBesar_2026-12-17.json`, `data/HRW_v4_hasil.json` · `kode/kristal_k4/hrw_d2_f32.py`
- **[LOLOS]** [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md) · 17 Des — Teorema 3+1: ruang-waktu tiga ruang dan satu waktu sebagai keluaran postulat PSI
  <br>↳ Uji jatuh buta lolos: Hessian fase tak pernah nol (0 dari 14.355), bobot pita datar 4,9×10⁻³¹. Teorema bersyarat pada PSI V, VI′, VI′-M; tidak dihitung sebagai entri lolos neraca.
  <br>⤷ `data/prereg_Teorema31_ujiJatuh_2026-12-17.json`, `data/Teorema31_ujiJatuh.json`
- **[LOLOS]** [PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md) · 17 Des — Kamus Planck: arti h dalam proses D2-diskret
  <br>↳ cτ/ℓ = 2√2κ = 0,4485; energi trio 3,06 ħc/ℓ; batas LHAASO memberi ℓ ≤ 3×10⁷ ℓ_P, sehingga trio tidak dapat dibaca langsung sebagai fermion yang dikenal.
  <br>⤷ `data/prereg_KamusPlanck_D2_2026-12-17.json`, `data/KamusPlanck_hasil.json`
- **[SEBAGIAN]** [PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md](docs/PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md) · 17 Des — Uji entropi keterjeratan vakum: mengunci ℓ/ℓ_P pada kristal K₄
  <br>↳ Hukum luas tepat; η = 0,250–0,311 pada lima potongan, sehingga ℓ/ℓ_P = 1,00–1,11 bersyarat pada V1 dan V2. Isotropi gagal sebagian, jadi hasilnya rentang.
  <br>⤷ `data/prereg_EntropiVakum_K4_2026-12-17.json`, `data/EntropiVakum_hasil.json` · `kode/kristal_k4/entropi_vakum.py`
- **[LOLOS]** [PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md](docs/PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md) · 17 Des — Uji isi energi rendah di bawah V1
  <br>↳ Tepat delapan moda tak bermassa di Γ: dua medan Dirac tak bermassa, tanpa pengganda, kiralitas bersih nol.
  <br>⤷ `data/prereg_IsiIR_V1_K4_2026-12-17.json`, `data/IsiIR_hasil.json`
- **[KAJIAN]** [Telaah_Unifisika_KoplingMateriFoton_2026-12-17.md](docs/Telaah_Unifisika_KoplingMateriFoton_2026-12-17.md) · 17 Des — Telaah Unifisika: mencari aturan kopling materi ke foton
  <br>↳ Usulan aturan K-b: turunan luar kovarian dengan fase foton di tiap sisi.
- **[LOLOS]** [PSI-SIG_UjiKoplingKb_K4_2026-12-17.md](docs/PSI-SIG_UjiKoplingKb_K4_2026-12-17.md) · 17 Des — Uji kopling materi–foton (aturan K-b)
  <br>↳ Kovarian gauge sampai ketelitian mesin; aras Landau relativistik E²ₙ = 2nB dengan c = 1. Jalur K₄ dengan K-b adalah elektrodinamika dua medan Dirac bermuatan sama, tak kiral.
  <br>⤷ `data/prereg_KoplingKb_K4_2026-12-17.json`, `data/KoplingKb_hasil.json`
- **[CAMPURAN]** [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) · 17 Des — Uji Bocor Kiralitas
  <br>↳ Paritas umum (Lema 33) melindungi foton di bawah pengisian barisentrik (|h| ≤ 2,1×10⁻¹⁵); pengisian fluks rata bocor sekitar 9,6 orde di atas batas data. Data memilih cara …
  <br>⤷ `data/prereg_BocorKiralitas_K4_2026-12-17.json`, `data/adendum1_BocorKiralitas_K4_2026-12-17.json`, `data/adendum2_BocorKiralitas_K4_2026-12-17.json`, `data/BocorKiralitas_baris.json`, `data/BocorKiralitas_hasil.json` · `kode/kristal_k4/kiral_lib.py`
- **[RANCANGAN]** [Rancangan_UjiMassa_K4_2026-12-17.md](docs/Rancangan_UjiMassa_K4_2026-12-17.md) · 17 Des — Rancangan Uji Massa
  <br>↳ Dibekukan dengan perubahan tercatat sebagai prereg d9486009.
  <br>⤷ `kode/kristal_k4/kiral_lib.py`
- **[CAMPURAN]** [PSI-SIG_UjiMassa_K4_2026-12-17.md](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) · 17 Des — Uji Massa: bentuk, keunikan, dan keamanan suku massa materi bermuatan
  <br>↳ Massa nol terkunci di teori sekarang; suku massa invarian rotasi hanya keluarga aS + bN dengan semua medan bermassa sama. Massa menuntut bahan baru, dan isinya dua fermion kembar.
  <br>⤷ `data/prereg_UjiMassa_K4_2026-12-17.json`, `data/adendum1_UjiMassa_K4_2026-12-17.json`, `data/UjiMassa_baris.json`, `data/UjiMassa_hasil.json` · `kode/kristal_k4/massa_lib.py`
- **[RANCANGAN]** [Daftar_Periksa_PraRegistrasi_2026-12-17.md](docs/Daftar_Periksa_PraRegistrasi_2026-12-17.md) · 17 Des — Daftar Periksa Pra-Registrasi
  <br>↳ Berlaku untuk setiap pra-registrasi sesudah 17 Desember 2026.
- **[KAJIAN]** [Telaah_ReverseEngineering_Unifisika_Putaran3_2026-12-17.md](docs/Telaah_ReverseEngineering_Unifisika_Putaran3_2026-12-17.md) · 17 Des — Rekayasa balik dari Unifisika, putaran ketiga
  <br>↳ Lintasan terkuat: elektrodinamika kisi berfermion staggered, tempat massa lahir spontan pada kopling kuat.
- **[RANCANGAN]** [Rancangan_UjiKoplingKuat_K4_2026-12-17.md](docs/Rancangan_UjiKoplingKuat_K4_2026-12-17.md) · 17 Des — Rancangan Uji Vakum Kopling Kuat
  <br>↳ Dibekukan sebagai prereg KoplingKuat tahap 1–2.
- **[CAMPURAN]** [PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) · 18 Des — Uji Kopling Kuat: vakum memecah simetri sendiri, tetapi massanya bukan massa Dirac murni
  <br>↳ Vakum Néel minimum global tunggal di ketiga varian. Massa spontan orde nol bukan mS murni.
  <br>⤷ `data/prereg_KoplingKuat_K4_tahap1_2026-12-18.json`, `data/prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json`, `data/prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json`, `data/prereg_KoplingKuat_K4_tahap2_2026-12-18.json`, `data/KoplingKuat_K4_I.json`, `data/KoplingKuat_K4_II.json`, `data/KoplingKuat_K4_P3.json`, `data/KoplingKuat_gerbang_v3.json`, `data/KoplingKuat_gerbang_v2.json` · `kode/kristal_k4/kuat_lib.py`
- **[KAJIAN]** [Telaah_Passarelli_InformasiKuantum_2026-12-19.md](docs/Telaah_Passarelli_InformasiKuantum_2026-12-19.md) · 19 Des — Telaah: arah Teori Idris dari Physical Principles of Quantum Information (Passarelli)
  <br>↳ Tidak ada teori target; yang dipakai hanya alat.
- **[CAMPURAN]** [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) · 19 Des — Uji Dinding Domain: dua vakum Néel dihubungkan simetri eksak
  <br>↳ Konjugasi muatan C dan paritas umum memetakan +Néel ke −Néel (Lema 47–49); pemecahnya sekelas dengan massa tegas yang sudah ditutup (dilema, Akibat 50). Dinding netral bertegangan …
  <br>⤷ `figur/ilustrasi_UjiDindingDomain_K4.png` · `data/prereg_DindingDomain_K4_tahap1_2026-12-19.json`, `data/prereg_DindingDomain_K4_tahap1v2_2026-12-19.json`, `data/prereg_DindingDomain_K4_tahap1v3_2026-12-19.json`, `data/prereg_DindingDomain_K4_tahap1v4_2026-12-19.json`, `data/prereg_DindingDomain_K4_tahap2_2026-12-19.json`, `data/DindingDomain_K4_hasil.json`, `data/DindingDomain_gerbang_v4.json`, `data/DindingDomain_gerbang.json`, `data/DindingDomain_gerbang_v3.json` · `kode/kristal_k4/wall_lib.py`
- **[CAMPURAN]** [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) · 19 Des — Uji η kopling kuat: panjang sisi graf turun di bawah panjang Planck
  <br>↳ η(x) = κx² ln(1/x²) (Lema 51); di tepi wilayah sah η = 0,053–0,100, sehingga ℓ/ℓ_P = 0,46–0,63. Nilai C12 tidak tercapai di rezim yang memberi massa.
  <br>⤷ `data/prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json`, `data/prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json`, `data/prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json`, `data/EtaKoplingKuat_K4_hasil.json`, `data/EtaKoplingKuat_gerbang.json`
- **[RANCANGAN]** [Rancangan_UjiSatuDomain_K4_2026-12-19.md](docs/Rancangan_UjiSatuDomain_K4_2026-12-19.md) · 19 Des — Rancangan Uji Satu Domain
  <br>↳ Dibekukan sebagai prereg SatuDomain tahap 1–2.
- **[SEBAGIAN]** [PSI-SIG_UjiSatuDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) · 19 Des — Uji Satu Domain: angkatan informasi minimal bertahan hanya di kopling sangat kuat
  <br>↳ Tata Néel meleleh pada T 30–90 kali di bawah celah loncat; satu domain bertahan hanya pada kopling sangat kuat, tempat ℓ/ℓ_P ≤ 0,27–0,35. Ketegangan dengan C12 menajam.
  <br>⤷ `data/prereg_SatuDomain_K4_tahap1_2026-12-19.json`, `data/prereg_SatuDomain_K4_tahap2_2026-12-19.json`, `data/prereg_SatuDomain_K4_tahap2v2_2026-12-19.json`, `data/SatuDomain_K4_hasil.json` · `kode/kristal_k4/sd/ising.c`, `kode/kristal_k4/sd/kmc.c`
- **[LOLOS]** [PSI-SIG_UjiFrontLR_D2_2026-12-19.md](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) · 19 Des — Uji Front Lieb–Robinson: tepi gelombang D2 bulat dalam 2%
  <br>↳ Front-ε isotrop dalam 2% dan terus membulat; rasio 1,055 lama milik sebaran massa. Vonis memakai T = 250 (tidak buta).
  <br>⤷ `figur/front_LR_D2.png` · `data/prereg_FrontLR_D2_tahap1_2026-12-19.json`, `data/prereg_FrontLR_D2_tahap1v2_2026-12-19.json`, `data/prereg_FrontLR_D2_tahap2_2026-12-19.json`, `data/FrontLR_D2_hasil.json` · `kode/kristal_k4/hrw_d2_f32.py`, `kode/kristal_k4/lr/lr_front.py`
- **[KAJIAN]** [Telaah_ReverseEngineering_EraPlanck_2026-12-19.md](docs/Telaah_ReverseEngineering_EraPlanck_2026-12-19.md) · 19 Des — Telaah reverse engineering: era Planck dan awal alam semesta
  <br>↳ Tiga arah uji: batas kerapatan energi, pantulan, spektrum primordial.
- **[CAMPURAN]** [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) · 19 Des — Uji R1: batas kerapatan energi dari lingkaran energi proses D2
  <br>↳ Sektor fermion terbatas, ρ_max = 2,5–3,9 ρ_P; sektor foton Kogut–Susskind tak terbatas karena okupasinya tak terbatas.
  <br>⤷ `data/prereg_R1_RhoMax_tahap1_2026-12-19.json`, `data/prereg_R1_RhoMax_tahap2_2026-12-19.json`, `data/R1_RhoMax_hasil.json`
- **[RANCANGAN]** [Rancangan_UjiR3R2_SpektrumPrimordial_2026-12-19.md](docs/Rancangan_UjiR3R2_SpektrumPrimordial_2026-12-19.md) · 19 Des — Rancangan uji R3 + R2: spektrum fluktuasi primordial dari proses D2
  <br>↳ Tahap A dijalankan sebagai Uji R3A.
- **[LOLOS]** [PSI-SIG_UjiFotonTautan_K4_2026-12-19.md](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) · 19 Des — Uji foton tautan kuantum pada kristal K₄
  <br>↳ Ruang Gauss-sah sama dengan penutupan dimer rapat jaring srs (Lema 64); energi foton per volume terbatas (Lema 65); fase Coulomb 3D dengan p = 1,022, isotrop sampai 1,7%.
  <br>⤷ `data/prereg_FotonTautan_K4_tahap1_2026-12-19.json`, `data/prereg_FotonTautan_K4_tahap1v2_2026-12-19.json`, `data/prereg_FotonTautan_K4_tahap2_2026-12-19.json`, `data/FotonTautan_K4_hasil.json` · `kode/kristal_k4/ql/build.py`, `kode/kristal_k4/ql/worm.c`
- **[GUGUR]** [PSI-SIG_UjiCP_D2_2026-12-19.md](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) · 19 Des — Uji simetri C dan P pada waktu diskret D2
  <br>↳ Hamiltonian efektif tetap kiral (Lema 69) dan Θ = PK simetri eksak (Lema 68), jadi Z₂ ±Néel eksak juga di waktu diskret. Jalan keluar 4 tertutup.
  <br>⤷ `data/prereg_CP_D2_tahap1_2026-12-19.json`, `data/prereg_CP_D2_tahap1v2_2026-12-19.json`, `data/prereg_CP_D2_tahap2_2026-12-19.json`, `data/CP_D2_hasil.json` · `kode/kristal_k4/cp/cp_lib.py`
- **[GUGUR]** [PSI-SIG_UjiLatarFoton_K4_2026-12-19.md](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) · 19 Des — Uji muatan latar foton tautan kuantum
  <br>↳ Latar menata sektor sisi–muka tetapi merusak tata Néel; P1 gugur di ketiga varian, jadi latar seragam tidak memilih satu tanda Néel.
  <br>⤷ `data/prereg_LatarFoton_K4_tahap1_2026-12-19.json`, `data/prereg_LatarFoton_K4_tahap2_2026-12-19.json`, `data/LatarFoton_K4_hasil.json`, `data/gerbang_LatarFoton.json`
- **[KAJIAN]** [Telaah_Usulan_InformasiEnergi_2026-12-19.md](docs/Telaah_Usulan_InformasiEnergi_2026-12-19.md) · 19 Des — Telaah usulan Pak Syams: satu entitas dasar, dan kesetaraan informasi–energi
  <br>↳ Rata-rata waktu isi tiap sel menuju ½ (Lema 75); bahan untuk definisi Driston dan uji relaksasi.
  <br>⤷ `data/cek_deskriptif_InformasiEnergi.json`
- **[NASKAH]** [Definisi_Driston_K4_2026-12-19.md](docs/Definisi_Driston_K4_2026-12-19.md) · 19 Des — Driston: entitas dasar Teori Idris I (definisi jalur K₄)
  <br>↳ Empat jenis, 20 Driston per sel satuan; ruang, waktu, energi, dan partikel dibaca dari hubungan dan proses atas Driston.
  <br>⤷ `figur/ilustrasi_Driston.png`
- **[SEBAGIAN]** [PSI-SIG_UjiRelaksasiDriston_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) · 19 Des — Uji Relaksasi Driston
  <br>↳ Bit awal larut, tetapi ekornya meluruh dengan pangkat sekitar 1, bukan 3/2 seperti ramalan generik.
  <br>⤷ `figur/relaksasi_Driston.png` · `data/prereg_RelaksasiDriston_tahap1_2026-12-19.json`, `data/prereg_RelaksasiDriston_tahap2_2026-12-19.json`, `data/RelaksasiDriston_delta.csv`, `data/RelaksasiDriston_hasil.json` · `kode/kristal_k4/relaks/relaks_lib.py`, `kode/kristal_k4/relaks/run_relaks.py`
- **[CAMPURAN]** [PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) · 19 Des — Uji Ulang Relaksasi Driston: pemisahan sektor, waktu panjang, dan daftar nada
  <br>↳ Ramalan "peralihan" gugur untuk sektor skalar (pangkat 1,03); penyebabnya nilai eigen ±1 yang bertahan pada empat keluarga bidang (Lema 78). Sektor foton sebagian.
  <br>⤷ `figur/nada_Driston.png` · `data/prereg_RelaksasiDriston2_tahap1_2026-12-19.json`, `data/prereg_RelaksasiDriston2_tahap2_2026-12-19.json`, `data/adendum1_RelaksasiDriston2_2026-12-19.json`, `data/RelaksasiDriston2_delta.csv`, `data/RelaksasiDriston2_hasil.json`, `data/RelaksasiDriston2_lema78.json`, `data/gerbang_RelaksasiDriston2.json` · `kode/kristal_k4/relaks/cepat_lib.py`, `kode/kristal_k4/relaks/run_hist.py`, `kode/kristal_k4/relaks/run_hist_acak.py`
- **[GUGUR]** [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) · 19 Des — Uji R3 tahap A: dapatkah dispersi D2 saja memberi spektrum primordial hampir datar?
  <br>↳ Dimensi spektral ruang D2 menuju 0 di UV (Lema 80); n_s − 1 tidak pernah turun di bawah 2 di 303 arah (Lema 81). Keluarga "spektrum hampir datar dari dispersi D2 tanpa pemuaian" …
  <br>⤷ `figur/R3A_kemiringan_spektrum.png` · `data/prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json`, `data/prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json`, `data/R3A_hasil.json`, `data/gerbang_R3A.json` · `kode/kristal_k4/primordial/prim_lib.py`
- **[RANCANGAN]** [Rumusan_Postulat_Kunci_2026-12-19.md](docs/Rumusan_Postulat_Kunci_2026-12-19.md) · 19 Des — Rumusan postulat kunci Teori Idris I
  <br>↳ Angkatan tidak meregangkan gelombang (Lema 82), jadi PSI-Angkat saja memberi alam yang tidak memuai. Dua paket postulat yang konsisten disusun untuk dipilih.
- **[NASKAH]** [Arsip_Kode_Data_FaseDesember_2026-12-20.md](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md) · 20 Des — Arsip kode, data hasil, figur, dan rekaman run fase Desember 2026
  <br>↳ 44 berkas hasil, 7 figur, 18 berkas kode, dan rekaman run masuk repositori. Hash `cepat_lib.py` dan `prim_lib.py` cocok dengan yang dikutip dokumen ujinya. Batas: kode memakai …
  <br>⤷ `figur/papan_skor_neraca.png` · `kode/kristal_k4`, `kode/papan_skor_neraca_gen.py`
- **[CAMPURAN]** [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) · 21 Des — Uji RV: replikasi mandiri ulasan eksternal *Idris ToE* (skor proyektif, relaksasi foton empat nada, lokalitas pemuaian)
  <br>↳ Skor η lolos: K₄ = 1/8, roda W₄ = 3/32, tak ada pesaing di atas batasnya (A44). Pangkat selubung relaksasi foton 1,515 (rasio terukur/ramalan 0,988), sehingga bacaan t⁻¹ D20 …
  <br>⤷ `figur/papan_skor_neraca_v52.png` · `data/prereg_UjiRV_ReplikasiUlasan_2026-12-21.json`, `data/prereg_UjiRV_tahap2_TidakButa_2026-12-21.json`, `data/hasil_UjiRV_2026-12-21.json` · `kode/uji_rv_relaksasi.py`, `kode/kristal_k4/neraca_v52_kolom.md`

### 2.5 Dimensi emergen, estimator, dan seleksi dimensi

*Fondasi PSI/SIG, kalibrasi estimator d_s, aturan tumbuh awal, uji seleksi-4D (statik, variasional, dinamis), dan finite-size scaling.*

- **[KAJIAN]** [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md) · 10 Jul — Postulat Supremasi Informasi (PSI) & Graf Informasi Spektral (SIG)
  <br>↳ Dokumen menegaskan empat pilar tak berubah, mengukuhkan metodologi CAEM; kalibrasi estimator (v0.1) akurat: d=1: 1.00, d=2: 2.00, d=3: 3.05, d=4: ~4.8 (bias-atas, L=10)
- **[GUGUR]** `T3` [PSI-SIG_T3_temuan.md](docs/PSI-SIG_T3_temuan.md) · 10 Jul — T3 — Aturan tumbuh deterministik pertama: temuan
  <br>↳ Keempat varian GAGAL menghasilkan ruang berdimensi stabil: Hub (derajat maks 199), Filamen (klastering 0,60), Ekspander (d_Weyl 3,14), semua menyimpang dari referensi kisi-2D …
  <br>⤷ `data/sig_validasi_hasil.csv` · `kode/tifpy_spectral.py`
- **[LOLOS]** `T3b` [PSI-SIG_T3b_temuan.md](docs/PSI-SIG_T3b_temuan.md) · 10 Jul — T3b — Aturan tumbuh SIMPLEKS: hasil positif pertama
  <br>↳ 2D: Δ turun 4,68→0,23, derajat terkunci 6, klaster 0,40; 3D: heat 2,79/Weyl 3,33 mengapit 3, Hausdorff undershoot 2,55, konvergensi lebih lambat
  <br>⤷ `kode/tifpy_simplicial.py`
- **[LOLOS]** `T4` [PSI-SIG_T4_4manifold_formal.md](docs/PSI-SIG_T4_4manifold_formal.md) · 10 Jul — T4 — Uji 4-Manifold: Dokumen Formal Lengkap
  <br>↳ H1 didukung: heat-kernel konvergen ke 2.00, 3.05, 4.11 untuk n=2,3,4 (N hingga 160k); H2 didukung lewat konstruksi Kuhn tunggal untuk ketiga dimensi
  <br>⤷ `figur/sig_T4_4manifold.png` · `data/sig_validasi_hasil.csv` · `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`
- **[GUGUR]** `T5` [PSI-SIG_T5_seleksi_dimensi.md](docs/PSI-SIG_T5_seleksi_dimensi.md) · 10 Jul — T5 — Uji Seleksi-Dimensi (H3): hasil negatif pertama yang menggigit
  <br>↳ Trajektori lima seed tetap terpisah dalam pita berbeda, tanpa titik pertemuan; rentang akhir (1.18 … 5.62) hampir selebar rentang awal (1.00 … 5.68).
  <br>⤷ `figur/sig_T5_seleksi_dimensi.png` · `kode/tifpy_spectral.py`
- **[GUGUR]** `T5b` [PSI-SIG_T5b_seleksi_lanjut.md](docs/PSI-SIG_T5b_seleksi_lanjut.md) · 10 Jul — T5b — Seleksi-Dimensi lanjut: estimator skalabel + aturan lebih kuat
  <br>↳ Lima pita tetap terpisah: 1D 1.01→1.02; 2D 2.04→1.40; 3D 3.09→3.59; 4D 4.85→4.68; acak 6.44→5.82. Tidak ada attractor bersama.
  <br>⤷ `figur/sig_T5b_dua_aliran.png` · `kode/tifpy_spectral.py`
- **[GUGUR]** `T6` [PSI-SIG_T6_seleksi_variasional.md](docs/PSI-SIG_T6_seleksi_variasional.md) · 10 Jul — T6 — Uji Seleksi VARIASIONAL (H4): apakah sebuah aksi memilih d\*=4?
  <br>↳ Kelima fungsional buta-dimensi (moment_ratio, gap_ratio, spectral_entropy, heat_content, inv_moment) semuanya MONOTON, argmin selalu di ujung tangga; kontrol positif tetap …
  <br>⤷ `figur/sig_T6_variational.png` · `data/sig_T6_variational.csv` · `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`
- **[LOLOS]** `T8` [PSI-SIG_T8_seleksi_dinamis.md](docs/PSI-SIG_T8_seleksi_dinamis.md) · 10 Jul — T8 — Seleksi DINAMIS (H5): jendela jangkauan–koherensi memaksa d\*=4
  <br>↳ Lima seed (d₀=2,1–5,6) konvergen ke titik-tetap d\*≈4,081; jendela seleksi {2,3,4}, ambang jangkauan d≈1,99, ambang koherensi d≈4,03
  <br>⤷ `figur/sig_T8_selection_flow.png` · `data/sig_T8_selection_flow.csv`
- **[SEBAGIAN]** `T6` [PSI-SIG_T6_variasional.md](docs/PSI-SIG_T6_variasional.md) · 11 Jul — T6 — Prinsip variasional: seleksi mungkin, tapi harganya fine-tuning
  <br>↳ Suku tunggal (S_EH, λ₁, C_max) monoton dalam d, tak menyeleksi. Kompetisi dua suku beri minimum interior: d\*=4 untuk g=0.5 dan 1.0; g=2.0→3, g=4.0→2, g=8.0/16.0→1
  <br>⤷ `figur/sig_T6_variasional.png` · `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`
- **[GUGUR]** `T6b` [PSI-SIG_T6b_penyelundupan.md](docs/PSI-SIG_T6b_penyelundupan.md) · 11 Jul — T6b — Menutup celah fine-tuning: mengapa itu (belum) bisa ditutup
  <br>↳ S_EH/N persis konstan di tiap dimensi (semua manifold sama-sama konsisten-diri); enam fungsional memberi argmax tersebar di d=2, 5, 6 — tak satu pun di d=4
  <br>⤷ `figur/sig_T6b_penyelundupan.png` · `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`
- **[GUGUR]** `T7` [PSI-SIG_T7_entropik.md](docs/PSI-SIG_T7_entropik.md) · 11 Jul — T7 — Argumen entropik: apakah d=4 "paling banyak jumlahnya"?
  <br>↳ Dimensi naik monoton dengan derajat (2.85→8.35); pada ⟨deg⟩=4 d_s berhamburan [2.66, 5.24]; ER tak berplateau (ketidakdataran 0.79–1.43) vs kisi bersih (0.12–0.23)
  <br>⤷ `figur/sig_T7_entropik.png` · `kode/tifpy_spectral.py`
- **[RANCANGAN]** `T8` [PSI-SIG_T8_catatan_tunda.md](docs/PSI-SIG_T8_catatan_tunda.md) · 11 Jul — T8 — Aturan generatif sejati (DITUNDA — catatan)
  <br>↳ —; T8 masih ditahan atas permintaan peneliti, dilanjutkan setelah analisis rezim Planck
- **[LOLOS]** `T8` [PSI-SIG_T8_generatif.md](docs/PSI-SIG_T8_generatif.md) · 11 Jul — T8 — Aturan generatif sejati: kelahiran dimensi (bukti-konsep 2D)
  <br>↳ Aturan 'frontier membesar' (keliling ∝ jari-jari) menghasilkan cakram 2D sejati: d_heat 1,95–2,01, d_Weyl 1,97–2,03, keduanya konvergen ke 2 saat N naik dari 288 ke 3843.
  <br>⤷ `figur/sig_T8_kelahiran_2D.png` · `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`
- **[CAMPURAN]** `T8b` [PSI-SIG_T8b_generalisasi.md](docs/PSI-SIG_T8b_generalisasi.md) · 11 Jul — T8b — Kurvatur-principled (utang lunas) & obstruksi generalisasi 3D
  <br>↳ 2D: median derajat 6 emergen dari κ=0, d_heat/d_Weyl→2 (N=378, 903, 1653). 3D naif: frontier macet di 4, N=28/40/52, d_heat~2.37-2.51, d_Weyl −0.58 hingga 1.82 (liar).
  <br>⤷ `figur/sig_T8b_kurvatur_obstruksi.png` · `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`
- **[LOLOS]** `T8c` [PSI-SIG_T8c_obstruksi3D.md](docs/PSI-SIG_T8c_obstruksi3D.md) · 11 Jul — T8c — Menembus obstruksi 3D: frontier ∝ r^(d−1) menumbuhkan bola PADAT
  <br>↳ Frontier membesar (13, 201, 804, 1810 vs macet 4); dimensi naik: 3D 2.48→2.67, 4D 3.35→3.57; mendekati target, undershoot akibat ukuran-hingga
  <br>⤷ `figur/sig_T8c_obstruksi_tertembus.png` · `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`
- **[SEBAGIAN]** `T8d` [PSI-SIG_T8d_intrinsik.md](docs/PSI-SIG_T8d_intrinsik.md) · 11 Jul — T8d — Bola 3D intrinsik: refinement buta-latar penuh (P2)
  <br>↳ d_heat naik 2.34→2.82 (R=6→12); d_Weyl stabil ~2.9, menyentuh 2.98 (R=10); belum tepat 3.0 akibat efek ukuran-hingga
  <br>⤷ `figur/sig_T8d_intrinsik.png` · `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`
- **[CAMPURAN]** `T8d` [PSI-SIG_MetrikSpektral_T8d.md](docs/PSI-SIG_MetrikSpektral_T8d.md) · 11 Jul — Metrik spektral embedding pada bola-3D T8d
  <br>↳ Torus isotropik dim-2/3 dengan tanda +++ (validasi lolos); T8d R9/R12 berdimensi benar tetapi anisotropik (isotropi 0,07/0,11); hipotesis radial gugur (korelasi 0,002, rasio …
  <br>⤷ `figur/sig_MetrikSpektral_T8d.png`
- **[CAMPURAN]** [PSI-SIG_U-Ruang-Emergen.md](docs/PSI-SIG_U-Ruang-Emergen.md) · 14 Jul — U-Ruang-Emergen — Ruang-3D dari dinamika, bukan template
  <br>↳ Ensemble Euclidean-3D CRUMPLED (d_haus tak pernah capai 3); aturan-tumbuh beri ruang deg-terbatas tapi separuh-terentang (N^0,19); kausalitas beri waktu (|corr|=0,95) namun …
  <br>⤷ `figur/ruang_emergen.png`
- **[TERKONFIRMASI]** [PSI-SIG_U-FSS-DimensiSpektral.md](docs/PSI-SIG_U-FSS-DimensiSpektral.md) · 16 Jul — U-FSS-DimensiSpektral — Finite-size scaling d_s(N): penggaris-statik konvergen ke tepat-4; ensembel dinamik L=20 diprediksi baca ≈4,2 …
  <br>↳ Model A residual RMS=0,0016; Model B d∞=4,035, R²=1,00000; cek-silang prediksi N=160k =4,118 vs terukur 4,12, selisih 0,002.
  <br>⤷ `figur/fss_dsN.png` · `data/fss_dsN.json` · `docs/PSI-SIG_U-CDT-Volume.md`
- **[GUGUR]** [PSI-SIG_Level3_BiayaInformasi.md](docs/PSI-SIG_Level3_BiayaInformasi.md) · 27 Jul — Derivasi Level-3 — suku-biaya-informasi dari postulat-PSI: NO-GO STATIK + redirect-dinamis
  <br>↳ NO-GO: tak-ada energi-informasi-statik yang memilih 4D; momen terkunci ⟨λ⟩=1, ⟨λ²⟩=1+1/k (eksak, verifikasi identik 1,125); fungsional dua-suku melompat d=5→2, c\*-pemilih-4 …
  <br>⤷ `figur/lvl3_nogo.png`
- **[GUGUR]** [PSI-SIG_Guichard_AturanKausal.md](docs/PSI-SIG_Guichard_AturanKausal.md) · 27 Jul — Analisis Buku Guichard (Teori-Graf) + Uji Aturan-Tumbuh-Kausal
  <br>↳ d_MM=2,00 terpaku untuk semua penskalaan-window size-invariant (α=0,25–0,75, drift<0,03); hanya α→1 turun ke d≈2,5 tapi drift
  <br>⤷ `figur/kausal_growth.png`
- **[RANCANGAN]** [PSI-SIG_Dosir_Kelahiran4D_Analitik.md](docs/PSI-SIG_Dosir_Kelahiran4D_Analitik.md) · 31 Jul — Dosir Kelahiran-4D — arah penurunan analitik untuk utang "Dimensi (awet→lahir)"
  <br>↳ Revisi-1 menambah kendala K7: target 3+1 Lorentzian, bukan 4 isotropik; peringkat rute A/B ditukar atas koreksi arah pengguna.
  <br>⤷ `docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md`, `docs/PSI-SIG_B1prime_NonKomutativitas.md`, `docs/PSI-SIG_RuteD_Lam2Puncak.md`, `docs/PSI-SIG_B2_Heisenberg.md`
- **[LOLOS]** [PSI-SIG_RuteD_Lam2Puncak.md](docs/PSI-SIG_RuteD_Lam2Puncak.md) · 31 Jul — RUTE-D — puncak $\lambda_2$ di $d{=}4$: dari petunjuk-selamat menjadi PETUNJUK-TERUJI
  <br>↳ Argmax=4 pada 15/15 grup (H-D1, LOLOS); Δ memuncak di d=4 pada ketiga N (H-D2, LOLOS penuh); di graf-link argmax=6, puncak tidak bertahan (H-D3, non-mengikat).
  <br>⤷ `figur/ruteD_lam2_puncak.png` · `data/prereg_ruteD_lam2puncak.json`
- **[KAJIAN]** `EMG1` [EMG1_bukti.md](docs/EMG1_bukti.md) · 31 Jul — EMG1_bukti.md
  <br>↳ Induksi membuktikan G_r = F'({data-quenched j<=r}), bersyarat jadwal-refresh butir-1, efek O(1/N); stabilitas-numerik dan emergensi tidak dibuktikan.
- **[GUGUR]** `EMG1` [PSI-SIG_EMG1_DimensiEmergen.md](docs/PSI-SIG_EMG1_DimensiEmergen.md) · 31 Jul — EMG1 — Dimensi-emergen dari spektrum-global: GAGAL-INFORMATIF (sirkular + kolaps)
  <br>↳ D_weyl naik dengan N untuk m=4 (7,7→12,6) dan m=8 (15,0→32,7), selisih ~20; p_L=0,116/0,041 di bawah band 0,18–0,30 — SIRKULAR dan KOLAPS terpicu sekaligus
  <br>⤷ `figur/EMG1_vonis.png` · `data/prereg_EMG1.json` · `docs/EMG1_bukti.md`

### 2.6 Teorema keluarga graf kun dan diagnosis fase-blob

*Fondasi analitik keluarga graf-tumbuh kun: limit lokal, atom spektral, kovariansi, konsentrasi d_s, parameter orde, serangan lokalisasi, empat syarat aturan-tumbuh, dan bukti manual.*

- **[GUGUR]** `Uji1` [PSI-SIG_Uji1_HipotesisArtefak.md](docs/PSI-SIG_Uji1_HipotesisArtefak.md) · 27 Jul — Uji-1 Hipotesis-Artefak (penstabil-nol) — VONIS: GAGAL-JUJUR, crumpling adalah fisika-aturan
  <br>↳ Re-embed makin sering tak menurunkan crumpling, deg_maks 29→44; fidelity-penuh deg_maks~N^0,53 (26→39→54), tumbuh bukan jenuh; metrik jujur hasilkan filamen, bukan 4D
- **[CAMPURAN]** [PSI-SIG_DerivasiMesoskala_c.md](docs/PSI-SIG_DerivasiMesoskala_c.md) · 29 Jul — Derivasi Mesoskala-$c$ dari Prinsip — Dua Kegagalan, Satu Invarian, Mekanisme $c$-Robust (§4.41e)
  <br>↳ P-flat GAGAL (g naik monoton, tanpa perlintasan-nol sampai c=200); P-min-kopling menemukan c⋆=7,43±0,03 (CV 0,4%) tapi POST-HOC; mekanisme c-robust terkonfirmasi untuk c∈[2,40].
- **[CAMPURAN]** [PSI-SIG_CelahKappa4_PflatBergigi.md](docs/PSI-SIG_CelahKappa4_PflatBergigi.md) · 29 Jul — Serangan Celah-$\kappa_4$: P-flat Dijadikan Bergigi, dan Koreksi-Regime §4.41 (§4.41f)
  <br>↳ Hipotesis normalisasi gugur; P-flat bergigi dan konsisten-nol pada ε∈[0,05;0,08] (τk≈3,4ℓ); titik-kerja c=5 overclaim, jarak-dari-nol 192σ; mekanisme bertahan
- **[RANCANGAN]** [PSI-SIG_Dosir_Serangan_Bobot_Tinggi.md](docs/PSI-SIG_Dosir_Serangan_Bobot_Tinggi.md) · 30 Jul — Dosir Serangan — Tiga Utang Berbobot Tertinggi (pasca-pencabutan §4.41f)
  <br>↳ Memperingkat tiga utang berbobot tertinggi dan merancang pra-registrasi tiga serangan falsifikasi
  <br>⤷ `docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md`
- **[GUGUR]** `Serangan1` [PSI-SIG_Serangan1_KriteriaFase.md](docs/PSI-SIG_Serangan1_KriteriaFase.md) · 30 Jul — Serangan-1 — U-Kriteria-Fase-Crumpled: vonis GAGAL-A + GAGAL-B
  <br>↳ Keempat lengan naik-monoton tanpa jenuh (ρ=+1,000 untuk tiga lengan); L=16 menyentuh lereng 0,00034 lalu bangkit 9,3×; d_s≈4,20 jadi batas-bawah, Δ≥+0,1586 melampaui ambang 0,15
  <br>⤷ `data/prereg_serangan1_kriteria_fase.json`, `data/relax_2arm_final.json`
- **[GUGUR]** `Serangan2` [PSI-SIG_Serangan2_RasioMassa.md](docs/PSI-SIG_Serangan2_RasioMassa.md) · 30 Jul — Serangan-2 — U-Asal-Celah-Spektral: mekanisme-tunneling tidak meramalkan spektrum
  <br>↳ H1 (spasi-sama) GAGAL di ketiga famili (12,30; 4,32; 0,45). H2 (celah-universal) GAGAL, sebaran 29,4× dan 8,1×. H3 (integer-ΔR) tak-ditolak tapi tak informatif; vonis keseluruhan …
  <br>⤷ `figur/serangan2_rasio_massa.png` · `data/prereg_serangan2_rasio_massa.json`
- **[CAMPURAN]** `Serangan3` [PSI-SIG_Serangan3_H1.md](docs/PSI-SIG_Serangan3_H1.md) · 30 Jul — Serangan-3 — U4: H1 LULUS, tetapi Teorema A belum tegak
  <br>↳ H1 lulus: β=1,0004±0,0004, R²>0,99998 pada dua keluarga non-degenerat (ambang terpenuhi); mata-rantai ε_c tak-terukur, rasio lever/derau hanya 1,4
  <br>⤷ `figur/serangan3_H1.png` · `data/prereg_serangan3_H1.json`
- **[LOLOS]** `T3` [PSI-SIG_T3_LemaKovariansi.md](docs/PSI-SIG_T3_LemaKovariansi.md) · 30 Jul — T3 — Lema Kovariansi-Spektral (U11): pernyataan, bukti, dan audit-mesin
  <br>↳ U-A: lima observabel identik hingga <10^-13. U-B: rasio sd 1,43 dan 0,77 (ambang <2). U-C: selisih 1,0×10^-13, maks 1,1×10^-16 — semua LULUS
  <br>⤷ `data/T3_UC.json`, `data/prereg_T3_kovariansi.json`
- **[CAMPURAN]** `T1` [PSI-SIG_T1_LimitLokalKun.md](docs/PSI-SIG_T1_LimitLokalKun.md) · 30 Jul — T1 — Limit lokal keluarga-kun: dua teorema eksak, satu blokir terukur, dan koreksi-premis U4
  <br>↳ Prediksi menimpa pengukuran identik (b1/N: 2,99000/2,99500/2,99750/2,99875); namun α=1,32≤2 dan E[deg²]~N^0,53 divergen, memicu cabang GAGAL; degmax 32→169
  <br>⤷ `data/prereg_T1_BS.json`
- **[CAMPURAN]** `T4` [PSI-SIG_T4_KonsentrasiDs.md](docs/PSI-SIG_T4_KonsentrasiDs.md) · 30 Jul — T4 — Konsentrasi estimator $d_s$: lema-naif GUGUR, kaskade-embedding dominan, dan caveat wajib untuk semua $d_s$ satu-seed
  <br>↳ Fit Var~N^-γ: γ=0,35, jackknife [0,16;0,58]; γ=1 tersingkir (H-KASKADE gugur); LEMAH vs NO-SELF-AVERAGING tak-terputuskan; mean dₛ drift 2,978→4,458 melewati 4 tanpa jenuh.
  <br>⤷ `data/prereg_T4_konsentrasi.json`
- **[CAMPURAN]** `T8` [PSI-SIG_T8_TeoremaA_PandeyMehta.md](docs/PSI-SIG_T8_TeoremaA_PandeyMehta.md) · 30 Jul — T8 — Teorema-A dari prinsip: eksponen $-1/2$ terderivasi untuk keluarga derajat-terbatas, dan bergeser pada keluarga-kun
  <br>↳ degree_bounded: eksponen −0,497 vs target −0,500; kun bergeser ke −0,218. H2 literal GUGUR (faktor 2,21/2,14/2,13); H2' lolos pada dua keluarga, GUGUR pada kun (CV 13,7%).
  <br>⤷ `data/prereg_T8_pandeymehta.json`
- **[LOLOS]** `T6` [PSI-SIG_T6_ParameterOrde.md](docs/PSI-SIG_T6_ParameterOrde.md) · 31 Jul — T6 — Parameter-orde fase yang berteorema: $d_H$ menggantikan $\deg_{\max}$
  <br>↳ Empat uji-jatuh lulus: bintang tumbuh 4,98→5,98 (+1,0 per 4×); torus-4D 2,71→2,98→3,14 menuju 4; siklus 0,98→0,99 menuju 1; kun 2,86→3,85, sebaran ±0,35→±0,75
  <br>⤷ `data/prereg_T6_parameter_orde.json`
- **[CAMPURAN]** `T2` [PSI-SIG_T2_KetiadaanAtom.md](docs/PSI-SIG_T2_KetiadaanAtom.md) · 31 Jul — T2 — Ketiadaan-atom GAGAL pada keluarga-kun-generatif: teorema-kembar tegak dan meramalkan atom yang tumbuh
  <br>↳ T2a: mult(λ=1)≥kelebihan-kembar terpenuhi 3/3 (1≥1, 1≥1, 30≥24); T2b gugur: t_frac NAIK 4,2× dan 8,4×; vonis: ketiadaan-atom GAGAL pada keluarga-kun-generatif
  <br>⤷ `data/prereg_T2_atom.json`
- **[CAMPURAN]** `B2` [B2_bukti.md](docs/B2_bukti.md) · 31 Jul — B2_bukti.md
  <br>↳ Batas atas (2r+1)^2(2r^2+1)=O(r^4) dan bawah C r^4 terbukti QED; rasio c_max/a_max^2 di [1/16, 1] (z=2); d_s=4 via Varopoulos diimpor tanpa verifikasi-mesin.
- **[LOLOS]** `B2` [PSI-SIG_B2_Heisenberg.md](docs/PSI-SIG_B2_Heisenberg.md) · 31 Jul — B2 — Teorema $r^4$ dan anisotropi $z{=}2$ pada $H_3(\mathbb{Z})$: "$3{+}1$ berdimensi-homogen 4" tegak pada objek-model
  <br>↳ U1 lereng 4,004 dalam [3,80;4,20]; U2 2,002 dalam [1,90;2,10]; U3 0,485 dalam [0,45;0,55]; U4 kontrol 2,938 dalam [2,85;3,10] — 4/4 lolos
  <br>⤷ `figur/B2_heisenberg.png` · `data/prereg_B2_heisenberg.json` · `docs/B2_bukti.md`
- **[RANCANGAN]** [anisotropi_revisi_objek.md](docs/anisotropi_revisi_objek.md) · 31 Jul — anisotropi_revisi_objek.md
  <br>↳ Objek RUTE-D padat dan berukuran-tetap, diameter tak-berarah = 2-3 untuk semua N,d (500-4000); tidak ada rezim-pertumbuhan untuk diukur
- **[KAJIAN]** `B1` [B1_draf_pernyataan.md](docs/B1_draf_pernyataan.md) · 31 Jul — B1_draf_pernyataan.md
  <br>↳ G_ruang di kun berdimensi 4, bukan 2 seperti H3(Z); non-komutativitas proses-dependen; kun ternyata small-world, diameter tak-berarah tetap di 8 dari N=1000 sampai N=8000
- **[TAK-TERPUTUSKAN]** [PSI-SIG_UjiAnisotropi_z2_Vonis.md](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) · 31 Jul — Uji-Anisotropi-z2 — pemandu untuk lema-B1: TAK-BERDAYA pada dua objek yang dicoba
  <br>↳ Diameter kun datar di 8 untuk N=1000–8000; lever/derau hanya 0,013 (N=2000) dan 0,318 (N=4000), jauh di bawah ambang ≫1 yang disyaratkan
  <br>⤷ `figur/anisotropi_z2_vonis.png` · `data/prereg_anisotropi_z2.json`, `data/prereg_anisotropi_z2_revisi_kun.json` · `docs/B1_draf_pernyataan.md`
- **[RANCANGAN]** `B1prime` [B1prime_bukti.md](docs/B1prime_bukti.md) · 31 Jul — B1prime_bukti.md
  <br>↳ Klaim bahwa tukar-urutan-lahir simpul (T_i) mengubah struktur topologi graf dan spektrum K_skew, bukan sekadar relabeling
- **[CAMPURAN]** `B1prime` [PSI-SIG_B1prime_NonKomutativitas.md](docs/PSI-SIG_B1prime_NonKomutativitas.md) · 31 Jul — B1' — reformulasi jujur jembatan aturan-tumbuh-kun: non-komutativitas STRUKTURAL tegak, koneksi-K_skew PARSIAL
  <br>↳ B1a TEGAK: frac≈0,905×sisa−0,022, tak bergeser dengan N. B1b PARSIAL: gabungan r=0,50, p=0,011, di bawah ambang ≥90%-korelasi-kasus.
  <br>⤷ `figur/B1prime_vonis.png` · `data/prereg_B1prime.json` · `docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md`
- **[RANCANGAN]** `T2c` [T2c_bukti.md](docs/T2c_bukti.md) · 31 Jul — T2c_bukti.md
  <br>↳ T2c_b: |Aut(G)| = Π m_k! tepat — tak ada automorfisme graf kun di luar subgrup simpul-kembar.
- **[CAMPURAN]** `T2c` [PSI-SIG_T2c_DikotomiAutomorfisme.md](docs/PSI-SIG_T2c_DikotomiAutomorfisme.md) · 31 Jul — T2c — Dikotomi-Atom via Teori-Representasi: teorema tegak, korolari-kun gagal-ringan (koinsidensi klik-benih)
  <br>↳ Rasio median kun 1,0 tapi 2/48 instansi (4,2%) punya rasio 2,0 (N=20 seed0, N=100 seed2), tak-persisten, berasal dari residu klik-benih K6
  <br>⤷ `figur/T2c_dikotomi.png` · `data/prereg_T2c_dikotomi.json` · `docs/PSI-SIG_T2_KetiadaanAtom.md`
- **[CAMPURAN]** `RE1` [PSI-SIG_RE1_BuangReembed.md](docs/PSI-SIG_RE1_BuangReembed.md) · 31 Jul — RE1 — Buang re-embed: memperbaiki dua syarat sebagian, tapi fase-blob punya TIGA akar independen
  <br>↳ H-RE1a SEBAGIAN (diameter 9→28, tetap p=0,077<0,20); H-RE1b GUGUR (fraksi tetap ≈0,45); H-RE1c kuat: hub maksimum 222→40
  <br>⤷ `figur/RE1_reembed_vonis.png` · `data/prereg_RE1_reembed.json`
- **[GUGUR]** `DK1` [PSI-SIG_DK1_DimensiKausal.md](docs/PSI-SIG_DK1_DimensiKausal.md) · 31 Jul — DK1 — Dimensi-kausal DAG-urutan-lahir kun: tiga estimator BERCABANG, manifold-hood gugur
  <br>↳ Myrheim–Meyer naik 2,62→3,82, midpoint turun 2,29→1,93, chain-length datar 2,00; spread melebar 0,62→1,89, melewati ambang 1,0
  <br>⤷ `figur/DK1_bercabang_vonis.png` · `data/prereg_DK1_dimkausal.json`
- **[KAJIAN]** `KOV` [KOV_bukti.md](docs/KOV_bukti.md) · 31 Jul — KOV_bukti.md
  <br>↳ Arah-⟸ terbukti: frac-topo = O(1/N) tanpa agregat; arah-⟹ terbukti: frac-topo = Theta(1) dengan agregat, cocok RE1-terukur 0,45; tensi kovarian-emergen tetap TERBUKA
- **[CAMPURAN]** `KOV` [PSI-SIG_KOV_KovarianSejati.md](docs/PSI-SIG_KOV_KovarianSejati.md) · 31 Jul — KOV — Aturan-tumbuh KOVARIAN-SEJATI: kovarian tercapai sebagai teorema; manifold butuh JUGA derajat-variabel + non-directedness
  <br>↳ KOV-a: frac-topo=0,0000 (N=500/1000/2000). KOV-b: prediksi gugur, growbox p_diam=0,121 (bukan 0,25), growbox≈fixed (0,130). KOV-c: directedness faktor dominan (66%), derajat-tetap …
  <br>⤷ `figur/KOV_vonis.png` · `data/prereg_KOV.json`
- **[LOLOS]** `AK4` [PSI-SIG_AK4_SignatureLorentzian.md](docs/PSI-SIG_AK4_SignatureLorentzian.md) · 31 Jul — AK4 — Akar-keempat fase-blob: struktur LORENTZIAN (kerucut-cahaya) vs Euclidean menentukan lokalitas
  <br>↳ Kerucut memberi pL=0,199–0,292 (band kalibrasi manifold-D4 ~0,21); bola-Euclidean memberi pL=0,914, yakni rantai-terentang bukan manifold
  <br>⤷ `figur/AK4_signature_vonis.png` · `data/prereg_AK4.json`
- **[SEBAGIAN]** `HUB1` [PSI-SIG_HUB1_TigaSyarat.md](docs/PSI-SIG_HUB1_TigaSyarat.md) · 31 Jul — HUB1 — Konstruksi tunggal kovarian + kerucut-cahaya + cutoff-hub: tiga syarat HAMPIR-serentak
  <br>↳ p_L=0,18–0,19 (lulus); q_deg=0,15 vs Hasse 0,58 (hampir, bukan nol); rasio-maxdeg 1,34–1,55 vs 3,45; kovarian lulus; H-HUB1a sebagian, H-HUB1b tegak, H-HUB1c hampir.
  <br>⤷ `figur/HUB1_vonis.png` · `data/prereg_HUB1.json`
- **[TERKONFIRMASI]** `DEG1` [DEG1_bukti.md](docs/DEG1_bukti.md) · 31 Jul — DEG1_bukti.md
  <br>↳ Rerata-derajat ≤ 2k_max tak bersyarat (DEG1a); ekor derajat-keluar eksponensial terverifikasi numerik via CCDF (DEG1b); deg(v) ≤ k_in + k_out untuk semua v, semua N …
- **[CAMPURAN]** `DEG1` [PSI-SIG_DEG1_DerajatTerbatas.md](docs/PSI-SIG_DEG1_DerajatTerbatas.md) · 31 Jul — DEG1 — Syarat-2 LUNAS: mutual-cap kovarian memberi derajat $O(1)$ keras; lantai-log HC tak-terputuskan-numerik
  <br>↳ Fit power N^0,149 menang tipis atas fit log 8,9 ln N (SSE 18,0 vs 24,7), kebalikan prediksi H-DEG1a; namun HC-M: deg≤k_in+k_out=24 eksak, p_L=0,197, 4 syarat LUNAS
  <br>⤷ `figur/DEG1_vonis.png` · `data/prereg_DEG1.json`
- **[KAJIAN]** [PSI-SIG_PemilihanJalur_SeranganT.md](docs/PSI-SIG_PemilihanJalur_SeranganT.md) · 1 Agu — Pemilihan jalur serangan-T — perbandingan lima opsi, dengan pra-verifikasi inti-matematis
  <br>↳ Dim 8 memaksa p+q=4; hanya (3,1) dan (1,3) memberi z²=-I, aljabar simple M₂(C); premis substrat C⊗H ternyata [TERBUKA], bukan tegak
  <br>⤷ `docs/PSI-SIG_Analisis_MakalahImajiner.md`
- **[CAMPURAN]** `CLIF` [CLIF_bukti.md](docs/CLIF_bukti.md) · 1 Agu — CLIF -- bukti manual (ditulis SEBELUM verifikasi mesin)
  <br>↳ Rute-genap: n = 4, {(3,1),(1,3)} Lorentzian (QED-5). Rute-penuh: n = 3, {(3,0),(1,2)} realisasi-bersaing; tanpa P2 tak dapat dinyatakan 3+1. P1 TERBUKA, P2 asumsi; hasil CLIF-c …
- **[LOLOS]** `CLIF` [PSI-SIG_CLIF_SignatureAljabar.md](docs/PSI-SIG_CLIF_SignatureAljabar.md) · 1 Agu — CLIF — Signature dari aljabar-pembagi: $\mathrm{Cl}^0\cong M_2(\mathbb{C})$ HANYA pada Lorentzian $n{=}4$
  <br>↳ Teorema tegak: rute-genap memaksa n=4, dan pusat ≅ ℂ hanya bila q ganjil. Premis P1 (substrat PSI ≅ M₂(ℂ)) tetap terbuka; signature tidak diturunkan dari postulat informasi.
  <br>⤷ `figur/CLIF_vonis.png` · `data/prereg_CLIF.json` · `docs/PSI-SIG_Dosir_TinjauanDimensiSignature.md`, `docs/CLIF_bukti.md`
- **[LOLOS]** `KP1` [KP1_bukti.md](docs/KP1_bukti.md) · 27 Okt — KP1_bukti.md
  <br>↳ g_0 = -Omega^2 = I > 0; g = S^{-T}S^{-1} positif-definit; &lt;N>_W = (1/8)||C_W||_I^2 = 0 <=> [J_v,W]=0 <=> W di U(n), bukan W=I
- **[CAMPURAN]** `KP1` [PSI-SIG_KP1_KelengkunganPlaket.md](docs/PSI-SIG_KP1_KelengkunganPlaket.md) · 27 Okt — KP1 — Satu temuan struktural, satu prediksi saya yang gugur, dan DUA pencabutan: premis uji ini sendiri keliru membaca §8 makalah
  <br>↳ KP1-a: teorema, tak ada celah; KP1-b terpicu 12/12; KP1-c gugur, lereng 0,11 bukan 2±0,5; KP1-d berhasil, lereng 1,03, Spearman ρ=1,000
  <br>⤷ `figur/KP1_vonis.png` · `data/prereg_KP1.json`, `data/KP1_hasil.json` · `docs/KP1_bukti.md`
- **[KAJIAN]** `KMR1` [KMR1_bukti.md](docs/KMR1_bukti.md) · 31 Okt — KMR1 — bukti manual (ditulis SEBELUM komputasi pada substrat apa pun)
  <br>↳ Lema a dan b terbukti elementer; lema c bersyarat: statistik spektrum melupakan ε hanya bila p > 1/4; J tak melupakan pada keluarga ekspansi; heuristik D memprediksi |J|/ε menurun …

### 2.7 Serangan aksi atas seleksi-4D

*Aksi Benincasa–Dowker, aksi lokal dan non-lokal, lever-arm N besar, hub dan Pachner-4D.*

- **[SEBAGIAN]** `R3k` [PSI-SIG_R3k_Pachner4D.md](docs/PSI-SIG_R3k_Pachner4D.md) · 13 Jul — R3k — Flip-Pachner 4D: Menekan Hub Blok-4 menuju $a_1$ Bersih
  <br>↳ Hub turun dari linear N^0,84 menjadi sub-linear N^0,33 (penekanan 3,1x di N=300), tapi tetap floor, bukan O(1); a1/a0 tetap positif 0,012–0,016, dimensi ≈4 (3,99–4,46)
  <br>⤷ `figur/r3k_pachner4d.png`
- **[CAMPURAN]** [PSI-SIG_U2-R3kb-EscapeHub.md](docs/PSI-SIG_U2-R3kb-EscapeHub.md) · 16 Jul — U2/R3k-b — Escape-Metropolis vs lantai-hub: hub blok-4 adalah penyangga-dimensi (negatif-instruktif)
  <br>↳ Escape menurunkan eksponen hub 0,42→0,32 namun lantai tetap N^1/3 (bukan O(1)); menekan hub meruntuhkan d_s (118→4,09±0,08 jadi 28→2,92±0,89), korelasi hub-d_s +0,68 (N=240) dan …
  <br>⤷ `figur/r3kb_hubflow.png`
- **[SEBAGIAN]** [PSI-SIG_SeranganParentGeometris.md](docs/PSI-SIG_SeranganParentGeometris.md) · 27 Jul — Serangan Aturan-Parent-Geometris — frontier utang-terbesar (satu-utang-dinamis)
  <br>↳ dMM parent-geometris naik 3,78→4,02→4,31→4,61 (N=300-1200); naif terkunci 2,38→2,65; scan Wfrac 0,15-0,80 beri dMM 2,00-3,99, semua drift +0,47..+0,71 dengan N
  <br>⤷ `figur/parent_geometris.png`
- **[CAMPURAN]** [PSI-SIG_SeranganBenincasaDowker.md](docs/PSI-SIG_SeranganBenincasaDowker.md) · 27 Jul — Serangan Aksi Benincasa–Dowker — kerucut-cahaya-emergen vs masalah-entropi
  <br>↳ KR tertekan di-bawah-entropinya (0,247>0,173, βc≈0,70) — menang; tapi chain menang di-semua-N (N=160: +112 vs manifold −1544) — belum-cukup
  <br>⤷ `figur/benincasa_dowker.png`
- **[SEBAGIAN]** [PSI-SIG_SeranganAksiGabungan.md](docs/PSI-SIG_SeranganAksiGabungan.md) · 27 Jul — Serangan Aksi-Gabungan $S_{BD}+\gamma\,f(r_{AB})$ — garpu-terminal seleksi-4D
  <br>↳ Mekanisme-seleksi tiga-arah terbukti bekerja (γc≈7,4 di N=120); namun γc(N): 5,7→7,4→9,8→10,3 (N=80–300), drift-23%, belum size-invariant.
  <br>⤷ `figur/aksi_gabungan.png`
- **[CAMPURAN]** [PSI-SIG_UjiRabJenuhVPS.md](docs/PSI-SIG_UjiRabJenuhVPS.md) · 27 Jul — Uji r_AB-Jenuh di VPS — Vonis Terminal Garpu Seleksi-4D
  <br>↳ γc drift +188% (10,4→30,0, N=300→5000), keluarga-linier GUGUR; namun γc/r_AB^0,84≈5,89 konstan dengan drift <5%, relasi-skala tersembunyi ditemukan.
- **[CAMPURAN]** [PSI-SIG_UjiAksiNonLinier.md](docs/PSI-SIG_UjiAksiNonLinier.md) · 27 Jul — Uji Aksi Non-Linier $S_{BD}-\gamma_0\,r_{AB}^{1{,}84}$ — Vonis Garpu Terminal
  <br>↳ γ₀\*(N) tak-run (mean=5,86, std=0,31, ρ=-0,11, p=0,82) — syarat-perlu tercapai; namun aksi-mean menang hanya 4/7 N, N=2000 KALAH-SEJATI (+5,1 se), N=1000/3000 marginal
- **[CAMPURAN]** [PSI-SIG_Analisis_Alpha.md](docs/PSI-SIG_Analisis_Alpha.md) · 27 Jul — Analisis α=1,84 Empiris — Konstanta-Fundamental atau Komposit-Struktural?
  <br>↳ α=1,840±0,076; battery 54 kandidat dalam-1σ tak-diskriminatif; q_terukur=1,8742 CI[1,813–1,931] cocok 2−1/(2d)=1,8750 (0,03σ); window-akhir α=1,681 CI[1,48–1,91] menampung 7/4 …
- **[GUGUR]** [PSI-SIG_UjiAlphaNbesar.md](docs/PSI-SIG_UjiAlphaNbesar.md) · 28 Jul — Uji Lever-Arm Diperpanjang (N≤24000) — Vonis Terminal Aksi-Lokal & Prediksi α→7/4
  <br>↳ γ₀\*(α=1,84) drift −28% monoton (ρ=−0,83, p=8×10⁻⁴); prediksi α→7/4 gagal, α tembus 7/4 turun ke ~1,5 tanpa-plateau; p_ra=0,488→0,5 benar namun q tembus 1,875
- **[LOLOS]** [PSI-SIG_UjiPenggarisIntensif_MMdim.md](docs/PSI-SIG_UjiPenggarisIntensif_MMdim.md) · 28 Jul — Uji Penggaris-Intensif $D_I^{\rm graf}$ (Myrheim–Meyer) — Vonis: BERHASIL, Size-Invariant
  <br>↳ d_MM manifold = 4,08±0,06, eksponen N^-0,0035, drift −1,8% atas N=300–48000, diskriminasi-3-arah kokoh di semua-N
- **[LOLOS]** [PSI-SIG_SeranganAksiNonLokal.md](docs/PSI-SIG_SeranganAksiNonLokal.md) · 29 Jul — Serangan Aksi-Non-Lokal (BD-ter-smear-Sorkin + penalti-dimensi-intensif) — Vonis: LOLOS lever-16×
  <br>↳ Manifold-4D = minimum-global; γmin=0,0164±0,0002 size-invariant, drift g <0,5%, drift γmin +2,6% (N=1000–16000)
- **[LOLOS]** [PSI-SIG_UjiStoneUniteritas.md](docs/PSI-SIG_UjiStoneUniteritas.md) · 29 Jul — Uji-Uniteritas-Stone Aksi-Non-Lokal — Vonis: LULUS (syarat-admisibilitas ke-4 tertutup)
  <br>↳ Evolusi e^(-isH) uniter presisi-mesin (‖U†U−I‖≈2,6×10⁻¹²); spektrum Hε real & terbatas, max|eig|=1,60 size-invariant (~N^0,0003); B-raw-retarded non-uniter (norm 1,00→1,16).
- **[TERKONFIRMASI]** [PSI-SIG_KonfirmasiLeverN20k.md](docs/PSI-SIG_KonfirmasiLeverN20k.md) · 29 Jul — Konfirmasi Lever-Diperpanjang Aksi-Non-Lokal (chunk-memori, N=20000) — §4.41
  <br>↳ BERTAHAN; γ_min=0.0165±0.0003 (CV 1.9%) size-invariant; N>20000 tak-tercapai karena VPS hang; A28 tetap AKTIF-BERISIKO belum-TUTUP
- **[LOLOS]** [PSI-SIG_VonisPlateauN32k.md](docs/PSI-SIG_VonisPlateauN32k.md) · 29 Jul — Vonis-Plateau Aksi-Non-Lokal (N=32000, lever 32×) — §4.41
  <br>↳ γ_min N=32000 = 0,0170, turun-tipis dari N=20000 (0,0171); tren-naik berhenti; γ_min=0,0166±0,0003 (CV 2,0%) size-invariant atas lever-32×

### 2.8 Lorentzian, kausalitas, CDT, dan uji L = 20

*Jembatan Lorentzian R3, foliasi kausal, ensembel CDT, uji penentu L = 20, dan infrastruktur komputasi.*

- **[CAMPURAN]** [PSI-SIG_UjiTumpukan_3plus1.md](docs/PSI-SIG_UjiTumpukan_3plus1.md) · 11 Jul — Uji Tumpukan (3+1): "4D = 3D + waktu" terbukti di model
  <br>↳ d_s konvergen ke 4 (N=20 736 → 4.02) dan kokoh terhadap w_t (4.71 untuk w_t 0.3–3.0); tanda Lorentzian (R3) masih terbuka
  <br>⤷ `figur/sig_UjiTumpukan_3plus1.png`
- **[GUGUR]** `R3` [PSI-SIG_R3_Lorentzian.md](docs/PSI-SIG_R3_Lorentzian.md) · 11 Jul — R3 — Uji Lorentzian: apakah orde-tumbuh SIG melahirkan kerucut cahaya?
  <br>↳ dim_Lorentz=2.00 untuk disk 2D dan bola 3D (sama, lepas dimensi ruang); fraksi-terurut 0.6249/0.6080 > 0.50 Minkowski 2D; tinggi-rantai 163 jauh melebihi prediksi ~42, mendekati …
  <br>⤷ `figur/sig_R3_causalset.png`
- **[CAMPURAN]** `R3b` [PSI-SIG_R3b_kerucut.md](docs/PSI-SIG_R3b_kerucut.md) · 11 Jul — R3b — Kerucut cahaya berkecepatan-hingga: degenerasi terhapus
  <br>↳ Degenerasi 2.0 terhapus: disk 2D 2.17, bola 3D 2.96 (target 3 dan 4); Poisson pulih benar 2.94/3.72; irisan SIG teratur tetap undershoot
  <br>⤷ `figur/sig_R3b_kerucut.png`
- **[CAMPURAN]** `R3c` [PSI-SIG_R3c_dinamika.md](docs/PSI-SIG_R3c_dinamika.md) · 11 Jul — R3c — Dinamika kausal: hiperbolik (Lorentzian) vs parabolik (Euclidean)
  <br>↳ BD gagal konvergen, E[L1−2L2+L3] berayun 0,33→1,00 (target 0,5); front gelombang vs c·τ korelasi 1,0000; front difusi menembus kerucut sejak τ=5 (12 vs 5)
  <br>⤷ `figur/sig_R3c_gelombang.png`
- **[GUGUR]** `R3d` [PSI-SIG_R3d_manifoldness.md](docs/PSI-SIG_R3d_manifoldness.md) · 11 Jul — R3d — Kelahiran Lorentzian dari orde buta-latar: dilema manifoldness
  <br>↳ d_MM=2,00 untuk semua p; tinggi/√|I| meledak 1,88→5,36→15,24 (Poisson 2D=0,73); fraksi-terurut=0,99 → rantai, bukan manifold
  <br>⤷ `figur/sig_R3d_manifoldness.png`
- **[CAMPURAN]** `R3WHI` [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md) · 11 Jul — R3-WHI — Uji mekanisme non-Hermitian K_skew (dari Teori Idris)
  <br>↳ Arah waktu spektral terkonfirmasi (kecepatan sentroid 0,599=2ε); namun bukan kerucut Lorentzian — kebocoran tepi-depan K_skew tumbuh ke 32,0 sedangkan gelombang sejati tetap 18,0 …
  <br>⤷ `figur/sig_R3WHI_kskew.png`
- **[CAMPURAN]** `R3e` [PSI-SIG_R3e_dua_utang.md](docs/PSI-SIG_R3e_dua_utang.md) · 11 Jul — R3e — "Satu obat, dua utang": ketakteraturan Poisson-like sebagai jalan keluar dilema manifoldness
  <br>↳ Poisson N=2562: λ2/λ1=1,03, λ3/λ1=1,08, MM=3,01 (keduanya ✓); ikosfer MM=2,77 (Lorentz ✗); balanced-stokastik hub derajat 72→167, MM naik 4,61→5,00 (merusak Lorentz)
  <br>⤷ `figur/sig_R3e_dua_utang.png`
- **[CAMPURAN]** `R3f` [PSI-SIG_R3f_flipDelaunay.md](docs/PSI-SIG_R3f_flipDelaunay.md) · 12 Jul — R3f — flip-Delaunay kombinatorik: memecahkan masalah HUB dengan aturan buta-latar murni
  <br>↳ Derajat maksimum turun 167→8; isotropi lokal naik 0,12→0,53 (Poisson 0,69); MM Lorentz konvergen ke 3,62, masih di atas Poisson 3,01, dianggap residual diskretisasi
  <br>⤷ `figur/sig_R3f_flipDelaunay.png`
- **[CAMPURAN]** `R3g` [PSI-SIG_R3g_3plus1.md](docs/PSI-SIG_R3g_3plus1.md) · 12 Jul — R3g — Puncak jembatan Lorentzian: melahirkan (3+1)=4 dan menaikkan program ke 3D
  <br>↳ MM 2D naik ke plateau ~3,6 (bukan turun ke 3) — lantai struktural; Poisson 3D capai MM=4,15 (target 4); TetMesh manifold sah, dim-ruang→2,67, tapi hub meledak deg 135→397; flip …
  <br>⤷ `figur/sig_R3g_3plus1.png`
- **[CAMPURAN]** `R3h` [PSI-SIG_R3h_obstruksi.md](docs/PSI-SIG_R3h_obstruksi.md) · 12 Jul — R3h — Flip Pachner ber-guard dan penemuan obstruksi topologis 3D
  <br>↳ Euler=0 terjaga sepanjang 160+ move (manifold benar), tapi regularisasi hub gagal (135→137); deg-maks 3D kombinatorik tumbuh 85→191 (N=600→3000) vs 2D 7→8 dan Poisson-3D 26→27 …
  <br>⤷ `figur/sig_R3h_obstruksi.png`
- **[CAMPURAN]** `R3i` [PSI-SIG_R3i_blok4_gravitasi.md](docs/PSI-SIG_R3i_blok4_gravitasi.md) · 12 Jul — R3i — Blok ruang-waktu (3+1)=4 genap + aksi Einstein–Hilbert dari spektrum
  <br>↳ χ(S⁴)=2 terjaga di semua N tapi derajat-maks masih tumbuh (51→209); korelasi kelebihan-a₁ vs 1/(3ρ²) = +0,994, dikonfirmasi Gauss–Bonnet Σδ=4π
  <br>⤷ `figur/sig_R3i_blok4_gravitasi.png`
- **[LOLOS]** `R3j` [PSI-SIG_R3j_penyatuan.md](docs/PSI-SIG_R3j_penyatuan.md) · 12 Jul — R3j — Penyatuan puncak: persamaan Einstein dari informasi
  <br>↳ κ_std sfer-takatur 0,209→0,010 (−95%); blok-4 0,327→0,040 (−88%), monoton; χ=2; a₁/a₀ blok-4 +0,017 sesudah aliran; namun d_plateau turun 3,81→2,44 (dicatat sebagai utang)
  <br>⤷ `figur/sig_R3j_penyatuan.png`
- **[LOLOS]** [PSI-SIG_U-Extended.md](docs/PSI-SIG_U-Extended.md) · 14 Jul — U-Extended — Fase-4D terentang dari foliasi kausal
  <br>↳ Eksponen diameter N^0,240 (≈N^1/4), IR terbuka 12× (λmin 0,0097 vs 0,0572), korelator posisi-ruang meluruh mulus hingga 6 kulit.
  <br>⤷ `figur/extended_geometry.png`
- **[CAMPURAN]** [PSI-SIG_U-Foliasi-Emergen.md](docs/PSI-SIG_U-Foliasi-Emergen.md) · 14 Jul — U-Foliasi-Emergen — Waktu lahir dari kausalitas, bukan dipasang
  <br>↳ Fiedler memulihkan waktu: |corr|=0,986 (template) dan 0,952 (causal-set murni, non-degenerat); kontrol akausal gagal (0,065); ekstensi-ruang gagal: diameter jenuh di 6, klastering …
  <br>⤷ `figur/foliasi_emergen.png`
- **[LOLOS]** [PSI-SIG_U-CDT-3D.md](docs/PSI-SIG_U-CDT-3D.md) · 14 Jul — U-CDT-3D — Foliasi-kausal menyembuhkan crumpling
  <br>↳ CV profil-volume turun dari 0,24±0,02 jadi 0,019±0,003 (12× lebih rata); @48k rasio 32×; d_haus naik 2,50→2,62; robust lintas-3-benih tanpa tumpang-tindih
  <br>⤷ `figur/cdt3d.png`
- **[LOLOS]** [PSI-SIG_U-CDT-4D.md](docs/PSI-SIG_U-CDT-4D.md) · 14 Jul — U-CDT-4D — Foliasi-kausal di ruang-waktu (3+1)
  <br>↳ CV-volume tanpa-kendala naik monoton 0,17→0,18→0,22→0,25→0,32; foliasi-CDT terikat stasioner ~0,09; 3-benih 40k: tanpa-kendala 0,13±0,03 vs foliasi 0,069±0,010
  <br>⤷ `figur/cdt4d.png` · `kode/tifpy_generative.py`
- **[CAMPURAN]** [PSI-SIG_U-CDT-Volume.md](docs/PSI-SIG_U-CDT-Volume.md) · 14 Jul — U-CDT-Volume — Dimensi-spektral CDT-4D di volume-besar + kalibrasi isotropik
  <br>↳ UV d_s≈2 kebal-volume (1,92→1,96, sidik-jari AJL); IR CDT T-tetap menembus ke 5,54 (anisotropi+bias-estimator); torus-4 Kuhn isotropik konvergen monoton 5,78→4,12 menuju 4.
  <br>⤷ `figur/cdt_isotropic.png`, `figur/cdt_volume.png`
- **[CAMPURAN]** [PSI-SIG_U-CDT-isotropik-dinamik.md](docs/PSI-SIG_U-CDT-isotropik-dinamik.md) · 14 Jul — U-CDT-isotropik-dinamik — Ensembel-CDT-4D kubik ($T=L=N^{1/4}$)
  <br>↳ CV-volume foliasi 0,017–0,044 vs kontrol 0,211–0,279 (5–16× lebih homogen); hub terbatas ~60–80 (hub-floor hilang); namun d_s tetap ≈2,3 di kedua lengan, tak mencapai 4
  <br>⤷ `figur/cdt_isodynamic.png`
- **[RANCANGAN]** [PSI-SIG_U-CDT-Nbesar_SIAP.md](docs/PSI-SIG_U-CDT-Nbesar_SIAP.md) · 14 Jul — U-CDT-Nbesar — Persiapan uji-penentu #1 → level-3 (SIAP-KIRIM)
  <br>↳ L=8 tervalidasi: ds foliasi=6,48 CV=0,007 vs kontrol ds=6,56 CV=0,226 (32× pisah); uji-penentu L=20 belum dijalankan, butuh RAM ≥24 GiB
  <br>⤷ `figur/ucdt_nbesar_prep.png` · `kode/run_ucdt_nbesar.py`
- **[RANCANGAN]** [PSI-SIG_Spek_VPS_U-CDT-Nbesar.md](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md) · 15 Jul — Spesifikasi VPS untuk U-CDT-Nbesar — uji-penentu #1 ke level-3
  <br>↳ Menyusun spesifikasi VPS (RAM, CPU, disk, provisi) untuk menjalankan uji-penentu L=20 U-CDT-Nbesar
  <br>⤷ `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`, `kode/run_ucdt_nbesar.py`, `kode/tifpy_simplicial.py`
- **[RANCANGAN]** [PSI-SIG_Setup_VPS_RemoteCompute.md](docs/PSI-SIG_Setup_VPS_RemoteCompute.md) · 15 Jul — Konfigurasi VPS → Remote-Compute Claude Science (langkah demi langkah)
  <br>↳ Menyiapkan VPS (SSH, conda, env tifpy, modul) untuk remote-compute U-CDT-Nbesar
  <br>⤷ `kode/tifpy_generative.py`, `kode/tifpy_spectral.py`, `kode/tifpy_kuhn.py`, `kode/run_ucdt_nbesar.py`, `kode/tifpy_simplicial.py`
- **[SEBAGIAN]** [PSI-SIG_U-CDT-Dimensi-Lorentzian.md](docs/PSI-SIG_U-CDT-Dimensi-Lorentzian.md) · 15 Jul — U-CDT-Dimensi-Lorentzian — estimator Lorentzian-asli membongkar pin heat-trace
  <br>↳ d_MM naik 2,34→3,82 saat ukuran interval 38→395, selalu ≥ torus-4D (2,06–3,09); gap ke ideal-4D menyusut 1,71→0,24, tetapi konvergensi ke tepat 4 tak-stabil
  <br>⤷ `figur/cdt_dim_lorentzian.png`
- **[SEBAGIAN]** [PSI-SIG_U-CDT-Nbesar_Panen_L16.md](docs/PSI-SIG_U-CDT-Nbesar_Panen_L16.md) · 15 Jul — U-CDT-Nbesar — Panen-antara L=16 (dinamik)
  <br>↳ d_s foliasi-kausal 4,249 (CV 0,0023) vs tanpa-kendala 4,255 (CV 0,169); turun dari L=8 6,48 ke L=16 4,25, CV 72× lebih kecil
  <br>⤷ `figur/ucdt_L16_harvest.png` · `data/ucdt_L16_harvest.json` · `kode/run_ucdt_nbesar.py`
- **[LOLOS]** [PSI-SIG_U-FlipTanda-TensorMetrik.md](docs/PSI-SIG_U-FlipTanda-TensorMetrik.md) · 16 Jul — U-Flip-Tanda Tensor-Metrik — tanda Lorentzian (−,+,+,+) sebagai nilai-eigen operator-metrik graf (§7 "Makna A")
  <br>↳ Fraksi signature (1,3) 0,993, cone-consistency |cosθ| 0,997 (min 0,977), fraksi selaras 1,000, kontrol Euclidean 1,000; robustness min 0,96
  <br>⤷ `figur/metric_signature.png` · `data/metric_sig.json`, `data/metric_robust.json`
- **[LOLOS]** [PSI-SIG_U-CDT-L20-OptimasiMurah.md](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) · 16 Jul — U-CDT L=20 — analisis-biaya & jalan-termurah (uji-penentu #1)
  <br>↳ d_s bit-identik (|Δ|=0,0) untuk L=6 (2,327) dan L=8 (6,126); RAM mesh turun 3,73× dan 3,66×; 2,2–2,4× lebih cepat; proyeksi L=20 5,4 GB
  <br>⤷ `figur/l20_optimasi.png`, `figur/meshint_validate.png` · `data/l20_opt.json` · `kode/tifpy_meshint.py`, `kode/run_ucdt_nbesar.py`
- **[TAK-TERPUTUSKAN]** [CATATAN_README_lama.md](docs/CATATAN_README_lama.md) · 19 Jul — Uji Dimensi-Spektral CDT-4D — Paket Jupyter (Teori Idris / PSI-SIG)
  <br>↳ d_s statik-reguler L=20 4,185/4,172; d_s dinamik L=20 snap-3 4,299/4,253; D_KPM diferensial plateau/robust 0,114/0,081; D dijangkar dua-saksi, bukan satu-estimator
  <br>⤷ `kode/uji_L20.ipynb`, `kode/tifpy_L20.py`, `kode/jalankan_L20.py`
- **[RANCANGAN]** [PSI-SIG_Algoritma_Uji_L20_MonteCarlo.md](docs/PSI-SIG_Algoritma_Uji_L20_MonteCarlo.md) · 19 Jul — Algoritma Uji Dimensi-Spektral CDT-4D dengan Metode Monte-Carlo (L=20)
  <br>↳ Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035: d_s dinamik jenuh di 4,035 (teori tegak) atau menuju 4,000 (ramalan CMB jatuh).
- **[TERKONFIRMASI]** [PSI-SIG_Pemetaan_D_Sylvester.md](docs/PSI-SIG_Pemetaan_D_Sylvester.md) · 19 Jul — Pemetaan Peluang-LANGSUNG D — tanda-metrik $(-{+}{+}{+})$ ← Hukum-Inersia Sylvester
  <br>↳ Lorentzian (3,1,0) pada 99,5% simpul; Euclidean-kontrol (4,0,0) 100%; 171 koordinat-acak tetap signature {(3,1,0)} meski eigen berayun [-24,0]
- **[TAK-TERPUTUSKAN]** [PSI-SIG_UjiDiferensial_dinf_dyn.md](docs/PSI-SIG_UjiDiferensial_dinf_dyn.md) · 20 Jul — Uji-Diferensial $d_\infty^{\rm dyn}$ — Hasil Utang-Falsifikasi Terberbobot
  <br>↳ Fit 3-titik ekuilibrium: diferensial +0,0086 (lulus-tajam). Titik L=20 belum-setimbang beri Δ=+0,3308; fit-4-titik naik ke +0,2401 dinilai artefak, bukan vonis-jatuh.
  <br>⤷ `docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md`
- **[TAK-TERPUTUSKAN]** [PSI-SIG_Histeresis_DuaCabang_L20.md](docs/PSI-SIG_Histeresis_DuaCabang_L20.md) · 20 Jul — Uji-Konvergensi Dua-Arah $d_s^{\rm dyn}(L{=}20)$ — Temuan: HISTERESIS Dua-Cabang
  <br>↳ Lengan reguler plateau di d_s≈4,205 (dari 4,142); lengan crumpled naik ke d_s≈4,506 (dari 4,471), deg_max tumbuh 115→120; celah ≈0,30 tetap terbuka
  <br>⤷ `data/relax_2arm_final.json` · `docs/PSI-SIG_UjiDiferensial_dinf_dyn.md`
- **[CAMPURAN]** [PSI-SIG_Numba_Profiling_MC.md](docs/PSI-SIG_Numba_Profiling_MC.md) · 20 Jul — numba-JIT & Profiling Hot-Loop MC — Temuan (CAEM: ukur sebelum optimasi)
  <br>↳ numba-langsung TAK-BISA (hot-spot 44,7 juta panggilan-Python, bukan float-loop); fix list→set bit-identik, speedup 1,12× (42,7 s → 38,1 s)
  <br>⤷ `kode/tifpy_meshint_set.py`, `kode/cprofile_mc.py`, `kode/ab_test.py`
- **[CAMPURAN]** [PSI-SIG_UjiUlangPlateau_Hierarki.md](docs/PSI-SIG_UjiUlangPlateau_Hierarki.md) · 29 Jul — Uji-Ulang Plateau di Keluarga-Hierarki $\epsilon\propto N^{-1/2}$ — Kriteria Terkoreksi & Uji Out-of-Sample LULUS (§4.41g)
  <br>↳ Kriteria-awal GAGAL (drift +25%, Spearman p=0,0048); setelah koreksi γ_min→1/9, dua uji out-of-sample LULUS (+1,1% dan +1,4%); plateau keluarga-lama §4.41d dilemahkan, terpaku …
  <br>⤷ `data/pra_registrasi_lever.json`

### 2.9 Gravitasi

*Persamaan Einstein dari informasi, gravitasi kuantum, graviton, gravitasi entropik, nilai G.*

- **[SEBAGIAN]** [PSI-SIG_Formalisme_Gravitasi.md](docs/PSI-SIG_Formalisme_Gravitasi.md) · 12 Jul — Perumusan Matematika Ketat: Gravitasi Einstein dari Informasi
  <br>↳ Rantai SIG→spektrum→a1(S_EH)→aliran Ricci→persamaan Einstein tersusun formal, tetapi a1 tetap non-universal dan konvergensi aliran hanya terbukti d=2; d≥3 masih konjektur.
  <br>⤷ `figur/sig_R3j_penyatuan.png` · `kode/tifpy_generative.py` · `docs/PSI-SIG_Rxx_BingkaiUtuh.md`, `docs/PSI-SIG_R3j_penyatuan.md`, `docs/PSI-SIG_R3i_blok4_gravitasi.md`
- **[LOLOS]** [PSI-SIG_U-K1_BacaG.md](docs/PSI-SIG_U-K1_BacaG.md) · 13 Jul — U-K1 — Membaca $G$ dari Kelengkungan Spektral
  <br>↳ S³ mengunci hukum nyaris sempurna (eksponen -0,670 vs prediksi -0,667, R²=0,996); blok-4 eksponen -0,53 konsisten dengan prediksi -0,50, R²=0,89.
  <br>⤷ `figur/uk1_baca_G.png`
- **[LOLOS]** `R5` [PSI-SIG_R5_GravitasiKuantum.md](docs/PSI-SIG_R5_GravitasiKuantum.md) · 13 Jul — U1/R5 — Gravitasi Kuantum: Integral-Lintasan atas Geometri Informasi
  <br>↳ σ(a1)∝ν^-0,494 (dekat CLT -0,5); δ∝ν^-0,30 karena ⟨a1⟩∝ν^-0,20; ds≈3,7, hub ~43 stabil lintas κ2∈[-1,1,5]
  <br>⤷ `figur/r5_gravitasi_kuantum.png`
- **[LOLOS]** [PSI-SIG_U-R5+_Graviton.md](docs/PSI-SIG_U-R5%2B_Graviton.md) · 14 Jul — U-R5+ — Graviton tak-bermassa dari ansambel Pachner-4D
  <br>↳ λmin~N^-0,571, prediksi -0,500 dalam CI95 [-0,678,-0,458]; DOS Z⁴ ~λ^1,78 (prediksi λ²); kontrol bermassa jenuh ke 0,08
  <br>⤷ `figur/graviton_massless.png`
- **[CAMPURAN]** [PSI-SIG_U-R5++_Spin2.md](docs/PSI-SIG_U-R5%2B%2B_Spin2.md) · 14 Jul — U-R5++ — Memisahkan spin-2: apakah graviton kita graviton tensor sejati?
  <br>↳ f_spin-2=0,45–0,65, di atas kontrol konformal 0,31 (misal 0,53 vs 0,31 pada N=400), tapi kelebihan menyusut +0,34→+0,20→+0,21→+0,13 dan daya IR 0,046 vs null 0,071
  <br>⤷ `figur/spin2_decomposition.png`
- **[CAMPURAN]** [PSI-SIG_U-Friedmann.md](docs/PSI-SIG_U-Friedmann.md) · 14 Jul — U-Friedmann — Dinamika ekspansi dari Driston
  <br>↳ q=-0,91 dari w=-0,94 (percepatan); ln N linear, kemiringan=4H, residual 10^-6; Ω_m=0,30 cocok tapi bersyarat; bentuk-Friedmann tetap diandaikan; gap problem-CC 10^123 orde tak …
  <br>⤷ `figur/friedmann_dynamics.png`
- **[CAMPURAN]** [PSI-SIG_U-R5++b_GravitonMerambat.md](docs/PSI-SIG_U-R5%2B%2Bb_GravitonMerambat.md) · 15 Jul — U-R5++b — Graviton merambat: spin-2 pada geometri terentang
  <br>↳ Kelebihan spin-2 stabil di sekitar +0,49 tanpa meluruh (N=450→3200); namun panjang-korelasi tetap ξ≈1,8, tak melebar dengan N — propagasi belum terbukti
  <br>⤷ `figur/r5ppb_spin2.png`
- **[LOLOS]** [PSI-SIG_U-R5++c_PropagatorSpin2.md](docs/PSI-SIG_U-R5%2B%2Bc_PropagatorSpin2.md) · 15 Jul — U-R5++c — Propagator-medan spin-2: graviton merambat
  <br>↳ ξ_prop-spin2 terentang naik monoton 0,98→1,97 (N=900-3200); crumpled runtuh ke 1,39; rasio spin2/skalar konvergen ke ~0,75, tidak runtuh
  <br>⤷ `figur/r5ppc_propagator.png`
- **[CAMPURAN]** `U6` [PSI-SIG_U6_GravitasiEntropik.md](docs/PSI-SIG_U6_GravitasiEntropik.md) · 15 Jul — U6 — Gravitasi entropik: Newton dari entropi-jerat + ekuipartisi
  <br>↳ Hukum-luas terbukti (SIG p=1,13, q=0,10); sekrup-holografik eksak (beda-hingga CV=0); ekuipartisi C=1,0000; F·r² konvergen plateau 0,071→0,098; namun η non-universal, G=1/(4η) tak …
  <br>⤷ `figur/entropic_gravity.png`
- **[SEBAGIAN]** `U7` [PSI-SIG_U7_KunciG.md](docs/PSI-SIG_U7_KunciG.md) · 15 Jul — U7 — Kunci-nilai G: bukti-silang geometrik ↔ termodinamik
  <br>↳ G∝a² dari kedua jalur, skala-Planck sama; cacah 1-bit/sel: G_thermo=0,36 a², cocok a² dalam faktor 2,77=4ln2; koefisien 1/4 tetap input-universal
  <br>⤷ `figur/u7_lockG.png`
- **[LOLOS]** [PSI-SIG_U-WaktuLokal-JembatanGravitasi.md](docs/PSI-SIG_U-WaktuLokal-JembatanGravitasi.md) · 16 Jul — U-WaktuLokal-JembatanGravitasi — dilasi-waktu gravitasi lahir dari sebaran-spektral lokal SIG
  <br>↳ Var lokal tervalidasi vs eigendekomposisi (err 7,8×10⁻16); kontrol-datar dilasi-nol (CV 1,7×10⁻16); massa: laju-jam turun ke 0,497× latar-jauh; redshift vs potensial corr 0,993
  <br>⤷ `figur/waktu_lokal.png` · `data/waktu_lokal.json`
- **[LOLOS]** [PSI-SIG_U-Friedmann-Form.md](docs/PSI-SIG_U-Friedmann-Form.md) · 16 Jul — U-Friedmann-Form — bentuk-persamaan-Friedmann DITURUNKAN dari hukum-luas+ekuipartisi SIG (menutup batas-jujur U-Friedmann lama)
  <br>↳ Kedua rute sympy eksak cocok: selisih=0 vs Friedmann-2; H²=8π/3 L_P²ρ+Λ/3; tutup-diri F1+konservasi⟹F2 selisih=0; cek-numerik match <10⁻¹² untuk w-scan.
  <br>⤷ `figur/friedmann_form.png` · `data/friedmann_form.json` · `docs/PSI-SIG_U-Friedmann.md`
- **[LOLOS]** [PSI-SIG_U-Jacobson-Kuantitatif.md](docs/PSI-SIG_U-Jacobson-Kuantitatif.md) · 16 Jul — U-Jacobson-Kuantitatif — δU = T·δS sepanjang aliran-Ricci: geometri = termodinamika-informasi (terukur)
  <br>↳ Hukum-pertama R²=0,999999; T_eff·t=1,97±0,03 konstan (T=2/t); corr(U,κ)=-1,000 eksak; S naik monoton 5,7878→5,7936; κ runtuh 0,221→0,020 (-91%); kontrol torus-datar lolos
  <br>⤷ `figur/jacobson_quant.png` · `data/jacobson_result.json`

### 2.10 Ranah kuantum

*Evolusi uniter, kaidah Born, statistik spektral, Bell/CHSH, keterjeratan multipartit, Heisenberg.*

- **[NASKAH]** [PSI-SIG_Ranah_Kuantum.md](docs/PSI-SIG_Ranah_Kuantum.md) · 12 Jul — Ranah Kuantum Teori Idris
  <br>↳ Hermitian eksak (0,0); uniter terjaga (10^-15, norma 1,0000); SIG tak-teratur ⟨r⟩=0,514–0,552 (Wigner–Dyson GOE); ikosfer 0,351 (Poisson); kaidah Born belum diturunkan.
  <br>⤷ `kode/tifpy_generative.py` · `docs/PSI-SIG_R3WHI_kskew.md`, `docs/PSI-SIG_Formalisme_Gravitasi.md`
- **[CAMPURAN]** `R4a` [PSI-SIG_R4a_uniter.md](docs/PSI-SIG_R4a_uniter.md) · 12 Jul — R4a — Evolusi Uniter $e^{-itL}$ pada SIG yang Lahir
  <br>↳ Balistik tegas (slope 0,998 kisi; bola 0,73–0,75); revival Loschmidt definitif (5–7 puncak); interferensi spasial inkonklusif (visibilitas 0,14 dan 0,05)
  <br>⤷ `figur/sig_R4a_uniter.png` · `docs/PSI-SIG_R3WHI_kskew.md`, `docs/PSI-SIG_Ranah_Kuantum.md`
- **[CAMPURAN]** `R4b` [PSI-SIG_R4b_born.md](docs/PSI-SIG_R4b_born.md) · 12 Jul — R4b — Kaidah Born dari Determinisme
  <br>↳ Envariance eksak (‖ΔΦ‖=0,00); fine-graining cocok persis dengan |c_k|² target; Monte Carlo konvergen ke Born (galat 0,0005 pada N=200.000); off-diagonal mati 8,2× sedangkan …
  <br>⤷ `figur/sig_R4b_born.png` · `docs/PSI-SIG_R4a_uniter.md`, `docs/PSI-SIG_Ranah_Kuantum.md`
- **[LOLOS]** `R4c` [PSI-SIG_R4c_rmt.md](docs/PSI-SIG_R4c_rmt.md) · 12 Jul — R4c — Statistik Spektral dan Kelas Universalitas Kuantum
  <br>↳ ⟨r⟩ naik dari 0,539 (ε=0, GOE) menjadi 0,606 (ε=0,1, GUE); P(s) berubah dari P∝s1 (GOE) ke P∝s2 (GUE); crossover tajam sudah GUE di ε≈0,01
  <br>⤷ `figur/sig_R4c_rmt.png` · `docs/PSI-SIG_R3WHI_kskew.md`, `docs/PSI-SIG_R4a_uniter.md`, `docs/PSI-SIG_R4b_born.md`, `docs/PSI-SIG_Ranah_Kuantum.md`
- **[CAMPURAN]** `R4c` [PSI-SIG_R4c_teorema_epsc.md](docs/PSI-SIG_R4c_teorema_epsc.md) · 12 Jul — R4c-teorema — Uji peningkatan status: $\varepsilon_c \sim N^{-1/2}$
  <br>↳ Eksponen bootstrap α=0,485, CI-95% [0,273,0,781] memuat 0,5 (LOLOS); prefaktor Cpred/Cfit≈21,5× — gagal kuantitatif, tetap fenomenologis (GUGUR)
  <br>⤷ `figur/sig_R4c_teorema_epsc.png` · `docs/PSI-SIG_R3WHI_kskew.md`, `docs/PSI-SIG_Fondasi_v0.1.md`, `docs/PSI-SIG_R4c_rmt.md`
- **[CAMPURAN]** [PSI-SIG_Teorema_R4.md](docs/PSI-SIG_Teorema_R4.md) · 13 Jul — Menuju teorema: dua langkah formal dari program kuantum R4
  <br>↳ Lema B eksak (γ(t)=A(βt), galat 0,0) → TEOREMA tanpa-syarat. Teorema A.1 eksponen ½ eksak aritmetika; terukur N^-0,485, CI-95% [-0,506,-0,459] → teorema bersyarat, L3 tetap …
  <br>⤷ `figur/sig_R4c_teorema_bukti.png` · `docs/PSI-SIG_Fondasi_v0.1.md`, `docs/PSI-SIG_R4c_teorema_epsc.md`, `docs/PSI-SIG_R4a_uniter.md`, `docs/PSI-SIG_R4b_born.md`, `docs/PSI-SIG_R4c_rmt.md`
- **[NASKAH]** `R4` [PSI-SIG_R4_Kesatuan.md](docs/PSI-SIG_R4_Kesatuan.md) · 13 Jul — Program R4 — Ranah Kuantum Teori Idris
  <br>↳ SIG tak-teratur kuantum-kacau (⟨r⟩=0,537 vs acuan 0,5307); slope balistik Q=0,998; kaidah Born eksak; panah-waktu memicu GOE→GUE; Teorema B tanpa-syarat, Teorema A bersyarat …
  <br>⤷ `figur/sig_R4a_uniter.png`, `figur/sig_R4b_born.png`, `figur/sig_R4c_rmt.png`, `figur/sig_R4c_teorema_bukti.png` · `docs/PSI-SIG_Teorema_R4.md`, `docs/PSI-SIG_Fondasi_v0.1.md`, `docs/PSI-SIG_R4c_teorema_epsc.md`, `docs/PSI-SIG_R4a_uniter.md`, `docs/PSI-SIG_R4b_born.md`, `docs/PSI-SIG_R4c_rmt.md`
- **[LOLOS]** [PSI-SIG_U-Bell-CHSH.md](docs/PSI-SIG_U-Bell-CHSH.md) · 16 Jul — U-Bell/CHSH — violasi-Bell dari eigenvektor $L_{\rm sym}$ graf: substrat deterministik-non-lokal = QM sejati (§7 Bell/superdeterminisme)
  <br>↳ Smax=2,828427=2√2, 0 kasus S>2√2; 18.445 dari 2×10⁴ graf punya eigenvektor terjerat; 97,9% melanggar Bell
  <br>⤷ `figur/bell_chsh.png`
- **[LOLOS]** [PSI-SIG_U-Multipartite-GHZ-W.md](docs/PSI-SIG_U-Multipartite-GHZ-W.md) · 16 Jul — U-Multipartite — GHZ vs W dari topologi-graf: aturan "tautan-lintas" menskala ke 3-benda
  <br>↳ Dimer {000,111}→GHZ τ3=1,0000, pairwise 0; segitiga {001,010,100}→W pairwise=0,667, τ3=0; genericity GHZ 95,9%, W 2,7%, keduanya 2,2%
  <br>⤷ `figur/multipartite_ghz_w.png` · `data/multipartite.json`
- **[CAMPURAN]** [PSI-SIG_U-Multipartite-Q4.md](docs/PSI-SIG_U-Multipartite-Q4.md) · 16 Jul — U-Multipartite-Q4 — keterjeratan 4-qubit dari topologi-graf: aturan motif→kelas MENSKALA (dengan satu batas-tajam)
  <br>↳ GHZ₄, W₄, Dicke lahir dari motif berbeda sesuai pola; cluster-state TAK-lahir sebagai eigenvektor tunggal, overlap-maksimum 0,708<1
  <br>⤷ `figur/multipartite_q4.png` · `data/q4_generic.json`
- **[LOLOS]** [PSI-SIG_U-Dualisme-GelombangPartikel.md](docs/PSI-SIG_U-Dualisme-GelombangPartikel.md) · 16 Jul — U-Dualisme — eksperimen celah-ganda dalam Teori Idris: gelombang, partikel, dan komplementaritas dari satu operator $L_{\rm sym}$
  <br>↳ Gelombang: fringe V≈0,71. Partikel: klik Born konvergen y≈50 pada N=30 000. Komplementaritas: V²+D²=1,000000 eksak; endpoint graf-produk V=1,000,E=0 dan Bell V=0,000,E=1
  <br>⤷ `figur/wave_particle_ti.png` · `data/wpd.json`
- **[TERKONFIRMASI]** [PSI-SIG_Pemetaan_A_Bound.md](docs/PSI-SIG_Pemetaan_A_Bound.md) · 19 Jul — Pemetaan Peluang-LANGSUNG A — Spektrum $L_{\rm sym}\subset\[0,2\]$
  <br>↳ λ∈[0,2] terpenuhi mutlak pada 8 kelas-graf; λmax=2 tepat pada yang-bipartit; σ≤1 (maksimum σ=1,0000 pada matching-sempurna); MT/ML≥1 selalu; c,e teori (1,1) identik pengukuran …
- **[KAJIAN]** [PSI-SIG_Pemetaan_B_Stone.md](docs/PSI-SIG_Pemetaan_B_Stone.md) · 19 Jul — Pemetaan Peluang-LANGSUNG B — $e^{-itL_{\rm sym}}$ uniter ← Teorema Stone
  <br>↳ Empat kelas graf: maks‖U†U−I‖ dari 6×10⁻15 (C8) hingga 3×10⁻14 (4-torus); ‖ψ(t)‖²=1,0000000000; kontras non-Hermitian norma meledak 1,00→1,74, membuktikan Hermiticity krusial
- **[TERKONFIRMASI]** [PSI-SIG_Pemetaan_C_Tsirelson.md](docs/PSI-SIG_Pemetaan_C_Tsirelson.md) · 19 Jul — Pemetaan Peluang-LANGSUNG C — $S\le2\sqrt2$ ← Batas Tsirelson
  <br>↳ Identitas operator terverifikasi hingga 3,6×10⁻¹⁵ atas 3.000 observabel-acak; S-maksimum=2,8284; saturasi S=2,828427; 135 eigenvektor: 72 melanggar-Bell (53,3%), 0 melampaui 2√2.
- **[KAJIAN]** [PSI-SIG_Pemetaan_E_FadellNeuwirth.md](docs/PSI-SIG_Pemetaan_E_FadellNeuwirth.md) · 19 Jul — Pemetaan Peluang-LANGSUNG E — anyon-mustahil ← $\pi_1$ ruang-konfigurasi (Fadell–Neuwirth)
  <br>↳ P²=I memberi eigen {+1,-1} eksak; 3.000 holonomi-riil-ortogonal semua O²=I, simpangan-maks 6,66×10⁻16; d=2 kontras P²≠I, anyon diizinkan
- **[CAMPURAN]** [PSI-SIG_Heisenberg_dari_SIG.md](docs/PSI-SIG_Heisenberg_dari_SIG.md) · 21 Jul — Ketidakpastian-Heisenberg dari SIG — derivasi, batas, dan koreksi-GUP
  <br>↳ Bentuk-Robertson otomatis dari Hermitisitas; identitas-inti eksak galat 1,1×10^-16; Heisenberg-baku ħ/2 pulih eksak di IR; koreksi-GUP bertanda minus (berbeda GUP-dawai plus); ħ …
- **[CAMPURAN]** [PSI-SIG_U-Heisenberg-4D.md](docs/PSI-SIG_U-Heisenberg-4D.md) · 23 Jul — U-Heisenberg-4D — Aljabar-Heisenberg penuh dari SIG ruang-waktu
  <br>↳ Galat-maks 0,0 untuk Xμ,Xν; Pμ,Pν; dan Xμ,Pν silang; diagonal-bulk 10^-16; GUP tetap-minus; isotropi selisih <1%; produk ketidakpastian memuncak ≈0,463, bukan-persis 0,5 pada L=10

### 2.11 Materi, gauge, generasi, dan Model Standar

*Cacat topologis sebagai materi, grup gauge, fermion dan tiga generasi, Jarlskog/CP, khiralitas, Koide, massa, dan memori kemiringan (KMR1).*

- **[CAMPURAN]** [PSI-SIG_Materi_CacatTopologis.md](docs/PSI-SIG_Materi_CacatTopologis.md) · 14 Jul — Arah (1) — Materi dari Graf: Keadaan-Terikat pada Cacat Topologis
  <br>↳ Disklinasi q=5,6,7 tak mengikat (λmax=1,5391 identik, tepi cakram); kekosongan mengikat λb=1,5164, gap 48× spasi, PR 23,2→22,2 jenuh, ξ 1,62→1,65; cacah aditif 1,2,3 lalu …
  <br>⤷ `figur/matter_defect_states.png`
- **[CAMPURAN]** [PSI-SIG_Materi_3plus1D.md](docs/PSI-SIG_Materi_3plus1D.md) · 14 Jul — Materi di 3+1D — Ambang Keadaan-Terikat pada Cacat
  <br>↳ Kekosongan tak mengikat (PR 54→143→246, ekstended); blob-atraktif mengikat kuat (PR jenuh 4,2→3,4→4,1, gap=16×, cacah aditif eksak 1,2,3,4 pada λb=1,025).
  <br>⤷ `figur/matter_4d_threshold.png`
- **[LOLOS]** [PSI-SIG_U-Gauge-Holonomi.md](docs/PSI-SIG_U-Gauge-Holonomi.md) · 15 Jul — U-Gauge-Holonomi (batu-pertama #6) — koneksi ber-holonomi terkuantisasi dari graf
  <br>↳ Holonomi terkuantisasi tepat dalam satuan 60°=π/3; konstan +60° untuk ρ<2,5/3,5/4,5 (null q=6: 0° di semua radius); aditif pada dua-cacat; kekal-topologis.
  <br>⤷ `figur/gauge_holonomy.png`
- **[LOLOS]** [PSI-SIG_U-Gauge-Batu3_SU2.md](docs/PSI-SIG_U-Gauge-Batu3_SU2.md) · 15 Jul — U-Gauge-Batu3 — menaikkan grup gauge Z₂ → U(1) → SU(2)
  <br>↳ Invariansi-gauge ‖Δspec‖∞=10⁻¹⁴ pada U(1) dan SU(2); jembatan Z₂⊂U(1) di Φ=π sebesar 1,2×10⁻¹⁴; komutator SU(2) ‖[Ux,Uy]‖=0,90; ⟨W⟩ naik dari -0,01 ke 0,62
  <br>⤷ `figur/gauge_ladder.png` · `data/u1_gauge.json`, `data/su2_mc.json`
- **[LOLOS]** [PSI-SIG_U-Gauge-Batu4_MateriGauge.md](docs/PSI-SIG_U-Gauge-Batu4_MateriGauge.md) · 15 Jul — U-Gauge-Batu4 — kopling materi–gauge: proto-materi bermuatan SU(2)
  <br>↳ Tiga-dari-tiga hipotesis LULUS: splitting 1,4×10⁻¹⁴ (doublet), amplitudo 2,82 periodik-2π (muatan=1), modulasi fluks 0,047 meluruh 0,082→0,047→0,036→0,021 (interaksi)
  <br>⤷ `figur/matter_gauge.png` · `data/matter_gauge.json`
- **[NASKAH]** [PSI-SIG_Konsolidasi_Gauge.md](docs/PSI-SIG_Konsolidasi_Gauge.md) · 15 Jul — Konsolidasi Arc-Gauge — Utang #6 dari NOL ke SU(2)+materi-bermuatan
  <br>↳ Papan-skor #6 gauge naik 0→2, #5 materi 1→2; terbukti holonomi graf, tangga Z₂⊂U(1)⊂SU(2), SU(2) non-Abelian (komutator ‖[Ux,Uy]‖=0,90), materi-bermuatan, pola elektrolemah …
  <br>⤷ `figur/toe_scorecard.png`
- **[CAMPURAN]** [PSI-SIG_U-Gauge-Batu5_TurunanGrup.md](docs/PSI-SIG_U-Gauge-Batu5_TurunanGrup.md) · 15 Jul — U-Gauge-Batu5 — menurunkan grup-gauge dari informasi: SU(2) = penutup-ganda ruang-3D?
  <br>↳ so(3)≅su(2) terverifikasi (err 0 vs 2); rotasi-spinor 4π eksak; Dirac–Kähler spektrum ±simetrik (err 2×10⁻¹⁴); namun mode-skalar-simpul = vektor, dua SU(2) belum disatukan
  <br>⤷ `figur/gauge_batu5_derive.png` · `data/batu5_derive.json`
- **[LOLOS]** [PSI-SIG_U-Gauge-SU3_Warna.md](docs/PSI-SIG_U-Gauge-SU3_Warna.md) · 15 Jul — U-Gauge-SU(3) — warna & gaya-kuat: kerangka SIG memuat QCD lengkap
  <br>↳ Lima dari lima uji lulus: rank-2 Cartan; |d|maks SU(3)=0,577≠0; plaket naik 0,020→0,483; C₂ fundamental=4/3, adjoint=3; barion singlet C₂=0, quark tunggal C₂=4/3
  <br>⤷ `figur/gauge_su3.png` · `data/su3_mc.json`, `data/su3_struct.json`
- **[LOLOS]** [PSI-SIG_U-Gauge-ModelStandar.md](docs/PSI-SIG_U-Gauge-ModelStandar.md) · 15 Jul — U-Gauge-Model Standar — grup-produk SU(3)×SU(2)×U(1): anomali, hiper-muatan, Weinberg
  <br>↳ Lima dari lima uji lulus: rank total 4, enam anomali batal (<10⁻¹⁵), 20.000 penetapan-Y acak 0% lulus, Q=T₃+Y eksak, sin²θW=3/8=0,375
  <br>⤷ `figur/gauge_standard_model.png` · `data/sm_gauge.json`
- **[CAMPURAN]** [PSI-SIG_U-Fermion-Generasi.md](docs/PSI-SIG_U-Fermion-Generasi.md) · 15 Jul — U-Fermion-Generasi — menurunkan rep-fermion & tiga-generasi dari SIG
  <br>↳ dim ker(D)=Σβ cocok 5/5 topologi; mekanisme-generasi genuin (replikasi-topologis); namun b1=k bebas, uji k=0..4 beri b1=0,1,2,3,4 persis — angka-3 tak diturunkan
  <br>⤷ `figur/fermion_generations.png` · `data/fermion_taste.json`, `data/fermion_gen.json`, `data/fermion_index.json`
- **[CAMPURAN]** [PSI-SIG_U-DistribusiLubang-Dinamik.md](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md) · 15 Jul — U-Distribusi-Lubang Dinamik — menyerang cacah-generasi=3 langsung
  <br>↳ Pachner: b₁ konstan=2 (tak memilih). Gas ideal: ⟨b₁⟩=A·e^(−μ) mulus-monoton, b₁=3 hanya 22%. Gas interaksi: puncak P_mode≈37% tapi rasio P_mode/P_tetangga cuma 1,11, posisi …
  <br>⤷ `figur/holes_dynamic.png` · `data/holes_interacting.json`, `data/holes_modescan.json`, `data/holes_ideal.json`
- **[GUGUR]** [PSI-SIG_U-KunciMuKappa_Generasi.md](docs/PSI-SIG_U-KunciMuKappa_Generasi.md) · 15 Jul — U-Kunci-μ/κ — uji-penentu penguncian rasio-kopling ke skala-Planck (cacah-generasi)
  <br>↳ μ=0,180/cacat linear eksak; koefisien-κ(Q²)=−3,5×10⁻¹⁵=NOL presisi-mesin (residual 10⁻³²); jadi μ/κ→∞, suku κn² tak ada
  <br>⤷ `figur/mukappa_lock.png`
- **[GUGUR]** [PSI-SIG_U-Generasi-DuaRute.md](docs/PSI-SIG_U-Generasi-DuaRute.md) · 15 Jul — U-Generasi-DuaRute — sektor-R² vs orbifold Dirac–Kähler (uji + pemilihan)
  <br>↳ Kedua rute gagal pada cacah-3: ΔM2 negatif dan tumbuh (-0,051 hingga -0,498, anti-stabil); teorema Lagrange melarang Z3⊂(Z2)^(d/2) di setiap dimensi — Rute-1 tembok-lunak, Rute-2 …
  <br>⤷ `figur/generasi_routes.png`
- **[CAMPURAN]** [PSI-SIG_U-Generasi-Rute1-R2.md](docs/PSI-SIG_U-Generasi-Rute1-R2.md) · 15 Jul — U-Generasi-Rute1-R² — aksi turunan-tinggi eksplisit: κ>0 ada, tetapi ortogonal terhadap generasi
  <br>↳ κ>0 ada (koefisien Q²=1,0000, κ_geom≈1,097), tetapi ortogonal terhadap b1: flip-Pachner R²:0→4 dengan b1 tetap 2; generasi-lubang S_R²=6n linear (koefisien n²=0,000); minimum …
  <br>⤷ `figur/r2_action.png`
- **[CAMPURAN]** [PSI-SIG_U-RepFermion-Irreducible.md](docs/PSI-SIG_U-RepFermion-Irreducible.md) · 15 Jul — U-RepFermion-Irreducible — Kogut–Susskind atas Dirac–Kähler: SIG melahirkan 4 rasa; satu spinor lokal-chiral mustahil (Nielsen–Ninomiya)
  <br>↳ Λ=S⊗T lahir eksak ([L,R]=0); staggering 16→4 rasa; proyektor rasa-tunggal nonlokal-total (rasio 1,000); Wilson mengangkat doubler tapi {W,ε} pecah 0→2,0
  <br>⤷ `figur/rep_fermion.png`
- **[CAMPURAN]** [PSI-SIG_U-Jarlskog-Cacah3-G1.md](docs/PSI-SIG_U-Jarlskog-Cacah3-G1.md) · 17 Jul — U-Jarlskog (G-1): Cacah-Generasi-3 sebagai Anak Panah-Waktu
  <br>↳ Teorema KM lolos (0/60 konfig n=2 >ambang); genericity lolos (60/60 n=3, median J=1,8×10⁻⁷); kontrol ε=0 eksak; keganjilan 12/12; hukum-fluks gagal, korelasi-rank −0,29
  <br>⤷ `figur/jarlskog_substrat_asli.png` · `kode/jarlskog_toy.py`
- **[LOLOS]** [PSI-SIG_U-Jarlskog-Keharusan-Driston-G1b.md](docs/PSI-SIG_U-Jarlskog-Keharusan-Driston-G1b.md) · 18 Jul — U-Jarlskog-Keharusan (G-1b): Panah-Waktu MEMAKSA CP-Violation
  <br>↳ σ(δ)∝J² dengan korelasi r=0,9991; σ(δ=0)=0 dan σ(δ=π)=0 eksak; E-terungkap linear-ganjil dlm J (R²=1,00); J=0 non-kritis pada 10/10 konfigurasi dan generik 12/12 generator
  <br>⤷ `figur/jarlskog_keharusan_driston.png`
- **[CAMPURAN]** [PSI-SIG_JangkarD_Lambda_Neutrino.md](docs/PSI-SIG_JangkarD_Lambda_Neutrino.md) · 25 Jul — Jangkar-D (Λ–ν) — uji ΔR≈2: hipotesis-awal gugur, mekanisme-lebih-baik ditemukan
  <br>↳ ΔR terukur 0,0±0,3 (bukan 1,84), N-invarian sempurna; namun E_Λ,lok terkunci pada E_ν dalam faktor ≲3 lintas 20× rentang-V0, mereduksi teka-teki-Λ dari 122-orde menjadi ~2,3-orde …
- **[SEBAGIAN]** [PSI-SIG_Faktor217_dari_Kun.md](docs/PSI-SIG_Faktor217_dari_Kun.md) · 25 Jul — Memburu Faktor-217 dari Benih-Kun — pengenceran-kosmik cacat-topologis
  <br>↳ Beku-Planck murni (f\*=1) memberi shortfall 43× (122 orde jadi 1,6 orde); cocok-eksak menuntut epos-beku Ef~1,6×10^18 GeV untuk f\*=0,1, tapi f\* dan Tf belum diturunkan …
- **[CAMPURAN]** [PSI-SIG_UFraksiCacatKun.md](docs/PSI-SIG_UFraksiCacatKun.md) · 25 Jul — U-Fraksi-Cacat-Kun — kerapatan-cacat lahir-struktural dari aturan-tumbuh
  <br>↳ mean-deg=2k=8,00 (std 0,015); b1/N→k-1=3,00 EKSAK (std 0,007) size-invariant; namun deg_max tetap crumple 18→162; T_f masih di-fit
- **[LOLOS]** [PSI-SIG_GarisTunneling_dari_Kun.md](docs/PSI-SIG_GarisTunneling_dari_Kun.md) · 25 Jul — Garis-Tunneling dari Benih-Kun — κ diturunkan, bukan disandarkan toy-1D
  <br>↳ Formula κ=arccosh(1−d·Eikat) terverifikasi-numerik d=1–4 (eksak di d=1); κ4D=2,91 (vs toy 1,82), peta-R menyusut ×0,63, gugus-per-sektor dan ordering invarian
- **[CAMPURAN]** [PSI-SIG_UInterceptKun.md](docs/PSI-SIG_UInterceptKun.md) · 25 Jul — U-Intercept-Kun — intercept garis-tunneling $b_0$ dari struktur, bukan-fit
  <br>↳ A≈5,5 nyaris-d-invarian (d=1:5,70, d=4:5,47); b0=ln A terderivasi-struktural. Namun uji-R-bulat gagal: |R-bulat| rata=0,186 (acak=0,25), hanya 5/12 dekat-integer
- **[TERKONFIRMASI]** [PSI-SIG_KuantisasiMassa_IndeksN.md](docs/PSI-SIG_KuantisasiMassa_IndeksN.md) · 26 Jul — Kuantisasi-Massa via Indeks-Aksi n — usulan-USER: kaitan ħ dan m_Planck
  <br>↳ 21 anak-tangga (V0=2, w=10); korelasi n_terikat vs √V0·w = 0,96; tangga En+V0=Cn², C konstan <5% (n=1–5, dua-V0)
- **[CAMPURAN]** [PSI-SIG_UTaksonomiCacat.md](docs/PSI-SIG_UTaksonomiCacat.md) · 26 Jul — U-Taksonomi-Cacat — massa-individual dari muatan-cacat q dan indeks-n
  <br>↳ E0(q) monoton diskret (−0,414 hingga −0,964), parameter-free; tapi maks-rasio single-cacat hanya 9,8 vs target 207 (err 95%)
- **[CAMPURAN]** [PSI-SIG_Pemetaan_Lepton_Koide.md](docs/PSI-SIG_Pemetaan_Lepton_Koide.md) · 26 Jul — U-Pemetaan-Partikel-Cacat (lepton) — cacah-3 dan Koide MENYATU via Z₃
  <br>↳ Q_Koide=2/3 EKSAK ∀δ terbukti numerik (7-nilai-δ, struktural 0-parameter); fit δ=2/9, M=0,560 GeV^1/2 beri τ-postdiksi err 0,0%, tapi δ BUKAN dari-kun
- **[CAMPURAN]** [PSI-SIG_UFaseKoide.md](docs/PSI-SIG_UFaseKoide.md) · 26 Jul — U-Fase-Koide — δ dari struktur-3-lubang: √2 diturunkan, δ≠0 dari panah-waktu
  <br>↳ √2 = kondisi-equipartisi (rasio-daya E/trivial =1,000); eksistensi δ≠0 = teorema pemecahan-T; magnitudo δ=2/9 belum-diturunkan-unik.
  <br>⤷ `figur/fase_koide.png`
- **[CAMPURAN]** [PSI-SIG_UMagnitudoFluksKun.md](docs/PSI-SIG_UMagnitudoFluksKun.md) · 26 Jul — U-Magnitudo-Fluks-Kun — PENUTUP arc-massa: buru $\phi$ dari geometri-3-lubang
  <br>↳ Holonomi-C₃=2π/3 topologis menurunkan struktur-Koide (Q=2/3, √2); offset-δ tetap kontinu (φ=0,05→0,30 memberi mτ/me=10→∞); numerologi 𝔻·2π≈δ (0,220 vs 0,222) ditolak
  <br>⤷ `figur/magnitudo_fluks.png`
- **[CAMPURAN]** [PSI-SIG_UKuatCPKun.md](docs/PSI-SIG_UKuatCPKun.md) · 26 Jul — U-KuatCP-Kun — magnitudo-splitting dari dinamika-panah-waktu: LANTAI arc-massa
  <br>↳ Uji-1 lolos (J proporsional g, eksak nol di g=0); Uji-2 gugur (spektrum melebar tak-terbatas, g=10→[-9,11]); Uji-3 gugur (entropi-vN puncak di g→0, mean 0,05, bukan interior)
  <br>⤷ `figur/kuatcp_lantai.png`
- **[RANCANGAN]** [PSI-SIG_PetaSerangan_SM.md](docs/PSI-SIG_PetaSerangan_SM.md) · 26 Jul — Peta-Serangan Model-Standar — tiga-utang-SM dirangkai dari benih-kun, berbekal empat-dosir
  <br>↳ Audit-silang: beberapa utang-dosir sudah-tertutup (Bekenstein–Hawking, causal-set, Clifford/Dirac–Kähler, RMT GOE→GUE, MaxEnt); zeta-Ihara, ER=EPR, Fisher–Rao, Partanen–Tulkki …
- **[CAMPURAN]** [PSI-SIG_USMAnomali.md](docs/PSI-SIG_USMAnomali.md) · 26 Jul — U-SM-Anomali — uji-jatuh-terkeras: hipermuatan & pembatalan-anomali dari SIG
  <br>↳ Cacah-fermion terukur b_p=(1,4,6,4,1), Σ=16, cocok 16-Weyl-SM+νR. Teorema pembatalan-anomali Hodge-ganjil terbukti, 5 fungsi-uji 0-eksak, kontrol-acak gagal-batal 998/1000. …
  <br>⤷ `figur/anomali_sm.png`
- **[LOLOS]** [PSI-SIG_UKhiralitasSIG.md](docs/PSI-SIG_UKhiralitasSIG.md) · 26 Jul — U-Khiralitas-SIG — mode-cacat + K_skew memilih satu-tanda-khiralitas
  <br>↳ Tiap-cacat mengikat mode E=0 dengan γ=±1 eksak, lokalisasi 1,000/0,000, tanda mengikuti tanda-lompatan-massa; 10/12 kombinasi (r,m0,g) konsisten; tanpa L_sym terjadi doubling …
  <br>⤷ `figur/khiralitas_sig.png`
- **[TERKONFIRMASI]** [PSI-SIG_UKhiralitas4D.md](docs/PSI-SIG_UKhiralitas4D.md) · 26 Jul — U-Khiralitas-SIG Perluasan-4D — Weyl-khiral per-dinding BERTAHAN di ruang-waktu-penuh
  <br>↳ 4-mode-nol eksak (sv=10^-17..10^-65): 2-spin Weyl-doublet × 2-dinding, γ5=±1 terkunci, doubler tergap semua-16-sudut, jendela-topologis 0&lt;M0<2r terkonfirmasi; kink-4D-naif …
  <br>⤷ `figur/khiral4d.png`
- **[LOLOS]** [PSI-SIG_UKhiralNetto.md](docs/PSI-SIG_UKhiralNetto.md) · 26 Jul — U-Khiralitas-SIG langkah-(ii) — cacat-tak-setara → khiralitas-NETTO
  <br>↳ Mode-cermin naik-massa E≈λ, Weyl-fisik tetap E=0; khiralitas-netto jendela-IR 0→−1 eksak untuk λ≳0,2; robustness 16/16 kombinasi
  <br>⤷ `figur/khiral_netto.png`
- **[LOLOS]** [PSI-SIG_UKhiralSigmaY.md](docs/PSI-SIG_UKhiralSigmaY.md) · 26 Jul — U-Khiralitas-SIG langkah-(iii) — UJI-JATUH-FINAL $\sum Y$: LULUS (struktural), dengan batas-jujur
  <br>↳ Pembatalan terjadi di-dalam tiap-sektor-khiralitas, eksak; diverifikasi 100k (a,b) acak, maks-simpangan=0; diskriminatif: Y-acak beri sektor≈0 hanya 0/20000 = 0,000%
  <br>⤷ `figur/khiral_sigmaY.png`
- **[CAMPURAN]** [PSI-SIG_USMKuarkCKM.md](docs/PSI-SIG_USMKuarkCKM.md) · 26 Jul — U-SM-Kuark & U-SM-CKM — pernikahan spektrum-khiral × embedding-gauge
  <br>↳ Multiplet-SM EKSAK (16→1-generasi), 6-anomali batal, sin²θW=3/8=0,375; CKM diagonal-dominan hierarki-benar tapi λ≈0,11 vs 0,225-teramati (faktor-2), belum-Wolfenstein-kuantitatif
  <br>⤷ `figur/sm_kuark_ckm.png`
- **[CAMPURAN]** [PSI-SIG_SeranganUtangAkar.md](docs/PSI-SIG_SeranganUtangAkar.md) · 26 Jul — Serangan Utang-Akar — geometri-cacat $(R_i, q_i)$ dari-kun
  <br>↳ Lapis-1: jarak-rata keadaan-terikat ke inti-siklus 0,53 vs kontrol-acak 2,27, p=2,3×10−10. Lapis-2: distribusi-q kolaps (KS p=0,29), kuantisasi belum muncul. Lapis-3: diameter …
  <br>⤷ `figur/akar_kun.png`
- **[CAMPURAN]** `KMR1` [PSI-SIG_KMR1_MemoriKemiringan.md](docs/PSI-SIG_KMR1_MemoriKemiringan.md) · 1 Nov — KMR1 — Apakah kemiringan diingat? Spektrum membacanya di jendela yang bergeser; $J$ menyimpannya bersama struktur lokasi generasi
  <br>↳ ⟨r⟩ INGAT di ketiga keluarga, kun γ_r=-0,49 (P-a gugur); J TAK-TERPUTUSKAN pada kun γ_J=0,08 (P-b tidak terpenuhi); lema c1 gugur (1 dari 3); P-c lulus rasio 1,000; P-d gugur …
  <br>⤷ `figur/KMR1_vonis.png` · `data/KMR1_tambahan.json`, `data/KMR1_mentah.json`, `data/KMR1_hasil.json`, `data/cek_urutan_eigsh.json`, `data/KMR0_benih_K6.json`, `data/prereg_KMR1.json` · `docs/KMR1_bukti.md`

### 2.12 Waktu, Driston, kosmologi, dan skala Planck

*Hipotesis Driston dan panah waktu, CMB, horizon, rasio tensor, bariogenesis, energi gelap, rezim Planck, kesetaraan informasi–energi, jangkar numerik.*

- **[SEBAGIAN]** [PSI-SIG_Planck.md](docs/PSI-SIG_Planck.md) · 11 Jul — Analisis rezim Planck dalam kerangka SIG
  <br>↳ d_s rezim menengah median 4.5 (3.9 … 4.9) sesuai ekspektasi IR=4, tapi UV jatuh ke 0.06 … 1.7, bukan plateau di 2; kisi statis tak tunjukkan reduksi 4→2
  <br>⤷ `figur/sig_Planck_rezim.png` · `kode/tifpy_spectral.py`
- **[CAMPURAN]** [PSI-SIG_Info_Energi.md](docs/PSI-SIG_Info_Energi.md) · 11 Jul — Kesetaraan Informasi–Energi dalam PSI/SIG
  <br>↳ Pada suhu Planck, 1 bit = 0.69 = ln2 × energi Planck; bulk ~r^1.73, info-frontier ~r^0.90; suhu T=dE/dS naik 80→2600, bukan tetap.
  <br>⤷ `figur/sig_Info_Energi.png` · `kode/tifpy_generative.py`
- **[NASKAH]** [PSI-SIG_Sintesis_benih.md](docs/PSI-SIG_Sintesis_benih.md) · 11 Jul — Sintesis: Planck + White Hole + Info-Energi → tiga gagasan penguat baru
  <br>↳ Benih = node {0,1,2} (birth=0 ∧ past=0, N=903); eksentrisitas benih maksimal (40), bukan minimal; panah tunggal terkonfirmasi; C_plateau tak monoton (0,58; 1,06; 0,99; 0,85) …
  <br>⤷ `figur/sig_Sintesis_benih.png`
- **[CAMPURAN]** [PSI-SIG_PanjangPlanck_Spektral.md](docs/PSI-SIG_PanjangPlanck_Spektral.md) · 13 Jul — Panjang Planck dari Graf Spektral — Uji Utang \[K5.1\]
  <br>↳ Graf menunjukkan skala-UV alami (ds→0 di t≲0,5) namun pemisahan skala ~N^0,479≈N^1/d untuk d=2, membuktikan skala itu rasio, bukan absolut
  <br>⤷ `figur/planck_length_spectral.png`
- **[LOLOS]** [PSI-SIG_Konstanta_Roadmap.md](docs/PSI-SIG_Konstanta_Roadmap.md) · 13 Jul — Penyelesaian Utang Konstanta Fundamental — Roadmap & Temuan ℏ=1
  <br>↳ ℏ=1 eksak; v_g^max=1 di k=π/2; c kerucut kausal=1,0000; selisih 0,00; verifikasi paket k0=π/2 memberi v=0,9998≈1
  <br>⤷ `figur/hbar_c_consistency.png` · `docs/PSI-SIG_Neraca_Jembatan_Dimensi.md` · `makalah/Teori-Idris.pdf`
- **[GUGUR]** [PSI-SIG_U-K2_OmegaLambda.md](docs/PSI-SIG_U-K2_OmegaLambda.md) · 13 Jul — \[U-K2\] Uji Falsifikasi: Energi Gelap $\Omega_\Lambda$ dari Rasio Spektral
  <br>↳ Fraksi >1,2 bergantung objek (0,161–0,435), tak konvergen ke 0,68; ambang tak istimewa; namun fraksi energi di λ>1 universal ≈0,75 (sebaran 0,034), bukan 0,68
  <br>⤷ `figur/omega_lambda_falsifikasi.png` · `docs/PSI-SIG_Konstanta_Roadmap.md` · `makalah/Teori-Idris.pdf`
- **[CAMPURAN]** [PSI-SIG_RPlanck_InfoEnergi.md](docs/PSI-SIG_RPlanck_InfoEnergi.md) · 13 Jul — R-Planck — Kesetaraan Informasi–Energi di Titik "Kun"
  <br>↳ E=N=I eksak untuk semua objek; T=dE/dS=1/β dengan rasio median 1,0003; C≈d_s/2 (blok-4 d_s≈4,3, C≈2,1); E_Planck absolut tetap kalibrasi, bukan turunan
  <br>⤷ `figur/rplanck_infoenergi.png`
- **[CAMPURAN]** [PSI-SIG_Driston_WadahIE.md](docs/PSI-SIG_Driston_WadahIE.md) · 14 Jul — Hipotesis Driston — Wadah Ber-Kapasitas Tetap $I{+}E$
  <br>↳ I+E=ln N kekal eksak; E≤ln2 terverifikasi (dimer-gas E=0,6931); geometri nyata f_E≈0,01–0,05 (99% laten); namun E_Planck & t<0 dikoreksi jadi kalibrasi dan 'di luar waktu'
  <br>⤷ `figur/driston_hypothesis.png`
- **[CAMPURAN]** [PSI-SIG_Driston_PanahWaktu.md](docs/PSI-SIG_Driston_PanahWaktu.md) · 14 Jul — Driston → Panah Waktu — Satu Akar, Panah Sejajar
  <br>↳ Panah-1 terbukti teorema (E naik 0→0,0455); panah-2 nyata namun f_E meluruh; panah-3 sugestif, ⟨r⟩:0,532→0,582 mendekati GUE (0,600), memakai universalitas RMT
  <br>⤷ `figur/driston_arrow_time.png`
- **[LOLOS]** [PSI-SIG_Driston_JamPeluruhan.md](docs/PSI-SIG_Driston_JamPeluruhan.md) · 14 Jul — Jam Peluruhan Driston — Menyematkan $t_P$ ke $I\to E$
  <br>↳ τ=0: tick divergen ∞ (TIMELESS); τ=1: t⊥ ML=1,571 t_P, MT=5,76 t_P; identik 1,571 t_P di 4 graf; evolusi nyata blok-4 t1/2=3,2 t_P, dimer-gas 0,79 t_P
  <br>⤷ `figur/driston_clock.png`
- **[CAMPURAN]** [PSI-SIG_Driston_SatuWaktu.md](docs/PSI-SIG_Driston_SatuWaktu.md) · 14 Jul — Satu Waktu, Dua Wajah — Apakah $\tau$ (kun) $=$ $s$ (uniter)?
  <br>↳ Kun-flow: I turun 6,685→6,639 (Δ=-0,045), non-uniter. Uniter: S_vN invarian, simpangan 1,6×10^-15 — τ≠s (H1 gugur-naif). H2: t1/2·σ(λ)≈0,90 tapi rekurensi hanya ~N^-0,16 …
  <br>⤷ `figur/driston_tau_vs_s.png`
- **[CAMPURAN]** [PSI-SIG_Driston_dan_Waktu.md](docs/PSI-SIG_Driston_dan_Waktu.md) · 14 Jul — Driston dan Waktu — Bagaimana Waktu Lahir dari Peluruhan Informasi
  <br>↳ dE/dτ≥0 terbukti (E:0→0,0455 monoton); τ=s ditolak (melanggar unitaritas); klaim revival→0 dikoreksi jadi ⟨P⟩∞≈0,034, 0,043, 0,024, 0,027, 0,025 (~3%), non-monoton, bukan nol eksak
  <br>⤷ `figur/driston_arrow_time.png`, `figur/driston_clock.png`, `figur/driston_tau_vs_s.png`, `figur/driston_honesty.png` · `docs/PSI-SIG_Driston_PanahWaktu.md`, `docs/PSI-SIG_Driston_JamPeluruhan.md`, `docs/PSI-SIG_Driston_SatuWaktu.md`, `docs/PSI-SIG_Driston_WadahIE.md`
- **[LOLOS]** [PSI-SIG_Driston_Kosmologi.md](docs/PSI-SIG_Driston_Kosmologi.md) · 14 Jul — Kosmologi Driston — Energi-gelap sebagai vakum spektral
  <br>↳ ⟨λ⟩=1,0000000000 di N=750–8100 memaksa w_vakum=−1 eksak; w_fluktuasi≈−0,94 (kontrol crumpled −0,93); f_I→1 menuju 0,9957 (dominasi vakum tumbuh)
  <br>⤷ `figur/driston_cosmology.png`
- **[LOLOS]** [PSI-SIG_Driston_Interaksi.md](docs/PSI-SIG_Driston_Interaksi.md) · 14 Jul — Interaksi antar-Driston & Energi-Gelap — satu sektor spektral
  <br>↳ λrel ∝ g1,00 (linear); E_int negatif di semua jenis Driston (bola-3D −0,0026, ER −0,0063, cincin-1D −0,0607); tepat M−1 mode kolektif IR (1, 3, 7 untuk M=2, 4, 8)
  <br>⤷ `figur/driston_interaction.png`
- **[CAMPURAN]** [PSI-SIG_U-Gaya-Driston.md](docs/PSI-SIG_U-Gaya-Driston.md) · 14 Jul — U-Gaya-Driston — Hukum-gaya efektif antar-Driston
  <br>↳ Kanal materi mati (Δλ∼10⁻¹⁵); kanal gelap tarik nyata, E_int negatif monoton (r=5–9), tapi peluruh sebagai r⁻⁶,⁶, bukan 1/r — materi-gelap-sebagai-mode-kolektif difalsifikasi
  <br>⤷ `figur/driston_force.png`
- **[CAMPURAN]** [PSI-SIG_U-Materi-gelap-b.md](docs/PSI-SIG_U-Materi-gelap-b.md) · 14 Jul — U-Materi-gelap-b — Kandidat materi-gelap di jalur-geometri
  <br>↳ Band-tail intrinsik gugur (ruang-emergen homogen tak menyembunyikan sektor-terlokalisasi); celah [1,44,2] ditemukan; mode terisolasi lolos 3 uji: non-radiatif (~4×10⁻²⁹ vs ~83) …
  <br>⤷ `figur/darkmatter_geometric.png`
- **[GUGUR]** [PSI-SIG_U-GayaDriston-vs-Keterjeratan.md](docs/PSI-SIG_U-GayaDriston-vs-Keterjeratan.md) · 16 Jul — U-Gaya-Driston vs Keterjeratan — apakah "interaksi = keterjeratan"? (menutup benang §Bell)
  <br>↳ Di rezim-bersih (r≥5): E_int<0 (tarik), meluruh |E_int|~r^-5,6 (R²-loglog 0,92); sementara I(A:B)=0 persis (r≥6). Dua besaran terpisah sempurna.
  <br>⤷ `figur/gaya_vs_entangle.png` · `data/gaya_ent_verdict.json`, `data/gaya_ent_sweep.json`
- **[GUGUR]** [PSI-SIG_U-CMB-GelombangLatar.md](docs/PSI-SIG_U-CMB-GelombangLatar.md) · 16 Jul — U-CMB — apakah Teori Idris menjelaskan sisa-gelombang-latar (CMB)?
  <br>↳ Pola n_s≈d; 4D memberi n_s≈2,900, jauh dari n_s=0,965 Planck — spektrum biru-condong, bukan skala-invarian.
  <br>⤷ `figur/cmb_ti.png` · `data/cmb_ps.json`
- **[CAMPURAN]** [PSI-SIG_U-CMB-Penuh.md](docs/PSI-SIG_U-CMB-Penuh.md) · 16 Jul — U-CMB penuh — spektrum-fluktuasi primordial via pembekuan-horizon
  <br>↳ n_s meluncur dari 2,906 (statik, biru) menjadi 1,0000 (beku-horizon, w=−1); relasi n_s=5−d_s memberi 0,9650 vs CMB 0,9649, tapi ber-syarat ambiguitas-volume
  <br>⤷ `figur/cmb_full.png` · `data/cmb_full.json`
- **[LOLOS]** [PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan.md](docs/PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan.md) · 16 Jul — U-CMB Tier-3 — resep-pembekuan DITURUNKAN dari dinamika-graf (bukan diimpor)
  <br>↳ Spektrum datar-eksak, sebaran-relatif 1,3×10⁻¹³; H ekstrak=1,00011 vs input 1,000 (cocok 0,01%); validasi vs de Sitter-eksak galat 0,022%; w=-0,988→0,9633 integrasi vs 0,9640 …
  <br>⤷ `figur/cmb_tier3.png` · `data/cmb_tier3.json`
- **[LOLOS]** [PSI-SIG_U-CMB-Tier2-VolumeSpektral.md](docs/PSI-SIG_U-CMB-Tier2-VolumeSpektral.md) · 16 Jul — U-CMB Tier-2 — mengapa volume-fluktuasi = volume-SPEKTRAL (resolusi utang-tilt)
  <br>↳ U-FSS memberi d_s=4,035>4, tanda benar; Sierpinski terukur d_s=1,234 (eksak 1,365), d_H=1,510 (eksak 1,585), d_w=2,337 (eksak 2,322), relasi Einstein terkonfirmasi
  <br>⤷ `figur/cmb_tilt_resolusi.png` · `data/cmb_diffusion.json`
- **[CAMPURAN]** [PSI-SIG_Bariogenesis_dari_SIG.md](docs/PSI-SIG_Bariogenesis_dari_SIG.md) · 23 Jul — Bariogenesis dari SIG — tiga syarat-Sakharov dari struktur-teori
  <br>↳ Ketiga syarat nyala: η_B=+5,09×10⁻⁴; mematikan CP, B-violation, atau non-ekuilibrium masing-masing memberi η_B=0,0000 eksak; nilai sejati ≈6×10⁻¹⁰ belum diturunkan
- **[LOLOS]** [PSI-SIG_ProblemHorizon_dari_SIG.md](docs/PSI-SIG_ProblemHorizon_dari_SIG.md) · 25 Jul — Problem-Horizon dari SIG — keseragaman-CMB tanpa inflaton
  <br>↳ Antipodal (8× d_hor): C_SIG=0,061, C_tambalan≈0. Floor = a0²/Σaℓ², R²=0,99; a0=0 → floor=0,001≈0
- **[CAMPURAN]** [PSI-SIG_RasioTensor_dari_SIG.md](docs/PSI-SIG_RasioTensor_dari_SIG.md) · 25 Jul — Rasio-Tensor $r$ dari SIG — gelombang-gravitasi purba dan penekanan-emergen
  <br>↳ r=2 ditolak-tegas (observasi r<0,036); penekanan-emergen r=2/b menjelaskan r kecil otomatis, butuh b>56 node/sel; n_t=-𝔻=-0,035 dugaan-terarah
- **[RANCANGAN]** [PSI-SIG_Usulan_Tiga_Jangkar.md](docs/PSI-SIG_Usulan_Tiga_Jangkar.md) · 25 Jul — Usulan Tiga Jangkar Teori Idris — dari mekanisme menuju prediksi-numerik
  <br>↳ Mengusulkan satu jangkar primer dan dua jangkar sektoral untuk uji-silang falsifikasi teori
- **[LOLOS]** [PSI-SIG_RantaiEta_Tertutup.md](docs/PSI-SIG_RantaiEta_Tertutup.md) · 25 Jul — Rantai-$\eta_B$ Tertutup — langkah-(2) Protokol-Jangkar
  <br>↳ η_B(M) memotong 6,1×10⁻¹⁰ di M_req=1,85×10¹⁰ GeV, di dalam jendela-leptogenesis-sah (5×10⁸–10¹² GeV); ε(M_req)=1,8×10⁻⁶.
- **[CAMPURAN]** [PSI-SIG_Analisis_JangkarLanjut_CrossCheck.md](docs/PSI-SIG_Analisis_JangkarLanjut_CrossCheck.md) · 25 Jul — Analisis Jangkar-Lanjut & Cross-Check Menyeluruh Teori Idris
  <br>↳ Ditemukan kandidat Jangkar-D (ΔR=1,8, Λ–ν); skala SM tergugus di R=14–45; n_s cocok 0,0σ; w cocok 0,4σ; tak-ada tegangan-internal-baru

### 2.13 Kajian pustaka dan dosir bidang

*Penilaian buku dan makalah luar (vonis membantu/tidak), dan dosir fondasi per bidang.*

- **[KAJIAN]** [PSI-SIG_Analisis_BukuKripto_Z2Gauge.md](docs/PSI-SIG_Analisis_BukuKripto_Z2Gauge.md) · 15 Jul — Analisis MAIN.pdf (buku-kripto "Idris") — gem Z₂-gauge untuk batu-2 #6
  <br>↳ Coboundary: isospektral eksak (‖Δspec‖=0); frustrasi dua-vorteks: ‖Δspec‖∞=0,227, λmin bergeser -4,000→-3,984; switching acak: ‖Δspec‖=1,6×10⁻¹⁴ (gauge-invariant); buku over-claim …
  <br>⤷ `figur/z2_gauge.png` · `data/z2gauge.json`
- **[KAJIAN]** [PSI-SIG_Temuan_ALAFF.md](docs/PSI-SIG_Temuan_ALAFF.md) · 19 Jul — Temuan dari *Advanced Linear Algebra: Foundations to Frontiers* (ALAFF) bagi Teori Idris
  <br>↳ Cincin-C8 dan torus-4×4: eigen [0,000, 2,000]; K5: [0,000, 1,250]; PSD 5.000 vektor-acak: x⊤Lx/‖x‖² ≥0,264 (reguler), ≥0,376 (torus); λmin sejati ~10⁻¹⁶
- **[KAJIAN]** [PSI-SIG_Temuan_AbstractAlgebra.md](docs/PSI-SIG_Temuan_AbstractAlgebra.md) · 19 Jul — Temuan dari *Abstract Algebra: Theory and Applications* (Judson) bagi Teori Idris
  <br>↳ Rumus Burnside q=2 menghasilkan 4156, sama persis dengan brute-force enumerasi 2^16=65536 → 4156 kelas; orbit-stabilizer 16=16×1 terbukti transitif.
- **[KAJIAN]** [dosir-fisika-teoritis.md](docs/dosir-fisika-teoritis.md) · 26 Jul ✍ — Dosir Fisika Teoretis & Eksperimental: Fondasi hingga Frontier
  <br>↳ Dokumen memetakan bidang fisika dan menilai relevansinya terhadap PSI; belum ada konsensus quantum gravity, pesaing terdekat (Partanen-Tulkki 2025) sudah peer-review namun belum …
  <br>⤷ `docs/dosir-teori-graf.md`, `docs/dosir-teori-informasi.md`, `docs/dosir-aljabar-linear.md`
- **[KAJIAN]** [dosir-teori-graf.md](docs/dosir-teori-graf.md) · 26 Jul ✍ — Dosir Teori Graf: Fondasi hingga Frontier
  <br>↳ Spektrum graf dan heat kernel dinilai paling matang (dipakai tifpy v1.2); graphon theory dan causal set dinilai utang riset mendesak; tensor network/ER=EPR belum tergarap
- **[KAJIAN]** [dosir-aljabar-linear.md](docs/dosir-aljabar-linear.md) · 26 Jul ✍ — Dosir Aljabar Linear: Fondasi hingga Frontier
  <br>↳ Substrat ℂ⊗ℍ ≅ M₂(ℂ) dinilai berpijak di jantung aljabar pembagian (§16-19); aljabar Pauli/Clifford dan teori representasi grup belum dipakai eksplisit menurunkan spin/gauge …
  <br>⤷ `docs/dosir-teori-graf.md`
- **[KAJIAN]** [dosir-teori-informasi.md](docs/dosir-teori-informasi.md) · 26 Jul ✍ — Dosir Teori Informasi: Fondasi hingga Frontier
  <br>↳ Dosir memetakan 34 topik teori informasi terhadap klaim inti PSI; catatan jujur menandai utang terbuka: argumen pembeda terhadap Wheeler/holografi belum dirumuskan, benchmark …
  <br>⤷ `docs/dosir-teori-graf.md`, `docs/dosir-aljabar-linear.md`
- **[KAJIAN]** [PSI-SIG_Zhao_LandasanRigor.md](docs/PSI-SIG_Zhao_LandasanRigor.md) · 27 Jul — Analisis Buku Zhao — *Graph Theory and Additive Combinatorics* (MIT)
  <br>↳ Alon–Boppana saturasi (rasio 0,992 acak); Cheeger monoton (κ:0,0001→0,125→0,344, h:0,033→1,33→2,17); Cayley=Fourier eksak (galat 3×10⁻¹⁴); graphon rezim-salah (density …
  <br>⤷ `figur/zhao_analysis.png`
- **[KAJIAN]** [PSI-SIG_Macaulay2_LandasanHomologis.md](docs/PSI-SIG_Macaulay2_LandasanHomologis.md) · 27 Jul — Analisis Buku Macaulay2 — *Computations in Algebraic Geometry with Macaulay 2
  <br>↳ Λ genap(ℂ5)=1+10+5=16=spinor-SO(10) terverifikasi; f-vektor oktahedron (6,12,8) χ=2, ∂Δ4 (5,10,10,5) χ=0; buku mengokohkan (tak-memperluas) fermion-Λ\*, nilai tertipis dari ketiga …
  <br>⤷ `figur/macaulay_analysis.png`
- **[KAJIAN]** [PSI-SIG_Hitchman_KosmikTopologi.md](docs/PSI-SIG_Hitchman_KosmikTopologi.md) · 27 Jul — Analisis Buku Hitchman — *Geometry with an Introduction to Cosmic Topology
  <br>↳ Tiga jembatan terverifikasi: PSH-spike 13,5/14,1/17,0 cocok panjang-Clifford a=10,b=14,diagonal 17,2; Gauss-Bonnet oktan kA=π/2; Friedmann Ω_M=0,28, Ω_Λ=0,72, Ω_k≈0; r_inj>24 Gpc …
  <br>⤷ `figur/hitchman_analysis.png`
- **[KAJIAN]** [PSI-SIG_Watrous_TQI_LandasanKuantum.md](docs/PSI-SIG_Watrous_TQI_LandasanKuantum.md) · 27 Jul — Analisis Buku Watrous — *The Theory of Quantum Information* (+ catatan duplikat cgt-2)
  <br>↳ SSA: 2000/2000 keadaan-acak-3-qubit lulus (0 langgar); Tsirelson S=2√2=2,828427 eksak; effective-rank d=4:2,52, d=8:4,83 cocok definisi-Driston
  <br>⤷ `figur/tqi_analysis.png` · `docs/PSI-SIG_Guichard_AturanKausal.md`
- **[KAJIAN]** [PSI-SIG_Herstein_LandasanAljabar.md](docs/PSI-SIG_Herstein_LandasanAljabar.md) · 27 Jul — Analisis Buku Herstein — *Abstract Algebra* (3rd ed.)
  <br>↳ GF(4)\*=ℤ₃ terverifikasi mendukung struktur Koide, tapi Herstein⊂Judson (tanpa Burnside Counting) — nilai-tertipis bersama Macaulay2
  <br>⤷ `figur/herstein_analysis.png` · `docs/PSI-SIG_Temuan_AbstractAlgebra.md`
- **[KAJIAN]** [PSI-SIG_Analisis_Farmer_DimInfo.md](docs/PSI-SIG_Analisis_Farmer_DimInfo.md) · 28 Jul — Farmer (1982) *Information Dimension* — Relevansi untuk Serangan Utang Penggaris-Bawaan
  <br>↳ Vonis YA: D_I sebagai slope intensif berbasis-resolusi menjawab kegagalan r_AB ekstensif (r_AB~N^0,47, γ0~N^-0,08, drift −28%); bukan dukungan-fisika-langsung, hanya rujukan-alat
- **[KAJIAN]** [PSI-SIG_Analisis_Khumalo_TIDAK.md](docs/PSI-SIG_Analisis_Khumalo_TIDAK.md) · 28 Jul — Khumalo (2015) *Information Theory and Dimensions: Enhancing Quantum Mechanics* — Vonis: TIDAK Membantu
  <br>↳ f sepenuhnya tak-ditentukan, nol-kemunculan 'resolution' dan 'entropy', klaim non-fisis tanpa formalisme/uji; vonis: TIDAK membantu
- **[KAJIAN]** [PSI-SIG_Analisis_AraizaLeditzky_QIT.md](docs/PSI-SIG_Analisis_AraizaLeditzky_QIT.md) · 28 Jul — Araiza & Leditzky (2022) *Basics of Finite-Dimensional Quantum Information Theory* — Vonis: Jembatan-Sempit
  <br>↳ Vonis: JEMBATAN-SEMPIT. Materi tumpang-tindih dengan Watrous dan berhenti sebelum entropi; tak menyentuh utang-penggaris-intensif. Nilai-unik: SDP sebagai alat-optimasi-terkendas …
- **[KAJIAN]** [PSI-SIG_Analisis_ErdosHararyTutte_DimGraf.md](docs/PSI-SIG_Analisis_ErdosHararyTutte_DimGraf.md) · 28 Jul — Erdős–Harary–Tutte (1965) *On the Dimension of a Graph* — Vonis: Diagnostik-Sekunder
  <br>↳ Dinilai berguna hanya sebagai diagnostik-sekunder (uji YA/TIDAK), bukan penggaris-utama; empat batas-jujur: integer-kasar, tanpa-algoritma (NP-hard), metrik-kaku bukan-spektral …
- **[KAJIAN]** [PSI-SIG_Analisis_MattioloFlow_TIDAK.md](docs/PSI-SIG_Analisis_MattioloFlow_TIDAK.md) · 28 Jul — Mattiolo–Mazzuoccolo–Rajník–Tabarelli (2026) *Geometric Description of d-Dimensional Flows of a Graph* — Vonis: TIDAK Membantu
  <br>↳ Vonis TIDAK: 'dimensi' dan 'graf' hanya tumpang-tindih istilah (homonim); grep seluruh 9-halaman menemukan nol kemunculan resolusi, skala, spektral, kausal, entropi, emergent …
- **[KAJIAN]** [PSI-SIG_Analisis_NowotnyRequardt_DimGraf.md](docs/PSI-SIG_Analisis_NowotnyRequardt_DimGraf.md) · 28 Jul — Nowotny–Requardt (1997) *Dimension Theory of Graphs and Networks* — Vonis: MEMBANTU-KUAT (nilai-tertinggi sesi-ini)
  <br>↳ Def 3.6 definisikan D_S intensif; Lemma 3.8: D_S tak-tergantung simpul-awal; Lemma 3.10: D_S stabil di-bawah perubahan-lokal; kesimpulan hal-7: transisi-fase-dimensi menuntut …
- **[KAJIAN]** [PSI-SIG_Analisis_PartitionDim_TIDAK.md](docs/PSI-SIG_Analisis_PartitionDim_TIDAK.md) · 28 Jul — Chartrand–Salehi–Zhang (2000) *The Partition Dimension of a Graph* — Vonis: TIDAK Membantu
  <br>↳ Vonis TIDAK Membantu; pd(Kn)=n dan graf ber-pd=n-1 bersifat EKSTENSIF, kontras dim(Qn)=2 yang jenuh di EHT; nol kemunculan konsep penggaris-intensif dalam 10 halaman.
- **[KAJIAN]** [PSI-SIG_Analisis_HarrisCombinatorics_KotakAlat.md](docs/PSI-SIG_Analisis_HarrisCombinatorics_KotakAlat.md) · 28 Jul — Harris–Hirst–Mossinghoff (2008) *Combinatorics and Graph Theory* (2nd ed.) — Vonis: Kotak-Alat Formal
  <br>↳ Vonis: kotak-alat formal, bukan dukungan-fisika/ToE; semua alat-formal sudah-dimiliki, nol-alat-baru; 'dimension' (4 hal) semua homonim, 'physics' (2 hal) insidental
- **[KAJIAN]** [PSI-SIG_Triase_5PDF_Graf.md](docs/PSI-SIG_Triase_5PDF_Graf.md) · 28 Jul — Triase 5-PDF-Graf — 4 Homonim Metric-Dimension + 1 Alat-Sejati (Bollobás)
  <br>↳ Empat makalah metric-dimension divonis homonim/tidak-membantu; Bollobás Modern Graph Theory berguna: spektral 201, random-walk 223, kausal/fisika 17 kemunculan, fondasi …

### 2.14 Proyek sampingan dan terapan

*X-Propulsion, insight teknologi, dan masalah ML. Di luar inti uji PSI/SIG.*

- **[KAJIAN]** [PSI-SIG_Insight_Teknologi_Praktis.md](docs/PSI-SIG_Insight_Teknologi_Praktis.md) · 17 Jul — Insight Teknologi Praktis dari Teori Idris (PSI/SIG)
  <br>↳ Lima metode (dimensi-spektral, diagnostik aliran-dimensi, PentMeshInt dengan 4,27 juta pentachora dan ~3,7× lebih-sedikit RAM, entropi-von-Neumann graf, klasifikasi GHZ/W/Dicke) …
- **[TERKONFIRMASI]** [PSI-SIG_Riset_MasalahML_TeoriIdris.md](docs/PSI-SIG_Riset_MasalahML_TeoriIdris.md) · 17 Jul — Masalah ML/AI Terkini yang Dapat Diatasi Teknologi-Terapan Teori Idris
  <br>↳ Dimensi-efektif meluruh 63,3→2,66; identitas exp S(ρ)=effective-rank(σ²) hingga selisih 5,8×10⁻¹³; korelasi λ₂ dengan laju-kolaps +0,87
  <br>⤷ `figur/ml_idris_diagnostic.png`
- **[TERKONFIRMASI]** [fondasi_x_propulsion.md](docs/fondasi_x_propulsion.md) · 1 Agu — PROYEK X-PROPULSION — FASE 0: FONDASI
  <br>↳ Identitas F=P/c eksak (SymPy=0); pada T∈{300, 3, 1} K, P=1 MW, F=3.335641e-03 N identik di ketiga suhu, selisih relatif < 1e-12.
  <br>⤷ `data/batas_fondasi.csv` · `kode/verif_fondasi.py`
- **[CAMPURAN]** [jalur_spekulatif_x_propulsion.md](docs/jalur_spekulatif_x_propulsion.md) · 1 Agu — PROYEK X-PROPULSION — FASE 1: JALUR SPEKULATIF
  <br>↳ Blok A: F/P=1,325537×10⁻²² N/W=3,97×10⁻¹⁴×1/c, kalah 14 orde dari roket foton, gagal F3. Blok B: keuntungan propulsif nol (Proposisi B.2), no-free-lunch terbukti
  <br>⤷ `kode/verif_spekulatif.py` · `docs/fondasi_x_propulsion.md`
- **[CAMPURAN]** [jalur_konservatif_x_propulsion.md](docs/jalur_konservatif_x_propulsion.md) · 1 Agu — PROYEK X-PROPULSION — FASE 1: JALUR KONSERVATIF
  <br>↳ L1 lolos semua uji-jatuh; mesin identik-trivial dengan roket foton. T2–T4 lolos semua titik-gagal F1–F6; demon-CMB menang hanya bila T_d < 5,196 T_rad, tapi nihil-praktis (1,4e−14 …
  <br>⤷ `kode/verif_konservatif.py`
- **[NASKAH]** [naskah_x_propulsion.md](docs/naskah_x_propulsion.md) · 1 Agu — X-PROPULSION: Propulsi Wahana Antariksa lewat Manipulasi Informasi — Batas, Mekanisme, dan Satu Kandidat yang Bertahan
  <br>↳ F_maks = P/c terbukti tak terlampaui (Teorema 1); buang-Landauer memberi thrust gratis 2.223761×10⁻³ N per MW; demon Maxwell plafon u/3 = 1.390579×10⁻¹⁴ N/m² nihil-praktis; MGE …
  <br>⤷ `data/hasil_spekulatif.csv`, `data/vonis_titik_gagal.csv`, `data/hasil_konservatif.csv`, `data/perbandingan_propulsi_x.csv`, `data/batas_fondasi.csv` · `kode/verif_fondasi.py`, `kode/verif_x_propulsion.py`, `kode/verif_spekulatif.py`, `kode/verif_konservatif.py` · `docs/jalur_konservatif_x_propulsion.md`, `docs/jalur_spekulatif_x_propulsion.md`, `docs/fondasi_x_propulsion.md`
- **[GUGUR]** [piagam_X-Propulsion.md](docs/piagam_X-Propulsion.md) · 31 Okt — PIAGAM PROYEK — X-Propulsion
  <br>↳ Saringan syarat perlu: pada T=3 tahun a_min=0,0597 mm/s², α perlu foton=1,791e+04 W/kg; dengan α=1000 W/kg (murah hati) kekurangan tetap 18× — GUGUR-F3
  <br>⤷ `data/saringan_fase0_X-Propulsion.csv` · `docs/naskah_x_propulsion.md`

## 3. Daftar uji ber-pra-registrasi

Pra-registrasi dibekukan sebelum data pertama dihitung (yang pertama 30 Juli 2026). Kolom *dokumen* adalah dokumen yang merujuk berkas prereg itu; statusnya adalah label dokumen tersebut. Bukti manual dicocokkan lewat kode uji.

| kode | pra-registrasi | dibekukan | bukti manual | dokumen hasil (status) | data dan figur hasil |
|---|---|---|---|---|---|
| `AK4` | [prereg_AK4.json](data/prereg_AK4.json) | 2026-07-31 | — | [PSI-SIG_AK4_SignatureLorentzian.md](docs/PSI-SIG_AK4_SignatureLorentzian.md) (LOLOS) | [AK4_signature_vonis.png](figur/AK4_signature_vonis.png) |
| `B1prime` | [prereg_B1prime.json](data/prereg_B1prime.json) | 2026-07-31 | [B1prime_bukti.md](docs/B1prime_bukti.md) | [PSI-SIG_B1prime_NonKomutativitas.md](docs/PSI-SIG_B1prime_NonKomutativitas.md) (CAMPURAN) | [B1prime_vonis.png](figur/B1prime_vonis.png) |
| `B2_heisenberg` | [prereg_B2_heisenberg.json](data/prereg_B2_heisenberg.json) | 2026-07-31 | [B2_bukti.md](docs/B2_bukti.md) | [PSI-SIG_B2_Heisenberg.md](docs/PSI-SIG_B2_Heisenberg.md) (LOLOS) | [B2_heisenberg.png](figur/B2_heisenberg.png) |
| `BocorKiralitas_K4_2026-12-17` | [prereg_BocorKiralitas_K4_2026-12-17.json](data/prereg_BocorKiralitas_K4_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) (CAMPURAN) | [adendum1_BocorKiralitas_K4_2026-12-17.json](data/adendum1_BocorKiralitas_K4_2026-12-17.json), [adendum2_BocorKiralitas_K4_2026-12-17.json](data/adendum2_BocorKiralitas_K4_2026-12-17.json), [BocorKiralitas_baris.json](data/BocorKiralitas_baris.json), [BocorKiralitas_hasil.json](data/BocorKiralitas_hasil.json) |
| `CLIF` | [prereg_CLIF.json](data/prereg_CLIF.json) | 2026-07-31 | [CLIF_bukti.md](docs/CLIF_bukti.md) | [PSI-SIG_CLIF_SignatureAljabar.md](docs/PSI-SIG_CLIF_SignatureAljabar.md) (LOLOS) | [CLIF_vonis.png](figur/CLIF_vonis.png) |
| `CP_D2_tahap1_2026-12-19` | [prereg_CP_D2_tahap1_2026-12-19.json](data/prereg_CP_D2_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiCP_D2_2026-12-19.md](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) (GUGUR) | [CP_D2_hasil.json](data/CP_D2_hasil.json) |
| `CP_D2_tahap1v2_2026-12-19` | [prereg_CP_D2_tahap1v2_2026-12-19.json](data/prereg_CP_D2_tahap1v2_2026-12-19.json) | — | — | [PSI-SIG_UjiCP_D2_2026-12-19.md](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) (GUGUR) | [CP_D2_hasil.json](data/CP_D2_hasil.json) |
| `CP_D2_tahap2_2026-12-19` | [prereg_CP_D2_tahap2_2026-12-19.json](data/prereg_CP_D2_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiCP_D2_2026-12-19.md](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) (GUGUR) | [CP_D2_hasil.json](data/CP_D2_hasil.json) |
| `D2_satuKerucut_2026-12-17` | [prereg_D2_satuKerucut_2026-12-17.json](data/prereg_D2_satuKerucut_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) (LOLOS) | [D2_hasil.json](data/D2_hasil.json) |
| `D2diskret_SzegedyHodge_2026-12-17` | [prereg_D2diskret_SzegedyHodge_2026-12-17.json](data/prereg_D2diskret_SzegedyHodge_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) (LOLOS) | [D2diskret_R1R4.json](data/D2diskret_R1R4.json), [D2diskret_R6.json](data/D2diskret_R6.json) |
| `DEG1` | [prereg_DEG1.json](data/prereg_DEG1.json) | 2026-07-31 | [DEG1_bukti.md](docs/DEG1_bukti.md) | [PSI-SIG_DEG1_DerajatTerbatas.md](docs/PSI-SIG_DEG1_DerajatTerbatas.md) (CAMPURAN) | [DEG1_vonis.png](figur/DEG1_vonis.png) |
| `DK1_dimkausal` | [prereg_DK1_dimkausal.json](data/prereg_DK1_dimkausal.json) | 2026-07-31 | — | [PSI-SIG_DK1_DimensiKausal.md](docs/PSI-SIG_DK1_DimensiKausal.md) (GUGUR) | [DK1_bercabang_vonis.png](figur/DK1_bercabang_vonis.png) |
| `DindingDomain_K4_tahap1_2026-12-19` | [prereg_DindingDomain_K4_tahap1_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) (CAMPURAN) | [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) |
| `DindingDomain_K4_tahap1v2_2026-12-19` | [prereg_DindingDomain_K4_tahap1v2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) (CAMPURAN) | [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) |
| `DindingDomain_K4_tahap1v3_2026-12-19` | [prereg_DindingDomain_K4_tahap1v3_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v3_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) (CAMPURAN) | [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) |
| `DindingDomain_K4_tahap1v4_2026-12-19` | [prereg_DindingDomain_K4_tahap1v4_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v4_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) (CAMPURAN) | [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) |
| `DindingDomain_K4_tahap2_2026-12-19` | [prereg_DindingDomain_K4_tahap2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiDindingDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) (CAMPURAN) | [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) |
| `EMG1` | [prereg_EMG1.json](data/prereg_EMG1.json) | 2026-07-31 | [EMG1_bukti.md](docs/EMG1_bukti.md) | [PSI-SIG_EMG1_DimensiEmergen.md](docs/PSI-SIG_EMG1_DimensiEmergen.md) (GUGUR) | [EMG1_vonis.png](figur/EMG1_vonis.png) |
| `EntropiVakum_K4_2026-12-17` | [prereg_EntropiVakum_K4_2026-12-17.json](data/prereg_EntropiVakum_K4_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md](docs/PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md) (SEBAGIAN) | [EntropiVakum_hasil.json](data/EntropiVakum_hasil.json) |
| `EtaKoplingKuat_K4_tahap1_2026-12-19` | [prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) (CAMPURAN) | [EtaKoplingKuat_K4_hasil.json](data/EtaKoplingKuat_K4_hasil.json), [EtaKoplingKuat_gerbang.json](data/EtaKoplingKuat_gerbang.json) |
| `EtaKoplingKuat_K4_tahap1v2_2026-12-19` | [prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) (CAMPURAN) | [EtaKoplingKuat_K4_hasil.json](data/EtaKoplingKuat_K4_hasil.json), [EtaKoplingKuat_gerbang.json](data/EtaKoplingKuat_gerbang.json) |
| `EtaKoplingKuat_K4_tahap2_2026-12-19` | [prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) (CAMPURAN) | [EtaKoplingKuat_K4_hasil.json](data/EtaKoplingKuat_K4_hasil.json), [EtaKoplingKuat_gerbang.json](data/EtaKoplingKuat_gerbang.json) |
| `FotonTautan_K4_tahap1_2026-12-19` | [prereg_FotonTautan_K4_tahap1_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiFotonTautan_K4_2026-12-19.md](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) (LOLOS) | [FotonTautan_K4_hasil.json](data/FotonTautan_K4_hasil.json) |
| `FotonTautan_K4_tahap1v2_2026-12-19` | [prereg_FotonTautan_K4_tahap1v2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1v2_2026-12-19.json) | — | — | [PSI-SIG_UjiFotonTautan_K4_2026-12-19.md](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) (LOLOS) | [FotonTautan_K4_hasil.json](data/FotonTautan_K4_hasil.json) |
| `FotonTautan_K4_tahap2_2026-12-19` | [prereg_FotonTautan_K4_tahap2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiFotonTautan_K4_2026-12-19.md](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) (LOLOS) | [FotonTautan_K4_hasil.json](data/FotonTautan_K4_hasil.json) |
| `FrontLR_D2_tahap1_2026-12-19` | [prereg_FrontLR_D2_tahap1_2026-12-19.json](data/prereg_FrontLR_D2_tahap1_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiFrontLR_D2_2026-12-19.md](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) (LOLOS) | [FrontLR_D2_hasil.json](data/FrontLR_D2_hasil.json) |
| `FrontLR_D2_tahap1v2_2026-12-19` | [prereg_FrontLR_D2_tahap1v2_2026-12-19.json](data/prereg_FrontLR_D2_tahap1v2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiFrontLR_D2_2026-12-19.md](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) (LOLOS) | [FrontLR_D2_hasil.json](data/FrontLR_D2_hasil.json) |
| `FrontLR_D2_tahap2_2026-12-19` | [prereg_FrontLR_D2_tahap2_2026-12-19.json](data/prereg_FrontLR_D2_tahap2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiFrontLR_D2_2026-12-19.md](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) (LOLOS) | [FrontLR_D2_hasil.json](data/FrontLR_D2_hasil.json) |
| `HRW_v3_D2diskret_2026-12-17` | [prereg_HRW_v3_D2diskret_2026-12-17.json](data/prereg_HRW_v3_D2diskret_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md](docs/PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md) (SEBAGIAN) | [HRW_v3_hasil.json](data/HRW_v3_hasil.json) |
| `HRW_v4_D2_kotakBesar_2026-12-17` | [prereg_HRW_v4_D2_kotakBesar_2026-12-17.json](data/prereg_HRW_v4_D2_kotakBesar_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md](docs/PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md) (SEBAGIAN) | [HRW_v4_hasil.json](data/HRW_v4_hasil.json) |
| `HUB1` | [prereg_HUB1.json](data/prereg_HUB1.json) | 2026-07-31 | — | [PSI-SIG_HUB1_TigaSyarat.md](docs/PSI-SIG_HUB1_TigaSyarat.md) (SEBAGIAN) | [HUB1_vonis.png](figur/HUB1_vonis.png) |
| `IsiIR_V1_K4_2026-12-17` | [prereg_IsiIR_V1_K4_2026-12-17.json](data/prereg_IsiIR_V1_K4_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md](docs/PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md) (LOLOS) | [IsiIR_hasil.json](data/IsiIR_hasil.json) |
| `KAP` | [prereg_KAP.json](data/prereg_KAP.json) | 2026-08-01 | — | *(tak dirujuk dokumen mana pun)* | — |
| `KJ1` | [prereg_KJ1.json](data/prereg_KJ1.json) | 2026-11-19 | — | [PSI-SIG_ArsitekturDuaPanah_KJ1.md](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) (GUGUR) | [KJ1_vonis.png](figur/KJ1_vonis.png), [KJ1_kalibrasi.json](data/KJ1_kalibrasi.json), [KJ1_hasil.json](data/KJ1_hasil.json) |
| `KMR1` | [prereg_KMR1.json](data/prereg_KMR1.json) | 2026-10-31 | [KMR1_bukti.md](docs/KMR1_bukti.md) | [PSI-SIG_KMR1_MemoriKemiringan.md](docs/PSI-SIG_KMR1_MemoriKemiringan.md) (CAMPURAN) | [KMR1_vonis.png](figur/KMR1_vonis.png), [KMR1_tambahan.json](data/KMR1_tambahan.json), [KMR1_mentah.json](data/KMR1_mentah.json), [KMR1_hasil.json](data/KMR1_hasil.json) |
| `KOV` | [prereg_KOV.json](data/prereg_KOV.json) | 2026-07-31 | [KOV_bukti.md](docs/KOV_bukti.md) | [PSI-SIG_KOV_KovarianSejati.md](docs/PSI-SIG_KOV_KovarianSejati.md) (CAMPURAN) | [KOV_vonis.png](figur/KOV_vonis.png) |
| `KP1` | [prereg_KP1.json](data/prereg_KP1.json) | 2026-10-27 | [KP1_bukti.md](docs/KP1_bukti.md) | [PSI-SIG_KP1_KelengkunganPlaket.md](docs/PSI-SIG_KP1_KelengkunganPlaket.md) (CAMPURAN) | [KP1_vonis.png](figur/KP1_vonis.png), [KP1_hasil.json](data/KP1_hasil.json) |
| `KamusPlanck_D2_2026-12-17` | [prereg_KamusPlanck_D2_2026-12-17.json](data/prereg_KamusPlanck_D2_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md) (LOLOS) | [KamusPlanck_hasil.json](data/KamusPlanck_hasil.json) |
| `KoplingKb_K4_2026-12-17` | [prereg_KoplingKb_K4_2026-12-17.json](data/prereg_KoplingKb_K4_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiKoplingKb_K4_2026-12-17.md](docs/PSI-SIG_UjiKoplingKb_K4_2026-12-17.md) (LOLOS) | [KoplingKb_hasil.json](data/KoplingKb_hasil.json) |
| `KoplingKuat_K4_tahap1_2026-12-18` | [prereg_KoplingKuat_K4_tahap1_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1_2026-12-18.json) | 2026-12-17 | — | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) (CAMPURAN) | [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json), [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json), [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json), [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json), [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json) |
| `KoplingKuat_K4_tahap1v2_2026-12-18` | [prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json) | 2026-12-17 | — | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) (CAMPURAN) | [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json), [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json), [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json), [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json), [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json) |
| `KoplingKuat_K4_tahap1v3_2026-12-18` | [prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json) | 2026-12-17 | — | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) (CAMPURAN) | [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json), [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json), [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json), [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json), [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json) |
| `KoplingKuat_K4_tahap2_2026-12-18` | [prereg_KoplingKuat_K4_tahap2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap2_2026-12-18.json) | 2026-12-17 | — | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) (CAMPURAN) | [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json), [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json), [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json), [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json), [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json) |
| `L1_fotonSiklus_2026-12-17` | [prereg_L1_fotonSiklus_2026-12-17.json](data/prereg_L1_fotonSiklus_2026-12-17.json) | 2026-12-16 | — | [PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md](docs/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md) (LOLOS) | [L1_hasil.json](data/L1_hasil.json) |
| `L1b_anisotropiFoton_2026-12-17` | [prereg_L1b_anisotropiFoton_2026-12-17.json](data/prereg_L1b_anisotropiFoton_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md](docs/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md) (LOLOS) | [L1b_hasil.json](data/L1b_hasil.json) |
| `L1c_bukti_pemisah_a4_2026-12-17` | [prereg_L1c_bukti_pemisah_a4_2026-12-17.json](data/prereg_L1c_bukti_pemisah_a4_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md) (LOLOS) | — |
| `LIV_K4` | [prereg_LIV_K4.json](data/prereg_LIV_K4.json) | 2026-12-02 | — | [PSI-SIG_LIV_K4_Ramalan.md](docs/PSI-SIG_LIV_K4_Ramalan.md) (RANCANGAN) | [LIV_K4.png](figur/LIV_K4.png), [LIV_K4_hasil.json](data/LIV_K4_hasil.json) |
| `LatarFoton_K4_tahap1_2026-12-19` | [prereg_LatarFoton_K4_tahap1_2026-12-19.json](data/prereg_LatarFoton_K4_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiLatarFoton_K4_2026-12-19.md](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) (GUGUR) | [LatarFoton_K4_hasil.json](data/LatarFoton_K4_hasil.json), [gerbang_LatarFoton.json](data/gerbang_LatarFoton.json) |
| `LatarFoton_K4_tahap2_2026-12-19` | [prereg_LatarFoton_K4_tahap2_2026-12-19.json](data/prereg_LatarFoton_K4_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiLatarFoton_K4_2026-12-19.md](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) (GUGUR) | [LatarFoton_K4_hasil.json](data/LatarFoton_K4_hasil.json), [gerbang_LatarFoton.json](data/gerbang_LatarFoton.json) |
| `R1_RhoMax_tahap1_2026-12-19` | [prereg_R1_RhoMax_tahap1_2026-12-19.json](data/prereg_R1_RhoMax_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) (CAMPURAN) | [R1_RhoMax_hasil.json](data/R1_RhoMax_hasil.json) |
| `R1_RhoMax_tahap2_2026-12-19` | [prereg_R1_RhoMax_tahap2_2026-12-19.json](data/prereg_R1_RhoMax_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) (CAMPURAN) | [R1_RhoMax_hasil.json](data/R1_RhoMax_hasil.json) |
| `R3A_SpektrumDispersi_tahap1_2026-12-19` | [prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) (GUGUR) | [R3A_kemiringan_spektrum.png](figur/R3A_kemiringan_spektrum.png), [R3A_hasil.json](data/R3A_hasil.json), [gerbang_R3A.json](data/gerbang_R3A.json) |
| `R3A_SpektrumDispersi_tahap2_2026-12-19` | [prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) (GUGUR) | [R3A_kemiringan_spektrum.png](figur/R3A_kemiringan_spektrum.png), [R3A_hasil.json](data/R3A_hasil.json), [gerbang_R3A.json](data/gerbang_R3A.json) |
| `RE1_reembed` | [prereg_RE1_reembed.json](data/prereg_RE1_reembed.json) | 2026-07-31 | — | [PSI-SIG_RE1_BuangReembed.md](docs/PSI-SIG_RE1_BuangReembed.md) (CAMPURAN) | [RE1_reembed_vonis.png](figur/RE1_reembed_vonis.png) |
| `RelaksasiDriston2_tahap1_2026-12-19` | [prereg_RelaksasiDriston2_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) (CAMPURAN) | [adendum1_RelaksasiDriston2_2026-12-19.json](data/adendum1_RelaksasiDriston2_2026-12-19.json), [RelaksasiDriston2_delta.csv](data/RelaksasiDriston2_delta.csv), [RelaksasiDriston2_hasil.json](data/RelaksasiDriston2_hasil.json), [RelaksasiDriston2_lema78.json](data/RelaksasiDriston2_lema78.json), [gerbang_RelaksasiDriston2.json](data/gerbang_RelaksasiDriston2.json) |
| `RelaksasiDriston2_tahap2_2026-12-19` | [prereg_RelaksasiDriston2_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) (CAMPURAN) | [adendum1_RelaksasiDriston2_2026-12-19.json](data/adendum1_RelaksasiDriston2_2026-12-19.json), [RelaksasiDriston2_delta.csv](data/RelaksasiDriston2_delta.csv), [RelaksasiDriston2_hasil.json](data/RelaksasiDriston2_hasil.json), [RelaksasiDriston2_lema78.json](data/RelaksasiDriston2_lema78.json), [gerbang_RelaksasiDriston2.json](data/gerbang_RelaksasiDriston2.json) |
| `RelaksasiDriston_tahap1_2026-12-19` | [prereg_RelaksasiDriston_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston_tahap1_2026-12-19.json) | — | — | [PSI-SIG_UjiRelaksasiDriston_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) (SEBAGIAN) | [RelaksasiDriston_delta.csv](data/RelaksasiDriston_delta.csv), [RelaksasiDriston_hasil.json](data/RelaksasiDriston_hasil.json) |
| `RelaksasiDriston_tahap2_2026-12-19` | [prereg_RelaksasiDriston_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston_tahap2_2026-12-19.json) | — | — | [PSI-SIG_UjiRelaksasiDriston_2026-12-19.md](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) (SEBAGIAN) | [RelaksasiDriston_delta.csv](data/RelaksasiDriston_delta.csv), [RelaksasiDriston_hasil.json](data/RelaksasiDriston_hasil.json) |
| `SINT` | [prereg_SINT.json](data/prereg_SINT.json) | 2026-10-27 | — | [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md) (KAJIAN) | [SINT_ujijatuh.png](figur/SINT_ujijatuh.png), [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json) |
| `SINT_T5b` | [prereg_SINT_T5b.json](data/prereg_SINT_T5b.json) | 2026-10-27 | — | [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md) (KAJIAN) | [SINT_ujijatuh.png](figur/SINT_ujijatuh.png), [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json) |
| `SINT_T5c` | [prereg_SINT_T5c.json](data/prereg_SINT_T5c.json) | 2026-10-28 | — | [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md) (KAJIAN) | [SINT_ujijatuh.png](figur/SINT_ujijatuh.png), [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json) |
| `SINT_T6` | [prereg_SINT_T6.json](data/prereg_SINT_T6.json) | 2026-10-28 | — | [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md) (KAJIAN) | [SINT_ujijatuh.png](figur/SINT_ujijatuh.png), [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json) |
| `SatuDomain_K4_tahap1_2026-12-19` | [prereg_SatuDomain_K4_tahap1_2026-12-19.json](data/prereg_SatuDomain_K4_tahap1_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiSatuDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) (SEBAGIAN) | [SatuDomain_K4_hasil.json](data/SatuDomain_K4_hasil.json) |
| `SatuDomain_K4_tahap2_2026-12-19` | [prereg_SatuDomain_K4_tahap2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiSatuDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) (SEBAGIAN) | [SatuDomain_K4_hasil.json](data/SatuDomain_K4_hasil.json) |
| `SatuDomain_K4_tahap2v2_2026-12-19` | [prereg_SatuDomain_K4_tahap2v2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2v2_2026-12-19.json) | 2026-12-18 | — | [PSI-SIG_UjiSatuDomain_K4_2026-12-19.md](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) (SEBAGIAN) | [SatuDomain_K4_hasil.json](data/SatuDomain_K4_hasil.json) |
| `T1_BS` | [prereg_T1_BS.json](data/prereg_T1_BS.json) | 2026-07-30 | — | [PSI-SIG_T1_LimitLokalKun.md](docs/PSI-SIG_T1_LimitLokalKun.md) (CAMPURAN) | — |
| `T2_atom` | [prereg_T2_atom.json](data/prereg_T2_atom.json) | 2026-07-30 | — | [PSI-SIG_T2_KetiadaanAtom.md](docs/PSI-SIG_T2_KetiadaanAtom.md) (CAMPURAN) | — |
| `T2c_dikotomi` | [prereg_T2c_dikotomi.json](data/prereg_T2c_dikotomi.json) | 2026-07-31 | [T2c_bukti.md](docs/T2c_bukti.md) | [PSI-SIG_T2c_DikotomiAutomorfisme.md](docs/PSI-SIG_T2c_DikotomiAutomorfisme.md) (CAMPURAN) | [T2c_dikotomi.png](figur/T2c_dikotomi.png) |
| `T3_kovariansi` | [prereg_T3_kovariansi.json](data/prereg_T3_kovariansi.json) | 2026-07-30 | — | [PSI-SIG_T3_LemaKovariansi.md](docs/PSI-SIG_T3_LemaKovariansi.md) (LOLOS) | [T3_UC.json](data/T3_UC.json) |
| `T4_konsentrasi` | [prereg_T4_konsentrasi.json](data/prereg_T4_konsentrasi.json) | 2026-07-30 | — | [PSI-SIG_T4_KonsentrasiDs.md](docs/PSI-SIG_T4_KonsentrasiDs.md) (CAMPURAN) | — |
| `T6_parameter_orde` | [prereg_T6_parameter_orde.json](data/prereg_T6_parameter_orde.json) | 2026-07-30 | — | [PSI-SIG_T6_ParameterOrde.md](docs/PSI-SIG_T6_ParameterOrde.md) (LOLOS) | — |
| `T8_pandeymehta` | [prereg_T8_pandeymehta.json](data/prereg_T8_pandeymehta.json) | 2026-07-30 | — | [PSI-SIG_T8_TeoremaA_PandeyMehta.md](docs/PSI-SIG_T8_TeoremaA_PandeyMehta.md) (CAMPURAN) | — |
| `TINJ_D` | [prereg_TINJ_D.json](data/prereg_TINJ_D.json) | 2026-10-27 | — | [Teori_Idris_Tinjauan_Menyeluruh.md](docs/Teori_Idris_Tinjauan_Menyeluruh.md) (NASKAH) | [TINJAUAN_ringkas.png](figur/TINJAUAN_ringkas.png), [TINJ_D_eksak.json](data/TINJ_D_eksak.json) |
| `Teorema31_ujiJatuh_2026-12-17` | [prereg_Teorema31_ujiJatuh_2026-12-17.json](data/prereg_Teorema31_ujiJatuh_2026-12-17.json) | 2026-12-17 | — | [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md) (LOLOS) | [Teorema31_ujiJatuh.json](data/Teorema31_ujiJatuh.json) |
| `UjiMassa_K4_2026-12-17` | [prereg_UjiMassa_K4_2026-12-17.json](data/prereg_UjiMassa_K4_2026-12-17.json) | — | — | [PSI-SIG_UjiMassa_K4_2026-12-17.md](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) (CAMPURAN) | [adendum1_UjiMassa_K4_2026-12-17.json](data/adendum1_UjiMassa_K4_2026-12-17.json), [UjiMassa_baris.json](data/UjiMassa_baris.json), [UjiMassa_hasil.json](data/UjiMassa_hasil.json) |
| `UjiRV_ReplikasiUlasan_2026-12-21` | [prereg_UjiRV_ReplikasiUlasan_2026-12-21.json](data/prereg_UjiRV_ReplikasiUlasan_2026-12-21.json) | — | — | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) (CAMPURAN) | [hasil_UjiRV_2026-12-21.json](data/hasil_UjiRV_2026-12-21.json) |
| `UjiRV_tahap2_TidakButa_2026-12-21` | [prereg_UjiRV_tahap2_TidakButa_2026-12-21.json](data/prereg_UjiRV_tahap2_TidakButa_2026-12-21.json) | — | — | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) (CAMPURAN) | [hasil_UjiRV_2026-12-21.json](data/hasil_UjiRV_2026-12-21.json) |
| `anisotropi_z2` | [prereg_anisotropi_z2.json](data/prereg_anisotropi_z2.json) | 2026-07-31 | — | [PSI-SIG_UjiAnisotropi_z2_Vonis.md](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) (TAK-TERPUTUSKAN) | [anisotropi_z2_vonis.png](figur/anisotropi_z2_vonis.png) |
| `anisotropi_z2_revisi_kun` | [prereg_anisotropi_z2_revisi_kun.json](data/prereg_anisotropi_z2_revisi_kun.json) | 2026-07-31 | — | [PSI-SIG_UjiAnisotropi_z2_Vonis.md](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) (TAK-TERPUTUSKAN) | [anisotropi_z2_vonis.png](figur/anisotropi_z2_vonis.png) |
| `girth_nilpoten2_K4` | [prereg_girth_nilpoten2_K4.json](data/prereg_girth_nilpoten2_K4.json) | — | — | [Telaah_Menyeluruh_Teori_Idris_2026-12-17.md](docs/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md) (KAJIAN) | — |
| `ruteD_lam2puncak` | [prereg_ruteD_lam2puncak.json](data/prereg_ruteD_lam2puncak.json) | 2026-07-31 | — | [PSI-SIG_RuteD_Lam2Puncak.md](docs/PSI-SIG_RuteD_Lam2Puncak.md) (LOLOS) | [ruteD_lam2_puncak.png](figur/ruteD_lam2_puncak.png) |
| `serangan1_kriteria_fase` | [prereg_serangan1_kriteria_fase.json](data/prereg_serangan1_kriteria_fase.json) | 2026-07-30 | — | [PSI-SIG_Serangan1_KriteriaFase.md](docs/PSI-SIG_Serangan1_KriteriaFase.md) (GUGUR) | — |
| `serangan2_rasio_massa` | [prereg_serangan2_rasio_massa.json](data/prereg_serangan2_rasio_massa.json) | 2026-07-30 | — | [PSI-SIG_Serangan2_RasioMassa.md](docs/PSI-SIG_Serangan2_RasioMassa.md) (GUGUR) | [serangan2_rasio_massa.png](figur/serangan2_rasio_massa.png) |
| `serangan3_H1` | [prereg_serangan3_H1.json](data/prereg_serangan3_H1.json) | 2026-07-30 | — | [PSI-SIG_Serangan3_H1.md](docs/PSI-SIG_Serangan3_H1.md) (CAMPURAN) | [serangan3_H1.png](figur/serangan3_H1.png) |

## 4. Indeks terbalik: berkas → dokumen

Setiap figur, data, dan kode beserta dokumen yang merujuknya. Berkas yang tidak dirujuk dokumen mana pun ditandai *(tanpa dokumen)* dengan tanggal simpannya. Satu baris per berkas, jadi `grep` nama berkas langsung memberi dokumennya.

### 4.1 Figur (`figur/`)

| berkas | dirujuk oleh |
|---|---|
| [AK4_signature_vonis.png](figur/AK4_signature_vonis.png) | [PSI-SIG_AK4_SignatureLorentzian](docs/PSI-SIG_AK4_SignatureLorentzian.md) |
| [ARAH_verifikasi.png](figur/ARAH_verifikasi.png) | [PSI-SIG_Dosir_ArahBaru_ResponsAljabar](docs/PSI-SIG_Dosir_ArahBaru_ResponsAljabar.md) |
| [AUDIT_review.png](figur/AUDIT_review.png) | [Teori_Idris_Rangkuman_Review](docs/Teori_Idris_Rangkuman_Review.md), [PSI-SIG_Tanggapan_KajianReview](docs/PSI-SIG_Tanggapan_KajianReview.md) |
| [B1prime_vonis.png](figur/B1prime_vonis.png) | [PSI-SIG_B1prime_NonKomutativitas](docs/PSI-SIG_B1prime_NonKomutativitas.md) |
| [B2_heisenberg.png](figur/B2_heisenberg.png) | [PSI-SIG_B2_Heisenberg](docs/PSI-SIG_B2_Heisenberg.md) |
| [CLIF_vonis.png](figur/CLIF_vonis.png) | [PSI-SIG_CLIF_SignatureAljabar](docs/PSI-SIG_CLIF_SignatureAljabar.md) |
| [DEG1_vonis.png](figur/DEG1_vonis.png) | [PSI-SIG_DEG1_DerajatTerbatas](docs/PSI-SIG_DEG1_DerajatTerbatas.md) |
| [DK1_bercabang_vonis.png](figur/DK1_bercabang_vonis.png) | [PSI-SIG_DK1_DimensiKausal](docs/PSI-SIG_DK1_DimensiKausal.md) |
| [EMG1_vonis.png](figur/EMG1_vonis.png) | [PSI-SIG_EMG1_DimensiEmergen](docs/PSI-SIG_EMG1_DimensiEmergen.md) |
| [EXP1_probe.png](figur/EXP1_probe.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [HUB1_vonis.png](figur/HUB1_vonis.png) | [PSI-SIG_HUB1_TigaSyarat](docs/PSI-SIG_HUB1_TigaSyarat.md) |
| [IDRISY_penilaian.png](figur/IDRISY_penilaian.png) | [PSI-SIG_Penilaian_MakalahNormaInterferensi](docs/PSI-SIG_Penilaian_MakalahNormaInterferensi.md) |
| [KJ1_vonis.png](figur/KJ1_vonis.png) | [PSI-SIG_ArsitekturDuaPanah_KJ1](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) |
| [KMR1_vonis.png](figur/KMR1_vonis.png) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [KONF1_probe.png](figur/KONF1_probe.png) | [PSI-SIG_Dosir_TinjauanDimensiSignature](docs/PSI-SIG_Dosir_TinjauanDimensiSignature.md) |
| [KOV_vonis.png](figur/KOV_vonis.png) | [PSI-SIG_KOV_KovarianSejati](docs/PSI-SIG_KOV_KovarianSejati.md) |
| [KP1_vonis.png](figur/KP1_vonis.png) | [PSI-SIG_KP1_KelengkunganPlaket](docs/PSI-SIG_KP1_KelengkunganPlaket.md) |
| [LIV_K4.png](figur/LIV_K4.png) | [PSI-SIG_LIV_K4_Ramalan](docs/PSI-SIG_LIV_K4_Ramalan.md) |
| [R3A_kemiringan_spektrum.png](figur/R3A_kemiringan_spektrum.png) | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) |
| [RE1_reembed_vonis.png](figur/RE1_reembed_vonis.png) | [PSI-SIG_RE1_BuangReembed](docs/PSI-SIG_RE1_BuangReembed.md) |
| [SINT_ujijatuh.png](figur/SINT_ujijatuh.png) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [Screenshot 2026-07-15 at 06.54.43.png](figur/Screenshot%202026-07-15%20at%2006.54.43.png) | *(tanpa dokumen, 15 Jul 2026)* |
| [T1_limit_kun.png](figur/T1_limit_kun.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [T2_atom.png](figur/T2_atom.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [T2c_dikotomi.png](figur/T2c_dikotomi.png) | [PSI-SIG_T2c_DikotomiAutomorfisme](docs/PSI-SIG_T2c_DikotomiAutomorfisme.md) |
| [T3_kovariansi.png](figur/T3_kovariansi.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [T4_konsentrasi.png](figur/T4_konsentrasi.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [T6_parameter_orde.png](figur/T6_parameter_orde.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [T8_pandeymehta.png](figur/T8_pandeymehta.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [TINJAUAN_ringkas.png](figur/TINJAUAN_ringkas.png) | [Teori_Idris_Tinjauan_Menyeluruh](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| [absalg_teorigrup.png](figur/absalg_teorigrup.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [akar_kun.png](figur/akar_kun.png) | [PSI-SIG_SeranganUtangAkar](docs/PSI-SIG_SeranganUtangAkar.md) |
| [aksi_gabungan.png](figur/aksi_gabungan.png) | [PSI-SIG_SeranganAksiGabungan](docs/PSI-SIG_SeranganAksiGabungan.md) |
| [aksi_nonlinier.png](figur/aksi_nonlinier.png) | *(tanpa dokumen, 27 Jul 2026)* |
| [alfa_gershgorin_psd.png](figur/alfa_gershgorin_psd.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [alpha_Nbesar_vonis.png](figur/alpha_Nbesar_vonis.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [alpha_analisis.png](figur/alpha_analisis.png) | *(tanpa dokumen, 27 Jul 2026)* |
| [anisotropi_z2_vonis.png](figur/anisotropi_z2_vonis.png) | [PSI-SIG_UjiAnisotropi_z2_Vonis](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) |
| [anomali_sm.png](figur/anomali_sm.png) | [PSI-SIG_USMAnomali](docs/PSI-SIG_USMAnomali.md) |
| [audit_neraca.png](figur/audit_neraca.png) | [PSI-SIG_ArahBaru_PascaStagnasi](docs/PSI-SIG_ArahBaru_PascaStagnasi.md), [Naskah_HasilNegatif_DimensiEmergen](docs/Naskah_HasilNegatif_DimensiEmergen.md) |
| [audit_penjangkaran_teorema.png](figur/audit_penjangkaran_teorema.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [bariogenesis_sig.png](figur/bariogenesis_sig.png) | *(tanpa dokumen, 23 Jul 2026)* |
| [bariogenesis_teorema.png](figur/bariogenesis_teorema.png) | [PSI-SIG_Makalah_Bariogenesis](docs/PSI-SIG_Makalah_Bariogenesis.md) |
| [bell_chsh.png](figur/bell_chsh.png) | [PSI-SIG_U-Bell-CHSH](docs/PSI-SIG_U-Bell-CHSH.md) |
| [benincasa_dowker.png](figur/benincasa_dowker.png) | [PSI-SIG_SeranganBenincasaDowker](docs/PSI-SIG_SeranganBenincasaDowker.md) |
| [bigbang_ti.png](figur/bigbang_ti.png) | *(tanpa dokumen, 16 Jul 2026)* |
| [cdt3d.png](figur/cdt3d.png) | [PSI-SIG_U-CDT-3D](docs/PSI-SIG_U-CDT-3D.md) |
| [cdt4d.png](figur/cdt4d.png) | [PSI-SIG_U-CDT-4D](docs/PSI-SIG_U-CDT-4D.md) |
| [cdt_dim_lorentzian.png](figur/cdt_dim_lorentzian.png) | [PSI-SIG_U-CDT-Dimensi-Lorentzian](docs/PSI-SIG_U-CDT-Dimensi-Lorentzian.md) |
| [cdt_isodynamic.png](figur/cdt_isodynamic.png) | [PSI-SIG_U-CDT-isotropik-dinamik](docs/PSI-SIG_U-CDT-isotropik-dinamik.md) |
| [cdt_isotropic.png](figur/cdt_isotropic.png) | [PSI-SIG_U-CDT-Volume](docs/PSI-SIG_U-CDT-Volume.md) |
| [cdt_volume.png](figur/cdt_volume.png) | [PSI-SIG_U-CDT-Volume](docs/PSI-SIG_U-CDT-Volume.md) |
| [celah_kappa4.png](figur/celah_kappa4.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [cmb_full.png](figur/cmb_full.png) | [PSI-SIG_U-CMB-Penuh](docs/PSI-SIG_U-CMB-Penuh.md) |
| [cmb_ti.png](figur/cmb_ti.png) | [PSI-SIG_U-CMB-GelombangLatar](docs/PSI-SIG_U-CMB-GelombangLatar.md) |
| [cmb_tier3.png](figur/cmb_tier3.png) | [PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan](docs/PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan.md) |
| [cmb_tilt_resolusi.png](figur/cmb_tilt_resolusi.png) | [PSI-SIG_U-CMB-Tier2-VolumeSpektral](docs/PSI-SIG_U-CMB-Tier2-VolumeSpektral.md) |
| [darkmatter_geometric.png](figur/darkmatter_geometric.png) | [PSI-SIG_U-Materi-gelap-b](docs/PSI-SIG_U-Materi-gelap-b.md) |
| [derivasi_c.png](figur/derivasi_c.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [diff_ladder.png](figur/diff_ladder.png) | *(tanpa dokumen, 20 Jul 2026)* |
| [dimensional_bridge.png](figur/dimensional_bridge.png) | [PSI-SIG_Neraca_Jembatan_Dimensi](docs/PSI-SIG_Neraca_Jembatan_Dimensi.md) |
| [driston_1bit_planck.png](figur/driston_1bit_planck.png) | *(tanpa dokumen, 14 Jul 2026)* |
| [driston_arrow_time.png](figur/driston_arrow_time.png) | [PSI-SIG_Driston_PanahWaktu](docs/PSI-SIG_Driston_PanahWaktu.md), [PSI-SIG_Driston_dan_Waktu](docs/PSI-SIG_Driston_dan_Waktu.md) |
| [driston_butirwaktu_MT.png](figur/driston_butirwaktu_MT.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_c_lightcone.png](figur/driston_c_lightcone.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_clock.png](figur/driston_clock.png) | [PSI-SIG_Driston_JamPeluruhan](docs/PSI-SIG_Driston_JamPeluruhan.md), [PSI-SIG_Driston_dan_Waktu](docs/PSI-SIG_Driston_dan_Waktu.md) |
| [driston_cosmology.png](figur/driston_cosmology.png) | [PSI-SIG_Driston_Kosmologi](docs/PSI-SIG_Driston_Kosmologi.md) |
| [driston_dispersi_lorentz.png](figur/driston_dispersi_lorentz.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_force.png](figur/driston_force.png) | [PSI-SIG_U-Gaya-Driston](docs/PSI-SIG_U-Gaya-Driston.md) |
| [driston_honesty.png](figur/driston_honesty.png) | [PSI-SIG_Driston_dan_Waktu](docs/PSI-SIG_Driston_dan_Waktu.md) |
| [driston_hypothesis.png](figur/driston_hypothesis.png) | [PSI-SIG_Driston_WadahIE](docs/PSI-SIG_Driston_WadahIE.md) |
| [driston_interaction.png](figur/driston_interaction.png) | [PSI-SIG_Driston_Interaksi](docs/PSI-SIG_Driston_Interaksi.md) |
| [driston_spectral_view.png](figur/driston_spectral_view.png) | *(tanpa dokumen, 14 Jul 2026)* |
| [driston_tau_vs_s.png](figur/driston_tau_vs_s.png) | [PSI-SIG_Driston_SatuWaktu](docs/PSI-SIG_Driston_SatuWaktu.md), [PSI-SIG_Driston_dan_Waktu](docs/PSI-SIG_Driston_dan_Waktu.md) |
| [ds_of_t_diagnostic.png](figur/ds_of_t_diagnostic.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [dua_teorema_didaktik.png](figur/dua_teorema_didaktik.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [eht_dimensi_graf.png](figur/eht_dimensi_graf.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [einstein_emc2_sig.png](figur/einstein_emc2_sig.png) | *(tanpa dokumen, 23 Jul 2026)* |
| [entanglement_ti.png](figur/entanglement_ti.png) | *(tanpa dokumen, 16 Jul 2026)* |
| [entropic_gravity.png](figur/entropic_gravity.png) | [PSI-SIG_U6_GravitasiEntropik](docs/PSI-SIG_U6_GravitasiEntropik.md) |
| [eta_tertutup.png](figur/eta_tertutup.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [extended_geometry.png](figur/extended_geometry.png) | [PSI-SIG_U-Extended](docs/PSI-SIG_U-Extended.md) |
| [farmer_arah_serang.png](figur/farmer_arah_serang.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [fase3_cabut.png](figur/fase3_cabut.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [fase_koide.png](figur/fase_koide.png) | [PSI-SIG_UFaseKoide](docs/PSI-SIG_UFaseKoide.md) |
| [fermion_generations.png](figur/fermion_generations.png) | [PSI-SIG_U-Fermion-Generasi](docs/PSI-SIG_U-Fermion-Generasi.md) |
| [foliasi_emergen.png](figur/foliasi_emergen.png) | [PSI-SIG_U-Foliasi-Emergen](docs/PSI-SIG_U-Foliasi-Emergen.md) |
| [friedmann_dynamics.png](figur/friedmann_dynamics.png) | [PSI-SIG_U-Friedmann](docs/PSI-SIG_U-Friedmann.md) |
| [friedmann_form.png](figur/friedmann_form.png) | [PSI-SIG_U-Friedmann-Form](docs/PSI-SIG_U-Friedmann-Form.md) |
| [front_LR_D2.png](figur/front_LR_D2.png) | [PSI-SIG_UjiFrontLR_D2_2026-12-19](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) |
| [fss_dsN.png](figur/fss_dsN.png) | [PSI-SIG_U-FSS-DimensiSpektral](docs/PSI-SIG_U-FSS-DimensiSpektral.md) |
| [fss_harvest_L16.png](figur/fss_harvest_L16.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [fss_predict_interim.png](figur/fss_predict_interim.png) | *(tanpa dokumen, 16 Jul 2026)* |
| [fss_trap.png](figur/fss_trap.png) | [Naskah_HasilNegatif_DimensiEmergen](docs/Naskah_HasilNegatif_DimensiEmergen.md) |
| [fstar_kun.png](figur/fstar_kun.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [gauge_batu5_derive.png](figur/gauge_batu5_derive.png) | [PSI-SIG_U-Gauge-Batu5_TurunanGrup](docs/PSI-SIG_U-Gauge-Batu5_TurunanGrup.md) |
| [gauge_holonomy.png](figur/gauge_holonomy.png) | [PSI-SIG_U-Gauge-Holonomi](docs/PSI-SIG_U-Gauge-Holonomi.md) |
| [gauge_ladder.png](figur/gauge_ladder.png) | [PSI-SIG_U-Gauge-Batu3_SU2](docs/PSI-SIG_U-Gauge-Batu3_SU2.md) |
| [gauge_standard_model.png](figur/gauge_standard_model.png) | [PSI-SIG_U-Gauge-ModelStandar](docs/PSI-SIG_U-Gauge-ModelStandar.md) |
| [gauge_su3.png](figur/gauge_su3.png) | [PSI-SIG_U-Gauge-SU3_Warna](docs/PSI-SIG_U-Gauge-SU3_Warna.md) |
| [gaya_vs_entangle.png](figur/gaya_vs_entangle.png) | [PSI-SIG_U-GayaDriston-vs-Keterjeratan](docs/PSI-SIG_U-GayaDriston-vs-Keterjeratan.md) |
| [generasi_routes.png](figur/generasi_routes.png) | [PSI-SIG_U-Generasi-DuaRute](docs/PSI-SIG_U-Generasi-DuaRute.md) |
| [gerbang_deltaN_interim.png](figur/gerbang_deltaN_interim.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_dinamik_interim.png](figur/gerbang_dinamik_interim.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_vonis_3titik.png](figur/gerbang_vonis_3titik.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_vonis_4titik.png](figur/gerbang_vonis_4titik.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [gpt2_effdim_real.png](figur/gpt2_effdim_real.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [graviton_massless.png](figur/graviton_massless.png) | [PSI-SIG_U-R5+_Graviton](docs/PSI-SIG_U-R5%2B_Graviton.md) |
| [harris_combinatorics.png](figur/harris_combinatorics.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [hbar_c_consistency.png](figur/hbar_c_consistency.png) | [PSI-SIG_Konstanta_Roadmap](docs/PSI-SIG_Konstanta_Roadmap.md) |
| [heisenberg_4d.png](figur/heisenberg_4d.png) | *(tanpa dokumen, 23 Jul 2026)* |
| [heisenberg_sig.png](figur/heisenberg_sig.png) | *(tanpa dokumen, 21 Jul 2026)* |
| [herstein_analysis.png](figur/herstein_analysis.png) | [PSI-SIG_Herstein_LandasanAljabar](docs/PSI-SIG_Herstein_LandasanAljabar.md) |
| [hierarki_massa.png](figur/hierarki_massa.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [hiperkubus_uji.png](figur/hiperkubus_uji.png) | [PSI-SIG_Dosir_LampiranGrinberg](docs/PSI-SIG_Dosir_LampiranGrinberg.md) |
| [hitchman_analysis.png](figur/hitchman_analysis.png) | [PSI-SIG_Hitchman_KosmikTopologi](docs/PSI-SIG_Hitchman_KosmikTopologi.md) |
| [holes_dynamic.png](figur/holes_dynamic.png) | [PSI-SIG_U-DistribusiLubang-Dinamik](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md) |
| [horizon_sig.png](figur/horizon_sig.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [ilustrasi_Driston.png](figur/ilustrasi_Driston.png) | [Definisi_Driston_K4_2026-12-19](docs/Definisi_Driston_K4_2026-12-19.md) |
| [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [imajiner_analysis.png](figur/imajiner_analysis.png) | [PSI-SIG_Analisis_MakalahImajiner](docs/PSI-SIG_Analisis_MakalahImajiner.md) |
| [intercept_kun.png](figur/intercept_kun.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [jacobson_quant.png](figur/jacobson_quant.png) | [PSI-SIG_U-Jacobson-Kuantitatif](docs/PSI-SIG_U-Jacobson-Kuantitatif.md) |
| [jangkarD_lambda_nu.png](figur/jangkarD_lambda_nu.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [jangkar_skala.png](figur/jangkar_skala.png) | *(tanpa dokumen, 23 Jul 2026)* |
| [jarlskog_keharusan_driston.png](figur/jarlskog_keharusan_driston.png) | [PSI-SIG_U-Jarlskog-Keharusan-Driston-G1b](docs/PSI-SIG_U-Jarlskog-Keharusan-Driston-G1b.md) |
| [jarlskog_substrat_asli.png](figur/jarlskog_substrat_asli.png) | [PSI-SIG_U-Jarlskog-Cacah3-G1](docs/PSI-SIG_U-Jarlskog-Cacah3-G1.md) |
| [kappa_emergen.png](figur/kappa_emergen.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [katalog_temuan_ledger.png](figur/katalog_temuan_ledger.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [kausal_growth.png](figur/kausal_growth.png) | [PSI-SIG_Guichard_AturanKausal](docs/PSI-SIG_Guichard_AturanKausal.md) |
| [khiral4d.png](figur/khiral4d.png) | [PSI-SIG_UKhiralitas4D](docs/PSI-SIG_UKhiralitas4D.md) |
| [khiral_netto.png](figur/khiral_netto.png) | [PSI-SIG_UKhiralNetto](docs/PSI-SIG_UKhiralNetto.md) |
| [khiral_sigmaY.png](figur/khiral_sigmaY.png) | [PSI-SIG_UKhiralSigmaY](docs/PSI-SIG_UKhiralSigmaY.md) |
| [khiralitas_sig.png](figur/khiralitas_sig.png) | [PSI-SIG_UKhiralitasSIG](docs/PSI-SIG_UKhiralitasSIG.md) |
| [konstanta_idris.png](figur/konstanta_idris.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [konstanta_idris_turunan.png](figur/konstanta_idris_turunan.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [kuantisasi_n.png](figur/kuantisasi_n.png) | *(tanpa dokumen, 26 Jul 2026)* |
| [kuatcp_lantai.png](figur/kuatcp_lantai.png) | [PSI-SIG_UKuatCPKun](docs/PSI-SIG_UKuatCPKun.md) |
| [kun_KR_smallworld.png](figur/kun_KR_smallworld.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [kun_MM_dag_probe.png](figur/kun_MM_dag_probe.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [kun_audit_4syarat.png](figur/kun_audit_4syarat.png) | *(tanpa dokumen, 31 Jul 2026)* |
| [kun_dilution.png](figur/kun_dilution.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [l20_optimasi.png](figur/l20_optimasi.png) | [PSI-SIG_U-CDT-L20-OptimasiMurah](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) |
| [lepton_koide_z3.png](figur/lepton_koide_z3.png) | *(tanpa dokumen, 26 Jul 2026)* |
| [lvl3_nogo.png](figur/lvl3_nogo.png) | [PSI-SIG_Level3_BiayaInformasi](docs/PSI-SIG_Level3_BiayaInformasi.md) |
| [macaulay_analysis.png](figur/macaulay_analysis.png) | [PSI-SIG_Macaulay2_LandasanHomologis](docs/PSI-SIG_Macaulay2_LandasanHomologis.md) |
| [magnitudo_fluks.png](figur/magnitudo_fluks.png) | [PSI-SIG_UMagnitudoFluksKun](docs/PSI-SIG_UMagnitudoFluksKun.md) |
| [makna_B_euclid_lorentz.png](figur/makna_B_euclid_lorentz.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [materi_exchange.png](figur/materi_exchange.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [materi_plus.png](figur/materi_plus.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [matter_4d_threshold.png](figur/matter_4d_threshold.png) | [PSI-SIG_Materi_3plus1D](docs/PSI-SIG_Materi_3plus1D.md) |
| [matter_defect_states.png](figur/matter_defect_states.png) | [PSI-SIG_Materi_CacatTopologis](docs/PSI-SIG_Materi_CacatTopologis.md) |
| [matter_gauge.png](figur/matter_gauge.png) | [PSI-SIG_U-Gauge-Batu4_MateriGauge](docs/PSI-SIG_U-Gauge-Batu4_MateriGauge.md) |
| [mattiolo_flow.png](figur/mattiolo_flow.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [meshint_validate.png](figur/meshint_validate.png) | [PSI-SIG_U-CDT-L20-OptimasiMurah](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) |
| [mesin_uji_gelombang2.png](figur/mesin_uji_gelombang2.png) | [PSI-SIG_Analisis_Terobosan_Utang(2)](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) |
| [metric_signature.png](figur/metric_signature.png) | [PSI-SIG_U-FlipTanda-TensorMetrik](docs/PSI-SIG_U-FlipTanda-TensorMetrik.md) |
| [ml_idris_diagnostic.png](figur/ml_idris_diagnostic.png) | [PSI-SIG_Riset_MasalahML_TeoriIdris](docs/PSI-SIG_Riset_MasalahML_TeoriIdris.md) |
| [ml_transformer_diagnostic.png](figur/ml_transformer_diagnostic.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [mmdim_vonis.png](figur/mmdim_vonis.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [mukappa_lock.png](figur/mukappa_lock.png) | [PSI-SIG_U-KunciMuKappa_Generasi](docs/PSI-SIG_U-KunciMuKappa_Generasi.md) |
| [multipartite_ghz_w.png](figur/multipartite_ghz_w.png) | [PSI-SIG_U-Multipartite-GHZ-W](docs/PSI-SIG_U-Multipartite-GHZ-W.md) |
| [multipartite_q4.png](figur/multipartite_q4.png) | [PSI-SIG_U-Multipartite-Q4](docs/PSI-SIG_U-Multipartite-Q4.md) |
| [nada_Driston.png](figur/nada_Driston.png) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [naskah_6terobosan_analysis.png](figur/naskah_6terobosan_analysis.png) | [PSI-SIG_Analisis_Naskah6Terobosan](docs/PSI-SIG_Analisis_Naskah6Terobosan.md) |
| [naskah_hamiltonian_analysis.png](figur/naskah_hamiltonian_analysis.png) | [PSI-SIG_Analisis_NaskahHamiltonian](docs/PSI-SIG_Analisis_NaskahHamiltonian.md) |
| [neraca_falsifikasi.png](figur/neraca_falsifikasi.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [neraca_kesulitan.png](figur/neraca_kesulitan.png) | *(tanpa dokumen, 27 Jul 2026)* |
| [nonlokal_lever_N20k.png](figur/nonlokal_lever_N20k.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [nonlokal_plateau_N32k.png](figur/nonlokal_plateau_N32k.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [nonlokal_vonis.png](figur/nonlokal_vonis.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [nowotny_requardt.png](figur/nowotny_requardt.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [omega_lambda_falsifikasi.png](figur/omega_lambda_falsifikasi.png) | [PSI-SIG_U-K2_OmegaLambda](docs/PSI-SIG_U-K2_OmegaLambda.md) |
| [papan_skor_neraca.png](figur/papan_skor_neraca.png) | [Arsip_Kode_Data_FaseDesember_2026-12-20](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md) |
| [papan_skor_neraca_v52.png](figur/papan_skor_neraca_v52.png) | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) |
| [parent_geometris.png](figur/parent_geometris.png) | [PSI-SIG_SeranganParentGeometris](docs/PSI-SIG_SeranganParentGeometris.md) |
| [partition_dim.png](figur/partition_dim.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [pemetaan_A_bound.png](figur/pemetaan_A_bound.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [pemetaan_B_stone.png](figur/pemetaan_B_stone.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [pemetaan_C_tsirelson.png](figur/pemetaan_C_tsirelson.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [pemetaan_D_sylvester.png](figur/pemetaan_D_sylvester.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [pemetaan_E_fadellneuwirth.png](figur/pemetaan_E_fadellneuwirth.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [penciptaan_planck.png](figur/penciptaan_planck.png) | *(tanpa dokumen, 16 Jul 2026)* |
| [peras_L20.png](figur/peras_L20.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [perpotongan_marginal.png](figur/perpotongan_marginal.png) | [PSI-SIG_ArahBaru_PascaStagnasi](docs/PSI-SIG_ArahBaru_PascaStagnasi.md) |
| [peta_R_crosscheck.png](figur/peta_R_crosscheck.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [peta_jalan.png](figur/peta_jalan.png) | *(tanpa dokumen, 15 Jul 2026)* |
| [planck_length_spectral.png](figur/planck_length_spectral.png) | [PSI-SIG_PanjangPlanck_Spektral](docs/PSI-SIG_PanjangPlanck_Spektral.md) |
| [plateau_hier.png](figur/plateau_hier.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [r2_action.png](figur/r2_action.png) | [PSI-SIG_U-Generasi-Rute1-R2](docs/PSI-SIG_U-Generasi-Rute1-R2.md) |
| [r3k_pachner4d.png](figur/r3k_pachner4d.png) | [PSI-SIG_R3k_Pachner4D](docs/PSI-SIG_R3k_Pachner4D.md) |
| [r3kb_hubflow.png](figur/r3kb_hubflow.png) | [PSI-SIG_U2-R3kb-EscapeHub](docs/PSI-SIG_U2-R3kb-EscapeHub.md) |
| [r5_gravitasi_kuantum.png](figur/r5_gravitasi_kuantum.png) | [PSI-SIG_R5_GravitasiKuantum](docs/PSI-SIG_R5_GravitasiKuantum.md) |
| [r5ppb_spin2.png](figur/r5ppb_spin2.png) | [PSI-SIG_U-R5++b_GravitonMerambat](docs/PSI-SIG_U-R5%2B%2Bb_GravitonMerambat.md) |
| [r5ppc_propagator.png](figur/r5ppc_propagator.png) | [PSI-SIG_U-R5++c_PropagatorSpin2](docs/PSI-SIG_U-R5%2B%2Bc_PropagatorSpin2.md) |
| [rab_large_N.png](figur/rab_large_N.png) | *(tanpa dokumen, 27 Jul 2026)* |
| [rediagnosis_L20.png](figur/rediagnosis_L20.png) | [PSI-SIG_Analisis_Terobosan_Utang](docs/PSI-SIG_Analisis_Terobosan_Utang.md), [PSI-SIG_Analisis_Terobosan_Utang(1)](docs/PSI-SIG_Analisis_Terobosan_Utang%281%29.md), [PSI-SIG_Analisis_Terobosan_Utang(2)](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) |
| [relaksasi_Driston.png](figur/relaksasi_Driston.png) | [PSI-SIG_UjiRelaksasiDriston_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) |
| [relax_2arm_hysteresis.png](figur/relax_2arm_hysteresis.png) | *(tanpa dokumen, 20 Jul 2026)* |
| [rep_fermion.png](figur/rep_fermion.png) | [PSI-SIG_U-RepFermion-Irreducible](docs/PSI-SIG_U-RepFermion-Irreducible.md) |
| [rplanck_infoenergi.png](figur/rplanck_infoenergi.png) | [PSI-SIG_RPlanck_InfoEnergi](docs/PSI-SIG_RPlanck_InfoEnergi.md) |
| [rtensor_sig.png](figur/rtensor_sig.png) | *(tanpa dokumen, 25 Jul 2026)* |
| [ruang_emergen.png](figur/ruang_emergen.png) | [PSI-SIG_U-Ruang-Emergen](docs/PSI-SIG_U-Ruang-Emergen.md) |
| [ruteD_lam2_puncak.png](figur/ruteD_lam2_puncak.png) | [PSI-SIG_RuteD_Lam2Puncak](docs/PSI-SIG_RuteD_Lam2Puncak.md) |
| [serangan1_kriteria_fase.png](figur/serangan1_kriteria_fase.png) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan2_rasio_massa.png](figur/serangan2_rasio_massa.png) | [PSI-SIG_Serangan2_RasioMassa](docs/PSI-SIG_Serangan2_RasioMassa.md) |
| [serangan3_H1.png](figur/serangan3_H1.png) | [PSI-SIG_Serangan3_H1](docs/PSI-SIG_Serangan3_H1.md) |
| [sig_Euclidean_vs_Lorentzian.png](figur/sig_Euclidean_vs_Lorentzian.png) | [PSI-SIG_Ikhtisar_Master](docs/PSI-SIG_Ikhtisar_Master.md), [PSI-SIG_Status_Penyeberangan](docs/PSI-SIG_Status_Penyeberangan.md) |
| [sig_Info_Energi.png](figur/sig_Info_Energi.png) | [PSI-SIG_Info_Energi](docs/PSI-SIG_Info_Energi.md) |
| [sig_MetrikSpektral_T8d.png](figur/sig_MetrikSpektral_T8d.png) | [PSI-SIG_MetrikSpektral_T8d](docs/PSI-SIG_MetrikSpektral_T8d.md) |
| [sig_Planck_prediksi_terukur.png](figur/sig_Planck_prediksi_terukur.png) | *(tanpa dokumen, 11 Jul 2026)* |
| [sig_Planck_rezim.png](figur/sig_Planck_rezim.png) | [PSI-SIG_Planck](docs/PSI-SIG_Planck.md) |
| [sig_R3WHI_kskew.png](figur/sig_R3WHI_kskew.png) | [PSI-SIG_R3WHI_kskew](docs/PSI-SIG_R3WHI_kskew.md) |
| [sig_R3_causalset.png](figur/sig_R3_causalset.png) | [PSI-SIG_R3_Lorentzian](docs/PSI-SIG_R3_Lorentzian.md) |
| [sig_R3b_kerucut.png](figur/sig_R3b_kerucut.png) | [PSI-SIG_R3b_kerucut](docs/PSI-SIG_R3b_kerucut.md) |
| [sig_R3c_gelombang.png](figur/sig_R3c_gelombang.png) | [PSI-SIG_R3c_dinamika](docs/PSI-SIG_R3c_dinamika.md) |
| [sig_R3d_manifoldness.png](figur/sig_R3d_manifoldness.png) | [PSI-SIG_R3d_manifoldness](docs/PSI-SIG_R3d_manifoldness.md) |
| [sig_R3e_dua_utang.png](figur/sig_R3e_dua_utang.png) | [PSI-SIG_R3e_dua_utang](docs/PSI-SIG_R3e_dua_utang.md) |
| [sig_R3f_flipDelaunay.png](figur/sig_R3f_flipDelaunay.png) | [PSI-SIG_R3f_flipDelaunay](docs/PSI-SIG_R3f_flipDelaunay.md) |
| [sig_R3g_3plus1.png](figur/sig_R3g_3plus1.png) | [PSI-SIG_R3g_3plus1](docs/PSI-SIG_R3g_3plus1.md) |
| [sig_R3h_obstruksi.png](figur/sig_R3h_obstruksi.png) | [PSI-SIG_R3h_obstruksi](docs/PSI-SIG_R3h_obstruksi.md) |
| [sig_R3i_blok4_gravitasi.png](figur/sig_R3i_blok4_gravitasi.png) | [PSI-SIG_R3i_blok4_gravitasi](docs/PSI-SIG_R3i_blok4_gravitasi.md) |
| [sig_R3j_penyatuan.png](figur/sig_R3j_penyatuan.png) | [PSI-SIG_R3j_penyatuan](docs/PSI-SIG_R3j_penyatuan.md), [PSI-SIG_Penjelasan_Populer_R3j](docs/PSI-SIG_Penjelasan_Populer_R3j.md), [PSI-SIG_Formalisme_Gravitasi](docs/PSI-SIG_Formalisme_Gravitasi.md) |
| [sig_R4a_uniter.png](figur/sig_R4a_uniter.png) | [PSI-SIG_R4a_uniter](docs/PSI-SIG_R4a_uniter.md), [PSI-SIG_R4_Kesatuan](docs/PSI-SIG_R4_Kesatuan.md) |
| [sig_R4b_born.png](figur/sig_R4b_born.png) | [PSI-SIG_R4b_born](docs/PSI-SIG_R4b_born.md), [PSI-SIG_R4_Kesatuan](docs/PSI-SIG_R4_Kesatuan.md) |
| [sig_R4c_rmt.png](figur/sig_R4c_rmt.png) | [PSI-SIG_R4c_rmt](docs/PSI-SIG_R4c_rmt.md), [PSI-SIG_R4_Kesatuan](docs/PSI-SIG_R4_Kesatuan.md) |
| [sig_R4c_teorema_bukti.png](figur/sig_R4c_teorema_bukti.png) | [PSI-SIG_Teorema_R4](docs/PSI-SIG_Teorema_R4.md), [PSI-SIG_R4_Kesatuan](docs/PSI-SIG_R4_Kesatuan.md) |
| [sig_R4c_teorema_epsc.png](figur/sig_R4c_teorema_epsc.png) | [PSI-SIG_R4c_teorema_epsc](docs/PSI-SIG_R4c_teorema_epsc.md) |
| [sig_Rxx_kurvatur.png](figur/sig_Rxx_kurvatur.png) | [PSI-SIG_Rxx_BingkaiUtuh](docs/PSI-SIG_Rxx_BingkaiUtuh.md) |
| [sig_Sintesis_benih.png](figur/sig_Sintesis_benih.png) | [PSI-SIG_Sintesis_benih](docs/PSI-SIG_Sintesis_benih.md) |
| [sig_T3_kegagalan_aturan_lokal.png](figur/sig_T3_kegagalan_aturan_lokal.png) | [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T3b_simpleks_sukses.png](figur/sig_T3b_simpleks_sukses.png) | [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T4_4manifold.png](figur/sig_T4_4manifold.png) | [PSI-SIG_T4_4manifold_formal](docs/PSI-SIG_T4_4manifold_formal.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T5_seleksi_dimensi.png](figur/sig_T5_seleksi_dimensi.png) | [PSI-SIG_T5_seleksi_dimensi](docs/PSI-SIG_T5_seleksi_dimensi.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T5b_dua_aliran.png](figur/sig_T5b_dua_aliran.png) | [PSI-SIG_T5b_seleksi_lanjut](docs/PSI-SIG_T5b_seleksi_lanjut.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T6_variasional.png](figur/sig_T6_variasional.png) | [PSI-SIG_T6_variasional](docs/PSI-SIG_T6_variasional.md) |
| [sig_T6_variational.png](figur/sig_T6_variational.png) | [PSI-SIG_T6_seleksi_variasional](docs/PSI-SIG_T6_seleksi_variasional.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T6b_penyelundupan.png](figur/sig_T6b_penyelundupan.png) | [PSI-SIG_T6b_penyelundupan](docs/PSI-SIG_T6b_penyelundupan.md) |
| [sig_T7_entropik.png](figur/sig_T7_entropik.png) | [PSI-SIG_T7_entropik](docs/PSI-SIG_T7_entropik.md) |
| [sig_T7_intersection_criticality.png](figur/sig_T7_intersection_criticality.png) | [Teori_Idris_Mengapa_4](docs/Teori_Idris_Mengapa_4.md) |
| [sig_T7b_graph_families.png](figur/sig_T7b_graph_families.png) | [Teori_Idris_Mengapa_4](docs/Teori_Idris_Mengapa_4.md) |
| [sig_T8_kelahiran_2D.png](figur/sig_T8_kelahiran_2D.png) | [PSI-SIG_T8_generatif](docs/PSI-SIG_T8_generatif.md) |
| [sig_T8_selection_flow.png](figur/sig_T8_selection_flow.png) | [PSI-SIG_T8_seleksi_dinamis](docs/PSI-SIG_T8_seleksi_dinamis.md) |
| [sig_T8b_kurvatur_obstruksi.png](figur/sig_T8b_kurvatur_obstruksi.png) | [PSI-SIG_T8b_generalisasi](docs/PSI-SIG_T8b_generalisasi.md) |
| [sig_T8c_obstruksi_tertembus.png](figur/sig_T8c_obstruksi_tertembus.png) | [PSI-SIG_T8c_obstruksi3D](docs/PSI-SIG_T8c_obstruksi3D.md) |
| [sig_T8d_intrinsik.png](figur/sig_T8d_intrinsik.png) | [PSI-SIG_T8d_intrinsik](docs/PSI-SIG_T8d_intrinsik.md) |
| [sig_UjiTumpukan_3plus1.png](figur/sig_UjiTumpukan_3plus1.png) | [PSI-SIG_UjiTumpukan_3plus1](docs/PSI-SIG_UjiTumpukan_3plus1.md) |
| [sig_WhiteHole_frontier.png](figur/sig_WhiteHole_frontier.png) | *(tanpa dokumen, 11 Jul 2026)* |
| [sig_validasi_estimator.png](figur/sig_validasi_estimator.png) | [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sm_kuark_ckm.png](figur/sm_kuark_ckm.png) | [PSI-SIG_USMKuarkCKM](docs/PSI-SIG_USMKuarkCKM.md) |
| [spin2_decomposition.png](figur/spin2_decomposition.png) | [PSI-SIG_U-R5++_Spin2](docs/PSI-SIG_U-R5%2B%2B_Spin2.md) |
| [static_ruler_L20.png](figur/static_ruler_L20.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [stone_uniteritas.png](figur/stone_uniteritas.png) | *(tanpa dokumen, 29 Jul 2026)* |
| [taksonomi_cacat.png](figur/taksonomi_cacat.png) | *(tanpa dokumen, 26 Jul 2026)* |
| [tangga_fss_reguler.png](figur/tangga_fss_reguler.png) | *(tanpa dokumen, 20 Jul 2026)* |
| [tekateki_map.png](figur/tekateki_map.png) | [PSI-SIG_Sintesis_TekaTeki_Fisika](docs/PSI-SIG_Sintesis_TekaTeki_Fisika.md) |
| [tiga_pdf_banding.png](figur/tiga_pdf_banding.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [toe_frameworks_analysis.png](figur/toe_frameworks_analysis.png) | [PSI-SIG_Analisis_Kerangka_Lain](docs/PSI-SIG_Analisis_Kerangka_Lain.md) |
| [toe_scorecard.png](figur/toe_scorecard.png) | [PSI-SIG_Konsolidasi_Gauge](docs/PSI-SIG_Konsolidasi_Gauge.md) |
| [tqi_analysis.png](figur/tqi_analysis.png) | [PSI-SIG_Watrous_TQI_LandasanKuantum](docs/PSI-SIG_Watrous_TQI_LandasanKuantum.md) |
| [triase_5pdf_graf.png](figur/triase_5pdf_graf.png) | *(tanpa dokumen, 28 Jul 2026)* |
| [u7_lockG.png](figur/u7_lockG.png) | [PSI-SIG_U7_KunciG](docs/PSI-SIG_U7_KunciG.md) |
| [ucdt_L16_harvest.png](figur/ucdt_L16_harvest.png) | [PSI-SIG_U-CDT-Nbesar_Panen_L16](docs/PSI-SIG_U-CDT-Nbesar_Panen_L16.md) |
| [ucdt_L20_verdict.png](figur/ucdt_L20_verdict.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [ucdt_meshint_interim.png](figur/ucdt_meshint_interim.png) | *(tanpa dokumen, 16 Jul 2026)* |
| [ucdt_nbesar_prep.png](figur/ucdt_nbesar_prep.png) | [PSI-SIG_U-CDT-Nbesar_SIAP](docs/PSI-SIG_U-CDT-Nbesar_SIAP.md) |
| [uji_fidelity.png](figur/uji_fidelity.png) | *(tanpa dokumen, 27 Jul 2026)* |
| [uji_materi_gelap.png](figur/uji_materi_gelap.png) | *(tanpa dokumen, 19 Jul 2026)* |
| [uk1_baca_G.png](figur/uk1_baca_G.png) | [PSI-SIG_U-K1_BacaG](docs/PSI-SIG_U-K1_BacaG.md) |
| [verifikasi_jarlskog.png](figur/verifikasi_jarlskog.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [verifikasi_makalah_psi.png](figur/verifikasi_makalah_psi.png) | [PSI-SIG_Dosir_MakalahPSI_v1](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) |
| [verifikasi_rediagnosis_L20.png](figur/verifikasi_rediagnosis_L20.png) | *(tanpa dokumen, 17 Jul 2026)* |
| [verifikasi_terobosan3.png](figur/verifikasi_terobosan3.png) | *(tanpa dokumen, 18 Jul 2026)* |
| [waktu_lokal.png](figur/waktu_lokal.png) | [PSI-SIG_U-WaktuLokal-JembatanGravitasi](docs/PSI-SIG_U-WaktuLokal-JembatanGravitasi.md) |
| [wave_particle_ti.png](figur/wave_particle_ti.png) | [PSI-SIG_U-Dualisme-GelombangPartikel](docs/PSI-SIG_U-Dualisme-GelombangPartikel.md) |
| [z2_gauge.png](figur/z2_gauge.png) | [PSI-SIG_Analisis_BukuKripto_Z2Gauge](docs/PSI-SIG_Analisis_BukuKripto_Z2Gauge.md) |
| [zhao_analysis.png](figur/zhao_analysis.png) | [PSI-SIG_Zhao_LandasanRigor](docs/PSI-SIG_Zhao_LandasanRigor.md) |

### 4.2 Data (`data/`)

| berkas | dirujuk oleh |
|---|---|
| [AK4_bentuk.json](data/AK4_bentuk.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [AK4_hasse.json](data/AK4_hasse.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [ARAH_verif1.json](data/ARAH_verif1.json) | [PSI-SIG_Dosir_ArahBaru_ResponsAljabar](docs/PSI-SIG_Dosir_ArahBaru_ResponsAljabar.md) |
| [AUDIT_pruning.json](data/AUDIT_pruning.json) | [PSI-SIG_Tanggapan_KajianReview](docs/PSI-SIG_Tanggapan_KajianReview.md) |
| [AUDIT_struktural.json](data/AUDIT_struktural.json) | [PSI-SIG_Tanggapan_KajianReview](docs/PSI-SIG_Tanggapan_KajianReview.md) |
| [AUDIT_verifikasi.json](data/AUDIT_verifikasi.json) | [PSI-SIG_Tanggapan_KajianReview](docs/PSI-SIG_Tanggapan_KajianReview.md) |
| [B1a_magnitudo.json](data/B1a_magnitudo.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [B1a_ujijatuh.json](data/B1a_ujijatuh.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [B1b_ujijatuh.json](data/B1b_ujijatuh.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [B2_ujijatuh.json](data/B2_ujijatuh.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [BocorKiralitas_baris.json](data/BocorKiralitas_baris.json) | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) |
| [BocorKiralitas_hasil.json](data/BocorKiralitas_hasil.json) | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) |
| [CLIF_ujijatuh.json](data/CLIF_ujijatuh.json) | *(tanpa dokumen, 1 Agu 2026)* |
| [CP_D2_hasil.json](data/CP_D2_hasil.json) | [PSI-SIG_UjiCP_D2_2026-12-19](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) |
| [D2_hasil.json](data/D2_hasil.json) | [PSI-SIG_UjiD2_SatuKerucut_2026-12-17](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) |
| [D2diskret_R1R4.json](data/D2diskret_R1R4.json) | [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) |
| [D2diskret_R6.json](data/D2diskret_R6.json) | [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) |
| [DEG1_hasil.json](data/DEG1_hasil.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [DK1_calib.json](data/DK1_calib.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [DK1_tiga_estimator.json](data/DK1_tiga_estimator.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [EMG1_inti.json](data/EMG1_inti.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [EMG1_kontrol.json](data/EMG1_kontrol.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [EXP1_probe.json](data/EXP1_probe.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [EntropiVakum_hasil.json](data/EntropiVakum_hasil.json) | [PSI-SIG_UjiEntropiVakum_K4_2026-12-17](docs/PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md) |
| [EtaKoplingKuat_K4_hasil.json](data/EtaKoplingKuat_K4_hasil.json) | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) |
| [EtaKoplingKuat_gerbang.json](data/EtaKoplingKuat_gerbang.json) | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) |
| [FotonTautan_K4_hasil.json](data/FotonTautan_K4_hasil.json) | [PSI-SIG_UjiFotonTautan_K4_2026-12-19](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) |
| [FrontLR_D2_hasil.json](data/FrontLR_D2_hasil.json) | [PSI-SIG_UjiFrontLR_D2_2026-12-19](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) |
| [HRW_v3_hasil.json](data/HRW_v3_hasil.json) | [PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17](docs/PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md) |
| [HRW_v4_hasil.json](data/HRW_v4_hasil.json) | [PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17](docs/PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md) |
| [HUB1_konfirmasi.json](data/HUB1_konfirmasi.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [HUB1_scan.json](data/HUB1_scan.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [IDRISY_verif.json](data/IDRISY_verif.json) | [PSI-SIG_Penilaian_MakalahNormaInterferensi](docs/PSI-SIG_Penilaian_MakalahNormaInterferensi.md) |
| [IMG1_probe.json](data/IMG1_probe.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [IsiIR_hasil.json](data/IsiIR_hasil.json) | [PSI-SIG_UjiIsiIR_V1_K4_2026-12-17](docs/PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md) |
| [KJ1_hasil.json](data/KJ1_hasil.json) | [PSI-SIG_ArsitekturDuaPanah_KJ1](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) |
| [KJ1_kalibrasi.json](data/KJ1_kalibrasi.json) | [PSI-SIG_ArsitekturDuaPanah_KJ1](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) |
| [KMR0_benih_K6.json](data/KMR0_benih_K6.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [KMR1_hasil.json](data/KMR1_hasil.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [KMR1_mentah.json](data/KMR1_mentah.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [KMR1_tambahan.json](data/KMR1_tambahan.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [KONF1_bias.json](data/KONF1_bias.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [KONF1_probe.json](data/KONF1_probe.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [KOV_2x2.json](data/KOV_2x2.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [KOV_radius.json](data/KOV_radius.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [KP1_hasil.json](data/KP1_hasil.json) | [PSI-SIG_KP1_KelengkunganPlaket](docs/PSI-SIG_KP1_KelengkunganPlaket.md) |
| [KamusPlanck_hasil.json](data/KamusPlanck_hasil.json) | [PSI-SIG_Kamus_Planck_h_D2_2026-12-17](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md) |
| [KoplingKb_hasil.json](data/KoplingKb_hasil.json) | [PSI-SIG_UjiKoplingKb_K4_2026-12-17](docs/PSI-SIG_UjiKoplingKb_K4_2026-12-17.md) |
| [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [L1_hasil.json](data/L1_hasil.json) | [PSI-SIG_UjiL1_FotonSiklus_2026-12-17](docs/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md) |
| [L1b_hasil.json](data/L1b_hasil.json) | [PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17](docs/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md) |
| [LIV_K4_hasil.json](data/LIV_K4_hasil.json) | [PSI-SIG_LIV_K4_Ramalan](docs/PSI-SIG_LIV_K4_Ramalan.md) |
| [LatarFoton_K4_hasil.json](data/LatarFoton_K4_hasil.json) | [PSI-SIG_UjiLatarFoton_K4_2026-12-19](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) |
| [R1_RhoMax_hasil.json](data/R1_RhoMax_hasil.json) | [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) |
| [R3A_hasil.json](data/R3A_hasil.json) | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) |
| [RE1_tangga.json](data/RE1_tangga.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [RelaksasiDriston2_delta.csv](data/RelaksasiDriston2_delta.csv) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [RelaksasiDriston2_hasil.json](data/RelaksasiDriston2_hasil.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [RelaksasiDriston2_lema78.json](data/RelaksasiDriston2_lema78.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [RelaksasiDriston_delta.csv](data/RelaksasiDriston_delta.csv) | [PSI-SIG_UjiRelaksasiDriston_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) |
| [RelaksasiDriston_hasil.json](data/RelaksasiDriston_hasil.json) | [PSI-SIG_UjiRelaksasiDriston_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) |
| [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [SatuDomain_K4_hasil.json](data/SatuDomain_K4_hasil.json) | [PSI-SIG_UjiSatuDomain_K4_2026-12-19](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) |
| [T1_momen.json](data/T1_momen.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T1_pemandu.json](data/T1_pemandu.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T2_atom.json](data/T2_atom.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [T2_diagnosis.json](data/T2_diagnosis.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [T2c_ujijatuh.json](data/T2c_ujijatuh.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [T2c_ujijatuh_luas.json](data/T2c_ujijatuh_luas.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [T3_UA.json](data/T3_UA.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T3_UB.json](data/T3_UB.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T3_UC.json](data/T3_UC.json) | [PSI-SIG_T3_LemaKovariansi](docs/PSI-SIG_T3_LemaKovariansi.md) |
| [T4_varians.json](data/T4_varians.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T4_varians_v2.json](data/T4_varians_v2.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T6_ujijatuh.json](data/T6_ujijatuh.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [T8_eksponen.json](data/T8_eksponen.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T8_epsc_test.json](data/T8_epsc_test.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [T8_pandeymehta.json](data/T8_pandeymehta.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [TINJ_D_eksak.json](data/TINJ_D_eksak.json) | [Teori_Idris_Tinjauan_Menyeluruh](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| [Teorema31_ujiJatuh.json](data/Teorema31_ujiJatuh.json) | [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md) |
| [U4_intan.json](data/U4_intan.json) | [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md) |
| [UjiMassa_baris.json](data/UjiMassa_baris.json) | [PSI-SIG_UjiMassa_K4_2026-12-17](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) |
| [UjiMassa_hasil.json](data/UjiMassa_hasil.json) | [PSI-SIG_UjiMassa_K4_2026-12-17](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) |
| [adendum1_BocorKiralitas_K4_2026-12-17.json](data/adendum1_BocorKiralitas_K4_2026-12-17.json) | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) |
| [adendum1_RelaksasiDriston2_2026-12-19.json](data/adendum1_RelaksasiDriston2_2026-12-19.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [adendum1_UjiMassa_K4_2026-12-17.json](data/adendum1_UjiMassa_K4_2026-12-17.json) | [PSI-SIG_UjiMassa_K4_2026-12-17](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) |
| [adendum2_BocorKiralitas_K4_2026-12-17.json](data/adendum2_BocorKiralitas_K4_2026-12-17.json) | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) |
| [alpha_Nbesar.json](data/alpha_Nbesar.json) | *(tanpa dokumen, 28 Jul 2026)* |
| [anisotropi_kun.json](data/anisotropi_kun.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [audit_4syarat.json](data/audit_4syarat.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [audit_series.json](data/audit_series.json) | *(tanpa dokumen, 2 Nov 2026)* |
| [batas_fondasi.csv](data/batas_fondasi.csv) | [fondasi_x_propulsion](docs/fondasi_x_propulsion.md), [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [batu5_derive.json](data/batu5_derive.json) | [PSI-SIG_U-Gauge-Batu5_TurunanGrup](docs/PSI-SIG_U-Gauge-Batu5_TurunanGrup.md) |
| [bell_scatter.json](data/bell_scatter.json) | *(tanpa dokumen, 16 Jul 2026)* |
| [bell_tsirelson.json](data/bell_tsirelson.json) | *(tanpa dokumen, 16 Jul 2026)* |
| [cek_deskriptif_InformasiEnergi.json](data/cek_deskriptif_InformasiEnergi.json) | [Telaah_Usulan_InformasiEnergi_2026-12-19](docs/Telaah_Usulan_InformasiEnergi_2026-12-19.md) |
| [cek_setara_padat.json](data/cek_setara_padat.json) | *(tanpa dokumen, 1 Nov 2026)* |
| [cek_urutan_eigsh.json](data/cek_urutan_eigsh.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [celah_kappa4.json](data/celah_kappa4.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [cmb_diffusion.json](data/cmb_diffusion.json) | [PSI-SIG_U-CMB-Tier2-VolumeSpektral](docs/PSI-SIG_U-CMB-Tier2-VolumeSpektral.md) |
| [cmb_full.json](data/cmb_full.json) | [PSI-SIG_U-CMB-Penuh](docs/PSI-SIG_U-CMB-Penuh.md) |
| [cmb_ps.json](data/cmb_ps.json) | [PSI-SIG_U-CMB-GelombangLatar](docs/PSI-SIG_U-CMB-GelombangLatar.md) |
| [cmb_tier3.json](data/cmb_tier3.json) | [PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan](docs/PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan.md) |
| [darkmatter.json](data/darkmatter.json) | *(tanpa dokumen, 19 Jul 2026)* |
| [derivasi_c.json](data/derivasi_c.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [driston_butirwaktu_MT.json](data/driston_butirwaktu_MT.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_c_lightcone.json](data/driston_c_lightcone.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_dispersi_lorentz.json](data/driston_dispersi_lorentz.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [driston_necessity.json](data/driston_necessity.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [fase3_audit.json](data/fase3_audit.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [fase3_lam2_kausal.json](data/fase3_lam2_kausal.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [fermion_gen.json](data/fermion_gen.json) | [PSI-SIG_U-Fermion-Generasi](docs/PSI-SIG_U-Fermion-Generasi.md) |
| [fermion_index.json](data/fermion_index.json) | [PSI-SIG_U-Fermion-Generasi](docs/PSI-SIG_U-Fermion-Generasi.md) |
| [fermion_taste.json](data/fermion_taste.json) | [PSI-SIG_U-Fermion-Generasi](docs/PSI-SIG_U-Fermion-Generasi.md) |
| [friedmann_form.json](data/friedmann_form.json) | [PSI-SIG_U-Friedmann-Form](docs/PSI-SIG_U-Friedmann-Form.md) |
| [fss_dsN.json](data/fss_dsN.json) | [PSI-SIG_U-FSS-DimensiSpektral](docs/PSI-SIG_U-FSS-DimensiSpektral.md) |
| [fss_fit3.json](data/fss_fit3.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [fss_hiperkubik.json](data/fss_hiperkubik.json) | [Naskah_HasilNegatif_DimensiEmergen](docs/Naskah_HasilNegatif_DimensiEmergen.md) |
| [fss_predict_interim.json](data/fss_predict_interim.json) | *(tanpa dokumen, 16 Jul 2026)* |
| [gaya_ent_sweep.json](data/gaya_ent_sweep.json) | [PSI-SIG_U-GayaDriston-vs-Keterjeratan](docs/PSI-SIG_U-GayaDriston-vs-Keterjeratan.md) |
| [gaya_ent_verdict.json](data/gaya_ent_verdict.json) | [PSI-SIG_U-GayaDriston-vs-Keterjeratan](docs/PSI-SIG_U-GayaDriston-vs-Keterjeratan.md) |
| [gerbang_LatarFoton.json](data/gerbang_LatarFoton.json) | [PSI-SIG_UjiLatarFoton_K4_2026-12-19](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) |
| [gerbang_R3A.json](data/gerbang_R3A.json) | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) |
| [gerbang_RelaksasiDriston2.json](data/gerbang_RelaksasiDriston2.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [gerbang_deltaN.json](data/gerbang_deltaN.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_dinamik_wip.json](data/gerbang_dinamik_wip.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_vonis_3titik.json](data/gerbang_vonis_3titik.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [gerbang_vonis_4titik.json](data/gerbang_vonis_4titik.json) | *(tanpa dokumen, 19 Jul 2026)* |
| [gpt2_diag_v2.json](data/gpt2_diag_v2.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [hasil_UjiRV_2026-12-21.json](data/hasil_UjiRV_2026-12-21.json) | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) |
| [hasil_konservatif.csv](data/hasil_konservatif.csv) | [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [hasil_spekulatif.csv](data/hasil_spekulatif.csv) | [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [hiperkubus_uji.json](data/hiperkubus_uji.json) | *(tanpa dokumen, 3 Nov 2026)* |
| [holes_ideal.json](data/holes_ideal.json) | [PSI-SIG_U-DistribusiLubang-Dinamik](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md) |
| [holes_interacting.json](data/holes_interacting.json) | [PSI-SIG_U-DistribusiLubang-Dinamik](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md) |
| [holes_modescan.json](data/holes_modescan.json) | [PSI-SIG_U-DistribusiLubang-Dinamik](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md) |
| [jacobson_result.json](data/jacobson_result.json) | [PSI-SIG_U-Jacobson-Kuantitatif](docs/PSI-SIG_U-Jacobson-Kuantitatif.md) |
| [jarlskog_necessity.json](data/jarlskog_necessity.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [jarlskog_real.json](data/jarlskog_real.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [konstanta_idris.json](data/konstanta_idris.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [konstanta_idris_turunan.json](data/konstanta_idris_turunan.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [kun_KR_height.json](data/kun_KR_height.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [kunci_postulat_revisi_makalah.json](data/kunci_postulat_revisi_makalah.json) | [PSI-SIG_Usulan_Postulat_dari_Sintesis](docs/PSI-SIG_Usulan_Postulat_dari_Sintesis.md) |
| [l20_opt.json](data/l20_opt.json) | [PSI-SIG_U-CDT-L20-OptimasiMurah](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) |
| [materi_exchange.json](data/materi_exchange.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [materi_plus.json](data/materi_plus.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [matter_gauge.json](data/matter_gauge.json) | [PSI-SIG_U-Gauge-Batu4_MateriGauge](docs/PSI-SIG_U-Gauge-Batu4_MateriGauge.md) |
| [meshint_final.json](data/meshint_final.json) | *(tanpa dokumen, 16 Jul 2026)* |
| [metric_robust.json](data/metric_robust.json) | [PSI-SIG_U-FlipTanda-TensorMetrik](docs/PSI-SIG_U-FlipTanda-TensorMetrik.md) |
| [metric_sig.json](data/metric_sig.json) | [PSI-SIG_U-FlipTanda-TensorMetrik](docs/PSI-SIG_U-FlipTanda-TensorMetrik.md) |
| [ml_idris_demo.json](data/ml_idris_demo.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [mmdim_Nbesar.json](data/mmdim_Nbesar.json) | *(tanpa dokumen, 28 Jul 2026)* |
| [multipartite.json](data/multipartite.json) | [PSI-SIG_U-Multipartite-GHZ-W](docs/PSI-SIG_U-Multipartite-GHZ-W.md) |
| [neraca_sejarah.json](data/neraca_sejarah.json) | [Teori_Idris_Tinjauan_Menyeluruh](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| [nonlokal_Nbesar.json](data/nonlokal_Nbesar.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [nonlokal_chunk.json](data/nonlokal_chunk.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [parts_32000.json](data/parts_32000.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [peras_L20.json](data/peras_L20.json) | *(tanpa dokumen, 19 Jul 2026)* |
| [perbandingan_propulsi_x.csv](data/perbandingan_propulsi_x.csv) | [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [perpotongan_Zd.json](data/perpotongan_Zd.json) | [PSI-SIG_ArahBaru_PascaStagnasi](docs/PSI-SIG_ArahBaru_PascaStagnasi.md) |
| [plan_x-propulsion-evaluasi-propulsi-tanpa-pro_4c1bd9d4.json](data/plan_x-propulsion-evaluasi-propulsi-tanpa-pro_4c1bd9d4.json) | *(tanpa dokumen, 31 Okt 2026)* |
| [plan_x-propulsion-konsep-propulsi-baru-dari-k_383b3fe9.json](data/plan_x-propulsion-konsep-propulsi-baru-dari-k_383b3fe9.json) | *(tanpa dokumen, 1 Agu 2026)* |
| [plateau_hier.json](data/plateau_hier.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [plateau_hier_final.json](data/plateau_hier_final.json) | *(tanpa dokumen, 29 Jul 2026)* |
| [pra_registrasi_lever.json](data/pra_registrasi_lever.json) | [PSI-SIG_UjiUlangPlateau_Hierarki](docs/PSI-SIG_UjiUlangPlateau_Hierarki.md) |
| [prereg_AK4.json](data/prereg_AK4.json) | [PSI-SIG_AK4_SignatureLorentzian](docs/PSI-SIG_AK4_SignatureLorentzian.md) |
| [prereg_B1prime.json](data/prereg_B1prime.json) | [PSI-SIG_B1prime_NonKomutativitas](docs/PSI-SIG_B1prime_NonKomutativitas.md) |
| [prereg_B2_heisenberg.json](data/prereg_B2_heisenberg.json) | [PSI-SIG_B2_Heisenberg](docs/PSI-SIG_B2_Heisenberg.md) |
| [prereg_BocorKiralitas_K4_2026-12-17.json](data/prereg_BocorKiralitas_K4_2026-12-17.json) | [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) |
| [prereg_CLIF.json](data/prereg_CLIF.json) | [PSI-SIG_CLIF_SignatureAljabar](docs/PSI-SIG_CLIF_SignatureAljabar.md) |
| [prereg_CP_D2_tahap1_2026-12-19.json](data/prereg_CP_D2_tahap1_2026-12-19.json) | [PSI-SIG_UjiCP_D2_2026-12-19](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) |
| [prereg_CP_D2_tahap1v2_2026-12-19.json](data/prereg_CP_D2_tahap1v2_2026-12-19.json) | [PSI-SIG_UjiCP_D2_2026-12-19](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) |
| [prereg_CP_D2_tahap2_2026-12-19.json](data/prereg_CP_D2_tahap2_2026-12-19.json) | [PSI-SIG_UjiCP_D2_2026-12-19](docs/PSI-SIG_UjiCP_D2_2026-12-19.md) |
| [prereg_D2_satuKerucut_2026-12-17.json](data/prereg_D2_satuKerucut_2026-12-17.json) | [PSI-SIG_UjiD2_SatuKerucut_2026-12-17](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) |
| [prereg_D2diskret_SzegedyHodge_2026-12-17.json](data/prereg_D2diskret_SzegedyHodge_2026-12-17.json) | [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) |
| [prereg_DEG1.json](data/prereg_DEG1.json) | [PSI-SIG_DEG1_DerajatTerbatas](docs/PSI-SIG_DEG1_DerajatTerbatas.md) |
| [prereg_DK1_dimkausal.json](data/prereg_DK1_dimkausal.json) | [PSI-SIG_DK1_DimensiKausal](docs/PSI-SIG_DK1_DimensiKausal.md) |
| [prereg_DindingDomain_K4_tahap1_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1_2026-12-19.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [prereg_DindingDomain_K4_tahap1v2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v2_2026-12-19.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [prereg_DindingDomain_K4_tahap1v3_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v3_2026-12-19.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [prereg_DindingDomain_K4_tahap1v4_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v4_2026-12-19.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [prereg_DindingDomain_K4_tahap2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap2_2026-12-19.json) | [PSI-SIG_UjiDindingDomain_K4_2026-12-19](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) |
| [prereg_EMG1.json](data/prereg_EMG1.json) | [PSI-SIG_EMG1_DimensiEmergen](docs/PSI-SIG_EMG1_DimensiEmergen.md) |
| [prereg_EntropiVakum_K4_2026-12-17.json](data/prereg_EntropiVakum_K4_2026-12-17.json) | [PSI-SIG_UjiEntropiVakum_K4_2026-12-17](docs/PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md) |
| [prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json) | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) |
| [prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json) | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) |
| [prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json) | [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) |
| [prereg_FotonTautan_K4_tahap1_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1_2026-12-19.json) | [PSI-SIG_UjiFotonTautan_K4_2026-12-19](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) |
| [prereg_FotonTautan_K4_tahap1v2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1v2_2026-12-19.json) | [PSI-SIG_UjiFotonTautan_K4_2026-12-19](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) |
| [prereg_FotonTautan_K4_tahap2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap2_2026-12-19.json) | [PSI-SIG_UjiFotonTautan_K4_2026-12-19](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) |
| [prereg_FrontLR_D2_tahap1_2026-12-19.json](data/prereg_FrontLR_D2_tahap1_2026-12-19.json) | [PSI-SIG_UjiFrontLR_D2_2026-12-19](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) |
| [prereg_FrontLR_D2_tahap1v2_2026-12-19.json](data/prereg_FrontLR_D2_tahap1v2_2026-12-19.json) | [PSI-SIG_UjiFrontLR_D2_2026-12-19](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) |
| [prereg_FrontLR_D2_tahap2_2026-12-19.json](data/prereg_FrontLR_D2_tahap2_2026-12-19.json) | [PSI-SIG_UjiFrontLR_D2_2026-12-19](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md) |
| [prereg_HRW_v3_D2diskret_2026-12-17.json](data/prereg_HRW_v3_D2diskret_2026-12-17.json) | [PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17](docs/PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md) |
| [prereg_HRW_v4_D2_kotakBesar_2026-12-17.json](data/prereg_HRW_v4_D2_kotakBesar_2026-12-17.json) | [PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17](docs/PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md) |
| [prereg_HUB1.json](data/prereg_HUB1.json) | [PSI-SIG_HUB1_TigaSyarat](docs/PSI-SIG_HUB1_TigaSyarat.md) |
| [prereg_IsiIR_V1_K4_2026-12-17.json](data/prereg_IsiIR_V1_K4_2026-12-17.json) | [PSI-SIG_UjiIsiIR_V1_K4_2026-12-17](docs/PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md) |
| [prereg_KAP.json](data/prereg_KAP.json) | *(tanpa dokumen, 1 Agu 2026)* |
| [prereg_KJ1.json](data/prereg_KJ1.json) | [PSI-SIG_ArsitekturDuaPanah_KJ1](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md) |
| [prereg_KMR1.json](data/prereg_KMR1.json) | [PSI-SIG_KMR1_MemoriKemiringan](docs/PSI-SIG_KMR1_MemoriKemiringan.md) |
| [prereg_KOV.json](data/prereg_KOV.json) | [PSI-SIG_KOV_KovarianSejati](docs/PSI-SIG_KOV_KovarianSejati.md) |
| [prereg_KP1.json](data/prereg_KP1.json) | [PSI-SIG_KP1_KelengkunganPlaket](docs/PSI-SIG_KP1_KelengkunganPlaket.md) |
| [prereg_KamusPlanck_D2_2026-12-17.json](data/prereg_KamusPlanck_D2_2026-12-17.json) | [PSI-SIG_Kamus_Planck_h_D2_2026-12-17](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md) |
| [prereg_KoplingKb_K4_2026-12-17.json](data/prereg_KoplingKb_K4_2026-12-17.json) | [PSI-SIG_UjiKoplingKb_K4_2026-12-17](docs/PSI-SIG_UjiKoplingKb_K4_2026-12-17.md) |
| [prereg_KoplingKuat_K4_tahap1_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1_2026-12-18.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [prereg_KoplingKuat_K4_tahap2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap2_2026-12-18.json) | [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) |
| [prereg_L1_fotonSiklus_2026-12-17.json](data/prereg_L1_fotonSiklus_2026-12-17.json) | [PSI-SIG_UjiL1_FotonSiklus_2026-12-17](docs/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md) |
| [prereg_L1b_anisotropiFoton_2026-12-17.json](data/prereg_L1b_anisotropiFoton_2026-12-17.json) | [PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17](docs/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md) |
| [prereg_L1c_bukti_pemisah_a4_2026-12-17.json](data/prereg_L1c_bukti_pemisah_a4_2026-12-17.json) | [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md) |
| [prereg_LIV_K4.json](data/prereg_LIV_K4.json) | [PSI-SIG_LIV_K4_Ramalan](docs/PSI-SIG_LIV_K4_Ramalan.md) |
| [prereg_LatarFoton_K4_tahap1_2026-12-19.json](data/prereg_LatarFoton_K4_tahap1_2026-12-19.json) | [PSI-SIG_UjiLatarFoton_K4_2026-12-19](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) |
| [prereg_LatarFoton_K4_tahap2_2026-12-19.json](data/prereg_LatarFoton_K4_tahap2_2026-12-19.json) | [PSI-SIG_UjiLatarFoton_K4_2026-12-19](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) |
| [prereg_R1_RhoMax_tahap1_2026-12-19.json](data/prereg_R1_RhoMax_tahap1_2026-12-19.json) | [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) |
| [prereg_R1_RhoMax_tahap2_2026-12-19.json](data/prereg_R1_RhoMax_tahap2_2026-12-19.json) | [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) |
| [prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json) | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) |
| [prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json) | [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) |
| [prereg_RE1_reembed.json](data/prereg_RE1_reembed.json) | [PSI-SIG_RE1_BuangReembed](docs/PSI-SIG_RE1_BuangReembed.md) |
| [prereg_RelaksasiDriston2_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap1_2026-12-19.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [prereg_RelaksasiDriston2_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap2_2026-12-19.json) | [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) |
| [prereg_RelaksasiDriston_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston_tahap1_2026-12-19.json) | [PSI-SIG_UjiRelaksasiDriston_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) |
| [prereg_RelaksasiDriston_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston_tahap2_2026-12-19.json) | [PSI-SIG_UjiRelaksasiDriston_2026-12-19](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) |
| [prereg_SINT.json](data/prereg_SINT.json) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [prereg_SINT_T5b.json](data/prereg_SINT_T5b.json) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [prereg_SINT_T5c.json](data/prereg_SINT_T5c.json) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [prereg_SINT_T6.json](data/prereg_SINT_T6.json) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [prereg_SatuDomain_K4_tahap1_2026-12-19.json](data/prereg_SatuDomain_K4_tahap1_2026-12-19.json) | [PSI-SIG_UjiSatuDomain_K4_2026-12-19](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) |
| [prereg_SatuDomain_K4_tahap2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2_2026-12-19.json) | [PSI-SIG_UjiSatuDomain_K4_2026-12-19](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) |
| [prereg_SatuDomain_K4_tahap2v2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2v2_2026-12-19.json) | [PSI-SIG_UjiSatuDomain_K4_2026-12-19](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) |
| [prereg_T1_BS.json](data/prereg_T1_BS.json) | [PSI-SIG_T1_LimitLokalKun](docs/PSI-SIG_T1_LimitLokalKun.md) |
| [prereg_T2_atom.json](data/prereg_T2_atom.json) | [PSI-SIG_T2_KetiadaanAtom](docs/PSI-SIG_T2_KetiadaanAtom.md) |
| [prereg_T2c_dikotomi.json](data/prereg_T2c_dikotomi.json) | [PSI-SIG_T2c_DikotomiAutomorfisme](docs/PSI-SIG_T2c_DikotomiAutomorfisme.md) |
| [prereg_T3_kovariansi.json](data/prereg_T3_kovariansi.json) | [PSI-SIG_T3_LemaKovariansi](docs/PSI-SIG_T3_LemaKovariansi.md) |
| [prereg_T4_konsentrasi.json](data/prereg_T4_konsentrasi.json) | [PSI-SIG_T4_KonsentrasiDs](docs/PSI-SIG_T4_KonsentrasiDs.md) |
| [prereg_T6_parameter_orde.json](data/prereg_T6_parameter_orde.json) | [PSI-SIG_T6_ParameterOrde](docs/PSI-SIG_T6_ParameterOrde.md) |
| [prereg_T8_pandeymehta.json](data/prereg_T8_pandeymehta.json) | [PSI-SIG_T8_TeoremaA_PandeyMehta](docs/PSI-SIG_T8_TeoremaA_PandeyMehta.md) |
| [prereg_TINJ_D.json](data/prereg_TINJ_D.json) | [Teori_Idris_Tinjauan_Menyeluruh](docs/Teori_Idris_Tinjauan_Menyeluruh.md) |
| [prereg_Teorema31_ujiJatuh_2026-12-17.json](data/prereg_Teorema31_ujiJatuh_2026-12-17.json) | [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md) |
| [prereg_UjiMassa_K4_2026-12-17.json](data/prereg_UjiMassa_K4_2026-12-17.json) | [PSI-SIG_UjiMassa_K4_2026-12-17](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md) |
| [prereg_UjiRV_ReplikasiUlasan_2026-12-21.json](data/prereg_UjiRV_ReplikasiUlasan_2026-12-21.json) | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) |
| [prereg_UjiRV_tahap2_TidakButa_2026-12-21.json](data/prereg_UjiRV_tahap2_TidakButa_2026-12-21.json) | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) |
| [prereg_anisotropi_z2.json](data/prereg_anisotropi_z2.json) | [PSI-SIG_UjiAnisotropi_z2_Vonis](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) |
| [prereg_anisotropi_z2_revisi_kun.json](data/prereg_anisotropi_z2_revisi_kun.json) | [PSI-SIG_UjiAnisotropi_z2_Vonis](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md) |
| [prereg_girth_nilpoten2_K4.json](data/prereg_girth_nilpoten2_K4.json) | [Telaah_Menyeluruh_Teori_Idris_2026-12-17](docs/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md) |
| [prereg_ruteD_lam2puncak.json](data/prereg_ruteD_lam2puncak.json) | [PSI-SIG_RuteD_Lam2Puncak](docs/PSI-SIG_RuteD_Lam2Puncak.md) |
| [prereg_serangan1_kriteria_fase.json](data/prereg_serangan1_kriteria_fase.json) | [PSI-SIG_Serangan1_KriteriaFase](docs/PSI-SIG_Serangan1_KriteriaFase.md) |
| [prereg_serangan2_rasio_massa.json](data/prereg_serangan2_rasio_massa.json) | [PSI-SIG_Serangan2_RasioMassa](docs/PSI-SIG_Serangan2_RasioMassa.md) |
| [prereg_serangan3_H1.json](data/prereg_serangan3_H1.json) | [PSI-SIG_Serangan3_H1](docs/PSI-SIG_Serangan3_H1.md) |
| [q4_generic.json](data/q4_generic.json) | [PSI-SIG_U-Multipartite-Q4](docs/PSI-SIG_U-Multipartite-Q4.md) |
| [r3kb_tradeoff.json](data/r3kb_tradeoff.json) | *(tanpa dokumen, 16 Jul 2026)* |
| [relax_2arm_final.json](data/relax_2arm_final.json) | [PSI-SIG_Histeresis_DuaCabang_L20](docs/PSI-SIG_Histeresis_DuaCabang_L20.md), [PSI-SIG_Serangan1_KriteriaFase](docs/PSI-SIG_Serangan1_KriteriaFase.md) |
| [relax_regular_L12.json](data/relax_regular_L12.json) | *(tanpa dokumen, 20 Jul 2026)* |
| [relax_regular_L16.json](data/relax_regular_L16.json) | *(tanpa dokumen, 20 Jul 2026)* |
| [ruteD_lam2.json](data/ruteD_lam2.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [ruteD_link.json](data/ruteD_link.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [ruteD_vonis.json](data/ruteD_vonis.json) | *(tanpa dokumen, 31 Jul 2026)* |
| [saringan_fase0_X-Propulsion.csv](data/saringan_fase0_X-Propulsion.csv) | [piagam_X-Propulsion](docs/piagam_X-Propulsion.md) |
| [serangan1_hasil.json](data/serangan1_hasil.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan2_hasil.json](data/serangan2_hasil.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan2_null.json](data/serangan2_null.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_degen.json](data/serangan3_degen.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_epsc.json](data/serangan3_epsc.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_epsc_noise.json](data/serangan3_epsc_noise.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_irregular.json](data/serangan3_irregular.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_kuhn.json](data/serangan3_kuhn.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [serangan3_vonis.json](data/serangan3_vonis.json) | *(tanpa dokumen, 30 Jul 2026)* |
| [sig_T3_rezim.csv](data/sig_T3_rezim.csv) | [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T6_variational.csv](data/sig_T6_variational.csv) | [PSI-SIG_T6_seleksi_variasional](docs/PSI-SIG_T6_seleksi_variasional.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sig_T7_intersection.csv](data/sig_T7_intersection.csv) | [Teori_Idris_Mengapa_4](docs/Teori_Idris_Mengapa_4.md) |
| [sig_T7b_graph_families.csv](data/sig_T7b_graph_families.csv) | [Teori_Idris_Mengapa_4](docs/Teori_Idris_Mengapa_4.md) |
| [sig_T8_selection_flow.csv](data/sig_T8_selection_flow.csv) | [PSI-SIG_T8_seleksi_dinamis](docs/PSI-SIG_T8_seleksi_dinamis.md) |
| [sig_validasi_hasil.csv](data/sig_validasi_hasil.csv) | [PSI-SIG_T3_temuan](docs/PSI-SIG_T3_temuan.md), [PSI-SIG_T4_4manifold_formal](docs/PSI-SIG_T4_4manifold_formal.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md) |
| [sm_gauge.json](data/sm_gauge.json) | [PSI-SIG_U-Gauge-ModelStandar](docs/PSI-SIG_U-Gauge-ModelStandar.md) |
| [static_ruler.json](data/static_ruler.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [su2_mc.json](data/su2_mc.json) | [PSI-SIG_U-Gauge-Batu3_SU2](docs/PSI-SIG_U-Gauge-Batu3_SU2.md) |
| [su3_mc.json](data/su3_mc.json) | [PSI-SIG_U-Gauge-SU3_Warna](docs/PSI-SIG_U-Gauge-SU3_Warna.md) |
| [su3_struct.json](data/su3_struct.json) | [PSI-SIG_U-Gauge-SU3_Warna](docs/PSI-SIG_U-Gauge-SU3_Warna.md) |
| [temuan_numerik.json](data/temuan_numerik.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [toe_comparison.csv](data/toe_comparison.csv) | [PSI-SIG_Analisis_Kerangka_Lain](docs/PSI-SIG_Analisis_Kerangka_Lain.md) |
| [torus_koreksi.json](data/torus_koreksi.json) | *(tanpa dokumen, 27 Nov 2026)* |
| [u1_gauge.json](data/u1_gauge.json) | [PSI-SIG_U-Gauge-Batu3_SU2](docs/PSI-SIG_U-Gauge-Batu3_SU2.md) |
| [ucdt_L16_harvest.json](data/ucdt_L16_harvest.json) | [PSI-SIG_U-CDT-Nbesar_Panen_L16](docs/PSI-SIG_U-CDT-Nbesar_Panen_L16.md) |
| [uji_makalah_seleksi.json](data/uji_makalah_seleksi.json) | [PSI-SIG_Dosir_MakalahPSI_v1](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) |
| [verifikasi_terobosan2.json](data/verifikasi_terobosan2.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [verifikasi_terobosan3.json](data/verifikasi_terobosan3.json) | *(tanpa dokumen, 18 Jul 2026)* |
| [vonis_titik_gagal.csv](data/vonis_titik_gagal.csv) | [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [vps_l20_snap2.json](data/vps_l20_snap2.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [vps_l20_snap3_final.json](data/vps_l20_snap3_final.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [vps_mi_combined.json](data/vps_mi_combined.json) | *(tanpa dokumen, 17 Jul 2026)* |
| [waktu_lokal.json](data/waktu_lokal.json) | [PSI-SIG_U-WaktuLokal-JembatanGravitasi](docs/PSI-SIG_U-WaktuLokal-JembatanGravitasi.md) |
| [wpd.json](data/wpd.json) | [PSI-SIG_U-Dualisme-GelombangPartikel](docs/PSI-SIG_U-Dualisme-GelombangPartikel.md) |
| [z2gauge.json](data/z2gauge.json) | [PSI-SIG_Analisis_BukuKripto_Z2Gauge](docs/PSI-SIG_Analisis_BukuKripto_Z2Gauge.md) |

### 4.3 Kode (`kode/`)

| berkas | dirujuk oleh |
|---|---|
| [PSI-SIG_R4_Kesatuan.tex](kode/PSI-SIG_R4_Kesatuan.tex) | *(tanpa dokumen, 13 Jul 2026)* |
| [ab_test.py](kode/ab_test.py) | [PSI-SIG_Numba_Profiling_MC](docs/PSI-SIG_Numba_Profiling_MC.md) |
| [analisis_kmr1.py](kode/analisis_kmr1.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [analisis_tambahan.py](kode/analisis_tambahan.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [build_dosir_kmr1.py](kode/build_dosir_kmr1.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [build_dosir_sint.py](kode/build_dosir_sint.py) | *(tanpa dokumen, 28 Okt 2026)* |
| [build_fig_sint.py](kode/build_fig_sint.py) | *(tanpa dokumen, 28 Okt 2026)* |
| [build_graph3d.py](kode/build_graph3d.py) | *(tanpa dokumen)* |
| [build_index.py](kode/build_index.py) | *(tanpa dokumen)* |
| [build_naskah_negatif.py](kode/build_naskah_negatif.py) | *(tanpa dokumen, 3 Nov 2026)* |
| [build_readme_assets.py](kode/build_readme_assets.py) | *(tanpa dokumen, 2 Des 2026)* |
| [cek_urutan_eigsh.py](kode/cek_urutan_eigsh.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [cprofile_mc.py](kode/cprofile_mc.py) | [PSI-SIG_Numba_Profiling_MC](docs/PSI-SIG_Numba_Profiling_MC.md) |
| [dinamika_J.py](kode/dinamika_J.py) | *(tanpa dokumen, 27 Okt 2026)* |
| [estimator_walk_sub.py](kode/estimator_walk_sub.py) | [PSI-SIG_Analisis_Terobosan_Utang](docs/PSI-SIG_Analisis_Terobosan_Utang.md), [PSI-SIG_Analisis_Terobosan_Utang(1)](docs/PSI-SIG_Analisis_Terobosan_Utang%281%29.md), [PSI-SIG_Analisis_Terobosan_Utang(2)](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) |
| [fig_kmr1.py](kode/fig_kmr1.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [fig_liv_k4.py](kode/fig_liv_k4.py) | [PSI-SIG_LIV_K4_Ramalan](docs/PSI-SIG_LIV_K4_Ramalan.md) |
| [gpt2_diag_v2.py](kode/gpt2_diag_v2.py) | *(tanpa dokumen, 18 Jul 2026)* |
| [idrisy_numerik.py](kode/idrisy_numerik.py) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [isotropi.py](kode/isotropi.py) | *(tanpa dokumen, 27 Okt 2026)* |
| [jalankan_L20.py](kode/jalankan_L20.py) | [CATATAN_README_lama](docs/CATATAN_README_lama.md) |
| [jarlskog_real.py](kode/jarlskog_real.py) | [PSI-SIG_Analisis_Terobosan_Utang(2)](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) |
| [jarlskog_toy.py](kode/jarlskog_toy.py) | [PSI-SIG_Analisis_Terobosan_Utang(1)](docs/PSI-SIG_Analisis_Terobosan_Utang%281%29.md), [PSI-SIG_U-Jarlskog-Cacah3-G1](docs/PSI-SIG_U-Jarlskog-Cacah3-G1.md), [PSI-SIG_Analisis_Terobosan_Utang(2)](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md) |
| [kecepatan.py](kode/kecepatan.py) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [kristal_k4](kode/kristal_k4) | [Arsip_Kode_Data_FaseDesember_2026-12-20](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md) |
| [liv_k4.py](kode/liv_k4.py) | [PSI-SIG_LIV_K4_Ramalan](docs/PSI-SIG_LIV_K4_Ramalan.md) |
| [papan_skor_neraca_gen.py](kode/papan_skor_neraca_gen.py) | [Arsip_Kode_Data_FaseDesember_2026-12-20](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md) |
| [petajalan_gen.py](kode/petajalan_gen.py) | *(tanpa dokumen, 18 Jul 2026)* |
| [planck.py](kode/planck.py) | [PSI-SIG_Usulan_Postulat_dari_Sintesis](docs/PSI-SIG_Usulan_Postulat_dari_Sintesis.md) |
| [psi_jembatan.py](kode/psi_jembatan.py) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [run_kmr1.py](kode/run_kmr1.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [run_ucdt_meshint.py](kode/run_ucdt_meshint.py) | *(tanpa dokumen, 16 Jul 2026)* |
| [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py) | [PSI-SIG_U-CDT-Nbesar_SIAP](docs/PSI-SIG_U-CDT-Nbesar_SIAP.md), [PSI-SIG_Spek_VPS_U-CDT-Nbesar](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md), [PSI-SIG_Setup_VPS_RemoteCompute](docs/PSI-SIG_Setup_VPS_RemoteCompute.md), [PSI-SIG_U-CDT-Nbesar_Panen_L16](docs/PSI-SIG_U-CDT-Nbesar_Panen_L16.md), [PSI-SIG_U-CDT-L20-OptimasiMurah](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) |
| [scorecard_gen.py](kode/scorecard_gen.py) | *(tanpa dokumen, 18 Jul 2026)* |
| [selesai_kun_padat.py](kode/selesai_kun_padat.py) | *(tanpa dokumen, 1 Nov 2026)* |
| [static_ruler.py](kode/static_ruler.py) | *(tanpa dokumen, 17 Jul 2026)* |
| [t5b.py](kode/t5b.py) | [PSI-SIG_Usulan_Postulat_dari_Sintesis](docs/PSI-SIG_Usulan_Postulat_dari_Sintesis.md) |
| [t5c.py](kode/t5c.py) | *(tanpa dokumen, 28 Okt 2026)* |
| [t6.py](kode/t6.py) | *(tanpa dokumen, 28 Okt 2026)* |
| [tifpy_L20.py](kode/tifpy_L20.py) | [CATATAN_README_lama](docs/CATATAN_README_lama.md) |
| [tifpy_generative.py](kode/tifpy_generative.py) | [PSI-SIG_T8_generatif](docs/PSI-SIG_T8_generatif.md), [PSI-SIG_T8b_generalisasi](docs/PSI-SIG_T8b_generalisasi.md), [PSI-SIG_Info_Energi](docs/PSI-SIG_Info_Energi.md), [PSI-SIG_T8c_obstruksi3D](docs/PSI-SIG_T8c_obstruksi3D.md), [PSI-SIG_T8d_intrinsik](docs/PSI-SIG_T8d_intrinsik.md), [PSI-SIG_Ikhtisar_Master](docs/PSI-SIG_Ikhtisar_Master.md), [PSI-SIG_Penjelasan_Populer_R3j](docs/PSI-SIG_Penjelasan_Populer_R3j.md), [PSI-SIG_Formalisme_Gravitasi](docs/PSI-SIG_Formalisme_Gravitasi.md), [PSI-SIG_Ranah_Kuantum](docs/PSI-SIG_Ranah_Kuantum.md), [PSI-SIG_U-CDT-4D](docs/PSI-SIG_U-CDT-4D.md), [PSI-SIG_Spek_VPS_U-CDT-Nbesar](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md), [PSI-SIG_Setup_VPS_RemoteCompute](docs/PSI-SIG_Setup_VPS_RemoteCompute.md) |
| [tifpy_kuhn.py](kode/tifpy_kuhn.py) | [PSI-SIG_T4_4manifold_formal](docs/PSI-SIG_T4_4manifold_formal.md), [PSI-SIG_T6_seleksi_variasional](docs/PSI-SIG_T6_seleksi_variasional.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md), [PSI-SIG_T6_variasional](docs/PSI-SIG_T6_variasional.md), [PSI-SIG_T6b_penyelundupan](docs/PSI-SIG_T6b_penyelundupan.md), [PSI-SIG_Ikhtisar_Master](docs/PSI-SIG_Ikhtisar_Master.md), [PSI-SIG_Spek_VPS_U-CDT-Nbesar](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md), [PSI-SIG_Setup_VPS_RemoteCompute](docs/PSI-SIG_Setup_VPS_RemoteCompute.md) |
| [tifpy_meshint.py](kode/tifpy_meshint.py) | [PSI-SIG_U-CDT-L20-OptimasiMurah](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md) |
| [tifpy_meshint_set.py](kode/tifpy_meshint_set.py) | [PSI-SIG_Numba_Profiling_MC](docs/PSI-SIG_Numba_Profiling_MC.md) |
| [tifpy_simplicial.py](kode/tifpy_simplicial.py) | [PSI-SIG_T3b_temuan](docs/PSI-SIG_T3b_temuan.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md), [PSI-SIG_Ikhtisar_Master](docs/PSI-SIG_Ikhtisar_Master.md), [PSI-SIG_Spek_VPS_U-CDT-Nbesar](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md), [PSI-SIG_Setup_VPS_RemoteCompute](docs/PSI-SIG_Setup_VPS_RemoteCompute.md) |
| [tifpy_spectral.py](kode/tifpy_spectral.py) | [PSI-SIG_T3_temuan](docs/PSI-SIG_T3_temuan.md), [PSI-SIG_T4_4manifold_formal](docs/PSI-SIG_T4_4manifold_formal.md), [PSI-SIG_T5_seleksi_dimensi](docs/PSI-SIG_T5_seleksi_dimensi.md), [PSI-SIG_T5b_seleksi_lanjut](docs/PSI-SIG_T5b_seleksi_lanjut.md), [PSI-SIG_T6_seleksi_variasional](docs/PSI-SIG_T6_seleksi_variasional.md), [Teori_Idris_Status_v1](docs/Teori_Idris_Status_v1.md), [PSI-SIG_T6_variasional](docs/PSI-SIG_T6_variasional.md), [PSI-SIG_T6b_penyelundupan](docs/PSI-SIG_T6b_penyelundupan.md), [PSI-SIG_T7_entropik](docs/PSI-SIG_T7_entropik.md), [PSI-SIG_Planck](docs/PSI-SIG_Planck.md), [PSI-SIG_T8_generatif](docs/PSI-SIG_T8_generatif.md), [PSI-SIG_T8b_generalisasi](docs/PSI-SIG_T8b_generalisasi.md), [PSI-SIG_T8c_obstruksi3D](docs/PSI-SIG_T8c_obstruksi3D.md), [PSI-SIG_T8d_intrinsik](docs/PSI-SIG_T8d_intrinsik.md), [PSI-SIG_Spek_VPS_U-CDT-Nbesar](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md), [PSI-SIG_Setup_VPS_RemoteCompute](docs/PSI-SIG_Setup_VPS_RemoteCompute.md) |
| [torus_koreksi.py](kode/torus_koreksi.py) | *(tanpa dokumen, 27 Nov 2026)* |
| [uji_L20.ipynb](kode/uji_L20.ipynb) | [CATATAN_README_lama](docs/CATATAN_README_lama.md) |
| [uji_hiperbolik.py](kode/uji_hiperbolik.py) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [uji_nonlokal_Nbesar.py](kode/uji_nonlokal_Nbesar.py) | *(tanpa dokumen, 29 Jul 2026)* |
| [uji_nonlokal_chunk.py](kode/uji_nonlokal_chunk.py) | *(tanpa dokumen, 29 Jul 2026)* |
| [uji_plateau_hier.py](kode/uji_plateau_hier.py) | *(tanpa dokumen, 29 Jul 2026)* |
| [uji_rv_relaksasi.py](kode/uji_rv_relaksasi.py) | [PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md) |
| [uji_siegel.py](kode/uji_siegel.py) | [PSI-SIG_Penilaian_MakalahSintesis](docs/PSI-SIG_Penilaian_MakalahSintesis.md) |
| [validate_meshint.py](kode/validate_meshint.py) | *(tanpa dokumen, 16 Jul 2026)* |
| [verif_fondasi.py](kode/verif_fondasi.py) | [fondasi_x_propulsion](docs/fondasi_x_propulsion.md), [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [verif_konservatif.py](kode/verif_konservatif.py) | [jalur_konservatif_x_propulsion](docs/jalur_konservatif_x_propulsion.md), [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [verif_spekulatif.py](kode/verif_spekulatif.py) | [jalur_spekulatif_x_propulsion](docs/jalur_spekulatif_x_propulsion.md), [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [verif_x_propulsion.py](kode/verif_x_propulsion.py) | [naskah_x_propulsion](docs/naskah_x_propulsion.md) |
| [verifikasi_idrisy.py](kode/verifikasi_idrisy.py) | [PSI-SIG_Penilaian_MakalahNormaInterferensi](docs/PSI-SIG_Penilaian_MakalahNormaInterferensi.md) |
| [waktu_idrisy.py](kode/waktu_idrisy.py) | *(tanpa dokumen, 27 Okt 2026)* |

## 5. Konvensi nama berkas dan kode uji

| awalan atau pola | arti | contoh |
|---|---|---|
| `PSI-SIG_T1`–`T8` (Juli awal) | seri uji fondasi: aturan tumbuh (T3), uji 4-manifold (T4), seleksi dimensi statik/variasional/entropik/dinamis (T5–T8) | `PSI-SIG_T5_seleksi_dimensi.md` |
| `PSI-SIG_T1_`…`T8_TeoremaA` (akhir Juli) | seri teorema keluarga kun (Program Analitik): limit lokal, atom, kovariansi, konsentrasi, parameter orde, Teorema A — kode sama, seri berbeda | `PSI-SIG_T2_KetiadaanAtom.md` |
| `R3a`–`R3k`, `R3WHI` | jembatan Lorentzian: kerucut cahaya, foliasi, flip Delaunay/Pachner, persamaan Einstein | `PSI-SIG_R3g_3plus1.md` |
| `R4`, `R4a`–`R4c` | program ranah kuantum: uniter, Born, statistik spektral | `PSI-SIG_R4b_born.md` |
| `R5`, `U-R5+`, `U-R5++` | gravitasi kuantum dan graviton | `PSI-SIG_U-R5++c_PropagatorSpin2.md` |
| `U-<Nama>`, `U<n>` | pelunasan butir Daftar Utang ToE dengan nama yang sama | `PSI-SIG_U-Gauge-SU3_Warna.md` |
| `Serangan…`, `Uji…` | serangan terarah pada satu utang atau uji vonis | `PSI-SIG_Serangan3_H1.md` |
| `KMR1`, `KOV`, `KP1`, `DEG1`, `DK1`, `EMG1`, `HUB1`, `AK4`, `RE1`, `CLIF`, `KJ1`, `B1′`, `B2` | uji ber-pra-registrasi pasca 30 Juli (lihat §3) | `PSI-SIG_DK1_DimensiKausal.md` |
| `<KODE>_bukti.md` | bukti manual yang ditulis sebelum komputasi | `docs/CLIF_bukti.md` |
| `Dosir_…` | dosir penilaian atau dosir arah (bukan hasil uji) | `PSI-SIG_Dosir_MakalahPSI_v1.md` |
| `Analisis_…`, `Temuan_…`, `dosir-…` | kajian pustaka; akhiran `_TIDAK` = vonis tidak membantu | `PSI-SIG_Analisis_Khumalo_TIDAK.md` |
| `Pemetaan_A`–`E` | pemetaan teorema baku ke klaim SIG (Chung, Stone, Tsirelson, Sylvester, Fadell–Neuwirth) | `PSI-SIG_Pemetaan_C_Tsirelson.md` |
| `Driston_…` | hipotesis Driston: wadah I+E, panah waktu, kosmologi | `PSI-SIG_Driston_PanahWaktu.md` |
| `Teori_Idris_…` | naskah tingkat program (makalah-master, tinjauan, narasi) | `Teori_Idris_Tinjauan_Menyeluruh.md` |
| `data/prereg_<KODE>.json` | pra-registrasi beku; `data/<KODE>_*.json` hasilnya | `data/prereg_KJ1.json` |
| `figur/<KODE>_vonis.png` | figur vonis uji, keterangan metode di dalam gambar | `figur/KJ1_vonis.png` |
| `kode/tifpy_*.py` | modul inti prototipe tifpy | `kode/tifpy_generative.py` |

Catatan: `PSI-SIG_Analisis_Terobosan_Utang.md`, `…(1).md`, dan `…(2).md` adalah versi berbeda dari dokumen yang sama. Sekitar 94 dokumen lama memuat penanda gambar lingkungan kerja lama (`{{artifact:…}}`, path `/Users/syams/.claude-science/…`); figurnya tersedia di `figur/` dan tertaut dari indeks ini.

## 6. Pemeriksaan kelengkapan

- Dokumen di `docs/` tanpa entri TIME_LINE: 0
- Berkas figur/data/kode/makalah yang tidak tertaut sama sekali: 0
- Dokumen tanpa topik (masuk Lain-lain): 0

