# Uji L1–L3: foton-siklus tanpa birefringen, D13 di basis SME, dan model Kitaev pada kristal $K_4$

*17 Desember 2026. Naskah hasil uji. Pra-registrasi `prereg_L1_fotonSiklus_2026-12-17`, sha256 `104d9bea4a3c1d56e389369f4add256436beb8acc4862ae7183cd76fd80c4507`, dibekukan 2026-12-16T23:27:45Z (UTC), sebelum spektrum operator foton dihitung. Salinan byte-identik: `claude/prereg_L1_fotonSiklus_2026-12-17.json` (versi Project = hash yang sama). Lanjutan dari `Telaah_ReverseEngineering_Unifisika_Putaran2_2026-12-17.md` (lintasan L1–L5, Lema 7–11). Belum dijahit ke neraca, register, atau Daftar Utang; usulan entri di §6.*

## Abstrak

Lintasan L1 menanyakan apakah sektor siklus kristal $K_4$, dengan dekagon PSI V sebagai 2-sel, memberi foton, dan apakah kiralitas kristal membuatnya birefringen. Sebelum dihitung, satu argumen dualitas dirumuskan dan dibekukan: ubin srs dual-diri dengan tangan terbalik, dualitas listrik–magnet mempertahankan helisitas, cermin membaliknya, sehingga kedua helisitas harus berfrekuensi sama. **Ramalan itu lolos.** Semua gerbang kalibrasi lolos; selisih relatif dua cabang transversal paling besar $3{,}8\times10^{-14}$ di dekat Γ dan $6{,}4\times10^{-16}$ di 500 titik acak zona Brillouin (ambang $10^{-9}$). Kompleks dual yang dibangun kombinatorik bertangan terbalik: bilangan Chern trio di Γ $(2,0,-2)$ untuk $X$ dan $(-2,0,2)$ untuk $X^*$. Akibatnya foton-siklus bebas tidak punya kanal birefringen orde berapa pun, termasuk aktivitas optik yang diizinkan kiralitas. L2 menunjukkan bahwa hukum sudut D13 berbobot 16% di harmonik $j=4$, sehingga tidak mungkin berasal dari medan gauge pada orde pertama. L3 (literatur) menutup keluarga interaksi tipe Kitaev: hasilnya logam Majorana dengan dua permukaan Fermi, dan himpunan nol $\det A(\mathbf q)$ kristal juga terdiri atas dua permukaan tertutup.

## 1. Objek dan cara

**Kompleks.** Kristal $K_4$ dengan konvensi Uji J1 §1. Muka = enam kelas translasi siklus-10 (Lema 8 telaah 17 Des); ubin = empat kelas $[10^3]$ (Lema 9). Cacah per sel $V:E:F:C=4:6:6:4$.

**Operator.** $d_0(\mathbf q)$ (simpul→sisi) dan $d_1(\mathbf q)$ (sisi→muka) Bloch. Foton-siklus: $H(\mathbf q)=d_1^\dagger d_1$ dengan bobot satuan. Semua sisi setara dan semua muka setara di bawah simetri, jadi bobot hanya menetapkan satuan laju. Frekuensi = nilai singular tak-nol $d_1(\mathbf q)$; nilai singular dipakai alih-alih nilai eigen $H$ supaya presisi relatif tidak hilang di dekat Γ.

**Kompleks dual $X^*$.** Simpul = ubin, sisi = muka, dibangun dari insidensi ubin–muka dengan basis kisi yang sama dengan $X$. Sisi dual (tiap muka menyambung dua ubin): $(1,2,\mathbf 0)$, $(2,3,e_1)$, $(0,3,e_2-e_3)$, $(0,2,\mathbf 0)$, $(0,1,-e_3)$, $(1,3,\mathbf 0)$.

**Komputasi.** NumPy, SciPy, NetworkX di kernel Claude Science; nomor run di §7.

## 2. Pernyataan yang dibekukan

**Lema 13 (diajukan sebagai hipotesis H-L1-dual; status bukti di §5).** *[Nomor diganti 17 Des 2026 dari "Lema 12" karena bertabrakan dengan Lema 12 (girth nilpoten) di `Telaah_Menyeluruh_Teori_Idris_2026-12-17.md`.]* Pada kompleks $[10^3]$ kristal $K_4$ dengan bobot seragam, kedua cabang foton-siklus berimpit: $\omega_+(\mathbf q)=\omega_-(\mathbf q)$.

*Argumen.* (i) Dualitas $E^*=B$, $B^*=-E$ memetakan solusi Maxwell diskret pada $X$ (E di sisi, B di muka) ke solusi pada $X^*$, karena $d_1^{X^*}=d_1^{T}$; frekuensi dan momentum Bloch tetap. Medan kontinu $E^*$ sebanding dengan $B$ (matriks penghubungnya komut dengan grup titik O, jadi skalar), sehingga helisitas tetap. (ii) $X^*$ adalah cermin $X$, dan cermin membalik helisitas serta momentum. (iii) $d_1$ riil, jadi $\omega_h(-\mathbf q)=\omega_h(\mathbf q)$. Gabungannya $\omega_h=\omega_{-h}$.

**Titik gugur.** U1 gugur bila selisih relatif $>10^{-6}$ di mana pun. U3 gugur bila $X^*$ bertangan sama dengan $X$; maka premis (ii) runtuh.

## 3. Hasil

### Gerbang kalibrasi (semua lolos)

| gerbang | isi | hasil | vonis |
|---|---|---|---|
| G0a | estimator $g$ pada matriks sintetis $q^2P_T+g_0q^2(i\epsilon\cdot\mathbf q)$, pulihkan $g_0/2$ | $g_0=10^{-3},10^{-2},10^{-1}$ → $4{,}9999999996\times10^{-4}$, $4{,}99999996\times10^{-3}$, $4{,}9999996\times10^{-2}$; $g_0=0$ → $0$ | lolos |
| G0b | kompleks kubik sederhana: 2 cabang, tanpa selisih | 2 nilai singular tak-nol; selisih maks $9{,}6\times10^{-16}$ | lolos |
| G0c | kode Chern (Fukui, bola $\lvert\mathbf q\rvert=0{,}05$) | Weyl $(-1,1)$; spin-1 $(-2,0,2)$ | lolos |
| G1 | objek: rank $d_1=2$, $\omega\propto\lvert\mathbf q\rvert^p$ | rank 2 di 100 $\mathbf q$; $p=0{,}999998$ | lolos (tidak buta untuk cacah) |

### U1: degenerasi kedua helisitas — **LOLOS**

| sampel | selisih relatif maksimum |
|---|---|
| 200 arah × $\lvert\mathbf q\rvert\in\{10^{-3},\dots,0{,}3\}$ | $3{,}8\times10^{-14}$ |
| 500 $\mathbf q$ acak di zona Brillouin | $6{,}4\times10^{-16}$ (median $1{,}4\times10^{-16}$) |

Ramalan $<10^{-9}$. Degenerasinya bukan hanya di energi rendah tetapi di seluruh zona yang disampel. U2 (isotropi $g$) tidak berlaku karena U1 lolos.

### U3: kompleks dual adalah cermin — **LOLOS**

| klausa | $X$ | $X^*$ |
|---|---|---|
| derajat, simpul per sel | 3, 4 | 3, 4 |
| girth (torus $n=4$, 256 simpul) | 10 | 10 |
| spektrum ketetanggaan di Γ | $(-1,-1,-1,3)$ | sama (selisih 0) |
| Chern trio $\lambda=-1$ di Γ | $(2,0,-2)$ | $(-2,0,2)$ |

Tanda Chern untuk $X$ berlawanan dengan yang tercatat di Uji J1; itu konvensi urutan pita atau orientasi bola. Yang diuji hanya tanda relatif $X$ terhadap $X^*$ pada konvensi yang sama. Hasil ini mengonfirmasi secara kombinatorik pernyataan literatur bahwa dual srs adalah srs bertangan berlawanan.

### L2: D13 di basis SME (analitik, numerik internal)

Uraian $S_2(\hat n)=\sum_{i<j}n_i^2n_j^2$ ke harmonik sferis (kuadratur Gauss, $j\le8$): bobot kuadrat **84% di $j=0$ dan 16% di $j=4$**, tidak ada $j$ lain; rerata $1/5$. Bersyarat pada klasifikasi Kostelecký–Mewes, birefringen orde pertama ($d=5$) medan gauge hanya memuat $j\le d-2=3$. Komponen $j=4$ milik D13 karena itu **tidak dapat berasal dari medan gauge** pada orde pertama. Argumen langsungnya untuk kisi: invariansi gauge memaksa bagian antisimetris kernel kuadratik sejajar $\mathbf q$, sehingga koefisien birefringen linear adalah polinom kuadrat dalam $\hat n$ ($j\le2$), dan di bawah grup titik O hanya $j=0$ yang tersisa.

### L3: model Kitaev pada kristal $K_4$ (literatur + penjajakan, tidak buta)

**[literatur, dibaca lewat ar5iv, sebagian]** Hermanns dan Trebst (2014) menyebut kisi hiperoktagon kubik berpusat-badan tanpa simetri inversi, grup ruang $I4_132$, empat situs per sel, dan simpal elementer sepanjang sepuluh, yaitu kristal $K_4$. Mereka membatasi diri pada sektor bebas-fluks, yang dibenarkan dengan cek energi karena teorema Lieb tidak berlaku di 3D. Hamiltonian Majorananya empat pita; dekat titik isotrop, moda nol membentuk dua permukaan tertutup yang tak berpotongan, dan perlindungannya berasal dari simetri kisi.

**[hitung, penjajakan]** Himpunan nol $\det A(\mathbf q)$ kristal $K_4$ (grid $96^3$, syarat batas periodik) juga terdiri atas **dua permukaan tertutup**, masing-masing melingkupi Γ dan H $=(\pi,\pi,\pi)$, yang tidak dihubungkan vektor kisi balik. Strukturnya cocok dengan permukaan Fermi Majorana, mendukung penilaian telaah pagi bahwa spektrum bebas-fluks setara-gauge dengan pita $A(\mathbf q)$ lewat bipartisi (Lema 7). Pusatnya belum dicocokkan dengan $\pi(1,1,\pm1)$ makalah karena konvensi koordinatnya berbeda. Bila padanan itu tegak, permukaan Fermi Majorana adalah kontur $\theta=\pi/2$ jalan Grover ($\cos\theta=\lambda/3=0$).

## 4. Pembahasan

1. **Foton-siklus menjadi calon pembawa yang lolos dari kanal paling ketat.** D13 (foton = simpul spin-1) menuntut $\ell\le2{,}5\times10^{-15}\ell_P$ pada arah terburuk. Foton-siklus bebas tidak punya birefringen sama sekali, jadi batas polarisasi GRB dan batas $k^{(5)}_{(V)00}$ tidak mengikatnya. Untuk pertama kalinya program punya calon foton yang tidak bentrok dengan data polarisasi pada $\ell\sim\ell_P$.
2. **Kiralitas tidak dibayar di sektor foton.** Telaah pagi mencatat ketegangan: kiralitas Prop. 2 mengizinkan aktivitas optik isotrop. Jawabannya bukan penyetelan, melainkan simetri: dualitas menukar kristal dengan cerminnya, sehingga kiralitas $X$ dan kiralitas $X^*$ saling meniadakan untuk foton. Kiralitas tetap hidup di sektor jalan (Chern $\pm2$ di Γ).
3. **Tabel identifikasi (Arah 1 butir 3) bertambah satu baris yang kuat.** Pembawa foton yang wajar kini moda siklus, bukan simpul spin-1. D13 kehilangan dukungan dari dua arah: data (sudah tercatat) dan struktur (L2: $j=4$ bukan medan gauge).
4. **L3 menutup satu keluarga dari literatur.** Interaksi tipe Kitaev, yang paling alami di graf trivalen dengan pewarnaan-3 sisi kanonik, memberi logam Majorana, bukan materi relativistik.

## 5. Batas dan status bukti

- *[Pembaruan 17 Des 2026: Lema 13 kini teorema lewat identitas $\mathrm{tr}(H)^2=4e_2(H)$, Lema 14 di `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md`. Kalimat di bawah dipertahankan sebagai jejak.]* ~~**Lema 13 berstatus numerik internal, ditopang argumen yang belum lengkap.**~~ Argumennya memakai pelabelan helisitas yang hanya terdefinisi di dekat Γ, sedangkan degenerasi teramati di seluruh zona. Itu tanda ada simetri eksak $\Theta$ (gabungan dualitas, isomorfisme cermin $X^*\to X$, dan balik-waktu) yang komut dengan $H(\mathbf q)$ di setiap $\mathbf q$. Konstruksi $\Theta$ sebagai matriks eksplisit adalah langkah bukti berikutnya.
- **Hanya kompleks bebas dengan bobot seragam.** Interaksi, dinamika waktu-diskret, atau dekorasi yang membedakan $X$ dari $X^*$ dapat merusak degenerasi.
- **Belum ada aturan dinamika uniter untuk sektor siklus.** PSI VI′ hanya mengatur jalan di busur. Laju foton $\omega/q$ (3,004 dalam koordinat basis kisi dengan bobot satuan) belum bermakna fisis dan belum dibandingkan dengan kerucut skalar $v=1/\sqrt6$.
- **Arah sampel U1 diambil dalam koordinat basis kisi, bukan Kartesius.** Itu tidak memengaruhi U1 (degenerasi diuji titik demi titik), tetapi akan penting untuk uji anisotropi.
- **Proposisi L2 bersandar pada batas $j\le d-2$** yang dibaca dari cuplikan Kostelecký–Mewes; argumen kisi langsung di §3 memberi kesimpulan yang sama.
- **L3:** makalah Hermanns–Trebst terbaca sekitar dua pertiga; bagian pemecahan balik-waktu tidak terbaca. Pencocokan himpunan nol $\det A$ dengan permukaan Fermi bersifat struktural (dua permukaan tertutup), belum koordinat demi koordinat, dan tidak dipra-registrasi.

## 6. Usulan entri (belum dijahit; keputusan Pak Syams)

| kode usulan | isi | status |
|---|---|---|
| A-baru | Foton-siklus bebas pada kompleks $[10^3]$ kristal $K_4$: dua cabang berimpit, tanpa birefringen (U1, prereg `104d9bea`) | lolos (numerik internal) |
| A-baru | Kompleks dual = cermin (U3) | lolos (kombinatorik + numerik) |
| C-baru | Foton = moda siklus kompleks $[10^3]$ (pengganti H-LIV-a) | aktif, harus diuji lebih keras (aturan 7) |
| D13 | Komponen $j=4$ (16%) tak mungkin dari medan gauge; identifikasi simpul spin-1 bertentangan dengan foton-gauge | usul: turun ke "bertentangan struktural", penanda tersalip sebagian; pencabutan diputuskan Pak Syams |
| B-baru | Interaksi tipe Kitaev pada kristal $K_4$ → logam Majorana (literatur) | gugur keluarga (bukan uji program) |
| catatan | Sel U3 awal belum menghitung girth $X^*$; dihitung di run terpisah sebelum vonis ditulis | klausa dipenuhi |

## Uji berikut yang diusulkan (aturan 7)

1. **Anisotropi waktu tempuh orde $q^2$** foton-siklus, diukur dalam koordinat Kartesius dari realisasi standar. Ramalan yang dapat dibekukan: pola harmonik kubik $j=4$ murni, karena $j=0$ menyerap laju rata-rata. *[Dikerjakan 17 Des: `PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md`, prereg `125caa6a`.]*
2. **Konstruksi eksplisit $\Theta$** dan bukti Lema 13 untuk seluruh zona.
3. **Ketahanan:** dinamika waktu-diskret pada sektor siklus (koin pada sisi atau muka) yang sah menurut PSI VI′. Taruhannya: degenerasi bertahan bila dan hanya bila dinamika itu menghormati dualitas.
4. **L3 tuntas:** baca sisa makalah dan cocokkan pusat permukaan secara koordinat.

## 7. Rujukan dan rekaman

- Pra-registrasi: `run_82y0a51n0nfvnx1hzzhq6rmd6g` (sha256 `104d9bea…c4507`).
- Bangun kompleks dan dual: `run_9bj5vaex8s2jw9tq3z01p52rke`.
- Gerbang, U1, U3: `run_gz50qja30pgvqzhcrm67vsmn07` (hasil `L1_hasil.json`); girth $X^*$: `run_791w7kz20e2qchef4gp2wa4mwm`.
- L2: `run_38a1ec5njxmgmnrefyhsw9ccbq`. L3 penjajakan: `run_337jre9w0n367rxq15ngezbym9`.
- Fakta kombinatorik sebelumnya: `run_wxreqpa2j4m3m25cn4apg9gt1e`, `run_6ay796b7wcq0zb1q06fvxj3qh5`.
- `claude/Telaah_ReverseEngineering_Unifisika_Putaran2_2026-12-17.md`; `claude/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md`; `From Claude Science/Files/PSI-SIG_LIV_K4_Ramalan.md`.
- M. Hermanns, S. Trebst, Phys. Rev. B 89, 235102 (2014), arXiv:1401.7678 (dibaca sebagian lewat ar5iv).
- V. A. Kostelecký, M. Mewes, arXiv:0809.2846; Phys. Rev. D 80, 015020 (2009), arXiv:0905.0031 (cuplikan).
- T. Fukui, Y. Hatsugai, H. Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005) (metode Chern; dikalibrasi G0c).
- arXiv:2506.15252 (dual srs bertangan berlawanan; dikonfirmasi U3).
