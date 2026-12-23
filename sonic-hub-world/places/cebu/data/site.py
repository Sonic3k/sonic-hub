"""The hand-built part of the Cebu world, measured from the same map the tiles are (bake.py's osm/_baked.pickle):

  places/cebu/itpark.json           where he may walk in and round IT Park (outlines with holes, cut to 80 m cells), the
                                    outlines and heights of what itpark.js builds by hand (Avida Towers Cebu, eBloc 3,
                                    The Pyramid, Sugbo Mercado's tents, Avida Riala's cranes), Tower 2's door and the
                                    spots the atlas stands him at;
  places/avida-cebu-t2/view.json    what the window of his studio on the 23rd floor of Tower 2 looks out on: the
                                    buildings in front of it (prisms), the ground under them (heights on a grid and what
                                    lies on it: streets, greens, lots, trees), in the room's own frame.

Run from this folder after bake.py and terrain.py:  python3 site.py
Coordinates in: the world's metres (x east, z south of IT Park's middle). The room's frame: x to the right as one faces
the window, z from the window wall into the room, y up from his floor. What is guessed is said where it is set."""
import json, math, os, pickle
import numpy as np
import shapely
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box, GeometryCollection
from shapely.ops import unary_union, nearest_points
from terrain import height

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE = os.path.dirname(HERE)
ROOM = os.path.join(os.path.dirname(PLACE), 'avida-cebu-t2')
B = pickle.load(open(os.path.join(HERE, 'osm', '_baked.pickle'), 'rb'))
ROAD, MED, WALK, PARK, BUILDINGS = B['ROAD'], B['MED'], B['WALK'], B['PARK'], B['BUILDINGS']
BL = {b[0]: b for b in B['blds']}
def polys(g):
    if g is None or g.is_empty: return []
    if isinstance(g, Polygon): return [g]
    if hasattr(g, 'geoms'): return [q for p in g.geoms for q in polys(p)]
    return []
def ccw(c):
    """a ring's points turning the positive way in (x, z) (as the tiles' outlines do), the last not repeating the first"""
    c = list(c)
    if len(c) > 1 and c[0] == c[-1]: c = c[:-1]
    a = sum(c[i][0] * c[(i + 1) % len(c)][1] - c[(i + 1) % len(c)][0] * c[i][1] for i in range(len(c)))
    return c if a > 0 else c[::-1]
flat = lambda c, k=2: [round(v, k) for p in c for v in p]
def heading_of(dx, dz): return math.degrees(math.atan2(dx, -dz)) % 360
def ring(i): return ccw(BL[i][1].exterior.coords)

# ── where he may walk: IT Park, and the streets and walks round its edge ─────────────────────────────────────────────
water = unary_union([g for k, g, a in B['AREAS'] if k == 4])
public = unary_union([ROAD, WALK, MED]).intersection(PARK.buffer(45))
WALKABLE = unary_union([PARK, public]).difference(BUILDINGS.buffer(0.3)).difference(water).buffer(0)
WALKABLE = unary_union([p for p in polys(WALKABLE) if p.area > 4])
shapely.prepare(WALKABLE)
pieces = []
mnx, mnz, mxx, mxz = WALKABLE.bounds
for x in np.arange(math.floor(mnx / 80) * 80, mxx, 80):
    for z in np.arange(math.floor(mnz / 80) * 80, mxz, 80):
        part = WALKABLE.intersection(box(x, z, x + 80, z + 80))
        for p in polys(part):
            p = p.simplify(0.08, preserve_topology=True)
            if p.is_empty or p.area < 0.5: continue
            rings = [flat(ccw(p.exterior.coords))] + [flat(list(r.coords)[:-1]) for r in p.interiors]
            pieces.append({'rings': rings, 'box': [round(v, 2) for v in p.bounds]})
def walkable(x, z, d=0.6):
    """the point, or the nearest one at least d inside where he may walk"""
    q = Point(x, z)
    if WALKABLE.buffer(-d).contains(q): return x, z
    n = nearest_points(WALKABLE.buffer(-d), q)[0]; return n.x, n.y

# ── Avida Towers Cebu: the podium, its two towers, Tower 2's door ────────────────────────────────────────────────────
POD, T1, T2 = ring(952107286), ring(539906302), ring(290801490)
POD_H = 15.0                          # the podium: shops and the lobbies on the ground, three decks of parking (his picture of the street side; the map says 3 levels, no height)
FLOOR = 2.9                           # a storey of the towers (GUESSED: the usual for such a block)
FIRST = 5                             # the first storey of flats, on the podium's roof (GUESSED)
TOP = 28                              # the towers' last storey (GUESSED: some 24 storeys over the podium, as his pictures show them)
def storey_y(n): return POD_H + (n - FIRST) * FLOOR
# the door into Tower 2's lobby: behind the podium's long face along I. Villa Street (its south-south-west side), at the end of
# the brick path along the pool's garden (five of his pictures solved together, 17/12/2020 and 6/3/2021: park/yard.js, whose frame FACE is)
podP = Polygon(POD); t2c = Polygon(T2).centroid
best = None
for k in range(len(POD)):
    a, b = POD[k], POD[(k + 1) % len(POD)]; L = math.hypot(b[0] - a[0], b[1] - a[1])
    if L < 20: continue
    ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, nz = uz, -ux              # out of the outline (it turns the positive way)
    t = max(4, min(L - 4, (t2c.x - a[0]) * ux + (t2c.y - a[1]) * uz)); px, pz = a[0] + ux * t, a[1] + uz * t
    d = ROAD.distance(Point(px + nx * 3, pz + nz * 3))
    score = math.hypot(px - t2c.x, pz - t2c.y) + d
    if (t2c.x - px) * nx + (t2c.y - pz) * nz < 0 and (best is None or score < best[0]): best = (score, px, pz, nx, nz, k)
_, DX, DZ, DNX, DNZ, DOOR_EDGE = best
_a, _b = POD[DOOR_EDGE], POD[(DOOR_EDGE + 1) % len(POD)]; _w, _e = (_a, _b) if _a[0] < _b[0] else (_b, _a); _l = math.hypot(_e[0] - _w[0], _e[1] - _w[1])
DOOR_S, DOOR_IN = 15.7, 8.95                                                      # metres along the face from its west end; how deep the lobby's glass stands behind the face
FACE = lambda s, d: (_w[0] + (_e[0] - _w[0]) / _l * s + DNX * d, _w[1] + (_e[1] - _w[1]) / _l * s + DNZ * d)
DX, DZ = FACE(DOOR_S, -DOOR_IN)
DOOR_H = heading_of(DNX, DNZ)                                                     # the way the door looks out
door = {'at': [round(DX + DNX * 0.25, 2), 2.03, round(DZ + DNZ * 0.25, 2)], 'face': [round(DX, 2), round(DZ, 2)], 'n': [round(DNX, 4), round(DNZ, 4)], 'heading': round(DOOR_H, 1), 'edge': DOOR_EDGE}
ox_, oz_ = FACE(DOOR_S, 1.2)                                                     # (on the path, just out from under the building)
door['out'] = [round(ox_, 2), round(oz_, 2), round(DOOR_H, 1)]

# his window: on Tower 2's north-north-east face (the way his pictures look, and the sun's), near its east end — which
# flat of that face is his is GUESSED (the fourth part of the face from its east corner)
faces = []
for k in range(len(T2)):
    a, b = T2[k], T2[(k + 1) % len(T2)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    faces.append((L, k, a, b, (uz, -ux)))
L, k, A, Bp, (NX, NZ) = max(f for f in faces if abs((heading_of(*f[4]) - 22.4 + 180) % 360 - 180) < 20)
WIN_F = 0.78
FX, FZ = A[0] + (Bp[0] - A[0]) * WIN_F, A[1] + (Bp[1] - A[1]) * WIN_F
AXIS = heading_of(NX, NZ)
WALL = 0.2
P0 = (FX - NX * WALL, FZ - NZ * WALL)                                             # the inside of the window wall, at the window's middle
RX, RZ = -NZ, NX                                                                   # the room's x: to the right as one faces out
if RX * math.sin(math.radians(AXIS + 90)) - RZ * math.cos(math.radians(AXIS + 90)) < 0: RX, RZ = -RX, -RZ
WX = 2.0                                                                           # where the frame meets the window wall (the window's middle is 0.2 m to its right: places/avida-cebu-t2/plan.js WIN; nothing seen from it is near enough to show it)
UNIT = 23
Y0 = storey_y(UNIT)
def to_room(x, z):
    dx, dz = x - P0[0], z - P0[1]
    return WX + dx * RX + dz * RZ, -(dx * NX + dz * NZ)

# ── what else the site builds by hand ────────────────────────────────────────────────────────────────────────────────
tents = []
for i in range(1082682063, 1082682074):
    if i not in BL or i == 1082682070: continue
    tg_h = 5.0 if i == 1082682073 else (3.6 if BL[i][0] == 1082682067 else 4.2)      # (the map gives one tent 5 m; the others GUESSED)
    tents.append([tg_h] + flat(ring(i)))
toilet = flat(ring(1082682070))
allT = unary_union([BL[i][1] for i in range(1082682063, 1082682074) if i in BL])
tb = allT.bounds
# the arch over the way in: on the market's south side, facing south, Avida's towers behind it (his picture of
# 6/3/2021) — where along that side is GUESSED
AX, AZ = walkable((tb[0] + tb[2]) / 2, tb[3] + 5.0, 1.2)
arch = [round(AX, 2), round(AZ, 2), 180.0]
riala = []
for i in (1419917911, 1419917910):
    p = BL[i][1]; rr = p.minimum_rotated_rectangle; c = list(rr.exterior.coords)
    e = max(range(4), key=lambda q: math.hypot(c[q + 1][0] - c[q][0], c[q + 1][1] - c[q][1]))
    ux, uz = c[e + 1][0] - c[e][0], c[e + 1][1] - c[e][1]; Lr = math.hypot(ux, uz); ux, uz = ux / Lr, uz / Lr
    cx, cz = p.centroid.x, p.centroid.y
    riala.append({'id': i, 'h': BL[i][2], 'ring': flat(ring(i)), 'axis': round(heading_of(ux, uz), 1),
                  # Tower 4 topping out with two tower cranes (his pictures of 22/11/2020 and 2/3/2021, at night with
                  # their lights); Tower 5 one, on its podium. Where each stands on the tower is GUESSED.
                  'cranes': [[round(cx + ux * s * Lr * 0.3, 2), round(cz + uz * s * Lr * 0.3, 2), round(BL[i][2] + (24 if BL[i][2] > 50 else 48), 1), round(heading_of(ux, uz) + (90 if s > 0 else -60), 1)] for s in ((-1, 1) if BL[i][2] > 50 else (1,))]})
site = {
    'note': 'Written by data/site.py from OpenStreetMap (c) OpenStreetMap contributors, ODbL; what is guessed is said there.',
    'walk': {'area': pieces},
    'avida': {'podium': flat(POD), 'podiumH': POD_H, 't1': flat(T1), 't2': flat(T2), 'floor': FLOOR, 'first': FIRST, 'top': TOP,
              'unit': {'storey': UNIT, 'y': round(Y0, 2), 'window': [round(FX, 2), round(FZ, 2)], 'axis': round(AXIS, 2)}},
    'door': door,
    'ebloc3': {'ring': flat(ring(290801489)), 'h': BL[290801489][2]},
    'pyramid': {'ring': flat(ring(616350883)), 'kiosk': flat(ring(616350884))},
    'sugbo': {'tents': tents, 'toilet': toilet, 'arch': arch},
    'riala': riala,
}

# ── the spots the atlas stands him at ────────────────────────────────────────────────────────────────────────────────
def spot_before(poly_ring, prefer=None, off=7.0):
    """a point `off` metres out from the middle of the edge that faces a street best (or the one that faces `prefer`), looking at it"""
    P = Polygon(poly_ring); best = None
    for k in range(len(poly_ring)):
        a, b = poly_ring[k], poly_ring[(k + 1) % len(poly_ring)]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 6: continue
        ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, nz = uz, -ux; mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        d = ROAD.distance(Point(mx + nx * off, mz + nz * off)) if prefer is None else -(nx * prefer[0] + nz * prefer[1])
        if best is None or d < best[0]: best = (d, mx + nx * off, mz + nz * off, mx, mz)
    _, x, z, mx, mz = best; x, z = walkable(x, z)
    return [round(x, 2), round(z, 2), round(heading_of(mx - x, mz - z), 1)]
fx, fz = FACE(DOOR_S, 4.6)                                                       # (on the path where it leaves the street: the steps and the lobby's glass ahead, the pool behind its wall to the left)
spots = {
    'avida-t2': [round(fx, 2), round(fz, 2), round(heading_of(DX - fx, DZ - fz), 1)],
    'ebloc3': spot_before(ring(290801489)),
    'sugbo': (lambda x, z: [round(x, 2), round(z, 2), round(heading_of(AX - x, AZ - z), 1)])(*walkable(AX, AZ + 7)),
    'pyramid': spot_before(ring(616350883)),
    'central-bloc': spot_before(ring(156416254)),
}
site['spots'] = spots
with open(os.path.join(PLACE, 'itpark.json'), 'w') as f: json.dump(site, f, separators=(',', ':'))
print('walk: %d pieces, %.0f m²; door %s heading %.1f; window %s axis %.2f, y %.1f' % (len(pieces), WALKABLE.area, door['at'], DOOR_H, (round(FX, 1), round(FZ, 1)), AXIS, Y0))
print('spots', spots)

# ── what his window looks out on ─────────────────────────────────────────────────────────────────────────────────────
GX0, GX1, GZ0, GZ1, GN = -2400.0, 2400.0, -3600.0, 40.0, 60     # the ground grid in the room's frame (m), GN cells a side
def ground_room(xr, zr):
    """the ground's height under a point of the room's frame, from his floor (the map's ground is IT Park's level)"""
    dx, dz = xr - WX, -zr
    x = P0[0] + dx * RX + dz * NX; z = P0[1] + dx * RZ + dz * NZ
    return height(x, z) - Y0
gh = [[round(ground_room(GX0 + (GX1 - GX0) * i / GN, GZ0 + (GZ1 - GZ0) * j / GN), 1) for i in range(GN + 1)] for j in range(GN + 1)]
def room_ring(p, tol):
    q = p.simplify(tol, preserve_topology=True)
    if q.is_empty or not isinstance(q, Polygon): return None
    c = [to_room(x, z) for x, z in ccw(q.exterior.coords)]
    a = sum(c[i][0] * c[(i + 1) % len(c)][1] - c[(i + 1) % len(c)][0] * c[i][1] for i in range(len(c)))
    return c if a > 0 else c[::-1]
blds = []
for (i, p, h, kind, wall, name, part, skip, gone) in B['blds']:
    if i in (290801490, 539906302) or skip or gone: continue                   # (his own tower; Tower 1 stands behind it)
    c = p.centroid; xr, zr = to_room(c.x, c.y); d = math.hypot(xr - WX, zr)
    if zr > -3 or d > 3200 or (d > 1300 and h < 14) or (d > 700 and h < 6.5 and p.area < 120): continue
    if abs(math.degrees(math.atan2(xr - WX, -zr))) > 82: continue
    r = room_ring(p, 0.4 if d < 400 else 1.5)
    if not r or len(r) < 3: continue
    if len(r) > 14 and d > 600: r = room_ring(p.minimum_rotated_rectangle, 0)
    if i == 952107286: h = POD_H
    base = ground_room(xr, zr)
    blds.append([int(round(base * 10)), int(round(h * 10)), int(wall), int(kind)] + [int(round(v * 10)) for pt in r for v in pt])
roads = []
VIEW = Polygon([to_room_inv for to_room_inv in []]) if False else None
def from_room(xr, zr):
    dx, dz = xr - WX, -zr
    return P0[0] + dx * RX + dz * NX, P0[1] + dx * RZ + dz * NZ
VIEWBOX = Polygon([from_room(GX0, GZ0), from_room(GX1, GZ0), from_room(GX1, GZ1), from_room(GX0, GZ1)])
for (i, L, w, name, pk, one) in B['roads']:
    if not L.intersects(VIEWBOX): continue
    q = L.intersection(VIEWBOX).simplify(1.0)
    for s in ([q] if isinstance(q, LineString) else getattr(q, 'geoms', [])):
        if not isinstance(s, LineString) or s.length < 3: continue
        roads.append([int(round(w * 10))] + [int(round(v)) for pt in s.coords for v in to_room(*pt)])
areas = []
for k, g, a in B['AREAS']:
    if k not in (0, 1, 3, 4): continue
    gg = g.intersection(VIEWBOX)
    for p in polys(gg):
        if p.area < 60: continue
        r = room_ring(p, 1.2)
        if r: areas.append([k] + [int(round(v)) for pt in r for v in pt])
# the land the map calls residential (landuse=residential): the houses too small or too many for it to draw, which
# his pictures show packed under their tin roofs — painted as roofs (view.js), not built
from osmload import load as _load
_M = _load()
def _way_poly(w):
    p = _M.pts(w)
    if len(p) < 4: return None
    g = Polygon(p); g = g if g.is_valid else g.buffer(0)
    return g if not g.is_empty else None
for w, (tg, nds) in _M.ways.items():
    if tg.get('landuse') != 'residential': continue
    g = _way_poly(w)
    if g is None or not g.intersects(VIEWBOX): continue
    for p in polys(g.intersection(VIEWBOX).difference(PARK)):
        if p.area < 400: continue
        r = room_ring(p, 2.0)
        if r: areas.insert(0, [5] + [int(round(v)) for pt in r for v in pt])
for p in polys(PARK.intersection(VIEWBOX)):
    r = room_ring(p, 1.0)
    if r: areas.append([2] + [int(round(v)) for pt in r for v in pt])
trees = []
shapely.prepare(VIEWBOX)
for (x, z, k, s) in B['trees']:
    if VIEWBOX.contains(Point(x, z)):
        xr, zr = to_room(x, z)
        if math.hypot(xr - WX, zr) > 1500 and (int(x * 7 + z * 13) & 1): continue      # (far off, every other one: a tree there is a pixel)
        trees.append([int(round(xr)), int(round(zr)), int(s)])
view = {
    'note': 'What the window of his studio (Avida Towers Cebu, Tower 2, storey %d) looks out on, in the room\'s frame (m; buildings in dm): written by places/cebu/data/site.py from OpenStreetMap (c) OpenStreetMap contributors, ODbL, and the Terrarium heights. Buildings as they stood in 2021 (data/bake.py: Y2021).' % UNIT,
    'frame': {'p0': [round(P0[0], 3), round(P0[1], 3)], 'n': [round(NX, 5), round(NZ, 5)], 'r': [round(RX, 5), round(RZ, 5)], 'wx': WX, 'y0': round(Y0, 2), 'axis': round(AXIS, 2), 'storey': UNIT},
    'ground': {'x0': GX0, 'x1': GX1, 'z0': GZ0, 'z1': GZ1, 'n': GN, 'h': gh},
    'buildings': blds, 'roads': roads, 'areas': areas, 'trees': trees,
    'cranes': [[*[round(v, 1) for v in to_room(c[0], c[1])], round(c[2] - Y0 + ground_room(*to_room(c[0], c[1])), 1), round((c[3] - AXIS) % 360, 1)] for r in riala for c in r['cranes']],
}
os.makedirs(ROOM, exist_ok=True)
with open(os.path.join(ROOM, 'view.json'), 'w') as f: json.dump(view, f, separators=(',', ':'))
print('view: %d buildings, %d roads, %d areas, %d trees, %d cranes; %.0f kB' % (len(blds), len(roads), len(areas), len(trees), len(view['cranes']), os.path.getsize(os.path.join(ROOM, 'view.json')) / 1024))
