"""python3 touch.py [near metres]: every part of the estate that touches nothing: the shapes cut into pieces that hang together by their corners, each asked whether anything else stands within two and a half centimetres of it; what cannot be reached from the ground that way hangs in the air"""
import sys, json, numpy as np; sys.path.insert(0, '/home/claude/vb/make'); import block32 as B; from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
SOFT = ('leafy', 'weed', 'bamboo', 'bark', 'fern')
OUT = ('houses', 'skyline', 'tall', 'street', 'shops')
def load(sets):
    P, T, N, S, n = [], [], [], [], 0
    for s, f in sets.items():
        k = f(); m = k.done(); tg = np.empty(len(m['T']), object); i = 0
        for name, c in getattr(k, 'tags', []): tg[i:i + c] = f'{s}:{name}'; i += c
        tg[i:] = s; w = np.array([not any(o in str(q) for o in OUT) for q in tg]); P.append(m['P']); T.append(m['T'][w] + n); N += [m['mats'][q] for q in np.asarray(m['M'])[w]]; S.append(tg[w]); n += len(m['P'])
    return np.concatenate(P), np.concatenate(T), np.array(N, object), np.concatenate(S)
def pieces(P, T):
    q = np.unique(np.round(P * 500).astype(np.int64), axis=0, return_inverse=True)[1].ravel(); t = q[T]; n = q.max() + 1; g = coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), (n, n)); return connected_components(g, False)[1][t[:, 0]]
def run(sets, D=.025, skip=None):
    P, T, N, S = load(sets); C = pieces(P, T); V = P[T].astype(np.float32); sc = rtcs.EmbreeScene(); TriangleMesh(sc, V); nc = C.max() + 1; lo, hi = np.full((nc, 3), 9e9), np.full((nc, 3), -9e9)
    for a in range(3): np.minimum.at(lo[:, a], C, V[:, :, a].min(1)); np.maximum.at(hi[:, a], C, V[:, :, a].max(1))
    size = (hi - lo).max(1); area = np.linalg.norm(np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]), axis=1) / 2; soft = np.array([any(n.startswith(s) for s in SOFT) for n in N]); rng = np.random.default_rng(1)
    # places on every piece: its corners and spots spread over it
    ks = np.minimum(np.ceil(area / .0025).astype(int), 60); idx = np.repeat(np.arange(len(T)), ks); u = rng.random((len(idx), 2)); f = u.sum(1) > 1; u[f] = 1 - u[f]; X = V[idx, 0] + (V[idx, 1] - V[idx, 0]) * u[:, :1] + (V[idx, 2] - V[idx, 0]) * u[:, 1:]
    X = np.concatenate([X, V.reshape(-1, 3)]); own = np.concatenate([C[idx], np.repeat(C, 3)]); E = []
    for d in np.concatenate([np.eye(3), -np.eye(3), np.array([[1, 1, 1], [-1, 1, 1], [1, -1, 1], [1, 1, -1], [-1, -1, 1], [-1, 1, -1], [1, -1, -1], [-1, -1, -1]]) / 3 ** .5]).astype(np.float32):
        o = X - d * .002; r = np.zeros(len(X)); live = np.arange(len(X)); start = o.copy()
        for _ in range(3):                                                                  # past its own faces
            q = sc.run(np.float32(start[live]), np.float32(np.tile(d, (len(live), 1))), query='INTERSECT', output=True); h = q['primID'] >= 0; t = r[live] + q['tfar']; ok = h & (t < D + .002); live = live[ok]; pr = q['primID'][ok]; t = t[ok]; other = C[pr] != own[live]; E.append(np.stack([own[live][other], C[pr][other]], 1)); live, t = live[~other], t[~other]
            if not len(live): break
            r[live] = t + .0005; start[live] = o[live] + d * r[live][:, None]
    E = np.unique(np.concatenate(E), axis=0); g = coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), (nc, nc)); L = connected_components(g, False)[1]; big = np.bincount(L, weights=np.bincount(C, area, nc)); root = np.argmax(big); left = {}
    first = np.zeros(nc, int); first[C[::-1]] = np.arange(len(T))[::-1]
    for c in np.flatnonzero(L != root): left.setdefault(L[c], []).append(c)
    O = []
    for l, cs in left.items():
        cs = np.array(cs); a, b = lo[cs].min(0), hi[cs].max(0); ns = {N[first[c]] for c in cs}
        if all(soft[first[c]] for c in cs): continue
        O.append(((b - a).max(), S[first[cs[0]]], sorted(ns)[:4], a.round(2), b.round(2), len(cs)))
    return sorted(O, key=lambda q: -q[0]), nc
if __name__ == '__main__':
    R = float(sys.argv[1]) if len(sys.argv) > 1 else 45; O, nc = run(dict(far=lambda: B.outside_all(2013), fifth=B.fifth, lower=B.lower, home=B.home)); print(nc, 'pieces,', len(O), 'hang free')
    for s, t, n, a, b, c in O:
        m = (a + b) / 2
        if abs(m[0]) < R and abs(m[2]) < R and m[1] < 8: print(f'{s:6.2f} m {t:26s} {str(n)[:80]:80s} {a.tolist()} … {b.tolist()} ({c})')
