#!/usr/bin/env python
"""uji_plateau_hier.py — plateau gamma_min di keluarga eps = c_hier(N)/N ~ N^-1/2.
Chunk-sejati (C int8 + M tile-per-tile); chain via bentuk-tertutup O(N).
Kriteria pra-registrasi: plateau (Spearman p>0.05 & drift<10%) vs GUGUR (p<0.05 & |drift|>15%)."""
import numpy as np, json, os, sys, time, gc
from scipy.special import comb
from scipy.interpolate import interp1d

B4=[1,-9,16,-8]
V_DIA=(8*np.pi/3)*(0.5**4)/4; L_DIA=1.0
CAL_R=np.array([1.0000,0.6811,0.5609,0.5030,0.4669,0.4421])
_inv=interp1d(np.log(CAL_R),np.arange(1,7),kind='linear',fill_value='extrapolate')
def MM(r): return float(_inv(np.log(r))) if r>0 else 0.5
def c_hier(N,V=V_DIA,L=L_DIA): return (24/np.pi)*np.sqrt(N*V)/L**2

def sprinkle_diamond(N,d=4,seed=0):
    rng=np.random.default_rng(seed); pts=np.empty((N,d)); n=0
    while n<N:
        m=min((N-n)*4,200000); t=rng.random(m); rad=np.minimum(t,1-t)
        x=rng.normal(size=(m,d-1)); x/=np.linalg.norm(x,axis=1,keepdims=True)+1e-12
        u=rng.random(m)**(1/(d-1)); x=x*(rad*u)[:,None]
        take=min(m,N-n); pts[n:n+take,0]=t[:take]; pts[n:n+take,1:]=x[:take]; n+=take
    return pts

def C_diamond(pts,tile=500):
    t=pts[:,0]; x=pts[:,1:]; N=len(pts); C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,tile):
        b=min(a+tile,N)
        dT=t[None,a:b]-t[:,None]; d2=((x[None,a:b,:]-x[:,None,:])**2).sum(2)
        C[:,a:b]=((dT>0)&(dT*dT>d2)).astype(np.int8); del dT,d2
    return C

def C_kr(N,seed=0):
    rng=np.random.default_rng(seed); n1,n2=N//4,N//2
    lay=np.array([0]*n1+[1]*n2+[2]*(N-n1-n2))
    C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,1000):
        b=min(a+1000,N)
        C[:,a:b]=((lay[:,None]<lay[None,a:b])&(rng.random((N,b-a))<0.5)).astype(np.int8)
    return C

def g_chunk(C,eps,rt=1000,ct=400):
    """g tanpa memateri-alkan C float32 penuh: tile-DUA-ARAH (baris rt x kolom ct).
    M[k:kb, a:b] = C[k:kb,:] @ C[:,a:b] — kedua-faktor tile → transient terbatas."""
    N=C.shape[0]; s=np.zeros(N)
    for a in range(0,N,ct):
        b=min(a+ct,N)
        Ccol=C[:,a:b].astype(np.float32)          # N x ct
        mask=(C[:,a:b]>0)
        acc=np.zeros(b-a)
        for k0 in range(0,N,rt):
            k1=min(k0+rt,N)
            Mb=(C[k0:k1,:].astype(np.float32)@Ccol).astype(np.float64)   # rt x ct
            out=np.zeros_like(Mb)
            for k,bk in enumerate(B4):
                out += bk*comb(Mb,k)*(eps**k)*((1-eps)**np.maximum(Mb-k,0))
            out *= mask[k0:k1]
            acc += out.sum(0); del Mb,out
        s[a:b]=acc; del Ccol,mask
    gc.collect()
    return float((-1.0+eps*s).mean())

def g_chain_closed(N,eps):
    """chain: M[i,j]=j-i-1 → s_j = cumsum_{m<j} f4(m,eps). O(N)."""
    m=np.arange(N,dtype=np.float64)
    f=np.zeros(N)
    for k,bk in enumerate(B4):
        f += bk*comb(m,k)*(eps**k)*((1-eps)**np.maximum(m-k,0))
    s=np.concatenate(([0.0],np.cumsum(f)[:-1]))
    return float((-1.0+eps*s).mean())

def order_frac(C,N): return float(C.sum())/(N*(N-1)/2)

if __name__=="__main__":
    Ns=[int(v) for v in sys.argv[1].split(",")]
    outp=sys.argv[2] if len(sys.argv)>2 else "handoff/plateau_hier.json"
    os.makedirs(os.path.dirname(outp),exist_ok=True)
    rec=json.load(open(outp)) if os.path.exists(outp) else {}
    for N in Ns:
        if str(N) in rec: print(f"N={N} SKIP (sudah-ada)",flush=True); continue
        t0=time.time(); ch=c_hier(N); eps=ch/N
        C=C_diamond(sprinkle_diamond(N,4,0)); d_man=MM(order_frac(C,N)); gman=g_chunk(C,eps)
        del C; gc.collect()
        C=C_kr(N,0); d_kr=MM(order_frac(C,N)); gkr=g_chunk(C,eps)
        del C; gc.collect()
        gch=g_chain_closed(N,eps)
        pm=(d_man-4)**2; pc=9.0; pk=(d_kr-4)**2
        gmin=max((gman-gch)/max(pc-pm,1e-9),(gman-gkr)/max(pk-pm,1e-9),0.0)
        gt=max(gmin*1.5,1e-6); S={'man':gman+gt*pm,'chain':gch+gt*pc,'kr':gkr+gt*pk}
        rec[str(N)]=dict(N=N,c_hier=ch,eps=eps,gman=gman,gch=gch,gkr=gkr,gmin=gmin,
                         d_man=d_man,d_kr=d_kr,is_min=bool(S['man']<S['chain'] and S['man']<S['kr']),
                         secs=time.time()-t0)
        json.dump(rec,open(outp,"w"),indent=1)   # CAPTURE-FIRST: tulis sebelum print
        print(f"N={N} c_hier={ch:.1f} eps={eps:.5f} gmin={gmin:.5f} d_MM={d_man:.2f} "
              f"gman={gman:+.4f} gch={gch:+.4f} gkr={gkr:+.3f} min?{rec[str(N)]['is_min']} [{time.time()-t0:.0f}s]",flush=True)
    print("DONE",flush=True)
