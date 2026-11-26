## KP1-a — Norma Idrisy positif-definit, dan <N>=0 <=> W di Stab(J)  [ditulis SEBELUM komputasi]

### Langkah 1: g_v = -Omega J_v OTOMATIS simetrik
J simplektik (J^T Omega J = Omega) dan J^2 = -I  =>  J^{-1} = -J.
Dari J^T Omega J = Omega:  J^T Omega = Omega J^{-1} = -Omega J.
Maka g^T = (-Omega J)^T = -J^T Omega^T = J^T Omega = -Omega J = g.   QED simetrik.
(Catatan: ini berlaku untuk SETIAP J simplektik dengan J^2=-I; tak butuh kompatibilitas.)

### Langkah 2: g POSITIF-DEFINIT pada orbit Sp dari J_0 = Omega
Untuk J_0 = Omega:  g_0 = -Omega Omega = -Omega^2 = I  >0.
Untuk J = S J_0 S^{-1} dengan S di Sp(2n,R):
  g = -Omega S Omega S^{-1}.
  Dari S^T Omega S = Omega  =>  Omega S = S^{-T} Omega.
  Maka g = -S^{-T} Omega Omega S^{-1} = S^{-T} S^{-1}.
S^{-T}S^{-1} simetrik dan positif-definit (invertibel). QED.
Orbit Sp dari Omega = TEPAT himpunan struktur kompleks kompatibel = Sp(2n,R)/U(n),
jadi positif-definit berlaku untuk seluruh kelas yang makalah pakai.
TITIK-GAGAL yang harus diperiksa mesin: adakah J simplektik, J^2=-I, yang di LUAR orbit ini
(anti-tame / tanda campuran) sehingga g punya nilai-eigen negatif.

### Langkah 3: Norma Idrisy = norma Frobenius di frame terdatarkan
Tulis g_v^{-1} = S_v S_v^T  dan  g_w = S_w^{-T} S_w^{-1}  (Langkah 2).
||C||_I^2 = Tr(g_v^{-1} C^T g_w C) = Tr(S_v S_v^T C^T S_w^{-T} S_w^{-1} C)
          = Tr(M M^T)  dengan  M := S_w^{-1} C S_v      [siklisitas jejak]
          = ||S_w^{-1} C S_v||_F^2  >= 0,
dengan sama-dengan nol HANYA bila S_w^{-1} C S_v = 0, dan karena S invertibel, HANYA bila C = 0. QED.

CATATAN STRUKTURAL (menguatkan penilaian sebelumnya): identitas ini memperlihatkan Norma Idrisy
SECARA HARFIAH adalah norma Frobenius setelah meratakan frame. Itu menjelaskan mengapa Teorema 2
makalah berlaku -- isinya memang perubahan-frame, bukan struktur baru.

### Langkah 4 (korolari): karakterisasi EKSAK <N> = 0
Untuk loop tertutup berbasis di v: C_W = J_v W - W J_v = [J_v, W].
<N>_W = (1/8)||C_W||_I^2 = 0  <=>  [J_v, W] = 0  <=>  W komut dengan J_v
      <=>  W di Stab(J_v) = Sp(2n,R) irisan GL(n,C) = U(n).
Jadi "kelengkungan Idrisy nol" BUKAN "W = I", melainkan "W di dalam SUBGRUP U(n)". EKSAK, bukan hampiran.

### Konsekuensi yang membuat KP1-b berisiko
Holonomi loop-besar adalah hasil-kali konjugat holonomi-plaket, dengan konjugator berupa transport
sisi penghubung. U(n) adalah subgrup, jadi hasil-kali elemen U(n) tetap di U(n) -- TETAPI
g W g^{-1} untuk W di U(n) dan g di LUAR U(n) umumnya KELUAR dari U(n).
Contoh eksplisit (n=1): S(r) R(theta) S(-r) bukan rotasi untuk r,theta != 0.
Maka SECARA PRINSIP mungkin: setiap plaket berkelengkungan-nol, batas-loop tidak.
Bila itu terjadi, <N> bukan kelengkungan melainkan JARAK-KOSET ke Stab(J), dan Aksi Idrisy
sebagai jumlah-plaket tidak menentukan holonomi -- usulan Level-3 makalah perlu objek lain.
Kandidat pengganti yang diuji KP1-d: F_p = P_m(log W_p), proyeksi-m (sektor tak-uniter).
