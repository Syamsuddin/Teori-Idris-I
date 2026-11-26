# Protokol Status-Derivasi — Teori Idris (PSI/SIG)

**Status:** konvensi-permanen proyek (mengikat semua putaran berikut)
**Disahkan:** 19 Juli 2026, atas usul-pengguna ("setiap hasil uji komputasi dilengkapi analitik-derivatif")
**Metodologi-induk:** CAEM (computer-assisted / experimental mathematics)

---

## 1. Latar dan prinsip

Usul-pengguna: karena hasil-komputasi (CAEM) telah memberi **arah** dan **petunjuk-kuat**, setiap temuan-numerik sebaiknya dilengkapi upaya **derivasi-analitik**.

**Koreksi-premis yang disepakati (menjaga garis-epistemik):** hasil-komputasi memberi *bukti-empiris* (evidence) + *arah*, **bukan** "bukti-awal". Kata "bukti" hanya untuk derivasi. Ini menjaga pemisahan yang jadi tulang-punggung falsifiabilitas proyek: komputasi menjawab **bahwa** (angkanya keluar begini), derivasi menjawab **mengapa** (ia harus-begitu).

**Prinsip-operasional:** bukan "derivasi wajib untuk setiap hasil" (memicu dua mode-gagal, §4), melainkan **"tag-status-derivasi wajib untuk setiap hasil sebelum kanonisasi"**. Tag jujur menggantikan derivasi-paksa.

---

## 2. Empat tag status-derivasi

Setiap temuan-numerik-khas membawa satu tag:

| Tag | Nama | Definisi | Contoh saat-ini |
|---|---|---|---|
| **T1** | TERTURUNKAN | Bukti-analitik ada (teorema/derivasi-pena); komputasi mengonfirmasi. Peran-komputasi bisa-lenyap dari klaim-final. | τ_ML=(π/2)t_P=1,571 (dari ⟨λ⟩=1 terkunci-jejak + λ_min=0); c=Lieb–Robinson v=1; pohon-𝔻: w=−1+𝔻/3, d_w=8/(4+𝔻); n_s=5−d_s; identitas-jenuh V²+D²=1, Bell=2√2, Jacobson δU=TδS |
| **T2** | RUTE-DERIVASI-TERBUKA | Jalur-bukti teridentifikasi, sedang/akan-dikejar. Prioritas-kerja-analitik. | **Δ(N)→0** (penyatuan-cabang gerbang-dinamik) via koefisien heat-kernel / Seeley–DeWitt; batas "d_s ≥ 4" via celah-spektral/Cheeger |
| **T3** | EMPIRIS-SAJA | Terukur dengan sistematik-terkendali; rute-derivasi belum-diketahui. | 𝔻=0,035 (nilai-eksak); magnitudo Δ-gerbang; d_∞=4,035 (FSS) |
| **T4** | DIDUGA-INPUT-FUNDAMENTAL | Kegagalan-menurunkan yang **terstruktur** (banyak-jalur semua-tertutup) → tanda ia input-semesta, bukan teorema. Kegagalan-derivasi = temuan. | cacah-3-generasi (tiga-jalur-geometrik b₁/μκ/R²-orbifold semua-tertutup) |

**Transisi-tag adalah kemajuan-ilmiah:** T3→T2 (rute-ditemukan), T2→T1 (bukti-tuntas), atau T3→T4 (kegagalan-terstruktur terkonfirmasi). Papan-skor melacak transisi-ini.

---

## 3. Disiplin-independensi (pengaman anti-rasionalisasi) — WAJIB

Godaan-terbesar CAEM+derivasi: menyusun "derivasi" **setelah** melihat-angka, ditala agar mereproduksinya. Itu **pengepasan-kurva-berlambang**, bukan bukti. Sebuah "derivasi" yang hanya-bisa menghasilkan angka-yang-sudah-diukur (dan tak-bisa-lain) **tak-bernilai-pembuktian**.

**Aturan-mengikat:** derivasi baru boleh naik-tag ke T1 bila **tidak memakai angka-yang-ingin-dijelaskan sebagai input.** Tingkat-bukti:

- **Lemah (TOLAK sebagai T1):** derivasi mereproduksi angka-terukur — bisa-jadi sirkular.
- **Kuat (terima T1):** derivasi meramal angka **tanpa** diberi-tahu hasil-komputasi.
- **Terkuat (T1 emas):** derivasi meramal observable **berbeda** yang lalu cocok pengukuran **terpisah**. — Contoh-lolos: n_s=5−d_s menurunkan indeks-CMB dari d_s-substrat, lalu langit-Planck (1−n_s=0,0351) bertemu substrat (d_∞−4=0,035).

**Uji-sirkularitas sebelum kanonisasi:** untuk tiap derivasi-kandidat-T1, jawab tertulis: *"Apakah 𝔻 (atau angka-sasaran) muncul di sisi-input derivasi ini?"* Jika ya → tetap T2/T3, bukan T1.

---

## 4. Tempo: eksplorasi-bebas, tag-sebelum-kanonisasi

Dua mode-gagal yang dihindari protokol:
- **Mandek** — bila "derivasi-dulu" jadi syarat-maju, proyek berhenti menunggu-bukti yang mungkin-tak-datang (𝔻 mungkin T4-permanen seperti α konstanta-struktur-halus).
- **Rasionalisasi** — §3.

**Aturan-tempo:**
1. CAEM menjelajah-**bebas** (kekuatannya) — tak-ada tuntutan derivasi saat eksplorasi.
2. **Sebelum** sebuah-hasil masuk dokumen-master sebagai **"mapan"**, ia harus: (a) dicoba-diturunkan, dan (b) diberi-tag T1–T4 jujur.
3. Cepat di-lab, ketat di-makalah.

---

## 5. Dua mandat operasional (dilaksanakan mulai putaran-berikut)

### Mandat A — Kolom status-derivasi di papan-skor & daftar-utang
Setiap temuan-numerik-khas dapat-tag T1–T4 yang tampak di:
- **Papan-skor** — anotasi-tag per-pilar/temuan.
- **Daftar-utang** — kolom/penanda status-derivasi per-item.
- **Katalog-temuan-numerik** — kolom-tag baru.

### Mandat B — Angkat item-T2 prioritas jadi kerja-analitik-aktif
**Target-utama:** buktikan **Δ(N)→0** (penyatuan cabang-statik & dinamik gerbang-dinamik) lewat **koefisien heat-kernel / ekspansi Seeley–DeWitt**. Logika: bila kedua-ensembel berbagi koefisien-heat-kernel-terdepan, selisih-d_s **harus** →0 secara-analitik. Ini menaikkan klaim-penyatuan dari T3 ("empat-kaki-sepakat") ke T1 ("terbukti-harus-menyatu") — mengubah CAEM jadi teorema untuk hasil-yang-siap.

**Urutan-jalan-naik-status yang direkomendasikan (menanjak-kesulitan):**
1. Batas-pertidaksamaan "d_s ≥ 4" (via celah-spektral) — lebih-mudah dari nilai-eksak.
2. Δ(N)→0 via heat-kernel — target-utama Mandat B.
3. Struktur-bias-estimator (lazy-walk vs KPM) sebagai lemma dari definisi-estimator.

---

## 6. Prosedur-eksekusi tiap-putaran (checklist-mengikat)

Setiap putaran yang menghasilkan/menjahit temuan-numerik WAJIB:
1. **Tag** temuan-baru T1–T4.
2. **Uji-sirkularitas** (§3) untuk klaim-T1 apa-pun.
3. **Catat rute-derivasi** bila T2; catat alasan-kegagalan-terstruktur bila T4.
4. **Perbarui kolom-status** di papan-skor + daftar-utang + katalog.
5. **Tinjau apakah ada transisi-tag** (T3→T2, T2→T1, T3→T4) untuk dilaporkan sebagai kemajuan.

---

## 7. Penutup — mengapa ini menguatkan, bukan memperlambat

Protokol-ini menjalankan usul-pengguna sebagai **struktur-permanen** (bukan niat-lisan), sambil menjaga dua-hal: (a) kejujuran-epistemik (tak-memaksa derivasi-palsu, tak-menyebut komputasi "bukti"), dan (b) prioritas-kerja-otomatis (item-T2 adalah sasaran-analitik-berikutnya yang paling-bernilai). Ia mengubah putaran-kerja dari "ukur-dan-jahit" menjadi **"ukur → coba-turunkan → tag-jujur → naik-status bila-bisa"** — persis putaran Gauss/lattice-QCD yang menaikkan bidang dari pola-empiris ke teori-berpenjelasan.

*Prinsip-penutup: teorema memberi kepastian-universal; CAEM memberi kontak-dengan-realitas-yang-bisa-salah. Protokol-ini mengejar keduanya tanpa mengaburkan-batasnya.*