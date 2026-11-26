# T3 — Aturan tumbuh deterministik pertama: temuan
### Spectral Proximity Growth (SPG) dan variannya

**Status:** hasil negatif yang informatif • **Rujukan:** PSI-SIG_Fondasi_v0.1, tifpy_spectral.py

## Ringkasan
Kami menguji hipotesis inti PSI: *geometri yang emergen mengarahkan pertumbuhan graf sendiri.*
Aturan dasar (SPG): node baru menyambung ke tetangga-terdekat dalam **jarak-difusi**
(lahir dari spektrum graf yang ada). Deterministik; jangkar dipilih via invarian
spektral per-node (bebas-label → kovarian KV-1/KV-2 by-construction).

**Hasil: keempat varian GAGAL menghasilkan ruang berdimensi stabil.**
Kegagalan terdiagnosis lewat *ketaksepakatan* triangulasi tiga-estimator — persis
kriteria falsifikasi §8 dokumen fondasi. Ini bukan kebuntuan; ini penyempitan
ruang aturan yang informatif.

## Tiga rezim kegagalan (semua pada N≈400)

| Rezim | Aturan | klastering | derajat maks | d_heat/Weyl/Haus | Diagnosis |
|---|---|---|---|---|---|
| **Referensi** | kisi-2D sejati | 0.00 | 4 | 2.14 / 1.64 / — | plateau datar (target) |
| **Hub** | SPG, sambung ke terjauh, tanpa cap | 0.03 | **199** | 0.21 / 0.00 / 1.60 | rich-get-richer → jaringan bebas-skala (Barabási–Albert), bukan ruang |
| **Filamen** | + cap derajat + jangkar lokal | **0.60** | 6 | 0.80 / 1.06 / 0.97 | selalu memanjangkan ujung + klaster tinggi → benang 1D |
| **Ekspander** | + attachment anti-klaster (jembatan frontier) | 0.01 | 10 | 0.92 / **3.14** / 1.83 | pintasan (shortcut) → small-world/ekspander, bukan manifold |

## Pelajaran fisis (bukan sekadar tuning parameter)
1. **Menyambung ke node paling periferal-global → hub.** Node berderajat tinggi tetap
   menonjol dalam jarak-difusi → jangkar sama terpilih berulang (preferential attachment).
2. **Cap derajat + jangkar lokal → filamen.** Membekukan hub benar, tapi "perpanjang ujung"
   menumbuhkan graf sebagai benang 1D; klastering tinggi (0.60) menekan dimensi ke 1.
3. **Kunci geometri = klastering, bukan derajat.** Manifold-d butuh tetangga yang **tidak**
   saling terhubung (girth ≥4, klastering ≈0). Klastering tinggi → dimensi runtuh ke 1.
4. **Tapi anti-klaster via node saling-berjauhan → pintasan.** Menghapus segitiga dengan
   menjembatani node jauh menciptakan ekspander (diameter kecil, dimensi tak-terdefinisi).

## Sintesis: jendela sempit yang dicari
Ruang berdimensi stabil hidup di antara dua kegagalan: **klastering rendah TANPA pintasan
jarak-jauh.** Ini justru definisi struktural *manifold diskret* — sambungan **lokal**
(hanya ke wilayah dekat) namun **tak-berklaster** (tetangga tak saling kenal). Aturan
SPG melanggar salah satunya di tiap varian.

**Implikasi untuk aturan berikutnya (T3b/T4):** aturan harus (a) menyambung hanya dalam
lingkungan geometrik lokal (tanpa lompatan jauh), (b) menghindari menutup segitiga, (c)
menjaga derajat terbatas. Ini persis semangat **triangulasi (CDT)** — yang secara
independen memang menghasilkan 4D. Kegagalan SPG memberi argumen kuat untuk beralih ke
aturan berbasis simpleks / penutupan-celah-berkendali pada langkah berikut.

## Catatan metodologis
- Nilai d_heat referensi kisi-2D = 2.14 (bukan 2.00) karena N=400 kecil; pembacaan
  membaik ke 2.00 pada N besar (lih. validasi estimator, sig_validasi_hasil.csv).
- Ketaksepakatan estimator dipakai sebagai **sinyal diagnostik**, bukan gangguan —
  sesuai desain triangulasi.
