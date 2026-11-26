# B1' — reformulasi jujur jembatan aturan-tumbuh-kun: non-komutativitas STRUKTURAL tegak, koneksi-K_skew PARSIAL

*Protokol `analitik-matematis`; menggantikan B1-literal (RUTE-B, dosir Kelahiran-4D art
`339a426d` v5) yang gugur-bentuk sebelum diuji. Pra-registrasi `handoff/prereg_B1prime.json`
(sha256 `09573e66`, 2026-07-31T03:33:04Z).*

## 1. Mengapa B1-literal diganti, bukan diperbaiki

B1-literal mengklaim aturan-tumbuh-kun kuasi-isometrik ke $H_3(\mathbb{Z})$. Draf-bukti
(sesi lampau) menemukan dua cacat-bentuk sebelum satu baris bukti ditulis: kun punya 4
dimensi-embedding (bukan 2 generator seperti $H_3(\mathbb{Z})$), dan non-komutativitasnya
bergantung-riwayat-frontier (bukan aljabar-tetap seperti komutator $H_3(\mathbb{Z})$ yang
konstan di semua tempat). B1' menulis-ulang klaim ke bentuk yang bisa diuji: bukan
"kun = $H_3(\mathbb{Z})$", melainkan "arah-proses dan arah-ruang di kun TAK-KOMUT secara
struktural — properti yang dapat diverifikasi tanpa mengidentifikasi grup spesifik".

## 2. Objek dan konstruksi uji

Aturan-tumbuh-kun (`spectral_grow`): setiap simpul-baru melekat ke $k{=}4$ tetangga-terdekat
dari anchor-frontier, posisi-lahir $=$ posisi-anchor $+$ jitter. Untuk uji deterministik dan
reproducible, randomness (pilihan-$u$ dan jitter) di-*pre-generate* per-slot sebelum
pertumbuhan dijalankan — operasi TUKAR-BERDEKATAN $T_i$ menukar URUTAN-TERAP dua slot
berdekatan tanpa mengubah randomness itu sendiri. `eigsh` dijalankan dengan vektor-awal tetap
($v_0$ konstan) agar hasil reproducible bit-untuk-bit (verifikasi: dua run seed-sama identik
$100\%$, `nnz` sama persis).

## 3. B1a — non-komutativitas elementer: TEGAK

**Klaim:** menukar urutan dua langkah-tumbuh berdekatan menghasilkan graf-akhir yang berbeda
secara struktural (bukan relabel-sederhana) untuk pecahan-positif titik-tukar, dan pecahan ini
tidak menyusut ke nol dengan $N$.

**Argumen (elementer):** anchor untuk simpul $(i{+}1)$ dipilih dari
`front(i) = argsort(degc[:i])[:...]`, yang bergantung `degc[:i]` — memuat kontribusi node-$i$.
Menukar urutan mengubah `degc[:i]` (dengan/tanpa kontribusi node-$i$), sehingga peluang
`front`-berbeda tak-nol, memberi anchor-berbeda, tetangga-4-terdekat berbeda, tepi-baru berbeda.

**Uji-jatuh (bukan-sekadar-kualitatif):**

![B1': non-komutativitas struktural tegak, koneksi K_skew parsial]({{artifact:11347f24-4429-4574-824c-4a3bfd270fd7}})

Fraksi tepi-berbeda (vs baseline tanpa-tukar), diukur pada $N=500$–$4000$, 8 titik-tukar per
$N$: mengikuti hubungan **linear stabil** terhadap fraksi-pertumbuhan-tersisa setelah
titik-tukar, $\text{frac} \approx 0{,}905 \times \text{sisa} - 0{,}022$, **TIDAK bergeser
dengan $N$** (titik-anomali $N{=}4000$ di sisa$=0{,}286$ diverifikasi-ulang: reproducible,
bukan galat-acak). Pada titik-tukar dekat-awal-pertumbuhan, fraksi tepi-berbeda mencapai
$0{,}90$–$0{,}95$ — mayoritas graf berubah. **VONIS: TEGAK.** Non-komutativitas adalah properti
struktural aturan-kun, bukan efek-batas-kecil yang hilang di $N$ besar.

## 4. B1b — koneksi ke $K_{\rm skew}$ (T3/Lemma-KV(c)): PARSIAL

**Klaim:** perubahan-topologi (B1a) berkorelasi dengan perubahan operator panah-waktu
$K_{\rm skew}$ (diukur via perubahan-relatif norma-operator $\|K_{\rm skew}\|_{\rm op}$,
bukan jejak $K^2$ yang invarian-permutasi-murni dan karenanya tak-informatif untuk uji ini).

**Uji-jatuh, dengan p-eksak (bukan asimtotik-Pearson):** korelasi per-$N$ ($n{=}8$,
enumerasi $8!=40320$ permutasi): $r=0{,}37/0{,}69/0{,}48$ pada $N=500/1000/2000$, dengan
$p_{\rm eksak}=0{,}358/0{,}068/0{,}224$ — **tak-signifikan-kuat sendiri-sendiri**. Digabung
($n{=}24$, permutasi-Monte-Carlo $B{=}50000$): $r=0{,}50$, $p=0{,}011$ — signifikan tapi
**jauh di bawah ambang $\ge90\%$-korelasi-kasus** yang dibekukan pra-registrasi.

**VONIS: PARSIAL, bukan TEGAK.** Ambang tidak digeser untuk meloloskan hasil yang lemah:
ada hubungan nyata antara perubahan-topologi dan perubahan-$K_{\rm skew}$, tapi terlalu lemah
untuk disebut "koneksi satu-fenomena" seperti dinyatakan di pra-registrasi. Kemungkinan:
$\|K_{\rm skew}\|_{\rm op}$ sensitif pada lokasi-topologis spesifik (bukan hanya *jumlah*
tepi-berbeda), sehingga korelasi linear-sederhana bukan bentuk yang tepat — pertanyaan terbuka.

## 5. B1c — batas cakupan (dinyatakan, bukan diuji)

B1' **TIDAK mengklaim**: (i) bentuk-kuantitatif skala-anomali ($z{=}2$ atau eksponen manapun)
— uji-anisotropi terbukti tak-berdaya untuk memutuskan ini (lihat
`PSI-SIG_UjiAnisotropi_z2_Vonis.md`); (ii) grup-Lie spesifik ($H_3(\mathbb{Z})$ atau
generalisasinya) sebagai model kun — hanya analogi/inspirasi asal-mula pertanyaan, bukan
identifikasi; (iii) mekanisme kelahiran-dimensi-4 — B1' tidak memulihkan klaim itu.

## 6. Konsekuensi untuk RUTE-B dan dosir

- **RUTE-B literal (H3(Z)-spesifik): dinyatakan TIDAK-TERBUKTI dan TIDAK-DIPERLUKAN** untuk
  klaim minimal yang sekarang berdiri (B1a).
- **Klaim yang BOLEH dipakai sekarang:** aturan-tumbuh-kun punya arah-proses yang
  struktural-berbeda dari arah-ruang (B1a, tegak) — cukup untuk menyatakan "kun bukan
  isotropik-sepenuhnya", TIDAK cukup untuk menyatakan "kun $=$ 3+1 Lorentzian" (itu klaim K7
  yang jauh lebih kuat, masih terbuka).
- B2 (teorema $H_3(\mathbb{Z})$) tetap berdiri sebagai **teorema-tentang-objek-model** —
  statusnya sebagai teorema-tentang-teori-Idris **tidak dipulihkan** oleh B1a/B1b (B1-literal
  tetap tidak terbukti).

## 7. Batas-keberlakuan

Vonis mengikat `spectral_grow` standar ($k_{\rm att}=4$, $d_{\rm embed}=4$, re-embed periodik
150). Estimator $\|K_{\rm skew}\|_{\rm op}$ untuk B1b adalah satu pilihan di antara beberapa
kandidat-invarian; kegagalan mencapai ambang tak berarti koneksi mustahil, hanya bahwa
bentuk-linear-sederhana yang diuji tak memadai. B1a tidak diperiksa pada keluarga-kun
alternatif (kisi-Kuhn, T6c) — generalisasi tetap terbuka.
