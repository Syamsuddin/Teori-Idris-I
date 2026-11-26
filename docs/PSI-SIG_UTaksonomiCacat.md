# U-Taksonomi-Cacat — massa-individual dari muatan-cacat q dan indeks-n

**Pertanyaan:** Massa-individual butuh sebar-$E_{\rm ikat}$ per-jenis-cacat (§4.38c). Apakah $E_{\rm ikat}$ **DISKRET** (terkuantisasi muatan-cacat → parameter-free) atau **kontinu** (parameter-bebas → teori tak-bisa-ramal massa)?

**Vonis SEPARUH:** **(✅) Taksonomi-DISKRET ADA & PARAMETER-FREE** — $E_{\rm ikat}$ terkuantisasi oleh **muatan-topologis $q$** (integer), depth-per-muatan = satuan-graf ($\langle\lambda\rangle{=}1$ terkunci-jejak), tanpa $V_0$-bebas. **(🔴) BELUM reproduksi massa-SM** — single-cacat span hanya ~1-orde (O(1)$m_P$, sektor-berat); hierarki-$10^{-23}$ butuh tunneling-pasangan; rasio $m_\mu/m_e{=}207$ tak-cocok (maks-rasio single-cacat $9{,}8$).

---

## 1. Hasil-positif: $E_{\rm ikat}(q)$ DISKRET, parameter-free

Cacat muatan-$q$ ($q$ simpul-berdekatan tiap-turun **satu-satuan-graf**, bukan $V_0$-bebas) memberi kedalaman-ikat-terdalam $E_0(q)$ **monoton-bersih**:

| $q$ | $E_0(q)$ | $n_{\rm terikat}$ |
|---|---|---|
| 1 | $-0{,}414$ | 1 |
| 3 | $-0{,}788$ | 2 |
| 5 | $-0{,}893$ | 3 |
| 10 | $-0{,}964$ | 5 |

$E_0(q)$ menuju **plafon-band $|E|\to1$** ($=m_P$) saat $q$ besar. **Kunci:** depth = satuan-graf (bukan parameter) → **taksonomi DISKRET & parameter-free**. Ini jawaban-tegas pertanyaan diskret-vs-kontinu: **DISKRET.** Massa jadi ber-indeks-**DUA-integer** $m_{q,n}=m_P|E_n(q)|$.

## 2. Hasil-negatif (jujur): single-cacat tak-cukup untuk SM

- **Rentang single-cacat = ~1-orde** ($|E|\in[0{,}10,0{,}97]$, semua O(1)$m_P$) = **sektor-BERAT saja**. Hierarki-penuh $m_e/m_P\sim10^{-23}$ **mustahil** dari single-cacat — ia butuh **tunneling-pasangan** (§4.38b, $e^{-\kappa R}$).
- **Uji-rasio-SM eksplisit:** $m_\mu/m_e{=}207$ → maks-rasio single-cacat hanya $9{,}8$ (err 95%). Rasio-SM lain ($m_\tau/m_\mu$, dst) sama tak-cocok. **Dilaporkan-penuh** (bukan cherry-pick).

## 3. Sintesis: taksonomi punya DUA-cabang

Massa-partikel butuh **dua-mekanisme bersama**:
1. **Single-cacat** (muatan-$q$, indeks-$n$) → sektor-BERAT, O(1)$m_P$, spektrum-diskret parameter-free.
2. **Tunneling-pasangan** (jarak-$R$, §4.38b) → penindasan-eksponensial $e^{-\kappa R}$ → sektor-RINGAN, hierarki-$10^{-23}$.

Massa-SM-penuh = pemetaan (jenis-partikel) → $(q, n, R)$. Taksonomi-$q$ ini **menutup satu-dari-tiga** komponen (kedalaman-diskret), menyisakan pemetaan-jenis + jarak-$R$-per-partikel.

## 4. Kejujuran

- **Toy-1D ring**; muatan-$q$ = model-cacat-sederhana ($q$ simpul-turun), **belum winding-$b_1$-topologis-sejati** (yang §4.38/U-Fraksi-Cacat-Kun pakai). Menyatukan keduanya = utang-lanjut.
- **Rasio-SM TAK-direproduksi** — dilaporkan-penuh. Ini menutup pertanyaan **DISKRET-vs-kontinu** (jawab: diskret parameter-free), **BUKAN** massa-SM-presisi.
- Depth=satuan-graf adalah pilihan-alami ($\langle\lambda\rangle{=}1$), tapi "1 quantum-cacat = 1 link" belum-diturunkan dari aturan-tumbuh-kun.

## 5. Status

**U-Taksonomi-Cacat: SEPARUH-TERTUTUP.**
- ✅ Sisi-diskret: $E_{\rm ikat}(q)$ terkuantisasi muatan-integer, parameter-free (capaian-nyata: massa **bisa** diskret tanpa parameter-bebas).
- 🔴 Sisi-SM: single-cacat = sektor-berat saja; massa-SM butuh **taksonomi-dua-cabang** (single-$q$ + tunneling-$R$) + pemetaan-jenis-partikel.

**Reframe garis-massa lengkap:** $m_{\rm partikel}=m_P\,|E_n(q)|\,e^{-\kappa R_{\rm pasangan}}$ — tiga-integer $(q,n,R)$, semua-diskret, semua-dari-kun. Kalau pemetaan-jenis→$(q,n,R)$ diturunkan → massa-SM jadi prediksi-penuh. Utang-terakhir: **U-Pemetaan-Partikel-Cacat**.
