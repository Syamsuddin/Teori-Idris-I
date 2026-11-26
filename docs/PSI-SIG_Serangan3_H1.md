# Serangan-3 — U4: H1 LULUS, tetapi Teorema A belum tegak

*Pra-registrasi dibekukan `handoff/prereg_serangan3_H1.json` (sha256 `9639f76c…`,
2026-07-30T13:16:28Z) **sebelum** $\Delta_{\rm bulk}$ dihitung pada graf apa pun. Ini
**uji-buta sejati** — berbeda dari Serangan-1 (re-analisis data-ada) dan Serangan-2 (rasio-massa
konstanta buku-teks).*

## Pertanyaan

Teorema A (§4.11 R4c) menyatakan crossover GOE→GUE pada $H(\varepsilon)=L_{\rm sym}+i\varepsilon
K_{\rm skew}$ terjadi pada $\varepsilon_c\sim N^{-1/2}$ — tetapi **bersyarat** pada H1:
$\Delta_{\rm bulk}\sim N^{-1}$. Apakah H1 berlaku?

## H1 — LULUS

$\Delta_{\rm bulk}$ = spasi-rata-rata nilai-eigen $L_{\rm sym}$ pada kuartil-tengah spektrum
(mode-nol dibuang), diukur dengan mesin-graf asli `tifpy_generative` / `tifpy_kuhn` — bukan
konstruksi tulis-ulang di dalam sel (pelajaran §4.41f butir-3).

| keluarga | $\langle k\rangle$ | lever-$N$ | $\beta$ | $R^2$(log) | spasi-nol di bulk |
|---|---:|---:|---:|---:|---:|
| `random_sphere` | 6,0 | 11$\times$ | **0,9999** | 0,999989 | **0,0 %** |
| `degree_bounded_sphere` | 6,0 | 6,8$\times$ | **1,0009** | 0,999994 | **0,0 %** |
| torus-Kuhn $n{=}2$ (deg 6) | 6 | 28$\times$ | 1,0001 | 0,999844 | 91,6 % |
| torus-Kuhn $n{=}3$ (deg 14) | 14 | 31$\times$ | 1,0026 | 0,996864 | 98,2 % |
| torus-Kuhn $n{=}4$ (deg 30) | 30 | 16$\times$ | 1,0456 | **0,982373** | 99,1 % |

**Vonis pra-registrasi:** pada dua keluarga non-degenerat, $\beta=1{,}0004\pm0{,}0004$ dengan
$R^2>0{,}99998$ — ambang $1{,}00\pm0{,}05$ dan $R^2\ge0{,}995$ **terpenuhi**. Sebaran
antar-keluarga $0{,}0010$ (ambang H1b $0{,}10$) → **universalitas LULUS** juga.

**Mengapa kisi-Kuhn dibuang dari vonis (dinyatakan, bukan disembunyikan).** Pada kisi
bersimetri-tinggi, $92$–$99\%$ spasi-bulk adalah **nol**: spektrum sangat degenerat (torus-Kuhn
$n{=}4$, $L{=}9$, $N{=}6561$ hanya punya **71 nilai-eigen berbeda**). Di sana $\Delta_{\rm bulk}$
mengukur cacah-degenerasi — yang berubah tak-mulus dengan $L$ menurut teori-bilangan — alih-alih
kerapatan-keadaan. Itulah sebab $n{=}4$ tak-stabil: $\beta$ berayun $1{,}046\to0{,}947\to1{,}110$
saat titik-terkecil dibuang berturut-turut; itu sebaran, bukan konvergensi finite-size. Yang
menarik: $\beta{=}1$ **tetap muncul** pada $n{=}2$/$n{=}3$ meski spasi-individual runtuh — hukum-Weyl
bertahan pada tingkat-cacah.

**Konfirmasi keluarga mana yang relevan.** Teorema A hidup pada ensemble GOE. Diukur:
`random_sphere` $\langle r\rangle=0{,}5320$ dan `degree_bounded_sphere` $0{,}5332$ (acuan GOE
$0{,}5307$) — keduanya GOE. Kisi-Kuhn $n{=}4$ memberi $0{,}7071$, tetapi itu **artefak**: hanya 5
spasi tak-nol dari 4096 level.

## Yang saya temukan sambil bekerja, dan yang membatalkan klaim-penutupan

H1 bukan Teorema A. Mata-rantai di antaranya adalah $\varepsilon_c\sim\sqrt{\Delta_{\rm bulk}}$
(argumen-RMT: crossover saat elemen-matriks pemecah-T sebanding spasi-level). Rantai itu **saya uji
juga** — dan ia tidak terukur:

| $N$ | $\varepsilon_c$ (4 seed) | CV |
|---|---|---:|
| 700 | 0,01123 / 0,03138 / 0,01807 / 0,00397 | **63 %** |
| 1800 | 0,01235 / 0,01656 / 0,00826 / 0,01152 | **24 %** |

Derau antar-seed $\approx43\%$, sedangkan lever-harapan antara $N{=}700$ dan $1800$ hanya
$\sqrt{1800/700}=1{,}60\times$ ($+60\%$). **Rasio lever/derau $=1{,}4$** — hampir di lantai. Ini
gejala yang sama dengan §4.41f (rasio $0{,}79$), dan aturan yang saya pegang sejak itu berlaku di
sini juga: mata-rantai ini **tidak boleh diklaim lulus maupun gagal**. Ia **tak-terukur** pada $N$
terjangkau lokal.

## Sisi analitik: apa yang benar-benar dibutuhkan, dan mana yang belum ada

Pra-registrasi mewajibkan ini dinyatakan; numerik saja tidak menutup U4.

Bukti $\Delta_{\rm bulk}\sim N^{-1}$ lewat Benjamini–Schramm memerlukan: **(i)** konvergensi
local-weak dari keluarga graf (ukuran spektral empirik konvergen ke ukuran-limit); **(ii)** ukuran
limit itu **absolut kontinu tanpa atom** pada jendela-bulk, dengan kerapatan tak-nol — inilah yang
memberi $\beta=1$; **(iii)** keterbatasan-derajat seragam; **(iv)** unimodularitas keluarga.

Status untuk kun: **(iii) terpenuhi** (derajat-terbatas, $\langle k\rangle{=}6$, $\deg_{\max}\le8$
terukur). **(i), (ii), (iv) BELUM terbukti untuk kun** — dan butir (ii) adalah yang paling
menggigit, karena data ini sendiri menunjukkan bahwa **atom besar ada** pada keluarga bersimetri
($92$–$99\%$ spasi-nol berarti ukuran-limit sangat beratom di sana). Jadi $\beta=1$ **bukan**
konsekuensi otomatis derajat-terbatas: ia butuh ketiadaan-atom, yang **gagal** pada satu subkelas
graf yang teori pakai (kisi-Kuhn dipakai untuk uji dimensi).


![Serangan-3: H1 beta=1 lulus pada keluarga non-degenerat; kisi bersimetri 92-99 persen spasi-nol; lapis-1 berdaya 490x sedangkan mata-rantai hanya 1,4]({{artifact:678908cd-8f58-4295-ae76-0e513ee1d639}})

## Vonis

**H1 LULUS untuk keluarga tak-teratur berderajat-terbatas** ($\beta=1{,}0004\pm0{,}0004$) — dan
keluarga itulah yang Teorema A pakai (terkonfirmasi GOE). **Tetapi U4 TIDAK tertutup**, atas dua
sebab yang masing-masing cukup:

1. **Asumsi-analitik belum diperiksa untuk kun** (ketiadaan-atom, unimodularitas, konvergensi
   local-weak) — dan data ini justru memperlihatkan ketiadaan-atom **gagal** pada subkelas
   bersimetri, jadi asumsi itu bukan formalitas.
2. **Mata-rantai $\varepsilon_c\sim\sqrt{\Delta_{\rm bulk}}$ tak-terukur** (rasio lever/derau
   $1{,}4$). H1 berdiri, tetapi jembatan dari H1 ke $\varepsilon_c\sim N^{-1/2}$ belum diuji.

Jadi: Teorema A naik dari "bersyarat pada dua hipotesis tak-teruji" menjadi **"satu kaki berdiri
secara numerik pada keluarga yang relevan; satu jembatan belum terukur; bukti analitik butuh tiga
asumsi yang belum diperiksa untuk kun"**. Itu kemajuan nyata, tetapi **bukan** penutupan — dan
pra-registrasi melarang saya menyebutnya penutupan.

## Yang dibutuhkan untuk menutup

- **Sisi-analitik (beban utama):** buktikan ketiadaan-atom pada ukuran-limit kun. Ini pertanyaan
  matematis tegas, dan datanya sudah memberi arah: keteraturan/simetri **menciptakan** atom, jadi
  yang perlu ditunjukkan adalah bahwa aturan-tumbuh kun menghasilkan keluarga yang cukup tak-teratur.
- **Mata-rantai:** turunkan derau $\varepsilon_c$ dengan rata-rata banyak-seed (bukan $N$ lebih
  besar). Dengan derau $43\%$ dan lever $60\%$, dibutuhkan $\sim\!30$ seed per titik untuk mencapai
  rasio $>5$ — itu murah, tetapi belum dijalankan.

## Batas-jujur

- $K_{\rm skew}$ **direkonstruksi** dari definisi §4.11 (antisimetri orientasi urutan-lahir pada
  tepi, dinormalkan spektral) karena ia tidak ada di alat tersimpan (`tifpy_spectral` /
  `tifpy_generative`); ia dibangun di sel sesi-lampau. Nilai $\varepsilon_c$ absolut karena itu
  bergantung rekonstruksi — tetapi vonis "tak-terukur" bersandar pada **derau antar-seed**, yang
  tidak bergantung normalisasi.
- Satu seed per titik pada tabel H1; derau-statistik $\Delta_{\rm bulk}$ kecil secara analitik
  ($\sim1/\sqrt{N/2}$, $1$–$6\%$) dan $R^2>0{,}99998$ mengonfirmasi tak-ada sebaran berarti.
- $\varepsilon_c$ diukur dengan diagonalisasi padat, jadi $N\le2800$; itu sebab lever-nya kecil.
