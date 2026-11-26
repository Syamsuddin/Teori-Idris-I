KAJIAN TEORI IDRIS: DERIVASI, CONTOH PENYANGKAL, DAN PERBAIKAN FONDASI

Tanggal: 7 September 2026
Bahan utama: Teori_Idris_Rangkuman_Review.md, dokumen yang dilampirkan pengguna.
Jenis pekerjaan: audit matematis, pemeriksaan literatur primer, dan perhitungan diagnostik mandiri.

1. Hasil utama dan batas kajian

Masalah Teori Idris yang paling mendasar adalah belum tersedianya implikasi lengkap dari empat postulat menuju aljabar observabel, kausalitas, dimensi, dan dinamika fisik. Beberapa hasil dalam rangkuman benar sebagai pernyataan bersyarat. Sebagian kesimpulan lain lebih kuat daripada yang mengikuti dari premis tertulis.

Kajian ini menyelesaikan sejumlah persoalan pada tingkat matematis:

a. Memberikan konstruksi langsung bentuk Lorentz dari ruang Hermitian 2×2, beserta batas interpretasinya.
b. Membuktikan arah perubahan fraksi keterurutan akibat pemangkasan sisi kausal pada himpunan simpul tetap.
c. Membuktikan syarat pelestarian seluruh orde kausal melalui relasi cover.
d. Memberikan contoh penyangkal terhadap anggapan bahwa data quenched saja menjamin kovariansi urutan pembangunan.
e. Menunjukkan bahwa batas kapasitas simpul tidak menghasilkan batas derajat tanpa asumsi kemandirian saluran.
f. Memberikan contoh eksplisit bahwa kejenuhan Bell dan Heisenberg tidak mengikuti hanya dari informasi spektral dan komutator yang dicantumkan.

Yang belum diselesaikan adalah derivasi M₂(C) dari PSI, kemunculan manifold ruang-waktu dari aturan intrinsik, seleksi dimensi empat, persamaan Einstein lengkap, dinamika gauge, dan satu hasil aktual pengukuran.

Rangkuman yang diberikan bukan arsip reproduksi. Kode spectral_grow, HC-M, definisi seluruh observabel, bukti lengkap, pra-registrasi, dan data mentah tidak terlampir. Angka 26 LOLOS, 21 DIFALSIFIKASI, serta hasil numerik penelitian asal diperlakukan sebagai laporan penulis. Perhitungan dalam kajian ini merupakan diagnostik baru, bukan reproduksi hasil penelitian asal.

Klaim kebaruan juga perlu dipisahkan. Hubungan matriks Hermitian 2×2, SL(2,C), dan geometri Minkowski adalah matematika yang telah dikenal. Penerapannya di sini memperjelas struktur argumen Teori Idris, bukan penemuan hubungan tersebut.

2. Peta status setelah audit

| Klaim dalam rangkuman | Penilaian berdasarkan premis yang tersedia | Tindakan yang diperlukan |
| --- | --- | --- |
| Cl⁰(p,q) ≅ M₂(C) tepat untuk signature (3,1) dan (1,3) | Benar untuk aljabar Clifford real nondegenerat | Pertahankan sebagai teorema klasifikasi bersyarat pada pilihan Cl⁰ |
| K_skew antisimetrik memilih Cl⁰ Lorentzian | Tidak mengikuti dari antisimetrinya saja | Nyatakan ruang representasi, bentuk bilinear, dan aljabar yang dibangkitkan |
| Satu J² = −I memberi komutan U(1) saja | Salah tanpa pembatasan dimensi representasi | Ganti dengan komutan kompleks dan U(m) pada dimensi real 2m |
| Kapasitas lokal berhingga memaksa derajat O(1) | Tidak mengikuti tanpa biaya independen per sisi | Uji asumsi penyimpanan dan kemandirian saluran |
| Pemangkasan kausal menjelaskan d_MM turun dari 4 ke 3,47 | Tidak berlaku pada simpul dan normalisasi yang sama | Audit interval, penyebut, dan relasi tambahan |
| Data quenched menjamin kovariansi urutan tumbuh | Syarat tertulis tidak cukup | Ganti dengan komutasi pembaruan independen atau bukti ekuivarians yang tepat |
| Empat syarat graf membuktikan manifold 4D | Tidak cukup | Tambahkan kesetiaan orde-volume dan limit operator |
| Batas Tsirelson membuktikan QM lahir dari graf | Bergantung pada bagaimana probabilitas dan observabel dibangun | Audit struktur tensor, Born rule, dan pemilihan basis |
| Komutator menjamin ΔXΔP → ℏ/2 di IR | Hanya batas bawah yang langsung mengikuti | Buktikan keberadaan keluarga keadaan yang menjenuhkan |
| δU = TδS sepanjang satu aliran membuktikan Einstein | Bukti yang diringkas belum memenuhi syarat derivasi Jacobson | Bangun horizon lokal, fluks kalor, entropi luas, dan limit tensor |
| Tidak ada fungsional statis apa pun yang memilih d = 4 | Terlalu luas sebagaimana ditulis | Tetapkan kelas fungsional dan seluruh premis no-go |

Tabel ini tidak mengubah arsip penelitian asal. Jika bukti lengkap mengandung premis tambahan, status perlu diperiksa lagi terhadap premis tersebut.

3. Menata masalah aljabar dan signature

3.1 Bagian klasifikasi Clifford yang dapat dipertahankan

Ambil Cl(p,q) real dengan p generator berkuadrat +1 dan q generator berkuadrat −1. Asumsikan bentuk kuadratik nondegenerat. Jika

\[
\mathrm{Cl}^{0}(p,q)\cong M_2(\mathbb C),
\]

maka dimensi real memberi

\[
2^{p+q-1}=8,\qquad p+q=4.
\]

Untuk n = 4, pusat subaljabar genap dibangkitkan oleh 1 dan pseudoskalar ω. Karena

\[
\omega^2=(-1)^q,
\]

q ganjil menghasilkan pusat kompleks, sedangkan q genap menghasilkan dua idempoten pusat. Dengan semisimplicity aljabar Clifford nondegenerat, kasus pusat kompleks berdimensi real delapan adalah M₂(C).

Keterangan semisimplicity perlu dinyatakan. Untuk aljabar umum, pusat berupa lapangan belum cukup membuktikan simplicity. Dalam kelas Clifford nondegenerat, langkah tersebut sah karena struktur semisimplenya tersedia.

Hasil akhirnya sesuai rangkuman: hanya (p,q) = (3,1) atau (1,3). Ini mengklasifikasikan kemungkinan sesudah M₂(C) dan subaljabar genap dipilih. Ini belum menurunkan pilihan tersebut dari PSI.

3.2 Koreksi komutan struktur kompleks

Misalkan J bekerja pada ruang real V berdimensi 2m dan J² = −I. Menetapkan perkalian i melalui J menjadikan V ruang kompleks berdimensi m. Maka

\[
\{T\in\operatorname{End}_{\mathbb R}(V):TJ=JT\}
\cong M_m(\mathbb C).
\]

Komutan di GL(2m,R) adalah GL(m,C). Jika J ortogonal terhadap hasil kali dalam positif dan transformasi dibatasi ortogonal, komutannya U(m). U(1) hanya muncul untuk m = 1.

Akibatnya, satu J pada dimensi real empat sudah memiliki komutan ortogonal U(2), yang memuat SU(2). Pernyataan bahwa satu J selalu memberi U(1), sehingga SU(2) harus ditambahkan melalui postulat kuaternion terpisah, tidak sah tanpa spesifikasi representasi.

Struktur kuaternion tetap relevan. Pernyataan yang benar adalah bahwa relasi kuaternion memberikan representasi tertentu dari SU(2), bukan bahwa setiap kemunculan SU(2) mengharuskan postulat kuaternion independen pada substrat.

3.3 Mengapa K_skew tidak memilih signature

Kᵀ = −K pada ruang dengan hasil kali dalam Euclidean berarti K ∈ so(N), sehingga exp(sK) mempertahankan norma positif. Antisimetri itu sendiri tersedia pada semua N. Contoh matriks rotasi real 2×2 sudah memenuhi syarat tersebut tanpa ruang-waktu empat dimensi.

Untuk bentuk Lorentzian η, syarat generator yang tepat adalah

\[
K^T\eta+\eta K=0.
\]

Ini berbeda dari Kᵀ = −K. Sebutan bivektor memerlukan ruang vektor dan bentuk bilinear yang menjadi acuannya. Antisimetri sebuah matriks pada ruang simpul belum menentukan bahwa bivektor tersebut adalah bivektor ruang singgung fisik berdimensi empat.

Sebuah K tunggal juga tidak otomatis membangkitkan seluruh aljabar genap. Harus dijelaskan himpunan generatornya serta relasi antargenerator.

3.4 Jalur langsung: ruang Hermitian dan determinan

Asumsikan aljabar observabel lokal sudah M₂(C), dengan operasi adjoint biasa. Ruang elemen self-adjoint adalah

\[
\mathcal H_2=\{X\in M_2(\mathbb C):X=X^\dagger\}.
\]

Setiap elemennya mempunyai bentuk unik

\[
X=x^0I+x^1\sigma_1+x^2\sigma_2+x^3\sigma_3
=\begin{pmatrix}
x^0+x^3&x^1-i x^2\\
x^1+i x^2&x^0-x^3
\end{pmatrix},
\]

dengan semua x^μ real. Menghitung determinannya langsung menghasilkan

\[
\det X=(x^0)^2-(x^1)^2-(x^2)^2-(x^3)^2.
\]

Dengan demikian, ruang real berdimensi empat dan bentuk kuadratik bertanda (+,−,−,−) tersedia secara kanonik melalui determinan. Mengalikan bentuk itu dengan −1 mengubah konvensi signature tanpa mengubah kerucut nol.

Nilai eigen X adalah x⁰ ± |x|. Karena itu,

\[
X\succeq0\quad\Longleftrightarrow\quad x^0\ge|\boldsymbol{x}|.
\]

Kerucut matriks positif menjadi kerucut Lorentz masa depan secara aljabar. Untuk A ∈ SL(2,C), transformasi

\[
X\mapsto AXA^\dagger
\]

mempertahankan determinan dan kerucut tersebut. Kernel aksinya {I,−I}, sehingga menghasilkan double cover grup Lorentz proper orthochronous. Hubungan ini juga muncul dalam kajian primer representasi Lorentz dan pemfilteran keadaan kuantum. [Feng, Representation theory in the construction of free quantum field](https://arxiv.org/abs/2302.13808), [Verstraete, Dehaene, dan De Moor, Normal forms and entanglement measures](https://arxiv.org/abs/quant-ph/0105090).

Rute ini menghindari kebutuhan menjadikan argumen K_skew sebagai alasan tunggal memilih Cl⁰. Akan tetapi, hasilnya adalah geometri ruang matriks observabel. Belum ada identifikasi otomatis dengan geometri posisi kejadian.

Sebuah qubit ternormalisasi mempunyai Tr ρ = 1, sehingga hanya mempunyai tiga parameter real. Parameter keempat dalam H₂ berasal dari pelepasan normalisasi. Tr X belum merupakan waktu fisik. Transformasi uniter mempertahankan trace dan menghasilkan rotasi bola Bloch. Boost umum berasal dari transformasi SL(2,C) nonuniter, yang bukan evolusi reversibel deterministik biasa untuk seluruh keadaan qubit ternormalisasi.

Masih harus dibuktikan bahwa perbedaan kejadian fisik dipetakan ke H₂, kerucut positifnya sama dengan relasi sebab akibat, dan transformasi SL(2,C) berperan sebagai perubahan kerangka pengamat. Memilih determinan sebagai interval fisik juga merupakan jembatan interpretasi yang perlu dibenarkan. Adanya bentuk Lorentz dalam aljabar tidak menghapus bentuk positif lain seperti Tr(X²).

3.5 Apa yang benar-benar diberikan rekonstruksi kuantum

Masanes, Müller, Augusiak, dan Pérez-García menurunkan teori kuantum menggunakan reversibilitas kontinu, tomografi lokal, unit informasi universal, dan larangan pengodean simultan. Unit tersebut juga harus memiliki deskripsi keadaan berhingga, seluruh efek yang diizinkan secara matematis dapat diamati, serta interaksi reversibel antardua unit. Jadi, ringkasan tiga syarat dalam dokumen Idris belum memuat seluruh premis teoremanya. [Existence of an information unit as a postulate of quantum theory](https://arxiv.org/html/1208.0493v2).

Dalam Teori Idris, masing-masing premis itu perlu diturunkan dari aturan operasional pengamat atau dinyatakan sebagai asumsi tambahan. Untuk P4, statistik operasional dapat berasal dari ketidaktahuan tentang keadaan tersembunyi, tetapi ukuran probabilitas dan prosedur coarse-graining tetap harus diberikan. Mengutip rekonstruksi kuantum tidak dengan sendirinya menyediakan model deterministik tersebut.

Rantai pembuktian yang tepat adalah: PSI dan model pengamat, lalu verifikasi premis rekonstruksi, lalu aljabar qubit, lalu H₂ dan bentuk Lorentz, lalu identifikasi dengan kejadian dan limit ruang-waktu. Tiga bagian terakhir tidak boleh dilebur menjadi satu pernyataan emergensi.

4. Menyelesaikan pertanyaan kapasitas lokal

4.1 Kapasitas bukan jumlah tetangga

Sebuah pusat graf bintang menyimpan satu bit klasik B. Semua n daun terhubung untuk membaca bit B yang sama. Kapasitas pusat tetap satu bit, sedangkan derajatnya n. Karena informasi pada sisi-sisinya berkorelasi penuh, derajat tidak dibatasi oleh kapasitas satu bit.

Ini contoh penyangkal terhadap implikasi umum: kapasitas lokal berhingga berarti derajat graf berhingga secara seragam. Contoh itu tidak memakai penyalinan keadaan kuantum tak diketahui.

Jika sisi memuat bit independen yang disimpan pada sisi itu sendiri, kapasitas simpul juga belum membatasi jumlah sisi. Harus dinyatakan mengapa semua informasi sisi dibebankan pada memori simpul.

4.2 Batas yang sah dengan premis eksplisit

Asumsikan k sisi menyimpan k bit klasik independen dan seluruh kombinasi dapat dibedakan sempurna melalui keadaan lokal simpul. Ada 2ᵏ pesan berbeda. Jika dimensi Hilbert simpul D_v, diperlukan

\[
2^k\le D_v,\qquad k\le\lfloor\log_2D_v\rfloor.
\]

Versi aljabarnya: k port qubit independen memerlukan representasi faithful dari M₂(C)^{⊗k}, sehingga D_v sekurang-kurangnya 2ᵏ. Jika tiap sisi memerlukan b bit independen dan kapasitas C_v bit, batasnya kb ≤ C_v.

Derajat O(1) baru mengikuti jika C_v mempunyai batas seragam terhadap N, b mempunyai batas bawah positif, dan independensi serta penyimpanan lokal benar-benar berlaku. Kapasitas yang sekadar berhingga untuk setiap N masih mungkin tumbuh bersama N.

Untuk D_v = 2, batas k ≤ 1 berlaku pada model port independen ini. Ia bukan larangan sebuah qubit mempunyai banyak interaksi yang berbagi derajat kebebasan atau berlangsung pada waktu berbeda.

Jika 24 sisi HC-M dimaknai sebagai 24 port satu-bit independen yang tersimpan sekaligus pada simpul, diperlukan D_v ≥ 2²⁴. Jika simpul tetap satu qubit, interpretasi port tersebut harus dilepas. Pilihan ini ditentukan oleh definisi fisik sisi, bukan oleh kenyamanan mendapatkan cap 24.

5. Defisit dimensi HC-M dan teorema pemangkasan

5.1 Pernyataan yang dapat dibuktikan sekarang

Tetapkan himpunan kejadian V yang sama. Misalkan R₀ adalah orde kausal Minkowski pada V. Bangun sisi terarah E′ dengan syarat setiap sisi benar-benar berada dalam R₀. Definisikan R′ sebagai transitive closure E′.

Setiap lintasan E′ adalah rangkaian relasi dalam R₀. Karena R₀ transitif, ujung lintasan tersebut juga berelasi dalam R₀. Maka

\[
R'\subseteq R_0.
\]

Jika E′ diperoleh dengan memangkas E, hubungan yang lebih umum adalah TC(E′) ⊆ TC(E). Bukti ini eksak, tidak membutuhkan simulasi, ukuran besar, atau asumsi dimensi.

Untuk M simpul berbeda dengan himpunan dan normalisasi tetap, definisikan fraksi keterurutan

\[
r=\frac{2C_2}{M(M-1)},
\]

dengan C₂ jumlah pasangan berurutan x ≺ y. Dalam interval Alexandrov Minkowski dengan pengambilan sampel volume seragam dan jumlah titik tetap, peluang keterurutan pasangan adalah

\[
r(d)=\frac{\Gamma(d+1)\Gamma(d/2)}{2\Gamma(3d/2)}.
\]

Normalisasi lain, C₂/M², mendekati r/2 dan tidak boleh dipertukarkan. Nilai r(2)=0,5, r(3)=0,228571, dan r(4)=0,1. Pada cabang fisik d ≥ 1, fungsi ini menurun. Penggunaan fraksi keterurutan sebagai estimator dimensi dibahas dalam [Rideout, Dynamics of Causal Sets](https://arxiv.org/abs/gr-qc/0212064).

Maka estimator invers yang sama memenuhi

\[
r'\le r_0\quad\Longrightarrow\quad
\widehat d_{MM}(R')\ge\widehat d_{MM}(R_0).
\]

Perbandingan di kanan adalah dengan estimator pada sampel asal yang sama, bukan dengan angka 4 eksak. Sampel berhingga sendiri mempunyai fluktuasi.

5.2 Arti angka 3,47

Rumus di atas memberi r(3,47) = 0,155613, sekitar 55,6 persen lebih tinggi daripada nilai teoritis 4D sebesar 0,1. Jadi, jika sampel asal yang sama terkalibrasi dekat 4D, penghapusan sisi saja tidak menjelaskan penurunan estimator menjadi 3,47.

Ada beberapa penjelasan yang perlu dipisahkan secara operasional: interval dipilih kembali setelah pruning, titik yang terisolasi dikeluarkan, normalisasi atau penyertaan endpoint berubah, wilayah sampel bukan interval Alexandrov, kepadatan tidak seragam, atau ada relasi tambahan akibat symmetrization maupun konstruksi ulang. Under-connect pada V tetap tidak menghasilkan over-connect relatif R₀.

5.3 Mengapa memilih interval kembali mengubah kesimpulan

Ambil diamond empat titik dengan a ≺ x ≺ b dan a ≺ y ≺ b, sementara x dan y tidak saling berelasi. Closure awal memiliki lima dari enam pasangan, r₀ = 5/6.

Hapus sisi a→y dan y→b. Pada empat titik yang sama, fraksi turun menjadi 3/6. Tetapi interval hasil pruning antara a dan b sekarang hanya memuat a,x,b. Jika penyebut dihitung ulang untuk tiga titik itu, fraksinya menjadi 3/3 = 1.

Contoh kecil ini tidak dipakai untuk mengestimasi dimensi kontinu. Fungsinya membuktikan bahwa pemilihan ulang interval mampu membalik arah perubahan fraksi yang terukur. Karena itu, diagnosis defisit 3,47 harus dimulai dengan membekukan anggota interval.

5.4 Teorema relasi cover

Untuk poset berhingga, x ≺ y disebut cover apabila tidak ada z dengan x ≺ z ≺ y. Graf seluruh cover adalah diagram Hasse atau transitive reduction.

Jika E′ ⊆ R₀, maka TC(E′) = R₀ jika dan hanya jika E′ memuat semua cover R₀.

Bukti keharusan: jika cover x ≺ y hilang tetapi closure masih menghubungkannya, harus ada lintasan melalui titik perantara z. Itu bertentangan dengan definisi cover. Bukti kecukupan: pada poset berhingga, setiap pasangan berurutan dapat dihubungkan melalui rangkaian cover.

Akibatnya, bila derajat diagram Hasse pada simpul tertentu melampaui cap yang ditetapkan, seluruh orde tidak mungkin dipertahankan oleh graf pada simpul yang sama dan dengan cap tersebut. Menjaga konektivitas tak terarah saja tidak menutup persoalan ini. Mengizinkan titik bantu atau hanya menuntut kesetiaan pada skala besar mengubah premis dan perlu diuji terpisah.

5.5 Ketegangan derajat tetap dengan Lorentz

Teorema Bombelli, Henson, dan Sorkin melarang konstruksi graf nontrivial berderajat hingga yang dipilih secara terukur dan ekuivarian dari sprinkling Poisson di seluruh ruang Minkowski. Hasil tersebut tidak langsung memvonis simulasi HC-M pada wilayah berhingga. Wilayah berhingga membawa struktur batas yang dapat menyediakan arah istimewa. Tetapi keberhasilan cap pada kotak berhingga belum menjamin limit Lorentz yang bebas pengaruh batas. [Discreteness without symmetry breaking: a theorem](https://arxiv.org/html/gr-qc/0605006v1).

Perhitungan geometri memperlihatkan kesulitan aturan tetangga dengan waktu proper terkecil. Di interior kerucut masa depan 4D, tulis t = τ coshχ dan r = τ sinhχ. Elemen volume adalah

\[
dV=4\pi\tau^3\sinh^2\chi\,d\tau\,d\chi.
\]

Untuk 0 < τ < τ₀ tetapi χ tidak dibatasi, volumenya tak hingga. Dengan demikian, proper time kecil tidak sama dengan dekat dalam waktu koordinat atau dekat secara operasional. Pada sprinkling ruang penuh, tidak tersedia tetangga dengan jarak proper positif paling kecil. Kandidat hampir null yang jauh terus masuk ketika wilayah diperbesar.

Karena itu, uji berikutnya perlu mempertahankan sebuah wilayah pengamatan di tengah dan memperbesar wilayah luarnya pada kepadatan tetap. Ukur berapa banyak tetangga dan bobot operator di wilayah tengah yang berubah. Stabilitas terhadap perluasan domain merupakan pertanyaan berbeda dari menambah N pada kotak tetap.

5.6 Perbaikan objek yang diuji

Dalam causal set, lokal berhingga berarti setiap interval kausal berhingga mempunyai jumlah kejadian berhingga. Itu tidak berarti setiap kejadian mempunyai jumlah link kausal yang dibatasi konstan.

Saya mengusulkan agar relasi kausal dan jaringan komputasi diberi definisi berbeda jika keduanya memang menjalankan fungsi berbeda. Relasi kausal diuji terhadap orde dan volume. Jaringan komputasi dibatasi sumber daya dan diuji terhadap ketepatan observabel yang dihitung. Jika satu graf harus menjalankan kedua fungsi, hilangnya cover dan efek batas harus menjadi bagian eksplisit model.

Ini usulan arsitektur matematis, belum solusi emergensi. Pemisahan tersebut harus diturunkan dari atau ditambahkan pada postulat, bukan dianggap telah tersedia dalam PSI.

6. Memperbaiki kovariansi dan syarat manifold

6.1 Contoh penyangkal terhadap syarat quenched saja

Pakai empat tanda tetap s=0, a=2, b=3, c=1,1. Aturan: setiap titik baru menyambung ke titik terdahulu yang jaraknya paling dekat. Jarak-jarak itu dapat dipandang sebagai tabel relasional tetap. Aturan tidak menggunakan derajat berjalan atau agregat yang diperbarui.

Urutan s,a,b,c menghasilkan sisi sa, ab, ac. Urutan s,b,a,c menghasilkan sb, ba, ac. Graf pertama mempunyai urutan derajat (1,1,1,3), graf kedua (1,1,2,2). Keduanya tidak isomorfik.

Ini membatalkan syarat cukup umum bahwa attachment berdasarkan data quenched dan himpunan masa lalu saja menjamin kesamaan graf tak berlabel. Contoh tersebut bukan klaim bahwa HC-M persis menjalankan aturan ini. HC-M dapat memiliki syarat tambahan yang menyelamatkan kovariansi, tetapi syarat tambahan itu harus dituliskan.

Fraksi perubahan O(1/N) juga bukan kovariansi eksak. Perubahan pada sedikit simpul dapat mengubah konektivitas atau bottleneck. Rangkaian banyak pertukaran tidak otomatis mempunyai galat yang tetap kecil.

6.2 Bentuk syarat cukup yang lebih tepat

Definisikan urutan kausal kejadian. Untuk dua kejadian a,b yang independen secara kausal, pembaruan T_a dan T_b harus memenuhi

\[
T_aT_b(G)\cong T_bT_a(G),
\]

dengan isomorfisme yang konsisten pada data lama dan observabel. Jika syarat ini berlaku pada setiap keadaan yang terjangkau, hasil untuk seluruh linear extension dari poset kejadian yang sama tidak bergantung pada urutan penjadwalan. Buktinya: dua linear extension poset berhingga saling terhubung melalui pertukaran elemen bertetangga yang tak terbandingkan. Komutasi di setiap langkah mempertahankan hasil.

Kriteria itu menguji penjadwalan kejadian independen, bukan pertukaran sewenang-wenang dua kejadian yang mempunyai hubungan sebab akibat. Perbedaan ini juga diperlukan saat membandingkan kovariansi relabel, kovariansi pertumbuhan, dan simetri Lorentz. Ketiganya bukan konsep identik. Kajian primer dinamika pertumbuhan causal set menyatakan syarat kovariansi bersama struktur dinamika secara eksplisit. [Rideout dan Sorkin, A Classical Sequential Growth Dynamics for Causal Sets](https://arxiv.org/abs/gr-qc/9904062).

6.3 Empat syarat graf belum cukup

Keluarga siklus C_N mempunyai derajat dua, loop, diameter sebanding N, dan definisi intrinsik yang tidak bergantung pada nama simpul. Subdivisi sisi mana pun menghasilkan kelas isomorfisme C_{N+1}, sehingga pilihan urutan subdivisi tidak mengubah graf akhir tak berlabel pada N yang sama. Ia tidak memilih dimensi empat. Kisi pada berbagai dimensi juga menyediakan contoh geometri lokal dengan derajat terbatas.

Keberhasilan kerucut pada dua konstruksi yang dibandingkan dalam dokumen tidak membuktikan bahwa struktur Lorentz merupakan prasyarat bagi semua bentuk lokalitas. Kisi Euclidean adalah contoh lokalitas metrik yang sah. Yang mungkin ditunjukkan eksperimen tersebut adalah kebutuhan struktur kausal tertentu dalam kelas aturan tumbuh yang diuji.

Untuk kandidat ruang-waktu Lorentzian, kriteria tambahan yang diperlukan mencakup kesetiaan statistik interval kausal terhadap volume, kestabilan pada beberapa skala, kesesuaian orientasi dan propagasi, serta limit operator. Kesamaan satu atau dua estimator dimensi tidak membuktikan keberadaan manifold.

Pada HC-M, syarat siklus sesudah pemangkasan harus dihitung ulang. Untuk graf tak terarah, b₁ = |E| − |V| + jumlah komponen. Nilai ini menguji adanya siklus graf, bukan homologi manifold empat dimensi.

7. Menguji sektor kuantum dengan contoh eksplisit

7.1 Batas Tsirelson: apa yang diasumsikan

Jika suatu vektor graf dimasukkan ke ruang Hilbert bipartit, probabilitas dihitung dengan Born rule, dan pengukuran menggunakan observabel lokal Hermitian dengan A₀²=A₁²=B₀²=B₁²=I, operator CHSH adalah

\[
\mathcal B=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1).
\]

Perkalian aljabar langsung memberi

\[
\mathcal B^2=4I-[A_0,A_1]\otimes[B_0,B_1].
\]

Karena norma tiap komutator paling besar dua, norma B paling besar 2√2. Tidak ada properti khusus Laplacian graf yang diperlukan dalam bukti ini.

Artinya, jika prosedur penelitian telah memakai seluruh struktur tersebut, pengujian 28.640 graf memeriksa implementasi serta kelas keadaan yang dipilih. Hasil itu belum menjadi derivasi independen teori kuantum dari P1 sampai P4. Untuk memperoleh status derivasi, struktur probabilitas, tensor, observabel, dan aturan persiapan harus berasal dari aturan graf.

7.2 Satu graf, satu ruang eigen, dua nilai Bell

Untuk graf lengkap K₄,

\[
L_{\rm sym}=I-\frac{1}{3}(\mathbf1\mathbf1^T-I).
\]

Setiap vektor yang jumlah komponennya nol mempunyai eigenvalue 4/3. Dengan identifikasi basis (00,01,10,11), dua vektor berikut berada pada ruang eigen yang sama:

\[
u=\frac{1}{\sqrt2}(1,-1,0,0)^T
=|0\rangle\otimes|{-}\rangle,
\]

\[
v=\frac{1}{\sqrt2}(0,1,-1,0)^T
=\frac{|01\rangle-|10\rangle}{\sqrt2}.
\]

u adalah keadaan produk dengan CHSH maksimum 2. v adalah singlet dengan CHSH maksimum 2√2. Uji numerik lampiran memberikan residual eigen nol untuk keduanya.

Maka graf dan eigenvalue belum menentukan entanglement pada subruang degenerat. Diperlukan aturan persiapan yang memilih keadaan serta struktur subsistem yang menjelaskan tensor product. Bahkan untuk eigenvalue sederhana, arti pemisahan subsistem tetap membutuhkan definisi fisik.

Uji wajib berikutnya adalah memutar basis ortonormal dalam setiap subruang degenerat dan melakukan relabel simpul. Observabel yang diklaim intrinsik harus tetap terdefinisi secara kovarian terhadap perubahan representasi tersebut.

Eigenvektor global juga bukan bukti adanya pengaruh Bell nonlokal. Sebuah Hamiltonian lokal biasa memiliki eigenvektor global. Model deterministik yang dimaksud perlu memberikan fungsi hasil A(a,b,λ), B(a,b,λ), distribusi λ, dan penjelasan apakah distribusi itu independen dari pilihan pengukuran. Setelah itu barulah lokasi kegagalan asumsi Bell dan syarat no-signalling dapat ditentukan.

7.3 Komutator memberi batas, bukan kejenuhan

Andaikan X dan P self-adjoint memenuhi persamaan dalam dokumen:

\[
[X,P]=i\hbar(I-L_{\rm sym}).
\]

Ketaksamaan Robertson memberi

\[
\Delta X\,\Delta P\ge
\frac{\hbar}{2}|1-\langle L_{\rm sym}\rangle|.
\]

Ketika ekspektasi L mendekati nol, batas bawah mendekati ℏ/2. Produk ketidakpastian tidak harus mendekati batas itu. Kejenuhan memerlukan syarat keadaan tambahan, berupa ketergantungan linear antara (X−⟨X⟩)ψ dan (P−⟨P⟩)ψ dengan fase yang sesuai.

Contoh pada K₄: ambil ℏ=1, X=diag(0,1,3,7), S=I−L, serta P_ii=0 dan

\[
P_{ij}=\frac{iS_{ij}}{x_i-x_j},\qquad i\ne j.
\]

P Hermitian dan [X,P]=iS. Pada zero mode ψ=(1,1,1,1)/2, ekspektasi L adalah nol, tetapi

\[
\Delta X\Delta P=0{,}7666138138,
\]

bukan 0,5. Residual komutator numerik adalah 1,36×10⁻¹⁶. Contoh ini membatalkan inferensi kejenuhan dari komutator saja. Ia tidak membatalkan kemungkinan adanya keluarga operator dan keadaan khusus milik Teori Idris yang menjenuhkan limit tersebut.

7.4 Pemeriksaan trace dan kebocoran IR

Untuk graf sederhana tanpa self-loop dan tanpa simpul terisolasi, Tr L_sym = N. Maka Tr(I−L_sym)=0, sehingga komutator di atas tidak bertentangan dengan identitas Tr[X,P]=0 pada keseluruhan ruang. Mengklaim kontradiksi trace langsung pada rumus tersebut justru keliru.

Tetapi ada pembatasan yang lebih halus. Ambil proyektor Π pada m mode dengan 0≤λ≤ε<1. Jika X dan P keduanya mempertahankan subruang itu, maka trace komutator terbatasi harus nol. Sisi kanan memiliki trace

\[
i\hbar\sum_{a=1}^{m}(1-\lambda_a)\ne0.
\]

Jadi kedua operator tidak mungkin sekaligus tertutup pada subruang IR berhingga tersebut. Dengan Q=I−Π,

\[
\Pi[X,P]\Pi=[\Pi X\Pi,\Pi P\Pi]
+\Pi XQP\Pi-\Pi PQX\Pi.
\]

Suku yang menghubungkan IR dengan komplemennya harus menopang trace yang hilang. Ini memberi sasaran analitis konkret: ukur dan kendalikan suku tersebut dalam limit kontinu, bukan mengasumsikan subruang IR tertutup.

8. Operator, gravitasi, materi, dan batas klaim lainnya

8.1 Pilihan Laplacian

L_sym dapat dibenarkan sebagai representasi simetris random walk pada graf berbobot dengan ukuran simpul yang sesuai. Kesimetrian dan positivitasnya berguna. P1 sampai P4 saja tidak memilih bobot, ukuran simpul, waktu difusi, atau hubungan operator itu dengan energi.

Untuk conductance w_uv dan ukuran μ_v, keluarga operator yang juga intrinsik adalah

\[
(L_\mu f)(v)=\frac{1}{\mu_v}\sum_u w_{vu}[f(v)-f(u)].
\]

Memilih μ_v sama dengan derajat menghasilkan random-walk Laplacian, yang serupa dengan L_sym. Memilih ukuran lain mengubah proses difusi. Karena itu, ukuran fisik dan conductance harus menjadi bagian spesifikasi model.

Pada graf berhingga dengan c komponen, Tr exp(−tL) menuju c ketika t membesar, sehingga dimensi kalor menuju nol. Untuk melihat geometri diperlukan jendela antara skala diskret dan saturasi volume. Mengurangi zero mode tidak dengan sendirinya menghapus semua bias, karena sisa mode akhirnya didominasi gap. Kesesuaian beberapa ukuran N dan jendela skala tetap dibutuhkan.

Pada difusi yang memenuhi hukum penskalaan volume dan waktu lintasan, hubungan umum adalah d_s=2d_H/d_w. Kesamaan d_s=d_H memerlukan d_w=2. Jika graf adalah irisan spasial, target d_s dapat berupa tiga, sedangkan estimator kausal mengukur empat dimensi ruang-waktu. Jika graf mewakili keseluruhan kejadian, arti diffusion dimension perlu dirumuskan lagi. Karena itu, persyaratan semua estimator selalu sama tidak berlaku tanpa kesamaan objek dan rezim fisik.

8.2 Mengapa uji Jacobson belum menurunkan Einstein

Derivasi Jacobson memakai δQ=T dS pada semua horizon Rindler lokal, entropi sebanding luas, dan temperatur Unruh untuk pengamat dipercepat. δQ adalah fluks kalor melintasi horizon. Kecocokan δU=TδS sepanjang satu aliran Ricci graf belum menyediakan konstruksi tersebut. [Jacobson, Thermodynamics of Spacetime: The Einstein Equation of State](https://arxiv.org/abs/gr-qc/9504004).

Langkah yang masih dibutuhkan pada Idris adalah mendefinisikan horizon dan fluks energi intrinsik, menurunkan entropi luas beserta konstantanya, serta memperlihatkan bahwa limit persamaan tensor berlaku pada semua arah null. R² mendekati satu menguji satu relasi numerik sesuai definisi U,T,S yang dipakai. Ia tidak menggantikan langkah tersebut.

8.3 Batas rambat dan konstanta fisik

Batas Lieb–Robinson adalah batas penyebaran pengaruh untuk kelas Hamiltonian dengan syarat lokalitas dan norma interaksi. Batas tersebut tidak sendirinya menentukan kecepatan cahaya fisik yang sama untuk semua sektor.

Spektrum L juga belum menentukan dispersi energi. Misalnya, penetapan H∝L dan H∝√L menghasilkan perilaku IR berbeda pada graf yang sama. Diperlukan aturan dinamis yang memilih Hamiltonian, skala energi, dan konversi satuan. Rumus T=2/t, komutator berisi ℏ, atau klaim skala Planck harus dilengkapi definisi satuan dan sumber konstanta fisiknya.

8.4 Cacah mode bukan representasi materi

Untuk torus empat dimensi, jumlah bilangan Betti adalah 1+4+6+4+1=16. Angka ini belum mengidentifikasi spinor chiral kompleks berdimensi 16 dari SO(10). Dibutuhkan aksi generator grup, medan bilangan, multiplet, chirality, dan definisi coupling. Kesamaan dimensi ruang tidak membuktikan isomorfisme representasi fisik.

Pembatalan anomali harus diperiksa menggunakan representasi dan muatan fermion yang benar, termasuk anomali kubik dan campuran. Dualitas Hodge tanpa peta muatan belum cukup. Hubungan sin²θ_W=3/8 juga memerlukan normalisasi generator dan penjelasan skala energi, bukan langsung nilai pada sembarang skala pengukuran.

8.5 Massa tak degenerat tidak otomatis berarti T atau CP dilanggar

Ambil matriks massa real diagonal diag(m₁,m₂,m₃) dengan tiga massa berbeda. Dengan coupling lain dipilih real dan kompatibel, perbedaan massa itu tidak memerlukan pelanggaran CP. Jadi pernyataan universal tiga massa berbeda jika dan hanya jika T-broken tidak sah.

Pernyataan khusus H(g)=m₀I+gV memang memberi degenerasi saat g=0. Tetapi degenerasi tersebut berasal dari bentuk m₀I yang dipilih atau simetri internal tambahan, bukan dari pemulihan T saja. Untuk menjadikannya hasil Teori Idris, harus ditunjukkan mengapa seluruh sektor massa pada g=0 mempunyai simetri yang memaksa bentuk itu.

Demikian pula J=0 tidak secara umum berarti parameter panah waktu g=0. Sudut pencampuran nol, degenerasi, atau struktur fase tertentu juga menghilangkan invarian CP. Klaim iff perlu domain parameter yang dinyatakan eksplisit.

8.6 Antisimetri bukan hukum panah waktu

Jika evolusi real adalah dz/ds=Kz dengan Kᵀ=−K, maka d(zᵀz)/ds=0. Tidak ada peningkatan energi atau entropi yang mengikuti hanya dari antisimetri. Parameter evolusi, fungsi yang monoton, coarse-graining, dan kondisi batas harus disediakan.

Pada sistem deterministik berhingga, orbit akhirnya berulang. Fungsi yang tidak menurun di seluruh orbit harus konstan pada siklus. Pertumbuhan jumlah simpul tanpa batas atau coarse-graining dapat mengubah premis itu. Pilihan tersebut perlu dinyatakan sebelum menyebut dE/dτ≥0 sebagai panah waktu universal.

8.7 Klaim no-go statis harus dibatasi

Enam keluarga fungsional yang gagal tidak membuktikan kegagalan semua fungsional statis. Secara formal, jika estimator intrinsik d̂(G) telah didefinisikan, fungsional F(G)=[d̂(G)−4]² memilih target 4 jika minimum nol tersedia dalam kelas graf yang diuji.

F tersebut memasukkan target empat dan tidak menjelaskan asal dimensinya. Namun, keberadaannya cukup menunjukkan bahwa larangan terhadap semua fungsional statis terlalu luas. Jika maksud teorema adalah melarang seleksi tanpa target dimensi, tanpa penyetelan, atau dalam kelas lokal tertentu, pembatasan tersebut harus ditulis dalam hipotesis formal.

Demikian juga kegagalan tiga calon aturan lokal hanya memfalsifikasi keluarga yang telah didefinisikan dan diuji. Ia tidak membuktikan bahwa seluruh mekanisme intrinsik pembentukan dimensi mustahil.

8.8 Klaim yang memerlukan data dan rumus asal

Relasi CMB n_s=5−d_s, parameter energi gelap, dispersi GRB, Koide, jumlah generasi, serta hierarki massa belum dapat diperiksa dari label dan angka ringkas saja. Harus tersedia peta dari substrat menuju observabel, likelihood atau ketidakpastian data, parameter yang dipasang, dan definisi titik gagal.

Mencocokkan suatu identitas aljabar dan membuat prediksi pengamatan independen adalah dua jenis hasil berbeda. Keduanya perlu dihitung dalam kategori terpisah. Banyaknya hasil gagal juga bukan ukuran kuantitatif kebenaran teori. Yang menentukan adalah keabsahan argumen, kualitas pengujian, dan daya prediksi yang membedakan model.

9. Hasil perhitungan mandiri yang telah dijalankan

Seluruh hasil berikut berasal dari skrip pada lampiran. Python 3.12.13, NumPy 2.3.5, SciPy 1.17.0. Seed kontrol kausal 20260907. Ini bukan pra-registrasi eksternal dan bukan pengulangan dataset penulis.

9.1 Identitas dan contoh penyangkal

| Pemeriksaan | Hasil |
| --- | --- |
| det X untuk empat koordinat x=(2.0, 0.3, -0.4, 0.7), memakai titik desimal | 3,2600000000 |
| Bentuk Minkowski pada koordinat yang sama | 3,2600000000 |
| Selisih determinan setelah boost rapiditas 0,6 | 5,19×10⁻¹⁷ |
| K₄, keadaan produk u, residual eigen | 0 |
| K₄, keadaan produk u, CHSH maksimum | 2,0000000000 |
| K₄, singlet v, residual eigen | 0 |
| K₄, singlet v, CHSH maksimum | 2,8284271247 |
| Komutator X,P pada K₄, residual | 1,36×10⁻¹⁶ |
| Produk ketidakpastian pada zero mode, ℏ=1 | 0,7666138138 |
| Graf dari dua urutan data quenched | Tidak isomorfik, urutan derajat berbeda |

9.2 Kontrol kausal berhingga

Sampel titik seragam di dalam interval Alexandrov Minkowski 4D, dikondisikan pada N tetap. Koordinat digunakan sebagai ground truth kalibrasi. Untuk setiap titik, dipilih paling banyak k leluhur dan k penerus berdasarkan τ² positif terkecil dari seluruh pasangan kausal. Sisi dipertahankan hanya jika terpilih oleh kedua ujung. Closure dihitung setelah itu, dengan seluruh titik awal tetap dihitung.

Konstruksi ini mengikuti gagasan pemangkasan mutual τ², tetapi tidak diklaim identik dengan HC-M. Bentuk domainnya interval Alexandrov, sedangkan rincian domain, kandidat, tie-break, dan kode HC-M asli tidak tersedia. Karena itu, perbedaan konektivitas bukan falsifikasi langsung terhadap laporan HC-M.

| N | k tiap arah | d_MM orde asli | d_MM closure terpangkas | Relasi asli yang bertahan | Komponen tak terarah | Derajat maksimum | b₁ graf |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 400 | 4 | 3,8964 | 6,0752 | 15,32% | 45 | 7 | 222 |
| 400 | 12 | 3,8964 | 4,5456 | 57,71% | 20 | 18 | 1263 |
| 800 | 4 | 3,9640 | 6,7988 | 8,57% | 69 | 8 | 449 |
| 800 | 12 | 3,9640 | 4,8364 | 47,61% | 27 | 18 | 2764 |
| 1600 | 4 | 3,9680 | 7,5364 | 4,46% | 121 | 8 | 944 |
| 1600 | 12 | 3,9680 | 5,1827 | 35,43% | 28 | 20 | 5880 |

Jumlah relasi positif palsu terhadap orde Minkowski adalah nol pada keenam kontrol. Semua estimator setelah pemangkasan meningkat, sesuai teorema. Angka d_MM yang besar setelah pruning hanyalah output estimator pada graf yang telah berubah. Ia tidak membuktikan terbentuknya manifold berdimensi enam atau tujuh.

Satu seed dan tiga N cukup sebagai contoh diagnostik arah ketaksamaan, bukan untuk menetapkan eksponen universal atau ketidakpastian model. Kestabilan dimensi dan konektivitas HC-M sendiri harus diuji menggunakan kode asal.

10. Program perbaikan yang konkret

10.1 Prioritas pertama: audit relasi HC-M

Masukan yang dibutuhkan adalah daftar kejadian dengan koordinat kalibrasinya, relasi kandidat, sisi sebelum dan sesudah cap, fungsi pembentukan interval, dan aturan normalisasi MM.

Jalankan urutan berikut pada satu sampel yang dibekukan:

a. Bangun R₀ langsung dari kondisi kausal ground truth.
b. Hitung R′ dari closure sisi hasil model tanpa menghapus simpul mana pun.
c. Catat FP = |R′\R₀| dan FN = |R₀\R′|, lalu normalisasikan secara terpisah.
d. Hitung estimator pada interval ground truth yang sama untuk kedua relasi.
e. Baru setelah itu hitung versi interval yang dipilih ulang dan laporkan selisihnya.
f. Hitung cover yang hilang, jumlah komponen, ukuran komponen terbesar, dan b₁ setelah pruning.
g. Ulangi perluasan domain pada kepadatan tetap, terpisah dari uji menaikkan kepadatan pada domain tetap.

Gerbang matematis tidak membutuhkan toleransi statistik: jika setiap sisi adalah relasi R₀ tetapi FP>0, terdapat kesalahan konstruksi atau perhitungan. Jika pada V yang sama diperoleh r′>r₀, definisi atau implementasi hitungan tidak konsisten. Kedua syarat itu harus diperiksa sebelum menafsirkan dimensi.

Ambang kesetiaan manifold pada skala meso belum ditetapkan dalam kajian ini. Ambang tersebut harus ditentukan dari kontrol D=2,3,4,5, ukuran interval, dan beberapa seed, lalu dibekukan sebelum menguji hasil generator intrinsik.

10.2 Prioritas kedua: definisi operasional unit informasi

Tetapkan apakah unit elementer adalah simpul, sisi, kejadian pembaruan, atau wilayah kecil graf. Tetapkan apa yang dianggap keadaan, pengukuran, efek, subsistem, dan interaksi independen. Sesudah itu uji premis rekonstruksi kuantum serta batas kapasitas yang sesuai.

Hasil yang dituju adalah aljabar observabel beserta struktur adjoint dan komposisinya. Cocoknya dimensi vektor atau hadirnya SU(2) saja belum cukup.

10.3 Prioritas ketiga: aturan tumbuh intrinsik dengan kovariansi yang dapat dibuktikan

Tuliskan domain keadaan sebagai kelas graf atau kompleks relasional tak berlabel. Setiap aturan pembaruan harus ditentukan oleh data intrinsik, termasuk cara menangani simetri dan degenerasi. Tie-break berdasarkan nomor simpul perlu dihindari atau dibuktikan tidak memengaruhi observabel.

Definisikan kapan dua pembaruan independen. Uji komutasi lokal pada semua keadaan kecil yang dapat dienumerasi. Bukti untuk ukuran umum tetap dibutuhkan. Komutasi ini memberi jalan menuju P3 yang lebih jelas daripada kesamaan fraksi sisi pada beberapa pertukaran.

Untuk P4, aturan dapat deterministik meskipun eksperimen kalibrasi memakai seed acak. Tetapi sifat statistik yang dipakai sebagai prediksi fisik harus berasal dari ukuran epistemik yang dinyatakan, bukan dianggap otomatis mengikuti seed simulasi.

10.4 Prioritas keempat: menghubungkan observabel ke ruang-waktu

Apabila M₂(C) berhasil diperoleh, gunakan H₂ dan determinan sebagai struktur kandidat. Bentuk pemetaan intrinsik dari perbedaan kejadian menuju elemen H₂ harus didefinisikan dan diuji terhadap kerucut kausal.

Hubungan itu kemudian harus disertai ukuran volume, skala panjang, dan operator propagasi. Pada tahap inilah klaim bahwa dimensi empat adalah dimensi ruang-waktu, bukan dimensi ruang keadaan, dapat mulai diperiksa.

10.5 Prioritas kelima: prediksi setelah fondasi stabil

Pilih satu prediksi yang membedakan Teori Idris dari model pembanding dengan asumsi setara. Pisahkan parameter yang dipasang dari yang diturunkan. Sediakan observabel mentah, galat, dan kondisi gagal. Prediksi CMB, massa, atau dispersi layak dimasukkan pada tahap ini setelah peta substrat menuju pengamatan tersedia.

10.6 Keputusan ilmiah saat ini

Bagian klasifikasi Clifford layak dipertahankan. Hubungan Hermitian-determinan memberi reformulasi bersyarat yang lebih langsung. Defisit MM harus dipindahkan menjadi masalah audit orde dan sampling sebelum dianggap sinyal geometri. Klaim kapasitas, kovariansi, kejenuhan kuantum, dan no-go universal perlu dipersempit sesuai premis yang benar-benar dibuktikan.

Penyelesaian penuh Teori Idris belum diperoleh. Hasil yang sudah diperoleh adalah sejumlah pembuktian dan contoh penyangkal yang mengurangi ambiguitas, menunjukkan klaim mana yang tidak mengikuti dari premis tertulis, serta menetapkan langkah berikutnya yang terukur.

11. Lampiran reproduksi

Kode dan keluaran mentah di bawah merupakan satu paket diagnostik. Simpan blok Python sebagai audit_checks.py dan jalankan dengan Python yang memiliki NumPy serta SciPy. Hasil dicetak sebagai JSON. Digit terakhir dapat berbeda antarversi pustaka.
Sidik SHA-256 bahan sumber: 7af5661420ca6fe5e1ccfa5d4227798a3f50239afacbc5a383203c0f9dddd409

Sidik SHA-256 skrip diagnostik: 841e58df9c3490686d1851cfdef558548d220c4aa5c58964c41e288ba574a4b5

11.1 Skrip diagnostik

```python
"""Independent diagnostic examples for the Idris review, not a reproduction.
Run: python audit_checks.py
Requires numpy and scipy. Outputs JSON to stdout. Seed is fixed for repeatability.
"""
import json
import math
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import gammaln
from scipy.sparse.csgraph import connected_components


def fraction(d):
    return float(np.exp(gammaln(d + 1) + gammaln(d / 2)
                        - np.log(2) - gammaln(3 * d / 2)))


def dimension(r):
    if r <= 0:
        return None
    if r >= 1:
        return 1.0
    return float(brentq(lambda d: fraction(d) - r, 1, 100))


def closure(edges):
    # Input indices are in topological order.
    reach = edges.copy()
    for i in range(len(edges) - 1, -1, -1):
        for j in np.flatnonzero(edges[i]):
            reach[i] |= reach[j]
    return reach


def diamond(n, spacetime_dim, seed):
    # Uniform volume in a unit Alexandrov diamond, conditional on fixed N.
    # Ambient coordinates here are calibration data, not emergent geometry.
    rng = np.random.default_rng(seed)
    parts = []
    count = 0
    while count < n:
        z = rng.uniform(-0.5, 0.5, size=(max(4096, n * 8), spacetime_dim))
        keep = np.linalg.norm(z[:, 1:], axis=1) < 0.5 - np.abs(z[:, 0])
        accepted = z[keep]
        parts.append(accepted)
        count += len(accepted)
    z = np.concatenate(parts)[:n]
    return z[np.argsort(z[:, 0])]


def causal_check(n, k, seed):
    z = diamond(n, 4, seed)
    dt = z[None, :, 0] - z[:, None, 0]
    dx = z[None, :, 1:] - z[:, None, 1:]
    tau2 = dt**2 - np.sum(dx**2, axis=2)
    order = (dt > 0) & (tau2 > 0)
    rank_values = np.where(order, tau2, np.inf)
    outgoing = np.zeros_like(order)
    incoming = np.zeros_like(order)
    for i in range(n):
        outgoing[i, np.argsort(rank_values[i], kind='stable')[:k]] = True
        incoming[np.argsort(rank_values[:, i], kind='stable')[:k], i] = True
    edges = outgoing & incoming & order
    reach = closure(edges)
    assert not np.any(reach & ~order)
    deg = edges.sum(axis=0) + edges.sum(axis=1)
    assert deg.max() <= 2 * k
    comps = int(connected_components(edges | edges.T, directed=False,
                                    return_labels=False))
    total = n * (n - 1) / 2
    r0 = float(order.sum() / total)
    r1 = float(reach.sum() / total)
    d0, d1 = dimension(r0), dimension(r1)
    assert r1 <= r0 and d1 >= d0
    return dict(N=n, k_in=k, k_out=k, seed=seed,
                r_original=r0, r_pruned_closure=r1,
                d_original=d0, d_pruned_closure=d1,
                relation_recall=float(reach.sum() / order.sum()),
                false_positive_relations=int((reach & ~order).sum()),
                max_degree=int(deg.max()), components=comps,
                cycle_rank=int(edges.sum()) - n + comps)


def algebra_checks():
    pauli = [np.eye(2, dtype=complex),
             np.array([[0, 1], [1, 0]], dtype=complex),
             np.array([[0, -1j], [1j, 0]], dtype=complex),
             np.diag([1, -1]).astype(complex)]
    x = np.array([2.0, 0.3, -0.4, 0.7])
    h = sum(x[i] * pauli[i] for i in range(4))
    rapidity = 0.6
    boost = np.diag([math.exp(rapidity / 2), math.exp(-rapidity / 2)])
    hp = boost @ h @ boost.conj().T
    xp = np.array([np.trace(hp @ p).real / 2 for p in pauli])
    minkowski = x[0]**2 - np.dot(x[1:], x[1:])
    assert abs(np.linalg.det(h).real - minkowski) < 1e-12
    assert abs(np.linalg.det(hp) - np.linalg.det(h)) < 1e-12

    # Same eigenspace of the same normalized K4 Laplacian.
    lap = np.eye(4) - (np.ones((4, 4)) - np.eye(4)) / 3
    product = np.array([1, -1, 0, 0], dtype=complex) / math.sqrt(2)
    singlet = np.array([0, 1, -1, 0], dtype=complex) / math.sqrt(2)

    def state_result(psi):
        coeff = psi.reshape(2, 2)
        rho_a = coeff @ coeff.conj().T
        t = np.array([[np.vdot(psi, np.kron(a, b) @ psi).real
                       for b in pauli[1:]] for a in pauli[1:]])
        ts = np.linalg.eigvalsh(t.T @ t)
        return dict(eigen_residual=float(np.linalg.norm(lap @ psi - 4/3 * psi)),
                    reduced_purity=float(np.trace(rho_a @ rho_a).real),
                    CHSH_max=float(2 * np.sqrt(ts[-1] + ts[-2])))

    # Explicit finite Hermitian operators satisfying the stated commutator.
    # The normalized zero mode obeys the lower bound but need not saturate it.
    X = np.diag([0., 1., 3., 7.])
    S = np.eye(4) - lap
    P = np.zeros((4, 4), dtype=complex)
    for i in range(4):
        for j in range(4):
            if i != j:
                P[i, j] = 1j * S[i, j] / (X[i, i] - X[j, j])
    psi0 = np.ones(4) / 2
    def variance(op):
        return float((np.vdot(psi0, op @ op @ psi0)
                     - np.vdot(psi0, op @ psi0)**2).real)
    residual = float(np.linalg.norm(X @ P - P @ X - 1j * S))
    assert residual < 1e-12
    uncertainty = math.sqrt(variance(X) * variance(P))
    assert uncertainty > 0.5 + 1e-6
    return dict(
        hermitian_minkowski=dict(determinant=float(np.linalg.det(h).real),
                                quadratic_form=float(minkowski),
                                boosted_coordinates=xp.tolist(),
                                determinant_residual=float(abs(np.linalg.det(hp)-np.linalg.det(h)))),
        K4_product=state_result(product), K4_singlet=state_result(singlet),
        commutator=dict(hbar=1, residual=residual,
                        zero_mode_L_expectation=float(psi0 @ lap @ psi0),
                        uncertainty_product=uncertainty, Robertson_lower_bound=0.5))


def small_counterexamples():
    # Connected undirected four-cycle. The five-cycle similarly meets
    # connectedness, bounded degree and cycles, without selecting dimension 4.
    # Interval-selection example: diamond a<x,y<b loses the y branch.
    e = np.zeros((4, 4), dtype=bool)
    e[0, 1] = e[0, 2] = e[1, 3] = e[2, 3] = True
    full = closure(e)
    pruned = e.copy()
    pruned[0, 2] = pruned[2, 3] = False
    rr = closure(pruned)
    same_vertex_fraction = rr.sum() / 6
    interval_ids = [0, 1, 3]
    selected_fraction = rr[np.ix_(interval_ids, interval_ids)].sum() / 3
    assert same_vertex_fraction < full.sum()/6 < selected_fraction

    # Quenched relational distances, seed s, followed by a,b or b,a, then c.
    # Each vertex attaches to the nearest previous vertex.
    marks = {'s': 0, 'a': 2, 'b': 3, 'c': 1.1}
    def grow(order):
        previous = ['s']
        pairs = []
        for v in order:
            p = min(previous, key=lambda u: abs(marks[u]-marks[v]))
            pairs.append([p, v])
            previous.append(v)
        degrees = {v: 0 for v in marks}
        for u,v in pairs:
            degrees[u] += 1
            degrees[v] += 1
        return dict(edges=pairs, degree_sequence=sorted(degrees.values()))
    g1, g2 = grow(['a','b','c']), grow(['b','a','c'])
    assert g1['degree_sequence'] != g2['degree_sequence']
    return dict(interval_selection=dict(full_fraction=float(full.sum()/6),
                                        pruned_same_vertices=float(same_vertex_fraction),
                                        pruned_reselected_interval=float(selected_fraction)),
                quenched_order_dependence=dict(first=g1, second=g2))


def main():
    result = dict(
        purpose='Independent diagnostics, not replication of uploaded numerical results',
        versions=dict(numpy=np.__version__, scipy=scipy.__version__),
        MM_formula={str(d): fraction(d) for d in [2, 3, 3.47, 4]},
        algebra=algebra_checks(), counterexamples=small_counterexamples(),
        causal_controls=[causal_check(n, k, 20260907)
                         for n in [400, 800, 1600] for k in [4, 12]])
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
```

11.2 Keluaran yang diperoleh dalam kajian ini

```json
{
  "purpose": "Independent diagnostics, not replication of uploaded numerical results",
  "versions": {
    "numpy": "2.3.5",
    "scipy": "1.17.0"
  },
  "MM_formula": {
    "2": 0.5,
    "3": 0.22857142857142856,
    "3.47": 0.15561326138836423,
    "4": 0.10000000000000002
  },
  "algebra": {
    "hermitian_minkowski": {
      "determinant": 3.2600000000000002,
      "quadratic_form": 3.26,
      "boosted_coordinates": [
        2.8165879439883046,
        0.30000000000000004,
        -0.4,
        2.1031328170660704
      ],
      "determinant_residual": 5.187265193336765e-17
    },
    "K4_product": {
      "eigen_residual": 0.0,
      "reduced_purity": 0.9999999999999996,
      "CHSH_max": 1.9999999999999996
    },
    "K4_singlet": {
      "eigen_residual": 0.0,
      "reduced_purity": 0.4999999999999998,
      "CHSH_max": 2.8284271247461894
    },
    "commutator": {
      "hbar": 1,
      "residual": 1.3597399555105182e-16,
      "zero_mode_L_expectation": 6.938893903907228e-17,
      "uncertainty_product": 0.7666138138433587,
      "Robertson_lower_bound": 0.5
    }
  },
  "counterexamples": {
    "interval_selection": {
      "full_fraction": 0.8333333333333334,
      "pruned_same_vertices": 0.5,
      "pruned_reselected_interval": 1.0
    },
    "quenched_order_dependence": {
      "first": {
        "edges": [
          [
            "s",
            "a"
          ],
          [
            "a",
            "b"
          ],
          [
            "a",
            "c"
          ]
        ],
        "degree_sequence": [
          1,
          1,
          1,
          3
        ]
      },
      "second": {
        "edges": [
          [
            "s",
            "b"
          ],
          [
            "b",
            "a"
          ],
          [
            "a",
            "c"
          ]
        ],
        "degree_sequence": [
          1,
          1,
          2,
          2
        ]
      }
    }
  },
  "causal_controls": [
    {
      "N": 400,
      "k_in": 4,
      "k_out": 4,
      "seed": 20260907,
      "r_original": 0.10909774436090225,
      "r_pruned_closure": 0.016716791979949876,
      "d_original": 3.896381019047304,
      "d_pruned_closure": 6.0752245709081105,
      "relation_recall": 0.15322765908568803,
      "false_positive_relations": 0,
      "max_degree": 7,
      "components": 45,
      "cycle_rank": 222
    },
    {
      "N": 400,
      "k_in": 12,
      "k_out": 12,
      "seed": 20260907,
      "r_original": 0.10909774436090225,
      "r_pruned_closure": 0.06295739348370927,
      "d_original": 3.896381019047304,
      "d_pruned_closure": 4.545596643146415,
      "relation_recall": 0.5770732827934758,
      "false_positive_relations": 0,
      "max_degree": 18,
      "components": 20,
      "cycle_rank": 1263
    },
    {
      "N": 800,
      "k_in": 4,
      "k_out": 4,
      "seed": 20260907,
      "r_original": 0.10307259073842302,
      "r_pruned_closure": 0.008832916145181478,
      "d_original": 3.9640239316272754,
      "d_pruned_closure": 6.798762066255922,
      "relation_recall": 0.08569607188391719,
      "false_positive_relations": 0,
      "max_degree": 8,
      "components": 69,
      "cycle_rank": 449
    },
    {
      "N": 800,
      "k_in": 12,
      "k_out": 12,
      "seed": 20260907,
      "r_original": 0.10307259073842302,
      "r_pruned_closure": 0.04907071339173968,
      "d_original": 3.9640239316272754,
      "d_pruned_closure": 4.836422713580913,
      "relation_recall": 0.4760791694493352,
      "false_positive_relations": 0,
      "max_degree": 18,
      "components": 27,
      "cycle_rank": 2764
    },
    {
      "N": 1600,
      "k_in": 4,
      "k_out": 4,
      "seed": 20260907,
      "r_original": 0.10272826766729205,
      "r_pruned_closure": 0.004585678549093183,
      "d_original": 3.9680037077964094,
      "d_pruned_closure": 7.536393468420683,
      "relation_recall": 0.044638916368617304,
      "false_positive_relations": 0,
      "max_degree": 8,
      "components": 121,
      "cycle_rank": 944
    },
    {
      "N": 1600,
      "k_in": 12,
      "k_out": 12,
      "seed": 20260907,
      "r_original": 0.10272826766729205,
      "r_pruned_closure": 0.036400875547217014,
      "d_original": 3.9680037077964094,
      "d_pruned_closure": 5.182677698294511,
      "relation_recall": 0.3543413743246328,
      "false_positive_relations": 0,
      "max_degree": 20,
      "components": 28,
      "cycle_rank": 5880
    }
  ]
}
```
