"""Round 7 survey, part E: what stands along the corridor (within 60 m of the routes) — the map's buildings and their
tags, land use, the things the map has that the tiles do not build, the named places; and what the tiles build there.
python3 tools/w7_along.py <osm.pickle> <world dir> <out dir>  → along.json, places.csv"""
import sys, os, json, glob, math, pickle, collections
from shapely.geometry import Point, Polygon, LineString
from shapely.prepared import prep
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w7_standing_corr import corridor, ROUTES
nodes, ntags, ways, rels = pickle.load(open(sys.argv[1], 'rb')); wd, od = sys.argv[2], sys.argv[3]
cor = corridor(wd); pc = prep(cor)
R = {}
for rid in ROUTES:
    r = json.load(open(os.path.join(wd, 'routes', rid + '.json'))); p = r['pts']; R[rid] = [(p[i] / 1000, p[i + 1] / 1000) for i in range(0, len(p), 20)]
def where(x, z):
    best = min(((math.hypot(x - a, z - b), rid, k) for rid, P in R.items() for k, (a, b) in enumerate(P)))
    rid, k = best[1], best[2]; P = R[rid]; a, b = P[k], P[min(len(P) - 1, k + 1)] if k + 1 < len(P) else P[k - 1]
    dx, dz = b[0] - a[0], b[1] - a[1]
    if k + 1 >= len(P): dx, dz = -dx, -dz
    side = 'right' if (dx * (z - a[1]) - dz * (x - a[0])) > 0 else 'left'
    return rid, k * 5.0, side, round(best[0], 1)
def centroid(nd):
    P = [nodes[n] for n in nd if n in nodes]
    return (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)) if P else None
B = []; things = collections.Counter(); thing_where = collections.defaultdict(list); landuse = collections.Counter(); named = []
for wid, (nd, t) in ways.items():
    c = centroid(nd)
    if not c: continue
    inside = pc.contains(Point(*c))
    if not inside:
        # a long thing (fence, power line, rail) counts where any point is in the corridor
        if any(k in t for k in ('barrier', 'power', 'railway')) and any(pc.contains(Point(*nodes[n])) for n in nd[::3] if n in nodes): inside = True
        else: continue
    if 'building' in t: B.append((wid, t, c))
    if 'landuse' in t: landuse[t['landuse']] += 1
    if t.get('amenity') == 'parking': landuse['(amenity=parking)'] += 1
    if t.get('leisure') in ('park', 'pitch', 'playground'): landuse['(leisure=%s)' % t['leisure']] += 1
    for k in ('barrier', 'power', 'railway', 'man_made', 'advertising', 'natural', 'wall'):
        if k in t: things['way %s=%s' % (k, t[k])] += 1; thing_where['way %s=%s' % (k, t[k])].append([round(c[0], 1), round(c[1], 1)])
    if t.get('highway') == 'service' and t.get('service'): things['way service=%s' % t['service']] += 1
    if t.get('name') and not t.get('highway') and any(k in t for k in ('building', 'shop', 'amenity', 'office', 'brand', 'tourism', 'leisure', 'craft', 'healthcare', 'landuse', 'railway', 'public_transport')):
        named.append((t['name'], next((k + '=' + t[k] for k in ('shop', 'amenity', 'office', 'tourism', 'leisure', 'craft', 'healthcare', 'railway', 'public_transport', 'building', 'landuse') if k in t), ''), c, 'way %d' % wid))
for n, t in ntags.items():
    if n not in nodes or not pc.contains(Point(*nodes[n])): continue
    c = nodes[n]
    for k in ('highway', 'natural', 'power', 'barrier', 'amenity', 'advertising', 'man_made', 'public_transport', 'railway', 'emergency', 'traffic_sign', 'leisure'):
        if k in t and t[k] not in ('crossing', 'turning_circle', 'motorway_junction', 'give_way'):
            things['node %s=%s' % (k, t[k])] += 1; thing_where['node %s=%s' % (k, t[k])].append([round(c[0], 1), round(c[1], 1)])
    if t.get('name') and any(k in t for k in ('shop', 'amenity', 'office', 'brand', 'tourism', 'leisure', 'craft', 'healthcare', 'public_transport', 'railway')) and t.get('highway') is None:
        named.append((t['name'], next((k + '=' + t[k] for k in ('shop', 'amenity', 'office', 'tourism', 'leisure', 'craft', 'healthcare', 'public_transport', 'railway') if k in t), ''), c, 'node %d' % n))
bt = collections.Counter(); keys = collections.Counter()
for wid, t, c in B:
    bt[t['building']] += 1
    for k in ('building:levels', 'height', 'roof:shape', 'roof:levels', 'roof:colour', 'building:colour', 'building:material', 'name', 'shop', 'amenity', 'office', 'brand', 'addr:housenumber', 'addr:street', 'start_date'):
        if k in t: keys[k] += 1
# relations that are buildings (multipolygons)
rb = sum(1 for rid_, (m, t) in rels.items() if 'building' in t)
# what the tiles build in the corridor
T = 500.0; tb = collections.Counter(); th = collections.defaultdict(list); hipped = 0; nb = 0
for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
    t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
    for b in t.get('b', []):
        n = (len(b) - 2) >> 1; P = [(ox + b[2 + 2 * i] / 10, oz + b[3 + 2 * i] / 10) for i in range(n)]
        cx, cz = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n
        if not pc.contains(Point(cx, cz)): continue
        nb += 1; tb[b[1]] += 1; th[b[1]].append(b[0] / 10)
        if b[1] == 0 and n == 4: hipped += 1
KN = ['house', 'apartments', 'glass tower', 'office', 'industrial', 'retail', 'parking structure', 'hotel', 'open roof']
named.sort(key=lambda e: e[0])
rows = []
for name, kind, c, src in named:
    rid, s, side, d = where(*c)
    rows.append(dict(name=name, kind=kind, lat=round(33.9229 - c[1] / 110574, 6), lon=round(c[0] / 92371.6 - 118.395, 6), x=round(c[0], 1), z=round(c[1], 1), route=rid, s=s, side=side, off=d, src=src))
out = dict(map_buildings=len(B), map_building_relations_anywhere=rb, building_values=bt.most_common(), building_keys=keys.most_common(), landuse=landuse.most_common(),
           not_built=things.most_common(), thing_where={k: v[:30] for k, v in thing_where.items()},
           tiles_buildings=nb, tiles_by_kind={KN[k]: v for k, v in tb.items()}, tiles_heights={KN[k]: [round(min(v), 1), round(sorted(v)[len(v) // 2], 1), round(max(v), 1)] for k, v in th.items()},
           tiles_hipped_roofs=hipped, named=rows)
json.dump(out, open(os.path.join(od, 'along.json'), 'w'), indent=0, ensure_ascii=False)
with open(os.path.join(od, 'places.csv'), 'w') as f:
    f.write('name,kind,lat,lon,side,route,s,metres from the route,osm\n')
    for r in rows: f.write('"%s",%s,%.6f,%.6f,%s,%s,%d,%.0f,%s\n' % (r['name'].replace('"', "'"), r['kind'], r['lat'], r['lon'], r['side'], r['route'], r['s'], r['off'], r['src']))
for k in ('map_buildings', 'building_values', 'building_keys', 'landuse', 'not_built', 'tiles_buildings', 'tiles_by_kind', 'tiles_heights', 'tiles_hipped_roofs'): print(k, out[k])
print(len(rows), 'named places')
