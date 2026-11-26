# Lampiran — Rujukan Matematis per Postulat

Nov 3, 2026 · @Syamsuddin Ideris

Lampiran ini memetakan sembilan rujukan dari Darij Grinberg, *An Introduction to Graph Theory* (versi 7 Juni 2025, arXiv, 454 hal.) ke postulat dan pilar Teori Idris. Berkas yang ditelaah berjudul "Advanced Graph Theory", tetapi isinya adalah buku Grinberg tersebut; sitasi memakai judul aslinya.

## Keterangan sumber dan cara membaca

Buku Grinberg adalah teks kombinatorik, bukan teori graf spektral. Ia mendukung **lapisan substrat** PSI: bahwa geometri, metrik, arah, dan batas informasi dapat tumbuh dari relasi murni. Ia tidak memuat spektrum Laplacian, entropi, atau dimensi spektral; batas itu dinyatakan pada tiap rujukan dan dirangkum di bagian akhir.

Nomor teorema dan halaman di bawah sudah dicocokkan langsung dengan teks PDF. Kolom "Kekuatan dukungan" memakai tiga tingkat: **Formal** (teorema langsung memformalkan klaim), **Struktural** (memberi bahasa dan mekanisme baku, derivasi fisis masih harus dibangun), **Motivasi** (ilustrasi filosofis, cocok untuk bab pengantar).

## Tabel ringkas: postulat Teori Idris → rujukan Grinberg

| Kode | Postulat / pilar Teori Idris | Rujukan di Grinberg | Hal. | Kekuatan |
| --- | --- | --- | --- | --- |
| R1 | PSI: informasi = distingsi + relasi sebagai primitif | Def. 2.1.1 (graf sederhana sebagai pasangan (V, E)); Def. 3.1.1 (multigraf) | 9–10; 77 | Formal |
| R2 | P2 buta-latar: observabel invarian terhadap penamaan | Def. 2.5.1 (isomorfisme graf); Rem. 4.5.11 (matriks ketetanggaan menentukan graf) | 26; 121 | Formal |
| R3 | Metrik emergent: jarak turunan dari adjacency | Def. 5.5.1 (jarak), Rem. 5.5.3 (aksioma metrik), §5.5.2–5.5.3 (eksentrisitas, pusat) | 182–193 | Formal |
| R4 | It from bit / seleksi dimensi (K10) | Def. 2.14.7 (hypercube Q\_n), §2.14.5 (produk Kartesius G × H) | 71–75 | Struktural |
| R5 | Dinamika walk dari relasi (jembatan ke aljabar linear) | Thm. 4.5.10 (C^k menghitung walk panjang k) | 120–124 | Formal |
| R6 | Laplacian sebagai operator fundamental; random walk pra-geometris | Def. 5.14.4, Thm. 5.14.7 (Matrix-Tree), Thm. 5.18.1 (harmonic vector), Thm. 5.19.7, Cor. 5.19.9 (steady state Markov) | 229–231; 275; 287–289 | Struktural |
| R7 | Kausalitas dari arah arc; struktur mirip horizon | Bab 4 digraf; Def. 4.6.13 (sink component); §4.6.1 komponen kuat | 105–130 | Struktural |
| R8 | Batas aliran informasi lintas sekat | Thm. 9.4.3 (max-flow-min-cut); Thm. 10.1.6 (arc-Menger) | 379–389; 392–426 | Struktural |
| R9 | Keteraturan tak terhindarkan dari ukuran | Prop. 2.3.1 (Ramsey R(3,3) = 6) | 14–18 | Motivasi |

## Rincian per rujukan

### R1 — Relasi murni sebagai primitif (Def. 2.1.1, hal. 9–10; Def. 3.1.1, hal. 77)

**Pernyataan.** Graf sederhana adalah pasangan (V, E) dengan V himpunan berhingga dan E ⊆ P₂(V). Grinberg menegaskan tujuan graf adalah mengodekan relasi biner, simetris, irrefleksif pada himpunan berhingga. Multigraf (Def. 3.1.1) melonggarkan ini ke relasi berganda dan loop.

**Mendukung.** Formalisasi paling telanjang dari isi PSI: "distingsi" = elemen V, "relasi" = elemen E. Tidak ada koordinat, tidak ada ruang latar, tidak ada bobot yang dipostulatkan. Cocok dikutip di bab definisi substrat SIG sebagai titik nol sebelum struktur Hilbert ditambahkan.

**Batas.** Grinberg membatasi V berhingga (hal. 10). Jika SIG memerlukan graf tak hingga atau limit Benjamini–Schramm, rujukan ini hanya untuk kasus berhingga; limitnya harus dirujuk ke sumber lain.

### R2 — Buta-latar / invariansi isomorfisme (Def. 2.5.1, hal. 26; Rem. 4.5.11, hal. 121)

**Pernyataan.** Isomorfisme graf adalah bijeksi φ: V(G) → V(H) yang mempertahankan ketetanggaan: uv ∈ E(G) ⇔ φ(u)φ(v) ∈ E(H). Remark 4.5.11 menambahkan bahwa matriks ketetanggaan menentukan multidigraf hingga identitas arc.

**Mendukung.** Pilar P2 menuntut setiap observabel invarian terhadap penamaan simpul. Def. 2.5.1 adalah rumusan baku invariansi itu, dan seluruh teorema buku ini otomatis memenuhinya. Ini bahan untuk menunjukkan bahwa "fisika tanpa latar" adalah cara kerja normal matematika graf, bukan asumsi eksotis.

**Batas.** Invariansi isomorfisme adalah syarat perlu P2, bukan syarat cukup untuk independensi latar dalam arti relativitas umum (difeomorfisme). Jangan disamakan tanpa argumen tambahan.

### R3 — Metrik emergent (Def. 5.5.1 dan Rem. 5.5.3, hal. 182–183; §5.5.2–5.5.3, hal. 184–193)

**Pernyataan.** Jarak d(u, v) didefinisikan sebagai panjang terpendek lintasan dari u ke v (∞ bila tak ada). Remark 5.5.3 menyatakan jarak ini memenuhi aturan yang diharapkan dari fungsi jarak (metrik). Lanjutannya mendefinisikan eksentrisitas, pusat graf, dan membuktikan pusat pohon terdiri dari satu atau dua simpul bertetangga.

**Mendukung.** Klaim PSI bahwa jarak bukan primitif melainkan turunan dari adjacency. Di sini itu bukan analogi: metrik dibuktikan muncul dari relasi saja. Struktur geometris tingkat lanjut (pusat, radius, diameter) ikut muncul tanpa tambahan apa pun.

**Batas.** Metrik graf adalah metrik diskret bernilai bulat. Jalan menuju metrik Lorentz (tanda metrik, kerucut cahaya) tidak ada di buku ini dan tetap merupakan beban pembuktian Teori Idris.

### R4 — It from bit dan komposisi dimensi (Def. 2.14.7, hal. 71; §2.14.5, hal. 73–75)

**Pernyataan.** Hypercube Q\_n: simpul = bitstring panjang n, tetangga = beda tepat satu bit. Produk Kartesius G × H: simpul (v, w), tepi mengikuti tepi G pada koordinat pertama atau tepi H pada koordinat kedua. Q\_n adalah produk Kartesius n salinan P₂.

**Mendukung.** Q\_n adalah "it from bit" secara literal: n bit menghasilkan objek yang jarak grafnya sama dengan jarak Hamming dan berperilaku seperti ruang berdimensi n. Produk Kartesius memberi mekanisme baku dimensi bertambah lewat komposisi relasi. Relevan sebagai bahasa untuk konjektur seleksi dimensi (K10).

**Batas.** Grinberg memakai konstruksi ini hanya untuk lintasan Hamilton (Thm. 2.14.9). Klaim "dimensi" Q\_n harus Pak Syams definisikan sendiri (mis. lewat pertumbuhan bola atau dimensi spektral); buku tidak mendefinisikannya.

### R5 — Walk dan matriks ketetanggaan (Thm. 4.5.10, hal. 120–124)

**Pernyataan.** Untuk multidigraf dengan matriks ketetanggaan C, entri (C^k)ᵢⱼ sama dengan jumlah walk panjang k dari i ke j.

**Mendukung.** Jembatan pertama dari informasi relasional ke aljabar linear, yaitu titik masuk SIG. Seluruh dinamika walk termuat dalam satu matriks yang invarian isomorfisme (lihat R2). Bagian 4.5.6 (bidirectionalization) menunjukkan hubungan graf tak berarah dan berarah pada tingkat matriks.

**Batas.** Buku berhenti pada pangkat matriks; eigenvalue, trace, dan fungsi generating walk tidak dibahas.

### R6 — Laplacian dan dinamika pra-geometris (Def. 5.14.4, hal. 229; Thm. 5.14.7, hal. 231; Thm. 5.18.1, hal. 275; Thm. 5.19.7 dan Cor. 5.19.9, hal. 287–289)

**Pernyataan.** Laplacian Lᵢⱼ = deg⁺(i)·\[i = j\] − aᵢⱼ. Matrix-Tree Theorem: jumlah arborescence rentang berakar ke r = det(L dengan baris dan kolom r dihapus). Harmonic vector theorem: vektor baris (τ(D,1), …, τ(D,n)) memenuhi fL = 0. Versi berbobot (Thm. 5.19.7) memberi Cor. 5.19.9: keadaan tunak matriks stokastik dihitung dari arborescence berbobot.

**Mendukung.** Bagian yang paling dekat dengan SIG. Satu operator menghitung struktur global (pohon rentang) dan dinamika (steady state random walk) sekaligus. Ini mendukung pilar "random walk sebagai dinamika pra-geometris" dan memberi landasan kombinatorik bagi klaim bahwa Laplacian adalah operator informasi fundamental, bukan sekadar alat.

**Batas.** Hanya determinan, nullspace kiri, dan rank yang dibahas. Spektrum penuh, Laplacian ternormalisasi, dan heat kernel (yang diperlukan dimensi spektral tifpy) tidak ada.

### R7 — Arah, konektivitas kuat, dan sink component (Bab 4, hal. 105–130; Def. 4.6.13, hal. 128)

**Pernyataan.** Digraf dan multidigraf; komponen kuat (saling capai dua arah) dan lemah; sink component = komponen kuat tanpa arc keluar. Exercise 4.8: komponen kuat = komponen lemah iff tiap arc ada dalam suatu siklus.

**Mendukung.** Jika kausalitas Teori Idris dibangun dari arah arc, bab ini memberi bahasa baku: komponen kuat sebagai daerah saling-capai, sink component sebagai struktur yang menyerupai horizon (bisa dimasuki, tidak bisa ditinggalkan). Toposort (§4.5.4, hal. 119–120) memberi versi diskret dari "waktu sebagai urutan parsial".

**Batas.** Analogi struktural. Tidak ada klaim fisis di buku; kesamaan sink component dengan horizon peristiwa harus dibuktikan dalam kerangka SIG, bukan dikutip.

### R8 — Batas aliran informasi (Thm. 9.4.3, hal. 379–389; Thm. 10.1.6, hal. 392–426)

**Pernyataan.** Max-flow-min-cut: nilai aliran maksimum = kapasitas potongan minimum. Arc-Menger: jumlah maksimum lintasan s–t yang saling lepas arc = ukuran minimum pemisah arc s–t. Versi tepi dan simpul untuk graf tak berarah menyusul (§10.1.2–10.1.4).

**Mendukung.** Teorema "batas sekat" diskret: berapa pun yang bisa mengalir lewat suatu daerah dibatasi oleh ukuran batasnya. Ini rujukan alami bila Pak Syams ingin memformalkan sesuatu yang berkedudukan seperti batas entropi area atau prinsip holografik di atas graf.

**Batas.** Kapasitas di sini bilangan bulat yang diberikan, bukan entropi. Hubungan kapasitas potongan dengan entropi von Neumann atau luas permukaan tidak ada di buku dan harus Pak Syams turunkan.

### R9 — Ramsey R(3,3) = 6 (Prop. 2.3.1, hal. 14–18)

**Pernyataan.** Setiap graf dengan ≥ 6 simpul memuat segitiga atau tiga simpul yang saling tidak bertetangga.

**Mendukung.** Struktur muncul dari ukuran, tanpa aturan tambahan. Argumen kecil yang kuat untuk bab motivasi: keteraturan bukan sesuatu yang harus dipostulatkan di atas informasi, melainkan tak terhindarkan begitu informasi cukup banyak.

**Batas.** Motivasi filosofis saja. Jangan dipakai sebagai argumen teknis untuk emergensi geometri.

## Yang tidak dimuat buku ini

Untuk klaim Teori Idris di bawah, Grinberg tidak bisa dikutip; rujukan pengganti yang lazim dicantumkan di kolom kanan (belum diverifikasi halaman per halaman, berbeda dengan tabel R1–R9).

| Kebutuhan Teori Idris | Status di Grinberg | Rujukan pengganti yang lazim |
| --- | --- | --- |
| Spektrum dan eigenvalue Laplacian, Laplacian ternormalisasi | Tidak ada | Chung, *Spectral Graph Theory* (1997); Brouwer & Haemers, *Spectra of Graphs* (2012) |
| Dimensi spektral, heat kernel, return probability | Tidak ada | Chung (bab heat kernel); literatur CDT/causal sets untuk dimensi spektral |
| Graf ekspander dan Ramanujan | Tidak ada | Hoory, Linial & Wigderson, *Expander graphs and their applications* (2006) |
| Hodge Laplacian diskret, kompleks simplisial | Tidak ada | Lim, *Hodge Laplacians on graphs* (2020) |
| Entropi (Shannon, von Neumann) pada graf | Tidak ada | Braunstein, Ghosh & Severini (2006); Cover & Thomas untuk dasar |
| Hipergraf dan struktur Hilbert lokal | Tidak ada | Bretto, *Hypergraph Theory* (2013); Connes untuk spectral triple |
| Limit graf tak hingga (Benjamini–Schramm) | V dibatasi berhingga (hal. 10) | Lovász, *Large Networks and Graph Limits* (2012) |

## Cara sitasi

Entri daftar pustaka:

```markdown
Grinberg, D. (2025). *An Introduction to Graph Theory* (versi 7 Juni 2025). arXiv:2308.04512.
```

Sitasi dalam teks memakai nomor teorema, bukan hanya halaman, karena buku ini berversi dan halaman dapat bergeser. Contoh: "(Grinberg 2025, Thm. 5.18.1)". Nomor halaman dalam lampiran ini mengacu pada versi 7 Juni 2025.

Saran penempatan di naskah: R1–R3 di bab definisi substrat (Bab 2), R5–R6 di bab SIG dan operator, R4 dan R7–R8 di bab emergensi (dimensi, kausalitas, batas), R9 di Bab 1 motivasi.
