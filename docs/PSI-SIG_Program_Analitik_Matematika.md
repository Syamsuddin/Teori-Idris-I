# Program Analitik-Matematika Teori Idris — Analisis & Daftar Tugas

*Disusun 30 Juli 2026 dari inventaris dokumen (makalah v66, Daftar-Utang v66, Daftar-Falsifikasi
v26). Tujuan: menaikkan hasil-hasil yang kini berstatus NUMERIK-SAJA menjadi TEOREMA-BERSYARAT-JELAS
— sebagaimana CDT punya matriks-transfer dan causal-set punya teorema-konvergensi aksi-BD.*

---

## Bagian I — Analisis: di mana matematika Teori Idris berdiri sekarang

### Apa yang SUDAH berstatus teorema

Delapan Lema (§3.2b/c) — Spektral, Perron–Frobenius, Chung-[0,2], Stone, Tsirelson, Sylvester,
Fadell–Neuwirth, Orbit-Stabilizer. **Sifatnya: semuanya teorema-baku yang DIIMPOR** dan dijangkarkan
dengan batas-keberlakuan eksplisit. Itu kerja fondasi yang benar, tetapi harus dikatakan jujur:
belum ada SATU teorema yang khas-teori-ini (yang objeknya adalah keluarga-graf-kun atau
ensemble-dinamiknya sendiri). Seluruh hasil yang khas — $d_s\to4$, plateau, transisi GOE→GUE,
seleksi-4D — berstatus **pengukuran numerik**, sebagian dengan pra-registrasi, tidak satu pun
dengan bukti.

### Pembanding: apa yang program-lain capai secara analitik

| Capaian analitik | CDT / causal-set / RMT | Padanan di Teori Idris | Status |
|---|---|---|---|
| Matriks-transfer + refleksi-positivitas → Hamiltonian self-adjoint | CDT (Ambjørn–Jurkiewicz–Loll) | belum ada untuk ensemble $e^{-S_{BD}}$ foliasi | KOSONG |
| Diagram-fase dengan parameter-orde terbukti (crumpled/branched-polymer/de-Sitter) | DT/CDT sejak 1990-an | kriteria-fase justru GAGAL di §4.31c | KOSONG — dan sedang menyakiti |
| Teorema konvergensi aksi & d'Alembertian diskret→kontinu | causal-set (Benincasa–Dowker–Glaser) | aksi-BD dipakai, konvergensinya tidak dibuktikan untuk graf-kun | DIWARISI-TANPA-CEK |
| Estimator-dimensi dengan statistik terbukti | Myrheim–Meyer (causal-set) | $d_s$ lazy-walk: well-posed per-konfigurasi (Lema-2), varians & bias TIDAK ada teoremanya | SETENGAH |
| Universalitas bulk (local law, rigidity) | Erdős–Yau; Bauerschmidt–Huang–Knowles–Yau utk graf-reguler-acak | dipakai sebagai L3, belum diverifikasi hipotesisnya utk kun | BERSYARAT |
| Crossover GOE→GUE terparametri | Pandey–Mehta 1983 (analitik penuh) | Teorema A: numerik + mata-rantai tak-terukur (§4.11e) | BERSYARAT |
| Limit graf-sparse (local weak convergence) | Benjamini–Schramm; Bordenave–Lelarge | H1 lulus numerik; ketiadaan-atom GAGAL di subkelas | SETENGAH |

Kesimpulan analisis: **kesenjangan terbesar bukan pada ide, melainkan pada tiga jenis teorema yang
program-pembanding miliki**: (a) teorema-ensemble (matriks-transfer, fase), (b) teorema-limit
(konvergensi $N\to\infty$ dengan laju), (c) teorema-estimator (bias/varians alat-ukurnya sendiri).
Ketiganya adalah jenis yang membuat angka-numerik CDT dipercaya orang.

---

## Bagian II — Daftar Tugas (per-jenjang, disaring tiga-syarat)

Setiap tugas memuat: objek-matematis, rute-bukti dengan alat-baku yang relevan, apa yang naik-status
bila selesai, dan **titik-gagalnya** (falsifiabilitas > keindahan — sebuah "teorema" yang tak bisa
gagal berarti dirumuskan salah).

### JENJANG I — Teorema-limit & fondasi (prasyarat semua yang lain)

**T1. Konvergensi local-weak keluarga-kun (Benjamini–Schramm).**
- *Objek:* barisan graf-tumbuh $(G_N)$ dari aturan-kun; buktikan konvergensi ke limit unimodular.
- *Rute:* tunjukkan aturan-tumbuh punya kestasioneran-lokal (distribusi lingkungan-$r$ konvergen);
  unimodularitas via Mass-Transport-Principle. Alat: Aldous–Lyons, Benjamini–Schramm 2001.
- *Naik-status:* prasyarat T2, T8; sebab-(ii) U4 sebagian tertutup.
- *Titik-gagal:* bila distribusi lingkungan-$r$ TIDAK konvergen (aturan-tumbuh non-stasioner),
  seluruh program limit-sparse runtuh — dan itu harus dilaporkan.

**T2. Ketiadaan-atom ukuran-spektral-limit.**
- *Objek:* ukuran spektral harapan $\mu_\infty$ dari limit-BS; buktikan tak-beratom pada jendela-bulk.
- *Rute:* Bordenave–Lelarge (resolvent rekursif pada limit lokal-pohon) bila limit-kun lokal-pohon;
  bila tidak, teori operator pada graphing (Abért–Thom–Virág). §4.11e sudah memberi data-arah:
  keteraturan MENCIPTAKAN atom, jadi kuncinya membuktikan ketakteraturan-cukup dari aturan-tumbuh.
- *Naik-status:* $\beta=1$ (H1) naik dari terukur ke terbukti; U4 sebab-(ii) TUTUP.
- *Titik-gagal:* bila limit-kun punya komponen-periodik tersembunyi → atom → H1 hanya empirik.

**T3. Teorema kovariansi-spektral (U11 — utang tertua).**
- *Objek:* formalisasi "buta-latar": setiap observabel-teori adalah fungsi invarian-isomorfisme
  graf (spektrum + multiplisitas + basis-independen).
- *Rute:* definisikan aljabar-observabel $\mathcal{A}=C^*(L_{\rm sym})$; buktikan seluruh
  observabel-yang-dipakai ($d_s$, $\mathbb{D}$, $\langle r\rangle$, aksi-BD) terletak di
  aljabar-invarian di bawah aksi $\mathrm{Aut}(G)$ dan relabeling $S_N$. Kerja definisi + verifikasi,
  bukan kerja-dalam — tapi ia menutup lubang fondasi yang tertunda sejak sesi-awal.
- *Naik-status:* klaim "kovarian-KV" naik dari slogan ke lema.
- *Titik-gagal:* bila ada observabel-produksi yang TERNYATA bergantung-label (mis. lewat pemilihan
  simpul-awal walker), ia harus diganti versi ter-rata-rata — audit ini bisa menemukan cacat nyata.

**T4. Konsentrasi & self-averaging estimator $d_s$.**
- *Objek:* $\mathrm{Var}[d_s(G_N)]$ dan bias estimator lazy-walk.
- *Rute:* ketaksamaan McDiarmid/Efron–Stein terhadap perturbasi satu-langkah aturan-tumbuh;
  untuk bias: ekspansi heat-kernel dengan suku-koreksi finite-size eksplisit.
- *Naik-status:* pengukuran satu-seed (yang sekarang dipakai di banyak tempat, diakui di
  batas-jujur Serangan-1/3) mendapat pita-galat teoretis; disiplin lever/derau dapat rumus.
- *Titik-gagal:* bila varians TIDAK menyusut dengan $N$ (no self-averaging), seluruh angka
  satu-seed di makalah wajib diberi caveat-keras — hasil-negatif yang sangat informatif.

### JENJANG II — Teorema-ensemble (gaya-CDT; menyerang pilar #1 yang tertekan)

**T5. Matriks-transfer + refleksi-positivitas ensemble foliasi.**
- *Objek:* ensemble $Z=\sum_T e^{-S_{BD}(T)}$ pada triangulasi-terfoliasi; buktikan eksistensi
  matriks-transfer $\mathcal{T}$ positif → Hamiltonian $H=-\log\mathcal{T}$ self-adjoint.
- *Rute:* tiru konstruksi CDT (Ambjørn–Jurkiewicz–Loll): dekomposisi sandwich antar-irisan;
  positivitas dari struktur-refleksi aksi. Pertanyaan-kunci khas-Idris: apakah suku non-lokal
  §4.41 merusak refleksi-positivitas? (Bila ya — itu temuan besar, bukan kegagalan kecil.)
- *Naik-status:* dinamika naik dari "MC pada aksi" ke "teori dengan Hamiltonian"; jembatan-Lorentzian
  dapat fondasi non-Wick.
- *Titik-gagal:* aksi non-lokal bisa terbukti melanggar refleksi-positivitas → rute-Hamiltonian
  tertutup dan harus dicari formulasi lain. Terminal dua-ujung.

**T6. Parameter-orde fase-crumpled yang TERBUKTI (utang §4.31c yang mengeras).**
- *Objek:* buktikan pada ensemble-DT/foliasi: di fase-crumpled $d_H=\infty$ (atau $\deg_{\max}\sim N$)
  dan di fase-terentang $d_H<\infty$ — sehingga kriteria-fase punya dasar, bukan pemilihan-tangan.
- *Rute:* adaptasi argumen-entropi Kleitman–Rothschild (dominasi konfigurasi-pendek) untuk
  cacah-triangulasi; literatur DT 1990-an (branched-polymer $d_H=2$, crumpled $d_H=\infty$) memberi
  templat. Ini persis yang Serangan-1 tuntut: pembeda dari besaran yang TERBUKTI membedakan.
- *Naik-status:* C1 (vonis-CMB) keluar dari kebuntuan pemilihan-cabang; Tangga-FSS jadi bermakna.
- *Titik-gagal:* bila kedua cabang terbukti SATU fase (satu lintasan-crumpling, seperti yang data
  §4.31c sarankan), maka $d_s^{\rm dyn}=4{,}20$ bukan-fisis dan pilar #1 harus ditulis-ulang.

**T7. Ergodisitas & waktu-campur flip-Pachner terfoliasi.**
- *Objek:* buktikan rantai-MC flip-Pachner (dengan kendala-foliasi) ergodik pada kelas-topologi
  tetap, dan beri batas-bawah waktu-campur.
- *Rute:* ergodisitas Pachner utk PL-manifold baku; kendala-foliasi = pertanyaan-terbuka nyata
  (di CDT pun ini sebagian-terbuka — kesempatan kontribusi orisinal). Waktu-campur: konduktansi/
  perbandingan-Dirichlet.
- *Naik-status:* pelajaran-jam Serangan-1 ($\tau=$flip$/N_4$) naik dari heuristik ke teorema;
  "belum-setimbang vs fase-baru" bisa dibedakan berprinsip.
- *Titik-gagal:* bila rantai TAK-ergodik di kelas-foliasi, seluruh MC dinamik mengukur sektor,
  bukan ensemble — wajib dilaporkan dan mengubah tafsir semua run.

**T8. Teorema A via Pandey–Mehta (menutup U4 sebab-(i) secara analitik).**
- *Objek:* $H(\varepsilon)=L_{\rm sym}+i\varepsilon K_{\rm skew}$; buktikan parameter-crossover
  adalah $\Lambda=\varepsilon^2/\Delta_{\rm bulk}^2\cdot v^2$ dengan $v^2$ = varians elemen-matriks
  $K_{\rm skew}$ pada basis-eigen $L_{\rm sym}$ — lalu $\varepsilon_c\sim N^{-1/2}$ menyusul dari
  H1 + H2.
- *Rute:* ini analog langsung crossover Pandey–Mehta 1983 / Mehta Bab-14; yang perlu dibuktikan
  khas-Idris hanyalah **delokalisasi elemen-matriks $K_{\rm skew}$** (H2: $v_{\rm lokal}\sim N^{-1}$).
  Jauh lebih murah daripada mengukur $\varepsilon_c$ langsung yang derau-nya 43% (§4.11e).
- *Naik-status:* Teorema A tegak penuh bila T2+T8 selesai (tanpa perlu 30-seed numerik).
- *Titik-gagal:* bila $K_{\rm skew}$ terbukti TERLOKALISASI (elemen-besar terkonsentrasi di sedikit
  mode), $\varepsilon_c$ TIDAK berskala $N^{-1/2}$ dan Teorema A salah-bentuk.

**T9. Verifikasi hipotesis universalitas-bulk (L3) — dan kejujuran bila tak-tercapai.**
- *Objek:* periksa apakah keluarga-kun memenuhi hipotesis local-law Bauerschmidt–Huang–Knowles–Yau.
- *Catatan-jujur di muka:* hasil-baku butuh derajat$\to\infty$; untuk derajat-TETAP $2k=8$,
  universalitas-bulk adalah **masalah-terbuka di matematika**, bukan kelalaian teori. Tugasnya:
  (a) nyatakan ini eksplisit di makalah; (b) uji jalur-tengah derajat-tumbuh-lambat
  $k(N)\sim\log N$ bila aturan-kun mengizinkan.
- *Naik-status:* L3 berubah dari "diasumsikan diam-diam" ke "dinyatakan sebagai syarat dengan
  status-lapangan yang jujur".

### JENJANG III — Teorema-materi (spektrum-massa & cacat)

**T10. Teorema keadaan-terikat cacat-$q$.**
- *Objek:* buktikan $E_0(q)$ monoton, diskret, dan konvergen ke tepi-pita saat $q\to\infty$
  (sekarang: terukur di §4.38d, tanpa bukti).
- *Rute:* perturbasi-rank-hingga + komplement-Schur; interlacing Cauchy memberi diskretitas dan
  monotonisitas hampir-gratis.
- *Naik-status:* taksonomi-$q$ "parameter-free" naik dari pengamatan ke struktur.

**T11. Peluruhan-evanescent tanpa kisi: $\kappa$ via Combes–Thomas.**
- *Objek:* ganti derivasi-dispersi $\kappa=\mathrm{arccosh}(1-dE)$ (yang sah hanya di kisi-hiperkubik)
  dengan batas Combes–Thomas: peluruhan-eksponensial resolvent di luar spektrum-esensial, berlaku
  untuk graf TAK-TERATUR berderajat-terbatas — persis keluarga-kun.
- *Naik-status:* $\kappa$ terderivasi pada objek yang benar (bukan toy); $\sigma_\kappa$ dapat
  batas-analitik — prasyarat buka-ulang H3 Serangan-2 ($\sigma_\kappa<0{,}065$).
- *Titik-gagal:* Combes–Thomas hanya memberi batas-ATAS laju; bila konstanta-optimalnya jauh dari
  terukur, klaim "$\kappa$ terderivasi" tetap harus dilemahkan jadi "terbatas-analitik".

**T12. Klasifikasi pemetaan partikel$\to(q,n,R)$ sebagai masalah teori-representasi.**
- *Objek:* rumuskan U-Pemetaan-Partikel-Cacat (kini SATU-SATUNYA rute spektrum-massa pasca-§4.38i)
  sebagai dekomposisi representasi grup-simetri-cacat ($Z_3$ × holonomi) — supaya pemetaan-nya
  DIPAKSA struktur, bukan dipilih agar cocok.
- *Titik-gagal:* bila dekomposisi memberi cacah-multiplet yang salah, rute ini gugur — dan itu
  vonis yang tak bisa ditawar.

### JENJANG IV — Teorema-Lorentzian (larangan-Wick dijaga)

**T13. d'Alembertian diskret dengan teorema-konvergensi (jalan causal-set, bukan Wick).**
- *Objek:* operator $B$ Benincasa–Dowker–Glaser pada sprinkling-kun; buktikan (atau warisi dengan
  verifikasi-hipotesis) $B\to\Box$ pada limit-kontinu — sehingga sektor-Lorentzian punya operator
  dinamis sendiri, bukan analytic-continuation diam-diam dari $L_{\rm sym}$ Euclidean.
- *Naik-status:* jembatan-Lorentzian (kini terbuka jujur di §6) dapat fondasi; konsisten dengan
  prinsip tanpa-Wick profil ini.

**T14. Statistik estimator Myrheim–Meyer pada sprinkling-kun.**
- *Objek:* bias & varians $d_{MM}$ pada keluarga-sprinkling yang teori pakai (bukan hanya
  Minkowski-ideal) — menjangkar angka $d_{MM}=4{,}14$ yang sekarang tanpa pita-galat-teoretis.
- *Rute:* momen orde-dua cacah-relasi pada interval-kausal; literatur causal-set memberi alatnya.

---

## Bagian III — Urutan yang disarankan, dan aturannya

**Gelombang-1 (fondasi, murah, semuanya kertas+kalkulasi-ringan):** T3 → T1 → T4.
T3 dulu karena ia audit yang bisa MENEMUKAN cacat di observabel-produksi.

**Gelombang-2 (dua paralel):** T8+T2 (menegakkan Teorema A analitik) dan T6 (parameter-orde fase —
satu-satunya yang langsung menyentuh pilar #1 yang tertekan dan vonis-CMB).

**Gelombang-3:** T5, T7 (ensemble), T10–T11 (materi), T13–T14 (Lorentzian).

**Aturan yang mengikat semua tugas** (warisan §4.41f dan tiga Serangan):
1. Setiap "teorema" dirumuskan dengan **titik-gagalnya** tertulis sebelum bukti dicoba — teorema
   yang tak mungkin gagal adalah definisi terselubung.
2. Asumsi yang diwarisi dari literatur (BHKY, BDG, Pandey–Mehta) **diverifikasi hipotesisnya** pada
   objek-kun, bukan dikutip; bila hipotesis tak-terpenuhi, itu dilaporkan sebagai status, bukan
   disembunyikan di sitasi.
3. Numerik menyertai setiap bukti sebagai **uji-jatuh** (bukan ilustrasi): prediksi-kuantitatif
   teorema diuji dengan lever/derau dihitung di muka.
4. Dilarang merakit konstanta dari kombinasi $\pi/\ln2/\sqrt{\ }$ agar mendekati sasaran.
