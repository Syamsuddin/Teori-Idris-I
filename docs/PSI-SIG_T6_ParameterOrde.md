# T6 — Parameter-orde fase yang berteorema: $d_H$ menggantikan $\deg_{\max}$

*Protokol `analitik-matematis`: pernyataan + titik-gagal + PREDIKSI-BUTA dibekukan sebelum
pengukuran (`handoff/prereg_T6_parameter_orde.json`, sha256 `28bfb52b`, 2026-07-30T16:03:59Z).*

## 1. Masalah

Serangan-1 (§4.31c) membuktikan $\deg_{\max}$ bukan penanda-fase — ia menandai jam-MC. Vonis itu
meninggalkan lubang: **tidak ada kriteria-fase berprinsip** untuk membedakan cabang-crumpled dari
cabang-reguler, sehingga C1 (pilar #1) tergantung pada besaran yang gugur. Kandidat $d_H$
disebut di sana, tetapi tanpa teorema: kapan ia MEMISAHKAN fase secara paksa, dan kapan ia bisa
gagal? T6 menjawab keduanya.

## 2. Definisi operasional (invarian-relabel via Lema-KV(b))

$B_v(r) = |\{u : \mathrm{dist}(u,v)\le r\}|$; estimator $d_H$ = lereng $\log B$ terhadap
$\log r$ pada jendela $[2, r_{1/2}]$ dengan $r_{1/2}$ = radius separuh-populasi, dirata atas
sumber seragam.

## 3. Dua teorema

**Teorema T6a (hub ekstensif memaksa divergensi).** *Bila terdapat $v$ dengan
$\deg(v)\ge cN$ ($c>0$ tetap), maka untuk setiap $u\in N(v)$: $B_u(2)\ge cN$, sehingga*
$$d_H(u) \ge \frac{\log(cN)}{\log 2} \to \infty.$$
*Bukti.* Semua tetangga $v$ berjarak $\le2$ dari $u$ lewat $v$. Fase-crumpled klasik (hub
ekstensif) memaksa $d_H$ divergen $\sim\log N$ — tanpa asumsi lain. $\blacksquare$

**Teorema T6b (pertumbuhan polinomial mengurung).** *Bila $B_v(r)\le Cr^d$ untuk semua $v,r$,
maka: (i) $d_H \le d$; (ii) $\mathrm{diam}(G) \ge (N/2C)^{1/d}$.*
*Bukti.* (i) langsung dari definisi lereng. (ii) bola radius-$\mathrm{diam}$ memuat seluruh $N$
simpul: $N \le C\cdot\mathrm{diam}^d$. Fase-manifold-$d$ memaksa $d_H$ terbatas DAN diameter
tumbuh-pangkat. $\blacksquare$

**Proposisi T6c (zona-abu, dinyatakan eksplisit).** Di antara kedua rezim — hub sub-ekstensif
tetapi super-logaritmik, kasus keluarga-kun dengan $\deg_{\max}\sim N^{0{,}6}$ — $d_H$ TIDAK
dijamin memisahkan; ia bisa berdrift dan bias. Parameter-orde ini **sah bersyarat-rezim**, dan
syaratnya terukur ($\deg_{\max}/N$).

## 4. Uji-jatuh mesin (semua lulus)

| graf | teorema | prediksi | terukur |
|---|---|---|---|
| bintang $N{=}1000/4000$ | T6a | tumbuh $\sim\log N$ | $4{,}98\to5{,}98$ ($+1{,}0$ per $4\times$) |
| torus-4D $L{=}6/8/10$ | T6b | $\to4$ dari bawah | $2{,}71\to2{,}98\to3{,}14$ monoton |
| siklus $N{=}1000/4000$ | T6b | $\to1$ | $0{,}98\to0{,}99$ |
| kun $N{=}1000$–$4000$ | T6c zona-abu | drift + bias | $2{,}86\to3{,}85$, sebaran $\pm0{,}35\to\pm0{,}75$ |

Catatan-jujur: pada bintang, jendela fit degenerat ($r_{1/2}=2$) sehingga estimator memakai
titik-tunggal $\log_2 B(2)$ — nilai absolutnya tak-bermakna; yang menguji teorema adalah
**pertumbuhannya** ($+1{,}0$ per $4\times N$, persis $\log$). Perilaku kun mengkonfirmasi T6c
dan konsisten caveat-T4 (bacaan-jam).

![T6: dua rezim teorema dan peta prediksi-buta]({{artifact:bd8dff30-3338-4f5e-a90c-c08df2f7ee03})

## 5. Prediksi-buta P1 — terkunci sebelum pengukuran

Dari data Serangan-1: kedua cabang $L{=}20$ punya $\deg_{\max}/N \sim 10^{-5}$ — **jauh dari
ekstensif**. Maka mekanisme-T6a TIDAK aktif pada keduanya, dan:

1. Bila $d_H$ memisahkan kedua cabang (pada $\tau$-tercocok, multi-sumber), pemisahan itu wajib
   datang dari struktur skala-menengah (T6b) — bukan dari hub.
2. Bila $d_H$ TIDAK memisahkan: hipotesis dua-cekungan GUGUR total, C1 kehilangan
   kandidat-penyelamat terakhirnya, dan §4.31c menjadi vonis-final.

Kedua arah adalah informasi; prediksi ini terkunci di pra-registrasi (sha256 `28bfb52b`) dan
pengukurannya adalah tugas-VPS terpisah (konfigurasi dua-cabang ada di sana; $\tau$-tercocok
wajib).

## 6. Konsekuensi untuk program

1. **Bagian-analitik U-Kriteria-Fase-Crumpled TERTUTUP**: kriteria berprinsip kini ada
   ($d_H$ + syarat-rezim terukur), menggantikan $\deg_{\max}$ yang gugur.
2. **Pilar #1 belum bergeser** — vonis §4.31c tetap; yang berubah: sekarang ada alat-sah untuk
   uji-berikutnya, dengan prediksi-buta yang mengikat kedua arah hasilnya.
3. **Zona-abu adalah temuan**: keluarga-kun-generatif tak bisa diadili dengan $d_H$ begitu saja
   — konsisten dan saling-menguatkan dengan caveat-T4.

## 7. Batas-keberlakuan

T6a/T6b teorema tanpa syarat; keduanya tentang ESTIMATOR yang didefinisikan §2 (jendela
$[2,r_{1/2}]$) — estimator-jendela-lain butuh adaptasi. T6c bukan teorema melainkan
kerangka-klasifikasi. Pengukuran dua-cabang CDT belum dilakukan; P1 mengikat sesi yang akan
menjalankannya. Semua uji-jatuh pada satu seed ($d_H$ deterministik per-graf kecuali pilihan
sumber; sebaran yang dilaporkan adalah antar-sumber).
