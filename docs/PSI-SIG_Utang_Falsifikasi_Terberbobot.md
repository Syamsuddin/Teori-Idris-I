# Utang Falsifikasi Paling Berbobot — Analisis Pembobotan

*Menjawab: dari tujuh uji Kelas-C (aktif-berisiko, `PSI-SIG_Daftar_Falsifikasi.md`), mana yang
paling layak dikerjakan berikutnya? Empat kriteria: leverage (berapa-banyak-klaim-lain ikut-jatuh
bila gagal), ketajaman (seberapa-jelas syarat-lulus/gagal), keterjangkauan (biaya-komputasi
untuk menuntaskan), dan taruhan (besar-kecil konsekuensi bagi teori).*

## Tabel-pembobotan tujuh kandidat

| Kandidat | Leverage | Ketajaman-kriteria | Keterjangkauan | Taruhan |
|---|---|---|---|---|
| **C1 — $n_s=5-d_s$ (CMB diferensial)** | Tinggi (berbagi-poros dg C2/C4) | Tajam: $\|d_\infty^{\rm dyn}-4{,}046\|\le0{,}03$ vs $>0{,}15$ | Murah: $L=8/12/16$ lokal, **tanpa** $L\ge24$ | Besar: menjatuhkan prediksi-CMB **dan** pilar-#1 sekaligus |
| **C2 — Gerbang-dinamik $\mathbb{D}(N)\to0$** | Tinggi (poros-sama C1/C4) | Sedang: power-law 3-titik, belum 4-titik-independen | Murah: data-sama C1 | Besar: akar-sama C1 |
| **C3 — Cacah-generasi=3 (Jarlskog)** | Sedang (sektor-fermion saja) | Sedang: kebergantungan-slope belum-diuji-substrat-asli | Sedang: perlu ensembel-4-torus-asli terpisah | Sedang: soal-generasi, bukan ruang-waktu-itu-sendiri |
| **C4 — $d_s\to4$ intrinsik (pilar-#1)** | **Tertinggi** (akar C1+C2, utang-tertua §7) | Sama-persis C1 (satu kuantitas fisis) | Sama-persis C1 | **Terbesar**: fondasi ruang-waktu-4D itu-sendiri |
| **C5 — Problem-pengukuran-kuantum** | Rendah (beban-umum-fisika-kuantum) | Tak-ada kriteria-tajam yang unik-teori-ini | Mahal/tak-jelas jalurnya | Kecil bagi Teori-Idris-spesifik (bukan cacat-unik) |
| **C6 — Penyatuan GR–QM penuh** | Sedang (agenda jangka-panjang) | Tak-ada kriteria-dekat-jangkauan | Mahal: limit-kontinum-orde-2 | Besar tapi jauh-di-cakrawala |
| **C7 — Koreksi-Burnside (normalisasi-ensembel)** | Rendah (tak-ubah observabel $d_s,\sigma(a_1)$) | Jelas tapi berdampak-kecil | Murah | Kecil: hanya normalisasi-entropi-absolut |

## Vonis

**C1 dan C4 adalah SATU utang, bukan dua** — keduanya berporos pada kuantitas fisis-tunggal
$d_\infty^{\rm dyn}$ (limit-$N\to\infty$ cabang-**dinamik**). C2 (gerbang-dinamik $\mathbb{D}$) adalah
diagnostik-pendukung dari kuantitas yang-sama. Menyelesaikan satu menyelesaikan ketiganya sekaligus.

**Utang falsifikasi paling berbobot: $d_\infty^{\rm dyn}$ — penentu tunggal ruang-waktu-4D DAN prediksi-CMB.**

Alasan-inti:
1. **Leverage tertinggi di seluruh peta-teori.** Ini bukan satu-dari-banyak prediksi — ia adalah
   **utang-tertua dan paling-fondasional** (§7, pilar-#1 "ruang-waktu-4D", status masih "sebagian"
   sejak awal program). Kegagalannya menjatuhkan **serentak**: klaim ruang-waktu-4D-emergen (inti
   seluruh teori), prediksi-CMB $n_s=5-d_s$ (satu-satunya jembatan ke data-observasi-independen), dan
   status "kokoh" gerbang-dinamik $\mathbb{D}$.
2. **Kriteria paling-tajam yang tersedia.** Pasca-reframe (verifikasi-independen), uji ini punya
   **dua-angka-batas eksplisit**: LULUS bila $|d_\infty^{\rm dyn}-4{,}046|\le0{,}03$, GAGAL-tegas bila
   selisih $>0{,}15$ dengan residual-kecil. Tidak ada uji lain di Kelas-C dengan kejelasan-numerik
   sebanding — C3, C5, C6 tak-punya angka-batas sekonkret ini.
3. **Paling terjangkau di antara yang-berbobot-tinggi.** Sebelumnya diyakini butuh $L\ge24$
   (di-luar-jangkauan lokal maupun VPS-saat-ini). Reframe pasca-audit menunjukkan uji kini
   **diferensial** terhadap kontrol-statik ($4{,}046$, sudah-selesai) — cukup **ulang-ensembel-dinamik
   $L=8/12/16$ dengan estimator-bersih identik-kontrol**, sepenuhnya terjangkau di VPS-saat-ini
   (4-core/32GB) tanpa menunggu compute lebih-besar.
4. **Satu-perhitungan, tiga-jawaban.** Tak seperti C3 (butuh-ensembel-terpisah) atau C6
   (butuh-teknik-baru limit-kontinum), C1/C2/C4 dijawab oleh **rangkaian-eksperimen-yang-sama** —
   efisiensi-riset tertinggi per-unit-compute.

Kandidat lain ditolak karena: C3 penting tapi berdampak-lebih-sempit (hanya sektor-fermion); C5
bukan-cacat-unik-teori (beban-seluruh-fisika-kuantum, tak-bisa-diselesaikan-Teori-Idris-sendiri); C6
terlalu-jauh (perlu-teknik-limit-kontinum yang-belum-ada); C7 berdampak-kecil (tak-mengubah
observabel-yang-sudah-dilaporkan).

## Langkah konkret yang diusulkan

1. Ulang-ensembel-dinamik $L=8/12/16$ dengan estimator **identik-kontrol-statik** (lazy-walk
   $d_s$, kriteria plateau-sama) — bukan estimator-KPM-lama yang tercemar over-read.
2. Ekstrak $d_\infty^{\rm dyn}$ via fit power-law/FSS pada 3–4 titik, sejajar-metodologi dengan
   tangga-statik-7-titik yang sudah memberi $d_\infty^{\rm stat}=4{,}046$.
3. Terapkan syarat-jatuh eksplisit: $|d_\infty^{\rm dyn}-4{,}046|\le0{,}03$ (LULUS, $n_s=0{,}965$
   diperoleh) vs $>0{,}15$ (GAGAL-tegas, prediksi-CMB terfalsifikasi).
4. Hasil — lulus **atau** gagal — langsung-menutup tiga-baris di Kelas-C (C1, C2, C4) sekaligus,
   perubahan-status-terbesar-per-eksperimen yang tersedia bagi Teori Idris saat ini.

*Sumber: `PSI-SIG_Daftar_Falsifikasi.md` (Kelas-C, art `b0841f8b-e866-4ff8-a6b2-ae331dde677b`) +
`PSI-SIG_Daftar_Utang_ToE.md` §5 (art `f2631045-2c18-40f9-a792-679562eb86a2`) + §5.4/§6.1
`Teori_Idris_Makalah.md` v31.*