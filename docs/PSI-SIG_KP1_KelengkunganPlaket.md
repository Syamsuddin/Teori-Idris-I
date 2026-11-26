# KP1 — Satu temuan struktural, satu prediksi saya yang gugur, dan DUA pencabutan: premis uji ini sendiri keliru membaca §8 makalah

> **KOREGENDUM (ditambahkan setelah audit, 27 Okt 2026).** Pra-registrasi KP1 dibangun di atas
> **premis yang salah**: ia menyatakan "§8 memperlakukan $\langle N\rangle_p$ sebagai kelengkungan
> dan mengusulkan Aksi Idrisy $=$ jumlah atasnya". Itu **tidak benar** — saya tidak membaca §8
> sebelum membekukan pra-registrasi. Definisi 4 makalah sudah mendefinisikan kelengkungan sebagai
> $I_\mu\equiv D_\mu J=\partial_\mu J+[\Gamma_\mu,J]$, eksplisit "1-bentuk bernilai-$\mathfrak m$",
> dan Definisi 5 sudah berupa norma-kuadratnya,
> $S_I=\int d^dx\sqrt{-h}[(f^2/4)\mathrm{Tr}((D_\mu J)^\top D^\mu J)-V(J)]+\ldots$, sebuah
> sigma-model pada domain Siegel berlabel Level-3. Konsekuensinya dicatat di §2, §5, dan §6:
> **klaim "cacat teknis" pada Teorema 2 DICABUT**, dan **rekomendasi tata-nama §8 DICABUT**
> (makalah sudah melakukannya). Pra-registrasi TIDAK diedit — ia dibekukan dengan premis-keliru
> tercatat, bukan dihapus. Yang bertahan dari KP1 tercantum di §0.

*Protokol `analitik-matematis`. Pra-registrasi `handoff/prereg_KP1.json` (sha256 `21b01386`,
2026-10-27T14:20:18Z) dengan prediksi H-KP1b/H-KP1c dibekukan sebelum data; bukti KP1-a
(`handoff/KP1_bukti.md`) ditulis sebelum mesin menyentuh graf apa pun. Data: `KP1_hasil.json`.*

![KP1: kelengkungan-nol lokal tidak memaksa nol global; mekanisme Pythagoras]({{artifact:art_9963784f-9050-4cbb-aa30-117fe0a87804}})

## 0. Vonis ringkas

| sub-klaim | status | isi |
|---|---|---|
| **KP1-a** positif-definit | ✅ **TEOREMA**, tetapi **bukan temuan baru** | mengulang sketsa-bukti makalah sendiri; **tak ada celah** — titik-gagal beku TIDAK terpenuhi |
| **KP1-b** non-Stokes | ✅ **TERPICU** 12/12 | kelengkungan-nol tiap plaket, batas-luar **tidak** nol |
| **KP1-c** orde-aditivitas | ❌ **PREDIKSI SAYA GUGUR** | lereng $0{,}11$, bukan $2\pm0{,}5$ — tak ada rezim aditif sama sekali |
| **KP1-d** objek-pengganti | ✅ **BERHASIL**, tetapi **konfirmasi, bukan perbaikan** | $F_p$ linear aditif (lereng $1{,}03$) $=$ versi-kisi Definisi 4 makalah; mekanisme terdiagnosis |

**Yang bertahan:** KP1-b (non-Stokes, 12/12) dan KP1-c/d (prediksi-orde saya gugur; mekanisme
Pythagoras terdiagnosis dengan Spearman $\rho=1{,}000$). **Yang gugur:** klaim cacat Teorema 2,
dan seluruh premis bahwa makalah salah menamai kelengkungan. Nilai bersih KP1 bergeser dari
*kritik atas makalah* menjadi **verifikasi-kisi mandiri atas pilihan §8 makalah, plus satu
prediksi saya yang gugur**.

## 1. Kontrol wajib dijalankan lebih dulu

Mengikuti pelajaran B1a/KOV ("hasil terlalu bersih = interogasi, bukan rayakan"), harness
diverifikasi **hidup** dan **bebas positif-palsu** sebelum uji-inti:

| kontrol | hasil |
|---|---|
| K1 — jalur-kode yang sama mereproduksi $\sinh^2(2r)\cos^2\phi$ | dev maks $7{,}1\times10^{-15}$ |
| K2 — semua transport uniter $\Rightarrow$ $\langle N\rangle$ nol | maks $6{,}8\times10^{-32}$ |
| K4 — $J_v$ **seragam** pada uji-inti | temuan tak dapat diatributkan ke variasi-$J$ |

K2 penting: ia menutup kemungkinan bug memberi $\langle N\rangle$ palsu tak-nol, yang akan
memalsukan seluruh KP1-b.

## 2. KP1-a — teorema, dan sebuah celah yang harus ditambal makalah

**Teorema.** Untuk $J$ pada orbit-$Sp$ dari $\Omega$, tulis $J=SJ_0S^{-1}$; maka
$g=-\Omega J=S^{-\top}S^{-1}\succ0$, dan dengan $M:=S_w^{-1}CS_v$,
$$\lVert C\rVert_I^2=\mathrm{Tr}(g_v^{-1}C^\top g_wC)=\mathrm{Tr}(MM^\top)=\lVert M\rVert_F^2\geq0,$$
nol **hanya** bila $C=0$. Korolari: $\langle N\rangle_W=0\iff[J_v,W]=0\iff W\in U(n)$, eksak.

Identitas itu sekaligus memperlihatkan **Norma Idrisy secara harfiah adalah norma Frobenius
setelah frame diratakan** — menguatkan penilaian sebelumnya bahwa isi Teorema 2 makalah memang
perubahan-frame.

**Tidak ada celah — klaim saya DICABUT.** Saya semula melaporkan titik-gagal pra-registrasi
sebagai terpicu, dengan contoh-tandingan $J$ anti-tame (satu moda dibalik) yang tetap simplektik
dengan $J^2{=}-\mathbb{1}$ tetapi memberi $g$ bernilai-eigen $(-1,-1,+1,+1)$, dan $C\neq0$ (norma
Frobenius $1{,}000$) dengan $\lVert C\rVert_I^2=2{,}2\times10^{-17}\approx0$ — dibangun sebagai
$C=uv^\top$ dengan $u$ vektor-nol dari $g$, memakai $Q(uv^\top)=(u^\top gu)(v^\top g^{-1}v)$.
Perhitungan itu **benar**, tetapi kesimpulannya **tidak**: $J$ anti-tame adalah $J$ yang
**TIDAK kompatibel**, sedangkan Teorema 2 makalah berbunyi *"Untuk sembarang $J_v$, $J_w$
**kompatibel dengan** $\Omega$..."* dan sketsa-buktinya sudah memarameterkan
$g_v=S_v^{-\top}S_v^{-1}$ pada orbit-$Sp$ — yaitu positif-definit. Hipotesis itu **sudah
dinyatakan verbatim**. Lebih jauh, titik-gagal yang saya bekukan sendiri berbunyi *"bila ada $J$
**kompatibel**-$\Omega$ dengan $g$ TIDAK positif-definit"* — dan itu **tidak saya temukan**.
Menyebutnya terpicu adalah kekeliruan saya.

Yang tersisa paling-paling sebuah saran kejelasan, bukan cacat: makalah boleh mengeja bahwa
"kompatibel" berarti $g\succ0$ (bukan sekadar $J^2{=}-\mathbb{1}$ dan simplektik), agar pembaca
tak menyimpulkan positif-definit mengikuti dari dua syarat terakhir saja. Perhitungan anti-tame di
atas berguna sebagai **ilustrasi mengapa syarat itu perlu**, bukan sebagai temuan terhadap makalah.

## 3. KP1-b — temuan struktural: kelengkungan-nol lokal tidak memaksa nol global

Konstruksi: kompleks sel $2\times3$, dua plaket berbagi satu sisi, $J_v$ seragam, transport
penutup dipilih agar holonomi tiap plaket **tepat** di $U(n)$.

| besaran | $n=1$ | $n=2$ |
|---|---|---|
| $\langle N\rangle_{P_1}$ maks | $1{,}5\times10^{-30}$ | $9{,}3\times10^{-31}$ |
| $\langle N\rangle_{P_2}$ maks | $8{,}4\times10^{-32}$ | $5{,}9\times10^{-31}$ |
| $\langle N\rangle_{\partial L}$ | $0{,}033$–$2{,}27$ | $0{,}248$–$3{,}25$ |

**H-KP1b-NONSTOKES terpicu pada 12/12 konstruksi**, ambang pra-registrasi ($<10^{-12}$ untuk
plaket, $>10^{-6}$ untuk batas) terlewati telak dan tidak digeser. Median batas-luar $1{,}29$.

Mekanismenya persis yang bukti ramalkan: $\langle N\rangle{=}0$ berarti $W\in U(n)$, sebuah
**subgrup** — bukan $W=\mathbb{1}$. Hasil-kali elemen $U(n)$ tetap di $U(n)$, tetapi
$gWg^{-1}$ dengan $g\notin U(n)$ umumnya keluar; pada $n{=}1$, $S(r)R(\theta)S(-r)$ bukan rotasi.

**Status kebaruan, dinyatakan sesuai larangan pra-registrasi.** Fakta grup-teoretiknya **baku**
(konjugat subgrup meninggalkan subgrup). Yang baru di sini adalah **penerapannya**: dalam kerangka
ini pernyataan itu berbunyi *tidak ada produksi partikel pada setiap plaket, namun ada produksi
partikel pada loop yang melingkupinya*. Itu pernyataan fisis yang tidak sepele dan bukan hanya
pembukuan — ia berarti "vakum lestari secara lokal" tidak menjumlah menjadi "vakum lestari secara
global" ketika transport penghubung tak-uniter.

## 4. KP1-c — prediksi saya gugur, dan gugurnya informatif

Prediksi beku saya: galat-relatif aditivitas $\sim O(r^2)$, lereng log-log $2\pm0{,}5$, dengan
alasan $[\mathfrak{m},\mathfrak{m}]\subseteq\mathfrak{u}$ mendorong koreksi-komutator ke sektor
tak-berpartikel.

Terukur pada kisi $2\times2$:

| $r$ | $0{,}02$ | $0{,}05$ | $0{,}10$ | $0{,}20$ | $0{,}40$ |
|---|---|---|---|---|---|
| galat relatif | $0{,}310$ | $0{,}301$ | $0{,}302$ | $0{,}323$ | $0{,}452$ |

**Lereng $0{,}11$ — GAGAL.** Galat tidak menyusut sama sekali: $\sim30\%$ bahkan di $r{=}0{,}02$.
Ini **titik-gagal pra-registrasi yang saya tulis sendiri** ("lereng $\sim0$ ⟹ tak ada rezim aditif,
lebih buruk bagi Aksi Idrisy daripada prediksi saya"). Ambang tidak digeser; mekanisme yang saya
tuduhkan — komutator non-abelian — **salah**.

## 5. KP1-d — mekanisme sebenarnya, dan pencabutan kritik saya

Objek-pengganti $F_p=P_{\mathfrak m}(\log W_p)$ (**linear** dalam kelengkungan) diuji pada kisi yang sama:

| $r$ | $0{,}02$ | $0{,}05$ | $0{,}10$ | $0{,}20$ | $0{,}40$ |
|---|---|---|---|---|---|
| galat $F$ (linear) | $0{,}048$ | $0{,}122$ | $0{,}255$ | $0{,}554$ | $1{,}020$ |
| galat $\langle N\rangle$ (kuadratik) | $0{,}310$ | $0{,}301$ | $0{,}302$ | $0{,}323$ | $0{,}452$ |

$F$ **aditif** dengan lereng $1{,}03$ (menyusut ke nol); $\langle N\rangle$ datar.

**Diagnosis.** Model kuadratik murni — bandingkan $\sum_p\lVert F_p\rVert^2$ terhadap
$\lVert\sum_pF_p\rVert^2$, tanpa satu pun komutator — mereproduksi ketidak-aditifan $\langle N\rangle$
dengan **Spearman $\rho=1{,}000$** ($p<10^{-4}$; Pearson $0{,}960$ penuh, $0{,}996$ tanpa pencilan,
jadi tegar). Rasio galat-terukur terhadap galat-model bermedian $0{,}919$.

Jadi sumbernya adalah **Pythagoras, bukan non-abelianitas**: $\langle N\rangle$ adalah norma
**kuadrat**, dan besaran kuadrat tidak pernah aditif atas plaket — $\lVert\sum F\rVert^2\neq\sum\lVert F\rVert^2$
karena suku-silang. Itu berlaku bahkan untuk teori abelian sempurna.

**DUA PENCABUTAN.** *(i)* Dosir penilaian (art `8bd76765`) menyatakan Aksi Idrisy berisiko
tak-terdefinisi — **dicabut**. *(ii)* Dasar pencabutan itu sendiri harus dikoreksi: bukan karena
diagnosis halus, melainkan karena **premisnya salah sejak awal**. Makalah §8 Definisi 4 sudah
mendefinisikan kelengkungan sebagai $I_\mu\equiv D_\mu J$, eksplisit "1-bentuk
bernilai-$\mathfrak m$", dan Definisi 5 sudah berupa norma-kuadratnya sebagai sigma-model pada
domain Siegel. Makalah **tidak pernah** mengusulkan $\sum_p\langle N\rangle_p$ sebagai aksi.

Maka KP1-d berubah status: ia **bukan perbaikan konstruktif atas makalah**, melainkan
**konfirmasi-kisi mandiri atas pilihan makalah**. $F_p=P_{\mathfrak m}(\log W_p)$ adalah justru
versi-kisi dari $D_\mu J$ pada Definisi 4, dan data di atas menunjukkan diskretisasi itulah yang
aditif — sementara $\langle N\rangle_p$ tidak. Dengan kata lain: **§8 memilih objek yang benar,
dan KP1-d memperlihatkan secara terukur mengapa penggantinya tidak boleh dipakai.** Itu tetap hasil
yang berguna, tetapi arah manfaatnya terbalik dari yang saya tulis semula.

Kritik yang bertahan tinggal satu dan sempit: jangan mengharapkan Stokes/Bianchi dalam suku
$\langle N\rangle$, dan jangan menyimpulkan holonomi batas dari jumlah-plaket $\langle N\rangle$ —
sebuah peringatan terhadap pembaca, bukan terhadap makalah.

## 6. Rekomendasi untuk makalah

1. **[DICABUT]** ~~Jadikan kompatibilitas hipotesis eksplisit pada Teorema 2~~ — makalah sudah
   menyatakannya verbatim (§2). Tersisa sebagai saran kejelasan opsional: ejakan $g\succ0$.
2. **[DICABUT]** ~~Perbaiki tata-nama §8~~ — Definisi 4 dan 5 sudah tepat sebagaimana
   direkomendasikan; tak ada yang perlu diubah (§5).
3. **Tambahkan pernyataan non-Stokes sebagai lema** (§3) — satu-satunya rekomendasi yang bertahan: nol-lokal tidak memaksa nol-global, dengan
   mekanisme konjugator tak-uniter. Ini melengkapi Interferensi Idrisy ke pernyataan global.
4. **Kandidat prediksi berisiko tetap terbuka.** KP1-b bukan prediksi berisiko (fakta grupnya baku).
   Arah yang masih mungkin: pola $\langle N\rangle$ pada **banyak plaket dengan topologi berbeda tapi
   $\sum_p\lVert F_p\rVert^2$ sama** — apakah holonomi batas dapat dibedakan? Bila ya, ada observabel
   yang membedakan topologi pada rapat-aksi tetap.

## 7. Batas-keberlakuan

Mengikat konstruksi yang diuji: uji-inti KP1-b pada kompleks dua-plaket $2\times3$ dengan
$n\in\{1,2\}$ (12 konstruksi); **KP1-c dan KP1-d dijalankan pada kisi $2\times2$ hanya untuk
$n{=}1$** — penskalaan aditivitas dan keaditifan $F_p$ pada $n\geq2$ TIDAK diuji, 6 benih per titik-$r$ (8 untuk diagnosis), transport $\exp(rX)$ dengan $X$
acak di $sp(2n,\mathbb{R})$. $J_v$ seragam — kasus $J_v$ bervariasi **tidak** diuji dan dapat
berperilaku lain. Titik-basis plaket tidak di-transport ke titik-basis bersama; pada $r$ kecil
selisihnya berorde lebih tinggi, tetapi pada $r$ besar ia ikut menyumbang galat $F$ (konsisten
dengan lereng $1{,}03$ yang naik, bukan datar). Kisi lebih besar dari $2\times2$ tidak dijalankan.
Klaim bahwa $\sum_p\langle N\rangle_p$ berjenis Yang–Mills bersifat **struktural** (bentuk
fungsional), bukan klaim bahwa limit-kontinumnya adalah Yang–Mills — itu tak diuji.
