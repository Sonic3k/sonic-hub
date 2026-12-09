"""Round 7 survey, part C: the streets of the routes, the map's tags against what the tiles build, stretch by stretch.
Ours is MEASURED on the tiles: every 10 m of the route (away from crossings' paving) a line across the street; the
paving it crosses (k 0/1) round the route's point = kerb to kerb of the roadway the car is on (a divided road: its own
roadway), the painted lines it crosses (m) by type, a median or island (k 6/7/8, w) beside it.
python3 tools/w7_xsec.py <osm.pickle> <route-ways.json> <world dir> <out dir>  → xsec.json, xsec.md (a table)"""
import sys, os, json, math, pickle, statistics, collections
from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree
from shapely.ops import unary_union
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w7_lines import load as load_lines
nodes, ntags, ways, rels = pickle.load(open(sys.argv[1], 'rb')); RW = json.load(open(sys.argv[2])); wd, od = sys.argv[3], sys.argv[4]
import glob
T = 500.0
streets, xings, meds = [], [], []
for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
    t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
    for k in t.get('k', []):
        kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
        for i in range(n):
            x += k[1 + 4 * i]; z += k[2 + 4 * i]; A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
        for i in range(n - 1):
            q = Polygon([A[i], B[i], B[i + 1], A[i + 1]]); q = q if q.is_valid else q.buffer(0)
            if q.area > 0.01: (streets if kind in (0, 1) else meds if kind in (6, 7, 8) else []).append(q)
    for o in t.get('o', []):
        P = [(ox + o[1 + 2 * i] / 10, oz + o[2 + 2 * i] / 10) for i in range((len(o) - 1) >> 1)]
        if len(P) >= 3:
            q = Polygon(P); q = q if q.is_valid else q.buffer(0)
            if q.area > 0.01: xings.append(q)
L, _, _ = load_lines(wd)
st, xt, mt, lt = STRtree(streets), STRtree(xings), STRtree(meds), STRtree([g for _, _, g in L])
KEYS = ('lanes', 'lanes:forward', 'lanes:backward', 'turn:lanes', 'turn:lanes:forward', 'turn:lanes:backward', 'width', 'placement', 'oneway',
        'cycleway', 'cycleway:right', 'cycleway:left', 'cycleway:both', 'parking:right', 'parking:left', 'parking:both', 'parking:lane:both',
        'sidewalk', 'sidewalk:both', 'sidewalk:right', 'sidewalk:left', 'maxspeed', 'divider', 'dual_carriageway', 'highway')
rows = []
for rid in ('esa-att', 'att-anza-1a', 'att-anza-2a'):
    r = json.load(open(os.path.join(wd, 'routes', rid + '.json'))); p = r['pts']; n = len(p) // 2
    P = lambda i: (p[2 * i] / 1000, p[2 * i + 1] / 1000)
    for s0, w, s1, hw, name in RW[rid]:
        if hw in ('motorway', 'motorway_link', 'trunk_link') or s1 - s0 < 15: continue
        tg = ways[w][1]; meas = []
        s = s0 + 5
        while s < s1 - 3:
            i = min(n - 2, int(s * 2)); (x, z), (x2, z2) = P(i), P(i + 2); l = math.hypot(x2 - x, z2 - z) or 1; ux, uz = (x2 - x) / l, (z2 - z) / l
            pt = Point(x, z)
            if any(xings[j].distance(pt) < 4 for j in xt.query(pt.buffer(4))): s += 10; continue
            cut = LineString([(x - uz * 30, z + ux * 30), (x + uz * 30, z - ux * 30)])
            pav = unary_union([streets[j] for j in st.query(cut)]) if len(st.query(cut)) else None
            if pav is None: s += 10; continue
            seg = cut.intersection(pav)
            pieces = [g for g in (getattr(seg, 'geoms', None) or [seg]) if g.length > 0.05]
            mine = [g for g in pieces if g.distance(pt) < 0.3]
            if not mine: s += 10; continue
            g = mine[0]
            # one piece may be the union of both roadways of a two-way street: fine — width kerb to kerb (or to a median)
            lines = collections.Counter()
            for j in lt.query(g):
                if L[j][0] != 3 and L[j][2].intersects(g.buffer(0.05)): lines[L[j][0]] += 1
            med = any(meds[j].intersects(cut) and meds[j].distance(pt) < 15 for j in mt.query(cut))
            meas.append((g.length, dict(lines), med))
            s += 10
        if not meas: continue
        wds = [m[0] for m in meas]
        lc = collections.Counter(); [lc.update({str(sorted(m[1].items())): 1}) for m in meas]
        rows.append(dict(route=rid, s=[s0, s1], way=w, name=name, map={k: tg[k] for k in KEYS if k in tg},
                         ours_width_median=round(statistics.median(wds), 2), ours_width_min=round(min(wds), 2), ours_width_max=round(max(wds), 2),
                         ours_lines_most=lc.most_common(1)[0][0], median_beside=sum(m[2] for m in meas) / len(meas), n=len(meas)))
json.dump(rows, open(os.path.join(od, 'xsec.json'), 'w'), indent=0)
TN = {0: 'Y', 1: 'W', 2: 'w12', 4: 'y12', 5: 'w7', 6: 'y7'}
with open(os.path.join(od, 'xsec.md'), 'w') as f:
    f.write('| route | s | street (way) | map tags | ours: kerb to kerb, median (min–max) | ours: lines across (most often; Y yellow, W white solid, w7 white broken 7/24, y7 yellow broken) | median beside |\n|---|---|---|---|---|---|---|\n')
    for r in rows:
        lines = ', '.join('%s×%d' % (TN.get(int(k), k), v) for k, v in eval(r['ours_lines_most']))
        f.write('| %s | %d–%d | %s (%d) | %s | %.1f (%.1f–%.1f) | %s | %.0f %% |\n' % (r['route'], r['s'][0], r['s'][1], r['name'], r['way'],
                '; '.join('%s=%s' % kv for kv in r['map'].items()), r['ours_width_median'], r['ours_width_min'], r['ours_width_max'], lines, 100 * r['median_beside']))
print(len(rows), 'stretches')
