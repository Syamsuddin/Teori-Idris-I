# Uji Aksi Non-Linier $S_{BD}-\gamma_0\,r_{AB}^{1{,}84}$ — Vonis Garpu Terminal

**Pertanyaan:** Dengan $\alpha$ dari relasi-skala, adakah $\gamma_0$ **satu-angka** yang membuat manifold-4D = minimum-aksi-global size-invariant?

**Vonis: BELUM-LULUS. Kopling γ₀* tak-'run' dengan skala (syarat-perlu tercapai), tapi TIDAK ada γ₀-tunggal yang menangkan aksi-mean di semua-N-teruji. Penentu belum-diputuskan: scatter-γ₀* ±5% adalah noise-sampling atau struktural — butuh ensemble ≥32.**

---

## 1. Parameter dari uji r_AB-jenuh

- $\alpha = 1{,}84$ — dari relasi-skala $\gamma_c/r_{AB}^k$ (k drift-terkecil).
- $\gamma_0^* = (S_{BD}/N + 1)/r_{AB}^\alpha$ — diukur per-N.

## 2. Terbukti: γ₀* tak-'run' dengan skala

$\gamma_0^*(N)$ untuk $N=300$–5000: [5.72, 5.74, 6.01, 5.72, 6.51, 5.91, 5.44], mean $= 5.86$, std $= 0.31$. Spearman $\rho = -0{,}11$ ($p{=}0{,}82$) — **tidak ada tren-monoton**; eksponen-residu $N^{-0{,}001}$. Ini **syarat-perlu** law-size-invariant: kopling tidak-bergeser-sistematis dengan ukuran. Tercapai.

## 3. Belum-lulus: tak-ada γ₀-tunggal untuk aksi-MEAN (KOREKSI)

Vonis-jujur aksi-**mean** $\langle a\rangle = S_{BD}/N - \gamma_0 r_{AB}^{1{,}84}$ pada $\gamma_0{=}5.86$, error-bar $= \text{std}/\sqrt6$:

| N | mean-a | se | (mean-a+1)/se | vonis-mean |
|---|---|---|---|---|
| 300 | −1,52 | 2,02 | −0,3 | menang |
| 600 | −1,85 | 1,80 | −0,5 | menang |
| 1000 | +0,55 | 3,40 | +0,5 | **marginal** |
| 1500 | −3,08 | 3,96 | −0,5 | menang |
| 2000 | +10,99 | 2,36 | **+5,1** | **KALAH-SEJATI** |
| 3000 | +0,20 | 8,09 | +0,1 | **marginal** |
| 5000 | −18,87 | 11,31 | −1,6 | menang |

Manifold-mean mengalahkan chain (mean-a $< -1$) hanya di **4/7 N**. N=2000 kalah-mean **sejati** (5,1 se, keseluruhan-6-seed kalah — bukan-outlier-fluktuasi). N=1000/3000 marginal (dalam ~1 se dari ambang). Agar mean-menang semua-N butuh $\gamma_0 \ge \max(\gamma_0^*) = 6{,}51$ (di-set N=2000), bukan mean 5.86.

**Ini koreksi atas klaim-awal-keliru** ("mean menang semua-N, 1 outlier") — data-sendiri menunjukkan 3 non-menang-mean.

## 4. Relasi skala (tetap-valid)

$S_{BD} \approx \gamma_0\cdot r_{AB}^{1{,}84}$ ($S_{BD}\sim N^{0{,}87}$, $r_{AB}^{1{,}84}\sim N^{0{,}86}$). $\gamma_0^*$ nyaris-datar terhadap $r_{AB}$ (eksponen ≈ 0).

## 5. Penentu (satu-langkah, kedua-ujung terminal)

Pertanyaan-tersisa: **scatter-γ₀* ±5% — noise-sampling atau struktural?**

- Ensemble ≥32 sprinkle/N + grid-N lebih-halus.
- **Jika scatter menyusut $\propto 1/\sqrt{n}$** dan mean-a $< -1-3\sigma$ semua-N → γ₀-tunggal muncul → **LULUS** (mekanisme-seleksi-4D dua-parameter-terukur TUTUP).
- **Jika scatter menetap** → power-law tak-lengkap, tak-ada γ₀-tunggal → **GUGUR-total** keluarga-aksi-lokal $S_{BD}+f(r_{AB})$.

## 6. Kejujuran

- **Koreksi**: klaim-awal 'mean-menang-semua-N' salah; aksi-mean kalah di N=1000/2000/3000 (N=2000 sejati-5se).
- $\alpha{=}0{,}84$ empiris (fit-k), bukan-derivasi-prinsip-pertama.
- Ensemble-6 kecil; std$_{S_{BD}}$ besar (5–28) — inilah yang harus disusutkan untuk vonis-definitif.
- Anti-tuning: $\gamma_0$ dari mean-γ₀*, bukan dipilih agar menang di titik-tertentu.
