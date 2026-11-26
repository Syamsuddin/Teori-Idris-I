# U-WaktuLokal-JembatanGravitasi — dilasi-waktu gravitasi lahir dari sebaran-spektral lokal SIG

**Metodologi: CAEM — cabang komputasi (operator eksak + eigendekomposisi) menegakkan rantai-jembatan analitik.**
**Cabang-hasil: POSITIF-KUAT (jembatan-baru, bukan penguatan).** Menghubungkan dua pilar-mapan: panah-waktu Driston (#3) ↔ pelambatan-waktu gravitasi (#2/R5), lewat mekanisme-eksak. Hierarki-kepercayaan: **kuat** (laju-jam tervalidasi vs eigendekomposisi $8{\times}10^{-16}$; redshift ∝ potensial corr $0{,}993$; kontrol-datar dilasi-nol $10^{-16}$).

---

## 0. Intuisi & klaim

Intuisi-user (dicatat sejak arc-Driston): laju-jam termodinamik/modular lokal ditentukan sebaran-spektral lokal σ(λ). Jika waktu **melambat** di wilayah spektrum-sempit (dekat-vakum), itu jembatan-langsung ke pelambatan-waktu gravitasi. Dokumen ini menegakkannya sebagai mekanisme-terukur, bukan analogi.

## 1. Rantai-jembatan (mekanisme-eksak)

1. **Aliran-modular** (Tomita–Takesaki, terverifikasi di analisis-4-kerangka): dengan matriks-kepadatan-graf $\rho=e^{-\beta L_{\rm sym}}/Z$, Hamiltonian-modular $K=-\ln\rho=\beta L_{\rm sym}+\ln Z$, dan aliran $\sigma_t=e^{-iKt}$ = aliran-uniter-mikro Teori Idris.
2. **Batas-kecepatan-kuantum** (Mandelstam–Tamm): laju-evolusi keadaan-lokal $|x\rangle$ di bawah $\sigma_t$ adalah $\Delta E_{\rm lok}=\beta\sqrt{\mathrm{Var}_{\rm lok}(L_{\rm sym};x)}$. Definisikan **laju-jam lokal** $R(x)=\sqrt{\mathrm{Var}_{\rm lok}(x)}$.
3. **Var lokal = kuantitas-graf 2-hop eksak**: untuk $L_{\rm sym}$, $\langle x|L|x\rangle=1$ dan $\mathrm{Var}_{\rm lok}(x)=\langle x|L^2|x\rangle-1=\sum_{y\sim x}\frac{1}{d_x d_y}$ — dihitung tanpa diagonalisasi. Tervalidasi vs eigendekomposisi penuh: err $=7{,}8\times10^{-16}$.

## 2. Hasil terukur (torus-3D kubik $N{=}L^3$, $L{=}14$)

**Ruang-datar → tak-ada-dilasi.** Torus-seragam: $\mathrm{Var}_{\rm lok}=1/6$ eksak di setiap simpul, CV $=1{,}7\times10^{-16}$ → laju-jam seragam, redshift nol. (Syarat-perlu: ruang-datar tak boleh punya dilasi.)

**Potensial-Newton emergen.** Fungsi-Green graf $\Phi=L^+$ dari sumber-titik meluruh sebagai $\Phi(r)\propto 1/r$ di 3D ($R^2=0{,}994$; nilai $0{,}42\to0{,}21\to0{,}12\to0{,}074$, membelah tiap $r$ berlipat) — mengonfirmasi-ulang potensial-Newton U6.

**Massa → jam melambat.** Massa dimodelkan sebagai bola-inti-dipadatkan (81 simpul, derajat naik $6\to32$, kurvatur/energi terkonsentrasi). Laju-jam di inti turun ke $0{,}497\times$ latar-jauh — **dilasi-waktu**: jam berdetak lebih-lambat di massa, pulih dengan jarak.

**Jembatan tertutup — redshift ∝ potensial.** Node-demi-node di region-sinyal (311 simpul, $r\le4$): redshift $R/R_\infty-1$ vs potensial-fisik $\Phi_{\rm phys}$ berkorelasi $\mathbf{+0{,}993}$; fit-linear redshift $=\alpha\Phi$ dengan $\alpha=0{,}0119$, $R^2=0{,}87$. Ini bentuk-GR redshift-gravitasi $\approx\Phi/c^2$: jam-lambat sebanding potensial.

## 3. Pembacaan spektral (intuisi-user terkonfirmasi)

Massa = wilayah derajat-tinggi → spektrum-lokal $L_{\rm sym}$ **menyempit** (nilai-eigen-lokal berkerumun dekat-1) → $\mathrm{Var}_{\rm lok}$ mengecil → laju-jam turun. **Waktu melambat persis di wilayah spektrum-lokal-sempit** — intuisi $\sigma(\lambda)$-lokal terkonfirmasi terukur.

**Batas-jujur:** probe skala-panas $R(t)$ terkontaminasi-skala (korelasi berganti-tanda $t{=}1{:}-0{,}97 \to t{=}3{:}+0{,}78 \to t{=}30{:}-0{,}80$) — artefak-diagonal-heat-kernel yang sudah dikenal di proyek ini; sinyal-bersih adalah laju-jam QSL-eksak (2-hop), bukan probe-heat. Uji dilakukan pada latar-3D **statik** (belum ensembel-4D-dinamik); koefisien $\alpha$ bergantung-normalisasi (bukan $1/c^2$ absolut).

## 4. Vonis

$$\boxed{\ R_{\rm jam}(x)=\sqrt{\mathrm{Var}_{\rm lok}(L_{\rm sym};x)};\quad \text{redshift}\propto\Phi_{\rm Newton}\ (\text{corr }0{,}993)\ \Rightarrow\ \text{dilasi-waktu-gravitasi lahir dari info.}\ }$$

- **Jembatan-baru:** dilasi-waktu-gravitasi diturunkan dari sebaran-spektral-lokal — menyatukan panah-waktu-modular (#3, Driston) dengan pelambatan-waktu (#2, GR) dalam satu kuantitas-graf. Bukan penguatan hasil-lama; hubungan-baru antar-pilar.
- **Mekanisme-eksak, bukan analogi:** rantai Tomita–Takesaki → Mandelstam–Tamm → Var-lokal-2-hop semua eksak; redshift-∝-Φ terukur node-demi-node.
- **Falsifiabilitas:** ruang-datar memberi dilasi-nol (syarat-perlu lolos); bila massa **tidak** melambatkan jam, atau redshift **tak** melacak Φ, jembatan gagal — keduanya lolos.
- **Papan-skor:** memperkuat #2 (mekanisme-baru dilasi-waktu) & #3 (panah-waktu kini ber-konsekuensi-gravitasi); tak menaikkan level (belum uji-4D-dinamik + koefisien-absolut).

---

*Terhitung: torus-3D kubik $L{=}14$ ($N{=}2744$); $\mathrm{Var}_{\rm lok}$ eksak-2hop vs eigendekomposisi penuh (err $10^{-16}$); fungsi-Green $\Phi\sim1/r$ ($R^2{=}0{,}99$); massa=bola-inti-dipadatkan (deg $6{\to}32$); redshift vs $\Phi$ 311-simpul (corr $0{,}993$); kontrol-datar (CV $10^{-16}$). Figur: `tex/waktu_lokal.png`. Handoff: `waktu_lokal.json`.*