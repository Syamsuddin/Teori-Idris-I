# Metrik spektral embedding pada bola-3D T8d
### Alat naskah Teori Idris yang lolos saringan — koordinat & metrik LAHIR dari spektrum, tanpa latar

**Status:** ✅ pipa tervalidasi; tanda +++ Euclidean terkonfirmasi; **temuan baru**: metrik T8d ANISOTROPIK
**Asal alat:** naskah *Teori Idris* [19], $g_{\mu\nu}=\sum_k\lambda_k^{-1}\partial_\mu\psi_k\partial_\nu\psi_k$ (hal. 15,21,36).
**Prinsip:** buta-latar penuh (P2) — nol koordinat ambient; tanpa ad-hoc.
**Rujukan:** §4.7 makalah (uji-silang naskah), T8d (bola-3D intrinsik), agenda §8-(4).

---

## 1. Mengapa alat ini penting bagi kita
Naskah Teori Idris menyumbang satu alat yang **belum** kita pakai: rekonstruksi **metrik** (bukan
sekadar dimensi) dari mode eigen operator. Nilainya justru menyelesaikan tegangan P2 (buta-latar):

**Identitas kunci.** Rumus itu setara **metrik tarik-balik (pullback)** dari embedding
$\Phi(v)=\big(\lambda_k^{-1/2}\psi_k(v)\big)_k$, karena
$$
g_{\mu\nu}=\sum_k\lambda_k^{-1}\partial_\mu\psi_k\,\partial_\nu\psi_k=\partial_\mu\Phi\cdot\partial_\nu\Phi .
$$
Artinya: menghitung metrik = **membangun koordinat dari spektrum konektivitas, lalu mengukur geometri
induksinya**. Koordinat tidak ditempel dari luar (pelanggaran P2 seperti T8c semi-embedded) — ia
*lahir* dari struktur graf. Ini alat yang selaras-postulat, bukan tempelan.

Kami mengukur tiga hal dari $g$ yang dievaluasi pada tiap simpul interior (beda $\Phi$ antar-tetangga):
1. **dimensi** — banyak nilai-eigen $g$ yang dominan (rangka tangent-space lokal);
2. **isotropi** — apakah nilai-eigen itu setara (datar-Euclidean lokal, semua arah sama);
3. **tanda** — untuk operator Hermitian ($L_{\rm sym}$), $g$ = jumlah hasil-kali-luar vektor **real**
   berbobot $\lambda_k^{-1}>0$ ⟹ **positif semi-definit secara analitik** ⟹ Euclidean $+++$.

## 2. Validasi pipa (metrik datar diketahui)
Sebelum menerapkan ke T8d, kami validasi pada torus (kisi periodik, metrik datar isotropik):

| Objek | $N$ | eig-metrik lokal (dinorm.) | dim | isotropi (top-3) | min-eig (tanda) |
|---|---|---|---|---|---|
| torus-2D $L{=}42$ | 1764 | [1; 0,91; 0,03; …] | **2** ✓ | 0,03 (2 arah) | $-2{,}5\times10^{-18}$ |
| torus-3D $L{=}12$ | 1728 | [1; 0,96; 0,89; 0,16; …] | **3** ✓ | **0,89** | $-9\times10^{-19}$ |

Torus-3D memulihkan **dim-3 isotropik** (tiga nilai-eigen $\approx1$), min-eig nol hingga presisi mesin
⟹ **tanda +++ Euclidean terkonfirmasi numerik**. Pipa benar.

## 3. Hasil T8d — dimensi ✓ tetapi metrik ANISOTROPIK
Diterapkan ke bola-3D intrinsik T8d (`intrinsic_ball_3d`, nol koordinat):

| Objek | $N$ | eig-metrik lokal (dinorm.) | dim (≥25%) | isotropi (eig₃/eig₁) |
|---|---|---|---|---|
| T8d bola $R{=}9$ | 2868 | [1; 0,26; 0,09; …] | 1–2 | **0,07** |
| T8d bola $R{=}12$ | 6524 | [1; 0,32; 0,11; …] | 1–2 | **0,11** |

**Anisotropi kokoh** — bertahan di $R9$ dan $R12$ (bukan efek ukuran-hingga), di semua jumlah mode
(30/80/150), dan tak berubah oleh pembobotan (invsqrt / heat-$t$ / equal semua memberi
`[1; 0,23; 0,07; …]`). Metrik $g$ punya **satu arah dominan**, bukan tiga setara.
**Tanda tetap +++** (min-eig $\sim10^{-19}$, sesuai bukti analitik §1).

## 4. Akar sebab — degenerasi spektrum-rendah (bukan bug, bukan radial)
Dua hipotesis diuji dan **satu terfalsifikasi jujur**:

**Bukan artefak radial.** Diduga arah dominan = radial (arah ekstrusi benih→batas, konsekuensi
pola-sambung semi-ad-hoc T8d). **Terfalsifikasi:** korelasi(mode-terendah $\psi_1$, jarak-graf dari
benih) $=0{,}002$ (nol); rasio $|\Delta\Phi|^2$ radial/tangensial hanya $1{,}37$. Arah dominan **bukan**
radial.

**Akar sejati — degenerasi.** Spektrum-rendah global membedakan keduanya dengan tajam:
- **torus-3D:** $\lambda_1{=}\lambda_2{=}\ldots{=}\lambda_6{=}0{,}0447$ — **degenerasi rangkap-6**.
  Rasio $\lambda_k/\lambda_1=[1;1;1;\ldots]$. Tiga arah ruang punya nilai-eigen **identik** → itulah
  yang memaksa metrik isotropik dim-3.
- **T8d bola:** $\lambda_1{=}0{,}0164,\ \lambda_2{=}0{,}0248,\ \lambda_3{=}0{,}0320$ — **tak-degenerat**
  (rasio $[1;1{,}51;1{,}94;2{,}54]$, naik mulus). Tak ada tiga arah setara.

**Tafsir.** Metrik spektral isotropik menuntut **degenerasi mode** — dan degenerasi menuntut
**simetri** (torus: simetri translasi diskret memaksa $\lambda$ rangkap). Bola T8d, meski dimensi-nya
benar 3 (dibaca $d_{\rm heat}$/$d_{\rm Weyl}$ via *pencacahan* mode), **tidak punya simetri** yang
memaksa tiga arah setara — sehingga *metrik* lokalnya tidak isotropik. **Dimensi ≠ isotropi:**
estimator pencacahan-mode (T8-T8d) buta terhadap anisotropi yang alat metrik ini justru menangkap.

![Metrik spektral T8d: dim ✓ tapi anisotropik; akar = degenerasi spektrum-rendah absen tanpa simetri]({{artifact:art_1580f235-c928-4996-befc-451bb384eafd}})

## 5. Verdict & makna bagi teori
- ✅ **Alat metrik spektral berfungsi & selaras-postulat** — koordinat lahir dari spektrum, buta-latar
  penuh (P2), tanda +++ Euclidean terbukti (analitik + numerik). Ini alat baru yang sah untuk gudang kita.
- ✅ **Konfirmasi ulang tanda Euclidean** dari sudut ketiga: operator Hermitian $\Rightarrow g$ PSD
  $\Rightarrow$ Lorentzian **mustahil** tanpa struktur non-Hermitian/kausal. Menegaskan R3c & R3-WHI:
  tanda $-+++$ butuh bahan tambahan (kerucut orde-2), tak lahir dari Laplacian real.
- ⚠️ **Temuan baru — utang isotropi:** kelahiran dimensi kita (T8-T8d) menghasilkan manifold
  ber-dimensi benar tetapi **belum isotropik sebagai metrik**. Ruang fisis (homogen-isotropik, prinsip
  kosmologis) menuntut degenerasi mode ⟹ **simetri emergen**. Aturan-tumbuh T8d belum menghasilkannya.
- **Diagnosis konkret & falsifiabel:** target berikutnya bukan sekadar $d\to3$, melainkan
  **degenerasi $\lambda_1\approx\lambda_2\approx\lambda_3$** (isotropi metrik) — kriteria baru yang lebih
  ketat dari pencacahan-dimensi, langsung dari alat naskah.

## 6. Agenda lanjutan
- **Isotropi via simetri:** modifikasi aturan-tumbuh T8d agar frontier tumbuh **seragam segala arah**
  (bukan pola-sambung ekstrusi berarah) → uji apakah degenerasi $\lambda_1{\approx}\lambda_2{\approx}\lambda_3$ muncul.
- **Metrik pada irisan Lorentzian:** setelah R3e (kerucut intrinsik), hitung $g$ dengan mode operator
  **non-Hermitian** — di sana $g$ bisa memperoleh tanda campuran; uji apakah $-+++$ lahir.
- **Bandingkan** metrik spektral CDT (yang isotropik-3D di IR) sebagai target kalibrasi.

## 7. Reproduksibilitas
- `low_modes(A,m)` — mode terendah $L_{\rm sym}$ via `eigsh(sigma=-0.05)`.
- Embedding $\Phi=\lambda^{-1/2}D^{-1/2}\psi$ (metrik-faithful, koord difusi); metrik lokal =
  eigen-spektrum Gram $(\Phi_{\rm tetangga}-\Phi_v)$ dirata-rata atas interior.
- Kontrol: `tifpy_spectral.periodic_lattice(2,42)` & `(3,12)`; objek uji `tifpy_generative.intrinsic_ball_3d(9|12,0)`.
- Tanda: min-eig Gram $\ge0$ (PSD) numerik; bukti analitik $x^T(\sum\lambda^{-1}vv^T)x\ge0$.
- Diagnosis radial: korelasi($\psi_1$, jarak-graf) + rasio $|\Delta\Phi|^2$ radial/tangensial.
- Figur: sig_MetrikSpektral_T8d.png (a=isotropi tangent-space torus vs T8d; b=degenerasi spektrum-rendah).
