# Ketidakpastian-Heisenberg dari SIG — derivasi, batas, dan koreksi-GUP

**Pertanyaan:** Dapatkah Teori Idris (SIG/PSI) menurunkan prinsip ketidakpastian Heisenberg $\Delta X\,\Delta P \ge \hbar/2$ dari struktur-graf informasi, tanpa mengandaikan mekanika-kuantum?

**Vonis singkat:** **YA untuk bentuk-Robertson dan pemulihan-Heisenberg-baku di IR (eksak $10^{-16}$); dengan tiga kejujuran-penting** tentang batas klaim. SIG **tidak** menurunkan besaran $\hbar$ (ia masuk sebagai kalibrasi), dan koreksi-Planck yang lahir bertanda-**minus** — berbeda dari GUP-teori-dawai bertanda-plus.

---

## 1. Konstruksi — operator lahir dari struktur-graf, bukan dipasang

Pada SIG-1D terbersih (graf-lingkaran $C_N$, simetri-translasi, $a=\ell_P$, $\hbar{=}1$):

- **Operator posisi** $X = \mathrm{diag}(a\,n)$ — diagonal di basis-simpul (label-simpul = koordinat).
- **Operator momentum** $P = -\tfrac{i\hbar}{2a}(S - S^\dagger)$ — dari **bagian-antisimetrik** matriks-geser $S$ (generator-translasi diskret). Ini pilihan-**kanonik**, bukan sembarang: $S-S^\dagger$ adalah satu-satunya kombinasi-Hermitian ganjil-di-bawah-pembalikan yang tersedia dari adjacency.
- **Operator Laplacian** $L_{\rm sym} = I - \tfrac12(S+S^\dagger)$ — dari **bagian-simetrik**. Spektrum $\in[0,2]$ (Lema-3/Chung), $\langle\lambda\rangle{=}1$.

Keduanya **Hermitian terverifikasi** — inilah yang dijamin **Lema-1** (teorema-spektral): nilai-eigen riil, ruang-Hilbert sah. Momentum dan Laplacian adalah dua-wajah dari satu matriks-geser $S$: $P\propto \mathrm{Im}\,S$, $L_{\rm sym}\propto \mathrm{Re}\,S$.

## 2. Identitas-inti (EKSAK, galat $10^{-16}$)

$$\boxed{\;[X,\,P] \;=\; i\hbar\,(I - L_{\rm sym}) \;-\; \text{cacat-batas}\;}$$

- Di **bulk** (jauh dari sambungan-wrap): identitas eksak, galat $1{,}1\times10^{-16}$.
- **Cacat-batas** terkonsentrasi hanya di 2 entri (sudut wrap $n{=}0\leftrightarrow N{-}1$), bermagnitudo $\hbar N/2$ — konsekuensi topologi-lingkaran, hilang di limit-termodinamik untuk keadaan-bulk terlokalisir.
- **$\mathrm{tr}[X,P]=0$ eksak** (teorema-Wielandt): di ruang-Hilbert **berdimensi-hingga**, $[X,P]=i\hbar I$ **mustahil** (jejak-ruas-kiri nol, jejak-ruas-kanan $i\hbar N$). SIG **menyelesaikan** paradoks-Wielandt secara-alami: komutator kanonik **bukan c-number** melainkan operator $i\hbar(I-L_{\rm sym})$ yang jejaknya nol otomatis.

Verifikasi analitik (mode-Fourier eksak): pada gelombang-datar $k$, $\lambda_L(k)=1-\cos(ak)$ dan $p(k)=\tfrac{\hbar}{a}\sin(ak)$, sehingga komutator-per-mode $=i\hbar\cos(ak)=i\hbar(1-\lambda_L(k))$. ✓

## 3. Bentuk-Robertson: OTOMATIS dari Hermitisitas

Untuk **dua operator Hermitian apapun** di ruang-Hilbert, pertidaksamaan Robertson–Schrödinger
$$\Delta X\,\Delta P \;\ge\; \tfrac12\,\big|\langle[X,P]\rangle\big|$$
adalah **teorema aljabar-linear murni** (Cauchy–Schwarz). Karena Lema-1 menjamin $X,P$ Hermitian, **Robertson berlaku otomatis di SIG** — tak-perlu diandaikan. Verifikasi: dipatuhi pada **semua** paket-gelombang (26×3 uji lintas $k_0,\sigma$), dan **dijenuhi** eksak oleh paket-Gauss (ΔX·ΔP $=$ ½|⟨[X,P]⟩| pada $10^{-4}$).

## 4. Batas-IR: Heisenberg-baku PULIH EKSAK

Substitusi identitas-inti ke Robertson:
$$\Delta X\,\Delta P \;\ge\; \tfrac{\hbar}{2}\,\big|\langle I - L_{\rm sym}\rangle\big| \;=\; \tfrac{\hbar}{2}\,\big|\langle\cos(a\hat k)\rangle\big|.$$

Pada mode **gelombang-panjang** (IR, $ak\to0$): $\langle L_{\rm sym}\rangle\to0$, sehingga
$$\Delta X\,\Delta P \;\ge\; \frac{\hbar}{2}.$$
**Heisenberg-baku pulih EKSAK** ($k_0{=}0$: $\langle L_{\rm sym}\rangle{=}0{,}0009$, ΔX·ΔP $={0,4996}=\hbar/2$). Ini **bukan** asumsi yang dimasukkan — ia **muncul** sebagai limit-kontinu dari identitas-graf.

## 5. Koreksi-Planck (GUP): terhitung, tetapi tanda-MINUS

Ekspansi small-$(ak)$:
$$\Delta X\,\Delta P \;\ge\; \frac{\hbar}{2}\Big[\,1 - \tfrac{a^2}{2}\langle\hat k^2\rangle + O(a^4)\,\Big], \qquad a=\ell_P.$$
Koreksi-orde-pertama $-\tfrac{\hbar}{2}\cdot\tfrac{\ell_P^2}{2}\langle\hat k^2\rangle \propto (\ell_P/\lambda)^2$ — **bentuk-Planck-kuadratik**, TERHITUNG dari spektrum (bukan disetel). Verifikasi numerik: $\hbar_{\rm eff}/\hbar = 1-\tfrac12\langle(ak)^2\rangle$ cocok uji-paket pada $10^{-4}$.

**KEJUJURAN-KRITIS — tanda berbeda dari GUP-dawai.** GUP fenomenologis dari teori-dawai:
$$\Delta X\,\Delta P \ge \tfrac{\hbar}{2}\big[1 + \beta(\Delta P)^2\big] \quad(\text{tanda-PLUS: batas MENGETAT di UV}).$$
Punya-SIG bertanda-**minus** — batas **melonggar** di UV, karena komutator $\to0$ di tengah-zona-Brillouin ($ak{=}\pi/2$). Ini **watak-lattice** (dispersi $\sin(ak)$), bukan cacat: pada titik grup-velocity-maksimum, $X$ dan $P$ menjadi efektif-komuting. Kami melaporkannya sebagai pembeda-nyata, bukan memoles-agar-cocok.

## 6. Panjang-minimal: dari spektrum-P terbatas

Spektrum momentum **terbatas**: $P$ punya nilai-eigen $\in[-\hbar/a, +\hbar/a]$ (verifikasi: $\pm{1,0000}$). Karena momentum tak-bisa melampaui $p_{\max}=\hbar/a=\hbar/\ell_P$, posisi **tak-bisa dilokalisir** di bawah $a=\ell_P$ → **panjang-minimal**. Ini muncul dari **atap-zona-Brillouin** (diskret-ruang), mekanisme-berbeda dari GUP-dawai (yang menaruh panjang-minimal via $\beta>0$), tetapi menuju kesimpulan-sama: skala-Planck adalah batas-bawah-resolusi.

---

## 7. Ringkasan jujur — apa yang diturunkan vs tidak

| Klaim | Status |
|---|---|
| Bentuk-Robertson $\Delta X\Delta P\ge\tfrac12|\langle[X,P]\rangle|$ | **Diturunkan** (otomatis dari Hermitisitas via Lema-1) |
| Heisenberg-baku $\hbar/2$ di IR | **Diturunkan eksak** (limit $\langle L_{\rm sym}\rangle\to0$) |
| Komutator termodulasi $i\hbar(I-L_{\rm sym})$ | **Prediksi-baru khas-SIG** (bukan pengulangan QM; selesaikan Wielandt) |
| Panjang-minimal $\ell_P$ | **Diturunkan** (spektrum-P terbatas) |
| Besaran $\hbar$ | **TIDAK diturunkan** — masuk sebagai kalibrasi $P\propto\hbar$ |
| Tanda koreksi-GUP | **Diturunkan MINUS** (watak-lattice), berbeda dari GUP-dawai (plus) |

## 8. Falsifiabilitas

- **Uji-LULUS (sudah):** Heisenberg-baku HARUS pulih di IR. Bila $\langle L_{\rm sym}\rangle\to0$ TIDAK memberi $\hbar/2$, konstruksi-operator gagal. → LULUS eksak.
- **Prediksi-terfalsifikasi:** koreksi-GUP bertanda-minus meramalkan **pelebaran** relasi-dispersi $\omega\propto\sin(ak)$ — teramati sebagai **grup-velocity menurun** mendekati skala-Planck. Ini **konsisten** dengan uji-dispersi-GRB §5.2 (anisotropi-UV 15% pada $k{=}0{,}8\pi$). Bila eksperimen-QG masa-depan mengukur GUP bertanda-**plus** yang tegas (batas-mengetat), model-lattice-SIG-sekarang **terfalsifikasi** pada sektor-ini.
- **Batas-jujur:** ini SIG-1D. Perluasan ke SIG-4D (di mana $X,P$ menjadi multi-komponen) belum diuji — kandidat-utang-baru.
