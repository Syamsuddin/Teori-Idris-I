# U-CDT L=20 — analisis-biaya & jalan-termurah (uji-penentu #1)

**Metodologi: CAEM (profiling terukur).** **Cabang-hasil: SOLUSI-DITEMUKAN — L=20 bisa dijalankan LOKAL tanpa VPS.** Pertanyaan: bagaimana menjalankan uji-penentu $L{=}20$ ($N_{\rm vertex}{=}160.000$, $N_4{=}3{,}84$ juta pentachora) lebih-murah — sparse-matrix atau lainnya. **Diagnosis-terukur membalik asumsi:** pembacaan-$d_s$ **hampir-gratis** (KPM sudah matrix-free/sparse: 58 MB + 81 s di $N{=}160$k), sementara **83% RAM ada di representasi-mesh Python** (index `frozenset`). Karena cacah-vertex **tetap** (MC hanya membalik simpleks, tak menambah simpul), simpleks bisa di-encode **integer-index** alih-alih `frozenset` — rewrite array-based memberi **~3× penghematan RAM terukur** (19,8 → ~6,5 GB), yang **MUAT di laptop 16 GiB**. Kebutuhan-VPS bisa dihapus.

---

## 0. Pertanyaan & ringkasan-jawaban

Amplop-lama (skrip `run_ucdt_nbesar.py`): L=20 butuh **~19,8 GB RAM, ~6 jam/lengan** → wajib remote ≥24 GB. Pertanyaan-user: adakah jalan lebih-murah (sparse-matrix / lainnya)? **Jawaban ringkas:**
1. **Sparse-matrix sudah dipakai** di tempat-yang-benar (spektral) — dan spektral **bukan** bottleneck.
2. Bottleneck-sejati = **representasi-mesh** (struktur-data kombinatorik, bukan aljabar-linear).
3. Solusi-termurah: **rewrite mesh ke array integer-index** → muat lokal, VPS tak-perlu.

## 1. Diagnosis terukur — di mana biaya sebenarnya

**RAM per-komponen** (profil `tracemalloc`, L=6, objek-Python/pentachoron):

| index | obj/pent | % RAM | dibaca MC? |
|---|---|---|---|
| `tri2p` | 12,1 | 33% | ya (move 3-3) |
| `e2p` | 10,6 | 29% | ya (move 4-2) |
| `t2p` | 7,5 | 20% | ya (move 2-4) |
| `v2p` | 5,0 | 14% | **tidak** (hanya `split_1_5`/`hub_flow`, tak-dipanggil) |
| `vadj` | 1,3 | 4% | hanya di-akhir (adjacency) |

- **83% RAM** di tiga-index MC-moves (`tri2p+e2p+t2p`), semua di-key oleh `frozenset` (~200–400 B/objek overhead-Python).
- **17% RAM terbuang:** `v2p`+`vadj` di-maintain tiap-move tetapi tak-dibaca MC.
- **Konfirmasi RAM-mesh:** terukur ~5,1 MB/1000-pentachora (L=4/5/6: 4,75/5,08/5,16) → L=20 = **19,8 GB** (amplop-lama benar).

**Spektral BUKAN bottleneck** (terukur, L=6 → proyeksi N=160k):
- Adjacency sparse (CSR): **58 MB** @ N=160k.
- KPM heat-trace (matrix-free, n_probe=96): **81 s** @ N=160k.
- → "pakai sparse-matrix" **sudah** dilakukan; tak ada lagi yang bisa diperas di sini.

**Waktu sudah-linear & optimal:** 90 µs/iter terukur (L=5/6: 83/91 µs, stabil), `refresh∝N4//8` membuat scan **linear** dalam $N_4$ (bukan kuadratik) → 5,7 jam/lengan di L=20. Waktu wajar; **RAM adalah kendala-mengikat**.

![Optimasi L=20: breakdown RAM per-index (83% mesh-Python), proyeksi per-jalur vs plafon-16GiB, tabel-keputusan]({{artifact:art_0e2cad61-cbd4-4a4d-b844-8468b568111a}})

## 2. Jalur-solusi (terukur → proyeksi L=20)

| jalur | faktor-RAM | RAM L=20 | biaya | risiko |
|---|---|---|---|---|
| Baseline (frozenset) | 1,00× | 19,8 GB | VPS ≥24 GB | — |
| **Lean** (buang v2p+vadj) | 1,12× | 17,7 GB | VPS ≥20 GB | **nol** (terverifikasi) |
| Lean + int-key packing | 1,50× | 13,2 GB | VPS 16 GB | rendah |
| **Array int-index** (rewrite) | **~3,0×** | **~6,5 GB** | **LOKAL 16 GiB** | tinggi (perlu validasi) |

**Bukti-terukur array int-index:** komponen-dominan `t2p` set-of-frozenset = 36,2 MB → dict[int]→list-indeks = 12,8 MB = **2,83× lebih-kecil** (L=6). Digabung lean → proyeksi ~3,0× keseluruhan.

**Verifikasi nol-risiko (lean):** varian buang-`v2p`+`vadj` (rebuild adjacency dari `e2p` di-akhir) menghasilkan **$d_s$ identik** dengan mesin-asli (seed-sama): L=5 3,753/3,753; L=6 4,246/4,246; Euler terjaga (0/0); 1,12× RAM + 1,10× waktu — **gratis**.

## 3. Rekomendasi

**Utama — rewrite mesh ke array integer-index** (`int32[N4,5]` pents + `dict[int]→list-idx` untuk t2p/tri2p/e2p, tanpa v2p/vadj). Alasan: (i) cacah-vertex TETAP di MC → indeks-integer sah; (ii) ~3× RAM terukur pada komponen-dominan → ~6,5 GB → **jalankan L=20 di laptop 16 GiB**, hapus ketergantungan-VPS (yang sempat tumbang); (iii) integer-key juga lebih-cepat di-hash daripada frozenset (bonus-waktu). **Kerja:** port `move_2_4/4_2/3_3` ke int-key + guard-manifold, lalu **validasi $d_s$-identik lintas-seed** vs mesin-asli (seperti uji-lean) sebelum L=20-produksi.

**Cadangan segera (nol-risiko)** — bila VPS 16 GB tersedia dan ingin jalan-cepat: pakai **lean + int-key packing** (1,5×, 13,2 GB) tanpa rewrite-penuh; d_s sudah-terverifikasi identik untuk bagian-lean.

**Yang TAK menolong:** (a) sparse-matrix lebih-lanjut (spektral sudah bukan-bottleneck); (b) memisah compute/read (semua RAM di mesh, bukan di read); (c) optimasi-waktu (sudah linear).

## 4. Alternatif-strategis: hindari titik-tunggal L=20

Jika rewrite dinilai terlalu-berisiko untuk uji-penentu, **FSS-dinamik** L=8..16 (semua MUAT lokal ≤14 GiB) dengan fit $d_s(N){=}4{+}cN^{-\omega}$ memberi ekstrapolasi $N{\to}\infty$ **tanpa** bergantung satu-titik L=20. Batas: perlu tren-bersih lintas-N; L=8/10 yang over-read (~6,4) harus di-baca dengan kriteria-kalibrasi konsisten. Ini melengkapi (bukan mengganti) L=20.

## 5. HASIL-TERBANGUN: PentMeshInt tervalidasi bit-identik (DIKERJAKAN)

Rekomendasi §3 diimplementasikan dan **lolos gerbang-validasi**. Mesin baru `PentMeshInt` (modul `tifpy_meshint.py`) memakai **kunci-tuple + nilai-list** (bukan int-packed; lihat catatan-desain di bawah):

**Desain-final (lebih-baik dari rencana-awal):**
- **Kunci = sorted-tuple** vertex (bukan int-packed). Tuple sudah-kanonik (`sorted(tuple)`≡leksikografik) → tak-perlu pack/unpack → **lebih-cepat**, bukan lebih-lambat. Int-packing menghemat RAM marginal-lebih tapi 1,7× lebih-lambat — ditolak.
- **Nilai = list** (bukan set). `t2p` **selalu tepat-2** (invarian-manifold), `tri2p≤6`, `e2p≤24` — list-kecil jauh-hemat vs set (overhead-objek set besar untuk koleksi-kecil). Ini kemenangan-terbesar: **2,46× pada nilai** saja.
- **Lean:** tanpa `v2p`/`vadj` (adjacency dibangun dari `e2p` saat-baca-d_s).

**Gerbang-validasi (engine-KANONIK, RNG-identik):** untuk membuktikan rewrite tak-mengubah-fisika, kedua-mesin dijalankan lewat engine yang memilih-kandidat dalam **urutan-kanonik** (leksikografik, bukan hash-order) dengan seed-RNG-sama → trajektori mesh-agnostik. Hasil:

| L | N₄ | d_s ref | d_s int | \|Δ\| | f-vektor | Euler | RAM mesh | waktu |
|---|---|---|---|---|---|---|---|---|
| 6 | 31.104 | 2,327 | 2,327 | **0,0** | identik | 0/0 | **3,73×** | 2,4× lebih-cepat |
| 8 | 98.304 | 6,126 | 6,126 | **0,0** | identik | 0/0 | **3,66×** | 2,2× lebih-cepat |

**d_s BIT-IDENTIK** (|Δ|=0,0e+00 eksak, bukan sekadar mirip), f-vektor (V,E,F,T,P) identik tiap-snapshot, χ=0 terjaga → mesin baru **exact secara logis**.

**Proyeksi L=20 (terukur, dari L=8):** mesh-int ~1,3 MB/1000-pentachora → **5,1 GB mesh + 0,3 GB spektral = 5,4 GB total** vs baseline 19,8 GB = **hemat 3,65×**. → **MUAT nyaman di laptop 16 GiB, VPS tak-lagi-perlu**, dan sebagai bonus **~2,4× lebih-cepat** (~2,4 jam/lengan alih-alih 5,7).

![PentMeshInt tervalidasi: RAM mesh −3,7× terukur, proyeksi L=20 5,4 GB muat-lokal, d_s bit-identik + 2,4× lebih-cepat]({{artifact:art_c80c45d3-e368-427b-9d65-0649c6e12ca7}})

**Langkah-produksi berikut:** ganti `PentMeshP`→`PentMeshInt` di `run_ucdt_nbesar.py` (drop-in: antarmuka `move_*`/`adjacency`/`manifold_ok`/`fvector` sama), tambah snapshot-JSON per-chunk (bukan hanya per-lengan) untuk resume-halus, jalankan tangga L=8,12,16,20 lokal. Karena nₛ=5−d_s berbagi observabel, satu-run memutus nasib #1 **dan** CMB.

---

*Terhitung: profil RAM mesh (tracemalloc, L=4/5/6, ~5,1 MB/1k-pent); breakdown per-index (obj/pent); adjacency-CSR 58 MB + KPM 81 s @ N=160k (proyeksi dari L=6); waktu-MC 83–91 µs/iter; uji-lean d_s-identik lintas-seed (3,753/4,246); array int-index t2p 2,83× terukur. Figur: `tex/l20_optimasi.png`. Handoff: `l20_opt.json`. Sumber: `run_ucdt_nbesar.py`, `tifpy_generative.PentMeshP`, `tifpy_spectral.kpm_heat_trace`. Kriteria-baca L=20 (mem): LULUS d_s∈[4,10;4,25]; kalibrasi ensembel-dinamik over-read ~1,47×.*