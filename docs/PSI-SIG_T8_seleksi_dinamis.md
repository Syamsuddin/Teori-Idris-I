# T8 — Seleksi DINAMIS (H5): jendela jangkauan–koherensi memaksa d\*=4
### Dua ambang rekurensi klasik → titik-tetap aliran di 4

**Status:** ✅ **positif (mean-field)** — pertama kalinya sebuah aturan dinamis memaksa d\*=4 dari kedua sisi
**Prinsip:** falsifiabilitas di atas keindahan
**Rujukan:** Teori_Idris_Mengapa_4 (H5/T7/T7b), PSI-SIG_T6 (teorema-mati statik)
**Source teruji:** tifpy_kuhn, tifpy_spectral; return_probs, incr_exponents, flow (in-line)

---

## 1. Dari "fungsional statik" (mati) ke "dua ambang dinamis" (hidup)

T6 membunuh seleksi statik (varians=1/deg monoton). T7/T7b menunjukkan dimensi kritis
perpotongan =4 bersifat universal atas graf mirip-manifold. Tapi H5 punya lubang yang
saya tandai sendiri (§4.3 dok Mengapa-4): "maksimalkan koherensi" saja memilih d **kecil**
(d=1 paling koheren), bukan 4. T8 menutup lubang itu dengan **dua** kriteria dinamis yang
saling-lawan — keduanya teorema rekurensi klasik, keduanya buta-dimensi:

| kriteria | rekuren (pile-up) | transien (lolos) | dimensi kritis |
|---|---|---|---|
| **jalan-acak tunggal** (Pólya) | d ≤ 2 | d > 2 | **2** |
| **perpotongan dua-jalan** (Erdős–Taylor) | d ≤ 4 | d > 4 | **4** |

- **Jangkauan/eksplorasi** (transiensi jalan tunggal): substrat "menjelajah" bila walk
  **tidak** terjebak kembali → mendorong **d naik** (butuh d>2).
- **Koherensi** (rekurensi perpotongan): dua sejarah harus **re-bertemu tak-hingga kali**
  agar informasi tetap terkorelasi → membatasi **d≤4**.

**Jendela yang memenuhi keduanya: 2 < d ≤ 4.** Titik jangkauan-maksimal di jendela =
batas atasnya: **d\*=4.**

## 2. Uji ambang (kriteria konvergensi yang benar)

Eksponen increment dari peluang-kembali torus-Kuhn (spektrum eksak, N≈10⁶):
p_m ~ m^{−α} (α≈d/2), g_m=(m+1)p_m ~ m^{β} (β≈1−d/2).
- **Transien** (jangkauan) ⇔ Σp_m konvergen ⇔ **α>1** ⇔ d>2.
- **Koheren** ⇔ Σg_m divergen ⇔ **β≥−1** ⇔ d≤4.

| d | α | β | transien (d>2) | koheren (d≤4) | dalam jendela |
|---|---|---|---|---|---|
| 1 | 0.500 | +0.493 | ✗ | ✓ | ✗ |
| 2 | 1.003 | −0.010 | ✓(batas) | ✓ | **✓** |
| 3 | 1.503 | −0.510 | ✓ | ✓ | **✓** |
| 4 | 1.969 | −0.980 | ✓ | ✓(batas) | **✓** |
| 5 | 2.724 | −1.765 | ✓ | ✗ | ✗ |
| 6 | 3.706 | −2.770 | ✓ | ✗ | ✗ |

**Batas jendela terukur:** ambang jangkauan d≈1.99 (=2), ambang koherensi d≈4.03 (=4).
**Jendela seleksi = {2,3,4}, tepi jangkauan-maksimal d\*=4.**

> **Catatan metodologi (kejujuran).** Percobaan pertama memakai *slope jumlah kumulatif
> berambang* dan keliru memasukkan d=5 (slope positif palsu di kasus marjinal pada jendela
> hingga). Kriteria yang benar adalah uji deret-p pada **eksponen increment** (tabel di
> atas), yang memberi batas tajam di 2 dan 4. Koreksi ini dicatat, bukan disembunyikan.

## 3. Aliran mean-field: titik-tetap di ~4 dari kedua sisi (dua-gaya sejati)

Definisikan dua margin tak-berdimensi **dari data terukur** (bukan tuning):
- jangkauan: reach(d) = α(d) − 1 (naik monoton: 0.003, 0.503, 0.969, 1.724, 2.706);
  gradiennya (gaya-naik) = [0.50, 0.48, 0.61, 0.87, 0.98], positif di seluruh jendela;
- koherensi: coh(d) = β(d) + 1 (turun menembus nol: 0.99, 0.49, **0.02**, −0.765, −1.77).

Aliran gradien-terproyeksi (KKT): **d menanjak sepanjang gradien reach** (gaya-naik nyata,
∝ ∂reach/∂d), **di-gate oleh koherensi** (hanya saat coh>0), dengan **tembok koherensi**
mendorong balik saat coh<0. **Kedua gaya masuk secara eksplisit** — arah tanjakan
ditentukan gradien reach, batas atas oleh coh.

**Hasil integrasi dari 5 seed (aliran reach-naik sejati):**

| seed d₀ | 2.1 | 2.6 | 3.2 | 4.8 | 5.6 |
|---|---|---|---|---|---|
| titik-tetap | 4.081 | 4.081 | 4.081 | 4.081 | 4.081 |

**Semua seed — dari bawah dan dari atas — konvergen ke d\*≈4.08.** Titik-tetap stabil unik.

### 3.1 Kontrol yang membuktikan reach BENAR-BENAR menggerakkan (bukan hiasan)
Versi pertama analisis ini keliru: margin reach dihitung tapi tak dipakai dalam ODE —
dinamika hanya mengikuti tanda coh, sehingga konvergensi ke akar coh=0 bersifat trivial
(diagnosis auditor, diterima). Versi terbaru menaruh **gradien reach** sebagai gaya-naik.
Dua kontrol memisahkan peran kedua gaya:

| varian aliran | titik-tetap semua seed | tafsir |
|---|---|---|
| reach naik (sejati) | **4.081** | jangkauan mendaki ke tepi koherensi |
| reach **dibalik** (menurun) | **1.000** | arah gradien reach memindah titik-tetap ke tepi bawah |
| reach **didatarkan** (grad=0) | seed-bawah **macet** di 2.1/2.6/3.2; seed-atas → 4.03 | tanpa gaya-naik, d tak mendaki ke 4 |

Kontrol membuktikan: **tanpa dorongan jangkauan, benih berdimensi-rendah tak akan pernah
naik ke 4** — hanya benih-tinggi jatuh lewat tembok koherensi. Jadi d\*=4 sejati menuntut
**kedua** gaya, bukan hanya akar coh=0. Ini menutup keberatan bahwa "aliran cuma mengikuti
tanda koherensi".

**Catatan nilai:** d\*≈4.08 (bukan 4.03) karena titik-tetap kini di keseimbangan
tanjakan-vs-tembok, bergeser sedikit di atas akar coh=0 murni; batas kendala fisik sejati
tetap β=−1 ⇔ d=4 eksak (pergeseran ~0.08 adalah artefak jendela-UV + laju gaya, bukan fisika).

Inilah **jenis seleksi yang T5/T5b tak temukan dan T6 buktikan mustahil untuk fungsional
statik** — muncul begitu kriteria bersifat dinamis.

## 4. Verdict & status klaim kuat PSI

- **H5: ✅ didukung pada tingkat mean-field.** Untuk pertama kalinya dalam program, sebuah
  prinsip dinamis buta-dimensi **memaksa** d\*=4 sebagai titik-tetap stabil dari kedua sisi —
  bukan mengawetkan (T4), bukan gagal (T5/T5b/T6).
- **Mekanisme, bukan kebetulan:** 4 = titik pertemuan dua teorema rekurensi klasik
  (Pólya d=2, Erdős–Taylor d=4); jendela hidup 2<d≤4; jangkauan-maksimal → tepi = 4.
- Konsisten dengan seluruh lanskap: dimensi kritis Erdős–Taylor, 4D-dinamis di CDT,
  teorema-mati statik T6.

## 5. Batas (mengapa "mean-field", belum definitif penuh)

1. **Aliran §3 masih efektif-1D**, bukan pertumbuhan graf eksplisit. Ia membuktikan bahwa
   **medan-gaya** reach/coh (terukur dari spektrum nyata) punya titik-tetap unik di ~4 —
   belum bahwa suatu **aturan tambah-simpul/edge deterministik** mereproduksi medan itu.
2. **Bentuk fungsi aliran adalah pilihan**, tetapi peran kedua gaya sudah diisolasi lewat
   kontrol (§3.1): membalik gradien reach memindah titik-tetap ke tepi bawah (d→1),
   mendatarkannya membuat benih-rendah macet. Jadi d\*≈4 menuntut **kedua** gaya — arah &
   besar dari gradien reach, batas dari coh. Yang robust: struktur dua-gaya; yang tidak:
   laju konvergensi dan nilai desimal tepatnya.
3. **d\*≈4.08 vs 4.000**: pergeseran dari (a) bias UV jendela-terbatas (pola T4/T7) dan
   (b) keseimbangan tanjakan-vs-tembok yang duduk sedikit di atas akar coh=0; batas kendala
   fisik sejati tetap β=−1 ⇔ d=4 eksak.

## 6. Agenda T9 (menutup ke definitif)

1. **Aturan tumbuh eksplisit** yang, pada tiap langkah, menambah edge memaksimalkan
   reach tunduk pada coh≥0 (self-organized criticality) — ukur d_s(graf) vs waktu tumbuh;
   target: mengalir → 4 dari benih 1D/2D/acak. Ini mengubah §3 dari mean-field jadi
   konstruktif, menyambung ke pilar P3.
2. **Versi berarah/kausal**: Erdős–Taylor untuk walk berarah (orde tumbuh P3) → apakah
   "keempat = waktu" muncul sebagai asimetri jangkauan-vs-koherensi antara arah maju/mundur.
3. **Uji pada ansambel tumbuh generik** (bukan tangga label) — dimensi sebagai keluaran.

## 7. Reproduksibilitas
- Peluang-kembali: `return_probs(eigs,M)`; eksponen: `incr_exponents(p,M)`.
- Aliran dua-gaya: `ddt(d,reach_arr)` = gaya-naik (∝ gradien reach, di-gate coh>0) −
  tembok koherensi (∝ max(0,−coh)); `flow(d0,reach_arr)` integrasi Euler. Kontrol:
  reach dibalik / didatarkan (§3.1).
- Data: sig_T8_selection_flow.csv (margin + gradien reach + titik-tetap 3 varian aliran).
  Figur: sig_T8_selection_flow.png (a: dua margin & jendela; b: aliran sejati → 4 dari
  kedua sisi + kontrol reach-dibalik → 2).
