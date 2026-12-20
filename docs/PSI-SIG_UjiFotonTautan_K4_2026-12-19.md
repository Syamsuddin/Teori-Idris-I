# Uji foton tautan kuantum pada kristal $K_4$: fase Coulomb dengan ruang keadaan berhingga per sisi

*19 Desember 2026. Permintaan Pak Syams sesudah Uji R1 (Lema 60: foton boson membobol batas kerapatan). Pra-registrasi dua tahap: tahap 1 v1 sha256 `ded250b6…5078593` (tersalip), tahap 1 v2 sha256 `c9caa6a24335c4de900f36f8a77e8478cc11c72097c85d3741129675d426f987`, tahap 2 sha256 `e099213ea792376da8e733aab4e3c12791ffe1840374b0d5f505e0afd7080094`, dibekukan sebelum nilai jaring srs untuk $L>2$ dihitung.*

**Catatan kesalahan: 0 adendum sesudah tahap 2; 1 klausul cacat rumusan (G0 v1); 1 butir diselesaikan tidak buta (G0 v2).**

## Abstrak

Uji R1 menunjukkan bahwa plafon kerapatan energi Idris berlaku untuk fermion tetapi dibobol foton, karena medan listrik pada setiap sisi boleh bernilai bulat tanpa batas (model Kogut–Susskind). Uji ini mengganti medan itu dengan **tautan kuantum spin-1/2**: setiap sisi graf hanya punya dua keadaan medan listrik, $\pm\tfrac12$. Hasilnya:

1. Kristal $K_4$ (jaring srs) bipartit (Lema 63). Dengan muatan latar $\pm\tfrac12$ berselang, ruang keadaan yang sah menurut hukum Gauss tepat sama dengan **penutupan dimer rapat** pada jaring srs (Lema 64). Model tautan kuantum spin-1/2 pada Idris adalah model dimer kuantum dengan flip dekagon.
2. Ruang keadaan per sisi berhingga, sehingga energi sektor foton per volume terbatas (Lema 65). Bersama Lema 59, **plafon R1 berlaku untuk semua sektor** dalam versi ini.
3. Ruang Gauss-sah berada di **fase Coulomb 3D**: fluks topologis $\langle\Phi^2\rangle\propto L^{p}$ dengan $p=1{,}022$ (ramalan buta $[0{,}8;1{,}2]$), isotrop sampai $1{,}7\%$ (ramalan buta $\le10\%$). Gerbang: kubik $p=1{,}001$ (Coulomb diketahui), honeycomb $p=-0{,}034$ (2D diketahui).
4. Fase Coulomb klasik adalah prasyarat foton emergen. Keberadaan foton kuantum tak bermassa bersandar pada teorema dan hasil pustaka model dimer kuantum 3D, bukan pada uji ini (Proposisi 66, bersyarat).

## 0. Sambungan dengan dokumen lama

- Lema 60 (Uji R1): sektor boson Kogut–Susskind tak terbatas.
- A30: foton = moda siklus dekagon pada 1-kokantai (sisi) kompleks sel; PSI V: muka = dekagon nol-arus.
- A37 (Uji Kopling Kuat): energi listrik $\tfrac12g^2E^2$ dengan $E$ bulat; vakum Néel.
- Modul: `kompleks_k4.pkl` (daftar sisi), `geom_k4.pkl` (koordinat simpul). Kode baru: `.cache/ql/worm.c` (sampler worm dimer), `.cache/ql/build.py` (jaring srs, kubik, honeycomb).

## 1. Lema

**Lema 63 (kristal $K_4$ bipartit).** Jaring srs, penutup abelian maksimal dari $K_4$, bipartit.

*Bukti.* Siklus di penutup abelian maksimal diproyeksikan ke jalan tertutup di $K_4$ yang homologinya nol di $H_1(K_4,\mathbb Z)$. Homologi nol berarti tiap sisi dilalui maju dan mundur sama banyak, sehingga tiap sisi dipakai bilangan genap kali, dan panjang jalan genap. Graf tanpa siklus ganjil bipartit. $\square$ *Status: teorema; dicek pada $L=2,4,8$ (G3).*

**Lema 64 (hukum Gauss spin-1/2 = dimer rapat).** Tautan spin-1/2 ($E_l=\pm\tfrac12$, diorientasikan dari subkisi A ke B) pada graf berderajat 3 tidak dapat memenuhi $\sum E=0$ di sebuah simpul. Dengan muatan latar $+\tfrac12$ di A dan $-\tfrac12$ di B, keadaan sah tepat yang memiliki satu sisi $E=-\tfrac12$ per simpul; himpunan sisi itu adalah penutupan dimer rapat. Operator flip pada muka dekagon dengan sisi berselang dimer–bukan-dimer adalah flip plaket model dimer kuantum.

*Bukti.* Tiga suku $\pm\tfrac12$ berjumlah ganjil kali $\tfrac12$, tidak pernah nol. Di A: $\sum E=\tfrac12$ memaksa dua $+$ dan satu $-$. Di B, divergensi $-\sum E=-\tfrac12$ memberi syarat yang sama. Tepat satu sisi negatif per simpul berarti sisi negatif memasangkan setiap simpul tepat sekali. Plaket $U_\square=\prod S^\pm$ di sekeliling dekagon tak nol hanya bila sisi-sisinya berselang, dan ia menukar kedua himpunan sisi berselang itu. $\square$ *Status: teorema.*

**Lema 65 (plafon sektor foton tautan kuantum).** Untuk Hamiltonian $H=\sum_\square[-J(U_\square+U_\square^\dagger)+\lambda(U_\square+U_\square^\dagger)^2]$ pada tautan spin-1/2 (suku $\tfrac12g^2E^2=\tfrac18g^2$ konstan), energi per volume terbatas: $|\langle H\rangle|/V\le6(|J|+|\lambda|)/V_{\rm sel}$.

*Bukti.* $\|U_\square+U_\square^\dagger\|\le1$ dan ada 6 dekagon per sel. $\square$ *Status: teorema.* Bersama Lema 59, plafon kerapatan berlaku untuk materi dan foton.

## 2. Gerbang (tahap 1)

| gerbang | syarat | hasil |
|---|---|---|
| G0 v1 (tersalip) | MC tiap worm sesuai seragam terhadap enumerasi | kubik $L=2$ $p=0{,}055$; srs $L=2$ $p=1{,}5\times10^{-90}$: **gagal**. Sebab: sampel berturutan berkorelasi, sehingga uji khi-kuadrat tidak sah (klausul cacat) |
| G0 v2 (tidak buta) | penjarangan 20 worm, benih baru | kubik 144 penutupan $p=0{,}012$; srs 417 penutupan $p=0{,}20$; 0 konfigurasi asing: lolos |
| G1 kubik (Coulomb diketahui) | $p\in[0{,}8;1{,}2]$ | $p=1{,}001$ ($L=4$–12): lolos |
| G2 honeycomb (2D diketahui) | $p\in[-0{,}25;0{,}25]$ | $p=-0{,}034$ ($L=8$–48): lolos |
| G3 srs | bipartit, derajat 3, $4L^3$ simpul | lolos |

## 3. Ramalan (tahap 2) dan hasil

| $L$ (sel) | $\langle\Phi^2\rangle$ (rata-rata 3 komponen) | galat blok |
|---|---|---|
| 4 | 2,676 | 0,050 |
| 6 | 4,095 | 0,066 |
| 8 | 5,473 | 0,059 |
| 10 | 7,010 | 0,117 |
| 12 | 8,119 | 0,120 |

| ramalan (buta) | hasil | vonis |
|---|---|---|
| P1: $p\in[0{,}8;1{,}2]$ (fase Coulomb 3D) | $p=1{,}022$ | lolos |
| P2: anisotropi komponen di $L=12$ $\le10\%$ | $1{,}7\%$ | lolos |

Deskriptif: kemiringan $\langle\Phi^2\rangle$ terhadap $L$ adalah $0{,}690$, jadi kekakuan Coulomb $K\approx1{,}45$ dalam satuan sel srs (tidak sebanding langsung dengan kubik karena satuan panjang berbeda).

## 4. Proposisi bersyarat

**Proposisi 66 (foton emergen tautan kuantum; bersyarat pada pustaka).** Pada titik Rokhsar–Kivelson ($\lambda=J$), keadaan dasar model dimer kuantum di tiap sektor fluks adalah superposisi seragam semua penutupan dimer, sehingga korelasinya sama dengan korelasi klasik di atas, yaitu fase Coulomb. Untuk model dimer kuantum 3D pada kisi bipartit, pustaka menunjukkan bahwa di sekitar titik itu ($\lambda$ sedikit di bawah $J$) terdapat fase cair $U(1)$ dengan foton emergen tak bermassa, muatan bercelah, dan monopol bercelah (Hermele, Fisher, Balents, PRB 69, 064404 (2004); Huse, Krauth, Moessner, Sondhi, PRL 91, 167004 (2003)).

*Status:* bersyarat. Uji ini membuktikan prasyarat klasiknya untuk jaring srs. Yang **belum** ditunjukkan: (i) keberadaan fase cair $U(1)$ kuantum untuk srs dengan flip dekagon; (ii) bahwa flip dekagon cukup ergodik di tiap sektor fluks.

## 5. Makna

**Yang berdiri.** Foton Idris tidak harus dibayar dengan kerapatan energi tak terbatas. Dengan dua keadaan per sisi, hukum Gauss mengubah kristal $K_4$ menjadi model dimer, dan model itu berada di fase Coulomb, kerabat langsung es-spin kuantum yang fotonnya sudah teramati di Ce₂Zr₂O₇. Plafon R1 lalu berlaku untuk semua sektor tanpa memaksa "semua dasar adalah fermion".

**Kritik dan batas:**

1. **Klasik, bukan kuantum.** Uji ini mengukur fase Coulomb klasik (setara titik RK). Foton kuantum linear muncul hanya di luar titik RK, dan di sana keberadaannya untuk srs belum dibuktikan.
2. **Di titik RK foton berdispersi $\omega\propto k^2$**, bukan $\omega\propto k$. Satu kerucut cahaya bersama materi (A31, A32) belum ditunjukkan untuk foton tautan kuantum.
3. **Muatan latar $\pm\tfrac12$ berselang wajib** (Lema 64). Kecocokannya dengan vakum materi belum diperiksa: pada vakum Néel (A37) simpul terisi semua, bukan berselang. Ini titik gugur terdekat bagi gambaran gabungan.
4. **Hasil Uji Kopling Kuat berubah bentuk.** Dengan spin-1/2, energi listrik $\tfrac12g^2E^2$ konstan, sehingga mekanisme vakum Néel A37 (energi elektrostatik) tidak terbawa apa adanya. A37 tetap benar untuk model Kogut–Susskind; untuk model tautan kuantum ia harus dihitung ulang.
5. Flip dekagon melibatkan 10 sisi, jadi skala energinya kecil dan foton lambat. Laju foton relatif terhadap materi menjadi besaran yang harus diturunkan.
6. Tidak khas $K_4$: kisi kubik juga memberi fase Coulomb. Yang khas Idris adalah bahwa kristal $K_4$ bipartit berderajat 3, sehingga spin-1/2 tepat memberi model dimer.

**Disiplin tiga cabang.** Positif: Konjektur 67 (di bawah). Negatif yang tertutup: "tautan berhingga per sisi pasti merusak fase Coulomb" (gugur untuk srs). Ambigu: kecocokan muatan latar dengan vakum materi, diuji terpisah.

**Konjektur 67.** Model dimer kuantum flip dekagon pada jaring srs punya fase cair $U(1)$ di $\lambda_c<\lambda<J$, dengan foton linear yang lajunya menuju nol di titik RK. Titik gugur: diagonalisasi eksak atau QMC menunjukkan kristal dimer (celah foton) untuk semua $\lambda<J$.

## 6. Jahitan (selesai 19 Des 2026 09:10 WITA, neraca v45; semula usulan)

- Neraca: A40 (fase Coulomb srs, P1, P2 lolos), D19 (Konjektur 67).
- Register: Lema 63–65, Proposisi 66.
- Daftar Utang: U-Foton-Tautan-Kuantum (Konjektur 67; kecocokan muatan latar dengan vakum materi; ulang A37 di model tautan); catatan pada U-Spin-Statistik bahwa Lema 60 dapat dihindari tanpa membuat foton majemuk.
- Makalah: §4.56.

## Rujukan yang dipakai

- M. Hermele, M. P. A. Fisher, L. Balents, *Pyrochlore photons: the U(1) spin liquid in a S=1/2 three-dimensional frustrated magnet*, Phys. Rev. B 69, 064404 (2004), arXiv:cond-mat/0305401 (abstrak dan pendahuluan diperiksa 19 Des 2026: fase cair $U(1)$, foton buatan, dan bahwa fase ini hanya ada di $d\ge3$).
- D. A. Huse, W. Krauth, R. Moessner, S. L. Sondhi, *Coulomb and liquid dimer models in three dimensions*, Phys. Rev. Lett. 91, 167004 (2003) (rujukan gerbang G1; dikutip, isi tidak dibaca ulang).
- B. Gao et al., *Neutron scattering and thermodynamic evidence for emergent photons and fractionalization in a pyrochlore spin ice*, Nature Physics (2025), doi:10.1038/s41567-025-02922-9 (ringkasan diperiksa 19 Des 2026).
- Dokumen Project: `PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md`, `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md`.

Berkas hitung (lingkungan cloud): `results/FotonTautan_K4_hasil.json`, `.cache/ql/gates.json`, `.cache/ql/G0.json`.
