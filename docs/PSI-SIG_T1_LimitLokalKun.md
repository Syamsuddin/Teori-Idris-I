# T1 — Limit lokal keluarga-kun: dua teorema eksak, satu blokir terukur, dan koreksi-premis U4

*Protokol `analitik-matematis`: pernyataan + titik-gagal dibekukan sebelum komputasi
(`handoff/prereg_T1_BS.json`, sha256 `118d26d2…`, 2026-07-30T15:09:10Z). Komputasi di sini
HANYA memandu pemilihan hipotesis-ekor — tidak membuktikan apa pun.*

## 1. Objek

Keluarga $(G_N)$ dari aturan-kun sejati (mesin `spectral_grow`, dipulihkan dari lineage
`akar_kun.npz` — bukan tulis-ulang): benih $K_{n_0}$ lengkap ($n_0=k{+}2=6$), tiap simpul-baru
lahir dekat frontier (koordinasi-terendah) dan menyambung ke $k{=}4$ tetangga-terdekat pada
embedding-Laplacian dimensi-4 (re-embed periodik).

## 2. Dua TEOREMA (tanpa syarat, bukti elementer)

**Teorema T1a (rerata-derajat).** $E_N = \binom{n_0}{2} + k(N-n_0) = 4N-9$, sehingga
$$\overline{\deg}(G_N) = \frac{2E_N}{N} = 8 - \frac{18}{N} \nearrow 2k = 8.$$
*Bukti.* Tiap kelahiran menambah tepat $k$ tepi (identitas cacah, tak peduli ke mana tepi
tersambung); tiap tepi menyumbang 2 ke jumlah-derajat. $\square$

**Teorema T1b (kerapatan-siklus).** $G_N$ terhubung (tiap simpul-baru menyambung ke graf-lama),
maka dengan formula Euler $b_1 = E_N - N + 1$:
$$\frac{b_1(G_N)}{N} = 3 - \frac{8}{N} \nearrow k-1 = 3.$$
*Bukti.* Substitusi $E_N=4N-9$. $\square$

**Uji-jatuh mesin (bukan ilustrasi):** prediksi $8-18/N$ dan $3-8/N$ menimpa pengukuran pada
$N=800/1600/3200/6400$ di SEMUA digit yang dilaporkan ($b_1/N$: $2{,}99000/2{,}99500/2{,}99750/
2{,}99875$ — terukur identik). Ini juga MENJELASKAN tabel `UFraksiCacatKun` ($2{,}980/2{,}995/
2{,}999$) sebagai identitas-cacah, bukan temuan-empirik: nilai-nilai itu kini berteorema.

**Lema T1c (tightness akar-tunggal).** $P(\deg_{\rm akar}\geq d)\leq \overline{\deg}/d \leq 8/d$
(Markov). Distribusi derajat-akar tight tanpa syarat apa pun. $\square$

## 3. Temuan-blokir (cabang GAGAL pra-registrasi T1d terpicu)

Pra-registrasi menetapkan: bila ekor-derajat power-law dengan $\alpha\leq2$, rute-baku tightness
bola-radius-$r$ TUTUP dan wajib dilaporkan keras. **Terpicu:**

- $E[\deg^2]$ tumbuh $\sim N^{0{,}53}$ — **divergen** (bukan sekadar besar).
- Ekor CCDF pada $N{=}6400$: $P(\deg\geq d)\sim d^{-1{,}32}$, yakni $\alpha=1{,}32\leq2$.
- $\deg_{\max}$ tumbuh $32\to169$ pada lever-$N$ 8× (satu seed; pola konsisten lintas seed).

**Konsekuensi-1 (koreksi-premis, wajib jujur):** entri U4 di Daftar-Utang dan dosir menyebut
keluarga-kun "derajat-terbatas" — **itu SALAH**. Yang benar: rerata-derajat terbatas (teorema
T1a), momen-kedua divergen. Benjamini–Schramm klasik untuk graf derajat-terbatas-seragam
**tidak berlaku**; hipotesis "keterbatasan-derajat" yang di §4.11e saya sebut "terpenuhi-terukur"
harus DICABUT — ia terpenuhi untuk rata-rata, bukan seragam.

**Konsekuensi-2 (rute yang benar):** kerangka yang tepat adalah **limit-lokal ekor-berat** —
tightness dari momen-PERTAMA (yang terbatas: teorema T1a memberi tightness ukuran-berakar
lewat argumen sederhana), konvergensi dibuktikan pada kelas preferential-attachment-like
(analog pohon-titik-Pólya, Berger–Borgs–Chayes–Saberi 2014). Aturan-kun BUKAN
preferential-attachment murni (sambungan lewat jarak-embedding, bukan derajat), jadi hasil-BBCS
tidak bisa diwarisi langsung — tapi kerangkanya (limit-lokal dengan derajat tak-terbatas,
unimodularitas via ukuran-berakar-seragam) adalah rute yang benar.

## 4. Status hipotesis ekor-rantai

| Bagian | Status | Catatan |
|---|---|---|
| T1a mean-deg $\to2k$ | **TEOREMA** | bukti cacah 2-baris + uji-jatuh eksak |
| T1b $b_1/N\to k-1$ | **TEOREMA** | Euler; menjelaskan tabel UFraksiCacatKun |
| T1c tightness akar | **TEOREMA** | Markov dari T1a |
| T1d tightness radius-$r$ | **TERBUKA-KERAS** | cabang-blokir terpicu: $\alpha=1{,}32$, momen-2 divergen |
| T1e kestasioneran lokal | **TERBUKA, arah-NEGATIF terukur** | fraksi-$\deg{=}4$ drift $0{,}13\to0{,}33$ tanpa jenuh; $\langle$clust$\rangle$ stabil $\approx0{,}34$–$0{,}41$ |
| T1f unimodularitas limit | **BERSYARAT-T1e** | otomatis BILA limit ada (teorema-warisan) |

**Vonis pra-registrasi: SELESAI-DENGAN-BLOKIR.** Dua teorema + satu lema berdiri; konvergensi-BS
penuh TIDAK bisa diklaim — dan kini kita tahu persis kenapa: bukan kurang-bukti, melainkan
**objeknya di kelas yang lebih keras** (ekor-berat, non-stasioner pada rentang terukur).

![T1: dua identitas eksak menimpa prediksi; ekor-berat d^-1,32; momen-kedua divergen dan drift fraksi-deg-4]({{artifact:b3bf2aab-2868-40e3-8713-4239cec1d14b})

## 5. Konsekuensi untuk program

1. **U4/§4.11e dikoreksi:** klaim "keterbatasan-derajat terpenuhi-terukur" dicabut → diganti
   "rerata-derajat terbatas (teorema); derajat-maks divergen; kelas = limit-lokal ekor-berat".
2. **T2 (ketiadaan-atom) berubah bentuk:** rute Bordenave–Lelarge pohon-lokal derajat-terbatas
   tidak tersedia; versi ekor-berat butuh alat lain (operator pada pohon-tak-terbatas dengan
   derajat-tak-terbatas — teori Aldous–Lyons masih memberi kerangka, bukti lebih berat).
3. **Satu pertanyaan-desain terbuka yang tajam:** drift fraksi-$\deg{=}4$ tanpa jenuh berarti
   pada rentang terukur graf BELUM masuk rezim-stasioner — analog persis "jam-belum-cukup"
   Serangan-1. Kestasioneran mungkin datang pada $N$ jauh lebih besar, ATAU aturan-kun memang
   non-stasioner selamanya (frontier $i/50$ tumbuh linear — kandidat penyebab struktural:
   ukuran-frontier relatif konstan, sehingga anchor makin tersebar).

## 6. Batas-keberlakuan

Teorema T1a–c berlaku untuk SEMUA aturan "tambah-simpul-dengan-tepat-$k$-tepi" — mereka tidak
membedakan kun dari preferential-attachment; kekhasan-kun ada di T1d–e yang justru terbuka.
Lema-KV (T3) tetap berlaku penuh pada tiap $G_N$ berhingga — tidak terganggu temuan ini.
