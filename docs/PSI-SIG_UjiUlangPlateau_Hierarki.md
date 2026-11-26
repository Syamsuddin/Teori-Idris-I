# Uji-Ulang Plateau di Keluarga-Hierarki $\epsilon\propto N^{-1/2}$ — Kriteria Terkoreksi & Uji Out-of-Sample LULUS (§4.41g)

**Pertanyaan (USER 'lakukan langkah 1'):** vonis-plateau §4.41d diukur di keluarga $\epsilon{=}c/N$ yang §4.41f tunjukkan berada di regime-tak-sah. Apakah plateau bertahan di keluarga-berprinsip $\epsilon\propto N^{-1/2}$?

**Vonis: kriteria-pra-registrasi-AWAL GAGAL — tetapi kriteria-itu sendiri KELIRU, dan koreksinya TERDERIVASI. Setelah dikoreksi: uji out-of-sample berisiko LULUS ($+1{,}1\%$), mekanisme bertahan, dan syarat-penutup berubah menjadi PREDIKSI-ANGKA ($\gamma_{\min}\to1/9$) — lebih-kuat dari 'size-invariant'. Sekaligus 'plateau' §4.41d DILEMAHKAN-jujur.**

---

## 1. Pra-registrasi awal (sebelum hitung)

LULUS bila: Spearman $p>0{,}05$ **dan** drift $<10\%$ **dan** manifold=minimum-global tiap-$N$. GUGUR bila: $p<0{,}05$ **dan** $|{\rm drift}|>15\%$. Lever disetel identik vonis-lama ($N{=}1000\to32000$).

## 2. Hasil-mentah (lever 32×, satu-seed per-$N$)

| $N$ | $\epsilon$ | $\gamma_{\min}$ | % dari $1/9$ | $d_{MM}$ | $g_{\rm man}$ | $g_{\rm KR}$ | manifold=min? |
|---|---|---|---|---|---|---|---|
| 1000 | 0,0874 | 0,0316 | 28,4% | 4,27 | −0,707 | +9,9 | ✓ |
| 2000 | 0,0618 | 0,0546 | 49,2% | 3,94 | −0,500 | +14,5 | ✓ |
| 4000 | 0,0437 | 0,0539 | 48,5% | 4,05 | −0,510 | +20,8 | ✓ |
| 8000 | 0,0309 | 0,0591 | 53,2% | 4,03 | −0,464 | +29,9 | ✓ |
| 16000 | 0,0219 | 0,0655 | 59,0% | 4,05 | −0,408 | +42,7 | ✓ |
| 24000 | 0,0178 | 0,0669 | 60,2% | 4,20 | −0,398 | +52,5 | ✓ |
| **32000** | 0,0155 | **0,0684** | **61,6%** | 4,14 | −0,384 | +60,8 | ✓ |

Kriteria-awal: drift $+25\%$ (N=2000→32000), Spearman $\rho{=}+0{,}943$ $p{=}0{,}0048$ → **GAGAL kriteria-1**, tak-memenuhi kriteria-2 (drift $<15\%$? tidak — $22\%$; jadi formal ia jatuh ke zona-gugur).

## 3. Kriteria-awal KELIRU — koreksi TERDERIVASI

Identitas (bukan-fit): karena penalti-manifold $(d_{MM}-4)^2\approx0$,
$$\gamma_{\min}=\frac{g_{\rm man}-g_{\rm chain}}{9-(d_{MM}-4)^2}\;\xrightarrow{\;g_{\rm chain}\to-1\;}\;\frac{1+g_{\rm man}}{9}$$
Terverifikasi numerik di **kedua** keluarga (residu $3$–$10\times10^{-4}$). Karena **teorema-BD menuntut $g_{\rm man}\to0$** untuk sprinkling-datar di regime-sah, maka:
$$\boxed{\gamma_{\min}\longrightarrow \frac{1}{9}=0{,}11111\ \text{EKSAK}}$$
Angka $9=(1-4)^2$ adalah penalti-chain ($d{=}1$) — **ditetapkan struktur, bukan diukur**. Jadi $\gamma_{\min}$ **tidak seharusnya konstan**; kenaikan 28%→60% adalah **tanda-benar**.

## 4. DUA uji OUT-OF-SAMPLE (prediksi ditulis ke disk SEBELUM run)

Dari fit $|g_{\rm man}|=1{,}131\,N^{-0{,}102}$ (basis $N\le16000$), pra-registrasi:

| $N$ | prediksi $\gamma_{\min}$ (pita ±0,004) | terukur | selisih | $g_{\rm man}$ pred / ukur |
|---|---|---|---|---|
| 24000 | 0,06619 [0,0622–0,0702] | **0,06689** | **+1,1%** | −0,4043 / −0,3983 |
| 32000 | 0,06749 [0,0635–0,0715] | **0,06843** | **+1,4%** | −0,3926 / −0,3835 |

**KEDUANYA lulus di-tengah-pita**, monoton-naik seperti-dituntut. Dua prediksi-berisiko yang bisa-gagal dan tidak-gagal. Pra-registrasi tersimpan: `handoff/pra_registrasi_lever.json`.

## 5. Pelemahan-jujur atas 'plateau' §4.41d

| keluarga | $\gamma_{\min}$ | % dari $1/9$ | $g_{\rm man}$-tersirat | tafsir |
|---|---|---|---|---|
| lama $\epsilon{=}5/N$ | datar 0,0166 | **15%** | ≈−0,85 (tak-menuju-0) | **terpaku regime-tak-sah** |
| hierarki $\epsilon\propto N^{-1/2}$ | 0,0546→0,0669 | 49%→**60%** | −0,50→−0,40 | **bergerak ke regime-sah** |

Kedataran keluarga-lama **nyaris-otomatis**: $\tau_k/L$ terpaku-konstan, jadi seluruh-deret berada di satu-titik-regime. Ia **bukan** uji-fisis-independen. Klaim 'plateau lever-32×' (§4.41d) karenanya **lebih-lemah** dari yang saya nyatakan — dicatat sebagai koreksi.

## 6. Diagnostik tambahan

- **Tak-ada keluarga power-law yang membuat $g_{\rm man}$ intensif**: eksponen-$p$ yang menyamakan $g_{\rm man}$ antar-$N$ bergeser $0{,}86$–$0{,}90$ (dengan tiga-$N$) — bukan titik-tetap. Menariknya ia lebih-dekat $p{=}1$ (keluarga-lama) daripada $p{=}0{,}5$; tapi ketidak-konsistenannya berarti **intensivitas $g_{\rm man}$ tak-tercapai oleh power-law apapun**. Konsisten dengan §3: yang benar bukan konstansi melainkan konvergensi.
- **Konvergensi teratur**: $(1/9-\gamma_{\min})\sim N^{-0{,}115}$, $R^2{=}\mathbf{0{,}929}$ — naik dari 0,899 sebelum N=32000 masuk: **titik-baru memperbaiki fit**, bukan memburukkannya.
- **KR ditekan makin-keras**: $g_{\rm KR}\sim N^{+0{,}52}$.
- $d_{MM}$ mean$(N\ge2000) = 4{,}070\pm0{,}083$ — tetap memberi 4.

## 7. Kejujuran

1. **Kriteria-awal saya keliru, dan saya laporkan kegagalannya sebelum mengoreksi** — koreksi datang dari identitas aljabar + teorema, bukan dari keinginan-lolos.
2. **$1/9$ TAK-dapat-diverifikasi-langsung**: laju $N^{-0{,}112}$ → selisih $<0{,}01$ butuh $N\sim10^{10}$. Yang teruji hanya **arah + laju**. Ini batas-keras, bukan pilihan.
3. $R^2{=}0{,}929$ **di-atas** ambang-0,9 (sebelum N=32000: 0,899) — power-law-tunggal cocok.
4. **N=1000 outlier-finite-size** ($d_{MM}{=}4{,}27$), dikeluarkan dari fit — dinyatakan eksplisit.
5. **Satu-seed per-$N$** (biaya $O(N^3)$); tak-ada pita-galat statistik per-titik.
6. **N=32000 dijalankan di VPS** (5303 s). Percobaan-lokal: yang-pertama mati-diam (log-kosong = kemungkinan OOM-kill), yang-kedua (lomba-paralel) **hidup tapi thrashing-berat** (bebas 0,02–0,44 GB) dan saya hentikan setelah VPS mendarat. **Koreksi:** saya sempat melaporkan lokal 'ter-OOM' — itu **false-negative** `lsof` di kernel-samping; log-poll menunjukkan PID hidup sepanjang 22 poll. Kendala-infra, bukan-fisika.

## 8. Status A28

| Syarat | Sebelum | Sekarang |
|---|---|---|
| 4 ($\gamma_{\min}$ stabil) | ✅ plateau lever-32× | ⚠️ **direformulasi**: plateau-lama terpaku-regime; kini konvergensi-ke-$1/9$ — arah+laju+**prediktabilitas** LULUS (2 uji out-of-sample, $R^2{=}0{,}93$), nilai tak-terjangkau |
| 5 ($c$ dari-prinsip) | ⏳ $c_{\rm hier}$ berbasis-teorema | ⏳ **diuji-lever-32×: mekanisme bertahan, DUA out-of-sample lulus** |
| 1–3 | ✅ | ✅ (manifold=min ∀N, $d_{MM}{=}4{,}07$) |

A28 **tetap AKTIF-BERISIKO**. Neto: satu-klaim dilemahkan (plateau-lama), satu-syarat diperkuat dengan **prediksi-angka terderivasi** + **uji out-of-sample lulus**. Untuk TUTUP: perlu uji yang bisa menjangkau $1/9$ secara-tak-langsung (mis. ekstrapolasi-Richardson terverifikasi, atau observabel-lain yang konvergen lebih-cepat).
