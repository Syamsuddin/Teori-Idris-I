"""(A) Ketahanan penurunan c di rezim Planck: ambang deteksi & ukuran kisi.
(B) Isotropi: kerucut cahaya pada graf ENDOGEN (tumbuh dari kelengkungan) vs kisi persegi.
    Ukuran anisotropi: sebaran waktu tiba pada jarak graf tetap, CV = std/mean."""
import numpy as np, sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from collections import deque
rng=np.random.default_rng(0)

def bfs(adj,src):
    V=len(adj); d=-np.ones(V,int); d[src]=0; q=deque([src])
    while q:
        u=q.popleft()
        for w in adj[u]:
            if d[w]<0: d[w]=d[u]+1; q.append(w)
    return d

def cone(E,V,src,A,T,dt=0.002,eps=1e-3):
    I,J=np.array(E).T
    def grad(x,y):
        dx=x[I]-x[J]; dy=y[I]-y[J]; qq=dx*dx+dy*dy; yy=y[I]*y[J]
        gx=np.zeros(V); gy=np.zeros(V)
        np.add.at(gx,I, dx/(2*yy)); np.add.at(gx,J,-dx/(2*yy))
        np.add.at(gy,I, dy/(2*yy)-qq/(4*yy*y[I])); np.add.at(gy,J,-dy/(2*yy)-qq/(4*yy*y[J]))
        return gx,gy
    def accel(x,y,vx,vy):
        gx,gy=grad(x,y); return 2*vx*vy/y-gx*y**2,(vy**2-vx**2)/y-gy*y**2
    x=np.zeros(V); y=np.ones(V); vx=np.zeros(V); vy=np.zeros(V); vx[src]=A
    arr=np.full(V,np.nan); t=0.; ax,ay=accel(x,y,vx,vy)
    while t<T:
        vx+=0.5*dt*ax; vy+=0.5*dt*ay; x+=dt*vx; y+=dt*vy; y=np.maximum(y,1e-4)
        ax,ay=accel(x,y,vx,vy); vx+=0.5*dt*ax; vy+=0.5*dt*ay; t+=dt
        sig=(np.arccosh(1+(x*x+(y-1)**2)/(2*y))**2+0.5*(vx*vx+vy*vy)/(y*y))>eps*A*A
        new=sig&np.isnan(arr); arr[new]=t
    return arr

def lattice(n):
    idx=lambda i,j:i*n+j; E=[]
    for i in range(n):
        for j in range(n):
            if i+1<n: E.append((idx(i,j),idx(i+1,j)))
            if j+1<n: E.append((idx(i,j),idx(i,j+1)))
    return E,n*n,idx(n//2,n//2)

def fit_c(arr,dist,dmin=3,dmax=12):
    ds=np.arange(dmin,dmax+1); td=np.array([np.nanmedian(arr[dist==d]) for d in ds]); ok=~np.isnan(td)
    p=np.polyfit(ds[ok],td[ok],1); return 1/p[0]
def cv_at_d(arr,dist,dmin=4,dmax=10):
    cvs=[]
    for d in range(dmin,dmax+1):
        a=arr[dist==d]; a=a[~np.isnan(a)]
        if len(a)>5: cvs.append(a.std()/a.mean())
    return np.mean(cvs)

print("=== (A) ketahanan penurunan c: kisi, A=0.05 vs A=4.0 ===")
for n in [31,41]:
    E,V,src=lattice(n); adj=[[] for _ in range(V)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    dist=bfs(adj,src)
    for eps in [1e-4,1e-3,1e-2]:
        c_lemah=fit_c(cone(E,V,src,0.05,16,eps=eps),dist); c_kuat=fit_c(cone(E,V,src,4.0,16,eps=eps),dist)
        print(f"n={n} eps={eps:.0e}: c_lemah={c_lemah:.3f}  c_kuat={c_kuat:.3f}  rasio={c_kuat/c_lemah:.4f}")

print("\n=== (B) isotropi: graf endogen vs kisi ===")
sys.argv=["x","0"]
src_code=open("planck.py").read().split("zk,ak,bk,Tk=grow")[0]
exec(src_code)
z,adjs,_,_=grow("kelengkungan",Vmax=1200)
V=len(z); E=[(v,w) for v in range(V) for w in adjs[v] if v<w]; adj=[list(s) for s in adjs]
# simpul pusat = eksentrisitas minimum di antara 60 kandidat acak
cands=rng.choice(V,60,replace=False); ecc=[bfs(adj,c).max() for c in cands]; src=int(cands[int(np.argmin(ecc))])
dist=bfs(adj,src); print(f"graf endogen V={V} |E|={len(E)}, pusat eksentrisitas={dist.max()}, jumlah simpul per d:", [int((dist==d).sum()) for d in range(1,11)])
res={}
for A in [0.05,4.0]:
    arr=cone(E,V,src,A,22); c=fit_c(arr,dist,3,10); cv=cv_at_d(arr,dist)
    res[A]=(arr,c,cv); print(f"endogen A={A}: c={c:.3f}  CV waktu-tiba pada d tetap = {cv:.3f}")
El,Vl,sl=lattice(31); adjl=[[] for _ in range(Vl)]
for a,b in El: adjl[a].append(b); adjl[b].append(a)
dl=bfs(adjl,sl)
for A in [0.05,4.0]:
    arr=cone(El,Vl,sl,A,16); print(f"kisi    A={A}: c={fit_c(arr,dl):.3f}  CV waktu-tiba pada d tetap = {cv_at_d(arr,dl):.3f}")

fig,ax=plt.subplots(1,2,figsize=(9,3.3))
for A,col in [(0.05,"#1D1B4C"),(4.0,"#D63A2F")]:
    arr=res[A][0]; m=~np.isnan(arr)&(dist>0)&(dist<=12)
    ax[0].scatter(dist[m]+rng.uniform(-.15,.15,m.sum()),arr[m],s=5,alpha=.4,color=col,label=f"A={A}, c={res[A][1]:.2f}")
ax[0].set_xlabel("jarak graf d"); ax[0].set_ylabel("waktu tiba"); ax[0].set_title("Graf endogen: kerucut cahaya"); ax[0].legend(fontsize=8)
arr=res[4.0][0]
for d in [4,6,8,10]:
    a=arr[dist==d]; a=a[~np.isnan(a)]; ax[1].hist(a,bins=20,alpha=.5,label=f"d={d}")
ax[1].set_xlabel("waktu tiba"); ax[1].set_title("Sebaran waktu tiba pada d tetap (A=4)"); ax[1].legend(fontsize=8)
for a in ax: a.grid(alpha=.3)
fig.tight_layout(); fig.savefig("isotropi.pdf")
