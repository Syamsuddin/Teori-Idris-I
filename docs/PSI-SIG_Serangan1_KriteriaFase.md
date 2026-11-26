# Serangan-1 — U-Kriteria-Fase-Crumpled: vonis GAGAL-A + GAGAL-B

*Pra-registrasi dibekukan `handoff/prereg_serangan1_kriteria_fase.json`
(sha256 `9d1cc428…`, 2026-07-30T12:10:13Z) **sebelum** analisis dijalankan.*

## Pertanyaan

§4.31b membuang cabang-crumpled atas dasar "sidik-jari-fase $\deg_{\max}$" dan menyimpulkan
cabang-fisis $d_s^{\rm dyn}\approx4{,}20$, $\Delta\approx0{,}06$ (arah-LULUS untuk C1). Apakah
pembuangan itu **berprinsip**, atau bergantung-pemilihan-cabang?

## Cacat-akar yang ditemukan: jam yang dibandingkan berbeda

Kedua lengan dibandingkan pada **flip-mentah**. Tetapi $N_4$ berbeda $7{,}7\times$:

| lengan | $N_4^{\rm awal}$ | flip maks | $\tau=$ flip$/N_4^{\rm awal}$ |
|---|---:|---:|---:|
| $L{=}12$ reguler | 497.664 | 75 jt | **150,7** |
| $L{=}16$ reguler | 1.572.864 | 75 jt | **47,7** |
| $L{=}20$ reguler | 3.840.000 | 45 jt | **11,7** |
| $L{=}20$ crumpled | 4.055.894 | 30 jt | **7,4** |

$L{=}20$ hanya menempuh $1/13$ waktu-MC $L{=}12$. Perbandingan lama menyandingkan
potongan-awal satu lintasan dengan potongan-akhir lintasan lain.

## GAGAL-A: pembeda "jenuh vs tumbuh" tidak ada

Pada $\tau$ ternormalisasi, **keempat** lengan naik-monoton tanpa jenuh:

| lengan | $\deg_{\max}$ vs $\tau$ | $\rho$ | $p_{\rm eksak}$ |
|---|---|---:|---:|
| $L{=}12$ reguler | 30 → 64 → 88 → 128 → 146 → 148 | $+1{,}000$ | $0{,}00278$ |
| $L{=}16$ reguler | 30 → 53 → 60 → 66 → 74 → 78 | $+1{,}000$ | $0{,}00278$ |
| $L{=}20$ reguler | 30 → 49 → 56 → 57 | $+1{,}000$ | $0{,}0833$ |
| $L{=}20$ crumpled | 115 → 115 → 120 | $+0{,}866$ | $0{,}6667$ |

$p$ lewat enumerasi permutasi penuh; lantai $n{=}6$ adalah $0{,}00278$, $n{=}4$ adalah $0{,}0833$,
$n{=}3$ adalah $0{,}333$ (lengan-crumpled tak-berdaya-uji sendirian — itu sebabnya kesimpulan
bersandar pada lengan-reguler yang berdaya).

Kedua cabang berbeda **tingkat** ($57$ vs $120$ — warisan titik-mula) tetapi **sama-tren**. Sifat
yang dipakai membuang cabang-crumpled dimiliki juga oleh cabang yang dipertahankan.

**Satu klaim saya cabut sendiri.** Perbandingan **laju** pertumbuhan antar-lengan tidak dipakai:
ia terbalik tergantung basis-selang — reguler tampak $3{,}41\times$ lebih cepat dengan basis
$\tau{=}0$, tetapi $0{,}76\times$ (lebih lambat) dengan basis snapshot-1. Besaran yang berubah-arah
menurut pilihan-basis bukan bukti. Vonis bersandar pada **monotonisitas**, yang tak butuh
estimasi derau dan tak bergantung basis.

## GAGAL-B: "lereng-nol" bersifat transien

Lereng $\mathrm{d}d_s/\mathrm{d}\tau$ per selang:

| lengan | lereng berurut |
|---|---|
| $L{=}20$ | $0{,}01165$ · $0{,}00398$ · **$0{,}00034$** ← plateau dideklarasi di sini |
| $L{=}16$ | $0{,}00961$ · $0{,}00418$ · **$0{,}00034$** · $0{,}00319$ ← **bangkit $9{,}3\times$** · $0{,}00069$ |
| $L{=}12$ | $0{,}00924$ · $0{,}00494$ · $0{,}00732$ · $0{,}00632$ · $0{,}00135$ |

$L{=}16$ menyentuh **nilai lereng identik** yang dipakai $L{=}20$ untuk mendeklarasi plateau, lalu
meninggalkannya. Lereng-mendekati-nol bukan tanda ekuilibrium; ia jeda yang dilewati bila jam
dibiarkan berjalan.

## Bukti-pemberat: "cabang-reguler" pun akhirnya crumple

Pada $\tau=150{,}7$, lengan-**reguler** $L{=}12$: $d_s=5{,}44$, $\deg_{\max}=148$,
$N_4/N_4^{0}=0{,}85$ (volume kolaps). Cabang-crumpled yang **dibuang**: $d_s=4{,}51$,
$\deg_{\max}=120$. Lengan yang disebut sehat **melampaui** cabang yang dibuang pada **kedua**
penanda. Tidak ada dua-cekungan-stabil yang dipisah-prinsip — yang ada satu lintasan-crumpling
yang ketiga lengan tempuh dengan kecepatan berbeda menurut $N_4$.


![Serangan-1: (A) keempat lengan deg_max naik-monoton pada waktu-MC ternormalisasi τ=flip/N4 — tak-satu pun jenuh, jadi pembeda “jenuh vs tumbuh” tidak ada; (B) L=16 menyentuh lereng 0,00034 yang dipakai L=20 mendeklarasi plateau lalu bangkit 9,3×; (C) lengan-reguler L=12 mencapai d_s=5,44/deg_max=148/volume-kolaps, melampaui cabang-crumpled yang dibuang]({{artifact:304d7d90-fe18-46de-a524-d34c444e59ba})

## Konsekuensi

1. Klaim $d_s^{\rm dyn}\approx4{,}20$ sebagai **nilai-setimbang** dicabut. $4{,}2046$ adalah
   bacaan pada $\tau=11{,}7$ dengan lereng masih positif → **batas-bawah**.
2. $\Delta$ vs kontrol-statik $4{,}046$ adalah $\ge{+}0{,}1586$ — **sudah melampaui ambang
   GAGAL-tegas $0{,}15$** pra-registrasi lama, dan nilai-sejati lebih tinggi.
3. C1 (prediksi-CMB) kembali **terbuka dengan arah-GAGAL**, bukan arah-LULUS.
4. `U-Kriteria-Fase-Crumpled` **mengeras**: bukan hanya kriteria-pembuangan yang belum
   berprinsip, melainkan **premisnya** (dua-cekungan-terpisah) yang belum tegak.
5. Tangga-FSS dinamik **tak-terbangun** dari data-ada: pada $\tau$ tercocok hanya **2 titik sah**
   ($L{=}16$ terukur-eksak di $\tau{=}9{,}5$; $L{=}20$ interpolasi-rapat), sedangkan fit
   $d_\infty+aL^{-b}$ butuh $\ge4$. $L{=}12$ hilang karena snapshot-pertamanya sudah $\tau{=}30{,}1$.

## Yang TIDAK jatuh

Fakta-pengamatan §4.31b — dua titik-mula tak-bertemu dalam $15$–$45$ jt flip — tetap berdiri.
Yang dicabut adalah **tafsirnya** sebagai dua-fase-stabil dengan satu yang fisis. Sumbangan-dinamik
di atas kisi-beku juga nyata, hanya besarnya tak-terkunci. Estimator tak-tertuduh: analisis memakai
keluaran mesin `relax_2arm.py` yang asli — pelajaran §4.41f (jangan tulis-ulang konstruksi di
dalam sel) diterapkan.

## Batas-jujur atas serangan ini sendiri

- **Bukan uji-buta.** `relax_regular_L12/L16.json` dan `relax_2arm_final.json` sudah ada di
  penyimpanan dan **saya membacanya sebelum membekukan kriteria**. Ini re-analisis; dinyatakan
  eksplisit di pra-registrasi agar tidak di-kredit-berlebih.
- **Satu seed per lengan** → derau antar-seed pada $\deg_{\max}$ tak-terukur. Karena itu
  statistik-utama adalah monotonisitas (bebas-derau), bukan lever/derau.
- Prediksi-buta untuk run-lanjutan sudah didaftarkan di pra-registrasi sebelum data baru diambil.

## Langkah yang kini wajib

Bukan $L$ lebih besar, melainkan **$\tau$ lebih panjang pada $L$ yang sudah ada** (agar
$L{=}16$/$20$ mencapai $\tau$ yang $L{=}12$ sudah tempuh) **plus replikasi-seed**. Dan kriteria-fase
harus dirumuskan dari besaran yang **terbukti** membedakan: kandidat **$d_H$ (dimensi-Hausdorff)**,
yang belum diukur pada kedua cabang. $\deg_{\max}$ tidak layak dipakai lagi — ia terbukti hanya
menandai posisi pada jam-MC.
