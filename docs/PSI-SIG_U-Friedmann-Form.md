# U-Friedmann-Form — bentuk-persamaan-Friedmann DITURUNKAN dari hukum-luas+ekuipartisi SIG (menutup batas-jujur U-Friedmann lama)

**Metodologi: CAEM — cabang komputasi-simbolik (sympy, verifikasi eksak) menegakkan dua rute-termodinamik independen.**
**Cabang-hasil: POSITIF-KUAT (menutup utang-berat).** Menutup batas-jujur inti U-Friedmann lama (`PSI-SIG_U-Friedmann.md`): dulu bentuk $H^2\propto\rho$ **DIANDAIKAN** (rambu-A); kini **DITURUNKAN**. Hierarki-kepercayaan: **kuat** (dua rute independen, selisih-simbolik $=0$ eksak, tutup-diri terverifikasi).

---

## 0. Utang yang ditutup

U-Friedmann lama jujur menandai: *"bentuk-Friedmann $H^2\propto\rho$ DIANDAIKAN (A, utang-berat — belum diturunkan dari aksi-EDT R5)."* Yang baru+sah dulu hanyalah **isi** $\rho(a)$ (dari $w$ terukur) dan percepatan $q=\tfrac{1}{2}(1+3w)$ — bukan **kerangka**. Dokumen ini menurunkan kerangka itu lewat termodinamika-horizon, dari bahan yang **sudah** diturunkan di SIG.

## 1. Bahan (semua sudah diturunkan di SIG)

| Bahan | Status di SIG | Sumber |
|---|---|---|
| Hukum-luas $S=A/(4L_P^2)$ | DITURUNKAN | U7 (kunci-G $G=a^2$) |
| Ekuipartisi $E=\tfrac{1}{2}Nk_BT$ | DITURUNKAN | U6 (gravitasi-entropik) |
| Suhu-horizon $T=H/2\pi$ | DITURUNKAN | Driston-kun / de Sitter |

## 2. Rute A — emergence Padmanabhan (Friedmann-2)

Prinsip-tunggal Padmanabhan (2012): ruang muncul dari ketidakseimbangan DOF permukaan-vs-ruah,
$$\frac{dV}{dt}=L_P^2\,(N_{\rm sur}-N_{\rm bulk}).$$
**Ini persis pernyataan-matematis PSI** — ruang lahir dari informasi (DOF). Dengan $N_{\rm sur}=A/L_P^2$ (hukum-luas), $N_{\rm bulk}=-2E_{\rm Komar}/(k_BT)$ (ekuipartisi, $E_{\rm Komar}=(\rho+3p)V$), $T=H/2\pi$, bola-Hubble $V=\tfrac{4}{3}\pi H^{-3}$:

**Hasil (sympy, eksak):**
$$\dot H=-4\pi L_P^2\Big(p+\tfrac{\rho}{3}\Big)-H^2\ \Rightarrow\ \frac{\ddot a}{a}=\dot H+H^2=-\frac{4\pi}{3}L_P^2(\rho+3p).$$
Selisih terhadap Friedmann-2 baku: **$0$** (presisi-simbolik).

## 3. Rute B — Clausius di horizon (Friedmann-1)

Jacobson–Cai-Kim: $\delta Q=T\,dS$ pada horizon-aparent FRW-datar ($r_H=1/H$). Fluks-energi-Komar lintas-horizon $-dE=A(\rho+p)Hr_H\,dt$, dengan $S=A/(4L_P^2)$, $T=H/2\pi$:

**Hasil (sympy, eksak):**
$$\dot H=-4\pi L_P^2(\rho+p).$$
Integralkan lewat konservasi-energi FRW $\dot\rho+3H(\rho+p)=0$ (identitas Bianchi, bukan asumsi):
$$\frac{d(H^2)}{d\rho}=\frac{8\pi}{3}L_P^2\ \Rightarrow\ \boxed{\,H^2=\frac{8\pi}{3}L_P^2\,\rho+\frac{\Lambda}{3}\,}$$
Konstanta-integrasi $C=\Lambda/3$ **muncul-alami** — konstanta-kosmologi bukan diandaikan melainkan konstanta-integrasi.

## 4. Konsistensi-tutup (terverifikasi)

Ketiga persamaan {F1, F2, konservasi} harus tepat **2-independen** (seperti GR). Diverifikasi (sympy): turunan-waktu F1 + substitusi konservasi ⟹ F2, **selisih $=0$ eksak** (setelah sub $\dot a^2/a^2=H^2$). Cek-numerik dua-rute $\dot H$ identik untuk $w\in\{-1,-0.94,-\tfrac{1}{3},0,\tfrac{1}{3}\}$ (match $<10^{-12}$).

## 5. Rambu-kejujuran (yang berubah, yang tersisa)

**Kini DITURUNKAN** (naik dari status-lama): bentuk $H^2\propto\rho$ **dan** $\ddot a/a\propto(\rho+3p)$ — dua rute independen; $\Lambda$ sebagai konstanta-integrasi.

**Tersisa DIIDENTIFIKASI (jujur, bukan diturunkan-penuh):** hukum-emergence $dV/dt=L_P^2(N_{\rm sur}-N_{\rm bulk})$ dipakai sebagai **prinsip-generatif PSI** — ia adalah cara-matematis menyatakan "ruang lahir dari ketidakseimbangan-informasi", **belum** diturunkan dari dinamika-$L_{\rm sym}$ eksplisit (mis. dari flow-Pachner R5). Jadi kita memindahkan utang dari "bentuk-Friedmann diandaikan" ke "hukum-emergence = postulat-PSI" — lapisan yang **jauh lebih dekat** ke aksioma-inti teori (dan memang itulah isi PSI), bukan asumsi-tempel kosmologi.

## 6. Vonis

$$\boxed{\ H^2=\frac{8\pi}{3}L_P^2\rho+\frac{\Lambda}{3},\quad \frac{\ddot a}{a}=-\frac{4\pi}{3}L_P^2(\rho+3p)\ \text{— DITURUNKAN 2 rute eksak dari hukum-luas+ekuipartisi SIG.}\ }$$

- **#8 kosmologi:** batas-jujur bentuk-Friedmann **DITUTUP** — kerangka kini turunan, bukan andaian.
- **Menyatu dengan U6/U7:** memakai persis $S=A/4$ dan $E=\tfrac{1}{2}NkT$ yang sudah kita turunkan — bukan bahan-baru. Gravitasi-Einstein (U-K1, aksi-EH) dan gravitasi-kosmologi (ini) kini bersandar pada fondasi-termodinamik-info yang sama.
- **Konsisten U-Friedmann lama:** $q=\tfrac{1}{2}(1+3w)$ tetap; kini kerangkanya bersandar-turunan. $w=-1\to q=-1$ (de Sitter); $w=-0.94\to q=-0.91$ (mempercepat).
- **Falsifiabilitas:** bila rute-A dan rute-B memberi $\dot H$ **berbeda**, atau tutup-diri gagal, kerangka runtuh — keduanya lolos eksak.

---

*Terhitung (sympy, presisi-simbolik): rute-A emergence ⟹ $\ddot a/a$ selisih-0 vs Friedmann-2; rute-B Clausius ⟹ $\dot H=-4\pi L_P^2(\rho+p)$, integrasi ⟹ $H^2=\tfrac{8\pi}{3}L_P^2\rho+\Lambda/3$; tutup-diri F1+konservasi⟹F2 selisih-0; cek-numerik dua-rute $w$-scan. Figur: `tex/friedmann_form.png`. Handoff: `friedmann_form.json`. Pendahulu: `PSI-SIG_U-Friedmann.md`.*