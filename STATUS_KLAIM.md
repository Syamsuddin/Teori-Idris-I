# Register status klaim — Teori Idris I

*Per 2 Desember 2026, neraca v37 ([`docs/PSI-SIG_Daftar_Falsifikasi.md`](docs/PSI-SIG_Daftar_Falsifikasi.md)). Halaman
ini menjawab satu pertanyaan untuk setiap klaim utama: sudah terbukti, bergantung pada postulat yang belum diturunkan,
hanya sifat graf buatan program sendiri, sudah berhadapan dengan data, atau gugur. Status diambil mekanis dari kolom
status neraca. Jenis bukti adalah penilaian agen (audit 2 November 2026) dan dapat dibantah per entri.*

## Lima golongan

| golongan | arti |
|---|---|
| **teorema** | identitas matematis, hasil yang diimpor dari literatur, atau benar menurut konstruksi; tak dapat gagal pada graf mana pun yang memenuhi definisinya |
| **bersyarat pada PSI V** | terbukti bila postulat "yang bertahan adalah semua dan hanya arus bersih" diterima; postulat itu belum diturunkan |
| **numerik internal** | sifat terukur graf yang dibangun program sendiri; belum dibandingkan dengan alam |
| **dibandingkan dengan data** | berhadapan dengan pengamatan eksternal; hasilnya ditulis di kolom keterangan |
| **gugur atau dicabut** | ditolak uji program sendiri atau data (gugur), atau ditarik karena masukannya gugur atau targetnya terpasang (dicabut) |

## Klaim utama yang beredar di arsip

| klaim | tertulis di | golongan | keterangan |
|---|---|---|---|
| Ruang-waktu empat dimensi muncul dari graf informasi (garis SIG lama) | makalah-master pilar #1 (C4); papan skor | gugur atau dicabut | no-go A25 untuk fungsional statik; B19, B20, A27 gugur; A28 dicabut karena dimensi 4 tertulis di aksinya; $\mathbb{D}$ gugur (A8). Uji persaingan dimensi tanpa target terpasang belum pernah dijalankan |
| Tiga dimensi ruang dari bibit $K_4$ | [makalah PSI v1.0](makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf) | bersyarat pada PSI V | lantai $\beta_1\geq3$ adalah teorema dari PSI III; $K_4$ unik di bawah PSI III–IV. Angka 3 ditanggung PSI V: menyimpan lebih sedikit arus memberi dimensi 0, 1, atau 2 |
| Waktu dan panah waktu | makalah PSI v1.0 (PSI VI); makalah *Sintesis Terpadu* | gugur | pembawa difusif tidak memberi urutan kausal manifold (B23); panah "dari pertumbuhan" tautologis (B25); D7 belum diuji |
| Konstanta Idris $\mathbb{D}=0{,}035$ dan $n_s=5-d_s$ | makalah-master §3.2c, §4.31 | gugur | A8 gugur pada $7{,}9\sigma$; C1 kini dilema, kedua cabangnya tertolak data |
| Energi gelap $w=-1+\mathbb{D}/3$ | makalah-master §4.31 | dicabut | A7: dengan $\mathbb{D}=0$ hasilnya $w=-1$, sama dengan ΛCDM |
| "Persamaan Einstein dari informasi" | judul R3j di [`TIME_LINE.md`](TIME_LINE.md); A4 | numerik internal | relasi $\delta U=T\delta S$ pada satu aliran Ricci (A4), bukan derivasi persamaan Einstein |
| Graviton tak bermassa; penyatuan GR–QM | C6; [`graviton_massless.png`](figur/graviton_massless.png) | numerik internal (diturunkan) | probe U-R5++c buta helisitas dan kontrol skalarnya merambat setara; dua polarisasi $\pm2$ belum ditunjukkan |
| $SU(3)\times SU(2)\times U(1)$, anomali batal, $\sin^2\theta_W=3/8$ | A9, A18, A22, A23 | teorema | struktur grup dan nilai $3/8$ dikenal sejak 1974; gugus gauge dipilih, bukan diturunkan dari PSI |
| 16 fermion per generasi | A17 | teorema (konstruksi) | $\sum_pb_p=2^4$ untuk torus-4 yang dipilih |
| Tiga generasi | B9, B10, B14, B15; C3 | gugur; satu rute aktif | empat rute turunan cacah 3 gugur; rute Jarlskog (C3) masih aktif-berisiko |
| Relasi Koide $Q=2/3$ | A13 | dibandingkan dengan data | $Q=2/3$ adalah identitas parametrisasi $Z_3$ dan relasinya dikenal sejak 1981; sudut $\delta$ difit |
| Batas Tsirelson $S\leq2\sqrt2$ | A1 | teorema | uji konsistensi implementasi, bukan derivasi mekanika kuantum |
| Dispersi foton GRB | A2 | dibandingkan dengan data | tunda linear yang diramalkan ($1{,}16$ s) tidak teramati ($0{,}83$ s); sisa kuadratik $6{,}5\times10^{-18}$ s di bawah ambang deteksi |
| Pelanggaran Lorentz kristal $K_4$ | D13; [dosir](docs/PSI-SIG_LIV_K4_Ramalan.md) | dibandingkan dengan data (bersyarat) | birefringen GRB menuntut $\ell\leq2{,}5\times10^{-15}\ell_P$ pada arah terburuk; belum dapat gagal sebelum $\ell$ diturunkan |
| "Delapan landasan-teorema" | papan skor [`toe_scorecard.png`](figur/toe_scorecard.png) | — | papan skor tidak diturunkan dari neraca dan tidak boleh dikutip sebagai bukti |
| *Theory of Everything* | subjudul buku [`Teori-Idris.pdf`](makalah/Teori-Idris.pdf) | — | menurut tinjauan 27 Oktober 2026, belum ada entri hidup yang sekaligus berhadapan dengan data, memberi angka tanpa parameter bebas, dan belum gugur |

## Ke-24 entri lolos menurut jenis bukti

- **Teorema atau benar menurut konstruksi (14):** A1 (batas Tsirelson); A3 ($V^2+D^2=1$); A9 (struktur gauge Model Standar); A10 (Heisenberg $\hbar/2$ di IR); A11 (struktur-$\delta$ kanonik 4D); A12 (keharusan tiga syarat Sakharov); A14 (keajaiban-$\sqrt2$ Koide); A15 (fase antar-generasi $2\pi/3$); A16 ($J=0$ eksak bila $g=0$); A17 (16 fermion per generasi); A18 (pembatalan anomali dari dualitas Hodge); A22 ($\sum Y$ tahan proyeksi kiral); A23 (spinor SO(10), $\sin^2\theta_W=3/8$); A25 (no-go fungsional statik).
- **Numerik internal (8):** A4 (Jacobson $\delta U=T\delta S$); A5 ($c$ universal (Lieb–Robinson)); A6 (dispersi mode Dirac); A19 (satu cacat = satu kiralitas); A20 (Weyl kiral dari domain wall); A21 (kiral netto dari cacat tak setara); A24 (cacat = keadaan terikat spektral); A26 (aksi BD menekan fase KR).
- **Dibandingkan dengan data (2):** A2 (dispersi GRB); A13 (relasi Koide).

Pada audit 2 November, golongan ketiga juga memuat A7 dan A8. Di v37, A7 dicabut dan A8 gugur. Ke-24 entri ini
semuanya pertama kali tercatat lolos sebelum pra-registrasi pertama (30 Juli 2026), dan tak satu pun berupa ramalan baru
yang dikonfirmasi pengamatan.

Kelas lain di v37: 27 gugur, 2 dicabut, 9 aktif-berisiko, 12 belum diuji, 1 sebagian diuji.

## Cara memperbarui

Setiap kali neraca berubah, perbarui register ini dalam komit yang sama. Penggolongan yang dibantah ditulis ulang
beserta alasannya, bukan dihapus diam-diam.
