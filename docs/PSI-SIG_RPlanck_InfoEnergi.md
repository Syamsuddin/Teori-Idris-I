# R-Planck — Kesetaraan Informasi–Energi di Titik "Kun"

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **positif-kuat → tiga hasil eksak/kokoh** + **isolasi-variabel** (kalibrasi vs penurunan dipisah tegas).*

---

## 0. Intuisi yang diuji (usul USER)

> "Sebelum ada waktu & ruang, alam semesta tersimpan sebagai informasi (PSI). Saat penciptaan $0<t<t_P$, informasi bertransformasi menjadi energi lewat kesetaraan $I\!-\!E$. Di rejim Planck, kuantitas $I$ setara $E_{\text{Planck}}$ — mungkin dalam volume Planck."

Pertanyaan CAEM: **apakah kerangka SIG saat ini sudah merealisasikan $I\to E$ secara terukur, dan seberapa jauh kesetaraan $I\!=\!E_{\text{Planck}}$ itu prediksi vs kalibrasi?**

---

## 1. Ontologi → matematika

| Lapis ontologis (PSI) | Realisasi SIG |
|---|---|
| Informasi murni, di luar waktu (*lauhil mahfuz*) | graf $G=(V,E)$ **tanpa** operator — relasi belaka, tak ada spektrum |
| "Penciptaan" = kun (jadilah) | penerapan operator $L_{\mathrm{sym}}$ → lahir spektrum $\{\lambda_i\}$ |
| Energi | $E_i=\lambda_i$ (karena $\hbar=1$: energi ≡ frekuensi ≡ nilai-eigen, lihat Konstanta_Roadmap) |

Energi **bukan bahan baru** — ia adalah *apa yang informasi menjadi* ketika struktur relasional "dibaca" operator. Ini menutup lubang ontologis P1 (Info-Energi §3-P1).

---

## 2. Hasil

### 2.1 Identitas jejak: $E=N=I$ (eksak) — **hasil terkuat**
$$E_{\text{total}}=\sum_i\lambda_i=\mathrm{Tr}(L_{\mathrm{sym}})=N,\qquad \langle\lambda\rangle=1\ \text{eksak}\ \forall\,\text{objek}.$$
Terverifikasi: benih $N{=}6\to\Sigma E{=}6$; blok-4 $N{=}300\to300$; bola-2D & Poisson-3D $N{=}500\to500$; rata-rata $\lambda=1{,}0000$ selalu. **Energi yang lahir = jumlah simpul = kandungan informasi.** Sekaligus hukum kekekalan (yang keluar persis sebanyak yang masuk) dan **ekuipartisi** (tiap simpul menyumbang energi rata-rata tepat 1 — tak ada simpul istimewa di tingkat rata-rata). Inilah $I\to E$ Anda, dibuat eksak.

### 2.2 Suhu kanonik lahir: $T=dE/dS=1/\beta$ — **hukum ke-0**
Termodinamika kanonik dari spektrum: $Z(\beta)=\mathrm{Tr}\,e^{-\beta L}$, $E=-\partial_\beta\ln Z$, $S=\ln Z+\beta E$. Uji konsistensi (blok-4): $dE/dS$ terukur vs $1/\beta$ → **rasio median $1{,}0003$** (eksak 1 sepanjang $\beta\in[0{,}2,40]$). Suhu **terdefinisi** — hukum termodinamika ke-0 lahir dari SIG. Ini **menyelesaikan utang lama** Info-Energi §4.1 ("$T=dE/dS$ naik 80→2600, bukan konstan"): kesalahannya adalah entropi naif $S=\ln N$; dengan entropi kanonik-spektral sejati, suhu konsisten.

### 2.3 Ekuipartisi geometris: $C\approx d_s/2$ — **geometri termodinamik**
Kapasitas panas $C(\beta)=\beta^2\,\mathrm{Var}(\lambda)$ melacak setengah dimensi spektral $d_s(\beta)=2\beta E$ di plateau — teorema ekuipartisi ($\tfrac12$ per derajat kebebasan). Terukur: tiap objek menyentuh garis $C=d_s/2$ tepat di dimensi-puncaknya (blok-4 $d_s{\approx}4{,}3,\,C{\approx}2{,}1$; Poisson-3D $4{,}0/2{,}0$; bola-2D $2{,}6/1{,}3$). Dimensi ruang muncul sebagai **jumlah derajat kebebasan termal**.

### 2.4 Benih = titik "kun": anomali Schottky
Benih $\partial\Delta^5=S^4=K_6$ (graf komplet 6-simpul) punya spektrum **eksak** $\{0,\;1{,}2^{(\times5)}\}$: satu mode-nol + 5 mode degenerat. Ini **sistem kuantum dua-tingkat hingga**, bukan geometri terentang:
- entropi $S=\ln 5=1{,}609$ nats $=2{,}32$ bit — **informasi murni**, tak ada dimensi;
- kapasitas panas = **anomali Schottky** (puncak $C_{\max}=1{,}442$ di $T^*=0{,}385$), cocok rumus analitik dua-tingkat persis;
- **tak ada** plateau $C=d/2$: geometri (dan tanda termodinamiknya) **belum lahir** di benih — ia lahir saat tumbuh (§2.3).

Ini realisasi tajam intuisi Anda: rejim Planck = benih = **keadaan informasi murni pra-geometri**, panas (kerapatan-sisi tertinggi → suhu tertinggi, Info-Energi P3), titik "kun".

---

## 3. Rejim Planck & kalibrasi (batas kejujuran)

Kesetaraan $I=E_{\text{Planck}}$ per volume Planck yang Anda usulkan, dalam bahasa Buckingham-Π (guidance konstanta):

| Pernyataan | Jenis | Status |
|---|---|---|
| $E_{\text{total}}/E_{\text{unit}}=N$ (1 unit energi / simpul) | Π (rasio) | **prediksi eksak** |
| $\ln2$ Landauer (bit ↔ energi) | Π (rasio) | **prediksi eksak** |
| $T=dE/dS=1/\beta$; $C=d_s/2$ | Π (rasio) | **prediksi eksak** |
| "1 simpul = 1 volume Planck $l_P^4$" | prefaktor | **kalibrasi** ($l_P\equiv a$) |
| "1 unit spektral = $E_{\text{Planck}}$" | prefaktor | **kalibrasi** (skala energi) |
| "$E_{\text{Planck}}$ = [nilai SI absolut]" | — | **mustahil dari graf** (numerologi) |

Penyambung ke skala Planck ada dan **konsisten-diri**: pada $T=T_P$, Landauer memberi **1 bit $=\ln2\times E_P$** ($0{,}6931$, terverifikasi) — karena $k_BT_P=E_P$, kurs informasi→energi terkalibrasi otomatis ke skala fundamental **tanpa parameter bebas**. Jadi $I\leftrightarrow E_{\text{Planck}}$ per sel-Planck **benar** — sebagai *kalibrasi dua-skala yang konsisten*, bukan *penurunan dari kekosongan*. Teori tak menurunkan $E_P$ absolut, dan tak boleh mengklaim begitu (pelajaran [K5.1], neraca jembatan-dimensi).

---

## 4. Vonis (disiplin tiga-cabang CAEM)

### 4.1 POSITIF-KUAT → tiga hasil kokoh
1. **$E=N=I$ eksak** (identitas jejak) — kesetaraan informasi-energi bukan analogi, tapi identitas. Menutup lubang ontologis energi.
2. **Suhu kanonik $T=1/\beta$** — hukum termodinamika ke-0 lahir; menyelesaikan utang suhu-tak-konstan Info-Energi §4.1.
3. **$C=d_s/2$** — dimensi ruang = jumlah derajat kebebasan termal (ekuipartisi). Geometri termodinamik terukur.

Ketiganya **memperkuat PSI di titik paling fundamental**: transformasi $I\to E$ di "kun" kini punya tulang punggung matematis eksak.

### 4.2 ISOLASI-VARIABEL → kalibrasi vs penurunan
Kesetaraan $I=E_{\text{Planck}}$ **konsisten** sebagai kalibrasi (Landauer $\ln2$ menyambung ke skala Planck tanpa parameter bebas), **tetapi** nilai absolut $E_P$ tetap tak-tertentukan dari graf bebas-skala. Dilaporkan tegas: yang teori berikan adalah **kesetaraan** (Π, rasio), bukan **penurunan nilai**. Benih sebagai sistem Schottky dua-tingkat = temuan bonus tak-terduga (informasi murni pra-geometri, terukur eksak).

---

## 5. Kaitan ke roadmap & utang

- **Info-Energi §4.1 (suhu konstan) — LUNAS:** entropi kanonik-spektral memberi $T=1/\beta$ konsisten. Agenda "T-energi" butir 1 selesai.
- **Pilar termodinamika/QM menguat:** hukum ke-0 + ekuipartisi geometris terukur.
- **Tak mengubah utang berdimensi:** $E_P$ absolut tetap kalibrasi (seperti $l_P$); tak ada klaim baru yang melanggar anti-ad-hoc.
- **Arah lanjut (opsional):** (a) holografi presisi (Info-Energi §4.2, eksponen batas $\to d{-}1$ di $N$ besar); (b) gravitasi entropik Verlinde dari info-frontier (Info-Energi §3-P4) — kini lebih matang karena suhu & ekuipartisi terdefinisi; (c) Bekenstein-SIG (info $\propto$ luas dalam $l_P^2$).

---
*Terhitung: $L_{\mathrm{sym}}$ spektrum-penuh; termodinamika kanonik $Z(\beta)=\mathrm{Tr}\,e^{-\beta L}$ atas $\beta\in[0{,}1,120]$; objek benih $K_6$, blok-4 $N{=}300$, bola-2D $N{=}500$, Poisson-3D $N{=}500$. Schottky analitik dua-tingkat (gap $1{,}2$, $g{=}5$) = canonical eksak. Landauer $E{=}k_BT\ln2$ (CODATA 2018). Handoff: `handoff/rplanck_thermo.json`. Figur: `rplanck_infoenergi.png`. Sumber: Info-Energi (Landauer, holografi, utang suhu), Konstanta_Roadmap ($\hbar{=}1$), Neraca_Jembatan_Dimensi (kalibrasi vs Π), R3i (benih blok-4).*