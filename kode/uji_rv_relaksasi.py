"""Uji RV, bagian relaksasi sektor foton (P4/P5 tahap 1, Q1-Q3 tahap 2).

Kuadratur oktan F_g(t) = 2 <cos(t g(q))> atas zona Brillouin kristal K4,
g = 4 arcsin(kappa sqrt f), f = (9 - x^2 - y^2 - z^2 - 6xyz)/4, x_i = cos q_i,
dibandingkan dengan jumlah empat nada stasioner fase (Proposisi 110).

Pra-registrasi: data/prereg_UjiRV_ReplikasiUlasan_2026-12-21.json (0d464f62),
data/prereg_UjiRV_tahap2_TidakButa_2026-12-21.json (1d0ebcfd, tidak buta).
Hasil: data/hasil_UjiRV_2026-12-21.json; dokumen docs/PSI-SIG_UjiRV_ReplikasiUlasan_2026-12-21.md.

Catatan: kode P1-P3 (optimasi eta SLSQP, titik kritis, identitas polinomial) dijalankan
di sel kernel dan tidak tersimpan sebagai skrip; angka hasilnya ada di berkas hasil.
"""
import json
import math
import sys

import numpy as np

KAPPA = (math.sqrt(409) - 5) / 96

# (f kritis, cacah titik, |det H|, signatur) dari Lema 108
KRITIS = [(2, 24, 1, 1), (20 / 9, 32, 256 / 729, -1), (9 / 4, 8, 1 / 8, -3), (3, 4, 1, -3)]


def tones(k=KAPPA):
    out = []
    for fv, m, h, s in KRITIS:
        g = 4 * math.asin(k * math.sqrt(fv))
        gp = 2 * k / math.sqrt(fv * (1 - k * k * fv))
        out.append((g, 2 * m / ((2 * math.pi * gp) ** 1.5 * math.sqrt(h)), s * math.pi / 4))
    return out


def pred(tt, tn=None):
    tn = tn or tones()
    return sum(C * np.cos(g * tt + ph) for g, C, ph in tn)


def Fg_window(N, t, nt=16, k=KAPPA):
    """F_g(t..t+nt-1) pada grid oktan q_j = 2 pi j / N; rekurensi Chebyshev atas t."""
    m = N // 2
    c = np.cos(2 * np.pi * np.arange(m + 1) / N)
    w = np.full(m + 1, 2.0)
    w[0] = 1
    w[m] = 1
    acc = np.zeros(nt)
    mom = np.zeros(2)
    Y, Z = np.meshgrid(c, c, indexing="ij")
    WY, WZ = np.meshgrid(w, w, indexing="ij")
    W2 = WY * WZ
    for i in range(m + 1):
        x = c[i]
        f = np.maximum(0.0, (9 - x * x - Y * Y - Z * Z - 6 * x * Y * Z) / 4)
        p = 4 * np.arcsin(k * np.sqrt(f))
        ww = w[i] * W2
        u = np.cos(t * p)
        v = np.cos((t + 1) * p)
        d = 2 * np.cos(p)
        for s in range(nt):
            acc[s] += np.sum(ww * u)
            u, v = v, d * v - u
        mom += [np.sum(ww * f), np.sum(ww * f * f)]
    return 2 * acc / N**3, mom / N**3


def jendela(t):
    tt = np.arange(t, t + 16)
    Ns = [4 * math.ceil(r * (t + 16) / 4) for r in (0.80, 0.95)]
    sig = [Fg_window(N, t)[0] * tt**1.5 for N in Ns]
    p = pred(tt)
    return dict(
        N=Ns,
        grid=float(np.max(abs(sig[0] - sig[1]))),
        rel=float(np.linalg.norm(sig[1] - p) / np.linalg.norm(p)),
        rms=float(np.sqrt(np.mean(sig[1] ** 2))),
        rms_pred=float(np.sqrt(np.mean(p**2))),
    )


if __name__ == "__main__":
    _, mom = Fg_window(48, 0, 1)
    print("G1 <f>", mom[0], "(15/8)  <f^2>", mom[1], "(489/128)")
    ts = [int(a) for a in sys.argv[1:]] or [600, 1200]
    res = {t: jendela(t) for t in ts}
    for t, r in res.items():
        print(t, r)
    if len(ts) == 2:
        a, b = ts
        print("rasio RMS", res[b]["rms"] / res[a]["rms"], "ramalan empat nada", res[b]["rms_pred"] / res[a]["rms_pred"])
    print(json.dumps({str(k): v for k, v in res.items()}, indent=1))
