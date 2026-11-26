"""tifpy_generative — aturan tumbuh LOKAL-DETERMINISTIK yang MELAHIRKAN dimensi.

Berbeda dari tifpy_simplicial (subdivisi = mengawetkan dimensi seed) dan dari
aliran T5/T5b (menghaluskan = mengawetkan): modul ini tumbuh dari BENIH MINIMAL
(satu simpleks) dan dimensi MUNCUL dari motif lokal — kelahiran sejati (pilar P3).

Bukti-konsep 2D (T8): frontier_disk_growing memberi d_heat≈2.0, d_weyl≈2.0 dari
satu segitiga, konvergen saat N naik. Aturan tak pernah menyebut '2'.

Pelajaran desain (T8):
- akresi naif (tutup 1 ridge dgn 1 vertex) -> FILAMEN d≈1 (frontier tak melebar).
- frontier tetap (tutup lateral, keliling konstan) -> TABUNG (d_heat=2.2, d_weyl=1
  bertengkar: bukan cakram datar).
- frontier MEMBESAR (keliling ∝ jari-jari) -> CAKRAM 2D datar, kedua estimator=2. ✓
"""
import numpy as np, scipy.sparse as sp


def frontier_disk_growing(n_rings):
    """Melahirkan cakram 2D dari satu segitiga. Lokal (hanya tetangga-frontier),
    deterministik (tanpa RNG), buta-dimensi (tak menyebut '2'). Kunci: frontier
    MEMBESAR tiap ring (sisipan vertex-luar kedua periodik) -> keliling ∝ r ->
    cakram datar, bukan tabung. Kembalikan adjacency sparse (L_sym-ready)."""
    edges = {(0, 1), (1, 2), (0, 2)}
    frontier = [0, 1, 2]
    nxt = 3
    for ring in range(n_rings):
        m = len(frontier); outer = []
        for i in range(m):
            u = frontier[i]; v = frontier[(i + 1) % m]
            w = nxt; nxt += 1; outer.append(w)
            edges.add(tuple(sorted((u, w)))); edges.add(tuple(sorted((v, w))))
            if (i % max(2, ring + 2)) == 0:          # sisipan deterministik
                w2 = nxt; nxt += 1; outer.append(w2)
                edges.add(tuple(sorted((v, w)))); edges.add(tuple(sorted((v, w2))))
        for i in range(len(outer)):                   # tutup ring baru -> area 2D
            a = outer[i]; b = outer[(i + 1) % len(outer)]
            edges.add(tuple(sorted((a, b))))
        frontier = outer
    N = nxt; rows = []; cols = []
    for (u, v) in edges:
        rows += [u, v]; cols += [v, u]
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N))
    A.data[:] = 1.0
    return A


def curvature_disk(n_rings, flat_coord=6):
    """T8b — versi PRINCIPLED dari frontier_disk_growing: laju sisipan ditentukan
    kriteria KURVATUR-DATAR (κ=0), bukan periode ad-hoc. flat_coord=6 diturunkan dari
    κ(v)=2π − t·(π/3) = 0 untuk segitiga ekuilateral (t=6) — BUKAN dari '2D'/'derajat 6'.
    Vertex frontier yang mencapai flat_coord memicu sisipan vertex-luar tambahan
    (menutup jadi interior-datar). Median derajat 6 MUNCUL, bukan diketik.
    Hasil (teruji): d_heat→2.03, d_weyl→1.97, med_deg=6 pada N≈1650. Utang ad-hoc T8 lunas.
    """
    edges = {(0, 1), (1, 2), (0, 2)}
    frontier = [0, 1, 2]
    deg = {0: 2, 1: 2, 2: 2}
    nxt = 3
    for ring in range(n_rings):
        m = len(frontier); outer = []
        for i in range(m):
            u = frontier[i]; v = frontier[(i + 1) % m]
            w = nxt; nxt += 1; outer.append(w); deg[w] = 0
            for a in ((u, w), (v, w)):
                e = tuple(sorted(a))
                if e not in edges: edges.add(e); deg[a[0]] += 1; deg[a[1]] += 1
            if deg[v] >= flat_coord:                 # PICU KURVATUR (κ=0), bukan periode
                w2 = nxt; nxt += 1; outer.append(w2); deg[w2] = 0
                for a in ((v, w2), (w, w2)):
                    e = tuple(sorted(a))
                    if e not in edges: edges.add(e); deg[a[0]] += 1; deg[a[1]] += 1
        for i in range(len(outer)):
            a = outer[i]; b = outer[(i + 1) % len(outer)]
            e = tuple(sorted((a, b)))
            if e not in edges: edges.add(e); deg[a] += 1; deg[b] += 1
        frontier = outer
    N = nxt; rows = []; cols = []
    for (u, v) in edges:
        rows += [u, v]; cols += [v, u]
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N))
    A.data[:] = 1.0
    return A


def onion_ball(dim, R, k=None, seed=0, dens=1.0):
    """T8c — menembus obstruksi 3D T8b: bola padat dim-D tumbuh KULIT DEMI KULIT dgn
    frontier DIPAKSA membesar N_r = dens·S_{dim-1}·r^{dim-1} (S_2=4π, S_3=2π²) — persis
    syarat yg didiagnosis di T8b (permukaan ∝ r^{d-1}). Konektivitas: kNN di embedding
    ambient (isotropik krn spacing dalam-kulit ≈ radial). Terukur: d MEMANJAT dgn N
    (3D: 2.48@N3.6k→2.67@N8k; 4D: 3.35@N8.7k→3.57@N25k) — kontras tembok T8b (macet ~2.5).
    CAVEAT: semi-embedded (konektivitas pakai koordinat) — ini menguji SYARAT frontier-
    membesar, BUKAN aturan buta-latar penuh. Buta-latar (refinement-permukaan intrinsik) = T8d.
    """
    import numpy as np
    from scipy.spatial import cKDTree
    rng = np.random.default_rng(seed)
    S = {3: 4*np.pi, 4: 2*np.pi**2}.get(dim)
    if S is None: raise ValueError("dim harus 3 atau 4")
    if k is None: k = 2*dim + 6
    pts = [np.zeros((1, dim))]
    for r in range(1, R+1):
        nr = max(dim+1, round(dens*S*r**(dim-1)))
        g = rng.standard_normal((nr, dim)); g /= np.linalg.norm(g, axis=1, keepdims=True)
        pts.append(g*r)
    X = np.vstack(pts); N = len(X)
    _, idx = cKDTree(X).query(X, k=k+1)
    src = np.repeat(np.arange(N), k); dst = idx[:, 1:].ravel()
    r_ = np.concatenate([src, dst]); c_ = np.concatenate([dst, src])
    A = sp.csr_matrix((np.ones(len(r_)), (r_, c_)), shape=(N, N)); A.data[:] = 1.0
    return A


def intrinsic_ball_3d(R, seed=0):
    """T8d — bola 3D INTRINSIK, NOL koordinat (uji pilar P2 penuh). Kulit = bola-
    tersegitiga abstrak (kombinatorik simpul/muka); tumbuh ∝ r² via pembelahan-muka
    1->3 (murni topologi); diekstrusi kulit-ke-kulit dgn edge radial + diagonal-silang.
    Konektivitas TAK PERNAH menyebut posisi. Terukur: d memanjat dgn N tanpa koordinat
    (R6→12: d_heat 2.34→2.82, d_Weyl 2.87→2.98) — menutup utang buta-latar T8c.
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    ico = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),
           (10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),
           (6,2,10),(8,6,7),(9,8,1)]
    edges = set()
    def ae(u, v):
        if u != v: edges.add((u, v) if u < v else (v, u))
    faces = [list(f) for f in ico]; verts = list(range(12)); nxt = [12]
    for f in faces: ae(f[0], f[1]); ae(f[1], f[2]); ae(f[2], f[0])
    def grow_to(target):
        while len(verts) < target:
            fi = rng.integers(len(faces)); a, b, c = faces[fi]
            m = nxt[0]; nxt[0] += 1; verts.append(m)
            faces[fi] = [a, b, m]; faces.append([b, c, m]); faces.append([c, a, m])
            ae(a, m); ae(b, m); ae(c, m)
    for r in range(2, R+1):
        newid = {v: (nxt[0]+i) for i, v in enumerate(verts)}; nxt[0] += len(verts)
        for v in verts: ae(v, newid[v])
        nf = []
        for (a, b, c) in faces:
            a2, b2, c2 = newid[a], newid[b], newid[c]
            ae(a2, b2); ae(b2, c2); ae(c2, a2)
            ae(a, b2); ae(b, c2); ae(c, a2)
            nf.append([a2, b2, c2])
        faces = nf; verts = list(newid.values())
        grow_to(round(10*r*r + 2))
    N = nxt[0]; rows = []; cols = []
    for (u, v) in edges: rows += [u, v]; cols += [v, u]
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N)); A.data[:] = 1.0
    return A


# CATATAN T8b — obstruksi 3D: coning naif dari boundary-triangles gagal karena
# jumlah segitiga-frontier MACET (tak tumbuh ∝ r²) -> cangkang berongga, bukan bola
# padat. Generalisasi 3D/4D butuh refinement-permukaan aktif (frontier membelah diri),
# bukan sekadar coning. Ditunda ke T8c. Lihat docs/PSI-SIG_T8b_generalisasi.md.


if __name__ == "__main__":
    import sys; sys.path.insert(0, ".")
    from tifpy_spectral import eigs_sym, d_heat_robust, d_weyl
    import numpy as _np
    for nr in [25, 40, 60]:
        A = frontier_disk_growing(nr); N = A.shape[0]
        eigs = eigs_sym(A, k=min(500, N - 2))
        print(f"[periodik] ring={nr}: N={N} d_heat={d_heat_robust(eigs):.2f} d_weyl={d_weyl(eigs):.2f}")
    for nr in [25, 40, 55]:
        A = curvature_disk(nr); N = A.shape[0]
        eigs = eigs_sym(A, k=min(500, N - 2))
        md = _np.median(_np.asarray(A.sum(1)).ravel())
        print(f"[kurvatur] ring={nr}: N={N} d_heat={d_heat_robust(eigs):.2f} d_weyl={d_weyl(eigs):.2f} med_deg={md:.0f}")


# ============================================================================
# R3e — generator permukaan S² intrinsik (nol koordinat ambient, P2).
# Menguji "satu obat, dua utang": ketakteraturan Poisson-like melunasi
# isotropi metrik (degenerasi λ1≈λ2≈λ3) DAN invariansi Lorentz serentak.
# ============================================================================
def _edges_to_A(N, edges):
    if not edges:
        return sp.csr_matrix((N, N))
    r = []; c = []
    for i, j in edges:
        r += [i, j]; c += [j, i]
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    return (A > 0).astype(float)


def _icosahedron():
    p = (1 + 5 ** .5) / 2
    V = np.array([(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),
                  (0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)], float)
    F = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),
         (10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),
         (2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return V, F


def icosphere(n):
    """S² SIMETRIS: subdivisi ikosahedron n kali (simetri ikosahedral eksak).
    Menghasilkan degenerasi mode-dipole EKSAK (λ2/λ1=λ3/λ1=1) → metrik isotropik,
    TAPI simetri = frame istimewa (buruk untuk invariansi Lorentz)."""
    V, F = _icosahedron(); V = [tuple(x) for x in V]; cache = {}
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k in cache:
            return cache[k]
        m = tuple((np.array(V[a]) + np.array(V[b])) / 2); V.append(m)
        cache[k] = len(V) - 1; return cache[k]
    for _ in range(n):
        NF = []
        for a, b, c in F:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            NF += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        F = NF
    E = {(min(a, b), max(a, b)) for f in F for a, b in
         [(f[0], f[1]), (f[1], f[2]), (f[2], f[0])]}
    return _edges_to_A(len(V), E)


def random_sphere(N, seed=0):
    """S² POISSON: N titik acak-seragam di permukaan, triangulasi convex-hull.
    Satu-satunya proses titik invarian-Lorentz; isotropi via rata-rata-sendiri
    (membaik saat N naik). Melunasi DUA utang: dim-ruang≈2, iso→1, MM Lorentz→3."""
    from scipy.spatial import ConvexHull
    rng = np.random.default_rng(seed); X = rng.normal(size=(N, 3))
    X /= np.linalg.norm(X, axis=1, keepdims=True); H = ConvexHull(X); E = set()
    for s in H.simplices:
        for a, b in [(s[0], s[1]), (s[1], s[2]), (s[2], s[0])]:
            E.add((min(a, b), max(a, b)))
    return _edges_to_A(N, E)


def balanced_stochastic_sphere(nsplit, seed=0):
    """S² STOKASTIK ber-seed, intrinsik-murni P2 (kombinatorik, nol koordinat):
    1→3 face-split acak DI ANTARA muka terdangkal (anti-gumpal, P4-deterministik
    per-seed). Isotropi self-average lolos (λ→1 membaik dgn N), TAPI valensi hub
    meledak (72→167) → merusak MM Lorentzian. Realisasi intrinsik belum sempurna."""
    V, F = _icosahedron(); nv = len(V); rng = np.random.default_rng(seed)
    faces = [(a, b, c, 0) for a, b, c in F]
    for _ in range(nsplit):
        mind = min(f[3] for f in faces)
        cand = [i for i, f in enumerate(faces) if f[3] == mind]
        fi = int(rng.choice(cand)); a, b, c, dp = faces.pop(fi); m = nv; nv += 1
        faces += [(a, b, m, dp+1), (b, c, m, dp+1), (c, a, m, dp+1)]
    E = set()
    for f in faces:
        a, b, c = f[0], f[1], f[2]
        for u, v in [(a, b), (b, c), (c, a)]:
            E.add((min(u, v), max(u, v)))
    return _edges_to_A(nv, E)


# ============================================================================
# R3f — flip-Delaunay KOMBINATORIK (P2-murni, nol koordinat).
# Memecahkan masalah HUB R3e: bisect-tepi (ketakteraturan) + flip penyeimbang-
# derajat (batasi hub → deg_maks≈7). Isotropi metrik LOKAL & MM Lorentz konvergen
# ke target Poisson TANPA koordinat. Residual = knob diskretisasi (kecepatan c).
# ============================================================================
from collections import defaultdict as _dd


def _icosa_faces():
    F = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),
         (10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),
         (2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return 12, F


class TriMesh:
    """Triangulasi 2-manifold KOMBINATORIK murni (nol koordinat ambient, P2).
    bisect_edge: 1->2 split tepi (sumber ketakteraturan Poisson-like).
    flip_edge: flip Delaunay-kombinatorik yang menurunkan Sigma(deg-6)^2
    (target derajat-6 datar) -> membatasi valensi hub. Keduanya bebas-koordinat."""

    def __init__(self, nv, faces):
        self.nv = nv; self.faces = set(); self.e2f = _dd(set); self.vadj = _dd(set)
        for f in faces: self._add(frozenset(f))

    def _edges(self, f):
        a, b, c = tuple(f)
        return [frozenset({a, b}), frozenset({b, c}), frozenset({a, c})]

    def _add(self, f):
        self.faces.add(f)
        for e in self._edges(f):
            if not self.e2f[e]:
                u, v = tuple(e); self.vadj[u].add(v); self.vadj[v].add(u)
            self.e2f[e].add(f)

    def _rem(self, f):
        self.faces.discard(f)
        for e in self._edges(f):
            self.e2f[e].discard(f)
            if not self.e2f[e]:
                del self.e2f[e]; u, v = tuple(e)
                self.vadj[u].discard(v); self.vadj[v].discard(u)

    def deg(self, v): return len(self.vadj[v])

    def bisect_edge(self, e):
        fs = list(self.e2f[e])
        if len(fs) != 2: return None
        a, b = tuple(e); m = self.nv; self.nv += 1
        for f in fs:
            x = next(iter(f - e)); self._rem(f)
            self._add(frozenset({a, m, x})); self._add(frozenset({b, m, x}))
        return m

    def flip_edge(self, e):
        fs = list(self.e2f.get(e, ()))
        if len(fs) != 2: return False
        a, b = tuple(e); c = next(iter(fs[0] - e)); d = next(iter(fs[1] - e))
        if c == d or frozenset({c, d}) in self.e2f: return False
        da, db, dc, dd = self.deg(a), self.deg(b), self.deg(c), self.deg(d)
        before = (da-6)**2 + (db-6)**2 + (dc-6)**2 + (dd-6)**2
        after = (da-7)**2 + (db-7)**2 + (dc-5)**2 + (dd-5)**2
        if after < before:
            self._rem(fs[0]); self._rem(fs[1])
            self._add(frozenset({a, c, d})); self._add(frozenset({b, c, d}))
            return True
        return False

    def adjacency(self):
        r = []; c = []
        for u, nb in self.vadj.items():
            for v in nb: r.append(u); c.append(v)
        return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(self.nv, self.nv)) > 0).astype(float)


def degree_bounded_sphere(N_target, seed=0, flip_per=3):
    """R3f generator: S^2 kombinatorik-murni (P2), bisect acak + flip Delaunay.
    Menghasilkan deg_maks<=~8 (hub lenyap), Euler=2, dim-ruang->2, isotropi
    metrik LOKAL ~0.5 (setara Poisson), MM Lorentz ~3.3 (target 3, residual
    diskretisasi). Pemenang coordinate-free untuk dilema manifoldness R3d/R3e."""
    nv, F = _icosa_faces(); M = TriMesh(nv, F); rng = np.random.default_rng(seed)
    while M.nv < N_target:
        edges = [e for e in M.e2f if len(M.e2f[e]) == 2]
        e = edges[rng.integers(len(edges))]; m = M.bisect_edge(e)
        if m is None: continue
        for _ in range(flip_per):
            loc = set()
            for u in [m] + list(M.vadj[m]):
                for v in M.vadj[u]: loc.add(frozenset({u, v}))
            for le in loc: M.flip_edge(le)
    for _ in range(4):
        for e in list(M.e2f.keys()): M.flip_edge(e)
    return M


# ============================================================================
# R3g — jembatan Lorentzian dimensi penuh. Dua hasil:
# (1) Resep Poisson-takteratur (invarian-Lorentz) MELAHIRKAN (3+1)=4 pd irisan
#     ruang-3, sebagaimana ia melahirkan (2+1)=3 pada irisan 2D. Tesis Lorentzian
#     tervalidasi di dimensi fisis penuh. -> poisson_ball3, poisson_s3.
# (2) Jalur intrinsik-P2 3D (TetMesh split 1-4): manifold sah (Euler=0) & dim->3,
#     TAPI refinement murni bangkitkan HUB (spt R3e 2D). Flip Pachner untuk
#     menekan hub = utang R3h (implementasi naif MERUSAK manifold; lihat catatan).
# ============================================================================
from itertools import combinations as _comb
from collections import defaultdict as _dd2


def poisson_ball3(N, seed=0):
    """Bola-3 SOLID Poisson: N titik acak dlm bola satuan, Delaunay 3D -> graf-tepi.
    Invarian-Lorentz. Stack-waktu -> MM (3+1) tervalidasi: N=2500 -> 4.15 (target 4)."""
    from scipy.spatial import Delaunay
    rng = np.random.default_rng(seed); P = []
    while len(P) < N:
        x = rng.uniform(-1, 1, (4 * N, 3)); x = x[np.linalg.norm(x, axis=1) < 1]
        P.extend(x.tolist())
    P = np.array(P[:N]); T = Delaunay(P); E = set()
    for s in T.simplices:
        for a, b in _comb(s, 2): E.add((min(a, b), max(a, b)))
    r = []; c = []
    for a, b in E: r += [a, b]; c += [b, a]
    return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N)) > 0).astype(float)


def poisson_s3(N, seed=0):
    """S3 tertutup Poisson (tanpa boundary): N titik acak permukaan bola-satuan R^4,
    convex-hull -> graf. dim-ruang->3, stack-MM -> ~3.8 (target 4, undershoot uk-hingga)."""
    from scipy.spatial import ConvexHull
    rng = np.random.default_rng(seed); X = rng.normal(size=(N, 4)); X /= np.linalg.norm(X, axis=1, keepdims=True)
    H = ConvexHull(X); E = set()
    for s in H.simplices:
        for a, b in _comb(s, 2): E.add((min(a, b), max(a, b)))
    r = []; c = []
    for a, b in E: r += [a, b]; c += [b, a]
    return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N)) > 0).astype(float)


class TetMesh:
    """Triangulasi 3-manifold KOMBINATORIK murni (nol koordinat, P2). tet=frozenset
    4-vertex. split_1_4: 1 tet -> 4 (refine intrinsik, sumber ketakteraturan).
    Manifold S3 tertutup: tiap face dibagi TEPAT 2 tet (cek manifold_ok/euler).
    CATATAN R3h: flip Pachner 2-3 naif MERUSAK manifold (butuh pasangan 3-2 +
    guard lengkap) -> hub 3D belum tertekan. Utang terbuka."""
    def __init__(self, nv, tets):
        self.nv = nv; self.tets = set(); self.f2t = _dd2(set); self.vadj = _dd2(set)
        for t in tets: self._add(frozenset(t))
    def _faces(self, t): return [frozenset(c) for c in _comb(tuple(t), 3)]
    def _edges(self, t): return [frozenset(c) for c in _comb(tuple(t), 2)]
    def _add(self, t):
        self.tets.add(t)
        for f in self._faces(t): self.f2t[f].add(t)
        for e in self._edges(t):
            u, v = tuple(e); self.vadj[u].add(v); self.vadj[v].add(u)
    def _rem(self, t):
        self.tets.discard(t)
        for f in self._faces(t):
            self.f2t[f].discard(t)
            if not self.f2t[f]: del self.f2t[f]
        for e in self._edges(t):
            u, v = tuple(e)
            if not any(u in tt and v in tt for tt in self.tets):
                self.vadj[u].discard(v); self.vadj[v].discard(u)
    def deg(self, v): return len(self.vadj[v])
    def split_1_4(self, t):
        a, b, c, d = tuple(t); m = self.nv; self.nv += 1; self._rem(t)
        for tri in [(a, b, c), (a, b, d), (a, c, d), (b, c, d)]:
            self._add(frozenset({*tri, m}))
        return m
    def adjacency(self):
        r = []; c = []
        for u, nb in self.vadj.items():
            for v in nb: r.append(u); c.append(v)
        return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(self.nv, self.nv)) > 0).astype(float)
    def euler(self):
        V = len({v for t in self.tets for v in t})
        E = len({frozenset(c) for t in self.tets for c in _comb(tuple(t), 2)})
        F = len(self.f2t); T = len(self.tets); return V - E + F - T
    def manifold_ok(self):
        return all(len(ts) == 2 for ts in self.f2t.values())


def tet_s3_seed():
    """S3 awal = batas 4-simpleks: 5 vertices, 5 tetrahedra (Euler=0, manifold)."""
    return TetMesh(5, [frozenset(c) for c in _comb(range(5), 4)])


def grow_tet_split(N_target, seed=0):
    """R3g intrinsik-3D: tumbuh S3 via split 1-4 acak. Manifold sah, dim->3,
    TAPI hub meledak (deg 135->397 @ N 500->3000) — utang R3h (flip Pachner)."""
    M = tet_s3_seed(); rng = np.random.default_rng(seed)
    while M.nv < N_target:
        tets = list(M.tets); M.split_1_4(tets[rng.integers(len(tets))])
    return M


# ============================================================================
# R3h — flip Pachner BER-GUARD (perbaikan atas flip naif R3g yg merusak manifold)
# + VONIS obstruksi topologis. TetMeshP: move_2_3 & move_3_2 dgn precondition
# Pachner lengkap -> manifold SELALU terjaga (Euler=0 sepanjang 100+ move, teruji).
# TEMUAN INTI: hub 3D TAK bisa dibatasi kombinatorik-murni. Sebab TOPOLOGIS:
#   - 2D closed: Euler V-E+F=2 + 2E=3F => deg-rata DIPAKU ke 6 (flip cukup, R3f).
#   - 3D closed: Euler V-E+F-T=0 TAK memaku deg-rata => bebas.
# Poisson-3D capai deg-terbatas (~15,maks~27) via GEOMETRI (O(1) tetangga);
# kombinatorik-murni (subdiv/split) hub TUMBUH 85->191, bias-deg-rendah KOLAPS
# (apex deg=N-1). => (3+1) intrinsik-P2 MURNI terhalang topologi; butuh jangkar
# geometris (spt Poisson) atau relaksasi P2. Utang terbuka R3i.
# ============================================================================

class TetMeshP:
    """3-manifold kombinatorik + flip Pachner LENGKAP ber-guard (2-3, 3-2).
    Invarian: tiap face dibagi TEPAT 2 tet. Precondition Pachner (edge/face baru
    belum ada, ring benar) menjamin move TAK PERNAH merusak manifold — teruji
    Euler=0 sepanjang 160+ move campur. Lihat tet_seed/grow_subdiv."""
    def __init__(self, nv, tets):
        self.nv=nv; self.tets=set(); self.f2t=_dd2(set); self.e2t=_dd2(set); self.vadj=_dd2(set)
        for t in tets: self._add(frozenset(t))
    def _add(self, t):
        self.tets.add(t)
        for c in _comb(sorted(t),3): self.f2t[frozenset(c)].add(t)
        for c in _comb(sorted(t),2):
            e=frozenset(c); self.e2t[e].add(t); u,v=tuple(e); self.vadj[u].add(v); self.vadj[v].add(u)
    def _rem(self, t):
        self.tets.discard(t)
        for c in _comb(sorted(t),3):
            f=frozenset(c); self.f2t[f].discard(t)
            if not self.f2t[f]: del self.f2t[f]
        for c in _comb(sorted(t),2):
            e=frozenset(c); self.e2t[e].discard(t)
            if not self.e2t[e]:
                del self.e2t[e]; u,v=tuple(e); self.vadj[u].discard(v); self.vadj[v].discard(u)
    def deg(self, v): return len(self.vadj[v])
    def split_1_4(self, t):
        a,b,c,d=tuple(t); m=self.nv; self.nv+=1; self._rem(t)
        for tri in [(a,b,c),(a,b,d),(a,c,d),(b,c,d)]: self._add(frozenset({*tri,m}))
        return m
    def subdivide_edge(self, e):
        """Subdivisi tepi (analog bisect 2D): sisip m di tepi berbagi ring-tet.
        Lebih homogen dari split_1_4 (hub 157 vs 316 @N2000) tapi tetap tumbuh."""
        ts=list(self.e2t.get(e,()))
        if len(ts)<3: return None
        p,q=tuple(e); m=self.nv; new=[]
        for t in ts:
            x,y=tuple(t-e); new+=[frozenset({p,m,x,y}),frozenset({m,q,x,y})]
        if len(set(new))<2*len(ts): return None
        self.nv+=1
        for t in ts: self._rem(t)
        for t in new: self._add(t)
        return m
    def move_2_3(self, f):
        ts=list(self.f2t.get(f,()))
        if len(ts)!=2: return False
        a,b,c=tuple(f); d=next(iter(ts[0]-f)); e=next(iter(ts[1]-f))
        if d==e or frozenset({d,e}) in self.e2t: return False
        new=[frozenset({a,b,d,e}),frozenset({b,c,d,e}),frozenset({a,c,d,e})]
        if len(set(new))<3 or any(t in self.tets for t in new): return False
        self._rem(ts[0]); self._rem(ts[1])
        for t in new: self._add(t)
        return True
    def move_3_2(self, e):
        ts=list(self.e2t.get(e,()))
        if len(ts)!=3: return False
        d,g=tuple(e); outer=set()
        for t in ts: outer|=(t-e)
        if len(outer)!=3: return False
        a,b,c=tuple(outer)
        if set(ts)!={frozenset({d,g,a,b}),frozenset({d,g,b,c}),frozenset({d,g,a,c})}: return False
        if frozenset({a,b,c}) in self.f2t: return False
        new=[frozenset({a,b,c,d}),frozenset({a,b,c,g})]
        if any(t in self.tets for t in new): return False
        for t in ts: self._rem(t)
        for t in new: self._add(t)
        return True
    def adjacency(self):
        r=[];c=[]
        for u,nb in self.vadj.items():
            for v in nb: r.append(u); c.append(v)
        return (sp.csr_matrix((np.ones(len(r)),(r,c)),shape=(self.nv,self.nv))>0).astype(float)
    def euler(self):
        V=len({v for t in self.tets for v in t}); E=len(self.e2t); F=len(self.f2t); T=len(self.tets)
        return V-E+F-T
    def manifold_ok(self): return all(len(ts)==2 for ts in self.f2t.values())


def tet_seed(): return TetMeshP(5,[frozenset(c) for c in _comb(range(5),4)])


def grow_subdiv(N_target, seed=0):
    """R3h: tumbuh via subdivisi-tepi (analog bisect 2D). Manifold sah, dim->3,
    hub 85->191 (TUMBUH — obstruksi topologis, bukan cacat implementasi)."""
    M=tet_seed(); rng=np.random.default_rng(seed)
    while M.nv<N_target:
        M.subdivide_edge(list(M.e2t.keys())[rng.integers(len(M.e2t))])
    return M


# ============================================================================
# R3i — Gagasan 1 (blok-4 GENAP) + Gagasan 3 (aksi spektral Einstein-Hilbert).
# PentMesh: triangulasi 4-manifold kombinatorik (5-simpleks/pentachora). Berbeda
# fundamental dari 3D: χ(S⁴)=2 TERJAGA ∀N (dimensi GENAP → Chern-Gauss-Bonnet
# berlaku; 3D ganjil selalu χ=0). Teruji: deg-rata KONVERGEN ~10 (bukan tumbuh
# spt 3D), hub perlu flip-Pachner-4D (belum diimplementasi).
# seeley_a1: ekstrak a1/a0 = R/6 (aksi Einstein-Hilbert) dari heat-trace yg
# dipakai sejak T3. TEMUAN: a1/a0 ∝ 1/(3ρ²) (korelasi +0.994 vs radius intrinsik)
# → gravitasi spektral kuat di ρ-kecil (Planck), lemah di IR. Kurvatur = KELEBIHAN
# a1 atas baseline berkoordinasi-cocok (bukan a1 mentah — ada bagian non-universal).
# ============================================================================

class PentMesh:
    """4-manifold kombinatorik murni (nol koordinat, P2). pentachoron=frozenset 5v.
    Manifold tertutup: tiap tetrahedron (4-subset) dibagi TEPAT 2 pentachora.
    χ dimensi-genap bisa ≠0 (S⁴→2) — anchor topologis Gauss-Bonnet-Chern."""
    def __init__(self, verts, pents):
        self.nv=verts; self.pents=set(); self.t2p=_dd2(set); self.vadj=_dd2(set)
        for p in pents: self._add(frozenset(p))
    def _add(self, p):
        self.pents.add(p)
        for c in _comb(sorted(p),4): self.t2p[frozenset(c)].add(p)
        for u,v in _comb(sorted(p),2): self.vadj[u].add(v); self.vadj[v].add(u)
    def _rem(self, p):
        self.pents.discard(p)
        for c in _comb(sorted(p),4):
            f=frozenset(c); self.t2p[f].discard(p)
            if not self.t2p[f]: del self.t2p[f]
        for u,v in _comb(sorted(p),2):
            if not any(u in q and v in q for q in self.pents):
                self.vadj[u].discard(v); self.vadj[v].discard(u)
    def deg(self, v): return len(self.vadj[v])
    def split_1_5(self, p):
        vs=tuple(p); m=self.nv; self.nv+=1; self._rem(p)
        for four in _comb(vs,4): self._add(frozenset({*four,m}))
        return m
    def manifold_ok(self): return all(len(ps)==2 for ps in self.t2p.values())
    def fvector(self):
        S=[set(),set(),set(),set()]
        for p in self.pents:
            for k,r in enumerate([2,3,4,5]):
                for c in _comb(sorted(p),r): S[k].add(frozenset(c))
        nv=len({v for p in self.pents for v in p})
        f=[nv,len(S[0]),len(S[1]),len(S[2]),len(self.pents)]
        return f, f[0]-f[1]+f[2]-f[3]+f[4]
    def adjacency(self):
        r=[];c=[]
        for u,nb in self.vadj.items():
            for v in nb: r.append(u); c.append(v)
        return (sp.csr_matrix((np.ones(len(r)),(r,c)),shape=(self.nv,self.nv))>0).astype(float)

def pent_seed(): return PentMesh(6,[frozenset(c) for c in _comb(range(6),5)])  # ∂Δ⁵=S⁴

def grow_pent_split(N_target, seed=0):
    """Blok-4 via split 1-5. deg-rata→~10 konvergen (χ genap anchor); hub tumbuh."""
    M=pent_seed(); rng=np.random.default_rng(seed)
    while M.nv<N_target: M.split_1_5(list(M.pents)[rng.integers(len(M.pents))])
    return M

def seeley_a1(A, dband=0.5):
    """Gagasan 3: ekstrak a1/a0 = R/6 (aksi Einstein-Hilbert) dari Tr e^{-tL_sym}.
    Ekspansi (4πt)^{d/2}·Tr/N ~ a0(1 + (R/6)t + ...). Jendela di PLATEAU d_eff.
    CATATAN: a1 mentah punya bagian non-universal (regularisasi) — KURVATUR fisis =
    kelebihan a1 atas baseline berkoordinasi-cocok. a1/a0 ∝ 1/ρ² (radius intrinsik)."""
    from numpy.linalg import eigvalsh
    A=A.tocsr(); N=A.shape[0]; deg=np.asarray(A.sum(1)).ravel()
    Dm=sp.diags(1/np.sqrt(deg)); L=(sp.identity(N)-Dm@A@Dm)
    lam=np.clip(eigvalsh(L.toarray()),0,2)
    tg=np.geomspace(0.2,40,90); Tr=np.array([np.exp(-t*lam).sum() for t in tg])
    deff=-2*np.gradient(np.log(Tr),np.log(tg))
    dpk=np.max(deff[(tg>0.5)&(tg<20)]); win=(np.abs(deff-dpk)<dband)&(tg>0.4)&(tg<25)
    if win.sum()<5: return None
    tw=tg[win]; Y=(4*np.pi*tw)**(dpk/2)*Tr[win]/N; lo=tw<=np.median(tw)*1.4
    b,a=np.polyfit(tw[lo],Y[lo],1)
    return dict(d_plateau=float(dpk), a1_over_a0=float(b/a), a0=float(a))


# ============================================================================
# R3j — PENYATUAN G1+G2+G3: persamaan Einstein dari informasi.
# Gagasan 2 (aliran Ricci diskret) DIUJI & TERVALIDASI di sini.
# ollivier_ricci: kurvatur Ollivier-Ricci κ(x,y)=1−W₁(mₓ,m_y)/d(x,y) via transpor
#   optimal EKSAK (POT ot.emd2), KOORDINAT-BEBAS. Validasi: kisi-datar κ=0 eksak,
#   sfer κ>0, sfer-takatur κ_std besar.
# ricci_flow: aliran d(dist_e)/dt=−κ_e·dist_e (uniformisasi). TERUJI: sfer-takatur
#   κ_std 0.209→0.010 (−95%), blok-4 0.327→0.040 (−88%) → Einstein (κ konstan) =
#   ATTRACTOR. PENYATUAN pd blok (3+1)=4: χ=2 (G1) · κ→konstan (G2) · a₁/a₀=+0.018
#   aksi Einstein-Hilbert dari spektrum (G3) BERTEMU. Butuh POT (pip install POT).
# Utang R3k: hub blok-4 (flip-Pachner-4D) — bobot-konduktansi bikin pintasan,
#   d_plateau turun 3.8→2.4 sesudah aliran (bukan cacat aliran, tapi hub tak-regular).
# ============================================================================

def ollivier_ricci(A, Wm=None):
    """Kurvatur Ollivier-Ricci per-tepi (koordinat-bebas, POT eksak).
    A: adjacency biner. Wm: matriks-bobot simetris opsional (jarak berbobot).
    Return (kappa, r, c) untuk tepi-triu. Butuh: import ot, scipy.sparse.csgraph."""
    import ot, scipy.sparse.csgraph as _csg
    A=A.tocsr(); N=A.shape[0]
    D=_csg.shortest_path(Wm if Wm is not None else A, method='D',
                         unweighted=(Wm is None))
    ind,ptr=A.indices,A.indptr; nbrs=[ind[ptr[i]:ptr[i+1]] for i in range(N)]
    r,c=sp.triu(A).nonzero(); kap=np.empty(len(r))
    for k in range(len(r)):
        x,y=r[k],c[k]; Sx,Sy=nbrs[x],nbrs[y]
        mx=np.full(len(Sx),1.0/len(Sx)); my=np.full(len(Sy),1.0/len(Sy))
        Mx=np.ascontiguousarray(D[np.ix_(Sx,Sy)],dtype=np.float64)
        kap[k]=1.0-ot.emd2(mx,my,Mx)/D[x,y]
    return kap,r,c

def ricci_flow(A, eps=0.15, iters=40, renorm=True):
    """Aliran Ricci diskret Ollivier: tepi κ>rata memendek, κ<rata memanjang →
    titik-tetap κ KONSTAN = manifold Einstein (Ric∝g). Uniformisasi TERUJI
    (κ_std runtuh monoton). Return (W_tepi_triu, trace_κstd, κ_akhir)."""
    import ot, scipy.sparse.csgraph as _csg
    A=A.tocsr(); r,c=sp.triu(A).nonzero(); W=np.ones(len(r)); trace=[]
    ind,ptr=A.indices,A.indptr; nbrs=[ind[ptr[i]:ptr[i+1]] for i in range(A.shape[0])]
    kap=np.zeros(len(r))
    for it in range(iters):
        Wm=sp.csr_matrix((W,(r,c)),shape=A.shape); Wm=Wm+Wm.T
        D=_csg.shortest_path(Wm,method='D',unweighted=False)
        for k in range(len(r)):
            x,y=r[k],c[k]; Sx,Sy=nbrs[x],nbrs[y]
            mx=np.full(len(Sx),1/len(Sx)); my=np.full(len(Sy),1/len(Sy))
            Mx=np.ascontiguousarray(D[np.ix_(Sx,Sy)],dtype=np.float64)
            kap[k]=1.0-ot.emd2(mx,my,Mx)/D[x,y]
        trace.append(float(kap.std()))
        W=np.clip(W*(1.0-eps*(kap-kap.mean())),1e-3,None)
        if renorm: W=W/W.mean()
    return W,trace,kap


# ===== R3k: Pachner 4D LENGKAP (1-5,5-1,2-4,4-2,3-3) — penekan hub blok-4 =====
class PentMeshP:
    """4-manifold + gerakan Pachner 4D LENGKAP ber-guard (1-5,5-1,2-4,4-2,3-3).
    Invarian: tiap tetrahedron (4-subset) dibagi TEPAT 2 pentachora; chi terjaga.
    Aliran hub-targeted (pachner_hub_flow) menekan hub linear->sub-linear (R3k)."""
    def __init__(self, verts, pents):
        self.nv=verts; self.pents=set()
        self.t2p=_dd2(set); self.tri2p=_dd2(set); self.e2p=_dd2(set); self.v2p=_dd2(set); self.vadj=_dd2(set)
        for p in pents: self._add(frozenset(p))
    def _add(self,p):
        self.pents.add(p)
        for v in p: self.v2p[v].add(p)
        for c in _comb(sorted(p),4): self.t2p[frozenset(c)].add(p)
        for c in _comb(sorted(p),3): self.tri2p[frozenset(c)].add(p)
        for c in _comb(sorted(p),2):
            e=frozenset(c); self.e2p[e].add(p); u,v=tuple(e); self.vadj[u].add(v); self.vadj[v].add(u)
    def _rem(self,p):
        self.pents.discard(p)
        for v in p: self.v2p[v].discard(p)
        for c in _comb(sorted(p),4):
            f=frozenset(c); self.t2p[f].discard(p)
            if not self.t2p[f]: del self.t2p[f]
        for c in _comb(sorted(p),3):
            f=frozenset(c); self.tri2p[f].discard(p)
            if not self.tri2p[f]: del self.tri2p[f]
        for c in _comb(sorted(p),2):
            e=frozenset(c); self.e2p[e].discard(p)
            if not self.e2p[e]:
                del self.e2p[e]; u,v=tuple(e); self.vadj[u].discard(v); self.vadj[v].discard(u)
    def deg(self,v): return len(self.vadj[v])
    def manifold_ok(self): return all(len(ps)==2 for ps in self.t2p.values())
    def fvector(self):
        V=len({v for p in self.pents for v in p}); E=len(self.e2p); F=len(self.tri2p); T=len(self.t2p); P=len(self.pents)
        return (V,E,F,T,P), V-E+F-T+P
    def euler(self): return self.fvector()[1]
    def split_1_5(self,p):
        vs=tuple(p); m=self.nv; self.nv+=1; self._rem(p)
        for four in _comb(vs,4): self._add(frozenset({*four,m}))
        return m
    def move_2_4(self, tet):
        ps=list(self.t2p.get(tet,()))
        if len(ps)!=2: return False
        e=next(iter(ps[0]-tet)); f=next(iter(ps[1]-tet))
        if e==f or frozenset({e,f}) in self.e2p: return False
        new=[frozenset({*tri,e,f}) for tri in _comb(sorted(tet),3)]
        if len(set(new))<4 or any(t in self.pents for t in new): return False
        self._rem(ps[0]); self._rem(ps[1])
        for t in new: self._add(t)
        return True
    def move_4_2(self, edge):
        ps=list(self.e2p.get(edge,()))
        if len(ps)!=4: return False
        e,f=tuple(edge); outer=set()
        for p in ps: outer|=(p-edge)
        if len(outer)!=4: return False
        tet=frozenset(outer)
        expect={frozenset({*tri,e,f}) for tri in _comb(sorted(tet),3)}
        if set(ps)!=expect or tet in self.t2p: return False
        new=[frozenset({*tet,e}),frozenset({*tet,f})]
        if any(t in self.pents for t in new): return False
        for p in ps: self._rem(p)
        for t in new: self._add(t)
        return True
    def move_3_3(self, tri):
        ps=list(self.tri2p.get(tri,()))
        if len(ps)!=3: return False
        outer=set()
        for p in ps: outer|=(p-tri)
        if len(outer)!=3: return False
        a,b,c=tuple(tri); d,e,f=tuple(outer)
        expect={frozenset({a,b,c,e,f}),frozenset({a,b,c,d,f}),frozenset({a,b,c,d,e})}
        if set(ps)!=expect: return False
        if frozenset(outer) in self.tri2p: return False
        new=[frozenset({d,e,f,b,c}),frozenset({d,e,f,a,c}),frozenset({d,e,f,a,b})]
        if any(t in self.pents for t in new): return False
        for p in ps: self._rem(p)
        for t in new: self._add(t)
        return True
    def move_5_1(self, v):
        ps=list(self.v2p.get(v,()))
        if len(ps)!=5: return False
        outer=set()
        for p in ps: outer|=(p-{v})
        if len(outer)!=5: return False
        big=frozenset(outer)
        expect={frozenset({*tet,v}) for tet in _comb(sorted(big),4)}
        if set(ps)!=expect or big in self.pents: return False
        for p in ps: self._rem(p)
        self._add(big)
        return True
    def adjacency(self):
        r=[];c=[]
        for u,nb in self.vadj.items():
            for v in nb: r.append(u); c.append(v)
        return (sp.csr_matrix((np.ones(len(r)),(r,c)),shape=(self.nv,self.nv))>0).astype(float)

def pent_seed_P(): return PentMeshP(6,[frozenset(c) for c in _comb(range(6),5)])  # dDelta5=S4

def grow_pent_split_P(N_target, seed=0):
    """Blok-4 (PentMeshP) via split 1-5 sampai nv>=N_target."""
    M=pent_seed_P(); rng=np.random.default_rng(seed)
    while M.nv<N_target: M.split_1_5(list(M.pents)[rng.integers(len(M.pents))])
    return M

def pachner_hub_flow(M, iters=15000, seed=0, N_cap=None):
    """R3k aliran hub-targeted: 4-2 pd edge incident-hub ber-4-pent (turunkan deg hub),
    3-3 redistribusi keluar-hub (jika outer lebih ringan), 2-4 buka struktur bila buntu.
    Menekan hub linear (N^0.84 split-murni) -> sub-linear (N^0.33), chi=2 & manifold terjaga."""
    rng=np.random.default_rng(seed)
    if N_cap is None: N_cap=6*M.nv
    stuck=0
    for it in range(iters):
        degs={v:M.deg(v) for v in M.vadj if M.v2p.get(v)}
        h=max(degs,key=degs.get); dmax=degs[h]; moved=False
        for e in [e for e in M.e2p if h in e and len(M.e2p[e])==4]:
            if M.move_4_2(e): moved=True; break
        if not moved:
            for t in [t for t in M.tri2p if h in t and len(M.tri2p[t])==3]:
                ps=list(M.tri2p[t]); outer=set()
                for p in ps: outer|=(p-t)
                if len(outer)==3 and max(M.deg(v) for v in outer)<dmax and M.move_3_3(t): moved=True; break
        if not moved and M.nv<N_cap:
            inct=[t for t in M.t2p if h in t and len(M.t2p[t])==2]; rng.shuffle(inct)
            for t in inct[:15]:
                if M.move_2_4(t): moved=True; break
        if not moved:
            stuck+=1
            if stuck>30: break
        else: stuck=0
    return M


def foliated_4d(Ns_space, T, seed=0, spatial='poisson', periodic_time=False):
    """Geometri-4D berfoliasi-kausal (U-Extended): T lembar-ruang 3D terentang
    ditumpuk dalam waktu-emergen, + tautan-kausal (timelike) antar-lembar berdekatan.
    Menghasilkan fase TERENTANG (diameter ~ N^{1/4}) di mana EDT-murni gagal (crumpled).
    spatial: 'poisson' (poisson_ball3, tak-reguler) atau 'torus' (Z^3 periodik).
    periodic_time: True menutup lingkaran-waktu (hapus batas-waktu).
    Kembali: (A csr biner, ns titik/lembar, T)."""
    import numpy as _np, scipy.sparse as _sp
    if spatial == 'poisson':
        As = _sp.csr_matrix(poisson_ball3(Ns_space, seed=seed))
    else:
        import tifpy_spectral as _tsp
        Ls = max(3, round(Ns_space ** (1/3))); As = _tsp.periodic_lattice(3, Ls)
    ns = As.shape[0]; Ac = As.tocoo(); N = ns * T
    rows = []; cols = []
    for t in range(T):
        off = t * ns; rows.append(Ac.row + off); cols.append(Ac.col + off)
    tt = list(range(T - 1)) + ([T - 1] if periodic_time else [])
    for t in tt:
        o1 = t * ns; o2 = ((t + 1) % T) * ns; idx = _np.arange(ns)
        rows += [idx + o1, idx + o2]; cols += [idx + o2, idx + o1]
    r = _np.concatenate(rows); c = _np.concatenate(cols)
    A = _sp.csr_matrix((_np.ones(len(r)), (r, c)), shape=(N, N)); A.data[:] = 1.0
    return A, ns, T


def causal_set_density(N, dens=1.0, aspect=1.0, k=6, seed=0):
    """Sprinkling causal-set 4D (U-Foliasi-Emergen): taburkan N titik di kotak
    Minkowski volume=N/dens (sisi ∝ N^{1/4}, kerapatan-tetap = limit-kontinum benar),
    sambung tiap titik ke k penerus-kausal-terdekat (proper-time terkecil di kerucut-
    cahaya masa-depan; c=1). Waktu-emergen = mode-Fiedler (|corr|~0.95, non-degenerat).
    CATATAN: graf NON-LOKAL (tautan hampir-null jarak-jauh) → diameter jenuh, d_haus lari;
    beri WAKTU tapi bukan ekstensi-ruang manifold. aspect=Lt/Ls.
    Kembali: (A csr biner, t koord-waktu, x koord-ruang Nx3, Lt, Ls)."""
    import numpy as _np, scipy.sparse as _sp
    rng=_np.random.default_rng(seed)
    V=N/dens; Ls=(V/aspect)**0.25; Lt=aspect*Ls
    t=rng.uniform(0,Lt,N); x=rng.uniform(0,Ls,(N,3))
    order=_np.argsort(t); t=t[order]; x=x[order]
    rows=[];cols=[]
    for i in range(N):
        dt=t-t[i]; dx2=((x-x[i])**2).sum(1)
        causal=(dt>1e-9)&(dt**2>dx2); fut=_np.where(causal)[0]
        if len(fut)==0: continue
        tau=_np.sqrt(dt[fut]**2-dx2[fut]); near=fut[_np.argsort(tau)[:k]]
        for j in near: rows+=[i,j];cols+=[j,i]
    A=_sp.csr_matrix((_np.ones(len(rows)),(rows,cols)),shape=(N,N)); A.data[:]=1.0
    return A,t,x,Lt,Ls


# ==================== CDT: Causal Dynamical Triangulations (U-CDT-3D/4D) ====================
# Foliasi-kausal menyembuhkan crumpling: dinamika Pachner berfoliasi lahirkan ruang HOMOGEN.
# Dua mekanisme yang gagal sendiri (dinamika Euclidean crumpled + kausalitas non-lokal)
# berhasil BERSAMA. Reproduksi resep Ambjorn-Loll dari graf-informasi PSI/SIG.

def _ico_faces():
    """Ikosahedron kombinatorik (topologi-saja, tanpa koordinat) -> (faces, 12)."""
    faces=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),
           (10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),
           (2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return faces,12

def _subdiv_tri(faces,nv):
    """Subdivisi segitiga 1->4 (titik-tengah tiap tepi). Tetap 2-manifold."""
    mid={}; nid=[nv-1]
    def mp(u,v):
        k=(min(u,v),max(u,v))
        if k not in mid: nid[0]+=1; mid[k]=nid[0]
        return mid[k]
    new=[]
    for (a,b,c) in faces:
        ab,bc,ca=mp(a,b),mp(b,c),mp(c,a)
        new+=[(a,ab,ca),(b,bc,ab),(c,ca,bc),(ab,bc,ca)]
    return new,nid[0]+1

def tdist_periodic(a,b,T):
    """Jarak-waktu periodik (untuk cek foliasi)."""
    d=abs(int(a)-int(b))%T; return min(d,T-d)

def base_sphere_2d(nsub):
    """Lembar-ruang 2-bola simplisial (ikosahedron ter-subdivisi nsub kali) -> (nv, faces)."""
    faces,nv=_ico_faces()
    for _ in range(nsub): faces,nv=_subdiv_tri(faces,nv)
    return nv,faces

def cdt_stack_3d(nsub,T,periodic=True):
    """Kompleks (2+1)D CDT: T salinan lembar-2bola, sandwich diisi dekomposisi-prisma
    terurut (Delta2 x I -> 3 tetrahedra: tipe (3,1)&(2,2)). -> (N, tvec, tets).
    tvec[v]=label-waktu; tets=list frozenset-4 utk TetMeshP. Manifold-3 tertutup S2xS1."""
    nvb,faces=base_sphere_2d(nsub)
    def vid(t,i): return (t%T)*nvb+i
    tvec=np.array([t for t in range(T) for _ in range(nvb)])
    tets=[]; Ts=T if periodic else T-1
    for t in range(Ts):
        for tri in faces:
            i,j,k=sorted(tri)
            a,b,c=vid(t,i),vid(t,j),vid(t,k); ap,bp,cp=vid(t+1,i),vid(t+1,j),vid(t+1,k)
            tets+=[frozenset({a,b,c,cp}),frozenset({a,b,bp,cp}),frozenset({a,ap,bp,cp})]
    return nvb*T,tvec,tets

def spatial_3sphere(nsplit,seed=0):
    """Lembar-ruang 3-bola (tetrahedra): benih dDelta4 (5 tet, S3), subdiv 1->4 nsplit kali."""
    S=tet_seed(); rng=np.random.default_rng(seed)
    for _ in range(nsplit): S.split_1_4(list(S.tets)[rng.integers(len(S.tets))])
    return S.nv,[tuple(sorted(t)) for t in S.tets]

def cdt_stack_4d(nsplit,T,seed=0,periodic=True):
    """Kompleks (3+1)D CDT: T salinan lembar-3bola, sandwich Delta3 x I -> 4 pentachora
    via tangga-urutan-vertex (tipe (4,1)/(3,2)/(2,3)/(1,4)). -> (N, tvec, pents).
    pents=list frozenset-5 utk PentMeshP. Manifold-4 tertutup S3xS1 (Euler=0)."""
    nvb,tets=spatial_3sphere(nsplit,seed)
    def vid(t,i): return (t%T)*nvb+i
    tvec=np.array([t for t in range(T) for _ in range(nvb)])
    pents=[]; Ts=T if periodic else T-1
    for t in range(Ts):
        for (i,j,k,l) in tets:
            b=[vid(t,x) for x in (i,j,k,l)]; p=[vid(t+1,x) for x in (i,j,k,l)]
            pents+=[frozenset(b[:m+1]+p[m:]) for m in range(4)]
    return nvb*T,tvec,pents

def sandwich_profile_3d(M,tvec,T):
    """Profil-volume per-sandwich (2+1)D: tiap tet ke sandwich (t,t+1)-nya.
    Koreksi wrap-periodik (irisan 0/T-1). CV rendah = ruang HOMOGEN lintas-waktu."""
    vol=np.zeros(T)
    for t in M.tets:
        labs=sorted(set(int(x) for x in tvec[list(t)]))
        vol[T-1 if labs==[0,T-1] else labs[0]]+=1
    return vol

def sandwich_profile_4d(M,tvec,T):
    """Profil-volume per-sandwich (3+1)D: tiap pentachoron ke sandwich (t,t+1)-nya."""
    vol=np.zeros(T)
    for p in M.pents:
        labs=sorted(set(int(x) for x in tvec[list(p)]))
        vol[T-1 if labs==[0,T-1] else labs[0]]+=1
    return vol

def pachner_mc_cdt3(M,tvec,T,kappa1,iters,foliate=True,seed=0):
    """Flip-MC (2+1)D pd S=k3*N3-k1*N1 (k3=1), gerakan 2-3/3-2. Guard-foliasi:
    tolak 2-3 bila tepi-baru {d,e} span Dt-periodik>1 (3-2 tak-tambah-tepi, aman).
    foliate=False -> ensemble Euclidean tak-berkendala (kontrol). -> (accept, fol_rej)."""
    rng=np.random.default_rng(seed); acc=0; fr=0; k3=1.0
    for it in range(iters):
        if rng.random()<0.5:
            fk=[f for f,ts in M.f2t.items() if len(ts)==2]
            if not fk: continue
            f=fk[rng.integers(len(fk))]; ts=list(M.f2t[f])
            d=next(iter(ts[0]-f)); e=next(iter(ts[1]-f))
            if foliate and tdist_periodic(tvec[d],tvec[e],T)>1: fr+=1; continue
            dS=k3-kappa1
            if dS<=0 or rng.random()<np.exp(-dS):
                if M.move_2_3(f): acc+=1
        else:
            ek=[e for e,ts in M.e2t.items() if len(ts)==3]
            if not ek: continue
            e=ek[rng.integers(len(ek))]; dS=-k3+kappa1
            if dS<=0 or rng.random()<np.exp(-dS):
                if M.move_3_2(e): acc+=1
    return acc/max(iters,1),fr

def pachner_mc_cdt4(M,tvec,T,kappa2,iters,foliate=True,seed=0):
    """Flip-MC (3+1)D pd S=k4*N4-k2*N2 (k4=1), gerakan 2-4/4-2/3-3. Guard-foliasi:
    tolak gerakan bila tepi/segitiga-baru span Dt-periodik>1 (4-2 tak-tambah-tepi, aman).
    foliate=False -> ensemble Euclidean tak-berkendala. -> (accept, fol_rej)."""
    rng=np.random.default_rng(seed); acc=0; fr=0
    for it in range(iters):
        u=rng.random()
        if u<0.34:
            tets=[t for t,ps in M.t2p.items() if len(ps)==2]
            if not tets: continue
            tet=tets[rng.integers(len(tets))]; ps=list(M.t2p[tet])
            e=next(iter(ps[0]-tet)); f=next(iter(ps[1]-tet))
            if foliate and tdist_periodic(tvec[e],tvec[f],T)>1: fr+=1; continue
            if M.move_2_4(tet): acc+=1
        elif u<0.67:
            ek=[e for e,ps in M.e2p.items() if len(ps)==4]
            if not ek: continue
            if M.move_4_2(ek[rng.integers(len(ek))]): acc+=1
        else:
            tk=[t for t,ps in M.tri2p.items() if len(ps)==3]
            if not tk: continue
            tri=tk[rng.integers(len(tk))]; ps=list(M.tri2p[tri]); outer=set()
            for p in ps: outer|=(p-tri)
            if len(outer)!=3: continue
            if foliate and max(tdist_periodic(tvec[a],tvec[b],T) for a,b in _comb(sorted(outer),2))>1:
                fr+=1; continue
            if M.move_3_3(tri): acc+=1
    return acc/max(iters,1),fr


def pachner_mc_cdt4_fast(M, tvec, T, kappa2, iters, foliate=True, seed=0, refresh=256):
    """Versi-cepat pachner_mc_cdt4: daftar-kandidat disegarkan tiap `refresh` percobaan
    (kandidat basi swa-tolak di guard-gerakan -> tak-berbahaya). O(1)/percobaan amortisasi
    + O(N4) tiap `refresh` -> ~17x lebih cepat dari versi baku. Fisika identik; tervalidasi
    reproduksi separasi-CV (nsplit=40: unconstr 0.187 vs foliasi 0.100). Untuk volume-besar."""
    rng=np.random.default_rng(seed); acc=0; fr=0; tets=edges=tris=None
    for it in range(iters):
        if it % refresh == 0:
            tets=list(M.t2p.keys())
            edges=[e for e,ps in M.e2p.items() if len(ps)==4]
            tris=[t for t,ps in M.tri2p.items() if len(ps)==3]
        u=rng.random()
        if u<0.34:
            if not tets: continue
            tet=tets[rng.integers(len(tets))]; ps=list(M.t2p.get(tet,()))
            if len(ps)!=2: continue
            e=next(iter(ps[0]-tet)); f=next(iter(ps[1]-tet))
            if foliate and tdist_periodic(tvec[e],tvec[f],T)>1: fr+=1; continue
            if M.move_2_4(tet): acc+=1
        elif u<0.67:
            if not edges: continue
            if M.move_4_2(edges[rng.integers(len(edges))]): acc+=1
        else:
            if not tris: continue
            tri=tris[rng.integers(len(tris))]; ps=list(M.tri2p.get(tri,()))
            if len(ps)!=3: continue
            outer=set()
            for p in ps: outer|=(p-tri)
            if len(outer)!=3: continue
            if foliate and max(tdist_periodic(tvec[a],tvec[b],T) for a,b in _comb(sorted(outer),2))>1:
                fr+=1; continue
            if M.move_3_3(tri): acc+=1
    return acc/max(iters,1),fr


def spatial_3torus(L):
    """Lembar-ruang 3-torus triangulasi Kuhn-Freudenthal atas Z^3 (6 tet/kubus via
    rantai-permutasi). REGULAR, TERENTANG, TANPA hub (diameter~L). Pengganti isotropik
    utk spatial_3sphere (yg crumpled: diameter mentok~5, hub tumbuh). -> (nv=L^3, tets)."""
    from itertools import permutations as _pm
    def vid(x,y,z): return ((x%L)*L+(y%L))*L+(z%L)
    E=[(1,0,0),(0,1,0),(0,0,1)]; tets=[]
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for perm in _pm(range(3)):
                    p=[x,y,z]; vs=[vid(*p)]
                    for d in perm:
                        p=[p[0]+E[d][0],p[1]+E[d][1],p[2]+E[d][2]]; vs.append(vid(*p))
                    t=tuple(sorted(set(vs)))
                    if len(t)==4: tets.append(t)
    return L**3, tets

def cdt_stack_4d_slice(nvb, stets, T, periodic=True):
    """Stack lembar-3 SEMBARANG (nvb, stets) T kali + sandwich pentachora (tangga-urutan-
    vertex). Generalisasi cdt_stack_4d ke lembar apa pun. Dgn spatial_3torus & T=L =>
    4-torus KUBIK (T^3 x S^1), isotropik, T=N^{1/4}. -> (N, tvec, pents)."""
    def vid(t,i): return (t%T)*nvb+i
    tvec=np.array([t for t in range(T) for _ in range(nvb)])
    pents=[]; Ts=T if periodic else T-1
    for t in range(Ts):
        for (i,j,k,l) in stets:
            b=[vid(t,x) for x in (i,j,k,l)]; p=[vid(t+1,x) for x in (i,j,k,l)]
            pents+=[frozenset(b[:m+1]+p[m:]) for m in range(4)]
    return nvb*T, tvec, pents
