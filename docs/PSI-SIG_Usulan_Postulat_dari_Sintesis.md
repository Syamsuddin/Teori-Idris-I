> **Penanda: postulat revisi makalah** · dikunci 2026-10-28T01:30:59Z · isi di bawah identik byte-per-byte dengan versi terkunci (sha256 `45b135bd03235e90`); catatan kunci: `kunci_postulat_revisi_makalah.json`. Perubahan isi berikutnya wajib sebagai versi baru dengan penanda baru. Status: usulan, belum dijahit ke dokumen master.

<!-- awal isi terkunci -->
# Usulan kontribusi makalah Sintesis ke postulat Teori Idris

*Lanjutan dari [PSI-SIG_Penilaian_MakalahSintesis.md]({{artifact:2322b8a3-e5e2-4e47-a377-ff604105f871}}). Dokumen ini berisi usulan, bukan perubahan: tak satu pun dokumen-master diubah. Penamaan: **P1–P4** adalah empat pilar master (§2 makalah master); **S1–S7** adalah tujuh postulat makalah Sintesis; "premis-CLIF" adalah premis aljabar CLIF-c, bukan P1 master.*

## 0. Ringkasan

Hasil uji memilah S1–S7 ke dalam empat jenis sumbangan:

1. **Mengubah pilar.** S1 mengusulkan P1 diperkaya menjadi P1′.
2. **Memaksa satu postulat baru.** Bagian panah-waktu S6, bersama obstruksi ekuivarians master dan satu lema Curie, menuntut P5 (asimetri awal). Analisis yang sama mengoreksi bunyi klaim master bahwa panah waktu "diturunkan, bukan diasumsikan".
3. **Memperluas atau merealisasi pilar tanpa mengubahnya.** S4 memperluas P3 dengan invarian gauge, S5 merealisasi P4, dan jam $\tau$ dari S6 menjadi kandidat untuk P2.
4. **Turun atau keluar.** S2 dan S3 turun menjadi definisi dan teorema; sebagian S6 dan S7 keluar.

Tak satu pun menyentuh utang $d{=}4$, signature, $G$, atau $\mathbb{D}$.

## 1. Peta S1–S7 terhadap pilar master

| postulat Sintesis | isi ringkas | arah usulan | jenis | dasar dari uji |
|---|---|---|---|---|
| S1 Substrat | graf dengan $\Psi_v$, $J_v$, $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$ | P1 menjadi P1′ | ubah pilar | Teorema 4 tegak; regulasi lolos uji berisiko |
| S2 Vakum | $\lvert0_v\rangle$ ditentukan $J_v$; ruang vakum = domain Siegel | bagian definisi P1′ | definisi | — |
| S3 Materi emergen | cacah partikel = fungsi sudut pelintiran; energi Dirichlet | teorema penopang PSI | turun ke teorema | Teorema 4 (mpmath: margin 0 di $n{=}1$); Dirichlet hanya sah pada medan lemah |
| S4 Kovariansi | hanya kelas holonomi yang fisis | P3 diperluas dengan invarian gauge | perluasan | Kendala Kovariansi $3{,}4\times10^{-15}$; KP1 |
| S5 Dinamika | sigma-model Hamiltonian, reversibel | realisasi P4 | realisasi | T6: kembali hingga $10^{-13}$–$10^{-12}$ |
| S6 Waktu | jam $\tau$; panah dari pertumbuhan; entropi tak turun | $\tau$ jadi kandidat jam P2; panah ke P5 dan koreksi bunyi; entropi keluar | dipecah | T6; T3 (turun pada 12–13 dari 23 interval) |
| S7 Skala | $\langle N\rangle_{\rm sisi}\gtrsim1$; lahir saat kelengkungan $>1$; $c$ universal | $N^*{=}1$ sebagai definisi; aturan lahir sebagai kandidat hukum-tumbuh; $c$ sifat generik | dipecah | T5c; T2; T4 |

## 2. Usulan 1 — P1 menjadi P1′

**Rumusan usulan.** *P1′ — Primitif relasional berstruktur.* Distingsi (simpul) membawa vakum lokal $J_v$; relasi (sisi) membawa transport simplektik $U_{vw}\in\mathrm{Sp}(2n,\mathbb{R})$. Materi adalah defek relasi $C_{vw}=J_wU_{vw}-U_{vw}J_v$, bukan sifat simpul.

**Yang dibeli.**
- Kamus yang menjaga semangat P1: materi hidup di sisi sebagai jarak antar-vakum (Teorema 4, tegak). Ini sejalan dengan "tidak ada benda; yang ada hanya pola keterhubungan".
- Tempat bagi data orientasi yang dibutuhkan untuk keluar dari trilema ekuivarians tanpa melabrak P3 (§3).

**Harga.**
- P1 menyatakan "unit informasi (bit) direalisasikan sebagai sisi". P1′ mengganti satu bit per sisi dengan satu elemen $\mathrm{Sp}(2n,\mathbb{R})$ per sisi dan satu titik domain Siegel per simpul, sehingga informasi per simpul menjadi kontinu. Ini bertabrakan dengan premis kapasitas-berhingga KAP-a (dibekukan, belum dieksekusi). Rute damai yang belum diuji: $J_v$ bernilai diskret, dengan harga dinamika sigma-model kontinu tak lagi berlaku apa adanya.
- **Dilema.** $J_v$ adalah data independen (ontologi baru; asimetri menjadi data awal), *atau* $J_v$ diturunkan dari graf (P1 utuh, tetapi tidak menolong: medan yang merupakan fungsi ekuivarian dari graf simetrik ikut simetrik, menurut lema §3). S1 memilih tanduk pertama secara eksplisit.
- Banyaknya moda $n$ dan ruang target dipilih, bukan diturunkan.

## 3. Usulan 2 — P5: asimetri awal, dan koreksi bunyi klaim panah waktu

Tiga hasil yang saling independen menunjuk ke kesimpulan yang sama:

1. **Obstruksi ekuivarians (master).** Ruang skew-invarian di bawah $\mathrm{Aut}(K_6)$ berdimensi nol eksak, dan pertumbuhan satu-simpul ekuivarian pada $K_N$ memberi $K_{N+1}$ selamanya.
2. **T6 (dossier §2.6).** Dinamika Sintesis kembali ke keadaan awal hingga $10^{-13}$–$10^{-12}$ bila pertumbuhan dicerminkan: panahnya adalah asimetri protokol.
3. **Lema berikut.**

**Lema (prinsip Curie, versi graf).** Misalkan hukum $\Phi$ (aliran dinamika beserta aturan kelahiran) deterministik dan ekuivarian, $\Phi(g\cdot s)=g\cdot\Phi(s)$, dan keadaan awal $s_0$ (graf beserta medan) invarian terhadap grup $G$. Maka setiap keadaan berikutnya invarian terhadap $G$.

*Bukti.* Untuk $g\in G$ berlaku $g\cdot\Phi(s_0)=\Phi(g\cdot s_0)=\Phi(s_0)$; lanjutkan dengan induksi pada langkah, dan untuk aliran kontinu gunakan ketunggalan solusi. Untuk kelahiran, himpunan simpul yang disambung simpul baru harus invarian terhadap $G$, jadi berupa gabungan orbit. ∎

**Akibat 1: era-0 Sintesis tak pernah ditinggalkan.** Era-0 makalah ($J$ seragam, $C_{vw}=0$, graf tidak tumbuh) pada benih $K_6$ invarian terhadap $S_6$, sehingga ia titik tetap setiap hukum deterministik ekuivarian. Dalam skrip, era-0 ditinggalkan lewat injeksi acak. P4 master hanya mengizinkan keacakan epistemik ("ketidaktahuan pengamat intrinsik, bukan ontik"); menurut lema, keacakan epistemik berarti keadaan sebenarnya sudah tak simetrik sejak awal. Jadi keluar dari keadaan simetrik menuntut salah satu dari tiga hal: (a) asimetri awal yang ontik; (b) hukum yang tidak ekuivarian, yang membuat label menjadi fisis dan berlawanan dengan P3; (c) keacakan ontik, yang berlawanan dengan P4.

**Akibat 2: posisi master saat ini.** Mesin produksi (`spectral_grow`) berada di tanduk (b), melalui tie-break non-ekuivarian yang diwajibkan obstruksi. Konstruksi kovarian KOV-a sudah berada di tanduk (a): asimetrinya tersimpan di data-quench $x_r$. Tetapi data itu koordinat kotak $\mathbb{R}^s$ yang dipasang, cacat yang sama dengan EMG1. P1′ menawarkan rumah lain bagi asimetri: data internal medan, bukan koordinat ruang-waktu.

**Akibat 3: koreksi bunyi klaim master.** Makalah master menyatakan bahwa hukum-kedua untuk kun ($E(\tau)$ monoton-naik) membuat "panah-waktu diturunkan, bukan diasumsikan". Yang diturunkan sesungguhnya adalah keselarasan tiga panah (termodinamik, kosmik, GOE→GUE) dengan arah proses generatif. Arah proses itu sendiri sudah terkandung dalam P3 ("proses generatif") dan tidak diturunkan. Usulan bunyi: "panah-panah diturunkan *dari arah proses generatif*, yang dipostulatkan dalam P3".

**Rumusan usulan.** *P5 — Asimetri awal.* Keadaan awal (graf beserta medannya) tidak invarian terhadap automorfisme benih. Hukum generatif bersifat deterministik, ekuivarian, dan simetrik-waktu; arah waktu adalah arah proses generatif dari keadaan awal itu.

**Asimetri tanpa materi (bila P1′ diadopsi).** Ambil $J_v=J_0$ seragam dan $U_{vw}\in U(n)=\mathrm{Stab}(J_0)$. Setiap defek sisi bernilai nol dan setiap holonomi loop berada di $U(n)$, sehingga $\langle N\rangle=0$ pada setiap sisi dan setiap loop (karakterisasi $\langle N\rangle=0\Leftrightarrow W\in U(n)$; kontrol K2 KP1: $\leq6{,}8\times10^{-32}$). Namun fluks holonomi itu ganjil terhadap orientasi. Untuk $n=1$, tanda $\det[v,Av]$ adalah invarian konjugasi di $\mathrm{SL}(2,\mathbb{R})$, sehingga $R(\theta)$ dan $R(-\theta)$ tidak konjugat bila $\sin\theta\neq0$. Pola fluks generik memecah $\mathrm{Aut}(K_6)$ sampai trivial dan memulihkan ruang-arah penuh ($15$ dari $15$, seperti medan $J_v$ generik). Era-0 dapat dirumuskan ulang sebagai keadaan tanpa materi dan tanpa waktu yang mengalir, tetapi dengan orientasi.

Ini menyambung dengan aset master: $iK_{\rm skew}$ adalah matriks ketetanggaan Hermitian (bentuk magnetik). Pembacaan usulan: $K_{\rm skew}$ adalah sektor fluks $U(1)$ dari transport P1′. Dua batas sudah diketahui: operator magnetik tetap positif-definit, jadi orientasi ini bukan signature Lorentzian; dan hanya bagian non-gradien $K_{\rm skew}$ yang invarian-gauge.

**Yang dapat menggugurkan usulan ini.**
- *Pembacaan fluks.* Operator R4c master berbentuk aditif, $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$. Dekomposisikan $K_{\rm skew}=K_{\rm grad}+K_{\rm cyc}$ (Hodge pada ruang sisi). Bila $K_{\rm grad}$ saja sudah memicu GOE→GUE ($\langle r\rangle\to0{,}60$), efek R4c bersandar pada komponen yang dalam P1′ adalah gauge murni, dan salah satu harus mengalah: identifikasi $K_{\rm skew}$ sebagai fluks, atau tafsir R4c sebagai panah fisis. Pada bentuk fasa murni (magnetik), bagian gradien terbukti tak berefek; pada bentuk aditif hal itu tidak terjamin, dan justru itulah ujinya.
- *Kandungan termodinamik arah pertumbuhan.* Bila pertumbuhan menyumbang panah termodinamik (mekanisme Layzer–Frautschi: ruang keadaan mengembang lebih cepat daripada relaksasi), selisih entropi-setimbang dan entropi-aktual (tak dinormalisasi) harus melebar ketika laju lahir melampaui laju relaksasi. Bila selisih itu tak bergantung laju lahir, arah pertumbuhan tak menambah apa pun di luar kondisi awal.

**Status.** P5 bukan prediksi empiris. Ia pembagian-kerja eksplisit antara hukum dan kondisi awal, analog Past Hypothesis. Utang "turunkan panah waktu dari hukum" berubah menjadi "nyatakan asimetri awal"; lema menjamin bahwa setiap upaya menurunkan orientasi dari hukum ekuivarian deterministik pada keadaan simetrik akan gagal.

## 4. Usulan 3 — P3 diperluas: invarian urutan-tumbuh dan invarian gauge

**Rumusan usulan (bersyarat P1′).** Observabel fisis invarian terhadap (i) urutan-tumbuh dan (ii) gauge lokal $\mathrm{Sp}(2n,\mathbb{R})$; hanya kelas holonomi yang fisis.

- **Dasar.** Kendala Kovariansi tereproduksi (transport gauge-murni memberi $3{,}4\times10^{-15}$). KP1 menunjukkan bahwa plaket-plaket bebas-partikel dapat membentuk loop luar berpartikel bila transport penghubungnya tak-uniter; observabel invarian-gauge karena itu harus berbasis loop, bukan jumlah per sisi.
- **Mekanisme yang mungkin untuk (i).** Dalam Sintesis, urutan lahir ditentukan oleh waktu lintas-ambang, dan gangguan merambat dengan laju berhingga (tepi-depan universal, T4). Dua kelahiran yang saling berada di luar kerucut seharusnya hampir komut, sehingga kovariansi urutan dapat diwarisi dari kausalitas dinamika.
- **Uji (dapat gagal).** Tukar urutan dua kelahiran yang hampir serentak pada jarak graf $r$, lalu ukur frac-topo (metrik RE1/KOV). Prediksi: frac-topo menuju nol untuk $r$ di luar kerucut, seperti KOV ($0{,}0000$) dan tidak seperti kun ($0{,}40$–$0{,}46$). Gagal bila muncul kaskade $O(1)$ yang tak bergantung $r$.

## 5. Penopang tanpa mengubah pilar

- **PSI ("informasi primer, materi turunan").** Teorema 4 memberi slogan itu bentuk kuantitatif: untuk satu moda $\langle N\rangle=\sinh^2(d/2)$ dengan $d$ jarak Siegel antar-vakum, dan batas Jensen untuk $n$ moda, terhubung ke fidelitas dan kompleksitas sirkuit. Status: tegak; bahan-bahannya fakta keadaan Gaussian yang dikenal; kebaruan belum diperiksa. Sebagai identitas ia tak dapat difalsifikasi; nilainya sebagai jembatan definisi.
- **P4.** S5 memberi hukum konkret yang deterministik dan invarian-balik-waktu (T6). Tendangan dan injeksi acak dalam skrip hanya sah sebagai keacakan epistemik, dan menurut lema §3 itu memaksa P5.
- **P2.** $\tau$ (panjang lintasan) invarian-reparametrisasi, jadi kandidat jam intrinsik. Kerucut rambat muncul dari dinamika di atas graf, bukan dipasang di koordinat seperti pada AK4. Syaratnya: jadwal kelahiran eksternal, tendangan latar, dan gesekan $\gamma$ harus hilang. Kerucut itu mewarisi geometri graf, sehingga pada graf small-world ia trivial dan tidak menyelesaikan lokalitas.

## 6. Usulan 4 (spekulatif) — Prinsip Seleksi dan utang aljabar

CLIF mengubah utang $d{=}4$ dan signature menjadi satu pertanyaan: mengapa $M_2(\mathbb{C})$. Prinsip Seleksi Sintesis (tepat satu $J$ di bawah komposabilitas tensor) memberi bagian "$\mathbb{C}$" sebuah jangkar eksperimen, karena mekanika kuantum real telah dibantah eksperimen jaringan di bawah postulat hasil-kali tensor (rujukan [21] dan [22] makalah). Bila digabung dengan bunyi P1 sendiri ("unit informasi adalah bit"), sebuah bit kompleks adalah qubit, dan aljabar observabelnya $M_2(\mathbb{C})$, yaitu premis-CLIF.

Langkah yang masih terbuka: (i) Prinsip Seleksi berstatus konjektur bersyarat; (ii) identifikasi "sistem-elementer = satu relasi" baru dan tidak ada di kedua dokumen, meskipun sejalan dengan resolusi R1 yang dibekukan di KAP (simpul bukan sistem-elementer); (iii) premis realisasi subaljabar-genap CLIF tak tersentuh; (iv) KAP belum dieksekusi. Ini rantai Level 3, layak dibekukan sebagai uji KAP lanjutan, bukan diklaim.

## 7. Yang tidak boleh naik ke tingkat postulat, dan yang tak tersentuh

**Keluar:** "entropi spektral tak pernah turun" (S6; gugur pada keluaran skrip sendiri), Prediksi 5 sebagai prediksi (tautologis), Ambang Idrisy sebagai hukum ambang dinamik (S7; krosover landai yang bergantung-graf, sedangkan $N^*=1$ boleh tetap sebagai definisi), acuan $c=1$, dan angka Tabel 4.

**Tak tersentuh:**
- **Utang $d{=}4$.** Graf diberikan, bukan diturunkan. Pertumbuhan endogen memberi $d_s\approx2{,}04$–$2{,}09$ pada skala kecil (dari operasi belah-sisi, dengan seleksi apa pun) dan $\approx1{,}1$ pada skala besar (benih 1). Bila data vakum dipakai sebagai data-quench penempelan (analog KOV), geometri warisannya adalah domain Siegel berdimensi $n(n+1)=2,6,12,\ldots$, yang melompati $4$ dan berlengkung tak-positif.
- **Signature.** Orientasi dari fluks bukan tanda-metrik, karena operator magnetik positif-definit.
- **$G$** (makalah mengakui tak memuat gravitasi) dan **$\mathbb{D}$** (tak dipakai).

## 8. Gerbang sebelum mengadopsi P1′ (Opsi A)

| gerbang | pertanyaan | protokol | lolos | gagal |
|---|---|---|---|---|
| G1 (P2, P4, P5) | dapatkah sektor-$J$ tumbuh dan meregulasi tanpa waktu luar dan tanpa keacakan ontik? | keadaan awal tetap, tak simetrik, berenergi tinggi; dinamika Hamiltonian akurat (DOP853); kelahiran hanya lewat ambang kelengkungan; tanpa tendangan dan jadwal; kontrol: seleksi acak pada laju dan operasi sama; energi awal dikalibrasi agar kontrol acak tak teregulasi ($P\geq0{,}5$) | kontras regulasi T2 bertahan ($P(\langle N\rangle_{\rm sisi}>1)\approx0$ melawan $\geq0{,}5$), derajat terbatas | tak tumbuh berarti, atau kontras hilang tanpa penggerak acak: regulator butuh keacakan ontik, jadi Opsi B. Bila tak ada energi yang memenuhi kalibrasi: tak terputuskan |
| G2 (P3) | apakah pertumbuhan sektor-$J$ kovarian urutan? | tukar dua kelahiran hampir serentak pada jarak graf $r$; frac-topo terhadap $r$ | turun ke $\approx0$ di luar kerucut | kaskade $O(1)$ tak bergantung $r$ |
| G3 (P5) | dapatkah $K_{\rm skew}$ dibaca sebagai fluks $U(1)$? | Hodge $K_{\rm skew}=K_{\rm grad}+K_{\rm cyc}$; $\langle r\rangle$ untuk $L_{\rm sym}+i\varepsilon K_{\rm grad}$ dan $L_{\rm sym}+i\varepsilon K_{\rm cyc}$ | GUE hanya dari $K_{\rm cyc}$ | $K_{\rm grad}$ saja memberi GUE: identifikasi atau tafsir R4c harus mengalah |

Semua ambang dibekukan sebelum dijalankan. G1 dan G2 memakai skrip yang sudah ada (`planck.py`, `t5b.py`, metrik frac-topo RE1/KOV); G3 membutuhkan $K_{\rm skew}$ dan graf kun dari mesin master.
