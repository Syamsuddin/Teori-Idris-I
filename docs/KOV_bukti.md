## KOV-a (kriteria kovarian) — teorema elementer

### Setup
Aturan-tumbuh sekuensial: N simpul lahir berurutan (rank r=0,1,...,N-1). Tiap simpul-r punya
data-QUENCHED (x_r) ditetapkan di-muka (tak bergantung proses). Aturan-attachment memilih
tetangga simpul-r dari himpunan MASA-LALU P(r). Definisikan operasi TUKAR-BERDEKATAN S_i:
tukar data-quenched (dan rank) simpul rank-(i-1) dan rank-i. G' = S_i(G).

### Klaim (dua-arah)
Aturan KOVARIAN (frac-topo(G,G') = O(1/N) → 0) BILA-DAN-HANYA-BILA attachment(r) bergantung
HANYA pada {data-quenched j : j in P(r)} dengan P(r) = {0,...,r-1} (masa-lalu = prefix-rank),
BUKAN pada agregat-berjalan (state yang diperbarui saat memproses tiap kelahiran).

### Bukti arah-⟸ (no-aggregate ⟹ kovarian)
Misal attachment(r) = f({x_j : j<r}) — fungsi himpunan-titik-masa-lalu saja. Tukar S_i pada
rank (i-1,i):
- rank r < i-1: P(r)={0,...,r-1} TAK memuat i-1,i ⟹ himpunan-titik-masa-lalu identik ⟹
  attachment identik. (edge tak berubah)
- rank r > i: P(r)={0,...,r-1} MEMUAT keduanya i-1,i. Tukar hanya menukar LABEL x_{i-1}↔x_i,
  tapi P(r) sebagai HIMPUNAN-TITIK {x_0,...,x_{r-1}} IDENTIK (set sama, urutan-internal tak
  dipakai oleh f). ⟹ k-NN(x_r) di antara set-sama = tetangga-sama (hingga relabel i-1↔i) ⟹
  edge identik hingga relabel.
- rank r in {i-1,i}: HANYA dua simpul ini yang masa-lalunya berubah (rank i-1 kini punya
  x-lama-i; rank i kini melihat i-1 dengan x-lama-(i-1) di masa-lalunya). Edge mereka berubah.
Total: hanya O(k) edge (milik dua simpul + back-edge) berubah ⟹ frac-topo <= C*k/(2|E|) =
O(1/N). ∎

### Bukti arah-⟹ (aggregate ⟹ non-kovarian, kaskade)
Misal attachment(r) bergantung agregat A_r = g(state-saat-memproses-r), mis. degc (derajat-
kumulatif). Tukar S_i mengubah A_r untuk SEMUA r>i (karena kontribusi rank-(i-1,i) ke agregat
tertukar dan agregat kumulatif). Bila df/dA != 0 pada pecahan-positif r, maka attachment(r)
berubah untuk pecahan-positif r>i ⟹ frac-topo = Theta(1), TAK → 0. Ini persis kun: front=
argsort(degc[:r]) ⟹ RE1-terukur 0,45. ∎

### Konsekuensi konstruktif (KOV-b)
Aturan KOVARIAN eksplisit: quench x_r iid dari ukuran-tetap; attach r ke k-NN(x_r) di antara
{x_j: j<r}. Tak-ada agregat ⟹ arah-⟸ berlaku ⟹ kovarian (frac-topo→0). Ini konstruksi-ADA.

### Batas (KOV-d): kovarian != emergen
Bila x_r dari KOTAK-TETAP R^m, dimensi-spasial = m DIPASANG (bukan emergen). Emergen menuntut
x_r dari SPEKTRUM masa-lalu {j<r} (intrinsik ⟹ tetap kovarian via arah-⟸, karena spektrum
sub-graf-masa-lalu = fungsi set-masa-lalu), TAPI mahal & tak-diuji di sini. Tensi kovarian+
emergen = TERBUKA.
