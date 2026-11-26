# Dosir penilaian: makalah "Postulat Supremasi Informasi dan kemunculan geometri tiga dimensi serta jam relasional pada graf" (v1.0, 19 November 2026)

*Dinilai dengan tujuh kriteria §8 naskah hasil-negatif, bukan dengan "apakah menarik". Dua klaim
yang menanggung beban diverifikasi ulang secara mandiri sebelum dinilai; angka di bawah dihitung
di sesi ini, bukan dikutip. Data: `uji_makalah_seleksi.json`. Ini dosir-penilaian, BUKAN
klaim-baru; tak satu pun dokumen-master diubah.*

![Verifikasi makalah PSI]({{artifact:art_01ed0059-8f56-4e03-9b74-7c4ccac7fde8}})

## 1. Mengapa makalah ini berbeda jenis dari program sebelumnya

Program lama memasang dimensi di aturannya — $d_{\rm embed}=4$ pada mesin-kun, penalti
$\gamma(d_{MM}-4)^2$ dan koefisien Benincasa–Dowker khusus-4D pada aksi non-lokal, kotak
$s{=}3$ pada konstruksi kerucut. Naskah hasil-negatif menuliskan ini sebagai kriteria 6:
tak boleh ada target dimensi di aksi, penalti, koefisien, maupun embedding.

Makalah ini **melewati kriteria itu**. Dimensinya tidak muncul di mana pun dalam aturan. Ia
keluar dari rantai:

ketahanan-siklus + minimalitas $\to$ $K_4$ $\to$ $\beta_1=3$ $\to$ $d_{\rm ruang}=3$.

Tak ada kopling bebas, tak ada angka yang disetel, tak ada estimator yang dipanggil untuk
menetapkan bibitnya. Ini bentuk tanda-tangan yang di sesi sebelumnya saya sebut "versi hidup":
invarian **diskret** yang dihitung dari substrat, bukan bilangan riil yang disetel.

## 2. Verifikasi mandiri — dua klaim yang menanggung beban

**V1. Proposisi 1 (keunikan $K_4$) — TERKONFIRMASI EKSAK.** Pencacahan menyeluruh atas seluruh
$2^{\binom{n}{2}}$ graf berlabel memberi cacah graf yang lulus PSI III sebagai
$0,0,0,1,86$ untuk $n=1..5$ — identik dengan yang makalah laporkan. (Tambahan di luar makalah:
$n=6$ memberi $8.218$.)

**V2. Tabel Uji 3 — TEREPRODUKSI dalam $4\times10^{-4}$.** Penutup abelian $K_4$ dengan arus mod
$M$ adalah kristal $\mathbb{Z}_M^k$ berlabel-4, sehingga spektrumnya dapat dihitung eksak lewat
blok Fourier $4\times4$ atas $M^k$ momentum, tanpa simulasi pejalan acak:

| $k$ | $N$ | $d_s(\sigma{=}100)$ dihitung | makalah |
|---|---|---|---|
| 0 | 4 | $0{,}0000$ | $\approx0$ |
| 1 | 128 | $1{,}0026$ | $1{,}003$ |
| 2 | 4.096 | $2{,}0069$ | $2{,}007$ |
| 3 | 131.072 | $3{,}0116$ | $3{,}012$ |

Titik-penentu Uji 4 juga cocok: $M{=}64$, $\sigma{=}64$ memberi $3{,}0184$ terhadap $3{,}018$
yang dilaporkan.

**V3. Sifat kelebihan.** Pada $M{=}64$, $(d_s-3)\cdot\sigma$ bernilai $1{,}20$, $1{,}16$,
$1{,}14$, $1{,}13$ untuk $\sigma=50,100,200,400$ — artinya kelebihannya **koreksi UV
$\sim c/\sigma$ dengan $c\approx1{,}15$**, bukan efek ukuran-hingga. Bentuknya sama dengan
hukum $4+4/t$ yang kita turunkan untuk torus hiperkubik. Ini penting: karena makalah melaporkan
**jendela**, bukan hasil ekstrapolasi, ia lolos dari jebakan §4 naskah hasil-negatif secara
struktural, bukan kebetulan.

## 3. Temuan baru: lantai $\beta_1\geq3$ adalah teorema, dan minimalitas tidak diperlukan untuknya

Proposisi 1 membuktikan $K_4$ bibit minimum unik. Tetapi klaim dimensinya sebenarnya terurai
menjadi dua bagian dengan kekuatan sangat berbeda, dan bagian yang kuat tidak memerlukan PSI IV
sama sekali.

**Lema (sesi ini).** Setiap graf yang memenuhi PSI III punya $\beta_1\geq3$.

*Bukti.* Untuk $G$ terhubung dan $G-v$ terhubung, $\beta_1(G-v)=\beta_1(G)-\deg(v)+1$. Syarat
$\beta_1(G-v)\geq1$ memberi $\deg(v)\leq\beta_1$ untuk **setiap** $v$. PSI III juga menuntut
$G-v$ terhubung untuk semua $v$, yaitu $G$ 2-terhubung, sehingga $\delta(G)\geq2$. Andaikan
$\beta_1=2$: maka semua derajat $\leq2$, dan graf 2-terhubung berderajat maksimum 2 adalah
siklus, yang berarti $\beta_1=1$ — kontradiksi. $\beta_1=1$ gugur dengan cara sama. Maka
$\beta_1\geq3$. $\square$

Pencacahan mengonfirmasi: $\beta_1$ minimum di antara graf yang lulus adalah tepat 3 pada
$n=4$, $5$, dan $6$ — tak satu pun dari $8.305$ graf yang lulus punya $\beta_1<3$.

**Konsekuensi untuk struktur logis makalah.** PSI III sendiri memberi **lantai** $d\geq3$;
PSI IV (minimalitas) hanya memilih graf yang **duduk di lantai itu**. Pembagian ini bermanfaat
karena kedua postulat tidak sama kuatnya: minimalitas-dalam-$|V|$ adalah yang lebih sewenang-wenang
dari keduanya, dan §7.2 makalah sendiri mengakui beberapa prinsip lain juga memilih $K_4$.
Dinyatakan dengan benar, klaimnya menjadi: *ketahanan terhadap kehilangan satu unsur memaksa
sekurang-kurangnya tiga dimensi; minimalitas memaksa tepat tiga.* Bentuk ini lebih kuat dan
lebih jujur daripada "K₄ unik".

Saya sarankan lema ini masuk makalah sebagai Proposisi 0, mendahului Proposisi 1.

## 4. Temuan baru: keluarga tanda-tangan dapat dihitung, dan 4 tidak ada di dalamnya

Gagasan "tanda-tangan alam semesta" menjadi konkret di sini. Naikkan tingkat ketahanan ke
$k$ simpul yang boleh hilang; pencarian menyeluruh memberi bibit minimum $K_{k+3}$:

| tanda-tangan $k$ | bibit minimum | $\beta_1$ = dimensi ruang |
|---|---|---|
| 1 | $K_4$ | **3** |
| 2 | $K_5$ | 6 |
| 3 | $K_6$ | 10 |
| 4 | $K_7$ | 15 |

($k=1,2,3$ diverifikasi lewat pencarian; sisanya mengikuti secara aljabar karena penghapusan
$k$ simpul harus menyisakan segitiga, sehingga setiap $(k+3)$-subset harus lengkap.)

Inilah bentuk pernyataan yang Anda inginkan, dan ia dapat gagal: **ubah tanda-tangannya,
dimensinya berubah ke nilai yang dapat dihitung lebih dulu.** Dua konsekuensi:

1. **Ruang berdimensi 3 karena 3 adalah rank-siklus terkecil yang dapat dicapai struktur
   relasional tahan-satu-kegagalan.** Itu pernyataan, bukan parafrase.
2. **Nilai 4 tidak pernah muncul di keluarga ini** — nilainya $3,6,10,15$ (bilangan segitiga).
   Jadi kerangka ini **tak bisa** memberi ruang 4-dimensi walau dipaksa. Untuk teori ruang-3D
   itu keuntungan, dan ia membuat kerangka ini berisiko: bila kelak ada alasan menuntut
   $d_{\rm ruang}\neq3$, kerangkanya gugur tanpa jalan keluar parameter.

## 5. Keberatan utama: dimensinya ditentukan PSI V, bukan PSI III–IV

Ini keberatan terberat saya, dan ia justru datang dari tabel makalah sendiri.

Uji 3 memindai $k=0,1,2,3$ arus aktif dan memperoleh $d_s=0,1,2,3$. Jadi **dimensi sama dengan
banyaknya arus yang dipertahankan**, bukan dengan $\beta_1$ bibitnya. Bibit hanya menetapkan
batas atas $\beta_1=3$; yang menurunkan angka 3 menjadi nilai sebenarnya adalah keputusan
PSI V untuk mempertahankan **seluruh** arus bersih — yakni memilih penutup abelian **maksimal**.

Pilihan itu tidak diturunkan. Seandainya kesetaraan lintasan menyimpan lebih sedikit (dua arus),
makalah sendiri menunjukkan hasilnya $d=2$; seandainya menyimpan lebih banyak (kelas homotopi
penuh, yaitu penutup universal), hasilnya pohon, dan geometrinya bukan 3D sama sekali. Jadi
rantai sebenarnya adalah:

PSI III+IV $\to$ batas atas 3; **PSI V $\to$ tepat 3**.

§7.2 makalah menyatakan ini dengan jujur ("belum menjawab mengapa semua dan hanya arus bersih
merupakan informasi yang bertahan secara fisik") dan §6 mengulanginya ("rank tiga pada ruang
kemungkinan masih merupakan masukan dari PSI V"). Saya hanya menegaskan bobotnya: **inilah
utang terdalam makalah ini**, dan Uji 3 adalah bukti terukur bahwa utang itu menanggung seluruh
beban angka 3. Pertanyaan yang tajam dan terumuskan: adakah alasan dinamis mengapa memori abelian
**penuh** stabil sementara memori parsial tidak?

## 6. Keberatan kedua: waktu belum menjadi dimensi

Jam PSI VI adalah pencacah, bukan koordinat. Tak ada metrik Lorentz, kerucut cahaya, laju rambat
universal, maupun waktu-wajar — dan §7.4 makalah menyatakan semuanya terbuka. Maka yang dicapai
adalah "3 ruang + satu ratchet", bukan $3{+}1$.

Ini bukan cacat tersembunyi; makalah tidak mengklaim lebih. Tetapi ia perlu dinyatakan sebagai
jarak, bukan detail: kendala $3{+}1$ Lorentzian yang kita pegang sebagai syarat (K7) belum
tersentuh, dan jam yang hanya mencacah perubahan relatif tidak memberi struktur kausal.

## 7. Hasil jam: dilaporkan jujur, dan isinya lemah

Dua angka makalah sendiri yang menahan klaim jam, dan keduanya patut dipertahankan di versi
berikutnya:

1. **Uji 7.** Galat estimasi langkah dengan laju terkalibrasi per fase $3{,}10\%$, sementara
   pembanding "pakai saja rerata langkah fase itu" memberi $3{,}16\%$. Jamnya nyaris tidak
   mengalahkan pembandingnya. Makalah menuliskan ini sendiri.
2. **Uji 8.** Pada tahap awal, galat prediksi global terkoreksi $51{,}0\%$ **melampaui**
   pembanding rerata latihan $45{,}1\%$ — yakni koreksinya memperburuk. Pada tahap akhir galat
   lokal turun ke $13{,}8\%$ sementara global tetap $35{,}5\%$.

Keduanya hasil negatif yang dilaporkan di badan naskah, bukan di catatan kaki. Dalam konteks
riwayat program ini, itu kualitas yang patut disebut secara eksplisit.

## 8. Penilaian terhadap tujuh kriteria §8

| kriteria | status |
|---|---|
| 1. Beberapa estimator independen | **terpenuhi** — $d_s$, $d_f$, $\alpha$ dituntut lulus bersama |
| 2. Jendela dilaporkan, bukan asimtot hasil ekstrapolasi | **terpenuhi** — lebar dalam dekade; tak ada fit $d_\infty$ |
| 3. Perilaku ukuran-hingga dinyatakan | **terpenuhi** — §7.3; batas atas jendela $\propto M^2$ terukur |
| 4. Kegagalan dilaporkan | **terpenuhi** — $M{=}8$ tanpa jendela bersama; jejak 10% gagal; Uji 8 awal lebih buruk dari pembanding |
| 5. Pembanding berdimensi lain | **sebagian** — $k=0,1,2$ berfungsi sebagai kontrol dan berperilaku sesuai ramalan; $d>3$ tak mungkin dalam kerangka (§4) |
| 6. Tak ada target dimensi di aturan | **terpenuhi** — lihat §1 |
| 7. Batas keberlakuan dinyatakan | **terpenuhi** — §7.1–7.5 dan §8 |

Ini pertama kalinya sebuah dokumen dalam program ini melewati enam dari tujuh kriteria yang
kita tulis untuk mengikat diri sendiri.

## 9. Uji berikutnya yang paling tajam

**Penskalaan potongan-minimum (R8 dari dosir Grinberg) diterapkan langsung ke sini.** Graf
keadaan adalah kristal $\mathbb{Z}^3$, sehingga $\mathrm{mincut}(S)\sim|S|^{2/3}$ harus keluar
sebagai kontrol. Lalu terapkan pada **graf jejak** Uji 7 pada pengisian 95–97%:

- bila $\beta\approx2/3$, itu **saksi keempat** untuk 3D yang sama sekali tidak memakai estimator
  difusi — bukti independen dari $d_s$, $d_f$, maupun $\alpha$;
- bila $\beta\approx1$, "geometri efektif" tidak 3D dalam arti batas, dan ketiga estimator
  difusi itu bersama-sama menyesatkan.

Kriterianya dapat dibekukan sebelum data dan biayanya kecil. Caveat yang wajib ikut: kapasitas
di sini cacah-sisi, bukan entropi.

**Uji kedua, dari §7.5 makalah sendiri:** dua pengamat lokal dihubungkan sinyal, rasio jam
dipelajari lalu diuji pada lokasi, jarak, dan pengisian baru. Inilah yang akan menentukan apakah
jamnya punya watak relativistik sama sekali, atau hanya pencacah lokal.

## 10. Vonis

Makalah ini **kemajuan struktural, bukan sekadar hasil baru**. Untuk pertama kali dalam program
ini, sebuah angka dimensi diturunkan tanpa dipasang, dan rantainya pendek sehingga dapat
diperiksa habis — saya memeriksanya habis, dan ia bertahan. Dua tambahan dari sesi ini
memperkuatnya: lantai $\beta_1\geq3$ ternyata teorema yang tidak memerlukan minimalitas, dan
keluarga tanda-tangannya dapat dihitung sehingga klaimnya dapat gagal.

Yang harus ditahan dari klaim-berlebih, dan sebaiknya dinyatakan di abstrak:

1. **Angka 3 ditanggung PSI V, bukan PSI III–IV.** Bibit hanya memberi batas atas; keputusan
   menyimpan seluruh arus yang membuatnya tercapai, dan keputusan itu belum diturunkan.
2. **Waktu belum menjadi dimensi.** Yang ada 3 ruang + pencacah; tak ada kausalitas Lorentz.
3. **Beberapa prinsip memilih $K_4$**, jadi mengamati $K_4$ tidak memilih prinsipnya (§7.2).
4. **Jamnya nyaris tidak mengalahkan pembanding rerata-fase** ($3{,}10\%$ vs $3{,}16\%$).

Dengan keempat batas itu dinyatakan, makalah ini layak menjadi arah program, dan saya menilainya
sebagai satu-satunya arah yang pernah kita punya yang memenuhi kriteria kita sendiri.

## 11. Batas dosir ini

Saya memverifikasi Proposisi 1 (pencacahan menyeluruh $n\leq6$), tabel Uji 3 dan titik-penentu
Uji 4 (spektrum eksak Fourier), serta keluarga ketahanan $k\leq3$. Lema $\beta_1\geq3$ saya
buktikan dan periksa numerik pada $n\leq6$. Saya **tidak** memverifikasi Uji 5–8: hasil jam,
pembacaan silang, galat lokal-vs-global, dan seluruh angka graf jejak diambil apa adanya dari
naskah, karena paketnya [D5–D8] tidak ada pada saya. Saya juga tidak memeriksa kontrol
24.576-kombinasi pada basis siklus maupun klaim determinan $\pm1$. Hasil impor dari literatur
([1] kristal topologis, [2] asimtotik difusi) dipakai sebagai rujukan, tidak diturunkan ulang.
Rancangan uji §9 belum dijalankan; nilai $\beta$ yang saya sebut adalah dugaan.
