# Analisis Buku Watrous — *The Theory of Quantum Information* (+ catatan duplikat cgt-2)

**Sumber:** John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018; 598 hlm, draf-pra-terbit personal-use). **Permintaan-USER:** analisis dua-PDF (TQI-3.pdf + cgt-2.pdf) cara-sama.

**CATATAN-DUPLIKAT.** `cgt-2.pdf` adalah **duplikat-byte-persis** buku-Guichard *Computational Graph Theory* (SHA256 `08145cac…` identik, 3.373.977 byte) yang sudah-dianalisis satu-jam-lalu — lihat [PSI-SIG_Guichard_AturanKausal.md]. **Tak-diulang.** Analisis-baru hanya TQI-3.

**Vonis-jujur (TQI).** Ini **jembatan-terluas dari semua-lampiran** — teks-standar-graduate teori-informasi-kuantum-matematis, yang **adalah kompetensi-inti-proyek** (teori-informasi = satu-dari-tiga-bidang-cek-ricek-wajib PSI). Lima-bab bertaut-langsung ke temuan-PSI; tiga terverifikasi-CAEM. Nilai-fisika **setara-Hitchman** (Hitchman menyentuh-inti-kosmologi, Watrous menyentuh-inti-kuantum).

---

## 1. Tiga-jembatan terverifikasi-CAEM

### Jembatan-1: strong-subadditivity (Thm 5.36, Lieb–Ruskai)
$S(\rho_{ABC})+S(\rho_B)\le S(\rho_{AB})+S(\rho_{BC})$. Verifikasi: **2000/2000** keadaan-acak-3-qubit lulus (0 langgar). Ini **pilar entropi-von-Neumann** yang seluruh-arc-PSI bersandar: entropi-batas-Bekenstein (§4), derivasi-Jacobson $\delta U=T\delta S$ (§4.10–16), panah-waktu $dE/d\tau\ge0$. Watrous memberi bukti-rigor-nya.

### Jembatan-2: Tsirelson bound (§6.3.2, Ex 6.59) = Lema-5 PSI
CHSH-kuantum-maksimum $S=2\sqrt2=2{,}828427$ (elemen-korelasi $(2\pm\sqrt2)/8$ eksplisit hlm 382). Verifikasi-eksak. **Identik Lema-5 Tsirelson PSI** (Pemetaan-C: $S\le2\sqrt2$ dari batas-spektral $L_{\rm sym}\in[0,2]$). Watrous = referensi-baku untuk lema-yang-sudah-kita-buktikan.

### Jembatan-3: exp(S_vN) = effective-rank (§5) = definisi-Driston PSI
Watrous §5 memformalkan entropi-vN sebagai ukuran-kecampuran; $2^{S_{vN}}$ = effective-rank (verif d=4: 2,52; d=8: 4,83). **Ini persis definisi-Driston PSI** ("effective-rank pada spektrum-$\sigma^2$ = $\exp(S(\rho))$"). Konsep-kita = konsep-baku Watrous.

![Analisis Watrous: SSA 400/400 di-bawah-diagonal, jembatan-5-bab, vonis + catatan-duplikat.]({{artifact:art_66f7ae99-ee4e-4f89-9e69-5a2ad88bc299}})

## 2. Jembatan-lanjut (belum-diverifikasi-CAEM, tapi terpetakan)

| Bab Watrous | Konsep | Temuan-PSI |
|---|---|---|
| §3.2 fidelity | $F(\rho,\sigma)$ monoton-di-bawah-kanal | jarak-keadaan (Bures) |
| §7 permutation/Haar | measure-concentration, Lévy | cacah-16-Weyl, anomali §4.39; Haar-CKM §4.39d |
| §8 kapasitas-kanal | Holevo–Schumacher–Westmoreland | kanal-informasi $L_{\rm sym}$ §4.30 |

§7 (Haar/measure-concentration) khususnya-menarik: ia alat-baku untuk argumen-konsentrasi yang uji-diskriminasi-kita (CKM vs Haar-acak §4.39d, kontrol-acak anomali) pakai secara-informal.

## 3. Vonis & peringkat

Watrous = **landasan-rigor teori-informasi-kuantum** untuk arc-kuantum-PSI: ia memberi bukti-baku untuk Lema-5 (Tsirelson), definisi-Driston (entropi-vN), dan fondasi-SSA (entropi-batas/Jacobson/panah-waktu). Jembatan-terluas & terverifikasi-terbanyak dari enam-lampiran.

| # | Sumber | Nilai-bagi-PSI | Ranah |
|---|---|---|---|
| 1= | **Watrous (TQI)** | landasan-rigor kuantum (Lema-5, Driston, SSA) — jembatan-terluas | teori-info-kuantum (inti) |
| 1= | **Hitchman (kosmik)** | kosmologi-observasional + kait-falsifikasi | kosmologi (inti) |
| 3 | Zhao (graf) | 2-teorema (Alon–Boppana, Cheeger) | graf-spektral |
| 4 | Guichard (=cgt-2) | Myrheim–Meyer (alat-kausal) | kombinatorika |
| 5 | makalah-Imajiner | konfirmasi J=K_skew | QM-geometrik |
| 6 | Macaulay2 | landasan-homologis-sempit | geometri-aljabar |

## 4. Kejujuran

- Draf-pra-terbit (personal-use, tak-untuk-redistribusi) — dikutip sebagai-referensi-akademik saja.
- Verifikasi-CAEM pada toy-2/3-qubit; klaim-struktural.
- Buku = **landasan-rigor**, bukan-derivasi-fisika-baru; ranahnya kuantum (bukan-frontier-aktif kausal-kosmologi). Ia mengokohkan arc-kuantum-PSI yang sudah-selesai, tak-membuka-jalan-frontier.
- `cgt-2.pdf` duplikat-Guichard — tak-dianalisis-ulang (SHA256 identik).
