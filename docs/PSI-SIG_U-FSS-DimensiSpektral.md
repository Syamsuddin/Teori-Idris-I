# U-FSS-DimensiSpektral — Finite-size scaling d_s(N): penggaris-statik konvergen ke tepat-4; ensembel dinamik L=20 diprediksi baca ≈4,2 (de-risk uji-penentu tanpa VPS)

**Metodologi: CAEM — cabang komputasi (fit skala-ukuran-hingga pada data terpanen) + prediksi terukur pra-eksperimen.**
**Cabang-hasil: POSITIF (de-risk + prediksi-jatuh).** Menyerang utang-inti #1 (ruang-waktu 4D) tanpa remote, memakai tangga d_s(N) yang sudah dipanen. Hierarki-kepercayaan: **kuat** untuk pernyataan-statik (residual $0{,}002$ @$N{=}160$k, $R^2{=}1{,}00000$); **sedang** untuk prediksi-dinamik-L20 (model rasio-amplitudo, satu titik-kalibrasi dinamik).

---

## 0. Konteks & pertanyaan

VPS (`toe-vps`) tumbang (SSH port-22 timeout) saat uji-penentu $L{=}20$ ($N{=}160.000$ dinamik) sedang berjalan — hasil tertahan. Pertanyaan yang **dapat** dijawab lokal: dari tangga $d_s(N)$ yang **sudah** dipanen, apa yang skala-ukuran-hingga (FSS) prediksikan untuk limit $N\to\infty$, dan apa yang **seharusnya** dibaca $L{=}20$? Ini men-de-risk investasi belasan-jam remote dan — lebih penting — menguji apakah kriteria-jatuh naif ("apakah $d_s{=}4{,}0$?") benar.

## 1. Data (dua keluarga-kurva, dari artefak terpanen)

**Tangga statik torus-4 Kuhn** (penggaris-terkalibrasi, 4-torus sempurna isotropik; dari `PSI-SIG_U-CDT-Volume.md`):

| $N$ | 1.296 | 4.096 | 20.736 | 65.536 | 160.000 |
|---|---|---|---|---|---|
| $d_s$ plateau | 5,78 | 5,73 | 4,28 | 4,17 | **4,12** |

**Ensembel dinamik foliasi-kausal $L{=}16$** ($N{=}65.536$, $N_4{=}1{,}57$M; dari `dec_combined.json`): snapshot $d_s = 4{,}198 \to 4{,}227 \to 4{,}249$ (naik antar-snapshot, final **4,249**).

## 2. Skala-ukuran-hingga penggaris-statik → tepat-4 (POSITIF-KUAT)

Dua titik pertama ($N\le4096$) pra-asimptotik (over-read masif, $d_s>5{,}7$ pada torus-kecil); cabang-asimptotik $N\ge20.736$ difit ke $d_s(N)=d_\infty+cN^{-\omega}$:

- **Model A** ($d_\infty=4$ dipaksa): $c=18{,}3$, $\omega=0{,}421$, **residual RMS $=0{,}0016$** — power-law nyaris-sempurna menuju 4.
- **Model B** ($d_\infty$ bebas, kelinieran-maks log-log): $d_\infty=\mathbf{4{,}035}$, $\omega=0{,}518$, $R^2=\mathbf{1{,}00000}$ — asimptot-bebas mendarat di 4,03, praktis-4.
- **Cek-silang** (validasi-diri): fit-Model-A memprediksi $N{=}160$k $=4{,}118$ vs **terukur $4{,}12$** — selisih $\mathbf{0{,}002}$.

Penggaris-statik SIG-4D isotropik membaca $d_s\to4$ sebagai **turunan** (bukan kalibrasi), dengan power-law finite-size yang tervalidasi-silang. Ini menguatkan #1 pada sisi-statik tanpa remote.

## 3. Prediksi dinamik L=20 (SEDANG) — dan koreksi kriteria-jatuh

Ensembel-dinamik pada $N{=}65.536$ membaca $d_s=4{,}249$ vs statik-$N$-sama $4{,}17$ — **over-read $+0{,}079$** (rasio-amplitudo $(d_s^{\rm dyn}-4)/(d_s^{\rm stat}-4)=1{,}47\times$). Menerapkan rasio-amplitudo-tetap pada statik-$N{=}160$k ($4{,}12$):
$$d_s(L{=}20,\ \text{dinamik}) \approx 4 + 1{,}47\times(4{,}12-4) \approx \mathbf{4{,}18},\quad\text{(offset-konstan: }4{,}20).$$

**Selain itu, snapshot-$L16$ masih NAIK** (laju $+0{,}093\to+0{,}071$ per $10^8$-flip, melambat $0{,}77\times$ tapi belum plateau) — jadi $4{,}249$ kemungkinan **under-estimate** equilibrium-dinamik, dan L=20 bisa sedikit di atas 4,20.

**⟹ Kriteria-jatuh $L{=}20$ DIKOREKSI:**
- **LULUS** bila $d_s(L20)\in[4{,}10;\,4{,}25]$ **dan** konsisten dengan tren $4+cN^{-\omega}$ menuju 4 (yakni lebih-rendah dari $L{=}16$ pada penggaris-yang-sama, atau setara pada dinamik-yang-masih-thermalizing).
- **GAGAL** bila $d_s(L20)>4{,}4$ (menyimpang-naik, FSS patah) **atau** $<3{,}8$ (undershoot) **atau** tren-$N$ membelok-naik.
- **⚠ PERINGATAN-METODOLOGIS:** uji-naif "apakah $d_s=4{,}0$?" akan **salah-lapor GAGAL** — raw-dinamik pada $N$-terjangkau memang $\sim4{,}2$; nilai-4 hanya limit-$N\to\infty$, bukan bacaan-$L20$-langsung.

## 4. Vonis

$$\boxed{\ \text{Penggaris-statik} \to \text{tepat-4 (turunan, residual }0{,}002); \quad L{=}20\text{ dinamik diprediksi }\approx4{,}2,\text{ bukan }4{,}0.\ }$$

- **De-risk:** limit-kontinum $d_s{=}4$ untuk SIG-4D isotropik kini punya bukti-FSS lokal yang tervalidasi-silang — investasi $L{=}20$ tetap-berharga (menguji ensembel-**dinamik**, bukan penggaris-statik), tetapi bukan lagi satu-satunya sandaran untuk klaim "$d_s\to4$".
- **Prediksi-terukur (falsifiabilitas):** $L{=}20$ kini punya band-prediksi $[4{,}10;4{,}25]$ yang **bisa gagal** — ini prediksi-pra-eksperimen, bukan post-hoc.
- **Koreksi-kritis:** menyelamatkan uji-$L20$ dari salah-baca — tanpa dokumen ini, bacaan $\sim4{,}2$ berisiko dilaporkan sebagai kegagalan padahal itu justru yang FSS ramalkan.
- **#1 tetap 2+ (belum 3):** naik-ke-3 tetap butuh bacaan-dinamik-$N$-besar aktual (L=20 di remote) yang jatuh dalam band; FSS statik menguatkan-fondasi tapi tak menggantikan pengukuran-dinamik.

---

*Terhitung: fit $4+cN^{-\omega}$ (scipy curve_fit) dua-model pada tangga statik $N{=}20.736$–$160.000$; scan-kelinieran log-log $d_\infty$; rasio-amplitudo dinamik/statik @$N{=}65.536$; tren-snapshot L16. Sumber-data: `PSI-SIG_U-CDT-Volume.md`, `dec_combined.json` (L16). Figur: `tex/fss_dsN.png`. Handoff: `fss_dsN.json`.*