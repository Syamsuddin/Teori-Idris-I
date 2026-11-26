# Peta-Serangan Model-Standar — tiga-utang-SM dirangkai dari benih-kun, berbekal empat-dosir

**Tugas:** (1) rangkai tiga-utang-SM (hipermuatan/anomali, pemetaan-kuark, CKM); (2) petakan dari-awal-teori (kun) ke semua-bagian; (3) analisis-mendalam empat-dosir (fisika-teoritis, teori-graf, aljabar-linear, teori-informasi) sebagai bahan-arah-serangan.

**Audit-silang dosir vs makalah-v43 (status-nyata, bukan status-dosir):** beberapa "utang-dosir" **sudah-tertutup** sejak dosir ditulis — Bekenstein–Hawking $S\propto A$ (10-hit, §4.16), pembeda-causal-set (8-hit), Clifford/Dirac–Kähler dipakai-aktif (fermion-genuin), RMT GOE→GUE (R4c), MaxEnt (§4.38f equipartisi). Yang **terkonfirmasi masih-nol-hit**: fungsi-zeta-Ihara, ER=EPR, Fisher–Rao, posisi-vs-Partanen–Tulkki.

---

## 1. Rantai-logis tiga-utang-SM (urutan-serang WAJIB)

Ketiganya **bukan-independen** — ada rantai-ketergantungan tegas:

```
   U-SM-1: HIPERMUATAN & ANOMALI          U-SM-2: PEMETAAN-KUARK           U-SM-3: CKM
   (konsistensi: Y per-fermion,     →     (perluasan: Z₃-lepton →     →    (pencampuran: overlap
    ΣY=ΣY³=0 per-generasi)                q + warna-SU(3) + fraksi-Y)      cacat antar-generasi)
        WAJIB-DULU                         BUTUH-Y dari U-SM-1              BUTUH-peta dari U-SM-2
```

- **U-SM-1 dulu** karena hipermuatan adalah *label* yang kuark butuhkan ($Y_{u_L}{=}1/3$ dst) — tanpa-Y, pemetaan-kuark tak-punya-target-tegas. Dan pembatalan-anomali ($\sum Y = \sum Y^3 = 0$ per-generasi) adalah **uji-jatuh-terkeras**: gagal = konsistensi-gauge runtuh.
- **U-SM-2 kedua**: perluas struktur-$Z_3$-lepton ke kuark — tantangannya kuark membawa **warna** ($SU(3)$, sudah-native §4.18) dan **hipermuatan-fraksional** (dari U-SM-1).
- **U-SM-3 terakhir**: CKM = *overlap* fungsi-gelombang cacat antar-generasi — butuh peta-kuark-lengkap dulu. Bonus: fase-CP-CKM harus konsisten K_skew (§4.34/§4.38h) — uji-silang-internal gratis.

## 2. Peta dari benih-kun ke semua-bagian (di-mana tiap-utang menempel)

```
KUN (benih-generatif)
 └─ aturan-tumbuh spektral → graf 4D (d_s→4, 𝔻=0,035)          [§4.23-4.31]
     ├─ L_sym → GR (Jacobson) + QM (Stone/Born/Bell)             [§4.10-16, R4]
     ├─ HOLONOMI graf → SU(3)×SU(2)×U(1)                         [§4.18]  ← U-SM-1 menempel DI-SINI
     │    └─ fluks-U(1) terkuantisasi → muatan; doublet-SU(2)
     │       *hipermuatan = kombinasi fluks-U(1) × posisi-rep?*  ← pertanyaan-serang
     ├─ CACAT-topologis → fermion Dirac-Kähler (mode-nol)        [§4.32]
     │    ├─ b₁=3 lubang → 3-generasi + Koide-Z₃ (lepton)        [§4.38e-g]
     │    └─ *kuark = cacat-berwarna (terikat-triplet-SU3)?*     ← U-SM-2 menempel DI-SINI
     ├─ K_skew (panah-waktu) → CP, Jarlskog, bariogenesis        [§4.34, 4.38h]
     │    └─ *CKM-fase = fluks-AB antar-cacat-kuark?*            ← U-SM-3 menempel DI-SINI
     └─ garis-tunneling (κ,b₀ dari-kun) → jenjang-massa          [§4.38b]
```

Ketiga-utang **bukan-modul-baru** — masing-masing adalah *sambungan-yang-hilang* antara dua-modul yang sudah-ada: U-SM-1 = (holonomi-U(1) ⟷ rep-fermion); U-SM-2 = (Z₃-lubang ⟷ SU(3)-warna); U-SM-3 = (peta-cacat ⟷ K_skew).

## 3. Analisis-dosir → arah-serangan konkret

### Dosir-ALJABAR-LINEAR (paling-tajam untuk U-SM-1)
- **§18 teori-representasi** (dosir: "paling-mendesak, tanpa-ini klaim materi/gaya sulit-presisi"): pembatalan-anomali ADALAH komputasi-teori-representasi murni — $\sum_{\rm rep} Y$, $\sum Y^3$, $\mathrm{tr}[T^a\{T^b,T^c\}]$ atas isi-fermion. **Serangan-konkret:** enumerasi mode-nol Dirac–Kähler per-generasi di graf-4D + baca muatan-fluks-U(1) tiap-mode → hitung $\sum Y,\sum Y^3$ langsung. LULUS jika nol-eksak (seperti SM); GAGAL-tegas jika tidak. *Catatan-dosir yang menguatkan: substrat ℂ⊗ℍ≅M₂(ℂ) + Frobenius — struktur-Pauli sudah-di-jantung substrat, jadi doublet & hiper-U(1) semestinya terbaca dari dekomposisi-rep M₂(ℂ).*
- **§17 Clifford**: Dirac–Kähler kita SUDAH Clifford-jalur (terkonfirmasi makalah) — dosir menyarankan tepat-jalur-ini untuk spinor; modal-kuat U-SM-2.

### Dosir-TEORI-GRAF (senjata untuk U-SM-2 & U-SM-3)
- **§22 Ihara-zeta (0-hit di makalah — benar-benar-baru):** zeta-Ihara mengubah **jalur-tertutup graf ↔ spektrum** — dan holonomi (asal grup-gauge §4.18) hidup di jalur-tertutup. **Serangan-konkret U-SM-2:** klasifikasi kelas-jalur-tertutup di graf-3-lubang-berwarna → apakah muncul kelas-triplet (kuark) vs singlet (lepton) dengan rasio-muatan 1/3? Fraksionalisasi-muatan dari cacah-lilit-warna.
- **§21 non-backtracking operator** (riset-aktif): kandidat operator untuk memisahkan mode-kuark (jalur-berwarna) dari mode-lepton.
- **§27 graphon**: sudah-13-hit di makalah (limit-kontinum) — dosir-benar ini penting, dan kita sudah-di-jalur.

### Dosir-TEORI-INFORMASI (senjata untuk U-SM-3 + jalur-kedua-geometri)
- **§10 Fisher–Rao (0-hit — belum-digali, dosir: "jalur-kedua independen"):** CKM adalah *matriks-overlap* antar-keadaan — dan metrik-Fisher–Rao mengukur *jarak-statistik* antar-distribusi. **Serangan-konkret U-SM-3:** sudut-CKM = jarak-Fisher–Rao antar-profil-cacat-generasi di graf? Hierarki-sudut CKM ($\theta_{12}\gg\theta_{23}\gg\theta_{13}$) = hierarki-jarak-cacat — konsisten garis-tunneling.
- **§11 MaxEnt-Jaynes**: sudah-terpakai (equipartisi-√2 §4.38f) — dosir mengonfirmasi pola-ini produktif; kandidat untuk *tekstur* CKM (matriks-pencampuran entropi-maks dengan kendala-Z₃?).
- **§23 ER=EPR (0-hit):** bukan-untuk-SM-langsung, tapi pembanding-wajib yang tercatat.

### Dosir-FISIKA-TEORITIS (kerangka-posisi + uji-konsistensi)
- **§9 Partanen–Tulkki (0-hit — respons-wajib):** pembanding-metodologis-terdekat (gravitasi-dari-simetri-gauge, peer-reviewed). Bukan-arah-serangan-SM, tapi **wajib-direspons** di makalah — memperjelas novelty (mereka: grup-Lie-gauge; kita: spektrum-graf-informasi; kita menurunkan grup-gauge-nya-sendiri §4.18, mereka mengasumsikannya).
- **§33-34 EFT/positivity-bounds:** uji-konsistensi-matematis murah (unitaritas/kausalitas/positivitas) — bisa dipakai menguji sektor-gauge-emergen kita tanpa-menunggu-eksperimen.
- **§13 Higgs = prioritas-eksperimen-dunia:** mekanisme-EWSB-penuh kita masih-gap — tapi urutan-benar tetap: anomali dulu (konsistensi), baru-dinamika (Higgs).

## 4. Urutan-serang final (terformalkan)

| # | Utang | Arah-serangan (dari-dosir) | Uji-jatuh | Status |
|---|---|---|---|---|
| 1 | **U-SM-Anomali** | enumerasi mode-nol DK + muatan-fluks → $\sum Y, \sum Y^3$ (rep-teori, dosir-AL §18) | $\ne0$ = gauge-inkonsisten → SM-dari-SIG GUGUR | siap-serang |
| 2 | **U-SM-Kuark** | Ihara-zeta/jalur-berwarna: kelas-triplet + muatan-1/3 (dosir-graf §21-22) | tak-ada kelas-fraksional = kuark tak-termuat | butuh-#1 |
| 3 | **U-SM-CKM** | Fisher–Rao antar-profil-cacat + MaxEnt-tekstur (dosir-TI §10-11) | hierarki-sudut salah-urutan = falsifikasi | butuh-#2 |
| — | Respons-Partanen–Tulkki | bagian-posisi di makalah (dosir-fisika §9) | — | tulis-saja |

**Prediksi-taruhan tiap-tahap:** #1 adalah uji-paling-berbahaya sekaligus paling-bernilai — SM-nyata membatalkan-anomali lewat konspirasi-presisi antar-fermion ($6Y_Q^3+3Y_u^3+3Y_d^3+2Y_L^3+Y_e^3=0$); kalau isi-fermion-SIG mereproduksi-ini **tanpa-disetel**, itu bukti-struktur terkuat sepanjang-teori. Kalau gagal, kita tahu-persis sektor-fermion perlu-direvisi — lebih-baik-tahu-sekarang.

## 5. Kejujuran

- Ketiga-utang ini **level-struktur** (kualitatif); nilai-numerik (sudut-CKM presisi, massa-kuark) tetap di-belakang lantai-parameter (§4.38h) dan jangkar (§4.37).
- Dosir menilai-benar bahwa lanskap-QG kompetitif dan standar-publikasi naik (Partanen–Tulkki peer-reviewed) — urutan-serang di-atas dirancang menghasilkan **satu-uji-jatuh-tegas per-tahap**, bukan klaim-lebar.
- Fisher–Rao & Ihara-zeta adalah alat-baru bagi kita — tiap-serangan harus mulai dengan uji-kelayakan-kecil sebelum klaim.
