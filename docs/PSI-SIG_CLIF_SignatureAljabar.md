# CLIF — Signature dari aljabar-pembagi: $\mathrm{Cl}^0\cong M_2(\mathbb{C})$ HANYA pada Lorentzian $n{=}4$

*Protokol `analitik-matematis`; lema-dulu (bukti manual `CLIF_bukti.md` ditulis sebelum mesin),
komputasi $=$ uji-jatuh. Pra-registrasi `handoff/prereg_CLIF.json` (sha256 `d3420db9`,
2026-07-31T22:36:09Z). **Kejujuran pra-prereg:** tabel $n{=}4$ lima-signature dan identitas
$\dim_{\mathbb{R}}\mathrm{Cl}^0{=}2^{n-1}$ sudah dihitung SEBELUM prereg saat penyaringan-opsi —
tak diklaim sebagai prediksi-beku; prereg mengikat enumerasi-penuh, sweep $n{\le}6$, simplicity
via idempoten, kasus-tepi, dan bukti manual.*

## 1. Pernyataan

**CLIF-a (klasifikasi; TEOREMA tanpa syarat).**
$$\{(p,q) : \mathrm{Cl}^0(p,q)\cong M_2(\mathbb{C})\} = \{(3,1),\ (1,3)\}$$
yaitu **tepat signature Lorentzian dengan $n{=}4$**.

**CLIF-b (rute-penuh; TEOREMA $+$ koreksi-lingkup).**
$$\{(p,q) : \mathrm{Cl}(p,q)\cong M_2(\mathbb{C})\} = \{(3,0),\ (1,2)\}$$
yaitu $n{=}3$ — **realisasi-bersaing yang sah**.

**CLIF-c (LEMA-BERSYARAT).** JIKA (P1) aljabar-substrat $\cong M_2(\mathbb{C})\cong
\mathbb{C}\otimes\mathbb{H}$ DAN (P2) ia direalisasikan sebagai subaljabar-**genap**
$\mathrm{Cl}^0$ dari ruang-kuadratik non-degenerat, MAKA cacah-dimensi **tepat 4** dan signature
**tepat Lorentzian $3{+}1$** — tanpa kebebasan-parameter.

**Titik-gagal (dibekukan):** ada $(p,q)$ dengan $p{+}q\ne4$ memberi $\mathrm{Cl}^0\cong
M_2(\mathbb{C})$, atau $(p,q)$ non-Lorentzian dengan $p{+}q{=}4$ memberi aljabar simple.

## 2. Status hipotesis

| label | isi | status |
|---|---|---|
| H-lit-1 | $\mathrm{Cl}(p,q)$ non-degenerat semisimple | [DIWARISI, konsekuensi diverifikasi mesin] |
| H-lit-2 | Wedderburn: simple dim-hingga atas $\mathbb{C}$ $=M_k(\mathbb{C})$ | [DIWARISI] |
| P1 | substrat-PSI $\cong M_2(\mathbb{C})$ | **[TERBUKA]** |
| P2 | realisasi via subaljabar-genap | **[ASUMSI-bermotivasi]** |

## 3. Bukti (ringkas; lengkap di `CLIF_bukti.md`)

1. **Dimensi.** $\dim_{\mathbb{R}}\mathrm{Cl}{=}2^n$, $\dim_{\mathbb{R}}\mathrm{Cl}^0{=}2^{n-1}$.
   Karena $\dim_{\mathbb{R}}M_2(\mathbb{C}){=}8$: rute-genap memaksa $n{=}4$, rute-penuh $n{=}3$ —
   **tepat satu nilai masing-masing**, menutup semua $n$ lain tanpa menghitung tipe-aljabar.
2. **Sentralitas.** $g_a\omega=(-1)^{n-1}\omega g_a$. Untuk $n$ genap $\omega$ antikomut dengan
   tiap generator, sehingga komut dengan setiap elemen berderajat-genap: $\omega$ **sentral di
   $\mathrm{Cl}^0$** (tapi bukan di $\mathrm{Cl}$ penuh).
3. **Kuadrat.** $\omega^2=(-1)^{n(n-1)/2}(-1)^q$; pada $n{=}4$ ini menjadi $\omega^2=(-1)^q$.
4. **Dikotomi.** $\omega^2{=}-1$ ($q$ ganjil) $\Rightarrow$ pusat $\cong\mathbb{C}$, sebuah
   **lapangan** $\Rightarrow$ tak ada idempoten non-trivial $\Rightarrow$ (dengan H-lit-1)
   komponen-simple **tunggal** $\Rightarrow$ simple atas $\mathbb{C}$ berdimensi-$\mathbb{C}$ $4$
   $\Rightarrow$ (H-lit-2) $M_2(\mathbb{C})$. Sebaliknya $\omega^2{=}+1$ $\Rightarrow$
   $e_\pm{=}(1\pm\omega)/2$ idempoten-pusat ortogonal $\Rightarrow$ aljabar **pecah dua blok**
   dim $4$, pusat $\mathbb{R}\oplus\mathbb{R}$ $\Rightarrow$ bukan $M_2(\mathbb{C})$.
5. Gabungan 1+4 memberi CLIF-a. Rute-penuh (via kelas $p-q \bmod 8$) memberi CLIF-b.

Motivasi P2 (**argumen, bukan bukti**): objek-orientasi yang program ini miliki,
$K_{\rm skew}$, **antisimetrik**; objek antisimetrik berjenis **bivektor**; dan bivektor
membangkitkan tepat $\mathrm{Cl}^0$ — tempat $\mathrm{Spin}(p,q)$ hidup.

## 4. Uji-jatuh: enam uji, semua lolos

![CLIF: pseudoskalar memisahkan Lorentzian; sweep lengkap; kartu-vonis]({{artifact:18498df5-474b-479e-b7ba-70eab131eee6}})

| uji | isi | hasil |
|---|---|---|
| T1 | $\dim_{\mathbb{R}}$ untuk 25 signature ($n{=}2$–$6$) | $2^n$ dan $2^{n-1}$ cocok **25/25**, nol pelanggar |
| T2 | $\omega$ sentral di $\mathrm{Cl}^0$; formula $\omega^2$ | cocok **25/25**; sentralitas berlaku tepat untuk $n$ genap |
| T3 | simplicity via **idempoten-pusat** (bukan hanya dim-pusat) | $\omega^2{=}+1$: $e_\pm$ memecah $4{+}4$; $\omega^2{=}-1$: tak ada; ketertutupan-real residu $=0$ |
| T4 | sweep lengkap $n{\le}6$ | genap: $\{(3,1),(1,3)\}$; penuh: $\{(3,0),(1,2)\}$ |
| T5 | kasus-tepi $n$ ganjil, $n{=}2$ | $\omega$ berderajat-ganjil $\Rightarrow$ **tak di $\mathrm{Cl}^0$**; induksi naif tak berlaku — tertangkap |
| T6 | kontrol-negatif $\mathbb{H}\oplus\mathbb{H}$, $M_2(\mathbb{R})\oplus M_2(\mathbb{R})$ | **kedua ditolak** (dim 8 tapi tak-simple) $\Rightarrow$ kriteria membedakan |

Tak satu pun titik-gagal terpicu.

## 5. Dua kejujuran yang menahan klaim

**(i) P1 terbuka, dan koreksi atas dosir sebelumnya.** Yang benar-benar terverifikasi di program
ini adalah hasil **negatif**: satu $J^2{=}-I$ memberi komutan $U(1)$ saja; $SU(2)$ **menuntut**
struktur kuaternionik ($J_1J_2{=}J_3$). Langkah "maka substrat **adalah** $\mathbb{C}\otimes
\mathbb{H}$" **belum diturunkan** — ia inferensi bersyarat dari keharusan grup-gauge SM, yang
merupakan **masukan empiris**, bukan konsekuensi postulat-informasi. Dosir-tinjauan
`PSI-SIG_Dosir_TinjauanDimensiSignature.md` menuliskannya seolah tegak; **dikoreksi**.

**(ii) Rute-penuh adalah realisasi-bersaing.** $\mathrm{Cl}(3,0)\cong M_2(\mathbb{C})$ (aljabar
Pauli) memberi $n{=}3$. Ia tidak dilaporkan sebagai gangguan kecil: tanpa P2, kesimpulan "$3{+}1$"
**tidak dapat ditarik**. Catatan-konteks (bukan pembelaan): dalam formalisme paravektor,
$\mathrm{Cl}(3,0)$ justru dipakai mendeskripsikan ruang-waktu $3{+}1$ — jadi rute-penuh tak
menunjuk fisika bertentangan, tetapi ia realisasi berbeda dan wajib disebut.

## 6. Konsekuensi: dua utang menjadi satu

Sebelum CLIF, utang-$d{=}4$ punya dua lapis tanpa mekanisme: **cacah** (mengapa 4) dan
**signature** (mengapa satu tanda-minus; celah terlebar — tak ada program menurunkannya).
CLIF-c menyatukan keduanya: **keduanya keluar dari satu premis-aljabar**, dan tak ada
kebebasan-parameter di antaranya. Utang berubah bentuk — dari dua pertanyaan-geometris menjadi
**satu pertanyaan-aljabar: mengapa $M_2(\mathbb{C})$?** — dan pertanyaan-aljabar berhingga serta
dapat diperiksa, sedangkan "turunkan dimensi dari dinamika" sudah tiga dekade buntu.

Lanjutan yang dituntun langsung: **KAP** (turunkan struktur dari batas-kapasitas informasi),
karena ia menyerang P1 dari sisi PSI — apa yang **memaksa** aljabar, bukan apa yang **cocok**.

## 7. Batas-keberlakuan

Vonis mengikat aljabar Clifford **real** atas ruang-kuadratik **non-degenerat** (kasus degenerat
tak diperiksa). Verifikasi eksak pada representasi-$\gamma$ eksplisit untuk 25 signature
$n{=}2$–$6$; $n{>}6$ ditutup oleh argumen-dimensi $2^{n-1}$, tak dihitung matriks-per-matriks.
CLIF-b memakai klasifikasi $p-q \bmod 8$ [DIWARISI] untuk $n{=}3$, dengan hasil-lolosnya
diverifikasi mesin. **Yang TIDAK diklaim:** signature tidak diturunkan dari postulat-informasi
(hanya dari premis-aljabar); tak ada dinamika (lema memilih signature, bukan persamaan-medan);
tak ada kaitan ke capaian-4/4 HC-M yang berada di lapis-graf, bukan lapis-aljabar. Karena P1
[TERBUKA] dan P2 [ASUMSI], CLIF-c **wajib disebut lema-bersyarat**, bukan teorema.
