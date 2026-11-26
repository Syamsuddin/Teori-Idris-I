"""Kecepatan Idrisy: laju rambat gangguan J pada graf (kerucut cahaya emergent / Lieb-Robinson).
Graf: kisi 2D 31x31 (jarak graf = jarak Manhattan). Dinamika: sigma-model H^2 (Makalah II/III).
Gangguan: simpul pusat diberi kecepatan awal hiperbolik A. Catat waktu tiba t_d di tiap jarak d.
Uji: (a) apakah t_d linear terhadap d (kerucut)? (b) apakah laju bergantung A (rezim Planck)?"""
import numpy as np, sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from collections import deque

n=31; V=n*n; idx=lambda i,j:i*n+j
E=[]
for i in range(n):
    for j in range(n):
        if i+1<n: E.append((idx(i,j),idx(i+1,j)))
        if j+1<n: E.append((idx(i,j),idx(i,j+1)))
I,J=np.array(E).T
c0=idx(n//2,n//2)
# jarak graf dari pusat (BFS)
adj=[[] for _ in range(V)]
for a,b in E: adj[a].append(b); adj[b].append(a)
dist=-np.ones(V,int); dist[c0]=0; q=deque([c0])
while q:
    u=q.popleft()
    for w in adj[u]:
        if dist[w]<0: dist[w]=dist[u]+1; q.append(w)

def grad(x,y):
    dx=x[I]-x[J]; dy=y[I]-y[J]; qq=dx*dx+dy*dy; yy=y[I]*y[J]
    gx=np.zeros(V); gy=np.zeros(V)
    np.add.at(gx,I, dx/(2*yy)); np.add.at(gx,J,-dx/(2*yy))
    np.add.at(gy,I, dy/(2*yy)-qq/(4*yy*y[I])); np.add.at(gy,J,-dy/(2*yy)-qq/(4*yy*y[J]))
    return gx,gy
def accel(x,y,vx,vy):
    gx,gy=grad(x,y)
    return 2*vx*vy/y-gx*y**2, (vy**2-vx**2)/y-gy*y**2

def run(A, T=14., dt=0.002, eps=1e-3):
    x=np.zeros(V); y=np.ones(V); vx=np.zeros(V); vy=np.zeros(V)
    vx[c0]=A   # kecepatan hiperbolik awal A (|v|_H = A karena y=1)
    arrival=np.full(V,np.nan); t=0.; ax,ay=accel(x,y,vx,vy)
    while t<T:
        vx+=0.5*dt*ax; vy+=0.5*dt*ay; x+=dt*vx; y+=dt*vy; y=np.maximum(y,1e-4)
        ax,ay=accel(x,y,vx,vy); vx+=0.5*dt*ax; vy+=0.5*dt*ay; t+=dt
        # "energi lokal" relatif terhadap vakum awal: jarak hiperbolik dari i + kinetik
        dloc=np.arccosh(1+(x*x+(y-1)**2)/(2*y)); kin=0.5*(vx*vx+vy*vy)/(y*y)
        sig=(dloc**2+kin) > eps*A*A        # ambang relatif terhadap amplitudo
        new=sig & np.isnan(arrival); arrival[new]=t
    return arrival

print(f"kisi {n}x{n}, pusat d=0; ambang deteksi relatif 1e-3 A^2")
hasil={}
for A in [0.05, 0.5, 2.0, 4.0]:
    arr=run(A)
    ds=np.arange(1,13); td=np.array([np.nanmedian(arr[dist==d]) for d in ds])
    ok=~np.isnan(td); p=np.polyfit(ds[ok][2:],td[ok][2:],1)
    c=1/p[0]; hasil[A]=(ds,td,c)
    print(f"\nA={A:4.2f}: t_tiba(d) = "+" ".join(f"{v:5.2f}" for v in td))
    print(f"        laju kerucut c_Idrisy = {c:.3f} lompatan/satuan waktu  (fit d>=3, R: {np.corrcoef(ds[ok][2:],td[ok][2:])[0,1]:.4f})")
    # energi per sisi awal ~ A^2/2 terkonsentrasi di 4 sisi pusat
    print(f"        energi awal = {0.5*A*A:.3f}  (~N per sisi pusat = {0.5*A*A/4:.3f})")

fig,ax=plt.subplots(figsize=(5.2,3.4))
for A,(ds,td,c) in hasil.items(): ax.plot(ds,td,"o-",lw=2,label=f"A={A}, c={c:.2f}")
ax.set_xlabel("jarak graf d (lompatan)"); ax.set_ylabel("waktu tiba t"); ax.set_title("Kerucut cahaya Idrisy"); ax.legend(fontsize=8); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig("kecepatan.pdf")
