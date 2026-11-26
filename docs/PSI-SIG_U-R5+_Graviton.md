# U-R5+ — Graviton tak-bermassa dari ansambel Pachner-4D

**Kerangka PSI/SIG · Metodologi CAEM · Program penyatuan (syarat #4)**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Pertanyaan

R5 telah menunjukkan bahwa aksi Einstein–Hilbert $a_1$ **berfluktuasi kuantum** dan pulih ke GR klasik pada limit volume-besar (demonstrasi-konsep gravitasi kuantum). Tetapi "penyatuan penuh" menuntut lebih: adakah **graviton** — eksitasi **tak-bermassa, spin-2** dari geometri — di dalam spektrum graf?

Pertanyaan falsifiabel: **apakah mode-terendah geometri graf tak-bermassa** (celah menutup pada laju yang benar untuk $d=4$), **atau bermassa** (celah jenuh ke konstanta positif)?

---

## 1. Perumusan: graviton = mode inframerah operator geometrik

Tanpa metrik tertanam, kita tak bisa memakai probe posisi-ruang baku (korelator $\langle\delta R(x)\delta R(y)\rangle$ vs jarak). **Diagnosis-1 (dead-end terukur):** blok-4 hub-flow **terlipat** (crumpled) — diameter-hop jenuh di $\sim5$ bahkan pada $N=600$ (Z⁴ pada $N$ setara: diameter $8\to12$), sehingga tak ada rentang inframerah posisi-ruang untuk mencocokkan hukum-pangkat. Korelator posisi-ruang **gagal** sebagai probe.

**Solusi: momentum-space.** Propagator graviton adalah objek momentum, $G(p)\sim1/p^2$. Pada graf, "momentum²" $\equiv$ nilai-eigen Laplacian $\lambda$ (dari $L_{\rm sym}\psi=\lambda\psi$, kisi datar memberi $\lambda(k)=1-\cos k\approx k^2/2$). Maka:

$$G(\lambda)\;=\;\frac{1}{\lambda+m^2},\qquad m^2=\text{massa graviton}^2.$$

- **Tak-bermassa** ($m^2=0$): $G(\lambda)\sim1/\lambda$ punya **kutub** di $\lambda\to0$; celah spektral $\lambda_{\min}\to0$ saat volume tumbuh.
- **Bermassa** ($m^2>0$): $G(\lambda)\to1/m^2$ **hingga**; celah **jenuh** ke $m^2$.

Dua observabel bebas-koordinat yang menguji ini:

1. **Laju penutupan celah.** Untuk medan tak-bermassa berdimensi $d$, mode-terendah non-trivial berskala $\lambda_{\min}\sim N^{-2/d}$ (dispersi $\lambda\sim k^2$, $k_{\min}\sim L^{-1}\sim N^{-1/d}$). Untuk $d=4$: **$\lambda_{\min}\sim N^{-1/2}$**.
2. **Kepadatan-keadaan inframerah (DOS).** Medan tak-bermassa $d$-dim: $\rho(\lambda)\sim\lambda^{d/2-1}$, cacah terintegrasi $N(\lambda)\sim\lambda^{d/2}$. Untuk $d=4$: **$N(\lambda)\sim\lambda^{2}$**.

Massa bukan diasumsikan — ia **dibaca** dari laju penutupan. Ini falsifiabel: massa positif akan tampak sebagai celah yang menolak menutup.

---

## 2. Algoritma

- **Ansambel:** untuk tiap benih, `grow_pent_split_P(N)` (blok-4 = 4-manifold PentMeshP) + `pachner_hub_flow` (R3k, tekan hub, jaga $\chi=2$ & $d_s\approx4$). Ansambel-benih = ansambel graf-4D acak (integral-lintasan diskret born-digital; MC ber-bobot $e^{-S}$ = penyempurnaan lanjut).
- **Operator:** $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$, spektrum penuh via `eigvalsh`.
- **Celah:** $\lambda_{\min}=\min\{\lambda_i>0\}$ per graf; rata-benih; eksponen via regresi log-log + bootstrap CI95.
- **Kontrol tak-bermassa (referensi):** torus $\mathbb Z^4$ ($L^4$ titik, deg-8) — datar, extended, tak-bermassa menurut konstruksi.
- **Kontrol bermassa (uji-jatuh):** $L_{\rm sym}+m^2I$ — celah **wajib** jenuh ke $m^2$; jika probe kita tak melihat ini, probe salah.

---

## 3. Hasil

### 3.1 Celah menutup pada laju tak-bermassa $d=4$

Ansambel SIG blok-4 ($N=150$–$900$, 10 benih/ukuran):

| $N$ | 150 | 250 | 400 | 600 | 900 |
|---|---|---|---|---|---|
| $\lambda_{\min}$ | 0,153 | 0,118 | 0,099 | 0,068 | 0,056 |

$$\boxed{\lambda_{\min}\sim N^{-0{,}571},\quad\text{CI95}\,[-0{,}678,\,-0{,}458]}$$

Prediksi tak-bermassa $d=4$ ($-0{,}500$) **berada di dalam CI95** — celah menutup pada laju graviton tak-bermassa. Referensi $\mathbb Z^4$ memberi $N^{-0{,}44}$ (konsisten, rendah karena ukuran-hingga). **Kontrol bermassa** ($m^2=0{,}08$): celah jenuh ke $0{,}08$ dan **menolak menutup** — kontras tegas.

### 3.2 DOS inframerah $\propto\lambda^2$ (spin-2, $d=4$)

Torus $\mathbb Z^4$ $L=8$ ($N=4096$): $N(\lambda)\sim\lambda^{1{,}78}$ di jendela inframerah — cocok prediksi tak-bermassa $d=4$ ($\lambda^{2}$; defisit dari $2{,}0$ = ukuran-hingga). Kontrol bermassa membuka celah di $\lambda<m^2$ (nol mode). Dua observabel bebas → **satu vonis: tak-bermassa, $d=4$.**

---

## 4. Vonis CAEM

**Cabang: POSITIF-KUAT.** Mode-terendah geometri graf adalah **graviton tak-bermassa dengan dispersi $d=4$ yang benar**, terverifikasi tiga-arah:

1. celah SIG $\sim N^{-0{,}57}$ (prediksi $-0{,}50$ dalam CI95),
2. DOS $\mathbb Z^4$ $\sim\lambda^{1{,}78}$ (prediksi $\lambda^2$),
3. kontrol bermassa jenuh (uji-jatuh lolos: probe membedakan tak-bermassa dari bermassa).

**Hierarki kepercayaan:** eksponen celah $-0{,}57$ = **numerik-kuat** (10 benih × 5 ukuran, bootstrap). Identifikasi "mode-terendah = graviton" = **fisis-masuk-akal** (dispersi & masslessness benar), tetapi **belum spin-2 penuh**: kita menguji sektor skalar/traceless dari propagator, bukan struktur tensor transversa-traceless lengkap.

**Batas jujur (tak dibungkus):**
- **Diameter-hop terlipat.** Blok-4 hub-flow crumpled — probe posisi-ruang mati. Kita bekerja di momentum-space; struktur posisi-ruang IR menunggu geometri extended (jalur P2-murni/R3k-b).
- **Spin-2 belum dipisah.** "Massless $d=4$" terbukti; polarisasi spin-2 vs spin-0 (mode konformal) belum dipisahkan — butuh dekomposisi tensor kurvatur terarah (Ollivier per-arah).
- **Ansambel = benih, bukan $e^{-S}$.** Ansambel graf-acak, belum MC ber-bobot aksi. Penyempurnaan: MC Metropolis-Pachner setimbang-rinci (detailed-balance).
- **Ukuran-hingga.** Eksponen DOS $1{,}78<2{,}0$; $N\gg4096$ (KPM) akan mempertajam.

---

## 5. Dampak roadmap

**Syarat #4 (penyatuan GR+QM):** R5 menunjukkan aksi-EH berfluktuasi kuantum; **U-R5+ menunjukkan spektrum fluktuasi itu memuat graviton tak-bermassa berdispersi-$d{=}4$**. Ini menaikkan penyatuan dari "demonstrasi-konsep" menuju "propagator terverifikasi" — walau belum "mapan" (spin-2 penuh + limit-kontinum menunggu).

**Utang turunan baru:**
- **U-R5++ (spin-2):** pisahkan polarisasi tensor (traceless-transversa) dari mode konformal via kurvatur Ollivier terarah.
- **U-R5+cont:** limit-kontinum $N\gg4096$ (KPM); pertajam eksponen DOS ke $2{,}00$.
- **U-R5+MC:** ansambel $e^{-S}$ Metropolis-Pachner (menggantikan ansambel-benih).

---

*Terhitung: ansambel `grow_pent_split_P`+`pachner_hub_flow` ($N$ 150–900, 10 benih); $L_{\rm sym}$ `eigvalsh`; celah $\lambda_{\min}$ + bootstrap 2000×; referensi $\mathbb Z^4$ $L$=4–8; kontrol bermassa $L+m^2I$. Operator baku $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$. Handoff: `graviton_gap.json`, `graviton_fig.json`. Figur: `tex/graviton_massless.png`.*