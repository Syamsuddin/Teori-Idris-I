# Telaah usulan Pak Syams: satu entitas dasar, dan kesetaraan informasi–energi

*19 Desember 2026, 09:36 WITA. Dokumen telaah dan rancangan arah. **Bukan uji:** tidak ada pra-registrasi, tidak ada vonis, tidak ada entri neraca. Satu cek numerik deskriptif dijalankan (§4) dan dilabeli demikian. Belum dijahit ke dokumen master.*

**Dibaca ulang sebelum menelaah (aturan 1):** `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md` (Lema 21–22), `PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md` (Lema 58–60, Akibat 61), `PSI-SIG_UjiCP_D2_2026-12-19.md` (Lema 69), `Rancangan_UjiSatuDomain_K4_2026-12-19.md` dan `PSI-SIG_UjiSatuDomain_K4_2026-12-19.md` (PSI-Angkat, Lema 52–55), `PSI_v1.1_Usulan_Revisi_Postulat.md` §3c–3d, daftar utang (Waktu-b, U-Isi-Vakum, U-Pantulan-Idris), neraca D3, dan catatan Driston garis lama.

> **Keputusan nama (Pak Syams, 19 Des 2026 09:41 WITA):** entitas dasar di telaah ini dinamai **Driston**. Definisi lengkapnya: `Definisi_Driston_K4_2026-12-19.md`. Di bawah ini "orbital" dan "entitas" berarti Driston.

## 1. Usulan yang ditelaah

Dalam kata-kata Pak Syams (19 Des 2026):

1. Ada **satu entitas dasar** penyusun alam semesta.
2. **Energi dan informasi ekuivalen** dan dapat saling dipertukarkan.
3. Pada $t\le0$ entitas itu hanya memuat **informasi**; pada $t>0$ informasi itu menjadi **energi**.
4. Pada $t=t_{\rm Planck}$, $E=E_{\rm Planck}$; sebelum ada waktu, $I$ setara $E_{\rm Planck}$.

## 2. Vonis ringkas

**Layak sebagai arah, dengan empat pembetulan.** Tiga dari empat butir sudah punya padanan tepat di graf kita, dan satu angka baru keluar tanpa parameter: keadaan awal klasik membawa energi sekitar **satu energi Planck per orbital** (bersyarat; §4). Yang tidak dapat dipertahankan adalah bacaan harfiah "informasi berubah menjadi energi".

| butir usulan | padanan di graf | status |
|---|---|---|
| satu entitas dasar | satu orbital kompleks sel (simpul, sisi, muka, atau ubin) = satu moda fermion = satu qubit; 20 per sel | tersedia (V1) |
| sebelum waktu hanya ada informasi | energi adalah fase per detak proses $U_{D2}$ (Lema 21); tanpa proses, energi tidak terdefinisi, yang ada hanya keadaan | **berdiri** (definisi + teorema) |
| $I\leftrightarrow E$ ekuivalen | kurs antara **laju** informasi dan lebar energi, $\Delta E\,t_\perp\ge h/2$ (Lema 73) | berdiri sesudah dibetulkan |
| $E=E_P$ pada $t=t_P$ | keadaan awal klasik: $0{,}99$–$1{,}09\,E_P$ per orbital di atas vakum (Lema 74, bersyarat) | berdiri bersyarat, sebagai orde besaran |
| informasi **menjadi** energi | bertentangan dengan proses uniter: keduanya kekal | **tidak berdiri**; diganti Lema 75 |

## 3. Empat pembetulan (kritik beserta jalan keluarnya)

**K1. Satuan.** Informasi tak berdimensi (bit), energi berdimensi. Keduanya tidak bisa "sama" tanpa sebuah jam. Yang sah dalam fisika adalah dua kurs: Landauer ($kT\ln2$ per bit, perlu suhu) dan batas laju kuantum (energi membatasi **laju** perubahan keadaan, bukan banyaknya informasi). *Jalan keluar:* di teori kita jamnya ada, yaitu detak $\tau$. Kesetaraan dirumuskan sebagai kurs laju (Lema 73).

**K2. Pertukaran lawan keuniteran.** PSI VI′ menetapkan proses uniter. Maka informasi total (entropi von Neumann) kekal untuk semua $t>0$, dan energi (kuasi-energi) juga kekal sejak detak pertama. Tidak ada yang "habis" dan tidak ada yang "lahir". *Jalan keluar:* yang berubah terhadap waktu adalah **letak** informasi: dari terbaca setempat menjadi tersimpan dalam korelasi (Lema 75). Ini bahasa lama Driston: laten dan terungkap.

**K3. "$t\le0$".** Di jalur $K_4$ tidak ada waktu sebelum proses; $t<0$ tidak bermakna. Yang bermakna: $t=0$ sebagai syarat awal (kandidat PSI-Angkat), dan detak pertama $t=\tau$. Di bawah C12, $\tau=0{,}45$–$0{,}50\,t_P$, bukan tepat $t_P$.

**K4. "$E=E_P$" milik siapa.** Bukan energi alam semesta (itu sebanding dengan cacah sel), melainkan energi **per entitas**. Angkanya faktor orde satu yang dihitung teori, bukan tepat 1.

## 4. Tiga lema (rumusan ulang usulan)

Penomoran melanjutkan Lema 72. Ketiganya punya bukti pendek. Cek numeriknya **deskriptif, tidak dipra-registrasi**; karena angkanya sudah terlihat, uji formal atas besaran yang sama nanti berlabel tidak buta.

**Lema 73 (kurs informasi–energi; batas laju waktu diskret).** Misalkan fase eigen yang dihuni keadaan $\psi$ terletak dalam busur selebar $W<\pi$. Maka $\langle\psi|U^n|\psi\rangle\ne0$ selama $nW<\pi$. Jadi cacah detak sampai keadaan terbedakan sempurna memenuhi $n_\perp\ge\pi/W$, atau
$$\Delta E\;t_\perp\;\ge\;\pi\hbar=\frac h2,\qquad \Delta E=\frac{\hbar W}{\tau}.$$

*Bukti.* $\langle\psi|U^n|\psi\rangle=\sum_j|c_j|^2e^{-in\varepsilon_j}$ adalah kombinasi cembung titik-titik lingkaran satuan. Bila $nW<\pi$, semua titik itu terletak dalam satu setengah-bidang terbuka, sehingga jumlahnya tak nol. $\square$ *Status: teorema.* Batas ini tajam (dua komponen sama berat berjarak fase $W$).

*Akibat.* Laju tertinggi adalah satu langkah terbedakan per detak, dan itu menuntut lebar energi $\pi\hbar/\tau=7{,}004\,\hbar c/\ell$ (batas yang sama dengan Lema 58). Sektor materi mencapainya: busur spektrumnya $3{,}549>\pi$ (cek deskriptif). **Inilah bentuk tepat dari "$I$ setara $E$": satu bit per detak setara setengah kuantum aksi.**

**Lema 74 (energi keadaan klasik).** Di bawah V1 cakupan (a) dan Lema 69, setiap keadaan Fock dalam basis orbital Löwdin (keadaan "klasik": tiap orbital pasti terisi atau pasti kosong) punya $\langle H\rangle=0$. Pada pengisian setengah, energinya di atas vakum laut Dirac tepat
$$\Delta E_{\rm klasik}=\tfrac12S_A\,\frac{\hbar}{\tau}\ \text{per sel}=\tfrac12\rho_{\max}V_{\rm sel},$$
tak bergantung pada susunan mana yang dipilih.

*Bukti.* $\langle H\rangle=\sum_xh_{xx}n_x$ untuk keadaan Fock orbital, dan Lema 69 memberi $h_{xx}=0$ ($h_{\rm eff}$ hanya menghubungkan kolom dengan baris). Energi vakum adalah $-\tfrac12S_A\hbar/\tau$ per sel (Akibat 61). $\square$ *Status: teorema bersyarat V1 (medan bebas, kopling lemah).*

Nilai (dari $S_A=19{,}631$, Uji R1):

| besaran | nilai |
|---|---|
| per sel | $9{,}815\,\hbar/\tau=21{,}88\,\hbar c/\ell$ |
| per orbital | $0{,}491\,\hbar/\tau=1{,}094\,\hbar c/\ell$ |
| per orbital, dengan C12 ($\ell/\ell_P=1{,}00$–$1{,}11$) | $1{,}09$–$0{,}99\,E_P$ |
| kerapatan energi awal | $\tfrac12\rho_{\max}=1{,}93$–$1{,}27\,\rho_P$ |

**Catatan anti-numerologi.** Kedekatan dengan $1\,E_P$ tidak diklaim sebagai kesamaan. Ia faktor orde satu yang bersandar pada rentang C12 (V1, V2) dan pada konvensi $E_P=\hbar c/\ell_P$.

**Lema 75 (informasi setempat terhapus, informasi total kekal).** Untuk keadaan awal Néel (kolom terisi, baris kosong) di bawah evolusi bebas $U_{D2}$: (i) rata-rata waktu okupasi setiap orbital adalah $\tfrac12$; (ii) okupasi setiap moda eigen adalah $\tfrac12$. Jadi keadaan rata-rata waktunya adalah keadaan Gauss tercampur maksimal: satu bit per orbital terbaca setempat, 20 bit per sel, setara suhu tak hingga pada pengisian setengah. Entropi total tetap nol.

*Bukti.* $C_0=\tfrac12(1+S')$ dengan $S'$ kiralitas Löwdin. Rata-rata waktu memproyeksikan ke ruang eigen: $\bar C=\sum_EP_EC_0P_E$. Kiralitas memberi $S'P_E=P_{-E}S'$, sehingga $P_ES'P_E=0$ untuk $E\ne0$ (pita materi tidak mencapai fase $\pi$: $\varepsilon_{\max}=1{,}774$). Maka $\bar C=\tfrac12\mathbb 1$ di luar moda nol. $\square$ *Status: teorema untuk rata-rata waktu; konvergensi titik-demi-titik belum dibuktikan (lihat §6, U-a).*

**Cek deskriptif** (`results/cek_deskriptif_InformasiEnergi.json`; kisi $N=6$ dan $10$): diagonal $h_{\rm eff}$ maks $4{,}6\times10^{-15}$; $\langle H\rangle_{\rm Néel}=-1{,}2\times10^{-16}$ per sel; kelebihan energi $9{,}8154$; simpangan okupasi rata-rata waktu dari $\tfrac12$ maks $2{,}9\times10^{-15}$; simpangan okupasi moda maks $1{,}3\times10^{-14}$; $S_A=19{,}6308$ (R1: $19{,}6307$).

## 5. Rumusan ulang usulan dalam bahasa teori

> **Kandidat PSI-E (untuk diputuskan Pak Syams; belum postulat).**
> **E1.** Entitas dasar adalah satu orbital kompleks sel: satu bit. Sebelum proses berjalan ia hanya memuat informasi; energi adalah laju fase informasi itu di bawah proses, $E=\hbar\varepsilon/\tau$.
> **E2.** Kurs informasi–energi adalah setengah kuantum aksi per langkah terbedakan: $\Delta E\,t_\perp\ge h/2$.
> **E3.** Keadaan awal adalah angkatan klasik bibit (PSI-Angkat). Pada detak pertama ia membawa $\tfrac12S_A\hbar/\tau$ per sel, yaitu sekitar satu energi Planck per bit.

E1 dan E2 tidak menambah isi baru: keduanya teorema dari bahan yang ada (Lema 21, 73). Hanya E3 yang berisi klaim, dan ia sudah tercakup oleh kandidat PSI-Angkat ditambah Lema 74. **Jadi usulan Pak Syams tidak membutuhkan postulat baru; ia memberi arti energi pada PSI-Angkat.**

**Sambungan dengan garis lama.** Di Driston lama, jejak $\sum\lambda=N$ mengunci rata-rata satu $E_P$ per simpul lewat postulat-jembatan $H=E_PL_{\rm sym}$ (utang Waktu-b butir iii), dan "penciptaan = pemekaran spektral dari informasi murni". Usulan sekarang adalah gagasan yang sama. Bedanya, di jalur $K_4$ angka per entitas **dihitung** (Lema 74) dan tidak memerlukan postulat-jembatan itu.

## 6. Tiga ketegangan yang harus diuji (titik gugur)

1. **Kurs tidak universal: ia bergantung rezim kopling.** Lema 74 berlaku di kopling lemah. Di kopling kuat vakumnya sendiri Néel, dan angkatan yang sama hanya membawa $x^2\Sigma$ per sel (Lema 55), jauh di bawah $E_P$ per orbital. Maka "satu bit setara satu $E_P$" benar hanya di rezim C12. Ini menyambung langsung ke C14.
2. **Alam semesta lahir "sepanas-panasnya" dan belum bisa mendingin.** Energi di tengah spektrum setara suhu tak hingga kisi (Lema 75). Pendinginan menuntut pemuaian, dan gravitasi jalur $K_4$ belum ada (U-Pantulan-Idris, D18). Tanpa itu gambar ini berhenti di detak-detak pertama.
3. **Sektor foton.** Plafon dan kurs ini hanya untuk materi. Bila foton berupa tautan kuantum spin-½ (A40), tiap tautan juga satu bit dan gambarnya utuh; bila foton boson Kogut–Susskind, energi per entitas tak terbatas (Lema 60) dan kesetaraan satu bit–satu kuantum gagal.

**Uji yang diusulkan (belum dibekukan):**

- **U-a, Uji Relaksasi Angkatan.** Evolusi waktu nyata dari Néel di bawah $U_{D2}$: apakah okupasi setempat benar-benar menuju $\tfrac12$ (bukan hanya rata-ratanya), dan apakah laju tumbuh keterjeratan menghormati kerucut $2\kappa$ dan Lema 73. *Gugur bila* okupasi setempat berosilasi menetap di atas ambang yang dibekukan. Tidak buta untuk rata-rata waktu.
- **U-b, kurs lintas rezim.** Sambungkan Lema 74 (kopling lemah) dengan Lema 55 (kopling kuat) lewat satu kurva $\Delta E(x)$. *Gugur bila* tak ada rezim tempat kurs berorde $E_P$ dan massa spontan hidup bersama (mempertajam C14).
- **U-c** menunggu U-Pantulan-Idris: pendinginan.

## 7. Yang tidak diklaim

- Bukan penurunan angka $E_P$ atau $t_P$: skala $\ell$ tetap bersandar pada V1 dan V2 (C12).
- Bukan mekanisme Big Bang: tidak ada pemuaian, tidak ada perbandingan dengan data.
- "Suhu tak hingga" adalah pernyataan tentang keadaan rata-rata waktu medan bebas, bukan termalisasi yang terbukti.
- Lema 73–75 belum masuk neraca dan register; cek numeriknya deskriptif.

## Rujukan

- N. Margolus, L. B. Levitin, *The maximum speed of dynamical evolution*, Physica D 120, 188 (1998); L. Mandelstam, I. Tamm (1945): batas laju kuantum, dari pengetahuan baku dan catatan program (klarifikasi ML/MT untuk Driston); tidak diperiksa ulang ke sumbernya hari ini.
- Dokumen Project yang disebut di kepala telaah.
