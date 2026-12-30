"""what kerbside.py does with a kerb that jumps aside in the middle of a street: the map tells a street in pieces, each of its own breadth, and where a broad one met a narrow one the kerb (of a walk, or of what divides two roadways) stood out at a right angle by half
a metre to four. Here the broad one runs out into the narrow one in a slant, four metres along for each aside: the wedge between them is taken from the roadway and given to whatever stands out there. (Not in the squares whose streets are written down: their kerbs were measured.)"""
import math, numpy as np, shapely; from shapely.geometry import Point, Polygon, box
TS = 200.; LEAST, MOST, RUN, SLANT = .4, 4., 2.5, 4.                                                 # (how far aside; how long either straight run beside it must be; metres along for each aside)

def jumps(R, o):
    """where the outline of a roadway does so, in the square at o: [(the wedge, a spot just off the roadway beside the jump)]"""
    out = []
    for p in getattr(R, 'geoms', [R]):
        if p.geom_type != 'Polygon' or p.area < 20: continue
        for r in [p.exterior, *p.interiors]:
            c = np.array(shapely.simplify(r, .12).coords)[:-1]; n = len(c)
            if n < 5: continue
            A, B, X, Y = np.roll(c, 1, 0), c, np.roll(c, -1, 0), np.roll(c, -2, 0); u, e, v = B - A, X - B, Y - X; lu, l, lv = (np.maximum(np.hypot(*q.T), 1e-6) for q in (u, e, v)); s = (u[:, 0] * e[:, 1] - u[:, 1] * e[:, 0]) / lu
            for i in np.flatnonzero((l > LEAST) & (l < MOST * 1.6) & (lu > RUN) & (lv > RUN) & ((u * v).sum(1) / lu / lv > .93) & (np.abs(s) > LEAST) & (np.abs(s) < MOST) & (np.abs(s) / l > .5) & (B >= o).all(1) & (B < o + TS).all(1)):
                a, b, x = u[i] / lu[i], B[i], X[i]; d = v[i] / lv[i]; m = (b + x) / 2; q = np.array([-e[i][1], e[i][0]]) / l[i]; q = -q if R.covers(Point(m + q * .1)) else q      # (q: off the roadway)
                left = 1 if R.covers(Point(B[i] - a * min(.5, lu[i] / 2) + np.array([-a[1], a[0]]) * .1)) else -1; wider = s[i] * left < 0      # (does the roadway grow wider past the jump, or narrower)
                L = min(max(SLANT * abs(s[i]), 4.), (lv[i] if wider else lu[i]) - .2); w = Polygon([b, x, x + d * L]) if wider else Polygon([x, b, b - a * L])
                if w.is_valid and w.area > .05 and R.intersection(w).area > .96 * w.area: out.append((w, Point(m + q * .15)))
    return out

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
