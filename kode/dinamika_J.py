"""Dinamika medan J pada graf (n=1): E = sum_edges sinh^2(d_H/2) = total partikel.
Koordinat: z_v di setengah-bidang atas; potensial V(z)=E(z).
(a) aliran gradien (disipatif)  (b) aliran Hamilton (konservatif, Stormer-Verlet)
Pertanyaan: energi mengalir ke mode halus (materi meluruh) atau kasar (materi tumbuh)?"""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng = np.random.default_rng(5)

V = 12
E = [(i, i+1) for i in range(V-1)] + [(i, j) for i in range(V) for j in range(i+2, V) if rng.random() < 0.25]
L = np.zeros((V, V))
for i, j in E: L[i,i]+=1; L[j,j]+=1; L[i,j]-=1; L[j,i]-=1
lam, Q = np.linalg.eigh(L)
print(f"graf: V={V}, |E|={len(E)}, lambda_1={lam[1]:.3f}, lambda_max={lam[-1]:.3f}")

def energy(x, y):
    tot = 0.0
    for i, j in E:
        c = 1 + ((x[i]-x[j])**2 + (y[i]-y[j])**2) / (2*y[i]*y[j])
        tot += (c - 1) / 2            # sinh^2(d/2) = (cosh d - 1)/2
    return tot

def grad(x, y):
    gx, gy = np.zeros(V), np.zeros(V)
    for i, j in E:
        dx, dy = x[i]-x[j], y[i]-y[j]; den = 2*y[i]*y[j]; q = (dx*dx+dy*dy)
        gx[i] += dx/den; gx[j] -= dx/den
        gy[i] += dy/den - q/(2*den*y[i]); gy[j] += -dy/den - q/(2*den*y[j])
    return gx/2 * 2, gy/2 * 2   # d/dz of (c-1)/2 with c=1+q/den  -> grad = (1/2) d q/den

def grad_num(x, y, h=1e-6):
    gx, gy = np.zeros(V), np.zeros(V)
    for v in range(V):
        xp=x.copy(); xp[v]+=h; xm=x.copy(); xm[v]-=h; gx[v]=(energy(xp,y)-energy(xm,y))/(2*h)
        yp=y.copy(); yp[v]+=h; ym=y.copy(); ym[v]-=h; gy[v]=(energy(x,yp)-energy(x,ym))/(2*h)
    return gx, gy

def spectral_split(x, y):
    """fraksi 'kekasaran': bagian ||delta z||^2 pada separuh atas spektrum Laplacian."""
    d = np.stack([x - x.mean(), np.log(y) - np.log(y).mean()], 1)
    dh = Q.T @ d; p = np.sum(dh**2, 1); p = p / p.sum()
    return p[:V//2].sum(), p[V//2:].sum(), p

# kondisi awal: gangguan pada mode halus (k=1) saja
import sys
amp = float(sys.argv[1]) if len(sys.argv)>1 else 0.6
x0 = amp*Q[:,1]/np.abs(Q[:,1]).max(); y0 = np.exp(amp*Q[:,1]/np.abs(Q[:,1]).max())
print(f"energi awal (partikel total) = {energy(x0,y0):.5f}")

# --- (a) aliran gradien ---
x, y = x0.copy(), y0.copy(); dt = 0.02
rec_g = []
for t in range(4001):
    if t % 500 == 0:
        lo, hi, _ = spectral_split(x, y); rec_g.append((t*dt, energy(x,y), lo, hi))
    gx, gy = grad_num(x, y)
    x -= dt*gx*y**2; y -= dt*gy*y**2            # gradien Riemann di H^2 (metrik 1/y^2)
    y = np.maximum(y, 1e-6)
print("\n(a) ALIRAN GRADIEN (disipatif)")
print(f"{'t':>6} {'partikel':>10} {'halus':>7} {'kasar':>7}")
for r in rec_g: print(f"{r[0]:6.1f} {r[1]:10.5f} {r[2]:7.3f} {r[3]:7.3f}")

# --- (b) aliran Hamilton (geodesik di H^2 + gaya) ---
# koordinat u=x, w=log y  (metrik: du^2 + dw^2 ... tidak persis, pakai Lagrangian sederhana
# L = (1/2) sum (xdot^2+ydot^2)/y^2 - E ; integrasi Stormer-Verlet pada (x,y) dengan massa metrik
def accel(x, y, vx, vy):
    gx, gy = grad_num(x, y)
    # geodesic terms of H^2 (metric (dx^2+dy^2)/y^2): x'' = 2 x' y'/y ; y'' = (y'^2 - x'^2)/y
    ax = 2*vx*vy/y - gx*y**2
    ay = (vy**2 - vx**2)/y - gy*y**2
    return ax, ay

x, y = x0.copy(), y0.copy(); vx, vy = np.zeros(V), np.zeros(V); dt = float(sys.argv[2]) if len(sys.argv)>2 else 0.005
rec_h = []; T = 60.0; steps = int(T/dt)
ax, ay = accel(x, y, vx, vy)
for t in range(steps+1):
    if t % int(5/dt) == 0:
        lo, hi, p = spectral_split(x, y)
        kin = 0.5*np.sum((vx**2+vy**2)/y**2)
        rec_h.append((t*dt, energy(x,y), kin, energy(x,y)+kin, lo, hi))
    vx += 0.5*dt*ax; vy += 0.5*dt*ay
    x += dt*vx; y += dt*vy; y = np.maximum(y, 1e-6)
    ax, ay = accel(x, y, vx, vy)
    vx += 0.5*dt*ax; vy += 0.5*dt*ay
print("\n(b) ALIRAN HAMILTON (konservatif)")
print(f"{'t':>6} {'partikel':>10} {'kinetik':>9} {'total':>9} {'halus':>7} {'kasar':>7}")
for r in rec_h: print(f"{r[0]:6.1f} {r[1]:10.5f} {r[2]:9.5f} {r[3]:9.5f} {r[4]:7.3f} {r[5]:7.3f}")

# rata-rata waktu akhir
tail = np.array(rec_h[-6:])
print(f"\nrata-rata t>=35: partikel={tail[:,1].mean():.4f}, fraksi kasar={tail[:,5].mean():.3f}, (awal: fraksi kasar={rec_h[0][5]:.3f})")

# gambar
fig, ax1 = plt.subplots(1, 2, figsize=(9, 3.2))
rg = np.array(rec_g); rh = np.array(rec_h)
ax1[0].plot(rg[:,0], rg[:,1], lw=2, color="#0E9F96"); ax1[0].set_title("Aliran gradien: partikel meluruh"); ax1[0].set_xlabel("t"); ax1[0].set_ylabel(r"$\langle N\rangle_{\rm graf}$")
ax1[1].plot(rh[:,0], rh[:,1], lw=2, color="#D63A2F", label="partikel (potensial)")
ax1[1].plot(rh[:,0], rh[:,5], lw=2, ls="--", color="#1D1B4C", label="fraksi mode kasar")
ax1[1].set_title("Aliran Hamilton: energi mengalir ke mode kasar"); ax1[1].set_xlabel("t"); ax1[1].legend(fontsize=8)
for a in ax1: a.grid(alpha=.3)
fig.tight_layout(); fig.savefig(f"dinamika_J_{amp}.pdf")
