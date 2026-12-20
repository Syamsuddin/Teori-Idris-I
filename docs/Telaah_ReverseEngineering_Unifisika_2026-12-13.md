# Rekayasa balik dari Unifisika: teori mapan sebagai keluaran utang Teori Idris

*13 Desember 2026. Usulan jalur, belum dijahit ke Daftar Utang, neraca, atau register status klaim. Tak satu pun ambang di bawah sudah dibekukan; pembekuan dan pemberian hash adalah keputusan Pak Syams (aturan 2).*

## Abstrak

Untuk setiap teori target $T$ di Unifisika, kami mengambil himpunan syarat minimal $P_T$ yang menurut entrinya menghasilkan $T$, lalu mencari utang $U$ Teori Idris sehingga "melunasi $U$" sama dengan "menurunkan $P_T$ dari PSI". Dari 88 kandidat penyatuan dan 16 masalah terbuka di Unifisika (diakses 13 Des 2026; seluruh entri yang dipakai berstatus tinjauan *unverified*, kecuali Hořava–Lifshitz dan Model 331 yang *sourced* dari Wikipedia), lima jalur lolos saringan. Satu di antaranya menjadi simpul: automaton seluler kuantum (QCA) D'Ariano–Perinotti menyentuh empat utang sekaligus (U-Weyl-BCC, "mengapa $M_2(\mathbb C)$", invariansi boost, dan parameter bebas $\ell$ pada D13). Hitungan simbolik kecil (Lema 1) menunjukkan bahwa relasi dispersi automaton Weyl memuat dua pola sudut yang berbeda: pemisahan kiralitas orde-$k$ berpola $n_xn_yn_z$, dan anisotropi orde-$k^2$ yang memuat persis $S_2$ milik D13. ~~Konsekuensinya tajam: bila jalan Grover kristal $K_4$ tereduksi ke automaton Weyl, $\ell$ tidak lagi bebas ($a=\sqrt3\,\ell_P$), dan D13 dapat gugur oleh data polarisasi GRB yang sudah ada.~~ *[TERSALIP 13 Des 2026, sesudah membaca makalah asli (§3b): foton QCA tidak membelah helisitas; efek linear jatuh ke waktu tempuh anisotrop, bukan birefringen. Uraian orde-4 versi pertama juga salah (§3b, Lema 1′).]* Konsekuensi yang berdiri: bila reduksi berhasil, D13 dalam bentuk birefringen tidak punya padanan di QCA, dan yang diramalkan adalah kecepatan cahaya anisotrop orde pertama (pola $n_xn_yn_z$) yang berhadapan dengan uji waktu tempuh GRB. Jalur lain: membaca ulang C10 sebagai pengukuran eksponen dinamis $z$ (Hořava), merumuskan PSI V sebagai prinsip girth maksimum (graphity), rute anomali untuk cacah-3 (Model 331), dan satu kontradiksi yang terungkap di sektor $\Lambda$ (Sorkin).

## 1. Metode

**Definisi (jalur balik).** Untuk teori target $T$ dengan syarat $P_T$ dan utang Idris $U$, pasangan $(T,U)$ adalah *jalur balik* bila (i) $P_T$ dapat dinyatakan dalam bahasa objek PSI (graf, $L_{\rm sym}$, proses uniter, kristal $K_4$), dan (ii) pelunasan $U$ setara dengan menurunkan $P_T$. Jalur bernilai bila memberi salah satu dari: titik gugur baru, uji yang lebih murah daripada rencana sekarang, atau kontradiksi yang memaksa pilihan.

**Saringan.** Jalur yang hanya menambah *cakupan* (memuat struktur $T$ menurut konstruksi) ditolak, sesuai diagnosis `Telaah_Graf_Arah_Program_2026-12-10.md` §3. Jalur ke keluarga yang telaah itu usulkan dibekukan (CDT, seleksi-4D lewat aksi, arc massa, utang kosmologi) hanya dicatat bila membawa mekanisme berjenis baru.

**Alat.** Server MCP Unifisika: `list_open_problems`, `search_theories`, `get_theory`, `get_relations`. Hitungan simbolik SymPy 1.14 di kernel Claude Science (sel tercatat, `run_qxzkndpt2qxny8vb8wdymgw0xe`).

## 2. Peta ringkas

| # | Teori target (slug Unifisika) | Syarat $P_T$ yang dibalik | Utang Idris yang dilunasi | Jenis nilai |
|---|---|---|---|---|
| J1 | `quantum-cellular-automata` | uniter, lokal, homogen, isotrop pada graf Cayley; di 3D hanya BCC; koin berdimensi 2 | U-Weyl-BCC; "mengapa $M_2(\mathbb C)$" (CLIF-P1); boost Lorentz; $\ell$ pada D13 | titik gugur pada data |
| J2 | `horava-lifshitz-gravity` | foliasi istimewa; $d_s=1+D/z$ | C10 (H-RW kotak besar); 4D = 3+1 | uji lebih murah |
| J3 | `quantum-graphity` | suku valensi $v_0$ + suku simpal | PSI V (arus bersih) | perumusan ulang yang dapat gugur |
| J4 | `331-model` | $SU(3)_L\times U(1)_X$; anomali batal hanya bila $N_{\rm gen}=N_{\rm warna}$ | cacah-3 generasi | rute "sektor internal" yang Daftar Utang sebut |
| J5 | `causal-sets` | $\Delta V\,\Delta\Lambda\sim1$, $\Delta V\sim\sqrt V$ | nilai $\Lambda$ | kontradiksi dengan klaim $w=-1$ eksak |

## 3. Jalur

### J1. QCA D'Ariano–Perinotti sebagai simpul

**Dibalik.** Entri Unifisika menyatakan bahwa automaton Weyl dan Dirac lahir dari linearitas, uniteritas, lokalitas, homogenitas, dan isotropi pada graf Cayley; di tiga dimensi hanya kisi BCC yang memberi solusi uniter; langkah kisi $a=\sqrt d\,\ell_P$; kovariansi Lorentz berlaku pada $|k|\ll1$ dan terdeformasi di UV. Kisi translasi kristal $K_4$ adalah BCC (`Telaah_Teori_Terdekat.md`).

**Utang yang tersentuh.**
1. *U-Weyl-BCC*: sudah direncanakan; J1 tidak mengubahnya, tetapi menaikkan taruhannya.
2. *"Mengapa $M_2(\mathbb C)$"* (CLIF, P1 terbuka): automaton Weyl bekerja pada koin $\mathbb C^2$, sehingga aljabar operator lokalnya adalah $M_2(\mathbb C)$. Bila uniteritas + isotropi + BCC memaksa koin berdimensi 2 (koin berdimensi 1 hanya memberi evolusi trivial, menurut program D'Ariano; belum diperiksa di sini), P1 dapat dilunasi dari prinsip informasi, bukan dari masukan empiris grup gauge. Ini menggantikan rute KAP.
3. *Boost Lorentz* (terbuka sejak §4.35): QCA memberi grup Lorentz terdeformasi pada energi rendah. Bila reduksi berhasil, utang boost berpindah ke teorema yang sudah ada di literatur.
4. *D13*: lihat Lema 1.

**Lema 1 (simbolik, numerik internal)** *[TERSALIP sebagian 13 Des 2026: suku orde-4 salah karena memakai $\omega^2\approx2(1-\cos\omega)$; versi benar di §3b Lema 1′. Suku orde-2 dan orde-3 tetap berlaku.]* Untuk automaton Weyl tak bermassa dengan $\cos\omega_\pm=c_xc_yc_z\mp s_xs_ys_z$, $c_i=\cos(k_i/\sqrt3)$, $s_i=\sin(k_i/\sqrt3)$, uraian di sekitar $k=0$ memberi
$$\omega_\pm^2=\frac{k^2}{3}\pm\frac{2\sqrt3}{9}\,k_xk_yk_z-\frac{1}{108}\Big(k^4+4k^4S_2(\hat n)\Big)+O(k^5),\qquad S_2=\sum_{i<j}n_i^2n_j^2 .$$
*Bukti.* Uraian deret SymPy orde $\epsilon^5$; suku orde 4 tercetak $-(k_x^4+k_y^4+k_z^4+6\sum_{i<j}k_i^2k_j^2)/108$, dan $k_x^4+k_y^4+k_z^4=k^4-2\sum_{i<j}k_i^2k_j^2$. $\square$

**Akibat.** (a) Pemisahan kiralitas $\Delta\omega\approx\tfrac23\,k^2\,n_xn_yn_z$ (satuan kisi): relatif terhadap $\omega$ ia linear dalam $k\,a$, dengan pola sudut ganjil $n_xn_yn_z$ yang lenyap pada sumbu dan diagonal muka. (b) Pola $S_2$ milik D13 muncul, tetapi sebagai anisotropi *genap* orde $(ka)^2$, yaitu efek waktu tempuh, bukan birefringen linear.

~~**Titik gugur yang diusulkan.** Bila jalan Grover kristal $K_4$ tereduksi ke automaton Weyl dan foton dibangun dari pasangan Weyl seperti program D'Ariano, hitung apakah pemisahan helisitas foton linear dalam $\ell$ bertahan.~~ *[TERSALIP 13 Des 2026: terjawab oleh makalah asli, lihat §3b.]* (Teks lama di bawah dipertahankan untuk jejak.) Jika bertahan dengan $\ell\sim\ell_P$, ramalan itu berhadapan dengan batas GRB 160623A ($\ell\le2{,}5\times10^{-15}\ell_P$ pada arah terburuk) dan gugur sekitar lima belas orde. Jika saling batal, D13 harus dirumuskan ulang memakai suku orde $(ka)^2$ dan dibandingkan dengan batas dispersi kuadratik (A2). Kedua cabang informatif; tak ada lagi parameter bebas.

**Batas.** Rumus dispersi diambil dari entri Unifisika, bukan dari makalah asli; pemisahan antar-$A_\pm$ adalah antar-kiralitas, belum antar-helisitas foton.

## 3b. Hasil membaca makalah D'Ariano–Perinotti (13 Des 2026)

**Bahan yang dibaca** (lewat arXiv; sebagian hanya terbaca sepotong karena teks OCR/HTML terpotong, ditandai):

| arXiv | Judul singkat | Bagian yang terbaca |
|---|---|---|
| 1306.1934 | Derivation of the Dirac equation from principles of information processing (PRA 2014) | §II–VII, Lampiran A–B (PDF) |
| 1407.6928 | Quantum cellular automaton theory of light (Ann. Phys. 368, 2016) | §III–VI (PDF) |
| 1601.04842 | Weyl, Dirac and Maxwell QCA: analytical solutions and phenomenological predictions | §II–V (PDF, OCR sebagian rusak) |
| 1708.00826 | Isotropic quantum walks on lattices and the Weyl equation (PRA 96, 2017) | Prop. 4–5 |
| 1902.10227 | Chirality from quantum walks without quantum coin | §I–VI, Lampiran A.2 terpotong |
| 1603.07666 | Quantum walks with a one-dimensional coin (PRA 93, 2016) | abstrak saja |

**Temuan.**

- **F1 Prinsip.** Linearitas, uniteritas (= reversibilitas), lokalitas, homogenitas, isotropi (1306.1934 §II). PSI VI′ ("proses uniter lokal tanpa parameter") sudah memuat empat yang pertama; isotropi adalah syarat tambahan yang di Idris berstatus terukur (front $1{,}018$), bukan postulat.
- **F2 Mengapa koin 2.** Untuk satu komponen per situs, uniteritas pada grup abelian hanya memberi automaton trivial $A=I$ (1306.1934 §III; dibuktikan umum untuk grup abelian tak hingga di 1603.07666). Jadi $s=2$ minimal **hanya di bawah anggapan graf Cayley grup abelian**. Makalah 2019 (1902.10227) melonggarkannya: jalan skalar ($s=1$) pada grup *virtually abelian* (perluasan hingga atas $\mathbb Z^d$) tidak trivial, dan bila dikoarse-grain ke $\mathbb Z^d$ memberi koin berdimensi $s\cdot|G/N|$; mereka juga membuktikan bahwa tak ada jalan berkoin 2 yang lahir dari jalan skalar isotrop, sedangkan jalan Weyl dan Dirac dapat diperoleh dari jalan skalar untuk $d\le3$.
- **F3 Keunikan BCC.** Kandidat graf Cayley $\mathbb Z^3$: kubik sederhana (6 tetangga), BCC (8), rombohedral (12); solusi uniter hanya ada di BCC (1306.1934 Lamp. A). Untuk $d=3$: relator $h_1+h_2+h_3+h_4=0$, grup isotropi $\{I,i\sigma_X,i\sigma_Y,i\sigma_Z\}$, tepat dua jalan Weyl (1708.00826 Prop. 5). **Catatan penting:** graf BCC D'Ariano berderajat 8, sedangkan kristal $K_4$ berderajat 3. Kesamaan keduanya hanya pada kisi translasi, sehingga reduksi Idris → Weyl harus lewat koarse-graining (F2), bukan identitas graf.
- **F4 Dispersi.** Rumus $\omega^\pm_{\mathbf k}=\arccos(c_xc_yc_z\mp s_xs_ys_z)$ terkonfirmasi (1306.1934 Pers. 29), sama dengan entri Unifisika.
- **F5 Penggandaan, paritas, CPT.** Dispersi 3D memperlihatkan "empat bola" tambahan = penggandaan fermion (dirujuk ke Nielsen–Ninomiya); paritas menghubungkan kedua solusi, $\tilde A^\pm_{\mathbf k}=\tilde A^{\mp*}_{-\mathbf k}$ (Pers. 34); CPT rusak pada rezim ultrarelativistik (1306.1934 §V, VIII). QCA **tidak** lolos dari Nielsen–Ninomiya.
- **F6 Skala Planck.** Identifikasi langkah kisi dengan skala Planck adalah anggapan, bukan turunan (1601.04842 §I). Dari $c=a/(\sqrt d\,t_P)$ diperoleh $a=\sqrt d\,\ell_P$ (1306.1934 §VII); makalah cahaya memakai $\sqrt3\,\ell_P$ sebagai jarak antar-sel tetangga. Pembukuan dimensinya tidak sepenuhnya konsisten antarbagian 1306.1934.
- **F7 Foton.** Dua medan Weyl, satu berevolusi dengan $A_{\mathbf k}$, satu dengan $A^*_{\mathbf k}=\sigma_yA_{\mathbf k}\sigma_y$; satu relasi dispersi $\omega(\mathbf k)=2|n_{\mathbf k/2}|$ untuk kedua polarisasi; **tidak ada** kecepatan yang bergantung polarisasi. Koreksi kecepatan cahaya $c(\mathbf k)\approx1\pm3k_xk_yk_z/|\mathbf k|^2$: orde pertama, anisotrop, bisa superluminal, tandanya ditentukan pilihan $A^\pm$. Bidang polarisasi miring $\theta\approx2k$ (sekitar $10^{-15}$ rad untuk sinar-γ). Tak ada angka GRB; penulis hanya menyatakan pengamatan waktu tiba "mendekati kepekaan" yang cukup (1407.6928 §VI; 1601.04842 §IV.D).
- **F8 Boost.** Simetri Lorentz terdeformasi: boost tak linear $L^D_\beta=D^{-1}\circ L_\beta\circ D$ (relativitas khusus ganda; 1601.04842 §V.A). Jadi bila reduksi berhasil, utang boost Idris terbayar sebagai Lorentz *terdeformasi*, bukan eksak.

**Lema 1′ (simbolik, numerik internal; menggantikan suku orde-4 Lema 1).** Dengan deret eksak $\arccos(1-x)^2=2x+x^2/3+4x^3/45+\dots$:
$$\omega_\pm^2=\frac{k^2}{3}\pm\frac{2\sqrt3}{9}k_xk_yk_z-\frac{k^4}{27}S_2(\hat n)+O(k^5),$$
jadi anisotropi genap orde terendah adalah **$S_2$ murni**, tanpa suku isotrop. Untuk foton $\omega=2\,\omega_A(\mathbf k/2)$ (pilihan $A^+$):
$$\omega^2=\frac{k^2}{3}+\frac{\sqrt3}{9}k_xk_yk_z-\frac{k^4}{108}S_2+O(k^5),\qquad v_{\rm radial}=1+K\,n_xn_yn_z-\frac{K^2}{8}\big(S_2+3n_x^2n_y^2n_z^2\big)+O(K^3),$$
dengan $K=|\mathbf k|/\sqrt3$. *Bukti:* uraian SymPy, run `run_5qcc1q031g5amxyq3ye9y48nhn`. Pola sudut suku linear ($n_xn_yn_z$) sama dengan Pers. 44 makalah cahaya; **koefisiennya berbeda faktor $3\sqrt3$** dari angka tercetak, kemungkinan karena konvensi skala $\mathbf k$; belum dicocokkan.

**Akibat bagi Teori Idris.**

- **K1 · D13.** Birefringen berpola $S_2$ tidak punya padanan orde pertama di QCA. Di sana $S_2$ muncul sebagai anisotropi waktu tempuh orde kedua. Bila jalan kristal $K_4$ tereduksi ke QCA, D13 harus ditulis ulang sebagai ramalan waktu tempuh; bentuk birefringen menjadi ramalan Idris yang *berbeda* dari QCA, dan karena itu pembeda.
- **K2 · Dispersi linear.** Dengan langkah kisi berorde $\ell_P$, kecepatan cahaya anisotrop orde pertama berhadapan dengan batas waktu tempuh GRB (lihat A2 di neraca: tunda linear ramalan program tak teramati). Tetapi tandanya bergantung arah dan orientasi kisi terhadap langit (tiga sudut) belum diketahui, sehingga satu sumber tidak cukup; perlu beberapa GRB di arah berbeda dan satu orientasi bersama. Kalau Idris mewarisi efek ini, ia berisiko tinggi gugur, dan karena itu bernilai diuji.
- **K3 · $M_2(\mathbb C)$.** Rute "koin minimal 2" berdiri hanya di bawah anggapan graf Cayley abelian. Untuk kristal $K_4$ (empat simpul per sel primitif BCC), kerangka 2019 memberi koin $4$ (ukuran Dirac, dua Weyl) bila kristal $K_4$ adalah graf Cayley dari perluasan hingga atas $\mathbb Z^3$. Utang CLIF-P1 berubah: bukan lagi "mengapa $M_2(\mathbb C)$" melainkan "mengapa sel berisi empat simpul", yang sudah dijawab Prop. 1 ($K_4$).
- **K4 · Trilema orientasi.** QCA membawa penggandaan dan dua kiralitas yang dihubungkan paritas (F5). Kiralitas kristal $K_4$ (Prop. 2) dapat memilih satu dari $A^\pm$ lewat koarse-graining jalan skalar (F2): kristal cermin memberi kiralitas lawan. Ini memberi *kewenangan tangan* dari graf tanpa $K_{\rm skew}$, tetapi belum panah waktu atau CP; jangan dinaikkan melebihi itu.

**Uji J1 yang diperbarui (belum dibekukan).**

1. *Apakah kristal $K_4$ graf Cayley?* Menurut teorema Sabidussi, ya bila dan hanya bila grup automorfismenya memuat subgrup yang bekerja reguler pada simpul. Murah, analitik/komputasi. Bila tidak, kerangka 2019 tidak berlaku langsung dan K3–K4 gugur.
2. *Jalan skalar isotrop di atas grup itu*, dikoarse-grain ke BCC dengan koin 4. Bandingkan dengan automaton Dirac/dua Weyl; catat kiralitas yang terpilih pada kristal dan cerminnya.
3. *Dispersi jalan Grover (H-RW) di sekitar $\mathbf k=0$.* Ukur suku linear berpola $n_xn_yn_z$ dan suku kuartik $S_2$; bekukan dulu ramalan "ada/tidak ada" dan tandanya.
4. *D13 ditulis ulang* menjadi dua ramalan terpisah: waktu tempuh (padanan QCA) dan birefringen (pembeda khas Idris, bila ada mekanisme).

**Hasil uji §3b (13 Des 2026; naskah `PSI-SIG_UjiJ1_KristalK4_2026-12-13.md`).** Uji 1: kristal $K_4$ graf Cayley (LOLOS). Uji 2 (tambahan): jalan skalar tetangga-terdekat di atasnya trivial, sehingga ~~K3 dan K4 lewat koarse-graining jalan skalar~~ *[TERSALIP 13 Des 2026: Lema 5, girth ≥ 5]*. Uji 3: jalan Grover tanpa suku linear-anisotrop (Lema 6), sehingga ~~K2 berlaku bagi Idris~~ *[TERSALIP 13 Des 2026: risiko GRB linear tidak diwarisi]*; kerucut Γ berchern 0 (bukan Weyl); titik lipat-3 spin-1 berchern $\pm2$ di $\theta_0=\arccos(-1/3)$ menjadi konjektur aktif. Uji 4 (D13 ditulis ulang) belum dikerjakan.

### J2. Hořava–Lifshitz: C10 sebagai pengukuran $z$

**Dibalik.** Unifisika mencatat $d_s=1+D/z$ ($z=1$ di IR memberi 4; $z=3$ di UV memberi 2). Dengan $D=3$ dari kristal, "ruang-waktu 4D" setara dengan $z=1$ pada proses PSI VI′.

**Nilai.** (i) C10 tidak perlu menunggu kotak $L\gtrsim300$: eksponen $z$ terbaca dari laju lebar paket $\sigma(t)\sim t^{1/z}$, besaran intensif yang dapat diukur pada kotak yang sudah ada. (ii) Ia menjelaskan kegagalan lama: pembawa difusif ($z=2$) memberi $d_s=2{,}5$, sejalan dengan B23. (iii) Taruhan sebenarnya bukan IR (jalan balistik hampir pasti $z=1$, seperti dicatat telaah 10 Des) melainkan **UV**: apakah dimensi spektral jalan Grover turun ke 2 seperti Hořava/CDT/keselamatan asimtotik, atau naik seperti himpunan kausal. Ini pembeda yang tidak dimiliki C10 sekarang.

**Titik gugur yang diusulkan.** IR: $|z-1|>0{,}05$ pada dua ukuran kotak. UV: arah $d_s$ pada $t\lesssim$ beberapa langkah dibekukan sebelum dihitung.

### J3. Quantum graphity: PSI V sebagai girth maksimum

**Dibalik.** Graphity memilih kisi lewat suku valensi $v_0$ dan suku simpal. Bibit $K_4$ beraturan derajat 3, dan kristal $K_4$ juga beraturan derajat 3, sehingga suku valensi tidak membedakan penutup. Suku simpal graphity *menghargai* simpal pendek, jadi mendorong ke $K_4$ sendiri (rank 0, "label kompak → 0" pada menu Prop. 4). Untuk mendapat rank 3 diperlukan kebalikannya: menghukum simpal pendek.

**Lema 2 (teorema).** Di antara penutup abelian $K_4$, penutup abelian maksimal punya girth terbesar.
*Bukti.* Penutup abelian maksimal $X$ menutupi setiap penutup abelian $Y$. Peta penutup adalah isomorfisme lokal, sehingga sebuah siklus di $X$ terproyeksi menjadi jalan tertutup tak-mundur di $Y$ dengan panjang sama, dan jalan seperti itu memuat siklus yang tidak lebih panjang. Jadi $\mathrm{girth}(Y)\le\mathrm{girth}(X)$. $\square$

**Usulan.** PSI V dirumuskan ulang sebagai: "di antara penutup dengan pertumbuhan polinomial, yang bertahan adalah yang girth-nya maksimum" (simpal pendek = memori urutan yang berulang). Ini belum menurunkan PSI V, tetapi menggantinya dengan pernyataan yang dapat gugur.

**Titik gugur.** Pohon (penutup universal) punya girth tak hingga, jadi syarat pertumbuhan polinomial wajib. Menurut Gromov, itu membuka penutup nilpoten. Hitung girth penutup nilpoten langkah-2 dari $\pi_1(K_4)=F_3$. Jika ada yang girth-nya melebihi kristal $K_4$ (girth 10, nilai yang dikenal untuk jaring srs, belum dihitung di sini), prinsip girth memilih dimensi 9 dari menu Bass–Guivarc'h dan usulan ini gugur.

### J4. Model 331: rute anomali untuk cacah-3

**Dibalik.** Pada $SU(3)_L\times U(1)_X$, anomali tidak batal per generasi; pembatalan memaksa $N_{\rm gen}=N_{\rm warna}=3$. Daftar Utang k21 §5 menyatakan bahwa bila cacah-3 diturunkan sama sekali, rutenya harus dari sektor internal (anomali), dan Model 331 adalah contoh baku rute itu.

**Hipotesis (belum diuji).** Angka 3 untuk ruang, warna, dan generasi adalah satu objek: representasi standar berdimensi 3 dari $S_4=\mathrm{Aut}(K_4)$ pada $H_1(K_4)\cong\mathbb Z^3$.

**Peringatan.** Sektor gauge Idris berstatus "termuat menurut konstruksi", dan arc massa/generasi diusulkan dibekukan. Model 331 sendiri spekulatif (Unifisika: *speculative*). Jalur ini berprioritas rendah sampai J1 memberi struktur gauge yang lahir, bukan dipasang.

### J5. Himpunan kausal: kontradiksi di sektor $\Lambda$

**Dibalik.** Sorkin: $\Delta\Lambda\sim1/\sqrt V$ memberi orde $10^{-120}$, dengan syarat volume dan $\Lambda$ saling konjugat dan cacah unsur berfluktuasi Poisson.

**Temuan.** Pada graf yang tumbuh, cacah simpul $N$ dapat memainkan peran $V$, sehingga jalur ini memberi nilai $\Lambda$ tanpa jangkar IR. Tetapi ia meramalkan $\Lambda$ yang *berfluktuasi*, bertentangan dengan klaim program bahwa $w=-1$ eksak dipaksa $\mathrm{Tr}\,L=N$. Keduanya tidak dapat sama-sama dipegang.

**Usulan.** Tetap dibekukan bersama utang kosmologi; catat kontradiksi ini supaya pilihan dibuat sadar bila sektor kosmologi dibuka lagi.

## 4. Urutan yang diusulkan

1. ~~**J1** di dalam U-Weyl-BCC: bekukan dulu titik gugur Lema 1(a) untuk foton, lalu hitung.~~ *[TERSALIP 13 Des 2026, §3b.]* **J1** di dalam U-Weyl-BCC: mulai dari uji §3b no. 1 (kristal $K_4$ graf Cayley?), lalu no. 3 (dispersi jalan Grover), karena keduanya murah dan menentukan apakah K2–K4 hidup.
2. **J2** bersamaan: ganti target C10 dari $d$ ke $z$ (IR) dan arah $d_s$ (UV).
3. **J3** sebagai tugas analitik murah (girth penutup nilpoten).
4. **J4, J5**: dicatat, tidak dikerjakan.

Rantai kerja telaah 10 Des (kristal $K_4$ → H-RW → Weyl → D13) tetap; J1 dan J2 mempertajamnya, tidak menggantinya.

## 5. Batas telaah

- Semua entri Unifisika yang dipakai berstatus *unverified* (QCA, graphity, himpunan kausal, Teori Idris) atau *sourced* dari Wikipedia (Hořava, 331). ~~Makalah asli D'Ariano, Konopka–Markopoulou–Smolin, dan Sorkin tidak dibaca.~~ *[Diperbarui 13 Des: makalah D'Ariano dibaca, §3b; Konopka–Markopoulou–Smolin dan Sorkin belum.]*
- Makalah D'Ariano dibaca lewat ekstraksi teks otomatis; sebagian OCR rusak dan beberapa bagian terpotong. Koefisien yang dikutip perlu dicek di PDF asli sebelum dijahit, terutama selisih faktor $3\sqrt3$ pada Lema 1′.
- Girth 10 jaring srs dikonfirmasi sumber sekunder (Coxeter 1955 lewat Sunada, *Diamond Twin*, arXiv:1904.07230), belum dihitung sendiri.
- Status graf Cayley kristal $K_4$ belum diketahui; tak ditemukan dalam penelusuran singkat.
- Tak ada ambang yang dibekukan; uji ulang yang dirancang sesudah melihat Lema 1 wajib berlabel "tidak buta" bila dipakai.

## 6. Rujukan yang dipakai

- Unifisika: `quantum-cellular-automata`, `horava-lifshitz-gravity`, `quantum-graphity`, `331-model`, `causal-sets`, `teori-idris-i`; masalah terbuka `idris-u-weyl-bcc`, `idris-c10-h-rw-kotak-besar`, `idris-d13-skala-sisi-graf`, `idris-psi-v-arus-bersih`, `idris-trilema-kategori-b` (https://unifisika.hsskab.id).
- `claude/PSI-SIG_Daftar_Utang_ToE_k21.md`
- `claude/Telaah_Graf_Arah_Program_2026-12-10.md`
- `claude/Telaah_Teori_Terdekat.md` (lewat Daftar Utang)
- Sel SymPy: run `run_qxzkndpt2qxny8vb8wdymgw0xe` (Lema 1, sebagian tersalip) dan `run_5qcc1q031g5amxyq3ye9y48nhn` (Lema 1′).
- G. M. D'Ariano, P. Perinotti, *Derivation of the Dirac equation from principles of information processing*, Phys. Rev. A 90, 062106 (2014), arXiv:1306.1934.
- A. Bisio, G. M. D'Ariano, P. Perinotti, *Quantum cellular automaton theory of light*, Ann. Phys. 368, 177 (2016), arXiv:1407.6928.
- A. Bisio, G. M. D'Ariano, P. Perinotti, A. Tosini, *Weyl, Dirac and Maxwell quantum cellular automata: analitical solutions and phenomenological predictions*, arXiv:1601.04842.
- G. M. D'Ariano, M. Erba, P. Perinotti, *Isotropic quantum walks on lattices and the Weyl equation*, Phys. Rev. A 96, 062101 (2017), arXiv:1708.00826.
- G. M. D'Ariano, M. Erba, P. Perinotti, *Chirality from quantum walks without quantum coin*, arXiv:1902.10227.
- A. Bisio, G. M. D'Ariano, M. Erba, P. Perinotti, A. Tosini, *Quantum walks with a one-dimensional coin*, Phys. Rev. A 93, 062334 (2016), arXiv:1603.07666 (abstrak).
- T. Sunada, *Diamond Twin*, arXiv:1904.07230 (girth 10, kiralitas).
