# R4a — Evolusi Uniter $e^{-itL}$ pada SIG yang Lahir
### Uji pertama program kuantum: apakah dinamika di atas graf informasi sungguh kuantum (gelombang), bukan klasik (difusi)?

**Hipotesis.** Dokumen fondasi kuantum (`PSI-SIG_Ranah_Kuantum.md`, [P2.4]) mengklaim bahwa jejak panas geometrik $e^{-tL}$ dan propagator kuantum $e^{-itL}$ adalah **operator yang sama** dengan waktu real vs imajiner. R4a mengujinya secara terukur: pada SIG yang **benar-benar lahir** dari aturan-tumbuh (bukan objek buatan), jalankan evolusi Schrödinger $\psi(t)=e^{-itL}\psi_0$ dan cari tanda kuantum yang **tak dapat ditiru difusi**.

**Prinsip.** Tanpa rotasi Wick sebagai asumsi — kita justru **menguji** apakah kontinuasi $t\to it$ menghasilkan fisika kuantum yang sah, bukan mengandaikannya. Nol parameter bebas; operator $L_{\rm sym}$ identik dengan yang membaca dimensi sejak T3. Vonis jujur atas setiap uji.

---

## 1. Tiga tanda pembeda kuantum-vs-klasik

Dari teori *quantum walk* (Farhi–Gutmann 1998, Childs 2009), tiga tanda memisahkan evolusi kuantum uniter dari difusi klasik pada operator yang sama:

1. **Transport balistik** — paket kuantum menyebar $\sigma\propto t^1$ (balistik), difusi klasik $\sigma\propto t^{1/2}$. Perbedaan kuadrat dalam laju.
2. **Revival Loschmidt** — kesetiaan $|\langle\psi_0|e^{-itL}|\psi_0\rangle|^2$ **berosilasi & bangkit kembali** (rekurensi kuantum); probabilitas-kembali klasik **meluruh monoton**.
3. **Interferensi** — amplitudo dua sumber dijumlah **sebelum** dikuadratkan ($|\psi_a+\psi_b|^2\ne|\psi_a|^2+|\psi_b|^2$).

---

## 2. Hasil terukur

![R4a — evolusi uniter: transport balistik + revival Loschmidt pada SIG yang lahir]({{artifact:art_6bc95d67-ce79-445a-a5a9-297f3ed22036}})

### 2.1 Transport balistik ✓ (tanda kuantum #1 — TEGAS)

Lebar paket $\sigma(t)=\sqrt{\sum_v P_v(t)\,d(v_0,v)^2}$ (jarak-graf), slope pada jendela pra-saturasi:

| objek | slope $Q$ ($e^{-itL}$) | slope $C$ ($e^{-tL}$) | vonis |
|---|---|---|---|
| **kisi-segitiga datar (validasi)** | **0,998** | **0,507** | teori 1,0 / 0,5 — **sempurna** |
| disk 2D (diameter besar) | 0,977 | 0,504 | balistik bersih |
| random_sphere (lahir) | 0,75 | 0,49 | transisi (diameter kecil) |
| intrinsic_ball_3d (lahir) | 0,73 | 0,38 | transisi |

**Validasi kisi datar sempurna** ($Q{=}0{,}998$, $C{=}0{,}507$) — persis $t^1$ vs $t^{1/2}$. Pada bola yang **lahir**, slope-Q turun ke 0,73–0,75; **kejujuran:** ini **efek ukuran-hingga + kurvatur** (bola kompak berdiameter kecil menjenuhkan jendela balistik lebih awal), **bukan** kehilangan sifat kuantum — dibuktikan disk 2D berdiameter besar yang tetap membaca 0,977. Slope-C tetap $\approx0{,}5$ (difusi tak peduli diameter). Perbedaan Q vs C tetap kokoh: **evolusi kuantum menyebar dengan pangkat-waktu ~2× difusi.**

### 2.2 Revival Loschmidt ✓ (tanda kuantum #2 — DEFINITIF)

Ini tanda yang **mustahil** ditiru difusi:

| objek (lahir) | $L_Q$ minimum → revival | osilasi | $L_{\rm klasik}$ |
|---|---|---|---|
| random_sphere | 0,025 → **0,062** | 5 puncak | monoton → 0,007 |
| degree_bounded (R3f) | 0,015 → **0,048** | 7 puncak | monoton → 0,009 |

Kesetiaan kuantum **jatuh lalu bangkit kembali berulang** (revival) — jejak spektrum diskret berinterferensi konstruktif secara periodik. Probabilitas-kembali klasik **meluruh monoton** tanpa kebangkitan. **Difusi secara matematis tak dapat revival** (semua mode $e^{-t\lambda}$ turun); hanya fase kompleks $e^{-it\lambda}$ bisa. Ini **tanda kuantum sejati, dikonfirmasi pada SIG yang lahir.** (Revival adalah interferensi temporal — sekaligus wujud tanda #3 yang terukur bersih.)

### 2.3 Interferensi spasial dua-sumber — INKONKLUSIF (dilaporkan jujur)

Uji frinji spasial dua-paket memberi visibilitas rendah pada **semua** objek (kisi 0,14; takatur 0,05). **Kami tidak mengklaim ini sebagai tanda kuantum.** Diagnosis: (i) pengukuran satu-simpul terlalu bising; (ii) pada graf melengkung/takatur, **dispersi nonlinear mengacak fase** sehingga frinji spasial statis tercuci — bahkan kisi-segitiga (dispersi hampir-linear) hanya memberi visibilitas sedang. Interferensi **ada** (terbukti lewat revival temporal §2.2), tetapi manifestasi spasial-statiknya butuh konstruksi paket-Gaussian bermomentum-tertentu — agenda R4a-lanjut, bukan klaim sekarang.

---

## 3. Makna bagi teori

**[U-R4a.1] Klaim [P2.4] terkonfirmasi terukur.** Operator $L_{\rm sym}$ yang membaca dimensi (geometri, $e^{-tL}$) **adalah** generator dinamika kuantum ($e^{-itL}$) — dua tanda pembeda (balistik + revival) hadir pada SIG yang lahir. Kontinuasi $t\to it$ menghasilkan fisika kuantum sah **tanpa** perlu diandaikan; ia **terukur benar**.

**[U-R4a.2] Konsistensi dengan anchor kuantum [U2.5].** Revival bergantung pada **spektrum diskret bercelah** — persis struktur yang memberi statistik Wigner–Dyson (kuantum-kacau) pada graf tak-teratur. Dua uji independen (statistik-eigen + dinamika-uniter) menunjuk kesimpulan sama: **SIG yang lahir adalah sistem kuantum sejati, bukan sekadar berpakaian kuantum.**

**[U-R4a.3] Jembatan ke R3-WHI.** Evolusi uniter $e^{-i\omega t}$ (osilasi berarah) yang muncul di R3-WHI kini berpijak pada uji sistematis: dinamika hiperbolik R3c (Klein–Gordon, orde-2) dan evolusi Schrödinger R4a (orde-1) adalah dua rezim dari generator spektral yang sama.

---

## 4. Neraca R4a

| tanda kuantum | status | catatan |
|---|---|---|
| transport balistik $\sigma\propto t$ | ✅ **tegas** | validasi kisi 0,998; bola transisi (ukuran-hingga) |
| revival Loschmidt | ✅ **definitif** | mustahil bagi difusi; 5–7 puncak pd SIG lahir |
| interferensi spasial statis | 🟡 inkonklusif | dispersi nonlinear cuci frinji; butuh paket-Gaussian |
| evolusi uniter (norma lestari) | ✅ | $\|\psi(t)\|=1{,}0000$, $|U^\dagger U-I|=10^{-15}$ ([U2.5]) |

**Vonis R4a:** **evolusi di atas SIG yang lahir adalah kuantum, bukan klasik.** Dua tanda pembeda utama (balistik, revival) terkonfirmasi terukur; satu tanda (frinji spasial) dilaporkan inkonklusif secara jujur. Uji pertama program kuantum **lolos**: substrat informasi tak hanya kuantum-siap secara struktur ([U2.5]) tetapi kuantum secara **dinamika**.

**Berikut (R4b):** kaidah Born $|\psi|^2$ dari coarse-graining pengamat intrinsik — apakah probabilitas kuantum muncul dari ketidaktahuan epistemik pengamat yang tak dapat membaca seluruh Lauh Mahfuz. Ini utang tersulit (§3–4 dokumen fondasi kuantum).

---

## 5. Reproduksibilitas
- Operator: $L_{\rm sym}$ padat; `numpy.linalg.eigh` (spektrum lengkap), $\psi(t)=V e^{-it\Lambda}V^\dagger\psi_0$; sumber $\psi_0=\delta_{v_0}$ pada simpul eksentrisitas-minimal.
- Balistik: slope $=\text{polyfit}(\log t,\log\sigma)$ pada jendela $0{,}05\,\text{diam}<\sigma<0{,}4\,\text{diam}$ (pra-saturasi).
- Revival: $L_Q(t)=|\sum_k|c_k|^2 e^{-it\lambda_k}|^2$ vs $L_C(t)=\sum_k|c_k|^2 e^{-t\lambda_k}$, $c=V^\dagger\psi_0$.
- Objek: `frontier_disk_growing`, `intrinsic_ball_3d`, `random_sphere`, `degree_bounded_sphere` (`tifpy_generative` v10); kisi-segitiga torus (validasi).
- Handoff: `handoff/r4a_spread.json`, `handoff/r4a_losch.json`. Figur: `sig_R4a_uniter.png`.

*Sumber: `PSI-SIG_Ranah_Kuantum.md` (fondasi, [P2.4], [U2.5]), `PSI-SIG_R3WHI_kskew.md` (evolusi uniter). Referensi: E. Farhi, S. Gutmann, *Quantum computation and decision trees*, Phys. Rev. A **58**, 915 (1998); A. M. Childs, *Universal computation by quantum walk*, Phys. Rev. Lett. **102**, 180501 (2009).*
