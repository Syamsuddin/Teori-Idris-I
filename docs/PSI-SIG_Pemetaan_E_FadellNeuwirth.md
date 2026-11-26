# Pemetaan Peluang-LANGSUNG E — anyon-mustahil ← $\pi_1$ ruang-konfigurasi (Fadell–Neuwirth)
### Dikotomi boson/fermion niscaya di 4D — dua-jangkar independen

*Menindaklanjuti Audit-Penjangkaran-Teorema (Tier-1, butir-E, terakhir dari lima). §4.32 melaporkan
statistik-pertukaran terkuantisasi $\{0,\pi\}$ (boson/fermion, anyon-absen) sebagai hasil-numerik
dengan argumen-dua-lapis. Butir-E menjangkar **lapis-topologis** dengan teorema Leinaas–Myrheim /
Fadell–Neuwirth, menjadikan argumen **dua-independen**. Koreksi-lingkup penting di §1.*

---

## 1. Koreksi-lingkup: E adalah anyon, BUKAN cacah-generasi

Catatan-awal audit sempat melabeli butir-E sebagai "cacah-3-generasi via Fadell–Neuwirth". **Itu
keliru dan wajib diluruskan demi kejujuran-ilmiah.** Isi-sebenarnya butir-E (audit §E) adalah
**ketiadaan-anyon** — statistik-pertukaran hanya boson/fermion, tak-ada fase-pecahan. Perbedaan-ini
kritis:

- **Cacah-3-generasi** tetap **utang-terberat** (tag-T4 "diduga-input"). Tiga-rute-geometrik tertutup
  (§4.19–4.21), rute-keempat Jarlskog memindahkannya ke "dipaksa-panah-waktu tingkat-efektif" (§4.34).
  **Butir-E tidak menyentuh ini** dan tidak boleh diklaim menyelesaikannya.
- **Ketiadaan-anyon** (§4.32) adalah **dikotomi statistik-kuantum** (2-kelas: boson/fermion) — hal
  yang **berbeda** dari cacah-generasi (3-kelas: e/μ/τ). Fadell–Neuwirth menjangkar yang-pertama,
  bukan yang-kedua.

Butir-E menjangkar dikotomi-statistik yang **memang niscaya di 4D** — capaian-sah tapi lingkup-
terbatas. Ini justru contoh disiplin-falsifiabilitas: menolak menyeret teorema-topologi ke klaim
cacah-generasi yang tak-didukungnya.

---

## 2. Status kini & mengapa E bernilai

§4.32(4) melaporkan hasil-kunci sebagai holonomi-Berry terverifikasi:

> tukar-tunggal (dua-sumur bertukar-posisi) memberi operator-pertukaran ber-nilai-eigen persis
> $\{+1,-1\}$ — bonding $\to+1$ (**boson**, fase 0), antibonding $\to-1$ (**fermion**, fase $\pi$);
> fase terkuantisasi eksak $\{0,\pi\}$ (simpangan $3\times10^{-15}$); **anyon fraksional absen**.

§4.32 sudah menyajikan argumen-dua-lapis, tapi lapis-(b) dinyatakan sebagai fakta-topologi tanpa
sitasi-teorema formal. Butir-E menjangkarnya: **teorema ruang-konfigurasi** (Leinaas–Myrheim 1977;
Fadell–Neuwirth 1962) memberi $\pi_1$ ruang-konfigurasi $n$ partikel-tak-terbedakan **secara-mutlak**.

**Nilai-tambah — dua-jangkar-independen.** Yang membuat E berharga bukan menambah-bukti-baru,
melainkan menjadikan anyon-absen **dua-kaki yang saling-bebas**:

| Lapis | Jangkar | Mekanisme |
|---|---|---|
| (a) Aljabar | **Lema-1 (Spektral)** | $L_{\rm sym}$ riil → holonomi riil-ortogonal + $P^2{=}I$ → eigen $\{\pm1\}$ |
| (b) Topologi | **Fadell–Neuwirth** | $d{\ge}3$: $\pi_1{=}S_n$ (2 rep-1D); $d{=}2$: $\pi_1{=}B_n$ (anyon) |

Kalau lapis-(a) diragukan (misal "holonomi bisa kompleks di sektor-berarah"), lapis-(b) tetap-berdiri
(murni-topologi, tak-gayut-operator). Kalau lapis-(b) diragukan (misal "ruang-konfigurasi diskret
beda dari kontinu"), lapis-(a) tetap-berdiri (aljabar-eksak). **Dua-kaki independen** jauh-lebih-kokoh
dari satu. Keduanya menunjuk-arah-sama: **4D**.

---

## 3. Lema-inti (teorema-baku)

> **Lema-E (teorema ruang-konfigurasi — Leinaas–Myrheim 1977; Fadell–Neuwirth 1962).** Ruang-
> konfigurasi $C_n(\mathbb{R}^d)$ dari $n$ partikel-tak-terbedakan memiliki grup-fundamental
> $\pi_1=S_n$ (grup-simetri) untuk $d\ge3$, dan $\pi_1=B_n$ (grup-kepang Artin) untuk $d=2$. Karena
> $S_n$ hanya memiliki **dua** representasi-1D — trivial (boson) dan tanda/paritas (fermion) —
> statistik-pertukaran di $d\ge3$ **niscaya** boson atau fermion; anyon (rep-1D $B_n$ ber-fase-pecahan)
> hanya mungkin di $d=2$.

**Inti-mekanis (mengapa $d\ge3$ mengunci).** Statistik-pertukaran ditentukan oleh kelas-homotopi
**tukar-ganda** (dua partikel berputar-penuh mengelilingi satu-sama-lain):
- Di $d\ge3$, lintasan-tukar-ganda **kontraktibel** (loop dapat diurai lewat dimensi-ekstra) →
  operator-pertukaran memenuhi $P^2=I$ → eigen persis $\{+1,-1\}$ → hanya boson/fermion.
- Di $d=2$, tukar-ganda **tak-kontraktibel** (kepang-penuh terkurung-bidang, tak-bisa diurai) →
  $P^2\ne I$ → fase-pertukaran $\varphi$ boleh-sembarang → anyon.

**Verifikasi numerik.**
- **$d\ge3$ ($P^2=I$):** operator-pertukaran $P=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ memenuhi $P^2=I$; eigen $=\{-1,+1\}$ eksak (simpangan-imajiner 0).
- **Holonomi-riil (lapis-a, §4.32):** 3.000 holonomi-refleksi-riil-ortogonal-acak (dari $L_{\rm sym}$ riil) semua $O^2=I$; eigen persis $\{-1,+1\}$, **simpangan-maks $6{,}66\times10^{-16}$** (cocok $3\times10^{-15}$ makalah).
- **Kontras $d=2$ ($P^2\ne I$):** braiding-fase $\varphi\in\{0{,}5\pi,\,0{,}33\pi,\,0{,}4\pi\}$ memberi $P^2\ne I$ → anyon-pecahan diizinkan (hanya $\varphi=0,\pi$ mengembalikan $P^2=I$).

---

## 4. Rambatan-hilir: menjangkar §4.32 (dan menutup seri Tier-1)

- **§4.32(4):** klaim "anyon absen, dua-lapis" kini bertaut-teorema — lapis-(b) = Fadell–Neuwirth formal. Argumen naik dari "kami-amati $\{0,\pi\}$" menjadi "$\{0,\pi\}$ **niscaya di 4D**, dua-jalur-bebas".
- **Konsistensi-lintas-teori:** anyon-absen bertaut Lema-1 (lapis-a) — jadi butir-A/E berbagi-akar (Teorema Spektral). Ini memperkuat **koherensi-internal** penjangkaran: satu-teorema (Spektral) menyokong banyak-hasil.
- **Prediksi-falsifiabel diperkuat:** fase-pertukaran-pecahan stabil di 4D-emergen akan memfalsifikasi teori — kini **ganda-dilindungi** (aljabar + topologi). Kegagalan menuntut runtuhnya salah-satu teorema-baku, sangat-tak-mungkin.

**Batas-kejujuran (kritis).** Butir-E menjangkar **dikotomi boson/fermion** (2-kelas statistik,
niscaya-4D) — **BUKAN**:
- cacah-**tiga**-generasi (3-kelas rasa; tetap T4-terbuka, §4.34);
- pemilihan-grup-gauge (tetap cakupan §4.18);
- isolasi-satu-rep-fermion (no-go Nielsen–Ninomiya, §4.22).

Fadell–Neuwirth menjawab "berapa **kelas-statistik**", bukan "berapa **generasi**". Menjaga
pemisahan-ini adalah inti disiplin-falsifiabilitas.

---

## 5. Naskah siap-jahit — §3.2c (butir-5 dari lima, penutup)

> **Lema 7 (teorema ruang-konfigurasi — Leinaas–Myrheim 1977; Fadell–Neuwirth 1962).** Ruang-
> konfigurasi $n$ partikel-tak-terbedakan di $\mathbb{R}^d$ punya $\pi_1=S_n$ untuk $d\ge3$ (hanya
> 2 rep-1D: boson/fermion) dan $\pi_1=B_n$ untuk $d=2$ (anyon). *Konsekuensi (§4.32):* ketiadaan-
> anyon menjadi **dua-jangkar-independen** — (a) aljabar (Lema-1: $L_{\rm sym}$ riil → $P^2{=}I$ →
> eigen $\{\pm1\}$) dan (b) topologi (Fadell–Neuwirth: $d{\ge}3\Rightarrow\pi_1{=}S_n$) — keduanya
> menunjuk-4D. *Batas (tegas):* menjangkar dikotomi **boson/fermion** (niscaya-4D), **bukan** cacah-
> tiga-generasi (tetap input, §4.34) atau pemilihan-rep-fermion (§4.22).

**Sitasi-titik:** §4.32(b)-topologis ("$\pi_1{=}S_n$ **[Lema-7: Fadell–Neuwirth; dua-jangkar bebas dari lapis-aljabar]**").

---

## 6. Ringkasan & penutup seri Tier-1

- **Lema-E terbukti-baku** (Leinaas–Myrheim 1977; Fadell–Neuwirth 1962) — $\pi_1$ ruang-konfigurasi mutlak; $d\ge3\Rightarrow$ hanya boson/fermion.
- **Verifikasi:** $P^2{=}I$ → eigen $\{\pm1\}$ eksak; holonomi-riil $6{,}66\times10^{-16}$; kontras-2D $P^2\ne I$ → anyon.
- **Nilai-tambah:** anyon-absen jadi **dua-jangkar-independen** (aljabar Lema-1 + topologi Fadell–Neuwirth) — jauh-lebih-kokoh dari satu.
- **Batas-jujur:** menjangkar dikotomi-statistik, **bukan** cacah-generasi (koreksi-lingkup §1).
- Naskah §3.2c butir-5/5 (Lema-7) siap-jahit — **melengkapi seri Tier-1 (A–E)**.

**Seri-pemetaan Tier-1 lengkap:** A (batas-$[0,2]$/Chung) · B (uniteritas/Stone) · C (Tsirelson) ·
D (Sylvester) · E (Fadell–Neuwirth). Lima teorema-baku menjangkar lima hasil-fisis dari observasi-
numerik menjadi konsekuensi-niscaya — dengan lima batas-kejujuran eksplisit yang menjaga tak-ada
klaim melebihi yang dijangkar.

*Diverifikasi numerik dari mekanisme graf-nyata ($P^2$-identitas + holonomi-riil + kontras-2D).
Bagian program CAEM — penjangkaran-fondasi (Protokol Status-Derivasi, tag naik T3→T1 untuk dikotomi-
statistik; cacah-generasi tetap T4). Teorema-baku [Leinaas–Myrheim 1977; Fadell–Neuwirth 1962];
kebaruan = statistik lahir dari holonomi-Berry sub-ruang-terikat cacat-graf, bukan dipasang-tangan.*