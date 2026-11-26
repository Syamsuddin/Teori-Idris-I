# U-CMB penuh — spektrum-fluktuasi primordial via pembekuan-horizon

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-BERSYARAT (mekanisme bekerja; satu langkah kunci masih ber-syarat).** Lanjutan U-CMB (yang menemukan spektrum-vakum-statik BIRU, $n_s{=}2{,}9$). Di sini dinyalakan **mekanisme pembekuan-horizon** (mode dibekukan saat melintasi horizon-kausal di fase de Sitter). **Hasil: $n_s$ MELUNCUR $2{,}9\to1$** — skala-invarian jatuh dari identitas graf $\rho=E/V=N/N=1$. Lebih jauh, rantai-ber-syarat $n_s=5-d_s$ memberi **$n_s=5-4{,}035=0{,}9650$** vs CMB teramati **$0{,}9649$** (selisih $10^{-4}$). **Disiplin-jujur tiga-lapis**: Tier-1 ($n_s{=}1$) kokoh; Tier-2 (tilt $=5{-}d_s$) tantalizing tetapi ber-syarat justifikasi-volume; Tier-3 (resep-beku) impor dari QFT-baku, belum diturunkan dari graf.

---

## 0. Latar & pertanyaan

U-CMB (tahap-1) menemukan: spektrum-**vakum-statik** dari mode-getar $L_{\rm sym}$ graf **biru-condong** ($n_s\approx d$; 4D → 2,9), jauh dari CMB ($n_s{=}0{,}965$). Diagnosis: skala-invarian bukan sifat-statik, melainkan **hasil-proses** — mekanisme pembekuan-horizon (seperti inflasi-baku). Pertanyaan tahap-2: **gabungkan pemuaian $a(t)$ (U-Friedmann) dengan evolusi-mode; hitung amplitudo saat tiap-mode melintasi horizon; apakah $n_s$ meluncur dari 2,9 menuju ~1?**

![U-CMB penuh: mekanisme pembekuan-horizon mengubah spektrum-vakum biru menjadi datar; n_s meluncur 2,9→1→0,965; relasi n_s=1−3(1+w) dan koneksi ber-syarat n_s=5−d_s]({{artifact:850f2947-99d1-48d1-8f4c-7511a407687e}})

## 1. Mekanisme (standar QFT-ruang-lengkung — Tier-3, impor)

Mode dengan bilangan-gelombang-komoving $k$ melintasi horizon-Hubble saat $k=aH$. Pada saat-lintas, amplitudo-fluktuasi **dibekukan** pada nilai yang diberikan laju-pemuaian:
$$\Delta^2(k)=\left[\frac{H(a_{\rm cross})}{2\pi}\right]^2 .$$
Ini **resep-baku Mukhanov** (fluktuasi-medan di ruang-de-Sitter), yang **kita impor** — bukan turunan-graf. (Ini utang-Tier-3, §4.)

Dengan kontinuitas-energi $\rho\propto a^{-3(1+w)}$ dan $H^2\propto\rho$:
$$H\propto a^{-\tfrac{3}{2}(1+w)}\;\Rightarrow\; \Delta^2(k)\propto k^{-3(1+w)}\;\Rightarrow\; \boxed{n_s-1=-3(1+w)} .$$

## 2. Hasil — $n_s$ meluncur $2{,}9\to1$ (Tier-1, kokoh)

Eigenmode $L_{\rm sym}$ lattice-4D ($8^4$), $k=\sqrt\lambda$; amplitudo dari resep-beku, bukan vakum-instan.

| skenario | $w$ | $n_s$ | status |
|---|---|---|---|
| statik (vakum-instan) | — | 2,906 | BIRU — gagal |
| beku-horizon | −1,000 | **1,0000** | skala-invarian |
| beku-horizon | −0,995 | 0,9849 | — |
| beku-horizon | −0,988 | 0,9633 | ≈ CMB |
| beku-horizon | −0,940 (Driston-kosmo) | 0,8022 | terlalu-merah |

**Kunci Tier-1 (kokoh, jatuh-gratis dari graf):** fase de Sitter TI **bukan asumsi** — ia identitas. Energi-total $E=\mathrm{Tr}\,L_{\rm sym}=N$ (eksak, jejak spektrum $[0,2]$). Volume $V=a^4=N$ (cacah-simpul, $a{=}N^{1/4}$). Maka $\rho=E/V=N/N=1$ **konstan** $\Leftrightarrow w=-1\Leftrightarrow H$ konstan $\Leftrightarrow$ de Sitter. Substitusi: **$n_s=1$ eksak** — spektrum Harrison–Zel'dovich. Jadi mekanisme mengubah biru→datar **memakai fase-de-Sitter yang sudah terkunci** (kun-flow, $w\approx-1$), tanpa parameter-baru.

## 3. Tilt-merah dan relasi $n_s=5-d_s$ (Tier-2, tantalizing tapi BER-SYARAT)

CMB **tidak** tepat-skala-invarian; ada tilt-merah kecil $n_s=0{,}9649$. Dari mana? Perhatikan rantai berikut, yang **harus dibaca dengan hati-hati**:

- energi $E=\mathrm{Tr}\,L_{\rm sym}=N$ (memakai skala $a^4=N$);
- **jika** volume-fisis yang relevan adalah **volume-spektral** $V=a^{d_s}$ (bukan cacah-simpul $a^4$), dengan $d_s$ = dimensi-spektral (independen, dari U-FSS);
- maka $\rho=E/V=N\cdot a^{-d_s}=a^{4-d_s}$, memberi $3(1+w)=d_s-4$;
- $\Rightarrow\; n_s-1=-(d_s-4)\;\Rightarrow\;\boxed{n_s=5-d_s}$.

Dengan $d_s=4{,}035$ (dari U-FSS, **diekstrapolasi $N\to\infty$, $R^2{=}1{,}0$, sepenuhnya independen dari CMB**):
$$n_s=5-4{,}035=0{,}9650 \quad\text{vs}\quad n_s^{\rm obs}=0{,}9649\ \text{(Planck 2018)},\qquad |\Delta|=10^{-4}.$$

**Ini terlalu-dekat untuk kebetulan-total, tetapi terlalu-berbahaya untuk diklaim mentah.** Kehati-hatian wajib (pelajaran U-K2 / Ω_Λ=0,68):
- **Ambiguitas-volume adalah celahnya.** Rantai memakai $a^4=N$ untuk energi TETAPI $a^{d_s}$ untuk volume. Kedua-eksponen harus dari **satu** definisi-skala; mencampurnya persis di mana tilt lahir. Kalau volume juga $a^4$, tilt = 0 ($n_s{=}1$).
- **Butuh justifikasi-independen** bahwa kerapatan-energi-yang-relevan-untuk-fluktuasi diukur per-**volume-spektral** (heat-kernel: $\mathrm{Tr}\,e^{-tL}\sim t^{-d_s/2}$) sedang cacah-derajat-kebebasan per-**simpul**. Ini plausibel (fluktuasi menyebar secara difusif → skala-spektral) tetapi **belum dibuktikan** di sini.
- **Belum uji-jatuh sejati** sampai $d_s$ terkunci-tepat oleh L=20 (gerbang #1 yang masih terbuka). Jika $d_s\to4{,}00$ eksak, relasi memberi $n_s\to1$ (tanpa tilt) — dan Tier-2 **jatuh**.

**Konjektur presisi U-CMB (falsifiabel, tajam):** *Jika* fluktuasi-primordial dibekukan saat lintas-horizon di fase-de-Sitter-graf, dan *jika* kerapatan-energi diukur per-volume-spektral, *maka* $n_s=5-d_s$ **eksak**. Uji-jatuh: (a) kunci $d_s$ via L=20 — bila $d_s=4{,}035\pm0{,}005$ maka $n_s=0{,}965\pm0{,}005$ (cocok CMB); bila $d_s\to4{,}00$, prediksi $n_s{=}1$ (falsifikasi-diri); (b) turunkan resep-beku dari dinamika-graf (hapus Tier-3).

## 4. Vonis berlapis & posisi

| lapis | klaim | status |
|---|---|---|
| **Tier-1** | mekanisme-beku ubah BIRU→datar; $n_s{=}1$ dari $\rho{=}N/N{=}1$ | **KOKOH** (identitas-graf, nol-parameter) |
| **Tier-2** | tilt-merah $n_s=5-d_s=0{,}965$ (cocok $10^{-4}$) | **BER-SYARAT** (ambiguitas-volume; butuh L=20) |
| **Tier-3** | resep-beku $\Delta^2{=}[H/2\pi]^2$ | **IMPOR** dari QFT-baku (belum turunan-graf) |

- **Kemajuan-nyata vs tahap-1:** tahap-1 memvonis "TI belum jelaskan CMB (biru)". Tahap-2 menunjukkan **mekanisme yang menyembuhkannya ADA dan memakai fase-de-Sitter yang sudah-terkunci** — biru→skala-invarian jatuh gratis. Ini menaikkan CMB dari "gagal" ke "mekanisme-inti bekerja, presisi menunggu".
- **TIDAK menaikkan papan-skor #8 secara formal** — karena Tier-2/Tier-3 masih ber-syarat. CMB tetap frontier, tapi kini frontier-dengan-mekanisme, bukan tembok.
- **Menyatukan tiga-utang menjadi satu uji:** L=20 (gerbang #1, kunci $d_s$) sekaligus menguji ruang-waktu-4D **dan** tilt-CMB via $n_s=5-d_s$. Satu perhitungan, dua falsifikasi.
- **Batas-jujur:** (i) resep-beku impor (Tier-3); (ii) ambiguitas-volume tak-terselesaikan (Tier-2); (iii) lattice-reguler-statik, belum mode-dinamik sepanjang $a(t)$-sejati; (iv) belum puncak-akustik, non-Gaussianitas, rasio-tensor-skalar $r$.

---

*Terhitung: eigenmode $L_{\rm sym}$ lattice-4D ($8^4$); resep-beku $\Delta^2{=}[H/2\pi]^2$, $H^2{\propto}a^{-3(1+w)}$, $k{=}aH$; scan $w$; $w_{\rm CMB}{=}-0{,}9885$ (brentq); identitas $\rho{=}\mathrm{Tr}L/V{=}N/N{=}1$; relasi $n_s{=}5{-}d_s$ dengan $d_s{=}4{,}035$ (U-FSS independen). Figur: `tex/cmb_full.png`. Handoff: `cmb_full.json`. Sumber: U-CMB tahap-1, U-FSS ($d_s{=}4{,}035$), U-Friedmann ($H^2{\propto}\rho$, $a{=}N^{1/4}$), Driston-Kosmologi ($w{\approx}-0{,}94$), kun$\Leftrightarrow$de Sitter. Acuan: Planck 2018 ($n_s{=}0{,}9649{\pm}0{,}0042$), Mukhanov (spektrum-beku-horizon).*