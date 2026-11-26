# CLIF -- bukti manual (ditulis SEBELUM verifikasi mesin)

Notasi: V = ruang-vektor real dim n dengan bentuk-kuadratik non-degenerat bersignature (p,q),
p+q=n. Cl(p,q) = aljabar Clifford real; generator g_1..g_n dengan g_a g_b + g_b g_a = 2 eta_ab,
eta = diag(+1 x p, -1 x q). Cl^0 = subaljabar-GENAP (span-real produk berjumlah-genap generator).
omega = g_1 g_2 ... g_n = pseudoskalar.

Status hipotesis:
  [H-lit-1] Cl(p,q) non-degenerat adalah SEMISIMPLE.            [DIWARISI-literatur]
  [H-lit-2] Wedderburn: aljabar simple dim-hingga atas C
            adalah M_k(C).                                       [DIWARISI-literatur]
  [P1] aljabar-substrat PSI isomorfik M_2(C) = C (x) H.           [TERBUKA]
  [P2] realisasi via subaljabar-GENAP (bukan Cl penuh).           [ASUMSI-bermotivasi]

## Langkah 1 -- dimensi (elementer)

Basis Cl(p,q) = {produk g_{a1}...g_{ak}, a1<...<ak} berukuran 2^n; basis Cl^0 = suku
berderajat genap, cacahnya sum_{k genap} C(n,k) = 2^(n-1).
  dim_R Cl(p,q) = 2^n ,      dim_R Cl^0(p,q) = 2^(n-1).
Karena dim_R M_2(C) = 8:
  rute-genap  : 2^(n-1) = 8  =>  n = 4   (TEPAT satu nilai)
  rute-penuh  : 2^n     = 8  =>  n = 3   (TEPAT satu nilai)
Ini menutup semua n lain TANPA menghitung tipe-aljabar. QED-1.

## Langkah 2 -- omega sentral di Cl^0 bila n genap

Untuk generator tunggal g_a: memindahkan g_a melewati omega menukar posisi dengan (n-1)
generator lain, jadi g_a omega = (-1)^(n-1) omega g_a.
  n genap  => g_a omega = -omega g_a  (omega ANTI-komut dgn tiap generator)
  n ganjil => g_a omega = +omega g_a  (omega komut dgn tiap generator; sentral di Cl PENUH)
Elemen Cl^0 adalah produk berjumlah-GENAP generator; tiap generator memberi satu faktor (-1),
maka untuk n genap: x omega = (+1) omega x untuk semua x in Cl^0.
  => n genap: omega SENTRAL di Cl^0 (tapi bukan di Cl penuh).
  => n ganjil: omega ganjil-derajat, TIDAK di Cl^0 sama sekali -- pusat Cl^0 harus dicari lain.
Untuk n=4 (kasus kita): omega in Cl^0 dan sentral. QED-2.

## Langkah 3 -- kuadrat pseudoskalar

omega^2 = g_1...g_n g_1...g_n. Membalik urutan blok kedua butuh n(n-1)/2 transposisi
(tiap pasangan sekali), memberi faktor (-1)^(n(n-1)/2); lalu tiap g_a^2 = eta_aa memberi
(+1)^p (-1)^q. Maka
  omega^2 = (-1)^(n(n-1)/2) (-1)^q .
Untuk n=4: n(n-1)/2 = 6, (-1)^6 = +1, sehingga
  omega^2 = (-1)^q .
  q ganjil  => omega^2 = -1
  q genap   => omega^2 = +1
QED-3.

## Langkah 4 -- pusat Cl^0 pada n=4, dan dikotomi simple / dua-blok

Untuk n=4, pusat Z(Cl^0) memuat span-real {1, omega} (Langkah 2). Dua kasus:

(a) omega^2 = -1  (q ganjil, yaitu q in {1,3} pada n=4):
    R[omega] = R + R omega dengan omega^2 = -1  ==>  Z isomorfik C (sebuah LAPANGAN).
    Lapangan tak punya idempoten selain 0 dan 1. Dengan [H-lit-1] (semisimple),
    Cl^0 = jumlah-langsung aljabar-simple; tiap komponen berkorespondensi dgn idempoten-pusat
    primitif. Karena Z isomorfik C tak punya idempoten non-trivial, komponennya TUNGGAL
    ==> Cl^0 SIMPLE, dengan pusat C.
    Maka Cl^0 adalah aljabar simple atas C berdimensi dim_C = 8/2 = 4; dengan [H-lit-2],
    Cl^0 isomorfik M_k(C) dengan k^2 = 4, yaitu k = 2:
        Cl^0(p,q) isomorfik M_2(C)  untuk (p,q) = (3,1) dan (1,3).

(b) omega^2 = +1  (q genap, yaitu q in {0,2,4} pada n=4):
    e_+ = (1+omega)/2 dan e_- = (1-omega)/2 memenuhi e_+^2 = e_+, e_-^2 = e_-,
    e_+ e_- = (1-omega^2)/4 = 0, e_+ + e_- = 1, dan keduanya SENTRAL (Langkah 2).
    Maka Cl^0 = e_+ Cl^0  (+)  e_- Cl^0 -- DUA-BLOK, masing-masing dim 4.
    Pusatnya isomorfik R (+) R, bukan C ==> TIDAK isomorfik M_2(C) (yang simple).
        (p,q) = (4,0), (2,2), (0,4) semuanya GUGUR.
QED-4.

## Langkah 5 -- CLIF-a (klasifikasi, tanpa syarat)

Gabungan Langkah 1 + 4:
  { (p,q) : Cl^0(p,q) isomorfik M_2(C) } = { (3,1), (1,3) }
dan keduanya adalah signature LORENTZIAN dengan n = 4 (satu arah bertanda berbeda dari tiga
lainnya; (3,1) dan (1,3) hanya berbeda konvensi tanda global). QED-5.

## Langkah 6 -- CLIF-b (rute-penuh; koreksi-lingkup)

Rute-penuh: dim memberi n = 3 (Langkah 1). Klasifikasi Cl(p,q) via p-q mod 8 [DIWARISI, kelas
M(C) untuk p-q = 3, 7 mod 8]:
  (3,0): p-q = 3         -> kelas M(C), dim 8 -> M_2(C)     LOLOS
  (2,1): p-q = 1         -> kelas M(R)(+)M(R)               gugur
  (1,2): p-q = -1 = 7    -> kelas M(C), dim 8 -> M_2(C)     LOLOS
  (0,3): p-q = -3 = 5    -> kelas M(H)(+)M(H)               gugur
Maka { (p,q) : Cl(p,q) isomorfik M_2(C) } = { (3,0), (1,2) }: yaitu 3D-Euclidean ATAU
2+1-Lorentzian. Ini REALISASI-BERSAING yang sah, sehingga kesimpulan "3+1" TIDAK dapat
dinyatakan tanpa P2. Dicatat, tidak disembunyikan. QED-6.

Catatan-penting (bukan pembelaan): Cl(3,0) isomorfik M_2(C) adalah "aljabar Pauli", dan dalam
formalisme paravektor (algebra of physical space) ia justru DIPAKAI untuk mendeskripsikan
ruang-waktu 3+1 -- jadi rute-penuh tidak menunjuk fisika yang bertentangan, tetapi ia
tetap realisasi-berbeda dan wajib disebut.

## Langkah 7 -- CLIF-c (lema-BERSYARAT)

JIKA [P1] substrat isomorfik M_2(C) DAN [P2] realisasi via subaljabar-genap Cl^0 dari ruang
kuadratik non-degenerat, MAKA menurut Langkah 5: n = 4 dan signature Lorentzian 3+1 -- keduanya
terpaksa, tanpa kebebasan-parameter.
Motivasi P2 (argumen, BUKAN bukti): objek-orientasi yang program ini punya, K_skew, ANTISIMETRIK;
objek antisimetrik berjenis BIVEKTOR; bivektor membangkitkan tepat Cl^0, tempat Spin(p,q) hidup.
Batas: ini menjadikan P2 masuk-akal, tidak terbukti.
Karena P1 [TERBUKA] dan P2 [ASUMSI], hasilnya WAJIB disebut LEMA-BERSYARAT (aturan protokol).
QED-7 (bersyarat).

## Yang TIDAK dibuktikan di sini
- P1 tidak diturunkan dari postulat-informasi (ia inferensi dari keharusan grup-gauge SM =
  masukan empiris).
- Tak ada dinamika: lema memilih signature, bukan persamaan-medan.
- Tak ada hubungan ke capaian-4/4 HC-M (yang berada di lapis graf, bukan aljabar).
