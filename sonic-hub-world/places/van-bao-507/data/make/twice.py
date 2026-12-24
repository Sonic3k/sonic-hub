"""python3 twice.py : faces that lie in one another with different paints (they would flicker on the page): found by looking a hair's breadth before each face for another one in the same plane"""
import sys, numpy as np; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
import block32 as B
from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
def soup(*ms):
    P, Tr, N, S, n = [], [], [], [], 0
    for j, m in enumerate(ms): P.append(m['P']); Tr.append(m['T'] + n); N += [m['mats'][i] if 'mats' in m else i for i in m['M']]; S += [j] * len(m['T']); n += len(m['P'])
    return np.concatenate(P).astype(np.float64)[np.concatenate(Tr)], np.array([str(x) for x in N]), np.array(S)
V, N, S = soup(B.fifth().done(), B.lower().done()); g = np.random.default_rng(1); e1, e2 = V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]; c = np.cross(e1, e2); A = np.linalg.norm(c, axis=1) / 2; ok = A > 1e-7; nn = c / np.maximum(np.linalg.norm(c, axis=1), 1e-12)[:, None]
n_ = 1500000; i = g.choice(len(V), n_, p=np.where(ok, A, 0) / A[ok].sum()); u, v = g.random(n_), g.random(n_); w = u + v > 1; u[w], v[w] = 1 - u[w], 1 - v[w]; X = V[i, 0] + e1[i] * u[:, None] + e2[i] * v[:, None]; sc = rtcs.EmbreeScene(); TriangleMesh(sc, V.astype(np.float32)); per = A[ok].sum() / n_
hits = {}
for sg in (1, -1):
    d = nn[i] * -sg; o = X + nn[i] * sg * .004; r = sc.run(np.float32(o), np.float32(d), query='INTERSECT', output=True); j = r['primID']; h = (j >= 0) & (j != i) & (np.abs(r['tfar'] - .004) < .0006); h[h] &= np.abs((nn[j[h]] * nn[i[h]]).sum(1)) > .9995; h[h] &= N[j[h]] != N[i[h]]
    same = np.zeros(n_, bool); same[h] = (nn[j[h]] * nn[i[h]]).sum(1) > 0
    for a, b, x, sm in zip(N[i[h]], N[j[h]], X[h], same[h]): hits.setdefault((*sorted((a, b)), 'same way' if sm else 'back to back'), []).append(x)
for k, x in sorted(hits.items(), key=lambda q: -len(q[1])):
    x = np.array(x); a = len(x) * per / 2
    if a > .004: print('%-34s %-34s %-12s %.3f m2  x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f' % (k[0][:34], k[1][:34], k[2], a, *np.array([x.min(0), x.max(0)]).T.reshape(-1)))
