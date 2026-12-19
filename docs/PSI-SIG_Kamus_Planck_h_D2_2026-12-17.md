# Kamus Planck: arti $h$ dalam proses D2-diskret kristal $K_4$

*17 Desember 2026. Pra-registrasi `prereg_KamusPlanck_D2_2026-12-17.json`, sha256 `a47bf2f400d08503f166202d791326f34c8c2ac87a91efcd20a7afc1637585d2`, dibekukan 04:45 UTC sebelum hitungan. Permintaan Pak Syams: apakah konstanta $h$ dapat dimasukkan ke hasil-hasil hari ini, karena teori ini diskret.*

## Abstrak

Dalam proses waktu diskret, besaran primitifnya adalah **fase per langkah**. Konstanta Planck masuk sebagai faktor konversi fase ke aksi, dan $h$ adalah aksi satu putaran penuh fase. Dengan panjang sisi $\ell$ dan lama satu langkah $\tau$, semua hasil hari ini dapat ditulis dalam satuan fisik. Hasilnya:

1. Hubungan tanpa parameter antara detak dan panjang: $c\tau/\ell=2\sqrt2\kappa=0{,}4485$.
2. Energi hidup pada lingkaran berkeliling $h/\tau$, dengan relasi eksak $\sin(E\tau/2\hbar)=E_c\tau/2\hbar$.
3. Tiga skala energi bawaan, semuanya berorde $\hbar c/\ell$: trio fermion $3{,}06$, puncak pita $3{,}97$, pita datar $7{,}00$.
4. Skala pelanggaran Lorentz foton: $E_{QG,2}=(1{,}74$–$1{,}91)\,\hbar c/\ell$.
5. Digabung dengan data LHAASO: $\ell\le3\times10^{7}\,\ell_P$, sehingga energi trio $\ge1{,}2\times10^{12}$ GeV.

Butir 5 adalah jawaban baru yang tidak nyaman: trio fermion tidak dapat dibaca langsung sebagai partikel yang dikenal. Teori ini belum memuat satu pun skala energi kecil.

Pemeriksaan ini juga menemukan **galat analisis saya** pada Uji D2-diskret: ramalan $a_0$ yang saya laporkan "gagal" ternyata **benar**. Kode fit saya memakai konvensi harmonik yang berbeda dari rumus pra-registrasi (§4).

## 0. Sambungan dengan dokumen lama

Program sudah memegang tiga hal, dan kamus ini tidak mengubahnya:

- $\hbar=1$ alami: energi dan frekuensi adalah objek spektral yang sama (catatan konstanta; makalah §4.36d).
- Ontologi konstanta: teori tidak menurunkan angka konstanta berdimensi. Ia hanya menurunkan rasio tak berdimensi dan sifatnya.
- Heisenberg A10: $[X,P]=i\hbar(I-L_{\rm sym})$.

Yang baru: proses D2-diskret punya detak $\tau$ yang tegas, sehingga rasio tak berdimensinya dapat dihitung.

## 1. Lema

**Lema 21 (kamus satuan).** Misalkan sisi graf sepanjang $\ell$ dan satu langkah $U_{D2}$ berlangsung $\tau$. Maka
$$c=2\sqrt2\,\kappa\,\frac{\ell}{\tau},\qquad E=\frac{\hbar\,\varepsilon}{\tau},\qquad \mathbf p=\hbar\,\mathbf q,$$
dengan $\varepsilon=\pi-\lvert\text{fase eigen }U\rvert$. Titik energi nol ada di fase $\pi$, tempat ketiga kerucut tak bermassa bertemu; tanda global $U\to-U$ tak teramati.

*Bukti.* Laju IR semua sektor $2\kappa$ satuan koordinat per langkah (A32), dan $\ell=1/\sqrt2$ satuan koordinat. Di IR, $\varepsilon=2\kappa\lvert\mathbf q\rvert$ memberi $E=c\lvert\mathbf p\rvert$. $\square$ *Status: definisi + teorema (A32).*

Akibat: $c\tau/\ell=0{,}448534$. Sinyal perlu $2{,}23$ langkah untuk menempuh satu sisi. Dari tiga skala $(\ell,\tau,\hbar)$, hanya satu yang bebas setelah $c$ dan $\hbar$ dipakai sebagai konversi. Ini sejalan dengan "reduksi 3→1" di §4.36d.

**Lema 22 (relasi arcsin; energi di lingkaran).** Untuk setiap pita tak-datar,
$$\sin\!\frac{E\tau}{2\hbar}=\kappa\sigma=\frac{E_c\,\tau}{2\hbar},$$
dengan $E_c$ energi proses waktu-kontinu. Akibatnya:

- (i) Energi periodik dengan periode $h/\tau$: $E$ dan $E+h/\tau$ adalah keadaan yang sama.
- (ii) Momentum periodik (zona Brillouin). Tiap pita menempati volume ruang fase tepat $h^3$ per sel, dan ada 84 pita per sel.
- (iii) Koreksi waktu-diskret bersifat universal dan superluminal: $E=E_c\,[1+(E_c\tau/\hbar)^2/24+\dots]$. Inilah geser $\kappa^2/3$ pada $a_0$.

*Bukti.* Teorema Szegedy (fase $\pm2\arccos\kappa\sigma$; R2, selisih $10^{-14}$) dan deret $\arcsin$. $\square$ *Status: teorema.*

**Bacaan.** Di teori kontinu, $\hbar$ dimasukkan lewat komutator. Di sini $h$ punya arti geometris: $h/\tau$ adalah keliling lingkaran energi, dan $h^3$ adalah volume ruang fase satu keadaan per sel. "Kuantum" adalah satu putaran penuh fase.

**Proposisi 23 (skala energi bawaan).**

| objek | $\varepsilon$ (rad per langkah) | energi | bila $\ell=\ell_P$ |
|---|---|---|---|
| trio fermion di $\Gamma$ ($\sigma=4$) | $2\arcsin4\kappa=1{,}3743$ | $3{,}064\;\hbar c/\ell$ | $3{,}06\,E_P$ |
| puncak pita tak-datar ($\sigma=2\sqrt6$, titik bipartit) | $1{,}7794$ | $3{,}967\;\hbar c/\ell$ | $3{,}97\,E_P$ |
| pita datar (64 per sel) | $\pi$ | $h/2\tau=7{,}004\;\hbar c/\ell$ | $7{,}00\,E_P$ |
| $E_{QG,2}$ foton, arah ⟨111⟩ sampai ⟨100⟩ | — | $(1{,}740$–$1{,}907)\;\hbar c/\ell$ | $1{,}74$–$1{,}91\,E_P$ |

Konvensi $E_{QG,2}$ sama dengan L1b: $v=c[1-\tfrac32(E/E_{QG,2})^2]$, $E_{QG,2}=\hbar c/(\ell\sqrt{2\lvert\alpha\rvert})$, $\alpha=-\tfrac{13}{80}+\tfrac{\kappa^2}{3}+\tfrac{1}{24}K_4$, $K_4=\sum n_i^4-\tfrac35$.

**Proposisi 24 (yang dikatakan data).** Batas kuadratik LHAASO, $E_{QG,2}>6\times10^{-8}E_P$ (dikutip dari dosir D13; ~~tidak diperiksa ulang~~ *diperiksa 17 Des 2026 sore pada abstrak arXiv:2402.06009*), memberi
$$\ell\le(2{,}9\text{–}3{,}2)\times10^{7}\,\ell_P\approx5\times10^{-28}\ \text{m},$$
dan karena itu energi trio $E_0\ge9{,}6\times10^{-8}E_P\approx1{,}2\times10^{12}$ GeV. Agar $E_0$ sama dengan energi diam elektron, diperlukan $\ell\approx1{,}2\times10^{-12}$ m, yaitu ~~16~~ sekitar 15 orde di atas batas *(koreksi hitung 17 Des 2026 sore: $1{,}2\times10^{-12}$ m lawan $5\times10^{-28}$ m)*. *Status: dibandingkan dengan data (bersyarat pada pembacaan foton siklus dan batas kutipan).*

## 2. Uji

| uji | ramalan beku | hasil | vonis |
|---|---|---|---|
| H1 (buta) | $\sigma_{\max}=2\sqrt6$ di titik bipartit | $4{,}898979486$, selisih $3{,}6\times10^{-15}$; $\mathbf q\cdot e_i=\pi$ | lolos |
| H2 (buta) | $\alpha$ foton langsung = rumus, selisih $<10^{-5}$ | ⟨100⟩ $-0{,}13745072$ ($2{,}9\times10^{-11}$); ⟨111⟩ $-0{,}16522850$ ($2{,}0\times10^{-10}$) | lolos |
| D15 lawan LHAASO, $\ell=\ell_P$ | gugur bila $\min E_{QG,2}<6\times10^{-8}E_P$ | $\min=1{,}74\,E_P$ | lolos, tanpa daya gugur |

## 3. Yang dijawab $h$ dan yang tidak

**Dijawab:**

- Arti $h$ di teori diskret: satu putaran fase; keliling lingkaran energi; volume ruang fase satu keadaan.
- Detak dan panjang terikat oleh $\kappa$, tanpa parameter.
- Pelanggaran Lorentz punya dua sumber yang kini terpisah: kisi ruang (subluminal, bergantung arah) dan detak waktu (superluminal, $(E\tau/\hbar)^2/24$, sama untuk semua sektor).
- Utang "hitung ulang $E_{QG,2}$" lunas.

**Tidak dijawab, dan ini kritik utamanya:**

- Angka $h$ sendiri. Ia faktor konversi, dan sejak SI 2019 nilainya definisi.
- Nilai $\ell$. Tetap satu parameter bebas; data hanya memberi batas atas.
- **Massa kecil.** Semua skala bawaan berorde $\hbar c/\ell$, dan trio fermion berada di atas $10^{12}$ GeV. Membaca trio langsung sebagai elektron atau kuark tertutup oleh Proposisi 24.

**Jalan keluar yang tersedia (belum diuji):**

- (a) Aturan isi vakum: bila vakum mengisi pita sampai titik trio, energi diukur dari titik itu dan eksitasinya tak bercelah. Ini utang lama (Telaah Menyeluruh T5: "belum ada aturan isi vakum").
- (b) Massa dari cacat lewat penekanan eksponensial (program garis-tunneling §4.37–4.38): angka kecil harus lahir dari eksponensial, bukan dari $\hbar c/\ell$.
- (c) Menerima trio sebagai objek berskala Planck.

## 4. Koreksi atas Uji D2-diskret (galat analisis saya)

Rumus pra-registrasi `65e62002` mewarisi konvensi L1b/L1c, $K_4=\sum n_i^4-\tfrac35$. Kode R6 saya memakai $\sum n_i^4$ tanpa $-\tfrac35$. Kedua fit terhubung oleh identitas $a_0^{\rm harm}=a_0+0{,}6\,a_4$.

| sektor | $a_0$ dilaporkan (konvensi keliru) | $a_0$ konvensi prereg | ramalan prereg | selisih |
|---|---|---|---|---|
| skalar | $-0{,}0541174$ | $-0{,}0291174$ | $-\tfrac{3}{80}+\tfrac{\kappa^2}{3}=-0{,}0291174$ | $2{,}6\times10^{-10}$ |
| foton | $-0{,}1791174$ | $-0{,}1541174$ | $-\tfrac{13}{80}+\tfrac{\kappa^2}{3}=-0{,}1541174$ | $1{,}2\times10^{-10}$ |

Jadi **R6 lolos**, dan vonis "gagal sebagian" pada Uji D2-diskret adalah galat konvensi dalam analisis, bukan kegagalan ramalan. Nilai "$-1/16$ dan $-3/16$" adalah $-3/80$ dan $-13/80$ dalam konvensi lain. Reanalisis ini tidak buta, tetapi ia hanya identitas aljabar atas fit yang sama; ambang tidak berubah. Koreksi dijahit ke naskah uji, neraca (A32), makalah §4.43, dan Daftar Utang dengan penanda tersalip.

## 5. Jahitan (selesai 17 Des 2026 sore; semula usulan)

*Dijahit atas persetujuan Pak Syams: register (baris Kamus Planck dan baris trio), neraca v40 (entri B32; D15 diperbarui), Daftar Utang konsolidasi ke-23 (U-Isi-Vakum; kait U-Hierarki-Massa), dan makalah §4.45. Butir usulan semula:*

- **Register:** baris "Kamus Planck proses D2" (teorema + numerik) dan baris "Trio fermion sebagai partikel yang dikenal lewat pembacaan langsung" (tertutup oleh data, bersyarat).
- **Neraca:** entri kelas B untuk pembacaan langsung trio = fermion dikenal; batas $\ell\le3\times10^7\ell_P$ masuk D15.
- **Daftar Utang:** U-Isi-Vakum (aturan isi vakum untuk trio) sebagai utang baru; kaitkan U-Hierarki-Massa.

## Rujukan yang dipakai

- M. Szegedy, FOCS 2004 (korespondensi spektral; diverifikasi numerik R2).
- Dokumen Project: `PSI-SIG_UjiD2_WaktuDiskret_2026-12-17.md`, `PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md` (konvensi $K_4$ dan $E_{QG,2}$, batas LHAASO lewat dosir D13), `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md` (Lema 14c, 15), makalah §4.15, §4.35, §4.36.
- LHAASO Collaboration, *Phys. Rev. Lett.* 133, 071501 (2024), arXiv:2402.06009: batas $E_{QG,2}>6\times10^{-8}E_{\rm Pl}$ (abstrak diperiksa 17 Des 2026 sore).
- Konstanta: $E_P=1{,}2209\times10^{19}$ GeV, $\ell_P=1{,}6163\times10^{-35}$ m (CODATA, dari pengetahuan).

Berkas hitung (lingkungan cloud): `results/KamusPlanck_hasil.json`, `results/prereg/prereg_KamusPlanck_D2.json`.
