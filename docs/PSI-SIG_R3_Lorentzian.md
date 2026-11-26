# R3 — Uji Lorentzian: apakah orde-tumbuh SIG melahirkan kerucut cahaya?
### Mesin causal-set (Myrheim–Meyer) tervalidasi; orde-tumbuh SIG BELUM Lorentzian (negatif terdiagnosis)

**Status:** 🔴 NEGATIF terdiagnosis — orde-tumbuh naif degenerat (dim_Lorentz=2.0, mendekati rantai)
**Prinsip:** tanpa asumsi ad-hoc — TIDAK menempel tanda minus (tolak rotasi Wick); tanda
Lorentzian harus MUNCUL dari orde kausal, dikalibrasi dari ground-truth Minkowski.
**Rujukan:** PSI-SIG_Ikhtisar_Master §7-8, PSI-SIG_Fondasi §6.3 (R3), PSI-SIG_UjiTumpukan (4D Euclidean)
**Landasan:** causal set theory (Bombelli–Lee–Meyer–Sorkin); estimator dimensi Myrheim–Meyer.

---

## 1. Strategi non-ad-hoc
R3 menuntut invariansi Lorentz emergen (kerucut cahaya, kausalitas). Kita **menolak** dua jalan curang:
- **Rotasi Wick (t→i·t):** menempel tanda minus dgn tangan — mengandaikan Lorentzian sejak awal.
- **Menyetel parameter** sampai angka cocok.

Sebaliknya: **causal set theory** menyatakan struktur Lorentzian bisa **direkonstruksi** dari
orde parsial sebab-akibat + hitungan (*Order + Number = Geometry*, teorema Hawking–Malament).
Kita punya kedua bahan: **orde** (urutan-lahir dari benih, Panah Tunggal) & **jumlah** (hitungan node).
Estimator **Myrheim–Meyer**: dimensi spacetime dibaca dari **fraksi pasangan-terurut-kausal**.

## 2. Kalibrasi dari ground-truth (nol rumus hafalan)
Sprinkle Poisson N titik ke interval Alexandrov (diamond) Minkowski d-dim; relasi A≺B dihitung
LANGSUNG dari metrik −+++ (timelike future: Δt>0 ∧ Δt²>|Δx|²). Fraksi-terurut interval:

| d_spacetime | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| fraksi-terurut | 0.4996 | 0.2272 | 0.1039 | 0.0395 |

(2D = 0.50 eksak Myrheim–Meyer — validasi kalibrasi.) Kurva ini = acuan pembacaan dimensi.

## 3. Validasi mesin — Poisson benar, kisi rusak
Pipa interval-Alexandrov yang **sama** pada dua sumber:

| sumber | d=2 | d=3 | d=4 |
|---|---|---|---|
| **Poisson** (invarian-Lorentz) | 2.04 | 2.90 | 3.82 | ✅ benar |
| **kisi teratur** (Lorentz rusak) | 2.00 | 2.26 | 2.67 | ❌ undershoot |

**Temuan penting:** estimator MM **hanya** akurat pada sprinkling **invarian-Lorentz** (Poisson).
Kisi teratur melanggar invariansi Lorentz → dimensi terbaca rendah. Ini bukan cacat estimator;
ini justru **uji lakmus Lorentz** — sumber yg tak-invarian ketahuan.

## 4. Hasil SIG — negatif terdiagnosis
Orde kausal dari graf-tumbuh SIG (A≺B iff ada lintasan naik-lahir; transitive closure):

| konstruksi | N | fraksi-terurut | dim_Lorentz | tinggi-rantai | Mink. prediksi |
|---|---|---|---|---|---|
| disk 2D (T8) | 1763 | 0.6249 | **2.00** | 163 | 2D:42 / 4D:6.5 |
| bola 3D intrinsik (T8d) | 2056 | 0.6080 | **2.00** | 85 | 2D:45 / 4D:6.7 |

**Vonis:** dim_Lorentz = 2.0 **terlepas** dari dimensi ruang (2D & 3D sama). Fraksi-terurut 0.62
> 0.50 (nilai 2D) — causal set kita **lebih terurut dari Minkowski 2D**, mendekati **rantai total**.

## 5. Diagnosis (akar masalah, bukan gejala)
Tinggi-rantai 163 (disk 2D) — padahal Minkowski 2D pun cuma memprediksi ~42, dan 4D ~6.5.
Causal set kita **jauh terlalu tinggi/dalam-waktu**. Akarnya: kami menyamakan **urutan-lahir**
(orde TOTAL) dgn **orde kausal** (orde PARSIAL). Transitive closure atas semua edge naik-id
menjadikan node-luar keturunan HAMPIR SEMUA node-dalam — termasuk edge **spasial dalam-shell**
yg seharusnya **spacelike (tak-terkait)**, bukan timelike.

**Inti kegagalan:** orde-tumbuh naif tidak punya **kerucut cahaya berkecepatan-hingga**. Semua
yg lahir lebih dulu jadi "masa lalu" semua yg lahir kemudian — itu waktu absolut Newton, BUKAN
kausalitas Lorentz. Analог dgn obstruksi 3D T8b: struktur benar butuh SYARAT yg belum dipenuhi.

## 6. Verdict jujur
- 🔴 **R3 belum terpenuhi.** Orde-tumbuh naif SIG **bukan** causal set Lorentzian — ia degenerat
  ke rantai (waktu absolut), membaca dim_Lorentz=2.0 palsu.
- ✅ **Mesin uji tervalidasi & falsifiabel.** MM + kalibrasi Poisson membedakan Lorentz-sejati
  (Poisson benar) dari yg-bukan (kisi & SIG rendah/degenerat). Ini alat yg tajam untuk fase depan.
- ✅ **Diagnosis presisi (seperti T5–T7, T8b):** akar = tak ada kerucut-cahaya berkecepatan-hingga;
  orde-lahir ≠ orde-kausal. Ini menunjuk syarat konkret berikutnya, bukan jalan buntu.
- **NOL ad-hoc:** tak ada tanda minus ditempel; vonis dibaca dari ground-truth.

## 7. Syarat yang harus dipenuhi (agenda R3b)
Dari diagnosis §5, causal set Lorentzian sejati menuntut:
1. **Kerucut cahaya berkecepatan-hingga:** A≺B hanya jika B dalam jangkauan c·Δt dari A —
   BUKAN semua node lahir-kemudian. Pisahkan edge spasial (dalam-irisan, spacelike) dari
   temporal (antar-irisan). (Validasi §3: tumpukan+kerucut 1+1→2.00 benar.)
2. **Sprinkling ~invarian-Lorentz:** hindari keteraturan kisi (yg menekan dim). Pertumbuhan
   stokastik-terkendali atau irisan Poisson.
3. **Rasio-aspek diamond:** tinggi-rantai ~ N^(1/d), bukan ~jumlah-shell. Frontier harus
   melebar cukup cepat relatif laju-tumbuh-waktu (kaitan ke syarat T8c frontier ∝ r^(d−1)).
4. **d'Alembertian Benincasa–Dowker:** setelah orde kausal benar, ganti Laplacian→operator
   kausal diskret; cek difusi (parabolik) → gelombang (hiperbolik).

## 8. Makna bagi teori
Uji tumpukan memberi 4D **Euclidean** (murah). R3 menunjukkan lompatan ke **Lorentzian**
tidak gratis: orde-lahir kita — meski memberi *panah waktu* (Fase C) — masih **waktu absolut**,
belum **waktu relativistik berkerucut-cahaya**. Ini memurnikan pemahaman: Panah Tunggal
menyelesaikan *arah* waktu (termodinamika), TAPI belum *struktur kausal* waktu (relativitas).
Keduanya beda, dan R3 mengungkap jurang itu dgn tajam — persis nilai falsifiabilitas.

## 9. Reproduksibilitas
- Kalibrasi: `sprinkle_interval_frac(d,N)` (diamond Poisson, metrik −+++ langsung).
- Estimator: `interval_order_frac` (fraksi-terurut interval Alexandrov) + `mm_dim2` (interpolasi).
- SIG: `causal_order_from_growth` (transitive closure orde-lahir); `chain_height_width` (diagnosis).
- Validasi: `stack_causal_DAG` (kerucut c=1, 1+1→2.00) & `poisson_causal_DAG` (2/3/4→2.04/2.90/3.82).
- Figur: sig_R3_causalset.png (a=validasi Poisson vs kisi, b=SIG rantai degenerat).
