# Daftar Periksa Pra-Registrasi

*17 Desember 2026, 17:50 WITA. Disetujui Pak Syams ("Ya perbaiki") sesudah teguran 17:44 WITA: terlalu banyak kesalahan rumusan yang saya akui sendiri. Dokumen ini melengkapi aturan kerja 2 (pra-registrasi) dan berlaku mulai uji berikutnya. Ia tidak mengubah Instruksi Project; itu wewenang Pak Syams.*

## 1. Mengapa dokumen ini ada

Dalam dua uji terakhir ada tujuh kesalahan rumusan, semuanya di tahap menyusun pra-registrasi:

| # | uji | kesalahan | akibat |
|---|---|---|---|
| 1 | Bocor Kiralitas | kontrol kiral nol karena simetri arah | adendum 1 |
| 2 | Bocor Kiralitas | kriteria P0 membandingkan besaran yang memang berubah kuat dalam rentangnya | adendum 2, uji ulang tidak buta |
| 3 | Bocor Kiralitas | aturan "fluks rata" gugur melawan data | entri neraca B34 (ini hasil uji, bukan cacat rumusan) |
| 4 | Massa | objek kalibrasi aljabar salah tanda ($e\wedge+\iota$, seharusnya $i(e\wedge-\iota)$) | adendum 1 |
| 5 | Massa | pembanding konvergensi lebih kasar dari kisi utama | adendum 1 |
| 6 | Massa | klausul Ward dipasang pada frekuensi tak nol, padahal hanya identitas di frekuensi nol | klausul cacat, dicatat |
| 7 | Massa | P5 disebut ramalan padahal identitas eksak | label diperbaiki saat beku |

Akar yang sama: klausul ditulis dari penalaran tangan lalu dibekukan dalam hitungan menit, tanpa dicoba dulu pada kontrol.

## 2. Beku dua tahap

**Tahap 1: beku gerbang.** Yang dibekukan hanya objek kontrol, penduga, dan ambang gerbang. Lalu semua gerbang dijalankan pada kontrol (kisi kubik, aljabar, kasus yang jawabannya diketahui). Belum ada besaran objek uji yang dihitung.

**Tahap 2: beku ramalan.** Dilakukan hanya sesudah semua gerbang lolos. Berkas tahap 2 memuat sha256 tahap 1 dan hasil gerbangnya. Baru sesudah itu objek uji dihitung.

Bila gerbang gagal di tahap 1, rumusannya diperbaiki dan tahap 1 diulang dengan sha256 baru; yang lama diberi penanda tersalip. Ramalan tetap buta karena belum ditulis sebagai dokumen beku dan objek uji belum disentuh.

Adendum sesudah tahap 2 tetap ada sebagai jalur darurat, tetapi setiap pemakaiannya dihitung sebagai kesalahan rumusan.

## 3. Enam pertanyaan untuk setiap klausul

Setiap gerbang dan setiap ramalan harus menjawab keenamnya secara tertulis di berkas pra-registrasi.

1. **Jenis.** Identitas eksak, teorema bersyarat, atau ramalan numerik? Identitas diberi label "uji kode" dan tidak dihitung sebagai ramalan.
2. **Wilayah sah.** Pada parameter mana klausul ini berlaku (frekuensi, arah, rentang $q$, massa)? Di luar wilayah itu klausul tidak dipasang.
3. **Besaran pembanding.** Bila klausul membandingkan dua nilai (rasio, selisih), apakah besaran itu memang diharapkan tetap dalam rentang yang dipakai? Diperiksa pada kontrol.
4. **Kalibrasi pada resolusi yang sama.** Apakah penduga sudah memulihkan nilai yang diketahui pada ukuran kisi dan parameter yang sama dengan uji? Pembanding konvergensi harus lebih halus dari kisi utama, tidak lebih kasar.
5. **Kepekaan.** Adakah kontrol yang membuat klausul ini gagal bila efeknya memang ada? Kontrol itu harus terbukti tak nol pada arah dan parameter yang dipakai.
6. **Titik gugur.** Ambang lolos, ambang gugur, dan zona ambigu tertulis sebagai angka.

Dua syarat tambahan untuk objek kalibrasi:

- Ditulis sebagai rumus eksplisit, bukan uraian.
- Memiliki sifat yang sama dengan objek uji pada hal yang diramalkan (riil atau imajiner, simetri, dimensi).

## 4. Uji kering

Kode yang akan dijalankan pada objek uji dijalankan lebih dulu, utuh, pada kontrol. Setiap klausul harus menghasilkan angka pada kontrol sebelum tahap 2 dibekukan. Klausul yang tidak bisa dicoba pada kontrol ditandai "tak teruji kering" beserta alasannya.

## 5. Catatan kesalahan di kepala laporan

Baris pertama setiap naskah hasil dan setiap laporan ke Pak Syams memuat:

> Catatan kesalahan: *n* adendum sesudah tahap 2; *k* klausul cacat rumusan; *j* butir diselesaikan tidak buta.

Sasaran: ketiganya nol. Hitungan dilaporkan apa adanya, termasuk bila tidak nol.

## 6. Apa yang tertangkap dan apa yang tidak

| kesalahan | tertangkap oleh |
|---|---|
| 1 kontrol kiral nol | pertanyaan 5 dan uji kering |
| 2 kriteria P0 | pertanyaan 3 |
| 4 objek kalibrasi salah tanda | syarat objek kalibrasi dan tahap 1 |
| 5 pembanding terlalu kasar | pertanyaan 4 |
| 6 klausul Ward | pertanyaan 2 |
| 7 P5 identitas | pertanyaan 1 |
| 3 "fluks rata" gugur | tidak tertangkap, dan memang tidak boleh: itu dugaan fisika yang dijatuhkan data |

Batas jujurnya: daftar ini menekan kesalahan rumusan, tidak menjamin bebas salah. Dugaan fisika saya tetap bisa keliru; menjatuhkannya adalah tugas uji.
