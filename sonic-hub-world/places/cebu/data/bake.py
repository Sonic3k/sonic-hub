"""Cebu IT Park and the city round it, as the Cebu world's tiles (the format engine/world/tilework.js reads; README:
Worlds) — written by rule from OpenStreetMap (osmload.py), with what the map does not say about 2021 in the short
lists below. Run from this folder:

    python3 fetch.py && python3 bake.py && python3 terrain.py && python3 site.py

It writes places/cebu/world/ (index.json, routes.json — none: he went on foot —, tiles/<i>_<j>.json) and, for site.py,
osm/_baked.pickle (the same streets and walks, for the hand-built site's plan and the view from his window).

The streets are laid by one simple rule, not South Bay's: every road of the map is its carriageway (its lanes' width,
or its class's), the concave corners where carriageways meet are rounded (a closing of 5 m), and what such a closing
fills between two one-way roadways is a median, raised and planted; a walk runs along each side, as wide as the
street's kind has it (IT Park's own streets 3 m), cut where it meets a roadway, a median or a building. Inside IT Park
all the paved ground that is not a road, a lot or a green is walk, at the walks' height. Lines: white, broken between
the lanes of a one-way roadway; a centre line on two-way streets of two lanes and more (double yellow on primary and
secondary roads, white broken else); zebras where the map has a crossing. Service ways are lighter paved ribbons.
Map data (c) OpenStreetMap contributors, ODbL. Satellite pictures were looked at, not copied."""
import json, math, os, hashlib, collections, time, pickle
import numpy as np
import shapely
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box, GeometryCollection
from shapely.ops import unary_union, polygonize
from osmload import load, LAT0, LON0

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE = os.path.dirname(HERE)
OUT = os.path.join(PLACE, 'world')
T = 500.0
X0, X1, Z0, Z1 = -2000.0, 3000.0, -3000.0, 2000.0          # what is baked into tiles (the walkable IT Park is in the middle)
CELL = 50.0                                                 # outlines are cut to cells this wide: the page cuts each into triangles by ears (O(n²))
t_start = time.time()
def say(*a): print('%6.1fs' % (time.time() - t_start), *a, flush=True)
def h32(*a): return int(hashlib.md5('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)
def polys(g):
    """the polygons of any geometry"""
    if g is None or g.is_empty: return []
    if isinstance(g, Polygon): return [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)): return [q for p in g.geoms for q in polys(p)]
    return []
def lines(g):
    if g is None or g.is_empty: return []
    if isinstance(g, LineString): return [g]
    if hasattr(g, 'geoms'): return [q for p in g.geoms for q in lines(p)]
    return []

# ── what the map does not say, or says of today and not of 2021 ─────────────────────────────────────────────────────
# the ways the hand-built site (itpark.js) builds itself: left out of the tiles
SITE_WAYS = {952107286, 539906302, 290801490,             # Avida Towers Cebu: the podium, Tower 1, Tower 2
             616350883, 616350884,                         # The Pyramid and its kiosk
             290801489,                                    # eBloc 3 (the FPT office on its ground floor)
             589129174, 290801488, 1323519298, 1082683046, 1082683047, 156416253, 156416254, 1293810435, 1293810443, 1293810440, 1459704036,   # La Guardia Flats 1, eBloc 2, the Seda hotel, Central Bloc's towers, Skyrise 4 (park/towers.js), the mall (park/mall.js)
             1082682063, 1082682064, 1082682065, 1082682066, 1082682067, 1082682068, 1082682069, 1082682070, 1082682071, 1082682072, 1082682073}   # Sugbo Mercado's tents and stalls
# buildings as they stood in 2021 (the map is of 2025–2026): (height m, what) — None: not there yet
Y2021 = {
    1419917911: (98.0, 'Avida Riala Tower 4, topping out, two tower cranes'),      # (his picture of 22/11/2020 from his window; which tower is which is a guess)
    1419917910: (14.0, 'Avida Riala Tower 5: its podium being built'),
    1285039937: (34.0, 'Filinvest Cyberzone Towers 3 & 4: frame going up (finished 2022–2023)'),
}
# names → how a building looks (kind as tilework.js counts them, wall colour); else by rule
LOOK = {
    'Skyrise 4': (2, 0xc9b48e), 'Skyrise 3': (2, 0x8fb0bf), 'Skyrise 3B': (2, 0x9ab6c4), 'Skyrise 1': (3, 0xe9e5dc), 'Skyrise 2': (3, 0xe4e0d6),
    'eBloc 1 Tower': (3, 0xe8e6e0), 'eBloc 2 Tower': (3, 0xe6e4de), 'eBloc 4 Tower': (3, 0xeceae4),
    'Aegis': (2, 0x7e98a6), 'i1': (3, 0xe3dfd5), 'i2': (3, 0xdedad0), 'i3': (3, 0xe6e2d8),
    'Calyx Centre': (2, 0x86a3b4), 'Park Centrale Tower': (1, 0xece6da), 'Asta Premier Residences': (1, 0xefe9de),
    'Mabuhay Tower': (2, 0x93aebb), 'TGU Tower': (2, 0x7f9aaa), 'HM Tower': (3, 0xe2ded4), 'The Link': (2, 0x8aa6b6),
    'Filinvest Cyberzone Cebu Tower 1': (2, 0x7c97a6), 'Filinvest Cyberzone Cebu Tower 2': (2, 0x86a0ae),
    'Globe Telecom Tower': (3, 0xdcdcd6), 'Cebu Exchange': (2, 0x7d97a4), '38 Park Avenue': (1, 0xf0ece4),
    'La Guardia Flats 1': (1, 0xf1ece0), 'La Guardia Flats 2': (1, 0xefe8da), 'Ayala Malls Central Bloc': (5, 0xe9e3d6), 'Central Bloc': (5, 0xe6e0d2),
    'Central Bloc Corporate Center One': (2, 0xc7b38f), 'Central Bloc Corporate Center Two': (2, 0xc4b08c), 'Seda Hotel': (7, 0xece6da),
    'The Walk': (10, 0xefe7d6), 'Avída Towers Riala': (1, 0xe8e4dc), 'The Sentinel': (7, 0xece7dc), '88th Avenue': (1, 0xece6da),
}
GREEN_BANDS = {616371025, 616371026, 952107287}           # Avida Riala's finished towers: white with green bands (his picture of 22/11/2020)

# ── the map ──────────────────────────────────────────────────────────────────────────────────────────────────────────
M = load()
say('map', len(M.nodes), 'nodes', len(M.ways), 'ways')
def rel_poly(rid):
    tags, mem = M.rels[rid]
    outer = [LineString(M.pts(r)) for t, r, role in mem if t == 'way' and r in M.ways and role in ('outer', '') and len(M.pts(r)) > 1]
    inner = [LineString(M.pts(r)) for t, r, role in mem if t == 'way' and r in M.ways and role == 'inner' and len(M.pts(r)) > 1]
    o = unary_union(list(polygonize(unary_union(outer)))) if outer else None
    if o is None or o.is_empty: return None
    if inner:
        i = unary_union(list(polygonize(unary_union(inner))))
        if not i.is_empty: o = o.difference(i)
    return o
def way_poly(wid):
    p = M.pts(wid)
    if len(p) < 4 or (p[0] != p[-1] and math.hypot(p[0][0] - p[-1][0], p[0][1] - p[-1][1]) > 0.5): return None
    g = Polygon(p)
    if not g.is_valid: g = g.buffer(0)
    return g if not g.is_empty and g.area > 0.5 else None
PARK = rel_poly(16298925)                                   # Cebu I.T. Park (landuse=commercial)
say('IT Park', round(PARK.area), 'm²')
WORLD = box(X0, Z0, X1, Z1)

# ── roads ────────────────────────────────────────────────────────────────────────────────────────────────────────────
# class → (lane width, default lanes two-way, walk each side outside IT Park)
CLS = {'trunk': (3.4, 4, 2.5), 'primary': (3.3, 4, 2.5), 'secondary': (3.2, 4, 2.0), 'tertiary': (3.2, 2, 1.8),
       'unclassified': (3.0, 2, 1.0), 'residential': (2.8, 2, 0.9), 'living_street': (2.8, 2, 0.6),
       'trunk_link': (3.4, 1, 1.5), 'primary_link': (3.3, 1, 1.5), 'secondary_link': (3.2, 1, 1.2), 'tertiary_link': (3.2, 1, 1.2), 'busway': (3.4, 2, 1.2)}
PARK_IN = PARK.buffer(25)                                   # the streets that edge IT Park are its own (their walks 3 m)
roads, services, footways = [], [], []
for wid, (tg, nds) in M.ways.items():
    h = tg.get('highway')
    if not h or tg.get('area') == 'yes' or tg.get('tunnel') in ('yes', 'culvert'): continue
    pts = M.pts(wid)
    if len(pts) < 2: continue
    L = LineString(pts)
    if L.length < 0.5 or not L.intersects(WORLD.buffer(60)): continue
    if h in CLS:
        lw, dl, wk = CLS[h]
        one = tg.get('oneway') in ('yes', '1', '-1') or (h.endswith('_link') and tg.get('oneway') != 'no')
        try: lanes = int(str(tg.get('lanes', '')).split(';')[0])
        except ValueError: lanes = 1 if one and dl > 1 else dl
        if one and 'lanes' not in tg: lanes = 2 if h in ('primary', 'secondary', 'trunk', 'tertiary') else 1
        lanes = max(1, min(lanes, 8))
        w = lanes * lw
        try:
            if 'width' in tg: w = max(3.0, float(str(tg['width']).replace('m', '').strip()))
        except ValueError: pass
        park = L.intersects(PARK_IN) and L.difference(PARK_IN).length < 0.5 * L.length
        roads.append({'id': wid, 'line': L, 'w': w, 'walk': 3.0 if park else wk, 'oneway': one, 'lanes': lanes, 'cls': h, 'name': tg.get('name', ''), 'park': park})
    elif h == 'service':
        services.append((wid, L, 5.0 if tg.get('service') == 'parking_aisle' else 3.8, tg.get('service', '')))
    elif h in ('footway', 'pedestrian', 'path', 'steps', 'cycleway'):
        footways.append((wid, L, 2.4 if h == 'pedestrian' else 1.6, h))
say('roads', len(roads), 'service', len(services), 'footways', len(footways))

def carriage(r): return r['line'].buffer(r['w'] / 2, cap_style='flat', join_style='round', quad_segs=4)
CARS = [carriage(r) for r in roads]
key = lambda p: (round(p[0], 2), round(p[1], 2))
ends = collections.defaultdict(list); node_deg = collections.Counter()
for r in roads:
    c = list(r['line'].coords)
    for p in (c[0], c[-1]): ends[key(p)].append(r['w'])
    for p in c: node_deg[key(p)] += 1
# joints: where two roads meet, a disc as wide as the widest of them, so that their flat ends close up
joints = [Point(p).buffer(max(ws) / 2, quad_segs=6) for p, ws in ends.items() if node_deg[p] >= 2]
road_raw = unary_union(CARS + joints)
say('carriageways', round(road_raw.area), 'm²')
closed = road_raw.buffer(5.0, quad_segs=6).buffer(-5.0, quad_segs=6)
fills = closed.difference(road_raw)
CTREE = shapely.STRtree(CARS)
medians, corners = [], []
for g in polys(fills):
    if g.area < 0.3: continue
    rr = g.minimum_rotated_rectangle; c = list(rr.exterior.coords)
    s1, s2 = math.hypot(c[1][0] - c[0][0], c[1][1] - c[0][1]), math.hypot(c[2][0] - c[1][0], c[2][1] - c[1][1])
    Lg, Wg = max(s1, s2), max(0.01, min(s1, s2))
    if Lg > 14 and g.area / Lg < 4.6 and Lg / Wg > 3.5:
        near = CTREE.query(g.buffer(0.4), predicate='intersects')
        if sum(1 for k in near if roads[k]['oneway']) >= 2: medians.append(g); continue
    corners.append(g)
ROAD = unary_union([road_raw] + corners).buffer(0)
MED = unary_union(medians).buffer(-0.05).buffer(0) if medians else GeometryCollection()
say('medians', len(medians), round(MED.area), 'm² · corners', len(corners))

# ── buildings ────────────────────────────────────────────────────────────────────────────────────────────────────────
blds = []
for wid, (tg, nds) in M.ways.items():
    if not ('building' in tg or 'building:part' in tg): continue
    if tg.get('building') in ('roof', 'carport') and 'building:levels' not in tg: continue
    g = way_poly(wid)
    if g is None or not g.intersects(WORLD): continue
    for p in polys(g): blds.append({'id': wid, 'poly': p, 'tags': tg, 'part': 'building:part' in tg and 'building' not in tg})
for rid, (tg, mem) in M.rels.items():
    if tg.get('type') == 'multipolygon' and 'building' in tg:
        g = rel_poly(rid)
        if g is None or g.is_empty or not g.intersects(WORLD): continue
        for gg in polys(g):
            if gg.area > 2: blds.append({'id': 'r%d' % rid, 'poly': gg, 'tags': tg, 'part': False})
# an outline with parts of its own inside it is drawn by its parts (the map's rule for buildings in three dimensions) —
# unless it is lower than they are: then it is the podium they stand on, and is drawn too
parts = [b for b in blds if b['part']]
WALLS = [0xefe6d2, 0xf2f0ea, 0xf0d6bc, 0xf2e3b0, 0xd5e4cf, 0xcfdde8, 0xefcfc8, 0xd9d7d0, 0xe9dcc4, 0xf4ecdc]
ROOFS = [0x8f4a35, 0xa3412f, 0x4a6a92, 0x5a7856, 0x80868a, 0x6e5a48, 0x9a6b40, 0xa9aaa6, 0x3f5f7e]
def floors_of(tg):
    try: return float(str(tg.get('building:levels', '')).split(';')[0])
    except ValueError: return None
def height_of(b):
    tg = b['tags']
    if b['id'] in Y2021 and Y2021[b['id']] is not None: return Y2021[b['id']][0]
    try:
        if 'height' in tg: return float(str(tg['height']).replace('m', '').split(';')[0])
    except ValueError: pass
    lv = floors_of(tg); A = b['poly'].area; t = tg.get('building', tg.get('building:part', 'yes'))
    if lv:
        per = 3.0 if t in ('apartments', 'residential', 'house', 'hotel', 'dormitory') else 3.7
        return lv * per + (1.2 if lv > 3 else 0.6)
    hh = h32(b['id']) % 100 / 100
    if t in ('house', 'detached', 'semidetached_house', 'terrace'): return 4.2 + hh * 3.2
    if t in ('roof', 'carport', 'shed', 'hut'): return 3.0
    if t in ('church', 'cathedral', 'chapel'): return 11.0
    if A < 60: return 3.4 + hh * 2.0
    if A < 160: return 4.8 + hh * 3.0
    if A < 500: return 6.5 + hh * 4.0
    if A < 2000: return 9.0 + hh * 5.0
    return 12.0 + hh * 4.0
def kind_of(b, h):
    tg = b['tags']; t = tg.get('building', tg.get('building:part', 'yes')); A = b['poly'].area; nm = tg.get('name', '')
    if nm in LOOK: return LOOK[nm][0]
    if b['id'] in GREEN_BANDS: return 1
    if t in ('roof', 'carport'): return 8
    if t in ('apartments', 'residential', 'dormitory') and h > 14: return 1
    if t == 'hotel': return 7
    if t in ('commercial', 'office') and h > 24: return 2 if h32(b['id'], 'g') % 3 == 0 else 3
    if t in ('commercial', 'office', 'yes') and h > 14: return 3
    if t in ('retail', 'supermarket', 'mall'): return 12 if A > 3000 else 5
    if t in ('industrial', 'warehouse', 'hangar'): return 4
    if t in ('house', 'detached', 'semidetached_house'): return 0
    if t == 'terrace': return 9
    if t in ('school', 'university', 'college', 'hospital', 'government', 'public', 'civic', 'church', 'cathedral', 'chapel', 'temple'): return 3 if h > 9 else 15
    if A < 220 and h < 9: return 0
    if h < 9: return 5 if t == 'commercial' else 15
    return 3 if A > 900 else 1
for b in blds: b['h'] = height_of(b)
if parts:
    PT = shapely.STRtree([b['poly'].representative_point() for b in parts])
    for b in blds:
        if b['part']: continue
        inside = PT.query(b['poly'], predicate='contains')
        if len(inside) and b['h'] >= max(parts[k]['h'] for k in inside) - 1: b['skip'] = True
for b in blds:
    b['kind'] = kind_of(b, b['h'])
    nm = b['tags'].get('name', ''); hh = h32(b['id'], 'c')
    b['wall'] = LOOK[nm][1] if nm in LOOK else (0xeeeae2 if b['id'] in GREEN_BANDS else WALLS[hh % len(WALLS)])
    small = b['kind'] in (0, 9, 15) and b['h'] < 9 and b['poly'].area < 600
    b['shape'] = (1 if hh % 3 else 2) if small else 0
    b['pitch'] = 22 + hh % 14 if b['shape'] else 0
    b['roof'] = ROOFS[(hh >> 5) % len(ROOFS)] if b['shape'] else (0x8f8d88 if b['h'] > 9 else ROOFS[(hh >> 5) % len(ROOFS)])
    lv = floors_of(b['tags'])
    b['levels'] = int(lv) if lv else max(1, int(round(b['h'] / 3.1)))
say('buildings', len(blds), '· parts', len(parts), '· outlines drawn by their parts', sum(1 for b in blds if b.get('skip')))
BUILT = [b for b in blds if b['id'] not in SITE_WAYS and not b.get('skip') and Y2021.get(b['id'], 1) is not None]
BUILDINGS = unary_union([b['poly'] for b in blds if not b['part']]).buffer(0)
say('kept', len(BUILT), 'buildings')

# ── areas: lots, greens, bare ground, water ──────────────────────────────────────────────────────────────────────────
def area_kind(tg):
    if tg.get('amenity') == 'parking' or tg.get('parking') == 'surface': return 0
    if tg.get('leisure') in ('park', 'garden', 'pitch', 'golf_course', 'playground', 'common', 'recreation_ground') or tg.get('landuse') in ('grass', 'meadow', 'forest', 'village_green', 'recreation_ground', 'cemetery', 'orchard', 'farmland') or tg.get('natural') in ('wood', 'scrub', 'grassland', 'heath', 'wetland'): return 1
    if tg.get('highway') == 'pedestrian' or tg.get('place') == 'square' or tg.get('amenity') == 'bus_station': return 2
    if tg.get('landuse') in ('construction', 'brownfield', 'greenfield') or tg.get('natural') in ('bare_rock', 'sand'): return 3
    if tg.get('natural') == 'water' or tg.get('leisure') == 'swimming_pool' or tg.get('water'): return 4
    return None
AREAS = []                                                  # (kind, polygon, map id)
for wid, (tg, nds) in M.ways.items():
    k = area_kind(tg)
    if k is None or 'building' in tg: continue
    g = way_poly(wid)
    if g is None or not g.intersects(WORLD) or g.area < 4: continue
    AREAS.append((k, g, wid))
for rid, (tg, mem) in M.rels.items():
    k = area_kind(tg)
    if k is None or tg.get('type') != 'multipolygon' or 'building' in tg: continue
    g = rel_poly(rid)
    if g is None or g.is_empty or not g.intersects(WORLD): continue
    AREAS.append((k, g, 'r%d' % rid))
NOT_PAVED = unary_union([g for k, g, _ in AREAS if k in (0, 1, 3, 4)])
say('areas', len(AREAS))

# ── walks ────────────────────────────────────────────────────────────────────────────────────────────────────────────
bands = [r['line'].buffer(r['w'] / 2 + r['walk'], cap_style='flat', join_style='round', quad_segs=4) for r in roads if r['walk'] > 0.2]
PARK_PAVED = PARK.difference(NOT_PAVED)                      # IT Park's paved ground, at the walks' height
WALK = unary_union(bands + [PARK_PAVED]).difference(ROAD).difference(MED).difference(BUILDINGS.buffer(0.05)).buffer(0)
WALK = unary_union([g for g in polys(WALK) if g.area > 1.5])
say('walks', round(WALK.area), 'm²')
for G in (BUILDINGS, ROAD, MED, PARK, WALK, NOT_PAVED): shapely.prepare(G)

# ── trees, palms, lamps, cars ────────────────────────────────────────────────────────────────────────────────────────
THINGS = []                                                 # as tilework's p: (0 tree, x, z, its kind, size dm) · (1 palm, x, z, 0, height dm) · (2 lamp, x, z, the arm's way °, 0) · (5 car, x, z, °, colour)
tp = np.array([M.nodes[n] for n, t in M.ntags.items() if t.get('natural') == 'tree'])
tp = tp[(tp[:, 0] >= X0) & (tp[:, 0] < X1) & (tp[:, 1] >= Z0) & (tp[:, 1] < Z1)]
in_med = shapely.contains_xy(MED, tp[:, 0], tp[:, 1]) if not MED.is_empty else np.zeros(len(tp), bool)
in_park = shapely.contains_xy(PARK, tp[:, 0], tp[:, 1])
for (x, z), m, pk in zip(tp, in_med, in_park):
    hh = h32(round(x, 1), round(z, 1))
    if m: THINGS.append((1, x, z, 0, 95 + hh % 50)); continue          # IT Park's medians: palms (his pictures of 5/3/2021)
    kind = 1 if pk and hh % 3 else (0 if hh % 2 else 1)
    THINGS.append((0, x, z, kind, 24 + hh % 22))
for wid, (tg, nds) in M.ways.items():
    if tg.get('natural') != 'tree_row' or len(M.pts(wid)) < 2: continue
    L = LineString(M.pts(wid)); n = max(1, int(L.length / 9))
    for k in range(n + 1):
        q = L.interpolate(k / n, normalized=True)
        if X0 <= q.x < X1 and Z0 <= q.y < Z1: THINGS.append((0, q.x, q.y, 1, 20 + h32(wid, k) % 10))
say('trees of the map', len(THINGS))
# woods and parks with no trees of their own mapped: a grove, sparser in a park
for k, g, aid in AREAS:
    if k != 1 or g.area < 300: continue
    tg = M.ways[aid][0] if isinstance(aid, int) else M.rels[int(aid[1:])][0]
    wood = tg.get('natural') in ('wood', 'scrub') or tg.get('landuse') in ('forest', 'orchard')
    if not wood and tg.get('leisure') not in ('park', 'garden', 'golf_course'): continue
    gg = g.intersection(WORLD)
    if gg.is_empty: continue
    step = 9.0 if wood else 18.0
    mnx, mnz, mxx, mxz = gg.bounds
    xs, zs = np.meshgrid(np.arange(mnx + step / 2, mxx, step), np.arange(mnz + step / 2, mxz, step))
    xs, zs = xs.ravel(), zs.ravel()
    if not len(xs): continue
    hs = np.array([h32(round(a), round(b), 'w') for a, b in zip(xs, zs)], dtype=np.int64)
    xs = xs + ((hs % 100) / 100 - 0.5) * step * 0.8; zs = zs + (((hs >> 8) % 100) / 100 - 0.5) * step * 0.8
    shapely.prepare(gg)
    ok = shapely.contains_xy(gg, xs, zs) & ~shapely.contains_xy(BUILDINGS, xs, zs) & ~shapely.contains_xy(ROAD, xs, zs)
    if not wood: ok &= (hs % 3 == 0)
    for x, z, hh in zip(xs[ok], zs[ok], hs[ok]): THINGS.append((0, x, z, 0 if hh % 4 else 2, 26 + int(hh) % 24))
say('with groves', len(THINGS))
# street lights: along IT Park's streets every 28 m at the kerb, on the big roads every 36 m
cand = []
for r in roads:
    if not (r['park'] or r['cls'] in ('primary', 'secondary', 'trunk')): continue
    step = 28.0 if r['park'] else 36.0; L = r['line']
    for k in range(int(L.length / step)):
        s = (k + 0.5) * step; q = L.interpolate(s); q2 = L.interpolate(min(L.length, s + 0.5))
        dx, dz = q2.x - q.x, q2.y - q.y; ln = math.hypot(dx, dz) or 1; dx /= ln; dz /= ln
        for side in ((1,) if r['oneway'] or r['park'] else (1, -1)):
            nx, nz = -dz * side, dx * side
            off = r['w'] / 2 + 0.7
            cand.append((q.x + nx * off, q.y + nz * off, math.degrees(math.atan2(-nz, -nx))))
if cand:
    C = np.array(cand); ok = shapely.contains_xy(WALK, C[:, 0], C[:, 1])
    for x, z, a in C[ok]: THINGS.append((2, x, z, a, 0))
say('with lamps', len(THINGS))
# cars in the lots (fewer in 2021: a lot about a third full)
cand = []
for k, g, aid in AREAS:
    if k != 0 or g.area < 150: continue
    gi = g.buffer(-1.5)
    if gi.is_empty: continue
    rr = g.minimum_rotated_rectangle; c = list(rr.exterior.coords)
    e = max(range(4), key=lambda i: math.hypot(c[i + 1][0] - c[i][0], c[i + 1][1] - c[i][1]))
    ux, uz = c[e + 1][0] - c[e][0], c[e + 1][1] - c[e][1]; ln = math.hypot(ux, uz); ux, uz = ux / ln, uz / ln
    a = math.degrees(math.atan2(uz, ux)) + 90
    other = max(math.hypot(c[(e + 2) % 4][0] - c[(e + 1) % 4][0], c[(e + 2) % 4][1] - c[(e + 1) % 4][1]), 1)
    vx, vz = -uz, ux                                         # across the lot: towards its middle, whichever way the rectangle turns
    if (rr.centroid.x - c[e][0]) * vx + (rr.centroid.y - c[e][1]) * vz < 0: vx, vz = -vx, -vz
    pts = [(c[e][0] + ux * (i + 1.3) + vx * j, c[e][1] + uz * (i + 1.3) + vz * j) for i in np.arange(0, ln, 2.6) for j in np.arange(2.8, other, 6.0)]
    pts = [(x, z) for x, z in pts if h32(round(x, 1), round(z, 1), 'car') % 3 == 0]
    if not pts: continue
    P = np.array(pts); shapely.prepare(gi)
    ok = shapely.contains_xy(gi, P[:, 0], P[:, 1]) & ~shapely.contains_xy(BUILDINGS, P[:, 0], P[:, 1])
    for x, z in P[ok]:
        hh = h32(round(x, 1), round(z, 1), 'car'); THINGS.append((5, x, z, a + (180 if hh % 2 else 0), hh % 9))
say('with cars', len(THINGS))

# ── paint ────────────────────────────────────────────────────────────────────────────────────────────────────────────
LINES = []                                                  # (kind, width m, line) — 0 yellow · 3 zebra bars · 5 white broken
junction_pts = [p for p, n in node_deg.items() if n >= 3 or (n >= 2 and len(ends.get(p, [])) >= 2)]
JDISC = [Point(p).buffer(9.0, quad_segs=4) for p in junction_pts]
JTREE = shapely.STRtree(JDISC)
def clipped(r, L):
    g = L.intersection(CARS[r['_i']].buffer(-0.15))
    near = JTREE.query(g)
    if len(near): g = g.difference(unary_union([JDISC[k] for k in near]))
    return [q for q in lines(g) if q.length > 1.0]
def offset(L, d):
    try:
        o = L.offset_curve(d, quad_segs=4, join_style='round')
        return lines(o)
    except Exception: return []
for i, r in enumerate(roads): r['_i'] = i
for r in roads:
    L = r['line']
    if L.length < 8: continue
    if r['oneway'] and r['lanes'] >= 2:
        for k in range(1, r['lanes']):
            for o in offset(L, -r['w'] / 2 + k * r['w'] / r['lanes']):
                for q in clipped(r, o): LINES.append((5, 0.12, q))
    elif not r['oneway'] and r['lanes'] >= 2 and r['cls'] not in ('residential', 'living_street'):
        if r['cls'] in ('primary', 'secondary', 'trunk'):
            for d in (-0.1, 0.1):
                for o in offset(L, d):
                    for q in clipped(r, o): LINES.append((0, 0.1, q))
        else:
            for q in clipped(r, L): LINES.append((5, 0.12, q))
        if r['lanes'] >= 4:
            for d in (-r['w'] / 4, r['w'] / 4):
                for o in offset(L, d):
                    for q in clipped(r, o): LINES.append((5, 0.12, q))
road_by_node = collections.defaultdict(list)
for r in roads:
    for p in r['line'].coords: road_by_node[key(p)].append(r)
ZEBRAS = 0
for n, t in M.ntags.items():
    if t.get('highway') != 'crossing' or t.get('crossing') in ('unmarked', 'no'): continue
    x, z = M.nodes[n]
    if not (X0 <= x < X1 and Z0 <= z < Z1): continue
    rs = road_by_node.get(key((x, z)))
    if not rs: continue
    r = rs[0]; L = r['line']; s = L.project(Point(x, z)); q0 = L.interpolate(max(0, s - 1)); q1 = L.interpolate(min(L.length, s + 1))
    dx, dz = q1.x - q0.x, q1.y - q0.y; ln = math.hypot(dx, dz) or 1; dx /= ln; dz /= ln
    half = r['w'] / 2 - 0.1
    LINES.append((3, 3.0, LineString([(x - dz * half, z + dx * half), (x + dz * half, z - dx * half)]))); ZEBRAS += 1
say('lines', len(LINES), 'zebras', ZEBRAS)

# ── into tiles ───────────────────────────────────────────────────────────────────────────────────────────────────────
# the ground the hand-built park lays itself (park/plan.json `ground`: streets, paths, lawns, their own heights): nothing of
# it is written into the tiles, and the tiles' flat base is opened under it (h). What goes into _baked.pickle for site.py stays whole.
_plan = json.load(open(os.path.join(HERE, '..', 'park', 'plan.json')))
OWN = unary_union([Polygon(_plan['ground']).buffer(0), *[Polygon(h) for h in _plan['holes']]]); shapely.prepare(OWN)          # (`holes`: where the ground is open to a floor below it)
say('left to the park: %.0f m2' % OWN.area)
CLEAR = unary_union([Polygon(h) for h in _plan.get('clear', [])]); shapely.prepare(CLEAR)          # (`clear`: the tiles' ground, but what stands and is painted on it is the park's own: park/padriga.js)
def but_own(g): return g.difference(OWN) if OWN.intersects(g) else g
BUILT = [b for b in BUILT if not OWN.contains(b['poly'].centroid)]          # (the garden's own houses and tents: park/street.js, park/market.js)
def simple_pieces(g):
    """polygons without holes: a polygon with a hole is cut across it (by a line through a point of the hole)"""
    out, stack, guard = [], list(polys(g)), 0
    while stack and guard < 50000:
        guard += 1; p = stack.pop()
        if p.area < 0.05: continue
        if not p.interiors: out.append(p); continue
        c = Polygon(p.interiors[0]).representative_point(); mnx, mnz, mxx, mxz = p.bounds
        cut = box(mnx - 1, mnz - 1, c.x, mxz + 1) if (mxx - mnx) >= (mxz - mnz) else box(mnx - 1, mnz - 1, mxx + 1, c.y)
        stack += polys(p.intersection(cut)) + polys(p.difference(cut))
    return out
def ring_pts(p, tol):
    if tol: p = p.simplify(tol, preserve_topology=True)
    if p.is_empty or not isinstance(p, Polygon): return None
    c = list(p.exterior.coords)[:-1]
    if len(c) < 3: return None
    a = sum(c[i][0] * c[(i + 1) % len(c)][1] - c[(i + 1) % len(c)][0] * c[i][1] for i in range(len(c)))
    if abs(a) < 0.02: return None
    return c if a > 0 else c[::-1]
def enc_dm(c, ox, oz): return [v for (x, z) in c for v in (int(round((x - ox) * 10)), int(round((z - oz) * 10)))]
ROAD_NEAR = ROAD.buffer(0.12); shapely.prepare(ROAD_NEAR)
def walk_rec(p, ox, oz, kind):
    c = ring_pts(p, 0.04)
    if c is None: return None
    n = len(c)
    mx = np.array([(c[i][0] + c[(i + 1) % n][0]) / 2 for i in range(n)]); mz = np.array([(c[i][1] + c[(i + 1) % n][1]) / 2 for i in range(n)])
    ln = np.array([math.hypot(c[(i + 1) % n][0] - c[i][0], c[(i + 1) % n][1] - c[i][1]) for i in range(n)])
    kerb = list(shapely.contains_xy(ROAD_NEAR, mx, mz) & (ln > 0.02)) if kind == 3 else [False] * n
    runs = []
    if all(kerb): runs = [(0, n)]
    elif any(kerb):
        start = next(i for i in range(n) if kerb[i] and not kerb[i - 1]); i = start
        for _ in range(n):
            if kerb[i % n] and not kerb[(i - 1) % n]:
                m = 0
                while kerb[(i + m) % n] and m < n: m += 1
                runs.append((i % n, m))
            i += 1
    rec = [kind, len(runs)]
    for s0, m in runs: rec += [s0, m]
    px, pz = 0, 0
    for x, z in c:
        X, Z = int(round((x - ox) * 100)), int(round((z - oz) * 100)); rec += [X - px, Z - pz]; px, pz = X, Z
    return rec
tiles = {}
def tile(i, j):
    k = (i, j)
    if k not in tiles: tiles[k] = {'v': 1, 'i': i, 'j': j, 'g': 1, 'a': [], 'b': [], 'bx': [], 'o': [], 'w': [], 'm': [], 'p': [], 'r': []}
    return tiles[k]
for i in range(int(X0 // T), int(X1 // T)):
    for j in range(int(Z0 // T), int(Z1 // T)): tile(i, j)
def pieces(g):
    """(i, j, piece) for each tile and cell a geometry covers: the pieces small, without holes"""
    g = g.intersection(WORLD)
    if g.is_empty: return
    mnx, mnz, mxx, mxz = g.bounds
    for i in range(int(math.floor(mnx / T)), int(math.floor((mxx - 1e-6) / T)) + 1):
        for j in range(int(math.floor(mnz / T)), int(math.floor((mxz - 1e-6) / T)) + 1):
            part = g.intersection(box(i * T, j * T, (i + 1) * T, (j + 1) * T))
            if part.is_empty: continue
            a, b, c, d = part.bounds
            cells = [box(x, z, x + CELL, z + CELL) for x in np.arange(i * T, (i + 1) * T, CELL) for z in np.arange(j * T, (j + 1) * T, CELL) if x < c and x + CELL > a and z < d and z + CELL > b]
            if not cells: continue
            shapely.prepare(part)
            for q in shapely.intersection(part, np.array(cells, dtype=object)):
                for p in simple_pieces(but_own(q)): yield i, j, p
def put_area(key_, g, kind, tol=0.08):
    for i, j, p in pieces(g):
        c = ring_pts(p, tol)
        if c: tile(i, j)[key_].append([kind] + enc_dm(c, i * T, j * T))
def put_walk(g, kind):
    for i, j, p in pieces(g):
        rec = walk_rec(p, i * T, j * T, kind)
        if rec and len(rec) > 2 + 2 * rec[1] + 4: tile(i, j)['w'].append(rec)
say('areas → tiles')
for k, g, aid in AREAS: put_area('a', g, k)
for wid, L, w, h in footways:
    put_area('a', L.buffer(w / 2, cap_style='round', quad_segs=3).difference(ROAD).difference(BUILDINGS).difference(WALK), 2)
say('service ways → tiles')
for wid, L, w, sv in services:
    for q in lines(but_own(L.intersection(WORLD).difference(ROAD).difference(BUILDINGS))):
        if q.length < 2: continue
        q = q.simplify(0.1)
        for i, j, sq in [(int(math.floor(q.centroid.x / T)), int(math.floor(q.centroid.y / T)), None)]:
            if (i, j) in tiles: tiles[(i, j)]['r'].append([int(round(w / 2 * 10)), 1] + enc_dm(list(q.coords), i * T, j * T))
say('roads → tiles')
put_area('o', ROAD, 0, 0.05)
say('walks → tiles')
put_walk(WALK, 3)
if not MED.is_empty:
    say('medians → tiles')
    put_walk(MED, 7)
    put_walk(MED.buffer(-0.3), 17)
say('buildings → tiles')
# the front of each building: its edge nearest a roadway's edge
segs = []
for p in polys(ROAD):
    for ring in [p.exterior] + list(p.interiors):
        c = np.asarray(ring.coords)
        for k in range(0, len(c) - 1, 8): segs.append(LineString(c[k:k + 9]))
ETREE = shapely.STRtree(segs)
recs = []
for b in BUILT:
    p = b['poly'].simplify(0.1, preserve_topology=True)
    if not isinstance(p, Polygon) or p.area < 2: continue
    c = ring_pts(p, 0)
    if not c: continue
    cx, cz = p.centroid.x, p.centroid.y
    if not (X0 <= cx < X1 and Z0 <= cz < Z1): continue
    recs.append((b, c, cx, cz))
mids, owner = [], []
for k, (b, c, cx, cz) in enumerate(recs):
    for e in range(len(c)):
        a, q = c[e], c[(e + 1) % len(c)]
        if math.hypot(q[0] - a[0], q[1] - a[1]) > 2: mids.append(((a[0] + q[0]) / 2, (a[1] + q[1]) / 2)); owner.append((k, e))
D = np.full(len(mids), 1e9)
if mids:
    idx, dist = ETREE.query_nearest(shapely.points(np.array(mids)), max_distance=120, return_distance=True)
    for m, d in zip(idx[0], dist): D[m] = min(D[m], d)
front = {}
for (k, e), d in zip(owner, D):
    if k not in front or d < front[k][0]: front[k] = (d, e)
park_near = PARK.buffer(120); shapely.prepare(park_near)
for k, (b, c, cx, cz) in enumerate(recs):
    i, j = int(math.floor(cx / T)), int(math.floor(cz / T)); t = tile(i, j)
    near = park_near.contains(Point(cx, cz))
    flags = (1 if near else 0) | (4 if b['kind'] == 1 else 0)
    t['b'].append([int(round(b['h'] * 10)), b['kind']] + enc_dm(c, i * T, j * T))
    t['bx'].append([b['shape'], b['pitch'], b['roof'], b['wall'], b['levels'], front.get(k, (0, 0))[1], h32(b['id']) % 65536, flags, 0, 0, 0, 0])
say('things → tiles')
for (k, x, z, a, bb) in THINGS:
    if not (X0 <= x < X1 and Z0 <= z < Z1) or OWN.contains(Point(x, z)) or CLEAR.contains(Point(x, z)): continue
    i, j = int(math.floor(x / T)), int(math.floor(z / T))
    tile(i, j)['p'].append([k, int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), int(round(a)), int(bb)])
say('paint → tiles')
for kind, w, L in LINES:
    for q in lines(but_own(L.intersection(WORLD)).difference(CLEAR)):
        mnx, mnz, mxx, mxz = q.bounds
        for i in range(int(math.floor(mnx / T)), int(math.floor((mxx - 1e-6) / T)) + 1):
            for j in range(int(math.floor(mnz / T)), int(math.floor((mxz - 1e-6) / T)) + 1):
                for s in lines(q.intersection(box(i * T, j * T, (i + 1) * T, (j + 1) * T))):
                    if s.length < 0.6: continue
                    s = s.simplify(0.05)
                    tile(i, j)['m'].append([kind, int(round(w * 100))] + [v for (x, z) in s.coords for v in (int(round((x - i * T) * 100)), int(round((z - j * T) * 100)))])

for (i, j), t in tiles.items():
    sq = box(i * T, j * T, (i + 1) * T, (j + 1) * T)
    if sq.intersects(OWN): t['h'] = [enc_dm(ring_pts(p, 0), i * T, j * T) for q in polys(sq.difference(OWN)) for p in shapely.constrained_delaunay_triangles(q).geoms if ring_pts(p, 0)]          # (triangles: the page draws each piece as a fan)
# ── write ────────────────────────────────────────────────────────────────────────────────────────────────────────────
os.makedirs(os.path.join(OUT, 'tiles'), exist_ok=True)
for f in os.listdir(os.path.join(OUT, 'tiles')): os.remove(os.path.join(OUT, 'tiles', f))
index_tiles = []
for (i, j), t in sorted(tiles.items()):
    for k in [k for k, v in t.items() if isinstance(v, list) and not v]: del t[k]
    s = json.dumps(t, separators=(',', ':'))
    with open(os.path.join(OUT, 'tiles', '%d_%d.json' % (i, j)), 'w') as f: f.write(s)
    index_tiles.append([i, j, len(s)])
index = {'v': 1, 'tile': T, 'origin': [LAT0, LON0], 'bounds': [X0, X1, Z0, Z1], 'tiles': index_tiles, 'yellow': {},
         'note': 'Cebu: the tiles data/bake.py writes from OpenStreetMap (README: cebu). No routes: he went on foot.'}
with open(os.path.join(OUT, 'index.json'), 'w') as f: json.dump(index, f, separators=(',', ':'))
with open(os.path.join(OUT, 'routes.json'), 'w') as f: json.dump([], f)
with open(os.path.join(OUT, 'places.json'), 'w') as f:      # (no place here waits for the bake to find its spot: every one has its own, the site's — data/site.py)
    json.dump({'note': 'Written by places/cebu/data/bake.py: do not edit. The spots the bake finds for the atlas places at level 1 that have none: none here.', 'places': {}}, f)
say('wrote', len(index_tiles), 'tiles,', round(sum(t[2] for t in index_tiles) / 1e6, 1), 'MB; the biggest', max(index_tiles, key=lambda t: t[2]))
with open(os.path.join(HERE, 'osm', '_baked.pickle'), 'wb') as f:
    pickle.dump({'ROAD': ROAD, 'MED': MED, 'WALK': WALK, 'PARK': PARK, 'BUILDINGS': BUILDINGS,
                 'blds': [(b['id'], b['poly'], b['h'], b['kind'], b['wall'], b['tags'].get('name', ''), b['part'], bool(b.get('skip')), b['id'] in Y2021 and Y2021[b['id']] is None) for b in blds],
                 'trees': [(x, z, k, bb) for (k, x, z, a, bb) in THINGS if k in (0, 1)],
                 'roads': [(r['id'], r['line'], r['w'], r['name'], r['park'], r['oneway']) for r in roads], 'AREAS': AREAS}, f)
say('done')
