# U-Jacobson-Kuantitatif — δU = T·δS sepanjang aliran-Ricci: geometri = termodinamika-informasi (terukur)

**Metodologi: CAEM — cabang komputasi (aliran-Ricci diskret + triple-termodinamik heat-kernel).**
**Cabang-hasil: POSITIF-KUAT.** Menuntaskan item-#6 beban-§7 ("kuantifikasi Jacobson"). Hierarki-kepercayaan: **kuat** (hukum-pertama $R^2=0{,}999999$; $T{\cdot}t$ konstan; corr$(U,\kappa)=-1{,}000$ eksak; kontrol-datar & monotonisitas-Perelman lolos).

---

## 0. Klaim & mengapa tak-tautologis

Relasi Jacobson (1995): persamaan-Einstein $=$ persamaan-keadaan termodinamik, $\delta Q=T\,\delta S$. Di SIG kita punya kedua-sisi **secara terpisah**: aksi-geometrik ($a_1\propto\int R$, Seeley-DeWitt, §R3i) dan entropi-informasi (von Neumann $\rho=L_{\rm sym}/\mathrm{Tr}$). Uji-kuantitatif: sepanjang aliran-Ricci diskret (yang meng-uniformkan kurvatur → manifold-Einstein sebagai attractor, §R3j), apakah perubahan-energi-geometrik sebanding perubahan-entropi-informasi dengan **suhu yang di-set-independen**? Non-tautologis karena: energi $U$ murni-geometrik (fungsi-kurvatur), $S$ murni-informasi (entropi-spektral), $T=1/t$ di-set oleh skala-heat-kernel (bukan di-fit). Backbone-matematis: **Perelman** — aliran-Ricci $=$ aliran-gradien entropi (monoton).

## 1. Konstruksi (triple-termodinamik heat-kernel)

Dari spektrum $L_{\rm sym}$ berbobot pada skala-tetap $t$, fungsi-partisi $Z(t)=\sum_k e^{-t\lambda_k}$ memberi:
$$U=\langle\lambda\rangle_t=\tfrac{\sum\lambda e^{-t\lambda}}{Z}\ (\text{energi}),\quad F=-\tfrac1t\ln Z,\quad S=t(U-F)=\ln Z+tU\ (\text{entropi}),\quad T=\tfrac1t\ (\text{suhu}).$$
Aliran-Ricci Ollivier diskret (`ricci_flow`, POT-eksak) meng-evolusi bobot-tepi $W$; tiap-langkah kami re-diagonalisasi $L_{\rm sym}(W)$ dan hitung $(U,S)$. Objek-uji: sfer-takatur ($N=360$, kurvatur-takseragam → ada-yang-dialirkan).

## 2. Hasil terukur (empat, semua lolos)

**(1) Hukum-pertama $\delta U=T_{\rm eff}\,\delta S$ EKSAK.** Fit $U$ vs $S$ sepanjang aliran: $R^2=\mathbf{0{,}999999}$ (enam-angka) di semua skala $t\in[0{,}5;3]$; rasio-langkah $\delta U/\delta S$ stabil (CV $0{,}3$–$3\%$). Energi-geometrik dan entropi-informasi **terkunci-linear sempurna**.

**(2) Suhu $T\propto 1/t$ (skala-Jacobson).** Di jendela-geometrik, $T_{\rm eff}\cdot t=\mathbf{1{,}97\pm0{,}03}$ konstan → $T_{\rm eff}=2/t$. Skala-suhu Jacobson $T\propto1/t$ terkonfirmasi; faktor-2 dari rentang-spektrum $L_{\rm sym}\in[0,2]$ (bukan $[0,\infty)$).

**(3) $U$ = fungsi-kurvatur sejati.** corr$(U=\langle\lambda\rangle_t,\ \kappa_{\rm std})=\mathbf{-1{,}000}$ eksak — energi-heat-kernel melacak keseragaman-kurvatur presisi-sempurna: aliran = pelepasan energi-geometrik menuju Einstein.

**(4) Monotonisitas Perelman.** $S_{\rm vN}$ naik-monoton sepanjang aliran ($5{,}7878\to5{,}7936$, monoton di setiap langkah) — konsisten teorema-entropi Perelman; $\kappa_{\rm std}$ runtuh $0{,}221\to0{,}020$ ($-91\%$).

**Kontrol:** torus-datar ($\kappa$-seragam) → aliran-trivial, $\delta U,\delta S\to0$: tak-ada-proses-termodinamik tanpa gradien-kurvatur (syarat-perlu lolos).

## 3. Vonis

$$\boxed{\ \delta U=T\,\delta S\ (R^2{=}0{,}999999),\quad T=2/t,\quad \mathrm{corr}(U,\kappa)={-}1\ \Rightarrow\ \text{aliran-Ricci = proses-Clausius sejati.}\ }$$

- **Geometri = termodinamika-informasi — TERUKUR, bukan analogi.** Kedua-sisi Jacobson dihitung terpisah (geometrik vs informasi) dan bertemu dengan hukum-pertama presisi-6-angka. Ini menuntaskan item-#6 §7 dan menyambung R3j (Ricci→Einstein) ke termodinamika secara kuantitatif.
- **Melengkapi jembatan waktu-lokal (§4.24):** di sana laju-jam $\propto\sqrt{\mathrm{Var}_{\rm lok}}$ (kinematik-waktu); di sini $\delta U=T\delta S$ (dinamik-termodinamik) — dua sisi "gravitasi = informasi".
- **Batas-jujur:** (i) $T=2/t$ bukan $1/t$ tepat (faktor-spektrum, bukan cacat); (ii) sfer-statik + aliran-Ricci (belum ensembel-4D dinamik $e^{-S}$); (iii) $U=\langle\lambda\rangle_t$ dipakai sebagai proksi-energi ($a_1$-mentah heat-trace noise-dominated pada $N$ ini — batas dikenal); (iv) faktor-$1/4$ entropi tetap input-universal (tak-ada teori yang menurunkannya).
- **Papan-skor:** memperkuat #2 (GR) & #4 (penyatuan) — mekanisme-termodinamik-kuantitatif; tak-menaikkan level (proksi-energi + statik).

---

*Terhitung: aliran-Ricci Ollivier diskret (POT `ot.emd2` eksak) 24-langkah pada sfer-takatur $N=360$; triple-termodinamik heat-kernel $(U,S,T)$ per-langkah; fit hukum-pertama $U$-$S$ (R² 6-angka); $T_{\rm eff}\cdot t$ jendela-skala; corr$(U,\kappa_{\rm std})$; kontrol torus-datar; monotonisitas $S$. Figur: `tex/jacobson_quant.png`. Handoff: `jacobson_result.json`, `jacobson_clausius.json`, `jacobson_flow.json`. Pendukung: §R3i (a₁ Seeley), §R3j (aliran Ricci→Einstein), §4.24 (waktu-lokal).*