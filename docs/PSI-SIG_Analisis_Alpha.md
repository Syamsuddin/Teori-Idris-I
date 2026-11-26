# Analisis α=1,84 Empiris — Konstanta-Fundamental atau Komposit-Struktural?

**Pertanyaan (USER):** apakah α=0,84 (fit-k; α_aksi=1,84) berkaitan dengan Konstanta-Idris 𝔻 atau konstanta-fundamental fisika lain? Uji-numerik: perbandingan, perkalian, penjumlahan, dst.

**Vonis: α BUKAN konstanta-fundamental-baru — ia KOMPOSIT eksponen-terukur, dan kandidat-bentuk-tertutupnya adalah α_∞ = 2−1/d (=7/4 untuk d=4) — terikat ke DIMENSI, bukan ke 𝔻 langsung. Battery-numerik sendiri TAK-DISKRIMINATIF (54 kandidat dalam-1σ dari ~3000 ekspresi).**

---

## 1. Presisi α dulu (bootstrap per-seed, B=4000)

Dari data-VPS N=300–5000 (6 seed/N): fit-langsung log(S_BD/N+1) vs log(r_AB) → **α = 1,840 ± 0,076** (95% CI [1,69–1,98]); γ₀ = 5,83 CI [4,7–7,5].

## 2. Battery-numerik (yang-diminta) — dan kenapa ia tak-memutuskan

~3000 ekspresi diuji (unary: x, 1/x, 2−x, √x, x², …; binary: rasio/produk/jumlah/selisih) atas 13 konstanta-Idris (𝔻, n_s, d_s, Q-Koide, sin²θW, β_c, γ₀, p_sb, p_ra, ln2/4, …) + 20 konstanta-fisika (α_em, φ, e, π, ζ(3), …). Hasil: **54 kandidat dalam-1σ**, teratas:

| z | ekspresi | nilai |
|---|---|---|
| 0,00σ | \|𝔻 − 15/8\| | 1,8400 |
| 0,01σ | α_em + 11/6 | 1,8406 |
| 0,04σ | √π / n_s | 1,8367 |
| 0,09σ | 11/6 | 1,8333 |
| 0,10σ | β_c·φ² | 1,8326 |

**Kesimpulan-jujur (look-elsewhere):** pada presisi ±0,076, kecocokan-numerik APAPUN tak-bermakna — termasuk yang-melibatkan-𝔻. Numerologi ditolak sebagai-metode-putusan.

## 3. Yang-memutuskan: rantai-struktural (eksponen-sistem-sendiri)

1. **α komposit, bukan-primitif:** α = (q−1)/p_ra dengan q = eksponen-total S_BD~N^q, p_ra = eksponen r_AB~N^p. Fit-langsung vs komposit: identik 0,4σ.
2. **q cocok 2−1/(2d):** q_terukur = 1,8742 CI [1,813–1,931]; hipotesis q = 2−1/(2d), d=4 → 1,8750. Cocok **0,03σ**.
3. **p_ra → 1/2 asimtotik:** slope naik 0,456 (window-awal) → 0,486 (window-akhir); teori graf-kausal-padat (d̄~N, λ₂~d̄ → r_AB~√N) menuntut 1/2.
4. **Maka α_∞ = (1−1/(2d))/(1/2) = 2−1/d = 7/4** (d=4). Uji: α window-akhir = 1,681 CI [1,48–1,91] — **menampung 7/4 (0,6σ), menyingkirkan 2,0**. α=1,84 (semua-window) adalah nilai-finite-size.

## 4. Kaitan ke temuan-Idris

- **Ke dimensi d=4** (bukan-ke-𝔻-langsung): bila α_∞=2−1/d, eksponen-aksi-nonlinier TERDERIVASI dari-dimensi — konsisten arah-program (d=4 sumber-tunggal segala-eksponen).
- **Ke 𝔻 lewat d_s:** varian 2−1/d_s (d_s=4,046 gerbang-𝔻) = 1,7528 — beda 0,003 dari 7/4, tak-terbedakan sekarang; pemisahan butuh presisi-α ~0,001 (jauh).
- **Ke §4.40c:** S_BD~N^1,9 (terukur-dulu N≤640) vs q=1,873 (N≤5000) vs prediksi 1,875 — konsisten finite-size mengecil.

## 5. Prediksi-falsifiabel (pra-registrasi)

α(N) **harus turun monoton 1,84 → 1,75** saat N→∞ (uji: N=10⁴–10⁵, λ₂ sparse-Lanczos di VPS). Bila α menetap ≥1,84 atau naik → hipotesis α_∞=2−1/d **GUGUR**. Sekalian menguji q→1,875 dan p_ra→0,500 (dua-prediksi-pendamping).

## 6. Kejujuran

- q=2−1/(2d) masih **hipotesis-numerik** (0,03σ) — belum-derivasi analitik dari count-interval-BD.
- γ₀=5,86 CI[4,7–7,5] terlalu-lebar untuk scan-apapun → tak-diuji (jangan-numerologi di CI-lebar).
- Semua dari 6-seed/N; window-akhir hanya-4-titik-N.
- |𝔻−15/8|=1,8400 (z=0,00) adalah PERINGATAN-numerologi, bukan-temuan: 15/8=1,875 kebetulan = prediksi-q; 𝔻 menggesernya tepat-ke-1,84 — degenerasi-battery, dicatat untuk-jujur.
