"""Papan skor neraca: dihitung mekanis dari kolom status dan kolom kronologi Daftar Falsifikasi.
Pemakaian: python papan_skor_neraca_gen.py PSI-SIG_Daftar_Falsifikasi_v38.md papan_skor_neraca_v38.png
"""
import re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KELAS = [("lolos", "✅", "Lolos"), ("gugur", "❌", "Difalsifikasi"), ("cabut", "⊘", "Dicabut"),
         ("aktif", "🟡🔴", "Aktif-berisiko"), ("sebagian", "⏳", "Sebagian diuji"), ("belum", "⚪", "Belum diuji")]

def hitung(path):
    rows = [l for l in open(path, encoding="utf-8").read().split("\n") if re.match(r"^\| [ABCD]\d+ \|", l)]
    pra = {k: 0 for k, _, _ in KELAS}; pasca = dict(pra)
    for l in rows:
        c = l.split("|"); st = c[3]
        k = next((k for k, e, _ in KELAS if any(ch in st for ch in e)), None)
        if k is None: raise ValueError("status tak dikenal: " + c[1])
        (pasca if "(pasca" in c[-2] else pra)[k] += 1
    return pra, pasca, len(rows)

def gambar(pra, pasca, n, out, versi):
    fig, ax = plt.subplots(figsize=(3.2, 2.6))
    labels = [lab for _, _, lab in KELAS][::-1]; keys = [k for k, _, _ in KELAS][::-1]
    y = range(len(keys))
    a = [pra[k] for k in keys]; b = [pasca[k] for k in keys]
    ax.barh(y, a, color="#9aa7b8", label="sebelum pra-registrasi (30 Jul 2026)")
    ax.barh(y, b, left=a, color="#d9822b", label="sesudahnya")
    for yi, (ai, bi) in enumerate(zip(a, b)):
        ax.text(ai + bi + 0.4, yi, f"{ai + bi}", va="center", fontsize=7)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels)
    ax.set_xlabel("Cacah entri neraca")
    ax.set_xlim(0, max(x + z for x, z in zip(a, b)) * 1.15)
    npasca = sum(pasca.values())
    ax.set_title(f"Sesudah pra-registrasi: {npasca} entri baru, {pasca['lolos']} lolos", loc="left")
    ax.legend(loc="lower left", bbox_to_anchor=(0.36, 0.2), frameon=False)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    fig.savefig(out, dpi=400, bbox_inches="tight")
    return fig

if __name__ == "__main__":
    pra, pasca, n = hitung(sys.argv[1]); fig = gambar(pra, pasca, n, sys.argv[2], "v38")
    print(n, pra, pasca)
