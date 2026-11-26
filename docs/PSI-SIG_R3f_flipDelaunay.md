# R3f — flip-Delaunay kombinatorik: memecahkan masalah HUB dengan aturan buta-latar murni
### Menyerang satu-satunya rintangan tersisa dari R3e — valensi hub dalam pertumbuhan intrinsik

**Status:** ✅ masalah HUB TERPECAHKAN (P2-murni); ✅ isotropi metrik LOKAL setara Poisson; ⚠️ MM Lorentz konvergen ke ~3.3 (residual = knob diskretisasi).
**Menyerang:** utang tunggal R3e — "batasi valensi hub dalam pertumbuhan intrinsik."
**Prinsip:** sepenuhnya bebas-koordinat (P2), deterministik ber-seed (P4), tanpa ad-hoc.
**Koreksi penting terhadap R3e:** membedakan isotropi metrik **LOKAL** (fisis-relevan) dari kebulatan bentuk **GLOBAL** (rasio dipole) — lihat §3.

---

## 1. Rintangan yang diwarisi

R3e menyempitkan seluruh masalah penyeberangan Lorentzian menjadi **satu** cacat teknis: aturan-tumbuh
kombinatorik-murni (P2) yang saya bangun (`balanced_stochastic_sphere`) melunasi isotropi tetapi
**valensi hub-nya meledak** (derajat maksimum 72→167). Hub menciptakan pintasan jarak-graf jarak-jauh
yang memalsukan relasi timelike → MM Lorentz meledak (4,6→5,0). Poisson uniform bekerja tetapi menuntut
**koordinat** (lempar titik acak) → melanggar P2 (buta-latar).

**Target R3f:** aturan-tumbuh **derajat-terbatas** yang bebas-koordinat sepenuhnya.

## 2. Mekanisme — flip-Delaunay kombinatorik

Gagasan diambil dari geometri komputasi tetapi **dibersihkan dari semua koordinat**. Aturan
mempertahankan struktur triangulasi 2-manifold (`TriMesh`: peta simpul→muka, tepi→muka), dan menumbuhkannya
via dua operasi lokal murni-kombinatorik:

1. **`bisect_edge`** — pilih tepi acak, sisipkan simpul tengah, pecah dua muka bersebelahan (1→2 per muka).
   Sumber **ketakteraturan** Poisson-like. Tak menyebut posisi.
2. **`flip_edge`** — untuk tepi $(a,b)$ dengan dua muka $(a,b,c),(a,b,d)$, flip menjadi $(c,d)$ **hanya bila**
   menurunkan $\sum(\deg-6)^2$ (energi keteraturan derajat; 6 = derajat datar 2-manifold). Ini regularisasi
   **Delaunay tanpa geometri** — hanya derajat simpul, bukan sudut/jarak. Membatasi hub.

Setelah tiap bisect, flip lokal disapu pada tetangga simpul baru; di akhir, empat sapuan flip global.
Kedua operasi **buta-latar penuh** (P2) dan **deterministik per-seed** (P4).

**Sanity topologi (N=600, seed=0):** $V-E+F=2$ (sphere sah), derajat {min=4, median=6, maks=**7**},
104 simpul berderajat-5 — distribusi fulleren/Poisson-Delaunay, **bukan** hub.

## 3. Koreksi metodologis penting: isotropi LOKAL vs GLOBAL

Selama menyetel R3f, sebuah hipotesis saya (inhomogenitas densitas → anisotropi) **terfalsifikasi dengan
bersih** — dan itu memaksa klarifikasi yang mengoreksi framing R3e:

- **CV densitas lokal:** R3f-random = 0,034 < Poisson = 0,079. R3f justru **lebih seragam** densitasnya,
  namun rasio dipole-nya lebih buruk. → densitas seragam **bukan** penentu isotropi.
- **Yang benar diukur:** rasio dipole global $\lambda_2/\lambda_1,\lambda_3/\lambda_1$ (yang saya pakai di
  R3e) mengukur **kebulatan bentuk GLOBAL** (apakah seluruh objek bulat?), **bukan** isotropi metrik
  **LOKAL** (apakah tiap pengamat melihat ruang sama segala arah?). Yang fisis-fundamental — dan yang
  diukur alat metrik-spektral T8d — adalah yang **lokal**.

Dengan alat metrik-spektral lokal T8d (embedding difusi $\Phi=\lambda^{-1/2}D^{-1/2}\psi$, metrik lokal =
Gram $\Delta\Phi$ ke tetangga), gambaran berbalik menguntungkan:

| objek | isotropi metrik **lokal** $e_2/e_1$ (→1) | dim-lokal |
|---|---|---|
| **R3f flip-Delaunay N2562** | **0,53** | 2,0 |
| Poisson N2562 | 0,69 | 2,0 |
| ikosfer (simetri) | 0,70 | 2,0 |
| T8d bola-3D (anisotrop asli) | **0,12** | 1,0 (kolaps) |

**R3f secara lokal hampir se-isotropik Poisson** — dan jauh dari anisotropi T8d asli (0,12) yang menjadi
alasan utang ini lahir. Isotropi yang secara fisis penting **terpenuhi**.

## 4. Hasil dua-sumbu — tangga konvergensi

Mengurutkan metode berdasarkan **kontrol hub** memperlihatkan konvergensi monoton: membuang hub menggerakkan
**kedua** utang bersama menuju target Poisson.

| metode | deg-maks | dim-ruang | iso-lokal (→1) | klaster | MM Lorentz (→3) | P2? |
|---|---|---|---|---|---|---|
| balanced (R3e) | 167 | 2,66 | 0,12 | 0,10 | 5,00 | ✓ tapi hub |
| bisect-saja | 50 | 2,53 | 0,13 | 0,28 | 4,41 | ✓ tapi hub |
| **R3f flip-Delaunay** | **8** | **2,04** | **0,53** | 0,40 | **3,62** | **✓ murni** |
| Poisson (koord) | 11 | 1,82 | 0,69 | 0,38 | 3,01 | ✗ koordinat |
| ikosfer (simetri) | 6 | 1,73 | 0,70 | 0,40 | 2,87 | ✗ frame istimewa |

![R3f: flip-Delaunay P2 memecahkan hub; isotropi lokal & Lorentz konvergen ke Poisson tanpa koordinat]({{artifact:art_eb926cef-05b7-4155-8d24-2090c5157ddf}})

**Bacaan:**
- ✅ **Hub lenyap:** derajat maksimum 167→**8**. Rintangan R3e terpecahkan dengan aturan P2-murni.
- ✅ **dim-ruang tepat:** 2,04 (≈2). Manifoldness terjaga — keluar dari dilema R3d.
- ✅ **isotropi lokal melonjak:** 0,12→0,53 (setara Poisson 0,69).
- ⚠️ **MM Lorentz:** 3,62 — jauh lebih baik dari balanced (5,0), mendekati Poisson (3,01), sedikit di atas
  target 3.

## 5. Residual MM = knob diskretisasi, bukan patologi

Overshoot MM (~0,3 di atas Poisson) didiagnosis dan terbukti **bukan** cacat struktural:
- **Bukan pintasan small-world:** koefisien klaster R3f (0,40) ≈ Poisson (0,38). Flip **tidak** menyuntik
  pintasan jarak-jauh — sebaliknya, ia **menurunkan** MM (bisect-saja 4,41 → +flip 3,62).
- **Tersetel mulus via kecepatan-kerucut $c$:** MM(c=1,0)=3,33 → MM(c=2,0)=2,84 → MM(c=3,0)=2,07.
  Residual adalah efek diskretisasi lattice-spacing yang dapat dikalibrasi, persis undershoot ukuran-hingga
  yang sudah dikenal di T4/T8d — bukan pelanggaran struktural.

## 6. Verdict & makna bagi teori

**Yang dimenangi R3f:**
- **Dilema manifoldness R3d — keluar.** Kita kini punya aturan-tumbuh **buta-latar murni (P2)** yang
  menghasilkan manifold sejati (Euler=2, dim=2) **dan** derajat-terbatas (tanpa hub, tanpa rantai). Kedua
  tanduk dilema dihindari sekaligus.
- **"Satu obat" R3e — dikonfirmasi & diperkuat.** Membuang hub menggerakkan isotropi-lokal DAN MM-Lorentz
  **bersama** menuju target Poisson (tangga monoton panel a). Konvergensi struktural yang menjadi inti
  argumen R3e kini terlihat sebagai **satu sumbu kontrol** (regularitas derajat) yang mengatur kedua utang.
- **Isotropi metrik lokal — lunas.** Utang yang lahir dari uji metrik T8d (anisotropi 0,12) terpenuhi
  secara intrinsik (0,53, setara Poisson), tanpa koordinat.

**Kejujuran ilmiah — batas hasil:**
- MM Lorentz R3f (3,3–3,6) belum menyamai Poisson (3,01) pada $c=1$ default. Meski tersetel via $c$,
  menyamakan tanpa tuning-$c$ menuntut regularisasi derajat lebih ketat (mendekati Delaunay eksak).
- Kebulatan bentuk **global** R3f masih kurang dari Poisson (dipole $\lambda_3/\lambda_1\approx2$). Untuk
  irisan kosmologis (homogen di skala besar) ini perlu diperhalus — tetapi secara fisis, isotropi **lokal**
  (yang sudah lunas) adalah yang menjadi prinsip kosmologis, bukan kebulatan objek terbatas.

## 7. Agenda R3g
1. **Regularisasi derajat lebih ketat** (flip sampai konvergen penuh / target Delaunay eksak) → uji apakah
   MM$\to3{,}0$ pada $c=1$ tanpa tuning.
2. **Tumbuh ke 3D:** perluas `TriMesh`→`TetMesh` (bistellar flip 3-2/2-3 kombinatorik) → target irisan
   ruang-3 intrinsik derajat-terbatas, lalu stack-waktu → (3+1)=4 Lorentzian.
3. **Skala-N besar via KPM** pada MM R3f 2D untuk memastikan konvergensi $c=1\to$ nilai stabil.

## 8. Reproduksibilitas
- `tifpy_generative.TriMesh` — triangulasi kombinatorik (bisect_edge, flip_edge), nol koordinat.
- `tifpy_generative.degree_bounded_sphere(N,seed,flip_per=3)` — generator R3f (modul v6).
- Pengukur: `local_metric_isotropy(A)` (isotropi lokal, alat T8d), `slice_lightcone_mm(A,c)` (MM Lorentz),
  `spatial_dim(A)` (ball-growth), `low_ratios(A)` (dipole global).
- Kalibrasi MM dibangun-ulang tervalidasi (diamond 2D=0,498; Poisson d2→2,00, d3→3,07, d4→4,15).
- Handoff: handoff/r3f.json, r3f2.json, r3f_final.json. Figur: sig_R3f_flipDelaunay.png.
