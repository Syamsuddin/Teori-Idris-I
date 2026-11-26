# [U-K2] Uji Falsifikasi: Energi Gelap $\Omega_\Lambda$ dari Rasio Spektral

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **negatif-tegas** (klaim spesifik) + **isolasi-variabel** (satu sinyal universal tak-terduga).*

---

## 1. Klaim yang diuji

PDF Teori-Idris (naskah kerja, hal. tentang mode spektral) menyatakan:
> "Mode spektral dengan $\lambda_k > 1{,}2$ menghasilkan energi gelap kosmologis, $\Omega_\Lambda \approx 0{,}68$."

Ini **rasio tak-berdimensi** (fraksi) — maka berprasyarat-lengkap: bisa diuji **sekarang**, tanpa menunggu $G$/R3k (lihat `PSI-SIG_Konstanta_Roadmap.md`). Nilai target: $\Omega_\Lambda^{\rm obs}=0{,}6847$ (Planck 2018).

**Pertanyaan CAEM yang tepat:** apakah fraksi mode di atas ambang tetap $1{,}2$ benar-benar mengunci ke $0{,}68$ **lintas-objek** dan **lintas-$N$** *tanpa penyetelan*? Atau apakah ambang $1{,}2$ itu tersetel ke satu objek (numerologi)?

---

## 2. Kendala struktural yang menentukan uji

$L_{\mathrm{sym}}$ punya jejak $\mathrm{Tr}=N$ (diagonal $=1$ per simpul), maka **rata-rata nilai-eigen $=1$ eksak** untuk semua objek. Konsekuensi: untuk fraksi $>1{,}2$ mencapai $0{,}68$ (jauh di atas $0{,}5$), sebaran harus condong-kuat ke atas ambang $1$ — properti yang **bergantung objek**, bukan universal. Uji jadi tajam.

---

## 3. Hasil

### 3.1 Fraksi cacah $>1{,}2$ — bergantung objek, jauh dari 0,68

| objek SIG | $N$ | rata-rata $\lambda$ | fraksi $>1{,}2$ | ambang* utk 0,68 |
|---|---:|---:|---:|---:|
| bola-2D acak (born) | 2000 | 1,0000 | **0,435** | 0,863 |
| Poisson-3D (born) | 2000 | 1,0000 | **0,211** | 0,968 |
| bola-3D intrinsik | 2056 | 1,0000 | **0,161** | 0,995 |

*Ambang yang *memberi* 0,68 berbeda-beda (0,86–0,99) — tak ada nilai tetap.*

Fraksi $>1{,}2$ tersebar $0{,}16$–$0{,}44$ — **tak satu pun** mendekati $0{,}68$.

### 3.2 Konvergensi-$N$ — bukan efek ukuran-hingga
Bola-2D: $N=500\to0{,}438$, $1000\to0{,}434$, $2000\to0{,}435$, $3000\to0{,}434$. **Sudah konvergen** di $\approx0{,}435$ — tak bergerak ke $0{,}68$ saat diperbesar.

### 3.3 Ambang 1,2 tak istimewa
Fraksi vs ambang (bola-2D): $\lambda{>}1{,}0\to0{,}598$; $1{,}1\to0{,}525$; $1{,}2\to0{,}435$; $1{,}3\to0{,}317$. Kemiringan $|d\,\text{frac}/d\theta|\approx1{,}0$ di $\theta=1{,}2$ — ini **lereng curam, tanpa plateau**. Tak ada alasan prinsipil memilih $1{,}2$; geser sedikit, hasil berubah drastis.

### 3.4 Uji di operator PDF sendiri $L_I=3I-\tfrac23A$
Adil terhadap klaim asli (spektrum berbeda, rata-rata $=3$ eksak): fraksi $>1{,}2$ malah $0{,}81$–$0{,}86$ (ambang di bawah rata-rata), juga bergantung objek. Klaim gagal di operator ini juga.

### 3.5 Uji keadilan: fraksi ENERGI (bukan cacah)
$\Omega_\Lambda$ fisisnya rasio **energi** $\rho_\Lambda/\rho_{\rm tot}$. Fraksi energi $\sum_{\lambda>\theta}\lambda/\sum\lambda$:

| ambang | bola-2D | Poisson-3D | bola-3D | sebaran |
|---|---:|---:|---:|---:|
| $\theta=1{,}2$ | 0,589 | 0,264 | 0,203 | 0,386 |
| $\theta=1{,}1$ | 0,692 | 0,532 | 0,516 | 0,176 |
| $\theta=1{,}0$ (rata-rata) | **0,769** | **0,734** | **0,768** | **0,034** |

Di ambang tetap $1{,}2$: gagal (sebaran $0{,}39$). **Tapi** di ambang **alami** $\lambda>1$ (rata-rata spektral): fraksi energi $\approx0{,}75$ **hampir objek-independen** (sebaran $0{,}034$).

---

## 4. Vonis (disiplin tiga-cabang CAEM)

### 4.1 Cabang NEGATIF-TEGAS → tutup keluarga
**Klaim "$\lambda>1{,}2\Rightarrow\Omega_\Lambda\approx0{,}68$" TIDAK bertahan.** Bukti konvergen:
- fraksi $>1{,}2$ bergantung objek ($0{,}16$–$0{,}44$), tak satu pun $\approx0{,}68$;
- sudah konvergen di $N$ — bukan artefak ukuran;
- ambang $1{,}2$ di lereng curam, tak istimewa — nilai apa pun bisa "dicocokkan" ke satu objek (= numerologi);
- gagal untuk fraksi cacah **dan** fraksi energi di ambang tetap;
- gagal di kedua operator ($L_{\mathrm{sym}}$ dan $L_I$ PDF).

→ **Keluarga "energi gelap dari fraksi-mode-di-atas-ambang-tetap spektral" ditutup.** Angka $0{,}68$ dari ambang $1{,}2$ adalah **kecocokan tersetel ke satu objek**, bukan prediksi.

### 4.2 Cabang ISOLASI-VARIABEL → satu sinyal disimpan
Muncul struktur universal **tak-terduga**: fraksi **energi** di atas ambang **alami** ($\lambda>1$ = rata-rata spektral) $\approx0{,}75$ dengan sebaran hanya $0{,}034$ lintas objek berbeda-dimensi. Ini:
- **objek-independen** (tak seperti klaim asli) — properti spektral universal sejati;
- ber-ambang-**prinsipil** ($\lambda=1$ = rata-rata, bukan disetel);
- **tetapi nilainya $\approx0{,}75$, BUKAN $0{,}68$** — jadi tak menyelamatkan klaim $\Omega_\Lambda$.

Disimpan sebagai catatan, **bukan** klaim kosmologis: memetakan $0{,}75$ ke $\Omega_\Lambda$ sekarang = numerologi (langgar anti-ad-hoc). Nilai ilmiahnya: menunjukkan spektrum SIG **punya** rasio universal, arah untuk dikejar jika kelak ada jembatan fisis prinsipil ke densitas energi.

---

## 5. Makna bagi roadmap konstanta

- **[U-K2] ditutup (negatif):** energi gelap **tidak** lahir dari fraksi-ambang-tetap spektral. Ini hasil CAEM yang sehat — klaim PDF diuji mandiri dan **jatuh**, persis fungsi falsifikasi.
- **Utang konstanta tak berkurang jumlahnya**, tapi satu jalan-buntu tersingkir — usaha kini tak terbuang ke sana.
- **Sisa roadmap tak berubah:** $G$/skala-massa via **R3k** (Jenjang 1) tetap penghalang utama; $\alpha$ (gauge) dan rasio massa (materi) jangka-panjang.
- **Catatan $0{,}75$** diarsipkan untuk masa depan — bukan sebagai kemenangan, tapi sebagai lokasi struktur universal yang nyata dalam spektrum.

**Langkah berikut yang wajar:** kembali ke **R3k (flip-Pachner 4D)** — satu-satunya penghalang skala berdimensi terakhir ($G$) dan utang inti daftar-ToE.

---
*Terhitung: $L_{\mathrm{sym}}$ & $L_I=3I-\tfrac23A$ spektrum-penuh; objek `random_sphere`, `poisson_ball3`, `intrinsic_ball_3d`; sapuan $N\in\{500,1000,2000,3000\}$; sensitivitas ambang $\theta\in[0{,}5,1{,}8]$; fraksi cacah & energi. Target: $\Omega_\Lambda=0{,}6847$ (Planck 2018). Figur: `omega_lambda_falsifikasi.png`. Sumber klaim: Teori-Idris.pdf.*