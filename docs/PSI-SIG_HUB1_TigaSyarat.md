# HUB1 — Konstruksi tunggal kovarian + kerucut-cahaya + cutoff-hub: tiga syarat HAMPIR-serentak

*Protokol `analitik-matematis`; komputasi=uji-jatuh. Pra-registrasi `handoff/prereg_HUB1.json`
(sha256 `f373a3b2`, 2026-07-31T14:05:24Z); prediksi H-HUB1a/b/c dibekukan sebelum data.*

## 1. Pertanyaan

AK4 menemukan kerucut-cahaya Lorentzian membuka lokalitas ($p_L\approx0{,}21$, cocok manifold-D4),
tetapi meninggalkan hub-masif: relasi-penuh derajat-maks $\sim2400$, reduksi-Hasse $97$–$225$ namun
masih tumbuh. HUB1 menguji apakah SATU konstruksi memenuhi TIGA syarat serentak — kovarian (KOV-a),
lokalitas-chain (AK4 kerucut), derajat-terbatas (cutoff-baru) — atau apakah ketiganya tegang.

## 2. Mekanisme cutoff yang kovarian

Cutoff-hub harus kovarian (fungsi data-quenched, bukan agregat-berjalan) agar tak merusak KOV-a.
**HC ($k$-nearest-in-cone):** simpul-$r$ menyambung ke $k_{\max}$ leluhur dengan **waktu-proper
Minkowski terkecil** — $\tau^2=(c\cdot\Delta t)^2-|\Delta x|^2>0$ (timelike, di dalam kerucut-masa-lalu),
$\tau$ terkecil $=$ paling dekat-kausal. Ini membatasi derajat-MASUK ke $k_{\max}$ eksak sambil tetap
kovarian: pilihan hanya bergantung posisi-quenched $(t_j,x_j)$ dan metrik, bukan derajat-berjalan.

## 3. Diagnostik-wajib: hub Hasse genuin, bukan artefak-batas

Sebelum konstruksi, hub Hasse-penuh didiagnosis: derajat-maks $120\to157\to252$ ($N{=}1200$–$4800$)
dengan posisi-hub berpindah-pindah (rank $315/334/3285$) — **tumbuh-genuin, bukan artefak node-sudut
tetap**. Eksponen $q_{\rm deg}=0{,}58$ (mendekati $N^{1/2}$). Jadi cutoff memang diperlukan.

## 4. Vonis: tiga syarat HAMPIR-serentak

![HUB1: cutoff k-nearest menekan hub, p_L bertahan band-manifold]({{artifact:65e2adc5-141f-4e5f-9f2b-a9e12b2d054a}})

| syarat | status | bukti-terukur |
|---|---|---|
| 1 Lokalitas (chain-manifold) | **LULUS** | $p_L=0{,}18$–$0{,}19$ (band kalibrasi $0{,}21$), lintas $k_{\max}=6/12/24$ |
| 2 Derajat-terbatas | **HAMPIR** | $q_{\rm deg}=0{,}15$ (vs Hasse $0{,}58$); log-like $\sim8{,}6\ln N$ |
| 3 Siklus | LULUS (impor) | kerucut menghasilkan siklus-lokal |
| 4 Kovarian | **LULUS** | $k$-nearest-cone $=$ fungsi-quench (KOV-a) |

**H-HUB1a (derajat datar): SEBAGIAN.** Cutoff menekan hub drastis — eksponen turun $0{,}58\to0{,}15$,
rasio-maxdeg $N{=}8\times$ hanya $1{,}34$–$1{,}55$ (vs Hasse $3{,}45$). Tetapi $q{=}0{,}15\ne0$:
derajat masih tumbuh-lambat (kemungkinan logaritmik). **H-HUB1b (p_L bertahan): TEGAK.** $p_L$ tetap
di band-manifold ($0{,}18$–$0{,}19$) — tidak kolaps ke blob, tidak melonjak ke rantai-terentang.
**H-HUB1c (joint): HAMPIR** — dua syarat penuh-lulus, satu (derajat) drastis-membaik tapi belum lunas.

## 5. Kejujuran yang wajib

1. **Syarat-2 belum lunas-PENUH.** $q_{\rm deg}=0{,}15$ bukan nol — cutoff $k$-nearest **menekan**
   hub, tak **menghapusnya**. "Derajat-terbatas" dalam arti ketat ($q{=}0$, derajat $O(1)$) belum
   tercapai; yang tercapai adalah "pertumbuhan-hub jauh-lebih-lambat, kemungkinan logaritmik". Ini
   kemajuan nyata dari pelanggaran-keras, bukan penutupan-penuh.
2. **Derajat-KELUAR tak di-cap eksplisit.** Cutoff membatasi derajat-masuk ke $k_{\max}$; derajat-keluar
   (berapa node-masa-depan memilih $j$) tak dibatasi langsung. Bahwa maxdeg-total tetap terkendali
   ($q{=}0{,}15$) adalah temuan-terukur, bukan jaminan-konstruksi — sisa-pertumbuhan mungkin dari
   derajat-keluar node-awal (dekat-origin, banyak keturunan).
3. **Dimensi tetap dipasang.** $s{=}3$ di kotak — LOKALITAS teruji, emergensi-dimensi (KOV-d) TETAP
   terbuka. Ini syarat-keempat yang belum tersentuh.

## 6. Konsekuensi: tiga-dari-empat syarat, satu konstruksi

Untuk pertama kalinya, satu konstruksi generatif memenuhi (atau hampir) tiga syarat aturan-tumbuh-
admisibel **serentak** — kovarian (teorema KOV-a), lokalitas-manifold (kerucut AK4), derajat
hampir-terbatas (cutoff HC). Ini mengubah status utang-$d{=}4$: dari "empat kegagalan terpisah"
menjadi "tiga syarat terpenuhi-bersama, dua utang-tersisa tajam":

1. **Menuntaskan syarat-2:** apakah $q_{\rm deg}=0{,}15$ benar-benar logaritmik (asimtotik-$O(1)$
   secara efektif) atau pangkat-kecil-genuin? Kandidat: cap derajat-keluar juga (mutual-$k$-nearest),
   atau turunkan batas-atas derajat analitik dari geometri-kerucut.
2. **Dimensi-emergen (KOV-d):** ganti kotak-$\mathbb{R}^s$ dengan posisi dari spektrum-masa-lalu
   intrinsik — satu-satunya syarat yang membuat $d{=}4$ **lahir** alih-alih dipasang.

## 7. Batas-keberlakuan

Vonis mengikat konstruksi HC ($k$-nearest-in-proper-time pada kerucut-masa-lalu, box-quench $s{=}3$).
Chain-length terkalibrasi ke sprinkling-D4 ($p_L{=}0{,}21$, acuan-relatif, bias finite-size diketahui).
$N$ hingga $9600$ (3 seed); semua tersambung. $k_{\max}\in\{6,12,24\}$ discan — $p_L$ stabil,
derajat naik dengan $k_{\max}$ (seperti diharapkan). Klaim $=$ tiga syarat hampir-serentak pada sisi
LOKALITAS-chain; tak menyentuh emergensi-dimensi maupun tanda-metrik ($c$ dan signature by-construction).
