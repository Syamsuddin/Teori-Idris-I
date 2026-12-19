# Uji Ulang Relaksasi Driston: pemisahan sektor, waktu panjang, dan daftar nada

**Catatan kesalahan: 0 adendum sesudah tahap 2; 1 klausul cacat rumusan; 0 butir diselesaikan tidak buta.**

Klausul cacat: gerbang G5 pada tahap 1 memakai kisi teratur untuk mengkalibrasi penduga singularitas, dan gagal. Ia diperbaiki lewat adendum 1 sebelum tahap 2 dibekukan dan sebelum data nyata dibuka. Di luar pra-registrasi, Lema 78 dirumuskan sesudah hasil terlihat dan diberi label tidak buta.

Tanggal: 19 Desember 2026, selesai sekitar 10:31 WITA. Status jahitan: **dijahit 19 Des 2026 21:11 WITA** (neraca v48: B42, D20, D21; register; makalah §4.60; utang U-Relaksasi-Driston). ~~belum dijahit ke dokumen master~~

## Abstrak

Uji pertama (PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) menemukan bit awal Driston memudar dengan pangkat sekitar 1 pada 72 detak pertama, padahal ramalan generik tiga dimensi adalah 3/2. Dua bacaan belum terpisah: hukum itu asimtotik, atau hanya peralihan. Uji ulang ini memisahkan keduanya dengan tiga alat. Pertama, Lema 77 memecah relaksasi menjadi tiga sektor (skalar, foton, ubin) sehingga waktu panjang menjadi murah. Kedua, relaksasi dihitung sampai 400 detak pada kisi 256³. Ketiga, kerapatan keadaan ("daftar nada") tiap sektor diperiksa langsung. Prediksi saya yang dibekukan adalah "peralihan". Hasilnya: untuk sektor skalar prediksi itu **gugur**. Pangkat pada t = 100–400 adalah 1,03, dan kerapatan keadaan mempunyai dua puncak tajam tepat pada frekuensi gaung. Penyebabnya ditemukan sesudahnya dan dibuktikan (Lema 78): pada kristal K₄, nilai eigen μ = −1 dan μ = +1 dari matriks ketetanggaan simpul bertahan pada empat keluarga bidang di ruang momentum. Untuk sektor foton hasilnya **sebagian**: kerapatan keadaannya mempunyai tebing di ε = 0,479 dan gaungnya berfrekuensi tepat di sana, tetapi pangkat terukur 1,25 karena dua nada berlayangan.

## 1. Pernyataan

**Lema 77 (pemisahan sektor; teorema).** Tulis ε = 2 arcsin σ untuk nilai singular σ blok diskriminan jalan D2, dan untuk tiap sektor X

F_X(t) = rata-rata q dari Σ_pita cos(2 ε_X(q) t),

dengan sektor skalar s (blok sisi–simpul, 4 pita), sektor foton g (nilai singular tak nol blok sisi–muka, 2 pita), dan sektor ubin u (blok ubin–muka, 4 pita). Maka simpangan isi rata-rata tiap jenis Driston dari keadaan Néel adalah

δ_simpul = F_s/8, δ_sisi = −(F_s + F_g)/12, δ_muka = (F_g + F_u)/12, δ_ubin = −F_u/8.

*Bukti.* Menurut Lema 76, δ_x(t) = ½ S_x ⟨x| cos(2ht) |x⟩. Fungsi cos(2ht) hanya bergantung pada h². Menurut Lema 69, h blok luar-diagonal dalam basis Löwdin, sehingga h² blok-diagonal antara kolom (simpul, muka) dan baris (sisi, ubin). Karena d₁d₀ = 0 dan d₂d₁ = 0, blok simpul h² hanya memuat sektor skalar, blok sisi memuat skalar dan foton yang saling tegak lurus, blok muka memuat foton dan ubin, dan blok ubin hanya ubin. Mengambil teras per kelas dan membaginya dengan banyaknya orbital kelas (4, 6, 6, 4) memberi rumus di atas. ∎

*Uji jatuh (gerbang G1).* Rumus ini memulihkan keempat δ(t) uji pertama pada t = 0..72 dengan selisih maksimum 1,6 × 10⁻¹².

*Akibat.* F_g = −12 δ_sisi − 8 δ_simpul adalah relaksasi sektor foton murni. Secara numerik F_u = F_s persis (selisih maksimum 0 pada t = 0..400), jadi δ_ubin = −δ_simpul dan δ_muka = −δ_sisi: simpul berpasangan dengan ubin, sisi dengan muka.

**Lema 78 (bidang datar K₄; teorema, dirumuskan sesudah hasil terlihat, tidak buta).** Misalkan A(q) = 3·I − D†D/c, dengan D blok diskriminan sisi–simpul dan c = 0,100591 kuadrat koefisien benderanya. Maka A(q) matriks Hermite 4×4 berdiagonal nol dengan |A_ij| = 1 untuk i ≠ j (matriks ketetanggaan Bloch graf hasil bagi K₄). Tulis φ_T = arg(A_ij A_jk A_ki) untuk keempat segitiga T graf itu. Maka

det(A + 1)² = 16 Π_T (1 − cos φ_T), det(A − 1)² = 16 Π_T (1 + cos φ_T).

*Bukti.* Untuk matriks Hermite 4×4 berdiagonal nol dan berentri luar-diagonal bermodulus satu, det(μ − A) = μ⁴ − 6μ² − 2Tμ + 3 − 2C, dengan T = Σ cos φ atas empat segitiga dan C = Σ cos ψ atas tiga siklus-4. Orientasikan keempat muka tetrahedron ke luar: φ₁ + φ₂ + φ₃ + φ₄ ≡ 0, dan tiap siklus-4 adalah batas dua muka bertetangga, sehingga C = cos(φ₁+φ₂) + cos(φ₂+φ₃) + cos(φ₃+φ₁). Dengan u = (φ₁+φ₂)/2, v = (φ₂+φ₃)/2, w = (φ₃+φ₁)/2 diperoleh T = 4 cos u cos v cos w dan C + 1 = 2(cos²u + cos²v + cos²w) − 2. Maka

det(−1 − A) = 2(T − C − 1) = 4(1 − cos²u − cos²v − cos²w + 2 cos u cos v cos w) = 16 sin(φ₁/2) sin(φ₂/2) sin(φ₃/2) sin((φ₁+φ₂+φ₃)/2),

memakai identitas 1 − cos²u − cos²v − cos²w + 2 cos u cos v cos w = 4 sin((u+v+w)/2) sin((−u+v+w)/2) sin((u−v+w)/2) sin((u+v−w)/2). Mengkuadratkan dan memakai φ₄ = −(φ₁+φ₂+φ₃) memberi rumus pertama. Rumus kedua mengikuti dari det(1 − A) = −2(T + C + 1) dengan menggeser u → u + π. ∎

*Uji jatuh.* Pada 2000 titik q acak: maks |diag A| = 1,4 × 10⁻¹¹; maks ||A_ij| − 1| = 4,6 × 10⁻¹²; selisih ruas kiri dan kanan 1,7 × 10⁻⁹ dan 1,4 × 10⁻⁸ pada skala 247.

**Akibat 79 (bidang datar dan nada panjang; langkah pertama teorema, langkah kedua argumen yang didukung numerik).**

(a) Fluks segitiga linear dalam momentum: φ_T = n_T·θ dengan n_T = (1,0,0), (0,1,0), (0,0,1), (1,−1,1) (dibaca numerik). Jadi μ = −1 adalah nilai eigen A(q) tepat pada empat keluarga bidang n_T·θ ≡ 0, dan μ = +1 tepat pada n_T·θ ≡ π. Pada bidang-bidang itu satu fase eigen skalar terkunci di

ε₋ = 2 arcsin √(4c) = 1,374265, ε₊ = 2 arcsin √(2c) = 0,930249 rad per detak,

berapa pun dua komponen momentum lainnya. Uji jatuh: pada 300 titik acak di tiap keluarga bidang φ_T = 0, jarak fase eigen terdekat dari ε₋ paling besar 3,7 × 10⁻¹².

(b) Di garis potong dua bidang, det(A ± 1) berbentuk hasil kali dua jarak, sehingga pita berbentuk pelana dua dimensi yang seragam sepanjang garis. Bentuk itu memberi kerapatan keadaan yang divergen logaritmik, dan menurut Lema 76 gaung yang meluruh seperti t⁻¹ dengan frekuensi 2ε₋ dan 2ε₊. Bagian (b) belum dibuktikan lengkap (perlu ∂det/∂μ ≠ 0 di sepanjang garis kecuali di titik terisolasi); ia didukung hasil P1–P3 di bawah.

## 2. Pra-registrasi

| Berkas | sha256 |
|---|---|
| prereg_RelaksasiDriston2_tahap1_2026-12-19.json | f8c1816309a1430c8146f6b4a96e03d04483347880cd283d13642bae2859cb2b |
| adendum1_RelaksasiDriston2_2026-12-19.json | 03fb0b5733206a7dc20d7fec14bdf582db997a03ffa035a0a21ae29a97535d00 |
| prereg_RelaksasiDriston2_tahap2_2026-12-19.json | 05a15f9150373ef71e084350a811a9d7f535550a3952fc4ef50c6c08b952343a |
| cepat_lib.py (kode) | 367914e05e994a2de3eb342557d1d2f64214c4864f6d19f29453fa177b1740ae |

Yang tidak buta sejak awal: pangkat sekitar 1 pada t ≤ 72 dan frekuensi ekor 2,76 (simpul) serta 0,88 (sisi) dari uji pertama. Yang buta: semua nilai pada t > 72, relaksasi per sektor, dan bentuk kerapatan keadaan.

Penyimpangan yang dicatat:

1. Rancangan pertama tahap 1 (lebar bin 10⁻⁵, ambang G2 10⁻⁸) diganti sebelum dibekukan dan sebelum gerbang dijalankan, karena taksiran galat pembulatan bin menunjukkan ambang itu tak tercapai.
2. Cap waktu tahap 1 tertulis 10:27, padahal berkas dibekukan sekitar 10:22. Urutan kejadian benar; jamnya salah. Koreksi dicatat di adendum 1.
3. G5 gagal (kubus 3D: s = 0,21). Diagnosis: kisi teratur membuat histogram berbutir. Adendum 1 mengganti sumber data penduga singularitas menjadi q acak; penduga dan ambang tidak berubah. Saat itu histogram data nyata sudah tersimpan tetapi belum dibuka.
4. Ambang bawah P2 dipasang 0,30 (bukan 0,35) di tahap 2, sebelum data nyata dibuka, karena kalibrasi menunjukkan singularitas akar sejati terbaca 0,41.

## 3. Gerbang

| Gerbang | Isi | Hasil | Vonis |
|---|---|---|---|
| G1 | Lema 77 lawan uji pertama, t ≤ 72 | maks 1,6 × 10⁻¹² | lulus |
| G2 | histogram lawan jumlah langsung, N = 64 | maks 1,3 × 10⁻⁷ | lulus |
| G3 | N = 224 lawan N = 256, t ≤ 400 | maks 2,2 × 10⁻⁷ | lulus |
| G4 | penduga pangkat pada ½J₀(4t)^d | 0,500; 1,003; 1,507 | lulus |
| G5 | penduga singularitas, kisi teratur | 3D: s = 0,21 | **gagal** |
| G5′ | sama, sampel acak (adendum 1) | 3D: letak 1,335, s = 0,41; 2D: letak 0,300, s = 0,01 | lulus |

## 4. Hasil

Data waktu: kisi teratur 256³, t = 0..400. Data kerapatan keadaan: 1,6 × 10⁷ titik q acak.

| Besaran | Sektor skalar | Sektor foton |
|---|---|---|
| Pangkat α pada t = 100–400 | 1,029 | 1,250 |
| Pangkat α dari N = 224 (kendali K1) | 1,029 | 1,250 |
| Besar gaung, jendela pertama → terakhir | 0,0354 → 0,0129 | 0,0345 → 0,0121 |
| Frekuensi puncak periodogram | 2,749 | 0,956 |
| Letak fitur tertajam kerapatan keadaan | ε = 1,377 | ε = 0,479 |
| Pangkat skala s fitur itu | −0,39 | 0,13 |
| Frekuensi yang diramalkan fitur itu | 2,754 | 0,958 |
| Rentang pita | 0,002–1,779 | 0,002–0,556 |

| Prediksi | Aturan beku | Skalar | Foton |
|---|---|---|---|
| P1 pangkat | [1,30; 1,70] lolos; ≤ 1,15 gugur | **gugur** | sebagian |
| P2 jenis singularitas | s dalam [0,30; 0,70] lolos; ≤ 0,15 gugur | **gugur** | **gugur** |
| P3 frekuensi cocok | selisih ≤ 0,03 lolos | lolos (0,005) | lolos (0,002) |
| Vonis menurut pemetaan beku | | nada panjang asimtotik | sebagian |

Prediksi saya ("peralihan menuju 3/2") gugur untuk sektor skalar. Ini ramalan saya yang kedua tentang pangkat ini yang meleset.

Deskriptif:

- Sektor skalar: t × besar gaung tetap di antara 4,08 dan 4,50 dari t ≈ 35 sampai t ≈ 325. Jadi besar gaung F_s ≈ 4,2/t, dan untuk Driston simpul |δ| ≈ 0,52/t (akar rata-rata kuadrat).
- Fitur kerapatan keadaan skalar berikutnya: ε = 0,927 (s = −0,33), 1,625 (0,24), 1,575 (0,55), 0,647 (0,51). Periodogram skalar mempunyai puncak kedua di 1,8605 dengan tinggi 0,66 kali puncak utama.
- Pembanding dengan Lema 78 (tidak buta): 2ε₋ dilipat = 2,74853 lawan puncak terukur 2,749; 2ε₊ = 1,86050 lawan 1,8605. Kisi periodogram berlangkah 0,0005.
- Sektor foton: pangkat lokal antar-jendela berayun dari −0,57 sampai 2,43, tanda layangan, bukan hukum pangkat tunggal. Fitur berikutnya: tepi atas pita ε = 0,555 (s = 0,50, jenis akar).
- Driston sisi (campuran dua sektor): α = 1,144.

![Daftar nada dan gaung Driston](nada_Driston.png)

Panel a: kerapatan keadaan sektor skalar (garis utuh) dan foton (garis putus) terhadap fase eigen; dua angka menandai nilai Lema 78. Panel b: t kali besar gaung terhadap waktu; garis datar berarti hukum 1/t, dan garis titik-titik menunjukkan arah yang akan terlihat bila hukumnya t⁻³ᐟ².

## 5. Tafsir dan batas

1. **Ambiguitas uji pertama terpecahkan untuk sektor skalar.** Hukum t⁻¹ bukan peralihan. Ia bertahan satu dekade waktu dan mempunyai sebab struktural yang terbukti: graf hasil bagi kristal K₄ adalah tetrahedron, dan keempat segitiganya masing-masing mengunci satu nada pada satu keluarga bidang momentum.
2. **Dua nada panjang itu bebas parameter.** ε₋ dan ε₊ hanya bergantung pada c, yang ditetapkan bobot Hodge. Dalam satuan energi (Lema 21–22): 3,06 dan 2,07 ħc/ℓ. Dalam satuan Planck nilai itu bersyarat pada C12.
3. **Sektor foton belum tuntas.** Tebing di ε = 0,479 dan kecocokan frekuensi mendukung hukum t⁻¹ juga, tetapi pangkat terukur tercemar nada kedua dari tepi atas pita. Asal tebing itu belum diturunkan.
4. **Batas cakupan.** Hanya materi bebas, tanpa interaksi, tanpa medan tautan dinamis, tanpa gravitasi. Hanya isi lokal Driston yang diuji, bukan pertumbuhan keterjeratan. Interaksi diduga memotong nada panjang; itu belum diuji.
5. **Pustaka.** Struktur pita ikatan-ketat jaring srs (kristal K₄) sudah dikaji di luar; saya belum memeriksa apakah faktorisasi Lema 78 sudah dikenal. Jangan diklaim baru sebelum diperiksa.

## 6. Usulan entri neraca (belum dijahit)

- Lema 77 dan Lema 78: teorema, dengan uji jatuh numerik.
- Akibat 79(b): argumen yang didukung numerik.
- Satu entri gugur: "pangkat relaksasi sekitar 1 pada sektor skalar adalah peralihan menuju hukum generik t⁻³ᐟ²" (pasca-registrasi, 19 Des).
- Satu entri sebagian diuji: hukum relaksasi sektor foton.

## 7. Uji ulang yang diusulkan (aturan 7)

- UR-3, sektor foton: cocokkan F_g(t) dengan dua nada (frekuensi 0,958 dan tepi pita) berpangkat bebas, dan turunkan asal tebing ε = 0,479 secara analitik seperti Lema 78.
- UR-4, bukti lengkap Akibat 79(b): bentuk pelana di sepanjang garis potong bidang dan koefisien 1/t.
- UR-5, interaksi: apakah kopling ke medan tautan memotong nada panjang (menyambung ke cabang pra-termal C15).

## Rujukan yang dipakai dan diperiksa

Dokumen Project: PSI-SIG_UjiRelaksasiDriston_2026-12-19.md (Lema 76, hasil uji pertama); Definisi_Driston_K4_2026-12-19.md; naskah Lema 21–22, 58–59, 69 di Teori_Idris_Makalah_v82.md. Tidak ada pustaka luar yang dirujuk.

Berkas hasil: RelaksasiDriston2_hasil.json, RelaksasiDriston2_delta.csv, RelaksasiDriston2_lema78.json, gerbang_RelaksasiDriston2.json, nada_Driston.png.
