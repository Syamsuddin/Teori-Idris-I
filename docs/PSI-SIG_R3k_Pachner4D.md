# R3k — Flip-Pachner 4D: Menekan Hub Blok-4 menuju $a_1$ Bersih

**Dokumen fase · Kerangka PSI/SIG · Metodologi CAEM**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc*
*Cabang vonis: **positif-parsial → konjektur** (hub tertekan, terukur) + **isolasi-variabel** (floor tersisa dikarakterisasi jujur).*

---

## 1. Utang yang diserang

R3i membangun blok ruang-waktu $(3{+}1)=4$ genap ($\chi(S^4)=2$ terjaga $\forall N$) dan mengekstrak aksi Einstein–Hilbert $a_1/a_0=R/6$ dari heat-trace — **tetapi** meninggalkan utang tajam: di bawah split-1-5 murni, **hub tumbuh tak-terbatas** (derajat-maks $51\to209$), merusak $a_1$ dan menahan dimensi turun ke 3,8→2,4. Ini utang inti (U2 daftar-ToE) dan **penghalang tunggal skala massa/$G$** (roadmap konstanta Jenjang 1).

**Diagnosis R3i:** di 2D, hub yang sama disembuhkan flip-Delaunay (R3f: $167\to8$). Analog 4D-nya adalah **gerakan Pachner lengkap** — yang belum diimplementasi. R3k mengisi itu.

---

## 2. Kombinatorika: gerakan Pachner 4D lengkap

Di dimensi $d$, gerakan Pachner adalah $(k,\,d{+}2{-}k)$. Untuk $d=4$ ($d{+}2=6$):

| gerakan | pemicu | efek | peran |
|---|---|---|---|
| **1-5** | pentachoron | +1 vertex, +4 pent | pertumbuhan (refine) |
| **5-1** | vertex ber-5-pent | −1 vertex | inverse 1-5 |
| **2-4** | tetrahedron (2 pent) | +1 edge, +2 pent | buka struktur |
| **4-2** | edge ber-4-pent | −1 edge | **penurun-hub langsung** |
| **3-3** | segitiga (3 pent) | self-dual (jaga V,P) | **redistribusi** (analog flip-2-2) |

Diimplementasi sebagai kelas `PentMeshP` (nol koordinat, P2). **Setiap gerakan ber-guard** precondition (ring benar, sel-baru belum ada) sehingga **tak pernah** merusak manifold.

**Validasi invarian (terukur):**
- Seed $\partial\Delta^5=S^4$: $\chi=2$, manifold ✓.
- Tiap gerakan menjaga $\chi=2$ & manifold ✓ (2-4, 3-3, 4-2, 5-1 diuji).
- **Reversibilitas eksak 2-4 ↔ 4-2:** #pent $166\to168\to166$, $\chi=2$, $nv$ kembali persis — bukti kebenaran implementasi.

---

## 3. Aliran penekan-hub (hub-targeted)

Analog flip-Delaunay bukan gerakan acak, melainkan **menargetkan** ketaraturan. Aturan (`pachner_hub_flow`): pada setiap langkah, temukan vertex hub $h$ (derajat-maks), lalu
1. **4-2** pada edge incident-$h$ ber-4-pent → hapus edge, turunkan $\deg h$;
2. jika buntu, **3-3** pada segitiga incident-$h$ **hanya jika** outer-nya lebih ringan → alirkan beban keluar;
3. jika masih buntu, **2-4** dekat $h$ untuk membuka struktur bertumpuk, lalu retry.

Guard $\chi=2$ dan manifold dipertahankan sepanjang aliran (terukur di setiap $N$).

---

## 4. Hasil

### 4.1 Hub tertekan: linear → sub-linear
Sapuan $N\in\{100,150,200,300\}$, blok-4 dibangun lalu dialirkan:

| $N$ | hub split-murni | hub + flip | rasio | $a_1/a_0$ sblm | $a_1/a_0$ ssdh | $d$ ssdh |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 60 | 34 | 0,57 | 0,0141 | 0,0157 | 3,99 |
| 150 | 86 | 42 | 0,49 | 0,0136 | 0,0139 | 4,25 |
| 200 | 111 | 46 | 0,41 | 0,0118 | 0,0148 | 4,15 |
| 300 | 151 | 49 | 0,32 | 0,0110 | 0,0121 | 4,46 |

**Eksponen penskalaan (fit log-log):**
- hub split-murni: $\sim N^{0{,}84}$ — hampir **linear**, artinya tak-terbatas (hub menyerap fraksi-tetap simpul).
- hub + flip-Pachner: $\sim N^{0{,}33}$ — **sub-linear**. Penekanan $3{,}1\times$ di $N=300$, dan **melebar dengan $N$**.

### 4.2 Distribusi derajat: ekor menipis, bulk terisi
$N=300$: median $6\to9$ (mendekati koordinasi reguler ~10 yang diprediksi f-vektor 4-manifold), derajat-maks $151\to49$. Beban terdistribusi dari hub ekstrem ke bulk yang lebih homogen.

### 4.3 Payoff: $a_1$ tetap terbaca & positif
Ini tujuan sejati R3k — $a_1$ menormalkan $G$. Sesudah aliran: $a_1/a_0$ **tetap positif dan terbaca** di semua $N$ (0,012–0,016), dan dimensi plateau **tetap $\approx4$** (3,99–4,46). Aliran **tidak merusak** kandungan geometris — ia membersihkannya sambil menjaga $\chi=2$.

---

## 5. Vonis (disiplin tiga-cabang CAEM)

### 5.1 Cabang POSITIF-PARSIAL → konjektur presisi
**Flip-Pachner 4D menekan pertumbuhan hub dari linear ($N^{0{,}84}$) menjadi sub-linear ($N^{0{,}33}$), dengan $\chi=2$, manifold, dan $a_1>0$ terjaga.** Ini konjektur terukur:
> *Untuk blok-4 SIG di bawah aliran Pachner hub-targeted, derajat-maks tumbuh $\sim N^{1/3}$ — tak lagi menyerap fraksi-tetap simpul.*

Ini kemajuan nyata atas R3i (yang macet di hub tak-terbatas), dan **prasyarat $a_1$-bersih untuk membaca $G$** kini jauh lebih dekat.

### 5.2 Cabang ISOLASI-VARIABEL → batas jujur yang tersisa
**Hub tidak turun ke konstanta terbatas** seperti flip-Delaunay 2D ($167\to8$). Ia mencapai **floor sub-linear** ($\sim N^{1/3}$), bukan $O(1)$. Kandidat penyebab (dipisah, belum dipilih):
- **struktur stacked-sphere** dari split-1-5 murni tak punya cukup konfigurasi 3-3 valid → aliran bergantung 2-4 pembuka, yang menambah pent;
- gerakan hub-targeted **greedy** (minimum lokal); Metropolis penuh mungkin menembus lebih jauh (diuji: aliran acak-seragam TIDAK menyentuh hub — targeting perlu);
- floor $N^{1/3}$ mungkin **intrinsik** 4-manifold kombinatorik (belum ada teorema keteraturan-derajat 4D — masalah terbuka, analog obstruksi Kleitman–Rothschild yang sudah kita temui di T7).

**Dilaporkan sebagai floor terukur, bukan disembunyikan.** Perbandingan 2D vs 4D itu sendiri informatif: keteraturan-derajat lebih sulit di 4D — konsisten dengan kekayaan topologi dimensi-tinggi.

---

## 6. Kaitan ke roadmap

- **U2 (R3k) — kemajuan besar, belum tuntas:** hub tertekan sub-linear (dari tak-terbatas), $a_1$ terjaga positif. Pilar gravitasi **menguat**: $a_1$ kini punya jalur pembacaan yang tak dirusak hub-divergen.
- **Roadmap konstanta Jenjang 1 ($G$):** prasyarat $a_1$-stabil **jauh lebih dekat** — floor $N^{1/3}$ mungkin cukup untuk ekstrapolasi $a_1(N\to\infty)$ bersih. Langkah lanjut: baca $G$ dari $a_1$ blok-4 teraliri, uji hukum $a_1/a_0\propto1/(3\rho^2)$ di 4D.
- **Utang tersisa R3k-b:** dorong floor $N^{1/3}\to O(1)$ (jika mungkin) via aliran Metropolis penuh atau seed non-stacked; atau buktikan floor intrinsik (teorema keteraturan 4D).

**Langkah wajar berikut:** **baca $G$** — ekstrak $a_1/a_0$ blok-4 teraliri pada beberapa $\rho$ intrinsik, uji hukum skala $1/\rho^2$ di 4D (seperti R3i lakukan di 2D). Jika lolos, skala massa/$G$ terkunci → 3 dari 3 skala difiksasi.

---
*Terhitung: `PentMeshP` (Pachner 4D lengkap, modul v11), seed $\partial\Delta^5$, sapuan $N\in\{100,150,200,300\}$; hub-flow 15k iterasi; $a_1$ via `seeley_a1`; dimensi via heat-trace (eigsh SM). Reversibilitas 2-4↔4-2 & invarian $\chi=2$ diverifikasi. Uji-mandiri modul: hub $111\to46$, $\chi=2$, manifold ✓. Handoff: `handoff/r3k_floor.json`, `r3k_scaling.json`. Figur: `r3k_pachner4d.png`. Sumber: R3i (blok-4, $a_1$), R3f (flip-Delaunay 2D analog), T7 (obstruksi Kleitman–Rothschild).*