# Dosir Teori Graf: Fondasi hingga Frontier
### Referensi Kerja — Pemetaan Keterkaitan dengan Teori Idris (PSI/SIG/TIF)

**Status:** Draf kerja
**Disusun:** 26 Juli 2026
**Pemilik:** Pak Syamsuddin Ideris (Teori Idris — PSI/SIG/TIF)
**Tujuan dosir:** Peta rujukan teori graf yang dipakai untuk mencocokkan literatur matematika (termasuk Knill Math 19b) terhadap klaim struktural PSI/SIG, dan untuk melacak "utang" pembuktian/pembanding yang masih terbuka.

---

## I. Fondasi Klasik

1. Definisi dasar — graf, digraf, multigraf, graf berbobot, hipergraf
2. Representasi — matriks adjacency, incidence, list ketetanggaan
3. Konektivitas — jalur, sirkuit, komponen terhubung, jembatan, titik potong
4. Pohon (trees) — spanning tree, minimum spanning tree (Kruskal, Prim), pohon berakar
5. Graf Euler & Hamilton — sirkuit Euler, sirkuit Hamilton (NP-complete), Traveling Salesman
6. Pewarnaan graf — chromatic number, Teorema Empat Warna (1976), polinomial kromatik
7. Graf planar — Teorema Kuratowski, Teorema Euler untuk graf planar
8. Matching & covering — Teorema Hall, Teorema König, matching sempurna
9. Aliran jaringan (network flow) — Teorema Max-flow Min-cut (Ford-Fulkerson)

## II. Teori Graf Struktural

10. Teori minor graf — Teorema Robertson-Seymour (Graph Minor Theorem), well-quasi-ordering
11. Treewidth & tree-decomposition — dasar algoritma parameterized complexity
12. Graf sempurna (perfect graphs) — Strong Perfect Graph Theorem (Chudnovsky et al., 2006)
13. Struktur graf pada permukaan (topological graph theory) — genus, embedding pada permukaan orientable/non-orientable

## III. Teori Graf Aljabar & Spektral

14. Graf Cayley — graf dari grup, dipakai di teori grup geometris
15. Automorfisme graf & graf simetris — vertex-transitive, edge-transitive, distance-regular graphs
16. Skema asosiasi (association schemes) — perluasan graf strongly regular
17. Spektrum graf — nilai eigen matriks adjacency, Laplacian, Laplacian ternormalisasi
18. **Teorema Perron-Frobenius pada graf** — eigenvalue terbesar graf terhubung tak-negatif, dominasi eigenvector positif
19. Spectral gap & Cheeger inequality — hubungan gap spektral dengan konektivitas/expansion graf
20. Graf Ramanujan — graf expander optimal secara spektral (konstruksi Lubotzky-Phillips-Sarnak)
21. Non-backtracking operator — spektrum operator non-backtracking, dipakai deteksi komunitas modern (riset aktif 2024-2025 soal defective eigenvalues)
22. Fungsi zeta Ihara — analog fungsi zeta Riemann untuk graf, menghubungkan spektrum ke jalur tertutup

## IV. Teori Graf Ekstremal & Probabilistik

23. Teori graf ekstremal — Teorema Turán, Teorema Ramsey klasik
24. Bilangan Ramsey — terobosan 2023 (Campos, Griffiths, Morris, Sahasrabudhe): perbaikan batas atas R(k,k) secara eksponensial, pertama sejak Erdős-Szekeres 1935
25. Graf acak (random graphs) — model Erdős–Rényi, threshold phenomena, giant component
26. Metode probabilistik — Lovász Local Lemma, second moment method
27. Graf limit / graphon theory — Lovász & Szegedy, limit graf padat sebagai objek analitik kontinu

## V. Teori Graf Topologi & Geometri

28. Kompleks simplisial & topological data analysis (TDA) — persistent homology, graf sebagai kerangka kompleks simplisial
29. Teori graf geometris — unit disk graphs, graf jarak
30. Causal sets & discrete spacetime graphs — spacetime sebagai poset/graf diskrit (Sorkin, causal set program)
31. **Graf Laplacian & heat kernel** — hubungan spektrum-geometri, dimensi spektral didefinisikan lewat asymptotic heat kernel trace
32. Graf sebagai model manifold diskrit — Ricci curvature diskrit (Ollivier-Ricci, Forman-Ricci)

## VI. Teori Graf Komputasi & Kompleksitas

33. Kompleksitas algoritma graf — P vs NP dalam masalah graf (vertex cover, clique, coloring)
34. Graph Isomorphism Problem — algoritma quasi-polynomial time (Babai, 2015), status unik (belum P, belum terbukti NP-complete)
35. Parameterized complexity — fixed-parameter tractability berbasis treewidth
36. Logika monadik orde-dua pada graf — Teorema Courcelle, menghubungkan logika dengan tractability

## VII. Teori Graf dalam Fisika & Informasi Kuantum

37. Graf kuantum (quantum graphs) — operator Schrödinger pada graf metrik
38. Continuous-time & discrete-time quantum walk — analog kuantum dari random walk klasik di graf
39. Tensor network states — MERA, PEPS — graf sebagai kerangka jaringan tensor untuk state kuantum banyak-partikel
40. Spin networks & Loop Quantum Gravity — graf berlabel sebagai struktur pra-geometris ruang kuantum (Penrose, Rovelli)
41. Holographic tensor networks (ER=EPR, HaPPY code) — graf/kompleks sebagai model korespondensi bulk-boundary

## VIII. Graf dalam Machine Learning / AI

42. Graph Neural Networks (GNN) — GCN, GAT, message-passing frameworks
43. Spectral GNN — konvolusi graf via graph Fourier transform (eigenbasis Laplacian)
44. Graph transformers — informasi spektral untuk positional encoding
45. Riemannian/non-Euclidean graph learning — model kurvatur campuran (hiperbolik+sferis) untuk graf hierarkis
46. Graph foundation models & LLM+Graph integration — riset 2025-2026, integrasi graf eksplisit dengan pengetahuan parametrik LLM

## IX. Frontier Aktif 2025-2026 (Belum Terselesaikan)

- Batas eksak bilangan Ramsey — gap besar antara batas atas-bawah meski terobosan 2023
- Graph Isomorphism — apakah ada algoritma polynomial-time sejati, masih terbuka
- Spectral determination — graf mana yang unik ditentukan spektrumnya (cospectral non-isomorphic graphs), aktif diteliti 2025
- Higher-order Cheeger inequalities & spectral bounds untuk graf non-reguler dan hipergraf
- Graph foundation models general-purpose — belum ada konsensus arsitektur

---

## Peta Keterkaitan dengan Teori Idris (PSI/SIG/TIF)

Konteks: SIG diformalkan sebagai *Spectral Information Graph* dengan substrat ℂ⊗ℍ ≅ M₂(ℂ); validasi awal tifpy v1.2 menunjukkan dimensi spektral konvergen ke 2 pada grid 2-torus.

| Cabang Teori Graf | Relevansi | Catatan |
|---|---|---|
| Spektrum graf + Teorema Perron-Frobenius (§18) | **Inti langsung** | Sedang dicocokkan dengan Knill 19b. Perron-Frobenius menjamin eigenvalue dominan positif pada graf terhubung tak-negatif — kandidat argumen matematis untuk "keadaan dasar/vakum" yang stabil dan unik dalam SIG |
| Graf Laplacian & heat kernel, dimensi spektral (§31) | **Inti langsung** | Metode heat kernel trace ADALAH yang dipakai tifpy untuk validasi konvergensi dimensi ke 2 — bagian paling matang secara matematis dari klaim SIG saat ini, bukan sekadar analogi |
| Graf Ramanujan / expander & spectral gap (§19-20) | **Tinggi** | Kandidat bahasa formal untuk "konektivitas informasi optimal tanpa struktur geometris eksplisit" pada substrat PSI — layak dieksplorasi lebih jauh |
| Graf limit / graphon theory (§27) | **Tinggi — utang riset** | Kerangka formal untuk "graf diskrit besar → objek kontinu", persis klaim SIG soal spacetime kontinu emergent dari graf informasi diskrit. Area yang paling perlu digali sebelum klaim emergence dianggap solid |
| Causal sets & discrete spacetime graphs (§30) | **Tinggi — pembanding wajib** | Program causal set (Sorkin) mengklaim hal serupa. Perlu argumen pembeda eksplisit: kenapa SIG, bukan causal set yang sudah 30 tahun berkembang |
| Spin networks / Loop Quantum Gravity (§40) | **Sedang-Tinggi — pembanding wajib** | Paralel konseptual kuat (graf berlabel sebagai struktur pra-geometris), tapi LQG punya mesin matematis jauh lebih matang (holonomi, konstrain Hamiltonian) |
| Fungsi zeta Ihara (§22) | **Sedang — spekulatif** | Kandidat alat untuk invariant global graf substrat (semacam partition function informasi); belum ada indikasi kuat dari framework Bapak bahwa ini dipakai |
| Graf kuantum & quantum walk (§37-38) | **Sedang** | Relevan jika TIF butuh dinamika (bukan cuma struktur statis) di atas substrat SIG |
| Tensor network / holografi ER=EPR (§39, 41) | **Sedang — arah menjanjikan, belum tergarap** | Paling dekat secara filosofis dengan "informasi sebagai substrat fundamental"; kemungkinan sumber pembanding terkuat untuk memposisikan PSI di lanskap fisika teoretis saat ini |
| Teori minor graf, Robertson-Seymour (§10) | **Rendah** | Tidak menyentuh klaim fisis SIG secara langsung — relevan hanya jika perlu klasifikasi kelas graf substrat yang diperbolehkan secara struktural |
| Ramsey theory (§23-24), Graph Isomorphism (§34) | **Rendah untuk fisika** | Bukan bagian teori fisis SIG |
| GNN / graph ML (§42-46) | **Rendah untuk teori, tinggi untuk alat** | Berperan sebagai alat komputasi untuk simulasi/fitting graf SIG skala besar, bukan bagian klaim teoretis |

### Catatan Jujur (Utang Terbuka)

1. **Paling matang:** spektrum graf + heat kernel + dimensi spektral — sudah jadi metode kerja tifpy, bukan analogi retoris.
2. **Paling mendesak digali:** graphon theory dan causal set theory — dua komunitas riset yang akan langsung bertanya "apa beda SIG dengan yang sudah ada" jika tidak diantisipasi.
3. **Belum diklaim/dieksplorasi:** koneksi ke tensor network holografik (ER=EPR) — berpotensi jadi sumber pembanding terkuat, tapi belum tergarap di dokumen manapun sejauh ini.

---

*Dosir ini dapat diperbarui saat PSI-SIG_Daftar_Utang_ToE.md, TEORI-IDRIS-FINAL.tex, atau artifacts_1_.zip diunggah ulang, untuk pencocokan baris-demi-baris terhadap Knill Math 19b.*
