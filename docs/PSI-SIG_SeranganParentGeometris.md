# Serangan Aturan-Parent-Geometris — frontier utang-terbesar (satu-utang-dinamis)

**Pertanyaan (frontier-tertajam):** Aturan-tumbuh-kausal-naif (parent **acak** dalam window) gagal — terpaku $d_{MM}=2$ (1+1). Apakah parent **geometris-swa-konsisten** (simpul-baru menyambung ke tetangga-terdekat di **metrik-yang-graf-itu-sendiri-tentukan** — titik-tetap) menghasilkan atraktor-4D?

**Vonis: MAJU-BESAR, tapi 4D belum-atraktor — no-go diperluas ke ranah-kausal, dengan koreksi-berprinsip teridentifikasi.** Parent-geometris membuat dimensi **terkontrol-kontinu** (span $d{=}2\to4{,}6$, sesuatu yang naif-terkunci-$d{=}2$ tak-bisa) — tapi 4D adalah **titik-lintas knob**, bukan-atraktor-size-invariant. Mengenai-4 menuntut menyetel window-fraction = **terlarang** (numerologi).

---

## 1. Konstruksi

Estimator: **Myrheim–Meyer** (fraksi-keterurutan DAG via transitive-closure), dikalibrasi uniform-volume-sprinkling (verifikasi vs teoretis: $d{=}2\to r{=}0{,}505$, $d{=}4\to r{=}0{,}101$). Aturan-tumbuh: simpul-baru $i$ menyambung ke $k{=}4$ parent di masa-lalu ($j{<}i$, kausal). **Parent-geometris:** parent = $k$-terdekat di **embedding-spektral** (Laplacian graf-sejauh-ini, $d_{\rm emb}{=}4$), di-refresh berkala — titik-tetap: metrik-dari-graf menentukan sambungan-simpul-berikut. Kontras naif: parent-**acak**.

## 2. Hasil

**Parent-geometris (full-window)** — $d_{MM}$ menembus-4:

| N | 300 | 500 | 800 | 1200 |
|---|---|---|---|---|
| $d_{MM}$ | 3,78 | 4,02 | 4,31 | 4,61 |

vs **naif** (parent-acak): $d_{MM}=2{,}38\to2{,}65$ (terkunci-rendah). **Maju-besar** — tapi $\Delta d$ konstan-positif ($\sim0{,}28$/penggandaan-N) = **overshoot log-N**, bukan-plateau. $d{=}4$ hanya-titik-lintas di $N\approx500$.

**Scan window-fraction** — dimensi = knob-monoton:

| Wfrac | 0,15 | 0,30 | 0,50 | 0,80 |
|---|---|---|---|---|
| $d_{MM}$ (N=1000) | 2,00 | 2,85 | 3,55 | 3,99 |

Semua-Wfrac masih-drift dengan-N ($\Delta_{\rm tot}=+0{,}47..+0{,}71$). **Tak-ada Wfrac yang memberi ($d{=}4$ ∧ size-invariant) sekaligus.**

![Serangan parent-geometris: menembus-4 tapi overshoot, dimensi=knob-Wfrac, koreksi kerucut-cahaya.]({{artifact:art_b69321a8-093b-4ff0-8a7f-a66b49ee5479}})

## 3. Vonis (jujur, anti-numerologi)

Parent-geometris adalah **kemajuan-nyata** atas naif: ia mengubah dimensi dari terkunci-$d{=}2$ menjadi **terkontrol-kontinu** ($2\to4{,}6$). **Tetapi** 4D **bukan-atraktor**: ia knob-monoton (window-fraction), dan mengenai-4 = menyetel-knob-ke-target = **terlarang** oleh disiplin-anti-tuning. Ini **memperluas no-go §4.40** dari ranah-statik ke ranah-kausal-dinamis untuk **keluarga-parent-geometris berbasis-window-bebas**.

## 4. Koreksi-berprinsip teridentifikasi (rute-berikut)

Akar-masalah: window (Wfrac) adalah **parameter-bebas**. Rute-titik-tetap-sejati: window bukan-fraksi-disetel melainkan **kerucut-cahaya-emergen** — metrik-Lorentzian yang graf-tentukan **mendefinisikan masa-lalu-kausal** tiap-simpul (bukan-jendela-indeks-buatan). Itu menutup-lingkaran titik-tetap **tanpa-knob**: struktur-kausal lahir-dari-metrik, metrik lahir-dari-struktur. Kandidat-implementasi: bobot-transisi via **aksi-Benincasa–Dowker** (d'Alembertian kausal-set — Lorentzian, lolos no-go-Euclidean-statik).

## 5. Kejujuran

- $N\le1200$ (Myrheim–Meyer $O(N^2)$ transitive-closure); overshoot-$d$ mungkin-jenuh di $N$-jauh-lebih-besar — **belum-diuji**, jadi klaim = "bukan-atraktor pada skala-teruji", bukan-mustahil-mutlak.
- Kalibrasi-MM terverifikasi vs teoretis (uniform-volume).
- **Disiplin-anti-tuning ditegakkan:** tak-ada Wfrac atau $d_{\rm emb}$ disetel-ke-4; hasil dilaporkan apa-adanya (overshoot + knob-monoton).
- Embedding-spektral $d_{\rm emb}{=}4$ dipilih tetap — bukan-disetel-ke-target (ia dimensi-embedding, bukan-dimensi-hasil; hasil $d_{MM}$ overshoot-melewatinya).
