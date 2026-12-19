# Catatan perubahan

Perubahan besar arsip, terbaru di atas. Rincian per tanggal ada di [`TIME_LINE.md`](TIME_LINE.md).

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

- **Kode, data hasil, dan figur fase Desember belum ada di repositori.** Hitungannya berjalan di
  lingkungan kerja Claude dan berkasnya tidak tersimpan di Project. Dokumen menyebut berkas seperti
  `results/*.json`, `.cache/*.py`, atau nomor run; berkas itu tidak dapat dibuka dari sini. Hasil fase
  ini karena itu belum dapat dijalankan ulang dari repositori.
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
