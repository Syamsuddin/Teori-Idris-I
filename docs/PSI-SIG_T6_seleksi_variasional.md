# T6 — Uji Seleksi VARIASIONAL (H4): apakah sebuah aksi memilih d\*=4?
### Fungsional buta-dimensi atas tangga torus-Kuhn d=1…6 — hasil negatif + satu teorema turunan

**Status:** ❌ hasil negatif untuk kelas fungsional yang diuji — dengan **hukum analitik turunan** yang menjelaskan *mengapa* seleksi gagal
**Rujukan:** PSI-SIG_T5b_seleksi_lanjut §6 (agenda T6), PSI-SIG_Fondasi §7.3
**Source teruji:** tifpy_kuhn.py (`kuhn_eigs_analytic`), tifpy_spectral.py (`d_heat_robust`, `d_weyl`); `kuhn_eigs_chunked` (in-line §2), baterai fungsional (in-line §3)

---

## 1. Pertanyaan (H4 — jalur terakhir yang belum tersingkir)

T5 & T5b menutup seluruh kelas **aliran geometrik lokal** sebagai mekanisme seleksi:
aliran lokal mengubah geometri secara mulus dan tak bisa melompati penghalang
topologi antar-dimensi → ia **mengawetkan**, tidak **memilih**. Kesimpulan T5b:
seleksi (bila ada) harus **global/variasional**. T6 menguji itu.

> **H4 (seleksi variasional).** Terdapat fungsional aksi `S[G]` yang (a) **buta-dimensi**
> — dihitung dengan formula identik untuk semua d, tanpa menyisipkan d; (b) **intensif**
> — bebas dari ukuran N; (c) **bebas-skala** — dinormalisasi terhadap skala spektral
> sendiri, tanpa parameter di-tuning; sedemikian rupa sehingga `S(d)` punya **minimum
> interior di d\*=4**, universal terhadap N.

**Kriteria falsifikasi (ditetapkan sebelum menghitung):**
- **H4 didukung** bila ada `S` dengan minimum **interior** (bukan di ujung tangga) yang
  jatuh di **d=4** dan stabil terhadap N.
- **H4 gagal** bila setiap `S` yang sah **monoton** dalam d (argmin selalu di ujung
  d=1 atau d=6) — artinya tak ada dimensi istimewa yang dipilih.

## 2. Dua ketegangan teoretis yang dihadapi di depan (kejujuran falsifikasi)

Sebelum menghitung, dua kandidat "jelas" harus **didiskualifikasi** secara prinsip —
kalau tidak, kita akan menipu diri:

1. **Penghalang ruang-datar.** Torus Kuhn punya kurvatur skalar diskret R=0 (regular,
   translasi-invarian). Maka aksi tipe **Einstein–Hilbert** (∫R√g) ≡ 0 di seluruh
   tangga → tak memberi sinyal. Konsekuensi: fungsional apa pun harus menyeleksi lewat
   **bentuk spektrum**, bukan kurvatur. *(Ini bukan cacat torus; ini menegaskan bahwa
   seleksi-dimensi di ruang datar HARUS bersifat spektral.)*
2. **Benincasa–Dowker menyimpan d.** Aksi BD (disebut sebagai kandidat di T5/T5b)
   memakai koefisien lapisan yang **bergantung eksplisit pada d**. Maka BD adalah
   *estimator* dimensi berkedok aksi — memakainya = menyisipkan jawaban. Untuk uji
   seleksi **sejati**, BD dikeluarkan. Yang sah hanyalah fungsional yang buta-d.

## 3. Desain uji

**Tangga dimensi (kontrol kualitas dulu).** Torus Kuhn d=1…6, N≈10⁶ tercocokkan,
spektrum L_sym eksak via Fourier. Gerbang: baca d_s(heat); anak tangga hanya dipakai
bila |d_heat − d| < 0.5 (rezim andal — menghindari artefak UV torus kecil, persis
pelajaran T4).

| d | L | N | d_heat | gerbang |
|---|---|---|---|---|
| 1 | 10⁶ | 1,000,000 | 1.000 | ✅ |
| 2 | 1000 | 1,000,000 | 2.000 | ✅ |
| 3 | 100 | 1,000,000 | 3.005 | ✅ |
| 4 | 32 | 1,048,576 | 4.048 | ✅ |
| 5 | 16 | 1,048,576 | 5.219 | ✅ |
| 6 | 13 | 4,826,809 | 6.441 | ✅ |

**d=4 berada di interior tangga** — syarat perlu agar minimum-interior bisa terdeteksi
di kedua sisi.

**Baterai fungsional buta-dimensi & bebas-skala** (spektrum ternormalisasi
ē = ⟨λ⟩, λ̃ = λ/ē; skala tak-berdimensi t·ē=1):
- **moment_ratio** R₂ = ⟨λ²⟩/⟨λ⟩² — konsentrasi spektrum;
- **gap_ratio** λ₁/λ̄ — celah spektral relatif;
- **spectral_entropy** — entropi DOS ternormalisasi (dari p_i = e^{−tλ_i}/Z);
- **heat_content** Z/N pada t·λ̄=1;
- **inv_moment** ⟨λ̄/λ⟩ — mirip resistansi efektif.

**Kontrol positif (wajib).** Jarak-CDF spektral ke referensi d=4 (`spec_cdf_dist`) —
fungsional yang **sengaja menanam** minimum di 4. Bila pencari-minimum kita tak
mendeteksinya, seluruh uji tak sahih (pencari buta). Ini memisahkan "tak ada minimum"
dari "detektor gagal".

## 4. Hasil

### 4.1 Deteksi minimum-interior

| fungsional | argmin (d) | minimum interior? | monoton? |
|---|---|---|---|
| moment_ratio R₂ | 6 | tidak | **ya** |
| gap_ratio | 1 | tidak | **ya** |
| spectral_entropy | 1 | tidak | **ya** |
| heat_content | 6 | tidak | **ya** |
| inv_moment | 6 | tidak | **ya** |
| **KONTROL (dist ke d=4)** | **4** | **ya** | tidak |

**Semua lima fungsional buta-dimensi MONOTON dalam d** — argmin selalu di ujung tangga.
Kontrol positif memberi minimum interior tepat di d=4 → **detektor terbukti bekerja**;
kegagalan yang lima itu nyata, bukan artefak pencari.

### 4.2 Teorema turunan (temuan inti T6)

Varians spektrum ternormalisasi terukur:

| d | R₂ − 1 (terukur) | 1/[2(2^d−1)] | galat rel. |
|---|---|---|---|
| 1 | 0.499978 | 0.500000 | 4.5e-05 |
| 2 | 0.166665 | 0.166667 | 7.0e-06 |
| 3 | 0.071428 | 0.071429 | 1.5e-05 |
| 4 | 0.033332 | 0.033333 | 3.0e-05 |
| 5 | 0.016128 | 0.016129 | 6.0e-05 |
| 6 | 0.007936 | 0.007937 | 2.6e-05 |

$$\boxed{\ \frac{\langle\lambda^2\rangle}{\langle\lambda\rangle^2}-1 \;=\; \frac{1}{\deg}\;=\;\frac{1}{2(2^d-1)}\ }$$

terverifikasi hingga galat relatif <10⁻⁴. **Penurunan:** untuk graf Kuhn regular
L_sym = I − A/deg, sehingga ⟨λ⟩ = 1 (jejak A = 0) dan ⟨λ²⟩ = 1 + Tr(A²)/(N·deg²)
= 1 + 1/deg (karena Tr A² = N·deg). Maka varians spektral **murni fungsi deg(d)**,
turun monoton **tanpa titik-balik**. Karena semua fungsional spektral bebas-skala
lain (entropi, heat-content, gap) adalah transformasi monoton dari konsentrasi
spektrum yang sama, **seluruh kelas ini terkunci monoton** — tak satu pun bisa punya
minimum interior. Ini menjelaskan *mengapa* H4 gagal untuk kelas ini, bukan sekadar
melaporkan bahwa ia gagal.

## 5. Verdict

- **H4: ❌ GAGAL** untuk seluruh kelas fungsional spektral **buta-dimensi & bebas-skala**
  atas keluarga torus-Kuhn. Tak ada aksi yang memilih d\*=4; semuanya monoton.
- **Diperkuat oleh teorema, bukan cuma sampel:** kegagalan bersifat **struktural** —
  varians spektral = 1/deg(d) monoton, dan semua fungsional bebas-skala mewarisi
  monotonisitas itu. Menambah fungsional sejenis tak akan menolong.
- **Bukan kematian PSI.** Ini menyingkirkan satu kelas besar lagi (fungsional spektral
  bebas-skala pada satu keluarga graf datar), melanjutkan penyempitan T3/T5/T5b.

## 6. Apa yang tersisa (agenda pasca-T6)

Kegagalan T6 mempertajam bentuk mekanisme seleksi yang masih mungkin. Ia harus
**melanggar** setidaknya satu asumsi yang membuat kelas T6 monoton:

1. **Skala absolut, bukan bebas-skala.** Perkenalkan skala panjang fisik (cutoff UV /
   konstanta kopling) sehingga `S` bisa punya minimum pada d tertentu — tapi ini
   menambah parameter yang harus dibenarkan (bahaya fine-tuning; harus falsifiabel).
2. **Ansambel graf, bukan satu keluarga.** Minimalkan `S` atas **ruang graf generik**
   (bukan hanya torus-Kuhn datar) — dimensi lalu jadi *keluaran* optimisasi, bukan
   label tangga. Ini uji PSI paling jujur tapi paling mahal (butuh sampling graf +
   optimisasi diskret).
3. **Fungsional dinamis/kausal (berarah).** Tinggalkan graf takberarah; pakai orde
   pertumbuhan (pilar P3) untuk membentuk aksi kausal sejati — menyambung T6 ke agenda
   kausalitas emergen (T7+) dan ke beban Lorentzian.
4. **Dimensi sebagai pemecahan-simetri spontan.** Alih-alih minimum aksi statik,
   cari apakah d=4 muncul sebagai fase stabil dinamika tumbuh (mirip transisi fase) —
   menyatukan pertanyaan seleksi dengan pilar dinamika.

## 7. Reproduksibilitas

- Spektrum: `tifpy_kuhn.kuhn_eigs_analytic(n,L)`; versi hemat-memori
  `kuhn_eigs_chunked(n,L,chunk)` (in-line) untuk d tinggi (d=6 L=13, ~4.8M mode).
- Estimator gerbang: `tifpy_spectral.d_heat_robust`, `d_weyl`.
- Fungsional: `spectrum_features(eigs)` (in-line §3); kontrol `spec_cdf_dist`.
- Deteksi minimum: `interior_min(vals)` (in-line §4).
- Data: sig_T6_variational.csv. Figur: sig_T6_variational.png (a: hukum 1/deg;
  b: fungsional monoton; c: kontrol positif dengan minimum di 4).
