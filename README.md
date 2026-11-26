# Teori Idris I — Postulat Supremasi Informasi (PSI) dan Graf Informasi Spektral (SIG)

Arsip kerja program riset fondasi fisika oleh **Syamsuddin B. Idris** (peneliti independen,
fisika teoretis). Postulatnya: informasi adalah substrat fundamental realitas, dengan ruang-waktu,
materi, dan dinamika muncul dari strukturnya. Hipotesis yang diturunkan darinya divalidasi secara
komputasional — simulasi numerik, uji konvergensi spektral, dan analisis dimensi emergen.

Prioritas metodologis program ini adalah **falsifiabilitas di atas keindahan matematis**. Itu
tercermin pada isi repositori: setiap uji dibekukan lebih dulu dalam berkas pra-registrasi
(`data/prereg_*.json`) yang memuat kriteria lulus dan gugur sebelum data pertama dihitung, dan
hasil yang menggugurkan hipotesis sendiri disimpan setara dengan hasil yang mendukungnya.

## Mulai dari mana

| berkas | isi |
|---|---|
| `makalah/Teori-Idris.pdf` | Buku: *Supremasi Informasi dan Asal-Usul Realitas* (98 halaman) |
| `makalah/Teori_Idris_Sintesis_Terpadu.pdf` | Sintesis terpadu Makalah I–IV |
| `makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf` | Postulat PSI dan geometri tiga dimensi emergen |
| `docs/Teori_Idris_Makalah.md` | Makalah-master, dokumen teknis terpanjang |
| `docs/Teori_Idris_Narasi_Populer.md` | Pengantar untuk pembaca umum |
| [`TIME_LINE.md`](TIME_LINE.md) | Garis waktu pekerjaan dan pengujian, 10 Juli – 26 November 2026, dengan tautan ke setiap dokumen, figur, skrip, dan data |

## Neraca — bagian yang paling penting dibaca

| berkas | isi |
|---|---|
| `docs/PSI-SIG_Daftar_Falsifikasi.md` | Neraca klaim: mana yang lolos, mana yang difalsifikasi, mana yang masih berisiko |
| `docs/PSI-SIG_Daftar_Utang_ToE.md` | Daftar utang terbuka — apa yang belum diturunkan dan apa yang menghalanginya |
| `docs/Naskah_HasilNegatif_DimensiEmergen.md` | Naskah hasil-negatif (bahasa Inggris): jebakan dalam mengklaim empat dimensi emergen dari graf berhingga, termasuk falsifikasi atas konstanta yang program ini sendiri pernah publikasikan |
| `docs/Teori_Idris_Tinjauan_Menyeluruh.md` | Tinjauan menyeluruh atas program |
| `figur/toe_scorecard.png` | Papan skor status tiap klaim |
| `figur/peta_jalan.png` | Peta jalan program |

## Susunan repositori

```
makalah/   5 berkas    buku dan makalah terbit (PDF)
docs/    276 berkas    makalah-master, neraca, dosir uji, dan kajian pustaka (Markdown)
figur/   268 berkas    seluruh figur hasil (PNG), masing-masing dengan keterangan metode di dalamnya
kode/     52 berkas    skrip yang menghasilkan hasil dan figur (Python, LaTeX, notebook)
data/    198 berkas    pra-registrasi beku dan hasil terhitung (JSON, CSV)
```

Data mentah besar (`.npz`, sekitar 56 MB) sengaja tidak disertakan karena dapat dibangkitkan
ulang dari skrip di `kode/`.

## Konvensi yang berlaku di seluruh arsip

- **Operator.** Laplacian ternormalisasi $L_{\rm sym} = I - D^{-1/2} A D^{-1/2}$, spektrum di
  $[0,2]$, jejak $=N$, rerata nilai-eigen $=1$.
- **Dimensi spektral.** $d_s(t) = -2\,d\ln K/d\ln t$ dari jejak panas
  $K(t)=\mathrm{Tr}\,e^{-tL_{\rm sym}}$, dibaca pada plateau inframerah. Lihat
  `docs/Naskah_HasilNegatif_DimensiEmergen.md` §3 untuk mengapa nilai plateau bergantung pada
  konvensi jendela yang dipilih peneliti, dan apa akibatnya bagi ekstrapolasi.
- **Dimensi dari satu estimator dianggap fatamorgana** sampai estimator-silang yang independen
  setuju. Sebaran antar-estimator di atas $1{,}0$ dibaca sebagai bukti objeknya bukan
  manifold-like.
- **Pra-registrasi.** Tiap uji punya berkas `data/prereg_*.json` berisi kriteria lulus, kriteria
  gugur, larangan, dan sering kali ramalan penulis sendiri — dibekukan dengan sha256 sebelum data
  dihitung. Setiap penyimpangan dari rencana dinyatakan terbuka di dokumen hasilnya.
- **Bahasa.** Dokumen program berbahasa Indonesia; naskah hasil-negatif berbahasa Inggris karena
  pembacanya komunitas gravitasi-kuantum diskret.

## Status

Ini **arsip kerja yang sedang berjalan**, bukan teori yang sudah selesai. Dokumen neraca di atas
menyatakan sendiri klaim mana yang masih berdiri dan mana yang sudah digugurkan oleh uji program
ini sendiri — termasuk beberapa yang semula diumumkan sebagai capaian. Pembaca yang ingin menilai
program ini secara adil sebaiknya membaca `docs/PSI-SIG_Daftar_Falsifikasi.md` dan
`docs/Naskah_HasilNegatif_DimensiEmergen.md` lebih dulu, bukan terakhir.

## Reproduksi

Skrip di `kode/` hanya memerlukan `numpy`, `scipy`, dan `matplotlib`; Python 3.9 atau lebih baru.
Beberapa uji berat menyebutkan kebutuhan memorinya di dalam dokumen yang bersangkutan.

```
pip install numpy scipy matplotlib
```

## Lisensi

Hak cipta © Syamsuddin B. Idris.

Repositori ini dilisensikan di bawah **GNU General Public License versi 3** (GPL-3.0). Teks
lengkap lisensi ada di [`LICENSE`](LICENSE). Karya ini disediakan tanpa jaminan apa pun,
sebagaimana dinyatakan pada bagian 15 dan 16 lisensi tersebut.
