# Serangan Aksi-Non-Lokal (BD-ter-smear-Sorkin + penalti-dimensi-intensif) — Vonis: LOLOS lever-16×

**Pertanyaan (utang §4.40e, pasca aksi-lokal GUGUR):** dapatkah aksi **non-lokal** ber-kernel-mesoskala memberi seleksi-4D **size-invariant** — di-mana aksi-lokal-2-parameter gagal (γ₀ drift −28%)?

**Vonis: LOLOS (lever N=1000–16000, 16×). Aksi $S=\langle g_\epsilon\rangle+\gamma(d_{MM}-4)^2$ membuat manifold-4D = minimum-global dengan $\gamma_{\min}=0.0164\pm0.0002$ SIZE-INVARIANT. Utang-terdalam punya kandidat-kuat pertama-kalinya.**

---

## 1. Konstruksi (dari literatur, bukan-karangan)

**Aksi-BD ter-smear-Sorkin** (Sorkin 2007, Dowker–Glaser 2013): ganti hitung-lapisan-tajam BD dengan penjumlahan ter-smear pada **mesoskala** $\ell_{\rm meso}$. Fungsi-smearing $f_d(n,\epsilon)=\sum_k b_k \binom{n}{k}\epsilon^k(1-\epsilon)^{n-k}$, koefisien-4D $b=(1,-9,16,-8)$ (Dowker–Glaser). Densitas-aksi per-elemen: $g_\epsilon(x)=-1+\kappa_d\,\epsilon\sum_{y\prec x} f_d(n_{xy},\epsilon)$, $\kappa_4=1$.

**Kunci — mesoskala-TETAP $\epsilon=c/N$** ($c=5$): saat densitas-elemen naik, bola-mesoskala memuat cacah-elemen-tetap → kuantitas **intensif**. Ini penggaris-intrinsik-yang-hilang (akar-§4.40e).

**Aksi-gabungan:** $S=\langle g_\epsilon\rangle + \gamma(d_{MM}-4)^2$ — penalti-dimensi memakai $d_{MM}$ (Myrheim–Meyer, terbukti-intensif sesi-ini). Kedua-suku intensif → jendela-$\gamma$ tak-drift.

## 2. Validasi

- **Flat-4D bulk:** fluktuasi teredam-dramatis saat $\epsilon:1\to0{,}1$ (std $81{,}9\to1{,}9$) — remedi-Sorkin.
- **Kontinuitas:** estimator bit-identik lokal (manifold g=−0,878, chain −1,033).
- **Bug-ditemukan+diperbaiki:** int32-matmul 1075× lebih-lambat dari float32-BLAS (identik-eksak, nilai-M ≪ mantissa-24-bit) — fix membuat N=4000: 429s→4s.

## 3. Hasil VPS (N=1000–16000, lever 16×)

| N | $g_\epsilon$ man | $g_\epsilon$ chain | $g_\epsilon$ KR | $d_{MM}$ | $\gamma_{\min}$ |
|---|---|---|---|---|---|
| 1000 | -0.886 | -1.033 | -0.527 | 4.21 | 0.0164 |
| 2000 | -0.884 | -1.033 | -0.529 | 4.02 | 0.0165 |
| 4000 | -0.887 | -1.033 | -0.528 | 4.00 | 0.0161 |
| 8000 | -0.885 | -1.033 | -0.528 | 4.01 | 0.0164 |
| 16000 | -0.882 | -1.033 | -0.528 | 4.07 | 0.0168 |

**Size-invariance (semua ✓):** $g_{\rm man}\sim N^{-0{,}001}$, $g_{\rm chain}\sim N^{0}$, $g_{\rm KR}\sim N^{+0{,}0004}$ (drift semua <0,5%); $\gamma_{\min}\sim N^{+0{,}006}$ (drift +2,6%, Spearman p=0,75). Mean $\gamma_{\min}=0.0164\pm0.0002$.

## 4. Mekanisme seleksi-4D

Urutan-aksi-murni ($\gamma=0$): **chain($-1{,}03$) < manifold($-0{,}88$) < KR($-0{,}53$)** — BD-smear-murni menyukai chain (seperti BD-lokal), tapi KR ter-angkat (bukan lagi meledak-$+\infty$). Penalti-dimensi $(d_{MM}-4)^2$ = **0 di manifold** (d=4,08), **9 di chain** (d=1), **25 di KR** (d=9) → mengangkat chain & KR di-atas manifold untuk $\gamma\ge\gamma_{\min}$. **manifold = minimum-global.**

## 5. Kontras kualitatif dengan §4.40e (yang GUGUR)

| | aksi-gabungan-r_AB (lama) | aksi-non-lokal (baru) |
|---|---|---|
| Suku-order-param | $r_{AB}$ **ekstensif** $N^{0{,}48}$ | $d_{MM}$ **intensif** $N^{0}$ |
| Aksi-BD | telanjang (fluktuasi divergen $N^{0{,}33}$) | ter-smear-mesoskala (teredam $N^{-0{,}06}$) |
| Kopling | $\gamma_0$ **drift −28%** → GUGUR | $\gamma_{\min}$ **size-invariant** +2,6% ✓ |

Perbedaan-fundamental: **skala-intrinsik**. Aksi-lokal tak-punya-penggaris (satu-satunya skala = N, memuai); mesoskala-Sorkin memberikannya → semua-kuantitas berhenti-tumbuh.

## 6. Batas-jujur

- **N=32000 OOM-kill** (VPS ternyata 15GB RAM, bukan 31GB; matriks-$N^2$ float32 ~9GB). Lever N≤16000 (16×) sudah **4× lever-yang-membunuh-r_AB** — konklusif, tapi N>16000 butuh RAM-lebih (atau algoritma-chunk-sejati).
- **$c=5$ dipilih-tetap, bukan-disetel-ke-4** (anti-tuning): $\gamma_{\min}$ muncul-dari-data; penalti nol-di-manifold adalah struktur $(d-4)^2$, bukan-tuning.
- **Belum: uji-uniteritas-Stone eksplisit** (syarat-admisibilitas ke-4) — smearing-Sorkin secara-teorema self-adjoint, tapi belum-diverifikasi-numerik di-sini.
- $d_{MM}=4{,}08$ finite-size; smearing = struktur-berteorema (bukan kernel-sembarang yang selundupkan-jawaban).

## 7. Rute-berikut

1. **Uji-uniteritas-Stone** (self-adjoint kernel-smear) — tutup syarat-admisibilitas terakhir.
2. **N>16000** dengan chunk-memori-sejati (bukan materialisasi-$N^2$) → konfirmasi lever-lebih-panjang.
3. **Turunkan $c$ (mesoskala) dari prinsip** alih-alih dipilih — agar $\gamma_{\min}$ jadi prediksi-penuh.
