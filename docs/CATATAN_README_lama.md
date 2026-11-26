# Uji Dimensi-Spektral CDT-4D — Paket Jupyter (Teori Idris / PSI-SIG)

Reproduksi uji-L=20: mengukur dimensi-spektral d_s dari graf-informasi CDT-4D,
mengadu konfigurasi-dinamik (hasil-MC) vs kisi-Kuhn reguler → Konstanta Idris D = d_s − 4.

## Isi
- `tifpy_L20.py`   — modul-inti MANDIRI (generatif + mesh + Monte-Carlo + spektral-KPM).
                     Hanya butuh numpy + scipy. Tak ada dependensi lain.
- `uji_L20.ipynb`  — notebook bertahap: uji-asap L=6 → tangga L=8/12/16 → L=20 → vonis D.
- `jalankan_L20.py`— skrip-latar untuk L=20 berat (nohup-able, checkpoint bisa-lanjut).

## Prasyarat
```
pip install numpy scipy matplotlib jupyter
```
Python ≥3.9. Untuk L=20: mesin ≥16 GB RAM.

## Cara pakai
1. Buka `uji_L20.ipynb` di Jupyter.
2. Jalankan sel 0–1 (uji-asap L=6, ~20 detik) — pastikan pipeline sehat.
3. Sel-2 (tangga statik L=8/12/16) untuk kalibrasi FSS.
4. Sel-3 (L=20) — BERAT (~10-12 GB RAM, berjam-jam). Untuk andal, jalankan skrip-latar:
   ```
   cd folder-ini
   nohup python jalankan_L20.py > L20.log 2>&1 &
   tail -f L20.log
   ```
   Lalu muat `ckpt_L20.npz` di sel-4 untuk vonis.

## Angka-acuan (dari run kami di VPS)
| Besaran | Nilai |
|---|---|
| d_s statik-reguler L=20 (ds_run / ds_hi) | 4,185 / 4,172 |
| d_s dinamik L=20 snap-3 (ds_run / ds_hi) | 4,299 / 4,253 |
| D_KPM diferensial (plateau / robust) | 0,114 / 0,081 |
| target-langit 1−n_s (Planck 2018) | 0,0351 ± 0,0042 |

CATATAN: snap-3 belum-setimbang (trajektori naik-monoton 4,24→4,27→4,30) → ds-dinamik
= BATAS-ATAS → D-sejati lebih-kecil. Angka D dijangkar dua-saksi (substrat FSS d_∞=4,035
+ langit 1−n_s=0,0351), bukan dari satu-estimator.

## Operator & metode
- L_sym = I − D^(−1/2) A D^(−1/2), spektrum [0,2], jejak=N, ⟨λ⟩=1.
- d_s(t) = −2 d ln K/d ln t dari heat-trace K(t)=Tr exp(−t L_sym), plateau-IR.
- KPM: K(t) via Chebyshev(M) + Hutchinson — skalabel (hanya M·v), muat N=160k.

Bagian program CAEM Teori Idris. Reproduksibilitas: semua seed eksplisit, deterministik.
