"""What stands along the streets (round 7, worker `frontage`): the buildings by KIND, from what the map says each one is,
and the things the map has beside the streets — read once, as data, for the whole map.

A. THE MAP'S FACTS, ONE TABLE. Every building of the map the tiles build gets one row (frontage_table.csv.gz beside this
   file, written by the bake): what it is (`building`, `shop`, `amenity`, `office`, `craft`, `tourism`, `leisure`), the land
   use it stands in, what adjoins it (a car park before it, a fuel station's ground, the freeway's land), its storeys and
   height, its roof's shape and colour, its walls' colour, its name and number — each value from the map (`map`) or
   `guess: <the rule that guessed it>`. Where the map is silent, a stretch of street that the conductor SAW
   (frontage_seen.json, from /home/claude/esa/w7/ref/SEEN.md) gives its kinds, colours and roofs — so a stretch is guessed
   from what was seen THERE; elsewhere a kind's own plain defaults.
B. A BUILDING'S KIND FROM WHAT IT IS (KINDS below), never from its size alone: the tag `building`, then what the map says
   is done in it (shop, amenity, office, craft), then the land it stands on and what adjoins it, then what its neighbours
   are, then what was seen on that stretch. What none of these settles stays a PLAIN building of its land use, counted.
   Each kind has one builder in engine/world/tilework.js, which takes its numbers from the row (the tile's `bx`) and a
   variation seeded by the building's own map id: neighbours differ, the same building is the same at every bake.
C. NAMES IN PLAIN LETTERS: a shop or place the map names gets its name on a plain board (one plain colour of BOARDS,
   plain capitals, no logo, no brand's colours or lettering) — on its building's sign band over the front, or, for a
   shopping centre the map names, listed on one pylon sign at its car park's way in. Nothing for a place the map does not
   name.
D. WHAT ELSE THE MAP HAS ALONG A STREET: `power=tower` / `power=pole` and the lines between them (wires hung as curves);
   poles with no mapped line, wired pole to pole where two stand within a span of each other (GUESSED: the map has no
   minor lines here) — the ONE place utility poles are read from is `poles_of(W)` below (worker `poles` hangs street
   lights on them); `barrier=wall / fence / hedge / retaining_wall` by kind and `height`; `highway=bus_stop` (a post with
   a plain sign, a bench and a shelter where the map says). Each is tested against the streets as the tiles draw them
   (a roadway, the paving where streets meet, a deck, a walk's clear width of 1.2 m, PROWAG R302.3): what fails is moved
   to the walk's back or left out, and the audit counts what is left (0).
E. THE BACKS OF HOMES ALONG A MAIN STREET where the map has no barrier: the line of wall, fence or hedge the stretch was
   SEEN with, at the back of the walk along the homes' plots that turn their backs to it — GUESSED, by stretch.
F. HOW MUCH, WHERE: the fine parts (doors, garage doors, drives, balconies, sign bands, boards, a shop's glass) only on
   buildings within DETAIL_M of a route offered or a place of the atlas (`detail` in bx); beyond, the same kinds plain
   (walls, roof). One number: DETAIL_M.
"""
import os, json, math, gzip, collections, hashlib, unicodedata
from shapely.geometry import Polygon as SPolygon, Point as SPoint, LineString as SLine
from shapely.strtree import STRtree
from shapely.prepared import prep
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
SEEN = json.load(open(os.path.join(HERE, 'frontage_seen.json')))
SIDES_ON = os.environ.get('SIDES_ROWS', '1') == '1'
POLE_KIND = {'one crossarm': 2, 'two crossarms': 4}                     # (run 4, sides) a `poles` row's kind (the tiles' `pw` kinds: tilework.js)
THING_KIND = {'parking sign': 0, 'speed limit': 1, 'hydrant': 2, 'cabinet': 3, 'mailbox': 4, 'name board': 5, 'pedestal': 6, 'pole sign': 7, 'street light': 8, 'pier': 9, 'monument': 10, 'kerb inlet': 11, 'chimney': 12, 'screen': 13, 'wall text': 14, 'disc': 15, 'cover': 16, 'bollard': 17, 'name post': 18, 'warning sign': 19, 'arbor': 20, 'dormer': 21, 'panel': 25, 'arches': 26, 'turret': 27, 'long balcony': 28, 'sign': 31, 'pent': 32, 'awning': 33, 'gable': 34, 'pillar': 35}   # (22-24 are the years' layers' own: places/south-bay/layers.js) (run 4, sides) a `things` row's kind (the tiles' `sk`: tilework.js)
THING_R = {'parking sign': 0.05, 'speed limit': 0.05, 'hydrant': 0.2, 'cabinet': 0.5, 'mailbox': 0.3, 'name board': 0.2, 'pedestal': 0.2, 'pole sign': 0.15, 'street light': 0.15, 'pier': 0.25, 'monument': 0.3, 'kerb inlet': 0.0, 'chimney': 0.0, 'screen': 0.0, 'wall text': 0.0, 'disc': 0.0, 'cover': 0.0, 'bollard': 0.1, 'name post': 0.05, 'warning sign': 0.05, 'arbor': 0.4, 'dormer': 0.0, 'panel': 0.0, 'arches': 0.0, 'turret': 0.0, 'long balcony': 0.0, 'sign': 0.0, 'pent': 0.0, 'awning': 0.0, 'gable': 0.0, 'pillar': 0.0}   # (… the room each needs: the clearance tests' radius, m)
R_OF = {k_: THING_R[n_] for n_, k_ in THING_KIND.items()}
THING_COL = [None, 'grey-green', 'pale', 'white', 'blue', 'cream', 'dark', 'grey', 'sea green', 'tan brick', 'tan block', 'brick red', 'brown tan', 'tan stone', 'tan stucco', 'grey siding', 'dark brown wood', 'yellow', 'street green']   # (… and its colour: tilework.js SKCOL, the same order; shades GUESSED from the words)
CLOSE_KIND = {'block wall': 0, 'chain link': 1, 'steel pickets': 2, 'board fence': 3, 'hedge': 4, 'ivy wall': 5, 'white pickets': 6, 'stucco wall': 7, 'split-face wall': 8, 'breeze block': 9, 'cable rail': 10, 'screened chain link': 11}   # (run 4, sides) what a `closes` row may be (the tiles' `bl` kinds: tilework.js)
CLOSE_COL = [None, 'tan stucco', 'pinkish tan', 'black', 'white', 'light tan wood', 'dark brown wood', 'cream', 'brick red', 'tan block', 'pale teal', 'red-tipped', 'dark green', 'pinkish tan stucco', 'slate blue', 'grey', 'bright blue']   # (… and its colour: tilework.js CLOSE_COL, the same order; shades GUESSED from the words)
PART_BIT = {'carports': 64, 'stair': 128, 'canopy': 256, 'ramp': 512}
MAKE_BIT = {'garages': 1, 'board band': 2, 'two bands': 4, 'battens': 8, 'stone panels': 16, 'brick arches': 32, 'canopies': 64, 'portico': 128, 'eave': 256, 'ridge across': 512, 'deck rail': 1024, 'stairs': 2048, 'ramp at': 4096, 'metal panels': 8192, 'tall mansard': 16384, 'wood panel': 32768, 'recessed balconies': 65536, 'craftsman porch': 131072, 'tile skirt': 262144, 'glass wall': 524288, 'siding': 1048576, 'solar': 2097152, 'three-colour panels': 4194304, 'parapet band': 8388608, 'flat wall': 16777216, 'window row': 33554432, 'house sides': 67108864}
LOT_GROUND = {'lawn': 1, 'bed': 3, 'paving': 2, 'asphalt': 0, 'gravel': 7, 'salmon paving': 8, 'white rock': 9}   # (run 9: a lot's ground SEEN — the tiles' `a` kinds: 0 asphalt 1 green 2 concrete 3 bare 7 pale gravel 8 salmon paving 9 white rock)
PITCHED = ('hipped', 'gabled', 'skillion', 'pyramidal')                # (run 5: a row's pitched roof gets its eave — the conductor 18:08: "with an eave overhang of about 0.5 m")
EAVE_M = 0.5   # (run 4, sides) a front's MAKE a building's row may name — one builder each in tilework.js, reused by every row that names it (bx[17]; its numbers bx[18–23])   # (round 9, sides) a building's front parts a row may name (tile bx flags; tilework.js draws them)                 # (round 9, sides) 0: the rows added in round 9 left out
LAT0, LON0 = 33.92290, -118.39500
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
DETAIL_M = 60.0                     # F: full detail within this of a route offered or a place of the atlas (the brief's corridor)
WALK_M = 40.0                       # (31/12/2026) … and within this of the ground he can walk (world/zones.json, as the last walkzone.py left it): twelve of the twenty-two kilometres of street he can walk round Anza Avenue had houses with no eaves, no drive and no path to the door
T = 500.0

# the kinds (the tile's b[1]); 0–8 as before round 7, 9– new
import roofs as RF
import laser as LS
LASER = LS.Seen(*(() if os.environ.get('LASER') != '0' else ('',)))                                                    # (31/12/2026) how high each building really is and what its roof is like: the county's laser survey of 2016
AIR = RF.Seen()                                                      # (w41) the roofs' colours off the aerial picture
KINDS = ['house', 'apartments', 'glass tower', 'office', 'industrial shed', 'shop', 'parking structure', 'hotel', 'roof only',
         'terraced home', 'strip mall', 'petrol kiosk', 'big store', 'utility shed', 'garage', 'plain']
K = {n: i for i, n in enumerate(KINDS)}
STOREY = SEEN.get('storeys', {})                                     # (round 9, sides) the storey's height by kind, a flat roof's parapet, a half-sunk garage's part above ground: DATA (frontage_seen.json `storeys`)
STOREY_H = {K[k]: v for k, v in STOREY.get('height', {}).items() if k in K}
PARAPET = STOREY.get('parapet', 0.0); HALF_LEVEL = STOREY.get('half_level', 1.2)
STOREY_RULE = os.environ.get('STOREY_RULE', '1') == '1'             # (round 9, sides) storeys guessed from the walls' top / the kind's storey height — ON (the conductor, 14/12 07:16); STOREY_RULE=0: off
SEEN_KIND = {'house': 0, 'apartments': 1, 'office': 3, 'industrial': 4, 'shop': 5, 'strip mall': 10, 'big store': 12, 'terraced': 9}
ROOFS = ['flat', 'hipped', 'gabled', 'skillion', 'pyramidal', 'mansard']
MAP_ROOF = {'flat': 0, 'hipped': 1, 'hipped-and-gabled': 1, 'hipped_and_gabled': 1, 'half-hipped': 1, 'side_hipped': 1, 'crosspitched': 1,
            'quadruple_saltbox': 1, 'many': 1, 'gabled': 2, 'saltbox': 2, 'double_saltbox': 2, 'gabled_height_moved': 2, 'dutch_gabled': 2,
            'gambrel': 2, 'skillion': 3, 'lean_to': 3, 'butterfly': 3, 'pyramidal': 4, 'mansard': 5}
PITCH = {0: 0.36, 9: 0.45, 1: 0.36, 14: 0.32, 5: 0.5, 10: 0.5, 15: 0.36}    # a pitched roof's rise per metre of half its span (4:12 is 0.33) — GUESSED by kind, ranch houses low (SEEN E: "low hipped or gabled")
CSS = {'white': '#f2f1ec', 'gray': '#8c8c88', 'grey': '#8c8c88', 'silver': '#b9bab6', 'gold': '#c9a54a', 'blue': '#5d7896', 'orange': '#c8743c',
       'red': '#a5523a', 'brown': '#7a5a44', 'black': '#2b2b2b', 'beige': '#e0d3b4', 'yellow': '#e0c873', 'green': '#6a8060', 'tan': '#d2b48c', 'cream': '#efe6cf'}
BOARDS = ['#1f3a2e', '#2a2f45', '#5a2424', '#2b2b2b', '#efe8d6', '#3d4f5c']   # C: a board's one plain colour (dark boards carry white letters, the cream one dark letters)
LANDUSE = {'residential': 1, 'retail': 2, 'commercial': 2, 'industrial': 3}
CIVIC = {'school', 'church', 'civic', 'public', 'government', 'hospital', 'university', 'college', 'kindergarten', 'fire_station', 'chapel',
         'mosque', 'temple', 'synagogue', 'cathedral', 'train_station', 'transportation', 'grandstand', 'toilets', 'religious', 'sports_centre', 'stadium', 'data_center'}
FOOD = {'restaurant', 'fast_food', 'cafe', 'bank', 'pharmacy', 'bar', 'pub', 'ice_cream', 'car_rental', 'clinic', 'dentist', 'doctors', 'post_office', 'bureau_de_change', 'money_transfer', 'veterinary', 'car_wash'}
STREETS = {'motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary', 'primary_link', 'secondary', 'secondary_link', 'tertiary', 'tertiary_link',
           'residential', 'unclassified', 'living_street'}
MAIN = {'trunk', 'primary', 'secondary', 'tertiary'}
HW = {'motorway': 14.0, 'motorway_link': 4.0, 'trunk': 11.0, 'trunk_link': 4.0, 'primary': 11.0, 'secondary': 8.5, 'tertiary': 7.0, 'residential': 5.5, 'unclassified': 5.5, 'living_street': 4.0}

def close_h(q):
    """(run 8, sides) a closing's height as the tiles carry it: m, and when the row gives `base_colour` (a low wall under a
    raised fence: `base` m of it) 100 m more for each place in CLOSE_COL (tilework.js reads the hundreds back)"""
    return float(q['h']) + (100.0 * (1 + CLOSE_COL.index(q['base_colour'])) if q.get('base_colour') else 0.0)
def walks_projection(J):
    """(run 6, sides) what a page needs of frontage_seen.json: its `walks` rows without their notes (`src`, any `…note`)
    — the rows file stays the one description; the page (amie.js) imports this projection, so that the rows' words do not
    ride into the built page. checks.mjs compares the two key for key."""
    return {'note': 'Written by the bake from frontage_seen.json `walks` (frontage.py walks_projection); do not edit.',
            'walks': [{k: v for k, v in q.items() if k != 'src' and not k.endswith('note')} for q in J.get('walks', ())]}
LAWN_N = {'n': (0.0, -1.0), 's': (0.0, 1.0), 'e': (1.0, 0.0), 'w': (-1.0, 0.0)}
def lawn_at(G, outlines, x, z, side, m=30.0, foot=None):
    """(run 6, sides) THE LAWN RULE: a thing the words put "in the lawn" / "before" a building stands between the walk's
    back and the building's face, midway (unless its words say otherwise). side: the side of the street its lot is on (n s
    e w); the row keeps its place along the street (x on an east-west street, z on a north-south one) and the across one is
    got here: from the row's point towards the street the first walk's back edge, from there away from the street the
    first building outline's edge met (outlines: shapely polygons — the tiles' buildings and the hand-built places').
    -> (walk's back (x, z), face (x, z), the point midway) or None where either is not found within m."""
    nx, nz = LAWN_N[side]
    s = SLine([(x + nx * m, z + nz * m), (x - nx * m, z - nz * m)])            # (from deep in the lot to across the street)
    best = None
    for i in (G.wt.query(s) if G.wt else ()):
        g, A, B = G.walks[i]
        if not g.intersects(s): continue
        q = B.intersection(s)
        if q.is_empty or q.geom_type != 'Point': continue
        t = (q.x - x) * nx + (q.y - z) * nz                                       # (how far into the lot from the row's point)
        if t > 2.0: continue                                                      # (a walk behind the row's point is another street's)
        if best is None or t > best[0]: best = (t, (q.x, q.y))                    # (the walk nearest the lot: its back edge furthest in)
    if best is None: return None
    bx, bz = best[1]
    ray = SLine([(bx + nx * 0.05, bz + nz * 0.05), (bx + nx * m, bz + nz * m)]); face = None
    for P in outlines:
        if not P.intersects(ray): continue
        q = P.boundary.intersection(ray)
        for g in (getattr(q, 'geoms', None) or [q]):
            if g.is_empty: continue
            for c in (g.coords if g.geom_type != 'Point' else [(g.x, g.y)]):
                d = (c[0] - bx) * nx + (c[1] - bz) * nz
                if face is None or d < face[0]: face = (d, c)
        if P.contains(SPoint(bx + nx * 0.05, bz + nz * 0.05)): face = (0.0, (bx, bz))
    if face is None: return None
    fx, fz = bx + nx * face[0], bz + nz * face[0]
    if foot is not None: return (bx, bz), (fx, fz), (fx - nx * foot, fz - nz * foot)   # (run 7: `foot` — "at the wall's foot": that far before the face)
    return (bx, bz), (fx, fz), ((bx + fx) / 2, (bz + fz) / 2)
def write_walks():
    with open(os.path.join(HERE, 'frontage_walks.json'), 'w', encoding='utf-8') as f:
        json.dump(walks_projection(json.load(open(os.path.join(HERE, 'frontage_seen.json')))), f, ensure_ascii=False, separators=(',', ':')); f.write('\n')
def h32(*a): return int(hashlib.md5('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)
def ll(x, z): return (LAT0 - z / KZ, x / KX + LON0)
def rgb(s):
    s = (s or '').strip().lower()
    if s in CSS: s = CSS[s]
    if len(s) == 7 and s[0] == '#':
        try: return int(s[1:], 16)
        except ValueError: return -1
    return -1

def plain_text(s):
    """C: a name in plain capitals — the letters a board's plain font has (A–Z, 0–9, & ' - . + # ! % / and space: tilework.js STROKE)"""
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper()
    s = ''.join(c if (c.isalnum() or c in "&'-. +#!%/") else ' ' for c in s)
    return ' '.join(s.split())[:28]


class Frontage:
    def __init__(self, W):
        self.W = W
        polys, ptag = [], []
        for wid, (tg, nd) in W.ways.items():
            if len(nd) < 4 or nd[0] != nd[-1]: continue
            what = None
            if tg.get('amenity') == 'parking' and tg.get('parking') not in ('multi-storey', 'underground', 'rooftop'): what = 'car park'
            elif tg.get('amenity') == 'fuel': what = 'fuel'
            elif tg.get('landuse') in LANDUSE: what = tg['landuse']
            elif tg.get('landuse') in ('railway', 'construction', 'brownfield') or tg.get('man_made') == 'works': what = 'yard'
            elif tg.get('amenity') in ('school', 'place_of_worship', 'hospital', 'college') or tg.get('landuse') == 'religious': what = 'civic'
            elif tg.get('shop') == 'mall' or (tg.get('landuse') is None and tg.get('name') and tg.get('building') is None and tg.get('shop')): what = 'retail'
            if what is None: continue
            P = W.pts(nd)
            if len(P) < 4: continue
            g = SPolygon(P)
            if not g.is_valid: g = g.buffer(0)
            if g.is_empty or g.area < 20: continue
            polys.append(g); ptag.append((what, wid, tg))
        self.lu, self.lut = polys, ptag; self.lutree = STRtree(polys) if polys else None
        segs, stag = [], []
        for wid, (tg, nd) in W.ways.items():
            if tg.get('highway') not in STREETS or tg.get('area') == 'yes': continue
            P = W.pts(nd)
            for a, b in zip(P, P[1:]):
                if a != b: segs.append(SLine([a, b])); stag.append((tg.get('highway'), tg.get('name', ''), wid))
        self.rs, self.rst = segs, stag; self.rtree = STRtree(segs)
        self.pois = []                                                          # C: the places the map names, as points (nodes, and areas that are no building)
        for n, tg in W.ntag.items():
            if tg.get('name') and n in W.xz and any(k in tg for k in ('shop', 'amenity', 'office', 'craft', 'tourism', 'leisure', 'healthcare')) and 'highway' not in tg and 'power' not in tg:
                self.pois.append((W.xz[n], tg))
        self.poitree = STRtree([SPoint(*p) for p, _ in self.pois]) if self.pois else None
        self.rows = []                                                          # the buildings, in the order the tiles get them
        self.stretch_lines = []                                                 # (stretch, side map, its street's segments' indices)
        for st in SEEN['stretches']:
            (a0, a1), (o0, o1) = st['lat'], st['lon']
            names = st['street'] if isinstance(st['street'], list) else [st['street']]
            idx = [i for i, (cls, name, wid) in enumerate(stag) if name in names and all(a0 <= ll(*q)[0] <= a1 and o0 <= ll(*q)[1] <= o1 for q in segs[i].coords)]
            self.stretch_lines.append((st, idx))
        self.audit = collections.Counter(); self.disagree = []

    # ── the facts of one building ──
    def landuse(self, g):
        c = g.representative_point(); out = None
        for i in self.lutree.query(c) if self.lutree else ():
            if self.lu[i].contains(c):
                w = self.lut[i][0]
                if w in ('car park', 'fuel'): continue
                if out is None or self.lu[i].area < out[1]: out = (w, self.lu[i].area)
        return out[0] if out else None
    def adjoins(self, g):
        out = set()
        for i in self.lutree.query(g.buffer(6.0)) if self.lutree else ():
            w = self.lut[i][0]
            if w in ('car park', 'fuel') and self.lu[i].distance(g) < 6.0: out.add(w)
        return out
    def nearest_street(self, x, z, m=90.0):
        p = SPoint(x, z); best = None
        for i in self.rtree.query(p.buffer(m)):
            d = self.rs[i].distance(p)
            if d < m and (best is None or d < best[0]): best = (d, i)
        return best
    def stretch(self, x, z):
        """the stretch SEEN this building stands by (nearest of its street's segments within its reach), and the side"""
        p = SPoint(x, z); best = None
        for st, idx in self.stretch_lines:
            for i in idx:
                d = self.rs[i].distance(p)
                if d < st['reach'] and (best is None or d < best[0]):
                    (ax, az), (bx, bz) = self.rs[i].coords[0], self.rs[i].coords[-1]
                    cr = (bx - ax) * (z - az) - (bz - az) * (x - ax)              # > 0: right of the way's direction (z south)
                    nx, nz = -(bz - az), (bx - ax)                                 # the right side's normal
                    side = ('e' if nx > 0 else 'w') if abs(nx) > abs(nz) else ('s' if nz > 0 else 'n')
                    if cr < 0: side = {'e': 'w', 'w': 'e', 's': 'n', 'n': 's'}[side]
                    best = (d, st, side)
        if not best: return None, {}
        st, side = best[1], best[2]; s = dict(st['sides'].get('both', {})); s.update(st['sides'].get(side, {}))
        return st, s

    def add(self, wid, tg, q, h_map, h_src, area):
        """one building the tiles build (q its outline, h its height and where that came from): its row; kind settled later
        (B needs its neighbours)"""
        g = SPolygon(q)
        if not g.is_valid: g = g.buffer(0)
        c = g.centroid; cx, cz = c.x, c.y
        lu = self.landuse(g); adj = self.adjoins(g)
        ns = self.nearest_street(cx, cz)
        row = dict(id=wid, x=round(cx, 1), z=round(cz, 1), q=q, tg=tg, area=area, h=h_map, h_src=h_src, landuse=lu, adj=adj, g=g,
                   street=self.rst[ns[1]] if ns else None, street_d=ns[0] if ns else None, seg=ns[1] if ns else None, n=len(self.rows))
        self.rows.append(row)
        return row

    def classify(self, r, neigh=None):
        tg, b, area = r['tg'], r['tg'].get('building', 'yes'), r['area']
        am, shop, off, h = tg.get('amenity'), tg.get('shop'), tg.get('office'), r['h']
        lv = tg.get('building:levels', '')
        levels = float(lv) if lv.replace('.', '', 1).isdigit() else None
        fwy = r['street'] is not None and r['street'][0] in ('motorway', 'motorway_link', 'trunk_link') and r['street_d'] < 45
        front_lot = self.lot_before(r)
        if b in ('roof', 'carport', 'canopy'): return 8, 'map: building=%s' % b
        if b == 'parking' or tg.get('parking') == 'multi-storey' or am == 'parking': return (6, 'map: a parking building') if area > 500 else (14, 'map: a parking building, one bay')
        if b == 'garage' and area > 500 and (h or 0) > 6.0: return 6, 'map: a garage of several floors'   # (2240 E Imperial Hwy, 51 m high beside the first on-ramp, stood there as an office)
        if b in ('garage', 'garages'): return 14, 'map: building=%s' % b
        if b in ('shed', 'hut', 'service', 'storage_tank', 'container', 'transformer_tower', 'farm_auxiliary', 'greenhouse', 'tent'): return 13, 'map: building=%s' % b
        if b in ('house', 'detached', 'bungalow', 'semidetached_house', 'static_caravan', 'farm', 'cabin'): return 0, 'map: building=%s' % b
        if b in ('terrace', 'townhouse'): return 9, 'map: building=%s' % b
        if b == 'residential':
            if (levels or 0) >= 2 or h >= 6.8: return (1, 'map: building=residential, 2 storeys or more, a block') if area > 380 else (9, 'map: building=residential, 2 storeys or more')
            return 0, 'map: building=residential, one storey'
        if b in ('apartments', 'dormitory'): return 1, 'map: building=%s' % b
        if b in ('hotel', 'motel') or tg.get('tourism') in ('hotel', 'motel'): return 7, 'map: hotel'
        if b in ('industrial', 'warehouse', 'manufacture', 'hangar', 'factory') or tg.get('craft') or tg.get('man_made') == 'works':
            return 4, 'map: building=%s' % b
        if am == 'fuel' or ('fuel' in r['adj'] and b in ('yes', 'retail', 'commercial', 'kiosk') and area < 400): return 11, 'map: a fuel station\'s ground' if am != 'fuel' else 'map: amenity=fuel'
        if b == 'supermarket' or shop in ('supermarket', 'department_store', 'mall', 'wholesale', 'doityourself', 'furniture') or (b == 'retail' and area > 4000):
            return 12, 'map: %s' % ('shop=' + shop if shop else 'building=' + b)
        if b in ('retail', 'kiosk') or shop or am in FOOD or (b == 'commercial' and r['landuse'] == 'retail'):
            return (10, 'map: shop, with a car park before it') if front_lot and (levels or 1) <= 1 and h < 9 else (5, 'map: shop')
        if b == 'commercial' and not off:                                        # a commercial building with a shop the map puts in it, or on a stretch SEEN as shops, of one or two storeys: a shop
            shops_in = any(r['g'].contains(SPoint(*self.pois[i][0])) and (self.pois[i][1].get('shop') or self.pois[i][1].get('amenity') in FOOD) for i in (self.poitree.query(r['g']) if self.poitree is not None else ()))
            st, side = self.stretch(r['x'], r['z'])
            seen_shops = any(k in ('shop', 'strip mall') for k in side.get('kinds', []))
            if (shops_in or seen_shops) and (levels or 1) <= 2 and h < 10:
                why = 'map: building=commercial, a shop the map puts in it' if shops_in else 'map: building=commercial; SEEN on %s as shops' % st['id']
                return (10, why + ', a car park before it') if front_lot and (levels or 1) <= 1 else (5, why)
        if b in ('office', 'commercial') or off:
            return (2, 'map: office, 22 m or higher') if h >= 22 else (3, 'map: %s' % ('office=' + off if off else 'building=' + b))
        if b in CIVIC or am in ('school', 'place_of_worship', 'library', 'townhall', 'community_centre', 'police', 'fire_station'):
            return 15, 'plain: no builder for building=%s' % b
        # building=yes (or what the map does not settle): the land, then what adjoins it, its neighbours, the stretch
        if fwy and r['landuse'] in (None, 'yard', 'industrial'): return 13, 'guess: on the freeway\'s land (its nearest road a freeway or a ramp, %d m)' % r['street_d']
        lu = r['landuse']
        if lu == 'residential': return (14, 'guess: in homes\' land, too small for a home (< 40 m2)') if area < 40 else (0, 'guess: in homes\' land')
        if lu in ('retail', 'commercial'): return (10, 'guess: in shops\' land, a car park before it') if front_lot else (5, 'guess: in shops\' land')
        if lu in ('industrial', 'yard'): return (13, 'guess: in a yard, small') if area < 80 else (4, 'guess: in works\' land')
        if lu == 'civic': return 15, 'plain: in the grounds of a school or church'
        if neigh is not None: return neigh, 'guess: its neighbours (within 50 m) are mostly %s' % KINDS[neigh]
        st, side = self.stretch(r['x'], r['z'])
        if st and side.get('kinds'): kd = SEEN_KIND[side['kinds'][0]]; return kd, 'guess: SEEN on %s (%s)' % (st['id'], st['seen'][:40])
        return 15, 'plain: the map does not say what it is'

    def lot_before(self, r):
        """a car park between the building and its street (the line from it to the street's nearest point crosses one)"""
        if r['seg'] is None or 'car park' not in r['adj'] and r['street_d'] > 70: return False
        p = SPoint(r['x'], r['z']); s = self.rs[r['seg']]; t = s.interpolate(s.project(p)); ln = SLine([(p.x, p.y), (t.x, t.y)])
        for i in self.lutree.query(ln) if self.lutree else ():
            if self.lut[i][0] == 'car park' and self.lu[i].intersects(ln) and not self.lu[i].contains(p): return True
        return False

    def settle(self):
        """B: every row's kind — first by what the map says (no neighbours), then the unsettled by their neighbours"""
        first = [self.classify(r) for r in self.rows]
        tree = STRtree([SPoint(r['x'], r['z']) for r in self.rows]) if self.rows else None
        for r, (k, why) in zip(self.rows, first): r['kind'], r['why'] = k, why
        for r in self.rows:
            if r['why'].startswith('guess: SEEN') or r['why'] == 'plain: the map does not say what it is':
                ks = collections.Counter()
                for i in tree.query(SPoint(r['x'], r['z']).buffer(50.0)):
                    o = self.rows[i]
                    if o is not r and o['why'].startswith('map:'): ks[o['kind']] += 1
                if ks:
                    k, n = ks.most_common(1)[0]
                    if n >= 3 and n >= 0.6 * sum(ks.values()):
                        if k == 0 and r['area'] < 40: k = 14
                        r['kind'], r['why'] = self.classify(r, neigh=k)
        for r in self.rows: self.facts(r)
        for r in self.rows: self.as_seen(r)

    def as_seen(self, r):
        """(round 9, sides) a building as seen from the street: frontage_seen.json `buildings` {map id: row} over what the
        map and the stretch gave — kind, storeys, walls, roof shape, roof colour, each from the row with its source"""
        row = r.get('seen_row') or SEEN.get('buildings', {}).get(str(r['id']))        # (run 4: a piece of a building a row cuts carries its own row)
        if row is None or (not SIDES_ON and row.get('round9')): return
        why = row['src']; pal = SEEN['palette']
        def col(v):
            if v in pal: return int(pal[v][r['seed'] % len(pal[v])][1:], 16)
            return rgb(v)
        if row.get('kind') in K: r['kind'], r['why'] = K[row['kind']], 'row: ' + why; self.facts(r)       # (its kind's own numbers first, then the row's)
        if row.get('storeys'):
            r['levels'], r['levels_src'] = int(row['storeys']), 'row: ' + why
            if r['kind'] in STOREY_H:                                             # (round 9, sides) a row's storeys give the height with them: base + storeys × the kind's storey + the roof's edge
                r['base'] = float(row.get('base', HALF_LEVEL if 'ramp' in row.get('parts', ()) else 0.0))
                r['h_row'] = r['base'] + r['levels'] * STOREY_H[r['kind']]
                r['h_src'] = 'row: base %.1f + %d × %.1f m (%s)' % (r['base'], r['levels'], STOREY_H[r['kind']], why[:40])
                if row.get('height'): r['h_seen'] = float(row['height']); r['h_src'] = 'row: %.1f m to the walls\' top, seen; %d storeys of %.1f m, the rest below them a base (%s)' % (r['h_seen'], r['levels'], STOREY_H[r['kind']], why[:40])   # (run 4: a height SEEN with the storeys: the walls' top is it, the base what is left under the storeys)
        bd = r.get('body'); peak = bd[1] / 10 + 2 * self.lift(r, bd[0], bd[2] / 100, bool(bd[3])) if bd else 0.0          # (where its ridge is: a row may have read the top there)
        if row.get('top') and not (bd and min(abs(bd[1] / 10 - float(row['top'])), abs(peak - float(row['top']))) < 3.0): r['h'] = float(row['top']); r['h_src'] = 'row: %.1f m to the walls\' top, seen (%s)' % (r['h'], why[:40])   # (w18: a building of any kind whose walls' top was SEEN — a works, a church, an office: `height` serves flats and houses, whose storeys carry it)
        if row.get('roof') in ROOFS: r['roof'], r['roof_src'] = ROOFS.index(row['roof']), 'row: ' + why
        if row.get('roof_colour') and col(row['roof_colour']) >= 0: r['roof_rgb'], r['roof_rgb_src'] = col(row['roof_colour']), 'row: ' + why
        if row.get('walls') and col(row['walls']) >= 0: r['wall_rgb'], r['wall_rgb_src'] = col(row['walls']), 'row: ' + why
        if row.get('parts'): r['parts'] = [p for p in row['parts'] if p in PART_BIT]
        if row.get('trim') and col(row['trim']) >= 0: r['trim_rgb'] = col(row['trim'])
        if row.get('balcony'): r['balcony'] = row['balcony']
        if row.get('name'): r['row_name'] = row['name']
        if row.get('names'): r['row_names'] = row['names']
        if row.get('door'): r['door_pt'] = row['door']                                 # (run 4: its entry SEEN at a place — the builder's door and the lot's path both there)
        if 'garage' in row: r['no_garage'] = not row['garage']                         # (run 4: a house's garage door in front, as seen: false — none)
        if row.get('balconies') is False: r['no_balcony'] = True                       # (run 5: "no balconies" SEEN — the builder obeys)
        if row.get('board') is False: r['no_board'] = True                               # (w18: no board with its name on the front, as SEEN)
        if row.get('door') is False: r['no_door'] = True                                # (run 5: no door at the front — a garage range's)
        if row.get('faces'): r['faces'] = row['faces']
        if row.get('pitch'): r['pitch_deg'] = float(row['pitch'])                     # (run 8b: the roof's pitch SEEN, degrees)
        if row.get('chimneys') or row.get('screen') or row.get('wall_text') or row.get('discs') or row.get('dormers') or row.get('on_face'): r['parts_seen'] = {'chimneys': row.get('chimneys', ()), 'screen': row.get('screen'), 'wall_text': row.get('wall_text', ()), 'discs': row.get('discs', ()), 'dormers': row.get('dormers', ()), 'on_face': row.get('on_face', ())}   # (run 9: + plain text and round discs on a face, dormers on a slope)
        if row.get('skirt'): r['skirt'] = row['skirt']                                 # (run 9: a tile skirt's depth per side {w, e, n, s} m)   # (run 8: chimneys and a screen a row gives — frontage.py building_parts)
        if row.get('make') or row.get('roof') in PITCHED or row.get('solar'):                              # (run 4: the front's make and its numbers: accent colours, a count, an eave's overhang, a place on another face; run 5: a pitched roof's eave)
            r['make'] = sum(MAKE_BIT[m] for m in row.get('make', ()) if m in MAKE_BIT) | (4096 if row.get('ramp_at') else 0) | (256 if row.get('roof') in PITCHED else 0) | (MAKE_BIT['solar'] if row.get('solar') else 0)
            r['accent'] = col(row['accent']) if row.get('accent') else -1; r['accent2'] = col(row['accent2']) if row.get('accent2') else -1
            r['make_n'] = int(row.get('count', 0)); r['eave_m'] = float(row.get('eave', EAVE_M if row.get('roof') in PITCHED else 0.0)); r['ramp_at'] = row.get('ramp_at')
        self.audit['buildings as seen from the street, by a row of their own'] += 1

    def laser(self, r):
        """its largest body as laser.py has it: the walls' top is the height from here on, whatever the map said (its number is the highest point, a tree's or a chimney's among them)"""
        if 'lz' not in r:
            r['lz'] = lz = LASER.at(r['id'], r['x'], r['z']); self.audit['buildings measured by the laser survey' if lz else 'buildings it did not measure'] += 1
            if lz: r['body'] = lz[0]; self.audit['their roofs: ' + ROOFS[lz[0][0]]] += 1; r['h_map'] = r['h']; r['h'], r['h_src'] = max(2.2, lz[0][1] / 10), 'seen: the laser survey of 2016 (the map: %.1f m)' % r['h']
        return r.get('body')

    WHOLE = ('on_face', 'parts', 'pieces', 'outline', 'ramp_at', 'wall_text', 'discs', 'dormers', 'screen', 'chimneys', 'skirt', 'names', 'faces', 'door', 'solar')
    def split(self):
        """(31/12/2026) a building of several heights is drawn as so many bodies: its outline as the laser survey cut it, each piece with its own walls' top and roof, all with the building's kind and colours. The door, the board and the garage are the
        one's that stands nearest its street. A building whose front a row of frontage_seen.json lays out part by part stays whole"""
        for r in list(self.rows):
            lz = r.get('lz')
            if not lz or len(lz) < 2 or r.get('seen_row') or r['kind'] in (2, 6, 8): continue
            row = SEEN.get('buildings', {}).get(str(r['id'])) or {}
            if any(row.get(k) not in (None, False, [], ()) for k in self.WHOLE): self.audit['buildings of several heights left whole, their front is laid out by a row'] += 1; continue
            B = []
            for b in lz:
                q = [(b[k] / 10, b[k + 1] / 10) for k in range(6, len(b) - 1, 2)]; g = SPolygon(q)
                if not g.is_valid:                                                 # (a piece whose outline touches itself where its corners were rounded to the decimetre: 13 of them)
                    g = g.buffer(0); g = max(g.geoms, key=lambda o: o.area) if g.geom_type == 'MultiPolygon' else g; q = [tuple(p[:2]) for p in g.exterior.coords[:-1]] if g.geom_type == 'Polygon' and not g.is_empty else q
                if len(q) >= 3 and g.is_valid and g.area > 6: B.append((b, q, g))
            if len(B) < 2: continue
            line = self.rs[r['seg']] if r.get('seg') is not None else None; near = min(range(len(B)), key=lambda k: ((round(line.distance(B[k][2])) if line is not None else 0), -B[k][0][5])); self.audit['buildings drawn as %s' % ('two bodies' if len(B) == 2 else 'three bodies and more')] += 1
            for k, (b, q, g) in enumerate(B):
                t = r if k == near else dict(r); c = g.centroid; t['whole_at'] = t.get('whole_at') or (r['x'], r['z'])
                if k != near: t.pop('q0', None); t.pop('g0', None); t['n'] = len(self.rows); self.rows.append(t); t['no_door'] = t['no_board'] = t['no_garage'] = True; t['id'] = '%s~%d' % (r['id'], k); t['seen_row'] = row or None
                else: t['q0'], t['g0'] = r['q'], r['g']                              # (the whole outline: the names of all who are in the building, and the ground before all of its front, are the one's that stands nearest the street)
                flat5 = r['roof'] == 5 and b[0] == 0; t.update(q=q, g=g, x=round(c.x, 1), z=round(c.y, 1), area=g.area, body=b, h=max(2.2, b[1] / 10), turned=bool(b[3]))
                if not flat5 and not str(r['roof_src']).startswith('row'): t['roof'] = b[0]; t['pitch_deg'] = math.degrees(math.atan(b[2] / 100)) if b[0] else None

    def facts(self, r):
        """A: the row's numbers (each from the map or guessed, saying by what)"""
        tg, k = r['tg'], r['kind']; seed = h32('fr', r['id']) & 0xffff; r['seed'] = seed; lz = self.laser(r)
        st, side = self.stretch(r['x'], r['z']); r['stretch'] = st['id'] if st else ''
        pal = SEEN['palette']
        lv = tg.get('building:levels', '')
        if lv.replace('.', '', 1).isdigit() and float(lv) > 0: r['levels'], r['levels_src'] = int(round(float(lv))), 'map'
        else:
            per = {0: 3.0, 9: 2.9, 1: 2.95, 5: 4.2, 10: 4.6, 11: 4.0, 12: 7.0, 13: 3.5, 14: 3.0, 4: 6.0}.get(k, 3.6)
            r['levels'], r['levels_src'] = max(1, int(round(r['h'] / per))), 'guess: its height / %.1f m a storey' % per
        rs = tg.get('roof:shape', '').strip().lower()
        if rs in MAP_ROOF: r['roof'], r['roof_src'] = MAP_ROOF[rs], 'map'
        elif rs: r['roof'], r['roof_src'] = 1, 'map: %s (drawn hipped)' % rs; self.audit['roof shapes the builders have no figure for, drawn hipped'] += 1
        else:
            if k == 0: r['roof'], r['roof_src'] = (1 if seed % 5 < 3 else 2), 'guess: a ranch house, low hipped or gabled (SEEN E, Beckworth Ave), by its id'
            elif k == 9: r['roof'], r['roof_src'] = 2, 'guess: a terraced home, gabled'
            elif k in (5, 10) and side.get('roof') == 'mansard': r['roof'], r['roof_src'] = 5, 'guess: SEEN on %s, a small tiled mansard' % st['id']
            elif k == 1 and side.get('roofs') == 'red tile': r['roof'], r['roof_src'] = 1, 'guess: SEEN on %s, red tile' % st['id']
            elif k == 14 and r['landuse'] in ('residential', None) and r['area'] < 90: r['roof'], r['roof_src'] = 2, 'guess: a home\'s garage, gabled'
            else: r['roof'], r['roof_src'] = 0, 'guess: flat (its kind)'
        if lz and not (r['roof'] == 5 and lz[0] == 0):                             # (what the laser saw goes before the map's word and any guess; a row's shape after it, as_seen. A band of tiles round a flat roof stays: the laser has it flat)
            r['roof'], r['roof_src'] = lz[0], 'seen: the laser survey of 2016'; r['pitch_deg'] = math.degrees(math.atan(lz[2] / 100)) if lz[0] else None; r['turned'] = bool(lz[3])
        rc = rgb(tg.get('roof:colour')); air = None if r['roof'] == 5 else AIR.at(r['x'], r['z'], r['area'])   # (w41: roofs.py — a mansard's tiles hang round a flat middle, and that is what the picture sees)
        if rc >= 0: r['roof_rgb'], r['roof_rgb_src'] = rc, 'map'
        elif air is not None:
            air, red, rim = air; r['roof_rgb'], r['roof_rgb_src'] = air, 'seen: the aerial picture (NAIP 2022), roofs.py'
            if rim is not None and r['roof'] == 0 and k in (1, 3, 5, 9, 10, 15): r['roof'], r['roof_src'], r['roof_rgb'] = 5, 'seen: red tiles round a flat middle in the aerial picture', rim; self.audit['roofs of red tiles round a flat middle, as in the aerial picture'] += 1
            elif red and r['roof'] == 0 and k in (0, 1, 9, 14, 15) and r['area'] < 1500 and not lz: r['roof'], r['roof_src'] = 1, 'guess: hipped, for it is of red tiles in the aerial picture'; self.audit['roofs of red tiles in the aerial picture, pitched though their kind has flat ones'] += 1
            self.audit['roofs coloured as in the aerial picture'] += 1
        else:
            name = side.get('roofs') if r['roof'] else None
            if r['roof'] and not name: name = 'grey shingle' if k in (0, 14, 15) else 'red tile' if k in (9, 1) else 'grey shingle'
            if not r['roof']: name = side.get('roofs') if side.get('roofs') in ('tar roof', 'pale roof') else ('pale roof' if k in (4, 12, 13) else 'tar roof')
            if r['roof'] == 5: name = 'red tile'
            r['roof_rgb'], r['roof_rgb_src'] = int(pal[name][seed % len(pal[name])][1:], 16), 'guess: %s (%s)' % (name, 'SEEN on ' + st['id'] if st and side.get('roofs') == name else 'its kind')
        wc = rgb(tg.get('building:colour'))
        if wc >= 0: r['wall_rgb'], r['wall_rgb_src'] = wc, 'map'
        elif side.get('walls') and (not side.get('kinds') or SEEN_KIND.get(side['kinds'][0]) == k or k in (0, 9, 15)):
            p = pal[side['walls']]; r['wall_rgb'], r['wall_rgb_src'] = int(p[(seed >> 4) % len(p)][1:], 16), 'guess: %s, SEEN on %s' % (side['walls'], st['id'])
        else: r['wall_rgb'], r['wall_rgb_src'] = -1, 'guess: its kind\'s tints'
        r['name'] = tg.get('name', ''); r['number'] = tg.get('addr:housenumber', '')
        r['side'] = side

    # ── the front: the edge that faces the street ──
    def front(self, r):
        q = r['q']; n = len(q)
        if r.get('faces') and r.get('seg_faces') is None:                          # (run 8, sides) a row's `faces`: the street its front was SEEN on (a corner lot's)
            c = SPoint(r['x'], r['z']); cand = [(self.rs[i].distance(c), i) for i in range(len(self.rs)) if self.rst[i][1] == r['faces']]
            r['seg_faces'] = min(cand)[1] if cand and min(cand)[0] < 60 else -1
        if r.get('seg_faces', -1) >= 0: r = dict(r, seg=r['seg_faces'])
        if r['seg'] is None: return max(range(n), key=lambda i: math.hypot(q[(i + 1) % n][0] - q[i][0], q[(i + 1) % n][1] - q[i][1])), 0.0
        s = self.rs[r['seg']]; best = None
        for i in range(n):
            a, b = q[i], q[(i + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 2.0: continue
            mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; ox, oz = (b[1] - a[1]) / L, -(b[0] - a[0]) / L   # outwards (the outline turns the positive way in x, z)
            if not r['g'].contains(SPoint(mx - ox * 0.3, mz - oz * 0.3)): ox, oz = -ox, -oz
            t = s.interpolate(s.project(SPoint(mx, mz))); dx, dz = t.x - mx, t.y - mz; d = math.hypot(dx, dz) or 1
            face = (ox * dx + oz * dz) / d
            if face < 0.5: continue
            sc = d - 2.0 * face + (0 if L > 5 else 4)
            if best is None or sc < best[0]: best = (sc, i, d)
        if best is None: return max(range(n), key=lambda i: math.hypot(q[(i + 1) % n][0] - q[i][0], q[(i + 1) % n][1] - q[i][1])), 0.0
        return best[1], best[2] - HW.get(self.rst[r['seg']][0], 5.5)

    def boards(self, r):
        """C: the names on this building — the places the map names inside its outline (each at its point's place along
        the front), or the building's own name; [(text, where along the front 0…1)]"""
        out = []
        if r.get('no_board'): return []
        if r.get('row_names'): return [(n_, None) for n_ in r['row_names']]          # (run 4: the tenants' names SEEN on it, by its row)
        if r.get('row_name'): return [(r['row_name'], None)]                         # (round 9, sides) a name SEEN on the building, by its row
        if self.poitree is not None:
            G_ = r.get('g0', r['g'])
            for i in self.poitree.query(G_):
                (x, z), tg = self.pois[i]
                if G_.contains(SPoint(x, z)): out.append((tg['name'], (x, z)))
        tg = r['tg']
        if not out and tg.get('name') and (tg.get('shop') or tg.get('amenity') or tg.get('office') or tg.get('building') in ('retail', 'commercial', 'supermarket', 'office', 'hotel', 'industrial', 'warehouse', 'yes', 'church', 'school') or tg.get('brand')):
            out.append((tg['name'], None))
        return out

    def lift(self, r, shape, pitch, turned=False):
        """how high the middle of a roof stands over the walls' top, as the page builds one (tilework.js roofOn): a gable's half-way up its slope, a hip's a little lower, a band of tiles round a flat middle as high as the band"""
        if not shape: return 0.0
        if shape == 5: e, mk = r.get('eave_m', 0.0) or 0.0, r.get('make', 0) or 0; return e if mk & MAKE_BIT['tall mansard'] and e > 0 else e * (pitch or 0.5) if mk & MAKE_BIT['tile skirt'] and e > 0 else 1.0
        m = r['g'].minimum_rotated_rectangle; c = list(m.exterior.coords) if m.geom_type == 'Polygon' else []
        if len(c) < 4: return 0.0
        a, b = sorted((math.hypot(c[1][0] - c[0][0], c[1][1] - c[0][1]), math.hypot(c[2][0] - c[1][0], c[2][1] - c[1][1]))); w = min(b if turned and shape == 2 else a, 16.0)
        return pitch * w * {1: 0.25 - a / max(b, 0.1) / 12, 2: 0.25, 3: 0.5, 4: 1 / 6}[shape]

    def tile_row(self, r):
        """what the tile gets: the height of its eaves (the walls' top), and bx — [roof shape, pitch ×100, roof colour,
        wall colour (-1: its kind's tints), storeys, front edge (-1: not worked out), seed, flags, setback dm, first
        board, boards, land use, row] (flags: 1 detail, 2 a garage door in front, 4 balconies, 8 a car park before it,
        16 a fuel station's canopy, 32 palms before it). `row` is taken off again when the tiles are written."""
        k, h = r['kind'], r['h']; pitch = (math.tan(math.radians(r['pitch_deg'])) if r.get('pitch_deg') else PITCH.get(k, 0.36)) if r['roof'] else 0.0
        eave = h; lz = r.get('body'); level = lz[1] / 10 if lz else None
        if lz and str(r['roof_src']).startswith('row'):                            # (31/12/2026) a row's own roof on a building the laser measured: the roof as it is drawn stands as high as the one that was measured, whatever shape fitted that best (a gable of the row's on a house the
            d = self.lift(r, lz[0], lz[2] / 100, bool(lz[3])) - self.lift(r, r['roof'], pitch, bool(r.get('turned')))     # laser had as flat stood a whole storey too high: The Anza North by 1.6 m)
            if abs(d) > 0.25: self.audit['roofs of a row\'s own shape, drawn as high as the measured one'] += 1; self.audit['… by more than a metre'] += abs(d) > 1.0; level = max(2.2, level + d)
            if r['h_src'].startswith('seen: the laser'): eave = max(2.2, level); h = eave + (1.1 if r['roof'] == 5 else 0.0)                # (a band's walls end 1.1 m under its top: below)
        if r['roof'] in (1, 2, 4) and r['h_src'] == 'map':                        # the map's height is to the ridge (LA County's import): the eaves stand lower by the roof's rise
            mrr = r['g'].minimum_rotated_rectangle; cs = list(mrr.exterior.coords) if mrr.geom_type == 'Polygon' else []
            short = min(math.hypot(cs[1][0] - cs[0][0], cs[1][1] - cs[0][1]), math.hypot(cs[2][0] - cs[1][0], cs[2][1] - cs[1][1])) if len(cs) >= 3 else 6.0
            eave = max(2.5, h - pitch * min(short, 16.0) / 2)
        elif r['roof'] == 3 and r['h_src'] == 'map': eave = max(2.5, h - 1.0)
        elif r['roof'] == 5: eave = max(3.0, h - 1.1)
        par = PARAPET if (r['roof'] == 0 and k in STOREY_H and STOREY_H) else 0.0
        if r.get('h_row') is not None:                                            # (round 9, sides) the row's storeys: the walls' top is base + storeys × storey (+ a flat roof's parapet)
            top = r['h_row'] + par; mtop = eave
            if r.get('h_seen'): top = r['h_seen']; r['base'] = max(0.0, top - par - r['levels'] * STOREY_H[k])
            if lz and abs(level - top) < 3.0: self.audit['heights a row guessed from its storeys, measured since'] += 1; self.audit['… by more than a metre off'] += abs(level - top) > 1; top = max(2.2, level); r['base'] = max(0.0, top - par - r['levels'] * STOREY_H[k])
            elif lz: self.audit['buildings the laser and a row disagree on by 3 m and more: the row stays'] += 1; self.disagree.append([r['id'], r.get('name', ''), round(level, 1), round(top, 1), r['levels']])
            if abs(top - mtop) > 1.5: self.audit['heights a row and the map disagree on by more than 1.5 m (for the survey)'] += 1; self.disagree.append([r['id'], r.get('name', ''), round(mtop, 1), round(top, 1), r['levels']])
            eave = top
        elif STOREY_RULE and k in STOREY_H and r['levels_src'].startswith('guess'):
            n_ = max(1, int(round((eave - par) / STOREY_H[k])))
            if n_ != r['levels']: self.audit['storeys guessed again from the walls\' top (the proportion rule) · map'] += 1; self.audit['storeys guessed again from the walls\' top: %s %d -> %d · map' % (KINDS[k], r['levels'], n_)] += 1; r['storeys_changed'] = (r['levels'], n_)
            r['levels'], r['levels_src'] = n_, 'guess: the walls\' top %.1f m%s / %.1f m a storey' % (eave, ' less a %.1f m parapet' % par if par else '', STOREY_H[k])
        r['eave'] = eave; r['parapet'] = par
        flags = 0
        if k == 0 and r['landuse'] in ('residential', None) and r['area'] > 95 and r['levels'] <= 2 and not r.get('no_garage'): flags |= 2
        if k == 1 and not r.get('no_balcony'): flags |= 4
        if k == 10 or (k in (5, 12) and self.lot_before(r)): flags |= 8
        if k == 8 and (r['tg'].get('amenity') == 'fuel' or 'fuel' in r['adj']): flags |= 16
        if r['side'].get('palms') and k in (10, 12): flags |= 32
        for p in r.get('parts', ()): flags |= PART_BIT[p]                         # (round 9, sides) a building's front parts its row names (tilework.js)
        lu = LANDUSE.get(r['landuse'], 0)
        return eave, [r['roof'], int(round(pitch * 100)) + (1000 if r.get('turned') and r['roof'] == 2 else 0), r['roof_rgb'], r['wall_rgb'], r['levels'], -1, r['seed'], flags, 0, 0, 0, lu, r['n']]

    def finish(self, tiles, routes, places, counts):
        """F, C, D, the audits and the table, once the routes are known. tiles: {(i, j): tile}; routes: the routes offered;
        places: [(x, z)] of the atlas's spots."""
        lines = []
        for rt in routes:
            p = rt['pts']; P = [(p[i] / 1000.0, p[i + 1] / 1000.0) for i in range(0, len(p), 20)]
            if len(P) > 1: lines.append(SLine(P).buffer(DETAIL_M, resolution=4))
        for x, z in places: lines.append(SPoint(x, z).buffer(DETAIL_M + 40.0))
        zs = os.path.join(HERE, '..', 'world', 'zones.json')
        for z_ in json.load(open(zs)) if os.path.exists(zs) else []: lines.append(SPolygon(list(zip(z_['ring'][::2], z_['ring'][1::2]))).buffer(0).buffer(WALK_M, resolution=4)); self.audit['ground he can walk, its houses in full detail: zones'] += 1
        corg = unary_union(lines) if lines else None; cor = prep(corg) if corg is not None else None
        self.corridor = cor
        two = []                                                                # the brief's corridor: the two routes (esa-att, att-anza-*) — for the audits' "corridor" column
        for rt in routes:
            if rt['id'] == 'esa-att' or rt['id'].startswith('att-anza-'):
                p = rt['pts']; P = [(p[i] / 1000.0, p[i + 1] / 1000.0) for i in range(0, len(p), 20)]
                if len(P) > 1: two.append(SLine(P).buffer(60.0, resolution=4))
        twog = prep(unary_union(two)) if two else None
        incor = lambda x, z: bool(twog and twog.contains(SPoint(x, z)))
        G = Ground(tiles)
        A = collections.Counter(); kinds_c, kinds_m = collections.Counter(), collections.Counter()
        for (i, j), t in tiles.items():
            if not t.get('bx'): continue
            nm = t.setdefault('nm', [])
            for b, bx in zip(t['b'], t['bx']):
                r = self.rows[bx[-1]]; r['built'] = True; c2 = incor(r['x'], r['z']); r['corr'] = c2
                if c2 and r.get('storeys_changed'): A['storeys guessed again from the walls\' top: %s %d -> %d · corridor' % ((KINDS[r['kind']],) + r['storeys_changed'])] += 1; A['storeys guessed again from the walls\' top (the proportion rule) · corridor'] += 1
                kinds_m[r['kind']] += 1
                if c2: kinds_c[r['kind']] += 1
                detail = bool(cor and (cor.contains(SPoint(r['x'], r['z'])) or cor.contains(SPoint(*r.get('whole_at', (r['x'], r['z'])))))) or (SIDES_ON and (r.get('seen_row') or SEEN.get('buildings', {}).get(str(r['id']))) is not None)   # (B2: … or one SEEN from its street, by a row: a shed 170 m deep has its middle far from the street its front stands on)
                if detail:
                    bx[7] |= 1; fe, sb = self.front(r); bx[5] = fe; bx[8] = int(round(max(0.0, min(15.0, sb - 2.2)) * 10))
                    if r.get('lz') and r['roof'] in (1, 2, 4) and not r.get('make') and r['kind'] in (0, 1, 3, 5, 9, 14, 15) and r['area'] < 900: r['make'], r['accent'], r['accent2'], r['make_n'], r['eave_m'] = 256, -1, -1, 0, 0.35; A['pitched roofs given their eave'] += 1   # (31/12/2026: a roof that slopes hangs over its walls)
                    if (STOREY_H and r['kind'] in STOREY_H) or r.get('make'):      # (round 9, sides) the door's place (0…1000 along the front, ONE place: the builder draws it, the lot's path meets it), the base and the parapet (dm)
                        r['door'] = self.door_at(r, fe, bx)
                        bx[-1:-1] = [int(round(r['door'] * 1000)) if r['door'] is not None else -1, int(round(r.get('base', 0.0) * 10)), int(round(r.get('parapet', 0.0) * 10)), r.get('trim_rgb', -1), 1 if r.get('balcony') == 'panels' else 0]   # (… and the row's trim colour, -1 by seed; its balconies' rails 0 or panels 1)
                    if r.get('make'):                                              # (run 4, sides) its front's make: bits, two accent colours, a count, the eave (dm), a place on any face (its edge, dm along it)
                        re_, rs_ = -1, 0
                        if r.get('ramp_at'):
                            q = r['q']; n_ = len(q); best_ = None
                            for i_ in range(n_):
                                a_, b_ = q[i_], q[(i_ + 1) % n_]; L_ = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1e-9
                                t_ = max(0.0, min(1.0, ((r['ramp_at'][0] - a_[0]) * (b_[0] - a_[0]) + (r['ramp_at'][1] - a_[1]) * (b_[1] - a_[1])) / L_ / L_))
                                d_ = math.hypot(a_[0] + (b_[0] - a_[0]) * t_ - r['ramp_at'][0], a_[1] + (b_[1] - a_[1]) * t_ - r['ramp_at'][1])
                                if best_ is None or d_ < best_[0]: best_ = (d_, i_, t_ * L_)
                            re_, rs_ = best_[1], int(round(best_[2] * 10))
                        sk_ = r.get('skirt') or {}; dm_ = lambda k_: max(0, min(99, int(round(float(sk_.get(k_, r['eave_m'])) * 10))))
                        bx[-1:-1] = [r['make'], r['accent'], r['accent2'], re_, rs_, int(round(r['eave_m'] * 10)), r['make_n'], ((dm_('w') * 100 + dm_('e')) * 100 + dm_('n')) * 100 + dm_('s') if sk_ else 0]   # (run 9: a tile skirt's depth per side, dm, packed w e n s; 0: the eave's all round)
                    r['front'] = fe
                    bs = self.boards(r) if r['kind'] not in (0, 9, 14, 8) else []       # (a home's name is no board; a canopy carries none)
                    if bs:
                        q = r['q']; a, e = q[fe], q[(fe + 1) % len(q)]; L = math.hypot(e[0] - a[0], e[1] - a[1]) or 1
                        bx[9] = len(nm); bx[10] = 0
                        for name, at in bs[:6]:
                            u = -1 if at is None else int(round(max(0.05, min(0.95, ((at[0] - a[0]) * (e[0] - a[0]) + (at[1] - a[1]) * (e[1] - a[1])) / L / L)) * 1000))
                            nm.append([plain_text(name), h32('board', name) % len(BOARDS), u]); bx[10] += 1
                            r.setdefault('boards', []).append(plain_text(name))
                # the audits (round 7, G)
                for key, bad in (('a building whose kind came from its size alone', r['why'].startswith('size')),
                                 ('a roof drawn flat where the map says otherwise', r['roof'] == 0 and r['tg'].get('roof:shape', 'flat').lower() not in ('flat', '')),
                                 ('a plain building (the map does not settle its kind)', r['kind'] == 15),
                                 ('a roof drawn flat', r['roof'] == 0),
                                 ('a named place without its board where its building is built', bool(self.boards(r)) and not r.get('boards') and r['kind'] not in (0, 9, 14, 8) and detail)):
                    if bad: A[key + ' · map'] += 1; A[key + ' · corridor'] += c2
            for bx in t['bx']: bx.pop()                                          # (the row's index: the bake's own)
        self.pylons(tiles, G, incor, A)
        self.things(tiles, G, incor, A, counts)
        self.lot_fronts(tiles, G, incor, A)
        self.closed = []; self.closes(tiles, G, incor, A)
        self.backs(tiles, G, incor, A)                                             # (B2: after the closes — where a row says what was SEEN closing a front, the stretch's guessed line gives way)
        self.building_parts(tiles, A)
        self.lawn_audit(tiles, G, A)
        A['buildings · map'] = sum(kinds_m.values()); A['buildings · corridor'] = sum(kinds_c.values())
        # G: the audits held to 0, written whether 0 or not — and the test again on everything this pass made stand
        bad = 0; badc = 0; where = []
        def miss(kind, x, z, why):
            where.append([kind, round(x, 1), round(z, 1), why])
        for (i, j), t in tiles.items():
            ox, oz = i * T, j * T
            for q in t.get('pw', []):
                x, z = ox + q[1] / 10, oz + q[2] / 10
                w_ = G.why(x, z, {0: 3.5, 1: 0.45, 2: 0.16, 3: 0.18, 4: 0.16}[q[0]])
                if w_: bad += 1; badc += incor(x, z); miss('pole %d' % q[0], x, z, w_)
            for q in t.get('sk', []):                                            # (run 4, sides) a row's small things, by the same test
                x, z = ox + q[1] / 10, oz + q[2] / 10
                if q[0] in (THING_KIND['kerb inlet'], THING_KIND['chimney'], THING_KIND['screen'], THING_KIND['wall text'], THING_KIND['disc'], THING_KIND['cover'], THING_KIND['dormer']) or q[0] >= THING_KIND['panel']: continue   # (run 7: in the kerb's face by its nature; run 8: a building's own parts)
                w_ = G.why(x, z, R_OF[q[0]])
                if w_: bad += 1; badc += incor(x, z); miss('small thing %d' % q[0], x, z, w_)
            for q in t.get('bs', []):
                x, z = ox + q[0] / 10, oz + q[1] / 10
                w_ = G.why(x, z, 0.05, walk=False)
                if w_: bad += 1; badc += incor(x, z); miss('bus stop', x, z, w_)
            for q in t.get('py', []):
                x, z = ox + q[0] / 10, oz + q[1] / 10
                w_ = G.why(x, z, 0.9)
                if w_: bad += 1; badc += incor(x, z); miss('pylon', x, z, w_)
            for w in t.get('bl', []):
                P = [(ox + w[2 + 2 * k] / 10, oz + w[3 + 2 * k] / 10) for k in range((len(w) - 2) >> 1)]
                for a, b in zip(P, P[1:]):
                    w_ = G.line_bad(a, b)
                    if w_: bad += 1; badc += incor((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); miss('barrier %d' % (w[0] & 15), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, w_)
        A['audit: a standing thing of frontage on a roadway, a deck or a walk\'s clear width · map'] = bad
        A['audit: a standing thing of frontage on a roadway, a deck or a walk\'s clear width · corridor'] = badc
        self.where = where[:40]
        for key in ('a building whose kind came from its size alone', 'a roof drawn flat where the map says otherwise', 'a named place without its board where its building is built'):
            for w_ in ('map', 'corridor'): A['audit: %s · %s' % (key, w_)] = A.pop('%s · %s' % (key, w_), 0)
        self.audit.update(A)
        self.by_kind = dict(map={KINDS[k]: v for k, v in sorted(kinds_m.items())}, corridor={KINDS[k]: v for k, v in sorted(kinds_c.items())})
        self.write_table(); write_walks()
        return dict(audit={k: v for k, v in sorted(self.audit.items())}, kinds=self.by_kind, detail_m=DETAIL_M, standing_at=self.where, fronts=dict(laid=self.fronts_laid, beside_the_middle=self.front_moved, cut_by_a_drive=self.front_cut), **({'heights_disagree': self.disagree} if self.disagree else {}))

    def before(self):
        """the same audits by the rule before round 7 (world.py bkind, and the page's roof: hipped only over a house's
        four walls) — so that one bake shows both numbers"""
        A = collections.Counter(); kc, km = collections.Counter(), collections.Counter()
        OLD = {'roof', 'carport', 'canopy', 'parking', 'garage', 'garages', 'house', 'detached', 'residential', 'semidetached_house', 'bungalow', 'terrace',
               'shed', 'hut', 'apartments', 'dormitory', 'hotel', 'industrial', 'warehouse', 'manufacture', 'hangar', 'retail', 'supermarket', 'kiosk', 'office', 'commercial'}
        for r in self.rows:
            if not r.get('built'): continue
            tg = r['tg']; b = tg.get('building', 'yes'); q = r['q']; n = len(q)
            tagged = b in OLD or tg.get('amenity') in ('fuel', 'parking', 'restaurant', 'fast_food', 'cafe', 'bank', 'pharmacy') or tg.get('shop') or tg.get('tourism') == 'hotel' \
                or tg.get('parking') == 'multi-storey' or 'DIRECTV' in tg.get('name', '')
            size = not tagged and r['h'] < 22
            e = [math.hypot(q[(i + 1) % n][0] - q[i][0], q[(i + 1) % n][1] - q[i][1]) for i in range(n)]
            hipped = r['before'] == 0 and n == 4 and 3 < e[0] < 30 and 3 < e[1] < 30
            c = r.get('corr', False)
            km[r['before']] += 1; kc[r['before']] += c
            for key, bad in (('a building whose kind came from its size alone', size),
                             ('a roof drawn flat where the map says otherwise', not hipped and tg.get('roof:shape', 'flat').lower() not in ('flat', '')),
                             ('a roof drawn flat', not hipped)):
                if bad: A[key + ' · map'] += 1; A[key + ' · corridor'] += c
        OLDK = ['house', 'apartments', 'glass tower', 'office', 'industrial', 'retail', 'parking structure', 'hotel', 'open roof']
        return dict(audit={k: v for k, v in sorted(A.items())}, kinds=dict(map={OLDK[k]: v for k, v in sorted(km.items())}, corridor={OLDK[k]: v for k, v in sorted(kc.items())}))

    def write_table(self):
        cols = ['id', 'x', 'z', 'lat', 'lon', 'kind', 'kind rule', 'building', 'what is done in it', 'land use', 'adjoins', 'storeys', 'storeys from',
                'height m', 'height from', 'roof', 'roof from', 'roof colour', 'roof colour from', 'wall colour', 'wall colour from', 'name', 'number',
                'stretch SEEN', 'in the corridor', 'boards']
        with gzip.open(os.path.join(HERE, 'frontage_table.csv.gz'), 'wt', encoding='utf-8') as f:
            f.write('# A: one row per building the tiles build (frontage.py). "map" = from OpenStreetMap; "guess: …" = the rule that guessed it. Written by the bake; do not edit.\n')
            f.write(','.join(cols) + '\n')
            for r in self.rows:
                if not r.get('built'): continue
                tg = r['tg']; la, lo = ll(r['x'], r['z'])
                what = next((k + '=' + tg[k] for k in ('shop', 'amenity', 'office', 'craft', 'tourism', 'leisure') if k in tg), '')
                v = [r['id'], r['x'], r['z'], '%.6f' % la, '%.6f' % lo, KINDS[r['kind']], r['why'], tg.get('building', ''), what, r['landuse'] or '', ' '.join(sorted(r['adj'])),
                     r['levels'], r['levels_src'], round(r['h'], 1), r['h_src'], ROOFS[r['roof']], r['roof_src'], '#%06x' % r['roof_rgb'], r['roof_rgb_src'],
                     '#%06x' % r['wall_rgb'] if r['wall_rgb'] >= 0 else '', r['wall_rgb_src'], r['name'], r['number'], r['stretch'], int(r.get('corr', False)), ' | '.join(r.get('boards', []))]
                f.write(','.join('"%s"' % str(x).replace('"', "'") if isinstance(x, str) and (',' in x or '"' in x) else str(x) for x in v) + '\n')

    def pylons(self, tiles, G, incor, A):
        """C: a shopping centre's pylon sign at its car park's way in, listing the names the map gives — the centre's own
        (a named area of shops) and the shops' that stand on it; for a car park SEEN with one (frontage_seen.json `pylon`)
        the shops' names that stand round it. Plain letters on plain bands."""
        named_b = [r for r in self.rows if r.get('boards')]
        bt = STRtree([r.get('g0', r['g']) for r in named_b]) if named_b else None
        for g, (what, wid, tg) in zip(self.lu, self.lut):
            c = g.representative_point()
            if not (self.corridor and self.corridor.contains(c)): continue
            if what == 'retail' and tg.get('name'): head = [plain_text(tg['name'])]
            elif what == 'car park':
                st, side = self.stretch(c.x, c.y)
                if not side.get('pylon'): continue
                head = []
            else: continue
            names = []
            for k in (bt.query(g.buffer(10.0)) if bt else ()):
                r = named_b[k]
                if r.get('g0', r['g']).distance(g) < 10.0:
                    for b in r['boards']:
                        if b not in names and b not in head: names.append(b)
            lines = (head + names)[:7]
            if len(lines) < (1 if head else 2): continue
            ns = self.nearest_street(c.x, c.y, 160.0)
            if ns is None: continue
            seg = self.rs[ns[1]]; ring_ = g.exterior if g.geom_type == 'Polygon' else max(g.geoms, key=lambda q: q.area).exterior
            best = min(((seg.distance(SPoint(*q)), q) for q in ring_.coords), key=lambda e: e[0])[1]
            t = seg.interpolate(seg.project(SPoint(*best))); dx, dz = t.x - best[0], t.y - best[1]; d = math.hypot(dx, dz) or 1
            x, z = best[0] - dx / d * 2.5, best[1] - dz / d * 2.5
            x, z, why = G.settle(x, z, 0.98)
            if why: A['pylon signs: no room at the way in (left out) · map'] += 1; continue
            i, j = int(math.floor(x / T)), int(math.floor(z / T)); tt = tiles.get((i, j))
            if tt is None: continue
            a = math.degrees(math.atan2(dz, dx))
            tt.setdefault('py', []).append([int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), int(round(a)), h32('pylon', wid) % len(BOARDS), '|'.join(lines)])
            A['pylon signs · map'] += 1; A['pylon signs · corridor'] += incor(x, z); A['names on pylon signs · map'] += len(lines)

    # ── D: what else stands along the streets ──
    def things(self, tiles, G, incor, A, counts):
        W = self.W
        def tile(x, z):
            i, j = int(math.floor(x / T)), int(math.floor(z / T))
            return (i, j), tiles.get((i, j))
        # power: towers and poles, the wires between them
        sup = {}; poles = poles_of(W)
        for n, x, z, kind, volt, on in poles:
            k = 0 if kind == 'tower' else 1 if (volt or 0) >= 100000 else 3 if volt else 2     # (a pole of a line under 100 kV — Southern California Edison's 66 kV — is a tall wooden pole with crossarms, as SEEN E has them on Inglewood Ave and Hawthorne Blvd: kind 3)
            r = {0: 3.5, 1: 0.45, 2: 0.16, 3: 0.18, 4: 0.16}[k]
            why0 = G.why(x, z, r); x2, z2, why = G.settle(x, z, r + 0.08)          # (+ 8 cm: the tile keeps decimetres)
            if why0: A['utility poles and towers standing in a roadway, on a deck or on a walk\'s clear width (as the map has them) · map'] += 1; A['utility poles and towers standing in a roadway, on a deck or on a walk\'s clear width (as the map has them) · corridor'] += incor(x, z)
            if why: A['utility poles and towers left out: no room near their point · map'] += 1; continue
            sup[n] = (x2, z2, k)
        spans = []
        prow = [q for q in SEEN.get('poles', ()) if SIDES_ON]                     # (run 4, sides) utility poles where they were SEEN (frontage_seen.json `poles`): each at its point (settled clear as the map's), wired to the next of its `line` and to the ones it names in `to`
        for q in prow:
            k = POLE_KIND[q.get('kind', 'one crossarm')]; x2, z2, why = G.settle(q['at'][0], q['at'][1], 0.16 + 0.08)
            if why: A['utility poles a row places: no room near their point (left out) · map'] += 1; continue
            if math.hypot(x2 - q['at'][0], z2 - q['at'][1]) > 0.05: A['utility poles a row places: moved clear of the roadway or the walk · map'] += 1
            sup['row:' + q['id']] = (x2, z2, k); A['utility poles a row places · map'] += 1
            if q.get('light') is not None:                                          # a cobra-head street light on it: its arm towards `light` (deg), some 8 m up
                ij, t = tile(x2, z2)
                if t is not None: t.setdefault('p', []).append([3, int(round((x2 - ij[0] * T) * 10)), int(round((z2 - ij[1] * T) * 10)), int(round(q['light']))]); A['street lights a row hangs on a pole · map'] += 1
        ROWOPT = {'row:' + q['id']: q for q in prow if q.get('lean') or q.get('guys') or q.get('guard')}
        for i_, q in enumerate(prow):
            a_ = 'row:' + q['id']
            if a_ not in sup: continue
            nxt = [p_ for p_ in prow[i_ + 1:] if p_.get('line') and p_.get('line') == q.get('line')][:1]
            for b_ in ['row:' + p_['id'] for p_ in nxt] + ['row:' + t_ for t_ in q.get('to', ())]:
                if b_ in sup and 3.0 < math.hypot(sup[a_][0] - sup[b_][0], sup[a_][1] - sup[b_][1]) < 75.0: spans.append((a_, b_)); A['wire spans a row hangs · map'] += 1
        for wid, (tg, nd) in W.ways.items():
            if tg.get('power') not in ('line', 'minor_line') or tg.get('location') == 'underground': continue
            pts = [n for n in nd if n in sup]
            for a, b in zip(pts, pts[1:]):
                if 3.0 < math.hypot(sup[a][0] - sup[b][0], sup[a][1] - sup[b][1]) < 600: spans.append((a, b))
        lined = {n for s in spans for n in s}
        free = [n for n in sup if n not in lined and sup[n][2] in (2, 3) and not str(n).startswith('row:')]   # (run 4: a row's poles are wired as their rows say only)            # poles the map draws no line for: wired to the nearest pole within a span (GUESSED)
        ft = STRtree([SPoint(sup[n][0], sup[n][1]) for n in free]) if free else None; deg = collections.Counter(); seen = set()
        for k_, n in enumerate(free):
            x, z, _ = sup[n]; best = []
            for i in ft.query(SPoint(x, z).buffer(65.0)):
                m = free[i]
                if m == n: continue
                d = math.hypot(sup[m][0] - x, sup[m][1] - z)
                if 8.0 < d < 65.0: best.append((d, m))
            for d, m in sorted(best)[:2]:
                key = tuple(sorted((n, m)))
                if key in seen or deg[n] >= 2 or deg[m] >= 2: continue
                seen.add(key); deg[n] += 1; deg[m] += 1; spans.append(key); A['utility poles: spans wired pole to pole where the map has no line (GUESSED) · map'] += 1
        ang = collections.defaultdict(list)
        for a, b in spans:
            d = math.atan2(sup[b][1] - sup[a][1], sup[b][0] - sup[a][0]); ang[a].append(d); ang[b].append(d)
        for n, (x, z, k) in sup.items():
            ds = ang.get(n, [0.0]); sx = sum(math.cos(2 * d) for d in ds); sz = sum(math.sin(2 * d) for d in ds); a = math.degrees(math.atan2(sz, sx) / 2)
            ij, t = tile(x, z)
            if t is None: continue
            ro_ = ROWOPT.get(n)                                                    # (run 7, sides) a pole row's `lean` {deg, toward (deg: 0 east, 90 south)} and `guys` {toward, n, at m, guard m}, and `guard` (m of conduit guard)
            ext = [] if not ro_ else [int(round(ro_.get('lean', {}).get('deg', 0) * 10)), int(round(ro_.get('lean', {}).get('toward', 0))), int(round(ro_['guys']['toward'])) if ro_.get('guys') else -999, int(round(ro_.get('guys', {}).get('at', 5.0) * 10)), int(round(ro_.get('guys', {}).get('guard', 0) * 10)), int(round(ro_.get('guard', 0) * 10)), ro_.get('guys', {}).get('n', 0)]
            t.setdefault('pw', []).append([k, int(round((x - ij[0] * T) * 10)), int(round((z - ij[1] * T) * 10)), int(round(a)), 0] + ext)
            if ro_: A['utility poles a row leans or guys · map'] += 1
            nm_ = ('power towers', 'power poles (steel, lines of 100 kV and more)', 'utility poles (wooden, no line mapped)', 'utility poles (wooden, a 66 kV line)', 'utility poles (wooden, two crossarms, a row\'s)')[k]
            A[nm_ + ' · map'] += 1; A[nm_ + ' · corridor'] += incor(x, z)
        for a, b in spans:
            (xa, za, ka), (xb, zb, kb) = sup[a], sup[b]; mx, mz = (xa + xb) / 2, (za + zb) / 2; ij, t = tile(mx, mz)
            if t is None: continue
            t.setdefault('pl', []).append([min(ka, kb), int(round((xa - ij[0] * T) * 10)), int(round((za - ij[1] * T) * 10)), int(round((xb - ij[0] * T) * 10)), int(round((zb - ij[1] * T) * 10)), ka, kb])
            A['wire spans · map'] += 1; A['wire spans · corridor'] += incor(mx, mz)
        # (run 4, sides) the small things a row stands where they were SEEN (`things`): a sign's post, a hydrant, a cabinet, a mailbox, a name board
        for q in (SEEN.get('things', ()) if SIDES_ON else ()):
            r_ = THING_R[q['kind']]; x2, z2, why = (q['at'][0], q['at'][1], None) if q['kind'] in ('kerb inlet', 'cover') else G.settle(q['at'][0], q['at'][1], r_ + 0.05)   # (run 9: a cover lies in the roadway or the walk by its nature)   # (run 7: a kerb inlet is the kerb's own: where the row says)
            if why: A['small things a row stands: no room near their point (left out) · map'] += 1; continue
            if math.hypot(x2 - q['at'][0], z2 - q['at'][1]) > 0.05: A['small things a row stands: moved clear of the roadway or the walk · map'] += 1
            ij, t = tile(x2, z2)
            if t is None: continue
            if q['kind'] == 'street light':                                       # (run 5: a tall steel street light where seen — the tiles' own kind, `p` 2, its arm towards `facing`)
                t.setdefault('p', []).append([2, int(round((x2 - ij[0] * T) * 10)), int(round((z2 - ij[1] * T) * 10)), int(round(q.get('facing', 0)))]); A['small things a row stands: street light · map'] += 1; continue
            t.setdefault('sk', []).append([THING_KIND[q['kind']], int(round((x2 - ij[0] * T) * 10)), int(round((z2 - ij[1] * T) * 10)), int(round(q.get('facing', 0))), int(round(q.get('h', 0) * 100)), int(round(q.get('w', 0) * 100)), '|'.join(plain_text(l_) for l_ in q.get('text', '').split('|')) if q.get('text') else '', THING_COL.index(q.get('colour'))])
            if q['kind'] == 'pole sign' and q.get('bh'): t['sk'][-1] += [int(round(q['bh'] * 100)), q.get('hex', ''), q.get('ink', '')] + ([int(round(q['foot'] * 100))] if q.get('foot') else [])   # (w28: its board's height, its ground's and its letters' colour, where they were seen; foot: where its pole begins, over another board on the same pole)
            A['small things a row stands: %s · map' % q['kind']] += 1
        # barriers: walls, fences, hedges — in pieces of 4 m; a piece on a roadway, a deck or a walk is left out
        BK = {'wall': 0, 'retaining_wall': 0, 'fence': 1, 'hedge': 4}
        for wid, (tg, nd) in W.ways.items():
            b = tg.get('barrier')
            if b not in BK or tg.get('highway'): continue
            P = W.pts(nd)
            if len(P) < 2: continue
            k = BK[b]; ft_ = tg.get('fence_type', '')
            if k == 1: k = 2 if ft_ in ('bars', 'railing', 'metal_bars', 'metal') else 3 if ft_ in ('paling', 'wood', 'picket', 'slatted', 'post_&_rail', 'split_rail') else 1
            hv = tg.get('height', '').replace(' m', '')
            try: h = float(hv); assert 0.4 < h < 6
            except (ValueError, AssertionError): h = {0: 1.8 if b == 'wall' else 1.2, 1: 1.8, 2: 1.8, 3: 1.2, 4: 1.6}[k]
            self.lay_line(tiles, P, k, h, G, incor, A, 'mapped')
        # bus stops: a post at the kerb, a bench and a shelter at the walk's back where the map says, the clear width kept
        for n, tg in W.ntag.items():
            if tg.get('highway') != 'bus_stop' or n not in W.xz: continue
            x, z = W.xz[n]; w = G.walk_near(x, z, 18.0)
            if w is None: A['bus stops with no walk within 18 m (left out) · map'] += 1; continue
            (kx, kz), (bx_, bz_), (ux, uz) = w                                    # the walk's kerb and back edge nearest, and its direction
            wd = math.hypot(bx_ - kx, bz_ - kz); nx, nz = (bx_ - kx) / (wd or 1), (bz_ - kz) / (wd or 1)
            post = (kx + nx * 0.6, kz + nz * 0.6)
            shelter = tg.get('shelter') == 'yes'; bench = tg.get('bench') == 'yes' or shelter
            depth = 1.6 if shelter else 0.7 if bench else 0
            back_in = wd - depth - 0.15 >= 0.6 + 0.1 + 1.2                      # room for it at the back with the clear width kept between the post and it
            fl = (1 if bench else 0) | (2 if shelter else 0) | (4 if not back_in else 0)
            ij, t = tile(*post)
            if t is None: continue
            if G.why(post[0], post[1], 0.13, walk=False):                        # (something stands or drives in there: the post a few steps along the same walk)
                for s_ in (1.5, -1.5, 3.0, -3.0, 5.0, -5.0, 8.0, -8.0):
                    w_ = G.walk_near(kx + ux * s_, kz + uz * s_, 3.0)
                    if w_ is None or abs(w_[2][0] * ux + w_[2][1] * uz) < 0.9: continue
                    (k_, b_, u_) = w_; d_ = math.hypot(b_[0] - k_[0], b_[1] - k_[1]); q_ = ((b_[0] - k_[0]) / (d_ or 1), (b_[1] - k_[1]) / (d_ or 1)); p_ = (k_[0] + q_[0] * 0.6, k_[1] + q_[1] * 0.6)
                    if G.why(p_[0], p_[1], 0.13, walk=False): continue
                    (kx, kz), (ux, uz), wd, (nx, nz), post = k_, u_, d_, q_, p_; break
                else:
                    A['bus stops: no place for the post (left out) · map'] += 1; continue
                back_in = wd - depth - 0.15 >= 0.6 + 0.1 + 1.2; fl = (fl & 3) | (4 if not back_in else 0); ij, t = tile(*post); A['bus stops a few steps along their walk · map'] += 1
                if t is None: continue
            a = math.degrees(math.atan2(uz, ux))
            t.setdefault('bs', []).append([int(round((post[0] - ij[0] * T) * 10)), int(round((post[1] - ij[1] * T) * 10)), int(round(a)), int(round(nx * 100)), int(round(nz * 100)), int(round(wd * 10)), fl])
            A['bus stops · map'] += 1; A['bus stops · corridor'] += incor(*post)
            if shelter: A['bus stops with a shelter · map'] += 1

    def lay_line(self, tiles, P, k, h, G, incor, A, what):
        """one barrier's line, in pieces of at most 4 m; a piece over a roadway, a deck or a walk is left out (and counted)"""
        from geom import resample
        Q = resample(P, 4.0) if len(P) > 1 else P
        run = []
        def flush():
            if len(run) >= 2:
                mx, mz = run[len(run) // 2]; i, j = int(math.floor(mx / T)), int(math.floor(mz / T)); t = tiles.get((i, j))
                near = self.corridor is not None and self.corridor.contains(SPoint(mx, mz))   # (F: a fence's pickets and wires only near a route or a place: + 16)
                if t is not None: t.setdefault('bl', []).append([k + (16 if near else 0), int(round(h * 10))] + [v for x, z in run for v in (int(round((x - i * T) * 10)), int(round((z - j * T) * 10)))])
            run.clear()
        for a, b in zip(Q, Q[1:]):
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            bad = G.line_bad(a, b, 0.2)
            key = 'walls, fences and hedges (%s): pieces of 4 m' % what
            A[key + ' · map'] += 1; A[key + ' · corridor'] += incor(*m)
            if bad:
                A[key + ' over a roadway, a deck or a walk (left out) · map'] += 1; A[key + ' over a roadway, a deck or a walk (left out) · corridor'] += incor(*m)
                flush(); continue
            if not run: run.append(a)
            run.append(b)
            if len(run) > 40: flush(); run.append(b)
        flush()

    def door_at(self, r, fe, bx):
        """(round 9, sides) where along its front edge (0…1) a home's or a block's door stands — the rule tilework.js used
        for a house (beside the garage door, by its seed), a block's at the front's middle (GUESSED: a central entry); a
        terraced home's several doors stay the builder's own (None)"""
        q = r['q']; n = len(q); a, b = q[fe], q[(fe + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 2: return None
        if r.get('no_door'): return None
        if r.get('door_pt'): ux_, uz_ = (b[0] - a[0]) / L, (b[1] - a[1]) / L; return max(0.05, min(0.95, ((r['door_pt'][0] - a[0]) * ux_ + (r['door_pt'][1] - a[1]) * uz_) / L))   # (run 4: a door SEEN at a place)
        if r['kind'] == 1: return 0.5
        if r['kind'] != 0: return None
        hh = (r['seed'] * 2654435761) & 0xffffffff; side = (hh >> 3) & 1
        garage = (bx[7] & 2) and L > 7; gw = (4.9 if L > 15 else 2.75) if garage else 0.0; gs = (0.9 if side else L - 0.9 - gw) if garage else 0.0
        s0 = (gs + gw + 0.6 if side else 0.6) if garage else 0.6; s1 = (L - 0.6 if side else gs - 0.6) if garage else L - 0.6
        if s1 - s0 < 1.2: return None
        return (s0 + (s1 - s0) * (0.3 + ((hh >> 5) % 40) / 100)) / L

    def lot_fronts(self, tiles, G, incor, A):
        """(round 9, sides) THE LOT'S FRONT: frontage_seen.json `lots` {map id: row} — what lies between the walk's back
        and the building's front edge: `ground` lawn / bed / paving; `bed` m of planted bed along the wall; `path` (0…1
        along the front: a concrete path 1.2 m wide from the walk to the door there); `drive` {at 0…1, w m}: a concrete
        drive from the walk to the front (its apron at the kerb is a `drives` row); `close` {kind: hedge, low wall, fence,
        stuff: wood, iron, chain link, picket; h m}: along the walk's back, open at the path and the drive. Areas go into
        the tiles' `a` (1 green, 2 concrete, 3 bare: a bed), closes into `bl` (laid and tested as the map's barriers). No
        row: nothing."""
        rows = SEEN.get('lots') or {}; self.front_moved, self.front_cut, self.fronts_laid = [], [], []
        if not rows: return
        from shapely.geometry import box as sbox
        for r in self.rows:
            row = rows.get(str(r['id']))
            if row is None or not r.get('built') or (not SIDES_ON and row.get('round9')): continue
            if r.get('q0'): r = dict(r, q=r['q0'], g=r['g0'], front=None)                # (a building of several bodies: its row speaks of the whole front)
            fe = r.get('front')
            if fe is None or fe < 0: fe, _ = self.front(r)
            q = r['q']; n = len(q); a, b = q[fe], q[(fe + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 2: A['lot fronts: rows whose building has no front edge (left out)'] += 1; continue
            ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; ox, oz = uz, -ux
            if r['g'].contains(SPoint((a[0] + b[0]) / 2 + ox * 0.3, (a[1] + b[1]) / 2 + oz * 0.3)): ox, oz = -ox, -oz
            def walk_from(u_):                                                      # how far the walk's back is, straight out from the point u_ (0…1) of the front
                m = (a[0] + (b[0] - a[0]) * u_, a[1] + (b[1] - a[1]) * u_); ray = SLine([m, (m[0] + ox * 40, m[1] + oz * 40)]); d_ = None
                for i in (G.wt.query(ray) if G.wt else ()):
                    x_ = G.walks[i][0].intersection(ray)
                    if not x_.is_empty: dd = SPoint(m).distance(x_); d_ = dd if d_ is None or dd < d_ else d_
                if d_ is not None and d_ > 0.6:                                      # (B0c: a walk beyond a street's roadway is the other side's)
                    way_ = SLine([m, (m[0] + ox * d_, m[1] + oz * d_)])
                    if any(i not in G.drives and G.roads[i].intersection(way_).length > 1.0 for i in G.rt.query(way_)): return None
                return d_
            # (B0c) from the middle; where a drive opens there (no walk straight out on this side of the street), from the point
            # nearest the middle that finds one — both ways, by tenths
            d = walk_from(0.5)
            if d is None:
                got = [(u_, walk_from(u_)) for k_ in (0.1, 0.2, 0.3, 0.4) for u_ in (0.5 - k_, 0.5 + k_)]; got = [q_ for q_ in got if q_[1] is not None and q_[1] >= 0.6]
                if got: d = got[0][1]; A['lot fronts: rows whose walk is found beside the middle (a drive opens there)'] += 1; self.front_moved.append([str(r['id']), round(got[0][0], 1), round(d, 1)])
            if d is None or d < 0.6: A['lot fronts: rows with no walk before the front (left out)'] += 1; continue
            d -= 0.05
            P = lambda s_, o_: (a[0] + ux * s_ + ox * o_, a[1] + uz * s_ + oz * o_)
            quad = lambda s0, s1, o0, o1: SPolygon([P(s0, o0), P(s1, o0), P(s1, o1), P(s0, o1)])
            cuts = []
            fr = lambda pt: max(0.02, min(0.98, ((pt[0] - a[0]) * ux + (pt[1] - a[1]) * uz) / L))   # (run 4: a seen place, as a share along this front)
            if row.get('path_at'): row = dict(row, path=fr(row['path_at']))             # (run 4: a path SEEN at a place)
            if row.get('path') == 'door': row = dict(row, path=r.get('door'))           # (round 9, sides: the path meets the builder's door — one place)
            if row.get('path') is not None: sp = float(row['path']) * L; cuts.append((quad(sp - 0.6, sp + 0.6, 0, d), 2, 'path'))
            if row.get('drive'): sd = float(row['drive']['at']) * L; w = float(row['drive'].get('w', 3.0)); cuts.append((quad(sd - w / 2, sd + w / 2, 0, d), 2, 'drive'))
            bed = min(float(row.get('bed', 0.0)), d)
            whole = quad(0, L, 0, d); taken = unary_union([c[0] for c in cuts]) if cuts else None
            parts = []
            if bed > 0: parts.append((quad(0, L, 0, bed), 3))
            rest = quad(0, L, bed, d) if bed < d else None
            gk = LOT_GROUND.get(row.get('ground', 'lawn'), 1)
            if rest is not None and row.get('ground_at'):                              # (run 4: another ground along part of the front — a paved court beside a lawn — between two seen places)
                zs = sorted((min(fr(f_), fr(t_)) * L, max(fr(f_), fr(t_)) * L, LOT_GROUND[g_]) for f_, t_, g_ in row['ground_at'])
                s_ = 0.0
                for z0, z1, g_ in zs:
                    if z0 - s_ > 0.05: parts.append((quad(s_, z0, bed, d), gk))
                    parts.append((quad(max(s_, z0), z1, bed, d), g_)); s_ = max(s_, z1)
                if L - s_ > 0.05: parts.append((quad(s_, L, bed, d), gk))
            elif rest is not None: parts.append((rest, gk))
            out = [(g_.difference(taken) if taken is not None else g_, k_) for g_, k_ in parts] + [(c[0], c[1]) for c in cuts]
            # (B0c) the ground before a front is cut where the map's drives and lots' aisles cross it: a bed ends at the drive
            drv = [G.roads[i] for i in G.rt.query(whole) if i in G.drives and G.roads[i].intersection(whole).area > 0.3]
            if drv:
                drv = unary_union(drv); out = [(g_.difference(drv).buffer(-0.1, join_style=2).buffer(0.1, join_style=2), k_) for g_, k_ in out]   # (… and no sliver thinner than 0.2 m left beside it)
                A['lot fronts: rows cut by a drive of the map'] += 1; self.front_cut.append([str(r['id']), round(drv.intersection(whole).area, 1)])
            for g_, k_ in out:
                for p_ in (list(g_.geoms) if hasattr(g_, 'geoms') else [g_]):
                    if p_.is_empty or p_.area < 0.05: continue
                    ring_ = list(p_.exterior.coords)[:-1]; cx, cz = p_.representative_point().x, p_.representative_point().y
                    i, j = int(math.floor(cx / T)), int(math.floor(cz / T)); t = tiles.get((i, j))
                    if t is None: continue
                    t.setdefault('a', []).append([k_ + (16 if -300 <= cx < 800 and -280 <= cz < 260 else 0)] + [v for x, z in ring_ for v in (int(round((x - i * T) * 10)), int(round((z - j * T) * 10)))])
                    A['lot fronts: areas · map'] += 1
            cl = row.get('close')
            if cl:
                k = {'low wall': 0, 'wall': 0, 'hedge': 4}.get(cl['kind'])
                if k is None: k = {'iron': 2, 'wood': 3, 'chain link': 1, 'picket': 6}.get(cl.get('stuff', 'wood'), 3)
                opens = sorted([(float(row['path']) * L - 0.7, float(row['path']) * L + 0.7)] if row.get('path') is not None else []) + ([(float(row['drive']['at']) * L - float(row['drive'].get('w', 3.0)) / 2, float(row['drive']['at']) * L + float(row['drive'].get('w', 3.0)) / 2)] if row.get('drive') else [])
                s0 = 0.0
                for o0, o1 in sorted(opens) + [(L, L)]:
                    if o0 - s0 > 0.5: self.lay_line(tiles, [P(s0, d - 0.3), P(min(o0, L), d - 0.3)], k, float(cl.get('h', 1.0)), G, incor, A, 'lot fronts')
                    s0 = max(s0, o1)
            A['lot fronts: rows laid · map'] += 1; self.fronts_laid.append(str(r['id']))

    def building_parts(self, tiles, A):
        """(run 8, sides) the parts a building row gives that stand on its walls: `chimneys` [{at [x, z] on the face, w, d m on
        plan, rise m above the walls' top, colour}] and a `screen` {from, to (points on the face), h m, colour, gate (a dark
        gate under it, m wide)} — the tiles' small things kind 12 and 13 (tilework.js), one builder each for any row"""
        fam = {}                                                                 # (run 9) a row cut into pieces gives each body the same parts: a part belongs to ONE body, the one of its building nearest its point (else a chimney came twice, once at each body's height)
        for r in self.rows:
            if r.get('parts_seen') and r.get('built'): fam.setdefault(str(r['id']).split('#')[0], []).append(r)
        def mine(r, p):
            b_ = fam[str(r['id']).split('#')[0]]
            return len(b_) == 1 or min(b_, key=lambda o: o['g'].distance(SPoint(p[0], p[1]))) is r
        for r in self.rows:
            ps = r.get('parts_seen')
            if not ps or not r.get('built'): continue
            h = r.get('h_seen') or r.get('h_row') or r['h']
            for c in ps['chimneys'] or ():
                if not mine(r, c['at']): continue
                x, z = c['at']; i, j = int(math.floor(x / T)), int(math.floor(z / T)); t = tiles.get((i, j))
                if t is None: continue
                t.setdefault('sk', []).append([THING_KIND['chimney'], int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), 0, int(round((h + float(c.get('rise', 1.5))) * 100)), int(round(float(c.get('w', 0.9)) * 100)), '%d' % int(round(float(c.get('d', 0.6)) * 100)), THING_COL.index(c.get('colour'))])
                A['building parts a row gives: chimneys · map'] += 1
            def put_(kind, x, z, fa, hcm, wcm, txt, col):
                i, j = int(math.floor(x / T)), int(math.floor(z / T)); t = tiles.get((i, j))
                if t is not None: t.setdefault('sk', []).append([THING_KIND[kind], int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), int(round(fa)), int(round(hcm)), int(round(wcm)), txt, THING_COL.index(col)]); A['building parts a row gives: %s · map' % kind] += 1
            for w_ in ps.get('wall_text') or ():                                 # (run 9) plain letters on a face: `at` on the face, `facing` the face's outward way (deg), `y` m up, `size` m, `colour`
                if not mine(r, w_['at']): continue
                put_('wall text', w_['at'][0], w_['at'][1], w_.get('facing', 0), float(w_.get('y', 3.0)) * 100, float(w_.get('size', 0.4)) * 100, '|'.join(plain_text(l_) for l_ in w_['text'].split('|')), w_.get('colour'))
            for d_ in ps.get('discs') or ():                                     # (run 9) a round disc on a face (a round window, a vent, a name plate): `at`, `facing`, `y`, `r`, `colour`
                if not mine(r, d_['at']): continue
                put_('disc', d_['at'][0], d_['at'][1], d_.get('facing', 0), float(d_.get('y', 3.0)) * 100, float(d_.get('r', 0.35)) * 200, '', d_.get('colour'))
            for d_ in ps.get('dormers') or ():                                   # (run 9) a small gabled dormer on a slope: `at` (its foot on the slope), `facing` (down the slope), `w` m; it stands from the walls' top
                if not mine(r, d_['at']): continue
                put_('dormer', d_['at'][0], d_['at'][1], d_.get('facing', 90), (h + float(d_.get('up', 0.4))) * 100, float(d_.get('w', 1.4)) * 100, '', d_.get('colour'))
            for f_ in ps.get('on_face') or ():                                   # (w18, the years) what stands ON a face, each as SEEN: a panel of boards, glass, seams or a plain colour, a screen of tall arches, a round corner turret, a long balcony (tilework.js `sk` 25-28; the numbers past the place in txt, cm and #rrggbb)
                (ax, az), (bx, bz) = (f_['at'], f_['at']) if f_.get('at') else (f_['from'], f_['to']); mx, mz = (ax + bx) / 2, (az + bz) / 2
                if not mine(r, (mx, mz)): continue
                wd = f_['r'] * 2 if f_['kind'] == 'turret' else f_['w'] if f_.get('at') and f_.get('w') else math.hypot(bx - ax, bz - az); cm = lambda v: str(int(round(float(v) * 100))); hx = f_.get('hex', '#8a8c8e')
                txt = {'panel': lambda: ';'.join((cm(f_.get('y0', 0)), {'boards': 'b', 'glass': 'g', 'seams': 's', 'lattice': 'l', 'planks': 'h', 'stone': 't'}.get(f_.get('make'), 'p'), hx) + ((f_['bars'], cm(f_.get('cell', 0.27))) if f_.get('bars') else ())),
                       'arches': lambda: ';'.join((str(int(f_.get('n', 3))), cm(f_.get('out', 1.5)), hx, f_.get('edge', '#a5523a'))),
                       'turret': lambda: ';'.join((cm(f_.get('y0', 3)), cm(f_.get('cone', 1.9)), hx, f_.get('roof', '#5d534c'))),
                       'long balcony': lambda: ';'.join((cm(f_.get('rail', 1.05)), cm(f_.get('depth', 1.3)), hx) + (('b', f_.get('floor', '#d9d6cc')) if f_.get('bars') else ())),
                       # (i6: a shop's front part by part, as SEEN: tilework.js `sk` 31-35) a sign {h its board's height, hex the board or 'none', ink, text, | between lines}; a pent roof of tiles {y1 its eave, top, out, hex, fascia, fh, posts, r, post, shape round|square|stone, frame}; an awning {y1 its top, drop, out, hex, strip, seams}; a front with leaning ends {y0, y1, top the share of its foot, hex, edge}; a pillar {at, w, d, y1, shape, hex}
                       'sign': lambda: ';'.join((cm(f_.get('h', 0.6)), '-' if f_.get('hex') in (None, 'none') else hx, f_.get('ink', '#f4f2ea'), '|'.join(plain_text(l_) for l_ in f_['text'].split('|')))),
                       'pent': lambda: ';'.join((cm(f_['top']), cm(f_.get('out', 1.5)), hx, f_.get('fascia', '#e9e4d8'), cm(f_.get('fh', 0.0)), str(int(f_.get('posts', 0))), cm(f_.get('r', 0.15)), f_.get('post', '-'), {'round': 'r', 'stone': 't'}.get(f_.get('shape'), 's'), f_.get('frame', '-'), cm(f_.get('cut0', 0)), cm(f_.get('cut1', 0)), cm(f_.get('bay', 0)), cm(f_.get('first', 0)))),
                       'awning': lambda: ';'.join((cm(f_.get('drop', 0.7)), cm(f_.get('out', 1.0)), hx, cm(f_.get('strip', 0.2)), 's' if f_.get('seams') else '')),
                       'gable': lambda: ';'.join((cm(f_['y0']), str(int(round(100 * f_.get('top', 0.8)))), hx, f_.get('edge', '-'))),
                       'pillar': lambda: ';'.join(({'round': 'r', 'stone': 't'}.get(f_.get('shape'), 's'), hx, cm(f_.get('d', f_.get('w', 0.6)) / 2)))}[f_['kind']]()
                put_(f_['kind'], mx, mz, f_.get('facing', 0), float(f_['y1']) * 100, wd * 100, txt, None)
            sc = ps.get('screen')
            if sc and mine(r, ((sc['from'][0] + sc['to'][0]) / 2, (sc['from'][1] + sc['to'][1]) / 2)):
                (ax, az), (bx, bz) = sc['from'], sc['to']; x, z = (ax + bx) / 2, (az + bz) / 2; i, j = int(math.floor(x / T)), int(math.floor(z / T)); t = tiles.get((i, j))
                if t is None: continue
                t.setdefault('sk', []).append([THING_KIND['screen'], int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), int(round(math.degrees(math.atan2(bz - az, bx - ax)))), int(round(float(sc['h']) * 100)), int(round(math.hypot(bx - ax, bz - az) * 100)), '%d' % int(round(float(sc.get('gate', 0)) * 100)), THING_COL.index(sc.get('colour'))])
                A['building parts a row gives: screens · map'] += 1

    def lawn_audit(self, tiles, G, A):
        """(run 6, sides) two audits of the SEEN rows against the buildings' outlines (the tiles' `b` and the hand-built
        places' — amie.json `building.outer`, anza.json `house.outline`): a row the words put in the lawn (`lawn`: the side of
        the street its lot is on) whose place across is not the lawn rule's (lawn_at, 0.3 m); a row's tree, palm, pole or
        small thing whose point lies inside an outline. Both want 0 (checks.mjs tests the second on the tiles as built)."""
        outl = []
        for (i, j), t in tiles.items():
            for b in t.get('b', []):
                q = [(i * T + b[k] / 10, j * T + b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]
                if len(q) >= 3: outl.append(SPolygon(q).buffer(0))
        for f, path in (('amie.json', ('building', 'outer')), ('anza.json', ('house', 'outline'))):
            o = json.load(open(os.path.join(HERE, '..', f)))
            for k in path: o = o[k]
            outl.append(SPolygon(o).buffer(0))
        tree = STRtree(outl)
        rows = [q for sec in ('trees', 'things') for q in SEEN.get(sec, ())]
        pts = [q['at'] for q in rows] + [e['at'] for r in SEEN.get('street_trees', ()) for e in (r.get('at') or ()) if e and e.get('at')] + [q['at'] for q in SEEN.get('poles', ())]
        inside = [p for p in pts if any(outl[i].contains(SPoint(p)) for i in tree.query(SPoint(p)))]
        A['audit: a SEEN row\'s tree, palm, pole or small thing inside a building\'s outline · map'] = len(inside)
        off = 0
        for q in rows:
            if not q.get('lawn'): continue
            r = lawn_at(G, [outl[i] for i in tree.query(SPoint(q['at']).buffer(35.0))], q['at'][0], q['at'][1], q['lawn'], foot=q.get('foot'))
            ew = q['lawn'] in ('n', 's')
            if r is None or abs((r[2][1] - q['at'][1]) if ew else (r[2][0] - q['at'][0])) > 0.3: off += 1; print('  a row off its lawn rule:', q['at'], q['lawn'], r and [round(v, 2) for v in r[2]], flush=True)
        A['audit: a row the words put in the lawn, not midway between the walk\'s back and the face (lawn_at) · map'] = off
        A['rows the words put in the lawn (the lawn rule) · map'] = sum(1 for q in rows if q.get('lawn'))

    def piers(self, tiles, P, q, A, G):
        """(run 6, sides) a closing row's `piers` {h m, w m (square), colour (THING_COL), every m, light (a ball light on
        each)}: one at each end of the line as laid and between at about `every` along it — the tiles' small things (`sk`
        kind 9: a square pier with a cap, the ball on top when `light`). Any closing row may carry them; built once here."""
        pr = q.get('piers')
        if not pr or len(P) < 2: return
        L = [0.0]
        for a, b in zip(P, P[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        if L[-1] < 0.5: return
        ax_ = 0 if abs(P[-1][0] - P[0][0]) >= abs(P[-1][1] - P[0][1]) else 1      # (run 7: `at` — the piers' places SEEN, by x on a line that runs east-west (z on one north-south); `every` then fills
        def along(v):                                                             #  the gaps wider than 1.5 × every and beyond the outer ones to the run's ends: those GUESSED)
            for i in range(len(P) - 1):
                a0, b0 = P[i][ax_], P[i + 1][ax_]
                if (v - a0) * (v - b0) <= 0 and a0 != b0: return L[i] + (L[i + 1] - L[i]) * (v - a0) / (b0 - a0)
            return None
        if pr.get('at'):
            ev = pr.get('every'); D = sorted(d for d in (along(v) for v in pr['at']) if d is not None)
            if not D and not ev: return
            if ev:
                if not D: D = [L[-1] * m / max(1, int(round(L[-1] / ev))) for m in range(max(1, int(round(L[-1] / ev))) + 1)]
                else:
                    F = []
                    for a0, b0 in zip(D, D[1:]):
                        k_ = int(round((b0 - a0) / ev)) if b0 - a0 > 1.5 * ev else 1
                        F += [a0 + (b0 - a0) * j / k_ for j in range(1, k_)]
                    d = D[0] - ev
                    while d > 0.3: F.append(d); d -= ev
                    d = D[-1] + ev
                    while d < L[-1] - 0.3: F.append(d); d += ev
                    A['closes: piers between and beyond the seen ones (every, guessed) · map'] += len(F); D = sorted(D + F)
            ds = D
        else:
            n = max(1, int(round(L[-1] / float(pr.get('every', 3.0))))); ds = [L[-1] * m / n for m in range(n + 1)]
        for d in ds:
            s_ = next((i for i in range(len(L) - 1) if L[i + 1] >= d - 1e-9), len(L) - 2)
            a, b = P[s_], P[s_ + 1]; u = (d - L[s_]) / ((L[s_ + 1] - L[s_]) or 1)
            x, z = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; fa = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            if G.why(x, z, THING_R['pier']):                                      # (a pier at a run's end by a drive: slid along the line, inward, until it stands clear — up to 1.5 m; else left out)
                ux_, uz_ = (b[0] - a[0]) / ((L[s_ + 1] - L[s_]) or 1), (b[1] - a[1]) / ((L[s_ + 1] - L[s_]) or 1); sg = 1 if d < L[-1] / 2 else -1
                for k_ in range(1, 16):
                    if not G.why(x + ux_ * sg * 0.1 * k_, z + uz_ * sg * 0.1 * k_, THING_R['pier']): x, z = x + ux_ * sg * 0.1 * k_, z + uz_ * sg * 0.1 * k_; A['closes: piers slid clear of a roadway · map'] += 1; break
                else: A['closes: piers left out (no room) · map'] += 1; continue
            i, j = int(math.floor(x / T)), int(math.floor(z / T)); t = tiles.get((i, j))
            if t is None: continue
            t.setdefault('sk', []).append([THING_KIND['pier'], int(round((x - i * T) * 10)), int(round((z - j * T) * 10)), int(round(fa)), int(round(float(pr['h']) * 100)), int(round(float(pr.get('w', 0.45)) * 100)), 'light' if pr.get('light') else '', THING_COL.index(pr.get('colour'))])
            A['closes: piers · map'] += 1

    def closes(self, tiles, G, incor, A):
        """(run 4, sides) WHAT CLOSES A FRONT along a walk's back: frontage_seen.json `closes` rows {street, side (n s e w: the
        side of the street it stands on), from, to (points on the street's line), kind (CLOSE_KIND), h m, colour (CLOSE_COL),
        base m (its foot raised: a fence on a retaining wall), src}. From the street's line out to that side, the first
        walk's back is found every 0.5 m between the two points; the closing stands 0.15 m behind it, open where no walk
        is found (a drive's apron, a crossing) — laid and tested as the map's barriers (lay_line). No row: nothing."""
        rows = [q for q in SEEN.get('closes', ()) if SIDES_ON]
        for q in rows:
            if q.get('lines'):                                                   # (w31: a hedge in many lengths, read off the aerial picture: each a line on the map; `wide`: how wide a hedge is, in tilework.js's thousands of its height)
                for P in q['lines']: self.lay_line(tiles, [tuple(p_) for p_ in P], CLOSE_KIND[q['kind']] + 32 * CLOSE_COL.index(q.get('colour')), close_h(q) + 100.0 * round(10 * q.get('wide', 0)), G, incor, A, 'closes'); self.closed.append(SLine(P)); A['closes: lengths read off the aerial picture, m · map'] += round(SLine(P).length, 1)
                continue
            if q.get('line') and q.get('behind'):                                # (w28: a wall, a fence or a hedge measured in a picture from the street: a line on the map; where it falls on the walk as the world has it, it stands right behind that)
                from geom import resample
                out_ = []
                for x, z in resample([tuple(p_) for p_ in q['line']], 2.0):
                    w_ = G.walk_near(x, z, 4.0)
                    if w_:
                        (kx, kz), (hx, hz), _ = w_; l_ = math.hypot(hx - kx, hz - kz)
                        if l_ > 0.3:
                            ex, ez = (hx - kx) / l_, (hz - kz) / l_; d_ = (x - hx) * ex + (z - hz) * ez
                            if d_ < 0.15: x += ex * (0.15 - d_); z += ez * (0.15 - d_)
                    out_.append((x, z))
                if len(out_) >= 2 and SLine(out_).length > 0.5:
                    self.closed.append(SLine(out_)); A['closes: measured from the street, m · map'] += round(SLine(out_).length, 1)
                    self.lay_line(tiles, out_, CLOSE_KIND[q['kind']] + 32 * CLOSE_COL.index(q.get('colour')) + 1024 * int(round(q.get('base', 0.0) * 10)), close_h(q), G, incor, A, 'closes')
                continue
            if q.get('line'):                                                    # (run 5: a closing at points the row gives — a gate set back across its drive, the wall's returns to it: laid as given, the drive is its place)
                k = CLOSE_KIND[q['kind']] + 32 * CLOSE_COL.index(q.get('colour')) + 1024 * int(round(q.get('base', 0.0) * 10)); P = [tuple(p_) for p_ in q['line']]
                mx, mz = P[0]; i, j = int(math.floor(mx / T)), int(math.floor(mz / T)); t = tiles.get((i, j))
                near = self.corridor is not None and self.corridor.contains(SPoint(mx, mz))
                if t is not None: t.setdefault('bl', []).append([k + (16 if near else 0), int(round(close_h(q) * 10))] + [v for x, z in P for v in (int(round((x - i * T) * 10)), int(round((z - j * T) * 10)))]); A['closes: at given points (gates, returns) · map'] += 1
                self.piers(tiles, P, q, A, G)
                continue
            (ax, az), (bx, bz) = q['from'], q['to']; L = math.hypot(bx - ax, bz - az)
            if L < 0.5: continue
            ux, uz = (bx - ax) / L, (bz - az) / L; nx, nz = {'n': (0, -1), 's': (0, 1), 'e': (1, 0), 'w': (-1, 0)}[q['side']]
            k = CLOSE_KIND[q['kind']] + 32 * CLOSE_COL.index(q.get('colour')) + 1024 * int(round(q.get('base', 0.0) * 10))
            run, last = [], None
            def lay():
                if len(run) >= 2: self.closed.append(SLine(run))
                if len(run) >= 2: self.lay_line(tiles, list(run), k, close_h(q), G, incor, A, 'closes'); A['closes: m laid · map'] += round(math.hypot(run[-1][0] - run[0][0], run[-1][1] - run[0][1]), 1)
                if len(run) >= 2: self.piers(tiles, list(run), q, A, G)
                run.clear()
            for i in range(int(L / 0.5) + 1):
                x, z = ax + ux * 0.5 * i, az + uz * 0.5 * i; wb = G.walk_back(x, z, nx, nz, 25.0)
                if wb is None or (last is not None and math.hypot(wb[0] - last[0], wb[1] - last[1]) > 1.5): lay(); last = None
                if wb is None: continue
                o_ = 0.15 + float(q.get('back', 0.0)); p_ = (wb[0] + nx * o_, wb[1] + nz * o_); run.append(p_); last = wb   # (`back`: m further behind the walk's back — a wall at a bank's top)
            lay()
            A['closes: rows · map'] += 1

    def backs(self, tiles, G, incor, A):
        """E: along a main street the stretch SEEN gives `backs` for, the line at the back of its walk along plots of homes
        that turn their backs to it (their nearest street is another) — a wall, a fence or a hedge as seen there, GUESSED;
        not where the map has a barrier within 4 m"""
        W = self.W; KB = {'block wall': 0, 'ivy wall': 5, 'picket fence': 2, 'hedge': 4}
        mapped = [SLine(W.pts(nd)) for wid, (tg, nd) in W.ways.items() if tg.get('barrier') in ('wall', 'fence', 'hedge', 'retaining_wall') and len(W.pts(nd)) > 1] + self.closed
        mt = STRtree(mapped) if mapped else None
        homes = [r for r in self.rows if r.get('built')]
        ht = STRtree([r['g'] for r in homes]) if homes else None
        for st, idx in self.stretch_lines:
            for side_key, side in st['sides'].items():
                if not side.get('backs') or side['backs'] not in KB: continue
                kb = 6 if side.get('white_fence') else KB[side['backs']]
                along = {0, 9, 14, 1} | {SEEN_KIND[k] for k in side.get('kinds', []) if k in SEEN_KIND}   # (the plots it lines: homes, and the kinds SEEN there — Nash's shed behind its block wall)
                for i in idx:
                    cls = self.rst[i][0]
                    if cls not in MAIN: continue
                    seg = self.rs[i]; L = seg.length
                    if L < 4: continue
                    (ax, az), (bx, bz) = seg.coords[0], seg.coords[-1]; ux, uz = (bx - ax) / L, (bz - az) / L
                    for sgn in (1, -1):                                         # right (+1) and left of the way
                        nx, nz = -uz * sgn, ux * sgn
                        sname = ('e' if nx > 0 else 'w') if abs(nx) > abs(nz) else ('s' if nz > 0 else 'n')
                        if side_key not in ('both', sname): continue
                        run = []
                        d = 0.0
                        while d <= L:
                            x, z = ax + ux * d, az + uz * d
                            wb = G.walk_back(x, z, nx, nz, 30.0)
                            ok = False
                            if wb is not None:
                                px, pz = wb[0] + nx * 0.35, wb[1] + nz * 0.35
                                hs = [homes[k] for k in ht.query(SPoint(px + nx * 12, pz + nz * 12).buffer(10.0))] if ht else []
                                h = next((hm for hm in hs if hm['kind'] in along and hm['g'].distance(SPoint(px, pz)) < 22), None)
                                if (h is not None or side.get('continuous')) and not (mt and any(mapped[k].distance(SPoint(px, pz)) < 4.0 for k in mt.query(SPoint(px, pz).buffer(4.0)))) \
                                        and not G.why(px, pz, 0.15) and not any(hm['g'].distance(SPoint(px, pz)) < 0.5 for hm in hs):
                                    ok = True
                            if ok: run.append((px, pz))
                            elif len(run) >= 2: self.lay_line(tiles, run[:], kb, side.get('backs_h', 1.8), G, incor, A, 'the backs of homes, GUESSED by stretch'); run = []
                            else: run = []
                            d += 3.0
                        if len(run) >= 2: self.lay_line(tiles, run[:], kb, side.get('backs_h', 1.8), G, incor, A, 'the backs of homes, GUESSED by stretch')


class Ground:
    """the streets as the tiles draw them (round 7 survey's tools/w7_standing.py, the same reading): roadways (k 0/1, the
    paving where streets meet o, the paved ribbons r 0/1), decks (f, at any height — a thing under a deck is not placed
    by these builders), walks (k 3: kerb edge A, back edge B)"""
    def __init__(self, tiles):
        roads, decks, walks, drives, strips = [], [], [], set(), []
        def quads(A, B):
            out = []
            for i in range(len(A) - 1):
                p = SPolygon([A[i], B[i], B[i + 1], A[i + 1]])
                if not p.is_valid: p = p.buffer(0)
                if p.area > 0.01: out.append(p)
            return out
        for (ti, tj), t in tiles.items():
            ox, oz = ti * T, tj * T
            for k in t.get('k', []):
                kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
                for i in range(n):
                    x += k[1 + 4 * i]; z += k[2 + 4 * i]
                    A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
                if kind in (0, 1): roads.extend(quads(A, B))
                elif kind == 3:
                    for i in range(n - 1):
                        q = quads(A[i:i + 2], B[i:i + 2])
                        if q: walks.append((q[0], SLine(A[i:i + 2]), SLine(B[i:i + 2])))
            for k in t.get('ks', []):                                                # (w31: the strip between kerb and walk: a hedge may stand in it)
                n = (len(k) - 1) >> 2; A, B = [], []; x = z = 0
                for i in range(n):
                    x += k[1 + 4 * i]; z += k[2 + 4 * i]
                    A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
                strips.extend(quads(A, B))
            for o in t.get('o', []):
                P = [(ox + o[1 + 2 * i] / 10, oz + o[2 + 2 * i] / 10) for i in range((len(o) - 1) >> 1)]
                if len(P) >= 3:
                    p = SPolygon(P); p = p if p.is_valid else p.buffer(0)
                    if p.area > 0.01: roads.append(p)
            for r in t.get('r', []):
                if r[1] == 2: continue
                P = [(ox + r[2 + 2 * i] / 10, oz + r[3 + 2 * i] / 10) for i in range((len(r) - 2) >> 1)]
                if len(P) >= 2:
                    g = SLine(P).buffer(r[0] / 10, cap_style=2)
                    if g.area > 0.01:
                        roads.append(g)
                        if r[1] == 1: drives.add(len(roads) - 1)                # (B0c: a drive or a lot's aisle — crossed on foot, no street)
            for fs in t.get('f', []):
                n = (len(fs) - 6) >> 2
                if n < 2: continue
                wl, wr = fs[2] / 10, fs[3] / 10
                X = [ox + fs[6 + 4 * i] / 10 for i in range(n)]; Z = [oz + fs[7 + 4 * i] / 10 for i in range(n)]
                for i in range(n - 1):
                    seg = SLine([(X[i], Z[i]), (X[i + 1], Z[i + 1])])
                    if seg.length > 0.01: decks.append(seg.buffer((wl + wr) / 2 + 0.5, cap_style=2))
        self.roads, self.decks, self.walks, self.drives, self.strips = roads, decks, walks, drives, strips; self.st = STRtree(strips) if strips else None
        self.rt = STRtree(roads) if roads else None; self.dt = STRtree(decks) if decks else None; self.wt = STRtree([w[0] for w in walks]) if walks else None
    def why(self, x, z, r, walk=True):
        """why a thing of radius r may not stand at (x, z): on or within 0.45 m + r of a roadway (AASHTO's 1.5 ft from the
        kerb's face), under or on a deck, or on a walk leaving less than 1.2 m clear beside it (PROWAG R302.3) — None: it may"""
        p = SPoint(x, z)
        for i in (self.rt.query(p.buffer(r + 0.45)) if self.rt else ()):
            if self.roads[i].distance(p) < r + 0.45: return 'roadway'
        for i in (self.dt.query(p.buffer(r)) if self.dt else ()):
            if self.decks[i].distance(p) < r: return 'deck'
        if walk:
            for i in (self.wt.query(p) if self.wt else ()):
                g, A, B = self.walks[i]
                if g.contains(p) and max(A.distance(p), B.distance(p)) - r < 1.2: return 'walk'
        return None
    def settle(self, x, z, r):
        """the nearest point within 4 m where it may stand (the map's own point first)"""
        if not self.why(x, z, r): return x, z, None
        for d in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0):
            for k in range(16):
                a = k * math.pi / 8; X, Z = x + math.cos(a) * d, z + math.sin(a) * d
                if not self.why(X, Z, r): return X, Z, None
        return x, z, 'no room'
    def line_bad(self, a, b, tol=0.3):
        """a piece of wall or fence that runs over a roadway, a deck or a walk for more than tol metres (laid with 0.2,
        audited with 0.3: the tiles keep decimetres)"""
        s = SLine([a, b])
        for i in (self.rt.query(s) if self.rt else ()):
            if self.roads[i].intersection(s).length > tol: return 'roadway'
        for i in (self.dt.query(s) if self.dt else ()):
            if self.decks[i].intersection(s).length > tol: return 'deck'
        for i in (self.wt.query(s) if self.wt else ()):
            h = self.walks[i][0].buffer(-0.05).intersection(s)
            if h.length > tol and self.st is not None:
                for k in self.st.query(h): h = h.difference(self.strips[k].buffer(0.02))
            if h.length > tol: return 'walk'
        return None
    def walk_near(self, x, z, m):
        """the walk nearest (x, z) within m: its kerb's nearest point, the back edge's point across from it, its direction"""
        p = SPoint(x, z); best = None
        for i in (self.wt.query(p.buffer(m)) if self.wt else ()):
            g, A, B = self.walks[i]; d = g.distance(p)
            if d < m and (best is None or d < best[0]): best = (d, i)
        if best is None: return None
        g, A, B = self.walks[best[1]]
        ka = A.interpolate(A.project(p)); kb = B.interpolate(B.project(ka))
        (a0, a1) = A.coords[0], A.coords[-1]; L = math.hypot(a1[0] - a0[0], a1[1] - a0[1]) or 1
        return (ka.x, ka.y), (kb.x, kb.y), ((a1[0] - a0[0]) / L, (a1[1] - a0[1]) / L)
    def walk_back(self, x, z, nx, nz, m):
        """from a street's line, across (nx, nz): the back edge of the first walk met within m"""
        s = SLine([(x, z), (x + nx * m, z + nz * m)]); best = None
        for i in (self.wt.query(s) if self.wt else ()):
            g, A, B = self.walks[i]
            if not g.intersects(s): continue
            q = B.intersection(s)
            if q.is_empty or q.geom_type != 'Point': continue
            d = math.hypot(q.x - x, q.y - z)
            if best is None or d < best[0]: best = (d, (q.x, q.y))
        return best[1] if best else None



def is_palm(tg):
    """a tree the map says is a palm (its genus, species, leaf type or taxon)"""
    return any('palm' in (tg.get(k) or '').lower() or (tg.get(k) or '').lower() in ('washingtonia', 'phoenix', 'syagrus', 'arecaceae') for k in ('genus', 'species', 'leaf_type', 'taxon', 'genus:en', 'species:en', 'leaf_cycle_type'))


def poles_of(W):
    """D: THE one place utility poles are read from — every `power=pole` (and `power=tower`) of the map, with the line it
    carries: [(node id, x, z, 'tower' | 'pole', voltage or None, [(way id, index along it)])]. Worker `poles` hangs its
    street lights on the `pole` ones (round 7 brief)."""
    on = collections.defaultdict(list)
    for wid, (tg, nd) in W.ways.items():
        if tg.get('power') in ('line', 'minor_line', 'cable') and tg.get('location') != 'underground':
            for k, n in enumerate(nd): on[n].append((wid, k))
    out = []
    for n, tg in W.ntag.items():
        if tg.get('power') in ('pole', 'tower') and n in W.xz:
            x, z = W.xz[n]; volt = None
            for wid, k in on.get(n, ()):
                v = W.ways[wid][0].get('voltage', '')
                if v.split(';')[0].isdigit(): volt = max(volt or 0, int(v.split(';')[0]))
            out.append((n, x, z, tg['power'], volt, on.get(n, [])))
    return out
