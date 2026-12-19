# Teori terdekat dengan Teori Idris: telaah dari sudut rekayasa balik

Kerabat terdekat Teori Idris adalah program *quantum cellular automata* (QCA) dari D'Ariano dan Perinotti. Program itu berangkat dari prinsip pengolahan informasi (lokal, homogen, uniter, isotrop) dan menurunkan persamaan Weyl lalu Dirac sebagai batas skala besar. Hasil kuncinya untuk uji H-RW: di tiga dimensi, jalan kuantum isotrop dengan koin berdimensi dua hanya mungkin pada satu graf Cayley, kisi kubus pusat-badan (BCC), dengan empat generator yang jumlahnya nol, dan hasilnya tepat sepasang jalan Weyl kiri dan kanan ([D'Ariano 2017](https://doi.org/10.1103/PhysRevA.96.062101)). Makalah induknya menurunkan dua automata Dirac dari kopling lokal automata Weyl itu ([D'Ariano 2014](https://doi.org/10.1103/PhysRevA.90.062106)) (not read in full). Kristal $K_4$ juga berkisi translasi BCC; uji H-RW mengukur rasio Gram vektor translasinya $-1/3$, ciri BCC. Jadi jalan kuantum Grover pada kristal $K_4$ adalah sepupu dekat jalan Weyl D'Ariano, tetapi bukan objek yang sama: koinnya berdimensi tiga, dan kristalnya punya empat simpul per sel, bukan graf Cayley $\mathbb Z^3$.

## Kerabat menurut lapisan teori

### Proses uniter dan persamaan gelombang

Gagasan bahwa persamaan relativistik keluar dari automaton uniter di kisi lebih tua dari program Pavia. Bialynicki-Birula menurunkan persamaan Weyl dan Dirac dari automaton uniter dua komponen yang tiap langkahnya menyambung satu situs ke delapan tetangga diagonal $(\pm1,\pm1,\pm1)$, yaitu konektivitas BCC; matriks Pauli dan dua helisitas muncul sendiri dari syarat uniter dan simetri kisi ([Bialynicki-Birula 1994](https://doi.org/10.1103/PhysRevD.49.6920)). Program Pavia kemudian menaikkan pilihan kisi dan koin dari asumsi menjadi akibat prinsip, dan menempatkannya dalam rekonstruksi informasional teori kuantum ([Chiribella 2011](https://doi.org/10.1103/PhysRevA.84.012311)) (not read in full). Bagi Teori Idris, ini lapisan yang paling siap dipakai: kandidat PSI VI′ (waktu sebagai langkah proses uniter) adalah versi graf dari asumsi mereka.

### Graf lengkap sebagai keadaan awal

Quantum graphity memakai graf lengkap $K_N$ sebagai keadaan energi tinggi yang simetris terhadap semua permutasi simpul. Saat energi turun, suku Hamiltonian yang menyukai derajat tetap dan siklus pendek memecah simetri itu menjadi graf teratur, lokal, dan berdimensi rendah; kisi heksagonal (dua dimensi) muncul sebagai kandidat keadaan dasar, sedangkan kisi tiga dimensi dibiarkan sebagai soal terbuka ([Konopka 2008](https://doi.org/10.1103/PhysRevD.77.104029)) (not read in full); gagasan awalnya ada di [Konopka, Markopoulou, Smolin 2006](https://arxiv.org/abs/hep-th/0611197) (not read in full). Prinsip informasi minimal Teori Idris berangkat dari tempat yang sama, graf lengkap, tetapi memakainya berbeda: $K_4$ menjadi bibit yang penutupnya membentuk ruang, bukan fase panas yang harus mendingin.

### Dimensi dari pertumbuhan dan aturan tulis ulang

Model Wolfram menurunkan ruang dari aturan tulis ulang hipergraf dan membaca dimensi dari laju pertumbuhan bola, lalu memperlakukan semua aturan sebagai satu ruang besar ([Wolfram 2020](https://doi.org/10.25088/ComplexSystems.29.2.107)) (not read in full). Cara baca dimensi itu sama dengan rantai Bass–Guivarc'h yang dipakai Teori Idris ([Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603); [Guivarc'h 1973](https://doi.org/10.24033/bsmf.1764); [Gromov 1981](https://doi.org/10.1007/BF02698687)) (not read in full), dan gagasan "semua aturan" setara dengan pandangan multi-semesta Pak Syams tentang tulisan di bibit. Bedanya, Teori Idris membatasi menu lewat teorema, bukan lewat simulasi aturan.

### Kausalitas dan dimensi spektral

Himpunan kausal ([Bombelli 1987](https://doi.org/10.1103/PhysRevLett.59.521)) (not read in full) dan triangulasi dinamis kausal, dengan dimensi spektral yang bergantung skala ([Ambjørn 2005](https://doi.org/10.1103/PhysRevLett.95.171301)) (not read in full), sudah menjadi mesin uji program ini sejak Juli. Rintangan yang ditemui program, seperti fase crumpled dan non-lokalitas, dikenal di sana.

### Gaya gauge dan fermion

Kondensasi *string-net* memberi foton dan fermion tak bermassa sebagai eksitasi kolektif jaringan qubit ([Wen 2003](https://doi.org/10.1103/PhysRevD.68.065003); [Levin 2005](https://doi.org/10.1103/PhysRevB.71.045110)) (not read in full). Quantum graphity sudah menyambungkannya ke graf dinamis. Ini kerabat untuk utang gauge (U9), bukan untuk dimensi.

## Kebaruan tiga proposisi baru

Teorema kiralitas tidak baru untuk $K_4$ sendiri: Sunada sudah menyatakan kristal $K_4$ kiral, dan teoremanya bahwa intan dan $K_4$ adalah satu-satunya kristal tiga dimensi yang isotrop kuat (derajat 3 atau 4, realisasi standar injektif, bayangan cermin dihitung satu) cocok dengan uji keunikan hari ini ([Sunada 2008](https://www.ams.org/notices/200802/tx080200208p.pdf)). Realisasi standar yang dipakai uji H-RW berasal dari [Kotani 2000](https://doi.org/10.1090/S0002-9947-00-02632-5) (not read in full), dan struktur pita kristal $K_4$ dari [Tsuchiizu 2016](https://doi.org/10.1103/PhysRevB.94.195426) (not read in full). Pola umum $\det_{H_1}=\mathrm{sgn}^n$ untuk semua $K_n$ tidak ditemukan dalam penelusuran singkat; aljabarnya baku (Sylvester–Franke), jadi besar kemungkinan sudah dikenal di teori representasi, dan yang mungkin baru hanyalah tafsiran fisisnya.

Menu dimensi jalur grup (Prop. 4) bukan matematika baru. Jalan acak pada graf penutup nilpoten sudah dipelajari dalam kerangka Kotani–Sunada, termasuk teorema limit pusat dengan difusi pada grup Lie nilpoten ([Ishiwata 2020](https://doi.org/10.1214/20-EJP486)) (not read in full). Menu $3,5,7,9$ untuk bibit $K_4$ adalah penerapan langsung rumus Bass–Guivarc'h.

## Pelajaran rekayasa balik

Program yang berhasil menurunkan fisika dari informasi memilih satu persamaan teruji sebagai sasaran (Weyl, lalu Dirac) dan mencari proses paling sederhana yang menghasilkannya; mereka tidak mengejar seluruh alam sekaligus. Langkah yang paling menjanjikan bagi Teori Idris adalah menunjukkan bahwa batas energi rendah jalan kuantum pada kristal $K_4$ tereduksi ke jalan Weyl BCC D'Ariano. Bila berhasil, bibit $K_4$ terhubung ke persamaan Weyl yang sudah diturunkan; bila gagal, perbedaannya (koin tiga dimensi, empat simpul per sel, kiralitas kristal) menjadi kandidat ramalan pembeda. Hubungan ini masih inferensi dari kesamaan kisi BCC dan belum diuji.
