"""python3 refresh.py : after kerbside.py has changed the city's squares (../city/make): a quarter with a ground of its own carries the whole ground of every square it touches, the city's part with it, as that was when the quarter was laid (lay.py: squares). Here the city's part
is taken over anew from world/city/sq into world/khu/ga.json and thong-nhat.json; the quarters' own ground, and all else in the files, stays as it is. (Laying a quarter again does the same, after squares.mjs; that needs the open map in osm/.)"""
import os, sys, glob, json, numpy as np, shapely; from shapely.geometry import Polygon, box; from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'city', 'make')); import unpack as U; W = os.path.join(HERE, '..', '..', 'world'); TS = 200.
RISE = [0, 13, 2, 16, -75, 12, 10, 5, -3]; NET = {0: 1, 2: 1, 7: 1, 1: 2, 3: 2, 6: 2, 5: 3}; LAWN = 17; UNDER = [8, 17, -4]      # (as in engine/city/work.js; LAWN: a lawn beside a roadway lies in a kerb; UNDER: what lies under all of a quarter's own ground: before it in a square's list is the city's part)
parts = lambda g, least=.25: [p for p in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])) if p.geom_type == 'Polygon' and p.area > least]
def solid(r): p = Polygon(r[0], [h for h in r[1:] if len(h) > 2]) if len(r[0]) > 2 else Polygon(); return p if p.is_valid else p.buffer(0)
def ring(steps): return np.cumsum(np.array(steps, float).reshape(-1, 2), 0) / 100.
def corners(g, o, tol=.04):
    g = g.simplify(tol); rs = []
    for r in [g.exterior, *g.interiors]:
        p = np.round((np.array(r.coords)[:-1] - o) * 100).astype(int); q = [p[0]]
        for v in p[1:]:
            if abs(v - q[-1]).sum() > 2: q.append(v)
        if len(q) > 2: rs.append([int(v) for v in np.diff(np.array(q), axis=0, prepend=[[0, 0]]).ravel()])
        elif r is g.exterior: return None
    return rs
def main():
    S = {}; [S.update(U.read(f)) for f in glob.glob(os.path.join(W, 'city', 'sq', '*.bin'))]
    for name in ('ga', 'thong-nhat'):
        f = os.path.join(W, 'khu', name + '.json'); D = json.load(open(f)); n = m = 0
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
            for run, u in zip(runs, at): m += u; run[2] = rest + run[2][u:]; n += len(rest)
        json.dump(D, open(f, 'w'), separators=(',', ':')); print(name, len(D['squares']), 'squares, pieces of the city in them:', m, '→', n, os.path.getsize(f) // 1000, 'kB')
if __name__ == '__main__': main()
