# B2 — Teorema $r^4$ dan anisotropi $z{=}2$ pada $H_3(\mathbb{Z})$: "$3{+}1$ berdimensi-homogen 4" tegak pada objek-model

*Protokol `analitik-matematis`; RUTE-B dosir Kelahiran-4D (art `339a426d` v3, K7). Pra-registrasi
dibekukan sebelum uji (`handoff/prereg_B2_heisenberg.json`, sha256 `f709bde8`, 2026-07-31T01:50:42Z).
Objek deterministik — kriteria uji berupa interval-keras pada jendela-fit beku, tanpa $\sigma$-seed
(perbaikan atas cacat-rancangan prereg RUTE-D).*

## 1. Objek dan status

$H_3(\mathbb{Z})$: himpunan $(a,b,c)\in\mathbb{Z}^3$ dengan hukum
$$(a,b,c)(a',b',c') = (a+a',\ b+b',\ c+c'+ab').$$
Generator $S=\{x^{\pm1},y^{\pm1}\}$, $x=(1,0,0)$, $y=(0,1,0)$; komutator
$z=[x,y]=x^{-1}y^{-1}xy=(0,0,1)$ (verifikasi koordinat empat-langkah di `handoff/B2_bukti.md`).
**Ini objek-MODEL** — grup nonkomutatif-minimal yang RUTE-B targetkan sebagai limit aturan-tumbuh.
Jembatan ke keluarga-kun (lema-B1) TERBUKA; B2 tidak mengklaimnya.

## 2. Teorema

**Teorema B2a (batas-atas).** $|B(r)| \le (2r+1)^2(2r^2+1) = O(r^4)$.
*Bukti.* Abelianisasi $\varphi(a,b,c)=(a,b)$ kontraksi-kata memberi $|a|,|b|\le r$ pada setiap
prefiks. Kanan-kali $x^{\pm1}$ tak mengubah $c$; kanan-kali $y^{\pm1}$ mengubah $c$ sebanyak
$\pm a_{\rm kini}$ dengan $|a_{\rm kini}|\le r$ — maka $|c|\le r^2$ setelah $r$ langkah.
Koordinat global unik. $\blacksquare$

**Teorema B2b (batas-bawah).** $|B(r)| \ge C r^4$ untuk suatu $C>0$ dan $r$ cukup besar.
*Bukti.* Kata-pusat murah: $[x^k,y^k]=z^{k^2}$ dengan panjang $\le4k$, sehingga
$|z^c| \le 12\sqrt{c}+O(1)$. Elemen normal-form $x^a y^b z^c$ dengan $|a|,|b|\le r/4$ dan
$|c|\le(r/24)^2$ berpanjang $\le r+O(1)$. Peta $(a,b,c)\mapsto x^ay^bz^c=(a,b,ab+c)$ injektif
per-$(a,b)$ tetap — triple berbeda memberi elemen berbeda — maka cacahnya $\ge Cr^4$. $\blacksquare$
*(Konstanta $C$ longgar dan tak-final; yang diuji-mesin adalah ORDE. Catatan-jujur: normal-form
adalah $(a,b,ab{+}c)$, bukan $(a,b,c)$ — hampir-bug yang tertangkap saat menulis bukti, dicatat.)*

**Teorema B2c (anisotropi $3{+}1$).**
$$(r/4)^2 \le c_{\max}(r) \le r^2, \qquad a_{\max}(r)=r.$$
Arah-komutator menskala KUADRATIK terhadap arah-generator: eksponen-dinamis $z=2$ pada tingkat
graf-kata. Inilah pernyataan-teorema struktur $3{+}1$ (kendala-K7) di objek ini: tiga arah
homogen-linear ($x$, $y$, dan komposisinya) plus SATU arah — yang lahir dari ketidakkomutan —
dengan skala berbeda. *Bukti:* atas dari B2a; bawah dari $z^{k^2}$ berpanjang $\le4k$. $\blacksquare$

**Korolari B2d.** $|B(r)|\sim r^4$ dua-sisi $\Rightarrow$ $d_H = 4$ menurut definisi operasional
T6b (lereng log-log $\to4$; diameter tumbuh-pangkat via inversi). Dan $d_s=4$ dari heat-kernel
$p_t\sim t^{-Q/2}$, $Q=4$ — **TEOREMA-IMPOR** (Varopoulos), dinyatakan TANPA verifikasi-mesin.

## 3. Uji-jatuh mesin (4/4 lolos; kriteria interval-keras beku)

BFS **eksak** graf-Cayley sampai $r=36$ ($|B|=716.455$ simpul), kontrol $\mathbb{Z}^3$ dengan
estimator identik:

| uji | besaran | terukur | ambang-beku | vonis |
|---|---|---|---|---|
| U1 | lereng $\log|B|$–$\log r$, $r{=}[18,36]$ | $4{,}004$ | $[3{,}80;4{,}20]$ | ✓ |
| U2 | eksponen $c_{\max}\sim r^\eta$, $r{=}[12,36]$ | $2{,}002$ | $[1{,}90;2{,}10]$ | ✓ |
| U3 | eksponen $|z^c|\sim c^\mu$, $c\ge9$ | $0{,}485$ | $[0{,}45;0{,}55]$ | ✓ |
| U4 | kontrol $\mathbb{Z}^3$ | $2{,}938$ | $[2{,}85;3{,}10]$ | ✓ |

Lereng-lokal U1 naik-monoton menuju $4{,}006$ (mendekat dari BAWAH — pola efek-ukuran-hingga yang
benar); $a_{\max}(r)=r$ eksak di seluruh $r$.

![B2: bola-kata r^4, anisotropi z=2, pusat murah]({{artifact:8ca07afa-42f1-4970-8735-4db1cac343b9}})

## 4. Apa artinya — dan apa yang BELUM

**Tegak:** pada objek-model, "4" bukan angka yang dipilih melainkan teorema dari SATU postulat
struktural (dua operasi tak-komut, satu relasi). Struktur $3{+}1$ dengan $z{=}2$ — persis bentuk
yang K7 tuntut — ikut sebagai teorema, bukan pengamatan. Sertifikasi-T6b terpenuhi by-theorem.

**Belum (dan dinyatakan):**
1. **B1 (jembatan) TERBUKA** — belum ada derivasi bahwa aturan-tumbuh-PSI kuasi-isometrik ke
   $H_3(\mathbb{Z})$. Tanpa B1, B2 adalah teorema tentang target, bukan tentang teori.
2. **"Mengapa step-2, bukan step-3?"** ($Q{=}7$ untuk step-3 rank-(2,1,... )) — prinsip
   minimalitas belum terderivasi; titik-gagal-i RUTE-B tetap hidup.
3. $d_s{=}4$ impor-dinyatakan, tak diverifikasi-mesin.
4. Tanda-metrik Lorentzian (K7-ii) tak disentuh — $z{=}2$ adalah anisotropi-skala, belum kerucut-
   cahaya.

**Uji-berikutnya yang lahir dari B2:** anisotropi $z{=}2$ kini punya bentuk terukur untuk graf-
kausal Minkowski yang RUTE-D validasi — bila arah-waktu di sana juga menskala kuadratik relatif
arah-ruang pada besaran-kata yang sepadan, jembatan B1 mendapat pijakan empiris pertamanya.

## 5. Batas-keberlakuan

Vonis mengikat $H_3(\mathbb{Z})$ dengan generator standar, $r\le36$. Konstanta B2b tak-final
(orde yang diuji). Tidak ada klaim tentang keluarga-kun, tentang mekanisme-kelahiran, atau
tentang tanda-metrik.
