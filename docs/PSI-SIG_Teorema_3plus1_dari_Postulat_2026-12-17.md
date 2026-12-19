# Teorema 3+1: ruang-waktu tiga ruang dan satu waktu sebagai keluaran postulat PSI

*17 Desember 2026. Pra-registrasi uji jatuh `prereg_Teorema31_ujiJatuh_2026-12-17.json`, sha256 `af4283356b110d8a586d6157dd70ff1aeadd1dd15ac57d675371af228a93859c`, dibekukan 04:31 UTC sebelum hitungan F1–F2. Permintaan Pak Syams: "angka 3+1 adalah hasil yang harus ada dari postulat; temukan jawabannya."*

## Abstrak

Kami menunjukkan bahwa struktur $3+1$ bukan pilihan dan bukan hasil penyetelan. Ia mengikuti dari postulat PSI I–V, PSI VI′, dan PSI VI′-M. Bukti terdiri atas empat bagian:

- (A) dimensi ruang sama dengan bilangan Betti pertama bibit, $\beta_1(K_4)=3$;
- (B) dimensi waktu sama dengan 1, karena waktu adalah satu proses;
- (C) persamaan gelombang IR semua sektor bertanda $(1,3)$ dengan satu laju;
- (D) dimensi intan kausal sama dengan $1+3$ tepat di limit waktu panjang.

Bagian (D) memakai teorema limit lemah jalan kuantum yang terjemahan-invarian, ditambah dua syarat tak-merosot. Kedua syarat itu diuji jatuh secara buta dan lolos: Hessian fase tak pernah nol (0 dari 14.355), dan bobot pita datar $5\times10^{-31}$. Angka $d=3{,}955$ dari Uji H-RW v4 adalah koreksi waktu berhingga yang menuju 4 dari bawah. Eksponen volume per langkah terukur $2{,}94\to2{,}97\to2{,}98\to2{,}98$ (tidak buta).

**Bacaan program.** Pertanyaan "mengapa 4?" bergeser menjadi "postulat mana yang memberi 3, dan mana yang memberi 1?". Angka 3 adalah $\beta_1(K_4)$ di bawah PSI V. Angka 1 adalah banyaknya proses di bawah PSI VI′. Postulat yang berbeda memberi angka berbeda, dan ini sudah tercatat di neraca. Dengan begitu 3+1 adalah *keluaran* postulat, bukan masukan.

## 1. Postulat yang dipakai

| postulat | isi yang dipakai di sini |
|---|---|
| PSI III–IV | bibit adalah $K_4$ (Proposisi 1, makalah PSI v1.0) |
| PSI V | yang bertahan adalah semua dan hanya arus bersih → kristal = penutup abelian maksimal, grup dek $H_1(K_4;\mathbb Z)$ |
| PSI VI′ | waktu adalah arah langkah satu proses uniter lokal tanpa parameter |
| PSI VI′-M | semua lapis sel membaca bobot dari bintang Hodge realisasi standar |

Tidak ada angka 3 atau 4 yang dimasukkan sebagai target di mana pun.

## 2. Teorema dan bukti

**Teorema 3+1 (bersyarat pada PSI I–V, VI′, VI′-M).** Pada kristal $K_4$ dengan proses $U_{D2}$:

- (A) Graf keadaan bertumbuh polinomial berderajat tepat 3.
- (B) Parameter waktu bersifat tunggal.
- (C) Operator gelombang IR tiap sektor (skalar, foton, ubin) adalah $\partial_t^2-c^2\nabla^2$ dengan satu $c$, sehingga bentuk simbolnya bertanda $(1,3)$.
- (D) Volume intan kausal $V(T)=\sum_{t\le T}N_{99}(t)$ memenuhi $\log V/\log T\to4$.

**Bukti (A).** Untuk graf terhubung, $\beta_1=|E|-|V|+1$. Untuk $K_4$ nilainya $6-4+1=3$. Menurut PSI V, kristal adalah penutup dengan grup dek $H_1(K_4;\mathbb Z)\cong\mathbb Z^3$, yang bekerja kokompak dan bebas. Menurut lema Švarc–Milnor, kristal kuasi-isometrik dengan $\mathbb Z^3$, sehingga $|B(r)|\asymp r^3$. Dimensi spektral juga 3 (Varopoulos; terukur $2{,}998$, B27). $\square$ *Status: teorema bersyarat pada PSI V.*

**Bukti (B).** Menurut PSI VI′, evolusi adalah $n\mapsto U^n$, yaitu aksi $\mathbb Z$. Parameter waktu kedua yang bebas menuntut proses kedua yang komut dengan $U$, dan postulat tidak memberikannya. $\square$ *Status: menurut konstruksi.* Inilah satu-satunya bagian yang hampir definisional; yang tidak definisional adalah bahwa satu parameter itu berperilaku sebagai waktu relativistik, yaitu (C) dan (D).

**Bukti (C).** Menurut Lema 16–19 (Uji D2 dan D2-diskret, A31–A32), di bawah PSI VI′-M semua sektor punya dispersi IR $\omega=c|\mathbf q|+O(q^3)$ dengan $c$ yang sama. Di waktu diskret $c=2\kappa$, dan $\kappa$ tunggal. Persamaan geraknya karena itu $\partial_t^2\psi=c^2\nabla^2\psi$ di IR. Simbolnya, $-\omega^2+c^2|\mathbf q|^2$, adalah bentuk kuadrat dengan satu tanda minus. Banyaknya tanda plus sama dengan dimensi ruang momentum Bloch, yaitu peringkat kisi translasi: 3 menurut (A). $\square$ *Status: teorema + numerik (A31, A32), bersyarat pada PSI V dan VI′-M.* Isotropi IR berlaku tepat di orde $q^2$; pelanggaran Lorentz muncul di orde berikutnya (D15).

**Bukti (D).**

1. *Limit lemah.* $U$ invarian terhadap translasi $\mathbb Z^3$ dan berjangkau hingga. Menurut teorema limit lemah jalan kuantum (Grimmett–Janson–Scudo 2004; Ahlbrecht–Vogts–Werner–Werner 2011; Cedzich dkk. 2024), $X_T/T$ konvergen dalam sebaran ke $V=\nabla_{\mathbf q}\theta_b(\mathbf q)$. Di sini $\mathbf q$ dan pita $b$ diambil menurut bobot keadaan awal pada vektor eigen Bloch; pita datar menyumbang massa titik di $V=0$.
2. *Kontinuitas mutlak.* Peta $\mathbf q\mapsto\nabla\theta_b$ mulus dengan Jacobian $\det\mathrm{Hess}\,\theta_b$. Bila Jacobian tak nol hampir di mana-mana (F1), dorongan maju ukuran Haar adalah ukuran kontinu mutlak di $\mathbb R^3$ (rumus perubahan peubah/koarea). Bila bobot pita datar nol (F2), seluruh sebaran $V$ kontinu mutlak, dengan pendukung kompak dalam bola $|v|\le2\kappa$ (Proposisi 4.43.7).
3. *Batas atas.* Ketatan $X_T/T$ memberi $N_{99}(T)\le C\,T^3$.
4. *Batas bawah.* Untuk $\varepsilon>0$, pisahkan bagian massa yang kecepatannya berjarak $<\varepsilon$ dari himpunan kaustik (Hessian merosot; berukuran nol). Bagian itu kecil, karena sebaran kontinu mutlak. Sisanya memenuhi estimasi fase-stasioner $\sup_{\mathbf x}|\psi_T(\mathbf x)|^2\le C_\varepsilon T^{-3}$, sehingga massa $m$ memerlukan sedikitnya $m\,T^3/C_\varepsilon$ sel. Jadi $N_{99}(T)\ge c\,T^3$.
5. *Penutup.* $N_{99}(T)\asymp T^3$ memberi $V(T)=\sum_{t\le T}N_{99}(t)\asymp T^4$, sehingga $\log V/\log T\to4$. $\square$

*Status: teorema bersyarat (impor limit lemah dan estimasi fase-stasioner; langkah 4 ditulis sebagai sketsa).* Syarat F1 dan F2 adalah sifat konkret $U_{D2}$ yang dapat gugur, dan keduanya diuji di §3.

**Akibat (mengapa bukan angka lain).** Rumus umumnya $d_{\rm intan}=1+\mathrm{rank}\,H_1^{\rm bertahan}$ untuk proses uniter balistik dengan sebaran kecepatan kontinu mutlak. Setiap bagian dapat dibalik:

| yang diubah | hasil | sumber |
|---|---|---|
| proses klasik/difusif, bukan uniter | $1+3/2$ (terukur $2{,}49$) | kontrol klasik H-RW; B23 |
| arus bersih tak disimpan penuh | ruang 0, 1, atau 2 | PSI v1.1 Prop. 4 |
| memori urutan tumbuh (penutup nilpoten) | ruang 5, 7, 9 | B27 |
| bibit lain dengan $\beta_1=n$ | ruang $n$ | Bukti (A) |
| bobot sel tanpa satu metrik | sektor berlaju berbeda, tak ada satu kerucut | B29 |

Jadi $3+1$ adalah keluaran tunggal dari *kombinasi* PSI III–V (memberi 3) dan PSI VI′ beserta VI′-M (memberi 1 dan satu kerucut).

## 3. Uji jatuh

| uji | ramalan beku | hasil | vonis |
|---|---|---|---|
| F1 (buta) | fraksi $(\mathbf q,b)$ dengan $\lvert\det\mathrm{Hess}\,\theta_b\rvert<10^{-9}$ kurang dari $10^{-3}$ | **0 dari 14.355** (2871 $\mathbf q$ × 5 pita unik); median $7{,}5\times10^{-4}$, kuantil 0,1% $1{,}4\times10^{-7}$ | lolos |
| F2 (buta) | bobot bintang simpul 0 pada pita datar $<10^{-10}$ | maks $4{,}9\times10^{-31}$ (ruang datar: $+1$ berdimensi 64, $-1$ kosong) | lolos |
| F3 (tidak buta) | eksponen lokal $N_{99}$ menuju 3 dari bawah | $2{,}941$ ($T\in[100,150]$), $2{,}966$, $2{,}977$, $2{,}984$ ($[250,300]$) | sesuai |

**Catatan F1 (penyimpangan prosedur, ambang tetap).** Jalan pertama gagal teknis (pembagian dengan nol): aturan "lewati pita yang berjarak kurang dari $10^{-2}$ dari tetangganya" melewatkan semua $\mathbf q$. Sebabnya, dua moda foton merosot tepat di seluruh zona (Lema 14a), dan sektor ubin identik dengan skalar. Pita yang merosot tepat dihitung sebagai satu pita: 10 nilai singular menjadi 5 pita unik. Ambang dan ramalan tidak berubah; 129 dari 3000 $\mathbf q$ masih dilewati karena celah kecil. Fase dihitung dari nilai singular Hodge–Dirac lewat $\theta=2\arccos(\kappa\sigma)$, yang identik dengan fase $U$ (R2, selisih $10^{-14}$).

## 4. Yang dijelaskan dan yang tidak

- **Dijelaskan:**
  - Mengapa $d=3{,}955$ dan bukan 4: koreksi waktu berhingga. $N_{99}$ menuju $T^3$ dari bawah karena massa di dekat kaustik (front dan $\Gamma$) menyebar lebih lambat.
  - Mengapa jalan Grover memberi angka serupa: syarat yang sama.
  - Mengapa jalan klasik memberi $2{,}5$: difusi $z=2$.
- **Sekaligus koreksi atas jawaban saya sebelumnya:** dimensi 4 tidak perlu "diperiksa sampai T tak hingga". Ia terbukti dari sifat spektral, dan simulasi hanya menjadi uji jatuh.
- **Tidak dijelaskan:**
  - Mengapa postulat-postulat itu sendiri yang berlaku. PSI V dan VI′ tetap postulat, sesuai cara pandang Pak Syams.
  - Isotropi front 99% pada $T$ berhingga (C10, U-C-Front-VPS); itu soal bentuk, bukan dimensi.
  - Kesesuaian dengan data alam.
- **Kebaruan:** bagian matematika (Švarc–Milnor, limit lemah, fase stasioner) baku. Yang khas adalah rangkaiannya: postulat informasi → $K_4$ → $\beta_1=3$ → proses uniter berbobot satu metrik → $1+3$ dengan satu kerucut.

## 5. Jahitan (dilaksanakan 17 Des 2026, atas persetujuan Pak Syams)

*Sudah dijahit: register (baris baru Teorema 3+1), makalah §4.44 (versi 84), Daftar Utang (U-Dosir-Kelahiran4D terjawab bersyarat untuk jalur PSI; utang baru U-Bukti-Batas-Bawah-D), neraca (catatan, tanpa entri baru), PSI v1.1 §3. Rincian usulan semula di bawah dipertahankan.*

- **Register status klaim:**
  - Baris "Ruang-waktu 3+1 sebagai keluaran postulat" dengan golongan *teorema bersyarat pada PSI V, VI′, VI′-M*.
  - Baris lama "Ruang-waktu empat dimensi muncul dari graf informasi (garis SIG lama)" tetap gugur. Ini jalur lain.
- **Makalah:** lema baru di §4.43, atau §4.44.
- **Daftar utang:** U-Dosir-Kelahiran4D diberi status "dijawab bersyarat untuk jalur PSI (3+1 = $\beta_1$ + satu proses)". Utang yang tersisa adalah asal PSI V dan penerapan PSI VI′ (U-C-Front-VPS).
- **Neraca:** tidak dihitung sebagai entri lolos (teorema, bukan uji berisiko), sesuai aturan v38. F1 dan F2 dicatat di register.

## Rujukan yang dipakai

- G. Grimmett, S. Janson, P. F. Scudo, *Weak limits for quantum random walks*, Phys. Rev. E 69, 026119 (2004); arXiv:quant-ph/0309135 (diperiksa: teorema limit lemah satu dan lebih dimensi).
- A. Ahlbrecht, H. Vogts, A. H. Werner, R. F. Werner, *Asymptotic evolution of quantum walks with random coin*, J. Math. Phys. 52, 042201 (2011); arXiv:1009.2019 (diperiksa: penskalaan balistik, sebaran = kecepatan grup).
- C. Cedzich dkk., *Exponential tail estimates for quantum lattice dynamics*, arXiv:2408.02108 (diperiksa: $Q(t)/t$ konvergen lemah ke sebaran kecepatan grup, pendukung kompak).
- A. D. Gottlieb, S. Janson, P. F. Scudo, *Convergence of coined quantum walks on $\mathbb R^d$*, arXiv:quant-ph/0406072 (diperiksa judul/abstrak).
- Švarc–Milnor, Varopoulos, estimasi fase-stasioner: pernyataan baku, dari pengetahuan; tidak dibaca ulang.
- Dokumen Project: `PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md`, `PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md`, `PSI-SIG_UjiHRW_v4_KotakBesar_D2_2026-12-17.md`, `PSI_v1.1_Usulan_Revisi_Postulat.md`.

Berkas hitung (lingkungan cloud): `results/Teorema31_ujiJatuh.json`, `results/prereg/prereg_Teorema31_ujiJatuh.json`.
