# Uji Muatan Latar Foton Tautan Kuantum: latar seragam tidak memilih Néel dengan bersih

> **Catatan kesalahan:** 0 adendum sesudah tahap 2; 0 klausul cacat rumusan; 0 butir diselesaikan tidak buta. Satu ramalan terarah agen salah tanda (varian II), dicatat sebagai hasil, bukan cacat.

*19 Desember 2026, 09:55 WITA. Atas "Ya kerjakan" Pak Syams untuk uji no. 1 (jalan keluar 2 masalah dinding domain, C13; butir (ii) U-Foton-Tautan-Kuantum). Beku: tahap 1 `10d22f25…`, tahap 2 `307effae…`; keduanya terunggah byte-identik. Dijahit ke dokumen master 19 Des 2026 10:05 WITA (neraca v47).*

## Abstrak

Foton tautan kuantum (Lema 63–64) memakai medan listrik spin-½ di tiap tautan. Bila tautan itu dipasang pada 84 ikatan graf orbital $K_4$, tempat materi tinggal, hukum Gauss memaksa adanya **muatan latar setengah-ganjil di sisi dan muka** (Lema 71). Latar yang paling simetri tidak bisa dibalik oleh simetri kisi mana pun, sehingga konjugasi muatan $C$ tidak lagi eksak (Lema 72). Pertanyaannya: apakah latar ini memilih satu tanda Néel, sehingga tak ada dinding domain?

**Hasil: tidak, dengan cara yang dibekukan.** P1 gugur di ketiga varian energi listrik.

- **Varian I-1 dan I-$\ell$:** latar memang menata sektor sisi–muka (muka terisi, sisi kosong: latar dinetralkan), tetapi **merusak tata Néel di sektor simpul–ubin**. Keadaan dasarnya bukan Néel: enam kali merosot dalam satu sel, dan superset $2\times2\times2$ menemukan keadaan yang lebih rendah lagi.
- **Varian II (Ewald):** latar memilih satu keadaan tunggal, tetapi **−Néel**, berlawanan dengan ramalan penyaringan. Dugaan (belum diuji): tanda ini bersandar pada pengabaian swa-energi di tempat.

**Akibat.** Latar seragam bukan pemecah ganjil-$C$ yang bersih untuk vakum Néel. Jalan keluar 2 belum tertutup: hanya calon ini yang gugur. Usul neraca: entri B, gugur.

## 1. Lema

**Lema 71 (paritas Gauss).** Pada graf orbital $K_4$ (20 orbital, 84 ikatan per sel, semua kelipatan 1), derajatnya $v=t=3$ dan $e=f=12$. Dengan $E_b\in\{\pm\tfrac12\}$, $\operatorname{div}E$ di orbital $x$ terletak di $\deg(x)/2+\mathbb Z$. Karena $\rho_x=n_x-\tfrac12$ setengah-ganjil, hukum $\operatorname{div}E=\rho+q$ menuntut $q_x\in\mathbb Z$ di $v,t$ dan $q_x\in\mathbb Z+\tfrac12$ di $e,f$.

*Bukti.* $\operatorname{div}E_x$ adalah jumlah $\deg(x)$ suku $\pm\tfrac12$, jadi bernilai $\deg(x)/2$ dikurangi suatu bilangan bulat. Sisanya aritmetika paritas. *Status: teorema; gerbang G3 (2000 konfigurasi, simpangan 0).*

**Lema 72 (latar memecah $C$).** Latar yang invarian grup ruang kompleks seragam per kelas. Kenetralan total memaksa $q_e=-q_f=\sigma/2$, dengan $q_v=q_t=0$. Simetri kisi mempertahankan kelas orbital, jadi tak ada yang memetakan $q\mapsto-q$. $C$ memetakan teori dengan $\sigma$ ke teori dengan $-\sigma$; dalam satu teori, ±Néel tidak lagi setara.

*Status: teorema. Kontrol K1: hasil $\sigma=-1$ adalah cermin tepat dari $\sigma=+1$ (simpangan 0).*

## 2. Model dan gerbang

Energi: $E(\rho)=\tfrac12(\rho+q)^\top G(\rho+q)$ per sel, dengan $G$ dari A37 (I-1, I-$\ell$, II $f=2{,}5$).

**Batas yang dibekukan.** Ini model campuran: syarat latar diambil dari tautan spin-½, energinya dari Coulomb tak-kompak (di model spin-½ murni $E^2$ konstan). Varian II mengabaikan swa-energi di tempat. Tanda $\sigma$ adalah pilihan hukum, bukan hasil dinamika.

| gerbang | ambang | hasil |
|---|---|---|
| G1 pulihkan $E_C$ A37 | $\le10^{-6}$ | $3{,}3\times10^{-16}$ / 0 / 0 lolos |
| G2 $C$ eksak tanpa latar | $\le10^{-10}$ | 0 lolos |
| G3 paritas L71 | $\le10^{-12}$ | 0 lolos |
| G4 cari-habis tanpa latar = ±Néel | dua minimum Néel | lolos; celah $0{,}0295$ / $0{,}0224$ / $0{,}0871$ |

## 3. Hasil ($\sigma=+1$)

| ramalan | I-1 | I-$\ell$ | II |
|---|---|---|---|
| P1: minimum tunggal = +Néel | **gugur**: 6 minimum, bukan Néel (v 2/4, f 6/6, e 0/6, t 2/4) | **gugur**: sama | **gugur**: tunggal, tetapi −Néel |
| P2a: $\Delta E=E(-)-E(+)>0$ | $0{,}1000$ lolos | $0{,}0948$ lolos | $-1{,}497$ **gugur** |
| P2b: $\Delta E\ge$ celah A37 | lolos | lolos | **gugur** |
| P3: superset tak lebih rendah dari Néel | **gugur**: $2{,}667<2{,}933$ | **gugur**: $0{,}943<1{,}196$ | **gugur**: $-12{,}605$ ($=8\times E(-\text{Néel})$) $<-0{,}633$ |

Vonis menurut aturan beku: **P1 gugur, jadi butir (ii) U-Foton-Tautan-Kuantum gugur untuk latar seragam.**

## 4. Tafsir dan arah (tidak buta, bukan vonis)

1. Latar setengah-ganjil di $e,f$ tidak bisa dihindari bila foton berupa tautan spin-½ pada graf orbital (Lema 71). Ini fakta struktural yang tetap berlaku untuk uji mana pun berikutnya.
2. Pada varian I, latar menyelesaikan sektor $e$–$f$ dengan tegas dan tunggal. Yang rusak adalah sektor $v$–$t$, yang tidak membawa latar dan menjadi frustrasi (2 dari 4 terisi). Jadi pembias ganjil-$C$ bekerja di separuh vakum. Hasil ini ambigu, dan menurut aturan 7 harus diuji ulang dengan memisahkan variabel. Calon uji: latar terhuyung di dalam kelas, ruang keadaan $v$–$t$ dengan sel lebih besar, atau suku kopling yang menata $v$–$t$.
3. Tanda di varian II berbalik; dugaan kami penyebabnya swa-energi yang diabaikan, tetapi ini belum diperiksa. Varian II dengan swa-energi berhingga (muatan tersebar) adalah variabel kedua yang harus dipisah.

## 5. Jahitan (selesai 19 Des 2026 10:05 WITA, neraca v47; semula usulan)

- Neraca: **B41** gugur — latar seragam tautan spin-½ memilih satu tanda Néel tanpa merusak vakum.
- Register: Lema 71–72 (teorema).
- Daftar utang: U-Dinding-Domain jalan (2), calon latar seragam gugur; U-Foton-Tautan-Kuantum butir (ii) gugur untuk latar seragam, sedangkan latar terhuyung belum diuji.
- Makalah §4.58.

## Rujukan

Tidak ada pustaka baru. Bahan internal: `PSI-SIG_UjiKoplingKuat_K4_2026-12-18.md` (A37), `PSI-SIG_UjiDindingDomain_K4_2026-12-19.md` (A38, Lema 47–49), `PSI-SIG_UjiFotonTautan_K4_2026-12-19.md` (Lema 63–64).
