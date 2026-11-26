# RE1 — Buang re-embed: memperbaiki dua syarat sebagian, tapi fase-blob punya TIGA akar independen

*Protokol `analitik-matematis`; uji-jatuh diagnosis kartu-skor 4-syarat (kun lulus 1/4).
Pra-registrasi `handoff/prereg_RE1_reembed.json` (sha256 `56407491`, 2026-07-31T08:08:46Z);
prediksi-terarah H-RE1a/b/c dibekukan sebelum data.*

## 1. Hipotesis yang diuji

Kartu-skor 4-syarat memvonis `spectral_grow` standar GAGAL syarat-1 (lokalitas: diameter datar
= small-world), syarat-2 (derajat-terbatas: hub tumbuh), syarat-4 (kovarian-diskrit:
urutan-lahir bermakna). HIPOTESIS-DIAGNOSIS: **re-embed periodik adalah sumber-tunggal** yang
melanggar syarat-1 DAN syarat-4 sekaligus (jalan-pintas global + ketergantungan-urutan). RE1
menguji dengan menaikkan `reembed_every` dari 150 ke 500, 2000, dan tak-hingga; semua parameter
lain identik.

## 2. Hasil terhadap tiga prediksi beku

**H-RE1a (lokalitas) — SEBAGIAN.** Buang-reembed (tak-hingga) menaikkan diameter $\sim3\times$
(dari $9$ ke $\sim28$ pada $N{=}8000$) — jelas kurang small-world. **Tapi tetap jenuh:**
eksponen-diameter $p{=}0{,}077$, jauh di bawah ambang $0{,}20$ pra-registrasi, bukan
sebanding $N^{1/4}$. Re-embed adalah sumber SEBAGIAN small-world, bukan sumber-tunggal.

**H-RE1b (kovarian) — GUGUR.** Prediksi: buang-reembed membuat tukar-urutan-lahir tak lagi
mengubah topologi. **Salah terukur:** fraksi-perubahan-topologi tetap $\approx0{,}45$ pada
tak-hingga (identik dengan standar $0{,}39$–$0{,}46$). Diagnosis: sumber ketergantungan-urutan
BUKAN re-embed melainkan **`front = argsort(degc[:i])`** — pemilihan-anchor bergantung
riwayat-derajat-kumulatif, yang berubah saat urutan ditukar terlepas ada-tidaknya re-embed.
Ini menajamkan temuan B1a: akar syarat-4 adalah frontier-degc, bukan embedding.

**H-RE1c (derajat) — efek KUAT tak-diprediksi.** Pra-registrasi tak memprediksi arah. Terukur:
buang-reembed **menekan hub kuat** — derajat-maksimum $N{=}8000$ turun dari $222$ (standar) ke
$40$ (tak-hingga). Jadi re-embed juga sumber-kuat pelanggaran syarat-2 — hub-geometris terbentuk
saat embedding dihitung-ulang pada skala yang menyusut.

## 3. Vonis: fase-blob punya tiga akar independen

![RE1: tiga sumber blob, bukan satu]({{artifact:c104e39c-5436-4f22-8e42-d63e5ca6b762}})

Hipotesis "re-embed = sumber-tunggal" **GAGAL** — tapi kegagalannya informatif. Pemetaan
sumber-ke-syarat ternyata:

| syarat | sumber | efek buang-reembed |
|---|---|---|
| 1 lokalitas | re-embed (sebagian) + span-benih-tetap | diam $9\to28$, tetap jenuh |
| 2 derajat | re-embed (kuat) | hub $222\to40$ |
| 4 kovarian | **frontier-degc** (bukan re-embed) | tak-berubah $0{,}45$ |

**Akar-kedua syarat-1 (temuan):** meski re-embed dibuang, diameter tetap jenuh karena embedding
di-span pada **benih $K_6$ yang tetap** — ruang-embedding tak mengembang dengan $N$, jadi
semua simpul-baru berdesakan di volume-tetap. Ini akar-lokalitas yang berbeda dari re-embed dan
belum tersentuh.

## 4. Konsekuensi untuk utang d=4

Membuang re-embed **bukan** kendaraan-tunggal menuju fase-terentang — ia memperbaiki 2 dari 3
pelanggaran sebagian, tapi menyisakan dua akar keras: (i) span-embedding benih-tetap (syarat-1
residual), (ii) frontier-degc kumulatif (syarat-4). Keduanya kandidat-intervensi berikutnya
yang kini **teridentifikasi mekanismenya**, bukan tebakan. Arah yang bertahan: kombinasikan
buang-reembed DENGAN embedding-yang-mengembang (mis. skala-koordinat dinormalisasi-ulang agar
volume tumbuh) — uji apakah dua-intervensi memindahkan $p$ dari $0{,}08$ ke $0{,}25$.

## 5. Batas-keberlakuan

Vonis mengikat `spectral_grow` (k=4, d_embed=4). Eksponen-diameter dari BFS-eksak (bukan
spektral, menghindar sirkularitas d_embed). Ambang $p\ge0{,}20$ tak digeser. reembed=2000
menunjukkan diameter turun di $N$ besar karena re-embed tetap terpicu 1-3 kali di sana —
konsisten interpretasi, bukan anomali. Semua varian tersambung (komponen=1), $b_1/N\to3$
invarian (kontrol T1b terpenuhi). Multi-seed 5/titik; pita antar-seed di figur.
