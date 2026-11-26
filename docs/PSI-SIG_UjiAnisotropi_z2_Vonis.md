# Uji-Anisotropi-z2 — pemandu untuk lema-B1: TAK-BERDAYA pada dua objek yang dicoba

*Protokol `analitik-matematis`; pemandu-murah untuk RUTE-B dosir Kelahiran-4D
(art `339a426d` v4, K7). Pra-registrasi awal `handoff/prereg_anisotropi_z2.json`
(sha256 `091d7f26`, 2026-07-31T02:36:59Z) DIBEKUKAN-MATI — objek salah (lihat §2).
Pra-registrasi revisi `handoff/prereg_anisotropi_z2_revisi_kun.json`
(sha256 `4e5fdc35`, 2026-07-31T02:56:12Z) pada objek yang benar.*

## 1. Tujuan

B2 membuktikan H3(Z) (objek-model) punya struktur $3{+}1$ berteorema: arah-komutator
menskala kuadratik ($z{=}2$) relatif dua arah-generator. Lema-B1 (jembatan
aturan-tumbuh-PSI ke H3(Z)) adalah klaim berat yang belum ditulis buktinya. Sebelum
menginvestasikan usaha bukti penuh, uji murah: apakah arah-proses (urutan-lahir) pada
graf yang teori benar-benar pakai menunjukkan anisotropi terhadap arah-embedding?

## 2. Koreksi-objek SEBELUM data dibaca (bukan pergeseran-ambang)

Pra-registrasi awal menguji graf-kausal-diamond RUTE-D. Pemeriksaan struktural
(diameter tak-berarah) menemukan objek itu **padat dan berukuran-tetap**: diameter
$=2$–$3$ untuk $N{=}500$–$4000$, di kedua bentuk (relasi-penuh dan graf-link). Tidak
ada rezim-pertumbuhan untuk diukur eksponennya — bukan cacat-estimator, melainkan
sifat-intrinsik: sprinkling kompak vs grup-tak-berhingga. Lebih penting: **B1
sebenarnya menjembatani aturan-tumbuh-KUN ke H3(Z), bukan graf-kausal-diamond** —
objek RUTE-D dipakai untuk pertanyaan berbeda (puncak-$\lambda_2$). Prereg awal
salah-objek sejak perumusan. Dicatat mati, diganti prereg pada kun.

## 3. Temuan struktural kedua: kun juga tak-cocok untuk uji-pertumbuhan

Diameter tak-berarah kun (`spectral_grow`) **tetap datar di 8** dari $N{=}1000$
sampai $N{=}8000$ — berlawanan dengan $H_3(\mathbb{Z})$ yang diameter $\sim N^{1/4}$.
Ini konsisten dengan T6c (kun = zona-abu, sub-ekstensif tapi super-logaritmik):
re-embedding periodik menciptakan jalan-pintas jarak-jauh (perilaku small-world).
Jendela radius-guna hanya $r\approx2$–$7$ — terlalu sempit untuk fit-eksponen andal.

## 4. Pengukuran dan vonis daya-uji

Estimator dijalankan pada kun, $N{=}2000/4000$, 10 seed: $\eta_{\rm proc}$ (sebaran
indeks-urutan-lahir) dan $\eta_{\rm emb}$ (sebaran norma-koordinat-embedding) pada
bola-BFS, jendela $r=[2,7]$.

![Uji-anisotropi z2: dua objek dicoba, keduanya tak-berdaya]({{artifact:25e5075d-8906-4d04-b506-37ebdbb52a3b}})

**Hasil mentah:** kedua eksponen mendekati nol dengan tanda tak-konsisten antar-seed
(median hanya 5 titik-radius per fit — jendela sesempit itu tak memberi cukup titik
untuk regresi log-log yang stabil). Rasio $\eta_{\rm proc}/\eta_{\rm emb}$ per-seed
melompat dari $-3{,}8$ hingga $13{,}8$.

**Daya-uji (lever/derau, dihitung SEBELUM menjalankan tangga lebih besar, mengikuti
saringan-prioritas §4.41f):**

| $N$ | lever ($|$mean-rasio$-1|$) | derau (sd antar-seed) | lever/derau |
|---|---|---|---|
| 2000 | 0,059 | 4,398 | **0,013** |
| 4000 | 0,703 | 2,215 | **0,318** |

Kedua nilai jauh di bawah ambang $\gg1$ yang disyaratkan sebelum sebuah uji layak
dipakai memutuskan apa pun (bandingkan §4.41f: rasio 0,79 sudah dinyatakan
tak-berdaya; di sini rasio 10–75× lebih buruk).

## 5. Vonis (sesuai kriteria beku)

**NIHIL — TAK-BERDAYA, bukan "isotropik".** Pra-registrasi menetapkan bahwa hasil
"isotropik di semua $N$" berarti "B1 tak-didukung pemandu ini". Yang terjadi berbeda
dan harus dibedakan dengan jujur: data **tidak mengukur apa pun** — jendela radius
kedua objek terlalu sempit untuk estimator manapun memberi sinyal yang bisa dipercaya.
Ini BUKAN bukti isotropi (H-Z1r/H-Z2r tidak bisa dinyatakan gagal ATAU lolos), dan
BUKAN bukti anisotropi. Estimator ini murni tak-berdaya pada kedua objek yang tersedia.

## 6. Konsekuensi untuk B1

Pemandu-empirik yang diharapkan **kosong** — bukan negatif, kosong. Konsekuensinya
eksplisit sesuai kriteria beku (kategori "NIHIL" di prereg):

- B1 **tidak mendapat dukungan maupun sanggahan** dari uji ini.
- Draf-pernyataan B1 (`handoff/B1_draf_pernyataan.md`) sudah menemukan sendiri, secara
  independen dari uji-pemandu ini, bahwa bentuk literal B1 ("kuasi-isometri ke
  $H_3(\mathbb{Z})$ standar") kemungkinan **salah-bentuk**: aturan-kun punya 4
  dimensi-embedding (bukan 2 generator-ruang seperti $H_3(\mathbb{Z})$), dan
  non-komutativitasnya proses-dependen (bergantung riwayat-frontier), bukan aljabar-
  tetap. B1 literal harus direvisi menjadi klaim lebih lemah (B1$'$: struktur
  "3-ruang + 1-proses-tak-komut" dengan skala-anomali pada arah-proses, tanpa
  mengklaim grup spesifik) — atau dinyatakan terbuka-tanpa-jalur-jelas.
- **Rute untuk uji-pemandu yang layak-daya**, bila ingin dicoba lagi: perlu objek
  dengan diameter tumbuh-tak-terbatas (bukan small-world) — kandidat: kun dengan
  re-embed-jarang atau tanpa-jalan-pintas, ATAU keluarga graf-terkendali dari T6
  (torus/star) sebagai kalibrasi-estimator dulu sebelum kun.

## 7. Batas-keberlakuan

Vonis mengikat estimator BFS-radius pada `spectral_grow` (kun standar, $k_{\rm att}=4$,
re-embed periodik) dan `sprinkle_diamond`+`causal_graph` (RUTE-D). Tidak mengklaim
apa pun tentang anisotropi pada objek lain (torus, kisi, keluarga T6). Tidak menutup
maupun membuka B1 — ia hanya menghapus satu jalur-pemandu-murah yang gagal berdaya
sebelum menghabiskan usaha lebih.
