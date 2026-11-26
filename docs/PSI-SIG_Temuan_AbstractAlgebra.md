# Temuan dari *Abstract Algebra: Theory and Applications* (Judson) bagi Teori Idris

*Thomas W. Judson, buku-teks teori-grup/ring/field (525 hlm, LibreTexts/GNU-FDL).
Metode: peta-bab via grep-judul → grep-istilah-kunci lintas-teks → baca laman-inti →
verifikasi-CAEM tiap-klaim pada graf/kisi-nyata. Prioritas: pisahkan tegas **jangkar-baru**,
**konfirmasi**, **alat**, dan **konteks** — dan nyatakan lingkup-jujur apa yang buku ini TAK-sentuh.*

---

## Ringkasan eksekutif

Buku ini adalah teks **teori-grup abstrak diskret/hingga** (grup, aksi-grup, ring, field, Galois).
Berbeda dari ALAFF (yang memberi jangkar-operator-baru), nilai buku-ini bagi Teori Idris ada di
**sisi-simetri-diskret**: aksi-grup, cacah-orbit, dan restriksi-kisi. **Tak ada jangkar-fisis-baru
sekelas Gershgorin** — kontribusinya adalah **alat-cacah** yang bisa langsung dipakai dan **konteks
formal** untuk pilihan-kisi kita. Enam-temuan, terklasifikasi jujur:

| # | Temuan (Judson) | Bagi Teori Idris | Kelas |
|---|---|---|---|
| 1 | **Burnside's Counting Theorem** (Thm 14.3, p290) | alat-rigor cacah-konfigurasi-distinct modulo-simetri (ensembel CDT) | **ALAT-BARU** |
| 2 | **Orbit-Stabilizer Theorem** (Thm 14.1, p287) | jangkar **homogenitas-substrat** (aksi-transitif → tak-ada titik-istimewa) | **JANGKAR-BARU (lemah)** |
| 3 | **Restriksi-kristalografi** (Thm 12.2, p254–256) | konteks: mengapa kisi-periodik hanya boleh $n{\in}\{1,2,3,4,6\}$; 17/230 grup | **KONTEKS** |
| 4 | **Fund. Thm Finite Abelian Groups** (Thm 13.1, p265) | konfirmasi struktur grup-translasi $\cong\mathbb{Z}^d$ | KONFIRMASI |
| 5 | **Grup-Ortogonal $O(n)$** (§12.1, p247) | konfirmasi: isometri = penjaga-panjang (kaitan tensor-metrik) | KONFIRMASI |
| 6 | **Persamaan-Kelas / konjugasi $S_n$** (§14.2, p288) | konteks: kelas-konjugasi $S_n$ = partisi-integer (rep-permutasi) | KONTEKS |

**Kontribusi paling-praktis: #1 Burnside** — memberi cara-rigor menghitung banyaknya konfigurasi
substrat yang **benar-benar berbeda** (bukan sekadar hasil-relabel-simetri) — relevan bagi entropi/
cacah-status di ensembel-dinamik.

---

## 1. ALAT-BARU: Burnside's Counting Theorem — cacah-konfigurasi-distinct

**Judson Thm 14.3 (p290–292).** Jumlah orbit (kelas-ekuivalensi) dari aksi-grup $G$ pada himpunan $X$:
$$\#\text{orbit}=\frac{1}{|G|}\sum_{g\in G}|X^g|,\qquad X^g=\{x:gx=x\}\ \text{(titik-tetap }g).$$
Rata-rata banyaknya-titik-tetap atas semua-elemen-grup = banyaknya-konfigurasi-tak-ekuivalen.

**Bagi teori.** Substrat-SIG punya simetri-translasi (kisi-torus). Banyak-pertanyaan-fisis menuntut
cacah **konfigurasi yang berbeda secara-fisis** — dua-konfigurasi yang hanya beda-oleh-translasi
adalah **status-fisis-sama**, tak boleh dihitung-dua-kali. Burnside memberi rumus-tertutup untuk itu.
Relevan langsung bagi:
- **Entropi-konfigurasi** ensembel-dinamik (cacah mikrostatus-distinct → $S=\ln W$).
- **Program-CDT**: saat menimbang $e^{-S}$ atas konfigurasi, bobot harus per-**orbit**, bukan per-labeling.

**Verifikasi-CAEM (kisi-nyata).** Pewarnaan $q$-warna simpul torus-4×4 modulo grup-translasi $\mathbb Z_4{\times}\mathbb Z_4$ (order-16):
- $q=2$: rumus-Burnside $=4156$; **brute-force enumerasi $2^{16}=65536$ → $4156$ kelas → COCOK-EKSAK ✓**
- $q=3$: $=2{.}691{.}711$ konfigurasi-distinct.

Kecocokan-eksak brute-force adalah validasi-kuat: rumus-Burnside memberi angka-benar pada kisi-kita.

---

## 2. JANGKAR-BARU (lemah): Orbit-Stabilizer → homogenitas-substrat

**Judson Thm 14.1 (p287).** Untuk aksi-grup $G$ pada $X$ dan $x\in X$:
$$|G|=|O_x|\cdot|G_x|,\qquad O_x=\text{orbit},\ G_x=\text{stabilizer}.$$

**Bagi teori.** Ini menjangkar sifat-fondasional yang selama-ini kita **asumsikan**: **substrat-SIG
homogen** — tak-ada simpul-istimewa. Buktinya via orbit-stabilizer: grup-translasi kisi-torus bekerja
**transitif** (satu-orbit meliputi seluruh-simpul), sehingga setiap-simpul setara. Ini yang membuat
"dimensi-spektral" dan besaran-lokal lain **tak bergantung pilihan-simpul-acuan**.

**Verifikasi-CAEM.** Torus-4×4: $|G|=16$ (translasi), orbit simpul-$(0,0)$ = seluruh $16$ simpul,
stabilizer $=1$ (hanya-identitas). $16=16\times1$ ✓; transitivitas-penuh → homogenitas-terbukti.

**Mengapa "lemah".** Homogenitas sudah-implisit dalam konstruksi-kisi-reguler; orbit-stabilizer
**memformalkannya** menjadi konsekuensi-teorema, bukan menemukan-fakta-baru. Naik-status:
asumsi-desain → teorema-grup. Nilai-nyata tapi terbatas.

---

## 3. KONTEKS: Restriksi-kristalografi — mengapa kisi hanya $n\in\{1,2,3,4,6\}$

**Judson Thm 12.2 (p254–256).** Point-group kisi-periodik-2D hanya boleh $\mathbb Z_n$ atau $D_n$ dengan
$n\in\{1,2,3,4,6\}$. Ada **tepat 17 wallpaper-group** (2D) dan **230 space-group** (3D); Bieberbach
(1910) membuktikan grup-kristalografi hingga di setiap-dimensi.

**Bagi teori.** Ini **konteks-penting** untuk pilihan-kisi-Kuhn kita. Alasan-fundamental: matriks-rotasi
kisi harus berjejak-bulat, dan jejak $=2\cos(2\pi/n)$ → hanya integer untuk $n\in\{1,2,3,4,6\}$.
**Konsekuensi:** kisi-periodik kita **tak-mungkin** punya simetri-5-lipat/7-lipat — bukan pilihan-kita,
tapi keharusan-teorema. Ini menjelaskan mengapa substrat-diskret-periodik punya himpunan-simetri
terbatas-dan-terklasifikasi.

**Verifikasi-CAEM.** $2\cos(2\pi/n)\in\mathbb Z$: $n=1{\to}+2$, $n=2{\to}-2$, $n=3{\to}-1$,
$n=4{\to}0$, $n=6{\to}+1$ (semua-bulat ✓); $n=5{\to}0{,}618$, $n=7{\to}1{,}247$, $n=8{\to}1{,}414$
(tak-bulat → **terlarang** ✓).

**Batas-jujur:** ini **konteks** — ia membatasi-ruang-simetri-kisi, tapi **tak** memilih dimensi-4 atau
menurunkan besaran-fisis. Berguna untuk memahami-batasan, bukan sebagai prediksi.

---

## 4. KONFIRMASI: Fund. Thm Finite Abelian Groups — grup-translasi $\cong\mathbb{Z}^d$

**Judson Thm 13.1 (p265).** Setiap grup-abelian-hingga isomorfik ke hasil-kali-langsung grup-siklik
orde-pangkat-prima; setiap grup-translasi kisi-$n$D isomorfik ke $\mathbb Z^n$.

**Bagi teori.** **Konfirmasi** bahwa grup-translasi kisi-torus-4D kita adalah
$\mathbb Z_L{\times}\mathbb Z_L{\times}\mathbb Z_L{\times}\mathbb Z_L$ — struktur yang sudah-kita-pakai.
Memberi rujukan-baku bahwa dekomposisi-mode-Fourier pada torus (yang KPM & analisis-spektral andalkan)
bersandar pada struktur-grup-abelian yang terklasifikasi-penuh. **Bukan-baru**; melandasi yang-ada.

---

## 5. KONFIRMASI: Grup-Ortogonal $O(n)$ — isometri = penjaga-panjang

**Judson §12.1 (p247).** Matriks-ortogonal ($Q^\top Q=I$) adalah **tepat** matriks penjaga-panjang-vektor
(dan penjaga-inner-product); kolom-ortonormal; $\det=\pm1$.

**Bagi teori.** **Konfirmasi** kaitan isometri↔tensor-metrik (§4.28, Sylvester/Lema-6). Transformasi
yang melestarikan panjang = ortogonal; transformasi yang melestarikan **signature-Lorentzian** =
grup-Lorentz $O(1,3)$ (analog-ortogonal untuk metrik-tak-definit). Judson memberi versi-Euclidean-baku
$O(n)$ — landasan-elementer sebelum generalisasi-Lorentzian. Melengkapi konteks Lema-6. **Bukan-baru.**

---

## 6. KONTEKS: Persamaan-Kelas / konjugasi $S_n$ = partisi-integer

**Judson §14.2 (p288).** Kelas-konjugasi grup-simetri $S_n$ berkorespondensi satu-satu dengan
**partisi-integer** $n$ (struktur-siklus). Persamaan-kelas: $|G|=|Z(G)|+\sum[G:C(g_i)]$.

**Bagi teori.** **Konteks** bagi Lema-7 (Fadell–Neuwirth, statistik-pertukaran). Rep-1D grup-$S_n$
(boson/fermion) datang dari struktur-konjugasi-nya; kelas-konjugasi=partisi menjelaskan-mengapa hanya
ada dua rep-1D (trivial + tanda). Menambah-kedalaman argumen-anyon-absen tanpa mengubah kesimpulan.
**Konteks-pendukung.**

---

## Kesimpulan & lingkup-jujur

- **Paling-praktis (#1 Burnside):** alat-rigor cacah-konfigurasi-distinct — langsung-berguna bagi
  entropi-konfigurasi & bobot-$e^{-S}$ ensembel-CDT. Tervalidasi eksak (brute-force $q{=}2$).
- **#2 Orbit-Stabilizer:** menaikkan homogenitas-substrat dari asumsi → teorema (jangkar-lemah).
- **#3–#6:** konteks (restriksi-kisi, konjugasi-$S_n$) & konfirmasi (grup-translasi, $O(n)$) — memperkokoh
  yang-ada, bukan temuan-baru.

**Lingkup-jujur — apa yang buku-ini TAK-sentuh (kritis):**
- **Tak-ada grup-Lie-kontinu** (SU(2), SU(3), U(1)) — buku ini murni **grup-diskret/hingga**. Jadi ia
  **TAK** menjangkar sisi-**gauge-kontinu** Model-Standar kita (§SU(3)/SU(2)). Itu butuh teks-grup-Lie
  terpisah.
- **Tak-ada oktonion / grup-eksepsional** bermakna → tak-menyentuh rute-generasi-oktonion (G3).
- **Tak-ada teori-representasi-kontinu, tak-ada Perron–Frobenius, tak-ada konvergensi-spektral** → tak
  menyentuh utang-$d_\infty$ (T2).

**Perbandingan dengan ALAFF:** ALAFF memberi **jangkar-operator-baru** (Gershgorin+PSD untuk $[0,2]$);
Judson memberi **alat-cacah + konteks-simetri**. Keduanya memperkaya, tapi ALAFF lebih-langsung-menambah
fondasi; Judson lebih-melengkapi-metodologi & konteks.

**Usulan tindak-lanjut:** #1 Burnside layak masuk **bab-metodologi tifpy** sebagai alat-cacah-orbit resmi
(saat kita menimbang ensembel-konfigurasi); #2 orbit-stabilizer layak jadi **catatan-jangkar homogenitas**
di §fondasi. Sisanya konteks-rujukan. Menunggu keputusan.

*Diverifikasi-CAEM pada kisi-nyata (Burnside $q{=}2$ cocok brute-force $4156$; orbit-stabilizer torus
$16{=}16{\times}1$; restriksi-kristalografi $2\cos(2\pi/n)$). Judson, Abstract Algebra (LibreTexts,
GNU-FDL); kebaruan = penerapan Burnside/orbit-stabilizer sebagai alat-cacah-konfigurasi & jangkar-
homogenitas substrat-SIG.*