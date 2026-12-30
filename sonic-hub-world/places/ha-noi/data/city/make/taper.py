"""what kerbside.py does with a kerb that jumps aside in the middle of a street: the map tells a street in pieces, each of its own breadth, and where a broad one met a narrow one the kerb (of a walk, or of what divides two roadways) stood out at a right angle by half
a metre to four. Here the broad one runs out into the narrow one in a slant, four metres along for each aside: the wedge between them is taken from the roadway and given to whatever stands out there. (Not in the squares where a street that is written down took ground of the map's away: their kerbs were measured.)"""
import math, numpy as np, shapely; from shapely.geometry import Point, Polygon, box
BYHAND = [Polygon([(1196.12, -363.8), (1196.89, -364.2), (1198.4, -361.2), (1197.7, -360.9)]),       # what is roadway, by hand: a spike at the end of the green where Kim Mã begins
          Polygon([(3.9, 4173.4), (10.9, 4174.3), (11.0, 4175.6), (9.1, 4176.1), (3.9, 4174.4)])]     # … and one that a belt far in the south put out into the roadway beside it
WALKED = [Polygon([(21.9, 43.62), (24.15, 43.62), (24.15, 46.1), (22.2, 46.1)])]                   # what is walk, by hand: before the shop at the mouth of alley 34 on Vạn Bảo, where neither the street that is written down nor the estate lays any (from z 46 on it is the street's: drawn/van-bao.txt)
TS = 200.; LEAST, MOST, RUN, SLANT = .4, 4., 2.4, 4.                                                 # (how far aside; how long either straight run beside it must be; metres along for each aside)

def jumps(R, o):
    """where the outline of a roadway does so, in the square at o: [(the wedge, a spot just off the roadway beside the jump)]"""
    out = []
    for p in getattr(R, 'geoms', [R]):
        if p.geom_type != 'Polygon' or p.area < 20: continue
        for r, nice in [(r, e) for r in (p.exterior, *p.interiors) for e in (.12, .22)]:             # (once more with a coarser eye: a corner of a hand's breadth beside the jump hid it)
            c = np.array(shapely.simplify(r, nice).coords)[:-1]; n = len(c)
            if n < 5: continue
            A, B, X, Y = np.roll(c, 1, 0), c, np.roll(c, -1, 0), np.roll(c, -2, 0); u, e, v = B - A, X - B, Y - X; lu, l, lv = (np.maximum(np.hypot(*q.T), 1e-6) for q in (u, e, v)); s = (u[:, 0] * e[:, 1] - u[:, 1] * e[:, 0]) / lu
            for i in np.flatnonzero((l > LEAST) & (l < MOST * 1.6) & (lu > RUN) & (lv > RUN) & ((u * v).sum(1) / lu / lv > .93) & (np.abs(s) > LEAST) & (np.abs(s) < MOST) & (np.abs(s) / l > .5) & (B >= o).all(1) & (B < o + TS).all(1)):
                a, b, x = u[i] / lu[i], B[i], X[i]; d = v[i] / lv[i]; m = (b + x) / 2; q = np.array([-e[i][1], e[i][0]]) / l[i]; q = -q if R.covers(Point(m + q * .1)) else q      # (q: off the roadway)
                left = 1 if R.covers(Point(B[i] - a * min(.5, lu[i] / 2) + np.array([-a[1], a[0]]) * .1)) else -1; wider = s[i] * left < 0      # (does the roadway grow wider past the jump, or narrower)
                L = min(max(SLANT * abs(s[i]), 4.), (lv[i] if wider else lu[i]) - .2); w = Polygon([b, x, x + d * L]) if wider else Polygon([x, b, b - a * L])
                if w.is_valid and w.area > .05 and R.intersection(w).area > .92 * w.area and not any(w.intersects(v) for v, _ in out): out.append((w, Point(m + q * .15)))
    return out

def recede(S, G, road, around, known, told, solid, polys, off, one, lay):
    """a house known by itself (known: by its middle; fronts.json, fronts.js, khu/pho.js), off its pictures, stays whole where it stands out on a roadway (a street of the old quarter was guessed wider than it is between its houses): there the roadway gives way, to a walk of a stride before the house, but not nearer to a street's middle line than a car needs"""
    Z = []; n = 0; cut = {}; grid = lambda p: polys(shapely.set_precision(p, .05)); rings = lambda p: [np.array(p.exterior.coords)[:-1], *(np.array(h.coords)[:-1] for h in p.interiors if Polygon(h).area > .02)]
    for k, t in S.items():
        if road[k].is_empty or k in told: continue
        o = np.array([k[0] * TS, k[1] * TS]); R = None
        for p in t['hp']:
            q = p / 100. + o
            if not known(q.mean(0)): continue
            R = around(k, road, box(*(o - 20), *(o + TS + 20))) if R is None else R; P = Polygon(q).buffer(0)
            if P.intersection(R).area > .4: Z.append(P.buffer(1., join_style=2)); n += 1
    for z in polys(one(Z).buffer(3, join_style=2).buffer(-3, join_style=2)) if Z else []:
        for k in {(int(x // TS), int(y // TS)) for x in (z.bounds[0], z.bounds[2]) for y in (z.bounds[1], z.bounds[3])}:
            if k in S and k not in told: cut.setdefault(k, []).append(z)
    for k, l in cut.items():
        t = S[k]; a = 0; ways = []
        for m, kd, w in zip(t['wn'], t['wk'], t['ww']):
            p = t['wp'][a:a + m] / 100. + [k[0] * TS, k[1] * TS]; a += int(m)
            if m > 1 and not kd & 24 and kd & 3 != 3: ways.append(shapely.linestrings(p).buffer(min(1.7, w / 20.)))
        X = off(one(l).intersection(road[k]), one(ways)) if ways else one(l).intersection(road[k]); X = one([p for p in polys(X) if p.area > .5])
        if X.is_empty: continue
        near = [(solid(r).distance(X), own) for ty, own, r in G[k] if ty == 1]; o = []; road[k] = off(road[k], X)
        for ty, own, r in G[k]:
            if ty != 0 or not solid(r).intersects(X): o.append((ty, own, r)); continue
            o += [(0, own, rings(e)) for p in polys(off(solid(r), X)) if p.area > .2 for e in grid(p.simplify(.02))]
        o += [(1, min(near)[1] if near else 3, rings(e)) for p in polys(X) for e in grid(p) if e.area > .1]; lay(t, o)
    return n, len(cut)

def spur(p, W, polys, off):
    """does a narrow piece of walk or divider stick out sideways from what it hangs on (a footpath of the map that ran through a divider and out over its kerb), or lie by itself, a few metres long? The tip of a divider, which runs out the way the divider runs, does neither"""
    c = np.array(shapely.minimum_rotated_rectangle(p).exterior.coords)[:4]; a, b = c[1] - c[0], c[2] - c[1]; u, v = (a, b) if np.hypot(*a) > np.hypot(*b) else (b, a); l, w = np.hypot(*u), np.hypot(*v)
    if not 1.2 < l < 8: return False
    on = polys(p.buffer(.08).intersection(off(W, p.buffer(.02))))
    if not on: return l < 4.2 and all(q.area < 1.3 * p.area + .3 for q in polys(W) if q.distance(p) < .02)
    if len(on) > 1 and shapely.union_all(on).buffer(.4).geom_type != 'Polygon': return False           # (it hangs on two: a narrow stretch of a divider)
    m = np.array(shapely.union_all(on).centroid.coords[0]); d = m - np.array(p.centroid.coords[0])
    if np.hypot(*d) < .2 * l: return False
    u = u / l; u = u if u @ d > 0 else -u; e = m + u * .55; g = shapely.linestrings([e - np.array([-u[1], u[0]]) * 4, e + np.array([-u[1], u[0]]) * 4]).intersection(W)      # (how broad what it hangs on is, across the way it points)
    return max([q.length for q in getattr(g, 'geoms', [g]) if q.distance(shapely.points(e)) < .1], default=0) > max(2.4, 2.4 * w)

def stray(S, road, polys, most=600.):
    """small pieces of roadway that hang together with no street and have no way in them: what was left between two houses, or within a divider, of the breadth that a street was guessed to have, and a few bridges that the map bars to wheels. They are walk (an island in a pond: a lawn)"""
    P = polys(shapely.union_all(np.array([p.buffer(.03) for r in road.values() for p in polys(r)]))); P = [p for p in P if p.area < most]; W = []
    for k, t in S.items():
        a = 0
        for m, kd in zip(t['wn'], t['wk']): l = t['wp'][a:a + m] / 100. + [k[0] * TS, k[1] * TS]; a += int(m); m > 1 and not kd & 24 and W.append(shapely.linestrings(l))
    T = shapely.STRtree(W); return [p for p in P if sum(W[i].intersection(p).length for i in T.query(p)) < 3]

def shave(S, G, road, around, solid, polys, off, one, lay, alone=()):
    """slivers of kerb less than two feet wide that stick out into a roadway or lie in it alone, left over where the map's breadths cut a belt or a walk short, are roadway (one of ten metres and more, a foot wide, is a low wall between two roadways, and stays), and so is a spur up to three feet wide that sticks out sideways from a divider;
    and a cut of asphalt less than a stride wide that runs into a walk or between two is walk"""
    up = {k: one([solid(r) for ty, _, r in g if ty in (1, 3, 5, 6)]) for k, g in G.items()}; n = [0, 0]; gone, come = {}, {}; near = lambda k, by=0: box(k[0] * TS - by, k[1] * TS - by, (k[0] + 1) * TS + by, (k[1] + 1) * TS + by)
    grid = lambda p: polys(shapely.set_precision(p, .05)); rings = lambda p: [np.array(p.exterior.coords)[:-1], *(np.array(h.coords)[:-1] for h in p.interiors if Polygon(h).area > .02)]; mine = lambda p, k: k[0] * TS <= p.centroid.x < (k[0] + 1) * TS and k[1] * TS <= p.centroid.y < (k[1] + 1) * TS
    for k in S:
        if road[k].is_empty or up[k].is_empty: continue
        sq = near(k, 24); W = around(k, up, sq).buffer(.03, join_style=2).buffer(-.03, join_style=2); R = around(k, road, sq).buffer(.03, join_style=2).buffer(-.03, join_style=2); W_, R_ = W.buffer(.05), R.buffer(.05)
        for A, B, out, w, least, most in ((W, R_, gone, .28, .04, 20), (R, W_, come, .4, .1, 80)):
            for p in polys(off(A, A.buffer(-w, join_style=2).buffer(w + .02, join_style=2))):
                if p.area < least or (p.length > most and (A is R or p.area > p.length * .12)) or p.area < p.length * .02 or not p.intersects(near(k)) or p.boundary.intersection(B).length < .6 * p.length: continue
                out.setdefault(k, []).append(p.buffer(.03, join_style=2)); n[out is come] += mine(p, k)
        for p in polys(off(W, W.buffer(-.46, join_style=2).buffer(.48, join_style=2))):
            if p.area > .25 and p.length > 2.6 and p.intersects(near(k)) and p.boundary.intersection(R_).length > .6 * p.length and spur(p, W, polys, off): gone.setdefault(k, []).append(p.buffer(.04, join_style=2)); n[0] += mine(p, k)
    for p in alone:                                                                                 # (stray: with the hand's breadth of kerb that a neighbouring square may have of it)
        for k in {(int(x // TS), int(z // TS)) for x, z in p.exterior.coords}:
            if k in S and one([solid(r) for ty, _, r in G[k] if ty == 0]).intersection(p).area > .05: come.setdefault(k, []).append(p.buffer(.03, join_style=2)); n[1] += mine(p, k)
    for p in BYHAND:
        for k in {(int(x // TS), int(z // TS)) for x, z in p.exterior.coords}:
            if k in S and up[k].intersection(p).area > .05: gone.setdefault(k, []).append(p)
    hand = {}
    for p in WALKED:
        for k in {(int(x // TS), int(z // TS)) for x, z in p.exterior.coords}:
            if k in S and road[k].intersection(p).area > .3: hand.setdefault(k, []).append(p)
    for k in {*gone, *come, *hand}:
        X, C = (one(q.get(k, [])).intersection(near(k)) for q in (gone, come)); H = one(hand.get(k, [])).intersection(near(k)); X = off(X, one([C, H])); Q = [solid(r) for _, _, r in G[k]]; o = []; add = {}; bare = []
        for p in polys(C):                                                                          # (of the sort that lies along the most of it)
            l = [(p.buffer(.05).intersection(q).area, i) for i, q in enumerate(Q) if G[k][i][0] in (1, 3, 5, 6) and q.distance(p) < .05]; (add.setdefault(max(l)[1], []) if l else bare).append(p)
        C = one([H, *(p for l in (*add.values(), bare) for p in l)]); road[k] = off(one([road[k], X]), C)
        for i, (ty, own, r) in enumerate(G[k]):
            less = X if ty in (1, 3, 5, 6) else C if ty == 0 else None
            if i not in add and (less is None or not Q[i].intersects(less)): o.append((ty, own, r)); continue
            u = off(Q[i], less) if Q[i].intersects(less) else Q[i]; u = off(one([u, *add[i]]), one([q for j, q in enumerate(Q) if j != i and G[k][j][0] not in (0, 8)])) if i in add else u
            o += [(ty, own, rings(e)) for p in polys(u) if p.area > .2 for e in grid(p.simplify(.02))]
        o += [(0, 0, rings(e)) for p in polys(X) for e in grid(p) if e.area > .02] + [(5, 0, rings(e)) for p in bare for e in grid(p) if p.area > 2] + [(1, 3, rings(e)) for p in polys(H) for e in grid(p)]; lay(S[k], o)
    return n

def taper(S, G, road, around, told, solid, polys, off, one, lay):
    n = 0; cut = {}
    def driven(k):                                                                                  # the middle lines of a square's ways for wheels: no wedge comes to lie over one
        t = S[k]; a = 0; L = []
        for m, kd in zip(t['wn'], t['wk']):
            l = t['wp'][a:a + m] / 100. + [k[0] * TS, k[1] * TS]; a += int(m)
            if m > 1 and not kd & 24 and kd & 3 != 3: L.append(shapely.linestrings(l))
        return shapely.multilinestrings(L) if L else Polygon()
    for k in S:
        if k in told or road[k].is_empty: continue
        o = np.array([k[0] * TS, k[1] * TS]); sq = box(*(o - 12), *(o + TS + 12)); R = around(k, road, sq).buffer(.08, join_style=2).buffer(-.08, join_style=2); rim = sq.boundary; ways = None
        for w, p in jumps(R, o):
            if w.distance(rim) < 1: continue
            if ways is None: ways = driven(k)
            if ways.distance(w) < .3: continue
            whose = next(((ty, own) for q in [k, *((k[0] + a, k[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)] if q in G for ty, own, r in G[q] if ty in (1, 3, 5, 6) and solid(r).contains(p)), (1, 3)); n += 1
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    q = (k[0] + a, k[1] + b); part = w.intersection(box(q[0] * TS, q[1] * TS, (q[0] + 1) * TS, (q[1] + 1) * TS))
                    if q in S and q not in told and part.area > .02: cut.setdefault(q, []).append((part, whose))
    grid = lambda p: polys(shapely.set_precision(p, .05)); rings = lambda p: [np.array(p.exterior.coords)[:-1], *(np.array(h.coords)[:-1] for h in p.interiors if Polygon(h).area > .02)]
    for k, W in cut.items():
        gone = one([w for w, _ in W]); left = list(W); o = []
        for ty, own, r in G[k]:
            Q = solid(r)
            if ty == 0 and Q.intersects(gone): o += [(0, own, rings(e)) for p in polys(off(Q, gone.buffer(.01, join_style=2))) if p.area > .2 for e in grid(p.simplify(.02))]; continue
            mine = [w for w in left if w[1] == (ty, own) and Q.distance(w[0]) < .12]
            if not mine: o.append((ty, own, r)); continue
            left = [w for w in left if w not in mine]; u = one([Q, *[w.buffer(.06, join_style=2) for w, _ in mine]]); u = off(u, one([solid(r2) for t2, _, r2 in G[k] if t2 not in (0, 8) and r2 is not r])); u = off(u, off(one([solid(r2) for t2, _, r2 in G[k] if t2 == 0]), gone))
            o += [(ty, own, rings(e)) for p in polys(u) if p.area > .2 for e in grid(p.simplify(.02))]
        o += [(ty, own, rings(e)) for w, (ty, own) in left for e in grid(w)]; lay(S[k], o); road[k] = off(road[k], gone)
    return n, len(cut)
