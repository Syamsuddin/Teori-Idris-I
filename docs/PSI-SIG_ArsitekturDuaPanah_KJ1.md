# Arsitektur dua-panah dan vonis KJ1: panah ruang berteorema, panah waktu gugur pada pembawa difusif

*Dua hal dalam satu dokumen: (1) perumusan arsitektur variabel-antara yang disetujui pengguna
19 November 2026, dengan pernyataan gagal untuk tiap panah; (2) vonis uji pertama atas panah yang
belum berteorema. Pra-registrasi dibekukan sebelum data pertama dihitung (`prereg_KJ1.json`,
sha256 `fee3f6aa`), termasuk ramalan agen sendiri. Data: `KJ1_hasil.json`, `KJ1_kalibrasi.json`.
Tak satu pun dokumen-master diubah.*

![KJ1: vonis urutan kausal graf jejak]({{artifact:art_8b2aee37-9a2f-4923-9a38-3f0947d6dd4e}})

## 1. Mengapa variabel antara diperlukan — dan mengapa dua, bukan satu

Informasi sebagai konsep tidak punya isi numerik: tak ada arity, skala, maupun pangkat di
dalamnya. Maka tak ada teorema yang dapat memetakannya langsung ke sebuah bilangan, dan setiap
pemetaan semacam itu harus menyelundupkan bilangannya dari tempat lain. Audit neraca menemukan
gejalanya secara empiris berkali-kali — setiap rute yang mengklaim "informasi $\to4$" ternyata
menuliskan 4-nya di embedding, penalti, koefisien aksi, atau kotak sprinkling. Variabel antara
bukan tambalan atas kegagalan itu; ia sebabnya.

Keputusan kedua: **jangan cari satu variabel yang memberi 4.** Angka 4 bukan satu fakta melainkan
dua — tiga arah ruang, dan satu arah waktu berwatak berbeda. Kendala K7 yang program pegang
menuntut $3{+}1$ Lorentzian, bukan 4 isotropik, sehingga mencari satu bilangan justru mengaburkan
perbedaan yang ingin dijelaskan.

Arsitektur yang diadopsi:

| panah | variabel antara | teorema penghubung | status |
|---|---|---|---|
| ruang | $\beta_1$ (rank siklus bibit) | penutup abelian maksimal graf ber-$\beta_1{=}b$ adalah kristal $\mathbb{Z}^b$; $d_s=b$ | **berteorema**, terverifikasi $4\times10^{-4}$ |
| waktu | urutan parsial (bukan ruang metrik) | Hawking–King–McCarthy + Malament: bijeksi pemelihara-kausal antar ruang-waktu *distinguishing* adalah isometri konformal; + volume $\Rightarrow$ metrik penuh | **belum berteorema** pada konstruksi kita |

Panah kedua menarik karena tanda-Lorentzian tidak perlu dipasang: ia lahir dari fakta bahwa kita
**memulai dari urutan**, bukan dari ruang metrik — manifold Riemannian tak punya urutan kausal
alami, semua titiknya spacelike. Asimetri itu sendiri adalah tanda-tangannya.

### Aturan berhenti (agar tidak jadi regres)

$X$ sah sebagai titik berhenti bila ia **fakta kombinatorik diskret yang dapat dinyatakan tanpa
menyebut geometri**. $\beta_1=3$ memenuhi; "arity relasi $=2$" memenuhi; $\gamma_c=7{,}43$ tidak,
karena ia bilangan riil yang hanya bermakna relatif terhadap target yang diincar. Aturan ini juga
yang menggugurkan rute Heisenberg: $Q=4$ keluar dari teorema Bass–Guivarc'h yang benar, tetapi
"step-2 dengan dua generator" belum punya pembatas independen.

### Pernyataan gagal, dibekukan

- **Panah ruang gugur** bila ada graf tahan-kegagalan yang penutup abeliannya tidak berdimensi
  $\beta_1$.
- **Panah waktu gugur** bila struktur jejak tidak memberi urutan parsial yang memenuhi syarat
  yang dituntut HKM. Inilah yang diuji di bawah.

## 2. KJ1 — rancangan dan deviasi yang dinyatakan di muka

**Deviasi.** Paket data [D5–D8] makalah tidak tersedia pada saya. Graf jejak karena itu
**direkonstruksi** dari aturan yang makalah nyatakan (Uji 7: "setiap pelintasan mempertahankan
sisi yang dilewatinya"), bukan diambil dari data penulis. Vonis mengikat rekonstruksi.

**Lema-dulu, dicatat sebelum data.** Pembawa pertumbuhan adalah pejalan acak sederhana, sehingga
penyebarannya difusif ($r\sim\sqrt{t}$). Kerucut cahaya Lorentzian menuntut penyebaran balistik
($r\sim t$). Maka diramalkan: urutan terinduksi **tidak** manifold-like dan ketiga estimator akan
menyimpang.

**Metode.** Penutup abelian $K_4$ arus mod $M$ untuk $M=6,8,10,12$; pejalan acak benih 0; cuplikan
pada pengisian-sisi $50\%$, $80\%$, $95\%$. Urutan terinduksi: $x\prec y$ bila ada lintasan di graf
jejak dengan waktu-kunjungan-pertama menaik. Penutupan transitif eksak lewat bitset.

**Kalibrasi lebih dulu.** Ketiga estimator dijalankan pada sprinkling interval-Minkowski
$d=2,3,4,5$ dengan kode yang identik. Kalibrasi menangkap satu **kesalahan implementasi saya**:
versi pertama estimator titik-tengah memilih elemen yang menyeimbangkan kedua sub-interval, padahal
elemen seimbang bisa berada jauh dari sumbu dengan kedua sisi kecil; ia membaca $10{,}2$ untuk
$d{=}4$. Setelah kriterianya diperbaiki menjadi memaksimalkan sub-interval terkecil, ketiganya
memulihkan dimensi: $2{,}04$ / $3{,}02$ / $4{,}00$ / $5{,}29$ pada $n=2000$.

## 3. Bacaan 1 — pembeda titik

| | $M{=}6$ | $M{=}8$ | $M{=}10$ | $M{=}12$ |
|---|---|---|---|---|
| kembar penuh (kriteria beku) | $0{,}00\%$ | $0{,}00\%$ | $0{,}05\%$ | $0{,}00\%$ |
| berbagi masa-lalu | $23{,}7\%$ | $25{,}8\%$ | $24{,}3\%$ | $25{,}0\%$ |
| berbagi masa-depan | $18{,}9\%$ | $19{,}1\%$ | $19{,}1\%$ | $19{,}1\%$ |

**Kriteria beku (kembar penuh $<1\%$) LULUS**, dan fraksinya menurun dengan pengisian. Tetapi
kriteria yang saya bekukan adalah versi **lemah** — konjungsi. Syarat *distinguishing* HKM yang
harfiah menuntut past-distinguishing **dan** future-distinguishing masing-masing, dan keduanya
gagal pada seperempat serta seperlima elemen. Angka itu **tidak mengecil** dengan ukuran sistem,
jadi ia bukan artefak-batas.

Mekanismenya sederhana dan struktural: setiap simpul dikunjungi pertama kali dari satu simpul yang
lebih tua, sehingga dua simpul yang satu-satunya tetangga-lebih-tuanya sama memiliki himpunan
leluhur identik. Dengan derajat 3, satu simpul dapat menjadi "orang tua" bagi dua simpul semacam
itu. Ini bertahan sampai pengisian penuh.

## 4. Bacaan 2 — manifold-likeness: GUGUR

Pada pengisian $95\%$:

| $n$ | Myrheim–Meyer | rantai-terpanjang | titik-tengah | sebaran |
|---|---|---|---|---|
| 852 | $3{,}09$ | $1{,}29$ | $2{,}10$ | $1{,}80$ |
| 2.028 | $3{,}50$ | $1{,}45$ | $1{,}93$ | $2{,}05$ |
| 3.961 | $3{,}69$ | $1{,}28$ | $2{,}17$ | $2{,}41$ |
| 6.825 | $4{,}12$ | $1{,}47$ | $2{,}11$ | $2{,}65$ |

Kriteria beku: sebaran $>1{,}0$ berarti objek bukan manifold-like. Sebarannya $1{,}80$–$2{,}65$,
dan ia **melebar** dengan ukuran sistem — jadi bukan efek ukuran-hingga yang akan menghilang.
Vonis: **GUGUR**. Pengisian $50\%$ dan $80\%$ memberi gambar sama.

**Mekanismenya terbaca dari kombinasi angkanya.** Rantai-terpanjang membaca $\approx1{,}4$
(rantai sangat panjang relatif terhadap $n$) sementara Myrheim–Meyer membaca $\approx4$ (relasi
sangat jarang). Dalam urutan manifold-like keduanya tak bisa berlawanan seperti itu. Kombinasi
"rantai panjang + fraksi-urutan rendah" adalah tanda-tangan urutan **berserabut**: lintasan pejalan
itu sendiri membentuk rantai panjang, sedangkan simpul-simpul yang lahir pada waktu berdekatan
terletak berjauhan dan tak berelasi. Itu persis yang diharapkan dari pembawa difusif, sebagaimana
lema ramalkan.

Perhatikan juga Myrheim–Meyer naik $3{,}09\to4{,}12$ dengan $n$. Satu estimator saja, dibaca pada
ukuran terbesar, akan tampak mendukung $d{=}4$. Dua estimator lain menunjukkan itu kebetulan
persilangan, bukan dimensi. Ini contoh langsung dari konvensi program: dimensi dari satu estimator
adalah fatamorgana sampai estimator-silang setuju.

## 5. Apa yang gugur, dan apa yang tidak

**Gugur:** "urutan-lahir graf jejak dengan pembawa pejalan-acak" sebagai kandidat panah waktu.
Urutan itu dapat memisahkan titik dalam arti lemah, tetapi ia bukan urutan kausal manifold, dan
HKM tidak dapat diterapkan padanya.

**Tidak gugur:** arsitektur dua-panah itu sendiri, dan panah ruang. Yang gugur adalah satu
**pembawa**, bukan gagasan bahwa urutan parsial dapat memberi tanda-Lorentzian.

**Yang kita peroleh sebagai gantinya — syarat rancang yang konkret.** Panah waktu memerlukan
pembawa **balistik**, bukan difusif. Ini bukan nasihat kabur melainkan kendala yang dapat diperiksa
sebelum uji berikutnya dijalankan: ukur eksponen penyebaran $r\sim t^{1/z}$ dari aturan
pertumbuhan yang diusulkan; bila $z=2$, kerucutnya mustahil dan uji causal-set tak perlu
dijalankan. Setiap aturan pertumbuhan yang pembawanya pejalan acak akan gagal dengan cara yang
sama.

## 6. Konsekuensi untuk makalah PSI v1.0

Makalah tidak mengklaim struktur Lorentzian — §7.4 menyatakan terbuka. Jadi KJ1 tidak menggugurkan
klaim apa pun di dalamnya. Yang KJ1 tetapkan adalah **jarak yang masih harus ditempuh**: jam PSI VI
bukan sekadar "belum metrik Lorentz", melainkan dibangun di atas urutan yang secara terukur bukan
urutan kausal manifold. Menutup jarak itu memerlukan mengganti pembawa, bukan menyempurnakan
pembacaan jam.

Usulan untuk versi berikutnya: nyatakan di §7.4 bahwa pembawa difusif merupakan halangan
struktural bagi rute HKM, dengan eksponen penyebaran sebagai syarat-saring yang murah.

## 7. Batas keberlakuan

Vonis mengikat **rekonstruksi** aturan Uji 7, bukan data penulis; bila graf jejak penulis berbeda
secara material dari aturan yang naskahnya nyatakan, vonis ini tidak mengikatnya. Satu benih
pejalan ($0$) per $M$; empat ukuran $M=6$–$12$ ($n$ sampai $6.825$), jauh di bawah $M{=}48$ yang
makalah pakai — yang dipertaruhkan adalah tren sebaran terhadap $n$, dan tren itu melebar, bukan
menyempit. Definisi urutan ($x\prec y$ bila ada lintasan berwaktu-lahir menaik) adalah pilihan
saya; definisi lain mungkin memberi urutan lain, tetapi setiap definisi yang menghormati waktu-lahir
pejalan akan mewarisi watak difusifnya. Kalibrasi mengikat sprinkling interval-Minkowski pada
$n=2000$ dan $4000$; estimator titik-tengah menunjukkan bias naik ringan pada $d=5$ ($5{,}29$–$5{,}41$).
Teorema HKM dan Malament dipakai sebagai hasil-impor, tidak diturunkan ulang.
