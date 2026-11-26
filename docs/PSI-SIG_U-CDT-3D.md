# U-CDT-3D — Foliasi-kausal menyembuhkan crumpling

**Kerangka PSI/SIG · Metodologi CAEM · Frontier tunggal utang #1 (Ruang-waktu 4D)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Hipotesis, dan mengapa ini uji-penentu

Dua mekanisme kelahiran-ruang gagal **sendiri-sendiri** (U-Ruang-Emergen):
- **Mekanisme-1** (dinamika Pachner Euclidean-murni $e^{-S}$): **crumpled** di semua $\kappa_1$ — hub-raksasa, $d_{\rm haus}\ll3$.
- **Mekanisme-3** (kausalitas murni, sprinkling): beri **waktu** tapi **non-lokal** — tak beri ruang-manifold.

Hipotesis U-CDT-3D: **keduanya berhasil BERSAMA.** Resep Ambjørn–Loll (Causal Dynamical Triangulations) adalah satu-satunya obat crumpling yang terbukti di literatur — foliasikan triangulasi secara kausal, lalu biarkan gerakan-Pachner bekerja **hanya di dalam foliasi**. Dinamika menyumbang fluktuasi; kausalitas menyumbang jangkar-lokalitas (yang teorema R3h buktikan **perlu** di ≥3D).

**Uji ini bersih secara-eksperimen:** kompleks-benih identik, aksi identik ($S=\kappa_3N_3-\kappa_1N_1$, $\kappa_1{=}2{,}0$ — titik ter-crumpled di Mek-1), benih identik, gerakan identik. **Satu-satunya beda:** apakah gerakan yang melanggar foliasi ditolak.

---

## 1. Konstruksi — kompleks (2+1)D CDT dari graf-informasi

Testbed (2+1)D (lebih ringan dari (3+1)D, cukup untuk memisahkan fase):
- **Lembar-ruang:** bola-2D simplisial (ikosahedron ter-subdivisi $1{\to}4$), $N_{\rm slice}{=}162$ titik.
- **Stack:** $T{=}8$ salinan-lembar, waktu-periodik.
- **Sandwich:** tiap pasang-lembar-berdekatan diisi **dekomposisi-prisma terurut** (diagonal-by-role) → merekat jadi 3-manifold tertutup.

**Verifikasi manifold + foliasi (sebelum dinamika):**
- `manifold_ok=True`, Euler $=0$, terjaga sepanjang.
- Semua tepi **tetangga-terdekat-waktu** (Δt-periodik maks $=1$): 2880 tepi-ruang (Δt=0) + 3852 tepi-kausal (Δt=1).
- Jenis-tet: **hanya (3,1) dan (2,2)** — nol tet spasial-murni (4,0). Ini slicing-CDT sejati.

**Gerakan sadar-foliasi:** gerakan $2$-$3$/$3$-$2$ tak-menciptakan-titik, jadi label-waktu tetap sah. Satu-satunya risiko-pelanggaran: tepi-baru $\{d,e\}$ dari gerakan $2$-$3$. **Guard-CDT = satu cek:** tolak bila $\{d,e\}$ akan mem-span Δt$>1$. ($3$-$2$ tak-menambah-tepi → selalu aman-foliasi.)

---

## 2. Hasil — foliasi mencegah kolaps-volume

A/B pada kompleks identik, $\kappa_1{=}2{,}0$, hingga 48000 flip, setimbang:

| observabel | tanpa-kendala (Mek-1) | foliasi-CDT | rasio |
|---|:---:|:---:|:---:|
| **CV profil-volume** (0=rata) | $0{,}24\pm0{,}02$ | $0{,}019\pm0{,}003$ | **12×** lebih rata |
| CV @48k (setimbang penuh) | $0{,}32$ | $0{,}010$ | **32×** |
| $d_{\rm haus}$ (penuh) | $2{,}50$ | $2{,}62$ | ↑ |
| hub deg-maks | $38$ | $35$ | sedikit turun |

**Tanda-kolaps yang menentukan:** profil-volume per-sandwich. Tanpa-kendala, **satu sandwich menimbun** ($N_3{=}2733$) sementara lain kelaparan ($\sim978$) — ini crumpling: volume runtuh ke irisan-waktu tunggal. Foliasi-CDT: **setiap sandwich $\sim1460$** (CV$=0{,}01$) — ruang **homogen** lintas-waktu.

Robust lintas-3-benih **tanpa tumpang-tindih**: CV tanpa-kendala $[0{,}26,0{,}22,0{,}24]$ vs foliasi $[0{,}019,0{,}024,0{,}015]$.

---

## 3. Vonis CAEM

**Cabang: POSITIF-KUAT (konstruktif) — konjektur terangkat.** Kendala-foliasi-kausal **secara-kausal** memindahkan sistem dari fase-crumpled ke fase-homogen; dua mekanisme yang gagal sendiri berhasil bersama, persis prediksi Ambjørn–Loll direproduksi dari graf-informasi kita.

**Hierarki kepercayaan:**
- foliasi → homogenitas-volume 12–32× = **diturunkan** (A/B terkontrol, benih-identik, 3-benih tanpa-tumpang-tindih).
- reproduksi mekanisme-CDT (foliasi obat-crumpling) = **konsisten-literatur** (Ambjørn–Loll).
- $d_{\rm haus}$ naik $2{,}50\to2{,}62$ = **indikatif** (belum capai 3).

**Batas jujur:**
- $d_{\rm haus}{=}2{,}62 < 3$ — homogenitas tercapai, tapi dimensi-penuh belum; ini efek ukuran-hingga ($N_{\rm slice}{=}162$, $T{=}8$) + gerakan volume-tetap (belum sweep-volume penuh).
- **(2+1)D testbed**, bukan (3+1)D — memisahkan fase dengan tegas, tapi target-sejati ruang-waktu butuh (3+1)D.
- lembar-ruang masih **bola-2D template** — kelahiran-topologi-ruang belum bebas (itu utang U-Ruang-Emergen yang tersisa, kini ter-isolasi bersih dari masalah-crumpling).

---

## 4. Dampak roadmap — syarat #1

**#1 (Ruang-waktu 4D): 2+ → 2++ (menuju 3).** Yang berubah: **crumpling — penghalang tunggal terbesar sejak R5 — kini punya obat teruji di dalam kerangka kita.** Foliasi-kausal bukan lagi hipotesis-pinjaman dari CDT; ia mekanisme yang **kita ukur bekerja** pada graf-informasi. Ruang **dan** waktu kini keduanya lahir dari dinamika-berkendala.

**Utang tersisa #1 menuju level-3:**
- **U-CDT-4D:** angkat testbed ke (3+1)D — lembar-ruang 3-bola, sandwich pentachoron-CDT. Uji: apakah $d_{\rm haus}\to4$ homogen? Ini uji-penentu kenaikan #1 ke level-3.
- **U-Ruang-Emergen (sisa):** lahirkan topologi-lembar-ruang dari dinamika (bukan bola-2D template) — kini ter-isolasi dari crumpling.
- **U-Volume-sweep:** sweep $\kappa_3$ untuk fase-transisi-volume (analog $c$-kritis CDT) → apakah $d_{\rm haus}$ merangkak ke 3 di volume-besar.

---

*Terhitung: kompleks (2+1)D CDT `cdt_stack(nsub=2,T=8,periodik)` ($N_{\rm slice}{=}162$, verifikasi manifold Euler=0 + foliasi Δt-maks=1 + jenis-tet {(3,1),(2,2)}); `pachner_mc_cdt`/`pachner_mc_traj` (flip $2$-$3$/$3$-$2$ Metropolis $e^{-S}$, guard-foliasi = tolak tepi-baru Δt>1); A/B $\kappa_1{=}2{,}0$ hingga 48k flip + robust 3-benih 30k flip; profil-volume per-sandwich (koreksi wrap-periodik), $d_{\rm haus}$ penuh + irisan-ruang. Operator $L_{\rm sym}$; mesin `TetMeshP`. Handoff: `cdt3d_ab.json`. Figur: `tex/cdt3d.png`.*