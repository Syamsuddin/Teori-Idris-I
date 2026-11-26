## B1 — draf pernyataan (jembatan aturan-tumbuh-PSI -> H3(Z))

### Objek
Aturan-tumbuh-kun: simpul baru i lahir dekat frontier-koordinasi-terendah, disambung
ke k=4 tetangga-terdekat (embedding-Laplacian saat-lahir), re-embed periodik.
Dua "gerak dasar" identifiable dari konstruksi:
  - G_ruang: pergeseran posisi-embedding (menentukan KE MANA simpul baru nempel — arah geometris)
  - G_waktu: increment urutan-lahir (menentukan urutan pemasangan tepi — arah proses,
    ini yang menjadi basis K_skew di T3/Lema-KV kategori-B)

### Klaim-target (B1, BERAT)
Ada peta phi: (langkah-tumbuh-PSI) -> (kata-generator H3(Z)) sedemikian sehingga
G_ruang <-> x/y (dua generator abelian) dan G_waktu, ketika TIDAK KOMUT dengan G_ruang
(injeksi tepi bergantung-urutan pada frontier yang sudah berubah oleh langkah sebelumnya),
berperan sebagai z=[x,y] (komutator) -- BUKAN generator ketiga yang independen.

### Titik-gagal eksplisit (WAJIB sebelum bukti)
1. G_ruang di kun bukan Z^2 (embedding-Laplacian 4-dimensi, bukan 2-dimensi) -- H3(Z)
   generator-ruang HANYA 2. Maka B1 literal ke H3(Z)-standar SALAH-BENTUK; kandidat
   yang benar adalah grup Heisenberg BERPANGKAT-LEBIH-TINGGI H_{2n+1}(Z) dengan n
   generator-ruang berpasangan + SATU pusat, ATAU produk beberapa H3 (satu per pasangan
   koordinat) -- BUTUH derivasi terpisah, bukan diasumsikan.
2. Non-komutativitas di kun bersifat PROSES-DEPENDEN (bergantung riwayat-frontier),
   bukan aljabar-tetap seperti H3(Z) (komutator [x,y]=z konstan, tak bergantung posisi).
   Klaim B1 HANYA bisa didirikan sebagai HAMPIRAN mesoskala (limit ukuran-besar,
   riwayat-lokal "rata-rata"), bukan identitas eksak per-langkah.
3. Jika uji-anisotropi (pemandu, prereg 091d7f26) TIDAK menunjukkan sinyal apapun
   pada graf-kausal riil, itu argumen (bukan bukti) bahwa mekanisme non-komutatif
   PSI tidak menghasilkan pemisahan arah seperti H3(Z) -- B1 akan dinyatakan
   TERBUKA-TANPA-DUKUNGAN, bukan dipaksakan.

### Status: PERNYATAAN-AWAL, BUKAN LEMA
Ketiga titik-gagal di atas menunjukkan B1 sebagaimana dirumuskan di dosir asli
("kuasi-isometri literal ke H3(Z)") kemungkinan besar SALAH-BENTUK karena
dimensi-ruang kun (4) tak cocok dengan H3(Z) (2 generator-ruang). Opsi yang lebih
jujur: B1' -- klaim LEBIH LEMAH bahwa aturan-tumbuh PSI menghasilkan struktur
"3-ruang + 1-proses-tak-komut" dengan skala anomali pada arah-proses, TANPA
mengklaim grup spesifik H3(Z). Ini didiskusikan di bagian vonis.

### Temuan-tambahan (dari uji-pemandu, sebelum bukti B1 ditulis)
1. Objek RUTE-D (sprinkling causal-diamond) TERBUKTI salah-target untuk uji-anisotropi:
   ia padat dan berukuran-tetap, diameter tak-berarah 2-3 pada N=500-4000 -- tak ada
   rezim-pertumbuhan. Pra-registrasi 091d7f26 dibekukan-mati, diganti prereg pada kun
   (4e5fdc35).
2. Objek kun (spectral_grow) sendiri TERNYATA small-world: diameter tak-berarah TETAP
   di 8 dari N=1000 sampai N=8000 (tak tumbuh dengan N, berlawanan dengan H3(Z) yang
   diameter~N^(1/4)). Jendela radius-guna hanya r~2-7, terlalu sempit untuk fit-eksponen
   yang andal (konsisten dengan T6: kun berada di "zona-abu" T6c, sub-ekstensif tapi
   super-logaritmik).
Konsekuensi: uji-anisotropi pada kun BERISIKO tak-berdaya secara struktural, sama
seperti pelajaran §4.41f (lever harus >> derau) dan T8 (rasio lever/derau harus dihitung
SEBELUM tangga penuh). Lihat vonis pada dokumen final untuk apakah data yang terkumpul
tetap informatif meski jendelanya sempit.
