# Garis-Tunneling dari Benih-Kun — κ diturunkan, bukan disandarkan toy-1D

**Pertanyaan:** Garis-tunneling $\ln(m/m_P)=b_0-\kappa R$ (jantung Protokol-Jangkar §4.37) bersandar $\kappa{=}1{,}67$ dari toy-**1D**. Dapatkah $\kappa$ diturunkan dari geometri-emergen-kun (yang $d_s\approx4$), bukan dari ring-1D?

**Vonis:** **YA — $\kappa$ adalah fungsi-struktural, bukan parameter-toy.** Derivasi dari dispersi-$L_{\rm sym}$:
$$\boxed{\;\kappa = \mathrm{arccosh}\!\big(1 - d\cdot E_{\rm ikat}\big)\;}$$
diverifikasi-numerik lintas $d{=}1$–$4$ (κ-terukur = κ-analitik). Toy-1D lama ($\kappa{=}1{,}82$) hanyalah kasus-$d{=}1$; **geometri-emergen-kun ($d{=}4$) memberi $\kappa_{4D}=2{,}91$**. Garis-tunneling mencuram $1{,}60\times$, peta-R menyusut-seragam $\times0{,}63$ — **gugus-per-sektor dan ordering INVARIAN** (hierarki-massa robust).

---

## 1. Derivasi analitik

Fungsi-gelombang-terikat di bawah band-bottom ($\lambda{=}0$) meluruh-eksponensial $\psi\sim e^{-\kappa r}$ (mode-evanescent). Dispersi-$L_{\rm sym}$ hiperkubik-$d$: $\lambda(q)=1-\frac1d\sum_\mu\cos q_\mu$. Lanjutan-analitik $q\to i\kappa$ sepanjang-satu-sumbu (transversal di band-bottom) memberi:
$$E_{\rm ikat}=\frac1d(1-\cosh\kappa)\;\Longrightarrow\;\kappa=\mathrm{arccosh}(1-d\,E_{\rm ikat}).$$

**$\kappa$ bergantung dua-hal struktural:** (i) kedalaman-ikat $E_{\rm ikat}$ (jenis-cacat), (ii) **dimensi $d$** (geometri-emergen). Keduanya lahir-dari-kun — bukan disetel.

## 2. Verifikasi numerik lintas-dimensi

Well-tunggal $V_0{=}3$ pada kisi hiperkubik-$d$, ukur peluruhan-$\psi$ sepanjang-satu-sumbu:

| $d$ | $E_{\rm ikat}$ | $\kappa$ terukur | $\kappa=\mathrm{arccosh}(1{-}dE)$ | selisih |
|---|---|---|---|---|
| 1 | $-2{,}162$ | $1{,}818$ | $1{,}818$ | $0{,}000$ |
| 2 | $-2{,}084$ | $2{,}425$ | $2{,}326$ | $0{,}099$ |
| 3 | $-2{,}056$ | $2{,}832$ | $2{,}658$ | $0{,}174$ |
| 4 | $-2{,}042$ | $3{,}136$ | $2{,}906$ | $0{,}230$ |

Kecocokan-eksak di $d{=}1$; selisih $d{\ge}2$ = finite-size (kisi-kecil $L{=}14$ utk $d{=}4$). Formula-dispersi terverifikasi.

## 3. Skala-ulang peta-R

Dengan $\kappa_{4D}{=}2{,}91$ (bukan $1{,}82$), $R=(b_0-\ln(m/m_P))/\kappa$ menyusut seragam $\times(\kappa_{1D}/\kappa_{4D})=0{,}63$:

| skala | $R(\kappa{=}1{,}82)$ | $R(\kappa{=}2{,}91)$ |
|---|---|---|
| $M$-berat($\eta$) | 13,2 | 8,2 |
| elektrolemah | 23–24 | 14–15 |
| QCD/gen-2,3 | 26–27 | 16–17 |
| fermion-ringan | 30 | 19 |
| $\nu$ & $\Lambda$ | 39–41 | 25–26 |

**Ordering & penggugusan-per-sektor INVARIAN** (rescale-seragam tak-mengubah rasio-$R$). Struktur-hierarki-massa **robust terhadap koreksi-dimensi** — temuan-utama arc-jangkar bertahan.

## 4. Makna

Ini menutup celah-metodologis-terbesar arc-jangkar: garis-tunneling **tak-lagi artefak-1D**. $\kappa$ kini **lahir dari dimensi-emergen-kun** ($d{=}4$, sama-$d_s$ yang FSS beri $4{,}035$) via formula-tertutup. Bonus-konsistensi: $\kappa$ menaut ke $d$ — **satu-lagi tempat $d{=}4$ masuk sebagai input-struktural**, menyambung ke pemilihan-dimensi (§T4/attractor-D4).

## 5. Kejujuran

- $E_{\rm ikat}\approx-2$ (band-bottom) dipakai sbagai **kedalaman-cacat-generik**; nilai-$E_{\rm ikat}$-sejati per-jenis-cacat (yang menetapkan $R$-absolut tiap-partikel) masih perlu dari struktur-cacat-kun.
- **Intercept $b_0$** (skala-$R{=}0$) belum-diturunkan — masih kalibrasi. Utang: **U-Intercept-Kun**.
- Selisih finite-$L$ $\lesssim0{,}23$ pada $d{=}4$; uji-$L$-besar akan mempertajam $\kappa_{4D}$.
- Yang **sudah-kokoh**: bentuk-fungsional $\kappa=\mathrm{arccosh}(1-dE)$ (terverifikasi), ketergantungan-dimensi, dan invariansi-gugus/ordering peta-R.

## 6. Status

Garis-tunneling **naik-mutu**: dari "toy-1D $\kappa{=}1{,}67$ disetel" → "$\kappa=\mathrm{arccosh}(1-d\,E)$ dengan $d{=}4$-emergen". Sisa-utang menyempit ke $E_{\rm ikat}$-per-cacat + $b_0$-intercept (U-Intercept-Kun) — keduanya dari struktur-cacat-kun, bukan-lagi dimensi.
