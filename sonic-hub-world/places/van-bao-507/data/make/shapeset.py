"""Shapes for a building of its own in the city's streets, without light of their own (engine/city/shapes.js reads them; the city lights them): each corner's tint is made darker by how little of the sky
it sees past the building's own parts, followed with the same tracer; what is wide is cut small first, so that this can fall off under an eave"""
import os, numpy as np; from glowpack import *
def finer(m, size):
    """triangles cut in two along their longest side until none is longer than `size` (a number, or a function of a triangle's middle)"""
    P, N, U, K, T, Mi, D = [m[k] for k in ('P', 'N', 'U', 'K', 'T', 'M', 'D')]; W_ = m.get('W')
    for _ in range(24):
        A = P[T]; L = np.stack([np.linalg.norm(A[:, (i + 1) % 3] - A[:, i], axis=1) for i in range(3)], 1); lim = size(A.mean(1)) if callable(size) else size; k = L.max(1) > lim
        if not k.any(): break
        i = np.flatnonzero(k); e = L[i].argmax(1); a, b, c = T[i, e], T[i, (e + 1) % 3], T[i, (e + 2) % 3]; key = np.stack([np.minimum(a, b), np.maximum(a, b)], 1); uq, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.reshape(-1); n0 = len(P); u, v = uq[:, 0], uq[:, 1]
        P = np.concatenate([P, (P[u] + P[v]) / 2]); q = N[u] + N[v]; N = np.concatenate([N, q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9)]); U = np.concatenate([U, (U[u] + U[v]) / 2]); K = np.concatenate([K, (K[u] + K[v]) / 2]); W_ = None if W_ is None else np.concatenate([W_, (W_[u] + W_[v]) / 2]); mid = n0 + inv
        T = np.concatenate([T[~k], np.stack([a, mid, c], 1), np.stack([mid, b, c], 1)]); Mi = np.concatenate([Mi[~k], Mi[i], Mi[i]]); D = np.concatenate([D[~k], D[i], D[i]])
    o = dict(m); o.update(P=P, N=N, U=U, K=K, T=T, M=Mi, D=D, C=np.full(len(P), -1), L=np.zeros((len(P), 2)), charts=np.array([[.1, .1, 1.]]))
    if W_ is not None: o['W'] = W_
    return o
def open_sky(m, M, pics, ground=0., spp=96, others=(), floor=.12, near=2e-3):
    """how much of the light an open corner facing that way would get reaches each: 1 out in the open"""
    white = np.ones((8, 16, 3), np.float32); pl = Place(m, M, pics, 64, 64, .001, near=near); g = 400.; c = m['P'].mean(0); G = dict(P=np.array([[c[0] - g, ground, c[2] - g], [c[0] + g, ground, c[2] - g], [c[0] + g, ground, c[2] + g], [c[0] - g, ground, c[2] + g]]), N=np.tile([0., 1, 0], (4, 1)), U=np.zeros((4, 2)), K=np.full((4, 3), .28), T=np.array([[0, 2, 1], [0, 3, 2]]), M=np.zeros(2, int), D=np.full(2, -1), C=np.full(4, -1), L=np.zeros((4, 2)), mats=['mt'], charts=np.array([[.1, .1, 1.]]))
    pl.scene(None, white, (), (), 0, others=(G, *others)); P, N, T = m['P'], m['N'], m['T']; c = np.zeros((len(P), 3)); n = np.zeros(len(P)); tc = P[T].mean(1)
    for k in range(3): np.add.at(c, T[:, k], tc); np.add.at(n, T[:, k], 1)
    X = P + (c / np.maximum(n, 1)[:, None] - P) * .05 + N * near * 1.5; l, b = pl.sc.points(X, N, spp, 4, seed=3); l = l.mean(1); up = N[:, 1]; e = (1 + up) / 2 + (1 - up) / 2 * .28; V = np.repeat((l / np.maximum(e, .12))[:, None], 3, 1).astype(np.float32); V = smooth(m, V, b, np.ones(len(P), bool), 2)[:, 0]; return np.clip(V, floor, 1.15)
def by_day(m, M, pics, ground=0., spp=96, others=(), **k):
    """open_sky, where parts stood only from one day to another (kit.moving, kind 'only'): what stood there at different times takes no light from one another"""
    N = m.get('nodes') or []; days = {i: (n.get('since') or '', n.get('until') or '9999') for i, n in enumerate(N) if n.get('kind') == 'only'}
    if not days: return open_sky(m, M, pics, ground, spp, others, **k)
    D, T, o = m['D'], m['T'], np.ones(len(m['P']))
    for q in [None, *sorted(set(days.values()))]:                                                    # None: what stood there always, as in June 2013
        d = '2013-06-09' if q is None else q[0] or q[1]; there = np.array([True] + [i not in days or days[i][0] <= d <= days[i][1] for i in range(len(N))])[D + 1]; mine = np.array([q is None] + [(days.get(i) == q) for i in range(len(N))])[D + 1]
        if not mine.any(): continue
        v = np.unique(T[there]); at = np.full(len(m['P']), -1); at[v] = np.arange(len(v)); w = {**m, **{c: m[c][v] for c in ('P', 'N', 'U', 'K', 'C', 'L')}, 'T': at[T[there]], 'M': m['M'][there], 'D': D[there]}; w.pop('W', None); a = open_sky(w, M, pics, ground, spp, others, **k); u = np.unique(T[mine]); o[u] = a[at[u]]
    return o
def write(m, M, path, pics='/home/claude/vb/make/tex', cut=1.7, ground=0., spp=96, others=(), power=1., extra=None):
    m = finer(m, cut); a = by_day(m, M, pics, ground, spp, others) ** power; m['K'] = np.clip(m['K'] * a[:, None], 0, 1); pl = Place(m, M, pics, 64, 64, .001); return pl.shapes(path, (), extra or {})
