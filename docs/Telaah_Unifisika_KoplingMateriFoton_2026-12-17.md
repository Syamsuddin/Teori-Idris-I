# Telaah Unifisika: mencari aturan kopling materi ke foton

*17 Desember 2026, 13:50 WITA. Permintaan Pak Syams: memakai atlas Unifisika untuk membantu menemukan aturan kopling materi ke foton (utang U-Kopling-Materi-Foton). Induk: `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md`, PSI v1.1 §3c (V1, cakupan (a)). Dokumen ini telaah dan usulan; belum ada uji yang dijalankan dan belum ada yang dibekukan.*

## Ringkasan

Atlas memberi empat keluarga gagasan. Tiga dapat dipetakan ke kompleks sel kristal $K_4$, dan satu (kerabat terdekat kita, automata seluler kuantum) ternyata punya lubang yang sama: interaksinya belum diturunkan.

Usulan yang keluar dari pemetaan itu:

- **Aturan (cara):** turunan luar kovarian. Tiap sisi membawa fase foton $U_e=e^{iA_e}$, dan operator $d_0,d_1,d_2$ diganti dengan versi yang mengangkut medan sepanjang batas sel. Operator materinya $H_A=d_A+\delta_A$.
- **Alasan dari dalam PSI:** PSI V sudah membolehkan fase kompak pada lintasan tanpa mengubah dimensi (PSI v1.1 Prop. 4, baris "arus + fase luas kompak"). Fase kompak itu adalah fase foton. Muatan adalah bilangan lilit terhadap fase itu, sehingga muatan terkuantisasi.
- **Koreksi atas tulisan saya:** syarat gugur U-Kopling-Materi-Foton yang saya tulis ("tanpa merusak $d^2=0$") keliru. Di bawah medan, $d_A^2$ memang tidak nol: ia sama dengan kelengkungan (fluks lewat muka). Itu bukan cacat; itulah asal momen magnet.

Yang belum bisa dijawab aturan ini: besar muatan (nilai $\alpha$), dan mengapa foton boson sedangkan materi fermion.

## 1. Yang ditelusuri di atlas

| butir atlas | status tinjau di atlas | isi yang berguna | dipakai untuk |
|---|---|---|---|
| Prinsip gauge | bersumber (ringkasan saja) | kopling lahir dari tuntutan invariansi fase lokal | aturan K-b |
| Teori medan kisi | bersumber (ringkasan saja) | medan pada ruang-waktu diskret; QCD kisi teruji $10^8$–$10^{10}$ eV (catatan rezim: belum diverifikasi) | variabel penghubung di sisi |
| Elektrodinamika skalar | bersumber (ringkasan saja) | kopling untuk medan di simpul saja | aturan K-a (ditolak) |
| Model Schwinger | bersumber (ringkasan saja) | elektrodinamika di 1+1 dimensi | gerbang kalibrasi |
| Elektrodinamika kuantum | **belum diverifikasi**, klaim asal AI, tanpa sumber | sasaran: $\alpha\approx1/137$, muatan $e$, uji $g-2$ | apa yang harus dan tak bisa diramalkan |
| Automata seluler kuantum (D'Ariano–Perinotti) | **belum diverifikasi**, spekulatif, tanpa sumber | "baru teori bebas: teori berinteraksi belum diturunkan"; masalah terbuka interaksi tercatat | K-d: tak ada aturan untuk diimpor |
| Teori Kaluza–Klein | terverifikasi (ringkasan saja) | muatan sebagai gerak di arah kompak | aturan K-c |
| Dimensi 4 dari grup penutup di atas $K_4$ (entri kita, B27) | belum diverifikasi; terbantah | menu Bass–Guivarc'h | sambungan K-c ke hasil sendiri |
| Teori gauge kiral | bersumber | fermion kiral bermuatan menuntut anomali saling meniadakan | batas: kopling kita tak kiral |
| Lautan Dirac | bersumber | vakum = keadaan energi negatif terisi | sama dengan V1 |
| Elektrodinamika bentuk-$p$ | bersumber, spekulatif | medan gauge berderajat lebih tinggi | penunjuk; tidak dipakai |
| Model standar nonkomutatif | bersumber, spekulatif | medan gauge dari fluktuasi operator Dirac | penunjuk; tidak dikejar |

**Catatan jujur tentang atlas.** Kecuali entri automata seluler kuantum dan elektrodinamika kuantum, butir-butir di atas hanya memuat satu kalimat ringkasan dan tautan Wikipedia. Jadi atlas berfungsi sebagai peta keluarga gagasan. Rincian aturan di §2 berasal dari pengetahuan baku teori medan kisi, ditambah satu pemeriksaan literatur di §4.

## 2. Pemetaan ke kompleks sel $K_4$: empat calon

**K-a. Fase hanya pada sektor simpul** (gaya elektrodinamika skalar). $d_0$ dipilin dengan $U_e$, operator lain dibiarkan.
*Vonis sebelum uji: ditolak.* Medan materi kita hidup di semua lapis sel. Bila hanya $d_0$ yang dipilin, lapis lain tidak ikut bertransformasi, sehingga $H$ tidak kovarian gauge.

**K-b. Turunan luar kovarian** (prinsip gauge + teori medan kisi). Rumusan:

- tiap sisi berarah $e:u\to v$ membawa $U_e=e^{iA_e}$; transformasi gauge $g$ di simpul: $U_e\to g_vU_eg_u^{-1}$;
- $(d_{0,A}\phi)(e)=U_e^{-1}\phi(v)-\phi(u)$;
- untuk muka $f$ dengan simpul batas $v_0,\dots,v_{n-1}$ dan fluks $\Phi_f=\arg\prod_kU_k$, medan muka ditaruh di pusat muka, dengan angkutan pusat–simpul $T_{f,k+1}=e^{-i\Phi_f/n}U_kT_{f,k}$ (fluks dibagi rata, sehingga tak ada simpul istimewa); $d_{1,A}$ mengangkut tiap medan sisi ke pusat lewat $T_{f,k}^{-1}$;
- $d_{2,A}$ dibangun sama untuk ubin;
- $H_A=\begin{pmatrix}0&\mathcal D_A^\dagger\\ \mathcal D_A&0\end{pmatrix}$ dengan bobot PSI VI′-M yang sama.

Sifat yang mengikuti dari rumusan (belum diuji mesin):

- kovarian gauge menurut konstruksi;
- pada $A=0$ kembali ke $H$ bebas;
- $d_{1,A}d_{0,A}=(e^{-i\Phi_f/n}-1)\times(\text{angkutan})$: kelengkungan, tersebar rata di muka. Jadi $H_A^2$ = Laplacian kovarian + suku fluks. Suku fluks itu padanan diskret suku Pauli, yang memberi faktor $g=2$.

Di IR, aturan ini memberi dua medan Dirac bermuatan sama yang berkopling vektor: elektrodinamika kuantum dua rasa, tanpa kiralitas.

**K-c. Muatan dari fase kompak** (Kaluza–Klein, disambung ke hasil sendiri). PSI v1.1 Prop. 4 mencatat bahwa menambah fase luas kompak pada lintasan tidak mengubah dimensi (tetap 3). Fase yang sebanding dengan luas terlingkup adalah fase Aharonov–Bohm di medan magnet seragam. Jadi:

- foton = hubungan (koneksi) pada fase kompak yang sudah dibolehkan PSI V;
- muatan = bilangan lilit; karena fasenya kompak, muatan bulat.

*Status: inferensi agen yang menyambung B27 dengan entri Kaluza–Klein; belum diuji.* K-c tidak bersaing dengan K-b: K-c memberi alasan mengapa $U(1)$ dan mengapa muatan terkuantisasi, K-b memberi operatornya.

**K-d. Meminjam dari automata seluler kuantum.** Tidak ada yang bisa dipinjam: entri atlas menyatakan interaksi belum diturunkan di program itu. Kerabat terdekat kita berhenti di tempat yang sama.

## 3. Koreksi atas syarat gugur yang saya tulis

Di Daftar Utang, U-Kopling-Materi-Foton saya beri syarat gugur "tak ada kopling lokal yang invarian gauge tanpa merusak $d^2=0$". Itu salah arah. Turunan luar kovarian selalu memenuhi $d_A^2=F$ (kelengkungan), di kontinum maupun di kisi. Sektor-sektor memang bercampur di bawah medan, dan percampuran itu fisika (momen magnet), bukan kerusakan.

Syarat gugur yang benar (usulan pengganti):

1. spektrum bergantung pada pilihan gauge (melanggar kovarians); atau
2. medan magnet lemah seragam tidak memberi aras Landau relativistik dengan aras nol (artinya $g\ne2$ atau muatan antar-komponen tak sama); atau
3. besaran IR bergantung pada cara fluks dibagi di dalam muka (cara pengisian), pada orde yang tidak tertekan.

## 4. Pemeriksaan literatur di luar atlas

Satu penelusuran web, untuk memeriksa bahwa fermion Dirac–Kähler memang dapat digandeng ke medan gauge di kisi dan apa akibatnya:

- Dirac–Kähler diskret pada kisi teratur sama dengan aksi *staggered*, yang rutin digandeng ke medan gauge lewat variabel penghubung (S. Catterall, bahan seminar INT 2023).
- Medan Dirac–Kähler dapat didefinisikan pada ruang sembarang; simetri $U(1)$ yang dibangkitkan $\Gamma=(-1)^p$ (padanan $S$ kita) pecah menjadi $Z_4$ oleh anomali gravitasi di dimensi genap, dan $Z_4$ itu melarang suku bilinear (massa). Konsistensi menuntut kelipatan tertentu; di 4D datar hasilnya delapan fermion Dirac atau enam belas Majorana (Butt, Catterall, Pradhan, Toga, arXiv:2101.01026).
- Model cermin Dirac–Kähler minimal yang bebas anomali memberi sektor ringan yang, di limit datar, sama dengan model GUT Pati–Salam (Catterall, arXiv:2311.02487).

Arti bagi kita, dengan hati-hati:

- K-b sejalan dengan praktik baku; tidak ada alasan literatur untuk menduganya gagal pada kisi teratur. Yang baru hanya bentuk sel kita (dekagon, ubin $[10^3]$).
- Suku massa Lema 28, $m(-1)^{\rm derajat}$, persis suku yang dilarang simetri $\Gamma$ di literatur itu. Jadi "mengapa $m$ kecil" punya calon jawaban: simetri, bukan penyetelan. Pemetaan persis ke kasus kita (kompleks 3D + satu proses waktu, 8 komponen) **belum dibuat**.
- Angka 16 dan model Pati–Salam muncul di literatur itu dari syarat anomali. Ini penunjuk untuk U-Ramalan-IR, bukan hasil kita.

*Yang diperiksa: abstrak dan cuplikan hasil penelusuran; makalahnya tidak dibaca penuh.*

## 5. Rancangan uji (usulan; belum dibekukan)

Urutan deduktif: rumusan K-b di §2 adalah pernyataannya; titik gagalnya di §3.

**Gerbang kalibrasi.**

- G1: cincin 1D (padanan model Schwinger bebas): menyisipkan satu kuantum fluks menggeser aras tepat satu langkah (aliran spektral), dan spektrum kembali ke semula.
- G2: kompleks kubik di medan magnet seragam: aras Landau relativistik $E_n=\pm c\sqrt{2nB}$ dan cacah aras nol yang diketahui.

**Ramalan buta pada kompleks $K_4$.**

- P1: spektrum $H_A$ tak berubah oleh transformasi gauge acak (galat $<10^{-10}$).
- P2: $A$ konstan (gauge murni di torus) hanya menggeser $\mathbf q$; satu kerucut bertahan.
- P3: medan magnet lemah seragam (sel-super magnetik): aras $E_n^2\propto nB$ dengan kemiringan yang cocok dengan $c=1$ dan muatan 1, untuk keempat komponen Weyl.
- P4: cacah aras nol per kuantum fluks = 4 cabang kiral (2 kiri + 2 kanan).
- P5: mengganti cara pembagian fluks di muka (rata lawan satu simpul jangkar) mengubah aras Landau hanya pada orde $B^2$.

**Biaya.** Sel-super magnetik pada kisi BCC, 20 orbital per sel; perkiraan beberapa menit di mesin sekarang.

## 6. Keputusan yang diminta

1. Menerima K-b (dengan pembagian fluks rata) sebagai **calon** aturan untuk diuji, dan K-c sebagai alasan dari dalam PSI yang dicatat sebagai inferensi.
2. Mengganti syarat gugur U-Kopling-Materi-Foton dengan tiga butir di §3.

## Batas

- Belum ada hitungan di dokumen ini.
- K-b tidak menentukan besar muatan ($\alpha$ tetap bebas) dan tidak menjelaskan statistik (U-Spin-Statistik).
- Foton di sini medan latar klasik; dinamika foton yang bereaksi balik pada materi belum disentuh.
- Entri atlas yang dipakai sebagian berstatus belum diverifikasi; status itu dicantumkan di tabel §1.

## Rujukan yang dipakai

- Atlas Unifisika (unifisika.hsskab.id), butir: `gauge-principle`, `lattice-field-theory`, `scalar-electrodynamics`, `schwinger-model`, `qed`, `quantum-cellular-automata`, `kaluza-klein-theory`, `idris-dimensi-4-dari-grup-penutup`, `chiral-gauge-theory`, `dirac-sea`, `p-form-electrodynamics`, `noncommutative-standard-model`; diambil 17 Des 2026.
- N. Butt, S. Catterall, A. Pradhan, G. C. Toga, "Anomalies and symmetric mass generation for Kähler–Dirac fermions", arXiv:2101.01026 (abstrak dan ringkasan diperiksa).
- S. Catterall, "Lattice regularization of reduced Kähler–Dirac fermions and connections to chiral fermions", arXiv:2311.02487 (abstrak diperiksa).
- S. Catterall, bahan seminar INT, April 2023 (cuplikan diperiksa).
- Dokumen Project: `PSI_v1.1_Usulan_Revisi_Postulat.md` (Prop. 4, §3c), `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md` (Lema 26–28), `PSI-SIG_Daftar_Utang_ToE_k21.md`.
