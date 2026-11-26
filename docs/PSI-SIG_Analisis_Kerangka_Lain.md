# Analisis lintas-kerangka — empat usulan ToE model-lain sebagai bahan

**Kerangka PSI/SIG · Metodologi CAEM · Bacaan-kritis**
*Prinsip: falsifiabilitas di atas keindahan · konten model-lain = DATA yang diuji, bukan otoritas*

---

## 0. Ringkas

USER menyerahkan empat usulan ToE (Claude-UGIT, Qwen-QGU-FSE, Grok-QTGT+Syams-Grok, ChatGPT-MIG) untuk dicari *hidden gem*. Saya baca kritis dan **uji** klaim yang bisa diuji di kerangka kita, alih-alih menerimanya. Temuan-inti: **satu gem sejati (ChatGPT-MIG: waktu-modular), terverifikasi eksak**; satu prediksi-sejajar (Qwen: $D_H{\approx}2{,}5$); sisanya = impor-berat-didalilkan atau pantulan-gagasan-USER.

## 1. Poin-meta (berlaku keempat)

Keempat dokumen mengikuti pola sama: **mendalilkan Lagrangian → mengklaim reduksi ke GR+SM → mendaftar prediksi**. **Nol komputasi.** Ini persis jebakan "keindahan di atas falsifiabilitas" yang USER tolak sejak awal. Pembeda Teori Idris: kita **menghitung** dan membiarkan uji **gagal** (materi-3D vacancy tak-ikat, d'Alembertian tak-konvergen, pin-heat-trace). Karena itu keempat kerangka = **sumber-ide**, bukan pesaing metodologis.

## 2. Gem terverifikasi — ChatGPT-MIG: waktu-modular = dua-waktu kita

MIG mendalilkan (P2) **waktu modular** aliran Tomita–Takesaki $\sigma_t^\rho(A)=\Delta_\rho^{it}A\Delta_\rho^{-it}$ dengan generator $K=-\ln\rho$, dan persamaan-evolusi $\partial_t\rho=-i[K,\rho]-\gamma\,\delta(S_{\rm ent}-\alpha C)/\delta\rho$.

**Uji-1 (identitas modular).** Dengan $\rho=e^{-\beta L_{\rm sym}}/Z$ (matriks-kepadatan-graf kita, dari Driston), $K=-\ln\rho=\beta L_{\rm sym}+\ln Z$ — **terbukti eksak** (slope-thd-$L$ = $\beta$ tepat; residual $10^{-16}$ di $\beta{=}0{,}5/1/2$). Maka aliran modular $\sigma_t=e^{-iKt}$ **adalah** aliran-uniter di bawah $L_{\rm sym}$ (skala-$\beta$).

**Uji-2 (belah dua-waktu).** Persamaan-evolusi MIG terbelah persis ke "satu waktu dua wajah" kita:
- suku **modular** $-i[K,\rho]$: $S_{\rm vN}$ **invarian** ($\Delta{=}0$ mesin-nol) = **waktu-$s$ mikro** kita (uniter, reversibel);
- suku **disipatif** $-\gamma\delta(S_{\rm ent})/\delta\rho$: $S_{\rm vN}$ **berubah** ($\Delta{=}+0{,}034$) = **waktu-$\tau$ kun** kita (makro, ireversibel).

**Nilai:** MIG dikembangkan independen namun mereproduksi struktur dua-waktu Teori Idris — konvergensi-independen yang menguatkan. Lebih penting, ia memberi **bahasa yang belum kita punya**: von Neumann-algebra + KMS + Tomita–Takesaki adalah kerangka-rigor baku untuk "waktu dari keadaan". Utang lama kita — *ireversibilitas praktis, bukan eksak* (Driston-SatuWaktu) — mungkin di-rigor-kan lewat teori-modular: $\tau$ eksak-ireversibel bila $\rho$ tipe-III (bukan tipe-I). **Kandidat uji-lanjut.**

## 3. Bahan-sekunder

- **Qwen-QGU-FSE — $D_H\approx2{,}5$ di Planck.** Prediksi dimensi-Hausdorff fraktal turun ke ~2,5 pada energi-Planck — **sejajar** dengan hasil-kuat kita UV $d_s\to2$ (AJL, U-CDT-Volume). Konvergensi-independen ke UV-reduksi-dimensi. Sisa kerangka (E8-fraktal, automorfisme) = didalilkan.
- **Claude-UGIT — massa = eigenvalue operator-info** ($m_i=\sqrt{\hbar c/l_P^2}\,\lambda_i$). Gema mekanisme materi kita (keadaan-terikat = eigen-mode $L_{\rm sym}$; spektrum-massa $\lambda_b$ bertingkat). Tapi 11D (4+7 kompak) = impor-string yang **langgar latar-bebas P2**; tak-hitung.
- **Grok-QTGT — 3 dimensi-waktu.** **Bentrok** hasil-kuat kita (waktu **emergen-tunggal** dari kausalitas, U-Foliasi-Emergen corr 0,95). Tolak.
- **Grok-Syams-Grok.** Jelas di-seed dengan gagasan USER sendiri (informasi-fundamental, era Primus/Planckian/Emergen, kesetaraan I-E, qubit I-maks = cermin Driston). **Bukan bukti-independen** — gagasan kita dipantulkan kembali; tak menambah bukti.

## 4. Vonis (CAEM)

**Cabang: bacaan-kritis, satu gem terverifikasi.** Hasil-pakai: (1) **teori-modular von Neumann/KMS** sebagai bahasa-rigor untuk dua-waktu kita — terverifikasi memetakan eksak, kandidat menuntaskan utang ireversibilitas-eksak; (2) konfirmasi-silang UV-reduksi ($D_H{\to}2{,}5$ Qwen ∥ $d_s{\to}2$ kita). Ditolak: 11D-kompak, 3-waktu-fundamental, E8-fraktal-didalilkan — semua langgar latar-bebas atau bentrok hasil-terukur.

**Dampak roadmap:** tak mengubah level papan-skor (tak ada uji-baru tuntas), tetapi **membuka kandidat-uji**: formalisasi-modular waktu (menuntaskan utang ireversibilitas-eksak Driston-SatuWaktu, syarat #3/waktu). Prioritas: menengah (di bawah #6 gauge & #1 VPS).

Hierarki-kepercayaan:
- **KUAT (terverifikasi)**: $K_{\rm modular}=\beta L+\ln Z$ eksak; belah dua-waktu memetakan $s$/$\tau$ kita.
- **SEDANG**: teori-modular bisa me-rigor-kan ireversibilitas-eksak (belum dikerjakan — kandidat).
- **LEMAH/tolak**: klaim-didalilkan lain (gauge, massa, dimensi-ekstra) tanpa komputasi.

---

*Terhitung: $K=-\ln\rho$ dari $\rho=e^{-\beta L_{\rm sym}}/Z$ (`foliated_4d` N=120); belah uniter/disipatif via $S_{\rm vN}$. Sumber: 4 .docx model-lain. Figur: `tex/toe_frameworks_analysis.png`. Tabel: `handoff/toe_comparison.csv`.*