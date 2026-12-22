"""(run 10, sides) THE WALK ZONE round Anza he drew (Project doc south-bay-mo-rong-ca-vung.md, 25/11): north Del Amo Blvd,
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

    python3 walkzone.py <the map's .osm files …>    -> ../world/zone.json
    python3 walkzone.py                              the tiles alone changed (a bake): the edge as the last zone.json has it

The zone's edge comes from the map: the four streets by name (each street's own line, so the edge follows them where
they bend), taken 18 m outward so that a boundary street's far walk is inside; the shops' block is the map's landuse
polygon that holds the In-N-Out building at that corner — the one nearest to where the two streets cross (the map has several
of the name, and their order in the files says nothing); none within 300 m of it: the script stops. Written in cells of 50 m: in each, what is closed (blocked: outlines grown by the
walker's radius, so his middle may go to the edge) and what is raised, as outlines in decimetres from the cell's corner.
It is read off the BAKED tiles: run it again after a bake (checks.mjs compares the tiles' fingerprint it records)."""
import json, os, sys, glob, math, hashlib
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
TILES = os.path.join(HERE, '..', 'world', 'tiles')
T, CELL, R, OUT = 500.0, 50.0, 0.19, 18.0
LAT0, LON0 = 33.92290, -118.39500                                                    # (world.py's projection)
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
EDGES = {'north': 'Del Amo Boulevard', 'south': 'Torrance Boulevard', 'west': 'Victor Street', 'east': 'Madrona Avenue'}
SHOPS, CORNER, SHOPS_NEAR = 'In-N-Out Burger', ('Hawthorne Boulevard', 'Del Amo Boulevard'), 300.0           # (the shop, the crossing it stands at, how near)

def read_map(files):
    nodes, ways = {}, []
    for fn in files:
        for ev, el in ET.iterparse(fn):
            if el.tag == 'node': nodes[el.get('id')] = ((float(el.get('lon')) - LON0) * KX, -(float(el.get('lat')) - LAT0) * KZ)
            elif el.tag == 'way':
                tg = {g.get('k'): g.get('v') for g in el.findall('tag')}
                if tg.get('name') in (*EDGES.values(), *CORNER) and 'highway' in tg or tg.get('name') == SHOPS or tg.get('landuse') in ('retail', 'commercial'):
                    ways.append((el.get('id'), tg, [x.get('ref') for x in el.findall('nd')]))
                el.clear()
    return nodes, ways


def zone_outline(nodes, ways):
    lines = {k: [] for k in EDGES}
    for wid, tg, nd in ways:
        for k, n in EDGES.items():
            if tg.get('name') == n and 'highway' in tg:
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
    poly = lambda nd: Polygon([nodes[x] for x in nd if x in nodes]).buffer(0)
    street = lambda n: unary_union([LineString([nodes[x] for x in nd if x in nodes]) for _, tg, nd in ways if tg.get('name') == n and 'highway' in tg and sum(x in nodes for x in nd) >= 2])
    corner = street(CORNER[0]).intersection(street(CORNER[1])).centroid
    shops = sorted((poly(nd).distance(corner), wid, poly(nd)) for wid, tg, nd in ways if tg.get('name') == SHOPS and len(nd) > 3)
    if corner.is_empty: raise SystemExit('walk zone: %s and %s do not cross in the files given' % CORNER)
    if not shops or shops[0][0] > SHOPS_NEAR: raise SystemExit('walk zone: no %s within %.0f m of %s / %s (nearest: %s)' % (SHOPS, SHOPS_NEAR, *CORNER, ['%s at %.0f m' % (w, d) for d, w, _ in shops[:1]]))
    # (of the landuse polygons that hold it, the smallest: a block, not a district drawn over it)
    held = sorted((poly(nd).area, wid, tg.get('name'), poly(nd)) for wid, tg, nd in ways if tg.get('landuse') in ('retail', 'commercial') and len(nd) > 3 and poly(nd).contains(shops[0][2].centroid))
    if not held: raise SystemExit('walk zone: no retail or commercial landuse holds %s (way %s)' % (SHOPS, shops[0][1]))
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


def main(osm):
    if osm: Z, block = zone_outline(*read_map(osm))
    else:
        o = json.load(open(os.path.join(HERE, '..', 'world', 'zone.json'))); r = o['ring']
        Z = Polygon(list(zip(r[::2], r[1::2]))).buffer(0); block = (o['block']['way'], o['block']['name']) if o['block'] else None
    bx = [math.floor(v / CELL) * CELL for v in Z.bounds[:2]] + [math.ceil(v / CELL) * CELL for v in Z.bounds[2:]]
    roofs, shut, raised, apron, fp = 0, [], {0.12: [], 0.15: []}, [], hashlib.sha1()
    TL = tiles_in(bx)
    for i, j, f in TL:
        raw = open(f, 'rb').read(); fp.update(os.path.basename(f).encode() + raw); t = json.loads(raw); ox, oz = i * T, j * T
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
        for c in t.get('c', []):
            n = (len(c) - 1) >> 1; x = z = 0; pts = []
            for q in range(n): x += c[1 + 2 * q]; z += c[2 + 2 * q]; pts.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(pts); g = g if g.is_valid else g.buffer(0)
                if g.area > 1e-3: raised[0.12].append(g)
    # the hand-built sites' own outlines (their walls are their own solids; the zone stays out of their footprint)
    for fn, path in (('amie.json', ('building', 'outer')), ('anza.json', ('house', 'outline'))):
        o = json.load(open(os.path.join(HERE, '..', fn)))
        for k in path: o = o[k]
        shut.append(Polygon(o).buffer(0))
    SH = unary_union([g.buffer(R + 0.02, join_style=2, mitre_limit=2) for g in shut]).intersection(Z.buffer(1.0))   # (a metre past the edge: no sliver of a building left open along it by the rounding)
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
    out = dict(src=__doc__.split('\n\n')[0].replace('\n', ' '), cell=CELL, R=R, ground=-0.02,
               ring=[round(v, 1) for x, z in list(Z.exterior.coords)[:-1] for v in (x, z)],
               block=dict(way=block[0], name=block[1]) if block else None, tiles=fp.hexdigest(), tile_list=[os.path.basename(f) for _, _, f in TL],
               counts=dict(buildings=len(shut), open_roofs=roofs, cells=len(cells)), cells=cells)
    json.dump(out, open(os.path.join(HERE, '..', 'world', 'zone.json'), 'w'), separators=(',', ':'))
    print('zone %.0f x %.0f m, %.2f km2; bounds %s; block %s; %s' % (Z.bounds[2] - Z.bounds[0], Z.bounds[3] - Z.bounds[1], Z.area / 1e6, [round(v) for v in Z.bounds], out['block'], out['counts']))


if __name__ == '__main__':
    main(sys.argv[1:])
