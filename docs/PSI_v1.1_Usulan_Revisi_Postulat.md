# Usulan revisi postulat — PSI v1.1

*10 Desember 2026. Usulan, belum diterapkan pada makalah. Dasar: makalah PSI v1.0 (19 November 2026), dokumen
`PSI-0_Kiralitas_Graf_Lengkap.md`, dan tiga uji hari ini: penutup nilpoten, memori lokal (prereg `ae273e29`),
keunikan bibit (prereg `d04f993f`). Status H-RW: v1 (`d3c176f9`) GUGUR pada U2 (3,678 < 3,70); v2 (`93998250`, tidak buta) SEBAGIAN: Grover z=1,006, d=3,805, rasio front 1,018; DFT d=3,627.*

## 0. Koreksi sebelum merevisi

Di PSI v1.0, K4 **bukan postulat**. K4 sudah diturunkan sebagai Proposisi 1 dari PSI III (ketahanan siklus) dan PSI IV
(minimalitas). Pernyataan saya sebelumnya bahwa "postulat K4 dicabut" keliru. Revisi di bawah karena itu bersifat
**menambah dan menajamkan**, bukan mengganti fondasi bibit.

## 1. Ringkasan perubahan

| butir | v1.0 | v1.1 (usulan) | jenis perubahan |
|---|---|---|---|
| PSI I | keutamaan informasi relasional | tetap | — |
| PSI II | graf sederhana, terhubung, kesetaraan pelabelan | tetap; ditambah alasan: relasi rangkap memuat informasi "berapa kali", jadi bibit berinformasi minimal wajib sederhana | pembenaran |
| PSI III, IV | ketahanan siklus, minimalitas → K4 (Proposisi 1) | tetap | — |
| **Proposisi 2 (baru)** | — | kristal penutup abelian maksimal $K_n$ kiral ⇔ $n$ genap; kristal $K_4$ kiral | teorema baru |
| **Proposisi 3 (baru)** | — | konvergensi seleksi: tiga himpunan prinsip berbeda memberi $K_4$ | teorema baru |
| PSI V | arus bersih (tanpa label, tanpa urutan) | tetap; ditambah Proposisi 4 tentang apa yang ia singkirkan | penajaman |
| PSI VI | waktu relasional, pencatat stokastik klasik | **kandidat VI′**: waktu = arah langkah proses uniter lokal tanpa parameter; berlaku hanya bila H-RW tegak | bersyarat |

## 2. Proposisi baru

**Proposisi 2 (kiralitas bibit lengkap).** Untuk $\pi\in S_n=\mathrm{Aut}(K_n)$, $\det_{H_1}(\pi)=\mathrm{sgn}(\pi)^n$. Maka
kristal $K_n$ kiral tepat bila $n$ genap. Bukti di `PSI-0_Kiralitas_Graf_Lengkap.md` §1; dicek numerik untuk $n=4$–$8$.
Akibat: kristal yang dilahirkan bibit Teori Idris **tidak punya simetri cermin**. Ini akibat, bukan asumsi.

**Proposisi 3 (konvergensi seleksi).** Tiga jalur sampai pada $K_4$:

1. PSI III ∧ PSI IV (makalah v1.0).
2. Informasi minimal (graf lengkap) ∧ punya siklus ∧ kiral ∧ minimal. Kiralitas menyingkirkan $K_3$ (1D).
3. Simetri penuh (transitif-simpul, isotropi lokal penuh) ∧ sederhana atau kiral ∧ minimal (uji keunikan atas 25 graf
   sampel; bukan enumerasi lengkap).

Tafsiran: ini dukungan untuk pandangan "terpaksa". Bibit tidak dipilih karena cantik dan tidak diundi; beberapa prinsip
yang berbeda menyempit ke struktur yang sama.

**Proposisi 4 (yang disingkirkan PSI V).** Untuk bibit $K_4$, menurut rumus Bass–Guivarc'h dan uji memori lokal:

| aturan memori | grup | dimensi |
|---|---|---|
| arus bersih tak terbatas (PSI V) | $\mathbb Z^3$ | 3 (terukur 2,998) |
| arus + fase luas kompak (mod $q$) | hampir abelian | 3 (terukur turun menuju 3) |
| arus mod $q$ saja (label kompak) | hingga | 0 |
| arus + pencacah luas tak terbatas | nilpoten | 5, 7, atau 9 |
| urutan penuh | bebas (pohon) | tak hingga |

Dengan ketiga arus dipertahankan, **dimensi 4 mustahil** pada jalur grup: setiap komutator menambah minimal 2. PSI V setara
dengan pernyataan bahwa memori urutan tidak tumbuh tanpa batas. Fase kompak tidak merusaknya. Ini menajamkan PSI V, tetapi
**tidak menurunkannya**.

## 3. Kandidat PSI VI′ (bersyarat)

**PSI VI′.** Waktu bukan dimensi pertumbuhan graf keadaan. Waktu adalah arah langkah suatu proses uniter lokal tanpa
parameter pada graf keadaan. Dimensi ruang-waktu efektif = 1 (proses) + 3 (grup).

Status: **DITERAPKAN (19 Des 2026, keputusan Pak Syams; tidak buta)** — ~~usulan, belum diterapkan~~ (H-RW v1 gugur, v2 sebagian). Diterapkan hanya bila uji H-RW tegak: sebaran balistik, dimensi intan kausal
3,85–4,15 dari massa amplitudo nyata, dan rasio laju front ≤ 1,05. Bila H-RW gugur, PSI VI v1.0 dipertahankan.

*Pembaruan 17 Des 2026 (proses D2-diskret, §3b):* H-RW v4 ($L=150$, $T=330$) memberi balistik $z=0{,}9996$ dan dimensi $3{,}955$ (lolos dua syarat pertama), rasio front $1{,}055$ (syarat ketiga belum, masih turun). Status tetap: **belum diterapkan**. Lihat `PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md`; keputusan tentang syarat front ada pada Pak Syams.

*Pembaruan 17 Des 2026 siang:* **Teorema 3+1** (makalah §4.44) menunjukkan bahwa di bawah PSI V, VI′, dan VI′-M, dimensi ruang-waktu efektif tepat $1+3$: ruang $=\beta_1(K_4)=3$, waktu = satu proses. Ini mengubah status kalimat "Dimensi ruang-waktu efektif = 1 (proses) + 3 (grup)" di atas, dari usulan menjadi **akibat teorema bersyarat**. Syarat penerapan PSI VI′ yang tersisa hanya isotropi front.

*Keputusan 19 Des 2026 07:30 WITA (Pak Syams):* syarat ketiga dirumuskan ulang. ~~rasio laju front ≤ 1,05 (jari-jari massa 99%)~~ *[tersalip: estimator massa 99% bergantung keadaan awal, $1{,}057$ lawan $1{,}262$ pada keadaan a dan b, jadi bukan ukuran kerucut]*. **Syarat baru:** rasio front-ε ≤ 1,05, yaitu nisbah jari-jari terjauh dan terdekat dengan peluang per sel $\ge p_\varepsilon$ ($p_\varepsilon\le10^{-10}$), dalam kerucut 20° atas 48 arah Fibonacci, pada waktu yang lolos gerbang tepi kotak. **Terpenuhi** pada Uji Front Lieb–Robinson (prereg `de6139f6`, `PSI-SIG_UjiFrontLR_D2_2026-12-19.md`): $1{,}020$ dan $1{,}014$ ($10^{-12}$, $T=250$), $1{,}010$ dan $1{,}008$ ($10^{-10}$, $T=300$). **Catatan jujur:** estimator ini dipilih sesudah hasil lama terlihat, jadi penerapan ini **tidak buta**. Konfirmasi buta: Konjektur 57 (neraca D17) pada $L\ge250$ dengan keadaan awal lain; bila rasio berhenti di atas $1{,}02$, penerapan ini dicabut dengan penanda. Dengan ini ketiga syarat PSI VI′ terpenuhi dan Teorema 3+1 tidak lagi menggantung pada syarat front.

## 3b. Keputusan 17 Desember 2026: pelengkap PSI VI′ (Prinsip Satu Metrik)

*Diputuskan Pak Syams, 17 Des 2026 11:07 WITA, atas dasar `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md` dan `PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md` (prereg `663f9418`).*

**PSI VI′-M (Prinsip Satu Metrik).** Proses uniter lokal PSI VI′ bekerja pada seluruh kompleks sel kristal $K_4$ (simpul, sisi, muka dekagon dari PSI V, ubin), bukan hanya pada busur. Semua lapis sel membaca bobotnya dari satu sumber, yaitu bintang Hodge realisasi standar kristal (yang lolos uji tambalan): $w_0=1$, $w_1=4$, $w_2=1/4$, $w_3=1$ per sel, dengan volume sel $V=4$.

- **Status:** postulat tambahan, diterima sebagai arah kerja. Ia tidak menambah parameter karena realisasi standar kanonik.
- **Isi yang sudah teruji:** di waktu kontinu, prinsip ini memberi laju IR yang sama untuk sektor skalar, foton, dan ubin, yaitu $c=1$ (teorema + numerik, D2 R1–R3). Bobot kombinatorik murni (normalisasi derajat) memberi rasio foton/skalar 4 dan tertutup.
- **Keputusan ikutan:** (1) versi waktu diskret dibangun dan diuji sebagai langkah berikut; (2) hasil yang bersandar pada jalan Grover di busur (laju $1/\sqrt6$, C10, Uji J1, L1b R4) diperiksa ulang di bawah proses baru.
- **Hubungan dengan PSI VI′ lama:** jalan Grover di busur menjadi kasus khusus yang ~~merupakan proses waktu program~~ *[tersalip 17 Des 2026: diganti proses pada seluruh kompleks; hasil strukturalnya diperiksa ulang, bukan dibuang]*.

## 3c. Keputusan 17 Desember 2026 sore: aturan isi vakum (V1)

*Diputuskan Pak Syams, 17 Des 2026 13:21 WITA, atas dasar `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md` (prereg `612a8985`).*

**V1 (aturan isi vakum).** Vakum adalah laut Dirac operator Hodge–Dirac $D=d+\delta$ pada kokantai kompleks sel kristal $K_4$ (20 orbital per sel), berstatistik fermion. Matriks korelasinya $C=(1-\operatorname{sgn}D)/2$.

- **Status:** postulat kerja. Belum diturunkan dari PSI I–VI′; utang U-Isi-Vakum tetap terbuka untuk penurunannya. Tidak menambah parameter: vakum ini bebas dari bobot per-lapis dan dari $\kappa$ (Lema 25).
- **Isi yang sudah teruji:** hukum luas entropi keterjeratan, dengan $\eta=0{,}250$–$0{,}311$ pada lima potongan (C12).
- **Yang tidak ikut diputuskan:** V2 (entropi keterjeratan = Bekenstein–Hawking) tetap hipotesis.
- **Catatan kritis agen (belum diputuskan):** V1 seperti tertulis mengisi semua sektor dengan statistik fermion, termasuk moda 1-kokantai transversal yang di A30 dibaca sebagai foton. Foton di alam berstatistik Bose (hukum radiasi Planck). Jadi cakupan V1 harus dipilih:
  - (a) V1 berlaku untuk medan materi Dirac–Kähler, dan foton dikuantisasi terpisah sebagai boson pada kompleks sel yang sama; atau
  - (b) V1 berlaku untuk semua sektor, dan pembacaan "foton siklus = foton" gugur.
- **Keputusan cakupan (Pak Syams, 17 Des 2026 13:25 WITA): pilihan (a).** V1 berlaku untuk medan materi Dirac–Kähler pada seluruh kompleks sel (20 orbital per sel, fermion). Foton adalah medan boson terpisah pada 1-kokantai (sisi) kompleks yang sama, dengan dispersi dari $d_1$ yang sama. Harga yang dicatat: aturan "siapa boson, siapa fermion" dipasang, belum diturunkan (utang U-Spin-Statistik); angka $\ell/\ell_P$ di C12 baru memuat bagian fermion (utang U-Entropi-Boson). Postulat kerja ini dapat dicabut dengan penanda bila uji menolaknya.

## 3d. Kandidat 19 Desember 2026: PSI-Angkat (belum diputuskan)

**PSI-Angkat.** Keadaan awal alam semesta adalah angkatan bibit: salinan satu sel bibit yang sama di setiap sel kristal (bacaan M1 dari informasi minimal). Dasar: `PSI-SIG_UjiSatuDomain_K4_2026-12-19.md` (Lema 52–55; prereg tahap 2 v2 `b89a85d7`, tidak buta). Akibatnya: satu domain Néel tanpa dinding, asalkan kelebihan energi angkatan tidak melelehkan tata Néel; jendela ini hanya ada pada kopling sangat kuat ($x\le0{,}49\,x_v$ untuk I-1), dan di sana $\ell/\ell_P\le0{,}35$. **Status: kandidat, dicatat sebagai arah; belum postulat kerja.** Belum diuji: keadaan pra-termal (tanpa termalisasi).

## 3e. Keputusan 19 Desember 2026: nama dan definisi Driston (jalur $K_4$)

*Nama diputuskan Pak Syams, 19 Des 2026 09:41 WITA. Dasar: `Definisi_Driston_K4_2026-12-19.md`. Dijahit 19 Des 2026 21:11 WITA.*

**Driston.** Batu penyusun terkecil teori di jalur $K_4$:

- **D1 (benda).** Satu orbital kompleks sel kristal $K_4$: satu $p$-sel, $p\in\{0,1,2,3\}$, beserta satu moda fermion.
- **D2 (isi).** Ruang keadaannya $\mathbb C^2$ (kosong atau terisi); kapasitasnya satu bit; muatannya terhadap latar netral $\pm\tfrac12$.
- **D3 (hubungan).** Dua Driston berhubungan bila selnya berinsiden dan berselisih dimensi satu: 84 ikatan per sel satuan.
- **D4 (gradasi).** $S=(-1)^p$: genap untuk simpul dan muka, ganjil untuk sisi dan ubin.

Per sel satuan ada 20 Driston: 4 simpul, 6 sisi, 6 muka, 4 ubin.

- **Status:** definisi, bukan postulat baru. Ia memberi nama pada bahan yang sudah dipakai PSI V (kompleks sel), PSI VI′-M (seluruh kompleks), dan V1 cakupan (a) (statistik fermion). Yang dipasang tetap dipasang: statistik fermion belum diturunkan (U-Isi-Vakum, U-Spin-Statistik).
- **Penanda tersalip:** ~~Driston = sepasang fungsional entropi pada spektrum $L_{\rm sym}$~~ *[tersalip untuk jalur $K_4$, 19 Des 2026: nama dipakai ulang. Hasil garis lama yang memakai kata itu (makalah §4.35, §5.3; neraca D3; utang "Driston/waktu") tetap terbaca dengan arti lamanya.]*
- **Yang sudah teruji tentang Driston:** tidak berpindah dan tidak punya energi diam (Lema 69); keadaan bit klasik berada sekitar satu energi Planck per Driston di atas laut Dirac, bersyarat C12 (Lema 74); bit awalnya larut ke korelasi (Lema 75–77) dengan hukum $t^{-1}$ pada simpul dan ubin (Lema 78, B42).

## 3f. Kandidat 19 Desember 2026: PSI-E (belum diputuskan)

**PSI-E (informasi dan energi).** Dasar: `Telaah_Usulan_InformasiEnergi_2026-12-19.md` (Lema 73–75; cek deskriptif, tidak dipra-registrasi).

- **E1.** Entitas dasar adalah satu Driston: satu bit. Sebelum proses berjalan ia hanya memuat informasi; energi adalah laju fase informasi itu di bawah proses, $E=\hbar\varepsilon/\tau$.
- **E2.** Kurs informasi–energi adalah setengah kuantum aksi per langkah terbedakan: $\Delta E\,t_\perp\ge h/2$.
- **E3.** Keadaan awal adalah angkatan klasik bibit (PSI-Angkat). Pada detak pertama ia membawa $\tfrac12S_A\hbar/\tau$ per sel, yaitu sekitar satu energi Planck per bit.

**Status: kandidat, belum postulat kerja.** PSI-E tidak menambah bahan baru; E1 dan E2 adalah pembacaan Lema 21 dan Lema 73, dan E3 bergantung pada PSI-Angkat (§3d) yang juga belum diputuskan. Rumusan gabungan semua postulat kunci dan keputusan yang menunggu ada di `Rumusan_Postulat_Kunci_2026-12-19.md`.

## 4. Yang tidak berubah dan tetap terbuka

- PSI V tetap postulat; angka 3 masih bergantung padanya.
- Kiralitas kristal belum sama dengan kekidalan gaya lemah (Nielsen–Ninomiya: kiralitas bersih di kisi nol).
- Panah waktu tidak disentuh oleh revisi ini.
- Kebaruan Proposisi 2–4 belum diperiksa terhadap literatur; aljabarnya baku.
