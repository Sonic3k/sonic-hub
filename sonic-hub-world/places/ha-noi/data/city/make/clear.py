"""python3 clear.py : an alley he may walk into runs free: where the map's line of it lies over a house's outline (the two were drawn by different hands, a metre or two apart) the house gives way by 1.05 m on either
side of it. ../out/houses2.npz, in place: a house cut in two keeps its number for the larger part, the other comes after all the rest"""
import numpy as np, pickle, shapely, time; from shapely.geometry import LineString, Polygon; from shapely.strtree import STRtree
OUT = '../out/'; HW = 1.05
def main():
    t0 = time.time(); z = dict(np.load(OUT + 'houses2.npz')); D = pickle.load(open(OUT + 'roads.pkl', 'rb')); xy, off = z['xy'].astype(float), z['off']; n = len(off) - 1; R = [xy[off[i]:off[i + 1]] for i in range(n)]
    A = [LineString(o['p']) for o in D['alleys'] if not o['bridge'] and not o['tunnel']]; P = shapely.make_valid(np.array([Polygon(r) if len(r) > 2 else Polygon() for r in R])); t = STRtree(P); cut = {}
    for l in A:
        for k in t.query(l, 'intersects'):
            if z['h'][k] >= 2. and l.intersection(P[k]).length > .5: cut.setdefault(int(k), []).append(l)
    more, own = [], []; m = lambda g: [q for q in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])) if q.geom_type == 'Polygon']
    for k, L in cut.items():
        g = shapely.simplify(P[k].difference(shapely.union_all([l.buffer(HW, cap_style=2, join_style=2) for l in L])), .1); q = sorted(m(g), key=lambda a: -a.area); q = [a for a in q if a.area > 9 and a.buffer(-.7).area > 1]
        if not q: z['h'][k] = 0; continue
        R[k] = np.array(q[0].exterior.coords)[:-1]; z['area'][k] = q[0].area
        for a in q[1:]: more.append(np.array(a.exterior.coords)[:-1]); own.append(k)
    R += more; ln = np.array([len(r) for r in R]); ix = np.r_[np.arange(n), np.array(own, int)]; src = z['src'][ix].copy(); src[n:] = 3; ar = z['area'][ix].copy(); ar[n:] = [Polygon(a).area for a in more]
    np.savez(OUT + 'houses2.npz', xy=np.concatenate(R).astype(np.float32), off=np.r_[0, np.cumsum(ln)], h=z['h'][ix], h9=z['h9'][ix], area=ar.astype(np.float32), src=src, **({'k': z['k'][ix]} if 'k' in z else {})); print(len(cut), 'houses gave way,', len(more), 'pieces more,', int((z['h'][list(cut)] == 0).sum()), 'gone', round(time.time() - t0), 's')
if __name__ == '__main__': main()
