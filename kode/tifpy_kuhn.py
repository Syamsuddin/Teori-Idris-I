"""
tifpy_kuhn — triangulasi Freudenthal-Kuhn atas torus-n untuk uji dimensi SIG
============================================================================
Konstruksi simpleks TUNGGAL yang berlaku di semua dimensi (n=2,3,4,...),
menyatukan seed ad hoc T3b (ikosahedron 2D, 5-cell 3D) dan menjangkau 4D.

Triangulasi Kuhn atas Z^n (periodik, sisi L): tiap kubus satuan dibelah
menjadi n! simpleks-n via rantai permutasi
    z, z+e_{pi(1)}, z+e_{pi(1)}+e_{pi(2)}, ..., z+sum e.
1-skeleton (graf) yang dihasilkan: titik p tersambung ke p±d untuk setiap
d in {0,1}^n \ {0}. Maka graf REGULAR berderajat  deg = 2(2^n - 1):
    n=2 -> 6  (kisi segitiga!)   n=3 -> 14        n=4 -> 30.
Untuk n=2 struktur lokalnya = kisi segitiga, identik dgn interior subdivisi
ikosahedron (T3b) -> konstruksi ini adalah generalisasi-n yang mulus.

SPEKTRUM ANALITIK (invariansi translasi -> Fourier):
graf regular => L_sym = I - A/deg. Nilai eigen adjacency untuk mode
m in {0..L-1}^n:
    mu(m) = 2 * sum_{d in {0,1}^n\{0}} cos(2*pi * (m·d) / L),
sehingga  lambda_Lsym(m) = 1 - mu(m)/deg  in [0,2], eksak, tanpa diagonalisasi.

Determinisme + bebas-label (derajat & tepi = invarian) => kovarian KV.
"""
import numpy as np
import scipy.sparse as sp
from itertools import product


def connection_set(n):
    """Semua d in {0,1}^n \\ {0}  (jumlah = 2^n - 1)."""
    return np.array([d for d in product((0, 1), repeat=n) if any(d)], dtype=int)


def kuhn_degree(n):
    return 2 * (2**n - 1)


def kuhn_eigs_analytic(n, L):
    """Nilai eigen L_sym EKSAK untuk torus-n Kuhn sisi L (via Fourier)."""
    D = connection_set(n)                      # (S, n),  S = 2^n - 1
    deg = kuhn_degree(n)
    # semua mode m in {0..L-1}^n
    grids = np.meshgrid(*([np.arange(L)] * n), indexing='ij')
    M = np.stack([g.ravel() for g in grids], axis=1)      # (L^n, n)
    # mu(m) = 2 sum_d cos(2pi m·d / L)
    phase = (2 * np.pi / L) * (M @ D.T)                    # (L^n, S)
    mu = 2.0 * np.cos(phase).sum(axis=1)                   # (L^n,)
    lam = 1.0 - mu / deg
    return np.sort(np.clip(lam, 0.0, None))


def kuhn_adjacency(n, L):
    """1-skeleton sparse torus-n Kuhn (untuk BFS/Hausdorff)."""
    D = connection_set(n)
    N = L**n
    idx = np.arange(N)
    coords = np.stack(np.unravel_index(idx, (L,) * n), axis=1)   # (N, n)
    rows, cols = [], []
    for d in D:
        nc = (coords + d) % L
        neigh = np.ravel_multi_index([nc[:, k] for k in range(n)], (L,) * n)
        rows.append(idx); cols.append(neigh)
    r = np.concatenate(rows); c = np.concatenate(cols)
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    A = A + A.T                                # simetrikan -> tambah arah -d
    A.data[:] = 1.0
    return A


if __name__ == "__main__":
    from tifpy_spectral import d_heat, d_weyl, d_haus
    print("Triangulasi Kuhn torus-n — uji dimensi spektral")
    for n, L in [(2, 60), (3, 24), (4, 10)]:
        eigs = kuhn_eigs_analytic(n, L)
        A = kuhn_adjacency(n, L)
        print(f"n={n} L={L} N={L**n:>6} deg={kuhn_degree(n):>2} | "
              f"heat={d_heat(eigs):.3f} weyl={d_weyl(eigs):.3f} haus={d_haus(A):.3f}")
