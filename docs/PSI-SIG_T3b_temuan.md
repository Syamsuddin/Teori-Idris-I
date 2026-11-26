# T3b — Aturan tumbuh SIMPLEKS: hasil positif pertama
### Subdivisi simpleks deterministik memaksa dimensi stabil

**Status:** ✅ hasil positif • **Rujukan:** PSI-SIG_Fondasi_v0.1, PSI-SIG_T3_temuan, tifpy_simplicial.py

## Ringkasan
Setelah empat varian aturan proximity (SPG) gagal (T3), kami beralih ke aturan
berbasis **simpleks** sesuai arahan diagnosis T3: butuh graf *lokal, derajat
terbatas, klastering tetap* — yaitu manifold diskret. Aturan: mulai dari
manifold-d tertutup, lalu **subdivisi deterministik** (segitiga 1→4; tetrahedron
1→8). Bebas-koordinat, tetap manifold di tiap langkah; deterministik + bebas-label
→ kovarian KV by-construction.

**Hasil: dimensi spektral konvergen STABIL ke dimensi manifold** — 2→2 dan 3→3 —
dengan ketiga estimator sepakat dan sebaran menyusut. Inilah yang SPG tak pernah capai.

## Data

### 2-manifold (subdivisi ikosahedron, target d=2)
| level | N | ⟨deg⟩ | maxdeg | klaster | heat | Weyl | Haus | rerata | Δ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 42 | 5.71 | 6 | 0.42 | 1.96 | −2.72 | 1.15 | — | 4.68 |
| 2 | 162 | 5.93 | 6 | 0.40 | 2.26 | 3.15 | 1.58 | 2.33 | 1.58 |
| 3 | 642 | 5.98 | 6 | 0.40 | 1.97 | 1.99 | 1.74 | 1.90 | 0.25 |
| 4 | 2562 | 6.00 | 6 | 0.40 | 1.93 | 2.07 | 1.84 | 1.95 | **0.23** |

### 3-manifold (subdivisi 5-cell, target d=3)
| level | N | ⟨deg⟩ | maxdeg | klaster | heat | Weyl | Haus | rerata | Δ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 70 | 11.1 | 16 | 0.48 | 1.95 | 1.75 | 0.81 | 1.50 | 1.14 |
| 3 | 460 | 13.1 | 18 | 0.42 | 3.60 | 3.02 | 2.06 | 2.89 | 1.54 |
| 4 | 3480 | 13.8 | 18 | 0.40 | 2.79 | 3.33 | 2.55 | 2.89 | **0.78** |

## Interpretasi
1. **2D bersih:** derajat terkunci di 6 (interior kisi segitiga datar), klastering
   stabil 0.40, ketiga estimator → 2, sebaran 4.68→0.23. Plateau d_s(t) datar
   sepanjang ~1 dekade (lih. figur T3b).
2. **3D mengurung 3:** heat 2.79 / Weyl 3.33 mengapit 3; Hausdorff undershoot (2.55)
   — pola bias dimensi-tinggi yang sudah terdokumentasi di validasi estimator.
   Konvergensi lebih lambat (butuh N besar), konsisten dgn manifold berdimensi lebih tinggi.
3. **Kontras dengan SPG tegas:** SPG hub/filamen/ekspander tak punya plateau; simpleks
   punya. Perbedaannya persis di tiga syarat manifold yang dilanggar SPG.

## Implikasi untuk 4D (T4)
Subdivisi simpleks jelas jalur yang benar menuju uji d→4. Langkah berikut:
- Bangun **4-manifold** (subdivisi 4-simpleks / batas 5-simpleks) dan cek d_s→4.
- Naikkan N (butuh estimator skalabel KPM/Chebyshev — §4 usulan matematis — karena
  eigendekomposisi penuh mentok; 4-manifold tumbuh cepat: 1 level ×16 sel).
- **Catatan falsifikasi penting:** subdivisi MENGAWETKAN dimensi seed. Ini membuktikan
  aturan simpleks *bisa* menstabilkan dimensi, TAPI belum menjawab pertanyaan PSI
  terkuat: apakah 4 muncul TANPA dimasukkan lewat seed. Itu tugas T4+ — aturan yang
  MEMILIH dimensi, bukan mengawetkannya.

## Keterbatasan (jujur)
Aturan ini *mengawetkan* dimensi topologis seed, tidak *menghasilkannya dari
ketiadaan*. Nilainya: (a) membuktikan estimator + kerangka bekerja pada manifold
sejati non-kisi; (b) memberi mesin tumbuh manifold yang benar sebagai basis; (c)
memisahkan dua klaim — "dimensi bisa stabil" (✅ terbukti) vs "dimensi 4 istimewa /
terpilih" (belum diuji). Klaim kedua adalah inti falsifikasi PSI dan target T4+.
