# Uji-Konvergensi Dua-Arah $d_s^{\rm dyn}(L{=}20)$ — Temuan: HISTERESIS Dua-Cabang

*Menindaklanjuti `PSI-SIG_UjiDiferensial_dinf_dyn.md`: untuk memutus apakah $d_s^{\rm dyn}(L{=}20)$
setimbang $\approx0{,}18$ (LULUS) atau $\approx0{,}33$ (GAGAL), dijalankan uji-konvergensi
**dua-arah** — merelaksasi konfig-L20 dari dua titik-mula yang berlawanan. Bila keduanya bertemu
di $d_s$ sama, itulah nilai-setimbang. Estimator lazy-walk IDENTIK kedua-lengan & identik
kontrol-statik.*

## Rancangan

| Lengan | Titik-mula | $d_s$ awal | Perilaku diharapkan bila 1-cekungan |
|---|---|---|---|
| **REGULER** | torus-4 Kuhn halus | 4,142 | naik menuju setimbang |
| **CRUMPLED** | konfig snap-4 tersimpan (hub deg=115) | 4,471 | **turun** menuju setimbang |

Logika: bila hanya-ada-satu titik-setimbang-dinamik, kedua lengan konvergen ke sana dari arah
berlawanan → tegangan terputus tanpa menunggu ekuilibrasi-penuh satu-arah.

## Data mentah (VPS `ssh:toe-vps`, `relax_2arm.py`, chunk 15 jt flip/snapshot)

**Lengan REGULER** (seed 101):
| snap | flip (jt) | $d_s$ | $N_4$ | deg_max |
|---|---|---|---|---|
| 0 | 0 | 4,142 | 3.840.000 | 30 |
| 1 | 15 | 4,188 | 4.490.326 | 49 |
| 2 | 30 | 4,203 | 4.574.970 | 56 |
| 3 | 45 | **4,205** | 4.587.358 | 57 |

**Lengan CRUMPLED** (seed 201):
| snap | flip (jt) | $d_s$ | $N_4$ | deg_max |
|---|---|---|---|---|
| 0 | 0 | 4,471 | 4.055.894 | 115 |
| 1 | 15 | 4,501 | 3.989.860 | 115 |
| 2 | 30 | **4,506** | 3.943.464 | 120 |

## Temuan-inti: kedua lengan TAK bertemu — histeresis

1. **Lengan-reguler mencapai plateau-bersih di $d_s\approx4{,}20$.** Laju-kenaikan meluruh
   $+0{,}046\to+0{,}015\to+0{,}001$ (praktis-berhenti); $N_4$ mengendap (4,57→4,59 jt);
   deg_max kecil & stabil (56→57). Ini ekuilibrium-sejati.

2. **Lengan-crumpled TIDAK turun — malah naik-datar di $d_s\approx4{,}50$**, dan deg_max
   **tumbuh** (115→115→120). Ia bukan-relaks; ia *makin*-crumple.

3. **Celah $\approx0{,}30$ antara kedua lengan tetap terbuka** (bahkan sedikit melebar). Uji-konvergensi
   dua-arah **gagal-konvergen** — bukti langsung adanya **dua-cekungan stabil-dinamik** yang
   dipisah penghalang yang tak-terlewati oleh flip-Pachner-lokal dalam skala 15–45 jt flip.

## Tafsir — jujur, dengan asimetri-bukti yang menentukan

Uji-ini **dirancang** memberi jawaban lewat konvergensi, dan ia **tidak** memberikannya: dari data-dua-lengan
sendiri kita tak-bisa menyatakan $d_s^{\rm dyn}=4{,}20$ atau $4{,}50$. **Namun** ada asimetri-struktural
yang memihak-tegas satu-cabang:

- **Cabang-reguler ($d_s{\approx}4{,}20$): sehat.** Plateau-bersih, hub-terbatas (deg~57), volume-stabil.
  Ciri fase-geometris-berdimensi-hingga.
- **Cabang-crumpled ($d_s{\approx}4{,}50$): patologis.** Hub-raksasa yang **terus-tumbuh** (deg 115→120,
  tak-plateau) adalah **sidik-jari fase-crumpled** teori-CDT — fase di mana satu-simpul menyerap
  fraksi-makro tetangga, dimensi-Hausdorff $\to\infty$, dan geometri **bukan** ruang-waktu-fisis.
  Dalam CDT baku, fase-ini (bersama branched-polymer) justru **dibuang** sebagai artefak; hanya
  fase-C (geometris-diperpanjang) yang fisis.

**Vonis:** cabang-fisis adalah **reguler-setimbang $d_s^{\rm dyn}\approx4{,}20$** → $\Delta\approx4{,}20-4{,}14=0{,}06$,
jauh di bawah bacaan-lama 0,33 dan bahkan di bawah prediksi-tren 0,18. Konsisten dengan **arah-LULUS**
($\Delta\to0$, ruang-waktu-4D dinamik bertahan, prediksi-CMB $n_s=5-d_s$ selamat).

**Batas-kejujuran tegas:** ini vonis-**berdasarkan-kriteria-fase** (buang-crumpled), BUKAN vonis-**berdasarkan-konvergensi**.
Konfig snap-4 yang selama-ini dipakai sebagai "titik-dinamik-L20" ternyata **terperangkap di cabang-crumpled-patologis** —
itu sebabnya ia over-read 4,47–4,50. Ia **tak-representatif** bagi fase-fisis.

## Konsekuensi & utang-baru

- **Konfig-dinamik-L20 lama (snap-4, art 145ee11d) harus di-DEPRECATED** sebagai wakil fase-fisis:
  ia duduk di cabang-crumpled. Pengukuran-dinamik-L20 yang sah harus dari cabang-reguler-setimbang.
- **Utang-baru (tajam): kriteria-pembuangan-cabang-crumpled berprinsip.** Perlu syarat-eksplisit
  (mis. $\deg_{\max}$ tak-tumbuh-dengan-$N$, atau $b_H$ Hausdorff-hingga) untuk **secara-prinsipil**
  memilih fase-C — bukan memilih-angka-yang-disukai. Tanpa ini, klaim "$d_s^{\rm dyn}=4{,}20$"
  bergantung-pemilihan-cabang.
- **Titik-setimbang-dinamik sejati $\ne$ kisi-beku.** Temuan-sampingan berharga: dinamika menambah
  $\sim+0{,}06$ di atas torus-beku (4,14→4,20). Sumbangan-dinamik ini sebelumnya tak-terukur.

## Langkah-berikut yang diusulkan

1. **Bangun tangga-FSS dari cabang-reguler-setimbang** $L=12/16/20$ (semua direlaksasi dari kisi-halus
   sampai plateau, hub-terbatas) → ekstrak $d_\infty^{\rm dyn}$ pada fase-fisis, bebas-kontaminasi-crumpled.
2. **Formalkan kriteria-fase** (deg_max-terbatas) sebagai syarat-penerimaan-konfig di daftar-utang.
3. Numba-JIT (tetap diusulkan) agar tangga-reguler-setimbang $L=12/16/20$ murah — tiap-titik kini
   butuh relaksasi-sampai-plateau, bukan snapshot-tunggal.

*Sumber: `relax_2arm.py` (VPS), lengan reguler+crumpled, estimator lazy-walk n_src=24 α=0,5 tmax=1600 W=6.
Data: `handoff/relax_2arm_final.json`. Kontrol-statik torus-4 Kuhn = 4,046.*
