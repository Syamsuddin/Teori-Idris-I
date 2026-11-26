# U-Extended — Fase-4D terentang dari foliasi kausal

**Kerangka PSI/SIG · Metodologi CAEM · Penghalang tunggal tiga-pintu**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Pertanyaan

Tiga kegagalan berturut — U-R5+ (korelator posisi-ruang mati), Materi-3+1D (cacat lemah tak-ikat), U-R5++ (spin-2 tak-merambat) — semua berakar pada **satu penghalang**: blok-4 hub-flow **terlipat** (crumpled), diameter jenuh $\sim5$–$6$, tanpa rentang inframerah. Pertanyaan: **bisakah kita membangun geometri-4D yang benar-benar terentang** (diameter $\sim N^{1/4}$), dan apakah itu membuka tiga pintu sekaligus?

---

## 1. Diagnosis: dari mana crumpling berasal?

Isolasi-variabel (BFS diameter, tanpa eigh):

| Sumber | diameter vs $N$ | Vonis |
|---|---|---|
| Blok grown mentah (pra-flow) | 4→5→5 ($N$ 400–1500) | **sudah crumpled** |
| + hub-flow | 5→6→6 | crumpling bukan dari flow |
| **Eksponen** | $N^{0{,}13}$ | jenuh (extended ⟹ $N^{0{,}25}$) |

**Crumpling ada di pertumbuhan-4D itu sendiri, bukan hub-flow.** Ini **cocok dengan literatur** (Ambjørn–Loll): triangulasi dinamis **Euclidean** murni (EDT) di 4D **tidak punya fase terentang** — hanya crumpled ↔ branched-polymer, transisi orde-1. Menyetel $\kappa_2$ (EDT murni) **tak akan** menghasilkan extension. Pun bibit-kombinatorik-P2-murni terhalang obstruksi topologis (R3h: Euler-3D tak memaku deg-rata → hub tumbuh tak-batas).

**Kontras penting:** generator **3D** kita **terentang** — `poisson_ball3` diameter 8→11, $d_{\rm haus}\to2{,}55$; `intrinsic_ball_3d` $d_{\rm haus}\to3{,}32$. Obstruksi khusus pertumbuhan-4D kombinatorik.

---

## 2. Resolusi: foliasi kausal (yang EDT tak punya, kita punya)

Fase de Sitter terentang muncul di **CDT** (bukan EDT) justru karena CDT menambah **foliasi kausal** — lembar-ruang yang ditumpuk dalam waktu global. Kerangka Idris **sudah** memiliki bahan itu: waktu-emergen & kerucut-cahaya (R3b/c), panah-waktu (Driston). Maka konstruksi principled (bukan ad-hoc — memakai struktur yang sudah diturunkan):

$$\text{Geometri-4D} = \underbrace{T\ \text{lembar-ruang 3D terentang}}_{\text{spasial (poisson\_ball3 / }\mathbb Z^3)}\ \times\ \underbrace{\text{tautan-kausal antar-lembar berdekatan}}_{\text{timelike, arah-waktu emergen}}.$$

Tautan-waktu menghubungkan titik-bersesuaian di lembar $t$ dan $t{+}1$ (kausal, tak melompati lembar). Ini **realisasi diskret foliasi ADM** — persis mekanisme yang membuat CDT terentang.

---

## 3. Hasil — tiga pintu terbuka

### Pintu 1 — EXTENSION (diameter $N^{1/4}$)

| | eksponen diameter | vonis |
|---|---|---|
| Berfoliasi-kausal | $N^{0{,}240}$ (3 benih) | **terentang** ✓ (prediksi $N^{1/4}=0{,}25$) |
| Hub-flow (lama) | $N^{0{,}134}$ | jenuh |

Diameter tumbuh 11→22 saat $N$: 1200→24000. $d_{\rm haus}$ naik 2,5→3,35 menuju 4.

### Pintu 2 — INFRAMERAH terbuka (graviton merambat)

Cacah mode-rendah (N≈4800 berfoliasi vs N≈600 hub-flow):

| ambang | berfoliasi | hub-flow |
|---|---|---|
| $\lambda<0{,}05$ | 5 | 0 |
| $\lambda<0{,}10$ | **12** | 1 |
| $\lambda_{\min}$ | **0,0097** | 0,0572 |

**IR terbuka ~12×.** Inilah rezim yang absen di U-R5+/U-R5++ — tempat graviton merambat dan mode-tensor bisa hidup.

### Pintu 3 — KORELATOR posisi-ruang HIDUP

$C(r)/C(1)$ kurvatur vs jarak-graf:
- **Berfoliasi:** $1\to0{,}39\to0{,}22\to0{,}10\to0{,}01\to-0{,}05$ — **peluruhan medan mulus, 6 kulit teratasi.**
- **Hub-flow:** $1\to-0{,}49\to-0{,}64\to-0{,}36\to+0{,}65$ — **osilasi small-world liar** (tak ada struktur metrik).

Korelator posisi-ruang yang **mati** di U-R5+ kini **hidup**.

---

## 4. Vonis CAEM

**Cabang: POSITIF-KUAT (konstruksi).** Foliasi kausal — dibangun dari struktur waktu-emergen yang **sudah diturunkan** (bukan ad-hoc) — melahirkan fase-4D terentang di mana EDT murni gagal. Tiga pintu terbuka serempak:
1. extension $N^{0{,}24}\approx N^{1/4}$,
2. IR terbuka 12× ($\lambda_{\min}$ 0,057→0,0097),
3. korelator posisi-ruang mulus (6 kulit).

**Hierarki kepercayaan:** extension (diameter/IR/korelator) = **numerik-kuat** (multi-benih, BFS+eigenvalue, robust). Sejajar-CDT (foliasi⟹extension) = **fisis-mapan** (mereproduksi mekanisme yang diketahui). Nilai $d_s\approx4{,}8$ = **tak-dapat-dipercaya** (estimator heat-trace patah pada spektrum-hampir-reguler; pun $\mathbb Z^4$ murni salah-baca 0,90) — dimensi dibaca dari $d_{\rm haus}\to4$, bukan $d_s$.

**Batas jujur (tak dibungkus):**
- **Foliasi = konstruksi, belum EMERGEN.** Lembar-waktu dimasukkan tangan (dari struktur R3b/c), belum tumbuh spontan dari MC $e^{-S}$. Ini **melunakkan** "born-digital" — tautan-waktu di-template, walau bahan-kausalnya diturunkan. Utang: MC $e^{-S}$ berfase-extended spontan.
- **$d_s$ tak-terukur bersih** pada kisi-reguler; butuh estimator KPM/stokastik untuk konfirmasi 4D via $d_s$ (bukan hanya $d_{\rm haus}$).
- **Belum diulang** spin-2 (U-R5++) & materi pada geometri baru ini — itu langkah berikut (pintu-pintu terbuka, belum dilewati).

---

## 5. Dampak roadmap

**Penghalang tunggal PECAH — secara konstruktif.** Ini bukan menutup #4 ke "mapan" langsung; ini **menyediakan panggung** tempat tiga uji yang gagal bisa diulang dengan IR yang sehat:
- **U-R5++b:** ulangi pemisahan spin-2 pada geometri berfoliasi → apakah kelebihan-spin-2 kini **naik** dengan $N$ & terpusat-IR?
- **U-R5+cont:** graviton propagator posisi-ruang $G(r)\sim1/r^2$ (kini korelator hidup).
- **U-Materi-ext:** cacat pada geometri terentang → apakah cacat-lemah kini mengikat (ambang berubah dengan IR sehat)?

**Utang fundamental baru — U-Foliasi-Emergen:** turunkan foliasi kausal sebagai **hasil** dinamika $e^{-S}$ (à la CDT), bukan template. Ini mengembalikan "born-digital" penuh.

---

*Terhitung: diagnostik diameter/$d_{\rm haus}$ (BFS ball-growth) blok hub-flow vs $\mathbb Z^4$ vs generator-3D; isolasi crumpling raw-vs-flow; konstruksi `foliated_4d` (lembar poisson_ball3/$\mathbb Z^3$ × tautan-kausal); penskalaan diameter multi-benih; spektrum $L_{\rm sym}$ (IR mode-count); korelator $C(r)$ kurvatur-vs-jarak. Operator baku $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$. Referensi: Ambjørn–Loll (EDT tanpa fase extended; CDT foliasi kausal). Handoff: `extended_fig.json`, `fol_w.npy`, `cru_w.npy`. Figur: `tex/extended_geometry.png`.*