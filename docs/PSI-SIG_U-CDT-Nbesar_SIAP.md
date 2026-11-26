# U-CDT-Nbesar — Persiapan uji-penentu #1 → level-3 (SIAP-KIRIM)

**Kerangka PSI/SIG · Metodologi CAEM · Gate-tunggal ruang-waktu 4D ke level-3**
*Prinsip: falsifiabilitas di atas keindahan · tanpa asumsi ad-hoc · tanpa rotasi Wick*

---

## 0. Status: SIAP, menunggu remote-compute

U-CDT-isotropik-dinamik menyisakan **satu gate tunggal, murni-skala**: jalankan ensembel-CDT-4D kubik-dinamik pada volume $\ge$ ambang-baca-$d_s{=}4$ terkalibrasi. Sesi ini **menyiapkan job itu sepenuhnya** — skrip skalabel, amplop-sumber-daya terukur, validasi-korektness — dan menemukan bahwa **ambang tepat melampaui RAM lokal**, sehingga uji-penentu memerlukan remote-compute.

---

## 1. Hipotesis falsifiabel

Pada $N_{\rm vertex}\ge160{.}000$ ($L{=}20$), lengan **foliasi** membaca $d_s\to4$ sementara **kontrol** tidak.

**Kondisi-gagal eksplisit:** jika $d_s$-foliasi **tidak** naik menuju 4 di $L{=}20$ (di atas ambang-baca-terkalibrasi torus Kuhn), maka **#1 GAGAL naik ke level-3** — bukan lagi bisa-dikaitkan ke batas-skala. Ini uji jatuh sejati.

---

## 2. Amplop sumber-daya (TERUKUR, bukan tebakan)

Skala terukur: $N_4 = 24\,L^4$, memori $4{,}9$ MB/1000-pentachora (linear), $\sim$97 µs/percobaan.

| $L$ | $N{=}L^4$ | $N_4$ | RAM | wall (60 flip/pent, 2 lengan) | lokal 16 GiB? |
|---|---|---|---|---|---|
| 8 | 4.096 | 98k | 0,5 GB | ~24 min | ✓ (tervalidasi: 12 min/lengan) |
| 10 | 10.000 | 240k | 1,2 GB | ~46 min | ✓ |
| 12 | 20.736 | 498k | 2,4 GB | ~1,6 jam | ✓ |
| 14 | 38.416 | 922k | 4,5 GB | ~3 jam | ✓ **plafon lokal** |
| 16 | 65.536 | 1,57M | 7,7 GB | ~5 jam | ketat |
| **20** | **160.000** | **3,84M** | **18,8 GB** | **~12 jam** | **✗ BUTUH REMOTE** |

**Ambang-baca-$d_s{=}4$ terkalibrasi** (U-CDT-Volume, torus Kuhn statik): $N_{\rm vertex}\sim160$k $= L{=}20$. Mesin lokal (16 GiB, ~0 bebas) **tak muat** — perlu host $\ge24$ GiB RAM.

---

## 3. Yang sudah divalidasi lokal

- **Skrip skalabel** `run_ucdt_nbesar.py`: mesin MC `mc_cdt4_scalable` dengan penyegaran-kandidat **proporsional** ($\text{refresh}{=}N_4/8$) → biaya-scan **linear** dlm $N_4$ (bukan kuadratik). Interval-refresh besar **tak merusak fisika** (CV stabil 0,019→0,007 di refresh 256→4000). Checkpoint per-lengan + **resume** otomatis.
- **L=8 (N₄≈98k) tervalidasi** — foliasi $d_s{=}6{,}48$ CV$=0{,}007$; kontrol $d_s{=}6{,}56$ CV$=0{,}226$ (**32× pisah**), waktu 12 min/lengan (cocok amplop).
- **Crumpling-cure robust lintas 4 volume** ($L{=}4,5,6,8$; $N{=}256$–$4096$): foliasi CV$\sim$0,02 vs kontrol $\sim$0,23. $d_s$ ter-pin $\sim$2,3–6,5 (over-read ukuran-hingga, seperti diprediksi kalibrasi — $L{\le}8$ jauh di bawah ambang).

---

## 4. Cara menjalankan (saat remote tersedia)

```
# uji-penentu (butuh >=24 GiB RAM):
python run_ucdt_nbesar.py --Ls 16,20 --flips_per 60 --snapshots 3 --out handoff/ucdt_nbesar

# tren-parsial lokal (plafon L=14):
python run_ucdt_nbesar.py --Ls 8,10,12,14 --flips_per 60 --out handoff/ucdt_nbesar
```
Output: `handoff/ucdt_nbesar_L{L}_{fol,con}.json` per-lengan + `_combined.json`. Tiap lengan: snapshot-ekuilibrasi ($d_s$, CV, deg_max, accept, manifold) untuk cek-konvergensi. Resume aman: rerun melewati lengan yang sudah-ada.

**Baca-hasil:** bandingkan $d_s$-plateau foliasi-vs-kontrol di $L{=}20$. Foliasi$\to$4 & kontrol$\not\to$4 ⟹ **#1 naik ke level-3**. Foliasi $\not\to$4 ⟹ **falsifikasi** (bukan batas-skala lagi).

---

## 5. Dampak roadmap — syarat #1

**#1 tetap 2++.** Gate ke level-3 kini **terkemas sebagai job tunggal siap-kirim** dengan kriteria-jatuh eksplisit. Tak ada pekerjaan-konseptual tersisa; hanya menunggu host $\ge24$ GiB. Ini status paling-maju yang bisa dicapai lokal.

---

*Terhitung: `run_ucdt_nbesar.py` (artifact) — `mc_cdt4_scalable` (refresh proporsional linear), `ds_plateau_kpm`, checkpoint+resume; amplop dari pengukuran $N_4{=}24L^4$ + 4,9 MB/1k-pent + 97 µs/att; validasi L=8 (12 min/lengan) + tangga CV $L{=}4,5,6,8$. Figur: `tex/ucdt_nbesar_prep.png`. Handoff: `ucdt_nbesar_combined.json`.*