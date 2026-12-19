# Uji L1c: bukti eksak degenerasi foton-siklus, rumus tertutup dispersinya, dan uji pemisah anisotropi

*17 Desember 2026. Naskah hasil uji. Pra-registrasi `prereg_L1c_bukti_dan_pemisah_a4_2026-12-17`, sha256 `7596799b6a8eef0b87146e6f9da162a0b042aa1aa97628734324a54309ff8c55`, dibekukan 2026-12-17T02:20:48Z (UTC), sebelum hitung. Salinan byte-identik: `claude/prereg_L1c_bukti_pemisah_a4_2026-12-17.json`. Induk: `PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md` (Lema 13) dan `PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md` (konjektur C-a4). Belum dijahit ke dokumen master.*

## Abstrak

Tiga langkah susulan uji foton-siklus. **(1)** Lema 13 (kedua helisitas berimpit) kini **teorema**: identitas polinom Laurent $\mathrm{tr}(H)^2=4e_2(H)$ berlaku eksak untuk $H=d_1^\dagger d_1$, sehingga $H(\mathbf q)=\omega^2(\mathbf q)\,P_T(\mathbf q)$ di setiap $\mathbf q$. **(2)** Dispersi foton punya **rumus tertutup**: $\omega^2=6\sum_{\rm 4\ tetangga\ BCC}(1-\cos\mathbf q\cdot\mathbf b)+2\sum_{\rm 3\ tetangga\ kedua}(1-\cos\mathbf q\cdot\mathbf c)$, yaitu dispersi fonon kisi BCC dengan pegas tetangga pertama dan kedua. Koefisien anisotropi $-13/80+K_4/24$ (foton) dan $-17/720+K_4/24$ (kerucut skalar) terbukti eksak. **(3)** Uji pemisah pada kisi intan: kesamaan koefisien $a_4$ antara foton dan skalar muncul juga di sana ($1/36$ untuk keduanya, selisih relatif $8\times10^{-8}$). Hipotesis "kesamaan ini sifat generik kisi" **tegak**, sehingga konjektur C-a4 turun dari "sidik jari kristal $K_4$" menjadi "sifat umum". Hasil negatif yang jujur: kebetulan yang tampak menarik ternyata bukan ciri khas teori.

## 1. Lema dan bukti

**Lema 14 (teorema; status: dibuktikan sebagai identitas aljabar, diverifikasi simbolik).** Misalkan $H(\mathbf q)=d_1(\mathbf q)^\dagger d_1(\mathbf q)$ pada kompleks $[10^3]$ kristal $K_4$ berbobot satuan.

(a) $\mathrm{tr}(H)^2-4e_2(H)=0$ sebagai polinom Laurent dalam $x=e^{iq_1},y=e^{iq_2},z=e^{iq_3}$, dengan $e_2$ jumlah minor utama $2\times2$.

(b) $\mathrm{tr}(H)=\sum_{f,k}\bigl(2-x^{\Delta_{fk}}-x^{-\Delta_{fk}}\bigr)$, dengan $\Delta_{fk}$ translasi antara dua lintasan sisi $k$ di muka $f$ (30 suku).

(c) Di setiap $\mathbf q\ne0$, $H(\mathbf q)=\omega^2(\mathbf q)P_T(\mathbf q)$ dengan $\omega^2=\tfrac12\mathrm{tr}(H)$ dan $P_T$ proyektor rank 2. Di Γ, $H=0$.

*Bukti.* (a) dan (b): ekspansi simbolik penuh (SymPy 1.14), sisa tepat nol. (c): untuk $\mathbf q\ne0$, Laplacian Bloch $d_0^\dagger d_0$ graf terhubung tidak punya nilai eigen nol, jadi $\mathrm{rank}\,d_0=4$. Karena $d_1d_0=0$, $\mathrm{im}\,d_0\subseteq\ker d_1$ dan $\mathrm{rank}\,H\le6-4=2$. Tulis nilai eigen tak-nolnya $\mu_1,\mu_2$ (mungkin nol). Maka $\mathrm{tr}H=\mu_1+\mu_2$, $e_2=\mu_1\mu_2$, dan (a) memberi $(\mu_1-\mu_2)^2=0$. $\square$

*Akibat.* Ketiadaan birefringen pada orde berapa pun kini teorema, bukan pengamatan numerik. Argumen dualitas di naskah L1 tetap berlaku sebagai penjelasan fisisnya; Lema 14 adalah buktinya.

**Struktur rumus (b).** Dalam koordinat Kartesius, tujuh kelas $\Delta$ (hingga tanda) adalah empat vektor $(\pm1,\pm1,\pm1)$, tetangga pertama BCC, masing-masing berkelipatan 6, dan tiga vektor $2\hat e_i$, tetangga kedua BCC, berkelipatan 2. Jadi

$$\omega^2(\mathbf q)=6\sum_{\mathbf b\in\{(\pm1,\pm1,\pm1)\}/\pm}(1-\cos\mathbf q\cdot\mathbf b)+2\sum_{i=1}^3(1-\cos2q_i),$$

dan $c^2=16$ dalam satuan $q$ mutlak (12 dari tetangga pertama, 4 dari tetangga kedua). **Lema 14(c′):** $\alpha_{\rm foton}(\hat n)=-\tfrac{1}{24}\sum(\hat n\cdot\Delta)^4\big/\sum(\hat n\cdot\Delta)^2$, dalam satuan $q\ell$ sama dengan $-\tfrac{13}{80}+\tfrac{1}{24}K_4$. Sisa simbolik nol. Fit numerik L1b ($-0{,}16250$; $0{,}041667$) terkonfirmasi eksak.

**Lema 15 (teorema; perturbasi tak-terdegenerasi, diverifikasi simbolik).** Untuk kerucut skalar $\theta_s=\arccos(\lambda_{\max}(A(\mathbf q))/3)$: $c_s^2=1/6$ dan $\alpha_{\rm skalar}=-\tfrac{17}{720}+\tfrac{1}{24}K_4$ dalam satuan $q\ell$. Bukti: deret $\lambda=3+\sum c_ks^k$ diselesaikan orde demi orde dari polinom karakteristik ($\lambda=3$ tak-terdegenerasi di Γ), lalu $\arccos(1-x)^2=2x+x^2/3+4x^3/45+\dots$. Sisa simbolik nol. Laju $1/\sqrt6$ (Uji J1) terkonfirmasi.

## 2. Uji pemisah U4: kisi intan

**Pertanyaan.** Apakah kesamaan $a_4$ foton dan skalar (temuan pasca-hoc L1b) khas kristal $K_4$, atau sifat umum kisi? Deduksi tangan sebelum pembekuan sudah menunjukkan kesamaan itu juga ada di kisi kubik ($a_4=-1/24$ untuk keduanya). Karena itu kubik tidak dipakai sebagai uji, dan kontrolnya kisi intan.

**Objek.** Intan: FCC, dua simpul per sel, derajat 4, $\ell=\sqrt3/4$. Muka = cincin kursi-6.

**Gerbang (lolos).** $\max|d_1d_0|=1{,}2\times10^{-15}$; rank $d_1=2$ di 50 $\mathbf q$ acak; cacah per sel $V:E:F:C=2:4:4:2$, Euler 0 (cacah $C$ dari dimensi kernel $d_1^T$); laju kerucut skalar isotrop (sebaran $1{,}5\times10^{-11}$). Foton intan juga tanpa birefringen (selisih cabang $5\times10^{-16}$), yang diharapkan karena intan bersimetri inversi.

**Hasil.**

| kisi | sektor | $a_0$ | $a_4$ |
|---|---|---|---|
| kristal $K_4$ | foton | $-13/80$ | $1/24$ |
| kristal $K_4$ | skalar | $-17/720$ | $1/24$ |
| intan | foton | $-0{,}066667$ | $0{,}0277778$ |
| intan | skalar | $-0{,}011111$ | $0{,}0277778$ |
| kubik (deduksi, tidak buta) | foton dan skalar | — | $-1/24$ |

Selisih relatif $a_4$ di intan $8{,}2\times10^{-8}$, di bawah ambang $10^{-6}$. **Vonis: LOLOS, H-generik tegak.**

**Akibat menurut aturan beku.** Konjektur C-a4 dicatat sebagai **sifat generik** kisi tetangga-terdekat, bukan sidik jari kristal $K_4$. Isinya tetap berguna (selisih dispersi antarsektor isotrop pada orde $q^2$, yang menjauhkan batas pelanggaran Lorentz antarspesies), tetapi tidak lagi menjadi klaim kebaruan program. Nilai $a_4$ sendiri berbeda antarkisi ($-1/24$, $1/24$, $1/36$), jadi ia sifat kisi, bukan konstanta universal.

## 3. Pembahasan

1. **Kemajuan bukti.** Sektor foton kristal $K_4$ kini punya dua teorema dan satu rumus tertutup: tidak birefringen di mana pun (Lema 14), dispersinya fonon BCC bertetangga dua, dan koefisien anisotropinya rasional eksak. Ini status bukti terkuat yang pernah dimiliki satu sektor partikel di program.
2. **Kebaruan yang jujur.** Rumus tertutup memperlihatkan bahwa foton-siklus, sebagai gelombang bebas, adalah fonon BCC yang dikenal. Yang khas Teori Idris bukan dispersinya, melainkan **asalnya** (2-sel dari PSI V) dan **ketiadaan birefringen pada kristal kiral** (dualitas dengan cermin). Ini sejalan dengan diagnosis T3 Telaah Menyeluruh: kebaruan ada pada seleksi dan pembacaan, bukan pada struktur.
3. **Satu kebetulan dibuang.** Aturan 7 bekerja: hasil pasca-hoc yang menarik diuji dengan kontrol sebelum dipakai, dan ternyata generik.

## 4. Langkah berikutnya: dinamika sektor siklus (keputusan postulat)

Laju foton baru bermakna bila ada aturan proses uniter untuk sektor siklus. Kini ada tiga pilihan. Saya tidak memilihnya karena ini setara dengan menambah atau mengubah postulat (PSI VI′).

| opsi | isi | uji yang langsung tersedia | harga |
|---|---|---|---|
| D1 | jalan Szegedy pada graf insidensi sisi–muka bertanda ($d_1$ dinormalkan derajat 10 dan 10) | laju foton $=c/10$ terhadap kerucut skalar $1/\sqrt6$ | proses kedua yang terpisah dari jalan Grover di simpul; foton duduk di energi-kuasi $\pi/2$, bukan 0 |
| D2 | satu proses untuk seluruh kompleks (operator Hodge–Dirac $d+d^\dagger$, waktu diskret) | laju semua sektor dari satu operator | menuntut bobot (metrik Hodge) antara dimensi sel, yang belum ditetapkan prinsip |
| D3 | belum memilih; foton-siklus tetap objek statik | — | "satu kerucut cahaya" tidak dapat diuji |

**Catatan tidak buta untuk D1.** Dari Lema 14 dan relasi Szegedy, laju foton D1 langsung terbaca: $c/10=4/10=0{,}400$ (satuan $q$ mutlak), terhadap $1/\sqrt6=0{,}408$ untuk kerucut skalar. Selisihnya 2%, padahal data membatasi selisih laju antarspesies jauh di bawah itu. Bila D1 dipilih sebagai postulat, ia hampir pasti gugur; hitungan numeriknya belum dijalankan dan belum dipra-registrasi. Itu sendiri informatif: dinamika terpisah untuk tiap sektor cenderung memberi laju terpisah. Ini argumen untuk D2, dengan beban mencari prinsip yang menetapkan bobot Hodge.

## 5. Usulan entri (belum dijahit; keputusan Pak Syams)

| kode usulan | isi | status |
|---|---|---|
| A-baru (menggantikan usulan L1) | Lema 13/14: foton-siklus tanpa birefringen di semua $\mathbf q$ | **teorema** |
| A-baru | Rumus tertutup $\omega^2$ (fonon BCC dua tetangga); koefisien $-13/80+K_4/24$ | teorema |
| A-baru | Kerucut skalar: $c_s^2=1/6$, $\alpha=-17/720+K_4/24$ | teorema |
| C-a4 | ~~$a_4$ universal antarsektor sebagai ciri kristal $K_4$~~ | *tersalip 17 Des 2026: generik (U4 intan, prereg `7596799b`)*; isi tetap sebagai sifat umum |
| keputusan | dinamika sektor siklus: D1, D2, atau D3 | menunggu Pak Syams |

## 6. Batas

- Lema 14 dan 15 adalah identitas aljabar yang diverifikasi dengan ekspansi simbolik penuh oleh SymPy, bukan bukti tulisan tangan baris demi baris. Kebenarannya bergantung pada benarnya pembangunan $d_1$ (gerbang L1: $d_1d_0=0$ eksak).
- Asal mula identitas (a) belum dijelaskan secara konseptual; argumen dualitas di L1 adalah kandidat penjelasannya.
- Kesimpulan "generik" bersandar pada tiga kisi (kubik, intan, kristal $K_4$), dengan kubik diturunkan sebelum pembekuan. Belum ada teorema umum.
- Opsi D1–D3 dan angka $0{,}400$ lawan $0{,}408$ adalah analisis desain, bukan uji.

## 7. Rekaman

- Pra-registrasi: `run_61f5jv6bdk6zhbb23d1nv364x3`.
- U4 intan: `run_rhkjzbrbyxjtpek2nb6fw46kh3` (`U4_intan.json`).
- Lema 14–15 simbolik: `run_t4wyeh25m6dwgad3xqpwhap057`.
- Kompleks kristal $K_4$: `run_9bj5vaex8s2jw9tq3z01p52rke`.
- Naskah induk: `claude/PSI-SIG_UjiL1_FotonSiklus_2026-12-17.md`, `claude/PSI-SIG_UjiL1b_AnisotropiFoton_2026-12-17.md`; diagnosis kebaruan: `claude/Telaah_Menyeluruh_Teori_Idris_2026-12-17.md` T3.
- M. Szegedy, FOCS 2004 (relasi spektral jalan bipartit; untuk opsi D1).
