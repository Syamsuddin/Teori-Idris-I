# U-Kunci-μ/κ — uji-penentu penguncian rasio-kopling ke skala-Planck (cacah-generasi)

**Metodologi: CAEM — cabang komputasi (uji-hipotesis langsung atas spektrum-SIG).**
**Cabang-hasil: NEGATIF-tegas (falsifikasi mekanisme-spesifik).** Hierarki-kepercayaan: pengukuran-numerik **positif-kuat** (presisi-mesin, N-invarian); interpretasi **kuat**; utang-tersisa dinyatakan eksplisit.

---

## 0. Pertanyaan

U-Distribusi-Lubang (hasil-negatif sebelumnya) melokalisasi utang cacah-generasi menjadi satu pertanyaan tajam. Model energi-bebas gas-cacat berinteraksi,
$$F(n)=\mu\,n-\tfrac12\bar c\,n(n{-}1)\langle 1/r\rangle+\kappa\,n^2,$$
memberi posisi-puncak $n^\star=\mu/(2\kappa)$. Maka **cacah-generasi $=3 \Leftrightarrow \mu/\kappa=6$**. Selama $\mu/\kappa$ bebas, angka-3 adalah input. **Pertanyaan U-Kunci-μ/κ:** apakah $\mu$ (biaya-inti-cacat) dan $\kappa$ (ketegaran-kurvatur) **keduanya terpaku ke skala-Planck** — seperti $G$ di U7 — sehingga rasio $\mu/\kappa$ menjadi **bilangan-murni** (skala-Planck batal) yang bisa bernilai 6?

Strategi: **ukur $\mu$ dan $\kappa$ langsung dari spektrum graf-SIG nyata**, bukan dari model-analitik. Biarkan graf menjawab.

## 1. Pengukuran

**Baseline (panel a).** Kisi-segitiga di torus ($L\times L$, semua derajat-6, $\chi=0$, tanpa-batas): mean-$\lambda=1$ eksak dan energi-spektral datar $E=\tfrac12\mathrm{Var}(\lambda)=\tfrac{1}{12}$ **invarian-terhadap-$N$** ($L=10\ldots18$). Titik-nol yang bersih.

**Biaya-inti $\mu$ (panel b).** Injeksi $n$ cacat (vacancy) terpisah, ukur biaya-spektral ekstensif $\Delta E=\sum_k(\lambda_k-1)^2$ relatif graf-datar seukuran:
- $\Delta E = \mu\,n$ **LINEAR eksak**, dengan **$\mu=0{,}180$/cacat**.
- **N-invarian:** slope identik di $L=18$ dan $L=22$ (0,180); $L=14$ hanya deviasi-ukuran-hingga kecil (0,1822).

**Ketegaran-kurvatur $\kappa$ (panel c).** Disklinasi muatan-$Q$ (kerucut deras defisit-sudut $Q\pi/3$), ukur $\Delta E(Q)$:
- $\Delta E = 0{,}0253\,Q$ **LINEAR eksak** — **koefisien-$Q^2$ (ketegaran $\kappa$) $= -3{,}5\times10^{-15}$ = NOL presisi-mesin** (residual fit $10^{-32}$).
- **Penalti-konsentrasi $=0$ eksak:** biaya $n$ disklinasi-muatan-1 terpisah $=$ biaya satu disklinasi-muatan-$n$ (tak ada ongkos untuk memusatkan kurvatur).
- **Bukti-silang sektor-gravitasi:** koefisien Seeley $a_1/a_0\propto R$ juga **linear** dalam $Q$ (koefisien-$Q^2\sim10^{-4}$, nol) — persis watak Einstein–Hilbert ($\int R$), bukan $\int R^2$.

## 2. Vonis (panel d)

$$\boxed{\ \kappa = 0\ \text{(presisi-mesin)}\quad\Rightarrow\quad \mu/\kappa\to\infty\ }$$

**Tak ada suku $\kappa n^2$ untuk dikunci.** Energi-spektral (dan aksi-gravitasi $a_1$) tumbuh **linear** dalam muatan-kurvatur; cacat hanya **saling-tarik** (Casimir, cocok U-Gaya-Driston) tanpa penstabil-positif. Suku $\kappa n^2$ pada model U-Distribusi-Lubang adalah **ansatz Gauss–Bonnet yang DIPASANG**, bukan yang **lahir** dari spektrum. Penguncian-Planck (rute-U7) tak bisa menyelamatkan cacah-generasi: kuantitas yang hendak dikunci **tidak ada**.

**Ini falsifikasi tegas, bukan kegagalan.** Kita menutup jalur-harapan kedua secara definitif (setelah U-Distribusi-Lubang menutup yang pertama). Sikap ini — mengukur $\kappa$ dari spektrum, bukan mengasumsikannya, lalu melaporkan nol — adalah inti disiplin falsifiabilitas: kerja-ToE sering "menurunkan 3" dari suku yang diam-diam dipasang; kita menolak itu dua kali.

## 3. Nilai & arah

- **Papan-skor #6: tetap 2+ (tak turun, tak naik).** Mekanisme-generasi genuin (U-Fermion-Generasi) tetap berdiri; modul-ini mempersempit utang lebih jauh.
- **Utang cacah-3 kini terlokalisasi maksimal:** ia **tak** dari topologi-dinamik (U-Distribusi-Lubang), **tak** dari penguncian $\mu/\kappa$ (di sini) — karena tak ada stabilizer-$\kappa$ di aksi orde-Einstein–Hilbert. **Satu-satunya jalur tersisa:** stabilizer harus datang dari **sektor $R^2$ / koefisien Seeley $a_2$** (gravitasi turunan-tinggi) — yang **belum ada** di teori. Prasyarat baru yang tegas.
- **Rute-alternatif** (independen dari topologi-lubang): cacah-generasi dari **struktur-rasa Dirac–Kähler + orbifold/staggering Kogut–Susskind**.

---

*Terhitung: baseline torus-segitiga $E{=}1/12$ ($L{=}10\text{–}18$); biaya-inti $\mu$ vacancy-terpisah ($L{=}14/18/22$, ekstensif $\sum(\lambda{-}1)^2$); ketegaran $\kappa$ disklinasi-kerucut muatan $Q{=}0\text{–}3$ + penalti-konsentrasi; bukti-silang $a_1/a_0$. Figur: `tex/mukappa_lock.png`. Handoff: `mukappa_lock.json`.*