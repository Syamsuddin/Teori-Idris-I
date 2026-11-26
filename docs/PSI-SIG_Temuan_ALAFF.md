# Temuan dari *Advanced Linear Algebra: Foundations to Frontiers* (ALAFF) bagi Teori Idris

*Robert van de Geijn & Maggie Myers, UT Austin — buku aljabar-linier-numerik (643 hlm).
Metode: baca daftar-isi → grep istilah-kunci lintas-teks → baca laman-relevan → verifikasi-CAEM
tiap klaim pada graf-nyata. Prioritas: pisahkan tegas **jangkar-teorema-baru**, **konfirmasi
hasil-ada**, dan **alat-metodologis** — tak ada klaim melebihi yang terbukti.*

---

## Ringkasan eksekutif

Buku ini adalah teks **aljabar-linier-numerik terapan** (SVD, QR, eigenvalue, sistem-sparse), bukan
fisika. Nilainya bagi Teori Idris ada di **fondasi-operator** $L_{\mathrm{sym}}$ dan **metodologi
komputasi** tifpy/KPM — bukan pada klaim-fisis-baru. Tujuh-temuan, satu-kelas per-nilai:

| # | Temuan (ALAFF) | Bagi Teori Idris | Kelas |
|---|---|---|---|
| 1 | **Gershgorin Disk Theorem** (Thm 9.2.1.4, p353) | jangkar-elementer **KEDUA** batas $[0,2]$ (kisi-reguler) | **JANGKAR-BARU** |
| 2 | **HPD/SPD + bentuk-kuadrat** (§5.4.1, p229) | batas-bawah $\lambda\ge0$ elementer (Dirichlet $\ge0$) | **JANGKAR-BARU** |
| 3 | **Spectral Decomposition Thm** (Thm 9.2.4.6, p362) | rujukan-buku-teks **kedua** utk Lema-1 (di samping Knill) | KONFIRMASI |
| 4 | **Rayleigh quotient + Power Method** (§9.3, p367–380) | landasan-formal ekstraksi eigen-dominan tifpy | ALAT |
| 5 | **Krylov subspace + CG** (§8.3.4, p337–379) | rute-efisiensi alternatif KPM utk $N$-besar sparse | ALAT |
| 6 | **Reduksi-tridiagonal + QR** (§10.3, p401) | mengapa spektrum-penuh $O(N^3)$ mahal → KPM dipilih | ALAT |
| 7 | **SVD ↔ Spectral link** $B{=}A^HA$ (§11.1.1, p425) | jembatan formal effective-rank/RankMe (riset-ML) | KONFIRMASI |

**Kontribusi paling-bernilai (baru & tervalidasi): #1+#2** — batas $[0,2]$ operator $L_{\mathrm{sym}}$
kini punya **jangkar-elementer kedua** yang bekerja justru karena substrat-SIG memakai kisi-**reguler**.

---

## 1+2. JANGKAR-BARU: batas $[0,2]$ dari Gershgorin + PSD (kisi-reguler)

**Latar.** Lema-3 (§3.2c, pemetaan-A) menjangkar $\Lambda(L_{\mathrm{sym}})\subset[0,2]$ via Chung
(1997) — berlaku **umum** untuk semua graf. ALAFF memberi **jangkar-elementer kedua** yang berlaku
khusus untuk kisi-**reguler** (torus-4-Kuhn kita), dan pembuktiannya jauh-lebih-dasar.

**Batas-ATAS $\lambda\le2$ — Gershgorin (Thm 9.2.1.4).** Nilai-eigen setiap matriks terkurung di
gabungan cakram, tiap cakram berpusat di elemen-diagonal $\alpha_{ii}$ dengan jari-jari
$\rho_i=\sum_{j\ne i}|\alpha_{ij}|$. Untuk $L_{\mathrm{sym}}$ pada graf-**reguler** derajat-$d$:
diagonal $=1$ (pusat), tiap elemen-luar-diagonal $=1/d$ dan ada $d$ tetangga → jari-jari
$=d\cdot(1/d)=1$. Cakram: $|z-1|\le1$ → $\Lambda\subset[0,2]$ **persis**, dari aritmetika-satu-baris.

**Batas-BAWAH $\lambda\ge0$ — PSD/bentuk-kuadrat (§5.4.1 HPD).** $L_{\mathrm{sym}}$ adalah matriks
**simetris-positif-semidefinit** karena bentuk-kuadratnya adalah jumlah-Dirichlet tak-negatif:
$$x^{\top}L_{\mathrm{sym}}x=\tfrac12\sum_{ij}w_{ij}\Big(\tfrac{x_i}{\sqrt{d_i}}-\tfrac{x_j}{\sqrt{d_j}}\Big)^2\ge0.$$
Matriks PSD punya semua $\lambda\ge0$ (definisi HPD §5.4.1). Batas-bawah $0$ elementer.

**Verifikasi-CAEM (graf-nyata).**
- Graf-reguler: cincin-C8 → eigen $[0{,}000,\,2{,}000]$; torus-4×4 → $[0{,}000,\,2{,}000]$; $K_5$ → $[0{,}000,\,1{,}250]$ (semua di-dalam cakram-Gershgorin $[0,2]$).
- PSD: 5.000 vektor-acak → $x^{\top}L x/\|x\|^2\ge0{,}264$ (acak-reguler), $\ge0{,}376$ (torus); $\lambda_{\min}$ sejati $\sim10^{-16}$ (nol-mesin). ✓

**Nilai bagi teori.** Batas $[0,2]$ adalah jangkar-**paling-load-bearing** (menopang Lieb–Robinson
§4.35b, Mandelstam–Tamm §4.35a, KPM-skalabel §3.3d). Kini ia punya **dua-bukti-independen**: Chung
(umum) dan Gershgorin+PSD (elementer, kisi-reguler). Untuk substrat-SIG yang memang selalu-reguler,
bukti-elementer ini lebih-transparan dan lebih-mudah-diajarkan. **Batas-kejujuran:** Gershgorin
memberi $[0,2]$ *bersih* hanya untuk graf-reguler; untuk graf tak-reguler cakram melebar (pusat tetap
1 tapi jari-jari bisa $\ne1$), sehingga Chung tetap-diperlukan sebagai jangkar-umum. Ini **melengkapi**,
bukan menggantikan, Lema-3.

---

## 3. KONFIRMASI: Spectral Decomposition Theorem — rujukan kedua untuk Lema-1

**ALAFF Thm 9.2.4.6 (p362).** Matriks Hermitian $A$ punya dekomposisi $A=QDQ^H$ dengan $Q$ uniter dan
$D$ **diagonal-real**. Bukti-ringkasnya elegan: dari Schur $A=QUQ^H$, sifat-Hermitian memaksa $U$
Hermitian; matriks-segitiga yang Hermitian **wajib diagonal**; dan diagonal-Hermitian **wajib real**.

**Bagi teori.** Ini **persis Lema-1** (§3.2b) yang selama-ini bersandar pada Knill (Lecture 35). ALAFF
memberi **rujukan-buku-teks kedua** dengan bukti yang berbeda-jalan (via Schur, bukan via teorema-
spektral-langsung). Nilai: memperkuat penjangkaran Lema-1 dengan sumber-independen — eigen-real
$L_{\mathrm{sym}}$ bukan hanya "kata-Knill" tapi hasil-baku lintas-teks-standar. **Bukan temuan-baru**;
memperkokoh yang-ada.

---

## 4. ALAT: Rayleigh quotient + Power Method — landasan ekstraksi-eigen tifpy

**ALAFF §9.3 (p367–380).** *Rayleigh quotient* $\rho(x)=x^HAx/x^Hx$ memberi aproksimasi-nilai-eigen
dari aproksimasi-vektor-eigen; *Power Method* mengiterasi $v\leftarrow Av/\|Av\|$ untuk menemukan
eigen-dominan. *Rayleigh Quotient Iteration* mencapai konvergensi **kubik untuk matriks-Hermitian**
(tiap-iterasi melipat-tiga digit-benar). *Shift-spektrum* (Lema 9.3.4.1): $A-\rho I$ menggeser seluruh
spektrum sebesar $\rho$.

**Bagi teori.** Ini **landasan-formal** metode yang sudah tifpy pakai untuk mengekstrak nilai-eigen
tanpa diagonalisasi-penuh. Rayleigh-quotient adalah cara-baku menghitung $\lambda$ dari vektor-uji —
persis yang dibutuhkan dalam estimasi dimensi-spektral. Konvergensi-kubik-Hermitian menjelaskan
**mengapa** operator-Hermitian kita menguntungkan secara-komputasi. **Alat-metodologis**, bukan
klaim-fisis; layak disebut di bab-metodologi tifpy.

---

## 5. ALAT: Krylov subspace + Conjugate Gradient — rute-efisiensi sparse

**ALAFF §8.3.4 (p337–379).** Ruang-Krylov $\mathcal{K}_k(A,b)=\mathrm{Span}(b,Ab,\dots,A^{k-1}b)$;
Conjugate Gradient menyelesaikan sistem-SPD-sparse dengan residual saling-ortogonal, konvergen dalam
$\le n$ iterasi (aritmetika-eksak) tapi praktis jauh-lebih-cepat. Biaya per-iterasi $O(m)$ untuk
matriks-sparse.

**Bagi teori.** Substrat-SIG menghasilkan operator-**sparse** (tiap-simpul hanya terhubung ke
tetangga-lokal). Krylov/CG adalah keluarga-metode yang mengeksploitasi ini — **rute-alternatif** di
samping KPM untuk kalkulasi $N$-besar. Relevan bagi utang-L=24: kalau KPM mentok, metode-Lanczos
(Krylov-Hermitian) bisa memberi spektrum-tepi ($\lambda_{\min},\lambda_{\max}$) dengan biaya-$O(N)$.
**Alat-metodologis** — jalur-cadangan komputasi, bukan hasil-baru.

---

## 6. ALAT: Reduksi-tridiagonal + QR — mengapa KPM dipilih

**ALAFF §10.3 (p401).** Diagonalisasi-penuh matriks-Hermitian: reduksi-ke-tridiagonal via
transformasi-Householder ($O(m^3)$) lalu QR-tridiagonal ($O(m)$/iterasi). Total $O(m^3)$ untuk
spektrum-penuh — "salah-satu algoritma terpenting abad-20".

**Bagi teori.** Ini menjelaskan **trade-off** yang mendorong pilihan-KPM. Untuk $N=160.000$ (L=20),
$O(N^3)\sim4\times10^{15}$ operasi — **tak-terjangkau**. KPM (Kernel Polynomial Method) menghindari
diagonalisasi-penuh dengan mengestimasi *densitas-keadaan* via ekspansi-Chebyshev pada rentang-apriori
$[0,2]$ (justru batas dari #1!). Jadi #1 dan #6 **bertaut**: batas-$[0,2]$ yang membuat KPM skalabel
adalah batas-yang-sama yang Gershgorin jangkarkan. **Alat** — mempertegas justifikasi-metodologi
yang-ada.

---

## 7. KONFIRMASI: SVD ↔ Spectral link — jembatan effective-rank

**ALAFF §11.1.1 (p425).** SVD dari $A$ tertaut ke dekomposisi-spektral $B=A^HA$: nilai-singular
$\sigma_i$ dari $A$ = akar nilai-eigen $\lambda_i$ dari $A^HA$; vektor-singular-kanan = vektor-eigen
$A^HA$.

**Bagi teori.** Ini **melandasi** identitas riset-ML yang sudah ditemukan: $\exp(S(\rho))$ cara-Driston
= *effective-rank* pada spektrum-$\sigma^2$ = RankMe. Link SVD↔spektral adalah jembatan-formal antara
representasi-singular (yang RankMe pakai) dan representasi-spektral (yang entropi-Driston pakai) —
keduanya **objek-sama** lewat $B=A^HA$. Memperkuat konsistensi diagnosis-effective-dimension pada
GPT-2. **Konfirmasi** jembatan-yang-sudah-dipakai, memberi rujukan-buku-teks.

---

## Kesimpulan

- **Kontribusi-inti (baru & tervalidasi): #1+#2** — batas $[0,2]$ dapat **jangkar-elementer kedua**
  (Gershgorin+PSD) yang bekerja karena kisi-SIG reguler; melengkapi Chung (Lema-3) dengan bukti yang
  lebih-transparan untuk kasus-substrat-kita.
- **#3, #7** memperkuat penjangkaran yang-ada (Lema-1; effective-rank) dengan rujukan-buku-teks kedua.
- **#4, #5, #6** adalah alat-metodologi tifpy — melandasi ekstraksi-eigen (Rayleigh/Power),
  menyediakan rute-sparse alternatif (Krylov/CG/Lanczos), dan menjelaskan pilihan-KPM (trade-off
  $O(N^3)$).
- **Yang TAK-ada di buku ini:** Perron–Frobenius (Lema-2 tetap bersandar Knill), Courant–Fischer/min-max,
  Weyl, teorema-interlacing. Jadi buku ini **tak** menjangkar konvergensi-$d_\infty$ (utang-terbuka T2).

**Usulan tindak-lanjut:** jahit #1+#2 sebagai catatan-jangkar-elementer di §3.2c (memperkaya Lema-3
dengan "untuk kisi-reguler, batas-atas juga elementer via Gershgorin; batas-bawah via PSD-Dirichlet"),
dan sebut #4–#6 di bab-metodologi tifpy sebagai rujukan-formal algoritma-eigen. Menunggu keputusan.

*Diverifikasi-CAEM pada graf-nyata (Gershgorin+PSD pada cincin/torus/$K_5$; bentuk-kuadrat 5000-acak).
ALAFF adalah teks-baku aljabar-linier-numerik [van de Geijn & Myers, UT Austin]; kebaruan =
penerapan Gershgorin+PSD sebagai jangkar-elementer-kedua batas-$[0,2]$ khusus substrat-kisi-reguler.*