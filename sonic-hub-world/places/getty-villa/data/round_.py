"""What stands round the garden: the lie of the land (U.S. Geological Survey's elevation model: land.json), the drive, the trees where the aerial picture has their crowns; how high they are, by his pictures over the roofs; the hills behind the house, the sea."""
import numpy as np, math, os, json
from plan import *
from villa import flat
import plants as V, trees as TR
HERE = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(HERE, 'land.json'))); CELL = dict(leaf=(0, 0, 1 / 3, 1), pine=(1 / 3, 0, 2 / 3, 1), syc=(2 / 3, 0, 1, 1))
SOUTH = json.load(open(os.path.join(HERE, 'south.json')))         # the drive below the south terrace, finer (its note says off what)
def low(x, z):
    """the same, on the finer ground below the south terrace; None outside it"""
    (a, p, n), (b, q, m) = SOUTH['x'], SOUTH['z']; i, j = (x * 100 - a) / p, (z * 100 - b) / q
    if not (-.02 <= i <= n - .98 and -.02 <= j <= m - .98): return None
    Y = SOUTH['y']; i, j = min(n - 1.0001, max(0, i)), min(m - 1.0001, max(0, j)); k, l = int(i), int(j); u, v = i - k, j - l; return (Y[l][k] * (1 - u) * (1 - v) + Y[l][k + 1] * u * (1 - v) + Y[l + 1][k] * (1 - u) * v + Y[l + 1][k + 1] * u * v) / 100
def high(x, z, near=True):
    """the ground's height at a point (metres over the garden's paths)"""
    y = low(x, z) if near else None
    if y is not None: return y
    X, Z, A = L['xs'], L['zs'], L['near']
    if X[0] <= x < X[-1] and Z[0] <= z < Z[-1]: i, j = int((x - X[0]) // 5), int((z - Z[0]) // 5); u, v = (x - X[i]) / 5, (z - Z[j]) / 5; return A[j][i] * (1 - u) * (1 - v) + A[j][i + 1] * u * (1 - v) + A[j + 1][i] * (1 - u) * v + A[j + 1][i + 1] * u * v
    r = math.hypot(x, z); a = (math.degrees(math.atan2(x, -z)) % 360) / 360 * 96; R = L['rs']; j = max(0, min(len(R) - 2, sum(q <= r for q in R) - 1)); t = min(1, max(0, (r - R[j]) / (R[j + 1] - R[j]))); k = int(a) % 96; f = a - int(a); row = lambda m: L['far'][m][k] * (1 - f) + L['far'][m][(k + 1) % 96] * f; return row(j) * (1 - t) + row(j + 1) * t
def land(g):
    X, Z, A = np.array(L['xs'], float), np.array(L['zs'], float), np.array(L['near'], float); A[np.ix_((Z >= 45) & (Z <= 55), (X >= -20) & (X <= 25))] = -8.0; A[np.ix_((Z >= -20) & (Z <= 55), (X >= 20) & (X <= 25))] = np.minimum(A[np.ix_((Z >= -20) & (Z <= 55), (X >= 20) & (X <= 25))], -5.6); P = np.stack([np.tile(X, (len(Z), 1)), A, np.tile(Z[:, None], (1, len(X)))], 2); n = len(X)
    # not where the house and its walks stand; the drive to the east and before the south walk is paved
    N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N /= np.linalg.norm(N, axis=2)[..., None]; T = {'slope': [], 'sett': []}
    for j in range(len(Z) - 1):
        for i in range(n - 1):
            x, z = X[i] + 2.5, Z[j] + 2.5
            if (-20 < x < 20 and -105 < z < 52) or (-45 < x < 24 and -100 < z < -46) or (-45 < x < 45 and 50 < z < 130): continue
            m = 'sett' if (21 < x < 37 and -18 < z < 52) or (-20 < x < 32 and 52 < z < 66) or (-14 < x < -4 and 66 < z < 140) else 'slope'; k = j * n + i; T[m] += [[k, k + n, k + n + 1], [k, k + n + 1, k + 1]]
    for m, t in T.items(): g.add(P.reshape(-1, 3), N.reshape(-1, 3), P.reshape(-1, 3)[:, [0, 2]], t, m, lm=0)
    south(g)
    R, F = np.array(L['rs'], float), np.array(L['far'], float); a = np.arange(97) * 2 * math.pi / 96; F = np.concatenate([F, F[:, :1]], 1); F[0] = np.minimum(F[0], [high(R[0] * math.sin(q), -R[0] * math.cos(q)) - 1.5 for q in a]); Q = np.stack([R[:, None] * np.sin(a), F, -R[:, None] * np.cos(a)], 2); g.net(Q[:, ::-1] if np.cross(Q[0, 1] - Q[0, 0], Q[1, 0] - Q[0, 0])[1] < 0 else Q, 'hill', lm=0, uv=(Q[:, ::-1] if np.cross(Q[0, 1] - Q[0, 0], Q[1, 0] - Q[0, 0])[1] < 0 else Q)[..., [0, 2]])
    q = [math.radians(d) for d in range(0, 361, 12)]; S = np.array([[[500 * math.sin(t), -52.0, -500 * math.cos(t)] for t in q], [[9000 * math.sin(t), -52.0, -9000 * math.cos(t)] for t in q]]); g.net(S[:, ::-1] if np.cross(S[0, 1] - S[0, 0], S[1, 0] - S[0, 0])[1] < 0 else S, 'sea', lm=0)
def south(g):
    """the drive below the south terrace, seen over its railing (0631): the bank, the paving and its islands laid on the ground, their kerbs, the wall under the bank"""
    (a, p, n), (b, q, m) = SOUTH['x'], SOUTH['z']; X, Z, Y = (a + p * np.arange(n)) / 100, (b + q * np.arange(m)) / 100, np.array(SOUTH['y']) / 100.; P = np.stack([np.tile(X, (m, 1)), Y, np.tile(Z[:, None], (1, n))], 2); N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N /= np.linalg.norm(N, axis=2)[..., None]; T = {'slope': [], 'bank': []}
    for j in range(m - 1):
        for i in range(n - 1): x, z = X[i] + p / 200, Z[j] + q / 200; k = j * n + i; T['bank' if 9 < x < 38 and z > 72 or x < -20 else 'slope'] += [[k, k + n, k + n + 1], [k, k + n + 1, k + 1]]
    for s, t in T.items(): g.add(P.reshape(-1, 3), N.reshape(-1, 3), P.reshape(-1, 3)[:, [0, 2]], t, s, lm=0)
    for s, dy in (('sett', .05), ('turf', .10), ('sandy', .09)):
        V, t = np.array(SOUTH['parts'][s]['v']) / 100., np.array(SOUTH['parts'][s]['t']); W = np.array([[x, low(x, z) + dy, z] for x, z in V]); f = np.cross(W[t[:, 1]] - W[t[:, 0]], W[t[:, 2]] - W[t[:, 0]])[:, 1] < 0; t[f] = t[f][:, ::-1]; e = .5; M = np.array([[(low(x - e, z) or 0) - (low(x + e, z) or 0), 2 * e, (low(x, z - e) or 0) - (low(x, z + e) or 0)] for x, z in V]); g.add(W, M / np.linalg.norm(M, axis=1)[:, None], V, t, s, lm=0)
    for K in SOUTH['kerbs']:
        K = np.array(K) / 100.; D = np.gradient(K, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]; o = np.stack([-D[:, 1], D[:, 0]], 1) * .09; y = np.array([low(x, z) for x, z in K]); R = [np.column_stack([K[:, 0] + u * o[:, 0], y + h, K[:, 1] + u * o[:, 1]]) for u, h in ((1, .02), (1, .19), (-1, .19), (-1, .02))]; [g.quad(R[c][i], R[c][i + 1], R[c + 1][i + 1], R[c + 1][i], 'kerb', lm=0, two=True) for c in range(3) for i in range(len(K) - 1)]
    W = np.array(SOUTH['wall']) / 100.
    for (x0, z0, h0), (x1, z1, h1) in zip(W, W[1:]):
        L = math.hypot(x1 - x0, z1 - z0); n_ = max(1, int(L / 2.5)); f = np.linspace(0, 1, n_ + 1)
        for u, v in zip(f, f[1:]):
            A, B = [(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t, h0 + (h1 - h0) * t) for t in (u, v)]; ya, yb = low(A[0] - .4, A[1]) - .2, low(B[0] - .4, B[1]) - .2
            g.quad([A[0], ya, A[1]], [B[0], yb, B[1]], [B[0], B[2], B[1]], [A[0], A[2], A[1]], 'rubble', uv=[[L * u, 0], [L * v, 0], [L * v, B[2] - yb], [L * u, A[2] - ya]], lm=0, two=True); g.quad([A[0], A[2], A[1]], [B[0], B[2], B[1]], [B[0] + .5, B[2], B[1]], [A[0] + .5, A[2], A[1]], 'rubble', lm=0, two=True)
def stand(g, r, x, z, top, R, kind, hill=False):
    """a tree looked at from afar: its whole picture (trees.py) on two sheets that cross in its trunk"""
    b = high(x, z) - .4; h = top - b; S = TR.SETS.get(kind, (kind,)); n = kind if hill else S[int(r.random() * len(S))]; (T, W, H, mat) = (TR.HILL, TR.HILLW, 256, 'standh') if hill else (TR.NEAR, TR.NEARW, 960, 'stands') if kind in ('syc', 'sycg', 'sparse') else (TR.FAR, TR.FARW, 512, 'stand'); x0, w0, out = T[n]; lo, hi = dict(syc=(1., 1.4), sycg=(1., 1.4), sparse=(.9, 1.), cone=(1.15, 1.2), leaf=(.85, 1.35)).get(kind, (.75, 1.3)); w = w0 / H / 2 * h * (1. if R is None else min(hi, max(lo, R / (out * h)))); a0 = math.atan2(z - min(46, max(-46, z)) * .5, x) + math.pi / 2; f = r.random() < .5; e = 1.5 / W; u0, u1 = x0 / W + e, (x0 + w0) / W - e; u0, u1 = (u1, u0) if f else (u0, u1); m = b + h * .45
    for i in (-1, 1):                                                                               # (two, turned some thirty degrees to each side of who stands in the garden: a sheet seen along its edge is a row of streaks)
        a = a0 + i * .52; c, q = math.cos(a) * w, math.sin(a) * w; P = np.array([[x - c, b, z - q], [x + c, b, z + q], [x + c, m, z + q], [x - c, m, z - q], [x + c, top, z + q], [x - c, top, z - q]]); n = np.array([-math.cos(a0 - math.pi / 2), .25, -math.sin(a0 - math.pi / 2)])          # (both sheets take the light of a face turned to the garden: no seam down the middle)
        g.add(P, [n] * 6, [[u0, 0], [u1, 0], [u1, .45], [u0, .45], [u1, 1], [u0, 1]], [[0, 1, 2], [0, 2, 3], [3, 2, 4], [3, 4, 5]], mat)
TREES = [  # x, z, its top over the garden's paths, how wide, what kind (heights by 0578, 0594, 0595: how far each stands up over the roofs)
 (-27.5, -53, 15.6, 7.2, 'stone'), (28, -53, 14.5, 7.0, 'stone'),
 (40, -62, 26, 6, 'pine'), (45, -56, 30, 6, 'pine'), (39, -51, 27, 5.5, 'leaf'), (48, -46, 32, 6, 'pine'), (41, -43, 28, 5.5, 'pine'), (52, -37, 33, 6, 'leaf'), (43, -33, 29, 5.5, 'pine'), (40, -26, 25, 5, 'leaf'), (50, -23, 31, 6, 'pine'), (41, -14, 24, 5, 'pine'), (58, -52, 33, 7, 'pine'), (60, -18, 33, 7, 'leaf'),      # the wood behind the east walk, over the edge of 0579
 (41, -38, 19, 5, 'pine'), (47, -30, 25, 5, 'pine'), (43, -20, 20, 5, 'leaf'), (52, -14, 27, 5.5, 'pine'), (45, -6, 24, 4.6, 'pine'), (56, 0, 30, 6, 'pine'), (47, 7, 24, 5, 'leaf'), (55, 14, 31, 6, 'pine'), (44, 18, 26, 4.6, 'pine'), (50, 27, 29, 5.5, 'pine'), (58, 32, 30, 6, 'pine'), (43, 34, 21, 5, 'leaf'), (48, 42, 28, 5, 'pine'), (62, -28, 30, 6, 'pine'), (66, -8, 33, 7, 'pine'), (68, 16, 31, 6.5, 'leaf'), (60, 48, 28, 5.5, 'leaf'), (45, 54, 22, 5, 'pine'), (38, 62, 20, 4.8, 'leaf'), (74, -42, 30, 7, 'pine'), (54, -48, 22, 5.5, 'leaf'), (62, -62, 26, 6, 'pine'), (50, 66, 26, 6, 'leaf'), (64, 72, 27, 7, 'leaf'),
 (-47, 11, 28, 3.8, 'pine'), (-51, -2, 17.5, 6.2, 'stone'), (-46, 20, 13, 5.5, 'leaf'), (-52, 28, 15, 5, 'leaf'), (-44, 30, 11.5, 5, 'leaf'), (-57, -44, 17, 7, 'leaf'), (-66, -28, 22, 7, 'pine'), (-62, 6, 20, 6, 'pine'), (-70, 14, 23, 7, 'leaf'), (-42, 42, 10, 5, 'leaf'), (-60, 36, 17, 6, 'pine'), (-47, -58, 17, 6, 'pine'), (-72, -52, 26, 8, 'leaf'),
 (-14, 76, 8, 7, 'syc'), (1.5, 78, 9, 7, 'syc'), (-11, 88, 10, 7, 'syc'), (5, 90, 12.5, 7.5, 'syc'), (11, 79, 12, 7.5, 'syc'), (18, 82, 11, 7, 'syc'), (25, 86, 14, 7, 'leaf'), (-1, 98, 12, 7, 'syc'), (-5.8, 80, 25, 13.8, 'sparse'), (34, 74, 15, 6, 'leaf'), (30, 100, 16, 7, 'leaf'), (18, 108, 15, 7, 'leaf'), (40, 88, 20, 6, 'pine'), (2, 118, 14, 7, 'pine'), (-24, 66, 3.5, 5, 'leaf'), (-36, 80, 8, 7, 'leaf'), (-40, 98, 9, 7, 'leaf'), (-32, 110, 7, 6, 'leaf'), (-52, 88, 13, 7, 'pine'), (-20, 122, 8, 6, 'leaf'), (50, 104, 19, 7, 'pine'), (-60, 70, 15, 6, 'pine'), (28, 122, 16, 8, 'pine')]
def trees(g, r):
    """each where the laser survey of 2016 has its crown, as high and as wide (round.json, 31/12/2026: until then their places were the aerial picture's, their heights by three of his pictures); TREES says which kind stands there"""
    for x, z, t, R, k in json.load(open(os.path.join(HERE, 'round.json')))['trees']: x, z = min(((a, b) for a, b in ((23.3, 83.), (8.2, 74.3), (7.2, 84.)) if k == 'syc' and math.hypot(a - x, b - z) < 4.1), key=lambda q: math.hypot(q[0] - x, q[1] - z), default=(x, z)); k = 'cone' if k == 'pine' and math.hypot(x + 47, z - 11) < 5 else 'sycg' if k == 'syc' and not 1 < x < 16 or k in ('leaf', 'euca', 'pine') and 66 < z < 100 and 12 < x < 34 else k; q = r.random(); k = ('pine' if q < .70 else 'euca' if q < .88 else 'leaf') if k in ('pine', 'leaf', 'euca') and 24 < x < 85 and -70 < z < 75 and t - high(x, z) > 14 else k; far = z < -95; stand(g, r, x, z, t, None if k in ('palm', 'cypress') else R, ('euca' if q < .4 else 'leaf2' if q < .6 else 'leaf') if far else k, hill=far)          # (the tall ones behind the east walk are pines for the most part: 0577, 0645; the wood on the hill behind the house is round-headed, pale in the haze: 0633; one pine by itself behind the west walk, like a cone: 0580, 0594; the sycamores in the middle of the drive had turned, those to its sides were green yet: 0631, 0641)
    for i in range(110):                                                                            # brush and young trees on the slopes, near enough to be seen from the south terrace and over the roofs
        a = r.random() * 6.283; q = 62 + 80 * r.random(); x, z = q * math.sin(a), 20 - q * math.cos(a)
        if (-45 < x < 40 and -100 < z < 66): continue
        b = high(x, z); stand(g, r, x, z, b + 3.2 + 3.6 * r.random(), None, 'leaf' if i % 3 else 'euca')
    for i in range(64):                                                                             # the wood on the hill behind the house, that his pictures from the garden's foot show over its roof (0632, 0633)
        x = -88 + 176 * (i + r.random()) / 64; z = -104 - 46 * r.random(); b = high(x, z); stand(g, r, x, z, b + 8 + 7 * r.random(), None, ('leaf', 'euca', 'leaf2', 'pine')[i % 4], hill=True)
def herbs(g, r):
    """the herb garden a storey lower on the west side, as much of it as the lattices and the south terrace show: a pale walk, clipped rows, small trees"""
    y = -1.52; flat(g, -36, -45, -19.6, 50, y, 'soil', lm=2); flat(g, -28.5, -45, -26.3, 50, y + .02, 'paleslab', lm=2)
    for z in np.arange(-38, 46, 5.6): V.laurel(g, r, -22.4 + r.normal(0, .2), z, 3.0, y=y, n=90)
def lodges(g):
    """the two low houses at the ends of the south terrace, as the survey has them: plain walls, a hipped roof of tiles"""
    for x0, x1 in ((-30.2, -22.8), (23.4, 31.0)):
        z0, z1, e, t = 50.6, 62.0, 3.0, 4.45; g.box(x0 + .35, -8.2, z0 + .35, x1 - .35, e, z1 - .35, 'cream', lm=2); m = (x0 + x1) / 2; h = (x1 - x0) / 2; A, B, C, D, P, Q = [x0, e, z0], [x1, e, z0], [x1, e, z1], [x0, e, z1], [m, t, z0 + h], [m, t, z1 - h]
        g.quad(D, C, Q, Q, 'roofm', lm=0, two=True); g.quad(B, A, P, P, 'roofm', lm=0, two=True); g.quad(A, D, Q, P, 'roofm', lm=0, two=True); g.quad(C, B, P, Q, 'roofm', lm=0, two=True)
def build(g):
    r = np.random.default_rng(23); land(g); trees(g, r); lodges(g); herbs(g, r)
