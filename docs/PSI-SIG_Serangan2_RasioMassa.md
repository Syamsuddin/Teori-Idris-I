# Serangan-2 — U-Asal-Celah-Spektral: mekanisme-tunneling tidak meramalkan spektrum

*Pra-registrasi dibekukan `handoff/prereg_serangan2_rasio_massa.json`
(sha256 `2df278e5…`, 2026-07-30T12:52:30Z) **sebelum** rasio dihitung.*

## Pertanyaan

§4.36c menetapkan massa = celah-spektral ($E{=}\hbar\mu$ eksak), tetapi **nilai** $\mu$ masih
input. Dapatkah mekanisme-tunneling $\Delta E\propto e^{-\kappa R}$ diubah dari *penjelas-orde*
menjadi *peramal-rasio* — meramalkan $m_\mu/m_e$ dan $m_\tau/m_\mu$ dari satu $\kappa$
terderivasi-struktur?

## Dua pencabutan pada rancangan-dosir itu sendiri

Sebelum data dibaca, uji-daya membatalkan dua premis dosir:

**(1) Kriteria LULUS $\pm10\%$ ill-posed.** $\kappa$ masuk **eksponen** dikali $\Delta R$, jadi
ketidakpastiannya sendiri melebar secara multiplikatif. Dengan $\sigma_\kappa{=}0{,}230$
(finite-size; hanya satu kisi $L{=}14$ tersedia), ketidakpastian prediksi adalah
$e^{\Delta R\,\sigma_\kappa}$: **$+53\%$** untuk $m_\mu/m_e$ ($\Delta R{=}1{,}835$) dan $+25\%$
untuk $m_\tau/m_\mu$. Jendela $\pm10\%$ karena itu **$5{,}3\times$ lebih sempit dari alatnya** —
tak ada hasil yang bisa mendarat di sana. Menyatakan LULUS pada jendela yang lebih sempit dari
ketidakpastian-alat adalah persis kesalahan §4.41f.

**(2) Klaim "over-determinasi" dosir salah.** Dosir menulis: dua rasio dari satu $\kappa$ =
over-determinasi. Tetapi setiap rasio datang dengan **integer-$\Delta R$-nya sendiri**, jadi 2
observabel vs 2 integer bebas = **tepat-ditentukan**. Over-determinasi sejati hanya muncul bila
satu integer harus melayani beberapa observabel — itulah H2 di bawah.

## Yang selamat dari sirkularitas: $\kappa$ memang terderivasi

$\kappa=\mathrm{arccosh}(1-d\,E_{\rm ikat})$ diturunkan di sesi-lampau dari dispersi-$L_{\rm sym}$
dan **tidak pernah** dicocokkan ke massa lepton. Saya reproduksi derivasinya, bukan mempercayai
angkanya: $d{=}1$ memberi selisih $0{,}0004$ terhadap nilai-terukur (kecocokan-eksak), $d{=}4$
memberi $\kappa_{4D}{=}2{,}9059$ analitik vs $3{,}1360$ terukur — selisih $0{,}230$ itulah
$\sigma_\kappa$ yang dipakai di atas.

## H1 — tiga generasi berspasi-sama: GAGAL

Prediksi bebas-$\kappa$ (karena itu berdaya-penuh): bila tiga generasi adalah jenis-cacat sama pada
$R$ berspasi-sama, maka $(m_2/m_1)=(m_3/m_2)$, yaitu rasio-dari-rasio $=1$.

| famili | $m_2/m_1$ | $m_3/m_2$ | rasio-dari-rasio | vonis |
|---|---:|---:|---:|---|
| lepton | 206,77 | 16,82 | **12,30** | GAGAL |
| up-kuark | 587,96 | 135,98 | **4,32** | GAGAL |
| down-kuark | 20,00 | 44,75 | **0,45** | GAGAL |

Kriteria-GAGAL pra-registrasi ($>2\times$ dari 1) terpicu di **ketiga** famili. Perhatikan
down-kuark menyimpang ke arah **berlawanan** — celah-generasi tak hanya tak-sama, ia tak
punya urutan-tetap.

## H2 — celah-generasi universal lintas-famili: GAGAL

Ini satu-satunya versi **over-determined sejati**: satu celah-$R$ gen$\to$gen melayani tiga
famili sekaligus.

| celah | lepton | up-kuark | down-kuark | sebaran |
|---|---:|---:|---:|---:|
| gen1$\to$2 | 206,77 | 587,96 | 20,00 | **29,4$\times$** |
| gen2$\to$3 | 16,82 | 135,98 | 44,75 | **8,1$\times$** |

Kriteria-GAGAL ($>2\times$) terpicu pada keduanya. Uji ini **buta** saat pembekuan (rasio-kuark
belum dihitung), jadi ia yang paling mengikat.

## H3 — integer-$\Delta R$: tak-ditolak, tetapi itu bukan konfirmasi

Diuji di **ruang-$\Delta R$** (tempat $\kappa$ masuk linear, bukan eksponensial):
$\Delta R_{\rm perlu}=1{,}835\pm0{,}145$ (integer-terdekat 2, $z{=}{+}1{,}14$) dan
$0{,}971\pm0{,}077$ (integer 1, $z{=}{+}0{,}37$); $\chi^2{=}1{,}43$ pada 2 dof, $p{=}0{,}49$.
**Tak-ditolak** — tetapi 2 integer bebas menyerap 2 observabel, jadi ketiadaan-penolakan tidak
membawa informasi. Dan bila $\kappa$-turunan dipakai apa-adanya: prediksi $334{,}2$ vs terukur
$206{,}8$ (**$+62\%$**), $18{,}3$ vs $16{,}8$ ($+9\%$).

## Petunjuk yang saya bunuh sendiri

$\kappa$ yang dibutuhkan kedua rasio hanya berbeda $5{,}9\%$ ($2{,}666$ dan $2{,}822$) — tampak
seperti struktur. Uji-nol menunjukkan itu artefak: di bawah $H_0$ (rasio-massa acak log-uniform
$10$–$1000$, integer-terdekat, $2\cdot10^5$ sampel), $P(\text{sebaran}\le5{,}9\%)=0{,}18$.
Pembulatan-ke-integer **memaksa** $\ln r/n$ ke rentang sempit sekitar $\kappa$; kesepakatan itu
konsekuensi aritmetik, bukan bukti. Dilaporkan agar tidak dipungut sebagai temuan di sesi mendatang.


![Serangan-2: H1 spasi-sama gagal di ketiga famili; H2 celah-universal sebaran 29x dan 8x; jendela-LULUS dosir 5,3x lebih sempit dari ketidakpastian-alat]({{artifact:4fbb3c31-7487-40aa-b2a9-72160bc8f7a1}})

## Vonis

**GAGAL** menurut pra-registrasi: mekanisme-tunneling menjelaskan **hierarki** (mengapa massa
terentang $10^{23}$) tetapi **bukan spektrum** (mengapa rasionya bernilai justru itu). Front
rasio-massa **ditutup** dalam bentuk ini. Ini konsisten dengan `U-Taksonomi-Cacat` yang sudah
melaporkan single-cacat maksimum $9{,}8\times$ vs $207$ terukur — Serangan-2 menutup cabang
tunneling-pasangannya juga.

**Yang tetap berdiri:** $E{=}\hbar\mu$ (§4.36c) sebagai identitas; $\kappa=\mathrm{arccosh}(1-dE)$
sebagai derivasi; kuantisasi-aksi $E_n{+}V_0{=}Cn^2$; taksonomi-$q$ diskret parameter-free. Yang
gugur adalah harapan bahwa ketiganya cukup untuk meramalkan rasio-massa tanpa pemetaan
jenis-partikel$\to(q,n,R)$.

## Syarat agar front ini terbuka lagi

H3 baru menjadi uji-tegas bila $\sigma_\kappa<0{,}065$ ($2{,}2\%$): saat itu selisih
$\Delta R_{\rm perlu}$ terhadap integer ($0{,}165$) menjadi $>4\sigma$ dan hipotesis-integer bisa
**dijatuhkan**, bukan sekadar tak-ditolak. Target komputasi konkret: ukur $\kappa_{4D}$ pada
$L{=}16/18/20$ dan ekstrapolasi finite-size. Itu pekerjaan yang jelas — tetapi ia hanya
memperkuat H3, dan H1/H2 sudah gagal secara bebas-$\kappa$, jadi ia **tidak** memulihkan front ini.

## Batas-jujur

- **Bukan uji-buta seluruhnya.** Rasio-massa lepton adalah konstanta buku-teks yang saya tahu
  sebelumnya, dan $\kappa$ saya baca sebelum membekukan kriteria. Yang buta hanya rasio-kuark (H2).
- $\sigma_\kappa$ berasal dari selisih analitik-vs-terukur pada satu kisi ($L{=}14$); ia
  ketidakpastian-finite-size, bukan galat-statistik antar-seed.
- Massa-kuark bergantung skema/skala ($\overline{\rm MS}$ 2 GeV untuk $u,d,s$); sebaran H2
  $29\times$ jauh melampaui ambiguitas-skema, jadi vonis tak bergantung pilihan itu.
