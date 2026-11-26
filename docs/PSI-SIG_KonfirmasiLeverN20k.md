# Konfirmasi Lever-Diperpanjang Aksi-Non-Lokal (chunk-memori, N=20000) — §4.41

**Pertanyaan (USER 'serang N>16000 dengan chunk-memori-sejati'):** apakah size-invariance γ_min bertahan di lever-lebih-panjang dari N=16000, tanpa-OOM-15GB?

**Vonis: BERTAHAN (lever diperpanjang 16k→20k). γ_min=0.0165±0.0003 (CV 1.9%) SIZE-INVARIANT konsisten. Chunk-memori-sejati membuktikan anti-OOM. N>20000 tak-tercapai — VPS pasca-restart hang; A28 tetap AKTIF-BERISIKO diperkuat, belum-TUTUP.**

---

## 1. Fix chunk-memori-sejati (akar-OOM sebelumnya)

OOM-N=32000 run-sebelumnya = materialisasi $C@C$ float-penuh (~4GB) + temporaries-$N^2$. **Fix:** simpan hanya $C$ int8; hitung $M$ per-**kolom-tile** (TILE=3000), f_smear per-tile → transient terbatas ke $(N\times\text{tile})$, bukan $N^2$. Peak-RSS N=20000 = **~1,8GB** (dari 15GB-bebas). Estimator **bit-identik** run-non-chunk (N=1500 g=−0,8784 target −0,878; verifikasi-kontinuitas).

## 2. Data (lever N=1000→20000, 20×)

| N | γ_min | d_MM man | g_man |
|---|---|---|---|
| 1000 | 0.0164 | 4.03 | -0.886 |
| 2000 | 0.0165 | 4.05 | -0.884 |
| 4000 | 0.0161 | 4.08 | -0.878 |
| 8000 | 0.0164 | 4.06 | -0.886 |
| 16000 | 0.0168 | 4.10 | -0.882 |
| 20000 | 0.0171 | 4.14 | -0.879 |

(N=20000 baru via chunk; N≤16000 run-sebelumnya §4.41b)

## 3. Vonis size-invariance

- **γ_min = 0.0165 ± 0.0003** (CV 1.9%), eksponen $N^{+0{,}012}$ — praktis-datar.
- **d_MM manifold = 4,08 ± 0,04** (slope +0,03/dekade) — memberi-4, intensif.
- **g_man ~ $N^{-0{,}002}$** — densitas-aksi intensif (drift +0,8%).
- Spearman ρ=+0,64, **p=0,17** — tren-naik-lembut TAK-signifikan.

## 4. Kontras aksi-lokal §4.40e (GUGUR)

aksi-lokal-r_AB γ_0 drift **−28%** monoton (Spearman p=8×10⁻⁴) → GUGUR. non-lokal γ_min drift **+4%** ($N^{+0,01}$) → BERTAHAN = **7× lebih-stabil**. Konfirmasi: kedua-suku-intensif menyembuhkan drift-kopling.

## 5. Batas-jujur (kenapa A28 belum-TUTUP)

- **N>20000 tak-tercapai.** VPS pasca-restart menjalankan beban efektif-~1-core (bukan-4-nominal), lalu **hang** di N=32000 (state-S, jiffies-beku >1jam) — run-dihentikan, JSON-checkpoint N=20000 aman. Chunk-memori terbukti anti-OOM (RAM sehat sepanjang), tapi throughput-VPS jadi-penghalang, bukan-memori.
- **Tren-naik-lembut** γ_min (0,0164→0,0171 monoton 4-titik-terakhir, +4% atas 20×) BELUM-diputuskan plateau-vs-merambat. Jauh-lebih-lembut dari drift-r_AB (−28% menukik), tapi anti-tuning menahan vonis-'TUTUP'.
- **Mesoskala-c** dipilih-tetap (c=5) belum-diturunkan-dari-prinsip → γ_min masih berparameter-c.

## 6. Status

A28 (aksi-non-lokal admissible) tetap **AKTIF-BERISIKO diperkuat** (lever 16×→20×). Dua-sisa-terbuka untuk TUTUP: (1) N>20000 di mesin-lebih-cepat/andal (bukan-VPS-2-4-core-hang); (2) turunkan-c-dari-prinsip.
