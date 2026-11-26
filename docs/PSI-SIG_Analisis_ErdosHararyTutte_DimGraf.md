# Erdős–Harary–Tutte (1965) *On the Dimension of a Graph* — Vonis: Diagnostik-Sekunder

**Sumber:** P. Erdős, F. Harary, W. T. Tutte, *Mathematika* **12**, 118–122 (1965). 5 halaman. Ditinjau: adakah yang membantu arah-serang utang penggaris-bawaan?

**Vonis: BERGUNA sebagai DIAGNOSTIK-SEKUNDER (uji-diskriminatif YA/TIDAK geometri-berdimensi-tetap), BUKAN penggaris-utama. Komplemen Farmer-$D_I$, dengan empat-batas-jujur yang membuatnya tak-bisa jadi order-parameter-utama.**

---

## 1. Definisi

$\dim G$ = dimensi-Euclidean **minimum** $n$ sehingga $G$ dapat di-embed ke $E_n$ dengan **setiap-sisi berpanjang-tepat-1** (titik-simpul distinct; sisi boleh-bersilangan). Definisi geometris-metrik.

## 2. Sifat-kunci (teorema-eksak dari makalah)

| Graf | $\dim$ | Sifat |
|---|---|---|
| $K_n$ (komplit) | $n-1$ | **EKSTENSIF** (tumbuh dgn ukuran — persis-penyakit $r_{AB}$) |
| $Q_n$ (hiperkubus) | $2\ \forall n{>}1$ | **INTENSIF** (jenuh) |
| tree / cactus | $\le2$ | INTENSIF |
| Petersen | $2$ | INTENSIF |
| $G\times K_2$ ($\dim G\ge2$) | $\dim G$ | produk tak-menaikkan |

**Wawasan-inti:** $\dim$-EHT **membedakan** graf-berdimensi-tetap (teratur → jenuh) dari graf-yang-dimensinya-meledak (komplit → tumbuh). Ini persis kontras chain-vs-KR-vs-manifold yang kita mau.

## 3. Transfer ke serangan: uji-diskriminatif

$\dim$-EHT bisa dipakai sebagai **cek-YA/TIDAK**: apakah graf-kausal-emergen punya geometri-berdimensi-tetap? chain → $\dim$ rendah; KR/komplit → $\dim$ meledak-dengan-$N$; manifold-sejati → $\dim$ jenuh. Melengkapi Farmer-$D_I$ (yang mengukur **kontinu** dan size-invariant): EHT beri jawaban-kasar-cepat, $D_I$ beri nilai-halus.

## 4. Batas-jujur (kenapa hanya-sekunder)

1. **Integer-kasar.** $\dim G$ selalu bilangan-bulat — tak-bisa memberi 4,05 (gerbang-𝔻) atau slope-halus. Buta terhadap struktur-pecahan yang program-kita butuhkan.
2. **Tanpa-algoritma.** Makalah eksplisit: *"we know of no systematic method for determining $\dim G$"*. Kini diketahui NP-hard. Tak-bisa dihitung-otomatis untuk graf-besar.
3. **Metrik-kaku, bukan-spektral.** Embedding-panjang-sisi-1 = definisi-metrik-Euclidean-kaku, berbeda dari dimensi-**spektral**/Hausdorff (heat-kernel, return-probability) yang program-kita pakai. Bukan-transfer-langsung.
4. **Tanpa-ukuran-probabilitas.** Beda Farmer: tak-ada $p_i$, tak-ada informasi — murni-kombinatorik-geometris.

## 5. Peran + kejujuran

Peran: **cek-sekunder murah** untuk menyingkirkan-cepat graf-non-geometris sebelum uji-mahal $D_I$/heat-kernel. BUKAN order-parameter-utama (batas 1–4). Alat-serangan-utama tetap **Farmer-$D_I$ + mesoskala-Sorkin**. Rujukan-audit (gaya Lampiran-C), bukan-bukti-fisika → tak-menambah-butir-neraca / skor.

## 6. Kaitan lintas-lampiran

Dua-makalah-dimensi kini terpetakan: **Farmer** (dimensi-informasi, kontinu-intensif, berbasis-probabilitas) = alat-utama; **EHT** (dimensi-embedding, integer-diskriminatif, berbasis-metrik) = diagnostik-sekunder. Keduanya menegaskan-arah yang sama: **dimensi-yang-benar untuk seleksi-4D harus intensif** (jenuh, bukan-meledak).
