# Telaah graf pengetahuan Teori Idris I — diagnosis stagnasi dan usulan arah

*10 Desember 2026. Usulan, belum dijahit ke Daftar Utang, neraca, atau register status klaim. Keputusan membekukan atau membuka utang ada pada Pak Syams.*

## Abstrak

Graf pengetahuan program (884 node, 1.886 relasi, 61 komunitas) dibangun dengan Graphify dari dokumen master per 10 Desember 2026. Telaah ini membaca tiga hal dari graf itu: di mana uji berisiko dijalankan, klaim mana yang masih bertumpu pada fondasi yang sudah gugur, dan bagaimana klaster arah baru tersambung ke yang lama. Temuan utama: ke-18 entri neraca sesudah pra-registrasi pertama jatuh di lima area saja, sedangkan klaster yang seluruhnya berstatus lolos (khiralitas, gauge, materi) tidak memuat satu pun uji sesudah pra-registrasi. Status lolos di sana berarti belum diserang, bukan sudah teruji. Diusulkan satu rantai kerja sempit (kristal $K_4$ → jalan kuantum → persamaan Weyl → D13) dan pembekuan enam jalur lama.

## 1. Bahan dan cara

- **Korpus:** makalah v82 (utuh), Daftar Utang k21 dan neraca v38 (salinan ringkas: nama entri, status, dan angka kunci dipertahankan), STATUS_KLAIM v38, Rangkuman Sesi 10 Desember, PSI v1.1, PSI-0, Instruksi Project, dan generator papan skor.
- **Graf:** artefak "Peta Teori Idris I"; berkas `graph.json` dan `GRAPH_REPORT.md`. Relasi: 1.632 tersurat di dokumen, 253 inferensi model, 1 ambigu.
- **Status node** diambil dari label dokumen sendiri; status entri neraca selalu dari neraca v38.
- **Dibaca di luar graf:** `Telaah_Teori_Terdekat.md` dan pembaruan Daftar Utang (U-Weyl-BCC, status U-Literatur-Prop2-4), karena keduanya masuk sesudah graf dibangun.

Setiap temuan di bawah diberi tanda sumber: **[graf]** terhitung dari graf, **[dokumen]** tersurat di dokumen master, **[penilaian]** tafsiran penelaah.

## 2. Temuan

### T1. Uji berisiko terkumpul di lima area; klaster hijau belum pernah diserang [graf + dokumen]

Sebaran ke-18 entri neraca sesudah pra-registrasi pertama (30 Juli 2026):

| area | entri | hasil |
|---|---|---|
| kelahiran dan seleksi 4D | B19, B20, B21, B22, B27 | 5 gugur |
| panah waktu dan $K_{\rm skew}$ | B23, B24, B25, C9 | 3 gugur, 1 aktif (tak terputuskan) |
| fondasi analitik | B16, B17, B18 | 3 gugur |
| spektrum massa | B14, B15 | 2 gugur |
| arah baru | B26, C10, D13, D14 | 1 gugur, 1 aktif (sebagian), 1 belum, 1 sebagian |

Jumlah: 14 gugur, 2 aktif, 1 belum, 1 sebagian; tak satu pun lolos.

Klaster yang entri neracanya seluruhnya lolos tidak memuat entri sesudah pra-registrasi: khiralitas dan anomali Hodge (A17–A22), gaya gauge (A9, A23), materi, gravitasi entropik. STATUS_KLAIM menggolongkan isinya sebagai teorema menurut konstruksi atau numerik internal.

### T2. Angka 4 dan angka 3 generasi adalah sasaran yang paling sering gugur [graf + dokumen]

Dua klaim menerima relasi "menggugurkan" terbanyak, masing-masing empat: ruang-waktu 4D dari graf informasi (A8, A27, B19, B20; ditambah A28 dicabut) dan tiga generasi (B9, B10, B14, B15). Keluarga mekanisme seleksi dimensi yang sudah tertutup: aliran dan fungsional statik (B2–B6, no-go A25), aksi lokal (A27), aksi non-lokal dengan target terpasang (A28), mesin kun (B19, B20), konstruksi HC-M (B21, B22), dan grup penutup (B27).

### T3. Fondasi yang gugur masih menanggung klaim hidup [graf]

Tiga belas node bergantung pada Konstanta Idris $\mathbb D$ (gugur, A8). Empat masih berstatus aktif: C1, C2, relasi densitas $\rho_\Lambda$, dan tilt tensor $n_t=-\mathbb D$. Dua berstatus lolos: bias prosedur FSS dan peras $L=20$. Papan skor sembilan pilar hanya bertetangga dengan node berstatus lunas dan tidak terhubung ke entri neraca; register sudah menyatakan papan itu tak boleh dikutip.

### T4. Sektor CP, massa, dan khiralitas bertumpu pada satu dekorasi [graf + dokumen]

Sembilan belas node bergantung pada $K_{\rm skew}$: 10 lolos, 1 teorema, 3 sebagian. Isinya antara lain uji inti Sakharov, bariogenesis, G-1 Jarlskog, khiralitas dari cacat, khiral netto, R4c, dan teorema tiga massa lepton. Menurut obstruksi-ekuivarians (8 September 2026), dimensi ruang skew-invarian pada benih $K_6$ adalah 0 dari 15, sehingga $K_{\rm skew}$ tidak dapat lahir dari graf tak berlabel. Satu-satunya uji sesudah pra-registrasi yang menyentuhnya (KMR1) memberi satu gugur (B24) dan satu tak terputuskan (C9).

### T5. Program terlalu lebar [graf]

Graf memuat 104 node utang: 58 lunas, 28 terbuka, 9 sebagian. Utang terbuka tersebar di sembilan pilar; tujuh di antaranya di kosmologi (U-DM-emergen, U-DM-kontinum, U-DM-kuantitatif, U-Materi-w, U-Gaya-ext, U-Horizon-dinamik, U-r-tensor).

### T6. Klaster arah baru rapat di dalam, tipis ke luar [graf]

Di antara klaster berisi 15 node atau lebih, kohesi tertinggi dipegang H-RW (0,26); bibit $K_4$ (0,21) dan no-go B27 (0,20) berada di urutan ketiga dan keempat. Kelima klaster arah baru (80 node) hanya punya 43 relasi ke luar, sebagian besar ke dokumen buku-besar (Daftar Utang, neraca, register), bukan ke isi makalah.

## 3. Diagnosis [penilaian]

Stagnasi bukan karena kurang kerja, melainkan karena empat pola:

1. Hasil positif lama adalah penurunan ulang struktur yang sudah dikenal dengan masukan yang dipilih; begitu uji dibekukan lebih dulu, tak ada yang lolos (T1).
2. Angka 4 dikejar berulang lewat mekanisme sekeluarga, beberapa dengan target terpasang (T2).
3. Klaim turunan tidak ikut diturunkan statusnya ketika fondasinya gugur (T3, T4).
4. Sasaran selebar seluruh alam membuat tak satu pun rantai selesai sampai data (T5).

Enam keluarga yang gagal bukan bukti bahwa 4D dari graf mustahil; itu alasan cukup untuk berhenti sampai ada mekanisme berjenis lain.

## 4. Usulan arah

### 4.1 Satu rantai kerja

kristal $K_4$ → jalan kuantum (H-RW) → persamaan Weyl (U-Weyl-BCC) → D13 dengan $\ell$ diturunkan

- **U-Weyl-BCC** [dokumen] menyambungkan bibit ke hasil mapan program D'Ariano–Perinotti. Kedua cabang informatif: tereduksi berarti tersambung; tidak tereduksi berarti ada kandidat ramalan pembeda.
- **D13** [dokumen] satu-satunya entri hidup yang berhadapan dengan data; kekurangannya satu parameter bebas $\ell$.
- **Penyeimbang** [dokumen + penilaian]: kebaruan matematis tipis (Sunada 2008; menu jalur grup adalah penerapan Bass–Guivarc'h). Dimensi $1{+}3$ dari jalan balistik di kisi 3D bukan taruhan besar; yang berisiko adalah isotropi dan reduksi ke Weyl.

### 4.2 Yang perlu dikaji lebih dalam

| usulan | isi | titik gugur yang harus dibekukan dulu |
|---|---|---|
| menurunkan PSI V | angka 3 sepenuhnya bergantung padanya; 11 node bertumpu di sana | belum dirumuskan |
| asal orientasi (trilema kategori-B) | putuskan di tingkat postulat dari mana panah waktu dan CP berasal; pertanyaan uji: dapatkah kiralitas kristal $K_4$ menggantikan $K_{\rm skew}$? Nielsen–Ninomiya menghadang | belum dirumuskan |
| U-Isotropi-Adil | estimator front yang sama untuk kedua pembanding | sudah di Daftar Utang |
| U-Enumerasi-Keunikan | enumerasi lengkap graf inti kecil (D14) | sudah di Daftar Utang |
| menurunkan $\ell$ untuk D13 | menjadikan D13 dapat gagal | $\ell>\ell_{\max}$ polarisasi |

Dua baris pertama dan baris terakhir belum ada di Daftar Utang; pertanyaan kiralitas menggantikan $K_{\rm skew}$ adalah inferensi penelaah, belum diuji.

### 4.3 Yang diusulkan dibekukan

Dibekukan dengan penanda dan alasan, tidak dihapus (aturan 3).

| jalur | alasan |
|---|---|
| CDT, $L=20$, U-Tangga-FSS-Dinamik-Fisis, U-Kriteria-Fase-Crumpled | tujuannya, $n_s=5-d_s$, tertolak data di kedua cabang dilema C1; U-Tangga-FSS masih berlabel "langkah berikut langsung" |
| seleksi 4D lewat aksi dan mesin kun (D12, U-Dosir-Kelahiran4D) | enam keluarga tertutup (T2) |
| arc spektrum massa: garis tunneling, tiga jangkar, $\Lambda$–neutrino (D9, D10) | uji bebas parameter gugur (B14, B15); sisanya pencocokan |
| tujuh utang kosmologi (T5) | bertumpu pada fondasi yang gugur; dibuka lagi bila substrat ruang-waktu ada |
| papan skor sembilan pilar | tidak diturunkan dari neraca; diganti keluaran `papan_skor_neraca_gen.py` |
| label lolos pada sektor $K_{\rm skew}$ (T4) | diturunkan ke "bersyarat kategori-B" di register |

## 5. Batas telaah

- Graf adalah alat navigasi, bukan bukti. Angka di T1–T6 adalah cacah atas label dokumen, bukan hasil uji fisika.
- Neraca dan Daftar Utang masuk korpus sebagai salinan ringkas; cacah utang lunas dan terbuka (T5) mengikuti salinan itu.
- Ke-253 relasi inferensi belum diperiksa satu per satu; cacah kebergantungan di T3 dan T4 dapat bergeser sedikit bila diperiksa.
- Kode T4, T6, T8 dipakai dua seri uji; di graf keduanya dipisahkan dengan label "(fase-SIG lama)".
- Makalah D'Ariano dan Sunada tidak dibaca penelaah; dirujuk lewat `Telaah_Teori_Terdekat.md`.

## 6. Rujukan yang dipakai

- `claude/PSI-SIG_Daftar_Falsifikasi_v38.md`
- `claude/STATUS_KLAIM_v38.md`
- `claude/PSI-SIG_Daftar_Utang_ToE_k21.md`
- `claude/Teori_Idris_Makalah_v82.md`
- `claude/Rangkuman_Sesi_2026-12-10.md`
- `claude/PSI_v1.1_Usulan_Revisi_Postulat.md`
- `claude/PSI-0_Kiralitas_Graf_Lengkap.md`
- `claude/Telaah_Teori_Terdekat.md`
- Graf: artefak "Peta Teori Idris I", `graph.json`, `GRAPH_REPORT.md` (Graphify 0.9.129)
