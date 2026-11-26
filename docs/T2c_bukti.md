## T2c_a (dikotomi-representasi) -- teorema aljabar-representasi standar

### Setup
Aut(G) bertindak pada R^V lewat representasi-permutasi rho: g |-> P_g (matriks-permutasi).
Karena g automorfisme, A P_g = P_g A dan D P_g = P_g D (permutasi mempertahankan derajat dan
ketetanggaan by definisi-automorfisme). Maka L_sym = I - D^{-1/2}AD^{-1/2} JUGA komut dengan
P_g untuk semua g in Aut(G): L_sym P_g = P_g L_sym.

### Klaim (Schur, standar)
R^V terurai (Maschke/Peter-Weyl-hingga) jadi jumlah-langsung isotypic-component:
R^V = OPLUS_rho (V_rho tensor Hom_G(rho, R^V))
untuk tiap irrep-ireducibel rho dari Aut(G) (grup-hingga), dengan V_rho ruang-representasi
irrep rho (dimensi d_rho), dan faktor-Hom adalah "ruang-multiplisitas" berdimensi m_rho (berapa
kali rho muncul).

Karena L_sym komut dengan aksi-grup, oleh Lemma-Schur, L_sym bertindak sebagai
  L_sym |_{V_rho tensor Hom} = Id_{V_rho} tensor M_rho
untuk suatu operator M_rho pada ruang-multiplisitas (dimensi m_rho x m_rho). Mendiagonalkan
M_rho memberi m_rho eigenvector-eigenvector pada faktor-Hom, dan TIAP satu di antaranya, saat
di-tensor-kan dengan V_rho (dimensi d_rho), memberi SATU eigenvalue L_sym dengan multiplisitas
TEPAT d_rho (bukan kelipatan sembarang -- tepat d_rho per eigenvector-M_rho, jadi total
kelipatan-d_rho bila beberapa eigenvector-M_rho kebetulan berbagi eigenvalue yang sama).

### Konsekuensi (yang dipakai)
Bila rho MUNCUL (m_rho >= 1) dan d_rho > 1 (irrep-nontrivial-dimensi-tinggi), maka SETIAP
eigenvalue-L_sym yang berasal dari blok-rho punya multiplisitas >= d_rho -- SUMBER DEGENERASI
YANG SECARA STRUKTURAL BERBEDA dari kembar-T2a (yang HANYA melibatkan aksi grup-simetrik S_m
dilihat sebagai PERMUTASI-KOORDINAT LANGSUNG dalam basis e_v, bukan lewat dekomposisi-irrep;
buktinya T2a konstruktif-langsung tanpa perlu representasi-grup penuh).

### Titik penting: mengapa kembar TIDAK butuh mesin ini
Untuk kelas-kembar ukuran-m, subgrup S_m bertindak dengan PERMUTASI-KOORDINAT pada m simpul.
Representasi-permutasi S_m terurai: representasi-trivial (dim 1) + representasi-standar (dim
m-1, IREDUSIBEL untuk m>=2). Representasi-standar berdimensi (m-1) > 1 untuk m>=3 -- SECARA
FORMAL ini adalah kasus d_rho>1! Tapi bukti T2a tidak butuh Schur karena eigenvalue pada seluruh
subspace-standar itu KONSTAN (semua vektor e_vi - e_vj punya eigenvalue SAMA, 1 untuk kembar-
lepas) -- bukti konstruktif langsung lebih sederhana dan lebih kuat (memberi eigenvector
eksplisit, bukan hanya jaminan-multiplisitas). T2c_a MELENGKAPI T2a untuk kasus di mana TIDAK
ada struktur-kembar (identik-neighbor-set) tapi TETAP ada automorfisme-nontrivial derajat-lebih-
tinggi -- misalnya rotasi-lattice yang bukan transposisi sederhana.

## T2c_b (korolari-falsifiabel untuk kun) -- uji-jatuh murni

### Klaim
|Aut(kun_N)| = produk_k(m_k!) TEPAT (subgrup-kembar SAJA), untuk N kecil-menengah yang diuji.

### Metode-uji
(1) Deteksi kelas-kembar via hash-baris-adjacency (identik dengan T2a).
(2) Hitung |Aut(G)| EKSAK via pencarian-isomorfisme-diri (networkx GraphMatcher pada G vs G),
    valid untuk N kecil (<=150) karena pencarian NP-hard-worst-case tapi PRAKTIS-cepat pada
    graf-sparse-generik (kun, k=4).
(3) Rasio = |Aut(G)| / produk(m_k!). Rasio=1 exact -> tak ada automorfisme di luar kembar.

### Kontrol
Kisi/torus kecil: grup-titik+translasi memberi |Aut| >> produk-kembar (biasanya TANPA kembar
sama sekali pada torus reguler-node-transitif, m_k=1 semua -> produk=1, sehingga |Aut|>1 LANGSUNG
menunjukkan automorfisme-non-kembar). Erdos-Renyi acak-padat: harapan |Aut|~1 (graf generik
hampir-selalu asimetrik untuk N besar, tapi utk N kecil bisa >1 secara kebetulan -- dilaporkan
apa-adanya, bukan dipaksa).
