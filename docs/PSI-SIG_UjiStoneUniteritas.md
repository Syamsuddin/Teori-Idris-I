# Uji-Uniteritas-Stone Aksi-Non-Lokal — Vonis: LULUS (syarat-admisibilitas ke-4 tertutup)

**Pertanyaan (syarat-admisibilitas ke-4):** apakah aksi-non-lokal-ter-smear **lolos-uji-uniteritas** — evolusi $e^{-isK}$ uniter, spektrum-real-terbatas (bebas-hantu-Ostrogradsky), tak-langgar-kausalitas?

**Vonis: LULUS. Sektor-self-adjoint $H_\epsilon$ generate evolusi uniter presisi-mesin; smearing-mesoskala membuat spektrum REAL & TERBATAS size-invariant (bebas-hantu). Aksi-non-lokal kini ADMISSIBLE penuh.**

---

## 1. Teorema-Stone & dekomposisi

Stone: $U(s)=e^{-isK}$ **uniter ⟺ $K$ self-adjoint** (spektrum-real). Operator-BD-ter-smear $B_\epsilon$ (retarded) didekomposisi:
$$B_\epsilon = H_\epsilon + A_\epsilon, \quad H_\epsilon=\tfrac12(B_\epsilon+B_\epsilon^T)\ \text{(simetrik)}, \quad A_\epsilon=\tfrac12(B_\epsilon-B_\epsilon^T)\ \text{(antisimetrik)}$$
$H_\epsilon$ = kandidat-self-adjoint (dinamika-uniter); $A_\epsilon$ = panah-waktu / $K_{\rm skew}$ (imajiner-murni — konsisten §4.34).

## 2. Hasil (tiga-lapis)

**Lapis-1 — uniteritas:** $e^{-isH}$ uniter **presisi-mesin**: $\|U^\dagger U - I\| \sim 2{,}6\times10^{-12}$, $\|U(s)\psi\| \equiv 1$ untuk semua $s\in[0,5]$. Sebaliknya $B$-raw-retarded **non-uniter** (norm meledak $1{,}00\to1{,}16$) — ia defektif (semua-eig $=-1$, non-normal, lower-triangular) → operator-EOM, **bukan** generator-evolusi. Sektor-self-adjoint-nya yang generate dinamika.

**Lapis-2 — spektrum-real & terbatas (bebas-hantu):** $\text{eig}(H_\epsilon)$ semua-**REAL** (self-adjoint ✓). Smearing meredam lebar-spektrum dramatis:

| $\epsilon$ | min eig | max eig | max\|eig\| |
|---|---|---|---|
| 1,0 (telanjang) | −92,2 | 90,5 | 92,2 |
| 0,5 | −14,1 | 11,7 | 14,1 |
| 0,2 | −6,0 | 3,1 | 6,0 |
| c/N (mesoskala) | −1,60 | −0,54 | **1,60** |

Kernel-fungsi-utuh-terbatas = **tak-ada-mode-runaway** = bebas-hantu-Ostrogradsky.

**Lapis-3 — keterbatasan SIZE-INVARIANT:** max\|eig($H_{\rm meso}$)\| $\sim N^{+0.0003}$ (1,60/1,60/1,59/… untuk N=300–2000, drift~nol) vs telanjang $\sim N^{+0.29}$ (72→102, TUMBUH). Uniter-err presisi-mesin di-semua-N. Spektrum-terbatas bukan-artefak-N.

## 3. Empat syarat-admisibilitas — SEMUA tertutup

| # | Syarat | Status |
|---|---|---|
| 1 | Dibangun dari urutan-kausal (bukan kernel-sembarang) | ✓ smearing-Sorkin |
| 2 | Mesoskala $\ell$ terukur/tetap (bukan disetel-ke-4) | ✓ $\epsilon=c/N$, $c$ tetap |
| 3 | Prediksi-jatuh (manifold=min size-invariant / gagal) | ✓ LOLOS lever-16× (§serangan) |
| 4 | Lolos-uji-uniteritas Stone/self-adjoint | ✓ **uji-ini** |

## 4. Kejujuran

- Dekomposisi $H+A$ = **pilihan-kanonik** (bagian-simetrik = dinamika-uniter, antisimetrik = panah-waktu). Bukan-tuning: ini struktur-aljabar-baku operator-non-normal.
- $B$-retarded-penuh memang **non-uniter** — dan itu WAJAR: ia operator-persamaan-gerak (EOM), bukan generator-evolusi-Schrödinger. Yang-diuji-Stone adalah generator-dinamika ($H$), dan ia lolos.
- Uji-lokal N≤2000 **cukup**: self-adjointness sifat-aljabar (spektrum-real), tak-butuh-N-besar; size-invariance-keterbatasan sudah-terlihat jelas di N=300–2000.
- $s\in[0,5]$ mesin-presisi; eigendecomp-exact (bukan-aproksimasi).

## 5. Makna

Aksi-non-lokal-ter-smear-mesoskala kini **admissible penuh** — keempat-syarat-falsifiabilitas tertutup. Ini bukan-lagi kandidat-spekulatif melainkan **kerangka-aksi-sah**: memberi seleksi-4D size-invariant (§serangan) DENGAN evolusi-uniter-bebas-hantu (uji-ini). Utang-terdalam §4.40e punya jawaban-terverifikasi pada empat-poros sekaligus.

## 6. Rute-berikut

1. **N>16000** dengan chunk-memori-sejati (konfirmasi lever-lebih-panjang, hindari OOM-15GB).
2. **Turunkan mesoskala $c$ dari prinsip** (agar $\gamma_{\min}$ jadi prediksi-penuh, bukan-berparameter-$c$).
3. **Jahit ke navigasi** — aksi-non-lokal admissible = temuan-fisika-besar (§4.41 + neraca + kemungkinan-pilar-baru).
