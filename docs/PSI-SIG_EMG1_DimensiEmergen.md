# EMG1 — Dimensi-emergen dari spektrum-global: GAGAL-INFORMATIF (sirkular + kolaps)

*Protokol `analitik-matematis`; komputasi=uji-jatuh. Pra-registrasi `handoff/prereg_EMG1.json`
(sha256 `5e0d591e`, 2026-07-31T14:38:20Z); skenario-vonis (SIRKULAR/KOLAPS/EMERGEN) dan
ambangnya dibekukan sebelum data — dan pra-registrasi ini SENGAJA agnostik: tidak memprediksi
$d^*{=}4$, hanya menguji apakah dimensi memilih-diri.*

## 1. Serangan-1 pada utang-d4 yang sesungguhnya

DEG1 menutup kartu-skor 4/4 pada HC-M — tapi $s{=}3$ dipasang di kotak. KOV-d menuntut posisi
lahir dari struktur-intrinsik. Risiko diketahui dua-lapis dan ditulis di muka: (a)
"geometri-dari-spektrum" adalah penyakit-kun lama (gap-mode-$d_{\rm embed}$ sirkular; span-benih
RE1); (b) jebakan-estimator — vektor-eigen unit-norm membuat participation-ratio $=$ anggaran
otomatis. Penangkal yang dibekukan: skala-difusi $x_k=v_k/\sqrt{\lambda_k}$, gerbang-kontrol
wajib pada dimensi-diketahui, scan-anggaran $m\in\{4,8\}$ sebagai uji-sirkularitas-inti, dan
estimator-silang independen-embedding ($p_L$).

## 2. Konstruksi EMG (tanpa angka-dimensi dipasang)

Semua bahan-4/4 dipertahankan kecuali kotak: posisi di-refresh tiap 5 langkah dari
embedding-spektral $L_{\rm sym}$ sub-graf-masa-lalu ($m$ koordinat, skala-difusi); node-baru
ditempatkan via kuantil-per-koordinat dengan $u_r$ quenched; kerucut **self-scaling**
($c_{\rm eff}=$ kuantil-$0{,}3$ rasio $|\Delta x|/\Delta t$ atas masa-lalu — statistik-himpunan,
bukan agregat-proses); attach $k_{\rm in}{=}12$ leluhur $\tau$-terkecil; mutual-prune
$k_{\rm out}{=}12$. **EMG-a (kovarian-by-induction):** tiap komponen adalah fungsi data-quenched
masa-lalu — kuantil-atas-himpunan bukan `degc`-style; jadwal-refresh fungsi-rank (efek tukar
$O(1)$); argumen per-butir di `EMG1_bukti.md`.

## 3. Gerbang-kontrol: estimator pertama GAGAL, diganti, yang kedua lolos

Disiplin tak-berdaya-jangan-vonis dijalankan: $d_{\rm PR}$ (participation-ratio skala-difusi)
**gagal gerbang** — tak memisahkan $s{=}2$ vs $s{=}3$ pada HC-M-kotak (sep $0{,}11<0{,}5$;
didominasi mode-lunak global). Diganti $D_{\rm weyl}$ (lereng hukum-Weyl
$\lambda_k\sim k^{2/D}$): **lolos gerbang** (sep $0{,}58$), meski nilai-absolutnya bias-atas pada
graf-hingga ($8{,}4/9{,}0$ untuk $D{=}3/4$) — dipakai **diferensial**, bukan absolut.

## 4. Vonis: DUA skenario-gagal beku terpicu sekaligus

![EMG1: dimensi menggemakan anggaran, chain kolaps]({{artifact:3c76ecd2-3d3d-4bd8-ac90-aa4cadbfbc74}})

| anggaran | $D_{\rm weyl}$ ($N{=}400\to1600$) | $p_L$ |
|---|---|---|
| $m{=}4$ | $7{,}7\to12{,}6$ (naik) | $0{,}116$ |
| $m{=}8$ | $15{,}0\to32{,}7$ (naik) | $0{,}041$ |

1. **SIRKULAR terpicu:** selisih-anggaran $\sim20 \gg$ ambang $1{,}5$, dan keduanya **naik**
   dengan $N$ (tak-stabil). Dimensi-efektif menggemakan $m$ — persis penyakit
   gap-$d_{\rm embed}$/span-benih, kini **terukur dengan ambang-beku** pada konstruksi baru.
2. **KOLAPS terpicu:** $p_L=0{,}116/0{,}041$ — di bawah band-manifold $[0{,}18;0{,}30]$;
   lokalitas-chain yang HC-M-kotak capai ($0{,}197$) **hilang** saat kotak diganti spektrum.

Yang tetap bekerja: mutual-cap (derajat $\le24$ di semua varian) dan konektivitas (fallback $=0$).

## 5. Mengapa gagal — akar yang kini bernama

Mode-lunak $L_{\rm sym}$ pada graf-tumbuh adalah objek **bulk-global**: vektor-eigen
ber-$\lambda$-kecil bervariasi pada skala-seluruh-graf, bukan skala-lokal. Menempatkan node-baru
via kuantil koordinat-global berarti posisi-lahir dikontrol struktur-global — bukan lingkungan-
lokal — sehingga (i) tiap koordinat-anggaran tambahan menambah "arah" yang sama-sama global
(gema-anggaran), dan (ii) tak ada mekanisme yang membuat node-baru *dekat* secara-kausal dengan
leluhur-lokalnya (chain memendek). Kotak-$\mathbb{R}^s$ diam-diam menyediakan **lokalitas**
yang spektrum-global tak sediakan.

## 6. Konsekuensi untuk KOV-d

EMG1 adalah serangan-1, dan gagal-informatif dengan peta-lebih-tajam: kandidat-berikut butuh
**mekanisme-lokalisasi** — posisi-lahir dari struktur *lokal* masa-lalu (mis. embedding
jendela-kausal $r$-hop dari anchor, atau difusi-terpotong-waktu), bukan spektrum-global.
Utang KOV-d **tetap terbuka**; yang tertutup adalah satu kelas-mekanisme: "spektrum-global +
kuantil + kerucut-self-scaling" kini tervonis tidak-cukup, dengan dua ambang-beku sebagai bukti.

## 7. Batas-keberlakuan

Vonis mengikat konstruksi EMG spesifik ini (kuantil-global, refresh-5, $q_{\rm cone}{=}0{,}3$,
$k{=}12/12$; parameter dibekukan di prereg, tak disetel pasca-data). $N\le1600$, 2 seed
(eigen-per-refresh mahal — dicatat sebagai batas; tren sirkular/kolaps monoton dan besar, arah
vonis tak bergantung $N$-lebih-besar). $D_{\rm weyl}$ dipakai diferensial (bias-absolut diketahui
dari gerbang). Varian-lokalisasi (jendela-kausal) adalah objek BERBEDA — belum diuji, bukan
bagian vonis ini.
