"""The ground: the lawns and the paths between them, the plaza, the steps, the terraces, the turning place of the road, the walks that lead round the building's ends, the yards below; and the land's own slopes near by, as the laser survey has them."""
import math, os, json, numpy as np
from shapely.geometry import Polygon, box as Box, MultiPolygon
from shapely.ops import unary_union
from shapely import prepared
import mapbox_earcut as E
import plan as P
from plan import *
from obs import q, ringwall, ringtop, cylwall, MIR, bar
HERE = os.path.dirname(os.path.abspath(__file__)); LAND = json.load(open(os.path.join(HERE, 'land.json')))
HX, HZ, HC = LAND['x0'], LAND['z0'], LAND['c']; HG = np.array(LAND['y'], float) / 100                      # the ground's height on a net of 1.5 m (survey; the building's own floor filled in)
def h(x, z):
    u, v = (np.asarray(x, float) - HX) / HC, (np.asarray(z, float) - HZ) / HC; i = np.clip(np.floor(u).astype(int), 0, HG.shape[1] - 2); j = np.clip(np.floor(v).astype(int), 0, HG.shape[0] - 2); a, b = np.clip(u - i, 0, 1), np.clip(v - j, 0, 1)
    return HG[j, i] * (1 - a) * (1 - b) + HG[j, i + 1] * a * (1 - b) + HG[j + 1, i] * (1 - a) * b + HG[j + 1, i + 1] * a * b
def tri(poly):
    p = poly if isinstance(poly, Polygon) else Polygon(poly); R = [np.array(p.exterior.coords)[:-1]] + [np.array(r.coords)[:-1] for r in p.interiors]; V = np.concatenate(R); T = E.triangulate_float64(V, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s > 0] = T[s > 0][:, ::-1]; return V, T
def drape(g, poly, mat, dy=0., y=None, cell=3., lm=6, uv=None, tint=None, h=h):
    """a piece of ground laid over the land: cut along a net so that it follows it; one chart"""
    poly = poly if hasattr(poly, 'geom_type') else Polygon(poly); poly = poly.buffer(0); X0, Z0, X1, Z1 = poly.bounds; V, T, n = [], [], 0; key = {}
    pr = prepared.prep(poly); cs = [Box(i * cell, j * cell, (i + 1) * cell, (j + 1) * cell) for i in range(int(X0 // cell), int(X1 // cell) + 1) for j in range(int(Z0 // cell), int(Z1 // cell) + 1)] if y is None else [None]
    for c in cs:
        if c is not None and not pr.intersects(c): continue
        k = poly if c is None else c if pr.contains(c) else poly.intersection(c)
        for a in (k.geoms if hasattr(k, 'geoms') else [k]):
            if a.geom_type != 'Polygon' or a.area < 1e-5: continue
            v, t = tri(a); ids = []
            for x, z in v:
                q_ = (round(x, 3), round(z, 3))
                if q_ not in key: key[q_] = len(V); V.append((x, z))
                ids.append(key[q_])
            T += [[ids[i] for i in r] for r in t]
    V = np.array(V); Y = np.full(len(V), y) if y is not None else h(V[:, 0], V[:, 1]) + dy; e = .4
    N = np.tile([0., 1, 0], (len(V), 1)) if y is not None else np.stack([-(h(V[:, 0] + e, V[:, 1]) - h(V[:, 0] - e, V[:, 1])) / 2 / e, np.ones(len(V)), -(h(V[:, 0], V[:, 1] + e) - h(V[:, 0], V[:, 1] - e)) / 2 / e], 1)
    g.add(np.stack([V[:, 0], Y, V[:, 1]], 1), N, V if uv is None else uv(V), np.array(T), mat, V, lm)
    if mat == 'paving' and y is None: g.K[-1] = g.K[-1] * tone(V[:, 0], V[:, 1])[:, None]
TONE = np.load(os.path.join(HERE, 'pave.npz'))
def tone(x, z):
    """how light each piece of the paving is: slab beside slab poured at other times, as the laser saw them (its own light, no shadows; a metre a cell)"""
    F, (ax, az) = TONE['f'].astype(float) / 100, TONE['at']; u, v = np.clip(np.asarray(x) - ax - .5, 0, F.shape[1] - 1.01), np.clip(np.asarray(z) - az - .5, 0, F.shape[0] - 1.01); i, j = u.astype(int), v.astype(int); a, b = u - i, v - j; return F[j, i] * (1 - a) * (1 - b) + F[j, i + 1] * a * (1 - b) + F[j + 1, i] * (1 - a) * b + F[j + 1, i + 1] * a * b
C = lambda c, r, n=40: Polygon([polar(b, r, c) for b in np.linspace(0, 360, n, endpoint=False)])
R = lambda x0, z0, x1, z1: Box(min(x0, x1), min(z0, z1), max(x0, x1), max(z0, z1))
def steps(g, x0, x1, z0, y0, z1, y1, n, mat='step'):
    """a flight that climbs from (z0, y0) to (z1, y1)"""
    dz, dy = (z1 - z0) / n, (y1 - y0) / n; s = np.sign(dz)
    for k in range(n):
        za, zb, ya, yb = z0 + k * dz, z0 + (k + 1) * dz, y0 + k * dy, y0 + (k + 1) * dy; a, b = (x1, x0) if s > 0 else (x0, x1); g.quad((a, ya, za), (b, ya, za), (b, yb, za), (a, yb, za), mat, lm=6); g.quad((a, yb, za), (b, yb, za), (b, yb, zb), (a, yb, zb), mat, lm=6)
def edge():
    """where the paving ends all round, from the look-out by the car park to the building's own foot"""
    return WEST + [(-48.6, 20.0), (-37.2, 20.0), (-37.2, 13.0)] + arc(DOMES['w'], 8.1, 200, 345, 16) + [(-30.0, -1.2), (30.0, -1.2)] + arc(DOMES['e'], 8.1, 15, 90, 10) + [(38.0, -4.0), (36.2, -8.0), (33.0, -10.9), (29.6, -12.4), (26.2, -13.9), (24.2, -15.6), (23.0, -17.1), (21.0, -17.0), (19.8, -17.5), (18.8, -18.2), (17.8, -19.3), (17.1, -21.0), (16.8, -23.4), (16.9, -25.4), (16.9, -27.7), (15.25, -27.6), (14.95, -31.5), (14.6, -36.0), (14.95, -38.3), (16.0, -38.3), (16.0, -40.3), (14.95, -40.5), (14.95, -60.0), (15.0, -79.0), (17.6, -88.0), (19.6, -98.), (20.2, -112.), (16.4, -124.), (15.0, -138.), (17.4, -152.), (21.6, -172.6)]
import shapely
FIRM = Polygon(edge()).buffer(0); NEAR = FIRM.buffer(.8)
def _firm():
    """the paving's own height on the survey's net. A node a good step inside its edge is as surveyed; nearer the edge the net has rounded the paving off into the slope that falls away there (a metre and more), so there, and a little beyond, it goes on as it lies within: each such node the mean of those round it"""
    nz, nx = HG.shape; X, Z = np.meshgrid(HX + HC * np.arange(nx), HZ + HC * np.arange(nz)); p = shapely.points(X.ravel(), Z.ravel()); d = shapely.distance(FIRM.exterior, p); ins = shapely.contains(FIRM, p); d = np.where(ins, d, -d).reshape(nz, nx); sure = d >= 2.6
    from scipy.ndimage import distance_transform_edt; far = distance_transform_edt(~sure) * HC; sure |= (d >= .8) & (far > 4.)          # (a strip too narrow for that: its own middle)
    q = d > -3.6; i = distance_transform_edt(~sure, return_distances=False, return_indices=True); Y = np.where(sure, HG, HG[i[0], i[1]])
    for _ in range(400): m = np.pad(Y, 1, mode='edge'); m = (m[:-2, 1:-1] + m[2:, 1:-1] + m[1:-1, :-2] + m[1:-1, 2:]) / 4; Y = np.where(sure, HG, m)
    return np.where(q, Y, HG)
HP = _firm()
def hp(x, z):
    """the height of the paved ground"""
    u, v = (np.asarray(x, float) - HX) / HC, (np.asarray(z, float) - HZ) / HC; i = np.clip(np.floor(u).astype(int), 0, HP.shape[1] - 2); j = np.clip(np.floor(v).astype(int), 0, HP.shape[0] - 2); a, b = np.clip(u - i, 0, 1), np.clip(v - j, 0, 1)
    return HP[j, i] * (1 - a) * (1 - b) + HP[j, i + 1] * a * (1 - b) + HP[j + 1, i] * (1 - a) * b + HP[j + 1, i + 1] * a * b
def hy(x, z): return float(hp(x, z)) if NEAR.contains(shapely.Point(x, z)) else float(h(x, z))
def curb(g, pts):
    """the low kerb under a railing, and the wall that holds the paving over the slope"""
    for a, b in zip(pts, pts[1:]):
        a, b = np.array(a, float), np.array(b, float); L = float(np.hypot(*(b - a))); n = max(1, int(round(L / 2.4))); d = (b - a) / L; o = np.array([d[1], -d[0]]) * .11
        for i in range(n):
            p, r = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; y0, y1 = hy(*p) + .13, hy(*r) + .13; f = lambda q, s, y: (q[0] + s * o[0], y, q[1] + s * o[1])
            for s in (1, -1): k = [f(p, s, y0 - (.15 if s == IN else 2.2)), f(r, s, y1 - (.15 if s == IN else 2.2)), f(r, s, y1), f(p, s, y0)]; g.quad(*(k if s < 0 else [k[1], k[0], k[3], k[2]]), 'step', lm=6)
            g.quad(f(p, -1, y0), f(r, -1, y1), f(r, 1, y1), f(p, 1, y0), 'step', lm=6)
IN = -1
def skirt(g, poly, h, deep, mat='step'):
    """the edge of the paving, a hand and more down into the ground: beside the road, a bed or a lawn that lies lower nothing is seen under it"""
    for a in (poly.geoms if hasattr(poly, 'geoms') else [poly]):
        for k, c in enumerate([a.exterior, *a.interiors]):
            q_ = np.array(c.segmentize(3.).coords); q_ = q_ if c.is_ccw == (k == 0) else q_[::-1]; y = h(q_[:, 0], q_[:, 1])          # (its inside to the left in (x, z): its outside is what the face looks at)
            for i in range(len(q_) - 1): (x0, z0), (x1, z1) = q_[i], q_[i + 1]; np.hypot(x1 - x0, z1 - z0) > .05 and g.quad((x1, y[i + 1] - deep, z1), (x0, y[i] - deep, z0), (x0, y[i], z0), (x1, y[i + 1], z1), mat, lm=4)
def flat(g):
    L = {k: Polygon(v).buffer(0) for k, v in lawns().items()}; rd = Polygon(road()).buffer(0).difference(Polygon(ISLAND).buffer(0)); isl = Polygon(ISLAND).buffer(0); bed = C(RING, BED); beds = [R(*b) for b in BEDS]; circ = C(CIRC, CR)
    grass = unary_union(list(L.values()))
    # everything a foot may tread between the slopes: what is not lawn, bed or road is paved
    W = Polygon(edge()).buffer(0)
    pave = W.difference(unary_union([grass, rd, isl, bed] + beds + [R(-11.2, -8.6, 9.2, -.9), R(-7.0, -11.4, 4.6, -8.4)]))
    for k in L: drape(g, L[k], 'turf' if k == 'w' else 'grass', .015, lm=5)
    drape(g, pave, 'paving', 0., lm=6, cell=1.5, h=hp); skirt(g, pave, hp, .45); drape(g, rd, 'asphalt', -.10, lm=4); drape(g, isl, 'soild', .06, lm=4, cell=1.5); drape(g, bed, 'trail', .03, lm=5); [drape(g, b, 'soild', .02, lm=5) for b in beds]
    ed = np.array(Polygon(road()).buffer(0).exterior.coords)                          # the road's kerb, painted red along the turning place
    def kerb(P_, mat, out):
        for a, b in zip(P_, P_[1:]):
            if np.hypot(*(b - a)) < .05: continue
            m = max(1, int(np.hypot(*(b - a)) / 3)); t = np.linspace(0, 1, m + 1)
            for t0, t1 in zip(t, t[1:]): p, r = a + (b - a) * t0, a + (b - a) * t1; g.add(*bar((p[0], h(*p) - .04, p[1]), (r[0], h(*r) - .04, r[1]), .08, .07), mat)
    kerb(np.array([p for p in road()[:12]]), 'red', 1); kerb(np.array(ISLAND + ISLAND[:1]), 'red', 1)
    # the flights before the doors, the broad landing between them
    x0, x1 = -10.6, 8.7; steps(g, -7.0, 4.6, -11.4, .06, -8.5, PLAT, 7); g.panel((x0, PLAT, -4.95), (1, 0, 0), (0, 0, -1), x1 - x0, 3.55, 'paving', lm=6, uv0=(x0, 0)); steps(g, PAV[0][1], PAV[1][0], -4.95, PLAT, -3.35, P.LAND, 4); g.panel((PAV[0][1], P.LAND, HALL[1] + .6), (1, 0, 0), (0, 0, -1), PAV[1][0] - PAV[0][1], HALL[1] + .6 + 3.35, 'paving', lm=6, uv0=(0, 0))
    g.panel((x0, -.2, -8.5), (0, 0, 1), (0, 1, 0), 3.6, PLAT + .2, 'wall', lm=8); g.panel((x1, -.2, -4.9), (0, 0, -1), (0, 1, 0), 3.6, PLAT + .2, 'wall', lm=8)
    for a, b in ((x0, -7.0), (4.6, x1)): g.box(a, -.1, -8.75, b, 1.46, -8.35, 'wall', skip='y', r=.02, lm=8)                                     # low walls before the landing's two ends
    for s in (-7.25, 4.6): g.extrude([(s, -11.6), (s + .25, -11.6), (s + .25, -8.5), (s, -8.5)], -.1, .62, 'wall', lm=8)
    for x in (-7.12, 4.72): [g.cyl((x, .55, z), (x, .55 + .88, z), .021, 'rail', n=6) for z in (-11.4, -10.0, -8.7)]; g.tube([(x, 1.43, -11.5), (x, 1.43, -10.), (x, 1.93, -8.6)], .024, 'rail', 6)
def side(g, w=False):
    """what lies beside the building on the east; in a glass, on the west: the walk round the dome's foot, the terrace, the slope up to the promenade"""
    c = DOMES['e']; x1 = 29.35 if not w else 35.0
    # the walk that climbs round the foot of the stairs from the plaza to the terrace, between two low walls
    b0, b1, n = 24., 178., 26; b = np.linspace(b0, b1, n + 1); y = np.interp(b, [24, 60, 105, 150, 178], [.42, .72, 1.02, 1.45, TERR]); ringtop(g, c, 5.15, 7.95, b0, b1, y, 'paving', n, uv=False); cylwall(g, c, 7.95, b0, 40.5, -.5, np.interp(np.linspace(b0, 40.5, 7), b, y), 'step', 6, lm=6); a_, d_ = polar(b0, 5.15, c), polar(b0, 7.95, c); g.quad((d_[0], -.5, d_[1]), (a_[0], -.5, a_[1]), (a_[0], y[0], a_[1]), (d_[0], y[0], d_[1]), 'step', lm=6)          # (its first step and its side, until the low wall begins)
    ringwall(g, c, 7.95, 8.30, 40., 160., np.interp(np.linspace(40, 160, 21), [40, 160], [-.6, -1.6]), np.interp(np.linspace(40, 160, 21), [24, 60, 105, 150, 178], [.42, .72, 1.02, 1.45, TERR]) + .92, 'wall', n=20)
    # where the stairs round the dome begin: four steps and a landing beside the wing's end (GUESSED: no picture of his shows their foot; the survey has the first tread at 1.0 m)
    drape(g, Polygon([(29.42, -1.18), (30.95, -1.18)] + arc(c, 8.62, 17.5, 26, 4) + arc(c, 7.1, 26, 14, 5) + [(30.55, -1.0), (30.55, -1.15)]).buffer(0), 'paving', 0., lm=6); g.panel((29.42, 1.0, .02), (1, 0, 0), (0, 0, -1), .82, 1.27, 'step', lm=6); steps(g, 29.42, 30.24, -2.65, .40, -1.25, 1.0, 4)
    g.box(30.24, -.1, -2.75, 30.52, 1.36, -.86, 'wall', skip='y', r=.02, lm=8); g.box(30.20, 1.36, -2.79, 30.56, 1.44, -.84, 'white', lm=0)
    # the terrace, its walls
    z0, z1 = ZS, 26.2; g.panel((XM, TERR, z1), (1, 0, 0), (0, 0, -1), x1 - XM, z1 - z0, 'old', lm=7, uv0=(XM - 25.4, 19.4 - z1))          # (old grey cement, a third as light as the walls, its joints filled white; where they run: 1585)
    for a in ((XM + (2.6 if not w else 0), z1 - .02, x1 + .3, z1 + .38), (x1 - .02, z0 + 1.6 if not w else z0 + 8.2, x1 + .36, z1 + .3)): g.box(a[0], -2.6 if not w else -1.8, a[1], a[2], 2.48, a[3], 'wall', skip='y', lm=8); g.box(a[0] - .05, 2.48, a[1] - .05, a[2] + .05, 2.62, a[3] + .05, 'white', r=.02, lm=8)
    if w:                                                                           # (the west terrace: closed toward the plaza, its flight between two cheeks: guessed)
        steps_x(g, x1, x1 + 1.2, z0 + 1.0, z0 + 8.0, TERR, .42, 6)
        for a in ((31.3, z0 - .36, x1 + .36, z0), (x1 - .02, z0, x1 + .36, z0 + 1.0)): g.box(a[0], -1.8, a[1], a[2], 2.48, a[3], 'wall', skip='y', lm=8); g.box(a[0] - .05, 2.48, a[1] - .05, a[2] + .05, 2.62, a[3] + .05, 'white', r=.02, lm=8)
        for za, zb in ((z0 + .80, z0 + 1.0), (z0 + 8.0, z0 + 8.22)): g.box(x1 + (.36 if za < z0 + 2 else -.02), -.8, za, x1 + 1.35, 1.05, zb, 'wall', skip='y', lm=8)
    # the slope beside the middle block up to the promenade's level, its low wall and rail
    if not w:
        x0, xr = XM, XM + 1.32; y = lambda z: 2.2 if z < 13.4 else float(np.interp(z, [13.4, 21.2], [2.2, TERR])); zs = [ZS, 13.4, 15.4, 17.4, 19.4, 21.2]
        for a, b_ in zip(zs, zs[1:]): g.quad((x0, y(b_), b_), (xr, y(b_), b_), (xr, y(a), a), (x0, y(a), a), 'old', lm=7); g.quad((xr + .16, TERR, b_), (xr + .16, TERR, a), (xr + .16, y(a) + .06, a), (xr + .16, y(b_) + .06, b_), 'white', lm=8); g.quad((xr, y(b_) + .06, b_), (xr + .16, y(b_) + .06, b_), (xr + .16, y(a) + .06, a), (xr, y(a) + .06, a), 'white', lm=0)
        for z in (12.4, 13.6, 14.8, 16.2, 17.6, 19.2, 20.9): g.cyl((xr + .08, y(z), z), (xr + .08, y(z) + .92, z), .024, 'rail', n=6)
        g.tube([(xr + .08, y(z) + .92, z) for z in (12.3, 13.4, 17.3, 21.0)], .026, 'rail', 6); g.tube([(xr + .02, y(z) + .80, z) for z in (12.3, 13.4, 17.3, 21.0)], .018, 'rail', 6)
    # from the terrace round the drum's shoulder to the promenade
    A = 60.; k = arc(GD, PR2 + .02, A + 6, 82, 8); p = Polygon([(XM, 26.1), (XM + 2.62, 26.1), (XM + 2.7, 30.0), (17.4, 32.4)] + arc(GD, 17.58, 82.6, 82.4, 2) + arc(GD, PR2 - .15, 82., 50., 14)).buffer(0).intersection(R(5., 26.1, 30., 40.)); p = max(p.geoms, key=lambda q_: q_.area) if hasattr(p, 'geoms') else p; v, t = tri(p); Y = np.interp(v[:, 1], [26.1, 30.2], [TERR, PROM]); g.add(np.stack([v[:, 0], Y, v[:, 1]], 1), np.tile([0, 1., 0], (len(v), 1)), v, t, 'paving', v, 7)
    for (xa, za), (xb, zb) in (((XM + 2.62, 26.3), (XM + 2.7, 30.0)), ((XM + 2.7, 30.0), (16.95, 32.3))): d = np.hypot(xb - xa, zb - za); ry = -math.degrees(math.atan2(zb - za, xb - xa)); m = g.at(xa, 0, za, ry=ry); m.__enter__(); g.box(-.05, -2.6, -.36, d + .05, 3.18, 0, 'wall', skip='y', lm=8); g.box(-.1, 3.18, -.41, d + .1, 3.31, .05, 'white', r=.02, lm=8); m.__exit__(None, None, None)
def steps_x(g, x0, x1, z0, z1, y0, y1, n):
    """a flight that goes down from x0 to x1"""
    dx, dy = (x1 - x0) / n, (y0 - y1) / (n + 1)
    for k in range(n): a, b, y = x0 + k * dx, x0 + (k + 1) * dx, y0 - (k + 1) * dy; g.quad((a, y, z1), (b, y, z1), (b, y, z0), (a, y, z0), 'step', lm=6); g.quad((a, y, z1), (a, y, z0), (a, y + dy, z0), (a, y + dy, z1), 'step', lm=6)
    g.quad((x1, y1, z1), (x1, y1, z0), (x1, y1 + dy, z0), (x1, y1 + dy, z1), 'step', lm=6)
def below(g):
    """the yards that are looked down on: the café's terrace east of the great dome, the road under the west plaza"""
    drape(g, Polygon([(15.0, 26.4), (30.2, 26.4), (33.4, 20.0), (35.0, 24.0), (33.0, 34.0), (30.4, 44.0), (12.0, 44.0), (9.2, 46.2)] + arc(GD, PR2, 140, 86, 8)).buffer(0), 'paving', .02, lm=3); drape(g, R(-57.0, -40.0, -49.0, 28.0), 'asphalt', .02, lm=2)
    g.box(-49.0, -5.0, -35.4, -48.5, 1.28, 20.4, 'wall', skip='y', lm=5); g.box(-49.0, -5.0, 19.9, -37.4, 1.28, 20.4, 'wall', skip='y', lm=5)
def build(g):
    flat(g); side(g); below(g); curb(g, WEST)
    with g.at(m=MIR): side(g, True)
