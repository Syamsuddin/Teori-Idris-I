# Rancangan uji R3 + R2: spektrum fluktuasi primordial dari proses D2

*19 Desember 2026. Rancangan, belum dibekukan. Dasar: `Telaah_ReverseEngineering_EraPlanck_2026-12-19.md` §1 (R3, R2), `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md` (Lema 21–22), `PSI-SIG_UjiR1_RhoMax_D2_2026-12-19.md` (Lema 58–61). Mengikuti `Daftar_Periksa_PraRegistrasi_2026-12-17.md`.*

## 0. Pelajaran wajib sebelum mulai

Klaim lama $n_s=5-d_s$ dengan $\mathbb D=0{,}035$ gugur pada $7{,}9\sigma$ (A8). Polanya: rumus dicocokkan lebih dulu, mekanisme dicari kemudian. Rancangan ini membalik urutan: mekanisme dan sasaran dibekukan dulu, dan setiap angka $n_s$ atau $r$ baru dihitung sesudah tahap 2 beku.

## 1. Temuan analitik saat merancang (belum diuji, sudah mengubah rancangan)

Jalur rujukan R3 (Amelino-Camelia, Arzano, Gubitosi, Magueijo, arXiv:1305.3153) memakai relasi dispersi yang **tumbuh** di UV, $\omega\propto k^3$, sehingga dimensi spektral turun ke 2 dan spektrum fluktuasi vakum $\Delta^2(k)\propto k^3/\omega_k$ menjadi datar.

Proses D2 berperilaku sebaliknya. Lema 22 dan Lema 58: energi **jenuh** di $\pi\hbar/\tau$, dan momentum hidup di zona Brillouin yang kompak. Akibatnya, menurut hitungan agen yang belum dibekukan:

- dimensi spektral UV dari dispersi D2 menuju **0**, bukan 2 (spektrum terbatas dan ruang momentum kompak);
- spektrum fluktuasi vakum di UV menjadi $\Delta^2\propto k^3/\omega_k\to k^3$, sangat biru ($n_s-1\to3$), bukan hampir datar.

**Konsekuensi:** mekanisme Amelino-Camelia, dipakai langsung pada dispersi D2, diperkirakan **gugur**. Ini hasil negatif yang murah dan berharga, karena menutup satu keluarga mekanisme sebelum ada angka yang dicocokkan.

## 2. Tiga tahap uji yang diusulkan

### Tahap A — tutup keluarga "dimensi UV dari dispersi" (murah, bisa sekarang)

- **Lema A1 (akan dibuktikan):** untuk setiap pita D2, dimensi spektral $d_s(s)=-2\,d\ln P/d\ln s$ dengan $P(s)=\langle e^{-s\varepsilon^2}\rangle_{\rm BZ}$ menuju 0 untuk $s\to0$.
- **Lema A2:** spektrum vakum $\Delta^2(k)\propto k^3/\omega(k)$ dari dispersi D2 berkemiringan $n_s-1=2+O(k^2)$ di IR dan menuju 3 di UV; tidak ada jendela hampir datar.
- **Gerbang:** dispersi Amelino-Camelia $\omega^2=k^2(1+k^4)$ memberi $d_s\to2$ dan $\Delta^2$ datar (nilai yang diketahui).
- **Titik gugur Lema A2 (yang justru akan menyelamatkan R3):** ada jendela berlebar satu dekade dengan $|n_s-1|\le0{,}1$.
- **Vonis bila A2 berdiri:** entri neraca B ("spektrum hampir datar dari dispersi D2 saja: gugur").

### Tahap B — keadaan awal angkatan (R2), tanpa pemuaian

- Pertanyaan: apakah PSI-Angkat (salinan satu bibit) yang diganggu dengan fluktuasi kuantum vakum memberi korelasi jarak jauh berlantai positif, seperti mekanisme horizon garis lama (§4.34c), pada kristal $K_4$?
- Besaran: korelasi dua titik keadaan angkatan + vakum lawan jarak, untuk keadaan Néel kopling kuat (C15).
- Titik gugur: korelasi meluruh ke nol secepat korelasi vakum biasa.

### Tahap C — spektrum dengan pemuaian (terhalang)

- Spektrum primordial yang dapat dibandingkan dengan Planck ($n_s\approx0{,}965$) dan BICEP/Keck ($r<0{,}036$, arXiv:2110.00483) memerlukan aturan pemuaian di jalur $K_4$: bagaimana sel baru lahir dan bagaimana moda meregang. Aturan itu belum ada (utang U-Pantulan-Idris dari Uji R1; bentuk Friedmann garis lama tidak dapat dipindah begitu saja).
- **Rancangan ini karena itu tidak membekukan ramalan $n_s$ atau $r$ sekarang.** Membekukannya tanpa aturan pemuaian akan mengulang pola $\mathbb D$.

## 3. Rekomendasi

Jalankan Tahap A sekarang (satu sesi; kemungkinan besar menutup satu keluarga), lalu Tahap B. Tahap C menunggu keputusan tentang aturan pemuaian; kandidat terdekat adalah PSI-Angkat ditambah aturan kelahiran sel, yang harus dirumuskan sebagai postulat baru.

## Rujukan yang dipakai

- G. Amelino-Camelia, M. Arzano, G. Gubitosi, J. Magueijo, *Dimensional reduction in the sky*, Phys. Rev. D 87, 123532 (2013), arXiv:1305.3153 (abstrak diperiksa 19 Des 2026).
- BICEP/Keck Collaboration, Phys. Rev. Lett. 127, 151301 (2021), arXiv:2110.00483.
- Dokumen Project tersebut di atas.
