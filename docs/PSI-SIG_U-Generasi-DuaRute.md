# U-Generasi-DuaRute — sektor-R² vs orbifold Dirac–Kähler (uji + pemilihan)

**Metodologi: CAEM — cabang komputasi (Rute-1) + cabang analitik/teori-grup (Rute-2).**
**Cabang-hasil: NEGATIF untuk KEDUA rute pada cacah-3, dengan asimetri-menentukan** (tembok-lunak vs no-go-keras). Hierarki-kepercayaan: pengukuran Rute-1 **kuat** (presisi-mesin pada penalti-konsentrasi); obstruksi Rute-2 **teorema** (Lagrange, tak-bergantung numerik).

---

## 0. Latar

U-Kunci-μ/κ menutup penguncian-Planck ($\kappa=0$ pada aksi orde-Einstein–Hilbert) dan menyisakan **dua** jalur untuk cacah-generasi: **(1)** stabilizer dari sektor $R^2$ / koefisien Seeley $a_2$ (gravitasi turunan-tinggi); **(2)** cacah-rasa Dirac–Kähler direduksi via orbifold. USER meminta menguji keduanya lalu **memilih yang paling optimal**. Pemilihan itu sendiri harus jujur — maka saya ukur watak-kegagalan masing-masing, bukan sekadar "gagal/tak-gagal".

## 1. Rute-1 — sektor-R² / Seeley-a₂ (cabang komputasi)

**Gagasan:** orde-Einstein–Hilbert ($a_1\propto\int R$) linear dalam kurvatur (U-Kunci-μ/κ). Orde-berikut $a_2\propto\int(\alpha R^2+\beta \mathrm{Ric}^2+\gamma \mathrm{Riem}^2)$ **kuadratik** — kandidat stabilizer $\kappa n^2$ sejati.

**Uji-langsung (bebas-fit):** penalti-konsentrasi momen-spektral $M_p=\sum(\lambda-1)^p$ pada **cacah-cacat SAMA** (N identik), $n$ terpisah vs $n$ terklaster di torus-segitiga $L{=}22$:

| $n$ | $\Delta M_2$ (klaster−pisah) | $\Delta M_4$ |
|----|----|----|
| 2 | $-0{,}051$ | $-0{,}018$ |
| 3 | $-0{,}167$ | $-0{,}080$ |
| 4 | $-0{,}282$ | $-0{,}141$ |
| 6 | $-0{,}498$ | $-0{,}253$ |

**Penalti NEGATIF dan tumbuh** — memusatkan kurvatur **menurunkan** energi-spektral: sektor-kurvatur **anti-stabil** (tarik-Casimir, cocok U-Gaya-Driston), bukan $+\kappa$ penstabil. Ekstraksi $a_2/a_0$ dari heat-trace mengukuhkan: sinyal $\sim10^{-5}$ tenggelam di lantai-regularisasi $10^{-3}$ (koefisien-$Q^2$ $-4{,}5\times10^{-5}$, noise).

**Watak-kegagalan: TEMBOK-LUNAK.** Sektor-$R^2$ ada secara prinsip tetapi (i) bertanda-salah pada orde-ini dan (ii) di bawah lantai-regularisasi ukuran-kecil. Ia **tak tertutup permanen** — jendela-sempit tersisa: aksi turunan-tinggi eksplisit (Gauss–Bonnet diskret $\ne$ ansatz, dari kombinasi $a_2$ sejati) pada $N$-besar, di mana tanda dan skala bisa berubah.

## 2. Rute-2 — orbifold Dirac–Kähler (cabang analitik)

**Gagasan:** cacah-rasa Dirac–Kähler baku $=2^{d/2}$; di $d{=}4$ itu **4**. Reduksi $4\to3$ via orbifold ruang-rasa.

**Obstruksi struktural (teorema, bukan numerik):** grup-rasa Dirac–Kähler adalah $(\mathbb{Z}_2)^{d/2}$. Setiap hasil-bagi-orbifold memberi cacah **pangkat-2**:

| orbifold | rasa bertahan |
|----|----|
| $\{e\}$ | 4 |
| $\mathbb{Z}_2$ (diag / sumbu) | 2 |
| $(\mathbb{Z}_2)^2$ penuh | 1 |

Karena $3\nmid 2^k$ untuk semua $k$, **teorema Lagrange** melarang $\mathbb{Z}_3\subset(\mathbb{Z}_2)^{d/2}$ di **setiap** dimensi. Cacah-3 hanya bisa dipaksa dengan menyuntikkan grup-$\mathbb{Z}_3$ **eksternal** — persis input-disetel yang kita tolak.

**Watak-kegagalan: TEMBOK-KERAS (no-go struktural).** Ini bukan batas-resolusi atau tanda-salah; ini larangan number-theoretik. Rute-2 **buntu-permanen** kecuali seluruh kerangka-rasa diganti (bukan lagi Dirac–Kähler).

## 3. Vonis & pemilihan

**Kedua rute: cacah-3 tak-terpilih.** Tetapi asimetri-watak menentukan pilihan:

- **Rute-2 buntu-permanen** — obstruksi-Lagrange menutupnya untuk selamanya dalam kerangka Dirac–Kähler. Tak ada langkah-hitung berikut yang bisa membukanya.
- **Rute-1 tembok-lunak** — kegagalan bergantung orde ($a_1$ vs $a_2$), tanda, dan ukuran-hingga; ada langkah-hitung berikut yang konkret (aksi-$R^2$ eksplisit @ $N$-besar).

$$\boxed{\text{PILIH RUTE-1 (sektor-}R^2\text{) — satu-satunya yang menyisakan jalur-hitung berikut.}}$$

**Papan-skor #6: tetap 2+.** Tak berubah — kedua hasil negatif pada cacah-3, tetapi memperjelas peta: menutup Rute-2 permanen, dan mempersempit Rute-1 ke pertanyaan-tajam tunggal (apakah aksi-$R^2$ sejati, di $N$-besar, memilih tanda-penstabil dan $b_1$ berhingga).

**Batu-berikut (Rute-1 diperdalam):** bangun aksi turunan-tinggi diskret dari kombinasi-$a_2$ Seeley sejati (bukan ansatz Gauss–Bonnet), ukur tanda-$\kappa$ pada geometri $N$-besar (butuh remote), uji apakah ia memilih $b_1$ berhingga. Ini bergabung dengan agenda limit-kontinum-orde-2 (§8).

---

*Terhitung: penalti-konsentrasi $M_{2,3,4}$ terpisah-vs-klaster N-tetap (torus $L{=}22$); Seeley-$a_2$ via fit-kuadratik heat-trace; cacah-rasa $2^{d/2}$ ($d{=}2$–$10$); hasil-bagi-orbifold $(\mathbb{Z}_2)^{d/2}$; obstruksi-Lagrange $3\nmid2^k$. Figur: `tex/generasi_routes.png`. Handoff: `generasi_routes.json`.*