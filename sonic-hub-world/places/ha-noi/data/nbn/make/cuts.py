"""the city's houses that a plot's edge runs through: what is left of each (plots.py writes it down)"""
import town, numpy as np, shapely, json, stsets, rings
from stsets import rings_
from shapely.geometry import Polygon, Point, LineString
PL = {'NBN': [rings.NBN], 'DC': [rings.DC], 'X': rings_('X'), 'L1': rings_('1W', '1E', '1M'), 'L2': rings_('2W', '2E', '2M'), 'L3': rings_('3W', '3E', '3M')}
U = {k: shapely.union_all([Polygon(r).buffer(0) for r in v]) for k, v in PL.items()}; ALL = shapely.union_all(list(U.values()))
def taken(R):
    c = R.mean(0); return (ALL.contains(Point(*c)) + sum(ALL.contains(Point(*((p + c) / 2))) for p in R)) >= .4 * (len(R) + 1)
def cuts():
    out = {k: [] for k in PL}; n = 0
    for h in town.C['houses']:
        R = np.array(h['ring'], float)
        if np.hypot(*(R.mean(0) - [-400, 100])) > 700: continue
        P = Polygon(R).buffer(0)
        if P.is_empty or not P.intersects(ALL) or taken(R): continue
        a = P.intersection(ALL).area
        if a < 1.2: continue
        q = P.difference(ALL.buffer(.05)).buffer(-.35, join_style=2).buffer(.35, join_style=2); q = max(q.geoms, key=lambda g: g.area) if q.geom_type == 'MultiPolygon' else q
        if q.is_empty or q.area < 9: ring, fc = [], []
        else:
            q = q.simplify(.15); C = np.array(q.exterior.coords)[:-1]; sg = lambda A: np.sum(A[:, 0] * np.roll(A[:, 1], -1) - np.roll(A[:, 0], -1) * A[:, 1])
            if sg(C) * sg(R) < 0: C = C[::-1]
            fc = []
            for i in range(len(C)):
                m, f = (C[i] + C[(i + 1) % len(C)]) / 2, 1
                for j in range(len(R)):
                    if LineString([R[j], R[(j + 1) % len(R)]]).distance(Point(*m)) < .12: f = h['f'][j]
                fc.append(int(f))
            ring = [round(float(v), 1) for v in C.ravel()]
        n += 1
        for k in PL:
            if P.intersects(U[k]): out[k].append([round(float(R[0][0]), 1), round(float(R[0][1]), 1), ring, fc])
        print(round(P.area), 'm2, in mine', round(a), '-> left', round(q.area) if ring else 0, 'corners', len(R), '->', len(ring) // 2, 'high', h['h'], h['st'])
    return out
if __name__ == '__main__': cuts()
