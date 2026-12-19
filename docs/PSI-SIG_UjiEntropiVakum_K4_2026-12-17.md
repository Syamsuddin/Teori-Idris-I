# Uji entropi keterjeratan vakum: mengunci $\ell/\ell_P$ pada kristal $K_4$

*17 Desember 2026. Pra-registrasi `prereg_EntropiVakum_K4_2026-12-17.json`, sha256 `612a89854b4b8f403ef70795969fbad3d9c3f19ca2e540e3cf217feb91d5ca1b`, dibekukan 05:01 UTC sebelum hitungan. Induk: `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md` (prereg `a47bf2f4`).*

## Abstrak

Kamus Planck menyisakan satu parameter bebas, yaitu perbandingan panjang sisi graf dengan panjang Planck, $\ell/\ell_P$. Uji ini menghitung entropi keterjeratan vakum Dirac–Kähler pada kompleks sel kristal $K_4$ menembus bidang datar. Hasilnya dibaca lewat rumus Bekenstein–Hawking $S=A/4\ell_P^2$.

Hasil:

- Hukum luas berlaku tepat: $S=\eta A/\ell^2$, konvergen sampai $3\times10^{-8}$ terhadap ukuran.
- Koefisien $\eta$ hanya bergantung pada kompleks sel kombinatorik. Ia tidak bergantung pada bobot PSI VI′-M maupun $\kappa$ (Lema 25, selisih $3\times10^{-14}$).
- $\eta=0{,}250$–$0{,}311$ pada lima potongan, sehingga $\ell/\ell_P=1{,}00$–$1{,}11$.
- $\eta$ bergantung pada orientasi (rasio 1,24) dan pada letak potongan mikroskopik (16,5%).

**Vonis menurut aturan: tegak bersyarat, sebagai rentang.** Syaratnya dua hipotesis tertulis: aturan isi vakum (V1) dan identifikasi entropi (V2). Akibatnya, hipotesis lama "satu sisi graf = panjang Planck" (H-$\ell$, L1b) tidak lagi anggapan bebas: ia keluar dari hitungan dalam 11%. Ramalan foton (D15) menjadi angka tanpa parameter bebas, $E_{QG,2}=1{,}56$–$1{,}91\,E_P$. Angka ini tujuh orde di atas batas data sekarang, jadi lolos tanpa daya gugur.

## 1. Hipotesis tertulis

- **V1 (isi vakum).** Vakum adalah laut Dirac operator Hodge–Dirac $D=d+\delta$ pada 20 orbital per sel (4 simpul, 6 sisi, 6 muka, 4 ubin), berstatistik fermion. Matriks korelasinya $C=(1-\operatorname{sgn}D)/2$. Ini pilihan, bukan turunan.
- **V2 (identifikasi).** $S_{\rm keterjeratan}=S_{\rm BH}=A/4\ell_P^2$, dengan hanya medan kompleks sel yang dihitung. Ini hipotesis gravitasi terinduksi.

Dengan V2, yang sebenarnya diturunkan adalah konstanta gravitasi dalam satuan kisi: $G=\dfrac{1}{4\eta}\,\dfrac{\ell^2c^3}{\hbar}$.

## 2. Lema dan cara

**Lema 25 (vakum kombinatorik).** $\operatorname{sgn}D$ hanya bergantung pada $d_0,d_1,d_2$. Ia tidak bergantung pada bobot per-lapis sel maupun pada $\kappa$.

*Bukti.* $\mathcal D=a\,d_0\oplus b\,d_1^\dagger\oplus c\,d_2$ bekerja pada sektor-sektor yang saling tegak lurus, karena $d_1d_0=0$ dan $d_2d_1=0$. Faktor polar jumlah langsung adalah jumlah langsung faktor polar, dan faktor polar tidak berubah oleh skalar positif $a,b,c$. $\square$ *Status: teorema; dicek buta (P1).*

Akibat: vakum proses waktu-kontinu dan waktu-diskret sama pada tingkat ini, dan $\eta$ adalah bilangan murni milik kompleks sel $[10^3]$.

**Cara.** Potongan setengah-ruang sepanjang bidang kisi. Momentum sejajar bidang kekal, sehingga $S/A$ adalah rerata entropi rantai 1D atas zona Brillouin 2D (kisi titik-tengah $16\times16$). Rantai: cincin $N_3=64$ sel dengan pelintir antiperiodik; daerah $A$ separuh cincin; dua potongan, dibagi dua. $\eta=\langle S\rangle\,\ell^2/A_{2D}$, dan $\ell/\ell_P=2\sqrt\eta$.

## 3. Gerbang (semua lolos)

| gerbang | hasil |
|---|---|
| G1 dimer melintasi potongan: $S=\ln2$ | selisih $5{,}8\times10^{-13}$ |
| G2 rantai kritis $c=1$: kenaikan $(1/6)\ln2$ per penggandaan | galat relatif $3{,}0\times10^{-4}$ |
| G3 jejak $C_A$ = setengah orbital; nilai eigen dalam $[0,1]$ | jejak tepat 160; nilai eigen dalam $[-1{,}5\times10^{-15};\,1+3\times10^{-15}]$ |

## 4. Hasil

| ramalan | hasil | vonis |
|---|---|---|
| P1 bebas bobot ($<10^{-8}$) | selisih relatif $2{,}8\times10^{-14}$ pada tiga set bobot | lolos |
| P2 hukum luas ($<2\%$) | $N_3=96$ lawan 64: $2{,}7\times10^{-8}$ | lolos |
| P3 kisi momentum ($<2\%$) | $N_k=24$ lawan 16: $2{,}6\times10^{-4}$ | lolos |
| P4 $\eta\in[0{,}05;2]$ | $0{,}250$–$0{,}311$ | lolos |
| P5 isotropi | rasio maks/min $1{,}242$; sebaran tiga potongan (110) $16{,}5\%$ | **sebagian (rentang)**; ketergantungan potongan mikroskopik dominan |

| potongan | $A_{2D}$ | $\langle S\rangle$ per sel bidang | $\eta$ | $\ell/\ell_P$ |
|---|---|---|---|---|
| (110) lewat $n_3$ | 2,828 | 1,64903 | 0,29151 | 1,0798 |
| (110) lewat $n_1$ | 2,828 | 1,41519 | 0,25017 | 1,0003 |
| (110) lewat $n_2$ | 2,828 | 1,41519 | 0,25017 | 1,0003 |
| (100) | 4,000 | 2,48597 | 0,31075 | 1,1149 |
| (111) | 6,928 | 4,03204 | 0,29099 | 1,0789 |

**Akibat (bersyarat V1, V2).**

| besaran | nilai |
|---|---|
| $\ell/\ell_P$ | $1{,}00$–$1{,}11$ |
| $G$ dalam satuan $\ell^2c^3/\hbar$ | $0{,}80$–$1{,}00$ |
| lama satu detak $\tau$ | $0{,}45$–$0{,}50\,t_P$ |
| $E_{QG,2}$ foton (D15) | $1{,}56$–$1{,}91\,E_P$ |
| energi trio fermion | $2{,}75$–$3{,}06\,E_P$ |

D15 lawan LHAASO ($6\times10^{-8}E_P$): lolos, tanpa daya gugur (selisih lebih dari tujuh orde).

## 5. Pembahasan

1. **Sambungan dengan hasil lama.** U-K1 dan U7 (garis SIG lama) menyatakan $G=a^2$ dalam satuan alami, dengan $a$ jarak kisi. Uji ini memberi $G=(0{,}80$–$1{,}00)\,\ell^2$ lewat jalur yang berbeda. Keduanya searah, tetapi U7 sudah mencatat bahwa $\eta$ medan bebas bergantung regulator. Di sini regulatornya kristal itu sendiri, dan ketergantungan itu muncul kembali sebagai ketergantungan pada potongan.
2. **Nilai $\eta=0{,}2502$ pada dua potongan** berjarak $7\times10^{-4}$ dari $1/4$, sedangkan galat kisi sekitar $3\times10^{-4}$. Ini **tidak diklaim** sebagai $\ell=\ell_P$ tepat: tiga potongan lain memberi $0{,}29$–$0{,}31$, dan tidak ada alasan teoretis untuk memilih potongan itu. Dicatat sebagai kebetulan yang belum diuji.
3. **Mengapa rentang, bukan satu angka.** Koefisien hukum luas adalah besaran UV. Pada kisi ia bergantung pada arah bidang dan pada cara derajat bebas dibagi di dekat bidang. Entropi lubang hitam tidak boleh bergantung pada hal itu. Jadi diperlukan aturan potongan kanonik, atau rerata atas potongan. Itu belum ada.
4. **Kritik atas V2.** Rumus Bekenstein–Hawking sebagai entropi keterjeratan menuntut semua medan dihitung, termasuk graviton. Di sini hanya 20 orbital kompleks sel. Jadi $\ell/\ell_P\approx1$ adalah pernyataan orde besaran yang bersyarat, bukan pengukuran.
5. **Yang berubah bagi program.** Skala energi teori terkunci di dekat skala Planck. Trio fermion ($\approx3E_P$) dan pelanggaran Lorentz ($\approx1{,}6$–$1{,}9E_P$) sama-sama tak terjangkau data. Teori ini, pada tahap sekarang, konsisten dengan semua batas dan tidak punya ramalan energi rendah yang dapat gagal. Ramalan semacam itu hanya bisa datang dari massa kecil (cacat, penekanan eksponensial) atau dari struktur yang selamat di IR (misalnya pola arah $K_4$, cacah sektor).

## 6. Batas

- Vakum fermion Dirac–Kähler saja (V1); vakum boson untuk foton tidak dihitung.
- Potongan datar tak hingga; tidak ada permukaan lengkung.
- Lima potongan; rerata bola tidak dihitung.
- Batas LHAASO: ~~dikutip dari dosir D13; tidak diperiksa ulang~~ diperiksa 17 Des 2026 sore pada abstrak arXiv:2402.06009 ($E_{QG,2}>6\times10^{-8}E_{\rm Pl}$; Phys. Rev. Lett. 133, 071501).

## 7. Jahitan (selesai 17 Des 2026 sore; semula usulan)

*Dijahit atas persetujuan Pak Syams: register (baris hukum luas, baris $\ell/\ell_P$, baris V1/V2), neraca v40 (entri C12 berstatus aktif-berisiko, bukan entri lolos; D15 menjadi sebagian diuji; B32), Daftar Utang konsolidasi ke-23 (keempat utang di bawah), dan makalah §4.45. Butir usulan semula:*

- **Register:** baris "Hukum luas vakum Dirac–Kähler; $\eta$ kombinatorik (Lema 25)" sebagai teorema + numerik; baris "$\ell/\ell_P=1{,}00$–$1{,}11$" sebagai bersyarat pada V1, V2.
- **Neraca:** D15 diperbarui: di bawah V1, V2 menjadi angka tanpa parameter bebas, lolos tanpa daya gugur. Hipotesis H-$\ell$ naik dari anggapan menjadi akibat bersyarat.
- **Daftar Utang:** U-Isi-Vakum (V1), U-Potongan-Kanonik (aturan potongan atau rerata), U-Entropi-Boson (sektor foton sebagai boson), U-Ramalan-IR (ramalan energi rendah yang dapat gagal).

## Rujukan yang dipakai

- Metode matriks korelasi untuk entropi fermion bebas (Peschel 2003) dan reduksi dimensi untuk potongan datar: pernyataan baku, dari pengetahuan; dikalibrasi lewat G1–G3.
- Bekenstein–Hawking $S=A/4\ell_P^2$; gagasan gravitasi terinduksi (Sakharov; Jacobson): dari pengetahuan, tidak dibaca ulang.
- Dokumen Project: `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`, `PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md` (H-$\ell$, batas LHAASO), Daftar Utang (U6, U7, U-K1).

Berkas hitung (lingkungan cloud): `results/EntropiVakum_hasil.json`, `results/prereg/prereg_EntropiVakum_K4.json`, skrip `.cache/entropi_vakum.py`.
