#!/usr/bin/env python3
"""
build_readme_assets.py — membangkitkan gambar SVG untuk README.md di assets/.

    assets/header.svg    banner: graf informasi acak yang menata diri menjadi kisi
    assets/neraca.svg    infografis neraca falsifikasi v36 dan koreksi sesudahnya
    assets/fase.svg      garis waktu sepuluh fase kerja (10 Juli – 26 November 2026)

Hanya pustaka standar Python; acak ber-seed sehingga keluaran deterministik.
Jalankan dari root repositori:  python3 kode/build_readme_assets.py
Angka neraca dan fase diketik di bawah dari docs/PSI-SIG_Daftar_Falsifikasi.md (v36) dan
TIME_LINE.md; perbarui keduanya bila sumbernya berubah.
"""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------------------------------
# 1. Header
# ------------------------------------------------------------------------------------------
def header():
    W, H = 1280, 400
    rnd = random.Random(20261126)
    pts = []
    # kisi miring di kanan (struktur yang "muncul"), titik acak di kiri (substrat informasi)
    cols, rows = 9, 7
    x0, y0, dx, dy = 770, 72, 50, 41
    grid = {}
    for i in range(cols):
        for j in range(rows):
            # proyeksi miring sederhana agar terkesan berdimensi lebih tinggi
            x = x0 + i * dx + j * 18
            y = y0 + j * dy - i * 6
            t = i / (cols - 1)                      # 0 di kiri kisi, 1 di kanan
            jitter = (1 - t) * 26
            x += rnd.uniform(-jitter, jitter)
            y += rnd.uniform(-jitter, jitter)
            grid[(i, j)] = len(pts)
            pts.append((x, y, 0.35 + 0.65 * t))
    n_grid = len(pts)
    for _ in range(70):
        x = rnd.uniform(610, 820)
        y = rnd.uniform(40, H - 40)
        pts.append((x, y, rnd.uniform(0.15, 0.45)))
    edges = []
    for (i, j), a in grid.items():
        for di, dj in ((1, 0), (0, 1)):
            b = grid.get((i + di, j + dj))
            if b is not None:
                edges.append((a, b, 0.25 + 0.6 * (i / (cols - 1))))
    # sisi acak pada substrat: tetangga terdekat, kadang sambungan jauh (small-world)
    free = list(range(n_grid, len(pts)))
    for a in free:
        xa, ya, _ = pts[a]
        near = sorted(range(len(pts)), key=lambda b: (pts[b][0] - xa) ** 2 + (pts[b][1] - ya) ** 2)[1:4]
        for b in near:
            edges.append((a, b, 0.18))
        if rnd.random() < 0.12:
            edges.append((a, rnd.choice(free), 0.10))

    s = []
    w = s.append
    w(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
      f'role="img" aria-label="Teori Idris I: graf informasi yang menata diri menjadi struktur ruang">')
    w('<defs>')
    w('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
      '<stop offset="0" stop-color="#070b16"/><stop offset="0.55" stop-color="#0d1630"/>'
      '<stop offset="1" stop-color="#14204a"/></linearGradient>')
    w('<linearGradient id="nd" x1="0" y1="0" x2="1" y2="0">'
      '<stop offset="0" stop-color="#5fb3ff"/><stop offset="1" stop-color="#ffc36b"/></linearGradient>')
    w('<radialGradient id="glow" cx="0.78" cy="0.45" r="0.45">'
      '<stop offset="0" stop-color="#3a6cff" stop-opacity="0.35"/>'
      '<stop offset="1" stop-color="#3a6cff" stop-opacity="0"/></radialGradient>')
    w('</defs>')
    w(f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>')
    w(f'<rect width="{W}" height="{H}" rx="18" fill="url(#glow)"/>')
    for a, b, op in edges:
        xa, ya, _ = pts[a]
        xb, yb, _ = pts[b]
        w(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" '
          f'stroke="#8fb7ff" stroke-opacity="{op:.2f}" stroke-width="1.2"/>')
    for x, y, t in pts:
        r = 2.2 + 2.6 * t
        col = "#ffc36b" if t > 0.8 else ("#9fd0ff" if t > 0.45 else "#5f86c9")
        w(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" fill-opacity="{0.45 + 0.5 * t:.2f}"/>')
    # teks
    w(f'<text x="64" y="138" font-family="{FONT}" font-size="64" font-weight="700" fill="#f2f5ff">Teori Idris I</text>')
    w(f'<text x="66" y="182" font-family="{FONT}" font-size="22" fill="#b9c7e6">'
      'Postulat Supremasi Informasi · Graf Informasi Spektral</text>')
    w(f'<rect x="66" y="206" width="56" height="3" rx="1.5" fill="url(#nd)"/>')
    w(f'<text x="66" y="248" font-family="{FONT}" font-size="18" fill="#dfe6f7">'
      'Informasi sebagai substrat. Ruang-waktu sebagai hipotesis</text>')
    w(f'<text x="66" y="274" font-family="{FONT}" font-size="18" fill="#dfe6f7">'
      'yang diuji secara komputasi, bukan diandaikan.</text>')
    w(f'<text x="66" y="330" font-family="{MONO}" font-size="15" fill="#8fa6d6">'
      'L = I − D<tspan dy="-7" font-size="11">−1/2</tspan><tspan dy="7"> A D</tspan>'
      '<tspan dy="-7" font-size="11">−1/2</tspan></text>')
    w(f'<text x="330" y="330" font-family="{MONO}" font-size="15" fill="#8fa6d6">'
      'd<tspan dy="4" font-size="11">s</tspan><tspan dy="-4">(t) = −2 d ln K / d ln t</tspan></text>')
    w(f'<text x="66" y="356" font-family="{FONT}" font-size="14" fill="#7c8db5">'
      'falsifiabilitas di atas keindahan matematis</text>')
    w('</svg>')
    open(os.path.join(OUT, "header.svg"), "w", encoding="utf-8").write("\n".join(s))


# ------------------------------------------------------------------------------------------
# 2. Infografis neraca
# ------------------------------------------------------------------------------------------
def neraca():
    W, H = 1200, 560
    kelas = [
        ("A", "lolos", 26, "#2f6fd6"),
        ("B", "difalsifikasi", 23, "#d9622b"),
        ("C", "aktif-berisiko", 9, "#e3a21a"),
        ("D", "belum diuji", 11, "#8a94a6"),
        ("", "sebagian diuji", 1, "#b9c2d3"),
    ]
    total = sum(k[2] for k in kelas)
    s = []
    w = s.append
    w(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
      f'role="img" aria-label="Neraca falsifikasi v36 dan koreksi sesudahnya">')
    w(f'<rect width="{W}" height="{H}" rx="16" fill="#ffffff" stroke="#d8dee9"/>')
    w(f'<text x="40" y="54" font-family="{FONT}" font-size="26" font-weight="700" fill="#111827">'
      'Neraca falsifikasi</text>')
    w(f'<text x="40" y="82" font-family="{FONT}" font-size="15" fill="#4b5563">'
      f'{total} entri pada versi terakhir (v36, 9 September 2026), dicacah dari kolom status tiap baris</text>')
    x, y, bw, bh = 40, 108, W - 80, 54
    for kode, nama, n, col in kelas:
        wd = bw * n / total
        w(f'<rect x="{x:.1f}" y="{y}" width="{wd:.1f}" height="{bh}" fill="{col}"/>')
        if wd > 60:
            w(f'<text x="{x + wd / 2:.1f}" y="{y + 35}" text-anchor="middle" font-family="{FONT}" '
              f'font-size="22" font-weight="700" fill="#ffffff">{n}</text>')
        x += wd
    lx = 40
    for kode, nama, n, col in kelas:
        lab = f"{kode} · {nama}" if kode else nama
        w(f'<rect x="{lx}" y="182" width="14" height="14" rx="3" fill="{col}"/>')
        w(f'<text x="{lx + 20}" y="194" font-family="{FONT}" font-size="14" fill="#374151">{esc(lab)} ({n})</text>')
        lx += 40 + 9 * len(lab) + 30
    w(f'<line x1="40" y1="226" x2="{W - 40}" y2="226" stroke="#e5e7eb"/>')
    w(f'<text x="40" y="262" font-family="{FONT}" font-size="18" font-weight="700" fill="#111827">'
      'Sesudah v36: temuan yang belum dijahit ke neraca</text>')
    kartu = [
        ("27 Okt", "𝔻 = 0,035 gugur", ["Limit estimator pada torus-4D", "tepat 4; A8 gugur oleh", "kriterianya sendiri (7,9σ)."], "#d9622b"),
        ("2 Nov", "Audit neraca", ["Ke-26 entri lolos tercatat", "sebelum pra-registrasi;", "9 entri sesudahnya gugur."], "#6b7280"),
        ("3 Nov", "Hukum ukuran-hingga", ["(d_s − 4)L² → 2π²⟨1/c⟩ = 91,59:", "kelebihan d_s adalah", "konvensi jendela."], "#2f6fd6"),
        ("19 Nov", "PSI v1.0 dan KJ1", ["3 dimensi ruang diturunkan", "tanpa dipasang; panah waktu", "pembawa difusif gugur."], "#1f9d6b"),
    ]
    cw, ch, gap = (W - 80 - 3 * 20) / 4, 170, 20
    for i, (tgl, judul, baris, col) in enumerate(kartu):
        cx = 40 + i * (cw + gap)
        cy = 286
        w(f'<rect x="{cx:.1f}" y="{cy}" width="{cw:.1f}" height="{ch}" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')
        w(f'<rect x="{cx:.1f}" y="{cy}" width="6" height="{ch}" rx="3" fill="{col}"/>')
        w(f'<text x="{cx + 22:.1f}" y="{cy + 32}" font-family="{FONT}" font-size="13" fill="{col}" '
          f'font-weight="700">{tgl} 2026</text>')
        w(f'<text x="{cx + 22:.1f}" y="{cy + 60}" font-family="{FONT}" font-size="17" font-weight="700" '
          f'fill="#111827">{esc(judul)}</text>')
        for k, b in enumerate(baris):
            w(f'<text x="{cx + 22:.1f}" y="{cy + 92 + 22 * k}" font-family="{FONT}" font-size="14" '
              f'fill="#374151">{esc(b)}</text>')
    w(f'<text x="40" y="500" font-family="{FONT}" font-size="14" fill="#4b5563">'
      'Rasio entri gugur terhadap entri lolos bukan ukuran kebenaran teori. Yang menentukan adalah keabsahan</text>')
    w(f'<text x="40" y="522" font-family="{FONT}" font-size="14" fill="#4b5563">'
      'argumen, mutu pengujian, dan daya prediksi yang membedakan model.</text>')
    w('</svg>')
    open(os.path.join(OUT, "neraca.svg"), "w", encoding="utf-8").write("\n".join(s))


# ------------------------------------------------------------------------------------------
# 3. Garis waktu fase
# ------------------------------------------------------------------------------------------
def fase():
    data = [
        ("1", "10–11 Jul", "Fondasi dan", "\"mengapa empat\"", 32),
        ("2", "12–13 Jul", "Lorentzian, gravitasi,", "ranah kuantum", 26),
        ("3", "14–16 Jul", "Materi, waktu,", "gauge, kosmologi", 62),
        ("4", "17–20 Jul", "Neraca dan", "uji penentu L = 20", 25),
        ("5", "21–26 Jul", "Jangkar pengamatan,", "Model Standar", 33),
        ("6", "27–29 Jul", "Serangan aksi atas", "utang dimensi", 35),
        ("7", "30 Jul–1 Agu", "Pra-registrasi,", "fondasi analitik", 42),
        ("8", "27 Agu–9 Sep", "Penyajian dan", "tinjauan luar", 6),
        ("9", "27 Okt–1 Nov", "Tinjauan menyeluruh,", "uji ulang", 9),
        ("10", "2–26 Nov", "Audit, hasil negatif,", "PSI v1.0", 6),
    ]
    W, H = 1200, 300
    s = []
    w = s.append
    w(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
      f'role="img" aria-label="Sepuluh fase kerja Teori Idris, 10 Juli sampai 26 November 2026">')
    w(f'<rect width="{W}" height="{H}" rx="16" fill="#ffffff" stroke="#d8dee9"/>')
    w(f'<text x="40" y="46" font-family="{FONT}" font-size="22" font-weight="700" fill="#111827">'
      'Sepuluh fase kerja, 10 Juli – 26 November 2026</text>')
    w(f'<text x="{W - 40}" y="46" text-anchor="end" font-family="{FONT}" font-size="13" fill="#6b7280">'
      'lingkaran sebanding cacah dokumen per fase</text>')
    x0, x1, yl = 80, W - 80, 160
    w(f'<line x1="{x0 - 30}" y1="{yl}" x2="{x1 + 30}" y2="{yl}" stroke="#cbd5e1" stroke-width="3"/>')
    w(f'<line x1="{x0 + (x1 - x0) * 5.55 / 9:.1f}" y1="{yl - 30}" x2="{x0 + (x1 - x0) * 5.55 / 9:.1f}" '
      f'y2="{yl + 100}" stroke="#d9622b" stroke-dasharray="4 4"/>')
    w(f'<text x="{x0 + (x1 - x0) * 5.55 / 9:.1f}" y="{yl + 118}" text-anchor="middle" font-family="{FONT}" '
      f'font-size="12" fill="#d9622b">pra-registrasi pertama, 30 Jul</text>')
    for i, (no, tgl, a, b, nd) in enumerate(data):
        x = x0 + (x1 - x0) * i / 9
        r = 7 + math.sqrt(nd) * 1.6
        col = "#2f6fd6" if i < 6 else ("#1f9d6b" if i == 9 else "#5b6b8c")
        w(f'<circle cx="{x:.1f}" cy="{yl}" r="{r:.1f}" fill="{col}" fill-opacity="0.9"/>')
        w(f'<text x="{x:.1f}" y="{yl + 5}" text-anchor="middle" font-family="{FONT}" font-size="13" '
          f'font-weight="700" fill="#ffffff">{no}</text>')
        up = i % 2 == 0
        ty = yl - r - 40 if up else yl + r + 26
        w(f'<text x="{x:.1f}" y="{ty}" text-anchor="middle" font-family="{FONT}" font-size="12" '
          f'font-weight="700" fill="#374151">{esc(tgl)}</text>')
        w(f'<text x="{x:.1f}" y="{ty + 16}" text-anchor="middle" font-family="{FONT}" font-size="12" '
          f'fill="#4b5563">{esc(a)}</text>')
        w(f'<text x="{x:.1f}" y="{ty + 31}" text-anchor="middle" font-family="{FONT}" font-size="12" '
          f'fill="#4b5563">{esc(b)}</text>')
    w('</svg>')
    open(os.path.join(OUT, "fase.svg"), "w", encoding="utf-8").write("\n".join(s))


header()
neraca()
fase()
print("ditulis:", ", ".join(sorted(os.listdir(OUT))))
