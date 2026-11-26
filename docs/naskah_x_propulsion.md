# X-PROPULSION: Propulsi Wahana Antariksa lewat Manipulasi Informasi — Batas, Mekanisme, dan Satu Kandidat yang Bertahan

**Naskah sintesis program X-Propulsion (Fase 0–2)**

Status: naskah mandiri format makalah matematis. Semua angka disalin dari output `verif_x_propulsion.py` (verifikasi sintesis independen; scipy.constants CODATA + SymPy — seluruh assert LOLOS), yang me-rederivasi angka `verif_fondasi.py`, `verif_konservatif.py`, `verif_spekulatif.py` tanpa menyalinnya. Protokol: pernyataan + titik-gagal dibekukan sebelum bukti; label status eksplisit (MAPAN / EKSTRAPOLASI / SPEKULATIF); hasil negatif dilaporkan sebagai hasil.

---

## Abstrak

Kami menguji secara sistematis gagasan "propulsi informasi": mesin wahana antariksa yang mengubah keadaan bit (menghapus, menulis, mengukur) dan mengonversi biaya atau hasil termodinamisnya menjadi momentum. Enam titik-gagal (F1–F6: kekekalan momentum, langit-langit roket foton F ≤ P/c, beban bukti fisika-baru, hukum kedua, no-signaling, konsistensi Lorentz) dibekukan sebelum derivasi. Hasil utama: **(i)** identitas eksak F_maks = P/c yang tak peduli akuntansi bit — suhu dan laju-hapus tercoret (Teorema 1); "propulsi informasi" dalam fisika mapan adalah roket foton dengan pembukuan berbeda. **(ii)** Mesin buang-Landauer terbukti ≤ roket foton (Lema 2), dengan satu keuntungan akuntansi yang riil dan dapat dipakai hari ini: panas buangan komputasi onboard yang wajib dibuang memberikan thrust gratis hingga ⅔ P/c (radiator Lambertian terarah) — 2.223761×10⁻³ N per MW panas komputasi, tanpa daya tambahan. **(iii)** Demon Maxwell fotonik adalah satu-satunya cara memanen momentum dari bak radiasi isotropik (layar pasif mendapat nol), dengan nisbah untung G = K_G·T_rad/T_d, K_G = 4π⁴/(90 ζ(3) ln 2) = 5.195968, jendela untung T_d < 14.16 K terhadap CMB — tetapi plafon absolut u/3 = 1.390579×10⁻¹⁴ N/m² membuatnya nihil-praktis. **(iv)** Jalur spekulatif ditutup dua no-go kuantitatif: mesin gradien-entropi (Verlinde) dengan parameter fisis kalah 14 orde dari roket foton dan gagal menunjuk kopling (F3); modulasi inersia-emergen yang menghormati ledger energi-momentum terbukti berkeuntungan propulsif nol eksak (Teorema 5). Proposal X-Propulsion yang bertahan bukan mesin baru melampaui P/c — yang demikian terbukti tak ada dalam fisika mapan — melainkan **prinsip desain**: perlakukan entropi komputasi onboard sebagai propelan foton yang sudah dibayar.

---

## 1. Notasi dan konvensi

| Simbol | Arti | Nilai (CODATA) |
|---|---|---|
| k_B | konstanta Boltzmann | 1.380649×10⁻²³ J/K |
| c | laju cahaya | 2.99792458×10⁸ m/s |
| ħ, h | konstanta Planck (tereduksi) | — |
| σ | konstanta Stefan–Boltzmann | 5.670374×10⁻⁸ W m⁻² K⁻⁴ |
| a | konstanta rapat-energi radiasi 4σ/c | — |
| g₀ | gravitasi standar | 9.80665 m/s² |
| P | daya onboard (W); S: fluks datang (W/m²) | — |
| R | laju operasi bit (bit/s); T: suhu (K) | — |
| η | faktor arah ⟨cos θ⟩ pancaran, 0 ≤ η ≤ 1 | — |
| ζ(3) | konstanta Apéry | 1.2020569… |

Wahana rujukan: m = 1000 kg, R_w = 5 m. CMB: T_cmb = 2.725 K. Surya 1 AU: S = 1361 W/m². "F/P" selalu newton per watt. Tahun = 365 hari (konvensi Fase 1).

**Definisi 1 (Mesin Propulsi Informasi, MPI).** Sistem onboard yang (1) mengubah keadaan informasi register fisik dengan laju R bit/s; (2) menanggung biaya termodinamisnya, minimal k_B T ln 2 per bit terhapus (Landauer 1961; verifikasi eksperimen Bérut dkk. 2012); (3) mengonversi aliran energi/entropi itu menjadi momentum wahana melalui **pembawa momentum fisik eksplisit**.

## 2. Titik-gagal beku (ditulis sebelum derivasi)

- **F1** Kekekalan momentum: tiap dorongan wajib menunjuk pembawa momentum eksplisit; "informasi" bukan pembawa momentum.
- **F2** Langit-langit roket foton: propulsi radiasi propellantless memenuhi F ≤ P/c.
- **F3** Beban bukti fisika-baru: klaim > P/c wajib (i) kopling eksplisit, (ii) prediksi terfalsifikasi, (iii) status eksperimen.
- **F4** Hukum kedua: siklus lengkap termasuk reset register (Bennett 1982) tidak menghasilkan kerja neto dari satu reservoir.
- **F5** No-signaling: korelasi entanglement bukan saluran momentum.
- **F6** Konsistensi Lorentz: kerangka istimewa hanya sah bila mediumnya fisik teridentifikasi (CMB boleh; "eter" tidak).

## 3. Dinding kuantitatif (fisika mapan)

Semua nilai terverifikasi ganda (skrip fase + sintesis independen):

| # | Batas | Rumus | Nilai |
|---|---|---|---|
| B1 | Landauer @300 K | k_B T ln 2 | 2.870979×10⁻²¹ J/bit |
| B2 | momentum/bit @300 K | k_B T ln 2/c | 9.576555×10⁻³⁰ kg m/s |
| B3 | roket foton | P/c | 3.335641×10⁻³ N/MW |
| B4 | Bekenstein (10³ kg, 5 m) | 2πR_wE/(ħc ln 2) | 1.288454×10⁴⁷ bit |
| B5 | Margolus–Levitin | 2E/(πħ) | 6.036761×10³³ ops/(s·J) |
| B6 | Bremermann | c²/h | 1.356392×10⁵⁰ bit/(s·kg) |
| B7 | laju-hapus maks (1 MW, 300 K) | P/(k_B T ln 2) | 3.483133×10²⁶ bit/s |

Dua anggaran yang tak boleh dicampur: B4 adalah **kapasitas simpan**; jumlah bit yang mampu *dihapus* dengan seluruh massa-energi wahana pada 300 K hanya N_hapus = mc²/(k_B T ln 2) = 3.130483×10⁴⁰ bit (faktor 4.115831×10⁶ di bawah B4), dan impuls totalnya persis mc = 2.997925×10¹¹ N·s — sama dengan roket foton yang membakar seluruh massanya.

**Teorema 1 (identitas akuntansi; MAPAN).** *Untuk mesin apa pun yang membuang daya P sebagai radiasi, akuntansi lewat bit tidak mengubah batas thrust:*
F = R·(k_B T ln 2/c) dengan R = P/(k_B T ln 2) memberi **F = P/c**; suhu dan laju bit tercoret.
*Bukti.* Substitusi langsung; SymPy `simplify = 0`. Verifikasi numerik T ∈ {300, 3, 1} K identik hingga <10⁻¹². ∎

**Konsekuensi.** Setiap klaim keunggulan wajib menunjuk di mana rantai ini putus (kopling baru → F3), bukan mengulang akuntansi.

## 4. Jalur konservatif

### 4.1 Mesin buang-Landauer

**Definisi 2.** Mesin yang menghapus bit dengan laju R pada suhu T, membuang kalor Q̇ = R k_B T ln 2 sebagai radiasi termal ter-rektifikasi arah dengan faktor η = ⟨cos θ⟩.

**Lema 2 (batas-atas; MAPAN).** F = η P/c ≤ P/c; kesamaan hanya pada kolimasi sempurna η = 1. Radiator datar Lambertian: η = ⅔ eksak (integral fluks-berbobot ∫cos²θ sin θ dθ / ∫cos θ sin θ dθ pada [0, π/2]; SymPy).
*Bukti.* p_z per bit = (E_bit/c)⟨cos θ⟩ ≤ E_bit/c titik-demi-titik; F = R p_z = η P/c (Teorema 1 mencoret k_B T ln 2). ∎

**Isp.** Definisi bermakna satu-satunya adalah kecepatan-buang efektif v_eff = ηc → Isp = ηc/g₀ = 3.057032×10⁷ s (η=1) — identik roket foton, tak bergantung suhu/laju-bit. "Bit per N·s" (1.044217×10²⁹ @300 K) bergantung suhu → bukan invarian mesin.

**Suhu optimal tidak ada** pada metrik thrust (F tak bergantung T). T hanya menukar ongkos-per-bit (∝T) dengan luas radiator (∝T⁻⁴; 1 MW: 2.177225×10³ m² @300 K vs 2.177225×10⁻¹ m² @3000 K) dan thrust-per-luas ((2/3)σT⁴/c = 1.021374×10⁻⁶ N/m² @300 K). Murni trade-off rekayasa.

### 4.2 Hasil positif utama: thrust-gratis dari panas komputasi

Komputer onboard 1 MW **wajib** membuang panasnya (hukum kedua). Pada anggaran daya sama:

| Konfigurasi buangan 1 MW | F (N) | % dari P/c | Ongkos tambahan |
|---|---|---|---|
| Radiator isotropik (praktik baku) | 0 | 0% | — |
| **Radiator Lambertian menghadap belakang** | **2.223761×10⁻³** | **66.7%** | orientasi saja |
| Kolimator termal ideal (η→1) | 3.335641×10⁻³ | 100% | optik termal besar |
| Roket foton terdedikasi | 3.335641×10⁻³ | — | +1 MW daya ekstra |

Inefisiensi Landauer perangkat riil (CMOS ~10¹⁸ bit/s per MW, faktor ~3×10⁻⁹ dari B7) **tidak mengurangi** thrust ini — Lema 2 hanya bergantung P, bukan R. Reversible computing justru menurunkannya (∝ daya terbuang). Ini bukan fisika baru (gaya radiometrik dikenal sebagai *gangguan* pada satelit); kontribusi akuntansi-informasinya adalah membaliknya menjadi anggaran desain: **panas Landauer komputasi adalah propelan foton yang sudah dibayar.**

### 4.3 Demon Maxwell fotonik

**Definisi 3.** Layar dengan pintu per-mode: foton dari depan dipantulkan (transfer 2E/c), dari belakang diloloskan; register demon di-reset pada suhu T_d (biaya Bennett ≥ k_B T_d ln 2 per foton tergerbang; pengukuran sendiri bisa gratis — Sagawa–Ueda).

**Teorema 3 (bak isotropik; MAPAN).** Di bak foton isotropik rapat-energi u: layar pasif apa pun memperoleh gaya neto **nol** (simetri + F4); demon memperoleh F/A = u/3. Untuk CMB: u = 4.171738×10⁻¹⁴ J/m³ → **F/A = 1.390579×10⁻¹⁴ N/m²**.

**Teorema 4 (ketaksamaan neto; MAPAN).** Nisbah untung terhadap roket foton berdaya sama:
G = 4⟨E⟩/(3 k_B T_d ln 2) = K_G·T_rad/T_d, K_G = 4π⁴/(90 ζ(3) ln 2) = **5.195968**.
G > 1 ⇔ T_d < 14.159 K (CMB). Jendela pasif nyata: 2.725 K < T_d < 14.16 K; supremum G → 5.196 tak tercapai (radiator → ∞); pendinginan di bawah T_cmb tak menolong (entropi reset mendarat di radiator T_r > T_cmb).

**Teorema 4′ (berkas searah; MAPAN).** Untuk radiasi searah (surya 1 AU), cermin pasif (F/A = 2S/c = 9.079615×10⁻⁶ N/m²) optimum mutlak; demon dengan biaya ukur > 0 kalah ketat (biaya @300 K: 18.15 W/m² murni kerugian). Rasio layar-surya : demon-CMB = **6.5×10⁸**.

**Vonis:** rektifikasi fluktuasi adalah satu-satunya pemanen momentum bak isotropik — kemenangan konseptual yang tajam — tetapi 1 km² layar demon di CMB menghasilkan 1.39×10⁻⁸ N. Nihil-praktis.

## 5. Jalur spekulatif (dua no-go kuantitatif)

### 5.1 Mesin gradien-entropi (MGE)

Dalam kerangka gaya entropik (Jacobson 1995; Verlinde 2011), F = T_s dS/dx. Wahana menulis N bit ke "layar" berjarak l, umur bit τ, biaya perawatan Landauer pada register T_reg.

**Lema 5 (MAPAN sebagai aljabar).** F/P = (T_s/T_reg)(τ/l); untuk T_s = T_reg suhu tercoret — pola Teorema 1 berulang. SymPy = 0.

**Proposisi 6 (dengan parameter fisis; SPEKULATIF).** T_s = T_Unruh(g) = 3.976610×10⁻²⁰ K, T_reg = 300 K, τ/l = 1 s/m → **F/P = 1.325537×10⁻²² N/W = 3.97×10⁻¹⁴ × (1/c)**. Menyamai roket foton menuntut τ/l = 2.516446×10¹³ s/m (≈ 8×10⁵ tahun per meter) — tuning bebas tanpa fisika penentunya. Gaya per bit terawat 3.805588×10⁻⁴³ N; untuk 1 N perlu 2.6×10⁴² bit berbiaya tulis ≈ 84 × mc² wahana. **Gugur F3** (tiada kopling wahana→layar); varian *self-push* **gugur F1** (kelas EmDrive). Status eksperimen dicatat jujur: Kobakhidze 2011 (kontra, neutron terikat); Schimmoller 2021 (versi bebas-dekoherensi lolos qBounce justru menutup saluran kopling yang MGE butuhkan); Brouwer 2017 (lensing, rezim terbatas).

### 5.2 Modulasi inersia-emergen (SIG)

**Lema 7 (mesin; MAPAN sebagai matematika tight-binding).** Pada graf dengan bobot-tepi J, m_eff eksitasi = ħ²/(2Ja²) dari kelengkungan dispersi dasar-pita Laplacian; numerik ring N=500: m(2J)/m(J) = 0.5000000. Besaran graf yang mengendalikan inersia = bobot-tepi lokal wilayah paket. (Sebagai fisika inersia wahana: SPEKULATIF-PSI.)

**Teorema 5 (no-free-lunch; MAPAN diberi F1+F4).** Siklus turunkan-massa → percepat → pulihkan-massa yang menutup ledger (ΔE = γδm c², Δp = γδm v) memberi keuntungan propulsif **nol eksak** (SymPy = 0, non-relativistik dan relativistik). Contoh: δm = 1 kg pada v = 10 km/s menuntut suplai momentum 10⁴ kg·m/s — persis buangan roket biasa. Modulasi inersia jujur-ledger identik operasional dengan membawa propelan. Kelas komposisi-dependen dengan |η| ≳ 3×10⁻¹⁵ **sudah terbantah** MICROSCOPE 2022. Biaya tulis-ulang register holografik R_w = 5 m: 4.337552×10⁷¹ bit ≈ 1.26×10²⁹ × mc² — astronomis.

Kalibrasi kejujuran (satu-satunya gaya-dari-informasi MAPAN di jalur ini): gravitasi timbunan kalor Landauer asimetris — 1 MW × 1 tahun pada d = 10 m: F = 2.341914×10⁻¹³ N. Sah, dan tak berguna.

## 6. Tabel uji-jatuh (vonis F1–F6)

| Kandidat | F1 | F2 | F3 | F4 | F5 | F6 | Vonis |
|---|---|---|---|---|---|---|---|
| A. Landauer exhaust | ✓ | ✓ (jenuh η=1) | — | ✓ | ✓ | ✓ | MAPAN; identik roket foton (Lema 2) |
| **A′. Thrust-gratis waste heat** | ✓ | ✓ (66.7%) | — | ✓ | ✓ | ✓ | **MAPAN; kandidat utama** |
| B. Demon fotonik CMB | ✓ | n/a (eksternal) | — | ✓ (reset dibayar) | ✓ | ✓ (CMB medium nyata) | MAPAN; nihil-praktis (u/3) |
| C. MGE parameter-fisis | bersyarat | kalah 14 orde | **✗** | ✓ | ✓ | bersyarat | SPEKULATIF; gugur |
| C′. MGE self-push | **✗** | — | — | — | — | — | kelas EmDrive |
| D. Modulasi inersia SIG (ledger jujur) | ✓ | ✓ | — | ✓ | ✓ | ✓ | SPEKULATIF-PSI; untung = 0 (Teorema 5) |

Salinan mesin-terbaca: `vonis_titik_gagal.csv`. Semua assert `verif_x_propulsion.py` LOLOS.

## 7. Perbandingan kuantitatif dengan propulsi eksisting

F/P propelan masif memakai daya-jet ideal P = Fv_e/2 → F/P = 2/(Isp·g₀); untuk foton E = pc → F/P = 1/c (rumus 2/v_e **tidak** berlaku). Salinan lengkap: `perbandingan_propulsi_x.csv`.

| Mekanisme | Isp (s) | F/P (N/W) | Catatan |
|---|---|---|---|
| Cold gas | 65 | 3.14×10⁻³ | ideal jet-power |
| Kimia padat | 250 | 8.16×10⁻⁴ | |
| Kimia LOX/LH₂ | 450 | 4.53×10⁻⁴ | |
| Nuklir-termal | 900 | 2.27×10⁻⁴ | |
| Hall thruster | 1600 | 1.27×10⁻⁴ | riil ~5–7×10⁻⁵ |
| Ion gridded | 3100 | 6.58×10⁻⁵ | |
| Roket foton = A (η=1) | 3.06×10⁷ | 3.34×10⁻⁹ | dinding F2 |
| **A′ waste-heat (η=⅔)** | 2.04×10⁷ | **2.22×10⁻⁹ per W panas** | **gratis di atas fungsi komputasi** |
| B demon-CMB (T_d=5 K) | — | 2.83×(1/c) per W-ukur | plafon 1.39×10⁻¹⁴ N/m² |
| C MGE | — | 1.33×10⁻²² | spekulatif, gugur |
| D inersia SIG | — | 0 | terbukti nol |

Pembacaan yang benar atas kolom F/P: propelan masif membeli thrust-per-watt tinggi dengan **membawa massa reaksi** (Δv dibatasi Tsiolkovsky); foton/A′ membeli kebebasan propelan dengan thrust-per-watt 10⁻⁹. A′ unik: thrust-nya menumpang daya yang sudah dibelanjakan untuk fungsi lain.

## 8. Proposal X-Propulsion (rumusan akhir)

**Prinsip (MAPAN, siap rekayasa).** Pada wahana ber-komputasi-berat (autonomi, AI onboard, komunikasi), perlakukan pembuangan entropi komputasi sebagai sumber daya propulsif: radiator diarahkan (η→⅔) atau dikolimasi (η→1), memberi hingga 2.22–3.34 mN per MW panas komputasi tanpa daya khusus propulsi. Untuk stasiun komputasi-antariksa (data center orbital) berskala 100 MW: 0.22–0.33 N kontinu — cukup untuk station-keeping bebas-propelan.

**Kemenangan konseptual (MAPAN, nihil-praktis).** Demon fotonik adalah satu-satunya mekanisme yang memanen momentum bak isotropik; jendela untungnya (T_d < 5.196 T_rad) kini terkuantifikasi eksak.

**No-go (baru, kuantitatif).** Teorema 1 (akuntansi bit tak menembus P/c), Proposisi 6 (MGE kalah 14 orde + gugur F3), Teorema 5 (modulasi inersia jujur-ledger untung nol). Bagi program PSI/SIG: Lema 7 adalah titik-jahit yang layak dikembangkan sebagai **fisika fundamental** (asal-usul m_i dari spektrum Laplacian; tanda-tangan eksperimen < 3×10⁻¹⁵ level MICROSCOPE) — terpisah total dari klaim propulsi.

## 9. Batas keberlakuan

**Dijamin:** Teorema 1, Lema 2, Teorema 3–4′ eksak pada model tertulis (benda-hitam ε=1, optika geometris, biaya ≥ 1 bit/foton-tergerbang); Lema 5, Proposisi 6, Teorema 5 eksak secara aljabar; semua angka CODATA, terverifikasi ganda.

**Tidak dijamin:** (i) ketiadaan fisika baru — F3 adalah pintu, bukan tembok; (ii) batas-bawah universal 1 bit/foton untuk semua protokol demon (pengukuran kolektif per-mode terbuka — memperlebar jendela G, tidak menaikkan plafon u/3); (iii) efek difraksi pintu berskala λ_CMB ~ mm; (iv) skema non-radiasi (tether elektrodinamik, magnetosail) — di luar definisi MPI; (v) kebenaran gravitasi entropik / PSI-SIG — input hipotesis, bukan output.

**Utang terbuka:** U3 — protokol pengukuran-kolektif demon (prioritas rendah: plafonnya yang membunuh, bukan biayanya). U4 — desain radiator-terarah riil (massa optik termal vs η; rekayasa, bukan fisika).

## 10. Referensi

1. Landauer, R. (1961). IBM J. Res. Dev. 5, 183–191.
2. Bennett, C. H. (1982). Int. J. Theor. Phys. 21, 905–940.
3. Szilard, L. (1929). Z. Phys. 53, 840–856.
4. Sagawa, T. & Ueda, M. (2008) PRL 100, 080403; (2010) PRL 104, 090602.
5. Bérut, A. dkk. (2012). Nature 483, 187–189.
6. Bekenstein, J. D. (1981). Phys. Rev. D 23, 287–298.
7. Margolus, N. & Levitin, L. B. (1998). Physica D 120, 188–195.
8. Bremermann, H. J. (1962). dalam Self-Organizing Systems, Spartan Books, 93–106.
9. Forward, R. L. (1984). J. Spacecraft Rockets 21, 187–195.
10. Jacobson, T. (1995). Phys. Rev. Lett. 75, 1260–1263.
11. Verlinde, E. (2011). JHEP 2011(4), 29; (2017) SciPost Phys. 2, 016.
12. Kobakhidze, A. (2011). Phys. Rev. D 83, 021502(R).
13. Schimmoller, A. J. dkk. (2021). Phys. Rev. Research 3, 033065.
14. Nesvizhevsky, V. V. dkk. (2002). Nature 415, 297–299; Jenke, T. dkk. (2011). Nature Phys. 7, 468–472.
15. Brouwer, M. M. dkk. (2017). MNRAS 466, 2547–2559.
16. Touboul, P. dkk. (MICROSCOPE, 2022). Phys. Rev. Lett. 129, 121102.
17. Gundlach, J. H. dkk. (2007). Phys. Rev. Lett. 98, 150801.
18. Asenbaum, P. dkk. (2020). Phys. Rev. Lett. 125, 191101.
19. Renda, M. (2019). MNRAS 489, 881–885.
20. Planck, M. (1914). The Theory of Heat Radiation.

---

*Dokumen pendukung: `fondasi_x_propulsion.md`, `jalur_konservatif_x_propulsion.md`, `jalur_spekulatif_x_propulsion.md` (Fase 0–1); skrip verifikasi `verif_fondasi.py`, `verif_konservatif.py`, `verif_spekulatif.py`, `verif_x_propulsion.py` (sintesis independen); tabel `batas_fondasi.csv`, `hasil_konservatif.csv`, `hasil_spekulatif.csv`, `vonis_titik_gagal.csv`, `perbandingan_propulsi_x.csv`.*
