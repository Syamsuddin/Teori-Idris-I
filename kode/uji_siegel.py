"""Teorema Penyatu: untuk n moda, d = jarak Riemann di domain Siegel Sp(2n)/U(n) antar vakum,
   d^2 = (1/2) sum ln^2(lambda_k), lambda_k = eigen dari g_w g_v^{-1}  (= 4 sum r_i^2).
   Dugaan:  n sinh^2(d/(2 sqrt n)) <= <N> <= sinh^2(d/2),  kompleksitas C = d/2,  <N> >= C^2."""
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(42)
def Om(n): return np.block([[np.zeros((n,n)),-np.eye(n)],[np.eye(n),np.zeros((n,n))]])
def mgen(n):
    A=rng.normal(size=(n,n));A=(A+A.T)/2;B=rng.normal(size=(n,n));B=(B+B.T)/2
    return np.block([[A,B],[B,-A]])
worst=[]
print(f"{'n':>2} {'<N>':>10} {'bawah':>10} {'atas':>10} {'C^2':>8} {'d/2 vs r':>10}")
for n in [1,2,3,4,5]:
    O=Om(n); J0=O
    for k in range(400):
        Sv=expm(rng.uniform(0.1,1.2)*mgen(n)/np.sqrt(n)); Sw=expm(rng.uniform(0.1,1.2)*mgen(n)/np.sqrt(n))
        Jv,Jw=Sv@J0@np.linalg.inv(Sv),Sw@J0@np.linalg.inv(Sw)
        gv,gw=-O@Jv,-O@Jw
        N=0.25*np.trace(gw@np.linalg.inv(gv))-n/2
        lam=np.linalg.eigvals(gw@np.linalg.inv(gv)).real
        d=np.sqrt(0.5*np.sum(np.log(lam)**2))
        lo=n*np.sinh(d/(2*np.sqrt(n)))**2; hi=np.sinh(d/2)**2; C2=(d/2)**2
        # r_i dari eigen: lambda = e^{+-2r}
        r=np.sort(np.abs(np.log(lam)))[::2]/2
        worst.append((N-lo,hi-N,N-C2))
        if k==0: print(f"{n:2d} {N:10.5f} {lo:10.5f} {hi:10.5f} {C2:8.4f} {d/2:6.4f}/{np.sqrt(np.sum(r**2)):6.4f}")
w=np.array(worst)
print(f"\n2000 sampel: min(<N>-bawah)={w[:,0].min():.2e}  min(atas-<N>)={w[:,1].min():.2e}  min(<N>-C^2)={w[:,2].min():.2e}")
print("semua >= 0 (hingga presisi mesin):", bool((w>-1e-9).all()))
