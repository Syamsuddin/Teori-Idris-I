# Analisis Buku Herstein — *Abstract Algebra* (3rd ed.)

**Sumber:** I.N. Herstein, *Abstract Algebra* (3rd ed., Prentice Hall; ~250 hlm). **Permintaan-USER:** cek cara-sama seperti lampiran-sebelumnya.

**Vonis-jujur.** Herstein = teks-aljabar-abstrak-S1/S2 diskret (grup, ring, field, grup-simetrik, field-hingga). Ranahnya **tumpang-tindih-besar dengan buku-Judson** yang sudah-dianalisis — sehingga untuk keperluan-PSI, **Herstein ⊂ Judson**. Nilainya **tertipis** (bersama Macaulay2): ia mengokohkan-fondasi-aljabar-baku, bukan-alat-frontier dan bukan-arah-baru.

---

## 1. Jembatan terverifikasi-CAEM

### Field-hingga GF(p^n) (§6.2–6.4)
Herstein membangun field-hingga (eksistensi + keunikan). Verifikasi: $GF(4)=\mathbb F_2[x]/(x^2{+}x{+}1)$ punya grup-perkalian $\{1,a,a^2\}$ **siklik-$\mathbb Z_3$** ($a^3=1$). **Relevan-PSI:** struktur-$\mathbb Z_3$ ini = struktur **Koide** (§4.38f, fase-holonomi-3-lubang $C_3$); dan karakteristik-$p$ field ↔ Burnside-$q$-state pada torus (arc-Burnside). Field-hingga = substrat-aljabar-diskret-baku yang PSI berdiri di-atasnya.

### Sylow + grup-simetrik (§2.11, §3)
Teorema-Sylow (grup-$p$), grup-abelian-hingga (§2.10), dan grup-simetrik $S_n$ (§3, dekomposisi-siklus, permutasi-genap/ganjil) = **konteks** untuk Lema-7 (Fadell–Neuwirth/anyon, $S_n$-statistik) dan Lema-8 (orbit-stabilizer).

## 2. Tumpang-tindih dengan Judson (⊂)

Herstein §2.11 Sylow + §2.10 Finite-Abelian + §3 Symmetric-Group + §6 Finite-Fields = **subset-besar** dari Judson, yang sudah-memberi lebih: **Burnside Counting Thm 14.3** (cacah-konfigurasi modulo-simetri — alat-CDT), **Orbit-Stabilizer 14.1 = Lema-8**, Fund-Thm-Finite-Abelian, kelas-konjugasi-$S_n$=partisi. **Herstein tak-punya Burnside-counting eksplisit** → untuk keperluan-PSI, ia terkandung-dalam Judson.

## 3. Yang unik (tapi resonansi-lemah): konstruktibilitas §5.5

Herstein Thm 5.5.2: bilangan $a$ konstruktibel (straight-edge+compass) $\iff [\mathbb Q(a):\mathbb Q]=$ pangkat-2. Konsekuensi: duplikasi-kubus ($x^3-2$) dan trisexi-sudut ($c^3-3c-1$) **mustahil** (derajat-3 bukan-pangkat-2). **Resonansi-lemah-PSI:** "hanya-pangkat-2-terkonstruksi" ↔ struktur-biner/qubit? Ini **spekulatif** — tak-ada-kaitan-langsung ke $L_{\rm sym}$ atau dimensi-4D. **Ditandai sebagai konteks, bukan-jembatan.**

![Analisis Herstein: GF(4)*=ℤ₃ (Koide), Herstein⊂Judson, vonis nilai-tertipis.]({{artifact:art_11f09837-d7da-41cc-aa48-5c50ee72de21}})

## 4. Vonis & peringkat (delapan-lampiran, tujuh-unik)

| # | Sumber | Nilai-bagi-PSI |
|---|---|---|
| 1= | Watrous / Hitchman | menyentuh-inti (kuantum / kosmologi + kait-uji) |
| 3 | Zhao | dua-teorema (Alon–Boppana, Cheeger) |
| 4 | Guichard (=cgt-2) | alat-frontier (Myrheim–Meyer) |
| 5 | makalah-Imajiner | konfirmasi-arah $J=K_{\rm skew}$ |
| 6= | Macaulay2 | landasan-homologis-sempit |
| 6= | **Herstein** | **landasan-aljabar-baku (⊂ Judson) — field-hingga, GF(4)*=ℤ₃** |

Herstein bergabung dengan Macaulay2 di **nilai-tertipis**: konfirmasi-fondasi-baku, bukan-pembuka-jalan. Nilai-nyata: field-hingga-diskret + $GF(4)^*=\mathbb Z_3$ memperkuat-kepercayaan pada struktur-Koide (§4.38f).

## 5. Kejujuran

- Teks-S1/S2 (bukan-riset-frontier); nilai = konfirmasi-fondasi, bukan-dukungan-ToE-langsung.
- Verifikasi-CAEM pada $GF(4)$ toy; klaim-struktural.
- Konstruktibilitas-resonansi jujur-ditandai **spekulatif** — tak-diklaim sebagai-jembatan.
- Tumpang-tindih-Judson berarti Herstein **tak-menambah-alat-baru** — ia redundan-terhadap analisis-Judson yang sudah-ada (`docs/PSI-SIG_Temuan_AbstractAlgebra.md`).
