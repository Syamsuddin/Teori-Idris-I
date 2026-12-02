#!/usr/bin/env python3
"""Figur LIV_K4: hukum sudut birefringen kristal K4 bebas dan konsekuensinya bagi panjang sisi graf.

Masukan: data/LIV_K4_hasil.json, data/prereg_LIV_K4.json (dihasilkan kode/liv_k4.py).
Keluaran: figur/LIV_K4.png dan figur/LIV_K4.pdf. Hanya numpy dan matplotlib.
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator, LogLocator, FuncFormatter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DK, GOLD, GREY, LIGHT = "#08519c", "#e08214", "#555555", "#bdbdbd"


def S2(n):
    return n[..., 0] ** 2 * n[..., 1] ** 2 + n[..., 1] ** 2 * n[..., 2] ** 2 + n[..., 2] ** 2 * n[..., 0] ** 2


def cdf_S2(x, sampel):
    """P(S2 <= x) atas arah seragam; asimtot 1,5 x untuk x kecil (enam topi di sekitar <100>)."""
    x = np.atleast_1d(x)
    emp = np.searchsorted(sampel, x, side="right") / len(sampel)
    return np.where(x < 2e-4, 1.5 * x, np.minimum(emp, 1.0))


def huruf(ax, s, dx=-0.12):
    ax.text(dx, 1.07, s, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")


def sci(v):
    e = int(np.floor(np.log10(v)))
    m = v / 10 ** e
    return f"{m:.1f}".replace(".", ",") + f"\\times10^{{{e}}}"


def build(out):
    H = json.load(open(os.path.join(ROOT, "data", "LIV_K4_hasil.json"), encoding="utf-8"))
    P = json.load(open(os.path.join(ROOT, "data", "prereg_LIV_K4.json"), encoding="utf-8"))
    eta = P["batas_data"]["polarisasi"][0]["eta_maks"]
    B_sub = H["konsekuensi"]["H_LIV_b_waktu_tempuh"][0]["B_sub_EP"]

    fig = plt.figure(figsize=(7.2, 2.95))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.26, 1.0, 1.0], wspace=0.58,
                          left=0.035, right=0.985, top=0.78, bottom=0.2)
    a = fig.add_subplot(gs[0, 0], projection="mollweide")
    b = fig.add_subplot(gs[0, 1]); c = fig.add_subplot(gs[0, 2])

    # ---- a: peta eta(n)/(ell/ell_P) = S2/sqrt2 dalam bingkai kubik kristal
    lon = np.linspace(-np.pi, np.pi, 361); lat = np.linspace(-np.pi / 2, np.pi / 2, 181)
    LO, LA = np.meshgrid(lon, lat)
    n = np.stack([np.cos(LA) * np.cos(LO), np.cos(LA) * np.sin(LO), np.sin(LA)], -1)
    Z = S2(n) / np.sqrt(2)
    pm = a.pcolormesh(LO, LA, Z, cmap="viridis", shading="auto", vmin=0, vmax=1 / (3 * np.sqrt(2)), rasterized=True)
    a.contour(LO, LA, Z, levels=[0.05, 0.1, 0.15, 0.2], colors="white", linewidths=0.4, alpha=0.7)
    ax100 = [(0, 0), (np.pi / 2, 0), (np.pi, 0), (-np.pi / 2, 0), (0, np.pi / 2), (0, -np.pi / 2)]
    for lo_, la_ in ax100:
        a.plot(lo_ if lo_ < np.pi else np.pi * 0.995, la_, "o", ms=4.2, mfc="white", mec="black", mew=0.6, zorder=5)
    for sx in (1, -1):
        for sy in (1, -1):
            for sz in (1, -1):
                lo_ = np.arctan2(sy, sx); la_ = np.arcsin(sz / np.sqrt(3))
                a.plot(lo_, la_, "^", ms=4.2, mfc=GOLD, mec="black", mew=0.5, zorder=5)
    a.set_xticklabels([]); a.set_yticklabels([]); a.grid(color="white", lw=0.3, alpha=0.5)
    a.set_anchor("N"); fig.canvas.draw(); pa = a.get_position()
    cax = fig.add_axes([pa.x0 + 0.02 * pa.width, pa.y0 - 0.17, 0.96 * pa.width, 0.035])
    cb = fig.colorbar(pm, cax=cax, orientation="horizontal")
    cb.set_label("birefringen $\\eta$ pada $\\ell=\\ell_P$")
    cb.ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.2f}".replace(".", ",")))
    a.text(0.5, -0.04, "○ sumbu ⟨100⟩: $\\eta=0$     △ ⟨111⟩: $\\eta$ maksimum",
           transform=a.transAxes, fontsize=6.5, ha="center", va="top")
    a.set_title("Birefringen hilang hanya di\nenam arah sumbu kubik", loc="left")

    # ---- b: satu sumber, pecahan orientasi yang lolos vs ell/ell_P
    rng = np.random.default_rng(7)
    u = rng.normal(size=(400000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    smp = np.sort(S2(u))
    L = np.logspace(-17, 1, 400)
    fpol = cdf_S2(np.sqrt(2) * eta / L, smp)
    ftof = cdf_S2(1 / (np.sqrt(2) * B_sub * L), smp)
    b.loglog(L, fpol, color=DK, lw=1.4, zorder=4)
    b.loglog(L, ftof, color=GOLD, lw=1.4, zorder=4)
    b.axvline(1, color=GREY, lw=0.8, ls="--", zorder=2)
    b.text(1.6, 3e-12, "$\\ell=\\ell_P$", color=GREY, fontsize=6.5, rotation=90, va="bottom", ha="left")
    b.text(2e-16, 1e-9, "polarisasi\n(satu simpul)", color=DK, fontsize=6.5, ha="left", va="center")
    b.text(1e-10, 0.12, "waktu tempuh\n(dua simpul)", color=GOLD, fontsize=6.5, ha="left", va="top")
    f1 = float(cdf_S2(np.sqrt(2) * eta, smp)[0])
    b.plot([1], [f1], "o", ms=4, color=DK, zorder=5)
    b.text(0.45, f1 * 3, f"${sci(f1)}$", color=DK, fontsize=6.5, ha="right", va="bottom")
    b.set_xlim(1e-17, 10); b.set_ylim(1e-17, 30)
    b.xaxis.set_major_locator(FixedLocator([1e-15, 1e-10, 1e-5, 1]))
    b.xaxis.set_major_formatter(FuncFormatter(lambda v, p: "1" if v == 1 else f"$10^{{{int(np.log10(v))}}}$"))
    b.xaxis.set_minor_locator(NullLocator())
    b.yaxis.set_major_locator(FixedLocator([1e-15, 1e-10, 1e-5, 1]))
    b.yaxis.set_major_formatter(FuncFormatter(lambda v, p: "1" if v == 1 else f"$10^{{{int(np.log10(v))}}}$"))
    b.yaxis.set_minor_locator(NullLocator())
    b.set_xlabel("panjang sisi graf $\\ell/\\ell_P$")
    b.set_ylabel("pecahan orientasi yang lolos")
    b.set_title("Satu sumber: polarisasi hanya\nmeloloskan orientasi khusus di $\\ell_P$", loc="left")

    # ---- c: dua sumber terpolarisasi, ell_maks(psi)
    tab = H["dua_sumber"]["tabel"]
    ps = np.array([r["psi_derajat"] for r in tab]); sg = np.array([r["sigma_numerik"] for r in tab])
    pp = np.linspace(0.5, 179.5, 720); sp = np.minimum(np.sin(np.radians(pp)) ** 2, np.cos(np.radians(pp)) ** 2) / 4
    c.semilogy(pp, np.sqrt(2) * eta / sp, color=DK, lw=1.3, zorder=3)
    ok = sg > 1e-12
    c.semilogy(ps[ok], np.sqrt(2) * eta / sg[ok], "o", ms=3.2, mfc="white", mec=DK, mew=0.9, zorder=4)
    lmin = np.sqrt(2) * eta / 0.125
    c.axhline(lmin, color=GREY, lw=0.8, ls=":", zorder=2)
    c.text(178, lmin * 0.6, f"minimum ${sci(lmin)}$", color=GREY, fontsize=6.5, ha="right", va="top")
    c.set_xlim(0, 180); c.set_ylim(2e-15, 1e-11)
    c.xaxis.set_major_locator(FixedLocator([0, 45, 90, 135, 180])); c.xaxis.set_minor_locator(NullLocator())
    c.set_xlabel("pemisahan dua sumber $\\psi$ (°)")
    c.set_ylabel("$\\ell_{\\max}/\\ell_P$ terbaik atas orientasi")
    c.yaxis.set_major_locator(LogLocator(base=10, numticks=6)); c.yaxis.set_minor_locator(NullLocator())
    c.set_title("Dua sumber berarah umum:\n$\\ell_{\\max}$ berorde $10^{-14}\\,\\ell_P$", loc="left")

    if "panel_letter" in globals():
        panel_letter(a, "a", dx=-0.07, dy=1.02); panel_letter(b, "b", dx=-0.3); panel_letter(c, "c", dx=-0.3)
    else:
        huruf(a, "a", -0.07); huruf(b, "b", -0.3); huruf(c, "c", -0.3)
    fig.savefig(out + ".png", dpi=300); fig.savefig(out + ".pdf")
    return fig


def verify(fig):
    fig.canvas.draw(); r = fig.canvas.get_renderer()
    tx = [(t, t.get_window_extent(r)) for t in fig.findobj(mpl.text.Text) if t.get_text().strip() and t.get_visible()]
    ov = [(p.get_text()[:22], q.get_text()[:22]) for i, (p, bp) in enumerate(tx) for q, bq in tx[i + 1:]
          if bp.overlaps(bq) and p.get_text() != q.get_text()]
    out = [t.get_text()[:22] for t, bx in tx if not (bx.x0 >= -1 and bx.y0 >= -1 and bx.x1 <= fig.bbox.x1 + 1
                                                       and bx.y1 <= fig.bbox.y1 + 1)]
    return ov, out


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "figur"), exist_ok=True)
    f = build(os.path.join(ROOT, "figur", "LIV_K4"))
    print(verify(f))
