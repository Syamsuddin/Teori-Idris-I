# PROYEK X-PROPULSION — FASE 1: JALUR SPEKULATIF

**Propulsi gradien-informasi entropik + mekanisme inersia-emergen (PSI/SIG)**

Status dokumen: pernyataan dan titik-gagal ditulis SEBELUM derivasi (protokol analitik-matematis). Semua angka disalin dari output `verif_spekulatif.py` (scipy.constants CODATA; identitas kunci dicek simbolik SymPy). Titik-gagal F1–F6 diwarisi BEKU dari `fondasi_x_propulsion.md` dan tidak diubah.

**PERINGATAN STATUS.** Seluruh isi dokumen ini berada di kelas SPEKULATIF kecuali diberi label lain. Tidak ada satu pun mekanisme di sini yang berstatus teknologi, dan dua hasil utamanya justru NEGATIF: (i) propulsi gradien-entropi dengan parameter fisis kalah 14 orde dari roket foton dan gagal F3; (ii) modulasi inersia-emergen yang menghormati ledger energi-momentum terbukti memberi keuntungan propulsif NOL (Proposisi B.2).

---

## 1. Pernyataan

### 1.1 Objek Blok A — mesin gradien-entropi

Dalam kerangka gravitasi entropik (Jacobson 1995; Verlinde 2011), gaya pada massa uji muncul dari gradien entropi layar holografik bersuhu T_s:

$$F = T_s \frac{dS}{dx}$$

**Model minimal (MGE, Mesin Gradien-Entropi).** Wahana menulis dan merawat N bit pada "layar" berjarak efektif l, menciptakan surplus entropi lokal S = N k_B ln 2 sehingga gradien kasarnya dS/dx ≈ N k_B ln 2 / l. Bit di layar meluruh dengan umur τ; perawatan menuntut tulis-ulang berkelanjutan yang dibayar Landauer pada suhu register onboard T_reg:

$$P = \frac{N k_B T_\mathrm{reg} \ln 2}{\tau}$$

Kuantitas uji: F/P dibandingkan dinding F2 (roket foton, 1/c = 3.335641e-09 N/W).

### 1.2 Objek Blok B — inersia-emergen

Dalam PSI/SIG (hipotesis kerja SPEKULATIF-PSI): materi = paket eksitasi pada graf informasi; inersia efektif eksitasi ditentukan kelengkungan dispersi di dasar pita spektrum Laplacian. Pertanyaan: syarat matematis agar modulasi lokal struktur graf mengubah m_i wahana, berapa biayanya, dan uji apa yang membedakannya dari nol.

---

## 2. Titik-gagal (BEKU, ditulis sebelum derivasi)

Diwarisi penuh: F1–F6 Fase 0. Tambahan khusus fase ini:

- **FA — Blok A gugur bila:** tidak ada parameter FISIS (bukan tuning bebas) yang membuat F/P > 1/c, ATAU mekanisme tak mampu menunjuk pembawa momentum nyata (F1), ATAU klaim melampaui P/c tanpa kopling eksplisit (F3).
- **FB — Blok B gugur sebagai propulsi bila:** biaya energi-momentum modulasi ≥ penghematan pada SETIAP siklus tertutup (no-free-lunch), sehingga keuntungan propulsif nol; gugur sebagai fisika bila prediksi komposisi-dependennya melanggar |η| ≤ 2.7e-15 (MICROSCOPE 2022).
- **F-meta:** hasil negatif dicatat sebagai hasil, bukan diedit agar lolos.

---

## 3. Status hipotesis (asumsi bernomor)

### Blok A

| # | Asumsi | Status |
|---|---|---|
| A-S1 | Gravitasi/gaya entropik ada: layar holografik nyata dan menjadi pembawa momentum (memenuhi F1) | SPEKULATIF — dan tertekan eksperimen (§6.3) |
| A-S2 | Wahana punya kopling fisik untuk menulis bit ke layar berjarak l (Lagrangian? konstanta?) | SPEKULATIF — TIDAK ADA kandidat kopling; F3 tak terpenuhi |
| A-S3 | Bit di layar berumur τ sebelum tulis-ulang | SPEKULATIF — τ parameter bebas tanpa fisika penentunya |
| A-S4 | Suhu layar ambien = suhu Unruh T_U(a) dengan a percepatan lokal (kalibrasi Verlinde) | EKSTRAPOLASI dari Verlinde 2011 |
| A-S5 | Biaya tulis-ulang minimal = Landauer pada T_reg onboard | MAPAN (Landauer 1961; Bérut 2012) |

### Blok B

| # | Asumsi | Status |
|---|---|---|
| B-S1 | Materi = paket gelombang eksitasi graf informasi (PSI/SIG) | SPEKULATIF-PSI |
| B-S2 | m_eff eksitasi = kelengkungan-balik dispersi dasar-pita Laplacian; modulasi bobot-tepi J mengubah m_eff | MAPAN sebagai matematika tight-binding (Lema B.1); SPEKULATIF-PSI sebagai fisika inersia wahana |
| B-S3 | Kekekalan energi-momentum berlaku pada proses modulasi (ledger wajib ditutup) | MAPAN (dipaksakan F1) |
| B-S4 | Kapasitas informasi wilayah termodulasi dibatasi Bekenstein/holografi A/(4 l_P^2 ln 2) | EKSTRAPOLASI (Bekenstein 1981; entropi holografik) |

---

## 4. Hasil bernomor (bukti/derivasi)

### Lema A.1 (kalibrasi Verlinde — identitas, eksak)

Dengan T_U = ħ a / (2π c k_B) dan postulat dS/dx = 2π k_B m c / ħ untuk massa uji m:

$$T_U \frac{dS}{dx} = m a$$

Bukti: substitusi langsung; SymPy `simplify = 0`. Status: identitas aljabar MAPAN; muatan fisisnya (layar nyata) tetap SPEKULATIF. Titik-gagal: tak ada — ini definisi-konsistensi, bukan klaim empiris; klaim empiris ada di Lema A.2–A.3.

### Lema A.2 (gaya-per-watt MGE)

Dari model §1.1, simbolik (SymPy, verifikasi A3):

$$\frac{F}{P} = \frac{T_s}{T_\mathrm{reg}} \cdot \frac{\tau}{l}$$

Kasus istimewa T_s = T_reg (register menyatu dengan layar): suhu tercoret, F/P = τ/l — pengulangan persis pola identitas §3.6 Fase 0 (verifikasi A4). Titik-gagal lema: salah bila ada saluran biaya lebih murah dari Landauer (tak ada, MAPAN) atau gradien lebih tajam dari N k_B ln2 / l tanpa bit tambahan.

### Proposisi A.3 (dengan parameter fisis, MGE kalah 14 orde)

Parameter TANPA tuning bebas: T_s = T_U(g) = **3.976610e-20 K** (layar ambien pada percepatan 1 g; A-S4), T_reg = 300 K, dan τ/l = 1 s/m (referensi; τ dan l tetap bebas — lihat catatan). Maka:

$$\frac{F}{P} = 1.325537 \times 10^{-22}\ \mathrm{N/W} = 3.97 \times 10^{-14} \times \frac{1}{c}$$

Agar F/P = 1/c diperlukan τ/l = **2.516446e+13 s/m** ≈ **7.98e+05 tahun per meter** — bit harus hidup sejuta tahun pada layar sejauh satu meter. Alternatifnya, layar bersuhu 300 K menuntut percepatan a = 2π c k_B T/ħ = **7.398249e+22 m/s²** (A8) — tak tersedia bagi wahana. **Tidak ditemukan parameter fisis yang membuat MGE menang; satu-satunya kemenangan lewat τ raksasa adalah tuning bebas tanpa fisika penentunya (melanggar FA).** Angka pendukung: gaya per bit terawat 3.805588e-43 N/bit (l = 1 m); untuk 1 N perlu 2.627715e+42 bit yang biaya tulisnya @300 K = 7.544115e+21 J ≈ **84 × mc² wahana 1000 kg**.

### Proposisi A.4 (self-push gugur F1)

MGE yang mendorong dirinya lewat gradien entropi yang ia tulis sendiri, tanpa mitra momentum eksternal, melanggar kekekalan momentum: dalam gravitasi entropik pun gaya adalah interaksi dua-sistem (massa uji ↔ layar/sumber); layar yang ditulis wahana sendiri adalah bagian sistem wahana. Tanpa medium eksternal nyata = kelas EmDrive, gugur F1. Bila layar dinyatakan medium eksternal nyata, F6 menuntut medium itu teridentifikasi (analog CMB) dan F3 menuntut koplingnya — keduanya belum ada.

### Catatan A.5 (residu fisika-MAPAN, sebagai kalibrasi kejujuran)

Satu-satunya efek gaya-dari-informasi yang MAPAN di sini: kalor Landauer yang ditimbun asimetris menggravitasi. P = 1 MW selama 1 tahun → m_kalor = 3.508853e-04 kg; pada d = 10 m dari wahana 1000 kg: F = **2.341914e-13 N** = 7.0e-11 × (P/c). Sah, terukur prinsipnya, dan tak berguna sebagai propulsi.

### Lema B.1 (m_eff dari spektrum Laplacian — mesin, terverifikasi)

Rantai-siklik N = 500 berbobot-tepi J (tight-binding): nilai-eigen Laplacian λ_q = 2J(1 − cos(2πq/N)); fit parabola dasar pita memberi m_eff = ħ²/(2Ja²). Prediksi: menggandakan J membagi-dua m_eff. Hasil mesin: m(2J)/m(J) = **0.5000000** (galat < 1e-6). Status: MAPAN sebagai matematika; jawaban atas pertanyaan (i) tugas: **besaran graf yang harus berubah adalah kelengkungan dispersi di dasar pita spektrum Laplacian lokal — praktisnya bobot-tepi (edge weight) di wilayah yang diduduki paket eksitasi**; kerapatan-edge dan kapasitas holografik hanya berpengaruh sejauh mengubah kelengkungan itu.

### Proposisi B.2 (no-free-lunch modulasi inersia — ketaksamaan biaya ≥ hemat, DIBUKTIKAN)

Siklus: wahana m di rehat menurunkan massa inersia m → m − δm; energi δm c² WAJIB dibank onboard (B-S3/F1: energi-momentum kekal — "menghapus" inersia tanpa membank energinya melanggar kekekalan energi, gugur seketika). Percepat ke v dengan biaya (m − δm)v²/2, lalu pulihkan massa pada kecepatan v. Non-relativistik (SymPy, residual 0):

$$-\delta m c^2 + \frac{(m-\delta m)v^2}{2} + \delta m c^2 + \frac{\delta m v^2}{2} = \frac{m v^2}{2}$$

Relativistik penuh (SymPy B2b): pemulihan massa pada kecepatan v menuntut suplai energi ΔE = γ δm c² DAN momentum Δp = γ δm v dari onboard. Momentum ini harus datang dari pembawa fisik (F1); contoh angka: δm = 1 kg pada v = 10 km/s menuntut Δp = **1.0e+04 kg·m/s** — persis momentum yang harus dibuang roket biasa untuk hasil yang sama. **Kesimpulan: biaya = hemat, eksak; keuntungan propulsif nol pada setiap siklus tertutup yang menghormati F1+F4. Modulasi inersia yang jujur-ledger identik operasional dengan membawa propelan/energi.** Titik-gagal proposisi: hanya bisa dipatahkan bila energi δm c² dibank DI LUAR wahana tanpa transfer momentum — yang justru berarti ada saluran eksternal (= reaksi biasa) atau pelanggaran F5.

### Proposisi B.3 (biaya informasional modulasi holografik — astronomis)

Bila modulasi m_i menuntut penulisan-ulang register holografik wilayah R = 5 m (B-S4): N = A/(4 l_P² ln 2) = **4.337552e+71 bit**; sekali tulis-ulang @T_CMB = 2.725 K berbiaya **1.131149e+49 J ≈ 1.26e+29 × mc²** wahana 1000 kg. Anggaran nyata: P = 1 MW selama 1 tahun hanya membiayai δm = 3.508853e-04 kg (δm/m = **3.5e-07** untuk 1000 kg) lewat E = δm c² — dan itu pun tanpa keuntungan (Prop. B.2).

---

## 5. Uji-jatuh mesin

`verif_spekulatif.py`, semua ASSERT lolos: (i) identitas Verlinde SymPy = 0; (ii) F/P simbolik = (T_s/T_reg)(τ/l) dan kasus suhu-sama = τ/l; (iii) m(2J)/m(J) = 0.5 pada ring N=500; (iv) residual siklus energi B.2 = 0 (non-relativistik) dan bentuk relativistik ΔE = γδm c², Δp = γδm v; (v) seluruh angka tabel dicetak ulang dari CODATA.

---

## 6. Uji-jatuh EKSPERIMEN (beku) dan status literatur

### 6.1 Dinding yang sudah ada

| Eksperimen | Besaran | Nilai | Membunuh kelas |
|---|---|---|---|
| MICROSCOPE final (Touboul dkk. 2022, PRL 129, 121102) | η(Ti,Pt) WEP | (−1.5 ± 2.7)e-15 (1σ gabungan) | SEMUA modulasi inersia komposisi-dependen dengan δm/m ≳ 3e-15 |
| Neraca torsi Eöt-Wash (Gundlach dkk. 2007, PRL 98, 150801) | Hukum-2 Newton | teruji sampai a ≈ 5e-14 m/s² | modifikasi inersia bergantung-percepatan di rezim lab (4.2e-04 × skala MOND 1.2e-10 m/s²) |
| Interferometri atom (mis. Asenbaum dkk. 2020, PRL 125, 191101) | η(Rb-85/87) | ≲ 1e-12 | modulasi inersia bergantung-keadaan-kuantum di level itu |
| Keadaan-terikat neutron (Nesvizhevsky 2002; qBounce, Jenke dkk.) | spektrum gravitasi-kuantum | sesuai QM+Newton | gravitasi entropik dekoheren naif (Kobakhidze 2011) |

### 6.2 Uji-jatuh BEKU untuk Blok B (ditetapkan sekarang, sebelum ada klaim mekanisme)

1. **UJ-1 (komposisi).** Setiap mekanisme SIG yang membuat δm/m bergantung komposisi (kopling ke jumlah barion, Z, energi-ikat) dengan amplitudo ≥ 3e-15 pada benda makroskopik SUDAH TERBANTAH oleh MICROSCOPE. Prediksi mekanisme wajib dinyatakan sebagai η efektif dan dibandingkan angka ini.
2. **UJ-2 (perangkat aktif).** Klaim perangkat bermassa-uji-termodulasi wajib memprediksi gaya anomali pada neraca torsi di dekat perangkat berdaya P. Residu MAPAN (gravitasi kalor-buang, 1 hari @1 MW, d = 1 m, m_uji = 10 g) = **6.416202e-19 N**; sensitivitas neraca torsi tipikal ~1e-14 N. Jendela diskriminasi bersih: sinyal ≥ 1e-14 N (≈ 1.6e+04 × residu mapan) = deteksi; nol-hasil pada level itu membantah mekanisme yang memprediksi lebih.
3. **UJ-3 (ledger).** Setiap klaim keuntungan propulsif dari modulasi inersia wajib menunjuk DI MANA persis Proposisi B.2 putus (bank energi eksternal? saluran momentum baru?) — tanpa itu, klaim tereduksi ke pembukuan-ulang propelan (analog identitas §3.6 Fase 0).
4. **UJ-4 (skala percepatan).** Mekanisme tipe-QI (inersia anjlok pada a ≲ 1.2e-10 m/s²) berhadapan dengan Gundlach 2007 di lab dan dengan analisis-skeptis derivasinya (Renda 2019, MNRAS 489, 881: dua cacat mayor dalam derivasi QI); klaim thrust QI (kapasitor asimetris, uji berdana-DARPA) belum tereplikasi independen. Status: kelas ini contoh-peringatan, bukan fondasi.

### 6.3 Status eksperimen gravitasi entropik (kejujuran wajib F3-iii)

- **Kontra:** Kobakhidze (2011, PRD 83, 021502; juga arXiv:1108.4161) — formulasi entropik naif dengan layar dekoheren bertentangan dengan keadaan-terikat gravitasi neutron (Nesvizhevsky/qBounce): superposisi neutron akan terdekoherensi oleh entropi layar, padahal eksperimen melihat keadaan koheren.
- **Pembelaan parsial:** Schimmoller dkk. (2021, Phys. Rev. Research 3, 033065) — model gravitasi-entropik bebas-dekoherensi lolos uji qBounce; artinya versi entropik yang selamat justru yang TIDAK menukar informasi termal dengan massa uji — persis saluran yang dibutuhkan MGE. Konsekuensi untuk Blok A: rezim entropik yang masih hidup adalah rezim di mana mekanisme tulis-bit-ke-layar makin tak punya kopling.
- **Skala galaksi:** Verlinde 2016 (emergent gravity, apparent dark matter); uji lensing lemah pertama Brouwer dkk. 2017 (MNRAS 466, 2547) konsisten pada rezim terbatas isolated-spherical; uji-uji lanjutan (dinamika galaksi, lensing non-sferis) memberi hasil campuran-ke-negatif. Tidak ada dukungan eksperimen laboratorium positif untuk gaya entropik sebagai mekanisme mikroskopik.

---

## 7. Batas-keberlakuan

**Yang dokumen ini JAMIN:** (i) Lema A.1–A.2, Proposisi B.2 (kedua versi) eksak secara aljabar (SymPy = 0); (ii) semua orde besaran §4 dan §6 dihitung dari CODATA dan disalin dari output skrip; (iii) klasifikasi status setiap asumsi tertulis di §3.

**Yang TIDAK dijamin:** (i) kebenaran gravitasi entropik atau PSI/SIG — keduanya input hipotesis, bukan output; (ii) ketiadaan kopling fisika-baru yang akan mengubah Prop. A.3/B.2 — F3 tetap pintu masuknya; (iii) nilai τ (umur bit di layar) — tak ada fisika yang menentukannya, dan justru itu cacat fatal MGE.

**Vonis vs titik-gagal:** MGE parameter-fisis: kalah 14 orde dari P/c, gagal FA dan F3; MGE self-push: gugur F1. Modulasi inersia jujur-ledger: lolos F1–F6 tapi keuntungan nol (FB terpenuhi dalam arah negatif — no-free-lunch TERBUKTI, bukan terbantah). Modulasi inersia komposisi-dependen: terbantah MICROSCOPE. **Rezim yang tersisa hidup:** inersia-emergen SIG sebagai program PENJELASAN (mengapa m_i ada; Lema B.1 memberi mesinnya di level graf) dengan tanda tangan eksperimen di bawah 3e-15 — sah sebagai fisika-fundamental untuk diuji, NOL sebagai kandidat propulsi dengan pengetahuan sekarang.

---

## 8. Konsekuensi untuk program

1. Fase berikutnya TIDAK perlu mengejar MGE varian lain sebelum ada kandidat kopling eksplisit (F3-i); dinding τ/l ≈ 8e+05 tahun/m berlaku untuk semua varian tulis-bit-ke-layar dengan suhu Unruh ambien.
2. Untuk program PSI/SIG: Lema B.1 (m_eff dari kelengkungan dispersi Laplacian) adalah titik-jahit yang benar antara SIG dan inersia — layak dikembangkan sebagai fisika-fundamental (prediksi η efektif dari struktur graf, dibandingkan UJ-1), terpisah total dari klaim propulsi.
3. Utang U2 Fase 0 tertutup sebagian: "informasi sebagai propelan" dalam PSI/SIG kini punya dua no-go kuantitatif (Prop. A.3, Prop. B.2); sisa pintunya hanya F3 penuh.

---

## 9. Referensi

1. Jacobson, T. (1995). "Thermodynamics of Spacetime: The Einstein Equation of State." *Phys. Rev. Lett.* 75, 1260–1263.
2. Verlinde, E. (2011). "On the origin of gravity and the laws of Newton." *JHEP* 2011(4), 29. arXiv:1001.0785.
3. Verlinde, E. (2017). "Emergent Gravity and the Dark Universe." *SciPost Phys.* 2, 016. arXiv:1611.02269.
4. Bekenstein, J. D. (1981). *Phys. Rev. D* 23, 287–298.
5. Landauer, R. (1961). *IBM J. Res. Dev.* 5, 183–191. — Bennett, C. H. (1982). *Int. J. Theor. Phys.* 21, 905–940.
6. Bérut, A. dkk. (2012). *Nature* 483, 187–189.
7. Kobakhidze, A. (2011). "Gravity is not an entropic force." *Phys. Rev. D* 83, 021502(R). arXiv:1009.5414; lihat juga arXiv:1108.4161.
8. Schimmoller, A. J., McCaul, G., Abele, H., Bondar, D. I. (2021). "Decoherence-free entropic gravity: Model and experimental tests." *Phys. Rev. Research* 3, 033065.
9. Nesvizhevsky, V. V. dkk. (2002). "Quantum states of neutrons in the Earth's gravitational field." *Nature* 415, 297–299; program qBounce: Jenke, T. dkk. (2011). *Nature Phys.* 7, 468–472.
10. Brouwer, M. M. dkk. (2017). "First test of Verlinde's theory of emergent gravity using weak gravitational lensing measurements." *MNRAS* 466, 2547–2559.
11. Touboul, P. dkk. (MICROSCOPE) (2022). "MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle." *Phys. Rev. Lett.* 129, 121102.
12. Gundlach, J. H., Schlamminger, S., Spitzer, C. D., Choi, K.-Y. (2007). "Laboratory Test of Newton's Second Law for Small Accelerations." *Phys. Rev. Lett.* 98, 150801.
13. Asenbaum, P. dkk. (2020). "Atom-Interferometric Test of the Equivalence Principle at the 10⁻¹² Level." *Phys. Rev. Lett.* 125, 191101.
14. Renda, M. (2019). "A sceptical analysis of quantized inertia." *MNRAS* 489, 881–885. arXiv:1908.01589. (kritik terhadap McCulloch, M. E. (2007). *MNRAS* 376, 338–342.)
