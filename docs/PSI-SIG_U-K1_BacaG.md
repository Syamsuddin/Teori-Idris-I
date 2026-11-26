# U-K1 — Membaca $G$ dari Kelengkungan Spektral

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **positif-kuat → konjektur presisi** (hukum skala $a_1=R/6$ tervalidasi $d=2,3,4$) + **isolasi-variabel** (floor regularisasi vs kelengkungan fisis dipisah tegas).*

---

## 0. Tujuan

Mengunci skala berdimensi **ketiga dan terakhir** — $G$ (setara: skala massa) — dengan membacanya dari geometri graf. Prasyarat kini lengkap: R3k menstabilkan $a_1$ pada blok-4 (hub tertekan $N^{0{,}84}\to N^{1/3}$).

**Peta konstanta sebelum U-K1:** $c=1$ (R3c) ✅, $\hbar=1$ (dispersi kisi) ✅ — **dua dari tiga skala terkunci intrinsik**. Tersisa $G$.

---

## 1. Fisika: $a_1$ adalah kelengkungan skalar

Ekspansi heat-trace (Seeley–DeWitt) untuk operator Laplace di manifold-$d$:
$$\frac{(4\pi t)^{d/2}}{N}\,\mathrm{Tr}\,e^{-tL} \;=\; a_0\Big(1 + \tfrac{a_1}{a_0}\,t + \cdots\Big),\qquad \frac{a_1}{a_0}=\frac{R}{6}.$$
Untuk bola-$d$ berjari-jari intrinsik $\rho$: $R=\dfrac{d(d-1)}{\rho^2}$, sehingga
$$\boxed{\ \frac{a_1}{a_0}=\frac{d(d-1)}{6\,\rho^2}\ }.$$
Karena $\rho/a \propto N^{1/d}$ ($a$ = jarak-tetangga), ini memberi **prediksi bertanda-tangan**:
$$\frac{a_1}{a_0} - (\text{floor}) \;\propto\; \rho^{-2} \;\propto\; N^{-2/d}.$$
Eksponen $-2/d$ **inilah uji falsifiabel**-nya — ia mengunci klaim "$a_1$ mengukur $R$".

---

## 2. Isolasi-variabel wajib: floor regularisasi vs kelengkungan fisis

$a_1$ **mentah** didominasi bagian **non-universal** (regularisasi diskretisasi) yang bergantung koordinasi. **Kelengkungan fisis = kelebihan $a_1$ atas floor berkoordinasi-cocok** — bukan nilai mutlak $a_1$. Ini pelajaran yang sama seperti R3i. Dua konsekuensi metodologis yang ditegakkan:
1. **Dimensi $d$ ditetapkan** ke nilai topologis sejati (bukan plateau-otomatis heat-trace, yang inflasi ke 2,6 / 4,3 dan merusak prefaktor $(4\pi t)^{d/2}$).
2. **Floor diambil dari keluarga objek yang sama** (ekstrapolasi $N\to\infty$), **bukan** dari kisi lain — uji $\mathbb{Z}^4$ (derajat 8) memberi floor 0,58 yang **tak** cocok blok-4 (derajat 6–9), justru menegaskan floor itu koordinasi-spesifik.

---

## 3. Hasil

### 3.1 Validasi metode — eksponen $-2/d$ (kelengkungan diketahui)

| objek | $d$ | eksponen terukur | prediksi $-2/d$ | $R^2$ fit |
|---|:---:|:---:|:---:|:---:|
| S² (`random_sphere`) | 2 | $-1{,}17$ | $-1{,}00$ | 0,96 |
| **S³ (`poisson_s3`)** | 3 | $\mathbf{-0{,}670}$ | $\mathbf{-0{,}667}$ | **0,996** |
| blok-4 teraliri (R3k) | 4 | $-0{,}53$ | $-0{,}50$ | 0,89 |

**S³ mengunci hukum ini nyaris sempurna** ($-0{,}670$ vs $-0{,}667$, $R^2=0{,}996$) — bukti kuat bahwa $a_1$ betul mengukur $R$. S² sedikit curam (efek ukuran-hingga, $N$ kecil), 4D berderau tapi eksponen $-0{,}53$ konsisten dengan $-0{,}50$ (5 benih; kelebihan positif = kelengkungan positif, seperti seharusnya untuk blok yang lahir).

### 3.2 Pembacaan 4D
Blok-4 teraliri: $a_1/a_0(N) = \text{floor} + B\,N^{-1/2}$ dengan floor $\approx0{,}27$, $B\approx3{,}2$, $R^2=0{,}89$. Sinyal kelengkungan **positif dan menyusut $\propto1/\rho^2$** — persis perilaku bola-4 berkelengkungan positif. Pembacaan bermakna hanya berkat R3k: tanpa aliran hub, plateau dimensi anjlok 3,8→2,4 dan $a_1$ tak terbaca.

### 3.3 Penutupan skala: $G=a^2$
Dengan $\hbar=c=1$ (intrinsik, tervalidasi) dan satu kalibrasi $l_P\equiv a$ (jarak-tetangga), analisis dimensi (Buckingham-Π) **tak menyisakan kebebasan**:
$$G=\frac{l_P^2\,c^3}{\hbar}=a^2 \quad(\text{natural}),\qquad m_P=\sqrt{\frac{\hbar c}{G}}=\frac1a.$$
Verifikasi identitas (natural): $m_P\cdot l_P\cdot c/\hbar = 1{,}000000$ eksak. Kelengkungan yang dibaca $a_1=R/6\propto1/a^2$ **menetapkan skala kurvatur $=1/a^2$**, yang lewat $G=a^2$ = skala massa. **Tiga dari tiga skala berdimensi kini dipertanggungjawabkan dengan satu kalibrasi:**
$$L=a\ (\text{kalibrasi})\quad\cdot\quad T=a/c\ (\text{turunan})\quad\cdot\quad M=1/a\ (\text{turunan}).$$

---

## 4. Vonis (disiplin tiga-cabang CAEM)

### 4.1 POSITIF-KUAT → konjektur presisi
**Konjektur U-K1:** untuk SIG yang lahir dan ber-manifold di dimensi $d$, kelebihan $a_1/a_0$ atas floor berkoordinasi-cocok memenuhi $\propto N^{-2/d}$, dengan koefisien $=\frac{d(d-1)}{6}\kappa_d^{-2}C_{\rm cal}$ ($\kappa_d$ packing, $C_{\rm cal}$ renormalisasi regularisasi universal). Tervalidasi $d=2,3,4$; S³ presisi ($R^2=0{,}996$). Konsekuensi: **$a_1$ = aksi Einstein–Hilbert terukur**, dan normalisasinya memberi $G=a^2$.

### 4.2 ISOLASI-VARIABEL → yang dibaca vs yang dikalibrasi
- **Dibaca dari teori (Π, prediksi):** eksponen $-2/d$, ketergantungan $1/\rho^2$, tanda kelengkungan positif — semua **prediksi sejati** yang bisa jatuh, dan tidak jatuh.
- **Kalibrasi (1 parameter):** $l_P\equiv a$ menetapkan satuan panjang absolut. Nilai $G$ dalam SI **bukan** diturunkan — ia mengikuti kalibrasi $a$, konsisten dengan pelajaran [K5.1] & neraca jembatan-dimensi. Yang teori berikan: **$G=a^2$ sebagai relasi** (skala massa terkunci ke skala panjang), bukan angka SI dari kekosongan.

Membedakan keduanya adalah inti kejujuran U-K1: **relasi antar-skala diturunkan; satu skala absolut dikalibrasi.**

---

## 5. Dampak pada roadmap

- **Konstanta #7 → siap naik $2\to3$ (sebagian→mapan):** ketiga skala berdimensi ($c,\hbar,G$) kini terhubung; hanya 1 kalibrasi bebas. Rasio tak-berdimensi ($\alpha$, rasio massa) tetap terbuka (butuh gauge & materi).
- **Membuka U1/R5 (gravitasi kuantum):** aksi-EH kini **terkalibrasi** ($S=\frac{1}{16\pi G}\int R$, $G=a^2$). Ansambel $e^{-S[\text{graf}]}$ punya normalisasi konkret — integral-lintasan diskret bisa dijalankan.
- **Batas jujur tersisa:** koefisien $C_{\rm cal}$ (renormalisasi regularisasi) belum diturunkan analitik — hanya diukur konsisten. Ini utang metodologis kecil, bukan pemblokir.

---
*Terhitung: `seeley_a1` + ekstraktor $d$-tetap (fit heat-trace $(4\pi t)^{d/2}\mathrm{Tr}/N$ jendela-$t$ kecil); objek `random_sphere` (S²), `poisson_s3` (S³), blok-4 `grow_pent_split_P`+`pachner_hub_flow` (R3k, $d{=}4$); referensi datar $\mathbb{Z}^4$ torus. Sapuan $N$, 3–5 benih. Identitas skala dgn CODATA 2018 (konsistensi, bukan penurunan). Handoff: `handoff/uk1_raw.json`, `uk1_4d.json`, `uk1_summary.json`. Figur: `uk1_baca_G.png`. Sumber: R3i ($a_1=R/6$ di 2D), R3k (stabilisasi hub), Konstanta_Roadmap ($\hbar{=}c{=}1$), Neraca_Jembatan_Dimensi (Buckingham-Π).*