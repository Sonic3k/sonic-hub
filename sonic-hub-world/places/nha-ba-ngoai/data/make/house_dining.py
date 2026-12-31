"""The dining room at the back of the ground floor. Measured, not judged: twelve photographs of dinners in it (9 and 16 February 2013, 16 February 2014) were solved together, where each camera stood, its lens and the room's edges
(within 1 to 4 points of the picture); the measure is the wall tile, 25 x 40 cm. Then each wall was straightened out of the photographs with a grid of metres over it, and what is drawn here was read off that grid.
Its own axes: x east, z away from the street; the tiled wall z 10.5, the window's wall z 15.417, the west wall x -1.68 (in the house it lies DX east and DZ further back: house_make.py). The east wall does not stand square: 3.15 m from
the west one at the tiles, 3.56 at the window; the counter and the cupboards run along it askew, as the pictures have it.
Before 2010 there are only three glimpses, through two doorways, of 19/10/2004: the same window, yellow-green walls, a pale blue refrigerator in the corner by it, a low cupboard with jars of green glass and a thermos. Nothing is put where they show nothing but the table with its chairs, which are those of 2013."""
from house_things import *; from house_feast13 import evening13; from house_ny17 import newyear; from house_flowers import leaflet
ZN, ZS, XW, XE0, XE1, CEIL, TH_ = 10.5, 15.417, -1.68, 1.466, 1.88, 3.22, .24
WIN, BACK, DOOR = (-1.219, .38, .92, 2.30), (.672, 1.737, 0, 2.40), (-1.635, -.605, 0, 2.37)
SLANT = math.degrees(math.atan2(XE1 - XE0, ZS - ZN)); xe = lambda z: XE0 + (XE1 - XE0) * (z - ZN) / (ZS - ZN)
M.update(walltile=dict(map='walltile', color='#ffffff', tile=[1., 1.2], rough=.13), finemesh=dict(map='finemesh', color='#ffffff', tile=[.128, .128], rough=.9, two=True, alpha='blend'), paneiron=cut('paneiron'), rosewall=dict(map='rosewall', color='#ffffff', tile=[2.5, 1.56], rough=.95), badge=pic('badge', .3), melonsheet=pic('melonsheet', .25),
 granit2=dict(map='speckled', color='#fff6ea', tile=[.5, .5], rough=.14), tablew=dict(map='mahogany', color='#d8c4c0', tile=[1.2, .6], rough=.20), chairw=dict(map='mahogany', color='#c4aeb0', tile=[1.2, .6], rough=.30), pine2=dict(map='pine', color='#ffe4ba', tile=[1.0, .5], rough=.30), sack=dict(color='#ffffff', rough=.22, opacity=.30, two=True, gflag=2, shine=1), tea=dict(color='#ffffff', rough=.06, opacity=.80, two=True, gflag=2, shine=1))
new = lambda p: p >= 'e'
def alongeast(k, z, y=0., out=0.): return k.at(xe(z) - out, y, z, ry=-90 + SLANT)          # on the east wall: x runs along it away from the street, z out of it
def the_dining(k, p, D, wall):
    """k stands in the room's own axes already"""
    shell(k, p, D, wall); window(k); backdoor(k); outside(k, p, D)
    with k.at(XW + .042 if p == 'c2004' else DOOR[0] + .066, .010, 10.270, ry=97 if p == 'c2004' else 90), k.at(-.935, 0, 0): barredleaf(k, p)          # (on 19/10/2004 its free edge stood a hand's breadth off the wall)
    (laid2013 if new(p) else seen2004)(k, p)
def shell(k, p, D, wall):
    floor(k, (XW, ZN, XE1, ZS), 'cream40' if p >= 'f' else 'figb', lm=64); ceil(k, (XW, ZN, XE1, ZS), 'pt#efece2', CEIL); face(k, 'S', ZN, XW, XE1, wall, [DOOR], y1=CEIL); face(k, 'N', ZS, XW, XE1, wall, [BACK, WIN], y1=CEIL); face(k, 'E', XW, ZN, ZS, wall, y1=CEIL)
    e = np.array([XE1 - XE0, 0, ZS - ZN]); L = float(np.linalg.norm(e)); k.panel((XE0, 0, ZN), tuple(e / L), (0, 1, 0), L, CEIL, wall)
    reveal(k, 'x', ZS, ZS + TH_, WIN, wall); reveal(k, 'x', ZS, ZS + TH_, BACK, wall)
    a, b, d = 11.92, 12.16, .175                                                              # the pier in the west wall
    face(k, 'E', XW + d, a, b, wall, y1=CEIL, lm=34); face(k, 'N', a, XW, XW + d, wall, y1=CEIL, lm=34); face(k, 'S', b, XW, XW + d, wall, y1=CEIL, lm=34); k.solid((XW, 0, a), (XW + d, CEIL, b))
    # the way in: dark posts, a bar, a pane over it
    m = 'doorw'; z0, z1 = ZN - .115, ZN + .006; q = lambda *v, **o: k.box(*v, m, r=.004, **o); q(DOOR[0], 0, z0, DOOR[0] + .062, DOOR[3], z1, grain='y'); q(DOOR[1] - .072, 0, z0, DOOR[1], DOOR[3], z1, grain='y'); q(DOOR[0], DOOR[3] - .055, z0, DOOR[1], DOOR[3], z1, grain='x'); q(DOOR[0], 2.07, z0, DOOR[1], 2.115, z1, grain='x'); k.quad((DOOR[0] + .06, 2.115, ZN - .06), (DOOR[1] - .07, 2.115, ZN - .06), (DOOR[1] - .07, DOOR[3] - .05, ZN - .06), (DOOR[0] + .06, DOOR[3] - .05, ZN - .06), 'glass', lm=0)
    for v in ((XW, 0, ZN - .25), (DOOR[0] + .05, CEIL, ZN)), ((DOOR[1] - .05, 0, ZN - .25), (XE1, CEIL, ZN)), ((XW, 0, ZS), (XE1, CEIL, ZS + .1)): k.solid(*v)
    for i in range(5): z = ZN + i * .983; k.solid((xe(z), 0, z), (XE1 + .1, CEIL, z + .983))
    if p == 'c2004':
        with k.at(XW + d, 2.340, 12.04, ry=90), k.at(rz=90): walltube(k, 'e4e2da')                        # (in 2004 it hung upright on the pier; from 2013 on lengthwise farther in)
    else:
        with west(k, XW, 14.98, 2.055): walltube(k)
def walltube(k, c='5a3a2a'):
    """the short tube over the table, on a brown strip"""
    k.box(-.315, -.030, 0, .315, .030, .034, 'mt#' + c, r=.004); [k.box(s * .300 - .014, -.024, .030, s * .300 + .014, .024, .088, 'pl#e6e4dc', r=.004, lm=0) for s in (-1, 1)]; k.cyl((-.288, 0, .070), (.288, 0, .070), .0135, 'tubek', n=12, caps=False); k.lamp('tubek', 2, (-.288, 0, .070), (.576, 0, 0), r=.0135)
# ── the window ──
def windowiron(k, z):
    """its iron as it was read off the straightened pictures: four uprights and four levels in a frame, and laced through them eight fields with round corners; where two of them cross, a ring held from the sides"""
    c = 'mt#e9e4d2'; h = .0055; U, V = (.179, -.229, -.636, -1.042), (1.81, 1.40); E, B, T_, W_ = .354, .95, 2.219, -1.20
    v = lambda x, a, b: k.box(x - h, a, z - h, x + h, b, z + h, c, lm=0); l = lambda y, a, b: k.box(a, y - h, z - h, b, y + h, z + h, c, lm=0)
    [v(x, B - .03, T_) for x in (E, *U, W_)]; [l(y, W_, E) for y in (T_, *V, .993)]
    R = .052
    def path(P):
        """rods bent at the corners given"""
        Q = [P[0]]
        for a, b, d in zip(P[:-2], P[1:-1], P[2:]):
            a, b, d = map(np.array, (a, b, d)); u, w = (a - b) / np.linalg.norm(a - b), (d - b) / np.linalg.norm(d - b); o = b + (u + w) * R; t0 = math.atan2(*(-(w))[::-1]); t1 = math.atan2(*(-(u))[::-1]); dt = (t1 - t0 + math.pi) % (2 * math.pi) - math.pi; Q += [tuple(o + R * np.array([math.cos(t0 + dt * s), math.sin(t0 + dt * s)])) for s in np.linspace(0, 1, 5)]
        return Q + [P[-1]]
    ring_ = lambda a, b, y0, y1: [((a + b) / 2, y0), (a, y0), (a, y1), (b, y1), (b, y0), ((a + b) / 2, y0)]
    for P in (ring_(.065, -.523, 1.103, 1.696), ring_(-.343, -.932, 1.51, 2.107), [(-1.042, 1.696), (-.749, 1.696), (-.749, 1.103), (-1.042, 1.103)], [(.179, 1.51), (-.115, 1.51), (-.115, 2.107), (.179, 2.107)],
              [(.065, T_), (.065, 1.92), (-.523, 1.92), (-.523, T_)], [(-.749, T_), (-.749, 1.92), (-1.042, 1.92)], [(.179, 1.287), (-.115, 1.287), (-.115, .993)], [(-.343, .993), (-.343, 1.287), (-.932, 1.287), (-.932, .993)]): k.tube([(x, y, z) for x, y in path(P)], h, c, n=5, caps=False)
    for y in (2.016, 1.605, 1.197):
        l(y, U[0], E); l(y, W_, U[3])
        for x, a, b in ((-.027, .065, -.115), (-.433, -.343, -.523), (-.841, -.749, -.932)): k.tube([(x + .034 * math.cos(t), y + .034 * math.sin(t), z) for t in np.linspace(0, 6.2832, 15)[:-1]], h, c, n=5, closed=True); l(y, x + .034, a); l(y, b, x - .034)
def window(k):
    a, b, y0, y1 = WIN; z = ZS + .18; m = 'doorw'; q = lambda *v, **o: k.box(*v, m, r=.003, lm=0, **o); windowiron(k, z)
    k.box(a, 1.590, z + .012, b, 1.622, z + .024, 'mt#97805a', lm=0); k.quad((b, y0, z + .032), (a, y0, z + .032), (a, y1, z + .032), (b, y1, z + .032), 'finemesh', lm=0)
    # three casements behind it, each in two parts
    for x0, x1 in ((.283, b), (-.253, -.085), (-.777, -.627), (a, -1.152)): q(x0, y0, z + .045, x1, y1, z + .095, grain='y')
    for h0, h1 in ((y0, y0 + .055), (1.842, 1.880), (y1 - .05, y1)): q(a, h0, z + .046, b, h1, z + .094, grain='x')
    [k.quad((u, y0 + .05, z + .070), (v, y0 + .05, z + .070), (v, y1 - .05, z + .070), (u, y1 - .05, z + .070), 'glass', lm=0) for u, v in ((.283, -.085), (-.253, -.627), (-.777, -1.152))]
def backdoor(k):
    """the dark door beside the window: three panes one over another, the topmost under a bow, scrolls of iron behind them; its hinge to the east, a lever on a gilt plate to the west"""
    m = 'doorw'; f = ZS - .003; q = lambda x0, y0, x1, y1, d0=0., d1=.042, **o: k.box(x0, y0, f + d0, x1, y1, f + d1, m, **{**dict(r=.004), **o})
    q(1.673, 0, 1.737, 2.40, -.012, .11, grain='y'); q(.672, 0, .740, 2.40, -.012, .11, grain='y'); q(.672, 2.335, 1.737, 2.40, -.012, .11, grain='x'); k.box(.672, -.03, ZS, 1.737, .012, ZS + TH_, 'doorw', lm=20)
    q(1.534, .012, 1.671, 2.333, grain='y'); q(.742, .012, .826, 2.333, grain='y'); X0, X1 = .826, 1.534; c, a = (X0 + X1) / 2, (X1 - X0) / 2
    for y0, y1 in ((1.771, 1.832), (1.360, 1.421), (.93, 1.015), (.012, .20)): q(X0, y0, X1, y1, grain='x')
    with k.at(X1, 0, f + .021, ry=180): field(k, rect(0, .20, X1 - X0, .93), [(0, .020), (.006, .008), (.034, .008), (.060, .018), (.066, .018)], m, lm=0)
    k.box(X0, .19, f + .020, X1, .94, f + .040, m, lm=0)
    P = [(c + a * math.cos(u), 2.139 + .054 * math.sin(u)) for u in np.linspace(0, math.pi, 13)]
    for z, s in ((f, -1), (f + .042, 1)):
        for (xa, ya), (xb, yb) in zip(P[:-1], P[1:]): k.add([[xb, yb, z], [xa, ya, z], [xa, 2.333, z], [xb, 2.333, z]], [[0, 0, s]] * 4, [[yb, xb], [ya, xa], [2.333, xa], [2.333, xb]], [[0, 1, 2], [0, 2, 3]] if s > 0 else [[0, 2, 1], [0, 3, 2]], m, lm=0)
    for (xa, ya), (xb, yb) in zip(P[:-1], P[1:]): k.add([[xa, ya, f], [xb, yb, f], [xb, yb, f + .042], [xa, ya, f + .042]], [[0, -1, 0]] * 4, [[xa, 0], [xb, 0], [xb, .042], [xa, .042]], [[0, 1, 2], [0, 2, 3]], m, lm=0, flip=True)
    for y0, y1 in ((1.015, 1.360), (1.421, 1.771), (1.832, 2.20)):
        k.quad((X1, y0, f + .020), (X0, y0, f + .020), (X0, y1, f + .020), (X1, y1, f + .020), 'glass', lm=0)
        for u0, v0, u1, v1 in ((X0, y0, X0 + .009, y1), (X1 - .009, y0, X1, y1), (X0, y0, X1, y0 + .009), (X0, y1 - .009, X1, y1)): (y1 < 2.1 or v0 < 1.9 and u1 - u0 > .1 and v0 < 1.84) and k.box(u0, v0, f + .006, u1, v1, f + .034, 'doorw#a89a94', lm=0)
    k.quad((X1, 1.0, f + .062), (X0, 1.0, f + .062), (X0, 2.23, f + .062), (X1, 2.23, f + .062), 'paneiron', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    for x in (1.488, .855): k.box(x - .040, 2.232, f - .004, x + .040, 2.250, f, 'mt#a8803a', r=.006, lm=0)
    k.cyl((1.656, 2.013, f - .006), (1.656, 2.163, f - .006), .008, 'steelm', n=8); k.cyl((1.656, .26, f - .006), (1.656, .41, f - .006), .008, 'steelm', n=8)
    k.box(.763, 1.115, f - .005, .797, 1.227, f, 'mt#a08a4a', r=.002, lm=0); k.cyl((.780, 1.136, f), (.780, 1.136, f - .046), .008, 'chrome', n=8, caps=False); k.tube([(.780, 1.136, f - .046), (.812, 1.138, f - .050), (.902, 1.133, f - .048)], [.009, .009, .007], 'chrome', n=8)
def outside(k, p, D):
    """past it: a strip the grandmother's room covers for the most part, then a narrow well open to the sky, and across it the neighbour's rose wall"""
    g0, g1 = ZS + TH_, D.GRAN[3] - D.DZ + 1.25; ro = 'rosewall' if new(p) else 'rosewall#efe6e2'; cr_ = 'cast#cfc6b0'; up = D.UP - .30; top = D.TP - .05
    face(k, 'N', g1, -2.4, -.54, ro, y0=-.1, y1=3.12); face(k, 'N', g1, -.54, 2.6, ro, y0=-.1, y1=top); floor(k, (-2.4, g0, 2.6, g1), 'dull', -.02, lm=16); face(k, 'E', -2.4, g0, g1, cr_, y1=3.9); face(k, 'W', 2.6, g0, g1, cr_, y1=top); face(k, 'S', g0, -2.4, 2.6, 'cast#d6cdb8', [BACK, WIN], y1=up)
    for a, b in ((-2.4, XW - .14), (XE1 + .10, 2.6)): face(k, 'S', g0, a, b, cr_, y0=up, y1=top)
# ── the leaf of the way in ──
def barredleaf(k, p):
    """it stands open against the west wall, its free edge toward the window (x 0): a dark leaf, solid below, above it panes behind cream iron: flat uprights and thin level rods; a lock on its edge. In 2013 a long calendar hung on the bars, in 2017 clothes and a broom"""
    w, h = .935, 2.045; m = 'doorw'; t = .038; q = lambda *v, **o: k.box(*v, m, **{**dict(r=.004), **o}); s0, s1 = .125, .110; g0, g1 = 1.03, h - .075
    q(0, 0, 0, s0, h, t, grain='y'); q(w - s1, 0, 0, w, h, t, grain='y'); q(s0, 0, 0, w - s1, .20, t, grain='x'); q(s0, .90, 0, w - s1, g0, t, grain='x'); q(s0, g1, 0, w - s1, h, t, grain='x')
    with k.at(0, 0, 0): field(k, rect(s0, .20, w - s1, .90), [(0, t), (.006, t - .012), (.036, t - .012), (.062, t - .003), (.068, t - .003)], m, lm=0)
    k.quad((s0, g0, .010), (w - s1, g0, .010), (w - s1, g1, .010), (s0, g1, .010), 'mt#2c302c', lm=0); k.quad((w - s1, .19, .004), (s0, .19, .004), (s0, g1 + .01, .004), (w - s1, g1 + .01, .004), m, lm=0); c = 'mt#e9e3cf'
    for x in np.arange(s0 + .045, w - s1 - .02, .155): k.box(x - .020, g0, .016, x + .020, g1, .022, c, lm=0)
    for y in (1.19, 1.332, 1.474, 1.616, 1.758, 1.900): k.box(s0, y - .004, .023, w - s1, y + .004, .031, c, lm=0)
    k.box(.030, .93, t, .064, 1.16, t + .004, 'mt#a08a4a', r=.002, lm=0); k.box(-.004, .96, .006, .0, 1.12, .032, 'mt#b89a4a', lm=0); k.cyl((.047, 1.09, t), (.047, 1.09, t + .044), .008, 'steelm', n=8, caps=False); k.tube([(.047, 1.09, t + .044), (.080, 1.092, t + .049), (.155, 1.086, t + .047)], [.009, .009, .007], 'steelm', n=8); k.solid((0, 0, 0), (w, h, t + .02))
    if p in ('e2010', 'f2013'):
        with k.at(.400, 1.19, t - .004): hungsheet(k, .56, .64, 'lotus', .05)
    if p == 'g2018':
        for x, l, c2, z in ((.20, .86, '1d1f24', .030), (.34, .78, '7a1f26', .055), (.47, .70, '26324a', .040), (.60, .92, '3a3a3e', .060)):
            u = np.linspace(-1, 1, 9); k.net(np.array([[(x + a * (.045 + .050 * v), 1.93 - l * v, t + z + .020 * math.sin(a * 5 + x * 9) * (.3 + v)) for a in u] for v in np.linspace(0, 1, 7)]), 'cl#' + c2, lm=0, two=True)
        with k.at(.79, .02, t + .01, rz=5): k.cyl((0, .46, .03), (0, 1.36, .03), .011, 'mt#c9a86a', n=8); k.net(np.array([[(math.cos(a) * r_, y, .05 + math.sin(a) * r_ * .34) for a in np.linspace(0, 6.283, 15)] for y, r_ in ((.0, .15), (.16, .12), (.34, .07), (.46, .022), (.52, .016))]), 'mt#b08a4a', two=True)
# ── 2013: what the dinners show ──
def raised(k, x0, y0, x1, y1, z, m='pine2'):
    """a cupboard door of yellow pine: a frame, a bead, a panel raised out of it"""
    s = .060; k.box(x0 + .002, y0 + .002, z, x1 - .002, y1 - .002, z + .019, m, r=.003, grain='y')
    with k.at(0, 0, z + .019): field(k, rect(x0 + s, y0 + s, x1 - s, y1 - s), [(0, .0004), (.005, .0036), (.011, .0036), (.013, .0008), (.030, .0064), (.034, .0068)], m, lm=0)
def ornate(k, x, y, z, h=.12):
    """a dark drop handle between two cast leaves"""
    c = 'iron'; [k.box(x - .008, y + s * h * .40 - .014, z, x + .008, y + s * h * .40 + .014, z + .005, c, r=.003, lm=0) for s in (-1, 1)]; k.tube([(x, y - h * .36, z + .003), (x, y - h * .33, z + .020), (x, y - h * .12, z + .027), (x, y + h * .12, z + .027), (x, y + h * .33, z + .020), (x, y + h * .36, z + .003)], [.004, .005, .0065, .0065, .005, .004], c, n=6)
CT = .85                                                                                       # the counter's top
def kitchen(k, p):
    """the tiled wall with the counter under it, the counter that turns along the east wall, the cupboards over that"""
    k.panel((-.56, .94, ZN + .006), (1, 0, 0), (0, 1, 0), XE0 + .56, 1.12, 'walltile', uv0=(.788 + 1e-4, .08 + 1.2))
    with alongeast(k, ZN): k.panel((0, .85, .006), (1, 0, 0), (0, 1, 0), 3.17, 1.21, 'walltile', uv0=(.10, 1.19))
    top = 'granit2'; w = 'pine2'; zf = 11.0
    k.box(-.605, CT - .045, ZN + .001, 1.0, CT, zf + .045, top, r=.010); k.box(-.56, CT, ZN - .006, XE0, .940, ZN + .024, top, r=.004); lip = lambda x0, x1, z: k.net(np.array([[(x, .9406, v) for x in np.linspace(x0, x1, 14)] for v in (z + .0205, z + .0005)]), top, lm=0); lip(-.56, XE0, ZN)      # (its upper edge once more, with corners all along: those of the bar lie hidden at its two ends and it was black)
    with alongeast(k, 11.0): L = 2.63; k.box(.02, CT - .045, .001, L, CT, .68, top, r=.010); k.box(-.50, CT, -.006, L, .940, .022, top, r=.004); lip(-.50, L, -.002)
    # the cupboards under it: doors only, in pairs, their handles together near the top
    k.box(-.585, 0, ZN + .02, XE0 - .02, .09, zf - .05, 'gl#cfcbc0'); k.box(-.585, .09, ZN + .02, XE0 - .02, .805, zf, w, r=.002, grain='y'); X = [-.565, -.165, .235, .635]
    for i in range(3): raised(k, X[i], .105, X[i + 1], .785, zf); ornate(k, X[i + 1] - .030 if i % 2 == 0 else X[i] + .030, .675, zf + .019)
    with alongeast(k, 11.0):
        k.box(.02, 0, .02, 2.61, .09, .59, 'gl#cfcbc0'); k.box(.02, .09, .02, 2.61, .805, .640, w, r=.002, grain='y'); n = 6; a = .10; s = (2.60 - a) / n
        for i in range(n): raised(k, a + i * s, .105, a + (i + 1) * s, .785, .640); ornate(k, a + (i + 1) * s - .030 if i % 2 == 0 else a + i * s + .030, .675, .659)
    k.solid((-.6, 0, ZN), (XE0, 1.0, zf + .05)); [k.solid((xe(z) - .69, 0, z), (xe(z), 1.0, z + .5)) for z in (11.0, 11.5, 12.0, 12.5)]; k.solid((xe(13.2) - .69, 0, 13.0), (xe(13.4), 1.0, 13.64))
    # over it on the east wall: one unit that hangs low, one higher beside it
    with alongeast(k, 12.17):
        for a, b, y0, n in ((0, 1.10, 1.355, 3), (1.115, 1.445, 1.50, 1)):
            k.box(a, y0 - .002, .002, b, 2.16, .285, w, r=.003, grain='y'); s = (b - a) / n; [raised(k, a + i * s, y0, a + (i + 1) * s, 2.15, .285) for i in range(n)]; k.box(a - .004, y0 - .045, .002, b + .004, y0 - .002, .298, w, r=.006, grain='x'); k.box(a - .012, 2.16, .002, b + .012, 2.205, .318, w, r=.010, grain='x')
            [ornate(k, a + i * s + (.030 if i % 2 == 0 else s - .030), y0 + .125, .304) for i in range(n)]
        k.solid((0, 1.3, 0), (1.45, 2.2, .3))
    # socket and trunking by the way in; the trunk on the wall behind the refrigerator
    k.box(-.589, 1.336, ZN + .001, -.562, CEIL, ZN + .013, 'pl#dcdad6', lm=0); k.box(-.589, 1.333, ZN + .006, -.523, 1.347, ZN + .016, 'pl#dcdad6', lm=0); k.box(-.523, 1.305, ZN + .006, -.402, 1.380, ZN + .022, 'pl#f4f4f1', r=.004, lm=0); [k.box(-.500 + i * .046, 1.335, ZN + .022, -.482 + i * .046, 1.352, ZN + .0225, 'pl#3a3a3a', lm=0) for i in range(2)]
    with alongeast(k, 13.78): k.box(0, 1.620, .001, .160, 1.634, .013, 'pl#dcdad6', lm=0); k.box(0, 1.620, .001, .014, CEIL, .013, 'pl#dcdad6', lm=0)
def hob2(k):
    """a sheet of black glass let into the counter, two rings of steel under iron stars"""
    k.box(-.35, 0, -.20, .35, .010, .20, 'gl#0b0c0e', r=.003)
    for x in (-.15, .15):
        with k.at(x, .010, -.02):
            k.lathe([(.092, 0), (.096, .004), (.090, .007)], 'steelm', 24); k.lathe([(.052, 0), (.054, .010), (.040, .016), (.034, .024), (.001, .026)], 'mt#26272a', 18)
            for a in range(4):
                with k.at(ry=45 + a * 90): k.box(.036, .030, -.005, .108, .038, .005, 'iron', lm=0); k.box(.100, 0, -.005, .108, .038, .005, 'iron', lm=0)
        k.cyl((x * .55, .010, .160), (x * .55, .028, .160), .018, 'steelm', n=12)
def bigpot(k):
    """a tall steel pot, a printed band on its belly, a black knob and ears"""
    k.lathe([(.001, 0), (.088, 0), (.092, .006), (.093, .165), (.097, .170), (.090, .172)], 'steelm', 28); k.lathe([(.0934, .035), (.0937, .037), (.0937, .125), (.0934, .127)], 'gl#4a3a22', 28); k.lathe([(.095, .170), (.088, .180), (.060, .192), (.001, .196)], 'steelm', 28); k.lathe([(.006, .194), (.006, .210), (.020, .218), (.018, .226), (.001, .228)], 'black', 14); [k.tube([(s * .090, .140, -.028), (s * .118, .146, -.022), (s * .124, .146, 0), (s * .118, .146, .022), (s * .090, .140, .028)], .006, 'black', n=6) for s in (-1, 1)]
def pan(k, a=0):
    with k.at(ry=a): k.lathe([(.001, 0), (.10, 0), (.128, .035), (.132, .040), (.126, .040), (.098, .006), (.001, .006)], 'mt#232326', 26); k.tube([(-.126, .036, 0), (-.20, .052, 0), (-.34, .066, 0)], [.008, .011, .013], 'black', n=7)
def oven(k):
    """the microwave with its door to the room, a newspaper over it, what one puts by in bags on that"""
    k.box(-.225, .012, 0, .225, .232, .310, 'me#a4a6a8', r=.008); k.box(-.222, .030, .306, .222, .222, .322, 'pl#8d9092', r=.006); k.box(-.205, .048, .322, .095, .206, .324, 'gl#15171a', lm=0); k.box(.115, .040, .322, .212, .214, .324, 'gl#2a2c30', lm=0); [k.cyl((.164, y, .324), (.164, y, .336), .018, 'pl#8f9498', n=12) for y in (.150, .090)]
    q_ = np.array([.231, .235, .250, .272]); a, b = np.meshgrid(np.r_[-q_[::-1], np.linspace(-.20, .20, 6), q_], np.r_[np.linspace(-.004, .30, 5), .327, .331, .338, .352, .372, .392]); dx, dz = np.clip(np.abs(a) - .230, 0, 1), np.clip(b - .327, 0, 1); d = np.hypot(dx, dz); wave = .0022 * np.sin(a * 31 + b * 17) + .0014 * np.sin(b * 53 - a * 11)      # (one sheet: flat on top, creased over its edges, what hangs down stands off a little)
    k.net(np.stack([np.sign(a) * (np.minimum(np.abs(a), .230) + .006 * np.tanh(dx / .008) + dx * .16 + dx * dz * 9), .2355 + np.abs(wave) * (d == 0) - d * .97, np.minimum(b, .327) + .006 * np.tanh(dz / .008) + dz * .14 + dx * dz * 9 + wave * np.clip(dz * 40, 0, 2)], 2)[::-1], 'pa#cfcabc', lm=0, two=True)
def fridge(k):
    """a refrigerator of dark silver with two doors, a pale strip down the side they open; an enamelled badge, the sheet it came with; on its head a black tray and a steel colander with a yellow cloth"""
    m = 'me#787d80'; w = .585; b = lambda *q, **o: k.box(*q, **o); k.box(0, .04, .02, w, 1.555, .50, 'pl#43494a', r=.008); k.box(.02, 0, .05, w - .02, .05, .46, 'black', lm=0)
    for y0, y1 in ((.055, 1.010), (1.024, 1.552)): k.box(.002, y0, .500, w - .002, y1, .560, m, r=.014); k.box(.004, y0 + .008, .556, .068, y1 - .008, .5655, 'me#a2a6a9', r=.008, lm=0)
    k.box(.006, 1.032, .558, .066, 1.302, .5668, 'pl#c9cdcf', r=.004, lm=0); k.box(0, 1.548, .02, w, 1.566, .558, 'me#b4b8ba', r=.008); pq(k, .425, 1.395, .520, 1.510, .5665, 'badge', lm=0); pq(k, .235, .835, .515, 1.000, .5665, 'melonsheet', lm=0)
    with k.at(.255, 1.566, .33): k.box(-.17, 0, -.13, .19, .014, .13, 'pl#1d1e20', r=.006); k.lathe([(.001, .014), (.11, .014), (.150, .050), (.176, .110), (.184, .116), (.170, .112), (.144, .054), (.10, .020), (.001, .020)], 'steelm', 30); k.box(.12, .018, .06, .20, .104, .13, 'cl#e2b22a', r=.014, lm=0)
    k.solid((0, 0, 0), (w, 1.6, .58))
def condiment(k, q):
    if q == 'oil': k.lathe([(.001, 0), (.040, 0), (.043, .01), (.043, .17), (.030, .21), (.016, .235), (.016, .25)], 'gl#d9b43a', 16); k.lathe([(.018, .245), (.018, .275), (.001, .277)], 'pl#c8201e', 12); k.lathe([(.0434, .06), (.0437, .062), (.0437, .14), (.0434, .142)], 'pa#e6e0c0', 16)
    elif q == 'fish': k.lathe([(.001, 0), (.032, 0), (.035, .01), (.035, .15), (.022, .20), (.014, .225), (.014, .245), (.001, .247)], 'gl#8a3a12', 16); k.lathe([(.016, .222), (.016, .250), (.001, .252)], 'pl#e0b02a', 12); k.lathe([(.0354, .05), (.0357, .052), (.0357, .12), (.0354, .122)], 'pa#4a9a5a', 16)
    elif q == 'red': k.lathe([(.001, 0), (.034, 0), (.036, .010), (.036, .10), (.030, .15), (.014, .19), (.014, .205)], 'glassjar', 16); k.lathe([(.016, .198), (.016, .222), (.001, .224)], 'pl#c8201e', 12); k.lathe([(.0364, .06), (.0368, .062), (.0368, .115), (.0364, .117)], 'pa#c22026', 16)
    elif q == 'jar': k.lathe([(.001, 0), (.040, 0), (.043, .008), (.043, .085), (.036, .100)], 'glassjar', 16); k.lathe([(.001, .004), (.038, .004), (.038, .070), (.001, .072)], 'mt#efeadb', 14); k.lathe([(.041, .098), (.041, .122), (.001, .124)], 'pl#e6c02a', 14)
    else: k.lathe([(.001, 0), (.038, 0), (.038, .09), (.001, .092)], 'gl#c9a83a', 16)
def plasticbag(k, x, z, r, h, c, mat='silk'):
    """a carrier bag of thin plastic with something in it, stood up: creased, pulled in at the neck, its two handles knotted like ears"""
    g = rng(int(r * 1000), int(h * 999)); n = 22; A = np.linspace(0, 2 * np.pi, n); ph = g.uniform(0, 6.28, 8); lean = g.uniform(-.10, .10, 2); G = []
    for t, q in ((0, .78), (.05, .95), (.16, 1.03), (.30, 1.0), (.44, .93), (.57, .76), (.67, .50), (.745, .24), (.78, .15), (.82, .19), (.90, .34), (1.0, .26)):
        cx, cz = np.abs(np.cos(A)) ** .72 * np.sign(np.cos(A)), np.abs(np.sin(A)) ** .72 * np.sign(np.sin(A)); u = (1 - min(t / .74, 1)); fold = .030 * np.sin(A * 5 + ph[0] + t * 7) + .045 * np.abs(np.sin(A * 3.5 + ph[1] - t * 5)) * min(t * 3, 1) + (.10 + .16 * (t > .6)) * (1 - u) * np.abs(np.sin(A * 5.5 + ph[2])); ear = (1 + 1.5 * np.abs(np.cos(A)) ** 2) if t > .78 else 1
        G.append(np.stack([x + r * (q * cx * (1 + fold) * ear + lean[0] * t), h * (t + (.10 * np.cos(2 * A) if t > .8 else .014 * np.sin(A * 4 + ph[3]) * (t > .03))), z + r * (q * cz * (1 + fold) * .80 * (1 if t <= .78 else .45) + lean[1] * t)], 1))
    k.net(np.array(G), mat + '#' + c, lm=0, two=True)
def oncounter(k, p):
    """what stood on the counter on 9/2/2013: bowls and a sieve by the way in, a pot and a pan on the fire, the oven in the corner; bottles; at the far end a jar on a white box, a plastic kettle, a basket on a tub"""
    with k.at(.20, CT, 10.825): hob2(k)
    with k.at(.095, CT + .048, 10.80): bigpot(k)
    with k.at(-.405, CT, 10.80): k.lathe([(.001, .004), (.045, 0), (.085, .045), (.098, .078), (.094, .078), (.078, .042), (.04, .010), (.001, .010)], 'gl#eef0ee', 24); k.lathe([(.0905, .058), (.0945, .068), (.0955, .070)], 'gl#c27a7a', 24)
    with k.at(-.43, CT + .020, 10.68): pan(k, 188)
    with alongeast(k, 10.735):
        with k.at(0, CT, .006): oven(k)
        with k.at(-.02, CT + .240, .13): plasticbag(k, -.07, .02, .125, .17, 'e8a09a'); plasticbag(k, .13, .02, .10, .15, 'c05a72')
        for x, z, q in ((.36, .27, 'red'), (.44, .17, 'fish'), (.40, .09, 'oil'), (.55, .14, 'oil'), (.52, .25, 'jar'), (.63, .20, 'fish'), (.50, .05, 'tin')):
            with k.at(x, CT, z): condiment(k, q)
        with k.at(.31, CT, .36): plasticbag(k, 0, 0, .085, .10, 'eceef0')
        with k.at(.98, CT, .44): [k.lathe([(.001, i * .008), (.07, i * .008), (.118, .014 + i * .008), (.114, .016 + i * .008), (.068, .006 + i * .008), (.001, .005 + i * .008)], 'gl#e6ebf0', 24) for i in range(3)]
    with alongeast(k, 13.50):
        k.box(-.115, CT, .055, .105, CT + .250, .205, 'pl#e9eaea', r=.010)
        with k.at(-.01, CT + .252, .145): k.lathe([(.001, 0), (.055, 0), (.059, .008), (.059, .128), (.050, .140)], 'glassjar', 22); k.lathe([(.001, .004), (.054, .004), (.054, .050), (.001, .052)], 'mt#f0ede2', 18); k.lathe([(.0594, .038), (.0598, .040), (.0598, .108), (.0594, .110)], 'pa#dcc046', 22, a0=200, a1=340); k.lathe([(.053, .138), (.054, .140), (.054, .163), (.001, .165)], 'pl#3f86c4', 20)
        with k.at(-.17, CT, .400): k.lathe([(.001, 0), (.062, 0), (.070, .012), (.070, .120), (.060, .132)], 'gl#d9681a', 22); k.lathe([(.066, .128), (.068, .158), (.030, .170), (.001, .171)], 'pl#26201d', 20); k.tube([(-.066, .105, 0), (-.103, .108, 0), (-.108, .045, 0), (-.070, .035, 0)], .008, 'pl#26201d', n=6)
        with k.at(.0, CT, .475): k.lathe([(.001, 0), (.082, 0), (.092, .085), (.096, .088), (.088, .084), (.078, .008), (.001, .006)], 'gl#e4dfcf', 24); k.lathe([(.001, .086), (.070, .086), (.112, .148), (.138, .186), (.146, .190), (.132, .186), (.104, .146), (.066, .094), (.001, .092)], 'weave#efe2b4', 28); mound(k, .124, .062, 'mt#dccfae', 8, .182, (31, 10), .065, 1.5)
def chair(k, back=.955):
    """a dining chair of dark red wood, high in the back: a smooth board across it with round corners, broad slats from that to the seat with narrow gaps, the posts bent backward; a flat seat. Its back to -z"""
    m = 'chairw'; q = lambda *v, **o: k.box(*v, m, **{**dict(r=.005), **o}); w = .230; zb = lambda y: -.200 - .085 * max(0, (y - .44) / .52) ** 1.35; foot = back - .235
    for s in (-1, 1): k.tube([(s * (w - .022), 0, -.235), (s * (w - .022), .22, -.205), (s * (w - .022), .44, -.200), (s * (w - .022), .60, zb(.60)), (s * (w - .022), foot + .01, zb(foot))], [.024, .026, .028, .028, .028], m, n=4); q(s * w - .038 * (s > 0), 0, .170, s * w + .038 * (s < 0), .425, .208, grain='y')
    q(-w, .425, -.215, w, .458, .225, r=.010, grain='x'); q(-w + .02, .370, .180, w - .02, .425, .200, grain='x', lm=0); [q(s * (w - .018) - .009, .370, -.19, s * (w - .018) + .009, .425, .185, lm=0) for s in (-1, 1)]
    Y = [foot, foot + .09, back - .042, back - .024, back - .011, back - .003, back]; half = lambda y: w - .002 - .042 * (1 - math.sqrt(max(0, 1 - max(0, (y - back + .042) / .0421) ** 2))); bow = lambda x: .012 * (1 - (x / w) ** 2)
    k.net(np.array([[(half(y) * u, y, zb(y) + .011 - bow(half(y) * u)) for u in np.linspace(-1, 1, 9)] for y in Y]), m, lm=26); k.net(np.array([[(half(y) * u, y, zb(y) - .013 - bow(half(y) * u)) for u in np.linspace(1, -1, 9)] for y in Y]), m, lm=0)
    R = [(-half(y), y) for y in Y] + [(half(y), y) for y in Y[::-1]]; k.net(np.array([[(x, y, zb(y) - .013 - bow(x)) for x, y in R], [(x, y, zb(y) + .011 - bow(x)) for x, y in R]]), m, lm=0, two=True); k.net(np.array([[(half(foot) * u, foot, zb(foot) + d - bow(half(foot) * u)) for u in np.linspace(-1, 1, 5)] for d in (-.013, .011)]), m, lm=0, two=True)
    for x in np.linspace(-.139, .139, 5): k.net(np.array([[(x + a, y, zb(y) - .001 - bow(x)) for a in (-.023, .023)] for y in np.linspace(.455, foot + .01, 4)]), m, lm=0, two=True)
    q(-w + .02, .20, .180, w - .02, .222, .198, lm=0, grain='x'); k.solid((-w, 0, -.24), (w, .9, .21))
def table(k, z0, L=1.62, w=.83, lace=True, x=-.469, turn=0.):
    """the long dark table under its sheet of glass: here with its near end at z0"""
    with k.at(x, 0, z0 + L / 2, ry=90 + turn):
        m = 'tablew'; h = .738; k.box(-L / 2, h - .038, -w / 2, L / 2, h, w / 2, m, r=.010, grain='x', lm=70); k.box(-L / 2 + .05, h - .110, -w / 2 + .05, L / 2 - .05, h - .038, w / 2 - .05, m, r=.004, grain='x'); [k.box(a * (L / 2 - .075) - .034, 0, b * (w / 2 - .075) - .034, a * (L / 2 - .075) + .034, h - .038, b * (w / 2 - .075) + .034, m, r=.008, grain='y') for a in (-1, 1) for b in (-1, 1)]
        if lace: pq2(k, -L / 2 + .14, -.225, L / 2 - .14, .225, h + .0014, 'lace#c6ccd0', 50)
        k.box(-L / 2 + .006, h + .002, -w / 2 + .006, L / 2 - .006, h + .012, w / 2 - .006, 'glasstop', lm=0); k.solid((-L / 2, 0, -w / 2), (L / 2, h, w / 2))
def bycorner(k):
    """between the refrigerator and the back door: a white machine as high as one's hip (a washing machine by its look: the picture shows its upper edge only), and beside it a clear sack stuffed with carrier bags, sea-green, white, pale red"""
    with alongeast(k, 14.53): w, h, d = .52, .945, .50; k.box(0, .02, .01, w, h - .035, d, 'gl#e9ebea', r=.018); k.box(-.004, h - .040, .006, w + .004, h, d + .008, 'gl#eef0ef', r=.014); k.box(.05, h, .06, w - .05, h + .006, d - .13, 'gl#dfe3e4', r=.004); k.box(.03, h - .005, d - .10, w - .03, h + .010, d - .01, 'pl#cfd4d8', r=.004); [k.cyl((x, h + .006, d - .055), (x, h + .022, d - .055), .020, 'pl#aeb6bc', n=14) for x in (.14, .26, .38)]; k.solid((0, 0, 0), (w, h, d))
    def stuffed(x, y, z, a, h, d, c, seed, mat='silk', n=(22, 11), e=2.4, rough=1.):
        g = rng(seed); ph = g.uniform(0, 6.28, 12); u, v = np.meshgrid(np.linspace(0, 1, n[0]), np.linspace(0, 1, n[1])); t = u * 2 * np.pi; f = (v - .5) * np.pi; ct, st = np.cos(t), np.sin(t); r = (np.abs(ct) ** e + np.abs(st) ** e) ** (-1 / e) * np.cos(f) ** .60; w = rough
        r = r * (1 + w * (.08 * np.sin(t * 2 + ph[0] + v * 5) + .07 * np.sin(t * 5 + ph[1] - v * 8) - .10 * np.abs(np.sin(t * 4 + ph[2] + v * 11)) ** 6 - .08 * np.abs(np.sin(t * 7 + ph[3] - v * 15)) ** 8 + .03 * np.sin(t * 13 + ph[4] + v * 21))); yy = np.sign(np.sin(f)) * np.abs(np.sin(f)) ** .8 * (1 + w * (.08 * np.sin(t * 2 + ph[5]) + .06 * np.sin(t * 5 + ph[6])))
        P = np.stack([x + a * r * ct, y + h * yy, z - d * r * st], 2); P[-1] = P[-1].mean(0); P[0] = P[0].mean(0); k.net(P, mat + '#' + c, lm=0, two=mat == 'sack')
    with k.at(1.475, 0, 15.215, rz=-10): plasticstool(k, 'b9b4a8', .44); stuffed(0, .66, 0, .23, .21, .15, 'dedfde', 3); stuffed(-.12, .84, -.03, .15, .13, .12, 'e8a8a0', 4, rough=1.3); stuffed(.12, .86, .02, .16, .14, .13, 'd9dcdc', 12); stuffed(-.10, .99, -.05, .17, .11, .11, 'eceeee', 5, rough=1.4); stuffed(.10, 1.02, .0, .14, .12, .12, 'e2e6e4', 13, rough=1.2); stuffed(-.01, 1.14, .0, .15, .10, .11, '49b79a', 6, rough=1.3); stuffed(-.145, 1.15, -.04, .062, .062, .055, '3cae4e', 8, rough=1.5); stuffed(-.20, 1.06, -.09, .070, .085, .02, 'f2f3f5', 9, rough=.6); stuffed(0, .84, 0, .285, .385, .180, 'f2f5f6', 11, 'sack', rough=.6)
    k.solid((1.24, 0, 15.02), (1.86, 1.2, ZS))
def trays(k):
    """two round plastic trays tied to the door's handle, one before the other"""
    with k.at(.853, .832, ZS - .055, rx=-6):
        with k.at(-.018, .016, .014, rx=-90): k.lathe([(.001, 0), (.245, 0), (.268, .022), (.275, .024), (.270, .030), (.24, .008), (.001, .008)], 'gl#46c83a', 40)
        with k.at(.016, 0, -.012, rx=-90): k.lathe([(.001, 0), (.236, 0), (.258, .020), (.264, .022), (.258, .028), (.232, .008), (.001, .008)], 'gl#c4562e', 40); [k.cyl((math.cos(a) * .02, .0095, math.sin(a) * .02), (math.cos(a) * .230, .0095, math.sin(a) * .230), .0014, 'mt#7a2f1c', n=4, caps=False) for a in np.linspace(0, 6.283, 33)[:-1]]
        k.tube([(-.05, .27, -.01), (-.02, .31, -.012), (.03, .315, -.012)], .003, 'pl#d9a8a0', n=5)
def onsill(k, p):
    """along the sill: fruit, bottles, tins; over them the sheet with the months, hung on a ring of the iron by a clip"""
    y = .92; z = ZS + .085
    for x, r, c in ((-.47, .070, 'dba02c'), (-.585, .062, 'd98f24'), (.30, .050, 'd0402a')): k.ball(x, y + r * .86, z, r, 'gl#' + c, 14, 9, .88)
    with k.at(-1.165, y, z): winebottle(k, '15301f', 'e6e2cc', 'b9bcc0')
    with k.at(-.365, y, z): k.lathe([(.001, 0), (.034, 0), (.036, .010), (.036, .13), (.024, .17), (.013, .20), (.013, .235)], 'glassjar', 16); k.lathe([(.015, .215), (.015, .262), (.001, .264)], 'pl#1c1c1e', 12)
    for i, c in enumerate(('d8c46a', 'c9d4d8', '6a9ab8')):
        with k.at(-1.045, y + i * .042, z + .004 * i): k.lathe([(.001, 0), (.066, 0), (.068, .003), (.068, .037), (.066, .040), (.001, .040)], 'gl#' + c, 24)
    k.box(.02, y, z - .06, .16, y + .055, z + .07, 'mt#5a7a34', r=.012, lm=0); [k.box(a, y - .001, z - .061, a + .006, y + .056, z + .071, 'mt#c9b88a', lm=0) for a in (.05, .085, .12)]
    with south(k, -.029, z + .085, 1.105):
        hungsheet(k, .414, .372, 'officecal', .0); k.tube([(0, .372, .010), (.004, .44, .008), (0, .505, -.004)], .003, 'black', n=5)
def laid2013(k, p):
    kitchen(k, p); oncounter(k, p); onsill(k, p); trays(k)
    with alongeast(k, 13.668): fridge(k)
    bycorner(k)
    # on the wall between the leaf and the pier: a socket with a flex left hanging in it, a little box with keys on hooks under it
    with west(k, XW, 11.70, 0): k.box(-.045, 1.50, 0, .045, 1.555, .030, 'pl#7a7a6a', r=.004, lm=0); [k.tube([(x, 1.50, .012), (x + .004, 1.47, .012), (x - .002, 1.43, .012)], .003, 'steelm', n=5) for x in (-.022, .004, .026)]; k.box(-.035, 1.25, 0, .055, 1.315, .020, 'pl#ece8d4', r=.004, lm=0); k.box(.0, 1.262, .020, .036, 1.292, .050, 'pl#d9cfae', r=.004, lm=0); k.tube([tuple(v) for v in cr([(.018, 1.276, .050), (-.030, 1.29, .052), (-.085, 1.20, .040), (-.095, 1.02, .022), (-.080, .86, .016), (-.105, .80, .014)], 4)], .0035, 'pl#d8c9a0', n=5)
    ny = p == 'g2018'; tx, z0, turn = (-.523, 13.039, 1.61) if ny else (-.469, 12.74, 0.)                   # (on 1/1/2017 the table stood 30 cm nearer the window and a little askew: two pictures)
    table(k, z0, lace=not ny, x=tx, turn=turn)
    for z in (13.36, 13.83, 14.31):
        with west(k, XW + .335, z): chair(k)
    for x, z, a in ((.300, 13.46, -89), (.310, 13.95, -91), (-.76, 15.04, 178), (-.27, 15.05, 183)) if ny else ((.315, 12.84, -93), (.300, 13.33, -89), (.320, 13.82, -91), (-.70, 14.91, 178), (-.20, 14.92, 183)):
        with k.at(x, 0, z, ry=a): chair(k)
    with k.at(tx, .7505, z0 + .81, ry=90 + turn): (tea if p == 'e2010' else newyear if ny else evening13)(k)
    if p == 'f2013':
        with k.at(-1.035, 0, 12.20): pram(k)
    if ny:
        with k.at(-1.45, 0, 11.78, ry=8): lowstool(k)
        with k.at(-1.43, .40, 11.79, ry=75, s=1.12): ricecooker(k)
        pineframe(k)
        with k.at(.21, 0, 12.63, ry=92): plasticstool(k, '3a5fb0', .44, 'e9ebee')
def pineframe(k):
    """rough pine against the wall south of the pier: a flat board 70 cm above the floor on square posts, the wall seen between them; how far it goes on toward the window the two pictures do not show"""
    m = 'pine2#dacdb0'; x = -1.530; k.box(x, .667, 12.490, x + .112, .695, 13.030, m, r=.003, grain='z', lm=0); k.box(x + .012, .085, 12.560, x + .034, .175, 12.960, m, r=.003, grain='z', lm=0); k.box(-1.672, .600, 12.495, x + .004, .668, 12.517, m, r=.003, grain='x', lm=0); k.box(-1.672, .600, 13.000, x + .004, .668, 13.022, m, r=.003, grain='x', lm=0)
    for z in (12.500, 12.905): k.box(x + .004, 0, z, x + .108, .667, z + .108, m, r=.003, grain='y', lm=0)
    k.solid((-1.68, 0, 12.48), (-1.41, .70, 13.04))
def tea(k):
    """an ordinary day: a tray with the pot and its cups, a dish of fruit"""
    with k.at(-.30, 0, 0): k.box(-.17, 0, -.12, .17, .012, .12, 'gl#8a2a22', r=.006)
    with k.at(-.36, .012, 0): teapot(k)
    for x, z in ((-.24, -.05), (-.22, .04), (-.30, .085), (-.29, -.08)): cup_at(k, x, .012, z)
    with k.at(.30, 0, .02): fruitbowl(k)
def lowstool(k): m = 'chairw'; k.box(-.16, .37, -.16, .16, .40, .16, m, r=.006); [k.box(a * .135 - .016, 0, b * .135 - .016, a * .135 + .016, .37, b * .135 + .016, m, r=.003, lm=0) for a in (-1, 1) for b in (-1, 1)]; k.solid((-.17, 0, -.17), (.17, .75, .17))
def ricecooker(k):
    """a tall cooker, white above and below, a grey belt round nearly all of it with a spray of grass drawn on; its keys in a white oval on one side (+z), the catch of the lid beside them, a green label on the lid"""
    R = .134; k.lathe([(.001, 0), (.112, 0), (.127, .006), (.134, .020), (.1345, .030)], 'gl#e6e6e2', 30); k.lathe([(.1348, .030), (.1350, .034)], 'gl#6a4a36', 30); k.lathe([(.1346, .034), (.1352, .060), (.1346, .196)], 'pl#85868a', 30)
    k.lathe([(.1360, .194), (.1375, .200), (.1360, .222), (.118, .246), (.080, .262), (.030, .270), (.001, .271)], 'gl#eeeeea', 30); k.lathe([(.024, .268), (.022, .277), (.001, .279)], 'gl#e2e2de', 16)
    ov = lambda r, a, b, y: [(math.sin(p) * r, h, math.cos(p) * r) for p, h in ((a * math.cos(t) / r, y + b * max(-1, min(1, 1.25 * math.sin(t)))) for t in np.linspace(0, 6.2832, 25)[:-1])]
    k.tube(ov(.1362, .026, .056, .106), .0026, 'gl#f0f0ec', n=5, closed=True); [k.box(-.011, y, .1345, .011, y + .017, .1385, 'pl#' + c, r=.004, lm=0) for y, c in ((.066, 'f0f0ec'), (.104, 'f0f0ec'), (.130, 'c04a30'))]
    with k.at(ry=-88): k.box(-.030, .164, .128, .030, .200, .1435, 'gl#f0f0ec', r=.006, lm=0)
    with k.at(ry=-52):
        for x0, y0, x1, y1, x2, y2 in ((-.008, .044, .006, .086, .046, .100), (-.008, .044, -.016, .074, -.018, .086), (-.004, .044, .018, .072, .044, .062), (0, .046, .012, .064, .024, .056), (.004, .100, .020, .108, .040, .112)): P = cr([(x0 * 1.5, .044 + (y0 - .044) * 1.5, 0), (x1 * 1.5, .044 + (y1 - .044) * 1.5, 0), (x2 * 1.5, .044 + (y2 - .044) * 1.5, 0)], 4); k.tube([(math.sin(p[0] / R) * .1357, p[1], math.cos(p[0] / R) * .1357) for p in P], [.0010 + .0010 * math.sin(3.14 * q) for q in np.linspace(.1, 1, len(P))], 'mt#4a3a34', n=4)
        petals(k, (math.sin(.17) * .136, .138, math.cos(.17) * .136), (.17, 0, 1.), .017, .018, 5, 'mt#b87858', .2, .6)
    with k.at(ry=20), k.at(.0, .2555, .100, rx=24): k.box(-.026, 0, -.014, .026, .0014, .014, 'pa#7db24a', lm=0)
def pram(k):
    """the pushchair for two that stood at the corner of the table on 9/2/2013, facing it: two grey seats side by side, over each a hood of blue cloth folded back on its bow, black hooked handles on tubes of aluminium"""
    a = 'me#c4c8cc'; g = 'cl#c3c7cb'; b = 'cl#3f7fb0'; d = 'cl#2a4f7c'
    for x in (-.385, .0, .385):
        k.tube([(x, .09, .34), (x, .40, .10), (x, .74, -.10), (x, .84, -.155)], .010, a, n=6); k.tube([(x, .09, -.26), (x, .36, .02), (x, .44, .22)], .009, a, n=6); k.box(x - .016, .735, -.125, x + .016, .775, -.085, 'pl#1b1c1e', r=.006, lm=0)
        for z in (.35, -.27): [k.cyl((x + e - .010, .070, z), (x + e + .010, .070, z), .070, 'pl#26272a', n=14) for e in (-.024, .024)]
    for x in (-.385, .0, .385): X = x * .86 - .03; k.tube([tuple(q) for q in cr([(x, .84, -.155), (X, .90, -.17), (X + .010, .955, -.185), (X + .050, .972, -.195)], 4)], .015, 'pl#1a1b1d', n=7)
    for s in (-1, 1):
        x = s * .186; w = .178; T = np.linspace(0, math.pi, 15); bow = [(x - w * math.cos(t), .60 + .335 * math.sin(t) ** .72, -.02 - .05 * math.sin(t)) for t in T]
        k.tube([(x - w, .52, .0)] + bow + [(x + w, .52, .0)], .0065, 'cl#d3d6d8', n=5, caps=False)
        # the hood hangs folded within its bow, creased; behind it one sees through to the room
        def cloth(u, v): t = np.pi * u; r = 1 - v * (.40 + .30 * np.sin(t)); return x - w * np.cos(t) * r, .60 + .335 * np.sin(t) ** .72 * (1 - v * .60) - .030 * v, -.022 - .05 * np.sin(t) - .13 * v * np.sin(t) + .007 * np.sin(u * 21 + s) * v
        u, v = np.meshgrid(np.linspace(0, 1, 19), np.linspace(0, 1, 6)); P = np.stack(cloth(u, v), 2); k.net(P, b, lm=0, two=True); k.net(np.array([P[0] * [1, 1, 1] + [0, .002, .004], P[1] + [0, .002, .004]]), d, lm=0, two=True)
        # back and seat of one grey cloth, sagging; a green flower printed on it
        S = [(.755, -.085, .150), (.66, -.050, .172), (.56, -.015, .176), (.46, .02, .176), (.40, .06, .174), (.385, .15, .174), (.41, .25, .172), (.33, .275, .170)]; k.net(np.array([[(x + e * w_, y - .022 * (1 - e * e), z) for e in np.linspace(-1, 1, 9)] for y, z, w_ in S]), g, lm=0, two=True)
        for t in np.linspace(0, 6.283, 7)[:-1]: c0 = np.array([x + .070, .575, -.008]); q = np.array([math.cos(t), math.sin(t) * .95, -math.sin(t) * .32]); p = np.array([-math.sin(t), math.cos(t) * .95, -math.cos(t) * .32]); k.add([c0 + q * .008, c0 + q * .024 + p * .008, c0 + q * .040, c0 + q * .024 - p * .008], [[0, .3, 1]] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'cl#7fae3a', lm=0)
        k.tube([(x - .176, .53, .22), (x, .535, .30), (x + .176, .53, .22)], .014, d, n=6); k.tube([(x - .17, .33, .275), (x - .12, .16, .33), (x + .12, .16, .33), (x + .17, .33, .275)], .008, a, n=5)
    k.solid((-.42, 0, -.28), (.42, .95, .42))
# ── 2004: what one sees of it from the long room ──
def recorder(k):
    """a radio with a cassette deck, 34 cm wide, its front to +z: a pale top, a dark face, two round speakers, one of them with a red ring, a pale scale between them"""
    k.box(-.170, 0, -.055, .170, .125, .055, 'pl#23262b', r=.008); k.box(-.172, .118, -.058, .172, .156, .060, 'pl#dfe2df', r=.010)
    for x, c in ((-.112, 'b8453a'), (.112, '8d949b')): k.cyl((x, .060, .052), (x, .060, .0585), .046, 'pl#' + c, n=22); k.cyl((x, .060, .055), (x, .060, .0600), .035, 'mt#17181a', n=22)
    k.box(-.052, .070, .054, .052, .104, .0578, 'pl#b9c2c8', r=.002, lm=0); k.box(-.046, .018, .054, .046, .060, .0572, 'gl#3c4350', r=.002, lm=0); [k.box(-.050 + i * .018, .1555, .010, -.036 + i * .018, .162, .030, 'pl#aab0b3', r=.001, lm=0) for i in range(6)]
def sillplant(k):
    """a small pot with broad pale-green leaves between the window's iron and its casements"""
    k.lathe([(.001, 0), (.040, 0), (.054, .080), (.050, .080), (.040, .020)], 'mt#a8583a', 16); k.disc(.050, .070, 'mt#4a3a2c', 14); g = rng(148)
    for i in range(13): a = i * 2.39996; e = g.uniform(.25, 1.1); d = nrm(np.array([math.cos(a) * math.cos(e), math.sin(e), -math.sin(a) * math.cos(e) * .55])); L = g.uniform(.09, .16); k.tube([(0, .075, 0), tuple(np.array([0, .085, 0]) + d * L * .6)], .0022, 'mt#6f9a48', n=4); leaflet(k, np.array([0, .085, 0]) + d * L * .55, d + [0, .15, 0], L * .72, L * .26, ('9cc46a', '86b456', 'b0d27e')[i % 3])
def seen2004(k, p):
    """the refrigerator in the corner by the window, its door to the way in, a carton on it (in 2004 a radio); a cupboard beside it along the west wall with what stood on that; the table with its chairs"""
    c, e = ('a9c4d2', 'b8d0dc'); x0, x1, z1 = -1.62, -1.02, 15.20
    k.box(x0, .04, 14.68, x1, 1.55, z1, 'gl#' + c, r=.016)
    for a, b in ((.06, 1.02), (1.04, 1.545)): k.box(x0 + .003, a, 14.62, x1 - .003, b, 14.68, 'gl#' + e, r=.016); k.box(x1 - .055, (a + b) / 2 - .10 if a < 1 else a + .04, 14.598, x1 - .035, (a + b) / 2 + .12 if a < 1 else a + .24, 14.622, 'chrome', r=.004, lm=0)
    k.solid((x0, 0, 14.6), (x1, 1.8, z1)); late = p == 'c2004'
    if late:                                                                                    # 19/10/2004, seen through two doorways: a radio with a pale top on it, the cupboard as high as one's hip and grey, a plant in the window
        with k.at(-1.235, 1.55, 14.74, ry=180): recorder(k)
        with k.at(-.80, .955, 15.46): sillplant(k)
    else: k.box(x0 + .06, 1.55, 14.72, x1 - .12, 1.80, z1 - .06, 'pa#b08a5a', r=.004); k.box(x0 + .06, 1.798, 14.93, x1 - .12, 1.803, 14.97, 'pa#c9b48a', lm=0)
    h, m = (.95, 'pl#a9adab') if late else (.78, 'brownw')
    with west(k, XW + .005, 13.98): k.box(-.56, .05, .01, .56, h, .40, m, r=.004, grain='x'); k.box(-.58, h, 0, .58, h + .03, .43, m, r=.006, grain='x'); k.box(-.55, 0, .03, .55, .05, .38, m, lm=0); [(k.box(x - .175, .09, .40, x + .175, h - .04, .414, m, r=.004, grain='y'), k.ball(x + (.14 if i % 2 == 0 else -.14), .45, .424, .010, 'mt#a08a4a', 8, 6)) for i, x in enumerate((-.37, 0, .37))]; k.solid((-.58, 0, 0), (.58, h + .04, .43))
    if late:                                                                                    # what stood on it that day, as far as one sees it over people's heads: green glass, one jar under a red lid, a flask with a bright cap, a blue bag
        with west(k, XW + .005, 13.98, h + .03):
            for x, z, r, h_, c, lid in ((.40, .24, .068, .24, '4f8a5e', 'b03228'), (.24, .16, .060, .20, '3f7a4c', '9aa09a'), (-.36, .20, .062, .22, '3a7046', 'b03228')):
                with k.at(x, 0, z): k.lathe([(.001, 0), (r * .92, 0), (r, .010), (r, h_ * .74), (r * .66, h_ * .90), (r * .66, h_)], 'gl#' + c, 20); k.lathe([(r * .72, h_ * .97), (r * .72, h_ * 1.10), (.001, h_ * 1.11)], 'pl#' + lid, 16)
            with k.at(.05, 0, .17): k.lathe([(.001, 0), (.056, 0), (.058, .008), (.058, .26), (.046, .295), (.032, .31)], 'gl#6f7d58', 20); k.lathe([(.034, .305), (.036, .36), (.030, .375), (.001, .377)], 'steelm', 16)
            with k.at(-.12, .045, .30): plasticbag(k, 0, 0, .12, .24, '2f5fb4')
            k.box(-.22, 0, .20, -.02, .045, .38, 'gl#c9ccc6', r=.006, lm=0)
    else:
        with west(k, XW + .005, 13.98, h + .03):
            for x, r, h_, c in ((-.42, .060, .20, '3f7a4a'), (-.27, .055, .17, '4f8a5a'), (-.14, .062, .22, '3a7046')):
                with k.at(x, 0, .20): k.lathe([(.001, 0), (r * .92, 0), (r, .010), (r, h_ * .74), (r * .62, h_ * .90), (r * .62, h_)], 'gl#' + c, 20); k.lathe([(r * .68, h_ * .97), (r * .68, h_ * 1.10), (.001, h_ * 1.11)], 'pl#b8342a', 16)
            with k.at(.10, 0, .22): k.lathe([(.001, 0), (.060, 0), (.062, .008), (.062, .24), (.050, .275), (.036, .29)], 'gl#b8303a', 20); k.lathe([(.038, .285), (.040, .33), (.034, .345), (.001, .347)], 'gl#e6e4da', 16); k.tube([(.062, .24, 0), (.105, .22, 0), (.108, .12, 0), (.062, .10, 0)], .007, 'steelm', n=6)
            with k.at(.36, 0, .20): plasticbag(k, 0, 0, .12, .25, '3f6fb8')
    table(k, 12.74)
    for x, z, a in ((-1.20, 13.12, 90), (.235, 13.12, -92), (.225, 13.62, -88), (.24, 14.11, -91), (-.48, 14.80, 180)):
        with k.at(x, 0, z, ry=a): chair(k)
    with k.at(-.469, .7505, 13.55, ry=90): tea(k)
