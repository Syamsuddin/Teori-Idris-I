# T8 — Teorema-A dari prinsip: eksponen $-1/2$ terderivasi untuk keluarga derajat-terbatas, dan bergeser pada keluarga-kun

*Protokol `analitik-matematis`: pernyataan + titik-gagal dibekukan sebelum pengukuran
(`handoff/prereg_T8_pandeymehta.json`, sha256 `559c7c4d`, 2026-07-30T15:46:49Z).
Strategi sengaja MENGHINDARI pengukuran $\varepsilon_c$ — Serangan-3 membuktikan observabel itu
tak-berdaya (derau antar-seed $43\%$ vs lever $60\%$).*

## 1. Pernyataan

**Teorema T8a (identitas Frobenius).** *Untuk $K_{\rm raw}$ antisimetrik berbobot $\pm1$ pada tiap
tepi (orientasi urutan-lahir):*
$$\|K_{\rm raw}\|_F^2 = 2|E|.$$
*Digabung Teorema T1a ($|E| = kN - c$, $c = kn_0-\binom{n_0}{2}$):
$\|K_{\rm raw}\|_F^2/N \to 2k$.*

*Bukti.* Tiap tepi menyumbang tepat dua entri berkuadrat $1$. $\blacksquare$
*Uji-jatuh:* galat-relatif $0$ pada 12/12 kasus (tiga keluarga, empat $N$).

**Teorema T8b (kurung norma-operator).**
$$\sqrt{\deg_{\max}} \le \|K_{\rm raw}\|_{\rm op} \le \deg_{\max}.$$
*Bukti.* Batas-atas dari uji-Schur $\|M\|_{\rm op}\le\sqrt{\|M\|_1\|M\|_\infty}$, dan kedua norma
itu sama dengan $\deg_{\max}$ karena satu baris memuat $\deg(i)$ entri $\pm1$. Batas-bawah dari
submatriks-bintang pada hub: baris $1\times d$ berentri $\pm1$ memiliki nilai-singular $\sqrt{d}$,
dan norma submatriks (diperluas nol) tak melebihi norma matriks penuh. $\blacksquare$
*Uji-jatuh:* norma terukur berada di dalam kurung pada 12/12 kasus.

**Lema T8c (rumus crossover; bersyarat H2).** *Parameter transisi Pandey–Mehta
$\Lambda(\varepsilon) = \varepsilon^2\langle|K_{mn}|^2\rangle_{\rm bulk}/\Delta_{\rm bulk}^2$
memberi crossover pada $\Lambda\sim1$, yakni*
$$\varepsilon_c = \Delta_{\rm bulk}\big/\sqrt{\langle|K_{mn}|^2\rangle_{\rm bulk}}.$$
*Di bawah H2 (delokalisasi: $\langle|K_{mn}|^2\rangle_{\rm bulk} = \|K\|_F^2/N^2$) dan T8a:*
$$\varepsilon_c = \Delta_{\rm bulk}\sqrt{N/(2k)}\quad (K \text{ tak-ternormalisasi}),$$
*dan untuk $K$ dinormalkan-spektral (konvensi Serangan-3) kalikan dengan $\|K_{\rm raw}\|_{\rm op}$.*

**Korolari T8d (eksponen).** *Dengan $\Delta_{\rm bulk}\sim N^{-\beta}$ dan
$\|K_{\rm raw}\|_{\rm op}\sim N^{\theta}$:*
$$\varepsilon_c^{\rm norm} \sim N^{1/2-\beta+\theta}.$$
*T8b memberi kurung $\theta_d/2 \le \theta \le \theta_d$ dengan $\theta_d = \mathrm{d}\ln\deg_{\max}/\mathrm{d}\ln N$;
maka $\deg_{\max}$ tak-terbatas MEMAKSA $\theta>0$ dan menggeser eksponen.*

## 2. Uji-jatuh H2: bentuk literal GUGUR, bentuk lemah selamat sebagian

Pra-registrasi menetapkan ambang: $R_{\rm deloc} = \langle|K_{mn}|^2\rangle_{\rm bulk}N^2/\|K\|_F^2$
menyimpang dari $1$ melebihi faktor $2$ → H2 gugur. **Terpicu:**

| keluarga | $R_{\rm deloc}$ (mean) | CV | lereng $\ln R$ vs $\ln N$ | H2 literal | H2$'$ ($R$ tak-bergantung $N$) |
|---|---|---|---|---|---|
| `random_sphere` | $0{,}453$ | $2{,}3\%$ | $+0{,}011$ | GUGUR (faktor $2{,}21$) | **lolos** |
| `degree_bounded` | $0{,}467$ | $1{,}6\%$ | $+0{,}020$ | GUGUR (faktor $2{,}14$) | **lolos** |
| kun | $0{,}470$ | $13{,}7\%$ | $-0{,}266$ | GUGUR (faktor $2{,}13$) | **GUGUR** |

**Diagnosis, dinyatakan jujur sebagai pelemahan post-hoc.** Simpangan $R\approx0{,}46$ konstan
lintas $N$ pada dua keluarga: itu **konstanta $O(1)$**, bukan kegagalan-penskalaan — konsekuensi
dari membandingkan blok-bulk basis-eigen terhadap rata-rata seluruh matriks. Untuk **eksponen**,
yang dibutuhkan hanyalah H2$'$ ($R$ tak-bergantung $N$), dan itu lolos kuat pada dua keluarga.
Namun keputusan bahwa H2$'$ cukup dibuat **setelah** data dilihat; ambang literal yang
dipra-registrasi tetap dilaporkan terpicu, dan konstanta prefaktor karena itu **tak-terderivasi**
oleh T8 (hanya eksponennya).

## 3. Vonis eksponen

$\beta$ dan $\theta$ terukur (mesin asli; $\beta$ dari kuartil-tengah spektrum):

| keluarga | $\beta$ | $\theta$ | $\theta_d$ | $p = 1/2-\beta+\theta$ |
|---|---|---|---|---|
| `degree_bounded` | $1{,}000$ | $+0{,}003$ | $0{,}000$ | $\mathbf{-0{,}497}$ |
| kun | $0{,}934$ | $+0{,}216$ | $0{,}601$ | $-0{,}218$ (kurung-T8b: $[-0{,}134;+0{,}167]$) |

1. **Teorema-A TERDERIVASI untuk keluarga derajat-terbatas.** Eksponen $-0{,}497$ terhadap yang
   dituntut $-0{,}500$: bukan hasil fit, melainkan aritmetik dari dua besaran bersih ($\beta$ dari
   T1-H1, $\theta$ dari T8b). Status: **bersyarat-H2$'$-terverifikasi** — bukan "terbukti", karena
   H2$'$ diverifikasi numerik, tidak dibuktikan.
2. **Eksponen TIDAK universal.** Pada keluarga-kun ($\theta_d = 0{,}601 > 0$), T8b memaksa
   $\theta>0$ dan eksponen bergeser ke $-0{,}218$ — bahkan kurung-teoremanya tak memuat $-1/2$.
   Ini konsekuensi langsung temuan ekor-berat T1: **eksponen $-1/2$ adalah properti kelas
   derajat-terbatas, bukan properti Teorema-A**.
3. **Pengukuran langsung tidak dipakai sebagai bukti.** Serangan-3 memberi $-0{,}662$ dengan derau
   yang membuatnya tak-berdaya; ia hanya dicatat sebagai konteks. Rasio ukur/prediksi $0{,}16$
   (CV $39\%$) mencerminkan konstanta-konvensi $\Lambda\sim1$ yang memang tak-tertentu — konsisten
   dengan butir-2 di atas bahwa prefaktor tak-terderivasi.

![T8: kurung terverifikasi, H2 literal gugur, eksponen terderivasi]({{artifact:ab8e1915-24dc-4e9e-97b5-0a20ecba513b})

## 4. Konsekuensi untuk program

1. **U4 berubah bentuk, ke arah lebih baik.** Rute-tutup Serangan-3 dulu menuntut $\sim30$ seed
   per titik untuk meredam derau $\varepsilon_c$. Kini **tidak perlu**: eksponen mengikuti dari
   $\beta$ dan $\theta$, dua observabel dengan daya-uji tinggi. Yang tersisa untuk U4 adalah
   **membuktikan H2$'$** (delokasi vektor-eigen bulk), bukan mengukur $\varepsilon_c$.
2. **Teorema-A harus dinyatakan dengan domainnya.** Rumusan lama ("crossover pada
   $\varepsilon_c\sim N^{-1/2}$") berlaku untuk kelas derajat-terbatas; untuk keluarga-kun ia
   salah dan harus diganti bentuk $N^{1/2-\beta+\theta}$.
3. **Utang-analitik baru yang tajam:** buktikan H2$'$ — atau pada kun, jelaskan drift
   $R\sim N^{-0{,}27}$ sebagai gejala lokalisasi-hub (kandidat mekanisme: vektor-eigen bulk
   memusat pada hub berderajat-besar, memusatkan bobot $K$).

## 5. Batas-keberlakuan

T8a/T8b teorema tanpa syarat. T8c/T8d bersyarat pada H2$'$ yang **diverifikasi numerik, bukan
dibuktikan**; prefaktor tak-terderivasi. $K_{\rm skew}$ tetap rekonstruksi dari definisi §4.11
(urutan-lahir) — bila konstruksi asli ditemukan, T8a/T8b tetap berlaku (keduanya hanya menuntut
bobot $\pm1$ per tepi), sedangkan nilai $R_{\rm deloc}$ wajib diukur ulang. Vonis dibatasi tiga
keluarga yang diuji; $N\le2000$ karena eigendekomposisi padat.
