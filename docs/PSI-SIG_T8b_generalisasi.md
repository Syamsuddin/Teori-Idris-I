# T8b — Kurvatur-principled (utang lunas) & obstruksi generalisasi 3D
### Satu kemenangan, satu tembok — keduanya memberitahu

**Status:** ✅ 2D principled (utang ad-hoc lunas) • 🔴 generalisasi 3D naif gagal (obstruksi nyata)
**Rujukan:** PSI-SIG_T8_generatif (§4 keterbatasan #2), PSI-SIG_Fondasi §6.3 (R1)
**Source teruji:** tifpy_generative.py (`curvature_disk`), tifpy_spectral.py

---

## 1. Dua utang T8 yang diserang
T8 (kelahiran 2D) meninggalkan empat utang. T8b menyerang dua:
- **#2 (sisipan ad-hoc):** laju sisipan "tiap edge ke-(ring+2)" dipilih tangan agar
  keliling∝r. Utang: turunkan dari invarian lokal murni.
- **#1 (belum 4D):** generalisasi ke dimensi lebih tinggi.

## 2. Kemenangan — sisipan dari kurvatur-datar (utang #2 LUNAS)
**Ide:** untuk kompleks segitiga ekuilateral, kurvatur sudut di vertex adalah
κ(v) = 2π − t·(π/3), dengan t = jumlah segitiga incident. **κ=0 (datar) ⇔ t=6.**
Jadi kriteria "jaga vertex mendekati datar" **menurunkan** koordinasi-6 tanpa menyebut
"6", "derajat", atau "2D". Aturan `curvature_disk`: vertex frontier yang mencapai
koordinasi-datar memicu sisipan vertex-luar tambahan (menutup jadi interior-datar).

**Hasil (teruji):**
| N | d_heat | d_Weyl | median derajat |
|---|---|---|---|
| 378 | 1.77 | 1.98 | 6 (emergen) |
| 903 | 1.86 | 1.95 | 6 (emergen) |
| 1653 | 2.03 | 1.97 | 6 (emergen) |

**Median derajat 6 MUNCUL dari κ=0**, bukan diketik. Kedua estimator → 2, konvergen.
Ini memperkuat klaim "buta-dimensi": aturan hanya tahu "jaga datar", dan 2D + koordinasi-6
lahir bersamaan. **Utang #2 lunas.**

## 3. Tembok — generalisasi 3D naif GAGAL (obstruksi nyata)
**Ide:** analog langsung. Seed = tetrahedron; frontier = segitiga-batas (2-sfer);
tiap shell, cone tiap segitiga-batas ke vertex-luar baru, sambung vertex-luar
bertetangga → 2-sfer baru.

**Hasil:**
| shell | 6 | 9 | 12 |
|---|---|---|---|
| N | 28 | 40 | 52 |
| d_heat | 2.37 | 2.46 | 2.51 |
| d_Weyl | −0.58 | 1.82 | 1.04 |

**Diagnosis (akar kegagalan):** jumlah segitiga-frontier **MACET di 4** — tak tumbuh
∝ r². Coning naif menghasilkan **cangkang berongga** (2-sfer tipis yang tak membesar),
bukan **bola 3D padat**. Akibatnya N nyaris tak tumbuh, d_heat mandek ~2.5 (permukaan,
bukan volume), d_Weyl liar. Bandingkan 2D yang berhasil: di sana frontier (siklus 1D)
BISA membesar dgn sisipan. Di 3D, membesarkan frontier (permukaan 2D ∝ r²) menuntut
**permukaan membelah-diri aktif** (refinement), bukan sekadar coning tepi.

## 4. Verdict (jujur, dua sisi)
- **✅ Principled 2D:** kelahiran dimensi kini dari kriteria kurvatur murni, bukan pola
  indeks. Ini kemajuan konseptual nyata — mendekatkan aturan ke "buta-dimensi sejati".
- **🔴 3D naif:** obstruksi bukan bug melainkan **struktural** — coning tak bisa
  menumbuhkan volume. Ini pelajaran: naik dimensi butuh mekanisme baru (refinement
  permukaan), bukan salin-tempel resep 2D.
- **Status jujur:** T8b **tidak** mencapai 3D/4D. Yang dicapai: (a) memperkokoh landasan
  2D jadi principled, (b) **memetakan tembok** yang harus dilewati T8c dengan diagnosis
  akar yang tajam. Klaim "kelahiran dimensi" tetap terbukti hanya di 2D.

## 5. Makna & jalan ke depan
Pola berulang sepanjang proyek berlaku lagi: kegagalan yang **terdiagnosis** menyempit
ruang. Kita tahu persis mengapa 3D naif gagal (frontier tak ∝ r²) dan apa syaratnya
(refinement-permukaan aktif). Ini bukan kemunduran — ini spesifikasi teknis untuk T8c.

## 6. Reproduksibilitas
- `tifpy_generative.curvature_disk(n_rings)` — 2D principled (teruji: d→2, med_deg=6).
- `tifpy_generative.frontier_disk_growing` — versi periodik T8 (dibandingkan).
- Obstruksi 3D: `shell_grow_3d` + `count_frontier_3d` (in-line; menunjukkan frontier macet).
- Figur: sig_T8b_kurvatur_obstruksi.png (a=2D principled konvergen, b=obstruksi 3D).

## 7. Agenda T8c
1. **Refinement-permukaan aktif 3D:** frontier (2-sfer) harus membelah segitiga sendiri
   tiap shell agar luas ∝ r² — mis. subdivisi-1-ke-4 pada permukaan sebelum coning.
2. **Kurvatur 3D:** analog κ=0 untuk tetrahedra (defisit sudut dihedral) → koordinasi
   datar 3D emergen (target: derajat mendekati kisi/Kuhn n=3).
3. Setelah 3D lolos → 4D dengan target D4/24-sel & rambu R1–R3.
