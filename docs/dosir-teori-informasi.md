# Dosir Teori Informasi: Fondasi hingga Frontier
### Referensi Kerja — Pemetaan Keterkaitan dengan Teori Idris (PSI/SIG/TIF)

**Status:** Draf kerja
**Disusun:** 26 Juli 2026
**Pemilik:** Pak Syamsuddin Ideris (Teori Idris — PSI/SIG/TIF)
**Tujuan dosir:** Peta rujukan teori informasi untuk menopang klaim inti PSI — "informasi sebagai substrat pra-geometris" — sejalan dengan dosir-teori-graf.md dan dosir-aljabar-linear.md.

**Catatan posisi dosir ini:** Berbeda dari dua dosir sebelumnya (graf dan aljabar linear yang berperan sebagai bahasa/alat formal), teori informasi di sini adalah **isi klaim inti PSI itu sendiri**. Literatur pembandingnya bukan alat matematis netral, melainkan klaim fisika saingan/sejalan yang sudah mapan (Wheeler, Ryu-Takayanagi, ER=EPR).

---

## I. Fondasi Klasik (Shannon)

1. Entropi Shannon, informasi mutual
2. Source coding — Kraft inequality, Huffman coding
3. Kapasitas kanal — Shannon's noisy channel coding theorem
4. Rate-distortion theory
5. Error-correcting codes — Hamming, Reed-Solomon, LDPC, turbo, polar codes
6. Entropi relatif (KL divergence), cross-entropy
7. Teori estimasi & Fisher information

## II. Perluasan Probabilistik & Statistik

8. Entropi Rényi, entropi Tsallis (generalized entropies)
9. Large deviations & hypothesis testing information-theoretic
10. **Information geometry** — manifold statistik, metrik Fisher-Rao
11. Maximum entropy principle (Jaynes)

## III. Teori Informasi Kuantum

12. Qubit, superposisi, entanglement
13. **Entropi von Neumann**
14. **Entanglement entropy & entanglement measures** (concurrence, negativity)
15. Quantum channel capacity, quantum Shannon theory
16. **Quantum error correction** (stabilizer codes, surface codes)
17. No-cloning theorem, teleportasi kuantum
18. Quantum key distribution (BB84 — Bennett & Brassard, Turing Award Maret 2026)
19. Resource theory of magic states / non-stabilizerness — terdeteksi eksperimental di LHC (Nov 2025)

## IV. Teori Informasi & Fisika Fundamental

20. Entropi Bekenstein-Hawking, termodinamika lubang hitam
21. **Holographic principle & entanglement entropy** (rumus Ryu-Takayanagi)
22. AdS/CFT correspondence sebagai teori informasi holografik
23. **ER=EPR conjecture**
24. Quantum error correction & holografi (HaPPY code, tensor network)
25. **"It from bit"** (Wheeler) — informasi sebagai fundamental fisika
26. Quantum information × quantum gravity — quantum simulation, quantum sensors, formal aspects (agenda riset Snowmass 2021-2022, masih berjalan)

## V. Algorithmic Information Theory

27. Kompleksitas Kolmogorov, incompressibility
28. Algorithmic randomness (Martin-Löf randomness)
29. Solomonoff induction
30. Logical depth (Bennett)

## VI. Teori Informasi Komputasi & AI

31. Information bottleneck (Tishby)
32. Minimum Description Length (MDL)
33. Batas information-theoretic pada generalisasi machine learning
34. Compression sebagai unifying framework AI modern — sorotan utama ISIT 2026

## VII. Frontier Aktif 2025-2026

- Quantum Shannon theory untuk desain komunikasi/cipher/sensor terpadu (Hirota, Okt 2025)
- Reduksi signifikan kebutuhan qubit untuk memecahkan enkripsi klasik (Apr 2026)
- Resource theory of "magic"/non-stabilizerness — makin sentral pasca-deteksi eksperimental di LHC
- Konvergensi lintas-disiplin: IT × bioinformatics, ML/AI, DNA storage, quantum information (agenda ISIT 2026)
- Formal aspects hubungan quantum information–gravity — masih riset terbuka, belum ada teori lengkap

---

## Peta Keterkaitan dengan Teori Idris (PSI/SIG/TIF)

| Topik | Relevansi | Catatan |
|---|---|---|
| "It from bit" — Wheeler (§25) | **Inti langsung — preseden filosofis wajib** | Pendahulu langsung tesis PSI. TIF perlu memposisikan diri eksplisit: apa yang PSI tambahkan di luar slogan Wheeler yang sudah 30+ tahun ada tapi belum terformalisasi penuh? |
| Holographic principle & entanglement entropy, Ryu-Takayanagi (§21) | **Inti langsung — pembanding wajib** | Program "geometri dari entanglement" mengklaim persis yang PSI klaim: ruang emergent dari struktur informasi kuantum. Competitor/ally terkuat, sejajar dengan causal set di dosir-teori-graf |
| Entropi von Neumann & entanglement entropy (§13-14) | **Inti langsung** | Alat ukur standar kalau SIG punya definisi "informasi" pada node/subgraf. Tanpa entropi von Neumann eksplisit, klaim "graf informasi" berisiko dianggap graf biasa yang diberi nama "informasi" tanpa isi kuantitatif |
| ER=EPR (§23) | **Tinggi** | Sudah diflag di dua dosir sebelumnya (tensor network); di sini titik pusatnya — ER=EPR literally klaim "entanglement = geometri koneksi (wormhole)", versi kuantum dari yang PSI mungkin klaim di level graf klasik |
| Quantum error correction holografik (§16, 24) | **Tinggi** | Formalisme paling matang saat ini untuk "bagaimana informasi terenkode redundan sehingga geometri muncul" — jalur matematis paling siap pakai untuk memperkuat argumen dimensi spektral konvergen di tifpy |
| Information geometry, metrik Fisher-Rao (§10) | **Tinggi — jalur alternatif belum digali** | Rute berbeda untuk menurunkan struktur "jarak/geometri" dari data informasi murni (bukan lewat heat kernel graf). Berpotensi jadi argumen kedua yang independen memperkuat klaim emergence geometri PSI — sepertinya sekarang hanya bersandar satu jalur (spektral graf) |
| Entropi Bekenstein-Hawking (§20) | **Tinggi — benchmark wajib** | Teori yang mengklaim informasi sebagai fundamental biasanya dituntut menjelaskan/mereproduksi hukum entropi lubang hitam (S ∝ Area). Semacam "uji lulus minimum" komunitas fisika teoretis untuk proposal semacam PSI |
| Maximum entropy principle — Jaynes (§11) | **Sedang** | Kandidat prinsip variasional untuk menentukan "keadaan dasar" substrat SIG — melengkapi Perron-Frobenius yang sudah dipetakan di dosir-teori-graf (dua alat untuk masalah serupa: kestabilan/keunikan keadaan dasar) |
| Kompleksitas Kolmogorov / algorithmic information (§27-30) | **Sedang** | Formalisasi alternatif "isi informasi" tanpa probabilitas — berguna kalau PSI ingin argumen yang tidak bergantung pada interpretasi probabilistik mekanika kuantum |
| Shannon klasik (§1-7), coding theory | **Rendah untuk teori fisis** | Vocabulary dasar berguna untuk presisi terminologi, tapi bukan sumber novelty fisika |
| Magic states / LHC detection, QKD (§18-19) | **Rendah** | Eksperimental/aplikatif, tidak menyentuh klaim struktural TIF secara langsung |
| Information bottleneck, MDL, ML generalization (§31-34) | **Rendah untuk teori, tinggi untuk alat** | Relevan sebagai kerangka analisis kalau tifpy nanti dilatih/dioptimasi via ML, bukan bagian argumen fisika |

### Catatan Jujur (Utang Terbuka)

1. **Paling berisiko sekaligus paling bernilai:** dari tiga dosir yang ada, ini yang paling menuntut respons eksplisit — literatur pembanding di sini (Wheeler, Ryu-Takayanagi, ER=EPR) adalah klaim fisika saingan bernama besar, bukan alat netral. Tanpa argumen pembeda eksplisit "PSI beda dari it-from-bit/holografi karena X", pembaca yang paham lanskap ini akan langsung bertanya kenapa bukan pakai salah satu dari itu saja.
2. **Paling mendesak digali:** information geometry (metrik Fisher-Rao) sebagai jalur kedua yang independen untuk menurunkan struktur geometris dari informasi murni — melengkapi jalur spektral graf/heat kernel yang sudah dipakai tifpy.
3. **Benchmark wajib yang belum disebut:** entropi Bekenstein-Hawking (S ∝ Area) — tolok ukur standar komunitas fisika teoretis untuk teori informasi-sebagai-fundamental.
4. **Peluang terbesar:** kalau argumen pembeda terhadap Wheeler/holografi berhasil dirumuskan tajam, dosir ini justru tempat PSI paling mudah "berbicara" dengan fisika teoretis arus utama, karena kosakatanya sudah dikenal luas.

---

*Dosir ini melengkapi dosir-teori-graf.md dan dosir-aljabar-linear.md. Dapat diperbarui saat PSI-SIG_Daftar_Utang_ToE.md, TEORI-IDRIS-FINAL.tex, atau artifacts_1_.zip diunggah ulang, untuk pencocokan baris-demi-baris terhadap Knill Math 19b.*
