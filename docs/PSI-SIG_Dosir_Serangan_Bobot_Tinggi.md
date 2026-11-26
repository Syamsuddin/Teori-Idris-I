# Dosir Serangan — Tiga Utang Berbobot Tertinggi (pasca-pencabutan §4.41f)

*Disusun setelah pencabutan §4.41f (makalah v59). Saringan yang dipakai bukan "mana yang
menarik" melainkan tiga syarat berurut, dan sebuah utang harus lolos **ketiganya**:*

1. **Bobot-struktural** — apakah menutupnya mengubah status *pilar* atau membebaskan uji lain
   yang sekarang tersekat? (Utang yang hanya menambah satu kurva empirik: bobot rendah.)
2. **Daya-uji** — apakah lever-nya jauh melebihi derau observabelnya? *Ini saringan yang
   §4.41f gagal lewati: lever-$N$ 4× menggerakkan $\lambda_2$ hanya $+0{,}34\%$ sementara
   derau $c^*$ sendiri $\pm0{,}43\%$ — rasio $0{,}79$, artinya uji itu tak pernah bisa
   memutuskan apa pun. Saringan ini kini wajib dihitung SEBELUM menjalankan.*
3. **Dua-ujung-terminal** — apakah hasilnya mengikat di kedua arah? Serangan yang hanya bisa
   "berhasil atau tidak-konklusif" bukan uji; ia harus bisa **menjatuhkan** sesuatu.

Konteks papan-skor: lima pilar **mapan** (#2 GR, #3 QM, #4 penyatuan, #7, #9). Hanya
**#1 Ruang-waktu 4D** berstatus *"2 sebagian ⚠ di bawah tekanan"*. Karena itu bobot tertinggi
terkonsentrasi pada apa yang menyekat #1 dan pada front yang belum punya uji sama sekali.

---

## SERANGAN 1 — U-Kriteria-Fase-Crumpled: hapus sirkularitas pemilihan-cabang

**Utang:** `U-Kriteria-Fase-Crumpled` (Jenjang I, tag T3, lahir dari uji-histeresis §4.31b).
**Status:** terbuka.

### Mengapa bobot tertinggi

Ini **utang yang sama-kelas dengan dosa yang baru saya cabut.** Uji-konvergensi dua-arah
$L{=}20$ menyingkap histeresis dua-cabang: konfigurasi direlaksasi dari kisi-reguler menuju
$d_s^{\rm dyn}\approx4{,}20$ (plateau bersih, hub terbatas $\deg_{\max}\sim57$), sedangkan
konfigurasi-crumpled snap-4 mandek di $d_s\approx4{,}50$ dengan hub **tumbuh**. Vonis-CMB (C1)
saat ini memakai cabang pertama dan membuang yang kedua — **tetapi pembuangan itu belum
berprinsip.** Selama begitu, angka $4{,}20$ (dan lewat itu $n_s$) bergantung pada
*pemilihan-cabang oleh tangan*, persis bentuk kesalahan yang membuat §4.41f runtuh: kriteria
ditetapkan setelah melihat data.

Bobotnya berlipat karena ia **menyekat** dua hal sekaligus: (a) vonis C1 ambigu antara
$\Delta{=}0{,}06$ (fisis) dan $\Delta{=}0{,}30$ (crumpled); (b) `U-Tangga-FSS-Dinamik-Fisis`
tak bermakna sebelum "cabang-fisis" terdefinisi tanpa sirkularitas — ia mensyaratkan serangan
ini lebih dulu.

### Rancangan

Uji apakah pembeda-fase **berprinsip** ada, memakai pembeda baku CDT (fase-C geometris-terentang
vs branched-polymer/crumpled) yang bukan karangan kita sendiri:

- Ukur $\deg_{\max}(N)$ pada **kedua** cabang lintas $L{=}8/12/16/20$, direlaksasi sampai plateau,
  beberapa seed. Uji hipotesis: cabang-fisis $\deg_{\max}=O(1)$ (tak-tumbuh-$N$), cabang-crumpled
  $\deg_{\max}\sim N^{\alpha}$ dengan $\alpha>0$ tegas.
- Ukur dimensi-Hausdorff $d_H$ (jarak-graf) pada kedua cabang. Fase-crumpled baku: $d_H\to\infty$.
- Kunci kriteria **sebelum** membaca $d_s$: keputusan buang/simpan harus dibuat dari
  $(\deg_{\max}, d_H)$ saja, lalu $d_s$ dibaca sesudahnya.

### Pra-registrasi (ditulis sebelum menjalankan)

- **LULUS** — $\alpha_{\rm crumpled}>0$ dengan Spearman $p_{\rm eksak}<0{,}05$ **dan**
  $\alpha_{\rm fisis}$ konsisten-nol ($|\alpha|<2\sigma$): pembuangan cabang menjadi berprinsip,
  C1 naik dari "arah-LULUS bergantung-tafsir" ke "LULUS-berprinsip".
- **GAGAL** — bila cabang-crumpled **juga** menunjukkan $\deg_{\max}$ terbatas dan $d_H$ hingga:
  tak ada prinsip yang membuangnya. Maka **klaim $d_s^{\rm dyn}\approx4{,}20$ harus dicabut**, C1
  kembali ambigu, dan pilar #1 turun. Ini risiko nyata, bukan formalitas.
- Jumlah titik: minimal $L{=}8/12/16/20$ (empat) × 3 seed. Untuk $n{=}4$ lantai $p$-eksak
  dua-sisi $=0{,}0833$; **$n{=}3$ dilarang** (lantai $0{,}333$ = daya-uji nol).

### Uji-daya (saringan 2)

Lever: $\deg_{\max}$ bergerak dari $\sim57$ (terbatas) ke makroskopik antar-cabang — **orde
besaran**, bukan persen. Derau antar-seed pada $\deg_{\max}$ jauh lebih kecil. Rasio lever/derau
diperkirakan $\gg10$; wajib diverifikasi dengan 3 seed pada satu $L$ **sebelum** tangga penuh
dijalankan. *Bandingkan: §4.41f punya rasio $0{,}79$.*

### Biaya & risiko

Lengan-reguler $L{=}20$ sudah selesai (plateau $4{,}205$); yang perlu ditambah adalah lengan
crumpled dan $L$ menengah. Relaksasi-sampai-plateau per titik itu mahal → kandidat VPS.
**Risiko:** hasil GAGAL menurunkan pilar #1. Justru itu yang membuatnya berbobot.

---

## SERANGAN 2 — U-Asal-Celah-Spektral: rasio-massa tak-berdimensi

**Utang:** `U-Asal-Celah-Spektral` (Jenjang II, tag T2/T3, lahir dari §4.36c $E{=}mc^2$),
bersambung `U-Hierarki-Massa`. **Status:** rute terbuka, kelayakan-arah sudah positif.

### Mengapa bobot tinggi

§4.36c menetapkan **massa = celah-spektral** ($E{=}\hbar\mu$ eksak), tetapi **nilai** $\mu$ masih
*input*. Bobotnya datang dari satu sifat yang jarang: target-nya **tak-berdimensi**, sehingga
jatuh di sisi-benar tembok-dimensi — dapat diuji **tanpa jangkar** $\ell_P$. Rasio massa lepton
diukur eksternal dengan presisi sangat tinggi ($m_\mu/m_e\approx206{,}77$;
$m_\tau/m_\mu\approx16{,}82$), jadi ini front di mana teori berhadapan dengan angka yang **tidak
bisa ia geser**.

Dan mekanismenya sudah hidup, bukan spekulasi: uji-kelayakan `U-Hierarki-Massa` memberi
splitting-tunneling dua-cacat $\Delta E\propto e^{-1{,}67R}$ **eksponensial-eksak**
($R^2{=}1{,}000000$, empat titik bersih $R{=}6\text{–}18$), dan hierarki-target $m_e/m_P$
tercapai di $R\approx33$ langkah-kisi — moderat, **tanpa fine-tuning**. Pembanding
celah-dari-kedalaman-sumur berskala $V_0^{1{,}17}$ dan menuntut $V_0\sim10^{-20}$ (ditolak
naturalness). Arah sudah tervonis: hierarki **harus** lewat mekanisme eksponensial.

### Rancangan

Ubah mekanisme itu dari *penjelas-orde* menjadi *peramal-rasio*:

- Turunkan konstanta-peluruhan $\kappa$ dan jarak-cacat-efektif $R$ dari struktur-kun
  (derajat, genus, $b_1$) — **bukan** dari pencocokan ke massa terukur.
- Prediksi rasio: $m_i/m_j=e^{\kappa(R_j-R_i)}$; dengan tiga cacat, dua rasio independen keluar
  dari satu $\kappa$ → **over-determinasi**, bukan kurva-fit.
- Uji-sirkularitas Protokol Status-Derivasi §3 wajib dilewatkan: $\kappa$ dan $R$ dibekukan
  sebelum rasio terukur dibaca.

### Pra-registrasi

- **LULUS** — dua rasio independen ($m_\mu/m_e$, $m_\tau/m_\mu$) terprediksi dalam $\pm10\%$ dari
  **satu** $\kappa$ yang diturunkan-struktur, tanpa parameter tambahan.
- **GAGAL** — bila $\kappa$ harus disetel berbeda per-rasio (maka ini fit, bukan derivasi), atau
  bila rasio terprediksi menyimpang $>2\times$. Vonis: mekanisme eksponensial menjelaskan
  *hierarki* tetapi bukan *spektrum* — dicatat sebagai hasil-negatif dan front ditutup.
- **Larangan eksplisit:** dilarang merakit konstanta dari kombinasi $\pi$, $\ln2$, $\sqrt{}$ agar
  mendekati sasaran. Itu penyakit penyebut $4{,}17$ pada §4.41f.

### Uji-daya

Lever: rasio massa membentang **dua orde** ($206{,}8$ dan $16{,}8$); derau numerik pada $\Delta E$
kecil ($R^2{=}1{,}000000$ pada empat titik). Rasio lever/derau sangat besar — inilah front dengan
daya-uji tertinggi yang tersedia, kebalikan dari §4.41f. Catatan-kehati-hatian: titik $R\ge22$
sudah di lantai-presisi $10^{-15}$ dan harus dibuang, seperti pada uji-kelayakan.

### Biaya

Ring $N{=}4096$ sudah cukup untuk splitting (terjangkau lokal). Beban sebenarnya bukan komputasi
melainkan **derivasi** $\kappa,R$ dari struktur-kun — kerja analitik.

---

## SERANGAN 3 — U4: buktikan H1 lewat Benjamini–Schramm

**Utang:** `U4 — Buktikan H1 eksplisit` (Jenjang I). **Status:** jalur bukti nyata, terbuka.

### Mengapa bobot tinggi

Ini satu-satunya kandidat yang mengubah status **derivasi**, bukan menambah data. Teorema A
($\varepsilon_c\sim N^{-1/2}$) kini **bersyarat** pada H1 ($\Delta_{\rm bulk}\sim N^{-1}$) dan H2
($v_{\rm lokal}\sim N^{-1}$). Menutup H1 menyisakan **satu** penghalang (L3, universalitas
Erdős–Yau geometris) — artinya sebuah hasil naik dari "berlaku jika" menjadi "berlaku".

Ada alasan kedua yang spesifik pada situasi sekarang: keluarga penskalaan yang gagal saya
turunkan di §4.41f ($\varepsilon=c/N$) berada **dalam keluarga yang sama** dengan Teorema A.
Menutup H1 memberi $\varepsilon_c\sim N^{-1/2}$ sebagai hasil **terderivasi** — yaitu tepat jenis
landasan yang, bila ada, akan membuat pertanyaan-mesoskala bermakna alih-alih menjadi pembagian
dua bilangan hampir-tetap.

Alat-nya juga sudah dikoreksi dan tercatat: **graphon adalah rezim salah** untuk program ini
(teori-graphon = limit graf-padat; graf-tumbuh-kun sparse berderajat-tetap $2k{=}8$, kerapatan
$0{,}006\to0{,}001$ saat $N$ naik). Limit yang benar untuk graf-sparse-derajat-terbatas adalah
**Benjamini–Schramm** (local weak convergence)/graphing — dan itu memang jalur yang U4 tunjuk.

### Rancangan

- Bagian analitik: susun bukti $\Delta_{\rm bulk}\sim N^{-1}$ lewat konvergensi
  Benjamini–Schramm pada graf berderajat-terbatas; identifikasi asumsi minimal yang dibutuhkan
  (unimodularitas, keterbatasan derajat) dan **nyatakan mana yang belum terbukti untuk kun**.
- Bagian numerik (uji-jatuh untuk buktinya): ukur eksponen $\Delta_{\rm bulk}\sim N^{-\beta}$
  lintas $N$ berdekade. Bukti meramalkan $\beta=1$ **eksak**.

### Pra-registrasi

- **LULUS** — $\beta=1{,}00\pm0{,}05$ lintas minimal lima nilai $N$ berdekade, **dan** bukti
  analitik berdiri tanpa asumsi yang gagal dipenuhi kun.
- **GAGAL** — $\beta$ menyimpang tegas dari 1 (mis. $\beta\approx1/2$ atau bergantung-$k$): H1
  salah, dan **Teorema A kehilangan satu kaki** — konsekuensinya menjalar ke setiap klaim yang
  memakai $\varepsilon_c\sim N^{-1/2}$. Terminal di kedua ujung.
- Lima titik $N$ → lantai $p$-eksak $0{,}0167$; memadai.

### Uji-daya

Lever: eksponen diuji lintas **dekade** $N$, jadi rentang $\Delta_{\rm bulk}$ orde-orde besaran,
sementara derau spektral per-titik kecil. Ini kebalikan geometris dari §4.41f: di sana lever 4×
menghasilkan gerak $0{,}34\%$; di sini lever berdekade menghasilkan gerak orde-besaran. Aman.

### Biaya

Numeriknya murah (celah spektral pada graf sparse; sparse-eigensolver, bukan matriks-padat
$O(N^2)$ seperti mesin BD). Beban ada di sisi bukti.

---

## Peringkat dan alasan

| # | Serangan | Yang dibayar | Bobot | Lever/derau | Ujung-terminal |
|---|---|---|---|---|---|
| 1 | U-Kriteria-Fase-Crumpled | sirkularitas pemilihan-cabang; sekat C1 + Tangga-FSS | **tertinggi** — menyentuh satu-satunya pilar yang tertekan | $\gg10$ (perlu verifikasi 3-seed dulu) | ya — GAGAL mencabut $d_s^{\rm dyn}{\approx}4{,}20$ |
| 2 | U-Asal-Celah-Spektral (rasio-massa) | nilai $\mu$; spektrum-massa | tinggi — front baru, tak-berdimensi, data eksternal presisi-tinggi | sangat besar (rasio 2 orde) | ya — GAGAL menutup front |
| 3 | U4 / H1 Benjamini–Schramm | Teorema A: bersyarat → berdiri | tinggi — mengubah status derivasi, bukan menambah kurva | besar (lever berdekade) | ya — GAGAL melemahkan Teorema A |

**Urutan pelaksanaan:** 1 lebih dulu, karena 1 menyekat `U-Tangga-FSS-Dinamik-Fisis` yang
merupakan cut terukur paling tajam pada pilar #1 — dan menjalankan Tangga-FSS sebelum
kriteria-cabang dibekukan akan mengulang kesalahan §4.41f dalam bentuk baru. Serangan 2 dan 3
independen dari 1 dan boleh berjalan paralel; 3 murah secara komputasi.

## Hubungan dengan dosir prioritas sebelumnya (bukan pembalikan)

Dosir `PSI-SIG_Utang_Falsifikasi_Terberbobot.md` (art cc6ee690) menyimpulkan bahwa utang
falsifikasi paling berbobot adalah $d_\infty^{\rm dyn}$ — limit-$N$ cabang-dinamik — dengan alasan
ia menjatuhkan serentak klaim ruang-waktu-4D, prediksi-CMB $n_s{=}5{-}d_s$, dan status gerbang-$\mathbb{D}$;
dan bahwa C1 dan C4 sesungguhnya **satu** utang, dengan C2 sebagai diagnostik-pendukungnya.

**Peringkat di dosir ini tidak membatalkan vonis itu — ia menunjuk prasyaratnya.** Serangan 1
(U-Kriteria-Fase-Crumpled) dan `U-Tangga-FSS-Dinamik-Fisis` **adalah** jalan menuju
$d_\infty^{\rm dyn}$: Tangga-FSS yang mengekstrak angka itu mensyaratkan "cabang-fisis" sudah
terdefinisi, dan pendefinisian itulah yang belum berprinsip. Menjalankan Tangga-FSS lebih dulu akan
menghasilkan angka yang bergantung pemilihan-cabang — bentuk kesalahan yang sama dengan §4.41f,
hanya pada observabel berbeda.

Jadi urutannya: **Serangan 1 membekukan kriteria → Tangga-FSS mengekstrak $d_\infty^{\rm dyn}$ →
vonis C1/C4 (dan diagnostik C2) jatuh tempo bersama.** Yang berubah dari dosir lama hanyalah
pengetahuan bahwa langkah pertama itu wajib dan tak boleh dilewati, ditambah saringan daya-uji yang
sekarang diterapkan sebelum tangga dijalankan.


## Yang TIDAK saya sarankan, dan sebabnya

- **U-Burnside-Ensembel** — dokumen sendiri menyebutnya prioritas rendah: observabel
  ($d_s,\sigma(a_1)$) tak berubah, hanya normalisasi-entropi-absolut. Tak mengubah status pilar.
- **U-Heisenberg-4D-plateau** — konfirmatori, bukan pembuka-syarat; struktur aljabar sudah eksak
  $\forall N$, yang tersisa hanya limit-numerik ($0{,}463\to0{,}5$). Bobot rendah per biaya VPS.
- **U3 (basis pointer)** — nyata, tetapi pilar #3 sudah **mapan**; marginal-bobotnya kecil
  dibanding tiga di atas.
- **U-Konvergensi-d∞** — menarik justru karena bisa memfalsifikasi teori lewat matematikanya
  sendiri (bila derivasi memberi $4{,}000$ eksak), tetapi ia beririsan dengan Serangan 1 pada
  pilar yang sama dan menuntut ekspansi Seeley–DeWitt yang jauh lebih berat. Kandidat gelombang
  berikutnya.
- **Melanjutkan derivasi-$c$ lewat rute spektral** — ditutup untuk sekarang. Bukan karena gagal
  sekali, melainkan karena observabelnya ($c^*$ dari P-min, derau $\pm0{,}43\%$) tidak punya
  lever yang cukup pada $N$ yang terjangkau. Rute itu baru layak dibuka lagi bila muncul lever
  **dimensi** atau $\kappa$ yang berjangkauan — mis. petunjuk $\lambda_2$ memuncak di $d{=}4$
  (lever-dimensi $19\%$), yang statusnya belum-diuji dan berdiri di luar dosir ini.

---

*Catatan disiplin yang berlaku untuk ketiganya: pra-registrasi ditulis dan dibekukan sebelum
data dibaca; $p$-eksak lewat enumerasi permutasi ($p$ asimtotik scipy tak-sah untuk $n\lesssim5$);
uji-daya (lever vs derau) dihitung sebelum tangga penuh dijalankan; dan hasil-negatif dilaporkan
apa-adanya tanpa perakitan konstanta.*
