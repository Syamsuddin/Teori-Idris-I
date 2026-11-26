"""Uji numerik Korespondensi Idrisy (n-moda, acuan bervariasi, kompleksitas, holonomi plaket)."""
import numpy as np
rng = np.random.default_rng(7)

def Omega(n):
    return np.block([[np.zeros((n,n)), -np.eye(n)], [np.eye(n), np.zeros((n,n))]])

def rand_orthosymp(n):
    # elemen U(n) ⊂ Sp(2n,R): dari matriks uniter kompleks A+iB -> [[A,-B],[B,A]]
    Z = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    Q, _ = np.linalg.qr(Z)
    A, B = Q.real, Q.imag
    return np.block([[A, -B], [B, A]])

def squeeze(n, r):
    return np.diag(np.concatenate([np.exp(r), np.exp(-r)]))

def rand_symp(n, rmax=1.0):
    r = rng.uniform(-rmax, rmax, size=n)
    return rand_orthosymp(n) @ squeeze(n, r) @ rand_orthosymp(n), r

def N_count(U, Jv, Jw, Om):
    # cacah partikel relatif: g_v = -Om J_v ; <N> = 1/4 Tr(g_w U g_v^{-1} U^T) - n/2
    n = U.shape[0]//2
    gv, gw = -Om@Jv, -Om@Jw
    return 0.25*np.trace(gw @ U @ np.linalg.inv(gv) @ U.T) - n/2

def defek(U, Jv, Jw):
    return Jw@U - U@Jv

def norma_euclid(C):
    return np.trace(C.T@C)

def norma_idrisy(C, Jv, Jw, Om):
    gv, gw = -Om@Jv, -Om@Jw
    return np.trace(np.linalg.inv(gv) @ C.T @ gw @ C)

print("=== UJI 1: acuan sama J_v=J_w=J0, n=1..4, transport Sp(2n,R) acak ===")
for n in [1,2,3,4]:
    Om = Omega(n); J0 = Om
    U, r = rand_symp(n, 1.2)
    N_bog = np.sum(np.sinh(r)**2)
    N_rel = N_count(U, J0, J0, Om)
    C = defek(U, J0, J0)
    print(f"n={n}: sum sinh^2 r = {N_bog:.6f} | <N>_rel = {N_rel:.6f} | Tr(C^T C)/8 = {norma_euclid(C)/8:.6f}")

print("\n=== UJI 2: acuan BERBEDA J_v != J_w (frame simplektik acak S_v, S_w) ===")
print("   norma Euclid GAGAL, norma Idrisy (bermetrik) BERHASIL")
for n in [1,2,3]:
    Om = Omega(n); J0 = Om
    Sv,_ = rand_symp(n, 0.8); Sw,_ = rand_symp(n, 0.8)
    Jv = Sv@J0@np.linalg.inv(Sv); Jw = Sw@J0@np.linalg.inv(Sw)
    U,_ = rand_symp(n, 1.0)
    N_rel = N_count(U, Jv, Jw, Om)
    C = defek(U, Jv, Jw)
    print(f"n={n}: <N>_rel = {N_rel:.6f} | Euclid/8 = {norma_euclid(C)/8:.6f} | Idrisy/8 = {norma_idrisy(C,Jv,Jw,Om)/8:.6f}")

print("\n=== UJI 3: Ketaksamaan Idrisy  <N> = sum sinh^2 r >= sum r^2 = C^2 (kompleksitas) ===")
for r in [0.05, 0.3, 1.0, 2.0]:
    rr = np.array([r, r/2]); print(f"r={rr}: <N>={np.sum(np.sinh(rr)**2):.5f}  C^2={np.sum(rr**2):.5f}  rasio={np.sum(np.sinh(rr)**2)/np.sum(rr**2):.4f}")

print("\n=== UJI 4: holonomi plaket (n=1) — non-aditivitas / interferensi Idrisy ===")
Om = Omega(1); J0 = Om
def R(th): c,s=np.cos(th),np.sin(th); return np.array([[c,-s],[s,c]])
def S(r): return np.diag([np.exp(r), np.exp(-r)])
r=0.6
cases = {
 "4 rotasi (U(1) murni)": [R(0.3),R(0.5),R(-0.2),R(0.9)],
 "gencet q lalu gencet p (saling batal)": [S(r), S(-r), np.eye(2), np.eye(2)],
 "gencet, gencet (searah)": [S(r), S(r), np.eye(2), np.eye(2)],
 "gencet, rotasi 45deg, gencet": [S(r), R(np.pi/4), S(r), np.eye(2)],
 "gencet, rotasi 90deg, gencet": [S(r), R(np.pi/2), S(r), np.eye(2)],
}
for name, Us in cases.items():
    W = np.eye(2)
    for U in Us: W = U@W
    per_edge = sum(norma_euclid(defek(U,J0,J0))/8 for U in Us)
    N_W = norma_euclid(defek(W,J0,J0))/8
    print(f"{name:40s}: sum per sisi = {per_edge:.5f} | <N> holonomi = {N_W:.5f}")
