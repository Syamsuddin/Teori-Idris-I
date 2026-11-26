## DEG1a (rerata terbatas) -- identitas cacah

Tiap node r memilih <= k_max leluhur => |E| <= N*k_max => rerata-derajat = 2|E|/N <= 2*k_max,
unconditional, untuk SEMUA aturan pilih-k. (Sama akar dgn T1a: identitas cacah murni.) QED.

## DEG1b (lantai-log utk aturan tanpa-cap-keluar) -- teorema-impor EVT

Setup: derajat-keluar D_j = #{r>j : r memilih j}. Di bulk (jauh dari batas kotak/waktu), pemilihan
r atas k_max leluhur-terdekat-tau adalah fungsi konfigurasi-lokal Poisson => D_j ~ jumlah kejadian
lokal dgn mean E[D_j] ~ k_max dan ekor sub-eksponensial (Poisson-like: P(D>t) <= exp(-c*t) utk t
besar; ini DIVERIFIKASI numerik via CCDF, bukan diasumsikan).

Teorema-impor (extreme value, maksimum variabel ekor-eksponensial): untuk N variabel dgn ekor
P(D>t) ~ exp(-t/b), max_j D_j = b*ln N * (1+o(1)) hampir-pasti; untuk Poisson murni max ~
ln N/ln ln N. KONSEKUENSI: maxdeg TUMBUH-log adalah LANTAI bagi SETIAP aturan acak-lokal tanpa
cap-keluar -- bukan cacat HC. Sprinkling-Minkowski radius-attachment (derajat Poisson) juga kena.
Maka kriteria-admisibilitas yang tepat utk aturan-acak = rerata-terbatas + ekor-eksponensial
(maxdeg ~ lnN), ATAU cap-keras dua-arah (DEG1c).

Titik-gagal: bila CCDF derajat-keluar HC ternyata power-law (garis-lurus di log-log, bukan di
semi-log), mekanisme bukan Poisson-lokal dan lema ini TIDAK menutup -- hub genuin.

## DEG1c (mutual-cap, derajat O(1) keras, kovarian) -- konstruksi

HC-M: kandidat (j,r) bila j termasuk k_in-terdekat-tau leluhur r. Edge DIPERTAHANKAN bila r
termasuk k_out-terdekat-tau di antara pemilih j. Kedua kriteria = fungsi {(t_i,x_i)} quenched
murni (himpunan-pemilih j ditentukan data-quenched; rank-tau juga) => KOVARIAN via KOV-a arah-<=.

Teorema (satu-baris): deg(v) = deg_in(v) + deg_out(v) <= k_in + k_out untuk semua v, semua N,
by-construction. QED.

Yang TIDAK dijamin konstruksi (uji-jatuh): konektivitas (pruning bisa memutus) dan lokalitas
(p_L bisa berubah). Keduanya diukur, bukan diklaim.
