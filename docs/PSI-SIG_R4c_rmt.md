# R4c — Statistik Spektral dan Kelas Universalitas Kuantum
### Penutup program kuantum: panah-waktu (R3-WHI) sebagai transisi GOE→GUE

**Hipotesis.** Anchor [U2.5] menemukan bahwa SIG tak-teratur memberi statistik jarak-nilai-eigen **Wigner–Dyson GOE** (kelas orthogonal, $\beta{=}1$) — penanda sistem kuantum-kacau dengan simetri-pembalikan-waktu (T) utuh. R4c menuntaskannya dua arah: (i) distribusi jarak-tingkat **$P(s)$ penuh** (bukan hanya rasio $\langle r\rangle$); (ii) uji apakah menyalakan operator non-Hermitian $K_{\rm skew}$ — pembawa **panah-waktu** dari R3-WHI — memicu transisi ke kelas **GUE** ($\beta{=}2$), kelas yang mendefinisikan pemecahan simetri-T.

**Signifikansi.** Ini menautkan dua ranah yang tampak terpisah: **panah-waktu termodinamik/kausal** (R3-WHI, arah orde-lahir) dan **kelas universalitas kuantum** (teori matriks-acak, Dyson 1962). Jika terbaca, ia bukti bahwa arah waktu SIG **bukan tempelan** melainkan tercetak di statistik spektral kuantumnya.

---

## 1. Pipeline dan validasi kebenaran-dasar

Dua pengukur: **rasio jarak-tingkat** $\langle r\rangle=\langle\min(s_i,s_{i+1})/\max(s_i,s_{i+1})\rangle$ (bebas-unfolding, robust) dan **$P(s)$** (butuh unfolding densitas lokal ke satuan). Divalidasi pada matriks acak sintetik:

| kelas | $\langle r\rangle$ ukur | $\langle r\rangle$ acuan (Atas–Bogomolny 2013) |
|---|---|---|
| Poisson (integrable) | 0,378 | 0,386 |
| **GOE** ($\beta{=}1$, T-utuh) | 0,533 | 0,5307 |
| **GUE** ($\beta{=}2$, T-pecah) | 0,606 | 0,5996 |

Pipeline **tervalidasi** — ketiga kelas pulih dalam ~1% acuan; $P(s)$ ter-unfold rerata-satuan.

---

## 2. Hasil inti: crossover GOE→GUE dari panah-waktu

![R4c — crossover GOE→GUE via K_skew: panah-waktu terbaca di statistik spektral]({{artifact:art_2298664d-063c-41eb-9714-3f2105ab0005}})

### 2.1 Konstruksi (tanpa asumsi ad-hoc)

Operator berparameter: $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$, dengan $K_{\rm skew}$ = **antisimetri orientasi urutan-lahir** ($i\prec j$ bila $i$ lahir lebih dulu) — persis operator adveksi/panah-waktu dari R3-WHI (§4.7 makalah). Suku $i\varepsilon K_{\rm skew}$ berperan sebagai **"fluks magnetik" pada graf**: ia membuat amplitudo lompatan maju $\ne$ mundur, memecah simetri-T, **sambil menjaga $H$ tetap Hermitian** (spektrum real). Verifikasi $\forall\varepsilon$: $|H-H^\dagger|_{\max}=0$, $\mathrm{Im}(\lambda)_{\max}=10^{-15}$; sedangkan $|H-H^*|=1{,}0\ne0$ (T pecah). Tak ada parameter bebas selain $\varepsilon$ yang **memang** kita sapu.

### 2.2 Transisi terukur (random_sphere N=2200)

| $\varepsilon$ | $\langle r\rangle$ | kelas |
|---|---|---|
| 0 | **0,539** | GOE (T-utuh) |
| 0,003 | 0,579 | crossover |
| 0,01 | 0,588 | GUE |
| 0,1 | 0,606 | GUE |
| 1,0 | 0,602 | GUE |

**[U-R4c.1]** Pada $\varepsilon{=}0$, SIG yang lahir adalah **GOE** (0,539) — kuantum-kacau, T-simetrik. Menyalakan panah-waktu $K_{\rm skew}$ mendorong sistem ke **GUE** (~0,60). $P(s)$ penuh mengonfirmasi: repulsi tingkat pada $s\to0$ naik dari **$P\propto s^1$** (GOE) ke **$P\propto s^2$** (GUE) — kedua ujung cocok surmise Wigner tanpa parameter-fit.

### 2.3 Crossover tajam — dan mengapa itu justru benar

Transisi **sudah GUE di $\varepsilon\approx0{,}01$** — sangat tajam. Ini **bukan** artefak; ia prediksi teori matriks-acak: skala crossover $\varepsilon_c\sim N^{-1/2}$ (untuk $N{=}2200$, $\varepsilon_c\approx0{,}02$). **[U-R4c.2] Implikasi fisis mendalam:** di limit termodinamik ($N\to\infty$), $\varepsilon_c\to0$ — artinya **panah-waktu sekecil apa pun mendorong sistem sepenuhnya ke GUE**. Simetri-T pada SIG makroskopik adalah **titik tak-stabil**: begitu ada orientasi orde-lahir (dan teori kita **selalu** punya, via P3-KV Panah Tunggal), kelas universalitas kuantumnya GUE. Panah-waktu tak bisa "hampir tak ada" — ia biner di limit besar.

---

## 3. Makna bagi teori

**[U-R4c.3] Panah-waktu tercetak di spektrum kuantum.** Arah orde-lahir (P3, panah waktu Fase C) dan kelas universalitas kuantum (GOE↔GUE) adalah **manifestasi dari satu struktur**. Panah-waktu SIG bukan label tambahan — ia terbaca langsung di statistik jarak-nilai-eigen operatornya. Ini menyatukan thread **arah-waktu** (White Hole, R3-WHI) dengan thread **kuantum** (R4).

**[U-R4c.4] Trilogi spektral lengkap — satu spektrum, tiga wajah + satu tuas.** Program R4 kini menutup gambaran:
- **[U2.5]** statistik Wigner–Dyson → SIG = matriks-acak kuantum.
- **R4a** revival dinamis → dinamika kuantum sejati (balistik + Loschmidt).
- **R4b** faktor dekoherensi ($\gamma=$ Loschmidt) → kaidah Born sebagai epistemik.
- **R4c** kelas universalitas + **tuas** $K_{\rm skew}$ → panah-waktu memilih GOE vs GUE.

Keempat dibaca dari **operator yang sama** $L_{\rm sym}$ (dan perturbasi panah-waktunya). Konsistensi internal ini adalah bukti terkuat bahwa struktur kuantum teori **koheren**, bukan tempelan.

**[U-R4c.5] Jembatan ke tiga kelas Dyson.** SIG merealisasikan dua dari tiga ensemble Wigner–Dyson: **GOE** (T-simetrik, $L_{\rm sym}$ real) dan **GUE** (T-pecah, $+iK_{\rm skew}$). Kelas ketiga (GSE, simplektik) menuntut simetri Kramers (spin-½); ketiadaannya di SIG saat ini adalah **prediksi**: struktur informasi murni tak punya spin intrinsik — konsisten dengan materi belum lahir di kerangka ini.

---

## 4. Neraca R4c

| komponen | status | catatan |
|---|---|---|
| pipeline RMT ($\langle r\rangle$, $P(s)$) | ✅ tervalidasi | GOE/GUE/Poisson pulih ~1% |
| SIG lahir = GOE pada $\varepsilon{=}0$ | ✅ | $P(s)\propto s^1$, cocok surmise |
| crossover GOE→GUE via $K_{\rm skew}$ | ✅ **tegas** | ⟨r⟩ 0,539→0,60; $s^1\to s^2$ |
| skala $\varepsilon_c\sim N^{-1/2}$ (T-breaking biner di limit) | 🟡 | teramati tajam; uji multi-$N$ eksplisit = lanjut |
| GSE (kelas ketiga) absen | ✅ prediksi | tak ada spin di informasi murni |

**Vonis R4c:** **panah-waktu SIG terbaca sebagai transisi kelas universalitas kuantum GOE→GUE** — sebuah tautan tak-terduga antara arah-waktu kausal (R3-WHI) dan teori matriks-acak. SIG yang lahir adalah sistem kuantum-kacau sejati, dan orientasi orde-lahirnya menentukan kelas simetri kuantumnya. Program kuantum R4 **ditutup** dengan gambaran koheren: substrat informasi kuantum-siap ([U2.5]), kuantum secara dinamika (R4a), memberi kaidah Born sebagai epistemik (R4b), dan kelas universalitasnya dikcontrol panah-waktu (R4c).

---

## 5. Reproduksibilitas
- $\langle r\rangle$: bebas-unfolding, jendela tengah-spektrum $[0{,}1N,0{,}9N]$.
- $P(s)$: unfolding polinomial derajat-12 pada tangga-spektral, jendela tengah.
- Validasi: GOE $=(G+G^\top)/\sqrt2$, GUE $=(C+C^\dagger)/\sqrt2$, $N{=}2500$.
- Crossover: $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$; $K_{\rm skew}=K-K^\top$, $K_{ij}=1$ bila $i\prec j$ bertetangga; `random_sphere` N=2200; $\varepsilon\in\{0,\dots,1\}$.
- Surmise: GOE $\frac\pi2 s\,e^{-\pi s^2/4}$, GUE $\frac{32}{\pi^2}s^2 e^{-4s^2/\pi}$, Poisson $e^{-s}$.
- Handoff: `handoff/r4c_valid.json`, `handoff/r4c_cross.json`. Figur: `sig_R4c_rmt.png`.

*Sumber: `PSI-SIG_Ranah_Kuantum.md` ([U2.5]), `PSI-SIG_R4a_uniter.md`, `PSI-SIG_R4b_born.md`, `PSI-SIG_R3WHI_kskew.md` ($K_{\rm skew}$). Referensi: F. J. Dyson, J. Math. Phys. **3**, 1199 (1962) (tiga ensemble); O. Bohigas, M. Giannoni, C. Schmit, Phys. Rev. Lett. **52**, 1 (1984); Y. Atas dkk., Phys. Rev. Lett. **110**, 084101 (2013) (rasio $\langle r\rangle$).*
