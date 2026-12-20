import numpy as np, pickle, math, os, sys
C=os.environ["CS_WORKDIR"]+"/.cache/"; sys.path.insert(0,C)
import kiral_lib as kl
FL=pickle.load(open(C+"flags_k4.pkl","rb"))
FLAGS=[(y,x,np.array(tau,float),s*math.sqrt(p),math.sqrt(q)) for (y,x,tau,s,t),p,q in zip(FL["inc"],FL["P"],FL["Q"])]
NF=len(FLAGS)
CLS=dict(v=[0,1,2,3],f=[4,5,6,7,8,9],e=[10,11,12,13,14,15],t=[16,17,18,19])   # Lowdin order: 10 columns then 10 rows
def AB(th):
    A=np.zeros((NF,10),complex); B=np.zeros((NF,10),complex)
    for i,(y,x,tau,wP,wQ) in enumerate(FLAGS): A[i,x]=wP*np.exp(1j*th@tau); B[i,y]=wQ
    return A,B
def walk(th):
    A,B=AB(th); I=np.eye(NF); RA=2*A@A.conj().T-I; RB=2*B@B.conj().T-I
    U=RB@RA; W0=np.hstack([A,B]); G=W0.conj().T@W0; ev,evec=np.linalg.eigh(G)
    W=W0@(evec@np.diag(ev**-0.5)@evec.conj().T); return U,W,A,B
def heff_disc(th):
    U,W,A,B=walk(th); UW=W.conj().T@U@W; w,V=np.linalg.eig(UW)
    eps=-np.angle(-w)   # -U = exp(-i eps)
    # orthonormalize eigvecs (UW unitary, nondegenerate mostly) via QR per degenerate block: use Schur instead
    import scipy.linalg as sl
    T,Z=sl.schur(UW,output="complex"); w=np.diag(T); eps=-np.angle(-w)
    return Z,eps,U,W,UW
def heff_cont(th,cx):
    D=kl.bloch_D(cx,th[None])[0]   # rows (odd: e,t) x cols (v,f)
    H=np.zeros((20,20),complex); H[10:,:10]=D; H[:10,10:]=D.conj().T
    e,Z=np.linalg.eigh(H); return Z,e
def moments(Zs,Es,K=6):
    m={c:np.zeros(K) for c in CLS}
    for Z,E in zip(Zs,Es):
        for k in range(1,K+1):
            d=np.real(np.einsum("ij,j,ij->i",Z,E**k,Z.conj()))
            for c,idx in CLS.items(): m[c][k-1]+=d[idx].sum()
    return {c:v/len(Zs) for c,v in m.items()}
def grid(N):
    n=(2*np.pi*np.arange(N)+np.pi)/N; return np.stack(np.meshgrid(n,n,n,indexing="ij"),-1).reshape(-1,3)
def absmom(Es,K=6):
    return np.array([np.mean([np.mean(np.abs(E)**k) for E in Es]) for k in range(1,K+1)])
def reldiff(m,am):
    out=[]
    for k in range(len(m["v"])):
        sc=am[k]
        out.append(max(abs(m["v"][k]-m["t"][k]),abs(m["f"][k]-m["e"][k]))/sc)
    return np.array(out)
