# Uji isi energi rendah di bawah V1: dua medan Dirac tak bermassa, tanpa pengganda

*17 Desember 2026. Pra-registrasi `prereg_IsiIR_V1_K4_2026-12-17.json`, sha256 `d0df003c5985feee459d4d12dbc26fb6f9d6a806b4d39aa0a516034755ad6b9f`, dibekukan 05:29 UTC sebelum hitungan. Induk: `PSI-SIG_UjiEntropiVakum_K4_2026-12-17.md`, `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`. Keputusan Pak Syams: V1 diterima sebagai postulat kerja (13:21 WITA) dengan cakupan (a): materi Dirac–Kähler berstatistik fermion, foton medan boson terpisah (13:25 WITA). ~~Belum dijahit ke dokumen master.~~ Dijahit 17 Des 2026 13:41 WITA (§8).*

## Abstrak

Sesudah V1 diterima, vakum terdefinisi, sehingga pertanyaan "partikel materi apa yang tersisa jauh di bawah energi Planck" dapat dijawab. Jawabannya: **tepat delapan moda tak bermassa di satu titik (Γ), yang membentuk dua medan Dirac tak bermassa, yaitu empat medan Weyl, dua kiri dan dua kanan.** Tidak ada jenis partikel tambahan di tempat lain pada zona Brillouin, dan kiralitas bersihnya nol.

Semua ramalan buta lolos, dan estimator lebih dulu memulihkan dua kasus yang diketahui (kompleks kubik; Hamiltonian Weyl kisi dengan delapan titik dan kiralitas bersih). Menurut aturan yang dibekukan, vonisnya **tegak**.

Akibat yang juga dibekukan sebelum hitungan: sektor tak bermassa ini tidak kiral, tidak bermassa, dan belum punya aturan kopling. Jadi **pembacaan langsungnya sebagai fermion Model Standar gugur**. Bersama B32 (trio di energi Planck), jalur kristal $K_4$ pada tingkat medan bebas belum memuat satu pun calon materi yang dikenal. Yang tersisa adalah calon radiasi gelap dengan $0\le\Delta N_{\rm eff}\le0{,}19$, yang belum dapat diuji karena teori belum punya sejarah termal.

Satu catatan penting: hasil ini **tidak khas $K_4$**. Kompleks kubik memberi isi energi rendah yang sama. Cacah itu ditentukan topologi ruang tiga dimensi, bukan oleh bibit.

## 1. Objek

$H(\mathbf q)=\begin{pmatrix}0&\mathcal D^\dagger\\ \mathcal D&0\end{pmatrix}$ pada 20 orbital per sel: genap (4 simpul, 6 muka) dan ganjil (6 sisi, 4 ubin). $\mathcal D$ adalah Hodge–Dirac berbobot $(2,\tfrac14,2)$ (PSI VI′-M). $S=(-1)^{\rm derajat}$. Vakum V1 mengisi semua keadaan berenergi negatif. $\mathbf q$ dalam satuan koordinat, $\ell=1/\sqrt2$.

## 2. Lema

**Lema 26 (moda nol).** Bila kompleks sel adalah selulasi torus-3, maka $\ker H(\Gamma)$ adalah ruang harmonik berdimensi $b_0+b_1+b_2+b_3=1+3+3+1=8$, dan untuk $\mathbf q\ne\Gamma$ tidak ada moda nol. Jadi Γ satu-satunya titik tak bercelah.

*Bukti.* $\ker(d+\delta)\cong\bigoplus_pH^p$. Di Γ, koefisiennya trivial dan $H^p(T^3;\mathbb C)$ berdimensi $\binom3p$. Untuk karakter tak-trivial, kohomologi terpilin torus lenyap. $\square$ *Status: teorema bersyarat (kompleks = selulasi torus-3); syaratnya diuji buta (P1, P2).*

**Lema 27 (aljabar Clifford dan kiralitas).** Misalkan $P_0$ proyektor ke $\ker H(\Gamma)$ dan $A_j=P_0\,(\partial H/\partial q_j)\,P_0$. Maka:

- (i) $\{A_i,A_j\}=2c^2\delta_{ij}$;
- (ii) $\omega=iA_1A_2A_3/c^3$ memenuhi $\omega^2=I$, komut dengan semua $A_j$, dan $\operatorname{tr}\omega=0$;
- (iii) ruang 8-dimensi itu terurai menjadi dua salinan wakilan Weyl kanan dan dua salinan Weyl kiri. Komutannya berdimensi 8, yaitu simetri rasa muncul $U(2)\times U(2)$.

*Bukti.* (i) Menurut teori gangguan merosot, nilai eigen $H_{\rm eff}(\mathbf q)=\sum_jq_jA_j$ adalah kemiringan IR. Satu kerucut (A31) memberi $\pm c\lvert\mathbf q\rvert$ untuk semua arah, sehingga $H_{\rm eff}^2=c^2\lvert\mathbf q\rvert^2I$; polarisasi memberi (i). (ii) Sifat $\omega^2=I$ dan kekomutan mengikuti dari (i) di dimensi ganjil. $S$ antikomut dengan $H(\mathbf q)$ dan mempertahankan $\ker H(\Gamma)$, jadi $SA_jS=-A_j$ dan $S\omega S=-\omega$; maka $\operatorname{tr}\omega=0$. (iii) Pada tiap ruang eigen $\omega=\pm1$ (masing-masing berdimensi 4), $A_j/c$ adalah wakilan $\mathrm{Cl}(3)$ berkiralitas tetap, yaitu dua salinan wakilan dua-dimensi. $\square$ *Status: teorema bersyarat pada A31; dicek buta (P4, P5).*

**Lema 28 (suku massa).** $H+mS$ berspektrum $\pm\sqrt{\sigma^2+m^2}$. Jadi suku massa Dirac diizinkan secara aljabar, dengan bentuk $m(-1)^{\rm derajat}$. Ia tidak muncul karena operator PSI VI′-M murni $d+\delta$.

*Bukti.* $\{S,H\}=0$ dan $S^2=I$ memberi $(H+mS)^2=H^2+m^2$. $\square$ *Status: teorema; cek numerik $7{,}8\times10^{-15}$.*

**Akibat 29 (pemecahan rasa).** Dari Lema 14c dan 15 ($a_0$ skalar $-\tfrac3{80}$, foton $-\tfrac{13}{80}$, $a_4$ sama): $\sigma_{1,2}/\sigma_{0,3}=1-(q\ell)^2/8+O(q^4)$, isotrop. Delapan moda itu terbelah menjadi pasangan berderajat (1,2) dan pasangan berderajat campuran (0,1,2,3), dan belahannya tertekan $(E/E_P)^2$.

## 3. Gerbang kalibrasi (semua lolos)

| gerbang | yang harus dipulihkan | hasil |
|---|---|---|
| K1 kompleks kubik | 8 moda nol (1,3,3,1); 1 titik nol; Clifford; kiralitas bersih 0; komutan 8 | 8, (1,3,3,1); 1 titik; galat 0; $\operatorname{tr}\omega=0$; 8 |
| K2 Weyl kisi | 8 titik nol; di Γ: 2 moda, $\lvert\operatorname{tr}\omega\rvert=2$, komutan 1 | 8 titik; 2 moda; $\operatorname{tr}\omega=-2$; 1 |
| K3 kompleks $K_4$ | blok silang $H^2$ antar-derajat $<10^{-12}$ | $9{,}2\times10^{-16}$ |

K2 menunjukkan estimator dapat melihat pengganda dan kiralitas bersih bila keduanya ada.

## 4. Hasil

| ramalan | hasil | vonis |
|---|---|---|
| P1 (buta): 8 moda nol di Γ, nulitas per derajat (1,3,3,1), celah berikut $\ge1$ | 8; (1,3,3,1); celah berikut $4{,}000$ | lolos |
| P2 (buta): tepat 1 titik nol di seluruh zona | kisi $32^3$ hanya punya satu minimum lokal; minimisasi berakhir di Γ ($\sigma_{\min}=6{,}5\times10^{-13}$); tak ada minimum lokal lain | lolos |
| P3 (cek A31): $\{A_i,A_j\}=2\delta_{ij}$, $c=1$ | galat $6{,}4\times10^{-15}$; $c^2=1{,}000$ | lolos |
| P4 (buta): $\omega^2=I$; nilai eigen $+1$ dan $-1$ masing-masing empat; $\operatorname{tr}\omega=0$ | galat $1{,}9\times10^{-15}$; 4 dan 4; $\operatorname{tr}\omega=1{,}3\times10^{-15}$; $S\omega S+\omega=1{,}9\times10^{-15}$ | lolos |
| P5 (buta): dimensi komutan 8 | 8 | lolos |
| P6 (turunan lema lama): koefisien pemecahan rasa $-\tfrac18$ pada ⟨100⟩, ⟨110⟩, ⟨111⟩ | $-0{,}1250000$ di ketiga arah (galat $\le4\times10^{-8}$); pasangan merosot sampai $10^{-15}$ | lolos |

**Vonis menurut aturan beku: TEGAK.** Isi energi rendah medan materi di bawah V1 adalah dua medan Dirac tak bermassa (empat Weyl, 2+2), tanpa pengganda.

**Penyimpangan prosedur.** Percobaan pertama sel uji berhenti oleh galat kode pada gerbang K1 (kontrol kubik tak punya pita bercelah di Γ, sehingga pencarian "celah berikut" menerima larik kosong). Galat itu terjadi sebelum ada hasil $K_4$ yang terlihat. Perbaikannya satu baris; ambang dan ramalan tidak berubah.

## 5. Konfrontasi (aturan dibekukan sebelum hitungan)

1. **Fermion Model Standar tidak termuat.** Sektor tak bermassa ini tidak kiral (2 kiri + 2 kanan, dipaksa Lema 27), tak bermassa, dan belum punya aturan kopling ke foton. Fermion Model Standar kiral, bermuatan, dan bermassa. Jadi pembacaan langsung "moda tak bermassa Dirac–Kähler = fermion yang dikenal" **gugur**. Ini sejalan dengan no-go Nielsen–Ninomiya di garis lama (B11, makalah §4.22).
2. **Calon radiasi gelap.** Fermion tak bermassa yang tak berkopling adalah radiasi gelap. Bila keempat medan Weyl pernah setimbang termal dan lepas di atas skala elektrolemah, dengan hanya derajat bebas Model Standar, sumbangannya $\Delta N_{\rm eff}=4\times0{,}047=0{,}19$, sehingga $N_{\rm eff}=3{,}23$. ACT DR6 mengukur $N_{\rm eff}=2{,}86\pm0{,}13$ ($2{,}89\pm0{,}11$ dengan kelimpahan unsur ringan). Ujung atas itu berjarak $2{,}9\sigma$ ($3{,}1\sigma$); Model Standar sendiri berjarak $1{,}4\sigma$ dari nilai tengah ACT.
3. **Ini bukan uji gugur.** Teori belum menurunkan sejarah termal, jadi yang dapat dikatakan hanya $0\le\Delta N_{\rm eff}\le0{,}19$. Data sekarang lebih menyukai ujung bawah: moda ini tidak pernah terisi penuh, atau terencerkan.

## 6. Pembahasan

1. **Hasil ini tidak khas $K_4$.** Kontrol kubik memberi isi yang identik. Cacah 8 adalah jumlah bilangan Betti torus-3, jadi ditentukan oleh "ruang berdimensi tiga", yang di jalur PSI berasal dari $\beta_1(K_4)=3$. Bibit $K_4$ masuk hanya lewat angka 3 itu, lewat pita bercelah (trio di $\sigma=4$; kompleks kubik tak punya), dan lewat koefisien pemecahan rasa $\tfrac18$.
2. **Dua rasa, bukan empat atau enam belas.** Garis lama mencatat 16 moda harmonik pada torus-4 (A17, §4.39) dan 4 rasa di 4D (§4.22). Di jalur $K_4$, waktu adalah satu proses, bukan dimensi kisi keempat, sehingga cacahnya $2^3=8$ komponen. Waktu diskret tidak menambah pengganda: $\kappa\sigma_{\max}=0{,}777<1$, jadi pita dispersif tak pernah mencapai fase 0. A17 tetap benar untuk torus-4 yang dipilihnya, tetapi jalur $K_4$ tidak mereproduksi angka 16.
3. **Kritik utama.** Dengan uji ini, gambar jalur $K_4$ pada tingkat medan bebas menjadi lengkap dan jujur: foton (dua polarisasi, boson menurut keputusan (a)), dua medan Dirac gelap tak bermassa, dan pita berat di energi Planck. Tidak ada elektron, kuark, neutrino kiral, atau gaya selain yang dipasang. Teori ini belum menyentuh materi yang dikenal.
4. **Jalan keluar yang kini terumus tajam.**
   - *Massa:* satu-satunya suku massa yang diizinkan aljabar adalah $m(-1)^{\rm derajat}$ (Lema 28). Mencari sumbernya di PSI adalah bentuk konkret U-Hierarki-Massa.
   - *Kiralitas:* Lema 27 menutup kiralitas bersih untuk setiap operator yang antikomut dengan $S$ dan punya satu kerucut. Kiralitas hanya bisa lahir dengan melanggar salah satunya, atau dari cacat (domain wall, garis lama §4.39b). Ini mempertajam U-Kiralitas-Cermin.
   - *Kopling:* aturan kopling materi–foton belum ada; tanpa itu muatan tak terdefinisi.
5. **Yang positif.** Tak ada pengganda di luar Γ dan tak ada minimum lokal lain: spektrum energi rendahnya bersih. Simetri rasa $U(2)\times U(2)$ dan simetri Lorentz muncul bersama di IR, dan pelanggarannya tertekan $(E/E_P)^2$.

## 7. Batas

- Medan bebas; tak ada interaksi.
- V1 dan cakupan (a) adalah postulat kerja, belum diturunkan.
- Lema 26 bersyarat pada kompleks sel sebagai selulasi torus-3; yang diuji adalah akibatnya (P1, P2), bukan bukti selulasinya.
- Angka $0{,}047$ per medan Weyl dan $N_{\rm eff}^{\rm SM}=3{,}044$ dari pengetahuan baku; hanya angka ACT DR6 yang diperiksa ke sumber.
- P6 bukan buta penuh.

## 8. Jahitan (selesai 17 Des 2026 13:41 WITA; semula usulan)

*Dijahit atas persetujuan Pak Syams: neraca v41 (A33, B33, D16; catatan pada C11), register (lima baris baru; catatan pada A17), Daftar Utang konsolidasi ke-24 (U-Kopling-Materi-Foton, U-Spin-Statistik; penajaman U-Hierarki-Massa, U-Kiralitas-Cermin, U-Ramalan-IR), makalah §4.46, dan papan skor v41. Butir usulan semula:*

- **Neraca:** entri kelas A, "isi energi rendah medan materi = dua medan Dirac tak bermassa, tanpa pengganda" (teorema bersyarat + numerik internal, pra-registrasi `d0df003c`); entri kelas B, "moda tak bermassa Dirac–Kähler sebagai fermion Model Standar lewat pembacaan langsung" (gugur); entri kelas D, "radiasi gelap $0\le\Delta N_{\rm eff}\le0{,}19$" (belum diuji; menunggu sejarah termal).
- **Register:** baris Lema 26–28 dan Akibat 29; catatan pada A17 bahwa jalur $K_4$ memberi 8, bukan 16.
- **Daftar Utang:** U-Kopling-Materi-Foton (baru); penajaman U-Hierarki-Massa (bentuk suku massa) dan U-Kiralitas-Cermin (syarat Lema 27); U-Ramalan-IR diperbarui: calon pertama adalah $\Delta N_{\rm eff}$, bergantung sejarah termal.
- **Makalah:** §4.46.

## Rujukan yang dipakai

- P. Becher, H. Joos, *Z. Phys. C* 15 (1982) 343 (Dirac–Kähler di kisi; lewat makalah §4.22, tidak dibaca ulang).
- H. B. Nielsen, M. Ninomiya, *Nucl. Phys. B* 185 (1981) 20 (lewat §4.22).
- ACT Collaboration (E. Calabrese dkk.), *JCAP* 11 (2025) 063, arXiv:2503.14454: $N_{\rm eff}=2{,}86\pm0{,}13$; dengan helium dan deuterium $2{,}89\pm0{,}11$ (abstrak diperiksa 17 Des 2026).
- Dokumen Project: `PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md` (Lema 16–18), `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md` (Lema 14c, 15), `PSI-SIG_Teorema_3plus1_dari_Postulat_2026-12-17.md`, makalah §4.22 dan §4.39, `PSI_v1.1_Usulan_Revisi_Postulat.md` §3c.

Berkas hitung (lingkungan cloud): `results/IsiIR_hasil.json`, `results/prereg/prereg_IsiIR_V1_K4.json`.
