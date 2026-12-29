"""THE WALK ZONES of the world, a list of rows (walkzones.json; A2): the tiles, the rules and the code are one for all.
(run 10, sides) The first: the zone round Anza he drew (Project doc south-bay-mo-rong-ca-vung.md, 25/11): north Del Amo Blvd,
south Torrance Blvd, west Victor St, east Madrona Ave, and the block of shops at the north-east corner of Hawthorne Blvd and
Del Amo Blvd with In-N-Out. Inside it he walks anywhere outdoors; what stops him is what would stop a person:

  · the tiles' buildings (their outlines, `b`), and the hand-built sites' own (amie.json building.outer, anza.json
    house.outline — the sites keep their own floors and solids, and join the zone where their walk areas lie);
  · water (the tiles' areas of kind 4).

(A1) Walls, fences, hedges, trunks, poles, posts, cabinets and parked cars are NOT here: the page takes them from the same
tile it draws them from, as it draws them (engine/world/solids.js), so they can never differ from the picture. An open roof
on posts (a building of kind 8: a canopy, a carport) is not closed either: its posts are solids, under it he walks.

and where he stands is what is drawn: a walk, a strip or a corner at the kerb's 0.12, a median 0.15, an apron 0.04, the
roadway and the rest -0.02 (the tiles' own heights: engine/world/tilework.js Y).

    python3 walkzone.py [zone's id …] [the map's .osm files …]   -> ../world/zones.json, ../world/zones/<id>.json
                                                     with no map file the edges stay as the last zones.json has them (a bake
                                                     changed the tiles alone); with no id, every zone

The zone's edge comes from the map: the four streets by name (each street's own line, so the edge follows them where
they bend), taken 18 m outward so that a boundary street's far walk is inside; the shops' block is the map's landuse
polygon that holds the In-N-Out building at that corner — the one nearest to where the two streets cross (the map has several
of the name, and their order in the files says nothing); none within 300 m of it: the script stops. Written in cells of 50 m: in each, what is closed (blocked: outlines grown by the
walker's radius, so his middle may go to the edge) and what is raised, as outlines in decimetres from the cell's corner.
It is read off the BAKED tiles: run it again after a bake (checks.mjs compares the tiles' fingerprint it records)."""
import json, os, re, sys, glob, math, hashlib
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
TILES = os.path.join(HERE, '..', 'world', 'tiles')
T, CELL, R = 500.0, 50.0, 0.19
LAT0, LON0 = 33.92290, -118.39500                                                    # (world.py's projection)
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
ZONES = json.load(open(os.path.join(HERE, 'walkzones.json')))['zones']
NAMES = {n for z in ZONES for e in z.get('edges', {}).values() for n in e} | {n for z in ZONES if z.get('shops') for n in (z['shops']['name'], *z['shops']['at'])}
WORLD = os.path.join(HERE, '..', 'world')
HEAD = 2.2                                                                          # what a walker needs over him

def read_map(files):
    nodes, ways = {}, []
    for fn in files:
        for ev, el in ET.iterparse(fn):
            if el.tag == 'node': nodes[el.get('id')] = ((float(el.get('lon')) - LON0) * KX, -(float(el.get('lat')) - LAT0) * KZ)
            elif el.tag == 'way':
                tg = {g.get('k'): g.get('v') for g in el.findall('tag')}
                if tg.get('name') in NAMES or tg.get('landuse') in ('retail', 'commercial'):
                    ways.append((el.get('id'), tg, [x.get('ref') for x in el.findall('nd')]))
                el.clear()
    return nodes, ways


def zone_outline(row, nodes, ways):
    EDGES, SHOPS, OUT = row['edges'], row.get('shops'), row['out']
    lines = {k: [] for k in EDGES}
    for wid, tg, nd in ways:
        for k, n in EDGES.items():
            if tg.get('name') in n and 'highway' in tg and not tg['highway'].endswith('_link'):
                p = [nodes[x] for x in nd if x in nodes]
                if len(p) >= 2: lines[k].append(LineString(p))
    U = {k: unary_union(v) for k, v in lines.items()}
    def side(k):                                                                      # the half of the world on the zone's side of a street, from its line taken OUT metres outward
        g = U[k]; x0, z0, x1, z1 = g.bounds; F = 1e5
        xs = [x0 + (x1 - x0) * i / 400 for i in range(401)] if k in ('north', 'south') else None
        zs = [z0 + (z1 - z0) * i / 400 for i in range(401)] if k in ('east', 'west') else None
        def cut(a, b):
            c = g.intersection(LineString([a, b])); pts = [q for q in getattr(c, 'geoms', [c]) if not q.is_empty]
            return [(q.x, q.y) for q in pts if q.geom_type == 'Point']
        P = []
        if xs:
            for x in xs:
                c = cut((x, -F), (x, F))
                if c: P.append((x, (min if k == 'north' else max)(z for _, z in c) + (-OUT if k == 'north' else OUT)))
            far = F if k == 'north' else -F
            P = [(-F, P[0][1])] + P + [(F, P[-1][1]), (F, far), (-F, far)]
        else:
            for z in zs:
                c = cut((-F, z), (F, z))
                if c: P.append(((min if k == 'west' else max)(x for x, _ in c) + (-OUT if k == 'west' else OUT), z))
            far = F if k == 'west' else -F
            P = [(P[0][0], -F)] + P + [(P[-1][0], F), (far, F), (far, -F)]
        return Polygon(P).buffer(0)
    Z = side('north').intersection(side('south')).intersection(side('west')).intersection(side('east'))
    block = None; S = row.get('shops')                                                  # (the shop, the crossing it stands at, how near)
    if S:
        poly = lambda nd: Polygon([nodes[x] for x in nd if x in nodes]).buffer(0)
        street = lambda n: unary_union([LineString([nodes[x] for x in nd if x in nodes]) for _, tg, nd in ways if tg.get('name') == n and 'highway' in tg and sum(x in nodes for x in nd) >= 2])
        corner = street(S['at'][0]).intersection(street(S['at'][1])).centroid
        shops = sorted((poly(nd).distance(corner), wid, poly(nd)) for wid, tg, nd in ways if tg.get('name') == S['name'] and len(nd) > 3)
        if corner.is_empty: raise SystemExit('walk zone: %s and %s do not cross in the files given' % tuple(S['at']))
        if not shops or shops[0][0] > S['near']: raise SystemExit('walk zone: no %s within %.0f m of %s / %s (nearest: %s)' % (S['name'], S['near'], *S['at'], ['%s at %.0f m' % (w, d) for d, w, _ in shops[:1]]))
        # (of the landuse polygons that hold it, the smallest: a block, not a district drawn over it)
        held = sorted((poly(nd).area, wid, tg.get('name'), poly(nd)) for wid, tg, nd in ways if tg.get('landuse') in ('retail', 'commercial') and len(nd) > 3 and poly(nd).contains(shops[0][2].centroid))
        if not held: raise SystemExit('walk zone: no retail or commercial landuse holds %s (way %s)' % (S['name'], shops[0][1]))
        block = held[0][1:]
        Z = unary_union([Z, block[2].buffer(OUT, join_style=2)])
    Z = Z if Z.geom_type == 'Polygon' else max(Z.geoms, key=lambda g: g.area)
    return Z.simplify(0.5), block


def tiles_in(bx):
    out = []
    for f in sorted(glob.glob(os.path.join(TILES, '*.json'))):
        i, j = map(int, os.path.basename(f)[:-5].split('_'))
        if (i + 1) * T < bx[0] or i * T > bx[2] or (j + 1) * T < bx[1] or j * T > bx[3]: continue
        out.append((i, j, f))
    return out


def quads(k, ox, oz):
    n = (len(k) - 1) >> 2; x = z = 0; A, B = [], []
    for i in range(n):
        x += k[1 + 4 * i]; z += k[2 + 4 * i]
        A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
    out = []
    for i in range(n - 1):
        p = Polygon([A[i], A[i + 1], B[i + 1], B[i]]); p = p if p.is_valid else p.buffer(0)
        if p.area > 1e-3: out.append(p)
    return out


def decks(t, ox, oz):
    """a ramp where it comes down to the ground: (its foot: the deck lower than a kerb's step up to half a metre — where a
    walker would go up it, and a freeway's ramp is no ground of his), (its body: the deck on its fill, walls down to the ground)"""
    foot, body = [], []
    for f in t.get('f', []):
        P = [(ox + f[k] / 10, oz + f[k + 1] / 10, f[k + 2] / 100, f[k + 3]) for k in range(6, len(f) - 3, 4)]
        for a, b in zip(P, P[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1]); hi, lo = max(a[2], b[2]), min(a[2], b[2])
            if L < 0.01 or hi < 0.05 or lo < -0.05: continue
            nx, nz = -(b[1] - a[1]) / L, (b[0] - a[0]) / L; A, B = int(a[3]), int(b[3])
            side = lambda q, s: f[2 + s] / 10 - (q >> 8 + 8 * s & 255) / 10                      # (its edge there: drawn in where the deck tapers)
            (al, ar), (bl, br) = (tuple(side(q, s) + (0.45 if lo < 1.6 and (A >> s & B >> s & 1 or A >> 28 + s & 1) else 0.0) for s in (0, 1)) for q in (A, B))   # (a rail overhangs its wall: in his way only where it is low)
            g = Polygon([(a[0] - nx * al, a[1] - nz * al), (b[0] - nx * bl, b[1] - nz * bl), (b[0] + nx * br, b[1] + nz * br), (a[0] + nx * ar, a[1] + nz * ar)]); g = g if g.is_valid else g.buffer(0)
            if lo < 0.5: foot.append(g)
            elif not (int(a[3]) & 32 and int(b[3]) & 32) or lo < HEAD: body.append(g)
    return foot, body


def zone(row, nodes, ways, old):
    if row.get('ring'): Z, block = Polygon(row['ring']).buffer(0), None              # (i6: a zone drawn by hand round a place's car park and the walk his car stands at)
    elif nodes: Z, block = zone_outline(row, nodes, ways)
    else:
        r = old['ring']; Z = Polygon(list(zip(r[::2], r[1::2]))).buffer(0); block = (old['block']['way'], old['block']['name']) if old.get('block') else None
    if row.get('also'): Z = unary_union([Z, Polygon(row['also'])])                    # (w41: ground beside the frame that he walked too)
    ring = Z
    bx = [math.floor(v / CELL) * CELL for v in Z.bounds[:2]] + [math.ceil(v / CELL) * CELL for v in Z.bounds[2:]]
    ramps, feet, roofs, shut, raised, apron, fp = 0, [], 0, [], {0.12: [], 0.15: []}, [], hashlib.sha1()
    TL = tiles_in(bx)
    for i, j, f in TL:
        raw = open(f, 'rb').read(); fp.update(os.path.basename(f).encode() + raw); t = json.loads(raw); ox, oz = i * T, j * T
        fo, bo = decks(t, ox, oz); feet += fo; shut += [g for g in bo if g.intersects(Z)]; ramps += len(bo)
        for b in t.get('b', []):
            pts = [(ox + b[k] / 10, oz + b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]
            if len(pts) >= 3:
                g = Polygon(pts); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.5 and g.intersects(Z):
                    if b[1] == 8: roofs += 1                                          # (an open roof on posts: not closed)
                    else: shut.append(g)
        for a in t.get('a', []):
            if a[0] == 4:
                g = Polygon([(ox + a[k] / 10, oz + a[k + 1] / 10) for k in range(1, len(a) - 1, 2)]).buffer(0)
                if g.intersects(Z): shut.append(g)
        for k in t.get('k', []):
            if k[0] == 3: raised[0.12] += quads(k, ox, oz)
            elif k[0] in (6, 7, 8): raised[0.15] += quads(k, ox, oz)
            elif k[0] == 5: apron.extend(quads(k, ox, oz))
        for k in t.get('ks', []): raised[0.12] += quads(k, ox, oz)
        for c in t.get('w', []):                                                       # (what of a walk or a median lay on a roadway and was cut to it: drawn as high as the rest of it)
            at = 2 + 2 * c[1]; n = (len(c) - at) >> 1; x = z = 0; pts = []
            for q in range(n): x += c[at + 2 * q]; z += c[at + 2 * q + 1]; pts.append((ox + x / 100, oz + z / 100))
            if n < 3: continue
            g = Polygon(pts); g = g if g.is_valid else g.buffer(0)
            if g.area > 1e-3: (apron if c[0] == 5 else raised[0.12] if c[0] == 3 else raised[0.15]).append(g)
        for c in t.get('c', []):
            n = (len(c) - 1) >> 1; x = z = 0; pts = []
            for q in range(n): x += c[1 + 2 * q]; z += c[2 + 2 * q]; pts.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(pts); g = g if g.is_valid else g.buffer(0)
                if g.area > 1e-3: raised[0.12].append(g)
    # the hand-built sites' own outlines (their walls are their own solids; the zone stays out of their footprint)
    for fn, *path in row['sites']:
        s = open(os.path.join(HERE, '..', fn)).read()
        if fn.endswith('.js'):                                                       # (the hotel place's own buildings, as its osm.js lists them: [id, height, kind, name, [x, z, …]])
            for _, _, kind, _, p in json.loads(re.search(r'export const %s = (.*);' % path[0], s).group(1)):
                g = Polygon(list(zip(p[::2], p[1::2]))).buffer(0)
                if not g.intersects(Z): continue
                if kind == 'roof': roofs += 1
                else: shut.append(g)
            continue
        o = json.loads(s)
        for k in path: o = o[k]
        shut.append(sbox(o['x0'], o['z0'], o['x1'], o['z1']) if isinstance(o, dict) else Polygon(o).buffer(0))   # (a parking structure: its four sides)
    if feet: Z = Z.difference(unary_union(feet).buffer(0.3)); Z = Z if Z.geom_type == 'Polygon' else max(Z.geoms, key=lambda g: g.area)   # (the zone's edge runs round a ramp's foot)
    SH = unary_union([g.buffer(R + 0.07, join_style=2, mitre_limit=2) for g in shut]).intersection(Z.buffer(1.0))   # (a metre past the edge: no sliver of a building left open along it by the rounding; 7 cm more than his body: a door's leaves and a shop's window stand up to that far out of the wall, and the edge is kept to the decimetre)
    RA = {y: unary_union(v).buffer(0.03).buffer(-0.03) for y, v in raised.items() if v}
    AP = unary_union(apron) if apron else Polygon()
    def rings(g, cx, cz):
        out = []
        for p in getattr(g, 'geoms', [g]):
            if p.is_empty or p.geom_type != 'Polygon' or p.area < 0.01: continue
            for r in [p.exterior, *p.interiors]:
                c = list(r.coords)[:-1]
                if len(c) >= 3: out.append([v for x, z in c for v in (round((x - cx) * 10), round((z - cz) * 10))])
        return out
    cells = {}
    for cx in range(int(bx[0]), int(bx[2]), int(CELL)):
        for cz in range(int(bx[1]), int(bx[3]), int(CELL)):
            cb = sbox(cx, cz, cx + CELL, cz + CELL)
            if not cb.intersects(Z): continue
            e = {}
            if not Z.contains(cb): e['in'] = rings(Z.intersection(cb), cx, cz)          # (a cell on the zone's edge: the part inside it)
            s = rings(SH.intersection(cb), cx, cz)
            if s: e['shut'] = s
            for y, g in RA.items():
                r = rings(g.intersection(cb), cx, cz)
                if r: e.setdefault('up', []).append([y, r])
            r = rings(AP.intersection(cb), cx, cz)
            if r: e.setdefault('up', []).append([0.04, r])
            cells['%d_%d' % (cx // CELL, cz // CELL)] = e
    f = 'zones/%s.json' % row['id']; os.makedirs(os.path.join(WORLD, 'zones'), exist_ok=True)
    out = dict(src='data/walkzone.py, the row of data/walkzones.json', id=row['id'], cell=CELL, R=R, ground=-0.02, tiles=fp.hexdigest(),
               counts=dict(buildings=len(shut) - ramps, ramp_pieces=ramps, open_roofs=roofs, cells=len(cells)), cells=cells)
    json.dump(out, open(os.path.join(WORLD, f), 'w'), separators=(',', ':'))
    print('%s: %.0f x %.0f m, %.2f km2; bounds %s; block %s; %s; %d tiles, %d bytes' % (row['id'], ring.bounds[2] - ring.bounds[0], ring.bounds[3] - ring.bounds[1], Z.area / 1e6, [round(v) for v in ring.bounds], block, out['counts'], len(TL), os.path.getsize(os.path.join(WORLD, f))))
    return dict(id=row['id'], name=row['name'], file=f, ring=[round(v, 1) for x, z in list(ring.exterior.coords)[:-1] for v in (x, z)],
                block=dict(way=block[0], name=block[1]) if block else None, tile_list=[os.path.basename(f) for _, _, f in TL])


def main(args):
    osm = [a for a in args if a.endswith('.osm')]; ids = [a for a in args if not a.endswith('.osm')]
    at = os.path.join(WORLD, 'zones.json'); old = {z['id']: z for z in json.load(open(at))} if os.path.exists(at) else {}
    nodes, ways = read_map(osm) if osm else (None, None)
    out = [zone(row, nodes, ways, old.get(row['id'])) if not ids or row['id'] in ids else old[row['id']] for row in ZONES if not ids or row['id'] in ids or row['id'] in old]
    json.dump(out, open(at, 'w'), separators=(',', ':'))


if __name__ == '__main__':
    main(sys.argv[1:])
