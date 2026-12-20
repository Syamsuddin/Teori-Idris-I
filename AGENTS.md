# AGENTS.md — arah dan peta akses untuk agen AI

*Diperbarui 20 Desember 2026, 10:00 WITA.*

Berkas ini untuk agen AI apa pun (ChatGPT, Codex, Claude, Gemini, dan lainnya) yang membaca atau
bekerja di repositori ini. Isinya: apa repositori ini, cara mengaksesnya, urutan baca, di mana
mencari jawaban, dan aturan yang mengikat. Aturan kerja lengkap ada di [`CLAUDE.md`](CLAUDE.md);
berkas itu berlaku untuk **semua** agen, bukan hanya Claude.

> **For non-Indonesian agents.** This repository is the working archive of an independent
> foundational-physics research program ("Teori Idris I"). Documents are in Indonesian. Claim status
> must be read from the falsification ledger and the claim register, never from older papers or
> scoreboards. Struck-through text marks retired claims. The full binding rules are in `CLAUDE.md`.

## 1. Repositori ini dalam satu paragraf

Teori Idris I (PSI–SIG) adalah program riset fondasi fisika milik Syamsuddin B. Idris. Postulatnya:
informasi relasional adalah dasar, dan ruang, waktu, materi, dan energi diturunkan dari graf bibit
berinformasi minimal. Metodenya deduktif dan dipandu uji komputasi: lema dulu, pra-registrasi beku,
kontrol kalibrasi, baru komputasi. Hasil yang menggugurkan dicatat sejajar dengan hasil yang
mendukung. **Per 20 Desember 2026 belum ada klaim yang sekaligus berhadapan dengan data pengamatan,
bebas parameter, dan belum gugur.** Jangan menggambarkan teori ini sebagai terbukti atau
terkonfirmasi.

## 2. Cara mengakses

- **Dengan klon:** `git clone https://github.com/Syamsuddin/Teori-Idris-I`
- **Tanpa klon (agen peramban):** baca berkas mentah, bukan halaman GitHub. Polanya
  `https://raw.githubusercontent.com/Syamsuddin/Teori-Idris-I/main/<path>`, misalnya
  `https://raw.githubusercontent.com/Syamsuddin/Teori-Idris-I/main/STATUS_KLAIM.md`.
- **Berkas besar, jangan dibaca utuh.** Cari dengan kata kunci atau baca per bagian:

  | berkas | ukuran | cara pakai |
  |---|---|---|
  | `INDEX.md` | 245 KB | peta semua dokumen dan berkas; cari nama uji, figur, atau kode entri |
  | `TIME_LINE.md` | 261 KB | urutan kerja per tanggal; cari tanggal atau kode uji |
  | `docs/Teori_Idris_Makalah.md` | 399 KB | makalah-master; baca per nomor bagian (mis. `§4.60`) |
  | `docs/PSI-SIG_Daftar_Utang_ToE.md` | 153 KB | utang terbuka; cari per kode `U-…` |

## 3. Urutan baca

1. [`README.md`](README.md): gambaran dan keadaan terkini.
2. [`STATUS_KLAIM.md`](STATUS_KLAIM.md): tiap klaim utama dengan golongan buktinya (teorema,
   bersyarat pada postulat, numerik internal, dibandingkan dengan data, atau gugur).
3. [`docs/PSI-SIG_Daftar_Falsifikasi.md`](docs/PSI-SIG_Daftar_Falsifikasi.md): neraca. Kelas A
   lolos, B difalsifikasi, C aktif-berisiko, D belum diuji.
4. [`CLAUDE.md`](CLAUDE.md) §2 dan §8: keadaan program dan jebakan yang sudah pernah menjerat.
5. [`docs/Rumusan_Postulat_Kunci_2026-12-19.md`](docs/Rumusan_Postulat_Kunci_2026-12-19.md):
   postulat yang berdiri, titik gugurnya, dan dua postulat yang belum ada.

## 4. Peta: pertanyaan ke berkas

| bila ingin tahu | buka |
|---|---|
| status sebuah klaim atau entri (mis. A8, B43, D15) | `docs/PSI-SIG_Daftar_Falsifikasi.md`, lalu `STATUS_KLAIM.md` |
| postulat dan revisinya | `docs/PSI_v1.1_Usulan_Revisi_Postulat.md`, `docs/Rumusan_Postulat_Kunci_2026-12-19.md` |
| mengapa 3+1 dimensi, dan syaratnya | `docs/PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md` |
| arti Driston (entitas dasar) | `docs/Definisi_Driston_K4_2026-12-19.md` |
| konstanta Planck, laju cahaya, skala panjang | `docs/PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md` |
| apa yang belum diturunkan dan penghalangnya | `docs/PSI-SIG_Daftar_Utang_ToE.md` |
| hasil satu uji | cari nama ujinya di `INDEX.md`; dokumennya `docs/PSI-SIG_Uji<Nama>_<tanggal>.md` |
| pra-registrasi sebuah uji | `data/prereg_<Nama>*.json`; hash sha256-nya dikutip di dokumen hasil |
| angka hasil, figur, dan kode sebuah uji | baris *Rujukan* entri ujinya di `TIME_LINE.md` |
| apa yang gugur dan mengapa | kelas B di neraca; `docs/Naskah_HasilNegatif_DimensiEmergen.md` |
| penilaian menyeluruh atas program | `docs/Teori_Idris_Tinjauan_Menyeluruh.md` |
| penjelasan untuk pembaca umum | `docs/Teori_Idris_Narasi_Populer.md` |
| riwayat perubahan arsip | `CHANGELOG.md`; koreksi klaim di bagian "Koreksi dan pembalikan" `TIME_LINE.md` |
| cara mengutip | `CITATION.cff` (lisensi GPL-3.0) |

## 5. Peta folder

```
makalah/   PDF terbit (buku, sintesis, PSI v1.0)
docs/      dokumen Markdown: makalah-master, neraca, dokumen uji, bukti, telaah
data/      pra-registrasi beku (prereg_*.json, adendum*.json) dan berkas hasil (JSON, CSV)
figur/     figur hasil (PNG)
kode/      skrip uji dan modul; kode/kristal_k4/ = kode, log run, dan buku catatan fase Desember 2026
assets/    gambar README (dibangkitkan skrip)
```

`INDEX.md` dibangkitkan oleh `python3 kode/build_index.py` dari `TIME_LINE.md`. Jangan menyuntingnya
dengan tangan.

## 6. Aturan yang mengikat (ringkas)

1. **Status klaim hanya dari neraca dan `STATUS_KLAIM.md`.** Makalah-master dan dokumen lama masih
   memuat klaim yang sudah gugur. Papan skor lama (`figur/toe_scorecard.png`) bukan bukti.
2. **Teks tercoret (`~~…~~`) adalah klaim yang gugur atau dicabut.** Jangan mengutipnya sebagai klaim
   hidup. Contoh yang sering terbawa: konstanta 𝔻 = 0,035 dan relasi n_s = 5 − d_s sudah gugur.
3. **Kata "bukti" hanya untuk derivasi analitik.** Hasil komputasi adalah bukti empiris dan arah.
4. **Sebut syaratnya.** Banyak hasil bersyarat pada postulat yang belum diturunkan (PSI V, PSI VI′,
   V1, V2). Angka 3 dimensi ruang, misalnya, bersandar pada PSI V.
5. **Hasil negatif ikut disebut** setiap kali Anda merangkum program ini untuk orang lain.
6. **Pra-registrasi beku tidak diubah.** Uji baru mengikuti alur `CLAUDE.md` §6: lema, pra-registrasi
   dengan ambang tetap dan sha256, kontrol kalibrasi, baru komputasi.
7. **Jangan menyunting dokumen master dan jangan commit atau push** kecuali pemilik repositori
   memintanya.
8. **Pisahkan yang Anda periksa sendiri dari yang Anda ambil dari dokumen.**

## 7. Batas arsip yang perlu diketahui

- **Kode fase Desember belum dapat dijalankan langsung dari klon bersih.** Pustakanya memakai path
  lingkungan kerja, dan sebagian besar kode uji ada di sel buku catatan
  (`kode/kristal_k4/notebook_tanpa_gambar.ipynb`). Data mentah besar tidak ikut. Rinciannya di
  `docs/Arsip_Kode_Data_FaseDesember_2026-12-20.md`.
- **Padanan path di dokumen Desember:** `.cache/X` berarti `kode/kristal_k4/X`; `results/X` berarti
  `data/X` atau `figur/X`.
- **Nama berkas di dalam dokumen Desember memakai nama Project** (`STATUS_KLAIM_v38.md`,
  `Teori_Idris_Makalah_v82.md`, awalan `claude/`). Di repositori namanya stabil tanpa akhiran versi.
- **Git tidak membuktikan waktu pembekuan pra-registrasi fase Desember.** Berkasnya dikomit sesudah
  hasil keluar. Bukti yang ada: field `dibekukan_utc`, hash di dokumen hasil, dan log run.
- Sekitar 94 dokumen lama memuat penanda lingkungan kerja lama (`{{artifact:…}}`, path
  `/Users/…`) yang tidak terbuka dari sini.
