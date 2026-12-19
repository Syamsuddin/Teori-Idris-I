# PSI-0 dan kiralitas graf lengkap — bukti umum dan rumusan postulat

*10 Desember 2026. Dokumen kerja, belum dijahit ke neraca. Pemeriksaan numerik: penstabil dan determinan pada H1 untuk K4–K8
(sel uji keunikan dan sel lanjutannya, berkas `uji_keunikan_K4.json`). Pra-registrasi uji keunikan: sha256 `d04f993f`.*

## 1. Teorema (kiralitas kristal graf lengkap)

**Pernyataan.** Kristal penutup abelian maksimal dari graf lengkap $K_n$ ($n\ge3$) bersifat kiral, yaitu tak punya simetri
yang membalik orientasi, **jika dan hanya jika $n$ genap**.

**Bukti.** Beri setiap sisi $\{i,j\}$ orientasi $i\to j$ untuk $i<j$. Misalkan $C_1=\mathbb R^E$, $C_0=\mathbb R^V$, dan
$\partial:C_1\to C_0$ operator batas. Ruang siklus $H_1=\ker\partial$ berdimensi $\beta_1=\binom{n-1}{2}$. Setiap
$\pi\in\mathrm{Aut}(K_n)=S_n$ bekerja pada $C_0$ sebagai matriks permutasi $P_\pi$ dan pada $C_1$ sebagai permutasi bertanda.
$\partial$ ekuivarian terhadap aksi ini.

1. *Barisan eksak.* Karena $K_n$ terhubung, $0\to H_1\to C_1\xrightarrow{\partial}C_0^{0}\to0$ eksak, dengan $C_0^0$ subruang
   jumlah-nol. Determinan multiplikatif pada barisan eksak ekuivarian, jadi
   $\det_{C_1}(\pi)=\det_{H_1}(\pi)\cdot\det_{C_0^0}(\pi)$.
2. *Ruang simpul.* $C_0=C_0^0\oplus\mathbb R\mathbf 1$, dan $\pi$ bekerja trivial pada $\mathbf 1$. Maka
   $\det_{C_0^0}(\pi)=\det P_\pi=\mathrm{sgn}(\pi)$.
3. *Ruang sisi.* Pemetaan $e_{ij}\mapsto e_i\wedge e_j$ ($i<j$) adalah isomorfisme ekuivarian $C_1\cong\Lambda^2\mathbb R^n$,
   karena $\pi(e_i\wedge e_j)=e_{\pi i}\wedge e_{\pi j}$ membawa tanda yang sama dengan pembalikan orientasi sisi. Menurut
   teorema Sylvester–Franke, $\det\Lambda^kA=(\det A)^{\binom{n-1}{k-1}}$, sehingga $\det_{C_1}(\pi)=\mathrm{sgn}(\pi)^{\,n-1}$.
4. Gabungan ketiganya: $\det_{H_1}(\pi)=\mathrm{sgn}(\pi)^{n-1}\cdot\mathrm{sgn}(\pi)=\mathrm{sgn}(\pi)^{\,n}$.

Untuk $n$ genap determinan selalu $+1$. Untuk $n$ ganjil setiap transposisi memberi $-1$. Semua automorfisme graf terangkat ke
penutup abelian maksimal, dan pada realisasi standar grup titik kristal adalah citra $\mathrm{Aut}(X)$ di
$GL(H_1)$, ortogonal terhadap metrik realisasi standar (Kotani–Sunada; hasil impor). Kristal kiral persis bila tak ada elemen
berdeterminan $-1$. $\square$

**Cek numerik.** K4 kiral, K5 tidak, K6 kiral, K7 tidak, K8 kiral, sesuai $\mathrm{sgn}(\pi)^n$.

**Contoh terkecil yang terang.** Pada $K_3$ ($\beta_1=1$), transposisi membalik arah satu-satunya siklus. Itulah simetri cermin.

## 2. Akibat: menu dimensi dari bibit lengkap

Di bawah PSI V (dimensi = $\beta_1$), bibit lengkap memberi $\beta_1(K_n)=\binom{n-1}{2}$:

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| dimensi $\beta_1$ | 0 | 1 | **3** | 6 | 10 | 15 | 21 |
| kiral | ya (trivial, tanpa siklus) | tidak | **ya** | tidak | ya | tidak | ya |

**Korolar.** Di antara bibit lengkap yang punya siklus, yang terkecil dan kiral adalah $K_4$, dengan dimensi $3$.
Kiralitas inilah yang menyingkirkan alam semesta satu dimensi ($K_3$).

## 3. Rumusan prinsip jalur kedua (kandidat, bukan pengganti PSI III–IV)

**PSI-0 (Informasi minimal).** Bibit hanya memuat informasi minimal: banyaknya unsur. Kekayaan informasi alam semesta lahir dari proses di atasnya, bukan disimpan di bibit. Setiap pasangan unsur berelasi
tepat satu kali: tanpa relasi rangkap ("berapa kali" adalah informasi), tanpa relasi diri, dan tanpa pilihan siapa
berelasi dengan siapa. Akibatnya bibit adalah graf lengkap $K_n$.

**PSI-K (Kiralitas).** Kristal yang lahir dari bibit tidak punya simetri cermin.

**PSI-M (Kehematan).** Di antara bibit yang memenuhi postulat lain dan punya siklus, alam mengambil yang terkecil.

**Teorema-akibat.** PSI-0 ∧ PSI-K ∧ PSI-M ⇒ bibit $=K_4$. Bersama PSI V, ruang berdimensi $3$.

**Jalur kedua (bebas kiralitas).** PSI-0 ∧ inti (derajat $\ge3$) ∧ PSI-M juga memberi $K_4$. Jadi $K_4$ ditentukan berlebih:
hasilnya kokoh, tetapi kiralitas belum satu-satunya alasan.

## 4. Status jujur

- **Koreksi (10 Des 2026):** di makalah PSI v1.0, K4 sudah berstatus teorema (Proposisi 1, dari PSI III ketahanan siklus
  dan PSI IV minimalitas), bukan postulat. Jalur PSI-0 ∧ PSI-K ∧ PSI-M karenanya adalah **jalur seleksi kedua yang
  independen**, bukan pengganti postulat K4. Nilainya: tiga himpunan prinsip yang berbeda sampai pada bibit yang sama.
- **PSI V tetap postulat terpisah.** Teorema ini tidak menurunkannya.
- **Kiralitas kristal bukan kiralitas Model Standar.** Teorema Nielsen–Ninomiya: jumlah kiralitas di kisi tetap nol.
  PSI-K memberi kristal tanpa cermin, belum memberi kekidalan bersih.
- **Kebaruan.** Pola $\det=\mathrm{sgn}^n$ adalah aljabar baku; kemungkinan besar sudah dikenal, belum ditelusuri di literatur.
  Kebaruan yang mungkin ada terletak pada tafsiran fisisnya (kiralitas menyingkirkan 1D), bukan pada aljabarnya.

## 5. Titik gugur

- PSI-0 gugur bila ada alasan fisis kuat bahwa bibit harus memuat relasi rangkap atau relasi tak-lengkap.
- PSI-K tak punya taruhan empiris sampai ada jembatan dari kiralitas kristal ke kiralitas fermion. Sebelum itu, ia
  prinsip seleksi, bukan ramalan.
- Ramalan yang dapat diuji kemudian: kristal $K_4$ (bukan intan) harus muncul sebagai substrat. Pembedanya sudah ada di
  neraca, yaitu D13: pola birefringen nol tepat di enam sumbu kubik, khas grup titik kiral $O$.
