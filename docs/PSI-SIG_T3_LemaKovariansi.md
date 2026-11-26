# T3 — Lema Kovariansi-Spektral (U11): pernyataan, bukti, dan audit-mesin

*Pra-registrasi audit dibekukan `handoff/prereg_T3_kovariansi.json` (sha256 `3b354f08…`,
2026-07-30T14:51:53Z) sebelum uji dijalankan. Ini menutup U11 — utang fondasi tertua.*

## 1. Kerangka: dua kategori objek, dua pengertian kovariansi

Klaim P3-KV makalah ("observabel tak bergantung penomoran") selama ini slogan tanpa formalisasi.
Formalisasi yang jujur ternyata butuh DUA kategori, karena teori memakai dua jenis objek:

- **Kategori A (graf polos).** Objek: graf berhingga $G=(V,E)$ tak-berlabel; morfisme: isomorfisme
  graf. Aksi relabeling: $G\mapsto PGP^{\top}$, $P\in S_N$.
- **Kategori B (graf terdekorasi).** Objek: pasangan $(G,\phi)$ dengan $\phi$ dekorasi intrinsik
  proses (urutan-lahir, koordinat-sprinkling, foliasi); morfisme: isomorfisme yang mengawetkan
  dekorasi. Ini SAH secara fisis — urutan-lahir bukan "latar" melainkan bagian dari proses generatif
  (P3-intrinsik) — tetapi observabel yang memakainya TIDAK boleh diklaim invarian kategori-A.

## 2. Lema KV

**Lema KV(a) — invariansi kelas-A.** Untuk $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$ berlaku
$L_{\rm sym}(PGP^{\top})=P\,L_{\rm sym}(G)\,P^{\top}$; karena spektrum-dengan-multiplisitas
invarian-konjugasi, setiap observabel yang merupakan fungsi spektrum saja —
$\lambda_2$, $\Delta_{\rm bulk}$, $\langle r\rangle$, $d_{\rm heat}$, heat-trace, aksi-BD-spektral —
invarian-eksak di bawah $S_N$.
*Bukti.* $D(PGP^{\top})=PDP^{\top}$ (derajat ikut-permutasi), maka
$L_{\rm sym}(PGP^{\top})=I-PD^{-1/2}P^{\top}PAP^{\top}PD^{-1/2}P^{\top}=P L_{\rm sym}(G)P^{\top}$.
Konjugasi mengawetkan polinomial karakteristik. $\square$

**Lema KV(b) — invariansi-dalam-distribusi estimator teracak.** Estimator $\hat{\mathcal O}(G;\omega)$
yang memilih sumber/probe acak seragam atas $V$ (BFS-Hausdorff, Hutchinson-KPM) memenuhi:
distribusi $\hat{\mathcal O}(PGP^{\top};\omega)$ atas $\omega$ identik dengan distribusi
$\hat{\mathcal O}(G;\omega)$.
*Bukti.* Pemilihan seragam atas $V$ invarian di bawah permutasi $V$; fungsi selanjutnya hanya
memakai struktur graf (Lema KV(a) per-realisasi). $\square$
*Catatan-realisasi:* nilai per-seed TIDAK identik (permutasi mengubah pemetaan bilangan-acak→simpul);
yang dijamin adalah kesamaan distribusi. Karena itu ujinya adalah U-B (sebaran), bukan U-A (eksak).

**Lema KV(c) — ekuivariansi kelas-B.** $K_{\rm skew}$ yang dibangun dari urutan-lahir $\phi$
memenuhi $K(PGP^{\top},\phi\circ P^{-1})=P\,K(G,\phi)\,P^{\top}$, sehingga spektrum
$H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$ — dan semua statistiknya — invarian di bawah
isomorfisme-terdekorasi.
*Bukti.* Orientasi tepi $(u,v)$ ditentukan tanda $\phi(u)-\phi(v)$, yang ikut-permutasi. $\square$

## 3. Audit-mesin (kriteria dibekukan sebelum uji)

**U-A — kelas-A eksak.** Lima observabel-produksi pada `random_sphere` $N{=}900$, permutasi acak:
semua identik hingga $<10^{-13}$ (toleransi $10^{-10}$). **LULUS.**

**U-B — estimator teracak.** $d_{\rm haus}$ (32 sumber): sd antar-relabel $0{,}0274$ vs antar-seed
$0{,}0192$, rasio $1{,}43$; $d_{\rm heat}$-KPM (64 probe): rasio $0{,}77$. Ambang pra-registrasi
$<2$: **LULUS keduanya** — tidak ada kebocoran-label melampaui derau-sampling estimator sendiri.

**U-C — sektor terdekorasi.** Ekuivariansi terverifikasi eksak: selisih $\langle r\rangle$
$1{,}0\times10^{-13}$, verifikasi-matriks $\max|K(PGP^\top,\phi P^{-1})-PKP^{\top}|=1{,}1\times10^{-16}$.
Mitigasi ketergantungan-dekorasi terukur: $\langle r\rangle$ tetap sisi-GUE bila dekorasi diganti
urutan-indeks lain ($0{,}613$) atau diacak ($0{,}592\pm0{,}020$; GUE $0{,}5996$) — jadi **kesimpulan
fisis (transisi ke GUE) generik terhadap pilihan dekorasi**; yang spesifik-dekorasi hanyalah
operator-nya, bukan kelasnya.

![Audit T3: kelas-A eksak, estimator tanpa bocor-label, sektor terdekorasi ekuivarian]({{artifact:5e47b7c6-ba3d-4ae6-8522-a676adeb4e09})

## 4. Koreksi-diri selama audit

Uji ekuivariansi pertama saya GAGAL (selisih $6{,}5\times10^{-3}$) — dan penyebabnya bug di sel-uji
saya sendiri: `birth_p[P]=birth` membangun permutasi-invers dari yang ekuivarian (`birth[P]`).
Keduanya permutasi sah, hanya satu yang benar terhadap $A\mapsto A[P][:,P]$. Dikoreksi, diverifikasi
di level matriks, dan dicatat di `handoff/T3_UC.json` — bukan dihapus.

## 5. Konsekuensi untuk makalah

1. **P3-KV naik dari slogan ke Lema-KV(a,b,c)** dengan bukti dua-baris dan bukti-mesin.
2. **Satu kewajiban-redaksional ditemukan:** makalah harus menyatakan eksplisit bahwa sektor
   panah-waktu ($K_{\rm skew}$, Teorema A, §4.11 R4c) hidup di **kategori-B** — invarian penuh
   hanya di bawah isomorfisme-terdekorasi. Ini BUKAN cacat (urutan-lahir adalah data-proses P3
   yang sah) tetapi selama ini tidak dinyatakan. Mitigasi terukur di §3-U-C membuat pernyataan itu
   ringan: kelas-universalitas tak bergantung pilihan dekorasi.
3. **Batas-jujur Lema:** KV menjamin konsistensi (kedua pembacaan P3 melihat fisika sama); ia TIDAK
   menjamin konvergensi $N\to\infty$ (itu T1/T2) dan TIDAK berbicara tentang pemilihan ensemble.

## 6. Status T3

**SELESAI-POSITIF dengan satu temuan-redaksional.** Semua kriteria pra-registrasi terpenuhi; tidak
ada observabel-produksi yang bocor-label; utang U11 tertutup pada tingkat yang bisa dituntut dari
graf-berhingga. Yang di luar jangkauan lema ini dan tetap terbuka: T1 (limit), T2 (atom), T4
(konsentrasi).
