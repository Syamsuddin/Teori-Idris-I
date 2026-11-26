# Pemetaan Peluang-LANGSUNG D — tanda-metrik $(-{+}{+}{+})$ ← Hukum-Inersia Sylvester
### Signature $(1,3)$ objektif-koordinat, bukan artefak-basis

*Menindaklanjuti Audit-Penjangkaran-Teorema (Tier-1, butir-D). §4.28 melaporkan signature $(1,3)$
pada 99,3% simpul sebagai **statistik-numerik** dari diagonalisasi tensor-metrik. Hukum-inersia
Sylvester menjangkar bahwa "signature" adalah **invarian-terdefinisi-baik** — memisahkan dua-
pertanyaan yang selama-ini tercampur: apakah signature bermakna (dijamin-Sylvester) vs seberapa-
sering Lorentzian (99,3% empiris). Semua langkah diverifikasi dari tensor-metrik graf-nyata.*

---

## 1. Status kini & mengapa D bernilai

§4.28 (flip-tanda tensor-metrik, "Makna A") melaporkan hasil-kunci:

> tensor-metrik lokal $g_{\mu\nu}(x)=\sum_{y\sim x}\eta_{xy}(r_y-r_x)_\mu(r_y-r_x)_\nu$, didiagonalisasi
> per-simpul, memberi **signature $(1,3)$ pada 99,3% simpul-bulk** (tepat 1 eigen-negatif + 3 positif).

Kalimat-ini rawan-kritik-mudah: *"nilai-eigen bergantung-basis; ganti-koordinat, tandanya bisa
berubah — jadi $(1,3)$ tak-bermakna-mutlak."* Kalau kritik-itu benar, seluruh klaim-Lorentzian
§4.28 runtuh menjadi artefak-representasi. **Hukum-inersia Sylvester** menutup kritik-itu sekali-
untuk-selamanya: untuk matriks-simetris, cacah nilai-eigen positif/negatif/nol **invarian** di
bawah transformasi-kongruensi — dan ganti-koordinat metrik **adalah** kongruensi.

**Nilai-tambah — memisahkan dua-pertanyaan.** Penjangkaran-D memurnikan klaim menjadi dua-lapis
yang sebelumnya tercampur:

| Pertanyaan | Dijawab-oleh | Sifat |
|---|---|---|
| Apakah "signature $(1,3)$" **bermakna** (bukan artefak-basis)? | **Sylvester** | teorema (mutlak) |
| **Seberapa-sering** substrat Lorentzian? | 99,3% simpul | empiris (statistik) |

Sebelum-D, kedua-hal ini dinyatakan sebagai satu-angka "99,3%". Setelah-D, yang-pertama
**niscaya** dan yang-kedua tetap-jujur-empiris. Ini menaikkan §4.28 dari "sering-Lorentzian"
menjadi "**Lorentzian-terdefinisi-invarian** yang muncul 99,3%".

---

## 2. Lema-inti (teorema-baku)

> **Lema-D (hukum-inersia Sylvester — Sylvester 1852).** Untuk matriks-simetris-real $g$ dan
> sembarang matriks-invertibel $J$, matriks-kongruen $J^\top g\,J$ memiliki **cacah nilai-eigen
> positif, negatif, dan nol yang identik** dengan $g$. Triplet $(n_+,n_-,n_0)$ — *signature* —
> adalah invarian-kongruensi.

**Kaitan-fisis.** Di bawah perubahan-koordinat $x\to x'$, tensor-metrik bertransformasi sebagai
$g'_{\mu\nu}=\frac{\partial x^\alpha}{\partial x'^\mu}\frac{\partial x^\beta}{\partial x'^\nu}g_{\alpha\beta}$,
yakni $g'=J^\top g\,J$ dengan $J^\alpha{}_\mu=\partial x^\alpha/\partial x'^\mu$ (Jacobian). Karena
transformasi-koordinat **adalah** kongruensi, Sylvester menjamin signature-metrik tak-bergantung-
koordinat. Signature $(1,3)$ (satu-waktu, tiga-ruang) karenanya adalah sifat-geometrik **mutlak**
ruang-waktu, bukan pilihan-representasi.

**Verifikasi numerik (tensor-metrik graf-nyata §4.28).**
- **Lorentzian:** $\eta_{\rm waktu}={-}1$ → signature $(3,1,0)$ pada **99,5%** simpul (cocok 99,3% makalah).
- **Kontrol Euclidean:** $\eta_{\rm waktu}={+}1$ → $(4,0,0)$ pada **100%** (tanda-negatif hanya lahir dari label-waktu, bukan artefak).
- **Invariansi-kongruensi (inti-Sylvester):** ambil satu $g$ ber-signature $(3,1,0)$; terapkan $J^\top g J$ untuk koordinat-acak. Nilai-eigen berubah-liar (eigen-negatif $-1{,}98\to-0{,}30$; eigen-maks $11{,}7\to67{,}7$) — **tetapi signature tetap $(3,1,0)$ eksak** setiap-kali.
- **Uji-massal:** atas 171 koordinat-acak, himpunan-signature = **{(3,1,0)} tunggal** (invarian), sementara eigen-minimum berayun di $[-24{,}0]$ (bukan-invarian). Yang objektif adalah **tanda**, bukan **angka**.

---

## 3. Rambatan-hilir: menjangkar §4.28 (dan menyempitkan jurang-Lorentzian)

- **§4.28 (Makna A):** klaim "$(1,3)$ 99,3%" kini terpisah-bersih — *keterdefinisian-signature* niscaya (Sylvester), *frekuensi-Lorentzian* empiris (99,3%). Kritik "bergantung-basis" tertutup.
- **§7-butir-5 (tanda Lorentzian):** naik dari "tanda muncul kausal" ke "tanda adalah **invarian-geometrik-terdefinisi**" — memperkuat penutupan-utang.
- **Kaitan sektor-2→3 (Euclidean→Lorentzian, Lema-4):** Lema-4 (Stone) menjangkar sektor-kuantum-**Euclidean** (operator simetris); Lema-D menjangkar bahwa begitu tanda-metrik lahir, ia **objektif**. Keduanya mengapit batas-Lorentzian dari dua-sisi: uniteritas-real-time (sisi-QM) + signature-objektif (sisi-GR). Yang **tetap-terbuka** (jujur): *mengapa* tepat 1-eigen-negatif (dominasi-Lorentzian dinamik) — itu butuh ensembel-$e^{-S}$, di-luar Sylvester.

**Batas-kejujuran.** Sylvester menjamin signature **bermakna dan objektif** — ia **tidak** menjelaskan
*mengapa substrat memilih* $(1,3)$ ketimbang $(2,2)$ atau $(0,4)$. Pemilihan-$(1,3)$ tetap hasil-
empiris (99,3%, bergantung label-$\eta$ graf-intrinsik). Lema-D menutup kritik-basis, bukan kritik-
dinamik. Ini sejajar dengan batas Lema-1/Lema-4: teorema-baku menjangkar **struktur**, bukan
**pemilihan-dinamik** (yang menunggu program-Lorentzian penuh, §6.4).

---

## 4. Naskah siap-jahit — §3.2c (butir-4 dari lima)

> **Lema 6 (hukum-inersia Sylvester — Sylvester 1852).** Untuk tensor-metrik simetris $g_{\mu\nu}$,
> signature $(n_+,n_-,n_0)$ invarian di bawah transformasi-koordinat (kongruensi $g'=J^\top gJ$).
> *Konsekuensi (§4.28):* "signature $(1,3)$ pada 99,3% simpul" terpisah-bersih menjadi
> *keterdefinisian* (niscaya — Sylvester: $(1,3)$ objektif-koordinat, bukan artefak-basis) dan
> *frekuensi* (empiris — 99,3%). Kritik "signature bergantung-basis" tertutup; tanda-metrik
> $(-{+}{+}{+})$ adalah invarian-geometrik-mutlak. *Batas:* Sylvester menjangkar bahwa signature
> **bermakna**, bukan *mengapa* substrat **memilih** $(1,3)$ (empiris, menunggu ensembel-dinamik).

**Sitasi-titik:** §4.28 ("signature $(1,3)$ pada 99,3% **[Lema-6: objektif-koordinat, bukan artefak-basis]**").

---

## 5. Ringkasan

- **Lema-D terbukti-baku** (Sylvester 1852) — signature invarian-kongruensi; ganti-koordinat metrik = kongruensi.
- **Verifikasi** dari tensor-metrik graf-nyata: Lorentzian $(3,1)$ 99,5%, Euclidean-ctrl $(4,0)$ 100%, dan **invariansi eksak** — 171 koordinat → signature-unik {(3,1,0)} meski eigen berayun $[-24,+68]$.
- **Rambatan** memisahkan §4.28 jadi dua-lapis: keterdefinisian niscaya + frekuensi empiris; menutup kritik "bergantung-basis"; memperkuat §7-butir-5.
- **Batas-jujur:** menjangkar signature-**bermakna**, bukan pemilihan-dinamik $(1,3)$ (menunggu $e^{-S}$).
- Naskah §3.2c butir-4/5 (Lema-6) siap-jahit; tersisa 1-butir (Fadell–Neuwirth cacah-generasi).

*Diverifikasi numerik dari tensor-metrik graf-nyata (signature Lorentzian/Euclidean + invariansi-
kongruensi eksak). Bagian program CAEM — penjangkaran-fondasi (Protokol Status-Derivasi, tag naik
T3→T1 untuk keterdefinisian-signature; pemilihan-$(1,3)$ tetap T3-empiris). Hukum-inersia adalah
teorema-baku [Sylvester 1852]; kebaruan = tensor-metrik lahir dari label-$\eta$ graf-intrinsik,
bukan dipasang-tangan.*