"""python3 fight.py <time> [every nth cell]: where two faces lie so close, one behind the other, that the page cannot tell which is in front and they flicker. From every spot one can walk to (cells.mjs), rays go out all
round; where behind the face first seen another one, of another material and turned the same way, lies nearer than a depth buffer can tell apart at that distance, the pair is counted."""
import sys, json, collections, numpy as np; sys.path.insert(0, '/home/claude/sch/make')
import sets, smats; M = smats.M
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
def main(t, nth=16, rays=700, top=30, near=.05, bits=24):
    P, mt, st = [], [], []
    for n in sets.TIMES[t]:
        m = sets.ALL[n]().done(); P.append(m['P'][m['T']]); mt += [m['mats'][i] for i in m['M']]; st += [n] * len(m['T'])
    V = np.concatenate(P); mt, st = np.array(mt), np.array(st); clear = np.array([bool(M[n].get('opacity') is not None or M[n].get('alpha') or M[n].get('hidden') or M[n].get('shade')) for n in mt]); V, mt, st = V[~clear], mt[~clear], st[~clear]
    N = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]; g = np.random.default_rng(3); V = V + (N * g.uniform(0, 2e-4, len(V))[:, None])[:, None]
    sc = rs.EmbreeScene(); TriangleMesh(sc, V.reshape(-1, 3).astype(np.float32), np.arange(len(V) * 3).reshape(-1, 3).astype(np.int32))
    C = np.array(json.load(open(f'/home/claude/sch/out/cells-{t}.json')))[::nth]; E = np.stack([C[:, 0], C[:, 2] + 1.52, C[:, 1]], 1); D = g.normal(size=(len(E), rays, 3)); D[..., 1] *= .5; D /= np.linalg.norm(D, axis=2, keepdims=True); d = D.reshape(-1, 3).astype(np.float32); O = np.repeat(E, rays, 0).astype(np.float32); o = O.copy(); live = np.arange(len(O)); at = np.zeros(len(O)); first = np.full(len(O), -1)
    for _ in range(6):
        h = sc.run(o[live], d[live], query='INTERSECT', output=1); f = h['primID'].astype(int); ok = f >= 0; at[live] += np.where(ok, h['tfar'], 0); front = ok & ((N[np.maximum(f, 0)] * d[live]).sum(1) < 0); first[live[front]] = f[front]; k = live[ok & ~front]; o[k] = O[k] + d[k] * (at[k] + 1e-3)[:, None]; at[k] += 1e-3; live = k
        if not len(live): break
    i = np.flatnonzero((first >= 0) & (at > .4)); X = O[i].astype(np.float64) + d[i] * at[i][:, None]; h = sc.run((X + d[i] * 1.2e-5).astype(np.float32), d[i], query='INTERSECT', output=1); f = h['primID'].astype(int); c = -(N[first[i]] * d[i]).sum(1); gap = h['tfar'] * c; lim = np.maximum(at[i] ** 2 / (near * 2 ** bits) * 1.5, 3e-4)
    q = (f >= 0) & ((N[np.maximum(f, 0)] * d[i]).sum(1) < 0) & (gap < lim) & (mt[np.maximum(f, 0)] != mt[first[i]]); i, f, gap = i[q], f[q], gap[q]; a = first[i]; key = [' over '.join(sorted((f'{st[u]} {mt[u]}', f'{st[v]} {mt[v]}'))) + f' ({round(x[0] / 6) * 6:.0f},{round(x[1] / 3) * 3:.0f},{round(x[2] / 6) * 6:.0f})' for u, v, x in zip(a, f, X[q])]
    print(t, len(E), 'spots', len(i), 'of', len(O), 'rays'); n = collections.Counter(key); ix = {k: j for j, k in reversed(list(enumerate(key)))}
    Y = X[q]; box = collections.defaultdict(list)
    for k, y in zip(key, Y): box[k].append(y)
    for k, v in n.most_common(top): j = ix[k]; r = i[j]; lo, hi = np.min(box[k], 0), np.max(box[k], 0); print(f'{v:5d}  {k:80s} x {lo[0]:.2f}..{hi[0]:.2f} y {lo[1]:.2f}..{hi[1]:.2f} z {lo[2]:.2f}..{hi[2]:.2f} faces {np.round(N[a[j]], 1).tolist()}, gap {np.median(gap[[m for m, b in enumerate(key) if b == k]]) * 1e3:.2f} mm at {at[r]:.0f} m, from ({O[r][0]:.1f}, {O[r][1]:.1f}, {O[r][2]:.1f}) heading {np.degrees(np.arctan2(d[r][0], -d[r][2])) % 360:.0f} pitch {np.degrees(np.arcsin(d[r][1])):.0f}')
if __name__ == '__main__': main(sys.argv[1], *[int(a) for a in sys.argv[2:]])
