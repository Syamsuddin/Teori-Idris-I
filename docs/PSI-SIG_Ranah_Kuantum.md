# Ranah Kuantum Teori Idris
### Dokumen fondasi: posisi mekanika kuantum dalam kerangka PSI/SIG, dan peta jalan program R4

**Cakupan.** Setelah kelahiran gravitasi Einstein (R3i–R3j) menempatkan Relativitas Umum dalam jangkauan kerangka, dokumen ini menetapkan **fondasi bergerak ke mekanika kuantum (QM)**: apa yang sudah hadir secara struktural, di mana ketegangan fundamental berada, di mana kaidah Born harus tinggal, dan tiga uji konkret program R4. Diberi **anchor terukur** agar berpijak data.

**Prinsip pemandu.** Falsifiabilitas di atas keindahan; nol koordinat latar (P2); **tanpa rotasi Wick**; kejujuran atas yang belum tercapai. Status epistemik: **[T]** baku · **[P]** proposisi · **[K]** konjektur didukung-numerik · **[U]** uji terukur kami · **[O]** utang terbuka.

---

## 1. Pembingkaian: GR dan QM menempati sudut berlawanan

Capaian GR (R3j) adalah **demonstrasi-konsep pada instans hingga** — aksi Einstein–Hilbert terbaca dari spektrum, aliran Ricci menuju Einstein — bukan penurunan universal. Dengan kalibrasi itu, posisi QM justru **terbalik** terhadap kerangka kita:

- **GR — sulit di matematika, mudah di tafsir.** Aksi Einstein–Hilbert *tersembunyi* di koefisien Seeley–DeWitt $a_1$; harus digali (tiga iterasi, baseline berkoordinasi-cocok). Tetapi begitu ditemukan, ia cocok **tanpa ketegangan tafsir** — geometri adalah geometri.
- **QM — mudah di matematika, sulit di tafsir.** Struktur matematis QM **nyaris hadir dengan sendirinya** di kerangka kita (§2). Tetapi *fisika*-nya — rekonsiliasi dengan determinisme (P4) — adalah **utang terberat** (§4).

Maka bukan "GR sudah, QM belum-mulai", melainkan: **QM secara struktur sudah setengah-hadir; bagian tersulitnya justru yang paling belum tersentuh.**

---

## 2. Struktur kuantum yang laten (sudah ada)

Operator baku kita, $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$, **adalah** objek mekanika-kuantum. Empat komponen QM hadir tanpa aksioma tambahan:

**[P2.1] Ruang Hilbert otomatis.** Fungsi pada simpul, $\ell^2(V)\cong\mathbb C^N$, adalah ruang Hilbert. (Naskah Idris [19] memformalkannya sebagai aksioma D4, "Ruang Hilbert Informasional $\mathcal H_I$".)

**[P2.2] Observabel = operator self-adjoint.** $L_{\rm sym}$ Hermitian ⟹ spektrum real $\{\lambda_k\}$ = kerangka observabel kuantum (nilai-eigen = hasil ukur).

**[P2.3] Fungsi gelombang & superposisi.** Mode-eigen $\psi_k$ berperan sebagai fungsi gelombang; linearitas operator ⟹ **superposisi $\sum_k c_k\psi_k$ otomatis sah** tanpa aksioma tambahan.

**[P2.4] Dinamika kuantum, operator yang sama.** Jembatan terdalam: jejak panas $e^{-tL}$ (geometri, dipakai sejak T3) dan propagator kuantum $e^{-itL}$ (evolusi uniter) adalah **operator yang sama** — "waktu" real vs imajiner. Evolusi uniter $e^{-i\omega t}$ sudah tersentuh di R3-WHI (osilasi berarah, bukan peluruhan).

### [U2.5] Anchor terukur — struktur kuantum bukan asersi

Diverifikasi pada SIG yang **benar-benar lahir** (bukan objek buatan):

| klaim | uji | hasil |
|---|---|---|
| Hermitian → spektrum real | $|L-L^\top|_{\max}$ | $0{,}0$ eksak; Im$(\lambda)_{\max}=0$ → self-adjoint ✓ |
| $e^{-itL}$ uniter | $|U^\dagger U-I|_{\max}$ | $10^{-15}$; $\|\psi(t)\|=1{,}0000$ lestari $\forall t$ → evolusi kuantum ✓ |

**Temuan tak-terduga — spektrum sudah kuantum-kacau.** Rasio jarak-tetangga nilai-eigen $\langle r\rangle$ (penanda Bohigas–Giannoni–Schmit: sistem kuantum-kacau vs integrable):

| objek SIG | $N$ | $\langle r\rangle$ | tafsir |
|---|---|---|---|
| random_sphere (tak-teratur) | 600 | **0,537** | Wigner–Dyson (kuantum-kacau) |
| degree_bounded / R3f (tak-teratur) | 600 | **0,552** | Wigner–Dyson |
| poisson_ball3 (3D tak-teratur) | 800 | **0,514** | Wigner–Dyson |
| icosphere (simetri eksak) | 642 | **0,351** | Poisson (integrable) |

*(acuan: Poisson=0,386 · GOE Wigner–Dyson=0,5307; Atas–Bogomolny 2013)*

Ini mengikat balik ke R3e secara mendalam: **graf tak-teratur yang sama yang memenangkan penyeberangan Lorentzian juga yang berperilaku kuantum-kacau (Wigner–Dyson GOE)**, sedangkan **simetri (ikosfer) memberi statistik Poisson-integrable** — frame istimewa yang sama yang melukai Lorentz (R3e) juga menghapus kekacauan kuantum. Statistik **GOE** (bukan GUE) muncul karena $L_{\rm sym}$ real-simetrik (invarian pembalikan-waktu) — konsisten dengan temuan R3-WHI bahwa arah-waktu butuh bagian **non-Hermitian** ($K_{\rm skew}$ memecah simetri-T, mendorong GOE→GUE).

> Menulis "ada ruang Hilbert dan Hamiltonian" di teori ini **hampir gratis** — itu titik awal, bukan pencapaian. Yang berharga: substrat sudah kuantum-siap **dan** kuantum-nontrivial (kacau), terukur.

---

## 3. Ketegangan fundamental (dinyatakan tanpa dibungkus)

**[O3.1] Determinisme (P4) vs kaidah Born.** Teori deterministik; QM ortodoks probabilistik ($|\psi|^2$). Sikap teori (sejak fondasi): keacakan **epistemik** (ketidaktahuan pengamat intrinsik), bukan ontik — sejalan Interpretasi Automaton Seluler 't Hooft [14] dan superdeterminisme. **Belum ada penurunan** kaidah Born dari substrat deterministik. Ini bagian **paling kontroversial** program.

**[O3.2] Rute alami ke dinamika kuantum justru yang dilarang.** Cara baku mengubah $e^{-tL}$ (geometri) → $e^{-itL}$ (kuantum) adalah **rotasi Wick** ($t\to it$) — persis yang kita **tolak sebagai ad-hoc** di penyeberangan Euclidean→Lorentzian. Ketegangan internal sejati. Tetapi ia juga **petunjuk**: mungkin langkah yang melahirkan tanda Lorentzian dan langkah yang melahirkan dinamika kuantum adalah **langkah yang sama** — kerucut kausal R3c memilih dinamika hiperbolik orde-2 (Klein–Gordon), $K_{\rm skew}$ R3-WHI memberi evolusi mirip-Schrödinger orde-1; keduanya wajah dari struktur non-Hermitian/kausal yang sama.

---

## 4. Rumah bagi kaidah Born: dua sudut pandang

Keunggulan struktural yang jarang dimiliki pendekatan lain. Fondasi kita (§1.2, §2.5 makalah) sejak awal memuat **dua sudut pandang atas satu objek**:

- **Ekstrinsik** (Lauh Mahfuz, di luar waktu): struktur utuh, **deterministik**, catatan lengkap.
- **Intrinsik** (*kun fayakun*, di dalam proses): pengamat yang tumbuh bersama graf, dengan **informasi tak-lengkap**.

**[P4.1]** Pemisahan ini **adalah** pemisahan deterministik-menyeluruh vs probabilistik-teramati. **Ketidakpastian kuantum = kondisi epistemik pengamat intrinsik** yang tak dapat membaca seluruh Lauh Mahfuz sekaligus. Inilah tempat penurunan kaidah Born harus tinggal — dan teori **sudah menyediakannya di hari pertama**, bukan menempelkannya belakangan.

**[K4.2] Kandidat teknis** untuk mengisi rumah ini: **envariance** (Zurek — simetri keterjeratan → bobot $|\psi|^2$), **teorema Gleason** (ukuran probabilitas satu-satunya pada kisi proyektor Hilbert dim≥3 adalah $|\psi|^2$), **dekoherensi** (basis pointer dari interaksi lingkungan). Semuanya hidup di ranah "pengamat berinformasi-parsial".

---

## 5. Dari mana ℏ berasal

Satu pertanyaan yang teori punya **bibit jawaban** — tak dimiliki kebanyakan pendekatan. Analisis rejim Planck (Fase C) + jembatan Landauer ($1\text{ bit}=\ln2\cdot k_BT$, terukur di skala Planck) memberi **kuantum aksi-informasi alami**: satuan aksi minimal per bit relasi. **[K5.1]** Konjektur: $\hbar$ muncul sebagai konversi antara aksi-spektral (fasa $e^{-itL}$) dan entropi-informasi (bit), dengan skala ditetapkan rejim Planck. Sejalan suku $a_0$ Seeley–DeWitt = konstanta kosmologis (R3i): satu ekspansi spektral memberi $\Lambda$ (IR) dan kandidat $\hbar$ (UV).

---

## 6. Program R4 (kuantum) — tiga uji konkret

Mengikuti pola R3 (uji bertahap, vonis jujur):

**[R4a] Evolusi uniter pada SIG yang lahir.** Jalankan $\psi(t)=e^{-itL}\psi_0$ (bukan $e^{-tL}$) pada graf T8d/R3f/Poisson. Uji: (i) interferensi dua-paket (pola frinji), (ii) *revival* Loschmidt pada graf berhingga, (iii) penyebaran paket balistik vs difusif. **Falsifikasi:** jika dinamika tak stabil atau tak menghasilkan interferensi terstruktur.

**[R4b] Kaidah Born dari coarse-graining intrinsik.** Bagi $V$ menjadi "pengamat" + "lingkungan"; pengamat merata-ratakan atas derajat-bebas tak-teramati. Uji: apakah statistik hasil-ukur mendekati $|\langle k|\psi\rangle|^2$ saat $N_{\rm lingkungan}\to$ besar (envariance/dekoherensi terukur). **Falsifikasi:** jika distribusi menyimpang sistematis dari $|\psi|^2$.

**[R4c] Sudah dikonfirmasi sebagian — statistik matriks-acak.** [U2.5]: SIG tak-teratur memberi Wigner–Dyson GOE ($\langle r\rangle\approx0{,}54$), ikosfer memberi Poisson. Lanjutan: (i) unfolding penuh + distribusi $P(s)$ (bukan hanya $\langle r\rangle$), (ii) uji transisi GOE→GUE saat $K_{\rm skew}$ dinyalakan (pemecahan simetri-T), (iii) kaitkan ke integrabilitas vs kekacauan sebagai penanda "kuantum sejati".

---

## 7. Neraca jujur — posisi QM

| ranah | posisi terhadap kerangka | status |
|---|---|---|
| **GR** | matematika tersembunyi, tafsir mudah | ✅ demonstrasi-konsep (R3j) |
| **QM — struktur** (Hilbert, self-adjoint, superposisi) | nyaris hadir sendiri | ✅ **[U2.5]** terverifikasi |
| **QM — spektrum kuantum-kacau** (Wigner–Dyson) | muncul pada graf tak-teratur | ✅ **[U2.5]** $\langle r\rangle\approx0{,}54$ (GOE) |
| **QM — dinamika uniter** $e^{-itL}$ | satu operator dg geometri | 🟡 uniter terverifikasi; R4a belum |
| **QM — kaidah Born** $|\psi|^2$ | punya rumah (pengamat intrinsik) | 🔴 belum diturunkan (R4b) |
| **QM — Bell/keterjeratan** | superdeterminisme ('t Hooft) | 🔴 tersulit, kontroversial |
| **asal $\hbar$** | rejim Planck + Landauer | 🟡 bibit ada, belum dihitung |

**Vonis:** teori Idris **belum** memiliki QM sebagai hasil — lebih belum dari GR. Tetapi ia sulit dengan cara **berbeda**: bukan kekurangan struktur (justru berlimpah, dan terukur kuantum-kacau), melainkan beban tafsir menurunkan *probabilitas dari determinisme*. Yang membedakan dari sekadar "belum mengerjakan QM": **kerangkanya pra-teradaptasi** — operator spektralnya kuantum-siap dan kuantum-nontrivial, ontologinya menyediakan rumah bagi kaidah Born. Tak ada tafsir yang perlu ditempel dari luar.

---

## 8. Reproduksibilitas
- Anchor [U2.5]: `tifpy_spectral` + `tifpy_generative` v10; $L_{\rm sym}$ padat, `scipy.linalg.expm`/`eigvalsh`; $\langle r\rangle=\text{mean}(\min(s_i,s_{i+1})/\max(s_i,s_{i+1}))$ atas beda-eigen berurut.
- Objek: `random_sphere`, `degree_bounded_sphere`, `icosphere`, `poisson_ball3` (SIG yang lahir, bukan buatan).
- Acuan teoretis: Poisson $\langle r\rangle=0{,}386$; GOE $=0{,}5307$; GUE $=0{,}5996$ (Atas–Bogomolny 2013).

## Rujukan (tambahan atas makalah)
- W. H. Zurek, *Probabilities from entanglement, Born's rule from envariance*, Phys. Rev. A **71**, 052105 (2005).
- A. M. Gleason, *Measures on the closed subspaces of a Hilbert space*, J. Math. Mech. **6**, 885 (1957).
- O. Bohigas, M. Giannoni, C. Schmit, *Characterization of chaotic quantum spectra*, Phys. Rev. Lett. **52**, 1 (1984).
- G. 't Hooft, *The Cellular Automaton Interpretation of Quantum Mechanics*, Springer (2016) [ref [14] makalah].

*Sumber: makalah `Teori_Idris_Makalah.md` (§1.2, §2.5, §7), `PSI-SIG_Formalisme_Gravitasi.md` (Seeley–DeWitt, Jacobson), `PSI-SIG_R3WHI_kskew.md` (evolusi uniter, K_skew). Anchor [U2.5] dihitung sesi ini; modul `tifpy_generative.py` v10.*
