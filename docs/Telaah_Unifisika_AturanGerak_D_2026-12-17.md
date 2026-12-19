# Telaah Unifisika untuk keputusan aturan gerak sektor siklus (D1–D3)

*17 Desember 2026. Telaah bahan keputusan, bukan hasil uji. Tak ada ambang dibekukan. Lanjutan `PSI-SIG_UjiL1c_Bukti_dan_Pemisah_2026-12-17.md` §4.*

## Bahan

Unifisika diakses 17 Des 2026 (`search`, `get_theory`, `get_relations`, `list_open_problems`). Entri yang isinya terisi: `quantum-cellular-automata` (unverified), `rk` (unverified), `wolfram-model` (unverified), `gelombang` (unverified), masalah terbuka `lorentz-invariance-of-discrete-spacetime` dan `interactions-and-gravity-in-qca-field-theory`. Entri rintisan satu kalimat (sourced, Wikipedia): `horava-lifshitz-gravity` (hanya catatan variabel $d_s=1+D/z$), `feynman-checkerboard`, `einstein-aether-theory`, `gauge-principle`, `doubly-special-relativity`, `lattice-field-theory`. Tidak ada di atlas: fermion Dirac–Kähler, kalkulus eksterior diskret, jalan Szegedy, batas laju gravitasi GW170817.

## Temuan

| # | entri | isi yang relevan | akibat bagi keputusan D |
|---|---|---|---|
| T1 | `quantum-cellular-automata` | automaton Dirac adalah satu-satunya penggandengan lokal dua automaton Weyl, dengan bobot terikat $n^2+m^2=1$ | **bobot antarsektor ditetapkan uniteritas satu langkah**, bukan dipilih. Calon prinsip bobot B1 untuk D2 |
| T2 | `quantum-cellular-automata` (relasi `limit_of` ke `maxwell`) | Maxwell muncul dari dua automaton Weyl | foton komposit mewarisi kerucut cahaya partikel penyusunnya; opsi baru **D4** |
| T3 | `wolfram-model` | invariansi kausal: semua urutan pembaruan memberi graf kausal isomorfik, sebagai analog kovariansi Lorentz | calon syarat B2: satu langkah D2 tersusun dari pantulan lokal yang urutannya tidak berpengaruh |
| T4 | `lorentz-invariance-of-discrete-spacetime` | tiga jawaban: diskretisasi acak tanpa kerangka istimewa (himpunan kausal), Lorentz terdeformasi (QCA), kovariansi sebagai limit | kristal $K_4$ teratur, jadi Teori Idris berada di kelas QCA: Lorentz hanya di IR, dengan kerangka istimewa; satu $c$ untuk semua sektor wajib dipulihkan di IR |
| T5 | `rk` | Michelson–Morley; supresi GZK konsisten dengan invariansi Lorentz sampai $\sim10^{20}$ eV | syarat data yang harus dipenuhi aturan gerak |
| T6 | `horava-lifshitz-gravity` (catatan variabel) | $d_s=1+D/z$ | gerbang: tiap sektor harus $z=1$ di IR (jalan Grover sudah $z=1{,}006$, C10) |
| T7 | `interactions-and-gravity-in-qca-field-theory` | QCA linear hanya memberi teori bebas | utang yang diwarisi D2 dan D4: interaksi belum turun dari prinsip |
| T8 | `einstein-aether-theory` (rintisan, status *refuted*) | teori berkerangka istimewa dengan laju berbeda per sektor | **[literatur, bukan atlas]** kelas ini dibatasi keras oleh kesamaan laju gravitasi dan cahaya (GW170817); argumen melawan D1 |

## Deduksi singkat (tidak buta)

**Penutupan D4 versi paling sederhana.** Bila foton-siklus adalah komposit dua eksitasi kerucut skalar ala D'Ariano, $\omega_{\rm ph}(\mathbf q)=2\theta_s(\mathbf q/2)$, maka $\alpha_{\rm ph}=\alpha_s/4=-\tfrac{17}{2880}+\tfrac{1}{96}K_4$ (satuan $q\ell$). Lema 14 memberi $-\tfrac{13}{80}+\tfrac1{24}K_4$. Keduanya berbeda, jadi foton-siklus **bukan** komposit kerucut skalar dalam bentuk itu. Komposit dari pita lain (trio spin-1, simpul Weyl di P) belum tertutup.

## Bentuk pilihan sesudah telaah

| opsi | isi | prinsip penetap bobot | uji yang dapat dibekukan |
|---|---|---|---|
| D1 | proses terpisah sektor siklus | normalisasi derajat sendiri | laju $0{,}400$ lawan $0{,}408$; hampir pasti gugur (T8) |
| **D2** | satu proses Hodge–Dirac untuk seluruh kompleks, sebagai hasil kali pantulan lokal per lapis sel | B1 (uniteritas, normalisasi derajat insidensi: simpul di 3 sisi; sisi punya 2 simpul dan ada di 10 muka; muka punya 10 sisi dan ada di 2 ubin; ubin punya 3 muka) + B2 (invariansi kausal) | gerbang: pulihkan jalan Grover di lapis simpul; ramalan: laju foton = laju skalar di IR |
| D4 | foton komposit pasangan eksitasi jalan Grover | tidak butuh bobot baru | satu kerucut otomatis; uji: apakah sektor siklus sama dengan komposit pita tertentu (versi kerucut skalar sudah tertutup di atas) |
| D3 | tunda | — | — |

**Rekomendasi penelaah:** D2 dengan B1+B2 sebagai ramalan utama, D4 sebagai hipotesis pesaing. Keduanya dapat dipra-registrasi dan keduanya dapat gagal. Keputusan postulat: Pak Syams.

## Batas

- Hampir semua entri berstatus *unverified* atau rintisan; isi T1–T3 dicocokkan dengan bacaan makalah D'Ariano di telaah 13 Des, bukan dengan sumber baru.
- T8 dan batas GW170817 dari literatur, tidak diperiksa di sesi ini.
- Normalisasi derajat insidensi untuk B1 adalah usulan; ketunggalannya belum dibuktikan.
