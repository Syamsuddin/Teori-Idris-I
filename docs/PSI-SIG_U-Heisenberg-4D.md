# U-Heisenberg-4D — Aljabar-Heisenberg penuh dari SIG ruang-waktu

**Pertanyaan:** Apakah identitas-inti 1D $[X,P]=i\hbar(I-L_{\rm sym})$ bertahan di SIG-4D (torus-Kuhn $C_L^4$), dan apakah **struktur-kanonik-penuh** (delta-Kronecker antar-sumbu) muncul?

**Vonis:** **YA, penuh dan eksak.** Seluruh aljabar-Heisenberg-4D lahir dari empat matriks-geser — termasuk **kepadaman-silang** $[X_\mu,P_\nu]=0$ untuk $\mu\ne\nu$ yang **mustahil-diuji di 1D**. Ini menutup U-Heisenberg-4D pada tingkat-aljabar; menjawab pertanyaan-terbuka tanda-GUP (tetap-minus); dan menyisakan satu-utang-halus (pemulihan-$\hbar/2$ eksak butuh $L$-besar).

---

## 1. Konstruksi 4D

Torus-Kuhn $C_L^4$: hasil-kali-tensor empat-lingkaran, $N=L^4$ simpul, derajat $2d=8$. Untuk tiap-sumbu $\mu\in\{0,1,2,3\}$ ada matriks-geser $S_\mu$ (geser-lingkaran pada faktor-$\mu$, identitas pada lainnya, via hasil-kali-Kronecker). Dari tiap $S_\mu$:
$$X_\mu=\text{diag koordinat-}\mu,\qquad P_\mu=-\frac{i\hbar}{2a}(S_\mu-S_\mu^\dagger),\qquad L_\mu=I-\tfrac12(S_\mu+S_\mu^\dagger).$$
Laplacian-isotropik $L_{\rm sym}=I-\frac1{2d}\sum_\mu(S_\mu+S_\mu^\dagger)=\frac1d\sum_\mu L_\mu$ — **rata-rata directional** (terverifikasi galat $0{,}0$).

## 2. Struktur-kanonik penuh (semua EKSAK, N-invarian $L=6/8$)

$$\boxed{\;[X_\mu,P_\nu]=i\hbar\,\delta_{\mu\nu}\,(I-L_\mu)\;},\qquad [X_\mu,X_\nu]=0,\qquad [P_\mu,P_\nu]=0.$$

Verifikasi ($C_6^4$, $N=1296$ dan $C_8^4$, $N=4096$):

| Relasi | Jumlah-pasang | Galat-maks |
|---|---|---|
| $[X_\mu,X_\nu]=0$ | 16 | $0{,}0$ |
| $[P_\mu,P_\nu]=0$ | 16 | $0{,}0$ |
| $[X_\mu,P_\nu]=0$ **silang** ($\mu\ne\nu$) | 12 | $0{,}0$ |
| $[X_\mu,P_\mu]=i\hbar(I-L_\mu)$ **diagonal-bulk** | 4 | $10^{-16}$ |
| $\mathrm{tr}\,L_\mu=N$; $\mathrm{tr}[X_\mu,P_\mu]=0$ | — | eksak |

### 2.1 Derivasi struktur-δ (mengapa silang batal)

**Klaim:** $[X_\mu,P_\nu]=0$ untuk $\mu\ne\nu$.

**Bukti.** $X_\mu$ bekerja hanya pada faktor-tensor ke-$\mu$; $S_\nu$ (dan karenanya $P_\nu$) bekerja hanya pada faktor-ke-$\nu$. Operator pada faktor-tensor **berbeda** selalu-komut (struktur hasil-kali-Kronecker: $[\,A\otimes I,\;I\otimes B\,]=0$). Maka $[X_\mu,P_\nu]=0$ secara-**struktural** untuk $\mu\ne\nu$. $\blacksquare$

Untuk $\mu=\nu$, perhitungan **tereduksi persis ke kasus-1D** pada faktor-ke-$\mu$ (Lema-3.1–3.2 makalah-1D): $[X_\mu,P_\mu]=i\hbar(I-L_\mu)$ di bulk. Delta-Kronecker $\delta_{\mu\nu}$ **bukan dipasang** — ia adalah konsekuensi-langsung struktur-tensor SIG.

### 2.2 Makna: ruang-waktu ortogonal muncul

Kepadaman-silang $[X_\mu,P_\nu]=0$ ($\mu\ne\nu$) adalah pernyataan-fisik-dalam: **arah-arah ruang-waktu independen secara-kanonik** — momentum-arah-$y$ tak-mengganggu posisi-arah-$x$. Struktur-ortogonal ruang-waktu (yang di QM-baku dipostulatkan lewat $[\hat x_i,\hat p_j]=i\hbar\delta_{ij}$) di SIG **lahir** dari fakta bahwa sumbu-sumbu adalah faktor-tensor-terpisah. Ini konfirmasi-tak-terduga: emergensi-ruang-waktu SIG membawa serta struktur-simplektik-nya.

## 3. Ketidakpastian 4D & pemulihan-IR

Robertson berlaku per-pasang (Hermitisitas dijamin Lema-1). Untuk pasang-diagonal:
$$\Delta X_\mu\,\Delta P_\mu\ge\frac{\hbar}{2}|\langle I-L_\mu\rangle|.$$
Untuk pasang-silang, $[X_\mu,P_\nu]=0$ → **tak-ada batas-bawah**: posisi-$x$ dan momentum-$y$ dapat sama-tajam serentak. Persis-QM-baku.

**Verifikasi (torus $L=10$, paket-bulk-sejati):** Robertson dipatuhi di semua kasus; identitas $\langle[X_0,P_0]\rangle=i\hbar(1-\langle L_0\rangle)$ cocok $10^{-4}$. Batas-produk $\le\hbar/2$ dan **naik menuju $\hbar/2$** saat isi-momentum $\langle L_0\rangle\to0$ (paket-lebih-lebar). 

**Kejujuran — pemulihan-$\hbar/2$ eksak butuh $L$-besar.** Di 1D ($N=240$) kita capai $0{,}4996$; di 4D dengan $L=10$ per-sumbu, paket-bulk maksimal (tanpa menyentuh seam) masih menyisakan $\langle L_0\rangle\gtrsim0{,}04$, sehingga produk memuncak $\approx0{,}463$, bukan-persis $0{,}5$. Ini **artefak-ukuran-hingga** (paket tak-bisa cukup-lebar di torus-kecil tanpa wrap), **bukan** kegagalan-identitas — identitas-komutator sendiri eksak di semua-$N$. Uji-$L$-besar (VPS) akan menutup celah-ini.

## 4. Koreksi-GUP tetap tanda-MINUS (jawaban pertanyaan-terbuka 1D)

Makalah-1D menyisakan pertanyaan: apakah SIG-4D membalik tanda-koreksi-GUP ke plus? **Jawaban: TIDAK, tetap-minus.** $\hbar_{\rm eff}/\hbar=1-\langle L_{\rm sym}\rangle=\langle\cos(a\hat k)\rangle$ turun-monoton dengan $|k|$, sama-watak seperti 1D. Koreksi $\propto-(\ell_P/\lambda)^2$ bertahan di ruang-waktu-penuh — watak-lattice, bukan artefak-dimensi.

## 5. Isotropi (jembatan ke Lorentz)

Uji paket-**sumbu** $(k,0,0,0)$ vs paket-**diagonal** $(k/2,k/2,k/2,k/2)$ dengan $|k|$ sama: $\hbar_{\rm eff}$ berselisih $<1\%$ pada $|k|$-kecil (hampir-isotropik), melebar sedikit di UV. **Konsisten** dengan temuan-anisotropi-Lorentz-UV §5.2 makalah-utama (anisotropi-4-lipat muncul hanya mendekati skala-Planck, $k\sim0{,}8\pi$). Ketidakpastian-4D menghormati isotropi-ruang di IR — prasyarat kovariansi-Lorentz.

## 6. Vonis & sisa-utang

| Aspek | Status |
|---|---|
| Identitas-inti $[X_\mu,P_\nu]=i\hbar\delta_{\mu\nu}(I-L_\mu)$ | **LULUS eksak** (N-invarian) |
| Struktur-δ silang (ruang-waktu ortogonal) | **LULUS eksak** — konfirmasi-baru khas-4D |
| $[X_\mu,X_\nu]=[P_\mu,P_\nu]=0$ | **LULUS eksak** |
| Robertson + arah-pemulihan-IR | **LULUS** (arah benar; eksak-$\hbar/2$ butuh $L$-besar) |
| Tanda-GUP di 4D | **tetap-MINUS** (jawaban tegas pertanyaan-1D) |
| Isotropi IR | **LULUS** (<1% selisih) |
| Pemulihan-$\hbar/2$ eksak | **utang-halus** (finite-size; uji-$L$-besar VPS) |

**U-Heisenberg-4D DITUTUP pada tingkat-aljabar.** Struktur-kanonik-penuh ruang-waktu-kuantum lahir dari kombinatorika-tensor SIG, tanpa asumsi-tambahan. Yang tersisa hanya konfirmasi-numerik pemulihan-$\hbar/2$ pada $L$-besar (finite-size, bukan struktural).

## 7. Falsifiabilitas

- **Uji-LULUS (sudah):** struktur-δ HARUS eksak bila ruang-waktu-SIG ortogonal. Bila $[X_\mu,P_\nu]\ne0$ untuk suatu $\mu\ne\nu$, klaim emergensi-ruang-waktu-ortogonal gagal. → LULUS ($0{,}0$).
- **Prediksi:** anisotropi-ketidakpastian tumbuh $\propto k^2$ di UV (selisih sumbu-diagonal) — dapat diuji pada simulator-lattice-kuantum 4D.
- **Batas:** ini torus-**reguler** (bukan konfigurasi-dinamik-crumpled). Apakah identitas bertahan pada geometri-dinamik $C$-fase adalah utang-lanjut.
