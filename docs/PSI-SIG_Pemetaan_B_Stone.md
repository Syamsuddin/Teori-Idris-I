# Pemetaan Peluang-LANGSUNG B — $e^{-itL_{\rm sym}}$ uniter ← Teorema Stone
### Fondasi seluruh dinamika-kuantum: paralel-persis eigenvalue-nyata

*Menindaklanjuti Audit-Penjangkaran-Teorema (Tier-1, butir-B). Analog-persis butir-A: sebuah sifat
yang dipakai-operasional lintas-bab ("$e^{-itL}$ uniter $10^{-15}$", §4.11) diangkat dari
"fakta-numerik" menjadi "niscaya-teorema". Semua langkah diverifikasi numerik dari graf-nyata.*

---

## 1. Status kini & mengapa B prioritas

Di §4.11 (anchor [U2.5]) dan sepanjang R4a–R4c, uniteritas $e^{-itL_{\rm sym}}$ dilaporkan sebagai
**observasi-numerik**: "$|U^\dagger U-I|=10^{-15}$". Angka-ini kemudian menjadi **premis-diam** dari
seluruh-ranah-kuantum:

| Hilir | Klaim-fisis | Ketergantungan pada uniteritas |
|---|---|---|
| §4.11 [U2.5] | "evolusi kuantum sejati" | $e^{-itL}$ uniter |
| §4.13 (R4a) | revival-Loschmidt, penyebaran-balistik | evolusi norm-terjaga |
| §4.28 (τ vs s) | evolusi-uniter melestarikan $S_{\rm vN}$ eksak | $\Delta S=0$ hanya bila uniter |
| §4.29 (Bell) | evolusi-uniter di graf-Bell | probabilitas-kekal |
| §4.33 (dualisme) | CTQW celah-ganda, norm-terjaga $10^{-5}$ | uniteritas CTQW |

Menjangkarnya dengan **Teorema Stone** mengubah semua-hilir dari "bergantung-observasi" menjadi
"niscaya" — persis seperti butir-A untuk spektrum-real.

---

## 2. Lema-inti (bukti-ketat)

> **Lema-B (uniteritas evolusi — Teorema Stone, versi-hingga).** Karena $L_{\rm sym}=L_{\rm sym}^\dagger$
> (Lema-1, §3.2b), operator evolusi $U(t)=e^{-itL_{\rm sym}}$ bersifat **uniter untuk setiap $t$**,
> dan $\{U(t)\}_{t\in\mathbb{R}}$ membentuk **grup-satu-parameter kuat-kontinu** dengan generator-
> self-adjoint $L_{\rm sym}$.

**Bukti (dimensi-hingga, tanpa celah).** Teorema-Spektral (Lema-1) memberi $L_{\rm sym}=S\Lambda S^\dagger$
dengan $S$ ortogonal/uniter dan $\Lambda=\mathrm{diag}(\lambda_k)$, $\lambda_k\in\mathbb{R}$. Maka
$$
U(t)=e^{-itL_{\rm sym}}=S\,e^{-it\Lambda}\,S^\dagger,\qquad
U(t)^\dagger U(t)=S\,e^{+it\Lambda}e^{-it\Lambda}\,S^\dagger=S\,I\,S^\dagger=I ,
$$
karena $|e^{-it\lambda_k}|=1$ untuk $\lambda_k$ **real**. Sifat-grup: $U(s)U(t)=S e^{-i(s+t)\Lambda}S^\dagger=U(s{+}t)$,
$U(0)=I$; kuat-kontinu karena $t\mapsto e^{-it\lambda_k}$ kontinu. Generator: $\left.\tfrac{d}{dt}U(t)\right|_{0}=-iL_{\rm sym}$,
self-adjoint. $\square$

**Titik-krusial:** langkah "$|e^{-it\lambda_k}|=1$" **runtuh** bila $\lambda_k\notin\mathbb{R}$
(operator non-Hermitian → $\lambda_k$ kompleks → $|e^{-it\lambda_k}|=e^{t\,\mathrm{Im}\,\lambda_k}\ne1$
→ norma meledak/luruh). Jadi Lema-B adalah **anak-kandung Lema-1**: uniteritas *mewarisi*
Hermiticity, persis seperti spektrum-real. Menjangkar B tak-menambah-asumsi.

---

## 3. Verifikasi numerik (dari graf-nyata)

**(a) Uniteritas eksak $\forall t$.** Empat kelas-graf, $t\le50$:

| graf | $\|L-L^\top\|$ | $\max_t\|U^\dagger U-I\|$ |
|---|---|---|
| $C_8$ | 0 | $6\times10^{-15}$ |
| ER ($N{=}30$) | 0 | $5\times10^{-15}$ |
| 4-torus $L{=}3$ | 0 | $3\times10^{-14}$ |
| $K_6$ | 0 | $1\times10^{-14}$ |

**(b) Grup-satu-parameter.** 4-torus $L{=}3$: $\|U(s)U(t)-U(s{+}t)\|=5\times10^{-15}$; $\|U(0)-I\|=0$.

**(c) Norma-kekal (probabilitas-total 1).** $\|\psi(t)\|^2=1{,}0000000000$ pada $t=0,1,5,20$.

**(d) Kontras non-Hermitian (mengapa Hermiticity krusial).** Operator-berarah (analog sektor-
Lorentzian §4.28) memberi $\|U^\dagger U-I\|=0{,}14$ ($t{=}1$) hingga $9{,}96$ ($t{=}5$); norma-$\psi$
meledak $1{,}00\to1{,}74$ — **probabilitas-bocor**. Ini membuktikan uniteritas **bukan** kebetulan
melainkan konsekuensi-langsung Hermiticity.

**(e) Rambatan R4a — revival-Loschmidt = tanda-uniteritas tak-tertiru-difusi.** Keadaan-awal
terlokalisir (superposisi 16 mode) pada $C_{30}$: fidelitas-uniter $L_Q(t)$ jatuh ke $\sim0$ lalu
**bangkit** berulang (4 revival, rentang $[0,1]$); analog-klasik-difusi $L_C(t)$ luruh-monoton
$1{,}00\to0{,}045$. Revival hanya mungkin karena spektrum-real memberi fase-murni $e^{-it\lambda_k}$
yang quasi-periodik — **dijamin Stone**.

---

## 4. Pemetaan-rambatan: satu-teorema → seluruh-ranah-kuantum

```
Lema-1 (Hermitian) ──Stone──▶ U(t) uniter EKSAK ∀t ──▶ evolusi-kuantum tipe-Schrödinger
                                        │
              ┌─────────────────────────┼──────────────────────────┐
   norma-probabilitas          revival-Loschmidt (R4a)      spektrum-real → fase-murni
     kekal (§4.29,§4.33)         tak-tertiru-difusi          (kontras: non-Herm bocor)
```

- **R4a (§4.13):** penyebaran-balistik + revival — keduanya menuntut evolusi norm-terjaga; Stone menjamin.
- **§4.28 (τ vs s):** "evolusi-uniter melestarikan $S_{\rm vN}$ eksak $10^{-15}$" — kesetaraan-ini **butuh** $U$ uniter (jejak-terjaga von-Neumann). Menjangkar B menutup-hulu argumen $\tau\ne s$.
- **§4.29 (Bell) & §4.33 (dualisme):** CTQW di graf-Bell/celah-ganda berpijak pada probabilitas-kekal; uniteritas-Stone adalah premisnya.

**Kejujuran-batas (penting):** Stone menjangkar **sektor-Euclidean** (operator simetris). Program-
Lorentzian penuh (arah-waktu, §4.28 $K_{\rm skew}$) memakai operator **tak-simetris** — di sana
Stone-baku tak-berlaku dan diperlukan teori grup-semigrup/pseudospektrum. Ini **batas-yang-sama**
dengan Lema-1: menjangkar B memperkuat dinamika-uniter Euclidean (R4a–c), bukan menyelesaikan
penyeberangan-Lorentzian. Konsisten dengan §6.4 (kemunculan-bersama, bukan penyatuan).

---

## 5. Naskah siap-jahit — §3.2c (butir-2 dari lima)

> **Lema 4 (uniteritas evolusi — Stone).** Karena $L_{\rm sym}$ Hermitian (Lema-1), $U(t)=e^{-itL_{\rm sym}}=S\,e^{-it\Lambda}\,S^\dagger$
> memenuhi $U(t)^\dagger U(t)=I$ untuk setiap $t$ (sebab $|e^{-it\lambda_k}|=1$, $\lambda_k\in\mathbb{R}$),
> dan $\{U(t)\}$ adalah grup-satu-parameter kuat-kontinu bergenerator-self-adjoint $L_{\rm sym}$.
> *Konsekuensi:* evolusi-kuantum tipe-Schrödinger sejati — norma-probabilitas kekal, revival-Loschmidt
> (§4.13), pelestarian-$S_{\rm vN}$ (§4.28) — semuanya niscaya, bukan observasi-numerik. *Batas:*
> berlaku sektor-Euclidean (operator simetris); program-Lorentzian ($K_{\rm skew}$ tak-simetris)
> di luar jangkauan Stone-baku.

**Sitasi-titik yang perlu ditambah:** §4.11 anchor ("…uniter **[Lema-4]**…"), §4.13/R4a,
§4.28 (τ vs s), §4.29/§4.33 (CTQW).

---

## 6. Ringkasan

- **Lema-B terbukti-ketat** (satu-baris dari dekomposisi-spektral) — anak-kandung Teorema-Spektral (Lema-1), tanpa asumsi-baru.
- **Kontras non-Hermitian** menegaskan Hermiticity krusial: norma-bocor bila $\lambda$ kompleks.
- **Rambatan** menjangkau seluruh-ranah-kuantum (R4a, §4.28, §4.29, §4.33) lewat satu-teorema.
- **Kejujuran-batas** identik Lema-1: sektor-Euclidean saja; Lorentzian ($K_{\rm skew}$) tetap terbuka — sejalan §6.4.
- Naskah §3.2c butir-2/5 siap-jahit; tersisa 3-butir (Tsirelson, Sylvester, Fadell–Neuwirth).

*Diverifikasi numerik dari graf-nyata (4 kelas + grup + norma + kontras + revival). Bagian program CAEM — penjangkaran-fondasi (Protokol Status-Derivasi, tag naik T3→T1 untuk uniteritas-Euclidean).*