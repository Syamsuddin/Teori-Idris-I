# PROYEK X-PROPULSION — FASE 1: JALUR KONSERVATIF

**Mesin buang-Landauer & demon Maxwell fotonik, diadu ke dinding F1–F6 Fase 0**

Status dokumen: pernyataan lema + titik-gagal ditulis SEBELUM bukti (protokol analitik-matematis). Semua angka disalin dari output `verif_konservatif.py` (scipy.constants CODATA; identitas kunci dicek simbolik SymPy). Tidak ada titik-gagal F1–F6 yang dilonggarkan.

---

## 1. LANGKAH 1 — Mesin buang-Landauer (Landauer exhaust drive)

### 1.1 Definisi mesin

**Definisi M1.** Mesin buang-Landauer adalah sistem onboard yang (i) menghapus bit register fisik dengan laju R bit/s pada suhu register T, (ii) membuang kalor penghapusan Q̇ = R k_B T ln 2 sebagai radiasi termal, (iii) me-rektifikasi radiasi itu ke satu arah lewat kolimator/antena termal dengan faktor arah η = ⟨cos θ⟩ (rerata-fluks kosinus sudut pancar terhadap sumbu dorong), 0 ≤ η ≤ 1.

Pembawa momentum eksplisit: **foton termal** (F1 terpenuhi sejak definisi).

### 1.2 Lema L1 (batas-atas: mesin ≤ roket foton)

**Pernyataan.** Untuk setiap mesin M1 dengan daya penghapusan total P = R k_B T ln 2, thrust memenuhi

$$F = \eta \frac{P}{c} \le \frac{P}{c}$$

dengan kesamaan hanya pada kolimasi sempurna η = 1. Suhu T dan laju bit R **tidak muncul** di hasil akhir.

**Titik-gagal (beku sebelum bukti):** L1 gugur bila ada konfigurasi radiator/kolimator dengan ⟨cos θ⟩ > 1, atau bila ada saluran momentum per bit yang melebihi E_bit/c tanpa kopling baru.

**Status hipotesis:** p_foton = E/c [DIWARISI-literatur: elektrodinamika, MAPAN]; E_bit ≥ k_B T ln 2 [DIWARISI: Landauer 1961, verifikasi Bérut dkk. 2012, MAPAN]; radiasi buangan termal [TERBUKTI-di-sini: konsekuensi definisi M1].

**Bukti.**
1. Tiap bit terhapus membuang energi radiasi E_bit = k_B T ln 2 (batas Landauer, jenuh pada penghapusan kuasistatik).
2. Momentum aksial per bit: komponen sumbu dorong dari foton berenergi total E_bit yang terpancar pada distribusi sudut apa pun adalah p_z = (E_bit/c) ⟨cos θ⟩ = η E_bit/c, dan ⟨cos θ⟩ ≤ 1 karena cos θ ≤ 1 titik-demi-titik.
3. Thrust: F = R p_z = η R k_B T ln 2 / c = η P/c. Substitusi mencoret k_B T ln 2 — identik dengan mekanisme identitas §3.6 Fase 0. ∎

**Uji-jatuh mesin:** SymPy `simplify(F(R=P/kTln2) − ηP/c) = 0` [LOLOS]; η_Lambert = 2/3 dari integral fluks-berbobot ∫cos²θ sinθ dθ / ∫cosθ sinθ dθ pada [0, π/2] [LOLOS simbolik]; F numerik identik pada T ∈ {30, 100, 300, 1000, 3000} K, P = 1 MW (selisih relatif < 1e−12).

**Konsekuensi.** Mesin buang-Landauer ADALAH roket foton dengan pembukuan bit; ia tidak pernah melebihinya (F2 aman), dan mencapainya hanya pada η → 1.

### 1.3 Angka: thrust per watt dan "Isp informasional"

| Besaran | Nilai | Syarat |
|---|---|---|
| Thrust/W, kolimasi sempurna (η=1) | 3.335641e−09 N/W | batas atas L1 |
| Thrust/W, radiator datar Lambertian (η=2/3) | 2.223761e−09 N/W | pemancar termal satu-sisi realistis |
| Thrust/W, radiator isotropik (η=0) | 0 | wahana konvensional |

**Isp informasional** — tiga definisi, dengan penilaian kebermaknaan:

1. **Bit per impuls** (η=1): R/F = c/(k_B T ln 2) = **1.044217e+29 bit/(N·s)** @300 K; 3.132651e+28 @1000 K; 1.044217e+31 @3 K. Bergantung suhu → BUKAN invarian mesin; menyesatkan bila dikutip tunggal.
2. **Impuls per bit**: k_B T ln 2/c = 9.576555e−30 N·s/bit @300 K (kebalikan definisi 1).
3. **Kecepatan-buang efektif** (paling bermakna, sejajar Isp roket): buangan energi E membawa massa-ekuivalen E/c². Maka v_eff = F/(ṁ) = ηc, dan Isp = ηc/g₀ = **3.057032e+07 s** (η=1) atau **2.038022e+07 s** (η=2/3) — sama dengan roket foton, tak bergantung suhu maupun laju bit. Ini definisi yang saya rekomendasikan: ia jujur menunjukkan bahwa "informasional" tidak menambah apa pun pada Isp.

### 1.4 Suhu operasi optimal — model radiator Stefan-Boltzmann

Radiator luas A, emisivitas ε=1, membuang P = σAT⁴. Fakta kunci dari L1: **F tidak bergantung T** — suhu hanya menukar *ongkos per bit* dengan *ukuran radiator*:

| T (K) | A per MW (m²) | R_bit (bit/s per MW) | F Lambertian (N per MW) |
|---|---|---|---|
| 3000 | 2.177225e−01 | 3.483133e+25 | 2.223761e−03 |
| 1000 | 1.763552e+01 | 1.044940e+26 | 2.223761e−03 |
| 300 | 2.177225e+03 | 3.483133e+26 | 2.223761e−03 |
| 100 | 1.763552e+05 | 1.044940e+27 | 2.223761e−03 |
| 30 | 2.177225e+07 | 3.483133e+27 | 2.223761e−03 |

Monotonisitas terverifikasi numerik: E/bit naik dengan T; A/W turun dengan T ∝ T⁻⁴; thrust per luas radiator $F/A = (2/3)\sigma T^4/c$ naik dengan T (1.021374e−06 N/m² @300 K → 1.021374e−02 N/m² @3000 K).

**Kesimpulan suhu optimal:** tidak ada optimum interior pada metrik thrust (F konstan). Optimum ditentukan kendala rekayasa: (a) memaksimalkan *bit terhapus per watt* → T serendah mungkin (dibatasi luas/massa radiator ∝ T⁻⁴); (b) memaksimalkan *thrust per massa radiator* → T setinggi mungkin (dibatasi material). Trade-off murni rekayasa, bukan termodinamika informasi.

### 1.5 Pertanyaan penelitian: adakah keuntungan riil dari akuntansi informasi?

**(a) Daur-ulang panas komputasi onboard — YA, ini satu-satunya keuntungan riil.**
Komputer wahana 1 MW WAJIB membuang panasnya bagaimanapun (hukum kedua; komputer riil ireversibel). Perbandingan pada anggaran daya SAMA:

| Konfigurasi buangan panas 1 MW | F (N) | % dari P/c | Ongkos tambahan |
|---|---|---|---|
| Radiator isotropik (praktik baku) | 0 | 0% | — |
| Radiator datar Lambertian satu-arah | 2.223761e−03 | 66.7% | orientasi radiator saja |
| Kolimator/antena termal ideal (η→1) | 3.335641e−03 | 100% | optik termal besar |
| Roket foton terdedikasi | 3.335641e−03 | — | **+1 MW daya ekstra** |

Thrust "gratis" hingga 2/3 P/c hanya dengan menghadapkan radiator ke belakang — bukan fisika baru (satelit riil mengalami gaya radiometrik ini sebagai gangguan), tapi akuntansi informasinya jujur: panas Landauer komputasi adalah propelan foton yang sudah dibayar. Catatan kejujuran: komputer CMOS riil menghapus ~1e+18 bit/s per MW, faktor ~2.9e−09 dari batas Landauer 3.483133e+26 bit/s — tetapi L1 menjamin F hanya bergantung P, bukan R, jadi inefisiensi Landauer TIDAK mengurangi thrust-gratis ini.

**(b) Reversible computing — mengurangi, bukan menambah.** Komputasi reversibel (Bennett 1982) menekan P_buang → γP (γ ≪ 1) untuk beban komputasi sama; thrust-gratis ikut turun proporsional (2.223761e−04 N pada γ=0.1). Anggaran berubah: reversible computing menguntungkan misi (hemat energi) tapi memiskinkan "knalpot informasi". Tidak ada paradoks — thrust selalu milik daya, bukan milik operasi logika.

**(c) Beban ganda memori (tulis-ulang).** Menulis bit ke register yang sudah berisi = hapus + tulis; siklus tulis-ulang membayar k_B T ln 2 per bit persis sekali per penghapusan (Bennett). Akuntansinya sudah tercakup di R; tidak ada saluran thrust tambahan. [TERBUKTI-di-sini via L1: semua saluran panas berujung η·Q̇/c.]

**Vonis Langkah 1.** Mesin buang-Landauer **identik-trivial dengan roket foton** pada level batas (L1); satu-satunya keuntungan non-trivial adalah *pemanfaatan ganda* panas buangan komputasi yang sudah wajib ada — rezim di mana akuntansi informasi mengubah desain (arahkan radiatormu!) tanpa mengubah fisika.

---

## 2. LANGKAH 2 — Demon Maxwell fotonik

### 2.1 Model minimal

**Definisi M2.** Layar luas A di medan radiasi lingkungan. Tiap elemen punya "pintu" per-mode: demon mengukur arah datang foton (minimal 1 bit: depan/belakang), lalu (i) foton dari depan → pintu jadi cermin (pantul, transfer momentum), (ii) foton dari belakang → pintu transparan (lolos tanpa interaksi). Register demon di-reset tiap siklus pada suhu kerja T_d (Bennett 1982: reset inilah yang membayar; pengukuran sendiri bisa gratis, Sagawa-Ueda 2008/2010 mengikat kerja terpanen ≤ k_B T I_mutual).

### 2.2 Teorema T2 (gaya demon di bak isotropik)

**Pernyataan.** Di bak foton isotropik bersuhu T_rad dengan rapat energi u = aT_rad⁴, gaya neto maksimum per luas layar demon adalah

$$\frac{F}{A} = \frac{u}{3}$$

sedangkan layar pasif apa pun (cermin, serap, apa pun yang pasif-simetris waktu) memperoleh **nol** gaya neto.

**Titik-gagal:** T2 gugur bila tekanan radiasi satu-sisi pada cermin di bak isotropik ≠ u/3, atau bila ada layar pasif yang memanen gaya neto dari bak isotropik (ini akan melanggar hukum kedua!).

**Bukti.** (1) Layar pasif: bak isotropik simetris kiri-kanan → fluks momentum kedua sisi sama → F=0; layar pasif yang menghasilkan F>0 dari satu reservoir termal akan menjadi mesin gerak abadi jenis kedua (F4). (2) Demon: sisi depan cermin menerima tekanan radiasi isotropik satu-sisi = u/3 (integral ∫₀¹ 2μ² dμ · u/2 = u/3, dicek simbolik); sisi belakang transparan = 0. Neto u/3. ∎

Angka CMB (T_rad = 2.725 K): $u = a T_{rad}^4$ = 4.171738e−14 J/m³; n_foton = 4.105008e+08 m⁻³; $\langle E\rangle = 2.7012 k_B T_{rad}$ = 1.016256e−22 J; fluks foton satu-sisi Φ_N = 3.076626e+16 m⁻²s⁻¹; **F/A = 1.390579e−14 N/m²**.

### 2.3 Teorema T3 (ketaksamaan neto: biaya Landauer vs perolehan)

**Pernyataan.** Biaya daya minimum demon per luas adalah P_d/A = Φ_N k_B T_d ln 2 (≥1 bit per foton yang digerbangi). Nisbah untung terhadap pemakaian daya yang sama pada roket foton adalah

$$G \equiv \frac{F_{demon}}{P_d/c} = \frac{4\langle E\rangle}{3 k_B T_d \ln 2} = K_G \frac{T_{rad}}{T_d}$$

dengan K_G = 4π⁴/(90 ζ(3) ln 2) = **5.195968**. Maka **G > 1 ⇔ T_d < K_G T_rad = 14.1590 K** (untuk CMB). Net gain positif atas layar pasif (yang memperoleh 0) selalu ada untuk T_d berhingga; net gain atas *pemakaian alternatif daya onboard* (roket foton) hanya pada jendela T_d < 14.16 K.

**Titik-gagal:** T3 gugur bila ada protokol demon dengan biaya < 1 bit per foton tergerbang yang tetap rektifikasi (mis. pengukuran kolektif per-banyak-foton yang lolos audit Bennett), atau bila ⟨E⟩/k_BT_rad ≠ π⁴/(30ζ(3)).

**Status hipotesis:** biaya ≥ k_B T_d ln 2 per operasi gerbang [DIWARISI: Landauer/Bennett; catatan — protokol pengukuran-kolektif berpotensi menekan biaya per foton di bawah 1 bit, TERBUKA, lihat §2.6]; statistik foton Planck [MAPAN].

**Bukti.** G = (u/3)/(Φ_N k_B T_d ln2/c) = (4/3)(Φ_E/Φ_N)/(k_B T_d ln 2) dengan Φ_E/Φ_N = ⟨E⟩ = [π⁴/(30ζ(3))] k_B T_rad; substitusi memberi bentuk tertutup. Monotonik turun di T_d; ambang G=1 pada T_d* = K_G T_rad. [Cek numerik 4000 titik: (G>1) ⇔ (T_d<T_d*) LOLOS.] Konsistensi F4: tiap siklus gerbang memproduksi entropi +k_B ln 2 (reset dibayar di T_d) > 0; tidak ada kerja neto dari satu reservoir — demon mengonsumsi daya onboard, bukan memanen CMB. ∎

**Jendela operasi pasif nyata:** T_cmb = 2.725 K < T_d < 14.159 K dapat dicapai radiator pasif (tanpa kulkas) karena T_d > T_cmb; supremum untung G → K_G = 5.196 saat T_d → T_cmb⁺ TIDAK tercapai (luas radiator buangan → ∞). Pendinginan aktif di bawah T_cmb tidak menolong: entropi reset akhirnya mendarat di radiator bersuhu T_r > T_cmb, biaya efektif per bit ≥ k_B T_r ln 2, sehingga G < K_G mutlak.

### 2.4 Teorema T4 (berkas searah: demon ≤ layar pasif)

**Pernyataan.** Untuk radiasi datang searah (foton surya di 1 AU), cermin pasif ideal memaksimalkan transfer momentum (2E/c per foton, F/A = 2S/c) dan setiap demon dengan biaya pengukuran > 0 **kalah ketat** dari cermin pasif berluas sama.

**Bukti.** Transfer momentum per foton berenergi E maksimum 2E/c (pantulan balik sempurna); cermin pasif mencapainya untuk SEMUA foton tanpa satu bit pun pengukuran. Setiap kebijakan gerbang menghasilkan transfer ≤ 2E/c per foton dan menambah biaya daya P_d = Φ_N k_B T_d ln 2 > 0 (yang thrust-ekuivalennya P_d/c justru bisa dipakai roket foton). Maka F_demon ≤ F_cermin dan neto-sumberdaya ketat lebih kecil. ∎

Angka 1 AU (S = 1361 W/m², T_eff surya 5772 K): cermin pasif F/A = 9.079615e−06 N/m² (serap: 4.539807e−06); fluks foton 6.322594e+21 m⁻²s⁻¹; biaya demon @T_d=300 K = 1.8152e+01 W/m² — **18,15 W/m² lebih boros daripada tidak mengukur sama sekali** (biaya ukur cermin pasif = 0), thrust-ekuivalen terbuang 6.055e−08 N/m². Satu-satunya tambahan yang bisa direktifikasi demon di 1 AU adalah komponen kontra-propagasi (≈ CMB): maksimum 1.391e−14 N/m² = **1.5e−09 kali** layar cermin — dapat diabaikan.

### 2.5 Perbandingan lintas-mekanisme (per m², per konteks)

| Mekanisme | F/A (N/m²) | Sumber daya | Catatan |
|---|---|---|---|
| Layar cermin surya 1 AU | 9.079615e−06 | eksternal (gratis) | juara mutlak per luas |
| Radiator anisotropik onboard (Lamb., 1361 W/m² buangan) | 3.027e−06 | onboard (bayar penuh) | = mesin Langkah 1 |
| Demon-CMB, T_d = 5 K | 1.390579e−14 | eksternal + biaya ukur onboard | G = 2.83 tapi absolut nihil |
| Layar pasif di CMB | 0 | — | bak isotropik |

Rasio layar-surya : demon-CMB = **6.5e+08**. Demon-CMB 1 km² menghasilkan F = 1.390579e−08 N dengan biaya ukur ≈ 1.47 W (@T_d=5 K) — untuk konteks, itu setara dorongan berat sebutir debu.

### 2.6 Vonis Langkah 2

**Celah rezim ADA tetapi hanya di bak isotropik/kontra-propagasi, dan orde besarnya nihil-praktis.** Tegas:
1. Terhadap layar pasif berluas sama di CMB: demon menang mutlak (u/3 vs 0) — rektifikasi fluktuasi adalah SATU-SATUNYA cara memanen momentum dari bak isotropik; besarnya 1.4e−14 N/m², sembilan orde di bawah layar surya.
2. Terhadap roket foton berdaya sama: demon menang hanya bila T_d < 5.196 T_rad (= 14.16 K untuk CMB; jendela pasif nyata 2.725–14.16 K, untung < 5.2×).
3. Untuk cahaya surya searah: demon KALAH ketat dari cermin pasif (T4); tidak ada rezim untung.
4. Semua hasil menghormati F4 (reset dibayar, Bennett 1982) dan F1 (pembawa momentum: foton lingkungan). Tidak ada pelanggaran F2 karena sumber momentumnya eksternal — kelasnya sama dengan layar, bukan roket.

**Utang terbuka U3:** protokol pengukuran-kolektif (satu pengukuran untuk banyak foton per mode termal — okupansi mode CMB pada puncak ≈ 0.2–1) berpotensi menekan biaya per foton di bawah k_B T_d ln 2; ini memperlebar jendela G tapi TIDAK menaikkan plafon absolut u/3 per luas (T2 tetap mengikat). Prioritas rendah: plafon absolutnya yang membunuh, bukan biayanya.

---

## 3. Batas-keberlakuan

**Dijamin:** L1 (η ≤ 1) eksak dalam elektrodinamika; T2–T4 eksak untuk model gerbang per-foton dengan biaya ≥ 1 bit/foton; semua angka pada asumsi benda-hitam ε=1 dan optika geometris.

**Tidak dijamin:** (i) biaya-minimum 1 bit/foton adalah batas-bawah universal semua protokol demon (U3 terbuka — pengukuran kolektif); (ii) efek difraksi/koherensi pada pintu berskala panjang-gelombang CMB (λ ~ mm; pintu sub-λ tidak diperlakukan); (iii) skema non-radiasi (tether, magnetosail) — di luar cakupan.

**Terhadap F1–F6:** kedua mekanisme LOLOS semua titik-gagal; tidak satu pun melampaui P/c untuk daya onboard (F2 utuh); tidak ada klaim fisika baru (F3 tidak dipicu); reset selalu dibayar (F4); tidak ada saluran non-lokal (F5); kerangka CMB adalah medium fisik nyata (F6 sah untuk demon-CMB).

## 4. Referensi

1. Landauer, R. (1961). IBM J. Res. Dev. 5, 183–191.
2. Bennett, C. H. (1982). Int. J. Theor. Phys. 21, 905–940.
3. Szilard, L. (1929). Z. Phys. 53, 840–856. (mesin satu-molekul, k_B T ln 2 per siklus ukur)
4. Sagawa, T. & Ueda, M. (2008). Phys. Rev. Lett. 100, 080403; (2010) Phys. Rev. Lett. 104, 090602. (hukum kedua umum dengan informasi bersama; kerja ≤ k_B T I)
5. Bérut, A. dkk. (2012). Nature 483, 187–189. (verifikasi eksperimen Landauer)
6. Forward, R. L. (1984). J. Spacecraft Rockets 21, 187–195. (laser-sail, pembanding F=2P/c)
7. Planck, M. (1914). The Theory of Heat Radiation. (statistik benda-hitam; u=aT⁴, tekanan u/3)
