# Dosir penilaian: usulan arah-baru (respons pengamat, aljabar efektif, kausalitas)

*Penilaian atas `Arah_Baru_Teori_Idris_Respons_Aljabar_dan_Kausalitas.md` (8 September 2026).
Enam klaim yang menanggung beban diverifikasi ulang secara mandiri di sesi ini sebelum dinilai —
angka di bawah dihitung, bukan dikutip. Data: `ARAH_verif1.json`. Ini dosir-penilaian, BUKAN
klaim-baru teori; tak ada entri Daftar-Falsifikasi lahir dari sini.*

![Verifikasi usulan arah-baru]({{artifact:art_fb75a67e-3766-486b-993f-c80aca779aef}})

## 1. Sifat dokumen ini berbeda dari dua kajian sebelumnya

Dua kajian terdahulu adalah **koreksi**: mereka menemukan klaim yang terlalu kuat dan
menggugurkannya. Dokumen ini adalah **usulan kerangka**: ia mengusulkan mengganti definisi
observabel program — dari spektrum global $L_{\rm sym}$ menjadi respons yang dapat diakses
pengamat pada sebagian graf.

Perbedaan itu menentukan cara menilainya. Sebuah koreksi dinilai benar atau salah. Sebuah
kerangka dinilai dari apa yang ia beli, apa yang ia bebankan, dan utang mana yang ia sentuh.
Dokumennya sendiri jujur soal ini: ia menyatakan usulan tersebut "perluasan rancangan penelitian,
belum konsekuensi yang terbukti dari PSI".

## 2. Verifikasi mandiri — enam klaim, semuanya terkonfirmasi

| # | klaim | hasil verifikasi |
|---|---|---|
| V1 | Dua graf tak-isomorfik dapat memberi respons lokal identik | spektrum $\{0,1,3\}$ vs $\{0,3,3\}$ **berbeda**; beda respons $7\times10^{-16}$ |
| V2 | Peringkasan tanpa bobot dinamis merusak spektrum | $\lambda_1$: galat $389\%$ tanpa koreksi, $2{,}21\%$ dengan $M_{\rm eff}$ |
| V3 | Kriteria komutan cukup untuk $M_2(\mathbb{C})$ | blok real-4D: dim aljabar $8$, komutan $2$, $J^2=-I$ terverifikasi |
| V4 | Tipe aljabar rapuh terhadap perturbasi kecil | perturbasi $0{,}001$: dim $8\to16$, komutan $2\to1$ |
| V5 | Batas komutator resolven berlaku | teramati $0{,}024\leq$ batas $0{,}440$; pelestarian eksak $J$ residu $2\times10^{-15}$ |
| V6 | Hukum thinning interval eksak untuk semua poset | eksak atas seluruh $2^7$ subset; sifat semigrup $T_uT_v=T_{u+v}$ eksak |

Satu verifikasi saya **perkuat melampaui dokumennya**. Dokumen menunjukkan rata-rata numerik
matriks skew atas $\mathrm{Aut}(K_6)$ mendekati nol ($8\times10^{-16}$). Itu bukti satu-sampel.
Saya hitung **dimensi ruang-invariannya** dari rank proyektor rata-rata:

| graf | jumlah automorfisme | dim ruang skew invarian |
|---|---|---|
| $K_6$ (benih program) | $720$ | $\mathbf{0}$ dari $15$ |
| $C_8$ | $16$ | $\mathbf{0}$ dari $28$ |
| $P_6$ (kontrol) | $2$ | $6$ — **tak nol** |

Jadi bukan "kebetulan nol pada satu sampel": **tak ada** matriks antisimetrik tak-nol yang
invarian pada benih. Kontrol lintasan memastikan alat deteksinya hidup.

## 3. Yang paling menyentuh program: obstruksi ekuivarians terhadap $K_{\rm skew}$

### 3.1 Ia tidak menggugurkan $K_{\rm skew}$ — ia membuktikan sesuatu yang lebih tajam

Obstruksinya: jika $K(PGP^\top)=PK(G)P^\top$ dan suatu automorfisme menukar $i,j$, maka
$K_{ij}=K_{ji}$ dan $K_{ij}=-K_{ji}$, sehingga $K_{ij}=0$.

Audit dokumen program (bukan ingatan): makalah menyatakan ekuivariansi $K_{\rm skew}$ sebagai
fungsi **pasangan** — $K(PGP^\top,\phi\circ P^{-1})=PKP^\top$, dengan $\phi$ urutan-lahir — bukan
sebagai fungsi graf tunggal. Obstruksi berlaku pada bentuk argumen-tunggal. **Tidak ada
kontradiksi.**

Tetapi konsekuensinya lebih kuat daripada sekadar "aman". Karena ruang skew invarian pada benih
berdimensi **nol**, argumen $\phi$ bukan pilihan implementasi yang bisa dihilangkan nanti:
**ketergantungan pada urutan-lahir terbukti WAJIB.** Panah-waktu program ini tak akan pernah
menjadi fungsi dari struktur timeless. Itu menaikkan sebuah caveat yang sudah tercatat
(sektor panah-waktu "kategori-B") menjadi **fakta struktural berteorema**.

### 3.2 Dan ia menjelaskan, pada tingkat teorema, mengapa mesin kita harus melanggar ekuivarians

Bagian §8.2 dokumen: dengan premis pertumbuhan satu-simpul yang ekuivarian, tetangga simpul-baru
harus gabungan orbit; pada $K_N$ hanya ada satu orbit simpul (terverifikasi), sehingga hasilnya
$K_{N+1}$ — fase graf-lengkap lestari selamanya.

Ini menyambung temuan kita sendiri bahwa spektrum benih **degenerat total**, sehingga basis
embedding awal dipilih oleh numerik, bukan struktur. Sekarang jelas mengapa: **setiap** aturan
yang ekuivarian-ketat pada benih simetris menghasilkan dinamika trivial. Pemecah-seri
non-ekuivarian di mesin kita bukan kecerobohan — ia **terpaksa**. Konsekuensinya tegas: P3 dalam
bentuk ekuivarians-ketat tak dapat dipertahankan bersamaan dengan benih simetris dan pertumbuhan
satu-simpul. Salah satu dari tiga harus dilepas.

## 4. Yang paling berharga: kriteria komutan untuk $M_2(\mathbb{C})$

Ini satu-satunya butir yang menyerang **utang aljabar tunggal** yang tersisa setelah CLIF —
premis P1, yang dua kajian terakhir justru melemahkan.

Kriterianya: pada blok real 4-dimensi, jika aljabar unital tertutup-transpose punya komutan tepat
$\mathrm{span}_{\mathbb R}\{I,J\}$ dengan $J^\top=-J$, $J^2=-I$, maka aljabarnya $\cong
M_2(\mathbb{C})$. Alasannya bicommutant: komutan tersebut adalah **lapangan** $\mathbb{C}$, jadi
tak punya proyektor-pusat nontrivial, sehingga aksinya irreducible.

Nilainya: ia mengubah "mengapa $M_2(\mathbb{C})$" dari **postulat** menjadi **properti terukur**
pada operator respons yang berasal dari aturan graf. Itu persis bentuk kemajuan yang program ini
butuhkan — bukan asumsi baru, melainkan uji.

**Tetapi V4 memasang syarat pemakaian yang keras.** Perturbasi $0{,}001$ pada satu generator
melompatkan dim aljabar $8\to16$ dan komutan $2\to1$. Cacah-dimensi adalah invarian **diskret**;
ia tidak kontinu terhadap data. Maka observabel yang sah bukan bilangan bulatnya, melainkan
**celah nilai-singular** persamaan komutan — pada kontrol, celah itu bergerak dari $0$ ke
$4{,}7\times10^{-3}$ sementara nilai-singular lain tetap $\approx2$. Setiap pemakaian kriteria ini
wajib melaporkan celah tersebut, bukan hanya "komutan berdimensi 2".

## 5. Keberatan utama saya: kerangka-pengamat berisiko mengulang kegagalan EMG1

Ini penilaian kritis saya yang tidak ada di dokumen, dan ia menyangkut premis paling dasarnya.

Kerangka ini memerlukan **wilayah akses** $B$. Dokumen mengakui $B$ harus direalisasikan dari
aturan intrinsik, tetapi §5.1 menunjukkan sesuatu yang lebih mengikat: pelestarian struktur
kompleks berlaku **hanya bila pembagian variabel kompatibel dengan $J$**, yaitu bila proyektor
wilayah berkomutasi dengan $J$. Artinya wilayah pengamat harus dipilih **dengan mengetahui $J$**
— struktur yang justru sedang dicari.

Pola ini sudah pernah menghancurkan satu arah di program ini. EMG1 gagal karena kotak
$\mathbb{R}^s$ diam-diam menyumbang **lokalitas** yang kita kira didapat gratis. Di sini,
wilayah-$B$ berisiko diam-diam menyumbang **struktur subsistem** — persis yang kritik-Bell kita
sebut hilang ketika ruang-eigen degenerat tak menentukan keterjeratan.

Maka syarat masuk untuk seluruh Arah-1, Arah-2, dan Arah-4 adalah: **turunkan wilayah akses dari
data intrinsik graf lebih dulu, dan buktikan hasilnya tidak bergantung pada pilihan itu.** Tanpa
itu, respons yang diukur adalah properti pasangan (graf, wilayah-pilihan-kita), bukan properti
graf — dan seluruh bangunan di atasnya mewarisi cacat yang sama dengan $p_L$ HC-M.

Dua keberatan lebih kecil, keduanya sudah disebut dokumennya sendiri dan saya setujui: kerucut
positif pada ruang respons **bukan** kerucut kausal antarperistiwa, dan perturbasi
$uu^\top+(Ju)(Ju)^\top$ belum tentu merupakan pembaruan graf yang sah.

## 6. Apa yang TIDAK disentuh — dan ini yang paling mendesak

Utang teratas program saat ini adalah **B21**: gerbang perluasan-domain mendiskualifikasi
$k$-terdekat-waktu-proper sebagai mekanisme attachment, dan penggantinya belum ada. Dokumen ini
**tidak menawarkan kandidat**. Ia juga tidak memperbaiki **B22** (cap-derajat memusnahkan
$80{,}9\%$ cover) — meskipun §7 memberi alat untuk **mengukur** kerusakan itu secara eksak,
yang berbeda dari memperbaikinya.

Ini bukan celaan terhadap dokumennya; ia memang tidak mengklaim menyelesaikan keduanya. Tetapi
penilaian prioritas harus menyebutkannya: arah yang paling menarik secara intelektual di sini
bukan arah yang paling mendesak secara struktural.

## 7. Peringkat rekomendasi — menurut daya-uji dan kesiapan, bukan ambisi

1. **Gerbang thinning (§7) — adopsi sekarang.** Eksak, murah, tak butuh manifold, berlaku untuk
   semua poset. Ia memformalkan pelajaran B22 menjadi uji-integritas yang dapat dijalankan pada
   setiap prosedur peringkasan: bandingkan $n_m$ hasil sampling dengan $p^2F_C(1-p+pz)$, dan
   ukur selisih ketika sisi-terinduksi dipakai alih-alih orde-terinduksi (pada kontrol $7$-titik,
   selisih $L_1=20358/15625$). Gerbang, bukan hipotesis — kelulusannya tidak membuktikan apa pun
   tentang 4D.
2. **Koreksi bobot $M_{\rm eff}$ (§3) — adopsi sebagai kewajiban, bukan opsi.** Ini identitas,
   bukan usulan. Setiap kali kita membaca spektrum dari graf yang diringkas, tanpa $M_{\rm eff}$
   angkanya bisa salah $4\times$ lipat. Berlaku surut: setiap klaim spektral kita atas graf
   ter-coarse-grain perlu diperiksa ulang terhadap kriteria ini.
3. **Kriteria komutan (§4.2) — jalankan, dengan celah nilai-singular wajib dilaporkan.**
   Satu-satunya rute di dokumen ini yang menyerang P1. Pra-registrasinya harus membekukan ukuran
   blok, ambang celah, dan wilayah probe sebelum data — dan memakai kontrol real, kompleks, serta
   kuaternion seperti yang dokumen sarankan.
4. **Obstruksi ekuivarians (§8) — sudah memberi nilainya; catat dan lanjut.** Ia teorema, bukan
   program kerja. Konsekuensinya (ketergantungan $\phi$ wajib; ekuivarians-ketat tak kompatibel
   dengan benih simetris) masuk ke dokumen-master.
5. **Kerangka pengamat, kestabilan $J$, rute null (§2, §5, §6) — tunda sampai wilayah akses
   diturunkan intrinsik.** Paling ambisius dan paling menarik, tetapi terkunci di belakang
   keberatan §5 di atas. Menjalankannya lebih dulu akan menghasilkan angka yang tak dapat
   dibedakan dari artefak pilihan wilayah.

## 8. Batas-keberlakuan dosir ini

Ini penilaian atas satu dokumen, bukan uji teori. Verifikasi V1–V6 mengikat contoh-berhingga yang
dokumen tentukan (cincin 60 simpul, poset 7 titik, blok real 4-dimensi) dan perhitungan
ruang-invarian mengikat $K_6$, $C_8$, dan $P_6$; tak ada generator Idris yang dijalankan. Batas
komutator §5.2 saya verifikasi pada satu instans acak — ia memang berlaku di sana, tetapi
ketajamannya tidak saya uji. Klaim-literatur dalam dokumen (reduksi Kron, Mori–Zwanzig,
rekonstruksi kuantum, statistik interval causal set) berstatus hasil-impor: dipakai sebagai
rujukan, tidak diturunkan ulang. Dokumen tersebut menyatakan sendiri bahwa kebaruan globalnya
belum terverifikasi, dan saya tidak memverifikasinya.
