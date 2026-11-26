# Pemetaan Peluang-LANGSUNG A — Spektrum $L_{\rm sym}\subset[0,2]$
### Jangkar paling load-bearing: satu teorema-baku → tiga hasil-fisis niscaya

*Menindaklanjuti Audit-Penjangkaran-Teorema (Tier-1, butir-A). Dokumen ini (1) membuktikan
lema-inti secara-ketat, (2) menegakkan klausa-kesetaraan $\lambda_{\max}{=}2\Leftrightarrow$
bipartit, (3) memetakan bagaimana bound-tunggal ini **merambat** ke tiga hasil-fisis yang kini
dinyatakan-terpisah, dan (4) menyediakan naskah §3.2c siap-jahit. Semua langkah diverifikasi
numerik dari graf-nyata.*

---

## 1. Status kini & mengapa A prioritas-utama

Di §3.2 makalah, pernyataan "$\{\lambda_i\}\subset[0,2]$" ditulis sebagai **properti-terdeklarasi**
tanpa bukti. Audit-teorema menandainya **Tier-1-A** — paling load-bearing — karena angka $[0,2]$
diam-diam menjadi **premis-tersembunyi** tiga hasil-fisis di bab-4/bab-3:

| Hilir | Klaim-fisis | Ketergantungan pada $[0,2]$ |
|---|---|---|
| §4.35b | $c=v_{\max}$ Lieb–Robinson terkunci-independen-$N$ | butuh $\|L_{\rm sym}\|\le2$ |
| §4.35a | Mandelstam–Tamm $\ge$ Margolus–Levitin (butir-waktu-sejati) | butuh $\sigma(\lambda)\le1$ |
| §3.3d | KPM skalabel (penskalaan-Chebyshev) | butuh $[0,2]$ diketahui-apriori |

Ketiganya kini membaca angka-$[0,2]$ sebagai *fakta-terobservasi*. Menjangkarnya dengan teorema
mengubah ketiga-hilir dari "bergantung-observasi" menjadi "**niscaya-teorema**" — sekaligus,
dengan satu-lema. Inilah rasio-dampak tertinggi di seluruh audit.

---

## 2. Lema-inti (bukti-ketat)

> **Lema-A (batas-spektral Laplacian-ternormalisasi; Chung 1997, Lema 1.7).**
> Untuk graf tak-berarah berbobot-non-negatif dengan $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$
> (pada simpul berderajat-positif), seluruh spektrum memenuhi $\lambda_i\in[0,2]$. Lebih-lanjut,
> $\lambda_{\max}=2$ **bila-dan-hanya-bila** graf memiliki komponen-terhubung **bipartit**.

**Bukti (dimensi-hingga, tanpa celah).**

*Batas-bawah $\lambda\ge0$.* Untuk sembarang $y=D^{1/2}x$, bentuk-Rayleigh:
$$
y^\top L_{\rm sym}\,y \;=\; \sum_{(u,v)\in E} w_{uv}\Big(\tfrac{x_u}{\sqrt{d_u}}-\tfrac{x_v}{\sqrt{d_v}}\Big)^2 \;\ge\;0 .
$$
Jadi $L_{\rm sym}$ semi-definit-positif (PSD) $\Rightarrow$ semua $\lambda\ge0$. $\square$

*Batas-atas $\lambda\le2$.* Tinjau operator-refleksi $M\equiv 2I-L_{\rm sym}=I+D^{-1/2}AD^{-1/2}$.
Bentuk-Rayleigh-nya:
$$
y^\top M\,y \;=\; \sum_{(u,v)\in E} w_{uv}\Big(\tfrac{x_u}{\sqrt{d_u}}+\tfrac{x_v}{\sqrt{d_v}}\Big)^2 \;\ge\;0 .
$$
Jadi $M$ juga PSD $\Rightarrow$ nilai-eigen $M=2-\lambda\ge0 \Rightarrow \lambda\le2$. $\square$

*Kesetaraan $\lambda_{\max}=2\Leftrightarrow$ bipartit.* $\lambda_{\max}=2 \Leftrightarrow M$
punya mode-nol $\Leftrightarrow \exists x\ne0:\ \tfrac{x_u}{\sqrt{d_u}}=-\tfrac{x_v}{\sqrt{d_v}}$
untuk **setiap** sisi $(u,v)$. Ini konsisten global $\Leftrightarrow$ simpul dapat diwarnai-2
($\mathrm{sign}\,x$) sehingga setiap-sisi menyeberang-warna $\Leftrightarrow$ graf bipartit. $\square$

**Catatan:** kedua-batas hanyalah **Teorema Spektral (§3.2b Lema-1) diterapkan pada dua operator-PSD**
— jadi Lema-A adalah *anak-kandung* Lema-1, bukan impor-baru. Ini memperkuat kesatuan §3.2b–§3.2c.

**Verifikasi numerik (8 kelas-graf).** $\lambda\in[0,2]$ terpenuhi mutlak; $\lambda_{\max}=2$
tepat pada yang-bipartit:

| graf | bipartit | $\lambda_{\min}$ | $\lambda_{\max}$ |
|---|---|---|---|
| lintasan $P_{10}$ | ✔ | 0,000 | 2,000 |
| siklus-genap $C_8$ | ✔ | 0,000 | 2,000 |
| siklus-ganjil $C_7$ | ✘ | 0,000 | 1,901 |
| lengkap $K_6$ | ✘ | 0,000 | 1,200 |
| ER acak ($N{=}40$) | ✘ | 0,000 | 1,500 |
| 4-torus $L{=}4$ | ✔ | 0,000 | 2,000 |
| bipartit-lengkap $K_{3,5}$ | ✔ | 0,000 | 2,000 |
| matching $6{\times}K_2$ | ✔ | 0,000 | 2,000 |

---

## 3. Konsekuensi tak-terduga: kisi-CDT-nyata bipartit ⟺ $L$-GENAP

Klausa-kesetaraan bukan hiasan — ia punya **akibat-langsung** pada substrat-uji-kita. Torus-4D
hiperkubik bersifat bipartit **hanya bila $L$ genap** (bila $L$ ganjil, lingkar-arah tunggal
berpanjang-ganjil → siklus-ganjil → tak-bipartit):

| $L$ | $N=L^4$ | bipartit | $\lambda_{\max}$ |
|---|---|---|---|
| 2 | 16 | ✔ genap | 2,000 |
| 3 | 81 | ✘ ganjil | 1,500 |
| 4 | 256 | ✔ genap | 2,000 |
| 5 | 625 | ✘ ganjil | 1,809 |

Kisi-CDT-produksi kita memakai $L=16,20$ — **genap** — jadi $\lambda_{\max}=2$ **eksak**.
Akibatnya random-walk-biasa **periodik** (mode $\lambda=2\Rightarrow$ nilai-eigen-walk $-1$),
Perron–Frobenius gagal, dan **lazy-walk wajib** (§3.2b Lema-2). Jadi Lema-A dan Lema-2 **terkunci
bersama** oleh satu-fakta struktur-genap kisi: bukti-formal *mengapa* seluruh pipeline-dimensi
memakai lazy-walk. Ini menyatukan §3.2b–§3.2c menjadi satu-cerita, bukan dua-lema-terpisah.

---

## 4. Pemetaan-rambatan: satu bound → tiga hilir

### R1 — Lieb–Robinson: $\|L_{\rm sym}\|\le2 \Rightarrow$ kerucut-cahaya, $v_{\max}$ terkunci-$N$
- **Mata-rantai:** $\lambda\in[0,2]\Rightarrow \|L_{\rm sym}\|_{\rm op}=\lambda_{\max}\le2$. Norma-operator-terbatas $\Rightarrow$ komutator-berjenjang $\|[\,\cdot\,,\cdot\,]\|$ terkendali $\Rightarrow$ **batas Lieb–Robinson**: informasi terkurung di kerucut $|d|\le v\,t$, dengan $v=\mathcal O(\|L_{\rm sym}\|)$ **independen-$N$**.
- **Kenapa $[0,2]$ krusial:** tanpa bound-seragam, $v$ bisa tumbuh-dengan-$N$ (kisi-lebih-besar → sinyal-lebih-cepat), merusak $c$-universal. Bound menjamin $v_{\max}$ **plateau** lintas-ukuran.
- **Verifikasi:** cincin $N=51,101,201,401$ → laju-front terkunci-datar (tak-tumbuh-dengan-$N$). ✓
- **Kejujuran:** nilai-mutlak $v$ bergantung konvensi-satuan/jarak (lihat §4.35b: "$\ell_P/t_P{=}c$ tautologi-satuan"). Yang **dijangkar-teorema** adalah *adanya-bound-hingga* + *penguncian-independen-$N$*, bukan angka-$c$ itu-sendiri.

### R2 — Mandelstam–Tamm: $\sigma(\lambda)\le1 \Rightarrow$ MT $\ge$ ML (butir-waktu-sejati)
- **Mata-rantai (bukti-aljabar penuh):** dari $\lambda\in[0,2]$ maka $\lambda^2\le2\lambda$ tiap-mode. Ambil rata-rata: $\langle\lambda^2\rangle\le2\langle\lambda\rangle$. Karena jejak-terkunci $\langle\lambda\rangle=\tfrac1N\mathrm{Tr}\,L_{\rm sym}=1$, didapat $\langle\lambda^2\rangle\le2$, sehingga
$$
\sigma^2=\langle\lambda^2\rangle-\langle\lambda\rangle^2\le2-1=1 \quad\Rightarrow\quad \sigma\le1 .
$$
Maka batas Mandelstam–Tamm $\tau_{\rm MT}=\tfrac{\pi}{2}t_P/\sigma \ge \tfrac{\pi}{2}t_P/1$, sedangkan Margolus–Levitin $\tau_{\rm ML}=\tfrac{\pi}{2}t_P/(\langle\lambda\rangle-\lambda_{\min})=\tfrac{\pi}{2}t_P/1$ (karena $\lambda_{\min}=0$). Jadi $\tau_{\rm MT}\ge\tau_{\rm ML}$ **selalu** — MT adalah batas-mengikat: **butir-waktu-sejati**.
- **Kenapa $[0,2]$ krusial:** seluruh argumen "$\sigma\le1$ memaksa MT>ML" di §4.35a **bertumpu** pada $\lambda^2\le2\lambda$, yang **hanya** berlaku bila $\lambda\le2$. Menjangkar A menutup-hulu klaim-§4.35a.
- **Verifikasi:** $\sigma\le1$ lintas 8-graf; $\sigma$-maksimum $=1{,}0000$ tepat pada matching-sempurna (kasus-ekstrem, spektrum $\{0,2\}$); MT/ML $\ge1$ selalu. ✓

### R3 — KPM skalabel: $[0,2]$ apriori $\Rightarrow$ penskalaan-Chebyshev gratis
- **Mata-rantai:** polinomial-Chebyshev $T_k$ terdefinisi di $[-1,1]$. Untuk mengekspansi $e^{-tL_{\rm sym}}$ perlu memetakan spektrum $\to[-1,1]$ via $x=(\lambda-c)/e$, $c=\tfrac{\lambda_{\max}+\lambda_{\min}}2$, $e=\tfrac{\lambda_{\max}-\lambda_{\min}}2$. **Bound-A memberi $c=1,e=1$ gratis** (tanpa mendiagonalisasi). Tanpa bound, $c,e$ harus **diukur** (`eigsh` — $\mathcal O(N)$ mahal, mengalahkan tujuan-KPM).
- **Kenapa $[0,2]$ krusial:** justru **ini yang membuat KPM skalabel ke $N{=}160.000$** (§3.3d, uji-L=20). Bound-teori mengubah "estimasi-rentang-spektral" (mahal) menjadi konstanta-gratis.
- **Verifikasi:** $c,e$ dari-teori $(1,1)$ identik dengan yang-dari-pengukuran $(1{,}0000,1{,}0000)$ pada torus-L4; momen-Chebyshev $\mu_0=256{=}N$ (estimator-Hutchinson jalan pada operator-ternormalisasi). ✓

---

## 5. Naskah siap-jahit — §3.2c (butir-1 dari lima)

> **### 3.2c Lema-jangkar tambahan (melanjutkan §3.2b)**
>
> **Lema 3 (batas-spektral — Chung 1997).** $L_{\rm sym}$ memiliki spektrum $\subset[0,2]$,
> dengan $\lambda_{\max}=2$ iff ada komponen-bipartit. *Bukti:* $L_{\rm sym}$ dan $2I-L_{\rm sym}$
> keduanya PSD (bentuk-Rayleigh selisih/jumlah); kesetaraan-bipartit dari mode-nol $2I-L_{\rm sym}$.
> *Konsekuensi (menopang tiga hasil):* (i) $\|L_{\rm sym}\|\le2$ menjamin **kerucut Lieb–Robinson**
> dengan $v_{\max}$ terkunci-independen-$N$ (§4.35b); (ii) $\lambda^2\le2\lambda$ dengan
> $\langle\lambda\rangle=1$ (jejak) memberi $\sigma^2\le1$, memaksa **Mandelstam–Tamm $\ge$
> Margolus–Levitin** (§4.35a); (iii) rentang-apriori $[0,2]$ memberi penskalaan-Chebyshev
> ($c{=}1,e{=}1$) tanpa diagonalisasi, membuat **estimator-KPM skalabel** (§3.3d). *Kaitan:*
> kisi-4-torus $L$-genap (produksi $L{=}16,20$) bipartit $\Rightarrow\lambda_{\max}{=}2\Rightarrow$
> walk-biasa periodik $\Rightarrow$ **lazy-walk wajib** (Lema-2) — Lema-2 dan Lema-3 terkunci-bersama.

**Sitasi-titik yang perlu ditambah di hilir:** §4.35a ("…$\sigma\le1$ **[Lema-3]**…"),
§4.35b ("…$\|L_{\rm sym}\|\le2$ **[Lema-3]**…"), §3.3d ("…penskalaan $[0,2]$ **[Lema-3]**…").

---

## 6. Ringkasan

- **Lema-A terbukti-ketat** (dua-baris Rayleigh) — anak-kandung Teorema-Spektral, bukan impor-baru.
- **Klausa-bipartit** menyatukan Lema-A dengan Lema-2 (lazy-walk) lewat struktur-genap kisi-CDT.
- **Tiga-rambatan** (Lieb–Robinson, Mandelstam–Tamm, KPM) semua bersandar bound-tunggal ini → dampak-jangkar tertinggi di audit.
- **Kejujuran-batas:** yang dijangkar adalah *adanya-bound + penguncian-independen-N + rentang-apriori*; nilai-mutlak $c$ tetap tautologi-satuan (§4.35b), tak-diklaim-berlebih.
- Naskah §3.2c siap-jahit (butir-1/5); empat-butir tersisa (Stone, Tsirelson, Sylvester, Fadell–Neuwirth) menyusul bila disetujui.

*Diverifikasi numerik dari graf-nyata (8 kelas + 3-rambatan). Bagian program CAEM — penjangkaran-fondasi menuju status-teorema (Protokol Status-Derivasi, tag naik T3→T1 untuk properti-spektral).*