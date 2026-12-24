"""Walls along a street where no house stands: a yard, a school, an office of state, a park is not open to the pavement in this city. From what fronts.py met on either side of a way → stretches of wall with what kind each is.
kinds: 0 a plastered wall 1 a low wall with iron railings (villas, parks) 2 the yellow wall with pillars of schools and offices of state 3 a hoarding of sheet metal round a building site 4 a low wall and a hedge"""
import numpy as np, shapely, zlib; from shapely.geometry import Polygon, LineString; from shapely.strtree import STRtree; import base as B, years as YR; from frame import *
PLAIN, IRON, STATE, SHEET, HEDGE = range(5)
OPEN = {('amenity', v) for v in ('parking', 'marketplace', 'fuel', 'fountain', 'bus_station', 'cafe', 'restaurant', 'motorcycle_parking')} | {('highway', 'pedestrian'), ('area:highway', 'footway'), ('place', 'square'), ('landuse', 'flowerbed'), ('landuse', 'farmland'), ('landuse', 'meadow'), ('landuse', 'orchard'), ('landuse', 'plant_nursery'), ('landuse', 'allotments'), ('landuse', 'retail'), ('natural', 'scrub'), ('natural', 'wetland'), ('landuse', 'greenfield')}
SMALL = {('leisure', 'park'), ('leisure', 'garden'), ('landuse', 'grass'), ('natural', 'grassland'), ('landuse', 'recreation_ground'), ('leisure', 'playground')}
YARD = {('landuse', 'cemetery'), ('landuse', 'industrial'), ('landuse', 'commercial'), ('leisure', 'sports_centre'), ('leisure', 'pitch')}; SITE = {('landuse', 'construction'), ('landuse', 'brownfield')}
THEN = dict(vefac=IRON, ruou=STATE)                                                 # the grounds of 2013 that are gone from the map (gone.json), and what fence they had
INNER = ll2f(np.array([21.028]), np.array([105.838]))[0]; TOWN = 6200.      # (the built town: within so many metres of this point no ground lies open to a street)
class Grounds:
    def __init__(s, inst, holy=(), water=()):
        W, N, R = B.ways(); s.P, s.k = [*inst, *holy], [STATE] * len(inst) + [PLAIN] * len(holy); s.w = STRtree(list(water))
        for w in W.values():
            t, g = w.get('tags', {}), w.get('geometry')
            if not g or len(g) < 4 or g[0] != g[-1] or t.get('building'): continue
            tag = set(t.items()) & (OPEN | SMALL | YARD | SITE)
            if not tag: continue
            p = Polygon(B.line(w)); p = p if p.is_valid else p.buffer(0)
            if p.is_empty: continue
            s.P.append(p); s.k.append(-1 if tag & OPEN or (tag & SMALL and p.area < 9000) else IRON if tag & SMALL else SHEET if tag & SITE else PLAIN)
        for g, k in THEN.items():
            q = [Polygon(ll2f(r[:, 0], r[:, 1])) for r, o in YR.rings('gone.json') if o['id'].startswith(g)]
            if q: s.P.append(shapely.union_all(q).convex_hull.buffer(4)); s.k.append(k)
        for r, o in YR.rings('years.json'):                                         # and what was a building site then stood behind its hoarding
            if o['do'] == 'site': s.P.append(Polygon(ll2f(r[:, 0], r[:, 1])).buffer(9)); s.k.append(SHEET)
        s.t = STRtree(s.P)
    def at(s, x):
        """what kind of ground lies at these points: a wall's kind, -1 an open one, None nothing the map says (the smallest piece counts)"""
        o = [None] * len(x); a = [1e18] * len(x); i, j = s.t.query(shapely.points(x), 'intersects')
        for p, q in zip(i, j):
            if s.P[q].area < a[p]: a[p], o[p] = s.P[q].area, s.k[q]
        return o
    def shore(s, x, n, far=70.):
        """does water lie before these points, within so many metres the way n looks"""
        o = np.zeros(len(x), bool); i, _ = s.w.query(shapely.linestrings(np.stack([x, x + n * far], 1)), 'intersects'); o[i] = True; return o
def runs(m, least): e = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])); return [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a >= least]
def close(m, n):
    """gaps of n metres and less in a row of trues, filled"""
    m = m.copy(); [m.__setitem__(slice(a, b), True) for a, b in runs(~m, 1) if b - a <= n and a > 0 and b < len(m)]; return m
def along(o, q, t, hw, a, b, L, R, G, twin=False):
    """stretches of wall of one way: [(points (n, 2), kind)]; a, b: how far its walks reach (left, right; None: an alley); twin: one roadway of two, the other to its left (between them no wall)"""
    if o['bridge'] or o['tunnel'] or '_link' in o['cls'] or len(q) < 4: return []
    n = np.stack([-t[:, 1], t[:, 0]], 1); out = []
    for d_, sg, F in ((a, -1, L), (b, 1, R)):
        if twin and sg < 0: continue
        r = np.full(len(q), hw) if d_ is None else np.asarray(d_, float); d, ix, c = F[0], F[1], F[2]; need = ((c == 3) | ((c == 0) & (d > r + 3.2)) | ((c == 1) & (d > r + 9))); need = close(need, 2)
        for i0, i1 in runs(need, 4):
            i = np.arange(i0, i1); p = q[i] + n[i] * sg * (r[i] + .12)[:, None]; k = G.at(q[i] + n[i] * sg * (r[i] + 5.)[:, None]); far = (c[i] == 3).mean() > .7; wet = G.shore(p, n[i] * sg)
            # nothing the map says: a plain wall, an iron one where a house stands back in its garden; a long stretch with nothing behind it for fifty metres is open land out of town, a long wall in it; a shore is open
            seed = zlib.crc32(np.int64([o['id'], i0, sg]).tobytes()); f = seed % 100 / 100; open_ = far and i1 - i0 > 70; town = np.hypot(*(p[len(p) // 2] - INNER)) < TOWN; other = (None if open_ and not town else (STATE if f < .5 else IRON if f < .8 else PLAIN) if open_ else PLAIN if f < .62 else SHEET if f < .72 else IRON if f < .92 else HEDGE) if far else (PLAIN if f < .55 else IRON if f < .9 else HEDGE)
            k = np.array([-1 if v == -1 or w or (v is None and other is None) else other if v is None else v for v, w in zip(k, wet)]); e = np.flatnonzero(np.diff(k)) + 1
            for u, v in zip(np.r_[0, e], np.r_[e, len(k)]):
                if k[u] >= 0 and v - u >= 3: w = p[u:v + (1 if v < len(k) else 0)]; out.append((w[::-1] if sg > 0 else w, int(k[u])))      # (from its left end as one stands before it in the street, as the houses' sides are)
    return out
