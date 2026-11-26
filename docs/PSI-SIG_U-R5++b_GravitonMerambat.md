# U-R5++b — Graviton merambat: spin-2 pada geometri terentang

**Kerangka PSI/SIG · Metodologi CAEM · Program penyatuan (syarat #4)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Pertanyaan dan prasyarat

U-R5++ menemukan bahwa geometri graf blok-4 memuat **spin-2 sejati** (fraksi tensor traceless $f_{\text{spin-2}}=0{,}53$ di atas kontrol konformal $0{,}31$), **tetapi** dengan dua batas jujur yang menahan status "mapan":

1. **Kelebihan spin-2 atas konformal MELURUH dengan $N$**: $+0{,}34\to+0{,}20\to+0{,}21\to+0{,}13$ ($N=150\to600$) — ekstrapolasi menuju nol.
2. **Aktivitas spin-2 UV-lokal, bukan IR**: fraksi-daya IR $0{,}046$ vs null-teracak $0{,}071$ — di *bawah* null.

Diagnosis U-R5++ adalah **crumpling**: blok-4 mentah punya diameter jenuh $\sim5$ dan hub-raksasa, sehingga tak ada ruang-inframerah untuk medan-tensor merambat. U-Extended kemudian **memecah crumpling** lewat foliasi-kausal (`foliated_4d`): fase-terentang diameter $\sim N^{1/4}$, IR terbuka $12\times$. Prinsip lintas-fase yang kita tegakkan (mem: fisika-tensor/materi butuh geometri **terentang**) memprediksi spin-2 kini membaik.

**Pertanyaan falsifiabel U-R5++b:** pada geometri terentang, apakah (a) kelebihan spin-2 berhenti meluruh dengan $N$, dan (b) spin-2 kini merambat di inframerah (panjang-korelasi melebar dengan ukuran)?

---

## 1. Metode

- **Estimator spin-2** (identik U-R5++): kurvatur Ollivier-Ricci per-tepi $\kappa(e)$ (transpor-optimal eksak, POT `ot.emd2`), lalu pisah bagian spin-0 (proyeksi ke ruang $\tfrac12(s_x+s_y)$ via `lsqr`) dari sisa spin-2 $\kappa_\perp$. $f_{\text{spin-2}}=\|\kappa_\perp\|^2/\|\kappa-\bar\kappa\|^2$. **Tervalidasi dua-arah**: skalar-murni sintetik $f=0{,}0000$ (ortho $2\times10^{-11}$); acak-murni $f=0{,}856\approx\dim_\perp/\dim$.
- **Kontrol konformal FISIS**: bobot-tepi $e^{\varphi_x+\varphi_y}$ ($\varphi$ mulus via difusi), lalu **hitung-ulang Ollivier** — baseline spin-0-fisis $\approx0{,}18$–$0{,}19$.
- **A/B**: geometri **terentang** (`foliated_4d`, spatial poisson) vs **crumpled** (`grow_pent_split` blok-4), estimator + kontrol identik, $N$ dicocokkan.
- **Uji propagasi**: panjang-korelasi $\xi$ dari korelator posisi-ruang $C(d)=\langle t_2(x)t_2(y)\rangle$ ($t_2(x)=\sum_{e\ni x}\kappa_\perp^2$, jarak-graf BFS), plus diameter-graf, vs $N$.

---

## 2. Hasil

### 2.1 POSITIF-KUAT — kelebihan spin-2 berhenti meluruh (Sinyal 1)

A/B langsung, estimator identik, $N=450\to3200$:

| $N$ | crumpled blok-4 | terentang foliated_4d |
|---|---|---|
| 450 | $-0{,}028$ | $+0{,}534$ |
| 900 | $-0{,}044$ | $+0{,}487$ |
| 2000 | $-0{,}062$ | $+0{,}490$ |
| 3200 | $-0{,}070$ | $+0{,}472$ |

Pada geometri terentang, kelebihan spin-2 **stabil di $\sim+0{,}49$** tanpa peluruhan — kontras tajam dengan U-R5++ dulu ($+0{,}34\to+0{,}13$ meluruh) **dan** dengan crumpled-kontrol di sesi ini (melayang negatif). **Peluruhan yang menahan status "mapan" di U-R5++ adalah artefak crumpling; ia hilang di fase-terentang.** Konten graviton-tensor bertahan ke $N$ besar.

### 2.2 NEGATIF (jujur) — propagasi tak-bermassa belum mapan (Sinyal 2)

Diameter-graf **tumbuh** di lengan terentang ($10\to13\to14$) vs jenuh di crumpled ($\sim5$) — ruang-IR memang tersedia. **Tetapi** panjang-korelasi intensitas-spin-2 **tetap $\xi\approx1{,}8$**, tak melebar dengan $N$ (terentang $1{,}74\to1{,}83$; crumpled $1{,}63$). Medan-tensor tetap pendek-jangkauan.

Dua estimator-IR eigenbasis **tak sepakat** (fraksi-rank rasio-null: crumpled $1{,}08$, terentang $1{,}63$; sentroid-spektral rasio-null: crumpled $0{,}52$, terentang $0{,}99$) — ketaksepakatan itu sendiri temuan: hub crumpled mencemari proyeksi eigenbasis. Uji posisi-ruang ($\xi$) menghindari kontaminasi itu dan memberi vonis bersih: **belum merambat**.

**Catatan konservatif:** $t_2=\kappa_\perp^2$ adalah medan **kuadrat**; korelator-terhubungnya meluruh jauh lebih cepat dari propagator-medan itu sendiri — jadi ini probe-propagasi yang (bisa jadi terlalu) ketat. Uji propagator-medan langsung = utang lanjutan U-R5++c.

---

## 3. Vonis (CAEM)

**Cabang: POSITIF-parsial (naik dari U-R5++, belum tuntas).** Satu dari dua batas U-R5++ **teratasi tegas** (peluruhan-$N$ → stabilitas-$N$); satu **bertahan** (propagasi). Hierarki-kepercayaan:

- **KUAT**: konten spin-2 sejati bertahan ke $N$ besar pada geometri terentang (A/B robust, $+0{,}49$ vs $\approx0$, estimator tervalidasi dua-arah).
- **DEMONSTRATIF**: ruang-IR tersedia (diameter tumbuh $N^{1/4}$).
- **NEGATIF-jujur**: propagasi tak-bermassa belum terbukti ($\xi$ tetap) — tapi via probe-kuadrat yang konservatif.

**Dampak roadmap — syarat #4 (penyatuan):** tetap **2** (sebagian). Yang berubah: hambatan "spin-2 menyusut" — alasan utama #4 belum naik — **tersingkir**. Gate ke level-3 kini satu variabel: propagator-medan spin-2 (bukan intensitas-kuadrat) pada geometri terentang $N$ besar = **U-R5++c**.

---

*Terhitung: `foliated_4d` (U-Extended) vs `grow_pent_split` (blok-4); `ollivier_ricci` (POT eksak); estimator spin-2 `lsqr`-split + kontrol konformal bobot-tepi; $\xi$/diameter via BFS. Figur: `tex/r5ppb_spin2.png`. Handoff: `r5ppb_all.json` (ab, ir_ab, centroid, corr, xi).*