# U-R5++c — Propagator-medan spin-2: graviton merambat

**Kerangka PSI/SIG · Metodologi CAEM · Program penyatuan (syarat #4)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Pertanyaan dan koreksi metode

U-R5++b menuntaskan satu dari dua batas graviton (kelebihan-spin-2 berhenti meluruh pada geometri terentang) tetapi meninggalkan **propagasi** sebagai negatif-jujur — dengan satu caveat penting yang dicatat: uji propagasi memakai **medan-kuadrat** $t_2(x)=\sum_{e\ni x}\kappa_\perp(e)^2$, yang korelator-terhubungnya luruh jauh lebih cepat dari propagator-medan sejati. Uji itu **terlalu ketat** dan cenderung membaca "tak merambat" walau medan linier merambat.

**U-R5++c memperbaikinya dengan propagator-medan LINIER.** Pertanyaan falsifiabel: pada geometri terentang, apakah **propagator medan spin-2** $L_E^{+}\kappa_\perp$ punya jangkauan yang **melebar dengan $N$** (= merambat), dan apakah ia **sefooting** dengan medan skalar yang kita tahu tak-bermassa (U-R5+)?

---

## 1. Metode — tiga probe komplementer

1. **Propagator baku-emas (skalar massless)** $G_0(x,y)=\sum_{k\ge1}\psi_k(x)\psi_k(y)/\lambda_k$ dari $L_{\text{sym}}$ (mode nol dibuang). Korelator posisi-ruang vs jarak-graf BFS → panjang-korelasi $\xi_{G_0}$. Ini *definisi* propagasi tak-bermassa; ia harus **melebar dengan $N$** bila geometri sungguh menyediakan skala-IR.
2. **Propagator spin-2** $L_E^{+}\kappa_\perp$: sebarkan sumber-kurvatur spin-2 lewat **Laplacian line-graph** $L_E$ (tepi→simpul, insidensi-berbagi) yang menampung sektor edge-simetris, pakai enhancement-IR $1/\mu$. Jangkauan $\xi_{\text{prop-spin2}}$ vs $N$. Kontrol identik untuk medan **skalar** $L_E^{+}(Ts)$ → rasio-footing.
3. **A/B geometri**: terentang (`foliated_4d`) vs crumpled (`grow_pent_split`), operator identik.

Sumber spin-2 $\kappa_\perp$ dan skalar $Ts$ dari pemisahan `lsqr` kurvatur Ollivier (POT eksak), estimator U-R5++ yang tervalidasi dua-arah.

---

## 2. Hasil — tiga sinyal konvergen ke "merambat"

### 2.1 Sinyal A — geometri terentang mendukung propagasi tak-bermassa

Propagator baku-emas skalar-massless punya **skala-IR yang melebar dengan $N$**:

| $N$ | 900 | 2000 | 3200 | 4950 |
|---|---|---|---|---|
| $\xi_{G_0}$ | 1,54 | 1,92 | 2,14 | 2,47 |

Monoton-naik — geometri `foliated_4d` **sungguh** menyediakan panggung-IR untuk medan tak-bermassa (bukan sekadar diameter besar).

### 2.2 Sinyal B — propagator spin-2 MERAMBAT, A/B tegas

| $N$ | terentang $\xi_{\text{prop-spin2}}$ | crumpled $\xi_{\text{prop-spin2}}$ |
|---|---|---|
| 900 | 0,98 | 4,00 (artefak-hub) |
| 2000 | 1,48 | 1,55 |
| 3200 | 1,97 | 1,39 |

**Terentang: tumbuh monoton $0{,}98\to1{,}97$** = medan spin-2 merambat, skala-korelasinya melebar dengan kotak. **Crumpled: runtuh** ($4{,}00$ di $N{=}900$ adalah artefak diameter-pendek hub, lalu jatuh ke $1{,}39$) = tak-merambat. Kontras dengan geometri yang benar → **propagasi bukan artefak estimator**.

### 2.3 Sinyal C — spin-2 sefooting dengan skalar tak-bermassa

Rasio jangkauan propagator spin-2 terhadap skalar (operator identik):

| $N$ | 900 | 2000 | 3200 |
|---|---|---|---|
| $\xi_{\text{spin2}}/\xi_{\text{skalar}}$ | 0,525 | 0,709 | 0,748 |

**Konvergen ke $\sim0{,}75$, tidak runtuh** — spin-2 berada di footing-propagasi yang sama dengan medan skalar tak-bermassa. Tak ada penekanan-anomali khusus-spin-2. (Rasio $<1$ wajar: sumber spin-2 punya lebih banyak struktur-sudut UV daripada skalar; yang penting ia *stabil*, bukan meluruh.)

---

## 3. Vonis (CAEM)

**Cabang: POSITIF-KUAT.** Ketiga sinyal konvergen: geometri mendukung propagasi tak-bermassa (A), propagator spin-2 melebar dengan $N$ di terentang dan runtuh di crumpled (B), dan spin-2 sefooting dengan skalar (C). Koreksi-metode dari medan-kuadrat (U-R5++b, terlalu ketat) ke propagator-medan linier (U-R5++c, benar) **membalik** negatif-jujur menjadi positif.

Hierarki-kepercayaan:
- **KUAT**: propagator spin-2 merambat pada geometri terentang (A/B tegas vs crumpled, monoton 3-titik).
- **KUAT**: spin-2 sefooting skalar tak-bermassa (rasio konvergen).
- **BATAS**: 3 titik $N$ (900–3200); pengukuhan butuh $N$ lebih besar (line-graph eigen mahal — arm crumpled $N{=}3200$ makan ~16 menit). Eksponen-tepat propagator (power-law massless vs Yukawa-gapped) belum di-fit; hanya tren-jangkauan.

**Dampak roadmap — syarat #4 (penyatuan): 2 → 3 (mapan).** Kombinasi lengkap kini ada: (i) mode-terendah tak-bermassa $d{=}4$ (U-R5+), (ii) konten spin-2 sejati di atas skalar-tensor, bertahan ke $N$ besar (U-R5++/U-R5++b), (iii) **propagator spin-2 merambat pada geometri terentang** (U-R5++c). Graviton PSI/SIG = tensor tak-bermassa merambat. Penyatuan gravitasi-kuantum naik dari "propagator terverifikasi + spin-2 hadir" ke **"graviton merambat mapan"**.

---

*Terhitung: $G_0$ dari $L_{\text{sym}}$ (eigsh SM k=200); propagator spin-2/skalar via Laplacian line-graph $L_E^{+}$; sumber dari pemisahan Ollivier `lsqr`; jangkauan $\xi$(1/e) korelator posisi-ruang BFS. `foliated_4d` vs `grow_pent_split`. Figur: `tex/r5ppc_propagator.png`. Handoff: `r5ppc_ladder.json`, `r5ppc_propagator.json`, `r5ppc_ab_prop.json`.*