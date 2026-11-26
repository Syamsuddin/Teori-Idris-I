import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, time
t0=time.time()
A = sp.load_npz("A_dyn.npz").astype(np.float64).tocsr()
N = A.shape[0]; deg = np.asarray(A.sum(axis=1)).ravel()
r = deg/deg.mean()                       # proxy laju-jam lokal (Var_lok-like)
tslice = np.arange(N)//8000

# --- K_skew dari orientasi irisan NYATA + medan-jam ---
Ac = A.tocoo(); u,v = Ac.row, Ac.col
dt = (tslice[v]-tslice[u]) % 20
sgn = np.where(dt==1, 1.0, np.where(dt==19, -1.0, 0.0))   # +1 maju-waktu
w_inh = sgn*(r[u]+r[v])/2                                  # panah tak-seragam
w_hom = sgn*1.0                                            # panah seragam (kontrol gauge)
K_inh = sp.coo_matrix((w_inh,(u,v)),shape=(N,N)).tocsr()
K_hom = sp.coo_matrix((w_hom,(u,v)),shape=(N,N)).tocsr()
ntemp = int((sgn!=0).sum())//2
print(f"tepi temporal: {ntemp:,}/{A.nnz//2:,}  r: std={r.std():.3f} range=[{r.min():.2f},{r.max():.2f}]", flush=True)

# --- curl medan-panah nyata: fluks segitiga ber-2-tepi-temporal ---
# segitiga (u; v,w di irisan t+1): fluks = eps_uv - eps_uw = e0*(r_v - r_w)/2
rng = np.random.default_rng(3)
smp = rng.choice(N, 4000, replace=False); fl=[]
Ad = A.tolil()
for uu in smp:
    nb = A.indices[A.indptr[uu]:A.indptr[uu+1]]
    up = nb[(tslice[nb]-tslice[uu])%20==1]
    if len(up)>=2:
        for _ in range(2):
            vv,ww = rng.choice(up,2,replace=False)
            if A[vv,ww]: fl.append(abs(r[vv]-r[ww])/2)
fl=np.array(fl)
print(f"curl proxy: {len(fl)} plaket sampel, median|fluks|/e0={np.median(fl):.4f}, frac>0.01={np.mean(fl>0.01):.2f}", flush=True)

# --- lambda_max bulk ---
lmax = float(spla.eigsh(A, k=1, which='LA', return_eigenvectors=False, tol=1e-4)[0])
E = -(lmax+10.0)
print(f"lam_max(A)={lmax:.2f}  E={E:.2f}  ({time.time()-t0:.0f}s)", flush=True)

# --- pilih 3 sumur segitiga di wilayah irisan 8-12, jarak BFS ~4 ---
from collections import deque
def bfs_ball(start, rad):
    dist={start:0}; q=deque([start])
    while q:
        x=q.popleft()
        if dist[x]>=rad: continue
        for y in A.indices[A.indptr[x]:A.indptr[x+1]]:
            if y not in dist: dist[y]=dist[x]+1; q.append(y)
    return dist
cand = np.where((tslice==10)&(np.abs(deg-33)<2))[0]
a = int(cand[0]); da = bfs_ball(a,6)
bs = [x for x,d in da.items() if d==4 and tslice[x]==10 and abs(deg[x]-33)<3]
b = int(bs[0]); db = bfs_ball(b,6)
cs = [x for x in bs if x in db and db[x]==4 and x!=a]
c = int(cs[0])
S3=[a,b,c]; S2=[a,b]
print(f"sumur: {S3} deg={deg[S3].astype(int)} jarak a-b={da[b]} a-c={da[c]} b-c={db[c]}", flush=True)

def M_eff(K, e0, S, wells):
    H = (-A + 1j*e0*K).tolil()
    for s_,d_ in zip(S,wells): H[s_,s_] = d_
    H = H.tocsr()
    mask = np.ones(N,bool); mask[S]=False
    B = np.where(mask)[0]
    HBB = H[B][:,B]; HSB = H[S][:,B]; HSS = H[np.ix_(S,S)].toarray()
    X = np.zeros((len(B),len(S)),complex)
    Msys = (HBB - E*sp.identity(len(B),format='csr'))
    for i in range(len(S)):
        rhs = np.asarray(HSB[i].conj().todense()).ravel()
        x,info = spla.cg(Msys, rhs, rtol=1e-10, maxiter=400)
        assert info==0, info
        X[:,i]=x
    return HSS - HSB @ X

def J_of(Mu,Md):
    _,Uu=np.linalg.eigh(Mu); _,Ud=np.linalg.eigh(Md)
    V=Uu.conj().T@Ud
    return np.imag(V[0,0]*V[1,1]*np.conj(V[0,1])*np.conj(V[1,0])), abs(V[0,1])

du3=[E-6.0,E-7.5,E-6.8]; dd3=[E-7.2,E-6.3,E-7.0]
print("\n=== n=3 pada substrat L=20 nyata ===", flush=True)
for tag,K in [("panah-homogen (kontrol gauge)",K_hom),("panah-Var_lok proxy",K_inh)]:
    for e0 in ([0.1] if 'homogen' in tag else [0.05,0.1,0.2]):
        J,v12 = J_of(M_eff(K,e0,S3,du3), M_eff(K,e0,S3,dd3))
        print(f"{tag:34s} e0={e0:<5} |V12|={v12:.3e}  J = {J: .4e}", flush=True)
print("=== n=2 kontrol teorema ===", flush=True)
J2,v12 = J_of(M_eff(K_inh,0.1,S2,du3[:2]), M_eff(K_inh,0.1,S2,dd3[:2]))
print(f"n=2 panah-Var_lok proxy e0=0.1  |V12|={v12:.3e}  J = {J2: .4e}")
print(f"total {time.time()-t0:.0f}s")
