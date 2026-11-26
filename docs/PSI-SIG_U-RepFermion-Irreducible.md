# U-RepFermion-Irreducible — Kogut–Susskind atas Dirac–Kähler: SIG melahirkan 4 rasa; satu spinor lokal-chiral mustahil (Nielsen–Ninomiya)

**Metodologi: CAEM — cabang komputasi (operator eksplisit) + teorema (twin-Clifford Becher–Joos, Nielsen–Ninomiya).**
**Cabang-hasil: JUJUR-BERCAMPUR.** Positif-kuat: struktur spinor⊗rasa lahir eksak dari geometri-diskret. Negatif-tegas dengan mekanisme: mengisolasi **satu** fermion Dirac tak-tereduksi yang **lokal dan chiral** mustahil di kisi-reguler (no-go terukur). Hierarki-kepercayaan: **kuat** (semua klaim aljabar terverifikasi presisi-mesin; no-go = teorema baku direproduksi numerik).

---

## 0. Pertanyaan

U-Fermion-Generasi menetapkan bahwa cacah-rasa Dirac–Kähler adalah $2^{d/2}=4$ di 4D. Jalur-lokal berikutnya (dari peta-jalan konsolidasi-9): apakah SIG dapat **mengisolasi satu spinor Dirac tak-tereduksi** dari keempat rasa itu — yakni satu fermion fisis tunggal — via proyeksi Kogut–Susskind? Ini menguji apakah SIG lolos dari **penggandaan-kisi (fermion doubling)** yang menjadi kendala-fundamental teori-medan-kisi.

## 1. Struktur twin-Clifford: Λ = S ⊗ T (POSITIF-KUAT)

Aljabar-luar $\Lambda(\mathbb{R}^d)$ (basis: bitmask $p$-form, $\dim=2^d$) membawa operator fermionik $a_\mu$ (kontraksi) dan $a_\mu^\dagger$ (wedge), terverifikasi $\{a_\mu,a_\nu^\dagger\}=\delta_{\mu\nu}$ presisi-mesin.

**Dua Clifford saling-komutasi** (konstruksi Becher–Joos):
- **Spin** = perkalian-Clifford-**kiri**: $L_\mu=a_\mu^\dagger+a_\mu$, $\{L_\mu,L_\nu\}=+2\delta_{\mu\nu}$.
- **Rasa** = perkalian-Clifford-**kanan** dengan pilinan-paritas: $R_\mu=(-1)^F(a_\mu^\dagger-a_\mu)$, $\{R_\mu,R_\nu\}=+2\delta_{\mu\nu}$.
- **$[L_\mu,R_\nu]=0$ eksak** (err $=0$ presisi-mesin) — spin dan rasa **komut**.

Maka $\Lambda=S\otimes T$ dengan $\dim S=\dim T=2^{d/2}$: di 4D, $16=4\times4$. **Rasa adalah simetri-internal SEJATI** (komut dengan spin/rotasi), bukan artefak-basis. Ini adalah hasil-positif: struktur multiplet-fermion muncul dari geometri-diskret tanpa dipasang.

## 2. Staggering memampatkan $2^d\to2^{d/2}$ — berhenti di 4, tak sampai 1 (NEGATIF)

Operator Dirac-naif $D(p)=\sum_\mu\gamma_\mu\,i\sin p_\mu$ punya **$2^d$ titik-nol** (doubler) di sudut-sudut zona-Brillouin ($p_\mu\in\{0,\pi\}$) — terverifikasi 4 (d=2), 16 (d=4). Staggering Kogut–Susskind (fase Kawamoto–Smit $\eta_\mu(x)=(-1)^{\sum_{\nu<\mu}x_\nu}$, reduksi ke 1-komponen $\chi$) menyerap $2^{d/2}$ sudut per blok-hiperkubus:
$$\text{rasa tersisa}=\frac{2^d}{2^{d/2}}=2^{d/2}.$$
Di 4D: **16 doubler → 4 rasa**. Staggering **tidak** mencapai 1 fermion, dan tak menyentuh angka-3. Operator staggered eksplisit pada torus-4D ($N=256$) terverifikasi **antihermitian eksak** dan mempertahankan **simetri-chiral-sisa $\{D,\varepsilon\}=0$ eksak** ($\varepsilon(x)=(-1)^{\sum x}$) — degenerasi rasa muncul sebagai kelipatan-$2^{d/2}$ pada tiap kulit-spektrum.

## 3. Mengisolasi 1 rasa itu NONLOKAL — inti Nielsen–Ninomiya (NEGATIF-TEGAS)

Untuk memilih satu fermion Dirac dari empat rasa dibutuhkan **proyektor rasa-tunggal**. Kami hitung kernel-ruang-nyata $P(x,y)$ (proyeksi ke satu sudut-BZ rasa) pada torus-4D dan bandingkan peluruhannya terhadap operator $D$:
- **$|P(r)|$ DATAR** pada $1/N$ untuk **semua** jarak $r=0,\dots,7$ — rasio $|P(r_{\max})|/|P(0)|=1{,}000$ → **nonlokal-total**.
- **$|D(r)|$** hanya tak-nol pada $r=1$ (tetangga-terdekat) → **lokal-tegas**.

Proyektor yang memilih satu fermion Dirac dari multiplet-rasa **tidak dapat ditulis sebagai operator lokal**. Ini persis obstruksi Nielsen–Ninomiya: pada kisi-reguler, keempat rasa terkunci oleh simetri-shift eksak yang melindungi $\{D,\varepsilon\}=0$.

## 4. Trade-off terukur: chiral ⊕ lokal ⊕ tak-berdoubler — pilih dua (NEGATIF-TEGAS)

Suku-Wilson $W=r\sum_\mu(2-2\cos p_\mu)$ **mengangkat** doubler (memberi massa $\propto r$ di sudut-BZ). Pada operator 4D:
- **Staggered murni:** $\{D,\varepsilon\}=0$ (err $0$), multiplisitas-level-terendah $=64$ (rasa-doubler penuh) — chiral utuh, doubler penuh.
- **+ Wilson:** multiplisitas $64\to1$ (doubler terangkat), **TETAPI** $\{W,\varepsilon\}=0$ **pecah** (err $0\to2{,}0$) — chiral rusak.

Tak ada jalan-tengah: **simetri-chiral + lokalitas $\Rightarrow$ penggandaan (Nielsen–Ninomiya)**. Mengisolasi satu fermion mengorbankan chiralitas ATAU lokalitas.

## 5. Kurvatur-SIG membelah rasa — tetapi itu taste-breaking, bukan seleksi-bersih

SIG **bukan** kisi-reguler — tak ada simetri-shift eksak yang melindungi rasa. Kami uji apakah kurvatur-SIG melifting degenerasi: pada torus-datar (semua deg-6) degenerasi-mode-rendah utuh (kelompok 6-lipat); pada disklinasi-kerucut ($Q=1,2$) degenerasi **terbelah** menjadi kelompok-kecil tak-beraturan ($\{2,3,2,\dots\}$). **Namun ini justru problem taste-breaking teori-kisi**, bukan seleksi satu-fermion-bersih: kurvatur memecah 4 rasa menjadi 4-yang-tak-setara, bukan menyisakan 1. Spektrum-rasa yang pecah-tak-beraturan adalah penyakit, bukan penyelesaian.

## 6. Vonis

$$\boxed{\ \text{SIG melahirkan multiplet-rasa }2^{d/2}=4\text{ (positif); isolasi 1 fermion Dirac lokal-chiral MUSTAHIL (Nielsen–Ninomiya).}\ }$$

- **Positif:** struktur spinor⊗rasa Dirac–Kähler lahir eksak dari geometri-diskret ($\Lambda=S\otimes T$, $[L,R]=0$). Ini memperkokoh #6 (materi/gauge) pada level cakupan.
- **Negatif dengan mekanisme:** rep-fermion **irreducible tunggal** tak dapat diisolasi secara lokal-dan-chiral — bukan keterbatasan-teknik, melainkan no-go Nielsen–Ninomiya yang direproduksi terukur (nonlokalitas-proyektor + trade-off Wilson-chiral).
- **Papan-skor #6: tetap 2+.** Cakupan bertambah (mekanisme rasa dipahami penuh), level tak-naik (bukan turunan-tunggal-bersih).
- **Konsekuensi peta:** ini konsisten dengan penutupan cacah-generasi (§4.21 makalah) — cacah-fermion di SIG adalah kuantitas-topologis/berrasa yang **tidak** direduksi oleh geometri ke angka fisis-tunggal. Jalur-fisis untuk fermion-tunggal (spt QCD-kisi sungguhan) memerlukan pemutus-simetri eksternal (Wilson/overlap/domain-wall) — input, bukan turunan-SIG. Untuk 3-generasi & 1-Dirac fisis, ranah yang tersisa adalah sektor-internal (anomali/Yukawa), bukan geometri-murni.

---

*Terhitung: operator luar $a,a^\dagger$ & twin-Clifford $L,R$ ($d=2,4$, presisi-mesin); Dirac-naif doubler-count ($2^d$); staggered $D$ eksplisit torus-4D ($N=256$, $\{D,\varepsilon\}=0$); kernel proyektor-rasa vs jarak (nonlokal-datar); trade-off Wilson ($\{W,\varepsilon\}$ pecah $0\to2$); pembelahan-rasa kurvatur (tri_torus vs cone_disk). Figur: `tex/rep_fermion.png`. Handoff: `rep_fermion.json`.*