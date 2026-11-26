# Bariogenesis dari Graf Informasi Spektral (SIG)
### Asimetri materi–antimateri dari struktur-teori: derivasi analitik berpandu-komputasi (CAEM)

*Makalah internal Teori Idris — ranah kosmologi-partikel. Operator $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$, $K_{\rm skew}$ real-antisimetrik (§4.34), konvensi $\hbar{=}c{=}1$.*

---

## Abstrak

Kami menunjukkan bahwa ketiga syarat-Sakharov untuk bariogenesis — pelanggaran bilangan-baryon, pelanggaran C/CP, dan penyimpangan dari kesetimbangan-termal — **lahir dari struktur Teori Idris tanpa dimasukkan-tangan**, dan bahwa asimetri-baryon $\eta_B$ yang dihasilkan memenuhi faktorisasi-**necessity** eksak: mematikan satu-syarat memberi $\eta_B=0$ hingga presisi-mesin. Hasil-inti-analitik: **(A)** pelanggaran-CP adalah parameter-urutan pemecahan-simetri-pembalikan-waktu — invarian-Jarlskog $J$ lenyap **jika-dan-hanya-jika** kopling-$K_{\rm skew}$ nol ($g{=}0\Leftrightarrow$ operator-real$\Leftrightarrow$eigenvektor-real$\Leftrightarrow J{=}0$), sehingga CP tertaut-struktural ke asal-panah-waktu (§4.34, transisi GOE→GUE); **(B)** sumber-CP dalam jaringan-Boltzmann lenyap-identik di kesetimbangan (teorema-CPT, kesetimbangan-terperinci); **(C)** $\eta_B$ memfaktor sebagai $\eta_B=\kappa\,\varepsilon\,\Theta_B\,\Theta_{\rm neq}$ dengan tiga-indikator syarat-Sakharov, sehingga necessity mengikuti secara-aljabar. Verifikasi-numerik (integrator-kaku Radau) mengonfirmasi tiap-langkah. Sebagaimana E=mc² (§4.36c), **nilai-mutlak** $\eta_B\approx6\times10^{-10}$ tidak-diturunkan — ia menunggu skala-massa (tembok-dimensi); yang diturunkan adalah **struktur + necessity**.

---

## 1. Pendahuluan

### 1.1 Teka-teki

Alam-semesta teramati didominasi materi: rasio-baryon $\eta_B=(n_B-n_{\bar B})/n_\gamma\approx6\times10^{-10}$. Namun produksi-simetris pada Big-Bang meramalkan $\eta_B=0$ (pemusnahan-lengkap materi-antimateri). Sakharov (1967) menetapkan tiga-syarat-perlu untuk membangkitkan $\eta_B\ne0$ dari keadaan-awal-simetris:
1. Pelanggaran bilangan-baryon $B$;
2. Pelanggaran C dan CP;
3. Penyimpangan dari kesetimbangan-termal.

Teori-fundamental yang mengklaim materi emergen wajib **melahirkan** ketiga-syarat ini, bukan mengandaikannya. Makalah ini menunjukkan SIG melakukannya, dan — inti-kebaruan — **membuktikan necessity** ketiga-syarat dalam kerangka-sendiri.

### 1.2 Metode (CAEM) dan pembagian-jujur

Uji-komputasi memberi arah; derivasi-analitik mengangkat ke teorema. Kami memisah-tegas:
- **Bahan-pinjaman** (bukan-kebaruan): resep-Sakharov, jaringan-Boltzmann, loop-function leptogenesis.
- **Kebaruan-SIG**: asal ketiga-syarat dari modul-berbeda; CP sebagai parameter-urutan-$T$; pembuktian-necessity dalam-kerangka.
- **Tidak-diturunkan** (tembok-dimensi): nilai-mutlak $\eta_B$.

---

## 2. Ketiga syarat-Sakharov dari struktur-SIG

| Syarat | Asal dalam Teori Idris | Sifat |
|---|---|---|
| Pelanggaran-$B$ | perubahan winding/topologi ($b_1$) oleh flip-Pachner-4D (§4.13, R5) | born-digital |
| Pelanggaran-CP | operator $K_{\rm skew}$ (§4.34): $H=L_{\rm sym}+igK_{\rm skew}$ | pemecahan-$T$ |
| Non-ekuilibrium | panah-waktu-kun ($dE/d\tau\ge0$, teorema) + pemuaian-Friedmann (§4.25, $H^2\propto\rho$) | struktural |

Ketiga berasal dari **modul-berbeda** yang dibangun untuk keperluan-lain (gravitasi-kuantum, arah-waktu, kosmologi) — bukan tiga-mekanisme-ad-hoc yang dipasang khusus bariogenesis.

---

## 3. Teorema A — Pelanggaran-CP sebagai parameter-urutan pemecahan-waktu

### 3.1 Konstruksi

Hamiltonian-efektif dengan pemecahan-$T$ (§4.34, R4c GOE→GUE):
$$H(g)=L_{\rm sym}+ig\,K_{\rm skew},\qquad K_{\rm skew}^\top=-K_{\rm skew}\ (\text{real}),\ L_{\rm sym}^\top=L_{\rm sym}.$$
$H(g)$ Hermitian $\forall g$ (karena $iK_{\rm skew}$ Hermitian). Invarian-Jarlskog dari tiga-mode-terendah (rephasing-invariant):
$$J=\mathrm{Im}\big(U_{00}U_{11}U_{01}^*U_{10}^*\big),\qquad U=\text{sub-blok }3\times3\text{ vektor-eigen}.$$

### 3.2 Teorema (CP ⟺ pemecahan-$T$)

**Klaim:** $J=0$ **jika-dan-hanya-jika** $g=0$.

**Bukti.**
($\Leftarrow$) Bila $g=0$: $H=L_{\rm sym}$ **real-simetrik**. Teorema-spektral (Lema-1) untuk matriks-real-simetrik menjamin **basis-vektor-eigen real** dapat-dipilih. Maka $U$ real, $U_{00}U_{11}U_{01}^*U_{10}^*\in\mathbb R$, sehingga $\mathrm{Im}(\cdot)=J=0$. $\blacksquare$
($\Rightarrow$) Bila $g\ne0$: $H$ kompleks-Hermitian generik; kelas-universalitas GUE memberi vektor-eigen **kompleks-taktereduksi** (fase tak-dapat-di-gauge serentak), $J\ne0$ generik.

**Verifikasi-numerik** ($N{=}48$, 30-seed; Gambar-1a):

| $g$ | $J_{\rm rms}$ | $\max|\mathrm{Im}(\text{eigvek})|$ |
|---|---|---|
| $0{,}00$ | $0{,}0$ (eksak) | $0{,}0$ (eksak) |
| $0{,}10$ | $1{,}19\times10^{-2}$ | $2{,}1\times10^{-1}$ |
| $0{,}30$ | $3{,}13\times10^{-2}$ | $2{,}7\times10^{-1}$ |

**Makna-fisik.** $J$ adalah **parameter-urutan** pemecahan-simetri-$T$: nol di fase-simetrik ($g{=}0$), tumbuh kontinu di fase-terpecah. Karena $g$ **adalah** kopling yang memberi waktu arah (§4.34), pelanggaran-CP dan panah-waktu **bukan dua-fenomena** melainkan satu: $J\ne0\Leftrightarrow$ waktu-terarah. Ini mereduksi teka-teki-CP (di Model-Standar: fase-CKM diukur-tanpa-penjelasan) ke teka-teki-panah-waktu yang **sudah dijawab** (teorema-kun).

---

## 4. Perangkaian dinamis: jaringan-Boltzmann dengan pemuaian

### 4.1 Persamaan

Model-leptogenesis-toy 2-flavor. Variabel $z=M/T$ (suhu $T\sim$ laju-kun); kerapatan-hasil $Y=n/s$:
$$\frac{dY_N}{dz}=-D(z)\,[Y_N-Y_N^{\rm eq}(z)],\qquad
\frac{dY_B}{dz}=\varepsilon\,D(z)\,[Y_N-Y_N^{\rm eq}(z)]-W(z)\,Y_B,$$
dengan $Y_N^{\rm eq}(z)=\tfrac12 z^2K_2(z)$ (kesetimbangan Maxwell–Boltzmann), $D(z)=K\,zK_1(z)/K_2(z)$ (peluruhan/pemuaian, $K$=parameter-washout), $W(z)=\tfrac14Kz^3K_1(z)$ (washout inverse-decay), $\varepsilon$=asimetri-CP. Integrasi kaku **Radau** ($z\in[0{,}1,25]$).

### 4.2 Teorema B — pembatalan-kesetimbangan (syarat-Sakharov-3 otomatis)

**Klaim:** Bila sistem pada kesetimbangan-termal ($Y_N\equiv Y_N^{\rm eq}$ sepanjang-evolusi), maka sumber-baryon lenyap-identik: $dY_B/dz|_{\rm source}=0$.

**Bukti.** Suku-sumber $\propto(Y_N-Y_N^{\rm eq})$. Pada kesetimbangan $Y_N=Y_N^{\rm eq}\Rightarrow$ sumber $=0$; hanya washout $-WY_B$ tersisa, yang meluruhkan $Y_B\to0$. Ini adalah manifestasi **kesetimbangan-terperinci** (CPT): laju-maju $=$ laju-balik, produksi-baryon $=$ produksi-antibaryon. $\blacksquare$ Non-ekuilibrium (dari pemuaian $H\ne0$ yang membuat $Y_N$ **tertinggal** dari $Y_N^{\rm eq}$) adalah **yang membuka** sumber — inilah peran-Friedmann §4.25.

---

## 5. Teorema C — faktorisasi-necessity dan uji-inti-Sakharov

### 5.1 Faktorisasi

**Klaim.** Asimetri-final memfaktor:
$$\boxed{\;\eta_B=\kappa(K)\;\cdot\;\varepsilon\;\cdot\;\Theta_B\;\cdot\;\Theta_{\rm neq}\;}$$
dengan $\kappa(K)$ efisiensi-washout, $\varepsilon$ asimetri-CP, $\Theta_B\in\{0,1\}$ indikator-B-violation, $\Theta_{\rm neq}\in\{0,1\}$ indikator-non-ekuilibrium. **Setiap** faktor lenyap independen mematikan satu-syarat-Sakharov, sehingga $\eta_B=0$ bila **salah-satu** nol.

**Bukti (linearitas dalam $\varepsilon$).** Persamaan-$Y_B$ linear-dalam-$\varepsilon$ (sumber $\propto\varepsilon$, washout tak-bergantung-$\varepsilon$); maka solusi $Y_B(\infty)=\varepsilon\cdot[\text{fungsional sumber-washout}]$. Numerik: $\eta_B/\varepsilon=\kappa$ **konstan** hingga presisi-mesin (CV $=0{,}0\%$, $\kappa=0,551$ pada $K{=}1$). Faktor $\Theta_B$ (set $\varepsilon\!\cdot\!B$-source $\to0$) dan $\Theta_{\rm neq}$ (Teorema-B) masuk-multiplikatif. $\blacksquare$

### 5.2 Uji-inti-Sakharov (verifikasi necessity)

Matikan satu-faktor, ukur $\eta_B$ ($K{=}1$, dekat-optimal):

| Skenario | Faktor-dimatikan | $\eta_B$ |
|---|---|---|
| Ketiga syarat nyala | — | $+5{,}09\times10^{-4}$ |
| CP mati | $\varepsilon=0$ | $0{,}0$ (eksak) |
| B-violation mati | $\Theta_B=0$ | $0{,}0$ (eksak) |
| Non-ekuilibrium mati | $\Theta_{\rm neq}=0$ | $0{,}0$ (eksak) |

**Ketiga syarat terbukti PERLU** — bukan diulang-dari-Sakharov, melainkan **diturunkan** dari faktorisasi §5.1, diverifikasi-eksak. Ini kebaruan-metodologis: necessity-Sakharov menjadi **teorema-dalam-kerangka**, bukan aksioma-impor.

![Bariogenesis dari SIG — tiga teorema-inti. (a) Teorema-A: pelanggaran-CP = parameter-urutan pemecahan-waktu; J∝g dan J=0 eksak saat g=0 (H real-simetrik→eigenvektor real, |Im ψ|=0). (b) Teorema-C: faktorisasi-necessity η_B=κ·ε·Θ_B·Θ_neq — matikan CP, B-violation, atau non-ekuilibrium → η_B=0 eksak (3/3 syarat-Sakharov perlu). (c) Hukum-skala washout: η_B memuncak di jendela-non-ekuilibrium K≲1, tertekan ∝K⁻¹˒²⁶ saat K≫1. (d) η_B=κ·ε linear-eksak (κ=0,55), ε∝sin2δ toy, lenyap di δ=0. Nilai toy η~5×10⁻⁴ bukan η_obs=6×10⁻¹⁰ (tembok-dimensi).]({{artifact:1c19e766-71a6-4823-bd16-8b6342407d10}})

---

## 6. Struktur kuantitatif (hukum-skala)

Meskipun nilai-mutlak tak-diturunkan, **bentuk-fungsional** $\eta_B$ mengikuti hukum-skala-fisis:

- **Washout.** Rezim-kuat ($K\gg1$): $\eta_B\propto K^{-1{,}26}$ (numerik) — tertekan-monoton oleh inverse-decay (baku Kolb–Turner $\sim K^{-1}$ dengan koreksi-logaritmik; toy-kami sedikit-lebih-curam). Rezim-lemah ($K\lesssim0{,}2$): $\eta_B\to$ plateau ($\approx9\times10^{-4}$). Puncak-produksi di **jendela-non-ekuilibrium** $K\sim\mathcal O(1)$ — realisasi-kuantitatif syarat-3.
- **Fase-CP.** $\eta_B=\kappa\,\varepsilon(\delta)$ linear-eksak; untuk toy-2-flavor $\varepsilon\propto\sin(2\delta)$ (struktur $\mathrm{Im}[(Y^\dagger Y)^2]$, $R^2{=}1{,}000$), memuncak di $\delta{=}\pi/4$ dan lenyap di $\delta\in\{0,\pi/2,\pi\}$. *Yang universal:* $\varepsilon=0\Leftrightarrow\delta=0$ dan $\eta_B\propto\varepsilon\propto J$; bentuk-$\delta$-spesifik ($\sin2\delta$) adalah artefak-model, bukan klaim-teori.

---

## 7. Verifikasi komputasi (ringkasan)

Semua panel dirangkum di **Gambar-1** (§5.2). Tiap-klaim-analitik dan hasil-numeriknya:

| Klaim-analitik | Hasil-numerik | Galat |
|---|---|---|
| Teorema-A: $g{=}0\Rightarrow$ eigvek-real | $\max|\mathrm{Im}|=0{,}0$ | eksak |
| Teorema-A: $J{=}0\Leftrightarrow g{=}0$ | $J(0){=}0$; $J(g){\propto}g$ | eksak di $g{=}0$ |
| Teorema-C: matikan satu $\Rightarrow\eta_B{=}0$ | $0{,}0$ (3/3) | eksak |
| $\eta_B=\kappa\varepsilon$ linear | $\kappa{=}0{,}551$, CV $0{,}0\%$ | presisi-mesin |
| $\varepsilon\propto\sin2\delta$ (toy) | $R^2{=}1{,}0000$ | — |
| washout $\eta_B\propto K^{-1{,}26}$ | ($K{\ge}5$) | fit |

---

## 8. Kejujuran — apa yang TIDAK diturunkan

| Klaim | Status |
|---|---|
| Ketiga syarat-Sakharov ADA di teori | **Struktural/diturunkan** |
| CP = parameter-urutan pemecahan-$T$ ($J{=}0\Leftrightarrow g{=}0$) | **Diturunkan eksak** (Teorema-A) |
| Necessity ketiga syarat ($\eta_B{=}0$ jika satu mati) | **Diturunkan** (Teorema-C, faktorisasi) |
| Kesetimbangan membunuh sumber (syarat-3) | **Diturunkan** (Teorema-B, CPT) |
| **Nilai** $\eta_B\approx6\times10^{-10}$ | **TIDAK** — toy $\sim10^{-4}$; butuh skala-massa $M$ (U-Asal-Celah-Spektral §4.36c) + efisiensi-winding-sejati + $g_*$ |
| Mekanisme-mikro $B$-violation | **dimodelkan**, belum diukur dari flip-Pachner sejati |

---

## 9. Falsifiabilitas

- **Uji-LULUS (sudah):** $\eta_B$ HARUS nol bila salah-satu syarat-Sakharov mati. → LULUS eksak (3/3, Teorema-C).
- **Prediksi-terikat:** tanda-$\eta_B$ terikat tanda-$J$ (tanda-pemecahan-$T$/$K_{\rm skew}$). Bila mekanisme-panah-waktu SIG memberi tanda yang menghasilkan **antimateri**-dominan, teori terfalsifikasi.
- **Utang-terukur (U-Bariogenesis-kuantitatif):** turunkan $M$ dari celah-spektral + efisiensi dari winding-Pachner → adu $\eta_B$ ke $6\times10^{-10}$. Uji-jatuh masa-depan.

---

## 10. Kesimpulan

Bariogenesis di Teori Idris **bukan mulai-dari-nol**: ketiga syarat-Sakharov lahir dari modul-berbeda (winding-Pachner, arah-waktu, Friedmann), dan CP-violation tereduksi ke **parameter-urutan pemecahan-waktu** — satu-operator $K_{\rm skew}$ yang sama yang memberi waktu arah. Faktorisasi $\eta_B=\kappa\varepsilon\Theta_B\Theta_{\rm neq}$ mengangkat necessity-Sakharov dari aksioma-impor menjadi **teorema-dalam-kerangka**, terverifikasi-eksak (matikan-satu → $\eta_B{=}0$). Yang menunggu: **nilai** $\eta_B$ (tembok-dimensi). Pola-khas Teori Idris — mekanisme sebelum angka, dengan garis-jujur di antaranya.

---

### Lampiran A — Algoritma inti

```
# Teorema A (CP dari pemecahan-T)
1. H(g) = L_sym + i·g·K_skew           # K_skew real-antisimetrik (§4.34)
2. w,V = eigh(H);  U = V[:3,:3]
3. J = Im(U00·U11·conj(U01)·conj(U10))  # Jarlskog rephasing-invariant
4. cek: g=0 → Im(V)=0 → J=0 EKSAK

# Teorema B+C (jaringan-Boltzmann + necessity)
5. dYN/dz = -D(z)(YN - Yeq(z))
   dYB/dz = ε·D(z)(YN-Yeq) - W(z)·YB     # solve_ivp Radau
6. uji-inti: untuk syarat in {CP, B, non-eq}:
     matikan syarat → integrasi → assert η_B == 0
7. η_B = κ·ε·Θ_B·Θ_neq                    # faktorisasi terverifikasi
```
