# R3-WHI — Uji mekanisme non-Hermitian K_skew (dari Teori Idris)
### Perturbasi antisimetri melahirkan ARAH waktu spektral, tetapi bukan KERUCUT CAHAYA

**Status:** ⚠️ sebagian — arah waktu ✅ lahir dari operator; struktur kerucut Lorentzian ✗ (adveksi-difusi)
**Asal:** klaim Bab I/V/VII PDF *Teori Idris* (A → A + εK_skew → mode imajiner → g₀₀<0).
**Prinsip:** tanpa ad-hoc; klaim diuji, bukan diterima; rumus dokumen dikoreksi jujur.
**Rujukan:** R3c (uji gelombang/difusi), R3d (dilema manifoldness), PDF Teori Idris hal. 13-15, 26-33.

---

## 1. Klaim yang diuji
PDF *Teori Idris* mengusulkan jalur Lorentzian **berbeda** dari causal-set kita (R3–R3d).
Alih-alih orde kausal, ia memakai **struktur operator spektral**:
- Operator informasi $L_I = 3I - \tfrac{2}{3}A$ (Hermitian) pada era fisik.
- Pada "kelahiran waktu" (White Hole Informasi/WHI): perturbasi antisimetri
  $A \to A + \varepsilon K_{\rm skew}$, $K^T=-K$ → operator **non-Hermitian**.
- Klaim (pers. 5.4/7.6): mode-nol bergeser $\lambda_0 \to i\varepsilon\langle\psi_0|K_{\rm skew}|\psi_0\rangle$,
  memberi $g_{00}<0$ → tanda Lorentzian.

Ini titik-masuk menarik justru karena **tak bergantung orde-lahir** (akar kebuntuan R3).
Setia pada falsifiabilitas, kami uji di **ring 1D** — satu-satunya tempat vektor gelombang $q$
terdefinisi bersih sehingga relasi dispersi $\omega(q)$ terukur eksak.

## 2. Mekanisme terverifikasi — dan tiga koreksi jujur
Operator ring: $L=2I-A$ (Hermitian), $K_{\rm skew}$ = hopping berarah ($+1$ maju, $-1$ mundur).
Spektrum eksak: $\lambda(q) = \underbrace{2(1-\cos q)}_{\Gamma,\ \text{Re}} + i\underbrace{2\varepsilon\sin q}_{\omega,\ \text{Im}}$
(dicocokkan ke eigenvalue numerik, galat $6\times10^{-15}$).

**Terkonfirmasi:** perturbasi antisimetri **memang** melahirkan bagian imajiner spektrum → mode
berevolusi $e^{-i\omega t}$ (osilasi berarah), bukan $e^{-\Gamma t}$ (peluruhan). Ada **arah** spektral.

**Tiga koreksi terhadap rumus PDF (tanpa mengurangi nilai idenya):**
1. **Geseran orde-1 = NOL, bukan iε.** Untuk mode-nol real $\psi_0$,
   $\langle\psi_0|K_{\rm skew}|\psi_0\rangle = 0$ **eksak** ($x^T K x=0\ \forall x$ real bila $K^T=-K$;
   terukur $0$ hingga presisi mesin — ring $0.00\times10^{0}$; graf 3-regular $6.9\times10^{-18}$).
   Jadi pers. 5.4/7.6 lenyap di orde-1; efek nyata mulai orde-2
   atau pada mode **berpasangan** (bukan mode-nol tunggal).
2. **$\lambda_0=i\varepsilon \Rightarrow \lambda_0^{-1}=-i/\varepsilon$ imajiner**, bukan real-negatif.
   Maka langkah "$i\varepsilon \Rightarrow g_{00}<0$" pada metrik spektral $g=\sum\lambda_k^{-1}\partial\psi\partial\psi$
   tidak langsung — butuh perumusan ulang.
3. **Operator tak-konsisten-diri:** PDF mengutip $\text{Spec}(K_4)=\{0,4,4,4\}$ (hal. 21) yang hanya
   cocok $L=3I-A$; definisi resmi $L=3I-\tfrac23A$ memberi $\{1;3.67;3.67;3.67\}$ — **tanpa mode-nol**,
   padahal seluruh mekanisme WHI bertumpu pada mode-nol.

## 3. Uji penentu — apakah kerucut cahaya sejati?
Dispersi $\omega(q)=2\varepsilon\sin q$ **linear** di $q\to0$ (grup-velocity $=2\varepsilon$, tanda gelombang).
Tapi $\Gamma(q)=2(1-\cos q)\approx q^2$ (difusi) **tetap ada**. Struktur gabungan = **adveksi + difusi**.

Uji propagasi paket (evolusi eksak Fourier, $N=256$):

| | sentroid akhir | kecepatan | massa-mundur |
|---|---|---|---|
| Hermitian ε=0 | 0,0 | 0,000 | 47,5% (simetris = difusi) |
| non-Hermitian ε=0,3 | 27,0 | 0,599 (=2ε ✓) | 0,0% |

Sentroid **bergerak maju di $2\varepsilon$** — arah waktu spektral nyata. Tapi massa-mundur 0% menyesatkan:
itu karena adveksi menggeser paket, **bukan** front tajam. Uji tegas (R3c) = **kebocoran tepi-depan**
$(\text{front} - c\cdot t)$:

| t | K_skew bocor | gelombang-2 sejati bocor |
|---|---|---|
| 6,8 | +20,9 | +18,2 |
| 30,5 | +29,7 | +17,5 |
| 40,0 | +32,0 | +18,0 |

**Diskriminan:** kebocoran K_skew **tumbuh** ($\propto\sqrt t$, ekor difusi) sedangkan gelombang sejati
**tetap** (~18 = lebar awal paket). Ekor difusi K_skew **mendahului** kerucut dengan kecepatan tak-hingga
— patologi difusi R3c, kini hanya condong satu arah.

## 4. Verdict jujur
- ✅ **Arah waktu lahir dari operator** (bukan orde-lahir) — kontribusi konseptual asli PDF, tervalidasi.
  Ini melengkapi jalur R3: ada cara memberi *arah* waktu tanpa causal-set.
- ✗ **Bukan kerucut cahaya Lorentzian.** Bagian imajiner memberi adveksi (drift), bukan hiperbolisitas;
  difusi $\Gamma\approx q^2$ tak terhapus → kecepatan sinyal tak-hingga, tak ada kerucut sejati.
- **Diagnosis:** $K_{\rm skew}$ adalah operator **orde-1 dalam waktu** (seperti Schrödinger/adveksi);
  Lorentzian sejati butuh operator **orde-2** ($\partial_\tau^2$, R3c) dengan kerucut karakteristik.
  Menambahkan bagian imajiner ke Laplacian tak mengubah orde-waktunya.

## 5. Nilai bagi teori kita
1. **Arah waktu spektral** = jembatan sah antara Panah Tunggal (Fase C, arah termodinamik) dan
   struktur operator — cara ketiga memberi arah (selain entropi & orde-lahir).
2. **Konvergen dengan temuan R3c:** kedua jalur independen (causal-set & operator non-Hermitian)
   menuju kesimpulan sama — **kerucut/hiperbolisitas orde-2 adalah syarat tak-tergantikan** Lorentzian;
   arah saja (drift, entropi, Im-spektrum) tak cukup.
3. **Metrik spektral embedding** $g_{\mu\nu}=\sum_k\lambda_k^{-1}\partial_\mu\psi_k\partial_\nu\psi_k$
   (PDF hal. 15,21,36) = alat konkret yang **belum** kita pakai; layak diuji pada hasil T8d (§ agenda).

## 6. Agenda lanjutan
- **R3-WHI-b:** perbaiki mekanisme — pakai $K_{\rm skew}$ pada operator **orde-2** ($\partial_\tau^2 u = -L u + $
  suku antisimetri) dan cek apakah kerucut muncul; atau koreksi orde-2 pada mode berpasangan.
- **Metrik spektral:** hitung $g_{\mu\nu}$ eksplisit dari mode eigen bola-3D T8d; uji tanda & dimensi.
- **Tetap:** R3e (kerucut intrinsik dari T8d tak-teratur + jarak-graf R3b) sebagai jalur utama Lorentzian.

## 7. Reproduksibilitas
- `ring_ops(N)` — $L=2I-A$, $K_{\rm skew}$ hopping berarah antisimetri.
- Dispersi eksak $\lambda(q)=2(1-\cos q)+2i\varepsilon\sin q$; verifikasi vs `np.linalg.eigvals`.
- `evolve(N,eps,T,nsteps)` — evolusi paket Fourier; `front_leak(...)` — kebocoran tepi-depan vs kerucut.
- Kontras: gelombang orde-2 $\partial_\tau^2u=c^2\nabla^2u$ (R3c-style).
- Figur: sig_R3WHI_kskew.png (a=dispersi λ(q)=Γ+iω, b=kebocoran tepi-depan K_skew vs gelombang sejati).
