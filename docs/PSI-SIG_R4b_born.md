# R4b — Kaidah Born dari Determinisme
### Utang tersulit program kuantum: dapatkah $|\psi|^2$ diturunkan tanpa mengandaikannya?

**Pertanyaan.** Teori Idris deterministik (P4); mekanika kuantum ortodoks probabilistik ($p_k=|c_k|^2$). Dokumen fondasi kuantum ([O3.1]) menyatakan ini **utang terberat**. R4b mengujinya: dalam substrat deterministik, probabilitas hanya dapat lahir dari **pencacahan keadaan tak-terbedakan** (prinsip indiferens). Pertanyaan tajam — dan satu-satunya yang penting: apakah pencacahan itu memberi **$|c_k|^2$**, bukan bobot seragam, bukan $|c_k|^1$?

**Peta ontologi (jembatan ke fondasi).** Pemisahan **ekstrinsik/intrinsik** (Lauh Mahfuz vs *kun fayakun*, §4 fondasi) dipetakan ke pemisahan **sistem/lingkungan** teori kuantum: pengamat intrinsik = subsistem yang **tak dapat membaca** derajat-bebas lingkungan (Lauh Mahfuz tak-terbaca). Probabilitas kuantum = kondisi epistemik pengamat ini. Ini **bukan** interpretasi baru; ia realisasi teknis (Zurek envariance + dekoherensi) dari ontologi yang sudah ada di teori sejak hari pertama.

**Kejujuran metodologis di depan.** Kami **tidak** mengklaim menuntaskan masalah Born (tak ada program yang melakukannya tanpa kontroversi). Kami mengklaim: (i) rumah ontologis teori **memang tepat** untuk resep Born standar; (ii) resep itu memberi $|c_k|^2$ **eksak**, bukan alternatif; (iii) mekanisme dekoherensinya **spesifik-SIG** dan tertaut ke R4a. Apa yang **diandaikan** ditandai eksplisit.

---

## 1. Empat lapis, dari yang paling bebas-asumsi

![R4b — kaidah Born dari pencacahan indiferens + dekoherensi pada SIG yang lahir]({{artifact:art_f2b2575e-2d95-4169-9e0a-d6c1a6ee5f32}})

### Lapis 1 — Envariance: simetri eksak → indiferens (paling bebas-asumsi)

Envariance Zurek menurunkan ekuiprobabilitas dari **simetri**, bukan dari aksioma probabilistik. Untuk keadaan terjerat-maksimal $|\Phi\rangle=\tfrac1{\sqrt M}\sum_m|m\rangle_S|m\rangle_E$:

- Permutasi label-**sistem** saja $(U_S\otimes I)$: $\|\Delta\Phi\|=1{,}414$ — **mengubah** keadaan global.
- Dikompensasi lingkungan $(U_S\otimes U_E)$: $\|\Delta\Phi\|=0{,}00$ **eksak** — keadaan global **tak berubah** (envariant).

**[U-R4b.1]** Karena permutasi hasil-sistem dapat dibatalkan sepenuhnya oleh operasi pada lingkungan yang **tak teramati** pengamat, semua hasil dalam keadaan simetris ini **harus ekuiprobabel** — kesimpulan dari simetri eksak, tanpa mengasumsikan probabilitas apa pun. Ini fondasi indiferens.

### Lapis 2 — Fine-graining: dari ekuiprobabilitas ke $|c_k|^2$

Amplitudo tak-setara $|c_k|^2$ direduksi ke kasus setara: keadaan dengan bobot $|c_k|^2=n_k/M$ **setara** dengan $M$ cabang ekuiprobabel yang dikelompokkan $n_k$ per hasil (Zurek). Terukur eksak:

| $|c_k|^2$ target | $M$ | $n_k$ (branch setara) | cacah → $p_k$ | naif $1/K$ |
|---|---|---|---|---|
| (2/3, 1/3) | 3 | (2,1) | **(2/3, 1/3)** ✓ | 1/2 ✗ |
| (1/2, 1/4, 1/4) | 4 | (2,1,1) | **(1/2, 1/4, 1/4)** ✓ | 1/3 ✗ |
| (3/5, 3/10, 1/10) | 10 | (6,3,1) | **(3/5, 3/10, 1/10)** ✓ | 1/3 ✗ |

**[U-R4b.2]** Mencacah **cabang setara** (fine-grained) memberi $|c_k|^2$ **eksak**; mencacah **hasil kasar** (1 per hasil, naif) memberi seragam — **salah** kecuali sudah seragam. Verifikasi kunci: $n_k/M$ ini **bukan** angka yang diletakkan tangan — ia **nilai-eigen matriks-kerapatan tereduksi** $\rho_S=\mathrm{Tr}_E|\psi\rangle\langle\psi|$ (dikonfirmasi $\rho_S$ eig $=|c_k|^2$ untuk ketiga kasus). Struktur Hilbert **memaksa** eksponen 2.

> **Asumsi yang ditandai:** pemetaan "bobot → jumlah cabang setara" mengandaikan ukuran aditif pada cabang (measure additivity). Inilah titik yang Gleason [teorema] tutup secara independen: pada ruang Hilbert dim ≥ 3, **satu-satunya** ukuran probabilitas non-kontekstual adalah $|c_k|^2$. Fine-graining dan Gleason bertemu pada eksponen yang sama.

### Lapis 3 — Tipikalitas: indiferens atas Lauh Mahfuz tak-terbaca

Jika pengamat intrinsik mengambil sampel **seragam** atas microstate-setara yang tak dapat ia bedakan (indiferens = ketidaktahuan epistemik):

| #sampel | frekuensi (fine=indiferens) | galat RMS | frekuensi (coarse=naif) |
|---|---|---|---|
| 200 | (0,45; 0,31; 0,25) | 0,039 | (0,32; 0,32; 0,37) |
| 20 000 | (0,503; 0,298; 0,199) | 0,0021 | (0,33; 0,34; 0,33) |
| 200 000 | (0,500; 0,299; 0,200) | 0,0005 | (0,33; 0,34; 0,33) |

**[U-R4b.3]** Indiferens atas microstate **setara** konvergen ke Born $|c_k|^2$ dengan galat $\propto N^{-1/2}$ (hukum bilangan besar); indiferens atas cabang **kasar** membeku di seragam (salah). Keacakan **epistemik** (ketidaktahuan atas microstate) mereproduksi statistik Born — persis klaim ontologi intrinsik/ekstrinsik.

### Lapis 4 — Dekoherensi pada SIG yang LAHIR (spesifik-SIG, tautan ke R4a)

Bagian yang **hanya bisa dilakukan teori kita**: mekanisme yang membuat cabang tak-koheren, dihitung pada graf yang benar-benar lahir. Model Zurek: qubit $\otimes$ lingkungan-SIG, kopling $H=\sigma_z\otimes L$ menghasilkan dua cabang $e^{\mp itL}\phi_0$. Faktor dekoherensi:
$$\gamma(t)=\langle E_0|E_1\rangle=\langle\phi_0|e^{2itL}|\phi_0\rangle$$
**adalah persis amplitudo-kembali Loschmidt R4a** (§2.2 R4a). Matriks-kerapatan tereduksi:
$$\rho_S=\begin{pmatrix}|c_0|^2 & c_0c_1^*\,\gamma(t)\\ c_0^*c_1\,\gamma(t)^* & |c_1|^2\end{pmatrix}$$

Terukur pada `random_sphere` N=1600 ($|c_0|^2{=}0{,}7$):
- **Diagonal $\rho_{kk}=|c_k|^2$ EKSAK $\forall t$** — dekoherensi **tak pernah** menyentuh bobot Born.
- **Off-diagonal $\propto\gamma(t)$**: awal 0,458 → rata($t{>}5$) 0,056, **mati 8,2×** — pengamat melihat **campuran** $\{|c_k|^2\}$.

**[U-R4b.4] Hukum dekoherensi SIG:** koherensi-sisa (rata-waktu $|\gamma|=\sqrt{\mathrm{IPR}}$) meluruh $\propto N^{-1/2}$ (rasio $\sqrt{N}\cdot$sisa $\approx$ konstan pada `random_sphere` dan R3f). **Makin besar lingkungan-SIG (makin banyak Lauh Mahfuz yang tak-terbaca), makin tajam dekoherensi** — dan bobot $|c_k|^2$ tak pernah tersentuh, hanya fase yang mati. Ini menautkan tiga temuan menjadi satu: **revival R4a = faktor dekoherensi R4b = spektrum diskret [U2.5]**.

---

## 2. Neraca jujur: apa yang diturunkan vs diandaikan

| komponen | status | catatan |
|---|---|---|
| **indiferens dari simetri** (envariance) | ✅ diturunkan | $\|\Delta\Phi\|=0$ eksak; tanpa asumsi probabilistik |
| **eksponen 2** ($|c_k|^2$, bukan $|c_k|^1$/seragam) | ✅ diturunkan | fine-graining = eig $\rho_S$; dikuatkan Gleason |
| **konvergensi ke Born** (tipikalitas) | ✅ terukur | err $\propto N^{-1/2}$ dari indiferens epistemik |
| **dekoherensi** (basis pointer, fase mati) | ✅ spesifik-SIG | $\gamma=$ Loschmidt R4a; sisa $\propto N^{-1/2}$ |
| measure additivity (bobot→cabang) | ⚠️ **diandaikan** | ditutup Gleason (dim≥3), tetapi diasumsikan di sini |
| basis pengukuran (pointer) dari dinamika SIG | 🟡 sebagian | kopling $\sigma_z\otimes L$ dipilih; belum diturunkan dari aturan-tumbuh |
| keunikan pengalaman-tunggal (mengapa satu hasil) | 🔴 terbuka | masalah dasar semua interpretasi; tak diklaim tuntas |

**Vonis R4b:** **rumah ontologis teori tepat, dan resep Born memberi $|c_k|^2$ eksak di dalamnya** — bukan bobot lain. Keacakan kuantum **konsisten** dengan determinisme P4 sebagai kondisi epistemik pengamat intrinsik, dengan mekanisme dekoherensi yang **spesifik-SIG dan tertaut ke R4a**. Yang **belum** tuntas ditandai jujur: measure additivity diandaikan (ditutup Gleason), basis pointer sebagian dipilih, dan "mengapa satu hasil aktual" tetap terbuka — masalah yang **tak** dimiliki teori kita sendirian, melainkan seluruh fisika kuantum. Teori Idris **tidak menyelesaikan** masalah pengukuran; ia menunjukkan bahwa **postulat informasi memberi tempat alami dan konsisten** bagi solusinya, dengan satu prediksi terukur baru (hukum dekoherensi $N^{-1/2}$).

---

## 3. Makna bagi teori & tautan

**[U-R4b.5] Determinisme diselamatkan sebagai epistemik.** Ketegangan [O3.1] tak lagi kontradiksi: probabilitas Born adalah **ketidaktahuan** pengamat yang tumbuh di dalam graf, bukan keacakan ontik. Lauh Mahfuz tetap deterministik-menyeluruh (ekstrinsik); pengalaman probabilistik adalah wajah intrinsiknya. Ini **memenuhi janji fondasi**, tidak menambah aksioma.

**[U-R4b.6] Satu spektrum, tiga wajah.** Spektrum diskret $L_{\rm sym}$ memberi: statistik Wigner–Dyson (kuantum-kacau, [U2.5]) · revival dinamis (R4a) · faktor dekoherensi (R4b). Ketiganya **objek matematis yang sama** dibaca tiga cara — konsistensi internal yang kuat.

**Berikut (R4c):** distribusi jarak-nilai-eigen $P(s)$ penuh + uji transisi **GOE→GUE** saat $K_{\rm skew}$ (non-Hermitian, R3-WHI) dinyalakan — apakah pemecahan simetri-pembalikan-waktu terbaca di statistik spektral, menautkan panah-waktu (R3-WHI) ke kelas universalitas kuantum.

---

## 4. Reproduksibilitas
- Lapis 1: keadaan $\Phi=I/\sqrt M$ ($M{=}6$); envariance via matriks permutasi $U_S\otimes I$ vs $U_S\otimes U_E$.
- Lapis 2: fine-graining rasional (`fractions.Fraction`), $M=\mathrm{lcm}$ penyebut; verifikasi $\rho_S$ eig $=|c_k|^2$.
- Lapis 3: Monte Carlo indiferens seragam atas $M{=}100$ microstate; $N\in\{200,\dots,2\!\cdot\!10^5\}$.
- Lapis 4: $\gamma(t)=\sum_k|\psi_k(v_0)|^2 e^{2it\lambda_k}$; koherensi-sisa $=\sqrt{\mathrm{IPR}}=\sqrt{\sum_k p_k^2}$; SIG `random_sphere`/`degree_bounded_sphere` (`tifpy_generative` v10), $N\in\{200,500,1000,1600\}$.
- Handoff: `handoff/r4b_decoh.json`. Figur: `sig_R4b_born.png`.

*Sumber: `PSI-SIG_Ranah_Kuantum.md` (§3–4, [O3.1]), `PSI-SIG_R4a_uniter.md` (Loschmidt=γ). Referensi: W. H. Zurek, Phys. Rev. A **71**, 052105 (2005) (envariance); A. M. Gleason, J. Math. Mech. **6**, 885 (1957); W. H. Zurek, Rev. Mod. Phys. **75**, 715 (2003) (dekoherensi).*
