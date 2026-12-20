# Uji Massa: bentuk, keunikan, dan keamanan suku massa materi bermuatan jalur $K_4$

*17 Desember 2026. Permintaan Pak Syams 17:07 WITA: "kerjakan uji untuk U-Massa-Materi-Bermuatan". Status: selesai dihitung dan **dijahit ke dokumen master 17 Des 2026 19:45 WITA** (neraca v43: A36, B35; register status klaim; Daftar Utang konsolidasi ke-26; makalah versi 90 §4.49; papan skor v43). Pra-registrasi `prereg_UjiMassa_K4_2026-12-17.json` (sha256 `d9486009fa6175230f288f269bc9521295cba6feb4b0e7b6fae0f9f72d79c6f2`, beku 17:16:56 WITA); adendum 1 `adendum1_UjiMassa_K4_2026-12-17.json` (sha256 `8bfd48b6e6bb0ad12accdb8bf0d91032542ad1501b1461754132edf54f1c79d3`, beku 17:19:55 WITA, sebelum ada besaran $K_4$ yang dihitung). Hasil mesin: `UjiMassa_hasil.json`, `UjiMassa_baris.json`.*

> **Catatan kesalahan:** 1 adendum (dibekukan sebelum ada besaran $K_4$ dihitung); 3 klausul cacat rumusan (objek kalibrasi G6, klausul konvergensi G3, klausul Ward P4); 0 butir diselesaikan tidak buta. Rincian di §3 dan §6. Format catatan ini mengikuti `Daftar_Periksa_PraRegistrasi_2026-12-17.md`.

## Abstrak

Di bawah kopling K-b, empat medan Weyl tak bermassa jalur $K_4$ bermuatan, padahal alam tidak punya partikel bermuatan tak bermassa. Uji ini menyerang jalan keluar (a): adakah suku massa, seperti apa bentuknya, dan amankah ia. Hasil: (1) di dalam teori sekarang massa nol terkunci; bobot acak tidak mengangkat satu pun moda nol (20 dari 20 undian). (2) Suku massa yang lolos simetri rotasi kisi hanya keluarga dua-parameter $aS+bN$, dengan $M^2=(a^2+b^2)\mathbb 1$: semua medan bermassa **sama**; bila balik-waktu dipegang, tinggal $mS$. (3) $mS$ tidak membocorkan kiralitas ke foton untuk pengisian Bc ($\lvert h\rvert\le6{,}0\times10^{-17}$ pada 64 nilai). (4) Penyaringan muatan bermassa pada $K_4$ cocok dengan rumus kontinu dua medan Dirac bermuatan satu, simpangan maksimum 1,2%. Keenam ramalan buta lolos. Akibat jujurnya: massa menuntut bahan baru, dan bahkan dengan bahan itu isinya dua fermion kembar; jalan (a) sendirian tidak memberi materi bermuatan yang dikenal.

## 1. Objek

$H_m(A)=H_A+mS$, dengan $H_A$ operator Hodge–Dirac kompleks sel berkopling K-b dan $S=(-1)^{\rm derajat}$. Pengisian utama Bc; R hanya kontrol kepekaan. Satuan $\hbar=c=1$, panjang dalam koordinat kisi ($\ell=1/\sqrt2$).

## 2. Lema

**Lema 37 (massa nol terlindung).** Untuk bobot Hodge positif apa pun dan medan $A$ apa pun: (i) $\{S,H_A\}=0$, sehingga $H_A$ tidak memuat suku yang komut dengan $S$; (ii) $\dim\ker H(\Gamma)=\sum_p b_p=8$.

*Bukti.* (i) Lema 31. (ii) Dengan bobot diagonal $M_p$, $\tilde d_p=M_{p+1}^{1/2}d_pM_p^{-1/2}$ tetap memenuhi $\tilde d\tilde d=0$, dan $\ker(\tilde d+\tilde d^{\,T})$ isomorf dengan kohomologi, yang tidak bergantung pada bobot. ∎ *Status: teorema; uji jatuh P3.*

**Lema 38 (bentuk massa; massa kembar).** Misalkan $\Gamma_i$ ($i=1,2,3$) proyeksi $\partial H/\partial q_i$ pada 8 moda nol di $\Gamma$, dan $\mathcal M=\{M=M^\dagger:\{M,\Gamma_i\}=0\}$.

- (a) $\dim_{\mathbb R}\mathcal M=8$, terbelah 4 (komut $S$) + 4 (antikomut $S$).
- (b) Bila grup rotasi kisi bekerja pada moda nol sebagai $A_1\oplus T_1\oplus T_1\oplus A_1$, subruang $\mathcal M$ yang invarian berdimensi 2, direntang $S$ dan $N=\Gamma_1\Gamma_2\Gamma_3S$.
- (c) $S^2=N^2=\mathbb 1$ dan $\{S,N\}=0$, jadi $(aS+bN)^2=(a^2+b^2)\mathbb 1$: semua medan bermassa sama.
- (d) Dalam basis riil $\Gamma_i$ imajiner, jadi $N$ imajiner (ganjil balik-waktu). Yang genap balik-waktu hanya $S$.

*Bukti.* $M\in\mathcal M$ setara dengan $MS$ komut dengan semua $\Gamma_i$. $\kappa=i\Gamma_1\Gamma_2\Gamma_3$ sentral di aljabar Clifford, $\kappa^2=1$, dan antikomut dengan $S$, jadi kedua ruang eigennya berdimensi 4; komutan $\{\Gamma_i\}$ adalah $M_2(\mathbb C)\oplus M_2(\mathbb C)$, dan syarat Hermitian menyisakan 8 dimensi riil (a). Isi wakilan $A_1\oplus T_1$ per blok berarti ruang kelipatan dua-dimensi itu berputar sebagai spin-½, sehingga menurut lema Schur yang invarian hanya $\alpha+\beta\kappa$; Hermitian memaksa $\alpha$ riil dan $\beta$ imajiner (b). (c) dari $(\Gamma_1\Gamma_2\Gamma_3)^2=-1$ dan antikomutasi dengan $S$. (d) dari $H(q)^*=H(-q)$. ∎ *Status: teorema bersyarat pada isi wakilan; uji jatuh P1, P2. Tidak khas $K_4$: kisi kubik memberi angka yang sama.*

**Lema 39 (massa aman dari birefringen, juga pada frekuensi tak nol).** Untuk pengisian yang menghormati paritas umum $\mathcal P$ (Bc): $\Pi^{(m)}_{ij}(q,i\omega)=\Pi^{(m)}_{ji}(q,i\omega)$, jadi girotropi nol.

*Bukti.* $\mathcal PS\mathcal P^\dagger=-S$ dan $\mathcal PH_A\mathcal P^\dagger=H_{\mathcal PA}$ (Lema 33), sehingga $C=S\mathcal P$ memberi $C\,H_m(A)\,C^\dagger=-H_m(\mathcal PA)$. Aksi efektif Euklides lautan terisi, $-\operatorname{Tr}\ln(\partial_\tau+H_m)$, karena itu sama untuk $A(\tau)$ dan $(\mathcal PA)(-\tau)$. Untuk $A=a\,e^{i(q\cdot x-\omega\tau)}+{\rm c.c.}$ pemetaan itu mengganti $a\to-a^*e^{-2iq\cdot p_0}$, sehingga $a^\dagger\Pi a=a^\dagger\Pi^{T}a$. ∎ *Status: teorema (bersandar pada Lema 33); uji jatuh P4.* Secara statik: $(H_A+mS)^2=H_A^2+m^2$, energi vakum hanya fungsi nilai singular $\mathcal D_A$.

**Akibat 40.** $mS$ memecah simetri kiral $S$ dan paritas umum $\mathcal P$ sekaligus (yang selamat adalah gabungan $S\mathcal P$). Harfiahnya: sel kristal dan sel kristal dual berbeda energi diam. Bahan yang ada tidak membedakan keduanya; sumber $m$ harus bahan baru.

## 3. Gerbang kalibrasi

| gerbang | hasil | ambang | vonis |
|---|---|---|---|
| G0 spektrum $\pm\sqrt{\sigma^2+m^2}$ | kubik $3{,}6\times10^{-15}$; $K_4$ $1{,}1\times10^{-14}$ | $10^{-12}$ | lolos |
| G1 batas $m\to0$ lawan rutin lama | kubik $1{,}3\times10^{-14}$; $K_4$-R $7{,}4\times10^{-15}$ | $10^{-10}$ | lolos |
| G2 lawan sel-super eksak, $m=0{,}3$ | kubik $5{,}3\times10^{-9}$; $K_4$-R $1{,}2\times10^{-9}$, $\lvert G\rvert/\lvert dG\rvert=2{,}2\times10^{8}$ | $10^{-6}$; $10^{3}$ | lolos |
| G3 protokol P6 pada kubik | $d$ maks 0,71% | 5% | lolos |
| G3 klausul konvergensi $N=32$ lawan 64 | 3,3% | 1% | **gagal** → G3′ |
| G3′ (adendum 1) $N=128$ lawan 64 | beda maks $1{,}6\times10^{-4}$ | 1% | lolos |
| G4 medan seragam kubik | $1{,}2\times10^{-13}$ | $10^{-9}$ | lolos |
| G5 operator simetri | 24 rotasi, 0 tak terpetakan, 0 konflik, kovarian $3{,}8\times10^{-15}$ | $10^{-12}$ | lolos |
| G6 aljabar luar, objek beku | 8; 4+4; 2; **2** | 8; 4+4; 2; 1 | **gagal** → G6′ |
| G6′ (adendum 1) simbol yang benar | 8; 4+4; 2; 1 (tumpang-tindih dengan $S$: 1,0) | sama | lolos |
| G7 kepekaan cacah moda nol | 0 moda nol sesudah gangguan | 0 | lolos |

Dua kegagalan gerbang adalah kesalahan rumusan saya, bukan kegagalan penduga. G6: objek kalibrasi yang dibekukan, $\Gamma_i=e_i\wedge+\iota_i$, bukan simbol $d+\delta$; yang benar $\Gamma_i=i(e_i\wedge-\iota_i)$, imajiner seperti di kisi. G3: klausul membandingkan dengan kisi $N=32$ yang terlalu kasar untuk $m_1=0{,}2$. Keduanya diperbaiki lewat adendum yang dibekukan sebelum ada besaran $K_4$ dihitung; ramalan $K_4$ tetap buta. Kontrol tambahan: analisis P1/P2 pada kisi kubik memberi 8; 4+4; 2; 1.

## 4. Hasil ramalan buta pada $K_4$

| | ramalan | hasil | vonis |
|---|---|---|---|
| P1 | $\{\Gamma_i,\Gamma_j\}=2\delta_{ij}$; $\dim\mathcal M=8=4+4$ | simpangan $6{,}7\times10^{-15}$; 8 = 4 + 4 | lolos |
| P2a | karakter $A_1,T_1,T_1,A_1$ | simpangan $1{,}3\times10^{-15}$ | lolos |
| P2b | invarian rotasi berdimensi 2 | 2 | lolos |
| P2c | $M^2$ skalar (massa kembar) | simpangan $9{,}6\times10^{-15}$ | lolos |
| P2d | invarian + riil berdimensi 1, sama dengan $S$ | 1; tumpang-tindih 1,0 | lolos |
| P3 | 20 undian bobot acak: tepat 4 nilai singular nol | 20 dari 20; nol maks $1{,}1\times10^{-15}$; tak-nol terkecil 1,48 | lolos |
| P4 | Bc bermassa: maks $\lvert h\rvert<10^{-8}$ | $6{,}0\times10^{-17}$ (64 nilai; $m=0{,}1$ dan $0{,}3$) | lolos |
| P5 | identitas $E^2=\lambda+m^2$; aras nol terbelah sama banyak | $1{,}4\times10^{-13}$ (Bc), $7{,}5\times10^{-13}$ (R); 2 dan 2; rasio aras 0,995; 0,990; 0,985 | lolos |
| P6 | penyaringan bermassa, $d_i\le5\%$ | $d$ maks 1,18%; konvergensi $N=48$ lawan 64: $3{,}3\times10^{-8}$ | lolos |

Rincian P6 ($N=64$, $m_1=0{,}2$, $m_2=0{,}4$, $N_D=2$):

| arah | $q$ | $Y$ | $Y$ teori | $d$ |
|---|---|---|---|---|
| 100 | 0,098 | 0,0099574 | 0,0100765 | 1,18% |
| 100 | 0,196 | 0,0083988 | 0,0085010 | 1,01% |
| 100 | 0,295 | 0,0062982 | 0,0063762 | 0,77% |
| 100 | 0,393 | 0,0040546 | 0,0041053 | 0,50% |
| 111 | 0,170 | 0,0104524 | 0,0105684 | 1,10% |
| 111 | 0,340 | 0,0068123 | 0,0068934 | 0,77% |
| 111 | 0,510 | 0,0030743 | 0,0031127 | 0,36% |

Mitra $S$ pada $K_4$ murni imajiner (bagian riil $4\times10^{-16}$), antikomut dengan $S$, dan menghubungkan derajat 0↔3 serta 2↔1, sesuai $N=\Gamma_1\Gamma_2\Gamma_3S$.

**Deskriptif, tanpa vonis.** (i) $K_4$-R bermassa tetap bocor: $\lvert h\rvert$ antara $1{,}4\times10^{-6}$ dan $1{,}5\times10^{-3}$ pada 96 nilai; massa mengubah besarnya tetapi tidak menghapusnya (contoh arah 100, $q=0{,}39$: $h(0)=4{,}3$; $5{,}2$; $8{,}1\times10^{-5}$ untuk $m=0$; $0{,}1$; $0{,}3$). (ii) Ofset mutlak $\chi_{m_1}-\chi_{m_2}$ terhadap rumus kontinu: $2{,}0$ sampai $2{,}8\times10^{-4}$ (artefak kisi, hilang dalam $Y$). (iii) Operator Hermitian riil invarian-rotasi pada moda nol: 6 = 4 (komut $S$) + 2 (antikomut $S$); dari keenamnya hanya $S$ yang berupa suku massa (antikomut dengan semua $\Gamma_i$). Lima lainnya bukan suku massa; akibat fisisnya tidak diuji di sini.

## 5. Vonis

Menurut aturan beku, cabang **"semua P lolos"**:

1. Keluarga "massa lahir dari bahan yang sudah ada" tertutup (Lema 37; calon entri neraca kelas B).
2. Bila ada sumber baru, bentuk massanya tunggal sampai satu sudut kiral, dan kembar (Lema 38).
3. Massa itu tidak berbenturan dengan batas birefringen pada orde ini untuk Bc (Lema 39).
4. Isi bermassa adalah dua medan Dirac bermuatan sama dan bermassa sama (P6). Pasangan seperti itu tidak dikenal di antara partikel bermuatan listrik. Jalan (a) hanya bertahan bersama (b), yaitu sektor yang bukan elektromagnetik biasa; atau pembacaan materi ini ditutup (c). Itu keputusan postulat.

## 6. Batas dan cacat yang dicatat

- **Dua gerbang gagal sesuai rumusan beku** (G6, klausul konvergensi G3) dan diganti lewat adendum 1; alasannya di §3.
- **Klausul tambahan P4 ("Ward $<10^{-9}$") salah rumus untuk $x>0$.** Transversalitas ruang hanya identitas pada $\omega=0$. Di $x=0$ terpenuhi (maks $1{,}0\times10^{-13}$); di $x>0$ nilainya 0,17 sampai 0,51 dan itu bukan pelanggaran. Kriteria utama P4 tidak terpengaruh. Menurut huruf pra-registrasi klausul itu tidak terpenuhi; saya catat sebagai cacat rumusan saya.
- **P5 adalah identitas eksak**; ia menguji kode, bukan teori.
- **Lema 38 tidak khas $K_4$**; kisi kubik memberi angka yang sama.
- **Tidak dijawab:** besar $m$ (U-Hierarki-Massa); sumber $m$; massa tak seragam; foton dinamis (U-Foton-Dinamis).
- **Pecah simetri spontan** hanya ditutup oleh pustaka hampiran: dalam hampiran quenched/pelangi massa dinamis baru muncul di atas $\alpha_c=\pi/3$ [1, 2], jauh di atas $\alpha\approx1/137$. Itu bukan teorema.
- Hasil respons memakai kisi $N=32$ (P4) dan $N=64$ (P6); satu nilai massa pasangan ($0{,}2$; $0{,}4$) untuk P6.

## 7. Jahitan (selesai 17 Des 2026 19:45 WITA, atas persetujuan Pak Syams 19:34 WITA)

- Neraca: satu entri kelas B (massa dari bahan yang ada: tertutup) dan satu entri kelas A (bentuk massa tunggal, kembar, aman birefringen; numerik internal + teorema bersyarat).
- Daftar Utang: U-Massa-Materi-Bermuatan → jalan (a) sendirian tertutup; tersisa keputusan (b) atau (c). U-Hierarki-Massa dipertajam: sumber $m$ harus memecah $S$ dan $\mathcal P$, mempertahankan $S\mathcal P$.
- Makalah: §4.49. Register status klaim: ~~dua baris~~ tiga baris baru dan catatan pada tiga baris lama. Papan skor dibuat ulang dari generator (`papan_skor_neraca_v43.png`).
- Koreksi yang ikut dijahit: di Daftar Utang (U-Hierarki-Massa) tertulis "satu-satunya suku massa yang diizinkan aljabar"; itu kelebihan klaim terhadap Lema 28 dan kini diberi penanda tersalip (Lema 38: ruang suku massa berdimensi 8).

## Rujukan (dipakai dan diperiksa)

1. V. P. Gusynin, A. W. Schreiber, T. Sizer, A. G. Williams, "Chiral symmetry breaking in dimensionally regularized nonperturbative quenched QED", arXiv:hep-th/9811184 (abstrak dan pendahuluan diperiksa 17 Des 2026: $\alpha_c=\pi/3$).
2. A. Bashir, M. R. Pennington, "Gauge independent chiral symmetry breaking in quenched QED", arXiv:hep-ph/9407350 (abstrak dan pendahuluan diperiksa 17 Des 2026: massa dinamis hanya di atas kopling kritis).
3. Dokumen Project: `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md` (Lema 26–28), `PSI-SIG_UjiKoplingKb_K4_2026-12-17.md` (Lema 30–31), `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md` (Lema 33), `Rancangan_UjiMassa_K4_2026-12-17.md`.
