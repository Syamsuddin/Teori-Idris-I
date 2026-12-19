# Driston: entitas dasar Teori Idris I (definisi jalur $K_4$)

*19 Desember 2026, 09:42 WITA. Nama ditetapkan Pak Syams (09:41 WITA) untuk entitas dasar yang ditelaah di `Telaah_Usulan_InformasiEnergi_2026-12-19.md`. Dokumen ini **definisi dan rangkuman**, bukan uji: tidak ada hasil baru, tidak ada entri neraca. Setiap sifat diberi statusnya dan sumbernya. **Dijahit 19 Des 2026 21:11 WITA** (PSI v1.1 §3e, register status klaim, makalah §4.59, neraca v48). ~~Belum dijahit ke dokumen master.~~*

## Abstrak

**Driston** adalah satu sel dari kompleks sel kristal $K_4$ yang dipandang sebagai pembawa satu bit: ia terisi atau kosong. Ada empat jenis (simpul, sisi, muka, ubin) dan 20 Driston per sel satuan. Driston tidak bergerak dan tidak punya energi sendiri. Ruang adalah pola hubungan antar-Driston; waktu adalah detak proses $U_{D2}$ atas mereka; energi adalah laju fase keadaan Driston di bawah proses itu; partikel dan cahaya adalah pola gelombang atas banyak Driston. Sebelum proses berjalan, Driston hanya memuat informasi.

## 1. Definisi

**D1 (benda).** Driston adalah satu orbital kompleks sel $X$ kristal $K_4$: satu $p$-sel, $p\in\{0,1,2,3\}$, beserta satu moda fermion $c_x$, $c_x^\dagger$ dengan $\{c_x,c_y^\dagger\}=\delta_{xy}$.

**D2 (isi).** Ruang keadaan satu Driston adalah $\mathbb C^2$, dengan basis kosong $|0\rangle$ dan terisi $|1\rangle$; okupasi $n_x=c_x^\dagger c_x\in\{0,1\}$. Kapasitasnya **satu bit**. Muatannya terhadap latar netral: $\rho_x=n_x-\tfrac12=\pm\tfrac12$.

**D3 (hubungan).** Dua Driston berhubungan bila selnya berinsiden dan berselisih dimensi satu. Hubungan itu membentuk graf orbital: 84 ikatan per sel satuan.

**D4 (gradasi).** $S_x=(-1)^{p}$: genap untuk simpul dan muka, ganjil untuk sisi dan ubin.

| jenis | sel | per sel satuan | $S$ | tetangga | isi pada vakum Néel (kopling kuat) |
|---|---|---|---|---|---|
| Driston simpul ($v$) | 0-sel | 4 | $+$ | 3 sisi | terisi |
| Driston sisi ($e$) | 1-sel | 6 | $-$ | 2 simpul, 10 muka | kosong |
| Driston muka ($f$) | 2-sel, dekagon | 6 | $+$ | 10 sisi, 2 ubin | terisi |
| Driston ubin ($t$) | 3-sel | 4 | $-$ | 3 muka | kosong |

Jumlah: 20 Driston per sel satuan; $V_{\rm sel}=11{,}314\,\ell^3$, jadi sekitar $1{,}77$ Driston per $\ell^3$.

*Status D1–D4:* definisi. Bahwa Driston berstatistik fermion adalah isi postulat kerja V1 cakupan (a), bukan turunan (utang U-Isi-Vakum, U-Spin-Statistik).

## 2. Apa yang dibangun dari Driston

| besaran fisika | bagaimana ia muncul | status dan sumber |
|---|---|---|
| **ruang** (3 dimensi) | pola insidensi Driston adalah kompleks sel kristal $K_4$, penutup abelian maksimal bibit $K_4$; dimensinya $\beta_1(K_4)=3$ | bersyarat PSI V (Teorema 3+1) |
| **waktu** | satu detak = satu penerapan proses uniter lokal $U_{D2}$ (jalan Szegedy berbobot Hodge pada 84 ikatan) | PSI VI′, VI′-M (postulat) |
| **kecepatan cahaya** | $c=2\sqrt2\,\kappa\,\ell/\tau$, $\kappa=0{,}15858$; sinyal perlu $2{,}23$ detak per sisi; satu kerucut untuk semua sektor | teorema (Lema 21, A31, A32) |
| **energi** | $E=\hbar\varepsilon/\tau$, dengan $\varepsilon$ fase per detak; $\sin(E\tau/2\hbar)=\kappa\sigma$ | teorema (Lema 21–22) |
| **konstanta Planck** | $h$ = aksi satu putaran penuh fase; energi hidup di lingkaran berkeliling $h/\tau$ | teorema (Lema 21) |
| **materi tak bermassa** | delapan moda nol di $\Gamma$ = dua medan Dirac; ini gelombang kolektif Driston, bukan Driston tunggal | bersyarat V1 (A33) |
| **muatan** | kopling K-b; tiap Driston membawa $\pm\tfrac12$ terhadap latar | dipasang, lolos uji (A34, A35) |
| **vakum** | kopling lemah: laut Dirac, tiap Driston terisi rata-rata $\tfrac12$; kopling kuat: Néel (tabel §1) | V1; A37 |

## 3. Dinamika satu Driston dan tetangganya

1. **Driston tidak berpindah.** Yang berpindah adalah isi dan fase. Hamiltonian efektif $h_{\rm eff}$ (dari $-W^\dagger U_{D2}W=e^{-ih}$, basis Löwdin) hanya menghubungkan Driston genap dengan Driston ganjil; unsur diagonalnya nol (Lema 69). Jadi **Driston tunggal tidak punya energi diam**: energi selalu milik hubungan antar-Driston.
2. **Laju tertinggi.** Pengaruh antar-Driston terkurung kerucut Lieb–Robinson (dukungan tegas, Lema 56). Tepi sinyalnya menuju laju $2\kappa$ satuan koordinat per detak, yaitu $c$; ini numerik, tidak buta (C10, Konjektur 57).
3. **Batas energi.** Energi satu-partikel $|E|\le\pi\hbar/\tau=7{,}004\,\hbar c/\ell$ (Lema 58). Pita materi mencapai $3{,}97\,\hbar c/\ell$.
4. **Simetri.** Translasi kisi BCC; 24 rotasi kristal; kiralitas $S$; paritas umum $\mathcal P$ (bintang Hodge × inversi), yang menukar Driston simpul dengan ubin dan sisi dengan muka (Lema 33); konjugasi muatan $C$, yang menukar terisi dengan kosong (Lema 47). Simetri-simetri ini bertahan di waktu diskret (Lema 68–69).

## 4. Informasi dan energi pada Driston

| pernyataan | nilai | status |
|---|---|---|
| kapasitas informasi | 1 bit per Driston; 20 bit per sel | definisi |
| kurs informasi–energi | $\Delta E\,t_\perp\ge h/2$: satu langkah terbedakan per detak menuntut lebar energi $\pi\hbar/\tau$ | teorema (Lema 73; dijahit 19 Des 2026, makalah §4.59) |
| plafon energi rata-rata per Driston | $S_A/20=0{,}982\,\hbar/\tau=2{,}19\,\hbar c/\ell$ | teorema + numerik internal (Lema 59, A39) |
| energi keadaan klasik (tiap Driston pasti terisi atau pasti kosong) di atas vakum | $0{,}491\,\hbar/\tau=1{,}094\,\hbar c/\ell$ per Driston, apa pun susunannya | teorema bersyarat V1 (Lema 74; dijahit 19 Des 2026, makalah §4.59) |
| sesudah proses berjalan | bit yang terbaca setempat terhapus rata-rata waktu (okupasi $\to\tfrac12$); informasi total kekal, pindah ke korelasi | teorema untuk rata-rata waktu (Lema 75; dijahit 19 Des 2026, makalah §4.59). Titik demi titik: bit larut dengan hukum $t^{-1}$ pada simpul dan ubin (Lema 76–78, B42; makalah §4.60) |
| keterjeratan vakum | hukum luas, $\eta=0{,}250$–$0{,}311$ per luas $\ell^2$ | bersyarat V1 (Lema 25, C12) |

**Sebelum dan sesudah waktu.** Tanpa proses, sekumpulan Driston hanyalah pola bit: informasi murni, tanpa energi, karena energi baru terdefinisi lewat $U_{D2}$. Pada detak pertama pola itu sudah membawa energi tertentu (Lema 74) yang sesudahnya kekal. Informasi tidak berubah menjadi energi; energi adalah cara informasi itu berdetak.

**Dalam satuan Planck** (bersyarat hipotesis V1 dan V2, C12: $\ell/\ell_P=1{,}00$–$1{,}11$): satu detak $0{,}45$–$0{,}50\,t_P$; energi keadaan klasik $0{,}99$–$1{,}09\,E_P$ per Driston; kerapatan awal $1{,}27$–$1{,}93\,\rho_P$; plafon $2{,}55$–$3{,}87\,\rho_P$. Kedekatan dengan $1\,E_P$ tidak diklaim sebagai kesamaan.

## 5. Yang bukan Driston, dan batasnya

1. **Driston bukan partikel.** Elektron, foton, atau kuark bukan Driston. Pembacaan langsung pita Driston sebagai partikel yang dikenal sudah gugur (B32, B33). Belum ada calon materi bermuatan yang dikenal di jalur ini.
2. **Foton belum tercakup.** Di bawah cakupan (a), foton adalah medan boson terpisah pada sisi. Bila ia berupa tautan kuantum spin-½ (A40), tiap tautan juga pembawa satu bit, dan hukum Gauss lalu menuntut muatan latar setengah-ganjil pada Driston sisi dan muka (Lema 71). Apakah tautan itu jenis Driston kelima atau benda lain belum diputuskan.
3. **Belum ada gravitasi.** Susunan Driston tetap; kelengkungan dan pemuaian belum diturunkan (U-Pantulan-Idris).
4. **Bergantung pada postulat.** Jenis dan cacah Driston berasal dari PSI V (bibit $K_4$) dan pilihan kompleks sel; statistiknya dari V1; detaknya dari PSI VI′ dan VI′-M; satuannya dari V1 dan V2.
5. **Kurs bergantung rezim.** Angka "satu $E_P$ per Driston" berlaku di kopling lemah. Di kopling kuat keadaan awal yang sama hanya membawa $x^2\Sigma$ per sel (Lema 55).

## 6. Hubungan dengan Driston garis lama

~~Driston = sepasang fungsional entropi (informasi laten $I$ dan energi terungkap $E$) atas spektrum $L_{\rm sym}$, dengan jejak $\sum\lambda=N$ dan postulat-jembatan $H=E_PL_{\rm sym}$~~ *(tersalip untuk jalur $K_4$, 19 Des 2026 09:41 WITA, atas keputusan nama Pak Syams; hasil-hasil lama tetap tercatat sebagai "Driston garis SIG lama" dan tidak dihapus).*

Yang diwarisi: gagasan bahwa informasi laten dan energi terungkap adalah dua wajah satu entitas. Yang berubah: Driston kini benda yang dapat dicacah (20 per sel), dan energi per Driston dihitung dari proses, tidak dipasang lewat postulat-jembatan.

## Sumber

Dokumen Project: `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`, `PSI-SIG_UjiIsiIR_V1_K4_2026-12-17.md`, `PSI-SIG_UjiKoplingKb_K4_2026-12-17.md`, `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md`, `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md`, `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md`, `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md`, `PSI-SIG_UjiFrontLR_D2_2026-12-19.md`, `PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md`, `PSI-SIG_UjiFotonTautan_K4_2026-12-19.md`, `PSI-SIG_UjiCP_D2_2026-12-19.md`, `PSI-SIG_UjiLatarFoton_K4_2026-12-19.md`, `Telaah_Usulan_InformasiEnergi_2026-12-19.md`, `PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md`, `PSI_v1.1_Usulan_Revisi_Postulat.md`.
