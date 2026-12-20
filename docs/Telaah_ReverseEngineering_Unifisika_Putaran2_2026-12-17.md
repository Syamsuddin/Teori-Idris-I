# Rekayasa balik dari Unifisika, putaran kedua: arah pengembangan yang produknya teori yang sudah dikenal

*17 Desember 2026. Usulan arah, bukan hasil uji. Tak satu pun ambang dibekukan dan tak satu pun dokumen master diubah; pembekuan, hash, dan penjahitan adalah keputusan Pak Syams (aturan 2 dan 4). Lanjutan dari `Telaah_ReverseEngineering_Unifisika_2026-12-13.md` (jalur J1–J5) dan `Arah_Baru_Teori_Idris_2026-12-15.md` (Arah 1–5). Lintasan di sini diberi kode L1–L5 dan lema dinomori 7–11 supaya tidak bertabrakan.*

## Abstrak

Atlas Unifisika disapu ulang (13 rumpun, 503 teori, 22 masalah terbuka; kandidat penyatuan bertambah dari 88 menjadi 96). Untuk tiap teori target dicari syarat minimalnya, lalu dicocokkan dengan objek yang masih berdiri di tulang punggung program: bibit $K_4$, kristal $K_4$, dan jalan Grover. Hasil utamanya satu pengamatan struktural dan lima lintasan. Pengamatan: PSI V dapat ditulis sebagai pernyataan geometris, yaitu enam siklus-10 per sel kristal adalah angkatan komutator minimal di $K_4$ dan menjadi 2-sel (Lema 8). Dengan 2-sel itu kristal $K_4$ menjadi kompleks sel ruang tiga dimensi dengan cacah $4:6:6:4$ per sel (Lema 9), dan dua pita datar jalan Grover di $\theta=0$ ternyata persis pembawa medan gauge yang belum diberi dinamika (Lema 10). Lintasan: **L1** elektrodinamika kisi dari PSI V; **L2** Perluasan Model Standar (SME) sebagai saringan identifikasi foton, yang menunjukkan hukum $S_2$ milik D13 tidak dapat berasal dari medan gauge dan bahwa kiralitas kristal membuka kanal birefringen isotrop; **L3** model Kitaev pada kisi hiperoktagon, yang ternyata graf yang sama dengan kristal $K_4$ dan sudah dihitung orang: hasilnya logam Majorana, bukan materi relativistik; **L4** cacah gravitasi linear pada sektor datar kedua; **L5** kriteria isi vakum. Satu jalan pintas ditutup: orientasi kanonik dari bipartisi kristal adalah gauge murni (Lema 7). Uji yang paling tajam, koefisien aktivitas optik pada L1, sengaja belum dihitung supaya ramalannya dapat dibekukan dulu.

*[Pembaruan 17 Des 2026, siang: L1–L3 sudah dikerjakan di `PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md` (prereg `104d9bea`). Hasil: cabang B pada L1 tegak, lebih kuat dari yang diduga di sini — kedua helisitas berimpit di seluruh zona Brillouin karena kompleks dual-diri bertangan terbalik; tegangan "kiralitas vs $g=0$" pada L2 terjawab oleh simetri dualitas.]*

## 1. Bahan dan cara

**Definisi jalur balik** sama dengan telaah 13 Des: pasangan (teori target $T$, utang $U$) bernilai bila memberi titik gugur baru, uji yang lebih murah, atau kontradiksi yang memaksa pilihan. Jalur yang hanya menambah cakupan ditolak.

**Yang dibaca ulang utuh:** telaah 13 Des, arah baru 15 Des, analisis jalur 15 Des, naskah Uji J1, `PSI-SIG_LIV_K4_Ramalan.md` (D13). **Lewat pencarian Project:** makalah v82 §4.36 dan §4.39, neraca v38 baris A10 dan D13, Daftar Utang k21 U9 dan U11.

**Alat:** server MCP Unifisika (`list_branches`, `list_open_problems`, `search_theories`, `fetch`, `get_theory`, `get_relations`), diakses 17 Des 2026. Dua sel hitung di kernel Claude Science (§7).

**Catatan mutu atlas.** Dari sekitar 40 entri yang dibuka, hanya `wolfram-model` dan `quantum-graphity` (selain entri yang sudah dipakai 13 Des) yang punya isi masalah, gagasan, postulat, dan celah. Sisanya rintisan satu kalimat bersumber Wikipedia dengan semua bidang lain kosong. Karena itu Unifisika di sini berfungsi sebagai **indeks target**; syarat minimal tiap target diambil dari literatur dan ditandai. Lima target yang ternyata penting **belum ada** di atlas: model Kitaev, kalkulus Regge, teori gauge kisi, kode torik, dan jaring-dawai (string-net).

Tanda sumber: **[hitung]** dihitung di telaah ini, **[dokumen]** tersurat di dokumen Project, **[literatur]** dari sumber luar (lihat batas di §6), **[penilaian]** tafsiran penelaah.

## 2. Fakta struktural yang menopang lintasan

Semua hitungan di bawah adalah fakta kombinatorik kristal, bukan uji pra-registrasi. Konvensi kristal mengikuti Uji J1 §1.

**Lema 7 (teorema; bipartisi).** Penutup abelian maksimal graf terhubung mana pun bipartit.
*Bukti.* Jalan tertutup di penutup terproyeksi ke jalan tertutup yang kelas homologinya nol. Pada graf, kelas homologi sebuah jalan adalah rantai-1-nya sendiri, jadi tiap sisi dilalui sama banyak ke dua arah dan panjangnya genap. $\square$
*Cek* **[hitung]**: pewarnaan $\sigma_v+t_1+t_2+t_3 \bmod 2$ konsisten di keenam jenis sisi; spektrum $A(\mathbf q+(\pi,\pi,\pi))=-$ spektrum $A(\mathbf q)$ sampai $1{,}3\times10^{-15}$.

**Akibat (hasil negatif; menutup satu jalan pintas).** Bipartisi memberi orientasi kanonik A→B sampai satu tanda, jadi tampak seperti calon $K_{\rm skew}$ yang lahir dari graf. Ternyata tidak: dengan $G=P_A+iP_B$ berlaku $G^\dagger AG=iK_{AB}$, sehingga $iK_{AB}$ setara-gauge dengan $A$, dan $L_{\rm sym}+igK_{AB}$ setara dengan operator riil $I-\rho A$, $\rho=\sqrt{1/9+g^2}$. Tidak ada pemecahan balik-waktu. **[hitung]** pada torus $n=4$ ($N=256$): selisih spektrum $8{,}9\times10^{-15}$ dan $3{,}7\times10^{-15}$. Ini sejalan dengan obstruksi-ekuivarians dan menajamkannya untuk kristal.

**Lema 8 (teorema dan numerik; PSI V sebagai 2-sel).** Misalkan $a,b,c$ tiga lup segitiga $K_4$ lewat simpul 0 (basis bebas $\pi_1(K_4)=F_3$). Komutator $[a,b]$, $[b,c]$, $[c,a]$ tereduksi menjadi jalan tertutup tak-mundur panjang 10 yang melewati lima sisi $K_4$, masing-masing sekali tiap arah, dan menghindari satu sisi. Kompleks-2 hasil menempelkan 2-sel sepanjang ketiganya punya $\pi_1\cong\mathbb Z^3$, dan kerangka-1 penutup universalnya adalah kristal $K_4$.
*Bukti.* Penutup normal $\langle\!\langle[a,b],[b,c],[c,a]\rangle\!\rangle$ adalah $[F_3,F_3]$ karena kuosiennya abelian bebas berpangkat 3. Contoh reduksi: $[a,b]=01\,12\,23\,30\,02\,21\,10\,03\,32\,20$, menghindari sisi 13. $\square$
*Cek* **[hitung]**: girth 10; 15 siklus-10 lewat tiap simpul (cocok dengan Sunada); 6 kelas translasi per sel primitif; tiap kelas menghindari tepat satu sisi $K_4$, dan keenam sisi terwakili; tiap sisi kristal ada di 10 dekagon.

*Makna* **[penilaian]**: "memori urutan tidak tumbuh" setara dengan "lup komutator dapat diisi". Ini **bukan penurunan PSI V**, hanya bentuk geometrisnya. Nilainya: 2-sel yang dibutuhkan teori gauge kisi tidak perlu postulat baru, karena sudah termuat di PSI V. Ini juga melengkapi Lema 2 telaah 13 Des: siklus girth adalah komutator terpendek.

**Lema 9 (numerik internal; kompleks sel).** Dengan keenam kelas dekagon sebagai muka, kristal $K_4$ menjadi kompleks sel dengan cacah per sel primitif $V:E:F:C=4:6:6:4$, karakteristik Euler 0. Ubinnya dibatasi tiga dekagon; tiap muka dimiliki dua ubin. Pada 50 vektor Bloch acak: $\max|d_1d_0|=7\times10^{-16}$, $\mathrm{rank}\,d_0=4$, $\mathrm{rank}\,d_1=2$. Jadi barisan eksak di tingkat sisi dan ada **tepat dua moda transversal** per $\mathbf q$, tanpa cabang tambahan. Di Γ, $d_1=0$.
**[literatur]** Ini ubin alami jaring srs, $[10^3]$, bertransitivitas 1111; jaring dualnya srs bertangan berlawanan (pasangan giroid ganda).

*Akibat cacah* **[penilaian]**: moda transversal $=E-V=\beta_1-1=D-1$, yaitu cacah polarisasi foton pada ruang berdimensi $D$, untuk bibit apa pun. Dualitas kompleks menukar sisi dengan muka dan kristal dengan cerminnya, jadi dualitas listrik–magnet setara dengan pembalikan tangan kristal.

**Lema 10 (teorema; sektor datar jalan Grover).** Pada subruang berjumlah-simpul nol, koin Grover bernilai $-1$ sehingga $U=-S$. Maka ruang eigen $+1$ adalah medan sisi **antisimetris tanpa divergensi** (ruang siklus), dan ruang eigen $-1$ adalah medan sisi **simetris berjumlah-simpul nol**. Masing-masing berlipat $E-V=2$ per $\mathbf q$ umum.
*Cek* **[hitung]**: 50 $\mathbf q$ acak, lipat (2, 2), residu simetri $\le3\times10^{-15}$, jumlah-simpul $\le2\times10^{-15}$; kalibrasi Szegedy $4\times10^{-16}$. Di Γ lipatnya (4, 2), di H (2, 4). Lipat (2, 2) sudah terukur sebagai P3c di Uji J1 tetapi belum pernah ditafsirkan. Teoremanya baku untuk jalan Grover (Emms dkk.; Konno–Sato; dari ingatan, tidak dibaca ulang).

**Peta sektor** (12 pita per sel; menggabungkan Lema 10 dengan Uji J1 dan D13 §2):

| sektor | pita | letak | isi | produk kandidat |
|---|---|---|---|---|
| kerucut $\lambda=3$ di Γ | 2 | $\theta=0$ | Chern 0, isotrop, $v=1/\sqrt6$ | medan skalar tak bermassa |
| trio $\lambda=-1$ di Γ, $\lambda=+1$ di H | 6 | $\theta_0=\pm1{,}91$ dan pasangannya | spin-1 kiral, Chern $\pm2$ | D13 atau fermion multilipat (Arah 1) |
| simpul di P | — | $\lambda=\pm\sqrt3$ | Weyl | Arah 1 butir 2 |
| datar $+1$ | 2 | $\theta=0$ | antisimetris, tanpa divergensi | medan gauge (L1) |
| datar $-1$ | 2 | $\theta=\pi$ | simetris, jumlah-simpul nol | geometri (L4) |

## 3. Lintasan

| # | teori target (slug Unifisika) | syarat yang dibalik | utang Idris | jenis nilai |
|---|---|---|---|---|
| L1 | `maxwell`, `p-form-electrodynamics`, `lattice-field-theory`, `bf-model`; klaim jaring-dawai di `quantum-graphity` | kokhain-1 di sisi, kendala Gauss, 2-sel, dualitas Hodge | kandidat foton; PSI V | titik gugur pada data |
| L2 | `standard-model-extension`, `lorentz-violating-electrodynamics` | foton sebagai medan gauge lokal | D13; harga kiralitas | kontradiksi yang memaksa pilihan |
| L3 | model Kitaev (belum ada di atlas; kerabat: `resonating-valence-bond-theory`, `hubbard-model`) | graf trivalen, pewarnaan-3 sisi | prinsip interaksi; trilema orientasi; "mengapa $M_2(\mathbb C)$" | hasil negatif dari literatur |
| L4 | `geometrodynamics`, `induced-gravity`; kalkulus Regge (belum ada) | panjang sisi sebagai metrik | gravitasi dari tulang punggung; D14 | cacah, prioritas rendah |
| L5 | `dirac-sea`, `nambu-jona-lasinio-model`; masalah terbuka `interactions-and-gravity-in-qca-field-theory` | kuantisasi kedua, isi vakum | tabel identifikasi (Arah 1 butir 3) | kriteria keputusan |

### L1. Elektrodinamika kisi dari PSI V

**Dibalik.** Maxwell bebas di kisi menuntut empat hal: variabel di sisi, kendala tanpa-divergensi di simpul, 2-sel untuk operator pusar, dan kompleks dual. Program sudah punya dua yang pertama sebagai sektor datar $+1$ (Lema 10). Dua yang terakhir datang dari PSI V (Lema 8, 9). Operator $d_1^{\dagger}d_1$ bebas parameter karena semua sisi setara dan semua muka setara.

**Yang sudah terlihat** (jadi tidak buta): tepat dua moda transversal; $d_1(\Gamma)=0$ sehingga dispersinya akustik.

**Ramalan yang diusulkan dibekukan sebelum dihitung.**
1. *Struktural:* suku birefringen orde pertama isotrop murni, tanpa pola arah (dari L2). *Gugur bila* muncul ketergantungan arah pada orde pertama.
2. *Data:* koefisien aktivitas optik $g$ pada $\omega_\pm=cq(1\pm g\,q\ell)$. Kristal kiral mengizinkan $g\ne0$. *Cabang A:* $g\ne0$. Maka dengan $\ell\sim\ell_P$ jalur ini gugur sekitar empat belas orde besaran oleh batas polarisasi yang sama dengan D13, dan **tanpa celah orientasi**: satu sumber sudah cukup. *Cabang B:* $g=0$ dalam presisi. Maka foton-siklus lolos dari kanal yang membebani D13, dan uji berikutnya adalah anisotropi orde kedua.
3. *Gerbang kalibrasi:* kompleks kubik sederhana harus memberi dua moda transversal dan $g=0$ eksak.

**Utang yang muncul.** Sektor siklus belum punya aturan proses uniter tanpa parameter (PSI VI′ hanya mengatur jalan di busur). Tanpa itu laju foton terhadap kerucut skalar $v=1/\sqrt6$ bebas. Syarat "satu kerucut cahaya" adalah titik gugur kedua begitu aturannya ditulis.

### L2. SME sebagai saringan identifikasi foton

**Dibalik.** SME mengelompokkan semua pelanggaran Lorentz foton-gauge menurut dimensi operator $d$ dan harmonik sferis $j$.

**Proposisi (bersyarat pada klasifikasi Kostelecký–Mewes).** Untuk medan gauge dengan Lagrangian kuadratik lokal, birefringen orde pertama dalam energi ($d=5$) hanya memuat $j\le d-2=3$. Fungsi invarian grup titik O dengan $j\le3$ hanya konstanta (invarian kubik berikutnya ada di $j=4$; komponen $A_2$ pada $j=3$ berganti tanda terhadap rotasi $C_4$). Jadi pada kristal bergrup titik O, birefringen orde pertama sebuah foton-gauge isotrop murni.

**Akibat.**
1. **D13.** Hukum $S_2$ terurai menjadi rerata $1/5$ ($j=0$) ditambah harmonik kubik $j=4$. Komponen $j=4$ pada orde pertama tidak mungkin berasal dari medan gauge. Jadi eksitasi simpul spin-1 **bukan** medan gauge dalam arti teori medan efektif. Jalan keluar (ii) dokumen D13 ("foton bukan eksitasi simpul") mendapat alasan formal, tidak hanya alasan data.
2. **Harga kiralitas.** Birefringen sirkular isotrop ($k^{(5)}_{(V)00}$) ganjil-paritas, jadi dilarang pada kristal bercermin dan diizinkan pada kristal kiral. Proposisi 2 dipakai sebagai keunggulan $K_4$; untuk foton-gauge ia membuka kanal yang paling ketat dibatasi data ($k^{(5)}_{(V)00}\le4{,}2\times10^{-34}$ GeV$^{-1}$, sekitar empat belas orde di bawah skala Planck). Keduanya tidak dapat dipegang bersama tanpa alasan mengapa $g=0$.

**Kerja.** Analitik dan murah: tulis ulang teori gangguan D13 dalam basis SME dan tetapkan komponen $j=0$-nya. Pola $S_2$ dengan enam arah nol tetap berguna sebagai **pembeda** antara foton-simpul dan foton-gauge.

`bumblebee-models` (entri baru) dicatat tidak cocok: ia menuntut medan vektor dinamis bernilai harap vakum, sedangkan kristal program statik.

### L3. Model Kitaev pada kisi hiperoktagon

**Dibalik.** Model Kitaev menuntut graf trivalen dengan pewarnaan-3 sisi. $K_4$ punya tepat tiga padanan sempurna, $\{01|23\}$, $\{02|13\}$, $\{03|12\}$, jadi pewarnaannya kanonik sampai permutasi warna dan terangkat ke kristal.

**[literatur]** Kisi (10,3)a, alias hiperoktagon, graf Laves, kristal $K_4$ (grup ruang $I4_132$, kiral, empat simpul per sel), sudah dikerjakan Hermanns dan Trebst (2014): spin terfraksi menjadi fermion Majorana dan medan gauge $Z_2$ berfluks di lup-10, dan keadaan dasarnya cairan spin tanpa celah dengan **permukaan Fermi Majorana**. Interaksi tambahan memberi ketidakstabilan spin-Peierls yang meruntuhkan permukaan itu menjadi garis nodal (Hermanns, Trebst, Rosch 2015). Menurut tabel ringkas Trebst, pemecahan balik-waktu pun tidak mengubahnya menjadi simpul Weyl pada kisi ini.

**Nilai.**
1. *Hasil negatif siap pakai.* Interaksi lokal tanpa parameter yang paling alami pada graf ini menghasilkan logam Majorana, bukan materi relativistik. Keluarga "materi dari interaksi tipe Kitaev pada kristal $K_4$" dapat ditutup dari literatur sebelum ada kerja, dengan catatan bahwa ini bukan uji program.
2. *Residu untuk trilema orientasi.* Dalam model ini operator antisimetris $iu_{jk}$ adalah medan gauge, dan isi fisisnya fluks di dekagon, yaitu 2-sel yang sama dengan Lema 8. Rumusan ulang utang: bukan "dari mana $K_{\rm skew}$" melainkan "apa yang menetapkan fluks di 2-sel".
3. *Residu untuk Arah 3.* **[penilaian]** Urutan siklik tiga warna dipertahankan $A_4$ dan dibalik permutasi ganjil, sedangkan seluruh $S_4$ bekerja sebagai rotasi (Prop. 2). Jadi koin kompleks berbasis urutan warna memecah grup titik dari O ke T. Pemecahan balik-waktu lewat jalur ini berharga pemecahan simetri ruang.
4. *Residu untuk "mengapa $M_2(\mathbb C)$".* **[penilaian]** Tiga involusi yang saling antikomutatif, satu per sisi di simpul trivalen, membangkitkan matriks Pauli. Kandidat pengganti rute K3 yang gugur oleh Lema 5.
5. *Utang literatur.* Nama "hiperoktagon" membuka literatur zat padat tentang graf ini; relevan untuk `idris-u-literatur-prop2-4`.

**[penilaian, belum dihitung]** Karena kristal bipartit (Lema 7), spektrum Majorana bebas-fluks setara-gauge dengan pita $A(\mathbf q)$, sehingga permukaan Ferminya adalah himpunan nol pita itu, yaitu $\theta=\pi/2$ pada jalan Grover, sampai geseran momentum akibat pilihan gauge.

### L4. Cacah gravitasi linear pada sektor datar $-1$

**Lema 11 (teorema elementer).** Di antara graf sederhana terhubung, syarat $E=D(D+1)/2$ dengan $D=\beta_1=E-V+1$ tidak punya solusi untuk $D=1,2$ (hanya lup dan graf theta, keduanya tidak sederhana) dan untuk $D=3$ solusinya tunggal: $V=4$, $E=6$, yaitu $K_4$. Di antara graf lengkap, dimensi simpleks $n-1$ sama dengan $\beta_1$ hanya untuk $n=4$.

**Pengamatan [penilaian].** Enam medan sisi simetris per sel sama banyak dengan komponen metrik ruang 3D (gagasan Regge: panjang sisi adalah metrik). Sektor datar $-1$ berisi dua moda per $\mathbf q$, dan cacah moda transversal-tanpa-jejak $(D+1)(D-2)/2$ sama dengan $D-1$ hanya pada $D=3$.

**Batas jujur.** Ini cacah, bukan dinamika. Belum ada operator, jadi belum ada titik gugur. Klaim graviton lama program berdiri di atas geometri terpasang yang kini dibekukan dan tidak ikut terangkat. Yang dapat dipakai sekarang hanya Lema 11, sebagai calon himpunan prinsip keempat untuk Proposisi 3 dan D14 ("sederhana + sisi per sel = komponen metrik + minimal"), bila prinsip itu dinilai sah.

### L5. Kriteria isi vakum

**Pengamatan [penilaian].** Spektrum jalan Grover simetris terhadap $\theta\to-\theta$ (Lema 6). Satu-satunya isi yang ditetapkan simetri menaruh tingkat vakum di $\theta=0$ atau $\pi$. Di sana yang bersentuhan hanya kerucut ber-Chern 0 dan pita datar. Simpul kiral (spin-1 di $\pm1{,}91$, Weyl di $\arccos(\pm1/\sqrt3)$) berada pada energi-kuasi berhingga.

**Nilai.** Satu kolom tambahan untuk tabel identifikasi Arah 1 butir 3: "apakah pembawa ini berada di tingkat vakum, dan menurut aturan isi yang mana". Tanpa aturan isi, membaca simpul kiral sebagai partikel berenergi rendah belum punya dasar. Mendefinisikan vakum untuk proses waktu-diskret adalah keputusan tingkat postulat.

## 4. Yang diperiksa dan tidak lolos saringan

| target | alasan |
|---|---|
| `loop-quantum-gravity`, `spin-foam`, `group-field-theory` | $K_4$ memang pola simpul interaksi tetrahedron, tetapi jalurnya kembali ke keluarga simplisial yang dibekukan; menambah cakupan saja |
| `wolfram-model` | aturan tulis ulang setara keluarga aturan tumbuh yang sudah ditutup |
| `noncommutative-standard-model`, `causal-fermion-systems` | aljabar atau ukuran harus dipasang, sama dengan masalah A9 |
| `mirror-matter`, `hylogenesis`, `entropic-gravity`, `induced-gravity` | kosmologi dan gravitasi entropik beku; sudah ada di program di atas konstruksi terpasang |
| `doubly-special-relativity`, `relative-locality`, `qubit-field-theory` | sudah tercakup (telaah 13 Des F8; tanda minus koreksi ketidakpastian di makalah §4.36) |
| `scherk-schwarz-mechanism`, `kaluza-klein-theory` | pilinan syarat batas tidak lain momentum Bloch; perluasan ke holonomi matriks hanya menambah cakupan |
| `double-copy-theory`, `ds-cft-correspondence`, `matrix-theory-physics`, `composite-higgs-models`, `topcolor` | tak ada objek Idris yang cocok dengan syaratnya |

## 5. Urutan yang diusulkan

1. **L2**, karena analitik dan menentukan nasib D13 serta bentuk ramalan L1.
2. **L1**: bekukan ramalan butir 1–3, baru hitung $g$. Ini hitungan matriks Bloch $6\times6$.
3. **L3**: kerja baca (Hermanns–Trebst 2014 utuh), lalu catat sebagai kandidat entri neraca negatif.
4. **L5** digabung ke tabel identifikasi Arah 1 butir 3. **L4** dicatat; Lema 11 ditawarkan ke D14.

Hubungan dengan 15 Des: Arah 1–5 tetap. L1 menambah calon pembawa keempat pada tabel identifikasi; Lema 8 melengkapi Arah 4; L3 dan akibat Lema 7 mempersempit Arah 3.

## 6. Batas telaah

- Entri Unifisika yang dipakai sebagai target berstatus *sourced* (Wikipedia) atau *unverified*, dan kebanyakan kosong di luar ringkasan. Syarat minimal target berasal dari literatur.
- Sumber luar dibaca lewat cuplikan hasil telusur, **bukan utuh**: Hermanns–Trebst, O'Brien dkk., Hermanns–Trebst–Rosch, Kostelecký–Mewes, Stecker, Sunada, dan sumber ubin srs. Pernyataan "pemecahan balik-waktu tidak memberi Weyl pada (10,3)a" berasal dari tabel slide, bukan makalah.
- Proposisi L2 bersandar pada batas $j\le d-2$ yang terbaca di cuplikan; penerapannya pada D13 adalah inferensi penelaah dan belum dihitung dalam basis SME.
- Lema 9 numerik pada matriks Bloch dan tambalan lokal; ketunggalan ubin diambil dari literatur.
- Koefisien $g$, buku besar Chern, dan permukaan nol $A(\mathbf q)$ sengaja tidak dihitung.
- Lema 8 merumuskan ulang PSI V, tidak menurunkannya. L4 adalah cacah. L5 dan residu L3 butir 3–4 adalah penilaian.
- Dua moda transversal pada L1 sudah terlihat di sini, jadi uji atasnya kelak berlabel tidak buta.

## 7. Rujukan dan rekaman

- Unifisika (https://unifisika.hsskab.id), diakses 17 Des 2026: `teori-idris-i`, `quantum-graphity`, `wolfram-model`, `standard-model-extension`, `lorentz-violating-electrodynamics`, `bumblebee-models`, `p-form-electrodynamics`, `lattice-field-theory`, `bf-model`, `chiral-gauge-theory`, `mirror-matter`, `causal-fermion-systems`, `group-field-theory`, `spin-foam`, `loop-quantum-gravity`, `induced-gravity`, `entropic-gravity`, `geometrodynamics`, `doubly-special-relativity`, `relative-locality`, `qubit-field-theory`, `noncommutative-standard-model`, `aklt-model`, dan daftar per rumpun.
- Sel hitung: `run_wxreqpa2j4m3m25cn4apg9gt1e` (Lema 7–10), `run_6ay796b7wcq0zb1q06fvxj3qh5` (akibat Lema 7).
- `claude/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md`; `From Claude Science/Files/PSI-SIG_LIV_K4_Ramalan.md`; `claude/Telaah_ReverseEngineering_Unifisika_2026-12-13.md`; `claude/Arah_Baru_Teori_Idris_2026-12-15.md`.
- M. Hermanns, S. Trebst, *Quantum spin liquid with a Majorana Fermi surface on the three-dimensional hyperoctagon lattice*, Phys. Rev. B 89, 235102 (2014), arXiv:1401.7678.
- K. O'Brien, M. Hermanns, S. Trebst, *Classification of gapless Z2 spin liquids in three-dimensional Kitaev models*, Phys. Rev. B 93, 085101 (2016) (Tabel I).
- M. Hermanns, S. Trebst, A. Rosch, *Spin-Peierls instability of three-dimensional spin liquids with Majorana Fermi surfaces*, Phys. Rev. Lett. 115, 177205 (2015), arXiv:1506.01379.
- S. Trebst, slide KITP 2015 (tabel logam Majorana).
- V. A. Kostelecký, M. Mewes, arXiv:0809.2846 (dekomposisi sferis, $j\le d-2$); *Electrodynamics with Lorentz-violating operators of arbitrary dimension*, Phys. Rev. D 80, 015020 (2009), arXiv:0905.0031.
- F. W. Stecker, *A new limit on Planck scale Lorentz violation from gamma-ray burst polarization*, arXiv:1102.2784.
- T. Sunada, *Diamond Twin*, arXiv:1904.07230 (15 cincin dekagon per simpul).
- O. Delgado-Friedrichs, M. O'Keeffe, O. M. Yaghi, Acta Cryst. A 59 (2003) (ubin alami, dual-diri); arXiv:2506.15252 (dual srs bertangan berlawanan).
