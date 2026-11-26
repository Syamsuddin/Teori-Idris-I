# Serangan Celah-$\kappa_4$: P-flat Dijadikan Bergigi, dan Koreksi-Regime §4.41 (§4.41f)

**Pertanyaan (USER 'serang celah-κ4 — patok normalisasi ke bentuk-absolut Dowker–Glaser, lalu uji-ulang P-flat'):** apakah kegagalan P-flat (§4.41e) berasal dari normalisasi yang belum-dipatok?

**Vonis: celah TERPECAHKAN, tetapi BUKAN seperti dugaan. Normalisasi sudah-benar; yang salah adalah SETUP (suku-batas diamond) dan REGIME (margin-hierarki tipis). Setelah diperbaiki, P-flat BERGIGI — dan ia MENDAKWA titik-kerja §4.41 sebagai overclaim-interpretasi. Konstruktifnya: kriteria-hierarki berbasis-teorema memberi $c_{\rm hier}\propto\sqrt N$ yang BERTEMU jendela-P-flat, dan mekanisme BERTAHAN di sana (lebih-stabil).**

---

## 1. Normalisasi TERVERIFIKASI — dugaan-awal saya salah

Bentuk-kanonik (Benincasa–Dowker 2010; Dowker–Glaser 2013), $d{=}4$:
$$B_\epsilon\phi(x)=\frac{4}{\sqrt{6}\,\ell^2}\Big(-\phi(x)+\epsilon\sum_{y\prec x}f_4(n,\epsilon)\phi(y)\Big),\quad f_4=\sum_{k=0}^{3}b_k\binom{n}{k}\epsilon^k(1-\epsilon)^{n-k}$$

Perbandingan: $b{=}(1,-9,16,-8)$ **cocok**; pada $\epsilon{=}1$ implementasi tereduksi **tepat** ke operator-layer-tajam $(-1+n_1-9n_2+16n_3-8n_4)$. Prefaktor $4/(\sqrt6\ell^2)$ adalah **pengali-positif** → **tak-mengubah letak-nol**. Jadi 'celah-$\kappa_4$' **bukan** konstanta-hilang. Hipotesis-§4.41e itu **gugur**.

## 2. Tersangka-sebenarnya: batas + regime

**(i) Suku-batas.** Aksi-BD daerah-berhingga punya suku-batas sejati. Di causal-set, tetangga-kausal tersebar sepanjang kerucut-cahaya → kontaminasi-batas **tak-terbatas pada kulit-tipis**. Rerata-atas-**seluruh**-$x$ di diamond karenanya **tak-pernah** boleh nol.

**(ii) Regime.** Dengan $\epsilon{=}c/N$: $\tau_k/L$ **konstan** (tak-menyusut dengan $N$) — pada $c{=}5$, $\tau_k/L{=}1{,}40$: skala-smearing **melebihi ukuran-sistem**. Itu menjelaskan N-independensi $g$ yang §4.41e ukur.

## 3. P-flat BERGIGI (torus-silinder + bulk-restriction)

Setup-baru: $[0,T]\times\mathbb{T}^3$ (datar, $R{=}0$, **tanpa-batas-ruang**), rerata dibatasi ke bulk ($t>L$).

| $\epsilon$ | 0,25 | 0,10 | 0,08 | **0,06** | **0,05** | 0,04 | 0,02 |
|---|---|---|---|---|---|---|---|
| bracket (N=6000) | +0,146 | +0,078 | +0,048 | **−0,001** | **−0,031** | −0,063 | −0,136 |

- **Melintasi-nol**; konsisten-nol ($|b|<2$se) pada $\epsilon\in[0{,}05;0{,}08]$, yakni $\tau_k\approx3{,}4\,\ell$.
- Pada $\epsilon$-**tetap**, bracket **konvergen ke nol** saat $N$ naik ($\epsilon{=}0{,}05$: $-0{,}153\to-0{,}029\to-0{,}031$; $\epsilon{=}0{,}02$: $-0{,}376\to-0{,}173\to-0{,}136$) — **perilaku yang teorema-BD tuntut**. Implementasi **tervalidasi**.

## 4. P-flat mendakwa titik-kerja §4.41 (penurunan-INTERPRETASI)

| titik-kerja | $\epsilon$ (N=4000) | $\tau_k/\ell$ | $\tau_k/L$ | bracket | jarak-dari-nol |
|---|---|---|---|---|---|
| $c{=}5$ (§4.41) | 1,25×10⁻³ | 8,84 | **1,40** | −0,866 | **192σ** |
| $c^\star{=}7{,}43$ (§4.41e) | 1,86×10⁻³ | 8,01 | **1,27** | −0,587 | **85σ** |
| jendela-P-flat | 0,05–0,08 | 3,4 | 0,5 | ≈0 | <2σ |

Menyebut $\epsilon{=}c/N$ dengan $c\sim5$ sebagai 'mesoskala-Sorkin dalam regime-kontinum' adalah **overclaim**. Ini **penurunan-interpretasi**, **bukan** penurunan-mekanisme (§5).

## 5. Mekanisme BERTAHAN — dan lebih-stabil di jendela-berprinsip

Kriteria **balans-hierarki** $\ell\ll\tau_k\ll L$ (tuntutan-teorema-BD, **berbasis-literatur bukan post-hoc**): maksimalkan $\min(\tau_k/\ell,\;L/\tau_k)$ →
$$c_{\rm hier}=\frac{24}{\pi}\frac{\sqrt{NV}}{L^2}\;\propto\;\sqrt N\quad\Longrightarrow\quad \epsilon\propto N^{-1/2}\ (\textbf{bukan}\ N^{-1})$$

**Dua-kriteria-independen BERTEMU:** $\tau_k/\ell = 3{,}33$–$3{,}64$ (balans, analitik) vs $3{,}35$–$3{,}42$ (perlintasan-nol P-flat, terukur di torus) — sepakat **~5%**.

| regime | $\gamma_{\min}$ (2000→4000) | drift | manifold=min? | $g_{\rm man}$ drift |
|---|---|---|---|---|
| §4.41 $c{=}5$ | 0,0167→0,0172 | +2,7% | ✅ | — |
| **$c_{\rm hier}$ (berprinsip)** | 0,0546→0,0539 | **−1,4%** | ✅ | −1,8% |

Di jendela-berprinsip mekanisme **bertahan dan lebih-stabil**; KR ditekan **lebih-keras** ($g_{KR}$: +14→+21, tumbuh $\propto N$). Urutan aksi-murni chain<man<KR **identik** di kedua-regime.

## 6. Kejujuran

1. **Hipotesis-awal saya ($\kappa_4$ hilang) GUGUR** — dilaporkan apa-adanya; celahnya di setup+regime.
2. **Lever baru 2×** ($N{=}2000,4000$). Vonis-plateau lever-32× (§4.41d) diukur di keluarga $\epsilon{=}c/N$ — ia **wajib diuji-ulang** di keluarga $\epsilon\propto N^{-1/2}$. Belum dilakukan.
3. **Margin tumbuh hanya $\propto N^{1/8}$** → satu-dekade-hierarki butuh $N\sim10^6$. Ini **kendala-struktural** causal-set (bukan kelemahan-teori), tapi ia membatasi ketajaman-uji.
4. **Uji-teorema $\epsilon{=}1$ tak-konklusif** (se $\pm2{,}3$–$2{,}9$) — varians-BD-tajam, yang justru **memotivasi** smearing-Sorkin. Bukan-kegagalan, keterbatasan-varians.
5. Kedua-kriteria ($c_{\rm hier}$ vs $\epsilon^*$-P-flat) menyimpang lambat di $N$-besar → **garpu-teruji-kelak**.

## 7. Status A28 — perubahan-neto

| Aspek | Sebelum (§4.41e) | Sekarang (§4.41f) |
|---|---|---|
| P-flat | gagal (tak-bergigi) | **BERGIGI, tervalidasi-teorema** |
| normalisasi-$\kappa_4$ | tersangka-utama | **terverifikasi benar** |
| kriteria-$c$ | $c^\star$ post-hoc | **$c_{\rm hier}$ berbasis-teorema** ✅ |
| interpretasi $c{=}5$ | 'mesoskala-Sorkin' | **overclaim (diturunkan)** |
| mekanisme-4D | $c$-robust | **tetap $c$-robust, lebih-stabil di jendela-berprinsip** |

A28 **tetap AKTIF-BERISIKO**. Kemajuan-nyata: kriteria-$c$ kini **berbasis-teorema** (bukan post-hoc) — syarat-5 bergerak dari 'tak-ada-prinsip' ke 'ada-prinsip, tinggal uji-lever-panjang'. Untuk TUTUP: **uji-ulang plateau + empat-poros di keluarga $\epsilon\propto N^{-1/2}$ pada lever-panjang**.
