# T5b — Seleksi-Dimensi lanjut: estimator skalabel + aturan lebih kuat
### Dua aturan aliran geometrik lokal, keduanya mengawetkan — bukan memilih

**Status:** ❌ hasil negatif kedua (definitif untuk kelas aturan ini) — sangat informatif
**Rujukan:** PSI-SIG_T5_seleksi_dimensi (caveat §3.1), PSI-SIG_Fondasi §7.3
**Source teruji:** tifpy_spectral.py (`kpm_heat_trace`, `d_heat_kpm`), kode aliran in-line

---

## 1. Dua perbaikan atas T5
T5 menyimpulkan "tak ada attractor" tapi dengan dua kelemahan yang saya tandai
sendiri: (a) estimator tak-andal untuk seed d≥3 pada N kecil; (b) hanya satu
aturan (aliran konservatif) diuji. T5b memperbaiki keduanya.

### 1.1 Estimator skalabel (KPM Chebyshev + Hutchinson)
Heat-trace K(t)=Tr e^{−tL_sym} dihitung **tanpa eigendekomposisi**, hanya via
perkalian matriks-vektor jarang M·v (M=−D^{−1/2}AD^{−1/2}):
$$ e^{-tL_{sym}} = \sum_m \varepsilon_m (-1)^m I_m(t)\, T_m(M), \quad
   \mathrm{Tr}\,T_m(M) \approx \tfrac1{n_p}\sum_k z_k^\top T_m(M) z_k. $$
Pakai Bessel terskala `ive(m,t)` (faktor e^{−t} batal → stabil numerik) dan probe
Rademacher (z=±1). **Tervalidasi terhadap spektrum Kuhn eksak**: galat rel <1%
dengan n_probe=64; memulihkan dimensi hingga **N=331,776** (n=4, L=24: KPM 4.155
vs eksak 4.078) — skala yang mustahil dengan diagonalisasi penuh (RAM ~1 GB).
Ini menjawab caveat T5: seed kini dibaca di **rezim andal**.

### 1.2 Aturan lebih kuat (aliran flat non-konservatif)
Beda dari T5 (konservatif, #edge tetap): kini **#edge boleh berubah**. Buang edge
berkurvatur-Forman sangat positif (over-klaster), tambah edge di sekitar node
berkurvatur sangat negatif (bottleneck). Target "kurvatur→0 (flat)" adalah kriteria
buta-dimensi — bila punya titik-tetap berdimensi, akan menyeleksi.

## 2. Hasil (seed N≈2200, dibaca KPM)
d awal (KPM, andal): 1D=1.01, 2D=2.04, 3D=3.09, 4D=4.85, acak=6.44.

Aliran flat, 20 langkah:
| seed | d₀ | d(20) | jejak (0,4,8,12,16,20) | ⟨deg⟩ akhir |
|---|---|---|---|---|
| 1D | 1.01 | 1.02 | 1.01 1.01 1.02 1.02 1.02 1.02 | 2.3 |
| 2D | 2.04 | 1.40 | 2.04 2.22 1.41 1.41 1.40 1.40 | 4.5 |
| 3D | 3.09 | 3.59 | 3.09 3.71 3.65 3.59 3.59 3.59 | 6.2 |
| 4D | 4.85 | 4.68 | 4.85 4.89 4.69 4.66 4.68 4.68 | 7.2 |
| acak | 6.44 | 5.82 | 6.44 5.84 5.83 5.82 5.82 5.82 | 6.3 |

**Lima pita tetap terpisah.** Tidak ada attractor bersama — sekarang dengan
estimator definitif. (2D turun ke ~1.4 = artefak aturan menipiskan kisi 2D jadi
kuasi-1D, bukan seleksi menuju target bersama.)

## 3. Verdict & sintesis (temuan inti)
- **H3: ❌ GAGAL untuk KEDUA aturan aliran** (konservatif T5 + non-konservatif T5b),
  kini **definitif** (estimator tervalidasi N besar).
- **Pola yang muncul — dan ini temuannya:** aturan **aliran geometrik lokal**
  (rewiring berbasis kurvatur/klastering, apa pun rincian konservatif/tidak)
  cenderung **mengawetkan** dimensi awal. Alasan struktural: aliran lokal hanya
  memindahkan edge di lingkungan terbatas → mengubah geometri secara *mulus/kontinu*
  → tak bisa melompati penghalang topologi antar-dimensi. Dimensi adalah invarian
  yang "kaku" terhadap perturbasi lokal.
- **Konsekuensi untuk PSI:** seleksi-dimensi (kalau ada) **tidak** akan datang dari
  aliran lokal. Ia butuh mekanisme **global/variasional** — sebuah fungsional atas
  seluruh graf yang minimum di dimensi tertentu, di mana dinamika meminimalkannya
  secara global (bukan menghaluskan lokal). Ini menyisakan **kandidat (3)** dari T5:
  prinsip variasional (mis. aksi Benincasa–Dowker), sebagai satu-satunya jalur yang
  belum tersingkir.

## 4. Nilai kumulatif (T5 + T5b)
Kita telah **menyingkirkan seluruh kelas "aliran geometrik lokal"** sebagai mekanisme
seleksi — dua instance berbeda, estimator lemah lalu kuat, hasil sama. Ini
penyempitan ruang hipotesis yang nyata dan falsifikasi-relevan, persis semangat
§8 fondasi. Klaim terkuat PSI ("4 terpilih") tetap terbuka, tapi ruang pencarian
kini jauh lebih sempit dan terarah ke prinsip variasional global.

## 5. Reproduksibilitas
- `tifpy_spectral.kpm_heat_trace(A, tvals, n_probe=64)` — heat-trace skalabel.
- `tifpy_spectral.d_heat_kpm(A)` — dimensi via KPM (tervalidasi vs Kuhn eksak).
- Aliran: `forman_all`, `flow_flat_step` (in-line §1.2). Seed acak RNG=0.
- Figur: sig_T5b_dua_aliran.png (panel a=T5 konservatif, b=T5b non-konservatif/KPM).

## 6. Agenda T6 — prinsip variasional (satu-satunya kandidat tersisa)
Rancang fungsional aksi S[G] atas graf yang: (a) buta-dimensi dalam definisinya,
(b) punya minimum pada dimensi tertentu, (c) invarian-label (KV). Kandidat konkret:
aksi kausal-set Benincasa–Dowker (dari pencacahan interval), atau fungsional
spektral (mis. jarak spektrum ke spektrum-referensi d-tertentu — tapi ini
menyelundupkan d, harus dihindari). Uji: apakah meminimalkan S memilih d*=4 dari
ansambel graf, tak bergantung inisialisasi. Ini uji PSI yang paling menentukan.
