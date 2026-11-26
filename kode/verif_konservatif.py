#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verif_konservatif.py — Verifikasi FASE 1 jalur konservatif X-Propulsion.
Langkah 1: Mesin buang-Landauer (Landauer exhaust drive).
Langkah 2: Demon Maxwell fotonik (rektifikasi fluktuasi radiasi lingkungan).

Semua angka di jalur_konservatif_x_propulsion.md disalin dari output skrip ini.
Konstanta: scipy.constants (CODATA). Identitas kunci dicek simbolik (SymPy).
"""
import numpy as np
from scipy import constants as C

k_B   = C.k            # J/K
c     = C.c            # m/s
sigma = C.sigma        # Stefan-Boltzmann, W m^-2 K^-4
hbar  = C.hbar
h     = C.h
g0    = C.g            # 9.80665 m/s^2 (untuk konversi Isp konvensional)
ln2   = np.log(2.0)
zeta3 = 1.2020569031595942  # zeta(3)
# rapat energi radiasi: u = a T^4, a = 4 sigma / c
a_rad = 4.0 * sigma / c
# energi rata-rata foton benda-hitam: <E> = [pi^4/(30 zeta(3))] k T
c_mean = np.pi**4 / (30.0 * zeta3)   # = 2.701...

ok = True
def chk(nama, cond):
    global ok
    status = "LOLOS" if cond else "GAGAL"
    if not cond: ok = False
    print(f"[{status}] {nama}")

print("="*72)
print("BAGIAN A — Reproduksi angka kunci Fase 0 (sanity terhadap dinding beku)")
print("="*72)
E_bit_300 = k_B*300.0*ln2
p_bit_300 = E_bit_300/c
F_per_MW  = 1e6/c
R_max_1MW = 1e6/E_bit_300
print(f"kT ln2 @300K            = {E_bit_300:.6e} J")
print(f"p per bit @300K         = {p_bit_300:.6e} kg m/s")
print(f"F=P/c per MW            = {F_per_MW:.6e} N")
print(f"R_max @1MW,300K         = {R_max_1MW:.6e} bit/s")
chk("kT ln2 @300K = 2.870979e-21", abs(E_bit_300/2.870979e-21 - 1) < 1e-6)
chk("p_bit @300K = 9.576555e-30",  abs(p_bit_300/9.576555e-30 - 1) < 1e-6)
chk("P/c @1MW = 3.335641e-03",     abs(F_per_MW/3.335641e-03 - 1) < 1e-6)
chk("R_max @1MW = 3.483133e26",    abs(R_max_1MW/3.483133e26 - 1) < 1e-6)

print()
print("="*72)
print("BAGIAN B — LEMA L1 (batas-atas mesin buang-Landauer): cek simbolik")
print("="*72)
import sympy as sp
P_s, T_s, kB_s, c_s, eta_s, R_s = sp.symbols('P T k_B c eta R', positive=True)
# Mesin: hapus R bit/s, tiap bit buang kalor k T ln2, dipancarkan dg kolimasi eta<=1
F_mesin = eta_s * R_s * kB_s * T_s * sp.log(2) / c_s
# Anggaran daya: P = R kT ln2 (seluruh daya dipakai menghapus)
F_sub = F_mesin.subs(R_s, P_s/(kB_s*T_s*sp.log(2)))
resid = sp.simplify(F_sub - eta_s*P_s/c_s)
print(f"F_mesin(R=P/kTln2) - eta*P/c = {resid}  (harus 0)")
chk("Identitas L1: F = eta*P/c, suhu & bit tercoret", resid == 0)
# eta <= 1 -> F <= P/c  (bukti ketaksamaan: eta = <cos theta> <= 1 elementer)
# Faktor Lambertian: pemancar datar satu-sisi, <cos> berbobot-fluks = 2/3
eta_lambert = sp.Rational(2,3)
th = sp.symbols('theta', positive=True)
# <cos> fluks-berbobot: int cos^2 sin dth / int cos sin dth  di [0,pi/2]
num = sp.integrate(sp.cos(th)**2*sp.sin(th), (th, 0, sp.pi/2))
den = sp.integrate(sp.cos(th)*sp.sin(th),   (th, 0, sp.pi/2))
chk("eta_Lambert = 2/3 (integral simbolik)", sp.simplify(num/den - eta_lambert) == 0)

print()
print("="*72)
print("BAGIAN C — LANGKAH 1: angka mesin buang-Landauer")
print("="*72)
# C1. Thrust per watt
print(f"Thrust/W  kolimasi sempurna (eta=1)   = {1/c:.6e} N/W")
print(f"Thrust/W  Lambertian datar (eta=2/3)  = {2/(3*c):.6e} N/W")
print(f"Thrust/W  radiator isotropik (eta=0)  = 0")
# C2. 'Isp informasional'
# Definisi (i): bit terhapus per satuan impuls, eta=1: R/F = c/(kT ln2)
for T in (300.0, 1000.0, 3.0):
    print(f"Isp_info(i) @T={T:g}K  = {c/(k_B*T*ln2):.6e} bit/(N s)")
# Definisi (ii): impuls per bit = kT ln2/c
print(f"Isp_info(ii) @300K = {p_bit_300:.6e} N s/bit")
# Definisi (iii): kecepatan-buang efektif v_eff = F/(dm/dt); dm/dt = P/c^2
# -> v_eff = eta*c; Isp konvensional = eta*c/g0
print(f"v_eff (eta=1) = c; Isp konvensional = {c/g0:.6e} s")
print(f"v_eff (eta=2/3); Isp konvensional  = {2*c/(3*g0):.6e} s")

# C3. Model radiator Stefan-Boltzmann & suhu operasi
print("\n-- Radiator (epsilon=1) untuk P = 1 MW; F tak bergantung T (L1) --")
print(f"{'T (K)':>8} {'A_rad (m^2)':>14} {'R_bit (bit/s)':>14} {'R/A (bit/s/m^2)':>16} {'F_Lamb (N)':>12}")
Pw = 1e6
for T in (3000.0, 1000.0, 300.0, 100.0, 30.0):
    A = Pw/(sigma*T**4)
    R = Pw/(k_B*T*ln2)
    print(f"{T:8.0f} {A:14.6e} {R:14.6e} {R/A:16.6e} {2*Pw/(3*c):12.6e}")
# monotonisitas metrik terhadap T (tak ada optimum interior):
T_arr = np.array([30.,100.,300.,1000.,3000.])
E_per_bit = k_B*T_arr*ln2                      # naik dg T
A_per_W   = 1.0/(sigma*T_arr**4)               # turun dg T
F_per_A   = (2.0/3.0)*sigma*T_arr**4/c         # naik dg T
chk("E/bit naik monoton dg T",   np.all(np.diff(E_per_bit) > 0))
chk("A/W turun monoton dg T",    np.all(np.diff(A_per_W) < 0))
chk("F/A naik monoton dg T",     np.all(np.diff(F_per_A) > 0))
print(f"F/A radiator Lambertian: @300K = {(2/3)*sigma*300**4/c:.6e} N/m^2 ; "
      f"@3000K = {(2/3)*sigma*3000**4/c:.6e} N/m^2")

# C4. Contoh konkret: wahana dengan komputer 1 MW
print("\n-- Komputer onboard 1 MW (panas WAJIB dibuang bagaimanapun) --")
F_iso   = 0.0
F_lamb  = 2*Pw/(3*c)
F_colli = Pw/c
print(f"Radiator isotropik  : F = {F_iso:.6e} N (0% dari P/c)")
print(f"Radiator datar Lamb.: F = {F_lamb:.6e} N ({100*2/3:.1f}% dari P/c) — GRATIS")
print(f"Kolimator ideal     : F = {F_colli:.6e} N (100.0% dari P/c) — GRATIS")
print(f"Roket foton khusus  : F = {F_colli:.6e} N tapi butuh +1 MW daya EKSTRA")
# CMOS riil vs Landauer: hanya pembukuan, thrust tak berubah (L1)
R_cmos = 1e18   # ~ bit terhapus/s orde komputer 1 MW riil (10^-6 efisiensi Landauer)
print(f"CMOS riil ~{R_cmos:.0e} bit/s vs batas Landauer {R_max_1MW:.3e} bit/s:")
print(f"  rasio efisiensi Landauer ~ {R_cmos/R_max_1MW:.1e}; F tetap eta*P/c (L1)")
# Reversible computing: P turun faktor gamma utk ops sama -> F turun gamma
for gam in (0.1, 0.01):
    print(f"Reversible comp. P->{gam}P: F_gratis -> {gam*F_lamb:.6e} N (turun proporsional)")

print()
print("="*72)
print("BAGIAN D — LANGKAH 2: demon Maxwell fotonik")
print("="*72)
# D1. Sifat medan radiasi lingkungan
T_cmb = 2.725
u_cmb = a_rad*T_cmb**4
n_cmb = (2*zeta3/np.pi**2)*(k_B*T_cmb/(hbar*c))**3
E_mean_cmb = c_mean*k_B*T_cmb
chk("konsistensi u = n*<E> (CMB)", abs(u_cmb/(n_cmb*E_mean_cmb) - 1) < 1e-12)
print(f"CMB T = {T_cmb} K: u = {u_cmb:.6e} J/m^3 ; n = {n_cmb:.6e} m^-3 "
      f"({n_cmb/1e6:.1f} /cm^3) ; <E> = {E_mean_cmb:.6e} J = {c_mean:.4f} kT")
Phi_N = n_cmb*c/4.0     # fluks foton satu-sisi
Phi_E = u_cmb*c/4.0     # fluks energi satu-sisi
print(f"Fluks foton satu-sisi  = {Phi_N:.6e} m^-2 s^-1")
print(f"Fluks energi satu-sisi = {Phi_E:.6e} W/m^2")

# D2. Gaya maksimum demon-layar di bak isotropik:
# depan cermin (tekanan u/3), belakang gerbang-transparan (0) -> F/A = u/3
F_A_demon = u_cmb/3.0
print(f"F/A demon maks (CMB)   = {F_A_demon:.6e} N/m^2")
# verifikasi integral tekanan cermin dari radiasi isotropik = u/3:
mu = sp.symbols('mu', positive=True)
pres = sp.integrate(2*mu**2, (mu, 0, 1))/2  # (u/2) int_0^1 2 mu^2 dmu = u/3
chk("tekanan cermin bak isotropik = u/3 (simbolik)", sp.simplify(pres - sp.Rational(1,3)) == 0)

# D3. Biaya Landauer demon: >= 1 bit per foton-belakang yang digerbangi
# laju ukur minimum = Phi_N (foton sisi belakang) per m^2
def biaya_demon(T_d):  # W/m^2
    return Phi_N*k_B*T_d*ln2
# D4. Faktor untung G = F_demon / (P_d/c): momentum per daya vs roket foton
def G_demon(T_d):
    return F_A_demon/(biaya_demon(T_d)/c)
# bentuk tertutup: G = (4/3)<E>/(k T_d ln2) = (4 c_mean/(3 ln2)) (T_rad/T_d)
K_G = 4*c_mean/(3*ln2)
for T_d in (300.0, 30.0, 14.0, 5.0, 2.725):
    Gnum = G_demon(T_d)
    Gcl  = K_G*T_cmb/T_d
    assert abs(Gnum/Gcl - 1) < 1e-12
    print(f"T_d = {T_d:7.3f} K: biaya = {biaya_demon(T_d):.4e} W/m^2 ; G = {Gnum:.4f}")
T_d_star = K_G*T_cmb
print(f"Konstanta untung K_G = 4<E>/(3 kT ln2 per T) = {K_G:.6f}")
print(f"Ambang T_d* (G=1) untuk CMB = {T_d_star:.4f} K")
chk("Jendela operasi pasif ada: T_cmb < T_d* ?", T_cmb < T_d_star)
print(f"Jendela pasif: T_d dalam ({T_cmb}, {T_d_star:.3f}) K ; "
      f"G_sup (T_d->T_cmb+) = {K_G:.4f} (supremum, TAK tercapai: A_radiator->inf)")
# Pendinginan di bawah T_lingkungan tak menolong: biaya efektif per bit
# = k T_r ln2 dg T_r suhu radiator akhir > T_cmb (entropi mendarat di T_r).
# -> G < K_G mutlak. (bukti di dokumen, Teorema T3)

# D5. Besaran absolut demon-CMB
A_km2 = 1e6
print(f"Demon-CMB 1 km^2: F = {F_A_demon*A_km2:.6e} N ; "
      f"biaya @T_d=5K = {biaya_demon(5.0)*A_km2:.4e} W")

# D6. Matahari di 1 AU: layar pasif vs demon
S_sun = 1361.0
F_A_sail_abs = S_sun/c        # layar serap
F_A_sail_ref = 2*S_sun/c      # cermin ideal
T_sun = 5772.0
E_mean_sun = c_mean*k_B*T_sun
Phi_N_sun = S_sun/E_mean_sun  # fluks foton surya
print(f"Layar pasif 1 AU: serap {F_A_sail_abs:.6e} ; cermin {F_A_sail_ref:.6e} N/m^2")
print(f"Fluks foton surya = {Phi_N_sun:.6e} m^-2 s^-1 ; <E> = {E_mean_sun:.4e} J")
# Berkas searah: strategi gerbang c {pantul, lolos}; pantul-semua = cermin pasif
# adalah optimum; demon menambah biaya ukur > 0 -> demon < pasif. (Teorema T4)
biaya_demon_sun = Phi_N_sun*k_B*300.0*ln2
print(f"Biaya demon surya @T_d=300K = {biaya_demon_sun:.4e} W/m^2 "
      f"(thrust-ekuiv {biaya_demon_sun/c:.3e} N/m^2) — murni kerugian vs cermin")
# komponen kontra-propagasi di 1 AU ~ hanya CMB: tambahan maks u_cmb/3
print(f"Tambahan maks rektifikasi di 1 AU (kontra-fluks=CMB) = {F_A_demon:.3e} N/m^2 "
      f"= {F_A_demon/F_A_sail_ref:.3e} x layar cermin")
# D7. Perbandingan lintas-mekanisme
print(f"\nRasio layar-surya/demon-CMB per m^2 = {F_A_sail_ref/F_A_demon:.3e}")
print(f"Radiator anisotropik onboard (Lamb., P/A=1361 W/m^2 setara): "
      f"F/A = {2*S_sun/(3*c):.3e} N/m^2 — sumber dayanya ONBOARD (bayar penuh)")

print()
print("="*72)
print("BAGIAN E — Ketaksamaan neto demon (Teorema T3) : cek numerik menyeluruh")
print("="*72)
# F_total per daya onboard: (G(T_d) ) vs 1 (roket foton) ; G>1 <=> T_d < K_G*T_rad
Ts = np.linspace(T_cmb*1.0001, 400, 4000)
G = K_G*T_cmb/Ts
chk("G > 1 tepat bila T_d < T_d* (numerik 4000 titik)",
    np.all((G > 1) == (Ts < T_d_star)))
# Konsistensi hukum-2 (F4): produksi entropi >= 0 di jendela untung:
# per foton digerbangi: entropi reset +k ln2 di T_d; foton CMB hanya
# dipantulkan/diloloskan (elastis) -> dS_total = k ln2 > 0. Siklus lengkap OK.
print("Produksi entropi per operasi gerbang = +k ln2 > 0 (reset dibayar) -> F4 aman")

print()
print("="*72)
print(f"VONIS SKRIP: {'SEMUA CEK LOLOS' if ok else 'ADA CEK GAGAL'}")
print("="*72)
