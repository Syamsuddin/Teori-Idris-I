# Penurunan Prinsip Ketidakpastian Heisenberg dari Graf Informasi Spektral (SIG)
### Metode Analitik-Derivatif Berpandu-Komputasi (CAEM)

*Makalah internal Teori Idris — ranah kuantum. Operator $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$, konvensi $\hbar{=}1$, $a{=}\ell_P$.*

---

## Abstrak

Kami menurunkan prinsip ketidakpastian Heisenberg $\Delta X\,\Delta P\ge\hbar/2$ dari struktur Graf Informasi Spektral (SIG), tanpa mengandaikan aksioma mekanika-kuantum. Pada graf-lingkaran $C_N$ (SIG-1D dengan simetri-translasi), operator posisi $X$ dan momentum $P$ lahir langsung dari matriks-adjacency: $X$ dari label-simpul, $P$ dari bagian-**antisimetrik** matriks-geser $S{-}S^\dagger$, dan Laplacian $L_{\rm sym}$ dari bagian-**simetrik** $S{+}S^\dagger$. Hasil-inti adalah **identitas-komutator eksak**
$$[X,P]=i\hbar\,(I-L_{\rm sym}),$$
yang kami buktikan secara-analitik (galat mesin $10^{-16}$ pada verifikasi-komputasi). Dari identitas ini: (i) pertidaksamaan Robertson–Schrödinger berlaku otomatis karena Hermitisitas (dijamin Lema-1/teorema-spektral); (ii) Heisenberg-baku $\hbar/2$ pulih **eksak** pada limit gelombang-panjang $\langle L_{\rm sym}\rangle\to0$; (iii) koreksi skala-Planck (tipe-GUP) $\propto(\ell_P/\lambda)^2$ terhitung, tetapi bertanda-**minus** — berbeda dari GUP-teori-dawai bertanda-plus; (iv) spektrum-momentum terbatas $\pm\hbar/\ell_P$ menghasilkan panjang-minimal. Sebagai bonus, identitas ini menyelesaikan paradoks-Wielandt (kemustahilan $[X,P]{=}i\hbar I$ di dimensi-hingga) secara-alami. Kami nyatakan jujur tiga-batas: $\hbar$ tidak diturunkan (kalibrasi), tanda-koreksi berbeda dari dawai, dan hasil ini masih SIG-1D.

---

## 1. Pendahuluan

### 1.1 Masalah

Prinsip ketidakpastian adalah tulang-punggung mekanika-kuantum, biasanya **dipostulatkan** lewat relasi-komutasi-kanonik (CCR) $[\hat x,\hat p]=i\hbar$. Sebuah teori-informasi-fundamental yang mengklaim ruang-waktu dan materi emergen harus mampu **menurunkan** relasi-ketidakpastian dari substrat-informasinya, bukan mengandaikannya. Makalah ini menunjukkan bahwa SIG melakukannya untuk kasus-terbersih (1D bersimetri-translasi), dan — yang lebih penting secara-ilmiah — memetakan dengan-tepat batas antara *yang-diturunkan* dan *yang-tidak*.

### 1.2 Metode: CAEM (Computer-Assisted / Experimental Mathematics)

Sesuai metodologi-inti Teori Idris: uji-komputasi memberi **arah dan bukti-awal**, lalu **derivasi-analitik** mengangkat temuan ke status-teorema. Setiap identitas di §3–§6 diturunkan-tangan dan **diverifikasi-eksak** secara-numerik (dilaporkan di §7). Ini bukan "cocok-kurva": angka-numerik hanya mengonfirmasi apa yang sudah dibuktikan secara-aljabar.

### 1.3 Posisi dalam kerangka

Konstruksi bersandar pada **Lema-1** (teorema-spektral: operator-Hermitian bernilai-eigen-riil, menjamin ruang-Hilbert sah) dan **Lema-3** (Chung: spektrum $L_{\rm sym}\subset[0,2]$). Relasi-ketidakpastian belum pernah dibahas di makalah-utama; ini modul-baru pada ranah-kuantum.

---

## 2. Konstruksi operator dari struktur-graf

### 2.1 Graf-lingkaran dan matriks-geser

Ambil $C_N$: $N$ simpul pada lingkaran, jarak-kisi $a$, setiap simpul berderajat-2 (tetangga kiri-kanan). Definisikan **matriks-geser** $S$ oleh $(S\psi)_n=\psi_{n+1\bmod N}$. Maka $S$ **uniter** ($S^\dagger=S^{-1}$, terverifikasi $||\,|{\rm eigen}(S)|-1|\,||=10^{-14}$), dengan $(S^\dagger\psi)_n=\psi_{n-1\bmod N}$. Adjacency $A=S+S^\dagger$, derajat $D=2I$.

### 2.2 Tiga operator dari satu matriks-geser

Matriks-geser terurai menjadi bagian-Hermitian (simetrik) dan anti-Hermitian (antisimetrik):
$$\underbrace{\tfrac12(S+S^\dagger)}_{\text{simetrik}=\,\mathrm{Re}\,S}, \qquad \underbrace{\tfrac12(S-S^\dagger)}_{\text{antisimetrik}=\,i\,\mathrm{Im}\,S}.$$
Dari kedua-bagian ini lahir dua-observabel-fisik dan satu-operator-dinamik:

| Operator | Definisi | Asal-graf |
|---|---|---|
| **Posisi** $X$ | $(X\psi)_n=a\,n\,\psi_n$ | label-simpul (diagonal) |
| **Momentum** $P$ | $P=-\dfrac{i\hbar}{2a}(S-S^\dagger)$ | bagian-**antisimetrik** |
| **Laplacian** $L_{\rm sym}$ | $L_{\rm sym}=I-\dfrac12(S+S^\dagger)$ | bagian-**simetrik** |

Momentum dan Laplacian adalah **dua-wajah dari satu benda**: $P\propto\mathrm{Im}\,S$, $L_{\rm sym}\propto\mathrm{Re}\,S$. Inilah mengapa keduanya terikat oleh satu-identitas (§3).

### 2.3 Hermitisitas — dijamin Lema-1

$X$ riil-diagonal $\Rightarrow$ Hermitian. $(S-S^\dagger)^\dagger=S^\dagger-S=-(S-S^\dagger)$ anti-Hermitian, maka $-i(S-S^\dagger)$ Hermitian $\Rightarrow$ $P$ Hermitian. $S+S^\dagger$ Hermitian $\Rightarrow$ $L_{\rm sym}$ Hermitian. **Lema-1** kemudian menjamin ketiganya bernilai-eigen-riil dan diagonalisabel-ortogonal — ruang-Hilbert observabel sah. Ini prasyarat mutlak untuk seluruh derivasi.

### 2.4 Mengapa $P$ kanonik (bukan sembarang)

Ada dua-notasi-momentum yang harus dibedakan-jujur:
- **Quasi-momentum** $\hat k$: operator-sudut dengan $S=e^{ia\hat k}$, eigen $ak_m\in[0,2\pi)$. Hermitian, tetapi **non-lokal** di graf (melibatkan semua-pangkat $S$).
- **Momentum-fisik** $P=\frac{\hbar}{a}\sin(a\hat k)$: **lokal** (hanya tetangga-terdekat, dari $S-S^\dagger$), dan inilah observabel-native-graf.

$P$ adalah satu-satunya kombinasi-Hermitian yang (a) lokal-tetangga-terdekat, (b) ganjil-di-bawah-pembalikan-paritas $n\to-n$, (c) memulihkan $-i\hbar\partial_x$ di limit-kontinu. Ia bukan pilihan-estetik melainkan **terpaksa** oleh struktur-graf.

---

## 3. Derivasi analitik identitas-komutator inti

### 3.1 Lema (komutator posisi–geser)

**Klaim:** Di bulk (jauh dari sambungan-wrap), $[X,S]=-aS$ dan $[X,S^\dagger]=+aS^\dagger$.

**Bukti.** Untuk $n<N-1$:
$$([X,S]\psi)_n=an\,\psi_{n+1}-a(n{+}1)\psi_{n+1}=-a\,\psi_{n+1}=-a(S\psi)_n.$$
Untuk $[X,S^\dagger]$ dengan $n>0$:
$$([X,S^\dagger]\psi)_n=an\,\psi_{n-1}-a(n{-}1)\psi_{n-1}=+a\,\psi_{n-1}=+a(S^\dagger\psi)_n.\qquad\blacksquare$$
**Verifikasi-eksak:** galat-bulk $=0{,}0$ (nol-mesin, bukan sekadar kecil) pada $N{=}240$.

### 3.2 Teorema (identitas-komutator SIG)

**Klaim:** Di bulk,
$$\boxed{\;[X,P]=i\hbar\,(I-L_{\rm sym})\;}$$

**Bukti.** Substitusi Lema-3.1 ke definisi $P$:
$$[X,P]=-\frac{i\hbar}{2a}\big([X,S]-[X,S^\dagger]\big)=-\frac{i\hbar}{2a}\big(-aS-aS^\dagger\big)=\frac{i\hbar}{2}(S+S^\dagger).$$
Karena $\tfrac12(S+S^\dagger)=I-L_{\rm sym}$ (definisi $L_{\rm sym}$), maka $[X,P]=i\hbar(I-L_{\rm sym})$. $\blacksquare$

**Verifikasi-eksak:** galat $1{,}1\times10^{-16}$ (presisi-mesin).

Ini adalah **generalisasi-CCR yang khas-SIG**: komutator kanonik bukan c-number $i\hbar I$ melainkan **operator** yang termodulasi oleh geometri-lokal $L_{\rm sym}$. Di daerah "mulus" (mode-IR, $L_{\rm sym}\approx0$) ia mendekati CCR-baku; di daerah "kasar" (mode-UV, $L_{\rm sym}\to2$) ia menyimpang.

### 3.3 Cacat-batas (topologi-wrap)

Identitas-3.2 gagal-lokal hanya di sambungan-lingkaran $n{=}N{-}1\leftrightarrow0$: cacat bermagnitudo $a(N{-}1)$ (terverifikasi $=239$ untuk $N{=}240$), terkonsentrasi di 2-entri-sudut $(0,N{-}1)$ dan $(N{-}1,0)$. Ini murni artefak-topologi-periodik; untuk keadaan-bulk-terlokalisir yang tak-menyentuh-sambungan, cacat tak-berpengaruh, dan ia hilang di limit-termodinamik $N\to\infty$.

### 3.4 Konsistensi-jejak & resolusi paradoks-Wielandt

**Teorema-Wielandt (1949):** di ruang-berdimensi-hingga, $[X,P]=i\hbar I$ **mustahil** — sebab $\mathrm{tr}[X,P]=0$ selalu (jejak-komutator nol), tetapi $\mathrm{tr}(i\hbar I)=i\hbar N\ne0$. QM-baku menghindari ini hanya dengan pindah ke ruang-**tak-hingga**.

SIG menyelesaikannya **tanpa** ruang-tak-hingga. Karena $S,S^\dagger$ adalah permutasi-tanpa-titik-tetap (diagonal-nol), $\mathrm{tr}(S+S^\dagger)=0$, sehingga $\mathrm{tr}\,L_{\rm sym}=N$ (terverifikasi eksak). Maka
$$\mathrm{tr}\big(i\hbar(I-L_{\rm sym})\big)=i\hbar(N-N)=0,$$
**konsisten** dengan $\mathrm{tr}[X,P]=0$ (terverifikasi $0{,}00$). Identitas-SIG lolos-Wielandt otomatis: komutator-termodulasi berjejak-nol secara-struktural. Ini keunggulan-konseptual — QM-diskret yang taat-Wielandt.

---

## 4. Derivasi spektral (basis-Fourier)

### 4.1 Diagonalisasi-simultan

Gelombang-datar $\psi^{(m)}_n=\frac1{\sqrt N}e^{ik_m a n}$, $k_m=\frac{2\pi m}{Na}$, mendiagonalkan $S$: $S\psi^{(m)}=e^{ik_m a}\psi^{(m)}$. Karena $X,P,L_{\rm sym}$ semua fungsi-$S$, mereka **serempak-terdiagonalkan** di basis-ini (kecuali $X$, yang konjugat-Fourier).

### 4.2 Relasi-dispersi (analitik, terverifikasi eksak)

$$\lambda_L(k)=1-\cos(ak),\qquad p(k)=\frac{\hbar}{a}\sin(ak).$$
Komutator-per-mode: $\langle\psi^{(m)}|[X,P]|\psi^{(m)}\rangle=i\hbar(1-\lambda_L(k_m))=i\hbar\cos(ak_m)$.

Limit-kontinu ($a\to0$): $p(k)=\frac{\hbar}{a}\sin(ak)\to\hbar k$ (momentum-baku), dan $[X,P]\to i\hbar I$ (CCR-baku). **Mekanika-kuantum standar adalah limit-IR SIG.**

### 4.3 Spektrum-momentum terbatas → panjang-minimal

$P$ bernilai-eigen $\frac{\hbar}{a}\sin(ak)\in[-\hbar/a,+\hbar/a]$ (terverifikasi $\pm1{,}00000$). **Momentum-maksimum** $p_{\max}=\hbar/a=\hbar/\ell_P$: tak-ada-keadaan bermomentum-lebih-tinggi. Konsekuensi: posisi tak-dapat-dilokalisir di-bawah $\ell_P$ → **panjang-minimal**. Ini muncul dari atap-zona-Brillouin (diskret-ruang), bukan dipasang.

---

## 5. Prinsip ketidakpastian

### 5.1 Robertson–Schrödinger (otomatis dari Hermitisitas)

**Teorema (Robertson 1929).** Untuk operator-Hermitian $A,B$ dan keadaan-ternormalisasi $|\psi\rangle$:
$$\Delta A\,\Delta B\ge\tfrac12\big|\langle[A,B]\rangle\big|.$$
**Bukti** (Cauchy–Schwarz): dengan $|f\rangle=(A{-}\langle A\rangle)|\psi\rangle$, $|g\rangle=(B{-}\langle B\rangle)|\psi\rangle$, ketidaksamaan $|\langle f|g\rangle|^2\le\langle f|f\rangle\langle g|g\rangle$ memberi $\Delta A^2\Delta B^2\ge|\langle f|g\rangle|^2\ge(\mathrm{Im}\langle f|g\rangle)^2=\tfrac14|\langle[A,B]\rangle|^2$. $\blacksquare$

Karena Lema-1 menjamin $X,P$ Hermitian, **Robertson berlaku otomatis di SIG** — tanpa-asumsi-tambahan.

### 5.2 Batas-ketidakpastian SIG (umum)

Substitusi Teorema-3.2:
$$\boxed{\;\Delta X\,\Delta P\ge\frac{\hbar}{2}\big|\langle I-L_{\rm sym}\rangle\big|=\frac{\hbar}{2}\big|\langle\cos(a\hat k)\rangle\big|\;}$$
Batas-bawah **termodulasi oleh geometri-lokal** $\langle L_{\rm sym}\rangle$: makin-kasar keadaan (energi-Laplacian tinggi), makin-longgar batas.

### 5.3 Limit-IR: Heisenberg-baku pulih eksak

**Teorema.** Pada keadaan-gelombang-panjang, $\langle L_{\rm sym}\rangle\to0$, sehingga
$$\Delta X\,\Delta P\ge\frac{\hbar}{2}.$$
**Bukti.** Untuk paket berpusat-momentum $k_0\to0$, $\langle L_{\rm sym}\rangle=\langle1-\cos(a\hat k)\rangle\to0$. $\blacksquare$ **Verifikasi:** $k_0{=}0\Rightarrow\langle L_{\rm sym}\rangle=0{,}0009$, $\Delta X\Delta P=0{,}4996\approx\hbar/2$. Heisenberg-baku **bukan-diandaikan** melainkan **muncul** sebagai limit-kontinu identitas-graf.

### 5.4 Keadaan jenuh (minimum-uncertainty)

Batas-Robertson dijenuhi bila $|f\rangle=i\lambda|g\rangle$, $\lambda\in\mathbb R$ — yakni $(P{-}\langle P\rangle)\psi=i\lambda(X{-}\langle X\rangle)\psi$. Di kontinu ini adalah **keadaan-Gauss/koheren**. **Verifikasi:** paket-Gauss lebar-$\sigma{=}12$ memenuhi kondisi-saturasi (rasio $(P{-}\bar P)\psi/(X{-}\bar X)\psi$ imajiner-murni: std-bagian-riil $=0{,}0$ eksak), dan $\Delta X\Delta P=\tfrac12|\langle[X,P]\rangle|=0{,}4996$. Keadaan-Gauss adalah minimum-ketidakpastian SIG.

---

## 6. Koreksi skala-Planck (tipe-GUP)

### 6.1 Ekspansi small-$(ak)$

$$\Delta X\,\Delta P\ge\frac{\hbar}{2}\Big[1-\frac{a^2}{2}\langle\hat k^2\rangle+\frac{a^4}{24}\langle\hat k^4\rangle-\cdots\Big],\qquad a=\ell_P.$$
Koreksi-orde-pertama $-\frac{\hbar}{2}\cdot\frac{\ell_P^2}{2}\langle\hat k^2\rangle\propto(\ell_P/\lambda)^2$ — **bentuk-Planck-kuadratik** khas gravitasi-kuantum. Terhitung dari spektrum, **tidak disetel**. Verifikasi: $\hbar_{\rm eff}/\hbar=1-\tfrac12\langle(ak)^2\rangle$ cocok-uji pada $10^{-4}$.

### 6.2 Tanda-MINUS vs GUP-dawai (kejujuran-kritis)

GUP fenomenologis dari teori-dawai/gravitasi-kuantum:
$$\Delta X\,\Delta P\ge\frac{\hbar}{2}\big[1+\beta(\Delta P)^2\big]\quad(\beta>0,\ \text{tanda-PLUS}).$$
Batas-**mengetat** di UV, memberi panjang-minimal $\sim\sqrt\beta\,\hbar$.

Batas-SIG bertanda-**MINUS**: batas **melonggar** di UV, karena komutator $\to0$ di tengah-zona-Brillouin ($ak{=}\pi/2$, tempat grup-velocity-maksimum). Ini **watak-lattice** (dispersi $\sin ak$ mendatar di tepi-zona), bukan cacat-perhitungan. Kami laporkan sebagai **pembeda-fisik-nyata** — dan itu justru membuatnya **terfalsifikasi**.

### 6.3 Panjang-minimal: dua-mekanisme berbeda, kesimpulan-sama

Meski tanda-koreksi-berbeda, SIG **tetap** memberi panjang-minimal — lewat mekanisme-berbeda: bukan dari $+\beta p^2$ (dawai) melainkan dari **spektrum-P terbatas** (§4.3). Skala-Planck sebagai batas-bawah-resolusi adalah hasil-kokoh di kedua-kerangka; hanya *cara* mencapainya yang berbeda.

---

## 7. Verifikasi komputasi (ringkasan)

Semua identitas-analitik §3–§6 diverifikasi pada $C_N$, $N{=}240$, $a{=}\hbar{=}1$:

| Klaim-analitik | Hasil-numerik | Galat |
|---|---|---|
| $[X,S]=-aS$ (bulk) | eksak | $0{,}0$ |
| $[X,P]=i\hbar(I-L_{\rm sym})$ (bulk) | eksak | $1{,}1\times10^{-16}$ |
| $\mathrm{tr}\,L_{\rm sym}=N$; $\mathrm{tr}[X,P]=0$ | $240$; $0$ | eksak |
| $\lambda_L(k)=1-\cos ak$ | cocok | $2\times10^{-15}$ |
| $p(k)=\frac\hbar a\sin ak$; spektrum $\pm\hbar/a$ | $\pm1{,}0$ | $10^{-15}$ |
| Robertson dipatuhi (78 paket) | selalu | — |
| Heisenberg-IR $\Delta X\Delta P\to\hbar/2$ | $0{,}4996$ | — |
| Saturasi-Gauss | rasio imajiner-murni | $0{,}0$ |
| GUP $\hbar_{\rm eff}=\hbar(1{-}\tfrac12\langle(ak)^2\rangle)$ | cocok | $10^{-4}$ |

---

## 8. Falsifiabilitas

- **Uji-LULUS wajib (sudah):** Heisenberg-baku HARUS pulih di IR. Bila $\langle L_{\rm sym}\rangle\to0$ tak-memberi $\hbar/2$, konstruksi-operator gagal. → **LULUS eksak.**
- **Prediksi-terfalsifikasi:** koreksi bertanda-minus meramalkan **grup-velocity menurun** mendekati skala-Planck (dispersi $\omega\propto\sin ak$ mendatar). Konsisten dengan uji-dispersi-GRB (anisotropi-UV 15% pada $k{=}0{,}8\pi$, §5.2 makalah-utama). Bila eksperimen-QG masa-depan mengukur GUP bertanda-**plus** yang tegas, model-lattice-SIG-1D **terfalsifikasi** pada sektor-ini.
- **Prediksi-kuantitatif:** batas-ketidakpastian melonggar sebesar $\hbar_{\rm eff}/\hbar=\langle\cos(a\hat k)\rangle$ — dapat diuji pada simulator-lattice-kuantum (misal atom-dingin di kisi-optik).

---

## 9. Batas jujur & utang-terbuka

1. **$\hbar$ TIDAK diturunkan.** Ia masuk sebagai faktor-kalibrasi pada definisi $P$. SIG menurunkan *bentuk* relasi-ketidakpastian dan *modulasi-geometrisnya*, bukan *besaran* $\hbar$. (Menurunkan $\hbar$ dari kombinatorika-murni adalah utang-terpisah — mungkin lewat aksi-informasi minimal.)
2. **Tanda-koreksi berbeda dari dawai.** Watak-lattice memberi tanda-minus; apakah SIG-4D-penuh (dengan kausalitas-foliasi) membalikkan-ini ke tanda-plus adalah **pertanyaan-terbuka**.
3. **Masih SIG-1D.** Di SIG-4D, $X,P$ menjadi multi-komponen ($X_\mu,P_\nu$); identitas-komutator menjadi $[X_\mu,P_\nu]=i\hbar(\delta_{\mu\nu}-L^{(\mu\nu)}_{\rm sym})$ — **konjektur** yang belum-diuji. Ini utang-baru: **U-Heisenberg-4D**.

---

## 10. Kesimpulan

SIG menurunkan prinsip-ketidakpastian pada tingkat yang tepat untuk teori-fundamental: **bentuk-Robertson otomatis** (dari Hermitisitas-Lema-1), **Heisenberg-baku pulih-eksak** di IR (limit-kontinu identitas-graf), **panjang-minimal** dari spektrum-terbatas, dan **koreksi-Planck terhitung** (dengan tanda-lattice yang jujur-dibedakan dari dawai). Identitas-inti $[X,P]=i\hbar(I-L_{\rm sym})$ bukan pengulangan-QM melainkan **generalisasi-diskret** yang menyelesaikan paradoks-Wielandt secara-struktural. Mekanika-kuantum-baku muncul sebagai **limit-gelombang-panjang** dari kombinatorika-graf — persis pola-emergensi yang menjadi inti Teori Idris.

---

### Lampiran A — Algoritma inti

```
1. Bangun matriks-geser S: S[n,(n+1)%N]=1     # generator translasi
2. A = S + Sᵀ;  L_sym = I − ½A                 # (derajat-2 seragam)
3. X = diag(a·[0..N−1])                         # posisi
   P = −(iħ/2a)(S − Sᵀ)                         # momentum (antisimetrik)
4. Verifikasi Hermitisitas X,P,L_sym            # Lema-1
5. Komutator: C = XP − PX
   Bandingkan C vs iħ(I − L_sym) di bulk         # Teorema-3.2
6. Untuk tiap paket-Gauss ψ(x₀,σ,k₀):
     ΔX, ΔP dari ⟨X²⟩−⟨X⟩², ⟨P²⟩−⟨P⟩²
     cek ΔX·ΔP ≥ ½|⟨C⟩|                          # Robertson
     ukur ħ_eff = ħ(1 − ⟨L_sym⟩)                 # GUP
```
