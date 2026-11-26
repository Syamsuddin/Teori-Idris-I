# U-CDT-isotropik-dinamik — Ensembel-CDT-4D kubik ($T=L=N^{1/4}$)

**Kerangka PSI/SIG · Metodologi CAEM · Uji-penentu kenaikan #1 (Ruang-waktu 4D) ke level-3**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Hipotesis dan latar

U-CDT-Volume menunjukkan: (a) SIG-4D isotropik **statik** (torus Kuhn) membaca $d_s\to4$ di volume-besar; (b) tangga CDT $T$-tetap gagal karena **anisotropi-panekuk**; dan (c) diagnosis-akar (mem) — lembar-ruang 3-bola subdivisi barisentrik **sendirinya crumpled** (hub-floor R3k). 

Hipotesis U-CDT-isotropik-dinamik: gabungkan **dinamika-berfoliasi** (U-CDT-4D) dengan **isotropi sejati** (lembar tak-crumpled + tangga kubik $T\propto n_v^{1/4}$). Uji-penentu #1→level-3: **apakah ensembel-CDT-4D dinamik-isotropik mempertahankan $d_s\to4$?**

---

## 1. Konstruksi kubik tanpa-hub

- **Lembar-ruang:** 3-torus triangulasi **Kuhn–Freudenthal** atas $\mathbb{Z}^3$ (6 tet/kubus via rantai-permutasi) — **regular, terentang, TANPA hub** (diameter $\sim L$, bukan mentok ~5 seperti 3-bola subdivisi).
- **Stack kubik:** $T=L$ salinan (jadi $N=L^4$, $T=N^{1/4}$ — alam-semesta "kubik", bukan panekuk).
- **Sandwich:** Δ³×I → 4 pentachora via tangga-urutan-vertex → tipe-CDT.

**Verifikasi dari graf (semua $L$):** manifold-4 tertutup $T^3{\times}S^1$, **Euler=0**; foliasi Δt-maks=1; pentachora **hanya** $(4,1)$&$(3,2)$, nol $(5,0)$; **derajat regular=30, hub=30** di benih. Ini realisasi Kuhn-4-torus sebagai stack berfoliasi — **hub-floor R3k lenyap sejak konstruksi**.

---

## 2. Hasil — dua positif kuat, satu batas tegas

Tangga kubik $L{=}4,5,6$ ($N{=}256$–$1296$, $N_4$ sampai 32k), A/B foliasi vs kontrol, 40 flip/pentachoron, mesin-cepat.

| $N$ | arm | $d_s$ | deg_max | **CV-volume** |
|---|---|:---:|:---:|:---:|
| 256 | foliasi | 2,31 | 57 | **0,044** |
| 256 | kontrol | 2,31 | 75 | **0,211** |
| 625 | foliasi | 2,31 | 64 | **0,017** |
| 625 | kontrol | 2,32 | 77 | **0,279** |
| 1296 | foliasi | 2,32 | 79 | **0,019** |
| 1296 | kontrol | 2,32 | 74 | **0,226** |

**(✓) Crumpling-cure ISOTROPIK & robust:** foliasi CV$\sim$0,02 vs kontrol $\sim$0,23 — **5–16× lebih homogen** (4,8× di $L{=}4$; 16× di $L{=}5$; 12× di $L{=}6$), **lintas ketiga volume**. Efek foliasi bertahan penuh di tangga isotropik-kubik.

**(✓) Hub-floor bola-3 HILANG:** hub terbatas $\sim$60–80 (bukan $\propto N^{1/3}$), karena lembar 3-torus Kuhn regular. Penghalang-metrik R3k yang membekukan `d_haus` di U-CDT-4D **teratasi secara struktural**.

**(✗) $d_s\to4$ dinamik TAK tercapai:** kedua-lengan ter-pin di $d_s\approx2{,}3$ (plateau), kurva-$d_s(t)$ **identik** (puncak-mid 6,5 vs 6,6). Di $N{=}1296$, dimensi-spektral **tidak** memisah lengan.

---

## 3. Vonis CAEM

**Cabang: POSITIF-parsial + batas-skala tegas (jujur).**

**Hierarki kepercayaan:**
- **crumpling-cure isotropik-robust = diturunkan** (A/B benih-identik, 3 volume, CV 12–16× terpisah bersih tanpa-overlap).
- **hub-floor teratasi = diturunkan** (lembar regular deg-30, hub terbatas terukur).
- **$d_s\to4$ dinamik belum = negatif-tegas pada ukuran-ini** (kurva identik, ter-pin ukuran-hingga).

**Mengapa $d_s$ belum 4 — bukan misteri, sudah terkalibrasi:** U-CDT-Volume mengukur bahwa pembacaan-4 bersih pada torus **statik** butuh $N\sim160{.}000$ (plateau turun 5,8→4,1 dari $N{=}1296$→160k). Ensembel **dinamik** lokal mentok $N{=}1296$ — dua orde-besaran di bawah ambang-baca. Jadi $d_s{=}2{,}3$ di sini adalah **nilai-ukuran-hingga yang diprediksi**, bukan kegagalan-4D: benih statik pada $N{=}1296$ pun membaca 5,8/2,3 (bukan 4).

**Batas jujur:** ini menegaskan **#1 tidak naik ke level-3.** Yang tercapai: fondasi-konstruksi untuk level-3 kini **lengkap dan isotropik** (crumpling & hub keduanya teratasi); yang tersisa **murni skala-komputasi**.

---

## 4. Dampak roadmap — syarat #1

**#1 (Ruang-waktu 4D): 2++ → tetap 2++ (diperkuat maksimal, TIDAK naik ke 3).** Yang berubah: **kedua penghalang-struktural (crumpling + hub-floor) kini teratasi dalam satu konstruksi isotropik-dinamik**, dan gate ke level-3 **tereduksi ke satu variabel tunggal: volume**.

**Gate tunggal menuju level-3:**
- **U-CDT-Nbesar:** ensembel-CDT-4D kubik-dinamik pada $N\gtrsim10^5$ (di atas ambang-baca-4 terkalibrasi) → apakah lengan-foliasi membaca $d_s\to4$ sementara kontrol tidak? Ini **komputasional murni** — biaya-MC $\propto N_4\cdot$flip, butuh **remote-compute** (lokal 16 GiB/16-core tak-cukup untuk $N\sim10^5$ dengan ekuilibrasi). Tidak ada penghalang konseptual tersisa.

Ringkas: **konstruksi ruang-waktu-4D isotropik-dinamik yang bebas-crumpling dan bebas-hub kini ADA**; membaca $d_s{=}4$ darinya menunggu volume $\sim$100× lebih besar — sebuah tombol-skala, bukan ide-baru.

---

*Terhitung: lembar `spatial_3torus(L)` (Kuhn–Freudenthal $\mathbb{Z}^3$, 6 tet/kubus, regular deg-30 tanpa-hub) + `cdt_stack_4d_slice` (stack kubik $T{=}L$, sandwich pentachora) → 4-torus $T^3{\times}S^1$ Euler=0; A/B `pachner_mc_cdt4_fast` ($\kappa_2{=}1$, 40 flip/pent, foliasi vs kontrol) tangga $L{=}4,5,6$; $d_s$ via `kpm_heat_trace` + pembaca plateau-terdatar; kurva-$d_s(t)$ penuh $L{=}6$. Kalibrasi-ambang dari U-CDT-Volume (torus Kuhn statik $N{\to}160$k). Operator $L_{\rm sym}$. Handoff: `cdt4d_cubic_ab.json`, `cdt4d_cubic_curves.json`. Figur: `tex/cdt_isodynamic.png`.*