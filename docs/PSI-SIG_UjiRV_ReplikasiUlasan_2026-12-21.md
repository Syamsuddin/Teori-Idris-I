# Uji RV — Replikasi Mandiri Ulasan Eksternal *Idris ToE* (21 Desember 2026)

**Teori [v3.4.0].** Pra-registrasi tahap 1 `prereg_UjiRV_ReplikasiUlasan_2026-12-21.json` (sha256 `0d464f62…`), tahap 2 `prereg_UjiRV_tahap2_TidakButa_2026-12-21.json` (sha256 `1d0ebcfd…`, **tidak buta**). Hasil: `hasil_UjiRV_2026-12-21.json`. Bahan: `Ulasan_Idris_ToE_2026-12-21.md` dan paket `Verifikasi_Idris_ToE_2026-12-21.zip` dari Pak Syams (hash pra-registrasi pengulas `59ba7381…` cocok). Semua angka di bawah dihitung ulang dengan kode baru agen (numpy/scipy di komputer Pak Syams), bukan dengan `uji.py`/`kubus.cpp` pengulas.

## Abstrak

Ulasan mengajukan tiga hasil: (1) skor keterbedaan proyektif $\eta$ yang menempatkan $K_4$ di $1/8$ dan pesaing terbaik, roda $W_4$, tepat di $3/32$; (2) hukum relaksasi sektor foton berupa empat nada stasioner-fase dengan selubung $t^{-3/2}$, yang menggantikan bacaan $t^{-1}$ di D20; (3) batas lokalitas aturan pemuaian $2R\ge\max\{M-N,\lfloor M/2\rfloor-1\}$. Hasil (1) lolos penuh: $K_4=0{,}125000$, $W_4=0{,}093750$, dan tidak satu pun dari empat pesaing lain melampaui batas atasnya. Titik kritis dan identitas spektral di balik hasil (2) lolos tepat. Bentuk gelombang empat nada lolos di satu jendela dan gagal tipis di tiga jendela (galat 6,0–6,5 % lawan ambang 6 %); pangkat selubung lolos di uji tahap 2 (rasio terukur/ramalan $0{,}988$, pangkat efektif $1{,}515$) dan menolak $t^{-1}$ dengan jarak lebar. Kriteria pangkat tahap 1 cacat rancangan (mengabaikan layangan). Vonis: A44 baru; D20 gugur oleh syarat gugurnya sendiri; hukum empat nada masuk sebagai D24, sebagian diuji. Hasil (3) dicatat sebagai lema ulasan yang buktinya belum diperiksa ulang secara mandiri.

## 1. Bahan dan definisi

**Skor proyektif.** Untuk graf $G$ dengan matriks insidensi $B$ dan basis siklus $Z$, pilih $A$ dengan $AB^\top=0$ dan $\operatorname{tr}A^\top A=1$; kolom $a_e$ adalah wakil sisi. 
$$\eta(G)=\max_A\ \min_{e\ne f}\ \inf_{c\in\mathbb R}\lVert a_e-c\,a_f\rVert^2 .$$
Ini berbeda dari SDP0_A di Uji R1 diskriminasi kanal (A41): SDP0_A mengandaikan amplitudo diketahui, $\eta$ membuang skala (inf atas $c$). Peringkat pesaing berbeda: di SDP0_A, $K_5$ dan G51 seri kedua ($2/15$); di $\eta$, $W_4$ unggul ($3/32$) dan $K_5$ jatuh ke $0{,}0889$.

**Relaksasi foton.** $f(\mathbf q)=\tfrac14(9-x^2-y^2-z^2-6xyz)$, $x_i=\cos q_i$; $g=4\arcsin(\kappa\sqrt f)$, $\kappa=(\sqrt{409}-5)/96$; $F_g(t)=2\langle\cos(t\,g)\rangle_{\rm BZ}$.

## 2. Pernyataan

**Proposisi 107 (skor proyektif; ulasan, dicek numerik).** $\eta(K_4)=1/8$. Pada pesaing $n\le6$, $\delta\ge3$ yang diperiksa: $\eta(W_4)=3/32$, $\eta(\text{prisma})=\eta(K_{3,3})=1/12$, $\eta(K_5-e)\le1/11$, $\eta(K_5)\le5/54$. *Status:* nilai $K_4$ teorema (Gram analitik, kontrol G2 $=0{,}125$); nilai dan batas pesaing dari ulasan, dicek numerik internal (40 awal SLSQP per graf). Titik gagal: satu pesaing $>$ batasnya $+10^{-5}$.

**Lema 108 (titik kritis $f$; ulasan, dicek numerik).** Titik kritis tak-nol $f$ pada torus tepat empat nilai: $f=2$ (24 titik, $\lvert\det H\rvert=1$, signatur $+1$), $20/9$ (32; $256/729$; $-1$), $9/4$ (8; $1/8$; $-3$), $3$ (4; $1$; $-3$). *Status:* numerik internal (20 000 awal, semua nondegenerat).

**Lema 109 (identitas spektral; bersyarat).** Polinomial karakteristik operator koneksi $K_4$ dengan fase U(1) acak pada sisi sama dengan $\lambda^4-6\lambda^2-2T\lambda+3-2C$ ($T$ jumlah kosinus fluks segitiga, $C$ jumlah kosinus fluks segiempat); dengan itu $f=\det L_\theta/16=\lambda_1\lambda_2\lambda_3\lambda_4/4096$ dan, lewat AM-GM, $f\le\lambda_1(1-\lambda_1/48)^3<\lambda_1$. *Status:* identitas polinomial dicek (galat $1{,}2\times10^{-14}$, 0 pelanggaran AM-GM); pemetaan ke operator dekagon foton diambil dari ulasan, belum dihitung ulang dari operator dekagon → **bersyarat**.

**Proposisi 110 (empat nada; stasioner fase orde pertama).** Bila Lema 108 berlaku, 
$$t^{3/2}F_g(t)=\sum_{j=1}^4 C_j\cos(\Omega_jt+\tfrac\pi4 s_j)+O(t^{-1}),\quad C_j=\frac{2m_j}{(2\pi g'(f_j))^{3/2}\sqrt{h_j}},\ g'(f)=\frac{2\kappa}{\sqrt{f(1-\kappa^2f)}},$$
dengan $\Omega=0{,}904763;\,0{,}954629;\,0{,}960694;\,1{,}112985$ dan $C=27{,}61;\,66{,}93;\,28{,}29;\,6{,}11$. Dua nada tengah berlayang dengan periode $1036{,}05$ langkah. *Status:* bukti stasioner-fase baku (orde pertama); konstanta dicek numerik; suku orde berikut belum dihitung.

**Lema 111 (lokalitas pemuaian; dari ulasan).** Isometri lokal berjangkauan $R$ dari $N$ ke $M$ sel memenuhi $2R\ge\max\{M-N,\lfloor M/2\rfloor-1\}$. Kebocoran Haar $\sin^2(\pi k/2N)$ selaras dengan Lema 86. *Status:* lema ulasan; argumen dibaca, belum diperiksa ulang baris demi baris → dicatat sebagai utang.

## 3. Hasil

### 3.1 Tahap 1 (prereg `0d464f62`)

| butir | ramalan beku | hasil | vonis |
|---|---|---|---|
| G1 | $\langle f\rangle=15/8$, $\langle f^2\rangle=489/128$ | galat $0$ dan $4\times10^{-16}$ | lolos |
| G2 | $\eta(K_4)$ Gram analitik $=1/8$ | $0{,}125$ | lolos |
| P1 | $K_4$, $W_4$ mencapai $1/8$, $3/32$; pesaing tak melampaui batas | $K_4$ $0{,}12500000$; $W_4$ $0{,}09375000$; $K_5-e$ $0{,}08829$ ($<1/11$); $K_5$ $0{,}08889$ ($<5/54$); prisma, $K_{3,3}$ $0{,}08333333$ | **lolos** |
| P2 | empat nilai kritis, cacah, $\lvert\det H\rvert$, signatur | cocok tepat (24, 32, 8, 4; $1$, $0{,}35116598$, $0{,}125$, $1$; $+1,-1,-3,-3$) | **lolos** |
| P3 | identitas polinomial + AM-GM | galat maks $1{,}24\times10^{-14}$; 0 pelanggaran | **lolos** |
| P4 | galat RMS relatif $<0{,}06$ di $t=600$ dan $1200$ | $0{,}0630$ dan $0{,}0105$ (selisih grid $\le8\times10^{-12}$) | **gagal** (tipis, jendela 600) |
| P5 | rasio RMS($t^{1{,}5}F_g$) 1200/600 di $[0{,}85;1{,}15]$ | $1{,}5735$ | **gagal** (kriteria cacat) |

Catatan P1: untuk $K_5-e$ dan $K_5$ pengoptimal berhenti di bawah batas ulasan; apakah itu maksimum sejati tidak diketahui. Batas itu tetap tidak terlampaui, jadi ramalan lolos.

**Cacat rancangan P5.** Kriteria membandingkan rasio dengan 1, padahal empat nada sendiri meramalkan rasio $1{,}6835$ untuk dua jendela itu (layangan 1036 langkah). Terukur $1{,}5735$ berjarak 7 % dari ramalan empat nada. Vonis tahap 1 tetap gagal menurut hurufnya; ambang tidak digeser.

### 3.2 Tahap 2 (prereg `1d0ebcfd`, tidak buta)

Jendela baru yang belum pernah dihitung: $t=800..815$ dan $1836..1851$. Ramalan beku: rasio empat nada $0{,}4373$, alternatif $t^{-1}$ $0{,}6608$.

| butir | ambang | hasil | vonis |
|---|---|---|---|
| Q1 | selisih grid $<10^{-6}$ | $7{,}6\times10^{-12}$; $2{,}0\times10^{-11}$ | sah |
| Q2 | galat bentuk $<0{,}06$ di kedua jendela | $0{,}0649$; $0{,}0604$ | **gagal** (tipis) |
| Q3 | rasio/ramalan di $[0{,}90;1{,}10]$ → $t^{-3/2}$; rasio di $[0{,}60;0{,}73]$ → $t^{-1}$ | rasio $0{,}4320$; rasio/ramalan $0{,}9878$; pangkat efektif $1{,}515$ | **lolos** ($t^{-3/2}$) |

Menurut aturan vonis tahap 2: Q2 gagal → hukum empat nada **ambigu**, tetap sebagian diuji. Q3 menolak $t^{-1}$: rasio $0{,}432$ jauh di bawah pita $[0{,}60;0{,}73]$.

### 3.3 Deskriptif (tidak buta, sesudah vonis)

Residu mutlak RMS dalam satuan $t^{1{,}5}F_g$: $2{,}26$ ($t=600$), $2{,}96$ (800), $0{,}63$ (1200), $1{,}21$ (1836). Residu × $t/1000$ berada di $0{,}76$–$2{,}39$ dan tidak tumbuh. Antara 800 dan 1836 residu turun dengan faktor $0{,}41$, dekat $800/1836=0{,}44$. Ini cocok dengan suku orde berikut $t^{-5/2}$ yang berosilasi, bukan nada orde pertama yang hilang. Galat relatif tidak mengecil di 1836 karena ramalan sendiri kecil di sana (fase layangan). Ambang 6 % pada galat relatif adalah kriteria yang buruk untuk sinyal berlayang; uji berikutnya harus memakai residu mutlak atau menyertakan orde berikut.

**Uji gugur D20 (eksploratif, tidak dipra-registrasi).** Pencocokan dua nada berpangkat bebas ($0{,}958$ dan $1{,}113$) pada $t=100..400$ memberi pangkat nada pertama $1{,}236$, tetapi galat cocok 42 %: model satu nada di $0{,}958$ tidak menggambarkan data, karena puncak itu sebenarnya dua nada $0{,}9546$ dan $0{,}9607$.

## 4. Vonis dan penjahitan

1. **A44 (baru, lolos):** Proposisi 107, P1. Numerik internal buta atas batas beku; bukan perbandingan dengan data.
2. **D20 → difalsifikasi** oleh syarat gugurnya sendiri: pangkat selubung terukur $1{,}515$ di luar $[0{,}85;1{,}15]$ (Q3, tidak buta), dan "tebing" di $\varepsilon_c\approx0{,}479$ ternyata titik pelana nondegenerat $f=20/9$ dan $9/4$ ($\Omega/2=0{,}4773$; $0{,}4803$), bukan singularitas lompatan. Bagian frekuensi lama ($0{,}956$ lawan $0{,}958$) terjelaskan sebagai campuran dua nada.
3. **D24 (baru, sebagian diuji):** Proposisi 110 sebagai hukum relaksasi sektor foton. Pangkat lolos (Q3); bentuk gagal tipis (P4 jendela 600, Q2). Penentu: suku $t^{-5/2}$ atau uji residu mutlak.
4. **Lema 108, 109, 111** ke `STATUS_KLAIM`; tidak menjadi entri neraca (aturan v38).

**Catatan kesalahan:** 0 adendum sesudah beku; 2 klausul cacat rumusan (P5 mengabaikan layangan; P4/Q2 memakai galat relatif pada sinyal berlayang); 1 tahap tidak buta (tahap 2); 1 uji eksploratif tanpa pra-registrasi (pencocokan D20).

## 5. Telaah atas ulasan

- **Kuat:** ketiga hasil dirumuskan dengan titik gagal yang jelas, dan kodenya dapat dijalankan. Hasil (1) memberi PSI-0 bacaan kedua yang tidak bergantung amplitudo; bila dua rumusan diskriminasi (SDP0_A dan $\eta$) sama-sama memilih $K_4$, seleksi itu lebih tegar. Hasil (2) memperbaiki kekeliruan nyata di D20.
- **Perlu dijaga:** (a) peringkat pesaing bergantung skor, jadi kalimat "pesaing terdekat $K_4$" harus selalu menyebut skornya; (b) klasifikasi titik kritis BCC sudah ada di literatur pita (mis. kajian titik Van Hove kisi BCC, Igoshev–Irkhin), dan Laplacian koneksi dengan fluks pada $K_4$ dekat dengan karya Kenyon; kebaruan Lema 108–109 belum diperiksa; (c) Lema 111 memakai model isometri tertentu; jangkauannya terhadap KD-Muai harus dinyatakan.
- **Jalan keluar:** U-Relaksasi-Foton-Orde2 (suku $t^{-5/2}$), U-Identitas-Dekagon (Lema 109 dari operator dekagon), U-Kebaruan-Ulasan (literatur), U-Lema111-Periksa.
