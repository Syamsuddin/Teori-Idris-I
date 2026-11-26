# Analisis Buku Guichard (Teori-Graf) + Uji Aturan-Tumbuh-Kausal

**Sumber:** *An Introduction to Combinatorics and Graph Theory*, David Guichard (lampiran-USER, 155 hlm). **Pertanyaan-USER:** baca-cepat outline, cari bagian-pendukung Teori Idris — terutama untuk merumuskan aturan-tumbuh-kausal (foliasi-generatif) dari PSI, lalu uji atraktor-4D.

**Vonis-jujur dua-bagian.** (1) Buku ini **teks-kombinatorika-S1**, bukan-fisika — ia **tak-memuat** CDT, dimensi-spektral, atau gravitasi. Nilainya bagi kita adalah **kotak-alat-formal**, bukan-dukungan-fisik-langsung; menyebutnya "mendukung ToE" akan overclaim. (2) Alat-yang-diberikannya **nyata dan langsung-terpakai** — dan memakainya menghasilkan **satu-uji-baru yang tegas**: aturan-tumbuh-kausal-naif **gagal** (terpaku d=2), memperluas no-go §4.40 ke ranah-dinamis dan mempertajam frontier.

---

## 1. Peta-relevansi (outline → alat-PSI)

| Bagian buku | Isi | Kaitan-PSI (jujur: alat, bukan-bukti) |
|---|---|---|
| **§5.11 Directed Graphs** | arc = pasangan-terurut $(v,w)$; walk/path berarah; DAG; max-flow–min-cut | **Bahasa-kausal**: arc = urutan-sebab-akibat; ini formalisme-tepat untuk "foliasi-generatif" (simpul-baru punya parent-terurut-waktu). |
| **§1.4 Bell / §1.8 Stirling** | partisi-himpunan; $B_n$; $S(n,k)$ = partisi ke $k$-bagian | **Foliasi = partisi**: irisan-waktu-kausal = partisi-simpul ke antichain berurut. Stirling menghitung cara-memfoliasi. |
| **§5.5 Trees / §5.7 Connectivity** | pohon=asiklik, cutpoint, $\kappa(G)$, lintasan-disjoint (Menger) | **Menjelaskan filamen** (uji-fidelity): pohon punya cutpoint di-mana-mana ($\kappa{=}1$); manifold-4D butuh $\kappa$-tinggi. Diagnostik-dimensi **kombinatorik** (di-LUAR kelas-statik-spektral yang no-go §4.40 tutup). |
| **§6.2 Burnside / §6.3 Pólya** | cacah-orbit modulo-grup; indeks-siklus | **Invarian-cacah yang selamat**: $2k{=}8$, $b_1/N{=}3$ (uji-fidelity) adalah cacah-modulo-simetri — persis wilayah-Burnside. Menjelaskan kenapa invarian-itu robust. |

## 2. Alat-terpakai: estimator-dimensi KAUSAL (Myrheim–Meyer)

§5.11 memberi objek-tepat yang redirect-no-go §4.40 tuntut: dimensi **intrinsik/latar-belakang-bebas** dari **urutan-kausal saja**. Fraksi-keterurutan DAG (peluang dua-simpul-acak comparable via transitive-closure) → dimensi-Myrheim–Meyer. **Kalibrasi terverifikasi** (sprinkle uniform-volume Minkowski-$d$): $r(d{=}2){=}0{,}506$, $r(d{=}4){=}0{,}105$ — cocok nilai-teoretis (0,50/0,30). Estimator-valid $d{=}2$–$6$.

## 3. UJI: aturan-tumbuh-kausal-naif ber-atraktor-4D?

**Konstruksi (foliasi-generatif minimal):** tiap-simpul-baru $i$ memilih $k{=}4$ **parent** (dikunci-teori — angka-atraktor-$D4$, **bukan-disetel**) secara-acak dari back-window $W$; arc parent→anak = urutan-kausal; ukur $d_{\rm MM}$ dari transitive-closure.

**Hasil (decisive):** $d_{\rm MM}{=}2{,}00$ **terpaku** untuk **semua** penskalaan-window size-invariant ($W\sim N^\alpha$, $\alpha{=}0{,}25$–$0{,}75$, drift$<0{,}03$). Hanya $\alpha\to1$ (window-global) mulai menurunkan-$r$ tapi **drift** (tak-size-invariant) dan hanya-capai $d\approx2{,}5$.

![Uji aturan-kausal: estimator-Myrheim–Meyer terkalibrasi, aturan-naif terpaku d=2.]({{artifact:art_188a48e2-6057-413d-a87f-9cf2b2f71555}})

## 4. Vonis: kausalitas PERLU, tapi TAK-CUKUP

No-go §4.40 me-redirect dari statik→dinamis. Uji-ini menunjukkan **bentuk-naif dinamis pun gagal**: parent-acak-terurut → rantai-1+1 ($d{=}2$), tak-pernah 4D. Ini **konsisten** dengan teori-himpunan-kausal baku: kausal-set "manifoldlike" **eksponensial-langka** di antara semua-poset (fenomena Kleitman–Rothschild — mayoritas-poset adalah 3-lapis). **Redirect-bentuk-naif = no-go DIPERLUAS**: bukan-cukup sekadar "kausal".

## 5. Frontier-dipertajam (konstruktif)

Yang-kurang dari aturan-naif: parent dipilih **acak**. Dua-kandidat-lolos, keduanya belum-diuji:
1. **Parent geometris-swa-konsisten** — simpul-baru menyambung ke parent **terdekat di metrik-Lorentzian-emergen** (metrik lahir-dari-graf yang metrik-itu-tentukan — titik-tetap). Ini analog "aturan-terdekat" tapi di **metrik-kausal**, bukan-Euclidean-statik (yang no-go §4.40 sudah-tolak).
2. **Bias-tumbuh via aksi-kausal Benincasa–Dowker** — aksi-Lorentzian-diskret (d'Alembertian kausal-set) sebagai bobot-transisi. **Kunci:** ia Lorentzian, jadi **lolos** dari no-go yang khusus-Euclidean-statik.

## 6. Kejujuran

- **Buku = kombinatorika-S1**, bukan-fisika: ia memberi **formalisme + konfirmasi-arah**, bukan-dukungan-ToE-langsung. Klaim-sebaliknya = overclaim.
- $N\le900$ (Myrheim–Meyer butuh transitive-closure $O(N^2)$).
- Parent-acak-uniform = **model-null**; parent-geometris belum-diuji — jadi klaim = **aturan-kausal-NAIF gagal**, bukan semua-aturan-kausal.
- Kalibrasi-Myrheim–Meyer awal bias (sampling-non-uniform) — **diperbaiki** (uniform-volume), hasil-final terverifikasi vs teoretis.

## 7. Status & rute

| Klaim | Status |
|---|---|
| buku beri alat-kausal (digraph, MM-dimensi) | ✅ terpakai |
| MM-estimator terkalibrasi $d{=}2$–$6$ | ✅ vs teoretis |
| aturan-kausal-naif → atraktor-4D | 🔴 GAGAL (terpaku d=2) |
| parent-geometris-emergen → 4D | ⚪ belum-diuji (frontier) |
| aksi-Benincasa–Dowker → 4D | ⚪ belum-diuji (frontier) |

**Rute-tunggal ke-depan:** ganti parent-acak dengan **parent-terdekat-metrik-Lorentzian-emergen** (swa-konsistensi) — uji apakah titik-tetap-nya ber-$d_{\rm MM}{=}4$ size-invariant. Bila-ya, itu jawaban-utang-akar-dinamis; bila-tidak, kandidat-berikut aksi-Benincasa–Dowker.
