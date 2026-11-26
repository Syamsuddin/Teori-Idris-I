# U-Multipartite-Q4 — keterjeratan 4-qubit dari topologi-graf: aturan motif→kelas MENSKALA (dengan satu batas-tajam)

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-KUAT dengan batas-negatif-instruktif.** Aturan "motif-graf → kelas-keterjeratan" (U-Multipartite 3-qubit) **menskala ke 4-qubit** meski ruang-SLOCC menjadi tak-hingga (9 famili, Verstraete dkk 2002): **GHZ₄, W₄, Dicke** lahir dari **motif-graf berbeda** sebagai eigenvektor $L_{\rm sym}$. **Batas-tajam:** **cluster-state** (graph-state stabilizer) **TAK-lahir** sebagai eigenvektor-$L_{\rm sym}$ tunggal — sebab mekanis-eksak: ia menuntut **fase-kuadratik** sedangkan adjacency-graf hanya memberi **fase-Fourier-linear**.

---

## 0. Uji-skala

U-Multipartite (3-qubit) menetapkan: tipe-keterjeratan diset oleh motif-graf (bond-antipodal→GHZ, simpleks-eksitasi→W). **Pertanyaan-penentu:** apakah ini bertahan saat $n{=}4$, di mana klasifikasi-SLOCC **tak-lagi-diskret** (bukan 2 kelas seperti 3-qubit, melainkan 9 famili kontinu)? Empat keadaan-acuan 4-qubit:
- **GHZ₄** $(|0000\rangle+|1111\rangle)/\sqrt2$ — global.
- **W₄** $\frac12\sum|{\rm 1\text{-}eksitasi}\rangle$ — terbagi.
- **Dicke** $D_4^2$ — superposisi-seimbang semua 2-eksitasi (6 suku).
- **cluster $C_4$** — graph-state stabilizer (fase $(-1)^{b_1b_2+b_2b_3+b_3b_4}$).

## 1. Mesin-invarian 4-qubit (tervalidasi eksak)

Reduced-density via partial-trace einsum; concurrence-Wootters pairwise; one-tangle $\tau_i{=}2(1-\mathrm{Tr}\rho_i^2)$; **entropi-belahan 2|2** (von Neumann atas ketiga bipartisi seimbang) — pembeda-baru yang tak-ada di 3-qubit.

| keadaan | $\bar\tau$ | $\bar C_{\rm pair}$ | cuts 2\|2 |
|---|---|---|---|
| GHZ₄ | 1,000 | 0,000 | (1, 1, 1) |
| W₄ | 0,750 | 0,500 | (1, 1, 1) |
| Dicke $D_4^2$ | 1,000 | 0,333 | (1,25, 1,25, 1,25) |
| cluster $C_4$ | 1,000 | 0,000 | **(1, 2, 2)** ← asimetrik |
| produk | 0 | 0 | (0, 0, 0) |

Semua cocok teori. **Kunci:** GHZ₄ dan cluster punya $\bar C{=}0$ (tak-berbagi-pasangan) tapi **profil-2|2 berbeda** — (1,1,1) vs (1,2,2). Ini pembeda-struktur yang lahir hanya di $n{\geq}4$.

## 2. Hasil-inti — motif-graf (16 simpul) → kelas 4-qubit

Eigenvektor $L_{\rm sym}$ non-degenerat dari motif pada 16 simpul (node $n{=}8a{+}4b{+}2c{+}d$):

| motif-graf | kelas | invariant |
|---|---|---|
| $Q_4$ murni (kubus-4bit, graf-produk 4-arah) | **produk** | tak-terjerat — **teorema graf-produk menskala** |
| **dimer $\{0000,1111\}$** (bond antipodal, Hamming-4) | **GHZ₄** | $\bar\tau{=}1$, $\bar C{=}0$, cuts (1,1,1) |
| **$K_4$ weight-1** $\{0001,0010,0100,1000\}$ | **W₄** | $\bar\tau{=}0{,}75$, $\bar C{=}0{,}5$ |
| **$K_6$ weight-2** (sektor 2-eksitasi) | **Dicke** | $\bar C{=}0{,}333$, cuts (1,25)³ |

Pola-motif konsisten-menskala dari 3-qubit: **bond-antipodal → GHZ** (global), **klik-sektor-eksitasi-tunggal → W** (terbagi), dan **klik-sektor-2-eksitasi → Dicke** (superposisi-simetrik) — kelas-baru yang muncul justru di sektor-weight-tengah.

## 3. Genericity (6000 graf-16-simpul acak berbobot)

| kelas | frekuensi |
|---|---|
| Dicke-kelas | **97,3%** (generik) |
| cluster-profil (2\|2 asimetrik) | 93,5% |
| GHZ₄-kelas | 1,7% |
| W₄-kelas | **0,0%** (langka-ekstrem) |

**Interpretasi:** W₄ menuntut **simetri-$K_4$ sempurna** di sektor-weight-1 — hampir-mustahil muncul acak, konsisten dengan W-jarang di 3-qubit (2,7%) dan struktur ruang-W ukuran-nol (SLOCC). Dicke generik karena sektor-weight-tengah dominan di graf-acak. GHZ₄-**murni** (τ-tinggi + cut simetris ketat) jarang karena kriteria-ketat; profil-korelasi tipe-cluster (2|2 asimetrik) generik sebagai *bentuk-korelasi*.

## 4. Batas-tajam — cluster-state TAK-lahir dari $L_{\rm sym}$ (negatif-instruktif)

Overlap-maksimum keadaan-cluster $C_4$ dengan eigenvektor-$L_{\rm sym}$ mana pun (lintas 6000 graf-acak + motif-terstruktur): **$|\langle C_4|v\rangle|^2_{\max}=0{,}708 < 1$**. Cluster-state **bukan** eigenvektor-$L_{\rm sym}$ tunggal.

**Sebab mekanis (eksak).** Proyeksi $C_4$ ke eigenspace $Q_4$ memberi bobot **(0,063, 0,250, 0,375, 0,250, 0,062)** pada $\lambda{=}(0;0,5;1;1,5;2)$ — persis **distribusi-binomial $\binom{4}{k}/16$**. Artinya cluster-state terurai-merata ke seluruh spektrum $Q_4$, bukan terkonsentrasi di satu eigenvektor. Akarnya: eigenvektor adjacency-hypercube adalah **karakter-Fourier** $(-1)^{\langle k,n\rangle}$ dengan **fase-LINEAR** dalam bit — sedangkan cluster-state menuntut **fase-KUADRATIK** $(-1)^{\sum b_ib_{i+1}}$. Fase-kuadratik tak-terwakili oleh basis-fase-linear satu-eigenvektor.

**Makna-fisis.** Graph-state/stabilizer adalah objek-*Clifford* (dibangun gerbang-CZ, entangling-kuadratik), berbeda-kelas dari keadaan-yang-lahir-diagonalisasi-operator-kuadratik-Hermitian seperti $L_{\rm sym}$. TI mereproduksi **profil-korelasi** cluster (cut 1,2,2) tapi bukan **vektor-keadaan**-nya. Ini batas-jujur, bukan kegagalan: ia memetakan **tepat kelas-keadaan mana** yang native-SIG (Fourier/permutasi-simetrik) vs non-native (Clifford-kuadratik).

![Keterjeratan 4-qubit dari topologi-graf: motif→kelas (GHZ₄/W₄/Dicke), profil-entropi 2|2 pembeda-baru, genericity, dan batas-tajam cluster-state tersebar binomial di eigenspace Q₄]({{artifact:4d084c4e-8fa2-4d42-9b98-aa73537e48e9}})

## 5. Nilai-ilmiah & posisi

- **Menskalakan aturan motif→kelas** ke ruang-SLOCC kontinu ($n{=}4$): GHZ₄/W₄/Dicke native-SIG dari motif berbeda; teorema graf-produk tetap berlaku.
- **Pembeda-baru profil-2|2** hanya lahir di $n{\geq}4$ — GHZ vs cluster terpisah lewat (1,1,1) vs (1,2,2).
- **Batas-tajam terpetakan:** keadaan-Clifford (cluster/graph-state) non-native $L_{\rm sym}$ — mekanisme eksak (fase-kuadratik vs Fourier-linear), bukan sekadar "tak-ditemukan".
- **Papan-skor:** menyempurnakan #3 (mekanika-kuantum) — struktur-multipartit graf-native terpetakan sampai $n{=}4$ termasuk batas-nya; tak-mengubah level.
- **Batas-jujur lanjut:** (i) $n{=}4$/16-simpul, belum $n{\geq}5$; (ii) eigenvektor-statik $L_{\rm sym}$; (iii) klasifikasi via $(\bar\tau,\bar C,{\rm cut}\,2|2)$ — cukup-memisah 4 kelas-acuan, bukan invariant-polinomial-SLOCC lengkap 9-famili.

---

*Terhitung: partial-trace einsum 16→reduced; Wootters-$C$; one-tangle; entropi-2|2; validasi GHZ₄/W₄/Dicke/cluster/produk eksak; 4 motif representatif + 6000 graf-acak; proyeksi-eigenspace $Q_4$ = binomial. Figur: `tex/multipartite_q4.png`. Handoff: `q4_generic.json`. Sumber: U-Multipartite 3-qubit (motif→kelas), U-Bell (teorema graf-produk), Verstraete dkk 2002 (9 famili SLOCC 4-qubit), Dicke 1954, Briegel–Raussendorf (cluster-state).*