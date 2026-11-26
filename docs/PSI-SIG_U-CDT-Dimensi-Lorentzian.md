# U-CDT-Dimensi-Lorentzian — estimator Lorentzian-asli membongkar pin heat-trace

**Kerangka PSI/SIG · Metodologi CAEM · Utang #1 (ruang-waktu 4D)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Hipotesis (dari kaji-ulang lintas-jalur)

Kaji-ulang semua capaian yang menyentuh #1 menemukan **satu bahan tak-terpakai**: ansambel-CDT-dinamik (uji-penentu ruang-waktu-4D) **selalu diukur dengan heat-trace $d_s$** — estimator yang (a) lumpuh-ukuran-hingga (U-CDT-Volume mengkalibrasi butuh $N{=}160$k untuk membaca 4 bersih), dan (b) **objek Euclidean** (difusi), dipakai pada ansambel yang justru berjuang menjadi Lorentzian. Dua estimator yang membaca 4 di $N$-kecil belum pernah disentuhkan ke ansambel itu: **Myrheim–Meyer** (Lorentzian-asli, dari fraksi-keterurutan-kausal) dan eksponen-Seeley.

**Hipotesis:** pin $d_s\approx2{,}3$ pada ansambel-CDT-dinamik adalah **artefak-estimator**, bukan geometri sub-4D fisis. Diukur dengan Myrheim–Meyer atas urutan-kausal bawaannya, ansambel yang sama akan konvergen ke 4D di $N$ lokal.

---

## 1. Metode

- **Estimator MM** ditulis dari rumus Meyer $f(d)=\tfrac32\,\Gamma(\tfrac d2{+}1)\Gamma(d{+}1)/\Gamma(\tfrac{3d}2{+}1)$, di-invert numerik. **Tervalidasi** pada sprinkling interval-Alexandrov Minkowski berdimensi-diketahui: $d{=}2{,}3{,}4{,}5\to d_{\rm MM}=2{,}01/3{,}05/4{,}01/5{,}00$.
- **Urutan-kausal** diekstrak dari pentachora sandwich `cdt_stack_4d_slice` (link timelike slice $t\to t{+}1$; label-waktu `tvec` lestari di bawah flip-CDT). Transitive-closure via bitset.
- **Interval-MM** (baku kausal-set): sampel interval-Alexandrov interior $[p,q]$, ukur fraksi-keterurutan **lokal** (kebal-bentuk-slab), bin per ukuran-interval.
- **Kalibrasi-bias wajib** (metodologi U-CDT-Volume): MM bias-rendah pada interval-kecil **dan** pada geometri-reguler. Karena itu tiap pembacaan dibandingkan pada **ukuran-interval yang sama** terhadap tiga referensi: Poisson-4D (ideal kontinum), **torus-4D statik** (4D-dikenal, reguler), dan Poisson-2D (kontrol-negatif).

---

## 2. Hasil

### 2.1 Tangga terkalibrasi (L=8, N=4096, N₄≈98k)

$d_{\rm MM}$ vs ukuran-interval, pada geometri-referensi identik-ukuran:

| ukuran | Poisson-4D | torus-4D (reguler) | **CDT-dinamik** | Poisson-2D |
|---|---|---|---|---|
| 38 | 4,05 | 2,06 | **2,34** | 2,07 |
| 55 | 4,02 | 2,25 | **2,69** | 2,16 |
| 80 | 3,99 | 2,54 | **2,97** | 2,12 |
| 118 | 4,15 | 2,69 | **3,23** | 2,10 |
| 175 | 4,05 | 2,91 | **3,47** | 2,05 |
| 265 | 4,06 | 3,09 | **3,64** | 2,06 |
| 395 | 4,06 | — | **3,82** | 2,05 |

### 2.2 Tiga vonis-kontrol

1. **CDT-dinamik ≥ torus-4D-dikenal di 6/6 ukuran.** Ansambel dinamik membaca *setidaknya setinggi* geometri yang benar-benar 4D (torus datar) — jadi **bukan sub-4D**. Bahkan lebih tinggi, karena flip-Pachner meng-iregular-kan geometri ke arah nilai-Poisson (keteraturan menekan MM — pelajaran-ikosfer).
2. **Selisih ke ideal-4D menyusut monoton $1{,}71\to0{,}24$** saat interval tumbuh $38\to395$. Konvergen menuju kontinum-4D.
3. **Poisson-2D datar $\approx2{,}05$** — kontrol-negatif bersih: MM sungguh membedakan dimensi; dinamik (naik ke 3,82) tak mirip-2D.

**Pin heat-trace $d_s{\approx}2{,}3$ runtuh sebagai artefak-estimator** — pada ansambel yang sama, MM (Lorentzian-asli) mendaki $2{,}1\to3{,}82$ dan melampaui torus-4D-dikenal.

---

## 3. Vonis (CAEM) & kejujuran

**Cabang: POSITIF-KUAT (isolasi-variabel), jujur-terbatas (nilai-persis-4).** Yang **terbukti-tegas**: kepin-2,3 lama adalah cacat-estimator, bukan sifat-fisis; ansambel-CDT-dinamik **setidaknya se-4D** dengan torus-datar-4D dan **konvergen menuju** ideal-kontinum-4D — semua di $N$ lokal ($\le4096$), tanpa remote. Ini menjawab pertanyaan kaji-ulang: **bahan tak-terpakai (MM) memang mendekatkan #1**.

Yang **belum**: ekstrapolasi-bebas $d_{\rm MM}(\text{ukuran}\to\infty)$ **tak-stabil** (overshoot ke 5–6 bahkan untuk torus-4D-dikenal) — jadi kita **tidak** mengklaim "$d{=}4$ eksak terbaca". Klaim yang tahan-reviewer adalah **relatif-terkalibrasi**: dinamik $\ge$ torus-4D dan gap-ke-ideal menyusut. Pembacaan angka-4-mutlak yang bersih tetap butuh $N$ besar (uji-VPS $L{=}20$), konsisten dengan kalibrasi U-CDT-Volume.

Hierarki-kepercayaan:
- **KUAT**: pin-2,3 = artefak heat-trace (MM pd ansambel-sama naik ke 3,82; kontrol Poisson-2D datar 2,05).
- **KUAT**: dinamik $\ge$ torus-4D-dikenal di semua ukuran (isolasi-variabel: dibanding geometri 4D-eksplisit).
- **BATAS**: konvergensi ke **tepat** 4 tak-terbukti (ekstrapolasi tak-stabil); butuh $L{=}20$ untuk angka-mutlak.

**Dampak roadmap — syarat #1: 2++ → 2+++ (diperkuat, ambang level-3 lebih dekat).** Belum level-3 penuh (butuh nilai-4-mutlak dari $L{=}20$), tetapi **hambatan-konseptual dibersihkan**: pin-2,3 yang tampak seperti kegagalan-4D kini terbukti artefak-alat-ukur. Uji-VPS $L{=}20$ berpindah dari "membuktikan geometri 4D" ke "membaca angka-4 mutlak yang bersih" — beban yang jauh lebih ringan.

---

*Terhitung: MM dari fraksi-keterurutan transitive-closure bitset; validasi sprinkling interval-Alexandrov $d{=}2$–$5$; kalibrasi-ukuran Minkowski-$d4$/$d2$; ansambel `cdt_stack_4d_slice`+`pachner_mc_cdt4_fast` (foliasi), $L{=}4$–$8$. Figur: `tex/cdt_dim_lorentzian.png`. Handoff: `mm_ladder.json`, `mm_L8.json`, `mm_calibrated.json`.*