# Rancangan Uji Massa: bentuk, keunikan, dan sumber massa materi bermuatan jalur $K_4$

*17 Desember 2026, 17:10 WITA. Rancangan untuk utang U-Massa-Materi-Bermuatan. Belum dibekukan; tak ada hitungan baru di dokumen ini. *[Tersalip 17 Des 2026 19:45 WITA: rancangan ini sudah dibekukan dengan perubahan tercatat (prereg `d9486009`), dijalankan, dan dijahit. Hasil dan rumusan akhir Lema 37–39 ada di `PSI-SIG_UjiMassa_K4_2026-12-17.md`; Lema 38 di bawah ini dipertajam di sana (keluarga invarian rotasi berdimensi 2, bukan 1).]* Permintaan Pak Syams: "rumuskan uji untuk U-Massa-Materi-Bermuatan". Dokumen yang dibaca: `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md` (Lema 26–28), `PSI-SIG_UjiKoplingKb_K4_2026-12-17.md` (Lema 30–31), `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md` (Lema 33), Daftar Utang (U-Massa-Materi-Bermuatan, U-Hierarki-Massa, U-Kiralitas-Cermin), neraca v42 (A19–A21, A33–A35, B32–B34).*

## 1. Soal

Di bawah kopling K-b, empat medan Weyl tak bermassa jalur $K_4$ bermuatan. Alam tidak punya partikel bermuatan yang tak bermassa. Utang ini meminta satu dari tiga jalan keluar, masing-masing dengan titik gugur:

- (a) ada sumber suku massa $m(-1)^{\rm derajat}$;
- (b) muatan K-b bukan muatan listrik biasa;
- (c) pembacaan materi ini ditutup.

Uji ini menyerang (a) lebih dulu, karena hasilnya menentukan nasib (b) dan (c).

## 2. Deduksi sebelum uji

Empat pernyataan di bawah diturunkan dengan tangan dari lema yang sudah ada. Semuanya **belum diuji mesin**; uji di §3 dirancang untuk menjatuhkannya.

**Lema 37 (massa nol terlindung).** Di dalam teori sekarang (PSI I–VI′-M, V1, K-b), $m=0$ tepat, pada semua orde, selama tak ada simetri yang pecah spontan.

*Alasan.* Tulis $S=(-1)^{\rm derajat}$. Pada ruang delapan moda nol, matriks massa yang memberi $E^2=c^2q^2+M^2$ membentuk ruang berdimensi 8: empat komut dengan $S$, empat antikomut.

- Yang komut dengan $S$ (termasuk $mS$ sendiri) dilarang simetri kiral: $\{S,H_A\}=0$ untuk setiap medan $A$ (Lema 31).
- Yang antikomut dengan $S$ dilarang dua hal: topologi (cacah moda nol adalah jumlah bilangan Betti, Lema 26, untuk bobot apa pun) dan simetri balik-waktu (wakilnya, $i\omega S$, imajiner, sedangkan $H$ riil).

**Lema 38 (keunikan; massa kembar).** Satu-satunya suku massa yang invarian terhadap translasi, rotasi kisi, dan balik-waktu, dan yang mempertahankan satu kerucut, adalah $mS$. Akibatnya kedua medan Dirac bermassa **sama**.

*Alasan.* Di $\Gamma$, moda nol berderajat $0,1,2,3$ adalah wakilan $A_1\oplus T_1\oplus T_1\oplus A_1$ grup rotasi kisi. Operator invarian yang komut dengan $S$ hanyalah potensial per derajat, $\operatorname{diag}(v_0,v_1,v_2,v_3)$. Syarat antikomut dengan operator laju memaksa $v_{p+1}=-v_p$, jadi $V=v_0S$.

**Lema 39 (aman dari birefringen).** $mS$ ganjil di bawah paritas umum: $\mathcal PS\mathcal P^\dagger=-S$. Meski begitu, perlindungan Lema 33 bertahan: untuk pengisian Bc, bagian ganjil-paritas polarisasi vakum tetap nol.

*Alasan.* $(H_A+mS)^2=H_A^2+m^2$, jadi energi vakum hanya fungsi nilai singular $\mathcal D_A$, dan $\mathcal P$ mempertahankan nilai singular itu.

**Akibat 40.** Massa adalah tanda pecahnya dua simetri sekaligus: simetri kiral $S$ dan paritas umum $\mathcal P$. Secara harfiah, $mS$ berarti sel kristal dan sel kristal cerminnya (dual) berbeda energi diam. Bahan yang sudah ada tidak membedakan keduanya, jadi sumber $m$ harus bahan baru.

## 3. Uji yang diusulkan

**Gerbang kalibrasi (kompleks kubik, sebelum $K_4$):**

- G1: $H+mS$ memberi $E=\pm\sqrt{\sigma^2+m^2}$ (selisih $<10^{-12}$).
- G2: aras Landau $E_n^2=2nB+m^2$ dalam 3%.
- G3: polarisasi vakum bermassa memulihkan rumus kontinu dua medan Dirac, $\chi(q)-\chi(q')=\tfrac{N_D}{2\pi^2}\int_0^1x(1-x)\ln\tfrac{m^2+x(1-x)q'^2}{m^2+x(1-x)q^2}\,dx$, dalam 5%.

**Ramalan buta pada $K_4$:**

| | ramalan | gugur bila |
|---|---|---|
| P1 | ruang matriks massa berdimensi 8, terbelah 4 (komut $S$) + 4 (antikomut $S$) | cacah lain |
| P2 | subruang yang invarian rotasi kisi dan balik-waktu berdimensi 1, yaitu $S$ | dimensi $>1$: massa tak kembar mungkin |
| P3 | bobot acak per lapis (bukan dual-diri) tetap memberi 8 moda nol | moda nol terangkat: massa dapat lahir dari bobot |
| P4 | $H+mS$ dengan Bc: $\lvert h\rvert<10^{-8}$ pada $m=0{,}1$ dan $0{,}3$ | $\lvert h\rvert\ge10^{-6}$: massa membocorkan kiralitas |
| P5 | aras Landau $E_n^2=2nB+m^2$, cacah $4m$ per aras | menyimpang $>3\%$ |
| P6 | penyaringan muatan berhenti di bawah $q\sim m$ menurut rumus G3, dalam 5% | menyimpang $>10\%$ |

Rotasi kisi pada P2 dibangun sebagai permutasi bertanda atas 20 orbital, dengan cara yang sama seperti $\mathcal P$ pada Uji Bocor Kiralitas. Semua modul dipakai ulang (`kiral_lib.py`, geometri $K_4$, kontrol kubik).

## 4. Cabang vonis

- **P1–P6 lolos (dugaan saya):** bentuk massa tunggal, aman terhadap data yang ada, dan kembar. Akibatnya:
  - keluarga "massa lahir dari bahan yang sudah ada" tertutup sebagai teorema (entri neraca kelas B);
  - bahkan bila sumber $m$ ditemukan, isinya dua fermion bermuatan sama dan bermassa sama. Pasangan seperti itu tidak dikenal di antara partikel bermuatan listrik, sehingga jalan (a) hanya bertahan bersama (b): sektor yang bukan elektromagnetik biasa.
- **P2 gagal (dimensi $>1$):** massa tak kembar mungkin; jalan (a) lebih kaya dari dugaan, dan matriks massanya menjadi sasaran berikut.
- **P4 gagal:** massa membocorkan kiralitas ke foton; K-b dengan massa berbenturan dengan batas birefringen bila C12 dipegang. Jalan (a) tertutup.
- **P3 gagal:** Lema 37 salah; periksa bukti dan kode.
- Nilai di antara ambang, atau gerbang gagal: ambigu, uji ulang dengan variabel dipisah.

## 5. Yang tidak dijawab uji ini

- Besar $m$. Di teori ini $m$ berskala $\hbar/\tau\approx E_P$ kecuali ada mekanisme penekan; itu utang U-Hierarki-Massa.
- Pecah simetri spontan. Pada kopling lemah ($\alpha\approx1/137$) elektrodinamika tidak memecah simetri kiral menurut pengetahuan baku; ini belum saya periksa ke sumber dan akan diperiksa sebelum pembekuan.
- Sumber $m$. Uji ini hanya memberi syarat perlu: sumbernya harus memecah $S$ dan $\mathcal P$, dan mempertahankan balik-waktu.

## 6. Keputusan yang diminta

1. Setuju rancangan ini dibekukan dan dijalankan?
2. Sesudah hasil: bila cabang pertama terjadi, pilih antara (b) membaca sektor $K_4$ sebagai sektor gelap dengan fotonnya sendiri, atau (c) menutup pembacaan materi ini. Keduanya menyentuh makna foton A30, jadi itu keputusan postulat, bukan keputusan uji.
