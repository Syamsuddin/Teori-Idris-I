# Uji Dinding Domain: dua vakum Néel dihubungkan simetri eksak, dan dindingnya bertegangan skala kisi

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 5 klausul cacat rumusan (3 di tahap 1, tertangkap gerbang; 2 di tahap 2, ketahuan sesudah hasil, tidak mengubah vonis); 1 butir diselesaikan tidak buta (alat relaksasi H3 v4). Ditambah 1 galat kode (tanda fase jumlah Bloch), tertangkap gerbang H1/H2.

*19 Desember 2026, 05:05 WITA. Atas "Ya mulai" Pak Syams (04:49 WITA) untuk arah R1 di `Telaah_Passarelli_InformasiKuantum_2026-12-19.md`. Beku dua tahap:*

- tahap 1: v1 `ac3b01eb…`, v2 `6338a8ad…`, v3 `6612a1b7…` (ketiganya tersalip); **v4 `d6ce2ff1…` (berlaku)**;
- **tahap 2 `7dd307fc…`**, dibekukan sebelum besaran $K_4$ dihitung.

*Kelima berkas terunggah byte-identik. Belum dijahit ke dokumen master.*

## Abstrak

Uji Kopling Kuat (18 Des) menemukan dua vakum setara, ±Néel. Pertanyaan uji ini: apakah keduanya dihubungkan simetri eksak teori, adakah bahan yang ada yang dapat memecah kesetaraannya, dan berapa harga dinding di antara keduanya.

**Tiga hasil.**

1. **Lema 47–49 (teorema).** Konjugasi muatan $C$ (tukar partikel–lubang bertanda $S$, $A\to-A$) simetri eksak Hamiltonian K-b untuk pengisian apa pun. Ia, dan juga paritas umum $\mathcal P$, memetakan +Néel ke −Néel. Satu-satunya potensial setempat yang dapat memecah kesetaraannya adalah jenis $S$ dan $R'$, dan keduanya ganjil terhadap $C$. Jadi selama $C$ eksak, kesetaraan ±Néel eksak di semua orde.
2. **Dilema (Akibat 50).** Pemecah tegas adalah suku ganjil-$C$, yaitu kelas yang sama dengan massa tegas yang sudah ditutup B35. Idris harus memilih: $\mathbb Z_2$ eksak (lalu dinding domain), atau bahan baru yang sekaligus memberi massa tegas (lalu massa spontan kehilangan peran).
3. **Dinding netral bertegangan skala kisi (numerik internal, lolos ramalan buta).**
   - Tegangan dinding tajam: $0{,}00614$ (I-1), $0{,}00494$ (I-$\ell$), $0{,}02171$ (II) per satuan luas koordinat (satuan energi $g^2=1$).
   - Konvergen terhadap ukuran sampai $10^{-12}$, jadi dindingnya netral, tidak bermuatan.
   - Relaksasi lokal tidak mengubah satu sel pun: dinding tajam sudah minimum lokal.

**Akibat.** Bila alam semesta pernah melewati transisi ini dengan wilayah-wilayah yang tak berhubungan sebab-akibat, Idris meramalkan dinding domain berskala Planck. Itu bertentangan dengan pengamatan, kecuali ada jalan keluar.

## 1. Lema

**Lema 47 (konjugasi muatan eksak).** Misalkan $H=\tfrac{g^2}{2}\sum E^2+\sum_{xy}h_{xy}e^{iA_{xy}}\psi^\dagger_x\psi_y+H_B$ dengan hukum Gauss $\nabla\cdot E+\psi^\dagger\psi-\tfrac12=0$, $h$ riil dan bipartit ($h_{xy}\ne0\Rightarrow S_xS_y=-1$). Maka
$$C:\ \psi_x\mapsto S_x\psi_x^\dagger,\quad A\mapsto-A,\quad E\mapsto-E$$
adalah simetri eksak, untuk pengisian fluks apa pun (Bc, R, V) dan untuk versi kompak maupun tak-kompak.

*Bukti.*
- Suku lompat: $h_{xy}e^{iA_{xy}}\psi^\dagger_x\psi_y\mapsto h_{xy}e^{-iA_{xy}}S_xS_y\psi_x\psi^\dagger_y=h_{xy}e^{-iA_{xy}}\psi^\dagger_y\psi_x$. Itu tepat pasangan hermitnya, karena $h$ riil dan $A_{yx}=-A_{xy}$.
- Hukum Gauss: $\psi^\dagger\psi-\tfrac12\mapsto-(\psi^\dagger\psi-\tfrac12)$ dan $E\mapsto-E$.
- $E^2$ dan $B^2$ genap terhadap $A\to-A$.
- Pengisian hanya mengubah $A_{xy}$ sebagai fungsi linear medan foton, sehingga tandanya ikut terbalik. $\square$

*Status:* teorema. Premisnya (koefisien riil) diperiksa Q1.

**Lema 48.** $C$ memetakan $\rho\mapsto-\rho$, jadi +Néel ↦ −Néel. Paritas umum $\mathcal P$ (Lema 33) menukar simpul↔ubin dan sisi↔muka, sehingga pola tanda $(+,-,+,-)$ pada (v, e, f, t) menjadi $(-,+,-,+)$: juga +Néel ↦ −Néel. $\mathcal PC$ mengawetkan Néel (sesuai Lema 42). *Status:* teorema.

**Lema 49 (klasifikasi pembias).** Potensial setempat yang invarian translasi dan rotasi adalah empat konstanta kelas $V_v,V_e,V_f,V_t$. Selisih energi kedua vakum di bawahnya:
$$E(+)-E(-)=\sum_xV_xS_x=4V_v-6V_e+6V_f-4V_t .$$
- Tak membias: seragam (potensial kimia) dan $Q=(+,-,-,+)$.
- Membias: jenis $S$ (selisih 20) dan jenis $R'$ (selisih $-4$).

Keduanya ganjil terhadap $C$ (setiap suku kerapatan berubah tanda, sampai konstanta) dan terhadap $\mathcal P$. *Status:* teorema (hitung cacah; Q2).

**Akibat 50 (dilema).** Dengan bahan yang ada (K-b pengisian apa pun, V1, bobot PSI VI′-M, waktu kontinu), $C$ eksak, jadi tak ada pembias di orde mana pun, termasuk koreksi kuantum. Pembias tegas haruslah suku ganjil-$C$ jenis $S$ atau $R'$. Itu tepat suku massa tegas yang menurut B35 tidak ada di bahan yang ada. Maka:
- **(a)** $\mathbb Z_2$ eksak, dan dinding domain terbentuk bila ada transisi dengan wilayah tak berhubungan; atau
- **(b)** bahan baru ganjil-$C$ masuk, dan bersamanya massa tegas, sehingga massa spontan (Uji Kopling Kuat) kehilangan peran sebagai sumber.

*Status:* teorema bersyarat pada waktu kontinu. Untuk waktu diskret D2 belum diperiksa (§5).

## 2. Gerbang tahap 1 (v4, semua lolos)

| kode | kontrol | hasil |
|---|---|---|
| H1 | jumlah Bloch = invers-semu Laplacian supersel, kubik I-1, $L=8$ | selisih $1{,}8\times10^{-14}$ |
| H2 | jumlah Bloch = Ewald langsung supersel, kubik II, $L=4$ | $6{,}7\times10^{-16}$ |
| H3 | relaksasi lokal deterministik: (a) dari Néel + 3 tukar acak kembali ke Néel; (b) dari dinding tajam tidak naik | (a) 17 dari 20; (b) $0{,}70034\le0{,}70069$ |
| H4 | koefisien lompat kubik riil | imajiner 0 |

**Riwayat tahap 1.**

- **v1:** H1 dan H2 gagal karena galat tanda fase di fungsi energi Bloch. Matriks supersel dari rumus yang sama cocok $2\times10^{-15}$, jadi galat ada di kode energi. H3 gagal: dengan tukar pasangan saja, pencari terjebak pada sepasang dinding domain (0 dari 32 awal).
- **v2:** langkah balik-sel ditambahkan, tetapi teks konvensi masih memuat tanda fase salah.
- **v3:** teks dibetulkan. H1 dan H2 lolos. H3 gagal lagi: pencarian acak 2 dari 32.
- **v4:** pencarian global diganti relaksasi lokal yang hanya mengklaim batas atas.

Kegagalan H3 berulang itu sendiri informatif: dinding domain di model ini sangat stabil-lokal. Biaya tukar tunggal terkecil dari Néel kubik adalah $0{,}056$.

## 3. Hasil tahap 2 pada $K_4$

| kode | ramalan | hasil | vonis |
|---|---|---|---|
| Q1 | koefisien lompat $K_4$ riil; $E(+)=E(-)$ di tiga varian | imajiner 0; selisih 0 (eksak) di 9 kasus | lolos (uji kode) |
| Q2 | pembias: $S\to20$, $R'\to-4$, $Q\to0$, seragam $\to0$ | 20, −4, 0, 0 (cacah 4, 6, 6, 4) | lolos |
| Q3 | $\sigma_{\rm tajam}$ konvergen ($<5\%$) | perubahan $L=12\to16$: $5\times10^{-13}$ (I-1), $3\times10^{-13}$ (I-$\ell$), $9\times10^{-13}$ (II) | lolos: dinding netral |
| Q4 | $0<\sigma_{\rm rel}\le\sigma_{\rm tajam}$, konvergen | relaksasi tidak mengubah satu sel pun ($L=8,12,16$, tiga varian); $\sigma_{\rm rel}=\sigma_{\rm tajam}$ sampai $2\times10^{-14}$ | lolos (catatan di bawah) |
| Q5 | deskriptif | tabel berikut | — |

**Tegangan dinding** (dinding sejajar bidang $\mathbf e_2,\mathbf e_3$; $A_\perp=2\sqrt2$ satuan koordinat; energi dalam satuan $g^2=1$ yang sama dengan Uji Kopling Kuat):

| varian | $\sigma$ per satuan luas koordinat | $\sigma$ per $\ell^2$ ($\ell=1/\sqrt2$) |
|---|---|---|
| I-1 | $0{,}0061405$ | $0{,}00307$ |
| I-$\ell$ | $0{,}0049395$ | $0{,}00247$ |
| II | $0{,}0217062$ | $0{,}01085$ |

**Catatan Q4.** Klausul "$\le$" tidak memberi toleransi numerik. Di dua baris $\sigma_{\rm rel}$ melampaui $\sigma_{\rm tajam}$ sebesar $6\times10^{-15}$ dan $2{,}3\times10^{-14}$. Konfigurasinya identik (0 sel berubah); selisih itu datang dari dua jalur kode (jumlah Bloch lawan matriks supersel). Ini cacat rumusan, bukan kegagalan; dihitung di catatan kesalahan.

**Catatan Q5.** Teks beku menulis satuan "$g^2/\ell^2$". Yang benar: (satuan energi $g^2$) per $\ell^2$. Konversi satuan energi antara varian I (graf tanpa panjang) dan II (inti Coulomb dengan panjang koordinat) berbeda dengan faktor berorde satu. Dihitung sebagai cacat rumusan kedua.

## 4. Vonis menurut aturan beku

**Q1, Q2 lolos:** $\mathbb Z_2$ eksak terkonfirmasi pada tingkat kode; dilema Akibat 50 berdiri.

**Q3, Q4 lolos:** dinding netral dengan tegangan berhingga berskala kisi. Bila alam semesta melewati titik kritis dengan wilayah tak berhubungan sebab-akibat, Idris meramalkan dinding domain berskala Planck, bertentangan dengan pengamatan kecuali ada jalan keluar.

## 5. Tafsir dan jalan keluar

**Besarnya [hitung tangan, orde besaran].** Dengan $\ell\approx\ell_P$ (C12; kini dipertanyakan oleh R2 di telaah Passarelli), $\sigma\sim10^{-3}$–$10^{-2}\,g^2M_P^3$ dalam satuan $\hbar=c=1$.

Masalah dinding domain sudah dikenal sejak Zel'dovich–Kobzarev–Okun: energi dinding akhirnya menguasai alam semesta karena kerapatan materi dan radiasi turun lebih cepat. Batas pengamatan yang biasa dikutip berorde $\sigma^{1/3}\lesssim$ MeV [baku, angka belum diperiksa]. Dinding Idris berada puluhan orde di atasnya.

**Empat jalan keluar, dengan harganya:**

1. **Satu domain sejak awal.** Bila vakum dipilih sekali sebelum wilayah-wilayah terpisah, dan alam semesta tak pernah lebih panas dari suhu kritis (berorde skala kisi), tidak ada dinding.
   *Argumen dari dalam Idris [penilaian, konjektur]:* satu pilihan global berharga satu bit; banyak domain mandiri berharga satu bit per domain. "Informasi minimal" memilih satu domain.
   *Harga:* syarat awal kosmologi yang harus ditulis sebagai postulat atau diturunkan.
2. **Pemecah tegas ganjil-$C$.** Harga: bahan baru yang sekaligus memberi massa tegas (Akibat 50b).
3. **Inflasi sesudah transisi.** Idris belum punya inflasi.
4. **Waktu diskret D2 memecah $C$.** Belum diperiksa. Lema 4.43.5 menyatakan $U$ riil; apakah $SU^*S=U$ (syarat $C$ pada operator langkah) belum dihitung. Ini pemeriksaan murah berikutnya.

**Disiplin tiga cabang.**

- **Positif:** $\mathbb Z_2$ eksak dan dinding netral adalah struktur yang kokoh. Konjektur yang dinaikkan: dinding tetap minimum lokal pada orde $t^2/g^2$.
- **Negatif:** satu keluarga tertutup. Pembias ±Néel tidak dapat datang dari bahan yang ada (waktu kontinu).
- **Terbuka:** keputusan postulat antara jalan 1 dan 2. Itu wewenang Pak Syams.

## 6. Batas

1. Orde nol kopling kuat; tegangan pada orde $t^2/g^2$ belum dihitung.
2. Satu arah dinding ($\mathbf e_1$). Arah lain mungkin memberi $\sigma$ berbeda; minimum atas arah adalah yang relevan.
3. Relaksasi lokal hanya batas atas. Minimum global dinding tidak dibuktikan.
4. Lema 47 untuk waktu kontinu; D2 belum diperiksa.
5. Masalah dinding domain dan batas MeV dikutip lewat cuplikan makalah yang merujuk Zel'dovich–Kobzarev–Okun, bukan makalah aslinya.
6. Apakah alam semesta Idris pernah melewati transisi ini (kopling berjalan, suhu awal) tidak diketahui. Kibble–Zurek baru berlaku bila transisinya kontinu.

## 7. Usul jahitan (belum dikerjakan)

- **Neraca:**
  - entri A (lolos): $\mathbb Z_2$ ±Néel eksak di bawah $C$ dan $\mathcal P$, dinding netral bertegangan $\sim10^{-2}$ satuan kisi;
  - entri B (gugur): pembias ±Néel dari bahan yang ada;
  - entri C (aktif-berisiko): dinding domain berskala Planck melawan kosmologi, menunggu jalan keluar.
- **Daftar Utang:** utang baru U-Dinding-Domain; U-Massa-Materi-Bermuatan jalan (d) mendapat syarat kosmologi.
- **Makalah:** §4.51.

## Rujukan

1. G. Passarelli, arXiv:2612.28854, §10.11 (Kibble–Zurek), dibaca utuh untuk bagian itu.
2. Ya. B. Zel'dovich, I. Yu. Kobzarev, L. B. Okun (1974/75), lewat cuplikan: arXiv:1102.4611, arXiv:1811.03077, arXiv:gr-qc/0005122.
3. M. C. Diamantini dkk., *Nucl. Phys. B* 406 (1993) 595, [doi:10.1016/0550-3213(93)90003-8](https://doi.org/10.1016/0550-3213%2893%2990003-8). Hukum Gauss dengan latar $N_L/2$ dipilih agar ganjil terhadap konjugasi muatan.
4. Dokumen Project: `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md` (Lema 41–46), `PSI-SIG_UjiBocorKiralitas_K4_2026-12-17.md` (Lema 33), `PSI-SIG_UjiMassa_K4_2026-12-17.md` (B35, Akibat 40).

**Berkas hasil:** `results/DindingDomain_gerbang_v4.json`, `results/DindingDomain_K4_hasil.json`; kode `.cache/wall_lib.py`.
