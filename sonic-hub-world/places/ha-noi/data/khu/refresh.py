"""python3 refresh.py : after kerbside.py has changed the city's squares (../city/make): a quarter with a ground of its own carries the whole ground of every square it touches, the city's part with it, as that was when the quarter was laid (lay.py: squares). Here the city's part
is taken over anew from world/city/sq into world/khu/ga.json and thong-nhat.json; the quarters' own ground, and all else in the files, stays as it is. (Laying a quarter again does the same, after squares.mjs; that needs the open map in osm/.)
What stands by the roadways moves with them: at every crossing of the railway the gates, the keeper's hut and the lamps (lines.ngang), the low wall between track and roadway, the walls toward houses, the hoarding of the works at Kim Liên. (Then over.mjs: where the rails lie level in a roadway.)"""
import os, sys, glob, json, math, numpy as np, shapely; from shapely.geometry import LineString, Point, Polygon, box; from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'city', 'make')); import unpack as U; from apart import BREAST; W = os.path.join(HERE, '..', '..', 'world'); TS = 200.
RISE = [0, 13, 2, 16, -75, 12, 10, 5, -3]; NET = {0: 1, 2: 1, 7: 1, 1: 2, 3: 2, 6: 2, 5: 3}; LAWN = 17; UNDER = [8, 17, -4]      # (as in engine/city/work.js; LAWN: a lawn beside a roadway lies in a kerb; UNDER: what lies under all of a quarter's own ground: before it in a square's list is the city's part)
parts = lambda g, least=.25: [p for p in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])) if p.geom_type == 'Polygon' and p.area > least]
def solid(r): p = Polygon(r[0], [h for h in r[1:] if len(h) > 2]) if len(r[0]) > 2 else Polygon(); return p if p.is_valid else p.buffer(0)
def ring(steps): return np.cumsum(np.array(steps, float).reshape(-1, 2), 0) / 100.
def corners(g, o, tol=.04):
    g = g.simplify(tol); rs = []
    for r in [g.exterior, *g.interiors]:
        p = np.round((np.array(r.coords)[:-1] - o) * 100).astype(int); p[(p > 0) & (p < 10)] = 0; p[(p < 20000) & (p > 19990)] = 20000; q = [p[0]]      # (as in engine/city/work.js: seams)
        for v in p[1:]:
            if abs(v - q[-1]).sum() > 2: q.append(v)
        if len(q) > 2: rs.append([int(v) for v in np.diff(np.array(q), axis=0, prepend=[[0, 0]]).ravel()])
        elif r is g.exterior: return None
    return rs
LOW = 6; THIN = 1.3                                                  # (a strip of walk or kerb no broader than THIN between two grounds, neither of which is higher than LOW centimetres: no more than the edge of something that was not there yet)
def thin(p): return 2 * p.area / max(p.length, .01) < THIN
def levelled(own, q):
    """what lies beside a thin strip that year, where that is level with the roadway: its ground, for the strip; none where it is a kerb's height"""
    near = [(q.buffer(.12).intersection(p).area, l) for l, p in own if q.distance(p) < .1]; best = max(near, key=lambda v: v[0], default=None); return best[1] if best and best[0] > .04 * q.length and best[1][2] <= LOW and best[1][0] in (0, 6) else None
# ── beside the railway ──
class Track:
    """a line of corners, by its length"""
    def __init__(s, l): p = np.array(l, float).reshape(-1, 2); d = np.hypot(*np.diff(p, axis=0).T); s.p = p[np.r_[True, d > .01]]; s.S = np.r_[0, np.cumsum(np.hypot(*np.diff(s.p, axis=0).T))]; s.l = LineString(s.p)
    def way(s, x, z): c = s.l.project(Point(x, z)); a, b = (np.array(s.l.interpolate(v).coords[0]) for v in (max(0, c - 1), min(s.l.length, c + 1))); d = (b - a) / np.hypot(*(b - a)); return s.l.interpolate(c).coords[0], d
def spans(road, c, d, o, lo, hi):
    """where the line beside the track, o metres off it, runs over a roadway: from, to, metres along the track from the crossing's middle"""
    at = lambda s: (c[0] + d[0] * s - d[1] * o, c[1] + d[1] * s + d[0] * o); g = LineString([at(lo), at(hi)]).intersection(road); return sorted((min(v), max(v)) for v in ([(x - c[0]) * d[0] + (z - c[1]) * d[1] for x, z in p.coords] for p in getattr(g, 'geoms', [g]) if p.geom_type == 'LineString' and p.length > .3))
def crossings(L, road, built, ever):
    """each crossing: its middle and way; its gates (wide: while the roadways lay in one): on either side of the track the opening they close; a spot off the roadway for the hut and for the two lamps (at Kim Liên, where the quarter has asphalt of its own beside the city's, off that too, in any year: ever)"""
    T = Track(L['sat']); out = []; free = lambda p, r, g=road: not g.intersects(Point(p).buffer(r)) and not built.intersects(Point(p).buffer(r)); at = lambda c, d, s, o: [round(float(c[0] + d[0] * s - d[1] * o), 2), round(float(c[1] + d[1] * s + d[0] * o), 2)]
    for n, (x, z, r) in enumerate(q[:3] for q in L['chan']):
        c, d = T.way(x, z); mid = [v for v in spans(road, c, d, 0, -r - 3, r + 3)] or [(.6 - r, r - .6)]; gates = []
        for a, b in mid:
            e = []
            for o in (2.7, -2.7):
                v = [w for w in spans(road, c, d, o, a - 9, b + 9) if w[1] > a and w[0] < b]; v = min(v, key=lambda w: abs(w[0] + w[1] - a - b)) if v else (a, b); e.append([o, *(round(float(q), 2) for q in (v if v[1] - v[0] < 1.8 * (b - a) + 5 else (a, b)))])
            gates.append(e)
        ends = lambda o0, o1: (min([v[0] for o in np.arange(o0, o1 + .01, .4) for v in spans(road, c, d, o, mid[0][0] - 9, mid[-1][1] + 9) if v[1] > mid[0][0] - 2 and v[0] < mid[-1][1] + 2] + [mid[0][0]]), max([v[1] for o in np.arange(o0, o1 + .01, .4) for v in spans(road, c, d, o, mid[0][0] - 9, mid[-1][1] + 9) if v[1] > mid[0][0] - 2 and v[0] < mid[-1][1] + 2] + [mid[-1][1]]))
        lo, hi = ends(3.6, 6.8); s = 1 if n == 0 or n > 2 else -1; hut = next((p for k in (s, -s) for g in (2.2, 3.2, 4.4, 6) for o in (5.2, 4.6, -5.2) if free(p := at(c, d, hi + g if k > 0 else lo - g, o), 1.9)), None) if n != 4 else None; lamps = []
        for k, o in ((-1, 3.6), (1, -3.6)): lo, hi = ends(min(o, o * 1.05), max(o, o * 1.05)); lamps.append(next((p for r in ((ever, road) if n == 4 else (road,)) for g in (.8, 1.4, 2.2, 3.2, *((4.6, 5.6, 6.6, 7.6) if r is ever else ())) for u in (o, o * .92) if free(p := at(c, d, hi + g if k > 0 else lo - g, u), .3, r)), None))
        q = dict(x=round(float(c[0]), 2), z=round(float(c[1]), 2), dx=round(float(d[0]), 5), dz=round(float(d[1]), 5), gates=gates, hut=hut, lamps=lamps); out.append(q)
        if len(gates) > 1: q['wide'] = [[[gates[0][s][0], gates[0][s][1], gates[-1][s][2]] for s in (0, 1)]]      # (Kim Liên before the works of 2006: one bare breadth of asphalt, closed from end to end)
    return out
def ashore(lines, road, off):
    """a wall along a roadway's edge keeps `off` metres from it: where it would stand on it, or nearer, it bends aside; what lies across a roadway stays"""
    edge = shapely.boundary(road); out = []; moved = 0
    for l in lines:
        g = LineString(np.array(l, float).reshape(-1, 2)).segmentize(1.5); P = np.array(g.coords); M = P.copy()
        for i, p in enumerate(P):
            q = Point(p); inside = road.contains(q); w = q.distance(edge)
            if w > 1.3 if inside else w >= off: continue
            e = np.array(edge.interpolate(edge.project(q)).coords[0]) if edge.geom_type == 'LineString' else np.array(shapely.shortest_line(q, edge).coords[1]); u = (e - p) if inside else (p - e); n = np.hypot(*u)
            if n < .01: continue
            M[i] = e + u / n * off; moved += 1
        out.append([round(float(v), 2) for c in LineString(M).simplify(.03).coords for v in c])
    return out, moved
def beside(D, S):
    """what stands by the roadways in công viên Thống Nhất's quarter, set by the roadways as they lie now"""
    L = D['lines']; near = lambda x0, z0, x1, z1: unary_union([solid(r) for k in S if box(k[0] * TS, k[1] * TS, k[0] * TS + TS, k[1] * TS + TS).intersects(box(x0, z0, x1, z1)) for ty, _, r in U.ground(S[k]) if ty == 0])
    P = np.array(L['sat'], float).reshape(-1, 2); road = near(*(P.min(0) - 40), *(P.max(0) + 40)); shapely.prepare(road); track = LineString(P).buffer(30)
    def paved(when):
        """the roadways by the track as they lay that year, the quarter's own among them (squares)"""
        on, off = [], []
        for k in S:
            b = box(k[0] * TS, k[1] * TS, k[0] * TS + TS, k[1] * TS + TS); own = D['squares'].get(f'{k[0]}_{k[1]}')
            if not b.intersects(track): continue
            if not own: on += [solid(r) for ty, _, r in U.ground(S[k]) if ty == 0]; continue
            for l in next(q for q in own if q[0] <= when < q[1])[2]:
                if l[0] not in (0, 1, 3, 5, 6) or (l[0] and l[2] < 3): continue
                g = Polygon(ring(l[5]) + np.array(k) * TS, [ring(r) + np.array(k) * TS for r in l[6:] if len(r) > 4]).buffer(0); (off if l[0] else on).append(g)
        return unary_union(on).difference(unary_union(off)).intersection(track)
    ever = unary_union([paved(w) for w in (2003.4, 2007.5, 2011.4, 2017.4)]); shapely.prepare(ever)
    L['ngang'] = crossings(L, road, unary_union([Polygon(p / 100. + np.array(k) * TS).buffer(0) for k in S if box(k[0] * TS, k[1] * TS, k[0] * TS + TS, k[1] * TS + TS).intersects(road) for p, h in zip(S[k]['hp'] if isinstance(S[k]['hp'], list) else np.split(S[k]['hp'], np.cumsum(S[k]['hn'].astype(int))[:-1]), S[k]['hh']) if h > 0 and len(p) > 2]), ever); L['go'], a = ashore(L['go'], road, .2); L['tuongnha'], b = ashore(L['tuongnha'], near(3800, 900, 4060, 1260), .2)
    # (the works of 2006 to 2009: the streets that crossed them stayed open; the hoarding lay along, not across them)
    X = near(3560, 1450, 3640, 1510).intersection(box(3560, 1450, 3640, 1510)).buffer(.4); L['raokl'] = [[round(float(v), 2) for c in p.coords for v in c] for l in L['raokl'] for g in [LineString(np.array(l, float).reshape(-1, 2)).difference(X)] for p in getattr(g, 'geoms', [g]) if p.length > 1.5]
    print('  by the roadways:', len(L['ngang']), 'crossings,', a + b, 'corners of walls aside')
def trunks(D, S):
    """the quarter's own trees (x, z, sort, height, throw, from, to): as thick as they are drawn (make/apart.py: BREAST) none comes out over a kerb: in from it, or no higher than there is room for its foot"""
    T = np.array(D['trees'], float).reshape(-1, 7); n = 0; tar = {}
    for k, runs in D['squares'].items():
        o = np.array([int(v) * TS for v in k.split('_')]); L = next((r[2] for r in runs if r[0] <= 2011.5 < r[1]), runs[-1][2]); P = [(l[0], l[2], Polygon(ring(l[5]) + o, [ring(r) + o for r in l[6:] if len(r) > 4]).buffer(0)) for l in L if l[0] != 9]
        tar[tuple(int(v) for v in k.split('_'))] = unary_union([p for ty, _, p in P if ty == 0]).difference(unary_union([p for ty, h, p in P if ty in (1, 4, 5) and h > LOW]))
    for k in {(int(x // TS), int(z // TS)) for x, z in T[:, :2]} & set(S):
        w = np.flatnonzero((T[:, 0] // TS == k[0]) & (T[:, 1] // TS == k[1])); road = unary_union([tar[q] if q in tar else unary_union([solid(r) for ty, _, r in U.ground(S[q]) if ty == 0]) for a in (-1, 0, 1) for b in (-1, 0, 1) for q in [(k[0] + a, k[1] + b)] if q in S]); reach = BREAST[np.minimum(T[w, 2].astype(int) & 31, 20)] * T[w, 3]; d = shapely.distance(road, shapely.points(T[w, :2]))
        for i in np.flatnonzero((d > 0) & (d < reach - .06)):
            t = T[w[i]]; e = np.array(shapely.shortest_line(Point(t[:2]), road).coords[1]); u = (t[:2] - e) / d[i]; to = np.round(e + u * (reach[i] + .08), 1); n += 1
            if road.distance(Point(to)) > reach[i] - .06 and np.hypot(*(np.delete(T[:, :2], w[i], 0) - to).T).min() > 2: T[w[i], :2] = to
            else: T[w[i], 3] = round(max(3., (d[i] + .05) / BREAST[min(int(t[2]) & 31, 20)]), 1)
    if n: D['trees'] = [int(v) if v == int(v) and i % 7 in (2, 5, 6) else round(float(v), 3) for i, v in enumerate(T.ravel())]
    return n
ASIDE = {('den', 3276.48, 759.17): (3278.2, 760.2), ('ghe', 3455.99, 727.21): (3456.6, 729.), ('ghe', 3440.12, 735.7): (3441.2, 737.2), ('ghe', 3282.18, 757.22): (3283.3, 758.9)}      # (a lamp and three benches that thong_nhat.py had set out on a path: onto the shore walk beside it)
def main():
    S = {}; [S.update(U.read(f)) for f in glob.glob(os.path.join(W, 'city', 'sq', '*.bin'))]
    for name in ('ga', 'thong-nhat'):
        f = os.path.join(W, 'khu', name + '.json'); D = json.load(open(f)); n = m = flat = 0
        for k, runs in D['squares'].items():
            kk = tuple(int(v) for v in k.split('_')); o = np.array(kk) * TS; at = [next((i for i, l in enumerate(L) if l[:3] == UNDER), None) for _, _, L in runs]
            if None in at or kk not in S: print('  left as it is:', name, k); continue
            own = unary_union([Polygon((ring(l[5]) if l[0] != 9 else np.reshape(l[5], (-1, 2)) / 100.) + o, [ring(r) + o for r in l[6:] if len(r) > 4]).buffer(0) for l in runs[0][2][at[0]:] if not (l[0] == 9 and len(l) == 7 and l[3] > 1)]);      # (9: the round pool, whose corners are written as they are)
            g = U.ground(S[kk]); road = unary_union([solid(r) for ty, _, r in g if ty == 0]).buffer(.35); rest = []
            for ty, pic, r in g + ([] if any(ty == 8 for ty, _, _ in g) else [(8, 0, [np.array(box(*o, *(o + TS)).exterior.coords)[:-1]])]):
                lay = (11 + pic if pic < 5 else 6 if pic == 5 else 10 + pic) if pic else ty
                for q in parts(solid(r).difference(own)):
                    c = corners(q, o); kerbed = ty == 5 and q.boundary.intersection(road).length > .3
                    if c: rest.append([ty, lay, LAWN if kerbed else RISE[ty], int(ty == 4 or kerbed or abs(RISE[ty]) > 6), NET.get(ty, 0), *c])
            slim = [(i, Polygon(ring(l[5]) + o, [ring(r) + o for r in l[6:] if len(r) > 4]).buffer(0)) for i, l in enumerate(rest) if l[0] in (1, 4, 5) and l[2] > LOW]; slim = [(i, p) for i, p in slim if thin(p)]
            tarred = unary_union([Polygon(ring(l[5]) + o, [ring(r) + o for r in l[6:] if len(r) > 4]).buffer(0) for l in runs[-1][2][at[-1]:] if l[0] == 0]).buffer(.12)      # (the quarter's own roadways as they lie now)
            for run, u in zip(runs, at):
                m += u; mine = run[2][u:]; R = list(rest); mines = [(l, Polygon(ring(l[5]) + o, [ring(r) + o for r in l[6:] if len(r) > 4]).buffer(0)) for l in mine if l[0] not in (8, 9)] if slim else []
                for i, p in slim:
                    b = levelled(mines, p)
                    if b: R[i] = [*b[:5], *rest[i][5:]]; flat += 1; continue
                    # (a long strip that only for a part of its length had the quarter's roadway on its one side in those years and the city's on the other, where something else lies now: that part of it was roadway)
                    for l, q in mines if run is not runs[-1] else ():
                        if l[0] or p.distance(q) > .1: continue
                        part = [g for g in parts(p.intersection(q.buffer(THIN + .15, cap_style=2, join_style=2)), 1.) if g.boundary.intersection(road).length > 2 and g.boundary.intersection(q.buffer(.12)).length > 2 and g.boundary.intersection(tarred).length < 1]
                        if not part: continue
                        left = [c for g in parts(p.difference(unary_union(part).buffer(.02))) for c in [corners(g, o)] if c]; R[i] = [*rest[i][:5], *left[0]] if left else None; R += [[*rest[i][:5], *c] for c in left[1:]] + [[*l[:5], *c] for g in part for c in [corners(g, o)] if c]; flat += 1; break
                R = [r for r in R if r]; run[2] = R + mine; n += len(R)
        if name == 'thong-nhat': beside(D, S)
        for r in D['rows']:
            to = ASIDE.get((r[0], r[1], r[3]))
            if to: r[1], r[3] = to
        print('  trunks in from a kerb:', trunks(D, S))
        json.dump(D, open(f, 'w'), separators=(',', ':')); print(name, len(D['squares']), 'squares, pieces of the city in them:', m, '→', n, '; strips laid level in the years before what they edge:', flat, ';', os.path.getsize(f) // 1000, 'kB')
if __name__ == '__main__': main()
