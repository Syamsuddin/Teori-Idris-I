"""Waktu Idrisy: dinamika J (n=1, H^2) pada graf yang TUMBUH.
Uji: (1) tau_Idrisy = panjang lintasan hiperbolik total, monoton?
     (2) entropi spektral / fraksi kasar: panah waktu?
     (3) pembalikan kecepatan: reversibel tanpa pertumbuhan, ireversibel dengan pertumbuhan?
     (4) tiga era: injeksi kuat (Planck) -> injeksi melemah (sekarang)."""
import numpy as np, sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

class Graf:
    def __init__(s): s.E=[]; s.x=np.zeros(0); s.y=np.zeros(0); s.vx=np.zeros(0); s.vy=np.zeros(0)
    @property
    def V(s): return len(s.x)
    def add(s, z, nb):
        s.x=np.append(s.x,z.real); s.y=np.append(s.y,z.imag); s.vx=np.append(s.vx,0.); s.vy=np.append(s.vy,0.)
        for j in nb: s.E.append((s.V-1,j))
    def L(s):
        L=np.zeros((s.V,s.V))
        for i,j in s.E: L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
        return L

def energy(g):
    i,j=np.array(g.E).T; dx=g.x[i]-g.x[j]; dy=g.y[i]-g.y[j]
    return np.sum((dx*dx+dy*dy)/(4*g.y[i]*g.y[j]))
def grad(g):
    i,j=np.array(g.E).T; dx=g.x[i]-g.x[j]; dy=g.y[i]-g.y[j]; q=dx*dx+dy*dy; yy=g.y[i]*g.y[j]
    gx=np.zeros(g.V); gy=np.zeros(g.V)
    np.add.at(gx,i, dx/(2*yy)); np.add.at(gx,j,-dx/(2*yy))
    np.add.at(gy,i, dy/(2*yy)-q/(4*yy*g.y[i])); np.add.at(gy,j,-dy/(2*yy)-q/(4*yy*g.y[j]))
    return gx,gy
def accel(g,gamma):
    gx,gy=grad(g); y=g.y
    ax=2*g.vx*g.vy/y - gx*y**2 - gamma*g.vx
    ay=(g.vy**2-g.vx**2)/y - gy*y**2 - gamma*g.vy
    return ax,ay
def step(g,dt,gamma):
    ax,ay=accel(g,gamma); g.vx+=0.5*dt*ax; g.vy+=0.5*dt*ay
    g.x+=dt*g.vx; g.y+=dt*g.vy; g.y=np.maximum(g.y,1e-4)
    ax,ay=accel(g,gamma); g.vx+=0.5*dt*ax; g.vy+=0.5*dt*ay
    return dt*np.sum(np.sqrt(g.vx**2+g.vy**2)/g.y)   # panjang lintasan hiperbolik
def spektral(g):
    if g.V<3: return 0.,0.
    lam,Q=np.linalg.eigh(g.L()); d=np.stack([g.x-g.x.mean(),np.log(g.y)-np.log(g.y).mean()],1)
    p=lam[:,None]*(Q.T@d)**2; p=p.sum(1)[1:];
    if p.sum()<1e-14: return 0.,0.
    p=p/p.sum(); S=-np.sum(p[p>0]*np.log(p[p>0]))/np.log(len(p))   # entropi spektral ternormalisasi
    kasar=p[len(p)//2:].sum()
    return S,kasar

def hyper_rand(z0, s):
    """titik acak pada jarak hiperbolik ~s dari z0 (arah acak)."""
    th=rng.uniform(0,2*np.pi); r=s*abs(rng.normal())
    # geodesik dari i: exp map, lalu Mobius ke z0
    w=np.tanh(r/2)*np.exp(1j*th); zi=(1j+ w*1j*(-1j))  # placeholder
    # pakai disk model: titik pada jarak r dari pusat = tanh(r/2) e^{i th}; peta disk->UHP, lalu translasi ke z0
    u=np.tanh(r/2)*np.exp(1j*th); z=1j*(1+u)/(1-u)      # UHP, jarak r dari i
    return z0.real + z0.imag*(z.real) + 1j*z0.imag*z.imag   # dilatasi+translasi (isometri) i -> z0

def jalankan(mode, T=120., dt=0.004, gamma=0., Tg=4., s0=1.5, decay=0.0, V0=4, m=2, label=""):
    g=Graf()
    for k in range(V0): g.add(1j, [j for j in range(k) if rng.random()<0.9] if k>0 else [])
    rec=[]; tau=0.; t=0.; Ninj=0.; k=0; nextg=Tg
    while t<T+1e-9:
        if mode=="tumbuh" and t>=nextg-1e-9:
            k+=1; s=s0*np.exp(-decay*t)
            nb=list(rng.choice(g.V, size=min(m,g.V), replace=False))
            z0=np.mean(g.x[nb])+1j*np.exp(np.mean(np.log(g.y[nb])))
            E0=energy(g); g.add(hyper_rand(z0,s), nb); Ninj+=energy(g)-E0; nextg+=Tg
        if abs(t-round(t/5)*5)<dt/2:
            S,kasar=spektral(g); kin=0.5*np.sum((g.vx**2+g.vy**2)/g.y**2)
            rec.append((t,g.V,energy(g),kin,tau,S,kasar,Ninj))
        tau+=step(g,dt,gamma); t+=dt
    return np.array(rec), g

def cetak(rec,judul):
    print(f"\n=== {judul} ===")
    print(f"{'t':>5} {'V':>3} {'N_G':>8} {'kinetik':>8} {'tau':>8} {'S_spek':>7} {'kasar':>6} {'N_inj':>8}")
    for r in rec[::2]: print(f"{r[0]:5.0f} {int(r[1]):3d} {r[2]:8.3f} {r[3]:8.3f} {r[4]:8.3f} {r[5]:7.3f} {r[6]:6.3f} {r[7]:8.3f}")

# ---- A. graf tumbuh, injeksi konstan, konservatif
recA,_=jalankan("tumbuh", gamma=0., s0=1.2, decay=0.0); cetak(recA,"A. tumbuh, injeksi konstan s=1.2, gamma=0")
# ---- B. graf tumbuh, injeksi melemah (pendinginan), konservatif
recB,_=jalankan("tumbuh", gamma=0., s0=2.5, decay=0.03); cetak(recB,"B. tumbuh, injeksi melemah s=2.5 e^{-0.03t}, gamma=0")
# ---- C. seperti B + gesekan Hubble
recC,_=jalankan("tumbuh", gamma=0.05, s0=2.5, decay=0.03); cetak(recC,"C. tumbuh, injeksi melemah, gamma=0.05 (gesekan Hubble)")

# ---- D. uji pembalikan: tanpa pertumbuhan vs dengan pertumbuhan
def balik(mode):
    g=Graf()
    for k in range(10): g.add(hyper_rand(1j,0.8), [j for j in range(k) if rng.random()<0.4] if k>0 else [])
    if g.V>0 and len(g.E)==0: g.E.append((0,1))
    x0,y0=g.x.copy(),g.y.copy(); dt=0.002; t=0; nextg=3.
    for i in range(int(20/dt)):
        if mode=="tumbuh" and t>=nextg-1e-9:
            nb=list(rng.choice(g.V,2,replace=False)); g.add(hyper_rand(1j,0.8),nb); nextg+=3.
        step(g,dt,0.); t+=dt
    g.vx*=-1; g.vy*=-1
    for i in range(int(20/dt)): step(g,dt,0.)
    n=len(x0); err=np.sqrt(np.mean((g.x[:n]-x0)**2+(np.log(g.y[:n])-np.log(y0))**2))
    return err
print("\n=== D. uji pembalikan kecepatan (galat kembali ke keadaan awal) ===")
print(f"tanpa pertumbuhan : {balik('tetap'):.2e}")
print(f"dengan pertumbuhan: {balik('tumbuh'):.2e}")

# gambar
fig,ax=plt.subplots(1,3,figsize=(11,3.2))
for rec,lab,c in [(recA,"A: injeksi konstan","#D63A2F"),(recB,"B: injeksi melemah","#1D1B4C"),(recC,"C: + gesekan","#0E9F96")]:
    ax[0].plot(rec[:,0],rec[:,4],lw=2,color=c,label=lab)
    ax[1].plot(rec[:,0],rec[:,5],lw=2,color=c)
    ax[2].plot(rec[:,0],rec[:,2],lw=2,color=c)
ax[0].set_title(r"Waktu Idrisy $\tau$ (panjang lintasan di $\mathbb{H}^2$)"); ax[0].legend(fontsize=8)
ax[1].set_title("Entropi spektral ternormalisasi"); ax[2].set_title(r"Materi $\langle N\rangle_G$")
for a in ax: a.set_xlabel("t"); a.grid(alpha=.3)
fig.tight_layout(); fig.savefig("waktu_idrisy.pdf")
