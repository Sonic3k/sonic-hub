"""What grows: clipped hedges and low planting along the building, round bushes on the banks, the sage round the monument, two tall cypresses, the tree in seed on the east side; and on the slopes every bush and tree the survey saw within 270 m of the walks (crowns.json)."""
import os, sys, json, math, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); GV = os.path.join(HERE, '../../getty-villa/data')
def borrow(name):
    """the garden's own tools for leaves and twigs (places/getty-villa/data), under a name of their own"""
    s = importlib.util.spec_from_file_location('gv_' + name, os.path.join(GV, name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V = borrow('plants'); unit = V.unit
from plan import *
from ground import h as high
MASS = (0, 0, 1 / 3, 1); STAND = ('pine', 'euca', 'leaf', 'stone', 'syc', 'sparse', 'cypress', 'palm')
Y = lambda x, z: float(high(x, z))
def bush(g, r, x, z, R, H, y=None, n=None, mat='mass', uv=MASS, tint=None, size=None, loose=0.):
    """a loose round bush: leaf cards on an egg, lying mostly along its skin; its light goes by the egg, not by the card"""
    y = Y(x, z) if y is None else y; c = np.array([x, y + H * .5, z]); E = np.array([R, H * .55, R]); n = n or int(9 + 9 * R); s0 = size or max(.55, min(1.7, .62 * R + .28)); P, N, U, T = [], [], [], []; u0, v0, u1, v1 = uv
    for i in range(n):
        d = unit(r.normal(0, 1, 3)); d[1] = abs(d[1]) if r.random() < .8 else d[1]; q = (.62 + .30 * r.random()) * (1 + loose * abs(r.normal(0, 1))); p = c + d * E * q; t = unit(np.cross(d, r.normal(0, 1, 3))); b = unit(np.cross(d, t)); s = s0 * (.75 + .5 * r.random()); a, e = t * s, b * s; k = len(P); P += [p - a - e, p + a - e, p + a + e, p - a + e]; N += [unit((w - c) / E) for w in P[-4:]]; U += [[u0, v0], [u1, v0], [u1, v1], [u0, v1]]; T += [[k, k + 1, k + 2], [k, k + 2, k + 3]]
    if tint is not None:
        with g.tinted(*np.asarray(tint, float)): g.add(P, N, U, T, mat)
    else: g.add(P, N, U, T, mat)
def stand(g, r, x, z, y, H, kind, w=None, tint=None):
    """a tree looked at from afar: its whole picture on two sheets that cross in its trunk"""
    k = STAND.index(kind); w = w or H * .375; a0 = math.atan2(z + 30, x) + math.pi / 2 + r.normal(0, .15); f = r.random() < .5; u0, u1 = (k + (1 if f else 0)) / 8, (k + (0 if f else 1)) / 8; m = y + H * .45
    for i in (-1, 1):
        a = a0 + i * .52; c, q = math.cos(a) * w, math.sin(a) * w; P = np.array([[x - c, y, z - q], [x + c, y, z + q], [x + c, m, z + q], [x - c, m, z - q], [x + c, y + H, z + q], [x - c, y + H, z - q]]); N = [unit(np.array([(p[0] - x) / w, (p[1] - m) / H * 1.4 + .15, (p[2] - z) / w]) + np.array([-math.cos(a0 - math.pi / 2), 0, -math.sin(a0 - math.pi / 2)]) * .35) for p in P]; A = (P, N, [[u0, 0], [u1, 0], [u1, .45], [u0, .45], [u1, 1], [u0, 1]], [[0, 1, 2], [0, 2, 3], [3, 2, 4], [3, 4, 5]], 'stand')
        if tint is not None:
            with g.tinted(*tint): g.add(*A)
        else: g.add(*A)
def cypress(g, r, x, z, H, R=.62):
    y = Y(x, z); prof = lambda q: R * min(1, q * 7 + .45) * (1 - max(0, q - .12) / .88) ** .92; n, m = 12, 12; P = np.zeros((m + 1, n, 3)); a = np.arange(n) * 2 * math.pi / n
    for j, q in enumerate(np.linspace(0, 1, m + 1)): w = 1 + r.normal(0, .06, n); P[j] = np.stack([x + max(.02, prof(q)) * .92 * w * np.cos(a), np.full(n, y + .15 + q * (H - .15)), z - max(.02, prof(q)) * .92 * w * np.sin(a)], 1)
    P = np.concatenate([P, P[:, :1]], 1); g.net(P, 'cypress', lm=0); 
    for i in range(520):
        q = r.random() ** 1.15; b = r.random() * 6.283; R_ = max(.05, prof(q)); d = np.array([math.cos(b), 0, -math.sin(b)]); p = np.array([x, y + .15 + q * (H - .25), z]) + d * R_ * .95; o = unit(d * .35 + [0, 1, 0]); t = np.cross(o, d); s = .17 * (.8 + .5 * r.random()); V.card(g, p, t * s, o * s * 1.5, 'twig', V.TW['nerium'])
def flame(g, r, x, z, H=7.4, R=3.45):
    """the tree in seed: a broad head with a tuft at its top, under some thousand sprays of paper lanterns, salmon to rose, green leaves between (1591, 1623; its height and width: the survey)"""
    y = Y(x, z); g.tube([(x, y - .1, z), (x + .06, y + 1.2, z), (x, y + 2.2, z)], [.17, .14, .12], 'bark', 9, caps=False)
    for i in range(11): a = i * 2.4; q = .55 + .45 * r.random(); g.tube([(x, y + 1.9 + .1 * (i % 3), z), (x + 1.1 * q * math.cos(a), y + 3.0, z + 1.1 * q * math.sin(a)), (x + 2.6 * q * math.cos(a), y + 4.1 + .8 * r.random(), z + 2.6 * q * math.sin(a))], [.085, .05, .015], 'bark', 5, caps=False)
    for k, (c, E, n) in enumerate(((np.array([x, y + 3.95, z]), np.array([R, 1.95, R]), 900), (np.array([x + .3, y + H - 1.25, z + .1]), np.array([1.45, 1.25, 1.45]), 190))):
        for i in range(n):
            d = unit(r.normal(0, 1, 3)); d[1] = max(d[1], -.62) if k == 0 else d[1]; d = unit(d); q = (.58 + .42 * r.random() ** .55) * (1 + .05 * r.normal(0, 1)); p = c + d * E * q; o = unit(d + [0, .3, 0] + r.normal(0, .35, 3)); s = .43 * (.75 + .5 * r.random()); a = unit(np.cross(o, r.normal(0, 1, 3))); V.card(g, p, a * s * .5, o * s * .5, 'flame' if r.random() < (.80 if q > .74 else .45) else 'twig', (0, 0, .5, 1) if r.random() < .5 else (.5, 0, 1, 1), bend=.12)
def site(g):
    r = np.random.default_rng(31)
    for b in BEDS: V.hedge(g, r, [(b[0] + .3, b[3] - .32), (b[2] - .3, b[3] - .32)], w=.50, h=.52, y=Y((b[0] + b[2]) / 2, b[3]), lm=6, solid=False, step=.8); [bush(g, r, x, (b[1] + b[3]) / 2 - .35 + r.normal(0, .15), .42, .5, n=9, size=.34, tint=(1.0, .82, .62)) for x in np.arange(b[0] + .7, b[2] - .5, .95)]
    for x0, x1 in ((9.8, 28.6), (-30.5, -11.8)): V.hedge(g, r, [(x0, -3.7), (x1, -3.7)], w=.55, h=.62, y=.42, lm=6, solid=False, step=.9); [bush(g, r, x, -2.2 + r.normal(0, .2), .55 + .2 * r.random(), .75 + .35 * r.random(), y=.4, n=12, size=.42) for x in np.arange(x0 + .6, x1 - .3, 1.25)]
    for b_, q, R, H in ((221, 3.95, 1.25, 1.15), (270, 3.75, 1.38, 1.25), (325, 3.95, 1.15, 1.10), (18, 3.9, 1.2, 1.1), (68, 3.9, 1.3, 1.2), (118, 3.9, 1.15, 1.05), (168, 3.95, 1.25, 1.15)):      # seven mounds of sage round the monument (1545; the four behind are guessed after the three in front)
        x, z = polar(b_, q, RING); bush(g, r, x, z, R * .92, H * .95, n=150, size=.27, tint=(1.10, 1.10, .84), loose=.16)
    for x in (6.6, -8.5): cypress(g, r, x, -5.0, 11.0, .95)
    import obs; obs.agave(g, 30.2, 2.42, 12.35, 1.25)                                  # (1583)
    flame(g, r, 39.8, -6.1)
def slopes(g):
    J = json.load(open(os.path.join(HERE, 'crowns.json')))['rows']; r = np.random.default_rng(44); C = np.array([0, 0])
    for x, z, y, H, R in J:
        if 36 < x < 43 and -10 < z < -2 or 14.9 < x < 22 and -80 < z < -25.5 or 21 < x < 31.2 and -60.2 < z < -32.2 or 17 < x < 34 and -21 < z < -10.6 and H < 1.7: continue                                     # (the tree in seed)
        q = r.random(); far = math.hypot(max(0, abs(x + 1) - 34), max(0, max(-172 - z, z - 45)))
        if H < 4.2: t = np.array([.90, .72, .58]) if q < .55 else np.array([.70, .64, .54]) if q < .85 else np.array([1.12, .88, .72]); bush(g, r, x, z, max(.55, R), max(.7, H), y=y - .15, n=int(7 + 5 * R) if far > 60 else int(16 + 12 * R) if far > 22 else int(34 + 40 * R), tint=t * (.80 + .3 * r.random()), size=None if far > 22 else .42)
        elif H < 7.5 and far < 75: g.tube([(x, y - .3, z), (x, y + H * .45, z)], [.13, .08], 'bark', 6, caps=False); bush(g, r, x, z, max(1.0, R * .85), H * .72, y=y + H * .28, n=int(12 + 8 * R) if far > 22 else int(60 + 50 * R), tint=np.array([.62, .52, .46]) * (.8 + .3 * r.random()), size=.62 if far > 22 else .40)
        else: stand(g, r, x, z, y - .3, H + .3, 'pine' if H > 11 and q < .6 else 'euca' if H > 9 and q < .85 else 'leaf', w=max(.30 * H, min(.55 * H, R * 1.15)), tint=np.array([.58, .55, .46]) * (.85 + .3 * r.random()))
