# Triase 5-PDF-Graf — 4 Homonim Metric-Dimension + 1 Alat-Sejati (Bollobás)

**Permintaan (USER):** cek-cepat outline kelima, lalu cari yang mendukung teori-Idris.

**Vonis: EMPAT = homonim metric-dimension (TIDAK-membantu, pola-identik partition-dimension); SATU = Bollobás *Modern Graph Theory* (BERGUNA — rumah-teoretis penggaris-spektral: random-walk + electrical-network + Pólya-recurrence).**

---

## Metode: grep-diskriminatif (triase-cepat 5-dokumen)

Memisahkan konsep-yang-KITA-butuh (spektral, random-walk, growth-dimension, kausal) dari homonim-metric-dimension (resolving-set). Hasil per-dokumen (jumlah-kemunculan):

| PDF | metric-dim | spektral | random-walk | kausal/fisika | Vonis |
|---|---|---|---|---|---|
| Computing Metric-Dim (Kuziak-Rodríguez 2017) | 93 | 1 | 0 | 0 | homonim |
| Local Metric Dim (Okamoto-Phinezy-Zhang 2010) | 68 | 0 | 0 | 0 | homonim |
| Extremal MD vs Diameter (Hernando-Mora EJC) | 52 | 0 | 0 | 0 | homonim |
| Uniquely Dimensional Graphs (arXiv:1205.0327 2012) | 69 | 0 | 0 | 0 | homonim |
| **Bollobás Modern Graph Theory** (GTM 184) | 29 | **201** | **223** | **17** | **BERGUNA** |

## 1. Empat-makalah metric-dimension — TIDAK membantu

Semua varian **resolving-set / metric-dimension**: kardinalitas-minimum himpunan-simpul (atau partisi) sehingga setiap-simpul teridentifikasi-unik lewat vektor-jaraknya. Ini konsep **pelabelan/identifikasi-simpul** (sensor-placement, robot-navigation, koding-graf) — **homonim-'dimensi' identik dengan partition-dimension** yang sudah-divonis TIDAK-membantu. Ekstensif, tanpa-interpretasi-geometri-emergen, nol-spektral/kausal. Tak-terpakai untuk penggaris-intensif.

## 2. Bollobás *Modern Graph Theory* — BERGUNA (alat-spektral sejati)

Teks-graduate-serius (Springer GTM 184, 408 hal). Dua-bab tepat-sasaran:

- **Bab VIII (Eigenvalues, hal ~276–305):** spektrum-adjacency/Laplacian, expander, Cheeger — fondasi dimensi-spektral. (Sebagian ⊂ yang-dimiliki dari no-go §4.40 & Alon-Boppana, tapi disajikan-lengkap.)
- **Bab IX (Random Walks on Graphs, hal ~307–346):** 
  - **Return/recurrence random-walk** = fondasi-baku **dimensi-spektral** $P_{\rm return}(t)\sim t^{-d_s/2}$ (yang pilot-lokal kami pakai — heat-kernel $d_s$).
  - **Pólya-recurrence-on-lattices** (walk rekuren di $d\le2$, transien di $d\ge3$) = **probe-dimensi klasik** — diskriminator-dimensi lewat sifat-rekurensi, alternatif-independen ke MM-dim.
  - **Effective-resistance monotonicity** (Cor-7: potong-kawat tak-turunkan resistansi) = alat-analitik robust — **analog stabilitas-lokal Nowotny-Requardt** (perubahan-lokal tak-ubah-invarian).

**Transfer:** Bollobás-IX melengkapi kotak-alat penggaris-intensif dengan **fondasi-baku random-walk-dimension** ($d_s$ dari return-probability) + **teorema-monotonicity**. Bersama Farmer-$D_I$, Nowotny-Requardt-$D_S$, dan MM-dim, ini memberi **empat-estimator-dimensi independen** yang bisa saling-validasi-silang.

## 3. Disiplin

- Grep-diskriminatif = triase-cepat-jujur untuk 5-dokumen-sekaligus (permintaan-USER 'cek-cepat').
- Keempat metric-dimension **berkualitas-tinggi** — vonis-homonim BUKAN kritik-mutu, murni ketaksesuaian-ranah.
- Bollobás = teks-standar; nilainya = **fondasi-teoretis** random-walk-dimension, bukan hasil-baru-fisika.
- Rujukan-audit (Lampiran-C-style), bukan-bukti-fisika → tak-menambah-butir-neraca / skor.

## 4. Kesimpulan

Pelajaran-audit menguat: **kata-'dimensi' di teori-graf punya ≥4 makna-tak-terkait** (embedding-EHT, ruang-nilai-flow-Mattiolo, pelabelan-partisi/metric, growth-Nowotny-Requardt). Hanya yang **berbasis-embedding-geometris, growth-intensif, atau random-walk-spektral** (EHT, Nowotny-Requardt, Farmer, Bollobás-IX) relevan. Alat-serangan diperkuat: **Farmer-$D_I$ + Nowotny-Requardt-$D_S$ + Bollobás-random-walk-$d_s$ + MM-dim + mesoskala-Sorkin**.
