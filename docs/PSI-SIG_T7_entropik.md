# T7 — Argumen entropik: apakah d=4 "paling banyak jumlahnya"?
### Menggeser "mengapa 4" dari dinamika ke pencacahan — dan mengapa itu pun tak bebas

**Status:** 🔴 hasil negatif — argumen entropik naif tak terdefinisi tanpa kendala ansambel
**Rujukan:** PSI-SIG_T6b (penyetelan tak terhindarkan), PSI-SIG_Fondasi §7.3
**Source teruji:** tifpy_spectral.py (d_heat_kpm, kpm_heat_trace), kode ER in-line

---

## 1. Hipotesis
T6b menyingkirkan seleksi variasional-statis. Kandidat kebal-penyetelan: **entropik.**
> **H(entropik):** d=4 bukan yang *meminimalkan* fungsional, tapi yang **paling banyak
> jumlahnya** dalam ansambel graf acak besar. Dominasi entropik, bukan minimum energi.
Daya tariknya: tak ada fungsional untuk dipilih → kebal kritik T6b. **Tapi** ada jebakan
sendiri: "kelimpahan graf dimensi-d" hanya bermakna relatif terhadap **measure** di ruang
graf. Uji harus menguji sensitivitas terhadap pilihan ansambel — bukan menyembunyikannya.

## 2. Uji A — ke mana graf acak "polos" jatuh?
Ansambel Erdős–Rényi (N=1500), dimensi spektral (KPM) vs derajat rata-rata:
| ⟨deg⟩ | 3 | 4 | 6 | 10 | 20 |
|---|---|---|---|---|---|
| d_s | 2.85 | 4.97 | 6.50 | 7.45 | 8.35 |

**Dimensi dikendalikan penuh oleh derajat** — monoton, tanpa preferensi intrinsik.
d=4 muncul HANYA jika ⟨deg⟩ disetel ~4. Ini **memindahkan** penyetelan g→⟨deg⟩, persis
pola T6/T6b. Tak ada dominasi entropik spontan ke 4.

## 3. Uji B — bahkan ansambel-tersetel tak stabil
Distribusi d_s (10 sampel independen) pada derajat tetap:
| ⟨deg⟩ | mean | std | rentang |
|---|---|---|---|
| 3 | 2.86 | 0.26 | [2.28, 3.32] |
| 4 | 4.30 | **0.84** | **[2.66, 5.24]** |
| 6 | 6.49 | 0.10 | [6.35, 6.69] |

"Ansambel d=4" (⟨deg⟩=4) menghasilkan d_s yang **berhamburan 2.7–5.2** — dimensi
tak terdefinisi baik untuk graf acak individual. Tak ada "graf berdimensi-4" yang tajam
untuk dihitung.

## 4. Uji C — akar masalah: graf acak BUKAN manifold
Dimensi spektral hanya bermakna bila ada **plateau** d_s(t) yang datar. Ukuran
ketidakdataran (std d_s di jendela menengah; kecil=plateau nyata):
| graf | d_s | klastering | ketidakdataran |
|---|---|---|---|
| kisi-2D bersih | 2.11 | 0.000 | **0.12** ✅ plateau |
| kisi-3D bersih | 3.07 | 0.000 | **0.23** ✅ plateau |
| Kuhn-4D | 4.20 | 0.345 | 0.72 ⚠️ (lihat caveat) |
| ER ⟨deg⟩3 | 3.16 | 0.002 | 0.37 |
| ER ⟨deg⟩4 | 4.61 | 0.001 | 0.79 ✗ tak plateau |
| ER ⟨deg⟩6 | 6.72 | 0.003 | 1.43 ✗ tak plateau |

**Temuan:** graf acak (ER) **tak punya plateau** — "dimensi"-nya adalah persilangan lunak
kurva, bukan geometri manifold. Menghitung "kelimpahan graf d=4" karena itu mencampur
manifold-4 sejati (langka) dengan ekspander berkemiringan-4 (banyak, tapi bukan ruang).

**Caveat jujur:** proxy ketidakdataran ini **memburuk di dimensi tinggi** — Kuhn-4D
(manifold sejati) membaca 0.72, tinggi, karena plateau-nya makin sempit di d besar
(bukan karena ia bukan manifold). Diskriminan yang lebih andal di d tinggi adalah
pertumbuhan-bola geodesik N(r)~r^d (dari T3b), bukan flatness plateau. Panel B figur
menampilkan keterbatasan ini apa adanya, tidak menyembunyikannya.

## 5. Verdict
- **H(entropik) naif: 🔴 GAGAL.** Graf acak tak punya dimensi intrinsik (ditentukan
  derajat, uji A), tak stabil bahkan saat disetel (uji B), dan bukan manifold sama sekali
  (uji C). "Kelimpahan d=4" tak terdefinisi tanpa lebih dulu menetapkan measure/kendala —
  dan menetapkan kendala = penyetelan lewat pintu lain. Pola T6b berulang.
- **Ini penemuan, bukan kebuntuan:** ketiga strategi statis (aliran, variasional, entropik)
  gagal dengan **akar yang sama** — mereka semua bekerja atas *ruang konfigurasi* graf jadi,
  dan di ruang itu tak ada yang mengistimewakan 4 tanpa input tangan.

## 6. Sintesis lintas T5–T7 (mengapa semua statis gagal)
| pendekatan | mekanisme | hasil | akar kegagalan |
|---|---|---|---|
| T5/T5b | aliran geometrik lokal | mengawetkan | perubahan lokal tak lompati dimensi |
| T6/T6b | ekstremum fungsional | fine-tuned | manifold seragam → info "4" dari luar |
| T7 | kelimpahan entropik | tak terdefinisi | graf acak bukan manifold; measure=tuas |

**Benang merah:** semua tiga memperlakukan dimensi sebagai properti *keadaan* graf dan
mencari operasi statis yang menyukai 4. Tak ada yang berhasil bebas-penyetelan. Yang
**belum** diuji: dimensi sebagai properti **proses** — attractor dinamik dari aturan
generatif deterministik (pilar P3 asli). Inilah satu-satunya sudut yang tersisa dan
justru paling dekat ke inti PSI.

## 7. Rekomendasi T8 — kembali ke generatif (inti P3)
Rancang **aturan tumbuh deterministik** dari benih minimal yang **melahirkan** dimensi
(bukan subdivisi yang mengawetkan T3b, bukan aliran yang menghaluskan T5). Pertanyaan:
adakah aturan yang, dari satu titik, tumbuh ke dimensi stabil — dan apakah d=4 adalah
attractor dinamik (tercapai dari banyak benih/aturan) atau sekadar satu titik di kontinum?
Ini menutup lingkaran ke T3 tapi dengan semua pelajaran T3–T7: butuh klastering-benar
(T3), pengawetan-mampu (T3b/T4), dan kini — kemampuan **melahirkan lalu menstabilkan**.

## 8. Reproduksibilitas
- ER: `er_graph/er_seed(N,deg,seed)` (in-line). Estimator: `d_heat_kpm`, `kpm_heat_trace`.
- Plateau flatness: std d_s(t) di jendela menengah; klastering: rerata lokal.
- Figur: sig_T7_entropik.png (a=dimensi vs derajat+sebaran, b=kontras plateau manifold/acak).
