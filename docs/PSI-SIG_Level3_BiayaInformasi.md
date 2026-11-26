# Derivasi Level-3 — suku-biaya-informasi dari postulat-PSI: NO-GO STATIK + redirect-dinamis

**Pertanyaan (level-3, satu-satunya rute-sah setelah Uji-1 gagal):** Turunkan fungsional-biaya-informasi **dari postulat-PSI sendiri** (entropi/Fisher/zeta pada spektrum-$L_{\rm sym}$ — bukan pinjam Regge/GR), koefisien **dihitung**. Apakah meng-ekstrem-kannya **memilih** $d_s=4$?

**Vonis: NO-GO untuk kelas-statik.** Tak-ada energi-informasi-**statik** (di-ekstremkan atas graf-tunggal) yang memilih 4D — dan ini bukan-kegagalan-mencari melainkan **teorema-struktural**: dimensi hidup di tempat yang fungsional-statik buta-melihatnya. **Redirect-berbasis-bukti:** seleksi-4D — bila-ada — harus **dinamis/kausal** (aturan-proses-tumbuh), menyatu dengan temuan arc-CDT. Protokol anti-ad-hoc dipatok; **nol koefisien disetel-ke-4**.

---

## 1. No-go, tiga-lapis bukti

**Lapis-1 (analitik) — dua-momen terkunci.** $L_{\rm sym}=I-M$, $M=D^{-1/2}AD^{-1/2}$. Karena $\mathrm{tr}\,M=0$: $\langle\lambda\rangle=1$ **selalu**. Karena $\mathrm{tr}\,M^2=\sum_{\rm edge}2/(d_id_j)$: pada reguler-$k$, $\langle\lambda^2\rangle=1+1/k$ **eksak**. Terverifikasi identik (1,125) untuk torus-1D, 2D, 4D, dan expander-acak. **Dua-momen-pertama buta-dimensi.**

**Lapis-2 (numerik) — dimensi di ekor-tak-terlihat.** Beda-dimensi hidup **hanya** di ekor-IR ($\lambda<0{,}05$), yang membawa bobot-entropi-spektral $\sim10^{-4}$. Torus-4D ($d_s{=}3{,}8$) dan ring-1D ($d_s{=}1{,}7$) punya **bulk-spektrum identik**. Fungsional-halus dari kepadatan-spektral **didominasi-bulk** → buta-dimensi.

**Lapis-3 (struktural) — monotonisitas.** Dimensi = properti-**sebar-monoton**. Maka fungsional-statik-monoton ber-ekstremum **di-tepi**: MaxEnt-naif → expander ($d\to\infty$); min-energi-bebas → filamen ($d=1$). **Persis dua-kegagalan yang Uji-fidelity temukan** — kini terjelaskan-analitik.

## 2. Dua-suku pun gagal (anti-numerologi)

Fungsional-berkompetisi $E=F_{\rm nat}+c\,\lambda_2$ (hadiah-sebar + denda-lokalitas) memecah-monotoni, tapi titik-seimbang **melompat $d{=}5\to d{=}2$** saat $c$ dinaikkan — **melewati $d=4$**; **$c^*$-pemilih-4 tak-ada**. Dan godaan-kombinasi $F_{\rm nat}+S_{IR}$ (puncak-tampak) terbongkar sebagai identitas $=\ln N+\langle\lambda\rangle_{\rm th}/\lambda_2$ — satu-besaran-termal, puncak $d=5$. Disiplin-anti-numerologi menolak keduanya.

![Level-3 no-go: momen-terkunci, fungsional-monoton, redirect-dinamis.]({{artifact:art_afb33af7-a7ba-4582-b529-bf14a65000b7}})

## 3. Redirect — dari statik ke dinamis (bukti menunjuk arah)

No-go-statik **positif secara-implikasi**: ia menyingkirkan seluruh-kelas-jawaban-yang-salah dan meninggalkan **satu-kelas**: seleksi-4D harus **dinamis** — properti aturan-transisi-proses-tumbuh (jumlah-kausal), bukan-ekstremum-energi-atas-graf-jadi. Ini **menyatu** dengan temuan-lama arc-CDT: $d_s\approx4{,}0$–$4{,}25$ muncul **hanya** dengan foliasi-kausal (`foliate=True`), bukan-dari-minimisasi-aksi. Zeta-pole tetap-berguna — sebagai **alat-ukur-dimensi** yang tajam (torus 1–4D: 1,07/2,18/3,34/4,60), bukan-sebagai-pemilih.

**Konsekuensi bagi utang-akar:** geometri-cacat $(R_i,q_i)$ akan **otomatis-terjawab** bila fase-kausal-dinamis memberi manifold-4D — utang-akar dan utang-fase-crumpled dan seleksi-dimensi **semuanya satu**: apakah PSI punya **aturan-tumbuh-kausal** (bukan-statik, bukan-MC-Euclidean) yang ber-atraktor-4D.

## 4. Kejujuran

- Fungsional yang diuji = keluarga **entropi/zeta/heat-kernel spektral statik** + dua-suku-lokal. **Belum-menutup** semua-fungsional-mungkin (multi-skala, non-lokal, higher-moment-terstruktur) — klaim = no-go untuk **kelas-statik-lokal-spektral yang diuji**.
- Redirect ke-dinamis = **berbasis-bukti** (dua-kegagalan + arc-CDT), belum-terbukti-konstruktif: belum-ada aturan-tumbuh-kausal-PSI yang terbukti ber-atraktor-4D size-invariant.
- Zeta-pole sebagai pengukur-dimensi = capaian-sampingan bersih (0-param, akurat).

## 5. Status & rute

| Klaim | Status |
|---|---|
| momen $\langle\lambda\rangle,\langle\lambda^2\rangle$ terkunci | ✅ analitik-eksak |
| no-go fungsional-statik memilih-4D | ✅ terbukti (kelas-diuji) |
| zeta-pole = pengukur-dimensi | ✅ akurat (alat) |
| suku-informasi-statik pemilih-4D | 🔴 TAK-ADA (no-go) |
| aturan-tumbuh-kausal-PSI → 4D | 🔴 frontier-baru (redirect) |

**Rute-tunggal ke-depan:** rumuskan **aturan-tumbuh-kausal** dari PSI (foliasi-generatif kun: simpul-baru menghormati urutan-kausal, bukan-jarak-embedding-statik) → uji atraktor-4D size-invariant. Ini menyatukan seleksi-dimensi + fase-manifold + geometri-cacat menjadi **satu-pertanyaan-dinamis**.
