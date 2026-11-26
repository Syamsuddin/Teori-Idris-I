# U-CMB Tier-2 — mengapa volume-fluktuasi = volume-SPEKTRAL (resolusi utang-tilt)

**Metodologi: CAEM (komputasi).** **Cabang-hasil: POSITIF-BERSYARAT→PRINCIPLED (ambiguitas-volume ditutup secara argumentatif; verifikasi-angka-final tetap menunggu L=20).** Utang Tier-2 (U-CMB-penuh): tilt-merah $n_s{=}5{-}d_s$ hanya muncul **jika** volume-fluktuasi adalah volume-**spektral** $a^{d_s}$, bukan cacah-simpul $a^4$ — dan pencampuran itu tampak *ad-hoc*. Di sini ditunjukkan: pilihan itu **bukan bebas, melainkan diwariskan**. (1) Difusi di graf **anomali** ($d_s\neq d_H$) — divalidasi terukur pada Sierpinski ($d_w{=}2{,}34{>}2$ sub-difusif; $d_s{=}1{,}23$ vs $d_H{=}1{,}51$, celah nyata). (2) Kerapatan-energi-Friedmann TI **adalah** kerapatan-termodinamik heat-kernel (warisan U-Jacobson, $R^2{=}0{,}9999$, CMB-independen) — yang **per-definisi** hidup di skala-spektral. Maka $V{=}a^{d_s}$ **dipaksa**, bukan dipilih → $n_s{=}5{-}d_s$ **principled**. Sign-check non-trivial: tilt-merah MENUNTUT $d_s{>}4$; U-FSS memberi $4{,}035$.

---

## 0. Utang yang tersisa

Setelah Tier-1 (mekanisme→datar, kokoh) dan Tier-3 (resep-beku diturunkan), satu utang berdiri: **tilt-merah**. Relasi $n_s{=}5{-}d_s$ memakai $E{=}a^4$ (cacah-simpul) TETAPI $V{=}a^{d_s}$ (spektral). Kalau kedua-nya $a^4$, tilt hilang ($n_s{=}1$). **Pertanyaan:** apakah ada alasan-independen (bukan "cocok-CMB") mengapa volume-fluktuasi harus $a^{d_s}$?

![Resolusi tilt: difusi anomali di Sierpinski (d_s≠d_H, sub-difusif d_w>2), warisan ρ-Friedmann=termo-heat-kernel → volume-spektral → tilt n_s=5−d_s principled, sign-check d_s>4]({{artifact:fe64cad8-cd0c-4491-aa9c-cea320830874}})

## 1. Difusi di graf itu anomali — dan itu terukur

Klaim-fisis: operator yang mengatur fluktuasi ($L_{\rm sym}$, lewat heat-kernel $e^{-tL}$) "melihat" ruang secara **difusif**. Di ruang-fraktal/tak-teratur, difusi **tidak** mengisi volume sebanding cacah-simpul — ia diatur **dimensi-spektral** $d_s$, bukan dimensi-Hausdorff $d_H$. Ini bukan spekulasi; ia teorema-standar geometri-fraktal, dan bisa **diukur**.

**Validasi-mesin pada Sierpinski** (nilai-eksak diketahui: $d_H{=}\ln3/\ln2{=}1{,}585$, $d_s{=}2\ln3/\ln5{=}1{,}365$, $d_w{=}\ln5/\ln2{=}2{,}322$):

| besaran | metode | terukur | eksak |
|---|---|---|---|
| $d_H$ | pertumbuhan-bola BFS $N(r)\sim r^{d_H}$ | 1,510 | 1,585 |
| $d_s$ | heat-kernel $\mathrm{Tr}\,e^{-tL}\sim t^{-d_s/2}$ | 1,234 | 1,365 |
| $d_w$ | MSD jalan-acak $\langle r^2\rangle\sim t^{2/d_w}$ | 2,337 | 2,322 |

- **$d_w{=}2{,}34{>}2$ → difusi SUB-normal:** jalan-acak menyebar **lebih-lambat** dari difusi-biasa. Volume-terjelajah tumbuh $\propto t^{d_s/2}$, bukan $t^{d_H/2}$.
- **$d_s{<}d_H$ (celah $\approx0{,}22$, terukur):** volume-yang-"dilihat"-difusi **beda** dari cacah-simpul. Relasi-Einstein $d_s{=}2d_H/d_w$ terkonfirmasi ($1{,}29$ vs $1{,}23$).

Kesimpulan-poin-1: **"volume-difusif" $a^{d_s}$ dan "volume-cacah" $a^{d_H}$ adalah dua-hal-berbeda yang terukur** — memilih yang mana bukan pilihan-kosmetik, ia soal-fisis: operator-mana yang mengatur fluktuasi.

## 2. Warisan non-sirkular: ρ-Friedmann sudah per-volume-spektral

Kunci-penutup, dan alasan ini **bukan** numerologi: kita **tidak** memilih $V{=}a^{d_s}$ agar cocok CMB. Ia **diwariskan** dari hasil-sebelumnya yang CMB-independen:

- **U-Jacobson** ($R^2{=}0{,}999999$, corr$(U,\kappa){=}-1$) menetapkan bahwa energi-Friedmann TI **adalah** energi-termodinamik heat-kernel: $U{=}\langle\lambda\rangle_t{=}\sum\lambda\,e^{-t\lambda}/Z$, dengan $Z{=}\mathrm{Tr}\,e^{-tL}$.
- Kerapatan-termodinamik itu **per-definisi** dinormalisasi oleh $Z\sim t^{-d_s/2}$ — yaitu **volume-spektral**, bukan cacah-simpul. Heat-kernel **tidak tahu** tentang $d_H$; ia hanya melihat spektrum.
- Karena $\rho$ dalam $H^2\propto\rho$ (U-Friedmann) diwarisi dari kerapatan-termo-Jacobson, maka $\rho$ **otomatis** per-volume-spektral.

Jadi rantai-nya menjadi (tanpa asumsi-baru):
$$E=\mathrm{Tr}\,L_{\rm sym}=N=a^4\ \text{(cacah, eksak)},\quad V_{\rm fluktuasi}=a^{d_s}\ \text{(spektral, WARISAN Jacobson)}$$
$$\Rightarrow\ \rho\sim a^{4-d_s}\ \Rightarrow\ 3(1+w)=d_s-4\ \Rightarrow\ \boxed{n_s=5-d_s}\ \text{principled}.$$

## 3. Sign-check non-trivial (uji-jatuh tetap tajam)

Argumen ini bisa **salah-arah** dan itu yang membuatnya falsifiabel: tilt-**merah** teramati ($n_s{<}1$) MENUNTUT $d_s{>}4$ (agar $4{-}d_s{<}0$). Kalau $d_s{<}4$, relasi memberi tilt-**biru** — kontradiksi observasi, argumen jatuh. U-FSS memberi $d_s{=}4{,}035{>}4$ (independen, ekstrapolasi $N{\to}\infty$) — **tanda benar**. Ini bukan disetel: kalau FSS memberi $3{,}97$, seluruh konstruksi runtuh.

**Status uji-jatuh (tak-berubah, kini lebih-bermakna):** L=20 mengunci $d_s$. Bila $d_s{=}4{,}035{\pm}0{,}005\Rightarrow n_s{=}0{,}965{\pm}0{,}005$ (cocok Planck). Bila $d_s{\to}4{,}00\Rightarrow n_s{\to}1$ (tanpa-tilt) — Tier-2 jatuh meski argumen-volume benar.

## 4. Vonis & posisi

- **Ambiguitas-volume DITUTUP secara argumentatif:** $V{=}a^{d_s}$ **diwariskan** dari identifikasi $\rho$-Friedmann $=$ kerapatan-termo-heat-kernel (U-Jacobson), bukan dipilih untuk cocok. Difusi-anomali ($d_s{\neq}d_H$) memberi makna-fisis konkret, terukur di Sierpinski.
- **Tier-2 naik: BER-SYARAT → PRINCIPLED-tetapi-menunggu-angka.** Alasan-*mengapa* kini kokoh (warisan non-sirkular + sign-check). Yang tersisa murni **angka**: kunci $d_s$ via L=20.
- **U-CMB kini:** Tier-1 kokoh, Tier-3 ditutup, **Tier-2 principled** (menunggu L=20). Ketiga-lapis terjahit secara internal — CMB dari "tembok" menjadi "prediksi-tunggal $n_s{=}5{-}d_s$ yang jatuh-atau-tegak bersama ruang-waktu-4D".
- **Papan-skor:** masih belum-formal-naik (menunggu L=20), tetapi #8 kini punya **satu observabel-terkunci** yang menautkannya ke #1.
- **Batas-jujur:** (i) argumen-warisan bersandar pada identifikasi $\rho_{\rm Friedmann}{=}\rho_{\rm termo-Jacobson}$ — kokoh tapi bukan turunan-aksi-langsung; (ii) Sierpinski memvalidasi *mesin* $d_s{\neq}d_H$, bukan geometri-fisis-4D (di 4D-teratur $d_s{=}d_H$, anomali-nya justru dari koreksi-FSS $d_s{=}4{,}035$); (iii) angka-final tetap sandera L=20.

---

*Terhitung: Sierpinski level-7 ($N{=}3282$); $d_H$ bola-BFS, $d_s$ heat-kernel $\mathrm{Tr}\,e^{-tL}$, $d_w$ MSD jalan-acak (400 walker × 1500 langkah); relasi-Einstein $d_s{=}2d_H/d_w$ terkonfirmasi; warisan $\rho{=}$ kerapatan-termo-Jacobson $\Rightarrow V{=}a^{d_s}$; sign-check $d_s{>}4$. Figur: `tex/cmb_tilt_resolusi.png`. Handoff: `cmb_diffusion.json`. Sumber: U-CMB-penuh (Tier-2), U-Jacobson ($\rho{=}$termo-heat-kernel, $R^2{=}0{,}9999$), U-FSS ($d_s{=}4{,}035$). Acuan: Rammal–Toulouse (difusi-fraktal, $d_s{=}2d_H/d_w$), Planck 2018.*