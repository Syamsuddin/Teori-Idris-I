# T8d — Bola 3D intrinsik: refinement buta-latar penuh (P2)
### Utang T8c lunas — dimensi 3 lahir tanpa satu pun koordinat

**Status:** ✅ buta-latar penuh (P2) — 3D intrinsik, dimensi memanjat menuju 3
**Rujukan:** PSI-SIG_T8c_obstruksi3D (utang semi-embedding), PSI-SIG_Fondasi §2 (P2 tanpa latar), §6.3 (R1)
**Source teruji:** tifpy_generative.py (`intrinsic_ball_3d`), tifpy_spectral.py (`d_heat_kpm`, `d_weyl`)

---

## 1. Utang yang dibayar
T8c menembus obstruksi 3D tetapi dengan **caveat berat**: konektivitasnya memakai
**koordinat ambient** (kNN di ℝ³). Itu melanggar semangat pilar P2 (tanpa latar ruang).
T8d menuntaskan: menumbuhkan bola padat 3D **tanpa satu pun koordinat** — konektivitas
murni dari **kombinatorika graf** (simpul, sisi, muka), tak pernah menyebut posisi.

## 2. Konstruksi intrinsik (nol koordinat)
- **Kulit = bola-tersegitiga abstrak.** Mulai dari ikosahedron (12 simpul, 20 muka) —
  hanya daftar muka, tanpa koordinat.
- **Tumbuh ∝ r² via pembelahan-muka 1→3.** Pilih muka, tambah simpul-tengah, pecah jadi
  tiga. Murni topologi. Ini memenuhi syarat T8c (frontier ∝ r²) secara **kombinatorik**.
- **Ekstrusi kulit-ke-kulit.** Duplikat simpul kulit → kulit-luar; sambung radial (v→v')
  + segitiga-luar + diagonal-silang (menebalkan prisma jadi lapisan padat).
- **Konektivitas TAK PERNAH pakai posisi** — hanya identitas simpul & relasi muka.

## 3. Hasil — dimensi 3 lahir intrinsik
| R | N | derajat | d_heat (KPM) | d_Weyl |
|---|---|---|---|---|
| 6 | 922 | 14.3 | 2.34 | 2.87 |
| 8 | 2 056 | 15.5 | 2.50 | 2.90 |
| 10 | 3 870 | 16.3 | 2.75 | **2.98** |
| 12 | 6 524 | 16.8 | **2.82** | 2.87 |

**Temuan:** d **memanjat dengan N** (d_heat 2.34→2.82; d_Weyl stabil ~2.9, menyentuh 2.98)
— **tanpa koordinat**. Dimensi 3 muncul dari kombinatorika murni. Ini **menutup utang
buta-latar** yang tersisa sejak T8c dan menegakkan P2 secara operasional untuk 3D.

## 4. Perjalanan T8 → T8d (capaian kumulatif)
| tahap | capaian | buta-latar (P2)? |
|---|---|---|
| T8 | 2D lahir (frontier disk) | ✅ ya |
| T8b | 2D principled (κ=0) + obstruksi 3D | ✅ ya (2D) |
| T8c | 3D terjangkau (frontier ∝ r²) | ⚠️ pakai koordinat |
| **T8d** | **3D intrinsik** | **✅ ya** |

Untuk pertama kalinya kerangka menumbuhkan **ruang 3D padat dari aturan buta-latar murni**
— bukan pengawetan kisi (T4), bukan semi-embedding (T8c).

## 5. Caveat jujur
- **Belum tepat 3.0:** d_heat 2.82 (R=12) — efek ukuran-hingga (sama pola spt T8c/kisi T4:
  N kecil membaca rendah). d_Weyl sudah ~2.9–3.0. Tren relatif = bukti; N besar utk definitif.
- **Ekstrusi masih semi-ad-hoc:** pola sambung (radial+silang) dipilih agar prisma padat.
  Belum diturunkan dari kriteria kurvatur intrinsik (κ=0 dihedral) — itu penghalusan berikut.
- **Belum 4D:** konstruksi ini khusus 3D (ikosahedron→sfer). 4D intrinsik (sfer-3 abstrak,
  mis. subdivisi 600-sel) = langkah lanjut menuju target D4.

## 6. Verdict
- **✅ P2 tegak untuk 3D:** ruang 3D lahir tanpa koordinat — utang T8c lunas. Ini kemajuan
  fondasional, bukan sekadar teknis: membuktikan "tanpa latar" bukan penghalang menumbuhkan
  dimensi tinggi.
- **✅ Rantai lengkap 2D→3D buta-latar:** T8 (2D) + T8d (3D) kini keduanya intrinsik.
- **⚠️ Menuju target:** 4D intrinsik + kurvatur-diturunkan + N besar = sisa jalan ke D4/24-sel.

## 7. Reproduksibilitas
- `tifpy_generative.intrinsic_ball_3d(R)` — bola 3D intrinsik (teruji: d memanjat, nol koordinat).
- Estimator: `d_heat_kpm` (N besar), `d_weyl`. Validasi ukuran-hingga vs kisi eksak (T4).
- Figur: sig_T8d_intrinsik.png (a=d memanjat→3, b=perjalanan T8→T8d buta-latar).

## 8. Agenda T8e / penutup
1. **4D intrinsik:** sfer-3 abstrak (subdivisi 600-sel/16-sel) diekstrusi → bola-4 padat;
   target d→4 buta-latar, lalu attractor D4/24-sel (§6.3).
2. **Kurvatur intrinsik d-D:** turunkan pola-sambung dari κ=0 (defisit dihedral) alih-alih
   memilihnya — menutup celah semi-ad-hoc §5.
3. **N besar via KPM:** dorong 3D→3.0 definitif; uji rambu R1 (d_s→4 IR) pada 4D.
