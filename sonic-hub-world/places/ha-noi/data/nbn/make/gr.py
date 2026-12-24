"""ground cut from the city's own numbers (so that its traffic keeps to the roadway) and from outlines given by hand: roads, walks with their kerbs, medians"""
import json, numpy as np; from shapely.geometry import Polygon, MultiPolygon, box, LineString; from shapely.ops import unary_union; from shapely import affinity
from common import *; import town
def P_(r, h=()): p = Polygon(r, h); return p if p.is_valid else p.buffer(0)
_c = {}
def city(ty):
    if ty not in _c: _c[ty] = unary_union([P_(g['rings'][0], g['rings'][1:]).buffer(.02) for g in town.C['ground'] if g['ty'] == ty])
    return _c[ty]
def parts(g): return [] if g.is_empty else [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', ()) if q.geom_type == 'Polygon' and q.area > .02]
class Frame:
    """a street's own axes over the region's: at (ox, oz), turned th degrees (x across, z along)"""
    def __init__(s, ox, oz, th): s.o, s.th = (ox, oz), th; s.c, s.s = np.cos(np.radians(th)), np.sin(np.radians(th))
    def to(s, g): return affinity.affine_transform(g, [s.c, -s.s, s.s, s.c, -s.o[0] * s.c + s.o[1] * s.s, -s.o[0] * s.s - s.o[1] * s.c])
    def back(s, g): return affinity.affine_transform(g, [s.c, s.s, -s.s, s.c, s.o[0], s.o[1]])
    def pt(s, u, v): return (s.o[0] + u * s.c + v * s.s, s.o[1] - u * s.s + v * s.c)
    def at(s, k): return k.at(s.o[0], G0, s.o[1], ry=s.th)
W0 = Frame(0, 0, 0)
def lay(k, g, y, mat, lm=6, cell=48, turn=0):
    """a floor, cut in squares so that its light packs well"""
    for q in parts(g):
        x0, z0, x1, z1 = q.bounds
        for i in range(int(np.floor(x0 / cell)), int(np.floor(x1 / cell)) + 1):
            for j in range(int(np.floor(z0 / cell)), int(np.floor(z1 / cell)) + 1):
                for r in parts(q.intersection(box(i * cell, j * cell, (i + 1) * cell, (j + 1) * cell))) if q.area > 60 else parts(q) if (i, j) == (int(np.floor(x0 / cell)), int(np.floor(z0 / cell))) else []:
                    r = r.simplify(.01); 
                    if r.area > .03: flat(k, np.array(r.exterior.coords)[:-1], y, mat, lm, [np.array(h.coords)[:-1] for h in r.interiors], uvturn=turn)
def edge(k, g, road, y0, y1, mat, lm=0, two=None):
    """the upright side of a walk where it meets a roadway"""
    near = road.buffer(.25)
    for q in parts(g):
        for r in (q.exterior, *q.interiors):
            c = np.array(r.coords); ccw = r.is_ccw; ext = r is q.exterior; n = 0
            for a, b in zip(c[:-1], c[1:]):
                L = np.linalg.norm(b - a)
                if L < .02 or not near.contains(LineString([a + (b - a) * .3, a + (b - a) * .7])): continue
                d = (b - a) / L; o = np.array([d[1], -d[0]]); m = (a + b) / 2; o = o if q.contains(__import__('shapely').geometry.Point(*(m - o * .06))) else -o
                if two:                                     # painted red and white by turns
                    s = max(1, int(round(L / .5)))
                    for i in range(s): p, w = a + (b - a) * i / s, a + (b - a) * (i + 1) / s; skin(k, [(p[0], y0, p[1]), (w[0], y0, w[1]), (w[0], y1, w[1]), (p[0], y1, p[1])], None, (m[0] + o[0] * 9, y0, m[1] + o[1] * 9), two[(n + i) % 2], 0)
                    n += s
                else: skin(k, [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], None, (m[0] + o[0] * 9, y0, m[1] + o[1] * 9), mat, lm)
def walk(k, g, road, mat, y=.13, kerb='concrete#b9b3a8', kw=.2, lm=8, two=None, turn=0):
    if kw: k0 = g.intersection(road.buffer(kw)); inner = g.difference(road.buffer(kw)); lay(k, k0, y, kerb, lm=0 if two else 5); lay(k, inner, y, mat, lm, turn=turn)
    else: lay(k, g, y, mat, lm, turn=turn)
    edge(k, g, road, -.02, y, kerb, two=two)
def dashes(k, a, b, w=.12, on=2., off=4., y=.006, mat='pl#d8d6cc'):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; n = np.array([-d[1], d[0]]) * w / 2; t = 0
    while t < L: p, q = a + d * t, a + d * min(t + on, L); flat(k, [p + n, p - n, q - n, q + n], y, mat, 0); t += on + off
def zebra(k, a, b, L=3., bar=.45, gap=.55, y=.006, mat='pl#d6d4ca'):
    """bars from a to b (across the road), each L long along it"""
    a, b = np.array(a, float), np.array(b, float); W = np.linalg.norm(b - a); d = (b - a) / W; n = np.array([-d[1], d[0]]) * L / 2; t = .3
    while t + bar < W: p, q = a + d * t, a + d * (t + bar); flat(k, [p + n, p - n, q - n, q + n], y, mat, 0); t += bar + gap
