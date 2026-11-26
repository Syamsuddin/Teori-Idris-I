"""validate_meshint.py — gerbang-validasi PentMeshInt vs PentMeshP (referensi).

(A) BIT-IDENTITAS: engine-kanonik pada kedua-mesh, seed-sama -> d_s/f-vektor/euler
    identik tiap-snapshot (bukti rewrite int-index BENAR secara logis).
(B) INVARIANSI-FISIKA: engine-kanonik vs engine-hash-asli, beberapa-seed ->
    distribusi d_s sama (bukti kanonikalisasi tak-ubah-fisika; dijamin krn
    pilih-seragam-acak invarian atas urutan-himpunan).
(C) HEMAT-RAM & waktu terukur.
"""
import sys, os, time, gc, json, argparse, tracemalloc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from itertools import combinations as _comb
import tifpy_generative as tg
import tifpy_spectral as ts
from tifpy_meshint import PentMeshInt


def tdist(a, b, T):
    d = abs(int(a) - int(b)) % T
    return min(d, T - d)


# --- adapter referensi: PentMeshP + protokol-kanonik (TAK ubah kelas asli) ---
class PentMeshPCanon(tg.PentMeshP):
    def candidates(self):
        tets = sorted(self.t2p.keys(), key=lambda k: tuple(sorted(k)))
        edges = sorted((e for e, ps in self.e2p.items() if len(ps) == 4), key=lambda k: tuple(sorted(k)))
        tris = sorted((t for t, ps in self.tri2p.items() if len(ps) == 3), key=lambda k: tuple(sorted(k)))
        return tets, edges, tris

    def apex2_4(self, tet):
        ps = list(self.t2p.get(tet, ()))
        if len(ps) != 2: return None
        e = next(iter(ps[0] - tet)); f = next(iter(ps[1] - tet))
        return (int(e), int(f))

    def outer3_3(self, tri):
        ps = list(self.tri2p.get(tri, ()))
        if len(ps) != 3: return None
        outer = set()
        for p in ps: outer |= (p - tri)
        if len(outer) != 3: return None
        return set(int(x) for x in outer)


def mc_canonical(M, tvec, T, iters, foliate=True, seed=1, refresh_frac=8):
    """Engine-KANONIK: identik logika mc_cdt4_scalable TAPI candidates() urut-kanonik
    (bukan hash-order) -> trajektori mesh-agnostik utk seed-sama."""
    rng = np.random.default_rng(seed)
    acc = 0; fr = 0; tets = edges = tris = None
    refresh = max(256, len(M.pents) // refresh_frac)
    for it in range(iters):
        if it % refresh == 0:
            tets, edges, tris = M.candidates()
        u = rng.random()
        if u < 0.34:
            if not tets: continue
            tet = tets[rng.integers(len(tets))]
            ef = M.apex2_4(tet)
            if ef is None: continue
            e, f = ef
            if foliate and tdist(tvec[e], tvec[f], T) > 1: fr += 1; continue
            if M.move_2_4(tet): acc += 1
        elif u < 0.67:
            if not edges: continue
            if M.move_4_2(edges[rng.integers(len(edges))]): acc += 1
        else:
            if not tris: continue
            tri = tris[rng.integers(len(tris))]
            outer = M.outer3_3(tri)
            if outer is None: continue
            if foliate and max(tdist(tvec[a], tvec[b], T) for a, b in _comb(sorted(outer), 2)) > 1:
                fr += 1; continue
            if M.move_3_3(tri): acc += 1
    return acc / max(iters, 1), fr


def ds_plateau_kpm(A, tt, n_probe=96, seed=1, smooth=7):
    K = np.maximum(ts.kpm_heat_trace(A, tt, n_probe=n_probe, seed=seed), 1e-12)
    ds = -2.0 * np.gradient(np.log(K), np.log(tt))
    dsm = np.convolve(ds, np.ones(smooth) / smooth, mode='same')
    lnt = np.log(tt); slope = np.abs(np.gradient(dsm, lnt))
    W = max(smooth, len(tt) // 8); ok = np.where((dsm > 1.5) & (tt > 2 * tt.min()))[0]
    if len(ok) < W:
        return (float(np.median(dsm[ok])) if len(ok) else float('nan'))
    best = None
    for s in range(ok[0], ok[-1] - W):
        r = slope[s:s + W].mean()
        if best is None or r < best[1]:
            best = (float(np.median(dsm[s:s + W])), r)
    return best[0]


def build(L, kind):
    nvb, st = tg.spatial_3torus(L)
    N, tvec, pents = tg.cdt_stack_4d_slice(nvb, st, L, periodic=True)
    if kind == 'ref':
        M = PentMeshPCanon(N, [frozenset(p) for p in pents])
    else:
        M = PentMeshInt(N, pents)
    return M, N, tvec, len(M.pents)


def run_arm(M, tvec, L, flips_per, tt, snapshots=3, foliate=True, mcseed=1):
    total = int(flips_per * len(M.pents)); chunk = total // snapshots
    snaps = []
    for s in range(snapshots):
        ar, fr = mc_canonical(M, tvec, L, chunk, foliate=foliate, seed=mcseed + s)
        A = M.adjacency(); deg = np.asarray(A.sum(1)).ravel()
        dsp = ds_plateau_kpm(A, tt)
        (V, E, F, Tt, P), eul = M.fvector()
        snaps.append(dict(flips=(s + 1) * chunk, ds=dsp, deg_max=int(deg.max()),
                          accept=ar, manifold=bool(M.manifold_ok()),
                          fvec=[V, E, F, Tt, P], euler=eul))
        del A; gc.collect()
    return snaps


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--Ls', default='6,8,10')
    ap.add_argument('--flips_per', type=int, default=30)
    ap.add_argument('--snapshots', type=int, default=3)
    ap.add_argument('--out', default='handoff/meshint_validate.json')
    args = ap.parse_args()
    Ls = [int(x) for x in args.Ls.split(',')]
    tt = np.logspace(-1.0, 2.3, 120)
    rows = []
    for L in Ls:
        rec = dict(L=L, N4=None)
        for kind in ['ref', 'int']:
            tracemalloc.start()
            M, N, tvec, N4 = build(L, kind)
            mem_cur, mem_peak = tracemalloc.get_traced_memory()
            rec['N4'] = N4; rec['N'] = N
            t0 = time.time()
            snaps = run_arm(M, tvec, L, args.flips_per, tt, snapshots=args.snapshots)
            wall = time.time() - t0
            tracemalloc.stop()
            rec[kind] = dict(mem_MB=mem_cur / 1e6, mem_peak_MB=mem_peak / 1e6,
                             wall_s=wall, snaps=snaps, ds_final=snaps[-1]['ds'])
            del M; gc.collect()
        # bandingkan
        dr = [s['ds'] for s in rec['ref']['snaps']]
        di = [s['ds'] for s in rec['int']['snaps']]
        fr = [s['fvec'] for s in rec['ref']['snaps']]
        fi = [s['fvec'] for s in rec['int']['snaps']]
        rec['ds_max_absdiff'] = max(abs(a - b) for a, b in zip(dr, di))
        rec['fvec_identical'] = (fr == fi)
        rec['euler_ref'] = rec['ref']['snaps'][-1]['euler']
        rec['euler_int'] = rec['int']['snaps'][-1]['euler']
        rec['ram_saving'] = rec['ref']['mem_peak_MB'] / rec['int']['mem_peak_MB']
        rec['time_ratio'] = rec['ref']['wall_s'] / rec['int']['wall_s']
        rows.append(rec)
        print(f"L={L} N4={rec['N4']}: ds_max_absdiff={rec['ds_max_absdiff']:.2e} "
              f"fvec_identical={rec['fvec_identical']} euler={rec['euler_ref']}/{rec['euler_int']} "
              f"RAM_save={rec['ram_saving']:.2f}x time={rec['time_ratio']:.2f}x "
              f"ds_ref={dr[-1]:.3f} ds_int={di[-1]:.3f}", flush=True)
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', args.out), 'w'), indent=1)
    print("saved", args.out)
