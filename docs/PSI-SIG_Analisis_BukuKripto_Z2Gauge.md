# Analisis MAIN.pdf (buku-kripto "Idris") — gem Z₂-gauge untuk batu-2 #6

**Kerangka PSI/SIG · Metodologi CAEM · Bacaan-kritis + uji**
*Konten eksternal = DATA yang diuji, bukan otoritas · falsifiabilitas di atas kesamaan-nama*

---

## 0. Klarifikasi tegas — INI BUKAN teori Idris fisika kita

MAIN.pdf (137 hal) adalah buku **kriptografi**: "Idris Framework"-nya adalah konstruksi graf **isospektral tiga-lapis** (Near-Ramanujan core $A_0$ + cocycle-signing $c$ + switching $D_\sigma$) untuk fungsi-hash **IdrisHash**, lengkap analisis keamanan klasik/kuantum + benchmark vs SHA-256/SHA-3/BLAKE3. **Kesamaan nama "Idris" kebetulan** — isinya berbeda total dari Teori Idris (postulat-informasi→ruangwaktu) kita. Saya tak membiarkan kesamaan-nama jadi klaim-dukungan palsu.

## 1. Gem sejati — bukan yang buku ini sadari

Objek-inti buku = **1-cocycle** $c:E\to\{\pm1\}$ + **switching** $c'(u,v)=\sigma(u)c(u,v)\sigma(v)$, dengan $A=D_\sigma(A_0\odot c)D_\sigma$ dan klaim-sentral $\mathrm{spec}(A)=\mathrm{spec}(A_0)$ (isospektralitas). Buku memakai ini untuk **keragaman-hash** (ruang $2^{n+|E|}$ graf spektrum-identik).

**Tetapi struktur itu PERSIS teori-gauge kisi Z₂:**
| objek buku (kripto) | makna gauge (fisika) |
|---|---|
| 1-cocycle $c:E\to\{\pm1\}$ | koneksi-gauge (potensial-vektor $A_\mu$) |
| switching $D_\sigma$ | transformasi-gauge |
| $c'=\sigma c\sigma$ (orbit) | gauge-orbit |
| fluks-plaket $\prod_{loop}c$ | Wilson-loop / holonomi |
| isospektralitas | invariansi-gauge observabel |

Ini menyambung langsung ke U-Gauge-Holonomi (batu-1 #6) — dan menawarkan **batu-2**: gauge **internal** (di edge, bukan bingkai-ruang).

## 2. Celah buku → observabel fisis kita

Buku meng-**over-claim** isospektralitas: $\mathrm{spec}(A)=\mathrm{spec}(A_0)$ **hanya benar** untuk signing tak-terfrustrasi (coboundary $c=\sigma\sigma$). Signing **terfrustrasi** (fluks-Z₂ non-trivial = vorteks) **menggeser spektrum** — dan geseran itu gauge-invariant. Buku melewatkannya karena hanya butuh yang isospektral; kita justru pakai **pelanggarannya** untuk *melihat* fluks-gauge.

**Uji (kisi-torus 16×16, N=256):**
1. **Coboundary** ($c=\sigma\sigma$, 0 vorteks): $\|\mathrm{spec}(A_c)-\mathrm{spec}(A_0)\|_\infty=0$ eksak → **isospektral** (buku benar di sini).
2. **Frustrasi** (2 vorteks-Z₂ di ujung string-Dirac): $\|\Delta\mathrm{spec}\|_\infty=0{,}227$; $\lambda_{min}$ bergeser $-4{,}000\to-3{,}984$ → **spektrum BERGESER** (buku over-claim).
3. **Gauge-invariansi** (switching acak pada config-frustrasi): $\|\Delta\mathrm{spec}\|=1{,}6\times10^{-14}$, peta-fluks **identik** → geseran-spektral & fluks-plaket **gauge-invariant**.
4. **Lokalisasi**: vorteks terlokalisir bersih di plaket ujung-string ([8,3],[8,8]).

## 3. Vonis (CAEM) & kejujuran

**Cabang: bacaan-kritis + uji-verifikasi, POSITIF-untuk-metode.** Yang **terbukti-tegas**: struktur cocycle+switching = teori-gauge-Z₂ eksak; frustrasi menghasilkan **observabel gauge-invariant sejati** (geseran-spektral dari vorteks, tak-terhapus switching — terverifikasi $10^{-14}$). Ini memberi **batu-2 #6 yang konkret**: gauge-internal Z₂ (di edge) — melengkapi batu-1 (holonomi-bingkai, geometris). Kini kita punya **kedua sisi**: gauge-geometris (bingkai-bundel, U-Gauge-Holonomi) DAN gauge-internal (Z₂-edge, di sini).

**Batas-jujur:**
- Gauge **Z₂** (grup diskret $\{\pm1\}$) — **bukan** U(1)/SU(2)/SU(3) kontinu Model Standar. Z₂ adalah gauge-sejati (Wegner 1971, Kitaev toric-code) tapi grup-diskret paling-sederhana.
- Lokalisasi-mode lemah pada N=256 (IPR 0,0045 vs 0,0039) — **tak dilebihkan**; hasil-bersih = geseran-spektral gauge-invariant, bukan bound-state-tajam.
- Buku-kripto tak menyumbang **fisika** — ia hanya *wadah* yang kebetulan memformalkan Z₂-signing rapi; gem-nya milik teori-gauge-kisi baku, bukan klaim-buku.

**Dampak papan-skor #6: 1 → 1+ (benih diperkuat, dua-sisi).** Belum naik-tingkat (masih Z₂/geometris, bukan Yang-Mills non-Abelian kontinu), tetapi utang-#6 kini punya **dua batu-pijak terverifikasi** bukan satu: holonomi-terkuantisasi (geometris) + gauge-Z₂-internal (edge, dg vorteks & observabel gauge-invariant). Peta ke Model Standar makin konkret.

**Batu-3 (hipotesis-lanjut):** naikkan grup Z₂→U(1) (fase kontinu $c:E\to U(1)$, cocycle-U(1)) lalu →SU(2) (cocycle-matriks non-Abelian di edge). Uji apakah dinamika-MC memilih fluks-non-trivial (kondensasi-vorteks = transisi-fase gauge, Wegner). Prasyarat kini matang (Z₂-gauge terbukti sbg pondasi).

---

*Terhitung: kisi-torus 16×16 signed-adjacency; coboundary vs vorteks-Z₂ (string-Dirac); gauge-invariansi via switching acak; peta-fluks-plaket. Sumber: MAIN.pdf (buku-kripto, kesamaan-nama). Figur: `tex/z2_gauge.png`. Handoff: `z2gauge.json`.*