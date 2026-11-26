#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verif_spekulatif.py — X-PROPULSION FASE 1, jalur spekulatif.
Verifikasi numerik + simbolik semua orde besaran di jalur_spekulatif_x_propulsion.md.

Blok A : propulsi gradien-informasi entropik (Verlinde 2011 / Jacobson 1995)
Blok B : mekanisme inersia-emergen (PSI/SIG; pembanding: entropic inertia, quantised inertia)

Semua konstanta dari scipy.constants (CODATA). Identitas kunci dicek SymPy.
Output: baris 'nama = nilai' (disalin apa adanya ke dokumen) + hasil_spekulatif.csv.
"""
import numpy as np
import sympy as sp
from scipy import constants as K
import csv

c     = K.c
hbar  = K.hbar
kB    = K.k
G     = K.G
ln2   = np.log(2.0)
lP    = np.sqrt(hbar * G / c**3)          # panjang Planck
g0    = K.g                                # 9.80665 m/s^2

out = {}
def rec(name, val, unit=""):
    out[name] = (val, unit)
    print(f"{name} = {val:.6e} {unit}")

print("=" * 72)
print("BLOK A — PROPULSI GRADIEN-INFORMASI ENTROPIK")
print("=" * 72)

# A1. Suhu Unruh layar pada percepatan g (kalibrasi Verlinde: k_B T = hbar a/(2 pi c))
T_U_g = hbar * g0 / (2 * np.pi * c * kB)
rec("A1_T_Unruh(g=9.80665)", T_U_g, "K")

# A2. Identitas kalibrasi Verlinde (SymPy): T_U * dS/dx = m a  (eksak)
a_s, m_s, c_s, hb_s, kB_s = sp.symbols("a m c hbar k_B", positive=True)
T_U_sym  = hb_s * a_s / (2 * sp.pi * c_s * kB_s)
dSdx_sym = 2 * sp.pi * kB_s * m_s * c_s / hb_s        # postulat Verlinde utk massa uji m
resid = sp.simplify(T_U_sym * dSdx_sym - m_s * a_s)
print(f"A2_identitas_Verlinde_residual_SymPy = {resid}   (0 = lolos)")
assert resid == 0

# A3. Model minimal manipulasi layar: F = T_s dS/dx ~ T_s (N k_B ln2)/l ;
#     daya perawatan (bit meluruh dgn umur tau, hapus-tulis ulang @ suhu register T_reg):
#     P = N k_B T_reg ln2 / tau  =>  F/P = (T_s/T_reg) * (tau/l).
Ts_s, Tr_s, tau_s, l_s, N_s = sp.symbols("T_s T_reg tau l N", positive=True)
F_sym = Ts_s * N_s * kB_s * sp.log(2) / l_s
P_sym = N_s * kB_s * Tr_s * sp.log(2) / tau_s
FP = sp.simplify(F_sym / P_sym)
print(f"A3_F_per_P_simbolik = {FP}   (harus (T_s/T_reg)*(tau/l))")
assert sp.simplify(FP - (Ts_s / Tr_s) * (tau_s / l_s)) == 0

# A4. Kasus register==layar (bayar Landauer pada suhu layar): T tercoret, F/P = tau/l
FP_sama = sp.simplify(F_sym / (N_s * kB_s * Ts_s * sp.log(2) / tau_s))
print(f"A4_F_per_P_suhu_sama = {FP_sama}   (suhu tercoret, analog identitas 3.6 Fase 0)")
assert sp.simplify(FP_sama - tau_s / l_s) == 0

# A5. Angka: kopling penuh alpha=1, layar ambien T_s = T_U(g), register 300 K,
#     tau = 1 s, l = 1 m  ->  F/P
T_reg = 300.0
tau, ell = 1.0, 1.0
FP_num = (T_U_g / T_reg) * (tau / ell)
rec("A5_F_per_P(alpha=1,T_s=T_U(g),T_reg=300K,tau=1s,l=1m)", FP_num, "N/W")
rec("A5_rasio_thd_roket_foton", FP_num / (1.0 / c), "-")

# A6. Gaya per bit tertulis-berkelanjutan pada layar ambien: F_bit = T_U k_B ln2 / l
F_bit = T_U_g * kB * ln2 / ell
rec("A6_F_per_bit_sustained(l=1m)", F_bit, "N/bit")
N_1N = 1.0 / F_bit
rec("A6_N_bit_untuk_1N", N_1N, "bit")
E_tulis_300K = N_1N * kB * T_reg * ln2
rec("A6_biaya_tulis_N_bit_@300K", E_tulis_300K, "J")
mc2_1000 = 1000.0 * c**2
rec("A6_rasio_biaya_thd_mc2_1000kg", E_tulis_300K / mc2_1000, "-")

# A7. Syarat menang lawan roket foton: (T_s/T_reg)(tau/l) > 1/c
tau_per_l_perlu = (T_reg / T_U_g) / c
rec("A7_tau_per_l_perlu(T_s=T_U(g),T_reg=300K)", tau_per_l_perlu, "s/m")
rec("A7_tau_per_l_perlu_dlm_tahun_per_m", tau_per_l_perlu / K.year, "yr/m")

# A8. Percepatan agar T_U = 300 K (layar 'panas' tanpa rasio suhu merugikan)
a_300K = 2 * np.pi * c * kB * T_reg / hbar
rec("A8_percepatan_untuk_T_U=300K", a_300K, "m/s^2")

# A9. Residu fisika-MAPAN: gravitasi kalor-buang.
#     Wahana M=1000 kg menimbun kalor Landauer E=P*t (P=1 MW, t=1 tahun) pada
#     jarak d=10 m asimetris; gaya gravitasi timbal-balik pada wahana:
P_mw, t_yr, d_off = 1.0e6, K.year, 10.0
m_heat = P_mw * t_yr / c**2
F_grav = G * 1000.0 * m_heat / d_off**2
rec("A9_massa_kalor_1MW_1yr", m_heat, "kg")
rec("A9_F_gravitasi_kalor(d=10m,M=1000kg)", F_grav, "N")
rec("A9_rasio_thd_P_per_c(1MW)", F_grav / (P_mw / c), "-")

print()
print("=" * 72)
print("BLOK B — INERSIA-EMERGEN (PSI/SIG)")
print("=" * 72)

# B1. Demonstrasi mesin: massa efektif dari kelengkungan dispersi graf.
#     Rantai-siklik tight-binding N node, bobot-tepi (hopping) J:
#     omega(k) = (2J/hbar)(1-cos k a) -> m_eff = hbar^2/(2 J a^2).
#     Prediksi: gandakan J => m_eff separuh. Uji numerik dari spektrum Laplacian.
def m_eff_ring(N, J, a=1.0):
    # Laplacian ring berbobot J: nilai-eigen 2J(1-cos(2 pi q/N)); ambil kelengkungan
    q = np.arange(N)
    lam = 2 * J * (1 - np.cos(2 * np.pi * q / N))
    # dispersi energi E(k)= lam ; k = 2 pi q /(N a). fit parabola di dasar pita
    k = 2 * np.pi * q / (N * a)
    k = np.where(k > np.pi / a, k - 2 * np.pi / a, k)
    idx = np.argsort(np.abs(k))[:9]          # 9 titik terdekat k=0
    coef = np.polyfit(k[idx], lam[idx], 2)   # lam ~ coef0 k^2
    # E = hbar^2 k^2/(2 m_eff)  =>  m_eff = hbar^2/(2 coef0)  (satuan model: hbar=1)
    return 1.0 / (2 * coef[0])

N_ring = 500
mJ  = m_eff_ring(N_ring, 1.0)
m2J = m_eff_ring(N_ring, 2.0)
rec("B1_m_eff(J=1)_model", mJ, "(satuan-model)")
rec("B1_m_eff(J=2)_model", m2J, "(satuan-model)")
rec("B1_rasio_m(2J)/m(J)", m2J / mJ, "-  (teori: 0.5)")
assert abs(m2J / mJ - 0.5) < 1e-6, "kelengkungan dispersi tidak ~1/J"

# B2. Identitas siklus energi (SymPy): modulasi inersia TIDAK menghemat energi.
#     Siklus: (i) di rehat, m -> m-dm  (panen dm c^2);
#             (ii) percepat ke v:      bayar (m-dm)v^2/2;
#             (iii) pulihkan m di v:   bayar dm c^2 + dm v^2/2  (non-relativistik O(v^2)).
#     Total = m v^2/2 persis (nol penghematan).
v_s, dm_s = sp.symbols("v dm", positive=True)
biaya = -dm_s * c_s**2 + (m_s - dm_s) * v_s**2 / 2 + (dm_s * c_s**2 + dm_s * v_s**2 / 2)
resid2 = sp.simplify(biaya - m_s * v_s**2 / 2)
print(f"B2_residual_siklus_energi_SymPy = {resid2}   (0 = tiada makan siang gratis)")
assert resid2 == 0

# B2b. Versi relativistik penuh: E=gamma m c^2, p=gamma m v; modulasi pada v tetap:
gam = 1 / sp.sqrt(1 - v_s**2 / c_s**2)
dE = sp.simplify(gam * (m_s) * c_s**2 - gam * (m_s - dm_s) * c_s**2)
dp = sp.simplify(gam * m_s * v_s - gam * (m_s - dm_s) * v_s)
print(f"B2b_dE_pulihkan_massa = {dE}  ;  B2b_dp_wajib_disuplai = {dp}")
assert sp.simplify(dE - gam * dm_s * c_s**2) == 0
assert sp.simplify(dp - gam * dm_s * v_s) == 0

# B3. Angka ledger momentum: dm/m = 1e-3 pada m=1000 kg, v=10 km/s
dm_num, v_num = 1.0, 1.0e4
rec("B3_dp_wajib(dm=1kg,v=10km/s)", dm_num * v_num, "kg m/s")

# B4. Biaya informasional modulasi wilayah holografik R=5 m (Bekenstein-Hawking):
#     N_bit = A/(4 lP^2 ln2); biaya tulis-ulang sekali @ T_CMB=2.725 K.
R_mod = 5.0
A_mod = 4 * np.pi * R_mod**2
N_holo = A_mod / (4 * lP**2 * ln2)
rec("B4_N_bit_holografik(R=5m)", N_holo, "bit")
T_cmb = 2.725
E_mod = N_holo * kB * T_cmb * ln2
rec("B4_biaya_tulis_ulang_penuh_@T_CMB", E_mod, "J")
rec("B4_rasio_thd_mc2_1000kg", E_mod / mc2_1000, "-")

# B5. Anggaran daya onboard: P=1 MW selama 1 tahun -> dm maks (E=dm c^2)
dm_max = P_mw * t_yr / c**2
rec("B5_dm_maks(P=1MW,1yr)", dm_max, "kg")
rec("B5_dm_per_m_maks(m=1000kg)", dm_max / 1000.0, "-")

# B6. Dinding eksperimen (nilai literatur, dicetak untuk disalin ke tabel):
eta_micro = 2.7e-15      # MICROSCOPE final 2022, |eta| 1-sigma gabungan
a_gund    = 5e-14        # Gundlach dkk. 2007, hukum kedua Newton teruji sampai a ini
a_mond    = 1.2e-10      # skala MOND / QI
print(f"B6_eta_MICROSCOPE_1sigma = {eta_micro:.1e}")
print(f"B6_a_min_Newton2_lab(Gundlach2007) = {a_gund:.1e} m/s^2")
print(f"B6_a_skala_MOND = {a_mond:.1e} m/s^2")
rec("B6_rasio_a_lab_thd_MOND", a_gund / a_mond, "-")

# B7. Sinyal 'pembeda-dari-nol' beku: gaya anomali di neraca-torsi dekat
#     perangkat 1 MW; residu mapan (A9 diskalakan d=1 m, M_uji=0.01 kg, t=1 hari):
m_heat_1d = P_mw * 86400.0 / c**2
F_anom_mapan = G * 0.01 * m_heat_1d / 1.0**2
rec("B7_residu_mapan_neraca_torsi(1hari,d=1m,m_uji=10g)", F_anom_mapan, "N")
F_torsi_min = 1e-14
print(f"B7_sensitivitas_neraca_torsi_tipikal ~ {F_torsi_min:.0e} N")
rec("B7_margin_deteksi(orde)", F_torsi_min / F_anom_mapan, "-")

print()
print("=" * 72)
print("TULIS hasil_spekulatif.csv")
print("=" * 72)

rows = [
    ["mekanisme", "gaya_per_watt_teoretis", "asumsi_kritis",
     "status_vs_F1-F6", "eksperimen_pembantah_atau_pembatas"],
    ["Roket foton (baseline Fase 0)",
     f"{1/c:.6e} N/W",
     "tiada (fisika MAPAN)",
     "lolos F1-F6; dinding F2",
     "-"],
    ["Residu MAPAN: gravitasi kalor-buang asimetris (1 MW, 1 yr, d=10 m, M=1000 kg)",
     f"{F_grav/P_mw:.6e} N/W (total {F_grav:.2e} N)",
     "tiada; hanya relokasi massa-energi kalor",
     "lolos F1-F6; tak berguna (13 orde di bawah P/c)",
     "tak perlu dibantah"],
    ["Gradien-entropi: tulis bit ke layar holografik, kopling alpha=1, T_layar=T_Unruh(g), tau=1 s, l=1 m",
     f"{FP_num:.6e} N/W",
     "A-S1 layar nyata pembawa momentum; A-S2 kopling bit-register->layar (F3 TAK terpenuhi); A-S3 umur bit tau; A-S4 suhu layar Unruh",
     "F1 bersyarat (butuh medium nyata); F3 GAGAL (tiada Lagrangian/kopling terukur); F6 bersyarat (medium=kerangka)",
     "Kobakhidze 2011 (keadaan-terikat neutron); qBounce hanya kompatibel di limit bebas-dekoherensi sigma>=250 (Schimmoller 2021)"],
    ["Gradien-entropi self-push tanpa mitra momentum eksternal",
     "0 (terlarang)",
     "-",
     "GUGUR F1 (kelas EmDrive)",
     "aksioma kekekalan momentum; tiada eksperimen diperlukan"],
    ["Modulasi inersia-emergen SIG, komposisi/lingkungan-dependen (melanggar EP)",
     "n/a (bukan gaya langsung)",
     "B-S1 materi=paket eksitasi graf; B-S2 m_eff termodulasi lewat bobot-tepi/spektrum; kopling ke komposisi",
     "F1/F4 bersyarat; kelas terbantah bila |eta|>2.7e-15",
     f"MICROSCOPE 2022: eta(Ti,Pt)=(-1.5+-2.7)e-15; Gundlach 2007: Newton-2 sampai a={a_gund:.0e} m/s^2"],
    ["Modulasi inersia-emergen SIG, EP-menjaga dengan ledger penuh (dE=gamma dm c^2, dp=gamma dm v)",
     "keuntungan propulsif = 0 (identitas B2)",
     "B-S1..B-S4 (lihat dokumen); modulator = reservoir energi-momentum onboard",
     "lolos F1-F6 tapi TIADA keuntungan: identik dgn membawa propelan",
     "tak terbantah, tapi terbukti nol-manfaat (SymPy B2/B2b)"],
    ["Quantised inertia (McCulloch) sebagai program pembanding",
     "klaim thrust tak tereplikasi independen",
     "modifikasi inersia skala-Hubble via Casimir-horizon",
     "cacat derivasi internal",
     "Renda 2019 (MNRAS 489,881): dua cacat mayor derivasi; Gundlach 2007 menekan modifikasi-inersia lab"],
]
with open("hasil_spekulatif.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
print(f"hasil_spekulatif.csv: {len(rows)-1} baris mekanisme")
print("SEMUA ASSERT LOLOS")
