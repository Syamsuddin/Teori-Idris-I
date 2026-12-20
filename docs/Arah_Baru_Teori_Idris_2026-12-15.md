# Arah baru pengembangan Teori Idris I sesudah analisis graf

*15 Desember 2026. Usulan arah, bukan hasil uji. Tak satu pun ambang di bawah sudah dibekukan dan tak satu pun dokumen master diubah; pembekuan, pemberian hash, dan penjahitan adalah keputusan Pak Syams. Lanjutan dari `Telaah_Graf_Arah_Program_2026-12-10.md` dan `Telaah_ReverseEngineering_Unifisika_2026-12-13.md`; bahan grafnya `Analisis_Jalur_Teori_Idris_2026-12-15.md`.*

## Abstrak

Graf baru (2.869 simpul, 8.525 relasi) memperlihatkan satu tulang punggung yang benar-benar turun dari postulat, yaitu PSI III–V → Prop. 1 → kristal $K_4$ → jalan Grover, dan satu tubuh besar yang tidak menempel padanya: 68 dari 90 observabel bertumpu pada konstruksi yang dipasang, dan sektor CP, massa, dan generasi bertumpu pada $K_{\rm skew}$ yang tak dapat lahir dari graf. Telaah ini membaca silang tiga pasang gugus yang di graf hampir tidak bersambung, lalu memeriksa sumbernya. Hasilnya tiga pengamatan. (1) D13 dan konjektur fermion spin-1 dari Uji J1 memberi dua peran berbeda kepada simpul pita yang sama, dan pertanyaan J1 tentang titik pasangan sudah sebagian terjawab di dokumen D13 sendiri. (2) Graf roda-$C_3$ yang menanggung Koide adalah subdivisi $K_4$. (3) Jalan Grover kristal $K_4$ simetris balik-waktu (Lema 6 J1), sedangkan sektor $K_{\rm skew}$ menuntut pemecahan balik-waktu. Dari sini diusulkan lima arah, diurutkan menurut harga dan daya gugur. Usulan intinya: ujung rantai kerja 10 Desember ("→ Weyl → D13") diganti dengan buku besar simpul pita kristal $K_4$ dan keputusan identifikasi partikel.

## 1. Bahan dan cara

- **Graf:** `graph.json` hasil bangun ulang 15 Desember, beserta `analisis.json` (7a–7g).
- **Dibaca ulang utuh untuk telaah ini:** naskah analisis jalur, telaah 10 Des, telaah rekayasa balik 13 Des, naskah Uji J1 13 Des.
- **Dibaca sebagian (bagian yang dikutip):** `PSI-SIG_LIV_K4_Ramalan.md` §0–5, `PSI-SIG_Temuan_Frontier_v37.md` §2, `PSI-SIG_UMagnitudoFluksKun.md` L15, `Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md` L361 dan §9.1, baris A10 dan D13 neraca v38.
- **Cara:** untuk tiap arah, dicari dulu apa yang graf tunjukkan, lalu sumbernya dibuka sebelum menyimpulkan (larangan 1 tugas graf). Tak ada komputasi baru yang dijalankan: semua uji di bawah masih usulan, supaya ambangnya dapat dibekukan dulu (aturan 2).

Tanda sumber: **[graf]** terhitung dari graf, **[dokumen]** tersurat di sumber, **[penilaian]** tafsiran penelaah.

## 2. Tiga pengamatan dari pembacaan silang

### P1. Satu simpul pita, dua peran

- **[graf]** `neraca_d13` bersyarat pada `konj_h_liv_a_foton_simpul_spin1`, dan `konj_spin1_multilipat` bersyarat pada `objek_titik_lipat3_spin1`. Kedua konjektur menunjuk objek yang sama, tetapi tidak ada relasi di antara keduanya. Gugus dokumen D13 (14 simpul) dan gugus Uji J1 (21 simpul) hanya dihubungkan 2 relasi.
- **[dokumen]** D13 (2 Des): foton adalah eksitasi simpul spin-1 di Γ pada $E=-1$ (`LIV_K4_Ramalan` §1). Uji J1 (13 Des): sektor *fermion* kristal $K_4$ adalah titik lipat-3 di Γ pada $\cos\theta=-1/3$ (`UjiJ1` §3 butir 3). Karena $\cos\theta=\lambda/3$, keduanya simpul yang sama.
- **[dokumen]** Uji J1 bertanya apakah titik pasangan ada di H atau P. Dokumen D13 §2 sudah mencatat, untuk $H=A$: kerucut spin-1 di Γ **dan H**, serta **simpul Weyl di P** dengan suku ganjil-arah $\pm n_xn_yn_z/4$. Pola sudut itu sama dengan pola automaton Weyl D'Ariano (Lema 1′ telaah 13 Des).
- **[penilaian]** Catatan Uji J1 bahwa pola $S_2$ D13 "bukan birefringen" diukur pada kerucut $\lambda=3$ (P3b), sedangkan D13 dirumuskan pada simpul $\lambda=-1$. Keduanya kerucut berbeda. Ini perlu diluruskan sebelum D13 ditulis ulang.
- **Kebaruan, jujur:** struktur pita ini sudah dikenal di fisika zat padat (Tsuchiizu 2016, sudah ada di rujukan `Temuan_Frontier_v37`). Yang khas program hanyalah pembacaannya sebagai jalan kuantum PSI VI′.

### P2. Roda-$C_3$ adalah subdivisi $K_4$

- **[graf]** A13 (Koide), A15 (fase $2\pi/3$), rumus massa $Z_3$, dan dua konjektur CKM bersyarat pada `objek_tiga_lubang_z3`. Tidak ada relasi dari `objek_k4` ke objek itu, dan naskah analisis §4.3 mencatat jembatannya belum ditulis di sumber mana pun yang dibaca.
- **[dokumen]** Roda-$C_3$ didefinisikan sebagai cincin-30 + hub pusat + 3 jari-jari simetris, $b_1=3$ (`UMagnitudoFluksKun` L15).
- **Pengamatan (fakta graf elementer, bersyarat pada deskripsi itu).** $K_4$ adalah graf roda $W_3$: satu hub, cincin-3, tiga jari-jari. Membagi tiap sisi cincinnya menjadi 10 sisi memberi persis cincin-30 + hub + 3 jari. Jadi roda-$C_3$ homeomorfik dengan $K_4$, dan $b_1=3$ keduanya sama ($6-4+1=3$). Rotasi $C_3$ roda adalah subgrup $Z_3\subset S_4=\mathrm{Aut}(K_4)$ yang menetapkan hub.
- **[penilaian]** Jembatan bibit → tiga-lubang mungkin jauh lebih pendek daripada yang tampak. Harganya: memilih hub memecah $S_4$ menjadi $S_3$, padahal $K_4$ transitif-simpul. Apa yang memilih hub belum ada jawabannya. Deskripsi "3 jari simetris" belum dicek ke kode pembangunnya.

### P3. Jalan Grover simetris balik-waktu; sektor $K_{\rm skew}$ menuntut sebaliknya

- **[graf]** Antara 21 simpul Uji J1 dan `objek_k_skew` beserta tetangganya tidak ada satu pun relasi non-dokumen. $K_{\rm skew}$ tetap simpul paling sentral (betweenness 0,223); 16 klaim bergantung langsung padanya dan 32 klaim hidup ikut runtuh bila ia gugur.
- **[dokumen]** Lema 6 J1: koin Grover riil dan $U(-\mathbf q)=\overline{U(\mathbf q)}$. Sebaliknya, "tiga massa lepton nondegenerat ⟺ pemecahan-T" dan A16/Teorema A ($J=0\iff g=0$ pada $H=L_{\rm sym}+igK_{\rm skew}$).
- **[penilaian]** Usulan 10 Des bertanya apakah kiralitas kristal $K_4$ dapat menggantikan $K_{\rm skew}$. Lema 6 memberi jawaban sebagian sebelum uji apa pun: kristal memberi kewenangan tangan (paritas), tetapi dengan koin Grover ia tidak memberi pemecahan balik-waktu. Klaim yang hanya butuh kiralitas mungkin dapat dipindahkan; klaim yang butuh pemecahan-T tidak. Ini inferensi, belum diuji, dan berlaku untuk koin Grover saja.

## 3. Arah yang diusulkan

| # | arah | yang graf tunjukkan | harga | daya gugur |
|---|---|---|---|---|
| 1 | Buku besar simpul pita kristal $K_4$ dan keputusan identifikasi partikel | P1; satu-satunya keluarga jalur dari postulat tanpa mata rantai INFERRED (§4.4 naskah analisis) | murah (matriks Bloch) | tinggi |
| 2 | Jembatan $K_4$ → tiga-lubang; konstruksi lain dinyatakan masukan | P2; 68 dari 90 observabel tanpa jalur dari postulat | murah (analitik) | sedang |
| 3 | Trilema orientasi dirumuskan sebagai pertanyaan koin | P3; $K_{\rm skew}$ menanggung 32 klaim hidup, utangnya tanpa uji | sedang | tinggi |
| 4 | PSI V sebagai prinsip girth maksimum | PSI V menanggung 46 klaim hidup; `utang_turunkan_psi_v` tanpa uji | murah (analitik) | tinggi |
| 5 | Serangan terhadap teorema hijau, mulai dari A10 | A10, A11, A18, A23 tanpa uji bertetangga; A10, A18, A23 disanggah dokumen Lapis 2 | murah | sedang |

### Arah 1. Buku besar simpul pita dan identifikasi partikel

Rantai 10 Des berujung "→ Weyl → D13", dan gerbang G3 menunjukkan dua mata rantai terakhirnya relasi `bertentangan`. Ujung itu diusulkan diganti:

kristal $K_4$ → jalan Grover → simpul pita {Γ, H, P, −P} → identifikasi partikel → ramalan

Tiga pekerjaan, dua di antaranya uji:

1. **Buku besar muatan Chern** untuk semua simpul pita jalan Grover, dihitung langsung pada vektor eigen $U$. Ini sekaligus menutup anggapan peta Szegedy yang di Uji J1 §4 belum diperiksa. *Ramalan yang dibekukan dulu:* jumlah muatan tiap pita nol; lokasi simpul sama dengan dokumen D13 §2. *Gugur bila* jumlahnya tidak nol sesudah gerbang kalibrasi (Weyl 1; spin-1 2 dan 0) lolos, atau ada simpul di luar daftar.
2. **U-Weyl-BCC dipindahkan dari Γ ke P.** Uji J1 menutup reduksi di energi rendah (Γ, $\theta=0$). Pertanyaan yang tersisa: apakah jalan Grover di sekitar P tereduksi ke dispersi automaton Weyl. *Ramalan:* suku orde berikut berpola $n_xn_yn_z$ dengan $R^2>0{,}99$ dan muatan Chern $\pm1$. *Gugur bila* polanya lain atau muatannya bukan $\pm1$. Label wajib: **tidak buta sebagian**, karena angka untuk $H=A$ sudah terlihat di dokumen D13.
3. **Keputusan identifikasi** (bukan komputasi). Kini ada tiga calon pembawa: kerucut $\lambda=3$ di Γ (Chern 0, isotrop, $v=1/\sqrt6$), simpul spin-1 di Γ dan H, dan simpul Weyl di P. D13 dan konjektur J1 tidak dapat sama-sama memegang simpul spin-1 Γ. Diusulkan satu tabel identifikasi dengan titik gugur per baris. Satu jalur gugur untuk "foton = simpul spin-1" sudah tercatat dan tidak menunggu $\ell$: pita datar helisitas-0 yang merosot dengan foton di $q=0$ (`Temuan_Frontier_v37` §2 butir 3).

Usulan J2 telaah 13 Des (C10 dibaca sebagai eksponen dinamis $z$, arah $d_s$ di UV) tetap berlaku dan dapat berjalan bersamaan.

### Arah 2. Jembatan $K_4$ → tiga-lubang

1. **Uji invarian subdivisi.** Hitung ulang holonomi $2\pi/3$ dan struktur circulant yang memberi $Q=2/3$ pada $K_4$ sendiri (cincin-3), lalu pada cincin-6 dan cincin-30. *Ramalan:* bagian topologis (A13, A15) tidak bergantung panjang cincin. *Gugur bila* bergantung; maka roda-$C_3$ tetap konstruksi terpasang.
2. **Bila bertahan**, A13 dan A15 mendapat jalur dari Prop. 1, dengan satu utang baru yang harus ditulis terang: apa yang memilih hub.
3. **Yang tidak ikut terangkat.** Offset $\delta$ tetap parameter kontinu yang terikat kuat $K_{\rm skew}$ (Daftar Utang k21, U-Magnitudo-Fluks-Kun), jadi massa lepton sendiri belum diturunkan. Untuk torus-4 Kuhn dan gugus gauge tidak ditemukan calon jembatan; diusulkan keduanya dinyatakan masukan di register (usulan 5 naskah analisis).

### Arah 3. Trilema orientasi sebagai pertanyaan koin

1. **Pilah dulu.** Ke-16 klaim yang bergantung langsung pada $K_{\rm skew}$ dibagi dua: yang hanya butuh kiralitas (calon: A21 khiral netto) dan yang butuh pemecahan-T (A16, A12, C3, D11, teorema tiga massa). Pemilahan ini kerja baca, bukan uji.
2. **Pertanyaan uji.** Adakah koin yang sah menurut PSI VI′ ("tanpa parameter") dan tidak riil? Uji J1 §3 butir 3(c) sudah membuka pertanyaan koin lain; di sini ia diberi taruhan. *Cabang A:* syarat tanpa-parameter memaksa koin riil. Maka pemecahan-T tidak dapat lahir di dalam teori, dan sektor CP, panah waktu, dan massa resmi berstatus masukan kategori-B. *Cabang B:* ada koin kompleks tanpa parameter. Maka ia harus lolos dari obstruksi-ekuivarians, karena koin semacam itu menuntut urutan siklik sisi di tiap simpul. Kedua cabang menutup utang yang kini tanpa uji.
3. **Titik gugur** belum dapat dirumuskan sebelum "koin PSI-sah" didefinisikan. Mendefinisikannya adalah langkah pertama, dan itu keputusan postulat, bukan komputasi.

### Arah 4. PSI V sebagai prinsip girth maksimum

Sudah diusulkan sebagai J3 pada 13 Des (Lema 2: penutup abelian maksimal bergirth terbesar di antara penutup abelian). Graf menaikkan prioritasnya: PSI V menanggung 46 klaim hidup dan utangnya tidak punya uji. *Titik gugur yang sudah dirumuskan:* bila ada penutup nilpoten langkah-2 dari $K_4$ bergirth lebih dari 10, prinsip girth memilih dimensi 9 dan usulan ini gugur. Tugas analitik murah; cocok untuk protokol lema-dulu.

### Arah 5. Serangan terhadap teorema hijau

Telaah 10 Des mencatat klaster hijau belum pernah diserang. Graf menunjuk sasaran pertamanya. A10 mengklaim $\Delta X\Delta P\to\hbar/2$ dan "Robertson dijenuhi" (neraca v38). `Kajian_Teori_Idris_Derivasi_dan_Perbaikan` L361 menyatakan batas bawahnya benar tetapi kejenuhan menuntut syarat keadaan, dan memberi contoh $K_4$ dengan hasil kali 0,7666 pada zero mode (§9.1). *Usulan:* tulis syarat keadaan itu ke dalam pernyataan A10, lalu bekukan uji pada keluarga keadaan yang tidak dipilih penulis klaim. Urutan berikutnya A18 dan A23, yang disanggah dokumen yang sama.

## 4. Prasyarat dan yang tidak disarankan

- **Prasyarat, bukan arah.** Usulan 1 dan 3 naskah analisis §6: turunkan status C1, C2, C4, D8 yang masih bergantung pada $\mathbb D$, dan selaraskan makalah v82 dengan neraca v38 (64 relasi `bertentangan`). Tanpa itu, arah baru dibangun di atas teks yang saling bertentangan.
- **Tidak disarankan dibuka lagi.** CDT dan $L=20$, seleksi 4D lewat aksi, arc spektrum massa di luar Arah 2, dan tujuh utang kosmologi. Tiga dari lima komunitas terpadat di graf adalah jalur yang sudah gugur atau dicabut; kepadatan di sana mencatat banyaknya kerja, bukan kekuatan klaim.
- **Antrean, prioritas rendah.** Kandidat 7g no. 4 (gas-cacat × fraksi cacat-Λ) dan no. 7 (D10 × utang-akar), serta triase 223 konjektur berderajat 1: tiap konjektur yatim diberi uji, disambung ke sebuah jalur, atau diarsipkan dengan penanda.

## 5. Urutan yang diusulkan

1. Prasyarat (status zombie $\mathbb D$; keputusan soal makalah v82).
2. Arah 1 butir 1–2 dan Arah 4, karena murah dan titik gugurnya sudah dapat dibekukan.
3. Arah 2 butir 1.
4. Arah 1 butir 3 dan Arah 3, karena keduanya keputusan tingkat postulat yang lebih baik diambil sesudah hasil butir 2–3 ada.
5. Arah 5 dapat berjalan kapan saja.

## 6. Batas telaah

- Graf adalah peta, bukan bukti. Ketiadaan relasi di graf (P1, P3) hanya berarti tidak ada dokumen yang menuliskannya; sumbernya sudah dibuka untuk ketiga pengamatan, tetapi hanya pada bagian yang dikutip.
- P2 bersandar pada satu kalimat deskripsi roda-$C_3$; kode pembangunnya tidak dibaca.
- P3 dan Arah 3 adalah inferensi penelaah dari Lema 6. Simetri balik-waktu spektrum jalan satu-partikel belum tentu menutup semua jalan ke pelanggaran CP.
- Tak ada komputasi baru. Ramalan di Arah 1 dan 2 belum dibekukan; angka $H=A$ di dokumen D13 sudah terlihat, sehingga uji di P wajib berlabel tidak buta sebagian.
- Makalah Tsuchiizu 2016 tidak dibaca penelaah; dirujuk lewat `Temuan_Frontier_v37`.
- Keterbatasan graf sendiri (Lapis 2 berhenti di v37, 531 relasi INFERRED belum diperiksa satu per satu) berlaku juga di sini.

## 7. Rujukan yang dipakai

- `claude/Analisis_Jalur_Teori_Idris_2026-12-15.md`; `graph.json`, `analisis.json` (Graphify 0.9.129, NetworkX 3.4)
- `claude/Telaah_Graf_Arah_Program_2026-12-10.md`
- `claude/Telaah_ReverseEngineering_Unifisika_2026-12-13.md`
- `claude/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md`
- `claude/PSI-SIG_Daftar_Falsifikasi_v38.md` (baris A10, D13)
- `claude/PSI-SIG_Daftar_Utang_ToE_k21.md` (U-Magnitudo-Fluks-Kun, U11 adendum)
- `PSI-SIG_LIV_K4_Ramalan.md` §0–5 (repo v37)
- `PSI-SIG_Temuan_Frontier_v37.md` §2 dan daftar rujukan
- `PSI-SIG_UMagnitudoFluksKun.md` L15 (repo v37)
- `Kajian_Teori_Idris_Derivasi_dan_Perbaikan.md` L361, §9.1 (repo v37)
