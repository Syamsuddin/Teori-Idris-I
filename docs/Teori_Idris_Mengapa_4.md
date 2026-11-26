# Teori Idris — "Mengapa 4?"
### Analisis mendalam lanskap + hipotesis kritikalitas-perpotongan (T7)

**Status:** analisis + hasil numerik pendukung (indikatif kuat) • **Prinsip:** falsifiabilitas di atas keindahan
**Rujukan:** Teori_Idris_Status_v1, PSI-SIG_T6_seleksi_variasional
**Source teruji:** tifpy_kuhn, tifpy_spectral; return_probs / fit_exponent (in-line)

---

## 0. Pembingkaian ulang pertanyaan

Pertanyaan "mengapa 4?" punya tiga tingkat ketajaman yang harus dipisahkan:

- **(a) antropik/lemah:** 4 kebetulan cocok untuk pengamat. Tak falsifiabel — kita tolak.
- **(b) konsistensi:** 4 satu-satunya dimensi yang konsisten dengan sekumpulan syarat fisika. Falsifiabel bila syaratnya diturunkan, bukan dipilih.
- **(c) dinamis/kuat (target PSI):** ada mekanisme yang **memaksa** d\*=4 muncul dari benih tak-berdimensi.

T6 membunuh satu jalur menuju (c): **tak ada fungsional spektral statis bebas-skala yang memilih 4** — karena varians spektral = 1/deg(d) monoton (teorema T6). Kesimpulan logis yang memandu seluruh dokumen ini:

> **Jika selektor ada, ia bukan tentang bentuk geometris statis — ia tentang PROPAGASI informasi di atas graf.** Untuk teori yang substratnya informasi, inilah tempat yang seharusnya kita periksa lebih dulu.

---

## 1. Lanskap: apa yang sudah dikatakan matematika & fisika tentang "4"

### 1.1 Teori graf & probabilitas — dimensi kritis 4 untuk perpotongan
Hasil klasik **Erdős–Taylor (1960):** jumlah perpotongan lintasan dua random walk
independen di ℤ^d hampir pasti **tak-hingga bila d ≤ 4**, dan **hingga bila d ≥ 5**.
Dimensi 4 adalah **dimensi kritis** (marjinal) untuk perpotongan/re-pertemuan lintasan;
di d=4 perpotongan masih tak-hingga tapi meluruh polilogaritmik (kasus batas). Ini
**bukan** properti geometris statik — ia properti **dinamika difusi** (propagasi
informasi) di atas kisi.

Relevansi untuk PSI: kalau "distingsi" berpropagasi seperti jalan-acak di graf, maka
d=4 adalah dimensi tertinggi di mana **dua sejarah informasi masih pasti bertemu
kembali tak-hingga kali**. Di d≥5 sejarah "kehilangan kontak" — hanya berpotongan
hingga kali. Ini kandidat prinsip seleksi yang buta-dimensi *dan* dinamis.

### 1.2 Gravitasi kuantum — 4D sebagai fase, bukan input
**Causal Dynamical Triangulations (CDT):** dimensi spektral alam yang muncul
**4 pada skala besar, ~2 pada skala Planck** (reduksi dimensional dinamis). 4D di CDT
muncul sebagai **fase** di antara fase "crumpled" (Hausdorff sangat tinggi) dan
"branched polymer" (2D) — distabilkan oleh **arah waktu kausal tetap**. Pelajaran keras
untuk PSI: CDT **tidak menurunkan 4** — ia memulai dari 4-simpleks dan mengukur bahwa 4
bertahan. Persis situasi T4 kita (pengawetan). Yang **dinamis** di CDT adalah pemilihan
**fase**, dikendalikan kausalitas — bukan bilangan dimensi dari ketiadaan.

### 1.3 Asymptotic Safety / Renormalisasi
Program gravitasi asymptotic-safety: 4D istimewa karena terkait titik-tetap UV
nontrivial; dimensi spektral mengalir dari 2 (UV) ke 4 (IR). Lagi-lagi: 4 muncul dari
**aliran skala** (dinamika), bukan dari fungsional statik.

### 1.4 Argumen fisika klasik untuk 4 (konteks, bukan bukti)
- **Stabilitas orbit (Ehrenfest):** hukum gaya 1/r^{d-1} → orbit terikat stabil hanya
  d≤3 ruang (3+1). Argumen konsistensi (b), bukan seleksi.
- **Perambatan gelombang tajam (Huygens):** sinyal gelombang tak-terdistorsi hanya di
  dimensi ruang ganjil tertentu (3+1 istimewa). Konsistensi (b).
- **Elektromagnetisme & konformalitas:** aksi Maxwell konformal-invarian persis di 4D.
  Konsistensi (b).

**Sintesis lanskap:** hampir setiap kemunculan "4" yang **dinamis** (bukan sekadar
konsistensi) datang dari **propagasi/difusi/aliran**, bukan dari fungsional geometris
statik. Ini menguatkan pembingkaian §0: seleksi PSI, bila ada, bersifat dinamis.

---

## 2. Hipotesis out-of-the-box (H5): kritikalitas-perpotongan

> **H5.** Substrat informasi menyeleksi dimensi lewat **marjinalitas re-pertemuan
> sejarah**. Definisikan fungsional dinamis
> $$ \mathcal{I}(d) = \sum_{m\ge1} (m{+}1)\,p_m(d), \qquad p_m = \text{peluang-kembali walk pada langkah } m. $$
> $\mathcal{I}$ **divergen** (sejarah bertemu tak-hingga kali) untuk d ≤ 4 dan
> **konvergen** (sejarah berpisah) untuk d ≥ 5. Dimensi terpilih d\* = **dimensi
> kritis** — nilai terbesar di mana informasi masih "koheren" (sejarah pasti
> re-bertemu). Itulah d\*=4.

**Mengapa ini berbeda dari T6 dan lolos teorema-monoton T6:** T6 memakai fungsi
**spektrum statik** (momen λ). H5 memakai **jumlah tak-hingga atas dinamika difusi** —
p_m = ⟨(1−λ/2)^m⟩ mengandung seluruh riwayat walk, bukan momen tunggal. Konvergensi
jumlah itu **bukan** fungsi monoton mulus dari d — ia punya **transisi tajam** (divergen
↔ konvergen) di dimensi kritis. Justru bentuk non-monoton-berambang inilah yang
diperlukan untuk seleksi, dan yang mustahil bagi kelas T6.

**Mengapa ini "buta-dimensi" (sah sebagai selektor):** rumus 𝓘 identik untuk semua d —
tak ada d yang disisipkan. Yang berbeda hanya keluarannya (divergen/konvergen), dan itu
justru properti yang kita ukur.

---

## 3. Uji numerik (T7)

**Metode.** Peluang-kembali walk-malas dari spektrum L_sym: p_m = ⟨(1−λ_i/2)^m⟩ atas
tangga torus-Kuhn d=2…6 (spektrum eksak, N≈10⁶; sama seperti T6). Jendela difusif
m ≲ 0.25·L² untuk menghindari efek pembungkusan torus. Eksponen:
- return: p_m ~ m^{−α}, teori α = d/2 (validasi probe);
- increment perpotongan: g_m = (m+1)p_m ~ m^{β}, teori β = 1−d/2;
- ambang divergensi jumlah 𝓘: **β = −1** (Σ m^{β} divergen ⇔ β ≥ −1).

**Hasil.**

| d | α (return) | 2α ≈ d | β (perpotongan) | 1−d/2 | Σ 𝓘 divergen? |
|---|---|---|---|---|---|
| 2 | 1.003 | 2.006 | −0.01 | 0.0 | ya |
| 3 | 1.503 | 3.006 | −0.51 | −0.5 | ya |
| **4** | **1.969** | **3.939** | **−0.98** | **−1.0** | **ya (marjinal)** |
| 5 | 2.724 | 5.447 | −1.765 | −1.5 | tidak |
| 6 | 3.706 | 7.413 | −2.77 | −2.0 | tidak |

- Probe tervalidasi: 2α memulihkan d (2.01/3.01/3.94/…); sedikit undershoot di d≥5
  karena jendela difusif sempit pada torus kecil (pola bias UV yang sama, terdokumentasi
  T4/T5).
- **Perpindahan ambang β=−1 terjadi di d\* = 4.03** (interpolasi linear β vs d).
- **d=4 adalah kasus marjinal persis** (β=−0.98 ≈ −1): parameter-order kumulatif
  self-intersection S(n) tumbuh dengan slope-log **0.908 (d=2) → 0.150 (d=4) → 0.009
  (d=6)** — divergen kuat di bawah 4, praktis datar (logaritmik/marjinal) di 4, jenuh di
  atas. Tanda-tangan dimensi kritis.

**Verdict H5:** ✅ **didukung (indikatif kuat).** Fungsional dinamis buta-dimensi 𝓘(d)
punya **transisi tajam** tepat di d\*≈4 — persis yang tak bisa dilakukan kelas
fungsional statik T6. Ini kandidat mekanisme seleksi pertama yang lolos.

---

## 4. Kritik-diri jujur (mengapa ini belum definitif)

1. **Torus Kuhn adalah kisi tetap, bukan graf yang tumbuh.** T7 menunjukkan bahwa
   **kriteria** kritikalitas-perpotongan memilih 4 pada keluarga kisi. Ia **belum**
   menunjukkan bahwa suatu **aturan tumbuh deterministik** yang *memaksimalkan koherensi*
   (mis. "tambah edge agar sejarah tetap re-bertemu") akan **mengalir** ke d=4 dari benih
   tak-berdimensi. Itu langkah (c) penuh — belum dikerjakan.
2. **Erdős–Taylor adalah teorema untuk ℤ^d.** Bahwa torus Kuhn mematuhi eksponen yang
   sama sudah kita verifikasi numerik (β=1−d/2), tapi generalisasi ke graf **generik
   non-kisi** perlu diuji (apakah β=1−d_s/2 memakai dimensi spektral, bukan topologis).
3. **Marjinalitas di d=4 elegan tapi ambigu-arah.** "Dimensi tertinggi dengan koherensi"
   memilih 4 sebagai batas-atas; perlu argumen tambahan mengapa dinamika akan
   *memaksimalkan* d hingga batas itu, alih-alih berhenti di d=2 atau 3 (yang juga
   divergen). Kandidat argumen: kompetisi antara koherensi (mendorong d naik hingga 4)
   dan biaya konektivitas/aksi (mendorong d turun) — titik-tetap di batas.
4. **Jendela difusif sempit di d≥5** (torus kecil) membuat eksponen absolut d≥5
   under-estimate; tapi verdict bersandar pada **letak perpindahan ambang**, yang kokoh
   (d=4 jelas di sisi divergen, d=5 jelas di sisi konvergen).

---

## 5. Jalur menuju bukti definitif (agenda T8)

H5 mengubah pertanyaan dari "fungsional statik apa?" (mati di T6) menjadi "aturan tumbuh
apa yang memaksimalkan koherensi difusif?" — pertanyaan yang **hidup**:

1. **Aturan tumbuh koherensi-maksimal.** Definisikan aturan deterministik: pada tiap
   langkah, tambah/atur edge untuk **menjaga 𝓘 tepat di ambang divergensi** (kritikalitas
   self-organized). Uji: apakah d_s mengalir → 4 dari benih 1D/2D/acak? Ini uji seleksi
   sejati (mengatasi keterbatasan §4.1) dan menyambung langsung ke pilar dinamika P3.
2. **Kompetisi koherensi vs biaya (argumen batas-atas).** Fungsional
   S[G] = (biaya konektivitas) − μ·(koherensi difusif); cari apakah minimum jatuh di
   d=4 sebagai keseimbangan. Ini menjawab §4.3.
3. **Uji pada graf generik.** Ulangi eksponen perpotongan pada ansambel graf non-kisi
   (RGG, graf tumbuh) untuk memverifikasi β = 1 − d_s/2 memakai dimensi **spektral**.
4. **Sambungan kausal (arah waktu).** Erdős–Taylor untuk walk takberarah; versi berarah
   (P3, orde tumbuh) akan menyatukan kritikalitas-perpotongan dengan kausalitas emergen
   dan beban Lorentzian — mungkin di sinilah "keempat = waktu" akhirnya masuk.

---

## 6. Sintesis: jawaban terbaik saat ini untuk "mengapa 4?"

Berdasarkan lanskap + T6 + T7, hipotesis terkuat Teori Idris untuk "mengapa 4":

> **4 bukan dipilih oleh bentuk, melainkan oleh dinamika informasi.** Ia adalah
> **dimensi kritis di mana sejarah-sejarah informasi (jalan-acak distingsi) masih pasti
> bertemu kembali tak-hingga kali** — batas tertinggi koherensi difusif. Di d≥5, sejarah
> berpisah selamanya (informasi "kehilangan kontak"); di d≤4 mereka terus re-bertemu.
> Sebuah substrat yang dinamikanya menjaga koherensi maksimal akan menetap di batas itu:
> **d\*=4.**

Ini konsisten dengan tiga fakta lanskap independen: dimensi kritis Erdős–Taylor (=4),
kemunculan 4 di gravitasi kuantum lewat dinamika/aliran (bukan fungsional statik), dan
teorema-mati T6 (statik tak bisa memilih). **Falsifikasi:** bila aturan tumbuh
koherensi-maksimal (T8, §5.1) **tidak** mengalir ke d=4 dari benih tak-berdimensi —
atau mengalir ke nilai lain — H5 gugur, dan dengan itu jalur dinamis terakhir yang kita
punya untuk klaim kuat PSI.

---

## 6b. Apakah JENIS graf berpengaruh? (T7b — uji lintas-keluarga)

Pertanyaan kritis: apakah kritikalitas-4 properti universal, atau artefak kisi torus?
Uji: enam keluarga graf pada **N=30.000, ⟨deg⟩≈14 tercocokkan**, probe peluang-kembali
via Hutchinson (Tr M^m tanpa eigendekomposisi, M operator walk-malas jarang).

| keluarga | d_spec = 2α | β | sejarah re-bertemu? | R²(hukum-pangkat) |
|---|---|---|---|---|
| RGG d=2 (geometrik acak) | 1.77 | +0.06 | ya | 1.000 |
| RGG d=3 | 2.73 | −0.42 | ya | 0.999 |
| **RGG d=4** | **3.70** | **−0.90** | **ya (marjinal)** | **1.000** |
| small-world (WS) | 3.14 | −0.62 | ya | 0.986 |
| Erdős–Rényi | (6.07)* | −2.08 | **tidak** | 0.719 |
| ekspander (regular) | (6.08)* | −2.09 | **tidak** | 0.720 |

\* nilai d_spec untuk ER/ekspander **tak bermakna**: R²≈0.72 menunjukkan **tak ada
penskalaan hukum-pangkat** — peluang-kembali jatuh cepat ke lantai 1/N (celah spektral),
bukan meluruh sebagai m^{−d/2}. Dimensi spektral **tak-terdefinisi** untuk graf ini.

### Temuan (jawaban langsung atas pertanyaan)
**Jenis graf sangat menentukan — dan itu memperkuat H5, bukan melemahkannya:**

1. **Kritikalitas-4 BUKAN artefak kisi.** RGG (graf geometrik acak, non-kisi, tak-teratur)
   mereproduksi persis pola torus: dimensi spektral pulih terurut, dan **RGG d=4 duduk di
   ambang re-pertemuan (β=−0.90)** — cocok dengan torus Kuhn (β=−0.98, T7). Kritikalitas
   bersifat **universal atas graf mirip-manifold**, bergantung pada dimensi spektral, bukan
   pada keteraturan kisi. Ini menjawab keberatan §4.2 (β = 1 − d_s/2 memakai dimensi
   spektral).
2. **Ekspander & graf acak GAGAL punya dimensi sama sekali.** Celah spektralnya besar →
   peluang-kembali runtuh → tak ada penskalaan hukum-pangkat (R²=0.72) → sejarah informasi
   **tak pernah re-bertemu** (β≈−2.1, jauh di sisi konvergen). Graf ini **tak bisa** menjadi
   ruang emergen — mereka "semua-titik-dekat-semua", tanpa lokalitas.
3. **Small-world — kasus batas ambigu, bukan manifold bersih.** β=−0.62 (formal masih di
   sisi re-bertemu), tapi **diagnostik fit-tail memberi model exp/gap sedikit lebih baik
   dari hukum-pangkat (R² 0.997 vs 0.986)** — sama ambigunya seperti ER/ekspander. Jadi
   klasifikasi "dimensi bersih d_s≈3.1" untuk WS **tidak** boleh diperlakukan sebagai
   manifold sejati; rewiring 10% sudah mulai menyuntik karakter celah-spektral. Konsisten
   dengan diagnosis T3 (pintasan → menuju ekspander → dimensi runtuh): WS duduk di
   **transisi** manifold→ekspander, bukan di kutub manifold.

### Konsekuensi untuk teori — dua-tahap seleksi
T7b menyatukan T3 dengan H5 menjadi gambaran seleksi **dua-tahap** yang koheren:

> **Tahap 1 (kelayakan-ruang, dari T3):** hanya graf **mirip-manifold** — lokalitas tinggi,
> klastering rendah, tanpa pintasan jarak-jauh — yang punya dimensi spektral hingga sama
> sekali. Ekspander/acak tersingkir di sini: mereka bukan "ruang".
> **Tahap 2 (seleksi-dimensi, dari H5/T7):** di antara graf mirip-manifold, kritikalitas
> re-pertemuan menandai **d\*=4** sebagai batas atas koherensi difusif.

Jadi "mengapa 4" bukan satu mekanisme melainkan **dua saringan bertingkat**: pertama alam
harus manifold (kalau tidak, tak ada ruang), lalu di antara manifold, 4 adalah dimensi
kritis. Kedua saringan sudah punya dukungan numerik.

### Batas T7b (jujur)
- Jendela walk (m≤60) pada N=30k belum cukup panjang untuk memisahkan "eksponensial murni"
  dari "pendekatan ke lantai 1/N" pada ER/ekspander — karena itu saya klaim **"tak ada
  hukum-pangkat" (R²=0.72)**, bukan "eksponensial" secara spesifik. Poinnya kokoh: dimensi
  tak-terdefinisi.
- **Small-world juga ambigu di jendela ini:** fit exp/gap-nya (R²=0.997) sedikit ungguli
  hukum-pangkat (0.986), jadi d_s≈3.1 untuk WS harus dibaca sebagai **indikatif transisi**,
  bukan dimensi manifold yang mapan. Caveat yang sama seperti ER/ekspander berlaku.
  Hanya ketiga RGG yang punya hukum-pangkat benar-benar bersih (R²≈1.000).
- RGG d=4 d_spec=3.70 (bukan 4.0) karena N=30k relatif kecil untuk 4D + estimator eksponen
  jendela-terbatas — bias UV yang sama seperti T4/T7 pada ukuran kecil; yang kokoh adalah
  **letak β relatif terhadap ambang**, dan RGG d=4 jelas marjinal.

---

## 7. Reproduksibilitas
- Peluang-kembali (torus): `return_probs(eigs, M)` (in-line §3) dari spektrum Kuhn eksak.
- Peluang-kembali (graf umum): `return_prob_hutch(A, M, n_probe)` — Tr M^m via Hutchinson,
  M = ½(I + D^{−1/2}AD^{−1/2}); `rgg_torus(N,d,avg_deg)` untuk RGG; ER/WS/regular via networkx.
- Eksponen: `fit_exponent`/`fit_slope`; ambang β=−1 via interpolasi linear.
- Data: sig_T7_intersection.csv (torus), sig_T7b_graph_families.csv (enam keluarga).
- Figur: sig_T7_intersection_criticality.png (torus d=2…6);
  sig_T7b_graph_families.png (a: p_m per keluarga; b: β vs keluarga, ambang re-pertemuan).
