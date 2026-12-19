# Uji L1b: anisotropi dispersi foton-siklus kristal $K_4$ dan perbandingannya dengan kerucut skalar

*17 Desember 2026. Naskah hasil uji. Pra-registrasi `prereg_L1b_anisotropiFoton_2026-12-17`, sha256 `125caa6ac425c7eb7becade45dba190b1f9edbafa4b573e26ceda250d2c665af`, dibekukan 2026-12-17T01:54:16Z (UTC), sebelum dispersi Kartesius dihitung. Salinan byte-identik: `claude/prereg_L1b_anisotropiFoton_2026-12-17.json`. Induk: `PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md` (prereg `104d9bea`). Belum dijahit ke dokumen master; usulan entri di §5.*

## Abstrak

Uji L1 menunjukkan bahwa foton-siklus kristal $K_4$ tidak birefringen. Uji ini mengukur sisa pelanggaran Lorentz-nya, yaitu ketergantungan laju pada arah dan energi. Hipotesis kerja "satu sisi graf $=\ell_P$" ditulis lebih dulu, mengikuti saran T5 `Telaah_Menyeluruh_Teori_Idris_2026-12-17.md`. Ketiga gerbang lolos, dan keempat ramalan berarah lolos. Laju orde pertama isotrop (sebaran $1{,}2\times10^{-12}$), tidak ada suku orde ganjil, dan koreksi orde $(q\ell)^2$ hanya memuat harmonik $j=0$ dan $j=4$: $\alpha(\hat n)=-0{,}16250+0{,}041667\,K_4(\hat n)$. Koreksinya negatif di semua arah, jadi foton subluminal, dengan $E_{QG,2}$ antara $1{,}70$ dan $1{,}85\,E_P$. Itu sekitar tujuh setengah orde di atas batas LHAASO, sehingga kanal ini lolos tetapi **tidak berdaya-gugur**. Temuan sampingan, di luar pra-registrasi: koefisien anisotropi $a_4$ foton dan kerucut skalar jalan Grover sama, $0{,}041667\approx1/24$, sehingga selisih dispersi kedua sektor isotrop murni pada orde ini.

## 1. Objek dan cara

- **Foton-siklus:** nilai singular tak-nol $d_1(\mathbf q)$ kompleks $[10^3]$ dengan bobot satuan, seperti Uji L1. Beda dengan L1: fase Bloch memakai $\mathbf q$ Kartesius, $\exp(i\mathbf q\cdot R(\mathbf t))$ dengan $R$: $e_1\mapsto(-1,1,1)$, $e_2\mapsto(-1,1,-1)$, $e_3\mapsto(1,1,-1)$ (konvensi Uji J1).
- **Realisasi standar** (tiap simpul di rerata tetangganya): posisi simpul $(0,0,0)$, $(-\tfrac12,\tfrac12,0)$, $(\tfrac12,0,-\tfrac12)$, $(0,-\tfrac12,\tfrac12)$; keenam sisi sepanjang $\ell=1/\sqrt2$.
- **Kerucut skalar pembanding:** $\theta_s(\mathbf q)=\arccos(\lambda_{\max}(A(\mathbf q))/3)$, yaitu kerucut Grover ber-Chern 0 di Γ.
- **Ukuran:** di 300 arah Fibonacci, fit $\omega/q=c(\hat n)[1+\alpha(\hat n)(q\ell)^2+\beta(\hat n)(q\ell)^4]$ pada $q\ell\in[0{,}005;0{,}06]$ (12 titik). Lalu $\alpha(\hat n)=a_0+a_4K_4+a_6K_6$, dengan $K_4=\sum n_i^4-\tfrac35$ dan $K_6$ harmonik kubik $j=6$ (bagian $n_x^2n_y^2n_z^2$ yang ortogonal terhadap $\{1,K_4\}$).
- **Konversi data (di bawah $\ell=\ell_P$):** laju grup $v=c(1+3\alpha(q\ell)^2)$; dengan konvensi $v=1-\tfrac32(E/E_{QG,2})^2$ diperoleh $E_{QG,2}=E_P/\sqrt{2|\alpha|}$.

## 2. Hasil

### Gerbang (semua lolos)

| gerbang | isi | hasil |
|---|---|---|
| G0 | foton kisi kubik sederhana: pulihkan $a_0=-1/40$, $a_4=-1/24$, $a_6=0$ | $-0{,}025000$; $-0{,}0416667$; $9{,}5\times10^{-11}$; sebaran $c$ $5{,}1\times10^{-15}$ |
| G1 | laju kerucut skalar $=1/\sqrt6$ (konvensi sama dengan Uji J1; tidak buta) | $0{,}4082484$ terhadap $0{,}4082483$ |
| G2 | kedua cabang foton berimpit di titik fit | selisih maks $6{,}1\times10^{-16}$ |

### Ramalan

| | ramalan beku | hasil | vonis |
|---|---|---|---|
| R1 | $c(\hat n)$ isotrop, sebaran $<10^{-8}$ | $1{,}2\times10^{-12}$ | **lolos** |
| R2 | tanpa suku orde ganjil, koefisien relatif $<10^{-6}$ | $5{,}0\times10^{-10}$ | **lolos** |
| R3 | $\alpha$ hanya di $j=0,4$: $\lvert a_6\rvert<10^{-3}\max(\lvert a_0\rvert,\lvert a_4\rvert)$, residu $<10^{-3}$ | $a_6=9{,}9\times10^{-8}$; residu relatif $2{,}8\times10^{-7}$ | **lolos** (uji lemah, dipaksa simetri) |
| R4 | di bawah $\ell=\ell_P$: gugur bila $\min E_{QG,2}<6\times10^{-8}E_P$ | $\min E_{QG,2}=1{,}70\,E_P$, maks $1{,}85\,E_P$ | **lolos, tanpa daya gugur** |

**Koefisien foton:** $a_0=-0{,}16250$, $a_4=+0{,}041667$. Di arah khusus $\alpha$ bernilai $-0{,}145833$ pada ⟨100⟩, $-0{,}166667$ pada ⟨110⟩, dan $-0{,}173611$ pada ⟨111⟩; rentang di 300 arah $[-0{,}17360;-0{,}14586]$. Karena $\alpha<0$ di mana-mana, foton subluminal ke semua arah dan paling lambat sepanjang ⟨111⟩. Angka-angka itu cocok dengan $-\tfrac{13}{80}+\tfrac{1}{24}K_4$ (memberi $-\tfrac{7}{48}$, $-\tfrac16$, $-\tfrac{25}{144}$) sampai sekitar $10^{-8}$; bentuk pecahan ini pengamatan, belum diturunkan.

### R5 (deskriptif, tanpa vonis) dan temuan sesudahnya

| sektor | $a_0$ | $a_4$ | $a_4/a_0$ | ⟨100⟩ | ⟨111⟩ |
|---|---|---|---|---|---|
| foton-siklus | $-0{,}162500$ | $0{,}0416667$ | $-0{,}2564$ | $-0{,}145833$ | $-0{,}173611$ |
| kerucut skalar Grover | $-0{,}0236111$ | $0{,}0416667$ | $-1{,}7647$ | $-0{,}006944$ | $-0{,}034722$ |

Menurut kriteria beku, rasio bentuk berbeda 85%, jadi kedua sektor **tidak** punya fungsi anisotropi yang sebanding. Namun tabel memperlihatkan hal yang tidak diramalkan: $a_4$ kedua sektor sama sampai $8\times10^{-9}$. Selisih dispersinya karena itu isotrop murni, $\alpha_{\rm foton}-\alpha_{\rm skalar}=-0{,}13889\approx-5/36$ di setiap arah. Temuan ini **tidak buta**.

Laju dalam satuan $q\ell$: foton $2\sqrt2$ (bobot satuan), skalar $1/(2\sqrt3)$. Rasio keduanya belum bermakna fisis karena laju foton bergantung pada rasio bobot sisi terhadap muka, yang belum ditetapkan oleh aturan dinamika.

## 3. Pembahasan

1. **Foton-siklus konsisten dengan seluruh data waktu tempuh dan polarisasi pada $\ell=\ell_P$.** Tanpa birefringen (L1), tanpa suku linear (R2), dan sisa kuadratiknya subluminal dengan $E_{QG,2}\approx1{,}7$–$1{,}9\,E_P$. Ini kebalikan nasib D13, yang di kanal polarisasi menuntut $\ell\le2{,}5\times10^{-15}\ell_P$.
2. **Tetapi lolos karena data belum peka, bukan karena ramalan tajam terkonfirmasi.** Batas kuadratik terbaik berada sekitar tujuh setengah orde di bawah ramalan. Neraca harus mencatatnya seperti A2: "konsisten, tanpa daya gugur". Ramalan ini baru dapat gagal bila suatu hari terukur pelanggaran Lorentz kuadratik linear-subluminal dengan pola sudut lain, atau pelanggaran orde pertama apa pun.
3. **Sidik jari arah.** Bila efek kuadratik suatu hari terukur, pola $K_4$ dengan perlambatan maksimum di ⟨111⟩ dan minimum di ⟨100⟩, rasio $\alpha_{111}/\alpha_{100}=25/21$, adalah pembeda terhadap model isotrop. Satu orientasi kristal berlaku untuk semua sumber.
4. **Kesamaan $a_4$ antarsektor (konjektur baru, harus diuji lebih keras).** Bila berlaku untuk semua sektor berenergi rendah, anisotropi orde $q^2$ menjadi sifat kristal, bukan sifat partikel, dan pelanggaran Lorentz *diferensial* antarspesies (yang dibatasi jauh lebih ketat daripada pelanggaran universal) tinggal isotrop. Peringatannya terang: G0 memberi $\lvert a_4\rvert=1/24$ juga untuk kisi kubik sederhana. Angka itu mungkin berasal dari deret $\sin x=x-x^3/6$ pada fase Bloch tetangga-terdekat, yaitu sifat generik kisi, bukan fisika. Ini harus dipisahkan dulu (aturan 7, hasil ambigu).

## 4. Batas

- Bobot satuan; laju foton dan rasionya terhadap kerucut skalar belum bermakna sampai ada dinamika uniter untuk sektor siklus.
- Hipotesis $\ell=\ell_P$ adalah anggapan tertulis, bukan turunan. Vonis R4 berlaku hanya di bawahnya; tanpa itu R4 hanya membatasi $\ell\lesssim10^{7}\ell_P$ dalam orde besaran.
- Kesamaan $a_4$ dan bentuk pecahan koefisien diamati sesudah hasil keluar.
- Batas LHAASO $6\times10^{-8}E_P$ dikutip dari dokumen D13, tidak diperiksa ulang ke sumbernya di sesi ini.
- Kristal bebas tanpa interaksi.

## 5. Usulan entri (belum dijahit; keputusan Pak Syams)

| kode usulan | isi | status |
|---|---|---|
| A-baru | Foton-siklus: laju isotrop, tanpa suku orde ganjil, anisotropi $q^2$ berpola $j=0,4$ (R1–R3, prereg `125caa6a`) | lolos (numerik internal; R3 dipaksa simetri) |
| A-baru | Di bawah $\ell=\ell_P$: foton-siklus subluminal kuadratik, $E_{QG,2}=1{,}70$–$1{,}85\,E_P$, terhadap batas $6\times10^{-8}E_P$ (R4) | lolos, dibandingkan dengan data, **tanpa daya gugur** |
| C-baru | ~~$a_4$ universal antarsektor di kristal $K_4$ (foton dan kerucut skalar sama, $\approx1/24$)~~ | ~~konjektur pasca-hoc, tidak buta~~ *[tersalip 17 Des 2026: uji pemisah intan menunjukkan kesamaan ini generik untuk kisi tetangga-terdekat, bukan khas $K_4$; koefisien $-13/80$, $-17/720$, $1/24$ kini teorema. Lihat `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md`.]* |
| hipotesis | H-$\ell$: satu sisi graf $=\ell_P$ | anggapan tertulis; usul masuk register sebagai masukan |

## 6. Uji berikut yang diusulkan

1. **Pisahkan variabel untuk $a_4$** (aturan 7). Ramalan yang dapat dibekukan: bila $a_4$ sifat kristal, sektor ketiga (kerucut Weyl di P, atau kerucut pita datar yang terbuka di bawah gangguan) memberi $a_4$ sama. Kontrol wajib: dua sektor kisi lain yang dikenal analitik (misalnya fonon dan foton kisi kubik) harus diperiksa dulu. Bila keduanya juga sama, kesamaan ini sifat generik tetangga-terdekat dan konjektur dicabut.
2. **Turunkan $-13/80$ dan $1/24$ secara analitik** dari uraian $d_1(\mathbf q)$; murah, dan mengubah R3 dari numerik menjadi teorema.
3. **Dinamika uniter sektor siklus** supaya laju foton terhadap kerucut skalar menjadi ramalan; inilah satu-satunya jalan agar "satu kerucut cahaya" dapat gagal.

## 7. Rekaman dan rujukan

- Pra-registrasi: `run_f6vrcge3khw0amv7t6vxs069eb` (sha256 `125caa6a…65af`).
- Hitungan: `run_qf3dwqnrmkwyzjcv72j9yjagf2` (hasil `L1b_hasil.json`); kompleks dari `run_9bj5vaex8s2jw9tq3z01p52rke`.
- `claude/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md`; `claude/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md` (T5); `claude/PSI-SIG_UjiJ1_KristalK4_2026-12-13.md` (konvensi, $v=1/\sqrt6$); `From Claude Science/Files/PSI-SIG_LIV_K4_Ramalan.md` (batas LHAASO, konvensi $E_{QG}$).
