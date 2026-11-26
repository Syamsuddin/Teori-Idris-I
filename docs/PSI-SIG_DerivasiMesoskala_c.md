# Derivasi Mesoskala-$c$ dari Prinsip — Dua Kegagalan, Satu Invarian, Mekanisme $c$-Robust (§4.41e)

**Pertanyaan (USER 'lanjut turunkan c dari prinsip'):** sisa-tunggal A28 — dapatkah mesoskala $c$ (dalam $\epsilon{=}c/N$) diturunkan dari prinsip, bukan-dipilih-tangan?

**Vonis-tiga-lapis: (1) dua-prinsip a-priori GAGAL (hasil-negatif bersih); (2) satu-invarian-terukur $c^\star{=}7{,}43\pm0{,}03$ DITEMUKAN (size-invariant, CV 0,4%) tetapi kriterianya POST-HOC → belum-derivasi; (3) TEMUAN-TERPENTING: mekanisme-seleksi-4D $c$-ROBUST untuk seluruh $c\in[2,40]$ → kegagalan-derivasi TAK-membatalkan A28. A28 tetap AKTIF-BERISIKO, belum-TUTUP.**

---

## 1. Pra-registrasi (sebelum hitung)

**P-flat:** aksi-BD memulihkan Einstein–Hilbert → untuk sprinkling datar-4D ($R{=}0$) kerapatan-aksi ter-smear harus lenyap, $\langle g_\epsilon\rangle\to0$. Ini syarat-**kontinum**, tak-menyebut seleksi-dimensi. Kriteria-jatuh: (1) ada perlintasan-nol $c^*$; (2) $c^*$ size-invariant; (3) di $c^*$ manifold tetap-minimum & $\gamma_{\min}$ tetap size-invariant. Catatan: pada $c{=}5$ terukur $g\approx-0{,}88\ne0$, jadi prinsip-ini akan memaksa nilai-**lain** — bukan mengukuhkan pilihan-lama.

Yang **sudah**-diturunkan sebelumnya: *skala* $\epsilon\propto1/N$ (dipaksa syarat-intensivitas). Bebas hanya *koefisien* $c$.

## 2. P-flat: GAGAL (kriteria-1 & 2 jatuh)

| $c$ | 1 | 5 | 16 | 40 | 100 | 200 |
|---|---|---|---|---|---|---|
| $g$ (N=8000) | −0,891 | −0,886 | −0,770 | −0,671 | −0,549 | −0,476 |

$g$ naik-**monoton** tanpa perlintasan-nol sampai $c{=}200$ ($\epsilon{=}0{,}025$). Tak-ada $c^*$. P-stasioner pada $g(c)$ juga gagal (monoton → tak-ada-ekstremum).

**Diagnosis (dari data-yang-sama):** $g$ **N-independen** (2000/4000/8000 sepakat ~1–2%) → offset $-0{,}89$ **bukan** artefak-suku-batas-diamond (itu akan meluruh dengan $N$), melainkan **normalisasi-$\kappa_4$ belum-dipatok** ke bentuk-absolut Dowker–Glaser. Syarat 'datar$\to$0' karenanya **tak-bisa menggigit** dalam normalisasi-ini. Ini **celah-struktural** yang dicatat, bukan-ditambal.

## 3. P-min-kopling: invarian ditemukan (POST-HOC)

Setelah dua-kegagalan, saya uji stasioneritas pada $\gamma_{\min}(c)$ (bukan $g(c)$) — dan **ada minimum**:

| $c$ | 5 | 6 | **7** | 8 | 9 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|
| $\gamma_{\min}$ (N=8000) | 0,0163 | 0,0093 | **0,0068** | 0,0069 | 0,0082 | 0,0099 | 0,0134 | 0,0163 |

**P-min-kopling:** $c^\star=\arg\min_c\gamma_{\min}(c)$ — mesoskala di-mana seleksi-4D menuntut kopling **paling-lemah**. Uji-jatuh (size-invariance) **LOLOS**:

| N | 2000 | 4000 | 8000 |
|---|---|---|---|
| $c^\star$ | 7,39 | 7,47 | 7,44 |

$c^\star = 7{,}43\pm0{,}03$ (**CV 0,4%**), drift $+0{,}6\%$ atas lever-4×, $c^\star\sim N^{+0{,}005}$. Jika $c$ sungguh-arbitrer, posisi-argmin akan melayang dengan $N$; ia tidak.

**Makna-fisis:** karena penalti-manifold $\approx0$, $\gamma_{\min}=\text{gap}(g_{\rm man}-g_{\rm chain})/9$ (kendala-pengikat: **chain**, di semua-N). Jadi $c^\star$ = skala di-mana **keunggulan-aksi-murni chain atas manifold minimum** — titik-terlemah pesaing-1D.

## 4. Temuan-terpenting: mekanisme $c$-ROBUST

Manifold tetap **minimum-global** untuk **seluruh** $c\in[2,40]$ (rentang-20×) di kedua-$N$, dengan urutan aksi-murni chain<man<KR konsisten. $\gamma_{\min}$ bergerak (0,0078–0,0596) tetapi **tanda-vonisnya tidak**.

→ **Seleksi-4D bukan artefak $c{=}5$.** Kegagalan-menurunkan-$c$ **tidak** membatalkan mekanisme; ia hanya menahan $\gamma_{\min}$ dari status prediksi-angka-penuh.

## 5. Kejujuran (kenapa A28 belum-TUTUP)

1. **P-min-kopling POST-HOC.** Ia ditemukan *setelah* dua-prinsip gagal, dan kriteria-minimalitas ('alam pakai kopling terlemah') **tak-diturunkan dari aksioma-PSI**. Size-invariance-nya menjadikannya kandidat-kuat, bukan-derivasi. Menyebutnya derivasi = melanggar anti-tuning.
2. **Di $c^\star$, $\gamma_{\min}$ drift $-10{,}6\%$** (lever-4×) vs $-2{,}4\%$ di $c{=}5$. Tapi sebaran-**absolut** identik ($3{,}6$ vs $4{,}1\times10^{-4}$) → **lantai-noise seed-tunggal**, bukan fisika-berbeda; CV-relatif membesar hanya karena mean lebih-kecil. **Prediksi-jatuh:** sebaran harus menyusut $\propto1/\sqrt{n_{\rm seed}}$; bila tidak → $c^\star$ tak-dapat-dipakai sebagai titik-kerja.
3. **$e^2=7{,}389$ berjarak $1{,}4\sigma$ dari $c^\star$.** Dicatat sebagai **pertanyaan-terbuka**, **BUKAN** derivasi — tanpa mekanisme yang melahirkan $e^2$, mengklaimnya adalah numerologi.
4. Lever-$c^\star$ baru $N\le8000$ (scan-$c$ mahal: $O(N^2)$ per-titik-$c$).

## 6. Status A28

| # | Syarat | Status |
|---|---|---|
| 1–4 | $d_{MM}{=}4$, manifold=min, uniter-Stone, $\gamma_{\min}$ plateau | ✅ (§4.41b–d) |
| 5 | mesoskala-$c$ dari-prinsip | ⏳ **P-flat gagal; $c^\star$ invarian tapi post-hoc** |
| **baru** | mekanisme $c$-robust (bukan artefak-$c$) | ✅ **$c\in[2,40]$** |

Untuk TUTUP: **patok normalisasi-$\kappa_4$** ke bentuk-absolut Dowker–Glaser (menghidupkan-kembali P-flat sebagai uji-bergigi), **atau** turunkan kriteria-minimalitas dari aksioma-PSI, **atau** temukan mekanisme yang melahirkan $c^\star{\approx}7{,}4$ dari struktur-kausal.
