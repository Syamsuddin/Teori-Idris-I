#!/usr/bin/env python3
"""Koreksi limit penggaris torus-4D (verifikasi telaah 27 November 2026; dipakai entri A8 neraca v37).

Jejak panas torus-4 hiperkubik berfaktorisasi per koordinat, K(t) = f(t)^4, sehingga
d_s(t) = -2 d ln K / d ln t = -8 t f'(t)/f(t). Estimator program merata-ratakan d_s pada jendela
t = c/lambda_1, c dalam [0,12; 0,45] (41 titik log). Pada L -> tak hingga estimator itu membaca
4 - delta_u, dengan delta_u = 4,95e-9 (bukan tepat 4), dan (d_s - 4 + delta_u) L^2 -> C = 2 pi^2 <1/c>.

Keluaran: data/torus_koreksi.json. Hanya numpy; tanpa unsur acak.
"""
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "torus_koreksi.json")

cs = np.exp(np.linspace(np.log(0.12), np.log(0.45), 41))

n = np.arange(-60, 61)


def ds_u(u):
    w = np.exp(-u * n**2)
    return -8 * u * (-(w * n**2).sum()) / w.sum()


lim = np.mean([ds_u(u) for u in cs])
delta = 4 - lim
Cpred = 2 * np.pi**2 * np.mean(1 / cs)


def ds_torus_stable(L):
    j = np.arange(L)
    lam = np.sin(np.pi * j / L)**2 / 2
    lam1 = lam[1]
    t = cs / lam1
    w = np.exp(-np.outer(t, lam))
    f = w.sum(1)
    fp = -(w * lam).sum(1)
    return float(np.mean(-8 * t * fp / f))


Ls = [320, 480, 640, 1000, 1600, 2000, 3000, 4000, 6000, 8000, 12000, 16000]
TOR = []
for L in Ls:
    d = ds_torus_stable(L)
    TOR.append(dict(L=L, ds=d, raw=(d-4)*L**2, kor=(d-4+delta)*L**2))
    print(f"L={L:6d}: (d_s-4)L^2 = {(d-4)*L**2:9.4f} | (d_s-4+delta)L^2 = {(d-4+delta)*L**2:8.4f}")

fit = np.polyfit([1/r['L']**2 for r in TOR if r['L'] >= 1000],
                 [r['kor'] for r in TOR if r['L'] >= 1000], 1)
print(f"fit kor = C + a/L^2 (L>=1000): C = {fit[1]:.4f} (prediksi {Cpred:.4f}), a = {fit[0]:.0f}")

json.dump(dict(delta_u=delta, C_pred=Cpred, window=[0.12, 0.45, 41],
               rows=TOR, fit_C=fit[1], fit_a=fit[0]),
          open(OUT, "w"), indent=1)
