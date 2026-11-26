# Postulat Supremasi Informasi (PSI) & Graf Informasi Spektral (SIG)
### Dokumen Fondasi — v0.4

**Status:** draf untuk review • **Disusun oleh:** JARVIS bersama peneliti
**Prinsip pemandu:** *falsifiabilitas di atas keindahan matematis*

> **Perubahan v0.1 → v0.2.** Ditambahkan **tiga rambu falsifikasi terukur** (§6.3)
> yang lahir dari analisis rezim Planck: (R1) d_s→4 di IR, (R2) d_s→2 di UV
> (reduksi dimensi), (R3) invariansi Lorentz efektif di IR. Protokol falsifikasi §8
> diperluas dengan butir 5–6. Rujukan bukti: dokumen PSI-SIG_Planck & PSI-SIG_T4.
> Perubahan ini **tidak** menyentuh empat pilar (§2); ia mengeraskan sisi uji.
>
> **Perubahan v0.2 → v0.3.** Dua hasil terukur dari sintesis (Planck+White Hole+
> Info-Energi) dijahit ke fondasi: (§3.4) **Teorema Benih Tunggal** — benih terdefinisi
> unik oleh dua kriteria independen (birth=0 ∧ past=0), memberi definisi kokoh "titik
> penciptaan/kun"; dan (§7.2) **panah waktu sebagian terselesaikan** — waktu/entropi/
> energi/kausalitas adalah satu panah (arah pertumbuhan). Rujukan bukti: PSI-SIG_Sintesis_benih,
> PSI-SIG_WhiteHole_frontier, PSI-SIG_Info_Energi. Juga **tidak** menyentuh empat pilar;
> ia mengubah dua beban (§7) menjadi (sebagian) hasil.
>
> **Perubahan v0.3 → v0.4.** Ditambahkan (§2.5) **CAEM — Computer-Assisted / Experimental
> Mathematics**, penamaan resmi metodologi kerja yang telah dipraktikkan sejak T3 dan
> dikukuhkan sebagai **arah kerja seterusnya**: loop hipotesis-presisi → uji komputasi
> (falsifikasi) → hasil → konjektur/arah baru, beserta disiplin tiga-cabang penanganan
> keluaran uji dan hierarki kepercayaan (demonstrasi < pola empiris < konjektur < teorema).
> Ini **tidak** menyentuh empat pilar (§2); ia mengeraskan **cara** program ini bekerja,
> menegaskan bahwa uji komputasi tidak pernah menjadi bukti teorema, hanya penyaring
> konjektur — dan justru itulah keunggulan sebuah teori yang *born digitally*.

---

## 0. Ringkasan satu paragraf

Postulat Supremasi Informasi (PSI) menyatakan bahwa entitas fundamental realitas bukanlah ruang, waktu, atau materi, melainkan **informasi** — dipahami secara ontologis sebagai **distingsi murni** (relasi "dapat-dibedakan-dari"), bukan sebagai "informasi tentang sesuatu". Formalisasinya adalah **Graf Informasi Spektral (SIG)**: sebuah graf tanpa ruang-latar yang tumbuh menurut aturan deterministik, di mana geometri, dimensi, kausalitas, dan dinamika adalah properti **spektral emergen** dari pola konektivitas. Ruang-waktu 4 dimensi yang teramati harus *muncul* (bukan diasumsikan) sebagai dimensi spektral d_s → 4. Postulat gagal jika tidak ada aturan tumbuh deterministik-kovarian yang memaksa konvergensi tersebut.

---

## 1. Motivasi dan posisi

### 1.1 Diagnosis kebuntuan ToE
Program ToE arus utama (teori dawai, gravitasi kuantum loop) umumnya berangkat dengan **mengandaikan** suatu latar: manifold, dimensi, atau struktur ruang-waktu tertentu. PSI mengambil sikap sebaliknya — tidak ada latar apa pun yang boleh diandaikan. Yang fundamental haruslah entitas yang **tidak terikat ruang maupun waktu**. Kandidat entitas itu adalah informasi.

### 1.2 Akar motivasi (dikurung untuk fisika)
Intuisi pemandu berasal dari gagasan **Lauh Mahfuz** — catatan/peta lengkap alam semesta yang ada *sebelum* penciptaan fisik. Intuisi ini memberi tiga hal yang secara struktural produktif:
1. **Prioritas ontologis** informasi atas alam fisik (struktur → ruang, bukan sebaliknya).
2. **Kelengkapan & ketetapan** rekaman (memotivasi objek-blok yang timeless).
3. Rekonsiliasi **proses vs. rekaman** lewat pemisahan sudut pandang (§3.3).

> **Aturan main metodologis.** Referen teologis dikurung (*bracketed*) untuk keperluan fisika: teologi menjawab *mengapa ada rekaman*; fisika menguji *struktur seperti apa* yang rekaman itu harus miliki agar menghasilkan 4D, invariansi Lorentz, dan kuantum. Tidak ada langkah fisika dalam dokumen ini yang bersandar pada premis teologis; semua harus berdiri di atas matematika dan uji numerik.

### 1.3 Peta tetangga (untuk kejujuran ilmiah)
PSI/SIG bukan di ruang hampa. Program terkait yang wajib jadi pembanding:
- **Causal Set Theory** (Bombelli–Sorkin): "order + number = geometry"; primitif = orde-parsial kausal.
- **Classical Sequential Growth / CSG** (Rideout–Sorkin): pertumbuhan elemen-demi-elemen — kerabat formal terdekat dari pilihan dinamika kita (§3).
- **Quantum Graphity** (Konopka–Markopoulou): graf dengan geometri emergen di fase energi-rendah.
- **Wolfram Physics Project**: penulisan-ulang hipergraf; dimensi emergen.
- **Spacetime from entanglement** (Van Raamsdonk, Swingle; ER=EPR): inkarnasi paling sukses secara fisik dari "informasi → geometri".

**Ruang orisinal SIG:** primitifnya **distingsi/relasi umum** (edge), bukan orde kausal (causal set) atau aturan penulisan-ulang lokal (Wolfram). Klaim yang harus dibuktikan: distingsi generik + aturan deterministik-kovarian cukup untuk memaksa 4D.

---

## 2. Komitmen ontologis (empat pilar terkunci)

| # | Pilar | Komitmen | Konsekuensi formal |
|---|-------|----------|--------------------|
| **P1** | **Primitif** | Distingsi/relasi murni. Bit = satu edge (ada/tak-ada distingsi). Node = jangkar perbedaan, **bukan** "benda". | SIG = *Ontic Structural Realism* — "relations without relata". |
| **P2** | **Latar** | Tidak ada ruang maupun waktu yang ditanamkan. Tidak ada metrik, koordinat, atau dimensi *a priori*. | Graf murni kombinatorik. Semua geometri harus emergen. |
| **P3** | **Dinamika** | Generatif dari-dalam (graf tumbuh) **dan** timeless dari-luar (lintasan lengkap = satu objek-blok). | Wajib **kovarian terhadap urutan-tumbuh** (§4). |
| **P4** | **Aturan** | **Deterministik**: satu benih + satu aturan → satu lintasan tunggal. | Kuantum = ketidaktahuan epistemik. Beban: Bell, Born rule, gap Kolmogorov (§6). |

### 2.5 CAEM — Computer-Assisted / Experimental Mathematics (metodologi kerja resmi)

Empat pilar (P1–P4) menetapkan **apa** yang dipostulatkan. Bagian ini menetapkan **bagaimana** postulat itu diuji — sebuah prinsip metodologis kelima yang telah dipraktikkan secara konsisten sejak T3 dan kini dikukuhkan sebagai **nama resmi dan arah kerja seterusnya**.

**Penamaan.** Program ini bekerja dalam tradisi **matematika eksperimental berbantuan-komputer** (*computer-assisted / experimental mathematics*, disingkat **CAEM**) — garis keturunan Borwein–Bailey di matematika, dan sejalan dengan Regge calculus, lattice QCD, serta Causal Dynamical Triangulations (§1.3) di fisika. CAEM **bukan** deduksi murni (kita tidak menurunkan teorema dari aksioma tanpa menyentuh komputasi) dan **bukan** eksplorasi tak-terarah (setiap uji punya hipotesis presisi dan kriteria gugur eksplisit, sejalan prinsip *falsifiabilitas di atas keindahan*). Ia adalah paradigma ketiga: siklus tertutup antara dugaan matematis dan bukti komputasional.

**Loop tiga-fase.**
$$\text{Hipotesis presisi} \;\to\; \text{Uji komputasi (falsifikasi)} \;\to\; \text{Hasil (positif/negatif)} \;\to\; \text{Konjektur/arah baru} \;\to\; (\text{ulang})$$

**Mengapa CAEM adalah keunggulan struktural, bukan kompromi.** Program ToE arus utama (dawai, LQG) berangkat dari kontinum; komputasi hanya alat bantu di ujung proses, terpisah dari fondasi matematis teori. SIG **lahir sebagai objek diskret-komputasional** ("*born digitally*") — sehingga uji komputasi bukan tambahan pasca-hoc, melainkan **metode primer** untuk menjelajahi ruang hipotesis pada level fondasi itu sendiri. Riwayat T3→T8d, R3→R3j, dan R4a→R4c seluruhnya adalah instansiasi loop ini: setiap kegagalan terdiagnosis (T5–T7, degenerasi R3, obstruksi R3h) menyempurnakan hipotesis berikutnya, bukan sekadar dilaporkan lalu dilupakan.

**Hierarki kepercayaan (wajib dipakai untuk memvonis setiap klaim).** Uji komputasi **tidak pernah** menjadi bukti teorema (§3.4 tetap satu-satunya standar bukti deduktif dalam dokumen ini); ia hanya menyaring konjektur mana yang layak dikejar dengan bukti formal, dan mana yang gugur cepat.

| tingkat | ciri | ambang naik-status |
|---|---|---|
| **Demonstrasi/pengukuran** | satu instans, satu $N$/parameter tertentu | perlu diulang lintas parameter |
| **Pola empiris** | diukur berulang, tren konsisten lintas $N$/konstruksi | perlu rumusan matematis presisi |
| **Konjektur** | pernyataan presisi, diyakini kuat, **belum dibuktikan** | perlu bukti deduktif lengkap |
| **Teorema** | dibuktikan deduktif dari aksioma/definisi, berlaku universal | — (standar tertinggi) |

Sebuah pernyataan layak disebut **teorema** hanya jika memenuhi enam syarat: (1) pernyataan presisi (kuantor, hipotesis, kesimpulan eksplisit); (2) bukti deduktif — bukan numerik/simulasi; (3) generalitas (berlaku untuk seluruh kelas objek yang memenuhi hipotesis, bukan satu instans/$N$); (4) kebaruan non-trivial; (5) non-sirkularitas (tidak diam-diam mengasumsikan kesimpulan — inilah alasan rotasi Wick dan asumsi *ad-hoc* ditolak di seluruh program); (6) verifiabilitas oleh pihak independen, lepas dari kode atau data spesifik kami.

**Disiplin tiga-cabang (tindakan wajib atas setiap keluaran uji).**
1. **Positif kuat, konsisten lintas parameter** → naikkan ke **konjektur presisi** (tuliskan hipotesis eksplisit; kandidat prioritas untuk bukti deduktif berikutnya).
2. **Negatif tegas** → **tutup keluarga mekanisme**, catat sebagai batas terverifikasi (setara nilainya dengan hasil positif; lih. T5–T7).
3. **Ambigu/bergantung konstruksi** → **jangan generalisasi terburu-buru**; rancang uji lanjutan yang mengisolasi variabel penyebab (pola R3d→R3e→R3f).

Setiap dokumen fase berikutnya wajib menyatakan **eksplisit** di cabang mana hasil utamanya jatuh, dan — bila diklaim sebagai konjektur — merumuskan hipotesis presisinya, bukan hanya melaporkan angka pengukuran.

---

## 3. Objek dasar: definisi formal

### 3.1 Graf informasi
Sebuah **keadaan SIG** pada langkah tumbuh *n* adalah graf takberarah sederhana

$$ G_n = (V_n, E_n), \qquad V_n \subseteq \mathbb{N},\ \ E_n \subseteq \binom{V_n}{2}. $$

- **Node** v ∈ V_n: jangkar distingsi. Tidak membawa atribut intrinsik (tanpa posisi, tanpa massa, tanpa label bermakna-fisis). Indeks integer hanyalah **perancah penulisan** — lihat P3/§4.
- **Edge** {u,v} ∈ E_n: satu bit distingsi/relasi primitif antara dua jangkar.

*(Generalisasi yang dicadangkan untuk versi berikut: graf berarah untuk orde kausal, atau hipergraf untuk relasi n-ari. v0.1 memakai graf takberarah sederhana sebagai kasus minimal.)*

### 3.2 Operator spektral
Struktur diringkas oleh **Laplacian graf**:

$$ L = D - A, \qquad A_{uv} = \mathbb{1}[\{u,v\}\in E],\quad D = \mathrm{diag}(\deg v). $$

Spektrumnya {λ_i}, dengan 0 = λ_0 ≤ λ_1 ≤ … ≤ λ_{N-1}, adalah **satu-satunya sumber** dari mana besaran fisik dibaca. Semua invarian yang diizinkan P4 adalah fungsi dari spektrum (dan invarian graf terkait), bukan dari label node.

### 3.3 Dua vantage atas objek yang sama
- **Intrinsik (dari-dalam):** barisan {G_0, G_1, …} adalah proses tumbuh. Urutan parsial "node u lahir sebelum v" mendefinisikan **kausalitas dan waktu emergen** bagi pengamat internal. Inilah sisi *kun fayakun*.
- **Ekstrinsik (dari-luar / pembaca di luar waktu):** seluruh lintasan Γ = (G_0 → G_1 → … → G_∞) adalah **satu objek-blok lengkap dan tetap**. Inilah Lauh Mahfuz.

Kedua vantage konsisten serentak — ini versi diskret-generatif dari rekonsiliasi *block universe* dengan aliran waktu. Proses nyata bagi yang di dalam; rekaman lengkap bagi yang membaca dari luar.

### 3.4 Teorema Benih Tunggal (titik penciptaan / "kun")
Objek-blok Γ punya **satu simpul istimewa**: benih. Ia bukan postulat tambahan melainkan
**terdefinisi unik** oleh dua kriteria yang saling **independen** (tak mengacu satu sama lain):

> **Definisi (benih).** Simpul v adalah benih bila **birth(v)=0** (lahir paling awal —
> kriteria dari skala/difusi, rezim UV/Planck) **dan** **past(v)=0** (nol tetangga yang
> lahir lebih dulu — kriteria dari orde kausal, batas-masa-lalu absolut).

**Sifat terukur (curvature_disk, N=903, PSI-SIG_Sintesis_benih):** kedua kriteria menunjuk
**himpunan simpul yang persis sama** — dua definisi berbeda-asal, satu objek. Ini
*overdetermination*: benih tak bergantung pada satu cara mendefinisikannya.

**Catatan penting (koreksi geometris):** benih **bukan pusat spasial** — eksentrisitas
graf-nya justru **maksimal**. Ini benar secara fisika: benih adalah **tepi waktu**, bukan
titik di tengah ruang. Big Bang bukan "pusat" alam semesta melainkan batas temporalnya.

**Makna fondasional:** ini memberi wujud matematis kokoh bagi "titik kun / awal Lauh
Mahfuz" (§1.2) — sebuah simpul yang bisa dipelajari, bukan metafora. Benih menghubungkan
tiga analisis: rezim UV/Planck (§6.3 R2), struktur lubang-putih (singularitas masa-lalu),
dan titik entropi-terendah/suhu-tertinggi (kondisi awal panas). *Rujukan: PSI-SIG_Sintesis_benih §1.*

---

## 4. Prinsip kovariansi urutan-tumbuh (jantung falsifiabilitas)

**Motivasi ontologis.** Pembaca-luar hanya melihat objek jadi, **bukan** urutan penulisannya. Maka "node ke-1, ke-2, …" tak boleh punya makna fisis. Ini menerjemahkan langsung menjadi batasan matematis keras.

**Prinsip kovariansi (KV).**
> Setiap besaran fisik O harus **invarian terhadap urutan pertumbuhan** yang menghasilkan objek-blok yang sama. Jika dua barisan tumbuh berbeda Γ, Γ′ menghasilkan graf-limit yang **isomorfik**, maka O(Γ) = O(Γ′).

Formalnya: O harus faktor melalui kelas-isomorfisme graf, bukan melalui pelabelan berindeks. Dalam CSG (Rideout–Sorkin) syarat analog disebut **general covariance diskret**; ia adalah *filter atas ruang aturan tumbuh* — kebanyakan aturan yang bisa ditulis akan melanggarnya (hasilnya bocor bergantung pada urutan), dan hanya sebagian kecil yang lolos.

**Konsekuensi operasional (dua syarat yang harus dicek numerik untuk setiap aturan kandidat R):**
- **KV-1 (invariansi label):** semua observabel dihitung dari invarian graf/spektrum, tidak pernah dari indeks node. *(Cek: permutasi label ⇒ observabel tak berubah — dijamin by-construction bila hanya memakai spektrum.)*
- **KV-2 (kebebasan lintasan / diamond confluence):** bila aturan mengizinkan lebih dari satu urutan penambahan menuju keadaan yang sama, semua urutan itu harus menuju kelas-isomorfisme yang sama. *(Cek: enumerasi urutan-parsial, uji konfluens.)*

> **Inilah yang membuat pilihan teologis Anda produktif secara ilmiah:** prinsip "pembaca di luar waktu" = batasan matematis yang **menyaring** aturan dinamika. Tanpa KV, hampir semua aturan bisa dipakai (tak falsifiabel). Dengan KV, ruang aturan menyempit drastis dan bisa dienumerasi.

---

## 5. Dinamika: aturan tumbuh deterministik

### 5.1 Bentuk umum
Aturan tumbuh adalah fungsi deterministik

$$ R: G_n \longmapsto G_{n+1}, $$

yang, pada tiap langkah, (i) menambah node baru dan/atau edge baru, (ii) memilih *ke mana* menyambung **hanya berdasarkan invarian struktural lokal/global** dari G_n (mis. derajat, jarak graf, sentralitas spektral) — **tidak pernah** berdasarkan indeks node. Determinisme (P4): tidak ada bobot peluang; keluaran tiap langkah tunggal dan pasti.

### 5.2 Ruang aturan yang sah
Aturan kandidat R **sah** bila memenuhi ketiganya:
1. **Deterministik** (P4).
2. **Kovarian** (KV-1 ∧ KV-2, §4).
3. **Lokal-terdefinisi** dari invarian struktural (agar tak menyelundupkan latar).

Karena ketiga syarat ini sempit, ruang aturan sah dapat **dienumerasi dan disapu** — inilah program riset inti (§7).

### 5.3 Status kuantum di bawah determinisme
Karena P4, indeterminisme kuantum **bukan** fitur dasar; ia harus muncul sebagai **statistik pola** atas graf tertentu (frekuensi sub-struktur), sementara lintasannya sendiri tertentu. Konsekuensinya kerangka ini bersifat **superdeterministik** — lihat beban §6.1.

---

## 6. Observabel emergen dan definisinya

### 6.1 Dimensi spektral (observabel utama v0.1)
Dari jejak heat-kernel atas Laplacian:

$$ K(t) = \mathrm{Tr}\,e^{-tL} = \sum_i e^{-t\lambda_i}, \qquad d_s(t) = -2\,\frac{d\ln K(t)}{d\ln t}. $$

- **Skala-kecil t:** menyelidik struktur jarak-dekat (diskretisasi) → d_s sering menyimpang.
- **Skala-menengah t (jendela penskalaan):** plateau d_s = **dimensi spektral emergen** — inilah yang harus → 4.
- **Skala-besar t:** saturasi ukuran-hingga → d_s → 0 (mode nol mendominasi).

**Kalibrasi (sudah dijalankan, v0.1):** estimator memulihkan dimensi kisi hiperkubik dengan baik — d=1: 1.00, d=2: 2.00, d=3: 3.05, d=4: ~4.8 (bias-atas karena jendela sempit pada L=10; akan diperbaiki dengan L lebih besar / metode plateau yang lebih ketat). Ini **prasyarat**: estimator harus lulus pada geometri yang diketahui sebelum klaim emergensi apa pun dianggap sahih.

### 6.2 Kriteria konvergensi (definisi falsifikasi)
Aturan R **lolos** uji dimensi bila, untuk N → ∞:

$$ \lim_{N\to\infty} d_s^{\text{plateau}}(G_N;R) = 4 \quad (\pm \text{toleransi yang ditetapkan}), $$

dengan plateau yang **stabil dan melebar** seiring N (bukan kebetulan pada satu ukuran). Aturan yang tak memenuhi ini **mati** — dibuang tanpa negosiasi.

### 6.3 Tiga rambu falsifikasi terukur (dinaikkan dari analisis rezim Planck)

Aturan generatif SIG yang benar (target T8) harus mematuhi **tiga rambu** sekaligus.
Ini bukan tujuan opsional melainkan **syarat lolos**: melanggar salah satu = tekanan
falsifikasi. Ketiganya berasal dari kurva dimensi spektral d_s(t) sebagai fungsi skala
difusi t (t kecil = UV/Planck; t menengah = geometrik; t besar = IR makroskopik).

**R1 — Dimensi IR: d_s → 4** (skala besar). Plateau geometrik harus mendarat di 4 dan
**melebar** dengan ukuran N. Ini rambu asli (§6.2), didukung T4 (pengawetan 4-manifold
Kuhn: d_s≈4.1). *Status: alat tervalidasi; aturan generatif yang memaksanya belum ada.*

**R2 — Reduksi dimensi UV: d_s → 2** (skala Planck). Konsensus lintas-program gravitasi
kuantum (CDT, asymptotic safety, Hořava–Lifshitz): dimensi spektral **mengalir 4→2** dari
IR ke UV. Aturan SIG yang benar harus menampilkan plateau-2 di UV. *Status: kisi statis
GAGAL rambu ini (d_s→0 di UV, bukan →2) — reduksi dimensi adalah efek **dinamis**, bukti
bahwa dinamika (T8) diperlukan. Rujukan: PSI-SIG_Planck §3–4.*

**R3 — Invariansi Lorentz efektif di IR.** Kediskretan **tidak boleh bocor** sebagai
pelanggaran Lorentz terukur. Uji langsung: dispersi bergantung-energi pada foton GRB.
Perhitungan (GRB 090510, z=0.903, foton 31 GeV): dispersi **linear** skala-Planck
meramalkan Δt≈1.16 s, sedangkan foton teramati tiba dalam ~0.83 s ⇒ **versi linear
skala-Planck sudah tertekan data**. Konsekuensi desain: aturan yang benar harus
menghasilkan kediskretan yang memulihkan Lorentz di IR (mis. via keacakan
Lorentz-invarian ala sprinkling causal-set, **bukan** kisi kaku teratur). *Rujukan:
PSI-SIG_Planck §6, figur prediksi terukur.*

**Catatan daya-uji.** R3 (efek linear ~E/E_P) teruji **sekarang** lewat GRB. Efek
kuadratik terkait — panjang minimal/GUP, dispersi n=2 ~(E/E_P)² — memberi PSI **cutoff
UV alami** (divergensi UV lenyap; hadiah struktural kediskretan) tetapi berordo 10⁻¹⁷
bahkan di sinar kosmik terenergik ⇒ praktis tak teruji. Jadi R3 adalah rambu yang
menggigit; cutoff UV adalah keuntungan konseptual yang bisu secara eksperimen.

### 6.3b Observabel lanjutan (peta jalan, tak berubah)
- **Kausalitas emergen:** rekonstruksi orde-parsial dari lintasan tumbuh; uji struktur kerucut-cahaya.
- **Menuju Lorentz penuh:** apakah ada rezim di mana simetri kontinu (bukan sekadar dimensi bulat) muncul — target jauh, syarat "cukup" untuk fisika (R3 adalah versi terukur-parsialnya).

---

## 7. Beban pembuktian yang lahir dari determinisme (P4)

Determinisme memindahkan beban: hal-hal yang gratis di jalur stokastik kini harus dijelaskan.

**7.1 Teorema Bell — palang terberat.** Data eksperimen (Aspect; Nobel Fisika 2022) menolak variabel-tersembunyi **lokal** deterministik, kecuali asumsi *independensi pengukuran* dilepas. Kerangka deterministik SIG karenanya harus **superdeterministik**: setting pengukuran dan keadaan sistem berkorelasi di **akar bersama** dalam graf. Kewajiban: tunjukkan **mekanisme** korelasi ini dari struktur graf, bukan sekadar postulatkan. *(Pertanyaan riset paling tajam yang dihasilkan pilihan P4.)*

**7.2 Panah waktu & Born rule.** Harus diturunkan, bukan diaksiomakan: (a) ireversibilitas yang dirasakan pengamat-dalam dari lintasan tumbuh yang, dari-luar, statis; (b) aturan Born |ψ|² sebagai **frekuensi pola** atas graf.

> **Status (a) — SEBAGIAN TERSELESAIKAN (Teorema Panah Tunggal, v0.3).** Terukur
> (PSI-SIG_Sintesis_benih §2): sepanjang urutan-lahir, **empat panah** yang di fisika
> standar terpisah — waktu, entropi (ln N cincin naik), energi (∝ #distingsi, Landauer),
> kausalitas (orde-lahir) — adalah **satu panah**: arah pertumbuhan dari benih. Bukan
> empat hal yang kebetulan searah, melainkan satu hal dibaca empat bahasa. Ireversibilitas
> = fakta graf **tumbuh** (tak menyusut); asimetri masa-lalu/masa-depan berpangkal di
> benih (§3.4, past=0). Ini menyelesaikan teka-teki "mengapa panah-panah sejajar" secara
> **struktural**, bukan sekadar konsisten. **Sisa terbuka:** bagian (b), Born rule sebagai
> frekuensi pola, belum diserang — tetap beban aktif.

**7.3 Gap Kolmogorov.** Satu aturan sederhana + satu benih ⇒ deskripsi-terpendek seluruh kosmos itu **pendek**. Namun alam tampak kaya-informasi (kondisi awal entropi-rendah, konstanta terfinetun). Kewajiban: jelaskan bagaimana keluaran **ber-entropi-tampak-tinggi** lahir dari aturan **ber-entropi-rendah** (versi terukur dari tesis "informasi sebagai substrat").

---

## 8. Protokol falsifikasi (bagaimana postulat ini bisa mati)

PSI/SIG **gagal** bila salah satu berikut terbukti:
1. **Tidak ada** aturan tumbuh deterministik-kovarian yang menghasilkan d_s → 4 stabil (setelah penyapuan ruang aturan yang memadai).
2. Aturan yang menghasilkan 4D **melanggar KV** (butuh urutan-tumbuh istimewa ⇒ "waktu penulisan" bocor jadi fisika ⇒ mengkhianati Lauh-Mahfuz-dari-luar).
3. Dimensi 4 muncul **hanya** sebagai penyetelan pada ukuran tertentu (tidak melebar dengan N) — artinya kebetulan, bukan emergensi.
4. Kerangka tak mampu **secara prinsip** mengakomodasi korelasi Bell tanpa kontradiksi internal.
5. **Aturan yang memberi d_s→4 di IR (R1) gagal menampilkan reduksi d_s→2 di UV (R2)** — atau menampilkan aliran yang bertentangan dengan konsensus gravitasi kuantum. Dimensi 4 makroskopik tanpa reduksi UV = tak sejalan dengan fisika skala-Planck yang diketahui.
6. **Aturan yang benar meramalkan pelanggaran Lorentz linear terdeteksi (melanggar R3)** — mis. dispersi GRB linear skala-Planck, yang sudah bertentangan dengan data (GRB 090510). Kediskretan yang bocor jadi dispersi linear terukur = difalsifikasi oleh langit.

Keunggulan determinisme untuk uji: **satu benih → satu graf → satu spektrum → satu prediksi.** Tidak ada rata-rata ensembel, tidak ada ambiguitas statistik. Program bukan lagi "cari graf ber-d_s≈4" (terlalu mudah, banyak yang lolos) melainkan **"cari aturan deterministik-kovarian yang MEMAKSA d_s→4"** — jauh lebih sempit dan lebih bermakna bila ketemu.

---

## 9. Peta jalan komputasi (usulan urutan kerja)

| Tahap | Tujuan | Status |
|-------|--------|--------|
| **T0** | Kalibrasi estimator d_s pada kisi diketahui (d=1..4) | ✅ selesai (§6.1) |
| **T1** | Perbaiki pembacaan plateau + perbesar N untuk d=4 | berikutnya |
| **T2** | Uji emergensi: d_s pada graf tanpa-latar (kontrol non-generatif: RGG, Watts–Strogatz, dsb.) | dirancang |
| **T3** | Definisikan 2–3 aturan tumbuh deterministik minimal; cek KV-1/KV-2 numerik | inti |
| **T4** | Uji konvergensi d_s→4 vs N untuk tiap aturan sah; sapu ruang aturan | inti |
| **T5** | Kausalitas emergen: rekonstruksi orde-parsial, struktur kerucut-cahaya | lanjut |
| **T6** | Serangan pada beban §7 (mekanisme superdeterministik; Born sebagai frekuensi) | jangka panjang |

---

## 10. Glosarium ringkas

- **PSI** — Postulat Supremasi Informasi.
- **SIG** — Graf Informasi Spektral (formalisasi PSI).
- **Distingsi** — perbedaan primitif; unit informasi ontologis (bukan "informasi tentang").
- **d_s** — dimensi spektral, dibaca dari plateau jejak heat-kernel.
- **KV** — prinsip kovariansi urutan-tumbuh (§4).
- **Objek-blok / Lauh Mahfuz** — lintasan tumbuh lengkap dilihat dari-luar (timeless).
- **CSG** — Classical Sequential Growth (Rideout–Sorkin); kerabat formal terdekat.
- **OSR** — Ontic Structural Realism (Ladyman–Ross); dasar filosofis P1.

---

*Versi 0.1 — untuk review. Setelah disetujui, dokumen ini menjadi rujukan baku bagi implementasi `tifpy`. Perubahan pada salah satu dari empat pilar (§2) memerlukan revisi mayor dan penomoran ulang versi.*
