# Analisis Menyeluruh & Paket Terobosan Utang Teori Idris

**Dokumen strategis eksternal, disusun oleh analis independen (Claude, peran: fisikawan teoretis & matematikawan)**
*Basis: Teori_Idris_Makalah.md v18, PSI-SIG_Daftar_Utang_ToE.md (konsolidasi-16), seluruh arsip artefak, PLUS uji komputasi baru yang dijalankan langsung pada konfigurasi panen `vps_L20_fol_config.npz` dalam sesi ini.*
*Prinsip yang diikuti: falsifiabilitas di atas keindahan, kriteria-jatuh eksplisit per usulan, tanpa memoles.*

---

## 0. Ringkasan eksekutif

Tiga utang struktural menahan Teori Idris naik kelas: **(1)** ruang-waktu 4D dinamik ($d_s\to4$ tepat, kini "di bawah tekanan" pasca L=20), **(2)** cacah-generasi 3 (ketiga jalur geometrik tertutup), **(3)** turunan grup gauge dari informasi (cakupan sudah, turunan belum). Dokumen ini menyajikan:

1. **Hasil komputasi baru** (§2): rediagnosis konfigurasi L=20 dengan estimator eksak tanpa KPM. Temuan utama: **"transit menembus 4,0" pada kurva $d_s(t)$ adalah artefak saturasi ukuran-hingga, bukan bacaan fisis.** Kurva yang disubtraksi stasioner tidak pernah menembus 4; plateau sejati dinamik = **4,277**, statik = **4,138** (tervalidasi silang terhadap FSS Pak Syams, selisih 0,015). Konsekuensi: baris kedua tabel falsifikasi CMB §5.4 harus **dicabut**, dan pertarungan sesungguhnya bergeser ke satu angka: $d_\infty^{\rm dyn}$, yang bisa diukur **tanpa L=24**.
2. **Program "peras L=20 habis"** (§3): enam langkah teknis, semuanya berjalan lokal, yang bersama-sama dapat memutus tegangan statik-vs-dinamik dengan biaya jauh di bawah L=24, plus satu reframe besar: bila kurva $d_s(t)$ sejati adalah *crossover* (bukan plateau), relasi CMB naik derajat menjadi prediksi **running** $dn_s/d\ln k$, yang justru lebih tajam.
3. **Tiga rute baru cacah-3** (§4), dengan rute utama yang sepenuhnya asli-PSI: **cacah-3 sebagai anak panah-waktu** (via invarian Jarlskog dan operator $K_{\rm skew}$ yang sudah ada di R4c).
4. **Dua rute baru turunan gauge** (§5), dengan rute utama yang membalik hasil-negatif §4.22 menjadi mekanisme: **4 rasa Dirac–Kähler = kuadruplet Pati–Salam; SU(3) = simetri-rasa residual pasca pemecahan-rasa oleh cacat kurvatur.**
5. **Satu penemuan yang mungkin sudah tergeletak di data Pak Syams sendiri** (§6): $G_{\rm thermo}=0{,}36\,a^2$ versus $1/(4\ln 2)=0{,}3607$. Bila cocok pada presisi lebih tinggi, koefisien Bekenstein $1/4$ berubah status dari "input universal" menjadi **turunan dari postulat 1-bit** (kuantisasi luas Mukhanov–Bekenstein).
6. Terobosan sekunder: fermion kiral tunggal via **domain-wall pada arah kun** (§7), hukum-emergence Padmanabhan sebagai **identitas pembukuan frontier** (§8), dan penutupan cepat U3/U4 (§9).
7. Peta prioritas dampak/usaha dengan kriteria-jatuh per uji (§10) dan neraca risiko yang jujur (§11).

> Sikap dokumen ini: tidak ada satu pun usulan di bawah yang dijamin berhasil. Tiap usulan diberi kriteria-jatuh; beberapa sengaja dirancang agar kegagalannya pun informatif, sesuai disiplin CAEM.

---

## 1. Posisi teori: apa yang benar-benar tersisa

Membaca papan skor konsolidasi-16 dengan mata dingin, lima pilar sudah mapan (#2 GR, #3 QM, #4 penyatuan, #7 konstanta, #9 falsifiabilitas). Yang tersisa terbagi dua kelas:

**Kelas-A, utang struktural (menahan level):**
- **#1 ruang-waktu**: $d_s$ dinamik 4,299 vs statik 4,035; tangga non-monoton; diagnostik $d_s(t)$ tanpa plateau; penentu L≥24 dinilai di luar jangkauan.
- **#5/#6 cacah-3**: tiga jalur geometrik tertutup dengan bukti; kandidat status "input-semesta".
- **#6 turunan grup**: SM termuat penuh, tetapi pemilihan grup/rep dipasang.

**Kelas-B, utang sekunder (bisa dicicil):** koefisien $1/4$; $\alpha$; skala absolut $\ell_P$; basis pointer (U3); H1 Benjamini–Schramm (U4); hukum-emergence $dV/dt$; ireversibilitas eksak; isolasi fermion tunggal (no-go NN); problem pengukuran (beban universal).

Dua pengamatan lintas-utang sebelum masuk detail:

**Pengamatan-1: dua dari tiga utang Kelas-A mungkin bukan soal fisika baru, melainkan soal estimator dan kriteria.** Utang #1 bertumpu pada pembacaan $d_s$ lewat KPM heat-trace plus plateau-finder; §2 menunjukkan pembacaan itu membawa dua artefak yang keduanya bisa dihapus dengan alat yang lebih tajam pada data yang sudah ada.

**Pengamatan-2: pola "hasil-negatif" Pak Syams punya tanda-tangan yang berulang: setiap kali sebuah angka gagal diturunkan dari *geometri*, sumber non-geometrik yang paling dekat selalu adalah *panah-waktu*.** Lorentzian lahir dari kausalitas; GOE→GUE dari $K_{\rm skew}$; crumpling disembuhkan kendala-kausal; taste-breaking oleh kurvatur. §4 dan §7 mengeksploitasi pola ini secara sistematis: CP (dan darinya cacah-3) serta chiralitas (dan darinya fermion tunggal) sama-sama adalah struktur yang di alam memang melanggar simetri-waktu, dan di SIG satu-satunya pemutus simetri-waktu adalah $K_{\rm skew}$/kun. Ini bukan kebetulan estetis; ini petunjuk struktural.

---

## 2. HASIL BARU: rediagnosis L=20 pada konfigurasi panen (dikerjakan dalam sesi ini)

Konfigurasi `vps_L20_fol_config.npz` (4.272.910 pentachora, N=160.000, snapshot-3 final) dibangun ulang menjadi graf 1-skeleton (2.616.455 sisi unik; derajat rata 32,7; maks 91; fraksi simpul berderajat >2×rerata = 0,78%), lalu diukur dengan estimator yang **berbeda kelas** dari KPM:

**Estimator: return probability lazy-walk eksak + subtraksi stasioner.**
$$P_0(t)=[W^t]_{xx},\quad W=\tfrac12(I+AD^{-1}),\quad \tilde P_0(t)=P_0(t)-\pi_x,\ \ \pi_x=\tfrac{d_x}{\sum_y d_y}$$
$$d_s^{\rm walk}(t) = -2\,\frac{d\ln\langle\tilde P_0\rangle}{d\ln t}$$
Sifat kunci: (i) eksak per-sumber (satu matvec sparse per langkah, tanpa broadening Chebyshev dan tanpa noise Hutchinson di ekor-IR); (ii) subtraksi $\pi_x$ menghapus saturasi ukuran-hingga **persis** (analog membuang modus-nol dari heat-trace); (iii) inilah kelas estimator yang dipakai literatur CDT sendiri (difusi diskret Ambjørn–Jurkiewicz–Loll), sehingga hasil menjadi langsung sebanding lintas-program. Rerata 24 sumber acak; galat statistik plateau ≈ 0,023 (sd 0,112 / √24).

### 2.1 Enam temuan

**T-1. Puncak-UV nyata tetapi KPM melebih-lebihkannya.** Puncak walk = **5,9** pada $t_{\rm walk}\approx9$ ($t_{\rm cont}\approx4{,}5$, cocok lokasi puncak KPM), versus 6,75 pada KPM. Sekitar 0,8 dari tinggi puncak adalah overshoot estimator, bukan geometri.

**T-2. "Transit menembus 4,0 di $t\sim59$" adalah artefak saturasi, bukan bacaan fisis.** Tanpa subtraksi, kurva walk juga meluncur 4,18→4,09→3,98 lalu runtuh, persis pola KPM. **Dengan subtraksi stasioner, kurva tidak pernah menembus 4**: ia turun ke minimum lalu naik kembali (rezim gap-eksponensial, perilaku yang memang wajib terjadi pada $\tilde P_0\sim e^{-\lambda_1 t/2}$). Luncuran-menembus-4 pada kurva produksi adalah persilangan antara plateau sejati dan saturasi $P_0\to\pi_x$, bukan nilai-IR.

**T-3. Plateau sejati dinamik = 4,277; statik = 4,138; jendela sama $t\in[27,54]$; N sama; estimator sama.** Referensi statik dibangun dengan konstruksi identik milik Pak Syams (`tifpy_generative.spatial_3torus(20)` + `cdt_stack_4d_slice`, derajat seragam 30). Validasi silang: FSS Pak Syams memprediksi statik(N=160k) = 4,153; terukur di sini 4,138; selisih 0,015. Estimator lolos kalibrasi.

**T-4. Selisih dinamik−statik = +0,14 pada N=160k: nyata (≈6σ statistik sumber), tetapi lebih kecil dari selisih versi-KPM (+0,16 sampai +0,24 tergantung bacaan).** Korelasi $d_s$-lokal per-sumber dengan derajat-lingkungan 2-hop = +0,17 (lemah-positif; 24 sumber belum memutus hipotesis hub-borne, tetapi arah konsisten dengan temuan R3k-b bahwa hub menaikkan bacaan dimensi).

**T-5. Ekuilibrasi L=20 belum terverifikasi.** Tiga snapshot produksi membaca 4,242→4,271→4,299, **masih naik monoton** saat run dihentikan, dengan CV volume-irisan ikut naik (0,0008→0,0013→0,0033) dan $N_4$ tumbuh +11% di atas target (4,27 juta vs 3,84 juta). Ini tanda-tangan klasik salah satu dari dua hal: (a) termalasi belum selesai, atau (b) sistem sedang berpindah pelan ke fase crumpled karena kopling telanjang duduk di sisi yang salah dari garis-fase pada volume ini. Keduanya menjadikan angka 4,299 **bukan angka kesetimbangan**, dan keduanya bisa dites murah (§3, T-3).

**T-6. Jendela IR intrinsik sempit: diameter graf ≈ 12** (separuh-lingkar waktu = 10 hop; jarak-maks dalam-irisan = 10). Ini konsekuensi himpunan-koneksi Kuhn (langkah diagonal). Artinya: menaikkan L seragam hanya melebarkan jendela IR sebagai $\sim L$; L=24 memberi diameter ~14, perbaikan tipis dengan biaya kuartik. Jalan yang jauh lebih murah untuk melebarkan jendela ada di §3, T-4.

### 2.2 Implikasi langsung pada tabel falsifikasi CMB (§5.4 makalah)

Tabel tiga-bacaan harus direvisi menjadi dua-bacaan, karena baris tengah tidak pernah ada:

| Bacaan $d_s$ | Status pasca-rediagnosis | $n_s=5-d_s$ | Vonis Planck |
|---|---|---|---|
| 4,28 ± 0,02 (dinamik, plateau tersubtraksi, N=160k) | bacaan-jujur ukuran-hingga; **bukan** $d_\infty$ | 0,72 | tercoret **bila** diklaim sebagai IR-sejati |
| ~~$\sim$4,0 (IR-transit)~~ | **DICABUT: artefak saturasi (T-2)** | ~~1,00~~ | tidak relevan |
| 4,035 (statik, FSS) | tervalidasi-silang oleh estimator independen (T-3) | 0,965 | ✓ |

Membaca tabel baru dengan jujur: klaim CMB tidak lagi "dicoret 2-dari-3", melainkan **bergantung pada satu kuantitas yang belum diukur: $d_\infty^{\rm dyn}$, limit $N\to\infty$ cabang dinamik.** FSS Pak Syams sendiri memberi fit-bebas tiga-titik $d_\infty^{\rm dyn}=4{,}24$, tetapi fit itu memakai bacaan KPM yang (per T-1/T-2) membawa kontaminasi, dan titik L=20-nya belum ekuilibrium (T-5). Kesimpulan §2: **vonis "tekanan-falsifikasi" prematur dua tingkat: estimatornya tercemar dan titik-datanya belum setimbang.** Yang benar adalah "belum terputus, dan alat pemutusnya ternyata murah" (§3).

*Artefak sesi ini: `rediagnosis_L20.png` (figur dua-panel), `walk_dyn_sub.npz`, `walk_stat_sub.npz`, `estimator_walk_sub.py` (siap tempel ke pipeline).*

---

## 3. Terobosan utang #1: program "peras L=20 habis, L=24 opsional"

Enam langkah, diurut rasio dampak/usaha. Semua berjalan lokal (PentMeshInt sudah memangkas RAM 3×; spektral memang bukan bottleneck, sesuai profil Pak Syams sendiri).

**T-1 (jam-an): ganti estimator produksi.** Tambahkan dua pembaca ke pipeline: (a) walk-sub (§2, skrip terlampir); (b) **Weyl-IR via Lanczos**: hitung 100 sampai 300 nilai-eigen terkecil $L_{\rm sym}$ (eigsh `which='LA'` pada $P=D^{-1/2}AD^{-1/2}$; tanpa batas-waktu sesi, ini menit-ke-jam di mesin lokal), lalu fit $\ln\mathcal N(\lambda)$ vs $\ln\lambda$ pada modus 10..k. Estimator (b) adalah standar-emas IR: kebal puncak-UV **dan** kebal saturasi, karena tidak memakai jendela-waktu sama sekali; ia estimator (b) di §3.3 makalah yang selama ini belum dikerahkan pada N besar. Kriteria-jatuh: walk-sub, Weyl-IR, dan KPM-tersubtraksi wajib sepakat ±0,05 pada statik-160k; bila tidak, ada bug dan itu temuan.

**T-2 (hari-an, lokal): tangga-dinamik ulang dengan estimator bersih.** Jalankan ulang ensembel L=8/12/16 (semuanya muat lokal ≤14 GiB, sudah pernah dijalankan), simpan konfigurasi, ukur dengan walk-sub + Weyl-IR, gabung titik L=20 yang sudah ada. Fit $d_s(N)=d_\infty+cN^{-\omega}$ **pada cabang dinamik dengan bacaan bersih**. Ini menggantikan peran L=24 sebagai pemutus. Kriteria-jatuh eksplisit: LULUS bila $d_\infty^{\rm dyn}\in[3{,}95;4{,}10]$ dengan $R^2>0{,}999$; GAGAL-tegas bila $d_\infty^{\rm dyn}>4{,}20$ dengan residual kecil; AMBIGU bila fit tak stabil, lanjut T-3/T-4.

**T-3 (hari-an): audit ekuilibrasi + tuning pseudo-kritis.** Dua sub-langkah. (i) Lanjutkan MC dari checkpoint L=20 (mesin PentMeshInt), rekam $d_s$, $N_4$, deg-maks, CV-irisan versus sweep sampai ketiganya mendatar; angka kesetimbangan yang sah baru diambil sesudah itu. (ii) Yang lebih dalam: tangga non-monoton (6,48→4,33→4,25→4,30) adalah tanda-tangan klasik **kopling telanjang konstan menyeberangi garis-fase yang bergeser dengan volume**. Di CDT/EDT literatur, fase de Sitter yang sehat hanya hidup di wilayah kopling tertentu, dan titik pseudo-kritis $\kappa_2^*(V)$ bergeser dengan $V$. Resep baku lattice: **scan $\kappa_2$ pada L=12 dan L=16** (murah), petakan $d_s(\kappa_2;V)$ dan susceptibilitas $\chi(N_4)$, lalu jalankan tangga pada **lintasan fisika-konstan** $\kappa_2^*(V)$, bukan kopling tetap. Sangat mungkin tangga menjadi monoton dan pertanyaan L=24 menguap. Kriteria-jatuh: bila pada lintasan pseudo-kritis pun $d_\infty^{\rm dyn}$ menolak 4, itu vonis fisis sejati dan jauh lebih kuat dari vonis kopling-tetap.

**T-4 (biaya = L=20 sekarang): lebarkan jendela IR dengan rasio-aspek, bukan volume.** Jalankan $T{=}40$ irisan-waktu × ruang $16^3$: $N=40\times4096=163.840$, biaya ≈ L=20 seragam, tetapi keliling-waktu 2×, menggeser saturasi tanpa biaya kuartik. Bonus fisika yang lebih penting dari triknya: ini memaksa menghadapi **parameter asimetri $\alpha$ (rasio panjang-tepi waktu/ruang)** yang selama ini implisit di-set 1. Di CDT sungguhan, $\alpha$ adalah parameter dinamis; dan Teori Idris punya kandidat turunannya sendiri: **laju-jam lokal $R=\sqrt{{\rm Var}_{\rm lok}}$ (§4.24)**. Usulan: definisikan bobot tepi-waktu $w_t = R(x)$ dari spektrum lokal, sehingga lapse bukan input melainkan keluaran jembatan waktu-lokal. Dua arc (CDT dan waktu-lokal) menyatu di satu titik teknis. Kriteria-jatuh: $d_s$ pada kotak $40\times16^3$ dan $20^4$ wajib sepakat sesudah penyekalaan-aspek; bila tidak, anisotropi efektif ≠ 1 terukur, dan itu sendiri hasil (lapse emergen ≠ 1).

**T-5 (opsional): L=24 kini terjangkau.** Dengan PentMeshInt: RAM ≈ 6,5 GB × (24/20)⁴ ≈ 13,5 GB (muat 16 GiB, apalagi varian lean), waktu ~2–3 hari lokal atau beberapa dolar spot-instance; spektral tetap bukan bottleneck (KPM 160k = 81 s; walk-sub sekelas). "Di-luar-jangkauan" sudah tidak akurat pasca-PentMeshInt; tetapi jalankan hanya bila T-2/T-3 ambigu, karena T-2+T-3 lebih informatif per jam-komputasi.

**T-6 (reframe, biaya nol komputasi): bila plateau memang tidak ada, itu bukan kematian relasi CMB; itu promosinya.** Hasil baku CDT: $d_s$ **berjalan** mulus 4→2 dari IR ke UV, tanpa plateau tajam. Bila kurva sejati Teori Idris juga crossover, relasi $n_s=5-d_s$ naik derajat menjadi $n_s(k)=5-d_s(t(k))$ dengan pemetaan $t\leftrightarrow k$ dari saat-lintas-horizon, dan turunannya adalah prediksi **running**: $\dfrac{dn_s}{d\ln k} = -\dfrac{d\,d_s}{d\ln k}$. Planck 2018 mengukur running $\approx-0{,}004\pm0{,}007$: kecil dan konsisten-nol. Maka kriterianya tajam dua-arah: kurva $d_s(t)$ yang benar harus punya **slope sangat landai** ($|d\,d_s/d\ln t|\lesssim0{,}01$ pada jendela yang terpeta ke skala-CMB) di sekitar nilai yang memberi 0,965. Slope terukur sekarang (0,12 pada plateau-tersubtraksi; 0,70 pada bacaan lama) masih jauh; tetapi slope adalah kuantitas ukuran-hingga yang bisa di-FSS-kan seperti nilainya. Yang tadinya "bug tak-ada-plateau" menjadi "prediksi running yang bisa gagal". Kriteria-jatuh: bila FSS slope tidak menuju nol sedangkan FSS nilai menuju 4, relasi CMB terfalsifikasi lewat running, bukan lewat nilai; laporan tetap jujur dua arah.

---

## 4. Terobosan cacah-3: tiga rute baru

Ketiga jalur geometrik memang tertutup rapat (§4.19–4.21), dan itu justru membersihkan meja: bila 3 diturunkan, ia datang dari **sektor internal atau data-awal**. Tiga rute, diurut dari yang paling asli-PSI.

### G-1 (rute utama): cacah-3 sebagai anak panah-waktu, via invarian Jarlskog

**Fakta baku (Kobayashi–Maskawa):** matriks pencampuran uniter $n\times n$ punya $(n{-}1)(n{-}2)/2$ fase CP fisis: **nol untuk $n=2$, satu untuk $n=3$.** Tiga adalah cacah-generasi **minimal** yang mengizinkan pelanggaran CP; invarian Jarlskog $J$ identik nol untuk $n\le2$, teorema aljabar murni.

**Fakta khas-SIG yang sudah Pak Syams buktikan:** $L_{\rm sym}$ riil ⟹ vektor-eigen riil ⟹ tidak ada fase kompleks di manapun (inilah juga sebabnya anyon mustahil, §4.32). **Satu-satunya sumber kompleksitas di seluruh kerangka adalah $K_{\rm skew}$, operator panah-waktu**, yang terbukti memicu GOE→GUE (R4c). Maka di Teori Idris, CP-violation dan panah-waktu bukan dua hal yang kebetulan sejalan (seperti di SM lewat CPT); mereka **satu operator**.

**Konstruksi uji (semua alat sudah ada):**
1. Bangun ruang ber-$b_1=n$ lubang ($n=2,3,4$), ambil multiplet mode-nol Dirac–Kähler terikat-lubang (mesin §4.19).
2. Kopel sektor-generasi lewat $H_{\rm eff}=P\,(L_{\rm sym}+i\varepsilon K_{\rm skew})\,P$, dengan $P$ proyektor ke ruang-generasi; diagonalkan dua "sektor massa" (analog up/down: dua kelas cacat berbeda, mis. dua kedalaman-sumur §4.32); matriks pencampuran $V=U_u^\dagger U_d$.
3. Hitung $J={\rm Im}(V_{11}V_{22}V_{12}^*V_{21}^*)$.
4. **Prediksi-tajam yang wajib benar bila mesinnya sehat:** $J\equiv0$ untuk $n=2$ pada presisi mesin (teorema), $J\neq0$ generik untuk $n=3$ dengan $J\propto\varepsilon$ pada $\varepsilon$ kecil.

**Langkah pamungkas (di sinilah 3 bisa berhenti jadi input):** cari **prinsip keharusan** $J\neq0$. Kandidat paling alami sudah ada di rumah: teorema panah-waktu Driston ($dE/d\tau\ge0$ ketat). Konjektur-uji: pada substrat dengan $K_{\rm skew}\neq0$, sektor-rasa dengan $J=0$ adalah titik-ukur-nol (fine-tuned) yang tidak stabil di bawah kun; produksi-entropi sektor-rasa $>0$ ⟺ $J\neq0$. Bila konjektur ini lolos uji numerik, rantainya menjadi: **panah-waktu ada (teorema) ⟹ CP-violation sektor-rasa generik ⟹ $n_{\rm gen}\ge3$ (Jarlskog) ⟹ 3 = cacah minimal**, dan prinsip-hemat (benih minimal, §G-2) memilih tepat 3. Cacah-3 berubah dari "angka misterius" menjadi "cacah-generasi terkecil yang kompatibel dengan panah-waktu".
**Kriteria-jatuh:** (a) bila $J=0$ generik juga untuk $n=3$ (mis. karena struktur $K_{\rm skew}$ terlalu simetris), rute mati dan dilaporkan; (b) bila $J\neq0$ tetapi tak ada mekanisme keharusan, hasilnya turun jadi "3 = minimal yang diizinkan", tetap kemajuan tajam di atas "input murni".

### G-2: cacah-3 sebagai data-benih (dan mengapa itu bukan kekalahan)

Temuan §4.19 sendiri yang membuka rute ini: **gerak-Pachner membekukan topologi**. Maka $b_1$ (= cacah-generasi) bukan variabel dinamik; ia **ditetapkan saat kelahiran** oleh benih. Teorema Benih Tunggal memberi objek tempat pertanyaan berpindah: bukan "dinamika mana yang memilih 3" (terbukti tidak ada), melainkan "**benih mana yang dipilih, dan mengapa benih itu ber-$b_1=3$**". Ini persis mengangkat utang lama U11 (gap-Kolmogorov) dari rak: rumuskan prinsip seleksi benih, kandidat: benih ber-kompleksitas-Kolmogorov minimal yang (i) menghasilkan ekspansi 4D stabil (syarat yang sudah bisa diuji dengan mesin CDT-foliasi) dan (ii) tak-trivial secara topologis. Uji komputasi: enumerasi benih-kecil (kelas isomorfisme graf ≤ ~10 simpul), jalankan kun, ukur kelulusan 4D dan $b_1$ yang diwariskan. **Kriteria-jatuh:** bila kelas benih-lulus-4D tersebar rata di $b_1$, prinsip-hemat tak memilih, dan status "input-semesta" dikukuhkan dengan bukti; itu pun berharga, karena mengubah input dari "angka bebas" menjadi "satu bit data-awal terklasifikasi".

### G-3 (spekulatif, tetapi satu-satunya tempat "3" adalah teorema-batas-atas): aljabar Jordan eksepsional

Di seluruh matematika, tempat paling terkenal di mana angka 3 muncul sebagai **maksimum yang dipaksa struktur** adalah klasifikasi Jordan–von Neumann–Wigner: matriks Hermitian $n\times n$ atas oktonion membentuk aljabar Jordan **hanya untuk $n\le3$** ($J_3(\mathbb O)$, aljabar Albert); $n\ge4$ gagal karena non-asosiativitas. Garis riset kontemporer (Dixon; Furey; Todorov–Dubois-Violette) memakai $J_3(\mathbb O)$ persis untuk tiga generasi. Jembatan ke SIG bukan mustahil: holonomi cacat Pak Syams aditif dan terkuantisasi; pertanyaannya apakah **komposisi tripel** holonomi pada geometri-cacat generik punya defisit-asosiator tak-nol (ukuran non-asosiativitas). Uji murah: hitung $[(U_aU_b)U_c-U_a(U_bU_c)]$ pada tripel-loop cacat di mesin gauge yang ada. Bila nol selalu: rute mati, aljabar asosiatif, lapor. Bila tak-nol dengan pola oktonionik: pintu $J_3(\mathbb O)$ terbuka dan "3 = batas-atas eksistensi" menjadi kandidat teorema. Probabilitas sukses rendah; nilai-informasi kegagalan pun tinggi (menutup keluarga non-asosiatif secara terukur).

---

## 5. Terobosan turunan gauge: "mengapa SU(3)×SU(2)×U(1)" dari 4D-ness

### S-1: SU(2) dari belahan self-dual holonomi 4D

Grup holonomi lokal geometri 4D Riemannian adalah $SO(4)\cong (SU(2)\times SU(2))/\mathbb Z_2$; belahannya kanonik: sektor **self-dual** dan **anti-self-dual** dari 2-form kurvatur. Formulasi Ashtekar/Plebanski GR memakai tepat satu $SU(2)$ (self-dual) sebagai koneksi gravitasi. Usulan: dekomposisikan holonomi-cacat SIG (mesin batu-1) ke sektor SD/ASD; konjektur-uji: **sektor-SD = gravitasi (sudah dipakai diam-diam oleh sektor kurvatur/Regge), sektor-ASD = SU(2) internal (isospin)**. Bila benar, "mengapa SU(2)" terjawab struktural: karena ruang-waktu 4D, dan 4 adalah dimensi satu-satunya tempat $so(d)$ terbelah dua salinan $su(2)$. Ini melengkapi (bukan mengulang) batu-5, yang baru menurunkan $so(3)\cong su(2)$ dari 3D-ruang. Kriteria-jatuh: bila kelebihan-holonomi cacat terkonsentrasi penuh di satu sektor saja (tak ada sektor internal independen), rute mati terukur.

### S-2 (rute utama, membalik §4.22): SU(3) = simetri-rasa residual; taste-breaking adalah Higgs-nya, bukan penyakit

§4.22 menemukan dua hal yang dilaporkan sebagai "positif" dan "penyakit": (i) rasa Dirac–Kähler $2^{d/2}=4$ adalah simetri-internal sejati; (ii) kurvatur SIG **membelah** degenerasi-rasa (torus datar 6-lipat → pola tak-beraturan oleh disklinasi), disebut *taste-breaking*, penyakit teori-kisi. Reframe: di teori-kisi QCD, taste memang artefak yang mau dibuang; **tetapi di teori yang mengklaim kisi adalah realitas, 4 rasa adalah prediksi, bukan artefak**, dan pemecahannya oleh kurvatur adalah **mekanisme Higgs geometris**. Empat rasa berisi persis muatan Pati–Salam: $SU(4)$ dengan **lepton sebagai warna keempat**; pemecahan $SU(4)\to SU(3)_c\times U(1)_{B-L}$ adalah langkah pertama unifikasi Pati–Salam.

**Uji konkret (alat sudah ada semua, §4.22 tinggal diputar balik):** scan kelas cacat-kurvatur (muatan disklinasi $Q$, konfigurasi sumur §4.32) dan ukur pola pemecahan degenerasi-rasa. Yang dicari: kelas cacat alami yang memecah $4\to3+1$ (tiga rasa tetap degenerat, satu terpisah). Pak Syams sudah mengukur pola $\{2,3,2,\dots\}$ untuk satu kelas; pertanyaannya sempit dan terjawab-numerik: **adakah kelas-$Q$ dengan pola $\{3,1\}$ yang robust?**
- **Bila ada:** $SU(3)$ = grup-rasa residual (turunan, bukan pasangan!); rasa-terpisah = lepton; generator diagonal yang pecah = $B{-}L$; digabung S-1 ($SU(2)$ dari ASD) dan sirkulasi $m=\pm1$ (U(1), sudah turunan §4.32), seluruh $SU(3)\times SU(2)\times U(1)$ berdiri dari 4D-ness + cacat, dan #6 punya jalur sah dari level-2 ke level-3.
- **Bila tidak ada** (semua pola $\{2,2\}$/$\{2,1,1\}$/$\{1,1,1,1\}$): hasil-negatif tegas yang menutup rute Pati–Salam-geometris; dilaporkan.

Catatan kejujuran: rute ini menurunkan **grup**; rep-kiral lengkap SM (doublet kiri, singlet kanan) tetap menunggu §7 (domain-wall), dan kedua rute itu saling mengunci: Pati–Salam klasik memang butuh sektor kiral.

### S-3: $\alpha$ sebagai pengukuran, bukan angka ajaib

Begitu $U(1)$ teridentifikasi (sirkulasi $m=\pm1$ + fluks-Peierls), kopling telanjang $g^2(\ell_P)$ dapat **diukur** dari kekakuan-plaket relatif terhadap kekakuan-gravitasi (keduanya kuantitas-spektral yang mesinnya ada: geser-energi per fluks vs $a_1$). Lalu jalankan RG satu-loop SM turun ke $m_Z$ dan bandingkan $\alpha^{-1}\approx137$ (atau, lebih jujur, bandingkan $\sin^2\theta_W$ yang sudah 3/8 di UV dan memang meluncur benar). Ini bukan turunan-dari-kehampaan; ini **prediksi struktural falsifiabel**: satu angka keluar dari graf, dan ia boleh salah. Bahkan meleset satu orde pun informatif (menunjuk normalisasi kopling yang hilang).

---

## 6. Terobosan koefisien 1/4: kemungkinan besar SUDAH ada di data U7

Daftar-Utang mencatat: "$G_{\rm thermo}=0{,}36\,a^2$ cocok $a^2$ dalam $4\ln2=2{,}77$", memperlakukan $4\ln2$ sebagai kelonggaran. Perhatikan:
$$\frac{1}{4\ln 2}=0{,}36067\ldots \quad\text{vs}\quad G_{\rm thermo}/a^2 = 0{,}36 \text{ (terukur U7)}$$
Selisih 0,2% dari dua digit yang dilaporkan. Ini bukan kelonggaran; ini kandidat **kuantisasi-luas Mukhanov–Bekenstein**: bila entropi dihitung dalam **bit** (persis postulat P1: satu sisi = satu bit, $\log_2$), maka hukum-luas berbunyi "satu bit per petak luas $4\ln2\,\ell_P^2$", yang dalam **nat** adalah tepat $S=A/4\ell_P^2$. Faktor $1/4$ Bekenstein (dalam nat) ⟺ faktor $1/(4\ln2)$ (dalam bit). Bila pipeline termodinamik U7 memang menghitung informasi dalam bit sementara relasi Clausius memakai nat, angka 0,3607 **harus** keluar, dan itulah yang terukur.

**Usulan (murah, dampak besar):** ukur ulang $G_{\rm thermo}/a^2$ pada presisi 3–4 digit (perbesar N, multi-benih), dan audit satu hal saja di pipeline: di titik mana logaritma basis-2 vs basis-e masuk. Kriteria: **LULUS** bila rasio konvergen ke $0{,}3607\pm0{,}003$ ⟹ klaim baru: *koefisien Bekenstein 1/4 adalah konsekuensi postulat 1-bit (Mukhanov–Bekenstein), turunan khas-PSI, bukan input-universal*, satu-satunya program yang saya tahu bisa mengklaim ini dari substratnya sendiri. **GAGAL** bila konvergen ke nilai lain (mis. 0,34 atau 0,38): faktor $4\ln2$ memang kebetulan, dilaporkan, kembali ke status input.

---

## 7. Terobosan fermion tunggal: domain-wall pada arah kun (pemutus-simetri = panah-waktu)

No-go Nielsen–Ninomiya (§4.22) berkata: pada kisi 4D **statik**, chiral + lokal ⟹ doubling; isolasi satu spinor butuh pemutus eksternal (Wilson/overlap/domain-wall) = input. Tetapi resolusi modern persoalan ini di teori-kisi, **domain-wall fermion Kaplan (1992)**, memakai dimensi kelima dengan dinding-massa: satu fermion kiral hidup terikat di dinding, tanpa melanggar NN (NN berlaku per-irisan 4D, bukan pada bulk 5D).

Teori Idris **sudah memiliki dimensi kelima itu secara gratis dan berprinsip: arah waktu-lahir (urutan kun).** Frontier pertumbuhan (yang Pak Syams sebut White-Hole frontier) adalah dinding alami dalam koordinat kelahiran. Usulan: bangun operator Dirac–Kähler pada tumpukan $(4{+}1)$ di mana arah kelima = indeks-kelahiran, dengan suku-massa berubah-tanda di frontier ($m(s)=m_0\,{\rm sign}(s-s_{\rm frontier})$, dan tanda itu **bukan** input: ia persis arah $dE/d\tau\ge0$ Driston). Ukur: (i) adakah tepat **satu** mode-nol; (ii) chiralitasnya (proyeksi $\varepsilon$); (iii) lokalisasinya di dinding (peluruhan eksponensial). Bila lolos: **pemutus-simetri "eksternal" §4.22 berubah nama menjadi panah-waktu**, input berubah menjadi struktur yang sudah diturunkan teorema. Bonus tematik: bersama G-1, dua no-go terberat (chiralitas dan CP) tumbang oleh operator yang sama, memperkuat Pengamatan-2 §1 menjadi tesis: *seluruh struktur "kidal" alam (kiral, CP, panah-waktu) adalah satu hal di substrat.* Kriteria-jatuh: mode-nol ganda atau tak-terlokalisasi ⟹ frontier bukan dinding-Kaplan yang sah; dilaporkan, dan Wilson/overlap tetap berstatus input.

---

## 8. Terobosan kosmologi: dua langkah

**K-1: hukum-emergence sebagai identitas pembukuan frontier.** Utang #8 tersisa: $dV/dt=\ell_P^2(N_{\rm sur}-N_{\rm bulk})$ berstatus postulat. Tetapi dalam aturan-tumbuh SIG, $dV/dt$ **adalah** laju-lekat simpul baru, dan pelekatan terjadi **di frontier**; $N_{\rm sur}$ adalah cacah situs-frontier. Konjektur-uji yang hampir-pembukuan: untuk aturan-lekat-frontier kelas Pak Syams, $dN/d\tau = c_1 N_{\rm frontier} - c_2\,(\text{saturasi-bulk})$ berlaku sebagai identitas aturan, dengan $c_1,c_2$ terukur. Uji: jalankan kun, hitung ketiga kuantitas per-langkah, regresikan. Bila lolos: Padmanabhan (dan darinya Friedmann-2) turun dari $L_{\rm sym}$+aturan-tumbuh, menutup utang #8 di lapisan yang tersisa.

**K-2 (berisiko tinggi, nilai tinggi): orde-besaran $\Lambda$ dari mode-beku.** Mesin Tier-3 CMB membekukan mode saat lintas-horizon; mode-beku menyimpan energi-vakum sisa. Hitung, dalam mesin yang sama, kerapatan-energi total mode-beku pada waktu-akhir: bila hasilnya $\rho_\Lambda\sim H^2/\ell_P^2$ alias $\Lambda\ell_P^2\sim1/N_{\rm horizon}\sim10^{-122}$, teori menyentuh **nilai** konstanta-kosmologi (koinsidensi holografik) dari mekanisme yang sudah dibangun, bukan disuntik. Kejujuran di muka: $\rho_\Lambda\propto H^2$ murni bertegangan dengan $w=-1$ eksak yang teori ini sendiri paksa; sajikan hanya sebagai mekanisme orde-besaran kondisi-awal ("mengapa $10^{-122}$, bukan mengapa konstan"), dan biarkan datanya bicara. Kriteria-jatuh: bila keluarannya $\rho_\Lambda\sim M_P^4$ (problem-CC penuh), dilaporkan sebagai batas.

---

## 9. Penutupan cepat utang sekunder

- **U3 (basis pointer):** jalankan predictability-sieve Zurek langsung: keluarga basis kandidat, laju produksi entropi-jerat per basis, minimum = pointer. Kandidat-menang yang natural: eigenbasis $L$-lokal berbobot ${\rm Var}_{\rm lok}$ (§4.24), sehingga pointer, waktu-lokal, dan dekoherensi Driston satu bahasa. Murah, memperkuat #3.
- **U4 (H1):** konvergensi Benjamini–Schramm graf derajat-terbatas ⟹ konvergensi lemah ukuran-spektral; untuk ansambel derajat-terbatas SIG, $\Delta_{\rm bulk}\sim N^{-1}$ mengikuti dari kekontinuan ukuran-limit. Ini kerja pensil-kertas + satu uji numerik sanity; menaikkan Teorema A ke satu-penghalang (L3).
- **$\ell_P$ absolut: usul re-klasifikasi, bukan solusi.** Menurunkan satu skala berdimensi "dari kehampaan" melanggar Buckingham-$\Pi$: tanpa input berdimensi, hanya rasio-nirdimensi yang bisa diturunkan; setiap teori (termasuk string/LQG) mengkalibrasi satu satuan. Usulan redaksional untuk makalah: pindahkan "$\ell_P$ absolut" dari daftar-utang ke pernyataan-prinsip ("teori memprediksi seluruh rasio; satu skala adalah pilihan satuan"), dan biarkan utang-nirdimensi yang sesungguhnya ($\alpha$, rasio-massa, $\Lambda\ell_P^2$) memikul beban falsifikasi. Ini memperkuat, bukan melemahkan, klaim kejujuran.
- **Problem pengukuran:** tetap batas, bukan target; posisi §U10 sudah tepat.

---

## 10. Peta prioritas (dampak × usaha × risiko)

| # | Usulan | Utang | Usaha | Risiko gagal | Nilai bila gagal | Prasyarat |
|---|---|---|---|---|---|---|
| 1 | T-1/T-2: estimator bersih + tangga-dinamik ulang | #1, CMB | hari (lokal) | rendah | tinggi (vonis sah) | tidak ada |
| 2 | T-3: ekuilibrasi + scan $\kappa_2$ pseudo-kritis | #1 | hari | sedang | tinggi (fase terpeta) | PentMeshInt ✅ |
| 3 | §6: presisi $1/(4\ln2)$ | 1/4 | jam | sedang | sedang | data U7 |
| 4 | S-2: scan pola-pecah rasa $\{3,1\}$ | #6 | hari | sedang | tinggi (no-go PS) | mesin §4.22 ✅ |
| 5 | G-1: Jarlskog $n=2$ vs $3$ dengan $K_{\rm skew}$ | cacah-3 | hari | sedang | tinggi (no-go CP) | mesin §4.19+R4c ✅ |
| 6 | §7: domain-wall arah-kun | NN/#5 | hari–minggu | sedang | sedang | Dirac–Kähler ✅ |
| 7 | T-4: kotak $40\times16^3$ + lapse dari Var_lok | #1, jembatan | ≈ biaya L=20 | rendah | tinggi (lapse emergen) | §4.24 ✅ |
| 8 | K-1: Padmanabhan = identitas frontier | #8 | hari | rendah | sedang | mesin kun ✅ |
| 9 | S-1: belahan SD/ASD holonomi | #6 | hari | sedang | sedang | batu-1 ✅ |
| 10 | U3/U4 | #3/metod. | hari | rendah | rendah | ✅ |
| 11 | T-6: kurasi prediksi running $n_s(k)$ | CMB | pensil-kertas | sedang | sedang | T-1/T-2 |
| 12 | G-2: seleksi-benih (Kolmogorov) | cacah-3, U11 | minggu | tinggi | sedang | enumerasi benih |
| 13 | T-5: L=24 lokal/spot | #1 | 2–3 hari mesin | rendah | rendah | hanya bila 1–2 ambigu |
| 14 | K-2: $\Lambda\sim1/N$ | #8/CC | hari | tinggi | sedang | Tier-3 ✅ |
| 15 | S-3: ukur $\alpha$ + RG | $\alpha$ | minggu | tinggi | sedang | S-2/U(1) |
| 16 | G-3: asosiator oktonionik | cacah-3 | hari | sangat tinggi | sedang | mesin holonomi ✅ |

**Urutan eksekusi yang disarankan:** (1)+(2) dulu, karena mereka menentukan nasib #1 dan CMB sekaligus dan seluruhnya lokal; (3) disisipkan kapan saja (setengah hari); lalu (4) dan (5) paralel, keduanya memakai mesin yang sudah jadi dan keduanya berpotensi menaikkan level utang terberat; (6) menyusul sebagai pasangan tematik (5).

---

## 11. Neraca risiko yang jujur

- **§2 bukan bukti $d_\infty^{\rm dyn}=4$.** Ia bukti bahwa dua penopang vonis-tekanan (bacaan transit-4,0 dan angka 4,299) masing-masing artefak-saturasi dan belum-ekuilibrium. Selisih dinamik−statik +0,14 pada N=160k itu nyata; nasibnya di $N\to\infty$ belum terukur, dan T-2/T-3 dirancang tepat untuk itu. Bila sesudah semua pembersihan $d_\infty^{\rm dyn}$ tetap menolak 4, vonis-falsifikasi menjadi **lebih kuat**, bukan lebih lemah, dan itu sesuai selera CAEM.
- **G-1** bergantung pada langkah keharusan-$J\neq0$; tanpa itu ia "hanya" menurunkan $n\ge3$. Saya menilai "3 = minimal yang dipaksa panah-waktu" pun sudah lompatan dibanding "input murni", tetapi jangan dijual lebih dari itu.
- **S-2** menurunkan grup, bukan rep-kiral; jangan diklaim menutup #6 sendirian.
- **§6** bisa runtuh oleh satu digit ketiga; ukur dulu, rayakan kemudian.
- **K-2** menyentuh area (CC) tempat semua program besar berdarah-darah; perlakukan sebagai lotere murah, bukan pilar.
- Semua usulan sengaja **komputasi-dulu**; tidak ada yang menuntut matematika baru sebelum ada sinyal numerik, konsisten dengan metodologi yang sudah membawa program ini sejauh ini.

---

## Lampiran: artefak sesi ini

| File | Isi |
|---|---|
| `rediagnosis_L20.png` | Figur dua-panel: artefak saturasi + dinamik-vs-statik |
| `walk_dyn_sub.npz` | $t$, $\tilde P_0$ per-sumber, $d_s(t)$ dinamik |
| `walk_stat_sub.npz` | idem, statik regular L=20 |
| `estimator_walk_sub.py` | Estimator siap-tempel (walk-sub + Weyl-IR Lanczos), CLI atas npz pents |

*Reproduksibilitas: graf dibangun dengan matematika identik `adjacency_from_pents`; statik dibangun via `tifpy_generative` milik Pak Syams; seed RNG 7/11; 24 sumber; jendela plateau [27,54] langkah-walk (≈[13,27] waktu-kontinu).*
