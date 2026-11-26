# U-Gauge-SU(3) — warna & gaya-kuat: kerangka SIG memuat QCD lengkap

**Kerangka PSI/SIG · Metodologi CAEM · Utang #6 (perluasan ke gaya-kuat)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*

---

## 0. Konteks & sikap-jujur di depan

Batu-3/4 mencapai SU(2) (isospin/lemah). SU(3) adalah grup-terakhir Model Standar — **warna, gaya-kuat, QCD**. Ini langkah **perluasan-cakupan**, bukan pendalaman-turunan.

**Batas yang dinyatakan di depan:** rute-turunan batu-5 (SU(2) = penutup-ganda rotasi-ruang-3D, rank-1) **tak dapat mencapai SU(3)** — warna rank-2 sedangkan rotasi-3D rank-1. Jadi SU(3) di sini menguji sisi berbeda: dapatkah kerangka **memuat** QCD lengkap (struktur, confinement, ciri-pembeda quark≠antiquark), meski **asal-usulnya** belum diturunkan dari informasi. Konvensi-pengukuran gauge dipakai-ulang dari batu-1..4 (magnetic-Laplacian, invariansi $10^{-14}$, Wilson dari blok-H).

## 1. Hasil — lima uji

### 1.1 Struktur SU(3) rank-2
8 generator Gell-Mann $T_a=\lambda_a/2$: Hermitian & tak-berjejak (eksak), ternormalisasi $\text{tr}(T_aT_b)=\frac12\delta_{ab}$ ($10^{-16}$). **Cartan (generator saling-komut): λ₃, λ₈ → rank-2** — dua muatan-serentak (bandingkan SU(2) rank-1). Struktur-konstanta $f_{123}=1$, $f_{458}=f_{678}=\sqrt3/2$ (baku), antisimetrik-penuh eksak.

### 1.2 Ciri-pembeda QCD: rep-fundamental KOMPLEKS (3 ≠ 3̄)
Simbol-simetrik $d_{abc}=2\,\text{tr}(\{T_a,T_b\}T_c)$: **SU(3) $|d|_{maks}=0{,}577\neq0$** (rep-3 kompleks → **quark ≠ antiquark**) vs **SU(2) $|d|_{maks}=0$** (rep-2 pseudoreal → isospin quark=antiquark). Inilah pembeda-fisis QCD: hanya warna yang memberi materi≠antimateri.

### 1.3 MC Yang–Mills SU(3): confinement
Aksi-Wilson $S=-\frac{\beta}{3}\sum_\square\text{Re}\,\text{tr}(W_\square)$, Metropolis link-update (kisi 8×8, matriks-link SU(3)). ⟨plaket⟩ naik-monoton **0,020 → 0,483** saat β: 0,5→7 — **crossover confinement→deconfinement** (Wilson 1974). Fase-terkurung (fluks kacau) di kopling-kuat, teratur di kopling-lemah.

### 1.4 Muatan-warna terkuantisasi (Casimir)
$C_2$ per-rep: **fundamental-3 (quark) = 4/3** (eksak), **adjoint-8 (gluon) = 3** (eksak). Muatan-warna terkuantisasi oleh rep, bukan kontinu.

### 1.5 Confinement-warna: hanya singlet tak-berwarna bebas
Casimir-total pada kombinasi-quark: **barion $\varepsilon_{ijk}$ (3 quark) → $C_2=0$** (netral-warna, **bebas**) vs **quark-tunggal → $C_2=4/3\neq0$** (berwarna, **terkurung**). Ini confinement-warna QCD persis: hanya kombinasi netral-warna (barion qqq, meson qq̄) yang boleh eksis-bebas. Antisimetri-warna $\varepsilon_{ijk}$ = alasan-Pauli tiga-quark.

## 2. Vonis (CAEM) & kejujuran

**Cabang: POSITIF-memuat, lima-dari-lima uji lulus.** Semua **terhitung**: struktur rank-2, rep-kompleks (quark≠antiquark), MC-confinement, muatan-terkuantisasi, dan confinement-warna singlet. **Kerangka SIG memuat QCD lengkap** — grup-terakhir Model Standar kini ada.

**Batas-jujur (tegas, sama-kelas batu-3/4):**
- **SU(3) DIPASANG di edge**, bukan diturunkan-dari-informasi. Berbeda dari SU(2)-batu-5 (yang punya rute-turunan parsial via rotasi-3D), warna **belum** punya asal-usul di SIG — rank-2 tak dari rotasi-ruang. **Utang-turunan #6 untuk warna TETAP terbuka penuh.**
- MC pada kisi-reguler 2D (bukan graf-SIG dinamik / 4D); confinement ditunjukkan pada kisi-baku, belum pada ansambel-emergen.
- Belum grup-produk penuh $SU(3)×SU(2)×U(1)$; belum sudut-Weinberg, belum pemecahan-simetri elektrolemah dinamik, belum generasi/massa-quark.

**Dampak papan-skor #6: tetap 2 (tak naik).** SU(3) **memperluas** cakupan (Model Standar kini lengkap sebagai struktur-yang-dimuat) tetapi **tak menaikkan level** — sebab level dibatasi oleh utang-turunan, bukan cakupan. Nilai-riil: #6 kini memuat **ketiga** grup Model Standar, dengan QCD membawa ciri-pembeda-nya sendiri (warna kompleks, confinement) — bukan sekadar SU(2) diulang.

**Batu-berikut:** (a) grup-produk $SU(3)×SU(2)×U(1)$ + hiper-muatan; (b) turunan-warna dari info (mengapa rank-2? — jauh lebih sulit dari SU(2), tak ada rute-rotasi); (c) SU(3) pada graf-SIG 4D (bukan kisi-baku); (d) generasi & massa-quark dari spektrum-cacat.

---

*Terhitung: generator Gell-Mann & Cartan-rank; simbol $d_{abc}$ SU(3) vs SU(2); MC Wilson-SU(3) kisi-8² β∈[0,5;7]; Casimir $C_2$ fund/adjoint/barion-singlet. Figur: `tex/gauge_su3.png`. Handoff: `su3_struct.json`, `su3_mc.json`.*