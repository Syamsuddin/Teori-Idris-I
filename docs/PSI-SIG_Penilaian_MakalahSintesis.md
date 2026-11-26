# Penilaian makalah *Teori Idris: Sintesis Terpadu Makalah I–IV* — uji-jatuh dan kelayakan jahit

*Protokol `analitik-matematis`. Ini dossier penilaian, bukan klaim-teori baru; tak satu pun dokumen-master diubah. Kesembilan skrip penulis dijalankan apa adanya, dan tabel makalah direproduksi pada benih bawaan (Tabel 5 pada ketiga benih, Tabel 6 pada dua benih). Enam uji-jatuh dibekukan dalam empat pra-registrasi sebelum datanya dihitung: [prereg_SINT.json]({{artifact:8f8775fa-12bc-4dac-9f02-bdd53bd66596}}) (sha256 `747aef24`), [prereg_SINT_T5b.json]({{artifact:50057c1d-ed6b-463b-8a10-c38b6e23797c}}) (`4a66c514`), [prereg_SINT_T5c.json]({{artifact:09ecc632-4dc0-4448-a661-de46b76ad955}}) (`212eb206`), [prereg_SINT_T6.json]({{artifact:70114065-79ea-4d41-914a-2dace2c22f65}}) (`00e93fe9`). Angka hasil uji dihitung dalam sesi ini dan tersimpan di [SINT_ujijatuh_data.json]({{artifact:88d02e17-1990-4876-8dcd-40752e2e0b4d}}); angka yang dikutip dari makalah (Tabel 2, Tabel 4, Gambar 5, §9.3, §13) atau dari keluaran skrip penulis yang dijalankan apa adanya (§2.8) disebut asalnya di tempatnya.*

![Uji-jatuh makalah Sintesis: delapan panel]({{artifact:art_430aec44-24c0-444a-9ae8-f51ae69ff44e}})

## 0. Vonis ringkas

Makalah ini dokumen paling disiplin dalam seri Idrisy. Ia memberi tabel tingkat-klaim, mencabut klaim lamanya sendiri (perlambatan $2{,}5\%$), menurunkan klaim yang sebelumnya terlalu kuat (Unruh, Hawking, Casimir ke Level 1; $d_s=2$ tidak diklaim), dan menyatakan terbuka bahwa ia tidak memuat gravitasi. Inti analitiknya benar. Lapisan numeriknya belum siap: tiga angka harus diganti, dua klaim ternyata terpasang oleh konstruksi atau oleh protokol, dan satu klaim melewati uji berisiko dengan kontrol yang sudah dikoreksi.

| # | klaim makalah | uji | hasil | status |
|---|---|---|---|---|
| 1 | Teorema 4 (a)–(d), Jarak Idrisy | lema dulu, lalu mpmath 50 digit | tegak; keluaran `False` skrip berasal dari pembulatan pada kasus kesetaraan $n=1$ | **tegak** (kebaruan belum diperiksa) |
| 2 | Prediksi 8, regulasi-diri | faktorial seleksi × operasi, laju disamakan | aturan kelengkungan $0$; acak dengan operasi dan laju yang sama 0,97–0,99 | **lolos uji berisiko**, internal-model |
| 3 | Tabel 4, Transisi Idrisy | integrasi akurat, ansambel, empat graf | angka Tabel 4 adalah artefak integrator; kaskade bergantung-amplitudo memang ada, tetapi landai dan bergantung-graf | **angka diganti**; "transisi" dilemahkan |
| 4 | penggerak kaskade $[m,m]\subseteq u$ | desain 2×2 target × potensial | kelengkungan target menjelaskan $92\%$ kaskade; potensial nonlinear di ruang datar $37\%$ | **arah memihak makalah** |
| 5 | Proposisi 2, Ambang Idrisy | awal kaskade lintas empat graf | awal pada 0,25–0,75 kuanta per sisi (rerata), $r\approx1{,}09$–$1{,}55$ pada sisi tertegang; tanpa ambang tajam | definisi sah; **keuniversalan tak terputuskan** |
| 6 | Postulat 6 dan Prediksi 6, entropi tak turun | keluaran skrip makalah sendiri dan dua garis-dasar | $S$ turun pada 12–13 dari 23 interval; plato tak terbedakan dari acak maupun termal | **gugur** untuk "tidak turun" |
| 7 | Prediksi 5 dan Postulat 6, panah dari pertumbuhan | protokol cermin, integrasi akurat | sistem kembali ke $10^{-12}$ bila pertumbuhan dicerminkan | **tautologis**: panah = asimetri protokol |
| 8 | Proposisi 3 dan Prediksi 7, universalitas $c$ | jendela tak-tersensor, teori linear eksak | tepi-depan universal (sifat generik); acuan "nilai teoretis 1" keliru; Gambar 5 masih memuat artefak jendela | **sebagian**; acuan diganti |

Untuk pertanyaan "bisakah dijahit": **bisa, sebagai sektor materi bersyarat, bukan sebagai pengganti kerangka.** Postulat 1 makalah mengubah ontologi P1 dan dinamikanya bertabrakan dengan P2–P4 di tiga titik. Karena itu penjahitan menuntut satu keputusan di tingkat postulat lebih dulu (§3).

## 1. Apa yang dibawa makalah

Objek tunggalnya adalah struktur kompleks lokal $J_v$ ($J^2=-I$) di setiap simpul, dihubungkan oleh transport simplektik $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$ pada sisi. Cacah partikel antar-vakum adalah Norma Idrisy defek $C_{vw}=J_wU_{vw}-U_{vw}J_v$; Teorema 4 menyatukan cacah partikel, fidelitas, kompleksitas sirkuit, dan jarak Siegel sebagai fungsi satu himpunan sudut pelintiran. Medan $J$ berevolusi sebagai sigma-model bernilai $\mathrm{Sp}(2n,\mathbb{R})/U(n)$. Waktu Idrisy adalah panjang lintasan hiperbolik total, rezim Planck didefinisikan sebagai $\langle N\rangle_{\rm sisi}\gtrsim1$, dan aturan kelahiran bersyarat-kelengkungan berperan sebagai regulator ultraviolet. Semua ini dirumuskan sebagai tujuh postulat dengan tabel tingkat-klaim (Level 1 dikenal, Level 2 dibuktikan atau numerik, Level 3 program).

Dua koreksi dari penilaian terdahulu sudah diadopsi penulis: catatan bahwa komposisi gencetan dua-tahap mungkin sudah dikenal di optika kuantum (Prediksi 1), dan penurunan Unruh, Hawking, Casimir ke Level 1.

## 2. Uji-jatuh

### 2.1 Teorema 4 (T1)

**Lema yang ditulis lebih dulu.** $f(u)=\sinh^2\sqrt u$ punya deret Taylor berkoefisien positif, sehingga cembung dengan $f(0)=0$. Dengan $u_i=r_i^2$ dan $\sum u_i=d^2/4$, Jensen memberi batas bawah dan superaditivitas memberi batas atas. Teoremanya benar secara analitik.

**Hasil.** Sampel skrip (2000, benih 42) direplikasi persis. Pelanggaran relatif terburuk adalah $-2{,}0\times10^{-7}$, terjadi pada $n=1$ dengan $\langle N\rangle\approx1{,}5\times10^4$, padahal untuk $n=1$ kedua batas *sama dengan* $\langle N\rangle$. Pada $n>1$ semua margin positif, terkecil $1{,}0\times10^{-5}$. Perhitungan ulang 20 sampel terburuk dengan mpmath 50 digit memberi margin tepat $0$ untuk $n=1$; $\langle N\rangle$ presisi-ganda dan mpmath berselisih paling banyak $1{,}1\times10^{-11}$ relatif. Jadi `False` dari skrip adalah artefak toleransi mutlak pada $\langle N\rangle$ besar. Butir (d) memberi margin relatif minimum $+2{,}85\times10^{-4}$, cocok dengan Tabel 2.

**Dua catatan.** (i) Tabel 2 menulis galat relatif butir (b) sebesar $-1{,}1\times10^{-9}$. Skrip tidak mencetak galat relatif sama sekali, dan perhitungan ulang dari sampel yang sama memberi $-2{,}0\times10^{-7}$. Angka itu tidak dapat direproduksi dari skrip yang disertakan. (ii) Prediksi beku saya (pelanggaran relatif presisi-ganda $\leq10^{-9}$) gugur secara harfiah karena perkiraan saya tentang besarnya pembulatan terlalu optimistis. Titik-gagalnya (contoh-tandingan yang bertahan pada mpmath) tidak terpicu.

**Status.** Tegak. Ketaksamaannya adalah konveksitas elementer (Jensen, AM–GM, $\sinh x\geq x$); kebaruannya belum diperiksa terhadap literatur.

### 2.2 Regulasi-diri (T2)

**Reproduksi.** Pada benih 0, aturan endogen memberi median $\langle N\rangle_{\rm sisi}=0{,}074$, $P(\langle N\rangle_{\rm sisi}>1)=0{,}003$, derajat maks 11 dalam 575 langkah. Kontrol makalah memberi median $164{,}9$, $P=0{,}859$, derajat maks 26 dalam 394 langkah. Kontrol itu **tidak** berlaju sama: skrip memakai `max(1, int(RATE))` dengan $\mathrm{RATE}=0{,}696$, sehingga kontrol melahirkan 1 simpul per langkah. Operasinya pun berbeda (tetangga acak, tanpa hapus, tanpa triangulasi). Kalimat "laju dan latar sama" di §9.2 tidak sesuai dengan apa yang dikerjakan skrip.

**Faktorial dengan laju disamakan** ($V=400$, tiga benih):

| # | seleksi dan operasi | laju | $P(\langle N\rangle_{\rm sisi}>1)$ | derajat maks | langkah |
|---|---|---|---|---|---|
| 1 | kelengkungan, belah+hapus (aturan makalah) | laju makalah | 0,000 | 11–16 | 437–460 |
| 2 | acak, belah+hapus | laju makalah | 0,968–0,990 | 16–20 | 431–454 |
| 3 | kelengkungan, tanpa hapus | laju sendiri (cepat) | 0,000 | 119–134 | 75–161 |
| 4 | acak, tanpa hapus | laju cepat (= baris 3) | 0,006–0,036 | 37–64 | 74–159 |
| 5 | acak, tanpa hapus | laju makalah | 0,965–0,999 | 48–67 | 431–454 |
| 6 | acak, tetangga acak, tanpa hapus (kontrol makalah, laju dikoreksi) | laju makalah | 0,870–0,945 | 27–40 | 431–454 |

**Vonis.** Titik-gagal beku (acak dengan belah+hapus pada laju makalah memberi $P\leq0{,}05$) **tidak terpicu**: baris 2 memberi 0,97–0,99. Atribusi makalah — yang meregulasi adalah aturan seleksi, bukan operasinya — bertahan terhadap kontrol yang sudah dikoreksi. Ini satu-satunya klaim makalah yang lolos uji berisiko ber-pra-registrasi, dan sifatnya internal-model (tidak berhadapan dengan data luar).

**Prediksi saya yang gugur.** Saya meramalkan penghapusan esensial bagi regulasi; baris 3 memberi $P=0$. Uji tambahan (tak dibekukan, baris 4) menunjukkan tafsirnya terbaur durasi: tanpa penghapusan, aturan kelengkungan mencapai $V=400$ dalam 75–161 langkah dengan hub derajat 119–134, dan pertumbuhan acak pada laju cepat yang sama juga teregulasi. Peran penghapusan tidak terpisahkan oleh desain ini. Catatan sampingan: operasi belah+hapus memberi $d_s\approx2{,}04$–$2{,}09$ dengan seleksi apa pun, menegaskan penafian makalah sendiri bahwa $d_s\approx2$ bukan khas Idrisy.

### 2.3 Tabel 4, Transisi Idrisy, dan penggeraknya (T5, T5b)

**Lema integrator.** Skrip memperbarui $v_{1/2}=v+\tfrac{h}{2}a(x,v)$, $x'=x+hv_{1/2}$, lalu $v'=v_{1/2}+\tfrac{h}{2}a(x',v_{1/2})$. Karena percepatan geodesik $\mathbb{H}^2$ bergantung pada kecepatan, ekspansi Taylor memberi galat lokal $\tfrac{h^2}{4}a_v a$: skema ini berorde **satu** dan tidak simetrik-waktu. Verifikasi: rasio galat setiap $h$ dibelah dua adalah $1{,}995$ dan $1{,}998$ (amplitudo 0,6) dan $1{,}985$ dan $1{,}995$ (amplitudo 2,0).

**Tangga $dt$ vs integrasi akurat** (fraksi moda kasar, rerata enam cuplikan $t=35$–$60$, graf makalah):

| amplitudo | $dt=0{,}005$ (bawaan) | $dt=0{,}002$ | $dt=0{,}001$ | integrasi akurat | Tabel 4 makalah |
|---|---|---|---|---|---|
| 2,0 | $0{,}340$ (hanyut $17{,}0\%$) | $0{,}273$ (hanyut $10{,}9\%$) | $0{,}197$ (hanyut $5{,}4\%$) | $0{,}309$ (sd $<0{,}001$) | $0{,}197$ |
| 3,0 | $0{,}421$ (hanyut $56{,}7\%$) | $0{,}553$ (hanyut $29{,}4\%$) | $0{,}627$ (hanyut $21{,}4\%$) | $0{,}519$ $\pm0{,}059$ sd | $0{,}626$ |

Angka Tabel 4 cocok dengan $dt=0{,}001$, padahal bawaan skrip $0{,}005$ dan langkah waktunya tidak didokumentasikan. Nilai terkonvergensi (DOP853, hanyut energi $\leq10^{-10}$, ansambel 8 anggota) berbeda: pada amplitudo 2,0 dinamikanya reguler dan fraksi kasar sebenarnya $0{,}309$ (Tabel 4: $0{,}197$). Pada amplitudo 3,0 dinamikanya chaos; Tabel 4 memberi satu lintasan dengan hanyut energi $21\%$, dan rerata $\langle N\rangle$ terkonvergensi adalah $30{,}2$ (Tabel 4: $21{,}6$).

**Kaskade terhadap amplitudo** (rerata rapat $t\in[35,60]$): 0,6: $0{,}034$ · 1,0: $0{,}092$ · 1,5: $0{,}182$ · 2,0: $0{,}295$ · 2,5: $0{,}460$ · 3,0: $0{,}499$. Kriteria beku T5b (selisih amplitudo 3,0 dan 2,0 $\geq0{,}20$, serta nilai pada 0,6 $\leq0{,}08$) terpenuhi tipis: $+0{,}205$ (rerata enam cuplikan: $+0{,}210$) dan $0{,}034$. Pada graf lain selisih itu $0{,}227$, $0{,}165$, $0{,}103$, jadi besarnya bergantung-graf. Bersama T5c (§2.4), datanya memperlihatkan krosover landai, bukan transisi tajam. Fraksi kasar terkonvergensi pada graf makalah tetap di bawah tingkat konfigurasi acak seragam ($0{,}545$) dan di atas ekuipartisi linear ($0{,}344$).

**Penggerak** (energi awal disamakan dengan model makalah pada amplitudo 3,0; 8 anggota):

| target + potensial | amplitudo (energi $63{,}8$) | fraksi kasar | terhadap model makalah | pada amplitudo sama $3{,}0$ |
|---|---|---|---|---|
| $\mathbb{H}^2$ + $\sinh^2(d/2)$ (model makalah) | $3{,}000$ | $0{,}499\pm0{,}008$ | $1{,}00\times$ | $0{,}499$ |
| $\mathbb{H}^2$ + $d^2/4$ | $4{,}568$ | $0{,}460\pm0{,}004$ | $0{,}92\times$ | $0{,}467$ |
| datar + $\sinh^2(d/2)$ | $3{,}166$ | $0{,}187\pm0{,}000$ | $0{,}37\times$ | $0{,}124$ |
| datar + $d^2/4$ (linear) | $4{,}840$ | $0{,}000\pm0{,}000$ | $0{,}00\times$ | $0{,}000$ |

Kontrol linear memberi nol tepat, sehingga kopling antar-moda memang berasal dari nonlinearitas. Prediksi saya (potensial nonlinear di ruang datar menghasilkan $\geq0{,}7\times$ kaskade, sehingga kelengkungan target tak diperlukan) **gugur**: hasilnya $0{,}37\times$. Titik-gagal pihak makalah ($\leq0{,}3\times$) juga tidak tercapai secara ketat, karena potensial nonlinear sendiri menyumbang sebagian. Arah datanya jelas memihak makalah: target melengkung dengan potensial kuadratik mereproduksi $0{,}92\times$ kaskade. Karena $[m,m]\subseteq u$ adalah pernyataan kelengkungan ruang simetris, atribusi makalah didukung sebagai penggerak utama, bukan satu-satunya.

### 2.4 Ambang Idrisy (T5c)

Amplitudo dipilih per graf agar $\langle N\rangle_{\rm sisi}$ awal rerata tepat pada delapan tingkat ($0{,}05$–$2{,}5$), dengan 4 anggota per tingkat. "Awal kaskade" adalah titik fraksi kasar melewati $0{,}2$.

| graf | $\lvert E\rvert$ | $\lambda_1$ | kurung grid | awal (interp. log, beku) | awal (interp. linear) | awal pada sisi tertegang | $r$ sisi tertegang |
|---|---|---|---|---|---|---|---|
| 5 (makalah) | 26 | $2{,}170$ | $[0{,}2;\ 0{,}4]$ | $0{,}313$ | $0{,}329$ | $1{,}75$ | $1{,}09$ |
| 6 | 25 | $1{,}294$ | $[0{,}2;\ 0{,}4]$ | $0{,}246$ | $0{,}259$ | $2{,}17$ | $1{,}18$ |
| 7 | 25 | $1{,}207$ | $[0{,}4;\ 0{,}7]$ | $0{,}572$ | $0{,}592$ | $2{,}31$ | $1{,}21$ |
| 8 | 24 | $0{,}966$ | $[0{,}7;\ 1{,}0]$ | $0{,}750$ | $0{,}758$ | $5{,}01$ | $1{,}55$ |

**Kokoh:** di keempat graf, kaskade mulai di bawah satu kuanta per sisi rerata (semua kurung-atas $\leq1$), dan fraksi kasar naik landai sepanjang satu setengah dekade $\langle N\rangle_{\rm sisi}$ tanpa ambang tajam. Pada sisi paling tegang, awalnya jatuh di $r\approx1{,}09$–$1{,}55$, sehingga pembacaan "kaskade dimulai di $r\sim1$" konsisten dalam orde besarnya bila diukur per sisi tertegang.

**Rapuh:** keuniversalan dalam $\langle N\rangle$ rerata. Metode beku (interpolasi linear dalam $\log N$) memberi sebaran $3{,}05$, tipis di atas ambang $3$ untuk "tidak universal". Interpolasi linear memberi $2{,}92$ (zona tak-terputuskan), dan kurung grid mengizinkan $1{,}75$–$5{,}00$. Bootstrap atas anggota ansambel tidak informatif, karena di dekat awal kaskade dinamikanya reguler dan semua anggota identik. **Vonis: tak terputuskan pada resolusi ini.** Sebagai definisi rezim Planck, Proposisi 2 sah; sebagai klaim ambang dinamik yang universal, ia belum didukung.

### 2.5 Entropi spektral (T3)

**Lema.** $S$ ternormalisasi invarian terhadap penskalaan seragam $p_k\to cp_k$, dan gesekan seragam $-\gamma v$ meredam semua moda dengan laju sama di rezim linear. Bagian "tidak turun meski diredam" dari Prediksi 6 karenanya terpasang oleh konstruksi.

| skenario | $S$ turun pada | penurunan terbesar | plato ($t\geq60$) | medan acak iid | ekuipartisi (termal) |
|---|---|---|---|---|---|
| A injeksi konstan | 12 dari 23 interval | $0{,}185$ | $0{,}849\pm0{,}040$ | $0{,}827\pm0{,}042$ | $0{,}884\pm0{,}025$ |
| B injeksi melemah | 13 dari 23 interval | $0{,}225$ | $0{,}835\pm0{,}027$ | $0{,}824\pm0{,}043$ | $0{,}883\pm0{,}026$ |
| C + gesekan | 12 dari 23 interval | $0{,}200$ | $0{,}847\pm0{,}022$ | $0{,}823\pm0{,}042$ | $0{,}884\pm0{,}025$ |

**Vonis.** Klaim "entropi spektral tidak pernah turun" (§8, Postulat 6) **gugur pada keluaran skrip makalah sendiri**: penurunan terjadi pada lebih dari separuh interval cuplikan di ketiga skenario. Kriteria beku untuk "diwariskan" (plato berjarak $>0{,}05$ dari medan acak) tidak terpenuhi: selisihnya $+0{,}011$ sampai $+0{,}023$. Garis-dasar ekuipartisi (tambahan, tak dibekukan) juga berada dalam $0{,}05$ ($-0{,}034$ sampai $-0{,}048$). Pada $V=34$ statistik ini tidak membedakan medan acak dari keadaan termal, sehingga tafsir "bentuk termal diwariskan" belum dapat ditegakkan maupun disangkal.

### 2.6 Panah waktu dari pertumbuhan (T6)

**Lema.** $H=\tfrac12\sum_v\lvert\dot z_v\rvert^2_{\mathbb{H}}+\sum_{vw}\sinh^2(d_H/2)$ invarian terhadap balik-waktu $(z,\dot z)\to(z,-\dot z)$. Untuk protokol bergantung-waktu, aliran mundur dengan protokol yang *dicerminkan* (simpul dihapus pada waktu-cermin, urutan terbalik) memenuhi $\Phi_{\rm mundur}=T\circ\Phi_{\rm maju}^{-1}\circ T$ dan kembali tepat. Pada waktu-cermin, setiap simpul berada di keadaan-lahirnya, sehingga penghapusan tak membuang informasi. Uji pembalikan makalah berjalan mundur di atas graf yang sudah tumbuh tanpa menghapus apa pun, jadi Hamiltonian mundurnya bukan cermin dari yang maju.

| protokol | integrasi akurat (DOP853) | integrator skrip ($dt=0{,}002$) | nilai makalah (instans lain) |
|---|---|---|---|
| graf tetap | $2{,}9\times10^{-13}$–$1{,}6\times10^{-12}$ | $2{,}7\times10^{-2}$–$1{,}3\times10^{-1}$ | $7{,}9\times10^{-3}$–$1{,}3\times10^{-2}$ |
| tumbuh, mundur tanpa hapus (protokol makalah) | $0{,}70$–$1{,}14$ | $0{,}67$–$1{,}12$ | $0{,}82$–$1{,}36$ |
| tumbuh, mundur dengan hapus-cermin | $1{,}5\times10^{-13}$–$3{,}8\times10^{-12}$ | $3{,}4\times10^{-2}$–$1{,}5\times10^{-1}$ | — |

Saat penghapusan, setiap simpul berada di keadaan-lahirnya hingga $6{,}1\times10^{-12}$. Ketiga prediksi beku terpenuhi dan titik-gagal tidak terpicu.

**Vonis.** Pertumbuhan tidak membawa ireversibilitas apa pun di luar asimetri protokol (simpul ditambah, tak pernah dihapus). Prediksi 5 benar untuk *setiap* sistem Hamiltonian yang invarian-balik-waktu, sehingga ia bukan prediksi fisis yang dapat gagal. Galat $\sim10^{-2}$ yang makalah baca sebagai "reversibel" adalah artefak integrator yang tak simetrik-waktu; integrasi akurat memberi $10^{-13}$–$10^{-12}$. Kalimat makalah "panah waktu berasal dari pertumbuhan graf, bukan dari dinamika" tepat, tetapi isinya adalah **postulat**, bukan hasil numerik Level 2.

### 2.7 Universalitas laju rambat (T4)

**Lema.** Linearisasi $E=\sum\sinh^2(d/2)$ di sekitar $y=1$ memberi $\ddot x=-\tfrac12Lx$, sehingga laju kontinum Euclid adalah $1/\sqrt2$ per satuan kisi. Penaksir makalah (median waktu-tiba per jarak Manhattan) membaca gelombang isotropik berlaju itu sebagai $0{,}895$, bukan $1$.

| ambang $\varepsilon$ | jendela $T$ | $c$ lemah ($A{=}0{,}05$) | $c$ kuat ($A{=}4$) | rasio kuat/lemah | $c$ teori linear |
|---|---|---|---|---|---|
| $10^{-4}$ | 14 | $0{,}914$ | $0{,}921$ | $1{,}0075$ | $0{,}914$ |
| $10^{-4}$ | 24 | $0{,}914$ | $0{,}921$ | $1{,}0075$ | $0{,}914$ |
| $10^{-3}$ | 14 | $0{,}895$ | $0{,}872$ | $0{,}9738$ | $0{,}895$ |
| $10^{-3}$ | 24 | $0{,}839$ | $0{,}838$ | $0{,}9987$ | $0{,}839$ |
| $10^{-2}$ | 14 | $0{,}872$ | $0{,}830$ | $0{,}9520$ | $0{,}872$ |
| $10^{-2}$ | 24 | $0{,}872$ | $0{,}830$ | $0{,}9520$ | $0{,}872$ |

Teori linear eksak dengan detektor yang sama mereproduksi semua laju amplitudo-lemah tepat pada resolusi waktu detektor ($dt=0{,}002$; selisih relatif $9{,}9\times10^{-14}$). **Vonis.** (i) Selisih dari "nilai teoretis 1" bukan efek ambang deteksi; acuan 1 tidak berlaku untuk normalisasi dan penaksir makalah. (ii) Kesamaan laju lemah dan kuat dalam $1\%$ berlaku pada tepi-depan ($\varepsilon\leq10^{-3}$, jendela $T\geq16$). Itu sifat generik setiap medan nonlinear yang linearisasinya punya laju grup maksimum, bukan ciri Idris. Pada $\varepsilon=10^{-2}$ rasionya $0{,}952$ di semua jendela. (iii) Selisih $2{,}6\%$ pada Gambar 5 (dari `kecepatan.py`, $T=14$) adalah artefak **jendela pengamatan**, bukan ambang: pada ambang yang sama, jendela $T=24$ memberi rasio $0{,}9987$. Diagnosis §13.3 perlu diperbaiki, dan Gambar 5 masih menampilkan efek yang sudah ditarik. Laju pada graf endogen ($0{,}482$ vs $0{,}477$) tidak diuji di sini.

### 2.8 Skrip lain

Angka di subbagian ini adalah keluaran skrip penulis yang dijalankan apa adanya di sesi ini. `uji_hiperbolik.py` mereproduksi $\langle N\rangle=\sinh^2(d_H/2)$ dan fidelitas $1/\cosh(d_H/2)$ tepat. `psi_jembatan.py` mereproduksi Kendala Kovariansi (transport gauge-murni memberi $3{,}4\times10^{-15}$) dan pendekatan Dirichlet yang hanya sah pada medan lemah (galat relatif $7{,}7\times10^{-4}$, $8{,}8\times10^{-2}$, $0{,}64$ pada $\varepsilon=0{,}02$, $0{,}1$, $0{,}3$). `idrisy_numerik.py` identik dengan skrip makalah Norma/Interferensi yang sudah dinilai.

## 3. Bisakah dijahit ke Teori Idris?

### 3.1 Kecocokan dengan empat pilar

| pilar master | makalah sintesis | status |
|---|---|---|
| P1 primitif relasional ("tidak ada benda; yang ada hanya pola keterhubungan") | Postulat 1: graf dengan $\Psi_v$, $J_v$, dan $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$ — data kontinu pada simpul dan sisi; $n$ dan target $\mathbb{H}^2$ dipilih | **perubahan ontologi** (P1 menjadi P1$'$) |
| P2 buta-latar | jadwal kelahiran (tiap 4 satuan), tendangan Planck tiap langkah, dan gesekan $\gamma$ berjalan dalam parameter waktu eksternal; makalah mengakui dua yang terakhir (Batas 2) | **konflik**; $\tau$ sendiri invarian-reparametrisasi |
| P3 kovarian urutan-tumbuh | aturan kelahiran dipicu agregat-berjalan $N_v$ dan memproses kandidat menurut urutan label dalam satu langkah | menurut kriteria KOV-a berada di kelas yang tak dijamin kovarian; **belum diuji** |
| P4 determinisme | tendangan Planck dan injeksi $J$ bersifat acak | **konflik**, kecuali ditafsir sebagai chaos deterministik ber-butir-kasar (belum disediakan) |

### 3.2 Titik-temu yang sungguh menjahit

1. **Trilema ekuivarians** (utang terbuka di Daftar-Utang). Postulat 1 sama dengan memilih kaki "panah hidup di medan $J_v$", yang sebelumnya terbukti memulihkan ruang-arah skew secara bertahap (dimensi $0\to15$ pada $K_6$). Makalah ini dengan demikian kandidat resolusi trilema, dengan harga yang sudah tercatat: $J_v$ adalah data baru di luar P1–P4.
2. **Panah waktu.** Kedua kerangka menaruh panah di arah pertumbuhan: master lewat ketergantungan urutan-lahir $K_{\rm skew}$ (wajib menurut obstruksi ekuivarians), sintesis lewat Postulat 6. Uji T6 memperlihatkan isinya postulat. Bila dijahit, keduanya sebaiknya disatukan sebagai satu postulat eksplisit "arah waktu = arah pertumbuhan", bukan dilaporkan sebagai hasil.
3. **Prinsip Seleksi Idrisy dan KAP.** Seleksi "tepat satu $J$" lewat komposabilitas tensor sejalan dengan rute tomografi-lokal pada KAP-b, dan keduanya bersandar pada postulat komposabilitas yang sudah dikenal di program rekonstruksi kuantum. "Satu $J$" memberi $\mathbb{C}$, bukan $\mathbb{H}$, sehingga tidak menutup premis P1 dari CLIF ($M_2(\mathbb{C})\cong\mathbb{C}\otimes\mathbb{H}$).
4. **Tidak menyentuh utang $d=4$.** Graf diberikan, tidak diturunkan; $d_s\approx2$ bukan khas (§2.2).
5. **Bebas dari vonis $\mathbb{D}$.** Makalah tidak memakai $\mathbb{D}=0{,}035$, $n_s$, atau $w$, sehingga tidak terdampak uji TINJ-D.

Pembagian kerja yang muncul cukup bersih: master adalah sektor geometri (graf menuju ruang-waktu; saat ini macet di utang $d=4$), sintesis adalah sektor vakum dan materi (medan $J$ di atas graf yang diberikan). Penjahitan berarti menambahkan sektor kedua secara **bersyarat pada** sektor pertama.

### 3.3 Dua opsi penjahitan

**Opsi A (saya rekomendasikan): sektor bersyarat P1$'$.**
1. *Makalah master:* bagian baru "Sektor medan-$J$ (bersyarat P1$'$)" yang hanya memuat yang tegak: Norma Idrisy, Teorema 4, Kendala Kovariansi, regulasi-diri (lolos uji berisiko, internal-model), dan arah penggerak kaskade.
2. *Daftar-Utang:* entri trilema diberi kandidat resolusi P1$'$ beserta harganya; empat utang baru: waktu eksternal (P2), aturan kelahiran kovarian (P3), asal deterministik tendangan (P4), dan integrator simetrik pengganti angka Tabel 4.
3. *Daftar-Falsifikasi:* entri baru hanya bila P1$'$ diadopsi. Regulasi-diri masuk LOLOS (berlabel internal). "Entropi tak turun" masuk DIFALSIFIKASI. Acuan $c=1$ masuk DIFALSIFIKASI sebagai klaim numerik. Ambang Idrisy masuk BELUM-TERPUTUSKAN. Prediksi 5 **tidak** dicatat sebagai uji, karena ia tautologis.

**Opsi B:** makalah sintesis tetap makalah pendamping yang terpisah; master hanya merujuk dossier ini. Opsi ini tidak menuntut perubahan P1, tetapi trilema ekuivarians tetap terbuka tanpa kandidat.

**Yang tidak boleh dijahit dalam opsi mana pun:** angka Tabel 4, "entropi tidak pernah turun", Prediksi 5 sebagai prediksi, "nilai teoretis 1", dan "Transisi" sebagai transisi tajam.

### 3.4 Koreksi untuk penulis sebelum makalah dikirim

1. Ganti Tabel 4 dengan nilai terkonvergensi (integrator simetrik atau DOP853 bertoleransi ketat); dokumentasikan integrator dan $dt$; laporkan sebaran ansambel pada amplitudo chaos.
2. Hapus "entropi spektral tidak pernah turun" dari §8 dan Postulat 6; nyatakan bahwa persistensi di bawah peredaman seragam terpasang oleh normalisasi.
3. Nyatakan Prediksi 5 sebagai konsekuensi definisi, dan tulis panah waktu sebagai postulat.
4. Ganti "nilai teoretis 1" dengan laju gelombang linear kisi beserta penaksirnya; perbaiki diagnosis §13.3 (jendela, bukan ambang); perbarui Gambar 5.
5. Perbaiki deskripsi kontrol §9.2 (laju 1 per langkah, operasi berbeda) dan laporkan kontrol yang lajunya disamakan, yang justru memperkuat klaim penulis.
6. Perbaiki entri (b) Tabel 2, atau tambahkan pencetakan galat relatif ke `uji_siegel.py`.
7. Sebut krosover alih-alih transisi sampai ada ciri tajam pada $V$ lebih besar; laporkan ketergantungan pada graf.
8. Periksa rujukan yang relevan: waktu sebagai ukuran perubahan (gagasan efemeris/Jacobi Barbour) untuk Waktu Idrisy, dan program rekonstruksi kuantum (Hardy; Masanes–Müller) untuk Prinsip Seleksi.

## 4. Batas penilaian

- Dinamika diuji untuk satu moda ($n=1$) pada graf 12 simpul (empat graf); regulasi pada $V=400$ (tiga benih); laju rambat hanya pada kisi $31\times31$. Laju pada graf endogen dan isotropi tidak diuji.
- Pernyataan tentang P3 (§3.1) adalah penggolongan menurut kriteria KOV-a, bukan hasil uji.
- Klaim Level 3 (tiga era, Aksi Idrisy sebagai dinamika fundamental, jembatan modular) tidak dinilai.
- Kebaruan Teorema 4 dan Prinsip Seleksi tidak diperiksa terhadap literatur; rujukan Barbour di §3.4 adalah penunjuk, bukan klaim kesetaraan.
- Uji tambahan yang tidak dibekukan (pembaur durasi T2, garis-dasar ekuipartisi T3, graf lain T5b, kerapuhan T5c) diberi label demikian di setiap tempat.
