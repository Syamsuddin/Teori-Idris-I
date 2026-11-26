# U-Dualisme — eksperimen celah-ganda dalam Teori Idris: gelombang, partikel, dan komplementaritas dari satu operator $L_{\rm sym}$

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-KUAT.** Dualisme gelombang-partikel — teka-teki-pusat mekanika-kuantum — jatuh **langsung** dari tiga pilar TI yang sudah dibangun, tanpa asumsi-tambahan: (1) **gelombang** = jalan-kuantum-kontinu (CTQW) $e^{-iL_{\rm sym}t}$ pada lattice-graf berlubang-dua → **fringe-interferensi** (visibilitas $V\approx0{,}71$, uniter); (2) **partikel** = kaidah-Born R4b → **klik-terlokalisasi** yang membangun pola secara statistik ($N{=}30\to30\,000$, konvergen ke maksimum-pusat); (3) **komplementaritas which-path** = keterjeratan-tautan-lintas (U-Bell) → **Englert–Greenberger $V^2+D^2=1$ eksak**, dengan kedua-endpoint (gelombang murni / partikel murni) **terverifikasi graf-native** sebagai eigenvektor $L_{\rm sym}$.

---

## 0. Teka-teki

Elektron-tunggal yang ditembakkan ke dua-celah: masing-masing mendarat sebagai **satu titik** (partikel), tetapi akumulasi banyak-titik membentuk **pola-interferensi** (gelombang); dan **jika** jalur-mana dideteksi, pola-interferensi **lenyap**. Fisika-baku menjahit ini lewat postulat (fungsi-gelombang + kaidah-Born + kolaps). **Pertanyaan-TI:** apakah ketiganya *satu-konsekuensi* dari substrat-informasi, bukan tiga-postulat-terpisah?

## 1. Gelombang — CTQW pada $L_{\rm sym}$

Lattice-graf 2D ($131\times101$, $N{=}13\,140$ simpul) dengan dinding-penghalang berlubang-dua (celah pada $y{=}37,63$, lebar-5, pisah $d{=}26$). Wavepacket-Gaussian ber-momentum-$+x$ ($k{=}1{,}2$, lebar-$y$ menyinari **kedua** celah koheren) dievolusi **uniter**:
$$|\psi(t)\rangle=e^{-iL_{\rm sym}t}\,|\psi(0)\rangle,\qquad \||\psi(t)\rangle\|=1{,}00000\ \forall t.$$
Norm-terjaga di $10^{-5}$ (evolusi-uniter, R4a). Hasil: wavepacket menembus dua-celah → **dua gelombang-lingkar** ($t{=}44$) → **pola-interferensi penuh** ($t{=}68$). Layar (intensitas terintegrasi-waktu pada $x{=}114$): **11 fringe-tengah, maksimum-pusat $y{=}50$ simetris, visibilitas $V\approx0{,}71$**. Interferensi lahir dari **superposisi-fase** dua-lintasan — sifat-gelombang, tanpa "gelombang" dipostulatkan: ia adalah evolusi-uniter operator-graf.

## 2. Partikel — kaidah-Born R4b

Layar-fisik tidak merekam $|\psi|^2$ langsung; ia merekam **klik-diskret**. TI: probabilitas-klik di simpul-$i$ adalah $p_i=|\langle i|\psi\rangle|^2$ (kaidah-Born, telah diturunkan di R4b sebagai 4-lapis: envariance→fine-graining→frekuensi). Sampling $N$ klik dari $p_i$:

| $N$ klik | puncak-pola | entropi-pola |
|---|---|---|
| 30 | $y{\approx}28$ (berisik, salah) | 3,11 |
| 300 | $y{\approx}52$ | 4,32 |
| 3000 | $y{\approx}49$ | 4,49 |
| 30 000 | $y{\approx}50$ (konvergen) | 4,52 |

**Tiap partikel = satu klik terlokalisasi**; pola-interferensi **bukan** properti satu-partikel melainkan **statistik-akumulasi** klik-Born. Inilah sisi-partikel: diskret, terlokalisasi, acak-per-kejadian — tapi terpandu $|\psi|^2$ yang berevolusi-gelombang. Gelombang dan partikel bukan dua-benda; mereka **evolusi** vs **pembacaan** dari keadaan-graf yang sama.

## 3. Komplementaritas — which-path = keterjeratan-tautan-lintas

Kunci-yang-menyatukan: **mengapa mendeteksi jalur menghapus fringe?** TI menjawab lewat U-Bell — keterjeratan = tautan-lintas-bipartisi. Kopel qubit-jalur (atas/bawah) ke qubit-detektor:
$$|\Psi\rangle=\tfrac1{\sqrt2}(|{\rm atas}\rangle|D_+\rangle+|{\rm bawah}\rangle|D_-\rangle),\quad \langle D_+|D_-\rangle=s.$$
Kekuatan-kopling $s$ = seberapa-terjerat jalur dengan detektor. Trace-out detektor → $\rho_{\rm path}$; dari sini:
- **Visibilitas-fringe** $V=2|\rho_{01}|=s$ (koherensi tersisa).
- **Distinguishability which-path** $D=\sqrt{1-s^2}$ (Helstrom, keadaan-murni).
- **Keterjeratan** $E=H_2(\lambda_{\max}(\rho_{\rm path}))$.

**Hasil-eksak (25 titik $s\in[0,1]$): $V^2+D^2=1{,}000000$** — hubungan-Englert–Greenberger **jenuh-eksak** (keadaan-murni). Dan kedua-endpoint **terverifikasi graf-native** dari eigenvektor $L_{\rm sym}$ 4-simpul:
- **graf-produk (tanpa tautan-lintas):** $V{=}1{,}000$, $D{\approx}0$, $E{=}0$ → **fringe-penuh, GELOMBANG**.
- **graf + tautan-lintas $0{\leftrightarrow}3$ (Bell):** $V{=}0{,}000$, $\rho_{\rm path}$ maksimal-campur ($\lambda_{\max}{=}0{,}5$), $E{=}1$ → **fringe-hilang, PARTIKEL**.

**Makna:** which-path bukan "gangguan-pengukuran misterius"; ia adalah **tautan-lintas-graf** yang menjerat jalur-partikel dengan derajat-kebebasan-detektor. Menyalakan tautan-itu = mengalihkan informasi-fase ke detektor = menghapus koherensi-fringe. Komplementaritas **=** kekekalan-informasi pada graf: informasi-fase yang bocor ke which-path persis sama dengan fringe yang hilang.

![Dualisme gelombang-partikel TI: baris-atas evolusi CTQW menembus dua-celah (gelombang), (a) fringe-layar V≈0,71, (b) build-up Born klik→pola, (c) komplementaritas V²+D²=1 dengan endpoint graf-produk↔Bell]({{artifact:f2076619-0ec7-4979-bea6-0754fcd1530e}})

## 4. Sintesis — satu keadaan, dua-wajah

Dualisme dalam TI **bukan paradoks**, melainkan dua-mode-membaca satu objek:

| aspek | realisasi-TI | pilar |
|---|---|---|
| **gelombang** (interferensi) | evolusi-uniter $e^{-iL_{\rm sym}t}$ | R4a (uniter) |
| **partikel** (klik) | pembacaan-Born $p_i{=}|\langle i|\psi\rangle|^2$ | R4b (Born 4-lapis) |
| **komplementaritas** (which-path) | keterjeratan tautan-lintas → $V^2{+}D^2{=}1$ | U-Bell (teorema graf-produk) |

Ini menegaskan **kemunculan-bersama** GR–QM yang jadi tema-TI: gelombang dan partikel bukan dua-entitas yang "kadang-ini-kadang-itu", melainkan **evolusi** vs **pembacaan** dari eigenstruktur $L_{\rm sym}$ tunggal. Tak-ada kolaps-tambahan: "kolaps" = pembacaan-Born; "which-path" = tautan-lintas. Ketiga postulat-terpisah fisika-baku menjadi **satu-konsekuensi** substrat-informasi.

## 5. Nilai-ilmiah & batas

- **Menyatukan tiga-postulat** (gelombang/Born/komplementaritas) menjadi tiga-konsekuensi satu-operator — tanpa asumsi-ad-hoc.
- **Endpoint graf-native terverifikasi:** gelombang↔graf-produk, partikel↔tautan-lintas-Bell — bukan sekadar analogi-matematis.
- **Falsifiabel:** $V^2{+}D^2{=}1$ jenuh-eksak untuk keadaan-murni; deviasi (di bawah dekoherensi-parsial) akan menguji apakah substrat-SIG mempertahankan kemurnian.
- **Papan-skor:** menyempurnakan #3 (mekanika-kuantum) — eksperimen-kanonik-QM kini graf-native end-to-end; tak-mengubah level.
- **Batas-jujur:** (i) CTQW pada lattice-*reguler* (interior $L_{\rm comb}{=}L_{\rm sym}{\cdot}\deg$, eigenvektor-sama) — belum pada graf-tak-teratur-emergen; (ii) detektor dimodelkan qubit-abstrak, belum dari sub-graf-emergen; (iii) pola-fringe punya pantulan-tepi (visibilitas $0{,}71$ bukan $1{,}0$) — artefak-lattice-hingga, bukan fisika.

---

*Terhitung: CTQW $e^{-iL_{\rm sym}t}$ via `expm_multiply` ($N{=}13\,140$, 22 snapshot, norm-terjaga $10^{-5}$); layar terintegrasi-waktu; sampling-Born $N{=}30$–$30\,000$; kurva Englert–Greenberger 25-titik $V^2{+}D^2{=}1$ eksak; endpoint graf-native eigenvektor $L_{\rm sym}$ 4-simpul (produk vs Bell). Figur: `tex/wave_particle_ti.png`. Handoff: `wpd.json`. Sumber: R4a (evolusi-uniter), R4b (kaidah-Born 4-lapis), U-Bell (teorema graf-produk/keterjeratan tautan-lintas), Englert 1996 (dualitas-kuantitatif), Farhi–Gutmann (CTQW).*