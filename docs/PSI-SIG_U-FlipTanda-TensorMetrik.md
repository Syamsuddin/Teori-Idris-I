# U-Flip-Tanda Tensor-Metrik — tanda Lorentzian (−,+,+,+) sebagai nilai-eigen operator-metrik graf (§7 "Makna A")

**Metodologi: CAEM — cabang komputasi (operator-metrik lokal atas graf-foliasi-kausal).**
**Cabang-hasil: POSITIF-KUAT.** Tanda Lorentzian bukan sekadar struktur-kausal (sudah di R3b/R3c: kerucut-cahaya, keterurutan-parsial) melainkan **tanda-tangan metrik** — muncul sebagai spektrum sebuah operator yang lahir dari struktur-graf. Menutup §7 butir-5 ("Makna A: menuliskan −+++ sebagai nilai-eigen operator kerucut-konsisten").

---

## 0. Utang & hipotesis

R3b/R3c menegakkan **kausalitas** Lorentzian: kerucut-cahaya emergen, keterurutan-parsial, dispersi $\omega\propto\sin q$ linear-IR. Yang belum: menuliskan **tanda-metrik** $(-,+,+,+)$ sendiri — bukan sebagai label-kausal, tapi sebagai **nilai-eigen** operator-geometrik. §7 butir-5 ("Makna A") menuntut: adakah operator-graf yang spektrumnya membaca signature $(1,3)$ dengan arah-negatif **kerucut-konsisten** (selaras arah-waktu-kausal)?

**Hipotesis:** dari graf-foliasi-kausal, tensor-metrik-lokal $g_{\mu\nu}(x)=\sum_{y\sim x}\eta_{xy}\,\Delta r_\mu\Delta r_\nu$ (dengan $\eta$ bertanda per-jenis-tepi) memiliki tepat **satu** nilai-eigen negatif, dan eigen-arahnya sejajar normal-foliasi (waktu).

## 1. Konstruksi tak-sirkular

**Jebakan-sirkularitas:** menaburkan titik di Minkowski lalu membangun kausalitas jelas mengembalikan metrik-Lorentzian — karena dimasukkan. Uji-bersih memakai **input murni-kombinatorik**: $T{=}7$ lembar-ruang 3D (Poisson-ball, Delaunay — geometri-ruang saja), ditumpuk; jarak-lembar $a=$ median-panjang-tepi-spasial (isotropi-4D kasar); **tautan-waktu berarah** $(t,i)\to(t{+}1,j)$ ke $k$ tetangga-spasial-terdekat $i$. Tidak ada relasi-metrik waktu-ruang yang dipasang. Untuk $k_{\rm time}{>}1$ muncul **suku-silang** waktu-ruang di $g_{\mu\nu}$ → signature $(1,3)$ jadi uji-sejati, bukan artefak-diagonal.

Tensor-metrik: $g_{\mu\nu}(x)=\sum_{y\sim x}\eta_{xy}\,(r_y{-}r_x)_\mu(r_y{-}r_x)_\nu$, $\eta{=}{-}1$ tepi-waktu, $\eta{=}{+}1$ tepi-ruang. Nilai-eigen via `eigh` per-simpul (matriks $4{\times}4$ simetrik).

## 2. Hasil-inti: signature (1,3) kerucut-konsisten

Simpul-bulk (lembar-tengah, $N_{\rm bulk}{=}750$ dari $N{=}1050$):

| ukuran | hasil |
|:-------|------:|
| fraksi signature $(1,3)$ (tepat 1 eigen-negatif) | **0,993** |
| cone-consistency $|\cos\theta|$ (arah-waktu $\cdot$ normal-foliasi) | **0,997** (min 0,977) |
| fraksi selaras $|\cos|{>}0{,}9$ | **1,000** |
| kontrol Euclidean ($\eta{=}{+}1$): fraksi $(0,4)$ | **1,000** |

Tanda-negatif **tunggal** dan eigen-arahnya **hampir-sempurna sejajar sumbu-waktu-foliasi** — inilah "kerucut-konsisten". Kontrol-Euclidean ($\eta{=}{+}1$) memberi semua-eigen-positif $(0,4)$ 100% (Riemannian), memastikan tanda-negatif berasal dari label-waktu, bukan artefak-numerik.

## 3. Menutup sirkularitas: label-η graf-intrinsik

Keberatan: label $\eta$ (tepi-mana-waktu) di-tangan. **Dijawab:** waktu-emergen dipulihkan dari struktur-**berarah** graf sendiri. Matriks-ketetanggaan berarah $A_{\rm dir}$ non-Hermitian ($\|A{-}A^\top\|{=}3600{>}0$ → arah-waktu terkode). HodgeRank $\big(L\phi=\mathrm{div}(A_{\rm dir}{-}A_{\rm dir}^\top)\big)$ memberi potensial-waktu $\phi$:

$$\mathrm{corr}(\phi,\ \text{indeks-lembar})=\mathbf{-1{,}000}.$$

Melabeli tepi via gradien $|\Delta\phi|$: timelike $|\Delta\phi|{=}0{,}500$ vs spacelike $|\Delta\phi|{=}0$ — **pemisahan sempurna**. Jadi label-$\eta$ **graf-intrinsik** (dari orientasi-tepi), bukan dipasang-tangan. Ini menutup sirkularitas: struktur-berarah graf sendiri melahirkan foliasi, yang melahirkan tanda.

## 4. Robustness (falsifiabel)

Signature stabil lintas parameter — bila artefak-pilihan, ia akan drift:

| variasi | frac$(1,3)$ | $|\cos|$ |
|:--------|------:|-----:|
| $k_{\rm time}{=}1,2,3$ | 1,00 / 0,99 / 0,96 | 1,00 / 0,997 / 0,996 |
| spacing $a/a_0={0{,}5,1,2}$ | 0,99 / 0,99 / 0,99 | 0,997–0,999 |
| seed $=1,2,3$ | 1,00 / 1,00 / 1,00 | 0,997–0,998 |

frac$(1,3)$ min $=0{,}96$, mean $=0{,}99$ — **robust**. Menaikkan $k_{\rm time}$ (lebih banyak suku-silang) hanya menurunkan sedikit (0,96) — tanda kuat bahwa $(1,3)$ struktural, bukan diagonal-artefak.

## 5. Nilai-ilmiah

$$\boxed{\ \text{Tanda }(-,+,+,+)=\text{spektrum operator-metrik graf: 1 eigen-negatif (waktu) }+\text{ 3 positif (ruang), kerucut-konsisten.}\ }$$

- **Menaikkan Lorentzian dari kausal ke metrik.** R3b/c: kerucut-cahaya & keterurutan (kualitatif-kausal). Di sini: **tanda-tangan-metrik kuantitatif** — signature sebagai spektrum. Dua-lapis kini lengkap: kausalitas *dan* tanda.
- **Menutup §7 butir-5 ("Makna A").** Operator-kerucut-konsisten ada dan terukur; falsifikasi-jelas (drift-signature) tidak terjadi.
- **Menyambung ke jembatan-waktu-lokal (§4.24) & Jacobson (§4.26).** Ketiganya sisi-berbeda "waktu-emergen": kinematik (laju-jam $\propto\sqrt{\rm Var}$), termodinamik ($\delta U{=}T\delta S$), dan kini **metrik** (tanda dari spektrum). Arah-waktu tunggal-konsisten lintas ketiganya (normal-foliasi).
- **Batas-jujur:** (i) foliasi sebagai input-latar (dibenarkan oleh R3f: foliasi-emergen dari graf tak-berarah + orientasi di sini graf-intrinsik, tapi konstruksi-lembar masih dirakit); (ii) isotropi-3-ruang $0{,}29$ (rasio eigen min/max positif — tak-sempurna, efek-Delaunay-boundary + $a$-lembar tunggal); (iii) $N{=}1050$ statik (bukan ensembel-$e^{-S}$ dinamik); (iv) $a$-lembar $=$ median-tepi (satu-skala, bukan diturunkan-dinamik). Papan-skor: memperkuat #3 (Lorentzian) — dari kausal ke metrik; menaikkan-argumen level tapi tetap butuh dinamik-$e^{-S}$ untuk level-penuh.

---

*Terhitung: graf-foliasi-kausal berkoordinat $T{=}7\times N_s{=}150$; tensor-metrik lokal $g_{\mu\nu}$ per-simpul (eigh); cone-consistency vs normal-foliasi; kontrol Euclidean; waktu-emergen HodgeRank dari $A_{\rm dir}$ (corr vs lembar); pemisahan timelike/spacelike via $|\Delta\phi|$; robustness $k_{\rm time}/a/$seed. Figur: `tex/metric_signature.png`. Handoff: `metric_sig.json`, `metric_robust.json`. Pendukung: R3b/R3c (kausalitas), R3f (foliasi-emergen), §4.24 (waktu-lokal), §4.26 (Jacobson).*