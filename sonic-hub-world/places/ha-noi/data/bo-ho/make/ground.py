"""The ground round the lake, laid over the city's own: what the walks are paved with at each time, lawns behind their kerbs, flower beds, the edge of the water. Shapes from lake.json (the map), the
paving and its dates from pictures (EVIDENCE.md)"""
import sys, os, json, math, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box; from shapely.ops import unary_union; from shapely.prepared import prep; import mapbox_earcut as E
from kit import *; import mats; M = mats.M; G = -13.4; D = json.load(open(os.path.join(HERE, '..', 'lake.json')))
pg = lambda q: Polygon(q[0], q[1:]).buffer(0); lake = pg(D['lake']); shore = pg(D['shore']); lawn = unary_union([pg(q) for q in D['lawn']]); bed = unary_union([pg(q) for q in D['bed']]); full = Polygon(lake.exterior); land = shore.buffer(.03).difference(full); isles = [Polygon(i) for i in lake.interiors]
TREES = np.array(D['trees'], float)
def parts(g): return [p for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > .02]
def shade(X):
    """how much of the light the trees leave on the ground at X (n, 2): 1 in the open"""
    o = np.ones(len(X))
    for i in range(0, len(TREES), 64): d2 = ((X[:, None] - TREES[None, i:i + 64]) ** 2).sum(2); o *= np.prod(1 - .36 * np.exp(-d2 / 22.), 1)
    return np.clip(o, .34, 1)
class Mesh:
    """a heap of triangles in kit.py's own form"""
    def __init__(s): s.P, s.N, s.U, s.K, s.T, s.M, s.D, s.n, s.mats, s.nodes = [], [], [], [], [], [], [], 0, [], []
    def mat(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def node(s, name, **k): s.nodes.append(dict(name=name, at=[0., 0., 0.], **k)); return len(s.nodes) - 1
    def add(s, P, N, U, T, mat, K=None, node=-1):
        P = np.asarray(P, float); T = np.asarray(T, int); s.P.append(P); s.N.append(np.broadcast_to(np.asarray(N, float), P.shape).copy()); s.U.append(np.asarray(U, float)); s.K.append(np.ones((len(P), 3)) if K is None else np.broadcast_to(np.asarray(K, float), P.shape).copy()); s.T.append(T + s.n); s.M.append(np.full(len(T), s.mat(mat))); s.D.append(np.full(len(T), node)); s.n += len(P)
    def done(s): c = lambda a: np.concatenate(a); P = c(s.P); return dict(P=P, N=c(s.N), U=c(s.U), K=c(s.K), T=c(s.T), M=c(s.M), D=c(s.D), C=np.full(len(P), -1), L=np.zeros((len(P), 2)), charts=np.array([[.1, .1, 1.]]), mats=s.mats, nodes=s.nodes, solids=[], lamps=[])
def flat(ms, g, y, mat, node=-1, cell=4., tint=1., turn=0., jitter=.05):
    """a level piece of ground cut into squares, so that the shade can fall off on it"""
    rng = np.random.default_rng(int(g.area * 7) % 9973); c, s = math.cos(turn), math.sin(turn)
    for p in parts(g):
        x0, z0, x1, z1 = p.bounds; pp = prep(p)
        for x in np.arange(math.floor(x0 / cell) * cell, x1, cell):
            for z in np.arange(math.floor(z0 / cell) * cell, z1, cell):
                b = box(x, z, x + cell, z + cell)
                if not pp.intersects(b): continue
                for q in parts(b if pp.contains(b) else p.intersection(b)):
                    R = [np.array(r.coords[:-1]) for r in (q.exterior, *q.interiors)]; X = np.concatenate(R); T = E.triangulate_float64(X, np.cumsum([len(r) for r in R])).reshape(-1, 3).astype(int)
                    if not len(T): continue
                    a = X[T]; u, w = a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]; f = u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0] > 0; T[f] = T[f][:, ::-1]                       # (seen from above)
                    k = shade(X) * tint; k = np.repeat(k[:, None], 3, 1); ms.add(np.stack([X[:, 0], np.full(len(X), y), X[:, 1]], 1), [0, 1, 0], np.stack([X[:, 0] * c - X[:, 1] * s, X[:, 0] * s + X[:, 1] * c], 1), T, mat, k, node)
def rim(ms, ring, y0, y1, w, mat, node=-1, inward=True, step=6., tint=1.):
    """a kerb along a ring: w wide on its inner side (or its outer), from y0 up to y1"""
    P = np.array(ring, float); A = np.roll(P, -1, 0); ar = (P[:, 0] * A[:, 1] - A[:, 0] * P[:, 1]).sum(); P = P if ar > 0 else P[::-1]; L = np.hypot(*(np.roll(P, -1, 0) - P).T); keep = L > .03; P = P[keep]; n = len(P)
    if n < 3: return
    d = np.roll(P, -1, 0) - P; d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1); pr = np.roll(nn, 1, 0); m = nn + pr; m /= np.maximum(np.hypot(*m.T), .35)[:, None]; m = m / np.maximum((m * nn).sum(1), .5)[:, None]; Q = P + m * w * (1 if inward else -1)
    for i in range(n):
        j = (i + 1) % n; a, b, a2, b2 = P[i], P[j], Q[i], Q[j]; l = np.hypot(*(b - a)); o = nn[i] * (-1 if inward else 1); u = [0, l]; K = np.repeat(shade(np.array([a, b, b2, a2]))[:, None], 3, 1) * tint
        top = [(a[0], y1, a[1]), (b[0], y1, b[1]), (b2[0], y1, b2[1]), (a2[0], y1, a2[1])]; t = [[0, 1, 2], [0, 2, 3]] if not inward else [[0, 2, 1], [0, 3, 2]]
        ms.add(top, [0, 1, 0], [(0, 0), (l, 0), (l, w), (0, w)], t, mat, K, node)
        ms.add([(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], [o[0], 0, o[1]], [(0, 0), (l, 0), (l, y1 - y0), (0, y1 - y0)], [[0, 1, 2], [0, 2, 3]] if not inward else [[0, 2, 1], [0, 3, 2]], mat, K[[0, 1, 1, 0]] * .82, node)
        ms.add([(a2[0], y0, a2[1]), (b2[0], y0, b2[1]), (b2[0], y1, b2[1]), (a2[0], y1, a2[1])], [-o[0], 0, -o[1]], [(0, 0), (l, 0), (l, y1 - y0), (0, y1 - y0)], [[0, 2, 1], [0, 3, 2]] if not inward else [[0, 1, 2], [0, 2, 3]], mat, K[[3, 2, 2, 3]] * .82, node)
M.update({'g_hex': dict(map='g_hex', color='#ffffff', tile=[1.35, 1.35], rough=.9), 'g_zig': dict(map='g_zig', color='#ffffff', tile=[1.6, 1.6], rough=.9), 'g_blue': dict(map='g_blue', color='#ffffff', tile=[2.4, 2.4], rough=.9), 'g_fan': dict(map='g_fan', color='#ffffff', tile=[1.6, 1.6], rough=.9), 'g_lawn': dict(map='g_lawn', color='#ffffff', tile=[3.4, 3.4], rough=1.), 'g_bed': dict(map='g_bed', color='#ffffff', tile=[2.6, 2.6], rough=1.), 'g_kerb': dict(map='g_kerb', color='#ffffff', tile=[1.2, 1.2], rough=.9), 'g_flag': dict(map='g_flag', color='#ffffff', tile=[2.4, 2.4], rough=.9)})
# the stretch along Đinh Tiên Hoàng where blue stone was laid in April and May 2010, before the garden with the statue: about 170 m by the papers, where exactly is guessed
BLUE = Polygon([(3655, -1206), (3760, -1206), (3800, -1035), (3695, -1035)]); COURT = Polygon([(3498, -1356), (3546, -1374), (3556, -1362), (3551, -1340), (3536, -1336), (3500, -1338)])
def make():
    ms = Mesh(); walks = land.difference(lawn).difference(bed); court = walks.intersection(COURT); blue = walks.intersection(BLUE); rest = walks.difference(COURT).difference(BLUE); north = rest.intersection(box(3000, -1600, 3480, -1190)); south = rest.intersection(box(3560, -1000, 3900, -700)); mid = rest.difference(box(3000, -1600, 3480, -1190)).difference(box(3560, -1000, 3900, -700)); Y = G + .155
    flat(ms, court, Y, 'g_flag'); flat(ms, mid, Y, 'g_hex')
    a = ms.node('before the red blocks', kind='only', until='2002-12-31'); b = ms.node('red blocks', kind='only', since='2003-01-01'); flat(ms, north, Y, 'g_hex', a); flat(ms, north, Y, 'g_zig', b)               # (his pictures: pale hexagons at Tết 2002, red blocks in 2003)
    a = ms.node('before the blue stone', kind='only', until='2010-05-13'); b = ms.node('the blue stone', kind='only', since='2010-05-14'); flat(ms, blue, Y, 'g_hex', a); flat(ms, blue, Y, 'g_blue', b, turn=math.radians(17))
    a = ms.node('before the fans', kind='only', until='2010-09-30'); b = ms.node('grey fans', kind='only', since='2010-10-01'); flat(ms, south, Y, 'g_hex', a); flat(ms, south, Y, 'g_fan', b)
    for p in parts(lawn.intersection(land.buffer(1))): q = p.buffer(-.16); flat(ms, q, G + .24, 'g_lawn'); [rim(ms, r.coords[:-1], Y - .01, G + .30, .16, 'g_kerb') for r in (p.exterior,)]
    for p in parts(bed.intersection(land.buffer(1))): q = p.buffer(-.16); flat(ms, q, G + .34, 'g_bed'); rim(ms, p.exterior.coords[:-1], Y - .01, G + .30, .16, 'g_kerb')
    # the edge of the water: a coping of pale stone, a hand above the walk
    rim(ms, [c for c in full.exterior.coords[:-1]], G - .6, G + .30, .42, 'g_kerb', inward=False, tint=1.08)
    p = max(isles, key=lambda p: p.area); flat(ms, p.buffer(-.3), G + .16, 'g_flag', cell=3.); rim(ms, p.exterior.coords[:-1], G - .8, G + .30, .35, 'g_kerb')
    p = min(isles, key=lambda p: p.area); c = p.centroid; R = np.array(p.simplify(.4).exterior.coords[:-1]); q = np.random.default_rng(3); rows = []                      # Turtle island: grass that comes down to the water
    for k, y in ((1.02, -1.0), (1.0, -.74), (.965, -.52), (.88, -.34), (.7, -.16), (.42, -.04), (.02, 0.)): X = np.array([c.x, c.y]) + (R - [c.x, c.y]) * k; rows.append(np.stack([X[:, 0], G + y + q.uniform(-.05, .05, len(X)) * (0 < k < .99), X[:, 1]], 1))
    n = len(R); P = np.concatenate(rows); T = np.array([t for j in range(len(rows) - 1) for i in range(n) for a, b in [(j * n + i, j * n + (i + 1) % n)] for t in ([a, b, b + n], [a, b + n, a + n])]); f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T[f[:, 1] < 0] = T[f[:, 1] < 0][:, ::-1]; N = np.zeros_like(P); f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); [np.add.at(N, T[:, k], f) for k in range(3)]; ms.add(P, N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9), P[:, [0, 2]], T, 'g_lawn', np.repeat(np.where(P[:, 1] < G - .6, .5, 1.)[:, None], 3, 1))
    return ms.done()
if __name__ == '__main__':
    import shapeset; m = make(); print(len(m['T']), 'triangles', len(m['P']), 'corners'); from glowpack import Place; pl = Place(m, M, '/home/claude/vb/make/tex', 64, 64, .001); pl.shapes(sys.argv[1], (), {})
