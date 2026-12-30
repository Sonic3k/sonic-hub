"""What stands about: the monument, lamps, railings, the fence and the cones of that day, the canopy, the sundial, the coin telescopes, the boxes for air and light on the roof, the white tower, cars."""
import math, os, json, numpy as np
from kit import nrm
import plan as P
from plan import *
from ground import h, C, drape, R
from obs import bar, cylwall, ringtop, MIR
Y = lambda x, z: float(h(x, z))
def hexa(r0, r1, y0, y1, n=6, a0=0., cut=0., k=1):
    """a many-sided shaft that tapers, each side hollowed by `cut` (share of its half) → rows of points"""
    rows = []
    for t in np.linspace(0, 1, k + 1):
        r, row = r0 + (r1 - r0) * t, []
        for i in range(n):
            a, b = math.radians(a0 + i * 360 / n), math.radians(a0 + (i + 1) * 360 / n); p, q_ = np.array([math.cos(a), -math.sin(a)]) * r, np.array([math.cos(b), -math.sin(b)]) * r; m = (p + q_) / 2 * (1 - cut); rib = .16
            row += [p * 1. , p + (q_ - p) * rib, m + (p - q_) * .18, m + (q_ - p) * .18, q_ + (p - q_) * rib] if cut else [p]
        rows.append([(v[0], y0 + (y1 - y0) * t, v[1]) for v in row])
    return np.array(rows)
def faces(g, W, mat, lm=8):
    n = W.shape[1]
    for a, b in zip(W, W[1:]):
        for i in range(n):
            j = (i + 1) % n
            if np.linalg.norm(a[i] - a[j]) > 1e-4: g.quad(a[i], a[j], b[j], b[i], mat, lm=lm)
def lid(g, row, mat, lm=6):
    c = row.mean(0); n = len(row); V = np.concatenate([[c], row]); g.add(V, np.tile([0, 1., 0], (n + 1, 1)), V[:, [0, 2]], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], mat, V[:, [0, 2]], lm)
def monument(g):
    """the astronomers' column: a stone star in steps, a six-sided foot in folds, six standing figures against the shaft, the shaft hollowed on every side, a ball of rings on its tip. The figures are plain ones"""
    x, z = RING; y = Y(x, z) - .05
    with g.at(x, y, z):
        for k, (ro, ri, y0, y1) in enumerate(((3.55, 2.35, -.1, .28), (3.15, 2.12, .28, .62), (2.75, 1.90, .62, .98))):
            s = np.array([[(ro if i % 2 == 0 else ri) * math.cos(math.radians(30 * i)), 0, -(ro if i % 2 == 0 else ri) * math.sin(math.radians(30 * i))] for i in range(12)]); a, b = s + [0, y0, 0], s + [0, y1, 0]; [g.quad(a[i], a[(i + 1) % 12], b[(i + 1) % 12], b[i], 'stone', lm=8) for i in range(12)]; lid(g, b, 'stone', 8)
        A = hexa(1.72, 1.60, .98, 3.05, cut=.10); faces(g, A, 'stone'); lid(g, A[-1], 'stone'); B = hexa(1.50, 1.48, 3.05, 3.22, cut=.10); faces(g, B, 'stone'); lid(g, B[-1], 'stone')
        S = hexa(1.12, .62, 3.22, 9.75, cut=.24, k=3); faces(g, S, 'stone'); T = hexa(.55, .50, 9.75, 10.30, cut=.22); lid(g, S[-1], 'stone'); faces(g, T, 'stone'); lid(g, T[-1], 'stone')
        for i in range(6):                                                         # six robed figures on round drums
            with g.at(ry=30 + i * 60):
                g.lathe([(.44, 3.22), (.44, 3.50), (.40, 3.52)], 'stone', 16) if 0 else None
                with g.at(1.02, 0, 0):
                    g.lathe([(.43, 3.22), (.43, 3.50), (.35, 3.52), (.33, 3.60), (.30, 4.4), (.31, 4.75), (.34, 5.05), (.35, 5.25), (.27, 5.40), (.11, 5.48), (.10, 5.54)], 'stone', 16, sharp=(1, 2)); g.ball(.03, 5.68, 0, .155, 'stone', 12, 9, sy=1.22)
                    for f in range(5): g.cyl((.27 + .02 * (f % 2), 3.56, (f - 2) * .11), (.26, 4.7, (f - 2) * .10), .035, 'stone', n=6, caps=False)
                    g.tube([(.05, 5.22, -.33), (.24, 4.95, -.30), (.36, 4.92, -.08)], .075, 'stone', 7); g.tube([(.05, 5.22, .33), (.22, 4.92, .31), (.35, 4.84, .06)], .075, 'stone', 7); g.box(.30, 4.80, -.12, .43, 4.98, .10, 'stone', r=.03)
        for rx, rz in ((0, 0), (90, 20), (62, -40), (35, 70)):
            with g.at(0, 10.74, 0, rx=rx, rz=rz): t = np.linspace(0, 2 * math.pi, 25); g.ring([np.stack([r * np.cos(t[:-1]), np.full(24, y_), -r * np.sin(t[:-1])], 1) for r, y_ in ((.40, -.05), (.46, -.05), (.46, .05), (.40, .05), (.40, -.05))], [np.stack([a * np.cos(t[:-1]), np.full(24, b), -a * np.sin(t[:-1])], 1) for a, b in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7), (-.7, -.7))], 'patinad', chart=False)
        g.ball(0, 10.74, 0, .12, 'patinad', 10, 7); g.cyl((0, 10.28, 0), (0, 11.2, 0), .025, 'patinad')
def sundial(g):
    x, z = -1.0, -47.6; y = Y(x, z)
    with g.at(x, y, z):
        A = hexa(.62, .44, 0, .92, n=8); faces(g, A, 'stone', 0); g.lathe([(.50, .92), (.53, .94), (.53, 1.03), (.44, 1.07), (1e-3, 1.10)], 'brass', 12, sharp=(1, 2))
        with g.at(0, 1.10, 0, rx=-34):
            t = np.linspace(0, 2 * math.pi, 41)[:-1]; g.ring([np.stack([r * np.cos(t), .60 + r * np.sin(t) * 0 + yy, -r * np.sin(t)], 1) for r, yy in ((.60, -.05), (.66, -.05), (.66, .05), (.60, .05), (.60, -.05))], [np.stack([a * np.cos(t), np.full(40, b), -a * np.sin(t)], 1) for a, b in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7), (-.7, -.7))], 'dial', chart=False)
        g.cyl((0, 1.05, -.30), (0, 1.72, -.52), .045, 'dial', n=4); g.cyl((0, 1.05, .28), (0, 1.36, .36), .05, 'brass', n=4)
def lamp(g, x, z, s=1.):
    with g.at(x, Y(x, z), z):
        g.lathe([(.30, 0), (.30, .16), (.24, .22), (.22, .42), (.145, .55), (.125, .62), (.095, 2.95), (.13, 3.0), (.13, 3.06), (.08, 3.10)], 'post', 12, sharp=(1, 2, 6, 7, 8)); g.lathe([(.09, 3.10), (.15, 3.18), (.21, 3.34), (.215, 3.46), (.17, 3.62), (.07, 3.72), (.02, 3.82)], 'globe', 14)
def rail(g, pts, y=None, net=True, H=1.07, step=1.9):
    """the walk's railing: brown posts, a round rail, black wire net between them"""
    P_ = [np.array(p, float) for p in pts]
    for a, b in zip(P_, P_[1:]):
        L = float(np.hypot(*(b - a))); n = max(1, int(round(L / step))); d = (b - a) / L
        for i in range(n + 1):
            p = a + (b - a) * i / n; yy = Y(*p) if y is None else y
            if i < n or b is P_[-1]: g.box(p[0] - .03, yy, p[1] - .03, p[0] + .03, yy + H, p[1] + .03, 'rail', lm=0)
            if i < n:
                r = a + (b - a) * (i + 1) / n; y2 = Y(*r) if y is None else y; g.cyl((p[0], yy + H, p[1]), (r[0], y2 + H, r[1]), .035, 'rail', n=7, caps=False); g.add(*bar((p[0], yy + .86, p[1]), (r[0], y2 + .86, r[1]), .012, .016), 'rail'); g.add(*bar((p[0], yy + .10, p[1]), (r[0], y2 + .10, r[1]), .012, .016), 'rail')
                if net: g.quad((p[0], yy + .10, p[1]), (r[0], y2 + .10, r[1]), (r[0], y2 + .86, r[1]), (p[0], yy + .86, p[1]), 'netb', lm=0)
def fence(g, pts, H=1.22, step=3.05):
    """a light chain-link fence on loose feet, put up for that day"""
    P_ = [np.array(p, float) for p in pts]; c = np.concatenate([[0], np.cumsum([np.hypot(*(b - a)) for a, b in zip(P_, P_[1:])])]); at = lambda s: np.array([np.interp(s, c, [p[k] for p in P_]) for k in (0, 1)]); n = int(c[-1] / step)
    for i in range(n):
        p, r = at(i * step), at((i + 1) * step); y0, y1 = Y(*p), Y(*r); g.cyl((p[0], y0, p[1]), (p[0], y0 + H, p[1]), .022, 'metal', n=6, caps=False); g.cyl((p[0], y0 + H, p[1]), (r[0], y1 + H, r[1]), .018, 'metal', n=5, caps=False); g.cyl((p[0], y0 + .06, p[1]), (r[0], y1 + .06, r[1]), .015, 'metal', n=5, caps=False); g.quad((p[0], y0 + .05, p[1]), (r[0], y1 + .05, r[1]), (r[0], y1 + H, r[1]), (p[0], y0 + H, p[1]), 'net', lm=0); d = nrm(r - p); g.box(p[0] - .30 * abs(d[1]) - .03, y0, p[1] - .30 * abs(d[0]) - .03, p[0] + .30 * abs(d[1]) + .03, y0 + .03, p[1] + .30 * abs(d[0]) + .03, 'metal', lm=0)
def cone(g, x, z, mat='orange', H=.72, r=.13):
    with g.at(x, Y(x, z), z): b = r * 1.5; g.box(-b, 0, -b, b, .035, b, mat if mat == 'yellow' else 'black', lm=0); f = lambda y: r * (1 - .82 * (y - .03) / (H - .03)); g.lathe([(f(.03), .03), (f(H * .52), H * .52)], mat, 12); g.lathe([(f(H * .52) + .002, H * .52), (f(H * .68) + .002, H * .68)], 'band' if mat == 'orange' else mat, 12); g.lathe([(f(H * .68), H * .68), (f(H), H), (1e-3, H + .004)], mat, 12)
def canopy(g):
    x0, z0, x1, z1 = -10.6, -52.6, -7.6, -49.6; y = Y(-9, -51); c = (x0 + x1) / 2, (z0 + z1) / 2
    for x in (x0, x1):
        for z in (z0, z1): g.box(x - .02, y, z - .02, x + .02, y + 2.05, z + .02, 'band', lm=0)
    top = (c[0], y + 2.95, c[1]); K = [(x0 - .05, y + 2.10, z1 + .05), (x1 + .05, y + 2.10, z1 + .05), (x1 + .05, y + 2.10, z0 - .05), (x0 - .05, y + 2.10, z0 - .05)]
    for i in range(4):
        a, b = np.array(K[i]), np.array(K[(i + 1) % 4]); n = nrm(np.cross(b - a, np.array(top) - a)); [g.add([a, b, top], [n * s] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], 'canvas') for s in (1, -1)]; d = np.array([0, .24, 0]); g.quad(a - d, b - d, b, a, 'canvas', lm=0, two=True)
    g.box(-10.2, y, -51.0, -8.2, y + .76, -50.2, 'black', lm=0); g.box(-9.9, y + .76, -50.9, -9.2, y + .95, -50.4, 'black', lm=0); g.box(-8.9, y + .76, -50.8, -8.6, y + 1.02, -50.5, 'brown', lm=0)
def scope(g, x, z, y, ry):
    """a coin telescope: a stout post, a yoke, the grey body with its two eyes"""
    with g.at(x, y, z, ry=ry):
        g.lathe([(.17, 0), (.17, .05), (.075, .10), (.065, .95), (.10, 1.0)], 'black', 12); g.box(-.10, 1.0, -.06, .10, 1.10, .06, 'scope', r=.01, lm=0)
        for s in (-1, 1): g.box(s * .17 - .012, 1.06, -.05, s * .17 + .012, 1.36, .05, 'scope', lm=0)
        with g.at(0, 1.34, 0, rx=6): g.cyl((0, 0, -.27), (0, 0, .24), .135, 'scope', r1=.105, n=14); g.cyl((0, .02, -.29), (0, .02, -.27), .10, 'glass', n=14); g.box(-.10, -.05, .22, .10, .09, .32, 'scope', r=.02, lm=0); [g.cyl((s * .045, .03, .32), (s * .045, .03, .36), .028, 'black', n=8) for s in (-1, 1)]
def ventbox(g, x, z, ry):
    """a box on the parapet's inner side: a foot and a cap with round corners, black slats, a bronze lamp behind ribbed glass (1615, 1596, 1607)"""
    r8 = lambda w, d, k: [(w - k + k * math.cos(t), d - k + k * math.sin(t)) for t in np.linspace(0, math.pi / 2, 5)]
    def slab(w, d, k, y0, y1, mat, lm=8): p = r8(w, d, k); o = [(-w, 0)] + [(w, 0)] + p + [(-a, b) for a, b in p[::-1]]; g.extrude(o, y0, y1, mat, lm=lm)
    with g.at(x, ROOF, z, ry=ry):
        slab(.78, .92, .30, 0, .20, 'white'); slab(.60, .74, .10, .20, .92, 'louvre'); slab(.80, .94, .30, .92, 1.10, 'white'); slab(.74, .88, .28, 1.10, 1.17, 'white')
        for k in range(5): slab(.68, .82, .20, .28 + k * .135, .32 + k * .135, 'louvre', 0)
        for s in (-1, 1):
            with g.at(s * .60, 0, .74): g.lathe([(.12, .20), (.12, .30), (.10, .33)], 'lampb', 12); g.lathe([(.095, .33), (.095, .82)], 'lampg', 14); g.lathe([(.12, .82), (.12, .92)], 'lampb', 12)
def roofthings(g):
    zi = ZN + .82; zs = ZS - .80
    for x in (14.3, 21.6): ventbox(g, x, zi, 0)
    ventbox(g, 16.6, zs, 180); g.box(4.2, ROOF, 12.2, 6.6, ROOF + .1, 13.4, 'step', lm=0)
def southscopes(g):
    for x in (19.6, 23.2): scope(g, x, ZS - 1.15, ROOF, 180)
def tower(g):
    """the white round tower on the west plaza"""
    c = (-43.0, -13.0); r = 2.55; y = Y(-41, -10) - .1; cylwall(g, c, r, 0, 360, y, 4.75, 'wall54', 36, lm=8, v0=.1); cylwall(g, c, r + .10, 0, 360, 4.75, 5.30, 'white', 36, lm=8); ringtop(g, c, r - .35, r + .10, 0, 360, 5.30, 'white', 36, lm=8); ringtop(g, c, 0.01, r - .3, 0, 360, 5.0, 'roofing', 36, lm=6, uv=False); ringtop(g, c, r, r + .1, 0, 360, 4.75, 'white', 36, up=False, lm=0); cylwall(g, c, r - .35, 0, 360, 5.0, 5.3, 'white', 36, True, 0)
    with g.at(c[0] + .5, 5.0, c[1] + .3): g.cyl((0, 0, 0), (0, .9, 0), .05, 'band'); g.lathe([(.05, .95), (.35, 1.02), (.55, 1.18)], 'band', 16); g.lathe([(.54, 1.18), (.34, 1.04), (.02, .98)], 'band', 16)
    with g.at(c[0], 0, c[1], ry=-128): g.box(-.55, y, -r - .03, .55, y + 2.2, -r + .1, 'door', lm=0)
def bins(g):
    for x, z, m in ((16.9, -41.2, 'blue'), (17.8, -41.4, 'green'), (-41.6, -36.4, 'blue'), (-40.9, -36.9, 'green'), (31.2, 24.6, 'blue') if 0 else (-24.0, -80.4, 'blue')): y = Y(x, z); g.lathe_at = None; g.box(x - .30, y, z - .30, x + .30, y + 1.02, z + .30, m, r=.05, lm=0); g.box(x - .33, y + 1.02, z - .33, x + .33, y + 1.14, z + .33, m, r=.04, lm=0)
    y = Y(18.1, -36.7); g.cyl((18.1, y, -36.7), (18.1, y + 5.2, -36.7), .07, 'band', n=10); g.box(17.95, y + 4.7, -36.95, 18.25, y + 5.0, -36.55, 'band', lm=0); g.cyl((17.6, y + 5.2, -36.7), (18.6, y + 5.2, -36.7), .03, 'band')
    for x, z in ((4.9, -9.75), (-46.0, -31.5), (-46.0, -27.5)): y = Y(x, z); g.box(x - .22, y, z - .16, x + .22, y + 1.75, z + .16, 'lampg', r=.02, lm=0)                      # pillars with notes on them: left blank
CAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'car.json')
def cars(g):
    if not os.path.exists(CAR): return
    J = json.load(open(CAR)); r = np.random.default_rng(6); COL = ('#d9dbdc', '#22252a', '#8d9399', '#b7bcc0', '#5b1f22', '#2b3f5a', '#e6e6e2', '#4a4d50', '#7d6f5b', '#1c2a22')
    spots = [(-19.6, z, 90) for z in np.arange(-171, -138, 2.75)] + [(-5.4, z, 270) for z in np.arange(-171, -124, 2.75)] + [(-14.4, -90.2, 172)]
    for x, z, a in spots:
        if r.random() < .16: continue
        k = J[int(r.integers(len(J)))]
        with g.at(x + r.normal(0, .12), Y(x, z) - .10, z + r.normal(0, .08), ry=a + r.normal(0, 1.2)):
            for part in k: g.add(part['P'], part['N'], np.zeros((len(part['P']), 2)), part['T'], ('carpaint' if part['mat'] == 'body' else part['mat']) + ('' if part['mat'] != 'body' else COL[int(r.integers(len(COL)))] if 0 else ''), None) if part['mat'] != 'body' else None
            c = COL[int(r.integers(len(COL)))]
            for part in k:
                if part['mat'] == 'body': g.add(part['P'], part['N'], np.zeros((len(part['P']), 2)), part['T'], 'carpaint' + c)
def build(g):
    monument(g); sundial(g); [lamp(g, *p) for p in LAMPS + [(-28.6, -80.) if 0 else (-22.0, -92.), (-22.3, -110.)]]; [cone(g, *p) for p in CONES]; [cone(g, *p, mat='yellow', H=.98, r=.16) for p in ((11.9, -43.1), (11.8, -61.6), (11.7, -30.5))]; canopy(g); bins(g); tower(g); cars(g)
    fence(g, [(-16.95, -76.5), (-16.95, -21.6)] + arc((-21.4, -21.6), 4.45, 90, 180, 8) + arc((-31.2, -22.2), 5.1, 180, 270, 8) + [(-36.5, -30.8), (-37.6, -33.4), (-37.6, -39.8), (-37.0, -41.8), (-18.8, -77.0)])
    rail(g, WEST); rail(g, [(-48.3, -34.6), (-48.3, 19.6), (-37.6, 19.6)])
    for x, z, ry in ((-38.2, -158.6, 80), (-33.2, -149.6, 60), (-30.3, -144.2, 60), (-47.6, -22.0, 90), (-47.6, 4.0, 90)): scope(g, x, z, Y(x, z), ry)
    roofthings(g); southscopes(g)
    with g.at(m=MIR): roofthings(g); southscopes(g)
