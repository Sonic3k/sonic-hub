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
def tree(g, r, x, z, top, R, kind, n=90, size=1.5, low=None):
    """a tree far off: a trunk, a few heads of leaves on it"""
    b = high(x, z); low = low if low is not None else b + (top - b) * (.42 if kind != 'pine' else .34); g.tube([[x, b - .5, z], [x + r.normal(0, .3), (b + low) / 2, z], [x + r.normal(0, .4), low + (top - low) * .6, z + r.normal(0, .3)]], [.20 + R * .055, .15 + R * .04, .06], 'barkd' if kind != 'syc' else 'bark', n=6, caps=False); k = 5 if kind == 'pine' else 4
    for i in range(k):
        t = (i + .5) / k; a = r.random() * 6.283; q = R * (.50 if i < k - 1 else .15) * (.6 + .6 * r.random()); w = R * (.62 if kind != 'pine' else .52) * (1.05 - .42 * abs(t - .4)); c = (x + q * math.cos(a), low + (top - low) * (.18 + .70 * t), z + q * math.sin(a)); V.crown(g, r, c, (w, (top - low) * .24, w), int(n * 1.5) // k, size * (.72 + .045 * R), CELL[kind], 'mass', low=-.8, hollow=.40, up=.1); g.tube([[x, low + (top - low) * t * .5, z], c], [.06 + R * .012, .03], 'barkd', n=4, caps=False)
def cypress(g, r, x, z, h, R=.75):
    b = high(x, z); [V.crown(g, r, (x, b + h * (.12 + .84 * t), z), (R * (1.05 - t) ** .6, h * .10, R * (1.05 - t) ** .6), 12, .95, CELL['pine'], 'mass', low=-1, hollow=.3, up=1.2) for t in np.linspace(0, 1, 8)]
def canary(g, r, x, z, h, L_=4.0):
    b = high(x, z); V.palm(g, r, x, z, h, .42, 56, L_, y=b)
TREES = [  # x, z, its top over the garden's paths, how wide, what kind (heights by 0578, 0594, 0595: how far each stands up over the roofs)
 (-27.5, -53, 15.6, 7.2, 'stone'), (28, -53, 14.5, 7.0, 'stone'),
 (41, -38, 19, 5, 'pine'), (47, -30, 25, 5, 'pine'), (43, -20, 20, 5, 'leaf'), (52, -14, 27, 5.5, 'pine'), (45, -6, 24, 4.6, 'pine'), (56, 0, 30, 6, 'pine'), (47, 7, 24, 5, 'leaf'), (55, 14, 31, 6, 'pine'), (44, 18, 26, 4.6, 'pine'), (50, 27, 29, 5.5, 'pine'), (58, 32, 30, 6, 'pine'), (43, 34, 21, 5, 'leaf'), (48, 42, 28, 5, 'pine'), (62, -28, 30, 6, 'pine'), (66, -8, 33, 7, 'pine'), (68, 16, 31, 6.5, 'leaf'), (60, 48, 28, 5.5, 'leaf'), (45, 54, 22, 5, 'pine'), (38, 62, 20, 4.8, 'leaf'), (74, -42, 30, 7, 'pine'), (54, -48, 22, 5.5, 'leaf'), (62, -62, 26, 6, 'pine'), (50, 66, 26, 6, 'leaf'), (64, 72, 27, 7, 'leaf'),
 (-47, 11, 28, 3.8, 'pine'), (-51, -2, 17.5, 6.2, 'stone'), (-46, 20, 13, 5.5, 'leaf'), (-52, 28, 15, 5, 'leaf'), (-44, 30, 11.5, 5, 'leaf'), (-57, -44, 17, 7, 'leaf'), (-66, -28, 22, 7, 'pine'), (-62, 6, 20, 6, 'pine'), (-70, 14, 23, 7, 'leaf'), (-42, 42, 10, 5, 'leaf'), (-60, 36, 17, 6, 'pine'), (-47, -58, 17, 6, 'pine'), (-72, -52, 26, 8, 'leaf'),
 (-6, 74, 7.5, 7, 'syc'), (5, 78, 10, 7, 'syc'), (-9, 86, 10, 7, 'syc'), (7, 90, 12.5, 7.5, 'syc'), (17, 80, 11.5, 6.5, 'syc'), (24, 88, 13.5, 6.5, 'syc'), (0, 98, 12, 7, 'syc'), (-2, 82, 19.5, 5, 'sparse'), (34, 74, 15, 6, 'leaf'), (30, 100, 16, 7, 'leaf'), (18, 108, 15, 7, 'leaf'), (40, 88, 20, 6, 'pine'), (2, 118, 14, 7, 'pine'), (-24, 66, 3.5, 5, 'leaf'), (-36, 80, 8, 7, 'leaf'), (-40, 98, 9, 7, 'leaf'), (-32, 110, 7, 6, 'leaf'), (-52, 88, 13, 7, 'pine'), (-20, 122, 8, 6, 'leaf'), (50, 104, 19, 7, 'pine'), (-60, 70, 15, 6, 'pine'), (28, 122, 16, 8, 'pine')]
def trees(g, r):
    for x, z, t, R, k in TREES:
        if k == 'stone': b = high(x, z); g.tube([[x, b, z], [x + .4, b + 3, z], [x + .2, t - 3.2, z + .3]], [.5, .42, .30], 'barkd', n=8, caps=False); V.crown(g, r, (x, t - 4.0, z), (R, 4.1, R), 260, 2.3, CELL['pine'], 'mass', low=-.55, hollow=.62, up=.5)
        elif k == 'sparse': b = high(x, z); g.tube([[x, b, z], [x + .3, 2, z], [x - .2, 11, z], [x + .3, 18.5, z]], [.42, .32, .20, .05], 'bark', n=7, caps=False); [(lambda a, y, q: (g.tube([[x, y, z], [x + q * .6 * math.cos(a), y + 1.4, z + q * .6 * math.sin(a)], [x + q * math.cos(a), y + 2.6, z + q * math.sin(a)]], [.11, .07, .02], 'bark', n=5, caps=False), V.crown(g, r, (x + q * .9 * math.cos(a), y + 2.2, z + q * .9 * math.sin(a)), (1.4, 1.1, 1.4), 9, 1.2, CELL['syc'], 'mass', hollow=.3)))(r.random() * 6.283, y, 5.0 - .22 * y) for y in np.linspace(3, 16.5, 16)]
        else: tree(g, r, x, z, t, R, k, 100 if k != 'syc' else 130)
    for x, z, h in ((-38, 7, 14.6), (-38.5, 20, 14.4), (-37, -14, 11.5), (-42, 33, 13.5)): canary(g, r, x, z, h - high(x, z))
    for x, z, h in ((-46, -6.5, 15), (-47.5, -11, 15), (-49, -19, 15.5), (-45, -24, 13), (-22, 78, 7), (-23.5, 84, 7), (-21.5, 90, 6), (-24, 96, 7), (-22.5, 102, 6), (-26, 72, 6)): cypress(g, r, x, z, h - (high(x, z) if h > 9 else 0))
    for i in range(70):                                                                             # brush on the slopes, near enough to be seen from the south terrace
        a = r.random() * 6.283; q = 62 + 70 * r.random(); x, z = q * math.sin(a), 20 - q * math.cos(a)
        if (-45 < x < 40 and -100 < z < 66): continue
        b = high(x, z); V.crown(g, r, (x, b + 1.6, z), (2.6 + 2 * r.random(), 2.2, 2.6 + 2 * r.random()), 14, 2.0, CELL['leaf'], 'mass', low=-.3, hollow=.4)
def herbs(g, r):
    """the herb garden a storey lower on the west side, as much of it as the lattices and the south terrace show: a pale walk, clipped rows, small trees"""
    y = -1.52; flat(g, -36, -45, -19.6, 50, y, 'soil', lm=2); flat(g, -28.5, -45, -26.3, 50, y + .02, 'paleslab', lm=2)
    for z in np.arange(-38, 46, 5.6): V.laurel(g, r, -22.4 + r.normal(0, .2), z, 3.0, y=y, n=90)
def build(g):
    r = np.random.default_rng(23); land(g); trees(g, r); herbs(g, r)
