"""the hoarding of the metro's station on Phố Quốc Tử Giám (a set `vm-rao`), as Street View shows it in 10/2018: cream sheets of steel on posts, 2.4 m high, along the kerb of the south pavement from about number 23 to the mouth of Văn Miếu,
with gaps where one gets through to the shops; red and white tape at its corners. Its first day no picture gives: after 3/2018 (not there in the panoramas of 20/3), before 10/2018; set at May"""
import sys, math; sys.path.insert(0, '/home/claude/vm/make')
from canh import *; import he, shapely; from shapely.geometry import LineString
C6, S6 = he.C6, he.S6
def uv(x, z): dx, dz = x - OX, z - OZ; return dx * C6 - dz * S6, -dx * S6 - dz * C6
def rao(g):
    road = shapely.union_all([p for t, o, p in he.lay((0,), 2090, -175, 2200, -150)])
    def kerb(x): l = LineString([(x, -172), (x, -150)]).intersection(road); return max(z for q in getattr(l, 'geoms', [l]) for _, z in q.coords)
    for x0, x1 in ((2098.5, 2107.5), (2109.5, 2134.0), (2137.0, 2158.0), (2160.5, 2180.0)):
        n = max(2, int(round((x1 - x0) / 2.4))); P = [(x0 + (x1 - x0) * i / n, kerb(x0 + (x1 - x0) * i / n) - .55) for i in range(n + 1)]; Q = [uv(*p) for p in P]
        g.ribbon(Q, .10, 2.42, 'tonkem', two=True, lm=4); g.ribbon(Q, 2.40, 2.50, 'raoxam', two=True); g.ribbon(Q, .02, .16, 'raoxam', two=True)
        for u, v in Q:
            with g.uv(u, v, 0): g.box(-.035, 0, .02, .035, 2.5, .10, 'raoxam', skip='y'); g.box(-.03, .1, .5, .03, .16, 1.1, 'raoxam', skip='')
        for (u, v) in (Q[0], Q[-1]):
            with g.uv(u, v, 0): [g.box(-.06, .1 + .3 * k, -.09, .06, .4 + .3 * k, -.03, 'pl#c8322a' if k % 2 else 'pl#ece9e2', skip='') for k in range(8)]
if __name__ == '__main__':
    g = TK(); rao(g); print(sum(len(t) for t in g.T))
