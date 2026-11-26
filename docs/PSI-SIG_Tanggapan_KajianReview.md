# Tanggapan atas Kajian Review: sebelas temuan diterima, dua obstruksi baru terbukti, satu klaim saya dicabut

*Audit mandiri atas `Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md` (7 September 2026). Setiap
temuan konsekuensial diverifikasi ulang secara independen di sesi ini sebelum diterima — bukan
diterima karena argumennya meyakinkan. Data: `AUDIT_pruning.json`, `AUDIT_verifikasi.json`,
`AUDIT_struktural.json`.*

## 0. Vonis ringkas

Kajian ini adalah review paling produktif yang pernah masuk ke program ini. Ia tidak hanya
menemukan klaim yang terlalu kuat; ia **membuktikan teorema** yang membalik arah salah satu
diagnosis saya, dan menunjuk satu uji yang — setelah saya jalankan — **menggugurkan klaim
lokalitas HC-M** yang saya laporkan sebagai capaian utama program.

| kategori | jumlah | keterangan |
|---|---|---|
| Temuan **DITERIMA setelah verifikasi mandiri** | 11 | semua diverifikasi numerik/analitik di sini |
| **Obstruksi BARU** yang kajian tunjukkan lalu saya buktikan terukur | 2 | teorema-cover, ketakstabilan perluasan-domain |
| Klaim saya yang **DICABUT** | 4 | mekanisme-pemangkasan defisit $d_{MM}$; **diagnosis "artefak seleksi" yang sempat saya tulis sebagai penggantinya** (§1.3); lokalitas HC-M struktural; $SU(2)$ menuntut kuaternionik |
| Temuan yang **dipersempit, bukan ditolak** | 2 | kecukupan empat-syarat; lingkup no-go statik |

Tak satu pun temuan kajian yang saya tolak. Dua tempat saya persempit lingkupnya, dengan alasan
tertulis.

---

![Audit kajian-review: mekanisme defisit d_MM tercabut (sumber masih tak-terdiagnosis); cap-derajat gugur pada dua obstruksi terbukti]({{artifact:art_65622851-8c1c-476f-aeaa-c83ec5b08d3f}})

## 1. Yang paling penting: teorema pemangkasan membatalkan diagnosis saya

### 1.1 Teorema kajian, diverifikasi

Kajian membuktikan: bila setiap sisi $E'$ benar-benar relasi $R_0$, maka $R'=\mathrm{TC}(E')
\subseteq R_0$; dan karena fraksi-keterurutan
$$r(d)=\frac{\Gamma(d+1)\Gamma(d/2)}{2\Gamma(3d/2)}$$
**menurun monoton** pada $d\ge1$, maka $r'\le r_0 \Rightarrow \hat d_{MM}(R')\ge\hat d_{MM}(R_0)$.
**Pemangkasan hanya dapat MENAIKKAN estimator, tak pernah menurunkannya.**

Verifikasi mandiri saya (sprinkling-interval Alexandrov 4D, $N{=}1600$, mutual-cap $k{=}12$):

| besaran | nilai |
|---|---|
| relasi-palsu $|R'\setminus R_0|$ | $\mathbf{0}$ (sesuai teorema) |
| $r_0 \to r'$ | $0{,}1027 \to 0{,}0364$ |
| $\hat d_{MM}$ | $3{,}97 \to \mathbf{5{,}18}$ (**naik**) |

Nilai teoretis terverifikasi juga: $r(2)=0{,}5$, $r(3)=0{,}2286$, $r(4)=0{,}1$ — cocok dengan
gerbang-kalibrasi KONF1 saya ($0{,}5114/0{,}2316/0{,}1025$), sehingga kalibrasi saya sendiri tidak
bermasalah. Yang bermasalah adalah tafsirannya.

### 1.2 Konsekuensi: mekanisme yang saya usulkan MUSTAHIL

Saya melaporkan $d_{MM}=3{,}44$ pada HC-M (dimensi dipasang $=4$) dan mengusulkan mekanisme
"transitive-closure dari link ter-cap over/under-connect relatif orde-sejati". Teorema di atas
**menutup arah itu**: under-connect pada himpunan simpul tetap memberi $\hat d$ lebih **besar**,
bukan lebih kecil. **Mekanisme yang saya usulkan dicabut.**

### 1.3 Sumber sebenarnya: TETAP TAK-TERDIAGNOSIS — dan uji ini juga menutup dugaan saya yang kedua

Kajian §5.3 menunjuk pemilihan-ulang interval sebagai tersangka, dan saya sempat menuliskannya
sebagai diagnosis. **Itu keliru, dan uji saya sendiri yang membuktikannya.** Pada sampel yang
ground-truth-nya sungguh-sungguh 4D:

| prosedur | $\hat d_{MM}$ |
|---|---|
| orde ground-truth, seluruh sampel | $3{,}97$ |
| **interval dipilih oleh relasi model, diukur dengan relasi model** | $\mathbf{3{,}96}$ |
| interval dipilih oleh relasi model, diukur dengan ground-truth | $3{,}04$ |
| KONF1 saya laporkan | $3{,}44$ |

Baris kedua adalah **satu-satunya kanal yang meniru pipeline KONF1** — di sana interval **dan**
pengukuran keduanya memakai orde model. Ia memberi $3{,}96$: **tak ada defisit sama sekali** pada
sampel 4D. Jadi seleksi-interval **tidak** menjelaskan angka $3{,}44$.

Baris ketiga (mengukur ground-truth pada simpul yang dipilih model) menunjukkan bahwa seleksi
**dapat** membiaskan — biasnya $0{,}96$, bahkan lebih besar dari defisit teramati $\approx0{,}56$ —
tetapi itu kanal-campuran yang KONF1 tidak pakai. Ia bukti-kemampuan, bukan bukti-penyebab.

**Status yang jujur:** dua dugaan mekanisme kini tertutup — pemangkasan (oleh teorema §1.1) dan
seleksi-interval (oleh kanal-cocok di atas) — dan **sumber defisit $3{,}44$ tetap tak-terdiagnosis.**
Kandidat yang tersisa dari daftar kajian §5.2, belum satu pun diuji: wilayah-sampel bukan interval
Alexandrov (HC-M memakai kotak), kepadatan tak seragam, **waktu pada kisi-reguler alih-alih
Poisson**, normalisasi atau penyertaan endpoint berubah, titik terisolasi dikeluarkan, atau relasi
tambahan dari simetrisasi. Perbedaan konstruksi yang terakhir itu — kotak dengan waktu kisi-reguler
versus interval Alexandrov dengan sprinkling Poisson — adalah kandidat yang paling saya curigai,
justru karena kontrol saya memakai objek yang berbeda dari HC-M.

**Tindakan:** defisit $d_{MM}$ **dipindahkan** dari "PROBE tentang geometri" menjadi
**"anomali belum-terdiagnosis"** — bukan "artefak seleksi", karena label itu pun tak berdasar. Ia
tidak boleh dikutip sebagai sinyal geometri **maupun** sebagai artefak yang sudah dijelaskan,
sampai protokol audit kajian §10.1 dijalankan pada kode HC-M asal dengan keanggotaan interval
dibekukan lebih dulu.

---

## 2. Dua obstruksi BARU yang saya buktikan terukur — dan keduanya menyerang capaian utama

Ini bagian yang paling mahal bagi program. Kajian menunjuk arahnya; saya jalankan ujinya; hasilnya
lebih keras daripada yang kajian sendiri klaim.

### 2.1 Teorema cover: cap-derajat dan kesetiaan-orde saling meniadakan

Kajian §5.4 membuktikan: untuk $E'\subseteq R_0$, $\mathrm{TC}(E')=R_0$ **jika dan hanya jika**
$E'$ memuat **semua cover** $R_0$. Saya hitung cover ground-truth via
$C_0=R_0\wedge\neg(R_0\circ R_0)$ pada sprinkling 4D $N{=}1600$:

| besaran | nilai |
|---|---|
| derajat-cover maksimum (masuk / keluar) | $\mathbf{148}$ / $\mathbf{164}$ |
| cap HC-M | $12$ |
| simpul yang melampaui cap | $\mathbf{841/1600}$ ($53\%$) |
| cover yang **hilang** di bawah mutual-cap | $\mathbf{80{,}9\%}$ |

Jadi bukan "sebagian kecil orde hilang": **empat-per-lima struktur cover musnah**, dan lebih dari
separuh simpul secara struktural tak mungkin memenuhi cap. Ini konsekuensi **teorema**, bukan
temuan numerik yang bisa diperbaiki dengan $N$ lebih besar atau seed lain.

**Konsekuensi keras untuk DEG1:** teorema $\deg\le k_{\rm in}+k_{\rm out}=24$ tetap benar sebagai
pernyataan tentang graf. Tetapi arti fisisnya berubah — cap itu **membeli** derajat-terbatas
dengan **memusnahkan** orde kausal. Klaim "cap kovarian menekan hub tanpa merusak struktur"
tidak dapat dipertahankan.

### 2.2 Ketakstabilan perluasan-domain: lokalitas HC-M adalah artefak kotak-berhingga

Kajian §5.5 memberi argumen geometris yang, sejauh saya periksa, benar dan fatal: di interior
kerucut, dengan $t=\tau\cosh\chi$ dan $r=\tau\sinh\chi$, elemen volume
$dV=4\pi\tau^3\sinh^2\chi \cdot d\tau \cdot d\chi$ **divergen** bila $\chi$ tak dibatasi. Jadi
"waktu-proper terkecil" bukan "dekat secara operasional", dan pada sprinkling ruang-penuh **tak
ada** tetangga dengan jarak-proper positif terkecil.

Kajian mengusulkan uji yang belum pernah saya jalankan: **bekukan wilayah-pusat, perbesar domain
luar pada kepadatan TETAP.** Saya jalankan (wilayah-pusat $200$ titik dibekukan, $k{=}12$):

| domain $S$ | $N$ | tetangga dari luar wilayah-pusat | Jaccard vs $S{=}1$ |
|---|---|---|---|
| $1{,}0$ | $200$ | $0{,}0\%$ | $1{,}000$ |
| $1{,}5$ | $1012$ | $71{,}7\%$ | $0{,}163$ |
| $2{,}0$ | $3200$ | $87{,}8\%$ | $0{,}079$ |
| $2{,}5$ | $7812$ | $\mathbf{92{,}5\%}$ | $\mathbf{0{,}046}$ |

Himpunan tetangga wilayah-pusat **runtuh total** dan masih menurun. Ini persis perilaku yang
teorema Bombelli–Henson–Sorkin ("keterdiskretan tanpa pemecahan simetri") prediksikan.

**Ini menggugurkan klaim yang saya laporkan sebagai capaian utama.** HC-M hanya pernah diuji pada
limit **kotak-tetap dengan kepadatan naik**. Pada limit **domain-tumbuh dengan kepadatan tetap** —
limit yang relevan bagi invariansi Lorentz dan limit kontinum — struktur tetangganya tidak stabil.
Nilai $p_L=0{,}197$ yang saya laporkan adalah properti kotak-berhingga, bukan properti struktural.

Kajian menyatakan ini secara hati-hati ("belum menjamin limit Lorentz yang bebas pengaruh batas").
Setelah menjalankan ujinya, saya menyatakannya lebih keras: **pada limit yang benar, HC-M gugur.**

---

## 3. Temuan yang diterima setelah verifikasi

### 3.1 Kovarian: data-quenched saja TIDAK cukup

Kontra-contoh kajian saya jalankan verbatim (tanda $s{=}0$, $a{=}2$, $b{=}3$, $c{=}1{,}1$; aturan
"sambung ke titik terdahulu terdekat"):

- urutan $s,a,b,c$: sisi $\{sa, ab, ac\}$, urutan-derajat $(1,1,1,3)$
- urutan $s,b,a,c$: sisi $\{sb, ab, ac\}$, urutan-derajat $(1,1,2,2)$

Hanya **2 sisi** berbeda — jadi ini konsisten dengan pengukuran $O(1)$ saya — tetapi grafnya
**tak isomorfik**. Kajian benar pada poin yang lebih penting: **fraksi-perubahan $O(1/N)\to0$
bukan kovariansi eksak.**

**Tindakan:** KOV-a diturunkan statusnya dari "teorema kovarian-sejati" menjadi **"kovarian
asimtotik dalam metrik fraksi-sisi"**. Kriteria yang benar adalah usulan kajian §6.2 — komutasi
pembaruan untuk kejadian yang independen-kausal, $T_aT_b(G)\cong T_bT_a(G)$, sehingga semua
*linear extension* dari poset yang sama memberi hasil sama (argumen transposisi-bertetangga baku).
Ini persis rumusan kovariansi-umum-diskret Rideout–Sorkin, dan saya adopsi sebagai definisi
pengganti.

### 3.2 Kapasitas TIDAK membatasi derajat — dan KAP-a gugur sebagaimana dibekukan

Kontra-contoh graf-bintang kajian benar: pusat menyimpan satu bit, $n$ daun membaca bit **yang
sama**; kapasitas satu bit, derajat $n$. Informasi antar-sisi berkorelasi penuh, jadi tak ada
batas.

Ini menyerang KAP-a yang saya bekukan sehari sebelumnya. Premisnya — "tiap relasi membawa
$\ge b$ bit **independen** yang tersimpan di simpul" — memang menanggung seluruh beban, dan tidak
otomatis. Versi sah adalah §4.2 kajian, dengan tiga premis eksplisit: kapasitas terbatas seragam
terhadap $N$, $b$ berbatas-bawah positif, dan independensi **serta** penyimpanan lokal benar-benar
berlaku.

Yang menguatkan: kajian **independen menemukan tegangan yang sama** yang saya bekukan sebagai
KAP-c — jika $24$ sisi dimaknai $24$ port satu-bit independen, dibutuhkan $D_v\ge2^{24}$; jika
simpul tetap satu qubit, tafsiran port harus dilepas. Membekukan tegangan itu sebelum data
terbukti benar; tetapi KAP-a sebagaimana tertulis **tidak berdiri**.

### 3.3 Komutan struktur kompleks: $SU(2)$ TIDAK menuntut kuaternionik

Saya hitung langsung untuk $J$ pada $\mathbb{R}^4$ dengan $J^2=-I$:

| besaran | hasil |
|---|---|
| $\dim_{\mathbb{R}}$ komutan di $\mathrm{End}_{\mathbb{R}}$ | $\mathbf{8}$ ($=\dim_{\mathbb{R}}M_2(\mathbb{C})$) |
| $\dim$ komutan **ortogonal** | $\mathbf{4}$ ($=\dim\mathfrak{u}(2)$, memuat $\mathfrak{su}(2)$) |
| $\dim\mathfrak{u}(1)$ | $1$ |

Kajian benar. Ada **dua** kesalahan berbeda, dan keduanya saya koreksi:

1. **Kesalahan program:** dokumen `PSI-SIG_Analisis_MakalahImajiner.md` menulis komutan $U(n)$
   dengan benar, tetapi menyimpulkan "$SU(2)$/$SU(3)$ **menuntut** struktur kuaternionik". Itu
   tidak sah — satu $J$ pada dimensi real $\ge4$ sudah memberi $U(2)\supset SU(2)$.
2. **Kesalahan saya:** rangkuman-review yang saya tulis memadatkannya menjadi "satu $J^2{=}-I$
   memberi komutan $U(1)$ **saja**" — menghapus syarat dimensi dan menjadikannya klaim
   tanpa-syarat.

**Konsekuensi untuk CLIF:** premis P1 (substrat $\cong M_2(\mathbb{C})\cong\mathbb{C}\otimes
\mathbb{H}$) **melemah lebih jauh**. Motivasinya bertumpu pada "grup-gauge SM memaksa
kuaternionik"; bagian $SU(2)$ dari motivasi itu kini gugur. P1 tetap TERBUKA, dan sekarang dengan
dukungan yang lebih sedikit daripada sebelumnya.

### 3.4 $K_{\rm skew}$ tidak memilih signature

Kajian benar: $K^\top=-K$ pada ruang berhasil-kali-dalam Euclidean berarti $K\in\mathfrak{so}(N)$,
dan $\exp(sK)$ mempertahankan norma **positif**. Syarat generator Lorentz adalah
$K^\top\eta+\eta K=0$, yang **berbeda**. Sebutan "bivektor" menuntut ruang vektor dan bentuk
bilinear acuan; antisimetri matriks pada ruang-simpul tidak menetapkan bahwa ia bivektor
ruang-singgung fisis berdimensi empat. Satu $K$ juga tidak otomatis membangkitkan seluruh
$\mathrm{Cl}^0$.

**Tindakan:** motivasi P2 di CLIF §6.2 — "$K_{\rm skew}$ antisimetrik $=$ bivektor $\Rightarrow$
$\mathrm{Cl}^0$" — **dicabut sebagai argumen**. P2 turun dari "ASUMSI-bermotivasi" menjadi
**"ASUMSI tanpa motivasi yang bertahan"**. CLIF-a dan CLIF-b (teorema klasifikasi) **tidak
terpengaruh**; yang terpengaruh adalah alasan memilih rute subaljabar-genap, sehingga realisasi
bersaing $n{=}3$ kini setara-kuat.

### 3.5 Rute Hermitian–determinan lebih baik daripada rute saya

Kajian §3.4 memberi jalur langsung: pada $\mathcal{H}_2=\{X\in M_2(\mathbb{C}):X=X^\dagger\}$,
$\det X=(x^0)^2-|\boldsymbol{x}|^2$ secara kanonik, kerucut matriks-positif $=$ kerucut Lorentz
masa-depan, dan $X\mapsto AXA^\dagger$ untuk $A\in SL(2,\mathbb{C})$ mempertahankan keduanya
dengan kernel $\{\pm I\}$.

Ini **lebih baik** daripada rute CLIF: bentuk Lorentz muncul tanpa memilih $\mathrm{Cl}^0$, jadi
ia tidak bergantung pada P2 yang baru saja gugur. Kajian juga jujur tentang batasnya, dan saya
setuju: yang diperoleh adalah geometri **ruang matriks observabel**, bukan geometri posisi
kejadian; $\mathrm{Tr}(X)$ belum waktu fisis; boost umum berasal dari $SL(2,\mathbb{C})$
non-uniter; dan memilih determinan sebagai interval fisis adalah jembatan tafsir yang perlu
dibenarkan — bentuk positif lain seperti $\mathrm{Tr}(X^2)$ tetap ada.

**Tindakan:** rute Hermitian–determinan diadopsi sebagai formulasi-utama; CLIF menjadi
klasifikasi-pendukung.

### 3.6 Rekonstruksi kuantum: premis saya tidak lengkap

Kajian benar bahwa ringkasan tiga-syarat saya di KAP-b tidak memuat seluruh premis
Masanes–Müller–Augusiak–Pérez-García: masih dibutuhkan deskripsi keadaan berhingga, keteramatan
semua efek yang diizinkan matematis, larangan pengodean simultan, dan interaksi reversibel antar
dua unit. **Tindakan:** KAP-b diperbaiki dengan daftar premis penuh, dan rantai pembuktian
dipisah menjadi lima langkah yang tidak boleh dilebur.

### 3.7 Sektor kuantum: batas Tsirelson adalah aljabar, bukan fisika graf

Saya verifikasi identitas
$$\mathcal{B}^2=4I-[A_0,A_1]\otimes[B_0,B_1]$$
pada operator refleksi acak (deviasi maksimum $2{,}7\times10^{-15}$). Batas $2\sqrt2$ mengikuti
dari $A_i^2=B_j^2=I$ **saja**. Tak ada sifat Laplacian yang dipakai.

Lebih tajam lagi, saya verifikasi kontra-contoh degenerasi kajani pada $K_4$
($L_{\rm sym}=I-\frac13(\mathbf{1}\mathbf{1}^\top-I)$, nilai-eigen $4/3$ bermultiplisitas 3):

| keadaan | residu eigen | CHSH maksimum |
|---|---|---|
| $u=|0\rangle\otimes|-\rangle$ (produk) | $0$ | $2{,}0000$ |
| $v=(|01\rangle-|10\rangle)/\sqrt2$ (singlet) | $0$ | $2{,}8284$ |

Keduanya di **ruang-eigen yang sama**. Jadi graf dan nilai-eigen **tidak menentukan**
keterjeratan — dibutuhkan aturan-persiapan yang memilih keadaan dan struktur subsistem yang
menjelaskan produk-tensor.

**Tindakan:** A1 diturunkan dari "mekanika kuantum lahir dari graf" menjadi **"uji-konsistensi
implementasi dan kelas-keadaan yang dipilih"**. Klaim "keadaan-terjerat yang lahir sebagai
eigenvektor" harus menyertakan aturan-persiapan. Uji wajib yang kajian usulkan — memutar basis
ortonormal dalam setiap subruang degenerat dan me-relabel simpul — saya terima sebagai gerbang
baru untuk setiap observabel yang diklaim intrinsik.

Saya juga terima koreksi tentang resolusi-Bell: eigenvektor global bukan bukti nonlokalitas
(Hamiltonian lokal biasa pun punya eigenvektor global). Untuk mengklaim resolusi, model harus
menyediakan $A(a,b,\lambda)$, $B(a,b,\lambda)$, distribusi $\lambda$, dan menyatakan asumsi Bell
mana yang gagal. Yang program ini punya adalah **sketsa**, bukan model.

### 3.8 Heisenberg: batas, bukan kejenuhan

Robertson memberi $\Delta X\Delta P\ge\frac{\hbar}{2}|1-\langle L_{\rm sym}\rangle|$. Saya
verifikasi kontra-contoh kajian pada $K_4$ ($X=\mathrm{diag}(0,1,3,7)$,
$P_{ij}=iS_{ij}/(x_i-x_j)$): residu komutator $1{,}4\times10^{-16}$, $\langle L\rangle
\approx10^{-16}$, tetapi $\Delta X\Delta P=0{,}766614 \ne 0{,}5$. **Kejenuhan tidak mengikuti dari
komutator.** A10 menuntut eksibisi keluarga-keadaan yang menjenuhkan.

Saya juga terima analisis jejak kajian §7.4, termasuk kehati-hatiannya: $\mathrm{Tr}(L_{\rm sym})
=N$ untuk graf sederhana, jadi $\mathrm{Tr}(I-L)=0$ dan tak ada kontradiksi global. Obstruksi
yang sah lebih halus — $X$ dan $P$ tak mungkin sekaligus tertutup pada subruang IR berhingga,
karena $\mathrm{Tr}$ sisi-kanan pada proyektor $\Pi$ adalah $i\hbar\sum(1-\lambda_a)\ne0$. Ini
sasaran analitik konkret dan saya catat sebagai utang baru.

### 3.9 Jacobson belum menurunkan Einstein

Diterima. Derivasi Jacobson menuntut $\delta Q=T\ dS$ pada **semua** horizon Rindler lokal,
entropi sebanding luas, dan temperatur Unruh, dengan $\delta Q$ sebagai fluks kalor melintasi
horizon. Kecocokan $R^2=0{,}999999$ sepanjang **satu** aliran-Ricci menguji satu relasi numerik
sesuai definisi $U,T,S$ yang dipakai — bukan konstruksi itu. A4 diturunkan menjadi
**"relasi-termodinamik terverifikasi pada satu aliran"**.

### 3.10 Pilihan Laplacian dan objek yang diukur

Diterima. P1–P4 tidak memilih bobot, ukuran simpul, waktu difusi, atau relasi operator-energi;
keluarga $(L_\mu f)(v)=\mu_v^{-1}\sum_u w_{vu}[f(v)-f(u)]$ sama-sama intrinsik. Dan hubungan umum
$d_s=2d_H/d_w$ berarti $d_s=d_H$ menuntut $d_w=2$ — sehingga tuntutan "semua estimator wajib
sama" hanya sah bila objek dan rezimnya sama. Ini juga mempertajam pertanyaan yang saya ajukan
sendiri: bila graf adalah irisan spasial, target $d_s$ mungkin $3$, bukan $4$.

### 3.11 Sektor materi dan panah-waktu

Diterima seluruhnya, dan ini menyentuh entri Kelas-A yang belum pernah diaudit sekeras ini:
jumlah bilangan Betti torus-4 ($1{+}4{+}6{+}4{+}1=16$) **belum** mengidentifikasi spinor khiral
$SO(10)$ — dibutuhkan aksi generator, medan bilangan, multiplet, khiralitas, dan definisi
kopling; pembatalan anomali menuntut representasi dan muatan yang benar termasuk anomali kubik
dan campuran; $\sin^2\theta_W=3/8$ menuntut normalisasi generator dan skala energi. Dan
antisimetri $K^\top=-K$ memberi $d(z^\top z)/ds=0$ — **tak ada** panah-waktu yang mengikuti
darinya.

---

## 4. Dua tempat saya persempit temuan, bukan menolaknya

### 4.1 Kecukupan empat-syarat: benar, tetapi kecukupan tak pernah diklaim

Kontra-contoh $C_N$ saya verifikasi: $C_{200}$ berderajat $2$, $b_1=1$, diameter $100\propto N$,
definisi intrinsik — lulus keempat syarat, berdimensi $1$. Kajian **benar** bahwa empat syarat
tidak cukup.

Persempitan: dalam dokumen program keempatnya disebut **syarat admisibilitas** (yaitu perlu),
dan §5.3(a) rangkuman menyatakan dimensi masih dipasang. Jadi kecukupan tidak pernah diklaim.
Yang saya terima sebagai **tambahan nyata** adalah dua kriteria yang kajian usulkan —
**kesetiaan statistik interval-kausal terhadap volume**, dan **limit operator** — plus kestabilan
multi-skala. Itu menjawab persis pertanyaan yang saya ajukan di §8.6 rangkuman ("adakah syarat
kelima?"), dan keduanya masuk sebagai syarat 5 dan 6.

Saya juga terima koreksi terkait: eksperimen kerucut-vs-bola **tidak** membuktikan struktur
Lorentz prasyarat bagi semua lokalitas — kisi Euclidean adalah contoh lokalitas metrik yang sah.
Yang ditunjukkan adalah kebutuhan struktur kausal tertentu **dalam kelas aturan-tumbuh yang
diuji**. Klaim §4.4 saya dipersempit ke lingkup itu.

### 4.2 No-go statik: lingkup ada di makalah, hilang di label

Kontra-contoh $F(G)=[\hat d(G)-4]^2$ benar sebagai serangan terhadap prosa "tak ada fungsional
statik apa pun".

Persempitan: makalah asal **sudah** menyatakan lingkupnya — mekanismenya adalah momen-spektral
rendah yang terkunci ($\langle\lambda\rangle=1$, $\langle\lambda^2\rangle=1+1/k$) sehingga
fungsional-statik menjadi buta-dimensi/monoton, dan batas-keberlakuannya berbunyi "no-go untuk
kelas-statik yang diuji". Kontra-contoh kajian berada **di luar** kelas itu (ia memakai estimator
dimensi, yaitu informasi ekor-IR, dan memasang target $4$).

Jadi teoremanya bertahan; yang salah adalah **label**. Entri A25 dan narasi rangkuman saya
menuliskannya tanpa kelas-hipotesis. Label diperbaiki menjadi kelas eksplisit: *fungsional dari
momen-spektral rendah, tanpa target-dimensi terpasang.*

---

## 5. Yang kajian benar nyatakan belum selesai

Saya setuju tanpa keberatan: derivasi $M_2(\mathbb{C})$ dari PSI, kemunculan manifold dari aturan
intrinsik, seleksi dimensi empat, persamaan Einstein lengkap, dinamika gauge, dan satu hasil
aktual pengukuran — semuanya tetap terbuka.

Saya juga terima catatan tentang status arsip: rangkuman yang saya kirim bukan arsip reproduksi
(kode, definisi observabel, bukti lengkap, pra-registrasi, dan data mentah tidak terlampir), jadi
angka $26$ LOLOS dan $21$ DIFALSIFIKASI wajar diperlakukan sebagai laporan penulis. Dan saya
terima poin metodologis penutupnya: **banyaknya hasil gagal bukan ukuran kebenaran**. Rasio
B-terhadap-A yang saya sebut "ciri sehat" hanya menunjukkan mekanisme koreksi berjalan; ia bukan
bukti kebenaran, dan tidak boleh dipakai sebagai argumen pendukung teori.

---

## 6. Program kerja hasil audit ini

Urutan mengikuti usul kajian §10, dengan dua sisipan dari hasil yang saya buktikan di §2.

1. **Audit relasi HC-M (prioritas-1, sesuai §10.1).** Bekukan keanggotaan interval **lebih dulu**;
   hitung FP dan FN terhadap orde ground-truth secara terpisah; ukur estimator pada interval
   ground-truth yang sama; baru laporkan versi interval-terpilih beserta selisihnya. Gerbang
   matematisnya tidak butuh toleransi statistik: bila setiap sisi adalah relasi $R_0$ tetapi
   $\mathrm{FP}>0$, ada kesalahan konstruksi; bila pada $V$ yang sama diperoleh $r'>r_0$,
   definisi atau implementasi tidak konsisten.
2. **Uji perluasan-domain sebagai gerbang WAJIB (sisipan dari §2.2).** Setiap klaim lokalitas
   ke depan harus lolos limit domain-tumbuh/kepadatan-tetap, bukan hanya kotak-tetap/kepadatan-naik.
   Berdasarkan hasil §2.2, gerbang ini **mendiskualifikasi $k$-terdekat-waktu-proper** sebagai
   mekanisme attachment. Mencari mekanisme pengganti yang lolos gerbang ini adalah utang baru dan
   berat.
3. **Pisahkan relasi kausal dari jaringan komputasi (usul §5.6).** Berdasarkan §2.1, satu graf
   tidak dapat sekaligus setia-orde dan ber-cap-derajat. Relasi kausal diuji terhadap orde dan
   volume; jaringan komputasi dibatasi sumber daya dan diuji terhadap ketepatan observabel. Ini
   usulan arsitektur yang harus **diturunkan dari atau ditambahkan pada** postulat — bukan
   dianggap sudah ada di PSI.
4. **Definisi operasional unit informasi (§10.2).** Tetapkan apakah unit elementer adalah simpul,
   sisi, kejadian-pembaruan, atau wilayah kecil; lalu keadaan, pengukuran, efek, subsistem,
   interaksi independen. Baru setelah itu premis rekonstruksi dan batas kapasitas dapat diuji.
   Ini prasyarat KAP.
5. **Kovarian versi komutasi (§6.2).** Ganti kriteria fraksi-sisi dengan komutasi pembaruan
   independen-kausal; uji enumeratif pada semua keadaan kecil; bukti untuk ukuran umum tetap
   utang.
6. **Rute Hermitian–determinan (§10.4).** Definisikan pemetaan intrinsik dari perbedaan kejadian
   ke $\mathcal{H}_2$, uji terhadap kerucut kausal, lalu sediakan ukuran volume, skala panjang,
   dan operator propagasi.
7. **Prediksi baru ditunda** sampai fondasi stabil, sesuai §10.5.

**Keputusan tentang KAP:** pra-registrasi KAP (sha256 `ec137e20`) **dibekukan-mati, tidak
dihapus** — KAP-a gugur pada premisnya (§3.2) dan KAP-b tidak memuat premis penuh (§3.6), jadi
menjalankannya sekarang akan menguji pernyataan yang sudah diketahui cacat. Ia dicatat sebagai
versi-gagal, dan penggantinya menunggu langkah 4.

---

## 7. Batas-keberlakuan audit ini

Verifikasi saya memakai satu seed per titik dan $N\le1600$ (cover, pemangkasan) serta wilayah-pusat
$200$ titik dengan empat ukuran domain. Ini diagnostik-arah — cukup untuk menetapkan tanda
ketaksamaan dan menutup mekanisme, tidak cukup untuk menetapkan eksponen atau ketidakpastian
model. Konstruksi yang saya uji mengikuti gagasan mutual-cap $\tau^2$ pada interval Alexandrov;
HC-M asal memakai waktu pada kisi-reguler dalam kotak, sehingga perbedaan konektivitas bukan
reproduksi langsung. Yang **tidak** bergantung pada detail ini adalah dua konsekuensi teorema
(arah pemangkasan, obstruksi cover), karena keduanya eksak.

Kebaruan juga perlu dipisahkan, sesuai catatan kajian sendiri: hubungan matriks Hermitian $2\times2$,
$SL(2,\mathbb{C})$, dan geometri Minkowski adalah matematika yang telah lama dikenal. Nilainya di
sini adalah memperjelas struktur argumen, bukan penemuan hubungan itu.
