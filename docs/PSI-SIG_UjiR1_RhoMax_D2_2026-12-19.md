# Uji R1: batas kerapatan energi dari lingkaran energi proses D2

*19 Desember 2026. Arah R1 dari `Telaah_ReverseEngineering_EraPlanck_2026-12-19.md`. Pra-registrasi dua tahap: tahap 1 (gerbang) sha256 `5e8f1c81fed21c40a6c710cc6955a389c825ba2947024ab5ec8e9b7a22ced5f1`, tahap 2 (ramalan) sha256 `26ca27564d4bf6d6c3bacf8f21c4d448a74f24bff9144759593e7606adedbad0`, dibekukan sebelum nilai kristal $K_4$ dibaca.*

**Catatan kesalahan: 0 adendum sesudah tahap 2; 0 klausul cacat rumusan; 0 butir diselesaikan tidak buta.**

## Abstrak

Dalam kosmologi kuantum simpal, kerapatan materi punya batas atas sekitar $0{,}41\rho_P$, dan singularitas Big Bang diganti pantulan. Uji ini menanyakan apakah Teori Idris punya batas yang setara, tanpa memasang apa pun. Jawabannya: **ya untuk materi fermion, tidak untuk boson.**

- Energi satu-partikel proses D2 dibatasi $\pi\hbar/\tau=7{,}004\,\hbar c/\ell$ (Lema 58).
- Kerapatan energi sektor fermion (20 pita fisis per sel) dibatasi $\rho_{\max}=3{,}868\,(\ell_P/\ell)^4\rho_P$, yaitu $2{,}5$–$3{,}9\,\rho_P$ untuk $\ell/\ell_P=1{,}00$–$1{,}11$ (Lema 59; numerik internal; ketiga ramalan buta lolos).
- Sektor boson (foton) tidak punya batas karena okupasinya tak terbatas (Lema 60).
- Akibat jujur: energi vakum laut Dirac yang sama adalah $-1{,}93\,(\ell_P/\ell)^4\rho_P$. Masalah konstanta kosmologi (selisih sekitar 122 orde) muncul utuh di jalur $K_4$ (Akibat 61).

## 0. Sambungan dengan dokumen lama

Dipakai ulang: Kamus Planck (Lema 21–22: $c\tau/\ell=2\sqrt2\kappa$, $\sin(E\tau/2\hbar)=\kappa\sigma$, 84 pita per sel, 64 di antaranya datar di $|\varepsilon|=\pi$); V1 dengan cakupan (a) (PSI v1.1 §3c: materi = laut Dirac fermion, foton = boson terpisah); C12 ($\ell/\ell_P=1{,}00$–$1{,}11$, kopling lemah); C14–C15 ($\ell/\ell_P\le0{,}27$–$0{,}63$ pada kopling kuat). Modul: `kiral_lib.k4_complex`, `bloch_D`, berkas `flags_k4.pkl`.

## 1. Lema

**Lema 58 (batas energi satu-partikel).** Setiap pita proses $U_{D2}$ memenuhi $|E|\le\pi\hbar/\tau=7{,}004\,\hbar c/\ell$.

*Bukti.* Lema 21: $E=\hbar\varepsilon/\tau$ dengan $\varepsilon=\pi-|\theta|\in[-\pi,\pi]$, $\theta$ fase eigen. Lalu $\pi\hbar/\tau=\pi\hbar c/(0{,}448534\,\ell)$. $\square$ *Status: teorema.*

**Lema 59 (batas kerapatan sektor fermion).** Di bawah V1 cakupan (a), dengan 20 pita tak-datar sebagai medan materi, energi eksitasi di atas vakum per volume memenuhi
$$\rho\le\rho_{\max}=\frac{\hbar\,S_A}{\tau\,V_{\rm sel}},\qquad S_A=\big\langle\textstyle\sum_{20}|\varepsilon(\mathbf q)|\big\rangle_{\rm BZ}=2\big\langle\sum_{i=1}^{10}2\arcsin(\kappa\sigma_i(\mathbf q))\big\rangle_{\rm BZ},$$
dengan $V_{\rm sel}=4\cdot2^{3/2}\,\ell^3=11{,}314\,\ell^3$. Batas tercapai oleh keadaan yang membalik seluruh laut (semua tingkat negatif kosong, semua positif terisi).

*Bukti.* Hamiltonian bebas $H=\sum_k\varepsilon_k(n_k-\tfrac12)$ dengan $n_k\in\{0,1\}$ (Pauli). Relatif terhadap vakum (tingkat negatif terisi), energi eksitasi $=\sum_{\varepsilon_k>0}\varepsilon_kn_k+\sum_{\varepsilon_k<0}|\varepsilon_k|(1-n_k)\le\sum_k|\varepsilon_k|$. Bagi dengan cacah sel dan $V_{\rm sel}$, dan pakai $E=\hbar\varepsilon/\tau$. $\square$ *Status: teorema; nilai $S_A$ numerik internal.*

Dengan $\rho_P=\hbar c/\ell_P^4$:
$$\frac{\rho_{\max}}{\rho_P}=Q_A\Big(\frac{\ell_P}{\ell}\Big)^4,\qquad Q_A=\frac{S_A}{0{,}448534\times11{,}314}.$$

**Lema 60 (sektor boson tanpa batas).** Untuk medan boson foton (cakupan (a)), kerapatan energi tidak terbatas, walaupun setiap kuantum punya $|E|\le\pi\hbar/\tau$.

*Bukti.* Okupasi boson $n_k\in\mathbb N$ tak terbatas, jadi $\sum_k\varepsilon_kn_k$ tak terbatas. $\square$ *Status: teorema.*

**Akibat 61 (energi vakum).** Energi vakum laut Dirac per volume adalah $-\tfrac12S_A\hbar/(\tau V_{\rm sel})=-\tfrac12\rho_{\max}$, yaitu $-1{,}93\,(\ell_P/\ell)^4\rho_P$. Lingkaran energi membuatnya berhingga, tetapi berskala Planck: masalah konstanta kosmologi tidak diselesaikan, hanya dibuat berhingga.

## 2. Gerbang (tahap 1)

| gerbang | syarat | hasil |
|---|---|---|
| G1 kalibrasi kubik | pipa grid+SVD memulihkan rata-rata BZ yang dihitung lewat kuadratur Gauss–Legendre independen, selisih $\le10^{-4}$ | $2{,}7\times10^{-8}$, lolos |
| G2 konvergensi $K_4$ | $|S_A(32)-S_A(24)|/S_A\le10^{-3}$ | $4{,}9\times10^{-8}$, lolos (nilai tidak dibaca) |
| G3 $\kappa$ | nisbah singular diskriminan Szegedy terhadap $D$ konstan; $2\sqrt2\kappa=0{,}448534$ | sebaran 0; $0{,}4485340$, lolos |
| G4 volume | $|\det T|=4$, $\ell=1/\sqrt2$ | lolos |

## 3. Ramalan (tahap 2) dan hasil

| ramalan (semua buta) | hasil | vonis |
|---|---|---|
| P1: $Q_A\in[2{,}5;5{,}5]$ | $Q_A=3{,}868$ ($S_A=19{,}631$; batas atas kasar $20\times1{,}7794=35{,}59$) | lolos |
| P2: $Q_A/1{,}11^4>0{,}41$ | $2{,}548$ | lolos (deskriptif; 0,41 angka model LQC, bukan data) |
| P3: $Q_B/Q_A\in[6;20]$, $Q_B$ memasukkan 64 pita datar | $Q_B=43{,}49$; nisbah $11{,}24$ | lolos |

$\rho_{\max}/\rho_P$ menurut rezim:

| $\ell/\ell_P$ | rezim | $\rho_{\max}/\rho_P$ |
|---|---|---|
| 1,00–1,11 | kopling lemah (C12) | 3,87–2,55 |
| 0,63–0,46 | tepi wilayah sah kopling kuat (C14) | 24,6–86,4 |
| 0,35–0,27 | jendela satu domain (C15) | 258–728 |

## 4. Makna

**Yang berdiri.** Idris punya kerapatan maksimum untuk materi, sebagai akibat langsung dari waktu diskret dan Pauli, tanpa memasang parameter. Ia berorde $\rho_P$ seperti di kosmologi kuantum simpal, tetapi sekitar 6–9 kali lebih longgar dari $0{,}41\rho_P$ pada kopling lemah, dan jauh lebih longgar pada kopling kuat.

**Yang tidak berdiri, dan kritik utamanya:**

1. **Belum ada pantulan.** Batas kerapatan bukan pantulan. Pantulan menuntut dinamika gravitasi (persamaan Friedmann termodifikasi), yang belum ada di jalur $K_4$.
2. **Boson membobol batas** (Lema 60). Kalau foton boson fundamental, kerapatan total tak terbatas, dan singularitas tidak dicegah oleh lingkaran energi. Batas penuh hanya ada bila semua derajat kebebasan dasar berstatistik fermion, dengan boson sebagai keadaan majemuk. Ini menyambung langsung ke U-Spin-Statistik dan menjadi titik keputusan postulat, bukan hasil.
3. **Konstanta kosmologi** (Akibat 61): energi vakum $\sim2\rho_P$, sekitar $10^{122}$ kali nilai teramati. Lingkaran energi tidak menyelesaikan masalah ini.
4. **Pita datar.** Bila 64 pita datar ikut dihitung, batasnya 11 kali lebih besar. Status fisis pita datar (derajat kebebasan bendera proses Szegedy) belum diputuskan.

**Disiplin tiga cabang.** Positif: Konjektur 62 (di bawah). Negatif: "lingkaran energi saja mencegah singularitas" tertutup untuk sektor boson (Lema 60). Ambigu: status pita datar, diuji ulang dengan memisahkan apakah pita datar terisi oleh dinamika uniter dari keadaan fisis.

**Konjektur 62 (pantulan Idris, belum diuji).** Bila semua derajat kebebasan dasar fermion dan persamaan Friedmann jalur $K_4$ diturunkan dengan suku koreksi dari Lema 22, alam semesta Idris memantul pada $\rho\approx\rho_{\max}$, bukan pada singularitas. Titik gugur: suku koreksi berasal dari batas atas yang terlalu longgar untuk menghentikan keruntuhan, atau tandanya berlawanan.

## 5. Jahitan (selesai 19 Des 2026 09:10 WITA, neraca v45; semula usulan)

- Neraca: A39 (P1, P3 lolos; Lema 58–59), B38 ("lingkaran energi saja mencegah singularitas", gugur untuk boson, Lema 60), D18 (Konjektur 62).
- Register: baris Lema 58–61.
- Daftar Utang: U-Pantulan-Idris (Friedmann jalur $K_4$); catatan ke U-Spin-Statistik (Lema 60 mengikat batas pada statistik); catatan ke utang konstanta kosmologi (Akibat 61).
- Makalah: §4.55.

## Rujukan yang dipakai

- A. Ashtekar, A. Corichi, P. Singh, *Robustness of key features of loop quantum cosmology*, Phys. Rev. D 77, 024046 (2008), arXiv:0710.3565: kerapatan punya batas atas mutlak $\rho_{\rm crit}\approx0{,}41\rho_{\rm Pl}$ (abstrak diperiksa 19 Des 2026).
- M. Szegedy, FOCS 2004 (korespondensi spektral; G3).
- Dokumen Project: `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`, `PSI_v1.1_Usulan_Revisi_Postulat.md` §3c, `PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md`, `PSI-SIG_UjiSatuDomain_K4_2026-12-19.md`.

Berkas hitung (lingkungan cloud): `results/R1_RhoMax_hasil.json`, `.cache/r1_gates.json`.
