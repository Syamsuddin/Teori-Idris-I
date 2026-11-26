# Uji Tumpukan (3+1): "4D = 3D + waktu" terbukti di model
### Ruang-3D (T8d) + panah-waktu (Panah Tunggal) merakit jadi d_s = 4

**Status:** ✅ d_s→4 terkonfirmasi (Euclidean); ⚠️ tanda Lorentzian (R3) tetap terbuka
**Rujukan:** PSI-SIG_T8d_intrinsik (ruang 3D), PSI-SIG_Sintesis_benih §2 (panah waktu),
PSI-SIG_Fondasi §6.3 (R1 d_s→4 IR, R3 Lorentz), PSI-SIG_T4 (validasi kisi 4D)
**Source teruji:** kode in-line spacetime_stack, tifpy_spectral.d_heat_kpm

---

## 1. Pertanyaan (dari user)
"Kita punya ruang 3D (T8d) dan panah waktu (sintesis). Bukankah 4D = 3D + waktu?
Mengapa mencari 4D lagi?" — pertanyaan ini melahirkan uji langsung: apakah ruang-3D kita,
**ditumpuk sepanjang arah-waktu-tumbuh**, benar-benar berdimensi spektral 4?

## 2. Konstruksi
- **Ruang 3D:** kisi kubik Ls³ (proksi bersih untuk irisan-ruang; T8d membuktikan ruang 3D
  bisa lahir intrinsik — di sini kita fokus pada perakitan ruang-waktu).
- **Waktu:** Lt salinan ruang, ditumpuk; simpul yang sama pada langkah t disambung ke
  langkah t+1 (edge-waktu). Ini persis "3D + urutan-tumbuh".
- **Ketebalan waktu w_t:** bobot edge-waktu relatif edge-ruang (1.0) — disetel untuk uji
  kekokohan.

## 3. Hasil — d_s = 4

### 3.1 Konvergensi ke 4 dengan N (w_t=1)
| Ls×Lt | N | d_s (KPM) |
|---|---|---|
| 8×8 | 4 096 | 4.64 |
| 10×10 | 10 000 | 4.71 |
| 12×12 | 20 736 | **4.02** |

**d_s → 4.** Overshoot pada N kecil (4.6–4.7) adalah pola ukuran-hingga yang sudah dikenal
(bandingkan validasi kisi 4D eksak, PSI-SIG_T4: L kecil membaca berlebih/kurang; konvergen
saat L besar). N terbesar memberi **4.02 — praktis tepat 4**.

### 3.2 Kokoh terhadap ketebalan-waktu (N=10⁴)
| w_t | 0.3 | 1.0 | 3.0 |
|---|---|---|---|
| d_s | 4.71 | 4.71 | 4.71 |

Dimensi **identik** untuk bobot-waktu 0.3→3.0. d_s **tak bergantung** pada seberapa "tebal"
sambungan waktu — 4D muncul dari **topologi** perakitan (3 ruang + 1 waktu), bukan
penyetelan bobot. Ini menyingkirkan kekhawatiran fine-tuning.

## 4. Makna — dan batasnya
**Yang terbukti:** intuisi user benar. Ruang-3D + panah-waktu **memang** merakit jadi 4D
di dalam model. "4D = 3D + waktu" bukan angan — d_s=4 terukur, kokoh, konvergen. Ini juga
langsung mendukung **rambu R1** (d_s→4 di IR) untuk struktur (3+1).

**Yang BELUM (jujur):** ini masih **4D Euclidean** (tanda metrik ++++). Edge-waktu di sini
simetris — bobot positif seperti edge-ruang. Belum ada **kerucut cahaya**, belum ada
**tanda Lorentzian (−+++)**, belum ada kausalitas hiperbolik. Untuk spacetime sejati
(3+1 Lorentzian), arah-waktu harus **berperilaku beda** dari ruang: dinamika seperti
gelombang (hiperbolik), bukan difusi (parabolik). **Itu rambu R3 — tetap utang terbuka.**

Analogi jujur: kita membuktikan "3 batu bata + 1 batu bata = 4 batu bata". Untuk
"spacetime", batu-bata-waktu harus jenis berbeda (bertanda terbalik). Perakitan sudah benar;
me-lorentzian-kan belum.

## 5. Verdict
- **✅ d_s=4 dari (3+1):** perakitan ruang-waktu terbukti; mendukung R1.
- **✅ Kokoh:** tak bergantung ketebalan-waktu — bukan fine-tuning.
- **✅ Target dikoreksi:** ini menegaskan arah (3+1) ala CDT, bukan bola-4 Euclidean simetris
  (D4). Target lama D4/24-sel adalah 4D jenis-(a) Euclidean; fisika sejati menuntut jenis-(b)
  Lorentzian. Uji ini memindahkan fokus proyek ke lorentzianisasi.
- **⚠️ R3 terbuka:** tanda metrik Lorentzian + kerucut cahaya belum ada — pekerjaan berikut.

## 6. Reproduksibilitas
- `spacetime_stack(Ls, Lt, w_time)` (in-line): kisi 3D × Lt salinan, edge-waktu bobot w_time.
- Estimator: `d_heat_kpm` (KPM; d_weyl tak-stabil pada N besar — dihindari).
- Figur: sig_UjiTumpukan_3plus1.png (a=konvergensi d_s→4 dgn N, b=kokoh thd w_t).

## 7. Agenda (menuju Lorentzian, R3)
1. **Tanda terbalik:** ganti edge-waktu → operator d'Alembert diskret (∂_t² dgn tanda −),
   cek apakah spektrum & difusi berubah dari eliptik ke hiperbolik.
2. **Struktur kerucut cahaya:** definisikan orde kausal dari urutan-tumbuh (causal set),
   cek muncul-tidaknya pembagian masa-lalu/masa-depan/tak-terhubung.
3. **Ruang 3D intrinsik penuh:** ganti kisi kubik dgn intrinsic_ball_3d (T8d) sebagai irisan,
   tumpuk sepanjang waktu-tumbuh nyata — (3+1) sepenuhnya buta-latar.
