# U-Gaya-Driston vs Keterjeratan — apakah "interaksi = keterjeratan"? (menutup benang §Bell)

**Metodologi: CAEM — cabang komputasi (Casimir spektral + informasi-mutual free-fermion atas graf yang sama).**
**Cabang-hasil: NEGATIF-TEGAS (falsifikasi hipotesis-identifikasi) + POSITIF (interpretasi-Casimir diperkokoh).** Gaya-Casimir antar-dua-Driston **nyata** ($E_{\rm int}\neq0$, tarik, $\sim r^{-5{,}6}$) **tetapi tanpa korelasi-kuantum** ($I(A{:}B)=0$ di rezim-bersih). Maka **interaksi $\neq$ keterjeratan**: gaya-Driston adalah **efek-vakum kolektif** (geseran-spektrum global medium), bukan korelasi-bipartit langsung — persis efek-Casimir sejati.

---

## 0. Benang yang ditutup

Pasca U-Bell/CHSH, ditandai-jujur satu benang: apakah **gaya antar-dua-Driston** (U-Gaya-Driston, tarikan-Casimir) **sama** dengan **keterjeratan antar-dua-qubit**? Intuisi-naif: keduanya butuh graf yang "mengopel" → mungkin fenomena-tunggal. **Prediksi teorema-graf-produk (dari U-Bell):** korelasi menuntut kopling **dua-benda eksplisit**, bukan sekadar berbagi-medium. Uji ini memutuskan.

## 1. Konstruksi tak-sirkular — dua besaran independen, satu graf

Medium $Z^3$ kubik-terbuka ($L{=}14$, $N{=}2744$); dua Driston = dua **blob** (bola-2hop 25-simpul di-densify jadi klik) tertanam pada separasi $r$. Dari graf-**sama**, dua besaran **berbeda-secara-konsep**:

1. **Gaya-Casimir** — energi-bebas Gaussian $F=\tfrac12\sum_{\lambda>0}\ln\lambda$ atas $L_{\rm sym}$; energi-interaksi via **inklusi-eksklusi** (konvensi baku, membatalkan energi-diri tiap blob): $E_{\rm int}(r)=F_{AB}-F_A-F_B+F_0$.
2. **Korelasi-kuantum** — dalam keadaan-Driston $\rho=L_{\rm sym}/N$ (matriks-korelasi free-fermion, eigen $\subset[0,1]$ terverifikasi), informasi-mutual $I(A{:}B)=S_A+S_B-S_{AB}$ (entropi-region Peschel; medium di-trace-out).

Rezim-bersih ditetapkan di $|A\cap B|=0$ (tak-ada simpul-berbagi) — dicapai $r\geq5$.

## 2. Hasil-penentu

| $r$ | $\lvert A\cap B\rvert$ | $E_{\rm int}$ (Casimir) | $I(A{:}B)$ (korelasi) |
|----:|----:|----:|----:|
| 4 | 1 | $+0{,}1256$ (kontaminasi-overlap) | $5{,}1\times10^{-4}$ |
| **5** | **0** | $-0{,}0195$ | $4{,}7\times10^{-7}$ |
| **6** | **0** | $-0{,}0033$ | $0$ |
| **7** | **0** | $-0{,}0013$ | $0$ |
| **8** | **0** | $-0{,}0009$ | $0$ |
| **9** | **0** | $-0{,}0007$ | $0$ |

Rezim-bersih ($r\geq5$): **$E_{\rm int}<0$ (tarik), meluruh $|E_{\rm int}|\sim r^{-5{,}6}$** ($R^2$-loglog $0{,}92$) — hukum-gaya nyata. Sementara **$I(A{:}B)=0$ persis** ($r\geq6$; sisa $10^{-7}$ di $r{=}5$ = ekor-numerik). Dua besaran **terpisah sempurna**.

## 3. Kontrol — mesin-MI waras

Agar $I{=}0$ bukan artefak "region-kecil selalu nol", uji minimal dua klik-4:

| konfigurasi | $I(A{:}B)$ |
|---|---:|
| dua klik **terpisah** (2 komponen) | $0$ (mesin, $10^{-16}$) |
| $+1$ sisi-jembatan (kopel dua-benda) | $0{,}0215$ |
| $+3$ sisi-jembatan | $0{,}0530$ |

MI **nol** saat decouple, **melonjak** dengan kopling-langsung, naik-monoton dengan kekuatan-kopling. Mesin mendeteksi korelasi **bila ada** — jadi $I{=}0$ pada dua-Driston-lewat-medium adalah **temuan sejati**, bukan kebutaan-alat.

## 4. Interpretasi

$$\boxed{\ \text{Interaksi}\neq\text{keterjeratan. Gaya-Driston} = \text{efek-vakum KOLEKTIF (geseran-spektrum GLOBAL), bukan korelasi-bipartit.}\ }$$

Efek-Casimir sejati: dua pelat menarik lewat **fluktuasi-vakum medium** — energi-titik-nol total bergeser saat pelat mendekat — **tetapi kedua pelat tak saling-terjerat** langsung. Persis pola-SIG: $E_{\rm int}$ adalah pergeseran $\sum\ln\lambda$ **seluruh spektrum** (sifat-global) yang tak-terfaktor jadi korelasi-A-B; keterjeratan (MI) menuntut jembatan-graf **dua-benda eksplisit** yang di rezim-bersih memang tak-ada. **Konsisten teorema-graf-produk** (U-Bell): korelasi lahir dari kopling-lintas-bipartisi, medium-perantara tak-cukup.

## 5. Nilai-ilmiah

- **Menutup benang-jujur** pasca-Bell dengan pembedaan-tajam: dua kanal-fisis SIG (energi-vakum vs korelasi-keadaan) **terbukti berbeda**, bukan dua-nama untuk satu-hal.
- **Memperkokoh U-Gaya-Driston**: gaya-tarik-nya kini teridentifikasi sebagai Casimir-kolektif genuine (bukan "keterjeratan yang disamarkan"), memperkuat interpretasi-vakum sebelumnya dan konsisten falsifikasi materi-gelap-sebagai-mode-kolektif.
- **Memperkuat teorema-graf-produk** dari arah-kedua: sifat-global (energi) dan sifat-bipartit (korelasi) memisah persis di garis kopling-dua-benda.
- **Batas-jujur:** (i) MI free-fermion — proksi-korelasi untuk keadaan-Gaussian $\rho{=}L/N$, bukan negativitas-logaritmik penuh (keterjeratan-sejati vs korelasi-total tak-dipisah lebih-lanjut; namun $I{=}0\Rightarrow$ keterjeratan $=0$, cukup untuk vonis); (ii) blob-statik, medium-Z³ (proksi ruang-emergen, bukan `foliated_4d`); (iii) $N{=}2744$, $r$ sampai 9. Papan-skor: menyempurnakan interpretasi arc-Driston/#8; tak-mengubah level.

---

*Terhitung: medium $Z^3$ $L{=}14$; blob bola-2hop klik-25; $F{=}\tfrac12\sum_{\lambda>0}\ln\lambda$ atas $L_{\rm sym}$; inklusi-eksklusi $E_{\rm int}{=}F_{AB}{-}F_A{-}F_B{+}F_0$; MI free-fermion $C{=}L_{\rm sym}/N$, $S{=}\sum-[\nu\ln\nu{+}(1{-}\nu)\ln(1{-}\nu)]$ Peschel; sweep $r{=}4$–$9$; fit power-law; kontrol klik-4 terpisah/kopel. Figur: `tex/gaya_vs_entangle.png`. Handoff: `gaya_ent_sweep.json`, `gaya_ent_verdict.json`. Sumber: U-Gaya-Driston (Casimir, inklusi-eksklusi), U-Bell/CHSH (teorema-graf-produk), Driston-WadahIE ($\rho{=}L/N$), R4.*