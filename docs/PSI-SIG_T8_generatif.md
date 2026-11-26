# T8 — Aturan generatif sejati: kelahiran dimensi (bukti-konsep 2D)
### Dari satu simpleks, dimensi MUNCUL — bukan diawetkan, bukan dihaluskan

**Status:** ✅ hasil positif (bukti-konsep 2D) — kelahiran dimensi pertama dalam proyek
**Rujukan:** PSI-SIG_Fondasi §2 (P3 generatif), §6.3 (rambu R1–R3), T3b (subdivisi mengawetkan)
**Source teruji:** tifpy_generative.py (`frontier_disk_growing`), tifpy_spectral.py

---

## 1. Mandat & pembeda
Semua tahap sebelumnya menyentuh dimensi tanpa **melahirkannya**:
- T3b/T4 (subdivisi simpleks): **mengawetkan** dimensi seed (mulai 2D → tetap 2D).
- T5/T5b (aliran): **menghaluskan**, tetap mengawetkan.
T8 menuntut yang beda: aturan **lokal-deterministik** dari **benih minimal** (satu
simpleks) yang membuat dimensi **muncul** dari motif lokal (pilar P3, "kun fayakun").
Kriteria: dimensi terbaca stabil TANPA aturan pernah menyebut angka dimensi.

## 2. Tiga percobaan: kegagalan yang mengajari → keberhasilan
| aturan | mekanisme | d_heat | d_Weyl | verdict |
|---|---|---|---|---|
| akresi naif | tutup 1 ridge dgn 1 vertex | 1.03 | — | ❌ FILAMEN (frontier selebar-1) |
| frontier tetap | tutup lateral, keliling konstan | 2.24 | 1.29 | ⚠️ TABUNG (estimator bertengkar) |
| **frontier membesar** | keliling ∝ jari-jari | **1.95–2.01** | **1.97–2.03** | ✅ **CAKRAM 2D sejati** |

**Diagnosis alur:**
1. Akresi naif tumbuh sebagai pita 1D — frontier tak pernah melebar. Sama seperti
   kegagalan filamen SPG (T3). Pelajaran: menutup satu wajah ≠ mengisi ruang.
2. Menutup frontier ke sampingnya (lateral) menaikkan d_heat ke ~2, TAPI d_Weyl≈1:
   ini **tabung** (keliling konstan → satu arah kompak). Kedua estimator bertengkar =
   vonis geometri palsu (persis pelajaran triangulasi T3).
3. Membuat keliling **membesar ∝ jari-jari** (sisipan vertex deterministik periodik)
   → cakram datar. **Kedua estimator sepakat di 2**, konvergen saat N naik.

## 3. Hasil kunci (aturan frontier-membesar)
Konvergensi dari SATU segitiga (benih minimal):
| N | d_heat | d_Weyl |
|---|---|---|
| 288 | 1.72 | 1.97 |
| 728 | 1.82 | 2.00 |
| 1763 | 2.01 | 1.97 |
| 3843 | 1.95 | 2.03 |

Derajat stabil ~6 (motif segitiga), estimator **menyatu** ke 2 saat N naik. Ini
**kelahiran sejati**: benih = 1 simpleks, dimensi 2 muncul dari aturan lokal yang tak
menyebut "2". Beda kualitatif dari T3b (yang mulai dari manifold 2D penuh).

## 4. Verdict & keterbatasan (jujur)
**✅ Prinsip kelahiran terbukti di 2D.** Untuk pertama kalinya sebuah aturan
lokal-deterministik dari benih minimal menghasilkan dimensi stabil yang dua estimator
sepakati — bukan mengawetkan, bukan menghaluskan.

**⚠️ Keterbatasan yang harus diakui:**
1. **Belum 4D.** Ini bukti-konsep 2D. Generalisasi ke d=4 (target D4/24-sel) belum
   diuji — "frontier membesar" di 4D jauh lebih rumit (frontier = 3-manifold).
2. **Sisipan periodik masih semi-ad-hoc.** Aturan "tiap edge ke-(ring+2) beri vertex
   kedua" deterministik & lokal, tapi bentuk spesifiknya dipilih untuk memberi
   keliling∝r. Idealnya laju sisipan muncul dari invarian lokal murni (mis. defisit
   sudut/kurvatur), bukan pola indeks. Ini utang T8b.
3. **Kovariansi (KV) belum diverifikasi formal** untuk aturan ini — perlu cek bahwa
   urutan penutupan frontier tak mengubah kelas-isomorfisme hasil (KV-2, §4 fondasi).
4. **Rambu R2/R3 belum diuji** pada keluaran ini (reduksi UV, Lorentz). Baru R1-analog
   (dimensi IR) yang lolos.

## 5. Makna: P3 hidup, dan jalan ke 4D terlihat
Kegagalan pendekatan statis (T5–T7) mengarahkan kita ke generatif, dan generatif
**bekerja** di mana statis gagal. Ini mengubah status pilar P3 dari "postulat" menjadi
"terdemonstrasi (2D)". Jalan ke 4D kini konkret: generalisasi frontier-membesar ke
motif 4-simpleks, dengan target attractor D4/24-sel dan rambu R1–R3 sebagai penyaring.

## 6. Reproduksibilitas
- `tifpy_generative.frontier_disk_growing(n_rings)` — aturan cakram 2D (teruji mandiri).
- Estimator: `tifpy_spectral.eigs_sym/d_heat_robust/d_weyl`.
- Figur: sig_T8_kelahiran_2D.png (a=tiga aturan kegagalan→keberhasilan, b=konvergensi vs N).

## 7. Agenda T8b
1. **Generalisasi 4D:** frontier-membesar pada motif 4-simpleks; target d→4 (rambu R1).
2. **Sisipan dari invarian lokal:** ganti sisipan periodik dgn aturan berbasis
   defisit-kurvatur (hilangkan sisa ad-hoc; perkuat "buta-dimensi").
3. **Uji KV formal:** konfluens urutan-penutupan (KV-2).
4. **Uji R2 (reduksi UV) & R3 (Lorentz)** pada keluaran 4D.
