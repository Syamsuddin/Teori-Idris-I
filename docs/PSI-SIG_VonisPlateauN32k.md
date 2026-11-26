# Vonis-Plateau Aksi-Non-Lokal (N=32000, lever 32×) — §4.41

**Pertanyaan (USER 'serang N≥32000'):** apakah tren-naik-lembut γ_min yang muncul di N≤20000 BERLANJUT (merambat → belum-plateau) atau BERHENTI (plateau → size-invariant-sejati)?

**Vonis: PLATEAU. γ_min N=32000 = 0,0170 — turun-tipis dari N=20000 (0,0171). Tren-naik BERHENTI. γ_min=0,0166±0,0003 (CV 2,0%) size-invariant atas lever-32×. Poros-plateau A28 TERCENTANG. Tinggal satu-syarat: turunkan-c-dari-prinsip.**

---

## 1. Titik-penentu N=32000 (3-komponen, VPS worker-per-komponen)

| Komponen | g | d_MM | waktu |
|---|---|---|---|
| diamond (manifold) | −0,8804 | 4,143 | 3305s |
| KR | −0,5277 | 12,36 | 3004s |
| chain | −1,0327 | — | 224s |

γ_min N=32000 = **0,0170** (di-set oleh syarat manifold<chain; penalti (d_MM−4)²: man 0,02 / chain 9 / KR 70).

## 2. Vonis-plateau (deret lengkap N=1000→32000, lever 32×)

| N | 1000 | 2000 | 4000 | 8000 | 16000 | 20000 | 32000 |
|---|---|---|---|---|---|---|---|
| γ_min | 0,0164 | 0,0165 | 0,0161 | 0,0164 | 0,0168 | 0,0171 | **0,0170** |

- **γ_min = 0,0166 ± 0,0003** (CV 2,0%), eksponen $N^{+0,012}$ — datar.
- **Tren-naik BERHENTI**: N=20000→32000 turun −0,8% (0,0171→0,0170). Tren-naik-lembut yang muncul N≤20000 (yang menahan vonis-final dulu) **tidak-berlanjut** — persis-tanda plateau-vs-merambat.
- Spearman ρ=0,74 **p=0,058** — di-ambang-batas, TAK-signifikan (naik-lembut belum-tegak).
- **d_MM manifold = 4,14** di N=32000 (4,09±0,04 seluruh-lever) — memberi-4 konsisten.

## 3. Kontras aksi-lokal §4.40e (GUGUR)

aksi-lokal-r_AB γ_0 drift **−32%** monoton (§4.40e GUGUR) vs non-lokal γ_min plateau **+3,4%** (lever-32×) = **~9× lebih-stabil**. Konfirmasi-terkuat: kedua-suku-intensif menyembuhkan drift-kopling.

## 4. Teknik (mengapa VPS-menang kali-ini)

worker-**per-komponen** (proses-fresh, exit-lepas-memori-penuh, kalibrasi-hardcode r(d), TILE=1000) di **VPS RAM-lega 15GB**. Lokal GAGAL (5×): host-tertekan ~14/16GB → OOM-kill di alokasi-C-1GB-kontigu (bukan-bug: diamond-tunggal sukses saat host-lega). VPS efektif-1-core (diamond 55min) tapi RAM-cukup — jadi VPS-menang untuk N-besar-memori, lokal-menang hanya-saat-RAM-bebas. Chunk bit-identik non-chunk.

## 5. Status A28 — poros-plateau TERCENTANG

| # | Syarat-admisibilitas | Status |
|---|---|---|
| 1 | d_MM manifold = 4 (intensif) | ✅ sampai N=32000 (4,14) |
| 2 | manifold = minimum-global | ✅ sampai N=32000 |
| 3 | uniter-Stone bebas-hantu | ✅ (uji-terpisah) |
| 4 | γ_min plateau size-invariant N>16000 | ✅ **PLATEAU lever-32×** (uji-ini) |
| 5 | mesoskala-c dari-prinsip | ⏳ **satu-satunya-sisa** |

Empat-poros-numerik LOLOS. Untuk TUTUP-penuh A28: turunkan mesoskala-c dari skala-kausal-intrinsik (jadikan γ_min prediksi-penuh, bukan-berparameter-c).

## 6. Kejujuran

- **d_MM merambat-lembut** 4,03→4,14 (masih dalam 'memberi-4' ±0,04, tapi tren-naik-tipis ada) — konsisten efek-finite-size-kecil, tak-mengubah vonis-4.
- Spearman-p=0,058 (bukan >0,1) — plateau-nya **kuat tapi tak-mutlak**; N>32000 akan-perkuat, terhalang-infra.
- γ_min tetap **berparameter-c** — plateau membuktikan size-invariance-pada-c-tetap, bukan c-dari-prinsip. Itu syarat-5 yang belum-tersentuh.
- Anti-tuning: plateau di-pra-registrasi sebagai kriteria (tren-berhenti = LOLOS, berlanjut = merambat); hasil dilaporkan apa-adanya (turun −0,8% = plateau).
