"""Rezim Planck dalam Teori Idris.
(1) Ambang Idrisy: N per sisi tempat linearitas pecah.
(2) Pertumbuhan endogen: simpul lahir bila kelengkungan lokal N_v > N*; bandingkan dengan pertumbuhan acak.
    Ukur: distribusi N per sisi, laju tumbuh, derajat, dimensi spektral d_s(t) dari kernel panas."""
import numpy as np, sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)

print("=== (1) Ambang Idrisy dari data Makalah II (26 sisi) ===")
for amp,NG,kasar in [(0.6,0.964,0.035),(2.0,15.84,0.197),(3.0,63.77,0.626)]:
    print(f"amp={amp}: N/sisi={NG/26:.3f}  r_eff=asinh(sqrt)={np.arcsinh(np.sqrt(NG/26)):.3f}  sinh^2r/r^2={np.sinh(np.arcsinh(np.sqrt(NG/26)))**2/np.arcsinh(np.sqrt(NG/26))**2:.3f}  fraksi kasar={kasar}")
print("ambang alami: <N>_sisi ~ 1  <=>  d_H ~ 2 asinh(1) = %.3f" % (2*np.arcsinh(1)))

# ---------- graf hiperbolik dengan pertumbuhan ----------
def dH(z1,z2): return np.arccosh(1+abs(z1-z2)**2/(2*z1.imag*z2.imag))
def Nedge(z1,z2): return np.sinh(dH(z1,z2)/2)**2
def midpoint(z1,z2):   # titik tengah geodesik (pendekatan: rata-rata di koordinat (x, ln y) lalu koreksi cukup untuk tujuan ini)
    return 0.5*(z1.real+z2.real) + 1j*np.exp(0.5*(np.log(z1.imag)+np.log(z2.imag)))
def kick(z,s):
    th=rng.uniform(0,2*np.pi); r=s*abs(rng.normal()); u=np.tanh(r/2)*np.exp(1j*th); w=1j*(1+u)/(1-u)
    return z.real+z.imag*w.real+1j*z.imag*w.imag

def grow(mode, Vmax=400, Nstar=1.0, s=0.35, relax=0.3, seed_V=6):
    z=[1j]*seed_V; adj=[set() for _ in range(seed_V)]
    for i in range(seed_V):
        for j in range(i+1,seed_V):
            if rng.random()<0.8: adj[i].add(j); adj[j].add(i)
    births=[]; t=0
    while len(z)<Vmax:
        t+=1
        # latar Planck: tendangan hiperbolik acak pada semua simpul (injeksi kelengkungan)
        for v in range(len(z)): z[v]=kick(z[v],s)
        # relaksasi (gradien, murah): tarik tiap simpul ke arah rata-rata tetangga
        for v in range(len(z)):
            if adj[v]:
                nb=list(adj[v]); zm=np.mean([zz.real for zz in [z[w] for w in nb]])+1j*np.exp(np.mean([np.log(z[w].imag) for w in nb]))
                z[v]=(1-relax)*z[v].real+relax*zm.real + 1j*np.exp((1-relax)*np.log(z[v].imag)+relax*np.log(zm.imag))
        # kelahiran
        if mode=="kelengkungan":
            Nv=[sum(Nedge(z[v],z[w]) for w in adj[v]) for v in range(len(z))]
            cand=[v for v in range(len(z)) if Nv[v]>Nstar]
            for v in cand:
                if len(z)>=Vmax: break
                w=max(adj[v], key=lambda w: dH(z[v],z[w]))      # sisi terpanjang dibelah
                u=len(z); z.append(midpoint(z[v],z[w])); adj.append(set())
                adj[v].discard(w); adj[w].discard(v)
                adj[u].update([v,w]); adj[v].add(u); adj[w].add(u)
                others=[q for q in adj[v]|adj[w] if q not in (u,v,w)]
                if others: q=rng.choice(others); adj[u].add(q); adj[q].add(u)   # triangulasi
                births.append(t)
        else:  # acak: jumlah kelahiran sama per langkah rata-rata (dikalibrasi dari laju kelengkungan)
            for _ in range(max(1,int(RATE))):
                if len(z)>=Vmax: break
                v=rng.integers(len(z)); w=rng.choice(list(adj[v])) if adj[v] else v
                u=len(z); z.append(midpoint(z[v],z[w])); adj.append(set())
                adj[u].update([v,w]); adj[v].add(u); adj[w].add(u); births.append(t)
    return z,adj,births,t

def analisis(z,adj,births,T,label):
    V=len(z); E=[(v,w) for v in range(V) for w in adj[v] if v<w]
    Ne=np.array([Nedge(z[v],z[w]) for v,w in E]); deg=np.array([len(a) for a in adj])
    L=np.zeros((V,V))
    for v,w in E: L[v,v]+=1;L[w,w]+=1;L[v,w]-=1;L[w,v]-=1
    lam=np.linalg.eigvalsh(L); lam=np.maximum(lam,0)
    ts=np.logspace(-1.5,2.5,60); P=np.array([np.sum(np.exp(-t*lam))/V for t in ts])
    ds=-2*np.gradient(np.log(P),np.log(ts))
    print(f"\n--- {label}: V={V}, |E|={len(E)}, langkah={T} ---")
    print(f"N per sisi: median={np.median(Ne):.3f}, rata={Ne.mean():.3f}, P(N>1)={np.mean(Ne>1):.3f}, P(N<0.1)={np.mean(Ne<0.1):.3f}")
    print(f"derajat: rata={deg.mean():.2f}, maks={deg.max()}, std={deg.std():.2f}")
    print("dimensi spektral d_s(t) (skala difusi t):")
    for i in range(0,60,6): print(f"   t={ts[i]:8.3f}  d_s={ds[i]:6.2f}")
    # d_s rata-rata pada jendela kecil dan besar
    small=ds[(ts>0.3)&(ts<3)].mean(); large=ds[(ts>10)&(ts<100)].mean()
    print(f"d_s skala kecil (0.3<t<3) = {small:.2f} ; skala besar (10<t<100) = {large:.2f}")
    return ts,ds,Ne

zk,ak,bk,Tk=grow("kelengkungan")
RATE=len(zk)/Tk
tsk,dsk,Nek=analisis(zk,ak,bk,Tk,"PERTUMBUHAN ENDOGEN (lahir bila N_v > 1)")
zr,ar,br,Tr=grow("acak")
tsr,dsr,Ner=analisis(zr,ar,br,Tr,"KONTROL: pertumbuhan acak, laju sama")

fig,ax=plt.subplots(1,2,figsize=(9,3.3))
ax[0].hist(np.log10(Nek+1e-9),bins=30,alpha=.7,color="#D63A2F",label="endogen"); ax[0].hist(np.log10(Ner+1e-9),bins=30,alpha=.5,color="#1D1B4C",label="acak")
ax[0].axvline(0,ls=":",color="k"); ax[0].set_xlabel(r"$\log_{10}\langle N\rangle_{\rm sisi}$"); ax[0].set_title("Materi per sisi"); ax[0].legend()
ax[1].semilogx(tsk,dsk,lw=2,color="#D63A2F",label="endogen"); ax[1].semilogx(tsr,dsr,lw=2,color="#1D1B4C",label="acak")
ax[1].axhline(2,ls=":",color="gray"); ax[1].set_xlabel("skala difusi t"); ax[1].set_ylabel(r"$d_s$"); ax[1].set_title("Dimensi spektral"); ax[1].legend(); ax[1].set_ylim(0,6)
for a in ax: a.grid(alpha=.3)
fig.tight_layout(); fig.savefig("planck.pdf")
