# Ruang-Waktu dari Informasi: Perjalanan Teori Idris

*Narasi untuk pembaca setingkat mahasiswa S1 fisika. Semua angka di dokumen ini berasal dari
dokumen-master program dan dihitung-ulang saat penulisan; klaim yang **belum** terbukti ditandai
eksplisit. Bagian terpenting dari cerita ini justru bagian yang gagal.*

---

## 1. Pertanyaan pembuka

Fisika modern punya kebiasaan yang jarang dipertanyakan: kita selalu **mulai** dari ruang-waktu.
Tulis Lagrangian? Butuh manifold dulu. Kuantisasi medan? Butuh metrik dulu. Bahkan relativitas
umum, yang membuat geometri jadi dinamis, tetap mengandaikan *ada* geometri untuk didinamiskan.

Teori Idris bertanya kebalikannya: **bagaimana kalau ruang-waktu bukan panggung, melainkan
pertunjukan?** Bagaimana kalau yang benar-benar ada hanyalah **informasi** — pola perbedaan dan
hubungan — dan ruang, waktu, dimensi, bahkan tanda-minus di $ds^2 = -c^2dt^2 + dx^2$, semuanya
adalah *akibat* dari struktur informasi itu?

Ini bukan gagasan baru. John Wheeler menyebutnya "it from bit". Yang membedakan program ini adalah
komitmen metodologisnya: **setiap gagasan harus bisa gagal, dan kegagalannya harus dicatat.**

---

## 2. Empat pilar postulat

Seluruh program bertumpu pada empat pernyataan yang **tidak pernah diubah** sepanjang pengujian:

| pilar | isi | konsekuensi praktis |
|---|---|---|
| **P1** Primitif relasional | yang ada hanyalah **distingsi** (simpul) dan **relasi** (sisi) | tak ada "benda", hanya pola keterhubungan |
| **P2** Buta-latar | tak ada ruang/waktu/metrik yang diandaikan | menyelundupkan koordinat $=$ pelanggaran |
| **P3** Generatif $+$ kovarian | semesta $=$ proses tumbuh, tapi juga struktur utuh | observabel **tak boleh** bergantung urutan-tumbuh |
| **P4** Determinisme | aturan generatifnya deterministik | keacakan bersifat epistemik, bukan ontik |

Objek matematisnya sederhana secara mengejutkan: sebuah **graf** $G=(V,E)$. Simpul $=$ distingsi,
sisi $=$ satu bit relasi. Alat utamanya adalah **Laplacian ternormalisasi**
$$L_{\rm sym} = I - D^{-1/2} A D^{-1/2}$$
yang spektrumnya selalu berada di $[0,2]$. Dari operator inilah semua besaran geometris dibaca:
jarak, dimensi, kausalitas, bahkan kurvatur.

Kenapa Laplacian? Karena ia mengatur **difusi**. Dan cara panas menyebar di suatu ruang
"mengetahui" dimensi ruang itu: pada kisi $d$-dimensi, peluang-kembali sebuah pejalan-acak meluruh
seperti $p(t)\sim t^{-d/2}$. Balik logikanya, dan Anda punya alat ukur dimensi untuk objek yang
**tak punya** koordinat — persis apa yang P2 tuntut. Itulah **dimensi spektral** $d_s$.

---

## 3. Apa yang berhasil — dan mengapa itu bukan keberuntungan

Bagian ini penting karena mudah disalahpahami sebagai daftar kemenangan. Bukan. Ini daftar
**prediksi yang bisa gagal, dan belum gagal.**

**Batas Tsirelson jenuh eksak.** Ambil keadaan-terjerat yang lahir sebagai *eigenvektor* Laplacian
graf. Hitung besaran Bell $S$. Mekanika kuantum memberi batas $S \le 2\sqrt{2}\approx2{,}83$;
teori-teori "lebih kuat dari kuantum" (PR-box) bisa mencapai 4. Hasil pada **28.640 graf**: tak
satu pun melampaui $2\sqrt{2}$, dan batas itu **tercapai eksak**. Substrat graf memberi mekanika
kuantum yang *tepat* — tidak lebih lemah, tidak lebih kuat.

Yang menarik adalah *cara* ia lolos. Eigenvektor adalah sifat **global** graf. Jadi substratnya
deterministik (P4) tapi **non-lokal** — dan lokalitas-Bell gagal di level substrat. Pelanggaran
Bell muncul **tanpa** perlu superdeterminisme. Itu bukan tambalan; itu konsekuensi struktur.

**Gravitasi sebagai termodinamika informasi.** Relasi Jacobson $\delta U = T\delta S$ terverifikasi
dengan $R^2 = 0{,}999999$ sepanjang aliran-Ricci pada graf, dengan korelasi $(U,\kappa) = -1$ dan
entropi naik monoton. Persamaan Einstein muncul sebagai persamaan-keadaan, bukan aksioma.

**Tanda-minus sebagai nilai-eigen.** Ini yang paling saya hargai secara teknis. Signature
$(-{+}{+}{+})$ tidak dimasukkan tangan, melainkan **dibaca sebagai nilai-eigen** tensor-metrik
graf-terfoliasi: $(1,3)$ pada $99{,}3\%$ bulk, konsistensi-kerucut $|\cos| = 0{,}997$, dan
kontrol-Euclidean memberi $(0,4)$ pada $100\%$ — kontrol yang **harus** gagal, memang gagal.

**Enam kejenuhan eksak.** Bell, Jacobson, Heisenberg-IR $\hbar/2$, struktur-$\delta$ 4D,
kebutuhan-bariogenesis, dan relasi-Koide $Q{=}2/3$. Kejenuhan eksak lebih kuat daripada
kecocokan-angka, karena tak ada ruang untuk "hampir gagal".

---

## 4. Neraca yang jujur

Inilah bagian yang paling tidak biasa dari program ini, dan yang paling ingin saya tekankan kepada
pembaca muda:

| status | isi | jumlah |
|---|---|---|
| ✅ **LOLOS** | uji yang bisa gagal, belum gagal (termasuk 6 kejenuhan eksak) | **26** |
| ❌ **DIFALSIFIKASI** | hipotesis-internal **yang ditolak programnya sendiri** | **21** |
| ⏳ **AKTIF-BERISIKO** | belum tervonis; teori masih bisa jatuh di sini | **9** |
| — **BELUM DIUJI** | prediksi masa-depan ($+1$ sebagian-diuji) | **11** |

*(Cacah ini dihitung dari **kolom-status** setiap baris dokumen-master, bukan dari label
barisnya. Ini bukan detail teknis: dua entri yang semula ber-label "lolos" ternyata sudah
**direklasifikasi** setelah pengujian lebih lanjut — satu menjadi difalsifikasi, satu menjadi
masih-terbuka. Versi pertama narasi ini melaporkan 28 lolos karena saya mencocokkan label saja;
angkanya salah dan sudah diperbaiki.)*

Reklasifikasi itu sendiri layak diceritakan. Sebuah hipotesis tentang seleksi dimensi-4 lewat aksi
lokal pernah tercatat sebagai lolos. Lalu ia diuji pada rentang $N$ yang jauh lebih panjang
(sampai $24000$), dengan dua prediksi yang dibekukan lebih dulu — dan **keduanya gagal**: kopling
yang seharusnya tak bergantung ukuran ternyata melayang $-28\%$ secara monoton, dan eksponen yang
diprediksi $7/4$ tembus tanpa dataran. Entri itu **dipindahkan** dari kolom lolos ke kolom
difalsifikasi, dan rute penggantinya masuk sebagai uji yang masih terbuka.

Dua puluh satu hipotesis **ditolak oleh programnya sendiri** — sebanding dengan $26$ yang lolos. Bagi mahasiswa yang baru masuk dunia
riset, ini pelajaran penting: **program yang hanya melaporkan keberhasilan patut dicurigai.**
Rasio ditolak-terhadap-lolos yang sebanding adalah tanda sehat, bukan kelemahan. Kalau sebuah kerangka tak
pernah menolak gagasannya sendiri, kemungkinan besar ia tidak sedang diuji — ia sedang dipoles.

---

## 5. Krisis: ternyata graf generik bukan ruang-waktu

Di sinilah cerita berbelok, dan menjadi jauh lebih menarik.

Sebuah kritik-fondasi masuk dengan argumen tajam: pertumbuhan graf yang generik **tidak**
menghasilkan ruang-waktu. Ia menghasilkan **blob** (semua terhubung ke semua) atau **pohon**
(bercabang tanpa loop). Keduanya bukan manifold. Kritik itu memberi empat syarat yang wajib
dipenuhi aturan-tumbuh yang layak:

1. **Lokalitas** — makin banyak simpul, makin luas; bukan semua bertetangga dengan semua.
2. **Derajat terbatas** — tak boleh ada simpul-super yang tersambung ke ribuan lainnya.
3. **Siklus** — harus ada loop, bukan sekadar pohon.
4. **Kovarian urutan** — hasil sama entah simpul A atau B dibangun lebih dulu (ini P3-KV).

Audit terhadap mesin lama memberi hasil yang pahit: **lulus 1 dari 4.** Hanya syarat siklus.

Yang terjadi setelahnya adalah rangkaian diagnosis yang, menurut saya, adalah bagian terbaik dari
seluruh program — bukan karena berhasil, tapi karena setiap kegagalan **menamai mekanismenya.**

**Fase-blob ternyata punya empat akar independen**, bukan satu penyakit:

- **re-embedding periodik** — membuat graf jadi *small-world*, hub membengkak;
- **span-benih tetap** — koordinat selalu direntang oleh benih awal, jadi "ruang" tak pernah mengembang;
- **pemilihan-anchor berbasis derajat-kumulatif** — melanggar kovarian: tukar urutan dua kelahiran, topologinya berubah;
- **bentuk wilayah Euclidean** — dan ini akar terdalam, yang saya jelaskan sebentar lagi.

Sepanjang jalan, beberapa hasil yang tampak menjanjikan **gugur saat diuji-silang.** Pernah ada
sinyal dimensi $\sim3$ dari estimator Myrheim–Meyer pada arah-kausal graf — tampak seperti
"mendekati 4". Tapi estimator itu hanya sah bila objeknya *manifold-like*. Jadi tiga estimator
independen dijalankan, masing-masing dikalibrasi dulu pada objek berdimensi diketahui. Hasilnya:
ketiganya **bercabang**, dan cabangnya melebar dengan $N$. Angka $\sim3$ itu **fatamorgana** —
naik karena efek pengenceran, bukan karena dimensi.

Pelajaran yang berulang empat kali di program ini, dan layak dihafal: **kalibrasi estimator ke
ground-truth dulu, baru percaya angkanya.** Estimator yang sah untuk kisi belum tentu sah untuk
graf kausal.

---

## 6. Akar terdalam: mengapa kerucut cahaya, bukan bola

Ada satu tegangan yang memaksa penemuan paling elegan dalam rangkaian ini.

Sprinkling-Minkowski — titik-titik acak di ruang-waktu datar — **juga** punya arah kausal, dan ia
mencapai dimensi 4 dengan benar. Jadi "keberarahan" tak mungkin menjadi akar masalah. Bedanya apa?

Jawabannya: **bentuk wilayah tempat simpul-baru mencari leluhurnya.**

Bandingkan dua aturan yang **hanya** berbeda pada bentuk itu:

| aturan | wilayah | eksponen rantai $p_L$ |
|---|---|---|
| bola Euclidean, jari-jari tetap | tak membuka dengan waktu | $0{,}91$ |
| kerucut cahaya $|\Delta x| < c\Delta t$ | **membuka** dengan waktu | $0{,}22$ |

Kalibrasi manifold-4D memberi $\approx0{,}21$. Kerucut cocok; bola melonjak ke $0{,}91$ — rantai
tumbuh hampir linear terhadap $N$, yaitu **polimer terentang satu dimensi**, bukan ruang-waktu.

Intuisinya begini: bola berjari-jari tetap adalah wilayah yang **sama besar** kapan pun. Kerucut
cahaya **membesar** seiring $\Delta t$. Hanya wilayah yang membuka-dengan-waktu yang menghasilkan
lokalitas seperti manifold. **Struktur Lorentzian bukan hiasan — ia yang membuat geometri mungkin.**

---

## 7. Capaian terbaru: satu konstruksi, empat syarat

Setelah rangkaian diagnosis itu, dibangun satu aturan-tumbuh yang menyerang keempat akar sekaligus:

- posisi-lahir dari data **quenched** (ditetapkan di muka), bukan agregat-berjalan $\Rightarrow$ **kovarian terbukti sebagai teorema**;
- attachment lewat **kerucut cahaya**, bukan bola $\Rightarrow$ lokalitas;
- setiap simpul menyambung ke $k$ leluhur dengan **waktu-proper terkecil** — dan sebuah *mutual-cap*: sisi dipertahankan hanya bila **kedua ujung** saling me-rank $\le k$.

Yang terakhir memberi teorema satu baris: $\deg(v) \le k_{\rm in} + k_{\rm out} = 24$ untuk semua
simpul, semua $N$, **by construction**. Verifikasi: derajat-maksimum $22{,}3$–$24{,}0$ eksak dari
$N{=}600$ sampai $9600$ (bandingkan versi tanpa cap: $46 \to 76$ dan terus naik).

Dan yang tidak dijamin teorema, diukur: konektivitas **utuh** (satu komponen, tanpa tambalan)
meski $27$–$36\%$ sisi terpangkas, dan eksponen lokalitas $p_L = 0{,}197$ — tepat di pita manifold.

**Empat dari empat syarat, satu konstruksi** — dari titik awal yang lulus 1/4.

---

## 8. Dan sekarang, bagian yang harus dikatakan dengan jujur

Kalau narasi berhenti di bagian 7, ia akan menyesatkan. Ada tiga batas yang tidak boleh
disembunyikan.

**Pertama: dimensinya masih kita pasang.** Konstruksi 4/4 itu memenuhi semua syarat *di atas
kotak $\mathbb{R}^3$ yang kita sediakan sendiri*. Utang "mengapa 4 **lahir**" belum terbayar.

Percobaan paling serius untuk menutupnya — mengganti kotak dengan posisi dari **spektrum graf
masa-lalu** — **gagal**, dan gagal dengan dua cara sekaligus. Dimensi terukur ternyata sekadar
**menggemakan berapa banyak koordinat yang disediakan** ($\approx8$ untuk anggaran 4;
$\approx24$ untuk anggaran 8), dan lokalitas yang sudah dicapai **hilang**. Akarnya kini bernama:
mode-lunak Laplacian adalah objek **global**, bervariasi pada skala seluruh graf — sedangkan
geometri butuh informasi **lokal**. Kotak $\mathbb{R}^3$ ternyata diam-diam menyumbangkan
lokalitas yang selama ini kita dapat gratis tanpa menyadarinya.

**Kedua: kerucut cahaya juga dipasang.** Temuan bagian 6 menjawab "struktur apa yang
**diperlukan**", bukan "mengapa struktur itu **ada**". Capaian 4/4 dicapai di atas signature yang
diasumsikan.

**Ketiga: pengukuran terbaru memberi angka yang tidak nyaman.** Dimensi dari sektor
*konformal* — dihitung dari **urutan kausal saja**, tanpa jarak dan tanpa skala — memberi
$d_{MM} = 3{,}47$ pada konstruksi yang dimensinya **kita pasang sebagai 4**. Defisitnya $\sim0{,}5$,
jauh di atas derau $0{,}12$. Artinya orde-kausal yang dihasilkan mesin belum persis orde-Minkowski
4D. Ini caveat baru, dan sengaja dicatat, bukan diperhalus.

---

## 9. Perkembangan terakhir: mengubah bentuk utang

Ada satu hasil yang, meskipun bersyarat, mengubah lanskap pertanyaan.

Ternyata pertanyaan "mengapa 4?" dan "mengapa satu tanda-minus?" bisa disatukan lewat aljabar.
Pertimbangkan **subaljabar-genap** aljabar Clifford, $\mathrm{Cl}^0(p,q)$ — tempat grup
$\mathrm{Spin}(p,q)$ hidup. Dimensinya $2^{n-1}$ dengan $n = p+q$. Sekarang tanyakan: kapan ia
isomorfik dengan $M_2(\mathbb{C})$, aljabar matriks $2\times2$ kompleks yang berdimensi-real 8?

Jawabannya dihitung eksak, dan hasilnya sempit:
$$\{(p,q) : \mathrm{Cl}^0(p,q) \cong M_2(\mathbb{C})\} = \{(3,1),\ (1,3)\}$$

**Hanya signature Lorentzian, hanya empat dimensi.** Mekanismenya rapi: dimensi 8 memaksa $n{=}4$;
lalu pseudoskalar $\omega = \gamma_0\gamma_1\gamma_2\gamma_3$ bersifat sentral dengan
$\omega^2 = (-1)^q$. Kalau $\omega^2 = -1$ (yaitu $q$ ganjil), pusatnya menjadi $\mathbb{C}$ —
sebuah **lapangan**, yang tak punya idempoten non-trivial — sehingga aljabarnya **simple**, dan
Wedderburn memberi $M_2(\mathbb{C})$. Kalau $\omega^2 = +1$, maka $(1\pm\omega)/2$ adalah dua
idempoten yang **memecah** aljabar menjadi dua blok — dan Euclidean, split, anti-Euclidean semuanya
gugur di situ.

Jadi satu tanda-minus itu bukan pilihan: ia satu-satunya yang membuat pusat aljabar menjadi
lapangan.

**Tapi — dan ini syaratnya — premisnya belum diturunkan.** Bahwa substrat memang $M_2(\mathbb{C})$
adalah inferensi dari keharusan grup-gauge Model Standar, yang merupakan **masukan empiris**, bukan
konsekuensi postulat informasi. Dan ada rute-alternatif (aljabar Clifford penuh, bukan
subaljabar-genap) yang memberi $n{=}3$ — realisasi bersaing yang sah. Karena itu hasil ini disebut
**lema-bersyarat**, bukan teorema.

Nilainya bukan "signature terderivasi". Nilainya: **dua utang geometris berubah menjadi satu utang
aljabar** — "mengapa $M_2(\mathbb{C})$?" — dan pertanyaan aljabar itu berhingga serta bisa
diperiksa, sedangkan "turunkan dimensi dari dinamika" sudah tiga dekade buntu di banyak program.

---

## 10. Di mana kita sekarang

Kalau harus diringkas dalam satu paragraf untuk pembaca S1:

Teori Idris memulai dari postulat bahwa informasi adalah substrat, dan menuntut agar geometri
**muncul** darinya. Setelah puluhan uji, yang berdiri kokoh adalah **sektor kuantum**: mekanika
kuantum yang tepat (bukan lebih kuat), gravitasi sebagai termodinamika informasi, dan tanda-metrik
yang terbaca sebagai nilai-eigen pada graf terfoliasi. Yang **belum** berdiri adalah **kelahiran
dimensi**: kita sekarang punya aturan-tumbuh yang memenuhi keempat syarat geometri secara
simultan — capaian yang sebelumnya tak pernah tercapai — tetapi angka "3 ruang" masih dipasang
tangan, dan percobaan menggantinya dengan struktur intrinsik gagal secara terukur dan
terdiagnosis.

Utangnya, jujur saja, mungkin tidak akan lunas seluruhnya. Tidak ada satu pun program fondasi —
causal set, CDT, asymptotic safety, teori dawai — yang berhasil menurunkan tanda-metrik dari
sesuatu yang lebih primitif. Yang realistis dan tetap berharga adalah menutup lapis-lapis yang
bisa ditutup, dan **menyatakan dengan tegas di mana asumsi tambahan wajib masuk.** Hasil negatif
yang terbukti punya nilai fisis: ia memberi tahu di mana batas kerangka berada.

---

## 11. Tiga pelajaran metodologis

Bagi pembaca yang baru masuk riset, tiga hal ini mungkin lebih berguna daripada seluruh isi
teknis di atas:

1. **Bekukan prediksi sebelum melihat data.** Setiap serangan di program ini dimulai dengan
   pra-registrasi ber-hash: pernyataan, ambang, dan titik-gagal ditulis lebih dulu. Ketika sebuah
   prediksi gagal — dan beberapa memang gagal — ambangnya **tidak digeser**.
2. **Kalibrasi alat ukur ke jawaban yang sudah diketahui.** Empat kali dalam program ini,
   estimator yang tampak masuk akal ternyata tak mampu membedakan dimensi 3 dari 4 pada objek yang
   dimensinya kita ketahui. Tanpa gerbang-kalibrasi, keempatnya akan menghasilkan angka yang
   dilaporkan sebagai temuan.
3. **Hasil yang terlalu bersih adalah tersangka, bukan hadiah.** Ketika sebuah uji memberi angka
   nol sempurna, langkah berikutnya bukan merayakannya, melainkan memverifikasi bahwa alat ukurnya
   masih hidup — dengan menjalankannya pada kasus yang **harus** memberi angka bukan-nol.

Itu, pada akhirnya, adalah isi sebenarnya dari falsifiabilitas: bukan slogan, melainkan kebiasaan
kerja yang membuat Anda bisa mempercayai hasil Anda sendiri.
