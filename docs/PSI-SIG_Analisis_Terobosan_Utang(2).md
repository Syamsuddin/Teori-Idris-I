# Analisis Menyeluruh & Paket Terobosan Utang Teori Idris

**Dokumen strategis eksternal, disusun oleh analis independen (Claude, peran: fisikawan teoretis & matematikawan)**
*Basis: Teori_Idris_Makalah.md v18, PSI-SIG_Daftar_Utang_ToE.md (konsolidasi-16), seluruh arsip artefak, PLUS uji komputasi baru yang dijalankan langsung pada konfigurasi panen `vps_L20_fol_config.npz` dalam sesi ini.*
*Prinsip yang diikuti: falsifiabilitas di atas keindahan, kriteria-jatuh eksplisit per usulan, tanpa memoles.*

---

## 0. Ringkasan eksekutif

Tiga utang struktural menahan Teori Idris naik kelas: **(1)** ruang-waktu 4D dinamik ($d_s\to4$ tepat, kini "di bawah tekanan" pasca L=20), **(2)** cacah-generasi 3 (ketiga jalur geometrik tertutup), **(3)** turunan grup gauge dari informasi (cakupan sudah, turunan belum). Dokumen ini menyajikan:

1. **Hasil komputasi baru** (§2): rediagnosis konfigurasi L=20 dengan estimator eksak tanpa KPM. Temuan utama: **"transit menembus 4,0" pada kurva $d_s(t)$ adalah artefak saturasi ukuran-hingga, bukan bacaan fisis.** Kurva yang disubtraksi stasioner tidak pernah menembus 4; plateau sejati dinamik = **4,277**, statik = **4,138** (tervalidasi silang terhadap FSS Pak Syams, selisih 0,015). Konsekuensi: baris kedua tabel falsifikasi CMB §5.4 harus **dicabut**, dan pertarungan sesungguhnya bergeser ke satu angka: $d_\infty^{\rm dyn}$, yang bisa diukur **tanpa L=24**.
2. **Program "peras L=20 habis"** (§3): enam langkah teknis, semuanya berjalan lokal, yang bersama-sama dapat memutus tegangan statik-vs-dinamik dengan biaya jauh di bawah L=24, plus satu reframe besar: bila kurva $d_s(t)$ sejati adalah *crossover* (bukan plateau), relasi CMB naik derajat menjadi prediksi **running** $dn_s/d\ln k$, yang justru lebih tajam.
3. **Tiga rute baru cacah-3** (§4), dengan rute utama yang sepenuhnya asli-PSI dan **sudah lolos gerbang-1 numerik dalam sesi ini**: **cacah-3 sebagai anak panah-waktu** via invarian Jarlskog. Uji toy membuktikan: $J\equiv0$ untuk $n=2$ (presisi-mesin), $J\neq0$ generik (97%) untuk $n=3$, linier dalam kekuatan-panah, plus satu no-go baru yang memperindah mekanismenya: panah homogen adalah pure-gauge; CP menuntut **curl medan-waktu-lokal** (Var$_{\rm lok}$), yang kebetulan sudah diturunkan makalah §4.24.
4. **Dua rute baru turunan gauge** (§5), dengan rute utama yang membalik hasil-negatif §4.22 menjadi mekanisme: **4 rasa Dirac–Kähler = kuadruplet Pati–Salam; SU(3) = simetri-rasa residual pasca pemecahan-rasa oleh cacat kurvatur.**
5. **Reinterpretasi faktor 2,77 di U7** (§6): selisih dua jalur-G adalah **tepat** $4\ln2$ = kuantum-luas-per-bit Bekenstein–Mukhanov. Koefisien $1/4$ menjadi teorema dari postulat 1-bit **jika dan hanya jika** satu rasio geometris terukur bernilai $A_{\rm spektral}/N_{\rm cut}=2{,}773\,a^2$; uji ini konkret, murah, dan belum pernah dilakukan.
6. **Gelombang-2 mesin uji (§2.3), empat-empatnya dieksekusi tuntas dalam sesi ini**: (M-2) tangga-FSS statik 7 titik L=8..28 memberi kalibrasi kunci $d_\infty^{\rm stat}=4{,}046\pm0{,}006$, membuktikan bias-prosedur +0,046 dan mengubah uji-jatuh #1 menjadi FSS-diferensial; (M-1) KPM-DOS tervalidasi (menghapus bias-kulit Lanczos), tiga famili estimator kini searah dinamik>statik; (M-3) trik rasio-aspek **terbukti gagal** untuk $d_s$ (jebakan kuasi-1D) tetapi lapse emergen tereproduksi lintas-geometri ($\alpha_{\rm eff}=0{,}964/0{,}967$); (M-4) uji Jarlskog **pada konfigurasi panen L=20 sungguhan** lolos semua kontrol: medan-jam nyata ber-curl (98% plaket), panah-homogen tergauge nol ($10^{-14}$), $n{=}2$ nol-teorema ($10^{-23}$), $n{=}3$ ber-$J$ deret-ganjil CP.
7. Terobosan sekunder: fermion kiral tunggal via **domain-wall pada arah kun** (§7), hukum-emergence Padmanabhan sebagai **identitas pembukuan frontier** (§8), dan penutupan cepat U3/U4 (§9).
8. Peta prioritas dampak/usaha dengan kriteria-jatuh per uji (§10) dan neraca risiko yang jujur (§11).

> Sikap dokumen ini: tidak ada satu pun usulan di bawah yang dijamin berhasil. Tiap usulan diberi kriteria-jatuh; beberapa sengaja dirancang agar kegagalannya pun informatif, sesuai disiplin CAEM.

---

## 1. Posisi teori: apa yang benar-benar tersisa

Membaca papan skor konsolidasi-16 dengan mata dingin, lima pilar sudah mapan (#2 GR, #3 QM, #4 penyatuan, #7 konstanta, #9 falsifiabilitas). Yang tersisa terbagi dua kelas:

**Kelas-A, utang struktural (menahan level):**
- **#1 ruang-waktu**: $d_s$ dinamik 4,299 vs statik 4,035; tangga non-monoton; diagnostik $d_s(t)$ tanpa plateau; penentu L≥24 dinilai di luar jangkauan.
- **#5/#6 cacah-3**: tiga jalur geometrik tertutup dengan bukti; kandidat status "input-semesta".
- **#6 turunan grup**: SM termuat penuh, tetapi pemilihan grup/rep dipasang.

**Kelas-B, utang sekunder (bisa dicicil):** koefisien $1/4$; $\alpha$; skala absolut $\ell_P$; basis pointer (U3); H1 Benjamini–Schramm (U4); hukum-emergence $dV/dt$; ireversibilitas eksak; isolasi fermion tunggal (no-go NN); problem pengukuran (beban universal).

Dua pengamatan lintas-utang sebelum masuk detail:

**Pengamatan-1: dua dari tiga utang Kelas-A mungkin bukan soal fisika baru, melainkan soal estimator dan kriteria.** Utang #1 bertumpu pada pembacaan $d_s$ lewat KPM heat-trace plus plateau-finder; §2 menunjukkan pembacaan itu membawa dua artefak yang keduanya bisa dihapus dengan alat yang lebih tajam pada data yang sudah ada.

**Pengamatan-2: pola "hasil-negatif" Pak Syams punya tanda-tangan yang berulang: setiap kali sebuah angka gagal diturunkan dari *geometri*, sumber non-geometrik yang paling dekat selalu adalah *panah-waktu*.** Lorentzian lahir dari kausalitas; GOE→GUE dari $K_{\rm skew}$; crumpling disembuhkan kendala-kausal; taste-breaking oleh kurvatur. §4 dan §7 mengeksploitasi pola ini secara sistematis: CP (dan darinya cacah-3) serta chiralitas (dan darinya fermion tunggal) sama-sama adalah struktur yang di alam memang melanggar simetri-waktu, dan di SIG satu-satunya pemutus simetri-waktu adalah $K_{\rm skew}$/kun. Ini bukan kebetulan estetis; ini petunjuk struktural.

---

## 2. HASIL BARU: rediagnosis L=20 pada konfigurasi panen (dikerjakan dalam sesi ini)

Konfigurasi `vps_L20_fol_config.npz` (4.272.910 pentachora, N=160.000, snapshot-3 final) dibangun ulang menjadi graf 1-skeleton (2.616.455 sisi unik; derajat rata 32,7; maks 91; fraksi simpul berderajat >2×rerata = 0,78%), lalu diukur dengan estimator yang **berbeda kelas** dari KPM:

**Estimator: return probability lazy-walk eksak + subtraksi stasioner.**
$$P_0(t)=[W^t]_{xx},\quad W=\tfrac12(I+AD^{-1}),\quad \tilde P_0(t)=P_0(t)-\pi_x,\ \ \pi_x=\tfrac{d_x}{\sum_y d_y}$$
$$d_s^{\rm walk}(t) = -2\,\frac{d\ln\langle\tilde P_0\rangle}{d\ln t}$$
Sifat kunci: (i) eksak per-sumber (satu matvec sparse per langkah, tanpa broadening Chebyshev dan tanpa noise Hutchinson di ekor-IR); (ii) subtraksi $\pi_x$ menghapus saturasi ukuran-hingga **persis** (analog membuang modus-nol dari heat-trace); (iii) inilah kelas estimator yang dipakai literatur CDT sendiri (difusi diskret Ambjørn–Jurkiewicz–Loll), sehingga hasil menjadi langsung sebanding lintas-program. Rerata 24 sumber acak; galat statistik plateau ≈ 0,023 (sd 0,112 / √24).

### 2.1 Delapan temuan

**T-1. Puncak-UV nyata tetapi KPM melebih-lebihkannya.** Puncak walk = **5,9** pada $t_{\rm walk}\approx9$ ($t_{\rm cont}\approx4{,}5$, cocok lokasi puncak KPM), versus 6,75 pada KPM. Sekitar 0,8 dari tinggi puncak adalah overshoot estimator, bukan geometri.

**T-2. "Transit menembus 4,0 di $t\sim59$" adalah artefak saturasi, bukan bacaan fisis.** Tanpa subtraksi, kurva walk juga meluncur 4,18→4,09→3,98 lalu runtuh, persis pola KPM. **Dengan subtraksi stasioner, kurva tidak pernah menembus 4**: ia turun ke minimum lalu naik kembali (rezim gap-eksponensial, perilaku yang memang wajib terjadi pada $\tilde P_0\sim e^{-\lambda_1 t/2}$). Luncuran-menembus-4 pada kurva produksi adalah persilangan antara plateau sejati dan saturasi $P_0\to\pi_x$, bukan nilai-IR.

**T-3. Plateau sejati dinamik = 4,277; statik = 4,138; jendela sama $t\in[27,54]$; N sama; estimator sama.** Referensi statik dibangun dengan konstruksi identik milik Pak Syams (`tifpy_generative.spatial_3torus(20)` + `cdt_stack_4d_slice`, derajat seragam 30). Validasi silang: FSS Pak Syams memprediksi statik(N=160k) = 4,153; terukur di sini 4,138; selisih 0,015. Estimator lolos kalibrasi.

**T-4. Selisih dinamik−statik = +0,14 pada N=160k: nyata (≈6σ statistik sumber), tetapi lebih kecil dari selisih versi-KPM (+0,16 sampai +0,24 tergantung bacaan).** Korelasi $d_s$-lokal per-sumber dengan derajat-lingkungan 2-hop = +0,17 (lemah-positif; 24 sumber belum memutus hipotesis hub-borne, tetapi arah konsisten dengan temuan R3k-b bahwa hub menaikkan bacaan dimensi).

**T-5. Ekuilibrasi L=20 belum terverifikasi.** Tiga snapshot produksi membaca 4,242→4,271→4,299, **masih naik monoton** saat run dihentikan, dengan CV volume-irisan ikut naik (0,0008→0,0013→0,0033) dan $N_4$ tumbuh +11% di atas target (4,27 juta vs 3,84 juta). Ini tanda-tangan klasik salah satu dari dua hal: (a) termalasi belum selesai, atau (b) sistem sedang berpindah pelan ke fase crumpled karena kopling telanjang duduk di sisi yang salah dari garis-fase pada volume ini. Keduanya menjadikan angka 4,299 **bukan angka kesetimbangan**, dan keduanya bisa dites murah (§3, T-3).

**T-6. Jendela IR intrinsik sempit: diameter graf ≈ 12** (separuh-lingkar waktu = 10 hop; jarak-maks dalam-irisan = 10). Ini konsekuensi himpunan-koneksi Kuhn (langkah diagonal). Artinya: menaikkan L seragam hanya melebarkan jendela IR sebagai $\sim L$; L=24 memberi diameter ~14, perbaikan tipis dengan biaya kuartik. Jalan yang jauh lebih murah untuk melebarkan jendela ada di §3, T-4.

**T-7. Peringatan metodologis: Weyl-counting Lanczos pada k≤160 didominasi bias-kulit (shell noise), terverifikasi.** Estimator "standar-emas" cacah-modus dijalankan pada kedua graf (k=64 dan k=160, eigsh konvergen). Pada **statik**, tempat jawaban diketahui (walk-sub 4,138; FSS 4,153), cacah-modus hanya membaca **3,1 sampai 3,7** tergantung varian fit. Sumbernya bukan fisika: kulit-terendah kisi 4D over-count relatif kurva-mulus (verifikasi analitik: cacah titik-kisi bulat $|n|^2\le\{1,2,3,4\}$ = {8, 32, 64, 88} menghasilkan slope-lokal {4,0; 3,4; 2,2}, mereproduksi bacaan). Konsekuensi: pada N=160k kedua kelas estimator menjepit kebenaran dari dua sisi, **heat-kernel bias-atas (+0,14), cacah-modus bias-bawah (−1)**; tidak ada estimator tunggal yang membaca $d_s$ ±0,1 pada volume ini tanpa ekstrapolasi. Ini justru memperkuat T-2 §3 sebagai satu-satunya jalur penentu, dan memperbaikinya: FSS dijalankan pada **kedua kelas** sekaligus (pincer); bila keduanya konvergen ke $d_\infty$ yang sama dari arah berlawanan, kasus tertutup dengan keyakinan tinggi. Catatan konsisten: selisih dinamik−statik pada cacah-modus (+0,5) **searah** dengan selisih pada walk (+0,14). Standar-emas IR yang praktis pada N besar bukan Lanczos melainkan **KPM-DOS counting**: $\mathcal N(\lambda)$ dari kerapatan-keadaan KPM yang sudah ada di pipeline (tanpa jendela-waktu, tanpa subtraksi, kulit terhalus alami oleh resolusi polinomial).

**T-8. Lapse emergen terukur: $\alpha_{\rm eff}=0{,}967$.** Identifikasi-modus eigen terendah statik bersih total: doublet temporal ($\lambda_{t,1}=0{,}02443$) lalu sekstet spasial ($\lambda_{s,1}=0{,}02610$). Rasio kekakuan $c_t/c_s=0{,}936$, alias lapse efektif $\alpha_{\rm eff}=\sqrt{c_t/c_s}=0{,}967$: arah-waktu 6% lebih lunak dari ruang pada penumpukan-Kuhn, hampir-satu tetapi terukur tak-satu. Dua implikasi: (i) anisotropi **bukan** penyebab defisit T-7 (keempat arah aktif hampir serempak); (ii) T-4 §3 kini punya angka-awal: parameter-$\alpha$ CDT di Teori Idris bukan bebas, ia sudah punya nilai terukur dari spektrum, dan konjektur $\alpha=f({\rm Var}_{\rm lok})$ punya target kuantitatif pertama.

### 2.2 Implikasi langsung pada tabel falsifikasi CMB (§5.4 makalah)

Tabel tiga-bacaan harus direvisi menjadi dua-bacaan, karena baris tengah tidak pernah ada:

| Bacaan $d_s$ | Status pasca-rediagnosis | $n_s=5-d_s$ | Vonis Planck |
|---|---|---|---|
| 4,28 ± 0,02 (dinamik, plateau tersubtraksi, N=160k) | bacaan-jujur ukuran-hingga; **bukan** $d_\infty$ | 0,72 | tercoret **bila** diklaim sebagai IR-sejati |
| ~~$\sim$4,0 (IR-transit)~~ | **DICABUT: artefak saturasi (T-2)** | ~~1,00~~ | tidak relevan |
| 4,035 (statik, FSS) | tervalidasi-silang oleh estimator independen (T-3) | 0,965 | ✓ |

Membaca tabel baru dengan jujur: klaim CMB tidak lagi "dicoret 2-dari-3", melainkan **bergantung pada satu kuantitas yang belum diukur: $d_\infty^{\rm dyn}$, limit $N\to\infty$ cabang dinamik.** FSS Pak Syams sendiri memberi fit-bebas tiga-titik $d_\infty^{\rm dyn}=4{,}24$, tetapi fit itu memakai bacaan KPM yang (per T-1/T-2) membawa kontaminasi, dan titik L=20-nya belum ekuilibrium (T-5). Kesimpulan §2: **vonis "tekanan-falsifikasi" prematur dua tingkat: estimatornya tercemar dan titik-datanya belum setimbang.** Yang benar adalah "belum terputus, dan alat pemutusnya ternyata murah" (§3).

*Artefak sesi ini: `rediagnosis_L20.png` (figur dua-panel), `walk_dyn_sub.npz`, `walk_stat_sub.npz`, `estimator_walk_sub.py` (siap tempel ke pipeline).*

### 2.3 GELOMBANG-2: empat mesin uji dirancang dan dijalankan (M-1 … M-4)

Atas permintaan eksekusi-maksimal, empat mesin uji dari peta prioritas dijalankan tuntas pada data yang tersedia. Ringkasan hasil, lalu detail:

| Mesin | Uji | Hasil | Vonis |
|---|---|---|---|
| M-2 | Tangga-FSS **statik** L=8..28 (7 titik, estimator bersih, kriteria ekstremum) | $d_\infty^{\rm stat}=4{,}046\pm0{,}006$, $\omega=0{,}566$, $R^2=0{,}9997$ | kontrol terkalibrasi; **bias prosedur +0,046 terukur** |
| M-1 | KPM-DOS counting (M=1200, 12 probe, jackknife) | statik $4{,}28\pm0{,}10$; dinamik $4{,}93\pm0{,}23$ | menghapus bias-kulit Lanczos; ekses positif |
| M-3 | Kotak rasio-aspek $40\times16^3$ | $d_s$-baca runtuh ke 2,94 (jebakan kuasi-1D); lapse $\alpha_{\rm eff}=0{,}964$ tereproduksi | **T-4 lama DIBATALKAN**; lapse tervalidasi lintas-geometri |
| M-4 | Jarlskog **pada konfigurasi panen L=20 asli** | curl medan-jam nyata 98% plaket; kontrol gauge $J=1{,}2\times10^{-14}$; kontrol $n=2$ $J=4{,}6\times10^{-23}$; $n=3$: $J$ deret-ganjil dalam $\varepsilon_0$ | **gerbang-1,5 LOLOS di substrat nyata** |

**M-2 (tangga statik penuh, kalibrasi kontrol).** Konstruksi stack direplikasi vektorized (verifikasi bit-identik dengan `cdt_stack_4d_slice` di L=20), lalu tangga L=8/10/12/16/20/24/28 (N=4.096 sampai 614.656) diukur dengan walk-sub kriteria-ekstremum: $d_s$ = 4,713 → 4,441 → 4,312 → 4,188 → 4,133 → 4,100 → 4,081, monoton mulus. Fit-bebas satu-suku memberi $d_\infty=4{,}046\pm0{,}006$ **padahal torus statik pasti tepat 4**. Ini pengukuran-kalibrasi paling penting sesi ini: *prosedur FSS satu-suku sendiri membawa bias +0,046 pada rentang ukuran ini.* Konsekuensi metodologis: uji-jatuh cabang dinamik yang benar bukan "$d_\infty^{\rm dyn}$ vs 4,000" melainkan **FSS-diferensial: $d_\infty^{\rm dyn}$ vs $d_\infty^{\rm stat}=4{,}046$ dari prosedur identik** (bias membatal di selisih). Bacaan dinamik kriteria-sama di N=160k: 4,284; ekses dinamik/statik = 0,284/0,133 = 2,14.

**M-1 (KPM-DOS counting, validasi estimator produksi).** Cacah-terintegrasi $\mathcal C(\lambda)$ dihitung tertutup dari momen Chebyshev+Jackson ($\mathcal C=\tfrac N\pi[g_0\mu_0\theta+2\sum g_m\mu_m\sin(m\theta)/m]$, $\theta=\arccos(1-\lambda)$, modus-nol disubtraksi). Hasil statik $4{,}28\pm0{,}10$: penghalusan KPM **menghapus** bias-kulit Lanczos (yang membaca 3,1–3,7), membuktikan rekomendasi T-1. Namun ini juga **merevisi T-7**: gagasan "penjepit dua-arah" tidak bertahan; sesudah dihaluskan, estimator-cacah ikut membaca ekses **positif** seperti heat-kernel. Tiga famili estimator kini bicara searah pada N=160k: dinamik−statik = +0,15 (walk), +0,5 (Lanczos), +0,65±0,25 (KPM-DOS). Ekses dinamik nyata pada volume hingga; nasib $N\to\infty$-nya hanya bisa diputus tangga-dinamik (T-2) dihakimi terhadap kontrol M-2.

**M-3 (rasio-aspek: hasil-negatif yang menyelamatkan waktu).** Kotak $40\times16^3$ (N=163.840, biaya = $20^4$) dibangun dan diukur: sesudah arah spasial jenuh, difusi berlanjut hanya sepanjang waktu dan kurva $d_s(t)$ meluncur ke rezim kuasi-1D; kriteria ekstremum terjebak di 2,94. **Kesimpulan: trik rasio-aspek TIDAK melebarkan jendela-4D; jendela $d_s$ isotropik ditentukan dimensi terpendek.** Usulan T-4 lama dibatalkan; kotak isotropik adalah optimum untuk $d_s$. Yang selamat justru bagian lapse-nya: $c_t=0{,}2456$ pada kotak ini vs $0{,}2475$ pada $20^4$ ⟹ $\alpha_{\rm eff}=0{,}964$, konsisten dengan 0,967 (T-8), kini tereproduksi pada dua geometri independen.

**M-4 (Jarlskog gerbang-1,5: dari toy ke substrat kuantum-gravitasi asli).** Seluruh uji G-1 diulang pada graf dinamik panen `vps_L20` sungguhan: $K_{\rm skew}$ dari orientasi-irisan nyata (1,37 juta tepi temporal), medan-jam $r(x)={\rm deg}(x)/\langle{\rm deg}\rangle$ sebagai proxy-Var$_{\rm lok}$ (sebaran nyata: std 0,43, rentang [0,15; 2,78]), tiga sumur segitiga jarak-BFS 4 di irisan-10, matriks-rasa via komplemen-Schur (CG konvergen, $E$ 10 di bawah pita). Empat hasil:
1. **Medan-panah nyata ber-curl**: 98% dari 4.829 plaket sampel berfluks $>0{,}01\varepsilon_0$ (median 0,18) — pertanyaan-jatuh gerbang-2 ("jangan-jangan medannya bebas-curl") terjawab **tidak**, setidaknya untuk proxy-derajat.
2. **Kontrol gauge lolos pada graf tak-teratur**: panah homogen memberi $J=1{,}2\times10^{-14}$ (lima orde di bawah sinyal) — ketakteraturan derajat saja **tidak** menghasilkan CP tanpa ketakseragaman panah; no-go pure-gauge bertahan di substrat nyata.
3. **Kontrol teorema lolos**: $n=2$ memberi $J=4{,}6\times10^{-23}$, nol-mesin.
4. **Sinyal**: $n=3$ memberi $J=-1{,}18/-2{,}56/-7{,}06\times10^{-9}$ pada $\varepsilon_0=0{,}05/0{,}1/0{,}2$; fit deret-ganjil $J=a\varepsilon_0+b\varepsilon_0^3$ cocok 5% — **fungsi ganjil kekuatan-panah, persis paritas CP** (linear dominan, koreksi kubik terlihat di $\varepsilon_0=0{,}2$).
*Batas kejujuran M-4:* $r={\rm deg}/\langle{\rm deg}\rangle$ adalah proxy (Var$_{\rm lok}$ sejati = varian spektral lokal §4.24), dan sektor-sumur adalah mainan-rasa, bukan multiplet mode-nol Dirac–Kähler; gerbang-2 penuh tetap menuntut konstruksi DK pada $b_1=3$. Tetapi semua kontrol kini lolos **pada geometri kuantum-gravitasi sungguhan**, bukan kisi mainan.

*Artefak gelombang-2: `mesin_uji_gelombang2.png`, `fss_static_clean.npz`, `kpmdos_stat.npz`, `kpmdos_dyn.npz`, `jarlskog_real.py`.*

---

## 3. Terobosan utang #1: program "peras L=20 habis, L=24 opsional"

Enam langkah, diurut rasio dampak/usaha. Semua berjalan lokal (PentMeshInt sudah memangkas RAM 3×; spektral memang bukan bottleneck, sesuai profil Pak Syams sendiri).

**T-1 (jam-an): ganti estimator produksi.** Tambahkan dua pembaca ke pipeline: (a) walk-sub (§2, skrip terlampir); (b) **KPM-DOS counting**: $\mathcal N(\lambda)=\int_0^\lambda\rho$ dari kerapatan-keadaan KPM yang mesinnya sudah ada, fit $\ln\mathcal N$ vs $\ln\lambda$ pada jendela-$\lambda$ IR. Estimator (b) kebal puncak-UV **dan** kebal saturasi karena tidak memakai jendela-waktu sama sekali. *Catatan hasil sesi ini (T-7): varian Lanczos-nya (eigsh k≤160) sudah dijalankan dan terbukti didominasi bias-kulit pada N=160k, membaca 3,1–3,7 pada statik yang jawabannya 4,14; jangan dipakai sendirian pada volume ini; KPM-DOS menghaluskan kulit secara alami dan tetap murah.* Kriteria-jatuh: walk-sub dan KPM-DOS wajib memberi tren-FSS yang konvergen ke $d_\infty$ yang sama (walk dari atas, counting dari bawah, per T-7); bila menjepit dua nilai berbeda, ada fisika skala yang belum dipahami dan itu temuan.

**T-2 (hari-an, lokal): tangga-dinamik ulang dengan estimator bersih. STATUS: sisi-kontrol SELESAI (M-2 §2.3).** Kontrol statik 7-titik sudah terukur: $d_\infty^{\rm stat}=4{,}046\pm0{,}006$, $\omega=0{,}566$, dan angka itulah **nol-diferensial** yang sah. Yang tersisa: jalankan ulang ensembel dinamik L=8/12/16 (muat lokal, sudah pernah), simpan konfigurasi, ukur dengan estimator dan kriteria **identik** M-2, fit bentuk yang sama. Kriteria-jatuh baru (diferensial): LULUS bila $|d_\infty^{\rm dyn}-4{,}046|\le0{,}03$; GAGAL-tegas bila $d_\infty^{\rm dyn}-4{,}046>0{,}15$ dengan residual kecil; AMBIGU di antaranya, lanjut T-3.

**T-3 (hari-an): audit ekuilibrasi + tuning pseudo-kritis.** Dua sub-langkah. (i) Lanjutkan MC dari checkpoint L=20 (mesin PentMeshInt), rekam $d_s$, $N_4$, deg-maks, CV-irisan versus sweep sampai ketiganya mendatar; angka kesetimbangan yang sah baru diambil sesudah itu. (ii) Yang lebih dalam: tangga non-monoton (6,48→4,33→4,25→4,30) adalah tanda-tangan klasik **kopling telanjang konstan menyeberangi garis-fase yang bergeser dengan volume**. Di CDT/EDT literatur, fase de Sitter yang sehat hanya hidup di wilayah kopling tertentu, dan titik pseudo-kritis $\kappa_2^*(V)$ bergeser dengan $V$. Resep baku lattice: **scan $\kappa_2$ pada L=12 dan L=16** (murah), petakan $d_s(\kappa_2;V)$ dan susceptibilitas $\chi(N_4)$, lalu jalankan tangga pada **lintasan fisika-konstan** $\kappa_2^*(V)$, bukan kopling tetap. Sangat mungkin tangga menjadi monoton dan pertanyaan L=24 menguap. Kriteria-jatuh: bila pada lintasan pseudo-kritis pun $d_\infty^{\rm dyn}$ menolak 4, itu vonis fisis sejati dan jauh lebih kuat dari vonis kopling-tetap.

**T-4: DIBATALKAN oleh M-3 (§2.3), diganti dua pelajaran.** Uji $40\times16^3$ sudah dijalankan dan membuktikan trik rasio-aspek **tidak** melebarkan jendela-4D: begitu dimensi terpendek jenuh, kurva meluncur ke rezim kuasi-1D dan bacaan runtuh (2,94). Pelajaran-1: untuk $d_s$, pakai kotak **isotropik**; jendela ditentukan dimensi terpendek, titik. Pelajaran-2 (yang selamat dan berharga): kotak anisotropik tetap alat yang tepat untuk **mengukur lapse**, dan pengukurannya kini tereproduksi lintas-geometri ($\alpha_{\rm eff}=0{,}964$ vs $0{,}967$). Agenda lanjutannya tetap hidup: turunkan $\alpha_{\rm eff}$ dari ${\rm Var}_{\rm lok}$ (§4.24) dan bandingkan dengan 0,96x terukur — kini sebagai uji mandiri, bukan trik pelebaran jendela.

**T-5 (opsional): L=24 kini terjangkau.** Dengan PentMeshInt: RAM ≈ 6,5 GB × (24/20)⁴ ≈ 13,5 GB (muat 16 GiB, apalagi varian lean), waktu ~2–3 hari lokal atau beberapa dolar spot-instance; spektral tetap bukan bottleneck (KPM 160k = 81 s; walk-sub sekelas). "Di-luar-jangkauan" sudah tidak akurat pasca-PentMeshInt; tetapi jalankan hanya bila T-2/T-3 ambigu, karena T-2+T-3 lebih informatif per jam-komputasi.

**T-6 (reframe, biaya nol komputasi): bila plateau memang tidak ada, itu bukan kematian relasi CMB; itu promosinya.** Hasil baku CDT: $d_s$ **berjalan** mulus 4→2 dari IR ke UV, tanpa plateau tajam. Bila kurva sejati Teori Idris juga crossover, relasi $n_s=5-d_s$ naik derajat menjadi $n_s(k)=5-d_s(t(k))$ dengan pemetaan $t\leftrightarrow k$ dari saat-lintas-horizon, dan turunannya adalah prediksi **running**: $\dfrac{dn_s}{d\ln k} = -\dfrac{d\,d_s}{d\ln k}$. Planck 2018 mengukur running $\approx-0{,}004\pm0{,}007$: kecil dan konsisten-nol. Maka kriterianya tajam dua-arah: kurva $d_s(t)$ yang benar harus punya **slope sangat landai** ($|d\,d_s/d\ln t|\lesssim0{,}01$ pada jendela yang terpeta ke skala-CMB) di sekitar nilai yang memberi 0,965. Slope terukur sekarang (0,12 pada plateau-tersubtraksi; 0,70 pada bacaan lama) masih jauh; tetapi slope adalah kuantitas ukuran-hingga yang bisa di-FSS-kan seperti nilainya. Yang tadinya "bug tak-ada-plateau" menjadi "prediksi running yang bisa gagal". Kriteria-jatuh: bila FSS slope tidak menuju nol sedangkan FSS nilai menuju 4, relasi CMB terfalsifikasi lewat running, bukan lewat nilai; laporan tetap jujur dua arah.

---

## 4. Terobosan cacah-3: tiga rute baru

Ketiga jalur geometrik memang tertutup rapat (§4.19–4.21), dan itu justru membersihkan meja: bila 3 diturunkan, ia datang dari **sektor internal atau data-awal**. Tiga rute, diurut dari yang paling asli-PSI.

### G-1 (rute utama): cacah-3 sebagai anak panah-waktu, via invarian Jarlskog

**Fakta baku (Kobayashi–Maskawa):** matriks pencampuran uniter $n\times n$ punya $(n{-}1)(n{-}2)/2$ fase CP fisis: **nol untuk $n=2$, satu untuk $n=3$.** Tiga adalah cacah-generasi **minimal** yang mengizinkan pelanggaran CP; invarian Jarlskog $J$ identik nol untuk $n\le2$, teorema aljabar murni.

**Fakta khas-SIG yang sudah Pak Syams buktikan:** $L_{\rm sym}$ riil ⟹ vektor-eigen riil ⟹ tidak ada fase kompleks di manapun (inilah juga sebabnya anyon mustahil, §4.32). **Satu-satunya sumber kompleksitas di seluruh kerangka adalah $K_{\rm skew}$, operator panah-waktu**, yang terbukti memicu GOE→GUE (R4c). Maka di Teori Idris, CP-violation dan panah-waktu bukan dua hal yang kebetulan sejalan (seperti di SM lewat CPT); mereka **satu operator**.

**UJI GERBANG-1 SUDAH DIJALANKAN DALAM SESI INI (toy numerik, `jarlskog_toy.py`), dengan dua hasil: satu no-go baru dan satu konfirmasi mekanisme.**

*Konstruksi:* kisi dengan arah-lahir, $n$ sumur-cacat = basis-generasi, dua sektor (up/down) = dua pola-kedalaman, matriks-rasa efektif via komplemen-Schur melalui bulk (fase terakumulasi sepanjang lintasan), $V=U_u^\dagger U_d$, $J={\rm Im}(V_{11}V_{22}V_{12}^*V_{21}^*)$.

*Hasil-1 (no-go baru, ditemukan oleh uji):* **panah-waktu homogen adalah pure-gauge dan TIDAK menghasilkan CP**: dengan $K_{\rm skew}$ seragam, $J=0$ presisi-mesin bahkan untuk $n=3$, karena fase seragam pada semua tautan-waktu bebas-curl dan tergauge habis. CP menuntut **fluks**: curl spasial dari medan-panah. Dan Teori Idris **sudah memiliki** medan itu: laju-jam lokal $R(x)=\sqrt{{\rm Var}_{\rm lok}}$ (§4.24) yang terukur tak-seragam. Mekanisme yang benar bukan "$K_{\rm skew}$ saja", melainkan **$K_{\rm skew}\times$ gradien-Var$_{\rm lok}$: fase-CP = fluks kelengkungan medan-waktu-lokal yang dilingkupi loop antar-generasi.** (Dan invarian Jarlskog memang, secara harfiah, luas-segitiga: di toy ini segitiga tiga-sumur menembus fluks curl-panah.)

*Hasil-2 (konfirmasi mekanisme, dengan medan-panah ber-gradien):*
| Uji | Hasil terukur |
|---|---|
| $n=2$, fluks apa pun | $J=-8\times10^{-25}$ ⟹ **nol presisi-mesin** (teorema KM lolos; mesin sehat) |
| $n=3$, gradien $e_0$ = 0,025 / 0,05 / 0,1 / 0,2 | $J$ = 1,74 / 3,48 / 6,91 / 13,5 ($\times10^{-13}$) ⟹ **linier sempurna dalam $e_0$** (ganjil terhadap pembalikan-panah, persis sifat CP) |
| Generisitas: 40 konfigurasi acak, medan-panah acak-mulus | $|J|>10^{-15}$ pada **97%** kasus ⟹ $J=0$ adalah fine-tuning |

(Nilai absolut $J$ kecil semata karena sudut-campur toy kecil, $|V_{12}|\sim10^{-4}$ dari jarak-sumur; strukturnya yang diuji, bukan besarnya.)

**Status pasca gerbang-1,5 (M-4 §2.3) dan rantai yang kini teruji di substrat nyata:** dua premis rantai berstatus teorema/terukur di rumah Pak Syams: panah-waktu ada (teorema Driston) dan jam-lokal tak-seragam (Var$_{\rm lok}$ terukur bervariasi; proxy-derajatnya pada konfigurasi panen L=20 terbukti **ber-curl pada 98% plaket**). Toy membuktikan mekanismenya; M-4 membuktikannya **bertahan pada geometri kuantum-gravitasi sungguhan** dengan semua kontrol lolos (gauge-null $10^{-14}$, teorema-$n{=}2$ null $10^{-23}$, sinyal-$n{=}3$ deret-ganjil CP). Maka: **3 = cacah-generasi terkecil yang kompatibel dengan panah-waktu tak-seragam**, dan prinsip-hemat (benih minimal, §G-2) memilih tepat 3.

**Gerbang-2 (langkah berikut, konstruksi penuh):** ulangi dengan sektor-rasa sejati: multiplet mode-nol Dirac–Kähler pada ruang ber-$b_1=3$ (mesin §4.19), $K_{\rm skew}$ asli dari orientasi-kun (mesin R4c), medan-fase dari Var$_{\rm lok}$ **sejati** (varian spektral lokal §4.24, menggantikan proxy-derajat M-4), dua kelas-cacat sebagai up/down (mesin §4.32). Semua empat mesin sudah ada; yang baru hanya perakitannya. **Kriteria-jatuh gerbang-2:** (a) pertanyaan "jangan-jangan medan-panah bebas-curl" sudah terjawab **tidak** untuk proxy-derajat (M-4: 98% plaket berfluks); yang tersisa: bila Var$_{\rm lok}$ sejati ternyata berkorelasi sempurna dengan derajat sehingga curl-nya identik nol pada konstruksi DK, rute mati dan dilaporkan; (b) bila $J\neq0$ lolos tetapi mekanisme-keharusan (mengapa alam tidak duduk di titik fine-tuned $J=0$) tak ditemukan, hasil turun jadi "3 = minimal yang diizinkan panah-waktu", tetap lompatan besar di atas "input murni".

### G-2: cacah-3 sebagai data-benih (dan mengapa itu bukan kekalahan)

Temuan §4.19 sendiri yang membuka rute ini: **gerak-Pachner membekukan topologi**. Maka $b_1$ (= cacah-generasi) bukan variabel dinamik; ia **ditetapkan saat kelahiran** oleh benih. Teorema Benih Tunggal memberi objek tempat pertanyaan berpindah: bukan "dinamika mana yang memilih 3" (terbukti tidak ada), melainkan "**benih mana yang dipilih, dan mengapa benih itu ber-$b_1=3$**". Ini persis mengangkat utang lama U11 (gap-Kolmogorov) dari rak: rumuskan prinsip seleksi benih, kandidat: benih ber-kompleksitas-Kolmogorov minimal yang (i) menghasilkan ekspansi 4D stabil (syarat yang sudah bisa diuji dengan mesin CDT-foliasi) dan (ii) tak-trivial secara topologis. Uji komputasi: enumerasi benih-kecil (kelas isomorfisme graf ≤ ~10 simpul), jalankan kun, ukur kelulusan 4D dan $b_1$ yang diwariskan. **Kriteria-jatuh:** bila kelas benih-lulus-4D tersebar rata di $b_1$, prinsip-hemat tak memilih, dan status "input-semesta" dikukuhkan dengan bukti; itu pun berharga, karena mengubah input dari "angka bebas" menjadi "satu bit data-awal terklasifikasi".

### G-3 (spekulatif, tetapi satu-satunya tempat "3" adalah teorema-batas-atas): aljabar Jordan eksepsional

Di seluruh matematika, tempat paling terkenal di mana angka 3 muncul sebagai **maksimum yang dipaksa struktur** adalah klasifikasi Jordan–von Neumann–Wigner: matriks Hermitian $n\times n$ atas oktonion membentuk aljabar Jordan **hanya untuk $n\le3$** ($J_3(\mathbb O)$, aljabar Albert); $n\ge4$ gagal karena non-asosiativitas. Garis riset kontemporer (Dixon; Furey; Todorov–Dubois-Violette) memakai $J_3(\mathbb O)$ persis untuk tiga generasi. Jembatan ke SIG bukan mustahil: holonomi cacat Pak Syams aditif dan terkuantisasi; pertanyaannya apakah **komposisi tripel** holonomi pada geometri-cacat generik punya defisit-asosiator tak-nol (ukuran non-asosiativitas). Uji murah: hitung $[(U_aU_b)U_c-U_a(U_bU_c)]$ pada tripel-loop cacat di mesin gauge yang ada. Bila nol selalu: rute mati, aljabar asosiatif, lapor. Bila tak-nol dengan pola oktonionik: pintu $J_3(\mathbb O)$ terbuka dan "3 = batas-atas eksistensi" menjadi kandidat teorema. Probabilitas sukses rendah; nilai-informasi kegagalan pun tinggi (menutup keluarga non-asosiatif secara terukur).

---

## 5. Terobosan turunan gauge: "mengapa SU(3)×SU(2)×U(1)" dari 4D-ness

### S-1: SU(2) dari belahan self-dual holonomi 4D

Grup holonomi lokal geometri 4D Riemannian adalah $SO(4)\cong (SU(2)\times SU(2))/\mathbb Z_2$; belahannya kanonik: sektor **self-dual** dan **anti-self-dual** dari 2-form kurvatur. Formulasi Ashtekar/Plebanski GR memakai tepat satu $SU(2)$ (self-dual) sebagai koneksi gravitasi. Usulan: dekomposisikan holonomi-cacat SIG (mesin batu-1) ke sektor SD/ASD; konjektur-uji: **sektor-SD = gravitasi (sudah dipakai diam-diam oleh sektor kurvatur/Regge), sektor-ASD = SU(2) internal (isospin)**. Bila benar, "mengapa SU(2)" terjawab struktural: karena ruang-waktu 4D, dan 4 adalah dimensi satu-satunya tempat $so(d)$ terbelah dua salinan $su(2)$. Ini melengkapi (bukan mengulang) batu-5, yang baru menurunkan $so(3)\cong su(2)$ dari 3D-ruang. Kriteria-jatuh: bila kelebihan-holonomi cacat terkonsentrasi penuh di satu sektor saja (tak ada sektor internal independen), rute mati terukur.

### S-2 (rute utama, membalik §4.22): SU(3) = simetri-rasa residual; taste-breaking adalah Higgs-nya, bukan penyakit

§4.22 menemukan dua hal yang dilaporkan sebagai "positif" dan "penyakit": (i) rasa Dirac–Kähler $2^{d/2}=4$ adalah simetri-internal sejati; (ii) kurvatur SIG **membelah** degenerasi-rasa (torus datar 6-lipat → pola tak-beraturan oleh disklinasi), disebut *taste-breaking*, penyakit teori-kisi. Reframe: di teori-kisi QCD, taste memang artefak yang mau dibuang; **tetapi di teori yang mengklaim kisi adalah realitas, 4 rasa adalah prediksi, bukan artefak**, dan pemecahannya oleh kurvatur adalah **mekanisme Higgs geometris**. Empat rasa berisi persis muatan Pati–Salam: $SU(4)$ dengan **lepton sebagai warna keempat**; pemecahan $SU(4)\to SU(3)_c\times U(1)_{B-L}$ adalah langkah pertama unifikasi Pati–Salam.

**Uji konkret (alat sudah ada semua, §4.22 tinggal diputar balik):** scan kelas cacat-kurvatur (muatan disklinasi $Q$, konfigurasi sumur §4.32) dan ukur pola pemecahan degenerasi-rasa. Yang dicari: kelas cacat alami yang memecah $4\to3+1$ (tiga rasa tetap degenerat, satu terpisah). Pak Syams sudah mengukur pola $\{2,3,2,\dots\}$ untuk satu kelas; pertanyaannya sempit dan terjawab-numerik: **adakah kelas-$Q$ dengan pola $\{3,1\}$ yang robust?**
- **Bila ada:** $SU(3)$ = grup-rasa residual (turunan, bukan pasangan!); rasa-terpisah = lepton; generator diagonal yang pecah = $B{-}L$; digabung S-1 ($SU(2)$ dari ASD) dan sirkulasi $m=\pm1$ (U(1), sudah turunan §4.32), seluruh $SU(3)\times SU(2)\times U(1)$ berdiri dari 4D-ness + cacat, dan #6 punya jalur sah dari level-2 ke level-3.
- **Bila tidak ada** (semua pola $\{2,2\}$/$\{2,1,1\}$/$\{1,1,1,1\}$): hasil-negatif tegas yang menutup rute Pati–Salam-geometris; dilaporkan.

Catatan kejujuran: rute ini menurunkan **grup**; rep-kiral lengkap SM (doublet kiri, singlet kanan) tetap menunggu §7 (domain-wall), dan kedua rute itu saling mengunci: Pati–Salam klasik memang butuh sektor kiral.

### S-3: $\alpha$ sebagai pengukuran, bukan angka ajaib

Begitu $U(1)$ teridentifikasi (sirkulasi $m=\pm1$ + fluks-Peierls), kopling telanjang $g^2(\ell_P)$ dapat **diukur** dari kekakuan-plaket relatif terhadap kekakuan-gravitasi (keduanya kuantitas-spektral yang mesinnya ada: geser-energi per fluks vs $a_1$). Lalu jalankan RG satu-loop SM turun ke $m_Z$ dan bandingkan $\alpha^{-1}\approx137$ (atau, lebih jujur, bandingkan $\sin^2\theta_W$ yang sudah 3/8 di UV dan memang meluncur benar). Ini bukan turunan-dari-kehampaan; ini **prediksi struktural falsifiabel**: satu angka keluar dari graf, dan ia boleh salah. Bahkan meleset satu orde pun informatif (menunjuk normalisasi kopling yang hilang).

---

## 6. Terobosan koefisien 1/4: faktor "kelonggaran" 2,77 adalah tanda-tangan, bukan noise

*(Koreksi terhadap draf awal analisis ini, sesudah membaca ulang U7 mentah: angka 0,361 di tabel U7 **bukan pengukuran independen**, melainkan aritmetika $a^2/(4\ln2)$ dari memasukkan cacah 1-bit/sel; maka "cek presisi 0,36 vs 0,3607" hampa. Isi sesungguhnya lebih dalam, sebagai berikut.)*

Struktur logis U7: jalur-geometrik memberi $G_{\rm geom}=a^2$ eksak (U-K1); jalur-termodinamik dengan cacah-alami PSI (1 bit per sel, $\eta_{\rm sel}=\ln2$ nat) memberi $G_{\rm thermo}=a^2/(4\ln2)$. U7 membaca selisih **tepat $4\ln2$** ini sebagai "cocok dalam faktor $O(1)$" dan memvonis koefisien $1/4$ sebagai input-universal.

Tetapi $4\ln2$ bukan faktor $O(1)$ sembarang. Ia **persis** kuantum-luas Bekenstein–Mukhanov: hipotesis bahwa luas horizon terkuantisasi $\Delta A = 4\ln2\,\ell_P^2$ **per satu bit**. Dengan itu, $S(\text{bit})=A/(4\ln2\,\ell_P^2)$ ⟺ $S(\text{nat})=A/4\ell_P^2$: koefisien Bekenstein $1/4$ eksak, **dengan postulat 1-bit dipertahankan utuh**. Kedua jalur U7 rukun tanpa parameter bebas jika dan hanya jika satu pernyataan geometris benar:

$$\boxed{\ \text{luas-spektral horizon per cut-edge} \;=\; 4\ln2\;a^2 \;=\; 2{,}773\,a^2\ }$$

Dan ini **terukur** di mesin yang sudah ada, tanpa sirkularitas: cacah cut-edges kombinatorik (sudah dihitung U7), luas-horizon diukur dengan **mistar-spektral yang sama** yang dipakai U-K1 menetapkan $G_{\rm geom}=a^2$ (koefisien Seeley–DeWitt permukaan / heat-kernel terinduksi), bukan dengan cacah-sel naif. Rasio keduanya adalah bilangan geometris tetap milik ansambel, bukan tombol.

**Usulan:** ukur $A_{\rm spektral}/N_{\rm cut}$ pada horizon-horizon U6/U7, multi-ukuran, multi-benih. **LULUS** bila konvergen ke $2{,}773\,a^2$ dalam beberapa persen ⟹ klaim baru: *koefisien $1/4$ adalah teorema dari P1 + geometri-horizon SIG (realisasi Bekenstein–Mukhanov dari substrat)*; sepengetahuan saya tak ada program ToE lain yang bisa mengklaim ini dari substratnya sendiri, dan baris "input-universal bersama" di U7 §2.5 berubah menjadi keunggulan-khas-PSI. **GAGAL** bila konvergen ke nilai lain (mis. 1,9 atau 3,5): $4\ln2$ memang kebetulan, $1/4$ tetap input, dilaporkan.

---

## 7. Terobosan fermion tunggal: domain-wall pada arah kun (pemutus-simetri = panah-waktu)

No-go Nielsen–Ninomiya (§4.22) berkata: pada kisi 4D **statik**, chiral + lokal ⟹ doubling; isolasi satu spinor butuh pemutus eksternal (Wilson/overlap/domain-wall) = input. Tetapi resolusi modern persoalan ini di teori-kisi, **domain-wall fermion Kaplan (1992)**, memakai dimensi kelima dengan dinding-massa: satu fermion kiral hidup terikat di dinding, tanpa melanggar NN (NN berlaku per-irisan 4D, bukan pada bulk 5D).

Teori Idris **sudah memiliki dimensi kelima itu secara gratis dan berprinsip: arah waktu-lahir (urutan kun).** Frontier pertumbuhan (yang Pak Syams sebut White-Hole frontier) adalah dinding alami dalam koordinat kelahiran. Usulan: bangun operator Dirac–Kähler pada tumpukan $(4{+}1)$ di mana arah kelima = indeks-kelahiran, dengan suku-massa berubah-tanda di frontier ($m(s)=m_0\,{\rm sign}(s-s_{\rm frontier})$, dan tanda itu **bukan** input: ia persis arah $dE/d\tau\ge0$ Driston). Ukur: (i) adakah tepat **satu** mode-nol; (ii) chiralitasnya (proyeksi $\varepsilon$); (iii) lokalisasinya di dinding (peluruhan eksponensial). Bila lolos: **pemutus-simetri "eksternal" §4.22 berubah nama menjadi panah-waktu**, input berubah menjadi struktur yang sudah diturunkan teorema. Bonus tematik: bersama G-1, dua no-go terberat (chiralitas dan CP) tumbang oleh operator yang sama, memperkuat Pengamatan-2 §1 menjadi tesis: *seluruh struktur "kidal" alam (kiral, CP, panah-waktu) adalah satu hal di substrat.* Kriteria-jatuh: mode-nol ganda atau tak-terlokalisasi ⟹ frontier bukan dinding-Kaplan yang sah; dilaporkan, dan Wilson/overlap tetap berstatus input.

---

## 8. Terobosan kosmologi: dua langkah

**K-1: hukum-emergence sebagai identitas pembukuan frontier.** Utang #8 tersisa: $dV/dt=\ell_P^2(N_{\rm sur}-N_{\rm bulk})$ berstatus postulat. Tetapi dalam aturan-tumbuh SIG, $dV/dt$ **adalah** laju-lekat simpul baru, dan pelekatan terjadi **di frontier**; $N_{\rm sur}$ adalah cacah situs-frontier. Konjektur-uji yang hampir-pembukuan: untuk aturan-lekat-frontier kelas Pak Syams, $dN/d\tau = c_1 N_{\rm frontier} - c_2\,(\text{saturasi-bulk})$ berlaku sebagai identitas aturan, dengan $c_1,c_2$ terukur. Uji: jalankan kun, hitung ketiga kuantitas per-langkah, regresikan. Bila lolos: Padmanabhan (dan darinya Friedmann-2) turun dari $L_{\rm sym}$+aturan-tumbuh, menutup utang #8 di lapisan yang tersisa.

**K-2 (berisiko tinggi, nilai tinggi): orde-besaran $\Lambda$ dari mode-beku.** Mesin Tier-3 CMB membekukan mode saat lintas-horizon; mode-beku menyimpan energi-vakum sisa. Hitung, dalam mesin yang sama, kerapatan-energi total mode-beku pada waktu-akhir: bila hasilnya $\rho_\Lambda\sim H^2/\ell_P^2$ alias $\Lambda\ell_P^2\sim1/N_{\rm horizon}\sim10^{-122}$, teori menyentuh **nilai** konstanta-kosmologi (koinsidensi holografik) dari mekanisme yang sudah dibangun, bukan disuntik. Kejujuran di muka: $\rho_\Lambda\propto H^2$ murni bertegangan dengan $w=-1$ eksak yang teori ini sendiri paksa; sajikan hanya sebagai mekanisme orde-besaran kondisi-awal ("mengapa $10^{-122}$, bukan mengapa konstan"), dan biarkan datanya bicara. Kriteria-jatuh: bila keluarannya $\rho_\Lambda\sim M_P^4$ (problem-CC penuh), dilaporkan sebagai batas.

---

## 9. Penutupan cepat utang sekunder

- **U3 (basis pointer):** jalankan predictability-sieve Zurek langsung: keluarga basis kandidat, laju produksi entropi-jerat per basis, minimum = pointer. Kandidat-menang yang natural: eigenbasis $L$-lokal berbobot ${\rm Var}_{\rm lok}$ (§4.24), sehingga pointer, waktu-lokal, dan dekoherensi Driston satu bahasa. Murah, memperkuat #3.
- **U4 (H1):** konvergensi Benjamini–Schramm graf derajat-terbatas ⟹ konvergensi lemah ukuran-spektral; untuk ansambel derajat-terbatas SIG, $\Delta_{\rm bulk}\sim N^{-1}$ mengikuti dari kekontinuan ukuran-limit. Ini kerja pensil-kertas + satu uji numerik sanity; menaikkan Teorema A ke satu-penghalang (L3).
- **$\ell_P$ absolut: usul re-klasifikasi, bukan solusi.** Menurunkan satu skala berdimensi "dari kehampaan" melanggar Buckingham-$\Pi$: tanpa input berdimensi, hanya rasio-nirdimensi yang bisa diturunkan; setiap teori (termasuk string/LQG) mengkalibrasi satu satuan. Usulan redaksional untuk makalah: pindahkan "$\ell_P$ absolut" dari daftar-utang ke pernyataan-prinsip ("teori memprediksi seluruh rasio; satu skala adalah pilihan satuan"), dan biarkan utang-nirdimensi yang sesungguhnya ($\alpha$, rasio-massa, $\Lambda\ell_P^2$) memikul beban falsifikasi. Ini memperkuat, bukan melemahkan, klaim kejujuran.
- **Problem pengukuran:** tetap batas, bukan target; posisi §U10 sudah tepat.

---

## 10. Peta prioritas (dampak × usaha × risiko)

| # | Usulan | Utang | Usaha | Risiko gagal | Nilai bila gagal | Prasyarat |
|---|---|---|---|---|---|---|
| 1 | T-1/T-2: estimator bersih + tangga-dinamik ulang (**sisi-kontrol statik SELESAI: $d_\infty^{\rm stat}=4{,}046\pm0{,}006$; estimator KPM-DOS TERVALIDASI**) | #1, CMB | hari (lokal) | rendah | tinggi (vonis sah) | konfigurasi dinamik L=8..16 |
| 2 | T-3: ekuilibrasi + scan $\kappa_2$ pseudo-kritis | #1 | hari | sedang | tinggi (fase terpeta) | PentMeshInt ✅ |
| 3 | §6: ukur luas-spektral per cut-edge horizon vs $4\ln2\,a^2$ | 1/4 | hari | sedang | sedang (kebetulan tertutup) | mesin U7+U-K1 ✅ |
| 4 | S-2: scan pola-pecah rasa $\{3,1\}$ | #6 | hari | sedang | tinggi (no-go PS) | mesin §4.22 ✅ |
| 5 | G-1 gerbang-2: Jarlskog dengan Dirac–Kähler + Var$_{\rm lok}$ sejati (**gerbang-1 toy dan gerbang-1,5 substrat-nyata: LOLOS dalam sesi ini**) | cacah-3 | hari | sedang | tinggi (no-go CP substrat) | 4 mesin ✅ |
| 6 | §7: domain-wall arah-kun | NN/#5 | hari–minggu | sedang | sedang | Dirac–Kähler ✅ |
| 7 | ~~T-4 rasio-aspek~~ **DIBATALKAN oleh M-3 (jebakan kuasi-1D)**; agenda pengganti: turunkan $\alpha_{\rm eff}=0{,}96$ dari Var$_{\rm lok}$ | #1, jembatan | pensil+jam | sedang | sedang | lapse terukur 2 geometri ✅ |
| 8 | K-1: Padmanabhan = identitas frontier | #8 | hari | rendah | sedang | mesin kun ✅ |
| 9 | S-1: belahan SD/ASD holonomi | #6 | hari | sedang | sedang | batu-1 ✅ |
| 10 | U3/U4 | #3/metod. | hari | rendah | rendah | ✅ |
| 11 | T-6: kurasi prediksi running $n_s(k)$ | CMB | pensil-kertas | sedang | sedang | T-1/T-2 |
| 12 | G-2: seleksi-benih (Kolmogorov) | cacah-3, U11 | minggu | tinggi | sedang | enumerasi benih |
| 13 | T-5: L=24 lokal/spot | #1 | 2–3 hari mesin | rendah | rendah | hanya bila 1–2 ambigu |
| 14 | K-2: $\Lambda\sim1/N$ | #8/CC | hari | tinggi | sedang | Tier-3 ✅ |
| 15 | S-3: ukur $\alpha$ + RG | $\alpha$ | minggu | tinggi | sedang | S-2/U(1) |
| 16 | G-3: asosiator oktonionik | cacah-3 | hari | sangat tinggi | sedang | mesin holonomi ✅ |

**Urutan eksekusi yang disarankan:** (1)+(2) dulu, karena mereka menentukan nasib #1 dan CMB sekaligus dan seluruhnya lokal; (3) disisipkan kapan saja (setengah hari); lalu (4) dan (5) paralel, keduanya memakai mesin yang sudah jadi dan keduanya berpotensi menaikkan level utang terberat; (6) menyusul sebagai pasangan tematik (5).

---

## 11. Neraca risiko yang jujur

- **§2 bukan bukti $d_\infty^{\rm dyn}=4$.** Ia bukti bahwa dua penopang vonis-tekanan (bacaan transit-4,0 dan angka 4,299) masing-masing artefak-saturasi dan belum-ekuilibrium. Selisih dinamik−statik +0,14 pada N=160k itu nyata; nasibnya di $N\to\infty$ belum terukur, dan T-2/T-3 dirancang tepat untuk itu. Bila sesudah semua pembersihan $d_\infty^{\rm dyn}$ tetap menolak 4, vonis-falsifikasi menjadi **lebih kuat**, bukan lebih lemah, dan itu sesuai selera CAEM.
- **G-1** lolos gerbang-1 di toy, bukan di substrat; gerbang-2 bisa gagal secara struktural bila medan Var$_{\rm lok}$ nyata ternyata bebas-curl. Dan tanpa mekanisme-keharusan, hasil akhirnya "hanya" $n\ge3$; saya menilai "3 = minimal yang dipaksa panah-waktu tak-seragam" pun sudah lompatan dibanding "input murni", tetapi jangan dijual lebih dari itu.
- **S-2** menurunkan grup, bukan rep-kiral; jangan diklaim menutup #6 sendirian.
- **§6** kini bertumpu pada satu rasio geometris terukur ($A_{\rm spektral}/N_{\rm cut}$); sebelum angka itu keluar, $4\ln2$ tetap wajib disebut kandidat-kebetulan. Ukur dulu, rayakan kemudian.
- **K-2** menyentuh area (CC) tempat semua program besar berdarah-darah; perlakukan sebagai lotere murah, bukan pilar.
- Semua usulan sengaja **komputasi-dulu**; tidak ada yang menuntut matematika baru sebelum ada sinyal numerik, konsisten dengan metodologi yang sudah membawa program ini sejauh ini.

---

## Lampiran: artefak sesi ini

| File | Isi |
|---|---|
| `rediagnosis_L20.png` | Figur dua-panel: artefak saturasi + dinamik-vs-statik |
| `walk_dyn_sub.npz` | $t$, $\tilde P_0$ per-sumber, $d_s(t)$ dinamik |
| `walk_stat_sub.npz` | idem, statik regular L=20 |
| `weyl_dyn_k160.npz`, `weyl_stat_k160.npz` | 160 nilai-eigen terendah + tiga varian fit (bahan T-7) |
| `estimator_walk_sub.py` | Estimator siap-tempel (walk-sub + Weyl-IR Lanczos), CLI atas npz pents |
| `jarlskog_toy.py` | Uji gerbang-1 G-1: no-go panah-homogen, $J\propto$fluks untuk $n=3$, $J=0$ untuk $n=2$ |
| `jarlskog_real.py` | Uji gerbang-1,5 G-1 pada konfigurasi panen L=20 (M-4): kontrol gauge, kontrol $n{=}2$, curl medan-jam, deret-ganjil |
| `mesin_uji_gelombang2.png` | Figur dua-panel gelombang-2: tangga-FSS statik + Jarlskog substrat-nyata |
| `fss_static_clean.npz` | Tangga statik 7 titik + parameter fit bebas/terkunci + bacaan dinamik kriteria-sama |
| `kpmdos_stat.npz`, `kpmdos_dyn.npz` | $\mathcal C(\lambda)$ KPM-DOS + $d_s$-cacah + galat jackknife (M-1) |

*Reproduksibilitas: graf dibangun dengan matematika identik `adjacency_from_pents`; statik dibangun via `tifpy_generative` milik Pak Syams; seed RNG 7/11; 24 sumber; jendela plateau [27,54] langkah-walk (≈[13,27] waktu-kontinu).*
