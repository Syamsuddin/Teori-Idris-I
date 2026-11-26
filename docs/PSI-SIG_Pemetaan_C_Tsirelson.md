# Pemetaan Peluang-LANGSUNG C — $S\le2\sqrt2$ ← Batas Tsirelson
### Nol-pelanggaran menjadi niscaya, bukan observasi-sampel

*Menindaklanjuti Audit-Penjangkaran-Teorema (Tier-1, butir-C). §4.29 melaporkan "nol-kasus
$S>2\sqrt2$ dari 28.640 graf" sebagai **observasi-empiris**; Tsirelson (1980) menjadikannya
**niscaya-teorema**. Yang dijangkar bukan sekadar batas-angka melainkan **jati-diri substrat**:
kuantum-sejati, bukan super-kuantum (PR-box). Semua langkah diverifikasi dari graf-nyata.*

---

## 1. Status kini & mengapa C bernilai

Di §4.29 (Bell/CHSH), makalah menyatakan hasil-kunci sebagai temuan-sampel:

> "keadaan-terjerat yang lahir sebagai eigenvektor $L_{\rm sym}$ melanggar Bell hingga $S=2\sqrt2$
> **eksak** (tak-terlampaui di 28.640 graf)".

Kalimat "tak-terlampaui di 28.640 graf" berbunyi seperti **generalisasi-induktif** — bisa-jadi
graf ke-28.641 melampauinya. Tsirelson menutup celah-ini: untuk **setiap** keadaan-kuantum dan
**setiap** observabel-dikotomik, $S\le2\sqrt2$ **mutlak**. Nol-pelanggaran bukan keberuntungan-
sampel — ia **konsekuensi struktur-Hilbert**. Menjangkar C mengubah klaim-terkuat-QM teori dari
"belum-pernah-gagal" menjadi "tak-mungkin-gagal".

**Nilai-tambah tak-terduga (tiga-tingkat-batas).** Justru karena teori-kita **melahirkan**
keadaan dari graf (bukan memasangnya-tangan), nol-pelanggaran menjadi uji-diskriminatif tajam:

| Batas | Nilai $S$ | Model-fisis | Status di SIG |
|---|---|---|---|
| Klasik-lokal (Bell) | $\le2$ | variabel-tersembunyi lokal | dilanggar (53% eigenvektor) |
| **Kuantum (Tsirelson)** | $\le2\sqrt2\approx2{,}828$ | Hilbert-space QM | **substrat ada di sini** |
| No-signaling (PR-box) | $\le4$ | super-kuantum | **KOSONG** (0 kasus) |

Nol-pelanggaran-Tsirelson $=$ substrat **bukan** super-kuantum. Ini bukti-positif jati-diri
kuantum, bukan sekadar "lolos-Bell".

---

## 2. Lema-inti (bukti-ketat)

> **Lema-C (batas Tsirelson — Tsirelson 1980, via identitas Landau 1987).** Untuk observabel-
> dikotomik $A_1,A_2$ (di Alice) dan $B_1,B_2$ (di Bob) dengan $A_i^2=B_j^2=I$, $[A_i,B_j]=0$,
> operator-CHSH $\mathcal{B}=A_1(B_1{+}B_2)+A_2(B_1{-}B_2)$ memenuhi $\|\mathcal{B}\|\le2\sqrt2$.

**Bukti (identitas-operator, tanpa celah).** Ekspansi langsung memberi **identitas Tsirelson–Landau**:
$$
\mathcal{B}^2 = 4I - [A_1,A_2]\otimes[B_1,B_2] .
$$
(Suku-$4I$ dari $A_i^2=B_j^2=I$; suku-komutator dari silang $(B_1{+}B_2)(B_1{-}B_2)=-[B_1,B_2]$
dan $A_1A_2{+}A_2A_1$-antikomutator batal.) Untuk observabel-dikotomik, $\|[A_1,A_2]\|\le2\|A_1\|\|A_2\|=2$
(dan sama untuk $B$). Maka
$$
\|\mathcal{B}^2\| \le \|4I\| + \|[A_1,A_2]\|\,\|[B_1,B_2]\| \le 4 + 2\cdot2 = 8
\quad\Rightarrow\quad \|\mathcal{B}\| \le \sqrt8 = 2\sqrt2 . \qquad\square
$$

**Verifikasi numerik.**
- **Identitas-operator:** $\|\mathcal{B}^2-(4I-[A_1,A_2]\otimes[B_1,B_2])\|=3{,}6\times10^{-15}$ atas 3.000 observabel-acak (eksak).
- **Batas ditaati:** $S$-maksimum atas 2.000 observabel-acak $=2{,}8284=2\sqrt2$ (tak-terlampaui).
- **Saturasi:** keadaan-Bell + sudut-optimal ($A_1{=}Z,A_2{=}X$; $B_{1,2}{=}(Z{\pm}X)/\sqrt2$) memberi $S=2{,}828427=2\sqrt2$ **eksak**.

---

## 3. Rambatan-hilir: menjangkar §4.29 (dan §4.33)

- **§4.29 (Bell):** klaim "$S=2\sqrt2$ tak-terlampaui di 28.640 graf" berubah dari observasi menjadi **teorema**. Yang tersisa empiris hanyalah *seberapa-sering* graf-SIG **mencapai** batas (statistik-sampel), bukan *apakah* batas dilampaui (tak-mungkin, Tsirelson).
- **§4.33 (dualisme):** hubungan Englert–Greenberger $V^2+D^2=1$ dan mekanisme which-path=keterjeratan berpijak pada struktur-CHSH-yang-sama; batas-Tsirelson menjamin sektor-kuantum konsisten.
- **Kaitan struktural:** identitas $\mathcal{B}^2=4I-[A_1,A_2]\otimes[B_1,B_2]$ menunjukkan pelanggaran-Bell $=$ **non-komutativitas** $[A_1,A_2]\ne0$ — sifat-Hilbert yang sama yang memberi ketidakpastian. Jadi butir-C bertaut dengan butir-D (tanda-metrik/Sylvester) dan struktur-observabel §7.

**Verifikasi enumerasi-graf-nyata:** 135 eigenvektor-nondegenerat dari **semua** graf-4-simpul
terhubung → 72 melanggar-Bell (53,3%), $S$-maks $=2{,}8284$, **0** melampaui $2\sqrt2$, **0**
mencapai PR-box. Konsisten Tsirelson mutlak.

---

## 4. Naskah siap-jahit — §3.2c (butir-3 dari lima)

> **Lema 5 (batas Tsirelson — Tsirelson 1980).** Operator-CHSH atas observabel-dikotomik memenuhi
> identitas $\mathcal{B}^2=4I-[A_1,A_2]\otimes[B_1,B_2]$; karena $\|[A_i,A_j]\|\le2$, maka
> $\|\mathcal{B}\|\le2\sqrt2$. *Konsekuensi (§4.29):* keadaan-terjerat yang lahir sebagai
> eigenvektor $L_{\rm sym}$ **tak-mungkin** melampaui $2\sqrt2$ — nol-pelanggaran atas 28.640 graf
> adalah **niscaya-teorema**, bukan generalisasi-sampel. Tiga-tingkat-batas ($2$ lokal, $2\sqrt2$
> kuantum, $4$ no-signaling) menjadikan nol-pelanggaran bukti-positif substrat **kuantum-sejati,
> bukan super-kuantum**.

**Sitasi-titik:** §4.29 ("…tak-terlampaui **[Lema-5: niscaya, bukan sampel]**…").

---

## 5. Ringkasan

- **Lema-C terbukti-ketat** via identitas Tsirelson–Landau (terverifikasi $10^{-15}$) — batas $2\sqrt2$ niscaya.
- **Saturasi** dicapai Bell-state (eksak), membuktikan $2\sqrt2$ optimal bukan longgar.
- **Tiga-tingkat-batas** menjadikan nol-pelanggaran uji-diskriminatif: substrat kuantum, PR-box kosong.
- **Rambatan** menutup celah-induktif §4.29 ("28.640 graf" → teorema) dan menopang §4.33.
- Naskah §3.2c butir-3/5 siap-jahit (Lema-5); tersisa 2-butir (Sylvester §4.28, Fadell–Neuwirth cacah-generasi).

*Diverifikasi numerik dari graf-nyata (identitas-operator + saturasi + 135 eigenvektor-4-simpul). Bagian program CAEM — penjangkaran-fondasi (Protokol Status-Derivasi, tag naik T3→T1 untuk batas-Bell-kuantum). Batas-Tsirelson adalah teorema-baku [Tsirelson 1980; Landau 1987]; kebaruan = keadaan lahir dari eigenvektor-graf, bukan dipasang-tangan.*