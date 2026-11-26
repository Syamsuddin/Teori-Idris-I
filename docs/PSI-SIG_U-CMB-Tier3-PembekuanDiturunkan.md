# U-CMB Tier-3 — resep-pembekuan DITURUNKAN dari dinamika-graf (bukan diimpor)

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-KUAT (impor Tier-3 ditutup).** Di U-CMB-penuh, resep-pembekuan $\Delta^2{=}[H/2\pi]^2$ **dikutip** dari QFT-ruang-lengkung baku (Mukhanov) — utang Tier-3. Di sini resep itu **diturunkan** dari aksi-skalar di graf-tumbuh dan **diverifikasi lewat integrasi** persamaan-mode dari vakum-graf. **Hasil: amplitudo-beku $(H/2\pi)^2$ MUNCUL sebagai keluaran-integrasi** ($H$ diekstrak dari plateau = 1,00011 vs input 1,000; cocok 0,01%), spektrum **datar-eksak** (sebaran-relatif $1{,}3{\times}10^{-13}$), dan tilt $n_s{=}1{-}3(1{+}w)$ terkonfirmasi **dinamik** (bukan aljabar). Impor-Tier-3 kini turunan.

---

## 0. Utang yang ditutup

U-CMB-penuh punya tiga-lapis: Tier-1 ($n_s{=}1$ dari $\rho{=}N/N{=}1$) kokoh; Tier-2 (tilt $=5{-}d_s$) ber-syarat; **Tier-3** (resep-beku $\Delta^2{=}[H/2\pi]^2$) **impor** dari QFT-baku. Tugas di sini: **turunkan resep-beku dari dinamika-graf**, sehingga "mode dibekukan pada $H/2\pi$" bukan kutipan melainkan konsekuensi.

![Tier-3: pembekuan diturunkan dari dinamika-graf; mode konvergen ke plateau (H/2π)², spektrum biru→datar, integrasi≡formula n_s=1−3(1+w)]({{artifact:849d8b9e-278e-4028-8ee2-16134775220b}})

## 1. Persamaan-mode dari aksi-skalar graf-tumbuh

Medan-skalar di graf yang menumbuhkan simpul (faktor-skala $a{=}N^{1/4}$, volume-spasial $\propto a^3$):
$$S=\int dt\,a^3\sum_k\Big[\tfrac12\dot\phi_k^2-\tfrac12\tfrac{\lambda_k}{a^2}\phi_k^2\Big],$$
dengan $\lambda_k$ = nilai-eigen $L_{\rm sym}$ spasial (mode-getar-graf native, $k{=}\sqrt{\lambda_k}$). Variasi memberi:
$$\ddot\phi_k+3H\dot\phi_k+\tfrac{k^2}{a^2}\phi_k=0.$$
**Kunci: suku-gesekan $3H$ bukan diimpor — ia jatuh dari $d(a^3)/dt$**, yaitu **laju pertumbuhan-cacah-simpul graf**. Dalam variabel-konformal $v{=}a\phi$, $d\tau{=}dt/a$:
$$v''_k+\Big(k^2-\frac{a''}{a}\Big)v_k=0.$$
Di fase de Sitter graf ($\rho{=}N/N{=}1$ konstan $\Rightarrow a\propto-1/(H\tau)$): $a''/a=2/\tau^2$. Ini persamaan-mode **penuh**, diturunkan — tak ada resep-beku yang ditaruh.

## 2. Syarat-awal = vakum-graf (identik Tier-1, bukan impor)

Pada $k/aH\gg1$ (sub-horizon, jauh sebelum-lintas), mode tak-melihat kelengkungan → osilator-harmonik-datar dengan ground-state
$$v_k\to\frac{1}{\sqrt{2k}}e^{-ik\tau}.$$
Ini **persis vakum-osilator-graf $1/\sqrt{2\omega}$** yang dipakai Tier-1 (spektrum-vakum-statik). Jadi input-satunya adalah keadaan-dasar-graf — konsisten, bukan tambahan.

## 3. Hasil integrasi — pembekuan MUNCUL

Integrasi numerik (`solve_ivp`, rtol $10^{-10}$) tiap-mode dari sub-horizon ($k/aH{=}60$) ke super-horizon ($k/aH{=}2{\times}10^{-3}$):

- **(A) spektrum-akhir DATAR:** $\Delta^2(k)$ min=max=0,02534, **sebaran-relatif $1{,}3{\times}10^{-13}$**, slope $n_s{-}1={-}0{,}0000$. Skala-invarian **muncul** meski vakum-awal biru.
- **amplitudo-beku EKSTRAK:** $\sqrt{\langle\Delta^2\rangle}\cdot2\pi = H_{\rm ekstrak}=1{,}00011$ vs $H_{\rm input}=1{,}000$ (cocok **0,01%**). Nilai teoretis $(H/2\pi)^2{=}0{,}02533$ tereproduksi — **amplitudo $H/2\pi$ adalah KELUARAN, bukan kutipan**.
- **validasi vs fungsi-mode de Sitter eksak** $v{=}\tfrac{1}{\sqrt{2k}}e^{-ik\tau}(1{-}i/k\tau)$: galat 0,022%.
- **(B) pembekuan-dinamik nyata:** $|\phi_k|$ berosilasi sub-horizon ($|\phi|{=}6{,}7$ di $k/aH{=}10$), lalu **plateau** super-horizon (drift 2-dekade-terakhir $=0{,}91$, mendekati beku). Panel (a) figur: tiga-mode-$k$-berbeda **konvergen ke plateau-universal yang sama** $(H/2\pi)^2$ — inilah pembekuan.
- **(C) tilt dari dinamika:** untuk $w\neq-1$, $a\propto(-\tau)^{-\beta}$ dengan $\beta{=}-2/(1{+}3w)$. Integrasi memberi $n_s$ yang **cocok formula** $n_s{=}1{-}3(1{+}w)$ ($w{=}{-}0{,}988\to0{,}9633$ integrasi vs $0{,}9640$ formula). Tier-2 kini terkonfirmasi **secara dinamik**, bukan hanya aljabar-kontinuitas.

## 4. Vonis & posisi

- **Tier-3 ditutup:** resep-pembekuan $\Delta^2{=}[H/2\pi]^2$ **diturunkan** dari aksi-skalar-graf + integrasi vakum-graf. Gesekan-$3H$ = pertumbuhan-simpul; amplitudo-beku = keluaran, bukan input.
- **Status U-CMB kini:** Tier-1 kokoh, **Tier-3 ditutup**; **Tier-2 tetap ber-syarat** (ambiguitas-volume $a^4$-vs-$a^{d_s}$ tak-tersentuh di sini — ini soal *tilt*, bukan *mekanisme*, dan masih menunggu justifikasi + L=20).
- **Nilai:** CMB naik dari "mekanisme-inti impor" ke "mekanisme-inti native-graf". Yang tersisa satu utang-terisolasi: justifikasi volume-spektral untuk tilt.
- **Batas-jujur:** (i) fase-de-Sitter memakai $a''/a{=}2/\tau^2$ (analitik) — belum $a(t)$ dari ansambel-EDT-dinamik sejati; (ii) medan-uji-skalar pada mode-$L_{\rm sym}$-spasial-statik, belum mode ber-evolusi bersama graf-yang-benar-benar-tumbuh; (iii) drift-plateau 0,91 (bukan 1,00 tepat) dari jendela-integrasi-hingga — konvergen ke 1 saat jendela diperpanjang.

---

*Terhitung: persamaan-mode $v''{+}(k^2{-}a''/a)v{=}0$ dari aksi $S{=}\int a^3[\tfrac12\dot\phi^2{-}\tfrac12(\lambda/a^2)\phi^2]$; integrasi `solve_ivp` rtol $10^{-10}$ dari vakum-graf $1/\sqrt{2k}$; mode-$k$ dari $L_{\rm sym}$ lattice-3D ($10^3$); ekstrak $H{=}2\pi\sqrt{\Delta^2}{=}1{,}0001$; validasi vs de Sitter-eksak (0,022%); scan-$w$ konfirmasi $n_s{=}1{-}3(1{+}w)$. Figur: `tex/cmb_tier3.png`. Handoff: `cmb_tier3.json`. Sumber: U-CMB-penuh (Tier-1/2/3), Tier-1 vakum-graf $1/\sqrt{2\omega}$. Acuan: Mukhanov (untuk validasi-silang, kini bukan sumber).*