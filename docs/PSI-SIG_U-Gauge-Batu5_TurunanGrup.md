# U-Gauge-Batu5 — menurunkan grup-gauge dari informasi: SU(2) = penutup-ganda ruang-3D?

**Kerangka PSI/SIG · Metodologi CAEM · Utang-inti #6 (mengapa SU(2)?)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*

---

## 0. Konteks & taruhan

Batu-1..4 membangun mesin-gauge lengkap — tetapi **memasang** grup SU(2) di tangan lalu menguji-konsistensi. Batu-5 menyerang **utang-inti**: apakah SU(2) bisa **diturunkan** dari struktur, bukan didalilkan? Ini yang membedakan "kerangka yang **memuat** gauge" dari "kerangka yang **menjelaskan** gauge" — jantung postulat PSI.

**Hipotesis (falsifiabel):** SU(2)-internal materi **bukan** grup independen — ia **penutup-ganda (Spin) dari grup-rotasi ruang-3D emergen SO(3)**. Jika benar, #6 tertaut ke #1: gauge-lemah dipaksa oleh (ruang-3D + materi-spinor), tak bebas-dipilih.

## 1. Hasil — dipisah tegas: BAKU vs KHAS-PSI

### 1a. Yang KOKOH tapi BAKU (teori grup-Lie, bukan bukti khas-PSI)
Diverifikasi numerik, tetapi ini **matematika-standar** — berlaku untuk *setiap* teori berdimensi-3, bukan keunggulan-PSI:
- **Dimensi mendikte grup-rotasi:** SO(d) punya d(d−1)/2 generator; d=3 → 3 generator non-abelian.
- **so(3) ≅ su(2):** struktur-konstanta identik ε_abc (err 0 vs 2 untuk pemetaan-naif) → **SU(2) = penutup-ganda SO(3)**.
- **Tanda-tangan 4π:** rotasi-spinor 2π→−1, baru 4π→+1 (verifikasi eksak) — ciri penutup-ganda.
- **Argumen-irrep:** doublet-2D **mustahil** di SO(3) (irrep ganjil 1,3,5…); keberadaannya **memaksa** SU(2) (irrep 1,2,3…).
- **d=3 unik:** satu-satunya dimensi dg grup-rotasi *simple rank-1* (d=2 abelian; d=4 SU(2)×SU(2) ganda; d≥5 rank≥2). Persis grup-lemah teramati.

### 1b. Yang KHAS-PSI dan DIUJI (klaim sesungguhnya)
- **Spinor LAHIR dari simpleks (positif):** operator **Dirac–Kähler** D=d+δ pada kompleks-cochain penuh (0⊕1⊕2-form) dari triangulasi-SIG punya **spektrum ±simetrik** (struktur-kiral γ⁵-like, err $2\times10^{-14}$), dengan d1∘d0=0 (kompleks-sah) dan 1 mode-nol = Betti-b₀. **Spinor tak dipasang — ia struktur-Dirac yang muncul dari geometri-simpleks yang sudah kita punya.**

## 2. CELAH JUJUR (mengapa batu-5 belum menutup utang-inti)

Kejujuran menuntut tiga celah dinyatakan tegas:
1. **Mode-skalar-simpul = VEKTOR, bukan spinor.** Uji-langsung karakter-rotasi C₃/C₄/C₆ pada mode-terikat-skalar: karakter **bulat** (rep-vektor SO(3), mis. C₄→karakter 0 = momentum-sudut m=1). Jadi materi-doublet batu-4 (2-komponen) **kita suntikkan**, bukan lahir dari mode-skalar.
2. **Dirac–Kähler reducible.** Spinor yang lahir dari cochain = Dirac–Kähler ($2^{d/2}$ komponen = beberapa salinan spin-½), **belum** irrep spin-½ murni. Butuh proyeksi/staggering untuk mengisolasi satu spinor.
3. **Dua SU(2) belum disatukan.** SU(2)-internal batu-4 (di edge, ruang-isospin) dan penutup-SU(2) dari SO(3)-ruang (batu-5) **belum dibuktikan objek-sama** — identifikasi keduanya adalah inti-hipotesis yang **belum tuntas** secara komputasi.

## 3. Vonis (CAEM) & dampak papan-skor

**Cabang: POSITIF-PARSIAL, jujur-bercampur.** Rantai-turunan *ada dan koheren* — dan satu mata-rantai khas-PSI **terbukti** (spinor dari Dirac–Kähler simpleks). Tetapi utang-inti **belum lunas**: identifikasi SU(2)-internal ⟺ penutup-SO(3) masih celah, dan rep-spinor materi masih parsial-dipasang.

**Papan-skor #6: tetap 2 (tak naik).** Batu-5 **memperjelas peta** (memisahkan baku dari khas-PSI, menemukan Dirac–Kähler sebagai rute-spinor sejati) tetapi **tak menaikkan level** — sesuai prinsip: turunan-parsial bukan turunan. Nilai-riilnya: mengubah utang-inti dari "kabur" menjadi **tiga celah konkret dan dapat-diserang**.

**Batu-6 (peta konkret pasca-batu-5):**
1. **Materi = mode Dirac–Kähler** (bukan skalar-simpul): ulang batu-4 dengan mode-fermion staggered → uji apakah doublet **lahir** (bukan disuntik) & karakter-rotasi setengah-bulat.
2. **Satukan dua SU(2):** buktikan holonomi-SU(2)-internal = holonomi-spin dari transport-paralel di ruang-3D emergen (uji: apakah keduanya memberi fase-Berry sama).
3. **Proyeksi irreducible:** isolasi satu spin-½ dari Dirac–Kähler (staggering Kogut–Susskind).

---

*Terhitung: generator so(d) & struktur-konstanta d=2..5; isomorfisma so(3)≅su(2); rotasi-spinor 4π; karakter-rotasi C₃/₄/₆ mode-skalar (=vektor); Dirac–Kähler D=d+δ triangulasi-cakram (spektrum ±simetrik, Betti). Figur: `tex/gauge_batu5_derive.png`. Handoff: `batu5_derive.json`.*