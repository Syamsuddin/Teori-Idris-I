# D13 — Ramalan pelanggaran Lorentz dari simpul spin-1 kristal $K_4$ bebas

*Entri baru neraca v37 (kelas D, belum diuji). Pra-registrasi `data/prereg_LIV_K4.json` (sha256 `334e285f`,
dibekukan 2026-12-02T14:32:46Z); skrip `kode/liv_k4.py`; hasil `data/LIV_K4_hasil.json` (sha256 `85fb4c49`); figur
`kode/fig_liv_k4.py`. Pra-registrasi ini **tidak buta**: angka utama sudah terlihat sebelum pembekuan, dan daftar
lengkapnya ada di berkas pra-registrasi. Yang dibekukan adalah aturan gugur ke depan — identifikasi foton, perlakuan
orientasi, konvensi, dan sumber data — sebelum panjang sisi graf diturunkan. Langkah 4 rekomendasi pasca-telaah,
disetujui pengguna 2 Desember 2026.*

![Hukum sudut birefringen kristal K4 bebas dan konsekuensinya bagi panjang sisi graf](../figur/LIV_K4.png)

*Gambar. (a) Birefringen orde-pertama $\eta$ pada $\ell=\ell_P$ sebagai fungsi arah rambat dalam bingkai kubik
kristal (proyeksi Mollweide), $\eta=S_2/\sqrt2$. Lingkaran: enam arah sumbu ⟨100⟩, tempat $\eta=0$; segitiga: delapan
arah ⟨111⟩, tempat $\eta$ maksimum $1/(3\sqrt2)$. (b) Satu sumber, orientasi kristal acak (ukuran Haar): pecahan
orientasi yang memenuhi batas polarisasi GRB 160623A ($\eta<5{,}8\times10^{-16}$, Wei 2025) dan batas waktu-tempuh
LHAASO subluminal ($E_{QG,1}>1{,}0\times10^{20}$ GeV) sebagai fungsi $\ell/\ell_P$; distribusi $S_2$ dari 400.000 arah
acak, dengan asimtot eksak $1{,}5x$ untuk $S_2\leq x$ kecil. (c) Dua sumber terpolarisasi dengan batas $\eta$ yang sama:
$\ell_{\max}$ terbaik atas semua orientasi, $\sqrt2\eta/\sigma(\psi)$; titik = optimasi numerik (48 titik awal per
$\psi$), garis = rumus sebidang $\sigma=\min(\sin^2\psi,\cos^2\psi)/4$.*

## 0. Vonis ringkas

Bila foton adalah eksitasi simpul spin-1 kristal $K_4$ bebas dan satu sisi graf sepanjang $\ell$, koreksi orde-pertama
terhadap dispersi foton **murni birefringen**, dengan hukum sudut eksak

$$\eta(\hat n)=\frac{\ell}{\ell_P}\frac{S_2(\hat n)}{\sqrt2},\qquad S_2=n_x^2n_y^2+n_y^2n_z^2+n_z^2n_x^2\in[0,\tfrac13].$$

Rerata kedua helisitas tidak mendapat koreksi linear sama sekali; koreksi pertamanya kuadratik dan subluminal. Data
polarisasi GRB menuntut $\ell\leq2{,}5\times10^{-15}\ell_P$ pada arah terburuk, dan
$\ell\leq(0{,}66$–$2{,}8)\times10^{-14}\ell_P$ bila ada dua sumber terpolarisasi berarah umum.

**Status: ⚪ BELUM-DIUJI, bersyarat.** Selama $\ell$ belum diturunkan, entri ini hanya membatasi $\ell$ dan belum dapat
gagal. Ia gugur bila program menurunkan $\ell$ di atas batas itu. Akibat yang sudah terbaca sekarang: graf yang sisinya
sepanjang panjang Planck tidak cocok dengan foton kristal $K_4$ bebas, sekitar empat belas orde besaran.

## 1. Objek dan identifikasi

- **Objek.** Kristal $K_4$, yaitu penutup abelian maksimal graf lengkap $K_4$ (Sunada 2008): kisi bcc dengan empat simpul
  per sel. Operator $H=A$; $L=3I-A$ dan $L_{\rm sym}=I-A/3$ punya vektor eigen sama, sehingga rasio di bawah tidak
  bergantung pada pilihan operator. Bebas, tanpa interaksi, tanpa respons-balik geometri.
- **Identifikasi utama (H-LIV-a).** Foton = eksitasi simpul spin-1 di $\Gamma$ ($E=-1$); dua helisitas = kerucut atas
  dan bawah simpul yang sama (medan nyata, satu keadaan acuan). Laju simpul $v=ta/2$ ditetapkan sama dengan $c$.
- **Identifikasi cadangan (H-LIV-b)** dicatat hanya untuk menutup peralihan pasca-hoc: dua helisitas dari dua simpul
  ($\Gamma$ dan $H$). Ia menuntut dua keadaan acuan pada $E=\mp1$, bertentangan dengan syarat gerbang kerucut (iii), dan
  hanya boleh dipakai lewat entri neraca baru dengan argumen mandiri.
- **Orientasi.** Orientasi kristal terhadap langit adalah tiga sudut Euler bebas, dan satu orientasi berlaku untuk
  semua sumber.

## 2. Hukum sudut, eksak

Di sekitar simpul, $E=E_0+wq+c(\hat n)q^2+O(q^3)$, dihitung dengan teori gangguan terdegenerasi yang eksak pada orde
$q^2$ dan diperiksa terhadap cocok polinom. Pada 4.000 arah Fibonacci:

| besaran | hasil (satuan $t=1$, $a=1$) | simpangan maksimum |
|---|---|---|
| kerucut spin-1 di $\Gamma$ dan $H$ | $c=S_2/8$, sama di kerucut atas dan bawah | $2{,}8\times10^{-16}$ |
| pita datar di $\Gamma$ | $c=-1/16+S_4/8$, $S_4=\sum_in_i^4$ | $1{,}3\times10^{-16}$ |
| simpul Weyl di $P$ | $c=1/(24\sqrt3)\pm n_xn_yn_z/4$ (ganjil-arah) | $1{,}0\times10^{-16}$ |

Akibatnya $\kappa=E_{QG,1}/E_P=1/(\sqrt2S_2)$ pada $\ell=\ell_P$: minimum $2{,}1213=3/\sqrt2$
di ⟨111⟩, median $3{,}18$, dan tak hingga di ⟨100⟩. Sepanjang ⟨100⟩ kedua helisitas berimpit
sampai presisi mesin (selisih frekuensi $\leq7{,}8\times10^{-16}$ untuk $q\leq0{,}08/a$). Rerata helisitas
tidak punya suku $q^2$ ($1{,}8\times10^{-11}$); suku pertamanya $q^3$, setara pelanggaran kuadratik subluminal
dengan $E_{QG,2}=(2{,}12$–$2{,}60)(\ell_P/\ell)E_P$. Simpul Weyl bukan calon foton dan tidak
dibandingkan dengan data; suku ganjil-arahnya mencatat bahwa kristal ini kiral.

## 3. Kontrol wajib

Semua lulus; bila satu gagal, tak satu angka pun dibekukan ke neraca.

| kontrol | isi | nilai | vonis |
|---|---|---|---|
| K1 | laju spin1 | $6{,}7\times10^{-16}$ | lulus |
| K1 | laju Weyl | $5{,}0\times10^{-16}$ | lulus |
| K1 | pita datar w | $4{,}7\times10^{-16}$ | lulus |
| K2 | isotropi dasar relstd | $2{,}9\times10^{-16}$ | lulus |
| K3 | TR Gamma | $3{,}5\times10^{-16}$ | lulus |
| K3 | TR H | $2{,}6\times10^{-16}$ | lulus |
| K4 | gangguan vs cocok | $1{,}2\times10^{-9}$ | lulus |
| K5 | cermin kiral | $3{,}3\times10^{-16}$ | lulus |
| K6 | hukum S2 | $2{,}8\times10^{-16}$ | lulus |
| K7 | rerata tanpa q2 | $1{,}8\times10^{-11}$ | lulus |
| K7 | selisih nol 100 | $7{,}8\times10^{-16}$ | lulus |

## 4. Konsekuensi data

**Polarisasi (identifikasi utama).** Wei 2025 memberi $\eta<5{,}8\times10^{-16}$ dari polarimetri terpilah-energi GRB
160623A, dalam konvensi $\omega_\pm=k(1\pm\eta k/E_P)$ yang sama dengan definisi $\eta$ di atas.

- Arah terburuk: $\ell\leq2{,}5\times10^{-15}\ell_P$.
- Satu sumber dengan orientasi bebas selalu dapat diloloskan, karena $S_2=0$ di ⟨100⟩. Tetapi pada $\ell=\ell_P$ hanya
  pecahan $1{,}2\times10^{-15}$ dari semua orientasi yang lolos.
- Dua sumber dengan batas $\eta$ yang sama, terpisah sudut $\psi$: $\ell_{\max}(\psi)=\sqrt2\eta/\sigma(\psi)$, dengan
  $\sigma(\psi)=\min_{\hat a\cdot\hat b=\cos\psi}\max(S_2(\hat a),S_2(\hat b))$.

| $\psi$ | $\sigma$ numerik | $\min(\sin^2\psi,\cos^2\psi)/4$ | $\ell_{\max}/\ell_P$ |
|---|---|---|---|
| $15^\circ$ | $0{,}016747$ | $0{,}016747$ | $4{,}9\times10^{-14}$ |
| $30^\circ$ | $0{,}062500$ | $0{,}062500$ | $1{,}3\times10^{-14}$ |
| $45^\circ$ | $0{,}125000$ | $0{,}125000$ | $6{,}6\times10^{-15}$ |
| $60^\circ$ | $0{,}062500$ | $0{,}062500$ | $1{,}3\times10^{-14}$ |
| $75^\circ$ | $0{,}016747$ | $0{,}016747$ | $4{,}9\times10^{-14}$ |
| $85^\circ$ | $0{,}001899$ | $0{,}001899$ | $4{,}3\times10^{-13}$ |

Ramalan agen yang dibekukan, bahwa optimum dua sumber selalu sebidang sehingga $\sigma(\psi)=\min(\sin^2\psi,\cos^2\psi)/4$,
**bertahan**: pada 37 nilai $\psi$ selisih terbesar $5{,}6\times10^{-17}$ (ambang gugur
$10^{-6}$). Maka $\sigma(\psi)\leq1/8$ dan bernilai nol hanya di $\psi=0^\circ,90^\circ,180^\circ$. Untuk $\psi$ di
$20^\circ$–$70^\circ$ atau $110^\circ$–$160^\circ$, $\ell_{\max}=(6{,}6\times10^{-15}$–$2{,}8\times10^{-14})\ell_P$.

**Waktu tempuh.** Di bawah identifikasi utama tidak ada geser waktu-tempuh linear. Batas kuadratik
($E_{QG,2}>6\times10^{-8}E_P$, LHAASO 2024; Piran dan Ofengeim 2024 memberi $5{,}8\times10^{-8}E_P$ subluminal) hanya menuntut $\ell\leq3{,}5\times10^{7}\ell_P$. Di bawah identifikasi
cadangan H-LIV-b, ketiga analisis GRB 221009A memberi (subluminal / superluminal):

| analisis | $E_{QG,1}/E_P$ | $\ell_{\max}/\ell_P$ arah terburuk | orientasi yang lolos pada $\ell_P$ |
|---|---|---|---|
| LHAASO Collaboration 2024 | $8{,}20$ / $9{,}02$ | $0{,}26$ / $0{,}24$ | $14{,}4\%$ / $13{,}0\%$ |
| Yang dkk. 2024 | $12{,}05$ / $5{,}33$ | $0{,}18$ / $0{,}40$ | $9{,}6\%$ / $23{,}9\%$ |
| Piran & Ofengeim 2024 | $5{,}90$ / $6{,}20$ | $0{,}36$ / $0{,}34$ | $21{,}2\%$ / $20{,}0\%$ |

Ketiganya berasal dari satu sumber, jadi orientasi bebas dapat meloloskannya.

## 5. Apa artinya

- **Ini bukan falsifikasi.** Program belum punya derivasi $\ell$, dan tanpa $\ell$ entri ini hanya mengubah data
  polarisasi menjadi batas atas $\ell$ (tingkat kepercayaan 95% sumbernya).
- **Tetapi bebannya berat.** Gagasan dasar program adalah graf informasi berskala Planck. Foton kristal $K_4$ bebas cocok
  dengan data hanya bila sisi graf setidaknya sekitar $10^{14}$ kali lebih pendek dari panjang Planck. Derivasi apa pun
  yang memberi $\ell\sim\ell_P$ akan menggugurkan D13.
- **Jalan keluar yang ada, dan harganya.** (i) Interaksi menghapus suku $S_2/8$ sampai empat belas orde besaran; tanpa
  mekanisme yang diturunkan, itu penyetelan halus. (ii) Foton bukan eksitasi simpul kristal $K_4$; maka D13 dicabut dan
  geometri tiga dimensi makalah PSI v1.0 kehilangan kandidat foton paling langsung yang ia punya. (iii) Semua sumber
  terpolarisasi kebetulan terletak dalam $2{,}9\times10^{-8}$ radian dari salah satu enam arah sumbu kubik kristal.
- **Uji pembeda yang tersedia bila $\ell$ kelak kecil tetapi tidak nol:** birefringen linear yang hilang tepat di enam
  arah langit yang saling tegak lurus dan maksimum di delapan arah ⟨111⟩, dengan pola $S_2(\hat n)$ di antaranya.

## 6. Koreksi atas rekomendasi 27 November

Dokumen rekomendasi pasca-telaah menulis bahwa kristal bebas "tertolak dengan faktor sekitar 4,7" dan "agar lolos,
$\ell\leq0{,}21\ell_P$". Ada tiga kekeliruan dalam kalimat itu:

1. **Kanal yang salah.** Di bawah identifikasi satu-simpul, koreksi linear murni birefringen, jadi batas yang mengikat
   adalah polarisasi, bukan waktu tempuh. Batasnya sekitar empat belas orde besaran lebih ketat.
2. **Orientasi diabaikan.** Angka itu memakai arah terburuk. Dengan orientasi bebas, satu sumber tidak dapat menolak apa
   pun; penolakan menuntut dua sumber atau lebih.
3. **Angka batas dibulatkan.** "$E_{QG,1}>10E_P$" adalah pembulatan. Angka makalah LHAASO
   $1{,}0\times10^{20}$ GeV (subluminal) dan $1{,}1\times10^{20}$ GeV (superluminal), yaitu $8{,}2E_P$ dan $9{,}0E_P$
   dengan $E_P=1{,}22\times10^{19}$ GeV.

## 7. Batas keberlakuan

- Kristal bebas tanpa interaksi; interaksi dapat mengubah koefisien $c(\hat n)$, dan entri baru wajib dibuat bila itu
  terjadi.
- Identifikasi foton dengan simpul spin-1 adalah hipotesis, dan konvensi $E_P=\hbar c/\ell_P$ dengan satu sisi graf
  sepanjang $\ell$ adalah pilihan.
- Batas polarisasi mengandaikan sudut polarisasi intrinsik sumber tidak bergantung energi.
- Hanya satu batas polarisasi yang dipakai, dan angkanya diperiksa ulang dari sumbernya ($|\eta|<5{,}8\times10^{-16}$
  pada tingkat kepercayaan 95%). Batas polarimetri tunggal yang lebih ketat dalam literatur, berorde $10^{-16}$,
  bertumpu pada argumen depolarisasi yang menurut Wei (2025) kurang kokoh secara statistik. Batas itu tidak dipakai;
  memakainya hanya akan memperketat batas di atas.
- Angka kuadratik LHAASO ($6\times10^{-8}E_P$) dan Piran–Ofengeim ($5{,}8\times10^{-8}E_P$ subluminal) diperiksa
  ulang dari teks sumbernya. Keduanya tidak mengubah kesimpulan.
- Angka $21{,}1$ dan $13{,}8\times10^{19}$ GeV sempat dipakai sebagai batas LHAASO dalam perhitungan penjajakan
  sebelum pembekuan, tanpa sumber. Pra-registrasi benar menyebutnya tidak didukung sumber mana pun; angka itu dibuang.
- **Erata pra-registrasi.** Berkas pra-registrasi mengatributkan *Phys. Rev. D* 109, L081501 (arXiv:2308.03031)
  kepada Finke dan Razzaque. Penulisnya T. Piran dan D. D. Ofengeim; angka yang dikutip benar. Berkas yang sudah
  dibekukan tidak diubah. Skrip menerapkan koreksi nama saat menulis hasil dan mencatatnya di kunci `erata_prereg`;
  seluruh 485 nilai numerik hasil identik dengan versi sebelum koreksi; yang berubah hanya satu label sumber.
- Analisis dua sumber memakai batas $\eta$ yang sama untuk kedua sumber dan tidak memakai posisi langit sebenarnya.
  Aturan beku untuk evaluasi akhir memakai posisi dan batas tiap sumber dari publikasinya.

## Rujukan

1. T. Sunada (2008). Crystals that nature might miss creating. *Notices Amer. Math. Soc.* 55, 208–215.
2. J.-J. Wei (2025). New tests on Lorentz invariance violation using energy-resolved polarimetry of gamma-ray bursts.
   *Astrophys. J.* 983, 164 (arXiv:2503.18277).
3. LHAASO Collaboration (2024). Stringent tests of Lorentz invariance violation from LHAASO observations of GRB 221009A.
   *Phys. Rev. Lett.* 133, 071501.
4. Y.-M. Yang dkk. (2024). Constraints on Lorentz invariance violation from the LHAASO observation of GRB 221009A.
   *JCAP* 04, 060.
5. T. Piran, D. D. Ofengeim (2024). Lorentz invariance violation limits from GRB 221009A. *Phys. Rev. D* 109, L081501.
