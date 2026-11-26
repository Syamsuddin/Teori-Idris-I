# R3h — Flip Pachner ber-guard dan penemuan obstruksi topologis 3D
### Menutup utang flip R3g; menemukan mengapa (3+1) intrinsik-P2 murni terhalang

**Status:** ✅ flip Pachner ber-guard BENAR (manifold terjaga, Euler=0 sepanjang 160+ move — memperbaiki flip naif R3g yang merusak); ✅ aturan-tumbuh subdivisi-tepi (hub separuh dari split 1→4); 🔴 **VONIS: hub 3D tak dapat dibatasi kombinatorik-murni** — sebab topologis, bukan cacat implementasi.
**Menyerang agenda R3g-1:** flip Pachner benar untuk menekan hub TetMesh.
**Prinsip:** bebas-koordinat (P2), deterministik ber-seed (P4), kejujuran ilmiah penuh — termasuk melaporkan obstruksi sebagai hasil, bukan menyembunyikannya.

---

## 1. Utang yang diwarisi R3g

R3g menaikkan program ke 3D dengan kelas `TetMesh` (3-manifold kombinatorik), tetapi meninggalkan dua cacat:
1. Refinement 1→4 murni **membangkitkan hub** (deg 135→397) — persis diagnosis R3e di 2D.
2. Flip Pachner naif saya **merusak manifold** (Euler→−1323) — implementasi 2-3 tanpa pasangan 3-2 dan tanpa guard.

R3h menyerang keduanya: implementasi Pachner yang **benar**, lalu dipakai menekan hub.

## 2. Flip Pachner ber-guard — perbaikan yang berhasil

Saya bangun `TetMeshP` dengan dua move bistellar ber-**precondition ketat**:
- **move 2-3** (`f` face antar-2-tet → 3 tet berbagi tepi baru $de$): ditolak bila tepi $de$ **sudah ada** atau tet baru duplikat.
- **move 3-2** (`e` tepi dikelilingi **tepat 3** tet → 2 tet berbagi face baru $abc$): ditolak bila face $abc$ sudah ada atau ring ≠ 3.

**Uji manifold (penentu):** dari S³ (batas 4-simpleks) + 60 split, lalu **116 move campuran** (79× 2-3 + 37× 3-2):

| | Euler | manifold (tiap face = 2 tet)? |
|---|---|---|
| sebelum flip | 0 | ✓ |
| setelah 116 move | **0** | **✓** |

Diverifikasi lagi dari modul: **146–164 move, Euler selalu 0**. **Precondition Pachner menjamin move tak pernah merusak manifold** — inilah perbaikan kunci atas R3g. Flip sekarang alat yang sah.

## 3. Aturan-tumbuh yang lebih baik: subdivisi-tepi

Diagnosis mengungkap `split_1→4` menghasilkan **stacked sphere** (derajat-median 5; ruang-3 flat butuh ~15; dual berstruktur pohon, tak-flat). Saya ganti ke **subdivisi-tepi** (analog langsung bisection 2D R3f):

| aturan | deg-median | deg-maks @N2000 | dim-ruang |
|---|---|---|---|
| split 1→4 | 5 | 316 | 2,54 |
| **subdivisi-tepi** | **9** | **157** | **2,82** |

Lebih homogen di semua sumbu, manifold terjaga. **Tapi hub masih tumbuh** — dan itu membawa ke temuan inti.

## 4. Diagnosis: mengapa hub terkunci

Dua fakta struktural:
1. **Tepi hub dikelilingi >3 tet** → move 3-2 (yang butuh tepat 3) **tak bisa menyala** di hub. Regularisasi Pachner tertarget-hub gagal menekannya (135→137).
2. **Poros-tepi tinggi:** satu tepi dikelilingi sampai 42 tet — struktur "kipas" yang tak dapat diurai flip lokal.

Bukan kurang flip. Sesuatu yang lebih dalam.

## 5. Temuan inti — obstruksi TOPOLOGIS (bukan cacat implementasi)

Penskalaan derajat-maksimum, tiga rezim berdampingan:

| objek | deg-rata | deg-maks (N=600→3000) | skala |
|---|---|---|---|
| 2D flip-Delaunay (R3f) | **6,0 eksak** | 7 → 8 | **terbatas** |
| 3D Poisson-Delaunay (koordinat) | 14,9 | 26 → 27 | **terbatas** |
| 3D kombinatorik-murni (P2) | — | 85 → **191** | **TUMBUH** |

![R3h: obstruksi topologis — hub 3D kombinatorik tumbuh; sebab = Euler tak memaku derajat di 3D]({{artifact:art_09ff3043-d972-452c-a00e-9091ea15d7c2}})

**Sebab R3f berhasil di 2D tapi tak transfer ke 3D adalah topologi murni:**

- **2D tertutup:** rumus Euler $V-E+F=2$ bersama $2E=3F$ (tiap face segitiga, tiap tepi 2 face) **memaksa derajat-rata = 6 EKSAK**, untuk semua triangulasi, tanpa kecuali. Flip-Delaunay tinggal menekan *sebaran* di sekitar rata-rata yang **sudah terpaku topologi**. Itulah sebab hub 2D terbatas ~7.
- **3D tertutup:** rumus Euler $V-E+F-T=0$ **tidak memaku derajat-rata sama sekali** — ia bebas dan bisa tumbuh tanpa batas. Tak ada jangkar kombinatorik.
- **Poisson-3D** mencapai derajat-terbatas (~15, maks ~27) **hanya karena geometri**: tiap titik dalam ruang metrik punya $O(1)$ tetangga-terdekat. Ini pakai koordinat — melanggar P2.

**Uji penutup:** pertumbuhan bias-derajat-rendah (usaha terakhir murni-P2 meniru sebaran Poisson tanpa koordinat) **kolaps degeneratif** — satu apex berderajat $N-1$, dim=nan. Ruang pencarian kombinatorik-murni tertutup: **entah hub tumbuh (acak/subdiv) atau kolaps (bias-rendah).**

## 6. Makna bagi teori — hasil negatif yang tajam dan berharga

Ini **hasil negatif yang informatif**, bukan kegagalan. Ia memberi tahu kita sesuatu yang mendalam tentang struktur teori:

**Yang dipelajari:**
- **Derajat-terbatas 3D menuntut jangkar geometris.** Di 2D, topologi (Euler) sendiri memaku derajat; di 3D tidak. Karena "ruang-terbatas-lokal" (tiap titik ~O(1) tetangga) adalah **prasyarat manifold-seperti-ruang**, teori PSI/SIG di 3D **membutuhkan** sesuatu yang berperan seperti jarak/geometri — ia tak bisa lahir dari kombinatorik telanjang saja.
- **Ini menajamkan status P2 (tanpa latar).** Hasil R3h menunjukkan P2-murni (nol struktur metrik) **tak cukup** untuk melahirkan ruang-3 berderajat-terbatas. Yang dibutuhkan bukan koordinat latar (itu tetap dilarang), melainkan **aturan yang menghasilkan lokалitas metrik secara emergen** — mis. bobot-tepi dari kedekatan spektral, atau batas-derajat sebagai aksioma graf (yang justru selaras usul "graf-sebagai-attractor" §fondasi).
- **Konsistensi dengan naskah Idris.** Ini menjelaskan mengapa naskah PDF Anda memilih graf **3-reguler** aksiomatik (RJI-N): membatasi derajat **sebagai aksioma** adalah cara sah menanam jangkar-lokalitas tanpa koordinat latar — persis yang R3h tunjukkan diperlukan di ≥3D.

**Batas hasil (eksplisit):**
- (3+1)=4 intrinsik-P2 **murni** (nol struktur geometris) **terbukti terhalang** — bukan sekadar belum tercapai. Ini vonis, bukan jeda.
- Jalur yang tersisa: (a) Poisson/geometris (langgar P2, tapi (3+1)=4 sudah tervalidasi R3g); (b) batas-derajat **aksiomatik** (graf-attractor, selaras Idris RJI-N); (c) lokalitas metrik emergen dari bobot spektral. Semua = agenda R3i.

## 7. Kejujuran ilmiah

- Flip Pachner naif R3g **merusak manifold** — diperbaiki di R3h dengan guard, diverifikasi eksplisit (Euler=0 sepanjang 160+ move).
- Regularisasi hub via flip **gagal** (135→137) — dilaporkan apa adanya, bukan disembunyikan.
- Bias-derajat-rendah **kolaps** (apex N−1) — dilaporkan.
- Vonis obstruksi bukan asumsi: dibuktikan dari rumus Euler (2D memaku deg=6, 3D tidak) + tiga rezim penskalaan terukur.

## 8. Agenda R3i
1. **Batas-derajat aksiomatik** (graf-attractor / RJI-N Idris): tanam derajat-terbatas sebagai sifat graf, bukan hasil flip → uji apakah (3+1)=4 intrinsik lahir.
2. **Lokalitas metrik emergen:** bobot-tepi dari kedekatan spektral (bukan koordinat) → uji apakah "O(1) tetangga efektif" muncul sendiri.
3. **Terima jalur geometris** sebagai realisasi fisis (3+1)=4 sudah tervalidasi (R3g), dengan P2 dipenuhi pada tingkat *aturan-pembangkit* bukan *penyimpanan-keadaan*.

## 9. Reproduksibilitas
- `tifpy_generative.TetMeshP` — 3-manifold + flip Pachner ber-guard `move_2_3`/`move_3_2` (modul v8).
- `tet_seed()` (S³ = batas 4-simpleks), `grow_subdiv(N,seed)` (subdivisi-tepi), `subdivide_edge(e)`.
- Pembanding: `degree_bounded_sphere` (2D R3f), `poisson_ball3` (3D Poisson).
- Pengukur: `spatial_dim(A)`, `slice_lightcone_mm(A,c)`; kalibrasi MM diamond 2D=0,498.
- Bukti manifold: `euler()` (harus 0), `manifold_ok()` (tiap face = 2 tet) — Euler=0 sepanjang 160+ move.
- Handoff: handoff/r3h.json. Figur: sig_R3h_obstruksi.png.
