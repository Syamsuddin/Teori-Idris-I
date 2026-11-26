# T4 — Konsentrasi estimator $d_s$: lema-naif GUGUR, kaskade-embedding dominan, dan caveat wajib untuk semua $d_s$ satu-seed

*Protokol `analitik-matematis`: pernyataan + ambang dibekukan sebelum pengukuran
(`handoff/prereg_T4_konsentrasi.json`, sha256 `faa4bcd1…`, 2026-07-30T15:22:36Z).*

## 1. Pernyataan

Objek: $d_s(G)$ = maksimum kurva $-2\,d\ln K/d\ln t$, $K(t)=\mathrm{Tr}\,e^{-tL_{\rm sym}}/N$
(eigen-penuh — deterministik per-graf, sehingga SATU-SATUNYA keacakan adalah kelahiran
$\omega_1,\dots,\omega_N$ pada `spectral_grow`).

**T4a (Efron–Stein, warisan-baku).** $\mathrm{Var}[d_s]\le\frac12\sum_i E[(d_s-d_s^{(i)})^2]$
dengan $d_s^{(i)}$ = resample $\omega_i$. Sah tanpa syarat [Boucheron–Lugosi–Massart, Bab 3].

**T4b (lema-bersyarat pengaruh-satu-kelahiran).** Kanal-LANGSUNG: mengubah $\omega_i$ memindahkan
$k$ tepi milik simpul-$i$ → perturbasi rank-$\le2k$ → $|K-K'|\le 2k/N$ (Lipschitz jejak-ternormalisasi
terhadap perturbasi rank-rendah; $\mathrm{osc}(e^{-t\cdot})\le1$ pada $[0,2]$) →
sumbangan $O(k^2/N^2)$ per suku, $O(1/N)$ total: $\gamma_{\rm naif}=1$.
Kanal-KASKADE: $\omega_i$ menggeser embedding → mengubah sambungan kelahiran $j>i$ (langsung, dan
lewat re-embed periodik) — TIDAK terkontrol argumen-rank; dalam kasus-terburuk $O(N-i)$ tepi.
Lema menjadi $O(1/N)$ **hanya di bawah H-KASKADE** (kaskade rata-rata teredam sekelas
kanal-langsung) — hipotesis yang di sini diuji-jatuh, bukan diandaikan.

## 2. Vonis terukur (ambang dibekukan; tidak digeser)

32/32/32/24 seed pada $N=400/800/1600/3200$:

| $N$ | $\langle d_s\rangle$ | $\mathrm{Var}_{\rm seed}$ |
|---|---|---|
| 400 | 2,978 | $4{,}19\times10^{-3}$ |
| 800 | 3,336 | $2{,}61\times10^{-3}$ |
| 1600 | 3,835 | $1{,}87\times10^{-3}$ |
| 3200 | 4,458 | $2{,}08\times10^{-3}$ |

Fit $\mathrm{Var}\sim N^{-\gamma}$: $\gamma=0{,}35$, jackknife buang-satu-$N$ $[0{,}16;\,0{,}58]$.

- **$\gamma=1$ (prediksi lema-naif): TERSINGKIR** — seluruh rentang jackknife di bawah $0{,}7$.
  **H-KASKADE GUGUR**: kaskade-embedding BUKAN koreksi kecil; ia kanal dominan varians.
- **LEMAH ($0{,}3<\gamma<0{,}7$) vs NO-SELF-AVERAGING ($\gamma\le0{,}3$): TAK-TERPUTUSKAN** —
  jackknife menelan ambang $0{,}3$. Sesuai pra-registrasi, dilaporkan begitu; tidak dipilih
  yang menyenangkan.

## 3. Temuan-samping yang lebih berat dari soal-varians

Mean $d_s$ sendiri **drift $2{,}98\to4{,}46$ dan MELEWATI 4 tanpa jenuh** pada rentang terukur.
Digabung drift statistik-lokal T1e (fraksi-$\deg4$ belum jenuh), kesimpulannya keras: pada
$N\le3200$, keluarga-kun belum di rezim-stasioner, dan **angka $d_s$ dari konfigurasi-tunggal
adalah bacaan-jam** (analog persis pelajaran §4.31c), bukan estimasi limit.

![T4: varians menyusut lambat; jackknife menelan ambang; mean melewati 4 tanpa jenuh]({{artifact:4f04225e-36a2-4282-baaa-6b06e79717c5})

## 4. Konsekuensi (caveat-keras, berlaku sejak sekarang)

1. **Setiap angka $d_s$ satu-seed di makalah wajib caveat**: pita-galat antar-seed pada $N$-nya
   ($\pm0{,}03$–$0{,}07$ terukur di sini) DAN status non-stasioner (drift-mean melampaui pita itu).
2. **Klaim konvergensi $d_s\to4{,}0x$ dari lintasan-tunggal tidak sah** tanpa (a) multi-seed dan
   (b) bukti-jenuh pada jendela yang diperpanjang — persis syarat yang §4.31c terapkan pada CDT-dinamik.
   (Catatan: klaim $d_\infty$ produksi memakai keluarga sprinkling/kisi — objek BERBEDA dari
   `spectral_grow`; vonis ini mengikat klaim $d_s$ **pada keluarga-kun-generatif**, dan menuntut
   audit-analog untuk keluarga-lain sebelum dibebaskan.)
3. **Rute-analitik yang tersisa untuk konsentrasi:** kontrol-kaskade eksplisit — kontraksi
   embedding-Laplacian terhadap perturbasi-$A$ (celah-Fiedler), digabung argumen loss-of-memory
   rantai-tumbuh. Bila kontraksi tak-berlaku (celah menutup pada rezim ekor-berat T1), konsentrasi
   mungkin memang tak-tercapai — dan itu akan jadi hasil-negatif yang berdiri.

## 5. Status rantai

| Bagian | Status |
|---|---|
| T4a Efron–Stein | TEOREMA-WARISAN (tanpa syarat) |
| T4b kanal-langsung $O(1/N)$ | TEOREMA (rank + Lipschitz-jejak) |
| T4b H-KASKADE | **GUGUR terukur** ($\gamma=0{,}35\ll1$) |
| T4c vonis-ambang | LEMAH-vs-NONE **TAK-TERPUTUSKAN** pada $N\le3200$ |
| konsekuensi-caveat | **BERLAKU** (butir 1–2 di atas) |

**Vonis: SELESAI-DENGAN-TEMUAN-NEGATIF-BERHARGA.** Gelombang-1 program analitik tuntas:
T3 ✅ (lema+audit bersih), T1 ✅-dengan-blokir (2 teorema + kelas-masalah terkoreksi),
T4 ✅-dengan-temuan (lema-naif gugur; caveat-keras terpasang; rute-kaskade terformulasi).
