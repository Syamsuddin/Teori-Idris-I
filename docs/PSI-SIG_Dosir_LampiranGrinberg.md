# Dosir penilaian: Lampiran Rujukan Matematis per Postulat (Grinberg 2025)

*Penilaian atas `Lampiran — Rujukan Matematis per Postulat.md` (3 November 2026). Buku sumber
diverifikasi: Grinberg, **An Introduction to Graph Theory**, arXiv:2308.04512v3, edisi 7 Juni 2025,
454 halaman — identifikasi dan versi di lampiran tepat, termasuk catatan bahwa berkas berjudul
"Advanced Graph Theory" memuat buku ini. Ini dosir-penilaian, BUKAN klaim-baru teori; tak ada
entri Daftar-Falsifikasi lahir dari sini, dan tak satu pun dokumen-master diubah.*

![Uji hiperkubus terhadap kriteria program]({{artifact:art_27812705-11d0-494f-8974-6ddca56387e6}})

## 1. Kriteria penilaian

Lampiran ini dinilai dengan kriteria §8 naskah hasil-negatif, bukan dengan "apakah menarik":
apakah ia **mengubah vonis**, **membayar utang**, atau **melahirkan pernyataan yang dapat gagal**.
Sitasi tidak dapat gagal, jadi nilainya harus datang dari tempat lain.

## 2. Verifikasi

Pemindaian seluruh 454 halaman mengonfirmasi tabel "yang tidak dimuat" hampir seluruhnya:
`spectrum`, `heat kernel`, `normalized Laplacian`, `Cheeger`, `expander`, `Ramanujan`, dan
`Perron` tidak muncul satu kali pun. Kata `spectral` muncul di tiga halaman, dan dua di antaranya
bukan materi: satu catatan kaki Spectral Mapping Theorem (hal. 273) dan satu entri pustaka
(hal. 448). Yang ketiga, hal. 274, adalah paragraf Grinberg sendiri yang menunjuk keluar:
ia menyebut studi matriks graf sebagai *spectral graph theory* dan tidak melanjutkannya.

**Satu koreksi, dan koreksi inilah yang membuat lampiran berguna.** Batas yang Anda tulis pada
R6 — "spektrum penuh tidak ada" — terlalu kuat. Pada **hal. 261** Grinberg menyatakan spektrum
Laplacian **lengkap** untuk satu keluarga: nilai-eigen $Q_n$ adalah $2k$ dengan multiplisitas
$\binom{n}{k}$, $k=0,\dots,n$. Keluarga itu persis keluarga R4. Artinya R4 bukan rujukan
struktural yang menunggu definisi dimensi dari kita — ia **dapat langsung diuji dengan estimator
yang sudah kita pakai**.

## 3. Hasil uji R4: hiperkubus bukan berdimensi $n$

$Q_n$ adalah $n$-reguler, sehingga $L_{\rm sym}$ bernilai-eigen $2k/n$ dan jejak panasnya tertutup:

$K(t)=(1+e^{-2t/n})^n$, sehingga $d_{\rm heat}(t)=4t/(e^{2t/n}+1)$.

Bentuk ini diverifikasi terhadap penjumlahan langsung atas spektrum untuk $n=4,10,20$. Tiga
konsekuensi, semuanya eksak:

1. **Tidak ada plateau.** $d_{\rm heat}$ adalah satu punuk: naik, memuncak, lalu turun ke nol.
   Tidak ada jendela tempat ia mendatar, sehingga tidak ada angka yang dapat dibaca sebagai
   "dimensi $Q_n$" dengan prosedur yang kita pakai untuk torus.
2. **Langit-langitnya $0{,}557n$.** Puncaknya di $2t/n=1{,}279$ bernilai $0{,}5569n$. Jadi
   $Q_n$ **tidak pernah** membaca $n$ pada $t$ berapa pun — bukan "kurang teliti", melainkan
   mustahil.
3. **Dalam jendela kita, pembacaannya $0{,}215n$.** Dengan $\lambda_1=2/n$ dan jendela
   $[0{,}12;0{,}45]/\lambda_1$, estimator memberi $0{,}2148n$: $Q_4$ terbaca $0{,}86$, dan
   membaca 4 memerlukan $n\approx19$ — yaitu setengah juta simpul untuk "4 bit".

Lebih menentukan lagi, $Q_n$ gugur pada **kriteria-1 program sendiri** (lokalitas): ia punya
$N=2^n$ simpul dengan diameter $n$, yakni $\mathrm{diam}=\log_2 N$. Itu tanda-tangan
*small-world* — persis alasan mesin-tumbuh kita sendiri difalsifikasi (B19: diameter datar 9–11),
dan jauh dari $\mathrm{diam}\sim N^{1/4}$ yang dituntut manifold-4D.

Jadi vonis R4: **intuisi "$n$ bit memberi $n$ dimensi" gugur**, diuji dengan alat kita sendiri
pada objek paling literal yang tersedia. Ini hasil yang berguna, tetapi negatif.

## 4. Penilaian per rujukan

| | isi | vonis |
|---|---|---|
| R1, R2, R3, R5 | definisi graf, isomorfisme, metrik lintasan, $C^k$ menghitung walk | **benar, dan itulah masalahnya** — lihat §5 |
| R4 | hiperkubus dan produk Kartesius | **gugur** sebagai rute dimensi (§3) |
| R6 | Laplacian, Matrix-Tree, vektor harmonik | benar; batasnya perlu dikoreksi (§2) |
| R7 | komponen kuat, sink component | **kosong untuk konstruksi kita** — lihat §6 |
| R8 | max-flow-min-cut, Menger | **satu-satunya yang dapat dijadikan uji** — lihat §7 |
| R9 | Ramsey $R(3,3)=6$ | benar, tetapi arah maknanya terbalik — lihat §8 |

## 5. Nilai sebenarnya R1–R3, R5: kebersihan sitasi

Rujukan-rujukan ini tepat, dan justru ketepatannya yang bernilai. Audit neraca kemarin menemukan
bahwa 14 dari 26 entri "lolos" adalah identitas matematis atau benar menurut konstruksi. Lampiran
ini, dari arah yang sama sekali berbeda, menunjuk persis bagian mana dari PSI yang berstatus
demikian: kalau Def. 2.1.1 **adalah** isi R1, maka "informasi = distingsi + relasi" bukan postulat
berisi-empiris melainkan definisi; kalau Def. 5.5.1 **adalah** isi R3, maka "metrik emergent"
adalah teorema buku teks, bukan temuan program.

Ini pengerasan, bukan pelemahan. Menyitasi Grinberg untuk R1–R3 dan R5 mencegah kita mengklaim
ulang matematika baku sebagai capaian — kegagalan yang persis terjadi di neraca. Sebagai
instrumen kejujuran, lampiran ini bernilai nyata dan saya sarankan dipakai.

Satu catatan tambahan untuk R2: Anda sudah menulis batasnya dengan benar (invariansi isomorfisme
syarat perlu, bukan cukup, untuk buta-latar ala relativitas umum). Tahan batas itu. Program pernah
tergelincir ke arah sebaliknya, dan kovarian-sejati memerlukan argumen terpisah.

## 6. R7 kosong untuk konstruksi kausal kita

"Sink component sebagai horizon" tidak dapat dipakai pada konstruksi kausal program, dan sebabnya
struktural: konstruksi-konstruksi itu DAG menurut konstruksi (urutan-lahir, kerucut-masa-lalu).
Dalam DAG **semua komponen kuat adalah simpul tunggal**, karena komponen kuat tak-trivial menuntut
siklus berarah. Maka "sink component" menyusut menjadi "simpul tanpa arc keluar", yaitu elemen
maksimal poset — lapisan terakhir, bukan horizon. Analoginya tidak salah; ia kosong di sini.

Agar R7 punya isi, program harus punya struktur berarah yang **bersiklus** — dan siklus berarah
dalam struktur kausal berarti kurva waktu-tertutup. Itu beban pembuktian yang jauh lebih berat
daripada yang disiratkan analogi horizon, dan sebaiknya dinyatakan begitu.

## 7. R8 satu-satunya yang dapat menjadi uji

Ini satu-satunya rujukan yang dapat diubah menjadi pernyataan yang bisa gagal, dan menurut saya
layak dijalankan.

**Gagasan.** Max-flow-min-cut memberi batas-sekat yang eksak: apa pun yang mengalir dari wilayah
$S$ ke komplemennya dibatasi kapasitas potongan minimum $\mathrm{mincut}(S)$. Itu bentuk diskret
dan terbukti dari "isi dibatasi batas". Pertanyaan hukum-luas menjadi pertanyaan penskalaan murni:

$\mathrm{mincut}(S)\sim |S|^{\beta}$ — hukum **luas** menuntut $\beta=(d-1)/d$, yaitu $0{,}75$
di $d=4$; $\beta=1$ berarti hukum **volume**, yaitu tak ada holografi.

**Mengapa ini bisa gagal, dan kemungkinan besar gagal.** Pada torus-4 harus keluar $0{,}75$
(kontrol). Pada graf *small-world* — yang mencakup mesin-kun (B19) dan $Q_n$ (§3) — potongan
tumbuh sebanding volume, sehingga $\beta\to1$. Jadi uji ini memilah dengan tajam, dan ramalan
saya adalah $\beta\approx1$ untuk setiap substrat generatif yang sudah kita punya. Bila benar,
klaim bernada holografik atau entropi-area di atas substrat ini gugur dengan satu angka, dan itu
hasil negatif yang bersih.

**Rancangan minimal.** Kontrol torus-4 ($\beta$ harus $0{,}75$) dan torus-2 ($0{,}5$); lalu
substrat program. Bola BFS berjari-jari menaik sebagai $S$, min-cut dihitung dengan max-flow baku.
Kriteria gagal dibekukan sebelum data: **lolos** bila $\beta$ substrat konsisten $(d-1)/d$ untuk
$d$ yang sama dengan bacaan dimensi spektralnya; **gugur** bila $\beta\geq0{,}9$. Satu sesi.

Catatan kejujuran yang wajib ikut: kapasitas di sini cacah-tepi, bukan entropi. Menyamakan
potongan-minimum dengan entropi memerlukan jembatan yang tidak ada di Grinberg maupun pada kita.
Jadi yang diuji adalah **penskalaan batas**, bukan hukum entropi — dan dokumen hasilnya harus
mengatakan itu, bukan menyebut dirinya uji holografi.

## 8. R9 bermakna terbalik — dan koreksi atas versi pertama dosir ini

Ramsey memang menunjukkan struktur muncul dari ukuran, dan sebagai motivasi itu menarik. Tetapi
struktur yang tak-terhindarkan dari ukuran adalah **struktur yang salah**: menurut teorema
Kleitman–Rothschild, poset acak generik yang besar berbentuk crumpled, bukan manifold. Itu Ramsey
yang bekerja melawan kita.

Entri A26 mengukur apa yang diperlukan untuk melawannya, dan hasilnya **positif**: aksi
Benincasa–Dowker ternyata cukup kuat, $|S_{BD}[\mathrm{KR}]|/N^2=0{,}247$ melampaui entropi-KR
$\ln2/4=0{,}173$, sehingga ada $\beta_c\approx0{,}70$ yang di atasnya $e^{-\beta S}$ menekan KR di
bawah entropinya — tanpa parameter bebas. (Koreksi: dalam versi pertama dosir ini saya membalik
arah A26, karena membaca kolom syarat-gagal sebagai hasil.)

Pelajaran yang benar karena itu lebih tajam, bukan lebih lemah: **keteraturan tidak gratis dari
ukuran, ia harus dibeli dengan dinamika** — dan A26 menunjukkan satu aksi tanpa parameter bebas
sanggup membelinya. Maka R9 sebaiknya tidak berdiri sendiri sebagai motivasi "keteraturan gratis";
bila dipakai, ia harus dipasangkan dengan Kleitman–Rothschild dan A26 dalam napas yang sama.

## 9. Vonis

Lampiran ini **nilai tambah nyata, tetapi bukan jenis yang dicarinya**. Ia tidak membayar satu pun
utang terbuka, tidak mengubah satu pun vonis di neraca, dan tidak melahirkan ramalan — kecuali
lewat R8, yang masih harus dijalankan. Nilainya ada di tiga tempat lain:

1. **Kebersihan sitasi** (R1–R3, R5): mencegah pengulangan kegagalan yang baru saja diaudit.
2. **Satu falsifikasi** (R4): intuisi "it from bit → dimensi" gugur, diuji eksak dengan alat kita.
3. **Satu kandidat uji** (R8): penskalaan min-cut, dengan kriteria gagal yang dapat dibekukan.

Dan satu peringatan. Lampiran sebaik ini membawa godaan khas: deretan "Formal" di kolom kekuatan
terbaca seperti fondasi yang mengokoh. Yang sebenarnya ia tunjukkan adalah **di mana batas isi
program berada** — bahwa lapisan yang paling kokoh justru lapisan yang bukan milik kita. Itu
diagnosis yang sama dengan audit neraca, dicapai lewat jalan yang sepenuhnya berbeda, dan
konvergensi dua jalan itulah temuan yang paling layak dicatat dari dokumen ini.

## 10. Batas dosir ini

Saya memverifikasi identitas buku, jumlah halaman, dan ketiadaan materi spektral dengan
pemindaian kata-kunci atas seluruh 454 halaman, serta membaca konteks setiap kecocokan. Saya
**tidak** memeriksa satu per satu nomor teorema dan halaman R1–R9 selain R4/R6 (hal. 261) dan
pemeriksaan hal. 273–274; untuk itu saya bergantung pada pernyataan Anda bahwa nomor sudah
dicocokkan dengan teks. Perhitungan $Q_n$ di §3 eksak dan mengikat $L_{\rm sym}$ dengan jendela
$[0{,}12;0{,}45]/\lambda_1$; dengan jendela lain angkanya berubah sesuai hukum konvensi di naskah
hasil-negatif, tetapi langit-langit $0{,}557n$ dan ketiadaan plateau tidak bergantung jendela.
Penskalaan min-cut §7 adalah **rancangan**, belum dijalankan; nilai $\beta$ yang saya sebut untuk
substrat program adalah dugaan, bukan hasil.
