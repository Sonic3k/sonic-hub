"""What the quarters of Hà Nội with a ground of their own are laid out with (thong_nhat.py, ga.py): shapes in the region's metres, each with the years it was there, → the ground of every
square they touch, whole, as the Worker takes it (engine/city/work.js: ground), one set for every stretch of years in which it did not change.

Read from osm/, which is not kept (source.py and squares.mjs fill it): the open map (OpenStreetMap, ODbL) as osm.pkl, the city's own squares unpacked as squares.json."""
import json, math, os, pickle, numpy as np, shapely
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, Point, box
from shapely.ops import unary_union, linemerge
from shapely.affinity import translate
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; SRC = os.environ.get('KHU_SRC', HERE + 'osm/'); TS = 200
A = math.radians(27.3); LAT, LON = 21.0345 - 9.3 / 110574, 105.8175 - 33.6 / 103904; KX, KZ = 103949., 110717.5; F0 = np.array([5.70, 6.32])      # the region's frame (data/city/make/frame.py)
EX = np.array([math.cos(A), math.sin(A)]); EZ = np.array([-math.sin(A), math.cos(A)])
def ll2f(lat, lon): d = np.stack([(np.asarray(lon, float) - LON) * KX, (LAT - np.asarray(lat, float)) * KZ], -1); return np.stack([d @ EX, d @ EZ], -1) + F0
N, W, R = pickle.load(open(SRC + 'osm.pkl', 'rb'))
def way(i): return ll2f(*np.array([N[n][:2] for n in W[i][0] if n in N]).T)
def poly(i): g = Polygon(way(i)); return g if g.is_valid else g.buffer(0)
def ring(*p): g = Polygon(np.array(p, float).reshape(-1, 2)); return g if g.is_valid else g.buffer(0)
def lines(ids): return MultiLineString([way(i) for i in ids])
def path(ids, w, cap=1, smooth=.8):
    """ways as a path so wide, its corners rounded as feet round them"""
    g = lines(ids) if isinstance(ids, (list, tuple, set)) and not hasattr(ids[0], '__len__') else ids; g = g.buffer(w / 2, cap_style=cap, join_style=1, quad_segs=4)
    return g.buffer(smooth, quad_segs=3).buffer(-smooth, quad_segs=3) if smooth else g
def parts(g, least=.25):
    if g.is_empty: return []
    q = [g] if isinstance(g, Polygon) else [p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon)]; return [p for p in q if p.area > least]
def solid(g, least=.25): return MultiPolygon(parts(g, least))
SQ = json.load(open(SRC + 'squares.json'))
def city(k):
    """the ground the city has in a square: [(sort, picture, Polygon)]"""
    t = SQ[k]; i, j = map(int, k.split('_')); o = np.array([i * TS, j * TS]); gp = np.array(t['gp'], float).reshape(-1, 2) / 100; pa = ra = 0; out = []
    for q in range(0, len(t['gt']), 2):
        c, m = t['gt'][q], t['gt'][q + 1]; ty, own = c & 15, c >> 4; rs = []
        for _ in range(m): n = t['gn'][ra]; ra += 1; rs.append(gp[pa:pa + n] + o); pa += n
        g = Polygon(rs[0], [r for r in rs[1:] if len(r) > 2]); out.append((ty, (11 + own if own < 5 else 6) if own else ty, g if g.is_valid else g.buffer(0)))
    if not any(ty == 8 for ty, _, _ in out): out.append((8, 8, box(*o, *(o + TS))))
    return out
RISE = [0, 13, 2, 16, -75, 5, 10, 5, -3]; NET = {0: 1, 2: 1, 7: 1, 1: 2, 3: 2, 6: 2, 5: 3}
class Ground:
    """shapes one over the other: the later one lies on top. add(shape, sort, picture, cm high, edge, net, from, to)"""
    def __init__(s): s.S = []
    def add(s, g, ty, lay=None, y=None, edge=None, net=None, frm=0, to=9999): s.S.append((solid(g), ty, ty if lay is None else lay, RISE[ty] if y is None else y, int(abs(RISE[ty] if y is None else y) > 6 if edge is None else edge), NET.get(ty, 0) if net is None else net, frm, to)); return s
    def at(s, t):
        """what lies there at a moment, no two over each other"""
        out, over = [], Polygon()
        for g, ty, lay, y, edge, net, a, b in reversed(s.S):
            if not a <= t < b: continue
            q = g.difference(over) if not over.is_empty else g; q = solid(q.buffer(0)); over = unary_union([over, g])
            if not q.is_empty: out.append((q, ty, lay, y, edge, net))
        return out, over
def corners(g, o, tol=.04):
    """a polygon as its rings' corners, in cm of the square"""
    g = g.simplify(tol); rs = []
    for r in [g.exterior, *g.interiors]:
        p = np.round((np.array(r.coords)[:-1] - o) * 100).astype(int); q = [p[0]]
        for v in p[1:]:
            if abs(v - q[-1]).sum() > 2: q.append(v)
        if len(q) > 2: rs.append([int(v) for c in q for v in c])
        elif r is g.exterior: return None
    return rs
def rims(S, own, stone):
    """the stones along every step in the ground: where a piece lies higher than the one beside it. stone(high, low) → (picture of its top, how far it stands over the high side in cm, how wide in cm, picture of its face) or None; high, low: (sort, picture, y). → [[picture, top, wide, foot, face, LineString], …], the high side to the left as one goes"""
    P = [(q, (ty, lay, y)) for g, ty, lay, y, edge, net in S for q in parts(g)]; T = shapely.STRtree([q for q, _ in P]); out = {}
    for a, (g, A_) in enumerate(P):
        for b in T.query(g.buffer(.05)):
            h, B = P[b]
            if A_[2] <= B[2] + 6: continue
            s = stone(A_, B)
            if not s: continue
            l = g.boundary.intersection(h.boundary.buffer(.04))
            if l.is_empty: continue
            l = linemerge([q for q in (l.geoms if hasattr(l, 'geoms') else [l]) if q.geom_type == 'LineString' and q.length > .05]) if l.geom_type != 'LineString' else l
            for q in (l.geoms if hasattr(l, 'geoms') else [l]):
                if q.length < .3: continue
                m = q.interpolate(q.length / 2); m2 = q.interpolate(q.length / 2 + .05); d = np.array([m2.x - m.x, m2.y - m.y]); d /= np.linalg.norm(d) + 1e-9
                if not g.buffer(.01).contains(Point(m.x + d[1] * .1, m.y - d[0] * .1)): q = LineString(list(q.coords)[::-1])            # (left of the way, z pointing down the page: the side (dz, -dx))
                out.setdefault((s[0], A_[2] + s[1], s[2], B[2] - 4, s[3]), []).append(q)
    return [[*k, LineString(shapely.simplify(q, .03))] for k, l in out.items() for q in l]
def squares(own, G, times, stone=None, more=None):
    """own: the quarter's piece of the city; times: the moments looked at; more(t) → rims of its own → { i_j: [[first, last, [[sort, picture, y, edge, net, ring, …] | [9, picture, top, wide, foot, face, line], …]], …] }"""
    x0, z0, x1, z1 = own.bounds; out = {}; W_ = []
    for t in times: S, over = G.at(t); W_.append((S, (rims(S, own, stone) if stone else []) + (more(t) if more else [])))
    for i in range(int(x0 // TS), int(x1 // TS) + 1):
        for j in range(int(z0 // TS), int(z1 // TS) + 1):
            b = box(i * TS, j * TS, (i + 1) * TS, (j + 1) * TS); k = f'{i}_{j}'
            if k not in SQ or not own.intersects(b) or own.intersection(b).area < 1: continue
            o = np.array([i * TS, j * TS]); rest = []; mine = own.intersection(b)
            for ty, lay, g in city(k):
                for q in parts(g.difference(own)): rest.append((ty, lay, q))
            seen = []
            for (S, K), t in zip(W_, times):
                L = []; wet = unary_union([g for g, ty, lay, y, *_ in S if ty == 4 or ty == 9 or y <= -100]).buffer(0)
                for ty, lay, g in rest:
                    c = corners(g, o)
                    if c: L.append([ty, lay, RISE[ty], int(ty == 4 or abs(RISE[ty]) > 6), NET.get(ty, 0), *c])
                for q in parts(mine.difference(wet)):                     # what lies under all of it
                    c = corners(q, o)
                    if c: L.append([8, 17, -4, 0, 0, *c])
                for g, ty, lay, y, edge, net in S:
                    for q in parts(g.intersection(mine)):
                        c = corners(q, o)
                        if c: L.append([ty, lay, y, edge, net, *c])
                for pic, top, wide, foot, face, l in K:
                    if not l.intersects(b): continue
                    q = l.intersection(b)
                    for s in (q.geoms if hasattr(q, 'geoms') else [q]):
                        if s.geom_type == 'LineString' and s.length > .1: L.append([9, pic, top, wide, foot, face, [int(v) for c in np.round((np.array(s.coords) - o) * 100) for v in c]])
                seen.append((t, L))
            runs = []
            for (t, L) in seen:
                if runs and runs[-1][2] == L: runs[-1][1] = t
                else: runs.append([t, t, L])
            out[k] = runs
    return out
def spans(times, runs):
    """times: [(from, moment), …]: a set holds from the beginning of its first moment's stretch to the next set's"""
    first = {m: a for a, m in times}; q = [[first[a], None, L] for a, _, L in runs]
    for a, b in zip(q, q[1:]): a[1] = b[0]
    q[0][0] = 0; q[-1][1] = 9999; return q
def packed(L):
    """corners as steps from one to the next: small numbers pack better"""
    def steps(r):
        x = z = 0; q = []
        for i in range(0, len(r), 2): q += [r[i] - x, r[i + 1] - z]; x, z = r[i], r[i + 1]
        return q
    return [[*l[:n], *[steps(r) for r in l[n:]]] for l in L for n in [6 if l[0] == 9 else 5]]
