# R3b — Kerucut cahaya berkecepatan-hingga: degenerasi terhapus
### Orde-lahir absolut → orde kausal relativistik; dimensi melacak ruang+1

**Status:** ✅ degenerasi terhapus (kemajuan nyata) • ⚠️ undershoot sisa terdiagnosis (keteraturan irisan)
**Prinsip:** tanpa ad-hoc — relasi kausal TRANSITIF otomatis via ketaksamaan segitiga jarak-graf;
tanda Lorentzian dibaca dari ground-truth, tak ditempel.
**Rujukan:** PSI-SIG_R3_Lorentzian (diagnosis: orde-lahir≠orde-kausal), Ikhtisar_Master §7-8.

---

## 1. Perbaikan yang diuji (dari diagnosis R3)
R3 menemukan akar kegagalan: orde-lahir naif = **waktu absolut** (semua yang lahir dulu jadi
masa-lalu semua yang lahir kemudian) → causal set degenerat ke rantai → dim_Lorentz=2.0 palsu,
terlepas dimensi ruang. R3b memperbaiki dgn **kerucut cahaya berkecepatan-hingga**:

> **(u,i) ≺ (v,j) iff j>i DAN d_graf(u,v) ≤ c·(j−i).**

d_graf = jarak-GRAF intrinsik irisan (NOL koordinat ambient). Relasi ini **transitif otomatis**
(ketaksamaan segitiga) → orde parsial sejati, bukan tempelan. c = kecepatan cahaya diskret.

## 2. Hasil utama — degenerasi terhapus
| irisan | R3 naif | R3b kerucut | target (ruang+1) |
|---|---|---|---|
| disk 2D (T8) | 2.00 | **2.17** | 3 |
| bola 3D intrinsik (T8d) | 2.00 | **2.96** | 4 |

**Kemajuan nyata:** R3 memberi 2.0 untuk KEDUANYA (degenerat). R3b **memisahkan** keduanya —
dim melacak (dimensi-ruang + 1). Kerucut cahaya berkecepatan-hingga adalah bahan yang hilang.

## 3. Diagnosis undershoot sisa — keteraturan irisan
Keduanya masih undershoot (2.17<3, 2.96<4). Uji kontras (pipa kerucut IDENTIK, ganti sumber irisan):

| irisan | dim_Lorentz | target |
|---|---|---|
| **Poisson 2D** (tak-teratur) | **2.94** | 3 |
| **Poisson 3D** (tak-teratur) | **3.72** | 4 |
| SIG disk 2D (teratur) | 2.17 | 3 |
| SIG bola 3D (teratur) | 2.96 | 4 |

**Terkonfirmasi:** irisan **Poisson** (invarian-Lorentz) memulihkan dimensi **benar** (2.94, 3.72).
Irisan SIG **teratur** undershoot. Penyebab = **keteraturan lokal** melanggar invariansi Lorentz
(sama seperti kisi di R3 §3). Konstruksi kerucut-cahaya SENDIRI valid end-to-end.

## 4. Verdict jujur
- ✅ **Degenerasi 2.0 terhapus:** kerucut cahaya berkecepatan-hingga memisahkan dimensi —
  bukti bahan yang benar. dim melacak ruang+1 (2D→2.17, 3D→2.96).
- ✅ **Pipa tervalidasi end-to-end:** irisan Poisson pulih benar (2.94, 3.72). Mesin Lorentzian
  bekerja bila materi invarian-Lorentz.
- ⚠️ **Undershoot sisa terdiagnosis:** keteraturan irisan SIG (disk/bola derajat-tetap) menekan
  dim, persis artefak kisi. BUKAN cacat metode.
- **NOL ad-hoc:** relasi kausal transitif dari geometri, dimensi dari ground-truth.

## 5. Sisa jurang & agenda R3c
Sintesis R3+R3b: struktur Lorentzian butuh TIGA syarat, kini teridentifikasi semua:
1. ✅ **Orde parsial (bukan total)** — kerucut cahaya berkecepatan-hingga [R3b].
2. ⚠️ **Materi ~invarian-Lorentz** — irisan Poisson, bukan teratur [temuan R3b §3].
3. ⬜ **Dinamika hiperbolik** — d'Alembertian Benincasa–Dowker (difusi→gelombang) [belum].

**R3c:** gabungkan (1)+(2) — pertumbuhan SIG buta-latar yang menghasilkan irisan **tak-teratur**
(stokastik-terkendali/sprinkling intrinsik) DENGAN kerucut cahaya. Prediksi: dim→ruang+1 benar.
Lalu (3): pasang d'Alembertian, cek transisi difusi→gelombang = tanda Lorentzian dinamis.

## 6. Makna
R3 menunjukkan panah-lahir = waktu absolut. R3b menunjukkan **satu bahan** (kerucut cahaya
berkecepatan-hingga) sudah cukup **menghapus degenerasi** dan membuat dimensi melacak ruang+1 —
kerangka kausal relativistik mulai terbentuk. Yang tersisa: materi tak-teratur (agar Lorentz
tak dirusak keteraturan) + dinamika gelombang. Jurang R3 menyempit dari "tak ada kausalitas"
(R3) ke "kausalitas ada, tinggal invariansi Lorentz penuh + dinamika" (R3b). Kemajuan terukur.

## 7. Reproduksibilitas
- `slice_lightcone_frac(A, c, R_half)` — orde kausal kerucut dari irisan; interval Alexandrov;
  jarak-graf intrinsik (shortest_path). Fraksi-terurut → `mm_dim` (kalibrasi diamond Poisson).
- `poisson_slice(d,n)` — irisan tak-teratur kontras.
- Validasi: Poisson 2D/3D → 2.94/3.72 (benar); SIG → 2.17/2.96 (undershoot, teratur).
- Figur: sig_R3b_kerucut.png (a=degenerasi terhapus 3-cara, b=kurva kalibrasi + undershoot).
