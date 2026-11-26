# U-Bell/CHSH — violasi-Bell dari eigenvektor $L_{\rm sym}$ graf: substrat deterministik-non-lokal = QM sejati (§7 Bell/superdeterminisme)

**Metodologi: CAEM — cabang komputasi (CHSH + concurrence atas eigenvektor operator-graf).**
**Cabang-hasil: POSITIF-KUAT.** Keterjeratan dan violasi-Bell **lahir** dari struktur-spektral graf (bukan dipasang), $S$ mencapai batas-Tsirelson $2\sqrt2$ **tanpa melampauinya** → QM-emergen SIG adalah **mekanika-kuantum sejati** (bukan klasik, bukan super-kuantum). Menutup beban-§7 "Bell/superdeterminisme": substrat-deterministik SIG mengelak-Bell lewat **non-lokalitas** (spektrum = sifat-global graf), bukan lewat superdeterminisme.

---

## 0. Utang & taruhan-falsifikasi

§7 menandai Bell/superdeterminisme sebagai beban-terbuka: ketaksamaan Bell menuntut substrat deterministik-buta-latar menjelaskan korelasi-EPR, dan jalur-superdeterministik [14] kontroversial. **Taruhan-langsung ke R4:** kita mengaku menurunkan QM lengkap (R4a dinamika-uniter, R4b kaidah-Born, R4c GOE→GUE). Bila klaim itu sejati, keadaan-terjerat SIG **wajib** melanggar Bell hingga $2\sqrt2$; bila tak-bisa, R4 melemah. Tiga kriteria-jatuh (falsifiabel):

1. **$S_{\max}=2$ di semua graf** → QM-emergen sebenarnya hidden-variable-lokal, **R4 gagal**.
2. **$S_{\max}=2\sqrt{1{+}C^2}$ (Horodecki), puncak $2\sqrt2$** → QM-kompleks sejati, hormati Tsirelson. **Konfirmasi-kuat.**
3. **$S_{\max}>2\sqrt2$** → super-kuantum (PR-box), teori **bukan** QM.

## 1. Konstruksi tak-sirkular

**Jebakan-sirkularitas:** menulis-tangan $(|00\rangle{+}|11\rangle)/\sqrt2$ lalu mengukur → trivial $2\sqrt2$ (QM-buku-teks, bukan hasil-SIG). Maka keadaan **wajib lahir sebagai eigenvektor $L_{\rm sym}$ graf**: 4-simpul dipetakan qubit-A$\otimes$qubit-B (indeks-simpul $=2\cdot A{+}B$); keadaan $=$ eigenvektor $L_{\rm sym}$; keterjeratan (concurrence Wootters) dan CHSH ($S_{\max}$ Horodecki, tervalidasi vs optimasi-sudut-numerik) adalah **keluaran-hitung**, bukan masukan.

**Rambu-kebersihan degenerasi:** concurrence hanya **graf-invarian** untuk eigenvektor **non-degenerat** (unik-sampai-fase). Di sub-ruang degenerat, "eigenvektor" tak-unik → concurrence basis-bebas dan **tak-dihitung** sebagai klaim. Semua hasil di bawah dari mode non-degenerat.

## 2. Teorema graf-produk: keterjeratan butuh kopling-bipartisi

Uji-diagnostik pertama membalik dugaan-naif: **semua eigenvektor non-degenerat graf-grid simetris adalah keadaan-produk** ($C{=}0$, $S{=}2$). Sebabnya struktural — adjacency grid $=$ **produk-Cartesian** $A{=}A_1{\times}I+I{\times}A_2$ (jumlah suku-komut) → eigenbasis-produk. Terverifikasi eksak: $A_1\square A_2$ untuk beragam bobot selalu $C{=}0$.

$$\boxed{\ \text{Keterjeratan (hence violasi-Bell) menuntut graf yang MENGOPEL bipartisi — bukan produk-Cartesian.}\ }$$

## 3. Violasi-Bell lahir dari graf-terkopel

Pencarian $2\times10^4$ graf-4-simpul berbobot-acak (enam-tepi mungkin, sebagian di-sparsify): **18.445 memiliki eigenvektor-terjerat non-degenerat**. Concurrence mencapai $C{=}1{,}000$ (Bell-state penuh), $S_{\max}{=}2{,}8284{=}2\sqrt2$. Semua $(C,S)$ jatuh **persis di kurva-Horodecki** $S{=}2\sqrt{1{+}C^2}$ (residual $4{\times}10^{-15}$). $97{,}9\%$ dari yang-terjerat melanggar Bell ($S{>}2$).

## 4. Plafon-Tsirelson: QM sejati, bukan PR-box

Uji-penentu kriteria-2 vs 3, atas $3\times10^4$ graf ($28.640$ eigenvektor-terjerat):

$$S_{\max}=2{,}828427=2\sqrt2\quad(\textbf{0 kasus}\ S>2\sqrt2).$$

**Batas-Tsirelson tak-pernah dilampaui** — SIG-QM adalah mekanika-kuantum sejati (kompleks, Hilbert-space), **bukan** teori super-kuantum PR-box. Ini bukan hasil-yang-dipaksa: tak-ada suku dalam konstruksi yang membatasi $S$ pada $2\sqrt2$; ia muncul karena keadaan-graf adalah vektor-Hilbert sejati dan CHSH-nya tunduk teorema-Tsirelson.

## 5. Resolusi Bell/superdeterminisme

$$\boxed{\ \text{Substrat SIG deterministik TETAPI non-lokal (eigenvektor}=\text{sifat-spektral GLOBAL graf}) \Rightarrow \text{asumsi-lokalitas Bell gagal di substrat.}\ }$$

Teorema-Bell menyingkirkan hidden-variable **lokal**. SIG mengelak **bukan** lewat superdeterminisme (mengorbankan independensi-pengukuran — jalur [14] yang kontroversial), melainkan lewat **non-lokalitas eksplisit**: keadaan-terjerat adalah eigenvektor operator-**global** $L_{\rm sym}$, tak-terfaktor atas bipartisi kecuali graf-produk. Determinisme-substrat (keadaan-graf = hidden-variable) **kompatibel** dengan violasi-Bell justru karena substrat itu non-lokal — persis kelas hidden-variable yang teorema-Bell **tidak** singkirkan. Ini konsisten dengan Driston (§4.x, matriks-kepadatan-graf) dan R4 (QM-emergen).

## 6. Nilai-ilmiah

- **Menutup beban-§7 Bell/superdeterminisme** — bukan dengan superdeterminisme, tapi non-lokalitas-substrat; jalur-kontroversial [14] tak-diperlukan.
- **Menguatkan R4 (level-3 #3) dari arah-independen:** QM-emergen SIG melanggar Bell hingga $2\sqrt2$ **dan** menghormati Tsirelson — dua sifat-tanda QM sejati, kini terukur dari eigenvektor-graf, bukan diasumsikan.
- **Teorema graf-produk** ($A{=}A_1{\times}A_2$ → produk) sumbangan-struktural: menjelaskan **mengapa** ruang-waktu berfoliasi (produk-lembar) itu klasik-separabel di arah-tertentu — keterjeratan butuh kopling-lintas-bipartisi, bukan tumpuk-produk.
- **Batas-jujur:** (i) sistem 2-qubit (4-simpul) minimal — belum multi-qubit / kontekstualitas Kochen–Specker; (ii) "pengukuran" = observabel-Pauli pada sub-ruang qubit (pemetaan simpul→qubit standar, bukan diturunkan-dinamik); (iii) eigenvektor-statik (belum evolusi-uniter penuh R4a di graf-Bell); (iv) concurrence Wootters khusus-2-qubit. Papan-skor: memperkuat #3 (MK) dari arah-fondasi Bell; tetap level-3 (tak-menaikkan, tapi menutup celah-konseptual).

---

*Terhitung: mesin CHSH (Horodecki $2\sqrt{\lambda_1{+}\lambda_2}$ dari matriks-korelasi $T_{ij}$, validasi vs optimasi-sudut-numerik) + concurrence-Wootters, tervalidasi Bell-state/produk/parsial; grid $A{=}A_1{\times}A_2{+}g$-diagonal (pelacakan-degenerasi); teorema graf-produk (Cartesian → produk); pencarian $2$–$3\times10^4$ graf-acak berbobot; plafon-Tsirelson; sebaran $(C,S)$ vs kurva-Horodecki. Figur: `tex/bell_chsh.png`. Handoff: `bell_grid/invariant/tsirelson/scatter.json`. Pendukung: R4a–c (QM-emergen), Driston (matriks-kepadatan-graf).*