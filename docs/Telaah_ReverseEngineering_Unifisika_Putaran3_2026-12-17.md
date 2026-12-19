# Rekayasa balik dari Unifisika, putaran ketiga: ke mana jalur $K_4$ mengarah sesudah Uji Massa

*17 Desember 2026, 20:15 WITA. Permintaan Pak Syams 19:49 WITA. Usulan arah, bukan hasil uji: tak satu pun ambang dibekukan dan tak satu pun dokumen master diubah. Lanjutan dari `Telaah_ReverseEngineering_Unifisika_2026-12-13.md` (J1–J5) dan `…_Putaran2_2026-12-17.md` (L1–L5); lintasan di sini diberi kode Q1–Q5. Satu hitungan struktural kecil (Q5) dibuat; ia bukan uji pra-registrasi.*

## Abstrak

Sesudah Uji Massa, jalur $K_4$ di energi rendah adalah elektrodinamika dengan dua medan Dirac tak bermassa bermuatan sama; massa tidak lahir dari bahan yang ada, dan bila ada pun kembar. Atlas Unifisika disapu untuk mencari teori yang sudah dikenal yang menjadi **keluaran** bila utang di titik ini dilunasi. Lima lintasan lolos saringan. Yang terkuat, **Q1**: jalur $K_4$ dengan foton dinamis strukturnya sama dengan elektrodinamika kisi berfermion *staggered*, yang sudah dipelajari sejak 1980-an; di sana massa lahir **spontan** pada kopling kuat, dan keadaan vakumnya persis "sel genap kosong, sel ganjil penuh", yaitu bahan yang dituntut Akibat 40. Ini jalan keempat untuk U-Massa-Materi-Bermuatan yang belum diuji, dan ia mengubah besar muatan $\alpha$ dari angka bebas menjadi penentu fase. **Q2** memberi isi yang dapat gugur untuk pilihan (b). **Q3** memberi calon ramalan energi rendah yang tidak tertekan $E/E_P$ (rotasi polarisasi akromatik), tetapi rantainya panjang. **Q4** memberi cacah: massa tanpa pecah simetri menuntut 16 medan Weyl, jalur $K_4$ punya 4. **Q5** menutup satu jalan dengan hitungan: materi cermin harfiah (sektor primal dan dual terpisah) kehilangan kerucut Dirac.

## 1. Bahan dan cara

**Definisi jalur balik** sama dengan dua putaran sebelumnya: pasangan (teori target, utang) bernilai bila memberi titik gugur baru, uji yang lebih murah, atau kontradiksi yang memaksa pilihan. Jalur yang hanya menambah cakupan ditolak.

**Alat.** Server MCP Unifisika (`search`, `fetch`, `list_open_problems`), diakses 17 Des 2026 malam: 32 kata kunci, 15 entri dibuka, 22 masalah terbuka dibaca.

**Mutu atlas.** Kelima belas entri yang dibuka adalah rintisan: satu kalimat ringkasan bersumber Wikipedia (status tinjauan *sourced*), dengan bidang masalah, gagasan, postulat, dan celah kosong. Jadi atlas berfungsi sebagai **indeks target**; syarat minimal tiap target diambil dari literatur. Enam target yang ternyata penting **belum ada** di atlas: fermion Kähler–Dirac atau *staggered*, elektrodinamika kisi kopling kuat, pembangkitan massa simetris, elektrodinamika aksion dan birefringen kosmik, foton gelap, dan materi gelap bermuatan $U(1)$ gelap.

Tanda sumber: **[hitung]** dihitung di sini; **[dokumen]** ada di dokumen Project; **[literatur]** dari sumber luar, dibaca lewat abstrak atau cuplikan, **bukan utuh**; **[baku]** dari pengetahuan baku, belum diperiksa ke sumber; **[penilaian]** tafsiran saya.

## 2. Titik berdiri yang dibalik

**[dokumen]** (A33–A36, B33–B35):

- isi energi rendah: foton latar dan dua medan Dirac tak bermassa bermuatan satuan sama, tak kiral;
- simetri eksak: gradasi $S=(-1)^{\rm derajat}$ (kiral), paritas umum $\mathcal P$, balik-waktu;
- suku massa yang invarian rotasi: lingkaran $aS+bN$, dengan balik-waktu tinggal $mS$; massa kembar;
- $mS$ berarti sel genap dan sel ganjil berbeda energi diam (Akibat 40);
- besar muatan $\alpha$ bebas; foton belum dinamis (U-Foton-Dinamis).

## 3. Lintasan

### Q1. Elektrodinamika kisi fermion *staggered* pada kopling kuat: massa spontan

**Target di atlas:** `lattice-field-theory`, `nambu-jona-lasinio-model`, `spontaneous-symmetry-breaking` (semuanya rintisan). Analog 1+1 dimensi: `schwinger-model`.

**Syarat yang dibalik [literatur].**

1. Fermion Kähler–Dirac diskret pada kisi teratur sama dengan fermion *staggered* (Catterall, bahan seminar INT 2023; sudah dipakai di §4.47).
2. Pada kopling tak hingga, simetri kiral elektrodinamika tak bermassa berfermion *staggered* terbukti pecah spontan di empat dimensi (Salmhofer–Seiler, *Commun. Math. Phys.* 139 (1991) 395; abstrak). Versi Hamilton memberi hal yang sama (arXiv:hep-lat/9301014; untuk model Schwinger: arXiv:hep-lat/9710066, simetri aksial diskret pecah spontan).
3. Elektrodinamika kisi tak-kompak dengan dua atau empat rasa ringan punya transisi kiral kontinu pada kopling berhingga, $\beta_c=1/e_c^2\approx0{,}19$–$0{,}21$ (arXiv:hep-lat/9209009, hep-lat/9509037; Göckeler dkk., *Nucl. Phys. B* 334 (1990) 527); *quenched* $0{,}257$ (arXiv:hep-lat/9210015).

**Kecocokan dengan objek Idris [penilaian].** Operator $H$ hanya menghubungkan orbital genap dengan ganjil, jadi graf 20 orbital per sel bipartit. $S$ adalah tanda bipartisi, yaitu "simetri aksial diskret" fermion *staggered*, dan $mS$ adalah suku massa *staggered*. Vakum kopling kuat rumusan Kogut–Susskind **[baku]** mengisi satu subkisi dan mengosongkan yang lain: itu persis keadaan "sel kristal dan sel dual berbeda", yang menurut Akibat 40 harus datang dari bahan baru. Di sini ia datang dari foton teori sendiri, bila koplingnya cukup kuat. Hukum Gauss memerlukan muatan latar per sel; itu bagian dari aturan isi vakum V1.

**Utang yang tersentuh.** U-Massa-Materi-Bermuatan (sumber $m$ tanpa bahan baru; inilah celah "pecah simetri spontan" yang dicatat di Lema 37), U-Foton-Dinamis, besar $\alpha$, U-Hierarki-Massa (massa kecil = dekat titik kritis).

**Titik gugur yang dapat dibekukan.**

- (i) Batas kopling kuat pada kompleks $K_4$: teori gangguan orde kedua memberi model efektif pada graf bipartit 20 orbital. Gugur bila vakumnya tidak memilih satu subkisi (tanpa orde).
- (ii) Letak $\beta_c$ pada kompleks $K_4$. Gerbang kalibrasi yang tersedia: model Schwinger kisi dan kompleks kubik, yang nilainya ada di literatur.

**Akibat jujur.** Q1 menjawab *sumber* massa, bukan *kembar*-nya: A36 tetap berlaku. Dan tanpa penyetelan $\beta$ ke dekat $\beta_c$, massanya berorde $E_P$.

**Tidak buta.** Bila foton tidak punya suku Maxwell sendiri (kopling terinduksi), $1/e^2=\chi$. Nilai $\chi$ sudah terlihat di keluaran Uji Massa ($0{,}05$–$0{,}08$), jadi $\beta$ terinduksi berada di bawah $\beta_c$ literatur, di sisi kopling kuat. Ini orde besaran pada kisi yang berbeda; tidak diklaim.

### Q2. Sektor gelap ber-$U(1)$: isi yang dapat gugur untuk pilihan (b)

**Target di atlas:** `mirror-matter`, `hylogenesis`, `mixed-dark-matter` (rintisan); masalah terbuka `materi-gelap`.

**Syarat yang dibalik [literatur].** Model "materi gelap dan radiasi gelap" (Ackerman, Buckley, Carroll, Kamionkowski, arXiv:0810.5126; abstrak): gaya $U(1)$ jarak jauh yang hanya menggandeng materi gelap, dua angka bebas (massa dan konstanta struktur halus gelap $\hat\alpha$), muatan positif dan negatif sama banyak; batas utamanya tuntutan agar materi gelap tak bertumbukan di galaksi. Angka batasnya belum saya baca.

**Yang ditambahkan Idris [dokumen, baku].** Pilihan (b) adalah kelas model ini dengan isi tertentu: dua spesies bermassa sama, dan muatan berjalan dengan koefisien dua medan Dirac (terukur di kisi, rasio $0{,}990$), sehingga $\hat\alpha^{-1}(m)=\hat\alpha^{-1}(\Lambda)+\tfrac{4}{3\pi}\ln(\Lambda/m)$. Untuk D16, foton gelap menambah radiasi: batas atas naik dari $0{,}19$ menjadi sekitar $0{,}24$ **[hitung tangan dari angka baku]**.

**Harga pilihan (b) [penilaian].** Bila foton K-b bukan foton kita, tiga kontak dengan data foton (A35, B34, D15) kehilangan objeknya. Yang tersisa dua batas kosmologi.

**Titik gugur.** Relasi $\hat\alpha(m)$ melanggar batas tak-bertumbukan untuk seluruh rentang massa; maka (b) hanya hidup sebagai radiasi gelap ($m=0$).

### Q3. Peccei–Quinn: sudut kiral sebagai medan

**Target di atlas:** `peccei-quinn-theory` (rintisan).

**Syarat yang dibalik [baku].** Simetri kiral $U(1)$ yang pecah spontan, fase massa yang dinamis, dan kopling ke $F\tilde F$ lewat anomali.

**Kecocokan [dokumen].** Lema 38: massa invarian rotasi membentuk lingkaran $m(\cos\theta\,S+\sin\theta\,N)$. Balik-waktu mengunci $\theta$ di 0 atau $\pi$. Sumber pelanggaran balik-waktu yang dikenal program adalah sektor panah waktu ($K_{\rm skew}$, A16).

**Yang dijanjikan [penilaian].** Bila massa spontan (Q1) dan simetri kiral di energi rendah mendekati kontinu, $\theta$ menjadi medan ringan yang memutar polarisasi cahaya tanpa bergantung frekuensi. Itu efek energi rendah yang tidak tertekan $E/E_P$. Data yang relevan **[literatur, abstrak]**: petunjuk birefringen kosmik $0{,}35\pm0{,}14^\circ$ ($2{,}4\sigma$; Minami–Komatsu, arXiv:2011.11254), $0{,}30\pm0{,}11^\circ$ (Planck PR4).

**Kelemahan.** Empat mata rantai belum ada: foton dinamis, massa spontan, simetri kiral kontinu di kisi, dan dinamika $\theta$. Langkah deduktif pertama yang murah: apakah di kisi ada operator lokal $N$ yang membuat lingkaran itu simetri eksak, atau hanya $\mathbb Z_2$. **Gugur bila** hanya $\mathbb Z_2$ dengan potensial berorde $E_P$.

### Q4. Pembangkitan massa simetris dan anomali Kähler–Dirac

**Target di atlas:** `pati-salam-model` (rintisan); pembangkitan massa simetris belum ada.

**Syarat yang dibalik [literatur].** Butt, Catterall, Pradhan, Toga (arXiv:2101.01026; abstrak): medan Kähler–Dirac tak bermassa punya anomali; pembatalannya menuntut kelipatan dua medan Kähler–Dirac, yaitu delapan Dirac atau enam belas Majorana di empat dimensi. Catterall (Lattice 2023): kelipatan empat medan tereduksi atau dua medan *staggered* biasa.

**Kecocokan [penilaian, belum diperiksa].** Jalur $K_4$ memuat dua medan Dirac, yang saya duga setara satu medan tereduksi. Bila benar: (i) massa lewat interaksi tanpa pecah simetri tertutup untuk isi sekarang, sehingga B35 berlaku juga di luar suku bilinear; (ii) empat salinan memberi 16 Weyl, cacah yang sama dengan A17 dan A23 di garis lama, dan literatur itu mengaitkannya dengan model Pati–Salam.

**Langkah.** Kerja baca dulu; pemetaan "dua Dirac = satu medan tereduksi" harus diperiksa sebelum apa pun dibekukan. Asal empat salinan adalah soal postulat.

### Q5. Materi cermin harfiah: tertutup dengan hitungan

**Target di atlas:** `mirror-matter`.

**Gagasan.** $\mathcal P$ menukar sel primal dengan sel dual. Mungkinkah dua sektor cermin, (simpul, sisi) dan (muka, ubin), masing-masing dengan fotonnya?

**[hitung]** Dengan insidensi muka–sisi dibuang, $\mathcal D(\mathbf q)$ punya tepat 2 nilai singular nol di 200 dari 200 titik acak zona Brillouin (kompleks utuh: 0), dan di dekat $\Gamma$ hanya dua cabang linear yang tersisa (utuh: empat). Jadi kedua sektor terpisah berisi pita datar dan moda skalar, bukan medan Dirac.

**Vonis [hitung, bukan uji pra-registrasi].** Kerucut Dirac memerlukan ketiga insidensi. Pilihan (b) tidak dapat diwujudkan sebagai dua sektor cermin di dalam satu kompleks; (b) berarti seluruh jalur $K_4$ gelap.

## 4. Yang diperiksa dan tidak lolos saringan

| target (slug) | alasan |
|---|---|
| `technicolor-physics`, `topcolor`, `composite-higgs-models` | butuh grup gauge non-abelian baru; hanya menambah cakupan |
| `seesaw-mechanism` | butuh massa Majorana; tak ada objek Idris yang cocok |
| `unparticle-physics` | sektor konformal tak-trivial; elektrodinamika tak bermassa dua Dirac bukan itu (muatannya tersaring logaritmik) |
| `stueckelberg-action`, `higgs-mechanism` | foton bermassa lewat skalar yang harus dipasang |
| `dual-superconductor-model` | relevan hanya bila foton kompak; dicatat sebagai pertanyaan terbuka untuk Q1 (kompak atau tidak) |
| `euler-heisenberg-lagrangian` | hanya menegaskan utang: fermion bermuatan tak bermassa memberi tak-linearan vakum besar |
| `neutrino-theory-of-light` | berstatus terbantah di atlas; peringatan untuk U-Spin-Statistik agar foton tidak dibaca sebagai pasangan fermion |
| `yukawa-model`, `dirac-sea` | sudah tercakup (V1; massa lewat skalar = bahan baru) |

## 5. Urutan yang diusulkan

1. **Q1, kerja baca** (Salmhofer–Seiler; rumusan Hamilton kopling kuat; satu makalah transisi tak-kompak), lalu rancangan uji kopling kuat pada kompleks $K_4$ dengan `Daftar_Periksa_PraRegistrasi_2026-12-17.md` (beku dua tahap; gerbang: model Schwinger kisi dan kompleks kubik).
2. **Q4, kerja baca**, karena menentukan apakah Q1 satu-satunya jalan massa.
3. **Q2** hanya bila Bapak memilih (b).
4. **Q3** ditunda sampai Q1 punya hasil.

**Akibat untuk keputusan (b) atau (c).** Q1 adalah jalan yang belum diuji untuk sumber massa. Ia tidak menyelesaikan soal kembar, jadi ia tidak menghapus keputusan itu; tetapi ia menentukan apa yang sebenarnya diputuskan. Saran saya: tunda (b)/(c) sampai uji kopling kuat selesai.

## 6. Batas telaah

- Entri atlas yang dipakai semuanya rintisan; syarat minimal berasal dari literatur.
- Sumber luar dibaca lewat abstrak atau cuplikan hasil telusur, bukan utuh. Angka batas Ackerman dkk. belum terbaca.
- Kecocokan "dua Dirac = satu medan Kähler–Dirac tereduksi" (Q4) dan "vakum kopling kuat = satu subkisi terisi" pada kompleks $K_4$ (Q1) adalah penilaian saya, belum dihitung.
- Literatur Q1 memakai kisi hiperkubik dan waktu Euklides; kompleks $K_4$ berwaktu kontinu dengan 20 orbital per sel. Angka $\beta_c$ tidak dapat dipindahkan begitu saja.
- Taksiran $0{,}24$ (Q2) hitungan tangan; taksiran ukuran rotasi polarisasi (Q3) tidak dicantumkan karena koefisien anomalinya belum dihitung.
- Nilai $\chi$ sudah terlihat, jadi uji tentang kopling terinduksi tidak dapat buta penuh.

## 7. Usul untuk atlas Unifisika

Enam entri yang layak ditambahkan karena menjadi tetangga terdekat jalur $K_4$: fermion Kähler–Dirac/*staggered*; elektrodinamika kisi kopling kuat; pembangkitan massa simetris; elektrodinamika aksion dan birefringen kosmik; foton gelap; materi gelap ber-$U(1)$ gelap.

## Rujukan (dibaca lewat abstrak atau cuplikan, 17 Des 2026)

1. M. Salmhofer, E. Seiler, *Commun. Math. Phys.* 139 (1991) 395.
2. arXiv:hep-lat/9301014 (kopling kuat, elektrodinamika kompak dan tak-kompak, fermion *staggered*, rumusan Hamilton); F. Berruto dkk., arXiv:hep-lat/9710066.
3. A. Kocić, arXiv:hep-lat/9209009; arXiv:hep-lat/9509037; M. Göckeler dkk., *Nucl. Phys. B* 334 (1990) 527; arXiv:hep-lat/9210015.
4. N. Butt, S. Catterall, A. Pradhan, G. C. Toga, arXiv:2101.01026; S. Catterall dkk., bahan Lattice 2023.
5. Y. Minami, E. Komatsu, arXiv:2011.11254; P. Diego-Palazuelos dkk., *Phys. Rev. Lett.* 128 (Planck PR4).
6. L. Ackerman, M. R. Buckley, S. M. Carroll, M. Kamionkowski, arXiv:0810.5126.
