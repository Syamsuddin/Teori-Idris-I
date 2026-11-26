# U-Generasi-Rute1-R² — aksi turunan-tinggi eksplisit: κ>0 ada, tetapi ortogonal terhadap generasi

**Metodologi: CAEM — cabang komputasi (kurvatur-Regge diskret) + teorema (Gauss–Bonnet, teorema-indeks).**
**Cabang-hasil: NEGATIF-tegas dengan mekanisme JELAS.** Ini bukan kegagalan-noise (seperti ekstraksi-$a_2$ heat-trace di U-Generasi-DuaRute); ini pemisahan-struktural terukur: aksi-$R^2$ **ada dan positif**, tetapi hidup di sektor-metrik yang **buta** terhadap $b_1$ topologis yang menghitung generasi. Hierarki-kepercayaan: **kuat** (kurvatur-Regge = fungsi-eksak barisan-derajat; Gauss–Bonnet & blindness = presisi-mesin).

---

## 0. Latar & pertanyaan

U-Generasi-DuaRute memilih Rute-1 (sektor-$R^2$) sebagai satu-satunya jalur bertembok-lunak. Kegagalan di sana ($a_2$ heat-trace di noise-floor) bisa jadi artefak-regularisasi. **Rute-1 diperdalam:** bangun aksi-$R^2$ **eksplisit** dari kurvatur-diskret Regge — bukan mengintip koefisien-$a_2$ Seeley, melainkan langsung $\sum_v \delta_v^2$ — dan tanyakan: apakah ia memberi ketegaran $\kappa>0$, dan apakah $\kappa$ itu **memilih cacah-generasi**?

**Alat (graf-intrinsik).** Defisit-sudut Regge 2D pada permukaan-simplisial: $\delta_v=(6-\deg_v)\cdot\tfrac{\pi}{3}$ — **fungsi murni barisan-derajat**, jadi lahir-dari-graf tanpa penyetelan. Aksi:
$$S_{\rm EH}=\sum_v\delta_v\quad(\propto\!\int\! R),\qquad S_{R^2}=\sum_v\delta_v^2\quad(\propto\!\int\! R^2).$$

**Validasi Gauss–Bonnet:** $\sum_v\delta_v=2\pi\chi$ tepat pada permukaan-tertutup — torus $\chi{=}0\Rightarrow\sum\delta=0$ (terukur $0{,}0000$ di $L{=}6/8/10$). Alat sahih.

## 1. Aksi-$R^2$ eksplisit ADA dan κ>0

Disklinasi muatan-$Q$ (apex $\deg=6{-}Q$): $\delta_{\rm apex}^2=(Q\cdot\tfrac{\pi}{3})^2$ **kuadratik-eksak dalam $Q$** (fit $Q^2$-koefisien $=1{,}0000$), dengan ketegaran-geometrik $\kappa_{\rm geom}=(\pi/3)^2\approx1{,}097>0$.

**Ini mengoreksi baca-naif $\kappa=0$ dari U-Kunci-μ/κ.** Di sana energi-spektral (dan Seeley-$a_1$) tumbuh linear — benar, itu sektor-EH. Tetapi aksi-$R^2$ **eksplisit** memang punya $\kappa>0$ pada orde-yang-tepat. Suku-penstabil kuadratik **ada** di teori. Pertanyaan bergeser: apakah ia menstabilkan **cacah-generasi**?

## 2. Tetapi $R^2$ (metrik) ORTOGONAL terhadap $b_1$ (topologi)

Tiga uji, satu vonis:

**(a) Blindness terukur.** Torus-datar (semua $\deg 6$): $b_1{=}2$, $S_{R^2}{=}0$. Satu **flip-Pachner (2,2)** (topologi-invarian: $\chi,b_1$ konstan) menciptakan dua $\deg5$ + dua $\deg7$: $b_1$ tetap **2**, tetapi $S_{R^2}:0\to4$. **Aksi-$R^2$ berubah tanpa mengubah generasi** — ia mengukur konsentrasi-kurvatur metrik, bukan lubang topologis.

**(b) Generasi-terikat-lubang: $R^2$ linear.** Kasus-fisis U-Fermion (generasi = mode-nol terikat-lubang, $=b_1$). $n$ lubang-terpisah: $S_{R^2}=6n$ **LINEAR** ($n^2$-koefisien $=0{,}000$). Menambah generasi menambah $R^2$ **seperti-$\mu$** (biaya-linear-per-lubang), bukan $\kappa n^2$ penstabil. Tak ada minimum di $n$ berhingga.

**(c) Satu-satunya suku $b_1$-kuadratik gagal juga.** Kandidat penstabil-topologis: $(\int R)^2=(2\pi\chi)^2=(2\pi)^2(2-b_1)^2$. Tetapi (i) ia **nonlokal** (kuadrat-integral, bukan aksi-lokal sah), dan (ii) minimum $F(b_1)=\mu b_1+\kappa(2\pi)^2(2-b_1)^2$ ada di $b_1^\star=2-\mu/[2\kappa(2\pi)^2]\leq2$ untuk semua $\kappa>0$ — **tak-pernah 3**.

## 3. Vonis

$$\boxed{\ \text{Aksi-}R^2\ \text{eksplisit }\kappa>0\ \text{ADA — tetapi sektornya ORTOGONAL terhadap cacah-generasi.}\ }$$

**Mekanisme jelas, bukan noise.** Cacah-generasi $=b_1$ adalah **invarian-topologis** (teorema-indeks diskret, U-Fermion: $\dim\ker D=\sum$Betti). Aksi-$R^2=\sum\delta^2$ adalah fungsional **metrik** (kurvatur²) yang buta terhadap $b_1$: flip-Pachner memindahkannya bebas tanpa menyentuh topologi. Keduanya adalah **sektor-ortogonal** dari geometri-diskret. Menaruh suku-$R^2$ ke energi-bebas cacah-lubang berperilaku seperti $\mu$ (linear), bukan $\kappa n^2$; dan satu-satunya suku genuinely-$b_1$-kuadratik ($(\int R)^2$) nonlokal dan meminimum di $b_1\leq2$.

**Rute-1 kini TERTUTUP — dengan sebab yang dipahami penuh.** Bukan "belum ketemu"; melainkan "suku-penstabil hidup di sektor yang tak dapat melihat kuantitas yang perlu distabilkan". Ini melengkapi trilogi hasil-negatif cacah-generasi (topologi-dinamik → μ/κ → $R^2$), masing-masing menutup satu mekanisme-berbeda dengan bukti.

## 4. Konsekuensi untuk peta

- **Papan-skor #6: tetap 2+.** Tak berubah.
- **Ketiga jalur-lokal tertutup** dengan mekanisme: (i) dinamika-topologi tak-memilih (U-Distribusi-Lubang); (ii) μ/κ tak-terkunci κ=0 di sektor-EH (U-Kunci-μ/κ); (iii) $R^2$ punya κ>0 tapi ortogonal-topologi (di sini). **Cacah-3, jika diturunkan sama sekali, bukan dari aksi-geometrik** — ia harus datang dari struktur yang menyatukan sektor-topologis & sektor-internal (mis. syarat-anomali lintas-generasi, atau spektrum-Yukawa) — ranah di luar geometri-murni SIG saat ini.
- **Sikap jujur:** kemungkinan-nyata bahwa **cacah-3 adalah kondisi-batas/input semesta**, bukan teorema-turunan, kini harus dinyatakan sebagai hipotesis-hidup — bukan diasumsikan-dapat-diturunkan.

---

*Terhitung: Gauss–Bonnet $\sum\delta=2\pi\chi$ (torus $L{=}6/8/10$); aksi-$R^2$ apex disklinasi $Q{=}0$–$4$ ($\propto Q^2$); blindness flip-Pachner (torus $L{=}8$, $b_1$ konstan, $R^2\ 0\to4$); generasi-lubang $S_{R^2}{=}6n$ linear (torus $L{=}30$, $n{=}1$–$8$); minimisasi $(\int R)^2$. Figur: `tex/r2_action.png`. Handoff: `r2_action.json`.*