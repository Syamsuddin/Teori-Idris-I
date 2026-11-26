# Penyelesaian Utang Konstanta Fundamental — Roadmap & Temuan ℏ=1

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **isolasi-variabel** + **konjektur** (satu temuan positif-kuat baru).*

---

## 1. Posisi setelah neraca jembatan

Neraca jembatan-dimensi (`PSI-SIG_Neraca_Jembatan_Dimensi.md`) menetapkan: teori memfiksasi **2 dari 3** skala dasar (panjang via kalibrasi $l_P\equiv a$, waktu via $c$). Dokumen ini menjawab **"apa lagi?"** dengan satu uji komputasi baru yang menutup satu pertanyaan tergantung, lalu memetakan sisa jalan.

---

## 2. Temuan baru: ℏ=1 alami, dan konsisten dengan $c$

Neraca sebelumnya memperlakukan $\hbar$ seolah utang terpisah. Uji dispersi kisi membuktikan ia **bukan** — ℏ sudah $=1$ secara intrinsik, sama seperti $c$.

**Konstruksi (tanpa asumsi ad-hoc).** Kisi-1D ring, $L_{\mathrm{sym}}=I-\tfrac12 A$, mode $e^{ikx}$ memberi dispersi eksak:
$$ \lambda(k) = 1-\cos k. $$
Evolusi R4a $e^{-i\lambda t}$ berarti frekuensi $\omega=\lambda$. Karena energi mode **adalah** $\lambda$, relasi $E=\hbar\omega$ memberi:
$$ \boxed{\hbar = 1 \text{ (eksak, dalam satuan langkah)}} $$
bukan sebagai pilihan, melainkan karena "energi" dan "frekuensi" adalah **objek spektral yang sama** di graf — tak ada ruang untuk faktor konversi.

**Uji konsistensi kritis — batas kecepatan kuantum = kerucut kausal.** Kecepatan grup:
$$ v_g(k)=\frac{d\lambda}{dk}=\sin k,\qquad v_g^{\max}=1 \text{ di } k=\pi/2. $$
Ini **batas Lieb–Robinson** (kecepatan maksimum propagasi informasi kuantum). Terukur:

| besaran | nilai | sumber |
|---|---|---|
| $v_g^{\max}$ (dari dispersi/ℏ) | $1{,}0000$ | dinamika kuantum R4a |
| $c$ kerucut kausal | $1{,}0000$ | struktur kausal R3c |
| selisih | $0{,}00$ (eksak) | — |

Verifikasi langsung: paket gelombang $k_0=\pi/2$ bergerak dengan kecepatan pusat $0{,}9998\approx1$ hop/langkah.

> **Makna:** batas kecepatan kuantum (ℏ, Lieb–Robinson) dan kerucut cahaya kausal ($c$, R3c) adalah **kecepatan yang sama** — bukan dua konstanta yang kebetulan cocok, melainkan satu batas yang muncul dari struktur graf tunggal. Ini konsistensi non-trivial: teori bisa saja memberi $v_g^{\max}\neq c$ (melanggar kausalitas); ternyata tidak.

---

## 3. Peta utang konstanta yang diperbarui

Dengan ℏ=1 tertutup, tiga "konstanta" $(c,\hbar,G)$ terurai jauh lebih bersih dari dugaan awal:

| konstanta | status | mekanisme |
|---|---|---|
| $c$ | 🟢 **=1 alami** | kerucut R3c; sekarang juga = batas Lieb–Robinson |
| $\hbar$ | 🟢 **=1 alami** | energi≡frekuensi spektral; konsisten dg $c$ |
| $G$ | 🔴 **utang sejati** | normalisasi $1/16\pi G$ dari $a_1$ — **= R3k** |

**Simpulan tegas:** dari tiga konstanta, **dua ($c,\hbar$) sudah $=1$ secara intrinsik** dan saling-konsisten. Utang konstanta berdimensi **sepenuhnya menyusut menjadi satu skala** (massa/$G$), dan itu **identik** dengan utang R3k yang sudah ada. Tidak ada utang konstanta yang berdiri sendiri di luar R3k.

---

## 4. Roadmap: apa lagi, berurutan

### Jenjang 1 — skala berdimensi terakhir (prasyarat: R3k)
- **[U-K1] Baca $G$ dari $a_1$.** Setelah R3k membersihkan hub blok-4 (flip-Pachner 4D), koefisien Seeley–DeWitt $a_1$ stabil → normalisasi $16\pi G$ terbaca → **skala massa terkunci** → 3 dari 3 skala difiksasi. Ini mengubah kemampuan dari "prediksi rasio" menjadi "prediksi celah-energi absolut".
- **Status prasyarat:** 🔴 tertahan R3k. Ini satu-satunya penghalang skala berdimensi.

### Jenjang 2 — rasio tak-berdimensi (prasyarat: sektor terkait)
Ini "hadiah sejati" — bilangan murni, tak butuh kalibrasi satuan sama sekali:
- **[U-K2] Konstanta kosmologis $\Lambda$ / $\Omega_\Lambda$.** PDF Teori-Idris menyebut mode $\lambda_k>1{,}2$ → energi gelap $\Omega_\Lambda\approx0{,}68$. Ini **rasio spektral** — bisa diuji SEKARANG tanpa R3k (tak berdimensi). Kandidat langkah-berikut paling murah & berprasyarat-lengkap.
- **[U-K3] Kopling struktur-halus $\alpha$.** Murni $\Pi$, tapi butuh sektor gauge (syarat ToE #6, kini level 0). Jangka-panjang; memaksanya kini = numerologi (langgar anti-ad-hoc).
- **[U-K4] Rasio massa** ($m_e/m_p$, dst). Butuh sektor materi (spektrum eksitasi terkuantisasi). Jangka-panjang.

---

## 5. Rekomendasi langkah tunggal berikutnya

Dua pilihan berprasyarat berbeda:

1. **[U-K2] Uji $\Omega_\Lambda$ dari rasio spektral** — **prasyarat lengkap sekarang**, tak berdimensi, tak butuh R3k. Menguji klaim PDF ($\lambda_k>1{,}2\to\Omega_\Lambda\approx0{,}68$) secara mandiri di SIG yang lahir. Risiko: bisa jadi kebetulan numerik (harus diuji lintas-objek & lintas-$N$ agar bukan artefak). **Paling murah, hasil cepat.**
2. **[R3k / U2] Flip-Pachner 4D** — membuka $G$ (skala massa, Jenjang 1) **dan** menyembuhkan pilar gravitasi sekaligus. Lebih berat, tapi menutup utang inti daftar-ToE, bukan hanya konstanta.

**Rekomendasi:** kerjakan **[U-K2] $\Omega_\Lambda$** lebih dulu sebagai uji-cepat berprasyarat-lengkap (sejalan CAEM: uji komputasi → rumuskan arah), lalu **R3k** sebagai proyek besar yang membuka $G$ + gravitasi. U-K2 juga menguji apakah klaim PDF lolos falsifikasi — nilai ilmiah langsung.

---

## 6. Vonis

- **ℏ=1 alami & konsisten dengan $c$** (batas Lieb–Robinson = kerucut kausal, selisih $0{,}00$): 🟢 temuan baru, menutup pertanyaan "apakah ℏ utang terpisah" → **bukan**.
- **Utang konstanta berdimensi = R3k sepenuhnya.** Dua dari tiga konstanta $(c,\hbar)$ intrinsik $=1$; hanya $G$ (massa) tersisa, dan itu identik R3k.
- **Rasio tak-berdimensi = frontier sejati.** $\Omega_\Lambda$ berprasyarat-lengkap (uji sekarang); $\alpha$ dan rasio massa menunggu gauge/materi.

---
*Terhitung: dispersi kisi-1D $\lambda(k)=1-\cos k$ ($N=4096$); $v_g^{\max}=1$ di $k=\pi/2$ (batas Lieb–Robinson); verifikasi paket $k_0=\pi/2$ → $v=0{,}9998$. Konsistensi $v_g^{\max}=c=1$ selisih $0{,}00$. Figur: `hbar_c_consistency.png`. Sumber: R4a (evolusi uniter), R3c (kerucut $c$), R3i/R3j ($a_1\to G$), Teori-Idris.pdf ($\lambda_k>1{,}2\to\Omega_\Lambda$).*