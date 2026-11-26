# Arah (1) — Materi dari Graf: Keadaan-Terikat pada Cacat Topologis

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc (tak ada medan/potensial eksternal) · tanpa rotasi Wick*
*Cabang vonis: **positif-kuat → konjektur presisi** (keadaan-terikat sejati: PR & ξ konvergen, gap 48× spasi) + **isolasi-variabel** (cacah aditif hanya saat cacat terpisah-spektral; rapat → hibridisasi) + **negatif-tegas** (disklinasi lemah TIDAK mengikat; hanya kekosongan).*

---

## 0. Tujuan & definisi falsifiabel "partikel"

Syarat ToE #5 (materi) masih 0: kita punya panggung (ruang-waktu) tapi belum ada aktor. Arah ini menguji apakah **materi lahir dari graf sendiri** — bukan ditempel dari luar.

**Definisi operasional partikel (di SIG):** sebuah *keadaan-terikat* — mode eigen $L_{\mathrm{sym}}$ yang (i) **terlokalisasi** (rasio-partisipasi PR $\ll N$), (ii) **stabil** (PR & panjang-lokalisasi $\xi$ konvergen saat $N\to\infty$, bukan buyar), (iii) **terisolasi spektral** (dipisah gap dari kontinum), (iv) ber-**rest-energi** tetap ($\lambda_b$, karena $\hbar=1$), dan (v) ber-**cacah terkonservasi** (bilangan-kuantum aditif). Kegagalan salah satu = bukan partikel. Ini uji yang bisa jatuh.

**Sumber non-ad-hoc:** cacat **topologis** pada graf itu sendiri — bukan sumur potensial eksternal. Ini menyambung ke R3i (kelengkungan = topologi via $\chi$).

---

## 1. Konstruksi (satu variabel terisolasi)

Kerucut tersegitiga: cincin $k$ punya $q\cdot k$ simpul. **$q=6$ datar (kontrol, tanpa cacat)**, $q=5$ disklinasi positif, $q=7$ negatif — konstruksi identik, satu variabel. Diuji juga: **kekosongan** (vacancy, satu simpul-informasi dibuang di bulk datar) dan **gumpalan** (hub lokal ekstra-terhubung). Semua bulk median-derajat 6; cacat = penyimpangan lokal tunggal.

---

## 2. Hasil

### 2.1 NEGATIF-TEGAS: disklinasi & gumpalan tidak mengikat
Disklinasi ($q=5,7$): PR minimum ~24–33 dari $N\approx1000$, dan **semua mode PR-rendah duduk di tepi cakram** ($\langle r\rangle\approx0{,}99$), bukan di apex. Gumpalan-hub: mode terlokalisasi juga di tepi. Band-atas $\lambda_{\max}=1{,}5391$ **identik** untuk $q=5,6,7$ — $L_{\mathrm{sym}}$ pada kisi hampir-reguler **tak-bergap**, dan keadaan-terikat butuh gap. **Vonis:** cacat lemah (perturbasi satu-titik pada koordinasi) tak cukup — keluarga ini ditutup.

### 2.2 POSITIF-KUAT: kekosongan mengikat keadaan sejati
Kekosongan (simpul dibuang) adalah cacat **kuat**. Ia mengikat satu mode di $\lambda_b=1{,}5164$, tepat di lokasi kekosongan. Empat verifikasi keadaan-terikat sejati:

| uji | hasil | makna |
|---|---|---|
| **PR vs $N$** | 23,2 → 22,2 (∝$N^{-0{,}02}$) saat $N:468\to2790$ | jenuh = terlokalisasi permanen |
| kontrol datar | PR 25 → 119 (∝$N$) | tanpa cacat: mode buyar |
| **isolasi spektral** | gap = 48× spasi-rata band | keadaan terisolasi, bukan resonansi |
| **panjang $\xi$** | 1,62 → 1,64 → 1,65 cincin (tak-gayut $N$) | peluruhan eksponensial $|\psi|^2\sim e^{-r/\xi}$ |

Keempatnya adalah tanda-tangan buku-teks keadaan-terikat. $\lambda_b$ terkunci 4-desimal lintas ukuran.

### 2.3 Spektrum massa & muatan (isolasi-variabel)
- **Rest-energi tetap:** setiap kekosongan mengikat di $\lambda_b\approx1{,}516$ — satu "spesies" ber-massa tetap ($\hbar=1$, jadi $\lambda$ = energi).
- **Cacah ADITIF — bersyarat:** cacat **terpisah-spektral** → cacah keadaan-terikat aditif bersih **1, 2, 3** (kemiringan 1,0). Namun 4 cacat rapat → keadaan **berhibridisasi** jadi pita-impuritas (tiap mode menyebar bobot ~[0,15, 0,34, 0,33, 0,14] ke semua cacat) → cacah per-titik pecah. Ini **fisika tight-binding baku** (keadaan-cacat di zat padat memang membentuk pita), bukan pelanggaran konservasi. Cacah = bilangan-kuantum **selama cacat dapat-dipisah**.

---

## 3. Vonis (disiplin tiga-cabang CAEM)

### 3.1 POSITIF-KUAT → konjektur presisi
**Konjektur Materi-1:** cacat topologis kuat (kekosongan) pada SIG mengikat keadaan-terlokalisasi sejati — PR & $\xi$ konvergen di $N\to\infty$, terisolasi gap dari kontinum, ber-rest-energi $\lambda_b$ tetap. Ini kandidat **partikel** yang lahir dari informasi, bukan ditempel. Cacahnya bilangan-kuantum aditif pada rejim encer.

### 3.2 ISOLASI-VARIABEL → aditif vs hibrida
Aditivitas cacah **bersyarat** pada keterpisahan spektral. Tanpa isolasi ini orang bisa salah-klaim "muatan terkonservasi eksak" (naif 1,2,3,4) — padahal kerapatan tinggi memberi pita-hibrida (1,2,3,→pecah). Yang jujur: aditif di rejim encer, pita di rejim rapat.

### 3.3 NEGATIF-TEGAS → keluarga ditutup
Disklinasi & gumpalan-hub **tidak** mengikat (perturbasi terlalu lemah; kisi tak-bergap). Hanya cacat kuat (kekosongan) yang bekerja. Ini mempersempit ruang pencarian materi secara tegas.

### 3.4 Batas jujur
- **Ini "proto-materi", bukan partikel Standar Model.** Yang ditunjukkan: SIG **bisa** melahirkan objek ber-lima-sifat-partikel. Yang **belum**: spin, statistik (Fermi/Bose), muatan gauge, hierarki massa, dinamika (partikel *bergerak* & *berinteraksi*).
- **Satu "spesies" saja** ($\lambda_b\approx1{,}516$) sejauh ini — belum spektrum massa berjenjang.
- **2D** (kerucut); perumuman ke blok-4 3+1D belum diuji.
- $\lambda_b$ dekat tepi-pita — perlu volume besar untuk memastikan tak larut di kontinum termodinamik (walau gap 48× kuat menyokong).

---

## 4. Makna & dampak roadmap

**Syarat #5 (materi) naik $0\to1$ (awal):** demonstrasi-konsep bahwa keadaan-terikat sejati (proto-partikel) lahir dari cacat topologis graf, tanpa medan eksternal. Ini kali pertama sektor "isi alam semesta" tersentuh.

**Membuka:**
- **dinamika:** paket-gelombang pada cacat bergerak? hamburan dua-cacat? (perlu evolusi $e^{-iLt}$ pada geometri ber-cacat — mesin R4a siap).
- **spin/statistik:** apakah cacat topologis punya pertukaran non-trivial (anyonik/fermionik)?
- **3+1D:** ulang di blok-4 teraliri (R3k) — cacat = simpleks hilang; keadaan-terikat 4D?
- **muatan gauge (#6):** apakah bilangan-lilit cacat = muatan konservasi terhubung ke holonomi (jalur ke syarat #6)?

**Utang Materi-b:** spektrum massa berjenjang; spin & statistik; dinamika & hamburan; perumuman 3+1D.

---
*Terhitung: `cone_graph(n_rings,q)` (disklinasi $q=5,6,7$), kekosongan & gumpalan; $L_{\mathrm{sym}}$ spektrum-penuh (eigh); PR $=1/\sum\psi^4$; centroid-radius; $\xi$ dari fit eksponensial $|\psi|^2$ vs jarak-cincin; sapuan $N$ (n_rings 12–30, $N$ 468–2790); cacah pita-impuritas 1–4 cacat. Handoff: `handoff/matter_*.json`. Figur: `matter_defect_states.png`. Sumber: R3i (topologi↔kelengkungan), R4a (evolusi uniter, untuk dinamika lanjut), $\hbar=1$ (Konstanta_Roadmap).*