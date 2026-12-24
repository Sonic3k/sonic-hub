"""what stands round the temple while its light is worked out: the houses over the streets, the ground, the city's own trees along the kerbs"""
from vuon import *
import sq, json
def quanh():
    g = TK(lm=0, seed=2); g.X = [np.eye(4)]; from shapely.geometry import Polygon, Point
    mine = [Polygon([spot(*p) for p in q]) for q in (KHU, RING_HV)]; gr = [[1780, -720], [2320, -720], [2320, 60], [1780, 60]]
    import mapbox_earcut as E
    R = [np.array(gr, float)] + [np.array(m.exterior.coords)[:-1] for m in mine]; p = np.concatenate(R); T = E.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s > 0] = T[s > 0][:, ::-1]; g.add(np.c_[p[:, 0], np.full(len(p), G + .02), p[:, 1]], np.tile([0, 1, 0], (len(p), 1)), p, T, 'mt#8c8983'); n = 0
    for h in sq.houses(1800, -700, 2300, 40):
        c = np.mean(h['ring'], 0)
        if any(m.contains(Point(*c)) for m in mine): continue
        n += 1; g.extrude(h['ring'], G, G + h['h'], ('mt#b9ae97', 'mt#a8a398', 'mt#c4b894', 'mt#9f9a90')[h['hs'] % 4], 0)
    print('houses round it:', n); return g.done()
def spot(u, v): a = math.radians(TURN); return OX + u * math.cos(a) - v * math.sin(a), OZ - u * math.sin(a) - v * math.cos(a)
KHU = [(-32.7, -25.4), (-98.0, -23.9), (-107.1, -19.1), (-109.4, -11.7), (-109.3, -4.7), (-108.5, 4.7), (-61.0, 226.0), (-54.7, 252.7), (-45.7, 291.9), (-40.7, 296.1), (-29.9, 297.0), (36.4, 302.3), (38.4, 299.2), (39.1, 230.1), (38.7, 222.0), (37.2, 156.7), (36.1, 112.0), (34.1, 61.9), (31.6, -3.6), (31.5, -6.7), (30.7, -27.5)]
def cayngoai():
    """the city's trees on the pavements about: rows as cay.json has them"""
    from shapely.geometry import Polygon, Point
    mine = [Polygon([spot(*p) for p in q]) for q in (KHU, RING_HV)]; HH = {0: 15, 1: 11.5, 2: 9, 3: 6, 4: 8.5, 5: 12, 6: 18, 7: 7.5, 8: 6.5, 9: 8, 10: 9, 11: 13}; o = []; a = math.radians(TURN); E_ = np.array([math.cos(a), -math.sin(a)]); N_ = np.array([-math.sin(a), -math.cos(a)])
    for i in range(9, 12):
        for j in range(-4, 1):
            t = sq.square(i, j)
            for x, z, k, hh in (t['trees'] if t else []):
                if any(m.contains(Point(x, z)) for m in mine) or min(m.distance(Point(x, z)) for m in mine) > 45: continue
                d = np.array([x - OX, z - OZ]); o.append([float(d @ E_), float(d @ N_), k, HH.get(k, 10), (x * 7.13 + z * 3.7) % 1])
    print('street trees:', len(o)); return o
