# Algoritma Uji Dimensi-Spektral CDT-4D dengan Metode Monte-Carlo (L=20)
### Teori Idris / PSI-SIG — dokumen-metodologi formal

---

## 1. Tujuan

Mengukur **dimensi-spektral** $d_s$ yang *muncul* dari graf-informasi yang berevolusi menurut dinamika Causal Dynamical Triangulations (CDT) 4-dimensi, lalu mengadu $d_s^{\rm dinamik}$ (konfigurasi hasil-evolusi Monte-Carlo) terhadap $d_s^{\rm statik}$ (kisi-Kuhn reguler) untuk menguji **Konstanta Idris**:
$$\mathbb{D} \equiv d_s - 4 \approx 0{,}035.$$

Falsifikasi konkret: bila $d_s^{\rm dinamik} \to 4{,}000$ tepat (yaitu $\mathbb{D}\to 0$), maka $n_s = 5 - d_s \to 1$ dan ramalan-CMB Teori Idris **jatuh**. Bila $d_s$ menjenuh di $4{,}035$, teori tegak.

---

## 2. Objek: kisi-Kuhn 4-torus terfoliasi

**Substrat awal.** Triangulasi Kuhn–Freudenthal atas $\mathbb{Z}^4$ periodik, terstruktur sebagai tumpukan-temporal (foliasi CDT):
- Lembar-ruang: 3-torus Kuhn atas $\mathbb{Z}^3$, sisi $L$ → $n_{vb}=L^3$ simpul, 6 tetrahedra per-kubus.
- Tumpukan-waktu: $T=L$ salinan-lembar, disatukan oleh **pentachora-sandwich** (tangga-urutan-vertex) antar-lapis berurutan.
- Hasil: 4-torus kubik $T^3\times S^1$, isotropik, dengan $N=L^4$ simpul dan $N_4 = 24L^4$ pentachora awal (dari $T=L$ lapis $\times$ $6L^3$ tet-ruang $\times$ 4 pentachora-sandwich per-tet). Tiap-simpul membawa **label-waktu** $\tau(v)\in\{0,\dots,T-1\}$.

**Foliasi (inti "kausal" CDT).** Struktur-lapis-waktu dipelihara sepanjang evolusi: sebuah gerak diterima hanya bila **tak-merusak foliasi**, yakni beda-label-waktu antar-simpul yang baru-terhubung tetap $\le 1$ (jarak-torus temporal). Ini yang membedakan CDT dari triangulasi-Euclidean-acak, dan yang melahirkan arah-waktu terdefinisi.

**Operator & observabel.** Graf-informasi = graf-1-skeleton dari triangulasi (simpul = vertex, sisi = pasangan-vertex dalam suatu pentachoron). Dimensi diukur dari Laplacian simetris ternormalisasi:
$$L_{\rm sym} = I - D^{-1/2} A D^{-1/2}, \qquad \text{spektrum}\subset[0,2],\quad \mathrm{Tr}\,L_{\rm sym}=N,\quad \langle\lambda\rangle=1.$$
Dari jejak heat-kernel $K(t)=\mathrm{Tr}\,e^{-tL_{\rm sym}}$:
$$\boxed{\,d_s(t) = -2\,\frac{d\ln K(t)}{d\ln t}\,}, \qquad d_s = \text{nilai plateau paling-datar di rezim-IR.}$$

---

## 3. Tiga gerak-Pachner (bistellar flip 4D)

Evolusi memakai **tiga gerak** yang mengawetkan cacah-simpul (tanpa gerak (1,5)/(5,1) yang menambah/menghapus vertex). Semua menjaga sifat-manifold: **tiap-tetrahedron dimiliki tepat-2 pentachora**.

| Gerak | Aksi | Prasyarat lokal |
|---|---|---|
| **(2,4)** | 2 pentachora berbagi-tetrahedron → 4 pentachora | tet dimiliki 2 pent; dua-apex $e,f$ belum-bersisi |
| **(4,2)** | 4 pentachora mengelilingi-sisi → 2 pentachora | sisi dimiliki 4 pent membentuk bipyramid; tet-luar belum-ada |
| **(3,3)** | 3 pentachora berbagi-segitiga → 3 pentachora (rekonfigurasi) | segitiga dimiliki 3 pent; segitiga-luar belum-ada |

Tiap-gerak **order-independent** (hasil tak-bergantung urutan-hash), sehingga trajektori reproduksibel bit-identik untuk seed-sama.

**Detail (2,4)** — contoh: diberikan tetrahedron $t=\{a,b,c,d\}$ yang dimiliki pentachora $P_1,P_2$ dengan apex $e\in P_1\setminus t$, $f\in P_2\setminus t$. Bila $e\ne f$ dan sisi $(e,f)$ belum-ada, ganti $\{P_1,P_2\}$ dengan 4 pentachora baru $\{(\Delta, e, f) : \Delta\in\binom{t}{3}\}$ (tiap-segitiga tet + sisi-baru $ef$). Gerak (4,2) adalah kebalikannya; (3,3) adalah flip-diagonal internal.

---

## 4. Algoritma Monte-Carlo utama

Rantai-Markov Metropolis pada ruang-triangulasi-terfoliasi. Karena target di sini adalah **konfigurasi-tipikal ensemble-CDT** (bukan minimisasi-aksi eksplisit), bobot-penerimaan disederhanakan ke penerimaan-geometris + saringan-foliasi (aksi-Regge efektif konstan pada gerak yang menjaga $N_4$-lokal seimbang).

```
ALGORITMA  mc_production(M, τ, T, iters, foliate, seed)
  input : M       — mesh pentachora (indeks turunan t2p, tri2p, e2p)
          τ[·]    — label-waktu tiap-simpul
          T       — jumlah-lapis-waktu (= L)
          iters   — jumlah-percobaan-gerak (mis. 76.800.000 per-snapshot)
          foliate — TRUE (jaga foliasi kausal)
          seed    — benih-RNG (deterministik, reproduksibel)
  output: accept_rate, foliate_reject_count

  rng ← Generator(seed);  acc ← 0;  fr ← 0
  refresh ← max(256, |pents| / 8)          # segarkan daftar-kandidat berkala

  for it = 0 … iters-1:
     if it mod refresh == 0:                # rebuild daftar-kandidat (scan-linear)
        tets  ← semua kunci t2p
        edges ← {e ∈ e2p : count(e)==4}     # sisi valid untuk (4,2)
        tris  ← {t ∈ tri2p : count(t)==3}   # segitiga valid untuk (3,3)

     u ← rng.uniform(0,1)

     if u < 0.34:                           # ---- coba gerak (2,4) ----
        tet ← pilih-acak(tets)
        (e,f) ← apex2_4(tet)                # dua-apex; None bila tak-valid
        if (e,f) == None: continue
        if foliate and  tdist(τ[e], τ[f], T) > 1:   fr++;  continue   # rusak-foliasi
        if move_2_4(tet):  acc++

     elif u < 0.67:                         # ---- coba gerak (4,2) ----
        e ← pilih-acak(edges)
        if move_4_2(e):    acc++            # foliasi otomatis-terjaga (invers 2,4)

     else:                                  # ---- coba gerak (3,3) ----
        tri ← pilih-acak(tris)
        outer ← outer3_3(tri)               # 3 simpul-luar; None bila tak-valid
        if outer == None: continue
        if foliate and  max{ tdist(τ[a],τ[b],T) : a,b ∈ outer } > 1:  fr++; continue
        if move_3_3(tri):  acc++

  return acc/iters, fr
```

di mana `tdist(a,b,T) = min(|a-b| mod T, T-|a-b| mod T)` adalah jarak-torus-temporal.

**Sifat-penting:**
- **Vertex-invariant** — tak ada gerak yang menambah/menghapus simpul; $N=L^4$ konstan. (Yang berevolusi hanya *konektivitas*.)
- **Manifold-invariant** — invarian `manifold_ok` (tiap-tet count==2) dijaga tiap-gerak; diperiksa tiap-snapshot.
- **Serial** — gerak ke-$n$ bergantung state-setelah-gerak-$(n-1)$. Rantai tunggal tak-terparalelkan; paralelisme hanya lewat rantai-independen (seed-berbeda).

---

## 5. Pengukuran dimensi via KPM (skalabel)

Setelah tiap-blok-flip, ukur $d_s$ dari adjacency-terkini. Untuk $N=160.000$ eigendekomposisi tak-muat-memori, jadi $K(t)$ dihitung via **Kernel Polynomial Method**:

```
ALGORITMA  kpm_heat_trace(A, {t_k}, n_probe, seed)      # K(t)=Tr exp(-t L_sym)
  M ← -D^{-1/2} A D^{-1/2}                 # spektrum [-1,1]; L_sym = I + M
  Z ← matriks-acak-Rademacher (N × n_probe)  # vektor-probe Hutchinson (±1)
  M_max ← max(24, 2.5·max(t) + 24)         # orde-Chebyshev
  # momen-jejak Chebyshev via rekurensi T_m(M) = 2M·T_{m-1} - T_{m-2}
  μ[0] ← ⟨Z, Z⟩/n_probe ;  μ[1] ← ⟨Z, M·Z⟩/n_probe
  for m = 2 … M_max:
     T_next ← 2·(M · T_cur) - T_prev
     μ[m] ← ⟨Z, T_next⟩/n_probe
  # rakit heat-trace: exp(-t L_sym) = Σ_m ε_m (-1)^m ĩ_m(t) μ[m]     (ĩ = Bessel-terskala ive)
  K(t_k) ← Σ_m ε_m (-1)^m · ive(m, t_k) · μ[m]
  return K
```
Kunci: **hanya perkalian $M\cdot v$** (sparse mat-vec) — inilah yang membuatnya muat untuk mesh-4,3-juta-simpul. Bessel-terskala `ive` menjaga stabilitas-numerik (faktor $e^{-t}$ batal).

Lalu $d_s(t) = -2\,\nabla_{\ln t}\ln K$, dan `ds_plateau_kpm` memilih **jendela paling-datar** (slope-minimum) di rezim $d_s>1{,}5$ sebagai nilai-plateau. Dua-estimator dilaporkan:
- **`ds_run`** — `ds_plateau_kpm`, $n_{\rm probe}=96$ (estimator-produksi, identik run-dinamik).
- **`ds_hi`** — `d_heat_kpm`, $n_{\rm probe}=192$, $n_{\rm pts}=400$ (probe-tinggi, robust).

---

## 6. Prosedur snapshot & vonis

```
ALGORITMA  UJI-L20
  # (A) kalibrasi statik-reguler (nol-diferensial) — spektral-saja, ~menit
  (n_vb, s_tets) ← spatial_3torus(L=20)
  (N, τ, pents₀) ← cdt_stack_4d_slice(n_vb, s_tets, T=20)
  A_reg ← adjacency_from_pents(N, pents₀)
  (ds_run^stat, ds_hi^stat) ← measure(A_reg, tt)          # ≈ 4,185 / 4,172

  # (B) evolusi-dinamik + snapshot
  M ← PentMeshInt(N, pents₀)
  tt ← logspace(-1.0, 2.3, 120)
  for s = 1 … SNAPSHOTS:
     mc_production(M, τ, T=20, iters=76.800.000, foliate=TRUE, seed=100+s)
     A ← M.adjacency()
     (ds_run, ds_hi) ← measure(A, tt)
     cv ← sandwich_cv(M, τ, T)          # keseragaman-volume antar-lapis (diagnostik-ekuilibrium)
     simpan-checkpoint(M.pents, s)      # .npz — bisa-lanjut
     catat (s, ds_run, ds_hi, N4, deg_max, cv)

  # (C) vonis Konstanta Idris (diferensial bias-bebas)
  𝔻_run ← ds_run^dyn - ds_run^stat        # ≈ 4,299 - 4,185 = 0,114
  𝔻_hi  ← ds_hi^dyn  - ds_hi^stat         # ≈ 4,253 - 4,172 = 0,081
  bandingkan dengan target-langit 1 - n_s = 0,0351 ± 0,0042 (Planck 2018)
```

**Mengapa diferensial, bukan $d_s^{\rm dyn}-4$ langsung?** Kisi-reguler $L=20$ membawa **bias-prosedur estimator** yang sama (over-read finite-size, ~+0,17 pada torus-4D sejati). Mengurangkan $d_s^{\rm stat}$ membatalkan bias-bersama, meninggalkan sinyal-dinamik murni.

**Diagnostik ekuilibrium.** Lacak $N_4$ dan `cv` bersama $d_s$:
- $d_s$ mendatar + $N_4$ stabil → **ekuilibrium sejati**, $d_s$ = nilai-fisis.
- $d_s$ naik-monoton + $N_4$ membengkak → **belum-setimbang**, $d_s$-terukur = **batas-atas** (nilai-sejati lebih-rendah → $\mathbb{D}$ lebih-kecil → lebih-dekat 0,035).

---

## 7. Parameter & anggaran sumber-daya (L=20)

| Besaran | Nilai |
|---|---|
| Simpul $N=L^4$ | 160.000 |
| Pentachora awal $N_4=24L^4$ | 3.840.000 → tumbuh ke ~4,3 juta |
| Flip per-snapshot (`CHUNK`) | 76.800.000 |
| Grid-waktu $tt$ | `logspace(-1.0, 2.3, 120)` |
| Probabilitas gerak (2,4)/(4,2)/(3,3) | 0,34 / 0,33 / 0,33 |
| $n_{\rm probe}$ (run / robust) | 96 / 192 |
| RAM | ~10–12 GB |
| Waktu per-snapshot (1 core) | ~90–180 mnt (memory-bandwidth-bound) |

**Catatan bottleneck.** Bagian-MC dominan (~85% waktu) bersifat *serial + pointer-chasing* (manipulasi-dict), sehingga **memory-bandwidth-bound**, bukan CPU-bound: menjalankan 4-proses-paralel memperlambat tiap-proses ~1,5–2×. Percepatan-sejati datang dari **kompilasi JIT (Numba)** loop-gerak, bukan dari GPU (SIMD salah-alat untuk rantai-Markov-topologi) maupun dari menambah-core (serial).

---

## 8. Reproduksibilitas

- Semua RNG eksplisit-berbenih (`seed=100+s` per-snapshot, independen).
- Gerak-Pachner order-independent → trajektori bit-identik untuk seed-sama.
- Checkpoint `.npz` per-snapshot (`pents` int32 + `snap_done`) → run bisa-dilanjut bit-identik.
- Estimator-KPM tervalidasi vs spektrum-Kuhn-eksak: galat-relatif < 1% pada $n_{\rm probe}=64$.

---

*Bagian program CAEM (computer-assisted / experimental mathematics) Teori Idris. Algoritma-ini memberi bukti-empiris + arah; derivasi-analitik $\Delta(N)\to 0$ (via heat-kernel / Seeley–DeWitt) adalah sasaran-teorema-berikutnya (tag T2, Protokol Status-Derivasi).*
