"""python3 hits.py <VIEW> <t> x,y …: which part of which made set lies under a point of a frame (960 x 540, straightened)"""
import sys, numpy as np; sys.path.insert(0, '/home/claude/vb/sfm'); import around as A, refit
SETS = dict(far='hn', home='hn', fifth='hn2', lower='hn2'); G = {}
def load():
    for n, d in SETS.items():
        h, b = refit.load(f'/home/claude/vb/out/{d}/{n}.glow'); P_, M_, K_ = [], [], []
        for q in h['meshes']: P = refit.points(b, q); I = refit.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3); K = refit.arr(b, q, 'k', np.uint8, 3) if q.get('k') is not None else np.full((q['nv'], 3), 255); P_.append(P[I]); M_ += [h['mats'][q['mat']]['id']] * len(I); K_.append(K[I[:, 0]])
        G[n] = (np.concatenate(P_), M_, np.concatenate(K_))
def hit(o, d, n=3):
    out = []
    for s, (P, M, K) in G.items():
        a, b, c = P[:, 0], P[:, 1], P[:, 2]; e1, e2 = b - a, c - a; p = np.cross(d, e2); det = (e1 * p).sum(1); ok = np.abs(det) > 1e-10; inv = np.where(ok, 1 / np.where(ok, det, 1), 0); v0 = o - a; u = (v0 * p).sum(1) * inv; q = np.cross(v0, e1); v = (d * q).sum(1) * inv; t = (e2 * q).sum(1) * inv; w = np.where(ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .05))[0]
        out += [(round(float(t[i]), 2), s, M[i], np.round(o + d * t[i], 2).tolist(), K[i].tolist(), np.round(np.cross(e1[i], e2[i]) / max(np.linalg.norm(np.cross(e1[i], e2[i])), 1e-12), 1).tolist()) for i in w]
    return sorted(out)[:n]
if __name__ == '__main__':
    load(); v = getattr(A, sys.argv[1]); t = float(sys.argv[2]); i = v.p.near(t); R = v.p.R[i] @ v.M.T; c = np.ravel(v.cam(t)); print('eye', c.round(2))
    for a in sys.argv[3:]: x, y = map(float, a.split(',')); d = R.T @ np.array([(x * 4 / 3 - 640) / 1075, (y * 4 / 3 - 360) / 1075, 1.]); print(a, *hit(c, d / np.linalg.norm(d)), sep='\n    ')
