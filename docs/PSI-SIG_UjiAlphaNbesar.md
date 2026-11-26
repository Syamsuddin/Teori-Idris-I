# Uji Lever-Arm Diperpanjang (N≤24000) — Vonis Terminal Aksi-Lokal & Prediksi α→7/4

**Pertanyaan (dua-garpu dalam-satu-run):** (1) apakah α(N) turun ke 7/4=2−1/d lalu plateau (prediksi pra-registrasi analisis-α)? (2) apakah γ₀* menjadi size-invariant di ensemble-besar (garpu-terminal A27)?

**Vonis: KEDUANYA DIFALSIFIKASI-BERSIH. Keluarga aksi-lokal $S_{BD}-\gamma_0 r_{AB}^\alpha$ dengan $(\alpha,\gamma_0)$ KONSTAN GUGUR-TOTAL. α=1,84 dan 7/4 keduanya efek-finite-size, bukan konstanta.**

---

## 1. Data gabungan (N=300–24000, VPS)

| N | n-seed | S_BD/N | r_AB | γ₀*(α=1,84) |
|---|---|---|---|---|
| 300 | 6 | 20.3 | 2.041 | 5.794±1.678 |
| 600 | 6 | 37.3 | 2.806 | 5.749±0.756 |
| 1000 | 6 | 61.3 | 3.562 | 6.059±1.071 |
| 1500 | 6 | 80.7 | 4.243 | 5.714±0.646 |
| 2000 | 6 | 120.2 | 4.902 | 6.513±0.403 |
| 3000 | 6 | 154.8 | 5.919 | 5.915±0.784 |
| 5000 | 16 | 221.6 | 7.658 | 5.262±0.619 |
| 8000 | 16 | 322.0 | 9.544 | 5.088±0.217 |
| 12000 | 12 | 451.5 | 11.668 | 4.927±0.367 |
| 16000 | 8 | 548.2 | 13.456 | 4.599±0.403 |
| 20000 | 6 | 668.9 | 14.992 | 4.597±0.175 |
| 24000 | 4 | 722.7 | 16.430 | 4.197±0.209 |

62 sprinkle-baru (N=5000–24000), ~15 menit VPS. Estimator bit-identik run-sebelumnya (N=300 s0: sb=16,507 r_AB=2,0103 — verifikasi-kontinuitas).

## 2. Falsifikasi-1: γ₀-tunggal GUGUR (garpu-terminal A27)

γ₀*(α=1,84) **drift −28% monoton** atas 300–24000: Spearman **ρ=−0,83, p=8×10⁻⁴**, ~N^−0,08. 'Size-invariance' yang tampak pada 300–5000 (Spearman p=0,82 dulu) adalah **artefak lever-pendek + outlier N=2000** — hilang begitu lever diperpanjang. **Tidak ada γ₀ satu-angka.**

## 3. Falsifikasi-2: prediksi α→7/4 GAGAL

Prediksi pra-registrasi: α turun 1,84→1,75 lalu **plateau** di 2−1/d. Realita (α running jendela-4): α **tembus** 7/4 dan terus-turun ke ~1,5 tanpa-plateau. Rincian babak-baru (N=5000–24000):

- **p_ra = 0,488 → 0,5 BENAR** ✓ (graf-kausal-padat λ₂~d̄~N, seperti-diprediksi).
- **q = 1,77 TEMBUS 1,875** ✗ — S_BD/N tumbuh lebih-lambat dari 2−1/(2d) (p_sb turun 0,87→0,77).
- **α = 1,57 TEMBUS 1,75** ✗ — bukan-plateau.

Jadi separuh-prediksi (p_ra) benar, tapi komponen-q meleset → α_∞=2−1/d **difalsifikasi**.

## 4. Scan-k: bukan titik-tetap

Eksponen-k yang membuat γ_c/r_AB^k datar **bergeser 1,84 (lever-pendek) → 1,70 (lever-panjang)** — tak-ada eksponen-tetap. Konfirmasi: relasi-skala 'tersembunyi' dulu adalah kebetulan-lever-pendek.

## 5. Yang TETAP-benar (tak-gugur)

Mekanisme-seleksi-3-arah tidak-difalsifikasi: di **tiap-N** ada γ_c(N) yang manifold=minimum-global, dan r_AB tetap memisahkan tiga-fase. **Yang gugur adalah ke-size-invarian-annya** — kopling 'run' dengan skala, jadi tak-ada aksi-lokal-2-parameter-konstan yang memberi seleksi-4D universal.

## 6. Implikasi (jujur, tanpa-overclaim)

Seleksi-4D size-invariant, JIKA ada, butuh salah-satu dari: **(a)** aksi non-lokal; **(b)** kopling-berjalan bergaya-RG (γ₀ drift ~N^−0,08 **mungkin** RG-flow — tapi ini **hipotesis-baru** butuh-uji-tersendiri, TIDAK diklaim-menang di-sini); **(c)** normalisasi-intrinsik berbeda. Aksi-lokal-BD+f(r_AB) dengan parameter-konstan: **tertutup sebagai-jalan**.

## 7. Kejujuran

- Ini **hasil-negatif bersih dan dapat-diterbitkan** — persis fungsi garpu-terminal.
- **Anti-tuning teladan:** prediksi α→7/4 di-**pra-registrasi SEBELUM run**, dilaporkan **gagal** apa-adanya. Ini pembeda sains dari-epiciklus: prediksi-berisiko yang benar-benar bisa-gagal, dan memang-gagal.
- N≤24000 exact-BD (O(N³) BLAS); γ₀-drift RG-flow adalah klaim-baru, bukan-kesimpulan run-ini.
- Battery-numerik α (dokumen-sebelumnya) kini **moot**: α bukan-konstanta, jadi tak-ada yang-dicari.
