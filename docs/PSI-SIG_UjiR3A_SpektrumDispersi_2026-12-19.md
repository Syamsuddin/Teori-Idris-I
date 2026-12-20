# Uji R3 tahap A: dapatkah dispersi D2 saja memberi spektrum primordial yang hampir datar?

**Catatan kesalahan: 0 adendum sesudah tahap 2; 0 klausul cacat rumusan; 0 butir diselesaikan tidak buta.**

Satu penyimpangan eksekusi dicatat di tahap 2: pustaka memakai nama fungsi numpy yang sudah dihapus, diperbaiki sebelum ada nilai terbaca.

Tanggal: 19 Desember 2026, selesai sekitar 11:19 WITA. Status jahitan: **dijahit 19 Des 2026 21:11 WITA** (neraca v48: B43; register; makalah §4.61; utang U-Aturan-Pemuaian, U-Laju-Sinar). ~~belum dijahit ke dokumen master~~

## Abstrak

Rancangan uji R3 (Rancangan_UjiR3R2_SpektrumPrimordial_2026-12-19.md) menduga bahwa mekanisme reduksi dimensi Amelino-Camelia dkk., bila dipakai langsung pada dispersi proses D2, tidak dapat menghasilkan spektrum fluktuasi vakum yang hampir datar. Tahap A menguji dugaan itu. Dua lema dibekukan lebih dulu dan keduanya berdiri. Dimensi spektral ruang D2 menuju 0 di UV, bukan 1 seperti model rujukan (Lema 80). Kemiringan spektrum vakum n_s − 1 tidak pernah turun di bawah 2 pada cabang tak bercelah mana pun, di 303 arah, dari pusat sampai batas zona Brillouin; lebar jendela hampir datar adalah nol (Lema 81). Ketiga gerbang kalibrasi lulus dan semua prediksi yang dibekukan lolos. Vonis: keluarga mekanisme "spektrum hampir datar dari dispersi D2 saja, tanpa pemuaian" **tertutup**. Ini hasil negatif bagi harapan R3. Tahap ini tidak membandingkan apa pun dengan pengamatan; perbandingan dengan n_s dan r tetap menunggu aturan pemuaian.

## 1. Pernyataan

Kemiringan spektrum vakum medan bebas berdispersi ω(k) adalah

T(k) = n_s − 1 = d ln Δ² / d ln k = 3 − d ln ω / d ln k, dengan Δ²(k) ∝ k³/ω(k).

Dimensi spektral ruang suatu sektor adalah d_s(s) = −2 d ln P/d ln s, dengan P(s) rata-rata zona dari Σ_pita exp(−s ε²).

**Lema 80 (dimensi UV; teorema; label pra-registrasi A1).** Untuk setiap sektor proses D2, d_s(s) ≤ 2 s ε_maks², sehingga d_s → 0 saat s → 0.

*Bukti.* d_s(s) = 2s ⟨ε² e^{−sε²}⟩ / ⟨e^{−sε²}⟩. Fase eigen terbatas (Lema 58) dan zona Brillouin kompak, jadi ε² ≤ ε_maks² di dalam rata-rata. ∎

**Lema 81 (tidak ada jendela datar; teorema bersyarat pada dua tetapan terhitung; label A2).** Misalkan pada zona Brillouin pertama suatu cabang memenuhi m|q| ≤ ε(q) ≤ M|q| dengan 0 < m ≤ M. Maka pada setiap jendela satu dekade [k₁, 10k₁] sepanjang sinar di dalam zona, rata-rata T terhadap ln k memenuhi

⟨T⟩ = 3 − log₁₀( ε(10k₁)/ε(k₁) ) ≥ 2 − log₁₀(M/m).

Jadi jendela satu dekade dengan |T| ≤ 0,1 mustahil bila log₁₀(M/m) < 1,9.

*Bukti.* ε(10k₁) ≤ 10 M k₁ dan ε(k₁) ≥ m k₁, sehingga nisbahnya paling besar 10 M/m. ∎

## 2. Pra-registrasi

| Berkas | sha256 |
|---|---|
| prereg_R3A_SpektrumDispersi_tahap1_2026-12-19.json | 10dcf51e71ec835e8b84468541c7249d43c5b393e51ea1c38b59dd0a028ec91d |
| prereg_R3A_SpektrumDispersi_tahap2_2026-12-19.json | 2aac9a6b5d9e249cc9a31931135385fdf10aed8587741637050e16375b90ed9a |
| prim_lib.py (sesudah perbaikan nama fungsi) | f6bf33d087134bbe43a406629f6bd059fa1d8a98c7ac046e526643949b5f7ada |

Yang terlihat sebelum tahap 1 beku: hanya konvensi peta momentum (θ = T_m q; sebaran isotropi 1,8 × 10⁻⁸) dan bentuk zona Brillouin (dodekahedron rombik). Butir sebaran pada gerbang G3 karena itu tidak buta dan ditulis demikian di tahap 1.

Catatan konvensi: angka 2 di rancangan adalah dimensi ruang-waktu model rujukan, yaitu 1 (waktu kontinu) + 1 (ruang). Penduga di sini mengukur bagian ruang, jadi nilai yang diketahui untuk model rujukan adalah 1 di UV dan 3 di IR.

## 3. Gerbang

| Gerbang | Isi | Hasil | Vonis |
|---|---|---|---|
| G1 | model rujukan ω² = k²(1 + k⁴) | d_s UV 1,000004; IR 3,000000; T = 2,000000 dan 7 × 10⁻¹²; jendela datar mulai k = 2,105, lebar 2,677 dekade | lulus |
| G2 | kisi kubik sederhana | M/m = 1,570796 (π/2); T batas [100] = 2,99988; T terkecil 2,000001; lebar 0 | lulus |
| G3 | peta momentum K₄ | laju IR 0,3171614 pada ketiga cabang (= 2κ, Lema 21); sebaran ≤ 1,8 × 10⁻⁸ | lulus |

## 4. Hasil

Sinar: 300 arah Fibonacci ditambah [100], [110], [111]; 400 titik k per sinar dari 10⁻³ k_BZ sampai k_BZ. Titik acak: 200.000 di zona pertama. Dimensi spektral: 1,6 × 10⁷ titik q acak (histogram uji relaksasi kedua, dipakai ulang).

| Besaran | Skalar | Foton (dua pita, sama) |
|---|---|---|
| M/c | 1,00000003 | 0,99999969 |
| m/c | 0,7954 | 0,5567 (di batas zona arah [111]) |
| M/m | 1,257 | 1,796 |
| log₁₀(M/m) | 0,099 | 0,254 |
| T minimum di seluruh sinar | 2,0000 (di k terkecil) | 2,0000 (di k terkecil) |
| Lebar jendela \|T\| ≤ 0,1 | 0 | 0 |
| T di batas zona: min / median / maks | 2,41 / 2,85 / 3,00 | 2,83 / 2,95 / 3,00 |
| Bagian arah dengan T batas > 2 | 100% | 100% |
| Rata-rata T pada dekade teratas | 2,08 | 2,20 |

| Sektor | ε_maks | d_s(10⁻³) | batas Lema 80 | d_s(10³) |
|---|---|---|---|---|
| skalar | 1,7794 | 0,00285 | 0,00633 | 3,056 |
| foton | 0,5565 | 0,00038 | 0,00062 | 3,065 |
| ubin | 1,7794 | 0,00285 | 0,00633 | 3,056 |

| Prediksi beku | Vonis |
|---|---|
| A1: d_s(10⁻³) di bawah batas Lema 80, tiga sektor | **lolos** |
| K1: d_s(10³) dalam [2,9; 3,1], skalar dan foton | lolos |
| A2: log₁₀(M/m) < 1,9 dan lebar jendela < 1 dekade | **lolos** |
| A2 tajam: M/m ≤ 3; M = 2κ dalam 10⁻⁴; T minimum ≥ 1,5; lebar = 0 | keempat butir lolos, ketiga cabang |
| A3: T di batas zona > 2 pada ≥ 90% arah | lolos (100%) |

![Kemiringan spektrum dan dimensi spektral, D2 lawan model rujukan](R3A_kemiringan_spektrum.png)

Panel a: kemiringan n_s − 1 terhadap k untuk cabang skalar (garis utuh) dan foton (garis putus) proses D2; pita tipis adalah rentang antar-arah; garis titik-titik adalah model rujukan; pita abu-abu adalah sasaran hampir datar. Panel b: dimensi spektral ruang terhadap skala difusi.

Deskriptif (dilihat sesudah hasil, tidak buta):

- T ≥ 2 di semua titik, artinya ε(k)/k tidak pernah naik sepanjang sinar mana pun. Ini lebih kuat daripada Lema 81 dan belum dibuktikan.
- Fase eigen skalar di batas zona arah [100] adalah 0,9302488, sama dengan nada ε₊ Lema 78.
- Dimensi spektral foton melampaui 3 di skala menengah (puncak 4,01 di s ≈ 24) sebelum kembali ke 3; skalar memuncak di 3,25.

## 5. Tafsir dan batas

1. **Mengapa D2 berlawanan dengan model rujukan.** Model rujukan membutuhkan energi yang tumbuh lebih cepat dari momentum (ω ∝ k³). Pada proses D2 energi justru jenuh (Lema 58) dan momentum hidup di zona yang terbatas. Spektrum vakumnya karena itu biru di semua skala, makin biru menuju UV.
2. **Yang tertutup.** Keluarga "spektrum hampir datar dari dispersi D2 saja, tanpa pemuaian". Yang tidak tertutup: mekanisme yang memakai keadaan awal (tahap B) atau pemuaian (tahap C).
3. **Bukan perbandingan dengan data.** Tidak ada n_s atau r yang diramalkan. Rancangan sengaja tidak membekukan angka itu tanpa aturan pemuaian.
4. **Batas rumus.** Δ² ∝ k³/ω adalah fluktuasi vakum medan boson bebas. Untuk sektor foton pemakaian itu wajar; untuk sektor skalar, yang di bawah postulat kerja V1 berisi fermion, pemakaian itu formal.
5. **Tanpa interaksi.** Dispersi satu-partikel bebas.

## 6. Usulan entri neraca (belum dijahit)

- Lema 80: teorema. Lema 81: teorema bersyarat pada M/m terhitung.
- Satu entri gugur: "spektrum fluktuasi hampir datar dari dispersi D2 saja (mekanisme reduksi dimensi dipakai langsung)" (pasca-registrasi, 19 Des).
- Utang yang tetap terbuka: aturan pemuaian di jalur K₄ (U-Pantulan-Idris), syarat bagi tahap C.

## 7. Langkah berikut

- Tahap B (rancangan §2): apakah keadaan awal angkatan memberi korelasi jarak jauh berlantai positif pada kristal K₄. Dapat dikerjakan tanpa pemuaian.
- Tahap C tetap terhalang sampai aturan kelahiran sel dirumuskan sebagai postulat. Itu keputusan Pak Syams.
- Konjektur baru untuk diuji lebih keras: ε(k)/k tidak naik sepanjang sinar di zona pertama (akan memberi M = c dan T ≥ 2 sebagai teorema; terkait Proposisi 20).

## Rujukan yang dipakai dan diperiksa

- G. Amelino-Camelia, M. Arzano, G. Gubitosi, J. Magueijo, *Dimensional reduction in the sky*, Phys. Rev. D 87, 123532 (2013), arXiv:1305.3153. Dipakai lewat rancangan uji, yang mencatat abstraknya diperiksa 19 Des 2026; tidak diperiksa ulang di sesi ini. Dispersi ω² = k²(1 + k⁴) di sini adalah bentuk model yang dipakai sebagai gerbang, dengan nilai gerbang diturunkan analitik.
- Dokumen Project: Rancangan_UjiR3R2_SpektrumPrimordial_2026-12-19.md; PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md (Lema 21–22); PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md (Lema 58); PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md (Lema 77–78, histogram acak).

Berkas hasil: R3A_hasil.json, gerbang_R3A.json, R3A_kemiringan_spektrum.png.
