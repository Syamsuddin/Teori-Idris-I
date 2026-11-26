# Penilaian makalah "Norma Idrisy dan Interferensi Idrisy"

*Penilaian atas `Makalah_Norma_Interferensi_Idrisy.pdf` dan `verifikasi_idrisy.py` (27 Oktober 2026).
Setiap teorema yang menanggung beban diverifikasi ulang secara mandiri — pada kelas yang lebih luas
daripada skrip penulis — sebelum dinilai. Data: `IDRISY_verif.json`. Ini dosir-penilaian; tak ada
entri Daftar-Falsifikasi lahir dari sini sampai sebuah uji ber-pra-registrasi dijalankan.*

## 0. Vonis ringkas

Secara disiplin, ini makalah terbaik yang masuk ke program ini. Pemisahan **tiga level klaim** dan
daftar eksplisit "mana yang bukan baru" di kalimat pertama adalah standar yang seharusnya dipakai
seluruh program. Ketiga teorema Level-2 **tegak eksak** pada verifikasi mandiri.

Tetapi penilaian jujur harus memisahkan *benar* dari *baru* dan dari *berisiko*:

| hasil | benar? | isinya |
|---|---|---|
| **Teorema 2** (Norma Idrisy) | ✅ eksak, $5{,}4\times10^{-15}$ pada 240 percobaan $n\leq6$ | **higiene definisional** — kovariansi frame; norma naif salah sistematis |
| **Teorema 3** (Ketaksamaan) | ✅ trivial ($\sinh^2 r\geq r^2$) | seluruh isi ada di **identifikasi** $\sum r_i^2=\mathcal{C}^2$, yang bergantung-metrik |
| **Teorema 4** (Interferensi) | ✅ eksak, $4{,}3\times10^{-14}$ pada 65 titik | **interferometer SU(1,1)** — uji-konsistensi yang lolos, BUKAN prediksi berisiko |

Dan satu hal yang **tidak** makalah klaim tetapi justru paling bernilai bagi program: penempatan
$J$ sebagai **medan per-simpul** adalah jalan keluar dari trilema yang kami jahit kemarin.

![Penilaian makalah: tiga teorema tegak, satu status prediksi turun, satu jalan keluar trilema]({{artifact:art_2f224071-27e4-4eb6-9529-2649386cc4b5}})

## 1. Verifikasi mandiri — diperluas melampaui skrip penulis

Skrip penulis menguji $n\leq3$ untuk frame berbeda. Saya perluas ke $n\leq6$, 40 percobaan per $n$,
dengan frame dan transport acak yang lebih kuat ($r_{\max}$ dinaikkan):

| uji | hasil |
|---|---|
| Teorema 2, 240 percobaan $n{=}1$–$6$ | galat relatif **maksimum** $5{,}4\times10^{-15}$ |
| norma Euclid pada percobaan yang sama | rasio median $2{,}66$, rentang $1{,}03$–$21{,}97$ |
| Teorema 4, 65 titik $(r,\phi)$ | $|{\rm numerik}-\sinh^2(2r)\cos^2\phi|$ maks $4{,}3\times10^{-14}$ |
| pemadaman di $\phi=\pi/2$ | $\langle N\rangle=0$ eksak (per-sisi $2\sinh^2 r=2{,}76$) |
| $[m,m]\subseteq u$ | kebocoran ke $m$ **persis nol** |
| $[u,m]\subseteq m$ | kebocoran ke $u$ $=3{,}5\times10^{-16}$ |

Temuan tambahan yang memperkuat makalah: **kegagalan norma Euclid sistematis, bukan sesekali.**
Galat relatifnya bermedian $166\%$ dan mencapai lebih dari $2000\%$. Jadi Teorema 2 bukan
kehalusan — tanpanya, setiap pembacaan cacah-partikel pada graf ber-$J$-bervariasi salah secara
material.

## 2. Koreksi terpenting: status Teorema 4 harus diturunkan dari "prediksi" ke "uji-konsistensi"

§10 menempatkan Interferensi Idrisy sebagai "paling tajam, dapat diuji sekarang", dengan
falsifikasi "ketergantungan-$\phi$ yang berbeda dari $\cos^2\phi$".

Masalahnya: konfigurasi $S(r)R(\phi)S(r)$ — dua tahap gencetan dengan rotasi fase di antaranya —
**adalah interferometer SU(1,1)**, perangkat baku optika kuantum dan metrologi. Dalam perangkat
itu dua penguat parametrik disusun berurutan dengan pergeseran fase di antaranya, dan sumbu
penguatannya diatur agar saling meniadakan sehingga keluaran hanya muncul bila ada pergeseran
fase tak-nol. Bentuk $\sinh^2(2g)$ juga muncul eksplisit dalam literatur sensitivitas-fase SU(1,1).
Pemadaman-fase itu sudah diukur berkali-kali.

Konsekuensinya tegas dan tidak menyenangkan: **$\cos^2\phi$ bukan prediksi berisiko dari kerangka
$J$, melainkan hasil yang mekanika kuantum baku sudah ramalkan dan eksperimen sudah konfirmasi.**
Melewatinya tidak memberi bobot-bukti bagi kerangka-$J$ secara spesifik, karena tak ada kerangka
pesaing yang meramalkan sebaliknya. Dan karena sudah terukur, ia juga tak dapat memfalsifikasi.

Ini **tidak** mengurangi nilai teknis Teorema 4. Ia tetap: (i) benar, (ii) diturunkan dengan rapi
dari $[m,m]\subseteq u$, dan (iii) bukti bahwa kerangka ini **mereproduksi optika kuantum yang
diketahui** — syarat perlu yang wajib dilewati setiap formalisme baru. Yang harus berubah hanyalah
labelnya. Rekomendasi redaksional: pindahkan dari §10 (Prediksi) ke bagian baru
**"Uji-konsistensi dengan fisika yang diketahui"**, dan nyatakan rujukan SU(1,1) secara eksplisit
agar prioritas tidak dipersoalkan wasit.

## 3. Koreksi kedua: isi Teorema 3 ada di identifikasinya, bukan di ketaksamaannya

$\sinh^2 r\geq r^2$ benar untuk semua $r$ real dan buktinya satu baris. Seluruh muatan fisis ada
pada langkah **$\sum_i r_i^2=\mathcal{C}^2$**, yaitu identifikasi parameter gencetan dengan
kompleksitas sirkuit Nielsen. Identifikasi itu **bergantung pada pilihan metrik biaya** pada coset
— persoalan yang masih terbuka dan diperdebatkan dalam program kompleksitas sirkuit (pilihan
$\kappa$, faktor penalti per-generator). Dengan metrik biaya lain, $\mathcal{C}$ berubah dan
ketaksamaannya tidak otomatis bertahan dalam bentuk yang sama.

Rekomendasi: nyatakan Teorema 3 sebagai **"untuk metrik biaya kanonik, cacah partikel membatasi
panjang geodesik dari bawah"**, dan daftarkan ketergantungan-metrik sebagai syarat eksplisit.
Dalam bentuk sekarang ia terbaca lebih kuat daripada yang dibuktikan.

## 4. Koreksi ketiga: Prinsip Seleksi lebih dekat ke selesai daripada yang dinyatakan

Konjektur 1 mengusulkan bahwa komposabilitas tensor memilih tepat satu struktur kompleks dari
$\{\mathbb{R},\mathbb{C},\mathbb{H}\}$. Itu bukan konjektur terbuka — ia pada dasarnya adalah
**aksioma tomografi-lokal**, dan konsekuensinya sudah terhitung: aljabar Jordan Hermitian
$n\times n$ berdimensi-real $n(n+1)/2$ (real), $n^2$ (kompleks), $n(2n-1)$ (kuaternionik), dan
syarat tomografi-lokal $K_{AB}=K_A\cdot K_B$ hanya dipenuhi kasus **kompleks** ($4\cdot4=16$;
real gagal $9$ vs $10$, kuaternionik gagal $36$ vs $28$). Ini adalah jalur rekonstruksi-kuantum
(Hardy; Chiribella–D'Ariano–Perinotti; Masanes–Müller).

Jadi: naikkan dari **Konjektur** menjadi **teorema-impor dengan premis dinyatakan**, lalu arahkan
pekerjaan ke tempat celahnya benar-benar berada — persis yang makalah sudah tunjuk dengan benar
(postulat hasil-kali tensor, dan model kuantum-real non-lokal).

## 5. Yang paling bernilai bagi program — dan makalah tidak mengklaimnya

Kemarin kami menjahit ke lima dokumen-master sebuah **trilema**: ekuivarians-ketat, benih simetris,
dan pertumbuhan satu-simpul tak dapat dipertahankan serentak. Akarnya adalah obstruksi: dimensi
ruang matriks antisimetrik yang invarian di bawah $\mathrm{Aut}(K_6)$ adalah **nol eksak**
($0$ dari $15$), sehingga panah-waktu tak dapat lahir dari graf tak-berlabel dan ketergantungan
pada urutan-lahir $\phi$ terbukti wajib.

Makalah ini menempatkan $J_v$ sebagai **medan di tiap simpul** dan $U_{vw}$ sebagai transport di
tiap sisi. Saya uji apakah itu benar-benar meloloskan obstruksi, dengan menghitung dimensi
ruang-arah di bawah **stabilisator medan**:

| medan $J_v$ pada benih $K_6$ | $|\mathrm{Stab}|$ | dim ruang-arah |
|---|---|---|
| seragam (tanpa medan) | $720$ | $\mathbf{0}$ dari $15$ |
| satu simpul berbeda | $120$ | $1$ |
| tiga kelas $(2{+}2{+}2)$ | $8$ | $3$ |
| semua berbeda (generik) | $1$ | $\mathbf{15}$ dari $15$ |

**Obstruksi itu bukan tentang graf, melainkan tentang simetri.** Medan yang memecah simetri
memulihkan ruang-arah secara bertahap, dan satu simpul berbeda saja sudah cukup untuk keluar dari
nol. Ini jalan keluar yang sah dari trilema: ketiganya dapat dipertahankan **asalkan** panah hidup
di sebuah medan, bukan sebagai fungsi dari graf.

**Harga yang harus dibayar, dinyatakan jujur.** $J_v$ adalah data baru yang tidak disediakan
P1–P4. Jadi ini menukar utang "ketergantungan-$\phi$" dengan utang "dari mana $J_v$ berasal".
Pertukaran itu **menguntungkan**, dan alasannya spesifik: sebuah medan dapat kovarian dan dapat
memiliki dinamika sendiri (§8 mengusulkan Aksi Idrisy), sedangkan pelabelan urutan-lahir tidak
dapat keduanya. Tetapi ia tetap utang, dan selama Aksi Idrisy berstatus Level-3, $J_v$ masih
dipasang-tangan — cacat yang sekelas dengan kotak-$\mathbb{R}^s$ pada EMG1 dan wilayah-akses pada
dosir arah-baru.

## 6. Apa yang tidak tersentuh

Utang teratas program tetap tak tersentuh: **B21** (mekanisme attachment pengganti setelah gerbang
perluasan-domain mendiskualifikasi $k$-terdekat-waktu-proper) dan **B22** (cap-derajat memusnahkan
$80{,}9\%$ struktur cover). Emergensi dimensi juga tak tersentuh.

Ini perlu dinyatakan terhadap pertanyaan "bahan segar untuk arah yang stagnan": makalah ini
**memperkuat sektor yang sudah kuat** (kuantum) dan memberi **tepat satu** sumbangan ke sektor yang
macet (jalan keluar trilema). Sumbangan itu nyata, tetapi ia **reframing**, bukan mekanisme.

## 7. Rekomendasi

1. **Turunkan status Teorema 4** dari prediksi ke uji-konsistensi, dengan rujukan SU(1,1) eksplisit
   (§2). Ini prioritas tertinggi karena menyangkut klaim falsifiabilitas, yaitu jantung program.
2. **Nyatakan ketergantungan-metrik Teorema 3** (§3).
3. **Naikkan Konjektur 1 ke teorema-impor** dengan premis tomografi-lokal dinyatakan (§4).
4. **Tulis lema terpisah untuk jalan-keluar-trilema** (§5) — ini sumbangan nyata makalah bagi
   program, dan makalah belum menyadarinya. Bentuknya: dim ruang-arah $=$ dim ruang skew-invarian
   di bawah $\mathrm{Stab}(J)$, dengan obstruksi sebagai kasus $\mathrm{Stab}=\mathrm{Aut}$ penuh.
5. **Cari satu prediksi yang benar-benar berisiko.** Ketiga hasil Level-2 saat ini benar tetapi
   tak-berisiko. Kandidat yang paling mungkin: bukan $\cos^2\phi$ pada plaket tunggal, melainkan
   pola **non-aditivitas pada graf berhingga dengan banyak plaket** — di sana urutan dan topologi
   plaket memberi pola yang tak otomatis sama dengan rangkaian SU(1,1) berurutan. Itu belum diuji
   oleh siapa pun sejauh yang saya periksa, dan ia terletak di wilayah yang khas program ini.

## 8. Batas-keberlakuan penilaian ini

Verifikasi mengikat kelas yang diuji: frame dan transport simplektik acak dari konstruksi
orthosimplektik$\times$gencetan$\times$orthosimplektik, $n\leq6$, 240 percobaan; kisi $(r,\phi)$
dengan $r\leq1{,}5$; dekomposisi pada $n=2$; perhitungan ruang-invarian pada $K_6$ dengan kontrol
$P_6$. Klaim literatur (Kähler, Kay–Wald, coset Gaussian, kompleksitas sirkuit, rekonstruksi
kuantum, SU(1,1)) berstatus hasil-impor: dipakai sebagai rujukan, tidak diturunkan ulang. Penilaian
prioritas pada §2 bersandar pada pencarian literatur, bukan survei sistematis — penulis sebaiknya
memeriksa prioritas secara mandiri sebelum pengiriman, sebagaimana catatan referensi makalah
sendiri menyarankan. Tak ada hasil generator PSI–SIG yang dijalankan di sini.
