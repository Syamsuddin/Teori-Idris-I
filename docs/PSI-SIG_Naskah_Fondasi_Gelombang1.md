# Fondasi Analitik Keluarga Graf-Tumbuh Kun: Kovariansi Spektral, Limit Lokal Ekor-Berat, dan Kegagalan Konsentrasi Estimator Dimensi

**Naskah fondasi gelombang-1 program analitik Teori Idris (PSI/SIG)**
*30 Juli 2026 — seluruh kriteria uji dibekukan ber-hash sebelum data dibaca
(sha256: `3b354f08` [T3], `118d26d2` [T1], `faa4bcd1` [T4])*

---

## Abstrak

Kami meletakkan fondasi analitik pertama yang objeknya adalah keluarga graf-tumbuh kun itu
sendiri — bukan teorema baku yang diimpor. Tiga hasil. **(i) Kovariansi (T3).** Lema-KV
memformalkan klaim "buta-latar": observabel fungsi-spektrum invarian-eksak di bawah $S_N$;
estimator teracak invarian-dalam-distribusi; dan operator panah-waktu $K_{\rm skew}$ ekuivarian
di kategori graf-terdekorasi — kategori yang kini wajib dinyatakan. Audit-mesin ter-pra-registrasi
lolos ketiganya. **(ii) Limit lokal (T1).** Dua identitas cacah menaikkan invarian terukur
$b_1/N\to k-1$ menjadi teorema ($b_1/N = 3-8/N$, menimpa pengukuran di semua digit), tetapi
ekor derajat terukur power-law $P(\deg\ge d)\sim d^{-1{,}32}$ dengan momen-kedua divergen:
keluarga kun berada di kelas limit-lokal **ekor-berat**, dan premis "derajat-terbatas" pada
program sebelumnya dikoreksi. **(iii) Konsentrasi (T4).** Batas Efron–Stein dengan kanal-langsung
rank-rendah memprediksi $\mathrm{Var}[d_s]=O(1/N)$; terukur $\gamma=0{,}35$ — prediksi gugur,
kanal kaskade-embedding dominan, dan mean $d_s$ sendiri melewati 4 tanpa jenuh. Konsekuensi:
estimasi dimensi spektral dari konfigurasi-tunggal pada keluarga generatif adalah bacaan-jam,
bukan estimasi limit. Ketiga hasil dilaporkan dengan titik-gagalnya masing-masing; dua di
antaranya memicu cabang-blokir yang telah dipra-registrasi.

---

## 1. Notasi dan objek

**Graf dan operator.** $G=(V,E)$ graf sederhana berhingga, $|V|=N$; $A$ matriks ketetanggaan,
$D=\mathrm{diag}(\deg_i)$, dan
$$L_{\rm sym}  =  I - D^{-1/2} A D^{-1/2},$$
dengan spektrum $0=\lambda_1\le\lambda_2\le\cdots\le\lambda_N\le2$ (Chung 1997). Heat-trace
ternormalisasi $K(t)=\mathrm{Tr} e^{-tL_{\rm sym}}/N$; dimensi spektral operasional
$$d_s(G)  =  \max_{t\in[t_0,t_1]}(-2 \frac{d\ln K}{d\ln t}).$$

**Aturan-tumbuh kun** $\mathrm{Kun}(k,n_0)$, $n_0=k+2$: mulai dari graf lengkap $K_{n_0}$;
pada langkah $i>n_0$, simpul baru lahir dekat *frontier* (simpul koordinasi-terendah), menyambung
dengan **tepat $k$ tepi** ke $k$ tetangga-terdekat pada embedding-Laplacian dimensi-$d$
(vektor-eigen Fiedler dan seterusnya; embedding diperbarui periodik). Keacakan langkah-$i$
dirangkum $\omega_i$ (pilihan-anchor dan jitter); produksi memakai $k=4$, $d=4$.

**Dua kategori objek** (dipisahkan oleh T3):
- **Kategori A** — graf polos; morfisme = isomorfisme graf; aksi relabeling $G\mapsto PGP^{\top}$,
  $P\in S_N$.
- **Kategori B** — pasangan $(G,\phi)$ dengan $\phi$ dekorasi-proses (urutan-lahir, koordinat,
  foliasi); morfisme = isomorfisme pengawet-dekorasi.

---

## 2. Kovariansi spektral (T3)

### 2.1 Pernyataan dan bukti

**Lema KV(a) (invariansi kelas-A).** *Untuk setiap $P\in S_N$:
$L_{\rm sym}(PGP^{\top}) = P L_{\rm sym}(G) P^{\top}$. Akibatnya setiap observabel yang
merupakan fungsi spektrum-dengan-multiplisitas — $\lambda_2$, $\Delta_{\rm bulk}$,
$\langle r\rangle$ Oganesyan–Huse, $d_{\rm heat}$, aksi-BD-spektral — invarian-eksak.*

*Bukti.* Derajat ikut-permutasi: $D(PGP^{\top})=PDP^{\top}$, maka
$$L_{\rm sym}(PGP^{\top}) = I - PD^{-1/2}P^{\top} PAP^{\top} PD^{-1/2}P^{\top} = P(I-D^{-1/2}AD^{-1/2})P^{\top}.$$
Konjugasi mengawetkan polinomial karakteristik, maka spektrum-dengan-multiplisitas. $\blacksquare$

**Lema KV(b) (invariansi-dalam-distribusi).** *Estimator teracak
$\hat{\mathcal O}(G;\omega)$ yang menarik sumber/probe seragam atas $V$ (BFS-Hausdorff;
Hutchinson–KPM) memenuhi $\hat{\mathcal O}(PGP^{\top};\cdot)$ dan $\hat{\mathcal O}(G;\cdot)$ berdistribusi-identik.*

*Bukti.* Ukuran seragam atas $V$ invarian di bawah permutasi $V$; kondisional pada pilihan
sumber, nilai estimator hanya bergantung struktur graf (KV(a) per-realisasi). $\blacksquare$

*Catatan penting:* nilai per-seed **tidak** identik di bawah relabeling (pemetaan bilangan-acak →
simpul berubah); yang dijamin kesamaan distribusi. Maka uji-mesinnya adalah uji-sebaran, bukan
uji-eksak.

**Lema KV(c) (ekuivariansi kelas-B).** *$K_{\rm skew}$ yang dibangun dari urutan-lahir $\phi$
(orientasi tepi $(u,v)$ menurut tanda $\phi(u)-\phi(v)$, dinormalkan spektral) memenuhi
$$K(PGP^{\top}, \phi\circ P^{-1})  =  P K(G,\phi) P^{\top},$$
sehingga spektrum $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$ dan seluruh
statistiknya invarian di bawah isomorfisme-terdekorasi.* $\blacksquare$

### 2.2 Audit-mesin (kriteria dibekukan sebelum uji)

Pada `random_sphere` $N{=}900$ dengan permutasi acak, seed-estimator sama:

| Uji | Hasil | Ambang | Vonis |
|---|---|---|---|
| U-A: lima observabel kelas-A | selisih maks $5{,}7\times10^{-14}$ | $10^{-10}$ | LULUS |
| U-B: $d_{\rm haus}$ (32 sumber) | rasio sd relabel/seed $1{,}43$ | $<2$ | LULUS |
| U-B: $d_{\rm heat}$-KPM (64 probe) | rasio $0{,}77$ | $<2$ | LULUS |
| U-C: ekuivariansi $K_{\rm skew}$ | $\langle r\rangle$ selisih $1{,}0\times10^{-13}$; matriks $1{,}1\times10^{-16}$ | eksak | LULUS |

Mitigasi ketergantungan-dekorasi terukur: $\langle r\rangle$ pada $H(\varepsilon{=}0{,}05)$
tetap sisi-GUE untuk dekorasi-diganti ($0{,}613$) maupun dekorasi-acak ($0{,}592\pm0{,}020$;
acuan GUE $0{,}5996$) — **kesimpulan kelas-universalitas generik terhadap pilihan dekorasi**;
yang spesifik-dekorasi hanyalah operatornya.

**Kewajiban-redaksional yang lahir dari audit:** sektor panah-waktu hidup di kategori-B dan
wajib dinyatakan demikian — sah secara-P3 (urutan-lahir adalah data-proses, bukan latar),
tetapi bukan invarian-$S_N$ murni.

*Koreksi-diri tercatat:* uji ekuivariansi pertama gagal ($6{,}5\times10^{-3}$) karena bug
arah-permutasi di sel-uji (transformasi dekorasi memakai invers dari yang ekuivarian);
dikoreksi, diverifikasi di tingkat matriks, versi-gagalnya disimpan.

![Audit T3]({{artifact:5e47b7c6-ba3d-4ae6-8522-a676adeb4e09})

---

## 3. Limit lokal keluarga kun (T1)

### 3.1 Dua teorema eksak dan satu lema

**Teorema T1a (rerata-derajat).** *Pada $\mathrm{Kun}(k{=}4,n_0{=}6)$:
$E_N=\binom{n_0}{2}+k(N-n_0)=4N-9$, maka*
$$\overline{\deg}(G_N) = 8-\frac{18}{N} \nearrow 2k=8.$$
*Bukti.* Tiap kelahiran menambah tepat $k$ tepi; identitas cacah ini tidak bergantung ke mana
tepi tersambung — seluruh kerumitan aturan (frontier, embedding, re-embed) tak menyentuhnya.
Tiap tepi menyumbang 2 pada jumlah-derajat. $\blacksquare$

**Teorema T1b (kerapatan-siklus).** *$G_N$ terhubung menurut konstruksi; formula Euler
$b_1=E-N+1$ memberi*
$$\frac{b_1(G_N)}{N} = 3-\frac{8}{N} \nearrow k-1=3.$$
*Uji-jatuh:* prediksi $2{,}99000/2{,}99500/2{,}99750/2{,}99875$ pada $N=800/1600/3200/6400$
menimpa pengukuran mesin asli di semua digit. Konsekuensi retroaktif: tabel invarian
"$b_1/N\to k-1$ size-invariant" pada dokumen `UFraksiCacatKun` — semula temuan-empirik —
kini **teorema**; angka-angkanya identitas cacah. $\blacksquare$

**Lema T1c (tightness akar).** $P(\deg_{\rm akar}\ge d)\le 8/d$ (Markov dari T1a). $\blacksquare$

### 3.2 Temuan-blokir: kelas ekor-berat

Cabang-blokir pra-registrasi ("bila $\alpha\le2$, rute tightness bola-radius-$r$ baku TUTUP")
**terpicu**:
$$P(\deg\ge d) \sim d^{-1{,}32}\ (N{=}6400),\qquad E[\deg^2] \sim N^{0{,}53}\ \text{(divergen)},\qquad \deg_{\max}:32\to169\ \text{(lever }8\times).$$

**Proposisi-koreksi (jujur-wajib).** Premis "keluarga-kun berderajat-terbatas" pada entri-U4 dan
§4.11e **salah** — pengukuran lama dilakukan pada keluarga-proxy. Yang benar: rerata terbatas
(T1a, teorema), seragam tidak. Kerangka analitik yang tepat adalah **limit-lokal ekor-berat**
(Aldous–Lyons; bandingkan pohon-titik-Pólya untuk preferential-attachment, Berger–Borgs–Chayes–
Saberi 2014) — dan hasil-BBCS tak dapat diwarisi langsung karena kun menyambung lewat
jarak-embedding, bukan derajat.

Status rantai: T1a/b/c **teorema**; T1d (tightness radius-$r$) **terbuka-keras**; T1e
(kestasioneran lokal) terbuka dengan arah-negatif terukur — fraksi-$\deg{=}4$ drift
$0{,}134\to0{,}328$ tanpa jenuh; T1f (unimodularitas) bersyarat-T1e.

![T1]({{artifact:b3bf2aab-2868-40e3-8713-4239cec1d14b})

---

## 4. Kegagalan konsentrasi estimator dimensi (T4)

### 4.1 Batas bersyarat dan hipotesis yang diuji-jatuh

**Lema T4a (Efron–Stein).** $\mathrm{Var}[d_s]\le\frac12\sum_{i}E[(d_s-d_s^{(i)})^2]$,
$d_s^{(i)}$ = resample $\omega_i$ [Boucheron–Lugosi–Massart, Bab 3]. Tanpa syarat. $\blacksquare$

**Lema T4b (kanal-langsung).** *Mengubah $\omega_i$ dengan membekukan kaskade memindahkan
$\le k$ tepi milik simpul-$i$: perturbasi rank-$\le2k$ pada $A$, maka*
$$|K(t)-K'(t)| \le \frac{2k}{N}\qquad(t\ge0),$$
*karena selisih jejak fungsi-terbatas dua operator yang berbeda pada subruang berdimensi-$r$
terbatas oleh $r\cdot\mathrm{osc}(f)$ dan $\mathrm{osc}(e^{-t\cdot})\le1$ pada $[0,2]$.
Dengan $d_s$ fungsi-halus $\ln K$ pada jendela-$t$ tetap: sumbangan per-kelahiran $O(k^2/N^2)$,
total $O(1/N)$ — yakni $\gamma_{\rm naif}=1$.* $\blacksquare$

**Hipotesis H-KASKADE** (dinyatakan terbuka, lalu diuji-jatuh): kanal tak-langsung — $\omega_i$
menggeser embedding, mengubah sambungan kelahiran $j>i$, dan lewat re-embed periodik menggeser
semua posisi sesudahnya — teredam rata-rata sekelas kanal-langsung.

### 4.2 Vonis terukur

$32/32/32/24$ seed, $N=400$–$3200$, $d_s$ eigen-penuh (deterministik per-graf; keacakan
**hanya** kelahiran):

| $N$ | $\langle d_s\rangle$ | $\mathrm{Var}_{\rm seed}[d_s]$ |
|---|---|---|
| 400 | $2{,}9778$ | $4{,}19\times10^{-3}$ |
| 800 | $3{,}3358$ | $2{,}61\times10^{-3}$ |
| 1600 | $3{,}8351$ | $1{,}87\times10^{-3}$ |
| 3200 | $4{,}4579$ | $2{,}08\times10^{-3}$ |

Fit $\mathrm{Var}\sim N^{-\gamma}$: $\gamma=0{,}35$, jackknife buang-satu-$N$ $[0{,}16; 0{,}58]$.

1. $\gamma=1$ **tersingkir** (seluruh rentang jackknife $<0{,}7$): **H-KASKADE gugur** —
   kaskade-embedding adalah kanal dominan varians, bukan koreksi.
2. Ambang $0{,}3$ termakan rentang jackknife: pembedaan self-averaging-lemah vs tidak-sama-sekali
   **tak-terputuskan** pada $N\le3200$ — dilaporkan apa-adanya sesuai pra-registrasi.
3. Temuan-pemberat: $\langle d_s\rangle$ drift $2{,}98\to4{,}46$, **melewati 4 tanpa jenuh** —
   konsisten dengan drift statistik-lokal T1e.

### 4.3 Konsekuensi

**Caveat-keras (berlaku sejak kini).** Pada keluarga-kun-generatif, $d_s$ dari konfigurasi-tunggal
adalah **bacaan-jam**: (i) wajib pita-galat antar-seed ($\pm0{,}03$–$0{,}07$ terukur) plus status
non-stasioner; (ii) klaim konvergensi menuntut multi-seed dan bukti-jenuh. Batas kejujuran arah
sebaliknya: klaim $d_\infty$ produksi memakai keluarga sprinkling/kisi — objek berbeda, belum
terkena vonis ini, dan menuntut audit-analog sebelum dibebaskan atau dihukum.

**Rute-analitik tersisa.** Kontrol-kaskade eksplisit: kontraksi embedding-Laplacian terhadap
perturbasi-$A$ (celah-Fiedler) + argumen loss-of-memory rantai-tumbuh. Bila celah menutup di
rezim ekor-berat (T1), konsentrasi mungkin memang tak-tercapai — hasil-negatif yang akan berdiri.

![T4]({{artifact:4f04225e-36a2-4282-baaa-6b06e79717c5})

---

## 5. Diskusi: apa yang berubah pada fondasi

1. **Jenis modal matematis berubah.** Sebelum gelombang-1, seluruh lema teori adalah impor;
   kini ada empat pernyataan (KV, T1a, T1b, T1c) yang objeknya keluarga-kun sendiri — kecil,
   tetapi jenisnya yang benar: inilah pola CDT (matriks-transfer) dan causal-set (konvergensi
   aksi-BD) pada tahap awalnya.
2. **Dua koreksi-premis dihasilkan oleh bukti, bukan oleh pengukuran tambahan.** Kelas
   derajat-terbatas → ekor-berat (T1); lema-konsentrasi-naif → kaskade-dominan (T4). Keduanya
   mengubah alat yang sah untuk tugas-tugas hilir (T2 pindah kelas; klaim-$d_s$ diberi caveat).
3. **Pola metodologis yang terbukti produktif:** pernyataan + titik-gagal dibekukan ber-hash
   sebelum data; komputasi hanya dua peran (pemandu-hipotesis, uji-jatuh); cabang-blokir yang
   terpicu dilaporkan sebagai hasil, bukan disembunyikan. Dua dari tiga tugas mendarat di
   cabang-blokirnya — dan justru di sanalah informasi terbesar.

## 6. Batas-keberlakuan

Lema-KV menjamin konsistensi (fisika tak bergantung penomoran), bukan konvergensi $N\to\infty$.
T1a–c tak membedakan kun dari aturan tambah-$k$-tepi lain; kekhasan-kun ada di T1d–e yang terbuka.
Vonis-T4 mengikat keluarga-kun-generatif, bukan keluarga sprinkling/kisi. Konvergensi-BS penuh,
ketiadaan-atom (T2), dan kestasioneran tetap terbuka; ketiganya kini punya bentuk-masalah yang
tajam di kelas ekor-berat.

## Referensi

Aldous & Lyons (2007) *Processes on unimodular random networks*, EJP 12. — Benjamini & Schramm
(2001) *Recurrence of distributional limits of finite planar graphs*, EJP 6. — Berger, Borgs,
Chayes & Saberi (2014) *Asymptotic behavior and distributional limits of preferential attachment
graphs*, Ann. Probab. 42. — Boucheron, Lugosi & Massart (2013) *Concentration Inequalities*, OUP,
Bab 3. — Chung (1997) *Spectral Graph Theory*, AMS. — Oganesyan & Huse (2007) PRB 75, 155111.
