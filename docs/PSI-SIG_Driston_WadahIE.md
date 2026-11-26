# Hipotesis Driston — Wadah Ber-Kapasitas Tetap $I{+}E$

**Dokumen analisis · Kerangka PSI/SIG · Metodologi CAEM**
*Intuisi USER (Idris): "entitas fundamental ibarat wadah berisi energi & materi berkomposisi dinamis; isi total = $E_{\text{Planck}}$; via kesetaraan E–I: saat $E{=}E_P$ maka $I{=}0$, saat $E{=}0$ maka $I{=}I_{\max}\equiv E_P$; Driston ber-$E{=}0,I{=}I_{\max}$ berada di era $t<0$; alam semesta kini = banyak Driston dgn $I$ meluruh menjadi $E$."*
*Cabang vonis: **positif-kuat** (realisasi matematis eksak: matriks-kepadatan graf, $I+E$ kekal, plafon $\ln2$) + **isolasi-variabel** (dua makna "informasi" dipisah tegas) + **batas jujur** (kalibrasi vs penurunan, sama pelajaran [K5.1]).*

---

## 0. Penajaman konseptual (wajib sebelum matematika)

Temuan lama kita sudah memaku **$I=E$ identik**: $E_{\text{total}}=\mathrm{Tr}(L_{\mathrm{sym}})=N=$ kandungan-informasi (Info-Energi P1). Intuisi Driston menuntut hal **berbeda**: $I$ dan $E$ sebagai **jungkat-jungkit** berjumlah-tetap. Keduanya rukun bila kita bedakan **dua makna informasi**:

- **Informasi struktural** $=E=N$ (yang sudah dibuktikan) — "berapa banyak yang ADA".
- **Informasi laten** $I$ — "berapa banyak yang BELUM terungkap / potensi tersembunyi". Driston bermain di sumbu ini.

Ini bukan revisi; ini **lapisan kedua** yang tepat = **teori-informasi kuantum** atas graf.

---

## 1. Realisasi matematis eksak (tanpa asumsi ad-hoc)

Definisikan **matriks-kepadatan graf** — objek kuantum sah (PSD, jejak-1):
$$\rho \;=\; \frac{L_{\mathrm{sym}}}{N}, \qquad \mathrm{Tr}\,\rho = \frac{\mathrm{Tr}\,L_{\mathrm{sym}}}{N}=\frac{N}{N}=1,\quad \rho\succeq0\ \text{(sebab }\lambda\in[0,2]\text{)}.$$
Nilai-eigen ternormalisasi $p_i=\lambda_i/N$ adalah **distribusi peluang** ($\sum p_i=1$). Maka:

$$\boxed{\,I \;=\; S_{\text{vN}}(\rho) \;=\; -\!\sum_i p_i\ln p_i \quad(\text{informasi laten})\,}$$
$$\boxed{\,E \;=\; \ln N - I \;=\; D_{\text{KL}}(\rho\,\|\,\rho_{\text{maks-campur}}) \quad(\text{energi/negentropi terungkap})\,}$$

**Kapasitas tetap** (= "$E_{\text{Planck}}$" Driston, versi tak-berdimensi):
$$\boxed{\,I + E = \ln N \quad\text{(eksak, konstan)}\,}$$

Dua batas Driston langsung jatuh:
- $\rho$ maksimal-campur (semua $\lambda_i=1$): $I=\ln N=I_{\max}$, $E=0$ — **Driston era $t<0$**.
- $\rho$ maksimal-murni ter-struktur: $E$ maksimum, $I$ minimum.

Perhatikan **$E_{\text{total}}=\sum\lambda_i=N$ tetap kekal** (identitas jejak lama) — jadi ada DUA besaran kekal: energi-total spektral ($=N$) DAN kapasitas $I{+}E$ ($=\ln N$). Konsisten sepenuhnya dengan Info-Energi.

---

## 2. Hasil numerik (semua terverifikasi)

### 2.1 Plafon spektral $E \le \ln 2$ — temuan tak-terduga & tegas
Karena $\lambda\in[0,2]$ dan $\sum\lambda=N$, negentropi **tak pernah melebihi $\ln 2$ (= 1 bit)**. Verifikasi: **dimer-gas** (matching; separuh $\lambda{=}0$, separuh $\lambda{=}2$) mencapai $E=0{,}6931=\ln2$ persis. Artinya: "wadah penuh energi terungkap" $\neq$ $E{=}E_P$ naif — struktur maksimum SIG dibatasi 1 bit per mode, dan menuntut **fragmentasi** (bukan geometri mulus).

### 2.2 Alam semesta $\approx$99% LATEN
| Driston (geometri) | $N$ | $I$ | $E$ | $f_E=E/\ln N$ |
|---|---:|---:|---:|---:|
| $K_N$ homogen (tak-terdiferensiasi) | 400 | 5,989 | 0,003 | 0,00 |
| benih 'kun' $K_6$ ($S^4$) | 6 | 1,609 | 0,182 | **0,10** |
| cincin 1D | 400 | 5,685 | 0,307 | 0,05 |
| torus $Z^2$ | 484 | 6,039 | 0,143 | 0,02 |
| torus $Z^4$ | 1296 | 7,100 | 0,067 | 0,01 |
| blok-4 R3k (4D) | 600 | 6,352 | 0,045 | 0,01 |
| dimer-gas (terungkap maks) | 600 | 5,704 | 0,693 | 0,11 |

Semua geometri **nyata** duduk di $f_E\lesssim0{,}05$ — **energi terungkap cuma 1–5%**, sisanya laten. Ansambel 5 blok-4 berkerumun di $f_E\approx0{,}007$ (99,3% laten, sebaran sempit). Ini **menyokong gambar Idris**: alam semesta = lautan Driston yang mayoritas isinya masih $I$ (laten), sedikit yang sudah meluruh jadi $E$.

### 2.3 Jungkat-jungkit terverifikasi via "kun bertahap"
Lintasan $L(\tau)=(1-\tau)\mathbb{I}+\tau L_{\mathrm{sym}}$, $\lambda_\tau=(1-\tau)+\tau\lambda$ (analitik):
- $\tau=0$: $I=\ln N$ (=6,397 di $N{=}600$), $E=0$ — **informasi murni, operator belum bekerja**.
- $\tau=1$: geometri penuh, $I=6{,}352$, $E=0{,}045$.
- **$I$ turun monoton, $E$ naik monoton**; **$\Sigma E=N$ konstan** sepanjang lintasan (simpangan $10^{-13}$).

Inilah "kun" (penciptaan) sebagai **peluruhan $I\to E$** — persis intuisi Idris, kini sebagai lintasan di ruang-fase Driston menuju dinding $\ln2$.

---

## 3. Vonis (disiplin tiga-cabang CAEM)

### 3.1 POSITIF-KUAT → realisasi eksak
Intuisi Driston **bisa diwujudkan tepat** dalam SIG: $\rho=L_{\mathrm{sym}}/N$ memberi $I$ (entropi von Neumann) & $E$ (negentropi) dengan **$I{+}E=\ln N$ kekal** — persis "wadah berkapasitas tetap berkomposisi dinamis". Kedua batas ($E{=}0,I{=}I_{\max}$ dan sebaliknya) jatuh alami. Ini **memperkaya** Info-Energi, bukan menggantikannya.

### 3.2 ISOLASI-VARIABEL → dua "informasi"
Yang lama ($I{=}E{=}N$, struktural) dan yang baru ($I$ laten $\leftrightarrow E$ negentropi) adalah **sumbu berbeda**. Tanpa pemisahan ini orang bisa salah-kira Driston membantah temuan lama. Yang jujur: dua lapisan, dua besaran-kekal ($N$ dan $\ln N$).

### 3.3 BATAS JUJUR (konsisten [K5.1] & neraca-dimensi)
- **"$E_P$ sebagai nilai SI absolut" MUSTAHIL dari graf** — graf bebas-skala hanya beri RASIO/besaran tak-berdimensi. "$I_{\max}\equiv E_{\text{Planck}}$" adalah **KALIBRASI** ("1 unit kapasitas = $E_P$"), bukan penurunan. Sama persis pelajaran panjang-Planck spektral.
- **Plafon $\ln2$, bukan $E_P$**: negentropi spektral SIG dibatasi 1 bit, tak bisa "diisi sampai $E_P$" tanpa kalibrasi terpisah.
- **"Era $t<0$"**: $\tau{=}0$ (semua $\lambda{=}1$, $E{=}0$) adalah keadaan pra-operator = pra-geometri = "sebelum kun". Sah sebagai keadaan-batas ontologis (lauhil mahfuz), TAPI "$t<0$" bukan waktu-berjalan (waktu lahir dari struktur; tanpa struktur tak ada $t$). Lebih tepat: **"di luar waktu"** (sesuai ontologi generatif Idris), bukan "$t$ negatif".
- **"materi" dalam wadah**: dokumen ini baru sentuh $I/E$; kaitan ke materi (keadaan-terikat cacat, arah-1) belum dijahit — Driston yang meluruh melahirkan geometri+energi, materi = cacat di atasnya (utang).

---

## 4. Makna & dampak roadmap

**Menyokong kosmologi Idris (syarat #8):** memberi gambar mikro yang eksak dan falsifiabel untuk "penciptaan sebagai peluruhan informasi→energi", dengan dua hukum-kekal ($N$, $\ln N$) dan plafon $\ln2$. Ini bahan kuat untuk sektor kosmologi yang selama ini baru di tingkat 1 (U-K2 gugur).

**Prediksi falsifiabel Driston (tak-berdimensi, sejati):**
1. $I+E=\ln N$ eksak untuk **setiap** graf (sudah lolos).
2. $E \le \ln 2$ — **tak ada** SIG dengan negentropi > 1 bit (sudah lolos; dimer-gas menyentuh).
3. Geometri emergen realistis ⇒ $f_E \ll 1$ (99% laten) — falsifiabel: temukan geometri-4D dengan $f_E$ besar ⇒ patah.

**Membuka:**
- **panah-waktu Driston:** apakah $\tau$ (kun bertahap) $\equiv$ waktu termodinamik? kaitkan $E(\tau)$ ke entropi Info-Energi & suhu kanonik $T=1/\beta$.
- **peluruhan sebagai dinamika:** laju $dE/d\tau$ = laju penciptaan; adakah "waktu-paruh" Driston?
- **materi dalam Driston:** cacat (arah-1) sebagai eksitasi di atas Driston tergeometrikan.
- **kalibrasi kosmologis:** kaitkan $f_E$ ansambel ke kerapatan-energi teramati (jembatan ke $\Omega$).

**Utang Driston-b:** jahit ke panah-waktu & suhu kanonik; laju-peluruhan sebagai dinamika; kaitan materi; kalibrasi $f_E\to\Omega$.

---
*Terhitung: $\rho=L_{\mathrm{sym}}/N$; $I=S_{\text{vN}}=-\sum p\ln p$, $E=\ln N-I$; 7 geometri ($K_N$, benih $K_6$, cincin, torus $Z^{2,4}$, blok-4 R3k, dimer-gas); lintasan kun $L(\tau)=(1-\tau)\mathbb{I}+\tau L_{\mathrm{sym}}$ analitik; ansambel 5 blok-4. Handoff: `handoff/driston.json`. Figur: `driston_hypothesis.png`. Sumber: Info-Energi (I=E=N), [K5.1] panjang-Planck (kalibrasi vs penurunan), R5/R3k (blok-4), $\hbar=1$.*