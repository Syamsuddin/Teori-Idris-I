
import numpy as np, pickle, os, json, math, time, sys
L=int(sys.argv[1]); TMAX=int(sys.argv[2]); OUT=sys.argv[3]; CK=[int(x) for x in sys.argv[4].split(",")]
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
def n99(m):
    m=m.ravel(); m=m[m>1e-16]; m=np.sort(m)[::-1]; return int(np.searchsorted(np.cumsum(m,dtype=np.float64),0.99*m.sum(dtype=np.float64))+1)
def radii(m,ang):
    mm_=m.ravel(); keep=mm_>1e-14; mm_=mm_[keep]; r=pos.reshape(-1,3)[keep]; rr_=rn.ravel()[keep]
    u=r/np.maximum(rr_,1e-12)[:,None]; out=[]
    for d in dirs:
        sel=(u@d>np.cos(np.radians(ang)))&(rr_>0); a=mm_[sel]; b=rr_[sel]; o=np.argsort(b); cs=np.cumsum(a[o],dtype=np.float64); out.append(b[o][np.searchsorted(cs,0.99*cs[-1])])
    return np.array(out,float)
psi=np.zeros((nf,L,L,L),np.float32)
for i,(y,x,tau,wP,_) in enumerate(fl):
    if x==0: psi[(i,)+tuple((-np.array(tau))%L)]+=wP
V=0; ser=dict(T=[],Vc=[],R=[],norm=[]); front={}; t0=time.time(); c=np.zeros((10,L,L,L),np.float32)
for t in range(1,TMAX+1):
    c[:]=0
    for i,(y,x,tau,wP,_) in enumerate(fl): c[x]+=np.float32(wP)*np.roll(psi[i],shift=tau,axis=(0,1,2))
    for i,(y,x,tau,wP,_) in enumerate(fl):
        psi[i]*=-1; psi[i]+=np.float32(2*wP)*np.roll(c[x],shift=tuple(-a for a in tau),axis=(0,1,2))
    P2=psi.reshape(nf,-1); CH=1<<20
    for s0 in range(0,P2.shape[1],CH):
        blk=P2[:,s0:s0+CH]; co=Mq.T@blk; blk*=-1; blk+=2*(Mq@co)
    mc=np.einsum('i...,i...->...',psi,psi,dtype=np.float64); nrm=mc.sum(); V+=n99(mc)
    ser["T"].append(t); ser["Vc"].append(V); ser["norm"].append(float(nrm)); ser["R"].append(float(np.sqrt((mc*r2).sum()/nrm)))
    if t in CK:
        r20=radii(mc,20); r30=radii(mc,30); front[t]=dict(r20=float(r20.max()/r20.min()),r30=float(r30.max()/r30.min()),rmax=float(r20.max()))
        edge=float(mc[rn>0.45*L*np.sqrt(3)].sum()); front[t]["tepi"]=edge
        print(t,f"{time.time()-t0:.0f}s",front[t],"norm-1",nrm-1,flush=True)
        json.dump(dict(L=L,ser=ser,front=front),open(OUT,"w"))
json.dump(dict(L=L,ser=ser,front=front),open(OUT,"w")); print("selesai",time.time()-t0)
