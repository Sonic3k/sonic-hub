"""python3 holes.py <time> [every nth cell] [cells.json]: where one can look through a wall. The page draws a face from its front only; from every spot one can walk to (cells.json: [x, z, floor]), rays go out all round,
and wherever one first meets the back of a face, and behind that nothing for a hand's breadth, there is a hole in the shapes. Prints the holes by what they wear and where they are, the widest seen first."""
import sys, json, numpy as np; sys.path.insert(0, '/home/claude/sch/make')
import sets, smats; M = smats.M
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
def main(t, nth=16, cells=None, rays=360, gap=.12):
    P, T, mt, st = [], [], [], []; nv = 0
    for n in sets.TIMES[t]:
        m = sets.ALL[n]().done(); P.append(m['P']); T.append(m['T'] + nv); nv += len(m['P']); mt += [m['mats'][i] for i in m['M']]; st += [n] * len(m['T'])
    P, T = np.concatenate(P), np.concatenate(T); mt, st = np.array(mt), np.array(st)
    clear = np.array([bool(M[n].get('opacity') is not None or M[n].get('alpha') or M[n].get('hidden') or M[n].get('shade')) for n in mt]); both = np.array([bool(M[n].get('two')) for n in mt])
    q = np.round(P[T].mean(1) * 500).astype(np.int64); n_ = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); import collections as _c; at_ = _c.defaultdict(list)      # a sheet laid down with both its faces hides what is behind it from either side
    for i, k in enumerate(map(tuple, q)): at_[k].append(i)
    for l in at_.values():
        if len(l) > 1:
            m = n_[l]; r = (m @ m.T < 0).any(1); both[np.array(l)[r]] = True
    keep = ~clear; T, mt, st, both = T[keep], mt[keep], st[keep], both[keep]; a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; N = np.cross(b - a, c - a); N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]
    sc = rs.EmbreeScene(); TriangleMesh(sc, P.astype(np.float32), T.astype(np.int32))
    C = np.array(json.load(open(cells or f'/home/claude/sch/out/cells-{t}.json')))[::nth]; E = np.stack([C[:, 0], C[:, 2] + 1.52, C[:, 1]], 1)
    i = np.arange(rays) + .5; ph = np.arccos(1 - 2 * i / rays); th = np.pi * (1 + 5 ** .5) * i; D = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1); D = D[(D[:, 1] > -.8) & (D[:, 1] < .7)]
    O = np.repeat(E, len(D), 0).astype(np.float32); d = np.tile(D, (len(E), 1)).astype(np.float32); who = np.repeat(np.arange(len(E)), len(D)); first = np.full(len(O), -1); t0 = np.zeros(len(O)); at = np.zeros(len(O)); live = np.arange(len(O)); o = O.copy(); hole = []
    for step in range(8):
        h = sc.run(o[live], d[live], query='INTERSECT', output=1); f = h['primID'].astype(int); tf = h['tfar'].astype(float); hit = f >= 0; at[live] += np.where(hit, tf, 0); back = hit & ((N[np.maximum(f, 0)] * d[live]).sum(1) > 1e-4) & ~both[np.maximum(f, 0)]
        end = ~back; e = live[end]; g = (first[e] >= 0) & ((at[e] - t0[e] > gap) | ~hit[end]); hole.append(np.stack([e[g], first[e][g]], 1))
        k = live[back]; new = first[k] < 0; first[k[new]] = f[back][new]; t0[k[new]] = at[k[new]]; o[k] = O[k] + d[k] * (at[k] + 2e-3)[:, None]; at[k] += 2e-3; live = k
        if not len(live): break
    hole = np.concatenate(hole); print(t, len(E), 'spots', len(hole), 'rays through a back of', len(O))
    p = O[hole[:, 0]] + d[hole[:, 0]] * t0[hole[:, 0]][:, None]; key = [f'{st[f]} {mt[f]} ({round(q[0] / 4) * 4:.0f},{round(q[1] / 2) * 2:.0f},{round(q[2] / 4) * 4:.0f})' for f, q in zip(hole[:, 1], p)]
    import collections; n = collections.Counter(key); dist = collections.defaultdict(list); ex = {}
    for k, r in zip(key, hole[:, 0]): dist[k].append(t0[r]); ex.setdefault(k, []).append(r)
    for k, v in n.most_common(45): r = min(ex[k], key=lambda r: t0[r]); e = O[r]; print(f'{v:6d}  {k:60s} nearest {min(dist[k]):5.1f} m, from ({e[0]:.1f}, {e[1]:.1f}, {e[2]:.1f}) heading {np.degrees(np.arctan2(d[r][0], -d[r][2])) % 360:.0f} pitch {np.degrees(np.arcsin(d[r][1])):.0f}')
if __name__ == '__main__': main(sys.argv[1], *[int(a) if a.isdigit() else a for a in sys.argv[2:]])
