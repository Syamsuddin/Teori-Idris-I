# Uji Bocor Kiralitas: paritas umum melindungi foton, dan data memilih cara pengisian

*17 Desember 2026. Pra-registrasi `prereg_BocorKiralitas_K4_2026-12-17.json`, sha256 `5ee4ecd428f51455d5a5e35e570a71cdc816293a038f79de1f76ef8465d770c5`, dibekukan 08:22 UTC sebelum hitungan tanggapan. Adendum 1 (`77696904…`, 08:27 UTC, sebelum ada tanggapan K4) dan adendum 2 (`15e15f0d…`, 08:39 UTC, uji ulang tidak buta). Induk: `PSI-SIG_UjiKoplingKb_K4_2026-12-17.md`. Persetujuan Pak Syams: "Ya bekukan" (14:16 dan 16:20 WITA). ~~Belum dijahit ke dokumen master.~~ [Dijahit 17 Des 2026 16:55 WITA: neraca v42 (A35, B34; catatan C11, D16), register, Daftar Utang konsolidasi ke-25, makalah §4.48, papan skor v42.]*

## Abstrak

Kristal $K_4$ kiral (Proposisi 2). Uji ini menanyakan apakah kiralitas itu bocor ke foton lewat materi bermuatan (kopling K-b), yaitu apakah polarisasi vakum laut Dirac punya bagian ganjil-paritas yang membuat cahaya putar-kiri dan putar-kanan berlaju beda pada orde pertama $E/E_P$. Pengamatan polarisasi semburan sinar gamma membatasi efek semacam itu sampai $\lvert\xi\rvert<2{,}4\times10^{-15}$, jadi uji ini punya daya gugur.

Tiga hasil.

1. **Lema 33 (paritas umum).** Kompleks sel $K_4$ punya simetri tak-wajar yang tersembunyi: bintang Hodge (simpul↔ubin, sisi↔muka) digabung inversi. Di bawah pengisian barisentrik (Bc) simetri itu bertahan saat medan dipasang, sehingga bagian ganjil-paritas polarisasi vakum **nol identik**. Uji jatuh buta: $\lvert h\rvert\le2{,}1\times10^{-15}$ pada 84 nilai.
2. **Pengisian "fluks rata" (R) bocor.** R tidak menghormati simetri itu dan memberi $\beta_{\rm os}\approx2{,}2\times10^{-4}$ ke semua arah. Dengan $\alpha$ alam dan $\ell\approx\ell_P$ (C12) ini berarti $\xi\approx1{,}0$–$1{,}1\times10^{-5}$, sekitar 9,6 orde di atas batas data.
3. **Muatan berjalan seperti dua medan Dirac.** Kemiringan logaritmik polarisasi vakum pada $K_4$ cocok dengan nilai baku $-N_D/6\pi^2$, $N_D=2$, dalam 1–2%.

**Vonis menurut aturan beku.** Bc: TERLINDUNG. R: satu kriteria (P0) terpicu pada arah ⟨100⟩, sehingga menurut huruf aturan R masuk AMBIGU; uji ulang yang dibekukan sesudah melihat hasil (tidak buta) menguraikannya, dan R dibaca BOCOR. Akibatnya: R gugur sebagai aturan kopling elektromagnetik bila C12 dipegang, dan Bc menjadi pengisian yang dipilih simetri dan data.

Batas: satu putaran, foton latar, bersyarat pada V1 cakupan (a), $\alpha$ dari alam, $\ell$ dari C12, dan kelanjutan ke frekuensi nyata hanya taksiran.

## 1. Objek dan ukuran

- $H[A]=\begin{pmatrix}0&\mathcal D_A^\dagger\\ \mathcal D_A&0\end{pmatrix}$ pada 20 orbital per sel, bobot PSI VI′-M $(2,\tfrac14,2)$, kopling K-b (fase garis lurus antar-jangkar).
- Medan uji $A(\mathbf x)=\mathbf a\,e^{i\mathbf q\cdot\mathbf x}+{\rm c.c.}$ Tanggapan energi orde dua per volume $E_2=\mathbf a^\dagger\Pi(\mathbf q,i\omega)\mathbf a$, $\Pi$ = suku kontak + gelembung, laut Dirac terisi setengah, frekuensi Euklides.
- Girotropi: $G=\epsilon_{ijk}q_k\Pi_{ij}/(2i\lvert q\rvert^2)$; besaran tak berdimensi $h=G/(\ell\lvert q\rvert^2)$ pada $x=(\omega/\lvert q\rvert)^2\in\{0;0{,}25;1;4\}$; $\beta=h(x{=}0)$; $\alpha_E=[h(0{,}25)-h(0)]/0{,}25$; taksiran pada-kulit $\beta_{\rm os}=\beta-\alpha_E$.
- Kisi $k$ tergeser $N^3$, $N=64$ (utama) dan $32$ (konvergensi); arah ⟨100⟩, ⟨110⟩, ⟨111⟩, dan satu arah generik $\mathbf q\parallel(1,2,0)$ (adendum 1).
- Pengisian: Bc (barisentrik murni), R (fluks rata, aturan yang lolos uji K-b), V (jangkar simpul).

## 2. Lema

**Lema 33 (paritas umum; teorema).** Misalkan $\iota:\mathbf x\mapsto2\mathbf p_0-\mathbf x$ dengan $\mathbf p_0=(-\tfrac14,\tfrac34,-\tfrac14)$, dan $\pi$ pemetaan sel: simpul↔ubin, sisi↔muka. Maka:

- (i) $\iota$ memetakan jangkar barisentrik ke jangkar barisentrik: simpul ke pusat ubin, titik tengah sisi ke pusat muka (mod kisi);
- (ii) ada tanda $s_a=\pm1$ pada 20 orbital sehingga $\mathcal P\lvert a\rangle=s_a\lvert\pi(a)\rangle$ memenuhi $\mathcal P H\mathcal P^\dagger=H$;
- (iii) untuk pengisian Bc, $\mathcal P\,H_{\rm Bc}[A']\,\mathcal P^\dagger=H_{\rm Bc}[A]$ dengan $A'(\mathbf x)=-A(\iota\mathbf x)$;
- (iv) akibatnya $\Pi(\mathbf q,i\omega)=\Pi(\mathbf q,i\omega)^{\top}$: bagian antisimetris nol identik untuk semua $\mathbf q$ dan $\omega$.

*Bukti.* (i) dan (ii) adalah pernyataan berhingga yang diperiksa langsung: (i) lewat posisi (8 pusat inversi mod kisi; cek sebelum pembekuan), (ii) lewat ke-84 suku $H$ (semua terpetakan, besar sama, tanda konsisten; P5). (ii) bersandar pada dua hal: kompleks dual $X^*$ adalah cermin $X$ (Lema 13), dan bobot dual-diri ($2,\tfrac14,2$ simetris terhadap $p\leftrightarrow3-p$). (iii): fase lompatan citra adalah $\int_{\iota p_b}^{\iota p_a}A\cdot d\mathbf l=\int_{p_b}^{p_a}A'\cdot d\mathbf l$ karena garis lurus dipetakan ke garis lurus dan $d\mathbf l$ berbalik tanda. (iv): untuk gelombang bidang, $A'$ beramplitudo $\mathbf a'=-\mathbf a^*e^{-2i\mathbf q\cdot\mathbf p_0}$ pada $\mathbf q$ yang sama, sehingga $\mathbf a^\dagger\Pi\mathbf a=\mathbf a'^\dagger\Pi\mathbf a'=\mathbf a^\dagger\Pi^{\top}\mathbf a$ untuk semua $\mathbf a$; kegenapan $\Pi$ dalam $\omega$ tampak dari rumus gelembung. $\square$

*Status: teorema (pernyataan berhingga + deduksi); diuji jatuh buta (P1).*

**Catatan.** $\mathcal P$ adalah paritas bagi medan Dirac–Kähler pada kompleks kiral: inversi saja bukan simetri, bintang Hodge saja bukan simetri ruang, tetapi gabungannya simetri eksak. Lema ini sekaligus menjelaskan temuan lama: dua moda foton merosot (Lema 14), trio dan trio-cermin (D2-diskret), dan kiralitas bersih nol (Lema 27).

**Pernyataan 34 (ramalan terarah, bukan teorema).** R mengistimewakan muka $X$ dan V mengistimewakan simpul, sehingga keduanya tak invarian di bawah $\mathcal P$; girotropinya diramalkan tak nol.

**Lema 35 (cermin; teorema).** Di bawah inversi kompleks, $G\to-G$; kompleks yang punya simetri tak-wajar biasa (kubik) memberi $G=0$.

**Lema 36 (konversi; heuristik).** Dengan aksi foton $(1/2e^2)(E^2-B^2)$, $e^2=4\pi\alpha$: $\omega_\pm=\lvert q\rvert\,[1\mp(e^2/2)\,\ell\,\beta_{\rm os}\lvert q\rvert]$, sehingga $\xi=2\pi\alpha\,\beta_{\rm os}\,(\ell/\ell_P)$ dalam konvensi $\omega_\pm=k(1\pm\xi k/M_{\rm Pl})$. *Status: taksiran.* Kelanjutan $\omega_E^2\to-\omega^2$ linear, padahal ambang fermion tak bermassa ada tepat di $\omega=\lvert q\rvert$.

## 3. Gerbang kalibrasi

| gerbang | yang harus dipulihkan | hasil |
|---|---|---|
| G0 | $H$ dari daftar lompatan = $H$ Bloch lama; moda nol; laju IR | selisih 0; 4 moda nol $\mathcal D$; laju $1{,}0000$ ($K_4$ dan kubik) |
| G1 (Ward) | $\lvert\Pi\mathbf q\rvert/(\lvert\Pi\rvert\lvert q\rvert)<10^{-8}$ | kubik $2{,}6\times10^{-14}$; seluruh $K_4$ maks $1{,}1\times10^{-12}$ |
| G2 | kubik (bercermin): $\lvert h\rvert<10^{-10}$ | $1{,}5\times10^{-17}$ |
| G3 | kubik: kemiringan $d\chi/d\ln q=-2/6\pi^2=-0{,}033774$ dalam 10% | $-0{,}033755$ (rasio $0{,}9994$); pada $\omega=\lvert q\rvert$: rasio $0{,}9945$ |
| G4 | $\Pi$ perturbatif = turunan kedua energi eksak sel-super; kontrol kiral terlihat | cocok $4{,}2\times10^{-10}$ dan $3{,}4\times10^{-8}$; **kontrol memberi $h=0$ pada dua arah beku: klausul kepekaan gagal** |
| G4′ (adendum 1) | kontrol puntir pada arah generik; kubik berjangkar acak | $h=2{,}05\times10^{-6}$ (cocok sel-super $1{,}4\times10^{-9}$); $h=-1{,}03\times10^{-5}$ (cocok $3{,}7\times10^{-10}$) |

**Catatan G4 dan adendum 1.** Kontrol kiral yang dibekukan memberi nol pada ⟨111⟩ dan ⟨100⟩. Sesuai aturan beku, uji $K_4$ ditahan dan kontrol diganti lewat adendum bertanggal sebelum ada tanggapan $K_4$ yang dihitung. Diagnosis (hanya kontrol): nolnya akibat simetri arah kontrol itu; pada arah generik ia tak nol. Pelajaran itu dipakai: satu arah generik ditambahkan untuk $K_4$.

## 4. Hasil

| ramalan | hasil | vonis |
|---|---|---|
| P5 (buta): solusi tanda $\mathbb Z_2$ untuk $\mathcal P$ ada | 84 suku terpetakan, 0 beda besar, 0 konflik tanda, 20 orbital | lolos |
| P1 (buta): Bc, $\lvert h\rvert<10^{-8}$ di semua arah, $q$, $x$ | maks $2{,}1\times10^{-15}$ (84 nilai, $N=32$ dan $64$) | lolos |
| P2 (buta, terarah): R, $\lvert\beta_0\rvert\ge10^{-6}$ pada sedikitnya satu arah | $\beta_0=1{,}73$; $1{,}91$; $2{,}12$; $1{,}84\times10^{-4}$ (⟨100⟩, ⟨110⟩, ⟨111⟩, generik) | lolos |
| P0 (buta): $\beta(m{=}2)/\beta(m{=}4)\in[0{,}5;2]$ | ⟨110⟩ $0{,}974$; ⟨111⟩ $0{,}710$; **⟨100⟩ $3{,}282$** | **terpicu pada ⟨100⟩** |
| P4 (buta): kemiringan $\chi$ pada $K_4$ = $-0{,}033774$ dalam 10% | Bc rasio $0{,}990$; R rasio $1{,}020$ | lolos |
| Konvergensi kisi R ($N=32$ lawan $64$, $q$ sama) | beda relatif maks $0{,}43\%$ | lolos |
| K1: kristal terinversi membalik tanda $G$ | $2{,}407\times10^{-5}\to-2{,}407\times10^{-5}$ | lolos |
| K2: $\Pi$(R) perturbatif lawan sel-super eksak | selisih relatif $2{,}0\times10^{-9}$ dan $1{,}2\times10^{-9}$; Bc sel-super $h=1{,}4\times10^{-12}$ (lantai beda hingga) | cocok |
| P3 (deskriptif): V | $\lvert\beta\rvert=1{,}1$–$4{,}6\times10^{-3}$ | tanpa vonis |

**Pengisian R, $N=64$ (satuan $10^{-4}$).**

| arah | $\beta$ pada $m=1..4$ | $\beta_{\rm os}$ pada $m=1..4$ | $\beta_0$ | $\beta_{\rm os,0}$ |
|---|---|---|---|---|
| ⟨100⟩ | 1,749; 1,418; 0,968; 0,432 | 2,253; 2,290; 2,345; 2,408 | 1,730 | 2,253 |
| ⟨110⟩ | 1,907; 1,922; 1,946; 1,973 | 2,243; 2,234; 2,225; 2,214 | 1,906 | 2,240 |
| ⟨111⟩ | 2,070; 2,430; 2,894; 3,423 | 2,213; 2,146; 2,071; 2,031 | 2,120 | 2,173 |
| generik | 1,724; 1,367 | 2,251; 2,276 | 1,842 | 2,243 |

Tanggapan statik $\beta$ bergantung arah dan $q$; taksiran pada-kulit $\beta_{\rm os}$ hampir isotrop dan hampir bebas $q$, $2{,}17$–$2{,}25\times10^{-4}$ di limit $q\to0$.

**P0 dan adendum 2 (tidak buta).** Menurut huruf aturan beku, P0 gagal pada ⟨100⟩ dan R masuk cabang AMBIGU. Bacaan sesudah hasil: pada ⟨100⟩ $\beta$ turun kuat terhadap $q$ di rentang beku, jadi rasio itu mengukur kelengkungan $\beta(q)$, bukan suku $q^0$ yang hendak dideteksi. Ini cacat rancangan kriteria, dicatat. Uji ulang dibekukan sebelum dijalankan (adendum 2), pada $q$ lebih kecil ($N=96$, statik):

| | kriteria | hasil |
|---|---|---|
| (a) | $\beta(m{=}1)/\beta(m{=}2)\in[0{,}67;1{,}5]$ (suku $q^0$ memberi 4) | $1{,}102$ |
| (b) | $\lvert G(m{=}1)\rvert/\lvert G(m{=}2)\rvert<0{,}5$ (suku $q^0$ memberi 1) | $0{,}276$ |
| (c) | $\beta(N{=}96)$ lawan $\beta(N{=}64)$ pada $q$ sama, $\le10\%$ | $6\times10^{-5}$ |

Ketiganya lolos. Ambiguitas P0 terurai dengan label **tidak buta** untuk butir itu.

**Vonis.**

- **Bc: TERLINDUNG** (Lema 33 + uji jatuh buta).
- **R: BOCOR**, dengan catatan bahwa butir P0 baru terurai lewat uji ulang tidak buta.

## 5. Konfrontasi dengan data

Untuk R: $\xi=2\pi\alpha\,\beta_{\rm os}(\ell/\ell_P)=(1{,}00$–$1{,}03)\times10^{-5}$ pada $\ell=\ell_P$, dan $(1{,}11$–$1{,}15)\times10^{-5}$ pada $\ell=1{,}11\,\ell_P$. Batas: $\lvert\xi\rvert<2{,}4\times10^{-15}$. Selisihnya $9{,}6$–$9{,}7$ orde. Dibaca terbalik: agar R selamat, $\ell/\ell_P<2{,}4\times10^{-10}$, bertentangan dengan C12.

Untuk Bc: $\xi=0$ eksak pada orde ini, jadi lolos.

Syarat konfrontasi ini, semuanya di luar postulat PSI:

- muatan K-b adalah muatan listrik biasa, dan $\alpha$ diambil dari alam;
- $\ell\approx\ell_P$ (C12, bersyarat V1 dan V2);
- satu putaran, dengan kelanjutan frekuensi yang hanya taksiran. Margin sembilan orde membuat faktor orde satu tak menentukan; yang dapat menyelamatkan R hanyalah penghapusan eksak di kulit, dan itu tidak terlihat.

## 6. Pembahasan

1. **Yang positif.** Teori ini untuk pertama kali diuji terhadap data yang sanggup menggugurkannya, dan satu varian (Bc) selamat karena simetri eksak, bukan karena penyetelan.
2. **Yang gugur.** Aturan yang saya usulkan dan Pak Syams setujui sebagai aturan utama K-b ("fluks rata") gugur terhadap data, bersyarat pada C12. Temuan sampingan uji K-b (Bc sekitar 80 kali lebih bersih) kini punya penjelasan: R melanggar $\mathcal P$.
3. **Kriteria untuk utang pengisian.** Pengisian yang sah harus komut dengan $\mathcal P$. Ini mempersempit U-Pengisian-Kanonik menjadi syarat simetri yang dapat diperiksa.
4. **Kritik atas harapan saya sendiri.** Saya mengusulkan uji ini sebagai jalan menuju tanda "khas $K_4$". Hasilnya berlawanan: di bawah $\mathcal P$, kiralitas $K_4$ tak terlihat oleh foton pada orde ini. Tanda khas $K_4$ tetap hanya koefisien koreksi kisi.
5. **Akibat untuk gaya lemah.** Pelanggaran paritas tidak dapat datang dari kiralitas kristal selama materi menghuni seluruh kompleks dengan bobot dual-diri dan kopling yang menghormati $\mathcal P$. Jalan yang tersisa harus mematahkan $\mathcal P$ secara tegas: materi pada sub-kompleks, bobot tak dual-diri, atau cacat. Ini mempertajam U-Kiralitas-Cermin.
6. **Yang belum diuji.** Foton dinamis hidup pada sisi saja; apakah aksinya sendiri menghormati $\mathcal P$ (dualitas listrik–magnet kisi) belum diperiksa. Bc juga memerlukan medan di dalam sel, sehingga untuk medan gauge kisi ia memerlukan aturan interpolasi yang komut dengan $\mathcal P$.
7. **Masalah yang tersisa dari uji K-b.** Materi jalur $K_4$ kini bermuatan dan tak bermassa. Bila muatannya muatan listrik biasa, itu bertentangan dengan alam, yang tidak punya partikel bermuatan tak bermassa. Entri D16 (radiasi gelap) dibangun atas anggapan materi itu gelap, jadi perlu ditinjau saat penjahitan.

## 7. Batas

- Satu putaran, foton latar klasik; tak ada reaksi balik.
- Bersyarat pada V1 cakupan (a) dan PSI VI′-M (bobot dual-diri).
- Limit $q\to0$ tanggapan statik R tidak bersih: rumus beku memberi $\beta_0=1{,}73$–$2{,}12\times10^{-4}$, sedangkan data $q$ kecil pada ⟨100⟩ ($N=96$: $1{,}824$; $1{,}655$; $1{,}418\times10^{-4}$) menunjukkan ketergantungan $q$ yang hampir linear, tanda suku tak analitik dari fermion tak bermassa. Vonis tidak bergantung pada rincian ini karena ambang $10^{-6}$ terlampaui dua orde.
- Batas data dikutip dari abstrak; tidak dianalisis ulang.
- Tidak khas $K_4$ dalam satu arti: perlindungan Bc berlaku untuk kompleks mana pun yang dual-diri sampai cermin.

## 8. Jahitan (selesai 17 Des 2026 16:55 WITA, atas persetujuan Pak Syams; semula usulan)

- **Neraca:** entri kelas A, "paritas umum $\mathcal P$; K-b(Bc) tanpa birefringen vakum orde pertama" (teorema + uji buta; dibandingkan dengan data, lolos). Entri kelas B, "pengisian fluks rata sebagai aturan kopling elektromagnetik" (gugur terhadap data, bersyarat C12; butir P0 tidak buta).
- **Register:** baris Lema 33; baris K-b diberi penanda tersalip pada "R aturan utama".
- **Naskah uji K-b:** penanda tersalip pada pernyataan bahwa R adalah pengisian utama, dengan rujukan ke naskah ini.
- **Daftar Utang:** U-Pengisian-Kanonik dipersempit (syarat komut dengan $\mathcal P$); U-Kiralitas-Cermin dipertajam (butir 5); U-Kopling-Materi-Foton syarat gugur 3 dicatat terpicu untuk R; utang baru U-Massa-Materi-Bermuatan (butir 7) dan peninjauan D16.
- **Makalah:** §4.47 (uji K-b) dan §4.48 (naskah ini).

## Rujukan yang dipakai

- F. W. Stecker, *A new limit on Planck scale Lorentz violation from gamma-ray burst polarization*, arXiv:1102.2784: $\lvert\xi\rvert<2{,}4\times10^{-15}$ (abstrak diperiksa 17 Des 2026).
- D. Götz dkk., *GRB 140206A: the most distant polarized gamma-ray burst*, arXiv:1408.4121: konvensi $\omega_\pm=\lvert k\rvert(1\pm\xi k/M_{\rm Pl})$ (cuplikan diperiksa 17 Des 2026).
- Koefisien muatan berjalan QED ($1/6\pi^2$ per medan Dirac) dan ketiadaan arus setimbang sebanding $B$ statik: pengetahuan baku, tidak dibaca ulang; yang pertama dikalibrasi lewat G3, yang kedua diuji lewat P0 dan adendum 2.
- Dokumen Project: `PSI-SIG_UjiKoplingKb_K4_2026-12-17.md`, `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md`, `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md` (Lema 13–14), `PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md`, `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md` (C12).

Berkas hitung (lingkungan cloud): `results/BocorKiralitas_hasil.json`, `results/BocorKiralitas_baris.json`, `results/prereg/` (pra-registrasi dan dua adendum), pustaka `.cache/kiral_lib.py`.
