
import numpy as np, pickle, os, json, math, time, sys
L=int(sys.argv[1]); TMAX=int(sys.argv[2]); OUT=sys.argv[3]; CK=[int(x) for x in sys.argv[4].split(",")]; STATE=sys.argv[5]
C=os.environ["CS_WORKDIR"]+"/.cache/"
FL=pickle.load(open(C+"flags_k4.pkl","rb")); inc,Pd,Qd=FL["inc"],FL["P"],FL["Q"]
Tm=np.array([[-1,1,1],[-1,1,-1],[1,1,-1]],float)
fl=[(y,x,tuple(int(a) for a in tau),s*math.sqrt(p),math.sqrt(q)) for (y,x,tau,s,t),p,q in zip(inc,Pd,Qd)]
nf=len(fl); Mq=np.zeros((nf,10),np.float32)
for i,f in enumerate(fl): Mq[i,f[0]]=f[4]
ii=np.arange(L); ii=np.where(ii>=L//2,ii-L,ii); I,J,K=np.meshgrid(ii,ii,ii,indexing="ij")
pos=(np.stack([I,J,K],-1)@Tm).astype(np.float32); del I,J,K
rn=np.linalg.norm(pos,axis=-1); r2=rn**2
k=np.arange(48)+0.5; th=np.arccos(1-2*k/48); ph=np.pi*(1+5**0.5)*k
dirs=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],1)
PE=[1e-8,1e-10,1e-12]
def radii99(m,ang):
    mm_=m.ravel(); keep=mm_>1e-14; mm_=mm_[keep]; r=pos.reshape(-1,3)[keep]; rr_=rn.ravel()[keep]
    u=r/np.maximum(rr_,1e-12)[:,None]; out=[]
    for d in dirs:
        sel=(u@d>np.cos(np.radians(ang)))&(rr_>0); a=mm_[sel]; b=rr_[sel]; o=np.argsort(b); cs=np.cumsum(a[o],dtype=np.float64); out.append(b[o][np.searchsorted(cs,0.99*cs[-1])])
    return np.array(out,float)
def radii_eps(m,ang,pe):
    mm_=m.ravel(); keep=mm_>=pe; r=pos.reshape(-1,3)[keep]; rr_=rn.ravel()[keep]; u=r/np.maximum(rr_,1e-12)[:,None]
    return np.array([rr_[(u@d>np.cos(np.radians(ang)))&(rr_>0)].max() for d in dirs],float)
psi=np.zeros((nf,L,L,L),np.float32)
if STATE=="a":
    for i,(y,x,tau,wP,_) in enumerate(fl):
        if x==0: psi[(i,)+tuple((-np.array(tau))%L)]+=wP
else:
    rg=np.random.default_rng(20261219); amp=rg.normal(size=nf); amp/=np.linalg.norm(amp)
    for i,(y,x,tau,wP,_) in enumerate(fl): psi[(i,)+tuple((-np.array(tau))%L)]+=amp[i]
nrm0=float((psi.astype(np.float64)**2).sum()); psi/=np.float32(math.sqrt(nrm0))
res={}; t0=time.time(); c=np.zeros((10,L,L,L),np.float32)
for t in range(1,TMAX+1):
    c[:]=0
    for i,(y,x,tau,wP,_) in enumerate(fl): c[x]+=np.float32(wP)*np.roll(psi[i],shift=tau,axis=(0,1,2))
    for i,(y,x,tau,wP,_) in enumerate(fl):
        psi[i]*=-1; psi[i]+=np.float32(2*wP)*np.roll(c[x],shift=tuple(-a for a in tau),axis=(0,1,2))
    P2=psi.reshape(nf,-1); CH=1<<20
    for s0 in range(0,P2.shape[1],CH):
        blk=P2[:,s0:s0+CH]; co=Mq.T@blk; blk*=-1; blk+=2*(Mq@co)
    if t in CK:
        mc=np.einsum('i...,i...->...',psi,psi,dtype=np.float64); rec=dict(norm=float(mc.sum()), support=float(rn[mc>0].max()))
        if STATE!="support":
            for ang in (20,30):
                r=radii99(mc,ang); rec[f"m99_{ang}"]=float(r.max()/r.min())
                for pe in PE:
                    r=radii_eps(mc,ang,pe); rec[f"e{int(-math.log10(pe))}_{ang}"]=dict(ratio=float(r.max()/r.min()),rmax=float(r.max()),rmin=float(r.min()))
            rec["tepi"]=float(mc[rn>0.45*L*np.sqrt(3)].sum())
        res[t]=rec; print(t,f"{time.time()-t0:.0f}s",json.dumps(rec)[:400],flush=True); json.dump(res,open(OUT,"w"))
print("selesai",time.time()-t0)
