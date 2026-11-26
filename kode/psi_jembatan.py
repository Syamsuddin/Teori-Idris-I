import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(11)
def Om(n): return np.block([[np.zeros((n,n)),-np.eye(n)],[np.eye(n),np.zeros((n,n))]])
def m_gen(n):  # generator gencetan (simetris, di sp(2n), antikomut dg J0)
    A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
    return np.block([[A,B],[B,-A]])
def J_of(S,J0): return S@J0@np.linalg.inv(S)
def sigma_of(J,O): return 0.5*np.linalg.inv(-O@J)        # kovariansi keadaan murni (vakum: I/2)
def N_rel(U,Jv,Jw,O):
    n=U.shape[0]//2; gv,gw=-O@Jv,-O@Jw
    return 0.25*np.trace(gw@U@np.linalg.inv(gv)@U.T)-n/2
def overlap(Jv,Jw,O):   # |<0_v|0_w>|^2 = 1/sqrt(det(sig_v+sig_w))
    return 1/np.sqrt(np.linalg.det(sigma_of(Jv,O)+sigma_of(Jw,O)))

print("=== A. Partikel = keterbedaan informasi (fidelitas P) ===")
for n in [1,2,3]:
    O=Om(n); J0=O
    for trial in range(2):
        Sv=expm(0.6*m_gen(n)); Sw=expm(0.6*m_gen(n))
        Jv,Jw=J_of(Sv,J0),J_of(Sw,J0)
        N=N_rel(np.eye(2*n),Jv,Jw,O); P=overlap(Jv,Jw,O)
        print(f"n={n}: <N>={N:.5f} | 1/P^2-1={1/P**2-1:.5f} | batas n(P^(-2/n)-1)={n*(P**(-2/n)-1):.5f}")

print("\n=== B. Total partikel graf vs bentuk kuadrat Laplacian (eps kecil) ===")
def graph(V,p):
    E=[(i,j) for i in range(V) for j in range(i+1,V) if rng.random()<p]
    L=np.zeros((V,V))
    for i,j in E: L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    return E,L
n=2; O=Om(n); J0=O; V=12
E,L=graph(V,0.35)
for eps in [0.02,0.1,0.3]:
    X=[m_gen(n) for _ in range(V)]
    Js=[J_of(expm(eps*X[v]),J0) for v in range(V)]
    N_exact=sum(N_rel(np.eye(2*n),Js[i],Js[j],O) for i,j in E)
    N_dir=sum(np.sum((Js[j]-Js[i])**2) for i,j in E)/8
    # bentuk spektral: stack dJ_v=J_v-J0 sebagai vektor, kuadrat Laplacian
    D=np.array([(Js[v]-J0).ravel() for v in range(V)])
    lam,Q=np.linalg.eigh(L); Dh=Q.T@D
    N_spec=np.sum(lam[:,None]*Dh**2)/8
    print(f"eps={eps}: exact={N_exact:.6f} | Dirichlet={N_dir:.6f} | spektral={N_spec:.6f} | galat rel={abs(N_exact-N_spec)/N_exact:.2e}")

print("\n=== C. Medan J halus vs kasar (spektrum rendah vs tinggi), amplitudo sama ===")
lam,Q=np.linalg.eigh(L); Xb=m_gen(n)
for name,k in [("mode halus (lambda_1)",1),("mode kasar (lambda_max)",V-1)]:
    amp=Q[:,k]/np.linalg.norm(Q[:,k])*0.6
    Js=[J_of(expm(amp[v]*Xb/np.linalg.norm(Xb)),J0) for v in range(V)]
    N=sum(N_rel(np.eye(2*n),Js[i],Js[j],O) for i,j in E)
    print(f"{name}: lambda={lam[k]:.3f} | partikel total={N:.5f}")

print("\n=== D. J seragam (vakum global) atau 'gauge murni' U_vw = S_w S_v^-1 ===")
Ss=[expm(0.5*m_gen(n)) for _ in range(V)]; Js=[J_of(S,J0) for S in Ss]
N_pure=sum(N_rel(Ss[j]@np.linalg.inv(Ss[i]),Js[i],Js[j],O) for i,j in E)
print(f"J bervariasi tapi transport = 'gauge murni': partikel total={N_pure:.2e}")
