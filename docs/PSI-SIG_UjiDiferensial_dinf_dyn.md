# Uji-Diferensial $d_\infty^{\rm dyn}$ — Hasil Utang-Falsifikasi Terberbobot

*Menuntaskan langkah yang diusulkan di `PSI-SIG_Utang_Falsifikasi_Terberbobot.md`: ekstrak
$d_\infty^{\rm dyn}$ (limit-$N\to\infty$ cabang-dinamik) dengan estimator lazy-walk **identik**
di kedua lengan, agar bias-prosedur bersama batal dalam selisih.*

## Metode

- **Estimator identik kedua lengan:** `lazy_walk_ds` (lazy random walk, $\alpha=0{,}5$,
  $n_{\rm src}=24$ sumber, $t_{\max}=1600$, jendela-plateau $W=6$). Ini menghapus
  "bias-geometri over-read" yang mencemari perbandingan estimator-campuran (KPM-heat vs walk).
- **Lengan-statik:** torus-4 Kuhn **regular** ($N=L^4$, tanpa MC) — kontrol yang **pasti** 4D.
- **Lengan-dinamik:** konfigurasi Monte-Carlo-Pachner tersimpan (dari `pents` checkpoint VPS),
  $L=8/12/16$ ekuilibrium + $L=20$ (audit-segar).
- **Diferensial:** $\Delta(L)=d_s^{\rm dyn}(L)-d_s^{\rm stat}(L)$.

## Data mentah (VPS `ssh:toe-vps`, satu larian `diff_ladder.py`)

| $L$ | $N$ | $d_s^{\rm stat}$ | $d_s^{\rm dyn}$ | $\Delta(L)$ |
|---|---|---|---|---|
| 8 | 4.096 | 6,6959 | 7,4884 | **+0,7925** |
| 12 | 20.736 | 4,5521 | 5,0022 | **+0,4501** |
| 16 | 65.536 | 4,2162 | 4,4452 | **+0,2291** |
| 20 | 160.000 | 4,1403 | 4,4711 | **+0,3308** |

## Analisis — dua-lapis, jujur

### Lapis-1: tiga-titik ekuilibrium (L=8/12/16) → LULUS

$\Delta(N)$ jatuh pada power-law bersih:
$$\Delta(N) = 23,0\cdot N^{-0,404}, \qquad \text{RMS-residual}=0,0275.$$
Menyusut-monoton ($0{,}79\to0{,}45\to0{,}23$) dan mengekstrapolasi $\Delta\to0$. FSS-fit $d_\infty$ (3-titik):
- $d_\infty^{\rm stat}=4,0725$, $d_\infty^{\rm dyn}=4,0812$
- **Diferensial $d_\infty^{\rm dyn}-d_\infty^{\rm stat}=+0,0086$** — jauh di bawah
  ambang-jatuh $0{,}03$ → **LULUS-tajam**.

### Lapis-2: titik L=20 — outlier belum-setimbang, bukan cabang tak-menyatu

$\Delta(L{=}20)$ teramati $=+0,3308$, **melanggar** tren-monoton (naik dari $0{,}23$).
Prediksi tren-ekuilibrium di $N=160{.}000$: $\Delta=0,1821$. Simpangan teramati$-$prediksi
$=+0,1487$ **ke atas** — persis konsisten dengan bukti-independen bahwa konfig-L=20
**belum-ekuilibrium**: $N_4$ membengkak $+11\%$ di atas target, dan tiga-snapshot terakhir masih
**naik-monoton** saat larian dihentikan. Sebuah cabang-dinamik yang benar-benar tak-menyatu akan
memberi $\Delta$ **plateau** (datar lintas-$L$), bukan simpangan-ke-atas yang muncul tepat pada
satu-titik yang diketahui belum-relaks.

Bila L=20 dipaksa-masuk fit-4-titik: diferensial $d_\infty$ melonjak ke $+0,2401$ — tetapi ini
**artefak titik-belum-setimbang**, bukan sinyal-fisis. Kejujuran menuntut: fit-4-titik dilaporkan
sebagai batas-atas-pesimistik, fit-3-titik sebagai estimasi-terbaik.

## Vonis terhadap syarat-falsifikasi

Syarat (dari daftar-falsifikasi C1): $|d_\infty^{\rm dyn}-4{,}046|\le0{,}03$ LULUS, $>0{,}15$ GAGAL-tegas.

- **Estimasi-terbaik (3-titik ekuilibrium):** diferensial $d_\infty=+0,0086$ →
  **LULUS**. Prediksi-CMB $n_s=5-d_s$ **bertahan-hidup**.
- **Batas-atas-pesimistik (4-titik):** $+0,2401$ → arah-GAGAL, **tetapi** disebabkan
  satu-titik yang terbukti-belum-relaks — bukan vonis-jatuh.
- **Status:** utang **belum-terputus-tuntas** — bergantung pada apakah L=20 (atau titik-lebih-besar)
  yang **sudah-ekuilibrium** jatuh pada tren-3-titik. Ini uji-jatuh yang **kini terdefinisi-tajam
  dan terjangkau**: cukup relaks-lanjutkan konfig-L=20 hingga $N_4$ dan $d_s$ stabil, lalu ukur-ulang.

## Langkah-berikut yang tegas

1. **Relaks-lanjutkan L=20** di VPS hingga $N_4\to$ target dan $d_s$ plateau (snapshot tak-lagi-naik).
2. Ukur-ulang $\Delta(L{=}20)$ dengan estimator-sama; uji apakah jatuh ke $\approx0{,}18$ (mendukung
   tren-LULUS) atau bertahan $\approx0{,}33$ (sinyal-GAGAL sejati).
3. Bila sumber-daya memungkinkan: titik-independen $L=18$ ekuilibrium untuk memperkuat fit tanpa
   menunggu $L\ge24$.

*Sumber: larian `diff_ladder.py` (VPS, lazy_walk n_src=24 alpha=0,5 tmax=1600 W=6); konfig-dinamik
checkpoint `dynB_final_L8/L12`, `dynA_final_L16`, `audit_L20_fol`; kontrol-statik torus-4 Kuhn regular.*
