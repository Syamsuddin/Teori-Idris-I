# PIAGAM PROYEK — X-Propulsion
**Propulsi wahana antariksa tanpa propelan dengan energi listrik sebagai satu-satunya konsumsi**

Status: Fase 0 (piagam dan saringan awal) — dibuat 2026-10-31.
Riwayat: proyek X-Propulsion terdahulu (jalur informasi/Landauer, selesai 2026-08) **diarsipkan**; naskahnya tetap dapat dirujuk: [naskah_x_propulsion.md]({{artifact:69640687-aaaf-4e74-9f2a-9fbb51f32236}}). Dari arsip itu diwarisi satu hasil: teorema F_max = P/c untuk wahana yang hanya memancarkan energi.

## 1. Pertanyaan riset
Adakah sistem propulsi yang konsumsinya **hanya energi listrik** (massa wahana konstan, tanpa propelan) dan mampu menggantikan roket kimia pada misi kargo Bumi→Mars? Jika ada, di mana batas fisisnya? Jika tidak ada, apa yang membuatnya gugur?

## 2. Definisi operasional (dibekukan)
- **Tanpa propelan:** dm/dt = 0 selama misi; tidak ada massa yang dilontarkan (degradasi material diabaikan).
- **Energi listrik** boleh dibangkitkan di wahana (surya/nuklir) atau **dipancarkan dari luar** (berkas). Untuk berkas, infrastrukturnya dihitung terpisah.
- **Segmen acuan:** transfer heliosentris koplanar dari orbit Bumi (1 AU, C3 = 0) ke orbit Mars (1,523679 AU, v∞ = 0, rendezvous). Peluncuran dari permukaan dan lepas dari magnetosfer Bumi berada **di luar segmen acuan**. Bagian ini dicatat jujur sebagai celah: belum ada sistem tanpa propelan yang bisa menggantikannya.
- Konvensi: tahun = 365,25 hari (Julian); GM☉ = 1,32712440018e20 m³/s²; AU = 1,495978707e11 m.

## 3. Hukum pembatas: buku besar momentum
Setiap kandidat wajib menunjuk ke mana momentumnya dibuang:
| Kelas | Penampung momentum | Batas gaya per daya |
|---|---|---|
| B (radiasi sendiri) | foton yang dipancarkan wahana | F/P ≤ 1/c = 3,336e-9 N/W |
| B′ (berkas eksternal) | berkas dari stasiun, dipantulkan | F/P ≤ 2/c (per watt berkas) |
| C (medium luar) | plasma angin surya, medan/ionosfer planet | tidak dibatasi 1/c; dibatasi tekanan medium × luas efektif |
| X (tanpa penampung) | tidak ada | **terlarang** oleh kekekalan momentum |

## 4. Kriteria titik-gagal (DIBEKUKAN sebelum perhitungan)
- **F1 Buku besar momentum:** penampung momentum harus disebut eksplisit dan kuantitatif. Jika tidak → GUGUR.
- **F2 Bukti eksperimen:** mekanisme kopling momentum harus pernah terukur (lab atau ruang angkasa). Kandidat yang hanya bersandar pada simulasi diberi status BELUM-TERUJI: tidak gugur, tetapi tidak boleh berstatus "lolos penuh".
- **F3 Kinerja misi:** rendezvous Bumi→Mars dalam **T ≤ 3 tahun** dengan **fraksi muatan ≥ 0.2815**. Ambang ini adalah fraksi non-propelan ideal roket kimia LOX/LH2 (Isp 450 s) pada segmen yang sama. Lintasan harus dihitung dengan hukum dorong f(r), kendala arah, dan model massa bersumber.
- **F4 Penutupan anggaran daya:** daya yang dibutuhkan sepanjang lintasan harus tersedia dari sumber yang dinyatakan (massa sumber daya masuk F3). Untuk berkas, aperture dan jarak harus dihitung.
- **F5 Lingkungan operasi:** mekanisme harus bekerja di seluruh wilayah yang dilalui. Contohnya, kelas C gagal di dalam magnetosfer.
- **F6 Kendali arah:** kerucut arah dorong harus cukup untuk rendezvous. Kendala ini wajib masuk ke optimasi lintasan, bukan diasumsikan bebas.

## 5. Saringan Fase 0 (syarat perlu, bukan syarat cukup)
Kebutuhan dasar segmen acuan:
- Hohmann impulsif: Δv = 2.945 + 2.649 = **5.594 km/s**, waktu tempuh 258.9 hari.
- Kimia LOX/LH2: rasio massa 3.552, fraksi propelan ideal **0.7185**.
- Dorong kecil kontinu (Edelbaum koplanar): Δv ≈ v₁ − v₂ = **5.655 km/s**.

Percepatan konstan minimum a ≥ Δv/T adalah syarat perlu. Untuk kelas B, a = α/c dengan α = P/m (W/kg seluruh wahana):

| T (tahun) | a_min (mm/s²) | α perlu, foton (W/kg) | α perlu, radiator terarah 2/3 (W/kg) |
|---|---|---|---|
| 1 | 0.1792 | 5.372e+04 | 8.059e+04 |
| 2 | 0.0896 | 2.686e+04 | 4.029e+04 |
| 3 | 0.0597 | 1.791e+04 | 2.686e+04 |

**Vonis B1:** GUGUR-F3, bahkan pada tingkat syarat perlu. Dengan asumsi α = 1000 W/kg untuk seluruh wahana (sengaja murah hati), kekurangannya tetap 18× pada T = 3 tahun. Hasil ini konsisten dengan teorema F_max = P/c warisan arsip.

**Pembanding kelas C:** E-sail memberi orde 1 N per kW pada 1 AU (Janhunen dkk.), yaitu F/P ≈ 1e-3 N/W, sekitar 3.0e+05× batas foton. Hal ini mungkin karena momentum diambil dari angin surya, bukan dari energi listrik itu sendiri. Listrik hanya "membuka katup" (menjaga tegangan kawat).

**B2 (berkas):** energi berkas minimum untuk memberi Δv 3 km/s pada wahana 10 t dengan reflektor sempurna adalah 4.497e+15 J (1.249 TWh). Ini belum termasuk efisiensi laser, divergensi berkas, dan pengereman di Mars.

Tabel lengkap: saringan_fase0_X-Propulsion.csv.

## 6. Daftar kandidat dan status
| Kode | Kandidat | Status F0 |
|---|---|---|
| REF-KIM | Roket kimia LOX/LH2 (pembanding, berpropelan) | PEMBANDING |
| B1 | Foton onboard (laser / radiator terarah) | GUGUR-F3 (syarat perlu) |
| B2 | Layar berkas-laser dipancarkan (daya di stasiun) | LANJUT (Fase 1) |
| C1 | E-sail (layar angin surya elektrik, Janhunen) | LANJUT (Fase 1) |
| C2 | Magsail superkonduktor (Zubrin-Andrews) | LANJUT (Fase 1) |
| C3 | Plasma magnet / M2P2 / MPS | LANJUT (Fase 1) |
| C4 | Dipole drive (Zubrin) | LANJUT (Fase 1) |
| C5 | Tether elektrodinamik | DI LUAR SEGMEN ACUAN |
| X1 | EmDrive / Mach-effect / vakum-kuantum (kontrol negatif) | GUGUR-F1 |

## 7. Hipotesis kerja (dapat digugurkan)
**H1.** Satu-satunya jalan yang secara fisis memungkinkan "listrik sebagai bahan bakar" pada skala antarplanet adalah kelas C: listrik dipakai untuk membentuk medan, dan momentum dipinjam dari angin surya. Hipotesis ini **gugur** bila tidak ada satu pun kandidat kelas C yang lolos F3 dan F4 dengan parameter bersumber.

**H2.** Peluang "sistem baru" terletak pada hibrida yang menutup kelemahan kelas C: arah dorong terbatas (F6), mati di dalam magnetosfer (F5), dan pengereman di Mars. Contohnya E-sail atau magsail ditambah modul lain. Hipotesis ini **gugur** bila hibrida terbaik tidak mengungguli kandidat tunggal terbaik pada metrik F3.

## 8. Rencana fase
- **Fase 1:** parameter bersumber per kandidat dan pemecah lintasan dorong kecil yang divalidasi terhadap hasil literatur layar surya.
- **Fase 2:** evaluasi F1–F6 per kandidat.
- **Fase 3:** eksplorasi ruang desain hibrida dan sintesis, dengan verifikasi independen.
