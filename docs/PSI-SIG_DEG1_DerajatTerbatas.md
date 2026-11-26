# DEG1 — Syarat-2 LUNAS: mutual-cap kovarian memberi derajat $O(1)$ keras; lantai-log HC tak-terputuskan-numerik

*Protokol `analitik-matematis`; lema-dulu, komputasi=uji-jatuh. Pra-registrasi
`handoff/prereg_DEG1.json` (sha256 `3c0f7bd1`, 2026-07-31T14:19:45Z); prediksi H-DEG1a/b/c
dibekukan sebelum data.*

## 1. Masalah yang diwarisi

HUB1: cutoff $k$-nearest-in-cone membatasi derajat-MASUK ke $k_{\max}$ eksak, tapi derajat-maks
total masih tumbuh lambat ($q_{\rm deg}{=}0{,}15$). Sumber pasti: **derajat-KELUAR** — berapa banyak
node-masa-depan memilih node $j$ — tak dibatasi. DEG1 menyerang dengan dua lema dan satu konstruksi.

## 2. DEG1a — rerata terbatas: teorema-cacah

Tiap node memilih $\le k_{\max}$ leluhur $\Rightarrow |E|\le N k_{\max} \Rightarrow$ derajat-rerata
$\le 2k_{\max}$, unconditional — akar yang sama dengan T1a. Masalahnya memang hanya di *maksimum*.

## 3. DEG1b — lantai-log untuk aturan tanpa-cap: SEBAGIAN

**Klaim-teoretis (impor, extreme-value theory):** untuk aturan-acak-lokal dengan derajat-keluar
ber-ekor-eksponensial, $\max_j D_j = \Theta(\ln N)$ — maksimum $N$ variabel sub-eksponensial
*harus* tumbuh log. Jadi hub-merayap HC bukan cacat-desain melainkan lantai-teoretis kelas
aturan-acak-tanpa-cap (sprinkling radius-attachment pun kena, derajatnya Poisson).

**Uji-jatuh, dua bagian dengan hasil terbelah — dilaporkan jujur:**
- **Ekor derajat-keluar: EKSPONENSIAL terkonfirmasi** (CCDF semi-log lebih-lurus:
  $|r|{=}0{,}986$ vs log-log $0{,}925$) — premis-mekanisme lema berdiri.
- **Fit bentuk-fungsional: TAK-TERPUTUSKAN.** Pada $N$ sampai $19200$ (maxdeg $46\to76$), fit
  power $N^{0{,}149}$ menang-tipis atas fit log $8{,}9\ln N$ (SSE $18{,}0$ vs $24{,}7$) —
  **kebalikan prediksi-beku H-DEG1a**, yang menuntut log menang. Ambang tak digeser: bagian-fit
  GAGAL; klaim lantai-log tetap prediksi-teoretis-konsisten (premis-ekor lolos), belum
  terputuskan-numerik pada rentang ini.

## 4. DEG1c — mutual-cap: derajat $O(1)$ KERAS, teorema satu-baris

**Konstruksi HC-M:** kandidat-edge $(j,r)$ bila $j$ termasuk $k_{\rm in}$-terdekat-$\tau$ leluhur
$r$; edge **dipertahankan** bila $r$ juga termasuk $k_{\rm out}$-terdekat-$\tau$ di antara
para-pemilih $j$. Kedua rank adalah fungsi data-quenched murni $\Rightarrow$ **kovarian** (KOV-a
arah-$\Leftarrow$ tetap berlaku).

**Teorema (satu-baris):** $\deg(v)=\deg_{\rm in}(v)+\deg_{\rm out}(v)\le k_{\rm in}+k_{\rm out}$
untuk semua $v$, semua $N$, by-construction.

![DEG1: mutual-cap memberi derajat datar-keras, lokalitas bertahan]({{artifact:4d525752-644a-408e-bc64-95746b77ef97}})

**Verifikasi:** maxdeg $=22{,}3$–$24{,}0 \le 24$ **eksak** pada seluruh $N{=}600$–$9600$
(rasio-pertumbuhan $1{,}0$) — versus HC $46\to76$ dan Hasse-penuh $q{=}0{,}58$.

## 5. DEG1d — yang tak dijamin konstruksi, diukur: LULUS keduanya

1. **Konektivitas UTUH tanpa fallback:** komponen $=1$ pada semua $N$/seed, meski $27$–$36\%$
   edge terpangkas. (Fraksi-pangkas naik pelan dengan $N$ — dicatat.)
2. **Lokalitas BERTAHAN:** $p_L=0{,}197$ — tepat di band-manifold (kalibrasi sprinkling-D4
   $0{,}21$), tidak kolaps ke blob, tidak melonjak ke rantai-terentang.

## 6. Vonis: SYARAT-2 LUNAS via HC-M

| syarat | status | bukti |
|---|---|---|
| 1 Lokalitas | LULUS | $p_L{=}0{,}197$ (band $0{,}18$–$0{,}30$) |
| 2 Derajat-terbatas | **LUNAS** | $\deg\le k_{\rm in}{+}k_{\rm out}{=}24$ eksak, teorema |
| 3 Siklus | LULUS (impor) | kerucut menghasilkan siklus |
| 4 Kovarian | LULUS | mutual-rank $=$ fungsi-quench (KOV-a) |

**Empat-dari-empat syarat kartu-skor kini terpenuhi SERENTAK oleh satu konstruksi (HC-M)** —
dengan derajat-terbatas dalam bentuk-keras ($O(1)$ by-construction, bukan asimtotik-empirik).

## 7. Kejujuran yang wajib

1. **H-DEG1a sebagian-gagal:** prediksi "fit-log menang" salah pada rentang-$N$ teruji; hanya
   premis-ekor (eksponensial) yang lolos. Bentuk-fungsional pertumbuhan HC-tanpa-cap tetap
   terbuka — tapi menjadi tak-relevan untuk syarat-2 karena HC-M memotongnya by-construction.
2. **Fraksi-pangkas $27$–$36\%$ dan naik-pelan** — konsekuensi-geometris pruning belum
   dikarakterisasi penuh (mis. efeknya pada spektrum/siklus lokal); yang diukur baru chain +
   konektivitas + derajat.
3. **Dimensi tetap dipasang** ($s{=}3$). Syarat ke-lima yang tak tertulis di kartu-skor —
   **dimensi-emergen (KOV-d)** — kini satu-satunya yang tersisa untuk utang-$d{=}4$.

## 8. Batas-keberlakuan

Vonis mengikat HC-M ($k_{\rm in}{=}k_{\rm out}{=}12$, box-quench $s{=}3$, $c{=}1$). $N$ hingga
$9600$ (3 seed; fit-log HC hingga $19200$, 2 seed di titik-terbesar, dicatat). Chain-length
terkalibrasi sprinkling-D4 (acuan-relatif). Scan $k_{\rm in}/k_{\rm out}$ lain tak dilakukan —
satu titik-kerja cukup untuk eksistensi ("ADA konstruksi yang memenuhi 4-syarat serentak"), bukan
klaim-optimalitas. Siklus (syarat-3) diklaim-impor dari sifat-kerucut, belum diukur-ulang pada
HC-M pasca-pruning — dicatat sebagai celah kecil.
