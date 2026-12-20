# Arsip kode, data hasil, figur, dan rekaman run fase Desember 2026

*20 Desember 2026, 09:03 WITA. Atas permintaan Pak Syams ("commit dan push ke github"). Dokumen arsip: **bukan uji**, tidak ada pra-registrasi, tidak ada vonis, tidak ada entri neraca. Tidak ada angka hasil yang dihitung ulang untuk dokumen ini.*

## Ringkasan

Impor 19 Desember membawa dokumen, pra-registrasi, dan dokumen master fase Desember ke repositori, tetapi tidak kode, data hasil, dan figurnya, karena berkas itu hanya ada di lingkungan kerja tempat ujinya dijalankan. Dokumen ini mencatat penyalinan berkas-berkas itu ke repositori, cara membaca rujukan lama, dan batas arsipnya. Sesudah arsip ini, hasil fase Desember dapat **diperiksa** dari repositori (kode sel, keluaran teks, dan berkas hasil terbaca), tetapi **belum dapat dijalankan ulang langsung** dari klon bersih.

## 1. Yang ditambahkan

| tujuan | isi | cacah |
|---|---|---|
| `kode/kristal_k4/` | cermin folder `.cache/` lingkungan kerja: 15 berkas Python dan 3 berkas C, berkas antara kecil (gerbang, baris hasil, log), tiga berkas pickle kompleks sel, ekstrak kolom status neraca v39–v48 | 150 berkas |
| `kode/kristal_k4/log.md` | log run yang ditulis layanan komputasi dari rekamannya: jam, nomor sel, tujuan, dan berkas yang ditulis tiap sel | 1 berkas |
| `kode/kristal_k4/notebook_tanpa_gambar.ipynb` | buku catatan 203 sel kode beserta keluaran teksnya; 22 keluaran gambar dibuang untuk ukuran | 1 berkas |
| `kode/kristal_k4/environment.lock.json` | daftar paket lingkungan Python yang dipakai | 1 berkas |
| `data/` | berkas hasil dan gerbang kalibrasi (`*_hasil.json`, `gerbang_*.json`, baris data, dua CSV) | 44 berkas |
| `figur/` | enam figur uji dan ilustrasi, dan papan skor neraca v48 (`papan_skor_neraca.png`) | 7 berkas |

## 2. Cara membaca rujukan di dokumen fase Desember

Dokumen uji fase ini menyebut path lingkungan kerja. Padanannya di repositori:

| di dokumen | di repositori |
|---|---|
| `.cache/<nama>` | `kode/kristal_k4/<nama>` (susunan subfolder sama) |
| `results/<nama>.json`, `results/<nama>.csv` | `data/<nama>` |
| `results/prereg/<nama>` | `data/<nama>` (sudah diimpor 19 Desember; sebagian bernama Project dengan akhiran tanggal) |
| `results/<nama>.png` | `figur/<nama>.png` |
| `results/papan_skor_neraca_v48.png` | `figur/papan_skor_neraca.png` (nama stabil; versi di riwayat git) |

## 3. Keaslian salinan

- Berkas disalin apa adanya, tanpa disunting. Dua pustaka punya sha256 yang dikutip di dokumen ujinya, dan salinan di repositori cocok: `relaks/cepat_lib.py` (`367914e05e994a2d…`, Uji Relaksasi Driston 2) dan `primordial/prim_lib.py` (`f6bf33d087134bbe…`, Uji R3A, sesudah perbaikan nama fungsi).
- Berkas lain tidak punya hash yang dibekukan di dokumen mana pun, jadi keasliannya tidak dapat dicocokkan dengan nilai beku. Yang tersedia hanya rekaman `log.md`.
- `kode/papan_skor_neraca_gen.py` di repositori identik dengan salinan di lingkungan kerja, jadi tidak disalin dua kali.

## 4. Batas arsip

1. **Belum dapat dijalankan langsung.** Empat pustaka memuat path mutlak lingkungan kerja (`kiral_lib.py`, `kuat_lib.py`, `massa_lib.py`, `wall_lib.py`). Sembilan berkas lain membaca variabel `CS_WORKDIR` dan mengharapkan folder `$CS_WORKDIR/.cache/`, dan beberapa menulis ke `/home/claude/results/`. Menjalankannya menuntut susunan folder itu dibuat ulang atau path-nya disesuaikan. **Ini belum saya uji dari klon bersih.**
2. **Sebagian besar kode uji ada di sel, bukan di skrip.** Pustaka di `kode/kristal_k4/` hanya bagian yang dipakai ulang. Gerbang kalibrasi dan vonis tiap uji dijalankan dari sel; kodenya terbaca di `notebook_tanpa_gambar.ipynb`. Buku catatan itu dirakit layanan komputasi dari rekaman run dan tidak dijalankan ulang.
3. **Data mentah besar tidak ikut** (sekitar 58 MB): 9 berkas `*.npz` (14 MB; histogram kerapatan keadaan Uji Relaksasi Driston 2, sinar dispersi R3A, okupasi), 56 berkas biner masukan dan keluaran simulasi Monte Carlo (34 MB; `ql/*.bin`, `sd/*.bin`), tiga keluaran teks besar `ql/*.out` (9,6 MB), dan tiga program terkompilasi (sumber C-nya ikut). Uji yang bersandar padanya (Relaksasi Driston 2, R3A, Satu Domain, Foton Tautan) harus menghitung ulang data itu; biayanya tidak saya taksir di sini.
4. **Tiga berkas pickle** (`kompleks_k4.pkl`, `flags_k4.pkl`, `geom_k4.pkl`) dibuat oleh sel buku catatan dan dibaca hampir semua pustaka. Memuat pickle menjalankan kode; bacalah sel pembuatnya sebelum memuat berkas dari sumber yang tidak Anda percayai.
5. **Git tidak membuktikan urutan beku lalu hitung.** Berkas ini dikomit 20 Desember, sesudah semua hasil keluar. `log.md` mencatat jam tiap sel dan berkas yang ditulisnya (48 baris penulisan pra-registrasi), sehingga urutan pembekuan dan perhitungan dapat dibaca di sana. Namun log itu berkas yang disalin, bukan bukti independen, dan zona waktunya tidak dinyatakan di dalam berkas.
6. **Papan skor tidak sepenuhnya mekanis.** `figur/papan_skor_neraca.png` dihitung generator dari `kode/kristal_k4/neraca_v48_kolom.md`, yaitu ekstrak kolom status yang diperbarui tangan dari v47 (ditambah B42, B43, D20, D21). Cacahnya (119 entri; 37 lolos, 45 gugur, 3 dicabut, 14 aktif-berisiko, 4 sebagian, 16 belum diuji) cocok dengan neraca v48, tetapi langkah dari neraca ke ekstrak belum otomatis.
7. **Peta jalan** tetap tanpa generator (utang yang sudah dicatat di Daftar Utang konsolidasi ke-31).

## 5. Peta dokumen ke artefak

Tautan dibuat secara mekanis: sebuah berkas ditautkan ke dokumen bila nama berkasnya disebut di teks dokumen itu. Berkas bertanda † tidak disebut namanya di dokumen mana pun dan ditautkan menurut nama ujinya. Tautan yang sama ada di baris *Rujukan* `TIME_LINE.md`.

| dokumen | figur | kode (`kode/kristal_k4/`) | data (`data/`) |
|---|---|---|---|
| [PSI-SIG_UjiL1_FotonSiklus_2026-12-17](PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md) | — | — | `L1_hasil.json` |
| [PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17](PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md) | — | — | `L1b_hasil.json` |
| [PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17](PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md) | — | — | `U4_intan.json` |
| [PSI-SIG_UjiD2_SatuKerucut_2026-12-17](PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md) | — | — | `D2_hasil.json` |
| [PSI-SIG_UjiD2_WaktuDiskret_2026-12-17](PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md) | — | — | `D2diskret_R1R4.json`, `D2diskret_R6.json` |
| [PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17](PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md) | — | — | `HRW_v3_hasil.json` |
| [PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17](PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md) | — | `hrw_d2_f32.py` | `HRW_v4_hasil.json` |
| [PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17](PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md) | — | — | `Teorema31_ujiJatuh.json` |
| [PSI-SIG_Kamus_Planck_h_D2_2026-12-17](PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md) | — | — | `KamusPlanck_hasil.json` |
| [PSI-SIG_UjiEntropiVakum_K4_2026-12-17](PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md) | — | `entropi_vakum.py` | `EntropiVakum_hasil.json` |
| [PSI-SIG_UjiIsiIR_V1_K4_2026-12-17](PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md) | — | — | `IsiIR_hasil.json` |
| [PSI-SIG_UjiKoplingKb_K4_2026-12-17](PSI-SIG_UjiKoplingKb_K4_2026-12-17.md) | — | — | `KoplingKb_hasil.json` |
| [PSI-SIG_UjiBocorKiralitas_K4_2026-12-17](PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md) | — | `kiral_lib.py` | `BocorKiralitas_baris.json`, `BocorKiralitas_hasil.json` |
| [Rancangan_UjiMassa_K4_2026-12-17](Rancangan_UjiMassa_K4_2026-12-17.md) | — | `kiral_lib.py` | — |
| [PSI-SIG_UjiMassa_K4_2026-12-17](PSI-SIG_UjiMassa_K4_2026-12-17.md) | — | `massa_lib.py`† | `UjiMassa_baris.json`, `UjiMassa_hasil.json` |
| [PSI-SIG_UjiKoplingKuat_K4_2026-12-18](PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md) | — | `kuat_lib.py` | `KoplingKuat_K4_I.json`, `KoplingKuat_K4_II.json`, `KoplingKuat_K4_P3.json`, `KoplingKuat_gerbang_v3.json`, `KoplingKuat_gerbang_v2.json`† |
| [PSI-SIG_UjiDindingDomain_K4_2026-12-19](PSI-SIG_UjiDindingDomain_K4_2026-12-19.md) | `ilustrasi_UjiDindingDomain_K4.png`† | `wall_lib.py` | `DindingDomain_K4_hasil.json`, `DindingDomain_gerbang_v4.json`, `DindingDomain_gerbang.json`†, `DindingDomain_gerbang_v3.json`† |
| [PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19](PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md) | — | — | `EtaKoplingKuat_K4_hasil.json`, `EtaKoplingKuat_gerbang.json` |
| [PSI-SIG_UjiSatuDomain_K4_2026-12-19](PSI-SIG_UjiSatuDomain_K4_2026-12-19.md) | — | `sd/ising.c`, `sd/kmc.c` | `SatuDomain_K4_hasil.json` |
| [PSI-SIG_UjiFrontLR_D2_2026-12-19](PSI-SIG_UjiFrontLR_D2_2026-12-19.md) | `front_LR_D2.png` | `hrw_d2_f32.py`, `lr/lr_front.py` | `FrontLR_D2_hasil.json` |
| [PSI-SIG_UjiR1_RhoMax_D2_2026-12-19](PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md) | — | — | `R1_RhoMax_hasil.json` |
| [PSI-SIG_UjiFotonTautan_K4_2026-12-19](PSI-SIG_UjiFotonTautan_K4_2026-12-19.md) | — | `ql/build.py`, `ql/worm.c` | `FotonTautan_K4_hasil.json` |
| [PSI-SIG_UjiCP_D2_2026-12-19](PSI-SIG_UjiCP_D2_2026-12-19.md) | — | `cp/cp_lib.py` | `CP_D2_hasil.json` |
| [PSI-SIG_UjiLatarFoton_K4_2026-12-19](PSI-SIG_UjiLatarFoton_K4_2026-12-19.md) | — | — | `LatarFoton_K4_hasil.json`†, `gerbang_LatarFoton.json`† |
| [Telaah_Usulan_InformasiEnergi_2026-12-19](Telaah_Usulan_InformasiEnergi_2026-12-19.md) | — | — | `cek_deskriptif_InformasiEnergi.json` |
| [Definisi_Driston_K4_2026-12-19](Definisi_Driston_K4_2026-12-19.md) | `ilustrasi_Driston.png`† | — | — |
| [PSI-SIG_UjiRelaksasiDriston_2026-12-19](PSI-SIG_UjiRelaksasiDriston_2026-12-19.md) | `relaksasi_Driston.png` | `relaks/relaks_lib.py`†, `relaks/run_relaks.py`† | `RelaksasiDriston_delta.csv`, `RelaksasiDriston_hasil.json` |
| [PSI-SIG_UjiRelaksasiDriston2_2026-12-19](PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md) | `nada_Driston.png` | `relaks/cepat_lib.py`, `relaks/run_hist.py`†, `relaks/run_hist_acak.py`† | `RelaksasiDriston2_delta.csv`, `RelaksasiDriston2_hasil.json`, `RelaksasiDriston2_lema78.json`, `gerbang_RelaksasiDriston2.json` |
| [PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19](PSI-SIG_UjiR3A_SpektrumDispersi_2026-12-19.md) | `R3A_kemiringan_spektrum.png` | `primordial/prim_lib.py` | `R3A_hasil.json`, `gerbang_R3A.json` |

`figur/papan_skor_neraca.png` milik neraca, bukan milik satu uji.

## 6. Yang tidak diubah

- Teks dokumen uji, pra-registrasi, neraca, register status klaim, Daftar Utang, dan makalah tidak disentuh.
- Tidak ada klaim yang berubah status.

## Sumber

Lingkungan kerja sesi Project "Teori Idris 1" (17–19 Desember 2026): folder `.cache/` dan `results/`, `log.md`, dan `notebook.ipynb` yang ditulis layanan komputasi.
