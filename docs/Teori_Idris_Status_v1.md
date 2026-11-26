# Teori Idris — Dokumen Status v1
### Postulat Supremasi Informasi (PSI) & Graf Informasi Spektral (SIG)

**Prinsip pemandu:** *falsifiabilitas di atas keindahan matematis*
**Cakupan:** sintesis kumulatif tahap T0 → T6
**Rujukan sumber:** PSI-SIG_Fondasi_v0.1, PSI-SIG_T3/T3b/T4/T5/T5b, PSI-SIG_T6_seleksi_variasional; modul `tifpy_kuhn.py`, `tifpy_spectral.py`, `tifpy_simplicial.py`

> *Nama "Teori Idris" diambil sebagai penghormatan atas marga nenek moyang peneliti.
> Ia menandai kerangka PSI/SIG sebagaimana dikembangkan dan diuji dalam proyek ini.*

---

## 0. Tesis dalam satu paragraf

Teori Idris berpostulat bahwa entitas fundamental realitas bukanlah ruang, waktu,
atau materi, melainkan **informasi** — dipahami sebagai **distingsi murni** (relasi
"dapat-dibedakan-dari"). Formalisasinya adalah **graf tanpa ruang-latar** yang seluruh
geometrinya — dimensi, kausalitas, dinamika — dibaca sebagai properti **spektral emergen**
dari Laplacian graf. Ruang-waktu 4 dimensi tidak diasumsikan; ia harus **muncul** sebagai
dimensi spektral d_s → 4. Teori gagal bila tak ada aturan deterministik-kovarian yang
**memaksa** konvergensi itu. Setelah tujuh tahap uji, kerangka telah membuktikan bahwa
dimensi (termasuk 4) dapat **distabilkan dan diukur** dengan andal, tetapi klaim
terkuatnya — bahwa **4 terpilih** oleh dinamika — tetap **terbuka**, dengan dua kelas
besar mekanisme kandidat telah disingkirkan secara terbukti.

---

## 1. Landasan (empat pilar terkunci)

| # | Pilar | Komitmen |
|---|-------|----------|
| **P1** | Primitif | Distingsi/relasi murni; bit = satu edge; node = jangkar perbedaan. "Relations without relata" (Ontic Structural Realism). |
| **P2** | Latar | Tidak ada ruang/waktu/metrik/dimensi a priori. Graf murni kombinatorik; semua geometri emergen. |
| **P3** | Dinamika | Generatif dari-dalam (graf tumbuh) sekaligus timeless dari-luar (lintasan lengkap = satu objek-blok). |
| **P4** | Aturan | Deterministik: satu benih + satu aturan → satu lintasan. Kuantum = ketidaktahuan epistemik. |

**Jantung falsifiabilitas — Kovariansi urutan-tumbuh (KV):** setiap observabel harus
invarian terhadap urutan pertumbuhan yang menghasilkan graf isomorfik. Ini menyaring
ruang aturan drastis: hanya observabel yang faktor melalui spektrum/invarian graf (bukan
label node) yang sah. Semua estimator dalam proyek ini memenuhi KV by-construction.

**Alat ukur utama — dimensi spektral** dari jejak heat-kernel Laplacian:

$$K(t)=\mathrm{Tr}\,e^{-tL}=\sum_i e^{-t\lambda_i}, \qquad d_s(t)=-2\,\frac{d\ln K(t)}{d\ln t}$$

dibaca pada **plateau** skala-menengah (antara artefak UV diskretisasi dan saturasi IR
ukuran-hingga). Dikuatkan dengan triangulasi tiga-estimator independen: **heat-kernel**,
**Weyl** (N(λ)~λ^{d/2}), dan **Hausdorff** (pertumbuhan bola geodesik). Ketaksepakatan
antar-estimator dipakai sebagai **sinyal diagnostik** kegagalan, bukan gangguan.

---

## 2. Peta status seluruh tahap

| Tahap | Klaim yang diuji | Hasil | Sifat |
|-------|------------------|-------|-------|
| **T0** | Estimator akurat pada kisi dimensi diketahui (1–4) | ✅ terbukti | prasyarat |
| **T3** | Aturan proximity spektral (SPG) → ruang berdimensi | ❌ gagal | negatif informatif |
| **T3b** | Subdivisi simpleks → dimensi stabil (2, 3) | ✅ terbukti | positif |
| **T4** | Konstruksi universal → 4D (pengawetan) | ✅ terbukti | positif |
| **T5** | Aliran kurvatur konservatif menyeleksi d\* | ❌ gagal | negatif |
| **T5b** | Aliran non-konservatif menyeleksi d\* | ❌ gagal (definitif) | negatif |
| **T6** | Fungsional aksi buta-dimensi menyeleksi d\*=4 | ❌ gagal + teorema | negatif struktural |
| **H3/H4** | **"4 terpilih" dari benih tak-berdimensi** | ⏳ **terbuka** | inti PSI |

---

## 3. Yang sudah kokoh (hijau)

### 3.1 Estimator tervalidasi (T0)
Rerata tiga estimator pada kisi hiperkubik, N besar:

| dimensi | N | rerata terukur | sebaran |
|---|---|---|---|
| 1 | 4,000 | 1.004 | 0.013 |
| 2 | 40,000 | 2.019 | 0.082 |
| 3 | 314,432 | 3.067 | 0.307 |
| 4 | 614,656 | 4.085 | 0.697 |

Alat ukur lulus pada geometri yang diketahui — prasyarat bagi klaim emergensi apa pun.

### 3.2 Dimensi dapat distabilkan (T3b)
Subdivisi simpleks deterministik (ikosahedron→2D, 5-cell→3D) membuat d_s konvergen
stabil ke dimensi manifold (2→2, 3→3) dengan ketiga estimator sepakat dan sebaran
menyusut — sesuatu yang tak pernah dicapai aturan proximity.

### 3.3 4D terjangkau lewat satu konstruksi universal (T4)
Triangulasi Freudenthal–Kuhn atas torus-n memberi **spektrum L_sym dalam bentuk tertutup**
(mode Fourier), sehingga n=4 hingga N=160k terjangkau tanpa diagonalisasi:

$$\lambda(m)=1-\frac{1}{2^n-1}\sum_{d\in\mathcal{D}}\cos\!\Big(\tfrac{2\pi\,m\cdot d}{L}\Big)$$

Hasil pada ukuran terbesar: **d_s = 2.02 / 3.03 / 4.14** untuk target 2/3/4; estimator
heat-kernel paling akurat (4.11 pada N=160k). Satu skema tunggal menghasilkan 2→2, 3→3,
4→4, dengan struktur 2D-nya identik kisi segitiga T3b.

> **Batas klaim (ditegakkan sendiri):** T3b/T4 membuktikan **pengawetan** — kerangka +
> estimator menangani dan mengukur 4D dengan benar. Bukan "4 istimewa". Yang diukur
> adalah 4 dimensi **Euclidean setara**; belum ada pemisahan ruang-waktu (3+1) maupun
> struktur Lorentzian.

### 3.4 Estimator skalabel tervalidasi (T5b)
Heat-trace via **KPM Chebyshev + Hutchinson** menghitung Tr e^{−tL} tanpa
eigendekomposisi, hanya perkalian matriks-vektor jarang. Tervalidasi terhadap spektrum
Kuhn eksak (galat rel <1%, n_probe=64) hingga **N=331,776** — menjangkau rezim yang
mustahil dengan diagonalisasi penuh.

---

## 4. Yang telah disingkirkan — dan mengapa itu kemajuan (merah berguna)

### 4.1 Aturan proximity gagal, terdiagnosis (T3)
Keempat varian SPG gagal, masing-masing jatuh ke satu mode patologis:

| rezim | patologi | d_heat/Weyl/Haus |
|---|---|---|
| Hub | preferential attachment → bebas-skala | 0.21 / 0.00 / 1.60 |
| Filamen | perpanjangan ujung + klaster tinggi → benang 1D | 0.80 / 1.06 / 0.97 |
| Ekspander | pintasan jarak-jauh → small-world | 0.92 / 3.14 / 1.83 |

**Pelajaran struktural:** ruang berdimensi stabil = **klastering rendah TANPA pintasan
jarak-jauh** — definisi manifold diskret. Ini mengarahkan langsung ke aturan simpleks
(T3b/T4).

### 4.2 Aliran geometrik lokal tak menyeleksi (T5 + T5b)
Uji seleksi H3: lima seed berdimensi berbeda (1D…4D + acak-ER) dijalankan lewat satu
aturan aliran. Bila ada attractor d\*, semua trajektori menyatu.

- **T5 (aliran kurvatur Forman konservatif):** kelima trajektori tetap dalam pita
  terpisah — tak ada titik pertemuan. Rentang akhir (1.18…5.62) ≈ rentang awal
  (1.00…5.68).
- **T5b (aliran flat non-konservatif, dibaca KPM andal):** lima pita tetap terpisah,
  kini definitif.

**Temuan struktural:** aturan aliran **lokal** mengubah geometri secara mulus/kontinu →
tak bisa melompati penghalang topologi antar-dimensi → ia **mengawetkan**, tak memilih.
Seleksi (bila ada) butuh mekanisme **global/variasional**.

### 4.3 Fungsional variasional bebas-skala tak menyeleksi (T6)
Uji H4 atas tangga torus-Kuhn d=1…6 (N≈10⁶, semua lolos gerbang d_heat, d=4 di interior).
Lima fungsional buta-dimensi & bebas-skala (konsentrasi, gap, entropi DOS, heat-content,
momen-invers) **semuanya monoton** — argmin selalu di ujung tangga. Kontrol positif
(jarak ke referensi d=4) menangkap minimum interior tepat di d=4 → detektor terbukti
bekerja.

**Teorema turunan (temuan inti T6)** — terverifikasi hingga galat rel <10⁻⁴:

$$\frac{\langle\lambda^2\rangle}{\langle\lambda\rangle^2}-1=\frac{1}{\deg}=\frac{1}{2(2^d-1)}$$

Karena L_sym = I − A/deg pada graf Kuhn regular: ⟨λ⟩=1 dan ⟨λ²⟩=1+1/deg. Maka varians
spektral **murni fungsi deg(d), turun monoton tanpa titik-balik**; semua fungsional
bebas-skala lain mewarisi monotonisitas ini. Kegagalan H4 karena itu **struktural** —
menambah fungsional sejenis tak akan menolong. Dua kandidat "jelas" didiskualifikasi di
depan: Einstein–Hilbert (≡0 di torus datar R=0) dan Benincasa–Dowker (koefisien menyimpan
d → estimator berkedok aksi).

---

## 5. Neraca klaim

**Terbukti:** Kerangka informasi-graf + estimator spektral **bekerja** — membangun,
mengukur, dan menstabilkan dimensi hingga 4D pada 10⁵–10⁶ node, dengan tiga estimator
independen yang saling-cek dan satu estimator skalabel tervalidasi.

**Disingkirkan (terbukti):** (a) seluruh kelas aliran geometrik lokal sebagai selektor
dimensi; (b) seluruh kelas fungsional spektral bebas-skala pada graf datar — yang
terakhir dengan **bukti analitik**, bukan sekadar sampel.

**Terbuka — klaim terkuat PSI:** *mengapa 4?* Belum ada mekanisme yang **memaksa** d\*=4
muncul dari benih tak-berdimensi. Inilah taruhan hidup-mati teori.

**Belum disentuh (beban jangka panjang, Fondasi §7):** mekanisme superdeterministik untuk
korelasi Bell; penurunan aturan Born sebagai frekuensi pola; panah waktu dari lintasan
tumbuh; gap Kolmogorov (output entropi-tinggi dari aturan entropi-rendah); dan pemisahan
Lorentzian 3+1.

---

## 6. Kondisi falsifikasi (bagaimana Teori Idris bisa mati)

Teori gagal bila salah satu terbukti:
1. Setelah penyapuan memadai, **tak ada** aturan deterministik-kovarian yang memaksa
   d_s→4 stabil.
2. Aturan yang memberi 4D **melanggar KV** (butuh urutan-tumbuh istimewa → "waktu
   penulisan" bocor jadi fisika).
3. Dimensi 4 muncul **hanya** sebagai penyetelan pada ukuran tertentu (tak melebar
   dengan N) — kebetulan, bukan emergensi.
4. Kerangka **secara prinsip** tak mampu mengakomodasi korelasi Bell tanpa kontradiksi
   internal.

Sejauh ini tak satu pun terpicu; yang terjadi adalah **penyempitan ruang aturan** yang
sehat — tepat perilaku yang diharapkan dari program falsifiabel.

---

## 7. Agenda pasca-T6 (jalur seleksi yang masih hidup)

Mekanisme seleksi yang tersisa harus **melanggar** salah satu asumsi yang mengunci kelas
T6 monoton:

1. **Minimalisasi aksi atas ansambel graf generik** (bukan satu keluarga datar) —
   dimensi menjadi *keluaran* optimisasi, bukan label tangga. Uji PSI paling jujur,
   paling mahal komputasinya. **(Kandidat prioritas.)**
2. **Skala absolut** (cutoff UV / konstanta kopling) yang memberi `S` minimum pada d
   tertentu — tapi menambah parameter yang harus dibenarkan (risiko fine-tuning).
3. **Fungsional dinamis/kausal berarah** — memakai orde pertumbuhan (P3) untuk aksi
   kausal sejati; menyambung ke kausalitas emergen dan beban Lorentzian.
4. **Dimensi sebagai pemecahan-simetri spontan** — d=4 sebagai fase stabil dinamika
   tumbuh (analog transisi fase), menyatukan seleksi dengan pilar dinamika.

---

## 8. Inventaris artifact

**Dokumen teori:** PSI-SIG_Fondasi_v0.1.md · PSI-SIG_T3_temuan.md · PSI-SIG_T3b_temuan.md
· PSI-SIG_T4_4manifold_formal.md · PSI-SIG_T5_seleksi_dimensi.md ·
PSI-SIG_T5b_seleksi_lanjut.md · PSI-SIG_T6_seleksi_variasional.md · (dokumen ini)

**Kode (`tifpy`):** tifpy_spectral.py (estimator: d_heat_robust, d_weyl, d_haus,
d_heat_kpm, kpm_heat_trace) · tifpy_kuhn.py (kuhn_eigs_analytic, kuhn_adjacency) ·
tifpy_simplicial.py (subdivisi simpleks)

**Data & figur:** sig_validasi_hasil.csv · sig_T3_rezim.csv · sig_T6_variational.csv ·
sig_validasi_estimator.png · sig_T3_kegagalan_aturan_lokal.png · sig_T3b_simpleks_sukses.png
· sig_T4_4manifold.png · sig_T5_seleksi_dimensi.png · sig_T5b_dua_aliran.png ·
sig_T6_variational.png

---

*Status v1 — sintesis T0→T6. Klaim inti "4 terpilih" tetap terbuka; program sehat dan
menyempit. Revisi pada salah satu dari empat pilar (§1) menuntut penomoran ulang versi.*
