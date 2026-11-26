# T6b — Menutup celah fine-tuning: mengapa itu (belum) bisa ditutup
### Menghapus kopling tidak menghapus penyetelan — ia bersembunyi di pilihan fungsional

**Status:** 🔴 hasil negatif struktural — penting & membatasi program
**Rujukan:** PSI-SIG_T6 (seleksi butuh kopling g∈[0.5,1]), PSI-SIG_Fondasi §7.3, §8
**Source teruji:** tifpy_kuhn.py, tifpy_spectral.py, kode invarian in-line

---

## 1. Tujuan
T6 menemukan seleksi variasional **mungkin** tapi butuh kopling g yang disetel tangan
untuk mendarat di d=4. T6b menguji tiga jalur penutup celah (dari agenda T6 §8):
(1) fungsional tanpa parameter, (2) syarat titik-tetap/konsistensi-diri,
(3) aksi Benincasa–Dowker. Hasil: **dua jalur pertama gugur karena alasan
struktural yang sama**, dan itu adalah temuannya.

## 2. Uji A — apakah konsistensi-diri bisa memilih? (jalur 2)
**Ide:** alih-alih memilih g, paksa g oleh syarat self-consistency. Prasyaratnya:
manifold berbeda-dimensi harus **berbeda tingkat konsistensinya**, agar ada yang bisa
dipilih.

**Uji degenerasi:** apakah invarian intensif (S_EH/N) bergantung pada ukuran L?
| d | S_EH/N (L kecil→besar) | invarian-skala? |
|---|---|---|
| 1 | 0.00, 0.00, 0.00 | ✅ persis |
| 2 | −6.00, −6.00, −6.00 | ✅ persis |
| 3 | −60.0, −60.0, −60.0 | ✅ persis |
| 4 | −390, −390, −390 | ✅ persis |
| 5 | −2100, −2100, −2100 | ✅ persis |
| 6 | −10206 (L≥4) | ✅ persis |

**Temuan:** S_EH/N **persis konstan** terhadap ukuran, di **setiap** dimensi. Artinya
**setiap manifold bersih adalah titik-tetap skala** — semua sama-sama konsisten-diri.
→ Tak ada kriteria konsistensi yang bisa memilih 4 di antara mereka. **Jalur 2 gugur.**

## 3. Uji B — apakah fungsional bebas-parameter memilih 4? (jalur 1)
**Ide:** buang kopling; pakai fungsional dimensionless "yang wajar" dari invarian
intrinsik (kurvatur sEH, celah λ₁, puncak kapasitas panas Cmax). Ke mana ekstremumnya?

Enam fungsional yang sama-sama masuk akal (dinormalisasi), lokasi ekstremum:
| fungsional | argmax |
|---|---|
| \|sEH\|/deg² | d=6 |
| Cmax/log(deg) | d=6 |
| λ₁·deg | d=6 |
| Cmax/√deg | d=5 |
| \|sEH\|^(1/deg) | d=2 |
| λ₁/Cmax·deg | d=6 |

**Temuan:** ekstremum tersebar di d=2,5,6 — **tak satu pun di d=4.** Tiap pilihan
bentuk fungsional memberi dimensi berbeda. **Jalur 1 gugur: menghapus kopling
eksplisit hanya memindahkan penyetelan ke pilihan fungsional itu sendiri.**

## 4. Verdict struktural (temuan inti T6b)
> **Penyetelan tidak bisa dihapus dengan membuang parameter.** Baik lewat kopling g
> (T6) maupun lewat pilihan bentuk fungsional (T6b), sebuah pilihan bebas selalu
> menentukan dimensi terpilih. Manifold bersih semuanya sama-sama valid/konsisten
> (§2), jadi apa pun yang memilih 4 di antara mereka **membawa informasi "4" dari luar**
> — entah di g, entah di bentuk S. Ini bukan kelemahan implementasi; ini sifat
> struktural dari "memilih dimensi lewat ekstremum fungsional pada manifold seragam".

## 5. Apa artinya untuk PSI (jujur, dua arah)
**Yang ini TIDAK menunjukkan:** bahwa PSI salah. Ansambel kita = manifold *bersih*
buatan (Kuhn). Kita menguji "fungsional apa yang memilih 4 di antara manifold ideal",
bukan "apakah dinamika PSI menghasilkan 4".

**Yang ini menunjukkan:** strategi "seleksi = ekstremum fungsional statis atas manifold
seragam" secara struktural tak bisa bebas-penyetelan. Seleksi sejati, jika ada, harus
datang dari tempat lain:
- **Dinamika, bukan ekstremum statis:** dimensi 4 mungkin *dinamis disukai* oleh proses
  tumbuh (attractor dinamik), bukan minimum energi statis. T5/T5b menguji aliran atas
  manifold-jadi; belum menguji **generasi** dari benih kecil dengan aturan yang
  melahirkan (bukan mengawetkan/menghaluskan).
- **Ansambel non-manifold:** mungkin 4 istimewa hanya ketika ruang konfigurasi mencakup
  graf *tak-teratur* (bukan hanya manifold bersih), di mana d=4 punya kelimpahan
  entropik/kombinatorik tertinggi. Ini uji yang sama sekali beda.

## 6. Rekomendasi arah (revisi peta jalan)
Tiga jalur T6, dua gugur. Yang tersisa & jalur baru:
1. ~~fungsional tanpa parameter~~ — gugur (§3).
2. ~~syarat konsistensi-diri~~ — gugur (§2, degenerasi titik-tetap).
3. **Aksi Benincasa–Dowker sejati** (kausal-set, dari pencacahan interval) — belum
   diuji; peka-dimensi lewat mekanisme berbeda (bukan kurvatur graf takberarah).
   **Tapi peringatan §4 berlaku:** kalau diuji atas manifold seragam, ia pun bisa
   membawa "4" lewat definisinya.
4. **[BARU] Argumen entropik/kombinatorik:** hitung *kelimpahan* graf berdimensi-d
   dalam ansambel graf acak besar. Hipotesis: d=4 bukan yang me-minimalkan aksi, tapi
   yang **paling banyak jumlahnya** (dominasi entropik). Ini menggeser "mengapa 4" dari
   dinamika ke *counting* — dan tak butuh fungsional yang disetel.
5. **[BARU] Aturan generatif sejati:** aturan tumbuh deterministik dari benih kecil
   yang **melahirkan** dimensi (bukan subdivisi yang mengawetkan). Uji apakah ADA
   aturan yang, dari titik, tumbuh ke d-stabil — dan berapa d-nya.

## 7. Reproduksibilitas
- Degenerasi: `forman_per_node` atas `tk.kuhn_adjacency(d,L)` beberapa L (§2).
- Fungsional: `kuhn_invariants(d,L)` → {sEH, λ₁, Cmax}; enam kombinasi (§3).
- Figur: sig_T6b_penyelundupan.png (a=titik-tetap skala, b=ekstremum tersebar).
