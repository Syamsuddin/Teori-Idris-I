import numpy as np, pickle, os, itertools, sys
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
C=os.environ["CS_WORKDIR"]+"/.cache/"
Tm=np.array([[-1,1,1],[-1,1,-1],[1,1,-1]],float)
def finish(n,links,coords):
    # links: list (u,v,dvec u->v). bipartite color by BFS
    adj=[[] for _ in range(n)]
    for k,(u,v,d) in enumerate(links): adj[u].append(k); adj[v].append(k)
    col=-np.ones(n,int); col[0]=0; st=[0]; bip=True
    while st:
        x=st.pop()
        for k in adj[x]:
            u,v,_=links[k]; y=v if u==x else u
            if col[y]<0: col[y]=1-col[x]; st.append(y)
            elif col[y]==col[x]: bip=False
    lu=[];lv=[];D=[]
    for u,v,d in links:
        if col[u]==0: lu.append(u);lv.append(v);D.append(d)
        else: lu.append(v);lv.append(u);D.append(-np.array(d))
    A=np.where(col==0)[0]; B=np.where(col==1)[0]; ia={a:i for i,a in enumerate(A)}; ib={b:i for i,b in enumerate(B)}
    rows=[ia[u] for u in lu]; cols=[ib[v] for v in lv]
    M=csr_matrix((np.arange(1,len(lu)+1),(rows,cols)),shape=(len(A),len(B)))
    mt=maximum_bipartite_matching(M,perm_type="column")
    dim=-np.ones(n,int)
    for i,j in enumerate(mt):
        a,b=A[i],B[j]; k=[k for k in adj[a] if lv[k]==b][0]; dim[a]=k; dim[b]=k
    deg=np.array([len(x) for x in adj]); md=deg.max(); ad=-np.ones((n,md),int)
    for i,x in enumerate(adj): ad[i,:len(x)]=x
    return dict(n=n,lu=np.array(lu),lv=np.array(lv),d=np.array(D,float),deg=deg,adj=ad,dim=dim,bip=bip,ok=bool((dim>=0).all()))
def srs(L):
    K=pickle.load(open(C+"kompleks_k4.pkl","rb")); X=np.array(pickle.load(open(C+"geom_k4.pkl","rb"))["X"],float)
    idx=lambda n,a: (((n[0]%L)*L+n[1]%L)*L+n[2]%L)*4+a; links=[]
    for n in itertools.product(range(L),repeat=3):
        for a,b,o in K["E"]:
            o=np.array(o); links.append((idx(n,a),idx(np.array(n)+o,b),X[b]+o@Tm-X[a]))
    return finish(4*L**3,links,None)
def cubic(L):
    idx=lambda i,j,k: ((i%L)*L+j%L)*L+k%L; links=[]
    for i,j,k in itertools.product(range(L),repeat=3):
        for e in np.eye(3,dtype=int): links.append((idx(i,j,k),idx(i+e[0],j+e[1],k+e[2]),e.astype(float)))
    return finish(L**3,links,None)
def honey(L):
    idx=lambda i,j: (i%L)*L+j%L; links=[]
    for i,j in itertools.product(range(L),repeat=2):
        links.append((idx(i,j),idx(i+1,j),np.array([1.,0,0])))
        if (i+j)%2==0: links.append((idx(i,j),idx(i,j+1),np.array([0,1.,0])))
    return finish(L*L,links,None)
def write(g,fn):
    with open(fn,"wb") as f:
        np.array([g["n"],len(g["lu"]),g["adj"].shape[1]],np.int32).tofile(f)
        g["lu"].astype(np.int32).tofile(f); g["lv"].astype(np.int32).tofile(f); g["d"].astype(np.float64).tofile(f)
        g["deg"].astype(np.int32).tofile(f); g["adj"].astype(np.int32).tofile(f); g["dim"].astype(np.int32).tofile(f)
