#!/usr/bin/env python3
"""LIV-K4 — koreksi dispersi di simpul kristal K4 bebas, dan ramalan pelanggaran Lorentz (entri neraca D13).

Pra-registrasi: data/prereg_LIV_K4.json (dibaca di sini; sha256-nya dicatat di hasil).
Hasil: data/LIV_K4_hasil.json. Hanya numpy dan scipy. Arah memakai bola Fibonacci; titik awal
optimasi sigma(psi) memakai pembangkit acak berbenih tetap (benih 20261202).

Kristal K4 = penutup abelian maksimal graf lengkap K4 (Sunada 2008), kisi bcc, empat simpul per sel.
Satuan: lompatan t = 1, konstanta kisi kubik a = 1, jarak tetangga terdekat d_nn = sqrt(2)/4.
Hamiltonian Bloch H(theta), theta = B k / 2. H = A (ketetanggaan); L = 3I - A dan L_sym = I - A/3
punya vektor eigen sama, sehingga rasio kappa dan eta tidak bergantung pada pilihan operator.

Koefisien orde dua dihitung dengan teori gangguan terdegenerasi, eksak pada orde q^2:
    E_b(q n) = E0 + w_b(n) q + c_b(n) q^2 + O(q^3),
    w_b = nilai eigen P H1 P,  c_b = <u_b| P (H2 + H1 G H1) P |u_b>,  G = sum_m |m><m| / (E0 - E_m).

Konversi (satu sisi graf sepanjang ell, v_simpul = c, E_P = hbar c / ell_P):
    waktu-tempuh n=1 :  E_QG,1(n) = kappa(n) (ell_P/ell) E_P,  kappa = v d_nn / (2|c|)
    birefringen      :  eta(n) = (ell/ell_P) |c| / (v d_nn) = (ell/ell_P) / (2 kappa)
"""
import hashlib
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRE = os.path.join(ROOT, "data", "prereg_LIV_K4.json")
OUT = os.path.join(ROOT, "data", "LIV_K4_hasil.json")

# Erata atas pra-registrasi yang sudah dibekukan (berkasnya tidak diubah). Angka yang dikutip benar;
# hanya nama penulis yang keliru: PRD 109, L081501 (arXiv:2308.03031) ditulis T. Piran dan
# D. D. Ofengeim, bukan J. D. Finke dan S. Razzaque.
ERATA_SUMBER = {
    "Finke & Razzaque 2024, PRD 109, L081501 (arXiv:2308.03031)":
        "Piran & Ofengeim 2024, PRD 109, L081501 (arXiv:2308.03031)",
}

TREE = [(0, 1), (0, 2), (0, 3)]
CYC = [(1, 2), (2, 3), (3, 1)]
BMAT = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float)   # vektor primitif bcc, a = 1
DNN = np.sqrt(2) / 4
V1 = 0.5                                                          # laju simpul spin-1 (t a)
N_ARAH = 4000

SIMPUL = {  # nama: (theta0, indeks pita terdegenerasi)
    "Gamma": (np.zeros(3), [0, 1, 2]),
    "H": (np.full(3, np.pi), [1, 2, 3]),
    "P_bawah": (np.full(3, np.pi / 2), [0, 1]),
    "P_atas": (np.full(3, np.pi / 2), [2, 3]),
}


def bloch(th):
    h = np.zeros((4, 4), complex)
    for u, v in TREE:
        h[u, v] += 1
        h[v, u] += 1
    for i, (u, v) in enumerate(CYC):
        p = np.exp(1j * th[i])
        h[u, v] += p
        h[v, u] += np.conj(p)
    return h


def turunan(th, i, orde):
    u, v = CYC[i]
    f = (1j) ** orde * np.exp(1j * th[i])
    h = np.zeros((4, 4), complex)
    h[u, v] = f
    h[v, u] = np.conj(f)
    return h


def koef_simpul(th0, idx, n):
    E, V = np.linalg.eigh(bloch(th0))
    P = V[:, idx]
    E0 = float(E[idx].mean())
    sisa = [j for j in range(4) if j not in idx]
    d = 0.5 * BMAT @ n
    H1 = sum(turunan(th0, i, 1) * d[i] for i in range(3))
    H2 = 0.5 * sum(turunan(th0, i, 2) * d[i] ** 2 for i in range(3))
    G = sum(np.outer(V[:, m], V[:, m].conj()) / (E0 - E[m]) for m in sisa)
    w, U = np.linalg.eigh(P.conj().T @ H1 @ P)
    W = P.conj().T @ (H2 + H1 @ G @ H1) @ P
    c = np.real(np.einsum("ib,ij,jb->b", U.conj(), W, U))
    return E0, w, c


def cocok_polinom(th0, idx, n, smax=1e-2, m=12):
    s = np.linspace(smax / m, smax, m)
    E0 = np.linalg.eigvalsh(bloch(th0))[idx].mean()
    Es = np.array([np.linalg.eigvalsh(bloch(th0 + 0.5 * BMAT @ (si * n)))[idx] for si in s]) - E0
    k = np.linalg.lstsq(np.vstack([s, s ** 2, s ** 3, s ** 4]).T, Es, rcond=None)[0]
    return k[0], k[1]


def bola_fibonacci(n):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    r = np.sqrt(1 - z * z)
    ph = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)


def S2(n):
    n = np.asarray(n, float)
    return n[..., 0] ** 2 * n[..., 1] ** 2 + n[..., 1] ** 2 * n[..., 2] ** 2 + n[..., 2] ** 2 * n[..., 0] ** 2


def helisitas(n, qs):
    """Untuk identifikasi satu-simpul di Gamma: selisih dan rerata frekuensi dua helisitas sepanjang n."""
    th0 = SIMPUL["Gamma"][0]
    E = np.array([np.linalg.eigvalsh(bloch(th0 + 0.5 * BMAT @ (q * n))) for q in qs])
    up, lo = E[:, 2] + 1.0, E[:, 0] + 1.0
    return up + lo, 0.5 * (up - lo)            # w+ - w-, (w+ + w-)/2


def statistik(x):
    q = np.quantile(x, [0, 0.05, 0.25, 0.5, 0.75, 0.95, 1])
    return dict(zip(["min", "q05", "q25", "median", "q75", "q95", "maks"], [float(v) for v in q]))


def sigma_psi(psi, rng, n_awal=48):
    """sigma(psi) = min over pairs (a, b) with a.b = cos psi of max(S2(a), S2(b))."""
    def pasangan(x):
        t, p, chi = x
        a = np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])
        u = np.cross(a, [0.3, 0.5, 0.8]); u /= np.linalg.norm(u)
        w = np.cross(a, u)
        b = np.cos(psi) * a + np.sin(psi) * (np.cos(chi) * u + np.sin(chi) * w)
        return a, b
    f = lambda x: max(S2(pasangan(x)[0]), S2(pasangan(x)[1]))
    best = (np.inf, None)
    for _ in range(n_awal):
        x0 = rng.uniform([0, 0, 0], [np.pi, 2 * np.pi, 2 * np.pi])
        r = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-11, fatol=1e-15, maxiter=6000))
        if r.fun < best[0]:
            best = (float(r.fun), r.x)
    a, b = pasangan(best[1])
    return best[0], a.tolist(), b.tolist()


def main():
    praw = open(PRE, "rb").read()
    pre = json.loads(praw)
    EPL = pre["batas_data"]["E_Pl_GeV"]
    N = bola_fibonacci(N_ARAH)
    hasil = dict(prereg=dict(berkas="data/prereg_LIV_K4.json", sha256=hashlib.sha256(praw).hexdigest(),
                             dibekukan_utc=pre["dibekukan_utc"]),
                 konvensi=dict(t=1, a=1, d_nn=DNN, n_arah=N_ARAH, v_spin1=V1,
                               kappa="E_QG,1(n) = kappa(n) (ell_P/ell) E_P,  kappa = v d_nn/(2|c|)",
                               eta="eta(n) = (ell/ell_P)/(2 kappa(n)) = (ell/ell_P) S2(n)/sqrt2"))
    data = {}
    for nm, (th0, idx) in SIMPUL.items():
        W = np.empty((N_ARAH, len(idx))); C = np.empty((N_ARAH, len(idx)))
        for j, n in enumerate(N):
            _, w, c = koef_simpul(th0, idx, n)
            W[j], C[j] = w, c
        data[nm] = (W, C)
    WG, CG = data["Gamma"]; WH, CH = data["H"]; WP, CP = data["P_bawah"]

    # ---------------- kontrol wajib (K1-K7) ----------------
    K = {}
    K["K1_laju_spin1"] = float(max(np.abs(np.abs(WG[:, [0, 2]]) - V1).max(), np.abs(np.abs(WH[:, [0, 2]]) - V1).max()))
    K["K1_laju_Weyl"] = float(np.abs(np.abs(WP) - 1 / (2 * np.sqrt(3))).max())
    K["K1_pita_datar_w"] = float(max(np.abs(WG[:, 1]).max(), np.abs(WH[:, 1]).max()))
    alpha = np.array([koef_simpul(np.zeros(3), [3], n)[2][0] for n in N])
    K["K2_isotropi_dasar_relstd"] = float(alpha.std() / abs(alpha.mean()))
    K["K3_TR_Gamma"] = float(np.abs(CG[:, 0] - CG[:, 2]).max())
    K["K3_TR_H"] = float(np.abs(CH[:, 0] - CH[:, 2]).max())
    dev = []
    for n in N[:: N_ARAH // 40]:
        for nm in ["Gamma", "H", "P_bawah"]:
            th0, idx = SIMPUL[nm]
            _, c_fit = cocok_polinom(th0, idx, n)
            dev.append(np.abs(c_fit - koef_simpul(th0, idx, n)[2]).max())
    K["K4_gangguan_vs_cocok"] = float(max(dev))
    K["K5_cermin_kiral"] = float(np.abs(CH[:, [0, 2]] + CG[:, [2, 0]]).max())
    K["K6_hukum_S2"] = float(max(np.abs(CG[:, 2] - S2(N) / 8).max(), np.abs(CG[:, 0] - S2(N) / 8).max()))
    qs = np.linspace(0.005, 0.08, 16)
    k7 = []
    for n in [np.array([1., 0, 0]), np.array([1., 1, 0]) / np.sqrt(2), np.ones(3) / np.sqrt(3), N[17], N[1234]]:
        _, rata = helisitas(n, qs)
        k7.append(abs(np.polyfit(qs, rata, 5)[::-1][2]))
    bi100, _ = helisitas(np.array([1., 0, 0]), qs)
    K["K7_rerata_tanpa_q2"] = float(max(k7))
    K["K7_selisih_nol_100"] = float(np.abs(bi100).max())
    ambang = dict(K1_laju_spin1=1e-9, K1_laju_Weyl=1e-9, K1_pita_datar_w=1e-9, K2_isotropi_dasar_relstd=1e-9,
                  K3_TR_Gamma=1e-10, K3_TR_H=1e-10, K4_gangguan_vs_cocok=1e-5, K5_cermin_kiral=1e-10,
                  K6_hukum_S2=1e-12, K7_rerata_tanpa_q2=1e-9, K7_selisih_nol_100=1e-9)
    K["lulus"] = {k: bool(K[k] < v) for k, v in ambang.items()}
    K["semua_lulus"] = all(K["lulus"].values())
    hasil["kontrol"] = K
    if not K["semua_lulus"]:
        json.dump(hasil, open(OUT, "w"), indent=1, ensure_ascii=False)
        print("KONTROL GAGAL — tak ada angka yang dibekukan:", K["lulus"])
        sys.exit(1)

    # ---------------- hukum sudut dan rerata helisitas ----------------
    kappa = V1 * DNN / (2 * np.abs(CG[:, 2]))
    eta1 = S2(N) / np.sqrt(2)                               # eta pada ell = ell_P
    dcub = []
    for n in N[:: N_ARAH // 200]:
        _, rata = helisitas(n, qs)
        dcub.append(np.polyfit(qs, rata, 5)[::-1][3])
    dcub = np.array(dcub)
    EQG2 = np.sqrt(1 / (32 * np.abs(dcub)))                 # E_QG,2/E_P pada ell = ell_P, konvensi LHAASO n=2
    hasil["hukum"] = dict(
        c_kerucut="c(n) = S2(n)/8 (t a^2), S2 = nx^2 ny^2 + ny^2 nz^2 + nz^2 nx^2; sama di kerucut atas dan bawah",
        kappa="kappa(n) = 1/(sqrt2 S2(n)) in [3/sqrt2, tak hingga); tak hingga sepanjang <100>",
        eta="eta(n) = (ell/ell_P) S2(n)/sqrt2 in [0, 1/(3 sqrt2)]",
        kappa_min=float(kappa.min()), kappa_min_analitik=3 / np.sqrt(2), kappa_stat=statistik(kappa),
        eta_maks_pada_ell_P=float(eta1.max()), eta_maks_analitik=1 / (3 * np.sqrt(2)), eta_stat=statistik(eta1),
        rerata_helisitas=dict(suku_q2="nol (K7)", d_q3=statistik(dcub),
                              E_QG2_per_EP_pada_ell_P=statistik(EQG2), arah="subluminal"),
        pita_datar="c = -1/16 + S4/8 (S4 = sum n_i^4)",
        weyl_P="c = 1/(24 sqrt3) pm nx ny nz/4 (suku ganjil-arah; P bukan titik invarian balik-waktu); tidak dibandingkan dengan data")
    co = np.linalg.lstsq(np.vstack([np.ones(N_ARAH), (N ** 4).sum(1)]).T, CG[:, 1], rcond=None)[0]
    xyz = N[:, 0] * N[:, 1] * N[:, 2]
    cw = np.linalg.lstsq(np.vstack([np.ones(N_ARAH), xyz]).T, CP[:, 0], rcond=None)[0]
    hasil["hukum"]["cek_pita_datar"] = [float(co[0]), float(co[1])]
    hasil["hukum"]["cek_weyl"] = [float(cw[0]), float(cw[1]), 1 / (24 * np.sqrt(3))]

    # ---------------- konsekuensi data ----------------
    B = pre["batas_data"]
    pol = []
    for s in B["polarisasi"]:
        e = s["eta_maks"]
        pol.append(dict(sumber=ERATA_SUMBER.get(s["sumber"], s["sumber"]), objek=s["objek"], eta_maks=e,
                        ell_maks_arah_terburuk=float(e / eta1.max()),
                        pecahan_orientasi_lolos_pada_ell_P=float(np.mean(eta1 <= e)),
                        pecahan_orientasi_lolos_analitik=float(1.5 * np.sqrt(2) * e),
                        catatan="satu sumber: orientasi bebas selalu lolos (S2 = 0 di <100>)"))
    tof = []
    for s in B["waktu_tempuh_n1"]:
        bs = s.get("E_QG1_sub_EP", s.get("E_QG1_sub_GeV", 0) / EPL)
        bp = s.get("E_QG1_sup_EP", s.get("E_QG1_sup_GeV", 0) / EPL)
        tof.append(dict(sumber=ERATA_SUMBER.get(s["sumber"], s["sumber"]), B_sub_EP=float(bs), B_sup_EP=float(bp),
                        ell_maks_arah_terburuk_sub=float(kappa.min() / bs), ell_maks_arah_terburuk_sup=float(kappa.min() / bp),
                        pecahan_orientasi_lolos_pada_ell_P_sub=float(np.mean(kappa >= bs)),
                        pecahan_orientasi_lolos_pada_ell_P_sup=float(np.mean(kappa >= bp))))
    b2 = B["waktu_tempuh_n2"][0]["E_QG2_EP"]
    hasil["konsekuensi"] = dict(
        H_LIV_a_polarisasi=pol,
        H_LIV_a_waktu_tempuh_linear="tak ada: rerata helisitas tanpa suku linear",
        H_LIV_a_waktu_tempuh_kuadratik=dict(batas_E_QG2_EP=b2, ell_maks_arah_terburuk=float(EQG2.min() / b2)),
        H_LIV_b_waktu_tempuh=tof)
    hasil["erata_prereg"] = [dict(tertulis=k, benar=v, catatan="nama penulis keliru di pra-registrasi; angka benar")
                             for k, v in ERATA_SUMBER.items()
                             if any(s["sumber"] == k for s in B["polarisasi"] + B["waktu_tempuh_n1"])]

    # ---------------- dua sumber: sigma(psi) ----------------
    rng = np.random.default_rng(20261202)
    psis = np.arange(0, 181, 5)
    tab = []
    for pdeg in psis:
        p = np.radians(pdeg)
        s_num, a, b = sigma_psi(p, rng)
        s_sebidang = min(np.sin(p) ** 2, np.cos(p) ** 2) / 4
        tab.append(dict(psi_derajat=int(pdeg), sigma_numerik=s_num, sigma_sebidang=float(s_sebidang),
                        selisih=float(s_sebidang - s_num), a=a, b=b))
    eta_ketat = min(s["eta_maks"] for s in B["polarisasi"])
    for r in tab:
        r["ell_maks_per_ell_P_eta_ketat"] = (float(np.sqrt(2) * eta_ketat / r["sigma_numerik"])
                                             if r["sigma_numerik"] > 1e-14 else None)
    gen = [r for r in tab if 20 <= r["psi_derajat"] <= 70 or 110 <= r["psi_derajat"] <= 160]
    hasil["dua_sumber"] = dict(
        definisi="sigma(psi) = min_{a.b=cos psi} max(S2(a), S2(b)); ell_maks(psi) = sqrt2 eta / sigma(psi)",
        eta_dipakai=eta_ketat, tabel=tab,
        ramalan_agen_sebidang_selisih_maks=float(max(r["selisih"] for r in tab)),
        ramalan_agen_gugur=bool(max(r["selisih"] for r in tab) > 1e-6),
        rentang_ell_maks_psi_umum=[float(min(r["ell_maks_per_ell_P_eta_ketat"] for r in gen)),
                                   float(max(r["ell_maks_per_ell_P_eta_ketat"] for r in gen))])
    json.dump(hasil, open(OUT, "w"), indent=1, ensure_ascii=False, allow_nan=False)
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("kontrol lulus:", K["semua_lulus"], "| prereg:", hasil["prereg"]["sha256"][:16], "| hasil sha256:", h[:16])


if __name__ == "__main__":
    main()
