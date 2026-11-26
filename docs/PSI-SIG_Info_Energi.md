# Kesetaraan Informasi–Energi dalam PSI/SIG
### Energi diturunkan dari struktur, bukan ditambahkan — dan holografi yang muncul sendiri

**Status:** analisis fondasional — dua hasil kokoh (Landauer, holografi emergen) + satu utang jujur (termodinamika penuh)
**Rujukan:** PSI-SIG_Fondasi §7.3 (gap Kolmogorov), PSI-SIG_Planck (satuan Planck), PSI-SIG_T8 (frontier generatif)
**Source teruji:** tifpy_generative.py (curvature_disk), konstanta CODATA 2018, kode in-line

---

## 0. Mengapa ini penting untuk PSI
Jika informasi adalah primitif (P1), maka energi **tidak boleh** menjadi bahan baru —
ia harus **turunan** dari struktur graf. Kesetaraan informasi–energi lewat konstanta
Boltzmann k_B memberi mekanisme tepat untuk itu. Dokumen ini menunjukkan: (a) energi
dapat diturunkan dari jumlah distingsi (edge) lewat Landauer, (b) struktur holografik
muncul sendiri dari aturan pertumbuhan, (c) definisi energi buta-latar konsisten dgn P2,
sekaligus (d) mengakui bahwa termodinamika penuh SIG belum lengkap.

## 1. Tiga jembatan fisika mapan (semua lewat k_B)
k_B adalah kurs-tukar informasi (bit, tanpa dimensi) ↔ energi (joule).

**J1 — Prinsip Landauer (1961, terverifikasi Bérut dkk. Nature 2012).**
Menghapus 1 bit melepas energi minimal **E = k_B·T·ln2**. Informasi adalah besaran
fisik dengan ongkos energi — bukan analogi, hukum terukur.

**J2 — Entropi Boltzmann.** S = k_B·ln W. Termodinamika = teori informasi berpakaian
energi; entropi = informasi tersembunyi tentang mikrostate.

**J3 — Batas Bekenstein / holografik.** Informasi maksimal dalam wilayah ∝ **luas**
batas (bukan volume), dalam satuan luas Planck. Mengikat informasi–energi–geometri.

## 2. Hasil terukur pada model SIG (frontier curvature_disk 2D, N≈900)

### 2.1 Landauer mengalibrasi skala Planck secara alami (kokoh)
Energi per bit E=k_B·T·ln2:
| suhu | E/bit | dalam E_Planck |
|---|---|---|
| 300 K (lab) | 2.87×10⁻²¹ J | 1.47×10⁻³⁰ |
| 2.7 K (CMB) | 2.58×10⁻²³ J | 1.32×10⁻³² |
| T_Planck (1.42×10³² K) | 1.36×10⁹ J | **0.69 = ln2** |

**Temuan:** pada suhu Planck, **1 bit = ln2 × energi Planck**. Bila tiap edge = 1 bit
distingsi (P1) di skala edge = l_P, maka energi per distingsi ≈ energi Planck — kurs
informasi→energi **terkalibrasi otomatis** ke skala fundamental, tanpa parameter bebas.

### 2.2 Holografi emergen (hasil terbersih)
Cakram 2D yang tumbuh:
- **bulk:** N(r) ~ r^1.73 (isi 2D, →2)
- **info-frontier:** ~ r^0.90 (**batas 1D, →1**)

**Informasi tersimpan di tepi, berskala seperti "luas" batas — bukan isi.** Ini prinsip
holografik yang **muncul sendiri** dari aturan pertumbuhan, tak ditanamkan. Untuk teori
"informasi sebagai substrat", holografi emergen = konfirmasi struktural nyata.
*(Caveat: r^0.90 belum tepat r^1.0 — N kecil; perlu diperbesar untuk memastikan konvergensi.)*

### 2.3 Panah termodinamika = arah pertumbuhan
E kumulatif (Σ edge × Landauer) dan S (ln N) keduanya naik monoton dari benih ke
frontier. Waktu, energi, entropi searah — memancar dari benih (konsisten struktur
lubang-putih, dokumen WhiteHole).

## 3. Empat cara memperkuat PSI

**P1 — Menutup lubang "dari mana energi/materi datang".** Kelemahan semua teori
"ruang dari X": dari mana isinya? Landauer menjawab prinsipil: **E = (jumlah distingsi)
× k_B·T·ln2**. Materi/energi = cara lain membaca kerapatan edge, bukan tambahan.
Melengkapi §7.3 dengan mekanisme kuantitatif.

**P2 — Energi buta-latar (konsisten P2 fondasi).** Energi biasa = generator translasi-
waktu (Noether) → butuh waktu-latar. SIG tak punya itu. Landauer mendefinisikan energi
lewat **informasi + suhu** (besaran graf intrinsik) — energi tanpa mengandaikan ruang-waktu.

**P3 — Kondisi awal panas dari struktur.** Benih = entropi terendah, kerapatan edge
tertinggi → suhu tertinggi. Memberi **Big Bang panas** dari struktur, bukan asumsi.
Menghubungkan ke benih=lubang-putih (titik "kun").

**P4 — Holografi → gravitasi entropik (paling menjanjikan).** Program Verlinde (2011)
menurunkan gravitasi Newton sebagai **gaya entropik** dari info di layar holografik +
Landauer. Karena SIG **sudah** menunjukkan holografi emergen (§2.2), ada jalur konkret:
**gravitasi dari SIG sebagai gaya entropik.** Bukan cuma "ruang dari informasi" tapi
"gaya dari informasi".

## 4. Utang jujur (belum matang)
**4.1 Suhu emergen belum konstan.** T=dE/dS terukur **naik** (80→2600), bukan tetap.
Sebab: entropi naif S=ln N terlalu kasar (menghitung mikrostate posisi, bukan distingsi
sejati). Termodinamika benar butuh entropi dari **jumlah cara membangun graf** (terkait
masalah entropi Kleitman–Rothschild). Hukum termodinamika penuh SIG = utang terbuka.

**4.2 Eksponen holografik r^0.90 ≠ r^1.0.** Dekat tapi belum sempurna; N kecil.
Perlu N besar untuk konfirmasi konvergensi ke eksponen batas.

## 5. Verdict
- **Kokoh:** Landauer mengalibrasi energi→skala Planck otomatis (§2.1); holografi muncul
  sendiri (§2.2). Keduanya memberi PSI cara **menurunkan** energi & geometri-informasi
  dari struktur — menutup lubang ontologis energi, konsisten buta-latar.
- **Menjanjikan:** jalur holografi→gravitasi entropik (Verlinde) bisa jadi hasil terbesar.
- **Belum matang:** termodinamika penuh (suhu konstan, entropi sejati) perlu dibangun —
  agenda "T-energi" tersendiri.

## 6. Reproduksibilitas
- Konstanta: CODATA 2018 (k_B, ħ, c, G). Landauer: E=k_B·T·ln2 (§2.1).
- Termodinamika frontier: curvature_disk(40), E=#edge, S=ln N(r), skala bulk/batas via polyfit.
- Figur: sig_Info_Energi.png (a=Landauer kalibrasi Planck, b=holografi bulk r² vs batas r¹).

## 7. Agenda "T-energi" (usulan)
1. **Entropi sejati:** hitung S dari jumlah lintasan-tumbuh (mikrostate distingsi),
   bukan ln N — cek apakah T=dE/dS jadi konstan (hukum termodinamika-0).
2. **Holografi presisi:** perbesar N, pastikan eksponen batas → d−1 eksak.
3. **Gravitasi entropik:** turunkan gaya dari gradien entropi info-frontier (uji Verlinde).
4. **Bekenstein-SIG:** cek batas info ∝ luas dalam satuan l_P² pada bola geodesik.
