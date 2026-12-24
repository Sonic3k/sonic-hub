"""python3 facing.py <maker module> <function> x,y,z … : what is seen from its back (its skin laid inside out) from the spots given, by tag, material and place. Cloth laid double (a face each way in one place) is right as it is"""
import sys, importlib, numpy as np
from embreex import rtcore_scene as S; from embreex.mesh_construction import TriangleMesh
def seen(m, M, eyes, n=700, cell=.3):
    P, T = m['P'].astype(np.float32), m['T'].astype(np.int32); sc = S.EmbreeScene(); TriangleMesh(sc, P[T]); g = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]).astype(float); a, b = np.meshgrid((np.arange(n) + .5) / n * 2 - 1, (np.arange(n) + .5) / n * 2 - 1); out = {}
    two = np.array([bool(M[k].get('two')) or 'glass' in k for k in m['mats']]); tags = m['tag']; Q = np.round(P[T].astype(float).mean(1), 4); _, key = np.unique(Q, axis=0, return_inverse=True); key = key.ravel(); o = np.argsort(key, kind='stable'); start = np.searchsorted(key[o], np.arange(key.max() + 2))
    twin = lambda t: any((g[u] * g[t]).sum() < 0 for u in o[start[key[t]]:start[key[t] + 1]])
    for e in eyes:
        for ax in range(3):
            for sg in (-1, 1):
                d = np.zeros((n * n, 3), np.float32); d[:, ax] = sg; d[:, (ax + 1) % 3] = a.ravel(); d[:, (ax + 2) % 3] = b.ravel(); h = sc.run(np.tile(np.float32(e), (n * n, 1)), d); k = h >= 0; t = h[k]; back = (g[t] * d[k]).sum(1) > 0; back &= ~two[m['M'][t]]
                for q, c in zip(*np.unique(t[back], return_counts=True)):
                    if twin(q): continue
                    w = P[T[q]].mean(0); r = out.setdefault((tags[q], m['mats'][m['M'][q]], *np.round(np.floor(w / cell) * cell, 1).tolist()), [0, []]); r[0] += int(c); r[1].append(q)
    return {k: (v[0], np.round(P[T[v[1]]].reshape(-1, 3).mean(0), 2).tolist()) for k, v in out.items()}
if __name__ == '__main__':
    mod = importlib.import_module(sys.argv[1]); m = getattr(mod, sys.argv[2])().done(); eyes = [[float(v) for v in a.split(',')] for a in sys.argv[3:]]; r = seen(m, mod.M, eyes)
    print('\n'.join(f'{v[0]:7d} {k[0]:14s} {k[1]:10s} {v[1]}' for k, v in sorted(r.items(), key=lambda q: -q[1][0]) if v[0] > 3))
