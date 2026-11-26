# T2c — Dikotomi-Atom via Teori-Representasi: teorema tegak, korolari-kun gagal-ringan (koinsidensi klik-benih)

*Protokol `analitik-matematis`; menutup utang TERBUKA-KERAS T2c dari
`docs/PSI-SIG_T2_KetiadaanAtom.md`. Pra-registrasi `handoff/prereg_T2c_dikotomi.json`
(sha256 `f8a1143e`, 2026-07-31T03:59:58Z).*

## 1. Masalah yang diwarisi

T2a (teorema-kembar) membuktikan satu sumber-atom pada kun: kelas kembar-lepas. Kontrol
kisi-Kuhn menunjukkan atom masif ($3$–$8\%$) **tanpa kembar sama sekali** — sumber-(ii),
motif-automorfisme-non-kembar, dinyatakan **terbuka-keras** di dokumen T2. T2c mengadili:
apakah sumber-(ii) ini juga aktif pada kun, dan bila ya, bagaimana mengkarakterisasinya.

## 2. T2c_a — dikotomi-representasi (teorema tanpa-syarat)

**Klaim.** Bila $g\in\mathrm{Aut}(G)$, permutasi-koordinat $P_g$ mempertahankan $A$ dan $D$
(langsung dari definisi-automorfisme), sehingga $L_{\rm sym}$ **komut** dengan aksi
$\mathrm{Aut}(G)$ pada $\mathbb{R}^V$. Oleh Lemma-Schur, $\mathbb{R}^V$ terurai jadi
isotypic-component atas irrep-irrep $\mathrm{Aut}(G)$, dan $L_{\rm sym}$ bertindak sebagai
blok-skalar pada tiap salinan-irrep. Konsekuensi: **eigenvalue yang berasal dari irrep
berdimensi $d>1$ memberi multiplisitas $\ge d$** — sumber-degenerasi berbeda-jenis dari
konstruksi-eksplisit T2a.

**Status:** [DIWARISI-literatur — teorema-representasi standar, diverifikasi berlaku:
argumen komutasi $L_{\rm sym}P_g=P_gL_{\rm sym}$ dicek langsung dari definisi automorfisme,
tanpa syarat tambahan]. Tidak ada titik-gagal — ini teorema aljabar murni.

**Catatan penting:** subgrup-kembar $S_m$ punya representasi-standar berdimensi $m-1>1$ untuk
$m\ge3$ — secara formal ini KASUS $d>1$ juga. T2a tidak butuh mesin-Schur karena bukti
konstruktifnya lebih kuat (memberi eigenvector eksplisit $e_{v_i}-e_{v_j}$, bukan hanya
jaminan-multiplisitas abstrak). T2c_a melengkapi celah T2a: kasus automorfisme-nontrivial
yang **bukan** transposisi-kembar.

## 3. T2c_b — korolari-falsifiabel: GAGAL-RINGAN (2/48, tak-persisten)

**Klaim diuji:** $|\mathrm{Aut}(\text{kun}_N)| = \prod_k m_k!$ tepat (subgrup-kembar saja,
tanpa automorfisme tambahan), untuk kun ukuran kecil-menengah.

**Metode:** deteksi kelas-kembar via hash-baris-adjacency (**diperluas** mencakup kembar-lepas
DAN kembar-terhubung/adjacent-twin — celah pada definisi awal T2a yang murni ditemukan saat
audit); hitung $|\mathrm{Aut}(G)|$ **eksak** via pencarian-isomorfisme-diri (`networkx
GraphMatcher`); rasio $=|\mathrm{Aut}(G)|/\prod_k m_k!$.

![T2c: teorema tegak, korolari-kun gagal-ringan]({{artifact:ad8d69b6-d61f-421c-85f4-432c909c1030}})

**Hasil (48 instansi kun, $N=20$–$150$, 6 seed/$N$):**

| kategori | rasio median | interpretasi |
|---|---|---|
| kun (48 inst.) | $1{,}0$ | ~identik kontrol-negatif |
| torus-2D (kontrol$+$) | $200$–$392$ | grup-titik+translasi, TANPA kembar sama sekali |
| Erdős–Rényi padat (kontrol$-$) | $1{,}0$ (9/9 eksak) | tanpa struktur |

Ambang pra-registrasi ("rasio$=1$ pada SEMUA instansi") **terpicu-gugur**: $2/48$ instansi
($4{,}2\%$) punya rasio $2{,}0$ ($N{=}20$ seed$0$ dan $N{=}100$ seed$2$). **Ambang tidak
dilunakkan** — vonis literal T2c_b adalah **GAGAL**, dilaporkan apa-adanya.

**Tapi kegagalan ini bukan sumber-(ii) yang sama seperti kisi-Kuhn** — tiga sifat memisahkannya:

1. **Tidak naik dengan $N$**: fraksi-anomali $1/6$ di $N{=}20$, $0/6$ di $N=30$–$80$, $1/6$ di
   $N{=}100$, $0/6$ lagi di $N=120,150$ — pola acak-tersebar, bukan tren.
2. **Tidak-persisten**: tiap anomali diverifikasi lenyap pada $N{+}1$ (mis. $N{=}20$ seed$0$:
   rasio $2{,}0\to$ $N{=}21$: rasio $1{,}0$; $N{=}100$ seed$2$: rasio $2{,}0\to N{=}101$: masih
   $2{,}0\to N{=}105$: rasio $1{,}0$).
3. **Rasionya kecil** ($2{,}0$) — dua-tiga orde besaran di bawah torus ($200$–$392$).

**Sumber teridentifikasi:** simpul-benih awal ($n_0=6$) membentuk **klik lengkap** $K_6$ — di
klik lengkap, SEMUA pasangan otomatis kembar-terhubung ($N(i)\setminus\{j\}=N(j)\setminus\{i\}$
untuk semua $i,j$). Pertumbuhan biasanya mematahkan simetri klik-benih ini, tapi kadang
(koinsidensi posisi-embedding) satu pasangan bertahan sebagai kembar-terhubung yang tidak
tertangkap definisi kembar-lepas T2a murni. Ini **bukan** motif-orde-tinggi baru yang lahir
dari dinamika-pertumbuhan (seperti kisi-Kuhn, di mana grup-titik adalah properti struktural
permanen kisi) — ia adalah residu klik-benih yang meluruh dengan $N$.

## 4. Vonis gabungan

**T2c_a: TEOREMA, tegak tanpa syarat.** **T2c_b (literal): GAGAL** pada $4{,}2\%$ instansi —
tapi diagnosis mekanisme menunjukkan kegagalan ini **berbeda-jenis** dari sumber-(ii)
kisi-Kuhn: koinsidensi klik-benih yang meluruh, bukan struktur-sistematik. Kun **tidak**
menunjukkan perilaku seperti torus (kontrol-positif automorfisme-masif) — ia berperilaku
seperti kontrol-negatif dengan noise ukuran-kecil.

**Konsekuensi untuk ketiadaan-atom-penuh (T2 asli):** T2a sudah membuktikan atom-kembar
TUMBUH — ketiadaan-atom-penuh kun tetap GAGAL, terlepas hasil T2c. Yang baru: sumber-atom
kedua (motif-orde-tinggi, à la kisi-Kuhn) **TIDAK aktif secara sistematik** pada kun — hanya
residu-benih yang meluruh. Ini menyempitkan mekanisme atom-tumbuh kun ke **satu akar
(kembar, T2a)**, bukan dua-mekanisme-independen — konsisten dengan garpu jitter yang sudah
dinyatakan T2 (opsi a/b tetap terbuka, T2c tidak memilihkannya).

## 5. Batas-keberlakuan

T2c_a berlaku umum (teorema representasi murni, tak terikat objek). T2c_b diuji hanya pada
`spectral_grow` dengan benih-klik-lengkap $K_6$; keluarga-kun dengan benih berbeda (bukan klik)
tidak diperiksa — sumber-anomali (klik-benih) mungkin tidak muncul di sana sama sekali, atau
muncul dengan pola berbeda. Komputasi $|\mathrm{Aut}(G)|$ eksak dibatasi $N\le150$ (waktu-jalan
praktis, bukan batas-teoretis) — generalisasi ke $N$ jauh lebih besar adalah ekstrapolasi.
