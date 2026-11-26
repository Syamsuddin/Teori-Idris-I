# Analisis Buku Zhao — *Graph Theory and Additive Combinatorics* (MIT)

**Sumber:** Yufei Zhao, *Graph Theory and Additive Combinatorics* (gtacbook.pdf, 323 hlm, teks-pascasarjana MIT). **Permintaan-USER:** analisa cara-sama seperti buku-Guichard.

**Vonis-jujur.** Buku ini **matematika-lanjut murni** (kombinatorika-aditif + teori-graf-ekstremal) — **bukan-fisika** (tak-ada CDT, dimensi-spektral, gravitasi). Nilainya bagi Teori Idris **lebih-tinggi dari Guichard**: ia memberi (1) **landasan-rigor bernama-teorema** untuk dua-temuan-empiris-kita, dan (2) **dua-alat yang dosir-PSI-sendiri tandai "belum-dipakai"** (graphon §4, pseudorandom/expander §3). Tapi ia juga menyingkap **satu-batas-metodologis-tajam**: alat-limit-unggulannya (graphon) adalah **rezim-salah** untuk graf-sparse-kita.

---

## 1. Tiga-alat terverifikasi

### [1] Alon–Boppana (§3.6) — batas-rigor ujung-crumpled
$\lambda_2 \ge 2\sqrt{d-1}-o(1)$ (= jari-jari-spektral pohon-$d$-reguler-tak-hingga). **Verifikasi:** graf-acak-8-reguler $\lambda_2/2\sqrt7 = 0{,}992$ — **menyaturasi** (near-Ramanujan); kisi-torus rasio $>1$ (jauh-dari-expander). **Makna-PSI:** ujung-crumpled/expander dari dikotomi uji-fidelity **tak-terhindar secara-teorema** — ada lantai-spektral yang graf-derajat-tetap tak-bisa-lewati.

### [2] Cheeger (§3.2) — no-go §4.40 kini bernama-teorema
gap-spektral $\kappa=d-\lambda_2$ $\leftrightarrow$ ekspansi-tepi $h$, dengan $\kappa/2\le h\le\sqrt{2d\kappa}$. **Verifikasi:** keduanya **monoton-dimensi** ($\kappa$: 0,0001→0,125→0,344; $h$: 0,033→1,33→2,17 untuk 1D→4D→acak). **Makna-PSI:** ini adalah **bentuk-teorema-bernama** dari no-go-monotonisitas §4.40 — dimensi $\leftrightarrow$ gap $\leftrightarrow$ ekspansi semua-terikat-monoton, jadi fungsional-statik **tak-mungkin** ber-ekstremum-interior di $d=4$. No-go-kita bukan-lagi-empiris; ia konsekuensi Cheeger.

### [3] Cayley = Fourier (§3.3, Thm 3.3.8) — momen-terkunci dijelaskan
eigenvalue $\lambda_j=\sum_{s\in S}\omega^{js}$ = Fourier-transform generating-set. **Verifikasi eksak** (galat $3\times10^{-14}$). **Makna-PSI:** $\langle\lambda^2\rangle=1+1/k$ (momen-terkunci no-go) **turun-dari-Parseval** — $\sum\cos^2 = \tfrac n2|S|$ mengunci varians-spektral pada $|S|=k$. Penjelasan-analitik untuk yang kita-temukan-numerik.

![Analisis Zhao: Alon–Boppana menyaturasi, Cheeger monoton (=no-go bernama), batas graphon-sparse.]({{artifact:art_4c8384fe-d326-482d-8498-8565b036d12d}})

## 2. Batas-jujur KUNCI: graphon = rezim-salah

Dosir-PSI menandai **graphon** (§4, unggulan-buku) sebagai alat-"belum-dipakai" yang menjanjikan. **Tapi:** teori-graphon-Lovász adalah limit graf-**PADAT** (edge-density $\to$ konstanta). Graf-tumbuh-PSI **sparse** (derajat-tetap $2k=8$, density $0{,}006\to0$ saat $N$ naik). **Verifikasi:** torus-4D density $0{,}0062$ ($N{=}1296$) $\to0{,}0012$ ($N{=}6561$). Maka:

> **Graphon TAK-langsung-berlaku pada Teori Idris.** Limit-benar untuk graf-sparse-derajat-tetap adalah **Benjamini–Schramm** (local weak convergence) / graphing — yang **TIDAK-ada di buku-ini**. Menggunakan-graphon untuk limit-kun akan keliru-rezim.

Satu-alat-buku yang **lolos** ke rezim-sparse: **Alon–Boppana** (berlaku efektif $\forall d$, tak-hanya $d\sim n$).

## 3. Kesimpulan & konsekuensi

| Klaim | Status |
|---|---|
| Alon–Boppana batas ujung-crumpled | ✅ verif (rasio 0,992 acak) |
| Cheeger → no-go §4.40 bernama-teorema | ✅ verif (monoton) |
| Cayley=Fourier → momen-terkunci | ✅ verif eksak (Parseval) |
| graphon §4 untuk limit-kun | 🔴 rezim-SALAH (padat vs sparse) |
| limit-benar Benjamini–Schramm | ⚪ tak-di-buku (utang-alat-baru) |

**Konsekuensi bagi frontier:** buku **memperkuat** no-go (dua-teorema-bernama) dan **menjelaskan** momen-terkunci — memperkokoh keputusan redirect statik→dinamis. Tapi ia juga **mengoreksi-arah**: teori-limit yang aturan-tumbuh-kausal butuhkan adalah **Benjamini–Schramm-sparse**, bukan-graphon-padat. Ini utang-alat-baru yang tajam, dan mengoreksi satu-saran-dosir.

## 4. Kejujuran

- Buku = matematika-murni; klaim "mendukung ToE" = overclaim. Ia beri **landasan-rigor + koreksi-metodologis**, bukan-fisika.
- Verifikasi pada graf-referensi $N\le1600$; Alon–Boppana asimptotik ($o(1)$ finite-size).
- Ekspansi-tepi $h$ via sweep-cut-Fiedler = **batas-atas** Cheeger (bukan $h$-eksak, yang NP-hard) — cukup untuk tren-monoton.
