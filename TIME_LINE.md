# Garis Waktu Teori Idris I

Dokumen ini mencatat urutan pekerjaan dan pengujian Teori Idris — Postulat Supremasi Informasi (PSI) yang diformalkan sebagai Graf Informasi Spektral (SIG) — dari sesi pertama pada 10 Juli 2026 sampai 19 Desember 2026. Repositori ini berisi 327 dokumen Markdown, 5 PDF, 269 figur, 59 berkas kode, dan 254 berkas data, termasuk 86 pra-registrasi dan adendum beku; setiap entri menautkan dokumen, figur, skrip, dan datanya.

Status setiap entri adalah status pada tanggal itu, sebagaimana tertulis di dokumennya. Beberapa klaim kemudian dikoreksi atau dibalik oleh uji yang lebih ketat. Entri seperti itu diberi *catatan kemudian*, dan koreksinya dirangkum di bagian [Koreksi dan pembalikan](#koreksi).

| label | arti |
|---|---|
| LOLOS | hipotesis atau prediksi yang diuji terpenuhi |
| GUGUR | hipotesis difalsifikasi atau uji gagal |
| SEBAGIAN | satu hipotesis memenuhi sebagian syaratnya |
| CAMPURAN | beberapa sub-hipotesis dalam satu dokumen mendapat vonis berbeda |
| TAK-TERPUTUSKAN | data tidak cukup untuk memutuskan |
| TERKONFIRMASI | verifikasi ulang atas klaim yang sudah ada berhasil |
| KOREKSI | dokumen terutama mencabut atau mengoreksi klaim sebelumnya |
| RANCANGAN | rencana, pra-registrasi, atau bukti manual sebelum komputasi |
| KAJIAN | kajian pustaka, penilaian dokumen, atau penjelasan |
| NASKAH | sintesis, ikhtisar, atau makalah yang memuat banyak klaim |
| DOKUMEN-MASTER | makalah-master, neraca falsifikasi, daftar utang, dan daftar tokoh |

## Tonggak utama

- **10 Juli 2026** — Fondasi PSI/SIG dirumuskan. Estimator dimensi spektral divalidasi pada kisi berdimensi diketahui (T4), dan aturan tumbuh deterministik pertama gagal menghasilkan ruang berdimensi stabil (T3). — [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md) · [PSI-SIG_T4_4manifold_formal.md](docs/PSI-SIG_T4_4manifold_formal.md) · [PSI-SIG_T3_temuan.md](docs/PSI-SIG_T3_temuan.md)
- **11 Juli 2026** — Makalah-master dimulai, dan buku Teori Idris masuk arsip. — [Teori_Idris_Makalah.md](docs/Teori_Idris_Makalah.md) · [Teori-Idris.pdf](makalah/Teori-Idris.pdf)
- **13 Juli 2026** — Daftar Utang dan papan skor dimulai. — [PSI-SIG_Daftar_Utang_ToE.md](docs/PSI-SIG_Daftar_Utang_ToE.md) · [toe_scorecard.png](figur/toe_scorecard.png)
- **19 Juli 2026** — Daftar Falsifikasi dimulai; versi tercacah pertamanya memuat 9 entri lolos dan 13 difalsifikasi dari 36 entri. Uji penentu L = 20 untuk Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 dirancang. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · [PSI-SIG_Algoritma_Uji_L20_MonteCarlo.md](docs/PSI-SIG_Algoritma_Uji_L20_MonteCarlo.md)
- **28 Juli 2026** — Aksi lokal S_BD − γ₀ r_AB^α gugur pada lever N ≤ 24.000; γ₀ hanyut −28% (A27). — [PSI-SIG_UjiAlphaNbesar.md](docs/PSI-SIG_UjiAlphaNbesar.md)
- **30 Juli 2026** — Pra-registrasi pertama dibekukan. Sampai v36, sembilan entri baru masuk neraca sesudahnya (B14–B22), dan semuanya difalsifikasi; di v37 jumlahnya 14, dan tak satu pun lolos. — [prereg_serangan1_kriteria_fase.json](data/prereg_serangan1_kriteria_fase.json)
- **9 September 2026** — Neraca v36: 26 lolos, 23 difalsifikasi, 9 aktif-berisiko, 1 sebagian-diuji, 11 belum diuji. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md)
- **27 Oktober 2026** — Tinjauan menyeluruh menghitung ulang estimator secara eksak: limit definisinya pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹, dikoreksi 27 November), sehingga 𝔻 = 0,035 adalah artefak ekstrapolasi. — [Teori_Idris_Tinjauan_Menyeluruh.md](docs/Teori_Idris_Tinjauan_Menyeluruh.md)
- **2 November 2026** — Audit neraca: ke-26 entri lolos pertama kali lolos sebelum pra-registrasi pertama. — [audit_neraca.png](figur/audit_neraca.png) · [audit_series.json](data/audit_series.json)
- **3 November 2026** — Naskah hasil-negatif tentang jebakan klaim dimensi emergen dari graf berhingga (bahasa Inggris). — [Naskah_HasilNegatif_DimensiEmergen.md](docs/Naskah_HasilNegatif_DimensiEmergen.md) · [fss_trap.png](figur/fss_trap.png)
- **19 November 2026** — Makalah PSI v1.0 menurunkan tiga dimensi ruang tanpa memasangnya, dan rantainya terverifikasi. Uji KJ1 menggugurkan pembawa difusif sebagai panah waktu. — [Teori_Idris_Postulat_Supremasi_Informasi.pdf](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf) · [PSI-SIG_Dosir_MakalahPSI_v1.md](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) · [PSI-SIG_ArsitekturDuaPanah_KJ1.md](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md)
- **26 November 2026** — Repositori publik diterbitkan dengan lisensi GPL-3.0. — [README.md](README.md) · [LICENSE](LICENSE)
- **2 Desember 2026** — Neraca v37 menjahit temuan sesudah 9 September: 24 lolos, 27 difalsifikasi, 2 dicabut, 9 aktif-berisiko, 12 belum diuji, 1 sebagian-diuji. Register status klaim ditulis, dan ramalan pelanggaran Lorentz kristal K₄ dibekukan sebagai D13. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · [STATUS_KLAIM.md](STATUS_KLAIM.md) · [PSI-SIG_LIV_K4_Ramalan.md](docs/PSI-SIG_LIV_K4_Ramalan.md)
- **10 Desember 2026** — Titik berangkat diganti: bibit K₄ dari PSI III–IV, kristal K₄ dari PSI V, dan menu dimensi jalur grup (3, 5, 7, 9) menunjukkan dimensi 4 mustahil di jalur grup. Prinsip bibit dinamai "informasi minimal". — [Rangkuman_Sesi_2026-12-10.md](docs/Rangkuman_Sesi_2026-12-10.md) · [PSI_v1.1_Usulan_Revisi_Postulat.md](docs/PSI_v1.1_Usulan_Revisi_Postulat.md)
- **17 Desember 2026** — Satu proses Hodge–Dirac berbobot realisasi standar memberi satu kerucut cahaya, juga di waktu diskret; Teorema 3+1 bersyarat pada PSI V, VI′, VI′-M. — [PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) · [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md)
- **19 Desember 2026** — Neraca v48 (119 entri): 37 lolos, 45 difalsifikasi, 3 dicabut, 14 aktif-berisiko, 4 sebagian, 16 belum diuji; sesudah pra-registrasi pertama 58 entri, 13 di antaranya lolos. Diimpor ke repositori dari Project. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · [STATUS_KLAIM.md](STATUS_KLAIM.md)

## Ringkasan fase

| fase | rentang | fokus | dokumen | figur |
|---|---|---|---|---|
| [1](#fase-1) | 10 Juli 2026 – 11 Juli 2026 | postulat, estimator dimensi spektral, aturan tumbuh, seleksi dimensi, awal uji Lorentzian | 32 | 31 |
| [2](#fase-2) | 12 Juli 2026 – 13 Juli 2026 | flip Delaunay dan Pachner, persamaan Einstein, struktur kuantum, konstanta fundamental | 26 | 20 |
| [3](#fase-3) | 14 Juli 2026 – 16 Juli 2026 | cacat topologis, hipotesis Driston, graviton, foliasi kausal, gauge, Bell, CMB | 62 | 70 |
| [4](#fase-4) | 17 Juli 2026 – 20 Juli 2026 | analisis menyeluruh, protokol status-derivasi, Daftar Falsifikasi, Konstanta Idris | 25 | 42 |
| [5](#fase-5) | 21 Juli 2026 – 26 Juli 2026 | Heisenberg, bariogenesis, horizon, rasio tensor, jangkar numerik, Koide, khiralitas | 33 | 29 |
| [6](#fase-6) | 27 Juli 2026 – 29 Juli 2026 | no-go fungsional statik, aksi Benincasa–Dowker, aksi lokal dan non-lokal, kajian pustaka dimensi graf | 35 | 35 |
| [7](#fase-7) | 30 Juli 2026 – 1 Agustus 2026 | pra-registrasi pertama, lema keluarga graf kun, diagnosis fase-blob, signature dari aljabar Clifford | 42 | 28 |
| [8](#fase-8) | 27 Agustus 2026 – 9 September 2026 | narasi populer, rangkuman untuk review ahli, kajian review pengguna, usulan arah baru | 6 | 2 |
| [9](#fase-9) | 27 Oktober 2026 – 1 November 2026 | makalah sintesis pengguna, tinjauan menyeluruh, uji memori kemiringan | 9 | 5 |
| [10](#fase-10) | 2 November 2026 – 26 November 2026 | audit neraca, naskah hasil-negatif, makalah PSI v1.0, arsitektur dua panah, publikasi | 6 | 6 |
| [11](#fase-11) | 10 Desember 2026 – 19 Desember 2026 | bibit dan kristal K₄, foton-siklus, proses D2, Teorema 3+1, vakum, massa, dinding domain, Driston | 50 | 0 |

<a name="fase-1"></a>
## Fase 1 — Fondasi dan pertanyaan "mengapa empat"

*10 Juli 2026 – 11 Juli 2026*

Program dimulai dengan merumuskan PSI sebagai Graf Informasi Spektral dan memvalidasi estimator dimensi spektral pada kisi berdimensi diketahui. Aturan tumbuh deterministik pertama (T3) gagal, sedangkan aturan simpleks (T3b) memberi hasil positif pertama. Uji seleksi dimensi lewat aliran (T5, T5b), prinsip variasional (T6, T6b), dan argumen entropik (T7) tidak memilih d = 4 tanpa penyetelan. Seleksi dinamis dan aturan generatif (T8–T8d) membuka rute "kelahiran dimensi", dan rangkaian uji Lorentzian R3 dimulai.

### 10 Juli 2026

- **[CATATAN] Onboarding profile** *(tulisan pengguna)* — [dokumen](docs/onboarding-profile.md)  
  *Langkah:* Mencatat profil onboarding pengguna tentang bidang, metode, dan proyek riset saat ini  

- **[KAJIAN] Postulat Supremasi Informasi (PSI) & Graf Informasi Spektral (SIG)** — [dokumen](docs/PSI-SIG_Fondasi_v0.1.md)  
  *Langkah:* Meninjau pembaruan dokumen fondasi PSI/SIG v0.1→v0.4 (empat pilar, CAEM, kriteria falsifikasi)  
  *Diuji:* Estimator dimensi spektral d_s mampu memulihkan dimensi kisi hiperkubik diketahui (d=1 sampai 4)  
  *Hasil:* Dokumen menegaskan empat pilar tak berubah, mengukuhkan metodologi CAEM; kalibrasi estimator (v0.1) akurat: d=1: 1.00, d=2: 2.00, d=3: 3.05, d=4: ~4.8 (bias-atas, L=10)  
  *Direvisi sampai 12 Juli 2026 (4 versi).*  

- **[GUGUR] T3 — Aturan tumbuh deterministik pertama: temuan** — [dokumen](docs/PSI-SIG_T3_temuan.md)  
  *Langkah:* Menguji empat varian aturan tumbuh SPG berbasis jarak-difusi spektral pada N≈400  
  *Diuji:* Hipotesis bahwa geometri emergen (jarak-difusi) mengarahkan pertumbuhan graf menghasilkan ruang berdimensi stabil  
  *Hasil:* Keempat varian GAGAL menghasilkan ruang berdimensi stabil: Hub (derajat maks 199), Filamen (klastering 0,60), Ekspander (d_Weyl 3,14), semua menyimpang dari referensi kisi-2D (klastering 0,00, derajat maks 4)  
  *Rujukan:* kode [tifpy_spectral.py](kode/tifpy_spectral.py) · data [sig_validasi_hasil.csv](data/sig_validasi_hasil.csv)

- **[LOLOS] T3b — Aturan tumbuh SIMPLEKS: hasil positif pertama** — [dokumen](docs/PSI-SIG_T3b_temuan.md)  
  *Langkah:* Menjalankan subdivisi simpleks deterministik pada 2- dan 3-manifold, mengukur konvergensi dimensi spektral  
  *Diuji:* Apakah aturan subdivisi simpleks deterministik menstabilkan dimensi spektral ke dimensi manifold seed (d=2 dan d=3)  
  *Hasil:* 2D: Δ turun 4,68→0,23, derajat terkunci 6, klaster 0,40; 3D: heat 2,79/Weyl 3,33 mengapit 3, Hausdorff undershoot 2,55, konvergensi lebih lambat  
  *Rujukan:* kode [tifpy_simplicial.py](kode/tifpy_simplicial.py)

- **[LOLOS] T4 — Uji 4-Manifold: Dokumen Formal Lengkap** — [dokumen](docs/PSI-SIG_T4_4manifold_formal.md)  
  *Langkah:* Menghitung spektrum Laplacian analitik triangulasi Kuhn pada torus-n, mengestimasi dimensi via heat-kernel, Weyl, Hausdorff  
  *Diuji:* H1: dimensi spektral konvergen ke n termasuk n=4; H2: satu konstruksi Kuhn universal untuk n=2,3,4  
  *Hasil:* H1 didukung: heat-kernel konvergen ke 2.00, 3.05, 4.11 untuk n=2,3,4 (N hingga 160k); H2 didukung lewat konstruksi Kuhn tunggal untuk ketiga dimensi  
  *Rujukan:* figur [sig_T4_4manifold.png](figur/sig_T4_4manifold.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py) · data [sig_validasi_hasil.csv](data/sig_validasi_hasil.csv)

- **[GUGUR] T5 — Uji Seleksi-Dimensi (H3): hasil negatif pertama yang menggigit** — [dokumen](docs/PSI-SIG_T5_seleksi_dimensi.md)  
  *Langkah:* Menerapkan aliran homogenisasi kurvatur Forman-Ricci pada lima seed berdimensi berbeda, mengukur konvergensi dimensi  
  *Diuji:* H3: adakah aturan deterministik buta-dimensi yang memilih satu dimensi d\* sebagai attractor bersama  
  *Hasil:* Trajektori lima seed tetap terpisah dalam pita berbeda, tanpa titik pertemuan; rentang akhir (1.18 … 5.62) hampir selebar rentang awal (1.00 … 5.68).  
  *Rujukan:* figur [sig_T5_seleksi_dimensi.png](figur/sig_T5_seleksi_dimensi.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[GUGUR] T5b — Seleksi-Dimensi lanjut: estimator skalabel + aturan lebih kuat** — [dokumen](docs/PSI-SIG_T5b_seleksi_lanjut.md)  
  *Langkah:* Memvalidasi estimator KPM skalabel lalu menjalankan aliran flat non-konservatif pada lima seed dimensi  
  *Diuji:* H3: aliran geometrik lokal (konservatif dan non-konservatif) menyeleksi dimensi menuju attractor bersama  
  *Hasil:* Lima pita tetap terpisah: 1D 1.01→1.02; 2D 2.04→1.40; 3D 3.09→3.59; 4D 4.85→4.68; acak 6.44→5.82. Tidak ada attractor bersama.  
  *Rujukan:* figur [sig_T5b_dua_aliran.png](figur/sig_T5b_dua_aliran.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[GUGUR] T6 — Uji Seleksi VARIASIONAL (H4): apakah sebuah aksi memilih d\*=4?** — [dokumen](docs/PSI-SIG_T6_seleksi_variasional.md)  
  *Langkah:* Menguji lima fungsional spektral buta-dimensi bebas-skala pada tangga torus-Kuhn d=1…6 untuk minimum interior  
  *Diuji:* H4: terdapat aksi buta-dimensi, intensif, bebas-skala dengan minimum interior universal di d\*=4  
  *Hasil:* Kelima fungsional buta-dimensi (moment_ratio, gap_ratio, spectral_entropy, heat_content, inv_moment) semuanya MONOTON, argmin selalu di ujung tangga; kontrol positif tetap mendeteksi minimum di d=4, membuktikan detektor bekerja; teorema R₂−1=1/(2(2^d−1)) terverifikasi dengan galat relatif <10⁻⁴.  
  *Rujukan:* figur [sig_T6_variational.png](figur/sig_T6_variational.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py) · data [sig_T6_variational.csv](data/sig_T6_variational.csv)

- **[NASKAH] Teori Idris — Dokumen Status v1** — [dokumen](docs/Teori_Idris_Status_v1.md)  
  *Langkah:* Sintesis status kumulatif tahap T0 hingga T6 kerangka PSI/SIG  
  *Diuji:* Klaim inti PSI bahwa dimensi 4 terpilih oleh dinamika dari benih tak-berdimensi  
  *Hasil:* Estimator tervalidasi, dimensi stabil hingga d_s = 2.02 / 3.03 / 4.14; aliran geometrik (T5/T5b) dan fungsional variasional (T6) gagal menyeleksi d\*; klaim '4 terpilih' tetap terbuka  
  *Rujukan:* figur [sig_T3_kegagalan_aturan_lokal.png](figur/sig_T3_kegagalan_aturan_lokal.png), [sig_T6_variational.png](figur/sig_T6_variational.png), [sig_T4_4manifold.png](figur/sig_T4_4manifold.png), [sig_T5b_dua_aliran.png](figur/sig_T5b_dua_aliran.png), [sig_validasi_estimator.png](figur/sig_validasi_estimator.png), [sig_T3b_simpleks_sukses.png](figur/sig_T3b_simpleks_sukses.png), [sig_T5_seleksi_dimensi.png](figur/sig_T5_seleksi_dimensi.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py), [tifpy_simplicial.py](kode/tifpy_simplicial.py) · data [sig_validasi_hasil.csv](data/sig_validasi_hasil.csv), [sig_T3_rezim.csv](data/sig_T3_rezim.csv), [sig_T6_variational.csv](data/sig_T6_variational.csv) · dokumen [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md), [PSI-SIG_T3b_temuan.md](docs/PSI-SIG_T3b_temuan.md), [PSI-SIG_T5_seleksi_dimensi.md](docs/PSI-SIG_T5_seleksi_dimensi.md), [PSI-SIG_T4_4manifold_formal.md](docs/PSI-SIG_T4_4manifold_formal.md), [PSI-SIG_T5b_seleksi_lanjut.md](docs/PSI-SIG_T5b_seleksi_lanjut.md), [PSI-SIG_T3_temuan.md](docs/PSI-SIG_T3_temuan.md)

- **[LOLOS] Teori Idris — "Mengapa 4?"** — [dokumen](docs/Teori_Idris_Mengapa_4.md)  
  *Langkah:* Menghitung probabilitas kembali dan eksponen perpotongan pada torus Kuhn d=2 sampai d=6  
  *Diuji:* Hipotesis H5: substrat informasi menyeleksi dimensi lewat kritikalitas re-pertemuan sejarah walk, memprediksi d\*=4 sebagai ambang divergensi  
  *Hasil:* β=−0.98 di d=4 (teori −1.0), ambang berpindah di d\*=4.03; slope-log S(n) 0.908→0.150→0.009; verdict: didukung (indikatif kuat)  
  *Rujukan:* figur [sig_T7_intersection_criticality.png](figur/sig_T7_intersection_criticality.png), [sig_T7b_graph_families.png](figur/sig_T7b_graph_families.png) · data [sig_T7b_graph_families.csv](data/sig_T7b_graph_families.csv), [sig_T7_intersection.csv](data/sig_T7_intersection.csv)

- **[LOLOS] T8 — Seleksi DINAMIS (H5): jendela jangkauan–koherensi memaksa d\*=4** — [dokumen](docs/PSI-SIG_T8_seleksi_dinamis.md)  
  *Langkah:* Mengintegrasikan aliran mean-field dua-gaya (jangkauan vs koherensi) dari lima titik awal berbeda  
  *Diuji:* H5: kriteria dinamis jangkauan–koherensi memaksa titik-tetap dimensi d\*=4  
  *Hasil:* Lima seed (d₀=2,1–5,6) konvergen ke titik-tetap d\*≈4,081; jendela seleksi {2,3,4}, ambang jangkauan d≈1,99, ambang koherensi d≈4,03  
  *Direvisi sampai 11 Juli 2026 (2 versi).*  
  *Rujukan:* figur [sig_T8_selection_flow.png](figur/sig_T8_selection_flow.png) · data [sig_T8_selection_flow.csv](data/sig_T8_selection_flow.csv)

### 11 Juli 2026

- Pengguna mengunggah buku *Supremasi Informasi dan Asal-Usul Realitas* (98 halaman). — [Teori-Idris.pdf](makalah/Teori-Idris.pdf)

- **[SEBAGIAN] T6 — Prinsip variasional: seleksi mungkin, tapi harganya fine-tuning** — [dokumen](docs/PSI-SIG_T6_variasional.md)  
  *Langkah:* Menguji apakah fungsional aksi buta-dimensi memilih d\*=4 lewat kompetisi dua suku  
  *Diuji:* Apakah fungsional aksi S[G] buta-dimensi memiliki minimum interior bebas-penyetelan yang jatuh pada d\*=4  
  *Hasil:* Suku tunggal (S_EH, λ₁, C_max) monoton dalam d, tak menyeleksi. Kompetisi dua suku beri minimum interior: d\*=4 untuk g=0.5 dan 1.0; g=2.0→3, g=4.0→2, g=8.0/16.0→1  
  *Rujukan:* figur [sig_T6_variasional.png](figur/sig_T6_variasional.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py)

- **[GUGUR] T6b — Menutup celah fine-tuning: mengapa itu (belum) bisa ditutup** — [dokumen](docs/PSI-SIG_T6b_penyelundupan.md)  
  *Langkah:* Menguji apakah konsistensi-diri atau fungsional bebas-parameter dapat memilih dimensi 4  
  *Diuji:* Apakah syarat konsistensi-diri (degenerasi titik-tetap) atau fungsional bebas-parameter dapat memilih dimensi 4  
  *Hasil:* S_EH/N persis konstan di tiap dimensi (semua manifold sama-sama konsisten-diri); enam fungsional memberi argmax tersebar di d=2, 5, 6 — tak satu pun di d=4  
  *Rujukan:* figur [sig_T6b_penyelundupan.png](figur/sig_T6b_penyelundupan.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py)

- **[GUGUR] T7 — Argumen entropik: apakah d=4 "paling banyak jumlahnya"?** — [dokumen](docs/PSI-SIG_T7_entropik.md)  
  *Langkah:* Menguji dimensi spektral ansambel graf Erdős–Rényi terhadap derajat, stabilitas, dan plateau manifold  
  *Diuji:* H(entropik): d=4 adalah yang paling banyak jumlahnya dalam ansambel graf acak, bukan minimum fungsional  
  *Hasil:* Dimensi naik monoton dengan derajat (2.85→8.35); pada ⟨deg⟩=4 d_s berhamburan [2.66, 5.24]; ER tak berplateau (ketidakdataran 0.79–1.43) vs kisi bersih (0.12–0.23)  
  *Rujukan:* figur [sig_T7_entropik.png](figur/sig_T7_entropik.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[SEBAGIAN] Analisis rezim Planck dalam kerangka SIG** — [dokumen](docs/PSI-SIG_Planck.md)  
  *Langkah:* Menghitung kurva dimensi spektral d_s(t) pada kisi hiperkubik Z⁴ dan membandingkan dengan prediksi QG  
  *Diuji:* Hipotesis reduksi dimensi spektral universal QG: d_s mengalir dari 4 di IR ke 2 di UV/Planck  
  *Hasil:* d_s rezim menengah median 4.5 (3.9 … 4.9) sesuai ekspektasi IR=4, tapi UV jatuh ke 0.06 … 1.7, bukan plateau di 2; kisi statis tak tunjukkan reduksi 4→2  
  *Rujukan:* figur [sig_Planck_rezim.png](figur/sig_Planck_rezim.png) · kode [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[RANCANGAN] T8 — Aturan generatif sejati (DITUNDA — catatan)** — [dokumen](docs/PSI-SIG_T8_catatan_tunda.md)  
  *Langkah:* Mencatat mandat T8 yang ditunda dan bekal masuk sebelum dilanjutkan  
  *Hasil:* —; T8 masih ditahan atas permintaan peneliti, dilanjutkan setelah analisis rezim Planck  

- **[LOLOS] T8 — Aturan generatif sejati: kelahiran dimensi (bukti-konsep 2D)** — [dokumen](docs/PSI-SIG_T8_generatif.md)  
  *Langkah:* Menguji aturan generatif lokal-deterministik dari satu simpleks untuk memunculkan dimensi stabil (2D).  
  *Diuji:* Hipotesis bahwa aturan lokal-deterministik dari benih minimal (P3 generatif) dapat melahirkan dimensi stabil tanpa pernah menyebut angka dimensi.  
  *Hasil:* Aturan 'frontier membesar' (keliling ∝ jari-jari) menghasilkan cakram 2D sejati: d_heat 1,95–2,01, d_Weyl 1,97–2,03, keduanya konvergen ke 2 saat N naik dari 288 ke 3843.  
  *Rujukan:* figur [sig_T8_kelahiran_2D.png](figur/sig_T8_kelahiran_2D.png) · kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[CAMPURAN] T8b — Kurvatur-principled (utang lunas) & obstruksi generalisasi 3D** — [dokumen](docs/PSI-SIG_T8b_generalisasi.md)  
  *Langkah:* Menguji aturan sisipan kurvatur-datar 2D dan generalisasi naif coning ke 3D  
  *Diuji:* Apakah kriteria kurvatur-datar menurunkan koordinasi-6 tanpa diketik, dan apakah coning 3D naif menumbuhkan bola padat  
  *Hasil:* 2D: median derajat 6 emergen dari κ=0, d_heat/d_Weyl→2 (N=378, 903, 1653). 3D naif: frontier macet di 4, N=28/40/52, d_heat~2.37-2.51, d_Weyl −0.58 hingga 1.82 (liar).  
  *Rujukan:* figur [sig_T8b_kurvatur_obstruksi.png](figur/sig_T8b_kurvatur_obstruksi.png) · kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[CAMPURAN] Kesetaraan Informasi–Energi dalam PSI/SIG** — [dokumen](docs/PSI-SIG_Info_Energi.md)  
  *Langkah:* Menghitung energi Landauer per bit dan eksponen skala bulk/batas pada model curvature_disk N≈900  
  *Diuji:* Kesetaraan informasi–energi via Landauer dan prinsip holografik (informasi tersimpan di batas, bukan isi)  
  *Hasil:* Pada suhu Planck, 1 bit = 0.69 = ln2 × energi Planck; bulk ~r^1.73, info-frontier ~r^0.90; suhu T=dE/dS naik 80→2600, bukan tetap.  
  *Rujukan:* figur [sig_Info_Energi.png](figur/sig_Info_Energi.png) · kode [tifpy_generative.py](kode/tifpy_generative.py)

- **[NASKAH] Sintesis: Planck + White Hole + Info-Energi → tiga gagasan penguat baru** — [dokumen](docs/PSI-SIG_Sintesis_benih.md)  
  *Langkah:* Mensintesis tiga analisis (Planck, White Hole, Info-Energi) menjadi tiga gagasan tentang benih graf.  
  *Diuji:* Benih terdefinisi unik oleh dua kriteria independen; empat panah waktu bersatu; reduksi dimensi R2 meninggalkan jejak termal terukur.  
  *Hasil:* Benih = node {0,1,2} (birth=0 ∧ past=0, N=903); eksentrisitas benih maksimal (40), bukan minimal; panah tunggal terkonfirmasi; C_plateau tak monoton (0,58; 1,06; 0,99; 0,85), gagasan #3 tetap konjektur.  
  *Rujukan:* figur [sig_Sintesis_benih.png](figur/sig_Sintesis_benih.png)

- **[LOLOS] T8c — Menembus obstruksi 3D: frontier ∝ r^(d−1) menumbuhkan bola PADAT** — [dokumen](docs/PSI-SIG_T8c_obstruksi3D.md)  
  *Langkah:* Membangun bola onion berlapis-kulit dgn frontier dipaksa ∝ r^(d−1); mengukur d_heat_kpm dan d_Weyl  
  *Diuji:* Diagnosis T8b: frontier harus membesar ∝ r^(d−1) agar bola padat dan dimensi 3D/4D pulih  
  *Hasil:* Frontier membesar (13, 201, 804, 1810 vs macet 4); dimensi naik: 3D 2.48→2.67, 4D 3.35→3.57; mendekati target, undershoot akibat ukuran-hingga  
  *Rujukan:* figur [sig_T8c_obstruksi_tertembus.png](figur/sig_T8c_obstruksi_tertembus.png) · kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[SEBAGIAN] T8d — Bola 3D intrinsik: refinement buta-latar penuh (P2)** — [dokumen](docs/PSI-SIG_T8d_intrinsik.md)  
  *Langkah:* Menumbuhkan bola 3D intrinsik via pembelahan-muka ikosahedron, mengukur dimensi dengan d_heat dan d_Weyl  
  *Diuji:* Apakah dimensi 3 dapat muncul dari konektivitas kombinatorik murni tanpa koordinat ambient  
  *Hasil:* d_heat naik 2.34→2.82 (R=6→12); d_Weyl stabil ~2.9, menyentuh 2.98 (R=10); belum tepat 3.0 akibat efek ukuran-hingga  
  *Rujukan:* figur [sig_T8d_intrinsik.png](figur/sig_T8d_intrinsik.png) · kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py)

- **[CAMPURAN] Uji Tumpukan (3+1): "4D = 3D + waktu" terbukti di model** — [dokumen](docs/PSI-SIG_UjiTumpukan_3plus1.md)  
  *Langkah:* Menumpuk ruang 3D kubik sepanjang arah-waktu untuk menguji perakitan menjadi dimensi spektral 4  
  *Diuji:* Hipotesis 4D = 3D + waktu — ruang-3D ditumpuk sepanjang panah-waktu menghasilkan d_s=4  
  *Hasil:* d_s konvergen ke 4 (N=20 736 → 4.02) dan kokoh terhadap w_t (4.71 untuk w_t 0.3–3.0); tanda Lorentzian (R3) masih terbuka  
  *Rujukan:* figur [sig_UjiTumpukan_3plus1.png](figur/sig_UjiTumpukan_3plus1.png)

- **[NASKAH] PSI-SIG — Ikhtisar Master: Peta Perjalanan T3 → Uji Tumpukan** — [dokumen](docs/PSI-SIG_Ikhtisar_Master.md)  
  *Langkah:* Menyusun peta ikhtisar perjalanan riset T3 hingga Uji Tumpukan dengan vonis tiap tahap  
  *Diuji:* Apakah dimensi ruang dapat diukur, diseleksi, dilahirkan, dan dirakit menjadi spacetime 4D Lorentzian dari postulat informasi  
  *Hasil:* Dinamika lokal tak memilih d=4 (T5-T7); dimensi lahir buta-latar: T8 d_heat=2.01, T8d d_heat 2.34→2.82; Uji Tumpukan capai d_s=4.02 namun tetap Euclidean, R3 belum terpenuhi  
  *Rujukan:* figur [sig_Euclidean_vs_Lorentzian.png](figur/sig_Euclidean_vs_Lorentzian.png) · kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py), [tifpy_simplicial.py](kode/tifpy_simplicial.py) · dokumen [PSI-SIG_Sintesis_benih.md](docs/PSI-SIG_Sintesis_benih.md), [PSI-SIG_T4_4manifold_formal.md](docs/PSI-SIG_T4_4manifold_formal.md), [PSI-SIG_UjiTumpukan_3plus1.md](docs/PSI-SIG_UjiTumpukan_3plus1.md), [PSI-SIG_Info_Energi.md](docs/PSI-SIG_Info_Energi.md), [PSI-SIG_Planck.md](docs/PSI-SIG_Planck.md)

- **[GUGUR] R3 — Uji Lorentzian: apakah orde-tumbuh SIG melahirkan kerucut cahaya?** — [dokumen](docs/PSI-SIG_R3_Lorentzian.md)  
  *Langkah:* Menguji apakah orde-tumbuh SIG membentuk causal set Lorentzian via estimator Myrheim–Meyer terkalibrasi Poisson  
  *Diuji:* Apakah orde-tumbuh SIG (Panah Tunggal) melahirkan struktur kerucut cahaya Lorentzian sesuai ground-truth Minkowski  
  *Hasil:* dim_Lorentz=2.00 untuk disk 2D dan bola 3D (sama, lepas dimensi ruang); fraksi-terurut 0.6249/0.6080 > 0.50 Minkowski 2D; tinggi-rantai 163 jauh melebihi prediksi ~42, mendekati rantai total  
  *Rujukan:* figur [sig_R3_causalset.png](figur/sig_R3_causalset.png)

- **[CAMPURAN] R3b — Kerucut cahaya berkecepatan-hingga: degenerasi terhapus** — [dokumen](docs/PSI-SIG_R3b_kerucut.md)  
  *Langkah:* Menguji relasi kausal kerucut-cahaya berkecepatan-hingga pada irisan SIG dan Poisson  
  *Diuji:* Kerucut cahaya berkecepatan-hingga menghapus degenerasi dim_Lorentz=2.0 dan memulihkan dimensi ruang+1  
  *Hasil:* Degenerasi 2.0 terhapus: disk 2D 2.17, bola 3D 2.96 (target 3 dan 4); Poisson pulih benar 2.94/3.72; irisan SIG teratur tetap undershoot  
  *Rujukan:* figur [sig_R3b_kerucut.png](figur/sig_R3b_kerucut.png)

- **[CAMPURAN] R3c — Dinamika kausal: hiperbolik (Lorentzian) vs parabolik (Euclidean)** — [dokumen](docs/PSI-SIG_R3c_dinamika.md)  
  *Langkah:* Menguji BD d'Alembertian lalu membandingkan propagasi gelombang vs difusi terhadap kerucut kausal R3b  
  *Diuji:* d'Alembertian BD konvergen ke □; dinamika gelombang hiperbolik vs difusi parabolik kompatibel dengan kerucut kausal R3b  
  *Hasil:* BD gagal konvergen, E[L1−2L2+L3] berayun 0,33→1,00 (target 0,5); front gelombang vs c·τ korelasi 1,0000; front difusi menembus kerucut sejak τ=5 (12 vs 5)  
  *Rujukan:* figur [sig_R3c_gelombang.png](figur/sig_R3c_gelombang.png)

- **[DOKUMEN-MASTER] Teori Idris** — [dokumen](docs/Teori_Idris_Makalah.md)  
  Makalah-master yang menghimpun temuan program dalam satu naskah teknis. Dimulai 11 Juli 2026; 81 versi; terakhir diperbarui 9 September 2026.  
  *Merujuk:* 111 figur, 5 skrip, 1 berkas data (masing-masing ditautkan pada tanggal entrinya).

- **[GUGUR] R3d — Kelahiran Lorentzian dari orde buta-latar: dilema manifoldness** — [dokumen](docs/PSI-SIG_R3d_manifoldness.md)  
  *Langkah:* Menguji kelahiran manifold Lorentzian dari transitive percolation buta-latar via sweep p  
  *Diuji:* Transitive percolation (orde buta-latar deterministik-seed) melahirkan manifold Lorentzian  
  *Hasil:* d_MM=2,00 untuk semua p; tinggi/√|I| meledak 1,88→5,36→15,24 (Poisson 2D=0,73); fraksi-terurut=0,99 → rantai, bukan manifold  
  *Rujukan:* figur [sig_R3d_manifoldness.png](figur/sig_R3d_manifoldness.png)

- **[CAMPURAN] R3-WHI — Uji mekanisme non-Hermitian K_skew (dari Teori Idris)** — [dokumen](docs/PSI-SIG_R3WHI_kskew.md)  
  *Langkah:* Menguji mekanisme K_skew non-Hermitian pada ring 1D: dispersi, propagasi paket, kebocoran tepi-depan vs gelombang sejati.  
  *Diuji:* Klaim bahwa A→A+εK_skew menggeser mode-nol λ0→iε⟨ψ0|K_skew|ψ0⟩ sehingga g00<0 memberi struktur kerucut cahaya Lorentzian.  
  *Hasil:* Arah waktu spektral terkonfirmasi (kecepatan sentroid 0,599=2ε); namun bukan kerucut Lorentzian — kebocoran tepi-depan K_skew tumbuh ke 32,0 sedangkan gelombang sejati tetap 18,0 (t=40,0).  
  *Rujukan:* figur [sig_R3WHI_kskew.png](figur/sig_R3WHI_kskew.png)

- **[CAMPURAN] Metrik spektral embedding pada bola-3D T8d** — [dokumen](docs/PSI-SIG_MetrikSpektral_T8d.md)  
  *Langkah:* Memvalidasi pipa metrik spektral pada torus, lalu menerapkannya pada bola-3D intrinsik T8d  
  *Diuji:* Apakah metrik spektral T8d isotropik seperti torus, dan apakah arah dominan berasal dari artefak radial  
  *Hasil:* Torus isotropik dim-2/3 dengan tanda +++ (validasi lolos); T8d R9/R12 berdimensi benar tetapi anisotropik (isotropi 0,07/0,11); hipotesis radial gugur (korelasi 0,002, rasio 1,37); akar sebab = degenerasi spektrum-rendah absen pada T8d  
  *Rujukan:* figur [sig_MetrikSpektral_T8d.png](figur/sig_MetrikSpektral_T8d.png)

- **[CAMPURAN] R3e — "Satu obat, dua utang": ketakteraturan Poisson-like sebagai jalan keluar dilema manifoldness** — [dokumen](docs/PSI-SIG_R3e_dua_utang.md)  
  *Langkah:* Menguji isotropi dan invariansi Lorentz serentak pada tiga cara-tumbuh S²  
  *Diuji:* Hipotesis 'satu obat, dua utang': ketakteraturan Poisson-like melunasi isotropi Euclidean dan invariansi Lorentz sekaligus  
  *Hasil:* Poisson N=2562: λ2/λ1=1,03, λ3/λ1=1,08, MM=3,01 (keduanya ✓); ikosfer MM=2,77 (Lorentz ✗); balanced-stokastik hub derajat 72→167, MM naik 4,61→5,00 (merusak Lorentz)  
  *Rujukan:* figur [sig_R3e_dua_utang.png](figur/sig_R3e_dua_utang.png)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [sig_Planck_prediksi_terukur.png](figur/sig_Planck_prediksi_terukur.png), [sig_WhiteHole_frontier.png](figur/sig_WhiteHole_frontier.png)

<a name="fase-2"></a>
## Fase 2 — Lorentzian, gravitasi, dan ranah kuantum

*12 Juli 2026 – 13 Juli 2026*

Rangkaian R3 berlanjut ke flip Delaunay dan Pachner (R3f–R3k) untuk melahirkan struktur 3+1, dan berpuncak pada R3j, penurunan persamaan Einstein dari informasi. Program R4 menguji apakah evolusi uniter, kaidah Born, dan statistik spektral kuantum muncul dari operator yang sama. Daftar Utang dan papan skor dimulai 13 Juli, bersama uji konstanta fundamental (ℏ, G, panjang Planck) dan uji energi gelap U-K2 yang gugur.

### 12 Juli 2026

- **[CAMPURAN] R3f — flip-Delaunay kombinatorik: memecahkan masalah HUB dengan aturan buta-latar murni** — [dokumen](docs/PSI-SIG_R3f_flipDelaunay.md)  
  *Langkah:* Menguji aturan flip-Delaunay kombinatorik derajat-terbatas bebas-koordinat untuk memecahkan masalah hub  
  *Diuji:* Apakah aturan P2-murni derajat-terbatas memecahkan masalah hub sekaligus mencapai isotropi lokal dan MM Lorentz target Poisson  
  *Hasil:* Derajat maksimum turun 167→8; isotropi lokal naik 0,12→0,53 (Poisson 0,69); MM Lorentz konvergen ke 3,62, masih di atas Poisson 3,01, dianggap residual diskretisasi  
  *Rujukan:* figur [sig_R3f_flipDelaunay.png](figur/sig_R3f_flipDelaunay.png)

- **[CAMPURAN] R3g — Puncak jembatan Lorentzian: melahirkan (3+1)=4 dan menaikkan program ke 3D** — [dokumen](docs/PSI-SIG_R3g_3plus1.md)  
  *Langkah:* Menguji resep Poisson 2D/3D dan TetMesh intrinsik untuk melahirkan dimensi Lorentzian (3+1)=4  
  *Diuji:* Apakah resep Poisson irisan ruang-3D melahirkan (3+1)=4, dan apakah residual MM 2D hilang dengan N besar  
  *Hasil:* MM 2D naik ke plateau ~3,6 (bukan turun ke 3) — lantai struktural; Poisson 3D capai MM=4,15 (target 4); TetMesh manifold sah, dim-ruang→2,67, tapi hub meledak deg 135→397; flip Pachner naif merusak manifold (Euler=-1323)  
  *Rujukan:* figur [sig_R3g_3plus1.png](figur/sig_R3g_3plus1.png)

- **[CAMPURAN] R3h — Flip Pachner ber-guard dan penemuan obstruksi topologis 3D** — [dokumen](docs/PSI-SIG_R3h_obstruksi.md)  
  *Langkah:* Menguji flip Pachner ber-guard dan pertumbuhan hub pada TetMeshP 3D kombinatorik-murni  
  *Diuji:* Flip Pachner ber-guard dapat menekan derajat hub pada manifold tetrahedral 3D murni-kombinatorik (P2) tanpa koordinat  
  *Hasil:* Euler=0 terjaga sepanjang 160+ move (manifold benar), tapi regularisasi hub gagal (135→137); deg-maks 3D kombinatorik tumbuh 85→191 (N=600→3000) vs 2D 7→8 dan Poisson-3D 26→27; bias-rendah kolaps (apex N−1)  
  *Rujukan:* figur [sig_R3h_obstruksi.png](figur/sig_R3h_obstruksi.png)

- **[NASKAH] Jembatan Lorentzian R3→R3h — Bingkai utuh, review menyeluruh, dan tiga gagasan frontier** — [dokumen](docs/PSI-SIG_Rxx_BingkaiUtuh.md)  
  *Langkah:* Merangkum capaian R3–R3h, mereview menyeluruh, lalu mengukur dasar kurvatur untuk tiga gagasan R3i  
  *Diuji:* Apakah obstruksi R3h adalah obstruksi kurvatur topologis (paritas Gauss–Bonnet–Chern genap/ganjil), bukan cacat kombinatorik murni  
  *Hasil:* 2D: Σ defisit-sudut = 4π eksak untuk semua N; 3D: Σ defisit tumbuh 126→514, hub = spike defisit −27; ketiga gagasan R3i sendiri masih agenda rancangan  
  *Rujukan:* figur [sig_Rxx_kurvatur.png](figur/sig_Rxx_kurvatur.png)

- **[CAMPURAN] R3i — Blok ruang-waktu (3+1)=4 genap + aksi Einstein–Hilbert dari spektrum** — [dokumen](docs/PSI-SIG_R3i_blok4_gravitasi.md)  
  *Langkah:* Menguji blok ruang-waktu 4D genap (χ, derajat-rata) dan mengekstrak aksi Einstein–Hilbert dari jejak-panas spektrum  
  *Diuji:* χ(S⁴)=2 terjaga ∀N dengan derajat terbatas; a₁/a₀ mengikuti hukum skala kurvatur 1/(3ρ²)  
  *Hasil:* χ(S⁴)=2 terjaga di semua N tapi derajat-maks masih tumbuh (51→209); korelasi kelebihan-a₁ vs 1/(3ρ²) = +0,994, dikonfirmasi Gauss–Bonnet Σδ=4π  
  *Rujukan:* figur [sig_R3i_blok4_gravitasi.png](figur/sig_R3i_blok4_gravitasi.png)

- **[LOLOS] R3j — Penyatuan puncak: persamaan Einstein dari informasi** — [dokumen](docs/PSI-SIG_R3j_penyatuan.md)  
  *Langkah:* Menguji aliran Ricci diskret sebagai attractor Einstein pada sfer takatur dan blok (3+1)=4, lalu merangkai dengan G1/G3  
  *Diuji:* Hipotesis bahwa aliran Ricci diskret membawa kurvatur-Ricci menuju konstan (manifold Einstein) sebagai titik-tetap attractor  
  *Hasil:* κ_std sfer-takatur 0,209→0,010 (−95%); blok-4 0,327→0,040 (−88%), monoton; χ=2; a₁/a₀ blok-4 +0,017 sesudah aliran; namun d_plateau turun 3,81→2,44 (dicatat sebagai utang)  
  *Rujukan:* figur [sig_R3j_penyatuan.png](figur/sig_R3j_penyatuan.png)

- **[KAJIAN] Bagaimana Gravitasi Einstein Lahir dari Informasi — penjelasan tingkat S1 Fisika** — [dokumen](docs/PSI-SIG_Penjelasan_Populer_R3j.md)  
  *Langkah:* Menyusun ulang hasil teknis R3j menjadi penjelasan populer tingkat S1 Fisika  
  *Diuji:* Apakah gravitasi Einstein dapat lahir dari graf informasi tanpa koordinat lewat tiga bahan ini  
  *Hasil:* Tiga bahan (Ollivier–Ricci, aliran Ricci, spektrum) teruji pada blok-4: χ=2 utuh, κ_std turun 88%, a₁/a₀ = +0,017; namun dimensi sempat turun 3,8→2,4  
  *Rujukan:* figur [sig_R3j_penyatuan.png](figur/sig_R3j_penyatuan.png) · kode [tifpy_generative.py](kode/tifpy_generative.py) · dokumen [PSI-SIG_Rxx_BingkaiUtuh.md](docs/PSI-SIG_Rxx_BingkaiUtuh.md), [PSI-SIG_R3j_penyatuan.md](docs/PSI-SIG_R3j_penyatuan.md)

- **[SEBAGIAN] Perumusan Matematika Ketat: Gravitasi Einstein dari Informasi** — [dokumen](docs/PSI-SIG_Formalisme_Gravitasi.md)  
  *Langkah:* Merumuskan rantai deduktif spektrum SIG menuju aksi Einstein–Hilbert dan persamaan medan Einstein.  
  *Diuji:* Apakah gravitasi Einstein (aksi Einstein–Hilbert, persamaan medan) muncul murni dari spektrum informasi SIG tanpa asumsi tambahan.  
  *Hasil:* Rantai SIG→spektrum→a1(S_EH)→aliran Ricci→persamaan Einstein tersusun formal, tetapi a1 tetap non-universal dan konvergensi aliran hanya terbukti d=2; d≥3 masih konjektur.  
  *Rujukan:* figur [sig_R3j_penyatuan.png](figur/sig_R3j_penyatuan.png) · kode [tifpy_generative.py](kode/tifpy_generative.py) · dokumen [PSI-SIG_Rxx_BingkaiUtuh.md](docs/PSI-SIG_Rxx_BingkaiUtuh.md), [PSI-SIG_R3j_penyatuan.md](docs/PSI-SIG_R3j_penyatuan.md), [PSI-SIG_R3i_blok4_gravitasi.md](docs/PSI-SIG_R3i_blok4_gravitasi.md)

- **[NASKAH] Status Penyeberangan: Euclidean → Lorentzian dalam Teori Idris** — [dokumen](docs/PSI-SIG_Status_Penyeberangan.md)  
  *Langkah:* Menyintesis lima hasil uji R3b/R3c/R3WHI/R3g/T8d menjadi vonis penyeberangan Euclidean→Lorentzian  
  *Diuji:* Apakah Teori Idris (PSI/SIG) telah menyeberang dari geometri Euclidean ke geometri Lorentzian  
  *Hasil:* Makna B (kausal) tercapai: R3b dim 2,17/2,96; R3c korelasi 1,0000; R3g (2+1)=3,00, (3+1)=4,15. Makna A belum: T8d hanya Riemannian; P2-murni 3D terhalang obstruksi hub (R3h).  
  *Rujukan:* figur [sig_Euclidean_vs_Lorentzian.png](figur/sig_Euclidean_vs_Lorentzian.png) · dokumen [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md), [PSI-SIG_R3b_kerucut.md](docs/PSI-SIG_R3b_kerucut.md), [PSI-SIG_MetrikSpektral_T8d.md](docs/PSI-SIG_MetrikSpektral_T8d.md), [PSI-SIG_R3c_dinamika.md](docs/PSI-SIG_R3c_dinamika.md), [PSI-SIG_R3g_3plus1.md](docs/PSI-SIG_R3g_3plus1.md)

- **[NASKAH] Ranah Kuantum Teori Idris** — [dokumen](docs/PSI-SIG_Ranah_Kuantum.md)  
  *Langkah:* Memetakan posisi QM dalam kerangka PSI/SIG dan memverifikasi anchor spektral pada SIG lahir.  
  *Diuji:* Apakah struktur Hermitian/uniter muncul otomatis dan spektrum SIG tak-teratur menunjukkan statistik kuantum-kacau Wigner–Dyson.  
  *Hasil:* Hermitian eksak (0,0); uniter terjaga (10^-15, norma 1,0000); SIG tak-teratur ⟨r⟩=0,514–0,552 (Wigner–Dyson GOE); ikosfer 0,351 (Poisson); kaidah Born belum diturunkan.  
  *Rujukan:* kode [tifpy_generative.py](kode/tifpy_generative.py) · dokumen [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md), [PSI-SIG_Formalisme_Gravitasi.md](docs/PSI-SIG_Formalisme_Gravitasi.md)

- **[CAMPURAN] R4a — Evolusi Uniter $e^{-itL}$ pada SIG yang Lahir** — [dokumen](docs/PSI-SIG_R4a_uniter.md)  
  *Langkah:* Menguji evolusi uniter e^-itL vs difusi e^-tL pada SIG yang lahir untuk tiga tanda kuantum  
  *Diuji:* Klaim [P2.4] bahwa e^-tL dan e^-itL adalah operator sama, berbeda hanya waktu real vs imajiner  
  *Hasil:* Balistik tegas (slope 0,998 kisi; bola 0,73–0,75); revival Loschmidt definitif (5–7 puncak); interferensi spasial inkonklusif (visibilitas 0,14 dan 0,05)  
  *Rujukan:* figur [sig_R4a_uniter.png](figur/sig_R4a_uniter.png) · dokumen [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md), [PSI-SIG_Ranah_Kuantum.md](docs/PSI-SIG_Ranah_Kuantum.md)

- **[CAMPURAN] R4b — Kaidah Born dari Determinisme** — [dokumen](docs/PSI-SIG_R4b_born.md)  
  *Langkah:* Menguji apakah pencacahan keadaan tak-terbedakan pada substrat deterministik menurunkan kaidah Born  
  *Diuji:* Apakah pencacahan cabang setara memberi |c_k|², bukan bobot seragam atau |c_k|¹  
  *Hasil:* Envariance eksak (‖ΔΦ‖=0,00); fine-graining cocok persis dengan |c_k|² target; Monte Carlo konvergen ke Born (galat 0,0005 pada N=200.000); off-diagonal mati 8,2× sedangkan diagonal |c_k|² eksak ∀t  
  *Rujukan:* figur [sig_R4b_born.png](figur/sig_R4b_born.png) · dokumen [PSI-SIG_R4a_uniter.md](docs/PSI-SIG_R4a_uniter.md), [PSI-SIG_Ranah_Kuantum.md](docs/PSI-SIG_Ranah_Kuantum.md)

- **[LOLOS] R4c — Statistik Spektral dan Kelas Universalitas Kuantum** — [dokumen](docs/PSI-SIG_R4c_rmt.md)  
  *Langkah:* Mengukur ⟨r⟩ dan P(s) pada H(ε)=L_sym+iεK_skew untuk menguji transisi GOE→GUE  
  *Diuji:* Apakah menyalakan operator non-Hermitian K_skew (panah-waktu) memicu transisi dari kelas GOE ke GUE  
  *Hasil:* ⟨r⟩ naik dari 0,539 (ε=0, GOE) menjadi 0,606 (ε=0,1, GUE); P(s) berubah dari P∝s1 (GOE) ke P∝s2 (GUE); crossover tajam sudah GUE di ε≈0,01  
  *Rujukan:* figur [sig_R4c_rmt.png](figur/sig_R4c_rmt.png) · dokumen [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md), [PSI-SIG_R4a_uniter.md](docs/PSI-SIG_R4a_uniter.md), [PSI-SIG_R4b_born.md](docs/PSI-SIG_R4b_born.md), [PSI-SIG_Ranah_Kuantum.md](docs/PSI-SIG_Ranah_Kuantum.md)

- **[KOREKSI] Status Teori Idris — Kemunculan Bersama vs Penyatuan** — [dokumen](docs/PSI-SIG_Status_Penyatuan.md)  
  *Langkah:* Mengoreksi klaim penyatuan GR-QM menjadi kemunculan bersama dari satu substrat graf  
  *Diuji:* Klaim bahwa Teori Idris telah menyatukan GR dan QM  
  *Hasil:* GR dan QM lahir terpisah dari operator spektral L_sym yang sama (kemunculan bersama); penyatuan sejati (gravitasi kuantum, R5) belum dikerjakan  
  *Rujukan:* dokumen [PSI-SIG_Status_Penyeberangan.md](docs/PSI-SIG_Status_Penyeberangan.md), [PSI-SIG_Formalisme_Gravitasi.md](docs/PSI-SIG_Formalisme_Gravitasi.md), [PSI-SIG_Ranah_Kuantum.md](docs/PSI-SIG_Ranah_Kuantum.md)

- **[CAMPURAN] R4c-teorema — Uji peningkatan status: $\varepsilon_c \sim N^{-1/2}$** — [dokumen](docs/PSI-SIG_R4c_teorema_epsc.md)  
  *Langkah:* Derivasi analitik Kskew dan uji bootstrap lintas-N skala εc~N^-1/2  
  *Diuji:* εc(N)=C/√(d̄N) dengan eksponen α=1/2 (RMT Pandey–Mehta) dan prefaktor C  
  *Hasil:* Eksponen bootstrap α=0,485, CI-95% [0,273,0,781] memuat 0,5 (LOLOS); prefaktor Cpred/Cfit≈21,5× — gagal kuantitatif, tetap fenomenologis (GUGUR)  
  *Rujukan:* figur [sig_R4c_teorema_epsc.png](figur/sig_R4c_teorema_epsc.png) · dokumen [PSI-SIG_R3WHI_kskew.md](docs/PSI-SIG_R3WHI_kskew.md), [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md), [PSI-SIG_R4c_rmt.md](docs/PSI-SIG_R4c_rmt.md)

### 13 Juli 2026

- Naskah PDF *Program R4 — Ranah Kuantum Teori Idris* disusun. — [PSI-SIG_R4_Kesatuan.pdf](makalah/PSI-SIG_R4_Kesatuan.pdf)

- **[CAMPURAN] Menuju teorema: dua langkah formal dari program kuantum R4** — [dokumen](docs/PSI-SIG_Teorema_R4.md)  
  *Langkah:* Menurunkan lema dekoherensi-revival tanpa-syarat dan teorema bersyarat eksponen εc~N^-1/2  
  *Diuji:* Identitas γ(t)=A(βt) tanpa syarat; dan εc_spek~N^-1/2 bersyarat pada hipotesis H1 (Δbulk~N^-1) dan H2 (vlokal~N^-1)  
  *Hasil:* Lema B eksak (γ(t)=A(βt), galat 0,0) → TEOREMA tanpa-syarat. Teorema A.1 eksponen ½ eksak aritmetika; terukur N^-0,485, CI-95% [-0,506,-0,459] → teorema bersyarat, L3 tetap terbuka.  
  *Rujukan:* figur [sig_R4c_teorema_bukti.png](figur/sig_R4c_teorema_bukti.png) · dokumen [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md), [PSI-SIG_R4c_teorema_epsc.md](docs/PSI-SIG_R4c_teorema_epsc.md), [PSI-SIG_R4a_uniter.md](docs/PSI-SIG_R4a_uniter.md), [PSI-SIG_R4b_born.md](docs/PSI-SIG_R4b_born.md), [PSI-SIG_R4c_rmt.md](docs/PSI-SIG_R4c_rmt.md)

- **[NASKAH] Program R4 — Ranah Kuantum Teori Idris** — [dokumen](docs/PSI-SIG_R4_Kesatuan.md)  
  *Langkah:* Mengkonsolidasikan temuan R4: struktur kuantum, dinamika uniter, kaidah Born, kelas universalitas, dua teorema  
  *Diuji:* Apakah struktur kuantum lahir dari operator spektral sama yang melahirkan ruang dan gravitasi  
  *Hasil:* SIG tak-teratur kuantum-kacau (⟨r⟩=0,537 vs acuan 0,5307); slope balistik Q=0,998; kaidah Born eksak; panah-waktu memicu GOE→GUE; Teorema B tanpa-syarat, Teorema A bersyarat (εc~N^-1/2)  
  *Rujukan:* figur [sig_R4a_uniter.png](figur/sig_R4a_uniter.png), [sig_R4b_born.png](figur/sig_R4b_born.png), [sig_R4c_rmt.png](figur/sig_R4c_rmt.png), [sig_R4c_teorema_bukti.png](figur/sig_R4c_teorema_bukti.png) · dokumen [PSI-SIG_Teorema_R4.md](docs/PSI-SIG_Teorema_R4.md), [PSI-SIG_Fondasi_v0.1.md](docs/PSI-SIG_Fondasi_v0.1.md), [PSI-SIG_R4c_teorema_epsc.md](docs/PSI-SIG_R4c_teorema_epsc.md), [PSI-SIG_R4a_uniter.md](docs/PSI-SIG_R4a_uniter.md), [PSI-SIG_R4b_born.md](docs/PSI-SIG_R4b_born.md), [PSI-SIG_R4c_rmt.md](docs/PSI-SIG_R4c_rmt.md)

- **[DOKUMEN-MASTER] Daftar Utang Teori Idris — Peta Menuju Syarat *Theory of Everything*** — [dokumen](docs/PSI-SIG_Daftar_Utang_ToE.md)  
  Peta utang menuju syarat *Theory of Everything*: apa yang belum diturunkan dan apa penghalangnya. Dimulai 13 Juli 2026; 81 versi; terakhir diperbarui 9 September 2026.  
  *Merujuk:* 11 figur, 1 skrip, 3 berkas data (masing-masing ditautkan pada tanggal entrinya).

- **[CAMPURAN] Panjang Planck dari Graf Spektral — Uji Utang \[K5.1\]** — [dokumen](docs/PSI-SIG_PanjangPlanck_Spektral.md)  
  *Langkah:* Menguji kelahiran panjang Planck dari graf spektral via aliran dimensi spektral dan penskalaan N  
  *Diuji:* Hipotesis [K5.1] bahwa 1 hop = panjang Planck sebagai panjang absolut  
  *Hasil:* Graf menunjukkan skala-UV alami (ds→0 di t≲0,5) namun pemisahan skala ~N^0,479≈N^1/d untuk d=2, membuktikan skala itu rasio, bukan absolut  
  *Rujukan:* figur [planck_length_spectral.png](figur/planck_length_spectral.png)

- **[TERKONFIRMASI] Neraca Jembatan-Dimensi — Formalisasi Potongan U7** — [dokumen](docs/PSI-SIG_Neraca_Jembatan_Dimensi.md)  
  *Langkah:* Memformalkan neraca dimensi L,T,M dan menyusun tabel prediksi-vs-kalibrasi Buckingham-Π untuk U7  
  *Diuji:* Apakah matriks dimensi (c,ħ,G) invertibel dan eksponen skala Planck cocok dengan CODATA 2018  
  *Hasil:* det M = -2 ≠0; rasio pemulihan ketiga skala Planck vs CODATA 2018 = 1,0000000000; teori memfiksasi 2 dari 3 skala dimensi dasar  
  *Rujukan:* figur [dimensional_bridge.png](figur/dimensional_bridge.png) · dokumen [PSI-SIG_PanjangPlanck_Spektral.md](docs/PSI-SIG_PanjangPlanck_Spektral.md)

- **[LOLOS] Penyelesaian Utang Konstanta Fundamental — Roadmap & Temuan ℏ=1** — [dokumen](docs/PSI-SIG_Konstanta_Roadmap.md)  
  *Langkah:* Menguji dispersi kisi-1D untuk menentukan apakah ℏ utang terpisah dari c  
  *Diuji:* Apakah ℏ merupakan utang konstanta terpisah dan apakah batas kecepatan kuantum sama dengan kerucut kausal c  
  *Hasil:* ℏ=1 eksak; v_g^max=1 di k=π/2; c kerucut kausal=1,0000; selisih 0,00; verifikasi paket k0=π/2 memberi v=0,9998≈1  
  *Rujukan:* figur [hbar_c_consistency.png](figur/hbar_c_consistency.png) · dokumen [Teori-Idris.pdf](makalah/Teori-Idris.pdf), [PSI-SIG_Neraca_Jembatan_Dimensi.md](docs/PSI-SIG_Neraca_Jembatan_Dimensi.md)

- **[GUGUR] \[U-K2\] Uji Falsifikasi: Energi Gelap $\Omega_\Lambda$ dari Rasio Spektral** — [dokumen](docs/PSI-SIG_U-K2_OmegaLambda.md)  
  *Langkah:* Menguji klaim fraksi mode spektral >1,2 memprediksi Ω_Λ≈0,68 lintas objek dan N  
  *Diuji:* Mode spektral dengan λ_k>1,2 menghasilkan energi gelap kosmologis, Ω_Λ≈0,68  
  *Hasil:* Fraksi >1,2 bergantung objek (0,161–0,435), tak konvergen ke 0,68; ambang tak istimewa; namun fraksi energi di λ>1 universal ≈0,75 (sebaran 0,034), bukan 0,68  
  *Rujukan:* figur [omega_lambda_falsifikasi.png](figur/omega_lambda_falsifikasi.png) · dokumen [Teori-Idris.pdf](makalah/Teori-Idris.pdf), [PSI-SIG_Konstanta_Roadmap.md](docs/PSI-SIG_Konstanta_Roadmap.md)

- **[SEBAGIAN] R3k — Flip-Pachner 4D: Menekan Hub Blok-4 menuju $a_1$ Bersih** — [dokumen](docs/PSI-SIG_R3k_Pachner4D.md)  
  *Langkah:* Menguji aliran flip-Pachner 4D hub-targeted pada blok-4 SIG untuk N=100,150,200,300  
  *Diuji:* Flip-Pachner 4D dapat menekan hub blok-4 ke konstanta terbatas O(1), seperti flip-Delaunay 2D (167→8)  
  *Hasil:* Hub turun dari linear N^0,84 menjadi sub-linear N^0,33 (penekanan 3,1x di N=300), tapi tetap floor, bukan O(1); a1/a0 tetap positif 0,012–0,016, dimensi ≈4 (3,99–4,46)  
  *Rujukan:* figur [r3k_pachner4d.png](figur/r3k_pachner4d.png)

- **[CAMPURAN] R-Planck — Kesetaraan Informasi–Energi di Titik "Kun"** — [dokumen](docs/PSI-SIG_RPlanck_InfoEnergi.md)  
  *Langkah:* Menghitung spektrum graf (benih, blok-4, bola-2D, Poisson-3D) untuk menguji I→E, suhu, dan ekuipartisi  
  *Diuji:* Apakah kesetaraan I=E_Planck terealisasi terukur, dan sejauh mana ia prediksi vs kalibrasi  
  *Hasil:* E=N=I eksak untuk semua objek; T=dE/dS=1/β dengan rasio median 1,0003; C≈d_s/2 (blok-4 d_s≈4,3, C≈2,1); E_Planck absolut tetap kalibrasi, bukan turunan  
  *Rujukan:* figur [rplanck_infoenergi.png](figur/rplanck_infoenergi.png)

- **[LOLOS] U-K1 — Membaca $G$ dari Kelengkungan Spektral** — [dokumen](docs/PSI-SIG_U-K1_BacaG.md)  
  *Langkah:* Mengukur eksponen skala a1 pada S², S³, blok-4; menetapkan G=a² via kalibrasi a.  
  *Diuji:* Klaim bahwa kelebihan a1/a0 atas floor berkoordinasi-cocok berskala N pangkat -2/d, menandai a1 mengukur R.  
  *Hasil:* S³ mengunci hukum nyaris sempurna (eksponen -0,670 vs prediksi -0,667, R²=0,996); blok-4 eksponen -0,53 konsisten dengan prediksi -0,50, R²=0,89.  
  *Rujukan:* figur [uk1_baca_G.png](figur/uk1_baca_G.png)

- **[LOLOS] U1/R5 — Gravitasi Kuantum: Integral-Lintasan atas Geometri Informasi** — [dokumen](docs/PSI-SIG_R5_GravitasiKuantum.md)  
  *Langkah:* Menjalankan Monte Carlo integral-lintasan atas triangulasi-4D untuk menguji peluruhan fluktuasi kurvatur  
  *Diuji:* Apakah fluktuasi kurvatur geometri meluruh (limit klasik GR) atau bertahan (gravitasi kuantum sejati) pada volume besar  
  *Hasil:* σ(a1)∝ν^-0,494 (dekat CLT -0,5); δ∝ν^-0,30 karena ⟨a1⟩∝ν^-0,20; ds≈3,7, hub ~43 stabil lintas κ2∈[-1,1,5]  
  *Rujukan:* figur [r5_gravitasi_kuantum.png](figur/r5_gravitasi_kuantum.png)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* kode [PSI-SIG_R4_Kesatuan.tex](kode/PSI-SIG_R4_Kesatuan.tex)

<a name="fase-3"></a>
## Fase 3 — Materi, waktu, gauge, dan kosmologi

*14 Juli 2026 – 16 Juli 2026*

Program meluas ke materi (keadaan terikat pada cacat topologis), waktu (hipotesis Driston: wadah berkapasitas tetap I + E dan panah waktu), graviton dari ansambel Pachner-4D, foliasi kausal ala CDT, dan kosmologi (energi gelap sebagai vakum spektral, bentuk persamaan Friedmann). Rangkaian gauge membangun Z₂ → U(1) → SU(2) → SU(3) × SU(2) × U(1), dan rangkaian generasi fermion mencoba menurunkan cacah tiga. Pada 16 Juli diuji pelanggaran Bell, keterjeratan multipartit, dan spektrum fluktuasi CMB. Peta jalan dimulai 15 Juli, dan server komputasi jarak jauh disiapkan untuk uji berskala besar.

### 14 Juli 2026

- **[CAMPURAN] Arah (1) — Materi dari Graf: Keadaan-Terikat pada Cacat Topologis** — [dokumen](docs/PSI-SIG_Materi_CacatTopologis.md)  
  *Langkah:* Membangun graf kerucut dengan disklinasi q=5,6,7, kekosongan, dan gumpalan; menguji keterikatan mode  
  *Diuji:* Apakah cacat topologis (disklinasi, kekosongan, gumpalan) pada graf mengikat keadaan-terlokalisasi sejati sebagai partikel  
  *Hasil:* Disklinasi q=5,6,7 tak mengikat (λmax=1,5391 identik, tepi cakram); kekosongan mengikat λb=1,5164, gap 48× spasi, PR 23,2→22,2 jenuh, ξ 1,62→1,65; cacah aditif 1,2,3 lalu hibridisasi pada 4 cacat rapat  
  *Rujukan:* figur [matter_defect_states.png](figur/matter_defect_states.png)

- **[CAMPURAN] Materi di 3+1D — Ambang Keadaan-Terikat pada Cacat** — [dokumen](docs/PSI-SIG_Materi_3plus1D.md)  
  *Langkah:* Menguji binding cacat kekosongan dan blob-atraktif di kisi ℤ⁴ torus murni  
  *Diuji:* Apakah keadaan-terikat pada cacat topologis materi-2D berpindah ke ruang-waktu 4D emergen  
  *Hasil:* Kekosongan tak mengikat (PR 54→143→246, ekstended); blob-atraktif mengikat kuat (PR jenuh 4,2→3,4→4,1, gap=16×, cacah aditif eksak 1,2,3,4 pada λb=1,025).  
  *Rujukan:* figur [matter_4d_threshold.png](figur/matter_4d_threshold.png)

- **[CAMPURAN] Hipotesis Driston — Wadah Ber-Kapasitas Tetap $I{+}E$** — [dokumen](docs/PSI-SIG_Driston_WadahIE.md)  
  *Langkah:* Menghitung I,E via matriks-kepadatan graf untuk 7 geometri dan lintasan kun bertahap  
  *Diuji:* Hipotesis Driston: entitas fundamental sebagai wadah I+E berkapasitas tetap, I meluruh menjadi E  
  *Hasil:* I+E=ln N kekal eksak; E≤ln2 terverifikasi (dimer-gas E=0,6931); geometri nyata f_E≈0,01–0,05 (99% laten); namun E_Planck & t<0 dikoreksi jadi kalibrasi dan 'di luar waktu'  
  *Rujukan:* figur [driston_hypothesis.png](figur/driston_hypothesis.png)

- **[CAMPURAN] Driston → Panah Waktu — Satu Akar, Panah Sejajar** — [dokumen](docs/PSI-SIG_Driston_PanahWaktu.md)  
  *Langkah:* Membuktikan monotonisitas kun-flow dan menguji keterkaitan tiga panah waktu ke satu proses generatif  
  *Diuji:* Apakah tiga panah waktu (termodinamik, kosmik, dinamik) berakar pada satu proses generatif yang sama  
  *Hasil:* Panah-1 terbukti teorema (E naik 0→0,0455); panah-2 nyata namun f_E meluruh; panah-3 sugestif, ⟨r⟩:0,532→0,582 mendekati GUE (0,600), memakai universalitas RMT  
  *Rujukan:* figur [driston_arrow_time.png](figur/driston_arrow_time.png)

- **[LOLOS] Jam Peluruhan Driston — Menyematkan $t_P$ ke $I\to E$** — [dokumen](docs/PSI-SIG_Driston_JamPeluruhan.md)  
  *Langkah:* Menyematkan jam batas-kecepatan-kuantum (ML/MT) ke parameter kun peluruhan Driston I→E, uji lintas graf  
  *Diuji:* Apakah peluruhan I→E punya waktu terukur dan apakah butir-waktu ML universal lintas geometri graf  
  *Hasil:* τ=0: tick divergen ∞ (TIMELESS); τ=1: t⊥ ML=1,571 t_P, MT=5,76 t_P; identik 1,571 t_P di 4 graf; evolusi nyata blok-4 t1/2=3,2 t_P, dimer-gas 0,79 t_P  
  *Rujukan:* figur [driston_clock.png](figur/driston_clock.png)

- **[CAMPURAN] Satu Waktu, Dua Wajah — Apakah $\tau$ (kun) $=$ $s$ (uniter)?** — [dokumen](docs/PSI-SIG_Driston_SatuWaktu.md)  
  *Langkah:* Menguji apakah parameter peluruhan τ kun-flow sama dengan waktu evolusi uniter s  
  *Diuji:* Hipotesis τ=s: parameter peluruhan kun-flow identik dengan waktu evolusi kuantum uniter e^(-iLs)  
  *Hasil:* Kun-flow: I turun 6,685→6,639 (Δ=-0,045), non-uniter. Uniter: S_vN invarian, simpangan 1,6×10^-15 — τ≠s (H1 gugur-naif). H2: t1/2·σ(λ)≈0,90 tapi rekurensi hanya ~N^-0,16 non-monoton, tersisa ~3%, bukan →0 eksak.  
  *Rujukan:* figur [driston_tau_vs_s.png](figur/driston_tau_vs_s.png)

- **[CAMPURAN] Driston dan Waktu — Bagaimana Waktu Lahir dari Peluruhan Informasi** — [dokumen](docs/PSI-SIG_Driston_dan_Waktu.md)  
  *Langkah:* Membuktikan teorema monotonisitas kun, menguji penyatuan τ dan s, mengaudit ulang klaim rekurensi/revival  
  *Diuji:* Apakah τ=s valid secara fisis, dan apakah revival kuantum meluruh eksak ke nol saat N besar  
  *Hasil:* dE/dτ≥0 terbukti (E:0→0,0455 monoton); τ=s ditolak (melanggar unitaritas); klaim revival→0 dikoreksi jadi ⟨P⟩∞≈0,034, 0,043, 0,024, 0,027, 0,025 (~3%), non-monoton, bukan nol eksak  
  *Rujukan:* figur [driston_arrow_time.png](figur/driston_arrow_time.png), [driston_clock.png](figur/driston_clock.png), [driston_tau_vs_s.png](figur/driston_tau_vs_s.png), [driston_honesty.png](figur/driston_honesty.png) · dokumen [PSI-SIG_Driston_PanahWaktu.md](docs/PSI-SIG_Driston_PanahWaktu.md), [PSI-SIG_Driston_JamPeluruhan.md](docs/PSI-SIG_Driston_JamPeluruhan.md), [PSI-SIG_Driston_SatuWaktu.md](docs/PSI-SIG_Driston_SatuWaktu.md), [PSI-SIG_Driston_WadahIE.md](docs/PSI-SIG_Driston_WadahIE.md)

- **[LOLOS] U-R5+ — Graviton tak-bermassa dari ansambel Pachner-4D** — [dokumen](docs/PSI-SIG_U-R5%2B_Graviton.md)  
  *Langkah:* Menguji laju penutupan celah spektral dan DOS inframerah ansambel graf-4D untuk identifikasi graviton  
  *Diuji:* apakah mode-terendah geometri graf tak-bermassa (celah menutup) atau bermassa (celah jenuh)  
  *Hasil:* λmin~N^-0,571, prediksi -0,500 dalam CI95 [-0,678,-0,458]; DOS Z⁴ ~λ^1,78 (prediksi λ²); kontrol bermassa jenuh ke 0,08  
  *Rujukan:* figur [graviton_massless.png](figur/graviton_massless.png)

- **[CAMPURAN] U-R5++ — Memisahkan spin-2: apakah graviton kita graviton tensor sejati?** — [dokumen](docs/PSI-SIG_U-R5%2B%2B_Spin2.md)  
  *Langkah:* Memisahkan komponen spin-2 dari spin-0 pada kurvatur Ollivier graf SIG  
  *Diuji:* Apakah kurvatur graf memuat spin-2 traceless melampaui mode konformal dan merambat tak-bermassa di inframerah  
  *Hasil:* f_spin-2=0,45–0,65, di atas kontrol konformal 0,31 (misal 0,53 vs 0,31 pada N=400), tapi kelebihan menyusut +0,34→+0,20→+0,21→+0,13 dan daya IR 0,046 vs null 0,071  
  *Rujukan:* figur [spin2_decomposition.png](figur/spin2_decomposition.png)

- **[LOLOS] U-Extended — Fase-4D terentang dari foliasi kausal** — [dokumen](docs/PSI-SIG_U-Extended.md)  
  *Langkah:* Membangun geometri 4D berfoliasi kausal (lembar 3D × tautan kausal) dan menguji tiga pintu.  
  *Diuji:* Apakah foliasi kausal menghasilkan fase-4D terentang yang membuka IR dan korelator posisi-ruang.  
  *Hasil:* Eksponen diameter N^0,240 (≈N^1/4), IR terbuka 12× (λmin 0,0097 vs 0,0572), korelator posisi-ruang meluruh mulus hingga 6 kulit.  
  *Rujukan:* figur [extended_geometry.png](figur/extended_geometry.png)

- **[LOLOS] Kosmologi Driston — Energi-gelap sebagai vakum spektral** — [dokumen](docs/PSI-SIG_Driston_Kosmologi.md)  
  *Langkah:* Menguji persamaan-keadaan energi-gelap w lintas-ukuran graf dan geometri kontrol  
  *Diuji:* Prediksi falsifiabel w≥−1 selalu (larangan phantom), dipaksa penguncian jejak Tr L_sym=N dan ketaksamaan Jensen  
  *Hasil:* ⟨λ⟩=1,0000000000 di N=750–8100 memaksa w_vakum=−1 eksak; w_fluktuasi≈−0,94 (kontrol crumpled −0,93); f_I→1 menuju 0,9957 (dominasi vakum tumbuh)  
  *Rujukan:* figur [driston_cosmology.png](figur/driston_cosmology.png)

- **[CAMPURAN] U-Friedmann — Dinamika ekspansi dari Driston** — [dokumen](docs/PSI-SIG_U-Friedmann.md)  
  *Langkah:* Menurunkan a(t) dan laju ekspansi dari w terukur serta identitas N=a⁴  
  *Diuji:* Apakah percepatan kosmik dan identitas de Sitter⟺laju-kun tetap dapat diturunkan, bukan diandaikan  
  *Hasil:* q=-0,91 dari w=-0,94 (percepatan); ln N linear, kemiringan=4H, residual 10^-6; Ω_m=0,30 cocok tapi bersyarat; bentuk-Friedmann tetap diandaikan; gap problem-CC 10^123 orde tak terpecahkan  
  *Rujukan:* figur [friedmann_dynamics.png](figur/friedmann_dynamics.png)

- **[LOLOS] Interaksi antar-Driston & Energi-Gelap — satu sektor spektral** — [dokumen](docs/PSI-SIG_Driston_Interaksi.md)  
  *Langkah:* Menyambungkan Driston dengan jembatan graf, mengukur spektrum L_sym, mode relatif, neraca info-energi  
  *Diuji:* Apakah jembatan antar-Driston melahirkan mode kolektif di sektor energi-gelap yang menyimpan energi secara laten  
  *Hasil:* λrel ∝ g1,00 (linear); E_int negatif di semua jenis Driston (bola-3D −0,0026, ER −0,0063, cincin-1D −0,0607); tepat M−1 mode kolektif IR (1, 3, 7 untuk M=2, 4, 8)  
  *Rujukan:* figur [driston_interaction.png](figur/driston_interaction.png)

- **[CAMPURAN] U-Gaya-Driston — Hukum-gaya efektif antar-Driston** — [dokumen](docs/PSI-SIG_U-Gaya-Driston.md)  
  *Langkah:* Menguji hukum-gaya efektif antar-Driston via kanal materi dan kanal gelap (Casimir)  
  *Diuji:* Apakah dua Driston menghasilkan gaya 1/r (kandidat gravitasi/materi-gelap) di substrat kisi  
  *Hasil:* Kanal materi mati (Δλ∼10⁻¹⁵); kanal gelap tarik nyata, E_int negatif monoton (r=5–9), tapi peluruh sebagai r⁻⁶,⁶, bukan 1/r — materi-gelap-sebagai-mode-kolektif difalsifikasi  
  *Rujukan:* figur [driston_force.png](figur/driston_force.png)

- **[CAMPURAN] U-Materi-gelap-b — Kandidat materi-gelap di jalur-geometri** — [dokumen](docs/PSI-SIG_U-Materi-gelap-b.md)  
  *Langkah:* Menguji celah-spektral geometri-terentang dan tiga watak kandidat materi-gelap mode-terisolasi  
  *Diuji:* Apakah geometri-terentang punya celah tersembunyi, dan apakah mode-gelap bermassa, non-radiatif, collisionless  
  *Hasil:* Band-tail intrinsik gugur (ruang-emergen homogen tak menyembunyikan sektor-terlokalisasi); celah [1,44,2] ditemukan; mode terisolasi lolos 3 uji: non-radiatif (~4×10⁻²⁹ vs ~83), collisionless (k→k eksak), gravitasi-lokal (K +49%, Δ=0,58 E_P)  
  *Rujukan:* figur [darkmatter_geometric.png](figur/darkmatter_geometric.png)

- **[CAMPURAN] U-Foliasi-Emergen — Waktu lahir dari kausalitas, bukan dipasang** — [dokumen](docs/PSI-SIG_U-Foliasi-Emergen.md)  
  *Langkah:* Menguji pemulihan waktu via mode-Fiedler pada graf foliasi dan causal-set, plus uji ekstensi-ruang  
  *Diuji:* Apakah foliasi waktu muncul intrinsik dari struktur kausal, bukan dipasang sebagai template  
  *Hasil:* Fiedler memulihkan waktu: |corr|=0,986 (template) dan 0,952 (causal-set murni, non-degenerat); kontrol akausal gagal (0,065); ekstensi-ruang gagal: diameter jenuh di 6, klastering 0,002  
  *Rujukan:* figur [foliasi_emergen.png](figur/foliasi_emergen.png)

- **[CAMPURAN] U-Ruang-Emergen — Ruang-3D dari dinamika, bukan template** — [dokumen](docs/PSI-SIG_U-Ruang-Emergen.md)  
  *Langkah:* Menguji tiga mekanisme kelahiran ruang-3D (ensemble Euclidean, aturan-tumbuh, kausalitas) secara berdampingan  
  *Diuji:* Apakah ruang-3D manifold lahir intrinsik dari dinamika, bukan dipasang sebagai template geometris  
  *Hasil:* Ensemble Euclidean-3D CRUMPLED (d_haus tak pernah capai 3); aturan-tumbuh beri ruang deg-terbatas tapi separuh-terentang (N^0,19); kausalitas beri waktu (|corr|=0,95) namun non-lokal  
  *Rujukan:* figur [ruang_emergen.png](figur/ruang_emergen.png)

- **[LOLOS] U-CDT-3D — Foliasi-kausal menyembuhkan crumpling** — [dokumen](docs/PSI-SIG_U-CDT-3D.md)  
  *Langkah:* A/B kompleks (2+1)D CDT identik, dengan/tanpa guard-foliasi, 48000 flip  
  *Diuji:* Foliasi-kausal + dinamika-Pachner bersama menyembuhkan crumpling, tak seperti masing-masing sendiri  
  *Hasil:* CV profil-volume turun dari 0,24±0,02 jadi 0,019±0,003 (12× lebih rata); @48k rasio 32×; d_haus naik 2,50→2,62; robust lintas-3-benih tanpa tumpang-tindih  
  *Rujukan:* figur [cdt3d.png](figur/cdt3d.png)

- **[LOLOS] U-CDT-4D — Foliasi-kausal di ruang-waktu (3+1)** — [dokumen](docs/PSI-SIG_U-CDT-4D.md)  
  *Langkah:* Uji A/B kompleks CDT-4D identik, bandingkan trajektori CV-volume tanpa-kendala vs foliasi-kausal selama 100k flip  
  *Diuji:* Apakah foliasi-kausal di (3+1)D mencegah kolaps-volume yang membuat crumpling, seperti di (2+1)D  
  *Hasil:* CV-volume tanpa-kendala naik monoton 0,17→0,18→0,22→0,25→0,32; foliasi-CDT terikat stasioner ~0,09; 3-benih 40k: tanpa-kendala 0,13±0,03 vs foliasi 0,069±0,010  
  *Rujukan:* figur [cdt4d.png](figur/cdt4d.png) · kode [tifpy_generative.py](kode/tifpy_generative.py)

- **[CAMPURAN] U-CDT-Volume — Dimensi-spektral CDT-4D di volume-besar + kalibrasi isotropik** — [dokumen](docs/PSI-SIG_U-CDT-Volume.md)  
  *Langkah:* Mengukur dimensi-spektral CDT-4D di tangga volume besar, lalu mengkalibrasi estimator pada torus-4 Kuhn isotropik  
  *Diuji:* Apakah dimensi-spektral (heat-trace) CDT-4D di volume-besar menunjukkan d_s→4 sesuai hipotesis ruang-waktu 4D  
  *Hasil:* UV d_s≈2 kebal-volume (1,92→1,96, sidik-jari AJL); IR CDT T-tetap menembus ke 5,54 (anisotropi+bias-estimator); torus-4 Kuhn isotropik konvergen monoton 5,78→4,12 menuju 4.  
  *Rujukan:* figur [cdt_isotropic.png](figur/cdt_isotropic.png), [cdt_volume.png](figur/cdt_volume.png)

- **[CAMPURAN] U-CDT-isotropik-dinamik — Ensembel-CDT-4D kubik ($T=L=N^{1/4}$)** — [dokumen](docs/PSI-SIG_U-CDT-isotropik-dinamik.md)  
  *Langkah:* Membangun ensembel CDT-4D kubik isotropik-dinamik (L=4,5,6), uji A/B foliasi vs kontrol  
  *Diuji:* Apakah ensembel-CDT-4D dinamik-isotropik mempertahankan d_s→4?  
  *Hasil:* CV-volume foliasi 0,017–0,044 vs kontrol 0,211–0,279 (5–16× lebih homogen); hub terbatas ~60–80 (hub-floor hilang); namun d_s tetap ≈2,3 di kedua lengan, tak mencapai 4  
  *Rujukan:* figur [cdt_isodynamic.png](figur/cdt_isodynamic.png)

- **[RANCANGAN] U-CDT-Nbesar — Persiapan uji-penentu #1 → level-3 (SIAP-KIRIM)** — [dokumen](docs/PSI-SIG_U-CDT-Nbesar_SIAP.md)  
  *Langkah:* Menyiapkan skrip skalabel, amplop sumber-daya terukur, dan validasi lokal untuk uji-penentu CDT-4D  
  *Diuji:* Hipotesis bahwa ds-foliasi naik menuju 4 di L=20 sementara kontrol tidak, syarat gate ke level-3  
  *Hasil:* L=8 tervalidasi: ds foliasi=6,48 CV=0,007 vs kontrol ds=6,56 CV=0,226 (32× pisah); uji-penentu L=20 belum dijalankan, butuh RAM ≥24 GiB  
  *Rujukan:* figur [ucdt_nbesar_prep.png](figur/ucdt_nbesar_prep.png) · kode [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [driston_1bit_planck.png](figur/driston_1bit_planck.png), [driston_spectral_view.png](figur/driston_spectral_view.png)

### 15 Juli 2026

- **[RANCANGAN] Spesifikasi VPS untuk U-CDT-Nbesar — uji-penentu #1 ke level-3** — [dokumen](docs/PSI-SIG_Spek_VPS_U-CDT-Nbesar.md)  
  *Langkah:* Menyusun spesifikasi VPS (RAM, CPU, disk, provisi) untuk menjalankan uji-penentu L=20 U-CDT-Nbesar  
  *Rujukan:* kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py), [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py), [tifpy_simplicial.py](kode/tifpy_simplicial.py)

- **[RANCANGAN] Konfigurasi VPS → Remote-Compute Claude Science (langkah demi langkah)** — [dokumen](docs/PSI-SIG_Setup_VPS_RemoteCompute.md)  
  *Langkah:* Menyiapkan VPS (SSH, conda, env tifpy, modul) untuk remote-compute U-CDT-Nbesar  
  *Rujukan:* kode [tifpy_generative.py](kode/tifpy_generative.py), [tifpy_spectral.py](kode/tifpy_spectral.py), [tifpy_kuhn.py](kode/tifpy_kuhn.py), [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py), [tifpy_simplicial.py](kode/tifpy_simplicial.py)

- **[CAMPURAN] U-R5++b — Graviton merambat: spin-2 pada geometri terentang** — [dokumen](docs/PSI-SIG_U-R5%2B%2Bb_GravitonMerambat.md)  
  *Langkah:* Menguji stabilitas kelebihan spin-2 dan propagasi inframerah pada geometri terentang vs crumpled  
  *Diuji:* apakah kelebihan spin-2 berhenti meluruh dengan N, dan apakah spin-2 kini merambat di inframerah  
  *Hasil:* Kelebihan spin-2 stabil di sekitar +0,49 tanpa meluruh (N=450→3200); namun panjang-korelasi tetap ξ≈1,8, tak melebar dengan N — propagasi belum terbukti  
  *Rujukan:* figur [r5ppb_spin2.png](figur/r5ppb_spin2.png)

- **[LOLOS] U-R5++c — Propagator-medan spin-2: graviton merambat** — [dokumen](docs/PSI-SIG_U-R5%2B%2Bc_PropagatorSpin2.md)  
  *Langkah:* Menguji propagator medan spin-2 linier pada geometri terentang vs crumpled, dibanding skalar tak-bermassa  
  *Diuji:* Apakah propagator spin-2 L_E+κ⊥ melebar dengan N (merambat) dan sefooting dengan medan skalar tak-bermassa  
  *Hasil:* ξ_prop-spin2 terentang naik monoton 0,98→1,97 (N=900-3200); crumpled runtuh ke 1,39; rasio spin2/skalar konvergen ke ~0,75, tidak runtuh  
  *Rujukan:* figur [r5ppc_propagator.png](figur/r5ppc_propagator.png)

- **[CAMPURAN] U6 — Gravitasi entropik: Newton dari entropi-jerat + ekuipartisi** — [dokumen](docs/PSI-SIG_U6_GravitasiEntropik.md)  
  *Langkah:* Menguji rantai Verlinde (entropi-jerat→sekrup-holografik→ekuipartisi→gaya) di geometri SIG  
  *Diuji:* Apakah rantai Verlinde merakit hukum Newton F∝1/r^(d-1) pada SIG tanpa menempel apa pun  
  *Hasil:* Hukum-luas terbukti (SIG p=1,13, q=0,10); sekrup-holografik eksak (beda-hingga CV=0); ekuipartisi C=1,0000; F·r² konvergen plateau 0,071→0,098; namun η non-universal, G=1/(4η) tak absolut  
  *Rujukan:* figur [entropic_gravity.png](figur/entropic_gravity.png)

- **[SEBAGIAN] U7 — Kunci-nilai G: bukti-silang geometrik ↔ termodinamik** — [dokumen](docs/PSI-SIG_U7_KunciG.md)  
  *Langkah:* Membandingkan G geometrik (a², U-K1) dengan G termodinamik dari entropi-horizon tiga cacah-mikrostate  
  *Diuji:* Apakah G-termodinamik dapat terkunci ke G-geometrik—sama skala dan koefisien—lewat cacah-mikrostate horizon yang benar  
  *Hasil:* G∝a² dari kedua jalur, skala-Planck sama; cacah 1-bit/sel: G_thermo=0,36 a², cocok a² dalam faktor 2,77=4ln2; koefisien 1/4 tetap input-universal  
  *Rujukan:* figur [u7_lockG.png](figur/u7_lockG.png)

- **[SEBAGIAN] U-CDT-Dimensi-Lorentzian — estimator Lorentzian-asli membongkar pin heat-trace** — [dokumen](docs/PSI-SIG_U-CDT-Dimensi-Lorentzian.md)  
  *Langkah:* Mengukur dimensi Myrheim–Meyer pada ansambel CDT-dinamik versus referensi terkalibrasi  
  *Diuji:* Pin d_s≈2,3 pada ansambel-CDT-dinamik adalah artefak-estimator, bukan geometri sub-4D fisis  
  *Hasil:* d_MM naik 2,34→3,82 saat ukuran interval 38→395, selalu ≥ torus-4D (2,06–3,09); gap ke ideal-4D menyusut 1,71→0,24, tetapi konvergensi ke tepat 4 tak-stabil  
  *Rujukan:* figur [cdt_dim_lorentzian.png](figur/cdt_dim_lorentzian.png)

- **[KAJIAN] Analisis lintas-kerangka — empat usulan ToE model-lain sebagai bahan** — [dokumen](docs/PSI-SIG_Analisis_Kerangka_Lain.md)  
  *Langkah:* Menguji klaim terverifikasi dari empat usulan ToE model-lain terhadap kerangka PSI/SIG  
  *Diuji:* Postulat waktu-modular MIG (K=-lnρ) sebagai padanan pembelahan dua-waktu s/τ Teori Idris  
  *Hasil:* K=βL_sym+lnZ terbukti eksak (residual 10^-16 di β=0,5/1/2); belah dua-waktu: suku modular Δ=0 (waktu-s), disipatif Δ=+0,034 (waktu-τ); D_H≈2,5 Qwen sejajar d_s→2 kita  
  *Rujukan:* figur [toe_frameworks_analysis.png](figur/toe_frameworks_analysis.png) · data [toe_comparison.csv](data/toe_comparison.csv)

- **[LOLOS] U-Gauge-Holonomi (batu-pertama #6) — koneksi ber-holonomi terkuantisasi dari graf** — [dokumen](docs/PSI-SIG_U-Gauge-Holonomi.md)  
  *Langkah:* Menguji holonomi koneksi pada graf triangulasi dengan disklinasi via Gauss–Bonnet diskret dan kerucut buka-gulung  
  *Diuji:* Hipotesis bahwa graf-informasi dengan disklinasi membawa koneksi ber-holonomi terkuantisasi, tak-gayut-lintasan, dan aditif  
  *Hasil:* Holonomi terkuantisasi tepat dalam satuan 60°=π/3; konstan +60° untuk ρ<2,5/3,5/4,5 (null q=6: 0° di semua radius); aditif pada dua-cacat; kekal-topologis.  
  *Rujukan:* figur [gauge_holonomy.png](figur/gauge_holonomy.png)

- **[KAJIAN] Analisis MAIN.pdf (buku-kripto "Idris") — gem Z₂-gauge untuk batu-2 #6** — [dokumen](docs/PSI-SIG_Analisis_BukuKripto_Z2Gauge.md)  
  *Langkah:* Menganalisis klaim isospektral buku-kripto; menguji coboundary vs frustrasi Z₂ pada torus 16×16  
  *Diuji:* Klaim buku bahwa isospektralitas spec(A)=spec(A0) berlaku umum, termasuk untuk signing terfrustrasi dengan fluks-Z₂ non-trivial  
  *Hasil:* Coboundary: isospektral eksak (‖Δspec‖=0); frustrasi dua-vorteks: ‖Δspec‖∞=0,227, λmin bergeser -4,000→-3,984; switching acak: ‖Δspec‖=1,6×10⁻¹⁴ (gauge-invariant); buku over-claim isospektralitas universal  
  *Rujukan:* figur [z2_gauge.png](figur/z2_gauge.png) · data [z2gauge.json](data/z2gauge.json)

- **[LOLOS] U-Gauge-Batu3 — menaikkan grup gauge Z₂ → U(1) → SU(2)** — [dokumen](docs/PSI-SIG_U-Gauge-Batu3_SU2.md)  
  *Langkah:* Menguji tangga gauge Z₂⊂U(1)⊂SU(2) via magnetic-Laplacian kisi-torus dan simulasi MC Yang-Mills  
  *Diuji:* Hipotesis bahwa struktur-gauge graf-informasi naik-tangga kontinu Z₂⊂U(1)⊂SU(2) dengan sifat gauge-sejati bertahan di tiap tingkat  
  *Hasil:* Invariansi-gauge ‖Δspec‖∞=10⁻¹⁴ pada U(1) dan SU(2); jembatan Z₂⊂U(1) di Φ=π sebesar 1,2×10⁻¹⁴; komutator SU(2) ‖[Ux,Uy]‖=0,90; ⟨W⟩ naik dari -0,01 ke 0,62  
  *Rujukan:* figur [gauge_ladder.png](figur/gauge_ladder.png) · data [u1_gauge.json](data/u1_gauge.json), [su2_mc.json](data/su2_mc.json)

- **[LOLOS] U-Gauge-Batu4 — kopling materi–gauge: proto-materi bermuatan SU(2)** — [dokumen](docs/PSI-SIG_U-Gauge-Batu4_MateriGauge.md)  
  *Langkah:* Kopel mode-terikat cacat-topologis ke koneksi-SU(2); uji rep, muatan-AB, belah-Higgs, interaksi dua-defek  
  *Diuji:* Proto-materi cacat-topologis membawa muatan-gauge sejati: doublet-SU(2), muatan-terkuantisasi, interaksi-gauge berjangkau  
  *Hasil:* Tiga-dari-tiga hipotesis LULUS: splitting 1,4×10⁻¹⁴ (doublet), amplitudo 2,82 periodik-2π (muatan=1), modulasi fluks 0,047 meluruh 0,082→0,047→0,036→0,021 (interaksi)  
  *Rujukan:* figur [matter_gauge.png](figur/matter_gauge.png) · data [matter_gauge.json](data/matter_gauge.json)

- **[NASKAH] Konsolidasi Arc-Gauge — Utang #6 dari NOL ke SU(2)+materi-bermuatan** — [dokumen](docs/PSI-SIG_Konsolidasi_Gauge.md)  
  *Langkah:* Mengonsolidasikan empat batu gauge menjadi satu narasi dan audit neraca-jujur  
  *Hasil:* Papan-skor #6 gauge naik 0→2, #5 materi 1→2; terbukti holonomi graf, tangga Z₂⊂U(1)⊂SU(2), SU(2) non-Abelian (komutator ‖[Ux,Uy]‖=0,90), materi-bermuatan, pola elektrolemah; utang: turunan-dari-info, SU(3), Higgs dinamik, 4D, α, propagator  
  *Rujukan:* figur [toe_scorecard.png](figur/toe_scorecard.png)

- **[SEBAGIAN] U-CDT-Nbesar — Panen-antara L=16 (dinamik)** — [dokumen](docs/PSI-SIG_U-CDT-Nbesar_Panen_L16.md)  
  *Langkah:* Memanen hasil-antara L=16 (N=65.536) sementara uji-penentu L=20 masih berjalan  
  *Diuji:* Konvergensi dimensi spektral d_s→4 pada N besar dan ketahanan isotropi-foliasi-kausal terhadap crumpling  
  *Hasil:* d_s foliasi-kausal 4,249 (CV 0,0023) vs tanpa-kendala 4,255 (CV 0,169); turun dari L=8 6,48 ke L=16 4,25, CV 72× lebih kecil  
  *Rujukan:* figur [ucdt_L16_harvest.png](figur/ucdt_L16_harvest.png) · kode [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py) · data [ucdt_L16_harvest.json](data/ucdt_L16_harvest.json)

- **[CAMPURAN] U-Gauge-Batu5 — menurunkan grup-gauge dari informasi: SU(2) = penutup-ganda ruang-3D?** — [dokumen](docs/PSI-SIG_U-Gauge-Batu5_TurunanGrup.md)  
  *Langkah:* Menurunkan grup-gauge SU(2) dari SO(3) ruang-3D emergen dan menguji secara numerik  
  *Diuji:* SU(2)-internal materi adalah penutup-ganda (Spin) dari grup-rotasi SO(3) ruang-3D emergen  
  *Hasil:* so(3)≅su(2) terverifikasi (err 0 vs 2); rotasi-spinor 4π eksak; Dirac–Kähler spektrum ±simetrik (err 2×10⁻¹⁴); namun mode-skalar-simpul = vektor, dua SU(2) belum disatukan  
  *Rujukan:* figur [gauge_batu5_derive.png](figur/gauge_batu5_derive.png) · data [batu5_derive.json](data/batu5_derive.json)

- **[LOLOS] U-Gauge-SU(3) — warna & gaya-kuat: kerangka SIG memuat QCD lengkap** — [dokumen](docs/PSI-SIG_U-Gauge-SU3_Warna.md)  
  *Langkah:* Menguji lima klaim QCD: struktur rank-2, rep-kompleks, confinement-MC, Casimir-kuantisasi, confinement-warna singlet  
  *Diuji:* Kerangka SIG dapat memuat struktur QCD lengkap (SU(3)) meski asal-usul warna belum diturunkan dari informasi  
  *Hasil:* Lima dari lima uji lulus: rank-2 Cartan; |d|maks SU(3)=0,577≠0; plaket naik 0,020→0,483; C₂ fundamental=4/3, adjoint=3; barion singlet C₂=0, quark tunggal C₂=4/3  
  *Rujukan:* figur [gauge_su3.png](figur/gauge_su3.png) · data [su3_mc.json](data/su3_mc.json), [su3_struct.json](data/su3_struct.json)

- **[LOLOS] U-Gauge-Model Standar — grup-produk SU(3)×SU(2)×U(1): anomali, hiper-muatan, Weinberg** — [dokumen](docs/PSI-SIG_U-Gauge-ModelStandar.md)  
  *Langkah:* Merakit SU(3)×SU(2)×U(1) dan menguji anomali, penguncian hiper-muatan, serta sudut-Weinberg  
  *Diuji:* Apakah grup-produk Model Standar konsisten-kuantum, hiper-muatan terkunci, dan sin²θW turun dari struktur  
  *Hasil:* Lima dari lima uji lulus: rank total 4, enam anomali batal (<10⁻¹⁵), 20.000 penetapan-Y acak 0% lulus, Q=T₃+Y eksak, sin²θW=3/8=0,375  
  *Rujukan:* figur [gauge_standard_model.png](figur/gauge_standard_model.png) · data [sm_gauge.json](data/sm_gauge.json)

- **[CAMPURAN] U-Fermion-Generasi — menurunkan rep-fermion & tiga-generasi dari SIG** — [dokumen](docs/PSI-SIG_U-Fermion-Generasi.md)  
  *Langkah:* Menguji teorema-indeks diskret pada 5 topologi dan asal cacah-generasi-3 di SIG  
  *Diuji:* Apakah rep-fermion dan cacah-generasi-3 lahir dari struktur topologi-graf SIG, bukan dipasang  
  *Hasil:* dim ker(D)=Σβ cocok 5/5 topologi; mekanisme-generasi genuin (replikasi-topologis); namun b1=k bebas, uji k=0..4 beri b1=0,1,2,3,4 persis — angka-3 tak diturunkan  
  *Rujukan:* figur [fermion_generations.png](figur/fermion_generations.png) · data [fermion_taste.json](data/fermion_taste.json), [fermion_gen.json](data/fermion_gen.json), [fermion_index.json](data/fermion_index.json)

- **[CAMPURAN] U-Distribusi-Lubang Dinamik — menyerang cacah-generasi=3 langsung** — [dokumen](docs/PSI-SIG_U-DistribusiLubang-Dinamik.md)  
  *Langkah:* Tiga uji dinamika-geometri: invariansi-Pachner, gas-cacat ideal, gas-cacat berinteraksi untuk cacah-generasi  
  *Diuji:* Apakah dinamika-geometri SIG memilih cacah-lubang (=generasi) secara spontan, memuncak di 3  
  *Hasil:* Pachner: b₁ konstan=2 (tak memilih). Gas ideal: ⟨b₁⟩=A·e^(−μ) mulus-monoton, b₁=3 hanya 22%. Gas interaksi: puncak P_mode≈37% tapi rasio P_mode/P_tetangga cuma 1,11, posisi bergeser 0→4.  
  *Rujukan:* figur [holes_dynamic.png](figur/holes_dynamic.png) · data [holes_interacting.json](data/holes_interacting.json), [holes_modescan.json](data/holes_modescan.json), [holes_ideal.json](data/holes_ideal.json)

- **[GUGUR] U-Kunci-μ/κ — uji-penentu penguncian rasio-kopling ke skala-Planck (cacah-generasi)** — [dokumen](docs/PSI-SIG_U-KunciMuKappa_Generasi.md)  
  *Langkah:* Mengukur μ dan κ langsung dari spektrum graf-SIG via injeksi cacat dan disklinasi-kerucut  
  *Diuji:* Apakah μ dan κ keduanya terpaku ke skala-Planck sehingga rasio μ/κ menjadi bilangan-murni bernilai 6  
  *Hasil:* μ=0,180/cacat linear eksak; koefisien-κ(Q²)=−3,5×10⁻¹⁵=NOL presisi-mesin (residual 10⁻³²); jadi μ/κ→∞, suku κn² tak ada  
  *Rujukan:* figur [mukappa_lock.png](figur/mukappa_lock.png)

- **[GUGUR] U-Generasi-DuaRute — sektor-R² vs orbifold Dirac–Kähler (uji + pemilihan)** — [dokumen](docs/PSI-SIG_U-Generasi-DuaRute.md)  
  *Langkah:* Menguji sektor-R² (Seeley-a2) dan orbifold Dirac–Kähler untuk cacah-generasi-3, memilih rute terbaik  
  *Diuji:* Apakah sektor-R² (Rute-1) dan reduksi-orbifold Dirac–Kähler (Rute-2) dapat menghasilkan cacah-generasi 3  
  *Hasil:* Kedua rute gagal pada cacah-3: ΔM2 negatif dan tumbuh (-0,051 hingga -0,498, anti-stabil); teorema Lagrange melarang Z3⊂(Z2)^(d/2) di setiap dimensi — Rute-1 tembok-lunak, Rute-2 tembok-keras  
  *Rujukan:* figur [generasi_routes.png](figur/generasi_routes.png)

- **[CAMPURAN] U-Generasi-Rute1-R² — aksi turunan-tinggi eksplisit: κ>0 ada, tetapi ortogonal terhadap generasi** — [dokumen](docs/PSI-SIG_U-Generasi-Rute1-R2.md)  
  *Langkah:* Membangun aksi-R² eksplisit dari kurvatur Regge dan menguji keterkaitannya dengan b1 generasi  
  *Diuji:* Apakah aksi-R² eksplisit memberi ketegaran κ>0 yang memilih cacah-generasi (b1)  
  *Hasil:* κ>0 ada (koefisien Q²=1,0000, κ_geom≈1,097), tetapi ortogonal terhadap b1: flip-Pachner R²:0→4 dengan b1 tetap 2; generasi-lubang S_R²=6n linear (koefisien n²=0,000); minimum (∫R)² di b1≤2, tak pernah 3  
  *Rujukan:* figur [r2_action.png](figur/r2_action.png)

- **[CAMPURAN] U-RepFermion-Irreducible — Kogut–Susskind atas Dirac–Kähler: SIG melahirkan 4 rasa; satu spinor lokal-chiral mustahil (Nielsen–Ninomiya)** — [dokumen](docs/PSI-SIG_U-RepFermion-Irreducible.md)  
  *Langkah:* Menguji isolasi satu spinor Dirac lokal-chiral dari 4 rasa Kogut–Susskind via proyeksi  
  *Diuji:* SIG dapat mengisolasi satu spinor Dirac tak-tereduksi lokal-chiral dari 4 rasa Kogut–Susskind  
  *Hasil:* Λ=S⊗T lahir eksak ([L,R]=0); staggering 16→4 rasa; proyektor rasa-tunggal nonlokal-total (rasio 1,000); Wilson mengangkat doubler tapi {W,ε} pecah 0→2,0  
  *Rujukan:* figur [rep_fermion.png](figur/rep_fermion.png)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [Screenshot 2026-07-15 at 06.54.43.png](figur/Screenshot%202026-07-15%20at%2006.54.43.png), [peta_jalan.png](figur/peta_jalan.png)

### 16 Juli 2026

- **[TERKONFIRMASI] U-FSS-DimensiSpektral — Finite-size scaling d_s(N): penggaris-statik konvergen ke tepat-4; ensembel dinamik L=20 diprediksi baca ≈4,2 (de-risk uji-penentu tanpa VPS)** — [dokumen](docs/PSI-SIG_U-FSS-DimensiSpektral.md)  
  *Langkah:* Memfit model FSS d_s(N)=d∞+cN^-ω pada tangga statik N=20.736–160.000 dan memprediksi L=20 dinamik  
  *Diuji:* Apakah tangga d_s(N) penggaris-statik konvergen tepat ke 4 pada limit N→∞  
  *Hasil:* Model A residual RMS=0,0016; Model B d∞=4,035, R²=1,00000; cek-silang prediksi N=160k =4,118 vs terukur 4,12, selisih 0,002.  
  *Rujukan:* figur [fss_dsN.png](figur/fss_dsN.png) · data [fss_dsN.json](data/fss_dsN.json) · dokumen [PSI-SIG_U-CDT-Volume.md](docs/PSI-SIG_U-CDT-Volume.md)

- **[LOLOS] U-WaktuLokal-JembatanGravitasi — dilasi-waktu gravitasi lahir dari sebaran-spektral lokal SIG** — [dokumen](docs/PSI-SIG_U-WaktuLokal-JembatanGravitasi.md)  
  *Langkah:* Menghitung laju-jam lokal (Var 2-hop) dan redshift vs potensial pada graf torus-3D dan model massa  
  *Diuji:* Dilasi-waktu gravitasi muncul dari sebaran-spektral lokal, menjembatani panah-waktu modular dengan pelambatan-waktu GR  
  *Hasil:* Var lokal tervalidasi vs eigendekomposisi (err 7,8×10⁻16); kontrol-datar dilasi-nol (CV 1,7×10⁻16); massa: laju-jam turun ke 0,497× latar-jauh; redshift vs potensial corr 0,993  
  *Rujukan:* figur [waktu_lokal.png](figur/waktu_lokal.png) · data [waktu_lokal.json](data/waktu_lokal.json)

- **[LOLOS] U-Friedmann-Form — bentuk-persamaan-Friedmann DITURUNKAN dari hukum-luas+ekuipartisi SIG (menutup batas-jujur U-Friedmann lama)** — [dokumen](docs/PSI-SIG_U-Friedmann-Form.md)  
  *Langkah:* Menurunkan bentuk Friedmann H²∝ρ dari hukum-luas dan ekuipartisi lewat dua rute termodinamika independen (sympy).  
  *Diuji:* Apakah rute emergence Padmanabhan dan rute Clausius-horizon menghasilkan Ḣ identik, dan tutup-diri F1+konservasi⟹F2 berhasil.  
  *Hasil:* Kedua rute sympy eksak cocok: selisih=0 vs Friedmann-2; H²=8π/3 L_P²ρ+Λ/3; tutup-diri F1+konservasi⟹F2 selisih=0; cek-numerik match <10⁻¹² untuk w-scan.  
  *Rujukan:* figur [friedmann_form.png](figur/friedmann_form.png) · data [friedmann_form.json](data/friedmann_form.json) · dokumen [PSI-SIG_U-Friedmann.md](docs/PSI-SIG_U-Friedmann.md)

- **[LOLOS] U-Jacobson-Kuantitatif — δU = T·δS sepanjang aliran-Ricci: geometri = termodinamika-informasi (terukur)** — [dokumen](docs/PSI-SIG_U-Jacobson-Kuantitatif.md)  
  *Langkah:* Menghitung triple-termodinamik heat-kernel (U,S,T) sepanjang aliran-Ricci Ollivier diskret pada sfer-takatur  
  *Diuji:* Apakah perubahan-energi-geometrik U sebanding perubahan-entropi-informasi S dengan suhu T=1/t di-set-independen sepanjang aliran-Ricci  
  *Hasil:* Hukum-pertama R²=0,999999; T_eff·t=1,97±0,03 konstan (T=2/t); corr(U,κ)=-1,000 eksak; S naik monoton 5,7878→5,7936; κ runtuh 0,221→0,020 (-91%); kontrol torus-datar lolos  
  *Rujukan:* figur [jacobson_quant.png](figur/jacobson_quant.png) · data [jacobson_result.json](data/jacobson_result.json)

- **[CAMPURAN] U2/R3k-b — Escape-Metropolis vs lantai-hub: hub blok-4 adalah penyangga-dimensi (negatif-instruktif)** — [dokumen](docs/PSI-SIG_U2-R3kb-EscapeHub.md)  
  *Langkah:* Uji escape-Metropolis aksi-derajat vs greedy-floor untuk menekan derajat-hub pada blok-4 Pachner-4D.  
  *Diuji:* Hipotesis bahwa flip-Pachner-4D lanjutan dapat menekan hub N^1/3→O(1) tanpa merusak dimensi-4 bersih.  
  *Hasil:* Escape menurunkan eksponen hub 0,42→0,32 namun lantai tetap N^1/3 (bukan O(1)); menekan hub meruntuhkan d_s (118→4,09±0,08 jadi 28→2,92±0,89), korelasi hub-d_s +0,68 (N=240) dan +0,95 (N=120).  
  *Rujukan:* figur [r3kb_hubflow.png](figur/r3kb_hubflow.png)

- **[LOLOS] U-Flip-Tanda Tensor-Metrik — tanda Lorentzian (−,+,+,+) sebagai nilai-eigen operator-metrik graf (§7 "Makna A")** — [dokumen](docs/PSI-SIG_U-FlipTanda-TensorMetrik.md)  
  *Langkah:* Menghitung nilai-eigen operator-metrik graf dari graf-foliasi-kausal, menguji signature Lorentzian (1,3)  
  *Diuji:* Tensor-metrik-lokal dari graf-foliasi-kausal memiliki tepat satu nilai-eigen negatif, eigen-arah sejajar normal-foliasi  
  *Hasil:* Fraksi signature (1,3) 0,993, cone-consistency |cosθ| 0,997 (min 0,977), fraksi selaras 1,000, kontrol Euclidean 1,000; robustness min 0,96  
  *Rujukan:* figur [metric_signature.png](figur/metric_signature.png) · data [metric_sig.json](data/metric_sig.json), [metric_robust.json](data/metric_robust.json)

- **[LOLOS] U-Bell/CHSH — violasi-Bell dari eigenvektor $L_{\rm sym}$ graf: substrat deterministik-non-lokal = QM sejati (§7 Bell/superdeterminisme)** — [dokumen](docs/PSI-SIG_U-Bell-CHSH.md)  
  *Langkah:* Menghitung CHSH dan concurrence Wootters dari eigenvektor Lsym pada puluhan ribu graf berbobot-acak  
  *Diuji:* Apakah Smax mencapai batas-Tsirelson 2√2 tanpa melampauinya, sesuai kriteria-2 (QM kompleks sejati)  
  *Hasil:* Smax=2,828427=2√2, 0 kasus S>2√2; 18.445 dari 2×10⁴ graf punya eigenvektor terjerat; 97,9% melanggar Bell  
  *Rujukan:* figur [bell_chsh.png](figur/bell_chsh.png)

- **[GUGUR] U-Gaya-Driston vs Keterjeratan — apakah "interaksi = keterjeratan"? (menutup benang §Bell)** — [dokumen](docs/PSI-SIG_U-GayaDriston-vs-Keterjeratan.md)  
  *Langkah:* Membandingkan gaya-Casimir (E_int) dan informasi-mutual I(A:B) dua Driston pada graf sama.  
  *Diuji:* Hipotesis bahwa interaksi (gaya-Driston/Casimir) sama dengan keterjeratan (korelasi-kuantum) antar dua Driston.  
  *Hasil:* Di rezim-bersih (r≥5): E_int<0 (tarik), meluruh |E_int|~r^-5,6 (R²-loglog 0,92); sementara I(A:B)=0 persis (r≥6). Dua besaran terpisah sempurna.  
  *Rujukan:* figur [gaya_vs_entangle.png](figur/gaya_vs_entangle.png) · data [gaya_ent_verdict.json](data/gaya_ent_verdict.json), [gaya_ent_sweep.json](data/gaya_ent_sweep.json)

- **[NASKAH] Teori Idris — Sintesis Capaian & Sumbangannya pada Teka-Teki Fisika yang Belum Terpecahkan** — [dokumen](docs/PSI-SIG_Sintesis_TekaTeki_Fisika.md)  
  *Langkah:* Memetakan temuan CAEM Teori Idris ke 12 teka-teki fisika belum terpecahkan dengan status-jujur  
  *Diuji:* Apakah satu operator Laplacian graf-informasi menjelaskan dimensi, waktu, gravitasi, kuantum, dan gauge sekaligus  
  *Hasil:* Sebagian kuat (signature 99,3%, G=a², Jacobson R²=0,999999, S=2√2 eksak), sebagian parsial (d∞=4,035), dan negatif-tegas pada cacah-3-generasi (tak-terturunkan)  
  *Rujukan:* figur [tekateki_map.png](figur/tekateki_map.png)

- **[LOLOS] U-Multipartite — GHZ vs W dari topologi-graf: aturan "tautan-lintas" menskala ke 3-benda** — [dokumen](docs/PSI-SIG_U-Multipartite-GHZ-W.md)  
  *Langkah:* Menghitung eigenvektor L_sym empat topologi-graf 3-qubit dan 4000 graf-acak, klasifikasi GHZ/W via τ3 dan pairwise-C  
  *Diuji:* Aturan tautan-lintas-bipartisi (teorema graf-produk, U-Bell) menskala ke 3-benda; motif-graf menentukan kelas GHZ vs W  
  *Hasil:* Dimer {000,111}→GHZ τ3=1,0000, pairwise 0; segitiga {001,010,100}→W pairwise=0,667, τ3=0; genericity GHZ 95,9%, W 2,7%, keduanya 2,2%  
  *Rujukan:* figur [multipartite_ghz_w.png](figur/multipartite_ghz_w.png) · data [multipartite.json](data/multipartite.json)

- **[CAMPURAN] U-Multipartite-Q4 — keterjeratan 4-qubit dari topologi-graf: aturan motif→kelas MENSKALA (dengan satu batas-tajam)** — [dokumen](docs/PSI-SIG_U-Multipartite-Q4.md)  
  *Langkah:* Menguji skala aturan motif-graf→kelas keterjeratan 3-qubit ke 4-qubit, termasuk cluster-state  
  *Diuji:* Aturan motif-graf→kelas keterjeratan (GHZ/W/Dicke) menskala ke 4-qubit; cluster-state lahir sebagai eigenvektor Lsym  
  *Hasil:* GHZ₄, W₄, Dicke lahir dari motif berbeda sesuai pola; cluster-state TAK-lahir sebagai eigenvektor tunggal, overlap-maksimum 0,708<1  
  *Rujukan:* figur [multipartite_q4.png](figur/multipartite_q4.png) · data [q4_generic.json](data/q4_generic.json)

- **[LOLOS] U-Dualisme — eksperimen celah-ganda dalam Teori Idris: gelombang, partikel, dan komplementaritas dari satu operator $L_{\rm sym}$** — [dokumen](docs/PSI-SIG_U-Dualisme-GelombangPartikel.md)  
  *Langkah:* Simulasi CTQW celah-ganda, sampling klik Born, dan uji komplementaritas via tautan-lintas graf  
  *Diuji:* Apakah gelombang, partikel, dan komplementaritas which-path adalah satu konsekuensi operator L_sym tunggal  
  *Hasil:* Gelombang: fringe V≈0,71. Partikel: klik Born konvergen y≈50 pada N=30 000. Komplementaritas: V²+D²=1,000000 eksak; endpoint graf-produk V=1,000,E=0 dan Bell V=0,000,E=1  
  *Rujukan:* figur [wave_particle_ti.png](figur/wave_particle_ti.png) · data [wpd.json](data/wpd.json)

- **[GUGUR] U-CMB — apakah Teori Idris menjelaskan sisa-gelombang-latar (CMB)?** — [dokumen](docs/PSI-SIG_U-CMB-GelombangLatar.md)  
  *Langkah:* Menghitung spektrum-daya vakum mode-getar L_sym graf-telanjang, bandingkan dengan n_s CMB.  
  *Diuji:* Fluktuasi-primordial sebagai fluktuasi-vakum mode-getar substrat-SIG menghasilkan spektrum hampir skala-invarian (n_s≈0,965).  
  *Hasil:* Pola n_s≈d; 4D memberi n_s≈2,900, jauh dari n_s=0,965 Planck — spektrum biru-condong, bukan skala-invarian.  
  *Rujukan:* figur [cmb_ti.png](figur/cmb_ti.png) · data [cmb_ps.json](data/cmb_ps.json)

- **[CAMPURAN] U-CMB penuh — spektrum-fluktuasi primordial via pembekuan-horizon** — [dokumen](docs/PSI-SIG_U-CMB-Penuh.md)  
  *Langkah:* Menguji mekanisme pembekuan-horizon pada spektrum mode L_sym untuk menurunkan n_s  
  *Diuji:* Mekanisme pembekuan-horizon meluncurkan n_s dari 2,9 menuju 1 dan menjelaskan tilt-merah via n_s=5−d_s  
  *Hasil:* n_s meluncur dari 2,906 (statik, biru) menjadi 1,0000 (beku-horizon, w=−1); relasi n_s=5−d_s memberi 0,9650 vs CMB 0,9649, tapi ber-syarat ambiguitas-volume  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [cmb_full.png](figur/cmb_full.png) · data [cmb_full.json](data/cmb_full.json)

- **[LOLOS] U-CMB Tier-3 — resep-pembekuan DITURUNKAN dari dinamika-graf (bukan diimpor)** — [dokumen](docs/PSI-SIG_U-CMB-Tier3-PembekuanDiturunkan.md)  
  *Langkah:* Menurunkan persamaan-mode dari aksi-skalar graf-tumbuh lalu mengintegrasikan numerik dari vakum-graf ke super-horizon  
  *Diuji:* Apakah resep-pembekuan Δ²=(H/2π)² muncul sebagai keluaran dinamika-graf, bukan diimpor dari QFT-ruang-lengkung baku  
  *Hasil:* Spektrum datar-eksak, sebaran-relatif 1,3×10⁻¹³; H ekstrak=1,00011 vs input 1,000 (cocok 0,01%); validasi vs de Sitter-eksak galat 0,022%; w=-0,988→0,9633 integrasi vs 0,9640 formula  
  *Rujukan:* figur [cmb_tier3.png](figur/cmb_tier3.png) · data [cmb_tier3.json](data/cmb_tier3.json)

- **[LOLOS] U-CMB Tier-2 — mengapa volume-fluktuasi = volume-SPEKTRAL (resolusi utang-tilt)** — [dokumen](docs/PSI-SIG_U-CMB-Tier2-VolumeSpektral.md)  
  *Langkah:* Menguji warisan volume-spektral via difusi-anomali Sierpinski dan sign-check tilt-merah d_s>4  
  *Diuji:* Tilt-merah teramati menuntut d_s>4, sign-check volume-spektral diuji terhadap nilai independen U-FSS  
  *Hasil:* U-FSS memberi d_s=4,035>4, tanda benar; Sierpinski terukur d_s=1,234 (eksak 1,365), d_H=1,510 (eksak 1,585), d_w=2,337 (eksak 2,322), relasi Einstein terkonfirmasi  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [cmb_tilt_resolusi.png](figur/cmb_tilt_resolusi.png) · data [cmb_diffusion.json](data/cmb_diffusion.json)

- **[LOLOS] U-CDT L=20 — analisis-biaya & jalan-termurah (uji-penentu #1)** — [dokumen](docs/PSI-SIG_U-CDT-L20-OptimasiMurah.md)  
  *Langkah:* Mengimplementasikan PentMeshInt (kunci-tuple, nilai-list) dan memvalidasi d_s lintas-engine-kanonik vs mesin asli untuk L=6,8  
  *Diuji:* Apakah rewrite mesh ke representasi integer/tuple-index mengubah fisika (d_s, f-vektor, Euler) dibanding mesin asli  
  *Hasil:* d_s bit-identik (|Δ|=0,0) untuk L=6 (2,327) dan L=8 (6,126); RAM mesh turun 3,73× dan 3,66×; 2,2–2,4× lebih cepat; proyeksi L=20 5,4 GB  
  *Rujukan:* figur [l20_optimasi.png](figur/l20_optimasi.png), [meshint_validate.png](figur/meshint_validate.png) · kode [tifpy_meshint.py](kode/tifpy_meshint.py), [run_ucdt_nbesar.py](kode/run_ucdt_nbesar.py) · data [l20_opt.json](data/l20_opt.json)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [bell_scatter.json](data/bell_scatter.json), [bell_tsirelson.json](data/bell_tsirelson.json), [fss_predict_interim.json](data/fss_predict_interim.json), [meshint_final.json](data/meshint_final.json), [r3kb_tradeoff.json](data/r3kb_tradeoff.json) · figur [bigbang_ti.png](figur/bigbang_ti.png), [entanglement_ti.png](figur/entanglement_ti.png), [fss_predict_interim.png](figur/fss_predict_interim.png), [penciptaan_planck.png](figur/penciptaan_planck.png), [ucdt_meshint_interim.png](figur/ucdt_meshint_interim.png) · kode [run_ucdt_meshint.py](kode/run_ucdt_meshint.py), [validate_meshint.py](kode/validate_meshint.py)

<a name="fase-4"></a>
## Fase 4 — Konsolidasi, neraca, dan uji penentu L = 20

*17 Juli 2026 – 20 Juli 2026*

Pengguna menyusun analisis menyeluruh dan paket terobosan utang. Protokol status-derivasi dan audit penjangkaran-teorema memilah klaim yang sebenarnya teorema impor (spektrum L_sym, batas Tsirelson, tanda metrik). Daftar Falsifikasi dan Daftar Tokoh dimulai 19 Juli. Uji penentu L = 20 untuk Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 dirancang dan dijalankan; uji diferensial d∞^dyn dan uji konvergensi dua-arah (histeresis) berstatus tak-terputuskan.

### 17 Juli 2026

- **[KAJIAN] Insight Teknologi Praktis dari Teori Idris (PSI/SIG)** — [dokumen](docs/PSI-SIG_Insight_Teknologi_Praktis.md)  
  *Langkah:* Memetakan elemen Teori Idris ke metode praktis siap-pakai dan memberi pagar-kejujuran  
  *Hasil:* Lima metode (dimensi-spektral, diagnostik aliran-dimensi, PentMeshInt dengan 4,27 juta pentachora dan ~3,7× lebih-sedikit RAM, entropi-von-Neumann graf, klasifikasi GHZ/W/Dicke) dinyatakan Siap; ToE tetap di bawah tekanan falsifikasi  

- **[TERKONFIRMASI] Masalah ML/AI Terkini yang Dapat Diatasi Teknologi-Terapan Teori Idris** — [dokumen](docs/PSI-SIG_Riset_MasalahML_TeoriIdris.md)  
  *Langkah:* Memetakan diagnostik spektral-graf Idris ke empat masalah kolaps representasi ML, menguji identitas dengan demonstrasi-komputasi  
  *Diuji:* Tiga klaim: diagnostik mendeteksi over-smoothing; exp S(ρ) = effective-rank; celah-spektral λ₂ menyetel laju-kolaps  
  *Hasil:* Dimensi-efektif meluruh 63,3→2,66; identitas exp S(ρ)=effective-rank(σ²) hingga selisih 5,8×10⁻¹³; korelasi λ₂ dengan laju-kolaps +0,87  
  *Rujukan:* figur [ml_idris_diagnostic.png](figur/ml_idris_diagnostic.png)

- **[KOREKSI] Analisis Menyeluruh & Paket Terobosan Utang Teori Idris** *(tulisan pengguna)* — [dokumen](docs/PSI-SIG_Analisis_Terobosan_Utang.md)  
  *Langkah:* Rediagnosis konfigurasi L=20 dengan estimator return-probability eksak tanpa KPM  
  *Diuji:* Apakah transit menembus 4,0 pada kurva ds(t) adalah bacaan fisis genuin atau artefak ukuran-hingga  
  *Hasil:* Transit menembus 4,0 adalah artefak saturasi; plateau sejati dinamik 4,277, statik 4,138, selisih terhadap FSS Pak Syams 0,015; baris CMB terkait dicabut  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [rediagnosis_L20.png](figur/rediagnosis_L20.png) · kode [estimator_walk_sub.py](kode/estimator_walk_sub.py)

- **[NASKAH] Analisis Menyeluruh & Paket Terobosan Utang Teori Idris** *(tulisan pengguna)* — [dokumen](docs/PSI-SIG_Analisis_Terobosan_Utang%281%29.md)  
  *Langkah:* Rediagnosis d_s L20 pakai estimator walk-sub tanpa KPM; uji toy invarian Jarlskog  
  *Diuji:* Apakah transit d_s menembus 4,0 fisis, dan apakah invarian Jarlskog J tak-nol hanya untuk n=3 generasi  
  *Hasil:* Transit 4,0 terbukti artefak saturasi ukuran-hingga; plateau sejati dinamik 4,277, statik 4,138 (selisih FSS 0,015); J=0 untuk n=2, J≠0 97% untuk n=3  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [rediagnosis_L20.png](figur/rediagnosis_L20.png) · kode [estimator_walk_sub.py](kode/estimator_walk_sub.py), [jarlskog_toy.py](kode/jarlskog_toy.py)

- **[CAMPURAN] U-Jarlskog (G-1): Cacah-Generasi-3 sebagai Anak Panah-Waktu** — [dokumen](docs/PSI-SIG_U-Jarlskog-Cacah3-G1.md)  
  *Langkah:* Menaikkan uji-toy eksternal ke substrat-SIG asli dan menguji prinsip-keharusan panah-waktu  
  *Diuji:* Apakah panah-waktu mengizinkan dan memaksa J≠0 (cacah-generasi-3) via teorema Kobayashi–Maskawa dan genericity  
  *Hasil:* Teorema KM lolos (0/60 konfig n=2 >ambang); genericity lolos (60/60 n=3, median J=1,8×10⁻⁷); kontrol ε=0 eksak; keganjilan 12/12; hukum-fluks gagal, korelasi-rank −0,29  
  *Rujukan:* figur [jarlskog_substrat_asli.png](figur/jarlskog_substrat_asli.png) · kode [jarlskog_toy.py](kode/jarlskog_toy.py)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [fss_fit3.json](data/fss_fit3.json), [jarlskog_necessity.json](data/jarlskog_necessity.json), [jarlskog_real.json](data/jarlskog_real.json), [materi_exchange.json](data/materi_exchange.json), [materi_plus.json](data/materi_plus.json), [ml_idris_demo.json](data/ml_idris_demo.json), [static_ruler.json](data/static_ruler.json), [verifikasi_terobosan2.json](data/verifikasi_terobosan2.json), [vps_l20_snap2.json](data/vps_l20_snap2.json), [vps_l20_snap3_final.json](data/vps_l20_snap3_final.json), [vps_mi_combined.json](data/vps_mi_combined.json) · figur [ds_of_t_diagnostic.png](figur/ds_of_t_diagnostic.png), [fss_harvest_L16.png](figur/fss_harvest_L16.png), [materi_exchange.png](figur/materi_exchange.png), [materi_plus.png](figur/materi_plus.png), [static_ruler_L20.png](figur/static_ruler_L20.png), [ucdt_L20_verdict.png](figur/ucdt_L20_verdict.png), [verifikasi_jarlskog.png](figur/verifikasi_jarlskog.png), [verifikasi_rediagnosis_L20.png](figur/verifikasi_rediagnosis_L20.png) · kode [static_ruler.py](kode/static_ruler.py)

### 18 Juli 2026

- **[LOLOS] U-Jarlskog-Keharusan (G-1b): Panah-Waktu MEMAKSA CP-Violation** — [dokumen](docs/PSI-SIG_U-Jarlskog-Keharusan-Driston-G1b.md)  
  *Langkah:* Menguji konjektur keharusan CP-violation via produksi-entropi pada model-rasa 3×3 terkendali  
  *Diuji:* Sektor tanpa-CP menghasilkan produksi-entropi nol dan karena itu tak-stabil di bawah aliran-waktu  
  *Hasil:* σ(δ)∝J² dengan korelasi r=0,9991; σ(δ=0)=0 dan σ(δ=π)=0 eksak; E-terungkap linear-ganjil dlm J (R²=1,00); J=0 non-kritis pada 10/10 konfigurasi dan generik 12/12 generator  
  *Catatan kemudian:* KMR1 (1 November 2026) menemukan bunyi G-1b — tanda J mengikuti orientasi panah waktu — benar di dalam satu realisasi, tetapi tidak antar-realisasi — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [jarlskog_keharusan_driston.png](figur/jarlskog_keharusan_driston.png)

- **[NASKAH] Analisis Menyeluruh & Paket Terobosan Utang Teori Idris** *(tulisan pengguna)* — [dokumen](docs/PSI-SIG_Analisis_Terobosan_Utang%282%29.md)  
  *Langkah:* Mendiagnosis ulang L=20 dengan estimator walk eksak; menguji FSS statik dan Jarlskog  
  *Diuji:* Apakah transit ds(t) menembus 4,0 bersifat fisis atau artefak saturasi ukuran-hingga; apakah cacah-3 muncul dari Jarlskog  
  *Hasil:* Transit ke 4,0 terbukti artefak; plateau dinamik=4,277, statik=4,138 (selisih validasi 0,015); baris CMB dicabut; FSS statik d∞=4,046±0,006; Jarlskog n=2 nol, n=3 tak-nol (97%)  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [mesin_uji_gelombang2.png](figur/mesin_uji_gelombang2.png), [rediagnosis_L20.png](figur/rediagnosis_L20.png) · kode [estimator_walk_sub.py](kode/estimator_walk_sub.py), [jarlskog_real.py](kode/jarlskog_real.py), [jarlskog_toy.py](kode/jarlskog_toy.py)

- **[KAJIAN] Katalog Temuan-Numerik Khas Teori Idris** — [dokumen](docs/PSI-SIG_Katalog_Temuan_Numerik.md)  
  *Langkah:* Mengkatalogkan 38 temuan-numerik Teori Idris beserta status verifikasi dan arti fisikanya  
  *Hasil:* Katalog mencantumkan 38 temuan-numerik: 8 MAPAN, 19 SEBAGIAN, 4 TEGANGAN, 7 HASIL-NEGATIF; diklaim 38/38 angka-headline cocok teks-asli, nol halusinasi.  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [driston_butirwaktu_MT.json](data/driston_butirwaktu_MT.json), [driston_c_lightcone.json](data/driston_c_lightcone.json), [driston_dispersi_lorentz.json](data/driston_dispersi_lorentz.json), [driston_necessity.json](data/driston_necessity.json), [gerbang_deltaN.json](data/gerbang_deltaN.json), [gerbang_dinamik_wip.json](data/gerbang_dinamik_wip.json), [gerbang_vonis_3titik.json](data/gerbang_vonis_3titik.json), [gpt2_diag_v2.json](data/gpt2_diag_v2.json), [konstanta_idris.json](data/konstanta_idris.json), [konstanta_idris_turunan.json](data/konstanta_idris_turunan.json), [temuan_numerik.json](data/temuan_numerik.json), [verifikasi_terobosan3.json](data/verifikasi_terobosan3.json) · figur [driston_butirwaktu_MT.png](figur/driston_butirwaktu_MT.png), [driston_c_lightcone.png](figur/driston_c_lightcone.png), [driston_dispersi_lorentz.png](figur/driston_dispersi_lorentz.png), [gerbang_deltaN_interim.png](figur/gerbang_deltaN_interim.png), [gerbang_dinamik_interim.png](figur/gerbang_dinamik_interim.png), [gerbang_vonis_3titik.png](figur/gerbang_vonis_3titik.png), [gpt2_effdim_real.png](figur/gpt2_effdim_real.png), [katalog_temuan_ledger.png](figur/katalog_temuan_ledger.png), [konstanta_idris.png](figur/konstanta_idris.png), [konstanta_idris_turunan.png](figur/konstanta_idris_turunan.png), [ml_transformer_diagnostic.png](figur/ml_transformer_diagnostic.png), [verifikasi_terobosan3.png](figur/verifikasi_terobosan3.png) · kode [gpt2_diag_v2.py](kode/gpt2_diag_v2.py), [petajalan_gen.py](kode/petajalan_gen.py), [scorecard_gen.py](kode/scorecard_gen.py)

### 19 Juli 2026

- **[RANCANGAN] Protokol Status-Derivasi — Teori Idris (PSI/SIG)** — [dokumen](docs/PSI-SIG_Protokol_Status-Derivasi.md)  
  *Langkah:* Menetapkan protokol tag status-derivasi T1–T4 dan dua mandat kerja-analitik untuk proyek Teori Idris  
  *Hasil:* Protokol disahkan 19 Juli 2026; ditetapkan empat tag T1–T4; Mandat B menargetkan pembuktian Δ(N)→0 via koefisien heat-kernel/Seeley–DeWitt  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[TAK-TERPUTUSKAN] Uji Dimensi-Spektral CDT-4D — Paket Jupyter (Teori Idris / PSI-SIG)** — [dokumen](docs/CATATAN_README_lama.md)  
  *Langkah:* Mengukur dimensi-spektral d_s CDT-4D dinamik L=20, membandingkan dengan kisi-Kuhn reguler  
  *Diuji:* Apakah dimensi-spektral dinamik melebihi kisi reguler dan Konstanta Idris D konsisten dengan target langit 1−n_s  
  *Hasil:* d_s statik-reguler L=20 4,185/4,172; d_s dinamik L=20 snap-3 4,299/4,253; D_KPM diferensial plateau/robust 0,114/0,081; D dijangkar dua-saksi, bukan satu-estimator  
  *Direvisi sampai 26 November 2026 (3 versi).*  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* kode [uji_L20.ipynb](kode/uji_L20.ipynb), [tifpy_L20.py](kode/tifpy_L20.py), [jalankan_L20.py](kode/jalankan_L20.py)

- **[RANCANGAN] Algoritma Uji Dimensi-Spektral CDT-4D dengan Metode Monte-Carlo (L=20)** — [dokumen](docs/PSI-SIG_Algoritma_Uji_L20_MonteCarlo.md)  
  *Langkah:* Merumuskan algoritma formal uji dimensi spektral CDT-4D Monte-Carlo pada kisi-Kuhn 4-torus terfoliasi L=20.  
  *Diuji:* Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035: d_s dinamik jenuh di 4,035 (teori tegak) atau menuju 4,000 (ramalan CMB jatuh).  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[KAJIAN] Audit Penjangkaran-Teorema Teori Idris** — [dokumen](docs/PSI-SIG_Audit_Penjangkaran_Teorema.md)  
  *Langkah:* Mengaudit klaim Teori Idris untuk penjangkaran teorema-baku, memilah tiga kategori LANGSUNG/JEMBATAN/SUKAR  
  *Hasil:* Audit menemukan 5 peluang LANGSUNG belum dijangkar (Tier-1), 9 klaim LANGSUNG sudah terjangkar dengan sitasi benar (Tier-2), 4 JEMBATAN (Tier-3), dan 3 SUKAR (Tier-4).  

- **[TERKONFIRMASI] Pemetaan Peluang-LANGSUNG A — Spektrum $L_{\rm sym}\subset\[0,2\]$** — [dokumen](docs/PSI-SIG_Pemetaan_A_Bound.md)  
  *Langkah:* Membuktikan lema batas-spektral dan memverifikasi numerik pada 8 kelas graf serta tiga rambatan fisis  
  *Diuji:* Apakah spektrum L_sym ⊂[0,2], λmax=2 iff bipartit, dan bound ini merambat ke Lieb–Robinson, Mandelstam–Tamm, KPM  
  *Hasil:* λ∈[0,2] terpenuhi mutlak pada 8 kelas-graf; λmax=2 tepat pada yang-bipartit; σ≤1 (maksimum σ=1,0000 pada matching-sempurna); MT/ML≥1 selalu; c,e teori (1,1) identik pengukuran (1,0000,1,0000)  

- **[KAJIAN] Pemetaan Peluang-LANGSUNG B — $e^{-itL_{\rm sym}}$ uniter ← Teorema Stone** — [dokumen](docs/PSI-SIG_Pemetaan_B_Stone.md)  
  *Langkah:* Membuktikan dan memverifikasi numerik uniteritas e^-itL_sym lewat Teorema Stone pada empat kelas graf  
  *Diuji:* Apakah uniteritas e^-itL_sym, dilaporkan sebagai observasi-numerik, merupakan konsekuensi niscaya Hermiticity L_sym lewat Teorema Stone  
  *Hasil:* Empat kelas graf: maks‖U†U−I‖ dari 6×10⁻15 (C8) hingga 3×10⁻14 (4-torus); ‖ψ(t)‖²=1,0000000000; kontras non-Hermitian norma meledak 1,00→1,74, membuktikan Hermiticity krusial  

- **[TERKONFIRMASI] Pemetaan Peluang-LANGSUNG C — $S\le2\sqrt2$ ← Batas Tsirelson** — [dokumen](docs/PSI-SIG_Pemetaan_C_Tsirelson.md)  
  *Langkah:* Membuktikan Lema Tsirelson secara aljabar dan memverifikasi numerik untuk menjangkar §4.29  
  *Diuji:* Klaim S≤2√2 (batas Tsirelson) berlaku mutlak untuk semua keadaan kuantum dan observabel dikotomik  
  *Hasil:* Identitas operator terverifikasi hingga 3,6×10⁻¹⁵ atas 3.000 observabel-acak; S-maksimum=2,8284; saturasi S=2,828427; 135 eigenvektor: 72 melanggar-Bell (53,3%), 0 melampaui 2√2.  

- **[TERKONFIRMASI] Pemetaan Peluang-LANGSUNG D — tanda-metrik $(-{+}{+}{+})$ ← Hukum-Inersia Sylvester** — [dokumen](docs/PSI-SIG_Pemetaan_D_Sylvester.md)  
  *Langkah:* Memverifikasi invariansi signature tensor-metrik via hukum-inersia Sylvester pada graf-nyata  
  *Diuji:* Klaim bahwa signature (1,3) adalah invarian-kongruensi objektif-koordinat, bukan artefak-basis  
  *Hasil:* Lorentzian (3,1,0) pada 99,5% simpul; Euclidean-kontrol (4,0,0) 100%; 171 koordinat-acak tetap signature {(3,1,0)} meski eigen berayun [-24,0]  

- **[KAJIAN] Pemetaan Peluang-LANGSUNG E — anyon-mustahil ← $\pi_1$ ruang-konfigurasi (Fadell–Neuwirth)** — [dokumen](docs/PSI-SIG_Pemetaan_E_FadellNeuwirth.md)  
  *Langkah:* Menjangkar ketiadaan-anyon §4.32 dengan teorema Fadell–Neuwirth dan verifikasi holonomi-numerik  
  *Diuji:* Dikotomi boson/fermion (anyon-absen) niscaya di d≥3 lewat π1 ruang-konfigurasi tak-terbedakan  
  *Hasil:* P²=I memberi eigen {+1,-1} eksak; 3.000 holonomi-riil-ortogonal semua O²=I, simpangan-maks 6,66×10⁻16; d=2 kontras P²≠I, anyon diizinkan  

- **[KAJIAN] Temuan dari *Advanced Linear Algebra: Foundations to Frontiers* (ALAFF) bagi Teori Idris** — [dokumen](docs/PSI-SIG_Temuan_ALAFF.md)  
  *Langkah:* Membaca daftar-isi ALAFF, grep istilah-kunci, verifikasi-CAEM klaim Gershgorin dan PSD pada graf-nyata  
  *Diuji:* Batas eigen Lsym dalam [0,2] via Gershgorin (atas) dan PSD/Dirichlet (bawah) pada kisi-reguler  
  *Hasil:* Cincin-C8 dan torus-4×4: eigen [0,000, 2,000]; K5: [0,000, 1,250]; PSD 5.000 vektor-acak: x⊤Lx/‖x‖² ≥0,264 (reguler), ≥0,376 (torus); λmin sejati ~10⁻¹⁶  

- **[KAJIAN] Temuan dari *Abstract Algebra: Theory and Applications* (Judson) bagi Teori Idris** — [dokumen](docs/PSI-SIG_Temuan_AbstractAlgebra.md)  
  *Langkah:* Memetakan bab Judson, verifikasi-CAEM klaim Burnside dan orbit-stabilizer pada kisi nyata  
  *Diuji:* Apakah rumus Burnside memberi cacah-konfigurasi-distinct yang sama dengan enumerasi brute-force pada torus 4×4  
  *Hasil:* Rumus Burnside q=2 menghasilkan 4156, sama persis dengan brute-force enumerasi 2^16=65536 → 4156 kelas; orbit-stabilizer 16=16×1 terbukti transitif.  

- **[DOKUMEN-MASTER] Daftar Tokoh & Teori yang Dipakai dalam Teori Idris** — [dokumen](docs/PSI-SIG_Daftar_Tokoh_Teori.md)  
  Daftar tokoh dan teori rujukan yang dipakai program. Dimulai 19 Juli 2026; 4 versi; terakhir diperbarui 27 Juli 2026.  
  *Merujuk:* 1 skrip (masing-masing ditautkan pada tanggal entrinya).

- **[DOKUMEN-MASTER] Daftar Lengkap Falsifikasi Teori Idris — Status Terkini** — [dokumen](docs/PSI-SIG_Daftar_Falsifikasi.md)  
  Neraca klaim berstatus lolos, difalsifikasi, aktif-berisiko, dan belum diuji; rincian per entri ada di [Neraca falsifikasi per entri](#neraca). Dimulai 19 Juli 2026; versi terakhir v37, 2 Desember 2026.  

- **[RANCANGAN] Utang Falsifikasi Paling Berbobot — Analisis Pembobotan** — [dokumen](docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md)  
  *Langkah:* Membobot tujuh kandidat uji Kelas-C untuk menentukan utang falsifikasi paling layak dikerjakan berikutnya  
  *Hasil:* C1, C2, dan C4 disimpulkan satu utang berporos pada d∞^dyn; diusulkan ulang-ensembel-dinamik L=8/12/16 sebagai langkah berikutnya, belum dijalankan  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [darkmatter.json](data/darkmatter.json), [gerbang_vonis_4titik.json](data/gerbang_vonis_4titik.json), [peras_L20.json](data/peras_L20.json) · figur [absalg_teorigrup.png](figur/absalg_teorigrup.png), [alfa_gershgorin_psd.png](figur/alfa_gershgorin_psd.png), [audit_penjangkaran_teorema.png](figur/audit_penjangkaran_teorema.png), [dua_teorema_didaktik.png](figur/dua_teorema_didaktik.png), [gerbang_vonis_4titik.png](figur/gerbang_vonis_4titik.png), [makna_B_euclid_lorentz.png](figur/makna_B_euclid_lorentz.png), [neraca_falsifikasi.png](figur/neraca_falsifikasi.png), [pemetaan_A_bound.png](figur/pemetaan_A_bound.png), [pemetaan_B_stone.png](figur/pemetaan_B_stone.png), [pemetaan_C_tsirelson.png](figur/pemetaan_C_tsirelson.png), [pemetaan_D_sylvester.png](figur/pemetaan_D_sylvester.png), [pemetaan_E_fadellneuwirth.png](figur/pemetaan_E_fadellneuwirth.png), [peras_L20.png](figur/peras_L20.png), [uji_materi_gelap.png](figur/uji_materi_gelap.png)

### 20 Juli 2026

- **[TAK-TERPUTUSKAN] Uji-Diferensial $d_\infty^{\rm dyn}$ — Hasil Utang-Falsifikasi Terberbobot** — [dokumen](docs/PSI-SIG_UjiDiferensial_dinf_dyn.md)  
  *Langkah:* Mengekstrak d_∞^dyn dengan estimator lazy-walk identik di kedua lengan untuk uji diferensial falsifikasi  
  *Diuji:* Apakah diferensial d_∞^dyn−d_∞^stat memenuhi syarat ≤0,03 (lulus) atau >0,15 (gagal-tegas)  
  *Hasil:* Fit 3-titik ekuilibrium: diferensial +0,0086 (lulus-tajam). Titik L=20 belum-setimbang beri Δ=+0,3308; fit-4-titik naik ke +0,2401 dinilai artefak, bukan vonis-jatuh.  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* dokumen [PSI-SIG_Utang_Falsifikasi_Terberbobot.md](docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md)

- **[TAK-TERPUTUSKAN] Uji-Konvergensi Dua-Arah $d_s^{\rm dyn}(L{=}20)$ — Temuan: HISTERESIS Dua-Cabang** — [dokumen](docs/PSI-SIG_Histeresis_DuaCabang_L20.md)  
  *Langkah:* Merelaksasi konfigurasi L=20 dari dua titik-mula berlawanan (reguler & crumpled), membandingkan konvergensi d_s  
  *Diuji:* Apakah relaksasi dua-arah (lengan reguler & crumpled) konvergen ke satu titik-setimbang dinamik d_s tunggal  
  *Hasil:* Lengan reguler plateau di d_s≈4,205 (dari 4,142); lengan crumpled naik ke d_s≈4,506 (dari 4,471), deg_max tumbuh 115→120; celah ≈0,30 tetap terbuka  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* data [relax_2arm_final.json](data/relax_2arm_final.json) · dokumen [PSI-SIG_UjiDiferensial_dinf_dyn.md](docs/PSI-SIG_UjiDiferensial_dinf_dyn.md)

- **[CAMPURAN] numba-JIT & Profiling Hot-Loop MC — Temuan (CAEM: ukur sebelum optimasi)** — [dokumen](docs/PSI-SIG_Numba_Profiling_MC.md)  
  *Langkah:* Memprofil hot-loop MC Pachner-flip lalu menguji optimasi list→set pada peta-insidensi  
  *Diuji:* Apakah numba-JIT langsung mempercepat MC, dan apakah fix list→set bit-identik serta mempercepat engine  
  *Hasil:* numba-langsung TAK-BISA (hot-spot 44,7 juta panggilan-Python, bukan float-loop); fix list→set bit-identik, speedup 1,12× (42,7 s → 38,1 s)  
  *Rujukan:* kode [tifpy_meshint_set.py](kode/tifpy_meshint_set.py), [cprofile_mc.py](kode/cprofile_mc.py), [ab_test.py](kode/ab_test.py)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [relax_regular_L12.json](data/relax_regular_L12.json), [relax_regular_L16.json](data/relax_regular_L16.json) · figur [diff_ladder.png](figur/diff_ladder.png), [relax_2arm_hysteresis.png](figur/relax_2arm_hysteresis.png), [tangga_fss_reguler.png](figur/tangga_fss_reguler.png)

<a name="fase-5"></a>
## Fase 5 — Jangkar pengamatan dan Model Standar

*21 Juli 2026 – 26 Juli 2026*

Program beralih ke jangkar pengamatan: ketidakpastian Heisenberg dari komutator graf, bariogenesis lewat tiga syarat Sakharov (rantai η_B tertutup), problem horizon, rasio tensor r, dan tiga jangkar numerik, dengan Jangkar-D (Λ–ν) gugur pada hipotesis awalnya. Pada 26 Juli fokus bergeser ke sektor partikel — kuantisasi massa, relasi Koide, hipermuatan dan anomali, khiralitas — dan pengguna menambahkan empat dosir pustaka bidang.

### 21 Juli 2026

- **[CAMPURAN] Ketidakpastian-Heisenberg dari SIG — derivasi, batas, dan koreksi-GUP** — [dokumen](docs/PSI-SIG_Heisenberg_dari_SIG.md)  
  *Langkah:* Menurunkan ketidakpastian Heisenberg dan koreksi-GUP dari struktur graf SIG-1D  
  *Diuji:* SIG dapat menurunkan prinsip ketidakpastian Heisenberg dari struktur-graf tanpa mengandaikan mekanika-kuantum  
  *Hasil:* Bentuk-Robertson otomatis dari Hermitisitas; identitas-inti eksak galat 1,1×10^-16; Heisenberg-baku ħ/2 pulih eksak di IR; koreksi-GUP bertanda minus (berbeda GUP-dawai plus); ħ tidak diturunkan  

- **[CAMPURAN] Penurunan Prinsip Ketidakpastian Heisenberg dari Graf Informasi Spektral (SIG)** — [dokumen](docs/PSI-SIG_Makalah_Heisenberg.md)  
  *Langkah:* Menurunkan identitas komutator X,P dari struktur SIG-1D dan verifikasi numerik  
  *Diuji:* Apakah ketidakpastian Heisenberg dapat diturunkan dari struktur graf SIG tanpa aksioma mekanika kuantum  
  *Hasil:* Identitas [X,P]=iħ(I−L_sym) terverifikasi galat 1,1×10^-16; Heisenberg-baku pulih eksak di IR; koreksi GUP bertanda minus cocok-uji 10^-4; ħ tidak diturunkan, perluasan 4D masih konjektur  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [heisenberg_sig.png](figur/heisenberg_sig.png)

### 23 Juli 2026

- **[CAMPURAN] U-Heisenberg-4D — Aljabar-Heisenberg penuh dari SIG ruang-waktu** — [dokumen](docs/PSI-SIG_U-Heisenberg-4D.md)  
  *Langkah:* Memverifikasi aljabar-Heisenberg-4D penuh dan tanda-GUP pada SIG torus-Kuhn  
  *Diuji:* Identitas [Xμ,Pν]=iħδμν(I−Lμ), kepadaman-silang nol, dan tanda-GUP tetap-minus di SIG ruang-waktu-4D  
  *Hasil:* Galat-maks 0,0 untuk Xμ,Xν; Pμ,Pν; dan Xμ,Pν silang; diagonal-bulk 10^-16; GUP tetap-minus; isotropi selisih <1%; produk ketidakpastian memuncak ≈0,463, bukan-persis 0,5 pada L=10  

- **[CAMPURAN] Bariogenesis dari SIG — tiga syarat-Sakharov dari struktur-teori** — [dokumen](docs/PSI-SIG_Bariogenesis_dari_SIG.md)  
  *Langkah:* Menguji dalam jaringan-Boltzmann apakah mematikan satu syarat-Sakharov membuat η_B nol  
  *Diuji:* Ketiga syarat-Sakharov (B-violation, CP-violation, non-ekuilibrium) saling-perlu agar η_B tak nol  
  *Hasil:* Ketiga syarat nyala: η_B=+5,09×10⁻⁴; mematikan CP, B-violation, atau non-ekuilibrium masing-masing memberi η_B=0,0000 eksak; nilai sejati ≈6×10⁻¹⁰ belum diturunkan  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [bariogenesis_sig.png](figur/bariogenesis_sig.png), [einstein_emc2_sig.png](figur/einstein_emc2_sig.png), [heisenberg_4d.png](figur/heisenberg_4d.png), [jangkar_skala.png](figur/jangkar_skala.png)

### 25 Juli 2026

- **[LOLOS] Bariogenesis dari Graf Informasi Spektral (SIG)** — [dokumen](docs/PSI-SIG_Makalah_Bariogenesis.md)  
  *Langkah:* Menurunkan analitik dan menguji tiga syarat-Sakharov serta necessity-faktorisasi η_B via simulasi numerik  
  *Diuji:* Necessity ketiga syarat-Sakharov (η_B=0 bila satu syarat dimatikan) dan J=0 jika-dan-hanya-jika g=0  
  *Hasil:* Mematikan CP, B-violation, atau non-ekuilibrium masing-masing memberi η_B=0,0 (eksak, 3/3); J(0)=0 eksak; κ=0,551, CV 0,0%  
  *Direvisi sampai 30 Juli 2026 (3 versi).*  
  *Rujukan:* figur [bariogenesis_teorema.png](figur/bariogenesis_teorema.png)

- **[LOLOS] Problem-Horizon dari SIG — keseragaman-CMB tanpa inflaton** — [dokumen](docs/PSI-SIG_ProblemHorizon_dari_SIG.md)  
  *Langkah:* Simulasi benih-tunggal-SIG vs tambalan-independen pada ring N=4096 untuk korelasi melampaui-horizon  
  *Diuji:* Benih-tunggal menghasilkan korelasi-super-horizon positif, sedangkan tambalan-independen jatuh ke nol di horizon  
  *Hasil:* Antipodal (8× d_hor): C_SIG=0,061, C_tambalan≈0. Floor = a0²/Σaℓ², R²=0,99; a0=0 → floor=0,001≈0  

- **[CAMPURAN] Rasio-Tensor $r$ dari SIG — gelombang-gravitasi purba dan penekanan-emergen** — [dokumen](docs/PSI-SIG_RasioTensor_dari_SIG.md)  
  *Langkah:* Menghitung rasio-tensor r dari cacah-polarisasi graviton dan membandingkan dengan batas observasi BICEP/Keck  
  *Diuji:* Prediksi r=2 dari DOF geometri-fundamental, dan prediksi-kualitatif r≠0 dari graviton dinamis dua-polarisasi  
  *Hasil:* r=2 ditolak-tegas (observasi r<0,036); penekanan-emergen r=2/b menjelaskan r kecil otomatis, butuh b>56 node/sel; n_t=-𝔻=-0,035 dugaan-terarah  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[RANCANGAN] Usulan Tiga Jangkar Teori Idris — dari mekanisme menuju prediksi-numerik** — [dokumen](docs/PSI-SIG_Usulan_Tiga_Jangkar.md)  
  *Langkah:* Mengusulkan satu jangkar primer dan dua jangkar sektoral untuk uji-silang falsifikasi teori  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[LOLOS] Rantai-$\eta_B$ Tertutup — langkah-(2) Protokol-Jangkar** — [dokumen](docs/PSI-SIG_RantaiEta_Tertutup.md)  
  *Langkah:* Menguji penutupan rantai-bariogenesis η_B dengan Jangkar-C sektor-massa terpaku  
  *Diuji:* Apakah rantai-bariogenesis §4.34b dapat ditutup memberi η_B=6,1×10⁻¹⁰ sebagai angka-konsisten  
  *Hasil:* η_B(M) memotong 6,1×10⁻¹⁰ di M_req=1,85×10¹⁰ GeV, di dalam jendela-leptogenesis-sah (5×10⁸–10¹² GeV); ε(M_req)=1,8×10⁻⁶.  

- **[CAMPURAN] Analisis Jangkar-Lanjut & Cross-Check Menyeluruh Teori Idris** — [dokumen](docs/PSI-SIG_Analisis_JangkarLanjut_CrossCheck.md)  
  *Langkah:* Menguji peta-R lintas skala, jaring-D vs data, dan konsistensi internal dokumen  
  *Diuji:* Adakah jangkar-baru yang bisa-diserang dan apakah jaring-D serta peta-R konsisten dengan data terkini  
  *Hasil:* Ditemukan kandidat Jangkar-D (ΔR=1,8, Λ–ν); skala SM tergugus di R=14–45; n_s cocok 0,0σ; w cocok 0,4σ; tak-ada tegangan-internal-baru  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[CAMPURAN] Jangkar-D (Λ–ν) — uji ΔR≈2: hipotesis-awal gugur, mekanisme-lebih-baik ditemukan** — [dokumen](docs/PSI-SIG_JangkarD_Lambda_Neutrino.md)  
  *Langkah:* Menguji rasio ΔR≈2 antara modus-vakum global dan modus-ν pada satu-cacat ring  
  *Diuji:* Hipotesis rasio-lokal: ΔR≈1,84 (rasio ~22) antara modus-Λ dan modus-ν pada satu-cacat  
  *Hasil:* ΔR terukur 0,0±0,3 (bukan 1,84), N-invarian sempurna; namun E_Λ,lok terkunci pada E_ν dalam faktor ≲3 lintas 20× rentang-V0, mereduksi teka-teki-Λ dari 122-orde menjadi ~2,3-orde (faktor-217)  

- **[SEBAGIAN] Memburu Faktor-217 dari Benih-Kun — pengenceran-kosmik cacat-topologis** — [dokumen](docs/PSI-SIG_Faktor217_dari_Kun.md)  
  *Langkah:* Menghitung kerapatan-cacat topologis beku-Planck dan mencari epos-beku cocok-eksak kebutuhan Λ  
  *Diuji:* Apakah kerapatan-cacat n_cacat lahir-struktural dari pertumbuhan-generatif graf (rejim-kun), bukan parameter bebas yang ditebak  
  *Hasil:* Beku-Planck murni (f\*=1) memberi shortfall 43× (122 orde jadi 1,6 orde); cocok-eksak menuntut epos-beku Ef~1,6×10^18 GeV untuk f\*=0,1, tapi f\* dan Tf belum diturunkan independen, hanya di-fit  

- **[CAMPURAN] U-Fraksi-Cacat-Kun — kerapatan-cacat lahir-struktural dari aturan-tumbuh** — [dokumen](docs/PSI-SIG_UFraksiCacatKun.md)  
  *Langkah:* Menjalankan aturan-tumbuh-kun sejati (sambung k-tetangga-embedding-spektral) pada N=400–6400, mengukur b1/N  
  *Diuji:* Apakah fraksi-cacat f\* lahir-struktural dari aturan-tumbuh-kun sejati, bukan parameter-bebas  
  *Hasil:* mean-deg=2k=8,00 (std 0,015); b1/N→k-1=3,00 EKSAK (std 0,007) size-invariant; namun deg_max tetap crumple 18→162; T_f masih di-fit  

- **[LOLOS] Garis-Tunneling dari Benih-Kun — κ diturunkan, bukan disandarkan toy-1D** — [dokumen](docs/PSI-SIG_GarisTunneling_dari_Kun.md)  
  *Langkah:* Menurunkan κ analitik dari dispersi hiperkubik-d dan memverifikasi-numerik lintas d=1–4, lalu skala-ulang peta-R  
  *Diuji:* Apakah κ garis-tunneling dapat diturunkan dari geometri-emergen-kun (d≈4), bukan disandarkan pada toy-1D  
  *Hasil:* Formula κ=arccosh(1−d·Eikat) terverifikasi-numerik d=1–4 (eksak di d=1); κ4D=2,91 (vs toy 1,82), peta-R menyusut ×0,63, gugus-per-sektor dan ordering invarian  

- **[CAMPURAN] U-Intercept-Kun — intercept garis-tunneling $b_0$ dari struktur, bukan-fit** — [dokumen](docs/PSI-SIG_UInterceptKun.md)  
  *Langkah:* Menurunkan b0=ln A dari prefaktor belahan-tunneling struktural, menguji hipotesis massa pada R-bulat  
  *Diuji:* Apakah intercept b0 terderivasi dari struktur (A struktural) dan apakah massa partikel terkuantisasi pada jarak-cacat integer  
  *Hasil:* A≈5,5 nyaris-d-invarian (d=1:5,70, d=4:5,47); b0=ln A terderivasi-struktural. Namun uji-R-bulat gagal: |R-bulat| rata=0,186 (acak=0,25), hanya 5/12 dekat-integer  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [eta_tertutup.png](figur/eta_tertutup.png), [fstar_kun.png](figur/fstar_kun.png), [hierarki_massa.png](figur/hierarki_massa.png), [horizon_sig.png](figur/horizon_sig.png), [intercept_kun.png](figur/intercept_kun.png), [jangkarD_lambda_nu.png](figur/jangkarD_lambda_nu.png), [kappa_emergen.png](figur/kappa_emergen.png), [kun_dilution.png](figur/kun_dilution.png), [peta_R_crosscheck.png](figur/peta_R_crosscheck.png), [rtensor_sig.png](figur/rtensor_sig.png)

### 26 Juli 2026

- **[TERKONFIRMASI] Kuantisasi-Massa via Indeks-Aksi n — usulan-USER: kaitan ħ dan m_Planck** — [dokumen](docs/PSI-SIG_KuantisasiMassa_IndeksN.md)  
  *Langkah:* Menguji apakah kuantisasi-massa berhubungan dengan indeks-aksi n (ħ) atau m_P, bukan jarak-R  
  *Diuji:* Apakah kuantisasi-massa berhubungan dengan massa-Planck m_P atau kuantisasi-ħ, bukan jarak-R  
  *Hasil:* 21 anak-tangga (V0=2, w=10); korelasi n_terikat vs √V0·w = 0,96; tangga En+V0=Cn², C konstan <5% (n=1–5, dua-V0)  

- **[CAMPURAN] U-Taksonomi-Cacat — massa-individual dari muatan-cacat q dan indeks-n** — [dokumen](docs/PSI-SIG_UTaksonomiCacat.md)  
  *Langkah:* Menghitung E_ikat(q) diskret per muatan-cacat dan menguji rasio massa SM  
  *Diuji:* Apakah E_ikat(q) diskret/parameter-free dan apakah single-cacat mereproduksi rasio massa SM (mμ/me=207)  
  *Hasil:* E0(q) monoton diskret (−0,414 hingga −0,964), parameter-free; tapi maks-rasio single-cacat hanya 9,8 vs target 207 (err 95%)  

- **[CAMPURAN] U-Pemetaan-Partikel-Cacat (lepton) — cacah-3 dan Koide MENYATU via Z₃** — [dokumen](docs/PSI-SIG_Pemetaan_Lepton_Koide.md)  
  *Langkah:* Memetakan lepton e/μ/τ ke fase-Z₃ tiga-lubang dan menguji keterkaitan cacah-3 dengan Koide  
  *Diuji:* Apakah Q_Koide=2/3 adalah konsekuensi otomatis struktur Z₃ tiga-lubang equally-spaced, tanpa parameter  
  *Hasil:* Q_Koide=2/3 EKSAK ∀δ terbukti numerik (7-nilai-δ, struktural 0-parameter); fit δ=2/9, M=0,560 GeV^1/2 beri τ-postdiksi err 0,0%, tapi δ BUKAN dari-kun  

- **[CAMPURAN] U-Fase-Koide — δ dari struktur-3-lubang: √2 diturunkan, δ≠0 dari panah-waktu** — [dokumen](docs/PSI-SIG_UFaseKoide.md)  
  *Langkah:* Menurunkan fase-Koide δ dan struktur-√2 dari topologi-3-lubang via circulant-Z3.  
  *Diuji:* Klaim bahwa √2-Koide dan eksistensi δ≠0 dapat diturunkan struktural dari 3-lubang, bukan dari fit.  
  *Hasil:* √2 = kondisi-equipartisi (rasio-daya E/trivial =1,000); eksistensi δ≠0 = teorema pemecahan-T; magnitudo δ=2/9 belum-diturunkan-unik.  
  *Rujukan:* figur [fase_koide.png](figur/fase_koide.png)

- **[CAMPURAN] U-Magnitudo-Fluks-Kun — PENUTUP arc-massa: buru $\phi$ dari geometri-3-lubang** — [dokumen](docs/PSI-SIG_UMagnitudoFluksKun.md)  
  *Langkah:* Membangun graf-3-lubang eksplisit (roda-C₃), mengukur holonomi tanpa menyeludupkan δ  
  *Diuji:* Apakah magnitudo-fluks φ (offset-δ) dapat diturunkan topologis dari geometri-3-lubang, bukan dari fit  
  *Hasil:* Holonomi-C₃=2π/3 topologis menurunkan struktur-Koide (Q=2/3, √2); offset-δ tetap kontinu (φ=0,05→0,30 memberi mτ/me=10→∞); numerologi 𝔻·2π≈δ (0,220 vs 0,222) ditolak  
  *Rujukan:* figur [magnitudo_fluks.png](figur/magnitudo_fluks.png)

- **[CAMPURAN] U-KuatCP-Kun — magnitudo-splitting dari dinamika-panah-waktu: LANTAI arc-massa** — [dokumen](docs/PSI-SIG_UKuatCPKun.md)  
  *Langkah:* Menguji apakah magnitudo kuat-CP (g) diturunkan via tiga uji (struktural, bound, MEPP)  
  *Diuji:* Apakah magnitudo kuat-CP g diturunkan dari dinamika-panah-waktu atau parameter-bebas-sejati; apakah MEPP memilih g  
  *Hasil:* Uji-1 lolos (J proporsional g, eksak nol di g=0); Uji-2 gugur (spektrum melebar tak-terbatas, g=10→[-9,11]); Uji-3 gugur (entropi-vN puncak di g→0, mean 0,05, bukan interior)  
  *Rujukan:* figur [kuatcp_lantai.png](figur/kuatcp_lantai.png)

- **[KAJIAN] Dosir Fisika Teoretis & Eksperimental: Fondasi hingga Frontier** *(tulisan pengguna)* — [dokumen](docs/dosir-fisika-teoritis.md)  
  *Langkah:* Memetakan lanskap fisika teoretis/eksperimental dan keterkaitannya dengan Teori Idris (PSI)  
  *Hasil:* Dokumen memetakan bidang fisika dan menilai relevansinya terhadap PSI; belum ada konsensus quantum gravity, pesaing terdekat (Partanen-Tulkki 2025) sudah peer-review namun belum direspons eksplisit oleh PSI  
  *Rujukan:* dokumen [dosir-teori-graf.md](docs/dosir-teori-graf.md), [dosir-teori-informasi.md](docs/dosir-teori-informasi.md), [dosir-aljabar-linear.md](docs/dosir-aljabar-linear.md)

- **[KAJIAN] Dosir Teori Graf: Fondasi hingga Frontier** *(tulisan pengguna)* — [dokumen](docs/dosir-teori-graf.md)  
  *Langkah:* Memetakan cabang teori graf terhadap klaim struktural Teori Idris PSI/SIG/TIF  
  *Hasil:* Spektrum graf dan heat kernel dinilai paling matang (dipakai tifpy v1.2); graphon theory dan causal set dinilai utang riset mendesak; tensor network/ER=EPR belum tergarap  

- **[KAJIAN] Dosir Aljabar Linear: Fondasi hingga Frontier** *(tulisan pengguna)* — [dokumen](docs/dosir-aljabar-linear.md)  
  *Langkah:* Memetakan topik aljabar linear terhadap klaim struktural substrat PSI/SIG dan mencatat utang riset terbuka  
  *Hasil:* Substrat ℂ⊗ℍ ≅ M₂(ℂ) dinilai berpijak di jantung aljabar pembagian (§16-19); aljabar Pauli/Clifford dan teori representasi grup belum dipakai eksplisit menurunkan spin/gauge symmetry; RMT (§30-33) jadi irisan lintas-dosir.  
  *Rujukan:* dokumen [dosir-teori-graf.md](docs/dosir-teori-graf.md)

- **[KAJIAN] Dosir Teori Informasi: Fondasi hingga Frontier** *(tulisan pengguna)* — [dokumen](docs/dosir-teori-informasi.md)  
  *Langkah:* Memetakan keterkaitan 34 topik teori informasi dengan klaim inti PSI/SIG/TIF  
  *Hasil:* Dosir memetakan 34 topik teori informasi terhadap klaim inti PSI; catatan jujur menandai utang terbuka: argumen pembeda terhadap Wheeler/holografi belum dirumuskan, benchmark Bekenstein-Hawking (S ∝ Area) belum disebut  
  *Rujukan:* dokumen [dosir-teori-graf.md](docs/dosir-teori-graf.md), [dosir-aljabar-linear.md](docs/dosir-aljabar-linear.md)

- **[RANCANGAN] Peta-Serangan Model-Standar — tiga-utang-SM dirangkai dari benih-kun, berbekal empat-dosir** — [dokumen](docs/PSI-SIG_PetaSerangan_SM.md)  
  *Langkah:* Menyusun peta-serangan tiga-utang-SM (hipermuatan/anomali, kuark, CKM) dari benih-kun via empat-dosir  
  *Hasil:* Audit-silang: beberapa utang-dosir sudah-tertutup (Bekenstein–Hawking, causal-set, Clifford/Dirac–Kähler, RMT GOE→GUE, MaxEnt); zeta-Ihara, ER=EPR, Fisher–Rao, Partanen–Tulkki terkonfirmasi masih-nol-hit  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[CAMPURAN] U-SM-Anomali — uji-jatuh-terkeras: hipermuatan & pembatalan-anomali dari SIG** — [dokumen](docs/PSI-SIG_USMAnomali.md)  
  *Langkah:* Mengukur nol-mode Hodge pada kompleks-kubikal-torus-4 dan menguji teorema pembatalan-anomali versus pola-SM-khiral  
  *Diuji:* Apakah isi-fermion-SIG mereproduksi pembatalan-anomali ΣY=ΣY³=0 tanpa-disetel, sesuai pola-hipermuatan-SM-persis  
  *Hasil:* Cacah-fermion terukur b_p=(1,4,6,4,1), Σ=16, cocok 16-Weyl-SM+νR. Teorema pembatalan-anomali Hodge-ganjil terbukti, 5 fungsi-uji 0-eksak, kontrol-acak gagal-batal 998/1000. Reproduksi pola-SM-khiral TERTAHAN (Nielsen–Ninomiya).  
  *Rujukan:* figur [anomali_sm.png](figur/anomali_sm.png)

- **[LOLOS] U-Khiralitas-SIG — mode-cacat + K_skew memilih satu-tanda-khiralitas** — [dokumen](docs/PSI-SIG_UKhiralitasSIG.md)  
  *Langkah:* Membangun model toy-1D dua-komponen (K_skew + profil-cacat + L_sym-Wilson) untuk uji seleksi-tanda-khiralitas  
  *Diuji:* Apakah mekanisme-khas-SIG (mode-cacat + K_skew) memilih satu-tanda-khiralitas, membuka jalan spektrum-khiral-SM  
  *Hasil:* Tiap-cacat mengikat mode E=0 dengan γ=±1 eksak, lokalisasi 1,000/0,000, tanda mengikuti tanda-lompatan-massa; 10/12 kombinasi (r,m0,g) konsisten; tanpa L_sym terjadi doubling 4-mode-nol  
  *Rujukan:* figur [khiralitas_sig.png](figur/khiralitas_sig.png)

- **[TERKONFIRMASI] U-Khiralitas-SIG Perluasan-4D — Weyl-khiral per-dinding BERTAHAN di ruang-waktu-penuh** — [dokumen](docs/PSI-SIG_UKhiralitas4D.md)  
  *Langkah:* Menguji apakah mekanisme khiralitas 1D bertahan pada fermion-4-komponen 4D dengan γ5-sejati  
  *Diuji:* Apakah mekanisme 1D (cacat+K_skew+L_sym-Wilson pilih satu-khiralitas) bertahan pada fermion-4D dengan γ5-sejati  
  *Hasil:* 4-mode-nol eksak (sv=10^-17..10^-65): 2-spin Weyl-doublet × 2-dinding, γ5=±1 terkunci, doubler tergap semua-16-sudut, jendela-topologis 0&lt;M0<2r terkonfirmasi; kink-4D-naif sebelumnya gagal.  
  *Rujukan:* figur [khiral4d.png](figur/khiral4d.png)

- **[LOLOS] U-Khiralitas-SIG langkah-(ii) — cacat-tak-setara → khiralitas-NETTO** — [dokumen](docs/PSI-SIG_UKhiralNetto.md)  
  *Langkah:* Menguji apakah kopling-lokal cacat-tak-setara menghasilkan spektrum-IR berkhiralitas-netto, bukan sekadar bentuk-berbeda  
  *Diuji:* Bisakah cacat-tak-setara menghasilkan spektrum-IR ber-khiralitas-netto (syarat-SM)?  
  *Hasil:* Mode-cermin naik-massa E≈λ, Weyl-fisik tetap E=0; khiralitas-netto jendela-IR 0→−1 eksak untuk λ≳0,2; robustness 16/16 kombinasi  
  *Rujukan:* figur [khiral_netto.png](figur/khiral_netto.png)

- **[LOLOS] U-Khiralitas-SIG langkah-(iii) — UJI-JATUH-FINAL $\sum Y$: LULUS (struktural), dengan batas-jujur** — [dokumen](docs/PSI-SIG_UKhiralSigmaY.md)  
  *Langkah:* Menguji apakah spektrum-khiral-emergen pasca-proyeksi tetap mereproduksi pembatalan-anomali ΣY=ΣY³=0 tanpa-disetel  
  *Diuji:* Spektrum-khiral-emergen tetap mereproduksi pembatalan-anomali ΣY=ΣY³=0 tanpa-disetel setelah proyeksi-khiral membuang partner-cermin  
  *Hasil:* Pembatalan terjadi di-dalam tiap-sektor-khiralitas, eksak; diverifikasi 100k (a,b) acak, maks-simpangan=0; diskriminatif: Y-acak beri sektor≈0 hanya 0/20000 = 0,000%  
  *Rujukan:* figur [khiral_sigmaY.png](figur/khiral_sigmaY.png)

- **[CAMPURAN] U-SM-Kuark & U-SM-CKM — pernikahan spektrum-khiral × embedding-gauge** — [dokumen](docs/PSI-SIG_USMKuarkCKM.md)  
  *Langkah:* Menguji kawin spektrum-khiral 16-mode dengan embedding-gauge SU(3)×SU(2)×U(1) untuk hasilkan multiplet-SM dan CKM  
  *Diuji:* Apakah 16-mode spektrum-khiral, dikawinkan dengan embedding-gauge SU(3)×SU(2)×U(1), melahirkan multiplet-SM-utuh (kuark+lepton) dengan CKM  
  *Hasil:* Multiplet-SM EKSAK (16→1-generasi), 6-anomali batal, sin²θW=3/8=0,375; CKM diagonal-dominan hierarki-benar tapi λ≈0,11 vs 0,225-teramati (faktor-2), belum-Wolfenstein-kuantitatif  
  *Rujukan:* figur [sm_kuark_ckm.png](figur/sm_kuark_ckm.png)

- **[CAMPURAN] Serangan Utang-Akar — geometri-cacat $(R_i, q_i)$ dari-kun** — [dokumen](docs/PSI-SIG_SeranganUtangAkar.md)  
  *Langkah:* Menguji korelasi cacat-siklus dengan keadaan-terikat, universalitas distribusi-q, dan skalabilitas R-hierarki di kun-sejati  
  *Diuji:* cacat=sumur-spektral; bentuk-q universal lintas-ukuran/seed; R-hierarki terbaca langsung dari aturan-tumbuh-kun  
  *Hasil:* Lapis-1: jarak-rata keadaan-terikat ke inti-siklus 0,53 vs kontrol-acak 2,27, p=2,3×10−10. Lapis-2: distribusi-q kolaps (KS p=0,29), kuantisasi belum muncul. Lapis-3: diameter jenuh ≈10 (eksponen N^0,00), R_maks≤7, butuh R=14/33  
  *Rujukan:* figur [akar_kun.png](figur/akar_kun.png)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [kuantisasi_n.png](figur/kuantisasi_n.png), [lepton_koide_z3.png](figur/lepton_koide_z3.png), [taksonomi_cacat.png](figur/taksonomi_cacat.png)

<a name="fase-6"></a>
## Fase 6 — Serangan aksi atas utang dimensi

*27 Juli 2026 – 29 Juli 2026*

Utang terdalam — mengapa ruang-waktu berdimensi empat — diserang lewat aksi. Hipotesis bahwa crumpling adalah artefak numerik gugur, dan derivasi Level-3 menghasilkan no-go untuk fungsional informasi statik (A25). Aksi Benincasa–Dowker menekan fase crumpled Kleitman–Rothschild (A26). Aksi lokal gugur pada lever panjang (A27, 28 Juli). Aksi non-lokal (A28, 29 Juli) dinyatakan lolos di dokumennya sendiri, lalu pada 30 Juli neraca menurunkannya ke aktif-berisiko. Sejalan dengan itu dibaca belasan buku, makalah, dan naskah rujukan tentang dimensi graf.

### 27 Juli 2026

- **[GUGUR] Uji-1 Hipotesis-Artefak (penstabil-nol) — VONIS: GAGAL-JUJUR, crumpling adalah fisika-aturan** — [dokumen](docs/PSI-SIG_Uji1_HipotesisArtefak.md)  
  *Langkah:* Menguji re-embedding bertahap dan metrik difusi/spektral jujur pada aturan k=4 lokal-murni  
  *Diuji:* Apakah crumpling kun-mentah hanyalah artefak-implementasi metrik (re-embed jarang, dimensi-terpotong)  
  *Hasil:* Re-embed makin sering tak menurunkan crumpling, deg_maks 29→44; fidelity-penuh deg_maks~N^0,53 (26→39→54), tumbuh bukan jenuh; metrik jujur hasilkan filamen, bukan 4D  

- **[GUGUR] Derivasi Level-3 — suku-biaya-informasi dari postulat-PSI: NO-GO STATIK + redirect-dinamis** — [dokumen](docs/PSI-SIG_Level3_BiayaInformasi.md)  
  *Langkah:* Menurunkan fungsional-biaya-informasi statik dari postulat-PSI dan menguji apakah ekstremumnya memilih d_s=4  
  *Diuji:* Apakah meng-ekstremkan fungsional-biaya-informasi statik (entropi/Fisher/zeta pada spektrum L_sym) memilih dimensi d_s=4  
  *Hasil:* NO-GO: tak-ada energi-informasi-statik yang memilih 4D; momen terkunci ⟨λ⟩=1, ⟨λ²⟩=1+1/k (eksak, verifikasi identik 1,125); fungsional dua-suku melompat d=5→2, c\*-pemilih-4 tak-ada  
  *Rujukan:* figur [lvl3_nogo.png](figur/lvl3_nogo.png)

- **[GUGUR] Analisis Buku Guichard (Teori-Graf) + Uji Aturan-Tumbuh-Kausal** — [dokumen](docs/PSI-SIG_Guichard_AturanKausal.md)  
  *Langkah:* Menguji aturan-tumbuh-kausal-naif (parent acak k=4) lewat estimator dimensi Myrheim–Meyer  
  *Diuji:* Apakah aturan-tumbuh-kausal-naif (parent acak terurut k=4) menghasilkan atraktor dimensi 4D  
  *Hasil:* d_MM=2,00 terpaku untuk semua penskalaan-window size-invariant (α=0,25–0,75, drift<0,03); hanya α→1 turun ke d≈2,5 tapi drift  
  *Rujukan:* figur [kausal_growth.png](figur/kausal_growth.png)

- **[KAJIAN] Analisis Buku Zhao — *Graph Theory and Additive Combinatorics* (MIT)** — [dokumen](docs/PSI-SIG_Zhao_LandasanRigor.md)  
  *Langkah:* Menganalisis buku Zhao untuk landasan-rigor dan kesesuaian alat dengan temuan-PSI  
  *Diuji:* Apakah alat-alat buku Zhao (Alon–Boppana, Cheeger, Cayley=Fourier, graphon) berlaku untuk temuan-empiris Teori Idris  
  *Hasil:* Alon–Boppana saturasi (rasio 0,992 acak); Cheeger monoton (κ:0,0001→0,125→0,344, h:0,033→1,33→2,17); Cayley=Fourier eksak (galat 3×10⁻¹⁴); graphon rezim-salah (density 0,0062→0,0012), limit-benar Benjamini–Schramm tak-di-buku  
  *Rujukan:* figur [zhao_analysis.png](figur/zhao_analysis.png)

- **[KAJIAN] Analisis Buku Macaulay2 — *Computations in Algebraic Geometry with Macaulay 2*** — [dokumen](docs/PSI-SIG_Macaulay2_LandasanHomologis.md)  
  *Langkah:* Menilai relevansi buku Macaulay2 bagi Teori Idris dibanding dua buku sebelumnya  
  *Diuji:* Klaim bahwa buku Macaulay2 mendukung atau memperluas Teori Idris  
  *Hasil:* Λ genap(ℂ5)=1+10+5=16=spinor-SO(10) terverifikasi; f-vektor oktahedron (6,12,8) χ=2, ∂Δ4 (5,10,10,5) χ=0; buku mengokohkan (tak-memperluas) fermion-Λ\*, nilai tertipis dari ketiga buku.  
  *Rujukan:* figur [macaulay_analysis.png](figur/macaulay_analysis.png)

- **[KAJIAN] Analisis Makalah "Struktur Imajiner sebagai Orientasi Informasi Kuantum" (FKI-SIL)** — [dokumen](docs/PSI-SIG_Analisis_MakalahImajiner.md)  
  *Langkah:* Menilai makalah FKI-SIL dua-lapis, verifikasi-CAEM tiap klaim struktur-J lokal  
  *Diuji:* Klaim gauge = koneksi-penjaga-orientasi-J-lokal melahirkan grup-gauge Model-Standar penuh  
  *Hasil:* J²=-I dan cacat-graf C_vw terkonfirmasi (maks 1,36); tapi rediscovery tanpa-sitasi, gauge satu-J hanya U(1), dan konflik rotasi-Wick dengan PSI  
  *Rujukan:* figur [imajiner_analysis.png](figur/imajiner_analysis.png)

- **[KAJIAN] Analisis Buku Hitchman — *Geometry with an Introduction to Cosmic Topology*** — [dokumen](docs/PSI-SIG_Hitchman_KosmikTopologi.md)  
  *Langkah:* Menilai relevansi fisika buku Hitchman terhadap PSI melalui tiga jembatan dan kait-uji  
  *Diuji:* Apakah tiga klaim PSI (PSH-Clifford, Regge=Gauss-Bonnet, Friedmann-Ω) cocok dengan hasil buku Hitchman  
  *Hasil:* Tiga jembatan terverifikasi: PSH-spike 13,5/14,1/17,0 cocok panjang-Clifford a=10,b=14,diagonal 17,2; Gauss-Bonnet oktan kA=π/2; Friedmann Ω_M=0,28, Ω_Λ=0,72, Ω_k≈0; r_inj>24 Gpc jadi batas-uji  
  *Rujukan:* figur [hitchman_analysis.png](figur/hitchman_analysis.png)

- **[KAJIAN] Analisis Buku Watrous — *The Theory of Quantum Information* (+ catatan duplikat cgt-2)** — [dokumen](docs/PSI-SIG_Watrous_TQI_LandasanKuantum.md)  
  *Langkah:* Menganalisis buku Watrous TQI, memverifikasi tiga jembatan ke temuan PSI, mencatat duplikat cgt-2  
  *Diuji:* Strong-subadditivity entropi-von-Neumann, batas Tsirelson CHSH, dan definisi effective-rank Driston  
  *Hasil:* SSA: 2000/2000 keadaan-acak-3-qubit lulus (0 langgar); Tsirelson S=2√2=2,828427 eksak; effective-rank d=4:2,52, d=8:4,83 cocok definisi-Driston  
  *Rujukan:* figur [tqi_analysis.png](figur/tqi_analysis.png) · dokumen [PSI-SIG_Guichard_AturanKausal.md](docs/PSI-SIG_Guichard_AturanKausal.md)

- **[KAJIAN] Analisis Naskah "PSI — Versi Hamiltonian Graf" (formalisasi-aksiomatik PSI-sendiri)** — [dokumen](docs/PSI-SIG_Analisis_NaskahHamiltonian.md)  
  *Langkah:* Menganalisis naskah 9-postulat Hamiltonian Graf, membandingkan dengan Teori Idris matang  
  *Hasil:* Naskah = fondasi-ontologis bersih tetapi memilih L komb, Hermitian-murni, dan asumsi graf-reguler yang sudah dilampaui PSI-matang (L sym [0,2], K skew, no-go §4.40)  
  *Rujukan:* figur [naskah_hamiltonian_analysis.png](figur/naskah_hamiltonian_analysis.png)

- **[KAJIAN] Analisis Naskah "6 Terobosan Besar" (Ramanujan–Lindblad–5D)** — [dokumen](docs/PSI-SIG_Analisis_Naskah6Terobosan.md)  
  *Langkah:* Menilai enam klaim terobosan naskah secara CAEM: rigor, overclaim, dan tegangan dengan hasil PSI.  
  *Diuji:* Klaim naskah bahwa keenam terobosan bersifat holy grail, pertama-dalam-literatur, dan matematis tak-bisa-salah  
  *Hasil:* Dari enam: dua-rigor (T1, T2), dua-tegang/kontradiksi (T3, T6), dua-intuisi-benar-tak-terbukti (T4, T5); ide-inti selaras-PSI tapi register-overclaim dan satu-kontradiksi-mekanis.  
  *Rujukan:* figur [naskah_6terobosan_analysis.png](figur/naskah_6terobosan_analysis.png)

- **[KAJIAN] Analisis Buku Herstein — *Abstract Algebra* (3rd ed.)** — [dokumen](docs/PSI-SIG_Herstein_LandasanAljabar.md)  
  *Langkah:* Menilai nilai-PSI buku Herstein Abstract Algebra dibanding Judson dan korpus CAEM  
  *Diuji:* Herstein menambah alat baru bagi PSI melampaui cakupan Judson  
  *Hasil:* GF(4)\*=ℤ₃ terverifikasi mendukung struktur Koide, tapi Herstein⊂Judson (tanpa Burnside Counting) — nilai-tertipis bersama Macaulay2  
  *Rujukan:* figur [herstein_analysis.png](figur/herstein_analysis.png) · dokumen [PSI-SIG_Temuan_AbstractAlgebra.md](docs/PSI-SIG_Temuan_AbstractAlgebra.md)

- **[SEBAGIAN] Serangan Aturan-Parent-Geometris — frontier utang-terbesar (satu-utang-dinamis)** — [dokumen](docs/PSI-SIG_SeranganParentGeometris.md)  
  *Langkah:* Membandingkan aturan parent geometris-swa-konsisten vs parent-acak untuk dimensi Myrheim–Meyer graf kausal tumbuh  
  *Diuji:* Apakah parent geometris-swa-konsisten (titik-tetap metrik-dari-graf) menghasilkan atraktor dimensi 4D  
  *Hasil:* dMM parent-geometris naik 3,78→4,02→4,31→4,61 (N=300-1200); naif terkunci 2,38→2,65; scan Wfrac 0,15-0,80 beri dMM 2,00-3,99, semua drift +0,47..+0,71 dengan N  
  *Rujukan:* figur [parent_geometris.png](figur/parent_geometris.png)

- **[CAMPURAN] Serangan Aksi Benincasa–Dowker — kerucut-cahaya-emergen vs masalah-entropi** — [dokumen](docs/PSI-SIG_SeranganBenincasaDowker.md)  
  *Langkah:* Menguji aksi Benincasa–Dowker menekan fase-crumpled KR dan memeriksa favoritisme chain-1D  
  *Diuji:* Aksi-BD parameter-nol menyeleksi manifold-4D dari fase-crumpled Kleitman–Rothschild  
  *Hasil:* KR tertekan di-bawah-entropinya (0,247>0,173, βc≈0,70) — menang; tapi chain menang di-semua-N (N=160: +112 vs manifold −1544) — belum-cukup  
  *Rujukan:* figur [benincasa_dowker.png](figur/benincasa_dowker.png)

- **[SEBAGIAN] Serangan Aksi-Gabungan $S_{BD}+\gamma\,f(r_{AB})$ — garpu-terminal seleksi-4D** — [dokumen](docs/PSI-SIG_SeranganAksiGabungan.md)  
  *Langkah:* Menghitung γc dari rasio struktural S_BD/N dan r_AB untuk N=80–300  
  *Diuji:* Apakah aksi-gabungan S_BD−γ r_AB punya γc terukur (bukan-disetel) yang membuat manifold-4D minimum-aksi-global size-invariant  
  *Hasil:* Mekanisme-seleksi tiga-arah terbukti bekerja (γc≈7,4 di N=120); namun γc(N): 5,7→7,4→9,8→10,3 (N=80–300), drift-23%, belum size-invariant.  
  *Rujukan:* figur [aksi_gabungan.png](figur/aksi_gabungan.png)

- **[CAMPURAN] Uji r_AB-Jenuh di VPS — Vonis Terminal Garpu Seleksi-4D** — [dokumen](docs/PSI-SIG_UjiRabJenuhVPS.md)  
  *Langkah:* Menguji konvergensi γc ke konstanta terukur memakai data VPS N=300–5000.  
  *Diuji:* Hipotesis keluarga-linier S_BD − γ r_AB dengan γ konstan konvergen saat N membesar.  
  *Hasil:* γc drift +188% (10,4→30,0, N=300→5000), keluarga-linier GUGUR; namun γc/r_AB^0,84≈5,89 konstan dengan drift <5%, relasi-skala tersembunyi ditemukan.  

- **[CAMPURAN] Uji Aksi Non-Linier $S_{BD}-\gamma_0\,r_{AB}^{1{,}84}$ — Vonis Garpu Terminal** — [dokumen](docs/PSI-SIG_UjiAksiNonLinier.md)  
  *Langkah:* Menguji apakah satu nilai γ₀ membuat aksi-mean menang di semua N teruji  
  *Diuji:* Adakah γ₀ tunggal yang membuat manifold-4D menjadi minimum-aksi-mean size-invariant untuk semua N  
  *Hasil:* γ₀\*(N) tak-run (mean=5,86, std=0,31, ρ=-0,11, p=0,82) — syarat-perlu tercapai; namun aksi-mean menang hanya 4/7 N, N=2000 KALAH-SEJATI (+5,1 se), N=1000/3000 marginal  

- **[CAMPURAN] Analisis α=1,84 Empiris — Konstanta-Fundamental atau Komposit-Struktural?** — [dokumen](docs/PSI-SIG_Analisis_Alpha.md)  
  *Langkah:* Menguji apakah eksponen α=1,84 berasal dari konstanta-Idris 𝔻 atau konstanta-fundamental lain via battery-numerik dan rantai-struktural  
  *Diuji:* Apakah α=1,84 adalah konstanta-fundamental-baru terkait 𝔻, atau komposit eksponen terkait dimensi d=4  
  *Hasil:* α=1,840±0,076; battery 54 kandidat dalam-1σ tak-diskriminatif; q_terukur=1,8742 CI[1,813–1,931] cocok 2−1/(2d)=1,8750 (0,03σ); window-akhir α=1,681 CI[1,48–1,91] menampung 7/4 (0,6σ), menyingkirkan 2,0  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* figur [aksi_nonlinier.png](figur/aksi_nonlinier.png), [alpha_analisis.png](figur/alpha_analisis.png), [neraca_kesulitan.png](figur/neraca_kesulitan.png), [rab_large_N.png](figur/rab_large_N.png), [uji_fidelity.png](figur/uji_fidelity.png)

### 28 Juli 2026

- **[GUGUR] Uji Lever-Arm Diperpanjang (N≤24000) — Vonis Terminal Aksi-Lokal & Prediksi α→7/4** — [dokumen](docs/PSI-SIG_UjiAlphaNbesar.md)  
  *Langkah:* Memperluas uji lever-arm ke N≤24000 untuk menguji prediksi α→7/4 dan size-invariance γ₀\*  
  *Diuji:* α(N)→7/4 plateau (pra-registrasi) dan γ₀\* size-invariant di ensemble-besar  
  *Hasil:* γ₀\*(α=1,84) drift −28% monoton (ρ=−0,83, p=8×10⁻⁴); prediksi α→7/4 gagal, α tembus 7/4 turun ke ~1,5 tanpa-plateau; p_ra=0,488→0,5 benar namun q tembus 1,875  

- **[KAJIAN] Farmer (1982) *Information Dimension* — Relevansi untuk Serangan Utang Penggaris-Bawaan** — [dokumen](docs/PSI-SIG_Analisis_Farmer_DimInfo.md)  
  *Langkah:* Meninjau Farmer (1982) untuk kemungkinan menopang serangan utang seleksi-dimensi penggaris-bawaan  
  *Diuji:* Apakah dimensi-informasi D_I Farmer membantu mengatasi kegagalan r_AB ekstensif di §4.40e  
  *Hasil:* Vonis YA: D_I sebagai slope intensif berbasis-resolusi menjawab kegagalan r_AB ekstensif (r_AB~N^0,47, γ0~N^-0,08, drift −28%); bukan dukungan-fisika-langsung, hanya rujukan-alat  

- **[KAJIAN] Khumalo (2015) *Information Theory and Dimensions: Enhancing Quantum Mechanics* — Vonis: TIDAK Membantu** — [dokumen](docs/PSI-SIG_Analisis_Khumalo_TIDAK.md)  
  *Langkah:* Meninjau makalah Khumalo (2015) untuk kegunaan bagi arah-serang utang  
  *Diuji:* Apakah relasi I=f(log d) memberi alat terukur yang dapat ditransfer ke serangan utang  
  *Hasil:* f sepenuhnya tak-ditentukan, nol-kemunculan 'resolution' dan 'entropy', klaim non-fisis tanpa formalisme/uji; vonis: TIDAK membantu  

- **[KAJIAN] Araiza & Leditzky (2022) *Basics of Finite-Dimensional Quantum Information Theory* — Vonis: Jembatan-Sempit** — [dokumen](docs/PSI-SIG_Analisis_AraizaLeditzky_QIT.md)  
  *Langkah:* Meninjau catatan-kuliah QIT untuk relevansi dengan serangan utang-penggaris-bawaan  
  *Hasil:* Vonis: JEMBATAN-SEMPIT. Materi tumpang-tindih dengan Watrous dan berhenti sebelum entropi; tak menyentuh utang-penggaris-intensif. Nilai-unik: SDP sebagai alat-optimasi-terkendas, berguna kelak bukan-sekarang.  

- **[KAJIAN] Erdős–Harary–Tutte (1965) *On the Dimension of a Graph* — Vonis: Diagnostik-Sekunder** — [dokumen](docs/PSI-SIG_Analisis_ErdosHararyTutte_DimGraf.md)  
  *Langkah:* Meninjau makalah EHT 1965 sebagai kandidat diagnostik-sekunder untuk geometri-berdimensi-tetap  
  *Diuji:* Apakah dim-EHT dapat menjadi penggaris-utama atau order-parameter-utama untuk serangan utang-penggaris  
  *Hasil:* Dinilai berguna hanya sebagai diagnostik-sekunder (uji YA/TIDAK), bukan penggaris-utama; empat batas-jujur: integer-kasar, tanpa-algoritma (NP-hard), metrik-kaku bukan-spektral, tanpa-ukuran-probabilitas  

- **[KAJIAN] Mattiolo–Mazzuoccolo–Rajník–Tabarelli (2026) *Geometric Description of d-Dimensional Flows of a Graph* — Vonis: TIDAK Membantu** — [dokumen](docs/PSI-SIG_Analisis_MattioloFlow_TIDAK.md)  
  *Langkah:* Meninjau makalah Mattiolo dkk (2026) untuk relevansi terhadap program dimensi-geometri-emergen PSI-SIG.  
  *Diuji:* Apakah konsep 'dimensi-d' dan cycle-double-cover makalah ini membantu arah-serang utang penggaris-bawaan program.  
  *Hasil:* Vonis TIDAK: 'dimensi' dan 'graf' hanya tumpang-tindih istilah (homonim); grep seluruh 9-halaman menemukan nol kemunculan resolusi, skala, spektral, kausal, entropi, emergent, atau spacetime.  

- **[KAJIAN] Nowotny–Requardt (1997) *Dimension Theory of Graphs and Networks* — Vonis: MEMBANTU-KUAT (nilai-tertinggi sesi-ini)** — [dokumen](docs/PSI-SIG_Analisis_NowotnyRequardt_DimGraf.md)  
  *Langkah:* Meninjau makalah Nowotny–Requardt untuk menilai dukungan arah-serang penggaris-bawaan  
  *Diuji:* Apakah dimensi-graf intensif Nowotny–Requardt mendukung penggaris-intensif dan tuntutan non-lokal seleksi-dimensi  
  *Hasil:* Def 3.6 definisikan D_S intensif; Lemma 3.8: D_S tak-tergantung simpul-awal; Lemma 3.10: D_S stabil di-bawah perubahan-lokal; kesimpulan hal-7: transisi-fase-dimensi menuntut perubahan non-lokal  

- **[KAJIAN] Chartrand–Salehi–Zhang (2000) *The Partition Dimension of a Graph* — Vonis: TIDAK Membantu** — [dokumen](docs/PSI-SIG_Analisis_PartitionDim_TIDAK.md)  
  *Langkah:* Meninjau makalah dimensi-partisi graf untuk relevansi arah-serang utang penggaris-bawaan  
  *Diuji:* Apakah dimensi-partisi (pd) Chartrand–Salehi–Zhang relevan sebagai alat penggaris-intensif untuk dimensi-geometri-emergen  
  *Hasil:* Vonis TIDAK Membantu; pd(Kn)=n dan graf ber-pd=n-1 bersifat EKSTENSIF, kontras dim(Qn)=2 yang jenuh di EHT; nol kemunculan konsep penggaris-intensif dalam 10 halaman.  

- **[KAJIAN] Harris–Hirst–Mossinghoff (2008) *Combinatorics and Graph Theory* (2nd ed.) — Vonis: Kotak-Alat Formal** — [dokumen](docs/PSI-SIG_Analisis_HarrisCombinatorics_KotakAlat.md)  
  *Langkah:* Meninjau isi dan sebaran-konsep buku Combinatorics and Graph Theory untuk relevansi penggaris-fisika  
  *Diuji:* Apakah buku ini mendukung Teori Idris/ToE atau menyediakan alat-baru untuk penggaris-intensif  
  *Hasil:* Vonis: kotak-alat formal, bukan dukungan-fisika/ToE; semua alat-formal sudah-dimiliki, nol-alat-baru; 'dimension' (4 hal) semua homonim, 'physics' (2 hal) insidental  

- **[KAJIAN] Triase 5-PDF-Graf — 4 Homonim Metric-Dimension + 1 Alat-Sejati (Bollobás)** — [dokumen](docs/PSI-SIG_Triase_5PDF_Graf.md)  
  *Langkah:* Triase grep-diskriminatif 5 PDF untuk memisahkan homonim metric-dimension dari alat-sejati pendukung teori-Idris  
  *Hasil:* Empat makalah metric-dimension divonis homonim/tidak-membantu; Bollobás Modern Graph Theory berguna: spektral 201, random-walk 223, kausal/fisika 17 kemunculan, fondasi dimensi-spektral dan random-walk-dimension  

- **[LOLOS] Uji Penggaris-Intensif $D_I^{\rm graf}$ (Myrheim–Meyer) — Vonis: BERHASIL, Size-Invariant** — [dokumen](docs/PSI-SIG_UjiPenggarisIntensif_MMdim.md)  
  *Langkah:* Menguji estimator dimensi Myrheim–Meyer pada VPS N=300–48000 untuk cek size-invariance  
  *Diuji:* Adakah order-parameter-dimensi intensif (size-invariant) yang membedakan chain/manifold/KR  
  *Hasil:* d_MM manifold = 4,08±0,06, eksponen N^-0,0035, drift −1,8% atas N=300–48000, diskriminasi-3-arah kokoh di semua-N  

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [alpha_Nbesar.json](data/alpha_Nbesar.json), [mmdim_Nbesar.json](data/mmdim_Nbesar.json) · figur [alpha_Nbesar_vonis.png](figur/alpha_Nbesar_vonis.png), [eht_dimensi_graf.png](figur/eht_dimensi_graf.png), [farmer_arah_serang.png](figur/farmer_arah_serang.png), [harris_combinatorics.png](figur/harris_combinatorics.png), [mattiolo_flow.png](figur/mattiolo_flow.png), [mmdim_vonis.png](figur/mmdim_vonis.png), [nowotny_requardt.png](figur/nowotny_requardt.png), [partition_dim.png](figur/partition_dim.png), [tiga_pdf_banding.png](figur/tiga_pdf_banding.png), [triase_5pdf_graf.png](figur/triase_5pdf_graf.png)

### 29 Juli 2026

- **[LOLOS] Serangan Aksi-Non-Lokal (BD-ter-smear-Sorkin + penalti-dimensi-intensif) — Vonis: LOLOS lever-16×** — [dokumen](docs/PSI-SIG_SeranganAksiNonLokal.md)  
  *Langkah:* Membangun aksi-BD ter-smear-Sorkin ber-penalti-dimensi-intensif, menguji size-invariance pada N=1000–16000  
  *Diuji:* Dapatkah aksi non-lokal ber-kernel-mesoskala memberi seleksi-4D size-invariant, di-mana aksi-lokal-2-parameter gagal?  
  *Hasil:* Manifold-4D = minimum-global; γmin=0,0164±0,0002 size-invariant, drift g <0,5%, drift γmin +2,6% (N=1000–16000)  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[LOLOS] Uji-Uniteritas-Stone Aksi-Non-Lokal — Vonis: LULUS (syarat-admisibilitas ke-4 tertutup)** — [dokumen](docs/PSI-SIG_UjiStoneUniteritas.md)  
  *Langkah:* Menguji uniteritas Stone pada sektor self-adjoint Hε dari aksi-non-lokal-ter-smear  
  *Diuji:* Apakah aksi-non-lokal-ter-smear lolos uji-uniteritas: evolusi uniter, spektrum-real-terbatas, tak-langgar-kausalitas  
  *Hasil:* Evolusi e^(-isH) uniter presisi-mesin (‖U†U−I‖≈2,6×10⁻¹²); spektrum Hε real & terbatas, max|eig|=1,60 size-invariant (~N^0,0003); B-raw-retarded non-uniter (norm 1,00→1,16).  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[TERKONFIRMASI] Konfirmasi Lever-Diperpanjang Aksi-Non-Lokal (chunk-memori, N=20000) — §4.41** — [dokumen](docs/PSI-SIG_KonfirmasiLeverN20k.md)  
  *Langkah:* Memperpanjang lever N dari 16000 ke 20000 dengan chunk-memori untuk uji size-invariance γ_min  
  *Diuji:* Size-invariance γ_min bertahan pada lever lebih panjang dari N=16000 tanpa OOM-15GB  
  *Hasil:* BERTAHAN; γ_min=0.0165±0.0003 (CV 1.9%) size-invariant; N>20000 tak-tercapai karena VPS hang; A28 tetap AKTIF-BERISIKO belum-TUTUP  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[LOLOS] Vonis-Plateau Aksi-Non-Lokal (N=32000, lever 32×) — §4.41** — [dokumen](docs/PSI-SIG_VonisPlateauN32k.md)  
  *Langkah:* Menguji apakah tren-naik γ_min berhenti (plateau) atau berlanjut pada N=32000  
  *Diuji:* Tren-naik-lembut γ_min pada N≤20000 berlanjut (merambat) atau berhenti (plateau) di N≥32000  
  *Hasil:* γ_min N=32000 = 0,0170, turun-tipis dari N=20000 (0,0171); tren-naik berhenti; γ_min=0,0166±0,0003 (CV 2,0%) size-invariant atas lever-32×  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[CAMPURAN] Derivasi Mesoskala-$c$ dari Prinsip — Dua Kegagalan, Satu Invarian, Mekanisme $c$-Robust (§4.41e)** — [dokumen](docs/PSI-SIG_DerivasiMesoskala_c.md)  
  *Langkah:* Menguji tiga prinsip kandidat (P-flat, P-stasioner, P-min-kopling) untuk menurunkan mesoskala-c  
  *Diuji:* Apakah mesoskala-c dapat diturunkan dari prinsip (P-flat, P-stasioner, P-min-kopling), bukan dipilih-tangan  
  *Hasil:* P-flat GAGAL (g naik monoton, tanpa perlintasan-nol sampai c=200); P-min-kopling menemukan c⋆=7,43±0,03 (CV 0,4%) tapi POST-HOC; mekanisme c-robust terkonfirmasi untuk c∈[2,40].  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[CAMPURAN] Serangan Celah-$\kappa_4$: P-flat Dijadikan Bergigi, dan Koreksi-Regime §4.41 (§4.41f)** — [dokumen](docs/PSI-SIG_CelahKappa4_PflatBergigi.md)  
  *Langkah:* Menguji ulang normalisasi κ4 dan P-flat dengan setup torus-silinder serta kriteria hierarki baru  
  *Diuji:* Apakah kegagalan P-flat berasal dari normalisasi κ4 yang belum-dipatok (konstanta hilang)  
  *Hasil:* Hipotesis normalisasi gugur; P-flat bergigi dan konsisten-nol pada ε∈[0,05;0,08] (τk≈3,4ℓ); titik-kerja c=5 overclaim, jarak-dari-nol 192σ; mekanisme bertahan  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  

- **[CAMPURAN] Uji-Ulang Plateau di Keluarga-Hierarki $\epsilon\propto N^{-1/2}$ — Kriteria Terkoreksi & Uji Out-of-Sample LULUS (§4.41g)** — [dokumen](docs/PSI-SIG_UjiUlangPlateau_Hierarki.md)  
  *Langkah:* Menguji ulang plateau γ_min di keluarga-hierarki ε∝N^-1/2 dengan kriteria terkoreksi dan dua uji out-of-sample.  
  *Diuji:* Apakah plateau γ_min §4.41d bertahan di keluarga-berprinsip ε∝N^-1/2 sesuai kriteria pra-registrasi awal.  
  *Hasil:* Kriteria-awal GAGAL (drift +25%, Spearman p=0,0048); setelah koreksi γ_min→1/9, dua uji out-of-sample LULUS (+1,1% dan +1,4%); plateau keluarga-lama §4.41d dilemahkan, terpaku regime-tak-sah.  
  *Catatan kemudian:* neraca menurunkan A28 ke aktif-berisiko pada 30 Juli 2026 (asimtot Richardson 0,0684, bukan 1/9; −9,6σ). Audit November 2026 mencatat bahwa rute ini memasang dimensi 4 sendiri, lewat koefisien Benincasa–Dowker 4D b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)² — lihat [Koreksi](#koreksi).  
  *Rujukan:* data [pra_registrasi_lever.json](data/pra_registrasi_lever.json)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [celah_kappa4.json](data/celah_kappa4.json), [derivasi_c.json](data/derivasi_c.json), [nonlokal_Nbesar.json](data/nonlokal_Nbesar.json), [nonlokal_chunk.json](data/nonlokal_chunk.json), [parts_32000.json](data/parts_32000.json), [plateau_hier.json](data/plateau_hier.json), [plateau_hier_final.json](data/plateau_hier_final.json) · figur [celah_kappa4.png](figur/celah_kappa4.png), [derivasi_c.png](figur/derivasi_c.png), [nonlokal_lever_N20k.png](figur/nonlokal_lever_N20k.png), [nonlokal_plateau_N32k.png](figur/nonlokal_plateau_N32k.png), [nonlokal_vonis.png](figur/nonlokal_vonis.png), [plateau_hier.png](figur/plateau_hier.png), [stone_uniteritas.png](figur/stone_uniteritas.png) · kode [uji_nonlokal_Nbesar.py](kode/uji_nonlokal_Nbesar.py), [uji_nonlokal_chunk.py](kode/uji_nonlokal_chunk.py), [uji_plateau_hier.py](kode/uji_plateau_hier.py)

<a name="fase-7"></a>
## Fase 7 — Pra-registrasi dan fondasi analitik

*30 Juli 2026 – 1 Agustus 2026*

Pra-registrasi pertama dibekukan 30 Juli untuk tiga serangan atas utang berbobot tertinggi; Serangan-1 dan -2 gugur, Serangan-3 lolos sebagian. Fondasi analitik keluarga graf-tumbuh kun disusun sebagai lema berbukti (T1–T8). Pada 31 Juli rangkaian diagnosis fase-blob berjalan — RE1, DK1 (gugur), KOV, AK4, HUB1 (sebagian), DEG1, EMG1 (gugur). Pada 1 Agustus, CLIF menunjukkan subaljabar genap Clifford ≅ M₂(ℂ) hanya pada signature Lorentzian, dan proyek sampingan X-Propulsion dimulai.

### 30 Juli 2026

- Pra-registrasi pertama dibekukan pukul 20.22 WITA. Sejak itu setiap uji punya berkas pra-registrasi (32 berkas di data/). — [prereg_serangan1_kriteria_fase.json](data/prereg_serangan1_kriteria_fase.json)

- **[RANCANGAN] Dosir Serangan — Tiga Utang Berbobot Tertinggi (pasca-pencabutan §4.41f)** — [dokumen](docs/PSI-SIG_Dosir_Serangan_Bobot_Tinggi.md)  
  *Langkah:* Memperingkat tiga utang berbobot tertinggi dan merancang pra-registrasi tiga serangan falsifikasi  
  *Rujukan:* dokumen [PSI-SIG_Utang_Falsifikasi_Terberbobot.md](docs/PSI-SIG_Utang_Falsifikasi_Terberbobot.md)

- **[GUGUR] Serangan-1 — U-Kriteria-Fase-Crumpled: vonis GAGAL-A + GAGAL-B** — [dokumen](docs/PSI-SIG_Serangan1_KriteriaFase.md)  
  *Langkah:* Menguji apakah pembuangan cabang-crumpled via deg_max berprinsip, memakai jam ternormalisasi τ=flip/N4  
  *Diuji:* Pembuangan cabang-crumpled dengan sidik-jari-fase deg_max bersifat berprinsip, bukan bergantung-pemilihan-cabang  
  *Hasil:* Keempat lengan naik-monoton tanpa jenuh (ρ=+1,000 untuk tiga lengan); L=16 menyentuh lereng 0,00034 lalu bangkit 9,3×; d_s≈4,20 jadi batas-bawah, Δ≥+0,1586 melampaui ambang 0,15  
  *Rujukan:* data [prereg_serangan1_kriteria_fase.json](data/prereg_serangan1_kriteria_fase.json), [relax_2arm_final.json](data/relax_2arm_final.json)

- **[GUGUR] Serangan-2 — U-Asal-Celah-Spektral: mekanisme-tunneling tidak meramalkan spektrum** — [dokumen](docs/PSI-SIG_Serangan2_RasioMassa.md)  
  *Langkah:* Menguji apakah mekanisme-tunneling meramalkan rasio massa lepton dan kuark antar-generasi dari satu κ.  
  *Diuji:* Mekanisme-tunneling memprediksi m_mu/m_e dan m_tau/m_mu dari satu κ terderivasi-struktur.  
  *Hasil:* H1 (spasi-sama) GAGAL di ketiga famili (12,30; 4,32; 0,45). H2 (celah-universal) GAGAL, sebaran 29,4× dan 8,1×. H3 (integer-ΔR) tak-ditolak tapi tak informatif; vonis keseluruhan GAGAL.  
  *Rujukan:* figur [serangan2_rasio_massa.png](figur/serangan2_rasio_massa.png) · data [prereg_serangan2_rasio_massa.json](data/prereg_serangan2_rasio_massa.json)

- **[CAMPURAN] Serangan-3 — U4: H1 LULUS, tetapi Teorema A belum tegak** — [dokumen](docs/PSI-SIG_Serangan3_H1.md)  
  *Langkah:* Uji buta pra-registrasi H1 (Δ_bulk~N^-1) pada graf generatif asli, lalu uji mata-rantai ε_c  
  *Diuji:* H1: Δ_bulk~N^-1 pada keluarga graf non-degenerat; dan mata-rantai ε_c~√Δ_bulk menuju Teorema A  
  *Hasil:* H1 lulus: β=1,0004±0,0004, R²>0,99998 pada dua keluarga non-degenerat (ambang terpenuhi); mata-rantai ε_c tak-terukur, rasio lever/derau hanya 1,4  
  *Rujukan:* figur [serangan3_H1.png](figur/serangan3_H1.png) · data [prereg_serangan3_H1.json](data/prereg_serangan3_H1.json)

- **[KAJIAN] Posisi Teori Idris sebagai Kandidat ToE — dan perbandingannya** — [dokumen](docs/PSI-SIG_Posisi_Kandidat_ToE.md)  
  *Langkah:* Merekap posisi internal Teori Idris dan membandingkannya dengan kandidat ToE lain  
  *Diuji:* Status tiga prediksi novel dan ketahanan pilar ruang-waktu, spektrum massa, serta Teorema A terhadap tiga serangan  
  *Hasil:* Dua vonis negatif tegas, satu kemajuan parsial: pilar ruang-waktu turun ke 2/3, front massa ditutup (+2 kelas-B), H1 lolos uji-buta β=1,0004±0,0004  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  

- **[KAJIAN] Program Analitik-Matematika Teori Idris — Analisis & Daftar Tugas** — [dokumen](docs/PSI-SIG_Program_Analitik_Matematika.md)  
  *Langkah:* Menilai status pembuktian hasil Teori Idris dan menyusun 14 tugas teorema berjenjang  
  *Diuji:* Apakah hasil khas Teori Idris (d_s→4, plateau, transisi GOE→GUE, seleksi-4D) sudah berstatus teorema terbukti  
  *Hasil:* Delapan lema impor sudah berstatus teorema; seluruh hasil khas teori masih berstatus pengukuran numerik, tidak satu pun dengan bukti; disusun 14 tugas berjenjang (T1–T14) untuk menaikkan statusnya  

- **[LOLOS] T3 — Lema Kovariansi-Spektral (U11): pernyataan, bukti, dan audit-mesin** — [dokumen](docs/PSI-SIG_T3_LemaKovariansi.md)  
  *Langkah:* Audit pra-registrasi menguji invariansi spektral kelas-A, estimator teracak, dan ekuivariansi kelas-B pada graf berhingga  
  *Diuji:* Klaim P3-KV bahwa observabel-produksi tak bergantung penomoran/relabeling simpul graf  
  *Hasil:* U-A: lima observabel identik hingga <10^-13. U-B: rasio sd 1,43 dan 0,77 (ambang <2). U-C: selisih 1,0×10^-13, maks 1,1×10^-16 — semua LULUS  
  *Rujukan:* data [T3_UC.json](data/T3_UC.json), [prereg_T3_kovariansi.json](data/prereg_T3_kovariansi.json)

- **[CAMPURAN] T1 — Limit lokal keluarga-kun: dua teorema eksak, satu blokir terukur, dan koreksi-premis U4** — [dokumen](docs/PSI-SIG_T1_LimitLokalKun.md)  
  *Langkah:* Membuktikan dua teorema derajat/siklus, menguji ekor-derajat terhadap kriteria pra-registrasi tightness radius-r  
  *Diuji:* Prediksi rerata-derajat 8−18/N, b1/N 3−8/N, dan syarat-gagal ekor power-law α≤2 untuk tightness radius-r  
  *Hasil:* Prediksi menimpa pengukuran identik (b1/N: 2,99000/2,99500/2,99750/2,99875); namun α=1,32≤2 dan E[deg²]~N^0,53 divergen, memicu cabang GAGAL; degmax 32→169  
  *Rujukan:* data [prereg_T1_BS.json](data/prereg_T1_BS.json)

- **[CAMPURAN] T4 — Konsentrasi estimator $d_s$: lema-naif GUGUR, kaskade-embedding dominan, dan caveat wajib untuk semua $d_s$ satu-seed** — [dokumen](docs/PSI-SIG_T4_KonsentrasiDs.md)  
  *Langkah:* Mengukur konsentrasi dₛ lintas N=400–3200 untuk menguji lema-naif dan ambang LEMAH-vs-NONE  
  *Diuji:* Prediksi lema-naif γ=1 (H-KASKADE) dan ambang LEMAH (0,3<γ<0,7) vs NO-SELF-AVERAGING (γ≤0,3)  
  *Hasil:* Fit Var~N^-γ: γ=0,35, jackknife [0,16;0,58]; γ=1 tersingkir (H-KASKADE gugur); LEMAH vs NO-SELF-AVERAGING tak-terputuskan; mean dₛ drift 2,978→4,458 melewati 4 tanpa jenuh.  
  *Rujukan:* data [prereg_T4_konsentrasi.json](data/prereg_T4_konsentrasi.json)

- **[NASKAH] Fondasi Analitik Keluarga Graf-Tumbuh Kun: Kovariansi Spektral, Limit Lokal Ekor-Berat, dan Kegagalan Konsentrasi Estimator Dimensi** — [dokumen](docs/PSI-SIG_Naskah_Fondasi_Gelombang1.md)  
  *Langkah:* Membuktikan kovariansi spektral, limit lokal ekor-berat, dan konsentrasi estimator dimensi kun  
  *Diuji:* Invariansi spektral kelas-A/B, premis derajat-terbatas kun, dan prediksi Var[d_s]=O(1/N) dari Efron–Stein  
  *Hasil:* T3: audit-mesin lolos ketiga uji. T1: b1/N=3-8/N menjadi teorema, tetapi ekor derajat P(deg≥d)~d^-1,32 menempatkan kun di kelas ekor-berat. T4: γ=0,35 menggugurkan γ=1; H-KASKADE gugur.  

- **[CAMPURAN] T8 — Teorema-A dari prinsip: eksponen $-1/2$ terderivasi untuk keluarga derajat-terbatas, dan bergeser pada keluarga-kun** — [dokumen](docs/PSI-SIG_T8_TeoremaA_PandeyMehta.md)  
  *Langkah:* Menurunkan eksponen Teorema-A dari β dan θ; menguji hipotesis H2 pada tiga keluarga graf  
  *Diuji:* Hipotesis delokalisasi H2/H2' dan klaim eksponen crossover −1/2 bersifat universal  
  *Hasil:* degree_bounded: eksponen −0,497 vs target −0,500; kun bergeser ke −0,218. H2 literal GUGUR (faktor 2,21/2,14/2,13); H2' lolos pada dua keluarga, GUGUR pada kun (CV 13,7%).  
  *Rujukan:* data [prereg_T8_pandeymehta.json](data/prereg_T8_pandeymehta.json)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [T1_momen.json](data/T1_momen.json), [T1_pemandu.json](data/T1_pemandu.json), [T3_UA.json](data/T3_UA.json), [T3_UB.json](data/T3_UB.json), [T4_varians.json](data/T4_varians.json), [T4_varians_v2.json](data/T4_varians_v2.json), [T8_eksponen.json](data/T8_eksponen.json), [T8_epsc_test.json](data/T8_epsc_test.json), [T8_pandeymehta.json](data/T8_pandeymehta.json), [fase3_audit.json](data/fase3_audit.json), [fase3_lam2_kausal.json](data/fase3_lam2_kausal.json), [serangan1_hasil.json](data/serangan1_hasil.json), [serangan2_hasil.json](data/serangan2_hasil.json), [serangan2_null.json](data/serangan2_null.json), [serangan3_degen.json](data/serangan3_degen.json), [serangan3_epsc.json](data/serangan3_epsc.json), [serangan3_epsc_noise.json](data/serangan3_epsc_noise.json), [serangan3_irregular.json](data/serangan3_irregular.json), [serangan3_kuhn.json](data/serangan3_kuhn.json), [serangan3_vonis.json](data/serangan3_vonis.json) · figur [T1_limit_kun.png](figur/T1_limit_kun.png), [T3_kovariansi.png](figur/T3_kovariansi.png), [T4_konsentrasi.png](figur/T4_konsentrasi.png), [T8_pandeymehta.png](figur/T8_pandeymehta.png), [fase3_cabut.png](figur/fase3_cabut.png), [serangan1_kriteria_fase.png](figur/serangan1_kriteria_fase.png)

### 31 Juli 2026

- **[LOLOS] T6 — Parameter-orde fase yang berteorema: $d_H$ menggantikan $\deg_{\max}$** — [dokumen](docs/PSI-SIG_T6_ParameterOrde.md)  
  *Langkah:* Merumuskan teorema T6a/T6b untuk d_H dan menguji keduanya plus T6c pada empat jenis graf  
  *Diuji:* T6a: hub ekstensif memaksa d_H divergen; T6b: pertumbuhan polinomial mengurung d_H dan diameter; T6c: zona-abu tak terpisah tegas  
  *Hasil:* Empat uji-jatuh lulus: bintang tumbuh 4,98→5,98 (+1,0 per 4×); torus-4D 2,71→2,98→3,14 menuju 4; siklus 0,98→0,99 menuju 1; kun 2,86→3,85, sebaran ±0,35→±0,75  
  *Rujukan:* data [prereg_T6_parameter_orde.json](data/prereg_T6_parameter_orde.json)

- **[CAMPURAN] T2 — Ketiadaan-atom GAGAL pada keluarga-kun-generatif: teorema-kembar tegak dan meramalkan atom yang tumbuh** — [dokumen](docs/PSI-SIG_T2_KetiadaanAtom.md)  
  *Langkah:* Menguji teorema atom-kembar T2a dan lema bebas-kembar-makro T2b pada kun-generatif seed-0  
  *Diuji:* Lema T2b: kun-generatif bebas-kembar-makro (ketiadaan-atom), kriteria pra-registrasi 't_frac tidak-turun' terhadap N  
  *Hasil:* T2a: mult(λ=1)≥kelebihan-kembar terpenuhi 3/3 (1≥1, 1≥1, 30≥24); T2b gugur: t_frac NAIK 4,2× dan 8,4×; vonis: ketiadaan-atom GAGAL pada keluarga-kun-generatif  
  *Rujukan:* data [prereg_T2_atom.json](data/prereg_T2_atom.json)

- **[RANCANGAN] Dosir Kelahiran-4D — arah penurunan analitik untuk utang "Dimensi (awet→lahir)"** — [dokumen](docs/PSI-SIG_Dosir_Kelahiran4D_Analitik.md)  
  *Langkah:* Memetakan utang 'dimensi awet→lahir' ke cabang matematika yang punya teorema 'mengapa 4', dengan tiga rute terperingkat dan titik-gagal.  
  *Hasil:* Revisi-1 menambah kendala K7: target 3+1 Lorentzian, bukan 4 isotropik; peringkat rute A/B ditukar atas koreksi arah pengguna.  
  *Rujukan:* dokumen [PSI-SIG_UjiAnisotropi_z2_Vonis.md](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md), [PSI-SIG_B1prime_NonKomutativitas.md](docs/PSI-SIG_B1prime_NonKomutativitas.md), [PSI-SIG_RuteD_Lam2Puncak.md](docs/PSI-SIG_RuteD_Lam2Puncak.md), [PSI-SIG_B2_Heisenberg.md](docs/PSI-SIG_B2_Heisenberg.md)

- **[LOLOS] RUTE-D — puncak $\lambda_2$ di $d{=}4$: dari petunjuk-selamat menjadi PETUNJUK-TERUJI** — [dokumen](docs/PSI-SIG_RuteD_Lam2Puncak.md)  
  *Langkah:* Menguji petunjuk-M4 (puncak λ2 di d=4) lewat tiga hipotesis pra-teregistrasi dengan kontrol-null kerapatan.  
  *Diuji:* Petunjuk M4: λ2 graf-kausal memuncak di d=4, diuji lewat ketahanan-N, kontrol-konfound kerapatan, dan persistensi di graf-link.  
  *Hasil:* Argmax=4 pada 15/15 grup (H-D1, LOLOS); Δ memuncak di d=4 pada ketiga N (H-D2, LOLOS penuh); di graf-link argmax=6, puncak tidak bertahan (H-D3, non-mengikat).  
  *Rujukan:* figur [ruteD_lam2_puncak.png](figur/ruteD_lam2_puncak.png) · data [prereg_ruteD_lam2puncak.json](data/prereg_ruteD_lam2puncak.json)

- **[CAMPURAN] B2_bukti.md** — [dokumen](docs/B2_bukti.md)  
  *Langkah:* Membuktikan batas atas-bawah |B(r)| orde r^4 dan anisotropi z=2 di H3(Z)  
  *Diuji:* Klaim |B(r)| tumbuh order r^4 (dimensi homogen 4) dan arah-pusat menskala kuadratik (z=2) pada grup Heisenberg  
  *Hasil:* Batas atas (2r+1)^2(2r^2+1)=O(r^4) dan bawah C r^4 terbukti QED; rasio c_max/a_max^2 di [1/16, 1] (z=2); d_s=4 via Varopoulos diimpor tanpa verifikasi-mesin.  

- **[LOLOS] B2 — Teorema $r^4$ dan anisotropi $z{=}2$ pada $H_3(\mathbb{Z})$: "$3{+}1$ berdimensi-homogen 4" tegak pada objek-model** — [dokumen](docs/PSI-SIG_B2_Heisenberg.md)  
  *Langkah:* BFS eksak graf-Cayley H3(Z) sampai r=36, uji 4 kriteria interval-keras beku  
  *Diuji:* Skala |B(r)|~r⁴, eksponen c_max~r^η, eksponen |z^c|~c^μ, dan kontrol ℤ³ terhadap ambang beku  
  *Hasil:* U1 lereng 4,004 dalam [3,80;4,20]; U2 2,002 dalam [1,90;2,10]; U3 0,485 dalam [0,45;0,55]; U4 kontrol 2,938 dalam [2,85;3,10] — 4/4 lolos  
  *Rujukan:* figur [B2_heisenberg.png](figur/B2_heisenberg.png) · data [prereg_B2_heisenberg.json](data/prereg_B2_heisenberg.json) · dokumen [B2_bukti.md](docs/B2_bukti.md)

- **[RANCANGAN] anisotropi_revisi_objek.md** — [dokumen](docs/anisotropi_revisi_objek.md)  
  *Langkah:* Mengoreksi objek-uji pra-registrasi 091d7f26 sebelum data dibaca, mengganti dengan pra-registrasi baru  
  *Hasil:* Objek RUTE-D padat dan berukuran-tetap, diameter tak-berarah = 2-3 untuk semua N,d (500-4000); tidak ada rezim-pertumbuhan untuk diukur  

- **[KAJIAN] B1_draf_pernyataan.md** — [dokumen](docs/B1_draf_pernyataan.md)  
  *Langkah:* Menilai draf pernyataan B1 yang menjembatani aturan-tumbuh-PSI ke H3(Z)  
  *Diuji:* Klaim B1 bahwa aturan-tumbuh PSI menghasilkan kuasi-isometri literal ke H3(Z) dengan G_waktu sebagai komutator z  
  *Hasil:* G_ruang di kun berdimensi 4, bukan 2 seperti H3(Z); non-komutativitas proses-dependen; kun ternyata small-world, diameter tak-berarah tetap di 8 dari N=1000 sampai N=8000  

- **[TAK-TERPUTUSKAN] Uji-Anisotropi-z2 — pemandu untuk lema-B1: TAK-BERDAYA pada dua objek yang dicoba** — [dokumen](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md)  
  *Langkah:* Menguji anisotropi-z2 (η_proc vs η_emb) pada graf kun dan RUTE-D sebagai pemandu lema-B1  
  *Diuji:* Apakah arah-proses menunjukkan anisotropi skala-z2 terhadap arah-embedding, mendukung lema-B1  
  *Hasil:* Diameter kun datar di 8 untuk N=1000–8000; lever/derau hanya 0,013 (N=2000) dan 0,318 (N=4000), jauh di bawah ambang ≫1 yang disyaratkan  
  *Rujukan:* figur [anisotropi_z2_vonis.png](figur/anisotropi_z2_vonis.png) · data [prereg_anisotropi_z2.json](data/prereg_anisotropi_z2.json), [prereg_anisotropi_z2_revisi_kun.json](data/prereg_anisotropi_z2_revisi_kun.json) · dokumen [B1_draf_pernyataan.md](docs/B1_draf_pernyataan.md)

- **[RANCANGAN] B1prime_bukti.md** — [dokumen](docs/B1prime_bukti.md)  
  *Langkah:* Menyusun argumen elementer non-komutativitas tumbuh-graf dan kaitannya dengan K_skew  
  *Diuji:* Klaim bahwa tukar-urutan-lahir simpul (T_i) mengubah struktur topologi graf dan spektrum K_skew, bukan sekadar relabeling  

- **[CAMPURAN] B1' — reformulasi jujur jembatan aturan-tumbuh-kun: non-komutativitas STRUKTURAL tegak, koneksi-K_skew PARSIAL** — [dokumen](docs/PSI-SIG_B1prime_NonKomutativitas.md)  
  *Langkah:* Menguji non-komutativitas struktural aturan-tumbuh-kun dan korelasinya dengan K_skew  
  *Diuji:* Non-komutativitas struktural arah-proses/arah-ruang (B1a) dan koneksi perubahan-topologi dengan K_skew (B1b)  
  *Hasil:* B1a TEGAK: frac≈0,905×sisa−0,022, tak bergeser dengan N. B1b PARSIAL: gabungan r=0,50, p=0,011, di bawah ambang ≥90%-korelasi-kasus.  
  *Rujukan:* figur [B1prime_vonis.png](figur/B1prime_vonis.png) · data [prereg_B1prime.json](data/prereg_B1prime.json) · dokumen [PSI-SIG_UjiAnisotropi_z2_Vonis.md](docs/PSI-SIG_UjiAnisotropi_z2_Vonis.md)

- **[RANCANGAN] T2c_bukti.md** — [dokumen](docs/T2c_bukti.md)  
  *Langkah:* Bukti manual T2c sebelum komputasi: dikotomi representasi (Schur) dan korolari falsifiabel untuk graf kun.  
  *Diuji:* T2c_b: |Aut(G)| = Π m_k! tepat — tak ada automorfisme graf kun di luar subgrup simpul-kembar.  

- **[CAMPURAN] T2c — Dikotomi-Atom via Teori-Representasi: teorema tegak, korolari-kun gagal-ringan (koinsidensi klik-benih)** — [dokumen](docs/PSI-SIG_T2c_DikotomiAutomorfisme.md)  
  *Langkah:* Deteksi kelas-kembar dan hitung |Aut(G)| eksak pada 48 instansi kun, bandingkan kontrol torus/ER  
  *Diuji:* |Aut(kun_N)| = produk m_k! tepat, hanya subgrup-kembar tanpa automorfisme tambahan  
  *Hasil:* Rasio median kun 1,0 tapi 2/48 instansi (4,2%) punya rasio 2,0 (N=20 seed0, N=100 seed2), tak-persisten, berasal dari residu klik-benih K6  
  *Rujukan:* figur [T2c_dikotomi.png](figur/T2c_dikotomi.png) · data [prereg_T2c_dikotomi.json](data/prereg_T2c_dikotomi.json) · dokumen [PSI-SIG_T2_KetiadaanAtom.md](docs/PSI-SIG_T2_KetiadaanAtom.md)

- **[CAMPURAN] RE1 — Buang re-embed: memperbaiki dua syarat sebagian, tapi fase-blob punya TIGA akar independen** — [dokumen](docs/PSI-SIG_RE1_BuangReembed.md)  
  *Langkah:* Menguji buang re-embed (reembed_every 150→500→2000→∞) terhadap tiga prediksi beku H-RE1a/b/c  
  *Diuji:* Re-embed periodik adalah sumber-tunggal pelanggaran syarat-1 lokalitas dan syarat-4 kovarian sekaligus  
  *Hasil:* H-RE1a SEBAGIAN (diameter 9→28, tetap p=0,077<0,20); H-RE1b GUGUR (fraksi tetap ≈0,45); H-RE1c kuat: hub maksimum 222→40  
  *Rujukan:* figur [RE1_reembed_vonis.png](figur/RE1_reembed_vonis.png) · data [prereg_RE1_reembed.json](data/prereg_RE1_reembed.json)

- **[GUGUR] DK1 — Dimensi-kausal DAG-urutan-lahir kun: tiga estimator BERCABANG, manifold-hood gugur** — [dokumen](docs/PSI-SIG_DK1_DimensiKausal.md)  
  *Langkah:* Menguji konsistensi tiga estimator dimensi independen pada DAG urutan-lahir kun  
  *Diuji:* H-DK1-KONSISTEN vs H-DK1-BERCABANG: apakah tiga estimator dimensi sepakat, menandakan kun manifold-like  
  *Hasil:* Myrheim–Meyer naik 2,62→3,82, midpoint turun 2,29→1,93, chain-length datar 2,00; spread melebar 0,62→1,89, melewati ambang 1,0  
  *Rujukan:* figur [DK1_bercabang_vonis.png](figur/DK1_bercabang_vonis.png) · data [prereg_DK1_dimkausal.json](data/prereg_DK1_dimkausal.json)

- **[KAJIAN] KOV_bukti.md** — [dokumen](docs/KOV_bukti.md)  
  *Langkah:* Membuktikan teorema dua-arah kovarian attachment: bebas-agregat vs bergantung-agregat, plus konstruksi dan batas emergensi  
  *Diuji:* Klaim bahwa aturan kovarian (frac-topo→0) berlaku bila-dan-hanya-bila attachment tak bergantung agregat-berjalan  
  *Hasil:* Arah-⟸ terbukti: frac-topo = O(1/N) tanpa agregat; arah-⟹ terbukti: frac-topo = Theta(1) dengan agregat, cocok RE1-terukur 0,45; tensi kovarian-emergen tetap TERBUKA  

- **[CAMPURAN] KOV — Aturan-tumbuh KOVARIAN-SEJATI: kovarian tercapai sebagai teorema; manifold butuh JUGA derajat-variabel + non-directedness** — [dokumen](docs/PSI-SIG_KOV_KovarianSejati.md)  
  *Langkah:* Membuktikan kriteria kovarian, menguji prediksi ekspansi-support, dan menelusuri akar non-kovarian via tangga-diagnostik  
  *Diuji:* KOV-a kriteria kovarian; H-KOVb prediksi growbox p=1/4 vs blob-tetap; akar-blob derajat-tetap/directedness via tangga-diagnostik  
  *Hasil:* KOV-a: frac-topo=0,0000 (N=500/1000/2000). KOV-b: prediksi gugur, growbox p_diam=0,121 (bukan 0,25), growbox≈fixed (0,130). KOV-c: directedness faktor dominan (66%), derajat-tetap minor (34%).  
  *Rujukan:* figur [KOV_vonis.png](figur/KOV_vonis.png) · data [prereg_KOV.json](data/prereg_KOV.json)

- **[LOLOS] AK4 — Akar-keempat fase-blob: struktur LORENTZIAN (kerucut-cahaya) vs Euclidean menentukan lokalitas** — [dokumen](docs/PSI-SIG_AK4_SignatureLorentzian.md)  
  *Langkah:* Menguji bentuk wilayah-attachment (bola-Euclidean vs kerucut-cahaya) via chain-length pada sprinkling kovarian  
  *Diuji:* H-AK4-signature: akar lokalitas ditentukan bentuk wilayah-attachment (kerucut-cahaya vs bola-Euclidean), bukan arah  
  *Hasil:* Kerucut memberi pL=0,199–0,292 (band kalibrasi manifold-D4 ~0,21); bola-Euclidean memberi pL=0,914, yakni rantai-terentang bukan manifold  
  *Rujukan:* figur [AK4_signature_vonis.png](figur/AK4_signature_vonis.png) · data [prereg_AK4.json](data/prereg_AK4.json)

- **[SEBAGIAN] HUB1 — Konstruksi tunggal kovarian + kerucut-cahaya + cutoff-hub: tiga syarat HAMPIR-serentak** — [dokumen](docs/PSI-SIG_HUB1_TigaSyarat.md)  
  *Langkah:* Menguji konstruksi k-nearest-in-cone kovarian terhadap lokalitas-chain, derajat-terbatas, dan kovarian serentak  
  *Diuji:* H-HUB1a derajat-datar, H-HUB1b p_L-bertahan, H-HUB1c joint — apakah satu konstruksi memenuhi tiga syarat serentak  
  *Hasil:* p_L=0,18–0,19 (lulus); q_deg=0,15 vs Hasse 0,58 (hampir, bukan nol); rasio-maxdeg 1,34–1,55 vs 3,45; kovarian lulus; H-HUB1a sebagian, H-HUB1b tegak, H-HUB1c hampir.  
  *Rujukan:* figur [HUB1_vonis.png](figur/HUB1_vonis.png) · data [prereg_HUB1.json](data/prereg_HUB1.json)

- **[TERKONFIRMASI] DEG1_bukti.md** — [dokumen](docs/DEG1_bukti.md)  
  *Langkah:* Membuktikan tiga lema batas derajat (DEG1a identitas cacah, DEG1b lantai-log, DEG1c cap keras) untuk HC-M  
  *Diuji:* Apakah rerata-derajat terbatas, ekor derajat-keluar sub-eksponensial (bukan power-law), dan derajat total HC-M terbatas keras  
  *Hasil:* Rerata-derajat ≤ 2k_max tak bersyarat (DEG1a); ekor derajat-keluar eksponensial terverifikasi numerik via CCDF (DEG1b); deg(v) ≤ k_in + k_out untuk semua v, semua N, by-construction (DEG1c)  

- **[CAMPURAN] DEG1 — Syarat-2 LUNAS: mutual-cap kovarian memberi derajat $O(1)$ keras; lantai-log HC tak-terputuskan-numerik** — [dokumen](docs/PSI-SIG_DEG1_DerajatTerbatas.md)  
  *Langkah:* Menguji lantai-log HC tanpa-cap dan membangun konstruksi mutual-cap HC-M  
  *Diuji:* H-DEG1a: fit-log menang atas fit-power untuk derajat-keluar HC; derajat HC-M dibatasi k_in+k_out  
  *Hasil:* Fit power N^0,149 menang tipis atas fit log 8,9 ln N (SSE 18,0 vs 24,7), kebalikan prediksi H-DEG1a; namun HC-M: deg≤k_in+k_out=24 eksak, p_L=0,197, 4 syarat LUNAS  
  *Rujukan:* figur [DEG1_vonis.png](figur/DEG1_vonis.png) · data [prereg_DEG1.json](data/prereg_DEG1.json)

- **[KAJIAN] EMG1_bukti.md** — [dokumen](docs/EMG1_bukti.md)  
  *Langkah:* Membuktikan kovarian EMG melalui induksi atas rank attachment  
  *Diuji:* Apakah attachment EMG adalah fungsi murni dari data-quenched masa lalu (KOV-a)  
  *Hasil:* Induksi membuktikan G_r = F'({data-quenched j<=r}), bersyarat jadwal-refresh butir-1, efek O(1/N); stabilitas-numerik dan emergensi tidak dibuktikan.  

- **[GUGUR] EMG1 — Dimensi-emergen dari spektrum-global: GAGAL-INFORMATIF (sirkular + kolaps)** — [dokumen](docs/PSI-SIG_EMG1_DimensiEmergen.md)  
  *Langkah:* Membangun EMG dari embedding spektral dan menguji gerbang-kontrol dimensi-emergen  
  *Diuji:* Apakah dimensi-emergen dari spektrum-global memilih-diri tanpa angka-dimensi dipasang di muka  
  *Hasil:* D_weyl naik dengan N untuk m=4 (7,7→12,6) dan m=8 (15,0→32,7), selisih ~20; p_L=0,116/0,041 di bawah band 0,18–0,30 — SIRKULAR dan KOLAPS terpicu sekaligus  
  *Rujukan:* figur [EMG1_vonis.png](figur/EMG1_vonis.png) · data [prereg_EMG1.json](data/prereg_EMG1.json) · dokumen [EMG1_bukti.md](docs/EMG1_bukti.md)

- **[KAJIAN] Dosir — Sintesis dua teks-tinjauan pengguna: cacah-dimensi (putaran-1) dan struktur-$i$ (putaran-2)** — [dokumen](docs/PSI-SIG_Dosir_TinjauanDimensiSignature.md)  
  *Langkah:* Mensintesis dua teks-tinjauan pengguna dengan verifikasi komputasi dan neraca sumbangan.  
  *Diuji:* Klaim struktural dua teks tinjauan (cacah-dimensi putaran-1, struktur-i putaran-2) tentang signature dan holonomi causal set.  
  *Hasil:* 87,6% siklus berholonomi nol; frustrasi kausal 12,4% siklus-terpendek lolos dua kontrol; tiga koreksi K1–K3 atas putaran-1; tak satu pun teks memberi mekanisme penurun dimensi/signature.  
  *Direvisi sampai 1 Agustus 2026 (3 versi).*  
  *Rujukan:* figur [KONF1_probe.png](figur/KONF1_probe.png) · dokumen [PSI-SIG_CLIF_SignatureAljabar.md](docs/PSI-SIG_CLIF_SignatureAljabar.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [AK4_bentuk.json](data/AK4_bentuk.json), [AK4_hasse.json](data/AK4_hasse.json), [B1a_magnitudo.json](data/B1a_magnitudo.json), [B1a_ujijatuh.json](data/B1a_ujijatuh.json), [B1b_ujijatuh.json](data/B1b_ujijatuh.json), [B2_ujijatuh.json](data/B2_ujijatuh.json), [DEG1_hasil.json](data/DEG1_hasil.json), [DK1_calib.json](data/DK1_calib.json), [DK1_tiga_estimator.json](data/DK1_tiga_estimator.json), [EMG1_inti.json](data/EMG1_inti.json), [EMG1_kontrol.json](data/EMG1_kontrol.json), [EXP1_probe.json](data/EXP1_probe.json), [HUB1_konfirmasi.json](data/HUB1_konfirmasi.json), [HUB1_scan.json](data/HUB1_scan.json), [IMG1_probe.json](data/IMG1_probe.json), [KONF1_bias.json](data/KONF1_bias.json), [KONF1_probe.json](data/KONF1_probe.json), [KOV_2x2.json](data/KOV_2x2.json), [KOV_radius.json](data/KOV_radius.json), [RE1_tangga.json](data/RE1_tangga.json), [T2_atom.json](data/T2_atom.json), [T2_diagnosis.json](data/T2_diagnosis.json), [T2c_ujijatuh.json](data/T2c_ujijatuh.json), [T2c_ujijatuh_luas.json](data/T2c_ujijatuh_luas.json), [T6_ujijatuh.json](data/T6_ujijatuh.json), [anisotropi_kun.json](data/anisotropi_kun.json), [audit_4syarat.json](data/audit_4syarat.json), [kun_KR_height.json](data/kun_KR_height.json), [ruteD_lam2.json](data/ruteD_lam2.json), [ruteD_link.json](data/ruteD_link.json), [ruteD_vonis.json](data/ruteD_vonis.json) · figur [EXP1_probe.png](figur/EXP1_probe.png), [T2_atom.png](figur/T2_atom.png), [T6_parameter_orde.png](figur/T6_parameter_orde.png), [kun_KR_smallworld.png](figur/kun_KR_smallworld.png), [kun_MM_dag_probe.png](figur/kun_MM_dag_probe.png), [kun_audit_4syarat.png](figur/kun_audit_4syarat.png)

### 1 Agustus 2026

- **[KAJIAN] Pemilihan jalur serangan-T — perbandingan lima opsi, dengan pra-verifikasi inti-matematis** — [dokumen](docs/PSI-SIG_PemilihanJalur_SeranganT.md)  
  *Langkah:* Membandingkan lima opsi serangan-T dan memverifikasi inti-matematis CLIF sebelum merekomendasikan  
  *Diuji:* Klasifikasi subaljabar-genap Cl⁰(p,q) pada p+q=4, dan apakah premis substrat-PSI C⊗H tegak tanpa syarat  
  *Hasil:* Dim 8 memaksa p+q=4; hanya (3,1) dan (1,3) memberi z²=-I, aljabar simple M₂(C); premis substrat C⊗H ternyata [TERBUKA], bukan tegak  
  *Rujukan:* dokumen [PSI-SIG_Analisis_MakalahImajiner.md](docs/PSI-SIG_Analisis_MakalahImajiner.md)

- **[CAMPURAN] CLIF -- bukti manual (ditulis SEBELUM verifikasi mesin)** — [dokumen](docs/CLIF_bukti.md)  
  *Langkah:* Membuktikan secara manual klasifikasi (p,q) dengan Cl⁰ atau Cl isomorfik M₂(C), lalu lema bersyarat 3+1  
  *Diuji:* P1: substrat PSI isomorfik M₂(C); P2: realisasi via subaljabar-genap Cl⁰; klasifikasi (p,q) sesuai M₂(C)  
  *Hasil:* Rute-genap: n = 4, {(3,1),(1,3)} Lorentzian (QED-5). Rute-penuh: n = 3, {(3,0),(1,2)} realisasi-bersaing; tanpa P2 tak dapat dinyatakan 3+1. P1 TERBUKA, P2 asumsi; hasil CLIF-c wajib disebut lema-bersyarat.  

- **[LOLOS] CLIF — Signature dari aljabar-pembagi: $\mathrm{Cl}^0\cong M_2(\mathbb{C})$ HANYA pada Lorentzian $n{=}4$** — [dokumen](docs/PSI-SIG_CLIF_SignatureAljabar.md)  
  *Langkah:* Membuktikan klasifikasi subaljabar-genap Clifford lewat lema-dulu, lalu memverifikasi mesin pada 25 signature n=2–6.  
  *Diuji:* CLIF-a: Cl⁰(p,q) ≅ M₂(ℂ) hanya untuk signature Lorentzian (3,1) dan (1,3).  
  *Hasil:* Teorema tegak: rute-genap memaksa n=4, dan pusat ≅ ℂ hanya bila q ganjil. Premis P1 (substrat PSI ≅ M₂(ℂ)) tetap terbuka; signature tidak diturunkan dari postulat informasi.  
  *Rujukan:* figur [CLIF_vonis.png](figur/CLIF_vonis.png) · data [prereg_CLIF.json](data/prereg_CLIF.json) · dokumen [PSI-SIG_Dosir_TinjauanDimensiSignature.md](docs/PSI-SIG_Dosir_TinjauanDimensiSignature.md), [CLIF_bukti.md](docs/CLIF_bukti.md)

- **[TERKONFIRMASI] PROYEK X-PROPULSION — FASE 0: FONDASI** — [dokumen](docs/fondasi_x_propulsion.md)  
  *Langkah:* Memverifikasi identitas F_maks=P/c tak berubah oleh akuntansi bit Landauer  
  *Diuji:* Apakah akuntansi energi-informasi/bit dapat menaikkan batas thrust roket foton di atas P/c  
  *Hasil:* Identitas F=P/c eksak (SymPy=0); pada T∈{300, 3, 1} K, P=1 MW, F=3.335641e-03 N identik di ketiga suhu, selisih relatif < 1e-12.  
  *Rujukan:* kode [verif_fondasi.py](kode/verif_fondasi.py) · data [batas_fondasi.csv](data/batas_fondasi.csv)

- **[CAMPURAN] PROYEK X-PROPULSION — FASE 1: JALUR SPEKULATIF** — [dokumen](docs/jalur_spekulatif_x_propulsion.md)  
  *Langkah:* Verifikasi simbolik/numerik dua mekanisme propulsi spekulatif (gradien-entropi, inersia-emergen) via skrip  
  *Diuji:* Apakah mesin gradien-entropi (Blok A) dan modulasi inersia-emergen (Blok B) memberi keuntungan propulsi nyata  
  *Hasil:* Blok A: F/P=1,325537×10⁻²² N/W=3,97×10⁻¹⁴×1/c, kalah 14 orde dari roket foton, gagal F3. Blok B: keuntungan propulsif nol (Proposisi B.2), no-free-lunch terbukti  
  *Rujukan:* kode [verif_spekulatif.py](kode/verif_spekulatif.py) · dokumen [fondasi_x_propulsion.md](docs/fondasi_x_propulsion.md)

- **[CAMPURAN] PROYEK X-PROPULSION — FASE 1: JALUR KONSERVATIF** — [dokumen](docs/jalur_konservatif_x_propulsion.md)  
  *Langkah:* Menguji lema mesin buang-Landauer dan demon Maxwell fotonik terhadap titik-gagal F1–F6 Fase 0  
  *Diuji:* Apakah mesin buang-Landauer dan demon Maxwell fotonik dapat melampaui batas roket foton P/c tanpa melanggar F1–F6  
  *Hasil:* L1 lolos semua uji-jatuh; mesin identik-trivial dengan roket foton. T2–T4 lolos semua titik-gagal F1–F6; demon-CMB menang hanya bila T_d < 5,196 T_rad, tapi nihil-praktis (1,4e−14 N/m², sembilan orde di bawah layar surya)  
  *Rujukan:* kode [verif_konservatif.py](kode/verif_konservatif.py)

- **[NASKAH] X-PROPULSION: Propulsi Wahana Antariksa lewat Manipulasi Informasi — Batas, Mekanisme, dan Satu Kandidat yang Bertahan** — [dokumen](docs/naskah_x_propulsion.md)  
  *Langkah:* Menguji enam titik-gagal pada propulsi informasi: akuntansi bit, buang-Landauer, demon Maxwell, jalur spekulatif  
  *Diuji:* Apakah manipulasi informasi (hapus/tulis/ukur bit) dapat menghasilkan thrust melebihi batas roket foton F ≤ P/c  
  *Hasil:* F_maks = P/c terbukti tak terlampaui (Teorema 1); buang-Landauer memberi thrust gratis 2.223761×10⁻³ N per MW; demon Maxwell plafon u/3 = 1.390579×10⁻¹⁴ N/m² nihil-praktis; MGE kalah 14 orde, gugur F3; Teorema 5: untung nol eksak.  
  *Rujukan:* kode [verif_fondasi.py](kode/verif_fondasi.py), [verif_x_propulsion.py](kode/verif_x_propulsion.py), [verif_spekulatif.py](kode/verif_spekulatif.py), [verif_konservatif.py](kode/verif_konservatif.py) · data [hasil_spekulatif.csv](data/hasil_spekulatif.csv), [vonis_titik_gagal.csv](data/vonis_titik_gagal.csv), [hasil_konservatif.csv](data/hasil_konservatif.csv), [perbandingan_propulsi_x.csv](data/perbandingan_propulsi_x.csv), [batas_fondasi.csv](data/batas_fondasi.csv) · dokumen [jalur_konservatif_x_propulsion.md](docs/jalur_konservatif_x_propulsion.md), [jalur_spekulatif_x_propulsion.md](docs/jalur_spekulatif_x_propulsion.md), [fondasi_x_propulsion.md](docs/fondasi_x_propulsion.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [CLIF_ujijatuh.json](data/CLIF_ujijatuh.json), [plan_x-propulsion-konsep-propulsi-baru-dari-k_383b3fe9.json](data/plan_x-propulsion-konsep-propulsi-baru-dari-k_383b3fe9.json), [prereg_KAP.json](data/prereg_KAP.json)

<a name="fase-8"></a>
## Fase 8 — Penyajian dan tinjauan luar

*27 Agustus 2026 – 9 September 2026*

Setelah jeda, program disajikan untuk pembaca luar: narasi populer (27 Agustus) dan rangkuman untuk review ahli (8 September). Pengguna menulis kajian review; tanggapannya menerima sebelas temuan, membuktikan dua obstruksi baru, dan mencabut satu klaim. Pada 9 September pengguna mengusulkan arah baru berbasis respons pengamat dan aljabar efektif. Makalah-master, neraca falsifikasi, dan daftar utang diperbarui terakhir hari itu.

### 27 Agustus 2026

- **[NASKAH] Ruang-Waktu dari Informasi: Perjalanan Teori Idris** — [dokumen](docs/Teori_Idris_Narasi_Populer.md)  
  *Langkah:* Menyusun narasi populer tentang uji, falsifikasi, dan krisis fondasi ruang-waktu Teori Idris  
  *Diuji:* Batas Tsirelson, relasi Jacobson, tanda-metrik sebagai nilai-eigen, dan apakah pertumbuhan graf generik memenuhi empat syarat ruang-waktu  
  *Hasil:* 28.640 graf: tak satu pun melampaui 2√2, eksak; R²=0,999999; signature (1,3) 99,3%; 26 lolos, 21 difalsifikasi; mesin lama lulus 1/4, konstruksi baru 4/4 syarat geometri  

### 8 September 2026

- **[NASKAH] Teori Idris — Rangkuman Lengkap untuk Review Ahli** — [dokumen](docs/Teori_Idris_Rangkuman_Review.md)  
  *Langkah:* Merangkum status seluruh uji Teori Idris (PSI/SIG) untuk review ahli  
  *Diuji:* Postulat Supremasi Informasi dan Graf Informasi Spektral — empat pilar P1–P4 serta turunannya  
  *Hasil:* Neraca kolom-status: 26 LOLOS, 21 DIFALSIFIKASI, 9 AKTIF-BERISIKO, 11 BELUM-DIUJI (+1 sebagian-diuji); hasil campuran lintas sektor kuantum, termodinamika, signature, dan materi  
  *Catatan kemudian:* dokumen ini memakai Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 atau relasi n_s = 5 − d_s. Keduanya dinyatakan tidak didukung pada 27 Oktober 2026, karena limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹) — lihat [Koreksi](#koreksi).  
  *Rujukan:* figur [AUDIT_review.png](figur/AUDIT_review.png) · dokumen [PSI-SIG_Tanggapan_KajianReview.md](docs/PSI-SIG_Tanggapan_KajianReview.md)

- **[KAJIAN] Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md** *(tulisan pengguna)* — [dokumen](docs/Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md)  
  *Langkah:* Audit matematis klaim rangkuman Teori Idris: derivasi, pembuktian, dan contoh penyangkal  
  *Diuji:* Apakah empat postulat PSI cukup menurunkan aljabar observabel, kausalitas, dimensi, dan dinamika fisik secara lengkap  
  *Hasil:* Kajian menemukan beberapa klaim benar bersyarat, sebagian lebih kuat dari premis; angka 26 LOLOS dan 21 DIFALSIFIKASI diperlakukan sebagai laporan penulis, bukan reproduksi  
  *Rujukan:* dokumen [Teori_Idris_Rangkuman_Review.md](docs/Teori_Idris_Rangkuman_Review.md)

- **[CAMPURAN] Tanggapan atas Kajian Review: sebelas temuan diterima, dua obstruksi baru terbukti, satu klaim saya dicabut** — [dokumen](docs/PSI-SIG_Tanggapan_KajianReview.md)  
  *Langkah:* Memverifikasi ulang temuan kajian, menjalankan uji numerik mandiri atas pemangkasan, cover, dan perluasan-domain HC-M  
  *Diuji:* Mekanisme pemangkasan sebagai penyebab defisit d_MM, dan lokalitas HC-M di bawah perluasan domain  
  *Hasil:* Pemangkasan menaikkan d̂_MM (3,97→5,18), membatalkan mekanisme diusulkan; cover ground-truth hilang 80,9% di bawah cap; sumber defisit 3,44 tetap tak-terdiagnosis; HC-M dinyatakan gugur pada limit domain yang benar  
  *Rujukan:* figur [AUDIT_review.png](figur/AUDIT_review.png) · data [AUDIT_pruning.json](data/AUDIT_pruning.json), [AUDIT_verifikasi.json](data/AUDIT_verifikasi.json), [AUDIT_struktural.json](data/AUDIT_struktural.json) · dokumen [Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md](docs/Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md), [PSI-SIG_Analisis_MakalahImajiner.md](docs/PSI-SIG_Analisis_MakalahImajiner.md)

### 9 September 2026

- **[RANCANGAN] Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md** *(tulisan pengguna)* — [dokumen](docs/Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md)  
  *Langkah:* Usulan arah penelitian pengguna (8 September 2026): geometri efektif didefinisikan lewat respons yang dapat diakses pengamat pada sebagian graf.  
  *Rujukan:* dokumen [Teori_Idris_Rangkuman_Review.md](docs/Teori_Idris_Rangkuman_Review.md)

- **[KAJIAN] Dosir penilaian: usulan arah-baru (respons pengamat, aljabar efektif, kausalitas)** — [dokumen](docs/PSI-SIG_Dosir_ArahBaru_ResponsAljabar.md)  
  *Langkah:* Memverifikasi ulang enam klaim usulan arah-baru dan menilai kerangka pengamatnya  
  *Diuji:* Enam klaim usulan arah-baru: respons pengamat, aljabar efektif M2(C), stabilitas tipe aljabar, batas komutator, hukum thinning interval  
  *Hasil:* Enam klaim (V1–V6) terkonfirmasi; ruang skew invarian K6 dan C8 berdimensi 0; obstruksi ekuivarians jadi fakta struktural; kriteria komutan dinilai paling berharga  
  *Rujukan:* figur [ARAH_verifikasi.png](figur/ARAH_verifikasi.png) · data [ARAH_verif1.json](data/ARAH_verif1.json) · dokumen [Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md](docs/Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md)

<a name="fase-9"></a>
## Fase 9 — Tinjauan menyeluruh dan uji ulang

*27 Oktober 2026 – 1 November 2026*

Pengguna mengirim dua makalah — *Norma Idrisy dan Interferensi Idrisy* dan *Sintesis Terpadu Makalah I–IV* — yang dinilai lewat uji ulang. Tinjauan menyeluruh 27 Oktober menghitung ulang estimator secara eksak dan menyatakan 𝔻 = 0,035 artefak ekstrapolasi. Uji KMR1 (1 November) menemukan bahwa kemiringan panah waktu diingat, tetapi bukan sebagai angka yang universal. Piagam X-Propulsion gugur pada saringan syarat perlunya (31 Oktober).

### 27 Oktober 2026

- Pengguna mengirim makalah *Norma Idrisy dan Interferensi Idrisy* dan *Teori Idris: Sintesis Terpadu Makalah I–IV*. — [Makalah_Norma_Interferensi_Idrisy.pdf](makalah/Makalah_Norma_Interferensi_Idrisy.pdf) · [Teori_Idris_Sintesis_Terpadu.pdf](makalah/Teori_Idris_Sintesis_Terpadu.pdf)

- **[KAJIAN] Penilaian makalah "Norma Idrisy dan Interferensi Idrisy"** — [dokumen](docs/PSI-SIG_Penilaian_MakalahNormaInterferensi.md)  
  *Langkah:* Menilai ulang tiga teorema Level-2 dan verifikasi mandiri makalah Idrisy  
  *Diuji:* Kebenaran Teorema 2, 3, dan 4 serta status Teorema 4 sebagai prediksi berisiko  
  *Hasil:* Ketiga teorema Level-2 tegak eksak: Teorema 2 galat maksimum 5,4×10⁻¹⁵ pada 240 percobaan; Teorema 4 galat maksimum 4,3×10⁻¹⁴ pada 65 titik; namun Teorema 4 diturunkan ke uji-konsistensi SU(1,1).  
  *Rujukan:* figur [IDRISY_penilaian.png](figur/IDRISY_penilaian.png) · kode [verifikasi_idrisy.py](kode/verifikasi_idrisy.py) · data [IDRISY_verif.json](data/IDRISY_verif.json) · dokumen [Makalah_Norma_Interferensi_Idrisy.pdf](makalah/Makalah_Norma_Interferensi_Idrisy.pdf)

- **[LOLOS] KP1_bukti.md** — [dokumen](docs/KP1_bukti.md)  
  *Langkah:* Membuktikan simetri dan kepositifan Norma Idrisy serta karakterisasi eksak &lt;N>=0  
  *Diuji:* Norma Idrisy g_v simetrik dan positif-definit pada orbit Sp, dan &lt;N>=0 setara W di Stab(J_v)  
  *Hasil:* g_0 = -Omega^2 = I > 0; g = S^{-T}S^{-1} positif-definit; &lt;N>_W = (1/8)||C_W||_I^2 = 0 <=> [J_v,W]=0 <=> W di U(n), bukan W=I  

- **[CAMPURAN] KP1 — Satu temuan struktural, satu prediksi saya yang gugur, dan DUA pencabutan: premis uji ini sendiri keliru membaca §8 makalah** — [dokumen](docs/PSI-SIG_KP1_KelengkunganPlaket.md)  
  *Langkah:* Menguji positif-definit, non-Stokes, orde-aditivitas, dan objek-pengganti pada konstruksi kisi plaket  
  *Diuji:* KP1-a positif-definit; KP1-b non-Stokes; KP1-c orde-aditivitas (lereng 2±0,5); KP1-d objek-pengganti aditif  
  *Hasil:* KP1-a: teorema, tak ada celah; KP1-b terpicu 12/12; KP1-c gugur, lereng 0,11 bukan 2±0,5; KP1-d berhasil, lereng 1,03, Spearman ρ=1,000  
  *Rujukan:* figur [KP1_vonis.png](figur/KP1_vonis.png) · data [prereg_KP1.json](data/prereg_KP1.json), [KP1_hasil.json](data/KP1_hasil.json) · dokumen [KP1_bukti.md](docs/KP1_bukti.md)

- **[NASKAH] Tinjauan Teori Idris — capaian, hambatan, falsifikasi, dan kontribusi (10 Juli – 27 Oktober 2026)** — [dokumen](docs/Teori_Idris_Tinjauan_Menyeluruh.md)  
  *Langkah:* Meninjau seluruh program PSI-SIG dari Juli-Oktober 2026, menghitung neraca falsifikasi  
  *Diuji:* Apakah jembatan kuantitatif dari postulat Teori Idris ke observasi bertahan di bawah protokol beku pra-registrasi  
  *Hasil:* Neraca 70 entri: 26 lolos, 23 difalsifikasi, 9 aktif-berisiko, 11 belum-diuji, 1 sebagian; D=0,035 bukan sifat penggaris-4D, limitnya tepat 4; A8 gugur pada 7,9σ  
  *Rujukan:* figur [TINJAUAN_ringkas.png](figur/TINJAUAN_ringkas.png) · data [neraca_sejarah.json](data/neraca_sejarah.json), [TINJ_D_eksak.json](data/TINJ_D_eksak.json), [prereg_TINJ_D.json](data/prereg_TINJ_D.json)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* kode [dinamika_J.py](kode/dinamika_J.py), [idrisy_numerik.py](kode/idrisy_numerik.py), [isotropi.py](kode/isotropi.py), [kecepatan.py](kode/kecepatan.py), [planck.py](kode/planck.py), [psi_jembatan.py](kode/psi_jembatan.py), [uji_hiperbolik.py](kode/uji_hiperbolik.py), [uji_siegel.py](kode/uji_siegel.py), [waktu_idrisy.py](kode/waktu_idrisy.py)

### 28 Oktober 2026

- **[KAJIAN] Penilaian makalah *Teori Idris: Sintesis Terpadu Makalah I–IV* — uji-jatuh dan kelayakan jahit** — [dokumen](docs/PSI-SIG_Penilaian_MakalahSintesis.md)  
  *Langkah:* Menilai makalah sintesis Teori Idris melalui uji-jatuh dan kelayakan penjahitan  
  *Diuji:* Delapan klaim makalah sintesis (Teorema 4, regulasi-diri, Transisi, kaskade, Ambang, entropi, panah waktu, universalitas c) dan kelayakan penjahitan dengan kerangka  
  *Hasil:* Inti analitik benar; tiga angka harus diganti, dua klaim terpasang oleh konstruksi atau protokol, satu klaim lolos uji berisiko; penjahitan mungkin hanya sebagai sektor materi bersyarat  
  *Rujukan:* figur [SINT_ujijatuh.png](figur/SINT_ujijatuh.png) · kode [uji_hiperbolik.py](kode/uji_hiperbolik.py), [psi_jembatan.py](kode/psi_jembatan.py), [uji_siegel.py](kode/uji_siegel.py), [kecepatan.py](kode/kecepatan.py), [idrisy_numerik.py](kode/idrisy_numerik.py) · data [prereg_SINT.json](data/prereg_SINT.json), [prereg_SINT_T6.json](data/prereg_SINT_T6.json), [SINT_ujijatuh_data.json](data/SINT_ujijatuh_data.json), [prereg_SINT_T5c.json](data/prereg_SINT_T5c.json), [prereg_SINT_T5b.json](data/prereg_SINT_T5b.json)

- **[NASKAH] Usulan kontribusi makalah Sintesis ke postulat Teori Idris** — [dokumen](docs/PSI-SIG_Usulan_Postulat_dari_Sintesis.md)  
  *Langkah:* Memetakan tujuh postulat Sintesis (S1–S7) ke pilar master; mengusulkan P1′ dan P5  
  *Diuji:* Apakah S1–S7 cocok dengan pilar master P1–P4 tanpa postulat baru; apakah panah waktu diturunkan dari hukum  
  *Hasil:* S1 mengubah P1 jadi P1′; S6 dipecah: τ ke P2, panah ke P5, entropi keluar (gugur); S2/S3 turun; T6 kembali hingga 10⁻¹³–10⁻¹²; T3 turun pada 12–13 dari 23 interval  
  *Rujukan:* kode [planck.py](kode/planck.py), [t5b.py](kode/t5b.py) · data [kunci_postulat_revisi_makalah.json](data/kunci_postulat_revisi_makalah.json) · dokumen [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [KMR0_benih_K6.json](data/KMR0_benih_K6.json) · kode [build_dosir_sint.py](kode/build_dosir_sint.py), [build_fig_sint.py](kode/build_fig_sint.py), [t5c.py](kode/t5c.py), [t6.py](kode/t6.py)

### 31 Oktober 2026

- **[KAJIAN] KMR1 — bukti manual (ditulis SEBELUM komputasi pada substrat apa pun)** — [dokumen](docs/KMR1_bukti.md)  
  *Langkah:* Membuktikan simetri spektral dan respons linear order-ε, lalu menganalisis krosover dua skala dan heuristik pengenceran  
  *Diuji:* Apakah statistik spektrum dan invarian Jarlskog J melupakan nilai ε saat graf G_N tumbuh (N besar)  
  *Hasil:* Lema a dan b terbukti elementer; lema c bersyarat: statistik spektrum melupakan ε hanya bila p > 1/4; J tak melupakan pada keluarga ekspansi; heuristik D memprediksi |J|/ε menurun dengan N, belum teruji  

- **[GUGUR] PIAGAM PROYEK — X-Propulsion** — [dokumen](docs/piagam_X-Propulsion.md)  
  *Langkah:* Menghitung percepatan minimum dan α yang dibutuhkan kelas B untuk rendezvous Bumi-Mars T≤3 tahun  
  *Diuji:* Apakah kelas B (foton onboard/radiator terarah) dapat memenuhi syarat percepatan minimum untuk misi Bumi→Mars dalam T≤3 tahun  
  *Hasil:* Saringan syarat perlu: pada T=3 tahun a_min=0,0597 mm/s², α perlu foton=1,791e+04 W/kg; dengan α=1000 W/kg (murah hati) kekurangan tetap 18× — GUGUR-F3  
  *Rujukan:* data [saringan_fase0_X-Propulsion.csv](data/saringan_fase0_X-Propulsion.csv) · dokumen [naskah_x_propulsion.md](docs/naskah_x_propulsion.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [plan_x-propulsion-evaluasi-propulsi-tanpa-pro_4c1bd9d4.json](data/plan_x-propulsion-evaluasi-propulsi-tanpa-pro_4c1bd9d4.json), [prereg_KMR1.json](data/prereg_KMR1.json)

### 1 November 2026

- **[CAMPURAN] KMR1 — Apakah kemiringan diingat? Spektrum membacanya di jendela yang bergeser; $J$ menyimpannya bersama struktur lokasi generasi** — [dokumen](docs/PSI-SIG_KMR1_MemoriKemiringan.md)  
  *Langkah:* Menguji apakah spektrum dan J mengingat kemiringan ε di tiga keluarga substrat  
  *Diuji:* P-a: spektrum melupakan ε; P-b: J mengingat ε; lema c1: lomba dua skala; prediksi P-c, P-d, P-e  
  *Hasil:* ⟨r⟩ INGAT di ketiga keluarga, kun γ_r=-0,49 (P-a gugur); J TAK-TERPUTUSKAN pada kun γ_J=0,08 (P-b tidak terpenuhi); lema c1 gugur (1 dari 3); P-c lulus rasio 1,000; P-d gugur, f_fase tetap 0,222; P-e lulus 10/10  
  *Rujukan:* figur [KMR1_vonis.png](figur/KMR1_vonis.png) · data [KMR1_tambahan.json](data/KMR1_tambahan.json), [KMR1_mentah.json](data/KMR1_mentah.json), [KMR1_hasil.json](data/KMR1_hasil.json), [cek_urutan_eigsh.json](data/cek_urutan_eigsh.json), [KMR0_benih_K6.json](data/KMR0_benih_K6.json), [prereg_KMR1.json](data/prereg_KMR1.json) · dokumen [KMR1_bukti.md](docs/KMR1_bukti.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [cek_setara_padat.json](data/cek_setara_padat.json) · kode [analisis_kmr1.py](kode/analisis_kmr1.py), [analisis_tambahan.py](kode/analisis_tambahan.py), [build_dosir_kmr1.py](kode/build_dosir_kmr1.py), [cek_urutan_eigsh.py](kode/cek_urutan_eigsh.py), [fig_kmr1.py](kode/fig_kmr1.py), [run_kmr1.py](kode/run_kmr1.py), [selesai_kun_padat.py](kode/selesai_kun_padat.py)

<a name="fase-10"></a>
## Fase 10 — Audit, hasil negatif, dan arsitektur baru

*2 November 2026 – 2 Desember 2026*

Pengguna menyatakan skeptis terhadap arah riset, dan neraca diaudit dari kolom status setiap versinya. Hasilnya menjadi naskah hasil-negatif (3 November), dan lampiran rujukan matematis Grinberg dinilai pada hari yang sama. Pada 19 November pengguna mengirim makalah PSI v1.0 yang menurunkan tiga dimensi ruang tanpa memasangnya; rantai derivasinya diverifikasi, arsitektur dua panah dirumuskan, dan uji KJ1 menggugurkan pembawa difusif sebagai panah waktu. Repositori publik diterbitkan 26 November dengan lisensi GPL-3.0. Sebuah telaah ilmiah atas repositori, dikirim pengguna, diverifikasi pada 27 November; pada 2 Desember tiga langkah rekomendasinya dikerjakan: register status klaim, neraca v37 dengan kolom kronologi, dan ramalan pelanggaran Lorentz kristal K₄ sebagai entri D13.

### 2 November 2026

- Pengguna menyatakan skeptis terhadap arah riset. Neraca diaudit dari kolom status ke-35 versinya (v2–v36): ke-26 entri lolos pertama kali lolos 19–27 Juli, sebelum pra-registrasi pertama; sesudahnya sembilan entri baru (B14–B22) semuanya difalsifikasi, dan tak ada entri lolos baru. — [audit_neraca.png](figur/audit_neraca.png) · [audit_series.json](data/audit_series.json)

### 3 November 2026

- **[RANCANGAN] Arah baru pasca-stagnasi: tiga rute yang tidak memasang jawabannya** — [dokumen](docs/PSI-SIG_ArahBaru_PascaStagnasi.md)  
  *Langkah:* Menyusun tiga rute pasca-stagnasi dan menghitung eksponen perpotongan jalan acak di §2  
  *Hasil:* Audit neraca: 26 entri lolos semuanya tercatat sebelum pra-registrasi pertama. §2 menghitung eksak eksponen lokal 1,50/1,00/0,50/0,08/0,00 untuk d=1..5. Uji dinamis Rute 1 belum dijalankan.  
  *Rujukan:* figur [perpotongan_marginal.png](figur/perpotongan_marginal.png), [audit_neraca.png](figur/audit_neraca.png) · data [perpotongan_Zd.json](data/perpotongan_Zd.json)

- **[NASKAH] Pitfalls in claiming emergent four-dimensionality from finite graphs: an exact finite-size law, a no-go for static selection, and five falsified claims** — [dokumen](docs/Naskah_HasilNegatif_DimensiEmergen.md)  
  *Langkah:* Menurunkan hukum galat eksak estimator dimensi spektral dan menguji konstruksi emergent-4D  
  *Diuji:* Apakah pengukuran dimensi spektral pada grafik berhingga membuktikan dimensi empat muncul secara emergent, bukan disisipkan  
  *Hasil:* ds=4,677 di L=12; fit tiga-parameter memberi d∞=4,560±0,103, melampaui nilai sejati 0,560; hukum eksak (ds−4)L²→C=2π²⟨1/c⟩ terverifikasi; empat konstruksi dan uji no-go gugur  
  *Rujukan:* figur [fss_trap.png](figur/fss_trap.png), [audit_neraca.png](figur/audit_neraca.png) · data [fss_hiperkubik.json](data/fss_hiperkubik.json)

- **[KAJIAN] Lampiran — Rujukan Matematis per Postulat** *(tulisan pengguna)* — [dokumen](docs/Lampiran%20%E2%80%94%20Rujukan%20Matematis%20per%20Postulat.md)  
  *Langkah:* Memetakan sembilan rujukan Grinberg ke postulat Teori Idris dengan tingkat dukungan dan batasannya  
  *Hasil:* Sembilan rujukan dipetakan: R1, R2, R3, R5 berkekuatan Formal; R4, R6, R7, R8 Struktural; R9 Motivasi; tujuh kebutuhan tambahan tidak dimuat buku Grinberg  

- **[KAJIAN] Dosir penilaian: Lampiran Rujukan Matematis per Postulat (Grinberg 2025)** — [dokumen](docs/PSI-SIG_Dosir_LampiranGrinberg.md)  
  *Langkah:* Menilai lampiran rujukan matematis per postulat; menguji R4 hiperkubus dan mengoreksi R9  
  *Diuji:* Apakah hiperkubus Qn terbaca sebagai dimensi n lewat estimator dimensi-panas yang sama dipakai pada torus  
  *Hasil:* R4 gugur: langit-langit 0,557n, tiada plateau, terbaca 0,215n dalam jendela; R9 dikoreksi (βc≈0,70); R8 masih rancangan, belum dijalankan  
  *Rujukan:* figur [hiperkubus_uji.png](figur/hiperkubus_uji.png) · dokumen [Lampiran — Rujukan Matematis per Postulat.md](docs/Lampiran%20%E2%80%94%20Rujukan%20Matematis%20per%20Postulat.md)

- *Berkas lain bertanggal sama yang tidak dirujuk dokumen di atas:* data [hiperkubus_uji.json](data/hiperkubus_uji.json) · kode [build_naskah_negatif.py](kode/build_naskah_negatif.py)

### 19 November 2026

- Pengguna mengirim makalah arah baru *Postulat Supremasi Informasi dan kemunculan geometri tiga dimensi serta jam relasional pada graf* (v1.0). — [Teori_Idris_Postulat_Supremasi_Informasi.pdf](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf)

- **[KAJIAN] Dosir penilaian: makalah "Postulat Supremasi Informasi dan kemunculan geometri tiga dimensi serta jam relasional pada graf" (v1.0, 19 November 2026)** — [dokumen](docs/PSI-SIG_Dosir_MakalahPSI_v1.md)  
  *Langkah:* Memverifikasi ulang Proposisi 1 dan Tabel Uji 3, menilai tujuh kriteria §8 makalah PSI  
  *Diuji:* Keunikan K4 sebagai bibit minimum dan derivasi dimensi ruang 3 tanpa target dimensi dipasang di aturan  
  *Hasil:* Proposisi 1 terkonfirmasi eksak (0,0,0,1,86 untuk n=1..5); Tabel Uji 3 tereproduksi dalam 4×10⁻⁴; lema β₁≥3 terbukti; enam dari tujuh kriteria §8 terpenuhi  
  *Rujukan:* figur [verifikasi_makalah_psi.png](figur/verifikasi_makalah_psi.png) · data [uji_makalah_seleksi.json](data/uji_makalah_seleksi.json)

- **[GUGUR] Arsitektur dua-panah dan vonis KJ1: panah ruang berteorema, panah waktu gugur pada pembawa difusif** — [dokumen](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md)  
  *Langkah:* Menguji urutan terinduksi graf jejak pejalan-acak sebagai kandidat panah waktu kausal  
  *Diuji:* Urutan lahir dari pembawa pejalan-acak memisahkan titik dan membentuk urutan kausal manifold-like  
  *Hasil:* Sebaran tiga estimator dimensi 1,80–2,65 dan melebar dengan n (ambang beku >1,0 = bukan manifold-like) → GUGUR; kriteria kembar-penuh lulus (0,00–0,05%), tetapi syarat HKM harfiah gagal pada 23,7–25,8% (masa-lalu) dan 18,9–19,1% (masa-depan) elemen.  
  *Rujukan:* figur [KJ1_vonis.png](figur/KJ1_vonis.png) · data [KJ1_kalibrasi.json](data/KJ1_kalibrasi.json), [prereg_KJ1.json](data/prereg_KJ1.json), [KJ1_hasil.json](data/KJ1_hasil.json)

### 26 November 2026

- Repositori publik github.com/Syamsuddin/Teori-Idris-I diterbitkan (komit 949cf01, 801 berkas). Pustaka pihak ketiga, dokumen pribadi, dan data mentah .npz tidak disertakan. Lisensi GPL-3.0 ditambahkan (komit 689d908), lalu garis waktu ini. — [README.md](README.md) · [LICENSE](LICENSE)

### 27 November 2026

- Telaah ilmiah atas repositori (komit 9b3612a), dikirim pengguna, diverifikasi angka demi angka. Satu koreksi: limit penggaris torus-4D yang tertulis adalah 4 − 4,95×10⁻⁹, bukan tepat 4; kelebihan terkoreksi (d_s − 4 + δ_u)L² mendatar di 91,587, sesuai prediksi 2π²⟨1/c⟩. Vonis A8 tidak berubah. Skrip pembangkit datanya ditambahkan 2 Desember. — [torus_koreksi.json](data/torus_koreksi.json) · [torus_koreksi.py](kode/torus_koreksi.py)

### 2 Desember 2026

- Neraca v37 dijahit: A8 difalsifikasi, A7 dan A28 dicabut (status baru DICABUT), dan lima entri baru masuk, yaitu B23 (KJ1), B24 dan C9 (KMR1), B25 (panah waktu makalah Sintesis), serta D13. Kolom Kronologi baru menandai setiap entri sebelum atau sesudah pra-registrasi pertama: ke-24 entri lolos semuanya sebelum, dan ke-14 entri sesudahnya terdiri dari 12 difalsifikasi, 1 aktif-berisiko, dan 1 belum diuji. Infografis README kini dicacah dari kolom status yang sama. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · [build_readme_assets.py](kode/build_readme_assets.py)

- Register status klaim satu halaman ditulis dan ditautkan pertama dari README. Setiap klaim utama digolongkan sebagai teorema, bersyarat pada PSI V, numerik internal, dibandingkan dengan data, atau gugur. — [STATUS_KLAIM.md](STATUS_KLAIM.md)

- **[RANCANGAN] D13 — Ramalan pelanggaran Lorentz dari simpul spin-1 kristal $K_4$ bebas** — [dokumen](docs/PSI-SIG_LIV_K4_Ramalan.md)  
  *Langkah:* Menurunkan hukum sudut eksak koreksi dispersi orde dua di simpul spin-1 kristal K₄ bebas, lalu membekukan aturan gugurnya sebagai entri D13  
  *Diuji:* Bila foton adalah eksitasi simpul spin-1 dengan sisi graf ℓ, koreksi orde pertamanya murni birefringen dengan pola sudut S₂(n̂) = Σ n_i²n_j²  
  *Hasil:* Hukum c(n̂) = S₂(n̂)/8 eksak pada 4.000 arah (residu 3×10⁻¹⁶); tujuh kontrol lulus. Polarimetri GRB 160623A (|η| < 5,8×10⁻¹⁶, 95%) menuntut ℓ ≤ 2,5×10⁻¹⁵ ℓ_P pada arah terburuk, dan dua sumber berarah umum memberi ℓ_maks = (0,66–2,8)×10⁻¹⁴ ℓ_P. Ramalan agen untuk dua sumber bertahan. Entri ini belum dapat gagal sebelum ℓ diturunkan.  
  *Rujukan:* figur [LIV_K4.png](figur/LIV_K4.png) · kode [liv_k4.py](kode/liv_k4.py), [fig_liv_k4.py](kode/fig_liv_k4.py) · data [prereg_LIV_K4.json](data/prereg_LIV_K4.json), [LIV_K4_hasil.json](data/LIV_K4_hasil.json)

<a name="fase-11"></a>
## Fase 11 — Bibit K₄, kristal, dan proses D2

*10 Desember 2026 – 20 Desember 2026*

Pekerjaan pindah dari Claude Science ke Project claude.ai. Titik berangkatnya diganti: dimensi tidak lagi dicari langsung, melainkan lewat lapisan perantara teori penutup graf. Bibit K₄ (PSI III–IV) dan penutup abelian maksimalnya, kristal K₄ (PSI V), menjadi tulang punggung. Jalan Grover di atas kristal diperiksa (Uji J1), sektor siklus dekagon memberi foton tanpa birefringen (L1–L1c), dan satu proses Hodge–Dirac berbobot realisasi standar (PSI VI′-M) memberi satu kerucut cahaya, versi waktu diskretnya (D2-diskret), dan Teorema 3+1 bersyarat. Sesudah itu program masuk ke isi energi rendah: vakum Dirac–Kähler, kopling materi–foton, massa, vakum kopling kuat Néel, dinding domain, batas kerapatan energi, foton tautan kuantum, dan Driston sebagai sel pembawa satu bit. Neraca naik dari v38 ke v48. Berkas pra-registrasi Desember diimpor dari Project pada 19 Desember 2026; sha256 setiap berkas dicocokkan dengan hash yang tercatat di dokumennya, tetapi kode, data hasil, dan figur fase ini belum tersedia di repositori (lihat CHANGELOG).

### 10 Desember 2026

- **[NASKAH] PSI-0 dan kiralitas graf lengkap — bukti umum dan rumusan postulat** — [dokumen](docs/PSI-0_Kiralitas_Graf_Lengkap.md)  
  *Langkah:* Membuktikan bahwa determinan aksi permutasi pada H₁ adalah sgn(π)ⁿ, lalu menurunkan syarat kiralitas kristal graf lengkap  
  *Hasil:* Kristal penutup abelian maksimal Kₙ kiral tepat bila n genap; dicek numerik untuk K₄–K₈. Kiralitas menyingkirkan K₃.

- **[RANCANGAN] Usulan revisi postulat — PSI v1.1** — [dokumen](docs/PSI_v1.1_Usulan_Revisi_Postulat.md)  
  *Langkah:* Mengoreksi status K₄ (Proposisi 1 dari PSI III–IV, bukan postulat) dan menambah Proposisi 2–4 serta PSI VI′ bersyarat  
  *Hasil:* Prinsip bibit dinamai "informasi minimal". PSI V tetap postulat. Kemudian ditambah PSI VI′-M (Prinsip Satu Metrik).

- **[NASKAH] Rangkuman sesi 10 Desember 2026 — arah baru Teori Idris I** — [dokumen](docs/Rangkuman_Sesi_2026-12-10.md)  
  *Langkah:* Menguji penutup nilpoten, memori lokal (prereg ae273e29), keunikan bibit (prereg d04f993f), dan jalan kuantum H-RW v1–v2  
  *Hasil:* Dengan ketiga arus K₄ dipertahankan, dimensi melompat dari 3 ke 5, jadi dimensi 4 mustahil di jalur grup. H-RW v1 gugur (d = 3,678); v2 sebagian (z = 1,006, d = 3,805, rasio front 1,018).

- **[KAJIAN] Teori terdekat dengan Teori Idris: telaah dari sudut rekayasa balik** — [dokumen](docs/Telaah_Teori_Terdekat.md)  
  *Langkah:* Memetakan kerabat terdekat (QCA D'Ariano–Perinotti, quantum graphity, model Wolfram, himpunan kausal, string-net)  
  *Hasil:* Kiralitas kristal K₄ dan menu dimensi Bass–Guivarc'h sudah dikenal; yang mungkin baru hanya tafsiran fisisnya.

- **[KAJIAN] Telaah graf pengetahuan Teori Idris I — diagnosis stagnasi dan usulan arah** — [dokumen](docs/Telaah_Graf_Arah_Program_2026-12-10.md)  
  *Langkah:* Membaca graf 884 simpul untuk sebaran uji berisiko dan kebergantungan pada fondasi gugur  
  *Hasil:* Ke-18 entri sesudah pra-registrasi pertama jatuh di lima area dan tak satu pun lolos; klaster hijau belum pernah diserang. Diusulkan satu rantai kerja dan pembekuan enam jalur lama.

### 13 Desember 2026

- **[KAJIAN] Rekayasa balik dari Unifisika: teori mapan sebagai keluaran utang Teori Idris** — [dokumen](docs/Telaah_ReverseEngineering_Unifisika_2026-12-13.md)  
  *Langkah:* Mencari pasangan teori target–utang yang memberi titik gugur baru; membaca makalah QCA D'Ariano–Perinotti  
  *Hasil:* Lima jalur lolos saringan (QCA, Hořava–Lifshitz, quantum graphity, Model 331, himpunan kausal). Klaim awal soal birefringen QCA tersalip sesudah makalah asli dibaca.

- **[CAMPURAN] Uji J1 pada kristal K₄: graf Cayley, jalan skalar, dan dispersi jalan Grover** — [dokumen](docs/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md)  
  *Langkah:* Menguji kristal K₄ sebagai graf Cayley, jalan skalar uniter di atasnya, dan dispersi jalan Grover (prereg 2ba8f3ae)  
  *Diuji:* Apakah jalan Grover kristal K₄ tereduksi ke automaton Weyl D'Ariano di energi rendah  
  *Hasil:* Graf Cayley (lolos); jalan skalar tetangga-terdekat trivial (Lema 5, keluarga tertutup); dispersi genap (Lema 6), kerucut isotrop v = 1/√6 ber-Chern 0, trio spin-1 ber-Chern (−2, 0, +2). Klausa suku ganjil terpicu oleh lantai numerik.

### 15 Desember 2026

- **[KAJIAN] Analisis jalur graf pengetahuan Teori Idris I** — [dokumen](docs/Analisis_Jalur_Teori_Idris_2026-12-15.md)  
  *Langkah:* Membangun ulang graf (2.869 simpul, 8.525 relasi) dengan status dari dokumen master dan menghitung jalur postulat → observabel  
  *Hasil:* K_skew simpul paling sentral; tujuh klaim hidup bergantung pada 𝔻 yang gugur; 68 dari 90 observabel tanpa jalur dari postulat.

- **[RANCANGAN] Arah baru pengembangan Teori Idris I sesudah analisis graf** — [dokumen](docs/Arah_Baru_Teori_Idris_2026-12-15.md)  
  *Langkah:* Membaca silang gugus graf yang tak bersambung dan menyusun lima arah  
  *Hasil:* D13 dan konjektur spin-1 memakai simpul pita yang sama untuk dua peran; roda-C₃ adalah subdivisi K₄; jalan Grover simetris balik-waktu sedangkan sektor K_skew menuntut sebaliknya.

### 17 Desember 2026

- **[KAJIAN] Rekayasa balik dari Unifisika, putaran kedua** — [dokumen](docs/Telaah_ReverseEngineering_Unifisika_Putaran2_2026-12-17.md)  
  *Langkah:* Menulis PSI V sebagai 2-sel dekagon (Lema 8), membangun kompleks sel 4:6:6:4 (Lema 9), dan membaca pita datar jalan Grover (Lema 10)  
  *Hasil:* Lima lintasan L1–L5; orientasi dari bipartisi adalah gauge murni (Lema 7); model Kitaev pada kisi hiperoktagon memberi logam Majorana (literatur).

- **[KAJIAN] Telaah menyeluruh Teori Idris I per 17 Desember 2026** — [dokumen](docs/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md)  
  *Langkah:* Menelaah keadaan program dan menguji prinsip girth maksimum sebagai pengganti PSI V (prereg 06dc4ce5)  
  *Hasil:* Penutup nilpoten langkah-2 dari K₄ bergirth 20 dan bertumbuh polinomial berderajat 9, jadi prinsip girth maksimum gugur (Lema 12). Dokumen master dinilai tidak selaras dengan neraca.  
  *Rujukan:* data [prereg_girth_nilpoten2_K4.json](data/prereg_girth_nilpoten2_K4.json)

- **[LOLOS] Uji L1–L3: foton-siklus tanpa birefringen** — [dokumen](docs/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md)  
  *Langkah:* Menghitung nilai singular d₁(q) kompleks [10³] dan membangun kompleks dual (prereg 104d9bea)  
  *Diuji:* Kedua helisitas foton-siklus berimpit karena kompleks dual adalah cermin kristal  
  *Hasil:* Selisih cabang ≤ 3,8×10⁻¹⁴; Chern trio (2, 0, −2) untuk X dan (−2, 0, 2) untuk X*. Komponen j = 4 hukum D13 tak mungkin berasal dari medan gauge.  
  *Rujukan:* data [prereg_L1_fotonSiklus_2026-12-17.json](data/prereg_L1_fotonSiklus_2026-12-17.json), [L1_hasil.json](data/L1_hasil.json)

- **[LOLOS] Uji L1b: anisotropi dispersi foton-siklus** — [dokumen](docs/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md)  
  *Langkah:* Mengukur koreksi orde (qℓ)² di 300 arah Kartesius (prereg 125caa6a)  
  *Hasil:* α(n̂) = −13/80 + K₄/24; foton subluminal dengan E_QG,2 = 1,70–1,85 E_P di bawah ℓ = ℓ_P, lolos tanpa daya gugur.  
  *Rujukan:* data [prereg_L1b_anisotropiFoton_2026-12-17.json](data/prereg_L1b_anisotropiFoton_2026-12-17.json), [L1b_hasil.json](data/L1b_hasil.json)

- **[LOLOS] Uji L1c: bukti eksak degenerasi foton-siklus dan uji pemisah anisotropi** — [dokumen](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md)  
  *Langkah:* Membuktikan identitas tr(H)² = 4e₂(H) dan menguji kesamaan a₄ pada kisi intan (prereg 7596799b)  
  *Hasil:* Lema 13 kini teorema; dispersi foton adalah fonon BCC dua tetangga. Kesamaan a₄ juga muncul di intan, jadi konjektur C-a4 turun menjadi sifat generik.  
  *Rujukan:* data [prereg_L1c_bukti_pemisah_a4_2026-12-17.json](data/prereg_L1c_bukti_pemisah_a4_2026-12-17.json), [U4_intan.json](data/U4_intan.json)

- **[KAJIAN] Telaah Unifisika untuk keputusan aturan gerak sektor siklus (D1–D3)** — [dokumen](docs/Telaah_Unifisika_AturanGerak_D_2026-12-17.md)  
  *Langkah:* Menimbang proses terpisah (D1), satu proses Hodge–Dirac (D2), dan foton komposit (D4)  
  *Hasil:* D4 versi kerucut skalar tertutup; direkomendasikan D2 dengan D4 sebagai pesaing.

- **[LOLOS] Uji D2: satu kerucut cahaya sama dengan satu metrik** — [dokumen](docs/PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md)  
  *Langkah:* Membandingkan bobot kombinatorik (B1) dan bintang Hodge realisasi standar (B3) pada operator Hodge–Dirac (prereg 663f9418)  
  *Diuji:* Laju IR foton dan skalar sama di bawah B3  
  *Hasil:* |A_f|² = 8 tepat; bobot (1, 4, 1/4) memenuhi w₀w₂/w₁² = 1/64; kedua laju 1 dengan selisih 9,7×10⁻⁸. B1 memberi rasio laju 4 dan gugur sebagai prinsip.  
  *Rujukan:* data [prereg_D2_satuKerucut_2026-12-17.json](data/prereg_D2_satuKerucut_2026-12-17.json), [D2_hasil.json](data/D2_hasil.json)

- **[LOLOS] Uji D2-diskret: jalan Szegedy berbobot Hodge** — [dokumen](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md)  
  *Langkah:* Membangun uniter lokal pada 84 bendera per sel dengan κ tunggal dari kestokastikan (Lema 19; prereg 65e62002)  
  *Hasil:* Satu kerucut bertahan di waktu diskret: semua sektor berlaju 2κ = 0,3171614 (selisih 9,7×10⁻⁸). Vonis "gagal sebagian" pada R6 dikoreksi sore hari sebagai galat konvensi K₄ dalam analisis; uji lolos penuh.  
  *Rujukan:* data [prereg_D2diskret_SzegedyHodge_2026-12-17.json](data/prereg_D2diskret_SzegedyHodge_2026-12-17.json), [D2diskret_R1R4.json](data/D2diskret_R1R4.json), [D2diskret_R6.json](data/D2diskret_R6.json)

- **[SEBAGIAN] Uji H-RW v3: intan kausal di ruang nyata untuk proses D2-diskret** — [dokumen](docs/PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md)  
  *Langkah:* Melepas gelombang dari satu simpul dan mengukur z, dimensi intan, dan rasio front (prereg 0292e680)  
  *Hasil:* z = 1,003; d = 3,868 (masuk jendela lolos untuk pertama kali); rasio front 1,076 di atas ambang 1,05.  
  *Rujukan:* data [prereg_HRW_v3_D2diskret_2026-12-17.json](data/prereg_HRW_v3_D2diskret_2026-12-17.json), [HRW_v3_hasil.json](data/HRW_v3_hasil.json)

- **[SEBAGIAN] Uji H-RW v4: kotak besar untuk proses D2-diskret** — [dokumen](docs/PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md)  
  *Langkah:* Mengulang v3 pada L = 150, T = 330, float32 terkalibrasi (prereg 61a20a5d)  
  *Hasil:* d = 3,955 dan naik; z = 0,9996; rasio front turun sampai 1,055, masih di atas 1,05. Laju grup terbesar sama dengan laju IR 2κ, jadi kerucut terluar bulat.  
  *Rujukan:* kode [hrw_d2_f32.py](kode/kristal_k4/hrw_d2_f32.py) · data [prereg_HRW_v4_D2_kotakBesar_2026-12-17.json](data/prereg_HRW_v4_D2_kotakBesar_2026-12-17.json), [HRW_v4_hasil.json](data/HRW_v4_hasil.json)

- **[LOLOS] Teorema 3+1: ruang-waktu tiga ruang dan satu waktu sebagai keluaran postulat PSI** — [dokumen](docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md)  
  *Langkah:* Membuktikan dimensi ruang = β₁(K₄) = 3, waktu = satu proses, simbol bertanda (1, 3), dan dimensi intan 1 + 3 lewat limit lemah (prereg af428335)  
  *Hasil:* Uji jatuh buta lolos: Hessian fase tak pernah nol (0 dari 14.355), bobot pita datar 4,9×10⁻³¹. Teorema bersyarat pada PSI V, VI′, VI′-M; tidak dihitung sebagai entri lolos neraca.  
  *Rujukan:* data [prereg_Teorema31_ujiJatuh_2026-12-17.json](data/prereg_Teorema31_ujiJatuh_2026-12-17.json), [Teorema31_ujiJatuh.json](data/Teorema31_ujiJatuh.json)

- **[LOLOS] Kamus Planck: arti h dalam proses D2-diskret** — [dokumen](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md)  
  *Langkah:* Menurunkan kamus satuan (Lema 21), relasi arcsin (Lema 22), dan skala energi bawaan (prereg a47bf2f4)  
  *Hasil:* cτ/ℓ = 2√2κ = 0,4485; energi trio 3,06 ħc/ℓ; batas LHAASO memberi ℓ ≤ 3×10⁷ ℓ_P, sehingga trio tidak dapat dibaca langsung sebagai fermion yang dikenal.  
  *Rujukan:* data [prereg_KamusPlanck_D2_2026-12-17.json](data/prereg_KamusPlanck_D2_2026-12-17.json), [KamusPlanck_hasil.json](data/KamusPlanck_hasil.json)

- **[SEBAGIAN] Uji entropi keterjeratan vakum: mengunci ℓ/ℓ_P pada kristal K₄** — [dokumen](docs/PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md)  
  *Langkah:* Menghitung entropi keterjeratan vakum Dirac–Kähler menembus bidang datar (prereg 612a8985)  
  *Hasil:* Hukum luas tepat; η = 0,250–0,311 pada lima potongan, sehingga ℓ/ℓ_P = 1,00–1,11 bersyarat pada V1 dan V2. Isotropi gagal sebagian, jadi hasilnya rentang.  
  *Rujukan:* kode [entropi_vakum.py](kode/kristal_k4/entropi_vakum.py) · data [prereg_EntropiVakum_K4_2026-12-17.json](data/prereg_EntropiVakum_K4_2026-12-17.json), [EntropiVakum_hasil.json](data/EntropiVakum_hasil.json)

- **[LOLOS] Uji isi energi rendah di bawah V1** — [dokumen](docs/PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md)  
  *Langkah:* Mencacah moda tak bermassa di zona Brillouin di bawah aturan isi vakum V1 (prereg d0df003c)  
  *Hasil:* Tepat delapan moda tak bermassa di Γ: dua medan Dirac tak bermassa, tanpa pengganda, kiralitas bersih nol.  
  *Rujukan:* data [prereg_IsiIR_V1_K4_2026-12-17.json](data/prereg_IsiIR_V1_K4_2026-12-17.json), [IsiIR_hasil.json](data/IsiIR_hasil.json)

- **[KAJIAN] Telaah Unifisika: mencari aturan kopling materi ke foton** — [dokumen](docs/Telaah_Unifisika_KoplingMateriFoton_2026-12-17.md)  
  *Langkah:* Memetakan empat keluarga gagasan kopling ke kompleks sel K₄  
  *Hasil:* Usulan aturan K-b: turunan luar kovarian dengan fase foton di tiap sisi.

- **[LOLOS] Uji kopling materi–foton (aturan K-b)** — [dokumen](docs/PSI-SIG_UjiKoplingKb_K4_2026-12-17.md)  
  *Langkah:* Memeriksa kovariansi gauge dan aras Landau di medan magnet lemah (prereg 04a1a164)  
  *Hasil:* Kovarian gauge sampai ketelitian mesin; aras Landau relativistik E²ₙ = 2nB dengan c = 1. Jalur K₄ dengan K-b adalah elektrodinamika dua medan Dirac bermuatan sama, tak kiral.  
  *Rujukan:* data [prereg_KoplingKb_K4_2026-12-17.json](data/prereg_KoplingKb_K4_2026-12-17.json), [KoplingKb_hasil.json](data/KoplingKb_hasil.json)

- **[CAMPURAN] Uji Bocor Kiralitas** — [dokumen](docs/PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md)  
  *Langkah:* Menghitung bagian ganjil-paritas polarisasi vakum untuk dua cara pengisian (prereg 5ee4ecd4, dua adendum)  
  *Hasil:* Paritas umum (Lema 33) melindungi foton di bawah pengisian barisentrik (|h| ≤ 2,1×10⁻¹⁵); pengisian fluks rata bocor sekitar 9,6 orde di atas batas data. Data memilih cara pengisian.  
  *Rujukan:* kode [kiral_lib.py](kode/kristal_k4/kiral_lib.py) · data [prereg_BocorKiralitas_K4_2026-12-17.json](data/prereg_BocorKiralitas_K4_2026-12-17.json), [adendum1_BocorKiralitas_K4_2026-12-17.json](data/adendum1_BocorKiralitas_K4_2026-12-17.json), [adendum2_BocorKiralitas_K4_2026-12-17.json](data/adendum2_BocorKiralitas_K4_2026-12-17.json), [BocorKiralitas_baris.json](data/BocorKiralitas_baris.json), [BocorKiralitas_hasil.json](data/BocorKiralitas_hasil.json)

- **[RANCANGAN] Rancangan Uji Massa** — [dokumen](docs/Rancangan_UjiMassa_K4_2026-12-17.md)  
  *Langkah:* Merumuskan uji bentuk, keunikan, dan sumber massa materi bermuatan  
  *Hasil:* Dibekukan dengan perubahan tercatat sebagai prereg d9486009.  
  *Rujukan:* kode [kiral_lib.py](kode/kristal_k4/kiral_lib.py)

- **[CAMPURAN] Uji Massa: bentuk, keunikan, dan keamanan suku massa materi bermuatan** — [dokumen](docs/PSI-SIG_UjiMassa_K4_2026-12-17.md)  
  *Langkah:* Mencari suku massa yang lolos simetri dan memeriksa bocor kiralitas serta penyaringan muatan (prereg d9486009, adendum 8bfd48b6)  
  *Hasil:* Massa nol terkunci di teori sekarang; suku massa invarian rotasi hanya keluarga aS + bN dengan semua medan bermassa sama. Massa menuntut bahan baru, dan isinya dua fermion kembar.  
  *Rujukan:* kode [massa_lib.py](kode/kristal_k4/massa_lib.py) · data [prereg_UjiMassa_K4_2026-12-17.json](data/prereg_UjiMassa_K4_2026-12-17.json), [adendum1_UjiMassa_K4_2026-12-17.json](data/adendum1_UjiMassa_K4_2026-12-17.json), [UjiMassa_baris.json](data/UjiMassa_baris.json), [UjiMassa_hasil.json](data/UjiMassa_hasil.json)

- **[RANCANGAN] Daftar Periksa Pra-Registrasi** — [dokumen](docs/Daftar_Periksa_PraRegistrasi_2026-12-17.md)  
  *Langkah:* Menyusun daftar periksa sesudah tujuh kesalahan rumusan dalam dua uji  
  *Hasil:* Berlaku untuk setiap pra-registrasi sesudah 17 Desember 2026.

- **[KAJIAN] Rekayasa balik dari Unifisika, putaran ketiga** — [dokumen](docs/Telaah_ReverseEngineering_Unifisika_Putaran3_2026-12-17.md)  
  *Langkah:* Mencari teori dikenal yang menjadi keluaran utang massa sesudah Uji Massa  
  *Hasil:* Lintasan terkuat: elektrodinamika kisi berfermion staggered, tempat massa lahir spontan pada kopling kuat.

- **[RANCANGAN] Rancangan Uji Vakum Kopling Kuat** — [dokumen](docs/Rancangan_UjiKoplingKuat_K4_2026-12-17.md)  
  *Langkah:* Merumuskan uji elektrostatika orde nol dan empat lema tangan (Lema 44 dan seterusnya)  
  *Hasil:* Dibekukan sebagai prereg KoplingKuat tahap 1–2.

### 18 Desember 2026

- **[CAMPURAN] Uji Kopling Kuat: vakum memecah simetri sendiri, tetapi massanya bukan massa Dirac murni** — [dokumen](docs/PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md)  
  *Langkah:* Mencari pengisian separuh orbital dengan energi listrik terendah pada tiga varian (prereg tahap 1, v2, v3, tahap 2)  
  *Hasil:* Vakum Néel minimum global tunggal di ketiga varian. Massa spontan orde nol bukan mS murni.  
  *Rujukan:* kode [kuat_lib.py](kode/kristal_k4/kuat_lib.py) · data [prereg_KoplingKuat_K4_tahap1_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1_2026-12-18.json), [prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v2_2026-12-18.json), [prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap1v3_2026-12-18.json), [prereg_KoplingKuat_K4_tahap2_2026-12-18.json](data/prereg_KoplingKuat_K4_tahap2_2026-12-18.json), [KoplingKuat_K4_I.json](data/KoplingKuat_K4_I.json), [KoplingKuat_K4_II.json](data/KoplingKuat_K4_II.json), [KoplingKuat_K4_P3.json](data/KoplingKuat_K4_P3.json), [KoplingKuat_gerbang_v3.json](data/KoplingKuat_gerbang_v3.json), [KoplingKuat_gerbang_v2.json](data/KoplingKuat_gerbang_v2.json)

### 19 Desember 2026

- **[KAJIAN] Telaah: arah Teori Idris dari Physical Principles of Quantum Information (Passarelli)** — [dokumen](docs/Telaah_Passarelli_InformasiKuantum_2026-12-19.md)  
  *Langkah:* Menilai catatan kuliah informasi kuantum sebagai sumber alat dan kriteria  
  *Hasil:* Tidak ada teori target; yang dipakai hanya alat.

- **[CAMPURAN] Uji Dinding Domain: dua vakum Néel dihubungkan simetri eksak** — [dokumen](docs/PSI-SIG_UjiDindingDomain_K4_2026-12-19.md)  
  *Langkah:* Memeriksa simetri yang menghubungkan ±Néel dan menghitung tegangan dinding (prereg tahap 1 v1–v4, tahap 2)  
  *Hasil:* Konjugasi muatan C dan paritas umum memetakan +Néel ke −Néel (Lema 47–49); pemecahnya sekelas dengan massa tegas yang sudah ditutup (dilema, Akibat 50). Dinding netral bertegangan skala kisi.  
  *Rujukan:* figur [ilustrasi_UjiDindingDomain_K4.png](figur/ilustrasi_UjiDindingDomain_K4.png) · kode [wall_lib.py](kode/kristal_k4/wall_lib.py) · data [prereg_DindingDomain_K4_tahap1_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1_2026-12-19.json), [prereg_DindingDomain_K4_tahap1v2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v2_2026-12-19.json), [prereg_DindingDomain_K4_tahap1v3_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v3_2026-12-19.json), [prereg_DindingDomain_K4_tahap1v4_2026-12-19.json](data/prereg_DindingDomain_K4_tahap1v4_2026-12-19.json), [prereg_DindingDomain_K4_tahap2_2026-12-19.json](data/prereg_DindingDomain_K4_tahap2_2026-12-19.json), [DindingDomain_K4_hasil.json](data/DindingDomain_K4_hasil.json), [DindingDomain_gerbang_v4.json](data/DindingDomain_gerbang_v4.json), [DindingDomain_gerbang.json](data/DindingDomain_gerbang.json), [DindingDomain_gerbang_v3.json](data/DindingDomain_gerbang_v3.json)

- **[CAMPURAN] Uji η kopling kuat: panjang sisi graf turun di bawah panjang Planck** — [dokumen](docs/PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md)  
  *Langkah:* Menghitung koefisien hukum luas di sekitar vakum Néel lewat teori gangguan (prereg tahap 1, v2, tahap 2)  
  *Hasil:* η(x) = κx² ln(1/x²) (Lema 51); di tepi wilayah sah η = 0,053–0,100, sehingga ℓ/ℓ_P = 0,46–0,63. Nilai C12 tidak tercapai di rezim yang memberi massa.  
  *Rujukan:* data [prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1_2026-12-19.json), [prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap1v2_2026-12-19.json), [prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json](data/prereg_EtaKoplingKuat_K4_tahap2_2026-12-19.json), [EtaKoplingKuat_K4_hasil.json](data/EtaKoplingKuat_K4_hasil.json), [EtaKoplingKuat_gerbang.json](data/EtaKoplingKuat_gerbang.json)

- **[RANCANGAN] Rancangan Uji Satu Domain** — [dokumen](docs/Rancangan_UjiSatuDomain_K4_2026-12-19.md)  
  *Langkah:* Merumuskan PSI-Angkat (alam semesta mulai sebagai salinan satu sel bibit) sebagai jalan keluar dinding domain  
  *Hasil:* Dibekukan sebagai prereg SatuDomain tahap 1–2.

- **[SEBAGIAN] Uji Satu Domain: angkatan informasi minimal bertahan hanya di kopling sangat kuat** — [dokumen](docs/PSI-SIG_UjiSatuDomain_K4_2026-12-19.md)  
  *Langkah:* Mengukur suhu leleh tata Néel dan membandingkannya dengan kelebihan energi keadaan angkatan (prereg tahap 1, tahap 2 v1–v2)  
  *Hasil:* Tata Néel meleleh pada T 30–90 kali di bawah celah loncat; satu domain bertahan hanya pada kopling sangat kuat, tempat ℓ/ℓ_P ≤ 0,27–0,35. Ketegangan dengan C12 menajam.  
  *Rujukan:* kode [sd/ising.c](kode/kristal_k4/sd/ising.c), [sd/kmc.c](kode/kristal_k4/sd/kmc.c) · data [prereg_SatuDomain_K4_tahap1_2026-12-19.json](data/prereg_SatuDomain_K4_tahap1_2026-12-19.json), [prereg_SatuDomain_K4_tahap2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2_2026-12-19.json), [prereg_SatuDomain_K4_tahap2v2_2026-12-19.json](data/prereg_SatuDomain_K4_tahap2v2_2026-12-19.json), [SatuDomain_K4_hasil.json](data/SatuDomain_K4_hasil.json)

- **[LOLOS] Uji Front Lieb–Robinson: tepi gelombang D2 bulat dalam 2%** — [dokumen](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md)  
  *Langkah:* Mengganti estimator sebaran massa dengan front-ε pada simulasi L = 150, T = 300 (prereg tahap 1, v2, tahap 2)  
  *Hasil:* Front-ε isotrop dalam 2% dan terus membulat; rasio 1,055 lama milik sebaran massa. Vonis memakai T = 250 (tidak buta).  
  *Rujukan:* figur [front_LR_D2.png](figur/front_LR_D2.png) · kode [hrw_d2_f32.py](kode/kristal_k4/hrw_d2_f32.py), [lr/lr_front.py](kode/kristal_k4/lr/lr_front.py) · data [prereg_FrontLR_D2_tahap1_2026-12-19.json](data/prereg_FrontLR_D2_tahap1_2026-12-19.json), [prereg_FrontLR_D2_tahap1v2_2026-12-19.json](data/prereg_FrontLR_D2_tahap1v2_2026-12-19.json), [prereg_FrontLR_D2_tahap2_2026-12-19.json](data/prereg_FrontLR_D2_tahap2_2026-12-19.json), [FrontLR_D2_hasil.json](data/FrontLR_D2_hasil.json)

- **[KAJIAN] Telaah reverse engineering: era Planck dan awal alam semesta** — [dokumen](docs/Telaah_ReverseEngineering_EraPlanck_2026-12-19.md)  
  *Langkah:* Mencari arah Teori Idris yang tersambung ke kosmologi skala Planck (R1–R3)  
  *Hasil:* Tiga arah uji: batas kerapatan energi, pantulan, spektrum primordial.

- **[CAMPURAN] Uji R1: batas kerapatan energi dari lingkaran energi proses D2** — [dokumen](docs/PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md)  
  *Langkah:* Menurunkan batas energi satu-partikel dan kerapatan energi per sektor (prereg tahap 1, tahap 2)  
  *Hasil:* Sektor fermion terbatas, ρ_max = 2,5–3,9 ρ_P; sektor foton Kogut–Susskind tak terbatas karena okupasinya tak terbatas.  
  *Rujukan:* data [prereg_R1_RhoMax_tahap1_2026-12-19.json](data/prereg_R1_RhoMax_tahap1_2026-12-19.json), [prereg_R1_RhoMax_tahap2_2026-12-19.json](data/prereg_R1_RhoMax_tahap2_2026-12-19.json), [R1_RhoMax_hasil.json](data/R1_RhoMax_hasil.json)

- **[RANCANGAN] Rancangan uji R3 + R2: spektrum fluktuasi primordial dari proses D2** — [dokumen](docs/Rancangan_UjiR3R2_SpektrumPrimordial_2026-12-19.md)  
  *Langkah:* Membekukan mekanisme dan sasaran sebelum menghitung n_s atau r  
  *Hasil:* Tahap A dijalankan sebagai Uji R3A.

- **[LOLOS] Uji foton tautan kuantum pada kristal K₄** — [dokumen](docs/PSI-SIG_UjiFotonTautan_K4_2026-12-19.md)  
  *Langkah:* Mengganti medan listrik bulat tak terbatas dengan tautan kuantum spin-½ (prereg tahap 1, v2, tahap 2)  
  *Hasil:* Ruang Gauss-sah sama dengan penutupan dimer rapat jaring srs (Lema 64); energi foton per volume terbatas (Lema 65); fase Coulomb 3D dengan p = 1,022, isotrop sampai 1,7%.  
  *Rujukan:* kode [ql/build.py](kode/kristal_k4/ql/build.py), [ql/worm.c](kode/kristal_k4/ql/worm.c) · data [prereg_FotonTautan_K4_tahap1_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1_2026-12-19.json), [prereg_FotonTautan_K4_tahap1v2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap1v2_2026-12-19.json), [prereg_FotonTautan_K4_tahap2_2026-12-19.json](data/prereg_FotonTautan_K4_tahap2_2026-12-19.json), [FotonTautan_K4_hasil.json](data/FotonTautan_K4_hasil.json)

- **[GUGUR] Uji simetri C dan P pada waktu diskret D2** — [dokumen](docs/PSI-SIG_UjiCP_D2_2026-12-19.md)  
  *Langkah:* Memeriksa apakah waktu diskret memecah kesetaraan ±Néel (prereg tahap 1, v2, tahap 2)  
  *Hasil:* Hamiltonian efektif tetap kiral (Lema 69) dan Θ = PK simetri eksak (Lema 68), jadi Z₂ ±Néel eksak juga di waktu diskret. Jalan keluar 4 tertutup.  
  *Rujukan:* kode [cp/cp_lib.py](kode/kristal_k4/cp/cp_lib.py) · data [prereg_CP_D2_tahap1_2026-12-19.json](data/prereg_CP_D2_tahap1_2026-12-19.json), [prereg_CP_D2_tahap1v2_2026-12-19.json](data/prereg_CP_D2_tahap1v2_2026-12-19.json), [prereg_CP_D2_tahap2_2026-12-19.json](data/prereg_CP_D2_tahap2_2026-12-19.json), [CP_D2_hasil.json](data/CP_D2_hasil.json)

- **[GUGUR] Uji muatan latar foton tautan kuantum** — [dokumen](docs/PSI-SIG_UjiLatarFoton_K4_2026-12-19.md)  
  *Langkah:* Memasang tautan kuantum pada 84 ikatan graf orbital dengan muatan latar setengah-ganjil (prereg tahap 1, tahap 2)  
  *Hasil:* Latar menata sektor sisi–muka tetapi merusak tata Néel; P1 gugur di ketiga varian, jadi latar seragam tidak memilih satu tanda Néel.  
  *Rujukan:* data [prereg_LatarFoton_K4_tahap1_2026-12-19.json](data/prereg_LatarFoton_K4_tahap1_2026-12-19.json), [prereg_LatarFoton_K4_tahap2_2026-12-19.json](data/prereg_LatarFoton_K4_tahap2_2026-12-19.json), [LatarFoton_K4_hasil.json](data/LatarFoton_K4_hasil.json), [gerbang_LatarFoton.json](data/gerbang_LatarFoton.json)

- **[KAJIAN] Telaah usulan Pak Syams: satu entitas dasar, dan kesetaraan informasi–energi** — [dokumen](docs/Telaah_Usulan_InformasiEnergi_2026-12-19.md)  
  *Langkah:* Menelaah usulan entitas dasar tunggal dan kaitan informasi dengan energi  
  *Hasil:* Rata-rata waktu isi tiap sel menuju ½ (Lema 75); bahan untuk definisi Driston dan uji relaksasi.  
  *Rujukan:* data [cek_deskriptif_InformasiEnergi.json](data/cek_deskriptif_InformasiEnergi.json)

- **[NASKAH] Driston: entitas dasar Teori Idris I (definisi jalur K₄)** — [dokumen](docs/Definisi_Driston_K4_2026-12-19.md)  
  *Langkah:* Mendefinisikan Driston sebagai satu sel kompleks kristal K₄ pembawa satu bit  
  *Hasil:* Empat jenis, 20 Driston per sel satuan; ruang, waktu, energi, dan partikel dibaca dari hubungan dan proses atas Driston.  
  *Rujukan:* figur [ilustrasi_Driston.png](figur/ilustrasi_Driston.png)

- **[SEBAGIAN] Uji Relaksasi Driston** — [dokumen](docs/PSI-SIG_UjiRelaksasiDriston_2026-12-19.md)  
  *Langkah:* Mengukur apakah isi Driston menuju ½ detak demi detak (prereg tahap 1, tahap 2)  
  *Hasil:* Bit awal larut, tetapi ekornya meluruh dengan pangkat sekitar 1, bukan 3/2 seperti ramalan generik.  
  *Rujukan:* figur [relaksasi_Driston.png](figur/relaksasi_Driston.png) · kode [relaks/relaks_lib.py](kode/kristal_k4/relaks/relaks_lib.py), [relaks/run_relaks.py](kode/kristal_k4/relaks/run_relaks.py) · data [prereg_RelaksasiDriston_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston_tahap1_2026-12-19.json), [prereg_RelaksasiDriston_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston_tahap2_2026-12-19.json), [RelaksasiDriston_delta.csv](data/RelaksasiDriston_delta.csv), [RelaksasiDriston_hasil.json](data/RelaksasiDriston_hasil.json)

- **[CAMPURAN] Uji Ulang Relaksasi Driston: pemisahan sektor, waktu panjang, dan daftar nada** — [dokumen](docs/PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md)  
  *Langkah:* Memecah relaksasi per sektor (Lema 77) dan menghitung sampai 400 detak pada kisi 256³ (prereg tahap 1, tahap 2, adendum)  
  *Hasil:* Ramalan "peralihan" gugur untuk sektor skalar (pangkat 1,03); penyebabnya nilai eigen ±1 yang bertahan pada empat keluarga bidang (Lema 78). Sektor foton sebagian.  
  *Rujukan:* figur [nada_Driston.png](figur/nada_Driston.png) · kode [relaks/cepat_lib.py](kode/kristal_k4/relaks/cepat_lib.py), [relaks/run_hist.py](kode/kristal_k4/relaks/run_hist.py), [relaks/run_hist_acak.py](kode/kristal_k4/relaks/run_hist_acak.py) · data [prereg_RelaksasiDriston2_tahap1_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap1_2026-12-19.json), [prereg_RelaksasiDriston2_tahap2_2026-12-19.json](data/prereg_RelaksasiDriston2_tahap2_2026-12-19.json), [adendum1_RelaksasiDriston2_2026-12-19.json](data/adendum1_RelaksasiDriston2_2026-12-19.json), [RelaksasiDriston2_delta.csv](data/RelaksasiDriston2_delta.csv), [RelaksasiDriston2_hasil.json](data/RelaksasiDriston2_hasil.json), [RelaksasiDriston2_lema78.json](data/RelaksasiDriston2_lema78.json), [gerbang_RelaksasiDriston2.json](data/gerbang_RelaksasiDriston2.json)

- **[GUGUR] Uji R3 tahap A: dapatkah dispersi D2 saja memberi spektrum primordial hampir datar?** — [dokumen](docs/PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md)  
  *Langkah:* Menghitung dimensi spektral UV dan kemiringan spektrum vakum dari dispersi D2 (prereg tahap 1, tahap 2)  
  *Hasil:* Dimensi spektral ruang D2 menuju 0 di UV (Lema 80); n_s − 1 tidak pernah turun di bawah 2 di 303 arah (Lema 81). Keluarga "spektrum hampir datar dari dispersi D2 tanpa pemuaian" tertutup; ramalan Claude bahwa ia gagal lolos.  
  *Rujukan:* figur [R3A_kemiringan_spektrum.png](figur/R3A_kemiringan_spektrum.png) · kode [primordial/prim_lib.py](kode/kristal_k4/primordial/prim_lib.py) · data [prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json), [prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json](data/prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json), [R3A_hasil.json](data/R3A_hasil.json), [gerbang_R3A.json](data/gerbang_R3A.json)

- **[RANCANGAN] Rumusan postulat kunci Teori Idris I** — [dokumen](docs/Rumusan_Postulat_Kunci_2026-12-19.md)  
  *Langkah:* Menuliskan postulat yang berdiri dengan titik gugurnya, lalu merumuskan dua postulat yang belum ada: aturan pemuaian dan asal massa  
  *Hasil:* Angkatan tidak meregangkan gelombang (Lema 82), jadi PSI-Angkat saja memberi alam yang tidak memuai. Dua paket postulat yang konsisten disusun untuk dipilih.

- Neraca v48, register status klaim v48, Daftar Utang konsolidasi ke-31, dan makalah-master versi 82 dijahit di Project, lalu diimpor ke repositori bersama papan skor mekanis `kode/papan_skor_neraca_gen.py`. — [PSI-SIG_Daftar_Falsifikasi.md](docs/PSI-SIG_Daftar_Falsifikasi.md) · [STATUS_KLAIM.md](STATUS_KLAIM.md) · [PSI-SIG_Daftar_Utang_ToE.md](docs/PSI-SIG_Daftar_Utang_ToE.md) · [Teori_Idris_Makalah.md](docs/Teori_Idris_Makalah.md) · [papan_skor_neraca_gen.py](kode/papan_skor_neraca_gen.py)

### 20 Desember 2026

- **[NASKAH] Arsip kode, data hasil, figur, dan rekaman run fase Desember 2026** — [dokumen](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md)  
  *Langkah:* Menyalin pustaka kode dan berkas antara dari lingkungan kerja ke `kode/kristal_k4/`, berkas hasil ke `data/`, figur ke `figur/`, dan rekaman run (log dan buku catatan 203 sel tanpa gambar) ke `kode/kristal_k4/`; menautkan tiap berkas ke dokumen yang menyebutnya  
  *Hasil:* 44 berkas hasil, 7 figur, 18 berkas kode, dan rekaman run masuk repositori. Hash `cepat_lib.py` dan `prim_lib.py` cocok dengan yang dikutip dokumen ujinya. Batas: kode memakai path lingkungan kerja dan belum diuji dari klon bersih; data mentah besar (`*.npz`, `*.bin`) tidak ikut; papan skor dihitung dari ekstrak kolom status yang diperbarui tangan.  
  *Rujukan:* figur [papan_skor_neraca.png](figur/papan_skor_neraca.png) · kode [kristal_k4](kode/kristal_k4), [papan_skor_neraca_gen.py](kode/papan_skor_neraca_gen.py)

- Peta akses untuk agen AI ditulis di akar repositori: cara mengakses, urutan baca, peta pertanyaan ke berkas, dan ringkasan aturan yang mengikat. Aturan lengkap tetap di `CLAUDE.md`. — [AGENTS.md](AGENTS.md)

### 21 Desember 2026

- **[CAMPURAN] Uji RV: replikasi mandiri ulasan eksternal *Idris ToE* (skor proyektif, relaksasi foton empat nada, lokalitas pemuaian)** — [dokumen](docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md)  
  *Langkah:* Menghitung ulang tiga usulan ulasan dengan kode baru di bawah pra-registrasi dua tahap (tahap 2 tidak buta): optimasi skor η pada enam graf, titik kritis pita foton, identitas polinomial operator koneksi, dan kuadratur oktan relaksasi F_g(t) di empat jendela waktu  
  *Hasil:* Skor η lolos: K₄ = 1/8, roda W₄ = 3/32, tak ada pesaing di atas batasnya (A44). Pangkat selubung relaksasi foton 1,515 (rasio terukur/ramalan 0,988), sehingga bacaan t⁻¹ D20 gugur; bentuk gelombang empat nada berselisih 6,0–6,5 % di tiga jendela, di atas ambang 6 % (D24 sebagian). Kriteria P5 tahap 1 cacat karena mengabaikan layangan 1036 langkah. Lema lokalitas pemuaian dari ulasan dicatat tanpa pemeriksaan ulang.  
  *Rujukan:* figur [papan_skor_neraca_v52.png](figur/papan_skor_neraca_v52.png) · kode [uji_rv_relaksasi.py](kode/uji_rv_relaksasi.py), [neraca_v52_kolom.md](kode/kristal_k4/neraca_v52_kolom.md) · data [prereg_UjiRV_ReplikasiUlasan_2026-12-21.json](data/prereg_UjiRV_ReplikasiUlasan_2026-12-21.json), [prereg_UjiRV_tahap2_TidakButa_2026-12-21.json](data/prereg_UjiRV_tahap2_TidakButa_2026-12-21.json), [hasil_UjiRV_2026-12-21.json](data/hasil_UjiRV_2026-12-21.json)

- Makalah-master diperbarui ke isi Project 21 Desember 2026 (§4.63–§4.65, tag teori v3.2.0–v3.4.0). Neraca v52, register, Daftar Utang konsolidasi ke-35, log versi, dan dokumen 20–21 Desember (Uji R1 diskriminasi kanal, Uji D22, rumusan postulat v3/v4) masih di Project dan belum diimpor; neraca di repositori tetap v48. — [Teori_Idris_Makalah.md](docs/Teori_Idris_Makalah.md)

<a name="neraca"></a>
## Neraca falsifikasi per entri

Tabel ini memuat ke-75 entri Daftar Falsifikasi pada versi v37 (2 Desember 2026); entri yang masuk sesudah v37 dan perubahan status sampai v48 (19 Desember 2026) tercatat di [Daftar Falsifikasi](docs/PSI-SIG_Daftar_Falsifikasi.md) dan belum dicacah ke tabel ini, dengan tanggal entri pertama tercatat dan setiap perubahan statusnya. Status dibaca dari penanda awal kolom status, bukan dari kolom kriteria gagal. Versi v1 memakai format status lain dan tidak dicacah, sehingga entri tertua tercatat mulai v2 (19 Juli 2026). Status DICABUT, baru di v37, berarti klaim ditarik karena masukannya gugur atau targetnya terpasang, tanpa vonis data. Temuan yang dijahit di v37 diringkas di bagian berikut.

| entri | klaim | status di versi terakhir | tercatat pertama | perubahan status |
|---|---|---|---|---|
| A1 | Batas-Bell $S\le2\sqrt2$ (Tsirelson) | LOLOS | 19 Juli 2026 | — |
| A2 | Dispersi-GRB linear-Planck | LOLOS | 19 Juli 2026 | — |
| A3 | $V^2+D^2=1$ (dualisme gelombang-partikel) | LOLOS | 19 Juli 2026 | — |
| A4 | Jacobson $\delta U=T\delta S$ | LOLOS | 19 Juli 2026 | — |
| A5 | $c$-universal (Lieb–Robinson) | LOLOS | 19 Juli 2026 | — |
| A6 | Dispersi mode-Dirac linear+isotropik IR | LOLOS | 19 Juli 2026 | — |
| A7 | Energi-gelap $w=-1+\mathbb{D}/3$ | DICABUT | 19 Juli 2026 | LOLOS (19 Juli 2026) → DICABUT (2 Desember 2026) |
| A8 | $\mathbb{D}$ dua-saksi (langit↔substrat) | DIFALSIFIKASI | 19 Juli 2026 | LOLOS (19 Juli 2026) → DIFALSIFIKASI (2 Desember 2026) |
| A9 | Struktur-gauge Model Standar (holonomi) | LOLOS | 19 Juli 2026 | — |
| A10 | Heisenberg $\Delta X\Delta P\to\hbar/2$ (IR) dari $[X,P]{=}i\hbar(I{-}L_{\rm sym})$ | LOLOS | 23 Juli 2026 | — |
| A11 | Struktur-δ kanonik-4D $[X_\mu,P_\nu]{=}i\hbar\delta_{\mu\nu}(I{-}L_\mu)$ (ruang-waktu ortogonal) | LOLOS | 23 Juli 2026 | — |
| A12 | Bariogenesis: necessity tiga syarat-Sakharov | LOLOS | 25 Juli 2026 | — |
| A13 | Formula-Koide $Q{=}\tfrac23$ dari struktur-$Z_3$ 3-lubang | LOLOS | 26 Juli 2026 | — |
| A14 | Keajaiban-$\sqrt2$ Koide = equipartisi-info | LOLOS | 26 Juli 2026 | — |
| A15 | Fase-antar-generasi $2\pi/3$ = holonomi-$C_3$ topologis | LOLOS | 26 Juli 2026 | — |
| A16 | Eksistensi-CP dari panah-waktu: $J{=}0$ eksak iff $g{=}0$ | LOLOS | 26 Juli 2026 | — |
| A17 | Cacah-fermion 16/generasi dari harmonik-DK torus-4 | LOLOS | 26 Juli 2026 | — |
| A18 | Pembatalan-anomali otomatis dari dualitas-Hodge | LOLOS | 26 Juli 2026 | — |
| A19 | Satu-cacat = satu-khiralitas (Jackiw–Rebbi SIG) + $L_{\rm sym}$=Wilson-alami | LOLOS | 26 Juli 2026 | — |
| A20 | Weyl-khiral 4D dari domain-wall (s=kedalaman-cacat) | LOLOS | 26 Juli 2026 | — |
| A21 | khiral-netto dari cacat-tak-setara (mirror-decoupling) | LOLOS | 26 Juli 2026 | — |
| A22 | $\sum Y$ tahan-proyeksi-khiral (uji-jatuh-final) | LOLOS | 26 Juli 2026 | — |
| A23 | 16-mode = spinor-SO(10) → 1-generasi-SM eksak + sin²θ_W=3/8 | LOLOS | 26 Juli 2026 | — |
| A24 | Cacat = keadaan-terikat-spektral (fondasi arc-massa) terderivasi di kun | LOLOS | 27 Juli 2026 | — |
| A25 | No-go: tak-ada fungsional-informasi-STATIK DARI MOMEN-SPEKTRAL-RENDAH, TANPA target-dimensi terpasang, memilih $d{=}4$ | LOLOS | 27 Juli 2026 | — |
| A26 | Aksi Benincasa–Dowker menekan fase-crumpled-KR di-bawah-entropinya | LOLOS | 27 Juli 2026 | — |
| A27 | Aksi-LOKAL $S_{BD}-\gamma_0 r_{AB}^\alpha$ ($\alpha,\gamma_0$ konstan): seleksi-4D size-invariant | DIFALSIFIKASI | 27 Juli 2026 | LOLOS (27 Juli 2026) → AKTIF (27 Juli 2026) → DIFALSIFIKASI (28 Juli 2026) |
| A28 | Aksi-NON-LOKAL (BD-ter-smear-Sorkin + $d_{MM}$-intensif, mesoskala $\epsilon{=}c/N$): seleksi-4D size-invariant + uniter | DICABUT | 29 Juli 2026 | AKTIF (29 Juli 2026) → LOLOS (30 Juli 2026) → AKTIF (30 Juli 2026) → DICABUT (2 Desember 2026) |
| B1 | T3 — aturan-tumbuh "sambung-tetangga-spektral" melahirkan manifold | DIFALSIFIKASI | 19 Juli 2026 | — |
| B2 | T5 — aliran Forman–Ricci konservatif memilih $d=4$ | DIFALSIFIKASI | 19 Juli 2026 | — |
| B3 | T5b — KPM+aliran-non-konservatif memilih $d=4$ | DIFALSIFIKASI | 19 Juli 2026 | — |
| B4 | T6 — aksi-variasional dua-suku memilih $d^\*=4$ tanpa penyetelan | DIFALSIFIKASI | 19 Juli 2026 | — |
| B5 | T6b — menutup penyetelan-T6 dengan enam-fungsional | DIFALSIFIKASI | 19 Juli 2026 | — |
| B6 | T7 — seleksi-dimensi entropik/kombinatorik (Erdős–Rényi) | DIFALSIFIKASI | 19 Juli 2026 | — |
| B7 | Benincasa–Dowker d'Alembertian konvergen pada setting-SIG | DIFALSIFIKASI | 19 Juli 2026 | — |
| B8 | R3k-b — flip-Pachner-4D lokal menekan hub-floor ke $O(1)$ | DIFALSIFIKASI | 19 Juli 2026 | — |
| B9 | Penguncian-Planck $\mu/\kappa$ menurunkan cacah-generasi=3 | DIFALSIFIKASI | 19 Juli 2026 | — |
| B10 | Aksi-$R^2$/Gauss-Bonnet menurunkan cacah-generasi=3 via $b_1$ | DIFALSIFIKASI | 19 Juli 2026 | — |
| B11 | Isolasi satu-spinor-Dirac lokal-chiral dari SIG | DIFALSIFIKASI | 19 Juli 2026 | — |
| B12 | Keadaan-Clifford (cluster/graph-state) native pada $L_{\rm sym}$ | DIFALSIFIKASI | 19 Juli 2026 | — |
| B13 | IR-transit-$d_s\sim4{,}0$ pada L=20 adalah plateau-sejati | DIFALSIFIKASI | 19 Juli 2026 | — |
| B14 | Tiga generasi = jenis-cacat sama pada $R$ berspasi-sama (spasi-sama tunneling) | DIFALSIFIKASI | 30 Juli 2026 | — |
| B15 | Celah-$R$ antar-generasi universal lintas-famili (over-determinasi sejati: 1 integer, 3 observabel) | DIFALSIFIKASI | 30 Juli 2026 | — |
| B16 | H-KASKADE: kaskade-embedding pada aturan-kun teredam sekelas kanal-langsung (konsentrasi $d_s$ = $O(1/N)$) | DIFALSIFIKASI | 31 Juli 2026 | — |
| B17 | H2-literal: delokalisasi penuh elemen-matriks $K_{\rm skew}$ di bulk ($R_{\rm deloc}{=}1$) | DIFALSIFIKASI | 31 Juli 2026 | — |
| B18 | T2b: kun-generatif bebas-kembar-makro (sketsa ukuran-nol jitter-kontinu ⇒ atom $\lambda{=}1$ lenyap) | DIFALSIFIKASI | 31 Juli 2026 | — |
| B19 | spectral_grow (mesin-kun standar) melahirkan manifold-4D | DIFALSIFIKASI | 31 Juli 2026 | — |
| B20 | DAG-urutan-lahir kun adalah causal-set manifold-like (dimensi Myrheim–Meyer sejati) | DIFALSIFIKASI | 31 Juli 2026 | — |
| B21 | Lokalitas HC-M adalah sifat STRUKTURAL (bukan artefak kotak-berhingga) | DIFALSIFIKASI | 8 September 2026 | — |
| B22 | Cutoff-derajat kovarian menekan hub TANPA merusak struktur kausal | DIFALSIFIKASI | 8 September 2026 | — |
| B23 | Urutan-lahir pembawa difusif (graf jejak Uji 7, makalah PSI v1.0) memberi urutan kausal manifold-like — calon panah waktu PSI VI | DIFALSIFIKASI | 2 Desember 2026 | — |
| B24 | Statistik spektrum $H=L_{\rm sym}+i\varepsilon K_n$ melupakan kemiringan $\varepsilon$ (prediksi P-a, KMR1) | DIFALSIFIKASI | 2 Desember 2026 | — |
| B25 | Panah waktu "dari pertumbuhan" (makalah *Sintesis Terpadu Makalah I–IV*, Prediksi 5 dan Postulat 6) adalah sifat dinamika graf yang tumbuh, bukan sekadar asimetri protokol | DIFALSIFIKASI | 2 Desember 2026 | — |
| C1 | Prediksi-CMB $n_s=5-d_s$ (diferensial) | AKTIF | 19 Juli 2026 | — |
| C2 | Gerbang-dinamik $\Delta(N)\to0$ (satu-angka $\mathbb{D}=0{,}035$) | AKTIF | 19 Juli 2026 | — |
| C3 | Cacah-generasi $=3$ dari panah-waktu (rute-Jarlskog) | AKTIF | 19 Juli 2026 | — |
| C4 | $d_s\to4$ intrinsik (Ruang-waktu 4D, pilar-#1) | AKTIF | 19 Juli 2026 | — |
| C5 | Masalah-pengukuran-kuantum ("mengapa satu-hasil-aktual") | AKTIF | 19 Juli 2026 | — |
| C6 | Penyatuan GR–QM penuh (limit-kontinum orde-2) | AKTIF | 19 Juli 2026 | — |
| C7 | Koreksi-normalisasi Burnside pada bobot-ensembel R5 | AKTIF | 19 Juli 2026 | — |
| C8 | Problem-horizon: keseragaman dari benih-tunggal | AKTIF | 25 Juli 2026 | — |
| C9 | $J$ menyimpan kemiringan $\varepsilon$ sebagai angka yang dapat dibaca kembali (prediksi P-b, KMR1) | AKTIF | 2 Desember 2026 | — |
| D1 | Eksponen kelengkungan $a_1/a_0\sim N^{-2/d}$ (tervalidasi $S^2,S^3$, blok-4) | BELUM-DIUJI | 19 Juli 2026 | — |
| D2 | Fluktuasi-kurvatur-gravitasi-kuantum $\sigma(a_1)\propto N_4^{-1/2}$ | BELUM-DIUJI | 19 Juli 2026 | — |
| D3 | Butir-waktu-universal $t_\perp^{\rm ML}=\tfrac{\pi}{2}t_P$ | BELUM-DIUJI | 19 Juli 2026 | — |
| D4 | Cacah-kuantum-materi aditif ($k$-cacat $\to k$-keadaan-terikat) | BELUM-DIUJI | 19 Juli 2026 | — |
| D5 | Menara-momentum-sudut $=$ irrep $B_4$ (degenerasi $1/4/6$) | BELUM-DIUJI | 19 Juli 2026 | — |
| D6 | Statistik-pertukaran terkuantisasi $\{0,\pi\}$ (anyon-mustahil-4D) | BELUM-DIUJI | 19 Juli 2026 | — |
| D7 | Panah-waktu $dE/d\tau\ge0$ (teorema) | BELUM-DIUJI | 19 Juli 2026 | — |
| D8 | Rasio-tensor $r$: tilt $n_t{=}{-}\mathbb{D}$ & $r{=}2/b$ (bukan inflasi) | BELUM-DIUJI | 25 Juli 2026 | — |
| D9 | Garis-tunneling spektrum-massa: $\ln(m/m_P){=}3{,}64{-}1{,}67R$, $R$-moderat ($M$-berat $R{=}14$, $e$ $R{=}33$) | BELUM-DIUJI | 25 Juli 2026 | — |
| D10 | Kuantisasi-massa via indeks-aksi $n$ (tangga $E_n{=}{-}V_0{+}Cn^2$, Bohr–Sommerfeld) — bukan jarak-$R$ | BELUM-DIUJI | 26 Juli 2026 | — |
| D11 | Massa-generasi tertaut CP: K_skew-mati $\to$ 3-lepton DEGENERAT | BELUM-DIUJI | 26 Juli 2026 | — |
| D12 | Aturan-tumbuh-KAUSAL PSI ber-atraktor-4D | SEBAGIAN-DIUJI | 27 Juli 2026 | BELUM-DIUJI (27 Juli 2026) → SEBAGIAN-DIUJI (27 Juli 2026) |
| D13 | Pelanggaran Lorentz dari simpul spin-1 kristal $K_4$ bebas (foton = eksitasi simpul; satu sisi graf sepanjang $\ell$; identifikasi satu-simpul H-LIV-a) | BELUM-DIUJI | 2 Desember 2026 | — |

<a name="koreksi"></a>
## Koreksi dan pembalikan

Daftar ini memuat pembalikan yang tercatat di neraca sendiri dan temuan sesudah neraca v36 (9 September 2026). Neraca v37 (2 Desember 2026) menjahit semuanya; makalah-master, Daftar Utang, dan papan skor belum diperbarui.

- **28 Juli 2026** — A27 (aksi lokal) diturunkan dari lolos (27 Juli) ke difalsifikasi: γ₀ hanyut −28% secara monoton sampai N ≤ 24.000. — [PSI-SIG_UjiAlphaNbesar.md](docs/PSI-SIG_UjiAlphaNbesar.md)
- **30 Juli 2026** — A28 (aksi non-lokal) dicatat lolos lalu diturunkan ke aktif-berisiko pada hari yang sama: asimtot Richardson deret tujuh titik (N = 1.000–32.000) memberi 0,0684, bukan 1/9 (−9,6σ), sehingga syarat-4 dirancang ulang. — [PSI-SIG_SeranganAksiNonLokal.md](docs/PSI-SIG_SeranganAksiNonLokal.md)
- **8 September 2026** — Tanggapan atas kajian review pengguna: sebelas temuan diterima, dua obstruksi baru terbukti, satu klaim dicabut. — [Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md](docs/Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md) · [PSI-SIG_Tanggapan_KajianReview.md](docs/PSI-SIG_Tanggapan_KajianReview.md)
- **27 Oktober 2026** — Limit definisi estimator pada torus-4D adalah 4 (tepatnya 4 − 4,95×10⁻⁹, dikoreksi 27 November); (d_s − 4)L² mendatar di 91,5–91,6 untuk L = 640–4.000. Konsekuensinya: A8 gugur pada kriteria gagalnya sendiri (7,9σ), A7 dan D8 kehilangan masukan, dan relasi n_s = 5 − d_s tak lagi punya titik kerja yang cocok dengan data. Masuk neraca v37: A8 difalsifikasi dan A7 dicabut. Verifikasi 27 November mengoreksi limitnya menjadi 4 − 4,95×10⁻⁹. — [Teori_Idris_Tinjauan_Menyeluruh.md](docs/Teori_Idris_Tinjauan_Menyeluruh.md)
- **28 Oktober 2026** — Panah waktu "dari pertumbuhan" di makalah Sintesis (Prediksi 5, Postulat 6) ternyata tautologis: sistem kembali sampai 10⁻¹² bila pertumbuhan dicerminkan, jadi panahnya adalah asimetri protokol. Masuk neraca v37 sebagai B25. — [PSI-SIG_Penilaian_MakalahSintesis.md](docs/PSI-SIG_Penilaian_MakalahSintesis.md)
- **1 November 2026** — Bunyi G-1b, "tanda J mengikuti orientasi panah waktu", benar di dalam satu realisasi tetapi tidak antar-realisasi. Masuk neraca v37 sebagai B24 (gugur) dan C9 (aktif-berisiko, tak terputuskan). — [PSI-SIG_KMR1_MemoriKemiringan.md](docs/PSI-SIG_KMR1_MemoriKemiringan.md)
- **2 November 2026** — Audit neraca: ke-26 entri lolos pertama kali lolos sebelum pra-registrasi pertama, sesudahnya sembilan entri baru semuanya difalsifikasi, dan dua entri (A27, A28) pernah lolos lalu diturunkan. — [audit_neraca.png](figur/audit_neraca.png) · [audit_series.json](data/audit_series.json)
- **3 November 2026** — Setiap rute "mengapa 4" yang tampak berhasil ternyata memasang dimensi di aksi, koefisien, atau embedding-nya — termasuk A28 lewat koefisien b = (1, −9, 16, −8) dan penalti γ(d_MM − 4)². A28 dicabut di neraca v37 karena alasan ini. — [PSI-SIG_ArahBaru_PascaStagnasi.md](docs/PSI-SIG_ArahBaru_PascaStagnasi.md)
- **3 November 2026** — Kelebihan ukuran-hingga mengikuti (d_s − 4)L² → C = 2π²⟨1/c⟩ = 91,59 untuk jendela program, yaitu konvensi pilihan peneliti, bukan sifat kisi; konvensi jendela lain memberi kelebihan yang berselisih faktor 8,5. Kisi 4D sejati terbaca 4,677 pada L = 12. — [Naskah_HasilNegatif_DimensiEmergen.md](docs/Naskah_HasilNegatif_DimensiEmergen.md) · [fss_trap.png](figur/fss_trap.png)
- **3 November 2026** — Dosir lampiran Grinberg versi 2 membetulkan arah A26 yang terbalik di versi 1 (kolom syarat gagal sempat terbaca sebagai hasil). Hiperkubus Q_n tidak pernah membaca dimensi n: langit-langitnya 0,557n. — [PSI-SIG_Dosir_LampiranGrinberg.md](docs/PSI-SIG_Dosir_LampiranGrinberg.md) · [hiperkubus_uji.png](figur/hiperkubus_uji.png)
- **19 November 2026** — Dalam makalah PSI v1.0, angka 3 ditanggung PSI V (penutup abelian maksimal), bukan PSI III–IV; lantai β₁ ≥ 3 terbukti tanpa memerlukan minimalitas. Urutan-lahir pembawa pejalan-acak bukan urutan kausal manifold (KJ1); masuk neraca v37 sebagai B23. — [PSI-SIG_Dosir_MakalahPSI_v1.md](docs/PSI-SIG_Dosir_MakalahPSI_v1.md) · [PSI-SIG_ArsitekturDuaPanah_KJ1.md](docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md)
- **27 November 2026** — Verifikasi telaah ilmiah: limit penggaris torus-4D yang tertulis adalah 4 − 4,95×10⁻⁹, bukan tepat 4 seperti tertulis pada 27 Oktober. Kelebihan terkoreksi (d_s − 4 + δ_u)L² → 91,587 sesuai prediksi 2π²⟨1/c⟩; vonis A8 tidak berubah. — [torus_koreksi.json](data/torus_koreksi.json)
- **2 Desember 2026** — Rekomendasi pasca-telaah 27 November menulis bahwa kristal K₄ bebas tertolak faktor sekitar 4,7 oleh batas waktu-tempuh LHAASO, sehingga ℓ ≤ 0,21 ℓ_P. Kanalnya keliru: di bawah identifikasi satu-simpul koreksi linearnya murni birefringen, sehingga batas yang mengikat adalah polarisasi, sekitar empat belas orde besaran lebih ketat; arah sumber juga tidak boleh diabaikan. Pra-registrasi D13 salah menyebut penulis *Phys. Rev. D* 109, L081501 (Piran dan Ofengeim, bukan Finke dan Razzaque); angkanya benar. — [PSI-SIG_LIV_K4_Ramalan.md](docs/PSI-SIG_LIV_K4_Ramalan.md)

- **13 Desember 2026** — Klaim telaah rekayasa balik bahwa D13 dapat gugur lewat birefringen QCA tersalip sesudah makalah D'Ariano–Perinotti dibaca: foton QCA tidak membelah helisitas. — [Telaah_ReverseEngineering_Unifisika_2026-12-13.md](docs/Telaah_ReverseEngineering_Unifisika_2026-12-13.md)
- **17 Desember 2026** — Prinsip girth maksimum sebagai pengganti PSI V gugur: penutup nilpoten langkah-2 dari K₄ bergirth 20 (Lema 12). — [Telaah_Menyeluruh_Teori_Idris_2026-12-17.md](docs/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md)
- **17 Desember 2026** — Konjektur C-a4 (a₄ universal antarsektor sebagai ciri kristal K₄) turun menjadi sifat generik kisi tetangga-terdekat oleh uji pemisah intan. — [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md](docs/PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md)
- **17 Desember 2026** — Laju jalan 1/√6 sebagai laju program diganti 2κ di bawah PSI VI′-M. Vonis "gagal sebagian" R6 Uji D2-diskret dikoreksi menjadi lolos: kode fit memakai konvensi K₄ tanpa −3/5. — [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md](docs/PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) · [PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md](docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md)
- **19 Desember 2026** — Rasio front 1,055 yang menahan C10 di SEBAGIAN ternyata milik sebaran massa, bukan tepi pengaruh; front-ε bulat dalam 2% (vonis tidak buta). — [PSI-SIG_UjiFrontLR_D2_2026-12-19.md](docs/PSI-SIG_UjiFrontLR_D2_2026-12-19.md)

## Cara garis waktu ini dibuat

- Tanggal setiap entri adalah tanggal artefak pertama kali disimpan di lingkungan kerja (WITA, UTC+8), bukan tanggal komit git. Ke-801 berkas repositori dicocokkan ke artefak asalnya lewat checksum SHA-256, dan semuanya tercocok. Berkas di repositori adalah versi terakhirnya; dokumen yang direvisi pada hari lain diberi keterangan *Direvisi sampai*.
- Butir *Langkah*, *Diuji*, *Hasil*, dan label status setiap dokumen diringkas oleh model bahasa dari teks dokumen itu sendiri, dengan aturan bahwa kriteria pra-registrasi, titik gagal, dan prediksi tidak dihitung sebagai hasil. Setiap angka dalam ringkasan dicocokkan secara mekanis ke teks sumbernya, ketidakcocokan yang tersisa diperiksa manual, dan lima dokumen yang gagal diringkas otomatis ditulis tangan. Dokumen aslinya tetap rujukan yang berwenang.
- Rujukan figur, skrip, dan data per dokumen diambil dari penyebutan nama berkas dan penanda gambar di dalam dokumen. Berkas yang tidak dirujuk dokumen mana pun dicantumkan pada tanggalnya sendiri, sehingga setiap berkas repositori tertaut minimal sekali.
- Neraca per entri diambil dari 35 versi Daftar Falsifikasi (v2–v36). Perubahan v37 (2 Desember 2026) dicatat dari selisih kolom status v36 → v37.
- Entri sesudah 26 November 2026 ditulis tangan saat berkasnya ditambahkan, dengan format yang sama, sehingga `kode/build_index.py` tetap membacanya.
- Arsip ini memuat keluaran kerja, bukan percakapannya. Uji yang tidak menghasilkan dokumen tersimpan tidak tercatat di sini.
- Sebagian dokumen di docs/ memuat penanda gambar internal lingkungan kerja yang tidak dirender GitHub. Figurnya tetap tersedia di figur/ dan ditautkan dari garis waktu ini.
