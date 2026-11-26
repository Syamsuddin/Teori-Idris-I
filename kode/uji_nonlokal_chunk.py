#!/usr/bin/env python
"""uji_nonlokal_chunk.py — aksi-non-lokal N>16000, CHUNK-MEMORI-SEJATI (anti-OOM).
Fix-OOM: JANGAN materialkan C@C float penuh. Simpan C int8 sekali; M dihitung per-KOLOM-tile;
f_smear per-tile → transient terbatas ke (N×tile), bukan N². Peak ~ C_int8 + few·(N×tile)·4B.
Estimator BIT-IDENTIK uji_nonlokal_Nbesar.py (kontinuitas). VPS 2-core → OMP=2.
"""
import numpy as np, time, json
from scipy.special import comb
from scipy.interpolate import interp1d

B4=[1,-9,16,-8]; KAPPA4=1.0; C_MESO=5.0; TILE=3000

def sprinkle_diamond(N,d,seed=0):
    rng=np.random.default_rng(seed); pts=np.empty((N,d)); n=0
    while n<N:
        m=(N-n)*4; t=rng.random(m); rad=np.minimum(t,1-t)
        if d==1:
            take=min(m,N-n); pts[n:n+take,0]=t[:take]; n+=take; continue
        x=rng.normal(size=(m,d-1)); x/=np.linalg.norm(x,axis=1,keepdims=True)+1e-12
        u=rng.random(m)**(1/(d-1)); x=x*(rad*u)[:,None]
        take=min(m,N-n); pts[n:n+take,0]=t[:take]; pts[n:n+take,1:]=x[:take]; n+=take
    return pts

def f_smear(M, eps):
    out=np.zeros_like(M, dtype=np.float64)
    for k,bk in enumerate(B4):
        out += bk*comb(M,k)*(eps**k)*((1-eps)**np.maximum(M-k,0))
    return out

def build_C_int8(t, x, N, tile=TILE):
    """C[i,j]=1 iff i≺j, int8, dibangun kolom-blok (transient terbatas)."""
    C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,tile):
        b=min(a+tile,N)
        dT=t[None,a:b]-t[:,None]
        dX2=((x[None,a:b,:]-x[:,None,:])**2).sum(2)
        C[:,a:b]=((dT>0)&(dT*dT>dX2)).astype(np.int8)
        del dT,dX2
    return C

def bd_diamond_chunk(pts, eps, tile=TILE):
    """g_ε + order-frac, CHUNK: M per-kolom-tile, f_smear per-tile. Peak ~ C_int8 + (N×tile)·few."""
    t=pts[:,0].astype(np.float64); x=pts[:,1:].astype(np.float64); N=len(pts)
    C=build_C_int8(t,x,N,tile)
    Rtot=int(C.sum())
    persum=np.zeros(N)
    for xa in range(0,N,tile):
        xb=min(xa+tile,N)
        Cx=C[:,xa:xb]                                    # int8 view (N, w)
        Mblk=np.zeros((N,xb-xa),dtype=np.float32)
        for ka in range(0,N,tile):
            kb=min(ka+tile,N)
            Mblk += C[:,ka:kb].astype(np.float32) @ Cx[ka:kb].astype(np.float32)
        rel=Cx>0
        fv=f_smear(Mblk,eps); fv*=rel
        persum[xa:xb]=fv.sum(0)
        del Mblk,fv,rel
    del C
    g=-1.0+KAPPA4*eps*persum
    return float(g.mean()), float(g.std()), Rtot/(N*(N-1)/2)

def chain_g(N, eps):
    persum=np.zeros(N)
    for j in range(1,N):
        nv=np.arange(j-1,-1,-1).astype(np.float64)
        persum[j]=f_smear(nv,eps).sum()
    g=-1.0+KAPPA4*eps*persum
    return float(g.mean())

def kr_chunk(N, eps, seed, tile=TILE):
    rng=np.random.default_rng(seed); n1,n2=N//4,N//2
    lay=np.array([0]*n1+[1]*n2+[2]*(N-n1-n2))
    C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,tile):
        b=min(a+tile,N)
        C[:,a:b]=((lay[:,None]<lay[None,a:b])&(rng.random((N,b-a))<0.5)).astype(np.int8)
    Rtot=int(C.sum()); persum=np.zeros(N)
    for xa in range(0,N,tile):
        xb=min(xa+tile,N); Cx=C[:,xa:xb]
        Mblk=np.zeros((N,xb-xa),dtype=np.float32)
        for ka in range(0,N,tile):
            kb=min(ka+tile,N)
            Mblk += C[:,ka:kb].astype(np.float32) @ Cx[ka:kb].astype(np.float32)
        rel=Cx>0; fv=f_smear(Mblk,eps); fv*=rel; persum[xa:xb]=fv.sum(0); del Mblk,fv,rel
    del C
    g=-1.0+KAPPA4*eps*persum
    return float(g.mean()), Rtot/(N*(N-1)/2)

# kalibrasi MM
print("=== kalibrasi MM r(d) ===",flush=True)
cal_d=np.arange(1,7); cal_r=[]
for d in cal_d:
    rs=[bd_diamond_chunk(sprinkle_diamond(1500,d,s),0.001)[2] for s in range(3)]
    cal_r.append(np.mean(rs)); print(f"  d={d}: r={np.mean(rs):.4f}",flush=True)
cal_r=np.array(cal_r); inv_MM=interp1d(np.log(cal_r),cal_d,kind='linear',fill_value='extrapolate')
def MM(r): return float(inv_MM(np.log(r))) if r>0 else 0.5

# uji lever-panjang: EXTEND dari 16000 → 40000
Ns=[20000,32000,48000]
nseed={20000:1,32000:1,48000:1}
kr_seed={20000:1,32000:1,48000:1}
results={}
for N in Ns:
    ns=nseed[N]; eps=C_MESO/N; t0=time.time()
    gm=[]; gsd=[]; dmm=[]
    for s in range(ns):
        mg,sg,r=bd_diamond_chunk(sprinkle_diamond(N,4,s),eps)
        gm.append(mg); gsd.append(sg); dmm.append(MM(r))
    gc=chain_g(N,eps)
    gk_list=[kr_chunk(N,eps,s) for s in range(kr_seed[N])]
    gk=np.mean([a[0] for a in gk_list]); rk=np.mean([a[1] for a in gk_list]); dmm_kr=MM(rk)
    gman=np.mean(gm); dman=np.mean(dmm)
    pen_man=(dman-4)**2; pen_chain=(1-4)**2; pen_kr=(dmm_kr-4)**2
    gmin_chain=(gman-gc)/max(pen_chain-pen_man,1e-9)
    gmin_kr=(gman-gk)/max(pen_kr-pen_man,1e-9)
    gamma_min=max(gmin_chain,gmin_kr,0)
    results[str(N)]=dict(g_man=gman,g_man_sd=float(np.mean(gsd)),g_chain=gc,g_kr=gk,
                         dmm_man=dman,dmm_kr=dmm_kr,gamma_min=float(gamma_min),n=ns)
    print(f"N={N:6d}: g_man={gman:+.3f}(sd{np.mean(gsd):.2f}) g_chain={gc:+.3f} g_KR={gk:+.3f} | d_MM man={dman:.2f} KR={dmm_kr:.2f} | gamma_min={gamma_min:.4f} [{time.time()-t0:.0f}s]",flush=True)
    json.dump(results, open("nonlokal_chunk.json","w"), indent=1)

# analisis GABUNG dgn data-lama N≤16000
from scipy.stats import spearmanr
old={1000:0.0164,2000:0.0165,4000:0.0161,8000:0.0164,16000:0.0168}
allN=sorted(list(old)+[int(k) for k in results])
gmin_all=[old[N] if N in old else results[str(N)]['gamma_min'] for N in allN]
rho,pval=spearmanr(allN,gmin_all)
p=np.polyfit(np.log(allN),np.log(gmin_all),1)[0]
print("\n=== VONIS size-invariance γ_min lever-PENUH (N=1000..40000, 40×) ===",flush=True)
print(f"  N: {allN}",flush=True)
print(f"  γ_min: {[round(g,4) for g in gmin_all]}",flush=True)
print(f"  eksponen N^{p:+.4f}, Spearman rho={rho:.3f} p={pval:.4f}, drift {(gmin_all[-1]-gmin_all[0])/gmin_all[0]:+.1%}",flush=True)
print(f"  VONIS: {'SIZE-INVARIANT KONFIRMASI lever-40× ✓' if pval>0.05 or abs(p)<0.03 else 'DRIFT'}",flush=True)
print("DONE",flush=True)
