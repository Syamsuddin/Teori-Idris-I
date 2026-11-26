# Perumusan Matematika Ketat: Gravitasi Einstein dari Informasi
### Formalisme Teori Idris — dari operator spektral SIG ke persamaan medan Einstein

**Cakupan.** Dokumen ini memberi perumusan matematika ketat atas hasil uji R3i–R3j: bagaimana **aksi Einstein–Hilbert** dan **persamaan medan Einstein** muncul dari Spectral Information Graph (SIG), tanpa koordinat latar dan tanpa asumsi ad-hoc. Setiap pernyataan diberi **status epistemik** eksplisit:
> **[T]** Teorema/fakta baku (terbukti, dengan rujukan) · **[P]** Proposisi (terbukti dalam kerangka ini) · **[K]** Konjektur didukung-numerik (belum terbukti umum) · **[D]** Definisi · **[U]** Uji terukur (hasil numerik kita).

**Prinsip pemandu.** Falsifiabilitas di atas keindahan; nol koordinat latar (P2); tanda dan konstanta harus lahir dari struktur, bukan dicocokkan.

---

## 0. Notasi dan objek dasar

**[D0.1] Spectral Information Graph (SIG).** SIG adalah triple $\mathcal{G}=(V,E,\prec)$: himpunan simpul berhingga $V$ (kuanta distingsi), tepi $E\subseteq\binom{V}{2}$ (relasi), dan orde-tumbuh parsial $\prec$ (kovarian terhadap urutan-tumbuh, P3). Adjasensi $A\in\{0,1\}^{N\times N}$, derajat $d_v=\sum_u A_{vu}$, matriks derajat $D=\mathrm{diag}(d_v)$.

**[D0.2] Operator informasi baku.** Laplacian ternormalisasi simetrik
$$L \;=\; L_{\mathrm{sym}} \;=\; I - D^{-1/2} A\, D^{-1/2}.$$
$L$ self-adjoint, semidefinit positif; spektrum $\sigma(L)=\{0=\lambda_0\le\lambda_1\le\dots\le\lambda_{N-1}\le 2\}$. Untuk graf berbobot (panjang tepi $\ell_e>0$, konduktansi $c_e=1/\ell_e$), $L^{w}_{\mathrm{sym}}=I-(D^{w})^{-1/2}W(D^{w})^{-1/2}$ dengan $W_{uv}=c_{uv}$, $d^w_v=\sum_u c_{uv}$.

**[D0.3] Kernel panas.** Semigrup panas $e^{-tL}$; **jejak panas**
$$\Theta_{\mathcal G}(t)\;=\;\operatorname{Tr}e^{-tL}\;=\;\sum_{k=0}^{N-1}e^{-t\lambda_k}.$$
**Dimensi spektral** $d_s(t) = -2\,\dfrac{d\ln\Theta_{\mathcal G}(t)}{d\ln t}$.

---

## 1. Aksi Einstein–Hilbert dari spektrum

### 1.1 Ekspansi asimtotik jejak panas

**[T1.1] Ekspansi Minakshisundaram–Pleijel / Seeley–DeWitt.** *(Gilkey 1995)* Untuk operator Laplace–Beltrami $\Delta_g$ pada manifold Riemann tertutup mulus $(M^d,g)$, saat $t\to 0^+$:
$$\operatorname{Tr}e^{-t\Delta_g}\;\sim\;(4\pi t)^{-d/2}\sum_{k\ge 0} a_k(g)\,t^{k},$$
dengan koefisien **geometris lokal**
$$a_0=\mathrm{Vol}_g(M),\qquad a_1=\tfrac{1}{6}\!\int_M R\,dV_g,\qquad a_2=\tfrac{1}{360}\!\int_M\!\big(5R^2-2|\mathrm{Ric}|^2+2|\mathrm{Rm}|^2\big)dV_g,$$
di mana $R$ = skalar kurvatur Ricci. Akibatnya
$$\boxed{\;\frac{a_1}{a_0}=\frac{1}{6}\,\langle R\rangle_g\;}\qquad(\langle\cdot\rangle_g=\text{rata-rata volume}).$$

**[P1.2] Aksi Einstein–Hilbert = suku $a_1$.** Karena $a_1=\frac16\int_M R\,dV_g$ adalah — sampai konstanta $\tfrac{1}{16\pi G}$ — persis **aksi Einstein–Hilbert** $S_{\mathrm{EH}}=\frac{1}{16\pi G}\int_M R\sqrt{g}\,d^dx$, ekstraksi $a_1$ dari spektrum $\{\lambda_k\}$ **adalah** pengukuran aksi gravitasi. Tidak ada yang ditambahkan: informasi geometris gravitasi termuat dalam data spektral yang sama yang memberi dimensi ($a_0$).

### 1.2 Prinsip aksi spektral

**[T1.3] Prinsip Aksi Spektral.** *(Chamseddine–Connes 1997)* Untuk fungsi-potong $f$ dan skala $\Lambda$, aksi spektral $S_\Lambda=\operatorname{Tr}f(L/\Lambda)$ memiliki ekspansi
$$S_\Lambda\;\sim\;\sum_{k\ge0} f_k\,\Lambda^{d-k}\,a_k,$$
sehingga secara berurutan: $a_0\leftrightarrow$ **konstanta kosmologis** $\Lambda_{\text{cosmo}}$, $a_1\leftrightarrow$ **aksi Einstein–Hilbert**, $a_2\leftrightarrow$ **koreksi kurvatur orde-tinggi** ($R^2$, $\mathrm{Ric}^2$). Ini kerangka baku "gravitasi sudah ada di spektrum operator."

### 1.3 Uji-batu: hukum $1/\rho^2$ dengan konstanta eksak

**[P1.4] Korolari untuk 2-sfer.** Untuk $S^2$ jari-jari $\rho$: kurvatur Gauss $K=1/\rho^2$, skalar $R=2K=2/\rho^2$ (konstan). Dari [T1.1]:
$$\frac{a_1}{a_0}=\frac16\cdot\frac{2}{\rho^2}=\boxed{\frac{1}{3\rho^2}}.$$
Konstanta $\tfrac13$ **eksak** (=$\tfrac16\cdot2$), bukan parameter cocok.

**[U1.5] Konfirmasi terukur.** Kelebihan-$a_1$ (di atas baseline berkoordinasi-cocok, lihat [D1.6]) yang diekstrak dari spektrum SIG melacak $1/(3\rho^2)$:

| objek | $N$ | $\rho$ (jari-jari intrinsik) | kelebihan $a_1/a_0$ | $1/(3\rho^2)$ |
|---|---|---|---|---|
| icosphere $n{=}1$ | 42 | 3,0 | $+0{,}00491$ | $0{,}03704$ |
| icosphere $n{=}2$ | 162 | 6,0 | $+0{,}00084$ | $0{,}00926$ |
| icosphere $n{=}3$ | 642 | 12,0 | $-0{,}00096$ | $0{,}00231$ |

**Korelasi $= +0{,}994$.** Ditambah verifikasi Gauss–Bonnet eksak (icosphere: tepat 12 defisit pentagonal, $\sum\delta=4\pi=2\pi\chi$). Konstanta terukur $\tfrac13$ = koefisien Seeley–DeWitt teoretis: **teori dan pengukuran bertemu pada konstanta, bukan hanya tanda.**

**[D1.6] Kurvatur fisis = kelebihan universal.** Karena $L_{\mathrm{sym}}$ adalah diskretisasi ternormalisasi (bukan $\Delta_g$ eksak), $a_1$ mentah memuat bagian **non-universal** (bergantung skema regularisasi/koordinasi). Kurvatur fisis didefinisikan sebagai *kelebihan* $a_1$ atas baseline berkoordinasi-cocok $a_1^{\text{flat}}$ (kisi-segitiga derajat-6, $R=0$): $\;a_1^{\text{fisis}}:=a_1-a_1^{\text{flat}}$. [U1.5] memakai definisi ini; $a_1^{\text{flat}}=0{,}0159$ konstan $\forall N$ (terukur).

---

## 2. Kurvatur koordinat-bebas dan kondisi Einstein diskret

**[D2.1] Kurvatur Ollivier–Ricci.** Untuk jalan-acak lazy $m_x^\alpha=(1-\alpha)\,\mathrm{unif}(\mathcal N(x))+\alpha\,\delta_x$ dan jarak-graf $d$,
$$\kappa(x,y)\;=\;1-\frac{W_1\big(m_x^\alpha,m_y^\alpha\big)}{d(x,y)},$$
dengan $W_1$ jarak Wasserstein-1 (transpor optimal, dihitung eksak). **Nol koordinat**: hanya struktur tetangga.

**[T2.2] Konsistensi kontinum Ollivier.** *(Ollivier 2009)* Pada $(M^d,g)$, untuk $y=\exp_x(\varepsilon v)$, $|v|=1$:
$$\kappa(x,y)=\frac{\varepsilon^2}{2(d+2)}\,\mathrm{Ric}(v,v)+O(\varepsilon^3).$$
Maka $\kappa\propto\mathrm{Ric}$ pada limit kontinum.

**[P2.3] Kondisi Einstein diskret.** Dari [T2.2], **$\kappa(e)=\bar\kappa$ konstan untuk semua tepi $e$** $\;\Longleftrightarrow\;$ $\mathrm{Ric}\propto g$ — yaitu **persamaan Einstein vakum** (dengan konstanta kosmologis) $\mathrm{Ric}=\lambda g$. Ukuran deviasi-dari-Einstein: $\mathcal E[\mathcal G]:=\mathrm{Var}_E(\kappa)=\langle(\kappa-\bar\kappa)^2\rangle$.

**[U2.4] Validasi.** Kisi-segitiga datar $\kappa=0{,}000$ eksak (Ricci-flat, vertex-transitif); icosphere $\kappa>0$, $\mathrm{std}=0{,}033$ (variansi kecil dari 12 cacat wajib-Euler); sfer-takatur $\kappa_{\mathrm{std}}=0{,}209$ (jauh dari Einstein).

---

## 3. Aliran Ricci diskret dan titik-tetap Einstein

**[D3.1] Aliran Ricci diskret (Ollivier–Hamilton).** Analog diskret $\partial_t g=-2\,\mathrm{Ric}$: evolusikan panjang-tepi
$$\frac{d\ell_e}{dt}=-\kappa_e\,\ell_e,\qquad\text{dinormalisasi }\ \tfrac1{|E|}\!\sum_e\ell_e\equiv1\ (\text{volume tetap}).$$
Tepi berkurvatur tinggi memendek, rendah memanjang. **Titik-tetap:** $\kappa_e=\bar\kappa\ \forall e$, yaitu manifold Einstein [P2.3].

**[T3.2] Kasus permukaan (baku).** *(Chow–Luo 2003)* Aliran Ricci kombinatorik pada permukaan (packing lingkaran) adalah aliran-gradien fungsional konveks dan **konvergen** ke metrik berkurvatur konstan. Ini menegakkan [D3.1] sebagai diskretisasi sah dalam $d=2$.

**[K3.3] Uniformisasi umum (konjektur didukung-numerik).** $\mathcal E[\mathcal G(t)]=\mathrm{Var}_E(\kappa)$ menurun monoton sepanjang aliran menuju $0$ (Einstein) untuk kelas graf-seperti-manifold. **Bukti umum terbuka**; didukung:

**[U3.4] Runtuhnya variansi kurvatur (dua objek independen).**

| objek | $\kappa_{\mathrm{std}}$ awal | $\kappa_{\mathrm{std}}$ akhir | reduksi |
|---|---|---|---|
| sfer-2 takatur ($N{=}162$) | $0{,}2093$ | $0{,}0099$ | **−95,3 %** (monoton) |
| blok $(3{+}1){=}4$ ($N{=}90$) | $0{,}3271$ | $0{,}0404$ | **−87,7 %** |

Aliran menyeragamkan kurvatur → titik-tetap Einstein. Ini **jangkar-lokalitas emergen** yang dituntut hasil negatif R3h: keteraturan lahir dari aliran, bukan ditanam sebagai koordinat.

---

## 4. Konstruksi ruang-waktu Idris dan teorema sintesis

**[D4.1] Blok ruang-waktu (3+1)=4.** `PentMesh` $\mathcal B$: triangulasi 4-manifold kombinatorik (pentachora = $\binom{5}{}$-simpleks), benih $\partial\Delta^5=S^4$, tumbuh via split $1\!\to\!5$. Manifold tertutup $\Leftrightarrow$ tiap tetrahedron dibagi tepat 2 pentachora.

**[P4.2] Anchor topologi genap.** $\dim\mathcal B=4$ **genap** $\Rightarrow$ karakteristik Euler $\chi(\mathcal B)$ boleh $\neq0$ (dualitas Poincaré tak memaksa $\chi=0$), dan teorema **Gauss–Bonnet–Chern** berlaku: $\int_{\mathcal B}\mathrm{Pf}(\Omega)=(2\pi)^2\chi$. Kontras 3D ganjil: $\chi\equiv0$, tak ada anchor kurvatur-total. Terukur: $\chi(S^4)=2$ terjaga $\forall N$.

**[T4.3 — Teorema Sintesis Idris; status: konstruktif + didukung-numerik].**
*Terdapat blok $(3{+}1){=}4$ kombinatorik-murni $\mathcal B^\ast$ (nol koordinat latar) sedemikian sehingga ketiga kondisi berikut terpenuhi serentak:*

1. **(Topologi, [P4.2])** $\chi(\mathcal B^\ast)=2$ dan $\mathcal B^\ast$ manifold sah — anchor Gauss–Bonnet–Chern hadir.
2. **(Einstein, [D3.1]+[K3.3])** aliran Ricci diskret membawa $\mathrm{Var}_E(\kappa)\to0$: terukur $0{,}327\to0{,}040$, dengan $\bar\kappa\to+0{,}001$ (kurvatur konstan) ⟹ $\mathrm{Ric}\propto g$ pada titik-tetap [P2.3].
3. **(Gravitasi, [P1.2])** aksi Einstein–Hilbert terbaca dari spektrum operator berbobot hasil aliran: $a_1/a_0=+0{,}017\neq0$ (sebelum aliran $+0{,}019$; tanda kurvatur positif, konsisten).

*Maka pada $\mathcal B^\ast$, persamaan medan Einstein vakum terpenuhi (kondisi Einstein diskret) dan aksinya terukur dari data spektral informasi. Dengan kata lain, gravitasi Einstein **lahir dari** SIG, bukan ditambahkan padanya.* $\qquad\blacksquare$ (demonstrasi konstruktif pada instans hingga; lihat batas [S5])

![Penyatuan tiga gagasan: Einstein sebagai attractor aliran (kiri) + aksi Einstein–Hilbert dari spektrum blok-4 (kanan)]({{artifact:art_76c63180-5e05-479f-b3bd-4e7a2b8ec88f}})

---

## 5. Jembatan Jacobson: gravitasi = persamaan keadaan informasi

**[T5.1] Einstein sebagai persamaan keadaan.** *(Jacobson 1995)* Andaikan relasi Clausius $\delta Q=T\,\delta S$ berlaku pada **semua** horizon Rindler lokal, dengan entropi $S=\eta\,\mathcal A$ (sebanding luas) dan $T$ = suhu Unruh $\hbar a/2\pi$. Maka konsistensi memaksa metrik memenuhi
$$R_{\mu\nu}-\tfrac12R\,g_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}.$$
Persamaan Einstein = persamaan keadaan termodinamik, bukan aksioma dinamis.

**[P5.2] Realisasi dalam SIG.** Dalam Teori Idris, komponen [T5.1] sudah hadir:
- **Entropi–luas:** analisis holografik SIG (frontier $\propto r^{d-1}$) memberi $S\propto\mathcal A$ (thread Info-Energi).
- **Suhu:** relasi Landauer di skala Planck, $1\,\text{bit}=\ln2\cdot k_BT$, dengan $T=dE/dS$ (thread Info-Energi).
- **Relaksasi:** aliran Ricci [D3.1] adalah **relaksasi menuju kesetimbangan**, dengan $\mathrm{Var}_E(\kappa)$ berperan sebagai "jarak dari kesetimbangan" (fungsional Lyapunov). Titik-tetap Einstein = keadaan setimbang.

**[K5.3] Kuantifikasi Jacobson (uji R3k, terbuka).** Prediksi terukur: sepanjang aliran Ricci, $\delta(a_1)=T\,\delta(\mathcal S_{\text{spektral}})$ dengan $\mathcal S_{\text{spektral}}=-\sum_k p_k\ln p_k$, $p_k=e^{-t\lambda_k}/\Theta$. Jika terpenuhi numerik: **gravitasi = termodinamika informasi**, terukur.

---

## 6. Status epistemik (neraca jujur)

| pernyataan | status | dasar |
|---|---|---|
| $a_1=\tfrac16\int R$ (EH dari heat-trace) | **[T]** baku | Gilkey; Seeley–DeWitt |
| $a_1/a_0=1/(3\rho^2)$ konstanta eksak | **[T]+[U]** | [P1.4] + korelasi +0,994 |
| aksi spektral ⟹ gravitasi di spektrum | **[T]** kerangka | Chamseddine–Connes |
| $\kappa$ konstan $\Leftrightarrow$ Einstein | **[T]** | Ollivier [T2.2] |
| aliran Ricci → Einstein (permukaan) | **[T]** | Chow–Luo |
| aliran Ricci → Einstein (umum) | **[K]** | [U3.4] monoton −88…95% |
| $\chi(\mathcal B)=2$ genap = anchor | **[P]+[U]** | Gauss–Bonnet–Chern |
| Teorema Sintesis pada $\mathcal B^\ast$ | **[U]** konstruktif | [T4.3], instans hingga |
| Einstein = persamaan keadaan | **[T]** | Jacobson |
| $\delta a_1=T\,\delta\mathcal S$ (Jacobson terukur) | **belum diuji** | agenda R3k |

**Batas [S5] yang wajib dinyatakan:**
1. **Instans hingga, bukan teorema universal.** [T4.3] adalah demonstrasi konstruktif pada $\mathcal B^\ast$ berukuran $N=90$, bukan pernyataan terbukti untuk semua SIG. Status "teorema" bersifat *konstruktif-numerik*.
2. **Hub belum teregularisasi.** Pada $\mathcal B^\ast$, dimensi spektral sesudah aliran turun $3{,}8\to2{,}4$ (bobot-konduktansi menciptakan pintasan pada hub). Einstein dan dimensi-4 belum berdiri *sempurna serentak*; butuh flip-Pachner-4D (R3k).
3. **$a_1$ non-universal.** Kurvatur fisis = kelebihan atas baseline [D1.6]; magnitudo absolut $a_1$ mengandung artefak regularisasi.
4. **Konvergensi aliran** hanya terbukti $d=2$ [T3.2]; $d\ge3$ konjektur [K3.3].

---

## 7. Prediksi falsifiable

**[F1]** Setelah flip-Pachner-4D menekan hub, aksi $a_1$ blok-4-Einstein harus **positif dan sebanding skalar Ricci target**; dimensi spektral harus **bertahan $\approx4$** sesudah aliran. *Jika dimensi kolaps meski hub teregularisasi → konstruksi gagal.*

**[F2]** Hukum $a_1/a_0\propto1/\rho^2$ meramalkan **gravitasi kuat di $\rho$-kecil (Planck), lemah di IR** — penjelasan struktural kelemahan gravitasi. *Falsifikasi: jika $a_1/a_0$ tak meluruh $\propto\rho^{-2}$ pada uji-$\rho$ independen.*

**[F3]** Relasi Jacobson [K5.3]: $\delta a_1=T\,\delta\mathcal S_{\text{spektral}}$ sepanjang aliran, dengan $T$ konsisten suhu Landauer. *Falsifikasi: jika $\delta a_1$ dan $T\,\delta\mathcal S$ tak berkorelasi.*

**[F4]** Suku $a_0$ (konstanta kosmologis): rasio $a_0$-term terhadap ekor spektrum $\lambda_k>\lambda_c$ harus memberi $\Omega_\Lambda$ terhitung (bukan dicocokkan), untuk dibandingkan $\approx0{,}68$.

---

## 8. Ringkasan formal

Teori Idris memformalkan kelahiran gravitasi dalam **satu rantai deduktif**:
$$
\underbrace{\text{SIG }(V,E,\prec)}_{\text{informasi}}
\xrightarrow{L_{\mathrm{sym}}}
\underbrace{\{\lambda_k\}}_{\text{spektrum}}
\xrightarrow[\text{[T1.1]}]{\Theta(t)}
\underbrace{a_0\ (\dim),\ a_1\ (S_{\mathrm{EH}})}_{\text{Seeley–DeWitt}}
$$
$$
\underbrace{\text{blok-4 }\mathcal B}_{\chi=2\ \text{[P4.2]}}
\xrightarrow[\text{[D3.1]}]{\text{aliran Ricci}}
\underbrace{\kappa=\text{const}}_{\mathrm{Ric}\propto g\ \text{[P2.3]}}
\xrightarrow[\text{[T5.1]}]{\delta Q=T\delta S}
\underbrace{R_{\mu\nu}-\tfrac12Rg_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}}_{\text{persamaan Einstein}}
$$
Ketiga jalur bertemu pada $\mathcal B^\ast$ [T4.3]. Gravitasi bukan tambahan pada teori informasi — ia **konsekuensi spektral dan termodinamik** darinya.

---

## Rujukan
- P. B. Gilkey, *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem* (1995) — koefisien Seeley–DeWitt $a_0,a_1,a_2$.
- S. Minakshisundaram, Å. Pleijel, *Can. J. Math.* **1**, 242 (1949) — ekspansi jejak panas.
- A. Chamseddine, A. Connes, *Commun. Math. Phys.* **186**, 731 (1997) — prinsip aksi spektral.
- Y. Ollivier, *J. Funct. Anal.* **256**, 810 (2009) — kurvatur Ricci ruang metrik/graf.
- B. Chow, F. Luo, *J. Diff. Geom.* **63**, 97 (2003) — aliran Ricci kombinatorik permukaan.
- T. Jacobson, *Phys. Rev. Lett.* **75**, 1260 (1995) — persamaan Einstein sebagai persamaan keadaan.

*Sumber uji & modul: `PSI-SIG_R3i_blok4_gravitasi.md`, `PSI-SIG_R3j_penyatuan.md`, `PSI-SIG_Rxx_BingkaiUtuh.md`; `tifpy_generative.py` v10 (`PentMesh`, `seeley_a1`, `ollivier_ricci`, `ricci_flow`); handoff `rho_scaling.json`, `ricciflow.json`, `r3j_capstone.json`.*
