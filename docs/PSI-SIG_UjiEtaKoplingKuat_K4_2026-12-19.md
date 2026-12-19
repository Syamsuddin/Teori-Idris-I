# Uji η kopling kuat: di rezim yang memberi massa, panjang sisi graf turun di bawah panjang Planck

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 1 klausul cacat rumusan (J1 v1: besar koreksi gangguan saya taksir terlalu kecil, tertangkap gerbang); 1 butir diselesaikan tidak buta (J1 v2, uji penskalaan pada data yang sudah terlihat).

*19 Desember 2026, 05:15 WITA. Atas "Lanjut dulu ke arah kedua" Pak Syams (05:01 WITA), arah R2 di `Telaah_Passarelli_InformasiKuantum_2026-12-19.md`. Beku dua tahap:*

- tahap 1: v1 `0f995126…` (tersalip), **v2 `4cbe4184…` (berlaku)**;
- **tahap 2 `f93d95df…`**, dibekukan sebelum besaran $K_4$ dihitung.

*Ketiga berkas terunggah byte-identik. Belum dijahit ke dokumen master.*

## Abstrak

C12 mengunci $\ell/\ell_P=1{,}00$–$1{,}11$ lewat koefisien hukum luas $\eta=0{,}250$–$0{,}311$, dihitung dari laut Dirac **bebas** (V1, kopling lemah). Uji Kopling Kuat menemukan bahwa massa spontan lahir di kopling **kuat**, dengan vakum Néel yang berupa keadaan hasil-kali, sehingga entropinya nol.

Uji ini menghitung $\eta$ sebagai fungsi kopling di sisi kuat, lewat teori gangguan di sekitar Néel, pada kelima potongan C12.

**Hasil.**

- **Lema 51 (teorema, terkalibrasi).** $\eta(x)=\kappa\,x^2\ln(1/x^2)+O(x^2)$ dengan $x=t/g^2$; jadi $\eta\to0$ di kopling kuat.
  - Pada rantai Schwinger yang dihitung eksak, simpangan rumus terhadap hasil eksak hilang sebagai $x^2$: $0{,}32\%\to1{,}2\%\to4{,}5\%$ saat $x$ berlipat dua.
  - Pada $K_4$: $\kappa=13{,}7$–$23{,}5$ (I-1) dan $103$–$181$ (I-$\ell$).
- **Ramalan K2 lolos.** Di tepi wilayah sah gangguan (peluang loncat per orbital $\le0{,}1$), $\eta=0{,}053$–$0{,}100$ pada kelima potongan dan kedua varian. Semuanya di bawah $0{,}25$, sehingga $\ell/\ell_P=0{,}46$–$0{,}63$.
- **Nilai C12 tidak tercapai di rezim kuat.** Perpanjangan formal rumus baru mencapai nilai C12 saat peluang loncat per orbital $0{,}48$–$1{,}19$. Di situ vakum Néel sudah bukan gambaran yang sah.

**Akibat.** $\ell\approx\ell_P$ (C12) milik rezim kopling lemah, tempat materi tak bermassa. Di rezim kopling kuat, tempat massa spontan lahir, $\ell$ lebih kecil dari $\ell_P$ dan bergantung kopling. Keduanya tidak bisa dipegang dalam rezim yang sama tanpa hitungan nonperturbatif di dekat ambang kopling.

## 1. Lema

**Lema 51 (entropi potongan di sekitar Néel).** Pada orde pertama dalam lompatan, vakum adalah
$$\lvert\psi\rangle\propto\lvert N\rangle+\sum_b\varepsilon_b\lvert b\rangle,\qquad\varepsilon_b=\frac{t\,|w_b|}{g^2\Delta_b},$$
dengan $\lvert b\rangle$ keadaan satu fermion meloncat lewat ikatan $b$ dari orbital terisi ke kosong, $w_b$ koefisien Hodge–Dirac ($2$, $\tfrac14$, $2$), dan $\Delta_b$ celah loncat lokal (Uji Kopling Kuat P6, satuan $g^2$).

Entropi keterjeratan sebuah potongan:
$$S=\sum_{b\ \text{memotong}}s(\varepsilon_b^2)+O(\varepsilon^4\ln\varepsilon),\qquad s(p)=-p\ln p-(1-p)\ln(1-p).$$
Koefisien suku utama $\varepsilon^2\ln(1/\varepsilon^2)$ tidak bergantung pada konvensi penempatan variabel fluks di batas (ruang Hilbert diperluas atau tidak).

*Bukti.*
- Loncatan yang tidak memotong potongan mengubah satu sisi saja, sehingga pada orde pertama ia tetap dalam sektor hasil-kali.
- Loncatan yang memotong mengubah cacah fermion kedua sisi, jadi keadaannya ortogonal di kedua sisi. Masing-masing menyumbang cabang Schmidt berbobot $\varepsilon_b^2$.
- Bila beberapa ikatan berbagi orbital yang sama di satu sisi, pengelompokan cabang hanya mengubah suku $O(\varepsilon^2)$ tanpa logaritma. Koefisien logaritmanya tetap $\sum\varepsilon_b^2$. $\square$

*Status:* teorema pada orde utama; dikalibrasi lewat J1.

**Koreksi (dari J1).** Koreksi relatif berorde $z\varepsilon^2$, dengan $z$ sebanding cacah ikatan yang ikut menormalisasi. Pada rantai $N=12$, $z\approx7{,}5$. Karena itu wilayah sah ditetapkan lewat peluang loncat per orbital $P_x=\sum_{b\ni x}\varepsilon_b^2\le0{,}1$.

**Hubungan ke $\eta$.** $\eta=\langle S\rangle\ell^2/A_{2D}$ dengan $\ell^2=\tfrac12$ (konvensi C12), dan $\ell/\ell_P=2\sqrt\eta$ di bawah V2.

## 2. Gerbang (tahap 1 v2, semua lolos)

| kode | kontrol | hasil |
|---|---|---|
| J1(a) | rantai Schwinger: celah loncat ikatan tengah $=\tfrac14$ | $0{,}25$ tepat |
| J1(b) | simpangan rumus terhadap diagonalisasi eksak hilang sebagai $x^2$ | $0{,}32\%$, $1{,}23\%$, $4{,}52\%$ pada $x=0{,}005$, $0{,}01$, $0{,}02$; nisbah $3{,}86$ |
| J2 | cacah ikatan memotong, kubik | 4 |
| J3 | geometri lima potongan C12 | $A_{2D}=2{,}828$; $2{,}828$; $2{,}828$; $4{,}000$; $6{,}928$ |

**Riwayat.** J1(b) v1 menuntut simpangan $<3\%$ di ketiga titik dan gagal di $x=0{,}02$ ($4{,}5\%$). Penyebabnya, koefisien koreksi $\approx7{,}5$, bukan $\approx1$ seperti yang saya taksir. Klausul diganti uji penskalaan (tidak buta).

## 3. Hasil pada $K_4$

Amplitudo loncat ternormalisasi $|w_b|/\Delta_b$:
- I-1: simpul–sisi dan muka–ubin $6{,}000$; sisi–muka $0{,}517$.
- I-$\ell$: $16{,}97$ dan $0{,}516$–$0{,}553$.

Tepi wilayah sah: $x_v=0{,}0304$ (I-1), $0{,}0108$ (I-$\ell$).

| potongan | ikatan memotong per sel | $\kappa$ (I-1) | $\eta(x_v)$ I-1 | $\ell/\ell_P$ I-1 | $\eta(x_v)$ I-$\ell$ | $\ell/\ell_P$ I-$\ell$ | $\eta$ C12 |
|---|---|---|---|---|---|---|---|
| (110) lewat $n_3$ | 23 | 20,04 | 0,0857 | 0,585 | 0,0789 | 0,562 | 0,2915 |
| (110) lewat $n_1$ | 22 | 13,67 | 0,0598 | 0,489 | 0,0530 | 0,461 | 0,2502 |
| (110) lewat $n_2$ | 22 | 13,67 | 0,0598 | 0,489 | 0,0530 | 0,461 | 0,2502 |
| (100) | 35 | 23,50 | 0,1000 | 0,632 | 0,0928 | 0,609 | 0,3108 |
| (111) | 59 | 19,19 | 0,0825 | 0,574 | 0,0753 | 0,549 | 0,2910 |

**K2 (ramalan buta): lolos** di kelima potongan dan kedua varian.

**K3 (deskriptif).**
- Titik tempat rumus mencapai nilai C12: $x^*=0{,}067$–$0{,}084$ (I-1), $0{,}026$–$0{,}037$ (I-$\ell$). Di sana $\varepsilon_{\max}=0{,}40$–$0{,}63$ dan $P_{\max}=0{,}48$–$1{,}19$, jauh di luar wilayah sah.
- Nisbah anisotropi $\kappa$ maks/min $1{,}72$ (I-1) dan $1{,}76$ (I-$\ell$), lebih besar dari C12 ($1{,}24$). Pola urutannya sama: (100) terbesar, (110) lewat $n_1$/$n_2$ terkecil.

## 4. Vonis menurut aturan beku

**K2 lolos.** Di wilayah sah kopling kuat, $\eta$ jauh di bawah nilai C12, jadi $\ell\approx\ell_P$ (C12) terikat rezim kopling lemah. Massa spontan (kopling kuat) dan $\ell\approx\ell_P$ tidak dapat dipegang bersama tanpa hitungan nonperturbatif dekat ambang. Usul entri neraca: **aktif-berisiko**.

## 5. Tafsir

1. **Ini bukan kegagalan C12, tetapi pembatasan wilayahnya.** C12 benar untuk vakum V1 (laut Dirac bebas). V1 sendiri hanyalah batas kopling lemah dari teori dengan foton dinamis. Sekarang ada dua rezim:
   - **kopling lemah:** materi tak bermassa, $\ell\approx\ell_P$;
   - **kopling kuat:** massa spontan, $\ell\lesssim0{,}6\,\ell_P$ dan bergantung kopling.
2. **Akibat bagi angka turunan.** $G=\ell^2/(4\eta)$ dalam satuan kisi. Bila alam berada di rezim kuat, angka-angka yang memakai C12 bergeser: lama satu detak, $E_{QG,2}$ foton (D15), dan energi trio fermion. Arahnya, skala kisi lebih kecil dari panjang Planck, jadi energi kisi lebih tinggi dari $E_P$. D15 tetap lolos tanpa daya gugur, karena bergeser menjauh dari batas data.
3. **Tak satu pun wilayah memberi keduanya sekaligus**, kecuali mungkin di dekat ambang $g_c$, tempat $\eta$ naik dari nol menuju nilai kopling lemah dan massa mengecil dari skala kisi. Itu satu-satunya tempat yang bisa memberi massa kecil dan $\ell\approx\ell_P$ sekaligus. Ia memerlukan hitungan nonperturbatif, yaitu uji ambang yang sama yang sudah diusulkan sesudah Uji Kopling Kuat.
4. **Isyarat untuk utang potongan kanonik.** Anisotropi di rezim kuat lebih besar ($1{,}7$ lawan $1{,}24$), dengan urutan potongan yang sama. Ketergantungan pada potongan berasal dari struktur ikatan, bukan dari rezim.

## 6. Batas

1. Orde utama gangguan; tepi wilayah sah ($P\le0{,}1$) adalah pilihan saya, tertulis di tahap 2.
2. Hanya sektor fermion. Entropi medan foton dari suku magnet berorde lebih tinggi dalam $1/g^2$ dan tidak dihitung.
3. Konvensi ruang Hilbert diperluas untuk suku $O(x^2)$. Suku utama tidak bergantung konvensi.
4. Varian II (foton kontinum) tidak dihitung: celah loncatnya bukan celah lokal yang tegas.
5. V2 (entropi keterjeratan = Bekenstein–Hawking) tetap hipotesis.
6. Kalibrasi J1 hanya pada rantai 1D; koefisien koreksi $z$ di 3D lebih besar karena lebih banyak tetangga.

## 7. Usul jahitan (belum dikerjakan)

- **Neraca:** entri C (aktif-berisiko): "$\ell\approx\ell_P$ dan massa spontan dalam satu rezim kopling", menunggu hitungan dekat ambang. Catatan pada C12: berlaku untuk rezim kopling lemah (V1).
- **Daftar Utang:** U-Isi-Vakum mendapat catatan bahwa V1 adalah batas kopling lemah, dan dengan foton dinamis pilihan vakum bergantung kopling. U-Potongan-Kanonik mendapat angka anisotropi rezim kuat.
- **Makalah:** §4.52.

## Rujukan

1. F. Berruto, G. Grignani, G. W. Semenoff, P. Sodano, *Phys. Rev. D* 57 (1998) 5070, [doi:10.1103/physrevd.57.5070](https://doi.org/10.1103/physrevd.57.5070): celah orde nol $\tfrac14$ (J1a).
2. G. Passarelli, arXiv:2612.28854, §15.3 (hukum luas pada keadaan dasar bercelah).
3. Dokumen Project: `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md` (C12, potongan), `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md` (celah loncat P6).

**Berkas hasil:** `results/EtaKoplingKuat_gerbang.json`, `results/EtaKoplingKuat_K4_hasil.json`.
