#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verif_fondasi.py — Verifikasi numerik & simbolik semua batas fondasi
PROYEK X-PROPULSION, FASE 0.

Semua konstanta dari scipy.constants (CODATA). Semua identitas aljabar
dicek simbolik dengan SymPy. Output: tabel batas + batas_fondasi.csv.

Jalankan ulang:  python verif_fondasi.py
"""

import csv
import numpy as np
import sympy as sp
from scipy import constants as const

# ---------------------------------------------------------------- konstanta
k_B   = const.k          # J/K
c     = const.c          # m/s
hbar  = const.hbar       # J s
h     = const.h          # J s
eV    = const.e          # J per eV
ln2   = np.log(2.0)

rows = []   # (nama, rumus, nilai, satuan, sumber)

def add(nama, rumus, nilai, satuan, sumber):
    rows.append((nama, rumus, f"{nilai:.6e}", satuan, sumber))
    print(f"{nama:<46s} {nilai:.6e}  {satuan}")

print("=" * 100)
print("BLOK 1 — Energi Landauer per bit: E = k_B T ln 2")
print("=" * 100)
for T in (300.0, 3.0, 1.0):
    E = k_B * T * ln2
    add(f"Landauer E_bit (T={T:g} K)", "k_B*T*ln2", E, "J",
        "Landauer 1961")
    print(f"    = {E/eV:.6e} eV")

print("=" * 100)
print("BLOK 2 — Momentum per bit terhapus (radiasi searah): p = k_B T ln2 / c")
print("=" * 100)
for T in (300.0, 3.0, 1.0):
    p = k_B * T * ln2 / c
    add(f"p_bit radiasi searah (T={T:g} K)", "k_B*T*ln2/c", p, "kg m/s",
        "Landauer 1961 + p=E/c foton")
# thrust per laju-hapus-bit pada 300 K
T0 = 300.0
F_per_rate = k_B * T0 * ln2 / c
add("Thrust per laju-hapus (T=300 K)", "R_bit*k_B*T*ln2/c per (bit/s)",
    F_per_rate, "N/(bit/s)", "turunan Blok 2")
add("Thrust @ 1 GHz hapus-bit (T=300 K)", "1e9 * k_B*300*ln2/c",
    1e9 * F_per_rate, "N", "turunan Blok 2")

print("=" * 100)
print("BLOK 3 — Roket foton: F = P/c")
print("=" * 100)
add("Roket foton F/P", "1/c", 1.0 / c, "N/W", "p=E/c radiasi EM")
add("Roket foton @ 1 MW", "P/c, P=1e6 W", 1e6 / c, "N", "p=E/c radiasi EM")

print("=" * 100)
print("BLOK 4 — Batas Bekenstein: I <= 2*pi*R*E/(hbar*c*ln2)")
print("=" * 100)
M_wahana = 1000.0   # kg
R_wahana = 5.0      # m
E_wahana = M_wahana * c**2
I_bek = 2 * np.pi * R_wahana * E_wahana / (hbar * c * ln2)
add("Energi diam wahana 1000 kg", "m*c^2", E_wahana, "J", "relativitas khusus")
add("Bekenstein I_max (1000 kg, R=5 m)", "2*pi*R*E/(hbar*c*ln2)",
    I_bek, "bit", "Bekenstein 1981")
# Pemisahan anggaran: kapasitas-simpan vs bit-terhapus yang terbiayai mc^2
N_hapus = E_wahana / (k_B * T0 * ln2)      # bit terhapus maks @300 K
impuls_hapus = N_hapus * (k_B * T0 * ln2 / c)
add("N_hapus maks dgn seluruh mc^2 (300 K)", "m*c^2/(k_B*T*ln2)",
    N_hapus, "bit", "Landauer 1961 + anggaran energi")
add("Rasio I_max/N_hapus (300 K)", "2*pi*R*k_B*T*ln2/(hbar*c) * ... ",
    I_bek / N_hapus, "-", "turunan Blok 4")
add("Impuls maks hapus-semua (searah)", "N_hapus*p_bit = m*c",
    impuls_hapus, "N s", "identitas: suhu tercoret")
assert abs(impuls_hapus - M_wahana * c) / (M_wahana * c) < 1e-12, \
    "N_hapus*p_bit harus = m*c"

print("=" * 100)
print("BLOK 5 — Margolus–Levitin & Bremermann")
print("=" * 100)
# ML: laju operasi ortogonal maksimum nu <= 2E/(pi*hbar)
ML_per_J = 2.0 / (np.pi * hbar)
add("Margolus-Levitin per joule", "2/(pi*hbar)", ML_per_J, "ops/(s J)",
    "Margolus & Levitin 1998")
# Bremermann (konvensi asli): nu <= m*c^2/h per kg
Brem_per_kg = c**2 / h
add("Bremermann per kg", "c^2/h", Brem_per_kg, "bit/(s kg)",
    "Bremermann 1962")
# ML untuk wahana 1000 kg (seluruh massa-energi)
add("ML ops/s wahana 1000 kg", "2*m*c^2/(pi*hbar)",
    ML_per_J * E_wahana, "ops/s", "Margolus & Levitin 1998")
# Laju-hapus maksimum Landauer utk daya onboard P=1 MW, T=300 K
P_ob = 1e6
R_max = P_ob / (k_B * T0 * ln2)
add("Laju-hapus maks @ P=1 MW, T=300 K", "P/(k_B*T*ln2)", R_max, "bit/s",
    "Landauer 1961")

print("=" * 100)
print("BLOK 6 — Identitas silang: F_max = P/c tak peduli akuntansi bit")
print("=" * 100)
# Simbolik: R = P/(kT ln2) ; F = R * (kT ln2 / c)  ==>  F = P/c
P_s, k_s, T_s, c_s = sp.symbols("P k T c", positive=True)
ln2_s = sp.log(2)
R_s = P_s / (k_s * T_s * ln2_s)          # laju-hapus bila seluruh daya utk hapus
F_s = R_s * (k_s * T_s * ln2_s / c_s)    # thrust bila seluruh energi dipancarkan searah
identitas = sp.simplify(F_s - P_s / c_s)
print(f"SymPy: R*(kT ln2/c) - P/c = {identitas}   (harus 0)")
assert identitas == 0, "IDENTITAS GAGAL"
# Cek numerik silang di tiga suhu
for T in (300.0, 3.0, 1.0):
    R = P_ob / (k_B * T * ln2)
    F = R * k_B * T * ln2 / c
    assert abs(F - P_ob / c) / (P_ob / c) < 1e-12
    print(f"  T={T:>5g} K : R={R:.4e} bit/s -> F={F:.6e} N  == P/c={P_ob/c:.6e} N")
add("Identitas F_max akuntansi-bit", "R*(k_B*T*ln2/c) = P/c",
    P_ob / c, "N (P=1 MW)", "identitas aljabar, verif SymPy")

# Cek konsistensi ML vs Bremermann (rasio konvensi = 4/pi... sebenarnya:)
rasio = (2 * c**2 / (np.pi * hbar)) / (c**2 / h)
print(f"\nRasio (2mc^2/pi.hbar)/(mc^2/h) = {rasio:.6f}  (= 4, karena h=2*pi*hbar)")
assert abs(rasio - 4.0) < 1e-12

# ------------------------------------------------------------------- CSV
with open("batas_fondasi.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["nama", "rumus", "nilai", "satuan", "sumber"])
    w.writerows(rows)
print(f"\nDitulis: batas_fondasi.csv ({len(rows)} baris)")
print("SEMUA ASSERT LOLOS.")
