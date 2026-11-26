# RUTE-D — puncak $\lambda_2$ di $d{=}4$: dari petunjuk-selamat menjadi PETUNJUK-TERUJI

*Protokol `analitik-matematis`; pemandu dosir Kelahiran-4D (art `339a426d` v2, K7).
Pra-registrasi + pemetaan-konsekuensi dibekukan SEBELUM pengukuran
(`handoff/prereg_ruteD_lam2puncak.json`, sha256 `53ddaf42`, 2026-07-31T01:30:17Z).*

## 1. Latar dan status petunjuk

Petunjuk M4 — $\lambda_2$ graf-kausal memuncak di $d{=}4$ — adalah satu-satunya yang selamat
dari pencabutan §4.41f, tetapi statusnya satu-$N$ dan belum-teruji. Konfound utama
teridentifikasi SEBELUM uji dan dituliskan di pra-registrasi: kerapatan-relasi $r(d)$ monoton
turun dengan $d$, sehingga puncak-interior bisa saja artefak-kerapatan. Konstruksi:
`sprinkle_diamond` + `causal_graph` bit-identik mesin fase-3 (dipulihkan dari lineage artifact
`b8de2ce8`), parameter-free.

## 2. Hasil terhadap tiga hipotesis beku

**H-D1 (ketahanan puncak): LOLOS pada $N{=}2000/4000$, marginal pada $N{=}1000$.**
Argmax $=4$ pada **15/15** (N,seed)-grup. Pemisahan (4-vs-3; 4-vs-5), tafsir-KETAT
$\max\sigma_{\rm seed}$: $(10{,}0;\ 2{,}8)\sigma$ [$N{=}1000$], $(7{,}0;\ 6{,}8)\sigma$
[$N{=}2000$], $(18{,}9;\ 16{,}5)\sigma$ [$N{=}4000$]. **Kejujuran-pelaporan:** pra-registrasi
tidak menetapkan definisi $\sigma$; sel 4-vs-5 $N{=}1000$ jatuh di bawah ambang-3$\sigma$ pada
tafsir-ketat ($2{,}8\sigma$) dan lolos pada tafsir-SE ($5{,}9\sigma$). Kedua tafsir dilaporkan;
vonis memakai yang KETAT. Pola yang menyelamatkan: pemisahan **naik monoton dengan $N$**
(puncak menguat, bukan melemah — kebalikan tanda-tangan artefak ukuran-hingga).

**H-D2 (kontrol-konfound kerapatan): LOLOS penuh.**
Null Erdős–Rényi tercocok kerapatan-tepi per-(d,N,seed): $\lambda_2^{\rm ER}$ sendiri
**monoton-turun** — tak ada puncak interior dari kerapatan saja. Selisih
$\Delta=\lambda_2^{\rm kausal}-\lambda_2^{\rm ER}$ **memuncak di $d{=}4$ pada ketiga $N$**.
Puncak adalah properti **struktur-kausal**, bukan artefak-kerapatan. (Catatan: $\Delta<0$
seluruhnya — graf-kausal selalu kurang-ekspander daripada ER sepadat-itu, konsisten dengan
strukturnya yang berlapis-waktu; yang bermakna adalah LOKASI puncaknya.)

**H-D3 (informatif, non-mengikat — dibekukan demikian): puncak TIDAK bertahan di graf-link.**
Pada reduksi-transitif (Hasse), $\lambda_2$ monoton-naik/jenuh ($0{,}074\to0{,}496$, argmax
$=6$). Dicatat apa-adanya: kerapatan-link naik dengan $d$ ($\langle k\rangle\ 12\to171$) dan
TIDAK dikontrol-null pada H-D3, jadi ini bukan falsifikasi-simetris — ia menandai bahwa
puncak adalah properti **relasi-kausal-penuh** (volume-keterhubungan-kausal), bukan properti
tetangga-terdekat-kausal.

![RUTE-D: puncak lambda2 di d=4 tegak dengan kontrol kerapatan]({{artifact:523787b7-4236-4e29-be7a-bc9b3a3cb760}})

## 3. Vonis (sesuai pemetaan-konsekuensi beku)

**TEGAK.** Petunjuk-M4 naik ke **PETUNJUK-TERUJI**: puncak $d{=}4$ pada $\lambda_2$
relasi-kausal-penuh adalah nyata, menguat dengan $N$, dan bukan artefak-kerapatan.

Konsekuensi bagi dosir (sesuai pemetaan yang dibekukan):
1. **RUTE-A tersokong:** $\lambda_2$ = konduktansi = intensitas-pertukaran; ruang-waktu 4D
   adalah **maksimum konduktansi-kausal** lintas dimensi — selaras pembacaan "4 = dimensi
   optimal pertukaran-informasi" (jangkar-M1).
2. **Target-uji RUTE-B lahir:** graf yang sama kini jadi arena mencari anisotropi $z{=}2$
   (prediksi-keras Heisenberg) — arah-waktu vs arah-ruang pada eigenvector-eigenvector bulk.
3. **Batas tegas (tetap):** korelasi ≠ mekanisme. Puncak-teruji BUKAN mekanisme-kelahiran;
   utang kelahiran-4D tetap terbuka. Dan karena graf-kausal Minkowski sudah $3{+}1$ sejak
   konstruksi (K7), puncak ini menguji "4-total", bukan pemisahan.

## 4. Batas-keberlakuan

Vonis mengikat sprinkling causal-diamond Minkowski $d{=}2$–$6$, $N\le4000$, relasi-kausal-penuh.
Ia TIDAK mengikat graf-link (H-D3 memperlihatkan sebaliknya), TIDAK mengikat keluarga-kun, dan
TIDAK menjelaskan mekanisme. Ambiguitas definisi $\sigma$ di pra-registrasi dicatat sebagai
cacat-rancangan (diperbaiki untuk prereg berikutnya: definisi pemisahan wajib eksplisit).
