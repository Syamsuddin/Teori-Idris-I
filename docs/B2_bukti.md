## Notasi
H3(Z) = Z^3 dengan (a,b,c)(a',b',c') = (a+a', b+b', c+c'+ab'). Generator S={x^±1,y^±1},
x=(1,0,0), y=(0,1,0). Komutator z := [x,y] = x^-1 y^-1 x y = (0,0,1) (verifikasi langsung:
x^-1 y^-1 x y: (-1,0,0)(0,-1,0)=(-1,-1,1); (-1,-1,1)(1,0,0)=(0,-1,1); (0,-1,1)(0,1,0)=(0,0,1). OK).
Pusat = {(0,0,c)}. Abelianisasi phi: (a,b,c) -> (a,b).
|g| = panjang-kata terhadap S; B(r) = {g: |g| <= r}.

## B2a (batas-atas |B(r)| = O(r^4))
(i) phi kontraksi-kata: tiap generator mengubah (a,b) sebanyak satu langkah l^1, jadi
    |a|+|b| <= r  =>  pilihan (a,b) <= (2r+1)^2 [longgar tapi cukup].
(ii) Koordinat-c: kanan-kali x^±1 tak mengubah c; kanan-kali y^±1 mengubah c sebanyak ±a_kini,
    dan |a_kini| <= r sepanjang lintasan (oleh (i) di tiap prefiks). Maka |c| <= r * r = r^2,
    yakni pilihan c <= 2r^2+1.
(iii) (a,b,c) menentukan elemen (koordinat global unik). Maka
    |B(r)| <= (2r+1)^2 (2r^2+1) = O(r^4).  QED

## B2b (batas-bawah |B(r)| >= C r^4)
(i) Kata-pendek untuk pusat: [x^k, y^k] = z^{k^2} (induksi baku pada relasi Heisenberg;
    di koordinat: x^k=(k,0,0), y^k=(0,k,0), x^-k y^-k x^k y^k = (0,0,k^2)). Panjang <= 4k.
    Untuk c>0 tulis c = k^2 + s, k=floor(sqrt(c)), 0 <= s <= 2k; z^s via [x^s? ...] — cukup:
    z^c = [x^k,y^k] z^s dan z^s = [x,y]^s panjang <= 4s <= 8k. Maka
    |z^c| <= 4k + 8k = 12 sqrt(c) + O(1).   (konstanta kasar, cukup untuk orde)
(ii) Ambil |a|,|b| <= r/4 dan |c| <= (r/24)^2. Maka
    |x^a y^b z^c| <= |a| + |b| + 12 sqrt(|c|) + O(1) <= r/4 + r/4 + r/2 + O(1) <= r + O(1).
(iii) Normal-form x^a y^b z^c = (a, b, c + a b?) — TIDAK: hitung eksplisit:
    x^a = (a,0,0); x^a y^b = (a,b,ab); x^a y^b z^c = (a,b,ab+c).
    Peta (a,b,c) -> (a,b,ab+c) bijektif untuk (a,b) tetap => triple berbeda = elemen berbeda.
    Cacah: (r/2+1)^2 * 2(r/24)^2 >= C r^4, C >= 1/(2*24^2*4) = 1/4608 [longgar; disebut >=1/512
    di prereg dengan konstanta 4sqrt+4 — konstanta final ikut bukti-final, ORDE yang diuji].
    QED (orde r^4 dua-sisi).

## B2c (anisotropi z=2)
Atas: dari B2a(ii), c_max(r) <= r^2. Bawah: dari B2b(i), z^{k^2} dicapai dengan 4k langkah
=> c_max(r) >= (r/4)^2. Maka (r/4)^2 <= c_max(r) <= r^2: arah-pusat menskala KUADRATIK.
Arah-generator: a_max(r) = r eksak (kata x^r; dan |a|<=r dari B2a(i)). Rasio-skala
c_max/a_max^2 di [1/16, 1] => eksponen-dinamis z = 2 pada tingkat graf-kata.  QED

## B2d (korolari)
B(r) ~ r^4 dua-sisi => lereng log-log -> 4 (memenuhi definisi d_H operasional T6b) dan
diam >= (N/C)^{1/4} dari inversi. d_s = 4 dari p_t ~ t^{-Q/2}, Q=4: TEOREMA-IMPOR
(Varopoulos), dinyatakan tanpa verifikasi-mesin di sesi ini.

## Catatan-jujur
- Konstanta di B2b longgar dan berbeda antara draf (1/512) dan bukti (1/4608) — yang diuji
  mesin adalah ORDE (eksponen), bukan konstanta; konstanta final = pekerjaan-rapikan.
- Koreksi selama penulisan: normal-form x^a y^b z^c = (a,b,ab+c), BUKAN (a,b,c) — bijektivitas
  per-(a,b) yang menyelamatkan cacah, dicatat sebagai hampir-bug.
