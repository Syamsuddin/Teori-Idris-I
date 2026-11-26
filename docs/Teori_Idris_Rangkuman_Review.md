# Teori Idris — Rangkuman Lengkap untuk Review Ahli

**Postulat Supremasi Informasi (PSI) dan Graf Informasi Spektral (SIG)**

*Dokumen ini disiapkan sebagai bahan review oleh fisikawan. Ia sengaja menempatkan penolakan dan
masalah terbuka pada posisi setara dengan hasil positif. Setiap klaim diberi label
status-epistemik; pembaca dipersilakan menyerang bagian mana pun.*

---

## 0. Cara membaca dokumen ini

**Label status yang dipakai konsisten di seluruh dokumen:**

| label | arti |
|---|---|
| **TEOREMA** | terbukti tanpa syarat, dengan uji-jatuh numerik yang gagal-membatalkan |
| **LEMA-BERSYARAT** | terbukti, tetapi bergantung pada premis berlabel TERBUKA |
| **LOLOS** | prediksi falsifiabel yang bisa gagal dan belum gagal |
| **DIFALSIFIKASI** | hipotesis yang ditolak oleh program ini sendiri |
| **AKTIF-BERISIKO** | belum tervonis; teori masih bisa jatuh di sini |
| **BELUM-DIUJI** | prediksi terdaftar, belum dieksekusi |

**Metodologi yang mengikat setiap hasil** (protokol internal, dijalankan konsisten):
pra-registrasi ber-hash SHA-256 dengan pernyataan, ambang, dan titik-gagal dibekukan **sebelum**
data; ambang **tidak digeser** pasca-data; bukti manual ditulis sebelum komputasi; komputasi
berperan **hanya** sebagai uji-jatuh, bukan sumber klaim; estimator wajib lolos gerbang-kalibrasi
pada objek berdimensi-diketahui sebelum dipercaya; dan hasil yang terlalu-bersih diinterogasi
(harness diverifikasi mampu mendeteksi kasus non-nol) sebelum diterima.

**Neraca ringkas (dihitung dari kolom-status setiap baris dokumen-master):**

| status | jumlah |
|---|---|
| ✅ LOLOS | 26 |
| ❌ DIFALSIFIKASI | 21 |
| ⏳ AKTIF-BERISIKO | 9 |
| — BELUM-DIUJI | 11 (+1 sebagian-diuji) |

---

## 1. Postulat: empat pilar

Keempat pilar **tidak pernah diubah** sepanjang program uji. Ini penting secara metodologis:
tidak ada pilar yang direvisi untuk menyelamatkan hasil.

> **P1 — Primitif relasional.** Entitas fundamental adalah **distingsi** dan **relasi**, bukan
> objek berlatar ruang-waktu. Unit informasi (bit) direalisasikan sebagai **sisi** antara dua
> **simpul**. Tidak ada "benda"; hanya pola keterhubungan. (Sejalan realisme struktural ontik.)

> **P2 — Buta-latar.** Tak ada ruang, waktu, atau metrik yang diandaikan *a priori*. Seluruh
> struktur geometris — jarak, dimensi, kausalitas — harus **muncul** dari relasi informasi.
> Konstruksi yang diam-diam meminjam koordinat ambient **melanggar P2**.

> **P3 — Generatif, timeless, kovarian urutan-tumbuh.** Semesta adalah proses generatif yang
> sekaligus dapat dibaca sebagai struktur utuh. Observabel fisis wajib **kovarian terhadap
> urutan-tumbuh**: tak boleh bergantung pada penomoran pembangunan. Ini analog informasional dari
> kovariansi umum.

> **P4 — Determinisme.** Aturan generatif deterministik. Keacakan, bila muncul, epistemik
> (ketidaktahuan pengamat intrinsik), bukan ontik.

### 1.1 Kerangka matematis

Objeknya graf tak-berarah $G=(V,E)$, $|V|=N$. Operator baku:
$$L_{\rm sym} = I - D^{-1/2} A D^{-1/2}$$
simetris, semi-definit-positif, spektrum $\subset[0,2]$. Mode $\lambda\to0$ memikul geometri
skala-besar (IR); $\lambda$ besar memikul struktur UV.

Dimensi **tidak dipostulatkan** — ia diukur dari spektrum lewat estimator independen yang
kesepakatannya menjadi kriteria kekokohan: dimensi-kalor
$d_{\rm heat}(t) = -2 \cdot d\ln K(t)/d\ln t$ dengan $K(t)=\mathrm{Tr}\ e^{-tL_{\rm sym}}$;
dimensi-Hausdorff dari pertumbuhan bola; dan (untuk objek kausal) chain-length serta
Myrheim–Meyer.

Operator kedua yang berperan besar: $K_{\rm skew}$, operator **antisimetrik** penanda
panah-waktu. Sifat antisimetriknya kemudian menjadi kunci pada §6.

---

## 2. Hasil yang berdiri: sektor kuantum dan termodinamika

Bagian ini memuat hasil terkuat program. Semuanya berbentuk prediksi falsifiabel dengan
syarat-gagal eksplisit.

### 2.1 Enam kejenuhan eksak

Kejenuhan eksak lebih kuat daripada kecocokan-angka, karena **tak ada ruang numerik untuk
"hampir gagal"**.

**Batas Tsirelson.** Keadaan-terjerat yang lahir sebagai *eigenvektor* $L_{\rm sym}$ graf
memberi besaran-Bell $S$ yang **jenuh eksak** di $2\sqrt2$, dan pada **28.640 graf** tak
satu pun melampauinya. Ini memisahkan dua kemungkinan yang sering dikacaukan: substrat
memberi mekanika kuantum **sejati**, bukan teori PR-box yang lebih kuat ($S$ bisa $4$).
$97{,}9\%$ keadaan-terjerat memberi $S>2$; semuanya di kurva-Horodecki (residual $10^{-15}$).

Konsekuensi struktural yang layak diperiksa reviewer: eigenvektor adalah sifat **global** graf,
sehingga substratnya deterministik (P4) **tetapi non-lokal**. Lokalitas-Bell gagal di level
substrat, sehingga pelanggaran-Bell muncul **tanpa** superdeterminisme.

**Jacobson.** $\delta U = T\delta S$ terverifikasi $R^2 = 0{,}999999$ sepanjang aliran-Ricci,
$T=2/t$, korelasi $(U,\kappa)=-1$, entropi naik monoton (Perelman). Persamaan Einstein sebagai
persamaan-keadaan, bukan aksioma.

**Heisenberg-IR.** $\Delta X \Delta P \to \hbar/2$ dari komutator $[X,P] = i\hbar(I - L_{\rm sym})$.

**Struktur-$\delta$ kanonik-4D.** $[X_\mu, P_\nu] = i\hbar \delta_{\mu\nu}(I - L_\mu)$.

Ditambah **bariogenesis-necessity** (tiga syarat Sakharov) dan **relasi-Koide** $Q=2/3$
dari struktur-$Z_3$ tiga-lubang.

### 2.2 Signature sebagai nilai-eigen

Tanda $(-{+}{+}{+})$ **tidak dimasukkan tangan** pada konstruksi terfoliasi, melainkan dibaca
sebagai nilai-eigen tensor-metrik graf: signature $(1,3)$ pada $99{,}3\%$ bulk, konsistensi-kerucut
$|\cos| = 0{,}997$, label-$\eta$ intrinsik (korelasi waktu-emergen $-1$), dan **kontrol-Euclidean
memberi $(0,4)$ pada $100\%$** — kontrol yang harus gagal, memang gagal.

*Catatan untuk reviewer:* ini berlaku pada konstruksi **terfoliasi**; ia bukan derivasi signature
dari postulat (lihat §5.2 dan §6).

### 2.3 Sektor materi

Sederet hasil yang saling terkait: 16-mode $=$ spinor-$SO(10)$ memberi satu generasi SM eksak
dengan $\sin^2\theta_W = 3/8$; pembatalan-anomali otomatis dari dualitas-Hodge; Weyl-khiral 4D
dari domain-wall; cacat $=$ keadaan-terikat-spektral (fondasi massa); eksistensi-CP dari
panah-waktu ($J=0$ eksak jika dan hanya jika $g=0$); fase antar-generasi $2\pi/3$ sebagai
holonomi-$C_3$ topologis.

### 2.4 Daftar lengkap — 26 uji LOLOS

| # | Uji (status ✅ LOLOS) |
|---|---|
| A1 | **Batas-Bell $S\le2\sqrt2$ (Tsirelson)** |
| A2 | **Dispersi-GRB linear-Planck** |
| A3 | **$V^2+D^2=1$ (dualisme gelombang-partikel)** |
| A4 | **Jacobson $\delta U=T\delta S$** |
| A5 | **$c$-universal (Lieb–Robinson)** |
| A6 | **Dispersi mode-Dirac linear+isotropik IR** |
| A7 | **Energi-gelap $w=-1+\mathbb{D}/3$** |
| A8 | **$\mathbb{D}$ dua-saksi (langit↔substrat)** |
| A10 | **Heisenberg $\Delta X\Delta P\to\hbar/2$ (IR) dari $[X,P]{=}i\hbar(I{-}L_{\rm sym})$** |
| A11 | **Struktur-δ kanonik-4D $[X_\mu,P_\nu]{=}i\hbar\delta_{\mu\nu}(I{-}L_\mu)$ (ruang-waktu ortogonal)** |
| A12 | **Bariogenesis: necessity tiga syarat-Sakharov** |
| A26 | **Aksi Benincasa–Dowker menekan fase-crumpled-KR di-bawah-entropinya** (parameter-nol) |
| A25 | **No-go: tak-ada fungsional-informasi-STATIK memilih $d{=}4$** |
| A24 | **Cacat = keadaan-terikat-spektral (fondasi arc-massa) terderivasi di kun** |
| A23 | **16-mode = spinor-SO(10) → 1-generasi-SM eksak + sin²θ_W=3/8** |
| A22 | **$\sum Y$ tahan-proyeksi-khiral (uji-jatuh-final)** |
| A21 | **khiral-netto dari cacat-tak-setara (mirror-decoupling)** |
| A20 | **Weyl-khiral 4D dari domain-wall (s=kedalaman-cacat)** |
| A19 | **Satu-cacat = satu-khiralitas (Jackiw–Rebbi SIG) + $L_{\rm sym}$=Wilson-alami** |
| A18 | **Pembatalan-anomali otomatis dari dualitas-Hodge** |
| A17 | **Cacah-fermion 16/generasi dari harmonik-DK torus-4** |
| A16 | **Eksistensi-CP dari panah-waktu: $J{=}0$ eksak iff $g{=}0$** |
| A15 | **Fase-antar-generasi $2\pi/3$ = holonomi-$C_3$ topologis** |
| A14 | **Keajaiban-$\sqrt2$ Koide = equipartisi-info** |
| A13 | **Formula-Koide $Q{=}\tfrac23$ dari struktur-$Z_3$ 3-lubang** |
| A9 | **Struktur-gauge Model Standar (holonomi)** |

---

## 3. Penolakan: 21 hipotesis yang difalsifikasi program ini sendiri

**Bagian ini adalah inti dokumen.** Rasio penolakan terhadap kelulusan yang sebanding adalah
ciri program falsifiabel. Reviewer dipersilakan memeriksa apakah setiap penolakan di bawah ini
benar-benar ditegakkan, bukan diperlunak.

Beberapa penolakan yang paling instruktif:

**Seleksi-dimensi lewat fungsional statis: ditutup dengan teorema NO-GO.** Enam rute berturut-turut
gagal — aliran Forman–Ricci konservatif (B2), KPM $+$ aliran non-konservatif (B3), aksi-variasional
dua-suku (B4), enam-fungsional (B5), seleksi entropik Erdős–Rényi (B6) — dan pola kegagalannya
seragam dan diagnostik: fungsional-fungsional itu **mengawetkan** dimensi-awal, tidak
**memilihnya**. Ini kemudian diangkat menjadi hasil positif A25, dengan kelas-hipotesis
yang **wajib disebut**: tak ada fungsional dari **momen-spektral rendah, tanpa target-dimensi
terpasang**, yang memilih $d=4$. (Label lama "tak ada fungsional statik apa pun" terlalu luas —
kontra-contoh $F(G)=[\hat d(G)-4]^2$ berada di luar kelas karena memakai estimator-dimensi dan
memasang target; dikoreksi pasca kajian-review.)

**Aksi-lokal untuk seleksi-4D: gugur pada lever panjang (A27).** Entri ini semula tercatat lolos.
Ia diuji ulang sampai $N\le24000$ dengan dua prediksi dibekukan lebih dulu, dan **keduanya gagal**:
kopling yang seharusnya tak-bergantung-ukuran melayang $-28\%$ monoton (Spearman
$\rho=-0{,}83$, $p=8\times10^{-4}$), dan eksponen yang diprediksi $\to7/4$ tembus tanpa dataran.
Entri **dipindahkan** dari lolos ke difalsifikasi; rute penggantinya (aksi non-lokal) masuk
sebagai A28 yang masih terbuka. Ini contoh terbaik mekanisme koreksi program bekerja pada entri
yang sudah tercatat lolos.

**Mesin generatif utama tidak melahirkan manifold-4D (B19).** Ini penolakan yang paling mahal
secara programatik, dan dibahas penuh di §4.

**DAG-urutan-lahir bukan causal-set manifold-like (B20).** Sinyal Myrheim–Meyer $\sim3$ yang tampak
menjanjikan tervonis **fatamorgana** lewat tiga estimator bersilang; lihat §4.3.

### 3.1 Daftar lengkap penolakan

| # | Hipotesis yang ditolak | Hasil |
|---|---|---|
| A27 | **Aksi-LOKAL $S_{BD}-\gamma_0 r_{AB}^\alpha$ ($\alpha,\gamma_0$ konstan): seleksi-4D size-invariant** | §4.40c–e |
| B1 | **T3 — aturan-tumbuh "sambung-tetangga-spektral" melahirkan manifold** | Gagal di **hub** (klastering-rendah, derajat-liar), **filamen** (klastering $0{,}60$ menekan $d\to1$), **ekspander** (dimensi liar) |
| B2 | **T5 — aliran Forman–Ricci konservatif memilih $d=4$** | Tak-ada-attractor; dimensi-awal **terawetkan**, bukan dipilih |
| B3 | **T5b — KPM+aliran-non-konservatif memilih $d=4$** | Sama: **mengawetkan**, bukan **memilih** — definitif |
| B4 | **T6 — aksi-variasional dua-suku memilih $d^*=4$ tanpa penyetelan** | $d^*=4$ hanya untuk $g\in[0{,}5,1]$ — **fine-tuned**, bukan generik |
| B5 | **T6b — menutup penyetelan-T6 dengan enam-fungsional** | Degenerasi titik-tetap; enam ekstremum tersebar $d=2,5,6$ — **tak-konvergen ke 4** |
| B6 | **T7 — seleksi-dimensi entropik/kombinatorik (Erdős–Rényi)** | Graf-acak **bukan-manifold**; dimensi liar; Kleitman–Rothschild menunjukkan mayoritas poset-acak berstruktur-tiga-lapis (bukan-manifold) |
| B7 | **Benincasa–Dowker d'Alembertian konvergen pada setting-SIG** | **Gagal-konvergen** — dilaporkan sebagai hasil-negatif, bukan dipoles |
| B8 | **R3k-b — flip-Pachner-4D lokal menekan hub-floor ke $O(1)$** | Lantai tetap **sub-linear $N^{1/3}$**, bukan $O(1)$; menekan-hub **meruntuhkan** $d_s$ ($4{,}09\to2{,}92$, corr $+0{,}68$–$+0{,}95$) — hub adalah *penyangga-dimensi*, bukan cacat-terbedah |
| B9 | **Penguncian-Planck $\mu/\kappa$ menurunkan cacah-generasi=3** | $\kappa=0$ pada presisi-mesin (koefisien-$Q^2\sim10^{-15}$) → $\mu/\kappa\to\infty$ — **tak-ada suku untuk dikunci** |
| B10 | **Aksi-$R^2$/Gauss-Bonnet menurunkan cacah-generasi=3 via $b_1$** | $\kappa_{\rm geom}$ **ortogonal** terhadap $b_1$ topologis — rute-ketiga tertutup |
| B11 | **Isolasi satu-spinor-Dirac lokal-chiral dari SIG** | No-go **Nielsen–Ninomiya**: multiplet-rasa $2^{d/2}=4$ lahir, tapi isolasi-satu-chiral **mustahil** tanpa pemutus-simetri-eksternal |
| B12 | **Keadaan-Clifford (cluster/graph-state) native pada $L_{\rm sym}$** | **Non-native** — bukan kegagalan-numerik, melainkan batas-tajam-mekanis |
| B13 | **IR-transit-$d_s\sim4{,}0$ pada L=20 adalah plateau-sejati** | **Artefak-saturasi** — walk-sub tak-pernah menembus-4; baris dicabut dari tabel-CMB |
| B14 | **Tiga generasi = jenis-cacat sama pada $R$ berspasi-sama (spasi-sama tunneling)** | rasio-dari-rasio $=12{,}30$ (lepton), $4{,}32$ (up-kuark), $\mathbf{0{,}45}$ (down-kuark — arah **berlawanan**); ambang pra-registrasi $2\times$ terpicu di **ketiganya** |
| B15 | **Celah-$R$ antar-generasi universal lintas-famili (over-determinasi sejati: 1 integer, 3 observabel)** | sebaran $\mathbf{29{,}4\times}$ (gen1$\to$2: $206{,}8$/$588{,}0$/$20{,}0$) dan $8{,}1\times$ (gen2$\to$3) |
| B16 | **H-KASKADE: kaskade-embedding pada aturan-kun teredam sekelas kanal-langsung (konsentrasi $d_s$ = $O(1/N)$)** | terukur $\gamma{=}0{,}35$ [jackknife $0{,}16$–$0{,}58$, seluruhnya $<0{,}7$] pada 32-seed/N, $N{=}400$–$3200$ |
| B17 | **H2-literal: delokalisasi penuh elemen-matriks $K_{\rm skew}$ di bulk ($R_{\rm deloc}{=}1$)** | K_{mn} |
| B18 | **T2b: kun-generatif bebas-kembar-makro (sketsa ukuran-nol jitter-kontinu ⇒ atom $\lambda{=}1$ lenyap)** | $f_{\rm atom}$ NAIK $0{,}0017{\to}0{,}0070$ ($4{,}2\times$), $t_{\rm frac}$ NAIK $8{,}4\times$ ($N{=}800{\to}3200$, 3 seed); mekanisme: embedding menyusut $\sim N^{-1/2}$ vs jitter TETAP (rasio $2{,}8\times$) |
| B19 | **spectral_grow (mesin-kun standar) melahirkan manifold-4D** | **LULUS 1/4**: diameter datar 9-11 (small-world, syarat-1 gagal), max-deg tumbuh 25→222 (hub ekor-berat, syarat-2 gagal), tukar-lahir ubah topologi (syarat-4 gagal); hanya siklus $b_1/N{→}3$ (T1b) lulus. Buang-reembed (RE1) naikkan diameter 3× tapi tetap jenuh $p{=}0{,}08{≪}0{,}25$ |
| B20 | **DAG-urutan-lahir kun adalah causal-set manifold-like (dimensi Myrheim–Meyer sejati)** | **BERCABANG**: pada kun MM naik 2,62→3,82, midpoint TURUN 2,29→1,93, chain DATAR 2,00; spread melebar 0,62→1,89 dengan N (manifold-sejati wajib ketiga-sama). MM~3 = fatamorgana; arah-kausal kun small-world (chain~logN) |

---

## 4. Krisis dan diagnosis: mengapa graf generik bukan ruang-waktu

Ini babak terpenting program dalam dua tahun terakhir, dan bagian yang paling saya harap direview
kritis.

### 4.1 Kritik-fondasi dan kartu-skor empat syarat

Sebuah kritik-fondasi mengajukan argumen: pertumbuhan graf generik menghasilkan **blob** (semua
terhubung ke semua) atau **pohon** — bukan manifold. Ia memberi empat syarat admisibilitas:

1. **Lokalitas** — volume tumbuh dengan $N$; bukan small-world.
2. **Derajat terbatas** — tak ada hub yang membengkak dengan $N$.
3. **Siklus** — ada loop, bukan pohon.
4. **Kovarian urutan** — hasil tak bergantung urutan pembangunan (ini P3).

**Audit mesin lama: lulus 1 dari 4** (hanya siklus). Ini diterima sebagai vonis, bukan dibantah.

### 4.2 Fase-blob punya empat akar independen

Diagnosis berikutnya membongkar "blob" menjadi mekanisme-mekanisme terpisah — dan ini yang
membuat kegagalan menjadi produktif:

| akar | mekanisme | efek terukur |
|---|---|---|
| 1 | **re-embedding periodik** | small-world; buang $\Rightarrow$ diameter $9\to28$, hub $222\to40$ |
| 2 | **span-benih tetap** | embedding direntang benih $K_6$ yang tak mengembang $\Rightarrow$ lokalitas tetap jenuh ($p\approx0{,}08 \ll 0{,}20$) |
| 3 | **frontier berbasis derajat-kumulatif** | melanggar kovarian: tukar urutan dua kelahiran $\Rightarrow$ fraksi-topologi berubah $\approx0{,}45$, **tak** menyusut dengan $N$ |
| 4 | **bentuk wilayah Euclidean** | akar terdalam; lihat §4.4 |

Prediksi saya sendiri bahwa membuang re-embedding akan memperbaiki kovarian **gugur terukur**
(fraksi tetap $0{,}45$, tak bergerak) — dan justru itu yang menunjuk akar-3 secara presisi.

### 4.3 Pelajaran metodologis: empat kegagalan estimator

Empat kali dalam program ini, estimator yang tampak masuk akal ternyata tak sah pada kelas-objek
yang dipakai. Reviewer sebaiknya memeriksa bagian ini paling keras, karena di sinilah
program paling mudah menipu diri:

| estimator | tampak memberi | gagal karena |
|---|---|---|
| gap-mode $d_{\rm embed}$ | sinyal dimensi-4 struktural | **sirkular** — hanya menggemakan anggaran-embedding |
| Myrheim–Meyer sendirian | $d\sim3$ naik menuju 4 | valid hanya pada causal-set manifold-like; tiga estimator **bercabang** (spread $0{,}62\to1{,}89$) |
| diameter LINK-graph | eksponen $1/D$ | gagal kalibrasi pada sprinkling ($3$–$6$ konstan) — relasi kausal terlalu padat |
| participation-ratio | dimensi efektif | tak memisahkan $s{=}2$ dari $s{=}3$ (separasi $0{,}11$ vs ambang $0{,}5$) |
| celah Fiedler $\lambda_2$ | "ekspander, bukan geometri" | gagal pada sprinkling-Minkowski sejati — estimator tak-sah di objek kausal |

**Aturan yang kemudian mengikat:** kalibrasi ke ground-truth berdimensi-diketahui dulu; baru
percaya angkanya. Empat dari lima hasil di atas akan dilaporkan sebagai temuan tanpa aturan ini.

### 4.4 Akar terdalam: kerucut cahaya, bukan bola

Tegangan yang memaksa penemuan ini: sprinkling-Minkowski **juga** directed-kausal, tetapi
mencapai $d=4$ dengan benar. Jadi keberarahan *per se* tak mungkin menjadi akar. Kandidat
pembeda: **bentuk wilayah** tempat simpul-baru mencari leluhur.

Dua aturan kovarian yang berbeda **hanya** pada bentuk itu:

| aturan | wilayah | eksponen rantai $p_L$ |
|---|---|---|
| bola Euclidean, jari-jari tetap | tak membuka dengan waktu | $0{,}91$ |
| kerucut cahaya $\lvert\Delta x\rvert < c\Delta t$ | **membuka** dengan waktu | $0{,}22$ |
| kerucut Hasse (link minimal) | membuka | $0{,}29$ |

Kalibrasi manifold-$D4$ (sprinkling, bias finite-size diketahui) memberi $\approx0{,}21$.
Bola-Euclidean melonjak ke $0{,}91$ — rantai tumbuh hampir linear terhadap $N$, yaitu
**polimer 1D terentang**, bukan manifold.

**Vonis:** yang diperlukan adalah wilayah yang **membuka dengan waktu**. Struktur Lorentzian
bukan hiasan di atas geometri — ia prasyarat lokalitas.

### 4.5 Kovarian sebagai teorema

Aturan disebut kovarian bila attachment bergantung **hanya** pada data-quenched masa-lalu
$\{x_j : j<r\}$, bukan agregat-berjalan. Arah $\Leftarrow$ terbukti $O(1/N)$: menukar dua
kelahiran berdekatan hanya menyentuh dua simpul itu, karena semua rank lain melihat
himpunan-masa-lalu yang identik-sebagai-himpunan.

Uji-jatuh memberi fraksi-topologi $=0{,}0000$. Mengikuti aturan "hasil terlalu bersih adalah
tersangka", harness diinterogasi lebih dulu: ia terbukti mampu memberi nilai non-nol
($0{,}009$ tanpa relabel) dan mendeteksi mesin non-kovarian ($0{,}40$–$0{,}46$). Baru setelah itu
angka nol diterima.

---

## 5. Capaian terbaru: satu konstruksi, empat syarat

### 5.1 Konstruksi

Aturan HC-M menyerang keempat akar sekaligus:

- posisi-lahir dari **data quenched** (ditetapkan di muka) $\Rightarrow$ **kovarian, terbukti sebagai teorema**;
- attachment lewat **kerucut cahaya** $\Rightarrow$ lokalitas;
- setiap simpul menyambung ke $k_{\rm in}$ leluhur dengan **waktu-proper Minkowski terkecil**
  ($\tau^2 = (c\Delta t)^2 - \lvert\Delta x\rvert^2 > 0$) — cap derajat-masuk yang tetap kovarian
  karena ia fungsi posisi-quenched, bukan derajat-berjalan;
- **mutual-cap**: sisi dipertahankan hanya bila **kedua ujung** saling me-rank $\le k$.

Mutual-cap memberi teorema satu-baris: $\deg(v) \le k_{\rm in} + k_{\rm out} = 24$ untuk semua
simpul dan semua $N$, **by construction**.

### 5.2 Hasil dan verifikasi

| syarat | status | bukti |
|---|---|---|
| 1 Lokalitas | **LULUS** | $p_L = 0{,}197$ (pita manifold $\approx0{,}21$) |
| 2 Derajat terbatas | **LULUS** | $\deg_{\max} = 22{,}3$–$24{,}0$ **eksak**, $N=600$–$9600$ (tanpa cap: $46\to76$, terus naik) |
| 3 Siklus | LULUS (impor) | sifat kerucut; **belum diukur ulang** pasca-pruning — celah dicatat |
| 4 Kovarian | **LULUS** | teorema $+$ uji-jatuh dengan harness terverifikasi |

Yang tidak dijamin teorema, diukur: konektivitas **utuh** (satu komponen, **tanpa** fallback)
meski $27$–$36\%$ sisi terpangkas.

**Empat dari empat syarat oleh satu konstruksi** — dari titik awal 1/4.

> **[PERINGATAN pasca kajian-review — capaian ini SEBAGIAN GUGUR.]** Dua obstruksi terbukti kini
> membatasi tabel di atas, keduanya masuk daftar-falsifikasi sebagai $B21$ dan $B22$.
> **(i) Syarat-1 hanya berlaku pada limit kotak-tetap.** Uji perluasan-domain pada kepadatan tetap
> (wilayah-pusat dibekukan, domain luar diperbesar) memberi kesamaan himpunan-tetangga yang runtuh
> $1{,}000\to0{,}046$, dengan $92{,}5\%$ tetangga berasal dari luar wilayah asal — konsisten
> Bombelli–Henson–Sorkin, dan sebabnya analitik: volume wilayah $0<\tau<\tau_0$ divergen bila
> rapiditas tak dibatasi, sehingga "waktu-proper terkecil" bukan "dekat secara operasional".
> Jadi $p_L=0{,}197$ adalah properti kotak-berhingga, **bukan** sifat struktural.
> **(ii) Syarat-2 dibeli dengan memusnahkan orde kausal.** Teorema-cover: $\mathrm{TC}(E')=R_0$
> hanya bila $E'$ memuat semua cover. Pada sprinkling 4D, derajat-cover maksimum $148/164$ vs cap
> $12$; $53\%$ simpul melampaui cap; $80{,}9\%$ cover **hilang**. Teorema $\deg\le24$ tetap benar
> sebagai pernyataan-graf, tetapi klaim "tanpa merusak struktur kausal" tidak dapat dipertahankan.

![Audit kajian-review: mekanisme defisit d_MM tercabut (sumber masih tak-terdiagnosis); cap-derajat gugur pada dua obstruksi terbukti]({{artifact:art_65622851-8c1c-476f-aeaa-c83ec5b08d3f}})

### 5.3 Tiga batas yang membatalkan pembacaan berlebih

Reviewer wajib membaca bagian ini bersama §5.2.

**(a) Dimensi masih dipasang.** HC-M memenuhi keempat syarat *di atas kotak $\mathbb{R}^3$ yang
disediakan*. Utang "mengapa 4 **lahir**" tidak terbayar.

**(b) Kerucut cahaya juga dipasang.** §4.4 menjawab "struktur apa yang **diperlukan**", bukan
"mengapa struktur itu **ada**". Capaian 4/4 berdiri di atas signature yang diasumsikan.

**(c) Percobaan menutup (a) gagal terukur.** Mengganti kotak dengan posisi dari **spektrum graf
masa-lalu** memicu **kedua** skenario-gagal yang dibekukan: dimensi terukur menggemakan
anggaran-koordinat ($\approx8$ untuk anggaran $4$; $\approx24$ untuk anggaran $8$ — selisih
$\sim20$ terhadap ambang-sirkular $1{,}5$, dan **melebar** dengan $N$), dan lokalitas kolaps
($p_L = 0{,}12/0{,}04$ vs pita $0{,}18$–$0{,}30$).

Akarnya bernama: mode-lunak $L_{\rm sym}$ adalah objek **bulk-global**, bervariasi pada skala
seluruh graf. Kuantil-global tak memberi **lokalitas** yang kotak $\mathbb{R}^s$ diam-diam
sediakan. Satu kelas-mekanisme tertutup dengan bukti berambang; **KOV-d tetap terbuka**.

**(d) Defisit sektor-konformal (temuan terbaru, berstatus PROBE).** Dimensi dari **urutan kausal
saja** (Myrheim–Meyer pada interval Alexandrov, gerbang-kalibrasi **lolos**: fraksi-urutan
memisahkan $D=2/3/4$ sebagai $0{,}51/0{,}23/0{,}10$, bias-ukuran kecil, pita-seed $0{,}12$
satuan-$D$) memberi $d_{MM} = 3{,}47$ pada konstruksi yang dimensinya **dipasang sebagai 4** —
defisit $\sim0{,}5$, jauh di atas derau. Estimator-silang (sektor metrik, $d_s$ spektral) **gagal**
gerbang ($3{,}94/4{,}62/4{,}73$ untuk $D=2/3/4$), sehingga disiplin "satu estimator = fatamorgana"
**tidak terpenuhi**: ini probe, bukan vonis. **[DICABUT pasca kajian-review]** Mekanisme yang saya usulkan (transitive-closure dari link
ter-cap over/under-connect relatif orde-sejati) **mustahil**: teorema pemangkasan menunjukkan
$E'\subseteq R_0 \Rightarrow \mathrm{TC}(E')\subseteq R_0 \Rightarrow r'\le r_0$, dan karena
$r(d)$ menurun monoton, $\hat d_{MM}$ hanya dapat **NAIK** (diverifikasi: $3{,}97\to5{,}18$,
relasi-palsu $=0$). Dugaan pengganti saya — **artefak pemilihan interval** — juga **gugur**: kanal yang
meniru pipeline KONF1 (interval DAN pengukuran memakai orde model) memberi $\hat d=3{,}96$, yaitu
**tak ada defisit** pada sampel yang sungguh 4D. Kanal-campuran (ukur ground-truth pada simpul
terpilih-model) memang membias ke $3{,}04$, tetapi KONF1 tidak memakai kanal itu. Jadi **dua
mekanisme tertutup dan sumber defisit $3{,}44$ TETAP TAK-TERDIAGNOSIS**; defisit dipindahkan dari
"probe tentang geometri" menjadi **anomali belum-terdiagnosis**, dan tidak boleh dikutip sebagai
sinyal geometri maupun sebagai artefak yang sudah dijelaskan. Detail: `PSI-SIG_Tanggapan_KajianReview.md` §1.

---

## 6. Perkembangan terakhir: dua utang geometris menjadi satu utang aljabar

### 6.1 Hasil

Pertimbangkan subaljabar **genap** aljabar Clifford real, $\mathrm{Cl}^0(p,q)$ — tempat
$\mathrm{Spin}(p,q)$ hidup, dengan $\dim_{\mathbb{R}} = 2^{n-1}$, $n=p+q$.

**TEOREMA (tanpa syarat).**
$$\{(p,q) : \mathrm{Cl}^0(p,q) \cong M_2(\mathbb{C})\} = \{(3,1),\ (1,3)\}$$

Bukti, empat langkah: (i) $\dim_{\mathbb{R}} M_2(\mathbb{C}) = 8$ memaksa $n=4$, menutup semua
$n$ lain tanpa menghitung tipe-aljabar; (ii) untuk $n$ genap, pseudoskalar
$\omega = \gamma_0\gamma_1\gamma_2\gamma_3$ **sentral di $\mathrm{Cl}^0$** karena
$g_a\omega = (-1)^{n-1}\omega g_a$; (iii) $\omega^2 = (-1)^{n(n-1)/2}(-1)^q$, pada $n=4$ menjadi
$(-1)^q$; (iv) bila $\omega^2 = -1$ ($q$ ganjil), pusat $\cong\mathbb{C}$ — sebuah **lapangan**,
tanpa idempoten non-trivial — sehingga aljabar **simple** dan Wedderburn memberi
$M_2(\mathbb{C})$; bila $\omega^2 = +1$, maka $(1\pm\omega)/2$ adalah dua idempoten-pusat
ortogonal yang **memecah** aljabar menjadi dua blok, sehingga Euclidean $(4,0)$, split $(2,2)$,
anti-Euclidean $(0,4)$ semuanya gugur.

Uji-jatuh 6/6 lolos: dimensi cocok pada 25 signature ($n=2$–$6$); formula $\omega^2$ cocok 25/25;
simplicity diverifikasi via **idempoten-pusat** (bukan hanya dimensi-pusat) dengan
ketertutupan-real residu $=0$; kasus-tepi $n$ ganjil menangkap bahwa $\omega$ berderajat-ganjil
sehingga **tak berada di** $\mathrm{Cl}^0$ (induksi naif gagal di situ); dan dua kontrol-negatif
berdimensi-8 tetapi tak-simple ($\mathbb{H}\oplus\mathbb{H}$,
$M_2(\mathbb{R})\oplus M_2(\mathbb{R})$) **keduanya ditolak**.

### 6.2 Mengapa ini LEMA-BERSYARAT, bukan teorema

**P1 [TERBUKA]:** bahwa substrat memang $\cong M_2(\mathbb{C}) \cong \mathbb{C}\otimes\mathbb{H}$
**belum diturunkan**. **[DIKOREKSI pasca kajian-review — klaim ini SALAH]** Rangkuman versi-1 menulis: "satu
$J^2=-I$ memberi komutan $U(1)$ saja, dan $SU(2)$ menuntut struktur kuaternionik". Itu tidak sah.
Verifikasi eksak: untuk $J$ pada $\mathbb{R}^{2m}$ dengan $J^2=-I$, komutan di
$\mathrm{End}_{\mathbb{R}}$ adalah $M_m(\mathbb{C})$ dan komutan **ortogonal**-nya $U(m)$; $U(1)$
hanya untuk $m=1$. Pada $\mathbb{R}^4$ sudah diperoleh $\dim$ komutan $=8$ dan $\dim$ komutan-ortogonal
$=4=\dim\mathfrak{u}(2) \supset \mathfrak{su}(2)$. Jadi **$SU(2)$ TIDAK menuntut struktur
kuaternionik**, dan motivasi P1 melemah lebih jauh dari yang dinyatakan di bawah. Langkah ke
$M_2(\mathbb{C})$ adalah inferensi bersyarat dari keharusan grup-gauge Model Standar — yaitu
**masukan empiris**, bukan konsekuensi postulat informasi.

**P2 [ASUMSI-bermotivasi]:** rute Clifford **penuh** (bukan subaljabar-genap) memberi
$\{(3,0),(1,2)\}$ dengan $n=3$ — **realisasi bersaing yang sah**, dilaporkan bukan disembunyikan.
Motivasi memilih subaljabar-genap: $K_{\rm skew}$ antisimetrik adalah objek **bivektor**, dan
bivektor membangkitkan tepat $\mathrm{Cl}^0$. Ini argumen, bukan bukti.

**Nilai hasil ini bukan "signature terderivasi".** Nilainya: dua utang geometris — mengapa $4$,
mengapa satu tanda-minus — menjadi **satu utang aljabar**: mengapa $M_2(\mathbb{C})$. Pertanyaan
aljabar itu berhingga dan dapat diperiksa.

### 6.3 Serangan berikutnya, sudah dibekukan

Pra-registrasi KAP (SHA-256 `ec137e20`) menyerang P1 dari sisi PSI, dengan tiga sub-klaim: apakah
kapasitas-lokal berhingga **memaksa** derajat $O(1)$ dalam **bentuk** (bukan nilai); apakah P1
dapat **direduksi** ke aksioma lebih primitif lewat teorema-rekonstruksi kuantum (sistem-elementer
1 bit $+$ tomografi-lokal $+$ reversibilitas-kontinu); dan uji-konsistensi antar keduanya.

Satu tegangan **dibekukan sebelum data** karena ia berpotensi membatalkan: bila simpul **adalah**
sistem-elementer ($D=2$), batas-kapasitas memberi derajat jauh lebih kecil dari $24$ yang dipakai
HC-M. Dua resolusi-kandidat ditulis di muka, dengan larangan memilih salah satunya demi
kenyamanan.

---

## 7. Masalah terbuka — daftar jujur

### 7.1 Uji AKTIF-BERISIKO (9) — di sini teori masih bisa jatuh

| # | Uji aktif-berisiko |
|---|---|
| A28 | **Aksi-NON-LOKAL (BD-ter-smear-Sorkin + $d_{MM}$-intensif, mesoskala $\epsilon{=}c/N$): seleksi-4D size-invariant + uniter** |
| C1 | **Prediksi-CMB $n_s=5-d_s$ (diferensial)** |
| C2 | **Gerbang-dinamik $\Delta(N)\to0$ (satu-angka $\mathbb{D}=0{,}035$)** |
| C3 | **Cacah-generasi $=3$ dari panah-waktu (rute-Jarlskog)** |
| C4 | **$d_s\to4$ intrinsik (Ruang-waktu 4D, pilar-#1)** |
| C5 | **Masalah-pengukuran-kuantum ("mengapa satu-hasil-aktual")** |
| C6 | **Penyatuan GR–QM penuh (limit-kontinum orde-2)** |
| C7 | **Koreksi-normalisasi Burnside pada bobot-ensembel R5** |
| C8 | **Problem-horizon: keseragaman dari benih-tunggal** |

Yang paling tajam: **C1** ($n_s = 5 - d_s$, prediksi CMB diferensial) statusnya **belum
diputuskan** — bukan "hampir pasti benar". **C4** ($d_s\to4$ intrinsik) adalah pilar #1 program dan
tetap terbuka.

### 7.2 Prediksi BELUM-DIUJI (11 + 1 sebagian)

| # | Prediksi |
|---|---|
| D1 | Eksponen kelengkungan $a_1/a_0\sim N^{-2/d}$ (tervalidasi $S^2,S^3$, blok-4) |
| D2 | Fluktuasi-kurvatur-gravitasi-kuantum $\sigma(a_1)\propto N_4^{-1/2}$ |
| D3 | Butir-waktu-universal $t_\perp^{\rm ML}=\tfrac{\pi}{2}t_P$ |
| D4 | Cacah-kuantum-materi aditif ($k$-cacat $\to k$-keadaan-terikat) |
| D5 | Menara-momentum-sudut $=$ irrep $B_4$ (degenerasi $1/4/6$) |
| D6 | Statistik-pertukaran terkuantisasi $\{0,\pi\}$ (anyon-mustahil-4D) |
| D8 | Rasio-tensor $r$: tilt $n_t{=}{-}\mathbb{D}$ & $r{=}2/b$ (bukan inflasi) |
| D9 | Garis-tunneling spektrum-massa: $\ln(m/m_P){=}3{,}64{-}1{,}67R$, $R$-moderat ($M$-berat $R{=}14$, $e$ $R{=}33$) |
| D11 | **Massa-generasi tertaut CP: K_skew-mati $\to$ 3-lepton DEGENERAT** (§4.38f teorema 3-massa$\Leftrightarrow$T-broken) |
| D10 | Kuantisasi-massa via indeks-aksi $n$ (tangga $E_n{=}{-}V_0{+}Cn^2$, Bohr–Sommerfeld) — bukan jarak-$R$ |
| D7 | Panah-waktu $dE/d\tau\ge0$ (teorema) |
| D12 | **Aturan-tumbuh-KAUSAL PSI ber-atraktor-4D** (redirect no-go §4.40) |

### 7.3 Utang struktural yang paling berat

1. **Kelahiran dimensi (KOV-d).** Satu-satunya rute yang menjadikan $d=4$ **lahir**, bukan
   dipasang. Satu kelas-mekanisme (spektrum-global) tertutup dengan bukti berambang. Kandidat
   berikut: **lokalisasi** — posisi dari struktur *lokal* masa-lalu (jendela kausal $r$-hop,
   difusi terpotong-waktu). Belum diuji.
2. **Premis aljabar P1.** Lihat §6.2 dan §6.3.
3. **Basis pointer (U3).** Born rule sebagian lunas lewat envariance $+$ fine-graining $+$
   tipikalitas; measure-additivity diandaikan (ditutup Gleason); **basis pointer masih sebagian
   dipilih tangan** — belum diturunkan dari aturan-tumbuh sendiri.
4. **Problem pengukuran (U10 / C5).** "Mengapa satu hasil aktual" tetap terbuka.
5. **Gaya gauge dinamis (U9).** Struktur gauge SM diperoleh dari holonomi (A9), tetapi
   dinamikanya belum.
6. **Hierarki massa (U-Hierarki-Massa).** Uji-kelayakan-toy lulus; derivasi dari graf terbuka.
7. **Gap Kolmogorov.** Menautkan kompleksitas algoritmik aturan deterministik ke keterukuran
   fisis.
8. **Celah kecil yang dicatat:** syarat-siklus HC-M diklaim impor, belum diukur pasca-pruning;
   fraksi-pangkas $27$–$36\%$ belum dikarakterisasi secara spektral.

### 7.4 Prognosis jujur

Utang $d=4$ berlapis empat dengan kesulitan tak sebanding: **kompatibilitas** (adakah aturan
admisibel yang bisa menghasilkan geometri 4D) — praktis tuntas lewat HC-M; **emergensi** (bisakah
$d$ muncul dari struktur) — terbuka, satu kelas tertutup; **seleksi** (mengapa 4, bukan 3 atau 6) —
sangat sulit, satu no-go menutup rute statis **untuk kelas momen-spektral-rendah tanpa
target-terpasang**; **signature** — kini punya lema-bersyarat,
tetapi premisnya empiris.

Perlu dikatakan terang: **tak satu pun program fondasi** — causal set, CDT, asymptotic safety,
teori dawai — berhasil menurunkan tanda-metrik dari sesuatu yang lebih primitif. Yang realistis
adalah menutup lapis yang bisa ditutup dan **menyatakan tegas di mana asumsi tambahan wajib
masuk**. Hasil negatif yang terbukti punya nilai fisis: ia memberi tahu di mana batas kerangka
berada.

Kriteria-gagal untuk program ini sendiri sudah diusulkan agar prognosis tetap falsifiabel: bila
tiga serangan-lokalisasi berikutnya semuanya gugur sirkular atau kolaps, maka "emergensi-dimensi
dari struktur intrinsik" dinyatakan **DIFALSIFIKASI** untuk kelas-aturan ini dan masuk daftar
sebagai entri kelas-B — bukan digantung sebagai utang abadi. Utang yang tak pernah bisa dinyatakan
gagal bukanlah utang ilmiah.

---

## 8. Untuk reviewer: titik-titik yang paling layak diserang

Disusun menurut nilai-informasi bila serangan berhasil:

1. **Apakah $L_{\rm sym}$ pilihan yang berprinsip atau kenyamanan?** Seluruh geometri dibaca dari
   satu operator. Argumennya sejauh ini: invarian penskalaan-derajat, spektrum terbatas $[0,2]$,
   perilaku baik pada graf tak-teratur. Apakah ada operator lain yang sama-sama memenuhi P2 dan
   memberi kesimpulan berbeda?
2. **Apakah defisit $d_{MM} = 3{,}47$ (§5.3d) fatal bagi HC-M?** Jika orde-kausal yang dihasilkan
   bukan orde-Minkowski-4D bahkan ketika dimensi dipasang, apa lagi yang bisa diklaim dari
   capaian 4/4?
3. **Apakah P2 pada §6.2 dapat dipertahankan?** Argumen bivektor $\to \mathrm{Cl}^0$ masuk akal,
   tetapi rute Clifford penuh memberi $n=3$. Reviewer yang menutup atau membuka ini mengubah
   status seluruh §6.
4. **Apakah non-lokalitas substrat (§2.1) kompatibel dengan lokalitas yang §4.4 tuntut?**
   Eigenvektor global memberi pelanggaran-Bell; kerucut cahaya menuntut lokalitas. Keduanya
   dipakai di tempat berbeda — apakah konsisten?
5. **Apakah enam kejenuhan eksak benar-benar independen,** atau beberapa di antaranya konsekuensi
   satu struktur yang sama?
6. **Apakah kartu-skor empat syarat (§4.1) lengkap?** Ia diterima dari kritik-fondasi eksternal.
   Adakah syarat kelima yang belum masuk — misalnya sesuatu tentang volume/skala, yang §5.3d
   mulai menyentuh?

---

## 9. Reproduksibilitas

Setiap hasil di dokumen ini memiliki: pra-registrasi ber-hash SHA-256 (pernyataan, ambang,
titik-gagal, dibekukan sebelum data), dokumen-vonis terpisah dengan bagian batas-keberlakuan
eksplisit, data mentah hasil uji-jatuh, dan figur dengan generator tersimpan. Dokumen-master yang
menjadi sumber rangkuman ini: makalah utama, daftar falsifikasi, daftar utang, serta dosir
per-serangan.

Nomor versi dan pengenal artefak tersedia pada masing-masing dokumen; rangkuman ini dibuat dengan
mencacah **kolom-status** setiap baris tabel dokumen-master (bukan label barisnya, karena entri
yang direklasifikasi mempertahankan label lama).
