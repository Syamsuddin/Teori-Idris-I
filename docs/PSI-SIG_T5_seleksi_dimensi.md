# T5 — Uji Seleksi-Dimensi (H3): hasil negatif pertama yang menggigit
### Apakah dimensi TERPILIH oleh dinamika, atau hanya diawetkan?

**Status:** ❌ hasil negatif (untuk aturan yang diuji) — informatif & falsifikasi-relevan
**Rujukan:** PSI-SIG_Fondasi_v0.1 §7.3 (utang seleksi), PSI-SIG_T4_4manifold_formal (H3)
**Source teruji:** tifpy_spectral.py, kode aliran in-line (lihat §5)

---

## 1. Pertanyaan (H3 — inti postulat PSI)
T3b/T4 membuktikan dimensi bisa **stabil** (2→2, 3→3, 4→4), tapi dimensi itu
**ditanam lewat seed**. Pertanyaan sesungguhnya PSI, ditandai terbuka di §7.3
fondasi ("mengapa graf INI / mengapa 4"):
> **H3.** Adakah aturan deterministik buta-dimensi yang **memilih** satu dimensi
> d* sebagai *attractor* — sehingga seed berdimensi berapa pun mengalir ke d*
> yang **sama**, tak bergantung titik awal?

Ini beda tajam dari pengawetan:
- **Pengawetan (T3b/T4):** d_akhir = d_seed. Aturan menghormati apa yang diberi.
- **Seleksi (H3):** d_akhir = d* untuk **semua** d_seed. Aturan memaksa satu dimensi.

Hanya seleksi yang menjawab "mengapa 4". Pengawetan tidak.

## 2. Desain uji (falsifiabel)
Terapkan **satu** aturan aliran deterministik ke **lima seed berdimensi berbeda**;
ukur d_s(heat) tiap 5 langkah. Kriteria:
- **H3 didukung** bila semua trajektori konvergen ke d* bersama (garis bertemu).
- **H3 gagal** bila tiap seed tetap di sekitar dimensi awalnya (garis sejajar,
  tak bertemu).

**Seed** (N≈900–1300, derajat menaik dengan dimensi):
kisi periodik 1D/2D/3D/4D + graf acak Erdős–Rényi (kontrol tak-berstruktur).

**Aturan aliran — homogenisasi kurvatur Forman–Ricci:**
kurvatur diskret F(u,v)=4−deg(u)−deg(v)+3·(#segitiga bersama) adalah invarian
struktural buta-dimensi. Tiap langkah: putus edge berkurvatur-terendah
(bottleneck), tambah edge berjarak-2 di wilayah rapat (menutup segitiga), jaga
jumlah edge & batas derajat. Ini analog diskret aliran Ricci — kandidat alami
"perata geometri" yang, bila punya titik-tetap berdimensi, akan menyeleksi.

## 3. Hasil
Dimensi awal seed (heat): 1D=1.00, 2D=2.02, 3D=3.62, 4D=4.82, acak=5.68.

Setelah 25 langkah aliran (heat-kernel):
| seed | d₀ | d(25) | jejak (langkah 0,5,10,15,20,25) |
|---|---|---|---|
| 1D-kisi | 1.00 | 1.73 | 1.00 → 1.30 → 1.38 → 1.47 → 1.59 → 1.73 |
| 2D-kisi | 2.02 | 1.18 | 2.02 → 1.52 → 2.06 → 1.83 → 1.56 → 1.18 |
| 3D-kisi | 3.62 | 3.44 | 3.62 → 3.65 → 3.03 → 3.54 → 2.72 → 3.44 |
| 4D-kisi | 4.82 | 4.52 | 4.82 → 4.81 → 4.77 → 4.72 → 4.67 → 4.52 |
| acak-ER | 5.68 | 5.62 | 5.68 → 5.61 → 5.58 → 5.64 → 5.62 → 5.62 |

**Trajektori tetap terpisah** dalam lima pita berbeda. Tidak ada titik pertemuan.
Rentang akhir (1.18 … 5.62) hampir selebar rentang awal (1.00 … 5.68).

### 3.1 Caveat penting — keandalan bacaan dimensi absolut
Jejak di atas memakai **heat-kernel saja**. Triangulasi tiga-estimator pada seed
**awal** menunjukkan ketaksepakatan besar di dimensi tinggi:
| seed | heat | Weyl | Haus | Δ |
|---|---|---|---|---|
| 1D | 1.00 | 1.03 | 1.00 | 0.03 |
| 2D | 2.02 | 2.18 | 1.90 | 0.28 |
| 3D | 3.62 | 5.10 | 2.53 | **2.57** |
| 4D | 4.82 | **−2.08** | 2.82 | **6.90** |
| acak | 5.68 | 9.60 | 3.95 | **5.65** |

Menurut standar falsifikasi kita sendiri (§3 usulan matematis: "kalau d_s→4 tapi
d_Weyl→3.2, itu tanda artefak"), **bacaan dimensi absolut untuk seed 3D/4D/acak
TIDAK andal** di sini. Sebabnya: N kecil (900–1300) pada dimensi tinggi + kisi
kecil (3D L=10, 4D L=6) → tak ada dekade penskalaan bersih; Weyl bahkan negatif
(fit ill-conditioned, ada RankWarning). Ini pola yang sama seperti T4 pada torus
kecil.

**Mengapa kesimpulan T5 tetap berdiri meski begitu:** verdict H3 **tidak**
bergantung pada nilai dimensi absolut yang akurat. Ia bergantung pada **apakah
trajektori dari titik-titik awal berbeda menyatu atau tidak** — sebuah pernyataan
*relatif* atas 25 langkah. Kelima seed jelas tetap terpisah dalam pita masing-
masing (bahkan hanya dengan heat-kernel, estimator paling stabil), jadi
"tak ada attractor bersama" kokoh. Namun: uji seleksi yang **definitif** harus
memakai seed berdimensi tinggi pada N jauh lebih besar (via estimator skalabel
KPM/Chebyshev) agar tiap trajektori sendiri berada di rezim andal. Uji ini
karena itu bersifat **indikatif kuat**, belum definitif untuk d≥3.

## 4. Verdict
- **H3: ❌ GAGAL untuk aturan ini.** Homogenisasi kurvatur Forman **tidak**
  menyeleksi dimensi; ia (kira-kira) mengawetkannya dengan fluktuasi. Tidak ada
  attractor d* bersama.
- Ini **bukan** kegagalan postulat PSI secara keseluruhan — ini kegagalan **satu
  kandidat aturan seleksi**. Sama seperti SPG di T3, hasil negatif mempersempit
  ruang: perata-geometri lokal saja tak cukup untuk seleksi.
- **Nilai falsifikasi:** menegaskan bahwa T4 (d→4) adalah pengawetan, bukan bukti
  "4 istimewa". Klaim terkuat PSI tetap belum terbukti — dan kini kita tahu satu
  jalan yang **tidak** menuju ke sana.
- **Tingkat keyakinan: indikatif kuat, belum definitif** (lihat §3.1). Verdict
  bersandar pada *non-konvergensi relatif* trajektori, yang jelas; tapi bacaan
  dimensi absolut seed d≥3 tak-andal pada N kecil ini. Uji definitif menuntut
  N besar + estimator skalabel.

## 5. Reproduksibilitas
- Estimator: `tifpy_spectral.d_heat_robust/d_weyl/d_haus`.
- Kurvatur & aliran: fungsi `forman_edges`, `curvature_flow_step` (in-line, §2).
- Aliran deterministik pada urutan kurvatur; seed acak-ER pakai RNG seed=0 (hanya
  membentuk seed, bukan aliran). Figur: sig_T5_seleksi_dimensi.png.

## 6. Arah berikutnya (kandidat aturan seleksi yang belum diuji)
Kegagalan ini memberi petunjuk: seleksi butuh aturan yang **tidak menghormati**
dimensi seed. Kandidat:
1. **Aliran dengan sumber/sink** (bukan konservatif): edge total boleh tumbuh/susut
   menurut fungsional yang minimum di d tertentu — meniru "aksi" §7.3.
2. **Aturan bergantung-t difusi**: sambungan diarahkan oleh probabilitas-kembali
   jalan-acak, yang eksplisit peka-dimensi.
3. **Fungsional aksi eksplisit** (mis. aksi Benincasa–Dowker dari causal set) yang
   diminimalkan — seleksi via prinsip variasional, bukan aliran lokal buta.
Semua tetap harus deterministik + kovarian (KV). Ini agenda T5b.
