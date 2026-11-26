# R4c-teorema — Uji peningkatan status: $\varepsilon_c \sim N^{-1/2}$

**Status keluaran (disiplin tiga-cabang §2.5 Fondasi v0.4):** 🟡 **konjektur presisi, sebagian terkonfirmasi** — eksponen skala **naik status** dari pola empiris ke konjektur teruji secara statistik; prefaktor **tidak** naik status, tetap fenomenologis.

---

## 1. Pertanyaan

R4c (lihat `PSI-SIG_R4c_rmt.md`) mengukur crossover GOE→GUE pada operator $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$ pada satu ukuran graf ($N{=}2200$) dan mencocokkan skala $\varepsilon_c\sim N^{-1/2}$ terhadap **prediksi umum** teori matriks-acak (crossover parameter-tunggal, Pandey–Mehta). Ini pola empiris tunggal — belum diturunkan analitik untuk SIG kami, dan belum diuji lintas $N$. Uji ini menempuh dua langkah CAEM: **(A)** derivasi analitik sejauh mungkin dari struktur $K_{\rm skew}$ dan $L_{\rm sym}$ yang sebenarnya; **(B)** uji statistik lintas-$N$ dengan bootstrap, untuk memvonis jujur cabang mana hasilnya jatuh.

## 2. Derivasi analitik

**Langkah 1 (EKSAK — identitas trace).** $K_{\rm skew}$ antisimetrik real $\Rightarrow$ $\psi^\top K\psi=0$ untuk vektor real $\psi$ manapun, sehingga diagonal $K_{ab}=\psi_a^\top K\psi_b$ di basis-eigen $L_{\rm sym}$ nol untuk $a=b$. Karena $\mathrm{Tr}(K^\top K)$ invarian basis-ortogonal:
$$\mathrm{Tr}(K^\top K)=\sum_{i,j}K_{ij}^2=2|E|=\bar d\, N \quad\Rightarrow\quad \langle K_{ab}^2\rangle_{a\neq b}=\frac{\bar d}{N-1}\approx\frac{\bar d}{N}.$$
**Terverifikasi eksak** pada instans uji: $\mathrm{diag}(K_{ab})_{\max}=1{,}44\times10^{-15}$; $\mathrm{Tr}(K^\top K)$ basis-asal $=$ basis-eigen $=7188{,}000=\bar d N$ persis.

**Langkah 2 (ETH, asumsi standar — TIDAK teruji identik).** Asumsi *eigenstate thermalization* mengandaikan varians global berlaku pula pada pasangan tingkat berdekatan: $|K_{ab}|_{\rm tipikal}\sim\sqrt{\bar d/N}$. **Diuji langsung dan GAGAL kuantitatif**: elemen dekat-diagonal ($|a-b|\in[3,30)$, jendela tengah-spektrum) punya varians hanya $0{,}29$–$0{,}30\times$ rata-rata global, bukan $1{,}0\times$ seperti diasumsikan ETH naif.

**Langkah 3–4 (kriteria Pandey–Mehta).** Crossover pada $\varepsilon_c|K_{ab}|_{\rm tipikal}\sim\Delta$ (jarak-tingkat rata-rata) memberi:
$$\boxed{\varepsilon_c(N) = \frac{C}{\sqrt{\bar d\, N}}}\qquad\Rightarrow\qquad \alpha=\tfrac12 \text{ (eksponen), } C=O(1)\text{ (prefaktor, TIDAK diturunkan murni).}$$

## 3. Uji statistik lintas-$N$

Sapuan $N\in\{500,800,1200,1800,2600\}$, **9 benih acak per titik** (`random_sphere`, dari $\bar d\approx6$ konstan — triangulasi Delaunay-bola), $\varepsilon_c$ diukur via interpolasi $\langle r\rangle$ ke titik-tengah GOE–GUE $r_{\rm mid}=0{,}5652$.

| $N$ | median $\varepsilon_c$ | SEM |
|---|---|---|
| 500 | 0,00590 | 0,00224 |
| 800 | 0,00440 | 0,00063 |
| 1200 | 0,00390 | 0,00043 |
| 1800 | 0,00270 | 0,00024 |
| 2600 | 0,00290 | 0,00013 |

**Fit median (tahan-outlier):** $\varepsilon_c\approx0{,}104\cdot N^{-0{,}468}$.

**Bootstrap ($n=5000$, resample per-$N$ dari 9 benih):** eksponen $\alpha$ (median) $=0{,}485$; **CI-68% $[0{,}383,\,0{,}619]$; CI-95% $[0{,}273,\,0{,}781]$.** Prediksi $\alpha=1/2$ **jatuh di dalam CI-95%** (dan hampir di tengah CI-68%).

![R4c-teorema — eksponen skala terkonfirmasi statistik, prefaktor fenomenologis]({{artifact:art_42c202f4-4a9e-4157-8537-face7cceb1ab}})

## 4. Uji konstanta $C$ — kegagalan jujur

Prediksi $C$ dari varians **lokal** terukur langsung (bukan global): $C_{\rm pred}\approx2{,}25$ (dari $\Delta_{\rm local}/|K|_{\rm tipikal,\,local}\times\sqrt{\bar d N}$ pada $N{=}1500$). Fit empiris median: $C_{\rm fit}\approx0{,}104$. **Rasio $C_{\rm pred}/C_{\rm fit}\approx21{,}5\times$.**

**Ini bukan "orde-besaran konsisten" — ini kegagalan kuantitatif yang harus dilaporkan tanpa dihaluskan.** Sumber gap yang teridentifikasi, tanpa diselesaikan:
1. Rapat-keadaan $L_{\rm sym}$ pada graf derajat-hingga bukan semicircle Wigner murni — $\Delta_{\rm local}$ jendela-sempit bisa salah taksir rapat-keadaan efektif yang relevan bagi crossover global.
2. Kriteria "$\varepsilon|K|_{\rm tip}\sim\Delta$" adalah taksiran orde-besaran; definisi presisi Pandey–Mehta memakai parameter difusi Dyson $\lambda=2\pi^2\rho^2\langle K^2\rangle\varepsilon^2/\Delta$ dengan faktor $\pi^2$ dan $\rho$ yang tak saya turunkan cermat.
3. Definisi operasional $\varepsilon_c$ (titik-tengah $r$ GOE–GUE) adalah pilihan konvensi, bukan $\lambda=1$ Pandey–Mehta — faktor konversi antar keduanya tidak diturunkan.

## 5. Vonis (disiplin tiga-cabang, wajib eksplisit — §2.5 Fondasi v0.4)

| komponen klaim | cabang | status |
|---|---|---|
| **Eksponen $\alpha=1/2$** | 🟡 **konjektur presisi, terkonfirmasi statistik** | identitas trace eksak (Langkah 1) + ETH standar (Langkah 2, gagal kuantitatif tapi cukup untuk skala) $\Rightarrow$ prediksi $\alpha=0{,}5$ jatuh di CI-95% bootstrap dari 45 pengukuran independen (5 $N$ × 9 benih) |
| **Prefaktor $C$** | 🔴 **tetap fenomenologis** | derivasi Langkah 4 gagal kuantitatif (gap $21{,}5\times$); $C$ hanya diketahui lewat fit, bukan diturunkan |
| **Klaim R4c asal ("cocok dg prediksi umum")** | naik status sebagian | dari *pola empiris satu-$N$* menjadi *konjektur eksponen teruji-multi-$N$*, TAPI bukan teorema (§2.5 syarat 2: bukti tetap bertumpu pada asumsi ETH tak-terbukti untuk graf ini, bukan deduksi murni) |

**Kesimpulan jujur:** uji ini **tidak** menghasilkan teorema — ETH pada Langkah 2 tetap asumsi, bukan derivasi, sehingga syarat "bukti deduktif" (§2.5 syarat teorema #2) belum terpenuhi. Yang berhasil: eksponen $-1/2$ kini berdiri sebagai **konjektur presisi** dengan dukungan statistik yang jauh lebih kuat dari sebelumnya (dari 1 titik data ke interval kepercayaan bootstrap 45-pengukuran), dan derivasinya **mengikatkan** identitas trace eksak (bukan sekadar analogi RMT umum) ke struktur $K_{\rm skew}$ yang spesifik-SIG kami. Yang gagal naik status: prefaktor $C$, yang tetap murni fenomenologis — sebuah kegagalan terdiagnosis (bukan diam-diam disembunyikan), sesuai prinsip *falsifiabilitas di atas keindahan*.

## 6. Agenda lanjutan

1. **Perbaiki definisi $\Delta$**: pakai rapat-keadaan efektif dari fungsi-jejak $\mathrm{Tr}(e^{-tL})$ (bukan jarak-tingkat jendela-sempit) untuk menutup gap $C$.
2. **Turunkan konversi $r_{\rm mid}\leftrightarrow\lambda_{\rm Pandey-Mehta}=1$** secara eksplisit — ini kandidat penutup gap terbesar.
3. **Uji ETH langsung**: apakah gagalnya Langkah 2 (varians lokal $0{,}3\times$ global) bersifat universal-SIG atau spesifik `random_sphere` — uji pada `degree_bounded_sphere`/R3f untuk membedakan.

---

## 7. Reproduksibilitas
- Operator: $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$, `numpy.linalg.eigvalsh` (Hermitian kompleks).
- $\langle r\rangle$: jendela tengah-spektrum $[0{,}1N,0{,}9N]$; $\varepsilon_c$ via interpolasi linear ke $r_{\rm mid}=0{,}5\,(\mathrm{GOE}_{\rm ref}+\mathrm{GUE}_{\rm ref})=0{,}5652$ ($\mathrm{GOE}_{\rm ref}=0{,}5307$, $\mathrm{GUE}_{\rm ref}=0{,}5996$, Atas–Bogomolny 2013).
- Sapuan: $N\in\{500,800,1200,1800,2600\}$ × 9 benih (`random_sphere`, `tifpy_generative` v10); grid $\varepsilon\in$ geomspace$(10^{-3},0{,}15,14)$.
- Bootstrap: resample-dengan-pengembalian per-$N$ dari 9 benih, $n=5000$, refit slope log-log per iterasi.
- Handoff: `handoff/r4c_theorem_sweep.json`, `handoff/r4c_extra_seeds.json`, `handoff/r4c_2600_extra.json`. Figur: `sig_R4c_teorema_epsc.png`.

*Sumber: `PSI-SIG_R4c_rmt.md` (pola empiris asal), `PSI-SIG_R3WHI_kskew.md` ($K_{\rm skew}$), `PSI-SIG_Fondasi_v0.1.md` §2.5 (CAEM, kriteria teorema, disiplin tiga-cabang). Referensi: A. Pandey, M. L. Mehta, *Gaussian ensembles of random matrices*, Commun. Math. Phys. **87**, 449 (1982) (kriteria crossover); Y. Atas et al., Phys. Rev. Lett. **110**, 084101 (2013).*
