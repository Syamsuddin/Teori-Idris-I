## EMG-a (kovarian-by-induction) -- argumen

### Klaim
Konstruksi EMG (posisi dari spektrum masa-lalu + kuantil-quenched + kerucut-self-scaling +
k_in-nearest-tau + mutual-prune) adalah KOVARIAN dalam arti KOV-a: attachment(r) = fungsi
HANYA dari data-quenched masa-lalu {(t_j, u_j) : j < r}.

### Argumen (induksi atas rank)
Basis: benih K_{n0} tetap (tak bergantung urutan). Langkah: andaikan G_{r-1} = F({data-quenched
j<r-1}) -- fungsi-murni himpunan-data-masa-lalu. Maka:
1. Embedding-spektral L_sym(G_{r-1}) = fungsi G_{r-1} = fungsi data-quenched masa-lalu.
   (Jadwal refresh-5 = fungsi rank; rank = data-quenched; tukar-berdekatan menggeser <=1 titik
   refresh => efek O(1) edge, tak mengubah kelas O(1/N).)
2. Posisi-transien r: kuantil-per-koordinat(embedding, u_r) -- u_r quenched, embedding fungsi
   masa-lalu. => fungsi data-quenched.
3. c_eff = kuantil-0,3 atas {rho_j} -- statistik himpunan-masa-lalu (BUKAN agregat-proses spt
   degc: degc bergantung URUTAN-pemrosesan edge; kuantil-atas-himpunan tak). => fungsi
   data-quenched.
4. k_in-nearest-tau: rank-tau atas himpunan-masa-lalu => fungsi data-quenched.
5. Mutual-prune di graf-final: rank dua-arah atas himpunan-kandidat => fungsi data-quenched.
Maka G_r = F'({data-quenched j<=r}). QED (bersyarat butir-1 jadwal-refresh, efek O(1/N)).

### Yang TIDAK diklaim
- Kestabilan-numerik eigsh (sign-flip antar-refresh): tiap peristiwa-attachment memakai SATU
  snapshot-embedding koheren, jadi sign-flip antar-refresh tak mengubah keputusan di-dalam
  satu snapshot; antar-snapshot ia setara re-parametrisasi gauge posisi. Dicatat, tak dibuktikan
  bebas-efek.
- Emergensi: EMG-a hanya menjamin KOVARIAN; dimensi memilih-diri atau tidak = uji-jatuh EMG1.

## Jebakan-estimator yang ditangkal di-muka
Vektor-eigen unit-norm => varians tiap koordinat = 1/n identik => participation-ratio = m_budget
SELALU (sirkular-by-construction). Penangkal: skala-difusi x_k = v_k/sqrt(lambda_k) => varians
per-mode 1/(n lambda_k) berbeda => d_PR = (sum 1/lambda)^2 / sum(1/lambda^2) = ukuran berapa
banyak mode-lunak yang nyata. Validitas HARUS lolos kontrol s=2-vs-s=3 dulu.
