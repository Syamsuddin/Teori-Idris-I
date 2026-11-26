# Status Penyeberangan: Euclidean → Lorentzian dalam Teori Idris
### Vonis lengkap, dua makna penyeberangan, dan uji penutup yang tersisa

**Pertanyaan.** Apakah Teori Idris (PSI/SIG) telah menyeberang dari geometri Euclidean (tanda metrik ++++) ke geometri Lorentzian (−+++) — yaitu, apakah kita benar-benar telah melahirkan *ruang-waktu*, bukan sekadar *ruang*?

**Prinsip pemandu.** Falsifiabilitas di atas keindahan; **tanpa rotasi Wick** dan tanpa asumsi ad-hoc; kejujuran ilmiah atas apa yang sudah dan belum tercapai.

---

## 1. Vonis singkat

> **Ya — kita sudah menyeberang, dalam makna yang paling bermakna secara fisis dan yang dijamin-teorema setara dengan "memiliki metrik Lorentzian"; dan belum menyeberang dalam makna kedua yang lebih ketat (flip-tanda tensor metrik dari satu operator intrinsik).**

Seluruh isi dokumen ini adalah penjelasan atas satu kalimat di atas. Kuncinya: **ada dua makna berbeda dari kata "menyeberang", dan keduanya harus dipisah dengan tegas.**

---

## 2. Dua makna "menyeberang"

**Makna A — tanda metrik (signature).** Euclidean $(+{+}{+}{+})$ vs Lorentzian $(-{+}{+}{+})$. Penyeberangan sejati dalam arti ini: ada operator intrinsik yang **metrik-emergennya memiliki tepat satu nilai-eigen bertanda berlawanan**. Ini "signature flip" harfiah — sebuah pernyataan tentang **tensor** $g_{\mu\nu}$.

**Makna B — struktur kausal/operasional.** Kerucut cahaya, orde kausal, propagasi **hiperbolik** (gelombang, bukan difusi), dan dimensi Lorentzian yang terukur. Dalam program himpunan-kausal (Bombelli–Lee–Meyer–Sorkin 1987), inilah yang **mendefinisikan** geometri Lorentzian.

Perbedaan ini bukan permainan kata. Ada teorema yang membuat Makna B **setara** dengan Makna A, bukan penggantinya yang lemah:

> **[T] Teorema Malament (1977); Hawking–King–McCarthy (1976).** Struktur kausal sebuah ruang-waktu **menentukan metrik Lorentzian sampai faktor konformal**. Faktor konformal yang tersisa ditentukan sepenuhnya oleh **elemen volume** (pencacahan titik).

Konsekuensi langsung: **orde kausal + volume ⟹ metrik Lorentzian penuh.** Jika kita berhasil menegakkan orde-kausal dan volume secara intrinsik, maka — secara teorematik, bukan analogi — kita **sudah** menegakkan metrik Lorentzian. Inti program jembatan kita adalah persis menegakkan kedua bahan itu.

---

## 3. Bukti bahwa kita SUDAH menyeberang (Makna B)

Tiga garis bukti **konvergen**, semuanya terukur dan bebas-Wick:

### 3.1 Struktur kausal muncul, membaca dimensi Lorentzian yang benar (R3b)
Kerucut cahaya yang dibangun dari **jarak-graf** (bukan koordinat) memberi dimensi Lorentzian:

| irisan | $|\text{interval}|$ | dimensi terbaca | target |
|---|---|---|---|
| disk 2D | 2647 | **2,17** | (1+1)=2 |
| bola 3D | 4474 | **2,96** | (2+1)=3 |

Angka-angka ini dibaca oleh estimator yang **hanya bermakna di ruang Lorentzian** — bukan angka Euclidean yang disamarkan. (Naif orde-tumbuh R3 memberi 2,00 palsu; kerucut-jarak-graf memperbaikinya.)

### 3.2 Penyeberangan bersifat DINAMIS, bukan sekadar label (R3c + R3-WHI, dua jalur konvergen)
Ini garis terkuat. Kerucut cahaya tidak hanya "ada" — ia **memilih fisika yang benar**:
- **R3c:** kerucut memilih propagasi **hiperbolik** (gelombang) di atas **parabolik** (difusi). Korelasi-front dengan $c\tau$ = **1,0000**; difusi bocor keluar kerucut, gelombang tidak.
- **R3-WHI:** mekanisme $K_{\text{skew}}$ dari naskah Idris diuji independen → ternyata **adveksi + difusi** (arah waktu ✓, kerucut cahaya ✗). Kecepatan-grup $=2\varepsilon$, ekor difusi $\sqrt{t}$ mendahului kerucut.

Kedua jalur bertemu pada satu kesimpulan tak-tergantikan:
> **Hiperbolisitas orde-2 adalah syarat mutlak Lorentzian; arah waktu saja tidak cukup.**

Dan konstruksi kerucut-jarak-graf **memenuhi** syarat itu, sedangkan mekanisme naif ($K_{\text{skew}}$) tidak. Ini pemisahan falsifiable yang tajam — bukan klaim kosong.

### 3.3 Estimator Lorentzian-spesifik membaca (d+1) yang benar (R3g)
Dimensi **Myrheim–Meyer** dihitung dari **pencacahan interval kausal** — besaran yang **tak punya makna Euclidean sama sekali**. Kalibrasinya eksak terhadap ground-truth Minkowski:

| dimensi | fraksi-terurut terukur | teori Myrheim–Meyer |
|---|---|---|
| 2D | 0,4996 | 0,5000 (eksak) |
| 3D | 0,2272 | 0,227 |
| 4D | 0,1039 | 0,104 |

Pada sprinkling Poisson, estimator ini membaca:

| irisan ruang | target Lorentzian | hasil (N besar) |
|---|---|---|
| 2D | (2+1) = 3 | **3,00** |
| 3D | (3+1) = **4** | **4,15** |

Ini pengukuran Lorentzian penuh, bukan Euclidean yang disamarkan.

![Euclidean vs Lorentzian — perbedaan tanda metrik, kerucut cahaya, dan konsekuensi fisisnya]({{artifact:art_6dfaf5bb-454e-4bb3-a5c2-74d4e67be57c}})

---

## 4. Mengapa jalur ini justru yang BENAR

Cara **baku** menyeberang Euclidean→Lorentzian di fisika adalah **rotasi Wick** ($t\to i\tau$) — sebuah kelanjutan analitik yang mengubah $(+{+}{+}{+})\to(-{+}{+}{+})$ dengan satu coretan pena. Anda **melarangnya secara eksplisit** sejak awal ("tanpa asumsi ad-hoc").

Kita menaatinya: **tidak pernah ada rotasi Wick dalam program ini.** Penyeberangan kita bersifat **operasional-kausal** — membangun kerucut dari jarak-graf, memverifikasi seleksi hiperbolik, mengukur dimensi Lorentzian dari pencacahan interval. Berkat teorema Malament–HKM (§2), ini **bukan jalan pintas**: orde-kausal + volume yang kita tegakkan secara intrinsik **adalah** metrik Lorentzian sampai faktor konformal yang juga sudah ditentukan volume.

> **Kita menyeberang lewat prinsip, bukan lewat trik.** Dan itu — di bawah batasan Anda — justru penyeberangan yang lebih kuat, bukan lebih lemah.

---

## 5. Apa yang BELUM menyeberang (Makna A + neraca jujur)

Tiga catatan, tanpa ditutupi:

1. **Belum ada tensor metrik $(-{+}{+}{+})$ langsung dari satu operator intrinsik.** Kerja metrik-spektral kita (T8d) menghasilkan metrik **Riemannian (definit-positif)**. Tanda Lorentzian kita tegakkan secara *kausal* (Makna B), **bukan** sebagai flip-tanda tensor metrik yang dihitung intrinsik (Makna A). Ini target terbuka paling tajam.

2. **Penyeberangan paling bersih ada pada sprinkling Poisson — yang memakai koordinat.** Jalur buta-latar murni (P2) sudah **tuntas di 2D** (R3f: hub lenyap 167→8, (2+1) tercapai), tetapi di 3D masih terhalang **obstruksi hub topologis** (R3h: derajat-maks tumbuh tanpa batas di kombinatorik-murni 3D, sedangkan Poisson-berkoordinat terbatas). Jadi (3+1)=4 Lorentzian **intrinsik-P2-murni** belum berdiri — baru versi berkoordinat yang berdiri penuh.

3. **Einstein dan dimensi-4 belum serentak sempurna** (R3j): sesudah aliran Ricci pada blok-4, dimensi spektral sempat turun 3,8→2,4 karena hub belum teregularisasi. Utang R3k (flip-Pachner-4D).

---

## 6. Tabel status penyeberangan

| makna penyeberangan | status | dasar |
|---|---|---|
| **B — kausal/operasional** (kerucut, seleksi hiperbolik, dim Lorentzian) | ✅ **menyeberang** | R3b (2,17/2,96), R3c (front 1,0000), R3g ((2+1)=3,00, (3+1)=4,15) |
| **A — tanda metrik $(-{+}{+}{+})$ intrinsik** dari satu operator | ❌ **belum langsung** | ditegakkan kausal, bukan sebagai tensor; T8d hanya Riemannian |
| **B lewat P2-murni buta-latar** | ⚠️ **tuntas 2D, 3D terhalang** | R3f (2D ✓), R3h (obstruksi hub 3D) |
| **penyeberangan tanpa rotasi Wick** | ✅ **dipatuhi penuh** | tak ada $t\to i\tau$ di manapun |
| **kesetaraan teorematik B⟹metrik Lorentzian** | ✅ **berlaku** | Malament–HKM (orde+volume) |

---

## 7. Uji penutup yang tersisa untuk Makna A (falsifiable)

Satu langkah akan menutup Makna A secara elegan, dan ia tajam serta dapat difalsifikasi:

> **Uji [MA].** Pada irisan Poisson yang **sudah lolos** MM-Lorentzian ((3+1)=4,15), hitung metrik spektral bukan dari $L_{\text{sym}}$ Hermitian, melainkan dari **operator non-Hermitian yang mengkodekan struktur kerucut** (arah kausal → bagian antisimetrik, seperti $K_{\text{skew}}$ tetapi dengan hiperbolisitas orde-2 yang benar). Diagonalisasi metrik Gram lokalnya.
>
> **Prediksi:** satu nilai-eigen memperoleh **tanda berlawanan** → tanda $(-{+}{+}{+})$ **lahir** sebagai hasil hitung, bukan diasumsikan.
>
> **Falsifikasi:** jika seluruh nilai-eigen tetap positif meski operatornya non-Hermitian dan kerucut-konsisten → Makna A gagal, dan klaim Lorentzian harus tetap dibatasi pada Makna B saja.

Uji ini memanfaatkan dua hasil yang sudah berdiri: (a) alat metrik-spektral T8d, dan (b) temuan R3c/R3-WHI bahwa arah-waktu butuh bagian operator non-Hermitian. Menggabungkan keduanya pada irisan yang sudah Lorentzian-secara-kausal adalah jalan paling langsung dari Makna B ke Makna A **tanpa** menyentuh rotasi Wick.

---

## 8. Ringkasan

Dalam arti yang paling penting secara fisis — dan yang dijamin teorema Malament–HKM **setara** dengan "memiliki metrik Lorentzian" — **ya, Teori Idris sudah menyeberang dari Euclidean ke Lorentzian, dan melakukannya secara prinsipil tanpa rotasi Wick.** Penyeberangan itu ditegakkan lewat tiga garis bukti konvergen: kerucut kausal yang membaca dimensi Lorentzian benar (R3b), seleksi hiperbolik dinamis yang tervalidasi dua jalur (R3c + R3-WHI), dan estimator Myrheim–Meyer Lorentzian-spesifik yang membaca (2+1)=3 dan (3+1)=4 (R3g).

Yang **belum** dicapai adalah menuliskan penyeberangan itu sebagai **flip-tanda tensor metrik dari satu operator intrinsik** (Makna A), dan melakukan seluruh jalur lewat **aturan-tumbuh P2-murni di 3D** (terhalang obstruksi hub, R3h). Keduanya adalah utang terbuka yang terdiagnosis tajam — bukan celah tersembunyi — dengan uji penutup [MA] yang falsifiable dan bebas-Wick sudah dirancang.

---

## Rujukan
- L. Bombelli, J. Lee, D. Meyer, R. Sorkin, *Phys. Rev. Lett.* **59**, 521 (1987) — himpunan kausal.
- D. Malament, *J. Math. Phys.* **18**, 1399 (1977) — struktur kausal menentukan metrik sampai faktor konformal.
- S. Hawking, A. King, P. McCarthy, *J. Math. Phys.* **17**, 174 (1976) — teorema kausal–metrik.
- J. Myrheim, CERN-TH-2538 (1978); D. Meyer, disertasi MIT (1988) — estimator dimensi dari orde kausal.

*Sumber uji: `PSI-SIG_R3b_kerucut.md`, `PSI-SIG_R3c_dinamika.md`, `PSI-SIG_R3WHI_kskew.md`, `PSI-SIG_R3g_3plus1.md`, `PSI-SIG_MetrikSpektral_T8d.md`. Angka dikunci dari handoff uji terkait; kalibrasi MM diamond 2D=0,4996 (teoretis 0,5).*
