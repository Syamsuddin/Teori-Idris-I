# Spesifikasi VPS untuk U-CDT-Nbesar — uji-penentu #1 ke level-3

**Dokumen infrastruktur · diturunkan dari amplop-sumber-daya TERUKUR (bukan tebakan)**

---

## 0. Ringkas — apa yang dibutuhkan

Menjalankan uji-penentu $L{=}20$ ($N{=}160$k simpul, ambang-baca-$d_s{=}4$ terkalibrasi) menuntut **RAM sebagai kendala-pengikat tunggal**. Semua yang lain (CPU, disk) kecil. Rekomendasi: **VPS dedicated-vCPU, 32 GB RAM, 4–8 vCPU, Linux.**

| | Minimum-viable | **Rekomendasi** | Nyaman (paralel/multi-benih) |
|---|---|---|---|
| RAM | 24 GB (ketat, risiko OOM saat konstruksi) | **32 GB** | 64 GB |
| vCPU | 2 dedicated | **4–8 dedicated** | 16 dedicated |
| Disk | 20 GB SSD | 40 GB SSD | 80 GB SSD |
| Contoh | — | **Hetzner CCX33** | Hetzner CCX43 |

---

## 1. Mengapa RAM = 32 GB (bukan 24)

**Pengukuran nyata** (peak RSS, bukan hanya `tracemalloc` yang menghitung alokasi-Python saja):

| $L$ | $N$ | $N_4$ | peak RSS terukur | MB/1000-pent |
|---|---|---|---|---|
| 8 | 4.096 | 98k | 0,56 GB | 5,66 |
| 10 | 10.000 | 240k | 1,28 GB | 5,32 |
| 12 | 20.736 | 498k | 2,59 GB | 5,21 |

Skala **linear**, konvergen ke ~5,2 MB/1000-pentachora (angka mengecil karena overhead-interpreter tetap teramortisasi). Ekstrapolasi ke ambang:

$$L{=}20:\quad N_4 = 24\cdot20^4 = 3{,}84\text{M pentachora} \;\Rightarrow\; \text{peak RSS} \approx 3840 \times 5{,}2 \approx \mathbf{20\ GB\ /\ rantai}$$

- **24 GB**: sisa ~4 GB di atas puncak-20 GB — **ketat**. Puncak terjadi saat konstruksi (daftar `pents` + kamus-insidensi hidup bersamaan); fragmentasi allocator bisa memicu OOM-kill. Viable tapi berisiko.
- **32 GB**: sisa ~12 GB — **aman dengan margin**. Pilihan bersih.
- **Dua lengan paralel (foliasi+kontrol) = 2×20 = 40 GB** → butuh 64 GB. Di 32 GB, jalankan lengan **berurutan** (skrip sudah checkpoint+resume per-lengan; hanya 2× waktu-dinding, bukan gagal).

Struktur data = `PentMeshP` (kamus-of-set Python: `t2p/tri2p/e2p/v2p/vadj`). Matriks-ketetanggaan sparse untuk baca-spektral hanya +58 MB; vektor-probe KPM +~123 MB — keduanya diabaikan terhadap 20 GB graf.

---

## 2. Mengapa CPU = dedicated, bukan burstable

- **Satu rantai-MC = satu utas** (Python murni, terikat-GIL). Waktu-dinding per-lengan diatur **kecepatan satu-core**, BUKAN jumlah-core. $\sim$97 µs/percobaan (terukur) × 60 flip/pent × $N_4$:
  $$L{=}20:\ 60 \times 3{,}84\text{M} \times 97\,\mu s \approx 6\text{ jam/lengan (satu-core cepat)} \to \sim6\text{–}10\text{ jam}\text{ (EPYC 2 GHz lebih lambat dari core Mac ukur)}$$
- **Core banyak menolong hanya untuk rantai-paralel** (lengan foliasi ∥ kontrol, atau multi-benih). 4–8 vCPU cukup: 2 lengan ∥ + baca-spektral (numpy/BLAS multi-utas) memakai sisa.
- **WAJIB dedicated vCPU.** Job memacu satu-core penuh 6–10 jam. Instance **burstable/shared** (AWS t-series, "shared vCPU") akan **di-throttle** setelah kredit-CPU habis → waktu-dinding meledak. Pilih tier **dedicated** (Hetzner CCX, DO CPU-Optimized/Premium, Linode Dedicated, AWS c/m-series, GCP n2/c2).
- **Tanpa GPU.** MC = CPU; baca-spektral = operasi-sparse CPU. GPU tak terpakai.

---

## 3. Disk, OS, jaringan

- **Disk: sepele.** Checkpoint = JSON skalar per-snapshot (kilobyte). 20 GB SSD (OS + env-Python + 5 file skrip) berlimpah. Tier apa pun cukup.
- **OS: Ubuntu 24.04 LTS** (atau Debian 12 / Rocky 9). x86-64 aman; ARM64 (Ampere/Graviton) juga jalan (Python murni + numpy/scipy punya wheel ARM) dan sering lebih murah.
- **Jaringan: sepele.** Hanya upload 5 file + download JSON hasil. Kuota-trafik VPS mana pun cukup.
- **Swap = sabuk-pengaman, bukan solusi.** Tambah swapfile 8–16 GB agar OOM-kill tak membunuh job di puncak sesaat. TAPI bila ia benar-benar men-swap kamus-graf (pola-akses acak), performa runtuh — swap mencegah-mati, bukan mempercepat.

---

## 4. Pilihan konkret (harga per Juli 2026 — verifikasi saat beli)

**Nilai-terbaik: Hetzner CCX33** — 8 vCPU dedicated AMD EPYC, 32 GB RAM, 240 GB NVMe, ~€0,22–0,25/jam (billing per-jam, hapus saat selesai), plafon ~€48/bulan. Cocok persis 32-GB. **Biaya uji-penentu satu-A/B (~12–20 jam berurutan): ~€3–5.**

| Provider | Tier | vCPU (dedicated) | RAM | Catatan |
|---|---|---|---|---|
| **Hetzner** | **CCX33** | 8 | 32 GB | pilihan-utama; ~€0,22/jam |
| Hetzner | CCX43 | 16 | 64 GB | untuk lengan-paralel / 2–3 benih; ~€0,44/jam |
| DigitalOcean | CPU-Optimized 32GB | 8 (dedicated) | 32 GB | premium; global |
| Linode/Akamai | Dedicated 32GB | 8 | 32 GB | — |
| Vultr | Optimized Cloud 32GB | 8 (dedicated) | 32 GB | — |
| AWS | c7i.2xlarge / m7i.2xlarge | 8 | 16/32 GB | spot lebih murah; hindari t-series |
| GCP | n2-standard-8 | 8 | 32 GB | — |

Billing per-jam Hetzner ideal untuk job-batch: nyalakan, jalankan ~12–20 jam, hapus. **Bukan** komitmen bulanan.

---

## 5. Langkah provisi (turnkey)

1. Sewa VPS (mis. Hetzner CCX33, Ubuntu 24.04).
2. `sudo apt update && sudo apt install -y python3 python3-pip tmux` (atau miniconda).
3. `pip install numpy scipy` — satu-satunya dependensi (modul tifpy butuh numpy + scipy.sparse).
4. Tambah swap sabuk-pengaman: `sudo fallocate -l 16G /swap && sudo mkswap /swap && sudo swapon /swap`.
5. Upload 5 file: `tifpy_generative.py`, `tifpy_spectral.py`, `tifpy_simplicial.py`, `tifpy_kuhn.py`, `run_ucdt_nbesar.py`.
6. Jalankan dalam `tmux` (agar tahan putus-SSH, job 12–20 jam):
   ```
   tmux new -s ucdt
   python3 run_ucdt_nbesar.py --Ls 20 --flips_per 60 --snapshots 3 --arms fol,con --out handoff/ucdt_nbesar
   ```
   (`Ctrl-b d` untuk detach; `tmux attach -t ucdt` untuk cek). Skrip checkpoint per-lengan → aman-interupsi, tinggal rerun untuk lanjut.
7. Ambil `handoff/ucdt_nbesar_combined.json`, analisis lokal (bandingkan $d_s$-plateau foliasi vs kontrol).

**Alternatif hemat-waktu (butuh 64 GB):** `--Ls 20 --arms fol,con` dengan dua proses paralel, atau CCX43 untuk 2–3 benih sekaligus (robustness).

---

## 6. Kriteria-baca (falsifiabilitas)

Job menghasilkan vonis dua-arah tegas di $L{=}20$:
- **$d_s$-foliasi $\to 4$ & kontrol $\not\to 4$** ⟹ **#1 naik ke level-3** (ruang-waktu-4D dinamik terbaca).
- **$d_s$-foliasi $\not\to 4$** ⟹ **falsifikasi** — kegagalan sejati, bukan lagi batas-skala.

---

*Angka amplop: peak RSS 5,2 MB/1000-pentachora (terukur $L{=}8,10,12$ subprocess terisolasi), ~97 µs/percobaan, $N_4{=}24L^4$. Skrip: `run_ucdt_nbesar.py` (artifact). Harga VPS: Hetzner CCX33 8vCPU/32GB ~€0,22–0,25/jam per listing Juli 2026 (sumber pihak-ketiga bervariasi €48–138/bulan; verifikasi di vendor saat beli).*