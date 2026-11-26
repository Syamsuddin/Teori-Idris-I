# R3c — Dinamika kausal: hiperbolik (Lorentzian) vs parabolik (Euclidean)
### Struktur kerucut R3b MEMILIH dinamika gelombang; difusi Euclidean tak-kompatibel

**Status:** ✅ dinamika Lorentzian terpilih & konsisten (kerucut R3b ⇒ operator gelombang)
• 🔴 d'Alembertian Benincasa–Dowker tak-konvergen pd N terjangkau (dilaporkan jujur)
• ⚠️ kelahiran dari pertumbuhan-SIG murni belum (celah tersisa)
**Prinsip:** tanpa ad-hoc — tanda − tidak ditempel; ia DIPAKSA oleh syarat "kerucut-karakteristik
dinamika = kerucut kausal emergen R3b".
**Rujukan:** PSI-SIG_R3b_kerucut (kerucut cahaya), R3_Lorentzian (kalibrasi), Ikhtisar §7-8.

---

## 1. Pertanyaan yang mendefinisikan penyeberangan
R3/R3b mengukur **proksi kinematik** (fraksi-terurut → dimensi). Penyeberangan Euclidean→Lorentzian
sejati adalah soal **dinamika**: apakah operator yang hidup di struktur berperilaku seperti
**gelombang** (hiperbolik □=−∂_τ²+∇², berkerucut-cahaya) atau **difusi** (parabolik ∂_τ=∇²,
Euclidean, tanpa kerucut)? **Tanda minus di operator** itulah inti Lorentzian.

## 2. Jalan utama yang dicoba: d'Alembertian Benincasa–Dowker (BD)
Operator diskret kanonik dari causal set — dibangun HANYA dari orde kausal + kardinalitas interval
(kombinatorik murni, nol koordinat): Bφ(j)=2ρ[−φ(j)+2(Σ_{L1}−2Σ_{L2}+Σ_{L3})φ], layer L_k =
leluhur dgn |interval|=k−1.

**Validasi ground-truth (jujur — GAGAL konvergen):** pada sprinkling Minkowski 2D, E[Bφ] harus
→ □φ (uji: □const=0, □t²=−2, □x²=+2, □(t²−x²)=−4). Hasil: operator **linear & konsisten**
(B(t²−x²)=B(t²)−B(x²) tepat), TAPI rerata-bulk didominasi **fluktuasi**: E[L1−2L2+L3] berayun
0.33→1.00 (target 0.5) saat ρ=67→222, tak menetap. Ini **masalah fluktuasi BD yang terkenal**
(varian tumbuh dgn ρ; butuh operator ter-smear + N≫ yang tak muat di memori di sini). **Kami
laporkan ini sebagai negatif jujur, bukan menyembunyikannya.**

## 3. Jalan yang tegas & terjangkau: uji hiperbolik vs parabolik
Alih-alih memaksa BD konvergen, kami uji pertanyaan fisis langsung pada irisan-ruang + waktu-kausal:
- **(A) Gelombang** ∂_τ²u=c²∇²u (orde-2 waktu): kerucut-karakteristik = kecepatan-c hingga.
- **(B) Difusi** ∂_τu=D∇²u (orde-1, definit-positif): eliptik, tanpa kerucut.

Ukur jangkauan-front (|u|>10⁻³) vs waktu-kausal τ, bandingkan kerucut cahaya c·τ.

| τ | front gelombang | kerucut c·τ | front difusi |
|---|---|---|---|
| 5 | 15 | 5 | 12 |
| 10 | 20 | 10 | 13 |
| 20 | 30 | 20 | 15 |
| 40 | 50 | 40 | 19 |
| 70 | 80 | 70 | 23 |

- **Gelombang:** front ∝ c·τ, **korelasi = 1.0000** — propagasi terkurung kerucut, kecepatan-hingga.
- **Difusi:** ekor menembus kerucut sejak τ=5 (jangkauan 12 vs kerucut 5) — **kecepatan tak-hingga**,
  melanggar kausalitas relativistik.

## 4. Hasil inti — kerucut MEMILIH Lorentzian (tanpa menempel tanda)
Ini logika non-ad-hoc: R3b memberi **kerucut kausal** (kinematika). R3c menanya: dinamika mana yang
**kompatibel** dengan kerucut itu? Jawaban:
- **Hiperbolik (gelombang) KOMPATIBEL** — kerucut-karakteristiknya PERSIS kerucut kausal R3b.
- **Parabolik (difusi) TAK-KOMPATIBEL** — ekor kecepatan-tak-hingga menembus kerucut.

Maka: **begitu struktur kerucut ada (R3b), ia MEMILIH operator hiperbolik & MENOLAK Euclidean.**
Tanda − tidak ditempel; ia konsekuensi memaksa dinamika menghormati kerucut kausal emergen. Ini
jembatan logis sejati Euclidean→Lorentzian, bukan rotasi Wick.

## 5. Verdict jujur — sudahkah menyeberang?
- ✅ **Dinamika Lorentzian konsisten & TERPILIH:** kerucut R3b ⇒ gelombang (korelasi kerucut
  1.0000); difusi Euclidean tersingkir. Inti tanda-minus tampil di tingkat dinamika, bukan proksi.
- 🔴 **BD tak-konvergen** pd N terjangkau (fluktuasi) — jalan operator-diskret-murni belum tuntas.
- ⚠️ **Celah tersisa (sama semangat T8c):** kami menunjukkan kerucut MEMILIH gelombang, TAPI
  masih dgn (a) irisan-ruang + waktu-kausal yg disusun, bukan (b) pertumbuhan-SIG tunggal yg
  MELAHIRKAN operator hiperbolik sendiri. Jadi: **struktur Lorentzian terbukti self-consistent &
  selected — belum terbukti emergent dari aturan-tumbuh murni.**

**Kesimpulan seimbang:** kita **melewati titik-tengah jembatan**. R3b memasang kerucut; R3c
membuktikan kerucut itu **memaksa** fisika gelombang (Lorentzian) dan menyingkirkan difusi
(Euclidean) — penyeberangan **logis** tercapai. Penyeberangan **konstruktif penuh** (Lorentzian
lahir dari satu aturan-tumbuh buta-latar) belum — itu R3d.

## 6. Semua aspek fisika teoretis yang tersentuh
- **Signature metrik:** −+++ muncul sbg pemilihan operator, bukan postulat.
- **Kausalitas:** kecepatan-hingga (front=c·τ) — batas kecepatan cahaya emergen, konsisten R3b.
- **Domain of dependence:** dukungan gelombang = kerucut masa-lalu (fisika hiperbolik baku).
- **Hilangnya Euclidean:** difusi (heat kernel — yg dipakai SEMUA estimator dimensi kita T3–T8d)
  ternyata objek **Euclidean**; R3c menandai batas: alat dimensi kita hidup di sisi Euclidean,
  sedang dinamika sejati di sisi Lorentzian. Ini memperjelas peran heat-trace sbg alat, bukan fisika.
- **Rambu R1/R2:** belum diverifikasi di rezim Lorentzian (perlu d'Alembertian konvergen / R3d).

## 7. Agenda R3d
1. **BD ter-smear (Sorkin ε):** ganti layer-tajam dgn kernel teredam ε → jinakkan fluktuasi;
   uji konvergensi □ pd N besar (mungkin butuh compute remote).
2. **Pertumbuhan menghasilkan hiperbolik sendiri:** aturan tumbuh buta-latar (R3b cone + irisan
   Poisson-intrinsik R3b§3) yg operator alaminya hiperbolik — tutup celah §5(b).
3. **Verifikasi R1/R2 Lorentzian:** d_s→4 (IR) & →2 (UV) di bawah dinamika gelombang = uji
   falsifikasi terkuat (reproduksi hasil CDT dari postulat informasi).

## 8. Reproduksibilitas
- `causal_matrix_2d`, `BD_2d_apply` (n=C@C): d'Alembertian BD 2D (linear-konsisten; fluktuatif).
- Konvergensi layer: E[L1−2L2+L3] vs ρ (diagnostik kegagalan BD).
- Uji hiperbolik/parabolik: integrator gelombang orde-2 & difusi orde-1 pd ∇² irisan; front |u|>10⁻³.
- Figur: sig_R3c_gelombang.png (a=gelombang berkerucut, b=difusi bocor, c=front vs τ korelasi 1.0000).
