# KMR1 — bukti manual (ditulis SEBELUM komputasi pada substrat apa pun)

Objek. G_N = graf hasil pertumbuhan pada ukuran N; urutan-lahir i<j (indeks). A ketetanggaan, D derajat,
L = I - D^{-1/2} A D^{-1/2}. K_ij = +1 bila i~j dan i lahir lebih dulu, -1 bila j lebih dulu (K = -K^T).
K_n = D^{-1/2} K D^{-1/2}.  H(eps) = L + i eps K_n.
Entri sisi: H_ij = -(1 - i eps K_ij)/sqrt(d_i d_j), sehingga arg(-H_ij) = -K_ij arctan(eps):
SETIAP sisi berorientasi-lahir membawa fase seragam arctan(eps). eps = satu angka kemiringan (KMR0).

## Lema KMR1-a (simetri eksak) [TERBUKTI-di-sini, elementer]
(a1) spec H(eps) di [-eps, 2+eps].
   Bukti: untuk matriks M sembarang, |Mx| <= |M||x| per-entri, jadi ||M|| <= || |M| ||.
   |K_n| = D^{-1/2} A D^{-1/2} berspektrum di [-1,1], maka ||K_n|| <= 1; spec L di [0,2]; ketaksamaan Weyl.
(a2) H(-eps) = konjugat-kompleks H(eps), karena L dan K_n real. Matriks Hermitian dan konjugatnya
   berspektrum SAMA. Maka setiap statistik spektral S[spec H(eps)] GENAP dalam eps:
   statistik spektrum BUTA terhadap tanda kemiringan (bukan hasil uji — teorema).
(a3) Sumur real diagonal W di tiga situs S, E real di luar spec H_BB:
   M(eps) = H_SS - H_SB (H_BB - E)^{-1} H_BS memenuhi M(-eps) = konj M(eps).
   Vektor-eigen konj M = konj vektor-eigen M (nilai-eigen sama), jadi V(-eps) = konj V(eps) hingga
   rephasing diagonal yang tak mengubah kuartet V00 V11 V01* V10*. Karena J = Im(kuartet):
   J(-eps) = -J(eps).  J(0) = 0 (M real-simetrik => V real-ortogonal => kuartet real).
   n = 2: uniteritas V00 V10* + V01 V11* = 0 => V00 V11 V01* V10* = -|V00|^2 |V10|^2 real => J = 0 untuk semua eps.

## Lema KMR1-b (respons linear pada N tetap) [TERBUKTI-di-sini]
Ekspansi Schur: M_s(eps) = S_s + i eps A_s + O(eps^2), S_s real-simetrik, A_s real-antisimetrik
   (suku orde-1: A_s = K_SS - K_SB G0 L_BS - L_SB G0 K_BS + L_SB G0 K_BB G0 L_BS dengan G0 = (L_BB - E)^{-1}
   real-simetrik, dari G(eps) = G0 - i eps G0 K_BB G0 + O(eps^2); transpos K_SB G0 L_BS = -L_SB G0 K_BS karena
   K_BS = -K_SB^T, dan L_SB G0 K_BB G0 L_BS antisimetrik karena K_BB antisimetrik; suku orde-2 real-simetrik).
C0 = [S_u, S_d] real-antisimetrik 3x3 => det C0 = 0. Dengan c vektor-aksial C0, adj(C0) = c c^T.
C1 = [S_u, A_d] + [A_u, S_d] real-SIMETRIK. det[M_u, M_d] = i eps c^T C1 c + O(eps^3)
   (hanya pangkat ganjil: det komutator dua Hermitian 3x3 imajiner-murni, dan ganjil menurut (a3)).
Identitas Jarlskog: det[M_u, M_d] = 2 i J Pi_u Pi_d (Pi_s = hasil-kali selisih nilai-eigen; tanda menurut urutan).
=> J(eps) = a1 eps + O(eps^3), a1 = c^T C1 c / (2 Pi_u Pi_d), generik tak-nol.
Konsekuensi: pada SATU graf tetap, J selalu "mengingat" eps kecil. Pertanyaan memori di bawah pertumbuhan
tereduksi menjadi: apakah a1(N) tetap hingga-tak-nol dan koheren, dan apakah rentang linearnya bertahan.

## Lema KMR1-c (dua skala; mekanisme kontras) [BERSYARAT]
(c1) Spektrum. [DIWARISI Pandey-Mehta, hipotesis diverifikasi lewat data: eksponen p diukur]
   Statistik jarak-tingkat bergantung pada eps hanya lewat Lambda = (eps/eps_c(N))^2, eps_c ~ N^{-p}.
   [ASUMSI, bentuk krosover 2x2] di sisi GUE: <r> - r_GUE ~ -kappa/Lambda.
   Maka d<r>/d ln eps = 2 kappa/Lambda ~ eps^{-2} N^{-2p}. Derau per-realisasi sigma_r ~ N^{-1/2}.
   Resolusi R_r = sigma_r/|d<r>/d ln eps| ~ eps^2 N^{2p - 1/2}.
   => statistik spektrum MELUPAKAN eps (R_r tumbuh) BILA DAN HANYA BILA p > 1/4.
   Ini lomba antara kecepatan krosover dan kecepatan derau menyusut — bukan kepastian.
(c2) J. Skala pembanding J adalah selisih tingkat-cacat (sumur), yang HINGGA dan tak bergantung N.
   [DIWARISI Combes-Thomas] Bila E berjarak delta > 0 dari spec H_BB seragam dalam N (dijamin (a1) untuk E < -eps_max)
   maka |G_xy(E)| <= C exp(-mu d(x,y)); sumbangan wilayah sejauh R dari sumur O(exp(-2 mu R)).
   BILA lingkungan-sumur membeku saat N tumbuh, M(eps; G_N) konvergen => J(eps; G_N) konvergen => R_J konvergen:
   tak ada lupa. Ini berlaku EKSAK pada keluarga ekspansi (interior membeku setelah muka-tumbuh lewat).
   Pada akresi (kun) dan penghalusan-dengan-flip (sphere) syarat membeku GAGAL; hasil tak dijamin.

## Heuristik pengenceran (D) [ARGUMEN, bukan bukti]
Fase lintasan = -arctan(eps) x (kemajuan bersih = jumlah K sepanjang lintasan).
Lintasan-2 a-s-b dengan s lebih MUDA dari keduanya (V) atau lebih TUA dari keduanya (Lambda): kemajuan bersih 0 => amplitudo real.
Hanya s yang lahir DI ANTARA a dan b membawa fase +-2 arctan(eps).
Pertumbuhan hanya menambah simpul yang lebih muda dari semua yang ada => semua lintasan-2 BARU antar-sumur lama berbentuk V (bebas-fase).
Pada akresi, sumur lama terus mendapat tetangga baru => bagian pembawa-fase dari kopling efektif terencerkan
=> |J|/eps menurun dengan N (jejak memudar), sementara J ~ eps tetap (memori ruang-log bisa utuh).
Ini PREDIKSI-AGEN yang dapat gagal, bukan bagian lema.
