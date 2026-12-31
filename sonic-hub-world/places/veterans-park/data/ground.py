"""The ground: the lawn with its dry patches, the walks, the slabs under the tables, the strip down to the lower road, that road and its walk by the sea, the bank and the sand under it, the car park above."""
import math, os, numpy as np
from shapely.geometry import Polygon, LineString, MultiPolygon, Point, box as Box
from shapely.ops import unary_union
from shapely import affinity
import plan as P
from plan import h, Y, L
from land import drape, bar, along
R = lambda x0, z0, x1, z1: Box(min(x0, x1), min(z0, z1), max(x0, x1), max(z0, z1)); poly = lambda n: Polygon(L[n]).buffer(0)
def aside(line, d):
    """a line moved d metres to its right (seen from above, the way it runs)"""
    Q, t = along(line, 3.); return np.stack([Q[:, 0] - t[:, 1] * d, Q[:, 1] + t[:, 0] * d], 1)
def between(a, b): return Polygon(np.concatenate([a, b[::-1]])).buffer(0)
S2N = lambda l: l if l[0][1] > l[-1][1] else l[::-1]                                     # (every line along the shore runs from south to north: its right hand is inland)
RAIL, SHORE = S2N(L['walk']), S2N(L['shorewalk']); RAIL = [(x - .42, z) for x, z in RAIL if z > -43]; NEAR = [p for p in SHORE if p[1] < 112]
ALL = R(-84, -66, 96, 159)
PROM = between(aside(RAIL, .38), aside(RAIL, 2.25)); VERGE = between(aside(RAIL, -3.1), aside(RAIL, .38)); SHOREWALK = LineString(SHORE).buffer(1.95, cap_style=2)
ROAD = between(aside(SHORE, 1.95), aside([p for p in RAIL if p[1] < 109], -3.1)).union(LineString(L['road'][-6:]).buffer(5.2)).union(LineString([(-19, 118), (-12.6, 128), (-6, 138), (3, 144.5), (20, 148.6), (60, 149), (70, 149)]).buffer(4.6)).difference(SHOREWALK.buffer(.02))
def slab(t):
    x, z, a, b = t; w, l = P.SLAB; return affinity.translate(affinity.rotate(R(-w / 2, -l / 2, w / 2, l / 2), a, origin=(0, 0)), x, z)          # (a: from north, clockwise; z runs south, so shapely's turn is the same)
SLABS = [slab(t) for t in P.TABLES]; HATCH = [affinity.translate(affinity.rotate(R(-.62, -.42, .62, .42), 28), -5.6, 57.2), affinity.translate(affinity.rotate(R(-.5, -.35, .5, .35), 10), -9.3, 43.2)]
PADS = [affinity.translate(affinity.rotate(R(-.75, -1.35, .75, 1.35), a - 270, origin=(0, 0)), x, z) for x, z, a in P.BENCHES]
TREEPLAZA = Polygon([(-18.6, 105.6), (-14.4, 102.6), (-10.6, 107.4), (-14.6, 110.6)])                             # the paved corner with the tree in its grate (IMG_7869)
WALK = unary_union([LineString(L[n]).buffer(w / 2, cap_style=2 if n not in ('main',) else 1, join_style=1) for n, w in P.WALKS.items()] + [PROM, Polygon(L['star']).buffer(1.1), Polygon(L['table']).buffer(1.2), TREEPLAZA, R(-9, 104, -1.6, 113.5).intersection(Polygon([(-10, 118), (-15, 110), (-9.4, 104), (-1, 104), (-1, 110)]))])
KIDS, KIDS2 = poly('kids'), poly('kids2'); LOT = poly('lot').union(LineString([(-10, 124), (-1, 120.5), (9, 114.5)]).buffer(4.2)).union(R(83, 95, 90, 112)); ELKS = poly('elks'); BUILT = unary_union([poly('library').buffer(.0), poly('wc'), poly('senior'), ELKS])
ISLES = [R(25, 103.6, 78, 105.2), Polygon([(22, 105), (26, 102.6), (37, 102.6), (37.6, 110), (24, 110)]), Polygon([(73, 103), (79.4, 103), (80, 110.4), (73, 110.4)]), R(4, 121.4, 62, 123.4), Polygon([(-1.2, 117.5), (7.6, 118), (7.6, 128), (.6, 128)]), Polygon([(61, 116), (69, 117.6), (68, 128), (61, 128)]), R(33.6, 123, 38, 128)]
KERBS = unary_union(ISLES); GRASSISLE = unary_union([ISLES[1], ISLES[2], ISLES[4], ISLES[5]]).buffer(-.2)
STREET = Polygon([(96, 100), (72, 146), (60, 159), (96, 159)]).union(R(118, -66, 150, 159)).intersection(ALL)
NORTHROAD = LineString([(-80, -106), (-40, -97), (0, -98), (40, -78), (70, -66), (110, -60)]).buffer(9).intersection(ALL)
FIGBED = Polygon([(-20.4, 21.2), (-17.6, 22.2), (4.8, 22.0), (6.6, 20.8), (8.4, 11.0), (8.6, 2.6), (-2.2, 2.0), (-14.0, 2.0), (-25.2, 13.0)])          # roots and dead leaves, no grass
WESTYARD = between(aside([p for p in RAIL if p[1] < 24], 2.25), np.array([(-25.6, 22), (-25.6, -40)]))
LAWN = Polygon(L['walk']).buffer(0)
def lawn():
    west = aside(RAIL, 2.25); P_ = Polygon(np.concatenate([west, [(-44, -66), (118, -66), (118, 96), (92, 95.5)], [(82, 90), (35, 90.6), (27, 92), (14.6, 97.8), (2.4, 107.6)], [(-6, 110)]])).buffer(0)
    return P_.difference(unary_union([WALK, KIDS, KIDS2, LOT, BUILT, FIGBED, STREET, NORTHROAD, poly('elks').buffer(1.2), R(84, 60, 118, 96)] + SLABS + HATCH + PADS))
_T = np.load(os.path.join(P.HERE, 'lawn.npz')) if os.path.exists(os.path.join(P.HERE, 'lawn.npz')) else None
def dry(x, z):
    """how green or how straw-coloured the lawn is, metre by metre (the public-domain aerial picture's colours beside the lawn's own mean)"""
    if _T is None: return np.ones(len(x))
    F, (ax, az) = _T['f'].astype(float) / 100, _T['at']; u, v = np.clip(x - ax - .5, 0, F.shape[1] - 1.01), np.clip(z - az - .5, 0, F.shape[0] - 1.01); i, j = u.astype(int), v.astype(int); a, b = (u - i)[:, None], (v - j)[:, None]; return F[j, i] * (1 - a) * (1 - b) + F[j, i + 1] * a * (1 - b) + F[j + 1, i] * (1 - a) * b + F[j + 1, i + 1] * a * b
def stalls(g):
    """the car park's lines, as the survey's own light has them"""
    def line(x0, z0, x1, z1, w=.10):
        d = np.array([x1 - x0, z1 - z0]); n = np.array([-d[1], d[0]]) / np.hypot(*d) * w / 2; q = [(x0 + n[0], z0 + n[1]), (x1 + n[0], z1 + n[1]), (x1 - n[0], z1 - n[1]), (x0 - n[0], z0 - n[1])]; k = max(1, int(np.hypot(*d) / 1.5)); A, B, C, D = (np.array(v) for v in q)
        for i in range(k):
            s, t = i / k, (i + 1) / k; c = [A + (B - A) * s, A + (B - A) * t, D + (C - D) * t, D + (C - D) * s]; c = [(p[0], Y(*p) + .012, p[1]) for p in c]; n_ = np.cross(np.subtract(c[1], c[0]), np.subtract(c[3], c[0])); g.quad(*(c if n_[1] > 0 else c[::-1]), 'line', lm=0)
    for x in np.arange(27.4, 82, 2.62): line(x, 90.9, x, 96.0)
    for x in np.arange(39.2, 73, 2.62): line(x, 105.4, x, 110.6)
    for x in np.arange(9.0, 61, 2.62): line(x, 116.0, x, 121.3)
    for x in np.arange(9.0, 58, 3.1): line(x + 2.6, 123.5, x, 128.4); line(x + 2.6, 134.0, x, 139.0)
    Q, t = along([p for p in SHORE if -40 < p[1] < 106], 3.35)                                          # beside the lower road the cars stand aslant, their noses to the sea
    for (x, z), (a, b) in zip(Q, t): n = np.array([-b, a]); f = np.array([a, b]); p = np.array([x, z]) + n * 2.0; q = p + n * 4.3 + f * 2.7 * (-1); line(*p, *q)
def kerb(g, pts, mat='kerb', top=.15, w=.09, step=2.5):
    Q, _ = along(pts, step)
    for a, b in zip(Q, Q[1:]): g.add(*bar((a[0], Y(*a) + top / 2 - .04, a[1]), (b[0], Y(*b) + top / 2 - .04, b[1]), w, top / 2 + .04), mat)
def rim(g, shape, mat, dy, deep=.14, step=2.5):
    """the side of a slab that stands a little out of the grass"""
    for q in (shape.geoms if hasattr(shape, 'geoms') else [shape]):
        for ring in [q.exterior] + list(q.interiors):
            c = np.array(ring.coords); c = c if (ring.is_ccw) == (ring is q.exterior) else c[::-1]
            for a, b in zip(c, c[1:]):
                n = max(1, int(np.hypot(*(b - a)) / step))
                for k in range(n): p, r = a + (b - a) * k / n, a + (b - a) * (k + 1) / n; y0, y1 = Y(*p) + dy, Y(*r) + dy; g.quad((p[0], y0 - deep, p[1]), (r[0], y1 - deep, r[1]), (r[0], y1, r[1]), (p[0], y0, p[1]), mat, lm=0)
def patch(g, x, z, a, b, turn, mat, dy=.032):
    """a picture with a ragged edge laid over the grass"""
    n = 8; t = math.radians(turn); u = np.linspace(-1, 1, n + 1); U, V = np.meshgrid(u, u); X = x + U * a * math.cos(t) - V * b * math.sin(t); Z = z + U * a * math.sin(t) + V * b * math.cos(t); P_ = np.stack([X, h(X, Z) + dy, Z], -1).reshape(-1, 3); k = n + 1; T = [q for j in range(n) for i in range(n) for q in ([j * k + i, (j + 1) * k + i, (j + 1) * k + i + 1], [j * k + i, (j + 1) * k + i + 1, j * k + i + 1])]; g.add(P_, np.tile([0, 1., 0], (len(P_), 1)), np.stack([U * .5 + .5, V * .5 + .5], -1).reshape(-1, 2), T, mat, lm=0)
def build(g):
    G = lawn(); drape(g, G, 'grass', h, .02, cell=2., lm=5, tint=dry); drape(g, FIGBED.difference(poly('library')), 'mulch', h, .015, cell=2., lm=5)
    drape(g, WALK.difference(unary_union([KIDS, KIDS2, poly('elks'), LOT, NORTHROAD, STREET] + SLABS)), 'paving', h, .035, cell=2., lm=7)
    for s in SLABS + PADS: drape(g, s, 'slab', h, .05, cell=1.5, lm=9); rim(g, s, 'kerb', .05)
    for s in HATCH: drape(g, s, 'slab', h, .045, cell=1.5, lm=9); rim(g, s, 'kerb', .045)
    rim(g, WALK.simplify(.03), 'kerb', .035)
    drape(g, VERGE.difference(LineString(L['stairs']).buffer(1.1)), 'verge', h, .02, cell=1.5, lm=5); drape(g, ROAD, 'asphalt', h, 0., cell=2.5, lm=5); drape(g, SHOREWALK, 'paving', h, .13, cell=2., lm=5)
    drape(g, KIDS, 'rubber', h, .03, cell=2., lm=5); drape(g, KIDS2, 'rubber2', h, .03, cell=2., lm=5)
    lot = LOT.difference(KERBS).difference(unary_union([ROAD, STREET, NORTHROAD])); drape(g, lot, 'asphalt', h, .0, cell=3., lm=4); drape(g, unary_union([ISLES[0], ISLES[3]]), 'paving', h, .14, cell=2.5, lm=3); drape(g, GRASSISLE, 'verge', h, .12, cell=2.5, lm=3); drape(g, KERBS.difference(unary_union([ISLES[0], ISLES[3], GRASSISLE])), 'kerb', h, .14, cell=2.5, lm=0)
    # the sea's side: the bank and the sand; and whatever else the net covers, plain
    sea = Polygon(np.concatenate([aside(SHORE, -1.95), [(-84, -66), (-84, 159), (-20, 159)]])).buffer(0).intersection(ALL).difference(unary_union([SHOREWALK, ROAD])); sand = sea.intersection(Polygon([(-84, -66), (-78, -66), (-68, 20), (-66, 80), (-64, 140), (-62, 159), (-84, 159)])); drape(g, sea.difference(sand), 'bank', h, .0, cell=3., lm=3); drape(g, sand, 'sand', h, .0, cell=3., lm=3)
    rest = ALL.difference(unary_union([G, FIGBED, WALK, VERGE, ROAD, SHOREWALK, KIDS, KIDS2, LOT, sea, BUILT] + SLABS + HATCH + PADS)); st = rest.intersection(unary_union([STREET, NORTHROAD, R(84, 60, 118, 96)])); drape(g, st, 'asphalt', h, .0, cell=4., lm=2); drape(g, rest.difference(st), 'pavedfar', h, .0, cell=4., lm=2)
    for q in P.WORN: patch(g, *q, 'straw')
    for q in P.BARE: patch(g, *q, 'earth')
    stalls(g); kerb(g, aside([p for p in RAIL if p[1] < 109], -3.1)); kerb(g, aside(SHORE, 1.95)); kerb(g, [(1.7, 107.9), (14.4, 98.6), (27, 92.8), (36, 91.2), (60, 90.5), (82, 90.7)], w=.10)
