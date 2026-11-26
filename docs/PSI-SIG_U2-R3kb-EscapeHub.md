# U2/R3k-b — Escape-Metropolis vs lantai-hub: hub blok-4 adalah penyangga-dimensi (negatif-instruktif)

**Metodologi: CAEM — cabang komputasi (flip-Pachner-4D + Metropolis aksi-derajat).**
**Cabang-hasil: NEGATIF-INSTRUKTIF (temuan-fisis kuat).** Mekanisme-escape **berhasil** (menembus jebakan-greedy, eksponen $0{,}42\to0{,}32$), **tetapi** menyingkap bahwa hub tak-bisa-di-$O(1)$-kan tanpa meruntuhkan dimensi. Menjawab tiga butir-§7 sekaligus (Lorentzian-3D, Einstein+dimensi-serentak, konvergensi-aliran) dengan **vonis-arah**: bedah-Pachner-lokal bukan jalannya — CDT-terfoliasi adalah.

---

## 0. Utang & hipotesis

R3k menandai: pada blok-4 (`PentMeshP`, 4-manifold Pachner-lengkap ber-guard, $\chi{=}2$ terjaga), pertumbuhan split-murni menaikkan derajat-hub **linear-ish** ($N^{0{,}78}$–$0{,}84$); aliran hub-targeted greedy (`pachner_hub_flow`: 4-2/3-3/2-4 incident-hub) menekannya ke **sub-linear**. Hub tak-regular ini merusak pembacaan-dimensi (d_plateau turun $3{,}8\to2{,}4$ sesudah aliran-Ricci pada R3k). **Hipotesis R3k-b:** flip-Pachner-4D lanjutan dapat menekan hub $N^{1/3}\to O(1)$ → blok-4 berderajat-terbatas → dimensi-4 bersih tanpa artefak-hub.

## 1. Diagnosis: greedy TERJEBAK di local-minimum (bukan lantai-fundamental)

Reproduksi baseline (3-seed, $\chi{=}2$ & manifold terjaga sepanjang): split $N^{0{,}78}$, greedy-flow $N^{0{,}51}$ (batas-iterasi). Uji-penentu iterasi-panjang di $N{=}300$: hub **mendatar di $\approx47$** dan memantul $47$–$49$ selama $40.000$ iterasi — **local-minimum**, bukan tembok-topologis. Sebab: greedy hanya menerima gerak yang **menurunkan-ketat** max-hub tunggal, sehingga terjebak begitu tiap gerak-tunggal menaikkan-sementara.

## 2. Mekanisme R3k-b: escape-Metropolis aksi-derajat (born-digital)

Ganti greedy dengan **Metropolis $e^{-\beta\,\Delta S}$** pada aksi-konsentrasi $S=\sum_v \deg_v^2$, anneal $\beta$ naik. Kunci-implementasi: (a) **gerak-transaksional** (buffer add/rem → rollback-lokal saat tolak; diuji move+rollback = identitas eksak $f$-vektor, $\chi{=}2$); (b) **locus hub-tertarget** (top-$k$ hub) dengan gerak-**redistributif** 3-3/4-2 saja (bukan 2-4 pembuka-hub); (c) menerima gerak-naik-hub sementara → lolos local-min. Alternasi greedy+escape:

| $N$ | split | greedy-floor | greedy+escape (R3k-b) |
|----:|------:|-------------:|----------------------:|
| 120 | ~70 | 36,7 | **25** |
| 240 | 118 | 47 (mantul) | **28** |
| 480 | ~200 | 65,7 | **39** |

**Eksponen: split $N^{0{,}78}$ → greedy-floor $N^{0{,}42}$ → escape $N^{0{,}32}\approx N^{1/3}$.** Escape menembus jebakan-greedy di setiap $N$ (mis. $47\to28$ lalu turun-lanjut), $\chi{=}2$ & manifold terjaga sepanjang.

## 3. Vonis-penentu: hub $O(1)$ TAK-tercapai, dan menekan-hub MERUNTUHKAN dimensi

Dua temuan mematahkan hipotesis, keduanya kuat:

**(A) Lantai tetap sub-linear $N^{1/3}$, bukan $O(1)$.** Escape memperbaiki eksponen tapi tidak menghapus skala — hub tumbuh $N^{1/3}$ secara **struktural**. Bedah-Pachner-lokal (gerak menyentuh $O(1)$ simpleks/langkah) tak-cukup untuk melawan pertumbuhan-derajat global.

**(B) Menekan hub → $d_s$ KOLAPS (tradeoff terukur).** Sepanjang lintasan-penekanan, dimensi-spektral (KPM heat-trace, multi-seed) **turun bersama hub**:

| tahap | hub | $d_s$ ($N{=}240$) |
|:------|----:|-----:|
| split-murni | 118 | $4{,}09\pm0{,}08$ |
| sedang | 43 | $3{,}85\pm0{,}10$ |
| ditekan | 32 | $3{,}61\pm0{,}12$ |
| escape-floor | 28 | $2{,}92\pm0{,}89$ |

corr$(\text{hub},d_s)=\mathbf{+0{,}68}$ ($N{=}240$), $\mathbf{+0{,}95}$ ($N{=}120$) — **generik**. Di bawah hub$\approx30$, $d_s\to3$ dan variansnya meledak (pembaca-plateau kehilangan 4D). **Interpretasi:** pada blok-4 split-murni, pembacaan-4D **disangga-hub** — hub memberi pintasan small-world yang memalsukan dimensi-tinggi. Hapus hub, dan mesh tersingkap sebagai **fase branched-polymer/crumpled** ($d_s\to2$). Ini tanda-tangan-ruang-derajat dari patologi-crumpling EDT.

## 4. Nilai-ilmiah & arah

$$\boxed{\ \text{Hub blok-4 bukan cacat-yang-bisa-dibedah — ia penyangga-dimensi. Menekan }N^{1/3}\to O(1)\text{ meruntuhkan }d_s.\ }$$

- **Menjawab tiga butir-§7 dengan satu vonis-arah.** Utang "flip-Pachner-4D tekan hub" (butir Lorentzian-3D, Einstein+dimensi, konvergensi-aliran) **tertutup sebagai jalur-buntu**: bedah-Pachner-lokal pada blok-4 statik tak-bisa memberi 4D-berderajat-terbatas. Yang menyembuhkan crumpling **bukan** manipulasi-derajat lokal melainkan **kendala-kausal global** — persis yang sudah-terbukti di arc-CDT (U-CDT-3D/4D/isotropik: foliasi menekan crumpling CV $0{,}02$ vs $0{,}23$, dan $d_s\to4{,}25$ di $L{=}16$ **tanpa** membedah hub).
- **Menguatkan mengapa CDT-terfoliasi = jalur-benar #1.** R3k-b adalah bukti-kontras: blok-4 tak-terfoliasi punya 4D-hub-borne yang rapuh; blok-4-CDT punya 4D-geometrik yang kokoh. Ini memperjelas peta — uji-penentu $L{=}20$ (arc-CDT) tetap gerbang-#1, bukan bedah-hub.
- **Sumbangan-metodis reusable:** gerak-Pachner-transaksional + escape-Metropolis aksi-derajat (`metro`/`escape_flow`) — perkakas born-digital untuk optimasi-simplisial ber-$\chi$-terjaga, dipakai-ulang kapan pun butuh menembus jebakan-greedy.
- **Batas-jujur:** $N\le480$ ($N{=}480$ upper-bound, belum-konvergen-penuh); $d_s$ via KPM (varians naik di hub-rendah — bagian dari sinyal, bukan hanya noise); aksi $\sum\deg^2$ satu-pilihan (aksi-lain mungkin geser sweet-spot tapi tak-mengubah tradeoff-struktural). Papan-skor: #1 tetap 2 (memperkuat arah, tak-menaikkan level).

---

*Terhitung: `PentMeshP` Pachner-4D lengkap; baseline split vs greedy 3-seed $N{\in}\{80..600\}$; diagnosis local-min $N{=}300$ 40k-iters; gerak-transaksional (uji-identitas move+rollback); escape-Metropolis $S{=}\sum\deg^2$ anneal; lantai-gabungan $N{\in}\{120,240,480\}$; tradeoff $d_s$-hub (KPM multi-seed) $N{\in}\{120,240\}$. Figur: `tex/r3kb_hubflow.png`. Handoff: `r3kb_baseline/greedyfloor/combined/longrun/tradeoff*/ds.json`. Pendukung: R3k (`pachner_hub_flow`), arc-CDT (U-CDT-3D/4D/isotropik/Volume/Nbesar-L16).*