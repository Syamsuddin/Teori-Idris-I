## B1a (non-komutativitas-elementer)

### Setup
Aturan-tumbuh-kun (spectral_grow): pada langkah i (i > n0), simpul-baru dilekatkan ke k=4
tetangga-terdekat dari SUATU titik-anchor yang dipilih dari frontier (simpul-berderajat-rendah,
front = argsort(degc)[:max(3, i//50)]), dengan posisi pnew = pos[anchor] + jitter. Simpul (i+1)
lahir SETELAH simpul-i sudah menyumbang ke embedding dan ke daftar-derajat (degc).

### Klaim
Definisikan operasi TUKAR-BERDEKATAN T_i: simulasikan pertumbuhan dengan simpul (i+1) lahir
PADA URUTAN i (memakai frontier/embedding SEBELUM simpul-i eksis), dan simpul-i lahir PADA
URUTAN (i+1) (memakai frontier SETELAH simpul-(i+1)-versi-baru eksis). Hasilnya G' = T_i(G).

KLAIM: untuk pecahan-positif nilai i (bukan semua -- lihat titik-gagal), G' bukan hanya
G-dengan-dua-label-ditukar (yang trivial, sekadar relabeling identik-struktur) tetapi punya
STRUKTUR-GRAF BERBEDA: derajat simpul-simpul di frontier-saat-itu berubah, karena target-
tetangga node-baru dipilih dari k=4-terdekat pada embedding YANG BERBEDA (satu punya i,
satu tidak) -- himpunan k=4-tetangga umumnya BERBEDA di kedua kasus.

### Argumen (elementer, bukan-butuh-teorema-baku)
Anchor untuk simpul (i+1) dipilih dari front(i) = argsort(degc[:i])[:max(3,i//50)] -- himpunan
INI SENDIRI bergantung pada degc[:i], yang MEMUAT kontribusi node-i. Menukar urutan berarti
front untuk (versi-i+1-lahir-duluan) memakai degc[:i] TANPA kontribusi-node-i (karena node-i
belum ada). Karena degc berubah (derajat sejumlah simpul di [:i] berbeda tepat dengan/tanpa
tetangga node-i), TERDAPAT peluang non-nol bahwa front(dengan-i) != front(tanpa-i) sebagai
HIMPUNAN -- yakni anchor-kandidat berbeda, sehingga pnew berbeda, sehingga tetangga-4-terdekat
berbeda, sehingga TEPI-BARU berbeda. Ini BUKAN jaminan-universal (jika node-i tak menyentuh
simpul manapun di dekat batas front, swap tak berpengaruh -- itulah titik-gagal/pecahan-nol).

### Titik-gagal terukur
Fraksi-non-trivial p_swap = P(G' bukan G-relabel-sederhana). Bila p_swap -> 0 dengan N
(mendekati nol pada N besar), non-komutativitas cuma noise-batas-kecil, TIDAK struktural.

## B1b (koneksi ke K_skew, T3/Lemma-KV(c))

### Klaim
K_skew_ij = +1 bila (i<j) & tepi{i,j} ada, berdasarkan urutan-lahir. Bila swap T_i mengubah
TOPOLOGI graf (B1a berlaku), maka K_skew JUGA berubah -- bukan hanya berdasar-definisi
(K_skew memakai urutan-lahir secara langsung) TETAPI karena topologi TEPI itu sendiri berubah,
K_skew(G') != K_skew(G) bahkan setelah re-index. Sebaliknya, bila topologi TAK berubah (swap
trivial), K_skew(G') = K_skew(G) tepat (hanya permutasi indeks i<->i+1, yang merupakan
transposisi ganjil pada K_skew -- baris/kolom i,i+1 ditukar, ini SELALU terjadi terlepas
topologi berubah atau tidak, sehingga uji-korelasi harus memakai INVARIAN dari K_skew
[cth. spektrum |K_skew| atau jejak K_skew^2] yang tak berubah oleh permutasi-indeks-murni,
supaya perubahan yang terdeteksi murni dari perubahan-topologi).

### Titik-gagal
Bila spektrum(K_skew) berubah TANPA topologi berubah (atau sebaliknya) pada >10% sampel,
koneksi B1b gugur -- non-komutativitas-graf dan non-komutativitas-K_skew adalah dua hal
berbeda, bukan satu fenomena.

## Catatan-jujur
Argumen B1a di atas ADALAH pembenaran-kualitatif (mengapa peluang non-nol), BUKAN bukti
kuantitatif fraksi-nya. Bagian kuantitatif (nilai p_swap dan trennya dengan N) adalah
uji-jatuh, bukan teorema -- dilaporkan sebagai hasil-terukur di dokumen final.
