# Uji D2-diskret: jalan Szegedy berbobot Hodge pada kompleks sel kristal $K_4$

*17 Desember 2026. Pra-registrasi `prereg_D2diskret_SzegedyHodge_2026-12-17.json`, sha256 `65e62002b2f222445f5a2bf172ea66ab2f4d95ab603ed8bb9ecf40ff930cef7b`, dibekukan 03:09:40 UTC sebelum uniter dibangun. Induk: `PSI-SIG_UjiD2_SatuKerucut_2026-12-17.md` (prereg `663f9418`). Dasar keputusan: PSI VI′-M (Prinsip Satu Metrik), `PSI_v1.1_Usulan_Revisi_Postulat.md` §3b.*

> **KOREKSI 17 Des 2026, 12:45 WITA (galat analisis, bukan pergeseran ambang).** Vonis "gagal sebagian" pada R6 di naskah ini **salah**. Rumus pra-registrasi memakai konvensi L1b/L1c, $K_4=\sum n_i^4-\tfrac35$; kode fit R6 memakai $\sum n_i^4$ tanpa $-\tfrac35$. Dalam konvensi pra-registrasi, $a_0=-0{,}0291174$ (skalar, ubin) dan $-0{,}1541174$ (foton), cocok dengan ramalan $-\tfrac3{80}+\tfrac{\kappa^2}3$ dan $-\tfrac{13}{80}+\tfrac{\kappa^2}3$ sampai $3\times10^{-10}$. **R6 lolos; uji lolos penuh.** Nilai "$-1/16$, $-3/16$" di bawah adalah $-3/80$, $-13/80$ dalam konvensi lain. Reanalisis tidak buta (identitas aljabar $a_0^{\rm harm}=a_0+0{,}6a_4$ atas fit yang sama). Rincian: `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md` §4. Teks lama dipertahankan dengan penanda.

## Abstrak

Proses waktu kontinu D2 (operator Hodge–Dirac berbobot realisasi standar) diberi versi waktu diskret: satu langkah uniter lokal tanpa parameter bebas pada ruang bendera kompleks sel (84 bendera per sel). Konstruksinya adalah jalan Szegedy dua-rantai yang diskriminannya sebanding dengan operator Hodge–Dirac. Konstanta sebanding $\kappa$ ternyata tunggal dan ditetapkan oleh kestokastikan (Lema 19), sehingga tidak ada parameter yang disetel. Hasil utama: sifat **satu kerucut** bertahan di waktu diskret. Sektor skalar, foton, dan ubin berlaju sama $2\kappa = 0{,}3171614$ per langkah, dengan selisih relatif $9{,}7\times10^{-8}$. Uniteritas, spektrum Szegedy, simetri balik-waktu, trio Chern, dan suku anisotropi $a_4=1/24$ lolos. ~~Satu butir ramalan gagal: nilai mutlak $a_0$ di pra-registrasi salah, karena terbawa dari operator Grover lama.~~ *[tersalip 17 Des 2026: ramalan $a_0$ benar; lihat Koreksi di atas]* Pergeseran $a_0$ akibat diskretisasi tepat seperti ramalan. Pemisahan sektor juga menemukan trio Chern kedua di sektor ubin bertanda berlawanan, sehingga kiralitas bersih klaster nol.

## 1. Konstruksi

Sel genap = simpul (4) + muka dekagon (6). Sel ganjil = sisi (6) + ubin (4). Bendera = pasangan bersisian (genap $x$, ganjil $y$): 12 simpul–sisi, 60 muka–sisi, 12 muka–ubin, total 84 per sel.

Uniter: $U(q)=(2\Pi_\text{ganjil}-I)(2\Pi_\text{genap}-I)$, dengan bintang $|x\rangle=\sum_y\sqrt{P_{xy}}\,s_{xy}|x,y\rangle$ dan $|y\rangle=\sum_x\sqrt{Q_{yx}}|x,y\rangle$. Diskriminan yang dituntut: $\sqrt{P_{xy}Q_{yx}}\,s_{xy}=\kappa\,\mathcal D_{xy}$, dengan $\mathcal D=W^{1/2}dW^{-1/2}$. Besar entrinya: simpul–sisi 2, sisi–muka 1/4, muka–ubin 2 (bobot $w=(1,4,1/4,1)$, PSI VI′-M).

**Lema 19 (ketunggalan $\kappa$).** Rantai stokastik $P,Q\ge0$ dengan $P_{xy}Q_{yx}=\kappa^2\mathcal D_{xy}^2$ ada, unik hingga satu gauge, dan memaksa
$$\kappa^2=\frac{217-5\sqrt{409}}{4608}\approx0{,}0251479,\qquad \kappa\approx0{,}158581 .$$
*Bukti (ringkas).* Ambil $P_{xy}=a_xb_yD_{xy}^2$ dan $Q_{yx}=1/(a_xb_y)$, dengan gauge $b_\text{sisi}=1$. Kestokastikan baris simpul memberi $a_v=1/(12\kappa^2)$. Baris sisi memberi $a_f=10/(1-24\kappa^2)$. Baris muka bersama baris ubin memberi $b_t=3/a_f$ dan $(1-24\kappa^2)^2=\tfrac{25}{4}\kappa^2$. Dari dua akar kuadrat, hanya satu yang memenuhi $1-24\kappa^2>0$ (positivitas). ∎
*Status:* teorema (aljabar). Diturunkan sebelum pembekuan dan diberi label tidak buta. Kestokastikan dicek numerik: $2{,}2\times10^{-16}$.

**Akibat (teorema Szegedy).** Fase eigen tak-datar $U(q)$ adalah $\pm2\arccos(\kappa\sigma)$, dengan $\sigma$ nilai singular $\mathcal D(q)$. Di IR, $\pi-|\text{fase}| = 2\arcsin(\kappa\sigma)\approx2\kappa\sigma$. Karena itu laju diskret $=2\kappa\,c_\text{kontinu}=2\kappa$ untuk setiap sektor, dan koefisien kuadrat bergeser isotrop sebesar $\kappa^2c^2/6$ (= $\kappa^2/3$ dalam satuan $q\ell$).

## 2. Hasil terhadap pra-registrasi

| butir | ramalan | hasil | vonis |
|---|---|---|---|
| R1 uniter, stokastik, lokal | $<10^{-12}$ | $\|U^\dagger U-I\|=1{,}8\times10^{-15}$; stokastik $2{,}2\times10^{-16}$; bintang hanya bendera bersisian | LOLOS |
| R2 spektrum Szegedy | $<10^{-10}$ | $1{,}2\times10^{-14}$ (50 $q$ acak) | LOLOS |
| **R3 satu kerucut diskret** | laju semua sektor $=2\kappa$, sel. rel. $<10^{-6}$ | 4 moda IR (skalar, foton ×2, ubin) di 50 arah; laju 0,3171614–0,3171614; sel. rel. maks $9{,}7\times10^{-8}$ | **LOLOS** |
| R4 balik-waktu | $<10^{-10}$ | $U(-q)=\overline{U(q)}$ persis; selisih spektrum $6{,}0\times10^{-15}$ (lihat catatan 1) | LOLOS |
| R5 trio Chern | $\lvert C\rvert=(2,0,2)$, 3 pita | klaster di $\Gamma$ berisi **6** pita (lihat §3); trio skalar $(-2,0,2)$, sama dengan kalibrasi $A(q)$ $(-2,0,2)$ | dicatat (tidak buta) |
| R6 anisotropi | $a_4=1/24$; $a_0$ = nilai prereg | $a_4=0{,}0416667$ untuk ketiga sektor; pergeseran $a_0$ = $0{,}0083826$ = $\kappa^2/3$ persis; ~~**$a_0$ mutlak ≠ prereg**~~ *[tersalip: cocok dalam konvensi prereg, selisih $3\times10^{-10}$]* | ~~**GAGAL sebagian**~~ **LOLOS** *(koreksi 17 Des)* |

**Vonis menurut aturan.** Aturan vonis hanya mengenal LOLOS (R1–R4 dan R6 terpenuhi) dan GUGUR (R1 atau R3 gagal). R1 dan R3 lolos, jadi uji **tidak gugur**. ~~Karena butir $a_0$ di R6 gagal, uji juga **tidak lolos penuh**. Statusnya: *lolos inti, gagal sebagian pada ramalan sampingan*.~~ *[tersalip 17 Des 2026: R6 lolos, jadi uji **LOLOS** menurut aturan.]* Ambang tidak digeser.

**Catatan 1 (perbaikan kode pembanding R4, ambang tetap).** Jalan pertama melaporkan selisih 4,52. Sebabnya pembanding di kode: sudut fase dibandingkan setelah mod $2\pi$, sehingga fase $\approx0$ yang sedikit negatif jatuh ke $\approx2\pi$. Pembanding diganti menjadi pencocokan multiset di lingkaran satuan. Ramalan, ambang, dan objek tidak berubah, dan sifatnya dicek langsung: $\|U(-q)-\overline{U(q)}\|=0$.

**Catatan 2 (~~sumber kegagalan R6~~; tersalip, penjelasan di bawah ini keliru: sumbernya konvensi $K_4$, bukan operator lama; tabelnya memakai konvensi $\sum n_i^4$).** Nilai $a_0$ di prereg ($-3/80$ dan $-13/80$, lalu ditambah $\kappa^2/3$) terbawa dari operator lama. $-13/80$ adalah foton siklus pada jalan Grover (L1c Lema 14c), sedangkan $-3/80$ tidak punya dasar dokumen. Di proses D2, foton adalah $d_1^\dagger d_1$ dan skalar adalah $\sqrt{3-\lambda}$; bentuk dispersinya lain. Nilai kontinu terukur (numerik internal, sisa fit $<4\times10^{-10}$, tidak buta):

| sektor | $a_0$ kontinu | $a_0$ diskret | $a_4$ |
|---|---|---|---|
| skalar | $-0{,}0625000\ (=-1/16)$ | $-0{,}0541174$ | $1/24$ |
| foton | $-0{,}1875000\ (=-3/16)$ | $-0{,}1791174$ | $1/24$ |
| ubin | $-0{,}0625000\ (=-1/16)$ | $-0{,}0541174$ | $1/24$ |

Bagian deduktif yang benar-benar berisi, yaitu pergeseran isotrop $\kappa^2/3$ dan $a_4$ tak berubah, lolos dengan selisih $<10^{-7}$. Pecahan $-1/16$ dan $-3/16$ masih numerik. Bukti SymPy-nya menjadi utang kecil.

## 3. Temuan pemisahan sektor (tidak buta)

Di $\Gamma$, nilai singular $\sigma=4$ bermultiplisitas 6: trio skalar (simpul, $\lambda=-1$) dan trio ubin. Pita kedua trio saling bersilang pada bola $|q|=0{,}05$, sehingga Chern per pita di klaster campuran tidak terdefinisi baik (nilai mentahnya $5,-5,-11,11,-2,2$). Sesuai aturan 7, variabel dipisah: eigenvektor $U$ diproyeksikan ke ruang sektor yang dibangun dari vektor singular $\mathcal D$. Pemisahan bersih: bobot proyeksi 1,0000/1,0000/0,9999 lawan ≤0,033.

- Trio skalar: $C=(-2,0,2)$, identik dengan kalibrasi pita $A(q)$ pada kode yang sama. Fermion Weyl ganda dari Uji J1 **bertahan** di proses baru.
- Trio ubin: $C=(2,0,-2)$, **bertanda berlawanan**. Ini cocok dengan Lema 13 (dualitas: $X^*$ adalah cermin $X$, Chern terbalik). Sektor ubin berperilaku sebagai skalar kompleks dual.
- Akibat: kiralitas bersih klaster $\Gamma$ = 0. Ini konsisten dengan Nielsen–Ninomiya: proses D2 memasangkan setiap trio Weyl dengan pasangan cermin dari lapis sel lain. Kiralitas bersih untuk gaya lemah tetap belum ada; masalah itu tidak diselesaikan dan juga tidak diperburuk.

Temuan sampingan: dispersi sektor ubin **sama persis** dengan sektor skalar ($a_0,a_4$ identik, laju identik). Ini menyambung ke catatan D2 bahwa laju ubin = laju skalar bahkan di bawah B1.

## 4. Pemeriksaan ulang hasil berbasis jalan Grover (Keputusan 3)

| hasil lama | di proses D2-diskret | status |
|---|---|---|
| laju $1/\sqrt6\approx0{,}408$ (J1) | laju **$2\kappa\approx0{,}317$**, sama untuk semua sektor | diganti; tersalip untuk proses program |
| trio Chern ±2 (J1, L1 U3) | trio skalar $(-2,0,2)$ bertahan; trio ubin cermin muncul | bertahan + diperluas |
| simetri balik-waktu | $U(-q)=\overline{U(q)}$ | bertahan |
| $z=1$, sebaran balistik | dispersi linear di IR (R3) | bertahan (struktural); belum diukur di ruang nyata |
| anisotropi $a_4=1/24$ (L1b, L1c) | $a_4=1/24$ di ketiga sektor | bertahan; tetap generik (kontrol intan U4) |
| $\alpha$ foton $-13/80+K_4/24$ (L1c Lema 14c) | ~~foton $-0{,}1791+K_4/24$~~ foton $-13/80+\kappa^2/3+K_4/24$ (konvensi harmonik) | ~~berlaku hanya untuk foton siklus Grover~~ bertahan; ditambah geser waktu-diskret $\kappa^2/3$ *(koreksi 17 Des)* |
| L1b R4: $E_{QG,2}=1{,}70$–$1{,}85\,E_P$ | $(1{,}74$–$1{,}91)\,\hbar c/\ell$ (`PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`) | ~~**tertunda (murah)**~~ lunas 17 Des |
| C10: dimensi intan kausal, rasio front 1,018 (H-RW v2) | belum diulang; perlu simulasi ruang nyata $L\gtrsim300$ | **tertunda (mahal)** |

## 5. Usulan entri (menunggu keputusan Pak Syams)

- **Neraca/register:** "D2-diskret: satu kerucut bertahan di waktu diskret; $\kappa$ tunggal (Lema 19)": teorema + numerik internal. "Ramalan $a_0$ D2-diskret": ~~gagal sebagian, sebabnya ramalan terbawa dari operator lama; nilai benar dicatat tidak buta.~~ *[tersalip: ramalan benar, R6 lolos.]*
- **Register:** "laju jalan $1/\sqrt6$ sebagai laju program" diberi penanda tersalip (17 Des 2026; diganti $2\kappa$ di bawah PSI VI′-M).
- **Daftar utang:** (a) ~~bukti SymPy $a_0=-1/16,-3/16$~~ *[lunas: $-3/80$ dan $-13/80$ mengikuti Lema 14c, Lema 15, dan relasi $\sigma\propto\sin(\theta/2)$]*; (b) $E_{QG,2}$ ulang; (c) C10 dan rasio front untuk $U$ baru; (d) sifat trio ubin dan pasangan cermin sebagai bahan soal kiralitas lemah.

## Rujukan yang dipakai

- M. Szegedy, *Quantum speed-up of Markov chain based algorithms*, FOCS 2004: korespondensi spektrum diskriminan ↔ fase eigen.
- H. B. Nielsen, M. Ninomiya, *Nucl. Phys. B* 185 (1981) 20: kiralitas bersih nol di kisi.
- Dokumen Project: UjiJ1, UjiL1, UjiL1b, UjiL1c, UjiD2_SatuKerucut, PSI v1.1 §3b.

Berkas hitung (lingkungan cloud): `results/prereg/prereg_D2diskret_SzegedyHodge.json`, `results/D2diskret_R1R4.json`, `results/D2diskret_R6.json`.
