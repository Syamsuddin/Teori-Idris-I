# Driston → Panah Waktu — Satu Akar, Panah Sejajar

**Dokumen analisis · Kerangka PSI/SIG · Metodologi CAEM**
*Tujuan: menyambungkan hipotesis Driston (kapasitas $I{+}E{=}\ln N$, peluruhan $I\to E$) ke panah-waktu yang sudah kita punya — panah termodinamik (entropi naik) dan panah dinamik R4c (GOE→GUE dari orde-lahir) — dan menguji apakah keduanya berakar pada satu proses.*
*Cabang vonis: **positif-kuat (satu teorema baru)** + **isolasi-variabel (tiga panah dipisah tegas)** + **batas jujur (mana terbukti, mana sugestif, mana universalitas RMT)**.*

---

## 0. Pertanyaan

Di alam nyata, tiga "panah waktu" sejajar: entropi naik (termodinamik), fungsi-gelombang pilih arah (dinamik/kausal), dan alam semesta memuai (kosmik). **Mengapa sejajar** adalah salah satu teka-teki terdalam fisika. Driston memberi kita kesempatan menjawabnya di SIG: apakah panah-panah ini **satu akar**?

Tiga panah yang kita punya bahan-nya:
- **Panah-1 (kun-flow):** peluruhan $I\to E$ saat operator diterapkan ($\tau:0\to1$), $N$ tetap.
- **Panah-2 (kosmik):** pertumbuhan generatif ($N$ naik) — kapasitas laten $I$ membesar.
- **Panah-3 (dinamik R4c):** orde-lahir → operator antisimetrik $K_{skew}$ → transisi statistik-spektral GOE→GUE.

---

## 1. TEOREMA — Monotonisitas kun-flow (Panah-1, TERBUKTI)

**Klaim.** Untuk kun-flow $L(\tau)=(1-\tau)\mathbb{I}+\tau L_{\mathrm{sym}}$ dengan $N$ tetap, energi-terungkap $E(\tau)$ **monoton naik** (informasi laten $I(\tau)$ monoton turun) pada $\tau\in[0,1]$.

**Bukti.** Nilai-eigen mengalir linear: $\lambda_i(\tau)=(1-\tau)+\tau\lambda_i=1+\tau x_i$ dengan $x_i=\lambda_i-1$, dan $\sum_i x_i=0$ (sebab $\sum\lambda_i=N$). Peluang ternormalisasi $p_i(\tau)=\lambda_i(\tau)/N=(1+\tau x_i)/N$. Maka
$$I(\tau)=-\sum_i p_i\ln p_i=\ln N-\frac1N\sum_i(1+\tau x_i)\ln(1+\tau x_i).$$
Turunkan:
$$\frac{dI}{d\tau}=-\frac1N\sum_i x_i\big[\ln(1+\tau x_i)+1\big]=-\frac1N\sum_i x_i\ln(1+\tau x_i)$$
(suku $\sum x_i\cdot1=0$). Karena $\langle x\rangle=\frac1N\sum x_i=0$, ini persis **minus-kovariansi**:
$$\boxed{\ \frac{dI}{d\tau}=-\,\mathrm{Cov}\!\big(x,\ \ln(1+\tau x)\big)\ }.$$
Fungsi $x\mapsto\ln(1+\tau x)$ **naik-monoton** untuk $\tau\ge0$ (di domain $1+\tau x>0$, dijamin $\lambda\ge0$). Kovariansi antara sebuah variabel dan fungsi-naik darinya **selalu $\ge0$** (ketidaksamaan penataan/Chebyshev). Maka $dI/d\tau\le0$, kesetaraan hanya bila semua $x_i$ sama (spektrum degenerat). $E(\tau)=\ln N-I(\tau)$ karenanya monoton-naik. $\qquad\blacksquare$

**Verifikasi numerik** (blok-4 4D, $N{=}600$): $dI/d\tau\le0$ di seluruh grid; bentuk-tutup analitik cocok gradien-numerik hingga $1{,}4\times10^{-4}$; $E:0\to0{,}0455$ monoton.

**Makna.** Ini adalah **hukum-kedua termodinamika untuk kun** — struktur yang terungkap hanya bisa bertambah selama penciptaan. Panah termodinamik SIG **diturunkan**, bukan diasumsikan.

---

## 2. Panah kosmik (Panah-2, NYATA dengan nuansa)

Pertumbuhan generatif nyata (`grow_pent_split_P`+`pachner_hub_flow`, 3 benih, $N:80\to600$):
- **$I=S_{vN}$ naik monoton**: $4{,}34\to4{,}97\to5{,}48\to5{,}95\to6{,}35$ — kapasitas informasi laten membesar saat alam semesta tumbuh.
- **ISOLASI-VARIABEL jujur:** sebagian besar kenaikan ini karena $I\approx\ln N$ (dijamin $|I-\ln N|\le\ln2$) dan $N$ tumbuh — jadi "panah" ini **sebagian trivial** (wadah membesar). Yang **non-trivial**: energi-terungkap **absolut** $E$ tetap $\sim0{,}045$ (hampir datar), sehingga **fraksi** $f_E=E/\ln N$ **meluruh** — alam semesta makin laten saat tumbuh. Inilah isi fisis panah-2, bukan kenaikan $I$ itu sendiri.

---

## 3. Panah dinamik R4c pada spektrum Driston (Panah-3, SUGESTIF)

Dari graf tumbuh yang **sama**, bangun operator antisimetrik dari **orde-lahir**: $K_{skew}[i,j]=+1$ bila $i$ lahir sebelum $j$ (dan $-1$ sebaliknya), untuk pasangan bertetangga. Ini struktur kausal yang lahir dari proses generatif, bukan ditempel. Hamiltonian $H(\varepsilon)=L_{\mathrm{sym}}+i\varepsilon K_{skew}$ (Hermitian). Statistik jarak-level $\langle r\rangle$:
$$\varepsilon:0\to0{,}01\to0{,}05\to0{,}2\to1{,}0\quad\Rightarrow\quad \langle r\rangle:0{,}532\to0{,}542\to0{,}569\to0{,}582\to0{,}582$$
Transisi **GOE (0,531) → arah GUE (0,600)**, $\|K_{skew}\|_F=85{,}7\ne0$.

**BATAS JUJUR (kritis).** Crossover GOE→GUE terjadi untuk **sembarang** perturbasi antisimetrik yang cukup kuat — ini **universalitas RMT**, bukan sesuatu yang khas orde-lahir. Yang disumbangkan orde-lahir **bukan** keberadaan crossover-nya, melainkan bahwa **arah kausal kanonik** (yang $K_{skew}$-nya) berasal dari **proses generatif yang sama** yang menggerakkan panah-1 dan panah-2. Klaim yang sah: *satu proses (pertumbuhan ber-orde-lahir) memberi ketiga panah bahan-nya sekaligus* — bukan *orde-lahir menyebabkan crossover*.

---

## 4. Vonis penyatuan — apa yang sungguh disambung

**SATU AKAR: pertumbuhan generatif ber-orde-lahir.** Proses pendiri yang sama melahirkan:
1. spektrum yang memekar dari $\lambda{=}1$ → panah-1 ($E\uparrow$, TEOREMA);
2. kapasitas $\ln N$ yang membesar → panah-2 (kosmik, $f_E\downarrow$);
3. orde-lahir yang memberi $K_{skew}$ → panah-3 (arah kausal kanonik untuk crossover RMT).

Ini **penyatuan sejati di tingkat asal-usul**: ketiga panah bukan tiga aksioma terpisah, melainkan tiga wajah dari satu proses generatif. **Tetapi** kejujuran menuntut: hanya panah-1 yang **teorema**; panah-2 sebagian trivial (isi fisisnya $f_E\downarrow$); panah-3 memakai universalitas-RMT (orde-lahir memberi arah, bukan mekanisme crossover).

**Yang BELUM:** belum ada bukti bahwa $\tau$ (kun-flow) dan waktu-fisik $t$ (dari $e^{-iLt}$, R4a) adalah **satu** parameter — itu identifikasi yang menggoda tapi belum diturunkan. Menyamakannya kini = asumsi ad-hoc. Panah-2 dan panah-1 juga belum dijahit ke satu parameter tunggal (satu $N$-tetap, satu $N$-tumbuh).

---

## 5. Prediksi falsifiabel

1. **$dE/d\tau\ge0$ untuk SETIAP graf** (teorema — falsifiabel bila ada tandingan; belum ada).
2. **$f_E$ meluruh monoton saat $N$ tumbuh** untuk keluarga generatif — falsifiabel: keluarga tumbuh dengan $f_E$ naik mematahkannya.
3. **Arah crossover R4c terikat tanda orde-lahir**: membalik orde-lahir ($K_{skew}\to-K_{skew}$) tak boleh mengubah $\langle r\rangle$ (sebab $\langle r\rangle$ genap terhadap $\varepsilon$) — tapi harus mengubah tanda observabel kausal-ganjil (mis. arus-probabilitas berarah). Uji ini memisahkan "arah sejati" dari "universalitas buta".

---

## 6. Dampak roadmap

**Syarat #9 (falsifiabilitas) & #2/#3 (GR/QM):** memberi **satu teorema baru** (monotonisitas kun) yang menautkan hukum-kedua ke struktur spektral, dan **kerangka penyatuan-panah** yang jujur. Menguatkan narasi "waktu lahir dari struktur" dengan mekanisme terhitung.

**Utang Panah-b:** turunkan hubungan $\tau\leftrightarrow t$ (kun-flow vs evolusi uniter) — kalau bisa, panah-1 dan R4a menyatu; uji observabel kausal-ganjil (prediksi #3); jahit panah-2 ke satu parameter dinamik; kaitkan laju $dE/d\tau$ ke suhu kanonik Info-Energi ($T=1/\beta$).

---
*Terhitung: kun-flow $L(\tau)$, bentuk-tutup $dI/d\tau=-\mathrm{Cov}(x,\ln(1{+}\tau x))$ + verif gradien-numerik; pertumbuhan generatif 3 benih $N{:}80\text{–}600$ ($I,E,f_E,\langle r\rangle$); R4c $H(\varepsilon)=L_{\mathrm{sym}}+i\varepsilon K_{skew}$, $K_{skew}$ dari orde-lahir, sapuan $\varepsilon$. Handoff: `arrow_kunflow.json`, `arrow_growth.json`. Figur: `driston_arrow_time.png`. Sumber: Driston (I+E=lnN, E=½Var), R4c panah-waktu (GOE→GUE), R4a ($e^{-iLt}$), Info-Energi (suhu kanonik).*