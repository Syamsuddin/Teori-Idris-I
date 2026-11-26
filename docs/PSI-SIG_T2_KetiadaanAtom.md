# T2 — Ketiadaan-atom GAGAL pada keluarga-kun-generatif: teorema-kembar tegak dan meramalkan atom yang tumbuh

*Protokol `analitik-matematis`: pernyataan + titik-gagal dibekukan sebelum pengukuran
(`handoff/prereg_T2_atom.json`, sha256 `5d98b0e2`, 2026-07-30T16:12:02Z).*

## 1. Masalah

$\beta=1$ (hukum-Weyl spasi-bulk, T1-H1) dan delokalisasi-bulk (H2$'$, T8) sama-sama menuntut
ukuran-spektral limit yang **bebas-atom**. Serangan-3 membuktikan kegagalannya bisa masif
(kisi-Kuhn: $92$–$99\%$ spasi-nol), dan T1 memindahkan kun ke kelas ekor-berat yang menutup
rute-bukti baku. T2 mengadili langsung: apakah keluarga-kun bebas-atom?

## 2. Teorema dan lema

**Teorema T2a (atom-kembar).** *Bila $C=\{v_1,\dots,v_m\}$ kelas kembar-lepas
($N(v_i)=N(v_j)$, saling tak-bertetangga), maka $\lambda=1$ adalah eigenvalue $L_{\rm sym}$
dengan multiplisitas $\ge m-1$.*

*Bukti.* Baris-$A$ identik memberi $(Ax)_w=A_{wv_i}-A_{wv_j}=0$ untuk $x=e_{v_i}-e_{v_j}$;
kembar-lepas menjamin komponen diagonal-silang nol. Derajat sama ($d_i=d_j$), maka
$x'=D^{1/2}x$ tetap di rentang yang sama dan $L_{\rm sym}x'=x'-D^{-1/2}AD^{-1/2}x'=x'$.
Terdapat $m-1$ vektor bebas-linear. $\blacksquare$

*Verifikasi kuantitatif (bukan sekadar kualitatif):* pada kun seed-0,
$\mathrm{mult}(\lambda{=}1)\ge$ kelebihan-kembar terpenuhi 3/3 ($1\ge1$, $1\ge1$, $30\ge24$);
selisih 6 pada $N{=}3200$ = motif non-kembar (sumber-(ii), karakterisasi-penuh = T2c terbuka).
Kontrol-positif mengkonfirmasi sumber-(ii) nyata: kisi-Kuhn punya atom masif ($3$–$8\%$ di
$\lambda{=}1$) dengan **nol kembar** — degenerasi orbit-automorfisme.

**Lema T2b (kun bebas-kembar-makro) — GUGUR TERUKUR.** Sketsa ukuran-nol (jitter kontinu
$\Rightarrow$ peluang argmin-4 identik per-pasangan nol) **gagal pada penjumlahannya**:

| $N$ | $f_{\rm atom}$ (3 seed) | $t_{\rm frac}$ | banding |
|---|---|---|---|
| 800 | $0{,}0017\pm0{,}0006$ | $0{,}0008$ | random-sphere: $1/N$ (lantai) |
| 1600 | $0{,}0017\pm0{,}0011$ | $0{,}0015$ | kuhn-3D: $3$–$8\%$ (masif) |
| 3200 | $0{,}0070\pm0{,}0019$ | $0{,}0067$ | |

Ambang pra-registrasi ("$t_{\rm frac}$ tidak-turun $\Rightarrow$ gugur") **terpicu**: keduanya
NAIK ($4{,}2\times$ dan $8{,}4\times$).

## 3. Diagnosis mekanisme (terukur)

Koordinat embedding-Laplacian ternormalisasi menyusut dengan $N$: sd per-sumbu $0{,}0177\approx
N^{-1/2}$ pada $N{=}3200$ — sedangkan jitter kelahiran **tetap** $\sigma=0{,}05$ (rasio
$2{,}8\times$). Posisi-lahir makin didominasi derau yang sama, dua kelahiran makin mungkin
melihat argmin-4 identik: wilayah-degenerat **membesar**, bukan menyusut — persis yang membuat
sketsa ukuran-nol gagal. Kembar lahir berjauhan (median jarak-indeks-lahir 858), jadi bukan
artefak kelahiran-beruntun.

![T2: atom tumbuh pada kun; teorema T2a terverifikasi; garpu dinyatakan]({{artifact:5dd9c7b9-9680-4203-b51a-5e298ad58ddb})

## 4. Vonis dan garpu

**Ketiadaan-atom GAGAL pada keluarga-kun-generatif** — bukan oleh motif-simetri eksotis,
melainkan oleh teorema-kembar T2a yang bekerja pada kembar yang diproduksi aturan-kun sendiri
dalam jumlah yang **naik**. Konsekuensi bercabang, dan keduanya dinyatakan:

- **(a) Bila jitter-fisis-tetap adalah bagian definisi teori:** atom-tumbuh adalah FITUR
  keluarga-kun; $\beta=1$ dan H2$'$ terancam pada $N$ besar; drift $R_{\rm deloc}$ (T8) mendapat
  kandidat akar yang sama. Prediksi terukurnya: $f_{\rm atom}$ terus naik — falsifiabel di VPS
  pada $N$ lebih besar.
- **(b) Bila jitter seharusnya menskala dengan embedding** ($\sigma\propto N^{-1/2}$):
  aturan-kun perlu re-spesifikasi — dan itu **keputusan-teori**, bukan matematika; T2 tidak
  memilihkannya.

## 5. Batas-keberlakuan

T2a teorema tanpa syarat (dan alatnya berlaku umum: prediktor-atom dari cacah-kembar).
T2b gugur untuk kun-generatif rekonstruksi ini; keluarga produksi sprinkling/kisi butuh audit
terpisah (analog caveat-T4). T2c (ketiadaan-atom penuh / karakterisasi motif via
teori-representasi) tetap TERBUKA-KERAS. Nondeterminisme kecil mesin (vektor-awal `eigsh`)
tercatat: dua run seed-0 memberi 21 vs 15 kelas-kembar; tren-naik konsisten pada 3 seed.
