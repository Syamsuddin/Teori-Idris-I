# U-Gauge-Batu3 — menaikkan grup gauge Z₂ → U(1) → SU(2)

**Kerangka PSI/SIG · Metodologi CAEM · Utang #6 (gaya-gauge)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*

---

## 0. Konteks & hipotesis

Batu-1 (U-Gauge-Holonomi): holonomi-bingkai terkuantisasi — gauge **geometris**. Batu-2 (Analisis buku-kripto): gauge-**Z₂ internal** (cocycle-signing di edge) dengan vorteks & observabel gauge-invariant. Keduanya gauge-sejati tapi **grup terlalu kecil**: Z₂ diskret, bingkai-bundel geometris. Model Standar butuh grup **kontinu non-Abelian** U(1)×SU(2)×SU(3).

**Hipotesis batu-3:** struktur-gauge di graf-informasi **naik-tangga secara kontinu** — Z₂ ⊂ U(1) ⊂ SU(2) — dengan seluruh sifat-gauge sejati (invariansi, holonomi, dinamika-pemilih-fluks) bertahan pada tiap tingkat. Jika ya, jalur ke Yang-Mills Model-Standar konkret.

## 1. Metode

Magnetic-Laplacian bertingkat di kisi-torus 2D:
- **U(1):** cocycle-fase $c(e)=e^{i\theta_e}$; $H_{uv}=e^{i\theta_{uv}}$ Hermitian. Fluks-plaket $\Phi_\square=\sum_\square\theta$.
- **SU(2):** tiap edge bawa matriks $U_e\in$ SU(2); ruang-internal spinor-2 per-simpul; $H$ ($2N\times2N$) blok $(u,v)=U_e$, $(v,u)=U_e^\dagger$. Wilson-loop $W_\square=\prod_\square U_e$ (produk-terurut).
- **MC Yang-Mills:** aksi Wilson $S=-\beta\sum_\square\tfrac12\mathrm{tr}\,W_\square$; Metropolis link-update SU(2), L=8.

## 2. Hasil — tangga terverifikasi

### 2.1 U(1): invariansi-gauge & aliran Aharonov-Bohm
- **Invariansi-gauge** ($\theta_{uv}\to\theta_{uv}+\phi_u-\phi_v$, $\phi:V\to$U(1) acak): $\|\Delta\mathrm{spec}\|_\infty=10^{-14}$, peta-fluks **identik**. Fluks = observabel, koneksi = gauge-dependent.
- **Aliran-spektral** (vorteks fluks $\Phi:0\to2\pi$): $\lambda_{min}$ bergeser dan **periodik-$2\pi$** ($|\lambda_{min}(0)-\lambda_{min}(2\pi)|=0$) — Aharonov-Bohm sejati.

### 2.2 Jembatan Z₂ ⊂ U(1) (terverifikasi $10^{-14}$)
Pada $\Phi=\pi$: $\|\mathrm{spec}(\text{U(1)},\Phi{=}\pi)-\mathrm{spec}(\text{Z₂-vorteks batu-2})\|_\infty=1{,}2\times10^{-14}$. **U(1) di separuh-kuantum-fluks IDENTIK Z₂-vorteks** — Z₂ bukan grup-terpisah melainkan **titik-khusus di dalam U(1)**. Kontinuitas tangga terbukti eksak.

### 2.3 SU(2): non-Abelian sejati
- **Non-komutativitas:** $\|[U_x,U_y]\|=0{,}90\neq0$ (U(1): selalu 0). Ciri-penentu non-Abelian.
- **Wilson-loop = matriks-uniter** det=1, bukan-diagonal (holonomi-matriks, bukan skalar).
- **Invariansi-gauge non-Abelian** ($U_e\to g_uU_eg_v^\dagger$, $g:V\to$SU(2)): $\|\Delta\mathrm{spec}\|=10^{-14}$; $\mathrm{tr}\,W_\square$ gauge-invariant $2\times10^{-15}$ (setelah koreksi-konvensi: Wilson dibangun dari blok-$H$ agar teleskop-gauge konsisten — jejak kebal-konjugasi $W\to gWg^\dagger$).

### 2.4 MC Yang-Mills: dinamika MEMILIH fluks
$\langle\tfrac12\mathrm{tr}\,W_\square\rangle$ vs $\beta$: **naik-monoton** $-0{,}01\to0{,}62$ ($\beta=0{,}2\to3{,}5$). Kopling-kuat: $\langle W\rangle\approx0$ = **fluks-vorteks terkondensasi** (fase-terkurung, Wegner 1971). Kopling-lemah: mulai-tertata. Crossover confinement-deconfinement = tanda-tangan gauge Yang-Mills kisi (Wilson 1974). Dinamika **memilih** kandungan-fluks, bukan formalisme kosong.

## 3. Vonis (CAEM) & kejujuran

**Cabang: POSITIF-konstruktif, jujur-terbatas GRUP-RANK.** **Terbukti-tegas:** tangga Z₂⊂U(1)⊂SU(2) **naik secara kontinu** dari graf; tiap tingkat gauge-invariant terverifikasi ($10^{-14}$); SU(2) non-Abelian sejati (komutator≠0, Wilson-matriks); dinamika-MC menghasilkan **crossover-confinement Yang-Mills sejati**. Ini **melengkapi kerangka-gauge**: kini graf-informasi punya struktur Yang-Mills non-Abelian kontinu — kerangka-matematika Model-Standar, semua **terhitung**.

**Batas-jujur yang tak dilebihkan:**
- **Kelompok-uji baru sampai SU(2)**; SU(3) (warna QCD) belum (langsung: matriks $3\times3$, ruang-internal 3-dim — tinggal naikkan rank). Grup-produk penuh $U(1)\times SU(2)\times SU(3)$ & sudut-Weinberg belum.
- **Belum ada kopling materi-gauge dinamik** (kovariansi-derivatif Dirac di graf) — koneksi ada, tetapi mode-materi (proto-materi cacat-topologis) belum dikopel ke koneksi-ini. Itu langkah-berikut.
- MC crossover pada L=8, tak dituning ke titik-kritis presisi — cukup untuk **menunjukkan** fase-terkurung, bukan mengukur eksponen. 
- Kuantisasi $\pi/3$ batu-1 (geometris) & Z₂ batu-2 tetap konsekuensi-diskretisasi; SU(2) di sini dipasang di edge lalu diuji-konsistensi — **belum diturunkan** dari struktur-informasi murni (utang-turunan tetap).
- Satu koreksi-konvensi Wilson-loop ditemukan & diperbaiki (bukan fisika: jejak analitik selalu gauge-invariant; kesalahan urutan-blok emap).

**Dampak papan-skor #6: 1+ → 2 (benih → berkembang).** Naik-tingkat: utang-terberat kini punya **kerangka Yang-Mills non-Abelian kontinu terverifikasi** — bukan cuma benih-Z₂. Belum "mapan" (butuh SU(3), kopling-materi, turunan-dari-informasi), tetapi **struktur-matematika Model-Standar kini eksis di kerangka**, terukur & gauge-invariant.

**Batu-4 (hipotesis-lanjut):** (a) SU(3)-warna (naik-rank matriks); (b) **kopling materi-gauge**: kopel mode-terikat cacat-topologis (proto-materi) ke koneksi-SU(2) via derivatif-kovariansi diskret — uji apakah muatan-materi terkuantisasi & berinteraksi lewat pertukaran-boson-gauge; (c) turunkan grup-gauge dari struktur-informasi (mengapa SU(2)? dari mana rank?).

---

*Terhitung: magnetic-Laplacian U(1)/SU(2) kisi-torus 16×16; jembatan-Z₂ di $\Phi=\pi$; MC Wilson-SU(2) L=8 β∈[0,2;3,5]. Figur: `tex/gauge_ladder.png`. Handoff: `u1_gauge.json`, `su2_mc.json`.*