# Uji Satu Domain: angkatan informasi minimal bertahan hanya di kopling sangat kuat

> **Catatan kesalahan:** 1 adendum sesudah tahap 2 (v2 menggantikan v1 yang dihentikan); 4 klausul cacat rumusan; 1 butir diselesaikan tidak buta (seluruh tahap 2 v2). Rincian di §5.

*19 Desember 2026, 05:50 WITA. Atas "Ya kerjakan" Pak Syams (05:20 WITA) untuk `Rancangan_UjiSatuDomain_K4_2026-12-19.md`. Bacaan M1 dengan PSI-Angkat berstatus kandidat, belum diterapkan; varian I-1 dan I-$\ell$. Beku:*

- tahap 1 `f92d52bc…`;
- tahap 2 v1 `77b12d5c…` **(tersalip, 19 Des 2026: dihentikan sesudah 18 dari 120 titik, karena grid suhunya di atas skala tata)**;
- **tahap 2 v2 `b89a85d7…` (berlaku, TIDAK BUTA)**.

*Keempat berkas terunggah byte-identik. Belum dijahit ke dokumen master.*

## Abstrak

Jalan keluar 1 dari masalah dinding domain berbunyi: alam semesta mulai sebagai salinan satu sel bibit (**PSI-Angkat**), sehingga hanya ada satu domain Néel. Keadaan awal itu punya kelebihan energi terhadap vakum sejati (Lema 55). Bila kelebihan itu termalisasi, satu domain bertahan hanya jika suhu efektifnya di bawah suhu leleh tata Néel.

**Hasil (tidak buta untuk tahap 2):**

1. **Tata Néel ada, tetapi rapuh.** Model Coulomb klasik orde nol $K_4$ tertata sempurna pada suhu rendah ($U_4=2/3$, $\langle|M|\rangle=1$). Tata itu meleleh pada:
   - $T\in(0{,}006;\,0{,}010)$ untuk I-1;
   - $T\in(0{,}0036;\,0{,}010)$ untuk I-$\ell$.

   Suhu leleh ini 30–90 kali lebih kecil dari celah loncat ($1/3$), karena ada banyak penataan ulang muatan yang murah (termurah $0{,}030$).
2. **Ramalan T2 lolos di kedua varian.** Wilayah satu domain $x<x_{\rm win}$ lebih sempit dari wilayah sah kopling kuat:
   - I-1: $0{,}0071\le x_{\rm win}\le0{,}0149$, yaitu 23–49% dari $x_v=0{,}0304$;
   - I-$\ell$: $0{,}0014\le x_{\rm win}\le0{,}0086$, yaitu 13–80% dari $x_v=0{,}0108$.
3. **Di tepi wilayah sah, kelebihan energinya beberapa kali lipat energi leleh:** $0{,}274$ lawan $\le0{,}065$ per sel (I-1), $0{,}095$ lawan $\le0{,}061$ (I-$\ell$).

**Akibat.** Bila termalisasi berlaku, PSI-Angkat menyelamatkan satu domain hanya pada kopling sangat kuat. Di sana keterjeratan vakum lebih kecil lagi: $\eta\le0{,}019$–$0{,}031$, sehingga $\ell/\ell_P\le0{,}27$–$0{,}35$ (I-1). Ketegangan dengan C12 ($\ell\approx\ell_P$) **menajam**. Usul neraca: entri C, aktif-berisiko.

## 1. Lema

Lema 52–54 (angkatan bertahan; angkatan klasik memberi ±Néel; invarian dek tidak sama dengan tanpa dinding) dan pernyataan Lema 55 ada di rancangan, dengan bukti. Di sini hanya Lema 55 dan statusnya.

**Lema 55 (kelebihan energi angkatan).** $\Delta E(x)=x^2\Sigma+O(x^4)$ per sel, dengan $\Sigma=\sum_{b\in\text{sel}}|w_b|^2/\Delta_b$.

*Status:* teorema orde utama, dikalibrasi (S2). Nilainya, dihitung sebelum hasil MC:

| varian | $\Sigma$ | ve (12 ikatan) | ef (60) | ft (12) |
|---|---|---|---|---|
| I-1 | 295,76 | 144,00 | 7,76 | 144,00 |
| I-$\ell$ | 822,77 | 407,29 | 8,19 | 407,29 |

**Kriteria.** Batas $x_{\rm win}$ ditentukan oleh $x_{\rm win}^2\Sigma=E_{\rm kl}(T_c)-E_{\rm kl}(0)$.

## 2. Gerbang tahap 1 (semua lolos)

| kode | kontrol | hasil |
|---|---|---|
| S1 | Ising kubik, persilangan Binder $L=8,12,16$ | $T_c=4{,}5073$ (target $4{,}5115$; selisih $0{,}09\%$) |
| S2 | Lema 55 pada rantai Schwinger $N=12$ | $d=0{,}11\%$, $0{,}45\%$, $1{,}74\%$; nisbah $3{,}97$ |
| S3 | (a) $E$(Néel)/sel supersel $2^3$; (b) energi inkremental MC | (a) $41/120$, selisih $8\times10^{-16}$; (b) selisih 0 |
| S4 | parameter tata di ±Néel | $+1$, $-1$ |
| S5 | keseimbangan rinci, 70 keadaan | $\chi^2=64{,}2$, $p=0{,}64$ |

## 3. Hasil tahap 2 v2 (tidak buta)

**Pindai suhu rendah** (10 suhu log-rata dari $10^{-4}$ sampai $10^{-2}$, $L=2,3,4$, awal +Néel). Ditampilkan $U$ / $\langle|M|\rangle$ / $E$ per sel untuk $L=4$:

| $T$ | I-1 | I-$\ell$ |
|---|---|---|
| $\le0{,}0022$ | 0,667 / 1,000 / 0,34167 | 0,667 / 1,000 / 0,12576 |
| 0,0036 | 0,667 / 0,999 / 0,34185 | 0,667 / 0,986 / 0,12730 |
| 0,0060 | 0,664 / 0,868 / 0,35645 | 0,136 / 0,131 / 0,16560 |
| 0,0100 | 0,043 / 0,062 / 0,40693 | 0,022 / 0,044 / 0,18625 |

$L=2$ dan $L=3$ berperilaku sama (`results/SatuDomain_K4_hasil.json`).

**T1 (ada fase tertata): lolos** untuk kedua varian ($U_4=2/3$ di suhu terendah).

**Kurung suhu leleh dan $x_{\rm win}$.** Batas atas diambil dari suhu kacau terendah, sesuai aturan v2. Batas bawah diambil dari suhu tertata tertinggi (deskriptif).

| varian | tertata s.d. $T$ | kacau mulai $T$ | $\Delta E_c$ | $x_{\rm win}$ | $x_{\rm win}/x_v$ | $\Delta E(x_v)$ |
|---|---|---|---|---|---|---|
| I-1 | 0,0060 | 0,0100 | 0,0148–0,0653 | 0,0071–0,0149 | 0,23–0,49 | 0,274 |
| I-$\ell$ | 0,0036 | 0,0100 | 0,0015–0,0605 | 0,0014–0,0086 | 0,13–0,80 | 0,095 |

**T2 ($x_{\rm win}<x_v$): lolos** di kedua varian, bahkan dengan batas atas.

**T3 (deskriptif): keterjeratan di tepi jendela satu domain** (batas atas $x_{\rm win}$, rumus L51):

| potongan | I-1: $\eta$ | I-1: $\ell/\ell_P$ | I-$\ell$: $\eta$ | I-$\ell$: $\ell/\ell_P$ |
|---|---|---|---|---|
| (110) lewat $n_3$ | 0,0268 | 0,327 | 0,0553 | 0,470 |
| (110) lewat $n_1$, $n_2$ | 0,0186 | 0,273 | 0,0372 | 0,386 |
| (100) | 0,0313 | 0,354 | 0,0651 | 0,510 |
| (111) | 0,0258 | 0,321 | 0,0528 | 0,460 |

Nilai C12 ($\eta=0{,}250$–$0{,}311$) jauh di atas semuanya.

## 4. Vonis

Menurut aturan beku (v2, tidak buta): **T1 lolos, T2 lolos.**

M1 (PSI-Angkat + termalisasi) hidup hanya di kopling lebih kuat dari $x_{\rm win}$ (I-1: $x\lesssim0{,}015$). Di sana $\ell/\ell_P\lesssim0{,}35$, sehingga ketegangan dengan $\ell\approx\ell_P$ (R2) menajam. **Usul entri neraca C (aktif-berisiko):** "satu domain dari informasi minimal, bersyarat termalisasi, hanya di kopling sangat kuat."

**Disiplin tiga cabang.**

- **Positif:** tata ±Néel ada pada suhu berhingga. PSI-Angkat tidak gugur secara langsung.
- **Negatif:** jalan "satu domain di seluruh wilayah kopling kuat" tertutup bila termalisasi berlaku.
- **Ambigu, wajib diuji dengan memisahkan variabel:** termalisasi itu sendiri. Kelebihan energi Lema 55 tersimpan di fluktuasi loncat virtual. Apakah ia benar-benar berpindah ke penataan ulang muatan klasik belum diketahui. Bila tidak (keadaan pra-termal), M1 dapat bertahan pada $x$ yang lebih besar.

## 5. Catatan kesalahan rinci

1. **S1 (klausul cacat 1):** klausul tidak mengatur silang ganda. $U_{12}-U_{16}$ bersilang tiga kali karena derau; semua kombinasi tetap dalam 1%. Tidak mengubah vonis gerbang.
2. **Tahap 2 v1 (klausul cacat 2 dan 3):** lantai grid $0{,}01$ dipilih tanpa mengetahui skala energi tukar ($0{,}03$). Kriteria "silang pertama" juga tidak punya syarat keberartian. Ketahuan sesudah 18 titik I-1 $L=4$ terlihat (semua kacau). v1 dihentikan dan **diberi penanda tersalip**; v2 dibekukan, **tidak buta**.
3. **Tahap 2 v2 (klausul cacat 4):** syarat keberartian $\max U>0{,}1$ tidak menyingkirkan wilayah jenuh. Di sana $U=2/3$ persis untuk semua $L$, dan tanda selisihnya hanya pembulatan ($10^{-16}$). Aturan silang memberi $T_c=0{,}0022$ (I-1) dan $0{,}0013$ (I-$\ell$), padahal itu artefak; $\Delta E_c$ dari situ $\approx0$. Kesimpulan T2 tidak berubah karena batas atas sudah di bawah $x_v$. Kurung pada §3 memakai titik tertata dan kacau yang tidak bergantung pada aturan silang.

## 6. Batas

1. Termalisasi diandaikan (lihat §4, ambigu).
2. Model klasik orde nol; koreksi $O(x^2)$ pada suhu leleh tidak dihitung.
3. Supersel kecil ($L\le4$, 64 sel). Suhu leleh hanya dikurung dengan faktor 1,7 (I-1) sampai 2,8 (I-$\ell$), bukan diukur. Sifat transisinya (kontinu atau loncat) belum diketahui.
4. Varian II tidak dicakup.
5. Rentang $T\ge0{,}01$ untuk I-$\ell$ tidak dihitung (v1 dihentikan sebelum sampai). Jadi $T_{\rm eff}(x_v)$ untuk I-$\ell$ hanya diketahui $>0{,}01$. Untuk I-1: $\Delta E(x_v)=0{,}274$ melampaui $E_{\rm kl}(0{,}616)-E_0=0{,}178$, sehingga $T_{\rm eff}(x_v)>0{,}6$, lebih dari 60 kali suhu leleh.

## 7. Usul jahitan (belum dikerjakan)

- **Neraca:** entri C seperti §4.
- **Daftar Utang:** U-Dinding-Domain mendapat cabang "M1 bersyarat termalisasi; uji pra-termal". Utang baru kecil: U-Suhu-Leleh-Néel (sifat transisi, $L$ lebih besar).
- **Makalah:** §4.53.
- **PSI v1.1:** PSI-Angkat dicatat sebagai kandidat, belum diterapkan.

## Rujukan

1. Nilai $T_c$ Ising kubik $4{,}5115$ dipakai sebagai kalibrasi baku [baku, tidak diperiksa ulang di sesi ini].
2. Dokumen Project: `Rancangan_UjiSatuDomain_K4_2026-12-19.md` (Lema 52–55), `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md`, `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md` (P6, pencarian lengkap), `PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md` (L51, $x_v$).

**Berkas:**
- hasil: `results/SatuDomain_K4_hasil.json`;
- kode: `.cache/sd/kmc.c`, `.cache/sd/ising.c`;
- data gerbang: `.cache/sd/S1.json`, `.cache/sd/S2_S5.json`, `.cache/sd/stage2_sigma.json`.
