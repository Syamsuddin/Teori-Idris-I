# T6 — Prinsip variasional: seleksi mungkin, tapi harganya fine-tuning
### Menguji apakah fungsional aksi buta-dimensi memilih d*=4

**Status:** ⚠️ hasil bernuansa — seleksi variasional *mekanis mungkin*, tapi belum *bebas*
**Rujukan:** PSI-SIG_T5b (aliran lokal tersingkir), PSI-SIG_Fondasi §7.3
**Source teruji:** tifpy_kuhn.py, tifpy_spectral.py, kode fungsional in-line

---

## 1. Latar & disiplin desain
T5b menyingkirkan aliran lokal; menyisakan **prinsip variasional global** sebagai
satu-satunya kandidat seleksi. Uji T6: adakah fungsional aksi S[G] **buta-dimensi**
yang minimum-nya jatuh di d*=4?

**Penjagaan anti-penyelundupan (kritis):** fungsional **tak boleh** menyebut atau
mengandung d secara eksplisit. Ia hanya melihat graf (derajat, segitiga, spektrum).
Ansambel penguji = manifold Kuhn bersih d=1..6 (N≈4k–8k). Bila S/N punya **minimum
interior** pada suatu d*, meminimalkan S *memilih* d*. Bila S/N monoton → tak menyeleksi.

## 2. Fungsional yang diuji
- **S_EH** = Σ_edge kurvatur Forman (analog aksi Einstein–Hilbert ∫R). Buta-dimensi.
- **λ₁** (celah spektral), **C_max** (puncak kapasitas panas termal graf) — kontrol.

## 3. Hasil bagian I — suku tunggal tak pernah menyeleksi
| d | N | deg | S_EH/N | λ₁ | C_max |
|---|---|---|---|---|---|
| 1 | 4096 | 2 | 0.00 | 0.0000 | 0.27 |
| 2 | 4096 | 6 | −6.00 | 0.0032 | 0.62 |
| 3 | 4096 | 14 | −60.0 | 0.0435 | 1.09 |
| 4 | 4096 | 30 | −390 | 0.156 | 1.70 |
| 5 | 7776 | 62 | −2100 | 0.258 | 2.47 |
| 6 | 4096 | 126 | −10206 | 0.508 | 3.29 |

**Ketiganya monoton dalam d.** S_EH turun tanpa batas (dimensi tinggi selalu
"lebih murah") — persis seperti aksi EH murni di fisika, yang juga tak punya minimum.
Tak ada seleksi dari satu suku.

## 4. Hasil bagian II — kompetisi dua suku
Fisika nyata menstabilkan aksi EH dengan **suku lawan** (volume/kosmologis). Analog:
$$ S(d;g) = \underbrace{\hat S_{EH}(d)}_{\text{turun dgn }d} + g\cdot\underbrace{\text{biaya}(d)}_{\text{naik dgn }d}, $$
biaya ∝ deg (konektivitas), keduanya dinormalisasi buta-skala. Argmin vs kopling g:

| g | d* terpilih |
|---|---|
| 0.5 | **4** |
| 1.0 | **4** |
| 2.0 | 3 |
| 4.0 | 2 |
| 8.0 | 1 |
| 16.0 | 1 |

**Kompetisi MENGHASILKAN minimum interior** (seleksi variasional mekanis **mungkin**!)
— **tetapi letak d\* ditentukan oleh kopling bebas g.** d*=4 hanya untuk g∈[0.5,1];
di luar itu 3, 2, atau 1.

## 5. Verdict (jujur & bernuansa)
- **Kabar baik:** untuk pertama kalinya sebuah mekanisme **benar-benar menyeleksi**
  dimensi (minimum interior), bukan mengawetkan. Prinsip variasional lolos di mana
  aliran lokal gagal (T5/T5b). Arah §7.3 fondasi ("titik-tetap fungsional aksi") **hidup**.
- **Kabar buruk (kejujuran):** d*=4 **tidak muncul bebas** — ia butuh kopling g
  di jendela sempit [0.5,1]. Ini memindahkan pertanyaan, bukan menjawabnya:
  "mengapa 4?" → "mengapa g di jendela itu?". Ini **masalah fine-tuning** — persis
  jenis penyelundupan-halus yang saya khawatirkan di depan.
- **Status PSI:** klaim "4 terpilih tanpa penyetelan" **tetap belum terbukti**. Yang
  terbukti: *bentuk* mekanisme seleksi yang benar (variasional, dua-suku bersaing).
  Yang belum: **penentuan g dari prinsip pertama** (bukan dipilih tangan).

## 6. Analisis: apa yang membuat ini bukan (belum) kemenangan
Agar seleksi d*=4 **bebas-fine-tuning**, salah satu harus benar:
1. **g tetap oleh prinsip** — mis. g muncul dari konsistensi internal (renormalisasi,
   syarat titik-tetap), bukan parameter. Belum ada.
2. **d*=4 robust atas rentang-g lebar** — tapi data menunjukkan sebaliknya (sempit).
3. **Suku biaya yang berbeda** memberi minimum di 4 tanpa g halus. Belum diuji tuntas.
Tanpa salah satu, T6 = "seleksi mungkin secara struktur, belum secara alami".

## 7. Reproduksibilitas
- Ansambel: `tifpy_kuhn` d=1..6. Fungsional: `total_forman_per_node` (in-line §2).
- Estimator spektral: `tifpy_spectral` (eksak Kuhn + KPM untuk N besar).
- Figur: sig_T6_variasional.png (panel a=suku tunggal monoton, b=kompetisi & argmin).

## 8. Agenda T6b/T7 — menutup celah fine-tuning
1. **Fungsional tanpa parameter**: cari S[G] yang punya minimum interior *intrinsik*
   (mis. rasio dua invarian spektral berskala berbeda) — tanpa kopling tangan.
2. **Syarat titik-tetap**: perlakukan g sbukan sebagai konstanta melainkan hasil
   syarat self-consistency (dimensi spektral = dimensi Hausdorff → satu persamaan).
3. **Aksi Benincasa–Dowker sejati** (dari pencacahan interval kausal), yang di
   causal-set theory diketahui peka-dimensi — implementasi diskret penuh.
Prinsip: seleksi sejati harus memberi 4 **tanpa** tuas yang bisa diputar. Sampai itu,
PSI belum menjawab "mengapa 4".
