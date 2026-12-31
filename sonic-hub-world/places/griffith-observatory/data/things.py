"""What stands about: the monument, lamps, railings, the fence and the cones of that day, the canopy, the sundial, the coin telescopes, the boxes for air and light on the roof, the white tower, cars."""
import math, os, json, numpy as np
from kit import nrm
import plan as P
from plan import *
from ground import h, hy, C, drape, R
from obs import bar, cylwall, ringtop, MIR
Y = hy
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
            if i < n or b is P_[-1]: g.box(p[0] - .042, yy, p[1] - .042, p[0] + .042, yy + H, p[1] + .042, 'rail', lm=0)
            if i < n:
                r = a + (b - a) * (i + 1) / n; y2 = Y(*r) if y is None else y; g.cyl((p[0], yy + H, p[1]), (r[0], y2 + H, r[1]), .045, 'rail', n=8, caps=False); g.add(*bar((p[0], yy + .80, p[1]), (r[0], y2 + .80, r[1]), .016, .016), 'rail'); g.add(*bar((p[0], yy + .12, p[1]), (r[0], y2 + .12, r[1]), .016, .016), 'rail')
                if net: g.quad((p[0], yy + .12, p[1]), (r[0], y2 + .12, r[1]), (r[0], y2 + .80, r[1]), (p[0], yy + .80, p[1]), 'netb', lm=0)                      # (1533: a round rail on posts, the nets in frames of their own a hand below it)
def fence(g, pts, H=1.80, step=1.83):
    """a light chain-link fence on loose feet, put up for that day"""
    P_ = [np.array(p, float) for p in pts]; c = np.concatenate([[0], np.cumsum([np.hypot(*(b - a)) for a, b in zip(P_, P_[1:])])]); at = lambda s: np.array([np.interp(s, c, [p[k] for p in P_]) for k in (0, 1)]); n = int(c[-1] / step)
    for i in range(n):
        p, r = at(i * step), at((i + 1) * step); y0, y1 = Y(*p), Y(*r); g.cyl((p[0], y0, p[1]), (p[0], y0 + H, p[1]), .022, 'metal', n=6, caps=False); g.cyl((p[0], y0 + H, p[1]), (r[0], y1 + H, r[1]), .018, 'metal', n=5, caps=False); g.cyl((p[0], y0 + .06, p[1]), (r[0], y1 + .06, r[1]), .015, 'metal', n=5, caps=False); g.quad((p[0], y0 + .05, p[1]), (r[0], y1 + .05, r[1]), (r[0], y1 + H, r[1]), (p[0], y0 + H, p[1]), 'net', lm=0); d = nrm(r - p); g.box(p[0] - .30 * abs(d[1]) - .03, y0, p[1] - .30 * abs(d[0]) - .03, p[0] + .30 * abs(d[1]) + .03, y0 + .03, p[1] + .30 * abs(d[0]) + .03, 'metal', lm=0)
def cone(g, x, z, mat='orange', H=.72, r=.13):
    with g.at(x, Y(x, z), z): b = r * 1.5; g.box(-b, 0, -b, b, .035, b, mat if mat == 'yellow' else 'black', lm=0); f = lambda y: r * (1 - .82 * (y - .03) / (H - .03)); g.lathe([(f(.03), .03), (f(H * .52), H * .52)], mat, 12); g.lathe([(f(H * .52) + .002, H * .52), (f(H * .68) + .002, H * .68)], 'band' if mat == 'orange' else mat, 12); g.lathe([(f(H * .68), H * .68), (f(H), H), (1e-3, H + .004)], mat, 12)
def canopy(g):
    x0, z0, x1, z1 = -10.6, -52.6, -7.6, -49.6; y = Y(-9, -51); c = (x0 + x1) / 2, (z0 + z1) / 2
    for x in (x0, x1):
        for z in (z0, z1): g.box(x - .02, y, z - .02, x + .02, y + 2.05, z + .02, 'tentp', lm=0)
    top = (c[0], y + 2.95, c[1]); K = [(x0 - .05, y + 2.10, z1 + .05), (x1 + .05, y + 2.10, z1 + .05), (x1 + .05, y + 2.10, z0 - .05), (x0 - .05, y + 2.10, z0 - .05)]
    for i in range(4):
        a, b = np.array(K[i]), np.array(K[(i + 1) % 4]); n = nrm(np.cross(b - a, np.array(top) - a)); [g.add([a, b, top], [n * s] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], 'tent') for s in (1, -1)]; d = np.array([0, .24, 0]); g.quad(a - d, b - d, b, a, 'tent', lm=0, two=True)
    g.box(-10.2, y, -51.0, -8.2, y + .76, -50.2, 'tentk', lm=0); g.box(-9.9, y + .76, -50.9, -9.2, y + .95, -50.4, 'tentk', lm=0); g.box(-8.9, y + .76, -50.8, -8.6, y + 1.02, -50.5, 'tentb', lm=0)
def scope(g, x, z, y, ry):
    """a coin telescope: a stout post, a yoke, the grey body with its two eyes"""
    with g.at(x, y, z, ry=ry):
        g.lathe([(.36, 0), (.36, .05), (.33, .09), (.20, .13), (.17, .19), (.105, .22), (.105, 1.24)], 'black', 20); g.box(-.095, .74, .10, .095, 1.08, .112, 'band', lm=0)
        g.lathe([(.12, 1.22), (.19, 1.28), (.19, 1.42), (.13, 1.48), (.001, 1.48)], 'black', 8, sharp=(1, 2, 3))
        g.lathe([(.36, .40), (.44, .40), (.44, .43), (.36, .43), (.36, .40)], 'scope', 28, sharp=(1, 2, 3)); [g.cyl((.40 * math.cos(t), 0, .40 * math.sin(t)), (.40 * math.cos(t), .41, .40 * math.sin(t)), .022, 'scope', n=8) for t in (.5, 2.6, 4.7)]          # the steel ring about its foot
        for s in (-1, 1): g.box(s * .115 - .016, 1.44, -.035, s * .115 + .016, 1.74, .035, 'scope', r=.008, lm=0); g.cyl((s * .095, 1.71, 0), (s * .15, 1.71, 0), .04, 'scope', n=12)
        with g.at(0, 1.72, 0, rx=-3): tube(g, [(.045, .055, .33), (.075, .075, .31), (.085, .08, .10), (.095, .088, -.10), (.105, .095, -.40), (.098, .088, -.42)]); [g.cyl((s * .036, .01, .33), (s * .036, .01, .37), .026, 'black', n=10) for s in (-1, 1)]; g.box(-.075, -.055, -.405, .075, .055, -.40, 'glass', lm=0)
def tube(g, S, mat='scope', n=18):
    """a body of flattened rings along z: (half width, half height, z)"""
    t = np.arange(n + 1) * 2 * math.pi / n; g.net(np.stack([np.stack([a * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .8, b * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .8, np.full(n + 1, z)], 1) for a, b, z in S]), mat, lm=0, two=True)
def lowscope(g, x0, x1, z, y):
    """the one for who sits: the viewer on a black beam between two posts, room for the knees under it (1616)"""
    xm = x0 + (x1 - x0) * .45
    for x in (x0 + .06, x1 - .06): g.box(x - .055, y, z - .055, x + .055, y + .76, z + .055, 'black', lm=0)
    g.box(x0, y + .68, z - .07, x1, y + .77, z + .07, 'black', r=.012, lm=0); g.box(x1 - .34, y + .77, z - .06, x1 - .05, y + .775, z + .06, 'scope', lm=0); g.cyl((x1, y + .56, z), (x1 + .09, y + .56, z), .035, 'scope', n=10)
    with g.at(xm, y + .77, z, ry=160):
        g.lathe([(.13, 0), (.16, .06), (.16, .16), (.11, .23), (.001, .23)], 'black', 8, sharp=(1, 2, 3))
        for s in (-1, 1): g.tube([(s * .07, .20, 0), (s * .15, .24, 0), (s * .175, .34, 0), (s * .175, .44, 0)], .02, 'scope', 7); g.cyl((s * .12, .42, 0), (s * .21, .42, 0), .038, 'scope', n=12)
        with g.at(0, .42, 0, rx=-24): tube(g, [(.05, .05, .27), (.10, .10, .23), (.135, .125, .08), (.125, .115, -.12), (.10, .09, -.25), (.05, .05, -.29)]); g.cyl((0, .03, .26), (0, .03, .285), .055, 'black', n=14)
def ventbox(g, x, z, ry):
    """a box for air against the parapet's inner side: a round-cornered step, black slats that turn its corners, a lamp of ribbed glass in a green copper frame in the middle of its front, a cap in two tiers (1596, 1607, 1609, 1615, 1616)"""
    r8 = lambda w, d, k: [(w - k + k * math.cos(t), d - k + k * math.sin(t)) for t in np.linspace(0, math.pi / 2, 6)]
    def slab(w, d, k, y0, y1, mat, lm=8, side=None): p = r8(w, d, k); o = [(-w, 0)] + [(w, 0)] + p + [(-a, b) for a, b in p[::-1]]; g.extrude(o, y0, y1, mat, lm=lm, side=side)
    with g.at(x, ROOF, z, ry=ry):
        slab(.94, .62, .26, 0, .20, 'white'); slab(.60, .24, .06, .20, .70, 'louvre', 0); slab(.80, .42, .17, .68, .82, 'cope', side='white'); slab(.69, .31, .10, .82, .91, 'cope', side='white')
        for k in range(4): slab(.68, .34, .12, .235 + k * .115, .275 + k * .115, 'louvre', 0); slab(.71, .37, .12, .222 + k * .115, .236 + k * .115, 'louvred', 0)
        g.box(-.16, .20, .20, .16, .69, .375, 'lampb', r=.01, lm=0)
        for s_ in (-1, 1):
            for y in (.235, .655): g.cyl((s_ * .135, y, .375), (s_ * .135, y, .388), .012, 'lampb', n=8)
        with g.at(0, 0, .385):                                                        # (a jar of ribbed glass as broad as a hand and a half, its shoulders round, a dark copper foot and hood: 1596, 1617)
            rows = [(.112, .262), (.122, .285), (.122, .50), (.110, .535), (.085, .56)]
            for i in range(28):
                t = np.array([i, i + .55, i + 1]) * 2 * math.pi / 28
                for j, (m_, k_) in enumerate((('jar', 1.0), ('jard', .95))): u = t[j:j + 2]; g.ring([[(r * k_ * math.cos(a), y, r * k_ * math.sin(a)) for a in u] for r, y in rows], [[(math.cos(a), .1, math.sin(a)) for a in u] for _ in rows], m_, closed=False, chart=False, flip=True)
            g.lathe([(.10, .205), (.128, .222), (.130, .262), (.112, .268)], 'lampb', 18); g.lathe([(.098, .548), (.122, .556), (.118, .60), (.075, .645), (.001, .655)], 'lampb', 18)
def roofthings(g):
    zi = ZN + PT - .05; zs = ZS - PT + .05
    for x in (11.7, 18.1): ventbox(g, x, zi, 0)                                       # (1596 has one, the survey both)
    for x in (15.2, 21.6): ventbox(g, x, zs, 180)                                     # (1615, 1616)
    g.box(4.2, ROOF, 12.2, 6.6, ROOF + .1, 13.4, 'step', lm=0)
def southscopes(g):
    scope(g, 12.65, 10.57, ROOF, 222); lowscope(g, 10.5, 11.95, 10.80, ROOF); lowscope(g, 18.0, 19.45, 10.80, ROOF)
def tower(g):
    """the white round tower on the west plaza"""
    c = (-42.02, -14.25); r = 2.45; y = Y(-41, -10) - .1; cylwall(g, c, r, 0, 360, y, 4.75, 'wall54', 36, lm=8, v0=.1); cylwall(g, c, r + .10, 0, 360, 4.75, 5.30, 'white', 36, lm=8); ringtop(g, c, r - .35, r + .10, 0, 360, 5.30, 'white', 36, lm=8); ringtop(g, c, 0.01, r - .3, 0, 360, 5.0, 'roofing', 36, lm=6, uv=False); ringtop(g, c, r, r + .1, 0, 360, 4.75, 'white', 36, up=False, lm=0); cylwall(g, c, r - .35, 0, 360, 5.0, 5.3, 'white', 36, True, 0)
    with g.at(c[0] + .2, 5.0, c[1] + .4, ry=160, rx=0):                                             # the dish on its stand: it looks south and up (1599, 1609)
        g.box(-.35, 0, -.35, .35, .10, .35, 'lampg', lm=0); g.cyl((0, .1, 0), (0, .62, 0), .07, 'black', n=10); g.box(-.55, .02, .2, -.25, .30, .6, 'lampg', r=.02, lm=0)
        None
    with g.at(c[0] + .45, 5.0, c[1] + .75, ry=-150):                                                # (its face to the south-south-east, nearly upright: 1599, 1609)
        g.tube([(.10, .20, .16), (.06, .34, .15), (.0, .52, .12), (0, .74, .10)], .022, 'metal', 8); g.box(-.30, 0, .0, .10, .20, .20, 'lampg', lm=0); g.box(-.05, 0, .30, .35, .20, .50, 'lampg', lm=0)
        with g.at(0, .84, .02, rx=-66):
            with g.at(m=np.diag([1.08, 1., .96, 1.])): g.lathe([(.03, -.035), (.16, -.012), (.262, .028), (.270, .032)], 'band', 28); g.lathe([(.266, .036), (.16, .0), (.02, -.02)], 'dishf', 28)
            g.cyl((0, -.02, .24), (0, .30, .20), .013, 'metal', n=6); g.box(-.035, .27, .13, .035, .33, .24, 'band', r=.008, lm=0)
    with g.at(c[0], 0, c[1]): None
    with g.at(c[0], 0, c[1], ry=-128): g.box(-.55, y, -r - .03, .55, y + 2.2, -r + .1, 'door', lm=0)
def bins(g):
    for x, z, m in ((16.2, -42.3, 'blue'), (17.2, -42.3, 'green'), (-41.1, -39.3, 'blue'), (-40.7, -40.6, 'green'), (-24.0, -80.4, 'blue')): y = Y(x, z); g.lathe_at = None; g.box(x - .30, y, z - .30, x + .30, y + 1.02, z + .30, m, r=.05, lm=0); g.box(x - .33, y + 1.02, z - .33, x + .33, y + 1.14, z + .33, m, r=.04, lm=0)
    g.box(16.83, P.TERR, 15.42, 17.38, P.TERR + .96, 15.98, 'green', r=.05, lm=0); g.box(16.80, P.TERR + .96, 15.39, 17.41, P.TERR + 1.11, 16.01, 'green', r=.04, lm=0); g.box(17.0, P.TERR + .70, 15.985, 17.22, P.TERR + .90, 15.99, 'black', lm=0)          # (the one by the ramp: 1585)
    y = Y(18.1, -36.7); g.cyl((18.1, y, -36.7), (18.1, y + 5.2, -36.7), .07, 'band', n=10); g.box(17.95, y + 4.7, -36.95, 18.25, y + 5.0, -36.55, 'band', lm=0); g.cyl((17.6, y + 5.2, -36.7), (18.6, y + 5.2, -36.7), .03, 'band')
    for x, z in ((4.9, -9.75), (-44.8, -32.4), (-47.0, -29.4)): y = Y(x, z); g.box(x - .22, y, z - .16, x + .22, y + 1.75, z + .16, 'lampg', r=.02, lm=0)                      # pillars with notes on them: left blank
CAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'car.json')
def cars(g):
    if not os.path.exists(CAR): return
    J = json.load(open(CAR)); r = np.random.default_rng(6); COL = ('#d9dbdc', '#22252a', '#8d9399', '#b7bcc0', '#5b1f22', '#2b3f5a', '#e6e6e2', '#4a4d50', '#7d6f5b', '#1c2a22')
    # the row beside the lane as IMG_1601 has it at 13:28, from the near end: a beige one, a blue one, two black, two red, white, ...; three dark ones beyond the island; one going round it
    row = ('#8b7965', '#31415c', '#1d2023', '#23262a', '#a01f26', '#8e1c23', '#e4e4e0', '#d8dadb', '#8d9399', '#22252a', '#b7bcc0', '#e6e6e2', '#4a4d50', '#2b3f5a', '#d9dbdc', '#5b1f22', '#c9cccd', '#1c2a22', '#b7bcc0', '#22252a', '#e6e6e2', '#8d9399')
    spots = [(-19.6, z, 90, None) for z in np.arange(-171, -160, 2.75)] + [(-5.2 + (.9 if z > -115 else 0), z, 270, row[i % len(row)]) for i, z in enumerate(np.arange(-111.5, -172, -2.75))] + [(12.3, -106.6, 186, '#1b1d20'), (9.4, -107.4, 188, '#1e2124'), (6.6, -107.9, 190, '#8f959a'), (-1.6, -85.4, 97, '#15181c')]
    for x, z, a, c in spots:
        if c is None and r.random() < .16: continue
        k = J[int(r.integers(len(J)))]; c = c or COL[int(r.integers(len(COL)))]
        with g.at(x + r.normal(0, .12), Y(x, z) - .10, z + r.normal(0, .08), ry=a + r.normal(0, 1.2)):
            for part in k:
                A = (part['P'], part['N'], np.zeros((len(part['P']), 2)), part['T'], part['mat'])
                if part['mat'] == 'carpaint':
                    with g.tinted(c): g.add(*A, lm=0)
                else: g.add(*A, lm=0)
def build(g):
    monument(g); sundial(g); [lamp(g, *p) for p in LAMPS + [(-28.6, -80.) if 0 else (-22.0, -92.), (-22.3, -110.)]]; [cone(g, *p) for p in CONES]; [cone(g, *p, mat='yellow', H=.98, r=.16) for p in ((11.9, -43.1), (11.8, -61.6), (11.7, -30.5))]; canopy(g); bins(g); tower(g); cars(g)
    fence(g, FENCE)
    for z_ in np.arange(-170.8, -136.9, 1.62):                                                    # the posts between the look-out and the cars (1537)
        with g.at(-22.34 + max(0, z_ + 144.9) * .166, Y(-22.3, z_), z_): g.lathe([(.125, 0), (.125, 1.02), (.10, 1.08), (.001, 1.09)], 'black', 14)
    rail(g, WEST); rail(g, [(-48.3, -34.6), (-48.3, 19.6), (-37.6, 19.6)])
    for x, z, ry in ((-38.2, -158.6, 80), (-33.2, -149.6, 60), (-28.45, -140.3, 60), (-47.6, -22.0, 90), (-47.6, 4.0, 90)): scope(g, x, z, Y(x, z), ry)
    roofthings(g); southscopes(g)
    with g.at(m=MIR): roofthings(g); southscopes(g)
    ventbox(g, -26.0, ZN + PT - .05, 0)                                               # (1607, 1609)
