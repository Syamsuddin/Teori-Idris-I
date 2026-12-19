# Uji kopling materi–foton (aturan K-b): materi jalur $K_4$ menjadi bermuatan

*17 Desember 2026. Pra-registrasi `prereg_KoplingKb_K4_2026-12-17.json`, sha256 `04a1a1640e95b537b90db0c2ee8a33b4f492886fd3fab25b1b6ff4cb2916803d`, dibekukan 05:59 UTC sebelum hitungan medan. Induk: `Telaah_Unifisika_KoplingMateriFoton_2026-12-17.md`, `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md`. Keputusan Pak Syams 13:52 WITA: K-b menjadi calon aturan, dan syarat gugur U-Kopling-Materi-Foton diganti tiga butir. ~~Belum dijahit ke dokumen master.~~ [Dijahit 17 Des 2026 16:55 WITA: neraca v42 (A34), register, Daftar Utang konsolidasi ke-25, makalah §4.47, papan skor v42.]*

## Abstrak

Aturan K-b menggandeng medan materi Dirac–Kähler pada kompleks sel kristal $K_4$ ke medan foton latar lewat turunan luar kovarian: tiap insidensi sel membawa fase angkut, dan fluks tiap muka dibagi rata di antara sepuluh "layang-layang"-nya. Uji ini memeriksa apakah aturan itu kovarian gauge dan apakah ia memberi elektrodinamika yang benar di energi rendah.

Hasil: semua gerbang dan semua ramalan buta lolos. Operatornya kovarian gauge sampai ketelitian mesin. Di medan magnet lemah seragam muncul aras Landau relativistik $E_n^2=2nB$ dengan $c=1$ dan muatan satuan, empat keadaan per kuantum fluks di tiap aras, dan aras nol yang berdispersi $\lvert E\rvert=ck_z$. Menurut aturan beku, vonisnya **tegak**: di energi rendah, jalur $K_4$ dengan K-b adalah elektrodinamika dengan dua medan Dirac bermuatan sama, tak kiral.

Tiga batas: besar muatan ($\alpha$) tetap bebas; foton masih medan latar, belum dinamis; dan hasil ini, seperti isi energi rendahnya, tidak khas $K_4$ (kompleks kubik memberi struktur yang sama).

Satu temuan sampingan yang tidak dipra-registrasi: cara pembagian fluks di dalam sel memengaruhi kebersihan aras. Pengisian tak simetris menimbulkan pembelahan aras yang linear dalam $B$ (seperti momen magnet anomali berorde $e\ell$), sedangkan pengisian barisentrik lebih bersih daripada "fluks rata" yang diuji sebagai aturan utama.

## 1. Objek

- Medan latar klasik seragam, $A(\mathbf x)=B(\mathbf x\cdot\mathbf u)\mathbf v$, $\mathbf B=B\,\mathbf u\times\mathbf v$.
- Jangkar sel: simpul di posisinya (realisasi standar), sisi di titik tengah, muka dan ubin di barisenter simpul-simpulnya.
- $\mathcal D_A[r,c]=(\text{bobot})(\text{tanda})\exp\!\big(i\!\int_{c}^{r}A\cdot d\mathbf l\big)$ sepanjang garis lurus antar-jangkar, untuk ketiga jenis insidensi; $H_A=\begin{pmatrix}0&\mathcal D_A^\dagger\\ \mathcal D_A&0\end{pmatrix}$; bobot PSI VI′-M $(2,\tfrac14,2)$.
- **Pengisian R (utama, "fluks rata"):** fase insidensi muka–sisi dikoreksi $\delta_k$ sehingga kesepuluh fluks layang-layang $(v_k,m_k,c_f,m_{k-1})$ tiap muka sama, $\Phi_f/10$. Insidensi ubin–muka memakai garis lurus antar-barisenter. *[Tersalip 17 Des 2026 16:55 WITA: R gugur terhadap data dalam Uji Bocor Kiralitas (neraca B34; `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md`). Pengisian yang berdiri adalah Bc. Hasil uji ini (kovarians gauge, aras Landau, cacah muatan) berlaku juga untuk Bc menurut P5.]*
- **Pembanding:** Bc (barisentrik murni, tanpa $\delta$) dan V (jangkar simpul).
- Sel-super magnetik: kisi $=\mathbb Z\mathbf a+\mathbb Z\mathbf L_2+\mathbb Z\mathbf L_3$, $\mathbf a=(1,1,1)$, $\mathbf L_2=(0,2,0)$, $\mathbf L_3=(0,0,2)$; $N$ sel sepanjang $\mathbf a$; syarat batas Bloch magnetik; $B=\pi m/N$.
- Geometri dicek lebih dulu terhadap nilai yang diketahui: $\lvert r_e\rvert^2=\tfrac12$, $\lvert A_f\rvert^2=8$, $\sum A_fA_f^\top=16I$, tiap ubin bermuka tiga.

## 2. Lema

**Lema 30 (kovarians gauge).** Untuk jangkar apa pun, $H_{A+\nabla\chi}=G\,H_A\,G^\dagger$ dengan $G=\operatorname{diag}e^{i\chi(\text{jangkar})}$.

*Bukti.* Integral garis gradien sama dengan selisih nilai di ujung, jadi tiap unsur $\mathcal D_A[r,c]$ dikalikan $e^{i\chi(r)}e^{-i\chi(c)}$. Koreksi $\delta_k$ hanya fungsi fluks, jadi tak berubah. $\square$ *Status: teorema; dicek buta (P1).*

**Lema 31 (kelengkungan).** $d_{1,A}d_{0,A}\ne0$: unsur matriksnya sebanding $(e^{i\varphi}-1)$ dengan $\varphi$ fluks layang-layang. $H_A$ tetap antikomut dengan $S=(-1)^{\rm derajat}$, dan $H_{A=0}=H$.

*Bukti.* Dua jalur simpul→sisi→muka lewat dua sisi yang bertemu di simpul itu berbeda fase sebesar fluks layang-layang; tanda insidensinya berlawanan. Gradasi derajat tak disentuh fase. $\square$ *Status: teorema.* Inilah yang mengoreksi syarat gugur lama "$d^2=0$ harus bertahan": percampuran sektor di bawah medan adalah asal momen magnet.

## 3. Gerbang kalibrasi (semua lolos)

| gerbang | yang harus dipulihkan | hasil |
|---|---|---|
| G0: $B=0$, $N=6$ | spektrum sel-super = spektrum Bloch terlipat | selisih $2{,}0\times10^{-14}$ |
| G1: kompleks kubik (fermion staggered dengan fase Peierls), $N=240$ | 4 keadaan aras nol; tak ada keadaan di celah; $E_1^2/2B$ dalam 3% dari 1 | 4; 0; $0{,}9967$ |
| G2: pengisian R | sepuluh fluks layang-layang sama, jumlahnya $\mathbf B\cdot A_f$ | simpangan $3{,}5\times10^{-17}$ |

## 4. Hasil

| ramalan | hasil | vonis |
|---|---|---|
| P1 (buta): momen $\operatorname{Tr}(\mathcal D^\dagger\mathcal D)^p$, $p=2,3,4$, sama untuk dua gauge Landau dari medan yang sama | selisih relatif $2{,}2\times10^{-16}$ | lolos |
| P1b (buta): momen sama untuk $\mathbf B\parallel z$ dan $\mathbf B\parallel y$ | $2{,}2\times10^{-16}$ | lolos |
| P2: $A$ konstan hanya menggeser momentum | cocok pada $\theta_i-\mathbf A\cdot\mathbf e_i$, selisih $1{,}1\times10^{-14}$ | lolos |
| P3 (buta): $N=240$: $E_n^2/2nB$ dalam 3% dari 1, $n=1,2,3$; lebar gugus $<3\%$ | $0{,}9975$; $0{,}9951$; $0{,}9926$; lebar $0{,}09$–$0{,}10\%$ | lolos |
| P3: ekstrapolasi $B\to0$ ($N=120,240,480$) memberi $1\pm0{,}005$ | $1{,}0000036$ | lolos |
| P3: aras datar terhadap $(k_1,k_2)$, beda $<10^{-3}$ | $5{,}5\times10^{-13}$ | lolos |
| P4 (buta): cacah aras nol $=4m$ untuk $(N,m)=(240,1),(480,1),(240,2)$; celah bersih | 4; 4; 8; nol keadaan di celah | lolos |
| P4 (buta): di $k_z=0{,}02$, $\lvert E\rvert=k_z$ dalam 5% | $\lvert E\rvert/k_z=0{,}9996$ (keempatnya) | lolos |
| P5 (buta): pengisian Bc dan V: cacah aras nol sama; selisih $E_1^2/2B$ kecil dan mengecil bersama $B$ | Bc: 4; selisih $2{,}7\times10^{-6}$ dan $6{,}7\times10^{-7}$. V: 4; selisih $1{,}4\times10^{-3}$ dan $7{,}2\times10^{-4}$, rasio $1{,}96$ | lolos |

Momen pada P1 memang bergantung pada medan (beda relatif $8{,}9\times10^{-6}$ dari nilai $B=0$), jadi ujinya tidak kosong.

**Vonis menurut aturan beku: TEGAK.** K-b adalah kopling minimal yang kovarian gauge, dan di energi rendah memberi empat medan Weyl bermuatan satuan sama.

**Proposisi 32 (numerik internal).** Di medan lemah, aras Landau materi jalur $K_4$ mengikuti
$$E_n^2=2nB\,\big[1-\gamma\,nB+O(B^2)\big],\qquad\gamma\approx0{,}188,$$
dalam satuan $c=1$, muatan 1, $\ell=1/\sqrt2$. Untuk kompleks kubik $\gamma=0{,}125$. Nilai $\gamma$ pada $K_4$ menuju $\approx0{,}1875$ ($0{,}18795$; $0{,}18772$; $0{,}18762$ untuk $N=120,240,480$); kedekatannya dengan $3/16$ **tidak diklaim** karena belum diturunkan.

## 5. Temuan sampingan (tidak dipra-registrasi)

Ambang P5 hanya memeriksa rerata gugus dan cacah aras nol. Lebar gugus dan sisa energi aras nol menunjukkan perbedaan antar-pengisian yang patut dicatat:

| pengisian | lebar relatif gugus $n=1$ ($N=120$; $240$) | energi maksimum aras nol ($N=120$; $240$) |
|---|---|---|
| R (fluks rata) | $1{,}8\times10^{-3}$; $8{,}7\times10^{-4}$ | $5{,}2\times10^{-6}$; $1{,}3\times10^{-6}$ |
| Bc (barisentrik) | $4{,}1\times10^{-5}$; $1{,}0\times10^{-5}$ | $2{,}5\times10^{-7}$; $8{,}8\times10^{-8}$ |
| V (jangkar simpul) | $0{,}20$; $0{,}14$ | $1{,}2\times10^{-2}$; $5{,}9\times10^{-3}$ |

Bacaan:

1. **Pengisian tak simetris (V) membelah aras secara linear dalam $B$.** Lebar gugus dalam energi $\approx0{,}88\,B$ di kedua ukuran, dan aras nol melebar sampai $\approx0{,}45\,B$. Pergeseran energi yang linear dalam medan adalah tanda suku Pauli tambahan, yaitu momen magnet anomali berorde $e\ell$. Ia lenyap relatif terhadap $\sqrt{2B}$ saat $B\to0$, tetapi hanya sebagai $\ell\sqrt B$.
2. **Pengisian simetris (R, Bc) tidak punya suku itu.** Sisanya berorde $B^2$.
3. **Bc lebih bersih daripada R** (lebar gugus sekitar 80 kali lebih kecil). Bc adalah pengisian yang membaca geometri dari realisasi standar, sejalan dengan Prinsip Satu Metrik. Tetapi Bc seperti diimplementasikan memerlukan medan di dalam sel; untuk medan gauge yang hanya diberikan di sisi, R terdefinisi dan Bc belum.

*Status: pengamatan sesudah hasil; naik menjadi konjektur yang harus diuji (utang U-Pengisian-Kanonik di §8).* *[17 Des 2026 16:55 WITA: diuji di Uji Bocor Kiralitas. Penjelasannya: R dan V melanggar paritas umum $\mathcal P$ (Lema 33), sedangkan Bc menghormatinya.]*

## 6. Pembahasan

1. **Materi jalur $K_4$ kini punya muatan.** Dengan K-b, dua medan Dirac tak bermassa dari Uji Isi-IR menanggapi medan magnet persis seperti fermion relativistik bermuatan satuan dengan $g=2$: aras nol ada dan terisi empat keadaan per kuantum fluks.
2. **Semua komponen bermuatan sama.** Cacah $4m$ di setiap aras berarti keempat medan Weyl berbagi satu muatan. Tak ada komponen netral, dan tak ada muatan pecahan.
3. **Tidak khas $K_4$.** Gerbang kubik memberi struktur yang sama (dengan $\gamma=\tfrac18$). Yang khas $K_4$ hanya koefisien koreksi kisi.
4. **Kritik.** Uji ini membuktikan bahwa kopling yang baku dapat dipasang pada kompleks $[10^3]$ dan bekerja; ia tidak menurunkan kopling itu dari PSI. Alasan dari dalam PSI (fase kompak yang dibolehkan PSI V, telaah K-c) masih inferensi.
5. **Jalan keluar.** Langkah yang membuat ini menjadi fisika, bukan sekadar konsistensi: foton dinamis yang bereaksi balik pada materi. Baru di situ besar muatan, polarisasi vakum, dan perbandingan dengan $\alpha$ punya arti.

## 7. Batas

- Medan latar klasik seragam; medan tak seragam dan medan gauge diskret murni (hanya di sisi) belum diuji.
- Foton belum dinamis; $\alpha$ bebas.
- Kopling tak kiral: gaya lemah tidak terjangkau (Lema 27).
- Bersyarat pada V1 dan cakupan (a).
- Tanda muatan adalah konvensi (P2 menetapkan tanda minus pada geser momentum).

## 8. Jahitan (selesai 17 Des 2026 16:55 WITA, atas persetujuan Pak Syams; semula usulan)

- **Neraca:** entri kelas A, "kopling K-b: kovarian gauge; aras Landau relativistik, empat Weyl bermuatan satuan sama" (teorema konstruksi + numerik internal; tidak khas $K_4$).
- **Register:** baris Lema 30–31 dan Proposisi 32; baris B33 diberi catatan: materi tak lagi "tanpa aturan kopling", tetapi tetap tak kiral dan tak bermassa.
- **Daftar Utang:** U-Kopling-Materi-Foton menjadi sebagian lunas (aturan ada dan lolos; penurunan dari PSI belum). Utang baru: U-Foton-Dinamis (reaksi balik, $\alpha$) dan U-Pengisian-Kanonik (aturan pengisian dari data sisi saja; uji momen anomali).
- **Makalah:** §4.47.

## Rujukan yang dipakai

- `Telaah_Unifisika_KoplingMateriFoton_2026-12-17.md` beserta butir atlas Unifisika yang dirujuknya (sebagian berstatus belum diverifikasi; lihat tabel di telaah).
- S. Catterall, bahan seminar INT (April 2023): Dirac–Kähler diskret pada kisi teratur = aksi staggered (cuplikan diperiksa lewat penelusuran web).
- Aras Landau fermion Weyl ($E_n^2=2nB+k_z^2$, aras nol kiral) dan fase Peierls: pengetahuan baku; dikalibrasi lewat gerbang G1.
- Dokumen Project: `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md`, `PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md`.

Berkas hitung (lingkungan cloud): `results/KoplingKb_hasil.json`, `results/prereg/prereg_KoplingKb_K4.json`, geometri `.cache/geom_k4.pkl`.
