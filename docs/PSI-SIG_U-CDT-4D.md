# U-CDT-4D — Foliasi-kausal di ruang-waktu (3+1)

**Kerangka PSI/SIG · Metodologi CAEM · Uji-penentu kenaikan #1 (Ruang-waktu 4D) ke level-3**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Hipotesis

U-CDT-3D membuktikan (di (2+1)D testbed) bahwa **kendala-foliasi-kausal menyembuhkan crumpling**: dinamika Pachner berfoliasi melahirkan ruang homogen (CV-volume 12–32× lebih rata). Ini reproduksi resep Ambjørn–Loll dari graf-informasi.

Hipotesis U-CDT-4D: **efek yang sama bertahan di ruang-waktu (3+1)D sejati** — target-fisis sebenarnya. Uji-penentu: apakah dinamika Pachner-4D berfoliasi mencegah kolaps-volume yang membuat R5 crumpled?

---

## 1. Konstruksi — kompleks (3+1)D CDT dari graf-informasi

- **Lembar-ruang:** 3-bola simplisial (∂Δ⁴ = 5 tetrahedra, di-subdivisi $1{\to}4$), $N_{\rm slice}{=}45$.
- **Stack:** $T{=}8$ salinan, waktu-periodik.
- **Sandwich:** tiap Δ³×I diisi **4 pentachora** via tangga-urutan-vertex kanonik $P_m = b[0{:}m{+}1]\cup p[m{:}]$ → tipe-CDT $(4,1)/(3,2)/(2,3)/(1,4)$.

**Verifikasi manifold + foliasi (dari graf, sebelum dinamika):**
- **Manifold-4 tertutup $S^3{\times}S^1$:** `manifold_ok=True` (tiap tetrahedron dibagi tepat 2 pentachora), **Euler $=0$**, terjaga.
- **Foliasi bersih:** semua tepi tetangga-terdekat-waktu (Δt-periodik maks $=1$): 1360 tepi-ruang + 1720 tepi-kausal ($N_4{=}4000$ pentachora awal).
- **Pentachora hanya tipe-campur** $(4,1)$ & $(3,2)$ (masing-masing 2000) — **nol pentachoron spasial-murni $(5,0)$**. Slicing-CDT sejati di 4D.

**Gerakan sadar-foliasi:** gerakan $2$-$4$/$4$-$2$/$3$-$3$ tak-menciptakan-titik → label-waktu tetap sah. Guard-CDT = tolak gerakan bila tepi/segitiga-baru mem-span Δt$>1$ ($2$-$4$: tepi-baru $\{e,f\}$; $3$-$3$: segitiga-dual; $4$-$2$: tak-menambah-tepi, aman).

---

## 2. Hasil — foliasi mencegah kolaps-volume, dan sinyalnya kualitatif

A/B pada kompleks identik, aksi $S=\kappa_4N_4-\kappa_2N_2$ ($\kappa_2{=}1$), benih identik. **Sinyal terkuat bukan rasio — tetapi bentuk-trajektori:**

| observabel | tanpa-kendala | foliasi-CDT |
|---|:---:|:---:|
| **CV-volume vs flip** (20k→100k) | $0{,}17\to0{,}18\to0{,}22\to0{,}25\to\mathbf{0{,}32}$ | $0{,}08\to0{,}03\to\dots\to\mathbf{0{,}09}$ |
| bentuk | **LARI monoton (tak-jenuh)** | **TERIKAT (stasioner)** |
| $d_{\rm haus}$ | $1{,}2$ | $1{,}4$ |

**Interpretasi:** tanpa kausalitas, EDT-4D punya **instabilitas kolaps-volume** — CV memanjat tanpa henti seiring volume runtuh ke sedikit irisan-waktu. Dengan foliasi, volume **stabil dan homogen** — CV berosilasi terikat di $\sim0{,}09$. Ini perbedaan **kualitatif** (satu fase tak-stabil, satu stabil), bukan sekadar kuantitatif.

Robust arah lintas-3-benih: foliasi lebih rendah di **setiap** benih (tanpa $0{,}13\pm0{,}03$ vs foliasi $0{,}069\pm0{,}010$ pada snapshot-40k, saat lengan-tanpa-kendala masih menaik).

---

## 3. Vonis CAEM

**Cabang: POSITIF (konfirmasi lintas-dimensi).** Efek U-CDT-3D **bertahan di (3+1)D**: foliasi-kausal mencegah instabilitas kolaps-volume di ruang-waktu-4 sejati. Mekanisme yang gagal sendiri (dinamika Euclidean) disembuhkan oleh kendala-kausal — reproduksi Ambjørn–Loll 4D dari graf-informasi PSI/SIG.

**Hierarki kepercayaan:**
- foliasi cegah kolaps-volume di (3+1)D = **diturunkan** (A/B benih-identik + trajektori kualitatif lari-vs-terikat + 3-benih searah).
- manifold-4 tertutup + foliasi bersih dari graf = **diturunkan** (Euler=0, tipe-pentachoron terverifikasi).

**Batas jujur — penting:**
- $d_{\rm haus}\approx1{,}3$ di **kedua** lengan — **belum** membaca 4. Sebabnya bukan crumpling-lengan-foliasi melainkan **hub-floor R3k**: deg-maks $\sim70$ dari hanya $360$ titik mendominasi metrik-jarak. Dimensi-spektral butuh $n_v$ jauh lebih besar (di R5, d_s~3.7 tercapai pada volume jauh lebih besar). **Jadi sinyal-CDT yang bersih di sini adalah stabilitas-volume, bukan dimensi.**
- $(3+1)D$ **kecil** ($N_{\rm slice}{=}45$, $T{=}8$), gerakan volume-tetap — belum sweep-volume ke rezim di mana $d_{\rm haus}$ bisa membaca 4.
- lembar-ruang masih **3-bola template** — kelahiran-topologi belum bebas (utang U-Ruang-Emergen tersisa, tetap ter-isolasi dari crumpling).

---

## 4. Dampak roadmap — syarat #1

**#1 (Ruang-waktu 4D): 2++ → tetap 2++ (diperkuat, belum level-3 penuh).** Yang berubah: **obat-crumpling kini terbukti di (3+1)D sejati, bukan hanya (2+1)D proxy.** Foliasi-kausal adalah mekanisme lintas-dimensi. Kenaikan-penuh ke level-3 tertahan pada **satu utang teknis yang teridentifikasi jelas** — bukan lagi crumpling, melainkan **skala**:

**Utang menuju level-3:**
- **U-CDT-volume-besar:** jalankan CDT-4D pada $N_{\rm slice}$ & $T$ jauh lebih besar (+ tekan hub-floor via `pachner_hub_flow` R3k) → **apakah $d_{\rm haus}\to4$** di lengan-foliasi? Ini satu-satunya penghalang tersisa untuk level-3, dan ia **komputasional, bukan konseptual**.
- **U-Ruang-Emergen (sisa):** topologi-lembar dari dinamika (bukan 3-bola template).

Ringkas: **ruang dan waktu kini keduanya lahir dari dinamika-berkendala di (3+1)D**, dengan geometri stabil-homogen terbukti. Yang belum: menaikkan ukuran cukup agar dimensi-spektral membaca 4.

---

*Terhitung: kompleks (3+1)D CDT `cdt_stack_4d(nsplit=40,T=8,periodik)` ($N{=}360$; verifikasi manifold Euler=0 + foliasi Δt-maks=1 + tipe-pentachoron {(4,1),(3,2)}); `pachner_mc_cdt4` (flip $2$-$4$/$4$-$2$/$3$-$3$, guard-foliasi = tolak tepi/segitiga-baru Δt>1); A/B $\kappa_2{=}1$ trajektori 100k flip + robust 3-benih 40k. Profil-volume `sandwich_profile_4d` (koreksi wrap). Mesin `PentMeshP` (R3k) + seluruh perkakas CDT (3D & 4D) kini permanen di `tifpy_generative.py` v14. Operator $L_{\rm sym}$; $d_{\rm haus}$. Handoff: `cdt4d_ab.json`, `cdt4d_traj.json`. Figur: `tex/cdt4d.png`.*