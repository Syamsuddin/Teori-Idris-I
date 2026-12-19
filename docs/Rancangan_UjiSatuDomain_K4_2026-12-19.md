# Rancangan Uji Satu Domain: dapatkah "informasi minimal" mencegah dinding domain?

*19 Desember 2026, 05:25 WITA. Atas "Ya kerjakan" Pak Syams (05:13 WITA) untuk jalan keluar 1 di `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md` §5. Dokumen rancangan; **belum ada yang dibekukan atau dihitung**.*

**Dibaca ulang sebelum merancang (aturan 1):**
- `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md`: Lema 47–49, Akibat 50, σ, empat jalan keluar.
- `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md`: Néel minimum global unik lewat pencarian lengkap 184.756 konfigurasi; celah loncat P6.
- `PSI-SIG_UjiEtaKoplingKuat_K4_2026-12-19.md`: L51, wilayah sah $P\le0{,}1$, $x_v$.
- Makalah v82 §3.4 (Teorema Benih Tunggal), §4.42; `PSI_v1.1_Usulan_Revisi_Postulat.md` (PSI V, VI′, VI′-M).

## 0. Inti persoalan

Argumen di §5 naskah dinding domain berbunyi: "satu pilihan global = 1 bit, banyak domain = banyak bit, maka informasi minimal memilih satu domain". Argumen itu baru **slogan**, belum uji, karena dua alasan.

1. **Kristal $K_4$ dalam rumusan sekarang tidak tumbuh.** Ia penutup abelian maksimal yang ada seutuhnya; waktu adalah langkah proses uniter di atasnya (PSI VI′). Teorema Benih Tunggal (§3.4) milik mesin `spectral_grow` lama, yang hanya lulus 1 dari 4 syarat keterterimaan. Jadi "tumbuh dari satu bibit" bukan bahan yang tersedia.
2. **Memilih satu domain di awal belum cukup.** Keadaan awal itu masih bisa memanas dan pecah menjadi banyak domain sesudahnya.

Rancangan ini memisahkan tiga bacaan, memilih satu yang bisa diuji dengan bahan yang ada, dan menulis titik gugurnya.

## 1. Tiga bacaan "satu domain dari informasi minimal"

| bacaan | isi | bahan yang dibutuhkan | status |
|---|---|---|---|
| **M1 Angkat** | keadaan awal = angkatan (lift) satu keadaan sel bibit ke seluruh kristal: setiap sel memegang keadaan yang sama | postulat kandidat baru **PSI-Angkat** (lihat §2) | **dapat diuji sekarang** |
| M2 Tumbuh | kristal tumbuh sel demi sel dari satu bibit; tiap sel baru menyesuaikan diri dengan tetangganya | aturan tumbuh yang lolos keterterimaan; belum ada | ditunda |
| M3 Pendinginan pelan | satu domain bila panjang korelasi saat membeku (Kibble–Zurek) melampaui ukuran alam semesta | riwayat kopling berjalan dan ukuran alam semesta; belum ada | ditunda |

**Rekomendasi: M1.** Ia paling dekat dengan makna "informasi minimal" (seluruh isi awal alam semesta = isi satu sel bibit), tidak membutuhkan aturan tumbuh, dan memberi satu kriteria angka yang bisa gugur.

## 2. Kandidat postulat PSI-Angkat (keputusan Pak Syams)

> **PSI-Angkat (kandidat).** Keadaan awal alam semesta adalah angkatan hasil-kali satu keadaan sel bibit: $\lvert\Psi_0\rangle=\bigotimes_{\text{sel }m}\lvert\phi\rangle_m$, dengan $\lvert\phi\rangle$ sama untuk setiap sel. Informasi keadaan awal = informasi satu sel.

Status yang diusulkan: **kandidat, belum diterapkan**, sama seperti PSI VI′ dulu. Diterapkan hanya bila uji di §4 lolos.

## 3. Lema

**Lema 52 (angkatan bertahan).** Bila $H$ (atau operator langkah D2) kovarian terhadap translasi dek $\mathbb Z^3$ dan $\lvert\Psi_0\rangle$ invarian dek, maka $\lvert\Psi(t)\rangle$ invarian dek untuk semua $t$.

*Bukti.* $T_a H T_a^{-1}=H$ ⇒ $T_a e^{-iHt}=e^{-iHt}T_a$ ⇒ $T_a\lvert\Psi(t)\rangle=e^{-iHt}T_a\lvert\Psi_0\rangle=\lvert\Psi(t)\rangle$. Untuk D2, ganti $e^{-iHt}$ dengan $U^n$. $\square$ *Status:* teorema.

**Lema 53 (angkatan klasik memberi ±Néel).** Di orde nol kopling kuat, konfigurasi terangkat (semua sel sama) dengan energi minimum adalah tepat +Néel dan −Néel.

*Bukti.* Konfigurasi terangkat sama dengan konfigurasi periodik satu sel. Pencarian lengkap atas $\binom{20}{10}=184.756$ konfigurasi satu sel (Uji Kopling Kuat, tiga varian) memberi Néel sebagai minimum unik, sampai simetri $C$ (Lema 48). $\square$ *Status:* teorema numerik; dipakai ulang tanpa hitung baru.

**Lema 54 (celah: invarian dek ≠ tanpa dinding).** Ada keadaan invarian dek dengan kerapatan dinding positif.

*Bukti dengan contoh.* Ambil $\lvert W\rangle$ = sepasang dinding tajam berjarak $d$. Maka $\lvert\bar W\rangle\propto\sum_a T_a\lvert W\rangle$ invarian dek, tetapi setiap suku memuat dinding, sehingga kerapatan dinding (operator lokal, rata-rata translasi) sama dengan milik $\lvert W\rangle$. $\square$ *Status:* teorema.

**Akibat.** Lema 52 saja tidak melarang dinding. Yang melarang adalah sifat **hasil-kali** pada PSI-Angkat. Tetapi hasil-kali tidak diawetkan dinamika: begitu lompatan bekerja, keadaan menjerat diri. Pertanyaan yang tersisa murni dinamis:

> Bila alam semesta mulai di angkatan +Néel, apakah ia tetap satu domain, atau memanas dan pecah menjadi banyak domain?

**Lema 55 (kelebihan energi angkatan).** Pada kopling kuat, energi keadaan Néel hasil-kali di atas vakum sejatinya, per sel, adalah
$$\Delta E(x)=x^2\sum_{b\in\text{sel}}\frac{w_b^2}{\Delta_b}+O(x^4),\qquad x=t/g^2,$$
dengan $\Delta_b$ celah loncat lokal (P6).

*Bukti.* $\langle N\rvert V\lvert N\rangle=0$ karena setiap lompatan mengubah konfigurasi. Jadi $\langle N\rvert H\lvert N\rangle=E_N$, sedangkan vakum sejati turun sebesar $\sum_b t_b^2/(g^2\Delta_b)$ pada orde kedua. $\square$ *Status:* teorema orde utama; dikalibrasi di gerbang S2.

**Kriteria (konjektur yang diuji).** Bila kelebihan energi itu termalisasi, suhu efektifnya $T_{\rm eff}(x)$ didefinisikan oleh $E_{\rm kl}(T_{\rm eff})-E_{\rm kl}(0)=\Delta E(x)$ pada model klasik orde nol. Satu domain bertahan bila
$$T_{\rm eff}(x) < T_c,$$
dengan $T_c$ suhu kritis tata ±Néel model klasik itu. Titik tembus $x_{\rm win}$ didefinisikan oleh $T_{\rm eff}(x_{\rm win})=T_c$.

**Taksiran tangan [belum dihitung, orde besaran].** Dari angka P6:
- I-1: $\sum w^2/\Delta\approx 12\cdot12+60\cdot0{,}129+12\cdot12\approx296$ per sel, jadi $\Delta E(x_v{=}0{,}0304)\approx0{,}27$ per sel.
- I-$\ell$: $\approx820$ per sel, jadi $\Delta E(x_v{=}0{,}0108)\approx0{,}10$ per sel.

Bandingkan dengan energi Coulomb Néel $41/120\approx0{,}34$ per sel (I-1). Kelebihan energinya **tidak kecil**. Itu sebabnya uji ini berisiko sungguhan.

## 4. Rencana uji (dua tahap, sesuai Daftar Periksa)

### Tahap 1: gerbang kalibrasi (pada kontrol saja)

| kode | kontrol | nilai diketahui | titik gugur |
|---|---|---|---|
| S1 | Monte Carlo Metropolis + persilangan kumulan Binder, Ising kubik tetangga terdekat, $L=8,12,16$ | $T_c/J=4{,}5115$ | selisih $>1\%$ |
| S2 | rantai Schwinger $N=12$ (kode J1): $\langle N\rvert H\lvert N\rangle-E_0$ terhadap rumus Lema 55 | simpangan relatif hilang sebagai $x^2$ | $d(0{,}005)\ge0{,}01$ atau nisbah $d(0{,}01)/d(0{,}005)\notin[3,5]$ |
| S3 | Monte Carlo model Coulomb $K_4$ orde nol pada $T\to0$, supersel $L=2$ | $E/\text{sel}=41/120$ (I-1) | selisih $>10^{-6}$ |
| S4 | parameter tata $m=\frac1{10}\sum_x\rho_xS_x$ (rata-rata sel) | $+1$ di +Néel, $-1$ di −Néel | selisih $>10^{-12}$ |
| S5 | gerakan MC (tukar dalam sel, tukar antar-sel, balik sel) memenuhi keseimbangan rinci | uji frekuensi pada sistem 2 sel yang dihitung lengkap | $\chi^2$ $p<0{,}01$ |

### Tahap 2: ramalan (dibekukan sesudah tahap 1 lolos, sebelum $K_4$ dihitung)

- **T1 (deskriptif-berisiko):** ada transisi tata ±Néel berhingga. $T_c$ dari persilangan Binder $L=2,3,4$ (I-1, I-$\ell$). *Gugur:* kumulan tidak bersilang. Artinya tata Néel tidak bertahan pada suhu berhingga di model ini, sehingga M1 runtuh langsung.
- **T2 (ramalan buta, terarah):** $x_{\rm win}<x_v$ pada kedua varian, yaitu wilayah satu domain **lebih sempit** dari wilayah sah kopling kuat. *Dasar:* taksiran tangan §3 memberi $\Delta E(x_v)$ berorde energi Néel per sel. *Gugur:* $x_{\rm win}\ge x_v$, sehingga seluruh wilayah sah kopling kuat aman satu domain (kabar baik bagi M1).
- **T3 (deskriptif):** $x_{\rm win}$, $T_c$, $T_{\rm eff}(x_v)$; dan perbandingan dengan R2: berapa $\eta$ dan $\ell/\ell_P$ di $x_{\rm win}$.

### Aturan vonis

- **T1 gugur:** M1 gugur. Satu bit tidak cukup, karena keteraturan tidak bertahan pada suhu berapa pun. Entri B.
- **T1 lolos, T2 lolos ($x_{\rm win}<x_v$):** M1 hidup di kopling sangat kuat saja. Di situ $\eta$ makin kecil (R2), sehingga ketegangan dengan $\ell\approx\ell_P$ makin tajam. Entri C aktif-berisiko.
- **T1 lolos, T2 gugur:** M1 konsisten di seluruh wilayah kopling kuat. PSI-Angkat dinaikkan menjadi kandidat yang layak diputuskan. Entri A.

## 5. Biaya

- Tahap 1: sekitar 10–15 menit hitung.
- Tahap 2: MC pada supersel $L=2,3,4$ (40 sampai 1.280 orbital, Coulomb penuh), sekitar 20 suhu, dua varian. Taksiran 30–60 menit hitung di mesin cloud.
- Varian II (Ewald) tidak dicakup; bisa ditambah nanti.

## 6. Batas (ditulis sebelum hasil)

1. **Termalisasi diandaikan.** Bila kelebihan energi tidak termalisasi ke derajat kebebasan klasik (keadaan pra-termal), M1 bisa bertahan walau $T_{\rm eff}>T_c$. Jadi lolos T2 adalah syarat **cukup**, bukan perlu.
2. Model klasik orde nol; koreksi kuantum pada $T_c$ berorde $x^2$.
3. Supersel kecil ($L\le4$) untuk Coulomb jarak jauh; penskalaan ukuran terbatas.
4. PSI-Angkat adalah syarat awal, bukan dinamika; ia tidak menjelaskan **mengapa** keadaan awal hasil-kali. Itu tetap postulat.
5. Pilihan +Néel lawan −Néel tetap satu bit tanpa alasan. Itu jejak simetri $C$ yang tidak dapat dihapus (Akibat 50a).

## 7. Yang perlu diputuskan Pak Syams sebelum pembekuan

1. Bacaan M1 (angkatan hasil-kali) sebagai makna "satu domain dari informasi minimal", dengan PSI-Angkat berstatus **kandidat, belum diterapkan**.
2. Varian yang dicakup: I-1 dan I-$\ell$ saja (II ditunda).
