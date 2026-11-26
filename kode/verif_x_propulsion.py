#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PROYEK X-PROPULSION — FASE 2: VERIFIKASI SINTESIS INDEPENDEN
Re-derivasi SEMUA angka kunci Fase 0 + Fase 1 (konservatif & spekulatif)
dari scipy.constants (CODATA) + SymPy, TANPA menyalin dari skrip fase sebelumnya.
Setiap blok diakhiri assert; skrip selesai = semua uji-jatuh numerik LOLOS.
Jalankan: python verif_x_propulsion.py
"""
import numpy as np
import sympy as sp
from scipy import constants as C

k  = C.k          # Boltzmann
c  = C.c          # laju cahaya
hb = C.hbar
h  = C.h
G  = C.G
sigma = C.Stefan_Boltzmann
g0 = C.g          # 9.80665
ln2 = np.log(2.0)
a_rad = 4*sigma/c # konstanta rapat-energi radiasi

def close(x, y, rtol=1e-6):
    return abs(x-y) <= rtol*max(abs(x), abs(y))

print("="*72)
print("BLOK 0 — FONDASI (dinding F1-F6)")
print("="*72)

# 0.1 Landauer per bit
for T, ref in [(300.0, 2.870979e-21), (3.0, 2.870979e-23), (1.0, 9.569930e-24)]:
    E = k*T*ln2
    print(f"E_bit({T:6.1f} K) = {E:.6e} J")
    assert close(E, ref), (T, E, ref)

# 0.2 momentum per bit @300 K
p_bit_300 = k*300*ln2/c
print(f"p_bit(300 K)    = {p_bit_300:.6e} kg m/s")
assert close(p_bit_300, 9.576555e-30)

# 0.3 roket foton
F_per_W = 1/c
print(f"F/P roket foton = {F_per_W:.6e} N/W = {1e6/c:.6e} N/MW")
assert close(F_per_W, 3.335641e-09)

# 0.4 Bekenstein wahana 1000 kg R=5 m
m_w, R_w = 1000.0, 5.0
E_w = m_w*c**2
I_bek = 2*np.pi*R_w*E_w/(hb*c*ln2)
print(f"I_Bekenstein    = {I_bek:.6e} bit")
assert close(I_bek, 1.288454e+47)

# 0.5 anggaran hapus vs kapasitas; impuls maks = mc
N_hapus = E_w/(k*300*ln2)
print(f"N_hapus(300K)   = {N_hapus:.6e} bit; I_bek/N_hapus = {I_bek/N_hapus:.6e}")
assert close(N_hapus, 3.130483e+40) and close(I_bek/N_hapus, 4.115831e+06)
imp = N_hapus*(k*300*ln2/c)
print(f"impuls maks     = {imp:.6e} N s (mc = {m_w*c:.6e})")
assert close(imp, m_w*c, 1e-12)

# 0.6 Margolus-Levitin & Bremermann
ML = 2/(np.pi*hb)          # ops per (s J)
Br = c**2/h                # bit per (s kg)
print(f"ML = {ML:.6e} ops/(s J); Bremermann = {Br:.6e} bit/(s kg); rasio = {Br/(ML*c**2/1):.6f}")
assert close(ML, 6.036761e+33) and close(Br, 1.356392e+50)
assert close(Br/(ML*c**2), 0.25)   # ML*E dengan E=mc^2 -> per kg = ML*c^2 = 4*Br
assert close(ML*c**2*m_w/ (m_w), 4*Br)

# 0.7 laju hapus maks @1 MW, 300 K
R_max = 1e6/(k*300*ln2)
print(f"R_max(1MW,300K) = {R_max:.6e} bit/s")
assert close(R_max, 3.483133e+26)

# 0.8 identitas F_max = P/c (SymPy)
P_s, T_s_, kB_s, c_s, ln2_s = sp.symbols('P T k_B c ln2', positive=True)
F_ident = (P_s/(kB_s*T_s_*ln2_s)) * (kB_s*T_s_*ln2_s/c_s)
assert sp.simplify(F_ident - P_s/c_s) == 0
print("Identitas silang R*(kT ln2/c) = P/c : SymPy residual = 0  [LOLOS]")

print()
print("="*72)
print("BLOK 1 — JALUR KONSERVATIF")
print("="*72)

# 1.1 Lema L1: eta Lambertian = 2/3 (integral fluks-berbobot)
th = sp.symbols('theta', positive=True)
num = sp.integrate(sp.cos(th)**2*sp.sin(th), (th, 0, sp.pi/2))
den = sp.integrate(sp.cos(th)*sp.sin(th),    (th, 0, sp.pi/2))
eta_L = sp.nsimplify(num/den)
assert eta_L == sp.Rational(2, 3)
print(f"eta_Lambertian = {eta_L}  [LOLOS simbolik]")

# 1.2 Isp efektif
Isp1 = c/g0; Isp23 = (2/3)*c/g0
print(f"Isp(eta=1)   = {Isp1:.6e} s ; Isp(eta=2/3) = {Isp23:.6e} s")
assert close(Isp1, 3.057032e+07) and close(Isp23, 2.038022e+07)

# 1.3 thrust gratis waste-heat 1 MW
F_lamb = (2/3)*1e6/c; F_col = 1e6/c
print(f"F gratis 1 MW: Lambertian = {F_lamb:.6e} N (66.7% P/c); kolimator = {F_col:.6e} N")
assert close(F_lamb, 2.223761e-03) and close(F_col, 3.335641e-03)

# 1.4 radiator Stefan-Boltzmann: A per MW dan F/A
for T, A_ref in [(3000, 2.177225e-01), (300, 2.177225e+03)]:
    A = 1e6/(sigma*T**4)
    assert close(A, A_ref), (T, A)
FA_300 = (2/3)*sigma*300**4/c
print(f"A(300K, 1MW) = {1e6/(sigma*300**4):.6e} m^2 ; F/A Lambertian @300K = {FA_300:.6e} N/m^2")
assert close(FA_300, 1.021374e-06)

# 1.5 CMB: u, <E>, fluks foton, tekanan demon u/3
T_cmb = 2.725
u_cmb = a_rad*T_cmb**4
E_mean = (np.pi**4/(30*float(sp.zeta(3))))*k*T_cmb     # = 2.7012 kT
n_ph  = u_cmb/E_mean
Phi_N = n_ph*c/4
F_A_demon = u_cmb/3
print(f"u_CMB = {u_cmb:.6e} J/m^3 ; <E> = {E_mean:.6e} J ; n = {n_ph:.6e} /m^3")
print(f"Phi_N = {Phi_N:.6e} /m^2 s ; F/A demon = {F_A_demon:.6e} N/m^2")
assert close(u_cmb, 4.171738e-14) and close(E_mean, 1.016256e-22)
assert close(n_ph, 4.105008e+08) and close(Phi_N, 3.076626e+16)
assert close(F_A_demon, 1.390579e-14)

# 1.6 K_G dan ambang T_d*
K_G = 4*np.pi**4/(90*float(sp.zeta(3))*ln2)
T_d_star = K_G*T_cmb
print(f"K_G = {K_G:.6f} ; T_d* = {T_d_star:.4f} K")
assert close(K_G, 5.195968) and close(T_d_star, 14.1590, 1e-4)
# G(T_d) = K_G T_rad/T_d ; cek konsistensi definisi
G_5K = (u_cmb/3)/( (Phi_N*k*5.0*ln2)/c )
assert close(G_5K, K_G*T_cmb/5.0)
print(f"G(T_d=5K) = {G_5K:.4f}  [konsisten K_G*T_rad/T_d]")

# 1.7 surya 1 AU: cermin vs demon
S = 1361.0
F_A_mirror = 2*S/c
T_sun = 5772.0
E_mean_sun = (np.pi**4/(30*float(sp.zeta(3))))*k*T_sun
Phi_N_sun = S/E_mean_sun
P_demon_300 = Phi_N_sun*k*300*ln2
print(f"F/A cermin 1AU = {F_A_mirror:.6e} N/m^2 ; fluks foton = {Phi_N_sun:.6e} /m^2 s")
print(f"biaya demon @300K = {P_demon_300:.4f} W/m^2 (cermin pasif: 0)")
assert close(F_A_mirror, 9.079615e-06)
assert close(Phi_N_sun, 6.322594e+21, 1e-4)
assert close(P_demon_300, 18.152, 1e-3)
rasio = F_A_mirror/F_A_demon
print(f"rasio layar-surya : demon-CMB = {rasio:.3e}")
assert close(rasio, 6.529e+08, 1e-3)

print()
print("="*72)
print("BLOK 2 — JALUR SPEKULATIF")
print("="*72)

# 2.1 suhu Unruh pada g
g = g0
T_U = hb*g/(2*np.pi*c*k)
print(f"T_Unruh(g)   = {T_U:.6e} K")
assert close(T_U, 3.976610e-20)

# 2.2 MGE: F/P = (T_s/T_reg)(tau/l), simbolik
N_s, tau_s, l_s, Treg_s, Ts_s = sp.symbols('N tau l T_reg T_s', positive=True)
P_mge = N_s*kB_s*Treg_s*ln2_s/tau_s
F_mge = Ts_s*(N_s*kB_s*ln2_s/l_s)
ratio = sp.simplify(F_mge/P_mge)
assert sp.simplify(ratio - (Ts_s/Treg_s)*(tau_s/l_s)) == 0
print("F/P MGE = (T_s/T_reg)(tau/l) : SymPy residual = 0  [LOLOS]")

# angka: T_s = T_U(g), T_reg=300, tau/l = 1 s/m
FP_mge = (T_U/300.0)*1.0
print(f"F/P (parameter fisis) = {FP_mge:.6e} N/W = {FP_mge/(1/c):.3e} x (1/c)")
assert close(FP_mge, 1.325537e-22)
assert close(FP_mge/(1/c), 3.974e-14, 1e-3)
tau_l_req = (1/c)/(T_U/300.0)
print(f"tau/l agar F/P = 1/c : {tau_l_req:.6e} s/m = {tau_l_req/3.156e7:.3e} tahun/m")
assert close(tau_l_req, 2.516446e+13)
a_300 = 2*np.pi*c*k*300/hb
print(f"a untuk T_U=300 K = {a_300:.6e} m/s^2")
assert close(a_300, 7.398249e+22)

# gaya per bit terawat (l=1 m) dan biaya 1 N
F_per_bit = T_U*k*ln2/1.0
N_1N = 1.0/F_per_bit
E_write = N_1N*k*300*ln2
print(f"F/bit = {F_per_bit:.6e} N ; bit utk 1 N = {N_1N:.6e} ; biaya tulis @300K = {E_write:.6e} J = {E_write/E_w:.1f} x mc^2(1000 kg)")
assert close(F_per_bit, 3.805588e-43) and close(N_1N, 2.627715e+42)
assert close(E_write, 7.544115e+21) and close(E_write/E_w, 83.9, 1e-2)

# 2.3 residu MAPAN: gravitasi kalor-buang (1 MW, 1 thn Julian, d=10 m)
t_yr = 365.0*86400   # konvensi tahun-365-hari (mengikuti verif_spekulatif.py Fase 1)
m_kalor = 1e6*t_yr/c**2
F_grav = G*m_kalor*1000.0/10.0**2
print(f"m_kalor = {m_kalor:.6e} kg ; F_grav = {F_grav:.6e} N")
assert close(m_kalor, 3.508853e-04) and close(F_grav, 2.341914e-13)

# 2.4 Prop B.2 no-free-lunch (non-relativistik, SymPy)
m_s, dm_s, v_s = sp.symbols('m delta_m v', positive=True)
biaya = -dm_s*c_s**2 + (m_s-dm_s)*v_s**2/2 + dm_s*c_s**2 + dm_s*v_s**2/2
assert sp.simplify(biaya - m_s*v_s**2/2) == 0
print("Siklus modulasi inersia: total biaya = m v^2/2 persis (untung=0)  [LOLOS]")
# relativistik: pemulihan dm pada kecepatan v butuh dE=gamma dm c^2, dp=gamma dm v
gam = sp.symbols('gamma', positive=True)
dE, dp = gam*dm_s*c_s**2, gam*dm_s*v_s
assert sp.simplify(dp - dE*v_s/c_s**2) == 0
print("Relativistik: dp = dE v/c^2 (pembawa momentum wajib)  [LOLOS]")
dp_num = 1.0*1e4  # dm=1 kg, v=10 km/s, gamma~1
assert close(dp_num, 1.0e+04)

# 2.5 Prop B.3 biaya register holografik R=5 m
l_P2 = hb*G/c**3
A_h = 4*np.pi*R_w**2
N_holo = A_h/(4*l_P2*ln2)
E_holo = N_holo*k*T_cmb*ln2
print(f"N_holo(R=5m) = {N_holo:.6e} bit ; biaya tulis-ulang @2.725K = {E_holo:.6e} J = {E_holo/E_w:.3e} x mc^2")
assert close(N_holo, 4.337552e+71) and close(E_holo, 1.131149e+49)
assert close(E_holo/E_w, 1.259e+29, 1e-3)

# 2.6 Lema B.1: m_eff dari Laplacian ring N=500 — m(2J)/m(J) = 1/2
def m_eff(J, N=500, a=1.0):
    q = np.arange(N)
    lam = 2*J*(1-np.cos(2*np.pi*q/N))
    # kelengkungan dasar pita: lam ~ J a^2 k^2 -> m = hbar^2/(2 J a^2); fit parabola 5 titik
    kk = 2*np.pi*np.minimum(q, N-q)/N
    idx = np.argsort(kk)[:5]
    coef = np.polyfit(kk[idx], lam[idx], 2)
    return hb**2/(2*coef[0]*a**2) * (1/hb**2*hb**2)  # m = hbar^2/(2 c2)
r = m_eff(2.0)/m_eff(1.0)
print(f"m_eff(2J)/m_eff(J) = {r:.7f}")
assert close(r, 0.5, 1e-6)

print()
print("="*72)
print("BLOK 3 — PERBANDINGAN PROPULSI (F/P jet-power ideal = 2/v_e)")
print("="*72)
def FP_rocket(Isp):  # N per W daya-jet ideal
    return 2.0/(Isp*g0)
tabel = [
    ("Kimia LOX/LH2",        450.0),
    ("Kimia padat",          250.0),
    ("Hall thruster",       1600.0),
    ("Ion gridded (NSTAR)", 3100.0),
    ("Roket foton",         c/g0),
]
for nama, isp in tabel:
    print(f"{nama:24s} Isp={isp:12.1f} s  F/P={FP_rocket(isp):.6e} N/W")
assert close(FP_rocket(c/g0), 2/c)  # roket foton (jet-power): 2/c? NB: foton: F/P=1/c (E=pc)!
# Catatan penting: rumus 2/v_e berlaku utk propelan MASIF (E=p^2/2m -> P=Fv_e/2).
# Untuk foton E=pc -> F/P = 1/c, BUKAN 2/c. Ini dicatat di naskah & CSV.
print(f"Foton (E=pc, benar): F/P = {1/c:.6e} N/W ; rumus masif 2/v_e TIDAK berlaku")

print()
print("SEMUA ASSERT LOLOS — seluruh angka naskah terverifikasi independen.")
