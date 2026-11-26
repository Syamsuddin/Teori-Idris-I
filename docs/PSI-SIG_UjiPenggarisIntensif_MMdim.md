# Uji Penggaris-Intensif $D_I^{\rm graf}$ (Myrheim–Meyer) — Vonis: BERHASIL, Size-Invariant

**Pertanyaan (utang §4.40e):** adakah order-parameter-dimensi **INTENSIF** (size-invariant) yang membedakan chain/manifold/KR — penggaris-bawaan yang $r_{AB}$ gagal-jadi (ekstensif, drift −28%)?

**Vonis: YA. Myrheim–Meyer $d_{MM}$ manifold = 4.08±0.06, SIZE-INVARIANT (eksponen $N^{-0{,}0035}$, drift −1,8% atas N=300–48000), diskriminasi-3-arah kokoh. Penggaris-bawaan yang utang tuntut TERBUKTI-ADA.**

---

## 1. Implementasi: jalur-Farmer-langsung GAGAL, prinsip-nya MENUNTUN ke MM

Estimator dimensi-informasi Farmer tervalidasi pada titik-Euclidean torus ($D_1{=}d$ tepat: 2,00/2,98/3,98). Tapi diterapkan ke graf-kausal-tanpa-koordinat, dua-jalur-langsung **gagal-terdiagnosis** (lokal, sebelum-VPS):
- **Growth-bola graf-link:** lever-terlalu-pendek — diameter-link manifold hanya ~4 ($\sim N^{1/d}$), tak-ada jendela-slope.
- **Heat-kernel $d_s$:** **buta** membedakan manifold (5,24) dari KR (5,47).

Ketegangan-jujur: kuantitas yang diskriminatif ($r_{AB}$) ekstensif; yang intensif ($d_s$) buta. **Prinsip-Farmer (ukuran-intensif) menuntun ke Myrheim–Meyer** — fraksi-keterurutan $r=R/\binom{N}{2}$ → dimensi, **intensif-secara-konstruksi**, dan sudah-di-kotak-alat (audit-Guichard C.4).

## 2. Kalibrasi anti-tuning

$r(d)$ dikalibrasi-empiris dari sprinkle **interval-Alexandrov (diamond) d=1..6** — geometri-kausal-benar. Validasi-balik (seed-independen): d=2→2,00, d=3→2,99, d=4→3,95. **Kalibrasi & uji pakai estimator-identik**; $k$ **tak-disetel-ke-4** (anti-tuning ditegakkan).

## 3. Hasil VPS (N=300–48000, lever penuh)

| N | $d_{MM}$ manifold | ±sd | n-seed |
|---|---|---|---|
| 300 | 4.163 | 0.648 | 8 |
| 600 | 4.114 | 0.231 | 8 |
| 1000 | 4.183 | 0.125 | 8 |
| 2000 | 4.033 | 0.084 | 6 |
| 4000 | 3.993 | 0.061 | 6 |
| 8000 | 4.011 | 0.028 | 5 |
| 16000 | 4.054 | 0.044 | 4 |
| 32000 | 4.119 | 0.025 | 3 |
| 48000 | 4.087 | 0.009 | 2 |

**Size-invariance:** mean $d_{MM}=4.08\pm0.06$, eksponen $N^{-0{,}0035}$ (≈nol), drift **−1,8%** (300→48000), Spearman $\rho{=}{-}0{,}33$ $p{=}0{,}38$ (**tak-ada-tren**).

## 4. Kontras kualitatif dengan $r_{AB}$ (yang GAGAL §4.40e)

| | $r_{AB}$ (lama) | $d_{MM}$ (baru) |
|---|---|---|
| Skala | $\sim N^{0{,}48}$ **EKSTENSIF** | $\sim N^{-0{,}004}$ **INTENSIF** |
| Drift | −28% (γ₀ drift → aksi-lokal GUGUR) | −1,8% (size-invariant ✓) |
| Di N≥16000 | drift-jelas | tetap ~4,1 stabil |

$d_{MM}$ **menang justru di rentang-yang-membunuh-$r_{AB}$** — bukti bahwa ini penggaris-intensif-sejati, bukan artefak-lever-pendek (pelajaran dari kegagalan-$r_{AB}$ yang hanya-muncul di N-besar).

## 5. Diskriminasi-3-arah (∀N)

chain ≤1 (r=1, maks-terurut) | manifold **4,08** | KR **12,8** — terpisah-tajam di semua-N. KR-tinggi (>manifold) = tanda-crumpled-baku (banyak-relasi → dimensi-efektif-tinggi).

## 6. Makna + batas-jujur

- **Ini penggaris-bawaan-intensif** yang utang-§4.40e tuntut — TERBUKTI-ADA & size-invariant. Konvergen dengan teorema-stabilitas-lokal Nowotny–Requardt (dimensi-graf robust di-bawah-perubahan-lokal).
- **Ini BUKAN seleksi-4D** — belum-ada-aksi/dinamika. Ini **order-parameter-intensif yang benar** — prasyarat untuk membangun **aksi-non-lokal** berikutnya (yang §4.40e + N&R-non-lokal tunjuk).
- $d_{MM}=4{,}08$ sedikit-di-atas-4 konsisten finite-size mengecil (std turun 0,65→0,009 seiring-N).
- Estimator-Farmer-langsung (growth-bola) tetap-terbuka (lever-pendek, butuh graf-hierarkis) — MM-dim = jalur-yang-BEKERJA.

## 7. Rute-berikut

Penggaris-intensif kini-ada. Langkah-berikut: **aksi-non-lokal** yang meminimalkan pada manifold-4D menggunakan $d_{MM}$ (atau $D_S$-Nowotny-Requardt) sebagai order-parameter-intensif — dengan mesoskala-Sorkin sebagai skala-intrinsik. Kriteria-jatuh pra-registrasi seperti-biasa.
