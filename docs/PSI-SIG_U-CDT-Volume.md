# U-CDT-Volume — Dimensi-spektral CDT-4D di volume-besar + kalibrasi isotropik

**Kerangka PSI/SIG · Metodologi CAEM · Uji-penentu kenaikan #1 (Ruang-waktu 4D) ke level-3**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Hipotesis dan latar

U-CDT-4D menunjukkan foliasi-kausal menyembuhkan crumpling (stabilitas-volume), tetapi `d_haus` tersangkut di ~1,3 karena **hub-floor R3k** — bukan estimator dimensi yang tepat. Hipotesis U-CDT-Volume: pakai **dimensi-spektral** (heat-trace, tahan-hub, observabel AJL sejati) di **volume-besar** → apakah $d_s\to4$?

Metodologi berubah di tengah-jalan karena data menuntutnya (CAEM): estimator dimensi-spektral ternyata **bias-ukuran-hingga**, dan tangga-volume awal **anisotropik**. Uji-penentu yang benar memerlukan (a) estimator terkalibrasi pada geometri-4D yang diketahui, dan (b) tangga yang isotropik. Dokumen ini memuat ketiga tahap dengan jujur.

---

## 1. Tahap 1 — CDT-4D T-tetap: UV kokoh, IR menembus 4

Mesin cepat (`pachner_mc_cdt4_fast`, penyegaran-kandidat berkelompok, **17× lebih cepat**) memungkinkan tangga $n_v{=}360\to4040$ ($N_4$ sampai 48k), ~25 flip/pentachoron, $T{=}8$ tetap.

| $n_v$ | 360 | 840 | 1640 | 2840 | 4040 |
|---|:---:|:---:|:---:|:---:|:---:|
| $d_s$ **UV** (jarak-pendek) | 1,92 | 1,95 | 1,95 | 1,95 | 1,96 |
| $d_s$ **IR-mid** (jarak-jauh) | 3,19 | 4,51 | 5,01 | 5,37 | 5,54 |

- **UV $\approx2$, kebal-volume** — **sidik-jari AJL sejati** (dimensi-spektral jarak-pendek $\to2$ di gravitasi-kuantum). Bahwa ia invarian-volume = tanda sifat-fisis, bukan artefak.
- **IR menembus 4** (naik ke 5,5) — bukan konvergensi. **Diagnosis:** $T{=}8$ tetap sementara volume-ruang tumbuh → geometri **anisotropik "panekuk"** (ruang lebar, waktu pendek); difusi jarak-jauh melebih-hitung dimensi.

---

## 2. Tahap 2 — Kalibrasi estimator pada geometri-4D yang diketahui

Sebelum menyalahkan CDT, saya uji estimator pada **torus-4 Kuhn** — triangulasi Freudenthal–Kuhn atas $\mathbb{Z}^4$: **regular berderajat-30 (tanpa hub), isotropik-manifes, spektrum $L_{\rm sym}$ analitik** (tanpa diagonalisasi → volume tak-terbatas). Ini geometri $d{=}4$ **sejati** dan terkontrol.

**Temuan kunci:** heat-trace **juga over-read di torus** (plateau 4,7 pada $N$ kecil, puncak 6). Jadi sebagian "overshoot" CDT adalah **bias-estimator**, bukan fisika. Namun bias itu **mengecil dengan volume** — dan itu bisa diukur.

---

## 3. Tahap 3 — Tangga isotropik: SIG-4D konvergen ke $d_s=4$

Torus-4 Kuhn, pembaca **plateau-terdatar** (jendela ter-flat $|d\,d_s/d\ln t|$), tangga $N{=}1296\to160{.}000$:

| $N$ | 1.296 | 4.096 | 20.736 | 65.536 | **160.000** |
|---|:---:|:---:|:---:|:---:|:---:|
| $d_s$ plateau | 5,78 | 5,73 | 4,28 | 4,17 | **4,12** |

**Konvergensi monoton ke 4 dari-atas** — persis pola galat-ukuran-hingga yang benar. Ini **positif-kuat**: **SIG yang dibangun isotropik di 4D membaca $d_s\to4$.** Ekstrapolasi $N^{-1/4}\to0$ menunjuk tepat ke 4.

---

## 4. Vonis CAEM

**Cabang: POSITIF (bersyarat-isotropi) + satu diagnosis-metodologis tegas.**

**Hierarki kepercayaan:**
- **$d_s\to4$ untuk SIG-4D isotropik = diturunkan** (torus-4 Kuhn analitik, konvergensi monoton 5,8→4,12 di $N{=}160$k, tanpa hub, terkalibrasi).
- **UV $d_s\approx2$ kebal-volume di CDT-4D = diturunkan** (5 volume, sidik-jari AJL).
- **overshoot-IR CDT T-tetap = anisotropi + bias-estimator = diturunkan** (torus membuktikan estimator over-read menyusut-dg-volume; CDT $T$-tetap tak-isotropik).

**Batas jujur:**
- Konvergensi-4 ditunjukkan pada **torus Kuhn** (template isotropik, statik), **bukan** pada ensembel-CDT-dinamik. CDT-4D dinamik masih perlu tangga **isotropik** ($T$ tumbuh bersama sisi-ruang) untuk membaca IR-nya bersih — itu mahal (biaya-MC $\propto N_4\cdot$flip) dan **belum** dijalankan di sini.
- Torus **datar** ($R{=}0$), bukan bola/ber-kurva — menguji dimensi, bukan dinamika-Einstein.

**Nilai uji:** memisahkan tiga hal yang sebelumnya tercampur — (1) dimensi-fisis (UV=2 kokoh; 4D-isotropik→4), (2) artefak-anisotropi (panekuk $T$-tetap), (3) bias-estimator (menyusut-volume). Tanpa kalibrasi-torus, overshoot-5,5 bisa disalah-baca sebagai kegagalan.

---

## 5. Dampak roadmap — syarat #1

**#1 (Ruang-waktu 4D): 2++ → tetap 2++ (diperkuat, penggaris-terkalibrasi baru).** Yang berubah: kini kita punya **bukti bahwa SIG-4D isotropik membaca $d_s{=}4$** (torus Kuhn) **dan** estimator-terkalibrasi untuk membacanya. Kenaikan-penuh ke level-3 kini bergantung pada **satu uji mahal-tapi-jelas**:

**Utang menuju level-3:**
- **U-CDT-isotropik-dinamik:** ensembel-CDT-4D dengan $T\propto n_v^{1/4}$ (kubik, bukan panekuk) + tekan hub-floor → apakah $d_s^{\rm IR}\to4$ pada ensembel **dinamik** (bukan hanya template torus)? Ini uji-penentu terakhir, komputasional.
- **U-Ruang-Emergen (sisa):** topologi-lembar dari dinamika.

Ringkas: **ruang-4D isotropik lahir dengan $d_s{=}4$ terbukti (template) + terkalibrasi**; yang tersisa adalah menyatukannya dengan **dinamika-berfoliasi** pada tangga isotropik.

---

*Terhitung: `pachner_mc_cdt4_fast` (penyegaran-kandidat berkelompok, 17× lebih cepat, tervalidasi reproduksi CV 0,187/0,100); tangga CDT-4D $n_v{=}360$–$4040$ ($T{=}8$, 25 flip/pent, 1,2 juta flip di puncak) → $d_s$ UV/IR-mid via `kpm_heat_trace`; kalibrasi + tangga isotropik torus-4 Kuhn `kuhn_eigs_analytic(4,L)` $L{=}6$–$20$ ($N$ sampai 160k) dengan pembaca plateau-terdatar. Operator $L_{\rm sym}$; dimensi-spektral $d_s(t)=-2\,d\ln K/d\ln t$. Handoff: `cdt4d_maxladder.json`, `kuhn_iso.json`. Figur: `tex/cdt_volume.png` (tahap-1), `tex/cdt_isotropic.png` (tahap-2/3).*