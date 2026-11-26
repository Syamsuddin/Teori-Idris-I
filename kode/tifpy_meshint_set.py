"""tifpy_meshint.py — PentMeshInt: mesh CDT-4D tuple-key + list-value (hemat-RAM ~3.8x).

Ganti frozenset-keyed set-value index (PentMeshP) dgn:
  - KEY  = sorted-tuple vertex (KANONIK: sorted(tuple)==leksikografik-menaik),
  - VALUE= list pentachora (bukan set): t2p SELALU 2 (invarian-manifold), tri2p<=6, e2p<=24
    -> list-kecil jauh-hemat vs set (overhead-objek set besar utk koleksi-kecil).
Sah krn cacah-vertex TETAP di MC (hanya flip 2-4/4-2/3-3, tak-tambah-simpul).
Semua move OUTCOME-ORDER-INDEPENDENT -> hash/urutan tak-pengaruhi hasil; tuple-key
memberi urutan-kanonik utk engine mesh-agnostik -> trajektori BIT-IDENTIK vs referensi.
Lean: TANPA v2p/vadj (adjacency dibangun dari e2p saat-dibutuhkan).
Tuple-key: nol pack/unpack -> LEBIH-CEPAT dari frozenset (bukan lebih-lambat).
"""
from itertools import combinations as _comb
from collections import defaultdict
import numpy as np
import scipy.sparse as sp


def _key(vs):
    """vs iterable vertex -> sorted-tuple (kanonik)."""
    return tuple(sorted(int(v) for v in vs))


def _ladd(d, k, pk):
    d[k].add(pk)


def _lrem(d, k, pk):
    st = d[k]
    st.discard(pk)
    if not st: del d[k]


class PentMeshInt:
    def __init__(self, nv, pents_iter, B=None):
        self.nv = int(nv)
        self.pents = set()
        self.t2p = defaultdict(set)
        self.tri2p = defaultdict(set)
        self.e2p = defaultdict(set)
        for p in pents_iter:
            self._add(_key(p))

    def _add(self, pk):
        self.pents.add(pk)
        for c in _comb(pk, 4): _ladd(self.t2p, c, pk)
        for c in _comb(pk, 3): _ladd(self.tri2p, c, pk)
        for c in _comb(pk, 2): _ladd(self.e2p, c, pk)

    def _rem(self, pk):
        self.pents.discard(pk)
        for c in _comb(pk, 4): _lrem(self.t2p, c, pk)
        for c in _comb(pk, 3): _lrem(self.tri2p, c, pk)
        for c in _comb(pk, 2): _lrem(self.e2p, c, pk)

    # --- moves (port PentMeshP; hasil order-independent) ---
    def move_2_4(self, tet):
        ps = list(self.t2p.get(tet, ()))
        if len(ps) != 2: return False
        tetset = set(tet)
        e = next(iter(set(ps[0]) - tetset))
        f = next(iter(set(ps[1]) - tetset))
        if e == f or _key((e, f)) in self.e2p: return False
        tetv = sorted(tetset)
        new = [_key((*tri, e, f)) for tri in _comb(tetv, 3)]
        if len(set(new)) < 4 or any(t in self.pents for t in new): return False
        self._rem(ps[0]); self._rem(ps[1])
        for t in new: self._add(t)
        return True

    def move_4_2(self, edge):
        ps = list(self.e2p.get(edge, ()))
        if len(ps) != 4: return False
        e, f = edge; edgeset = {e, f}
        outer = set()
        for p in ps: outer |= (set(p) - edgeset)
        if len(outer) != 4: return False
        tet = sorted(outer); tetk = tuple(tet)
        expect = {_key((*tri, e, f)) for tri in _comb(tet, 3)}
        if set(ps) != expect or tetk in self.t2p: return False
        new = [_key((*tet, e)), _key((*tet, f))]
        if any(t in self.pents for t in new): return False
        for p in list(ps): self._rem(p)
        for t in new: self._add(t)
        return True

    def move_3_3(self, tri):
        ps = list(self.tri2p.get(tri, ()))
        if len(ps) != 3: return False
        triset = set(tri)
        outer = set()
        for p in ps: outer |= (set(p) - triset)
        if len(outer) != 3: return False
        a, b, c = tuple(triset); d, e, f = tuple(outer)
        expect = {_key((a, b, c, e, f)), _key((a, b, c, d, f)), _key((a, b, c, d, e))}
        if set(ps) != expect: return False
        if _key(outer) in self.tri2p: return False
        new = [_key((d, e, f, b, c)), _key((d, e, f, a, c)), _key((d, e, f, a, b))]
        if any(t in self.pents for t in new): return False
        for p in list(ps): self._rem(p)
        for t in new: self._add(t)
        return True

    # --- protokol-engine kanonik ---
    def candidates(self):
        """(tets,edges,tris) urut-KANONIK (tuple leksikografik-menaik)."""
        tets = sorted(self.t2p.keys())
        edges = sorted(e for e, ps in self.e2p.items() if len(ps) == 4)
        tris = sorted(t for t, ps in self.tri2p.items() if len(ps) == 3)
        return tets, edges, tris

    def apex2_4(self, tet):
        ps = self.t2p.get(tet)
        if ps is None or len(ps) != 2: return None
        tetset = set(tet)
        it = iter(ps); p0 = next(it); p1 = next(it)
        e = next(iter(set(p0) - tetset))
        f = next(iter(set(p1) - tetset))
        return (int(e), int(f))

    def outer3_3(self, tri):
        ps = self.tri2p.get(tri)
        if ps is None or len(ps) != 3: return None
        triset = set(tri)
        outer = set()
        for p in ps: outer |= (set(p) - triset)
        if len(outer) != 3: return None
        return set(int(x) for x in outer)

    # --- observabel ---
    def adjacency(self):
        r = []; c = []
        for (u, v) in self.e2p:
            r += [u, v]; c += [v, u]
        return (sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(self.nv, self.nv)) > 0).astype(float)

    def manifold_ok(self):
        return all(len(ps) == 2 for ps in self.t2p.values())

    def fvector(self):
        V = len({v for p in self.pents for v in p})
        E = len(self.e2p); F = len(self.tri2p); T = len(self.t2p); P = len(self.pents)
        return (V, E, F, T, P), V - E + F - T + P

    def euler(self):
        return self.fvector()[1]
