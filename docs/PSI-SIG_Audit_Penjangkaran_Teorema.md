# Audit Penjangkaran-Teorema Teori Idris
### Bagian-bagian yang perlu diperkuat teorema-baku — model §3.2b (eigenvalue-nyata ← Teorema Spektral)

*Dokumen ini mengaudit seluruh Teori Idris untuk menemukan klaim yang kini bersandar
**numerik / heuristik** tetapi **bisa dijangkar teorema-baku matematika**, persis pola
yang sudah dilakukan di §3.2b (spektrum-real ← Teorema Spektral; keunikan-stasioner ←
Perron–Frobenius). Tiap peluang diberi tingkat-kekuatan dan kejujuran-batas.*

---

## 0. Metodologi audit & tiga-kategori penjangkaran

Sebuah klaim layak "dijangkar-teorema" bila ada teorema-baku yang membuat klaim itu
**niscaya** (bukan sekadar teramati). Tapi tak-semua penjangkaran setara. Kami pilah tiga:

- **[LANGSUNG]** — teorema-baku berlaku **persis** pada objek-kita (matriks-hingga, graf-hingga). Penjangkaran mengubah "fakta-numerik" → "konsekuensi-teorema" tanpa celah. *Ini yang setara §3.2b.*
- **[JEMBATAN]** — teorema berlaku di **limit-kontinum / manifold**, sedangkan objek-kita diskret. Penjangkaran sah **bersyarat** pada jembatan diskret→kontinu, yang sendirinya bisa jadi celah-terbuka. Harus dinyatakan jujur.
- **[SUKAR]** — teorema yang **relevan ada tetapi belum-terbukti** untuk kelas-objek-kita (mis. universalitas RMT geometris). Penjangkaran = menamai target-teorema, bukan menutupnya.

Ringkasan temuan: **5 peluang LANGSUNG belum-dijangkar** (Tier-1, prioritas), **9 klaim LANGSUNG sudah-terjangkar** dengan sitasi benar (Tier-2, diverifikasi), **4 JEMBATAN** (Tier-3), dan **3 SUKAR** (Tier-4).

---

## 1. TIER-1 — Peluang LANGSUNG yang BELUM dijangkar (prioritas tertinggi)

Ini klaim yang kini dinyatakan **fakta-numerik** padahal teorema-baku membuatnya **niscaya**.
Menambalnya = pekerjaan setara §3.2b, berdampak-tinggi, risiko-rendah.

### A. Spektrum $L_{\rm sym}\subset[0,2]$ — **paling load-bearing**
- **Status kini:** §3.2 menyatakannya sebagai properti ("spektrum $\subset[0,2]$"), tanpa bukti.
- **Teorema-jangkar:** *Batas-spektral Laplacian-ternormalisasi* (Chung, *Spectral Graph Theory*, Lema 1.7): untuk graf tak-berarah, semua $\lambda_i\in[0,2]$, dengan $\lambda_{\max}=2$ **bila-dan-hanya-bila** ada komponen-bipartit. Bukti: $L_{\rm sym}$ semi-definit-positif ($\Rightarrow\lambda\ge0$) dan $2I-L_{\rm sym}=I+D^{-1/2}AD^{-1/2}$ juga PSD ($\Rightarrow\lambda\le2$), keduanya dari bentuk-kuadrat Rayleigh.
- **Kenapa krusial:** angka $[0,2]$ **menopang tiga hasil-fisis**: (i) $v_{\max}=1$ Lieb–Robinson §4.35b ("$\|L_{\rm sym}\|\le2$"); (ii) $\sigma(\lambda)\le1$ yang **memaksa** Mandelstam–Tamm > Margolus–Levitin §4.35a; (iii) penskalaan-Chebyshev KPM §3.3d. Ketiganya kini implisit-bersandar pada angka yang belum-dijangkar.
- **Bonus falsifiabilitas:** klausa "$=2$ iff bipartit" adalah *mengapa* kisi-4-torus (bipartit) butuh lazy-walk (§3.2b Lema-2) — menyatukan dua-lema.
- **Verifikasi:** C6-bipartit $\lambda_{\max}=2{,}000$; C5-non-bipartit $\lambda_{\max}=1{,}809$. ✓

### B. Evolusi $e^{-itL_{\rm sym}}$ uniter — **paralel-persis eigenvalue-nyata**
- **Status kini:** §4.11 menyatakan "uniter ($|U^\dagger U-I|=10^{-15}$)" sebagai **fakta-numerik**.
- **Teorema-jangkar:** *Teorema Stone* (kalkulus-fungsional untuk operator self-adjoint): $L_{\rm sym}$ Hermitian $\Rightarrow$ $U(t)=e^{-itL_{\rm sym}}$ **uniter eksak** $\forall t$, membentuk grup-1-parameter. Untuk dimensi-hingga: langsung dari diagonalisasi-spektral (§3.2b Lema-1) — $U=Se^{-it\Lambda}S^\top$ dengan $|e^{-it\lambda}|=1$.
- **Kenapa penting:** ini **fondasi seluruh R4a** (dinamika-uniter, revival-Loschmidt). Kini "$10^{-15}$" dibaca-pembaca sebagai *keberuntungan-numerik*; Stone menjadikannya *niscaya*. Ini **persis-analog** eigenvalue-nyata: sifat yang dipakai-operasional, dijamin-teorema.
- **Verifikasi:** $\|U^\dagger U-I\|=4{,}4\times10^{-16}$ (presisi-mesin). ✓

### C. Batas-Tsirelson $S\le2\sqrt2$ — **anchor eksak landmark**
- **Status kini:** §4.29 melaporkan "$S_{\max}=2{,}828427=2\sqrt2$ eksak, nol kasus $S>2\sqrt2$" dari **28.640 graf** — observasi-numerik.
- **Teorema-jangkar:** *Batas Tsirelson* (Tsirelson 1980): untuk **setiap** sistem-kuantum (operator-Hermitian, keadaan Hilbert), CHSH $S\le2\sqrt2$. Karena keadaan-terjerat SIG **adalah** eigenvektor operator-Hermitian $L_{\rm sym}$ (jadi keadaan-QM sejati), Tsirelson berlaku **otomatis** — nol-kasus-pelampauan bukan kebetulan-empiris melainkan **niscaya-teorema**.
- **Kenapa kuat:** mengubah klaim-terkuat QM-sejati (§4.29) dari "diuji 28.640×, tak-terlampaui" menjadi "dijamin Tsirelson, dan numerik-mengonfirmasi". Membedakan tegas dari PR-box (super-kuantum) yang **melanggar** Tsirelson — jadi jangkar-ini sekaligus menegaskan SIG bukan-super-kuantum.

### D. Signature $(1,3)$ invarian — **Sylvester untuk tanda-metrik**
- **Status kini:** §4.28 melaporkan signature $(1,3)$ pada $99{,}3\%$ simpul — **statistik-numerik** dari diagonalisasi tensor-metrik per-simpul.
- **Teorema-jangkar:** *Hukum-inersia Sylvester*: cacah nilai-eigen positif/negatif/nol matriks-simetris **invarian** di bawah transformasi-kongruensi (perubahan-basis). Ini menjamin "signature" adalah **invarian-terdefinisi-baik** — bukan artefak-basis. Jadi angka $(1,3)$ punya makna-geometrik-mutlak; $99{,}3\%$ mengukur *seberapa-sering-Lorentzian*, bukan *apakah-signature-bermakna* (Sylvester menjamin yang-kedua).
- **Kenapa penting:** tanpa Sylvester, kritik-mudah adalah "signature bergantung-basis, jadi tak-bermakna". Sylvester menutup kritik-itu: sekali tensor-metrik simetris, tandanya **objektif**. Menaikkan §4.28 dari "sering-Lorentzian" ke "Lorentzian-terdefinisi-invarian".
- **Verifikasi:** $g=\mathrm{diag}(-1,1,1,1)$ → 1neg/3pos; setelah kongruensi-acak → tetap 1neg/3pos. ✓

### E. Ketiadaan-anyon — **π₁ ruang-konfigurasi (Leinaas–Myrheim / Fadell–Neuwirth)**
- **Status kini:** §4.32(4) memberi dua-lapis; **lapis-(b) topologis** ("di 4D $\pi_1=S_n$") dinyatakan sebagai-fakta tanpa sitasi-teorema.
- **Teorema-jangkar:** *Teorema ruang-konfigurasi* (Leinaas–Myrheim 1977; Fadell–Neuwirth): ruang-konfigurasi $n$ partikel-tak-terbedakan di $\mathbb{R}^d$ punya $\pi_1=S_n$ (grup-simetri, hanya 2 rep-1D: boson/fermion) untuk $d\ge3$, tetapi $\pi_1=B_n$ (grup-kepang, mengizinkan anyon) untuk $d=2$. Jadi "hanya boson/fermion" **niscaya** di $d\ge3$.
- **Catatan-kuat:** **lapis-(a) sudah-terjangkar** oleh §3.2b Lema-1 ($L_{\rm sym}$-real → holonomi real-ortogonal → eigen $\pm1$). Menambahkan teorema-lapis-(b) membuat argumen **dua-independen**: aljabar (Spektral) + topologi (Fadell–Neuwirth). Keduanya menunjuk-4D.

---

## 2. TIER-2 — Peluang LANGSUNG yang SUDAH dijangkar (verifikasi sitasi)

Klaim-ini sudah menyebut teorema; audit mengonfirmasi sitasi-benar (tak perlu tambahan, hanya pastikan tetap-eksplisit).

| Klaim | §  | Teorema-jangkar | Status |
|---|---|---|---|
| Eigenvalue-nyata + basis-ortonormal | 3.2b | Teorema Spektral | ✅ terjangkar |
| Stasioner-unik + gap | 3.2b | Perron–Frobenius (irreducible-aperiodik) | ✅ terjangkar |
| Born non-kontekstual | 4.11 | Teorema Gleason (dim≥3) | ✅ tersitir |
| Fermion-doubling / no single chiral | 4.22 | Nielsen–Ninomiya | ✅ tersitir |
| Cacah-generasi $n\ge3$ untuk CP | 4.34 | Kobayashi–Maskawa | ✅ tersitir |
| Batas-laju info $c$ | 4.35b | Lieb–Robinson | ✅ tersitir (bergantung A) |
| Batas-waktu-kuantum | 4.35a | Mandelstam–Tamm / Margolus–Levitin | ✅ tersitir (bergantung A) |
| Entropi-jerat free-fermion | 4.30 | Peschel | ✅ tersitir |
| Keadaan-produk graf-Cartesian | 4.29 | Spektrum produk-tensor | ✅ teorema-internal |

Catatan: Lieb–Robinson (4.35b) dan Mandelstam–Tamm (4.35a) **bergantung** pada Tier-1-A (spektrum $[0,2]$); menjangkar A memperkuat keduanya di-hulu.

---

## 3. TIER-3 — Peluang JEMBATAN (sah bersyarat diskret→kontinu)

Teorema-baku ada tetapi berlaku di **manifold/kontinum**; objek-kita **diskret**. Penjangkaran
sah hanya bila jembatan-nya dinyatakan sebagai syarat.

### F. Konsistensi dimensi heat ↔ Weyl — **Tauberian Karamata**
- **Status kini:** §3.3(a)(b) memakai $K(t)\sim t^{-d/2}$ dan $\mathcal N(\lambda)\sim\lambda^{d/2}$ sebagai **dua-estimator-independen** yang "kesepakatannya jadi kriteria". Tapi kesepakatan-itu **bukan kebetulan** — ia teorema.
- **Teorema-jangkar:** *Teorema Tauberian Karamata*: $\mathcal N(\lambda)\sim C\lambda^{d/2}$ ($\lambda\to0$) $\Longleftrightarrow$ $K(t)=\int e^{-t\lambda}d\mathcal N\sim C\,\Gamma(\tfrac d2{+}1)\,t^{-d/2}$ ($t\to\infty$). Jadi heat-dim dan Weyl-dim **wajib-sepakat** — bukan dua-uji-bebas melainkan **satu-fakta dua-wajah**.
- **Jembatan/batas:** Karamata berlaku pada ukuran-spektral apa-pun (termasuk diskret) — jadi ini sebenarnya nyaris-LANGSUNG. Yang JEMBATAN adalah *hukum-Weyl* $\mathcal N\sim\lambda^{d/2}$ itu-sendiri (terbukti untuk manifold; untuk graf-CDT ia-lah yang diukur). **Nilai:** jangkar-ini menjelaskan *mengapa* triangulasi-tiga-estimator konsisten — memperkuat §3.3 dari "kebetulan-baik" ke "wajib-Tauberian".

### G. Konvergensi estimator-KPM — **Hutchinson + Chebyshev/Jackson**
- **Status kini:** §3.3(d) memvalidasi KPM **numerik** ("membaca 4,155 vs eksak 4,078").
- **Teorema-jangkar:** (i) *Estimator-Hutchinson*: $\mathbb E[z^\top M z]=\mathrm{Tr}(M)$ untuk $z$ iid-Rademacher, varians $\propto1/n_{\rm probe}$; (ii) *Teorema-aproksimasi-Chebyshev/Jackson*: galat-polinomial turun eksponensial untuk fungsi-analitik ($e^{-t\lambda}$ analitik). Bersama → galat-KPM **terbatas-analitik**, bukan sekadar teramati-kecil.
- **Jembatan/batas:** teorema-nya LANGSUNG (aljabar-hingga), tapi *bound-eksplisit* butuh estimasi-$\|M\|$ dan smoothness — pekerjaan-teknis. Nilai: mengubah "KPM-terbukti-empiris" jadi "galat-KPM ber-bound-teorema".
- **Verifikasi:** Hutchinson $n=16\to256$: $13{,}02\to11{,}91$ menuju Tr-eksak $12{,}00$. ✓

### H. Aliran-Ricci monoton — **Perelman (kontinu) ← Ollivier (diskret)**
- **Status kini:** §4.26 menyitir "teorema-entropi Perelman" untuk $S$ naik-monoton sepanjang aliran-Ricci-Ollivier.
- **Jembatan/batas:** Perelman berlaku untuk **aliran-Ricci-mulus**; kita pakai **Ollivier-Ricci-diskret**. Konvergensi Ollivier→Ricci-mulus (Lin–Lu–Yau; van der Hoorn dkk.) adalah **teorema-jembatan** yang harus disitir agar penjangkaran-Perelman sah. Kini implisit.
- **Nilai:** menyitir Lin–Lu–Yau menutup celah-logis "kenapa monotoni-mulus berlaku di-diskret".

### I. Invariansi-isomorfisme observabel (P3-KV) — **spektrum sebagai invarian-graf**
- **Status kini:** §3.5 menyatakan dimensi-spektral "invarian-permutasi secara konstruksi"; U11 mencatat teorema-kovariansi-spektral **tertunda**.
- **Teorema-jangkar:** fungsi-simetris-spektrum (jejak, determinan, $\mathcal N(\lambda)$, $K(t)$) adalah **invarian-isomorfisme-graf** — langsung dari $G\cong G'\Rightarrow$ matriks-konjugat-permutasi $\Rightarrow$ spektrum-identik. Ini **setengah** dari P3-KV (arah-mudah).
- **Jembatan/batas:** yang **tersisa** (arah-sukar U11) adalah kovariansi *estimator-kausal* terhadap urutan-lahir (§3.5 sendiri catat ini akar-temuan-negatif-R3). Jadi jangkar-ini menutup **bagian-spektral** P3-KV, bukan seluruhnya.

---

## 4. TIER-4 — Peluang SUKAR (teorema relevan ada, belum-terbukti untuk objek-kita)

Jujur: ini **bukan** penambalan-mudah. Menamai target-teorema berguna sebagai peta, tapi
menutupnya butuh riset-matematika-sendiri.

### J. Universalitas GOE→GUE — **RMT universality (Erdős–Yau)**
- **Status kini:** §4.11 (R4c) "cocok surmise Wigner tanpa fit"; crossover $\varepsilon_c\sim N^{-1/2}$.
- **Target-teorema:** *universalitas-massal Wigner–Dyson* (Erdős–Yau dkk.) — statistik-jarak-eigen universal untuk ansambel-matriks-acak luas. **Tetapi** universalitas untuk **matriks-graf-geometris** (bukan Wigner-iid) adalah **terbuka** (dicatat Daftar-Utang sebagai penghalang-L3). Jadi: jangkar-aspiratif, bukan-tertutup.

### K. Konvergensi $d_s(N)\to d_\infty$ — **heat-kernel / Seeley–DeWitt di graf**
- **Status kini:** inti-falsifiabilitas $\mathbb{D}$; **sengaja-empiris** (§4.23, tag T2, lihat U-Konvergensi-d∞).
- **Catatan-tegas:** ini **TIDAK** boleh dijangkar dengan teorema-otomatis — teorema yang memaksa $d_\infty=4$ **menghancurkan** falsifiabilitas. Yang dicari adalah derivasi-Seeley–DeWitt yang *meramalkan* $d_\infty$ **tanpa** menyuntik-angka (uji-sirkularitas). Ini SUKAR dan memang harus-tetap-terbuka.

### L. Limit-kontinum & invariansi-boost — **rekonstruksi-Lorentz dari graf**
- **Status kini:** §4.35c "syarat-perlu Lorentz LOLOS", boost-penuh "menunggu limit-kontinum".
- **Target-teorema:** rekonstruksi grup-Lorentz penuh dari struktur-kausal-diskret (arah program himpunan-kausal Bombelli–Sorkin). **Terbuka** di seluruh-bidang QG, bukan-khusus-kita. Jujur: jangkar-ini adalah masalah-lapangan, bukan utang-lokal.

---

## 5. Ringkasan prioritas & rekomendasi

**Kerjakan lebih-dulu (Tier-1, LANGSUNG, berdampak-tinggi, risiko-rendah):**
1. **A — spektrum $[0,2]$** (paling-load-bearing; menopang B/§4.35a/§4.35b/KPM sekaligus).
2. **B — Stone/uniter** (paralel-persis eigenvalue-nyata; fondasi R4a).
3. **C — Tsirelson** (anchor-landmark klaim-QM-sejati §4.29).
4. **D — Sylvester** (tanda-metrik objektif §4.28).
5. **E — Fadell–Neuwirth** (anyon-mustahil dua-independen §4.32).

Kelimanya bisa dijahit sebagai **satu sub-bagian baru §3.2c "Lema-jangkar tambahan"** (melanjutkan §3.2b), plus sitasi-titik di §4.11/4.28/4.29/4.32/4.35. Semua berupa **teorema-baku dengan sitasi-kanonik** — tak-ada riset-baru, hanya membuat-eksplisit yang-sudah-niscaya.

**Sitir sebagai jembatan (Tier-3):** Karamata (§3.3), Hutchinson+Jackson (§3.3d), Lin–Lu–Yau (§4.26) — menutup celah-logis diskret→kontinu.

**Biarkan terbuka & jujur (Tier-4):** universalitas-RMT-geometris (J), konvergensi-$d_\infty$ (K, sengaja), rekonstruksi-boost (L, masalah-lapangan). Menandainya sebagai target-teorema, **bukan** mengklaim-tertutup.

**Prinsip-pemandu (dari §3.2b):** penjangkaran-teorema **memperkuat** hanya bila ia membuat klaim *niscaya tanpa menyuntik-hasil*. Untuk klaim-falsifiabilitas-inti (K), teorema-otomatis justru **merusak** — di situ yang benar adalah derivasi-bebas-sirkularitas, bukan jangkar.

---

*Diverifikasi numerik dari graf-nyata: A (C6/C5), B (Stone $10^{-16}$), D (Sylvester kongruensi),
G (Hutchinson konvergen). C/E/F berdasar teorema-baku (Tsirelson 1980; Leinaas–Myrheim 1977;
Karamata). Bagian program CAEM — audit-fondasi menuju status-teorema (Protokol Status-Derivasi).*
