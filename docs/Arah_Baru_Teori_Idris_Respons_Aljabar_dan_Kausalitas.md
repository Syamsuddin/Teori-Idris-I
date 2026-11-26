ARAH PENELITIAN TEORI IDRIS: RESPONS PENGAMAT, ALJABAR EFEKTIF, DAN KAUSALITAS

Tanggal: 8 September 2026
Dasar: Teori_Idris_Rangkuman_Review.md dan kajian matematis yang telah dibuat pada percakapan ini.
Jenis pekerjaan: usulan penelitian, penurunan bersyarat, penelusuran literatur terdekat, serta kontrol numerik mandiri.

1. Usulan sentral

Saya mengusulkan pengembangan Teori Idris dengan mendefinisikan geometri efektif melalui respons yang dapat diakses pengamat pada bagian graf tertentu. Objek yang diperiksa mencakup orde kausal, operator respons yang mempertahankan pengaruh bagian tak teramati, dan aljabar transformasi yang dapat dibedakan melalui respons tersebut.

Motivasinya berasal dari masalah yang sudah teridentifikasi. Pemangkasan sisi mengubah orde kausal. Penghapusan simpul dapat membuang memori dinamika. Eigenvektor degenerat tidak menentukan keadaan fisik secara unik. Aljabar M₂(C) belum diturunkan. Keempat persoalan itu dapat diteliti dalam satu rancangan observasional yang lebih eksplisit.

Ini adalah perluasan rancangan penelitian, belum konsekuensi yang terbukti dari PSI. Pengamat, intervensi, dan operator respons masih harus direalisasikan melalui aturan intrinsik Teori Idris.

Saya tidak menyatakan usulan ini belum pernah dibahas siapa pun. Penelusuran menemukan pendahulu pada reduksi Kron, proyeksi Mori–Zwanzig, identifikasi sistem kuantum, klasifikasi aljabar real, statistik interval causal set, dan hubungan spinor dengan vektor null. Peluang kebaruan terletak pada konstruksi spesifik yang menggabungkannya untuk menutup persoalan Idris. Kebaruan global belum terverifikasi.

Label yang dipakai:

IDENTITAS: mengikuti aljabar atau pencacahan dengan asumsi yang dinyatakan.
PROPOSISI BERSYARAT: kesimpulan berlaku jika seluruh premisnya dipenuhi.
KONTROL: contoh kecil yang dijalankan untuk memeriksa implementasi.
HIPOTESIS: usulan yang belum dibuktikan pada generator Idris.

2. Arah pertama: tentukan apa yang benar-benar dapat diketahui pengamat

2.1 Dua graf berbeda dapat mempunyai respons lokal yang sama

Pertimbangkan keluarga Laplacian kombinatorial

\[
L(w)=\begin{pmatrix}
2&-1&-1\\
-1&1+w&-w\\
-1&-w&1+w
\end{pmatrix},\qquad w\ge0.
\]

Pengamat hanya memberikan input dan membaca output pada simpul pertama. Dua simpul lain tidak diakses langsung. Untuk parameter probe s>0, respons invers pada simpul pertama adalah komplemen Schur

\[
\mathcal D(s)=s+2-\frac{2}{s+1}.
\]

Hasil itu tidak bergantung pada w. Padahal spektrum penuh adalah

\[
\{0,3,1+2w\}.
\]

Untuk w=0, grafnya lintasan tiga simpul dengan pengamat di tengah. Untuk w=1, grafnya segitiga. Keduanya terhubung, tetapi seluruh fungsi respons pada pengamat tersebut sama. Mode antisimetri dua simpul tersembunyi tidak berkopel ke pengamat.

IDENTITAS: kesamaan respons pada akses terbatas tidak mengharuskan kesamaan graf atau spektrum global.

Makna bagi Idris: observabel harus disertai model akses pengamat. Menganggap seluruh spektrum global sebagai besaran teramati merupakan asumsi operasional yang perlu dibenarkan. Penelitian identifikasi sistem memang membedakan keadaan internal dan informasi yang dapat diperoleh dari input-output. [Burgarth dan Yuasa, Quantum System Identification](https://arxiv.org/abs/1104.0583).

2.2 Kelas ekuivalensi yang dapat diuji

Untuk himpunan akses B dan rentang probe Ω, definisikan dua model ekuivalen pada tingkat respons linear jika

\[
P_B(sI+L_1)^{-1}P_B^T
=P_B(sI+L_2)^{-1}P_B^T
\quad\text{untuk semua }s\in\Omega.
\]

P_B memilih komponen yang diakses. Ekuivalensi ini hanya berlaku untuk kelas eksperimen linear yang didefinisikan. Ia belum menyamakan semua prediksi fisik kedua model.

Usulan penelitiannya adalah mencari kombinasi akses minimum yang membedakan model-model yang secara geometris berbeda. Jika satu pengamat tidak cukup, tambahkan pengamat dan intervensi secara terukur. Ini memberi cara mendefinisikan unit informasi berdasarkan kemampuan membedakan respons, bukan berdasarkan satu simpul yang langsung dianggap satu qubit.

3. Arah kedua: mempertahankan memori ketika graf diringkas

3.1 Penurunan respons eksak

Ambil L real simetris positif semidefinit. Pisahkan variabel teramati b dan variabel tak teramati h:

\[
L=\begin{pmatrix}A&B\\B^T&C\end{pmatrix}.
\]

Notasi B di bagian ini adalah blok matriks kopling, bukan nama himpunan akses. Anggap C positif definit, dengan eigenvalue terkecil Δ>0.

Sebagai eksperimen diagnostik, gunakan persamaan linear

\[
\dot b=-Ab-Bh+f,\qquad
\dot h=-B^Tb-Ch.
\]

Untuk h(0)=0, solusi variabel tersembunyi adalah

\[
h(t)=-\int_0^t e^{-C(t-u)}B^Tb(u)\,du.
\]

Substitusi memberi

\[
\dot b(t)=-Ab(t)
+\int_0^t B e^{-C(t-u)}B^Tb(u)\,du+f(t).
\]

Memori itu muncul dari penghilangan variabel, meskipun dinamika lengkap deterministik dan linear. Jika h(0) tidak nol, ada suku tambahan −B e^{-Ct}h(0). Suku tersebut tidak otomatis merupakan keacakan ontik.

Dalam domain Laplace:

\[
\mathcal D(s)=sI+A-B(sI+C)^{-1}B^T,
\]

dan

\[
\mathcal D(s)^{-1}
=\big[(sI+L)^{-1}\big]_{bb}.
\]

IDENTITAS: seluruh respons linear pada variabel teramati dipertahankan oleh operator bergantung s ini. Reduksi statis melalui komplemen Schur mempunyai pendahulu pada reduksi Kron. [Dörfler dan Bullo, Kron Reduction of Graphs](https://arxiv.org/abs/1102.2950). Memori akibat coarse-graining juga diteliti melalui Mori–Zwanzig, termasuk pada dinamika graf. [Yu dan rekan, Learning Coarse-Grained Dynamics on Graph](https://arxiv.org/abs/2405.09324).

t di sini adalah parameter probe dinamika yang diberikan untuk pengujian. Penurunan ini belum menghasilkan waktu fisik dari struktur timeless. L sebagai operator difusi juga belum menjadi Hamiltonian kuantum.

3.2 Koreksi ukuran efektif

Untuk |s|<Δ, perluas invers:

\[
(C+sI)^{-1}=C^{-1}-sC^{-2}+s^2C^{-3}-\cdots.
\]

Maka

\[
\mathcal D(s)=L_{\rm eff}+sM_{\rm eff}+O(s^2),
\]

dengan

\[
L_{\rm eff}=A-BC^{-1}B^T,
\qquad
M_{\rm eff}=I+BC^{-2}B^T.
\]

M_eff positif definit. Ia mengubah bobot variabel teramati dalam dinamika. Menjadikannya massa partikel memerlukan identifikasi fisik tambahan. Dalam kontrol ini, ia merupakan matriks bobot dinamis.

Untuk mode peluruhan rendah, masalah eigennya menjadi

\[
L_{\rm eff}u\simeq\lambda M_{\rm eff}u.
\]

Menggunakan L_eff saja dengan ukuran identitas dapat mengubah skala peluruhan. Jika C tidak mempunyai gap yang cukup terhadap frekuensi probe, ekspansi ini tidak terkendali dan respons penuh harus dipakai.

KONTROL pada cincin 60 simpul dengan 12 simpul dipertahankan:

| Besaran | Nilai |
| --- | --- |
| Eigenvalue tidak nol terendah graf penuh | 0,0109562093 |
| Eigenvalue reduksi statis tanpa koreksi bobot | 0,0535898385 |
| Eigenvalue dengan M_eff | 0,0111980490 |
| Galat relatif tanpa koreksi | 389,13% |
| Galat relatif dengan koreksi orde pertama | 2,21% |
| Galat relatif respons eksak terbesar pada empat s yang diuji | 1,83×10⁻¹⁴ |

Ini bukan bukti bahwa dimensi Idris salah karena memori. Ini menunjukkan mekanisme konkret yang harus dikendalikan sebelum spektrum graf hasil peringkasan diberi interpretasi fisik.

3.3 Konsistensi beberapa skala

Menghilangkan variabel melalui komplemen Schur dalam dua tahap memberi respons yang sama dengan menghilangkannya sekaligus, selama blok yang diperlukan dapat diinvers dan variabel akhir sama.

Usulan uji Idris: bandingkan reduksi langsung G₀ ke variabel G₂ dengan reduksi melalui G₁. Perbedaan respons mengukur galat aproksimasi yang ditimbulkan aturan peringkasan, bukan perubahan fisik yang boleh langsung dianggap sebagai evolusi dimensi.

Asosiativitas eliminasi ini tidak dengan sendirinya membuktikan P3 untuk aturan pertumbuhan. Ia memeriksa konsistensi coarse-graining, sedangkan kovariansi pertumbuhan tetap memerlukan pembuktian tersendiri.

4. Arah ketiga: ukur aljabar yang muncul dari respons

4.1 Jangan memilih ukuran qubit sejak awal

Pada wilayah akses dan rentang probe yang telah didefinisikan, kumpulkan operator respons O₁,…,O_k. Misalnya, keluarga D(s), koefisien ekspansinya, dan turunan respons terhadap intervensi yang sah. Bentuk aljabar real unital yang tertutup terhadap transpose:

\[
\mathcal A=\operatorname{alg}_{\mathbb R}^{T}
\{I,O_1,\ldots,O_k\}.
\]

Kemudian cari blok invarian irreducible beserta komutannya:

\[
\mathcal A'=\{T:TO_\alpha=O_\alpha T\ \forall\alpha\}.
\]

Ukuran blok harus menjadi hasil analisis. Memilih empat komponen real atau dua komponen kompleks pada awal prosedur akan memasukkan sebagian kesimpulan yang sedang dicari.

4.2 Kriteria yang cukup untuk M₂(C)

PROPOSISI BERSYARAT: pada blok real empat dimensi, jika aljabar unital tertutup-transpose mempunyai komutan tepat

\[
\mathcal A'=\operatorname{span}_{\mathbb R}\{I,J\},
\qquad J^T=-J,\quad J^2=-I,
\]

maka aljabarnya isomorfik dengan M₂(C).

Alasannya: J menetapkan struktur kompleks pada ruang real empat dimensi, sehingga ruang itu menjadi C². Komutan tersebut tidak memiliki proyektor ortogonal nontrivial, sehingga aljabar bertindak irreducible. Teorema bicommutant berhingga kemudian memberikan seluruh operator kompleks-linear pada C². Klasifikasi tipe real, kompleks, dan kuaternion melalui komutan sudah tersedia dalam literatur. [Gantner, On the Equivalence of Complex and Quaternionic Quantum Mechanics](https://arxiv.org/html/1709.07289v1).

Usulan khusus Idris adalah mencari kondisi ini pada operator respons yang berasal dari aturan graf, kemudian menguji kestabilannya ketika wilayah akses dan skala berubah. Ini berbeda dari mendeklarasikan M₂(C) sebagai aljabar awal.

Kriteria tersebut juga tidak sendirinya menghasilkan probabilitas Born, komposisi subsistem, atau hasil pengukuran. Aljabar respons klasik dapat tidak komutatif. Interpretasi kuantum tetap memerlukan model operasional lengkap.

4.3 Hasil tepat dapat rapuh terhadap perturbasi

KONTROL: tiga matriks Pauli yang direpresentasikan sebagai matriks real 4×4 menghasilkan aljabar berdimensi real delapan dengan komutan berdimensi dua. Setelah satu generator diberi perturbasi diagonal generik sebesar 0,001, aljabar yang dibangkitkan menjadi berdimensi 16 dan komutannya hanya satu dimensi.

Blok tersebut memang dipasang pada kontrol untuk memeriksa alat deteksi. Ia bukan contoh M₂(C) yang telah muncul dari generator Idris.

Hasil ini memberi persoalan penelitian yang tajam: apakah tipe kompleks dilindungi simetri atau menjadi semakin baik pada skala besar? Hitungan dimensi aljabar tepat saja tidak menjawabnya. Nilai singular dari persamaan komutator dan galat struktur J perlu dilaporkan agar kesimpulan tidak bergantung pada toleransi numerik.

5. Hasil penghubung: kestabilan struktur kompleks saat coarse-graining

5.1 Pelestarian eksak

Ambil J real ortogonal dengan J²=−I dan [J,L]=0. Misalkan pembagian variabel teramati dan tersembunyi mempertahankan J, sehingga

\[
J=\begin{pmatrix}J_b&0\\0&J_h\end{pmatrix}.
\]

Ini ekuivalen dengan proyektor wilayah teramati yang berkomutasi dengan J.

Dari [J,L]=0 diperoleh J_bA=AJ_b, J_bB=BJ_h, dan J_hC=CJ_h. Karena invers C+sI juga berkomutasi dengan J_h,

\[
[J_b,\mathcal D(s)]=0.
\]

PROPOSISI BERSYARAT: struktur kompleks dipertahankan oleh eliminasi eksak jika operator awal dan pembagian variabel kompatibel dengan struktur tersebut.

Makna bagi Idris: wilayah pengamat tidak boleh dipilih sembarangan jika hendak mempertahankan suatu unit kompleks. Jika J menyebar pada banyak simpul, unit operasional mungkin berupa pola beberapa simpul. Lokalisasi pola itu perlu diuji, bukan diasumsikan.

5.2 Batas galat yang dapat dihitung

Tetap gunakan pembagian yang kompatibel dengan J, tetapi izinkan [J,L] tidak nol. Untuk s≥0, λ_min(C)=Δ>0, dan norma operator, tetapkan

\[
\varepsilon=\|[J,L]\|.
\]

Maka berlaku batas cukup

\[
\boxed{\|[J_b,\mathcal D(s)]\|
\le\varepsilon\left(1+\frac{\|B\|}{s+\Delta}\right)^2.}
\]

Penurunan: tulis R=(sI+C)⁻¹, E_A=J_bA−AJ_b, E_B=J_bB−BJ_h, dan E_C=J_hC−CJ_h. Karena J antisimetri dan L simetris, blok komutator bagian bawah adalah E_Bᵀ. Selanjutnya

\[
[J_b,\mathcal D]
=E_A-E_BRB^T+BRE_CRB^T-BRE_B^T.
\]

Gunakan ||E_A||, ||E_B||, ||E_C||≤ε serta ||R||≤1/(s+Δ). Ketaksamaan segitiga langsung memberi hasil di atas.

Ini adalah penurunan dari identitas komutator-resolven. Klaim bahwa ketaksamaan tersebut baru dalam seluruh literatur belum dibuat.

INSIGHT: pendekatan M₂(C) yang baik pada satu skala belum tentu terkendali sesudah sebagian graf dihilangkan. Gap tersembunyi yang kecil dapat membuat batas galat membesar.

Misalkan, dalam satu konvensi normalisasi yang dibekukan, Δ_ℓ sebanding ℓ⁻ᶻ dan ||B_ℓ|| dibatasi. Untuk s=0, syarat ε_ℓ=o(ℓ⁻²ᶻ) cukup untuk membuat batas tersebut menuju nol. Pada z=2, syarat cukup itu menjadi o(ℓ⁻⁴). Ini bukan syarat perlu, sebab pembatalan antarblok dapat menghasilkan galat jauh lebih kecil. Batas tersebut juga tidak berlaku begitu saja apabila pembagian variabel gagal mempertahankan J.

HIPOTESIS yang layak diuji: generator Idris menghasilkan struktur kompleks lokal yang galatnya menyusut cukup cepat dibanding penutupan gap ketika skala pengamatan diperbesar. Jika terbukti, ini menghubungkan kestabilan aljabar kuantum dengan pembentukan geometri skala besar melalui besaran yang terukur.

6. Arah keempat: menurunkan bentuk null dari perubahan respons

6.1 Menghubungkan intervensi dan respons

Bagian ini lebih ambisius. Seluruh premis aljabar dan kompatibilitas J pada bagian sebelumnya tetap diperlukan.

Ambil operator real simetris positif dengan pembagian blok yang sama. Pada s=0, definisikan matriks ekstensi harmonik

\[
H=\begin{pmatrix}I\\-C^{-1}B^T\end{pmatrix},
\qquad S=A-BC^{-1}B^T.
\]

H memetakan data teramati ke nilai variabel tersembunyi yang memenuhi persamaan statisnya. Karena komponen tersembunyi LH adalah nol, diferensiasi terhadap parameter operator memberikan

\[
\delta S=H^T(\delta L)H.
\]

Suku dari perubahan H hilang akibat kondisi stasioner pada variabel tersembunyi. Ini juga memperlihatkan bahwa perturbasi positif semidefinit menghasilkan turunan respons positif semidefinit. Monotonisitas komplemen Schur merupakan hasil yang sudah dikenal. [Beard dan rekan, Matrix monotonicity and concavity of the principal pivot transform](https://arxiv.org/abs/2302.04293).

6.2 Satu kanal kompleks menghasilkan respons berpangkat satu

Pertimbangkan perubahan operator yang kompatibel dengan J:

\[
\delta L=uu^T+(Ju)(Ju)^T.
\]

Perubahan ini positif semidefinit dan berkomutasi dengan J. Jika z=Hᵀu, kompatibilitas ekstensi harmonik dengan J memberi

\[
\delta S=zz^T+(J_bz)(J_bz)^T.
\]

Untuk blok real empat dimensi yang mempunyai struktur kompleks, tulis z sebagai vektor kompleks ζ∈C². Matriks real di atas adalah representasi real dari

\[
E=\zeta\zeta^\dagger.
\]

Jika ζ tidak nol, E positif dan mempunyai rank kompleks satu, sehingga det E=0. Dengan ekspansi Pauli

\[
E=e^0I+e^1\sigma_1+e^2\sigma_2+e^3\sigma_3,
\]

diperoleh

\[
(e^0)^2-(e^1)^2-(e^2)^2-(e^3)^2=0,
\qquad e^0>0.
\]

PROPOSISI BERSYARAT: satu kanal perturbasi kompleks yang terlihat pengamat menghasilkan arah null pada ruang respons Hermitian. Jika ζ=0, kanalnya tidak teramati dan responsnya nol.

Hubungan spinor dan vektor null sudah dikenal. [Budinich, On Spinors and Null Vectors](https://arxiv.org/abs/1208.0881). Yang ditawarkan di sini adalah jalur operasional dari perturbasi operator graf, melalui respons efektif, menuju bentuk rank satu tersebut.

6.3 Dua kanal independen menghasilkan bentuk timelike

Untuk dua respons E₁=ζ₁ζ₁† dan E₂=ζ₂ζ₂†,

\[
\det(E_1+E_2)
=\|\zeta_1\|^2\|\zeta_2\|^2
-|\zeta_1^\dagger\zeta_2|^2
\ge0.
\]

Nilainya positif jika ζ₁ dan ζ₂ bebas linear secara kompleks. Ini identitas determinan Gram. Karena itu, penggabungan dua kanal yang tidak sejajar menghasilkan bentuk timelike pada ruang respons tersebut.

Kandidat besaran untuk diteliti adalah akar determinan respons positif terakumulasi. Ia mengukur sesuatu yang bergantung pada kemandirian kanal, bukan hanya jumlah simpul. Menyebutnya waktu proper atau massa fisik masih merupakan hipotesis yang membutuhkan satuan, dinamika, dan pemetaan ke kejadian.

6.4 Tiga persoalan yang wajib diselesaikan

Pertama, perturbasi uuᵀ+(Ju)(Ju)ᵀ belum tentu merupakan penambahan sisi yang sah pada graf Idris. Ju dapat tidak lokal, dan perturbasi umum tersebut dapat melanggar struktur Laplacian kombinatorial. Harus dicari motif pembaruan graf yang benar-benar menghasilkan kelas operator ini atau aproksimasinya.

Kedua, sebuah kerucut positif pada ruang respons belum menjadi kerucut sebab akibat antarperistiwa. Diperlukan pemetaan eksplisit yang menunjukkan kapan kejadian berurutan dan kapan kejadian tak terbandingkan sesuai dengan struktur responsnya. Membuat semua perubahan positif tidak menyelesaikan masalah ini.

Ketiga, pengamat yang berbeda perlu memiliki peta kalibrasi antaraljabar. Jika transformasinya berbentuk E↦AEA†, determinan berubah dengan faktor |det A|². Transformasi Lorentz memerlukan normalisasi dan identifikasi yang tepat. Bentuk ini harus mengikuti hubungan operasional antarpengamat, bukan dipilih agar menyerupai relativitas.

HIPOTESIS utama yang saya sarankan: perubahan informasi elementer yang sah pada generator, setelah coarse-graining dan kalibrasi pengamat, mempunyai respons kompleks rank satu yang stabil. Uji ini lebih spesifik daripada sekadar mencari nilai dimensi mendekati empat.

7. Arah kelima: hukum eksak perubahan interval kausal

7.1 Peringkasan orde berbeda dari pemangkasan adjacency

Untuk poset berhingga C, biarkan n_m menghitung pasangan x≺y yang mempunyai tepat m kejadian di interval terbuka antara keduanya. Definisikan polinomial

\[
F_C(z)=\sum_{m\ge0}n_mz^m.
\]

Pertahankan setiap kejadian secara independen dengan peluang p, lalu gunakan orde yang diinduksi dari poset asal pada kejadian yang bertahan. Keacakan ini adalah prosedur diagnostik pengambilan sampel. Ia tidak menambahkan keacakan ontik pada P4.

Untuk interval asal dengan k titik internal, kedua endpoint bertahan dengan peluang p². Tepat m titik internal bertahan dengan peluang binomial. Maka

\[
\mathbb E[n'_m]
=p^2\sum_{k\ge m}\binom{k}{m}p^m(1-p)^{k-m}n_k.
\]

Dalam bentuk ringkas:

\[
\boxed{\mathbb E[F_{C_p}(z)]
=p^2F_C(1-p+pz).}
\]

IDENTITAS ini berlaku untuk semua poset berhingga. Ia tidak memerlukan manifold, koordinat, atau dimensi yang diketahui. Penggunaan kelimpahan interval untuk menguji geometri causal set telah dikembangkan oleh Glaser dan Surya. [Towards a Definition of Locality in a Manifoldlike Causal Set](https://arxiv.org/abs/1309.3403). Penggunaan keluarga statistik tersebut untuk membandingkan geometri juga mempunyai pendahulu. [Surya, A Closeness Function on Coarse Grained Lorentzian Geometries](https://arxiv.org/abs/2510.19403).

7.2 Persamaan perubahan skala

Tuliskan p=e⁻ᵘ dan T_uF(z)=e⁻²ᵘF(1−e⁻ᵘ+e⁻ᵘz). Transformasi tersebut memenuhi T_uT_v=T_{u+v}. Diferensiasi memberi

\[
\frac{\partial F_u}{\partial u}
=(1-z)\frac{\partial F_u}{\partial z}-2F_u.
\]

Pada koefisien interval:

\[
\frac{dn_m(u)}{du}
=(m+1)n_{m+1}(u)-(m+2)n_m(u),
\]

dengan n_m(u) berarti nilai harapan setelah sampling. Ini penurunan langsung dari thinning binomial, bukan klaim bahwa persamaan skala tersebut belum ada dalam matematika.

Untuk m=0, pembentukan cover baru berasal dari interval yang kehilangan titik internal. Karena itu, menghapus simpul lalu mempertahankan hanya sisi Hasse yang lama umumnya menghasilkan orde yang salah. Cover baru harus dihitung dari orde yang diinduksi.

7.3 Cara menerapkannya pada HC-M

Bekukan sebuah sampel dan bangun closure kausalnya. Hitung n_m asal. Bandingkan hasil sampling dengan prediksi di atas. Kemudian jalankan prosedur peringkasan yang diusulkan model pada sampel yang sama. Selisih antara dua hasil mengukur perubahan orde oleh prosedur tersebut.

Kelulusan identitas thinning tidak membuktikan manifold 4D, sebab semua poset memenuhinya. Identitas ini adalah gerbang integritas operasi. Pengujian manifold memerlukan pola interval, dimensi, volume, dan propagasi pada beberapa skala. Pangkat p pada rumus thinning juga bukan eksponen dimensi ruang-waktu.

KONTROL: pada poset tujuh titik, seluruh 128 himpunan bagian dienumerasi menggunakan aritmetika pecahan. Rumus dan komposisi dua langkah cocok eksak. Menggunakan graf adjacency terinduksi sebagai pengganti orde terinduksi menghasilkan selisih L₁ sebesar 20358/15625 pada vektor nilai harapan n_m. Nilai itu mendeteksi kehilangan relasi yang tersembunyi oleh prosedur peringkasan.

8. Pembatas tambahan: panah waktu dan simetri benih

8.1 Hambatan memilih operator antisimetrik dari graf yang sangat simetris

Misalkan aturan deterministik F menghasilkan K(G) real antisimetrik dan memenuhi ekuivarians relabel secara ketat:

\[
K(PGP^T)=P K(G)P^T.
\]

Jika sebuah automorfisme menukar pasangan i,j, invariansi memberi K_ij=K_ji. Antisimetri memberi K_ij=−K_ji. Jadi elemen itu nol. Jika setiap pasangan dapat dibalik oleh automorfisme, seluruh K nol.

PROPOSISI BERSYARAT: pada graf lengkap K_N, atau siklus tak berarah dengan grup dihedral penuh, tidak ada K antisimetrik nonnol yang dipilih secara deterministik dan ekuivarian dari graf itu saja.

Ini aplikasi langsung prinsip bahwa fungsi ekuivarian mempertahankan simetri input. Hambatan umum tersebut juga diteliti dalam matematika model ekuivarian. [Kaba dan Ravanbakhsh, Symmetry Breaking and Equivariant Neural Networks](https://arxiv.org/abs/2312.09016).

Karena rangkuman Idris menggunakan benih K₆, asal data yang membedakan arah perlu dinyatakan. Riwayat relasional, tanda internal, atau kondisi batas dapat mengubah premis. Jika yang dipertahankan hanya kelas hasil tak berlabel, syarat ekuivarians ketat di atas mungkin lebih kuat daripada P3 yang dimaksud. Kekuatan syarat itu tidak boleh disamakan tanpa pembuktian.

8.2 Hambatan pertumbuhan satu simpul pada graf lengkap

Dengan premis tambahan bahwa setiap langkah menambah tepat satu simpul, mempertahankan seluruh sisi lama, memakai graf sederhana, dan memilih attachment secara ekuivarian terhadap setiap automorfisme lama, himpunan tetangga simpul baru harus merupakan gabungan orbit automorfisme.

Pada K_N terdapat satu orbit simpul. Maka simpul baru harus terhubung ke semua simpul lama atau tidak ke satu pun. Jika konektivitas dipertahankan, hasilnya K_{N+1}. Mengulang aturan tersebut mempertahankan fase graf lengkap.

Ini no-go untuk kelas pembaruan yang sangat spesifik, bukan untuk seluruh PSI. Arah yang layak diuji adalah pembaruan motif secara serentak pada orbit, keadaan benih dengan distingsi intrinsik, atau formulasi evolusi pada kelas isomorfisme dengan konsistensi riwayat yang dibuktikan. Belum ada klaim bahwa pilihan-pilihan tersebut memilih dimensi empat.

9. Program penelitian yang disarankan

9.1 Pertanyaan penelitian utama

Apakah ada aturan generatif intrinsik dalam kelas Idris yang menghasilkan aljabar respons kompleks lokal yang stabil, mempertahankan statistik orde kausal saat perubahan resolusi, dan menghubungkan perturbasi elementer dengan struktur null pada geometri kejadian?

Pertanyaan tersebut mempunyai tiga keluaran yang terpisah: aljabar efektif, kesetiaan kausal, dan interpretasi ruang-waktu. Keberhasilan salah satunya tidak menggantikan dua yang lain.

9.2 Urutan pekerjaan

| Tahap | Pekerjaan | Hasil yang dicari | Kondisi kegagalan |
| --- | --- | --- | --- |
| 1 | Definisikan probe dan wilayah akses dari data intrinsik graf | Observabel dan respons yang tidak bergantung nama simpul | Hasil bergantung tie-break label atau koordinat yang dipasang |
| 2 | Hitung D(s), memori, L_eff, dan M_eff | Kendali galat peringkasan | Respons berubah tanpa batas galat yang dapat dikendalikan |
| 3 | Bangun aljabar respons tanpa memasang ukuran blok | Blok real empat dimensi bertipe kompleks sebagai hasil | M₂(C) hanya muncul ketika dipilih manual |
| 4 | Uji J, gap, dan beberapa resolusi | Kestabilan aljabar dan lokasi unit informasi | Struktur hilang karena perturbasi kecil atau pembagian pengamat |
| 5 | Cari pembaruan graf sah dengan respons kompleks rank satu | Mekanisme elementer kandidat bentuk null | Perturbasi memerlukan operator yang tak dapat diwujudkan pada graf |
| 6 | Uji orde terinduksi dan hukum interval | Konsistensi peringkasan kausal | Ada relasi hilang atau tambahan yang tidak dimodelkan |
| 7 | Bangun peta antarpengamat dan ke kejadian | Kesetiaan kerucut respons terhadap kausalitas | Positivitas respons gagal membedakan urutan dan ketakterbandingan |
| 8 | Ukur dimensi dan propagasi secara independen | Manifold dan dinamika efektif yang stabil | Angka empat hanya tercapai karena target dimasukkan |

9.3 Cara menjaga agar pengujian tidak sirkular

Ukuran blok, ambang rank, wilayah probe, rentang s, serta skema pembaruan dibekukan sebelum menguji data generator. Gunakan kontrol bertipe real, kompleks, kuaternion, dan aljabar langsung-jumlah untuk memeriksa klasifikator. Gunakan keluarga graf manifold dan nonmanifold untuk memeriksa apakah observabel sungguh membedakannya.

Jangan memilih aturan karena menghasilkan d≈4 lalu menggunakan hasil itu sebagai pembuktian seleksi empat. Jangan menyamakan rank empat aljabar respons dengan dimensi empat ruang-waktu tanpa peta ke kejadian. Jangan menafsirkan ketepatan identitas Schur atau thinning sebagai bukti bahwa generator sudah menghasilkan alam fisik.

Batas galat yang bersifat matematis dapat ditentukan dari norma dan gap. Ambang statistik untuk hasil generator harus ditetapkan setelah kalibrasi dan sebelum pengujian utama. Kontrol dalam dokumen ini belum merupakan pra-registrasi studi generator Idris.

9.4 Kontribusi yang realistis untuk diprioritaskan

Target terdekat yang kuat adalah demonstrasi bahwa prosedur observasional tertentu mempertahankan respons dan orde kausal, disertai kriteria aljabar yang tidak bergantung basis. Target berikutnya adalah menemukan mekanisme perlindungan struktur kompleks di bawah coarse-graining. Jalur rank-satu menuju bentuk null menjadi target lebih ambisius sesudah dua fondasi tersebut tersedia.

Keberhasilan program ini belum menghasilkan ToE lengkap. Ia dapat memperbaiki tiga persoalan yang saling berkaitan: definisi unit informasi, ketepatan geometri efektif, dan asal kandidat struktur Lorentz. Dinamika gravitasi, gauge, probabilitas kuantum, dan pengukuran tetap memerlukan pekerjaan tambahan.

10. Hasil kontrol dan bahan reproduksi

Semua kontrol menggunakan Python dengan NumPy 2.3.5 dan SciPy 1.17.0. Seed untuk kontrol matriks dan simetri adalah 20260908. Graf cincin dan poset kecil ditentukan eksplisit. Tidak ada hasil generator HC-M atau spectral_grow yang diklaim telah direproduksi.

Hasil yang diverifikasi meliputi respons lokal dua graf berbeda, koreksi bobot dinamika, asosiativitas eliminasi, thinning interval dengan pecahan eksak, klasifikasi aljabar kontrol, kerentanan aljabar terhadap perturbasi, pelestarian J, batas komutator, serta hubungan rank satu respons dengan determinan nol.

Kode dan keluaran lengkap dicantumkan berikut agar penurunan ini dapat diperiksa terpisah dari interpretasi fisiknya.

10.1 Skrip kontrol

SHA-256 skrip: 3afcdd43ce15312ca571818f419008e055870174ef6be7ed93b87093a2e6c7cd

```python
"""Diagnostic controls for proposed Idris research directions.

These are finite examples and exact identities, not an Idris generator,
not a ToE derivation, and not evidence of global novelty.
Run with Python, NumPy and SciPy: python research_checks.py
"""
import itertools
import json
import math
from fractions import Fraction

import numpy as np
import scipy
from scipy.linalg import eigvalsh


def laplacian(adj):
    return np.diag(adj.sum(axis=1)) - adj


def schur(matrix, keep):
    keep = np.asarray(keep, dtype=int)
    hidden = np.array([i for i in range(len(matrix)) if i not in set(keep)])
    a = matrix[np.ix_(keep, keep)]
    if len(hidden) == 0:
        return a
    b = matrix[np.ix_(keep, hidden)]
    c = matrix[np.ix_(hidden, hidden)]
    d = matrix[np.ix_(hidden, keep)]
    return a - b @ np.linalg.solve(c, d)


def response_controls():
    n, stride = 60, 5
    adj = np.zeros((n, n))
    for i in range(n):
        adj[i, (i + 1) % n] = adj[(i + 1) % n, i] = 1
    lap = laplacian(adj)
    keep = np.arange(0, n, stride)
    hidden = np.setdiff1d(np.arange(n), keep)
    a = lap[np.ix_(keep, keep)]
    b = lap[np.ix_(keep, hidden)]
    c = lap[np.ix_(hidden, hidden)]
    cinv_bt = np.linalg.solve(c, b.T)
    static = a - b @ cinv_bt
    mass = np.eye(len(keep)) + cinv_bt.T @ cinv_bt
    exact_lam = float(eigvalsh(lap)[1])
    static_lam = float(eigvalsh(static)[1])
    mass_lam = float(eigvalsh(static, mass)[1])
    residuals = []
    for s in [0.001, 0.01, 0.1, 1.0]:
        d = schur(s * np.eye(n) + lap, keep)
        projected = np.linalg.inv(s * np.eye(n) + lap)[np.ix_(keep, keep)]
        relative = np.linalg.norm(np.linalg.inv(d) - projected) / np.linalg.norm(projected)
        residuals.append(dict(s=s, relative_resolvent_error=float(relative)))
    # Eliminating in stages and eliminating in one step give the same response.
    first_keep = np.arange(0, n, 2)
    second_keep = np.arange(0, len(first_keep), 3)
    matrix = 0.03 * np.eye(n) + lap
    staged = schur(schur(matrix, first_keep), second_keep)
    direct = schur(matrix, first_keep[second_keep])
    assoc = float(np.linalg.norm(staged - direct))
    assert max(r['relative_resolvent_error'] for r in residuals) < 1e-10
    assert assoc < 1e-10
    assert abs(mass_lam - exact_lam) < abs(static_lam - exact_lam)

    # Connected three-node graphs with identical response at the root.
    responses, spectra = [], []
    for w in [0.0, 1.0]:
        toy = np.array([[2., -1., -1.], [-1., 1+w, -w], [-1., -w, 1+w]])
        spectra.append(eigvalsh(toy).tolist())
        responses.append([float(schur(s*np.eye(3)+toy, [0])[0, 0])
                          for s in [0.1, 0.3, 1.0, 2.0]])
    dark_error = float(np.max(np.abs(np.array(responses[0])-np.array(responses[1]))))
    assert dark_error < 1e-12
    return dict(
        ring=dict(N=n, retained=len(keep), stride=stride,
                  hidden_gap=float(eigvalsh(c)[0]), full_first_nonzero=exact_lam,
                  naive_static_first_nonzero=static_lam,
                  with_mass_first_nonzero=mass_lam,
                  naive_relative_error=abs(static_lam/exact_lam-1),
                  corrected_relative_error=abs(mass_lam/exact_lam-1),
                  resolvent_checks=residuals, staged_elimination_residual=assoc),
        indistinguishable_at_one_root=dict(spectra=spectra, response_difference=dark_error,
                                         response_values=responses[0]))


def closure(edges):
    result = edges.copy()
    for k in range(len(edges)):
        result |= result[:, k, None] & result[None, k, :]
    return result


def intervals(order, output_length):
    counts = [0] * output_length
    for a, b in zip(*np.where(order)):
        inside = int(np.count_nonzero(order[a] & order[:, b]))
        counts[inside] += 1
    return counts


def thinning(counts, p):
    return [sum((p**2 * math.comb(k, m) * p**m * (1-p)**(k-m) * counts[k]
                 for k in range(m, len(counts))), Fraction(0))
            for m in range(len(counts))]


def causal_controls():
    n = 7
    edges = np.zeros((n, n), dtype=bool)
    for i, j in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (2, 5), (5, 6), (4, 6)]:
        edges[i, j] = True
    order = closure(edges)
    counts = intervals(order, n)
    p, q = Fraction(3, 5), Fraction(2, 3)
    exact = [Fraction(0)] * n
    wrong = [Fraction(0)] * n
    for mask in range(1 << n):
        ids = [i for i in range(n) if (mask >> i) & 1]
        weight = p**len(ids) * (1-p)**(n-len(ids))
        good_counts = intervals(order[np.ix_(ids, ids)], n)
        wrong_counts = intervals(closure(edges[np.ix_(ids, ids)]), n)
        for m in range(n):
            exact[m] += weight * good_counts[m]
            wrong[m] += weight * wrong_counts[m]
    prediction = thinning(counts, p)
    assert exact == prediction
    assert thinning(thinning(counts, p), q) == thinning(counts, p*q)
    discrepancy = sum(abs(a-b) for a,b in zip(wrong, prediction))
    assert discrepancy > 0
    return dict(N=n, all_subsets_checked=1 << n, p=str(p), q=str(q),
                initial_interval_counts=counts,
                exact_expectation=[str(x) for x in exact],
                formula_exact=True, semigroup_exact=True,
                induced_edges_instead_of_induced_order_L1_error=str(discrepancy),
                expected_original_covers=float(p*p*counts[0]),
                expected_covers_after_correct_thinning=float(prediction[0]))


def realify(a):
    return np.block([[a.real, -a.imag], [a.imag, a.real]])


def algebra_basis(generators, tol=1e-10):
    generators = generators + [g.T for g in generators]
    n = len(generators[0])
    basis = []
    def add(matrix):
        v = matrix.astype(float).reshape(-1).copy()
        for _ in range(2):
            for b in basis:
                v -= np.dot(v, b) * b
        norm = np.linalg.norm(v)
        if norm > tol:
            basis.append(v / norm)
            return True
        return False
    add(np.eye(n))
    k = 0
    while k < len(basis):
        b = basis[k].reshape(n, n)
        for g in generators:
            add(b @ g)
        k += 1
    return basis


def commutant_dimension(generators, tol=1e-10):
    n = len(generators[0])
    equations = np.vstack([np.kron(np.eye(n), g)-np.kron(g.T, np.eye(n))
                           for g in generators])
    svals = np.linalg.svd(equations, compute_uv=False)
    return int(np.count_nonzero(svals < tol)), svals.tolist()


def algebra_controls():
    sigma = [np.array([[0, 1], [1, 0]], dtype=complex),
             np.array([[0, -1j], [1j, 0]], dtype=complex),
             np.array([[1, 0], [0, -1]], dtype=complex)]
    gens = [realify(a) for a in sigma]
    j = realify(1j*np.eye(2))
    dim = len(algebra_basis(gens))
    commdim, _ = commutant_dimension(gens)
    assert dim == 8 and commdim == 2
    assert np.linalg.norm(j @ j + np.eye(4)) == 0
    assert all(np.linalg.norm(j @ g-g @ j) == 0 for g in gens)
    epsilon = 0.001
    perturbed = gens.copy()
    perturbed[0] = perturbed[0] + epsilon*np.diag([0., 1., 3., 7.])
    pdim = len(algebra_basis(perturbed))
    pcommdim, svals = commutant_dimension(perturbed)
    assert pdim == 16 and pcommdim == 1
    defect = sum(np.linalg.norm(j @ g-g @ j)**2 for g in perturbed)
    defect /= sum(np.linalg.norm(g)**2 for g in perturbed)

    # A complex-linear real symmetric operator, and a J-invariant retained space.
    rng = np.random.default_rng(20260908)
    z = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
    h = z.conj().T @ z + np.eye(4)
    m = realify(h)
    paired_keep = [0,1,4,5]
    reduced = schur(m, paired_keep)
    preserved = float(np.linalg.norm(j @ reduced - reduced @ j))
    assert preserved < 1e-10

    # Conditional commutator bound under a J-compatible block split.
    full_j = realify(1j*np.eye(4))
    mp = m + 0.001*np.diag(np.arange(8, dtype=float)**2)
    hidden = [i for i in range(8) if i not in paired_keep]
    cross = mp[np.ix_(paired_keep, hidden)]
    hidden_block = mp[np.ix_(hidden, hidden)]
    eps = float(np.linalg.norm(full_j @ mp-mp @ full_j, 2))
    gap = float(eigvalsh(hidden_block)[0])
    s = 0.1
    effective = schur(s*np.eye(8)+mp, paired_keep)
    observed_defect = float(np.linalg.norm(j @ effective-effective @ j, 2))
    upper_bound = eps*(1+np.linalg.norm(cross, 2)/(s+gap))**2
    assert observed_defect <= upper_bound+1e-12

    return dict(real_block_dimension=4, generated_algebra_dimension=dim,
                commutant_dimension=commdim, J_square_residual=0.0,
                perturbed=dict(epsilon=epsilon, generated_algebra_dimension=pdim,
                               commutant_dimension=pcommdim,
                               fixed_J_normalized_defect=float(defect),
                               smallest_commutator_singular_values=svals[-4:]),
                J_preserved_by_compatible_schur_residual=preserved,
                commutator_bound=dict(global_defect=eps, hidden_gap=gap, s=s,
                                      observed_defect=observed_defect,
                                      upper_bound=float(upper_bound)))


def symmetry_controls():
    rng = np.random.default_rng(20260908)
    n = 6
    matrix = rng.normal(size=(n,n))
    skew = matrix - matrix.T
    average = np.zeros_like(skew)
    for perm in itertools.permutations(range(n)):
        average += skew[np.ix_(perm,perm)] / math.factorial(n)
    complete_norm = float(np.linalg.norm(average))
    ncycle = 8
    matrix = rng.normal(size=(ncycle,ncycle))
    skew = matrix - matrix.T
    average = np.zeros_like(skew)
    for sign in [1, -1]:
        for shift in range(ncycle):
            perm = (sign*np.arange(ncycle)+shift) % ncycle
            average += skew[np.ix_(perm,perm)] / (2*ncycle)
    cycle_norm = float(np.linalg.norm(average))
    assert complete_norm < 1e-12 and cycle_norm < 1e-12
    return dict(K6_automorphisms=math.factorial(6), invariant_skew_norm_K6=complete_norm,
                C8_automorphisms=2*ncycle, invariant_skew_norm_C8=cycle_norm)


def rank_one_response_control():
    # A constructed complex-linear passive operator, not generated from PSI.
    rng = np.random.default_rng(20260908)
    raw = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
    matrix = realify(raw.conj().T @ raw + np.eye(4))
    full_j = realify(1j*np.eye(4))
    local_j = realify(1j*np.eye(2))
    keep = [0,1,4,5]
    hidden = [2,3,6,7]
    c = matrix[np.ix_(hidden,hidden)]
    b = matrix[np.ix_(keep,hidden)]
    harmonic = np.zeros((8,4))
    harmonic[keep] = np.eye(4)
    harmonic[hidden] = -np.linalg.solve(c, b.T)
    u = rng.normal(size=8)
    delta = np.outer(u,u) + np.outer(full_j @ u,full_j @ u)
    z = harmonic.T @ u
    analytic = harmonic.T @ delta @ harmonic
    paired = np.outer(z,z) + np.outer(local_j @ z, local_j @ z)
    assert np.linalg.norm(analytic-paired) < 1e-10
    eta = z[:2] + 1j*z[2:]
    e = np.outer(eta, eta.conj())
    assert np.linalg.norm(realify(e)-analytic) < 1e-10
    step = 1e-5
    finite_difference = (schur(matrix+step*delta, keep)
                         - schur(matrix-step*delta, keep))/(2*step)
    fd_error = float(np.linalg.norm(finite_difference-analytic)/np.linalg.norm(analytic))
    assert fd_error < 1e-7
    paulis = [np.eye(2), np.array([[0,1],[1,0]]),
              np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    coords = np.array([np.trace(e @ p).real/2 for p in paulis])
    null_error = float(abs(coords[0]**2-np.dot(coords[1:],coords[1:])))
    other = np.array([0.3+0.2j, -0.7+0.1j])
    esum = e + np.outer(other,other.conj())
    determinant = float(np.linalg.det(esum).real)
    gram = float(np.vdot(eta,eta).real*np.vdot(other,other).real
                 -abs(np.vdot(eta,other))**2)
    assert determinant > 0 and abs(determinant-gram)<1e-10
    return dict(real_rank=int(np.linalg.matrix_rank(analytic)),
                complex_rank=int(np.linalg.matrix_rank(e)),
                finite_difference_relative_error=fd_error,
                null_quadratic_residual=null_error,
                sum_of_two_channels_determinant=determinant,
                gram_identity_residual=abs(determinant-gram))


def main():
    results = dict(purpose='Finite diagnostic controls, not an emergent Idris model',
                   versions=dict(numpy=np.__version__, scipy=scipy.__version__),
                   response=response_controls(), causal=causal_controls(),
                   algebra=algebra_controls(), symmetry=symmetry_controls(),
                   rank_one_response=rank_one_response_control())
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
```

10.2 Keluaran yang diperoleh

```json
{
  "purpose": "Finite diagnostic controls, not an emergent Idris model",
  "versions": {
    "numpy": "2.3.5",
    "scipy": "1.17.0"
  },
  "response": {
    "ring": {
      "N": 60,
      "retained": 12,
      "stride": 5,
      "hidden_gap": 0.3819660112501049,
      "full_first_nonzero": 0.010956209263451634,
      "naive_static_first_nonzero": 0.05358983848622456,
      "with_mass_first_nonzero": 0.011198049007377817,
      "naive_relative_error": 3.8912755495637246,
      "corrected_relative_error": 0.022073304562822305,
      "resolvent_checks": [
        {
          "s": 0.001,
          "relative_resolvent_error": 1.828932933516836e-14
        },
        {
          "s": 0.01,
          "relative_resolvent_error": 5.479086015138449e-15
        },
        {
          "s": 0.1,
          "relative_resolvent_error": 2.9354448840217295e-16
        },
        {
          "s": 1.0,
          "relative_resolvent_error": 1.6024510029272568e-16
        }
      ],
      "staged_elimination_residual": 0.0
    },
    "indistinguishable_at_one_root": {
      "spectra": [
        [
          -4.440892098500626e-16,
          1.0,
          3.0
        ],
        [
          -1.1102230246251565e-16,
          3.0,
          3.0
        ]
      ],
      "response_difference": 6.661338147750939e-16,
      "response_values": [
        0.28181818181818197,
        0.7615384615384615,
        2.0,
        3.3333333333333335
      ]
    }
  },
  "causal": {
    "N": 7,
    "all_subsets_checked": 128,
    "p": "3/5",
    "q": "2/3",
    "initial_interval_counts": [
      8,
      4,
      2,
      2,
      0,
      1,
      0
    ],
    "exact_expectation": [
      "282888/78125",
      "22572/15625",
      "10206/15625",
      "4374/15625",
      "1458/15625",
      "2187/78125",
      "0"
    ],
    "formula_exact": true,
    "semigroup_exact": true,
    "induced_edges_instead_of_induced_order_L1_error": "20358/15625",
    "expected_original_covers": 2.88,
    "expected_covers_after_correct_thinning": 3.6209664
  },
  "algebra": {
    "real_block_dimension": 4,
    "generated_algebra_dimension": 8,
    "commutant_dimension": 2,
    "J_square_residual": 0.0,
    "perturbed": {
      "epsilon": 0.001,
      "generated_algebra_dimension": 16,
      "commutant_dimension": 1,
      "fixed_J_normalized_defect": 7.499963125181301e-06,
      "smallest_commutator_singular_values": [
        1.9987501103972412,
        1.9987455995846097,
        0.004663688472853184,
        1.7372290844059496e-16
      ]
    },
    "J_preserved_by_compatible_schur_residual": 1.7150828646070912e-16,
    "commutator_bound": {
      "global_defect": 0.040000000000000036,
      "hidden_gap": 3.2857267339396086,
      "s": 0.1,
      "observed_defect": 0.02452017249786365,
      "upper_bound": 0.12100701394355642
    }
  },
  "symmetry": {
    "K6_automorphisms": 720,
    "invariant_skew_norm_K6": 8.247150359149345e-16,
    "C8_automorphisms": 16,
    "invariant_skew_norm_C8": 2.3881604868797253e-16
  },
  "rank_one_response": {
    "real_rank": 2,
    "complex_rank": 1,
    "finite_difference_relative_error": 5.859067759772226e-10,
    "null_quadratic_residual": 1.7763568394002505e-15,
    "sum_of_two_channels_determinant": 3.9072007453115547,
    "gram_identity_residual": 4.440892098500626e-16
  }
}
```
