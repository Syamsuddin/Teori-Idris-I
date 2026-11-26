# PROYEK X-PROPULSION — FASE 0: FONDASI

**Batas keras fisika mapan untuk "propulsi informasi"**

Status dokumen: BEKU (pernyataan masalah + titik-gagal ditulis SEBELUM derivasi kandidat mekanisme apa pun, sesuai protokol analitik-matematis). Semua angka disalin dari output `verif_fondasi.py` (scipy.constants CODATA; identitas kunci dicek simbolik SymPy).

---

## 1. Pernyataan masalah

### 1.1 Definisi operasional "propulsi informasi"

**Definisi (Mesin Propulsi Informasi, MPI).** Sebuah MPI adalah sistem onboard wahana bermassa m yang:

1. mengubah keadaan informasi suatu register fisik — menghapus, menulis, atau mengukur bit — dengan laju R bit/s;
2. menanggung biaya (atau memanen hasil) termodinamis dari operasi itu, minimal E_bit = k_B T ln 2 per bit terhapus (Landauer 1961);
3. mengonversi aliran energi/entropi tersebut menjadi **momentum neto wahana** melalui pembawa momentum fisik yang eksplisit (foton, partikel masif, medan, atau — bila diklaim — kopling baru).

Kuantitas uji: thrust F (N) sebagai fungsi dari (R, T, P), dengan P daya onboard total.

**Catatan status.** Butir 1–2 adalah fisika mapan (termodinamika informasi; verifikasi eksperimen: Bérut dkk. 2012, Nature 483, 187 — realisasi prinsip Landauer pada partikel koloid). Butir 3 adalah persyaratan konsistensi, bukan mekanisme; dokumen ini TIDAK mengklaim mekanisme apa pun. Fase 0 hanya membangun dinding-batas yang wajib dihormati setiap kandidat di fase berikutnya.

### 1.2 Apa yang dicari fase berikutnya

Mekanisme yang (a) lolos semua titik-gagal §2, dan (b) menghasilkan F/P lebih baik daripada roket foton, ATAU pembuktian bahwa mekanisme demikian mustahil dalam fisika mapan (hasil no-go juga deliverable sah — falsifiabilitas di atas keindahan).

---

## 2. Titik-gagal BEKU (F1–F6)

Ditulis sebelum derivasi. Setiap kandidat mekanisme di fase berikutnya diuji terhadap daftar ini; melanggar satu = gugur atau wajib pindah kelas ke "fisika baru" dengan beban bukti F3.

- **F1 — Kekekalan momentum.** Setiap dorongan wajib menunjuk pembawa momentum eksplisit yang meninggalkan (atau berinteraksi dengan) wahana: foton, partikel, medan gravitasi/EM eksternal, atau medium. "Informasi" bukan pembawa momentum; bit tidak punya momentum kecuali lewat substrat fisiknya. Mekanisme tanpa pembawa eksplisit = gugur (kelas EmDrive).
- **F2 — Langit-langit roket foton.** Thrust propellantless berbasis radiasi apa pun memenuhi F ≤ P/c dengan P daya terpancar. Klaim F > P/c dari akuntansi energi-informasi murni = gugur (lihat identitas §3.6: akuntansi bit TIDAK mengubah P/c).
- **F3 — Beban bukti fisika-baru.** Klaim melampaui P/c wajib serentak: (i) menunjuk kopling fisik baru eksplisit (Lagrangian/kopling ke medan apa, konstanta kopling berapa), (ii) memberi prediksi kuantitatif terfalsifikasi pada eksperimen yang bisa dilakukan, (iii) menyatakan status eksperimen saat ini terhadap prediksi itu. Tanpa ketiganya = spekulatif, tidak masuk tabel kandidat.
- **F4 — Hukum kedua termodinamika.** Siklus mesin lengkap (termasuk reset register — argumen Bennett 1982 terhadap setan Maxwell) tidak boleh menghasilkan kerja neto dari satu reservoir panas. Panen energi dari "pengukuran" wajib membayar penghapusan memori di suatu tempat dalam siklus.
- **F5 — No-signaling / lokalitas.** Tidak ada protokol berbasis entanglement atau pengukuran yang memindahkan momentum/energi ke wahana lebih cepat dari cahaya atau tanpa saluran fisik lokal; korelasi kuantum bukan saluran momentum.
- **F6 — Konsistensi kerangka acuan.** Thrust dan pemakaian energi wajib konsisten di semua kerangka inersia (transformasi Lorentz); mekanisme yang hanya bekerja di "kerangka istimewa" tanpa medium fisik teridentifikasi (mis. CMB sebagai medium nyata boleh, "eter absolut" tidak) = gugur.

**Titik-gagal meta.** Bila di fase berikutnya ada godaan melonggarkan F1–F6 agar suatu kandidat lolos, versi-gagal kandidat wajib dicatat dulu (larangan mengubah pernyataan pasca-gagal tanpa jejak).

---

## 3. Batas kuantitatif mapan (derivasi ringkas + angka terverifikasi)

### 3.1 Energi Landauer per bit

Penghapusan satu bit memampatkan ruang fase register faktor 2; entropi lingkungan naik minimal ΔS = k_B ln 2, sehingga kalor terbuang minimal:

$$E_\mathrm{bit} = k_B T \ln 2$$

| T | E_bit (J) | E_bit (eV) |
|---|---|---|
| 300 K | 2.870979e-21 | 1.791924e-02 |
| 3 K (CMB) | 2.870979e-23 | 1.791924e-04 |
| 1 K | 9.569930e-24 | 5.973080e-05 |

### 3.2 Momentum maksimum per bit terhapus

Bila SELURUH kalor Landauer dipancarkan sebagai radiasi searah sempurna (kasus terbaik mutlak; radiasi termal nyata isotropik, faktor arah < 1):

$$p_\mathrm{bit} = \frac{k_B T \ln 2}{c}$$

| T | p_bit (kg m/s) |
|---|---|
| 300 K | 9.576555e-30 |
| 3 K | 9.576555e-32 |
| 1 K | 3.192185e-32 |

Thrust per laju-hapus pada 300 K: **9.576555e-30 N per (bit/s)**. Pada laju hapus 1 GHz: F = 9.576555e-21 N — dua puluh orde di bawah newton. Kesimpulan mentah: menghapus bit sebagai *sumber* dorongan per-bit sangat lemah; satu-satunya kuantitas yang menentukan adalah daya total (lihat §3.6).

### 3.3 Roket foton (langit-langit F2)

Foton membawa p = E/c, maka daya terpancar searah P memberi:

$$F = \frac{P}{c} = 3.335641 \times 10^{-9}\ \mathrm{N/W}$$

**Per megawatt: 3.335641e-03 N ≈ 3,3 mN.** Ini dinding F2: tak ada akuntansi informasi yang menaikkannya (bukti §3.6).

### 3.4 Batas Bekenstein (kapasitas informasi wahana)

Untuk sistem energi total E dalam radius R (Bekenstein 1981):

$$I \le \frac{2\pi R E}{\hbar c \ln 2}$$

Wahana 1000 kg, R = 5 m, E = mc² = 8.987552e+19 J:

$$I_\mathrm{max} = 1.288454 \times 10^{47}\ \mathrm{bit}$$

Relevansi: berapa pun cadangan "bit onboard", ia berhingga. Namun perhatikan pemisahan dua anggaran yang berbeda: I_max adalah **kapasitas simpan** (batas kinematik Bekenstein), bukan jumlah bit yang mampu dihapus. Jumlah bit terhapus maksimum yang dibiayai seluruh massa-energi wahana pada T = 300 K adalah N_hapus = mc²/(k_B T ln 2) = 3.130483e+40 bit — faktor 4.115831e+06 LEBIH KECIL dari I_max (menghapus seluruh I_max pada 300 K butuh 3.699125e+26 J, ≈ 4,1 juta kali mc² wahana). Yang mengikat adalah anggaran energi, bukan kapasitas bit: total impuls maksimum dari menghapus N_hapus bit (tiap bit memancarkan kalornya searah) adalah N_hapus · p_bit = mc²/c = mc = 2.997925e+11 N·s — persis impuls roket foton yang membakar seluruh massa dirinya (diverifikasi numerik, selisih relatif < 1e-12; suhu tercoret sebagaimana identitas §3.6). Tidak ada jalur pintas: kapasitas Bekenstein yang raksasa tidak menambah impuls sedikit pun.

### 3.5 Margolus–Levitin dan Bremermann (laju proses maksimum)

Margolus–Levitin 1998: sistem energi rata-rata E (di atas keadaan dasar) melakukan maksimal transisi ortogonal per detik:

$$\nu \le \frac{2E}{\pi\hbar} = 6.036761 \times 10^{33}\ \mathrm{ops/(s\ J)}$$

Bremermann 1962 (konvensi mc²/h): **1.356392e+50 bit/(s·kg)**. Rasio kedua konvensi = 4 persis (karena h = 2πħ; diverifikasi numerik).

Wahana 1000 kg (seluruh massa-energi): ν_max = 5.425570e+53 ops/s — tidak pernah membatasi dalam praktik. Yang membatasi adalah Landauer: dengan daya onboard P = 1 MW pada T = 300 K, laju-hapus maksimum:

$$R_\mathrm{max} = \frac{P}{k_B T \ln 2} = 3.483133 \times 10^{26}\ \mathrm{bit/s}$$

### 3.6 Identitas kunci: F_max = P/c tak peduli akuntansi bit

**Klaim.** Untuk mesin apa pun yang membuang daya P sebagai radiasi, akuntansi lewat bit tidak mengubah batas thrust.

**Bukti (3 baris).** Laju-hapus maksimum yang dibiayai daya P pada suhu T: R = P/(k_B T ln 2). Thrust maksimum bila tiap bit memancarkan kalornya searah: F = R · (k_B T ln 2 / c). Substitusi: F = P/c — suku k_B T ln 2 tercoret; suhu dan jumlah bit lenyap dari hasil. ∎

Verifikasi SymPy: `simplify(R*(kT ln2/c) - P/c) = 0`. Verifikasi numerik pada T ∈ {300, 3, 1} K, P = 1 MW: F = 3.335641e-03 N identik di ketiga suhu (selisih relatif < 1e-12).

**Konsekuensi beku.** "Propulsi informasi" dalam fisika mapan adalah roket foton dengan pembukuan berbeda. Setiap klaim keunggulan di fase berikutnya wajib menunjuk di mana persis rantai derivasi ini putus (kopling baru → F3), bukan mengulang akuntansi.

---

## 4. Tabel batas (dinding uji fase berikutnya)

Salinan lengkap mesin-terbaca: `batas_fondasi.csv`. Ringkasan:

| # | Batas | Rumus | Nilai | Melanggar = |
|---|---|---|---|---|
| B1 | Landauer @300 K | k_B T ln2 | 2.870979e-21 J/bit | F4 |
| B2 | p per bit @300 K | k_B T ln2/c | 9.576555e-30 kg m/s | F2 |
| B3 | Roket foton | P/c | 3.335641e-03 N/MW | F2 |
| B4 | Bekenstein (1 t, 5 m) | 2πRE/(ħc ln2) | 1.288454e+47 bit | — (kapasitas) |
| B5 | Margolus–Levitin | 2E/(πħ) | 6.036761e+33 ops/(s J) | — (laju) |
| B6 | Bremermann | c²/h | 1.356392e+50 bit/(s kg) | — (laju) |
| B7 | Identitas silang | R·(k_B T ln2/c) = P/c | eksak (SymPy=0) | F2 |

---

## 5. Batas-keberlakuan

**Yang dokumen ini JAMIN:** (i) angka B1–B7 benar dalam fisika mapan pada asumsi tertulis (radiasi searah = kasus terbaik; Bekenstein pada sistem lemah-gravitasi); (ii) identitas §3.6 eksak — tidak ada celah akuntansi.

**Yang TIDAK dijamin:** (i) ketiadaan fisika baru — F3 mendefinisikan pintu masuknya, bukan menutupnya; (ii) batas pada skema *bukan-radiasi* yang membuang momentum lewat massa reaksi (roket biasa/laser-sail eksternal — itu di luar definisi MPI §1.1 karena pembawa momentumnya bukan hasil operasi bit, dan laser-sail eksternal malah bisa F = 2P/c karena pantulan — sumber dayanya bukan onboard); (iii) rezim gravitasi kuat (Bekenstein versi lemah-gravitasi).

**Utang terbuka untuk fase berikutnya:** U1 — apakah panen energi dari gradien suhu CMB↔register dingin memberi keuntungan akuntansi (dugaan: tidak, terjebak identitas §3.6; wajib dibuktikan/dipatahkan). U2 — status kandidat "informasi sebagai propelan" dalam kerangka PSI/SIG: wajib lewat F3 penuh, dilarang mengutip postulat sebagai pengganti kopling eksplisit.

---

## 6. Referensi

1. Landauer, R. (1961). "Irreversibility and Heat Generation in the Computing Process." *IBM J. Res. Dev.* 5, 183–191.
2. Bennett, C. H. (1982). "The Thermodynamics of Computation—a Review." *Int. J. Theor. Phys.* 21, 905–940.
3. Bekenstein, J. D. (1981). "Universal upper bound on the entropy-to-energy ratio for bounded systems." *Phys. Rev. D* 23, 287–298.
4. Margolus, N. & Levitin, L. B. (1998). "The maximum speed of dynamical evolution." *Physica D* 120, 188–195.
5. Bremermann, H. J. (1962). "Optimization through evolution and recombination." dalam *Self-Organizing Systems*, Spartan Books, 93–106.
6. Bérut, A. dkk. (2012). "Experimental verification of Landauer's principle linking information and thermodynamics." *Nature* 483, 187–189.
7. Forward, R. L. (1984). "Roundtrip interstellar travel using laser-pushed lightsails." *J. Spacecraft Rockets* 21, 187–195. (pembanding sail eksternal, F=2P/c)
