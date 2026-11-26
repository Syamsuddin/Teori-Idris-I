# numba-JIT & Profiling Hot-Loop MC — Temuan (CAEM: ukur sebelum optimasi)

*Menindaklanjuti permintaan "pasang numba dan JIT hot-loop" + U-Percepatan-MC. Hasil ditemukan
lewat profiling-berbasis-bukti, bukan asumsi — dan ia **mengarahkan-ulang** rencana-optimasi.*

## Ringkasan-eksekutif

| Item | Status |
|---|---|
| numba terpasang di env-tifpy VPS | ✅ 0.66.0 + llvmlite 0.48.0 (numpy 2.5.1→2.4.6, engine tetap bit-identik) |
| numba JIT nopython kompilasi+jalan | ✅ terverifikasi (kernel degree-from-pents: compile 1,39s, run 2,03ms, deterministik) |
| Profil hot-loop MC | ✅ selesai (cProfile L=8, 200k flip) |
| Percepatan MC via numba-langsung | ❌ **TAK-BISA** — hot-spot bukan float-loop (lihat bawah) |
| Fix alternatif list→set | ✅ bit-identik, **1,12×** (bukan 10-50×) |
| Rewrite-array engine (numba-penuh) | 🔴 utang-terbuka (besar, risiko bit-identity) |

## Profil MC/estimator (split per-snapshot)

Estimator lazy-walk **tak** perlu dipercepat:
- **MC (Pachner-flip): 99,7%** waktu-snapshot (~33 mnt untuk chunk 15 jt flip, L=8; 133,8 µs/flip)
- **Estimator (lazy_walk_ds): 0,3%** (5,5 s)

Jadi optimasi harus menyerang `mc_production` — loop-flip-Pachner.

## Profil tingkat-fungsi `mc_production` (cProfile, L=8, 200k flip, 40,2 s)

| Fungsi | tottime | ncalls | Sifat |
|---|---|---|---|
| `_lrem` + `list.remove` | **14,1 s** | 7.306.475 | O(n)-scan hapus-dari-list-incidence |
| `_ladd` | 6,4 s | 7.698.925 | append-ke-list-incidence |
| `mc_production` (badan) | 4,4 s | 1 | loop-utama |
| `_rem`/`_add` | 5,9 s | ~600k | bongkar-pasang simpleks |
| Total panggilan Python | — | **44.726.538** | — |

**Diagnosis:** biaya MC adalah **44,7 juta panggilan-Python** pada `defaultdict(list)` ber-kunci-tuple
(peta-insidensi tet/tri/edge → pentachora), **bukan** aritmetika-float. numba-nopython hanya
mempercepat loop-array-numerik; ia **tak-bisa** mengompilasi operasi-dict/list/tuple-Python.
Inilah sebab redesain-numba menuntut **penulisan-ulang-total** engine ke bentuk-array + typed-dict.

## Fix yang diambil: `list` → `set` pada peta-insidensi (bit-identik)

Karena koleksi-insidensi **order-independent** (per-konstruksi), `list`→`set` aman:
`_lrem` O(n) `list.remove` → O(1) `set.discard`. Satu titik-indeks-posisi (`apex2_4`) di-materialisasi
lebih-dulu agar aman.

**Verifikasi bit-identik (A/B, L=8, seed=7, 300k flip):**
- signature-mesh identik (`hash(sorted(pents))` sama-persis)
- `d_s` identik hingga **0,00e+00**; N4, accept-rate, Euler identik
- **Speedup: 1,12×** (42,7 s → 38,1 s)

**Kejujuran:** speedup kecil karena koleksi-insidensi **kecil** (2-4 elemen/simpleks di manifold),
jadi O(n)→O(1) nyaris tak-menolong — bottleneck-sejati adalah **jumlah-panggilan-Python**, bukan
kompleksitas-algoritmik. Set-engine tetap diadopsi (nol-risiko, sedikit-lebih-cepat).

## Utang-terbuka: rewrite-array engine

Percepatan-besar (target 5-20×) menuntut `mc_production` + peta-insidensi ditulis-ulang sebagai:
kunci-integer (bukan tuple), array-pentachora `int32[N4,5]`, dan peta-insidensi typed-dict-numba
atau hash-array. Ini pekerjaan-besar dengan **risiko bit-identity** (gerbang-validasi L=6/8 wajib
lolos). **Belum dikerjakan** — dijujurkan sebagai utang, bukan diklaim-selesai.

## Dampak bagi tangga-FSS-dinamik-fisis (tujuan-ilmiah)

Tangga $L{=}12/16/20$ **tidak digantungkan** pada percepatan-numba: ia diluncurkan dengan
engine murni-numpy terbukti (detached, resume-aware). Percepatan hanya mengubah *lama-tunggu*,
bukan *kesahihan-hasil*. Set-engine 1,12× dipakai untuk run-berikutnya.

*Alat (VPS ~/tifpy_work): `profile_hotloop.py`, `cprofile_mc.py`, `ab_test.py`, `numba_smoke.py`,
`tifpy_meshint_set.py`. Split MC/estimator + cProfile + A/B semua di `handoff/*.log`.*
