# Program R4 — Ranah Kuantum Teori Idris
## Dokumen ilmiah utuh: dari struktur kuantum laten hingga dua teorema

*Konsolidasi lengkap fase R4 — fondasi kuantum, dinamika uniter (R4a), kaidah Born (R4b), kelas universalitas (R4c), dan dua langkah formal menuju teorema. Disusun di bawah metodologi CAEM (§2.5 Fondasi v0.4): loop hipotesis-presisi → uji komputasi → vonis tiga-cabang, dengan hierarki kepercayaan demonstrasi < pola empiris < konjektur < teorema.*

**Prinsip pemandu:** *falsifiabilitas di atas keindahan* · tanpa asumsi ad-hoc · tanpa rotasi Wick tak-terbukti.

---

## Abstrak

Teori Idris menurunkan ruang (T8–T8d), arah waktu (P3-KV, White Hole, R3-WHI), dan gravitasi Einstein (R3i–R3j) dari satu operator spektral $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$ pada graf informasi yang tumbuh buta-latar. Program R4 menanyakan apakah **struktur kuantum** lahir dari operator yang **sama**. Kami menemukan: (i) SIG yang lahir tak-teratur sudah **kuantum-kacau** — statistik jarak-nilai-eigen Wigner–Dyson GOE ($\langle r\rangle=0{,}537$ vs acuan $0{,}5307$), sementara SIG bersimetri memberi Poisson-integrable ($0{,}351$); (ii) **dinamika**-nya kuantum sejati — transport balistik ($\sigma\propto t^{0{,}998}$ pada validasi kisi) dan **revival Loschmidt** yang mustahil ditiru difusi; (iii) **kaidah Born** $|c_k|^2$ muncul eksak sebagai kondisi epistemik pengamat intrinsik lewat empat lapis bebas-asumsi-berurutan (envariance, fine-graining, tipikalitas, dekoherensi); (iv) **panah-waktu** ($K_{\rm skew}$, R3-WHI) memicu transisi kelas universalitas **GOE→GUE**. Keempat hasil dibaca dari operator identik — "satu spektrum, empat wajah". Kami kemudian menaikkan status dua temuan: **Teorema B** (lema $\gamma_{\rm dekoherensi}=$ amplitudo-Loschmidt) berdiri sebagai **teorema tanpa-syarat** — identitas aljabar eksak yang berlaku untuk setiap operator self-adjoint; **Teorema A** ($\varepsilon_c\sim N^{-1/2}$) berdiri sebagai **teorema bersyarat** — eksponen $\tfrac12$ mengikuti aritmetika dua scaling terukur ($\Delta_{\rm bulk}\sim N^{-1}$, $v_{\rm lokal}\sim N^{-1}$), tergantung satu hipotesis universalitas yang dinamai dan diakui-terbuka. Kami tegaskan tanpa memoles: program R4 menunjukkan struktur kuantum **muncul bersama** GR dari satu substrat — **bukan** penyatuan GR–QM.

---

## 1. Pendahuluan: posisi mekanika kuantum

### 1.1 GR dan QM menempati sudut berlawanan

Dalam kerangka kami, gravitasi dan kuantum memiliki kesulitan yang **terbalik**. Aksi Einstein–Hilbert *tersembunyi* di koefisien Seeley–DeWitt jejak panas — harus digali dengan usaha (R3i–R3j). Sebaliknya, struktur matematis mekanika kuantum **nyaris sudah ada dengan sendirinya**: operator self-adjoint $L_{\rm sym}$ memberi ruang Hilbert dan Hamiltonian hampir gratis. Yang sulit di ranah kuantum bukan matematikanya melainkan **tafsirnya** — terutama rekonsiliasi determinisme (pilar P4) dengan kaidah probabilistik Born.

### 1.2 Dua ketegangan yang dinyatakan tanpa dibungkus

**[O3.1] Determinisme (P4) vs kaidah Born.** Teori kami deterministik; QM ortodoks probabilistik. Sikap kami sejak fondasi: keacakan bersifat **epistemik** (ketidaktahuan pengamat intrinsik yang tumbuh di dalam graf dan tak dapat membaca seluruh Lauh Mahfuz), bukan ontik. Ini sejalan Interpretasi Automaton Seluler 't Hooft dan superdeterminisme — dan ia **paling kontroversial** dalam program.

**[O3.2] Rute ke dinamika kuantum justru yang dilarang.** Cara baku mengubah difusi $e^{-tL}$ menjadi kuantum $e^{-itL}$ adalah rotasi Wick ($t\to it$) — persis yang kami **tolak** sebagai ad-hoc di penyeberangan Euclidean→Lorentzian. Ketegangan internal sejati. Tetapi juga petunjuk: mungkin langkah yang melahirkan tanda Lorentzian dan langkah yang melahirkan dinamika kuantum adalah **langkah yang sama** — kerucut kausal R3c memilih dinamika hiperbolik orde-2 (Klein–Gordon), $K_{\rm skew}$ R3-WHI memberi evolusi orde-1 mirip-Schrödinger.

Program R4 tidak mengklaim menyelesaikan ketegangan ini. Ia menguji, komputasional dan jujur, **seberapa jauh** struktur kuantum sungguh lahir dari substrat — dan menandai eksplisit di mana ia berhenti.

---

## 2. Fondasi: struktur kuantum yang laten [U2.5]

Sebelum uji dinamis, satu anchor terukur pada SIG yang **benar-benar lahir** (bukan objek buatan):

| klaim | uji | hasil |
|---|---|---|
| Hermitian → spektrum real | $\lvert L-L^\top\rvert_{\max}$ | $0{,}0$ eksak; $\mathrm{Im}(\lambda)_{\max}=0$ → self-adjoint ✓ |
| $e^{-itL}$ uniter | $\lvert U^\dagger U-I\rvert_{\max}$ | $10^{-15}$; $\lVert\psi(t)\rVert=1{,}0000$ lestari $\forall t$ ✓ |

**Temuan tak-terduga — spektrum sudah kuantum-kacau.** Rasio jarak-tetangga nilai-eigen $\langle r\rangle$ (penanda Bohigas–Giannoni–Schmit):

| objek SIG | $N$ | $\langle r\rangle$ | tafsir |
|---|---|---|---|
| random_sphere (tak-teratur) | 600 | **0,537** | Wigner–Dyson (kuantum-kacau) |
| degree_bounded / R3f (tak-teratur) | 600 | **0,552** | Wigner–Dyson |
| poisson_ball3 (3D tak-teratur) | 800 | **0,514** | Wigner–Dyson |
| icosphere (simetri eksak) | 642 | **0,351** | Poisson (integrable) |

*(acuan: Poisson $=0{,}386$ · GOE Wigner–Dyson $=0{,}5307$; Atas–Bogomolny 2013)*

Ini mengikat balik ke R3e secara mendalam: **graf tak-teratur yang sama yang memenangkan penyeberangan Lorentzian juga yang berperilaku kuantum-kacau (GOE)**, sedangkan **simetri (ikosfer) memberi statistik Poisson-integrable** — frame istimewa yang melukai Lorentz (R3e) juga menghapus kekacauan kuantum. Statistik **GOE** (bukan GUE) muncul karena $L_{\rm sym}$ real-simetrik (invarian pembalikan-waktu), mengisyaratkan bahwa arah-waktu butuh bagian non-Hermitian — dikonfirmasi di R4c.

> Menulis "ada ruang Hilbert dan Hamiltonian" di teori ini hampir gratis — itu titik awal, bukan pencapaian. Yang berharga: substrat sudah kuantum-siap **dan** kuantum-nontrivial (kacau), terukur.

---

## 3. R4a — Dinamika uniter: apakah SIG bergerak kuantum?

Pertanyaan: dinamika di atas graf informasi — kuantum (gelombang, $e^{-itL}$) atau klasik (difusi, $e^{-tL}$)? Tiga tanda pembeda kanonik diuji.

![R4a — evolusi uniter: transport balistik + revival Loschmidt pada SIG yang lahir]({{artifact:art_6bc95d67-ce79-445a-a5a9-297f3ed22036}})

### 3.1 Transport balistik ✓ (tegas)

Lebar paket $\sigma(t)=\sqrt{\sum_v P_v(t)\,d(v_0,v)^2}$, slope pada jendela pra-saturasi:

| objek | slope $Q$ ($e^{-itL}$) | slope $C$ ($e^{-tL}$) | vonis |
|---|---|---|---|
| **kisi-segitiga datar (validasi)** | **0,998** | **0,507** | teori $1{,}0$ / $0{,}5$ — sempurna |
| disk 2D (diameter besar) | 0,977 | 0,504 | balistik bersih |
| random_sphere (lahir) | 0,75 | 0,49 | transisi (diameter kecil) |
| intrinsic_ball_3d (lahir) | 0,73 | 0,38 | transisi |

Validasi kisi datar **sempurna** ($t^1$ vs $t^{1/2}$). Pada bola yang lahir, slope-$Q$ turun ke $0{,}73$–$0{,}75$; **kejujuran:** ini efek ukuran-hingga + kurvatur (bola kompak menjenuhkan jendela balistik lebih awal), **bukan** kehilangan sifat kuantum — dibuktikan disk 2D berdiameter besar yang tetap $0{,}977$.

### 3.2 Revival Loschmidt ✓ (definitif)

Tanda yang **mustahil** ditiru difusi:

| objek (lahir) | $L_Q$ minimum → revival | osilasi | $L_{\rm klasik}$ |
|---|---|---|---|
| random_sphere | $0{,}025\to$ **0,062** | 5 puncak | monoton $\to0{,}007$ |
| degree_bounded (R3f) | $0{,}015\to$ **0,048** | 7 puncak | monoton $\to0{,}009$ |

Kesetiaan kuantum **jatuh lalu bangkit kembali berulang** — jejak spektrum diskret berinterferensi konstruktif periodik. Difusi secara matematis **tak dapat** revival (semua mode $e^{-t\lambda}$ turun monoton); hanya fase kompleks $e^{-it\lambda}$ bisa. Tanda kuantum sejati, dikonfirmasi pada SIG yang lahir.

### 3.3 Interferensi spasial statis — INKONKLUSIF (dilaporkan jujur)

Uji frinji dua-paket memberi visibilitas rendah pada **semua** objek (kisi $0{,}14$; takatur $0{,}05$). **Kami tidak mengklaim ini tanda kuantum.** Diagnosis: dispersi nonlinear pada graf melengkung mengacak fase → frinji spasial-statik tercuci. Interferensi *ada* (terbukti lewat revival temporal §3.2), tetapi manifestasi spasialnya butuh paket-Gaussian bermomentum — agenda lanjut.

**Vonis R4a:** evolusi di atas SIG yang lahir adalah **kuantum, bukan klasik**. Dua tanda utama (balistik, revival) tegas; satu (frinji) inkonklusif-jujur. Kontinuasi $t\to it$ menghasilkan fisika kuantum sah **tanpa** diandaikan — ia terukur benar.

---

## 4. R4b — Kaidah Born dari determinisme: utang tersulit

Dapatkah $|\psi|^2$ diturunkan tanpa mengandaikannya? Diserang lewat empat lapis, dari yang paling bebas-asumsi.

![R4b — kaidah Born: envariance, fine-graining, tipikalitas, dekoherensi]({{artifact:art_f2b2575e-2d95-4169-9e0a-d6c1a6ee5f32}})

### 4.1 Lapis 1 — Envariance (indiferens dari simetri)

Untuk keadaan terjerat-maksimal $|\Phi\rangle=\tfrac1{\sqrt M}\sum_m|m\rangle_S|m\rangle_E$: permutasi label-**sistem** saja $(U_S\otimes I)$ memberi $\lVert\Delta\Phi\rVert=1{,}414$ (mengubah keadaan), tetapi dikompensasi lingkungan $(U_S\otimes U_E)$ memberi $\lVert\Delta\Phi\rVert=0{,}00$ **eksak** (envariant). Karena permutasi hasil-sistem dapat dibatalkan sepenuhnya oleh operasi pada lingkungan tak-teramati, semua hasil **harus ekuiprobabel** — kesimpulan dari simetri, tanpa aksioma probabilistik.

### 4.2 Lapis 2 — Fine-graining (dari ekuiprobabilitas ke $|c_k|^2$)

| $|c_k|^2$ target | $M$ | $n_k$ | cacah → $p_k$ | naif $1/K$ |
|---|---|---|---|---|
| $(2/3, 1/3)$ | 3 | $(2,1)$ | **$(2/3, 1/3)$** ✓ | $1/2$ ✗ |
| $(1/2, 1/4, 1/4)$ | 4 | $(2,1,1)$ | **$(1/2, 1/4, 1/4)$** ✓ | $1/3$ ✗ |
| $(3/5, 3/10, 1/10)$ | 10 | $(6,3,1)$ | **$(3/5, 3/10, 1/10)$** ✓ | $1/3$ ✗ |

Mencacah **cabang setara** memberi $|c_k|^2$ eksak. Verifikasi kunci: $n_k/M$ ini **bukan** diletakkan tangan — ia **nilai-eigen matriks-kerapatan tereduksi** $\rho_S=\mathrm{Tr}_E|\psi\rangle\langle\psi|$. Struktur Hilbert **memaksa** eksponen 2. (Asumsi yang ditandai: measure additivity — ditutup independen oleh teorema Gleason, dim $\geq3$.)

### 4.3 Lapis 3 — Tipikalitas (indiferens epistemik)

| #sampel | frekuensi (indiferens) | galat RMS |
|---|---|---|
| 200 | $(0{,}45; 0{,}31; 0{,}25)$ | $0{,}039$ |
| 20 000 | $(0{,}503; 0{,}298; 0{,}199)$ | $0{,}0021$ |
| 200 000 | $(0{,}500; 0{,}299; 0{,}200)$ | $0{,}0005$ |

Indiferens atas microstate **setara** konvergen ke Born $|c_k|^2$ dengan galat $\propto N^{-1/2}$. Keacakan **epistemik** (ketidaktahuan atas microstate) mereproduksi statistik Born — persis klaim ontologi intrinsik/ekstrinsik.

### 4.4 Lapis 4 — Dekoherensi pada SIG yang lahir (spesifik-SIG)

Model Zurek qubit $\otimes$ lingkungan-SIG, kopling $H=\sigma_z\otimes L$ → dua cabang $e^{\mp itL}\phi_0$. Faktor dekoherensi $\gamma(t)=\langle\phi_0|e^{2itL}|\phi_0\rangle$ **adalah persis amplitudo-kembali Loschmidt R4a**. Terukur (`random_sphere` $N{=}1600$, $|c_0|^2{=}0{,}7$): diagonal $\rho_{kk}=|c_k|^2$ **eksak $\forall t$** (dekoherensi tak pernah menyentuh bobot Born); off-diagonal $0{,}458\to0{,}056$ (mati $8{,}2\times$). Koherensi-sisa meluruh $\propto N^{-1/2}$: **makin besar lingkungan, makin tajam dekoherensi**.

**Vonis R4b:** rumah ontologis tepat, resep Born memberi $|c_k|^2$ **eksak**. Ditandai jujur yang belum tuntas: measure additivity diandaikan (ditutup Gleason), basis pointer sebagian dipilih, "mengapa satu hasil aktual" tetap terbuka — masalah **seluruh** fisika kuantum, bukan milik kami sendirian. Teori Idris **tidak menyelesaikan** masalah pengukuran; ia memberi tempat alami dan konsisten baginya, plus satu prediksi baru (hukum dekoherensi $N^{-1/2}$).

---

## 5. R4c — Panah-waktu sebagai kelas universalitas kuantum

Penutup program: apakah panah-waktu (orde-lahir, $K_{\rm skew}$ dari R3-WHI) terbaca di statistik spektral?

![R4c — crossover GOE→GUE via K_skew: panah-waktu terbaca di statistik spektral]({{artifact:art_2298664d-063c-41eb-9714-3f2105ab0005}})

### 5.1 Konstruksi (tanpa asumsi ad-hoc)

Operator berparameter $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$, dengan $K_{\rm skew}$ = antisimetri orientasi urutan-lahir ($i\prec j$ bila $i$ lahir lebih dulu) — persis operator adveksi/panah-waktu R3-WHI. Suku $i\varepsilon K_{\rm skew}$ berperan sebagai "fluks magnetik graf": ia membuat amplitudo lompatan maju $\ne$ mundur, memecah simetri-T, **sambil menjaga $H$ tetap Hermitian**. Verifikasi $\forall\varepsilon$: $\lvert H-H^\dagger\rvert_{\max}=0$, $\mathrm{Im}(\lambda)_{\max}=10^{-15}$; sedangkan $\lvert H-H^*\rvert=1{,}0\ne0$ (T pecah). Tak ada parameter bebas selain $\varepsilon$ yang memang disapu.

### 5.2 Transisi terukur (random_sphere $N=2200$)

| $\varepsilon$ | $\langle r\rangle$ | kelas |
|---|---|---|
| 0 | **0,539** | GOE (T-utuh) |
| 0,003 | 0,579 | crossover |
| 0,01 | 0,588 | GUE |
| 0,1 | 0,606 | GUE |
| 1,0 | 0,602 | GUE |

Pada $\varepsilon{=}0$, SIG lahir adalah **GOE**; menyalakan $K_{\rm skew}$ mendorong ke **GUE**. $P(s)$ penuh mengonfirmasi: repulsi tingkat naik dari $P\propto s^1$ (GOE) ke $P\propto s^2$ (GUE), kedua ujung cocok surmise Wigner tanpa fit.

### 5.3 Crossover tajam — dan mengapa justru benar

Transisi sudah GUE di $\varepsilon\approx0{,}01$ — tajam. Ini prediksi teori matriks-acak: $\varepsilon_c\sim N^{-1/2}$ (untuk $N{=}2200$, $\varepsilon_c\approx0{,}02$). **Implikasi fisis mendalam:** di limit termodinamik $N\to\infty$, $\varepsilon_c\to0$ — **panah-waktu sekecil apa pun mendorong sistem sepenuhnya ke GUE**. Simetri-T pada SIG makroskopik adalah **titik tak-stabil**: begitu ada orientasi orde-lahir (teori kami **selalu** punya, via P3-KV Panah Tunggal), kelas universalitasnya GUE. Panah-waktu biner di limit besar.

**Prediksi [U-R4c.5]:** SIG merealisasikan dua dari tiga ensemble Dyson — GOE (T-simetrik) dan GUE (T-pecah). Kelas ketiga **GSE** (simplektik, butuh simetri Kramers spin-½) **absen** — struktur informasi murni tak punya spin intrinsik, konsisten dengan materi belum lahir.

**Vonis R4c:** panah-waktu SIG terbaca sebagai transisi kelas universalitas GOE→GUE — tautan tak-terduga antara arah-waktu kausal (R3-WHI) dan teori matriks-acak.

---

## 6. Trilogi spektral: satu operator, empat wajah

Program R4 menutup gambaran yang koheren — keempat hasil dibaca dari operator **identik** $L_{\rm sym}$ (dan perturbasi panah-waktunya):

| wajah | fenomena | dibaca dari |
|---|---|---|
| **[U2.5]** statistik Wigner–Dyson | SIG = matriks-acak kuantum | jarak-nilai-eigen $L_{\rm sym}$ |
| **R4a** revival dinamis | dinamika kuantum sejati (balistik + Loschmidt) | $e^{-itL_{\rm sym}}$ |
| **R4b** faktor dekoherensi | kaidah Born epistemik ($\gamma=$ Loschmidt) | $\langle\phi_0\rvert e^{2itL_{\rm sym}}\lvert\phi_0\rangle$ |
| **R4c** kelas universalitas + tuas $K_{\rm skew}$ | panah-waktu memilih GOE vs GUE | $\mathrm{spec}(L_{\rm sym}+i\varepsilon K_{\rm skew})$ |

Konsistensi internal ini — bukan empat trik terpisah melainkan satu objek dibaca empat cara — adalah bukti terkuat bahwa struktur kuantum teori **koheren**, bukan tempelan.

---

## 7. Dua langkah formal menuju teorema

R4a–R4c berhenti di status "pola empiris" dan "konjektur". Bagian ini menaikkan **dua** temuan ke status formal — satu penuh, satu bersyarat — dengan verifikasi keenam syarat teorema (§2.5 Fondasi: presisi, deduktif, generalitas, kebaruan, non-sirkularitas, verifiabilitas).

![Dua langkah menuju teorema: eksponen bersyarat (A) + lema tanpa-syarat γ=Loschmidt (B)]({{artifact:art_9e792387-128f-4dc8-93d0-2331c41fd55f}})

### 7.1 Teorema B — Lema $\gamma=$Loschmidt (TANPA-SYARAT)

Ini teorema penuh pertama program, dicapai justru karena ia **tidak** membutuhkan universalitas apa pun.

**Lema B.1.** Misal $L$ operator self-adjoint dengan dekomposisi spektral $L=\sum_k\lambda_k|\phi_k\rangle\langle\phi_k|$, dan $|\psi_0\rangle$ keadaan awal dengan bobot spektral $p_k=|\langle\phi_k|\psi_0\rangle|^2$. Definisikan amplitudo-kembali kuantum $A(t)=\langle\psi_0|e^{-itL}|\psi_0\rangle=\sum_k p_k e^{-it\lambda_k}$ (R4a) dan faktor dekoherensi model dua-cabang $H_\pm=\pm L$: $\gamma(t)=\langle\psi_0|e^{-it\beta L}|\psi_0\rangle$ dengan $\beta=2$ (R4b). Maka
$$\boxed{\;\gamma(t)=A(\beta t)\quad\text{dan}\quad |\gamma(t)|^2=L_Q(\beta t)\;}\quad\text{eksak,}$$
di mana $L_Q(t)=|A(t)|^2$ kesetiaan Loschmidt.

**Bukti.** Substitusi dekomposisi spektral: $\gamma(t)=\sum_k p_k e^{-it\beta\lambda_k}=\sum_k p_k e^{-i(\beta t)\lambda_k}=A(\beta t)$. Modulus-kuadrat memberi $|\gamma(t)|^2=|A(\beta t)|^2=L_Q(\beta t)$. $\blacksquare$

**Verifikasi enam syarat:** (1) presisi ✅; (2) deduktif ✅ — substitusi aljabar tiga baris, verifikasi numerik (galat $=0{,}0$ eksak, termasuk cek matriks-langsung $e^{-i\beta tL}$ tanpa lewat spektrum, mengecualikan sirkularitas) hanya mengilustrasikan; (3) generalitas ✅ — **setiap** operator self-adjoint, **setiap** keadaan awal, bukan spesifik SIG; (4) kebaruan 🟡 — identitas elementer tetapi interpretasinya baru: dua besaran fisis yang diukur independen (revival R4a, dekoherensi R4b) adalah **objek matematis yang sama**; (5) non-sirkularitas ✅; (6) verifiabilitas ✅.

**Status: 🟢 TEOREMA (tanpa-syarat)** — status teorema penuh pertama program. Konsekuensi fisis: revival Loschmidt (bukti dinamika kuantum) dan peluruhan koherensi (mekanisme menuju Born) dikendalikan oleh **satu** fungsi spektral; satu pengukuran menentukan keduanya.

### 7.2 Teorema A — $\varepsilon_c\sim N^{-1/2}$ (BERSYARAT)

Skala crossover R4c terurai menjadi tiga lapis epistemik:

| lapis | pernyataan | status |
|---|---|---|
| **L1 (eksak)** | $\sum_{a\neq b}\lvert K_{ab}\rvert^2=\bar d\,N$ (identitas trace) | ✅ teorema (verif. $10^{-15}$) |
| **L2 (terbukti-able)** | $\Delta_{\rm bulk}\sim N^{-1}$ dan $v_{\rm lokal}\sim N^{-1}$ | 🟡 didukung kuat + jalur bukti |
| **L3 (terbuka)** | crossover $\langle r\rangle$ teramati $\Leftrightarrow\Lambda_{\rm PM}\sim1$ | 🔴 universalitas ensemble-tunggal |

**Wawasan kunci:** eksponen $\tfrac12$ **hanya** bergantung L1+L2 — ia **aritmetika** dua scaling. Prefaktor $C$ (yang gagal $21{,}5\times$ di uji terpisah) hidup di L3, **tidak menyentuh eksponen**.

**Definisi yang memindahkan beban.** Alih-alih via "$\langle r\rangle=r_{\rm mid}$" (butuh L3), definisikan lewat parameter perturbatif spektral murni $\varepsilon_c^{\rm spek}(N):=\Delta_{\rm bulk}(N)/\sqrt{v_{\rm lokal}(N)}$, dengan $v_{\rm lokal}=\langle|K_{ab}|^2\rangle_{|a-b|\in[3,30),\rm bulk}$.

**Teorema A.1 (bersyarat).** *Untuk keluarga `random_sphere` ($\bar d\to6$), asalkan* **H1**: $\Delta_{\rm bulk}\sim c_1 N^{-1}$ *dan* **H2**: $v_{\rm lokal}\sim c_2 N^{-1}$, *maka*
$$\varepsilon_c^{\rm spek}(N)=\frac{\Delta_{\rm bulk}}{\sqrt{v_{\rm lokal}}}\sim\frac{c_1 N^{-1}}{\sqrt{c_2 N^{-1}}}=\frac{c_1}{\sqrt{c_2}}\,N^{-1/2},$$
*dengan eksponen $\tfrac12$ **eksak** (tak bergantung $c_1,c_2$).* **Bukti:** aritmetika langsung dari H1, H2. $\blacksquare$

**Dukungan terukur** (6 ukuran $N\in[400,2500]$ × 6 benih, bootstrap $n=5000$):
- **H1** $\Delta\sim N^{-1{,}002}$, CI-95% $[-1{,}004,-1{,}000]$ — konvergensi Benjamini–Schramm graf derajat-terbatas.
- **H2** $v_{\rm lokal}\sim N^{-1{,}035}$, CI-95% $[-1{,}085,-0{,}991]$ — identitas trace L1 (global eksak) + delokalisasi vektor-eigen.
- **Konsekuensi** $\varepsilon_c^{\rm spek}\sim N^{-0{,}485}$, CI-95% $[-0{,}506,-0{,}459]$ — mencakup $-\tfrac12$, **jauh lebih ketat** dari uji berbasis-$\langle r\rangle$ ($[-0{,}78,-0{,}27]$) karena definisi spektral menghapus noise statistik-tingkat.

**Mengapa tetap bersyarat.** Teorema A.1 menyatakan skala $\varepsilon_c^{\rm spek}$ (definisi perturbatif). Mengklaim ini = skala crossover GOE→GUE **teramati** menuntut **L3**: parameter Pandey–Mehta $\Lambda\sim1$ menandai transisi. Untuk matriks Wigner (entri iid), ini teorema universalitas Erdős–Yau — **tetapi** operator kami adalah Laplacian **geometris** + perturbasi antisimetrik, yang kelas universalitasnya **belum dibuktikan** di RMT. Menutup L3 setara memecahkan masalah universalitas terbuka.

**Status: 🟡 TEOREMA BERSYARAT** — naik dari "konjektur presisi" ke "teorema dengan satu hipotesis universalitas yang **bernama, terlokalisasi, dan diakui-terbuka**". Kemajuan sejati: mengubah "asumsi ETH kabur" menjadi "hipotesis universalitas Erdős–Yau untuk operator geometris" — dapat dirujuk ke literatur matematika arus utama dan diserang terpisah.

### 7.3 Ringkasan perubahan status

| temuan | status lama | status baru | penghalang tersisa |
|---|---|---|---|
| $\gamma=$Loschmidt (R4a↔R4b) | identitas numerik | 🟢 **TEOREMA** tanpa-syarat | — (tuntas) |
| $\varepsilon_c\sim N^{-1/2}$ (R4c) | konjektur presisi | 🟡 **teorema bersyarat** | universalitas L3 (Erdős–Yau geometris, terbuka) |

Mengenali beda tajam antara keduanya — satu bisa penuh, satu secara struktural tidak (penghalangnya masalah terbuka, bukan kurang usaha) — adalah inti kematangan metodologi CAEM.

---

## 8. Neraca dan posisi jujur

**Yang ditunjukkan program R4:**
1. Substrat informasi **kuantum-siap** secara struktur ([U2.5]) dan **kuantum-nontrivial** (kacau-Wigner-Dyson, terukur).
2. Dinamika **kuantum sejati** (R4a: balistik + revival Loschmidt).
3. Kaidah **Born eksak** sebagai kondisi epistemik (R4b: empat lapis, dengan yang diandaikan ditandai jujur).
4. Panah-waktu = **kelas universalitas kuantum** (R4c: GOE→GUE).
5. Satu **teorema tanpa-syarat** ($\gamma=$Loschmidt) dan satu **teorema bersyarat** ($\varepsilon_c\sim N^{-1/2}$).

**Yang TIDAK ditunjukkan (ditegaskan tanpa memoles):**
- **Bukan penyatuan GR–QM.** R4 dan R3i–R3j menunjukkan gravitasi dan kuantum **muncul bersama** dari operator $L_{\rm sym}$ identik — *common emergence*, bukan *unification*. Penyatuan sejati (gravitasi kuantum, menguantumkan graf, uji fluktuasi $a_1$) adalah agenda R5, belum ditempuh.
- **Masalah pengukuran tidak terpecahkan.** Measure additivity diandaikan (ditutup Gleason), basis pointer sebagian dipilih, "mengapa satu hasil aktual" terbuka — beban seluruh fisika kuantum.
- **$\varepsilon_c$ bukan teorema tanpa-syarat**, dan secara struktural tak bisa dengan alat kami — penghalangnya masalah universalitas terbuka.

**Utang terbuka (R4k):** (1) turunkan basis pointer dari aturan-tumbuh sendiri (bukan dipilih $\sigma_z\otimes L$); (2) buktikan H1 eksplisit via Benjamini–Schramm agar Teorema A.1 hanya bergantung L3; (3) lema delokalisasi untuk H2; (4) asal-usul $\hbar$ dari kuantum aksi-informasi rejim Planck ([K5.1]).

---

## 9. Kesimpulan

Program R4 menuntaskan pilar ketiga Teori Idris — struktur kuantum — dari operator spektral yang sama yang melahirkan ruang dan gravitasi. Empat wajah kuantum (statistik Wigner–Dyson, dinamika uniter, kaidah Born, kelas universalitas) terbaca dari satu $L_{\rm sym}$, sebuah konsistensi internal yang menjadikan kebetulan tak mungkin. Dari sini kami menaikkan status dua temuan secara formal: identitas $\gamma=$Loschmidt berdiri sebagai **teorema tanpa-syarat** — capaian teorema penuh pertama program — dan skala $\varepsilon_c\sim N^{-1/2}$ sebagai **teorema bersyarat** dengan satu hipotesis universalitas yang dinamai eksplisit. Dalam semangat *falsifiabilitas di atas keindahan*, nilai terbesar dokumen ini bukan klaim bahwa kuantum "terpecahkan", melainkan **peta yang jujur**: apa yang lahir dari informasi (struktur, dinamika, Born epistemik, kelas simetri), apa yang berstatus teorema (satu penuh, satu bersyarat), dan di mana tepatnya — kemunculan-bersama berhenti, penyatuan sejati belum dimulai, dan masalah pengukuran tetap milik seluruh fisika.

---

## Reproduksibilitas dan sumber

- **[U2.5]**: $L_{\rm sym}$ padat, `numpy.linalg.eigh`; $\langle r\rangle$ jendela tengah $[0{,}1N,0{,}9N]$; objek `random_sphere`/`degree_bounded_sphere`/`icosphere`/`poisson_ball3` (`tifpy_generative` v10).
- **R4a**: $\psi(t)=Ve^{-it\Lambda}V^\dagger\psi_0$, $\psi_0=\delta_{v_0}$; balistik slope pada $0{,}05\,\mathrm{diam}<\sigma<0{,}4\,\mathrm{diam}$; Loschmidt $L_Q(t)=|\sum_k p_k e^{-it\lambda_k}|^2$.
- **R4b**: envariance via permutasi $U_S\otimes I$ vs $U_S\otimes U_E$; fine-graining rasional (`fractions.Fraction`); tipikalitas Monte Carlo; dekoherensi $\gamma(t)=\langle\phi_0|e^{2itL}|\phi_0\rangle$.
- **R4c**: $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$, `eigvalsh`; $P(s)$ unfolding polinomial derajat-12; validasi GOE/GUE sintetik $N{=}2500$.
- **Teorema A/B**: sapuan $N\in\{400,600,900,1300,1800,2500\}$×6 benih, bootstrap $n=5000$; cek matriks-langsung `scipy.linalg.expm`. Handoff: `handoff/gamma_loschmidt.json`, `handoff/r4c_H1H2.json`.

*Dokumen fase sumber: `PSI-SIG_Ranah_Kuantum.md`, `PSI-SIG_R4a_uniter.md`, `PSI-SIG_R4b_born.md`, `PSI-SIG_R4c_rmt.md`, `PSI-SIG_R4c_teorema_epsc.md`, `PSI-SIG_Teorema_R4.md`, `PSI-SIG_Fondasi_v0.1.md` §2.5 (CAEM). Referensi: W. H. Zurek, Phys. Rev. A **71**, 052105 (2005); A. M. Gleason, J. Math. Mech. **6**, 885 (1957); O. Bohigas et al., Phys. Rev. Lett. **52**, 1 (1984); Y. Atas et al., Phys. Rev. Lett. **110**, 084101 (2013); F. J. Dyson, J. Math. Phys. **3**, 1199 (1962); A. Pandey, M. L. Mehta, Commun. Math. Phys. **87**, 449 (1982); L. Erdős, H.-T. Yau, A Dynamical Approach to RMT (2017); I. Benjamini, O. Schramm, Electron. J. Probab. **6** (2001); G. 't Hooft, The Cellular Automaton Interpretation of QM (2016).*

