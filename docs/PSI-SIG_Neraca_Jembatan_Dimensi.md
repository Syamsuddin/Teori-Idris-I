# Neraca Jembatan-Dimensi — Formalisasi Potongan U7

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **isolasi-variabel** — memisahkan derajat-kebebasan yang difiksasi teori dari yang butuh kalibrasi luar.*

---

## 1. Tujuan dan lingkup

Ini potongan utang konstanta fundamental (U7) yang **prasyaratnya kini lengkap** — tak bergantung R3k. Ia menjawab dua hal:

1. **Neraca jembatan-dimensi:** berapa banyak dari tiga derajat-kebebasan dimensi dasar $(L,T,M)$ yang **difiksasi** teori secara intrinsik, dan mana yang masih terbuka.
2. **Analisis dimensional sebagai *guidance*:** kerangka Buckingham-Π yang, untuk **setiap** besaran fisis yang akan dicari, menyatakan dengan tegas apa yang bisa **diprediksi** teori vs apa yang hanya **kalibrasi** satuan.

Latar: dokumen `PSI-SIG_PanjangPlanck_Spektral.md` sudah menunjukkan graf melahirkan skala-UV alami **tak-berdimensi** (rasio, bukan panjang absolut). Dokumen ini memformalkan konsekuensinya menjadi aturan kerja.

---

## 2. Prinsip: satuan bukan fisika

**Teorema Buckingham-Π** (kanonik): setiap hukum fisis yang sah dapat ditulis
$$ Q = \underbrace{(c^{a}\,\hbar^{b}\,G^{d})}_{\text{prefaktor dimensi}} \times \underbrace{\Pi}_{\text{fungsi tak-berdimensi}}, $$
di mana prefaktor **hanya** membawa satuan dan $\Pi$ membawa **seluruh isi fisika**. Konsekuensi bagi teori tanpa-satuan seperti SIG:

> Graf (jarak = hop, waktu = langkah, spektrum $\in[0,2]$) hanya bisa menghasilkan **$\Pi$** — bilangan murni. Ia **tak pernah** bisa menghasilkan prefaktor berdimensi tanpa memilih satuan dari luar. Maka: **tugas teori = memprediksi $\Pi$; peran konstanta = kalibrasi prefaktor.**

Ini bukan kelemahan — ini pembagian kerja yang benar. Menuntut teori "menurunkan $\hbar$ dalam joule-detik" adalah menuntutnya melahirkan satuan, bukan fisika.

---

## 3. Aljabar dimensi (terhitung eksak)

Matriks dimensi kolom $(c,\hbar,G)$ atas baris $(L,T,M)$:
$$ [c]=LT^{-1},\quad [\hbar]=ML^2T^{-1},\quad [G]=M^{-1}L^3T^{-2} $$
$$ M=\begin{pmatrix} 1&2&3\\ -1&-1&-2\\ 0&1&-1\end{pmatrix},\qquad \det M=-2\neq0. $$

**Determinan tak-nol ⇒ $(c,\hbar,G)$ basis lengkap & independen** untuk $(L,T,M)$. Membaliknya memberi eksponen skala-Planck (terverifikasi eksak vs CODATA 2018, rasio pemulihan $1{,}0000000000$):

| skala | $c$ | $\hbar$ | $G$ | rumus baku |
|---|:---:|:---:|:---:|---|
| $l_P$ ($L$) | $-3/2$ | $1/2$ | $1/2$ | $\sqrt{\hbar G/c^3}$ |
| $t_P$ ($T$) | $-5/2$ | $1/2$ | $1/2$ | $\sqrt{\hbar G/c^5}$ |
| $m_P$ ($M$) | $1/2$ | $1/2$ | $-1/2$ | $\sqrt{\hbar c/G}$ |

**Karena matriks invertibel, $(c,\hbar,G)\leftrightarrow(l_P,t_P,m_P)$ adalah bijeksi.** Memilih tiga konstanta = memilih tiga skala. Tak ada kebebasan tambahan; tak ada yang "diturunkan" dari yang lain tanpa input.

---

## 4. Neraca jembatan: teori memfiksasi 2 dari 3

Tiga derajat-kebebasan dimensi $(L,T,M)$, status masing-masing dalam teori:

| DOF | status | mekanisme | vonis |
|---|---|---|---|
| **Panjang $L$** | 🟢 **dikunci** | kalibrasi $l_P\equiv a$ (spacing hop). Bukan penurunan — *pilihan* tunggal yang sah (bijeksi §3). Semua panjang lain → prediksi relatif. | [K5.1] terdefinisi |
| **Waktu $T$** | 🟢 **diturunkan** | $T=L/c$; $c$ = kemiringan kerucut cahaya R3c (korelasi front vs $c\cdot t$ $=1{,}0000$, $c=1$ kanonik). | konten sejati |
| **Massa $M$** | 🔴 **terbuka** | butuh $G$ via normalisasi aksi-EH $1/16\pi G$ dari koefisien $a_1$. Terhalang **R3k** (hub blok-4 merusak $a_1$). | tunggu U2 |

**Hasil: 2 dari 3 skala dasar difiksasi.** Panjang lewat kalibrasi tunggal (sah, tak-sirkular), waktu lewat $c$ intrinsik. Skala massa menunggu sektor gravitasi bersih.

> Sebelum kerja ini, seolah ada **tiga** utang konstanta terpisah ($\hbar$, $c$, $G$). Neraca menunjukkan sebenarnya hanya ada **satu kalibrasi** ($l_P\equiv a$) + **satu prediksi sudah-ada** ($c$) + **satu utang sejati** ($G$, = R3k). Ini penyederhanaan besar.

---

## 5. Guidance: tabel prediksi-vs-kalibrasi per besaran

Untuk setiap besaran yang akan dicari, faktorkan dulu prefaktor Planck-nya (terhitung dari $M^{-1}$). Yang tersisa ($\Pi$) adalah target prediksi teori:

| besaran dicari | dimensi | prefaktor $c^a\hbar^bG^d$ | apa yang teori prediksi ($\Pi$) |
|---|---|---|---|
| panjang (mis. $l$-minimal) | $L$ | $c^{-3/2}\hbar^{1/2}G^{1/2}$ | rasio $l/l_P$ (mis. skala-UV / diameter) |
| selang waktu | $T$ | $c^{-5/2}\hbar^{1/2}G^{1/2}$ | rasio langkah / $t_P$ |
| massa / celah energi | $M$ | $c^{1/2}\hbar^{1/2}G^{-1/2}$ | rasio $m/m_P$ (butuh $G$ → R3k) |
| kecepatan sinyal | $LT^{-1}$ | $c$ | **sudah**: $\Pi=1$ ⇒ kerucut R3c |
| aksi | $L^2T^{-1}M$ | $\hbar$ | struktur aksi tak-berdimensi ($e^{-iS/\hbar}$) |
| kopling $\alpha$ | — (murni) | $1$ | **seluruhnya $\Pi$** — hadiah sejati, tak butuh satuan |

**Cara pakai (aturan kerja ke depan):**
1. Besaran dengan prefaktor $=1$ atau $=c$ (baris 4, 6) → **prediksi murni**, prasyarat lengkap sekarang.
2. Besaran ber-$G$ (baris 3) → **tunggu R3k**.
3. Besaran ber-panjang/waktu (baris 1,2) → **prediksikan rasionya**, jangan nilai absolutnya; kalibrasi $l_P\equiv a$ menutup sisanya.

**Implikasi paling tajam:** $\alpha$ (konstanta struktur-halus) adalah **murni $\Pi$** — bilangan tak-berdimensi. Ia satu-satunya "konstanta" yang, bila lahir, adalah **kemenangan tanpa-kalibrasi** sejati. Tapi ia butuh sektor gauge (#6, level 0) — jadi target jangka-panjang, dan memaksanya kini = numerologi (melanggar anti-ad-hoc).

---

## 6. Vonis

- **Neraca jembatan diformalkan:** teori memfiksasi **2 dari 3** skala dimensi dasar — panjang (kalibrasi $l_P\equiv a$) dan waktu ($T=L/c$, $c$ intrinsik R3c). Skala massa terbuka, = utang R3k.
- **Guidance dimensional dibangun:** setiap besaran kini punya "label" — apakah ia prediksi murni ($\Pi$), prediksi-rasio, atau terhalang $G$. Ini mencegah kesalahan kategori (mengejar nilai absolut yang mustahil) dan mengarahkan usaha ke $\Pi$ yang sah.
- **U7 diperjelas & disederhanakan:** dari "tiga utang konstanta" menjadi "satu kalibrasi + satu prediksi-ada + satu utang-R3k". Potongan berprasyarat-lengkap (kalibrasi $L$, prediksi via $c$) **selesai** di dokumen ini; sisa ($G$, $\alpha$) tertahan pada R3k dan gauge.

**Langkah wajar berikut untuk menuntaskan U7:** begitu R3k (U2) beres, baca $G$ dari normalisasi $a_1$ → skala massa terkunci → **3 dari 3** skala difiksasi, dan teori bisa memprediksi celah-energi absolut (bukan hanya rasio).

---
*Terhitung: matriks dimensi $3\times3$ ($\det=-2$), inversi eksak via `fractions.Fraction`, verifikasi monomial vs CODATA 2018 (rasio $1{,}0000000000$ ketiga skala). Figur: `dimensional_bridge.png`. Sumber terkait: `PSI-SIG_PanjangPlanck_Spektral.md`, `PSI-SIG_Daftar_Utang_ToE.md` (U7), R3c (kerucut → $c$), R3i/R3j (aksi-EH → $G$).*