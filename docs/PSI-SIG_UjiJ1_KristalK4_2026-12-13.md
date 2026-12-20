# Uji J1 pada kristal $K_4$: graf Cayley, jalan skalar, dan dispersi jalan Grover

*13 Desember 2026. Naskah hasil uji. Pra-registrasi `prereg_J1_kristalK4_2026-12-13`, sha256 `2ba8f3aeb46c7c71a2ac2ed7fbbcdba9e693b51521023ac19c12ef4ed73da409` (dibekukan sebelum komputasi numerik; isi lengkap di Lampiran). Belum dijahit ke neraca, register, atau Daftar Utang; usulan entri di §5.*

## Abstrak

Tiga uji yang diusulkan `Telaah_ReverseEngineering_Unifisika_2026-12-13.md` §3b dijalankan. **(U1)** Kristal $K_4$ adalah graf Cayley: praimage $V_4$ dan praimage setiap $Z_4\subset S_4$ bekerja reguler pada simpul (teorema, dikonfirmasi pada torus $n=3,4$). **(U2)** Tetapi setiap jalan skalar tetangga-terdekat yang uniter di atasnya trivial (teorema untuk girth $\ge5$; dikonfirmasi numerik). Jadi rute "koin muncul dari koarse-graining jalan skalar" (D'Ariano–Erba–Perinotti 2019) tertutup untuk kristal $K_4$ sendiri. **(U3)** Jalan Grover pada busur kristal $K_4$ simetris terhadap $\mathbf q\to-\mathbf q$ (teorema). Ia tidak punya suku dispersi linear-anisotrop yang dimiliki automaton Weyl D'Ariano. Kerucut energi-rendahnya di Γ isotrop dengan $v=1/\sqrt6$, anisotropi orde berikutnya berpola $S_2$ murni, dan bilangan Chern-nya 0. Struktur topologis justru muncul pada energi hingga: titik lipat-3 di Γ pada $\cos\theta=-1/3$ terpisah linear dengan bilangan Chern $(-2,0,+2)$, yaitu fermion kiral multilipat spin-1. Akibatnya: (i) risiko dispersi foton linear dari QCA tidak diwarisi Idris; (ii) reduksi literal ke automaton Weyl di energi rendah gagal; (iii) kandidat fermion Idris pindah ke titik multilipat spin-1, yang harus diuji lebih keras.

## 1. Objek dan cara

Kristal $K_4$: simpul $(v,\mathbf t)$, $v\in\{0,1,2,3\}$, $\mathbf t\in\mathbb Z^3$; sisi pohon 0–1, 0–2, 0–3 bervoltase 0; sisi 1–2, 1–3, 2–3 bervoltase $e_1,e_2,e_3$. Translasi fisis realisasi standar: $e_1\mapsto(-1,1,1)$, $e_2\mapsto(-1,1,-1)$, $e_3\mapsto(1,1,-1)$. Matriks Gram $H_1$ dengan basis $(c_1,-c_2,c_3)$ adalah $\begin{psmallmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{psmallmatrix}$, yaitu BCC. Jalan Grover: 12 busur per sel, koin $\tfrac23J-I$ per simpul, geser $S$ membalik busur; $U(\mathbf q)=S(\mathbf q)C$. Semua perhitungan di kernel Claude Science (NumPy, SciPy, NetworkX); nomor run di §6.

## 2. Hasil

### U1 · Kristal $K_4$ sebagai graf Cayley

**Lema 4 (teorema).** Misalkan $L$ grup automorfisme pengawet-serat kristal $K_4$, dengan $L/\mathbb Z^3\cong S_4$. Untuk setiap subgrup $H\le S_4$ yang bekerja reguler pada $\{0,1,2,3\}$ ($H=V_4$ atau salah satu dari tiga $Z_4$), praimage $\pi^{-1}(H)$ bekerja reguler pada simpul. Jadi kristal $K_4\cong\mathrm{Cay}(\pi^{-1}(H),S)$ dengan $|S|=3$.

*Bukti.* Penutup abelian maksimal bersifat karakteristik, sehingga setiap automorfisme $K_4$ terangkat dan $L/\mathbb Z^3\cong S_4$. *Transitif:* $H$ transitif pada serat dan $\mathbb Z^3$ transitif di dalam tiap serat. *Stabilisator trivial:* bila $g\in\pi^{-1}(H)$ menetapkan $(v,\mathbf t)$, citranya di $H$ menetapkan $v$, jadi identitas karena $H$ reguler; maka $g$ translasi yang menetapkan satu simpul, jadi $g=e$. Menurut teorema Sabidussi, graf dengan subgrup automorfisme reguler adalah graf Cayley. $\square$

**Uji jatuh (pra-registrasi U1).** Gerbang kalibrasi pencari subgrup reguler generik: $C_8\to$ Cayley, Petersen $\to$ bukan Cayley. **Lolos.**

| torus | $N$ | girth | $\lvert\mathrm{Aut}\rvert$ | pengawet-serat | $V_4$ | $Z_4$ (×3) |
|---|---|---|---|---|---|---|
| $n=3$ | 108 | 9 | 648 | 648 | 108, tertutup, reguler | masing-masing 108, tertutup, reguler |
| $n=4$ | 256 | 10 | 1536 | 1536 | 256, tertutup, reguler | masing-masing 256, tertutup, reguler |

Girth 9 pada $n=3$ adalah efek kuosien hingga; $n=4$ memulihkan girth 10 kristal tak hingga. **Vonis U1: LOLOS.**

### U2 · Jalan skalar di kristal $K_4$

**Lema 5 (teorema).** Pada graf Cayley $\mathrm{Cay}(G,S)$ bergirth $\ge5$, setiap operator uniter $A=z_eI+\sum_{s\in S}z_sT_s$ (dengan $T_s$ perkalian kanan) punya paling banyak satu $z_s\ne0$, $s\ne e$.

*Bukti.* $A^\dagger A=\sum_{a,b\in S\cup\{e\}}\bar z_az_bT_{a^{-1}b}$. Untuk $s\ne s'$ di $S$, unsur $s^{-1}s'$ adalah kata panjang 2. Kata itu tidak sama dengan $e$, tidak sama dengan unsur panjang 1 (karena tak ada segitiga), dan tidak sama dengan $t^{-1}t'$ untuk pasangan lain (karena tak ada segiempat). Jadi koefisien $T_{s^{-1}s'}$ adalah $\bar z_sz_{s'}$ seorang diri, dan uniteritas memaksanya nol. $\square$

*Akibat.* Untuk kristal $K_4$ dengan $H=V_4$, ketiga generator adalah involusi (terukur), sehingga satu-satunya jalan uniter nontrivial adalah osilasi dimer $z_eI+z_sT_s$ dengan $\mathrm{Re}(\bar z_ez_s)=0$: tak ada transport.

**Uji jatuh.** Gerbang kalibrasi: pada kontrol positif $Z_8$ dengan $S$ semua unsur, optimizer yang sama menemukan uniter pada 40/40 titik awal, dengan sampai 7 koefisien tak-nol. **Lolos.** Pada torus $n=4$: 40/40 titik awal konvergen ke uniter (residu terbaik $1{,}8\times10^{-32}$), semuanya dengan paling banyak satu $z_s$ tak-nol. **Vonis U2: LOLOS** (lema tegak).

**Hasil negatif yang menutup keluarga.** Rute "kristal $K_4$ sebagai graf Cayley → jalan skalar → koarse-graining ke koin 4 (Dirac) dan kiralitas" tertutup untuk himpunan generator tetangga-terdekat. Kerangka 2019 masih dapat dipakai dengan generator yang lebih panjang, tetapi grafnya bukan lagi kristal $K_4$ milik PSI.

### U3 · Dispersi jalan Grover

**Lema 6 (teorema; simetri pembalikan waktu).** $C$ riil dan $S(-\mathbf q)=\overline{S(\mathbf q)}$, sehingga $U(-\mathbf q)=\overline{U(\mathbf q)}$ dan spektrumnya $\{e^{-i\theta}\}$. Menurut korespondensi Szegedy, fase non-datar datang berpasangan $\pm\theta$ dengan $\cos\theta=\lambda/3$, dengan $\lambda$ nilai eigen matriks ketetanggaan Bloch $A(\mathbf q)$. Jadi spektrum $U(\mathbf q)$ sama dengan spektrum $U(-\mathbf q)$. Akibatnya tak ada suku dispersi ganjil (pola $n_xn_yn_z$), berbeda dengan automaton Weyl D'Ariano. $\square$

| uji | ramalan beku | hasil | vonis |
|---|---|---|---|
| P3a | spektrum($\mathbf q$) = spektrum($-\mathbf q$), selisih $<10^{-10}$ | $3{,}9\times10^{-15}$ (200 $\mathbf q$) | **lolos**, dengan catatan: pembanding pertama (fase terurut) memberi 1,82 karena fase $\pi$ kadang keluar sebagai $-\pi$; diganti pembanding lingkaran-satuan yang dikalibrasi dulu. Penggantian ini dirancang sesudah hasil, jadi **tidak buta** untuk P3a |
| P3b kerucut | $\theta=v\lvert\mathbf q\rvert+O(q^3)$, $v^2=2c/3$, isotrop | $v=0{,}408248=1/\sqrt6$ (prediksi $0{,}408248$, $c=0{,}2500$), sebaran antar-arah $5{,}7\times10^{-10}$ | **lolos** |
| P3b pola | anisotropi orde berikutnya ∝ $S_2$, $R^2>0{,}99$ | $a(\hat n)=-0{,}0014-0{,}0170\,S_2$, $R^2=0{,}9999997$ (60 arah) | **lolos** |
| P3b ganjil | koefisien $n_xn_yn_z$ relatif $<10^{-8}$ | $3{,}9\times10^{-8}$; $1{,}3\times10^{-8}$ bila suku $r^5$ ikut di-fit (tidak buta); korelasi dengan $n_xn_yn_z$ 0,06 | **terpicu oleh lantai numerik.** Menurut aturan beku, klausa ini melampaui ambang dan tidak dihitung lolos. Ambang $10^{-8}$ ternyata di bawah presisi fit; ketiadaan suku ganjil ditegakkan oleh Lema 6 dan P3a, bukan oleh klausa ini. Cacat rancangan dicatat |
| P3c | pita datar di $\theta=0$ dan $\pi$, masing-masing lipat 2 | (2, 2) pada 200/200 $\mathbf q$ | **lolos** |
| P3d | lipat-3 di Γ pada $\cos\theta=-\tfrac13$; pemisahan linear | $\lambda_\Gamma=(-1,-1,-1,3)$; eksponen $1{,}0000$ (rentang $0{,}99999920$–$0{,}99999945$, 20 arah) | **lolos** (arah linear) |
| P3e | $\lvert C\rvert=2$ pita teratas trio | kalibrasi: Weyl $1$, spin-1 $2$ dan $0$; kristal $K_4$: $(-2,0,+2)$; pita kerucut $\lambda=3$: $C=0$ | **lolos** |

**Gambar 1.** (a) Dua belas fase eigen $U(\mathbf q)$ sepanjang lintasan zona Brillouin BCC Γ–H–N–Γ–P–H: kerucut dan pita datar bertemu di $\theta=0$, titik lipat-3 di Γ pada $\theta=\pm1{,}91$, pita datar juga di $\pi$. (b) Koefisien kubik kerucut di Γ terhadap $S_2(\hat n)$ untuk 60 arah acak, dengan garis kuadrat terkecil. Berkas: `grover_k4_crystal_bands.png`.

*Catatan cermin.* Membalik realisasi ($\mathbf R\to-\mathbf R$) membalik tanda Chern menjadi $(+2,0,-2)$. Ini tautologis (sama dengan $\mathbf q\to-\mathbf q$ yang membalik orientasi bola), jadi **bukan** bukti kiralitas tambahan. Yang bermakna adalah $C\ne0$ di Γ. Simetri pembalik orientasi akan memaksa $C=0$ di titik yang tetap di bawahnya, sehingga $C=\pm2$ konsisten dengan Prop. 2 (kristal $K_4$ tanpa simetri cermin). Tandanya relatif terhadap orientasi penanaman, bukan mutlak.

## 3. Pembahasan

1. **Risiko GRB dari QCA tidak diwarisi.** Automaton Weyl dan foton D'Ariano punya kecepatan cahaya anisotrop orde pertama (pola $n_xn_yn_z$). Jalan Grover kristal $K_4$ dilarang memilikinya oleh Lema 6. Pelanggaran Lorentz terendahnya adalah koreksi kecepatan orde $q^2$ berpola $S_2$, yaitu dispersi kuadratik. Ini sejalan dengan entri A2 neraca: sisa kuadratik di bawah ambang data.
2. **U-Weyl-BCC dalam bentuk literal: tidak tereduksi di energi rendah.** Kerucut di Γ berasal dari pita $\lambda=3$ yang tak berdegenerasi. Ia berperilaku seperti medan skalar tak bermassa ($C=0$), bukan spinor Weyl ($C=\pm1$). Karena titik gugur U-Weyl-BCC belum pernah dibekukan, ini adalah *jawaban tidak buta* terhadap masalah terbuka itu, bukan vonis pra-registrasi.
3. **Konjektur baru (aturan 7, harus diuji lebih keras).** Sektor fermionik kristal $K_4$ adalah fermion kiral multilipat spin-1 di $\theta_0=\arccos(-\tfrac13)$, dengan muatan Chern $\pm2$, bukan fermion Weyl spin-½ di energi nol. Uji berikut yang perlu dibekukan: (a) apakah titik pasangannya (kiralitas lawan) ada di titik lain zona Brillouin, misalnya H atau P, sehingga jumlah muatan nol (Nielsen–Ninomiya); (b) apakah $\theta_0$ dapat dibaca sebagai celah massa; (c) apakah koin selain Grover, yang masih PSI-sah, memindahkan titik ini ke $\theta=0$.
4. **Akibat untuk utang lain.** *CLIF/"mengapa $M_2(\mathbb C)$":* objek alami kristal $K_4$ adalah trio spin-1 (representasi 3-dimensi), bukan doublet; jalur K3 di telaah gugur (Lema 5). *Trilema orientasi:* kristal memberi kewenangan tangan (Chern bertanda relatif terhadap orientasi), belum panah waktu atau CP. *D13:* pola $S_2$ muncul sebagai anisotropi waktu tempuh orde $q^2$, bukan birefringen; D13 perlu ditulis ulang.

## 4. Batas

- Semua hasil adalah teorema (Lema 4–6) atau numerik internal pada torus hingga dan pada matriks Bloch; tidak ada yang dibandingkan dengan data.
- U1 dan U2 diuji pada $n\le4$. Lema 4 dan 5 menjangkau kristal tak hingga lewat bukti, bukan lewat numerik.
- Dua catatan tidak buta: pembanding P3a dan fit $r^5$ pada P3b. Klausa ganjil P3b dicatat **terpicu**, bukan lolos.
- Bilangan Chern dihitung untuk pita matriks ketetanggaan Bloch. Diasumsikan sama dengan pita Grover lewat peta Szegedy yang mulus di luar degenerasi; asumsi ini belum diperiksa langsung pada vektor eigen $U$.
- Hanya koin Grover yang diuji.

## 5. Usulan entri neraca (belum dijahit)

| kode usulan | isi | status |
|---|---|---|
| A-baru | Kristal $K_4$ graf Cayley atas $\pi^{-1}(V_4)$ dan $\pi^{-1}(Z_4)$ (Lema 4) | lolos (teorema + numerik) |
| B-baru | Jalan skalar tetangga-terdekat di kristal $K_4$ trivial (Lema 5); keluarga koarse-graining skalar tertutup | gugur keluarga (hasil negatif) |
| A-baru | Jalan Grover kristal $K_4$: dispersi genap (Lema 6), kerucut isotrop $v=1/\sqrt6$, anisotropi $S_2$, Chern kerucut 0 | lolos |
| C-baru | Fermion kiral multilipat spin-1 di $\theta_0=\arccos(-1/3)$, Chern $(-2,0,+2)$ | aktif-berisiko (konjektur) |
| catatan | Klausa ganjil P3b terpicu oleh lantai numerik; ambang pra-registrasi di bawah presisi fit | cacat rancangan |
| D13 | Pola $S_2$ adalah anisotropi waktu tempuh $O(q^2)$, bukan birefringen | perlu dirumuskan ulang |

## 6. Rujukan dan rekaman

- Pra-registrasi: `results/prereg_J1_kristalK4.json`, sha256 `2ba8f3ae…a409` (run `run_kfzpcf72n3kprrhs7t98k6en9r`).
- U1: `run_a0rc5ky1471vq04wa7sjqp9bvx` (kalibrasi), `run_yydd6f65zewar1108013e46ctv` ($n=3,4$).
- U2: `run_mm2v9dp35ewt647939xw9gpktq` (kalibrasi), `run_swchr7n6kar0jwyzanzkhwv5p9` (grup $n=4$), `run_r4sfpty5kds4fcdfb5jzyj9rcp` (uji).
- U3: `run_a4yy00nmdz8pkqyz1yqm0pv6b1`, `run_my5vx8tqwtzh522apvb3a0pvsz` (P3a), `run_6192md4468p2bfdbv9gmwx1k42`, `run_97cf10j001hmkc5hechf51pfv8`, `run_7wzhwenxcb49dvgbxhm16gz29g` (P3b, P3d), `run_c9np3h3gy6ceqcy67a4qbs77v7` (P3e), `run_39prr3q60pmd8mgpvm1gpdg4p4` (Gambar 1).
- G. Sabidussi, *On a class of fixed-point-free graphs*, Proc. AMS 9, 800 (1958) (teorema subgrup reguler; dipakai lewat pernyataan baku, tidak dibaca ulang).
- G. M. D'Ariano, M. Erba, P. Perinotti, *Chirality from quantum walks without quantum coin*, arXiv:1902.10227.
- G. M. D'Ariano, P. Perinotti, arXiv:1306.1934; A. Bisio dkk., arXiv:1407.6928 (lihat telaah §3b).
- T. Fukui, Y. Hatsugai, H. Suzuki, *Chern numbers in discretized Brillouin zone*, J. Phys. Soc. Jpn. 74, 1674 (2005) (metode; dipakai dari ingatan, dikalibrasi pada model Weyl dan spin-1).
- M. Szegedy, *Quantum speed-up of Markov chain based algorithms*, FOCS 2004 (korespondensi spektral; diverifikasi numerik $5\times10^{-11}$).

## Lampiran: isi pra-registrasi (teks yang di-hash)

Disimpan utuh di `results/prereg_J1_kristalK4.json`. Ringkasan klausa: U1 (graf Cayley, $n=3,4$, kalibrasi $C_8$/Petersen); U2 (lema girth, kontrol $Z_8$, gugur bila uniter dengan $\ge2$ koefisien $>10^{-3}$); U3 P3a–P3e seperti tabel §2, termasuk ambang $10^{-8}$ untuk suku ganjil yang ternyata di bawah lantai numerik.
