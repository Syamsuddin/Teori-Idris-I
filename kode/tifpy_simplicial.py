"""
tifpy_simplicial — aturan tumbuh SIMPLEKS deterministik untuk SIG
=================================================================
Hasil T3b: subdivisi simpleks deterministik & bebas-koordinat MEMAKSA
dimensi spektral stabil = dimensi manifold (2->2, 3->3), sesuatu yang
tak pernah dicapai aturan proximity (SPG, lih. PSI-SIG_T3_temuan).

Kunci: menjaga graf tetap manifold diskret di TIAP langkah —
lokal, derajat terbatas, klastering tetap (bukan 0, bukan tinggi).
Deterministik + bebas-label (derajat/tepi = invarian) => kovarian KV.
"""
import numpy as np
import scipy.sparse as sp
from itertools import combinations


# ---------- 2-manifold: subdivisi 1->4 dari ikosahedron ----------
def icosahedron_faces():
    faces = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),
             (1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),
             (3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),
             (4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return faces, 12


def subdivide_triangles(faces, nverts):
    """1->4: titik-tengah tiap tepi; tiap segitiga -> 4. Tetap 2-manifold."""
    mid = {}; nid = [nverts - 1]
    def mp(u, v):
        key = (min(u, v), max(u, v))
        if key not in mid:
            nid[0] += 1; mid[key] = nid[0]
        return mid[key]
    new = []
    for (a, b, c) in faces:
        ab, bc, ca = mp(a, b), mp(b, c), mp(c, a)
        new += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
    return new, nid[0] + 1


def triangles_to_adj(faces, N):
    edges = set()
    for (a, b, c) in faces:
        edges.update([(a, b), (b, c), (c, a)])
    rows, cols = [], []
    for (u, v) in edges:
        rows += [u, v]; cols += [v, u]
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N)); A.data[:] = 1.0
    return A


# ---------- 3-manifold: subdivisi 1->8 dari 5-cell (batas 4-simpleks) ----------
def five_cell_tets():
    return list(combinations(range(5), 4)), 5


def subdivide_tets(tets, nverts):
    """1->8 (Freudenthal): 6 titik-tengah tepi; 4 tet sudut + 4 tet oktahedron."""
    mid = {}; nid = [nverts - 1]
    def mp(u, v):
        key = (min(u, v), max(u, v))
        if key not in mid:
            nid[0] += 1; mid[key] = nid[0]
        return mid[key]
    new = []
    for (a, b, c, d) in tets:
        ab, ac, ad, bc, bd, cd = mp(a,b),mp(a,c),mp(a,d),mp(b,c),mp(b,d),mp(c,d)
        new += [(a,ab,ac,ad),(b,ab,bc,bd),(c,ac,bc,cd),(d,ad,bd,cd),
                (ab,ac,ad,bd),(ab,ac,bc,bd),(ac,ad,bd,cd),(ac,bc,bd,cd)]
    return new, nid[0] + 1


def tets_to_adj(tets, N):
    edges = set()
    for t in tets:
        for u, v in combinations(t, 2):
            edges.add((u, v))
    rows, cols = [], []
    for (u, v) in edges:
        rows += [u, v]; cols += [v, u]
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N)); A.data[:] = 1.0
    return A


def grow_manifold(dim, levels):
    """Kembalikan adjacency A setelah `levels` subdivisi dari seed dim-manifold."""
    if dim == 2:
        f, N = icosahedron_faces()
        for _ in range(levels): f, N = subdivide_triangles(f, N)
        return triangles_to_adj(f, N)
    elif dim == 3:
        t, N = five_cell_tets()
        for _ in range(levels): t, N = subdivide_tets(t, N)
        return tets_to_adj(t, N)
    raise ValueError("dim harus 2 atau 3")


if __name__ == "__main__":
    from tifpy_spectral import eigs_sym, d_heat, d_weyl, d_haus
    for dim, lv in [(2, 3), (3, 4)]:
        A = grow_manifold(dim, lv); As = sp.csr_matrix(A.astype(float))
        eigs = eigs_sym(As)
        print(f"dim={dim} lvl={lv} N={A.shape[0]}: "
              f"heat={d_heat(eigs):.2f} weyl={d_weyl(eigs):.2f} haus={d_haus(As):.2f}")
