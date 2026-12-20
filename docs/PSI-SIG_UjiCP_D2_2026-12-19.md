# Uji simetri C dan $\mathcal P$ pada waktu diskret D2: jalan keluar 4 masalah dinding domain tertutup

*19 Desember 2026. Arah sisa dari `Telaah_Passarelli_InformasiKuantum_2026-12-19.md` (cabang R1) dan U-Dinding-Domain jalan 4. Pra-registrasi dua tahap: tahap 1 v1 sha256 `3b729126…960dfb03` (tersalip), tahap 1 v2 sha256 `69dfdda249a389bece904e050d44147c235abffa5e57a328b39a8e174d7796a6`, tahap 2 sha256 `e0ad8e344a0effc98a69f66ba72b0ab080c5be263d4940f2ca8c67481fb61066`, dibekukan sebelum momen proses diskret dihitung.*

**Catatan kesalahan: 0 adendum sesudah tahap 2; 1 klausul cacat rumusan (G1 v1); 1 butir diselesaikan tidak buta (G1 v2). Ditambah satu galat analisis agen dalam teks pra-registrasi (lihat §3, P2), yang tertangkap oleh ramalan bekunya sendiri.**

## Abstrak

Di waktu kontinu, konjugasi muatan $C$ eksak sehingga vakum +Néel dan −Néel setara, dan alam semesta yang luas mewarisi dinding domain berskala Planck (A38, C13). Jalan keluar 4: barangkali waktu diskret proses D2 memecah kesetaraan itu. Uji ini menjawab **tidak**.

- Di sektor materi proses D2, Hamiltonian efektif tetap kiral terhadap gradasi kolom/baris (Lema 69, teorema; lompatan sekelas $3\times10^{-30}$ relatif).
- Paritas umum memetakan $U\to U^{-1}$, sehingga $\Theta=\mathcal PK$ simetri eksak (Lema 68). Momen spektral lokal kelas $v$ sama dengan $t$, dan $e$ sama dengan $f$, sampai $3\times10^{-15}$ (ramalan buta P1 lolos).
- Akibatnya $\mathbb Z_2$ ±Néel eksak juga di waktu diskret. Jalan keluar 4 tertutup.

Ramalan beku kedua, bahwa waktu diskret mematahkan kiralitas, **gugur**. Ramalan itu berasal dari galat analisis agen: realitas $U$ tidak berarti ada lompatan sekelas.

## 0. Sambungan dengan dokumen lama

- A38, B37, Akibat 50 (Uji Dinding Domain): $C$ eksak di waktu kontinu; dilema dinding domain atau pemecah ganjil-$C$.
- C13: empat jalan keluar; jalan 1 diuji di C15 (bersyarat); jalan 4 di sini.
- A32, Lema 19, Lema 22 (Kamus Planck): jalan Szegedy berbobot Hodge pada 84 bendera per sel, $\kappa=0{,}158581$, fase $\pm2\arccos(\kappa\sigma)$.
- Lema 33 (Uji Bocor Kiralitas): paritas umum $\mathcal P$ (bintang Hodge × inversi) memetakan kolom ($v,f$) ke baris ($t,e$).
- Modul: `flags_k4.pkl`, `kiral_lib.bloch_D`, `k4_complex`. Kode baru: `.cache/cp/cp_lib.py`.

## 1. Pengaturan

Jalan Szegedy $U=R_BR_A$ dengan $R_A=2AA^\dagger-1$ (isometri kolom, 10 orbital $v,f$) dan $R_B=2BB^\dagger-1$ (isometri baris, 10 orbital $e,t$). Sektor materi adalah $\mathcal W=\operatorname{span}A+\operatorname{span}B$ (20 per sel; G3 memastikan $\mathcal W$ invarian). Basis ortonormal simetris (Löwdin) $W=[A\;B]\,G^{-1/2}$, $G=[A\;B]^\dagger[A\;B]$. Hamiltonian efektif: $-W^\dagger UW=e^{-ih}$. Vakum ±Néel: semua orbital Löwdin kolom terisi (+), atau semua baris terisi (−).

## 2. Lema

**Lema 68 (paritas umum membalik waktu diskret).** Bila ada unitari lokal $\mathcal P$ dengan $\mathcal P\operatorname{span}A=\operatorname{span}B$ dan $\mathcal P\operatorname{span}B=\operatorname{span}A$, maka $\mathcal PU\mathcal P^\dagger=R_AR_B=U^{-1}$. Karena $U$ real, $\Theta=\mathcal PK$ memenuhi $\Theta U\Theta^{-1}=U^{-1}$, sehingga $\Theta h\Theta^{-1}=h$, dan $\Theta$ memetakan +Néel ke −Néel.

*Bukti.* $\mathcal PR_A\mathcal P^\dagger=R_B$ dan sebaliknya, karena reflektor hanya bergantung pada subruangnya. Lalu $\mathcal PU^*\mathcal P^\dagger=\mathcal PU\mathcal P^\dagger=U^{-1}$; dengan $-U=e^{-ih}$, $-U^{-1}=e^{ih}$ sehingga $\Theta h\Theta^{-1}=h$. $\square$ *Status: teorema bersyarat pada premis; premis diuji lewat tanda khasnya (P1).*

**Lema 69 (kiralitas bertahan di waktu diskret).** Dalam basis Löwdin, $h$ blok-luar-diagonal: $\{S',h\}=0$ dengan $S'=+1$ pada orbital kolom dan $-1$ pada orbital baris.

*Bukti.* Menurut teori dua proyektor (lema Jordan), $\mathcal W$ terurai menjadi bidang dua dimensi yang direntang pasangan vektor singular $a_i=Au_i$, $b_i=Bv_i$ dengan $\langle a_i,b_i\rangle=\kappa\sigma_i$, ditambah bidang dengan $a\perp b$. Di tiap bidang, $R_A$ dan $R_B$ adalah pantulan terhadap garis $a_i$ dan $b_i$, sehingga $R_BR_A$ adalah rotasi. Ortonormalisasi Löwdin dari $\{a_i,b_i\}$ memberi pasangan $\{\tilde a_i,\tilde b_i\}$, dan generator rotasi di basis ortonormal mana pun adalah $\theta J$ dengan $J=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}$: luar-diagonal antara $\tilde a_i$ (kolom) dan $\tilde b_i$ (baris). Karena Löwdin global menghormati penguraian bidang, $h$ hanya menghubungkan kolom dengan baris. $\square$ *Status: teorema; dicek numerik (§3, P2): lompatan sekelas $2{,}8\times10^{-30}$ relatif.*

**Akibat 70.** Hamiltonian materi waktu diskret punya simetri yang sama dengan waktu kontinu: kiralitas $S'$ dan $\Theta=\mathcal PK$. Bersama energi Coulomb yang simetris terhadap $\rho\to-\rho$, ±Néel setara di semua orde. **Jalan keluar 4 C13 tertutup.**

## 3. Gerbang dan hasil

| gerbang | hasil |
|---|---|
| G1 v1: Hodge–Dirac kontinu, kesamaan $v=t$, $e=f$ | **gagal**: klausul cacat. Penyebut $|m_k|$ untuk $k$ ganjil bernilai nol eksak, sehingga derau terbaca $O(1)$. Momen tercetak sebenarnya sama eksak ($48$, $768$, $13824$ dan $51{,}75$, $775{,}64$, $13840{,}29$) |
| G1 v2 (tidak buta): penyebut $\langle|E|^k\rangle$ | $2{,}6\times10^{-15}$, lolos |
| G2: kontrol bobot ubin $\times0{,}75$ | selisih relatif $6{,}97$, lolos (penduga peka) |
| G3: invariansi $\mathcal W$, keuniteran | $8{,}2\times10^{-15}$; $1{,}2\times10^{-14}$, lolos |
| G4: $|\varepsilon|=2\arcsin(\kappa\sigma)$ (Lema 22) | $1{,}8\times10^{-15}$, lolos |

| ramalan (buta) | hasil | vonis |
|---|---|---|
| P1: kesamaan per kelas $\le10^{-10}$ (Lema 68) | maks $3{,}1\times10^{-15}$ ($N=12$), $4{,}5\times10^{-15}$ ($N=16$) | **lolos** |
| P2: waktu diskret mematahkan kiralitas, fraksi lompatan sekelas $\ge10^{-3}$ | $2{,}8\times10^{-30}$ | **gugur** |

Momen per kelas ($N=12$): $m_2$: $v=t=5{,}7092$, $e=f=6{,}0931$; $m_4$: $11{,}4017$ dan $11{,}4819$; $m_6$: $26{,}0564$ dan $26{,}0740$; momen ganjil nol.

**Tentang P2.** Teks pra-registrasi menyatakan bahwa karena $U$ real, $h$ imajiner antisimetris dan karena itu memuat lompatan sekelas. Kalimat pertama benar, kesimpulannya keliru: realitas $U$ tidak menghasilkan lompatan sekelas, dan Lema 69 justru menunjukkan kiralitas eksak. Ramalan beku menangkap galat ini; ambang tidak digeser.

## 4. Makna

**Yang berdiri.** Waktu diskret tidak mengubah kelas simetri materi Idris: masih kiral, masih simetris paritas umum. Ini memperkuat A32 (satu kerucut di waktu diskret) dengan sisi simetri yang setara.

**Akibat bagi masalah dinding domain (C13).** Tiga dari empat jalan keluar kini berstatus:

1. Satu domain sejak awal (PSI-Angkat): hidup, bersyarat termalisasi, hanya di kopling sangat kuat (C15).
2. Pemecah ganjil-$C$ dari PSI: belum ada di bahan apa pun.
3. Inflasi: belum ada di teori.
4. Waktu diskret D2: **tertutup** (uji ini).

**Batas.**

- Vakum Néel didefinisikan dalam basis Löwdin orbital. Kopling medan gauge pada waktu diskret belum dibangun; uji ini pada $A=0$ ditambah energi Coulomb waktu kontinu (model campuran).
- 64 pita datar di luar $\mathcal W$ tidak ikut. Statusnya belum diputuskan (lihat Uji R1).
- Premis Lema 68 diuji lewat tanda khasnya, bukan dengan membangun $\mathcal P$ pada bendera secara eksplisit.

## 5. Jahitan (selesai 19 Des 2026 09:25 WITA, neraca v46; semula usulan)

- Neraca: B39 (waktu diskret D2 memecah ±Néel: gugur, P1), B40 (waktu diskret mematahkan kiralitas $S$: gugur, P2 dan Lema 69); catatan C13 (jalan 4 tertutup).
- Register: Lema 68–69, Akibat 70.
- Daftar Utang: U-Dinding-Domain cabang (4) tertutup; sisa: pra-termal, pemecah ganjil-$C$, inflasi.
- Makalah: §4.57.

## Rujukan yang dipakai

- M. Szegedy, FOCS 2004 (struktur spektral jalan dua-reflektor; dipakai lewat Lema 19 dan 22 dan gerbang G4).
- C. Jordan (1875) / P. R. Halmos, *Two subspaces*, Trans. AMS 144 (1969): penguraian dua subruang menjadi bidang dua dimensi (pengetahuan baku; tidak diperiksa ulang).
- Dokumen Project: `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md`, `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md` (Lema 33), `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`.

Berkas hitung (lingkungan cloud): `results/CP_D2_hasil.json`, `.cache/cp/gates_v2.json`.
