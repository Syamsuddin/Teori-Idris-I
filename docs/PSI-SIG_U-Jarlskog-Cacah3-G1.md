# U-Jarlskog (G-1): Cacah-Generasi-3 sebagai Anak Panah-Waktu

**Uji rute-G1 dari dokumen-terobosan eksternal, dinaikkan ke substrat-SIG asli · Metodologi CAEM**
*Prinsip: falsifiabilitas — memisahkan "diizinkan" (terbukti) dari "dipaksa" (gate-terbuka), tanpa memoles*

---

## 0. Ringkasan

Rute-G1 mengusulkan: cacah-generasi-3 bukan misteri-geometrik melainkan konsekuensi **panah-waktu**. Rantai-logikanya: panah-waktu ada (teorema-Driston) → satu-satunya sumber-kompleksitas adalah K_skew → pelanggaran-CP generik → teorema Kobayashi–Maskawa menuntut n≥3. Uji-toy eksternal (24×24, gradien-tangan) sudah lolos. **Di sini saya menaikkannya ke substrat-SIG asli** dan menguji prinsip-keharusan.

**Hasil dua-tingkat, dilaporkan jujur:**
1. **"Panah-waktu MENGIZINKAN CP → butuh ≥3 generasi": TERBUKTI KOKOH** pada substrat-asli.
2. **"Panah-waktu MEMAKSA J≠0 (keharusan)": SEPARUH** — bentuk-lemah (J=0 = ukuran-nol) terbukti; hukum-fluks eksplisit gagal; keharusan-via-entropi belum diuji.

---

## 1. Kenaikan-kelas dari toy ke substrat-asli

| Aspek | Toy eksternal (jarlskog_toy.py) | Uji-ini (substrat-asli) |
|---|---|---|
| Latar | kisi 24×24 buatan | **4-torus berfoliasi L=6** (`spatial_3torus`+`cdt_stack_4d_slice`), N=1296, derajat-seragam 30 |
| K_skew | gradien-tangan `iε·x/24` di tepi-y | **lahir dari arah-waktu foliasi asli** (tvec): sisi maju-waktu +iε, mundur −iε |
| Basis-generasi | 3 sumur buatan | sumur-cacat pada waktu-berbeda di substrat-CDT |
| M_eff | Schur menembus-bulk | **Schur menembus-bulk yang sama** (setia) |

K_skew asli terverifikasi sehat: Hermitian-eksak (err 0), imajiner-murni luar-diagonal, diagonal-nol, 53% sisi bersifat-waktu.

## 2. Empat uji-fisika — LOLOS pada substrat-asli

![Uji Jarlskog pada substrat-SIG asli]({{artifact:art_20acf111-de6a-45ea-8cad-d5a055b3d656}})

1. **Teorema Kobayashi–Maskawa (n≤2 → J=0):** n=2 memberi J ~ 10⁻¹⁹–10⁻²⁰ pada **0 dari 60** konfigurasi-acak > ambang. Teorema dihormati mutlak.
2. **Genericity (n=3 → J≠0):** n=3 memberi J≠0 pada **60 dari 60** konfigurasi-acak (median |J|=1,8×10⁻⁷). Bukan fine-tuned.
3. **Kontrol ε=0:** tanpa kopling-panah, J=0 eksak — tanpa panah-waktu tidak ada CP.
4. **Keganjilan (syarat-CP):** J(+ε) = −J(−ε) pada **12 dari 12** konfigurasi ber-J-taknol. CP-violation berbalik-tanda di bawah pembalikan-panah, persis sifat-fisis yang dituntut.

**Temuan-mekanistik penting (bukan bug):** K_skew **homogen** (panah-seragam) memberi J=0 bahkan untuk n=3 — karena panah-seragam adalah *pure gauge* (dapat dihapus redefinisi-fase). J≠0 memerlukan **inhomogenitas** arah-panah (curl-ruang), yang di Teori Idris dipasok Var_lok (§4.24). Ini mereproduksi kaidah-inti toy pada substrat-asli.

## 3. Prinsip-keharusan: status jujur

Pertanyaan yang mengubah "diizinkan" → "dipaksa": apakah panah-waktu **mengharuskan** J≠0?

**Bentuk-lemah (TERBUKTI):** J=0 untuk n=3 hanya terjadi pada penalaan-halus (0/60 konfig-acak). Sebagai pernyataan-ukuran-nol, "J≠0 generik" adalah bentuk-terukur keharusan yang sah — konfigurasi-CP-simetrik tak-stabil terhadap perturbasi.

**Hukum-fluks eksplisit (GAGAL):** hipotesis J ∝ fluks-panah-terlingkupi (proxy: luas-segitiga-sumur di bidang x-t) **tidak terbukti** — korelasi-rank −0,29 (lemah, salah-tanda), dan sumur co-temporal (fluks-proxy nol) tetap memberi J≠0 (1,07×10⁻⁸). Interpretasi: fluks-sesungguhnya mengalir lewat path-Schur menembus-bulk, bukan luas-geometrik-sumur; proxy-saya terlalu-kasar. Gate-terbuka.

**Keharusan-via-entropi-Driston (BELUM diuji):** konjektur dokumen — produksi-entropi sektor-rasa > 0 ⟺ J≠0 — memerlukan uji terpisah yang belum dikerjakan.

## 4. Kriteria-jatuh (dari dokumen) — mana yang terpicu

- ~~(a) J=0 generik juga untuk n=3 → rute mati~~ → **TIDAK terpicu** (J≠0 generik terbukti).
- **(b) J≠0 tetapi tanpa mekanisme-keharusan → turun jadi "3 = minimal yang DIIZINKAN"** → **TERPICU sebagian.** Status-kini: "3 = generasi-minimal yang diizinkan panah-waktu" (kuat); "dipaksa" belum tercapai.

## 5. Nilai bagi Teori Idris

**Kemajuan nyata:** cacah-3 berpindah dari "input-semesta murni" (status pasca-tiga-jalur-geometrik-tertutup) ke **"generasi-minimal yang diizinkan oleh panah-waktu"** — sebuah alasan-struktural, terbukti pada substrat-asli, memakai hanya operator yang sudah ada (K_skew dari R4c, Var_lok dari §4.24). Ini bukan penurunan-penuh, tetapi lebih-kuat dari "angka-bebas".

**Yang tersisa (gate-terbuka):** mengubah "diizinkan" → "dipaksa" memerlukan salah-satu: (i) hukum-fluks eksplisit yang benar (path-integral panah menembus-bulk, bukan proxy-geometrik), atau (ii) uji keharusan-via-produksi-entropi-Driston. Keduanya uji-lokal, terjangkau.

**Kejujuran-falsifikasi:** rute ini **tidak** diklaim menutup utang cacah-3. Ia memindahkan-status satu-tingkat dengan bukti, dan menandai dengan tegas apa yang belum tercapai.
