# U-CDT-Nbesar — Panen-antara L=16 (dinamik)

**Kerangka PSI/SIG · Metodologi CAEM · Gate #1 ruang-waktu 4D → level-3**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Status panen

Uji-penentu **L=20** (N=160.000, ambang-baca terkalibrasi) **masih berjalan** di VPS — dua lengan aktif di 100% CPU (~54 GB/64 GB RAM), baru ~19 menit sejak start, log belum berisi. Yang **selesai dan dipanen** hari ini: titik-antara **L=16 (N=65.536, N₄≈1,57 juta)**, kedua lengan tuntas (~6,3 jam wall-time masing-masing).

## 1. Hasil L=16 dinamik — konvergensi-menurun berlanjut

| lengan | $d_s$ final | CV final | deg_max | wall |
|---|---|---|---|---|
| foliasi-kausal | **4,249** | **0,0023** | 101 | 6,2 jam |
| tanpa-kendala | 4,255 | 0,169 | 99 | 6,3 jam |

**Tiga temuan:**
1. **$d_s$ turun-monoton menuju 4 saat N naik** (tangga dinamik): L=8 → **6,48**; L=16 → **4,25**. Over-read ukuran-hingga menyusut persis seperti diprediksi kalibrasi torus-Kuhn. Ini titik-data besar-kedua di tangga dinamik dan **konsisten dg konvergen ke 4**.
2. **$d_s$ stabil dalam-run** (~4,20→4,25 sepanjang 31M→94M flip) — bukan artefak transient; ensembel setimbang membaca ~4,2 konsisten.
3. **Foliasi-kausal menekan crumpling kokoh di N besar**: CV foliasi **0,0023** vs kontrol **0,169** — **72× lebih kecil** (0,16883/0,0023396=72,16). Isotropi (crumpling-cure) yang ditemukan di volume-kecil **bertahan** sampai N=65k. Ini pengukuhan penting: crumpling-cure bukan efek ukuran-kecil.

## 2. Kejujuran ilmiah — apa yang BELUM

- **Ini bukan uji-penentu.** Ambang-baca-bersih terkalibrasi adalah **L=20** (N=160k). L=16 masih di bawahnya — $d_s{=}4{,}25$ masih **sedikit over-read** (0,25 di atas 4), konsisten dg tren-ukuran-hingga. Klaim "$d_s\to4$ tegas" menunggu L=20.
- **Kriteria-jatuh tetap di L=20:** jika lengan-foliasi L=20 **tidak** membaca $d_s\to4$ (di ambang terkalibrasi), #1 gagal naik level-3. L=16 **memperkuat** ekspektasi tetapi tak menggantikan uji.
- **Belum menaikkan papan-skor.** #1 tetap level-2 sampai L=20 tuntas. L=16 = bukti-antara menguatkan, bukan gate.

**Vonis (CAEM):** POSITIF-antara. Tangga dinamik dua-titik (6,48→4,25) turun-menuju-4 dengan isotropi-foliasi kokoh (CV 72× pisah di N=65k). Uji-penentu L=20 berjalan; panen-final menunggu ~belasan jam.

---

*Terhitung di VPS (ssh:toe-vps, 8-core/64GB): `run_ucdt_nbesar.py --Ls 20 --flips_per 60 --snapshots 3` (L=16 selesai, L=20 berjalan). Data terverifikasi via `call_command cat`. Figur: `tex/ucdt_L16_harvest.png`. Handoff: `ucdt_L16_harvest.json`.*