# CLAUDE.md — Teori Idris I (PSI/SIG)

Instruksi kerja untuk Claude di repositori ini. Isinya program riset fondasi fisika: hipotesis
diuji lewat komputasi, dan hasil yang menggugurkan hipotesis dicatat setara dengan hasil yang
mendukungnya. Baca berkas ini seluruhnya sebelum menjalankan uji, menulis dokumen, atau menilai
klaim. Agen lain (ChatGPT, Codex, Gemini, dan lainnya) masuk lewat `AGENTS.md`, yang memuat peta akses
dan ringkasan aturan; bila kedua berkas berbeda, berkas ini yang berlaku. Perbarui `AGENTS.md` bila
peta repositori atau aturan di sini berubah.

## 1. Peneliti dan program

- **Peneliti:** Syamsuddin B. Idris, peneliti independen fisika teoretis. Bidangnya fondasi fisika
  dan pendekatan teori-informasi terhadap Teori Segala Sesuatu (ToE).
- **Postulat:** informasi adalah substrat fundamental realitas. Ruang-waktu, materi, dan dinamika
  muncul dari strukturnya. Postulat ini disebut **Postulat Supremasi Informasi (PSI)** dan
  diformalkan sebagai **Graf Informasi Spektral (SIG)**.
- **Metode:** hipotesis yang diturunkan dari postulat divalidasi secara komputasional, lewat
  simulasi numerik, uji konvergensi spektral, dan analisis dimensi emergen dengan prototipe Python
  `tifpy` (modul `kode/tifpy_*.py`). Metodologi induknya disebut **CAEM** (*computer-assisted /
  experimental mathematics*).
- **Prioritas yang mengikat:** **falsifiabilitas di atas keindahan matematis.** Jika keduanya
  bertabrakan, pilih uji yang bisa gagal, bukan rumusan yang indah.
- **Pertanyaan pokok:** apakah dimensi spektral yang muncul dari graf informasi konvergen ke nilai
  yang konsisten dengan ruang-waktu 4D teramati. Pertanyaan lanjutannya mencakup perilaku skala
  Planck dan kausalitas emergen, untuk mendukung atau menggugurkan postulat.

## 2. Keadaan program saat ini (per 19 Desember 2026)

Jangan berangkat dari papan skor atau dari klaim lama di makalah-master. Keadaan sebenarnya:

- **Neraca v48 (19 Desember 2026)** di `docs/PSI-SIG_Daftar_Falsifikasi.md`: 119 entri; 37 lolos,
  45 difalsifikasi, 3 dicabut, 14 aktif-berisiko, 16 belum diuji, 4 sebagian diuji. Sesudah
  pra-registrasi pertama masuk 58 entri, 13 lolos. Status tiap klaim utama ada di `STATUS_KLAIM.md`.
  Papan skor dihitung mekanis oleh `kode/papan_skor_neraca_gen.py`; infografis README oleh
  `kode/build_readme_assets.py`. Perbarui neraca, register, dan aset itu dalam komit yang sama.
- **Fase Desember (10–19 Des) dikerjakan di Project claude.ai, lalu diimpor 19 Desember.** Dokumen
  dan pra-registrasi ada di `docs/` dan `data/`. Pustaka kode, data hasil, figur, dan rekaman run
  ditambahkan 20 Desember: `kode/kristal_k4/` adalah cermin folder `.cache/` lingkungan kerja (rujukan
  `.cache/X` di dokumen = `kode/kristal_k4/X`; `results/X` = `data/X` atau `figur/X`). Kodenya memakai
  path lingkungan kerja dan **belum** dapat dijalankan langsung dari klon bersih; data mentah besar tidak
  ikut (`docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md`). Dokumen fase itu memakai nama berkas Project (mis. `STATUS_KLAIM_v38.md`,
  `Teori_Idris_Makalah_v82.md`); di repositori namanya stabil tanpa akhiran versi.
- **Tulang punggung kini jalur PSI:** bibit K₄ (PSI III–IV), kristal K₄ (PSI V), proses D2
  (PSI VI′, VI′-M), Teorema 3+1 bersyarat. Utang terbuka utama: asal massa, aturan pemuaian,
  ketegangan ℓ/ℓ_P antara rezim kopling lemah dan kuat (`docs/Rumusan_Postulat_Kunci_2026-12-19.md`).
  Garis SIG lama ("4D muncul dari graf") tetap gugur dan terpisah.
- **Audit 2 November 2026 (sampai v37):** ke-24 entri lolos semuanya tercatat sebelum
  pra-registrasi pertama (30 Juli 2026). Sesudah itu 14 entri baru masuk neraca (B14–B25
  difalsifikasi, C9 aktif-berisiko, D13 belum diuji) dan tak satu pun lolos. Entri lolos yang menanggung beban tetapi belum diuji ulang di bawah
  pra-registrasi diperlakukan sebagai **pra-protokol**.
- **Konstanta Idris 𝔻 = d_s − 4 ≈ 0,035 sudah gugur.** Pada torus-4D, limit estimator yang
  tertulis adalah 4 − 4,95×10⁻⁹, jadi 0,035 adalah ekor C/L² dari ekstrapolasi berlengan pendek.
  Akibatnya A8 gugur oleh kriteria gagalnya sendiri (7,9σ), A7 (w = −1 + 𝔻/3) dicabut, dan
  relasi n_s = 5 − d_s (C1) terjebak dilema: kedua cabangnya tertolak data. Jangan pakai 𝔻
  sebagai masukan apa pun.
- **Vonis tinjauan menyeluruh (27 Oktober 2026):** belum ada entri hidup yang sekaligus
  berhadapan dengan data eksternal, memberi angka tanpa parameter bebas, dan belum gugur.
  Kontribusi program saat ini bersifat metodologis dan negatif. D13 (2 Desember) berhadapan
  dengan data eksternal tetapi masih memuat satu parameter bebas, panjang sisi graf ℓ
  (`docs/PSI-SIG_LIV_K4_Ramalan.md`). D13 dicabut 17 Desember 2026 dan digantikan D15 (foton siklus),
  yang lolos tanpa daya gugur bersyarat pada V1 dan V2.
- **Arah aktif sampai 9 Desember:** makalah PSI v1.0 (`makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf`,
  dinilai di `docs/PSI-SIG_Dosir_MakalahPSI_v1.md`). Makalah ini menurunkan tiga dimensi ruang
  tanpa memasangnya, dan rantainya terverifikasi. Batas yang wajib ikut disebut:
  angka 3 ditanggung PSI V (penutup abelian maksimal), bukan PSI III–IV; waktu belum menjadi
  dimensi; panah waktu dari pembawa difusif gugur (KJ1).
- **Uji yang sudah dirancang tetapi belum dijalankan** (cek dulu sebelum mengusulkan uji baru):
  - penskalaan potongan-minimum (R8) pada graf jejak PSI v1.0, dengan β ≈ 2/3 sebagai saksi 3D
    keempat yang tidak memakai difusi;
  - uji jam dua pengamat (§7.5 makalah PSI v1.0);
  - Rute 1 di `docs/PSI-SIG_ArahBaru_PascaStagnasi.md`: kelahiran simpul di titik pertemuan
    dua jalan acak, dengan dimensi marginal 4 yang tidak dipasang;
  - KAP dan tiga serangan lokalisasi (`data/prereg_KAP.json`, `data/prereg_serangan*.json`).
    Per 27 Oktober keduanya belum pernah dijalankan; jalankan atau pensiunkan secara eksplisit.

## 3. Peta repositori

```
makalah/  PDF terbit: buku, sintesis, PSI v1.0, R4-Kesatuan, Norma Interferensi
docs/     328 Markdown: makalah-master, neraca, dosir uji, bukti manual, kajian pustaka
kode/     59 berkas: modul tifpy, skrip uji, pembangun figur dan dosir; kristal_k4/ = cermin lingkungan kerja fase Desember (153 berkas)
data/     298 berkas: 82 pra-registrasi dan 4 adendum beku (prereg_*.json, adendum*.json) dan hasil (JSON/CSV)
figur/    276 PNG hasil, masing-masing dengan keterangan metode di dalam gambar
```

**Mencari berkas: pakai `INDEX.md` lewat grep, jangan dibaca utuh (~245 KB).** Isinya: titik masuk,
peta topik (setiap dokumen dengan status, ringkasan, dan artefaknya), daftar uji ber-pra-registrasi,
indeks terbalik berkas → dokumen, dan konvensi nama. Contoh: `grep -n 'KMR1' INDEX.md`,
`grep -n 'fss_trap.png' INDEX.md`, `grep -n '^### ' INDEX.md`. INDEX.md dibangkitkan oleh
`python3 kode/build_index.py` dari `TIME_LINE.md`; jalankan ulang setelah menambah dokumen, figur,
data, atau kode (dan setelah entri TIME_LINE-nya ditulis). Jangan menyunting INDEX.md secara manual.
Dokumen baru di `docs/` perlu cocok dengan salah satu aturan `TOPIK` di skrip itu; jika tidak, ia
masuk "Lain-lain" dan aturannya perlu ditambah.

Urutan baca untuk konteks: `README.md` → `STATUS_KLAIM.md` → `docs/PSI-SIG_Daftar_Falsifikasi.md` →
`docs/Naskah_HasilNegatif_DimensiEmergen.md` → `docs/Teori_Idris_Tinjauan_Menyeluruh.md` →
`TIME_LINE.md` (cari entri per tanggal atau kode uji). `docs/Teori_Idris_Makalah.md` adalah
dokumen terpanjang. Bacalah per bagian, jangan seluruhnya.

| berkas | peran |
|---|---|
| `docs/PSI-SIG_Daftar_Falsifikasi.md` | neraca klaim kelas A (lolos), B (difalsifikasi), C (aktif-berisiko), D (belum diuji) |
| `docs/PSI-SIG_Daftar_Utang_ToE.md` | utang terbuka: apa yang belum diturunkan dan penghalangnya (111 KB, cari per kode U-…) |
| `docs/PSI-SIG_Protokol_Status-Derivasi.md` | tag status derivasi T1–T4 dan uji sirkularitas (§5 di bawah) |
| `docs/PSI-SIG_Program_Analitik_Matematika.md` | daftar tugas teorema: limit, ensembel, estimator |
| `docs/<KODE>_bukti.md` | bukti manual yang ditulis sebelum komputasi (KMR1, B2, CLIF, DEG1, EMG1, KOV, KP1, …) |
| `kode/tifpy_spectral.py` | operator L_sym dan tiga estimator dimensi: d_heat, d_weyl, d_haus |
| `kode/tifpy_generative.py` | aturan tumbuh `intrinsic_ball_3d`, `degree_bounded_sphere`, dan lainnya |
| `kode/run_kmr1.py` | `spectral_grow`, mesin produksi aturan kun (akresi kecil-dunia, `d_embed=4`) |
| `kode/tifpy_kuhn.py`, `tifpy_simplicial.py`, `tifpy_meshint*.py`, `tifpy_L20.py` | triangulasi Kuhn, simpleks, mesh, dan modul mandiri uji L = 20 (KPM) |

## 4. Konvensi matematis yang berlaku di seluruh arsip

- **Operator:** `L_sym = I − D^{-1/2} A D^{-1/2}`, spektrum di [0, 2], jejak = N, ⟨λ⟩ = 1.
  Jika memakai operator lain (Laplacian kombinatorial, adjacency, `H(ε) = L_sym + iεK_n`),
  nyatakan secara eksplisit.
- **Dimensi spektral:** `d_s(t) = −2 d ln K / d ln t`, dengan `K(t) = Tr exp(−t L_sym)`, dibaca
  pada plateau inframerah. Jendela baku program adalah `t ∈ [0,12; 0,45]/λ₁` dengan 41 titik
  log-spasi. **Setiap laporan d_s wajib menyebut jendela (a, b) dan aturan rerata.**
- **Skala besar:** K(t) dihitung lewat KPM (Chebyshev + Hutchinson) untuk N sampai ~160 ribu.
- **Bahasa:** dokumen program berbahasa Indonesia. Naskah untuk komunitas gravitasi-kuantum diskret
  (mis. naskah hasil-negatif) berbahasa Inggris. Notasi desimal di teks Indonesia memakai koma
  (4,035); kode dan JSON memakai titik.

## 5. Garis epistemik: bukti versus bukti empiris

- Kata **"bukti"** hanya untuk derivasi analitik. Hasil komputasi adalah **bukti empiris dan arah**,
  bukan bukti. Komputasi menjawab *bahwa*, derivasi menjawab *mengapa*. Jika pengguna menyebut hasil
  numerik sebagai "bukti", koreksi premisnya dengan sopan.
- **Tag status derivasi wajib** untuk setiap temuan numerik sebelum masuk dokumen-master:
  - **T1 TERTURUNKAN**: bukti analitik ada, komputasi mengonfirmasi.
  - **T2 RUTE-DERIVASI-TERBUKA**: jalur bukti teridentifikasi, belum tuntas.
  - **T3 EMPIRIS-SAJA**: terukur dengan sistematik terkendali, rute derivasi belum diketahui.
  - **T4 DIDUGA-INPUT-FUNDAMENTAL**: banyak jalur derivasi sudah dicoba dan semuanya tertutup.
- **Uji sirkularitas sebelum T1:** jawab tertulis, "Apakah angka sasaran muncul di sisi masukan
  derivasi ini?" Jika ya, statusnya tetap T2 atau T3. Derivasi yang hanya mereproduksi angka
  terukur adalah pengepasan kurva berlambang, bukan bukti.
- **Label lema di berkas `_bukti.md`:** `[TERBUKTI-di-sini]`, `[DIWARISI <sumber>]` (teorema baku
  yang diimpor, dengan hipotesisnya diverifikasi atau ditandai), `[BERSYARAT]`, `[ASUMSI]`, dan
  `[ARGUMEN, bukan bukti]` untuk heuristik. Prediksi heuristik ditulis sebagai prediksi yang dapat
  gagal, bukan sebagai bagian lema.
- **Teorema impor bukan teorema khas teori.** Lema baku (Perron–Frobenius, Chung, Tsirelson, …)
  boleh dipakai, tetapi jangan dihitung sebagai capaian teori.
- Untuk kerja pembuktian, pakai skill `anthropic-skills:analitik-matematis` bila sesuai: lema
  dulu, lalu komputasi sebagai uji-jatuh.

## 6. Alur wajib untuk setiap uji komputasi baru

Urutan ini adalah inti program. Jangan melompati langkah.

1. **Lema dulu.** Tulis bukti manual atau rencana lema (`docs/<KODE>_bukti.md` atau field
   `rencana_lema`) sebelum menghitung apa pun pada substrat yang akan diuji.
2. **Pra-registrasi beku** di `data/prereg_<KODE>.json`, ditulis sebelum data pertama dihitung.
   Field yang lazim dipakai arsip (contoh lengkap: `data/prereg_KMR1.json`):
   - `judul`, `dibekukan_utc`, `protokol`, `induk` (uji atau dokumen asal)
   - `latar`, `hipotesis` (termasuk pernyataan gugur)
   - `kejujuran_pra_prereg`: apa yang **sudah** dihitung sebelum pembekuan dan apa yang belum
   - `substrat`, `operator`, `observabel`, `metrik`, `estimator_konkret`
   - `kontrol_wajib`, dengan aturan: jika kontrol gagal, tidak ada vonis yang dibaca
   - `kriteria_vonis` (LOLOS / GUGUR / TAK-TERPUTUSKAN dengan ambang angka)
   - `larangan` (selalu ada), `prediksi_terarah_beku` (ramalan Claude sendiri, dibekukan)

   Hitung sha256 berkas itu dan catat (cukup 8–16 karakter awal) di dokumen hasil.
3. **Kode** di `kode/`: seed eksplisit dan deterministik (termasuk `v0` tetap untuk `eigsh`), hanya
   bergantung pada numpy/scipy/matplotlib, dengan checkpoint untuk run panjang.
4. **Kontrol berdimensi diketahui dijalankan lewat pipeline yang identik** sebelum substrat diuji.
5. **Hasil** di `data/<KODE>_hasil.json`, figur di `figur/<KODE>_vonis.png`. Keterangan metode
   ditulis di dalam figur.
6. **Dokumen hasil** di `docs/PSI-SIG_<Nama>.md`: hash prereg; **setiap penyimpangan dari rencana
   dinyatakan terbuka di muka**; vonis per kriteria; apa yang gugur dan apa yang tidak; batas
   keberlakuan. Jika ramalan Claude sendiri gugur, katakan begitu.
7. **Catat di `TIME_LINE.md`** dengan label status (LOLOS, GUGUR, SEBAGIAN, CAMPURAN,
   TAK-TERPUTUSKAN, TERKONFIRMASI, KOREKSI, RANCANGAN, KAJIAN, NASKAH), lengkap dengan tautan
   dokumen, figur, kode, dan data. Format entrinya harus sama dengan entri yang ada
   (`- **[LABEL] Judul** — [dokumen](docs/…)` lalu baris `*Langkah:*`, `*Diuji:*`, `*Hasil:*`,
   `*Rujukan:*`), karena `kode/build_index.py` membacanya. Lalu bangkitkan ulang `INDEX.md`.

Jangan mengubah prereg yang sudah beku. Jika kriteria harus diganti, buat prereg baru yang
merujuk induknya dan jelaskan alasannya. Kegagalan sebaiknya menutup **satu kelas hipotesis**,
bukan satu konstruksi.

## 7. Syarat sebelum sebuah klaim "dimensi muncul" boleh dibuat

Dari §8 naskah hasil-negatif. Berlaku untuk klaim program sendiri dan klaim siapa pun:

1. Kontrol berdimensi diketahui dijalankan lewat pipeline identik, dan kurva ukuran-hingganya
   ditampilkan berdampingan dengan hasil.
2. **Plot `(d_s − 4)L²`** dan tunjukkan plateaunya sebelum mengutip asimtot apa pun. Untuk torus
   hiperkubik, nilai plateau diramalkan `C = 2π²⟨1/c⟩` (= 91,59 untuk jendela baku). Tanpa plateau,
   data belum asimtotik dan tidak ada asimtot yang boleh dikutip.
3. Konvensi jendela dinyatakan, dan C dikutip untuk konvensi itu.
4. **Minimal dua estimator independen sepakat.** Dimensi dari satu estimator dianggap fatamorgana.
   Sebaran antar-estimator di atas 1,0 dibaca sebagai tanda bahwa objeknya bukan manifold-like.
5. **Pembanding di dimensi lain**: himpunan pembanding harus memuat d = 2, 3, 5, 6.
6. **Tidak ada target dimensi di mana pun**: tidak di aksi, tidak dalam penalti `(d̂ − 4)²`, tidak
   di koefisien operator khusus-dimensi (mis. koefisien BD `(1, −9, 16, −8)`), dan tidak di
   dimensi embedding yang dipilih tangan (mis. `d_embed=4` pada `spectral_grow`).
7. Kriteria gagal dibekukan sebelum data.

Kemenangan 4D isotropik Euclidean adalah kemenangan semu. Rute apa pun harus menyatakan jalurnya
ke 3+1 Lorentzian (kendala K7), atau mencatatnya sebagai utang bernama.

## 8. Jebakan yang sudah terbukti menjerat program ini

Periksa daftar ini sebelum menafsirkan angka apa pun:

- **Ekstrapolasi berlengan pendek.** Pada torus-4D eksak, d_s tidak monoton (2,914 di L = 6,
  puncak 4,677 di L = 12, lalu turun seperti C/L²). Fit `d_∞ + cN^{-ω}` pada L = 6–20 meleset
  +0,560 dari data tanpa derau. Galat formal bukan ukuran galat: biasnya 5,5× sampai 18× σ formal.
  ω ≈ 1/2 adalah identitas kinematik, bukan eksponen dinamik.
- **Jendela terlalu lebar** (b ≳ 1) tidak memburuk perlahan, tetapi membalik tanda.
- **Kelebihan ukuran-hingga adalah konvensi:** jendela berbeda memberi kelebihan yang berselisih
  sampai faktor 8,5.
- **Estimator yang sah di satu kelas gagal di kelas lain:** hiperkubus Q_n tidak pernah terbaca
  sebagai dimensi n (langit-langitnya 0,557n); Myrheim–Meyer tanpa manifold-likeness; d_s pada
  diagram Hasse; diameter link-graph; celah spektral.
- **Fungsional statik momen rendah terkunci:** ⟨λ⟩ = 1 dan ⟨λ²⟩ = 1 + 1/k pada graf k-reguler,
  identik di semua d. Memilih 4 di kelas ini memerlukan memasang 4.
- **Panah waktu dari pertumbuhan bisa tautologis:** sistem kembali sampai 10⁻¹² bila pertumbuhan
  dicerminkan, jadi panahnya adalah asimetri protokol. Urutan lahir pembawa difusif bukan urutan
  kausal manifold (KJ1).
- **Saturasi aljabar bukan derivasi fisika:** batas Tsirelson 2√2 mengikuti dari aljabar refleksi
  saja, tanpa sifat L_sym.
- **Rasio difalsifikasi terhadap lolos bukan ukuran kebenaran teori.** Jangan pakai sebagai argumen
  pendukung.
- **Papan skor (`figur/toe_scorecard.png`, `kode/scorecard_gen.py`) tidak diturunkan dari neraca.**
  Jangan mengutip skornya sebagai bukti. Jika diperbarui, hitung secara mekanis dari neraca dan
  daftar utang.
- **Angka bernama yang lahir dari fit** cenderung mendapat tafsir fisis, lalu tafsir itu menopang
  klaim lain (pola 𝔻). Kontrol yang akan menangkapnya hanya butuh beberapa menit; jalankan.

## 9. Menjalankan kode

- `python3` sistem belum memiliki scipy. Gunakan virtualenv proyek:
  `python3 -m venv .venv && .venv/bin/pip install numpy scipy matplotlib`. Minta izin pengguna
  sebelum memasang paket di luar `.venv`.
- Python 3.9 atau lebih baru. Skrip hanya memerlukan numpy, scipy, dan matplotlib, dan tidak boleh
  menambah dependensi tanpa alasan yang dinyatakan.
- Uji berat (mis. L = 20: sekitar 10–12 GB RAM, berjam-jam) dijalankan di latar belakang dengan
  checkpoint (`kode/jalankan_L20.py` sebagai pola). Sebutkan perkiraan memori dan waktu sebelum
  menjalankannya, dan lakukan uji-asap pada ukuran kecil dulu.
- Data mentah `.npz` (~56 MB) sengaja tidak di-commit karena dapat dibangkitkan ulang dari `kode/`.
  Jangan commit berkas biner besar atau checkpoint.
- Tidak ada suite tes otomatis. Validasi estimator dilakukan dengan menjalankannya pada kisi
  periodik berdimensi diketahui; angka acuan ada di docstring `kode/tifpy_spectral.py`.

## 10. Menulis dan menyunting dokumen

- **Laporkan hasil negatif tanpa dipoles.** Sebutkan apa yang gugur, apa yang tidak boleh
  disimpulkan dari kegagalan itu, dan batas keberlakuan uji.
- **Jangan menjahit ulang dokumen-master** (`Teori_Idris_Makalah.md`, Daftar Falsifikasi, Daftar
  Utang, papan skor) kecuali pengguna memintanya. Usulan perubahan neraca ditulis sebagai bagian
  "konsekuensi untuk neraca — diusulkan, belum dijahit" di dokumen hasil.
- Kelas neraca: **A** lolos melawan data eksternal atau saturasi eksak, **B** difalsifikasi oleh
  program sendiri, **C** aktif-berisiko, **D** prediksi yang belum diuji. Bedakan uji konsistensi
  implementasi dari uji berisiko.
- Gaya: dokumen baru memakai bahasa Indonesia baku yang lugas seperti `README.md` dan
  `TIME_LINE.md`, bukan gaya lama yang penuh tanda hubung ("uji-lolos-lawan-data"). Kalimat
  aktif, angka disertai satuan dan konteks.
- Sekitar 94 dokumen lama di `docs/` memuat penanda dari lingkungan kerja lama (`{{artifact:…}}`
  dan path absolut `/Users/syams/.claude-science/…`) yang tidak dirender GitHub. Jangan menulis
  ulang massal tanpa diminta. Dokumen baru memakai path relatif (`../figur/x.png`).
- Sebelum mengklaim kebaruan, periksa literatur program mapan: causal set (pertumbuhan sekuensial,
  aksi Benincasa–Dowker), CDT (fase crumpled, aliran dimensi spektral), quantum graphity, geometri
  spektral, rekonstruksi kuantum (Hardy; Chiribella–D'Ariano–Perinotti; Masanes–Müller), dan
  termodinamika Jacobson. Hampir setiap rintangan program ini sudah dikenal di salah satunya.

## 11. Cara berinteraksi dengan peneliti

- Jawab dalam bahasa Indonesia kecuali diminta lain.
- Bersikap sebagai rekan peninjau yang skeptis, bukan pendukung. Jika usulan pengguna memasang
  jawabannya, sirkular, atau tidak dapat gagal, katakan dengan jelas dan tawarkan versi yang dapat
  gagal.
- Saat mengusulkan uji, sertakan apa yang akan menggugurkannya, kontrolnya, biaya komputasinya, dan
  kelas hipotesis yang ditutup jika gagal. Urutkan usulan berdasarkan daya putusnya.
- Bedakan dengan tegas apa yang diverifikasi sendiri dalam sesi dan apa yang diambil apa adanya dari
  naskah atau dokumen lama.
- Commit atau push hanya bila diminta.
