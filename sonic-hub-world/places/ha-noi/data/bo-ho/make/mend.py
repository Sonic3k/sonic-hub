"""python3 mend.py : the city's own squares round the lake put as they were from 2000 to 2018 (the map they came from is of 2026): the open square before Hàng Đào, all asphalt round its fountain, where a
garden was laid in 2025; the lake's banks paved from the roadway to the water; the walks of the streets round it out to the house fronts. Run once on the squares as pack.py left them; `--from folder`
takes them from a copy"""
import sys, os, json, math, shutil, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'city', 'make')); import unpack as U
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box; from shapely.ops import unary_union; from shapely.affinity import translate
W = os.path.join(HERE, '..', '..', '..', 'world', 'city'); BOX = (3150, -1520, 4330, -700); src = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else W
SHARK = Polygon([(3313.5, -1405.8), (3332.0, -1412.3), (3331.3, -1415.4), (3321.8, -1430.9), (3305.1, -1421.2)])
OPEN = Polygon([(3271.5, -1413), (3277.5, -1419.6), (3303, -1431.4), (3322, -1440), (3334, -1417), (3334, -1409.5), (3349, -1404.5), (3341, -1392), (3318, -1384), (3303, -1372), (3295.5, -1373), (3284.5, -1383)])      # what was open asphalt but for the walk round the corner house
WALK = SHARK.buffer(4.4).union(Polygon([(3303, -1431.2), (3334, -1445), (3338, -1417), (3345, -1406.5), (3333, -1405), (3318, -1410)])).intersection(OPEN.buffer(2))
CIRC = Point(4206, -909.5).buffer(15.2)                                                               # the crossing before the opera: a round bed on open asphalt, no more
FORE = Polygon([(4222, -934), (4240, -936.5), (4247, -898), (4226, -893), (4231, -905), (4235, -915), (4230, -928)])
def frame(c, th): t = math.radians(th); return lambda x, z: (c[0] + x * math.cos(t) + z * math.sin(t), c[1] - x * math.sin(t) + z * math.cos(t))
F_ = frame((3804.6, -1091.8), math.degrees(math.atan2(-.962, .273))); AXIS = Polygon([F_(-17, -12), F_(17, -12), F_(19, 78), F_(-19, 78)])          # the paved way up to the statue: no tree on it
STRAY = [(3781, -1093), (3787.5, -1074.4), (3791.5, -1075.4), (3309, -824), (3802.6, -1230.2)]                               # what the footprints took for houses in the garden and in the yard of the palace
CAMPUS = Polygon([(3754.9, -1228.2), (3809.8, -1265.5), (3819.9, -1264.9), (3910.8, -1172.0), (3910.5, -1166.7), (3879, -1155.2), (3856.5, -1148.2), (3848.2, -1172.9), (3840, -1184.3), (3833.2, -1190.6), (3774.7, -1171.2)])                       # Cung Thiếu nhi: one paved yard, and the big trees along its fence that pictures show
SHADE = [(3800, -1253.5, 0), (3787, -1245, 0), (3774.5, -1237, 1), (3836, -1243, 0), (3846.5, -1232, 0), (3857.5, -1220.5, 1), (3869, -1208.5, 0), (3881, -1196, 0), (3851, -1215.5, 4), (3857, -1205.5, 1), (3890, -1180, 0)]
pol = lambda g: [p for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > .25]
def put(S, cut, add):
    """cut: {sort: what goes of it (None: of every sort but 8)}; add: [(sort, whose, shape)] to all squares it touches"""
    for (i, j), t in S.items():
        sq = box(i * 200, j * 200, i * 200 + 200, j * 200 + 200); G = []
        for ty, own, R in U.ground(t):
            p = Polygon(R[0], R[1:]); c = [g for k, g in cut if ty != 8 and (k is None or ty in k)]; hit = [g for g in c if g.intersects(p)]
            if not hit: G.append((ty, own, R)); continue
            p = p.buffer(0); [p := p.difference(g) for g in hit]
            for q in pol(p): G.append((ty, own, [np.array(r.coords[:-1]) for r in (q.exterior, *q.interiors)]))
        for ty, own, g in add:
            for q in pol(g.intersection(sq)): q = q.simplify(.04); G.append((ty, own, [np.array(r.coords[:-1]) for r in (q.exterior, *q.interiors)]))
        U.lay(t, G)
def main():
    F = [f.replace(W, src) for f in U.files(W, BOX)]; per = {f: U.read(f) for f in F}; S = {k: t for d in per.values() for k, t in d.items()}; T = {}
    for (i, j), t in S.items():
        if BOX[0] - 200 < i * 200 < BOX[2] and BOX[1] - 200 < j * 200 < BOX[3]:
            for ty, own, R in U.ground(t): T.setdefault(ty, []).append(Polygon(R[0], R[1:]).buffer(0))
    A = {k: unary_union([p.buffer(.03) for p in v]) for k, v in T.items()}; house = unary_union([Polygon(p / 100. + [i * 200, j * 200]).buffer(.02) for (i, j), t in S.items() if BOX[0] - 200 < i * 200 < BOX[2] and BOX[1] - 200 < j * 200 < BOX[3] for p in t['hp']])
    lake = max(pol(A[4]), key=lambda p: p.area); road = A[0].union(OPEN.difference(WALK)); land = box(*BOX).difference(road).difference(A[4]); shore = unary_union([p for p in pol(land.difference(road.buffer(.02))) if p.distance(Polygon(lake.exterior)) < .5 and p.area > 100])
    print('lake', round(lake.area), 'shore', round(shore.area), [round(p.area) for p in pol(shore)][:6])
    turtle = [p for p in pol(shore) if p.within(Polygon(lake.exterior)) and p.area < 900][0].buffer(.6)                                # Turtle island is low grass down to the water, no stone round it: ground.py draws it, the city has water there
    for t in S.values():
        G = []
        for ty, own, R in U.ground(t):
            if ty == 4: R = [R[0]] + [r for r in R[1:] if not Polygon(r).within(turtle)]
            if ty == 8 and Polygon(R[0]).intersects(turtle): G += [(8, own, [np.array(r.coords[:-1]) for r in (q.exterior, *q.interiors)]) for q in pol(Polygon(R[0], R[1:]).buffer(0).difference(turtle))]
            else: G.append((ty, own, R))
        U.lay(t, G)
    # before the houses: from the walk to their fronts, where no more than 9 m of bare ground lies between them, along the streets round the lake
    walk = unary_union([A[1], A[2]] if 2 in A else [A[1]]); round_ = Polygon(lake.exterior).buffer(118).difference(Polygon(lake.exterior).buffer(4)); bare = round_.difference(road).difference(walk).difference(house).difference(shore).difference(A.get(5, Point(0, 0))); near = walk.buffer(9).intersection(house.buffer(9)).intersection(road.buffer(17)); gap = unary_union([p for p in pol(bare.intersection(near).buffer(-.35).buffer(.35)) if p.area > 3])
    print('bare ground before the houses', round(gap.area)); isl = [p for p in pol(shore) if p.within(Polygon(lake.exterior))]; jade = max(isl, key=lambda p: p.area); bank = shore.difference(unary_union(isl)) if isl else shore
    put(S, [((1, 2, 3, 4, 5, 6), OPEN)], [(0, 0, OPEN.difference(WALK).difference(A[0]).buffer(.02)), (1, 1, WALK.intersection(OPEN).difference(A[0]))])
    put(S, [((1, 2, 3, 4, 5, 6), CIRC)], [(0, 0, CIRC), (1, 1, FORE.difference(A[0]).difference(A[1]).difference(house)), (1, 1, CAMPUS.buffer(1.5).difference(A[0]).difference(A[1]).difference(house))])
    new = bank.difference(unary_union([A[k] for k in (1, 5) if k in A])).difference(OPEN); put(S, [], [(1, 0, new), (1, 0, jade.difference(house)), (1, 1, gap.difference(OPEN))])
    for t in S.values():                                                                              # three huts that never stood in the garden
        P = [p / 100. + [t['i'] * 200, t['j'] * 200] for p in t['hp']]; keep = [all(np.hypot(*(p.mean(0) - c)) > 2.5 for c in STRAY) for p in P]
        if not all(keep): cut = np.r_[0, np.cumsum(t['hn'].astype(int))]; ok = np.concatenate([np.full(cut[k + 1] - cut[k], keep[k]) for k in range(len(P))]); t['hr'], t['hy'] = t['hr'][ok], t['hy'][ok]; k = np.array(keep); t['hp'] = [p for p, y in zip(t['hp'], keep) if y]; [t.__setitem__(f, t[f][k]) for f in ('hn', 'hh', 'hk', 'hw')]; print('huts taken away', t['i'], t['j'], int((~k).sum()))
    bad = unary_union([OPEN.difference(WALK.buffer(-.8)), CIRC, AXIS]); n = 0
    for (i, j), t in S.items():                                                                       # and no yard wall runs over the open square or along the water
        k, o, F = 0, 0, ([], [], [])
        for m, kind in zip(t['fn'].astype(int), t['fk']):
            q = t['fp'][o:o + m]; o += m; w = LineString(q / 100. + [i * 200, j * 200]) if m > 1 else None
            if w is not None and (w.distance(OPEN) < 1.2 or w.intersection(bank.buffer(.5)).length > .5 * w.length or w.distance(FORE) < 2.5 or w.intersects(AXIS.buffer(6)) or w.distance(CAMPUS) < 1.5): k += 1; continue
            F[0].append(m); F[1].append(kind); F[2].append(q)
        if k: t['fn'], t['fk'], t['fp'] = np.array(F[0], np.uint8), np.array(F[1], np.uint8), np.concatenate(F[2]) if F[2] else np.zeros((0, 2), np.int64); print('walls taken away', (i, j), k)
    for (i, j), t in S.items():
        for a, k in (('tp', 'tk'), ('sp', 'sk')):
            if len(t[a]): keep = np.array([not bad.contains(Point(*(p / 100. + [i * 200, j * 200]))) for p in t[a]], bool); n += (~keep).sum(); t[a], t[k] = t[a][keep], t[k][keep]
    for (i, j), t in S.items():
        new = [(x, z, k) for x, z, k in SHADE if i * 200 <= x < i * 200 + 200 and j * 200 <= z < j * 200 + 200]
        if new: big = [int(np.percentile(t['tk'][:, 1], 80)) if len(t['tk']) else 60] * len(new); t['tp'] = np.concatenate([t['tp'], np.array([[(x - i * 200) * 100, (z - j * 200) * 100] for x, z, _ in new]).round(-1).astype(np.int64)]); t['tk'] = np.concatenate([t['tk'], np.array([[k, b] for (_, _, k), b in zip(new, big)], np.uint8)])
    print('trees and posts taken off the square', int(n)); size = 0; J = os.path.join(HERE, '..', 'lake.json'); D = json.load(open(J)); D['shore'] = [[[round(float(x), 2), round(float(z), 2)] for x, z in r.coords[:-1]] for p in pol(bank)[:1] for r in (p.exterior, *p.interiors)]; D['open'] = [[round(x, 2), round(z, 2)] for x, z in OPEN.exterior.coords[:-1]]; json.dump(D, open(J, 'w'), ensure_ascii=False, separators=(',', ':'))
    for f, d in per.items(): g = f.replace(src, W); size = U.write(g, d.values()); print(os.path.basename(g), size)
if __name__ == '__main__': main()
