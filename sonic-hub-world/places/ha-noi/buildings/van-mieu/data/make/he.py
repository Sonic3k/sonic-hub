"""the pavements between the city's own and the temple's walls and fences: the map's stop two metres off the kerb, the street's go on to the wall. The set `vm-he`: ground at the city's height, its own pictures of tiles"""
import sys; sys.path.insert(0, '/home/claude/vm/make')
from canh import *; from vuon import RING_HV; import sq, shapely; from shapely.geometry import Polygon, box; from shapely.ops import unary_union
def lay(kinds, x0, z0, x1, z1):
    P = []
    for i in range(int(x0 // 200), int(x1 // 200) + 1):
        for j in range(int(z0 // 200), int(z1 // 200) + 1):
            for ty, own, R in (sq.square(i, j) or dict(ground=[]))['ground']:
                if ty in kinds: p = shapely.make_valid(Polygon(R[0], [r for r in R[1:] if len(r) > 2])); P.append((ty, own, p))
    return P
KHU_ = Polygon([spot(*p) for p in KHU]); HV_ = Polygon([spot(*p) for p in RING_HV])
def strips(wide=10.5):
    """what lies between their edge and the city's pavement on the streets' sides: [(polygon, which street)]"""
    x0, z0, x1, z1 = 1900, -540, 2150, -20; road = unary_union([p for t, o, p in lay((0, 2, 7), x0, z0, x1, z1)]); walk = [(o, p) for t, o, p in lay((1, 6), x0, z0, x1, z1)]; W = unary_union([p for _, p in walk]); H = unary_union([shapely.make_valid(Polygon(h['ring'])) for h in sq.houses(x0 - 20, z0 - 20, x1 + 20, z1 + 20)]); out = []
    for name, ring in (('khu', KHU_), ('hv', HV_)):
        a = ring.buffer(wide, join_style=2).difference(ring.buffer(-.15)).difference(road.buffer(.35)).difference(W.buffer(-.06))
        if name == 'khu': a = a.difference(HV_.buffer(.1))
        else: a = a.difference(KHU_.buffer(.1)).intersection(box(2030, -175, 2095, -154))
        a = a.difference(H.difference(ring.buffer(1.5)).buffer(.05)).buffer(-.12).buffer(.12)
        for p in getattr(a, 'geoms', [a]):
            if p.area > 3 and p.distance(W) < .6: out.append((p.simplify(.05), name))
    return out, W
def he(g):
    """each strip wears the tiles of the pavement it carries on: red-brown bricks on Quốc Tử Giám, grey squares on Văn Miếu, red on Tôn Đức Thắng, pale ones on Nguyễn Thái Học"""
    import mapbox_earcut as ec; S, W = strips()
    for p, name in S:
        for q in [p.intersection(box(a, b, a + 12, b + 12)) for a in np.arange(p.bounds[0], p.bounds[2], 12) for b in np.arange(p.bounds[1], p.bounds[3], 12)]:
            for r in getattr(q, 'geoms', [q]):
                if r.geom_type != 'Polygon' or r.area < .05: continue
                c = r.centroid; mat = 'he_nth' if c.y < -488 else 'he_tdt' if c.x < 1962 and c.y < -178 - (1962 - c.x) * .4 else 'he_vm' if c.x > 2040 and c.y < -176 else 'he_qtg'; R = [np.array(x.coords)[:-1] for x in (r.exterior, *r.interiors)]; V = np.concatenate(R); T = ec.triangulate_float64(V, np.cumsum([len(x) for x in R]).astype(np.uint32)).reshape(-1, 3)
                a, b, d = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; up = (b[:, 0] - a[:, 0]) * (d[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (d[:, 0] - a[:, 0]) > 0; T[up] = T[up][:, ::-1]
                dx, dz = V[:, 0] - OX, V[:, 1] - OZ; u, v = dx * C6 - dz * S6, -dx * S6 - dz * C6; g.add(np.stack([u, np.full(len(V), .128), -v], 1), np.tile([0, 1, 0], (len(V), 1)), V, T, mat, np.stack([u, v], 1), 3)
import math; C6, S6 = math.cos(math.radians(TURN)), math.sin(math.radians(TURN))
if __name__ == '__main__':
    S, W = strips(); print([(n, round(p.area), [round(v) for v in p.bounds]) for p, n in S])
    from collections import Counter; print(Counter((t, o) for t, o, p in lay((0, 1, 2, 3, 5, 6, 7, 8), 1900, -540, 2150, -120) if p.distance(KHU_) < 14))
    import cv2; s = 4; im = np.full((int(540 * s), int(280 * s), 3), 255, np.uint8); T = lambda p: (np.array([(x - 1890, z + 545) for x, z in p.coords]) * s).astype(np.int32)
    for k, col in ((0, (120, 120, 120)), (2, (160, 160, 160)), (1, (150, 170, 230)), (5, (120, 200, 120)), (6, (200, 200, 170))):
        for _, _, p in lay((k,), 1890, -545, 2170, -5):
            for q in getattr(p, 'geoms', [p]):
                if q.geom_type == 'Polygon': cv2.fillPoly(im, [T(q.exterior)], col)
    for p, n in S: cv2.fillPoly(im, [T(p.exterior)], (60, 60, 220))
    for r in (KHU_, HV_): cv2.polylines(im, [T(r.exterior)], True, (0, 0, 0), 2)
    cv2.imwrite('/home/claude/vm/shot/he.jpg', im)
