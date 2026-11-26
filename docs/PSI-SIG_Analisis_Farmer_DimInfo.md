# Farmer (1982) *Information Dimension* — Relevansi untuk Serangan Utang Penggaris-Bawaan

**Sumber:** J. Doyne Farmer, "Information Dimension and the Probabilistic Structure of Chaos", *Z. Naturforsch.* **37a**, 1304–1325 (1982). 23 halaman, ditinjau untuk: adakah yang membantu arah-serangan utang seleksi-dimensi (penggaris-bawaan size-invariant)?

**Vonis: YA — memberi satu-alat-konseptual-kunci (dimensi-informasi $D_I$ sebagai order-parameter INTENSIF berbasis-resolusi), yang persis menjawab akar-kegagalan §4.40e ($r_{AB}$ ekstensif). Bukan dukungan-fisika-langsung; ini rujukan-alat (gaya audit-pustaka Lampiran-C).**

---

## 1. Apa isi makalah

Farmer mengangkat **dimensi-informasi** $D_I$ (asal Balatoni–Rényi 1956) sebagai pengisi-celah-logis antara entropi-metrik, dimensi-fraktal, dan entropi-topologis. Definisi-inti (Eq. 8):
$$D_I = \lim_{\varepsilon\to0} \frac{I(\varepsilon)}{|\log\varepsilon|}, \qquad I(\beta)=\sum_i p_i \log(1/p_i)$$
di mana $I(\varepsilon)$ = informasi-minimum partisi berdiameter $\varepsilon$, dan $p_i$ = probabilitas-terkasar (coarse-grained) elemen-partisi ke-$i$ pada **ukuran-natural** (invariant measure) atraktor.

## 2. Sifat-KUNCI yang membantu kita (verbatim, hal-4)

> "...depends on a **ratio** of $I(\varepsilon)$ to $|\log\varepsilon|$, and is **independent of the units** used to measure $\varepsilon$."

Inilah **persis** yang utang-kita butuhkan: ukuran-dimensi yang **intensif** — rasio tanpa-unit, jadi **tak-memuai dengan ukuran-sistem**. $D_I$ adalah SLOPE hubungan $I$-vs-$|\log\varepsilon|$, bukan kuantitas-mentah.

## 3. Kenapa ini menjawab akar-kegagalan §4.40e

Kegagalan aksi-lokal (§4.40e): order-parameter $r_{AB}$ **EKSTENSIF** — data-nyata menunjukkan $r_{AB}\sim N^{0{,}47}$ (300–24000), sehingga kopling $\gamma_0\sim N^{-0{,}08}$ **drift −28%** → aksi-lokal GUGUR. Diagnosis: $r_{AB}$ (celah-spektral $\lambda_2$) tumbuh-dengan-$N$ = 'penggaris-karet'.

**Transfer-Farmer:** order-parameter-dimensi seharusnya **SLOPE berbasis-resolusi** (seperti $D_I$), BUKAN kuantitas-spektral-mentah. Slope-log-log adalah rasio → intensif secara-konstruksi → size-invariant. Resolusi-$\varepsilon$ memainkan peran **'skala-menengah' (mesoskala-Sorkin)** yang kita cari kemarin.

## 4. Hasil-pendukung dari makalah

- **Rényi (hal-6):** kerapatan-probabilitas kontinu $D$-dimensi → $D_I = D$ (integer). Jadi manifold-4D seharusnya beri $D_I=4$, chain→1, KR→liar — **order-parameter tiga-arah** yang kita mau, tapi kini berbasis-resolusi (intensif).
- **Fractal-measure (hal-6,7):** $D_I \ne D_F$ (fraktal) bila ukuran tak-seragam — Yorke-map, Cantor-density. Menegaskan $D_I$ menangkap **struktur-probabilitas**, bukan-sekadar-support.
- **Algoritma-estimasi (abstrak):** Farmer beri cara ukur $D_I$ dari data — relevan untuk implementasi.

## 5. Rancangan-transfer konkret (untuk serangan)

Ganti $r_{AB}$-mentah dengan **dimensi-informasi-emergen** $D_I^{\rm graf}$:
1. Definisikan **ukuran** $p_i$ pada graf-kausal: kerapatan-return random-walk, ATAU kerapatan embedding-spektral, ATAU cacah-interval-kausal ter-smear.
2. Ukur $I(\ell) = \sum_i p_i\log(1/p_i)$ pada **jendela-skala** $\ell_{\min}\ll\ell\ll\ell_{\rm sys}$ (mesoskala — bukan $\varepsilon\to0$ yang mustahil di graf-diskret-hingga).
3. Baca **slope** $D_I = dI/d|\log\ell|$ — ini intensif → **uji apakah size-invariant** (yang $r_{AB}$ gagal).
4. Kriteria-jatuh pra-registrasi: manifold-4D beri $D_I\to4$ konstan-lintas-$N$ = utang-TUTUP; drift/tak-ada-plateau = gugur-bersih.

## 6. Batas-jujur (jangan-overclaim)

- Farmer butuh **ukuran-natural** dari flow-dinamik (Frobenius–Perron); graf-kausal-kita **tak-punya-flow** → ukuran mesti didefinisi-ulang dari struktur-kausal. Ini **kerja-baru**, bukan-transfer-langsung.
- Farmer ambil limit $\varepsilon\to0$ (kontinum); graf-diskret-hingga hanya-punya jendela-skala terbatas → slope dibaca pada mesoskala, dengan risiko-jendela-sempit.
- Farmer 1982 mendefinisikan $D_1$ (informasi) vs $D_0$ (fraktal) SAJA — **bukan** spektrum-$D_q$ penuh (itu Hentschel–Procaccia / Grassberger 1983). Tak-overclaim spektrum.
- Ini **rujukan-alat** (gaya audit-pustaka), bukan bukti-fisika-PSI. Tak-menambah-butir-neraca / skor.

## 7. Kesimpulan

Farmer memberi **satu-ide-tajam yang langsung-relevan**: dimensi-sebagai-slope-resolusi = intensif = size-invariant secara-konstruksi. Ini mengubah rancangan-serangan dari 'tambah suku-global $r_{AB}$' (gagal, ekstensif) menjadi 'order-parameter dimensi-informasi berbasis-resolusi' (kandidat-intensif). Menyatu dengan remedi-Sorkin (mesoskala) — dua-jalur menunjuk **skala-menengah** yang sama.
