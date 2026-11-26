# Araiza & Leditzky (2022) *Basics of Finite-Dimensional Quantum Information Theory* — Vonis: Jembatan-Sempit

**Sumber:** R. Araiza & F. Leditzky, catatan-kuliah, Dept. Mathematics & IQUIST, UIUC, Spring 2022. 32 halaman. Ditinjau: adakah yang membantu arah-serang utang penggaris-bawaan?

**Vonis: JEMBATAN-SEMPIT. Catatan-kuliah bersih dan benar, tapi (a) tumpang-tindih pilar-kuantum yang SUDAH dimiliki dari Watrous (yang lebih-lengkap), dan (b) TIDAK menyentuh utang-penggaris-intensif. Nilai-unik tunggal: SDP sebagai alat-optimasi-terkendala, berguna KELAK bukan-sekarang.**

---

## 1. Isi (dari outline + halaman-inti)

Empat-bab: (1) produk-tensor + jejak-parsial + transpos-parsial; (2) keadaan-kuantum murni/campuran, sistem-komposit, entanglement, purifikasi; (3) kanal-kuantum (Choi/Kraus/Stinespring, entanglement-breaking, PPT, kovarian); (4) metode-optimasi (ketaksamaan-operator, LP, **SDP**). Standar-graduate, matematis-rapi.

## 2. Kenapa hanya jembatan-sempit

**(a) Tumpang-tindih pilar-lama.** Materi teori-info-kuantum di sini (produk-tensor, Choi, PPT, purifikasi) adalah bagian-inti yang **sudah dijembatani lebih-lengkap oleh Watrous** *The Theory of Quantum Information* (598 hlm) — yang memberi SSA (Lieb–Ruskai), Tsirelson $2\sqrt2$, dan $\exp(S_{vN})$=effective-rank. Yang penting: Araiza–Leditzky **berhenti sebelum entropi** — grep seluruh-teks: **nol** 'entropy'/'von Neumann', nol 'entanglement measure', nol 'data-processing'. Jadi pilar-entropi yang seluruh-arc-PSI bersandar TIDAK ada di sini. Tak-menambah apa-pun di atas Watrous.

**(b) Tak-menyentuh utang-kita.** Utang aktif = penggaris-bawaan **intensif/size-invariant** (§4.40e). Dokumen-ini tentang struktur-teori-info-kuantum dimensi-**hingga-tetap** — tak-ada konsep dimensi-emergen, skala-resolusi, atau kuantitas-intensif-vs-ekstensif. Ortogonal terhadap serangan.

## 3. Nilai-unik tunggal: SDP/POVM (kelak, bukan-sekarang)

Bab-4 memperkenalkan **program-semidefinit (SDP)**: banyak-tugas-info-kuantum → SDP → solusi-optimasi. Contoh: diskriminasi-keadaan $p_{succ}=\max_{E\,POVM}\sum_i p_i\,\mathrm{tr}(E_i\rho_i)$ dengan kendala $E_i\ge0$, $\sum E_i=1$; dualitas-kuat LP→SDP. **Potensi-transfer:** bila kelak order-parameter-serangan perlu dioptimasi di-bawah-kendala-PSD (mis. mencari ukuran-$p_i$ optimal untuk $D_I^{\rm graf}$, atau kopling yang memenuhi kendala-positivitas), SDP adalah kerangka-baku. Tapi ini **spekulatif** — belum-ada kebutuhan-konkret di serangan-saat-ini.

## 4. Batas-jujur

- Menilai berdasar-ISI: dokumen **benar dan berkualitas** — vonis-sempit bukan-kritik-kualitas, melainkan **tumpang-tindih + ketaksesuaian-topik** dengan kebutuhan-serangan.
- Tidak mengarang-relevansi: SDP dicatat sebagai **potensi-kelak**, bukan alat-yang-dipakai-sekarang.
- Rujukan-audit (gaya Lampiran-C), bukan bukti-fisika-PSI → tak-menambah-butir-neraca / skor / falsifikasi.

## 5. Kesimpulan

Dari tiga-PDF terakhir: **Farmer = langsung-membantu** (dimensi-informasi intensif), **Khumalo = nihil** (prosa-filosofis), **Araiza–Leditzky = jembatan-sempit** (SDP kelak; sisanya tumpang-tindih Watrous). Untuk serangan penggaris-bawaan, alat-yang-dipakai tetap **Farmer $D_I$ + mesoskala-Sorkin**; Araiza–Leditzky disimpan sebagai **rujukan-SDP** bila optimasi-terkendala dibutuhkan di-tahap-implementasi.
