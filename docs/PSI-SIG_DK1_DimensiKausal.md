# DK1 — Dimensi-kausal DAG-urutan-lahir kun: tiga estimator BERCABANG, manifold-hood gugur

*Protokol `analitik-matematis`; uji-jatuh validitas-manifold untuk probe-MM sebelumnya.
Pra-registrasi `handoff/prereg_DK1_dimkausal.json` (sha256 `d7547387`, 2026-07-31T12:33:56Z);
prediksi H-DK1-KONSISTEN vs H-DK1-BERCABANG dibekukan sebelum data.*

## 1. Mengapa uji ini wajib

Probe-terdahulu: DAG urutan-lahir kun (urutan-lahir = urutan-kausal, mengikuti kritik-fondasi
eksternal) memberi dimensi Myrheim–Meyer $d\sim2{,}6\to3{,}1$ NAIK — tampak menjanjikan. Tapi
Myrheim–Meyer **sah hanya bila causal-set-nya manifold-like** — asumsi yang belum diverifikasi,
risiko-sirkular persis seperti gap-mode-$d_{\rm embed}$ yang gugur saat diuji-bersih sesi ini.
DK1 menguji-validitas: apakah tiga estimator-dimensi **independen** — yang untuk
manifold-Minkowski sejati WAJIB memberi angka SAMA — sepakat pada kun?

## 2. Estimator dan kalibrasi (ketiga terverifikasi)

Tiga estimator, ketiganya dikalibrasi ke sprinkling interval-Minkowski dan terbukti recover
$d=2/3/4$:

| estimator | mekanisme | kalibrasi $d{=}2/3/4$ |
|---|---|---|
| Myrheim–Meyer | ordering-fraction $f=R/\binom{N}{2}$ | $f=0{,}49/0{,}23/0{,}10$ |
| midpoint-scaling | $d=\log_2(\lvert[x,y]\rvert/\lvert[x,m]\rvert)$ | $d=2{,}03/2{,}96/4{,}11$ |
| chain-length | $L\sim N^{1/d}$ | $L=18{,}7/9{,}3/6{,}3$ |

Kalibrasi midpoint-scaling langsung memberi $d$ tanpa interpolasi ($2{,}03$ untuk $d{=}2$ =
nilai-persis) — estimator-terbersih.

## 3. Vonis: BERCABANG (H-DK1-BERCABANG terpicu)

![DK1: tiga estimator bercabang, manifold-hood gugur]({{artifact:6e2b5daf-d349-41db-9771-3b7cf78efe34}})

Pada DAG kun, ketiga estimator **tidak sepakat dan cabangnya melebar dengan $N$**:

| $N$ | Myrheim–Meyer | midpoint | chain-length | spread |
|---|---|---|---|---|
| 500 | $2{,}62$ | $2{,}29$ | $2{,}00$ | $0{,}62$ |
| 1000 | $2{,}75$ | $2{,}16$ | $2{,}00$ | $0{,}75$ |
| 2000 | $3{,}13$ | $1{,}99$ | $2{,}00$ | $1{,}14$ |
| 4000 | $3{,}82$ | $1{,}93$ | $2{,}00$ | $1{,}89$ |

Myrheim–Meyer NAIK ($2{,}6\to3{,}8$), midpoint TURUN ($2{,}3\to1{,}9$), chain DATAR ($2{,}0$).
Untuk manifold-sejati ketiganya wajib menyatu; di sini spread MELEBAR $0{,}62\to1{,}89$,
melewati ambang-bercabang $1{,}0$ yang dibekukan pra-registrasi. **VONIS: kun-DAG BUKAN
manifold-like** — dan konsekuensi langsungnya: **angka Myrheim–Meyer $\sim3$ dari probe adalah
fatamorgana**, persis pelajaran gap-$d_{\rm embed}$.

## 4. Diagnosis mekanisme (mengapa MM naik-semu)

Myrheim–Meyer naik bukan karena dimensi mendekati 4, melainkan karena **ordering-fraction $f$
turun akibat pengenceran-antichain** — makin banyak pasangan tak-terkait (elemen "sezaman"),
$f$ turun, dan rumus MM salah-baca penurunan itu sebagai dimensi-naik. Bukti-silang: chain-length
DATAR di $2{,}0$ konsisten dengan tinggi-rantai $\sim\log N$ (bukan $N^{1/d}$) — arah-kausal kun
**juga small-world**, sama seperti sisi-tak-berarahnya. Midpoint yang mengukur volume-skala
malah TURUN menuju $\sim2$, menegaskan tak-ada volume-4D.

## 5. Konsekuensi untuk utang d=4

Prioritas-1 yang saya rekomendasikan (baca kun sebagai causal-set intrinsik) **tervonis
negatif** — tapi persis jenis vonis yang uji ini dirancang tangkap, dan ia menutup rute yang
tampak-menjanjikan sebelum sumber-daya terbuang ke $N$-besar. Arah-kausal kun bukan
ruang-waktu; ia small-world di kedua arah (spasial dan kausal). **Ini menyatukan diagnosis
fase-blob ke vonis yang lebih kuat:** bukan hanya sisi-spasial yang blob — DAG-kausalnya juga.
Aset-$K_{\rm skew}$ yang kritik-teks tak-antisipasi ternyata tak menyelamatkan, karena
non-kovarian-urutan (frontier-degc, RE1) merusak struktur-kausal itu sendiri.

Rute-tersisa (turun-peringkat setelah DK1): (i) intervensi-kombinasi RE1 (buang-reembed +
embedding-mengembang) pada sisi-spasial — tapi DK1 memperingatkan sisi-spasial mungkin objek-
salah; (ii) yang lebih fundamental: **ganti frontier-degc dengan aturan kovarian-sejati**
(akar syarat-4), karena tanpa kovarian, baik $d_s$-spasial maupun $d$-kausal tak-bermakna.
DK1 menaikkan prioritas kovarian dari ke-3 menjadi prasyarat-wajib.

## 6. Batas-keberlakuan

Vonis mengikat `spectral_grow` standar. Ketiga estimator terkalibrasi-terverifikasi pada
sprinkling (bukan diklaim tanpa uji). Transitive-closure eksak (bukan aproksimasi). Ambang
spread $>1{,}0$ tak digeser. $N$ hingga $4000$ (3 seed); spread melebar-monoton, jadi $N$ lebih
besar hanya memperkuat vonis, bukan membaliknya. Vonis mengikat DAG-urutan-lahir; DAG-alternatif
(mis. dari $K_{\rm skew}$ setelah aturan kovarian-diperbaiki) adalah objek berbeda, belum diuji.
