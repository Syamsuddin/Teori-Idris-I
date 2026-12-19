# Analisis jalur graf pengetahuan Teori Idris I

*15 Desember 2026. Naskah analisis graf, bukan hasil uji fisika. Graf adalah peta, bukan bukti: setiap cacah di bawah adalah cacah atas apa yang ditulis dokumen, bukan vonis atas teori. Temuan hanya diusulkan; tak satu pun dokumen master diubah. Skrip: `build/backbone.py`, `build/curated.py`, `build/merge_build.py`, `build/analisis.py`, `build/export_html.py` (dapat diulang; urutan di §2.4).*

## Abstrak

Graf pengetahuan Teori Idris I dibangun ulang penuh dengan skema baru: 14 jenis simpul, 13 jenis relasi berarah dalam kosakata tertutup, dan atribut wajib (status bukti, penanda tersalip, versi sumber, file:bagian, confidence). Sumbernya tiga lapis: dokumen master sebagai otoritas status, 264 dokumen temuan dari Claude Science, dan 56 modul kode lewat AST. Hasilnya 2.869 simpul dan 8.525 relasi; 94% relasi tertulis di sumber (EXTRACTED) dan 6% dugaan (INFERRED). Graf membentuk 170 komunitas Graphify. Keempat syarat gerbang kalibrasi lolos, satu di antaranya sesudah perbaikan ekstraksi. Ada lima temuan utama. (1) Operator $K_{\rm skew}$ adalah simpul paling sentral di inti teori (derajat 60, betweenness 0,22), padahal ia dekorasi kategori-B yang menurut teorema obstruksi-ekuivarians tak dapat lahir dari graf tak berlabel. (2) Tujuh klaim hidup masih bergantung pada $\mathbb D$ yang gugur tanpa pengganti, termasuk C1, C2, C4, dan D8. (3) Selain itu, 64 relasi `bertentangan` mencatat dokumen Lapis 2 dan bagian makalah yang masih memakai angka atau status yang sudah dicabut neraca v38. (4) Dari 90 observabel, 68 tidak punya jalur derivasi dari postulat mana pun di graf. Yang punya jalur hampir selalu melemah sampai konjektur di mata rantai terlemahnya. (5) Rantai kristal $K_4$ → jalan Grover → Weyl → D13 tersambung, tetapi dua mata rantainya adalah relasi `bertentangan`, bukan turunan.

## 1. Pendahuluan

Graf lama ("Peta Teori Idris I", 10 Desember; 939 simpul dan 2.058 relasi menurut data yang tertanam di artefaknya) memakai relasi bebas bahasa Inggris dan tidak membedakan otoritas sumber. Bangun ulang ini menuntut tiga hal yang belum ada di graf lama: status setiap klaim diambil dari Lapis 1, klaim tersalip tetap ada dan bertanda, dan setiap relasi menunjuk file:bagian sumbernya. Tujuannya alat review dan navigasi. Graf ini tidak menggantikan neraca atau register.

## 2. Bahan dan cara

### 2.1 Sumber

| lapis | isi | cara masuk | catatan |
|---|---|---|---|
| 1 (otoritas status) | makalah v82, neraca v38, STATUS_KLAIM v38, Daftar Utang k21, PSI v1.1, PSI-0, Uji J1, Telaah Teori Terdekat, Telaah Graf Arah Program | makalah: salinan utuh. Neraca dan Utang: salinan rekonstruksi (lihat §5). Enam sisanya dibaca utuh lalu diekstrak manual oleh agen utama (`curated.py`) | cacah neraca per kelas dicek terhadap ringkasan v38 |
| 2 (isi dan sejarah) | 264 dokumen dari repo `Syamsuddin/Teori-Idris-I@59a40f4` (v37, 2 Des) ditambah 3 dokumen Project sesudahnya; Rangkuman 10 Des dan Telaah RE 13 Des | 12 subagen, satu prompt seragam (`extract/PROMPT_EKSTRAKSI.md`) dan satu kamus ID (`extract/kamus_id.tsv`, 808 ID) | 18 dokumen non-teori (VPS, X-Propulsion, profil, narasi populer) dan 4 salinan master lama masuk sebagai simpul dokumen saja |
| 3 (kode) | 56 modul `.py` | AST Python: impor antarmodul, literal berkas keluaran | 33 berkas pra-registrasi di `data/`; sha256-nya dihitung dan dicocokkan dengan hash yang dikutip neraca |

### 2.2 Skema

Simpul wajib salah satu dari: postulat, definisi, teorema (subjenis lema, proposisi, korolar, impor), konjektur, klaim_neraca, utang, uji, observabel, objek_matematis, modul_kode, figur_data, rujukan_literatur, teori_kerabat, dokumen. Relasi: menurunkan, bersyarat_pada, menguji, mendukung, memfalsifikasi, menyalip (lama → baru), membutuhkan (utang → prasyarat), memakai_modul, menghasilkan_figur, merujuk, setara_dengan, bertentangan, bagian_dari. Status bukti mengikuti lima golongan register; simpul non-klaim diberi `tak_berlaku`.

### 2.3 Kamus ID dan tabrakan kode

ID kanonik ditetapkan sebelum ekstraksi. Contohnya `neraca_a13`, `utang_u_weyl_bcc`, `psi_vi_prime`, `objek_k4`, dan `makalah_s4_31c`. Bila maknanya sama dengan ID graf lama, ID lama disimpan di atribut `id_lama` (mis. `postulat_psi_vi_prime` → `psi_vi_prime`, `konsep_bibit_k4` → `objek_k4`); ID `neraca_*` dan `utang_*` dipakai ulang apa adanya. Kode yang bertabrakan dipecah:

- seri T fase-SIG Juli memakai akhiran `_lama` (`uji_t4_4manifold_lama`), terpisah dari program analitik (`uji_t4_konsentrasi`);
- lema B1/B1′/B2 dosir Kelahiran-4D terpisah dari `neraca_b1`/`neraca_b2`;
- sub-uji U1–U3 (H-RW, J1) terpisah dari utang U1–U3.

Sesudah ekstraksi, 22 varian ID dari subagen berbeda digabung lewat tabel alias di `merge_build.py`, mis. tiga nama untuk Lema-3 dan tiga nama untuk T8d.

### 2.4 Urutan bangun

`backbone.py` (neraca, utang, bagian makalah, dokumen, pra-registrasi, AST) → `curated.py` → `kamus.py` → subagen → `validate_sub.py` per batch (12/12 lolos) → `merge_build.py`. Langkah gabung memakai fungsi Graphify 0.9.129: `build_from_json(directed=True)`, `cluster`, `score_all`, `god_nodes`, `surprising_connections`, `report.generate`, dan `to_json`. Lalu `analisis.py` (networkx 3.4) dan `export_html.py`. Bila satu pasangan berarah punya beberapa relasi, yang dipertahankan adalah yang terkuat (memfalsifikasi > bertentangan > menyalip > mendukung > menurunkan > …); sisanya disimpan di atribut `relasi_lain`. Label komunitas dibuat otomatis dari dua simpul non-dokumen berderajat tertinggi, bukan oleh LLM.

## 3. Gerbang kalibrasi

| syarat | hasil | bukti |
|---|---|---|
| G1. Cacah entri neraca per kelas = v38 | **lolos**: 24 lolos, 29 difalsifikasi, 2 dicabut, 10 aktif-berisiko, 12 belum diuji, 2 sebagian (79) | kolom status `PSI-SIG_Daftar_Falsifikasi_v38.md`; `out/gerbang.json` |
| G2. Semua klaim tersalip di STATUS_KLAIM ada dan bertanda | **lolos**: 8 klaim register bertanda (6 `ya`, 2 `sebagian`); 31 entri neraca gugur/dicabut semuanya `tersalip=ya` | `STATUS_KLAIM_v38.md` tabel klaim utama |
| G3. Rantai K4 → jalan kuantum → Weyl → D13 terlacak | **lolos** sebagai jalur tak berarah (lihat bawah) | `PSI-0` §1, `Rangkuman_Sesi_2026-12-10` §5, `PSI-SIG_UjiJ1` §3, `Telaah_ReverseEngineering` §3b K1 |
| G4. Tiap postulat PSI punya ≥1 relasi keluar | **lolos sesudah perbaikan**. Percobaan pertama gagal pada PSI VI: ekstraksi awal hanya memuat relasi masuk. Sumbernya diperiksa (dosir PSI v1 §6–7, KJ1), lalu ditambah `psi_vi —menurunkan→ objek_jam_relasional` dan uji jam Uji 7–8 | `PSI-SIG_Dosir_MakalahPSI_v1.md` §6–7 |

Jalur G3:

1. `objek_k4` —menurunkan→ `objek_kristal_k4`
2. `objek_jalan_grover_k4` —bersyarat_pada→ `objek_kristal_k4`
3. `thm_j1_lema6_grover_genap` —bersyarat_pada→ `objek_jalan_grover_k4`
4. `thm_j1_lema6_grover_genap` —**bertentangan**→ `objek_jalan_weyl_bcc`
5. `objek_jalan_weyl_bcc` —**bertentangan**→ `neraca_d13`

Rantai itu tersambung, tetapi bukan rantai turunan. Langkah 4–5 menyatakan bahwa jalan Grover kristal $K_4$ **tidak** tereduksi ke automaton Weyl di energi rendah (Lema 6, tidak buta), dan bahwa bentuk birefringen D13 tak punya padanan orde pertama di QCA.

Empat pilar makalah lama (P1–P4) juga dicek. P1 dan P3 punya relasi keluar bermakna. P2 dan P4 hanya disambung dari luar lewat `bersyarat_pada` (R4b Born ke P4; dimensi buta-latar ke P2), yang ditambahkan sesudah dicek ke makalah L354, L460, dan L543.

## 4. Temuan

Setiap temuan diberi tanda: **[graf]** terhitung dari graf, **[dokumen]** tersurat di sumber, **[penilaian]** tafsiran penelaah.

### 4.1 (7a) Jalur padat

**Simpul dewa di inti teori** (tanpa dokumen, figur, dan rujukan; [graf]):

| simpul | derajat | betweenness | status | sumber |
|---|---|---|---|---|
| $K_{\rm skew}$ (`objek_k_skew`) | 60 | **0,223** | dekorasi kategori-B | neraca v38 A16; Daftar Utang k21 U11 adendum |
| $L_{\rm sym}$ | 35 | 0,129 | objek | makalah §3.2 |
| $d_s$ | 35 | 0,121 | observabel | makalah §3.3 |
| kun (`spectral_grow`) | 26 | 0,085 | objek | makalah §3.4 |
| kristal $K_4$ | 23 | 0,079 | objek | PSI-0 §1 |
| C1 (CMB $n_s=5-d_s$) | 26 | — | aktif, tersalip sebagian | neraca v38 C1 |
| $\mathbb D$ | 21 | — | **gugur** | neraca v38 A8 |
| A28 | 20 | — | **dicabut** | neraca v38 A28 |

**Komunitas besar terpadat** (≥30 simpul; [graf]):

| komunitas | ukuran | kerapatan |
|---|---|---|
| A28 aksi non-lokal · Benincasa–Dowker | 31 | 0,138 |
| U-Kriteria-Fase-Crumpled · Serangan-1 | 30 | 0,126 |
| U-CMB $n_s=5-d_s$ · Planck 2018 | 30 | 0,124 |
| U-Fraksi-Cacat-Kun · U-Taksonomi-Cacat | 79 | 0,122 |
| kun · himpunan kausal | 33 | 0,114 |

Komunitas terbesar (148 simpul) adalah gugus kode dan figur di sekitar `build_readme_assets.py`/`petajalan_gen.py`, dengan kerapatan 0,013; ia mengikat simpul, bukan teori.

**Tafsiran [penilaian].** Pusat gravitasi graf ada pada dua objek yang statusnya paling lemah secara fondasional: $K_{\rm skew}$ (tak dapat diturunkan dari graf tak berlabel) dan $d_s$/$\mathbb D$ (gugur). Tiga dari lima komunitas terpadat adalah jalur yang sudah gugur atau dicabut (A28, kriteria fase, CMB). Kepadatan di sana mencatat banyaknya kerja, bukan kekuatan klaim.

### 4.2 (7b) Jalur sepi

- **Derajat 1 di inti teori** [graf]: 603 simpul. Rinciannya 223 konjektur, 116 teorema, 101 uji, 38 definisi, 38 observabel, 33 utang, 20 modul, 7 entri neraca, dan 2 postulat. Entri neraca berderajat 1: A6, B1, B3, B5, C7, D5, dan satu lainnya. Contoh konjektur yatim: `konj_gse_absen` (prediksi kelas GSE absen), `konj_dekoherensi_n_minus_half`, dan `konj_l_sym_wilson_alami`.
- **Komunitas yang hanya tersambung lewat INFERRED** [graf]: **tidak ada**. Setiap komunitas punya sekurangnya satu relasi EXTRACTED ke luar.
- **Utang terbuka atau sebagian tanpa uji atau entri neraca bertetangga** [graf]: 18. Di antaranya: turunkan PSI V, U-Dosir-Kelahiran4D, U3 (basis pointer), trilema kategori-B, Waktu-b, U9 (gauge), U10, enam utang kosmologi (DM-emergen, DM-kontinum, DM-kuantitatif, Materi-w, Gaya-ext, Utang-kosmologi), U-Burnside, dan U-Literatur-Prop2-4. Dua utang yang paling menentukan fondasi, **turunkan PSI V** dan **trilema kategori-B**, sama-sama belum punya uji yang dirancang.

### 4.3 (7c) Tak tersambung

- **Komponen** [graf]: 4. Komponen utama memuat 2.864 simpul; tiga lainnya berukuran 1–2 dan seluruhnya kode: `build_graph3d.py` dengan `graph.json`, `uji_nonlokal_Nbesar.py` dengan keluarannya, dan `dinamika_J.py`.
- **Klaim hidup tanpa uji bertetangga** [graf]: 247 simpul konjektur atau entri neraca hidup yang tak punya tetangga berjenis uji. Tujuh di antaranya entri neraca: A10, A11, A18, A23 (teorema), serta C6, C7, D7. Dari 18 entri neraca sesudah pra-registrasi pertama, hanya **B21** yang tak bertetangga dengan simpul uji pra-registrasi [graf + dokumen: B21 berasal dari kajian-review §5.5, tanpa hash].
- **Uji tanpa klaim** [graf]: 35. Kebanyakan berupa uji validasi atau diagnosis (kalibrasi estimator, profil RAM, bit-identik PentMeshInt) dan uji fase lama (T0, T8b). Uji jam Uji 7–8 makalah PSI v1.0 tergolong di sini karena ia menguji objek, bukan klaim.
- **Modul tak dipakai uji mana pun** [graf]: 30 dari 62. Tiga di antaranya yatim (tak disebut dokumen mana pun): `build_graph3d.py`, `dinamika_J.py`, dan `uji_nonlokal_Nbesar.py`. Mesin inti `tifpy_*` justru tersambung ke uji, tetapi hanya lewat dokumen laporan (INFERRED).
- **Postulat yang tak menurunkan apa pun** [graf]: tidak ada di digraf derivasi (menurunkan, mendukung, kebalikan bersyarat_pada dan membutuhkan). Tanpa relasi `menurunkan` langsung: **PSI VI′**, P1, P2, dan P4. Turunan PSI VI hanya 3 simpul (jam relasional); turunan P4 hanya 4.
- **Observabel tanpa jalur dari postulat** [graf]: **68 dari 90**. Di antaranya: Koide $Q$, $\sin^2\theta_W$, tunda GRB, $\mathbb D$, $w$, rasio massa lepton, $G$, butir waktu Mandelstam–Tamm, cacah 16 fermion, dan $r_{AB}$. Sumbernya diperiksa sebelum menyimpulkan apa pun (aturan larangan 1). Ketiadaan jalur ini terjadi karena klaim-klaim tersebut bertumpu pada konstruksi yang **dipasang**: torus-4 Kuhn, roda-$C_3$ tiga-lubang, gugus gauge yang dipilih, dan foliasi CDT. Konstruksi itu tidak diturunkan dari PSI atau P1–P4. Register menyatakan hal yang sama untuk gauge ("gugus gauge dipilih, bukan diturunkan") dan 16 fermion ("torus-4 yang dipilih") [dokumen: `STATUS_KLAIM_v38`]. Untuk Koide, graf hanya mencatat `neraca_a13 —bersyarat_pada→ objek_tiga_lubang_z3`; jembatan dari bibit $K_4$ ke tiga-lubang belum ditulis di sumber mana pun yang dibaca.

### 4.4 (7d) Jalur postulat → observabel, sekuat mata rantai terlemah

Digraf derivasi: `menurunkan` dan `mendukung` searah; `bersyarat_pada` dan `membutuhkan` dibalik; `setara_dengan` dua arah. Ada 123 pasangan postulat–observabel yang punya jalur. Status terlemah di sepanjang jalurnya: konjektur 62, teorema 21, numerik internal 18, gugur 13, bersyarat postulat 4, dan tanpa simpul klaim 5. Pilihan wakil:

| observabel | jalur terpendek | mata rantai terlemah |
|---|---|---|
| $d_s$ | PSI V → kristal $K_4$ → $d_s$ (2,998) | — (tanpa simpul klaim; objek + observabel) |
| Pelanggaran Lorentz $\eta(\hat n)$ | PSI V → kristal $K_4$ → D13 → $\eta$ | konjektur (D13; $\ell$ bebas) |
| Dimensi intan kausal | PSI V → kristal $K_4$ → B26 → $d$ | **gugur** (B26) |
| Rasio front 1,018; eksponen $z$ | PSI VI′ → Grover → C10 → … | konjektur (C10, tidak buta) |
| Laju kerucut $v=1/\sqrt6$ | PSI VI′ → Grover → Lema 6 → $v$ | teorema, tetapi PSI VI′ sendiri kandidat |
| $n_s$ CMB | PSI V → kristal → $d_s$ → konj. $n_s=5-d_s$ → $n_s$ | konjektur (dan C1 bersyarat pada $\mathbb D$ gugur) |
| Batas Tsirelson $S$ | PSI I → SIG → $L_{\rm sym}$ → A1 → $S$ | teorema, ada mata rantai INFERRED (PSI I → SIG) |
| Cacah generasi | PSI I → SIG → $K_{\rm skew}$ → C3 → 3 | konjektur, **melewati $K_{\rm skew}$ ⟵ SIG yang INFERRED** |
| $\eta_B$ barion | PSI I → SIG → $K_{\rm skew}$ → A12 → $\eta_B$ | teorema di A12, tetapi melewati mata rantai $K_{\rm skew}$ yang sama |

**Tafsiran [penilaian].** Satu-satunya keluarga jalur yang turun dari postulat PSI tanpa mata rantai INFERRED adalah keluarga kristal $K_4$ (PSI III–V → Prop. 1 → kristal). Hanya $d_s=3$ yang sampai di ujungnya dengan status kuat. Semua jalur ke sektor CP, massa, dan generasi melewati $K_{\rm skew}$, dan mata rantai SIG → $K_{\rm skew}$ di graf adalah INFERRED. Teorema obstruksi-ekuivarians justru menyatakan bahwa mata rantai itu tak dapat diturunkan di kategori-A. Akibatnya, status "teorema" pada A12 dan A16 berlaku di dalam kategori-B, tetapi tidak membawa keterhubungan ke postulat.

### 4.5 (7e) Titik rapuh

Pada komponen inti terbesar ada 448 titik artikulasi dan 696 jembatan; 140 jembatan tidak berujung daun [graf]. Titik artikulasi dengan potongan terbesar: himpunan kausal (18 simpul terlepas bila dibuang), Dirac–Kähler torus-4 (14), U-Materi+ (14), $K_{\rm skew}$ (14), identitas thinning poset (14), $d_{MM}$ (13), A28 (13), dan A9 (12).

**Yang ikut runtuh bila sebuah simpul gugur** (keturunan di digraf derivasi; dihitung yang hidup saja):

| simpul | keturunan total | klaim hidup ikut runtuh |
|---|---|---|
| SIG | 150 | 101 |
| Prop. 2 (kiralitas $K_n$) | 62 | 49 |
| $L_{\rm sym}$ | 69 | 48 |
| PSI III | 60 | 48 |
| P3 (kovarian urutan-tumbuh) | 70 | 47 |
| PSI V | 57 | 46 |
| Prop. 1 ($K_4$) | 57 | 45 |
| kun | 64 | 43 |
| bibit $K_4$ / kristal $K_4$ | 53 / 51 | 42 / 42 |
| $K_{\rm skew}$ | 43 | 32 |
| $\mathbb D$ (sudah gugur) | 32 | **27** |
| CDT terfoliasi | 28 | 17 |
| jalan Grover $K_4$ | 16 | 13 |
| tiga-lubang $Z_3$ | 13 | 10 |

Angka untuk $\mathbb D$ bukan ramalan: simpul itu **sudah** gugur. Ke-27 klaim hidup di bawahnya adalah calon zombie (lihat 4.6). Untuk Prop. 2 angkanya tinggi karena jalur arah baru (PSI-0, PSI-K, keunikan, D14, konjektur spin-1) seluruhnya melewatinya. Proposisi ini berstatus teorema, jadi kerapuhannya rendah [penilaian].

### 4.6 (7f) Ketergantungan zombie

Jalur yang masih melewati simpul gugur atau tersalip tanpa relasi `menyalip` ke pengganti [graf; relasi berbukti file:bagian]:

| bergantung (hidup) | pada (gugur/tersalip) | relasi | sumber |
|---|---|---|---|
| C1 CMB $n_s=5-d_s$ | $\mathbb D$ | bersyarat_pada | neraca v38 C1 catatan v37 |
| C2 gerbang dinamik $\Delta\to0$ | $\mathbb D$ | bersyarat_pada | neraca v38 C2 catatan v37 |
| C4 $d_s\to4$ intrinsik | $\mathbb D$ | bersyarat_pada | neraca v38 C4 catatan v37 |
| D8 rasio tensor $n_t=-\mathbb D$ | $\mathbb D$ | bersyarat_pada | neraca v38 D8 catatan v37 |
| tilt tensor $n_t=-0{,}035$ | $\mathbb D$ | bersyarat_pada | `PSI-SIG_RasioTensor_dari_SIG.md` §6 |
| $\mathbb D\cdot2\pi\approx\delta$ (fase Koide) | $\mathbb D$ | bersyarat_pada | makalah v82 L1196 (§4.38g) |
| $w(z)$ evolusi lambat di sekitar $-1+\mathbb D/3$ | $\mathbb D$ | bersyarat_pada | makalah v82 L1118 (§4.38) |
| $K_{\rm skew}$ (objek) | "K_skew lahir dari graf" (gugur) | bersyarat_pada (INFERRED) | Daftar Utang k21 U11 adendum |
| uji CLIF | "K_skew-bivektor memilih signature" (gugur) | bersyarat_pada | `PSI-SIG_Tanggapan_KajianReview.md` §3.4 |
| konj. eksponen $\varepsilon_c=C/\sqrt{\bar dN}$ | konj. ETH varians lokal (tersalip) | bersyarat_pada | `PSI-SIG_R4c_teorema_epsc.md` §5 |
| utang: mesoskala $c$ dari prinsip | A28 (dicabut) | membutuhkan (INFERRED) | `PSI-SIG_KonfirmasiLeverN20k.md` §5 |
| U-K1 (lunas) | B8 (gugur) | membutuhkan | `PSI-SIG_Konstanta_Roadmap.md` §4 |

Dua ketergantungan lain punya pengganti dan bukan zombie: B2d (penggantinya B1′) dan $q$ dari $w$ (penggantinya bentuk Friedmann yang diturunkan).

**Bertentangan Lapis 2 ↔ Lapis 1** [graf + dokumen]: 64 relasi dari dokumen atau bagian makalah ke simpul Lapis 1. Sasaran terbanyak:

| sasaran | jumlah | contoh sumber |
|---|---|---|
| $\mathbb D$ (`obs_konstanta_idris_d`) | 19 | U-CMB-Penuh, U-FSS, Protokol Status-Derivasi, Peta Serangan SM |
| klaim $\mathbb D$ dan $n_s$ | 11 | — |
| A28 | 10 | `PSI-SIG_UjiStoneUniteritas`, `VonisPlateauN32k`, makalah §4.41d |
| A7 | 7 | — |
| A8, U-FSS | 3 per sasaran | — |
| A10, A18, A23 | 2 per sasaran | `Kajian_Teori_Idris_Derivasi_dan_Perbaikan` dan `Tanggapan_KajianReview` menyanggah status teoremanya; mis. contoh $K_4$ memberi $\Delta X\Delta P=0{,}7666$ untuk A10 |

Makalah v82 sendiri masih memuat $\mathbb D=0{,}035$ sebagai "dipertahankan" di §4.31, §4.34d, §4.37, §4.38, §4.38g, dan §5.4. Ia juga menulis "A28 LOLOS" di §4.41d dan "penyatuan 🟢 mapan" di §6.4. Ini sejalan dengan catatan `CLAUDE.md` repo: makalah-master belum diperbarui sejak v37.

### 4.7 (7g) Kandidat sambungan hilang — HIPOTESIS

Pasangan komunitas tanpa relasi langsung yang label simpulnya paling mirip (kosinus tf-idf atas istilah label). Sebelum dicatat, setiap kandidat dicek ke sumber (aturan larangan 1).

| # | komunitas A | komunitas B | kemiripan | cek sumber | label |
|---|---|---|---|---|---|
| 1 | CLIF-a ($\mathrm{Cl}^0\cong M_2(\mathbb C)$) | premis substrat $M_2(\mathbb C)\cong\mathbb C\otimes\mathbb H$ | 0,223 | sambungan **ada** di `PSI-SIG_CLIF_SignatureAljabar.md` (P1); dua subagen membuat simpul CLIF-a berbeda | **celah ekstraksi**, bukan celah teori |
| 2 | Naskah T3 Lindbladian | graf Ramanujan–Idris | 0,192 | keduanya dari `PSI-SIG_Analisis_Naskah6Terobosan.md` | celah ekstraksi |
| 3 | metrik spektral T8d (anisotropi) | graf Ramanujan–Idris dan metrik embedding | 0,189 | tak ada dokumen yang menyambungkan; Ramanujan hanya di dokumen naskah eksternal dan Rxx | **HIPOTESIS**: apakah ekspansi Ramanujan menjinakkan anisotropi metrik T8d? |
| 4 | U-Fraksi-Cacat-Kun ($b_1/N=3$) | gas-cacat Casimir+kurvatur² (U-DistribusiLubang) | 0,186 | `UFraksiCacatKun` dan `UTaksonomiCacat` tak menyebut gas-cacat (0 kemunculan) | **HIPOTESIS**: apakah hasil negatif gas-cacat membatasi subset cacat-Λ $f^*\le3$? Layak masuk antrean pra-registrasi |
| 5 | C3 rute Jarlskog | U-FSS/REFRAME-CMB | 0,179 | istilah bersama hanya kata label ("statik", "fss") | artefak leksikal; abaikan |
| 7 | D10 kuantisasi indeks-aksi $n$ | uji utang-akar (keadaan terikat di inti siklus) | 0,165 | sumber berbeda; D10 menyebut tangga $E_n$, utang-akar menyebut $q_i$ | **HIPOTESIS**: uji D10 dapat memakai keadaan terikat kun dari utang-akar sebagai objek |
| 12 | aturan tumbuh kausal naif | estimator Myrheim–Meyer | 0,147 | `PSI-SIG_Guichard_AturanKausal.md` menyebut Myrheim–Meyer 5 kali | celah ekstraksi |

Kandidat berlabel HIPOTESIS bukan temuan. Bila Pak Syams menilainya layak, langkah berikutnya adalah pra-registrasi, bukan klaim.

## 5. Keterbatasan

1. **Salinan Lapis 1.** Neraca v38 dan Daftar Utang k21 tidak dapat diunduh sebagai berkas dari Project. Keduanya direkonstruksi dari badan repo v37/k20 ditambah baris v38 (B26, B27, C10, D14) dan delta k21 yang disalin dari dokumen Project (`raw/lapis1/*`, ditandai di baris pertama). Cacah per kelas cocok dengan ringkasan v38. Enam dokumen Lapis 1 lainnya tidak disalin; isinya diekstrak manual setelah dibaca utuh.
2. **Lapis 2 berhenti di v37 (2 Des).** Dokumen Claude Science sesudahnya hanya ada bila sudah ada di Project (3 dokumen ditambahkan). Berkas pra-registrasi Desember (H-RW, memori lokal, keunikan, J1) tidak ada; simpul ujinya dibangun dari hash yang dikutip Lapis 1.
3. **Ekstraksi semantik oleh LLM.** Dua belas subagen membaca dokumen utuh dengan prompt yang sama. Uji sampel 40 relasi EXTRACTED non-rujukan: label kedua ujung muncul di berkas sumber yang dikutip (40/40; uji kemunculan istilah, bukan uji kebenaran relasi). Pemeriksaan manual atas 8 relasi tidak menemukan relasi yang salah arah. Ke-531 relasi INFERRED belum diperiksa satu per satu.
4. **Satu kesalahan proses diperbaiki.** Di tengah ekstraksi, kamus ID sempat tertimpa tanpa simpul kurasi selama sekitar 7 menit. Kamus dipulihkan, dan semua batch divalidasi ulang terhadap kamus gabungan (12/12 lolos). Satu simpul ganda (`teori_cdt` di batch 11) dibuang.
5. **Relasi dari pola.** Sebagian relasi `bersyarat_pada` dari entri neraca ke objek (mis. $L_{\rm sym}$, kun, torus-4) dan rujukan kode neraca di teks makalah/utang dicari dengan pola teks (atribut `metode`). Kode yang bertabrakan (A1, A2, B1, B2, C1, D1) dikecualikan.
6. **Satu relasi per pasangan.** Graphify membangun DiGraph sederhana, sehingga relasi kedua antara pasangan yang sama tersimpan di `relasi_lain`, bukan sebagai sisi.
7. **Status utang** k21 dibaca dengan aturan kata kunci, lalu 15 dikoreksi manual. Beberapa status masih dapat dibantah.
8. **Cacah adalah cacah label.** Betweenness, derajat, dan komunitas bergantung pada kerapatan penulisan dokumen: topik yang banyak ditulis tampak sentral.

## 6. Usulan (belum dijahit; keputusan Pak Syams)

1. Turunkan status C1, C2, C4, D8 dan konjektur yang bersandar pada $\mathbb D$, atau beri mereka penanda tersalip sebagian yang eksplisit menyebut A8 (§4.6).
2. Jadikan "dari mana $K_{\rm skew}$" (trilema kategori-B) dan "turunkan PSI V" utang tertulis dengan titik gugur, karena keduanya menanggung bagian terbesar graf (§4.4–4.5) dan belum punya uji (§4.2).
3. Perbarui teks makalah v82 di bagian yang bertentangan dengan neraca v38 (§4.6), sesuai aturan kerja 4.
4. Pertimbangkan pra-registrasi untuk kandidat 4.7 no. 4 (gas-cacat × fraksi cacat-Λ), bila arc massa tidak jadi dibekukan.
5. Tulis jembatan bibit $K_4$ → konstruksi yang kini dipasang (torus-4, tiga-lubang, gugus gauge), atau nyatakan secara eksplisit di register bahwa itu masukan (§4.3).

## Rujukan yang dipakai

Dokumen master dan dokumen temuan disebut per baris di tabel (file:bagian). Perangkat lunak: Graphify 0.9.129 (`graphifyy`), NetworkX 3.4, vis-network 9.1.6. Data graf: `graph.json`, `GRAPH_REPORT.md`, `analisis.json`, `gerbang.json` (artefak "Peta Teori Idris I" dan berkas kerja sesi ini).
