# R3d — Kelahiran Lorentzian dari orde buta-latar: dilema manifoldness
### Transitive percolation degenerat ke rantai; yang hilang = struktur kerucut, bukan orde

**Status:** 🔴 kelahiran konstruktif GAGAL terdiagnosis (percolation → rantai)
• ✅ dilema manifoldness terlokalisasi presisi • ✅ jalan keluar R3e terspesifikasi
**Prinsip:** tanpa ad-hoc — determinisme via seed (keacakan EPISTEMIK, P4); nol koordinat diuji tegas.
**Rujukan:** R3c (dinamika gelombang), R3b (kerucut cahaya), Fase B (Kleitman–Rothschild), Ikhtisar §7-8.

---

## 1. Tugas & tegangan fundamental
R3d menyerang utang terberat: **melahirkan** struktur Lorentzian dari **satu aturan-tumbuh
buta-latar** (bukan merakit seperti uji tumpukan, bukan memasang kerucut di atas irisan seperti R3b/R3c).

**Tegangan yang harus diselesaikan:**
- Invariansi Lorentz menuntut statistik **Poisson** (teorema: sprinkling Poisson satu-satunya
  proses titik invarian-Lorentz; keteraturan memilih kerangka istimewa — akar undershoot R3b).
- P4 menuntut **determinisme**.

**Resolusi (dari P4 sendiri):** keacakan P4 bersifat **epistemik, bukan ontik**. Aturan deterministik
ber-*seed* (PRNG) yang menghasilkan statistik seperti-Poisson memenuhi P4 **dan** invariansi Lorentz.
Tak ada konflik.

## 2. Kandidat: transitive percolation (CSG Rideout–Sorkin paling sederhana)
Elemen $0\ldots N{-}1$ (orde-lahir). Untuk $i<j$, relasi langsung $i\to j$ dgn probabilitas $p$
(PRNG ber-seed = deterministik). Transitive closure → orde parsial. Sifat:
- ✅ **Nol koordinat** (P2 penuh) — hanya orde.
- ✅ **Deterministik** (P4) via seed.
- ✅ **Label-invariant** = kovariansi urutan-tumbuh (P3-KV).
- Mengikat Fase B + R3b + R3c: kasus uji paling murni "orde informasi → geometri".

## 3. Tongkat ukur (tervalidasi ground-truth)
Kalibrasi diamond Poisson (identik R3): $f(d{=}2,3,4,5)=0{,}4996 / 0{,}2272 / 0{,}1039 / 0{,}0395$.
Dua estimator independen divalidasi pada Poisson:
- **Myrheim–Meyer** $d_{MM}$: 2D→2,02, 3D→2,95, 4D→4,02 ✅ (absolut, penentu).
- **Skala tinggi-rantai** $L\sim N^{1/d}$: bias-rendah pd $N$ kecil → dipakai sbg cek **relatif**.
- **Diskriminan manifold:** rasio tinggi-rantai / $\sqrt{|I|}$. Poisson: 2D→0,73, 3D→0,42, 4D→0,29
  (semua $O(1)$, dalam "pita manifold").

## 4. Hasil — percolation degenerat ke rantai
Sweep $p$ pada $N=1500$:

| $p$ | $|I|$ | $d_{MM}$ | tinggi-rantai | tinggi/$\sqrt{|I|}$ |
|---|---|---|---|---|
| 0,02 | 1212 | 2,00 | 62 | **1,88** |
| 0,08 | 1461 | 2,00 | 206 | **5,36** |
| 0,30 | 1494 | 2,00 | 588 | **15,24** |

- $d_{MM}=2{,}00$ untuk **semua** $p$ — persis tanda degenerasi R3 (bacaan palsu, terlepas struktur).
- tinggi/$\sqrt{|I|}$ **meledak** 1,88→15,24 (Poisson 2D hanya 0,73) → **RANTAI**, bukan manifold.
- fraksi-terurut seluruh-himpunan $=0{,}99$ (orde nyaris-total = rantai).

**Vonis:** transitive percolation — aturan buta-latar termurni — **GAGAL** melahirkan manifold.
Ini bukan bug; ini **masalah manifoldness** klasik causal set theory, dan **wajah lain dari
Kleitman–Rothschild** (Fase B): orde parsial *khas* bukan geometri.

## 5. Penajam diagnosis — apa persisnya yang hilang?
Kontras kritis: **random $d$-order** (tiap elemen dpt $d$ label kerucut-cahaya acak; $i\prec j$ iff
SEMUA label naik). Teorema: $d{=}2$ = kausalitas Minkowski 2D eksak.

| sumber | $d_{MM}$ | tinggi/$\sqrt{|I|}$ | vonis | P2? |
|---|---|---|---|---|
| random 2-order | 2,05 | 0,59 | MANIFOLD ✓ | pakai 2 koord |
| random 3-order | 2,93 | 0,39 | MANIFOLD ✓ | pakai 3 koord |
| random 4-order | 3,81 | 0,30 | MANIFOLD ✓ | pakai 4 koord |
| percolation | 2,00 | 5,36 | rantai ✗ | buta-latar ✓ |

**Lokalisasi presisi:** random $d$-order MEMBACA dimensi benar (2,3,4) & manifold — bedanya dari
percolation hanyalah $d$ **koordinat kerucut-cahaya intrinsik**. Maka yang hilang dari orde-murni
buta-latar adalah **STRUKTUR KERUCUT** ($d$ arah cahaya bebas), **bukan orde**. Orde saja → rantai;
orde + kerucut → manifold.

## 6. Dilema manifoldness (hasil konseptual inti R3d)
Dua tanduk, masing-masing melanggar satu keinginan:
- **Orde murni** (percolation): ✅ P2 penuh, ✅ P4 — TAPI ✗ rantai (bukan manifold).
- **Orde + koordinat** (random $d$-order): ✅ manifold, ✅ P4 — TAPI ✗ pakai $d$ koordinat (langgar P2).

Ini garpu tajam: manifoldness Lorentzian **menuntut** struktur kerucut $d$-arah, sementara P2 murni
**melarang** koordinat. R3d membuktikan keduanya tak bisa dipenuhi oleh orde-total-berprob sederhana.

## 7. Jalan keluar (R3e) — sudah tersedia dari hasil kita sendiri
Dilema §6 **larut** bila struktur kerucut lahir **intrinsik** (bukan dari koordinat tertempel):
1. **Irisan-ruang intrinsik tak-teratur** — T8d sudah melahirkan bola-3D buta-latar; buat ia
   **tak-teratur** (pembelahan-muka stokastik ber-seed = Poisson-like, P4 epistemik) agar
   invarian-Lorentz (obati undershoot R3b§3).
2. **Kerucut cahaya emergen antar-irisan** — R3b sudah memberi relasi kerucut via **jarak-graf
   intrinsik** ($d_{\text{graf}}\le c\Delta\tau$), nol koordinat.
3. **Gabungkan:** irisan-intrinsik-takteratur $\times$ kerucut-jarak-graf = manifold Lorentzian
   **tanpa** koordinat. Ini menutup dilema: "kerucut" bukan koordinat tertempel, melainkan
   struktur-tetangga intrinsik irisan yang tumbuh.

Yakni: R3d membuktikan orde-total-murni tak cukup; jalan keluarnya **bukan** menyerah pada P2,
melainkan **membangun kerucut dari struktur intrinsik** (yang sudah terbukti ada di T8d+R3b).

## 8. Verdict jujur — sudahkah menyeberang (konstruktif)?
- 🔴 **Belum.** Aturan buta-latar termurni (percolation) degenerat ke rantai; kelahiran
  manifold Lorentzian dari orde-total sederhana **gagal**.
- ✅ **Diagnosis presisi** (senapas T5–T7, R3): yang hilang = struktur kerucut $d$-arah, bukan orde;
  dilema manifoldness terlokalisasi (§6).
- ✅ **Jalan keluar konkret & memakai hasil sendiri** (T8d irisan intrinsik + R3b kerucut jarak-graf).
- **NOL ad-hoc:** determinisme epistemik (P4), tongkat ukur ground-truth, koordinat diuji-tolak eksplisit.

**Posisi di jembatan:** R3c mencapai penyeberangan *logis* (kerucut ⇒ gelombang). R3d menguji
penyeberangan *konstruktif* dari orde-murni dan menemukannya **gagal secara terdiagnosis** — memberi
tahu persis bahan yang kurang (kerucut intrinsik) dan dari mana mengambilnya (T8d+R3b). Jurang
menyempit lagi: dari "aturan apa?" ke "rakit T8d-takteratur + kerucut-R3b" (R3e).

## 9. Reproduksibilitas
- `transitive_percolation(N,p,seed)` — CSG termurni (orde murni, buta-latar, deterministik).
- `random_d_order(d,N,seed)` — kontras kerucut-cahaya (manifold, pakai koordinat).
- `sprinkle_diamond(d,N,seed)` — ground-truth Minkowski (metrik −+..+ langsung).
- Estimator: `mm_dim` (Myrheim–Meyer, kalibrasi diamond), `longest_chain` (tinggi poset),
  diskriminan tinggi/$\sqrt{|I|}$.
- Figur: sig_R3d_manifoldness.png (a=diskriminan manifold vs rantai, b=dilema manifoldness + jalan keluar).
