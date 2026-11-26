# Dosir Kelahiran-4D — arah penurunan analitik untuk utang "Dimensi (awet→lahir)"

*Revisi-1: +K7 (target 3+1 Lorentzian, bukan 4-isotropik) atas koreksi-arah pengguna —
peringkat A/B ditukar.*

*Protokol `analitik-matematis`. Dokumen ini DOSIR-ARAH (belum eksekusi): memetakan utang d=4 ke
cabang matematika yang punya teorema "mengapa 4", menurunkan tiga rute serangan terperingkat, dan
menetapkan titik-gagal masing-masing SEBELUM eksekusi. Semua klaim diklasifikasi:
**[TEOREMA-IMPOR]** (baku, terverifikasi-aritmetik di sesi ini), **[PETUNJUK-INTERNAL]** (data
proyek, belum berteorema), **[HIPOTESIS-BARU]** (terbuka, wajib pra-registrasi sebelum diuji).*

---

## 1. Rekonstruksi utang — apa persisnya yang terbuka

Baris "Dimensi (awet→lahir)" di peta-jalan:

| tahap | status | isi |
|---|---|---|
| T3b·T4 awet | ✅ | refinement/Kuhn MENGAWETKAN benih $d{=}2,3,4$ |
| T5–T7 seleksi | ❌ | seleksi-statik GAGAL — dikunci NO-GO §4.40 |
| T8·T8d lahir | ✅ 2D+3D | $d{=}2$ dari kriteria-kurvatur $\kappa(v){=}0$; $d{=}3$ dari frontier $\propto r^{d-1}$ |
| Uji-tumpuk 4D | ✅ Euclid | $d_s{=}4{,}02$ via PERAKITAN (3D+tumpuk) — bukan kelahiran |

**Lubangnya tunggal dan tajam: tidak ada mekanisme yang MELAHIRKAN $d{=}4$ secara intrinsik.**
2D lahir dari prinsip (Gauss–Bonnet diskret: defisit-sudut nol), 3D lahir dari syarat-teknis
(frontier), 4D hanya dirakit. Yang dicari: analog prinsip-$\kappa$ untuk 4 — sebuah besaran yang
*istimewa* di $d{=}4$ secara teorema, bukan penyetelan.

## 2. Kendala-kendala yang SUDAH TERBUKTI — setiap kandidat wajib lolos keenamnya

- **K1 (no-go statik, §4.40):** fungsional spektral-statik buta-dimensi (momen terkunci
  $\langle\lambda\rangle{=}1$, $\langle\lambda^2\rangle{=}1{+}1/k$). Mekanisme WAJIB
  dinamis/proses.
- **K2 (dikotomi BD, §4.40b):** aksi Benincasa–Dowker membunuh crumpled-KR tapi MEMFAVORITKAN
  chain-1D. Mekanisme wajib menghukum chain secara intrinsik.
- **K3 (anti-tuning; pelajaran $\gamma_c$-drift dan pencabutan §4.41f):** tanpa parameter yang
  disetel; tanpa merakit konstanta; kopling harus terderivasi atau absen.
- **K4 (kelas ekor-berat, T1):** kun ber-$\alpha{=}1{,}32$, momen-2 divergen — asumsi
  derajat-terbatas GUGUR; ditambah T2: atom-kembar TUMBUH pada aturan-jitter-tetap. Setiap rute
  wajib menyatakan posisinya terhadap garpu-jitter.
- **K5 (sertifikasi T6):** klaim "4D lahir" disertifikasi lewat $d_H$: $B(r)\le Cr^4$ + diameter
  tumbuh-pangkat (T6b), BUKAN lewat $d_s$ satu-seed.
- **K6 (caveat T4):** setiap $d_s$ pada keluarga generatif = bacaan-jam kecuali multi-seed +
  bukti-jenuh.
- **K7 (target = 3+1 Lorentzian, BUKAN 4 isotropik) [ditambahkan atas koreksi-arah pengguna]:**
  "melahirkan 4" belum lunas sampai mekanismenya juga menjelaskan (i) pemisahan $3{+}1$ (satu
  arah berbeda-status dari tiga lainnya) dan (ii) jalur menuju tanda-metrik Lorentzian — atau
  secara eksplisit menyatakan keduanya sebagai utang-lanjutan terpisah. Kemenangan berupa ruang
  Euclidean-4D isotropik adalah KEMENANGAN-SEMU dan tidak menutup utang ini. Cacah-dimensi
  ($d_s$/$d_H$/$d_{MM}$) mengukur ruang-waktu SEKALIGUS: target 4 = manifold ruang-waktu
  ber-struktur $3{+}1$, konsisten konvensi CDT/causal-set.

## 3. Peta cabang matematika — di mana "4" menjadi teorema

**M1 — Teori potensial jalan-acak [TEOREMA-IMPOR, verifikasi-aritmetik sesi ini].**
Fungsi Green transien $g(r)\sim r^{2-d}$; fungsional-perpotongan dua-walk
$$I(d)=\sum_r g(r)^2 r^{d-1}\sim\sum_r r^{3-d}.$$
Divergen $\Leftrightarrow d\le4$, dan **log-marginal PERSIS di $d{=}4$** (Erdős–Taylor 1960;
Lawler). Dimensi-jejak walk $=2$; dua jejak 2-dimensi generik berpotongan hanya bila
$2+2\ge d$. **"4 = 2+2" adalah teorema, bukan numerologi.** Cabang yang sama memberi dimensi-
kritis-atas teori-$\varphi^4$ (marginalitas interaksi di $d{=}4$; trivialitas $d{=}4$
Aizenman–Duminil-Copin 2021) — dua wajah teorema yang satu.

**M2 — Teori grup geometrik [TEOREMA-IMPOR, verifikasi-aritmetik sesi ini].**
Gromov: pertumbuhan-polinomial $\Rightarrow$ virtually-nilpoten; Bass–Guivarc'h:
$Q=\sum_i i\cdot\mathrm{rank}(\mathfrak g_i/\mathfrak g_{i+1})$. Grup nonkomutatif homogen
TERKECIL — Heisenberg diskret $H_3(\mathbb Z)$, dua generator + SATU komutator — punya
$Q=1{\cdot}2+2{\cdot}1=4$: bola-Cayley $B(r)\sim r^4$ (memenuhi sertifikasi K5/T6b secara
teorema) dan heat-kernel $p_t\sim t^{-2}$ yakni $d_s{=}4$ (Varopoulos). Struktur internalnya
$3{+}1$: tiga arah topologis, satu arah (komutator) menskala kuadratik — dilasi
$(x,y,z)\mapsto(\lambda x,\lambda y,\lambda^2 z)$, eksponen-dinamis $z{=}2$.

**M3 — Geometri Lorentzian / teori-invarian [TEOREMA-IMPOR, cacah-komponen terverifikasi].**
Tensor-Weyl $C\equiv0$ identik untuk $d<4$; komponen $d(d{+}1)(d{+}2)(d{-}3)/12 = 0,0,10,35$
untuk $d{=}2..5$. $d{=}4$ = dimensi TERKECIL dengan kurvatur-vakum-merambat (graviton).
Lovelock: di $d{=}4$ suku Einstein–Hilbert unik orde-dua dan Gauss–Bonnet menjadi topologis.
Ini generalisasi langsung prinsip-$\kappa$ T8b: di 2D "kurvatur = topologi" (GB), dan $d{=}4$
adalah dimensi terakhir tempat kuadrat-kurvatur masih topologis.

**M4 — Graf spektral [PETUNJUK-INTERNAL — satu-satunya petunjuk yang selamat dari pencabutan
§4.41f].** $\lambda_2$ graf-kausal Minkowski memuncak di $d{=}4$:
$0{,}7254/0{,}8141/0{,}8599/0{,}8355/0{,}8089$ untuk $d{=}2..6$ ($N{=}2000$, 3 seed, jarak
$\sim7\sigma$ ke tetangga, lever-dimensi 19%). Status: **PETUNJUK-TERUJI (RUTE-D dieksekusi, prereg sha256 53ddaf42):** argmax $=4$ pada 15/15
(N,seed)-grup $N{=}1000$–$4000$; pemisahan menguat monoton dengan $N$ ($18{,}9\sigma/16{,}5\sigma$ di $N{=}4$k);
null-ER tercocok-kerapatan monoton-turun → puncak = properti STRUKTUR-KAUSAL, bukan kerapatan;
TIDAK bertahan di graf-link (properti relasi-kausal-penuh). Detail: `PSI-SIG_RuteD_Lam2Puncak.md`.
Alat-pembatas: Alon–Boppana.

**M5 — RMT/lokalisasi [pendukung, bukan penyeleksi-4]:** $d{=}2$ marginal untuk lokalisasi
Anderson; relevan ke H2$'$/T2 (atom-hub), bukan ke seleksi-4. Dicatat agar tidak dipungut
sebagai penyeleksi.

## 4. Tiga rute serangan — terperingkat, dengan lema-target dan titik-gagal

### RUTE-A (utama): Kelahiran-4D dari marginalitas-perpotongan — "informasi = pertukaran, pertukaran = perpotongan-walk"

**Postulat-fisis [HIPOTESIS-BARU]:** dalam PSI, simpul baru lahir dari PERTUKARAN-informasi;
pertukaran menuntut dua walk-informasi BERPOTONGAN. Maka laju-kelahiran $\propto$ intensitas-
perpotongan $I(d)$.

**Mekanisme umpan-balik (yang menjadikan 4 ATRAKTOR, bukan sekadar ambang):**
$d<4$: $I$ divergen → kelahiran melimpah → frontier menebal → $d$ NAIK (mekanisme-T8c).
$d>4$: $I$ konvergen → kelahiran kelaparan → frontier menipis → $d$ TURUN.
Titik-tetap: persis marginal $d{=}4$, dengan **tanda-tangan koreksi-logaritmik** (falsifiabel —
membedakan dari 4-eksak).

**Lema-target:** (A1) pada keluarga pertumbuhan-polinomial-$d$ (hipotesis T6b — INI syarat
K4-nya), dua walk malas independen bertetangga berpotongan i.o. $\Leftrightarrow d\le4$
[adaptasi teorema-impor; bukti via kurung Green + Borel–Cantelli]; (A2) aturan-tumbuh dengan
laju-kelahiran $\propto$ perpotongan mempunyai $d{=}4$ sebagai titik-tetap-stabil satu-satunya
[BARU — inti kerja].
**Titik-gagal:** (i) A2 bisa gagal bila umpan-balik frontier→dimensi tak-monoton; (ii) pada
kelas ekor-berat, $g(r)\sim r^{2-d}$ sendiri bisa runtuh — rute ini MEWAJIBKAN garpu-jitter
diputuskan (b) atau bekerja pada keluarga frontier non-preferensial.
**Kecocokan-kendala:** K1 ✓ (walk = proses); K2 ✓ (chain: $I$ divergen-keras $r^{+2}$ →
overgrowth → chain tak-stabil); K3 ✓ (nol parameter); K5/K6 ✓ (sertifikasi $d_H$ + multi-seed); **K7 ✗-parsial**: menghasilkan 4 ISOTROPIK — pemisahan $3{+}1$ wajib
mekanisme-tambahan atau dinyatakan utang-lanjutan (menurunkan peringkat rute ini).

### RUTE-B (paling berani): 3+1 dari nonkomutativitas-minimal — Heisenberg sebagai atraktor

**Postulat-fisis [HIPOTESIS-BARU]:** dua operasi-tumbuh elementer PSI (geser-ruang, geser-urutan
-kausal) TIDAK komut; komutatornya adalah operasi-tumbuh ketiga. Aturan-kun-kausal dengan satu
relasi-komutator = kuasi-isometri ke $H_3(\mathbb Z)$.

**Yang langsung didapat bila postulat tegak [TEOREMA-IMPOR]:** $B(r)\sim r^4$ (Bass–Guivarc'h)
→ lolos sertifikasi-T6b by-theorem; $d_s{=}4$ (heat-kernel Varopoulos); struktur $3{+}1$ dengan
arah-kausal menskala $z{=}2$ (kontak konseptual: Hořava–Lifshitz UV $z{\neq}1$; dan CDT
$d_s$-running $4\to2$ — heat-kernel Heisenberg juga anisotropik di UV).
**Lema-target:** (B1) definisikan dua generator tumbuh + komutator dari kausalitas
(urutan-lahir SUDAH kategori-B/T3 — halal); (B2) buktikan kuasi-isometri (atau: buktikan
pertumbuhan tepat $r^4$ langsung via sel-normal-form $x^a y^b z^c$, $|a|,|b|\le r$,
$|c|\le r^2$).
**[B2 DIEKSEKUSI — TEGAK (prereg sha256 f709bde8):** Teorema B2a/b/c terbukti + uji-jatuh 4/4 (BFS eksak $r{\le}36$, $|B|{=}716.455$): lereng $4{,}004$ [ambang $3{,}80$–$4{,}20$], $c_{\max}\sim r^{2{,}002}$, $|z^c|\sim c^{0{,}485}$, kontrol-$\mathbb{Z}^3$ $2{,}938$. Struktur $3{+}1$ ($z{=}2$) = TEOREMA di objek-model; sertifikasi-T6b by-theorem; K7 ✓✓ dikonfirmasi. SISA RUTE-B: B1 (jembatan aturan-tumbuh, terbuka), prinsip-minimalitas step-2, tanda-metrik. Detail: `PSI-SIG_B2_Heisenberg.md`.]**

**[Uji-Anisotropi-z2 DIEKSEKUSI — TAK-BERDAYA, bukan gugur/lolos]** Pemandu-murah untuk B1 dicoba pada DUA objek: (i) graf-kausal-diamond RUTE-D — ditemukan salah-objek (padat/kompak, diameter tak-berarah 2-3, tak-ada rezim-pertumbuhan; prereg sha256 091d7f26 dibekukan-mati); (ii) keluarga-kun (`spectral_grow`, objek B1 yang benar) — diameter tak-berarah TETAP di 8 dari $N{=}1000$–$8000$ (small-world, T6c zona-abu), jendela radius-guna hanya $r{=}2$–$7$: daya-uji lever/derau $=0{,}013$ ($N{=}2000$) dan $0{,}318$ ($N{=}4000$) — jauh di bawah ambang $\gg1$. **VONIS: tak-berdaya secara struktural pada kedua objek, H-Z1r/H-Z2r tak-terputuskan** (bukan isotropik-terbukti). B1 tidak mendapat dukungan MAUPUN sanggahan dari uji ini. Draf-pernyataan B1 (independen dari uji-pemandu) sudah menemukan B1-literal kemungkinan **salah-bentuk**: kun punya 4 dimensi-embedding (bukan 2 generator seperti $H_3(\mathbb{Z})$) dan non-komutativitas proses-dependen, bukan aljabar-tetap — B1 perlu direvisi ke klaim lebih lemah (B1$'$) atau dinyatakan terbuka-tanpa-jalur-jelas. Detail: `PSI-SIG_UjiAnisotropi_z2_Vonis.md`.

**[B1' DIEKSEKUSI — TEGAK-SEBAGIAN]** B1-literal digantikan reformulasi jujur (prereg sha256 09573e66): **B1a** (non-komutativitas struktural — tukar-urutan dua kelahiran mengubah topologi-graf untuk fraksi TAK-menyusut dengan $N$, $\approx0{,}9\times$sisa-pertumbuhan) TEGAK, verifikasi deterministik-reproducible pada $N{=}500$–$4000$. **B1b** (koneksi ke $K_{\rm skew}$) PARSIAL — korelasi topologi-vs-norma-operator ada ($r{=}0{,}50$, $p_{\rm perm}{=}0{,}011$ digabung $n{=}24$; p-eksak) tapi jauh di bawah ambang $\ge90\%$ pra-registrasi, ambang tak digeser. **Konsekuensi: RUTE-B literal ($H_3(\mathbb{Z})$-spesifik) dinyatakan TIDAK-TERBUKTI dan TIDAK-DIPERLUKAN** untuk klaim minimal (arah-proses kun struktural-berbeda dari arah-ruang) yang sekarang berdiri di atas B1a. B2 tetap teorema-tentang-objek-model saja — statusnya sebagai teorema-tentang-teori-Idris TIDAK dipulihkan. Detail: `PSI-SIG_B1prime_NonKomutativitas.md`.
**Titik-gagal:** (i) "mengapa nilpoten-step-2 dan bukan step-3 ($Q{=}7$)?" — butuh prinsip
minimalitas yang bukan pilihan (kandidat: komutator-tunggal = biaya-informasi terkecil yang
nonkomutatif; bila tak terderivasi, rute GUGUR sebagai ad-hoc); (ii) prediksi-keras $z{=}2$
anisotropi bisa langsung difalsifikasi oleh isotropi terukur keluarga yang ada.
**Kecocokan-kendala:** K1 ✓ (struktur dari proses-tumbuh); K2 ✓ ($\mathbb Z$=chain punya $Q{=}1$,
abelian — dipisah teorema dari $H_3$); K3 ✓ (nol parameter kontinu — tapi pilihan-step wajib
diderivasi, lihat titik-gagal-i); K5 ✓ by-theorem; **K7 ✓✓ BAWAAN-TEOREMA**: $H_3$ tidak
menghasilkan "4D" melainkan "$3{+}1$ yang berdimensi-homogen 4" — arah-komutator MEMAKSA skala
kuadratik ($z{=}2$) relatif tiga arah-generator; kandidat-alami arah-waktu. Resonansi-internal:
sektor panah-waktu teori SUDAH hidup di kategori graf+riwayat-proses (T3/Lema-KV-c) — pertanyaan
RUTE-B menjadi: apakah arah-proses, saat tak-komut dengan geser-ruang, otomatis = arah-komutator?
Bila ya, waktu dan 3D lahir BERSAMA dari satu ketidakkomutan.

### RUTE-C (jangkar-fisika): Weyl-mulai-di-4 + BD — menghukum chain dan crumpled sekaligus

**Postulat-fisis [HIPOTESIS-BARU]:** aturan-tumbuh memaksimalkan kapasitas-perambatan-informasi
VAKUM (bukan volume, bukan entropi). Kapasitas itu $\propto$ cacah-Weyl $W(d)$, dan $W(d)=0$
untuk $d\le3$: chain dan semua $d{\le}3$ mati oleh prinsip yang SAMA (menjawab K2 yang BD
sendiri gagal); $d{=}4$ = minimum yang hidup.
**Lema-target:** (C1) versi-diskret $W(d)$ via cacah mode-Regge propagatif pada triangulasi
(defisit-sudut-2-simpleks); (C2) gabung dengan BD: aksi-BD + syarat-$W{>}0$ → crumpled mati
(BD) DAN chain mati ($W{=}0$) → jendela tersisa $d{=}4$ dari bawah.
**Titik-gagal:** (i) "mengapa MINIMUM $d$ dengan $W>0$, bukan maksimum?" — butuh argumen biaya
(kandidat: entropi-BD §4.40b menekan $d$ besar; maka 4 = terjepit dua-arah — INI bentuk
falsifiabelnya); (ii) $W(d)$ diskret bisa tak-terdefinisi-bersih pada graf non-triangulasi.
**Kecocokan-kendala:** K1 ✓ (perambatan = dinamika); K2 ✓✓ (dirancang untuk itu); K3 —
prinsip-maksimalisasi wajib diderivasi dari PSI, bukan dipilih (risiko-utama rute ini); **K7 ✓-implisit**:
Weyl-merambat mengandaikan struktur-kausal — tanda-metrik adalah PREMIS rute ini, bukan hasilnya;
pemisahan $3{+}1$ tetap perlu dinyatakan.

### RUTE-D (pemandu murah, bukan rute-tutup): pra-registrasi puncak-$\lambda_2$ di $d{=}4$

**[DIEKSEKUSI — TEGAK, lihat M4]** Uji ketahanan puncak (M4) lintas $N/\kappa$/seed dengan kriteria dibekukan. BUKAN penutup utang
(korelasi ≠ mekanisme) — tapi hasilnya MEMBEDAKAN rute: puncak-tegak menyokong A (λ₂ mengukur
konduktansi = intensitas-pertukaran); puncak-runtuh mengarahkan ke B/C. Catatan-K7: graf-kausal
Minkowski yang dipakai M4 sudah ber-$3{+}1$ sejak konstruksi — puncaknya menguji "4 total",
bukan pemisahan.

## 5. Urutan eksekusi yang disarankan

1. **RUTE-D dulu** — ✅ DIEKSEKUSI, TEGAK (puncak $\lambda_2$ $d{=}4$ = petunjuk-teruji, properti struktur-kausal).
2. **RUTE-B lema-B2** — ✅ DIEKSEKUSI, TEGAK ($r^4$ + $z{=}2$ berteorema di objek-model; sisa: B1).
3. **RUTE-A lema-A1** paralel (analitik murni, nol komputasi): pertumbuhan $r^4$ dari
   normal-form — kalau tegak, ini teorema "4D-lahir" PERTAMA yang objeknya aturan-tumbuh.
4. A2/B1/C2 menyusul sesuai hasil 1–3; RUTE-A kini menanggung beban-tambahan K7 (dari mana
   $3{+}1$?).

**Pintu-gerbang kejujuran:** rute mana pun yang sampai ke klaim "4D lahir" wajib melewati
sertifikasi-T6b ($d_H$, bukan $d_s$), multi-seed (K6), dan pernyataan-posisi garpu-jitter (K4), DAN
pernyataan-status $3{+}1$/Lorentzian (K7) — lunas, atau utang-lanjutan bernama.

## 6. Batas dosir

Dosir ini memetakan dan memeringkat; ia TIDAK mengklaim satu pun rute akan berhasil. Ketiga
postulat-fisis berstatus HIPOTESIS-BARU dan bisa gugur di titik-gagal masing-masing. Larangan
warisan tetap: dilarang merakit konstanta; ambang pra-registrasi tak boleh digeser; pelemahan
pasca-data wajib ditandai post-hoc.

## Referensi (alat yang benar-benar akan dipakai)

Erdős & Taylor (1960) *Some intersection properties of random walk paths*, Acta Math. Hung. 11.
— Lawler (1991) *Intersections of Random Walks*, Birkhäuser. — Gromov (1981) *Groups of
polynomial growth*, IHÉS 53. — Bass (1972) Proc. LMS 25 / Guivarc'h (1973). — Varopoulos,
Saloff-Coste & Coulhon (1992) *Analysis and Geometry on Groups*, CUP. — Lovelock (1971)
J. Math. Phys. 12. — Aizenman & Duminil-Copin (2021) *Marginal triviality of the scaling limits
of critical 4D Ising and* $\varphi_4^4$, Ann. Math. 194. — Ambjørn, Jurkiewicz & Loll (2005)
*Spectral dimension of the universe*, PRL 95. — Benincasa & Dowker (2010) PRL 104.
