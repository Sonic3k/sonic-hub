"""What stands round the garden: the lie of the land (U.S. Geological Survey's elevation model: land.json), the drive, the trees where the aerial picture has their crowns; how high they are, by his pictures over the roofs; the hills behind the house, the sea."""
import numpy as np, math, os, json
from plan import *
from villa import flat
import plants as V
HERE = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(HERE, 'land.json'))); CELL = dict(leaf=(0, 0, 1 / 3, 1), pine=(1 / 3, 0, 2 / 3, 1), syc=(2 / 3, 0, 1, 1))
def high(x, z):
    """the ground's height at a point (metres over the garden's paths)"""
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
            if (-20 < x < 20 and -105 < z < 52) or (-45 < x < 24 and -100 < z < -46): continue
            m = 'sett' if (21 < x < 37 and -18 < z < 52) or (-20 < x < 32 and 52 < z < 66) or (-14 < x < -4 and 66 < z < 140) else 'slope'; k = j * n + i; T[m] += [[k, k + n, k + n + 1], [k, k + n + 1, k + 1]]
    for m, t in T.items(): g.add(P.reshape(-1, 3), N.reshape(-1, 3), P.reshape(-1, 3)[:, [0, 2]], t, m, lm=0)
    R, F = np.array(L['rs'], float), np.array(L['far'], float); a = np.arange(97) * 2 * math.pi / 96; F = np.concatenate([F, F[:, :1]], 1); F[0] = np.minimum(F[0], [high(R[0] * math.sin(q), -R[0] * math.cos(q)) - 1.5 for q in a]); Q = np.stack([R[:, None] * np.sin(a), F, -R[:, None] * np.cos(a)], 2); g.net(Q[:, ::-1] if np.cross(Q[0, 1] - Q[0, 0], Q[1, 0] - Q[0, 0])[1] < 0 else Q, 'hill', lm=0, uv=(Q[:, ::-1] if np.cross(Q[0, 1] - Q[0, 0], Q[1, 0] - Q[0, 0])[1] < 0 else Q)[..., [0, 2]])
    q = [math.radians(d) for d in range(0, 361, 12)]; S = np.array([[[500 * math.sin(t), -52.0, -500 * math.cos(t)] for t in q], [[9000 * math.sin(t), -52.0, -9000 * math.cos(t)] for t in q]]); g.net(S[:, ::-1] if np.cross(S[0, 1] - S[0, 0], S[1, 0] - S[0, 0])[1] < 0 else S, 'sea', lm=0)
STAND = ('pine', 'euca', 'leaf', 'stone', 'syc', 'sparse', 'cypress', 'palm')
def stand(g, r, x, z, top, R, kind):
    """a tree looked at from afar: its whole picture (tex.py trees) on two sheets that cross in its trunk"""
    b = high(x, z) - .4; h = top - b; w = h * .75 / 2 * (1. if R is None else min(1.25, max(.55, R / (.44 * h)))); n8, mat = (3, 'stands') if kind in ('syc', 'sparse') else (8, 'stand'); k = STAND.index(kind) if n8 == 8 else 2 if kind == 'sparse' else int(r.random() < .5); a0 = math.atan2(z - min(46, max(-46, z)) * .5, x) + math.pi / 2; r.random(); f = r.random() < .5; u0, u1 = (k + (1 if f else 0)) / n8, (k + (0 if f else 1)) / n8; m = b + h * .45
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
    for n, (x, z, t, R, k) in enumerate(TREES): stand(g, r, x, z, t, R, 'euca' if k == 'pine' and n % 5 in (1, 3) or k == 'leaf' and x > 30 and n % 2 else k)
    for x, z, h in ((-38, 7, 16.6), (-38.5, 20, 16.4), (-37, -14, 13.5), (-42, 33, 15.5)): stand(g, r, x, z, h, None, 'palm')
    for x, z, h in ((-46, -6.5, 15), (-47.5, -11, 15), (-49, -19, 15.5), (-45, -24, 13), (-22, 78, 7), (-23.5, 84, 7), (-21.5, 90, 6), (-24, 96, 7), (-22.5, 102, 6), (-26, 72, 6)): stand(g, r, x, z, h, None, 'cypress')
    for i in range(110):                                                                            # brush and young trees on the slopes, near enough to be seen from the south terrace and over the roofs
        a = r.random() * 6.283; q = 62 + 80 * r.random(); x, z = q * math.sin(a), 20 - q * math.cos(a)
        if (-45 < x < 40 and -100 < z < 66): continue
        b = high(x, z); stand(g, r, x, z, b + 3.2 + 3.6 * r.random(), None, 'leaf' if i % 3 else 'euca')
    for i in range(64):                                                                             # the wood on the hill behind the house, that his pictures from the garden's foot show over its roof (0632, 0633)
        x = -88 + 176 * (i + r.random()) / 64; z = -104 - 46 * r.random(); b = high(x, z); stand(g, r, x, z, b + 8 + 7 * r.random(), None, ('leaf', 'euca', 'leaf', 'pine')[i % 4])
def herbs(g, r):
    """the herb garden a storey lower on the west side, as much of it as the lattices and the south terrace show: a pale walk, clipped rows, small trees"""
    y = -1.52; flat(g, -36, -45, -19.6, 50, y, 'soil', lm=2); flat(g, -28.5, -45, -26.3, 50, y + .02, 'paleslab', lm=2)
    for z in np.arange(-38, 46, 5.6): V.laurel(g, r, -22.4 + r.normal(0, .2), z, 3.0, y=y, n=90)
def build(g):
    r = np.random.default_rng(23); land(g); trees(g, r); herbs(g, r)
