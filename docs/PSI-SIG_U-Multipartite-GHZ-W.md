# U-Multipartite — GHZ vs W dari topologi-graf: aturan "tautan-lintas" menskala ke 3-benda

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-KUAT.** Dua kelas keterjeratan-sejati 3-qubit yang **tak-setara secara SLOCC** — **GHZ** dan **W** — lahir dari **motif-graf yang berbeda** sebagai eigenvektor $L_{\rm sym}$: GHZ dari **bond Hamming-maksimal** $\{000,111\}$ ($\tau_3{=}1$ eksak), W dari **simpleks eksitasi-tunggal** $\{001,010,100\}$ (pairwise-$C{=}2/3$ eksak). Aturan "keterjeratan $=$ tautan-lintas-bipartisi" (teorema graf-produk, U-Bell) **menskala** ke luar dua-benda; **tipe** keterjeratan diset oleh **motif**.

---

## 0. Pertanyaan

U-Bell menetapkan: di 2-qubit, keterjeratan lahir dari tautan-lintas-bipartisi graf (eigenvektor $L_{\rm sym}$), dan graf-produk-Cartesian selalu memberi produk. **Uji-skala:** apakah ini menskala ke 3-benda? Tiga-qubit menyediakan uji-tajam karena punya **dua kelas keterjeratan-sejati yang tak-bisa saling-dikonversi** lewat operasi-lokal (SLOCC, Dür–Vidal–Cirac 2000):
- **GHZ** $(|000\rangle+|111\rangle)/\sqrt2$ — keterjeratan **global-genuin**; jejak-pasangan hilang (ukur-1 menghancurkan semua).
- **W** $(|001\rangle+|010\rangle+|100\rangle)/\sqrt3$ — keterjeratan **terbagi-robust**; tetap-berkorelasi-pasangan saat 1 qubit hilang.

Pembeda-invarian: **3-tangle** $\tau_3$ (residual CKW, Coffman–Kundu–Wootters) $=\tau_{A(BC)}-C^2_{AB}-C^2_{AC}$. GHZ: $\tau_3{=}1$, pairwise $0$. W: $\tau_3{=}0$, pairwise $2/3$.

## 1. Mesin-invarian (tervalidasi eksak)

Reduced-density via partial-trace eksplisit; concurrence-Wootters (mixed 2-qubit); one-tangle $\tau_{a}{=}2(1-\mathrm{Tr}\rho_a^2)$; $\tau_3$ residual. Validasi:

| keadaan | $\tau_{A/B/C}$ | pairwise-$C$ | $\tau_3$ |
|---|---|---|---|
| GHZ | $1,1,1$ | $0,0,0$ | **1,0000** |
| W | $0,889^\times3$ | $0,667^\times3$ | **0,0000** |
| produk $|000\rangle$ | $0$ | $0$ | $0$ |
| biseparabel $A|{\rm Bell}(BC)$ | $0,1,1$ | $0,0,1$ | $0$ |

Semua cocok teori — mesin sahih.

## 2. Hasil-inti — motif-graf → kelas-keterjeratan

Eigenvektor $L_{\rm sym}$ non-degenerat (graf-invarian) dari empat topologi pada 8-simpul (node $n{=}4a{+}2b{+}c$):

| topologi-graf | kelas-eigenvektor | invariant |
|---|---|---|
| $Q_3$ murni (kubus-3bit, graf-produk 3-arah) | **produk** | tak-terjerat (teorema graf-produk skala-3) |
| **dimer $\{000,111\}$** (bond antipodal) | **GHZ-kelas** | $\tau_3{=}\mathbf{1{,}0000}$, pairwise $0$ |
| **segitiga $\{001,010,100\}$** (weight-1) | **W-kelas** | pairwise-$C{=}\mathbf{0{,}667}$, $\tau_3{=}0$ |
| $Q_3+$ diagonal $0{\leftrightarrow}7$ | GHZ-kelas | $\tau_3{>}0$ |

**Motif-nya bermakna-fisis:**
- **GHZ $\leftrightarrow$ bond Hamming-maksimal** ($000$–$111$, jarak-Hamming 3): satu tautan menghubungkan dua simpul ter-antipodal → superposisi $|000\rangle\pm|111\rangle$ = korelasi **all-or-nothing global**. Cocok sifat-GHZ.
- **W $\leftrightarrow$ simpleks eksitasi-tunggal** ($001,010,100$, sektor weight-1): segitiga permutasi-simetrik satu-eksitasi → $(|001\rangle+|010\rangle+|100\rangle)$ = W eksak. Korelasi **terbagi-permutasi-simetrik**. Cocok sifat-W.

## 3. Genericity (4000 graf-8-simpul acak berbobot)

- **GHZ-kelas: 95,9%** graf punya eigenvektor $\tau_3{>}0$ ($\tau_3$-maks $=1{,}0000$).
- **W-kelas: 2,7%** ($\tau_3{=}0$ + tripartit-pairwise; pairwise-maks $0{,}650$).
- Keduanya (di eigenvektor berbeda): 2,2%.

**Interpretasi frekuensi:** GHZ **generik** (korelasi-global muncul dari hampir semua kopling-lintas); W **jarang** — W menuntut **simetri-permutasi** yang harus-hadir di motif-graf (segitiga seimbang), tepat sebab W secara-teori adalah keadaan-simetrik-terbatas. Kelangkaan-W bukan cacat-mesin melainkan **cerminan struktur SLOCC**: ruang-W berukuran-nol dalam pengukuran generik (Dür–Vidal–Cirac), dan graf-acak merefleksikannya.

![GHZ vs W dari topologi-graf: bond antipodal {000,111}→GHZ τ₃=1, segitiga eksitasi-tunggal {001,010,100}→W pairwise=2/3; GHZ generik 95,9%, W jarang 2,7%]({{artifact:c282c01c-ea34-4cf8-9932-a71aa49908f1}})

## 4. Nilai-ilmiah

- **Menskalakan teorema graf-produk** dari 2- ke 3-benda: tautan-lintas tetap syarat-keterjeratan; graf-produk 3-arah ($Q_3$) tetap produk.
- **Temuan-baru:** **tipe keterjeratan-multipartit diset oleh MOTIF-graf** — bond-antipodal $\Rightarrow$ GHZ (global), simpleks-eksitasi-tunggal $\Rightarrow$ W (terbagi). Ini menerjemahkan klasifikasi-SLOCC abstrak menjadi **geometri-graf konkret** dalam kerangka SIG.
- **Konsisten sifat-fisis:** GHZ generik (korelasi-global mudah-lahir), W jarang (butuh simetri) — cocok struktur ruang-keadaan QM.
- **Batas-jujur:** (i) 3-qubit/8-simpul — belum $n{\geq}4$ (di mana kelas-SLOCC tak-hingga); (ii) eigenvektor-statik $L_{\rm sym}$, pemetaan simpul→qubit standar; (iii) klasifikasi via $\tau_3$/pairwise — cukup-memisah GHZ/W tapi bukan invariant-polinomial lengkap. Papan-skor: menyempurnakan #3 (mekanika-kuantum) — struktur-multipartit kini graf-native; tak-mengubah level.

---

*Terhitung: partial-trace eksplisit 8→reduced; Wootters-$C$; one-tangle; $\tau_3$-CKW; validasi GHZ/W/produk/biseparabel eksak; 4 topologi representatif + 4000 graf-acak. Figur: `tex/multipartite_ghz_w.png`. Handoff: `multipartite.json`. Sumber: U-Bell/CHSH (teorema graf-produk), Driston-WadahIE ($\rho{=}L/N$), Dür–Vidal–Cirac SLOCC, Coffman–Kundu–Wootters 3-tangle.*