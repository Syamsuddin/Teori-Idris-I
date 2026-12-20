# Catatan perubahan

Perubahan besar arsip, terbaru di atas. Rincian per tanggal ada di [`TIME_LINE.md`](TIME_LINE.md).

## Peta akses untuk agen AI — 20 Desember 2026

- `AGENTS.md` baru di akar repositori: cara mengakses (klon atau berkas mentah), urutan baca, peta
  pertanyaan ke berkas, ringkasan aturan yang mengikat, dan batas arsip. Aturan lengkap tetap di
  `CLAUDE.md`, yang berlaku bila keduanya berbeda.
- Tautan ke `AGENTS.md` di README, `CLAUDE.md`, dan titik masuk `INDEX.md`. Label "neraca v36" yang
  usang di titik masuk `INDEX.md` dihapus.

## Arsip kode dan data fase Desember — 20 Desember 2026

Berkas dari lingkungan kerja tempat uji 17–19 Desember dijalankan disalin ke repositori. Rincian,
peta dokumen ke artefak, dan batasnya ada di
[`docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md`](docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md).

### Ditambahkan

- `kode/kristal_k4/`: cermin folder `.cache/` lingkungan kerja (15 berkas Python, 3 berkas C, berkas
  antara kecil, tiga pickle kompleks sel), log run `log.md`, buku catatan 203 sel
  `notebook_tanpa_gambar.ipynb`, dan `environment.lock.json`.
- 44 berkas hasil dan gerbang kalibrasi di `data/`.
- 7 figur di `figur/`, termasuk papan skor neraca v48 (`papan_skor_neraca.png`).
- Baris *Rujukan* pada 29 entri fase 11 di `TIME_LINE.md`, ditautkan ke berkas yang disebut dokumennya;
  `INDEX.md` dan `assets/fase.svg` dibangkitkan ulang.

### Batas yang perlu diketahui pembaca

- **Kode belum dapat dijalankan langsung dari klon bersih.** Pustaka memakai path lingkungan kerja
  (`$CS_WORKDIR/.cache/`, `/home/claude/results/`, empat di antaranya path mutlak). Belum diuji ulang.
- **Sebagian besar kode uji ada di sel buku catatan**, bukan di skrip. Buku catatan disalin tanpa
  keluaran gambar dan tidak dijalankan ulang.
- **Data mentah besar tidak ikut** (sekitar 58 MB: `*.npz`, berkas biner simulasi, program terkompilasi).
- **Hanya dua pustaka yang hash-nya dapat dicocokkan** dengan nilai yang dikutip dokumen
  (`cepat_lib.py`, `prim_lib.py`; keduanya cocok).
- **Papan skor** dihitung dari ekstrak kolom status yang diperbarui tangan; cacahnya cocok dengan
  neraca v48, tetapi langkah dari neraca ke ekstrak belum otomatis.
- Git tetap tidak membuktikan waktu pembekuan pra-registrasi; `log.md` memuat jam tiap sel tetapi
  merupakan berkas salinan.

## Konsolidasi v48 — 19 Desember 2026

Impor pekerjaan 10–19 Desember 2026 dari Project claude.ai "Teori Idris 1" ke repositori.

### Ditambahkan

- 50 dokumen baru di `docs/`: uji kristal K₄ (J1, L1–L1c), proses D2 dan versi waktu diskretnya,
  H-RW v3–v4, Teorema 3+1, Kamus Planck, entropi vakum, isi energi rendah, kopling K-b, bocor
  kiralitas, Uji Massa, vakum kopling kuat, dinding domain, η kopling kuat, satu domain, front
  Lieb–Robinson, batas kerapatan energi (R1), foton tautan kuantum, simetri C dan P waktu diskret,
  muatan latar foton, Driston dan relaksasinya, R3A, rancangan uji, telaah arah, dan rumusan postulat
  kunci.
- 49 pra-registrasi dan 4 adendum di `data/` (`prereg_*_2026-12-1*.json`, `adendum*.json`,
  `prereg_girth_nilpoten2_K4.json`).
- `kode/papan_skor_neraca_gen.py`: papan skor yang dihitung mekanis dari kolom status neraca.
- Aturan topik "kristal" di `kode/build_index.py`, dan fase 11 di `TIME_LINE.md`.

### Diperbarui

- Dokumen master dari Project: `docs/Teori_Idris_Makalah.md` (versi 82 dengan jahitan sampai
  19 Desember), `docs/PSI-SIG_Daftar_Falsifikasi.md` (neraca v48, 119 entri),
  `docs/PSI-SIG_Daftar_Utang_ToE.md` (konsolidasi ke-31), `STATUS_KLAIM.md` (v48).
- `INDEX.md` dibangkitkan ulang; `assets/neraca.svg` dan `assets/fase.svg` dibangkitkan ulang dari
  neraca v48 dan garis waktu (kartu temuan diketik tangan, seperti sebelumnya).
- `README.md` (status, lencana, susunan repositori) dan `CLAUDE.md` §2–3.

### Batas yang perlu diketahui pembaca

- ~~**Kode, data hasil, dan figur fase Desember belum ada di repositori.** Hitungannya berjalan di
  lingkungan kerja Claude dan berkasnya tidak tersimpan di Project. Dokumen menyebut berkas seperti
  `results/*.json`, `.cache/*.py`, atau nomor run; berkas itu tidak dapat dibuka dari sini. Hasil fase
  ini karena itu belum dapat dijalankan ulang dari repositori.~~ *(tersalip 20 Desember 2026: pustaka
  kode, data hasil, figur, dan rekaman run ditambahkan; lihat bagian di atas. Yang tetap berlaku: hasil
  fase ini belum dapat dijalankan ulang langsung dari klon bersih.)*
- **Waktu pembekuan pra-registrasi tidak dibuktikan oleh git.** Berkas `prereg_*` dikomit pada
  19 Desember, sesudah hasilnya keluar. Bukti pembekuan yang tersedia: field `dibekukan_utc` di tiap
  berkas, sha256 yang dikutip di dokumen hasil (semua berkas yang diimpor cocok dengan hash itu), dan
  cap waktu pembuatan berkas di Project. Pra-registrasi Uji J1 (`2ba8f3ae`) tidak ada di Project dan
  tidak diimpor.
- **Nama berkas berbeda dari rujukan di dalam dokumen.** Dokumen fase Desember merujuk nama Project
  (`STATUS_KLAIM_v38.md`, `PSI-SIG_Daftar_Falsifikasi_v38.md`, `Teori_Idris_Makalah_v82.md`,
  `PSI-SIG_Daftar_Utang_ToE_k21.md`, awalan `claude/`). Di repositori dokumen itu memakai nama stabil
  tanpa akhiran versi. Teks dokumen tidak diubah.
- **Tidak diimpor:** `GRAPH_REPORT_Teori_Idris_2026-12-15.md` (keluaran graf yang dibangkitkan; graf
  lama tetap di `graphify-out/`), paket entri Unifisika (`Unifisika_*.json`, `Unifisika_Pesan_Impor`;
  milik aplikasi lain), dan `Instruksi_Project_Teori_Idris.md` (isinya sudah tercakup di `CLAUDE.md`
  dan instruksi Project).
- Tabel "Neraca falsifikasi per entri" di `TIME_LINE.md` masih berhenti di v37; entri sesudahnya
  dibaca dari neraca sendiri.
