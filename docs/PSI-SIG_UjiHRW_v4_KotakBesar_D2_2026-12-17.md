# Uji H-RW v4: kotak besar untuk proses D2-diskret

*17 Desember 2026. Pra-registrasi `prereg_HRW_v4_D2_kotakBesar.json` (lingkungan cloud), sha256 `61a20a5d53d6e3f54ff99080a24b7d3c4e65e65ac1be335437dd99551ad491f9`, dibekukan 03:47 UTC sebelum simulasi. Induk: `PSI-SIG_UjiHRW_v3_IntanKausal_D2_2026-12-17.md` (prereg `0292e680`).*

## Abstrak

Uji v3 diulang pada kotak $L=150$, dengan waktu dua kali lebih panjang ($T=330$) dan presisi float32. Presisi float32 dikalibrasi lebih dulu terhadap float64 dan cocok persis. Hasil per butir:

- **Dimensi naik menuju 4:** $d=3{,}955$. Kemiringan lokal $3{,}867\to3{,}944\to3{,}967$. Butir P2 lolos.
- **Sebaran tetap balistik:** $z=0{,}9996$. Butir P1 lolos.
- **Rasio front 99% (kerucut 20°) terus turun tetapi belum menembus ambang:** $1{,}076\to1{,}061\to1{,}059\to1{,}057\to1{,}055$. Butir P3 gagal di ambang $1{,}05$. Karena rasio masih turun, syarat gugur C-front tidak terpicu.

**Vonis menurut aturan: SEBAGIAN.**

Pemisah variabel (tidak buta) memberi temuan baru. Laju grup terbesar dari seluruh spektrum $U_{D2}(q)$ sama dengan laju IR $2\kappa$, dengan $|v_g|_\max=0{,}3168$ lawan $2\kappa=0{,}3172$. Jadi kerucut terluar ditentukan oleh moda IR yang isotrop. Sisa anisotropi front 99% adalah sebaran massa di dalam kerucut pada $T$ berhingga, bukan kerucut yang lonjong.

## 1. Gerbang

| gerbang | syarat | hasil | status |
|---|---|---|---|
| G0 presisi (float32, $L=80$, $T=166$ lawan v3 float64) | $d,z$, rasio $\pm0{,}005$ | $d=3{,}8675$, $z=1{,}0027$, rasio $1{,}0758$: identik dengan v3 | lolos |
| G1 norma | $<10^{-4}$ | $9{,}6\times10^{-6}$ | lolos |
| G2 tepi | massa $>0{,}45L\sqrt3$ $<10^{-6}$ di $T_\max$ | $T=300$: $1{,}9\times10^{-16}$; **$T=330$: $1{,}2\times10^{-5}$** | **gagal di $T=330$** |
| G3 konsistensi ukuran | rasio($T=166$) $=1{,}076\pm0{,}01$ | $1{,}0758$ | lolos |

**Catatan G2.** Ekor gelombang mulai menyentuh daerah tepi pada $T=330$. Titik $T=330$ tidak sah menurut gerbang. Titik terakhir yang sah adalah $T=300$, dan pemakaiannya diberi label tidak buta. Kesimpulan tidak berubah: pada $T=300$, $d=3{,}948$, $z=0{,}9998$, rasio $1{,}057$.

## 2. Hasil

| $T_\max$ | $z$ | $d$ | kemiringan lokal (¼–½, ½–¾, ¾–1) |
|---|---|---|---|
| 330 (G2 gagal) | 0,9996 | 3,955 | 3,867 · 3,944 · 3,967 |
| 300 (sah, tidak buta) | 0,9998 | 3,948 | 3,845 · 3,936 · 3,962 |
| v3, 166 | 1,003 | 3,868 | 3,694 · 3,833 · 3,906 |

| $T$ | 60 | 100 | 140 | 166 | 200 | 250 | 300 | 330* |
|---|---|---|---|---|---|---|---|---|
| rasio front 99%, 20° | 1,151 | 1,113 | 1,087 | 1,076 | 1,061 | 1,059 | 1,057 | 1,055 |
| rasio front 99%, 30° | 1,095 | 1,086 | 1,063 | 1,053 | 1,037 | 1,030 | 1,027 | 1,027 |

\* G2 gagal.

| butir | ramalan | hasil | status |
|---|---|---|---|
| P1 balistik | $z\in[0{,}95;1{,}10]$ | 0,9996 | lolos |
| P2 dimensi | $d\in[3{,}85;4{,}15]$; lokal akhir $\in[3{,}90;4{,}10]$ dan $\ge3{,}906$ | $3{,}955$; $3{,}967$ | **lolos** |
| P3 C-front | rasio$(330)\le1{,}05$, menurun monoton | $1{,}055$; monoton turun | gagal di ambang (tidak gugur) |

## 3. Pemisah variabel: dari mana sisa anisotropi front?

Front sebuah jalan kuantum dibatasi oleh laju grup terbesar per arah, yaitu fungsi penyangga $h(\hat n)=\max_{q,\text{pita}}v_g\cdot\hat n$. Ada dua kemungkinan:

- Bila $h$ anisotrop, front lonjong selamanya. Konjektur C-front gugur secara struktural.
- Bila $h$ isotrop, kerucut terluar bulat, dan sisa anisotropi 99% hanyalah efek $T$ berhingga.

Hitungan: Hellmann–Feynman pada $U(q)$ di 6000 titik zona Brillouin acak (Grover: 20000).

| jalan | $|v_g|_\max$ | laju IR | rasio $h$ maks/min (sampel) |
|---|---|---|---|
| $U_{D2}$ | 0,3168 | $2\kappa=0{,}3172$ | 1,031 |
| Grover | 0,4082 | $1/\sqrt6=0{,}4082$ | 1,016 |

**Proposisi 20 (numerik internal, tidak buta).** Pada $U_{D2}$, $\sup_{q,\text{pita}}|v_g|=2\kappa$, dan supremum itu dicapai oleh moda IR ($q\to0$). Akibatnya $h(\hat n)=2\kappa$ untuk semua arah, karena laju IR identik di semua arah dan semua sektor (D2-diskret R3, selisih $10^{-7}$). Kerucut cahaya terluar karena itu tepat bulat.
*Status:* numerik (pengambilan sampel). Rasio sampel $1{,}031$ berasal dari jarangnya sampel di dekat $\Gamma$, yang juga muncul pada Grover. Bukti analitik $|\nabla\sigma|\le\sqrt{1-\kappa^2\sigma^2}$ menjadi utang.

**Tafsiran.** Massa di dekat kerucut dibawa moda IR. Koreksi dispersinya bergantung arah lewat $a_4K_4/24$ di orde $q^2$ (D2-diskret R6). Bobot moda itu di dekat front menyusut seiring $T$, sehingga anisotropi 99% menurun perlahan. Pada kerucut 30°, rasio sudah $1{,}027$. Ini tidak membuktikan rasio 20° akan menembus $1{,}05$, tetapi menutup kemungkinan bahwa front lonjong karena kerucutnya sendiri lonjong.

## 4. Kedudukan

- **C10 untuk proses D2:** butir balistik dan dimensi lolos pada kotak besar, dengan dimensi $3{,}955$ yang terus naik menuju 4. Butir isotropi front 99% masih di atas $1{,}05$ dengan selisih $0{,}005$ dan masih turun. Status: **SEBAGIAN (kuat)**.
- **PSI VI′:** menurut syarat §3 PSI v1.1, belum diterapkan karena butir front belum lolos.
  - Catatan untuk keputusan Pak Syams: syarat "rasio front ≤ 1,05" dibuat untuk estimator v2 yang kini tidak tersedia. Pada estimator yang sama, Grover sendiri tidak lolos ($1{,}057$).
  - Proposisi 20 menunjukkan kerucut terluar bulat.
  - Menimbang ulang syarat front adalah keputusan Pak Syams, bukan keputusan Claude, dan harus berupa pra-registrasi baru (aturan 2), bukan menggeser ambang uji ini.
- **Konjektur C-front:** tetap hidup (tidak gugur). Ujinya perlu $L\approx250$ dan $T\approx600$ (sekitar 6 GB float32 per vektor), jadi VPS.

## 5. Usulan entri (menunggu keputusan)

- **Neraca C10:** baris v4-D2 dengan angka §2, vonis SEBAGIAN, prereg `61a20a5d`.
- **Register:** "Dimensi intan kausal proses D2 = 3,955 dan naik menuju 4": numerik internal, lolos jendela.
- **Daftar utang:**
  - (a) bukti analitik Proposisi 20;
  - (b) uji C-front pada kotak VPS;
  - (c) beberapa keadaan awal.

Berkas hitung (lingkungan cloud): `results/HRW_v4_hasil.json`, `.cache/hrw4_main.json`, `.cache/hrw4_G0.json`, `.cache/vg_support.json`, skrip `.cache/hrw_d2_f32.py`.
