# KOV — Aturan-tumbuh KOVARIAN-SEJATI: kovarian tercapai sebagai teorema; manifold butuh JUGA derajat-variabel + non-directedness

*Protokol `analitik-matematis`; KOV-a teorema, KOV-b/c uji-jatuh. Pra-registrasi
`handoff/prereg_KOV.json` (sha256 `52d6413b`, 2026-07-31T13:03:04Z); prediksi H-KOVa/b/c
dibekukan sebelum data.*

## 1. Masalah yang diwarisi

RE1 mengidentifikasi `front=argsort(degc[:i])` (pemilihan-anchor via derajat-kumulatif-berjalan)
sebagai akar non-kovarian syarat-4: tukar-urutan-lahir mengubah topologi $\sim0{,}45$ (kaskade).
DK1 lalu membuktikan tanpa kovarian, baik $d_s$-spasial maupun $d$-kausal mengukur objek-rusak —
menaikkan kovarian menjadi **prasyarat-wajib**. KOV merumuskan aturan-tumbuh kovarian-sejati
dalam arti Rideout–Sorkin (kovarian-umum diskret): hasil tak-bergantung urutan-proses.

## 2. KOV-a — kriteria kovarian: TEOREMA

**Pernyataan.** Aturan-tumbuh kovarian (frac-topo-tukar $\to0$ dengan $N$) bila-dan-hanya-bila
attachment simpul-$r$ bergantung HANYA pada himpunan-data-quenched masa-lalu
$\{x_j: j<r\}$ — bukan pada agregat-berjalan (state yang diperbarui saat memproses tiap kelahiran).

**Bukti arah-$\Leftarrow$ (no-aggregate $\Rightarrow$ kovarian).** Tukar-berdekatan $S_i$ pada
rank $(i{-}1,i)$: untuk rank $r<i{-}1$ masa-lalu tak memuat keduanya (edge identik); untuk rank
$r>i$ himpunan-titik-masa-lalu identik-sebagai-himpunan (hanya label $x_{i-1}\leftrightarrow x_i$
tertukar, tapi $k$-NN atas himpunan-sama tetap sama hingga relabel); hanya rank $\{i{-}1,i\}$
sendiri yang masa-lalunya berubah. Total $O(k)$ edge berubah $\Rightarrow$ frac-topo $=O(1/N)$. 

**Bukti arah-$\Rightarrow$ (aggregate $\Rightarrow$ kaskade).** Bila attachment bergantung
agregat-berjalan $A_r$ (mis. `degc`), tukar mengubah $A_r$ untuk SEMUA $r>i$ $\Rightarrow$
attachment berubah untuk pecahan-positif $r$ $\Rightarrow$ frac-topo $=\Theta(1)$. Ini persis kun.

**Uji-jatuh (harness terverifikasi-hidup dulu).** Sebelum mempercayai frac-topo$\approx0$, harness
diinterogasi: KOV tanpa-relabel memberi $0{,}009$ (non-nol — harness hidup); kun lewat
harness-tukar-slot sama memberi $0{,}40$–$0{,}46$ (deteksi non-kovarian bekerja). Baru kemudian:
konstruksi KOV memberi frac-topo $=0{,}0000$ pada $N=500/1000/2000$ (3 seed). **VONIS KOV-a: TEGAK
— kovarian-sejati tercapai konstruktif; syarat-4 DAPAT dipenuhi.**

## 3. KOV-b — apakah kovarian cukup untuk manifold? TIDAK

![KOV: kovarian tercapai, akar-blob dua-lapis]({{artifact:448a1de1-ca2b-4f9d-99a7-ee4f2b7061a1}})

Konstruksi kovarian (quench $x_r$ iid + $k$-NN pada masa-lalu $\{j<r\}$) diuji-diameter, dua
varian ekspansi-support: kotak-tumbuh (`growbox`, density konstan) vs span-tetap
(Gaussian, density tumbuh). Prediksi-beku H-KOVb: growbox $\to p{=}1/4$, fixed tetap blob.

**Prediksi GUGUR dua-arah:** growbox $p_{\rm diam}=0{,}121$ (bukan $0{,}25$), dan
growbox $\approx$ fixed ($0{,}121\approx0{,}130$). **Ekspansi-support BUKAN sumbu-pembeda** yang
saya duga — kovarian+ekspansi tetap blob. Ambang tak digeser; prediksi salah dilaporkan salah.

## 4. KOV-c — akar sebenarnya: DUA-LAPIS (derajat-tetap + directedness)

Karena H-KOVb gugur, akar dicari dengan tangga-diagnostik. Tegangan yang memandu: sprinkling-
Minkowski JUGA directed-past (kausal) tapi mencapai $d{=}4$ — jadi directedness *per se* tak
mungkin satu-satunya akar. Bedanya: sprinkling menyambung ke SEMUA masa-lalu dalam radius
(derajat-variabel); kun/KOV menyambung ke $k$-terdekat (derajat-tetap). Tangga-penentu:

| aturan | derajat | arah | $p_{\rm diam}$ |
|---|---|---|---|
| $k$-NN directed-past (kun/KOV) | tetap | berarah | $0{,}121$ |
| radius directed-past (sprinkling-like) | variabel | berarah | $0{,}174$ |
| $k$-NN undirected | tetap | tak-berarah | $0{,}277\approx1/4$ |

Aritmetik pada nilai-tabel (total-jalan $0{,}277-0{,}121=0{,}156$): membuang **directedness** adalah
faktor DOMINAN — memulihkan $\sim2/3$ ($0{,}174\to0{,}277$, $\Delta=0{,}103=66\%$); membuang
**derajat-tetap** (ke radius-variabel) faktor MINOR — $\sim1/3$ ($0{,}121\to0{,}174$, $\Delta=0{,}053=34\%$,
dengan derajat-maks menjadi nyaris-datar $19$–$23$). **Akar-blob adalah dua-lapis, dengan directedness
lapisan-utama.** Ini menyatukan dua keberatan yang
tampak terpisah: syarat-2 kritik-teks (derajat-terbatas — di sini derajat-*variabel*-lah yang
menolong, arah berlawanan dengan dugaan naif) dan pelajaran-CDT (directedness-kausal yang
dipasang-dari-luar justru merusak lokalitas bila digabung derajat-tetap).

## 5. KOV-d — dimensi emergen: TERBUKA

Semua konstruksi di atas memasang dimensi $m$ BY-HAND (dimensi-kotak $x_r\in\mathbb{R}^m$;
mengganti $m{=}3$ memberi $p\approx1/3$ — dimensi dipasang, bukan lahir). Kovarian+emergen
(posisi dari spektrum masa-lalu-intrinsik, bukan kotak-tetap) ADA-secara-prinsip — spektrum
sub-graf-masa-lalu adalah fungsi himpunan-masa-lalu, jadi tetap kovarian via arah-$\Leftarrow$ —
tetapi mahal dan TAK diuji di sini. Tegangan kovarian+emergen dinyatakan **terbuka**.

## 6. Konsekuensi untuk utang d=4

KOV memberi **satu deliverable-sejati** (KOV-a: kovarian-sejati dapat dikonstruksi, syarat-4
tertutup-secara-prinsip) dan **satu penajaman-diagnosis** (akar-blob dua-lapis, bukan satu). Arah
utang $d{=}4$ kini lebih presisi: aturan-admisibel butuh SIMULTAN (i) kovarian [KOV-a, tercapai],
(ii) derajat-variabel [radius, bukan $k$-tetap], (iii) non-directedness ATAU mekanisme yang
membuat directedness tak-merusak-lokalitas [terbuka], (iv) dimensi-emergen [terbuka, KOV-d]. Tiga
syarat pertama kini punya konstruksi-eksplisit yang memenuhinya sebagian; utang bergeser dari
"apa kendala-nya" ke "dapatkah keempat dipenuhi SERENTAK tanpa memasang dimensi".

## 7. Batas-keberlakuan

Vonis mengikat konstruksi `grow_kov` (quench iid + $k$-NN/radius masa-lalu). Frac-topo pakai
metrik RE1 (tukar-rank-berdekatan, edge-diff, relabel-terkontrol). Diameter BFS-eksak (bukan
spektral, hindar sirkular). Semua varian tersambung (komponen $=1$), $N$ hingga $8000$ (3–4 seed).
Tangga-penentu $p$ diukur pada $m{=}4$ growbox density-1; generalisasi ke $m$ lain diperiksa hanya
via satu titik ($m{=}3\to p\approx1/3$). Dimensi emergen TAK diuji — KOV-d pernyataan-batas.
