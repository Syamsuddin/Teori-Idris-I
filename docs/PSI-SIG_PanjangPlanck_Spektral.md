# Panjang Planck dari Graf Spektral — Uji Utang [K5.1]

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis (wajib dinyatakan): **isolasi-variabel** — hasil memisahkan yang bisa diturunkan dari yang hanya konvensi.*

---

## 1. Pertanyaan

Utang konstanta fundamental (U7, jenjang II daftar-utang) mencantumkan hipotesis **[K5.1]: "1 hop = $l_P$"** sebagai asumsi belum-dibuktikan. Pertanyaan USER: **dapatkah panjang Planck lahir dari graf spektral itu sendiri?**

Ini pertanyaan yang bisa diuji komputasi, bukan retorika — dan jawabannya menyingkap sebuah **jebakan kategori** yang penting bagi seluruh program konstanta.

---

## 2. Pengamatan menentukan: graf itu tak-berdimensi

Graf informasi tidak punya meter. Semua besarannya adalah **angka murni**:
- jarak = jumlah hop (bilangan bulat),
- waktu = jumlah langkah tumbuh (bilangan bulat),
- spektrum $L_{\mathrm{sym}}\in[0,2]$ (tak-berdimensi menurut konstruksi).

**Konsekuensi logis yang tak terhindarkan:** sebuah struktur tanpa-satuan **mustahil** melahirkan angka berdimensi $1{,}616\times10^{-35}$ m tanpa memilih meter dari luar. Menuntut "turunkan $l_P$ dalam satuan SI dari graf" adalah kesalahan kategori — setara menuntut aritmetika melahirkan warna.

Yang **bisa** dilahirkan graf: **satu skala alami tak-berdimensi** — tempat kontinum patah menjadi diskret. Itulah kandidat "panjang Planck" yang sah dalam kerangka ini. Kita ukur skala itu.

---

## 3. Metode: aliran dimensi spektral

Dimensi spektral dari jejak-panas $\Theta(t)=\sum_k e^{-t\lambda_k}$:
$$ d_s(t) = -2\,\frac{d\ln\Theta(t)}{d\ln t}. $$
Waktu difusi $t$ (satuan hop$^2$) memindai skala: $t$ kecil menyelidiki struktur halus (UV), $t$ besar menyelidiki struktur kasar (IR). Aliran $d_s(t)$ mengungkap **di skala berapa** graf tampak berdimensi-$d$ dan **di mana** ia berhenti.

Objek uji — hanya yang benar-benar lahir: `intrinsic_ball_3d` (R8, N=2056), `random_sphere` (N=2000), `poisson_ball3` (N=2000). Spektrum penuh via `numpy.linalg.eigvalsh`.

---

## 4. Hasil

### 4.1 Dua potongan skala, satu plateau kontinum
Aliran $d_s(t)$ (panel a figur) memperlihatkan **tiga rejim**:
- **Potongan UV** ($t\lesssim0{,}5$): $d_s\to0$ — pada skala 1 hop, graf tampak sebagai titik-titik terputus. **Ini analog $l_P$**: skala tempat "ruang" berhenti mulus dan diskretisasi terungkap.
- **Plateau kontinum** ($1\lesssim t\lesssim30$): $d_s$ mendekati dimensi manifold — bola-2D acak $\to\approx2$, bola-3D intrinsik & Poisson-3D $\to\approx3$. Di sinilah "ruang klasik" hidup.
- **Potongan IR** ($t\gtrsim30$): $d_s$ menyimpang (naik/turun) karena ukuran-hingga — difusi mencapai diameter objek.

Jadi graf **memang** punya skala-UV alami. Pertanyaan berikutnya menentukan maknanya.

### 4.2 Uji kritis: apakah skala-UV = panjang absolut, atau rasio?
Saya perhalus diskretisasi **manifold yang sama** (bola-2D), menaikkan $N$: 500 → 4000. Jika "1 hop" adalah panjang absolut tetap, pemisahan UV–IR harus **konstan**. Jika graf hanya memfiksasi **rasio**, pemisahan harus **melebar** seperti $N^{1/d}$.

| $N$ | pemisahan skala $\sqrt{\lambda_{\rm med}/\lambda_1}\propto D/a$ |
|---:|---:|
| 500 | 9,0 |
| 1000 | 12,5 |
| 2000 | 17,4 |
| 4000 | 24,4 |

Fit: **pemisahan $\sim N^{0{,}479}$**, cocok tajam dengan prediksi $N^{1/d}$ untuk $d=2$ (eksponen $0{,}5$).

**Interpretasi tegas:** graf memfiksasi **rasio diameter/spacing** $D/a\sim N^{1/d}$ — **bukan** panjang absolut. "1 hop" hanya bermakna **relatif** terhadap ukuran total. Perhalus meshnya, dan "panjang Planck dalam hop" menyusut relatif terhadap diameter; tak ada skala absolut yang terkunci.

---

## 5. Vonis

**Graf spektral MELAHIRKAN sebuah skala-UV alami (potongan diskret di $d_s\to0$), TETAPI skala itu tak-berdimensi dan hanya bermakna sebagai rasio terhadap skala IR — ia BUKAN panjang absolut.**

Ini menjatuhkan hipotesis naif [K5.1] "1 hop $= l_P$" dalam bentuk kuatnya, sekaligus menyelamatkan bentuk lemahnya yang benar:

| klaim | vonis |
|---|---|
| "1 hop = $1{,}6\times10^{-35}$ m" (absolut) | 🔴 **kesalahan kategori** — graf tak-berdimensi, tak mungkin |
| "graf punya skala-UV alami (diskretisasi)" | 🟢 **benar & terukur** — $d_s\to0$ di $t\lesssim0{,}5$ |
| "skala itu rasio, bukan absolut" | 🟢 **terbukti** — pemisahan $\sim N^{0{,}479}\approx N^{1/d}$ |
| "penyematan $l_P$ butuh input luar (1 konstanta dimensi)" | 🟢 **konsekuensi** — bijeksi $(c,\hbar,G)\leftrightarrow(l_P,t_P,m_P)$ |

**Cara $l_P$ masuk secara jujur:** karena $(c,\hbar,G)$ dan $(l_P,t_P,m_P)$ adalah **bijeksi** (terverifikasi: rasio pemulihan $1{,}0000000000$), menyematkan $l_P$ = memilih **satu** skala dimensi dari luar. Teori tak menurunkannya; ia **mengkalibrasi** ke sana. Yang teori berikan adalah **struktur**: satu skala-UV, satu skala-IR, dan rasio di antaranya yang ditentukan dinamika.

---

## 6. Apa yang benar-benar bisa dikerjakan (bukan yang terlihat)

Temuan ini **mempersempit** utang konstanta menjadi target yang jujur:

1. **Kalibrasi tunggal, bukan penurunan.** Sematkan $l_P$ dengan **satu** pilihan (mis. spacing $a\equiv l_P$), lalu **semua** panjang lain teori menjadi prediksi relatif. Ini sah dan tak-sirkular — asalkan dinyatakan sebagai kalibrasi.
2. **Rasio tak-berdimensi = konten sejati.** Yang bermakna fisis bukan $l_P$ absolut melainkan **rasio** seperti (panjang gelombang mode / diameter), (skala-UV / skala-IR). Ini bisa diprediksi tanpa input satuan.
3. **Kaitan ke $c$ (sudah 🟢).** Kerucut R3c memfiksasi rasio ruang/waktu $=c$. Digabung dengan kalibrasi $l_P$, teori memfiksasi **2 dari 3** skala dasar; skala massa ($m_P$/$G$) tetap menunggu R3k.

---

## 7. Kaitan ke daftar utang

- **[K5.1] diperjelas:** bukan "buktikan 1 hop $=l_P$" (mustahil), melainkan "**kalibrasi** $l_P$ sebagai spacing, prediksi rasio". Utang berubah dari 🔴-tak-mungkin menjadi 🟢-terdefinisi.
- **U7 (konstanta) diperhalus:** target sah = rasio tak-berdimensi + neraca jembatan-dimensi (fiksasi 2 dari 3 skala). Bukan "turunkan $\hbar,G$ SI".
- **Prasyarat $G$ tetap terhalang R3k** (U2): normalisasi $1/16\pi G$ butuh $a_1$ tepercaya di blok-4.

---
*Sumber: `tifpy_generative` v10 (`intrinsic_ball_3d`, `random_sphere`, `poisson_ball3`); heat-trace spektrum-penuh; sapuan $N\in\{500,1000,2000,4000\}$. Neraca bijeksi konstanta ↔ Planck via CODATA 2018. Figur: `planck_length_spectral.png`.*