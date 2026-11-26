# PSI-SIG — Ikhtisar Master: Peta Perjalanan T3 → Uji Tumpukan
### Dari "apakah dimensi bisa diukur?" ke "apakah spacetime bisa lahir?"

**Kerangka:** Postulat Supremasi Informasi (PSI) diuji lewat Spectral Information Graph (SIG).
**Prinsip:** falsifiabilitas di atas keindahan. Setiap tahap punya vonis: ✅ positif, ❌ negatif,
⚠️ sebagian/utang, 🔴 negatif struktural.
**Empat pilar (tak tersentuh sepanjang perjalanan):** P1 informasi=distingsi/relasi; P2 tanpa
latar ruang/waktu; P3 generatif & timeless (kovarian urutan-tumbuh); P4 deterministik.
**Alat:** operator L_sym=I−D^(−1/2)AD^(−1/2); triangulasi tiga estimator dimensi spektral
(d_heat, d_weyl, d_haus) + d_heat_kpm (KPM Chebyshev, untuk N besar).

---

## 0. Peta satu-baris
> T3 (aturan tumbuh gagal) → T3b/T4 (dimensi bisa **diawetkan**) → T5–T7 (dimensi **tidak
> terseleksi** oleh dinamika lokal/entropi) → Planck/WhiteHole/InfoEnergi (fondasi fisis
> **benih**) → T8–T8d (dimensi bisa **dilahirkan**, 2D lalu 3D, buta-latar) → Uji Tumpukan
> (3D+waktu **merakit** jadi 4D Euclidean) → **R3 (lorentzianisasi — belum, target berikut).**

---

## 1. FASE A — Dapatkah dimensi diukur & diawetkan? (T3–T4)

| Uji | Pertanyaan | Hasil | Vonis |
|---|---|---|---|
| **T3** | Aturan tumbuh spektral (SPG) → manifold? | Tiga rezim gagal (Hub/Filamen/Ekspander); klastering tinggi menekan d→1 | ❌ |
| **T3b** | Subdivisi simpleks awetkan dimensi? | 2D→2, 3D→3 (tapi hanya **mengawetkan** benih) | ✅ (pengawetan) |
| **T4** | 4-manifold Kuhn membaca d=4? | n2→2.02, n3→3.03, n4→4.14 (pengawetan sempurna) | ✅ (pengawetan) |

**Pelajaran Fase A:** alat ukur **tervalidasi** (kisi hiperkubik d=1..4 terbaca benar). Dimensi
tinggi bisa **diawetkan** oleh subdivisi/refinement. Tapi belum ada aturan yang **memilih** atau
**melahirkan** dimensi — baru mengawetkan yang sudah ditanam.
*Artefak: PSI-SIG_T4_4manifold_formal.md, tifpy_kuhn.py, tifpy_simplicial.py.*

## 2. FASE B — Apakah dinamika MEMILIH d=4? (T5–T7) — semua negatif

| Uji | Mekanisme seleksi diusulkan | Hasil | Vonis |
|---|---|---|---|
| **T5** | Aliran Forman-Ricci konservatif | Tak ada attractor; dimensi awal terawetkan | ❌ |
| **T5b** | KPM + aliran flat (non-konservatif) | Aliran **mengawetkan**, bukan **memilih** | ❌ definitif |
| **T6** | Variasional (aksi dua-suku) | d*=4 hanya fine-tuned (g∈[0.5,1]) | ⚠️ fine-tuned |
| **T6b** | Tutup penyetelan? | Degenerasi titik-tetap; enam fungsional beri d=2,5,6 tersebar | 🔴 struktural |
| **T7** | Entropik / graf acak (ER) | Graf acak bukan manifold; d liar | 🔴 |

**Pelajaran Fase B — temuan besar yang negatif:** **dinamika lokal & entropi TIDAK memilih
d=4.** Ini bukan kegagalan sepele — ia menutup seluruh keluarga "d=4 muncul dari
meminimalkan sesuatu". Diperkuat oleh **masalah entropi Kleitman–Rothschild** (kombinatorik:
graf khas didominasi struktur tiga-lapis ~2^(N²/4), bukan manifold). **Kesimpulan
mengarahkan:** kalau dimensi tidak diseleksi, ia harus **dilahirkan** oleh aturan generatif
deterministik-lokal (kembali ke P3). Inilah pivot ke Fase D.
*Artefak: PSI-SIG_T5/T5b/T6/T6b/T7 docs.*

## 3. FASE C — Fondasi fisis: rezim Planck, White Hole, Info-Energi

| Analisis | Temuan inti | Vonis |
|---|---|---|
| **Planck** | Kisi statis GAGAL reduksi dimensi (d_s→0.06 UV, bukan →2); reduksi 4→2 = efek **dinamis**. Dispersi linear skala-Planck **tertekan** GRB 090510; panjang minimal → cutoff UV alami | ✅ fondasional + prediksi terukur |
| **White Hole** | Benih SIG = lubang putih terukur (korelasi lahir/jarak=1.000; benih=singularitas masa-lalu; entropi naik monoton). Kebal ketakstabilan Eardley via P2 | ✅ (analog kausal Euclidean) |
| **Info-Energi** | Landauer @T_Planck: 1 bit = ln2·E_P. Holografi emergen (bulk r^1.73, frontier r^0.90). Panah termodinamika = arah tumbuh | ✅ + utang (suhu belum konstan) |
| **Sintesis benih** | #1 Teorema Benih Tunggal (benih unik: birth=0 ∧ past=0); #2 Panah Tunggal (waktu=energi=entropi=kausalitas satu panah); #3 jejak termal (konjektur) | ✅✅⚠️ |

**Pelajaran Fase C:** tiga garis independen (Planck=UV dekat benih, WhiteHole=benih
singularitas-lalu, InfoEnergi=benih entropi-terendah) menunjuk **satu objek: BENIH** sebagai
titik "kun". **Panah waktu** lahir di sini (urutan-tumbuh) — bahan yang nanti krusial untuk R3.
Tiga rambu terukur diangkat ke fondasi: **R1** (d_s→4 IR), **R2** (d_s→2 UV), **R3** (Lorentz IR).
*Artefak: PSI-SIG_Planck.md, PSI-SIG_Info_Energi.md, PSI-SIG_Sintesis_benih.md; Fondasi v0.3.*

## 4. FASE D — Dapatkah dimensi DILAHIRKAN? (T8–T8d) — inti terobosan

| Uji | Konstruksi | Hasil | Buta-latar (P2)? | Vonis |
|---|---|---|---|---|
| **T8** | Frontier-disk membesar | Cakram 2D sejati (d_heat=2.01, d_weyl=1.97); aturan tak menyebut "2" | ✅ ya | ✅ **kelahiran 2D** |
| **T8b** | Kurvatur κ=0 ⇔ 6 tetangga | 2D principled (utang ad-hoc lunas); 3D naif GAGAL (cangkang berongga) | ✅ ya (2D) | ✅ 2D / 🔴 3D |
| **T8c** | Frontier ∝ r^(d−1) (onion) | Obstruksi 3D **tertembus**: 3D→2.67, 4D→3.57, d memanjat dgn N | ⚠️ pakai koordinat | ✅ syarat / ⚠️ semi-embed |
| **T8d** | Bola 3D **intrinsik** (kombinatorik murni) | d memanjat→3 (d_heat 2.34→2.82, d_weyl→2.98) **tanpa koordinat** | ✅ **ya** | ✅ **kelahiran 3D buta-latar** |

**Pelajaran Fase D — terobosan:** dimensi **bisa dilahirkan** dari aturan generatif buta-latar.
2D (T8) dan 3D (T8d) keduanya lahir intrinsik — bukan diawetkan (Fase A), bukan diseleksi
(Fase B, yang gagal). Obstruksi 3D T8b terbukti bukan penghalang prinsipil, melainkan syarat
teknis (frontier ∝ r^(d−1)) yang kini terpenuhi. **P3 terdemonstrasi untuk 2D & 3D.**
*Artefak: PSI-SIG_T8/T8b/T8c/T8d docs; tifpy_generative.py (frontier_disk_growing,
curvature_disk, onion_ball, intrinsic_ball_3d).*

## 5. FASE E — Uji Tumpukan: apakah 4D = 3D + waktu?

**Pertanyaan user:** kita punya ruang 3D (T8d) + panah waktu (Sintesis §2) — bukankah
4D = 3D + waktu? **Konstruksi:** ruang-3D ditumpuk sepanjang arah-waktu-tumbuh → graf (3+1).

| Uji | Hasil | Vonis |
|---|---|---|
| Konvergensi d_s dgn N | N=20736 → **d_s=4.02** (overshoot 4.6→4.0 khas ukuran-hingga) | ✅ d_s=4 |
| Kokoh thd ketebalan-waktu | w_t=0.3/1.0/3.0 semua → 4.71 (identik) | ✅ bukan fine-tuning |

**Pelajaran Fase E — jujur:** ✅ ruang-3D + panah-waktu **merakit** jadi d_s=4, mendukung R1.
Tapi ini **4D EUCLIDEAN** (tanda ++++). Ini **perakitan**, hampir tautologi (dim produk =
jumlah dim faktor), **bukan kelahiran**. Belum ada tanda Lorentzian, kerucut cahaya, kausalitas
hiperbolik. **Analogi:** kerangka geometris benar, tapi belum "hidup".
*Artefak: PSI-SIG_UjiTumpukan_3plus1.md, sig_Euclidean_vs_Lorentzian.png.*

## 6. Neraca jujur — apa yang PUNYA vs BELUM

**PUNYA (terukur, tervalidasi):**
- Alat ukur dimensi spektral tervalidasi (kisi d=1..4).
- Dimensi bisa diawetkan (T4) DAN dilahirkan buta-latar (T8 2D, T8d 3D).
- Fondasi fisis benih (Planck/WH/InfoEnergi) + panah waktu tunggal.
- Perakitan 4D Euclidean dari 3D+waktu (uji tumpukan).
- Prediksi terukur (dispersi GRB, cutoff UV) + tiga rambu falsifikasi R1/R2/R3.

**BELUM (utang terbuka, jujur):**
- 🔴 **R3 — tanda Lorentzian:** graf masih Euclidean; tak ada kerucut cahaya/kausalitas
  hiperbolik. **Ini utang yang MENENTUKAN** — pemisah antara "kerangka 4D" & "spacetime hidup".
- ⚠️ 4D **intrinsik** (buta-latar): T8d baru 3D; 4D intrinsik + kurvatur d-D belum.
- ⚠️ Dinamika: dimensi belum tepat (efek N; butuh KPM N besar utk d→4.0 definitif).
- ⚠️ Konjektur #3 (jejak termal reduksi-dimensi) belum terkonfirmasi.
- Beban §7 fondasi: Born rule (§7.2b), Bell/superdeterminisme (§7.1), gap Kolmogorov (§7.3).

## 7. Mengapa R3 adalah target yang benar (bukan D4)
Target lama **D4/24-sel** adalah 4D **Euclidean** simetris (jenis-a: ++++). Uji tumpukan
menunjukkan 4D Euclidean itu **murah** (perakitan). Fisika sejati menuntut 4D **Lorentzian**
(jenis-b: −+++). Sejarah gravitasi kuantum menegaskan: **CDT** (Causal Dynamical Triangulations)
berhasil dapat d_s→4 (IR) & →2 (UV) — persis R1+R2 — **justru karena** memisahkan waktu
(Lorentzian, 3+1); pendahulunya **DT Euclidean gagal** (geometri degenerat). **Maka fokus
berpindah dari "kejar bola-4 D4" ke "lorentzianisasi (3+1)".**

## 8. Serangan R3 — rencana konkret (fase berikutnya)
1. **Tanda terbalik:** ganti edge-waktu simetris → operator d'Alembert diskret (∂_t² tanda −);
   cek spektrum & apakah dinamika beralih dari difusi (parabolik) ke gelombang (hiperbolik).
2. **Struktur kerucut cahaya:** definisikan orde kausal dari urutan-tumbuh (causal set); cek
   muncul-tidaknya pembagian masa-lalu / masa-depan / tak-terhubung.
3. **(3+1) buta-latar penuh:** ganti kisi kubik uji tumpukan dgn intrinsic_ball_3d (T8d)
   sebagai irisan ruang, tumpuk sepanjang waktu-tumbuh nyata.
4. **Verifikasi rambu:** setelah Lorentzian, cek R1 (d_s→4 IR) & R2 (d_s→2 UV) bertahan —
   inilah uji falsifikasi terkuat (reproduksi hasil CDT dari postulat informasi).

## 9. Status peta jalan
```
FASE A  T3❌  T3b✅  T4✅              (dimensi diawetkan)
FASE B  T5❌ T5b❌ T6⚠️ T6b🔴 T7🔴     (dimensi TAK diseleksi — keluarga tertutup)
FASE C  Planck✅ WhiteHole✅ InfoEnergi✅ Sintesis✅✅⚠️  (fondasi benih + panah waktu)
FASE D  T8✅(2D)  T8b✅(2D)/🔴(3D naif)  T8c✅(syarat)  T8d✅(3D intrinsik)  (dimensi DILAHIRKAN)
FASE E  UjiTumpukan✅ (4D Euclidean = 3D+waktu, perakitan)
────────────────────────────────────────────────
BERIKUT  R3 — lorentzianisasi (3+1): Euclidean → kerucut cahaya + kausalitas
```
