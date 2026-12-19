# Uji Relaksasi Driston: bit awal larut titik demi titik, tetapi lebih lambat dari hukum generik

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 0 klausul cacat rumusan; 0 butir diselesaikan tidak buta. Satu ramalan agen meleset (pangkat peluruhan), dicatat sebagai hasil. Dua penyimpangan pelaksanaan sebelum ada nilai dibaca, dirinci di §5.

*19 Desember 2026, 10:12 WITA. Atas "lakukan Uji Relaksasi Driston sekarang" (Pak Syams, 09:57 WITA). Arah U-a dari `Telaah_Usulan_InformasiEnergi_2026-12-19.md`. Beku: tahap 1 `035d70d9…`, tahap 2 `a49a680a…`; keduanya terunggah byte-identik. **Dijahit 19 Des 2026 21:11 WITA** (neraca v48, register, makalah §4.60). ~~Belum dijahit ke dokumen master.~~*

## Abstrak

Telaah informasi–energi menunjukkan bahwa rata-rata waktu isi tiap Driston menuju $\tfrac12$ (Lema 75). Uji ini menanyakan hal yang lebih keras: apakah isi itu benar-benar menuju $\tfrac12$ detak demi detak, dan dengan hukum apa.

**Hasil: sebagian.** Tidak ada ramalan yang gugur, tetapi hanya satu dari enam butir yang lolos penuh.

- **Bit awal memang larut.** Dalam satu detak, isi Driston simpul turun dari 1 ke $0{,}28$ dan isi Driston sisi naik dari 0 ke $0{,}54$. Sesudah itu simpangan dari $\tfrac12$ terus mengecil, tanpa osilasi menetap.
- **Ekornya lebih lambat dari ramalan.** Saya meramalkan peluruhan $t^{-3/2}$ (hukum generik tiga dimensi). Yang terukur: pangkat $1{,}05$ (simpul) dan $1{,}14$ (sisi), dekat $t^{-1}$.
- **Sisa 10% bertahan lebih lama dari ramalan:** sampai detak ke-17 (simpul) dan ke-28 (sisi), bukan 12.

Pangkat sekitar 1 adalah tanda singularitas tak generik pada kerapatan keadaan lokal, atau peralihan yang belum selesai pada $t\le72$. Keduanya belum dipisahkan; menurut aturan 7 hasil ini harus diuji ulang dengan memisahkan variabelnya (§6).

## 0. Sambungan dengan dokumen lama

Dipakai ulang: Lema 21–22 (energi = fase per detak), Lema 68–69 (kiralitas dan paritas umum bertahan di waktu diskret), Lema 53 (angkatan klasik = Néel), Lema 75 dan cek deskriptif di telaah (rata-rata waktu $\tfrac12$; **sudah terlihat, jadi tidak buta**). Modul: `cp_lib.heff_disc`. Kurva $n_x(t)$ belum pernah dihitung sebelum uji ini.

## 1. Lema

**Lema 76 (relaksasi = transformasi Fourier kerapatan keadaan lokal).** Untuk keadaan awal Néel klasik di bawah evolusi bebas $U_{D2}$,
$$\delta_x(t)\equiv n_x(t)-\tfrac12=\tfrac12\,S_x\int\rho_x(\varepsilon)\cos(2\varepsilon t)\,d\varepsilon,$$
dengan $\rho_x$ kerapatan keadaan lokal Driston $x$ dan $S_x=\pm1$ gradasinya.

*Bukti.* $C_0=\tfrac12(1+S)$. Lema 69 memberi $Sh=-hS$, sehingga $V^tSV^{-t}=e^{-2iht}S$ dengan $V=-e^{-ih}$. Maka $C(t)_{xx}=\tfrac12+\tfrac12S_x\langle x|e^{-2iht}|x\rangle$. Spektrum simetris terhadap nol, jadi bagian khayalnya hilang. $\square$ *Status: teorema; gerbang G4 ($1{,}0\times10^{-15}$).*

*Akibat.* (i) $\delta_v=-\delta_t$ dan $\delta_f=-\delta_e$, karena paritas umum menyamakan kerapatan keadaan lokal simpul dengan ubin dan sisi dengan muka (Lema 68). (ii) Ekor $\delta_x(t)$ ditentukan oleh singularitas $\rho_x$: singularitas akar (generik tiga dimensi) memberi $t^{-3/2}$; lompatan (ekstremum bergaris) memberi $t^{-1}$; titik Dirac di $\varepsilon=0$ mulus dan tidak menyumbang ekor pangkat.

## 2. Setelan

Operator $V(\mathbf q)=W^\dagger U_{D2}W$ ($20\times20$, basis Löwdin). Keadaan awal: simpul dan muka terisi, sisi dan ubin kosong, sama di tiap sel. $n_x(t)$ = rata-rata atas zona Brillouin dari $[V^tC_0V^{-t}]_{xx}$, kisi tergeser $64^3$ (separuh kisi lewat simetri $\mathbf q\to-\mathbf q$), $t=0..72$ detak. Penduga pangkat (beku): akar rata-rata kuadrat $\delta$ pada jendela $[t_0,1{,}5t_0)$ untuk sembilan $t_0$ dari 12 sampai 48, lalu kemiringan kuadrat terkecil log–log.

## 3. Gerbang (tahap 1)

| gerbang | ambang | hasil |
|---|---|---|
| G1 nilai awal; jumlah partikel; separuh kisi = kisi penuh ($N=8$) | $10^{-12}$; $10^{-10}$; $10^{-12}$ | $2{,}2\times10^{-16}$; $8{,}9\times10^{-15}$; $1{,}8\times10^{-15}$, lolos |
| G2 kalibrasi penduga pada $\tfrac12J_0(4t)^d$, $d=1,2,3$ | $0{,}5$; $1{,}0$; $1{,}5$ dalam $\pm0{,}1$ | $0{,}498$; $1{,}010$; $1{,}528$, lolos |
| G3 konvergensi kisi, $N=56$ lawan $N=64$ | $10^{-7}$ | $5{,}0\times10^{-13}$, lolos |
| G4 dua jalan bebas: evolusi langsung lawan Lema 76 ($N=8$) | $10^{-10}$ | $1{,}0\times10^{-15}$, lolos |

G2 penting untuk membaca hasil: penduga yang sama membedakan pangkat $1{,}0$ dari $1{,}5$ dengan galat sekitar $0{,}03$ pada fungsi yang diketahui.

## 4. Ramalan (tahap 2) dan hasil

| ramalan | ambang lolos / gugur | simpul ($v$) | sisi ($e$) |
|---|---|---|---|
| P0 (teorema, bukan buta): $\delta_v=-\delta_t$, $\delta_f=-\delta_e$ | $\le10^{-10}$ | $1{,}6\times10^{-12}$, lolos | $1{,}2\times10^{-14}$, lolos |
| P1 meluruh: $A_{\rm akhir}/A_{\rm awal}$ | $\le0{,}10$ / $\ge0{,}30$ | $0{,}112$, **sebagian** | $0{,}084$, lolos |
| P2 pangkat $\alpha$ | $[1{,}2;1{,}8]$ / $<1{,}0$ | $1{,}05$, **sebagian** | $1{,}14$, **sebagian** |
| P3 cepat: $t_{10}$ (detak) | $\le12$ / $>36$ | 17, **sebagian** | 28, **sebagian** |

Rincian: $A_{\rm awal}=0{,}084$ dan $0{,}141$ (detak 3–5); $A_{\rm akhir}=0{,}0094$ dan $0{,}0119$ (detak 48–72). Gambar: `relaksasi_Driston.png`. Data: `results/RelaksasiDriston_delta.csv`, `results/RelaksasiDriston_hasil.json`.

**Deskriptif (tanpa vonis).**

| besaran | simpul | sisi |
|---|---|---|
| $\delta$ pada detak 1 sampai 5 | $-0{,}221$; $+0{,}041$; $-0{,}122$; $+0{,}057$; $-0{,}056$ | $+0{,}041$; $-0{,}001$; $+0{,}212$; $+0{,}094$; $+0{,}075$ |
| frekuensi osilasi dominan ekor (rad per detak; resolusi $0{,}11$) | $2{,}76$ | $0{,}88$ |
| $t_{10}$ dalam satuan Planck (bersyarat C12) | $7{,}6$–$8{,}5\,t_P$ | $12{,}6$–$13{,}9\,t_P$ |

## 5. Vonis dan catatan pelaksanaan

**Vonis menurut aturan beku: SEBAGIAN.** Tidak ada butir yang gugur. Bit setempat Driston larut titik demi titik (selubung turun 9 sampai 12 kali antara detak 4 dan detak 60), jadi Lema 75 berlaku lebih dari sekadar rata-rata waktu. Tetapi hukumnya bukan hukum generik tiga dimensi yang saya ramalkan.

**Ramalan agen yang meleset.** Saya meramalkan pangkat $3/2$; risiko ekstremum bergaris saya tulis di tahap 2 tetapi tidak saya jadikan ramalan utama. Hasilnya jatuh di sisi risiko itu.

**Penyimpangan pelaksanaan (semuanya sebelum ada nilai $\delta$ dibaca):**
1. Hitungan kisi pertama saya hentikan sesudah sekitar empat menit karena terlalu lambat; berkas keluarannya belum ada dan tidak ada nilai yang terlihat.
2. Satu baris kode evolusi diganti dengan bentuk yang setara dan lebih cepat (perkalian matriks menggantikan `einsum`). Rumusnya sama. Gerbang G1 dan G4 dijalankan ulang dengan kode baru dan lolos; angka di tabel §3 berasal dari kode baru.

## 6. Tafsir dan uji ulang (tidak buta, bukan vonis)

Dua bacaan atas pangkat sekitar 1 belum terpisah:

- **(a) Asimtotik.** Kerapatan keadaan lokal punya lompatan, yaitu ekstremum pita yang merosot sepanjang garis. Ini umum pada kisi bersimetri tinggi. Bila benar, relaksasi lambat $t^{-1}$ adalah tanda khas kristal $K_4$.
- **(b) Peralihan.** Beberapa singularitas akar dengan frekuensi berbeda saling berlayangan, dan $t\le72$ belum cukup panjang untuk melihat $t^{-3/2}$.

Petunjuk yang belum diuji: frekuensi ekor simpul $2{,}76$ rad per detak cocok dengan dua kali energi trio di $\Gamma$ ($2{,}747$) dan juga dengan puncak pita yang teralias ($2{,}724$); resolusi $0{,}11$ tidak memisahkan keduanya.

**Uji ulang yang diusulkan (belum dibekukan):**
- **UR-1, kerapatan keadaan lokal langsung.** Hitung $\rho_v(\varepsilon)$ dan $\rho_e(\varepsilon)$ beresolusi tinggi, cari letak dan jenis singularitasnya (lompatan atau akar), lalu ramalkan ekor dari sana lewat Lema 76. Murah (beberapa menit). Tidak buta untuk pangkat; buta untuk letak dan jenis singularitas.
- **UR-2, waktu lebih panjang.** $T\approx300$ menuntut kisi sekitar $240^3$ (beberapa jam; VPS).

## 7. Jahitan (selesai 19 Des 2026 21:11 WITA, neraca v48)

~~Usulan jahitan (belum dijalankan)~~

- Register: Lema 76 (teorema).
- Neraca: ~~satu entri sebagian diuji, "relaksasi setempat Driston mengikuti hukum generik $t^{-3/2}$" (P2 sebagian; menunggu UR-1)~~ *[tersalip 19 Des 2026: UR-1 dan UR-2 dijalankan sebagai uji ulang (`PSI-SIG_UjiRelaksasiDriston2_2026-12-19.md`); hasilnya masuk neraca sebagai B42 (gugur, sektor skalar), D20 (sebagian, sektor foton), dan D21 (konjektur)]*.
- Telaah dan definisi Driston: Lema 75 diperkuat dari rata-rata waktu menjadi titik demi titik (medan bebas, $t\le72$), dengan catatan hukum lambat.
- Makalah ~~§4.59~~ §4.60 (§4.59 dipakai untuk definisi Driston dan Lema 73–75).

## Batas

Medan bebas (V1, kopling lemah), $A=0$, hanya sektor materi 20 Driston per sel, keadaan awal Néel klasik saja, $t\le72$ detak. Hanya isi setempat: **keterjeratan tidak diuji**, walau disebut di rumusan awal U-a. Bukan perbandingan dengan data.

## Rujukan

Tidak ada pustaka baru yang diperiksa. Asimtotik transformasi Fourier dari singularitas van Hove dan bentuk asimtotik fungsi Bessel dari pengetahuan baku. Dokumen Project: `Telaah_Usulan_InformasiEnergi_2026-12-19.md`, `Definisi_Driston_K4_2026-12-19.md`, `PSI-SIG_UjiCP_D2_2026-12-19.md`, `PSI-SIG_Kamus_Planck_h_D2_2026-12-17.md`.
