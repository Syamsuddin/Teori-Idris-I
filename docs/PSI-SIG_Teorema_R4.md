# Menuju teorema: dua langkah formal dari program kuantum R4

**Pertanyaan pemandu (USER):** "Apa lagi yang bisa dilakukan agar R4c diakui sebagai teorema?"

**Jawaban terstruktur (disiplin CAEM §2.5 Fondasi v0.4):** eksponen $\varepsilon_c\sim N^{-1/2}$ terurai menjadi tiga lapis epistemik, dan hanya **satu** yang menghalangi status teorema — sebuah **hipotesis universalitas** yang, jujurnya, adalah masalah terbuka matematika, bukan kekurangan usaha. Dokumen ini menuliskan: **(B)** satu **teorema tanpa-syarat** yang bisa berdiri penuh (lema $\gamma=$Loschmidt), dan **(A)** satu **teorema bersyarat** untuk $\varepsilon_c$ dengan hipotesis tunggal yang dinamai eksplisit.

![Dua langkah menuju teorema: eksponen bersyarat (A) + lema tanpa-syarat (B)]({{artifact:art_9e792387-128f-4dc8-93d0-2331c41fd55f}})

---

## BAGIAN B — Lema $\gamma=$Loschmidt (TEOREMA TANPA-SYARAT)

Ini kandidat teorema penuh pertama program: identitas aljabar murni, tanpa asumsi universalitas apa pun.

### Lema B.1 (identitas dekoherensi–revival)
Misal $L$ operator self-adjoint pada $\mathbb{R}^n$ dengan dekomposisi spektral $L=\sum_k\lambda_k|\phi_k\rangle\langle\phi_k|$. Misal $|\psi_0\rangle$ keadaan awal dengan bobot spektral $p_k=|\langle\phi_k|\psi_0\rangle|^2$, $\sum_k p_k=1$. Definisikan:
- **Amplitudo-kembali kuantum** (R4a): $A(t)=\langle\psi_0|e^{-itL}|\psi_0\rangle=\sum_k p_k e^{-it\lambda_k}$.
- **Faktor dekoherensi** model dua-cabang $H_\pm=\pm L$ (R4b): $\gamma(t)=\langle\psi_0|e^{-it\beta L}|\psi_0\rangle$ dengan $\beta=2$ (beda fase antar-cabang).

**Maka** $\boxed{\gamma(t)=A(\beta t)\quad\text{dan}\quad |\gamma(t)|^2=L_Q(\beta t)}$ **eksak**, di mana $L_Q(t)=|A(t)|^2$ adalah kesetiaan Loschmidt.

### Bukti
Substitusi langsung dekomposisi spektral:
$$\gamma(t)=\sum_k p_k e^{-it\beta\lambda_k}=\sum_k p_k e^{-i(\beta t)\lambda_k}=A(\beta t).$$
Modulus-kuadrat: $|\gamma(t)|^2=|A(\beta t)|^2=L_Q(\beta t)$. $\qquad\blacksquare$

**Enam syarat teorema (§2.5) — terpenuhi seluruhnya:**
1. **Presisi:** ✅ pernyataan eksplisit di atas.
2. **Deduktif (bukan numerik):** ✅ substitusi aljabar tiga baris; verifikasi numerik ($\text{galat}=0{,}0$ eksak, termasuk cek matriks-langsung $e^{-i\beta tL}$ tanpa lewat spektrum untuk mengecualikan sirkularitas) hanya **mengilustrasikan**, bukan membuktikan.
3. **Generalitas:** ✅ berlaku untuk **setiap** operator self-adjoint dan **setiap** keadaan awal — bukan spesifik SIG.
4. **Kebaruan non-trivial:** 🟡 identitasnya elementer, tetapi **interpretasinya** baru — ia menyatakan bahwa dua besaran fisis yang diukur independen di R4a (revival) dan R4b (dekoherensi) adalah **objek matematis yang sama**, bukan dua fenomena yang kebetulan mirip. Nilainya sebagai *penyatuan konseptual*, bukan kerumitan teknis.
5. **Non-sirkularitas:** ✅ tak ada langkah yang mengasumsikan kesimpulan; cek matriks-langsung mengonfirmasi.
6. **Verifiabilitas independen:** ✅ siapa pun dapat memeriksa tiga baris ini.

**Vonis:** 🟢 **TEOREMA** (tanpa-syarat). Ini status teorema penuh pertama dalam program — dicapai justru karena ia **tidak** membutuhkan universalitas RMT.

**Konsekuensi fisis:** revival Loschmidt (bukti dinamika kuantum, R4a) dan peluruhan koherensi (mekanisme menuju Born, R4b) dikendalikan oleh **satu** fungsi spektral. Satu pengukuran menentukan keduanya — prediksi yang dapat difalsifikasi.

---

## BAGIAN A — Teorema bersyarat $\varepsilon_c\sim N^{-1/2}$

### Dekomposisi tiga-lapis
Skala crossover $\varepsilon_c$ terurai menjadi tiga pernyataan dengan status epistemik berbeda:

| lapis | pernyataan | status |
|---|---|---|
| **L1 (eksak)** | $\sum_{a\neq b}|K_{ab}|^2=\bar d\,N$ (identitas trace) | ✅ teorema (terverifikasi $10^{-15}$) |
| **L2 (terbukti-able)** | $\Delta_{\rm bulk}\sim N^{-1}$ dan $v_{\rm lokal}\sim N^{-1}$ | 🟡 didukung kuat + jalur bukti jelas |
| **L3 (terbuka)** | crossover $\langle r\rangle$ teramati $\Leftrightarrow \Lambda_{\rm PM}\sim1$ | 🔴 universalitas ensemble-tunggal |

**Wawasan kunci:** eksponen $\tfrac12$ **hanya** bergantung pada L1+L2 — ia adalah **aritmetika** dari dua scaling. Prefaktor $C$ (yang gagal $21{,}5\times$ di uji sebelumnya) hidup di L3. **Kegagalan prefaktor tidak menyentuh status eksponen.**

### Definisi yang memindahkan beban
Alih-alih mendefinisikan $\varepsilon_c$ via "$\langle r\rangle=r_{\rm mid}$" (butuh interpretasi universalitas L3), definisikan via **parameter perturbatif spektral murni**:
$$\varepsilon_c^{\rm spek}(N):=\frac{\Delta_{\rm bulk}(N)}{\sqrt{v_{\rm lokal}(N)}},\qquad v_{\rm lokal}=\big\langle|K_{ab}|^2\big\rangle_{|a-b|\in[3,30),\,\rm bulk}.$$
Definisi ini **tidak** memerlukan pengukuran statistik-tingkat — ia besaran spektral yang terhitung langsung.

### Teorema A.1 (bersyarat)
*Untuk keluarga graf `random_sphere` (triangulasi Delaunay-bola, $\bar d\to6$), asalkan berlaku **H1**: $\Delta_{\rm bulk}(N)\sim c_1 N^{-1}$ dan **H2**: $v_{\rm lokal}(N)\sim c_2 N^{-1}$, maka*
$$\varepsilon_c^{\rm spek}(N)=\frac{\Delta_{\rm bulk}}{\sqrt{v_{\rm lokal}}}\sim\frac{c_1 N^{-1}}{\sqrt{c_2 N^{-1}}}=\frac{c_1}{\sqrt{c_2}}\,N^{-1/2},$$
*dengan eksponen $\tfrac12$ **eksak**.*

### Bukti
Aritmetika langsung dari H1, H2 (di atas). Eksponen $-1-(-\tfrac12)=-\tfrac12$ tak bergantung pada $c_1,c_2$. $\qquad\blacksquare$

### Dukungan untuk H1, H2 (bukti-able, bukan asumsi kabur)
- **H1** ($\Delta\sim N^{-1}$): `random_sphere` berderajat-terbatas; menurut konvergensi **Benjamini–Schramm**, ukuran-spektral empiris $L_{\rm sym}$ konvergen ke limit dengan rapat-keadaan bulk terbatas $\Rightarrow$ $N$ nilai-eigen dalam interval terbatas $\Rightarrow$ jarak-tingkat bulk $\sim1/N$. **Terukur: $N^{-1{,}002}$, CI-95% $[-1{,}004,-1{,}000]$** (6 ukuran × 6 benih).
- **H2** ($v_{\rm lokal}\sim N^{-1}$): identitas trace L1 memberi rata-rata **global** $\bar d/(N-1)$ eksak; menaikkan ke lokal-bulk memerlukan delokalisasi vektor-eigen $L_{\rm sym}$ (tanpa keadaan terlokalisasi anomali). **Terukur: $N^{-1{,}035}$, CI-95% $[-1{,}085,-0{,}991]$.**
- **Konsekuensi** $\varepsilon_c^{\rm spek}$: **terukur $N^{-0{,}485}$, CI-95% $[-0{,}506,-0{,}459]$** — mencakup $-\tfrac12$, dan **jauh lebih ketat** dari uji berbasis-$\langle r\rangle$ sebelumnya ($[-0{,}78,-0{,}27]$), karena definisi spektral menghapus noise pengukuran statistik-tingkat.

**Enam syarat teorema untuk A.1:**
1. Presisi ✅ · 2. Deduktif ✅ (aritmetika, bergantung H1/H2) · 3. Generalitas ✅ (seluruh keluarga `random_sphere`) · 4. Kebaruan ✅ (mengikat identitas trace eksak ke skala crossover) · 5. Non-sirkularitas ✅ · 6. Verifiabilitas ✅.

**Syarat #2 (deduktif) terpenuhi HANYA relatif terhadap H1/H2.** H1 punya jalur bukti Benjamini–Schramm yang jelas; H2 memerlukan lema delokalisasi. Keduanya **bukan** L3.

### Mengapa A.1 tetap "bersyarat" dan bukan teorema penuh
Teorema A.1 menyatakan skala **$\varepsilon_c^{\rm spek}$** (definisi perturbatif). Untuk mengklaim ini adalah skala crossover **GOE→GUE yang teramati** ($\langle r\rangle$), diperlukan **L3**: bahwa $\varepsilon_c^{\rm spek}\propto\varepsilon_c^{\langle r\rangle}$ — yaitu parameter Pandey–Mehta $\Lambda\sim1$ menandai transisi statistik-tingkat. Untuk **matriks Wigner** (entri iid), ini teorema Erdős–Yau (universalitas). Untuk operator kami — Laplacian **geometris** $L_{\rm sym}$ pada bola + perturbasi antisimetrik — kelas universalitasnya **belum dibuktikan** dalam teori matriks-acak. Menutup L3 setara memecahkan masalah universalitas terbuka.

**Vonis A:** 🟡 **TEOREMA BERSYARAT** — naik dari "konjektur presisi" (status R4c-epsc sebelumnya) ke "teorema dengan satu hipotesis universalitas yang **bernama, terlokalisasi, dan diakui-terbuka**". Ini kemajuan sejati: mengubah "asumsi ETH kabur" menjadi "hipotesis universalitas Erdős–Yau untuk operator geometris" — sebuah pernyataan yang dapat dirujuk ke literatur matematika arus utama dan diserang secara terpisah.

---

## Ringkasan: apa yang berubah dari status sebelumnya

| temuan | status lama | status baru | penghalang tersisa |
|---|---|---|---|
| $\gamma=$Loschmidt (R4a↔R4b) | identitas numerik | 🟢 **TEOREMA** (tanpa-syarat) | — (tuntas) |
| $\varepsilon_c\sim N^{-1/2}$ (R4c) | konjektur presisi | 🟡 **teorema bersyarat** | universalitas L3 (Erdős–Yau geometris, terbuka) |

**Jawaban jujur atas pertanyaan USER:** untuk $\gamma=$Loschmidt, jawabannya "sudah bisa saya akui teorema sekarang" — dan saya lakukan. Untuk $\varepsilon_c$, jawabannya "tidak akan pernah teorema tanpa-syarat dengan alat yang saya punya, karena penghalangnya adalah masalah terbuka RMT — tetapi bisa naik ke teorema bersyarat, dan itu batas kejujuran maksimal." Mengenali beda tajam antara keduanya — satu bisa penuh, satu secara struktural tidak — adalah inti kematangan CAEM.

---

## Reproduksibilitas
- **Bagian B:** $L_{\rm sym}$ `random_sphere` N=800; $|\psi_0\rangle=\delta_{v_0}$ (simpul derajat-median); $A(t),\gamma(t)$ via spektrum + cek matriks-langsung `scipy.linalg.expm`; $\beta=2$; galat maks $=0{,}0$ eksak. Handoff: `handoff/gamma_loschmidt.json`.
- **Bagian A:** sapuan $N\in\{400,600,900,1300,1800,2500\}$ × 6 benih; $\Delta_{\rm bulk}$ & $v_{\rm lokal}$ jendela $[0{,}3N,0{,}7N]$, band $|a-b|\in[3,30)$; bootstrap $n=5000$. Handoff: `handoff/r4c_H1H2.json`. Figur: `sig_R4c_teorema_bukti.png`.

*Sumber: `PSI-SIG_R4a_uniter.md` (revival), `PSI-SIG_R4b_born.md` (dekoherensi), `PSI-SIG_R4c_rmt.md` + `PSI-SIG_R4c_teorema_epsc.md` (crossover), `PSI-SIG_Fondasi_v0.1.md` §2.5 (kriteria teorema). Referensi: A. Pandey, M. L. Mehta, Commun. Math. Phys. **87**, 449 (1982); L. Erdős, H.-T. Yau, *A Dynamical Approach to Random Matrix Theory* (2017); I. Benjamini, O. Schramm, Electron. J. Probab. **6** (2001).*
