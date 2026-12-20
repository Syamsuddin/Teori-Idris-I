
import numpy as np, pickle, os, math, json, time, hashlib
C=os.environ["CS_WORKDIR"]+"/.cache/"; RES="/home/claude/results/"
assert hashlib.sha256(open(RES+"prereg/prereg_EntropiVakum_K4.json").read().encode()).hexdigest().startswith("612a8985")
K=pickle.load(open(C+"kompleks_k4.pkl","rb")); E,F=K["E"],K["F"]; TL=pickle.load(open(C+"flags_k4.pkl","rb"))["TL"]
Tm=np.array([[-1,1,1],[-1,1,-1],[1,1,-1]],float)
terms=[]
for k,(a,b,o) in enumerate(E): terms.append((k,a,-1.0,(0,0,0),0)); terms.append((k,b,1.0,tuple(o),0))
for i,f in enumerate(F):
    for (k,t),s in f: terms.append((k,4+i,float(s),tuple(-np.array(t)),1))
for c,tl in enumerate(TL):
    for fi,sh,s in tl: terms.append((6+c,4+fi,float(s),tuple(sh),2))
offs=np.array([t[3] for t in terms],float)
def make_K4(Mb, w=(2.0,0.25,2.0)):
    Minv=np.linalg.inv(np.array(Mb,float))
    def H(thp):                       # thp (n,3) dalam basis baru -> D (n,20,20), urutan (genap 10, ganjil 10)
        th=thp@Minv.T; ph=np.exp(1j*th@offs.T); n=len(thp); Dm=np.zeros((n,10,10),complex)
        for j,(r,cc,co,_,ty) in enumerate(terms): Dm[:,r,cc]+=w[ty]*co*ph[:,j]
        Hm=np.zeros((n,20,20),complex); Hm[:,10:,:10]=Dm; Hm[:,:10,10:]=np.conj(np.transpose(Dm,(0,2,1))); return Hm
    return H
def S_cut(H, norb, N3, t1, t2, check=False):
    th3=2*np.pi*(np.arange(N3)+0.5)/N3; thp=np.stack([np.full(N3,t1),np.full(N3,t2),th3],1)
    w,v=np.linalg.eigh(H(thp)); sg=np.einsum('nij,nj,nkj->nik',v,np.sign(w),v.conj()); Cth=(np.eye(norb)[None]-sg)/2
    LA=N3//2; dl=np.arange(-(LA-1),LA); Cr=np.einsum('dj,jab->dab',np.exp(1j*np.outer(dl,th3)),Cth)/N3
    idx=np.arange(LA)[:,None]-np.arange(LA)[None,:]+LA-1
    CA=Cr[idx].transpose(0,2,1,3).reshape(LA*norb,LA*norb); nu=np.linalg.eigvalsh(CA)
    if check: return nu, np.trace(CA).real
    nu=np.clip(nu,1e-15,1-1e-15); return float(-(nu*np.log(nu)+(1-nu)*np.log(1-nu)).sum())/2
def avgS(H,norb,N3,Nk):
    g=2*np.pi*(np.arange(Nk)+0.5)/Nk; return float(np.mean([S_cut(H,norb,N3,a,b) for a in g for b in g]))
out={}; t0=time.time()
# ---- gerbang
Hd=lambda thp: np.array([[[0,np.exp(1j*t)],[np.exp(-1j*t),0]] for t in thp[:,2]])
g1=S_cut(Hd,2,32,0.3,1.1); print("G1 dimer: S_potong =",g1,"ln2 =",math.log(2),"selisih",abs(g1-math.log(2)),flush=True)
Hc=lambda thp: (-2*np.cos(thp[:,2]))[:,None,None].astype(complex)
s64,s128=S_cut(Hc,1,64,0,0),S_cut(Hc,1,128,0,0); print("G2 rantai kritis: selisih per potong =",s128-s64,"harapan",math.log(2)/6,"galat rel",abs((s128-s64)/(math.log(2)/6)-1),flush=True)
I3=np.eye(3,dtype=int); H0=make_K4(I3); nu,tr=S_cut(H0,20,32,0.7,2.1,check=True)
print("G3: jejak C_A =",tr,"(harapan",10*16,"); nu min/maks =",nu.min(),nu.max(),flush=True)
out["gerbang"]=dict(G1=abs(g1-math.log(2)),G2=abs((s128-s64)/(math.log(2)/6)-1),G3_tr=tr-160,G3_min=float(nu.min()),G3_max=float(nu.max()))
# ---- P1 bobot
p1=[avgS(make_K4(I3,w),20,32,6) for w in ((2.0,0.25,2.0),(1.0,1.0,1.0),(5.0,0.1,0.3))]
print("P1 bobot: <S> =",p1,"selisih rel maks",max(abs(x/p1[0]-1) for x in p1),flush=True); out["P1"]=p1
# ---- orientasi
ORI={"110_n3":[[1,0,0],[0,1,0],[0,0,1]],"110_n1":[[0,1,0],[0,0,1],[1,0,0]],"110_n2":[[0,0,1],[1,0,0],[0,1,0]],
     "100":[[0,-1,1],[1,0,1],[1,0,0]],"111":[[1,0,-1],[0,-1,-1],[0,0,1]]}
out["orientasi"]={}
for nm,Mb in ORI.items():
    Mb=np.array(Mb); assert abs(abs(np.linalg.det(Mb))-1)<1e-9
    f=Mb@Tm; nrm=np.cross(f[0],f[1]); A2=np.linalg.norm(nrm); S=avgS(make_K4(Mb),20,64,16); eta=S/(2*A2)
    out["orientasi"][nm]=dict(normal=(nrm/A2).tolist(),A2D=A2,S=S,eta=eta,ell_over_lP=2*math.sqrt(eta))
    print(f"{nm}: normal {np.round(nrm/A2,3)} A2D={A2:.4f} <S_potong>={S:.6f} eta={eta:.6f} ell/ell_P={2*math.sqrt(eta):.4f} [{time.time()-t0:.0f}s]",flush=True)
    json.dump(out,open(RES+"EntropiVakum_hasil.json","w"),indent=1)
# ---- konvergensi
S96=avgS(H0,20,96,16); S24=avgS(H0,20,64,24); S0=out["orientasi"]["110_n3"]["S"]
print(f"P2: S(N3=96)={S96:.6f} vs S(64)={S0:.6f}: {abs(S96/S0-1):.2e}",flush=True)
print(f"P3: S(Nk=24)={S24:.6f} vs S(16)={S0:.6f}: {abs(S24/S0-1):.2e}",flush=True)
out["konvergensi"]=dict(S64_16=S0,S96_16=S96,S64_24=S24)
json.dump(out,open(RES+"EntropiVakum_hasil.json","w"),indent=1); print("selesai",time.time()-t0,flush=True)
