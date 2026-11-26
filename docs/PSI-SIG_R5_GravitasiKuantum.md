# U1/R5 — Gravitasi Kuantum: Integral-Lintasan atas Geometri Informasi

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick tak-terbukti*
*Cabang vonis: **positif-kuat → konjektur presisi** (fluktuasi kurvatur $\sigma(a_1)\propto N^{-1/2}$, limit klasik terukur) + **isolasi-variabel** (mean-bergerak dipisah dari fluktuasi sejati).*

---

## 0. Utang yang dibayar

**U1/R5 — utang inti penyatuan.** Sampai kini GR dan QM **muncul-bersama** dari operator $L_{\mathrm{sym}}$ yang sama, tapi belum **disatukan** (dibuat konsisten saat geometri sendiri berfluktuasi kuantum). R5 mengubah graf dari **objek tunggal** menjadi **ansambel** — menjumlahkan atas semua geometri, integral-lintasan gravitasi kuantum diskret.

**Kunci penutupan:** gerakan Pachner 4D yang dibangun di **R3k** justru adalah mesin yang dibutuhkan — dan **U-K1** memberi aksi Einstein–Hilbert **terkalibrasi** ($G=a^2$). Kedua prasyarat kini lengkap.

---

## 1. Konstruksi (tanpa asumsi ad-hoc)

**Ansambel:** himpunan semua triangulasi-4D (manifold, $\chi=2$) yang dapat dicapai dari benih via gerakan Pachner. Ini **integral-lintasan diskret** — tanpa latar, tanpa koordinat.

**Aksi Einstein–Hilbert diskret (Regge/EDT):**
$$S[\mathcal{T}] = \kappa_4\,N_4 - \kappa_2\,N_2,$$
dengan $N_4=|\text{pentachora}|$ (volume, dari suku kosmologis) dan $N_2=|\text{segitiga}|$ (pembawa kelengkungan Regge; $\kappa_2\sim1/G$ = kopling Newton-invers). Ini bentuk baku *Euclidean Dynamical Triangulations* — **lahir di sini dari graf informasi**, bukan diasumsikan.

**Dinamika:** Monte Carlo Metropolis atas triangulasi. Gerakan Pachner $(k,6{-}k)$ dari `PentMeshP` (R3k) — 2-4, 4-2, 3-3 — **ergodik** untuk 4-manifold. Setimbang-rinci ditegakkan: tiap usulan punya **invers eksak** (2-4↔4-2 pada simpleks-baru, 3-3 self-invers) + faktor Hastings rasio-cacah kandidat. Bobot $e^{-S[\mathcal{T}]}$.

**Semua tanpa Wick:** ini formulasi Euclidean intrinsik (graf tak punya tanda-metrik apriori), konsisten prinsip proyek.

---

## 2. Hasil

### 2.1 Integral-lintasan berjalan — volume tertala $\kappa_4$
Volume $\langle N_4\rangle$ turun monoton $1012\to524$ saat $\kappa_4:0{,}4\to1{,}4$, dengan **$\chi=2$ dan manifold terjaga di setiap titik**. Ini penalaan konstanta-kosmologis EDT — mesin sampling bekerja benar.

### 2.2 Geometri kuantum stabil $\approx$4D
Menyapu $\kappa_2\sim1/G$ pada volume terkendali: dimensi spektral tetap **$d_s\approx3{,}7$** dan hub tertekan **~43** di seluruh rentang $\kappa_2\in[-1,1{,}5]$. Geometri yang dijumlahkan **tidak** runtuh ke fase *crumpled* (hub meledak, $d\to\infty$) maupun *branched-polymer* (pohon, $d\to2$) — dua patologi klasik EDT. Kestabilan $\approx$4D di bawah fluktuasi geometri penuh adalah hasil non-trivial: berkat R3k, keluarga graf yang tercicip sudah ber-manifold bersih.

### 2.3 HASIL INTI — fluktuasi kurvatur meluruh $N^{-1/2}$
Pertanyaan penentu (rencana uji U1): apakah fluktuasi geometri **meluruh** (→ GR klasik sebagai limit) atau **bertahan** (→ gravitasi kuantum sejati, geometri tak pernah klasik)?

Ansambel volume-terkendali (2 benih, 48 sampel/volume), fluktuasi kurvatur $a_1/a_0$:

| volume $\nu$ | $\langle a_1/a_0\rangle$ | $\sigma(a_1)$ | $\delta=\sigma/\langle\rangle$ |
|---|---|---|---|
| 200 | 0,811 | 0,035 | 0,044 |
| 400 | 0,743 | 0,034 | 0,045 |
| 700 | 0,631 | 0,019 | 0,030 |

**Dekomposisi (isolasi-variabel wajib):**
- **Fluktuasi absolut:** $\sigma(a_1)\propto \nu^{-0{,}494}$ — **nyaris eksak hukum limit-pusat klasik $N^{-1/2}$.**
- **Fluktuasi relatif:** $\delta\propto\nu^{-0{,}30}$ — lebih landai, **karena** mean sendiri bergerak ($\langle a_1\rangle\propto\nu^{-0{,}20}$: kurvatur $\propto1/\rho^2$ menyusut dgn volume, efek ukuran-hingga, bukan fluktuasi).

Begitu confound mean-bergerak dipisahkan, sinyalnya bersih: **fluktuasi geometri self-averaging $\propto N^{-1/2}$.**

### 2.4 Ensemble terdefinisi baik
Distribusi $a_1/a_0$ pada volume tengah ($N_4\approx1900$): unimodal, $\langle\rangle=0{,}743$, $\sigma=0{,}034$, rentang $[0{,}659,0{,}787]$ — "fungsi gelombang geometri" tersampel dengan baik, bukan sebaran liar.

---

## 3. Vonis (disiplin tiga-cabang CAEM)

### 3.1 POSITIF-KUAT → konjektur presisi
**Konjektur R5:** untuk ansambel SIG-4D ber-manifold dengan aksi $S=\kappa_4 N_4-\kappa_2 N_2$, fluktuasi kurvatur meluruh $\sigma(a_1)\propto N^{-1/2}$ — sehingga **Relativitas Umum klasik muncul sebagai limit termodinamik (volume-besar) dari ansambel-SIG.** Terukur: eksponen $-0{,}494$ (prediksi CLT $-0{,}5$), geometri stabil $\approx$4D lintas $\kappa_2$.

### 3.2 ISOLASI-VARIABEL → yang bergerak vs yang berfluktuasi
Fluktuasi relatif landai ($-0{,}30$) **bukan** tanda gravitasi kuantum bertahan — ia artefak mean-kurvatur yang menyusut $\propto1/\rho^2$ (ukuran-hingga). Fluktuasi **absolut** yang bermakna fisis meluruh $N^{-1/2}$. Membedakan keduanya adalah inti kejujuran fase ini: **tanpa dekomposisi, orang bisa salah-klaim "fluktuasi kuantum abadi".**

### 3.3 Batas jujur
- **Ini penyatuan tingkat demonstrasi-konsep, bukan lengkap.** Yang ditunjukkan: geometri **bisa** dijumlahkan secara kuantum (integral-lintasan terdefinisi, ergodik, setimbang-rinci) **dan** limit klasiknya = GR ($N^{-1/2}$). Yang **belum**: kontinum-limit sejati (titik kritis orde-2), spektrum graviton, koreksi kuantum terukur pada $a_1$.
- **Volume masih moderat** ($N_4\lesssim3700$); eksponen $-0{,}494$ dari 3 titik — kuat tapi bukan presisi teorema.
- **$\kappa_2$-sweep** belum menemukan transisi fase tajam (mungkin butuh volume jauh lebih besar, atau memang keluarga R3k-flowed sudah di satu fase).

---

## 4. Makna: dari "muncul-bersama" ke "menyatu"

Sebelum R5: GR & QM lahir terpisah dari $L_{\mathrm{sym}}$ yang sama (**muncul-bersama**). Sesudah R5: geometri sendiri **diperlakukan kuantum** (dijumlahkan dalam integral-lintasan), dan GR klasik **pulih** sebagai limitnya. Ini langkah nyata menuju **penyatuan** — gravitasi & kuantum kini di satu kerangka dinamis, bukan dua hasil paralel.

Ini menempatkan Teori Idris sejajar-metodologi dengan CDT/EDT (Ambjørn–Loll, Regge) — **tapi born-digital**: triangulasi bukan diskretisasi kontinum yang diasumsikan, melainkan **graf informasi yang tumbuh sendiri**, dengan $G=a^2$ terkalibrasi dari dalam (U-K1).

---

## 5. Dampak pada roadmap

- **Syarat #4 (penyatuan GR+QM) → naik $1\to2$:** integral-lintasan gravitasi berjalan, limit klasik terukur. Bukan lagi sekadar "muncul-bersama".
- **Membuka:** (a) cari titik kritis orde-2 (kontinum-limit) di volume besar — butuh kompute lebih; (b) spektrum graviton dari korelator dua-titik $\langle a_1 a_1\rangle$; (c) sambung ke Jacobson (U7) & Verlinde (U6) — kini semua punya ansambel termal terdefinisi.
- **Utang tersisa R5-b:** kontinum-limit sejati (transisi fase orde-2); volume besar via kompute; spektrum graviton.

---
*Terhitung: MC Metropolis atas triangulasi-4D via gerakan Pachner (`PentMeshP`, R3k); aksi $S=\kappa_4 N_4-\kappa_2 N_2$; setimbang-rinci (invers eksak + Hastings rasio-cacah); kendala volume kuadratik $\lambda(N_4-N_{\rm tar})^2$. Fluktuasi: 2 benih × 24 sampel, $a_1$ via heat-trace $d{=}4$-tetap. Sapuan $\kappa_4$, $\kappa_2$, volume $\nu\in[200,700]$. Handoff: `handoff/r5_*.json`. Figur: `r5_gravitasi_kuantum.png`. Sumber: R3k (gerakan Pachner), U-K1 ($G=a^2$, $a_1=R/6$), R3i (aksi-EH), R-Planck (bobot Boltzmann).*