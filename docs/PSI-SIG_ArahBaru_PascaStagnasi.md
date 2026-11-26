# Arah baru pasca-stagnasi: tiga rute yang tidak memasang jawabannya

*Dosir arah, bukan hasil. Ditulis 2 November 2026 setelah audit neraca ([audit_neraca.png](/Users/syams/.claude-science/orgs/6869d828-7896-43ee-ba2e-9950959566d3/artifacts/proj_c66f2a8030fc/94029a21-3ecb-4a41-acb7-d037f71134ba/v72442c4d_audit_neraca.png)) menunjukkan 26 entri lolos semuanya tercatat sebelum pra-registrasi pertama, dan setiap rute "mengapa 4" yang tampak berhasil ternyata memasang dimensi di aksi, koefisien, atau embedding-nya. Satu-satunya hal baru yang dihitung di sini adalah §2 (eksak, data [perpotongan_Zd.json](/Users/syams/.claude-science/orgs/6869d828-7896-43ee-ba2e-9950959566d3/artifacts/proj_c66f2a8030fc/f3bc30f6-752c-4016-b68c-ae2e0cb1ef71/v6a702c0b_perpotongan_Zd.json)). Tak satu pun dokumen-master diubah.*

## 1. Syarat yang harus dipenuhi arah baru

Dari KRITERIA-TERMINAL yang kita bekukan sebelum serangan aksi, dan dari pola kegagalan 19 Juli–2 November:

1. **Tak ada angka 4** di aturan, aksi, koefisien, maupun embedding. Pembanding wajib memuat dimensi 2, 3, 5, 6.
2. **Pernyataan gagal ditulis sebelum data**, dan kegagalannya menutup kelas-hipotesis, bukan satu konstruksi.
3. **Jalur ke 3+1 Lorentzian dinyatakan** (kendala K7): kemenangan 4-isotropik Euclidean adalah kemenangan-semu.
4. **Berhenti**: arah ini punya tanggal selesai dan hasil negatifnya tetap layak terbit.

## 2. Rute 1 — dimensi marginal perpotongan: angka 4 yang tidak dipasang

![Perpotongan dua jalan acak marginal tepat di d=4]({{artifact:art_52ae2b03-f11c-42a4-b56b-c9a4ba0f3d9a}})

**Fakta (teorema, bukan konjektur).** Pada $\mathbb{Z}^d$, jumlah terduga perpotongan dua jalan acak independen $I(T)=\int_0^T\int_0^T p_{s+t}(0)\ ds\ dt$ tumbuh seperti $T^{(4-d)/2}$ untuk $d<4$, seperti $\ln T$ tepat di $d=4$, dan jenuh untuk $d>4$ (Erdős–Taylor 1960; Lawler). Perhitungan eksak di figur: eksponen lokal $1{,}50/1{,}00/0{,}50/0{,}08/0{,}00$ untuk $d=1..5$. Akarnya: jejak jalan acak berdimensi 2, dan dua himpunan berdimensi 2 generik berpotongan hanya bila $2+2\geq d$. Cabang matematika yang sama membuat $d=4$ dimensi-kritis-atas teori $\varphi^4$ (trivialitas $d=4$, Aizenman–Duminil-Copin 2021) dan merupakan logika yang sama dengan argumen gas-dawai Brandenberger–Vafa (worldsheet 2D).

**Mengapa ini cocok dengan PSI secara struktural.** Informasi dalam PSI bersifat relasional: ia ada di antara dua pihak. Besaran relasional paling sederhana pada graf adalah korelasi dua proses difusif, dan korelasi itu memerlukan pertemuan. Marginalitas pertemuan tepat di 4 berarti: 4 adalah dimensi terbesar tempat dua pembawa informasi masih bertemu (tak-hingga kali, tetapi hanya logaritmik). Ini bukan derivasi; ini kandidat prinsip-seleksi yang angkanya tidak dipasang.

**Yang jujur dipasang.** Jumlah pihak $k=2$. Dengan $k=3$ dimensi marginalnya 3, dengan $k\to\infty$ menjadi 2 (rekurensi Pólya). Jadi klaimnya bukan "4 keluar dari ketiadaan", melainkan "4 keluar dari relasi dua-pihak". Itu masukan satu bit, bukan satu parameter kontinu, dan ia dapat dibantah: bila ada alasan PSI memerlukan korelasi tiga-pihak sebagai primitif, prediksinya 3, bukan 4.

**Status di program.** Ini RUTE-A dosir Kelahiran-4D (Juli), yang sampai hari ini **belum pernah dijalankan**; RUTE-B (Heisenberg) dijalankan dan tak-berdaya, RUTE-D dijalankan dan hanya memilah. Jadi arah ini bukan epiciklus baru, melainkan satu-satunya rute parameter-nol di daftar lama yang tersisa.

**Uji dinamis yang dapat gagal (pra-registrasi disusun sebelum kode).**
Aturan tumbuh: simpul baru lahir di titik pertemuan pertama dua jalan acak independen yang dilepas dari dua simpul acak; bila tak bertemu dalam anggaran langkah $T_{\max}$, tak ada kelahiran. Tak ada embedding, tak ada koordinat, tak ada $d$ di mana pun.

- Prediksi bila prinsip benar: umpan balik dua arah. Di dimensi rendah pertemuan melimpah, kelahiran cepat menebalkan graf (dimensi naik); di dimensi tinggi pertemuan langka, pertumbuhan berhenti. Titik tetapnya adalah dimensi marginal: $d_s\to4$ dengan koreksi logaritmik, tanpa penyetelan.
- Dua pernyataan gagal: (i) $d_s$ konvergen ke nilai lain (kandidat kuat 2, karena rekurensi satu-jalan juga menghasilkan titik tetap); (ii) $d_s$ tidak konvergen (pertumbuhan hub seperti kun, atau pohon). Keduanya menutup kelas "kelahiran-pertemuan-dua-pihak", bukan satu konstruksi.
- Kontrol wajib: aturan yang sama pada benih $\mathbb{Z}^2$, $\mathbb{Z}^3$, $\mathbb{Z}^5$, $\mathbb{Z}^6$ berhingga; prinsip menuntut semuanya mengalir ke dimensi yang sama. Bila setiap benih mempertahankan dimensinya sendiri, tak ada seleksi, hanya pelestarian, dan rute gugur.
- Jalur ke 3+1 (K7): belum ada. Rute ini paling banyak memberi 4 isotropik. Harus ditulis sebagai utang-lanjutan bernama, bukan disembunyikan.

Perkiraan beban: satu sesi pra-registrasi dan lema (apakah titik tetap aturan ini memang marginalitas, bukan rekurensi), satu sesi komputasi lokal ($N\leq10^4$ cukup karena koreksi logaritmik justru terbaca di $N$ sedang), satu sesi vonis.

## 3. Rute 2 — makalah hasil-negatif: yang sudah ada di tangan

Ini bukan arah penelitian baru, tetapi satu-satunya keluaran yang pasti bernilai dan tidak bergantung pada nasib Rute 1:

- hukum ukuran-hingga eksak $(d_s-4)L^2\to91{,}6$ pada torus hiperkubik dengan jendela heat-kernel standar, yang menunjukkan bagaimana ekstrapolasi $d_\infty+cN^{-\omega}$ dari kisi kecil memproduksi "$d_\infty\neq4$" palsu ($\mathbb{D}=0{,}035$ kita sendiri adalah contohnya);
- no-go A25 (fungsional statik momen-spektral-rendah tak memilih dimensi);
- falsifikasi aksi lokal dua-parameter sampai $N=24000$ (A27);
- tiga kegagalan mesin-kun yang terdiagnosis (B19, B20, kartu 4-syarat);
- KMR1: koefisien jejak panah-waktu tidak universal.

Judul kerja: *Pitfalls in claiming emergent four-dimensionality from finite graphs: exact finite-size laws, a no-go for static selection, and falsified local actions.* Komunitas gravitasi-kuantum diskret menerbitkan klaim $d_s\to4$ dari kisi kecil secara rutin; hukum $91{,}6/L^2$ adalah alat uji yang dapat mereka pakai besok.

## 4. Rute 3 — adjacency Hermitian berarah sebagai alat, bukan sebagai ToE

Aset program yang tidak dimiliki orang lain dalam bentuk ini: operator $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_n$ pada graf tumbuh berorientasi-lahir. KMR1 memberi $\varepsilon_c\propto N^{-p}$ dengan $p=0{,}56/0{,}42/0{,}46$. Untuk matriks acak penuh, krosover GOE–GUE Pandey–Mehta memberi $p=1/2$ tepat. Pertanyaan yang tajam dan dapat gagal: apakah simpangan $p-1/2$ mengukur lokalitas graf (nol untuk graf dunia-kecil, positif untuk graf manifold-like)? Bila ya, ini estimator lokalitas baru dari statistik spektrum, berguna di luar program. Bila $p=1/2$ untuk semua keluarga setelah bootstrap diperbaiki, KMR1 adalah Pandey–Mehta biasa dan harus dicatat demikian. Dua sesi.

## 5. Yang sengaja tidak diusulkan

- Varian aksi baru ($S_{BD}$ dengan penalti atau kernel lain): setiap varian memuat 4 lewat koefisien BD atau penalti, dan garpu-terminal untuk kelas ini sudah ditutup (A27, A28).
- Mesin kun dengan perbaikan tambahan: tiga akar kegagalannya struktural (B19).
- Kerangka pengamat / respons parsial (dosir Arah-Baru September): terkunci di belakang pilihan wilayah akses yang belum intrinsik.
- Menjahit ulang dokumen-master sebelum satu dari tiga rute di atas menghasilkan vonis.

## 6. Urutan yang saya sarankan

Rute 2 dimulai sekarang karena bahannya lengkap dan tidak menunggu apa pun. Rute 1 dijalankan paralel sebagai uji tunggal berbatas tiga sesi, dengan pra-registrasi yang memuat kedua pernyataan gagal di §2. Rute 3 menyusul hanya bila Rute 1 selesai (lolos atau gugur). Bila Rute 1 gugur, kelas "kelahiran dari pertemuan dua pihak" masuk Daftar-Falsifikasi sebagai entri kelas-B, dan utang "mengapa 4" dinyatakan tertutup-negatif untuk semua kelas aturan lokal yang pernah kita uji.
