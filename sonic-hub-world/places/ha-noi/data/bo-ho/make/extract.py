"""python3 extract.py all.pkl ../lake.json : the lake's banks out of the map (© OpenStreetMap contributors, ODbL), in the region's metres: water, islands, lawns, beds, roadways, trees, benches, the outlines of what is built by hand"""
import sys, os, json, pickle, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'city', 'make')); from frame import ll2f
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box; from shapely.ops import unary_union
N, NT, W, R = pickle.load(open(sys.argv[1], 'rb')); X0, Z0, X1, Z1 = 3180, -1500, 4060, -760; BOX = box(X0, Z0, X1, Z1)
P = lambda nd: [tuple(ll2f(*N[n])) for n in nd if n in N]
def poly(nd):
    p = P(nd)
    if len(p) < 4: return None
    q = Polygon(p); q = q if q.is_valid else q.buffer(0); return q if q.intersects(BOX) and q.area > .2 else None
def many(test): return [q for q in (poly(nd) for nd, t in W.values() if test(t)) if q is not None]
rings = lambda g: [[[round(x, 2), round(z, 2)] for x, z in r.coords[:-1]] for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' for r in (p.exterior, *p.interiors)]
polys = lambda g: [[[[round(x, 2), round(z, 2)] for x, z in r.coords[:-1]] for r in (p.exterior, *p.interiors)] for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > .3]
water = unary_union(many(lambda t: t.get('natural') == 'water')); lake = max(water.geoms if hasattr(water, 'geoms') else [water], key=lambda p: p.area)
for rid, (mem, t) in R.items():                                                               # the lake is a relation: its outline and its islands
    if t.get('natural') == 'water' and 'oàn Kiếm' in (t.get('name') or '') + (t.get('name:vi') or ''):
        o = [np.array(P(W[m[1]][0])) for m in mem if m[1] in W]; print('relation', rid, t.get('name'), len(o), [m[2] for m in mem][:6])
        from shapely.ops import polygonize; ph = [p for p in polygonize([LineString(a) for a in o])]; ph.sort(key=lambda p: -p.area); lake = Polygon(ph[0].exterior, [p.exterior for p in ph[1:] if Polygon(ph[0].exterior).contains(p.representative_point())])
road = unary_union([q.buffer(.02) for q in many(lambda t: 'area:highway' in t and t['area:highway'] not in ('footway', 'pedestrian', 'steps', 'path'))]); lawn = unary_union(many(lambda t: t.get('landuse') == 'grass' or t.get('natural') == 'grassland')); bed = unary_union(many(lambda t: t.get('landuse') == 'flowerbed'))
full = Polygon(lake.exterior); land = BOX.difference(road); comp = [p for p in (land.geoms if hasattr(land, 'geoms') else [land]) if p.intersects(full)]; shore = max(comp, key=lambda p: p.area); print('lake', round(lake.area), 'islands', [round(Polygon(i).area) for i in lake.interiors], 'the piece of land round it', round(shore.area), len(comp))
tr = [[round(float(v), 2) for v in ll2f(*N[i])] for i, t in NT.items() if t.get('natural') == 'tree' and i in N]; tr = [p for p in tr if X0 < p[0] < X1 and Z0 < p[1] < Z1]
bench = [[round(float(v), 2) for v in ll2f(*N[i])] + [t.get('direction')] for i, t in NT.items() if t.get('amenity') == 'bench' and i in N and BOX.contains(Point(*ll2f(*N[i])))]
lamp = [[round(float(v), 2) for v in ll2f(*N[i])] for i, t in NT.items() if t.get('highway') == 'street_lamp' and i in N and BOX.contains(Point(*ll2f(*N[i])))]
foot = [[[round(float(v), 2) for v in p] for p in P(nd)] + [t.get('width')] for nd, t in W.values() if t.get('highway') in ('footway', 'path', 'pedestrian', 'steps') and len(P(nd)) > 1 and LineString(P(nd)).intersects(BOX)]
named = {}
for nd, t in W.values():
    n = t.get('name') or ''; q = poly(nd) if ('building' in t or 'historic' in t or 'tourism' in t or 'amenity' in t) else None
    if q is not None and n: named[n] = rings(q)[0]
json.dump(dict(note='© OpenStreetMap contributors (ODbL); metres of the region, x east and z south turned 27.3°', lake=polys(lake)[0], shore=polys(shore.intersection(full.buffer(75)))[0], lawn=polys(lawn.intersection(BOX)), bed=polys(bed.intersection(BOX)), road=polys(road.intersection(full.buffer(120))), trees=tr, benches=bench, lamps=lamp, foot=foot, named=named), open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
print('trees', len(tr), 'benches', len(bench), 'lamps', len(lamp), 'lawns', len(polys(lawn)), 'beds', len(polys(bed)), 'named', [n for n in named][:60], os.path.getsize(sys.argv[2]))
