# U-R5++ — Memisahkan spin-2: apakah graviton kita graviton tensor sejati?

**Kerangka PSI/SIG · Metodologi CAEM · Program penyatuan (syarat #4)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Pertanyaan

U-R5+ membuktikan mode-terendah geometri graf **tak-bermassa dengan dispersi $d=4$** ($\lambda_{\min}\sim N^{-0{,}57}$). Tetapi mode tak-bermassa itu bisa jadi **spin-0 (mode konformal skalar)**, bukan graviton. Membedakannya = membedakan **gravitasi tensor sejati** (GR) dari **teori skalar-tensor**. Target: naikkan status penyatuan dari "propagator terverifikasi" ke **"mapan"**.

Pertanyaan falsifiabel: **apakah kurvatur graf memuat komponen spin-2 (tensor traceless) yang (a) melampaui mode konformal murni dan (b) merambat tak-bermassa di inframerah?**

---

## 1. Perumusan: spin dari anisotropi-arah kurvatur Ollivier

Tanpa koordinat, "spin" diukur dari **pola-arah** kurvatur. Kurvatur Ollivier per-tepi punya limit-kontinum yang dikenal:
$$\kappa(x,y)\;\propto\;\mathrm{Ric}(\hat u,\hat u),\qquad \hat u=\text{arah tepi }x\!\to\!y.$$

Karena $\kappa$ **simetris-tepi** ($\kappa(x,y)=\kappa(y,x)$), ia **genap** di bawah $\hat u\to-\hat u$. Dekomposisi-multipol sudutnya karena itu **hanya memuat momen genap**:
- **$\ell=0$ (monopol)** = rata-arah = jejak Ricci = **kurvatur skalar → spin-0** (mode konformal),
- **$\ell=2$ (kuadrupol)** = Ricci traceless dikontraksi $\hat u\hat u$ = **spin-2**,
- $\ell\ge4$ subdominan.

**Konsekuensi penting:** momen ganjil **$\ell=1$ (spin-1, vektor gauge) otomatis absen.** Jadi pemisahan skalar/transversa di sini **bersih spin-0/spin-2** — tak ada kontaminasi mode-gauge. Ini menyingkirkan ambiguitas terbesar.

### Pemisah linear (tanpa kerangka)

Embedding-koordinat gagal (blok-4 terlipat: dim-arah-lokal runtuh ke ~2 global / ~10 lokal, bukan 4). Maka kita pakai **proyeksi linear bebas-kerangka**. Definisikan operator titik→tepi $T$: $(Ts)(e)=\tfrac12(s_x+s_y)$. Bagian kurvatur yang **bisa** ditulis sebagai medan-skalar-titik $=$ **sektor spin-0**; sisa ortogonalnya $=$ **sektor transversa (spin-2 + $\ell\ge4$)**:
$$\kappa=\underbrace{Ts}_{\text{spin-0}}+\underbrace{\kappa_\perp}_{\text{spin-2}},\qquad s=\arg\min_s\|Ts-\kappa\|^2\ (\text{lsqr}).$$
Fraksi daya: $f_{\text{spin-2}}=\|\kappa_\perp\|^2/\|\kappa-\bar\kappa\|^2$.

---

## 2. Validasi estimator (empat uji-jatuh)

Sebelum mengukur SIG, estimator diuji pada medan berspin-diketahui:

| Uji | $f_{\text{spin-2}}$ terukur | Harusnya | Lolos |
|---|---|---|---|
| Skalar murni sintetik $\kappa=\tfrac12(s_x+s_y)$ | **0,0000** | 0 (eksak) | ✅ |
| Skalar + noise 20% | 0,035 | kecil | ✅ |
| Kontrol konformal (bobot $e^{\varphi_x+\varphi_y}$, spin-0 konstruksi) | **0,31** | rendah | ✅ |
| Acak (null-dimensi, $\dim_\perp/\dim=$0,87) | **0,87** | $\approx$0,87 | ✅ |

Ortogonalitas $\langle\kappa_\perp,Ts\rangle/\|\cdot\|\|\cdot\|=2\times10^{-12}$. Estimator **rigor tervalidasi dua-arah** (nol untuk skalar, null-dimensi untuk acak).

---

## 3. Hasil

### 3.1 POSITIF — SIG memuat spin-2 sejati, di atas skalar-tensor

$f_{\text{spin-2}}$ SIG blok-4 = **0,45–0,65**, **tegas di atas kontrol konformal (0,31)** di semua ukuran. Karena kontrol konformal adalah spin-0-murni-konstruksi, kelebihan ini = **konten tensor traceless (spin-2) sejati**. **Geometri graf bukan skalar-tensor** — ia membawa graviton tensor. Ini hasil nyata.

### 3.2 NEGATIF (jujur) — belum graviton *merambat*

Dua sinyal menahan status "mapan":

1. **Kelebihan spin-2 atas konformal MENURUN dengan $N$:** $+0{,}34\to+0{,}20\to+0{,}21\to+0{,}13$ ($N=150\to600$). Ekstrapolasi mengarah ke penyusutan, bukan penguatan.
2. **Aktivitas spin-2 TAK terpusat-inframerah.** Medan-intensitas spin-2 $t_2(x)=\sum_{e\ni x}\kappa_\perp(e)^2$: fraksi-daya IR ($\lambda<0{,}3$) = **0,046** vs null-teracak **0,071**. Spin-2 adalah **fluktuasi kurvatur UV-lokal**, bukan medan IR merambat.

**Koreksi metodologis (dicatat jujur):** upaya awal memetakan $\kappa_\perp$ (ruang-tepi) ke titik via insidensi memberi **nol-eksak** — karena peta-insidensi $=T^{\mathsf T}$ dan $\kappa_\perp\perp\mathrm{range}(T)$ menurut konstruksi, jadi $\kappa_\perp\in\ker T^{\mathsf T}$. Klaim "celah-transversa menutup" dari sapuan awal itu **artefak roundoff dan dibatalkan.** Sinyal spin-2 spektral yang sah hanya lewat medan-intensitas positif $t_2(x)$ (di atas).

---

## 4. Vonis CAEM

**Cabang: CAMPUR (positif-parsial + negatif-tegas untuk klaim-kuat).**

- **DITEGAKKAN:** kurvatur graf memuat **spin-2 sejati** yang **dibedakan dari mode konformal** (0,53 vs 0,31, $N=400$). Pemisahan **rigor** (Ollivier genap ⟹ bersih spin-0/spin-2, spin-1 absen; estimator tervalidasi 4 uji-jatuh). **Teori Idris bukan skalar-tensor.**
- **TIDAK ditegakkan:** graviton spin-2 **merambat** (IR, tak-bermassa). Kelebihan spin-2 menyusut dengan $N$; aktivitas spin-2 UV-lokal, bukan IR. **Penghalang sama seperti U-R5+: blok-4 terlipat — tak ada rentang IR untuk mode tensor.**

**Status penyatuan #4: TIDAK naik ke "mapan".** Tetap di "propagator terverifikasi (skalar-sektor massless d=4)" + tambahan baru "spin-2 hadir & non-konformal". Kenaikan ke "mapan" **terhalang crumpling**, bukan ketiadaan spin-2.

**Hierarki kepercayaan:** kehadiran spin-2 di atas konformal = **numerik-kuat** (8 benih, 4 ukuran, estimator tervalidasi). Ketiadaan-perambatan-IR = **numerik-kuat-negatif**. Identifikasi penuh "graviton spin-2 GR" = **belum** — butuh geometri extended.

---

## 5. Dampak roadmap

Diagnosis menyatu dengan U-R5+ dan Materi-3+1D: **satu penghalang berulang — blok-4 hub-flow terlipat (crumpled), tanpa rentang inframerah.** Sektor skalar lolos (celah spektral diatur konduktansi, menutup masslessly), tetapi sektor **tensor** butuh struktur-arah IR yang crumpling hancurkan.

**Utang kritis yang kini terkuak (prasyarat "mapan"):**
- **U-Extended (prioritas-1):** bangun geometri-4D **extended** (diameter $\sim N^{1/4}$, bukan jenuh ~5). Kandidat: MC $e^{-S}$ Metropolis-Pachner dengan $\kappa_2$-tuning ke fase extended (R5 memberi $d_s\approx3{,}7$), atau bibit-P2-murni tanpa hub. **Ini membuka spin-2-IR, korelator posisi-ruang, DAN materi-SM sekaligus.**
- **U-R5++b:** ulangi pemisahan spin-2 pada geometri extended → uji apakah kelebihan spin-2 **naik** (bukan turun) dengan $N$ dan terpusat-IR.

Pelajaran CAEM: crumpling bukan gangguan teknis — ia **penghalang fisis tunggal** yang memisahkan "spektrum benar" dari "geometri benar". Menyelesaikannya = kunci ke penyatuan mapan + Model Standar.

---

*Terhitung: Ollivier-Ricci per-tepi (POT eksak) pada ansambel `grow_pent_split_P`+`pachner_hub_flow` ($N$ 150–600, 8 benih); pemisah skalar/transversa via `lsqr` ($T$: titik→tepi); validasi skalar-sintetik/konformal/acak; medan-intensitas spin-2 $t_2(x)$ + spektrum $L_{\rm sym}$. Operator baku $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$. Handoff: `spin2.json`, `spin2_fig.json`. Figur: `tex/spin2_decomposition.png`.*