# Analisis rezim Planck dalam kerangka SIG
### Skala tempat kediskretan ruang muncul — dan di mana SIG-statis gagal, dinamika wajib

**Status:** analisis fondasional + satu prediksi falsifiabel baru (reduksi dimensi UV)
**Rujukan:** PSI-SIG_Fondasi §6.3 (koreksi skala-Planck sbg prediksi), T4 (kurva d_s UV→IR)
**Source teruji:** tifpy_spectral.py, kode satuan Planck & kurva d_s in-line

---

## 1. Motivasi peneliti
"Rezim Planck adalah saat alam semesta awal terbentuk; t_Planck & l_Planck mengandung
rahasia awal." Dalam SIG ini punya makna harfiah: bila 1 edge ≈ l_P dan 1 langkah tumbuh
≈ t_P, maka **rezim Planck = rezim UV kurva difusi** (t difusi kecil) — skala tempat
"ruang tersusun dari simpul" menjadi kelihatan, bukan kontinu.

## 2. Satuan Planck (CODATA 2018)
| besaran | nilai |
|---|---|
| panjang l_P | 1.616×10⁻³⁵ m |
| waktu t_P | 5.391×10⁻⁴⁴ s |
| massa m_P | 2.176×10⁻⁸ kg |
| energi E_P | 1.221×10¹⁹ GeV |
| suhu T_P | 1.417×10³² K |
| volume V_P | 4.222×10⁻¹⁰⁵ m³ |
| densitas ρ_P | 5.155×10⁹⁶ kg/m³ |

**Korespondensi SIG:** langkah tumbuh Planck→sekarang = t_univ/t_P ≈ **8.1×10⁶⁰**.
Volume Hubble / V_P ≈ 5.3×10¹⁸². Ini "kedalaman" objek-blok (Lauh Mahfuz) dalam satuan
diskret: ordo 10⁶¹ langkah generatif. Angka besar tapi hingga — konsisten dgn objek-blok
diskret-lengkap (P3).

## 3. Uji tajam: reduksi dimensi spektral (prediksi QG kanonik)
Prediksi kokoh gravitasi kuantum lintas-program (CDT Ambjørn–Jurkiewicz–Loll; asymptotic
safety; Hořava–Lifshitz): **d_s mengalir 4 (IR) → 2 (UV/Planck)**. Ini tanda-tangan
universal "spacetime foam" di skala Planck. Pertanyaan: apakah SIG menampilkannya?

**Hasil (hiperkubik Z⁴, N=160000), tiga rezim kurva d_s(t):**
| rezim | t difusi | d_s | tafsir |
|---|---|---|---|
| UV (~Planck) | t<1 | **0.06 … 1.7** | kediskretan kisi; semua mode jenuh |
| menengah (geometrik) | 3 … 0.3/λ₁ | 3.9 … 4.9 (med 4.5) | plateau ruang makroskopik |
| IR (finite-size) | >0.3/λ₁ | jatuh → 0.6 | artefak ukuran-hingga |

## 4. Temuan (jujur & dua arah)
**Kisi statis TIDAK memberi reduksi 4→2.** Di UV, d_s jatuh ke ~0 (0.06), bukan
plateau di 2. Kurva memang *melewati* d_s=2 saat naik dari UV ke plateau, tapi tak
*berhenti* di sana — itu transit, bukan reduksi dimensi sejati (yang menuntut plateau-2
stabil di UV).

**Mengapa (fisis):** reduksi 4→2 adalah efek **dinamis** — datang dari fluktuasi
geometri kuantum / superposisi sejarah (CDT: rata-rata atas triangulasi). Struktur
**beku/statis** tak punya fluktuasi itu; UV-nya hanya menampakkan kediskretan telanjang
(mode Laplacian jenuh → d_s→0). Ini **bukan** kegagalan kisi sebagai geometri IR; ini
batas struktur statis di UV.

## 5. Makna untuk PSI — rezim Planck sebagai medan-uji dinamika
1. **Rezim Planck = tempat SIG-statis gagal dan T8 (dinamika) diperlukan.** Instinct
   peneliti benar: rahasia awal ada di UV — tapi ia hanya terbaca lewat aturan tumbuh
   dinamis, bukan kisi jadi. Ini memberi T8 **target UV** yang tajam.
2. **Prediksi falsifiabel BARU untuk SIG (naikkan ke fondasi §6.3):**
   > Aturan generatif SIG yang benar harus menghasilkan **d_s: 4→2** dari IR ke UV
   > (bukan 4→0 seperti kisi statis, bukan 4→4). Bila dinamika SIG gagal menampilkan
   > plateau-2 di UV, ia tak sejalan dgn konsensus QG → tekanan falsifikasi.
   Ini kriteria uji T8 yang konkret, di luar sekadar "d_IR=4".
3. **Suhu/densitas Planck** memberi kondisi-batas awal objek-blok: langkah tumbuh paling
   awal (n kecil) = keadaan energi/kelengkungan tertinggi. "Kondisi awal entropi-rendah"
   (§7.3 beban Kolmogorov) hidup di sini: benih minimal = titik entropi-terendah.

## 6. Prediksi terukur (kalau dinamika ditambahkan)
- **Dispersi bergantung-energi:** kisi diskret memberi relasi dispersi termodifikasi
  pada k mendekati 1/l_P → kecepatan cahaya bergantung-energi (uji: waktu-tiba foton GRB).
  Ordo koreksi: (E/E_P). Ini jalur SIG bisa *gagal* di data nyata — nilai falsifikasi.
- **Panjang minimal:** l_P sbg jarak-edge minimal → cutoff UV alami; tak ada struktur
  di bawah l_P (konsisten dgn generalized uncertainty principle).

## 7. Reproduksibilitas
- Satuan Planck: konstanta CODATA 2018, kode in-line §2.
- Kurva d_s(t): `lattice_eigs(S_hc,20)` + heat-trace; rezim dibagi pada t=1 & 0.3/λ₁.
- Figur: sig_Planck_rezim.png (a=kurva d_s UV→IR dgn rezim Planck, b=hierarki satuan Planck).

## 8. Kaitan ke peta jalan
Ini bukan tahap T-baru melainkan **analisis fondasional** yang memperkaya T8: memberi
kriteria UV (d_s→2) di samping kriteria IR (d_s→4). T8 kini punya DUA target: attractor
struktural (D4/24-sel, dari diskusi graf) DAN aliran dimensi 4→2 (dari sini).
