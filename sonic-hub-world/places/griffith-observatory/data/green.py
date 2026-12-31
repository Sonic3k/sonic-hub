"""What grows: clipped hedges and low planting along the building, round bushes on the banks, the sage round the monument, two tall cypresses, the tree in seed on the east side; and on the slopes every bush and tree the survey saw within 270 m of the walks (crowns.json)."""
import os, sys, json, math, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); GV = os.path.join(HERE, '../../getty-villa/data')
def borrow(name):
    """the garden's own tools for leaves and twigs (places/getty-villa/data), under a name of their own"""
    s = importlib.util.spec_from_file_location('gv_' + name, os.path.join(GV, name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V = borrow('plants'); unit = V.unit; import wood as W
from plan import *
from ground import h as high
Y = lambda x, z: float(high(x, z))
MID = np.array([-1., -30.])
def plant(g, r, x, z, y, H, kind, w=None, tint=None, n=2, turn=None):
    """a tree or a bush whole (wood.py) on n sheets that cross in its trunk, its foot at y; w: how far out it reaches (m). It takes the light of a round thing: its head from above, its sides from where they look"""
    T, tw, h0, mat = (W.TREES, W.TW, 512, 'stand') if kind in W.TREES else (W.BUSH, W.BW, 256, 'bushes'); x0, w0, q = T[kind]; e = 1.5 / tw; f = r.random() < .5; u0, u1 = x0 / tw + e, (x0 + w0) / tw - e; u0, u1 = (u1, u0) if f else (u0, u1); w = (w / q if w else H) * w0 / h0 / 2
    if turn is None: turn = math.atan2(z - MID[1] * .5, x - MID[0]) + math.pi / 2 + r.normal(0, .15)
    look = np.array([-math.cos(turn - math.pi / 2), 0, -math.sin(turn - math.pi / 2)])          # (towards the walks)
    for i in range(n):
        a = turn + ((i * 2 - 1) * .52 if n == 2 else i * math.pi / 3 if n == 3 else 0.); c, s = math.cos(a) * w, math.sin(a) * w; ys = (0., .5, 1.) if n > 1 else (0., 1.); P = [(x + k * c, y + H * v, z + k * s) for v in ys for k in (-1, 1)]; N = [unit(np.array([k * math.cos(a) * .55, .30 + .75 * v, k * math.sin(a) * .55]) + look * .55) for v in ys for k in (-1, 1)]; A = (P, N, [(u0 if k < 0 else u1, v) for v in ys for k in (-1, 1)], [t for m in range(len(ys) - 1) for t in ([2 * m, 2 * m + 1, 2 * m + 3], [2 * m, 2 * m + 3, 2 * m + 2])], mat)
        if tint is not None:
            with g.tinted(*[float(min(1., q_)) for q_ in tint]): g.add(*A)
        else: g.add(*A)
KIND = dict(mound=('skinf', 'nerium', .17), mound2=('skins', 'nerium', .17), low=('skinf', 'nerium2', .22), sumac=('skinb', 'laurel', .27), sumac2=('skinb', 'laurel', .25))          # its skin, the twigs that stand out of it, how long
def shrub(g, r, x, z, R, H, y=None, kind='mound', tint=(1., 1., 1.)):
    """a bush near the walks, looked at from beside and from the roof: an uneven dome in a skin of leaves, twigs standing out of it all over"""
    y = Y(x, z) if y is None else y; mat, tw, s0 = KIND[kind]; n, m = max(10, int(12 * R ** .5)), 6; b0 = r.random(3) * 6.3; a = np.arange(n) * 2 * math.pi / n; P = np.zeros((m + 1, n, 3)); f = lambda a, q: 1 + .12 * np.sin(2 * a + b0[0]) + .09 * np.sin(3 * a + b0[1] + 3 * q) + .05 * np.sin(5 * a + b0[2] - 4 * q)
    prof = lambda q: ((.90 + .10 * min(1, q / .25)) if q < .35 else max(0., 1 - ((q - .35) / .65) ** 2.1) ** .5, q)
    for j, q in enumerate(np.linspace(0, 1, m + 1)): e, v = prof(q); w = f(a, q) * (1 + r.normal(0, .035, n)); P[j] = np.stack([x + max(.01, e) * R * w * np.cos(a), np.full(n, y - .06) + (v * H + .06) * (.90 + .10 * f(a, q)), z - max(.01, e) * R * w * np.sin(a)], 1)
    P = np.concatenate([P, P[:, :1]], 1); u = np.linspace(0, 2 * math.pi * R, n + 1); v = np.concatenate([[0], np.cumsum([math.hypot((prof(q1)[0] - prof(q0)[0]) * R, (q1 - q0) * H) for q0, q1 in zip(np.linspace(0, 1, m + 1), np.linspace(0, 1, m + 1)[1:])])]); t = np.array(tint, float) * (.86 + .28 * r.random())
    with g.tinted(*[float(min(1., q)) for q in t]):
        g.net(P, mat, lm=0, uv=np.stack(np.meshgrid(u + r.random(), v + r.random()), 2))
    with g.tinted(*[float(min(1., q)) for q in t * [.42, .42, .50]]):                              # (what stands out is lit from both sides, and lifted in the bake)
        for i in range(int(42 * (R * R + .9 * R * H) / (s0 / .2))):
            q = r.random() ** .75; a_ = r.random() * 6.283; e, v_ = prof(q); w = float(f(a_, q)); o = np.array([math.cos(a_), 0, -math.sin(a_)]); nn = unit(o * max(.12, 1 - q ** 2.2) + [0, .12 + q ** 1.6 * 1.3, 0]); c = np.array([x, y + v_ * H * (.90 + .10 * w), z]) + o * e * R * w; d = unit(nn + [0, .35, 0] + r.normal(0, .30, 3)); s = s0 * (.75 + .5 * r.random()); k = unit(np.cross(d, r.normal(0, 1, 3))); V.card(g, c + d * s * .22, k * s * .5, d * s * .5, 'twig', V.TW[tw], bend=.12, out=nn)
def cypress(g, r, x, z, H, R=1.42):
    """like a flame, on three sheets (1596)"""
    y = Y(x, z); w = R / .13 * .15
    for i in range(3):
        a = .35 + i * math.pi / 3; c, s = math.cos(a) * w, math.sin(a) * w; ys = (0., .33, .66, 1.); P = [(x + k * c, y - .1 + H * v, z + k * s) for v in ys for k in (-1, 1)]; N = [unit([k * math.cos(a), .45, k * math.sin(a)]) for v in ys for k in (-1, 1)]; g.add(P, N, [(.5 + .5 * k, v) for v in ys for k in (-1, 1)], [t for m in range(3) for t in ([2 * m, 2 * m + 1, 2 * m + 3], [2 * m, 2 * m + 3, 2 * m + 2])], 'spire')
def flame(g, r, x, z, H=7.4, R=3.45):
    """the tree in seed: a broad head with a tuft at its top, under some thousand sprays of paper lanterns, salmon to rose, green leaves between (1591, 1623; its height and width: the survey)"""
    y = Y(x, z); g.tube([(x, y - .1, z), (x + .06, y + 1.2, z), (x, y + 2.2, z)], [.17, .14, .12], 'bark', 9, caps=False)
    for i in range(11): a = i * 2.4; q = .55 + .45 * r.random(); g.tube([(x, y + 1.9 + .1 * (i % 3), z), (x + 1.1 * q * math.cos(a), y + 3.0, z + 1.1 * q * math.sin(a)), (x + 2.6 * q * math.cos(a), y + 4.1 + .8 * r.random(), z + 2.6 * q * math.sin(a))], [.085, .05, .015], 'bark', 5, caps=False)
    for k, (c, E, n) in enumerate(((np.array([x, y + 3.95, z]), np.array([R, 1.95, R]), 1700), (np.array([x + .3, y + H - 1.25, z + .1]), np.array([1.45, 1.25, 1.45]), 360))):
        for i in range(n):
            d = unit(r.normal(0, 1, 3)); d[1] = max(d[1], -.62) if k == 0 else d[1]; d = unit(d); q = (.58 + .42 * r.random() ** .55) * (1 + .05 * r.normal(0, 1)); p = c + d * E * q; o = unit(d + [0, .3, 0] + r.normal(0, .35, 3)); s = .31 * (.75 + .5 * r.random()); a = unit(np.cross(o, r.normal(0, 1, 3))); V.card(g, p, a * s * .5, o * s * .5, *(('flame', (0, 0, .5, 1) if r.random() < .5 else (.5, 0, 1, 1)) if r.random() < (.80 if q > .74 else .45) else ('twig', V.TW['laurel'])), bend=.12)
def site(g):
    r = np.random.default_rng(31)
    for b in BEDS: V.hedge(g, r, [(b[0] + .3, b[3] - .32), (b[2] - .3, b[3] - .32)], w=.50, h=.52, y=Y((b[0] + b[2]) / 2, b[3]), lm=6, solid=False, step=.8); [shrub(g, r, x, (b[1] + b[3]) / 2 - .35 + r.normal(0, .15), .55, .55, kind=('mound', 'mound2')[int(r.random() * 2)], tint=(1.1, 1.0, .9)) for x in np.arange(b[0] + .7, b[2] - .5, .95)]
    for x0, x1 in ((9.8, 28.6), (-30.5, -11.8)): V.hedge(g, r, [(x0, -3.7), (x1, -3.7)], w=.55, h=.62, y=.42, lm=6, solid=False, step=.9); [shrub(g, r, x, -2.2 + r.normal(0, .2), .70 + .2 * r.random(), .80 + .35 * r.random(), y=.4, kind=('sumac', 'mound')[int(r.random() * 2)]) for x in np.arange(x0 + .6, x1 - .3, 1.25)]
    for b_, q, R, H in ((221, 3.95, 1.25, 1.15), (270, 3.75, 1.38, 1.25), (325, 3.95, 1.15, 1.10), (18, 3.9, 1.2, 1.1), (68, 3.9, 1.3, 1.2), (118, 3.9, 1.15, 1.05), (168, 3.95, 1.25, 1.15)):      # seven mounds of sage round the monument (1545; the four behind are guessed after the three in front)
        x, z = polar(b_, q, RING); shrub(g, r, x, z, R * 1.04, H * 1.02, kind='mound2')
    for x in (6.6, -8.5): cypress(g, r, x, -5.0, 11.4)
    import obs; obs.agave(g, 30.2, 2.42, 12.35, 1.25)                                  # (1583)
    flame(g, r, 39.8, -6.1)
def slopes(g):
    J = json.load(open(os.path.join(HERE, 'crowns.json'))); r = np.random.default_rng(44)
    for x, z, y, H, R in J['rows']:
        if 36 < x < 43 and -10 < z < -2 or 14.9 < x < 22 and -80 < z < -25.5 or 21 < x < 31.2 and -60.2 < z < -32.2 or 17 < x < 34 and -21 < z < -10.6 and H < 1.7: continue                                     # (the tree in seed)
        q = r.random(); far = math.hypot(max(0, abs(x + 1) - 34), max(0, max(-172 - z, z - 45))); t = (.80 + .25 * r.random()) * np.array([.49, .51, .78 + .06 * r.random()]); n = 3 if far < 25 else 2
        if H < 4.2: k = ('sumac', 'sumac2')[int(r.random() * 2)] if q < .46 else ('sage', 'sage2')[int(r.random() * 2)] if q < .82 else 'dry'; plant(g, r, x, z, y - .15, max(.8, H * 1.08 + .1), k, w=max(.60, R * 1.12, H * .52), tint=t if k[:2] == 'su' else t * [1.22, 1.20, 1.04], n=n)
        elif 19 < x < 31 and -60 < z < -28: plant(g, r, x, z, y - .2, H + .3, 'oak' if q < .6 else 'sumac', w=max(.34 * H, R * 1.05), tint=t * [.66, .70, .62], n=3)          # (dark and close of leaf beside the roof of sun panels: 1593)
        elif H < 7.5: plant(g, r, x, z, y - .2, H + .3, 'oak' if q < .45 else 'oak2' if q < .85 else 'sumac', w=max(.34 * H, R * 1.10), tint=t, n=n)
        else: k = 'spread' if H > 8 and (R > .24 * H or q < .22) else ('cone', 'cone2', 'pine')[int(r.random() * 3)] if q < .74 else 'gum' if H > 11 and q < .80 else ('oak', 'oak2')[int(r.random() * 2)]; plant(g, r, x, z, y - .3, H + .3, k, w=min(.46 * H, max(.20 * H, R * 1.2)), tint=t, n=n)
    for x, z, y, H, R in J['far']:                                                                  # (the tall ones further off: a sheet each, that looks at the walks)
        q = r.random(); k = 'spread' if H > 8 and (R > .24 * H or q < .25) else 'oak' if q < .5 else 'oak2' if q < .70 else 'gum' if q < .76 else ('cone', 'cone2')[int(r.random() * 2)]; d = math.hypot(x - MID[0], z - MID[1]); a = min(.42, d / 2600); t = np.array([.49, .52, .84]) * (.80 + .25 * r.random()); plant(g, r, x, z, y - .4, H + .4, k, w=max(.26 * H, R * 1.15), tint=t, n=1)
    far_cars(g)
    for i in range(34):                                                                             # (what the fire of 2007 left on the ridge to the north, against the sky: 1593, 1601)
        x = -190 + 420 * (i + .8 * r.random()) / 34; z0 = -620; H = 5 + 5 * r.random(); ridge = max(((float(high_net(x, z)), z) for z in np.arange(-900, -330, 15.)), key=lambda q: math.atan2(q[0] - 9, math.hypot(x + 20, q[1]))); plant(g, r, x, ridge[1], ridge[0] - .4, H, 'bare', tint=(.62, .58, .55), n=1)
PAINT = ('#d9dbdc', '#22252a', '#8d9399', '#b7bcc0', '#5b1f22', '#2b3f5a', '#e6e6e2', '#4a4d50', '#7d6f5b', '#1c2a22', '#a01f26', '#e4e4e0', '#c9cccd', '#1d2023')
def far_cars(g):
    """the car park to the north, full that Saturday noon (1593, 1601): its three double rows where the laser of 2016 saw cars stand; which stall had what: guessed"""
    r = np.random.default_rng(9); a = -.24; u = np.array([1, 0, a]) / math.hypot(1, a); v = np.array([-u[2], 0, u[0]]); LOT = [(-15.5, -277), (4, -275.5), (28.5, -270), (40, -259), (37.5, -245), (28.5, -227), (19, -218.5), (9, -214), (-12, -213)]
    from shapely.geometry import Polygon, Point; L = Polygon(LOT); q = lambda P, m: g.quad(*P, m, lm=0, two=True)
    for o in (-263.5, -256.5, -244.5, -238., -224.5, -218.5):
        for i in range(24):
            c = np.array([0, 0, o]) + u * (-16 + 2.7 * i)
            if not L.contains(Point(c[0], c[2])) or r.random() < .07: continue
            y = high_net(c[0], c[2]) + .12; c = np.array([c[0], y, c[2]]) + v * r.normal(0, .15); k = 1 + .08 * r.normal(0, 1); l, w, h, H = 2.25 * k, .88, .82 * k, (1.42 + .35 * (r.random() < .4)) * k; s = 1 if r.random() < .5 else -1; f = lambda along, side, up: c + v * along * s + u * side + [0, up, 0]
            with g.tinted(PAINT[int(r.integers(len(PAINT)))]):
                A = [f(-l, -w, .28), f(l, -w, .28), f(l, w, .28), f(-l, w, .28)]; B = [f(-l * .98, -w, h), f(l * .97, -w, h * .86), f(l * .97, w, h * .86), f(-l * .98, w, h)]; [q((A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]), 'carpaint') for j in range(4)]; q(B, 'carpaint'); T = [f(-l * .62, -w * .80, H), f(l * .22, -w * .80, H), f(l * .22, w * .80, H), f(-l * .62, w * .80, H)]; q(T, 'carpaint')
            D = [f(-l * .86, -w * .97, h * .98), f(l * .55, -w * .97, h * .90), f(l * .55, w * .97, h * .90), f(-l * .86, w * .97, h * .98)]; [q((D[j], D[(j + 1) % 4], T[(j + 1) % 4], T[j]), 'carglass') for j in range(4)]
def high_net(x, z):
    """the land's height far off: of the net's corners the nearest (hills.npz)"""
    global NETT
    if NETT is None: from scipy.spatial import cKDTree; P_ = np.load(os.path.join(HERE, 'hills.npz'))['P'] / 100.; NETT = (cKDTree(P_[:, [0, 2]]), P_[:, 1])
    return NETT[1][NETT[0].query([x, z])[1]]
NETT = None
