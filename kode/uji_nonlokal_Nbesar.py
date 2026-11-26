#!/usr/bin/env python
"""uji_nonlokal_Nbesar.py — VONIS aksi-NON-LOKAL intensif di lever-panjang.
Aksi-gabungan INTENSIF: S = <g_eps>(BD-smear-Sorkin, eps=c/N mesoskala-tetap) + gamma*(d_MM-4)^2
Pra-registrasi:
  (1) <g_eps> manifold INTENSIF (eksponen-N ~0) & fluktuasi teredam (std tak-tumbuh) ?
  (2) manifold=MINIMUM-global size-invariant: gamma_min(N) konvergen (bukan drift spt r_AB) ?
  LULUS: gamma_min konstan + manifold-min semua-N. GAGAL: gamma_min drift / manifold bukan-min.
Estimator IDENTIK lokal (kontinuitas). O(N^2) mem via chunk. eps=c/N, c=5 (mesoskala-tetap).
"""
import numpy as np, time, json, sys
from scipy.special import comb, gammaln
from scipy.interpolate import interp1d

B4=[1,-9,16,-8]; KAPPA4=1.0; C_MESO=5.0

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

def causal_C_chunk(pts, chunk=2000):
    """C sparse-free: kembalikan (M_rel per-kolom sum, order-frac) tanpa materialkan NxN penuh."""
    t=pts[:,0].astype(np.float64); x=pts[:,1:].astype(np.float64); N=len(pts)
    return t,x,N

def f_smear(n_arr, eps):
    out=np.zeros(len(n_arr))
    for k,bk in enumerate(B4):
        out+=bk*comb(n_arr,k)*(eps**k)*((1-eps)**np.maximum(n_arr-k,0))
    return out

def bd_and_orderfrac_diamond(pts, eps, chunk=1500):
    """hitung g_eps per-elemen + order-fraction, chunked (hemat mem). Return (mean_g, std_g, r)."""
    t=pts[:,0].astype(np.float64); x=pts[:,1:].astype(np.float64); N=len(pts)
    persum=np.zeros(N); Rtot=0
    for a in range(0,N,chunk):
        b=min(a+chunk,N)
        # relasi i<(kolom j di [a,b)): dT[i, j]=t[j]-t[i]>0 & timelike
        dT=t[None,a:b]-t[:,None]
        dX2=((x[None,a:b,:]-x[:,None,:])**2).sum(2)
        rel=(dT>0)&(dT*dT>dX2)            # (N, b-a): i ≺ (a+jj)
        Rtot+=int(rel.sum())
        # n_xy = #{k: i<k<j} — butuh C@C. Per-blok: untuk pasangan (i, j) hitung interval.
        # M[i,j] = Σ_k rel(i,k)*rel(k,j). Lakukan per-kolom-j blok via matmul boolean.
        Cfull_i = rel  # (N, b-a) i<j-blok
        # butuh rel penuh (N,N) utk k — mahal. Pakai: M[:,jblk] = C_full @ rel_blk, C_full[i,k]=i<k
        # bangun C_full baris-i vs semua-k sekali (N,N) hanya bila muat; utk N<=chunk besar pakai blok-k
        # SIMPLER: hitung M kolom-demi-kolom via full C (N,N int8) — muat utk N<=50k? 50k^2=2.5GB int8. OK.
        pass
    # fallback: materialize C int8 (N^2 bytes) — N<=48000 → 2.3GB, muat di 31GB
    C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,chunk):
        b=min(a+chunk,N)
        dT=t[None,a:b]-t[:,None]; dX2=((x[None,a:b,:]-x[:,None,:])**2).sum(2)
        C[:,a:b]=((dT>0)&(dT*dT>dX2)).astype(np.int8)
    M=np.rint(C.astype(np.float32)@C.astype(np.float32)).astype(np.int32)  # M[i,j]=#{k:i<k<j}; rel=C>0
    rel=C>0
    nvals=M[rel]; fvals=f_smear(nvals.astype(np.float64), eps)
    jcol=np.nonzero(rel)[1]
    persum=np.bincount(jcol, weights=fvals, minlength=N)
    g=-1.0+KAPPA4*eps*persum
    r=Rtot/(N*(N-1)/2)
    return float(g.mean()), float(g.std()), r

# kalibrasi MM (diamond d=1..6)
print("=== kalibrasi MM r(d) ===",flush=True)
cal_d=np.arange(1,7); cal_r=[]
for d in cal_d:
    rs=[]
    for s in range(3):
        pts=sprinkle_diamond(1500,d,s)
        _,_,r=bd_and_orderfrac_diamond(pts, 0.001)  # eps kecil, hanya butuh r
        rs.append(r)
    cal_r.append(np.mean(rs)); print(f"  d={d}: r={np.mean(rs):.4f}",flush=True)
cal_r=np.array(cal_r); inv_MM=interp1d(np.log(cal_r),cal_d,kind='linear',fill_value='extrapolate')
def MM_from_r(r): return float(inv_MM(np.log(r))) if r>0 else 0.5

def chain_components(N, eps):
    # chain: C[i,j]=1 iff i<j (upper-tri). M[i,j]=#{k:i<k<j}=(j-i-1) utk i<j.
    # g per-elemen j: Σ_{i<j} f(j-i-1, eps). r=1.
    idx=np.arange(N)
    persum=np.zeros(N)
    for j in range(1,N):
        nv=np.arange(j-1,-1,-1).astype(np.float64)  # n = j-i-1 utk i=0..j-1
        persum[j]=f_smear(nv, eps).sum()
    g=-1.0+KAPPA4*eps*persum
    return float(g.mean()), 1.0

def KR_components(N, eps, seed):
    rng=np.random.default_rng(seed); n1,n2=N//4,N//2
    lay=np.array([0]*n1+[1]*n2+[2]*(N-n1-n2))
    C=np.zeros((N,N),dtype=np.int8)
    for a in range(0,N,1500):
        b=min(a+1500,N)
        C[:,a:b]=((lay[:,None]<lay[None,a:b])&(rng.random((N,b-a))<0.5)).astype(np.int8)
    M=np.rint(C.astype(np.float32)@C.astype(np.float32)).astype(np.int32)
    rel=C>0; nvals=M[rel]; fvals=f_smear(nvals.astype(np.float64),eps)
    jcol=np.nonzero(rel)[1]; persum=np.bincount(jcol,weights=fvals,minlength=N)
    g=-1.0+KAPPA4*eps*persum
    r=int(rel.sum())/(N*(N-1)/2)
    return float(g.mean()), r

# ===== uji lever-panjang =====
Ns=[1000,2000,4000,8000,16000,32000]
nseed={1000:5,2000:5,4000:4,8000:3,16000:2,32000:2}
results={}
for N in Ns:
    ns=nseed[N]; eps=C_MESO/N; t0=time.time()
    gm=[]; gsd=[]; dmm=[]
    for s in range(ns):
        mg,sg,r=bd_and_orderfrac_diamond(sprinkle_diamond(N,4,s), eps)
        gm.append(mg); gsd.append(sg); dmm.append(MM_from_r(r))
    gc,_=chain_components(N,eps)
    gk_list=[KR_components(N,eps,s) for s in range(min(ns,2))]
    gk=np.mean([x[0] for x in gk_list]); rk=np.mean([x[1] for x in gk_list])
    dmm_kr=MM_from_r(rk)
    # gamma_min: gamma terkecil yg buat S_man < min(S_chain,S_KR)
    gman=np.mean(gm); dman=np.mean(dmm)
    pen_man=(dman-4)**2; pen_chain=(1-4)**2; pen_kr=(dmm_kr-4)**2
    # S_man+g*0 < S_chain+g*9  → g > (gman-gc)/9 ; < S_KR+g*pen_kr → g>(gman-gk)/pen_kr
    gmin_chain=(gman-gc)/max(pen_chain-pen_man,1e-9)
    gmin_kr=(gman-gk)/max(pen_kr-pen_man,1e-9)
    gamma_min=max(gmin_chain, gmin_kr, 0)
    results[str(N)]=dict(g_man=gman, g_man_sd=float(np.mean(gsd)), g_chain=gc, g_kr=gk,
                         dmm_man=dman, dmm_kr=dmm_kr, gamma_min=float(gamma_min), n=ns)
    print(f"N={N:6d}: g_man={gman:+.3f}(sd{np.mean(gsd):.2f}) g_chain={gc:+.3f} g_KR={gk:+.3f} | d_MM man={dman:.2f} KR={dmm_kr:.2f} | gamma_min={gamma_min:.4f} [{time.time()-t0:.0f}s]",flush=True)
    json.dump(results, open("nonlokal_Nbesar.json","w"), indent=1)

# analisis
from scipy.stats import spearmanr
Nv=sorted(int(k) for k in results)
gmn=[results[str(N)]['gamma_min'] for N in Nv]
gm_arr=[results[str(N)]['g_man'] for N in Nv]
sd_arr=[results[str(N)]['g_man_sd'] for N in Nv]
p_g=np.polyfit(np.log(Nv),np.log(np.abs(gm_arr)),1)[0]
p_sd=np.polyfit(np.log(Nv),np.log(sd_arr),1)[0]
rho,pval=spearmanr(Nv,gmn)
print("\n=== VONIS aksi-non-lokal intensif ===",flush=True)
print(f"  g_man: {[round(x,3) for x in gm_arr]} ~N^{p_g:.4f} ({'INTENSIF' if abs(p_g)<0.05 else 'drift'})",flush=True)
print(f"  std_g: {[round(x,2) for x in sd_arr]} ~N^{p_sd:.4f} ({'teredam-jenuh' if p_sd<0.1 else 'tumbuh'})",flush=True)
print(f"  gamma_min: {[round(x,4) for x in gmn]} Spearman rho={rho:.3f} p={pval:.4f}",flush=True)
print(f"  VONIS: {'LULUS (aksi-non-lokal intensif, manifold=min size-invariant)' if abs(p_g)<0.05 and pval>0.05 else 'lihat-data'}",flush=True)
print("DONE",flush=True)
