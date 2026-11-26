# KMR1 — Apakah kemiringan diingat? Spektrum membacanya di jendela yang bergeser; $J$ menyimpannya bersama struktur lokasi generasi

*Protokol `analitik-matematis`. Pra-registrasi [prereg_KMR1.json]({{artifact:22c8f1b2-55d9-4c82-90e6-75fbbd61c33a}}) (sha256 `f3b069d7`, dibekukan 2026-10-31T14:35:56Z) dan bukti manual [KMR1_bukti.md]({{artifact:60e797dd-4c57-4758-8349-eb65533f7286}}) ditulis sebelum satu pun substrat dihitung. Data: [KMR1_hasil.json]({{artifact:3f4cf850-4383-4061-8371-6ba87993f522}}) (analisis beku), [KMR1_tambahan.json]({{artifact:b9c575e2-2a0a-4d5e-ad2a-e9147e532de5}}) (analisis tambahan yang TIDAK dibekukan; diberi label di setiap tempat), [KMR1_mentah.json]({{artifact:e7464306-14d8-4467-9745-26e302f00216}}) (30 realisasi). Induk: KMR0 ([KMR0_benih_K6.json]({{artifact:1d882931-7307-47ed-8eda-8346861e74f4}})) dan "postulat revisi makalah" ([catatan kunci]({{artifact:0cb49b75-30c5-484e-a826-044741acb87c}})). Tak satu pun dokumen-master diubah.*

![KMR1: kemiringan diingat, tetapi bukan sebagai angka universal]({{artifact:art_4c54cf46-f5fe-45a4-9ad3-72a12f08cdba}})

## 0. Vonis ringkas

| butir | kriteria beku | hasil | status |
|---|---|---|---|
| P-a (Anda): statistik spektrum melupakan $\varepsilon$ | $\langle r\rangle$ = LUPA pada suatu keluarga | $\langle r\rangle$ = INGAT di ketiga keluarga; kun $\gamma_r=-0{,}49$ $[-0{,}77;\ -0{,}22]$ | **gugur** pada $N=250$–$4000$ |
| P-b (Anda): $J$ mengingat $\varepsilon$ | $J$ = INGAT dan $C_J\geq0{,}8$ di jendela-baca | kun TAK-TERPUTUSKAN ($\gamma_J=0{,}08$ $[-0{,}15;\ 0{,}26]$); jendela-baca kosong; $C_J\leq0{,}6$ di semua keluarga | **tidak terpenuhi** |
| syarat gugur (Anda): $J$ juga lupa | $J$ = LUPA pada keluarga kun | tidak terjadi | **tidak terpicu** |
| lema KMR1-a (simetri eksak) | K1–K4 | semua lulus, tepat nol atau $\leq1{,}5\times10^{-17}$ | tegak |
| lema KMR1-b (respons linear) | (tersirat) | elastisitas kecil-$\varepsilon$ ($0{,}01\to0{,}02$) $0{,}997$–$1{,}005$ di semua realisasi di atas lantai; menyimpang di $\varepsilon\geq0{,}32$ | tegak pada kemiringan kecil (tambahan) |
| lema KMR1-c1 (lomba dua skala) | tanda $\gamma_r$ = tanda $(2p-\tfrac12)$ pada $\geq2$ dari 3 | 1 dari 3 | **gugur** |
| prediksi P-c (bola membeku) | $J$ INGAT dan $\lvert A_J(4000)/A_J(2000)-1\rvert<0{,}10$ | INGAT, rasio $1{,}000$ | lulus |
| prediksi P-d (pengenceran kun) | $A_J$ turun pada $\geq9/10$ **dan** $f_{\rm fase}$ turun | turun 9/10 ($p=0{,}0107$), tetapi $f_{\rm fase}$ tetap $0{,}222$ | **gugur** (hasil tegak, mekanisme salah) |
| prediksi P-e (bola dihaluskan) | $A_J$ turun pada $\geq9/10$ | 10/10 | lulus, mekanisme berbeda dari dugaan |

Jawaban untuk pertanyaan Anda: **kemiringan diingat, tetapi bukan sebagai angka yang universal.** Kedua prediksi Anda tidak cocok dengan data, masing-masing dengan cara berbeda. Spektrum tidak melupakan $\varepsilon$ secara menyeluruh; ia membaca $\varepsilon$ hanya di sekitar skala krosover $\varepsilon_c(N)$, dan skala itu bergeser turun saat substrat tumbuh. $J$ tidak melupakan $\varepsilon$ di keluarga utama, tetapi ia juga tidak membawanya sebagai angka yang dapat dibaca kembali: $J=a_1\varepsilon$ dengan koefisien $a_1$ yang bergantung pada struktur di sekitar lokasi generasi, dan bahkan tandanya berbeda antar-realisasi.

## 1. Apa yang diukur

**Operator.** $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_n$ dengan $K_n=D^{-1/2}KD^{-1/2}$ dan $K_{ij}=+1$ bila $i\sim j$ dan $i$ lahir lebih dulu. Setiap sisi berorientasi-lahir membawa fase seragam $\arctan\varepsilon$, jadi $\varepsilon$ adalah satu angka kemiringan (KMR0). Bentuk mentah R4c tanpa normalisasi tidak diuji: di sana fase sisi bergantung pada derajat, sehingga $\varepsilon$ bukan satu angka.

**Tiga keluarga, sepuluh realisasi masing-masing**, diamati pada $N=250,500,1000,2000,4000$:
1. *Akresi kun* (keluarga utama; mesin produksi, definisi arsip dengan vektor awal eigsh tetap): kecil-dunia, sumur menjadi hub.
2. *Bola kulit-demi-kulit* (`intrinsic_ball_3d`): interior membeku setelah muka-tumbuh lewat.
3. *Bola-permukaan dihaluskan* (`degree_bounded_sphere`): derajat terbatas, setiap langkah membelah sisi lama.

**Sumur generasi.** Tiga situs pada jarak graf 2 satu sama lain, dipilih pada $N=250$ dan dipertahankan (indeks sama) di semua $N$. $J$ dihitung dengan resep G-1 (komplemen Schur menembus bulk) pada dua energi di bawah pita.

**Definisi "ingat".** $R$ = sebaran antar-realisasi dari observabel dibagi kemiringan kurva rerata terhadap $\ln\varepsilon$. Satuannya *e-fold*: $R\leq1$ berarti satu realisasi menentukan $\varepsilon$ dalam faktor $e$ tanpa mengetahui struktur mikronya. Tren $\gamma$ = kemiringan $\ln R$ terhadap $\ln N$; LUPA bila batas bawah selang bootstrapnya $\geq0{,}15$, INGAT bila batas atasnya $\leq0{,}15$.

## 2. Lema yang ditulis lebih dulu

1. **KMR1-a [TERBUKTI-di-sini].** $\mathrm{spec}\ H$ terletak di $[-\varepsilon,2+\varepsilon]$. $H(-\varepsilon)=\overline{H(\varepsilon)}$, sehingga setiap statistik spektrum genap dalam $\varepsilon$ (spektrum buta tanda). $J(-\varepsilon)=-J(\varepsilon)$, $J(0)=0$, dan $J\equiv0$ untuk dua generasi.
2. **KMR1-b [TERBUKTI-di-sini].** Pada satu graf tetap, $J(\varepsilon)=a_1\varepsilon+O(\varepsilon^3)$ dengan $a_1$ generik tak-nol, lewat identitas $\det[M_u,M_d]=2iJ\Pi_u\Pi_d$ dan ekspansi Schur orde pertama.
3. **KMR1-c1 [BERSYARAT; bentuk krosover diasumsikan].** Bila $\varepsilon_c\sim N^{-p}$ dan sisi-GUE mendekat seperti $-\kappa/\Lambda$, maka $R_r\sim\varepsilon^2N^{2p-1/2}$: spektrum melupakan $\varepsilon$ bila dan hanya bila $p>1/4$.
4. **KMR1-c2 [BERSYARAT; Combes–Thomas diwarisi].** Bila lingkungan sumur membeku, $J$ konvergen dalam $N$, sehingga tidak ada lupa.

## 3. Kontrol

| kontrol | syarat beku | kun | bola | dihaluskan |
|---|---|---|---|---|
| K1 | $\lvert J(0)\rvert<10^{-14}$ | $0$ | $0$ | $0$ |
| K2 | $n{=}2$: $\lvert J\rvert<10^{-14}$ | $1{,}5\times10^{-17}$ | $1{,}9\times10^{-19}$ | $2{,}7\times10^{-18}$ |
| K3 | $J(-\varepsilon)=-J(\varepsilon)$, relatif $<10^{-8}$ | $0$ | $0$ | $0$ |
| K4 | $\mathrm{spec}\ H(-0{,}16)=\mathrm{spec}\ H(0{,}16)$, $<10^{-9}$ | $0$ | $0$ | $0$ |
| K5 | GOE $0{,}53\pm0{,}01$, GUE $0{,}60\pm0{,}01$ | GOE $0{,}536$, GUE $0{,}598$ (3 matriks $N{=}2000$; tak bergantung keluarga) | — | — |

Ketiga keluarga tersambung di semua $N$. Semua kontrol lulus sebelum vonis dibaca.

## 4. Sektor spektrum: jendela kepekaan yang bergeser

| keluarga | $\varepsilon_c(250)$ | $\varepsilon_c(4000)$ | $p$ [5–95%] | $\gamma_r$ [5–95%] | vonis $\langle r\rangle$ | $\gamma_J$ [5–95%] | vonis $J$ | vonis $J$ (energi sekunder) |
|---|---|---|---|---|---|---|---|---|
| akresi kun (utama) | $0{,}105$ | $0{,}019$ | $0{,}56$ $[0{,}38;\ 0{,}72]$ | $-0{,}492$ $[-0{,}766;\ -0{,}217]$ | **INGAT** | $0{,}080$ $[-0{,}154;\ 0{,}256]$ | **TAK-TERPUTUSKAN** | INGAT |
| bola kulit-demi-kulit | $0{,}051$ | $0{,}017$ | $0{,}42$ $[0{,}38;\ 0{,}47]$ | $-0{,}009$ $[-0{,}219;\ 0{,}088]$ | **INGAT** | $-0{,}002$ $[-0{,}004;\ -0{,}001]$ | **INGAT** | INGAT |
| bola-permukaan dihaluskan | $0{,}039$ | $0{,}012$ | $0{,}46$ $[0{,}40;\ 0{,}52]$ | $0{,}025$ $[-0{,}118;\ 0{,}141]$ | **INGAT** | $+\infty$ $[+\infty;\ +\infty]$ | **LUPA**† | LUPA† |

† Vonis ini bergantung pada perubahan metode kuantil bootstrap yang saya buat setelah hasil pertama terlihat (§7.3). Dengan interpolasi linear vonisnya TAK-TERPUTUSKAN, karena semua 2000 sampel bootstrap bernilai $\gamma=+\infty$ dan interpolasi $\infty-\infty$ memberi NaN.

**Vonis beku.** $\langle r\rangle$ INGAT di ketiga keluarga, jadi P-a gugur pada rentang yang diuji. Pada keluarga kun, $R_r$ di $\varepsilon=0{,}02$–$0{,}08$ turun dari $1{,}93$–$2{,}40$ ($N=250$) ke $0{,}24$–$0{,}53$ ($N=4000$).

**Mengapa (pembacaan pasca-hoc, bukan bagian kriteria beku).** Skala krosover menyusut cepat ($p=0{,}56$, $0{,}42$, $0{,}46$, semuanya $>1/4$). Kemiringan yang semula di bawah krosover justru makin terbaca saat krosover mendekatinya dan derau $\langle r\rangle$ menyusut. Kemiringan di atas krosover terlupa: pada $\varepsilon=0{,}16$, $\gamma_r=0{,}95$ (kun) dan $0{,}86$ (dihaluskan), sesuai tanda yang diramalkan lema c1 untuk sisi GUE. Median atas kemiringan yang memenuhi syarat-baca di $N=250$ didominasi kelompok pertama, sehingga vonis beku menjadi INGAT dan uji tanda lema c1 gugur (1 dari 3).

Konsekuensinya: spektrum adalah pembaca yang **bergantung ukuran**. Untuk kemiringan tetap dan $N$ yang terus tumbuh, krosover pada akhirnya akan melewatinya, kecuali penyusutan $\varepsilon_c$ berhenti. Ini ekstrapolasi di luar rentang uji, bukan hasil.

## 5. Sektor $J$: jejak yang nyata, koefisien yang tidak universal

**Vonis beku.** Keluarga kun TAK-TERPUTUSKAN pada energi primer ($R_J=1{,}52$–$2{,}23$ di $\varepsilon=0{,}04$, tanpa tren yang terputuskan) dan INGAT pada energi sekunder. Bola INGAT dengan $R_J=0{,}69$ konstan di semua $N$. Bola dihaluskan LUPA: sejak $N=2000$, $|J|$ jatuh di bawah lantai numerik $10^{-12}$.

**Keterbacaan.** Di keluarga kun, jendela-baca ($R_J\leq1$) kosong di semua $N$: satu realisasi menentukan $\varepsilon$ hanya dalam faktor $e^{2{,}0}\approx7$ (median atas $N$). Penyebabnya sebaran $\ln|a_1|$ antar-realisasi sebesar $1{,}51$ di $N=250$ dan $2{,}23$ di $N=4000$. Di bola sebarannya $0{,}70$ dan tetap.

**Tanda.** Koherensi tanda antar-realisasi $C_J$ berada di $0{,}0$–$0{,}6$ di semua keluarga. Untuk kemiringan yang sama, $J$ positif di sebagian realisasi dan negatif di sebagian lain. Di dalam satu realisasi, pembalikan $\varepsilon$ membalik $J$ secara eksak (K3), tetapi tanda $a_1$ ditentukan oleh susunan sumur, bukan oleh panah.

**Di dalam satu realisasi (TAMBAHAN, tidak dibekukan).**
- Respons linear berlaku pada kemiringan kecil: elastisitas dari $\varepsilon=0{,}01$ ke $0{,}02$ bernilai $0{,}997$–$1{,}005$ di semua realisasi di atas lantai (lema b). Pada $\varepsilon\geq0{,}32$ elastisitas menyimpang jauh dari 1 (rezim jenuh), sesuai sifat lema b sebagai pernyataan kecil-$\varepsilon$.
- *Kun:* median $a_1(4000)/a_1(250)=0{,}069$ (rentang $5{,}2\times10^{-4}$–$1{,}08$), berkorelasi dengan pertumbuhan derajat sumur ($10{,}3\to43{,}3$; $r=-0{,}55$ energi primer, $-0{,}80$ energi sekunder). Tanda $a_1$ berbalik di 2 dari 10 realisasi pada suatu $N$. Rentang linear menyempit dari $\varepsilon\approx0{,}32$ ke $0{,}16$.
- *Bola:* $a_1$ tetap hingga $1{,}001$; lema c2 tegak.
- *Dihaluskan:* jarak sumur tumbuh $2\to8{,}2$ karena penghalusan membelah sisi di antaranya, dan kopling efektif meluruh eksponensial. Ini pemutusan kopling, bukan pengenceran.

**Mekanisme P-d gugur.** Saya meramalkan pengenceran lewat menyusutnya fraksi tetangga-bersama pembawa fase ($f_{\rm fase}$). Hasil pengenceran terjadi (9/10, uji tanda $p=0{,}0107$), tetapi $f_{\rm fase}$ tetap $0{,}222$ di semua $N$. Penjelasan yang sesuai data adalah normalisasi derajat: kopling ternormalisasi per sisi $\propto1/\sqrt{d_id_j}$ melemah saat sumur menjadi hub.

## 6. Apa artinya untuk "sidik jari" dan P5

1. **Satu angka $\varepsilon$ tidak cukup untuk dibaca kembali.** $J=a_1(\text{struktur},N)\cdot\varepsilon$, dan $\lvert a_1\rvert$ terbesar dan terkecil di antara sepuluh realisasi kun berselisih faktor $43$ ($N=250$) sampai $745$ ($N=4000$). Sidik jari yang dapat dibaca menuntut $a_1$ universal; tak satu pun dari tiga keluarga memperlihatkannya.
2. **Tanda asimetri tidak ditetapkan oleh panah saja.** Di substrat ini, arah panah yang sama memberi tanda $J$ yang berbeda di realisasi berbeda ($C_J\leq0{,}6$). Bunyi G-1b, "tanda $J$ mengikuti orientasi panah-waktu", benar di dalam satu realisasi (K3, eksak) tetapi tidak antar-realisasi. Ini catatan batas untuk §4.34 makalah master, belum dijahit.
3. **Koreksi atas pernyataan saya di KMR0.** "Statistik spektrum melupakan besarnya" terlalu kuat pada rentang ini: spektrum hanya melupakan kemiringan di atas krosover. "Yang mungkin tetap ingat adalah $J$" hanya benar di dalam satu realisasi, dan hanya bila lingkungan sumur membeku.
4. **P5 tidak terdampak.** P5 menuntut asimetri awal ada, bukan bahwa besarnya terbaca. KMR1 justru menunjukkan apa yang kurang untuk membuat besarnya menjadi angka fisis: mekanisme yang menyeragamkan $a_1$.

## 7. Deviasi dan perbaikan implementasi

1. Variabel lingkungan `OPENBLAS_NUM_THREADS` diabaikan di sandbox ini (terukur tetap 8 utas), sehingga putaran pertama berjalan kelebihan utas. Utas lalu dipaksa lewat API OpenBLAS dan sisa job dijalankan ulang. Hasil numerik tidak bergantung jumlah utas.
2. Langkah $N=4000$ keluarga kun memakai penyelesai padat LAPACK, bukan `splu` seperti tertulis di pra-registrasi. Pada graf kecil-dunia, faktorisasi `splu` terisi hampir penuh dan butuh sekitar 1,5 jam per job. Kesetaraan diverifikasi lebih dulu pada $N=2000$: deviasi relatif maksimum $2{,}0\times10^{-12}$.
3. Kuantil bootstrap memakai peringkat terdekat, bukan interpolasi linear. Perubahan ini saya buat **setelah** hasil pertama terlihat. Alasannya: interpolasi mengubah sampel $\gamma=+\infty$ (kasus yang aturan beku sebut eksplisit) menjadi NaN. Satu-satunya vonis yang berubah: $J$ bola dihaluskan, dari TAK-TERPUTUSKAN menjadi LUPA. Semua vonis lain identik di kedua metode.
4. Fungsi `embed()` pada mesin kun mengandung satu perubahan yang tidak saya nyatakan di kode maupun pra-registrasi: vektor-eigen diurutkan ulang menurut nilai-eigen (`argsort`). Cek terpisah ([cek_urutan_eigsh.json]({{artifact:9d904c49-feba-4aef-b674-7167437ed347}})) menunjukkan eigsh sudah mengembalikan urutan menaik pada 270 dari 270 pemanggilan di sepuluh benih, jadi pengurutan ulang itu identitas dan graf identik dengan definisi arsip ditambah $v_0$ tetap.
5. $R$ dihitung tak-hingga bila kurang dari 8/10 realisasi di atas lantai pada $\varepsilon_{k-1}$, $\varepsilon_k$, atau $\varepsilon_{k+1}$, karena kemiringan memakai titik tetangga. Ini sedikit lebih ketat dari teks beku.
6. **Dua kelemahan rancangan saya, ditemukan setelah data dan tidak diubah:** (i) agregasi median atas kemiringan yang memenuhi syarat di $N=250$ mencampur sisi GOE dan sisi GUE (§4); (ii) $C_J$ antar-realisasi mengukur keuniversalan tanda, bukan memori di dalam satu realisasi (§5).

## 8. Batas-keberlakuan

- $N\leq4000$, sepuluh realisasi per keluarga, tiga aturan tumbuh. Tidak ada klaim untuk $N\to\infty$.
- Hanya operator ternormalisasi $K_n$; satu tripel sumur berjarak 2 per realisasi; dua energi Schur; satu set kedalaman sumur.
- Hanya $J$ yang diuji sebagai observabel ganjil-CP; asimetri barion dan birefringensi tidak disentuh.
- Pembacaan jendela-bergeser (§4) dan seluruh analisis di dalam satu realisasi (§5) bersifat pasca-hoc.
- Implementasi kun adalah definisi arsip sesi (dengan $v_0$ tetap dan pengurutan ulang yang terbukti identitas), bukan modul tifpy.

## 9. Langkah berikut yang dituntun data

Saksi kedua dari KMR0 kini punya syarat yang lebih tajam: ia harus memakai **koefisien mikro yang sama** dengan $J$, sehingga rasio keduanya membatalkan $a_1$ dan menjadi universal. Kandidat alami adalah besaran ganjil-CP kedua yang dihitung di situs generasi yang sama. Uji itu dapat gagal: bila rasio tersebut juga bervariasi antar-realisasi, kemiringan tidak meninggalkan angka yang dapat dibaca, hanya keberadaan dan tanda lokalnya.
