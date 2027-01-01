#!/usr/bin/env python3
"""Turns OpenStreetMap extracts into the data of the South Bay world: its tiles and the paths a car drives.

usage: python3 world.py <out dir> <extract.osm> [more.osm …]
       (extracts: the OSM API's /map?bbox=…, about a square kilometre or two each; ways are whole in each, so
        overlapping extracts merge cleanly)

       The five extracts of 26/11/2026 (bbox = west,south,east,north):
         -118.4010,33.9175,-118.3760,33.9345 · -118.4075,33.9345,-118.3715,33.9406 · -118.4075,33.9129,-118.3715,33.9175
         -118.4075,33.9175,-118.4010,33.9345 · -118.3760,33.9175,-118.3715,33.9345
       then: python3 world.py ../world *.osm

Writes  <out>/tiles/<i>_<j>.json   one per 500 m square that holds anything (see TILE below)
        <out>/index.json           which tiles exist, and the counts
        <out>/routes.json          the routes (see route() below)
        ../../esa-el-segundo-2015/streets.js   the streets of the hotel place's ground, for that place's own page: the
                                   same tiles cut to it, with nothing but streets in them, and the lanes its cars keep
Data (c) OpenStreetMap contributors, ODbL.

Metres: x east, z south, y up; the origin is 33.92290 N, 118.39500 W — the frame of places/esa-el-segundo-2015, which
this world holds as a site. What that place draws itself — the buildings, lots and service ways whose points' mean
lies in its box (the rule of its own data/osm2js.py) — is left out of the tiles; the world loads the place there
instead. The STREETS of the box are the world's all the same: one set of rules lays out every street (streets.py),
and the place draws none of its own (its town.js) — not on its own page either, which gets these streets from here.

Everything about the streets that needs the whole network is worked out here and in streets.py — lanes and their
lines, where roads meet, crosswalks, limit lines, arrows, kerbs, gutters, walks, round corners, driveways, medians,
where the signal poles, the stop signs, the lights and the street trees stand — so that the page only has to turn
lines into triangles.

TILE (lengths in decimetres, local to the tile's north-west corner; angles in degrees):
  b  [[height, kind, x,z,…]]        buildings (outline, positive shoelace in x,z). kind: 0 house 1 apartments 2 glass
                                    tower 3 office 4 industrial 5 retail 6 parking structure 7 hotel 8 open roof
                                    (round 7, frontage.py KINDS: 9 terraced home 10 strip mall 11 petrol kiosk 12 big
                                    store 13 utility shed 14 garage 15 plain); height: the eaves'
  bx [[roof, pitch, roof rgb, wall rgb, storeys, front, seed, flags, setback, board, boards, land use]]   beside each b, one
                                    for one: its facts (frontage.py tile_row)
  nm [[text, colour, along]]        the names on the boards (bx's board, boards: which)
  sl [[x, z, dx, dz, lx, lz, n]]    a lot's stalls, in CENTIMETRES: n lines across, the first from (x, z) along (lx, lz), each
                                    next one (dx, dz) on (round 7)
  py [[x, z, a, colour, 'A|B|…']]   pylon signs listing names · pw, pl, bl, bs: power towers and poles, wires, walls /
                                    fences / hedges, bus stops (frontage.py things; tilework.js reads them)
  g  0 | 1                          what lies under everything where nothing else says: 0 paved lots 1 yards
  u  [[kind, x,z,…]]                land use, under the areas: 0 works, offices, shops (paved) 1 homes (yards)
  a  [[kind, x,z,…]]                areas: 0 parking lot 1 green 2 concrete 3 bare ground 4 water
                                    (+ 32: a car park's ground laid over the yards and the greens round it, lot_ground)
  r  [[halfwidth, kind, x,z,…]]     paved ribbons along a centre line: kind 1 service way 2 runway/taxiway
  k  [[kind, lx,lz, wx,wz, …]]      the streets' strips, in CENTIMETRES: for each point the left edge (the first as it
                                    is, the others as the step from the one before) and the step across to the right
                                    edge, looking along the list. kind: 0 a street · 1 a street in the hotel place's
                                    box (it lies 2 cm higher, as that place's lots are fitted to) · 3 a walk · 5 a
                                    driveway's apron · 6 half of a paved median · 7 half of a planted one. Of 3, 5, 6, 7
                                    the left edge is the kerb; a walk's and an apron's gutter lies beyond it, in the road
  o  [[kind, x,z,…]]                outlines: the paving where roads meet (kind as k: 0 or 1)
  c  [[n, x,z, dx,dz, …]]           the round corners of the walks, in CENTIMETRES: the outline's first point and the
                                    steps to the others; its first n points are the kerb (from where one street's kerb
                                    ends, round the arc, to where the next one's begins), the rest the walk's back edge
  m  [[type, width_cm, x,z,…]]      painted lines, in CENTIMETRES: 0 yellow 1 white 2 white, broken 12 ft in 48
                                    3 a crosswalk's bars 4 yellow, broken 12 in 48 5 white, broken 7 ft in 24
                                    6 yellow, broken 7 in 24
  tr [[…]]                          the lanes the other cars drive, from crossing to crossing (traffic.py's head has the row)
  tx [[…]]                          which of them lie on one another (tools/traffic-bench.mjs laps)
  y  [[kind, x_cm, z_cm, degrees]]  painted figures, read by traffic travelling that way: 0 left arrow 1 through
                                    2 right 3 left + through 4 through + right 5 the word STOP 6 left + right
                                    8 the yellow pad at a corner
  e  [[kind, height, halfwidth, x,z,…]]   decks in the air: 0 a track of the light rail 1 a road bridge
  pn, pc                            how many trees at the end of `p` stand on the freeways' banks (roadside.py), and how many before those were
                                    read off the aerial picture along his streets (canopy.py)
  ac                                how many of the areas at the end of `a` are what that picture shows the ground covered with (cover.py)
  fo [which f, from, to, …]         where one may go in and out of a freeway's carpool lane: the points of that deck between which its line is broken
  fl, pf                            the lights beside a freeway (signs.py) · the light railway's platforms (stations.py)
  p  [[type, x, z, a, s]]           things: 0 tree (s: crown radius; a: its kind) 1 palm (s: height) 2 street light (a: the way
                                    its arm reaches) 4 stop sign (a: the way it faces) 5 a parked car (a: the way its
                                    nose points; s: which colour)
  q  [[x, z, a, height, kind]]      the piers under the decks (a: along the deck; kind as e), none standing in a road
  qd [which q, how deep (dm), …]    those of them whose foot stands in a cut's planted slope: their columns go down to the cut's floor
  s  [[x, z, a, arm, group, junction, name?]]   signal poles: a = the way the traffic it governs travels; the arm reaches
                                    to that traffic's left; group 0 north–south 1 east–west; name: the street-name blade
                                    on its arm, a number in the tile's `sn` (the cross street's words, plain capitals)
  sn [words, …]                     the street-name blades' words of this tile's signal poles

Roads bend. The map draws a bend as a few straight strokes; before anything is made of the roads, World.curve eases
each road's line into a curve (no point of it moved further than a metre; where roads meet nothing moves).

ROUTE (routes.json holds a list of them). A route is not the lane's line but what a car's back axle traces when the
car is driven along that line (drive_line) — so the page gets a heading and a curvature that are a car's, and not
differences between the points of a line, which made the car twitch on a straight street. Lengths along: metres of
the path.
  pts       [x,z,…]                 the path, a point every half metre, in millimetres (the world's frame)
  hd        [h,…]                   the heading at each point, 1e-5 rad (atan2(dz, dx), running on past ±180°)
  k         [k,…]                   the curvature at each point, 1e-6 per metre (+ bends to the right)
  lim       [[from, m/s]]           the speed each stretch allows
  band      [[from, left, right]]   the room a hand on the wheel has: metres to either side of the path
  ctl       [[at, kind, controller, group]]   where the car stands for a signal (kind 0) or a stop sign (1): its
                                    bumper half a metre short of the line
  turns     [[from, to, ±1, at]]    where an indicator blinks (+1 right); at: where the turn itself begins
  names     [[from, street]]
  straight  [[from, to]]            where the street is straight: the lane's own line turns by no more than 0.6° within
                                    20 m either way. There the wheel is held still — checks.mjs holds the drive to it.
  stray                             the furthest the path leaves the lane's line, metres

index.json also holds `streets`: what streets.py counted of what it laid out (crossings, crosswalks from the map and
by the rule, limit lines, corners, kerb…) and of what must never be (a limit line inside a crosswalk, a corner whose
outline crosses itself…) — places/south-bay/checks.mjs holds the tiles to it.
"""
import sys, os, re, math, time, json, heapq, bisect, hashlib, collections, subprocess, tempfile, xml.etree.ElementTree as ET

LAT0, LON0 = 33.92290, -118.39500
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
T = 500.0
GRID = 100                                                                        # a deck's points (`f`): to the centimetre, written as decimetres with a digit after the point
dm = lambda v: int(v // (GRID // 10)) if v % (GRID // 10) == 0 else round(v * 10 / GRID, 1)
LANE = 3.4
FWY_LANE, FWY_SH = 3.66, {'motorway': (2.4, 3.0), 'motorway_link': (1.2, 2.4), 'trunk_link': (1.2, 2.4)}   # a freeway's lane (12 ft); its shoulders, inside and outside (Caltrans HDM 307: 10 ft outside; 4–10 ft inside)
def deck_lane(F):
    """(w28) how wide the lanes of a deck of the tiles are, metres: in its flags above bit 8, centimetres, where they are not 12 ft"""
    return (F[1] >> 8) / 100 if F[1] >> 8 else FWY_LANE
def carpool_asphalt(r):
    """(w28) does a freeway's first lane lie on the old median, paved with asphalt beside lanes of concrete (freeway.json `mainlines`)? Where the lanes were seen; on a bridge all is concrete"""
    q = XS.main_row(r['tg'])
    if not q or not q.get('carpool_asphalt') or r['tg'].get('bridge') not in (None, 'no') or not r.get('xs') or r['xs']['surface'] == 'asphalt': return False
    x, z = r['p'][len(r['p']) // 2]
    if z < q.get('asphalt_from', -1e9): return False
    return min(ST.seg_dist((x, z), a, b)[0] for a, b in zip(q['barrier'], q['barrier'][1:])) < 16.0
def last_lane_asphalt(r):
    """(w41) is a freeway's last lane one that was added beside the old lanes of concrete, of asphalt: a lane to join on, one that opens before an exit (freeway.json `mainlines`, `concrete`: how many lanes the concrete is wide)"""
    q = XS.main_row(r['tg'])
    if not q or not q.get('concrete') or r['tg'].get('bridge') not in (None, 'no') or not r.get('xs') or r['xs']['surface'] == 'asphalt': return False
    p = r['p']; x, z = p[len(p) // 2]; z0, z1, n = q['concrete']['z'][0], q['concrete']['z'][1], q['concrete']['lanes']; d = 'S' if p[-1][1] > p[0][1] else 'N'
    if not z0 < z < z1 or min(ST.seg_dist((x, z), a, b)[0] for a, b in zip(q['barrier'], q['barrier'][1:])) > 16.0: return False
    return r['lanes'] > next((m for d_, a, b, m in q['concrete']['rows'] if d_ == d and a <= z <= b), n)
MORE_BOXES = []                           # 1 km blocks built beyond the world's box (main: blocks.txt)
FEET = {}                                                                         # road id → (its foot at its start, at its end), m: set from heights.py's solve
HT_UP = 0.15                              # a road higher than this anywhere is a structure (or lower: a tunnel and its open cuts — the world has ground below 0)
def lane_of(r): return XS.DATA['dive']['lane'] if r['tg'].get('dive') else FWY_LANE
def sides_of(r): return (XS.DATA['dive']['left'], XS.DATA['dive']['right']) if r['tg'].get('dive') else FWY_SH.get(r['cls'], (1.2, 2.4))   # how wide the paving beside an expressway's lanes is, left and right (w47: in a street's own cut as measured)
def off_(h): return abs(h)                                                        # (how far off the ground: up, or down into a cut)
def toward0(v, h): return max(0.0, v) if h >= 0 else min(0.0, v)                 # (brought towards the ground, never past it)
COVER_TOL = 0.005                         # m: a tunnel is covered where its road lies CLEAR (heights.py) less this under the ground
COVERED_WHOLE = {'44033268': 0.5, '159764829': 0.5}      # (31/12/2026) … and Sepulveda Boulevard's under the airport's runways from one end of its way to the other: in the aerial picture both portals stand in one line where the map's ways end, along the taxiway's edge; the road as the laser survey has it is 6.2–6.6 m down there, and by CLEAR alone the southbound side lay open for its last 14 m with the taxiway over it
def cover_from(r): return -HT.CLEAR + COVERED_WHOLE.get(r['id'].split('#')[0], COVER_TOL)
GROUND_PIECE_MIN = 20.0                   # m: a way cut where it leaves the ground leaves no piece on the ground shorter than this (split_by_height) — as no ramp is cut into a piece shorter than 20 m
HAUDIT = collections.Counter()
ESA_BOX = (-280, 780, -270, 250)          # X0, X1, Z0, Z1 of places/esa-el-segundo-2015/data/osm2js.py
ROAD = {  # class: (lanes when the map does not say: two-way, one-way · metres a second)
    'motorway': (8, 4, 29.0), 'motorway_link': (2, 1, 18.0), 'trunk': (6, 3, 22.0), 'trunk_link': (2, 1, 16.0),
    'primary': (6, 3, 20.1), 'primary_link': (2, 1, 13.0), 'secondary': (4, 2, 17.9), 'secondary_link': (2, 1, 12.0),
    'tertiary': (2, 2, 15.6), 'tertiary_link': (2, 1, 11.0), 'residential': (2, 1, 11.2), 'unclassified': (2, 1, 11.2),
    'living_street': (2, 1, 5.0)}
H_DEFAULT = {'house': 5.5, 'residential': 6.5, 'apartments': 8.5, 'garage': 3.0, 'garages': 3.0, 'roof': 4.5, 'retail': 6.0,
             'commercial': 9.0, 'industrial': 8.0, 'warehouse': 9.0, 'hotel': 12.0, 'office': 15.0}
# (w28) a building the map says nothing more of (building=yes, a shed: no height, no storeys — 3,300 of them, 2,400 under 40 m² in the homes' yards):
# the middle height of the buildings of its size that DO have one in the map (84,000). It was 7 m for all: a yard's shed stood up like a tower
H_BY_AREA = ((40, 3.7), (90, 4.0), (300, 4.6), (800, 5.9), (1e9, 8.4))

def h32(*a): return int(hashlib.md5('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)

from geom import lens, at, sub, keep, unit, right, normals, offset, rdp, ring, clip, clipn, resample, resample_bend
import streets as ST
import standing as SD
# The yellow change interval by the approach's posted (or prima facie) speed, mph → s: CA MUTCD Table 4D-101.b(CA) as
# printed in the 2026 edition's text (Caltrans, read 8/12/2026; "inclusive of the 7 mph added for speeds equal to 30 mph or
# higher and 10 mph for speeds equal to or lower than 25 mph" — the same rule as the 2014 edition's 4D.26 ¶14c, read; the
# 2014 edition's own Table 4D-102(CA) is an image there: not read). T = 1 s + V / (2 · 10 ft/s²).
YELLOW_BY_MPH = {15: 3.0, 20: 3.2, 25: 3.6, 30: 3.7, 35: 4.1, 40: 4.4, 45: 4.8, 50: 5.2, 55: 5.5, 60: 5.9}
YELLOW = {}                               # junction (str) → [group 0, group 1] seconds (index.json `yellow`)
STANDING = {}                            # index.json `standing`: standing.py's audit of everything that stands, and what the placing could not build
CORRIDOR_ROUTES = ('esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c')   # round 7's two routes: the audits' corridor
LIGHT_EVERY = 44.0                       # m between street lights along a walk's run (GUESSED: the map has no highway=street_lamp here; standing.py)
import heights as HT
import decks as DK
import frontage as FR
FRONTAGE = [None]; FRONT_AUDIT = {}                                                               # (the bake's Frontage: its rows, read again in main once the routes are known)
import xsec as XS
import paint as PT
import traffic
from shapely.geometry import Polygon as SPolygon, Point as SPoint, LineString as SLine, box as sbox   # (pip install shapely: where a pier may stand)
from shapely.strtree import STRtree
from shapely.ops import unary_union as shapely_union
from shapely.ops import nearest_points as shapely_near

# ── reading ────────────────────────────────────────────────────────────────────────────────────────────────────────
ROAD_CLASS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'road_class.json')))['rows']   # (B0c) roads the map calls a freeway's ramp (or a freeway) that are streets: by way id, each with its source
ROAD_PAIRS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'road_class.json'))).get('pairs', [])   # (31/12/2026: World.dive_pairs)
CLASS_AUDIT = {'held': [], 'out of date': [], 'not in the map': []}                 # (index.json `road_class`)

JOINED = [('1453831255', '758006799', 'I-405 north before its exit to Hawthorne Blvd: the map cuts off 8.8 m where the exit begins, five lanes and the same arrows on both. Alone, the lanes\' move over by the exit\'s taper was all made within those 8.8 m: a deck 25 m wide lay across the road at 10 degrees, a wedge open at each of its ends in the middle of the lanes, a rail at each')]

class World:
    def __init__(self, files):
        self.nodes, self.ntag, self.ways, self.rels = {}, {}, {}, {}
        for fn in files:
            root = ET.parse(fn).getroot()
            for n in root.findall('node'):
                i = n.get('id'); self.nodes[i] = (float(n.get('lat')), float(n.get('lon')))
                tg = {g.get('k'): g.get('v') for g in n.findall('tag')}
                if tg: self.ntag[i] = tg
            for w in root.findall('way'):
                i = w.get('id'); nd = [x.get('ref') for x in w.findall('nd')]
                if i not in self.ways or len(nd) > len(self.ways[i][1]): self.ways[i] = ({g.get('k'): g.get('v') for g in w.findall('tag')}, nd)
            for r in root.findall('relation'):
                tg = {g.get('k'): g.get('v') for g in r.findall('tag')}
                if tg.get('type') == 'multipolygon' and 'building' in tg:
                    self.rels[r.get('id')] = (tg, [m.get('ref') for m in r.findall('member') if m.get('type') == 'way' and m.get('role') in ('outer', '')])
        for q in ROAD_CLASS:                                                        # (B0c: a road's class held by a row of data against the map's, before anything is made of the roads)
            tg, nd = self.ways.get(q['way'], ({}, []))
            if tg.get('highway') == q['map']: self.ways[q['way']] = (dict(tg, highway=q['class'], **q.get('tags', {})), nd); CLASS_AUDIT['held'].append(q['way'])
            elif tg: CLASS_AUDIT['out of date'].append([q['way'], q['map'], tg.get('highway')]); print(' road_class.json: way %s is `%s` in the map now, not `%s`: its row is out of date, not used' % (q['way'], tg.get('highway'), q['map']), flush=True)
            else: CLASS_AUDIT['not in the map'].append(q['way'])
        self.join()
        self.as_built()
        self.cut_ways()
        self.xz = {i: ((lo - LON0) * KX, -(la - LAT0) * KZ) for i, (la, lo) in self.nodes.items()}
        self.seen_lines()
        self.read_lines()
        self.links_seen()
        self.carpool_lanes()
        self.freeway_lines()
        self.before_lights()
        self.eased = self.curve()
        self.terminals_seen()
        self.dive_pairs()
    def as_built(self):
        """(i6) the buildings where the map and what was SEEN differ (frontage_seen.json): `built` rows, a building the map does not have, by its outline; a `buildings`
        row with an `outline` (the map's own takes in the roof over the walk: the walls stand where they were seen) or with `gone` (it was not there). Said to the map
        itself, before anything is made of it, so that every part of the bake sees the same building."""
        if not SIDES_ON: return
        def ringed(wid, P):
            nd = []
            for k, (x, z) in enumerate(P): self.nodes['%s.%d' % (wid, k)] = (LAT0 - z / KZ, LON0 + x / KX); nd.append('%s.%d' % (wid, k))
            return nd + nd[:1]
        n = collections.Counter()
        for q in SIDES.get('built', ()): self.ways[q['id']] = (dict(q['tags']), ringed(q['id'], q['outline'])); n['built'] += 1
        for wid, row in SIDES.get('buildings', {}).items():
            if row.get('gone') and wid in self.ways: del self.ways[wid]; n['gone'] += 1
            elif row.get('outline') and wid in self.ways: self.ways[wid] = (self.ways[wid][0], ringed(wid, row['outline'])); n['outline'] += 1
        if n: print(' buildings as seen, over the map\'s: %s' % dict(n), flush=True)
    def dive_pairs(self):
        """(31/12/2026) a two-way street that goes down under a freeway (road_class.json `pairs`): from where it leaves the ground to where it is back on it, two roadways of one direction each, side by side,
        built as an expressway's are — a deck in a cut of its own (their depth: deck_heights.json, by the two new ways' names). W 120th Street under I-405: laid flat it had the freeway go four metres too high over it"""
        for q in ROAD_PAIRS:
            if any(w not in self.ways for w in q['ways']): print(' road_class.json `pairs`: %s not in the map' % q['ways'], flush=True); continue
            N = []
            for w in q['ways']: nd = [n for n in self.ways[w][1] if n in self.xz]; nd = nd[::-1] if N and nd[-1] == N[-1] else nd; assert not N or nd[0] == N[-1], q['ways']; N += nd if not N else nd[1:]
            if self.xz[N[0]][0] > self.xz[N[-1]][0]: N = N[::-1]                          # (west to east)
            P = [self.xz[n] for n in N]; cl = lens(P); tg = self.ways[q['ways'][0]][0]; ends = []
            for k, d in enumerate(q['from_to']):
                n = '%s.p%d' % (q['id'], k); (x, z), i = at(P, cl, d); self.xz[n] = (x, z); self.nodes[n] = (LAT0 - z / KZ, LON0 + x / KX); ends.append((d, n))
            (d0, n0), (d1, n1) = ends; first, last = self.ways[q['ways'][0]][0], self.ways[q['ways'][-1]][0]
            for w in q['ways']: del self.ways[w]
            self.ways[q['ways'][0]] = (first, [n for n, c in zip(N, cl) if c < d0 - 1.0] + [n0]); self.ways[q['ways'][-1]] = (last, [n1] + [n for n, c in zip(N, cl) if c > d1 + 1.0])
            ds = [d0] + [d0 + (d1 - d0) * k / max(1, round((d1 - d0) / 12.0)) for k in range(1, max(1, round((d1 - d0) / 12.0)))] + [d1]
            def beside_(d, o): (x, z), i = at(P, cl, d); (xa, za), _ = at(P, cl, max(0.0, d - 6.0)); (xb, zb), _ = at(P, cl, min(cl[-1], d + 6.0)); l = math.hypot(xb - xa, zb - za); return x - (zb - za) / l * o, z + (xb - xa) / l * o
            for side, sgn in (('e', 1), ('w', -1)):
                wid = '%s.%s' % (q['id'], side); L_ = [beside_(d, sgn * q['apart'] / 2) for d in ds]; nd = [n0]
                for k, (x, z) in enumerate(L_[1:-1]): n = '%s.%d' % (wid, k); self.xz[n] = (x, z); self.nodes[n] = (LAT0 - z / KZ, LON0 + x / KX); nd.append(n)
                nd.append(n1); self.abreast[(n0, nd[1])] = L_[0]; self.abreast[(n1, nd[-2])] = L_[-1]
                self.ways[wid] = (dict(q['tags'], name=tg.get('name', '')), nd if side == 'e' else nd[::-1])
            print(' %s: %.0f m of it under a freeway, two roadways in a cut' % (tg.get('name'), d1 - d0), flush=True)
    def cut_ways(self):
        """(w46) a street the map draws as one way though its lanes change along it, cut where they were seen to change (kerbs_seen.json `cuts`: the way → the metres along it from its first point). Its pieces are ways of their own,
        `<way>.1`, `<way>.2` …, each with its row in `ways` there."""
        for w, at_ in WAY_CUTS.items():
            if w not in self.ways: continue
            tg, nd = self.ways[w]; P = [((lo - LON0) * KX, -(la - LAT0) * KZ) for la, lo in (self.nodes[n] for n in nd)]; cl = lens(P); out = [[nd[0]]]; k = 0; at_ = sorted(at_)
            for i in range(1, len(nd)):
                while at_ and at_[0] < cl[i] - 0.6:                                      # (a cut between two of the map's points gets a point of its own; one by a point of the map is made there)
                    f = (at_.pop(0) - cl[i - 1]) / (cl[i] - cl[i - 1]); k += 1; n_ = '%s.c%d' % (w, k); (a0, o0), (a1, o1) = self.nodes[nd[i - 1]], self.nodes[nd[i]]; self.nodes[n_] = (a0 + (a1 - a0) * f, o0 + (o1 - o0) * f); out[-1].append(n_); out.append([n_])
                out[-1].append(nd[i])
                if at_ and abs(at_[0] - cl[i]) <= 0.6 and i < len(nd) - 1: out.append([nd[i]]); at_.pop(0)
            del self.ways[w]
            for q, n in enumerate(out): self.ways['%s.%d' % (w, q + 1)] = (dict(tg), n)
            print(' a way cut where its lanes change: %s, %d pieces' % (w, len(out)), flush=True)
    def join(self):
        """(A3e) two ways the map cuts one road into, laid as one: JOINED (a row each, with its reason)"""
        for a, b, _ in JOINED:
            if a not in self.ways or b not in self.ways: continue
            (ta, na), (tb, nb) = self.ways[a], self.ways[b]
            if ta.get('highway') != tb.get('highway') or ta.get('lanes') != tb.get('lanes') or na[0] != nb[-1] and nb[0] != na[-1]: print(' JOINED: %s and %s are not one road in the map now: the row is not used' % (a, b), flush=True); continue
            self.ways[b] = (tb, nb + na[1:] if nb[-1] == na[0] else na + nb[1:]); del self.ways[a]
    def seen_lines(self, reach=9.0):
        """(w25) a street's line where it was SEEN (kerb_widths.json `lines`): the middle between its two kerbs in the picture from above. The map's own line may run 3 to 5 m beside it (S Western Avenue by Tozai Plaza):
        a street laid about that takes the walk and the shops' step on one side and leaves the parked cars' room on the other. The street's points between the ends of a row are drawn onto the row's line, over its first and
        last `fade` metres little by little. (How wide it is there: a `widths` row.)"""
        n = 0; far = 0.0; SEEN_0.clear(); SEEN_0.update({w: [self.xz[m] for m in nd if m in self.xz] for w, (tg, nd) in self.ways.items() if w in KERBS_READ and any(q['street'] == tg.get('name') for q in KERB_LINES)})
        for q in KERB_LINES:
            M = [tuple(v) for v in q['mid']]; cl = lens(M); fade = q.get('fade', 40.0); done = set()
            for tg, nd in self.ways.values():
                if tg.get('name') != q['street'] or tg.get('highway') not in ROAD: continue
                for m in nd:
                    if m in done or m not in self.xz: continue
                    done.add(m); x, z = self.xz[m]; best = None
                    for k, (a, b) in enumerate(zip(M, M[1:])):
                        d, t = ST.seg_dist((x, z), a, b)
                        if best is None or d < best[0]: best = (d, cl[k] + (cl[k + 1] - cl[k]) * t, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                    if best[0] > reach: continue
                    w = max(0.0, min(1.0, best[1] / fade, (cl[-1] - best[1]) / fade))
                    if w <= 0: continue
                    self.xz[m] = (x + (best[2] - x) * w, z + (best[3] - z) * w); self.nodes[m] = (LAT0 - self.xz[m][1] / KZ, LON0 + self.xz[m][0] / KX); n += 1; far = max(far, best[0] * w)
        if n: print(' streets\' lines as seen: %d rows, %d points drawn onto them, by %.1f m at most' % (len(KERB_LINES), n, far), flush=True)
    def read_lines(self, reach=45.0, deaf=0.4):
        """(w25) the streets' lines drawn onto the middle between their kerbs as they were READ off the aerial picture (kerbs.py, kerbs_read.json), where nothing is known by eye or by hand (by_hand): two-way streets only — a divided
        street's roadway has rows of its own (`roadways`: READ_1, its two kerbs about its line). What is read is good to some 0.4 m (`deaf`): so much is left. A point where two streets meet goes to where both have it. READ_W: the ways' widths, for make_roads."""
        READ_W.clear(); READ_L.clear(); READ_C.clear(); READ_1.clear(); want = collections.defaultdict(list); draw = []; A = collections.Counter(); far = 0.0; was = {w: [self.xz[n] for n in self.ways[w][1] if n in self.xz] for w, q in KERBS_READ.items() if q[2] and w in self.ways}
        for w, (wd, off, *_) in KERBS_READ.items():
            tg, nd = self.ways.get(w, ({}, []))
            P = [(n, self.xz[n]) for n in nd if n in self.xz]
            if len(P) < 2 or tg.get('highway') not in ROAD or tg.get('oneway') in ('yes', '1', 'true', '-1') or self.esa(nd) or (w not in WAYS_SEEN and by_hand(tg, [q for _, q in P])): A['left: one-way, or known by hand'] += 1; continue
            if wd: READ_W[w] = wd; A['widths'] += 1
            if len(KERBS_READ[w]) > 3: READ_C[w] = tuple(KERBS_READ[w][3])
            draw.append((P, off, 0.0 if w in WAYS_SEEN else deaf))
        for w, (kb, off, ln, cr) in ROADWAYS_READ.items():                              # (w28: a divided street's roadway)
            tg, nd = self.ways.get(w, ({}, [])); P = [(n, self.xz[n]) for n in nd if n in self.xz]
            if len(P) < 2 or tg.get('highway') not in ROAD or tg.get('oneway') not in ('yes', '1', 'true') or self.esa(nd) or ('off' not in ROADWAYS_SEEN.get(w, {}) and by_hand(tg, [q for _, q in P])): A['roadways left: known by hand'] += 1; continue
            READ_1[w] = tuple(kb); READ_C[w] = tuple(cr); READ_L[w] = [tuple(q) for q in ln]; A['roadways'] += 1; bend = [] if 'off' in ROADWAYS_SEEN.get(w, {}) else (LANES_READ.get(w) or [0, 0, 0, []])[3]
            if bend:                                                                  # (w43: how the road runs beside the line it is drawn on, as its painted lines show it: lanes.py)
                f_ = lambda Q, t: Q[0][1] if t <= Q[0][0] else Q[-1][1] if t >= Q[-1][0] else next(a[1] + (b[1] - a[1]) * (t - a[0]) / ((b[0] - a[0]) or 1.0) for a, b in zip(Q, Q[1:]) if a[0] <= t <= b[0])
                off = [[t, round(f_(off, t) + f_(bend, t), 2)] for t in sorted({q[0] for q in off} | {q[0] for q in bend})] if off else [list(q) for q in bend]
            draw.append((P, off, 0.0))
        seen0 = {w: [self.xz[n] for n in self.ways[w][1] if n in self.xz] for w in list(WAYS_SEEN) + list(ROADWAYS_SEEN) if w in self.ways}; shared = collections.Counter(n for tg, nd in self.ways.values() if tg.get('highway') in ROAD for n in set(nd))
        for P, off, deaf_ in draw:
            cl = lens([q for _, q in P]); d_ = [q[0] for q in off]
            for k, (n, (x, z)) in enumerate(P):
                a, b = P[max(0, k - 1)][1], P[min(len(P) - 1, k + 1)][1]; l = math.hypot(b[0] - a[0], b[1] - a[1])
                if l < 1e-6: continue
                i = bisect.bisect_left(d_, cl[k]); near_ = [off[j] for j in (i - 1, i) if 0 <= j < len(off) and abs(off[j][0] - cl[k]) <= reach]
                if not near_: o = 0.0
                elif len(near_) == 1 or abs(near_[1][0] - near_[0][0]) < 1e-6: o = near_[0][1]
                else: o = near_[0][1] + (near_[1][1] - near_[0][1]) * max(0.0, min(1.0, (cl[k] - near_[0][0]) / (near_[1][0] - near_[0][0])))
                o = math.copysign(max(0.0, abs(o) - deaf_), o); want[n].append((-(b[1] - a[1]) / l, (b[0] - a[0]) / l, o))
        hand = {n for w, (tg, nd) in self.ways.items() if tg.get('highway') in ROAD and (self.esa(nd) or by_hand(tg, [self.xz[n] for n in nd if n in self.xz])) for n in nd}   # (a street known by hand keeps its points, where another meets it too)
        hand -= {n for w in list(WAYS_SEEN) + [w for w, q in ROADWAYS_SEEN.items() if 'off' in q] if w in self.ways and not self.esa(self.ways[w][1]) for n in self.ways[w][1]}   # (w46: but not where one that was measured line by line runs through it)
        for n, L in want.items():
            if n in hand or not any(abs(o) > 1e-6 for _, _, o in L): continue
            a = sum(u * u for u, v, o in L) + 0.02; b = sum(u * v for u, v, o in L); c = sum(v * v for u, v, o in L) + 0.02; e = sum(u * o for u, v, o in L); f = sum(v * o for u, v, o in L); D = a * c - b * b
            dx, dz = (e * c - f * b) / D, (a * f - b * e) / D; l = math.hypot(dx, dz)
            if l > 6.5: dx, dz, l = dx * 6.5 / l, dz * 6.5 / l, 6.5
            x, z = self.xz[n]; self.xz[n] = (x + dx, z + dz); self.nodes[n] = (LAT0 - self.xz[n][1] / KZ, LON0 + self.xz[n][0] / KX); A['points moved'] += 1; far = max(far, l)
        put = 0                                                                        # (w46: a street measured line by line runs beside the map's line as measured between the map's points too: a point of its own where it leaves the straight between them;
        for w, off in [(w, q['off']) for w, q in WAYS_SEEN.items()] + [(w, q['off']) for w, q in ROADWAYS_SEEN.items() if 'off' in q and w in ROADWAYS_READ]:   # by a point it shares with other streets it comes to its place little by little, 5 cm a metre: a crossing's arms do not bend in its mouth)
            tg, nd = self.ways.get(w, ({}, [])); nd = [n for n in nd if n in self.xz]; P0 = seen0.get(w)
            if not P0 or len(P0) != len(nd) or self.esa(nd): continue
            c0 = lens(P0); P1 = [self.xz[n] for n in nd]; new = [nd[0]]; own = [i for i, n in enumerate(nd) if shared[n] > 1]
            mid = lambda s_: next((m0 + (m1 - m0) * (s_ - a0) / (a1 - a0) for (a0, m0), (a1, m1) in zip(off, off[1:]) if a0 <= s_ <= a1 and a1 > a0), off[0][1] if s_ < off[0][0] else off[-1][1])
            for i in range(1, len(nd)):
                L = c0[i] - c0[i - 1]; (ax, az), (bx, bz) = P1[i - 1], P1[i]; l = math.hypot(bx - ax, bz - az); C = []
                if L > 24.0 and l > 1.0:
                    ux, uz = (bx - ax) / l, (bz - az) / l; k = max(2, round(L / 12.0))
                    for j in range(1, k):
                        s_ = c0[i - 1] + L * j / k; (x, z), q = at(P0, c0, s_); v = unit(P0[q + 1][0] - P0[q][0], P0[q + 1][1] - P0[q][1]); o = mid(s_); x, z = x - v[1] * o, z + v[0] * o; e = (z - az) * ux - (x - ax) * uz
                        r = min([abs(c0[m] - s_) for m in own] or [1e9]); e = math.copysign(min(abs(e), 0.05 * max(0.0, r - 4.0)), e); t = (x - ax) * ux + (z - az) * uz
                        if 6.0 < t < l - 6.0: C.append((t, e))
                def keep(A):                                                          # (those the line needs to lie within 0.12 m of all of them)
                    if len(A) < 3: return []
                    (t0, e0), (t1, e1) = A[0], A[-1]; d, m = max((abs(e - e0 - (e1 - e0) * (t - t0) / (t1 - t0)), m) for m, (t, e) in enumerate(A[1:-1], 1))
                    return keep(A[:m + 1]) + [A[m]] + keep(A[m:]) if d > 0.12 else []
                for t, e in keep([(0.0, 0.0)] + C + [(l, 0.0)]): n_ = '%s~m%d' % (w, len(new)); self.xz[n_] = (ax + ux * t - uz * e, az + uz * t + ux * e); self.nodes[n_] = (LAT0 - self.xz[n_][1] / KZ, LON0 + self.xz[n_][0] / KX); new.append(n_); put += 1
                new.append(nd[i])
            self.ways[w] = (self.ways[w][0], new)
        A['points put in on measured ways'] = put
        for w, P in was.items():                                                       # the lines read on a way, about where it is drawn now (its own middle, or one known by hand)
            tg, nd = self.ways[w]; Q = [self.xz[n] for n in nd if n in self.xz]; ln = KERBS_READ[w][2]
            if tg.get('oneway') in ('yes', '1', 'true', '-1') or len(P) < 2 or self.esa(nd): continue
            c0 = SEEN_0.get(w, P); cl = lens(c0); (x0, z0), i = at(c0, cl, max(0.0, min(cl[-1], ln[0]))); (x1, z1), _ = at(Q, lens(Q), max(0.0, min(lens(Q)[-1], ln[0]))); n_ = right(unit(c0[i + 1][0] - c0[i][0], c0[i + 1][1] - c0[i][1])); o = (x1 - x0) * n_[0] + (z1 - z0) * n_[1]
            d_ = ln[1] - o; d_ = math.copysign(max(0.0, abs(d_) - deaf), d_)      # (what the street was left off its middle for being read to 0.4 m only is no shift of its lines: they keep their places between its kerbs)
            READ_L[w] = [(k, x + d_, g, ye) for k, x, g, ye in ln[2:]]; A['ways with their lines'] += 1
        if KERBS_READ: print(' streets\' kerbs read off the picture: %s, the furthest %.1f m' % (dict(A), far), flush=True)
    def links_seen(self):
        """(w46) a lane to turn from that the map draws as a road of its own, going off its street by a short slant: where it really opens and how it runs beside the street's lanes, as seen (kerbs_seen.json `links`: `at`, where its
        line leaves the street's; `by`, its own points from there on; `then`, the first of the map's points it goes on by, counted from 0)."""
        n = 0
        for w, q in LINKS_SEEN.items():
            if w not in self.ways: continue
            tg, nd = self.ways[w]; best = None
            for v, (t2, n2) in self.ways.items():
                if v == w or nd[0] not in n2 or t2.get('highway') not in ROAD or t2.get('highway', '').endswith('_link'): continue
                for i, (a, b) in enumerate(zip(n2, n2[1:])):
                    if a in self.xz and b in self.xz:
                        d, t = ST.seg_dist(tuple(q['at']), self.xz[a], self.xz[b]); l = math.dist(self.xz[a], self.xz[b])
                        if best is None or d < best[0]: best = (d, v, i, t, l)
            if best is None or best[0] > 4.0 or min(best[3], 1 - best[3]) * best[4] < 1.0: print(' links as seen: %s has no street to leave there: left as it is' % w, flush=True); continue
            _, v, i, t, _ = best; t2, n2 = self.ways[v]; (ax, az), (bx, bz) = self.xz[n2[i]], self.xz[n2[i + 1]]; new = []
            for k, (x, z) in enumerate([(ax + (bx - ax) * t, az + (bz - az) * t)] + [tuple(p) for p in q['by']]): id_ = '%s~l%d' % (w, k); self.xz[id_] = (x, z); self.nodes[id_] = (LAT0 - z / KZ, LON0 + x / KX); new.append(id_)
            self.ways[v] = (t2, n2[:i + 1] + new[:1] + n2[i + 1:]); self.ways[w] = (tg, new + nd[q['then']:]); n += 1
        if n: print(' lanes to turn from laid where they open: %d' % n, flush=True)
    def carpool_lanes(self):
        """(w41) a carpool lane the map draws as a road of its own beside the freeway it is the first lane of (freeway.json `carpool`): that road goes, the freeway's ways get the lane"""
        n = 0
        for q in XS.DATA.get('carpool', {}).get('rows', ()):
            for w in q['first']:
                if w not in self.ways: continue
                tg = dict(self.ways[w][0]); k = int(tg['lanes']); m = re.match(r'middle_of:(\d+)$', tg.get('placement', '')); tg.update(lanes=str(k + 1), placement='middle_of:%d' % (int(m.group(1)) + 1 if m else 3)); tg['hov:lanes'] = '|'.join(['designated'] + ['yes'] * k)
                if tg.get('turn:lanes'): tg['turn:lanes'] = 'through|' + tg['turn:lanes']
                self.ways[w] = (tg, self.ways[w][1]); n += 1
            for w in q.get('has', ()):
                if w in self.ways: self.ways[w] = (dict(self.ways[w][0], **{'hov:lanes': '|'.join(['designated'] + ['yes'] * (int(self.ways[w][0]['lanes']) - 1))}), self.ways[w][1])
            for w in q['drop']: self.ways.pop(w, None)
        if n: print(' carpool lanes the map draws apart, laid as the first lane of their freeway: %d ways' % n, flush=True)
    def freeway_lines(self, reach=8.0, fade=80.0):
        """(w28) a freeway's two directions where their lanes were SEEN (freeway.json `mainlines`): each point of its ways is drawn onto the middle of the third lane out from the barrier between them (`inner` + 2.5 lanes),
        where the map has its line (`placement` middle_of:3), and the line gets the points in between that hold the road's own curve; over the first and last `fade` metres of what was seen, little by little. The points its
        ramps come from go with it."""
        n = add = 0; far = 0.0
        for q in XS.MAIN:
            if not q.get('barrier'): continue
            B = [tuple(p) for p in q['barrier']]; M = {sg: offset(B, sg * (q['inner'] + 2.5 * q['w'])) for sg in (1, -1)}
            for sg, sd_ in ((1, 'S'), (-1, 'N')):                                 # (w41: and where a direction's lanes lie further from the barrier: `aside`; the line goes south, so its right is the southbound's side)
                rows_ = [(z_, m_) for d_, z_, m_ in q.get('aside', ()) if d_ == sd_]
                if rows_: far_ = lambda z_: 0.0 if not rows_[0][0] < z_ < rows_[-1][0] else next(m0 + (m1 - m0) * (z_ - z0) / (z1 - z0) for (z0, m0), (z1, m1) in zip(rows_, rows_[1:]) if z0 <= z_ <= z1); N_ = normals(B); M[sg] = [(x_ + n_[0] * sg * far_(b_[1]), z_ + n_[1] * sg * far_(b_[1])) for (x_, z_), n_, b_ in zip(M[sg], N_, B)]
            C = {sg: lens(m) for sg, m in M.items()}; done = {}
            def onto(sg, p):
                m, c = M[sg], C[sg]; best = min((ST.seg_dist(p, m[k], m[k + 1]) + (k,) for k in range(len(m) - 1)), key=lambda v: v[0]); d, t, k = best
                return d, c[k] + (c[k + 1] - c[k]) * t, (m[k][0] + (m[k + 1][0] - m[k][0]) * t, m[k][1] + (m[k + 1][1] - m[k][1]) * t), unit(m[k + 1][0] - m[k][0], m[k + 1][1] - m[k][1])
            for w, (tg, nd) in list(self.ways.items()):
                if XS.main_row(tg) is not q: continue
                P = [m for m in nd if m in self.xz]
                if len(P) < 2: continue
                a, b = self.xz[P[0]], self.xz[P[-1]]; u = unit(b[0] - a[0], b[1] - a[1]); mid = self.xz[P[len(P) // 2]]; sg = 1 if sum(x * y for x, y in zip(u, onto(1, mid)[3])) > 0 else -1; new = []
                for m in P:
                    if m not in done:
                        x, z = self.xz[m]; d, s, (px, pz), _ = onto(sg, (x, z)); k = max(0.0, min(1.0, s / fade, (C[sg][-1] - s) / fade)) if d <= reach else 0.0; done[m] = (s, k)
                        if k > 0: self.xz[m] = (x + (px - x) * k, z + (pz - z) * k); self.nodes[m] = (LAT0 - self.xz[m][1] / KZ, LON0 + self.xz[m][0] / KX); n += 1; far = max(far, d * k)
                    if new and done[new[-1]][1] >= 1.0 and done[m][1] >= 1.0:       # (both ends on the line: its own points between them)
                        s0, s1 = done[new[-1]][0], done[m][0]; I = [k for k, c in enumerate(C[sg]) if min(s0, s1) + 1.0 < c < max(s0, s1) - 1.0]
                        for k in (I if s1 > s0 else I[::-1]): nid = '%s~f%d' % (w, add); add += 1; self.xz[nid] = M[sg][k]; done[nid] = (C[sg][k], 1.0); new.append(nid)
                    new.append(m)
                self.ways[w] = (tg, new)
        if n: print(' freeways\' lanes as seen: %d points of the map drawn onto them, by %.1f m at most, %d put in between' % (n, far, add), flush=True)
    def slide_node(self, row, scrap=20.0):
        """(w41) the node where a ramp meets I-405 goes `slide` metres on along the freeway (less than 0: back), to where the ramp's lane really comes to lie beside the
        freeway's: the map has some of them 20 to 50 m short of it. The freeway's ways before and after are cut there instead; a way that has a lane more past an entrance keeps
        its length, its end goes on as far. `recut`: what of the map's ways each of them is made of now — (way, from, to) — for what was measured along them (heights_sys.py)."""
        w = row['ways'][0 if row['terminal'] == 'exit' else -1]; n = self.ways[w][1][0 if row['terminal'] == 'exit' else -1] if w in self.ways else None
        fw = {k: v for k, v in self.ways.items() if v[0].get('highway') == 'motorway' and v[0].get('oneway') == 'yes' and len(v[1]) > 1}; into = [k for k, v in fw.items() if v[1][-1] == n]; from_ = [k for k, v in fw.items() if v[1][0] == n]
        if len(into) != 1 or len(from_) != 1: print(' terminals as seen: %s: its node is not between two ways of the freeway: not moved' % row['name'], flush=True); return
        a, b = into[0], from_[0]; ln = lambda k: lens([self.xz[q] for q in self.ways[k][1] if q in self.xz])[-1]; lanes = lambda k: int(self.ways[k][0].get('lanes', '0')); D = float(row['slide'])
        src = lambda k: self.recut.get(k, [(k, 0.0, ln(k))])
        def give(x, y, d):                                                         # the first d metres of way y, which goes on from x at one node, go to x: the node between them d on (d < 0: the last of x go to y)
            j = self.ways[x][1][-1]; U, V = (y, True) if d > 0 else (x, False); nd = [q for q in self.ways[U][1] if q in self.xz]; p = [self.xz[q] for q in nd]; cl = lens(p); c = d if d > 0 else cl[-1] + d; (px, pz), _ = at(p, cl, c)
            sx, sy, Lx = src(x), src(y), ln(x)
            def split(S, c_):
                A_, B_, s0 = [], [], 0.0
                for o, u, v in S:
                    m = min(v, max(u, u + c_ - s0)); s0 += v - u
                    if m - u > 1e-6: A_.append((o, u, m))
                    if v - m > 1e-6: B_.append((o, m, v))
                return A_, B_
            early, late = [q for q, z in zip(nd, cl) if z < c - 0.5 and q != j], [q for q, z in zip(nd, cl) if z > c + 0.5 and q != j]
            if d > 0: self.ways[x] = (self.ways[x][0], self.ways[x][1][:-1] + early + [j]); self.ways[y] = (self.ways[y][0], [j] + late); A_, B_ = split(sy, d); self.recut[x], self.recut[y] = sx + A_, B_
            else: self.ways[x] = (self.ways[x][0], early + [j]); self.ways[y] = (self.ways[y][0], [j] + late + self.ways[y][1][1:]); A_, B_ = split(sx, Lx + d); self.recut[x], self.recut[y] = A_, B_ + sy
            self.xz[j] = (px, pz); self.nodes[j] = (LAT0 - pz / KZ, LON0 + px / KX)
        e = self.ways[b][1][-1]; nx = [k for k, v in fw.items() if v[1][0] == e]; ramps = [k for k, v in self.ways.items() if v[0].get('highway') == 'motorway_link' and e in (v[1][0], v[1][-1])]
        if D > 0 and lanes(b) > lanes(a) and len(nx) == 1 and lanes(nx[0]) < lanes(b) and not ramps and ln(nx[0]) > D + scrap: give(b, nx[0], D)
        if D > 0 and ln(b) < D + scrap and len(nx) == 1 and lanes(nx[0]) == lanes(b) and not ramps:   # (a few metres of a way, then as many lanes on: one way of the two)
            c = nx[0]; self.recut[c] = src(b) + src(c); self.ways[c] = (self.ways[c][0], self.ways[b][1][:-1] + self.ways[c][1]); del self.ways[b]; self.recut.pop(b, None); b = c
        if (ln(b) if D > 0 else ln(a)) < abs(D) + scrap: print(' terminals as seen: %s: no room to move its node %.0f m' % (row['name'], D), flush=True); return
        if row['terminal'] == 'exit': L_ = ln(w); self.recut[w] = [(w, D, L_)] if D > 0 else [('', 0.0, -D), (w, 0.0, L_)]   # (an exit's ramp begins that much later, or earlier: what was measured along it is counted from there)
        give(a, b, D); self.slid = getattr(self, 'slid', 0) + 1
    def terminals_seen(self, step=5.0, least=40.0):
        """(w41) Where a ramp leaves or joins I-405, its lane as the aerial picture has it (freeway.json `lines`, the rows with `terminal`): from the painted nose on it goes out
        straight, 1 : 15 to 1 : 25. The map ends it at the freeway's own line, across the freeway's lanes. Here its points lie on the lane's middle, brought back to the map's
        line little by little past the end of what was seen, and it ends abreast of the node, beside the freeway's lanes (`abreast`, by the node and the ramp's next point:
        make_roads puts the line's end there); in the map's net the two still meet in the one node. `wedge`: at an exit, over how many metres before the painted nose the lane
        opens beside the freeway's last one, and how far past the node that nose lies (accel_lanes)."""
        self.abreast, self.wedge, self.recut, self.chevrons, self.gored = {}, {}, {}, {}, set(); done = 0; far = 0.0
        for row in XS.DATA.get('lines', {}).get('rows', ()):
            if row.get('terminal') and row.get('slide'): self.slide_node(row)
        use = collections.Counter(n for tg, nd in self.ways.values() if tg.get('highway') for n in set(nd))
        for row in XS.DATA.get('lines', {}).get('rows', ()):
            if not row.get('terminal'): continue
            out = row['terminal'] == 'exit'; ways = [w for w in (row['ways'] if out else row['ways'][::-1]) if w in self.ways]; Q = [tuple(q) for q in (row['line'] if out else row['line'][::-1])]   # (both outwards, from the freeway)
            if len(ways) != len(row['ways']): print(' terminals as seen: %s: a way of it is not in the map: the row is not used' % row['name'], flush=True); continue
            nds = [[n for n in (self.ways[w][1] if out else self.ways[w][1][::-1]) if n in self.xz] for w in ways]; own = sum(lens([self.xz[n] for n in nd])[-1] for nd in nds)
            while True:                                                            # (and the ramp's next way, where nothing else meets them, for the line to come back to the map's in)
                nx = [w for w, (tg, nd) in self.ways.items() if tg.get('highway') and nds[-1][-1] in nd and w != ways[-1]]
                if sum(lens([self.xz[n] for n in nd])[-1] for nd in nds) - own > 60.0 or len(nx) != 1 or self.ways[nx[0]][0]['highway'] != 'motorway_link' or self.ways[nx[0]][1][0 if out else -1] != nds[-1][-1] or nx[0] in ways: break
                ways.append(nx[0]); nds.append([n for n in (self.ways[nx[0]][1] if out else self.ways[nx[0]][1][::-1]) if n in self.xz])
            N = [(n, k) for k, nd in enumerate(nds) for n in (nd if k == 0 else nd[1:])]   # (every point outwards, with its way; a joint belongs to the way that ends there)
            P = [self.xz[n] for n, _ in N]; C = lens(P); near_ = lambda q: min(((C[k] + (C[k + 1] - C[k]) * t, d) for k in range(len(P) - 1) for d, t in (ST.seg_dist(q, P[k], P[k + 1]),) if C[k + 1] > 20.0), key=lambda v: v[1])
            while len(Q) > 3 and near_(Q[-1])[0] > own - 2.0: Q.pop()              # (what was seen beyond the ways of the row is of another cross-section)
            LQ = lens(Q); a_end, off_ = min(((C[k] + (C[k + 1] - C[k]) * t, d) for k in range(len(P) - 1) for d, t in (ST.seg_dist(Q[-1], P[k], P[k + 1]),) if C[k + 1] > 20.0), key=lambda v: v[1])
            q0 = at(P, C, a_end)[0]; D = (Q[-1][0] - q0[0], Q[-1][1] - q0[1]); fade = min(max(least, 30.0 * off_), C[-1] - a_end); far = max(far, off_); n0 = N[0][0]; new = [[] for _ in ways]; add = 0
            ends = {k: next(C[i] for i, (n, q) in enumerate(N) if n == nds[k][-1]) for k in range(len(ways))}   # (where each way ends, along the map's line)
            def put(xz, k):
                nonlocal add
                nid = '%s~s%d' % (ways[k], add); add += 1; self.xz[nid] = xz; self.nodes[nid] = (LAT0 - xz[1] / KZ, LON0 + xz[0] / KX); new[k].append(nid)
            def move(n, xz): self.xz[n] = xz; self.nodes[n] = (LAT0 - xz[1] / KZ, LON0 + xz[0] / KX)
            new[0].append(n0); g = LQ[-1] / a_end                                      # (along the map's line → along the lane as seen)
            stops = sorted({step * i for i in range(1, int(LQ[-1] / step) + 1)} | {LQ[-1]}); kept = {n for n, _ in N[1:] if use[n] > 1 or n in [nd[-1] for nd in nds]}
            i = 1
            for v in stops:
                while i < len(N) and C[i] < a_end - 1e-6 and C[i] * g <= v:
                    n, k = N[i]; i += 1
                    if n in kept:
                        move(n, at(Q, LQ, C[i - 1] * g)[0]); new[k].append(n)
                k = next(k for k in range(len(ways)) if v <= ends[k] * g + 1e-6 or k == len(ways) - 1)
                if min([abs(v - C[j] * g) for j in range(1, len(N)) if N[j][0] in kept and C[j] < a_end] + [9.0]) > 1.0: put(at(Q, LQ, v)[0], k)   # (none within a metre of a point that stays)
            ease = lambda c: (lambda t: 1.0 - t * t * t * (t * (6 * t - 15) + 10))(min(1.0, max(0.0, (c - a_end) / (fade or 1e-9)))); last = a_end
            while i < len(N):
                n, k = N[i]; m = int(math.ceil((min(C[i], a_end + fade) - last) / 8.0))
                for q in range(1, m):
                    c = last + (min(C[i], a_end + fade) - last) * q / m; (x, z), _ = at(P, C, c); put((x + D[0] * ease(c), z + D[1] * ease(c)), k)
                if C[i] < a_end + fade: move(n, (P[i][0] + D[0] * ease(C[i]), P[i][1] + D[1] * ease(C[i])))
                new[k].append(n); last = C[i]; i += 1
            for k, w in enumerate(ways):
                nd = ([] if k == 0 else [new[k - 1][-1]]) + new[k]; self.ways[w] = (self.ways[w][0], nd if out else nd[::-1])
            self.abreast[(n0, new[0][1])] = Q[0]; self.chevrons[n0] = row.get('chevrons', 0); self.gored.update(ways); done += 1
            if out and row.get('opens'): self.wedge[n0] = (float(row['opens']), float(row.get('nose', 0.0)), ways[0])
        if done: print(' ramps where they leave or join I-405, on their lanes as seen: %d, the furthest %.1f m off the map\'s line where what was seen ends' % (done, far), flush=True)
    def before_lights(self, most=60.0):
        """(B4) a street's last piece before a light: the map cuts it off where the lane round the corner forks from it and gives it the number of lanes the street has
        BEYOND the crossing (Hawthorne at Center Way: 7, then 4 for the last 28 m with the light in them, then 4). The arrows of the piece before it say what runs up to
        the light: that many lanes, less those of the slip lane, and their arrows. A piece that has arrows of its own is left as it is."""
        ends, begins = {}, {}; self.led_on = []
        for i, (t, nd) in self.ways.items():
            if t.get('highway'): ends.setdefault(nd[-1], []).append(i); begins.setdefault(nd[0], []).append(i)
        for i, (t, nd) in list(self.ways.items()):
            if t.get('oneway') != 'yes' or t.get('highway') in (None, 'motorway') or t['highway'].endswith('_link') or 'turn:lanes' in t or not t.get('lanes', '').isdigit(): continue
            P = [self.xz[n] for n in nd if n in self.xz]
            if sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])) > most or not any(self.ntag.get(n, {}).get('highway') == 'traffic_signals' for n in nd[1:]): continue
            B = [self.ways[j][0] for j in ends.get(nd[0], []) if j != i]; B = [b for b in B if b.get('name') == t.get('name') and b.get('oneway') == 'yes' and b.get('turn:lanes')]
            if len(B) != 1: continue
            slip = sum(int(self.ways[j][0].get('lanes', '1')) for j in begins.get(nd[0], []) if self.ways[j][0]['highway'].endswith('_link')); A = B[0]['turn:lanes'].split('|'); A = A[:len(A) - slip]
            if len(A) > int(t['lanes']): self.ways[i] = (dict(t, lanes=str(len(A)), **{'turn:lanes': '|'.join(A)}), nd); self.led_on.append([i, t.get('name'), int(t['lanes']), len(A)])
        if self.led_on: print(' a street\'s last piece before a light with the lanes of the piece before it: %d: %s' % (len(self.led_on), self.led_on), flush=True)
    def pts(self, nd): return [self.xz[n] for n in nd if n in self.xz]
    def curve(self, sigma=9.0, step=2.0, most=1.0):
        """The map draws a bend in a road as a few straight strokes with a kink at each of its points; a road bends.
        Here every road's line is eased as a draughtsman would ease it — each point drawn towards the mean of the line
        about it, some `sigma` metres either way: a kink of 12° becomes a bend 40 m long of 120 m radius — and gets
        the points in between that hold the curve (their names: <way>~<n>). A street cut into several ways is eased
        as one line. No point of a road is moved further than `most` metres (a sharp bend is eased less). Left where
        they are: where roads meet, where a road ends or turns a real corner (30° and more), and the streets the
        hotel place draws itself. A straight road comes out as it went in.
        → (roads eased, points moved, the furthest a point moved, points added)"""
        road = {w: [n for n in nd if n in self.xz] for w, (tg, nd) in self.ways.items() if tg.get('highway') in ROAD and tg.get('area') != 'yes'}
        road = {w: nd for w, nd in road.items() if len(nd) >= 2}
        uses, ends, fixed = collections.Counter(), collections.defaultdict(list), set()
        for w, nd in road.items():
            for n in nd: uses[n] += 1
            ends[nd[0]].append(w); ends[nd[-1]].append(w)
            if self.esa(nd): fixed.update(nd)
        held = {w for w, nd in road.items() if self.esa(nd)}
        def link(n):
            """the two ways that are one street carried on through point n, or None"""
            if uses[n] != 2 or len(ends[n]) != 2 or ends[n][0] == ends[n][1] or n in fixed: return None
            ta, tb = self.ways[ends[n][0]][0], self.ways[ends[n][1]][0]
            return ends[n] if ta.get('name', '') == tb.get('name', '') and ta.get('highway') == tb.get('highway') else None
        done, eased, moved, far, added = set(), 0, 0, 0.0, 0
        for w0 in sorted(road):
            if w0 in done or w0 in held: continue
            chain = [(w0, False)]; done.add(w0)                                     # (way, taken backwards)
            while True:                                                            # on from its end …
                w, rev = chain[-1]; n = road[w][0] if rev else road[w][-1]; l = link(n)
                o = (l[0] if l[1] == w else l[1]) if l else None
                if o is None or o in done or o in held: break
                chain.append((o, road[o][0] != n)); done.add(o)
            while True:                                                            # … and back from its start
                w, rev = chain[0]; n = road[w][-1] if rev else road[w][0]; l = link(n)
                o = (l[0] if l[1] == w else l[1]) if l else None
                if o is None or o in done or o in held: break
                chain.insert(0, (o, road[o][-1] != n)); done.add(o)
            ids, span = [], []                                                     # the line's points; for each way, which of them are its own
            for w, rev in chain:
                nd = road[w][::-1] if rev else road[w]; a = len(ids) - 1 if ids else 0
                ids.extend(nd[1:] if ids else nd); span.append((a, len(ids) - 1))
            P = [self.xz[n] for n in ids]
            if len(P) < 3: continue
            def kink(i):
                a = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]); b = math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])
                return abs((b - a + math.pi) % (2 * math.pi) - math.pi)
            pin = [True] + [ids[i] in fixed or (uses[ids[i]] > 1 and not link(ids[i])) or kink(i) >= math.radians(30) for i in range(1, len(P) - 1)] + [True]
            if not any(not pin[i] and kink(i) > math.radians(0.3) for i in range(1, len(P) - 1)): continue
            D, node_at, hold = [P[0]], [0], [True]                                 # a point every `step` metres
            for i in range(1, len(P)):
                L = math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); m = max(1, int(round(L / step)))
                for k in range(1, m): t = k / m; D.append((P[i - 1][0] + (P[i][0] - P[i - 1][0]) * t, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * t)); hold.append(False)
                D.append(P[i]); hold.append(pin[i]); node_at.append(len(D) - 1)
            D0, give, reach = D, [0.0 if h else 1.0 for h in hold], int(round(sigma / step))   # give: how freely each point moves
            for _ in range(12):
                D = D0
                for _ in range(int(round(2 * (sigma / step) ** 2))):
                    D = [D[i] if hold[i] else (D[i][0] + give[i] * ((D[i - 1][0] + D[i + 1][0]) / 2 - D[i][0]) / 2, D[i][1] + give[i] * ((D[i - 1][1] + D[i + 1][1]) / 2 - D[i][1]) / 2) for i in range(len(D))]
                over = {j for i in range(len(D)) if math.hypot(D[i][0] - D0[i][0], D[i][1] - D0[i][1]) > most for j in range(max(0, i - reach), min(len(D), i + reach + 1))}
                if not over: break
                for j in over: give[j] *= 0.7
            new, where = [ids[0]], [0]                                             # the line with its new points; where each old point now is in it
            for i in range(1, len(P)):
                for q in rdp(D[node_at[i - 1]:node_at[i] + 1], 0.03)[1:-1]:
                    nid = '%s~%d' % (chain[0][0], added); added += 1; self.xz[nid] = q; new.append(nid)
                d = math.hypot(D[node_at[i]][0] - P[i][0], D[node_at[i]][1] - P[i][1])
                if d > 1e-6: self.xz[ids[i]] = D[node_at[i]]; moved += 1; far = max(far, d)
                new.append(ids[i]); where.append(len(new) - 1)
            for (w, rev), (a, b) in zip(chain, span):
                nd = new[where[a]:where[b] + 1]; self.ways[w] = (self.ways[w][0], nd[::-1] if rev else nd)
            eased += 1
        assert held == {w for w in road if self.esa(self.ways[w][1])}, 'easing the roads moved a street into or out of the hotel place'
        return eased, moved, round(far, 2), added
    def esa(self, nd):
        """does places/esa-el-segundo-2015 hold this way (its own rule: the mean of the way's points, to 0.1 m)"""
        p = [(round(x, 1), round(z, 1)) for x, z in self.pts([n for n in nd if '~' not in n])]
        if len(p) < 2: return False
        cx = sum(q[0] for q in p) / len(p); cz = sum(q[1] for q in p) / len(p)
        return ESA_BOX[0] < cx < ESA_BOX[1] and ESA_BOX[2] < cz < ESA_BOX[3]

def build(W, bounds):
    """→ (tiles, roads, junctions, service): everything the tiles hold, and the network for the routes"""
    BX0, BX1, BZ0, BZ1 = bounds
    def within(x, z, m=0.0): return (BX0 - m < x < BX1 + m and BZ0 - m < z < BZ1 + m) or any(a - m < x < b + m and c - m < z < d + m for a, b, c, d in MORE_BOXES)
    def near(p): return any(within(x, z, 80) for x, z in p)

    # ── where the buildings stand (a street is not laid wider than the room between them; nothing is planted in one) ──
    CELL = 30.0
    bgrid = collections.defaultdict(list)
    for wid, (tg, nd) in W.ways.items():
        if 'building' in tg and tg.get('building') != 'no':
            p = W.pts(nd)
            if len(p) > 3 and near(p):
                xs = [q[0] for q in p]; zs = [q[1] for q in p]
                for gx in range(int(math.floor(min(xs) / CELL)), int(math.floor(max(xs) / CELL)) + 1):
                    for gz in range(int(math.floor(min(zs) / CELL)), int(math.floor(max(zs) / CELL)) + 1): bgrid[(gx, gz)].append(p)
    def built(x, z):
        for p in bgrid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            ins = False
            for (x0, z0), (x1, z1) in zip(p, p[1:]):
                if (z0 > z) != (z1 > z) and x < x0 + (z - z0) / (z1 - z0) * (x1 - x0): ins = not ins
            if ins: return True
        return False

    def room(p, hw):
        """is there room for a street hw to either side of this line, with its walks: no building within that"""
        cl = lens(p); d = 0.0
        while d <= cl[-1]:
            (x, z), i = at(p, cl, d); rt = right(unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]))
            if any(built(x + rt[0] * o, z + rt[1] * o) for o in (hw + 0.4, -hw - 0.4, hw + ST.WALKW + 0.3, -hw - ST.WALKW - 0.3)): return False
            d += 5.0
        return True

    # ── the roads ──
    def make_roads():
        """the world's road records (and its service ways) from the map's ways as they stand in W"""
        LINES_A.clear()
        roads, service, lanes_by_name = [], [], collections.defaultdict(list)
        for wid, (tg, nd) in W.ways.items():
            hw = tg.get('highway')
            if hw in ROAD and tg.get('area') != 'yes' and 'lanes' in tg and tg['lanes'].split(';')[0].isdigit():
                lanes_by_name[(tg.get('name', ''), hw, tg.get('oneway') == 'yes')].append(int(tg['lanes'].split(';')[0]))
        def lanes_on(tg, hw, ow, esa):                                             # how many lanes a way has
            l0 = tg.get('lanes', '').split(';')[0]
            if l0.isdigit(): return int(l0)
            if esa: return 2                                                         # the hotel place's own rule
            same = lanes_by_name.get((tg.get('name', ''), hw, ow)) if tg.get('name') and hw not in ST.QUIET else None   # (a quiet street has its class's lanes: what it widens to at a signal is not what it is along its length)
            return min(same) if same else ROAD[hw][1 if ow else 0]
        def width_of(tg): return next((w_ for w_, n_ in [WIDTHS.get(tg.get('name')) or (None, 0)] if w_ and n_ is None), None) if not isinstance(WIDTHS.get(tg.get('name')), list) else None
        LAID.clear(); alike = collections.defaultdict(list)                          # (w25) what the main two-way streets are from kerb to kerb, by what was read on them, street by street (streets.py fit_lanes, one_way_along)
        for wid, (tg, nd) in sorted(W.ways.items()):
            w0 = way0(wid); hw = tg.get('highway')
            if w0 not in READ_W or hw not in ROAD or hw in ST.QUIET or tg.get('oneway') in ('yes', '1', 'true', '-1'): continue
            p = W.pts(nd); L_ = lens(p)[-1] if len(p) > 1 else 0.0
            if L_ < 1.0 or W.esa(nd): continue
            prof = ST.lanes_of(tg, max(1, min(lanes_on(tg, hw, False, False), 10)), False); w_ = width_of(tg) or READ_W[w0]
            alike[tg.get('name', '')].append((wid, at(p, lens(p), L_ / 2)[0], L_, w_, tuple(d for d, _ in prof), ST.fit_lanes(prof, w_, READ_L.get(w0, []), READ_C.get(w0))))
        for wid, (tg, nd) in sorted(W.ways.items()):                                 # (w28: and the roadways of the divided ones)
            w0 = way0(wid); hw = tg.get('highway')
            if w0 not in READ_1 or hw not in ROAD or hw in ST.QUIET: continue
            p = W.pts(nd); L_ = lens(p)[-1] if len(p) > 1 else 0.0
            if L_ < 1.0 or W.esa(nd): continue
            prof = ST.lanes_of(tg, max(1, min(lanes_on(tg, hw, True, False), 10)), True); hl_, hr_ = READ_1[w0]; m_ = (hl_ + hr_) / 2; f_ = unit(p[-1][0] - p[0][0], p[-1][1] - p[0][1])
            alike[(tg.get('name', ''), abs(f_[0]) > abs(f_[1]), (f_[0] if abs(f_[0]) > abs(f_[1]) else f_[1]) > 0)].append((wid, at(p, lens(p), L_ / 2)[0], L_, hr_ - hl_, (len(prof),) + ST.lane_split(prof, True)[2:], ST.fit_lanes(prof, hr_ - hl_, [(k, x - m_, g, ye) for k, x, g, ye in READ_L.get(w0, [])], READ_C.get(w0))))
        for v in alike.values(): LAID.update(ST.one_way_along(v))
        for k_, v in alike.items():
            if not isinstance(k_, tuple): continue
            LAID.update(ST.lines_along([(wid, c, L_, *READ_1[way0(wid)], *LAID[wid], base[1], base[3]) for wid, c, L_, w_, base, F in v if wid in LAID]))
        A = collections.defaultdict(list)                                            # (w43: and as each roadway's own lines have it, where they were read: lanes.py. Until then a line lay where the middle one of all the ways within 700 m had it)
        for wid, (tg, nd) in sorted(W.ways.items()):
            w0 = way0(wid); hw = tg.get('highway')
            if not LANES_READ or w0 not in READ_1 or hw not in ROAD or hw in ST.QUIET or wid not in LAID: continue
            p = W.pts(nd); L_ = lens(p)[-1] if len(p) > 1 else 0.0
            if L_ < 1.0 or W.esa(nd): continue
            P = ST.lanes_of(tg, max(1, min(lanes_on(tg, hw, True, False), 10)), True); base = ST.lane_split(P, True); f_ = unit(p[-1][0] - p[0][0], p[-1][1] - p[0][1]); q = LANES_READ.get(w0)
            A[(tg.get('name', ''), abs(f_[0]) > abs(f_[1]), (f_[0] if abs(f_[0]) > abs(f_[1]) else f_[1]) > 0)].append((wid, at(p, lens(p), L_ / 2)[0], *READ_1[w0], P, base[2], base[4], q))
        for v in A.values(): LAID.update(ST.lines_read(v))
        LINES_A['roadways laid on their own lines'] = sum(1 for v in A.values() for q in v if q[7])
        for wid, (tg, nd) in sorted(W.ways.items()):                                 # (28/12: the few whose lanes were measured one by one, kerbs_seen.json)
            v = ROADWAYS_SEEN.get(way0(wid), {}).get('lanes'); q = ROADWAYS_SEEN.get(way0(wid), {})
            if q.get('prof') and way0(wid) in READ_1: LAID[wid] = (ST.strips_of(q['prof'], tg, q.get('turns')), list(v), tuple(q.get('line') or (False, q['prof'][-1] == 'p'))); continue
            if v and wid in LAID: prof = ST.lanes_of(tg, len(v), True); LAID[wid] = (prof, list(v), (False, False)) if len(prof) == len(v) else LAID[wid]
        for wid, (tg, nd) in sorted(W.ways.items()):                                 # (w31: and the two-way ones: every strip as it was seen)
            v = WAYS_SEEN.get(way0(wid))
            if v and way0(wid) in READ_W: LAID[wid] = (ST.strips_of(v['prof'], tg, v.get('turns')), list(v['w']), tuple(v.get('line') or (v['prof'][0] == 'q', v['prof'][-1] == 'p')))
        KERB_CARS.clear()                                                            # (and how full its kerbs are: the cars counted along each, its own where 120 m of it were looked at, else the street's within 400 m)
        for v in alike.values():
            for wid, c, *_ in v:
                own = READ_C.get(way0(wid)); by_ = [READ_C[way0(w2)] for w2, c2, *_ in v if way0(w2) in READ_C and math.hypot(c2[0] - c[0], c2[1] - c[1]) < 400.0]; m_ = sum(q[0] for q in by_)
                if own and own[0] >= 120: KERB_CARS[wid] = tuple(min(55, round(9.0 * 100 * own[k] / own[0])) for k in (1, 2))
                elif m_ >= 120: KERB_CARS[wid] = (min(55, round(9.0 * 100 * sum(q[1] + q[2] for q in by_) / 2 / m_)),) * 2
        for wid in LAID:
            if (WAYS_SEEN.get(way0(wid)) or {}).get('cars') is not None: KERB_CARS[wid] = tuple(WAYS_SEEN[way0(wid)]['cars'])
        for wid, (tg, nd) in sorted(W.ways.items()):
            hw = tg.get('highway')
            if hw not in ROAD and hw != 'service': continue
            if tg.get('area') == 'yes' or tg.get('access') == 'no' or tg.get('tunnel') == 'building_passage' or (tg.get('tunnel') == 'yes' and not hw.startswith('motorway') and not tg.get('dive')): continue   # (a freeway's ramp that dives under another is kept: heights.py lifts what passes over it)
            nd = [n for n in nd if n in W.xz]; p = [W.xz[n] for n in nd]
            if len(p) < 2 or not near(p): continue
            beside = {e_: q_ for e_, q_ in ((0, W.abreast.get((nd[0], nd[1]))), (1, W.abreast.get((nd[-1], nd[-2])))) if q_}   # (w41: a ramp seen at its freeway ends abreast of the node they share, on its own lane)
            if 0 in beside: p[0] = beside[0]
            if 1 in beside: p[-1] = beside[1]
            esa = W.esa(nd)
            if hw == 'service':
                if tg.get('service') == 'drive-through': continue
                kind = 'parking_aisle' if wid in LOT_AISLES else tg.get('service', '')   # (E: a way the map gives no kind, seen with stalls along it: lots.json)
                service.append(dict(id=wid, nd=nd, p=p, cl=lens(p), kind=kind, hw=SERVICE_HW.get(wid, {'parking_aisle': 3.1, 'driveway': 2.6, 'alley': 2.5}.get(kind, 3.0)), esa=esa,
                                    oneway=tg.get('oneway') == 'yes'))
                continue
            ow = tg.get('oneway') in ('yes', '1', 'true') or hw == 'motorway'
            lanes = max(1, min(lanes_on(tg, hw, ow, esa), 10))
            prof = ST.lanes_of(tg, lanes, ow)                                        # its lanes from kerb to kerb
            if esa:
                if len(prof) != lanes: prof = ST.lanes_of({}, lanes, ow)             # (the hotel place's own widths stand: the lanes are fitted into them)
            else: lanes = max(1, min(len(prof), 10)); prof = prof[:lanes]
            mx = sum(x for x, _ in p) / len(p); mz = sum(z for _, z in p) / len(p); inbox = lambda b: b is None or ((b[0] is None or b[0] <= mx) and (b[1] is None or mx <= b[1]) and (b[2] is None or b[2] <= mz) and (b[3] is None or mz <= b[3]))
            known = [s for nm, n, span, s in STRIPES if nm == tg.get('name') and (n is None or n == lanes) and inbox(span)]
            if known and not any(k.startswith(('lanes:', 'turn:')) for k in tg):
                prof = [(c, set()) for c in known[0]]
                if not esa: lanes = len(prof)                                        # (in the hotel place's box the street keeps that place's width; elsewhere the lanes make the width)
            w = lanes * (XS.lane_w(tg) if hw.startswith('motorway') else LANE) + (0.8 if ow else 1.2); park = None; wsrc = 'guess'
            mw = re.match(r'^\s*(\d+(?:\.\d+)?)\s*(m)?\s*$', tg.get('width', ''))     # (the map's own width of the paving, metres: kerb to kerb — round 7)
            if mw and not hw.startswith('motorway') and lanes * 2.7 + 0.8 <= float(mw.group(1)) <= lanes * 4.5 + 6.0: w = float(mw.group(1)); wsrc = 'map'
            wk = WIDTHS.get(tg.get('name'))
            kw = [q for q in KERB_WIDTHS if q['street'] == tg.get('name') and q.get('way', way0(wid)) == way0(wid) and min(ST.seg_dist(q['xz'], a_, b_)[0] for a_, b_ in zip(p, p[1:])) <= 15.0]   # (round 7, oneway: kerb_widths.json first)
            if kw: wk = (kw[0]['kerb_to_kerb'], kw[0]['lanes'])
            if isinstance(wk, list): wk = next(((w_, s_) for box, w_, s_ in wk if inbox(box)), None)
            if way0(wid) in WAYS_SEEN and way0(wid) in READ_W and not esa and not ow: wk = (READ_W[way0(wid)], None); known = None   # (w46: measured strip by strip: before what was known of the street as a whole)
            if not wk and not esa and not ow: wk = (READ_W[way0(wid)], None) if way0(wid) in READ_W else None   # (w25: read off the aerial picture)
            if wk: wsrc = 'seen'
            if wk and wk[1] is None:                                                 # a street whose width is known, with the map's lanes: cars park along both kerbs in what is left
                w = wk[0]; mg = 0.8 if ow else 1.2; lw_ = ST.QUIETL if hw in ST.QUIET else LANE; park = (w - mg - lanes * lw_) / 2; one_ = None
                if park >= (1.8 if hw in ST.QUIET else 2.3) or kw: park = max(park, 1.5) if park >= 1.5 else None
                elif (w - mg - 2 * 2.2) / lanes >= 2.85 and (hw in ST.QUIET or ST.parks(tg, hw, prof, ow) or lanes >= 4): park = 2.2   # (w25: the lanes a little narrower, and a car's width along each kerb)
                elif hw in ST.QUIET and lanes == 2 and ST.parks(tg, hw, prof, ow) and (w - mg - 1.65) / 2 >= 2.45:   # (28/12: a quiet street read narrower than 36 feet, as half of them are: the aerial picture shows cars standing there all the same, a car's width along each kerb from 31 feet on, along one kerb where it is narrower still. GUESSED: which kerb)
                    park = 1.65; one_ = None if (w - mg - 2 * 1.65) / 2 >= 2.45 else 'p' if (p[-1][1] - p[0][1] < 0 or p[-1][1] == p[0][1] and p[-1][0] > p[0][0]) == (h32('one kerb', tg.get('name', '')) % 2 == 0) else 'q'
                else: park = None                                                    # (w25: no room beside the lanes: they share what there is)
                if park: prof = [('q', set())] * (one_ != 'p') + prof + [('p', set())] * (one_ != 'q')
                fit = LAID.get(wid) if not known else None                            # (w25: its strips by the lines, the cars and the width read on it and on the street beside it)
                if fit:
                    prof, lws_, mk_ = fit; lanes = sum(1 for d, _ in prof if d not in 'pq'); k_ = len(prof) - lanes; LINES_A['ways laid on the lines read on them' if lws_ else 'ways whose strips share the width'] += 1; LINES_A['m on their lines' if lws_ else 'm sharing it'] += round(lens(p)[-1])
                    park = None if not k_ else max(v for (d, _), v in zip(prof, lws_) if d in 'pq') if lws_ else max(2.2, min(3.4, (w - mg - lanes * 3.4) / k_))
            elif wk:                                                                 # a street whose width and lanes are known (the satellite picture)
                w, known = wk; prof = [(c, set()) for c in known]; lanes = sum(1 for c in known if c not in 'pq')
                park = (w - (0.8 if ow else 1.2) - lanes * LANE) / max(1, len(known) - lanes) if len(known) > lanes else None
            elif not esa and not tg.get('bridge') and ST.parks(tg, hw, prof, ow) and room(p, (ST.QUIETW if hw in ST.QUIET else w + 2 * ST.PARK) / 2):      # cars park along both kerbs
                prof = [('q', set())] + prof + [('p', set())]
                if hw in ST.QUIET: w = ST.QUIETW; park = (w - 1.2 - 2 * ST.QUIETL) / 2  # (a quiet street: 36 feet from kerb to kerb, and no lines)
                else: w += 2 * ST.PARK; park = ST.PARK
            sp = seen_of(tg.get('name'), p) if ow and not esa else None              # (round 8, lines3) a seen pair's roadway: its seen width and lanes, from the median out
            if sp:
                rw = sp['q']['roadways'][sp['key']]; code = {'L': ('f', {'left'}), 'T': ('f', set()), 'R': ('f', {'right'}), 'K': ('s', set())}
                sprof = [(code[c][0], set(code[c][1])) for c in rw['lanes']]           # (laid by streets.py layout once its chain's room is reckoned as the map's ways have it: nothing else on the street moves)
            v = ROAD[hw][2]; ms = tg.get('maxspeed', '')
            if ms.endswith('mph') and ms.split()[0].isdigit(): v = int(ms.split()[0]) * 0.44704
            try: layer = int(tg.get('layer', '1' if tg.get('bridge') else '0'))
            except ValueError: layer = 0
            roads.append(dict(id=wid, nd=nd, p=p, cl=lens(p), name=tg.get('name', ''), cls=hw, lanes=lanes, oneway=ow, w=w, laid={e_: True for e_ in beside}, gore=way0(wid) in W.gored, recut=W.recut.get(wid),
                              bridge=bool(tg.get('bridge')) and tg.get('bridge') != 'no', layer=layer, esa=esa, v=v, rev=tg.get('oneway') == '-1', tg=tg, prof=prof, wsrc='seen' if esa else wsrc))
            if park is not None: roads[-1]['park'] = park
            if way0(wid) in VERGES and not esa:                                        # (w31: a strip of grass or earth and the walk behind it, where the aerial picture shows one; not where the map has a house on the walk's place)
                vg_ = []
                for sg_, q_ in zip((-1, 1), VERGES[way0(wid)]):
                    o_ = ((READ_1[way0(wid)][1] if ow and way0(wid) in READ_1 else w / 2) + q_[0] + q_[1]) if q_ else 0.0
                    if q_ and q_[0] >= 0.6:
                        cl_ = lens(p); n_ = max(2, int(cl_[-1] / 5)); hit_ = 0
                        for k_ in range(n_ + 1):
                            (x_, z_), i_ = at(p, cl_, cl_[-1] * k_ / n_); rt_ = right(unit(p[i_ + 1][0] - p[i_][0], p[i_ + 1][1] - p[i_][1])); hit_ += built(x_ + rt_[0] * o_ * sg_, z_ + rt_[1] * o_ * sg_)
                        if hit_ > 0.08 * n_: q_ = None; HAUDIT['strips by the kerb read where a house stands (left out)'] += 1
                    vg_.append(q_)
                roads[-1]['verge'] = vg_
            yl_ = (WAYS_SEEN.get(way0(wid)) or {}).get('yellow')
            if yl_:                                                                  # (w31: its yellow lines where they were seen: about its line, which was drawn onto the middle between its kerbs)
                of_ = WAYS_SEEN[way0(wid)]['off']; mid_ = lambda s_: next((m0 + (m1 - m0) * (s_ - a0) / (a1 - a0) for (a0, m0), (a1, m1) in zip(of_, of_[1:]) if a0 <= s_ <= a1 and a1 > a0), of_[0][1] if s_ < of_[0][0] else of_[-1][1]); roads[-1]['yellow'] = [[(s_, o_ - mid_(s_)) for s_, o_ in l_] for l_ in yl_]
            if wk and wk[1] is None and fit and lws_: roads[-1]['lws'] = lws_; roads[-1]['edged'] = mk_
            if esa and way0(wid) in WAYS_SEEN:                                         # (w46: in the hotel place's box the street keeps that place's kerbs, its lanes lie between them where they were seen)
                q_ = WAYS_SEEN[way0(wid)]; m_ = sum(v for _, v in q_['off']) / len(q_['off']); e_ = [m_ - sum(q_['w']) / 2]
                for v in q_['w']: e_.append(e_[-1] + v)
                e_ = [-w / 2] + e_[1:-1] + [w / 2]; ws_ = [b_ - a_ for a_, b_ in zip(e_, e_[1:])]; pr_ = ST.strips_of(q_['prof'], tg, q_.get('turns'))
                if len(ws_) > 2 and ws_[0] < 1.8 and pr_[0][0] in 'pq': ws_[1] += ws_[0]; ws_, pr_ = ws_[1:], pr_[1:]      # (that place's kerb stands where cars park on the picture: the lane by it is so much wider)
                if len(ws_) > 2 and ws_[-1] < 1.8 and pr_[-1][0] in 'pq': ws_[-2] += ws_[-1]; ws_, pr_ = ws_[:-1], pr_[:-1]
                if min(ws_) > 1.8: roads[-1].update(prof=pr_, lws=ws_, edged=tuple(q_.get('line') or (False, False)), lanes=sum(1 for d, _ in pr_ if d not in 'pqm')); roads[-1].pop('park', None)
                else: print(' the hotel place: lanes that do not go between its kerbs', wid, [round(v, 1) for v in ws_], flush=True)
            if ow and way0(wid) in READ_1 and not esa and not kw:                     # (w28: a divided street's roadway as its kerbs and its lines were read: laid by streets.py layout, as a seen pair is)
                hl_, hr_ = READ_1[way0(wid)]; roads[-1]['read1'] = dict(l=hl_, r=hr_, fit=LAID.get(wid))
                if ROADWAYS_SEEN.get(way0(wid), {}).get('painted'): roads[-1]['painted'] = True   # (w31: paint between it and the roadway beside it, no kerb)
            if sp:
                q_ = sp['q']; roads[-1]['seen_pair'] = dict(id=q_['id'], K=q_['kerb_to_kerb'], taper=q_['lay'].get('taper_m'), prof=sprof, w=rw['w'], lanes=sum(1 for c in rw['lanes'] if c != 'K'),
                                                            lws=list(rw['widths']) if rw.get('widths') and len(rw['widths']) == len(sprof) else None)
        return roads, service, lanes_by_name
    roads, service, lanes_by_name = make_roads(); XS.plan(roads)                 # (freeway: every one-way carriageway's cross-section — xsec.py)
    # ── how high the roads lie that leave the ground (heights.py: by rule — the map gives no heights). A way that is
    # partly up and partly on the ground is cut where it leaves it; what is up (and every freeway) is a structure,
    # drawn by the tiles' own builder (f), and the streets' layout leaves it alone (as it leaves a bridge) ──
    rails = [(wid, W.pts(nd), int(tg.get('layer', '1') if tg.get('layer', '1').lstrip('-').isdigit() else 1), 9.0) for wid, (tg, nd) in W.ways.items()
             if tg.get('railway') == 'light_rail' and tg.get('bridge') and not W.esa(nd) and near(W.pts(nd))]
    for r in roads:                                                                # (a freeway's and a ramp's deck as drawn — lanes and shoulders, as deck() below has it — for heights.py to see where a ramp's deck touches its freeway's)
        if r.get('xs'): tw_, l_, r_ = XS.widths(r); c_ = (r_ - l_) / 2; r['deck'] = (l_ + c_, r_ - c_)   # (freeway: about its lanes' middle — heights_sys.py adds xsec.py's shift where it compares two decks —; its shoulders by HDM Table 302.1)
        elif r['cls'] in FWY_SH or r['cls'] == 'trunk': tw = r['lanes'] * lane_of(r); shl, shr = sides_of(r); r['deck'] = (tw / 2 + shl, tw / 2 + shr)
    over_ = {n for tg, nd in W.ways.values() if tg.get('footway') == 'crossing' for n in nd}
    for r in roads:                                                                # (B3: where the map draws a crosswalk over a ramp, metres along it: heights_sys.py _foot)
        if r['cls'].endswith('_link'): r['walkover'] = [r['cl'][k] for k, n in enumerate(r['nd']) if n in over_]
    wet = [W.pts([n for n in nd if n in W.xz]) for tg, nd in W.ways.values() if tg.get('waterway') in ('drain', 'ditch', 'stream', 'canal', 'river')]   # (26/12: a freeway's bridge over a watercourse of the map: heights_sys.py lays it level where a way on the ground lies too near for it to climb)
    for r in roads:
        if r['bridge'] and r['cls'] in FWY_SH: r['water'] = any(min([ST.line_dist(v, r['p']) for v in q] + [ST.line_dist(v, q) for v in r['p']] + [0.0 for c, d in zip(q, q[1:]) for a, b in zip(r['p'], r['p'][1:]) if HT._cross(a, b, c, d)]) < 14.0 for q in wet if len(q) > 1)
    hprof, haudit = HT.solve(roads, rails); HAUDIT.update({'heights: ' + k: v for k, v in haudit.items()}); FEET.clear(); FEET.update(HT.FEET)
    # (31/12/2026) a ramp's foot: where it ends at the ground the laser has it a finger or two over the ground for some metres (the lie of the land: this world's is level), and the way was not cut where it leaves the ground. A crosswalk
    # painted over its mouth fell away there, being on a deck two centimetres up (the entry to I-405 south from Inglewood Avenue, (3096, 3600)): so far from its end as it is less than a hand up it lies on the ground
    low_ = {n for r in roads if not hprof.get(r['id']) for n in (r['nd'][0], r['nd'][-1])}                                                  # (the ends of what lies on the ground)
    for r in roads:                                                                # (31/12/2026) … and a freeway where it goes on as a way on the ground: the Gardena Freeway began at a step of ten centimetres, (9735, 5557), and lay so for ninety metres before it goes down
        hp = hprof.get(r['id'])
        if not hp or r['cls'].endswith('_link') or any(r['tg'].get(q) not in (None, 'no') for q in ('bridge', 'tunnel')): continue
        h = [q[1] for q in hp]; d = [q[0] for q in hp]; flat = False
        for I, n in ((range(len(h)), r['nd'][0]), (range(len(h) - 1, -1, -1), r['nd'][-1])):
            if n not in low_ or not 0 < h[I[0]] <= 0.13: continue
            for i in I:
                if not 0 <= h[i] <= 0.13: break
                flat = flat or h[i] > 0; h[i] = 0.0
        if flat: hprof[r['id']] = list(zip(d, h)); HAUDIT["heights: a freeway a hand over the ground where it goes on as a way on it, laid on it"] += 1
    for r in roads:
        hp = hprof.get(r['id'])
        if not hp or not r['cls'].endswith('_link') or any(r['tg'].get(q) not in (None, 'no') for q in ('bridge', 'tunnel')): continue
        h = [q[1] for q in hp]; d = [q[0] for q in hp]; flat = False
        for I, end in ((range(len(h)), d[0]), (range(len(h) - 1, -1, -1), d[-1])):
            if abs(h[I[0]]) > 0.02: continue
            for i in I:
                if not (0 <= h[i] < 0.09 and abs(d[i] - end) < 40.0): break
                flat = flat or h[i] > 0; h[i] = 0.0
        if flat: hprof[r['id']] = list(zip(d, h)); HAUDIT["heights: a ramp's foot a hand over the ground, laid on it"] += 1
    pieces = split_by_height(W, roads, hprof)
    # A ramp that meets a street at grade lies on the street across its pavement (its foot: heights.py lays it there,
    # in the one system). It is held, not cut where it leaves the ground: a ramp cut there would be a new way to the
    # routes, and their lines would move. Its deck is not drawn on the street's pavement (structure: bit 8), and the
    # street's walk drops to an apron across its mouth (MOUTHS, laid as DRIVES are). Two such ramps that go on into one
    # node at their far ends share a deck there: neither is held (each one's deck is drawn whole)
    split_ids = {o for o, _, _ in pieces.values()}; MOUTHS[:] = []; HELD.clear()
    by_far = collections.defaultdict(list)
    for r in roads:
        if r['id'] in hprof and r['cls'].endswith('_link') and r['id'] not in split_ids:
            n = held_far(roads, r, hprof[r['id']])
            if n is not None: by_far[n].append(r['id'])
    for n, rids in by_far.items():
        if len(rids) > 1: HAUDIT['heights: ramps not held: they share a deck with another ramp'] += len(rids); continue
        HELD.add(rids[0]); HAUDIT['heights: ramps held level across the street they meet'] += 1
    for r in roads:                                                                # (every ramp that meets a street at grade, held or not: the walk drops across its mouth)
        if r['id'] in hprof and r['cls'].endswith('_link') and r['id'] not in split_ids: MOUTHS.extend(ramp_mouths(roads, r, hprof[r['id']]))
    # (the streets whose width changes along them are cut only now: they lie on the ground, and the heights above are
    # worked out over the whole network in an order that the cut ways would change — 10 km off, a ramp would rise)
    sc = seen_pair_plan(W); cuts_ = {k: list(v) + list(sc.get(k, ())) for k, v in CUTS.items()}; cuts_.update({k: v for k, v in sc.items() if k not in CUTS})   # (round 8, lines3: where a seen pair's hold ends)
    HAUDIT['streets: ways cut where a seen pair\'s hold ends'] = sum(len(v) for v in sc.values())
    cuts = HAUDIT['streets: ways cut where a known width begins'] = cut_ways(W, cuts_)
    accel = accel_lanes(W); HAUDIT['freeways: lanes to join on laid past an entrance the map adds none at'] = sum(1 for i_ in accel if i_.endswith('~0'))
    if pieces or cuts or accel: roads, service, lanes_by_name = make_roads(); XS.plan(roads)
    if LINES_A: print(' lanes on the lines read off the picture:', dict(LINES_A), flush=True)
    for r in roads:
        hp = hprof.get(r['id'])
        if r['id'] in accel:                                                       # (B3: a piece of a freeway's way: its stretch of the way's heights)
            hp, at_ = [], 0.0
            for o, d0, d1 in (accel[r['id']] if isinstance(accel[r['id']], list) else [accel[r['id']]]):   # (w25: … or of the ways it was made of)
                full = hprof.get(o) or []
                if not full: hp = None; break
                hp += [(at_, HT.height(full, d0))] + [(at_ + d - d0, h) for d, h in full if d0 < d < d1] + [(at_ + d1 - d0, HT.height(full, d1))]; at_ += d1 - d0
            if hp: hp = [q for i, q in enumerate(hp) if i == 0 or q[0] > hp[i - 1][0] + 1e-6]
        if r['id'] in pieces:
            o, d0, d1 = pieces[r['id']]; full = hprof.get(o) or []
            hp = [(0.0, HT.height(full, d0))] + [(d - d0, h) for d, h in full if d0 < d < d1] + [(d1 - d0, HT.height(full, d1))]
            if max(off_(h) for _, h in hp) > HT_UP:                                    # (a piece off the ground begins where its way leaves the ground, HT_UP up: it comes down to the ground there over GROUND_FADE, no step to the piece on the ground)
                L = d1 - d0; h0 = hp[0][1] if d0 > 0 else 0.0; h1 = hp[-1][1] if d1 < (full[-1][0] if full else L) - 1e-6 else 0.0
                ds = sorted({d for d, _ in hp} | {k * 1.0 for k in range(int(L) + 1) if k < GROUND_FADE or k > L - GROUND_FADE})
                hp = [(d, toward0(HT.height(hp, d) - h0 * max(0.0, 1 - d / GROUND_FADE) - h1 * max(0.0, 1 - (L - d) / GROUND_FADE), HT.height(hp, d))) for d in ds]
        up = bool(hp) and max(off_(h) for _, h in hp) > HT_UP
        laid_ = any(r.get('laid', {}).values())                                    # (w41: … a ramp beside its freeway as seen too, on the ground or not)
        r['struct'] = r['cls'] == 'motorway' or up or laid_; r['hp'] = hp if up else (hp or [(0.0, 0.0), (r['cl'][-1], 0.0)]) if laid_ else None
        r['bridge'] = r['struct']                                                # (the streets' layout passes over structures as it passed over bridges)
    on_ground = {n for r in roads if not r['struct'] for n in r['nd']}            # a deck that ends at a way on the ground comes down to it there, over GROUND_FADE: no step
    def come_down():
        for r in roads:
            if not r.get('hp') or r['cls'] == 'motorway': continue
            L = r['cl'][-1]; h0 = HT.height(r['hp'], 0.0) if r['nd'][0] in on_ground else 0.0; h1 = HT.height(r['hp'], L) if r['nd'][-1] in on_ground else 0.0
            if off_(h0) > 0.02 or off_(h1) > 0.02:
                ds = sorted({d for d, _ in r['hp']} | {float(k) for k in range(int(L) + 1) if k < GROUND_FADE or k > L - GROUND_FADE} | {L})
                r['hp'] = [(d, toward0(HT.height(r['hp'], d) - h0 * max(0.0, 1 - d / GROUND_FADE) - h1 * max(0.0, 1 - (L - d) / GROUND_FADE), HT.height(r['hp'], d))) for d in ds]; HAUDIT['heights: decks brought down to the way on the ground they end at'] += 1
    come_down()
    HAUDIT.update(one_level(roads))
    come_down()                                                                    # (31/12/2026: and once more: a loop laid level with the one beside it, still 34 cm up, ended over the street it goes on as: the exit to El Segundo Boulevard, (2035, 769))
    # (w28) a ramp that comes down to the ground and lies a hand under it for a while (the measured heights' own slack: −0.07 m by
    # (2020, 743), the exit to El Segundo Blvd) lies ON it: left below, the ground was opened over it like a cut's and walls stood in the
    # street. Only a dip that ends within the way (a cut going on into the next way is a cut), and none in a tunnel
    for r in roads:
        hp = r.get('hp')
        if not hp or r['tg'].get('tunnel') not in (None, 'no'): continue
        h = [q[1] for q in hp]; n_, k, low = len(h), 0, False
        while k < n_:
            if h[k] >= 0: k += 1; continue
            j = k
            while j + 1 < n_ and h[j + 1] < 0: j += 1
            if min(h[k:j + 1]) > -0.25 and (k > 0 or h[0] > -0.02) and (j < n_ - 1 or h[-1] > -0.02): h[k:j + 1] = [0.0] * (j - k + 1); low = True
            k = j + 1
        if low: r['hp'] = [(q[0], y) for q, y in zip(hp, h)]; HAUDIT['heights: a hand under the ground, laid on it'] += 1
    # ── one width per stretch (round 7, streets.py stretch_widths): a pocket is paint inside the kerbs ──
    # (one-way roadways are not in it yet: a divided road's pocket is cut into its median and its outer kerb runs
    # straight, which a roadway laid about the map's line cannot do. Tried and undone — bake 1: the pocket's lane painted
    # at the left moved Inglewood Ave's southbound lanes 1.7 m from the two-way street they begin at (13 routes held, side
    # jerk 3.5–4.0); bake 2: half the room painted either side, the lanes unmoved — the lines jogged at every pocket (lines
    # jumping sideways 291 → 1195); bake 3: those lines led across — 1393, centre lines stepping 25. notes/w7-streets.md)
    stretch_street = lambda r: not r['bridge'] and r['name'] and r['cls'] in ROAD and not r['cls'].startswith('motorway') and not r['cls'].endswith('_link') and not r['oneway']
    STRETCHES[:], sa = ST.stretch_widths(roads, stretch_street, LANE); STREET_A.update(sa)
    for ri, r in enumerate(roads): r['hw'] = r['w'] / 2; r['ri'] = ri

    # ── where the paving is, to keep other things off it: segments by 30 m square ──
    seggrid = collections.defaultdict(list)
    def lay(p, hw, tag):
        for (ax, az), (bx, bz) in zip(p, p[1:]):
            for gx in range(int(math.floor((min(ax, bx) - hw - 6) / CELL)), int(math.floor((max(ax, bx) + hw + 6) / CELL)) + 1):
                for gz in range(int(math.floor((min(az, bz) - hw - 6) / CELL)), int(math.floor((max(az, bz) + hw + 6) / CELL)) + 1): seggrid[(gx, gz)].append((ax, az, bx, bz, hw, tag))
    for r in roads:
        if not r['bridge']: lay(r['p'], r['hw'], r['id'])
    for sv in service: lay(sv['p'], sv['hw'], sv['id'])
    SERVICE_IDS = {sv['id'] for sv in service}
    def paved_service(x, z, margin):                                              # (a service way: the streets' own paving is in their outlines, medians and islands apart)
        for ax, az, bx, bz, hw, tag in seggrid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            if tag not in SERVICE_IDS: continue
            L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L2))
            if math.hypot(ax + (bx - ax) * t - x, az + (bz - az) * t - z) < hw + margin: return True
        return False
    def by_street(x, z):                                                           # (E: on a street or its walk, as they are laid (`driven`, WALKISH below): a stall comes right up to the walk's back and no further)
        pt_ = SPoint(x, z); return bool(len(wtree.query(pt_, predicate='intersects')) or len(dtree.query(pt_, predicate='intersects')))
    SAME = {}                                                                      # (round 9, sides) a street's ways by its name, for the street trees' test
    def paved(x, z, margin, skip=None):
        for ax, az, bx, bz, hw, tag in seggrid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            if tag == skip or (isinstance(skip, frozenset) and tag in skip): continue
            L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L2))
            if math.hypot(ax + (bx - ax) * t - x, az + (bz - az) * t - z) < hw + margin: return True
        return False
    # ── the streets: lanes and their lines, where roads meet, kerbs and walks (streets.py) ──
    GROUND_DECKS = []                                                              # (a ramp's deck where it lies on the ground, 0.25 m up or less: roadway to the streets' rule, so no walk, kerb or corner lies across its mouth)
    for r in roads:
        if not r.get('struct') or not r.get('hp') or not r['cls'].endswith('_link'): continue
        tw = r['lanes'] * lane_of(r); shl, shr = sides_of(r); L = r['cl'][-1]; ds = [min(L, 2.0 * k) for k in range(int(L / 2) + 2)]
        for a, b in zip(ds, ds[1:]):
            if b <= a or off_(HT.height(r['hp'], a)) > 0.25 or off_(HT.height(r['hp'], b)) > 0.25: continue
            (ax, az), i = at(r['p'], r['cl'], a); (bx, bz), _ = at(r['p'], r['cl'], b); ux, uz = unit(bx - ax, bz - az); wl, wr = tw / 2 + shl, tw / 2 + shr
            GROUND_DECKS.append(([(ax + uz * wl, az - ux * wl), (bx + uz * wl, bz - ux * wl), (bx - uz * wr, bz + ux * wr), (ax - uz * wr, az + ux * wr)], 0))
    S = ST.layout(W, roads, service, DRIVES + [m[:3] for m in MOUTHS], MEDIAN_W, ISLANDS, CROSSWALKS, WALKS, MEDIANS, decks=GROUND_DECKS, centres=CENTRES, drive_w=DRIVE_W)
    # each signal's yellow, per junction and group: the longest its approaches' posted speeds ask (the map's maxspeed, else
    # the class's: ROAD) — CA MUTCD Table 4D-101.b(CA), YELLOW_BY_MPH (index.json `yellow`; engine/world/signals.js)
    YELLOW.clear()
    for *_, grp, sig, info in S['poles']:
        mph = 5 * int(round((info.get('v') or 11.2) / 0.44704 / 5)); y =YELLOW_BY_MPH[max(15, min(60, mph))]
        ys = YELLOW.setdefault(str(sig), [0.0, 0.0]); ys[grp] = max(ys[grp], y)
    HAUDIT.update({'signals: yellows timed (junction groups)': sum(1 for ys in YELLOW.values() for y in ys if y)})
    STREET_HITS.clear(); STREET_HITS.update(ST.stretch_audit(roads, ST.DEBUG['jnode']))
    planted = {nm for (_, _), nm in S['medians'] if nm in MEDIANS and 'tree' in MEDIANS[nm] or any(n in nm for n in MEDIAN_PALMS)}   # (a median spot is planted only on the streets that have it: MEDIANS, MEDIAN_PALMS — as the planting below)
    STREET_HITS['trees or palms of a median or an island whose bed is gone'] = [q for q, nm in S['bedless'] if nm in planted]
    # where streets meet, the paving stops at a raised deck's edge: a crossing paved out between a divided road's two
    # roadways reached under the two ramps up from Atwood Way (to their merge 33 m off), and their edges had no wall to
    # stand on — the dark block at the left of every route's first metres up. Under a deck more than 0.25 m up the ground
    # is the deck's own: fill, or the ground under a bridge, and 2.5 m beside it
    raised = []
    for r in roads:
        if not r.get('struct') or not r.get('hp') or r['layer'] < 0: continue
        if r['cls'] in FWY_SH or r['cls'] == 'trunk': tw = r['lanes'] * XS.lane_w(r['tg']); shl, shr = sides_of(r)
        else: tw = r['w']; shl = shr = 2.1
        L = r['cl'][-1]; ds = [min(L, 2.0 * k) for k in range(int(L / 2) + 2)]
        for a, b in zip(ds, ds[1:]):
            if b <= a or min(HT.height(r['hp'], a), HT.height(r['hp'], b)) <= 0.25: continue
            (ax, az), _ = at(r['p'], r['cl'], a); (bx, bz), _ = at(r['p'], r['cl'], b); ux, uz = unit(bx - ax, bz - az); wl, wr = tw / 2 + shl, tw / 2 + shr
            raised.append(SPolygon([(ax + uz * wl, az - ux * wl), (bx + uz * wl, bz - ux * wl), (bx - uz * wr, bz + ux * wr), (ax - uz * wr, az + ux * wr)]).buffer(2.5))   # (and 2.5 m beyond its edge, the foot of its wall: a gore between two ramps is ground)
    rtree = STRtree(raised); polys_ = []
    for kind_, pts in S['polys']:
        g = SPolygon(pts).buffer(0); hit = rtree.query(g, predicate='intersects') if not g.is_empty else []
        if not len(hit): polys_.append((kind_, pts)); continue
        rest = g.difference(shapely_union([raised[k] for k in ST.by_thing(hit, raised)])); HAUDIT['bridges: paving where streets meet taken back from under a raised deck, m2'] += int(g.area - rest.area)
        todo = list(getattr(rest, 'geoms', None) or [rest])
        while todo:                                                                # (an outline has no holes: one with a hole is cut in two through it)
            part = todo.pop()
            if part.geom_type != 'Polygon' or part.area <= 0.5: continue
            if not part.interiors: polys_.append((kind_, list(part.exterior.coords)[:-1])); continue
            hx = SPolygon(part.interiors[0]).centroid.x; x0, z0, x1, z1 = part.bounds
            for half in (part.intersection(sbox(x0 - 1, z0 - 1, hx, z1 + 1)), part.intersection(sbox(hx, z0 - 1, x1 + 1, z1 + 1))): todo.extend(getattr(half, 'geoms', None) or [half])
    S['polys'] = polys_
    snode = collections.defaultdict(list)                                         # a node → the structures through it
    stgrid = collections.defaultdict(list)                                        # a 50 m square → (structure, segment) passing within 30 m of it
    for r in roads:
        if r.get('struct'):
            for n in r['nd']: snode[n].append(r)
            P = r['p']
            for k in range(len(P) - 1):
                (ax, az), (bx, bz) = P[k], P[k + 1]
                for gx in range(int((min(ax, bx) - 30) // 50), int((max(ax, bx) + 30) // 50) + 1):
                    for gz in range(int((min(az, bz) - 30) // 50), int((max(az, bz) + 30) // 50) + 1): stgrid[(gx, gz)].append((r, k))
    OPPOSITE = []                                                                # (w25: the yellow lines between two ramps that run opposite ways, side by side: laid with the paint)
    JOINT, PAIRED = {}, {}; JPT = {}                                           # (JPT, xsec5: a joint's one row — the point both pieces end on)
    def laid_line(q, qp):
        """(w25) a structure's line where its deck is drawn: moved by its cross-section's shift (xsec.py). A joint squared to the MAP's line had
        its two ends 11° off the deck's own way where a ramp is drawn beside its freeway: a jog of 0.3 m in the edge lines at (2895, 3322)"""
        if not q.get('xs'): return qp
        c_ = lens(qp); k_ = q['cl'][-1] / (c_[-1] or 1.0); N_ = normals(qp)
        return [(x + n[0] * XS.shift_at(q, d * k_), z + n[1] * XS.shift_at(q, d * k_)) for (x, z), n, d in zip(qp, N_, c_)]
    def ends_of(q):
        """a structure's line as structure() resamples it (as it is drawn), and the unit vectors out of it at its start and its end"""
        qp = laid_line(q, resample_bend(q['p'], 6.0)); return qp, unit(qp[0][0] - qp[1][0], qp[0][1] - qp[1][1]), unit(qp[-1][0] - qp[-2][0], qp[-1][1] - qp[-2][1])
    def joint_w(r, pp, cl, k, e):
        """the joint a piece's end (e: 0 its first point, −1 its last; k: that point in pp) shares with the deck it goes
        on into → w, the vector out of this piece its end is squared to (centimetres, GRID a metre; 1 m long) — or None. Within a
        way: a tile's edge, w along the way (from the point before to the point after). At the way's end: the one other
        structure that ends there going on from it (within 45°, its height there within 0.15 m), each the other's best —
        the same class, then the same ref, then the nearest in direction; both get the same w, of opposite signs (the bisector of their two directions)"""
        n_ = len(pp) - 1
        if 0 < k < n_:
            lp = laid_line(r, pp); a, b = lp[k - 1], lp[k + 1]; u = unit(b[0] - a[0], b[1] - a[1]); u = u if e else (-u[0], -u[1])
            return (int(round(u[0] * GRID)), int(round(u[1] * GRID)))
        key = (r['id'], 0 if k == 0 else 1)
        if key in JOINT: return JOINT[key]
        def best(q, qe):
            n = q['nd'][0 if qe == 0 else -1]; _, o0, o1 = ends_of(q); out = o0 if qe == 0 else o1
            hq = HT.height(q['hp'], 0.0 if qe == 0 else q['cl'][-1]) if q.get('hp') else 0.0; found = None
            for o in snode[n]:
                if o is q: continue
                for oe in ((0,) if o['nd'][0] == n else ()) + ((1,) if o['nd'][-1] == n else ()):
                    _, p0, p1 = ends_of(o); oo = p0 if oe == 0 else p1; c = -(out[0] * oo[0] + out[1] * oo[1])   # (cos of the turn from q on into o)
                    ho = HT.height(o['hp'], 0.0 if oe == 0 else o['cl'][-1]) if o.get('hp') else 0.0
                    rank = (o['cls'] == q['cls'], o['tg'].get('ref') == q['tg'].get('ref'), c)   # (the same road where there is a choice, as heights.py's chains: at a split the freeway goes on into the freeway, not into the link that leaves it straighter)
                    if c > math.cos(math.radians(45)) and abs(ho - hq) <= 0.15 and (found is None or rank > found[0]): found = (rank, o, oe, out, oo)
            return found
        qe = 0 if k == 0 else 1; f1 = best(r, qe); JOINT[key] = None
        if f1 is None: return None
        _, o, oe, out, oo = f1; f2 = best(o, oe)
        if f2 is None or f2[1] is not r or f2[2] != qe: return None
        A, B = sorted([(r['id'], qe, out), (o['id'], oe, oo)])                    # (the same w for both, whichever is built first)
        u = unit(A[2][0] - B[2][0], A[2][1] - B[2][1])
        wa = (int(round(u[0] * GRID)), int(round(u[1] * GRID))); JOINT[(A[0], A[1])] = wa; JOINT[(B[0], B[1])] = (-wa[0], -wa[1])
        PAIRED[(A[0], A[1])] = (B[0], B[1]); PAIRED[(B[0], B[1])] = (A[0], A[1])
        return JOINT[key]
    def xs_laid(r, pp=None, cl=None, Nn=None):
        """(freeway, xsec.py) where a deck is laid, as the tiles have it: its line (each point moved right of the map's by
        xsec.py's shift, along Nn), and its header's half widths (the lanes' half + the widest left shoulder or median,
        + the right shoulder; decimetres up). THE one reader: structure() writes the tiles from it, and what plants and
        stands by a deck (sgrid) tests against it"""
        if pp is None: pp = resample_bend(r['p'], 6.0)
        if cl is None: cl = lens(pp)
        if Nn is None: Nn = normals(pp)
        xs_ = r['xs']; t_ = xs_['tw'] / 2
        hl = math.ceil((t_ + max(XS.median_at(r, d)[0] for d in cl)) * 10) / 10; hr = math.ceil((t_ + xs_['shr']) * 10) / 10
        lp = [(pp[k][0] + Nn[k][0] * XS.shift_at(r, cl[k]), pp[k][1] + Nn[k][1] * XS.shift_at(r, cl[k])) for k in range(len(pp))]
        el, er = xs_edges(r, lp, Nn); hl, hr = (max([h] + [math.ceil((t_ + v) * 10) / 10 for v in E if v is not None]) for h, E in ((hl, [q and q[0] for q in el]), (hr, [q and q[0] for q in er])))   # (w43: … or out to where its paving was seen to end)
        return lp, hl, hr
    def xs_edges(r, lp, Nn):
        """(w43) from the lanes' left and right edge out to where the paving ends, per point of the deck's line as laid, where that was seen (freeway.json `edges`), else None"""
        t_ = r['xs']['tw'] / 2; w_ = re.split('[~#@]', str(r['id']))[0]
        def on(E, most=9.0):                                                          # (w46: what was read runs on to the way's end where it stops within nine metres of it: a line read as far as the joint missed the joint's own cross-section, which lies aslant, and the paving stepped in by two to four metres there and out again)
            for I in (range(len(E)), range(len(E) - 1, -1, -1)):
                k = next((i for i in I if E[i] is not None), None)
                if k is not None and math.dist(lp[k], lp[I[0]]) <= most:
                    for i in I:
                        if i == k: break
                        E[i] = E[k]
            return E
        return (on([XS.edge_seen(x - n[0] * t_, z - n[1] * t_, -n[0], -n[1], 'L', w_) for (x, z), n in zip(lp, Nn)]), on([XS.edge_seen(x + n[0] * t_, z + n[1] * t_, n[0], n[1], 'R', w_) for (x, z), n in zip(lp, Nn)])) if XS.EDGES else ([None] * len(lp),) * 2
    # … and so do the walks and the aprons, under a deck that stands on fill: from a quarter metre up to PIER_UP a deck
    # is fill held by walls (nothing passes under it), and a walk under it would be inside the fill — the wall's foot
    # then stood on the walk, so no wall stood, and the deck hung over the walk on nothing (the on-ramp from Inglewood
    # Ave at (3087, 3596)). The walk stops WALK_CLEAR short of the deck's edge, where the wall stands; what of it is
    # left beside the deck is an outline with its kerb, as where a walk lay on a roadway (streets.py: roadway_first).
    # From PIER_UP up the deck is a bridge, its underside 2.4 m or more over the ground: a walk under it stays
    # (Inglewood Ave's under I-405)
    def cut_walks_under_fill():                                                  # (its names its own)
        fillg = []
        for r in roads:
            if not r.get('struct') or not r.get('hp') or r['layer'] < 0: continue
            if r['cls'] in FWY_SH or r['cls'] == 'trunk': tw = r['lanes'] * XS.lane_w(r['tg']); shl, shr = sides_of(r)
            else: tw = r['w']; shl = shr = 2.1
            wl, wr = tw / 2 + shl, tw / 2 + shr
            pp = resample_bend(r['p'], 6.0); cl = lens(pp); ys = [HT.height(r['hp'], d) for d in cl]; n = len(pp)   # (the deck as the tiles draw it: its points every 6 m, each edge point square to the line through its neighbours)
            if r.get('xs'): pp, wl, wr = xs_laid(r, pp, cl); pp = list(pp)                 # (31/12/2026: … and where it lies: its lanes set over from the map's line, its shoulders as seen. About the map's line the fill missed the ramp from Imperial Highway up to I-105 by two metres at (-572, -921), and a walk ran on under its edge)
            # … and at a joint where its deck goes on into another's, its end squared to the joint as the tiles square it
            # (structure(): a point put 2 m — or 1 m — in from the end along the joint's vector w, so the end's
            # cross-section is square to w). Squared to its own last segment instead, the fill's end missed the deck as
            # drawn by a metre where the entry from Inglewood Ave to I-405 north bends at its joint (3097, 3453): the
            # walk ran on under the deck's edge there, and no wall stood (bridges' audit 'deck edge on fill over a walk')
            both = n == 2 and all(joint_w(r, pp, cl, k, e) is not None and ys[k] > HT_UP for e, k in ((0, 0), (-1, n - 1)))
            ins = []
            for e, k in ((0, 0), (-1, n - 1)):
                w1 = joint_w(r, pp, cl, k, e) if ys[k] > HT_UP and n >= 2 else None
                if w1 is None: continue
                nb_ = pp[n - 2] if e else pp[1]; seg = math.hypot(pp[k][0] - nb_[0], pp[k][1] - nb_[1]); L1 = math.hypot(*w1)
                sx, sz = (pp[k][0] - nb_[0]) / max(1e-9, seg), (pp[k][1] - nb_[1]) / max(1e-9, seg)
                turn = math.acos(max(-1.0, min(1.0, abs(sx * w1[0] + sz * w1[1]) / L1))); need = max(wl, wr) * math.tan(turn) + 0.2
                m = next((m for m in ((1, 2) if seg < 4.5 else (2, 1)) if need <= m * L1 / GRID <= (0.35 if both else 0.8) * seg), None)
                if m is None: continue
                d = cl[k] - m * L1 / GRID if e else cl[k] + m * L1 / GRID
                ins.append((e, (pp[k][0] - m * w1[0] / GRID, pp[k][1] - m * w1[1] / GRID), HT.height(r['hp'], d)))
            for e, q, y in sorted(ins, key=lambda t: t[0]):
                if e: pp.insert(len(pp) - 1, q); ys.insert(len(ys) - 1, y)
                else: pp.insert(1, q); ys.insert(1, y)
            n = len(pp)
            def edge(i, o):
                a, b = pp[max(0, i - 1)], pp[min(n - 1, i + 1)]; ux, uz = unit(b[0] - a[0], b[1] - a[1]); return (pp[i][0] - uz * o, pp[i][1] + ux * o)
            for k in range(n - 1):
                if max(ys[k], ys[k + 1]) <= 0.25 or min(ys[k], ys[k + 1]) >= PIER_UP: continue
                q = SPolygon([edge(k, -wl), edge(k + 1, -wl), edge(k + 1, wr), edge(k, wr)])
                fillg.append((q if q.is_valid else q.buffer(0)).buffer(WALK_CLEAR, quad_segs=2))
        ftree = STRtree(fillg)
        def fill_near(g):
            hit = ftree.query(g, predicate='intersects'); return shapely_union([fillg[k] for k in ST.by_thing(hit, fillg)]) if len(hit) else None   # (in the order of the things themselves: streets.py, gkey)
        def outlines(kind, g, F, kerbline):
            """what of g lies off the fill F, as walks' outlines; its kerb where its edge runs along kerbline"""
            rest = g.difference(F); n0 = 0
            for p in ST.polys_of(rest):
                for q in ST.no_holes(p):
                    q = ST.orient(ST.canon(q).simplify(0.01), 1.0)
                    if q.area < 0.05 or q.area / max(q.length, 1e-6) < 0.04: continue
                    rw = list(q.exterior.coords)[:-1]; n = len(rw)
                    if n < 3: continue
                    if kind == ST.WALK and q.area / max(q.length, 1e-6) < 0.5:          # (what is left of a walk narrower than a metre — area over outline under 0.5 — is no walk: it drops to an apron, as across a ramp's mouth. Where a ramp's deck ends slanted at the street, a triangle of walk was left across its mouth and the car turning in or out ran over its kerb: (3101, 3454) the entry to I-405 north from Inglewood Ave, (693, −913) the exit from I-105 to Nash St)
                        S['walks'].append((ST.APRON, rw, [])); n0 += 1; HAUDIT['bridges: walks left narrower than a metre beside a deck on fill, made aprons'] += 1; continue
                    kerb = [kerbline is not None and kerbline.distance(SPoint((rw[i][0] + rw[(i + 1) % n][0]) / 2, (rw[i][1] + rw[(i + 1) % n][1]) / 2)) < 0.08 for i in range(n)]
                    runs = []
                    if all(kerb): runs = [(0, n)]
                    elif any(kerb):
                        s0 = next(i for i in range(n) if kerb[i] and not kerb[i - 1]); i = s0
                        while True:
                            if kerb[i] and not kerb[i - 1]:
                                c = 0
                                while kerb[(i + c) % n] and c < n: c += 1
                                runs.append((i, c))
                            i = (i + 1) % n
                            if i == s0: break
                    S['walks'].append((kind, rw, runs)); n0 += 1
            HAUDIT['bridges: walk and apron taken back from under a deck on fill, m2'] += g.area - rest.area
            return n0
        quad_ = lambda a, b: ST.valid([(a[2], a[3]), (b[2], b[3]), (b[4], b[5]), (a[4], a[5])])
        bands_ = []
        for kind_, pts in S['bands']:
            if kind_ not in (ST.WALK, ST.APRON): bands_.append((kind_, pts)); continue
            hits = []
            for a, b in zip(pts, pts[1:]):
                qs = quad_(a, b); hits.append(any(len(ftree.query(q, predicate='intersects')) for q in qs))
            if not any(hits): bands_.append((kind_, pts)); continue
            sl = []                                                                    # a metre at a time where it comes near a deck on fill
            for (a, b), h in zip(zip(pts, pts[1:]), hits):
                if not h: sl.append((a, b, False)); continue
                m = max(1, math.ceil(max(math.hypot(b[2] - a[2], b[3] - a[3]), math.hypot(b[4] - a[4], b[5] - a[5])) / ST.SLICE))
                mid = [tuple(a[k] + (b[k] - a[k]) * t / m for k in range(6)) for t in range(m + 1)]
                for c, d in zip(mid, mid[1:]): sl.append((c, d, any(len(ftree.query(q, predicate='intersects')) for q in quad_(c, d))))
            runs_ = []
            for a, b, h in sl:
                if runs_ and runs_[-1][1] == h: runs_[-1][0].append(b)
                else: runs_.append([[a, b], h])
            for k, (ps, h) in enumerate(runs_):                                        # (a stretch clear of it too short to be a strip goes with the outline)
                if not h and math.hypot(ps[-1][2] - ps[0][2], ps[-1][3] - ps[0][3]) < 0.5 and len(runs_) > 1: runs_[k][1] = True
            merged = []
            for ps, h in runs_:
                if merged and merged[-1][1] == h: merged[-1][0].extend(ps[1:])
                else: merged.append([list(ps), h])
            for ps, h in merged:
                if not h: bands_.append((kind_, ps)); continue
                g = shapely_union([q for a, b in zip(ps, ps[1:]) for q in quad_(a, b)]); F = fill_near(g)
                if F is None or g.intersection(F).area < 0.01: bands_.append((kind_, ps)); continue
                outlines(kind_, g, F, SLine([(q[2], q[3]) for q in ps])); HAUDIT['bridges: walks and aprons cut short of a deck on fill'] += 1
        S['bands'] = bands_
        corners_ = []
        for kerb, back in S['corners']:
            gs = ST.valid(list(kerb) + list(back)); g = shapely_union(gs) if gs else None; F = fill_near(g) if g is not None else None
            if F is None or g.intersection(F).area < 0.01: corners_.append((kerb, back)); continue
            outlines(ST.WALK, g, F, SLine(kerb) if len(kerb) >= 2 else None); HAUDIT['bridges: walks and aprons cut short of a deck on fill'] += 1
        S['corners'] = corners_
        walks_, old = [], S['walks']; S['walks'] = walks_
        gtree_ = [SPolygon(q).buffer(0.3, quad_segs=2) for q, _ in GROUND_DECKS]; gtree = STRtree(gtree_) if gtree_ else None
        for kind_, rw, runs in old:
            gs = ST.valid(rw) if kind_ in (ST.WALK, ST.APRON) else []; g = shapely_union(gs) if gs else None; F = fill_near(g) if g is not None else None
            if F is None or g.intersection(F).area < 0.01:
                if kind_ == ST.WALK and g is not None and gtree is not None and g.area / max(g.length, 1e-6) < 0.5 and len(gtree.query(g, predicate='intersects')):   # (… and so does one beside a ramp's deck where it lies on the ground: the triangles across the mouths of the Inglewood Ave entry to I-405 north (3101, 3454) and of the I-105 exit to Nash St (693, −913) were the streets' own outlines, cut by that deck)
                    walks_.append((ST.APRON, rw, [])); HAUDIT['bridges: walks left narrower than a metre beside a deck on fill, made aprons'] += 1; continue
                walks_.append((kind_, rw, runs)); continue
            n = len(rw); kl = [SLine([rw[(a + c) % n] for c in range(m + 1)]) for a, m in runs]
            outlines(kind_, g, F, shapely_union(kl) if kl else None); HAUDIT['bridges: walks and aprons cut short of a deck on fill'] += 1
        HAUDIT['bridges: walk and apron taken back from under a deck on fill, m2'] = int(HAUDIT['bridges: walk and apron taken back from under a deck on fill, m2'])
    cut_walks_under_fill()
    if os.environ.get('STREETS_WHERE'):                                          # where the streets' rules gave up, and every crossing — for whoever looks at them from above
        json.dump(dict(where=ST.WHERE, crossings=[[round(j['p'][0], 1), round(j['p'][1], 1), len(j['legs']), int(j['signal'])] for j in S['junctions']]), open(os.environ['STREETS_WHERE'], 'w'))

    # ── tiles ── (two sheets of them are laid: the world's, and — the streets only, within that place's ground — the
    # hotel place's, for its own page: SHEET is the one being laid, and the rectangle it keeps to)
    tiles = collections.defaultdict(lambda: collections.defaultdict(list))
    SHEET = [tiles, None]
    def loc(p, i, j): return [v for x, z in p for v in (int(round((x - i * T) * 10)), int(round((z - j * T) * 10)))]
    def inb(x, z): return within(x, z) and (SHEET[1] is None or (SHEET[1][0] <= x < SHEET[1][2] and SHEET[1][1] <= z < SHEET[1][3]))
    def square(i, j):
        """the square (i, j), cut to the sheet's rectangle: x0, z0, x1, z1 — or None where the sheet has none of it"""
        if not within(i * T + 1, j * T + 1): return None
        q = (i * T, j * T, (i + 1) * T, (j + 1) * T); R = SHEET[1]
        if R is not None: q = (max(q[0], R[0]), max(q[1], R[1]), min(q[2], R[2]), min(q[3], R[3]))
        return q if q[2] > q[0] and q[3] > q[1] else None
    def lines(key, head, p, k=10):
        xs = [q[0] for q in p]; zs = [q[1] for q in p]
        for i in range(int(math.floor(min(xs) / T)), int(math.floor(max(xs) / T)) + 1):
            for j in range(int(math.floor(min(zs) / T)), int(math.floor(max(zs) / T)) + 1):
                sq = square(i, j)
                if sq is None: continue
                for piece in clip(p, *sq):
                    if lens(piece)[-1] > 0.15: SHEET[0][(i, j)][key].append(head + [v for x, z in piece for v in (int(round((x - i * T) * k)), int(round((z - j * T) * k)))])
    def strip(kind, pts, key='k'):
        xs = [q[0] for q in pts]; zs = [q[1] for q in pts]
        for i in range(int(math.floor(min(xs) / T)), int(math.floor(max(xs) / T)) + 1):
            for j in range(int(math.floor(min(zs) / T)), int(math.floor(max(zs) / T)) + 1):
                sq = square(i, j)
                if sq is None: continue
                for piece in clipn(pts, *sq):
                    if len(piece) < 2: continue
                    # centimetres: the left edge's first point, then its steps from point to point; each time, the step across to the right edge
                    c = [[int(round((v - (i if n % 2 == 0 else j) * T) * 100)) for n, v in enumerate(q[2:])] for q in piece]; out = [kind]
                    for n, q in enumerate(c): out += [q[0] - (c[n - 1][0] if n else 0), q[1] - (c[n - 1][1] if n else 0), q[2] - q[0], q[3] - q[1]]
                    SHEET[0][(i, j)][key].append(out)
    def red_kerbs():
        """(round 9, sides) frontage_seen.json `paint` rows with `kerb`: the drawn kerb (a walk's or an apron's left edge, a
        corner's arc) nearest the row's point, `length` m along it centred there → tiles `rk` [x, z, … dm], the walk on
        the line's right (−uz, ux)"""
        lines_ = []
        for kind_, pts in S['bands']:
            if kind_ in (ST.WALK, ST.APRON) and len(pts) > 1:
                K = [(q[2], q[3]) for q in pts]; side_ = [(q[4] - q[2], q[5] - q[3]) for q in pts]; lines_.append((K, side_[0]))
        for kerb, back in S['corners']:
            if len(kerb) > 1:
                g = SPolygon(list(kerb) + list(back)).buffer(0); lines_.append((list(kerb), g))
        for q in REDKERBS:
            p = SPoint(*q['at']); best = min(lines_, key=lambda e: SLine(e[0]).distance(p))
            Ls = SLine(best[0]); s0 = Ls.project(p); a_, b_ = max(0.0, s0 - q['length'] / 2), min(Ls.length, s0 + q['length'] / 2)
            if b_ - a_ < 0.3 or Ls.distance(p) > 6.0: counts['red kerbs: rows with no kerb near (left out)'] += 1; continue
            P = [Ls.interpolate(a_)] + [SPoint(c) for c, d_ in ((c, Ls.project(SPoint(c))) for c in Ls.coords) if a_ < d_ < b_] + [Ls.interpolate(b_)]
            P = [(v.x, v.y) for v in P]
            ux, uz = P[-1][0] - P[0][0], P[-1][1] - P[0][1]; l_ = math.hypot(ux, uz) or 1; ux, uz = ux / l_, uz / l_; m_ = ((P[0][0] + P[-1][0]) / 2, (P[0][1] + P[-1][1]) / 2)
            if isinstance(best[1], tuple): walk_right = (-uz) * best[1][0] + ux * best[1][1] > 0
            else: walk_right = best[1].contains(SPoint(m_[0] - uz * 0.4, m_[1] + ux * 0.4)) or not best[1].contains(SPoint(m_[0] + uz * 0.4, m_[1] - ux * 0.4))
            if not walk_right: P = P[::-1]
            lines('rk', [], P); counts['red kerbs m'] += round(b_ - a_, 1)
    XHDR = {}; LAIDE = {}                                                          # (LAIDE: id(r) → (its line's lengths, its left and right reach per point, drawn in) as structure() writes the tiles)
    def xs_header(r):
        """xs_laid's half widths of r's deck (about its lanes' middle), once per way"""
        if id(r) not in XHDR: XHDR[id(r)] = xs_laid(r)[1:]
        return XHDR[id(r)]
    def never_past(W, a, b, what):
        """(xsec4) a row's two edges drawn in (a left, b right, decimetres, of W the row's whole width): the edge drawn
        in never passes the row's other edge — the row keeps 1 dm at least, the edge drawn in further yields (a ramp's
        left edge drawn 10.4 m in, 7.3 m past its right, at (2423, −774): 7 faces inside out). Counted."""
        ex = a + b - (W - 1)
        if ex <= 0: return a, b
        counts['xsec4: rows whose drawn-in edge would pass the other edge (' + what + '): held 1 dm short of it'] += 1
        if a >= b: a = max(0, a - ex); ex = a + b - (W - 1)
        if ex > 0: b = max(0, b - ex)
        if a + b > W - 1: a = max(0, W - 1 - b)
        return a, b
    sgrid = collections.defaultdict(list)                                         # the structures' footprints by 30 m square
    for r in roads:
        if r.get('struct') and r.get('hp'):
            k = 0 if r['cls'] == 'motorway' else 1; hw = max(FWY_SH.get(r['cls'], (2.1, 2.1))) + (r['lanes'] * XS.lane_w(r['tg']) if r['cls'].startswith('motorway') else r['w']) / 2
            lp = r['p']
            if r.get('xs'):                                                        # (xsec4: the deck AS LAID — the one reader structure() writes the tiles from, xs_laid: its line moved by xsec.py's shift, its header's wider half; the map's line and the old width left palms and lights 0–2 m from decks with the rule on)
                lp, hl_, hr_ = xs_laid(r); hw = max(hl_, hr_)
            for (ax, az), (bx, bz) in zip(lp, lp[1:]):
                for gx in range(int(math.floor((min(ax, bx) - hw - 4) / CELL)), int(math.floor((max(ax, bx) + hw + 4) / CELL)) + 1):
                    for gz in range(int(math.floor((min(az, bz) - hw - 4) / CELL)), int(math.floor((max(az, bz) + hw + 4) / CELL)) + 1): sgrid[(gx, gz)].append((ax, az, bx, bz, hw, r['tg'].get('bridge') not in (None, 'no')))
    def overdeck(x, z, m, fill_only=False):
        """under or beside a raised deck (within m of its edge): no tree grows there, no light stands; under fill nothing at all"""
        for ax, az, bx, bz, hw, br in sgrid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            if (not fill_only or not br) and ST.seg_dist((x, z), (ax, az), (bx, bz))[0] < hw + m: return True
        return False
    COLS = collections.defaultdict(list)                                         # a 10 m square → the piers' columns standing in it
    def column(x, z):
        COLS[(int(x // 10), int(z // 10))].append((x, z)); counts['piers: columns on a street, walk, apron, service way or site'] += 0 if ground_free(x, z) else 1
    def by_column(x, z, m):
        return any(math.hypot(x - a, z - b) < m for gx in (-1, 0, 1) for gz in (-1, 0, 1) for a, b in COLS.get((int(x // 10) + gx, int(z // 10) + gz), ()))
    def point(key, x, z, rest, head=()):
        if key == 'p' and head and (overdeck(x, z, 2.5) if head[0] in (0, 1, 2) else overdeck(x, z, 0.5, True)): return   # (head[0]: what it is — 0 a tree, 1 a palm, 2 a light, 4 a stop sign, 5 a parked car)
        if key == 'p' and head and head[0] == 5 and by_column(x, z, 3.0): return    # (no car parked round a pier's column)
        i, j = int(math.floor(x / T)), int(math.floor(z / T))
        if inb(x, z): SHEET[0][(i, j)][key].append(list(head) + [int(round((x - i * T) * 10)), int(round((z - j * T) * 10))] + rest)
    def area(key, head, p):
        cx = sum(q[0] for q in p) / len(p); cz = sum(q[1] for q in p) / len(p); i, j = int(math.floor(cx / T)), int(math.floor(cz / T))
        if inb(cx, cz): SHEET[0][(i, j)][key].append(head + loc(p, i, j))
    def cut_poly(p, x0, z0, x1, z1):
        """the part of an outline inside a square (Sutherland–Hodgman)"""
        for axis, lim, keep_low in ((0, x0, False), (0, x1, True), (1, z0, False), (1, z1, True)):
            out = []
            for a, b in zip(p, p[1:] + p[:1]):
                ia = (a[axis] <= lim) if keep_low else (a[axis] >= lim); ib = (b[axis] <= lim) if keep_low else (b[axis] >= lim)
                if ia != ib:
                    t = (lim - a[axis]) / ((b[axis] - a[axis]) or 1e-9); m = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                    if ia: out.append(m)
                    else: out.append(m); out.append(b); continue
                if ib and ia: out.append(b)
            p = out
            if len(p) < 3: return None
        return p
    def big_area(key, head, p):
        xs = [q[0] for q in p]; zs = [q[1] for q in p]
        for i in range(int(math.floor(min(xs) / T)), int(math.floor(max(xs) / T)) + 1):
            for j in range(int(math.floor(min(zs) / T)), int(math.floor(max(zs) / T)) + 1):
                sq = square(i, j)
                if sq is None: continue
                q = cut_poly(p, *sq)
                if q and len(q) >= 3: SHEET[0][(i, j)][key].append(head + loc(q, i, j))

    counts = collections.Counter(); counts.update(HAUDIT)
    # ── where a pier may stand (PIER_*): on ground that nothing else uses. Not on a street's pavement, its gutter, a
    # walk, a driveway's apron or the paving where streets meet (the streets' own outlines, as the tiles draw them), not
    # on a service way, not on a hand-built site's ground, and no column through a deck lying lower than its cap. ──
    taken = []
    for kind_, pts in S['bands']:
        if kind_ not in (ST.STREET, ST.STREET_BOX, ST.GUTTER, ST.WALK, ST.APRON): continue
        for a, b in zip(pts, pts[1:]):
            g = SPolygon([a[2:4], b[2:4], b[4:6], a[4:6]])
            if not g.is_valid: g = g.buffer(0)
            if not g.is_empty and g.area > 1e-4: taken.append(g)
    for kind_, pts in S['polys']:
        if kind_ in (ST.STREET, ST.STREET_BOX) and len(pts) >= 3: taken.append(SPolygon(pts).buffer(0))
    for kerb, back in S['corners']:
        if len(kerb) + len(back) >= 3: taken.append(SPolygon(list(kerb) + list(back)).buffer(0))
    for kind_, ring_, _ in S.get('walks', ()):                                    # (a walk or an apron cut where it lay on a roadway: its outline; a median's or an island's is ground a pier may stand on)
        if kind_ in (ST.WALK, ST.APRON) and len(ring_) >= 3: taken.append(SPolygon(ring_).buffer(0))
    taken += [sbox(x0, z0, x1, z1) for x0, z0, x1, z1 in SITE_GROUND]
    taken = [g for g in taken if not g.is_empty]; ttree = STRtree(taken)
    driven = []                                                                   # (round 8, lines2) what a car is driven on, as the tiles draw it: a column keeps PIER_EDGE from it
    for kind_, pts in S['bands']:
        if kind_ not in (ST.STREET, ST.STREET_BOX, ST.GUTTER): continue
        for a, b in zip(pts, pts[1:]):
            g = SPolygon([a[2:4], b[2:4], b[4:6], a[4:6]])
            if not g.is_valid: g = g.buffer(0)
            if not g.is_empty and g.area > 1e-4: driven.append(g)
    for kind_, pts in S['polys']:
        if kind_ in (ST.STREET, ST.STREET_BOX) and len(pts) >= 3: driven.append(SPolygon(pts).buffer(0))
    driven = [g for g in driven if not g.is_empty]; dtree = STRtree(driven)
    WALKISH = []                                                                  # (the walks and aprons alone: where a deck's edge hangs over one)
    for kind_, pts in S['bands']:
        if kind_ in (ST.WALK, ST.APRON): WALKISH += [q for a, b in zip(pts, pts[1:]) for q in ST.valid([a[2:4], b[2:4], b[4:6], a[4:6]])]
    for kerb, back in S['corners']: WALKISH += ST.valid(list(kerb) + list(back))
    for kind_, ring_, _ in S['walks']:
        if kind_ in (ST.WALK, ST.APRON): WALKISH += ST.valid(ring_)
    wtree = STRtree(WALKISH); counts['bridges: deck edge on fill over a walk or apron, no wall'] += 0
    def ground_free(x, z):
        """a column's footing (PIER_FOOT across) at (x, z) on ground nothing else uses"""
        g = SPoint(x, z).buffer(PIER_FOOT / 2, quad_segs=2)
        if PIER_EDGE_ON and (len(dtree.query(SPoint(x, z).buffer(PIER_EDGE, quad_segs=8), predicate='intersects')) or paved_service(x, z, PIER_EDGE)): return False   # (round 8, lines2: clear of every roadway by the standing rule's offset)
        return len(ttree.query(g, predicate='intersects')) == 0 and not paved_service(x, z, PIER_FOOT / 2)
    def under_deck(x, z, top, me):
        """the height of the lowest other deck at (x, z) under `top` (a column there would stand in it), or None"""
        for q, k in stgrid.get((int(x // 50), int(z // 50)), ()):
            if q is me: continue
            (ax, az), (bx, bz) = q['p'][k], q['p'][k + 1]; d, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
            if q.get('xs'):                                                        # (xsec4: the other deck AS LAID — its lanes' middle moved by xsec.py's shift where the column is, its header's half widths: xs_laid's reading. On the map's line with one mean width a flyover found decks under it where none lies: a span of 395 m at (2798, −889))
                lu = math.hypot(bx - ax, bz - az) or 1.0; ux_, uz_ = (bx - ax) / lu, (bz - az) / lu; tt = ((x - ax) * ux_ + (z - az) * uz_) / lu
                if not -PIER_FOOT / 2 / lu <= tt <= 1 + PIER_FOOT / 2 / lu: continue   # (a footing's half beyond a segment's end is still under it: a ramp's foot at (−263.5, −963.7), a column 0.34 m before it)
                dq_ = q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * max(0.0, min(1.0, tt)); o_ = (x - ax) * -uz_ + (z - az) * ux_ - XS.shift_at(q, dq_); hl_, hr_ = xs_header(q)
                if id(q) in LAIDE:                                                 # (… and its edges as the tiles have them, drawn in: once structure() has written it)
                    lc_, lL_, lR_ = LAIDE[id(q)]; j_ = min(len(lc_) - 2, max(0, bisect.bisect_right(lc_, dq_) - 1)); f_ = max(0.0, min(1.0, (dq_ - lc_[j_]) / max(1e-9, lc_[j_ + 1] - lc_[j_])))
                    hl_, hr_ = lL_[j_] + (lL_[j_ + 1] - lL_[j_]) * f_, lR_[j_] + (lR_[j_ + 1] - lR_[j_]) * f_
                if not -hl_ - PIER_FOOT / 2 < o_ < hr_ + PIER_FOOT / 2: continue
                t = max(0.0, min(1.0, tt))
            else:
                _, _, qwl, qwr = deck(q)
                if d >= max(qwl, qwr) + PIER_FOOT / 2: continue
            if True:
                dq_ = q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * t; y = HT.height(q['hp'], dq_) if q.get('hp') else 0.0
                slab_ = drawn_as_bridge(q, dq_) if (q.get('xs') and q.get('hp')) else q['tg'].get('bridge') not in (None, 'no')   # (xsec4: a freeway's deck as the tiles DRAW it — a bridge's slab where it is drawn as one (drawn_as_bridge), not fill to the ground because the map's way has no bridge tag: I-105 west at 13.2 m, drawn as a bridge, took the light rail's columns in its median for fill — a span of 395 m at (2798, −889))
                if y - (1.6 if slab_ else 99.0) < top + 0.3: return y   # (its slab, or the fill under it, reaches down past the column's top)
        return None
    def place_piers(free, lo, hi, s0, s1, target, where):
        """where along [lo, hi] the piers stand: among the free places (every metre), spans as near `target` as they can
        be and none longer than PIER_SPAN where the ground allows (s0, s1: the supports before and after — an abutment,
        or half a span out where the deck goes on as another bridge); a span longer is left long, and counted"""
        C = [d for d in range(int(math.ceil(lo)), int(math.floor(hi)) + 1) if d - s0 >= PIER_MIN and s1 - d >= PIER_MIN and free(d)]
        P = [s0] + C + [s1]; best = [0.0] + [None] * (len(P) - 1); prev = [None] * len(P)
        for i in range(1, len(P)):
            for j in range(i - 1, -1, -1):
                L = P[i] - P[j]
                if L > PIER_SPAN and best[i] is not None: break                    # (a span over the limit only where no free place lies within it)
                if best[j] is None or L < PIER_MIN: continue
                c = best[j] + (L - target) ** 2 + (1e6 + L * L if L > PIER_SPAN else 0)
                if best[i] is None or c < best[i]: best[i], prev[i] = c, j
        out, i = [], prev[len(P) - 1]
        while i: out.append(P[i]); i = prev[i]
        out.reverse(); spans = [b - a for a, b in zip([s0] + out, out + [s1])]
        for a, b in zip([s0] + out, out + [s1]):
            if b - a > PIER_SPAN and SHEET[1] is None:
                (x, z) = where((max(a, lo) + min(b, hi)) / 2); LONG_SPANS.append([round(x, 1), round(z, 1), round(b - a, 1)])
                if os.environ.get('SPAN_WHO'): print(' long span', round(x, 1), round(z, 1), round(b - a, 1), 'of', SPAN_WHO[0], 'lo hi s0 s1', lo, hi, s0, s1, flush=True)
        counts['piers: spans longer than %d m (no free ground within)' % PIER_SPAN] += sum(1 for L in spans if L > PIER_SPAN)
        counts['piers: longest span m'] = max(counts['piers: longest span m'], max(spans) if out else 0)
        return out
    def bent_at(x, z, ux, uz, w, c, m0, top, me):
        """the columns of a bent under a deck w wide (its middle c to the right of the line), as offsets to the right of
        the line, and whether it is the usual one — or None. The usual bent (tilework.js: one column, two or three across)
        where all its feet are free; else two columns at the free places furthest apart (at least a third of the deck
        apart), else one under a hammerhead at the free place nearest the deck's middle, each within the deck's middle
        84 %; else, where the cap clears PIER_CLEAR, a straddle bent: a column each side on the nearest free ground
        within PIER_STRADDLE beyond the deck's edges, the cap across what lies between"""
        ok = lambda o: ground_free(x - uz * o, z + ux * o) and under_deck(x - uz * o, z + ux * o, top, me) is None
        std = [c + (0 if m0 == 1 else (k / (m0 - 1) - 0.5) * w * 0.62) for k in range(m0)]
        if all(ok(o) for o in std): return std, True
        F = [o for o in (c + k * 0.5 for k in range(-int(w * 0.84), int(w * 0.84) + 1)) if abs(o - c) <= w * 0.42 and ok(o)]
        if m0 > 1 and F and F[-1] - F[0] >= w / 3: return [F[0], F[-1]], False
        if F: return [min(F, key=lambda o: abs(o - c))], False
        if top < PIER_CLEAR: return None
        reach = int((w / 2 + PIER_STRADDLE) * 2)
        lft = next((c - k * 0.5 for k in range(int(w * 0.84), reach + 1) if ok(c - k * 0.5)), None)
        rgt = next((c + k * 0.5 for k in range(int(w * 0.84), reach + 1) if ok(c + k * 0.5)), None)
        return ([lft, rgt], False) if lft is not None and rgt is not None else None
    def piers(p, h, kind, every, seed):                                           # (a rail's deck: one column under its line; h its height, or its height at d along it)
        cl = lens(p); hh = h if callable(h) else (lambda d: h)
        B = {}
        def bent(d):
            if d not in B: (x, z), i = at(p, cl, d); B[d] = bent_at(x, z, *unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]), 4.0, 0.0, 1, hh(d) - 1.7 - 1.0, None)
            return B[d]
        SPAN_WHO[0] = ('rail', kind, round(cl[-1]))
        for d in place_piers(lambda d: bent(d) is not None, 0.0, cl[-1], -every / 2, cl[-1] + every / 2, every, lambda d: at(p, cl, d)[0]):
            (x, z), i = at(p, cl, d); offs, usual = bent(d); ux, uz = unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1])
            for o in offs: column(x - uz * o, z + ux * o)
            point('q', x, z, [int(round(math.degrees(math.atan2(p[i + 1][1] - p[i][1], p[i + 1][0] - p[i][0])))), int(round(hh(d) * 10)), kind] + ([] if usual else [int(round(o * 10)) for o in offs]))
            counts['piers'] += 1; counts['piers: bents with their columns moved across to free ground'] += 0 if usual else 1
    GROUND_AT = collections.defaultdict(list)                                     # a node → the roads on the ground through it
    for r in roads:
        if not r.get('struct'):
            for n in r['nd']: GROUND_AT[n].append(r)
    def deck(r):
        """a structure's kind (0 a freeway, 1 a ramp, 2 a street's bridge) and its deck: travelled way, left and right edges"""
        kind = 0 if r['cls'] == 'motorway' else 1 if r['cls'].endswith('_link') or r['cls'] == 'trunk' else 2
        if kind < 2 and r.get('xs'): tw, l_, r_ = XS.widths(r); return kind, tw, l_, r_   # (about the map's line: its lanes shifted as the map's placement says — xsec.py)
        tw = r['lanes'] * XS.lane_w(r['tg']) if kind < 2 else r['w']; shl, shr = sides_of(r) if kind < 2 else (2.1, 2.1)   # (a street's bridge: a walk of 1.8 m each side, and the parapet's foot)
        return kind, tw, tw / 2 + shl, tw / 2 + shr
    def over_paving(x, z, ux, uz, wl, wr):
        """does the deck's cross-section at (x, z) lie over paving (a street's, a walk, an apron, where streets meet, a service way)"""
        A, B = (x + uz * wl, z - ux * wl), (x - uz * wr, z + ux * wr)
        if len(ttree.query(SLine([A, B]), predicate='intersects')): return True
        n = max(2, int((wl + wr) / 2)); return any(paved(A[0] + (B[0] - A[0]) * k / n, A[1] + (B[1] - A[1]) * k / n, 0.3) for k in range(n + 1))
    DRAWN = {}
    def drawn_as_bridge(q, d):
        """a deck is drawn as a bridge (fascia, soffit, piers) where it is PIER_UP high or more and it is a bridge, or
        it lies over paving: no fill can stand on a street"""
        y = HT.height(q['hp'], d) if q.get('hp') else 0.0
        if y < PIER_UP: return False
        if q['tg'].get('bridge') not in (None, 'no'): return True
        key = (q['id'], round(d, 1))
        if key not in DRAWN:
            (x, z), i = at(q['p'], q['cl'], d); _, _, qwl, qwr = deck(q); DRAWN[key] = over_paving(x, z, *unit(q['p'][i + 1][0] - q['p'][i][0], q['p'][i + 1][1] - q['p'][i][1]), qwl, qwr)
        return DRAWN[key]
    BR1 = {}
    def fill_beside(r, x, z, y):
        """(walls) is (x, z) — a point just outside r's deck at height y — inside another deck on fill at that height (its
        footprint from the map's line and deck() widths; within −0.15 … +DEPTH of y; not drawn as a bridge there): the
        fill of the two is one there, and no wall is wanted between them"""
        for q, k in stgrid.get((int(x // 50), int(z // 50)), ()):
            if q is r: continue
            (ax, az), (bx, bz) = q['p'][k], q['p'][k + 1]; d, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
            _, _, qwl, qwr = deck(q)
            if d > max(qwl, qwr) or (k == 0 and t <= 1e-6 and d > 0.05) or (k == len(q['p']) - 2 and t >= 1 - 1e-6 and d > 0.05): continue   # (past its own end: the way that goes on from it is a structure of its own)
            if d > (qwr if (x - ax) * -(bz - az) + (z - az) * (bx - ax) > 0 else qwl): continue
            qd = q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * t; hq = HT.height(q['hp'], qd) if q.get('hp') else 0.0
            if not (-0.15 <= hq - y < DK.DEPTH): continue
            key = (q['id'], int(qd))
            if key not in BR1: BR1[key] = drawn_as_bridge(q, float(int(qd)))
            if BR1[key]: continue
            return True
        return False
    def goes_on_as_bridge(r, n, y):
        """another deck goes on from node n, at this height, drawn as a bridge there"""
        for q in snode[n]:
            if q is r or not q.get('hp'): continue
            for d in ((0.0,) if q['nd'][0] == n else ()) + ((q['cl'][-1],) if q['nd'][-1] == n else ()):
                if abs(HT.height(q['hp'], d) - y) < 0.5 and drawn_as_bridge(q, d): return True
        return False
    rmap_s = {q['id']: q for q in roads if q.get('struct')}
    RAILSEG = collections.defaultdict(list)                                       # (xsec4) the light rail's viaducts by 50 m square: (a, b, its height there)
    for wid_, p_, _, _ in rails:
        tp_ = HT.RAILS.get(wid_); c_ = lens(p_)
        for k_ in range(len(p_) - 1):
            y_ = HT.height(tp_, (c_[k_] + c_[k_ + 1]) / 2) if tp_ else 9.0
            for gx in range(int((min(p_[k_][0], p_[k_ + 1][0]) - 30) // 50), int((max(p_[k_][0], p_[k_ + 1][0]) + 30) // 50) + 1):
                for gz in range(int((min(p_[k_][1], p_[k_ + 1][1]) - 30) // 50), int((max(p_[k_][1], p_[k_ + 1][1]) + 30) // 50) + 1): RAILSEG[(gx, gz)].append((p_[k_], p_[k_ + 1], y_))
    def rail_over_shoulder(r, pp, cl, ys, TL, TR):
        """(xsec4) where the light rail's viaduct runs over a freeway's shoulder as xsec.py lays it (above the deck by more
        than 2 m, outside its lanes), the deck is drawn in on that side to the rail's line: its columns stand beside the
        deck, on the ground, not through it. With the rule on I-105 east's left shoulder (Table 302.1, and the lanes' move)
        reached 1 m past the C Line's track in the median for 395 m at (2798, −889): no column could stand. Counted."""
        if not r.get('xs') or not RAILSEG: return
        t_ = r['xs']['tw'] / 2; Nn = normals(pp)
        for k in range(len(pp)):
            x, z = pp[k]; s_k = XS.shift_at(r, cl[k]); shl_k, _ = XS.median_at(r, cl[k]); best = None
            for a_, b_, y_ in RAILSEG.get((int(x // 50), int(z // 50)), ()):
                if y_ - ys[k] < 2.0: continue
                d_, t__ = ST.seg_dist((x, z), a_, b_)
                if d_ > t_ + max(shl_k, r['xs']['shr']) + abs(s_k) + 2.0 or (best is not None and d_ >= best[0]): continue
                best = (d_, a_[0] + (b_[0] - a_[0]) * t__, a_[1] + (b_[1] - a_[1]) * t__)
            if best is None: continue
            o = (best[1] - x) * Nn[k][0] + (best[2] - z) * Nn[k][1] - s_k                 # (the rail's line, metres right of the lanes' middle)
            if -t_ - shl_k < o < -t_: TL[k] = max(TL[k], o + t_ + shl_k); counts['xsec4: deck points drawn in to a rail viaduct over the shoulder'] += 1
            elif t_ < o < t_ + r['xs']['shr']: TR[k] = max(TR[k], t_ + r['xs']['shr'] - o); counts['xsec4: deck points drawn in to a rail viaduct over the shoulder'] += 1
    def terminal_sides(r, pp, cl, ys, fl, TL, TR, TLl, TRl):
        """(freeway, round 7: B) where a ramp meets its freeway (an entrance, an exit) or another ramp (two join, or part)
        at a node of its own end, and the two decks lie side by side at one height, each is drawn only on its own side
        of the line between them: a ramp's deck and its lanes stop at its freeway's deck edge, two ramps' at the middle
        between their lanes' edges (TL/TR the deck's edges, TLl/TRl the lanes' — drawn in; a deck wholly beyond, bit 3).
        So no deck and no edge line lies over another's lanes, and no barrier stands between them (the side is opened).
        Each such meeting is described for the paint of entrances and exits (TERMINALS → index.json `terminals`)."""
        if not r.get('xs') or len(pp) < 2: return
        t_ = r['xs']['tw'] / 2; Nn = normals(pp); sh_ = [XS.shift_at(r, d) for d in cl]
        # two carriageways side by side at two heights that do not clear each other (closer than a road under a road): each
        # one's shoulder facing the other yields — its deck stops 0.2 m short of the other's — never its lanes (the wider
        # shoulders of Table 302.1 and the median's move brought edges over one another: clearances short, deck over deck)
        near_a = {}
        for k0 in (range(0, len(pp), 3) if not DESCRIBE_ONLY else ()):
            for q, _ in stgrid.get((int(pp[k0][0] // 50), int(pp[k0][1] // 50)), ()):
                if q is not r and q.get('xs'): near_a[id(q)] = q
        for q in near_a.values():
            tq = q['xs']['tw'] / 2; qp = q['p']
            for k in range(len(pp)):
                x, z = pp[k]; a_ = pp[max(0, k - 1)]; b_ = pp[min(len(pp) - 1, k + 1)]; u = unit(b_[0] - a_[0], b_[1] - a_[1])
                best = None
                for j in range(len(qp) - 1):
                    d, t = ST.seg_dist((x, z), qp[j], qp[j + 1])
                    if best is None or d < best[0]: best = (d, j, t)
                d, j, t = best
                if d > 40.0: continue
                vq = unit(qp[j + 1][0] - qp[j][0], qp[j + 1][1] - qp[j][1]); nq = (-vq[1], vq[0]); nr = (-u[1], u[0]); cphi = nr[0] * nq[0] + nr[1] * nq[1]
                if abs(cphi) < 0.7: continue
                qx, qz = qp[j][0] + (qp[j + 1][0] - qp[j][0]) * t, qp[j][1] + (qp[j + 1][1] - qp[j][1]) * t; qd = q['cl'][j] + (q['cl'][j + 1] - q['cl'][j]) * t
                dh = abs((HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[k])
                if not 0.15 < dh < HT.CLEAR: continue
                sq = XS.shift_at(q, qd); lP = (x - qx) * nq[0] + (z - qz) * nq[1]
                Eq = (sq + tq + q['xs']['shr']) if lP > 0 else (sq - tq - XS.median_at(q, qd)[0])
                E = (Eq - lP) / cphi; s_k = sh_[k]
                if (sq - lP) / cphi > s_k:                                            # (the other's lanes' middle on this one's right)
                    over = (s_k + t_ + r['xs']['shr']) - max(E - 0.2, s_k + t_)
                    if over > 0.05: TR[k] = max(TR[k], min(25.5, over)); counts['freeway: points of a shoulder yielding to a deck beside it at another height'] += 1
                else:
                    shl_k, _ = XS.median_at(r, cl[k]); over = min(E + 0.2, s_k - t_) - (s_k - t_ - shl_k)
                    if over > 0.05: TL[k] = max(TL[k], min(25.5, over)); counts['freeway: points of a shoulder yielding to a deck beside it at another height'] += 1
        if r['cls'] == 'motorway' and DRAW_FWY:                 # (xsec3, round 8: ONE surface along a side-by-side stretch — the freeway's deck drawn in to the middle between its lanes' edge and the ramp's, as two ramps' are; with both decks whole they lay on one another and the dark shoulder showed through the other's lanes in steps and stripes: S07, S12 from the driver's eye)                                       # (not used — see terminal_sides' ramp beside its freeway, bake 5) (a freeway's shoulder yields to a ramp's lane run beside its outer lanes — the auxiliary lane, xsec.py aux —: its deck stops 0.3 m under the ramp's lane)
            near_l = {}
            for k0 in range(0, len(pp), 3):
                for q, _ in stgrid.get((int(pp[k0][0] // 50), int(pp[k0][1] // 50)), ()):
                    if q['cls'] != 'motorway' and q.get('xs'): near_l[id(q)] = q
            for q in near_l.values():
                if q.get('laid', {}).get(1) and q['nd'][-1] == r['nd'][0] or q.get('laid', {}).get(0) and q['nd'][0] == r['nd'][-1]: continue   # (w41: it goes on as this way's own last lane: nothing beside it there)
                tq = q['xs']['tw'] / 2; qp = q['p']
                for k in range(len(pp)):
                    x, z = pp[k]; a_ = pp[max(0, k - 1)]; b_ = pp[min(len(pp) - 1, k + 1)]; u = unit(b_[0] - a_[0], b_[1] - a_[1])
                    best = None
                    for j in range(len(qp) - 1):
                        d, t = ST.seg_dist((x, z), qp[j], qp[j + 1])
                        if best is None or d < best[0]: best = (d, j, t)
                    d, j, t = best
                    if d > 40.0 or (j == 0 and t <= 1e-6) or (j == len(qp) - 2 and t >= 1 - 1e-6): continue
                    vq = unit(qp[j + 1][0] - qp[j][0], qp[j + 1][1] - qp[j][1])
                    if u[0] * vq[0] + u[1] * vq[1] < 0.7: continue
                    qx, qz = qp[j][0] + (qp[j + 1][0] - qp[j][0]) * t, qp[j][1] + (qp[j + 1][1] - qp[j][1]) * t; qd = q['cl'][j] + (q['cl'][j + 1] - q['cl'][j]) * t
                    if abs((HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[k]) > (GORE_STEEP if q.get('gore') else 0.15): continue
                    side = 1 if (qx - x) * -u[1] + (qz - z) * u[0] > 0 else -1; sq = XS.shift_at(q, qd); s_k = sh_[k]
                    nq = (-vq[1], vq[0]); nr = (-u[1], u[0]); cphi = max(0.3, nr[0] * nq[0] + nr[1] * nq[1]); lP = (x - qx) * nq[0] + (z - qz) * nq[1]
                    E = ((sq - tq) if side > 0 else (sq + tq)) - lP; E /= cphi                # (the ramp's lanes' edge facing this freeway, metres right of its line)
                    if q.get('gore'):                                                        # (w41: where an exit's lane is still opening it lies half over this one's last lane: this deck ends at its lanes' edge, the ramp's goes on from there)
                        O_ = E + side * 2 * tq / cphi
                        if side > 0 and O_ > s_k + t_ and E < s_k + t_ + GORE_SEEN: E = s_k + t_   # (… and at the gore too: the paving between the two is one surface, gore_aprons)
                        elif side < 0 and O_ < s_k - t_ and E > s_k - t_ - GORE_SEEN: E = s_k - t_
                    if side > 0 and E >= s_k + t_ - 0.05:
                        Bm = (E + s_k + t_) / 2; over = (s_k + t_ + r['xs']['shr']) - (Bm + 0.15)
                        if over > 0: TR[k] = max(TR[k], min(25.5, over)); fl[k] &= ~2; fl[k] |= 1 << 50; counts['freeway: points of a freeway\'s shoulder yielding to a ramp\'s lane beside it'] += 1
                    elif side < 0 and E <= s_k - t_ + 0.05:
                        shl_k, _ = XS.median_at(r, cl[k]); Bm = (E + s_k - t_) / 2; over = (Bm - 0.15) - (s_k - t_ - shl_k)
                        if over > 0: TL[k] = max(TL[k], min(25.5, over)); fl[k] &= ~1; fl[k] |= 1 << 50; counts['freeway: points of a freeway\'s shoulder yielding to a ramp\'s lane beside it'] += 1
        if r['cls'] == 'motorway': return
        cands = []; own_lane = set()
        for e_, n in ((0, r['nd'][0]), (1, r['nd'][-1])):
            for q in snode[n]:
                if q is r or not q.get('xs') or q['cls'] in ('trunk',): continue
                if r.get('laid', {}).get(e_) and q['cls'] == 'motorway' and (q['nd'][-1] == n if e_ == 0 else q['nd'][0] == n) and n in (q['nd'][0], q['nd'][-1]): own_lane.add(id(q)); continue   # (w41: it lies beside the freeway's way on its own side of the node only; the other one ends, or begins, at the ramp's end, and has this very lane as its last)
                if q['cls'] != 'motorway' and n not in (q['nd'][0], q['nd'][-1]): continue
                if q['cls'] != 'motorway' and ((e_ == 0) != (q['nd'][0] == n)): continue     # (two ramps that both begin, or both end, at n: they part or join; one going on from the other is a join of one road)
                cands.append((q, e_, n))
        seen_ = {id(q) for q, _, _ in cands} | own_lane                                       # (… and any freeway whose deck this ramp runs beside at its height, met at a node of its own or of the ramp before or after it: drawn on its own side there too, not described)
        for k0 in range(0, len(pp), 3):
            for q, _ in stgrid.get((int(pp[k0][0] // 50), int(pp[k0][1] // 50)), ()):
                if q['cls'] == 'motorway' and q.get('xs') and id(q) not in seen_: seen_.add(id(q)); cands.append((q, None, None))
        for q, e_, n in cands:
                tq = q['xs']['tw'] / 2; qp = q['p']; rows = []
                for k in range(len(pp)):
                    along = (cl[k] if e_ == 0 else cl[-1] - cl[k]) if e_ is not None else cl[k]   # (no node of its own end: along it from its start — xsec: the rows a terminal's description takes on along the ramp's chain)
                    if along > 250.0: continue
                    x, z = pp[k]; a_ = pp[max(0, k - 1)]; b_ = pp[min(len(pp) - 1, k + 1)]; u = unit(b_[0] - a_[0], b_[1] - a_[1])
                    best = None
                    for j in range(len(qp) - 1):
                        d, t = ST.seg_dist((x, z), qp[j], qp[j + 1])
                        if best is None or d < best[0]: best = (d, j, t)
                    d, j, t = best
                    at_node = e_ is not None and along < 0.5 and q['cls'] == 'motorway' and n in (q['nd'][0], q['nd'][-1])   # (w27: the ramp's very end lies on the node the freeway runs through, the end of both its ways there: drawn in like the rest of it — undrawn, a corner 3 m wide and 6 long lay over the freeway's lane, asphalt on concrete)
                    if d > 40.0 or ((j == 0 and t <= 1e-6) or (j == len(qp) - 2 and t >= 1 - 1e-6)) and not at_node: continue
                    vq = unit(qp[j + 1][0] - qp[j][0], qp[j + 1][1] - qp[j][1])
                    if u[0] * vq[0] + u[1] * vq[1] < 0.7: continue
                    qx, qz = qp[j][0] + (qp[j + 1][0] - qp[j][0]) * t, qp[j][1] + (qp[j + 1][1] - qp[j][1]) * t; qd = q['cl'][j] + (q['cl'][j + 1] - q['cl'][j]) * t
                    level = abs((HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[k]) <= 0.15   # (at one height: one surface, each drawn on its own side; apart in height, only described)
                    side = 1 if (qx - x) * -u[1] + (qz - z) * u[0] > 0 else -1; sq = XS.shift_at(q, qd); s_k = sh_[k]
                    shl_q, _ = XS.median_at(q, qd); shl_k, _ = XS.median_at(r, cl[k])
                    # (q's edges are taken across q's own line and carried onto r's normal: at the slant the map draws a ramp
                    # meeting its freeway, measured along r's normal they lie 1/cos further — half a metre at 15°, a slit a wheel fell through)
                    nq = (-vq[1], vq[0]); nr = (-u[1], u[0]); cphi = max(0.3, nr[0] * nq[0] + nr[1] * nq[1]); lP = (x - qx) * nq[0] + (z - qz) * nq[1]
                    to_r = lambda Eq: (Eq - lP) / cphi                                  # (a place q-right of q's line → metres right of r's line, along r's normal)
                    o_q = to_r(0.0); lane_q = to_r(sq + side * -tq if side > 0 else sq + tq)   # (q's lanes' edge facing r: its left if q lies to r's right)
                    if q['cls'] == 'motorway' and not XS.ON: B = lane_q                  # (xsec3: with the rule on, as two ramps: the middle line, each drawn in to it — one surface) (beside its freeway: the line between them is the freeway's lanes' edge — the ramp's lane runs there as an auxiliary lane, xsec.py aux; the freeway's shoulder yields under it)
                    else: B = (lane_q + s_k + side * t_) / 2
                    gap = side * (lane_q - (s_k + side * t_))                           # (between the two travelled ways: > 0 apart)
                    if r.get('gore') and q['cls'] == 'motorway' and -0.01 <= gap < GORE_SEEN and abs((HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[k]) <= GORE_STEEP: level = True; B = s_k + side * t_   # (w41: at the gore its deck ends at its lane's edge, the paving between the two goes on from there)
                    if gap < 0 and r.get('gore') and q['cls'] == 'motorway': B = lane_q  # (w41: an exit's lane that is still opening: from the freeway's lanes' edge on)
                    LAP = 0.15 if r.get('gore') and q['cls'] == 'motorway' and gap >= 0 else 0.0 if q['cls'] == 'motorway' else 0.15                         # (the deck drawn in reaches this far under the other's: decimetre roundings of the two edges left slits a wheel fell through and a rail was stood on — beside a freeway the freeway's shoulder reaches 0.3 m under the ramp instead)
                    if not level or (DESCRIBE_ONLY and not (DRAW_FWY and q['cls'] == 'motorway')): over = 0.0; whole = False
                    elif q['cls'] == 'motorway' and not XS.ON:                         # (beside its freeway the ramp is drawn whole over the freeway's shoulder, 3 cm up (bit 2) — as merging decks were before: drawn in to the lanes' edge, the decimetres of two decks at two slants left slits and rails a car met, bakes 3–4); its lanes' paint stops at the line
                        over = ((s_k + t_ + r['xs']['shr']) - B) if side > 0 else (B - (s_k - t_ - shl_k))
                        if over > 0: fl[k] |= 4 | 1 << 50
                        overl = ((s_k + t_) - B) if side > 0 else (B - (s_k - t_))
                        if overl > 0:
                            if side > 0: TRl[k] = max(TRl[k], min(25.5, overl))
                            else: TLl[k] = max(TLl[k], min(25.5, overl))
                        Bd = to_r(sq - tq - shl_q) if side > 0 else to_r(sq + tq + q['xs']['shr'])   # (the freeway's deck edge facing it: a ramp wholly within the freeway's deck is not drawn, as before)
                        whole = (s_k - t_ - shl_k >= Bd + 0.3) if side > 0 else (s_k + t_ + r['xs']['shr'] <= Bd - 0.3)
                        if whole and XS.ON:                                              # (xsec3: … and its far edge within the freeway's far deck edge: with the rule on a ramp moved beside the lanes reached past it, and the part beyond was a hole under a deck not drawn — decks that meet with a gap 1 → 5, 'hidden')
                            Bf = to_r(sq + tq + q['xs']['shr']) if side > 0 else to_r(sq - tq - shl_q)
                            whole = (s_k + t_ + r['xs']['shr'] <= Bf - 0.3) if side > 0 else (s_k - t_ - shl_k >= Bf + 0.3)
                        over = 0.0
                    elif side > 0:
                        over = (s_k + t_ + r['xs']['shr']) - (B + LAP); overl = (s_k + t_) - B
                        if over > 0: TR[k] = max(TR[k], min(25.5, over)); fl[k] &= ~2; fl[k] |= 1 << 50 | (4 if q['cls'] == 'motorway' and not XS.ON else 0)
                        if overl > 0: TRl[k] = max(TRl[k], min(25.5, overl))
                        whole = B <= s_k - t_ - shl_k + 0.5
                    else:
                        over = (B - LAP) - (s_k - t_ - shl_k); overl = B - (s_k - t_)
                        if over > 0: TL[k] = max(TL[k], min(25.5, over)); fl[k] &= ~1; fl[k] |= 1 << 50 | (4 if q['cls'] == 'motorway' and not XS.ON else 0)
                        if overl > 0: TLl[k] = max(TLl[k], min(25.5, overl))
                        whole = B >= s_k + t_ + r['xs']['shr'] - 0.5
                    if level and whole: fl[k] |= 8
                    if (over > 0 or gap < (GORE_SEEN + 6.0 if r.get('gore') else 12.0)) and not at_node:
                        P = lambda o: [round(x + Nn[k][0] * o, 1), round(z + Nn[k][1] * o, 1)]
                        rows.append((along, gap, P(B), P(lane_q), P(s_k + side * t_), P(s_k - side * t_), P(to_r(sq - tq) if side < 0 else to_r(sq + tq))))
                    counts['freeway: points of a ramp drawn in to the line it shares with its freeway or another ramp'] += 1 if over > 0 else 0
                if rows and SHEET[1] is None and e_ is None and q['cls'] == 'motorway': TERM_MORE.setdefault(r['id'], []).append((q['id'], cl[-1], sorted(rows)))   # (xsec: beside a freeway away from its own ends — the description of the terminal before or after it goes on here)
                if not rows or SHEET[1] is not None or e_ is None: continue
                rows.sort(); X0 = (W.xz[n] if r.get('laid', {}).get(e_) and n in W.xz else r['p'][0]) if e_ == 0 else W.xz[n] if r.get('laid', {}).get(e_) and n in W.xz else r['p'][-1]
                if q['cls'] == 'motorway': kind = 'exit' if e_ == 0 else 'entrance'
                else: kind = 'ramps part' if e_ == 0 else 'ramps join'
                beg = next((rw for rw in rows if rw[1] >= 0.0), None); fork = fork_at(*X0) if q['cls'] != 'motorway' else None; laid_t = bool(r.get('laid', {}).get(e_)) and q['cls'] == 'motorway' or fork is not None; nose = next((rw for rw in rows if rw[1] >= (fork['gap'] if fork else GORE_SEEN if laid_t else NOSE_GAP)), None)
                TERMINALS.append(dict(kind=kind, node=[round(X0[0], 1), round(X0[1], 1)], side='right' if side < 0 else 'left',
                                      main=dict(way=q['id'], name=q['name'], ref=q['tg'].get('ref', ''), lanes=q['lanes']), ramp=dict(way=r['id'], name=r['name'], lanes=r['lanes']),
                                      side_by_side=beg[4] if beg else None, nose=nose[4] if nose else None, nose_main=nose[3] if nose else None,
                                      **(dict(laid=fork['painted'] if fork else W.chevrons.get(n, 0), along=[rw[0] for rw in rows], **(dict(gap=fork['gap'], beyond=fork['beyond']) if fork else {})) if laid_t else {}), line=[rw[2] for rw in rows], main_lane_edge=[rw[3] for rw in rows], ramp_lane_edge=[rw[4] for rw in rows], ramp_outer_edge=[rw[5] for rw in rows], main_outer_edge=[rw[6] for rw in rows]))
    def opposite_sides(r, pp, cl, ys, fl, TL, TLl):
        """(w25) a ramp beside a ramp the other way, on its left, both at one height (one_level) and their shoulders over one another: an
        exit and an entrance that meet a street side by side are one roadway (El Segundo Blvd at (2045, 765), Hawthorne Blvd at (3990, 4191):
        the aerial picture). Each deck goes to the middle between their lanes, no barrier stands between them, each keeps its yellow line"""
        if not r.get('xs') or r['cls'] == 'motorway' or not r['hp']: return
        Nn = normals(pp); t_ = r['xs']['tw'] / 2; run = []
        for k, (x, z) in enumerate(pp):
            a_, b_ = pp[max(0, k - 1)], pp[min(len(pp) - 1, k + 1)]; u = unit(b_[0] - a_[0], b_[1] - a_[1]); best = None; s_k = XS.shift_at(r, cl[k])
            for q, j in stgrid.get((int(x // 50), int(z // 50)), ()):
                if q is r or q['cls'] == 'motorway' or not q.get('xs') or not q.get('hp'): continue
                (ax, az), (bx, bz) = q['p'][j], q['p'][j + 1]; v = unit(bx - ax, bz - az)
                if v[0] * u[0] + v[1] * u[1] > -0.7: continue
                d, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
                if d < 25.0 and (best is None or d < best[0]): best = (d, q, j, t, v)
            ok_ = False
            if best:
                d, q, j, t, v = best; qd = q['cl'][j] + (q['cl'][j + 1] - q['cl'][j]) * t; o = XS.shift_at(q, qd) - q['xs']['tw'] / 2; (ax, az), (bx, bz) = q['p'][j], q['p'][j + 1]
                ex, ez = ax + (bx - ax) * t - v[1] * o, az + (bz - az) * t + v[0] * o; in_ = TLl[k]; gap = s_k - t_ + in_ - ((ex - x) * Nn[k][0] + (ez - z) * Nn[k][1])   # (between the two travelled ways: > 0 apart)
                shl = XS.median_at(r, cl[k])[0]; over = in_ + shl - gap / 2 - 0.15   # (in_: its lanes' edge as it is drawn in already where a lane ends: counted from the full width, one way's edge stopped 0.4 m short of the next one's, (8903, 6880))
                if -1.5 < gap < shl + XS.median_at(q, qd)[0] and abs(HT.height(q['hp'], qd) - ys[k]) < 0.12 and ys[k] > 0.02:
                    ok_ = True; TL[k] = max(TL[k], over); TLl[k] = max(in_, in_ - gap / 2); fl[k] &= ~1; e_ = s_k - t_ + TLl[k]; run.append((x + Nn[k][0] * e_, z + Nn[k][1] * e_, ys[k], Nn[k])); counts['ramps the other way beside it: points of a deck drawn to the middle between them'] += 1
            if (not ok_ or k == len(pp) - 1) and run:
                if len(run) > 1: OPPOSITE.append(run)
                run = []
    def structure(r):
        """a road off the ground, or a freeway, for the tiles' own builder (f): its line every 6 m with its height and,
        for each point, which parapets stand (bit 0 left, 1 right), whether its deck is raised 3 cm over another's
        (bit 2) or not drawn at all, lying wholly in a wider one's (bit 3) — where a ramp leaves or joins; and its piers"""
        kind, tw, wl, wr = deck(r); bridge = r['tg'].get('bridge') not in (None, 'no')
        pp = resample_bend(r['p'], 6.0); cl = lens(pp); ys = [HT.height(r['hp'], d) if r['hp'] else 0.0 for d in cl]; fl = [3] * len(pp)
        foot_on_street = r['cls'].endswith('_link') and any(off_(ys[k]) <= HT_UP and paved(pp[k][0], pp[k][1], 0.05) for k in (0, len(pp) - 1))
        if r['id'] in HELD or foot_on_street:                                     # (a ramp held level across a street — or any ramp whose foot lies on a street, round 7 C, HDM 504.3: its deck stops at the street's kerb, a point put there; from there it is the street's own paving)
            on = lambda d: paved(*at(r['p'], r['cl'], d)[0], 0.0)
            for k in range(len(cl) - 1):
                if on(cl[k]) != on(cl[k + 1]):
                    a, b = cl[k], cl[k + 1]
                    for _ in range(20):
                        m = (a + b) / 2
                        if on(m) == on(cl[k]): a = m
                        else: b = m
                    cut = (a + b) / 2; pp = pp[:k + 1] + [at(r['p'], r['cl'], cut)[0]] + pp[k + 1:]; break
            cl = lens(pp); ys = [HT.height(r['hp'], d) if r['hp'] else 0.0 for d in cl]; fl = [3] * len(pp)
            for k, d in enumerate(cl):
                if ys[k] <= HT_UP and (r['id'] in HELD or ys[k] >= -0.05) and paved(pp[k][0], pp[k][1], 0.05):
                    fl[k] = 8 | (3 if any(0 <= k2 < len(ys) and ys[k2] < -0.05 for k2 in (k - 1, k + 1)) else 0)   # (a foot on the street: not drawn; where the ramp comes up out of a cut onto it, the cut's walls run on to that point — bakes 7, 8 left a cut's side open)
        # a wall of fill stands to within a metre of where its foot meets paving, not a whole piece (6 m) short of it: where
        # the foot of a side goes from paving to free ground within a piece, a point is put there (the on-ramp from
        # Inglewood Ave at (3100, 3586) had 5.6 m of its side left without a wall, its deck hanging over the verge, because
        # the piece's far end touched the street's kerb)
        def foot_on(x, z): return len(ttree.query(SPoint(x, z).buffer(0.3, quad_segs=2), predicate='intersects')) > 0 or paved(x, z, 0.3)
        put = []
        for k in range(len(pp) - 1):
            L = cl[k + 1] - cl[k]
            if L < 2.5 or max(ys[k], ys[k + 1]) <= 0.25 or min(ys[k], ys[k + 1]) >= PIER_UP: continue   # (a bridge's side has no wall to stand)
            ux, uz = unit(pp[k + 1][0] - pp[k][0], pp[k + 1][1] - pp[k][1]); m = int(math.ceil(L / 0.5))
            for o in (-wl, wr):
                st = [foot_on(pp[k][0] + ux * L * t / m - uz * o, pp[k][1] + uz * L * t / m + ux * o) for t in range(m + 1)]
                for t in range(m):
                    if st[t] != st[t + 1]: put.append(cl[k] + L * min(0.9, max(0.1, ((t + 2) if st[t] else (t - 1)) / m)))   # (half a metre on into the free side: the wall's foot clear of the paving)
        # (walls) likewise where its edge goes into or out of another deck on fill at its height (fill_beside, 0.2 m
        # outside the edge): a point is put there, on the side where the edge lies in the other's fill, so that the wall
        # that closes this deck's fill where the other's does not (walls_closing_fill) ends within about a metre of where
        # the two edges cross, not a whole piece (6 m) inside the other's fill or short of it
        # (never in the way's first or last segment, nor in one at or beside a tile's edge: a deck's end is squared to its
        # joint within its end segment, and a point there left it no room — 97 ends more not squared, wedges a wheel
        # fell through at the joints of I-405 by (3744, 4058); scratch bake walls/bake1)
        tl = lambda q: (math.floor(q[0] / T), math.floor(q[1] / T))
        put_cov = set()
        for k in range(len(pp) - 1):
            L = cl[k + 1] - cl[k]
            if L < 2.5 or max(ys[k], ys[k + 1]) <= 0.25 or min(ys[k], ys[k + 1]) < -0.05: continue
            if k == 0 or k == len(pp) - 2 or len({tl(pp[q]) for q in range(k - 1, k + 3)}) > 1: continue
            ux, uz = unit(pp[k + 1][0] - pp[k][0], pp[k + 1][1] - pp[k][1]); m = int(math.ceil(L / 0.5))
            for o in (-wl - 0.2, wr + 0.2):
                st = [fill_beside(r, pp[k][0] + ux * L * t / m - uz * o, pp[k][1] + uz * L * t / m + ux * o, ys[k] + (ys[k + 1] - ys[k]) * t / m) for t in range(m + 1)]
                for t in range(m):
                    if st[t] != st[t + 1]: put_cov.add(round(cl[k] + L * min(0.9, max(0.1, (t if st[t] else (t + 1)) / m)), 2))
        if put or put_cov:
            old_cl, old_fl = cl, fl; pts_ = list(zip(old_cl, pp, old_fl)); n_foot = n_cov = 0
            for src, ds in ((0, put), (1, put_cov)):                              # (the feet's points first, as before; the edges' after, where there is still room)
                for d in sorted(set(round(d, 2) for d in ds)):
                    k = max(0, bisect.bisect_right(old_cl, d) - 1)
                    if old_cl[min(k + 1, len(old_cl) - 1)] - old_cl[k] < 2.5: continue
                    d = min(max(d, old_cl[k] + 1.0), old_cl[k + 1] - 1.0)                   # (no piece shorter than a metre: its two cross-sections, square to lines a little apart, would cross within the deck)
                    if min(abs(d - c) for c, _, _ in pts_) < 1.0: continue
                    k = max(0, bisect.bisect_right(old_cl, d) - 1); pts_.append((d, at(pp, old_cl, d)[0], old_fl[k] & ~8 if not (old_fl[k] & 8 and old_fl[min(k + 1, len(old_fl) - 1)] & 8) else old_fl[k]))
                    if src: n_cov += 1
                    else: n_foot += 1
            pts_.sort(key=lambda q: q[0]); pp = [q[1] for q in pts_]; fl = [q[2] for q in pts_]; cl = lens(pp); ys = [HT.height(r['hp'], d) if r['hp'] else 0.0 for d in cl]
            counts['bridges: points put where a wall\'s foot leaves paving'] += n_foot
            counts['bridges: points put where a deck\'s edge goes into or out of another deck on fill (walls)'] += n_cov
        # where another structure leaves or joins at a node of this one and runs beside it, the side facing it is open
        # where the deck runs on, end to end, into one of another width (the map's way ends where the lane count changes),
        # a tunnel: covered where its road lies CLEAR or more under the ground — a ceiling under the ground, bit
        # 24 —; where the cover begins or ends a point is put, its portal (bit 25: the face from the ceiling up to the
        # ground, towards the open cut). Elsewhere below 0 it is an open cut (tilework.js draws the walls; the ground
        # is opened over it: ground_with_cuts)
        if r['hp'] and r['tg'].get('tunnel') not in (None, 'no'):
            cv = lambda y: y <= cover_from(r); add = []
            for k in range(len(pp) - 1):
                if cv(ys[k]) != cv(ys[k + 1]):
                    a, b = cl[k], cl[k + 1]
                    for _ in range(30):
                        m = (a + b) / 2
                        if cv(HT.height(r['hp'], m)) == cv(ys[k]): a = m
                        else: b = m
                    add.append((k, b if cv(ys[k + 1]) else a))
            for k, d in reversed(add): pp.insert(k + 1, at(pp, cl, d)[0]); fl.insert(k + 1, fl[k] & fl[k + 1])   # (at d along the drawn line, as its heights are read: ys of cl)
            cl = lens(pp); ys = [HT.height(r['hp'], d) for d in cl]; portal = {k + 1 + i for i, (k, _) in enumerate(add)}
            for e, n in ((0, r['nd'][0]), (len(pp) - 1, r['nd'][-1])):             # (a covered end with no covered tunnel going on from it: a portal too)
                if cv(ys[e]) and not any(q is not r and q['tg'].get('tunnel') not in (None, 'no') and q.get('hp') and cv(HT.height(q['hp'], 0.0 if q['nd'][0] == n else q['cl'][-1])) for q in snode[n]): portal.add(e)
            for k in range(len(pp)):
                if cv(ys[k]): fl[k] |= 1 << 24
                if k in portal: fl[k] |= 1 << 25
            counts['ground below 0: tunnel m covered'] += sum(cl[k + 1] - cl[k] for k in range(len(pp) - 1) if cv(ys[k]) and cv(ys[k + 1])); counts['ground below 0: portals'] += len(portal)
        # the wider is drawn narrowed at that end to the other's edges and widens out at DECK_TAPER metres along per metre
        # of width (bits 8–15, 16–23 of a point's flags: how much its left, right edge is drawn in, decimetres): no step in
        # its edges and parapets, no seam across its lanes (the exits to Inglewood Ave at (2969.5, 3487) and to Hawthorne
        # Blvd at (3793, 4193), and the tops of their loops)
        # (freeway: the edges compared exactly, each way's at its own end — its lanes shifted as xsec.py lays them, its
        # shoulders —, and the lanes' edges apart from the deck's: a lane added or dropped tapers as a lane, on its own
        # side, at 50:1 (HDM 504.2(3)); the other lanes keep their 3.66 m. TLl, TRl: the lanes' edges drawn in)
        TL, TR = [0.0] * len(pp), [0.0] * len(pp); TLl, TRl = [0.0] * len(pp), [0.0] * len(pp)
        med_k = [bool(r.get('xs')) and XS.median_at(r, cl[k] * r['cl'][-1] / (cl[-1] or 1.0))[1] for k in range(len(pp))]   # (xsec5: the points whose left edge is a paved median's middle)
        def ends_w(q, d):                                                          # (deck left, lanes left, lanes right, deck right: metres from the MAP's line)
            if q.get('xs'):
                s_ = XS.shift_at(q, d); sl_, _ = XS.median_at(q, d); t_ = q['xs']['tw'] / 2
                return t_ + sl_ - s_, t_ - s_, t_ + s_, t_ + q['xs']['shr'] + s_
            _, qtw, a_, b_ = deck(q); return a_, qtw / 2, qtw / 2, b_
        for e, n in ((0, r['nd'][0]), (-1, r['nd'][-1])):
            if r.get('xs'):                                                        # (freeway: the joins xsec.py found — at a merge or a parting the edge that runs on, elsewhere both)
                pairs = [(rmap_s.get(qid), keep, third) for qid, keep, third in XS.JIDX.get((r['id'], 0 if e == 0 else 1), ())]
                pairs = [(q, keep, third) for q, keep, third in pairs if q is not None]
            else:
                others = [q for q in snode[n] if q is not r]
                if len(others) != 1: continue                                      # (a merge or a parting: the decks' own bits)
                pairs = [(others[0], 0, False)]
            for q, keep, third in pairs:
                if not ((e == 0 and q['nd'][-1] == n) or (e == -1 and q['nd'][0] == n)): continue
                if (r['id'], 0 if e == 0 else 1) in XS.NOTAPER: counts['freeway: joins at a bend over 15°: the deck tapered, no lane (xsec2)'] += 1   # (xsec2: the DECK tapers into the bend as anywhere — no lane does, xsec.usable — : left squared, its edge stepped half a lane at 13 joins with the rule on)
                qy = HT.height(q['hp'], q['cl'][-1] if e == 0 else 0.0) if q.get('hp') else 0.0
                if abs(qy - ys[e]) > 0.15: continue
                mine_, theirs_ = ends_w(r, 0.0 if e == 0 else r['cl'][-1]), ends_w(q, q['cl'][-1] if e == 0 else 0.0)
                dl, dr = max(0, round(mine_[0] * 10) - round(theirs_[0] * 10)) / 10, max(0, round(mine_[3] * 10) - round(theirs_[3] * 10)) / 10   # (in the tiles' decimetres, as both edges are written)
                ll, lr = max(0.0, mine_[1] - theirs_[1]), max(0.0, mine_[2] - theirs_[2])
                if third and keep < 0: dr = lr = 0.0                                   # (a third way on the right: only the left edge runs on)
                if third and keep > 0: dl = ll = 0.0
                if third:                                                          # (w28: two ways that come together, or one that parts: this deck's edge is drawn in no further than the other one's edge there — where a ramp of one lane met one of three at a bend, (2521, -1290), the deck they run on into was as narrow as the one lane's, 1.8 m short of the three lanes' edge)
                    for w_ in snode[n]:
                        if w_ is r or w_ is q or not ((e == 0 and w_['nd'][-1] == n) or (e == -1 and w_['nd'][0] == n)): continue
                        if abs((HT.height(w_['hp'], w_['cl'][-1] if e == 0 else 0.0) if w_.get('hp') else 0.0) - ys[e]) > 0.15: continue
                        o_ = ends_w(w_, w_['cl'][-1] if e == 0 else 0.0); dl = min(dl, max(0, round(mine_[0] * 10) - round(o_[0] * 10)) / 10); dr = min(dr, max(0, round(mine_[3] * 10) - round(o_[3] * 10)) / 10)
                if dl < 0.05 and dr < 0.05: continue
                Lt = float(r['tg']['opens']) if e == 0 and r['tg'].get('opens') else min(DECK_TAPER * max(dl, dr, ll, lr), (0.97 if e and r['tg'].get('accel') == 'end' else 0.8) * cl[-1])   # (w41, `opens`: as its lane does, xsec.lane_in)
                for k in range(len(pp)):
                    s = cl[k] if e == 0 else cl[-1] - cl[k]
                    if s < Lt: f_ = 1 - s / Lt; TL[k] = TL[k] if med_k[k] else max(TL[k], dl * f_); TR[k] = max(TR[k], dr * f_); TLl[k] = max(TLl[k], ll * f_); TRl[k] = max(TRl[k], lr * f_)   # (xsec5: a paved median's edge is the middle itself — both directions reach it, xsec.median_at —, never tapered in from the way it runs on from: from a way that merged from the median's side it left a slit of up to 1.8 m to the other direction's deck over 60 m at (2383, 193). terminal_sides' yields to a ramp beside still draw it in)
                counts['bridges: decks narrowed where they run on into a narrower one'] += 1
        if r.get('xs'):                                                            # (xsec5: a freeway's lanes' edges drawn in from xsec.lane_in — the one description of the lane taper, which the median's middle is measured from too)
            for k in range(len(pp)): TLl[k], TRl[k] = XS.lane_in(r, cl[k] * r['cl'][-1] / (cl[-1] or 1.0))   # (the drawn line's length to the map's: resampled, it cuts the corners)
        terminal_sides(r, pp, cl, ys, fl, TL, TR, TLl, TRl)
        opposite_sides(r, pp, cl, ys, fl, TL, TLl)
        rail_over_shoulder(r, pp, cl, ys, TL, TR)
        near_ = {id(q): q for n in r['nd'] for q in snode[n] if q is not r and (n in (q['nd'][0], q['nd'][-1]) or n in (r['nd'][0], r['nd'][-1]))}
        for q in near_.values():
            qk, qtw, qwl, qwr = deck(q); qp = q['p']
            for i, (x, z) in enumerate(pp):
                best = None
                for k, ((ax, az), (bx, bz)) in enumerate(zip(qp, qp[1:])):
                    d, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
                    if best is None or d < best[0]: best = (d, ax + (bx - ax) * t, az + (bz - az) * t, q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * t, (k == 0 and t <= 1e-6) or (k == len(qp) - 2 and t >= 1 - 1e-6))
                d, qx, qz, qd, past = best
                if d > 40 or past: continue                                        # (… not where its nearest point is its own end: the way that goes on from this one's end, end to end, opens no side — each joint of a freeway's ways had 6 m of parapet missing)
                a = pp[max(0, i - 1)]; b = pp[min(len(pp) - 1, i + 1)]; ux, uz = unit(b[0] - a[0], b[1] - a[1]); side = (qx - x) * -uz + (qz - z) * ux   # > 0: q lies to the right
                if r.get('xs') and q.get('xs') and (r['xs'].get('seen') or q['xs'].get('seen')):   # (w46: a ramp laid on its lane as seen, metres off the map's line: how the two lie beside each other is asked of where they are laid. By the map's lines the ramp that joins the connector from I-105 to I-405 south lay inside it for its last twelve metres, its outer side open, the paving drawn in by four metres there)
                    kq_ = min(len(qp) - 2, max(0, bisect.bisect_right(q['cl'], qd) - 1)); vq_ = unit(qp[kq_ + 1][0] - qp[kq_][0], qp[kq_ + 1][1] - qp[kq_][1]); sq_ = XS.shift_at(q, qd); sr_ = XS.shift_at(r, min(cl[i], r['cl'][-1])); ex_, ez_ = (qx - vq_[1] * sq_) - (x - uz * sr_), (qz + vq_[0] * sq_) - (z + ux * sr_); d, side = math.hypot(ex_, ez_), ex_ * -uz + ez_ * ux
                mine, theirs = (wr if side > 0 else wl), max(qwl, qwr)
                if 0.15 < (HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[i] < DK.DEPTH:   # (the other deck higher, by less than a deck's depth: a parapet of this one that stands inside it would stand through it — the follower's at the merge into I-105 west (2058, −843) stood 0.5 m up through the deck the car was on)
                    if abs(d - mine) < theirs - 0.2: fl[i] &= ~(2 if side > 0 else 1)
                    if d + (wl if side > 0 else wr) < theirs - 0.2: fl[i] &= ~(1 if side > 0 else 2)
                if abs(ys[i] - (HT.height(q['hp'], qd) if q.get('hp') else 0.0)) > 0.15: continue   # (decks at two heights beside each other: each keeps its parapets, and both are drawn)
                if d < mine + theirs - 0.3: fl[i] &= ~(2 if side > 0 else 1)
                if not past and d + (wl if side > 0 else wr) < theirs - 0.2: fl[i] &= ~(1 if side > 0 else 2)   # (… and so is the far side, where it stands inside the other's deck: a ramp the map begins at a freeway's middle line had its parapet across the freeway's lanes, and the car went through it)
        # and no parapet stands inside any other deck at its height, met at a node or not: two carriageways the map draws
        # closer than their lanes need overlap, and the median's parapet of the one stood in the other's fast lane
        for i, (x, z) in enumerate(pp):
            best = {}
            for q, k in stgrid.get((int(x // 50), int(z // 50)), ()):
                if q is r or id(q) in near_: continue
                (ax, az), (bx, bz) = q['p'][k], q['p'][k + 1]; d, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
                if d < 40 and (id(q) not in best or d < best[id(q)][0]): best[id(q)] = (d, ax + (bx - ax) * t, az + (bz - az) * t, q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * t, q, (k == 0 and t <= 1e-6) or (k == len(q['p']) - 2 and t >= 1 - 1e-6))
            for d, qx, qz, qd, q, past in best.values():
                if past: continue
                _, _, qwl, qwr = deck(q); theirs = max(qwl, qwr)
                a = pp[max(0, i - 1)]; b = pp[min(len(pp) - 1, i + 1)]; ux, uz = unit(b[0] - a[0], b[1] - a[1]); side = (qx - x) * -uz + (qz - z) * ux
                mine, far = (wr, wl) if side > 0 else (wl, wr)
                if 0.15 < (HT.height(q['hp'], qd) if q.get('hp') else 0.0) - ys[i] < DK.DEPTH:   # (as above: no parapet through a deck standing over it)
                    if abs(d - mine) < theirs - 0.2: fl[i] &= ~(2 if side > 0 else 1)
                    if d + far < theirs - 0.2: fl[i] &= ~(1 if side > 0 else 2)
                if abs(ys[i] - (HT.height(q['hp'], qd) if q.get('hp') else 0.0)) > 0.15: continue
                if abs(d - mine) < theirs - 0.3: fl[i] &= ~(2 if side > 0 else 1)
                if d + far < theirs - 0.2: fl[i] &= ~(1 if side > 0 else 2)
                if r.get('xs') and q.get('xs') and r['cls'] == q['cls'] == 'motorway': continue   # (two freeway carriageways xsec.py lays: terminal_sides draws each on its own side of the line between them, exactly — this test, on the map's lines and one width a way, hid a ramp where the freeway's deck was not, round 7)
                if wl + wr < qwl + qwr and d < mine + theirs and not (r.get('gore') and q['cls'] == 'motorway'): fl[i] |= 4   # (w41: … not a ramp laid beside its freeway as seen: neither lies on the other, and raised it hid the line painted between them)
                if r.get('xs') and q.get('xs') and XS.ON:                            # (xsec5: two decks xsec.py lays — a ramp beside a freeway it does not meet at a node —: "wholly within" read on the decks AS LAID (lines moved by their shifts, the header's widths), not on the map's lines and one width a way: a 2-lane ramp beside I-405 at (2437, −1690) was left out by the map's lines while its laid deck reached 1.7 m past the freeway's — decks that meet with a gap, 'hidden')
                    if wl + wr < qwl + qwr and not past:
                        kq_ = min(len(q['p']) - 2, max(0, bisect.bisect_right(q['cl'], qd) - 1)); vq_ = unit(q['p'][kq_ + 1][0] - q['p'][kq_][0], q['p'][kq_ + 1][1] - q['p'][kq_][1])
                        sq_, tq_ = XS.shift_at(q, qd), q['xs']['tw'] / 2; cq = (qx - vq_[1] * sq_, qz + vq_[0] * sq_); s_i = XS.shift_at(r, cl[i]) if cl[i] <= r['cl'][-1] else XS.shift_at(r, r['cl'][-1])
                        cr = (x - uz * s_i, z + ux * s_i); o_ = (cr[0] - cq[0]) * -vq_[1] + (cr[1] - cq[1]) * vq_[0]   # (r's laid middle, metres to q's right of q's laid middle)
                        same_ = ux * vq_[0] + uz * vq_[1] > 0; rl_, rr_ = r['xs']['tw'] / 2 + XS.median_at(r, cl[i])[0], r['xs']['tw'] / 2 + r['xs']['shr']
                        lo_, hi_ = (o_ - rl_, o_ + rr_) if same_ else (o_ - rr_, o_ + rl_)
                        if lo_ >= -(tq_ + XS.median_at(q, qd)[0]) + 0.2 and hi_ <= tq_ + q['xs']['shr'] - 0.2: fl[i] |= 8
                    continue
                if wl + wr < qwl + qwr and not past and d + (wl if side > 0 else wr) < theirs - 0.2: fl[i] |= 8   # (alongside it: a point past the other's end is not in it)
        # a deck is drawn as a bridge (its fascia, its soffit 1.6 m under the deck, piers under it: bit 5) where it is more
        # than PIER_UP high and is a bridge — or lies over paving, where no fill can stand (drawn_as_bridge). Lower,
        # nothing passes under it, and it stands on fill held by walls as a ramp does. Where the one meets the other — and
        # where a bridge's deck begins or ends at a deck not drawn as one, or at none — a wall closes the space under the
        # soffit (bit 4: the abutment)
        for k in range(len(pp)):
            if ys[k] >= PIER_UP:
                a = pp[max(0, k - 1)]; b = pp[min(len(pp) - 1, k + 1)]
                if bridge or over_paving(pp[k][0], pp[k][1], *unit(b[0] - a[0], b[1] - a[1]), wl, wr): fl[k] |= 32
        seg = [bool(fl[k] & 32 and fl[k + 1] & 32) for k in range(len(pp) - 1)]
        for k in range(len(pp)):
            a = seg[k - 1] if k > 0 else (goes_on_as_bridge(r, r['nd'][0], ys[0]) if seg and seg[0] else False)
            b = seg[k] if k < len(seg) else (goes_on_as_bridge(r, r['nd'][-1], ys[-1]) if seg and seg[-1] else False)
            if a != b:
                u = unit(pp[min(len(pp) - 1, k + 1)][0] - pp[max(0, k - 1)][0], pp[min(len(pp) - 1, k + 1)][1] - pp[max(0, k - 1)][1])
                if over_paving(pp[k][0], pp[k][1], *u, wl, wr): counts['bridges: abutments left out, their foot on paving'] += 1; ABUT_OUT.append([round(pp[k][0], 1), round(pp[k][1], 1), round(ys[k], 1)]) if SHEET[1] is None else None; continue
                fl[k] |= 16; counts['bridges: abutments'] += 1
        counts['bridges: points of a deck not tagged a bridge drawn as one (over paving)'] += 0 if bridge else sum(1 for k in range(len(pp)) if fl[k] & 32)
        # a wall that holds fill stands only on free ground: where its foot would stand on a street, a walk, an apron,
        # the paving where streets meet or a service way, there is none (bits 6, 7: left, right) — the deck's edge is a
        # fascia over it, its underside closed
        def foot(k, o):
            a = pp[max(0, k - 1)]; b = pp[min(len(pp) - 1, k + 1)]; ux, uz = unit(b[0] - a[0], b[1] - a[1]); return pp[k][0] - uz * o, pp[k][1] + ux * o
        for k in range(len(pp) - 1):
            if max(ys[k], ys[k + 1]) <= WALL_UP: continue                       # (walls: tested wherever a wall may stand — the deck above the ground at all)
            for bit, o in ((64, -wl), (128, wr)):
                A, B = foot(k, o + (TL[k] if o < 0 else -TR[k])), foot(k + 1, o + (TL[k + 1] if o < 0 else -TR[k + 1]))
                if len(ttree.query(SLine([A, B]).buffer(0.3, quad_segs=2), predicate='intersects')) or any(paved(x, z, 0.3) for x, z in (A, B, ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2))): fl[k] |= bit; fl[k + 1] |= bit
                else: continue
                if max(ys[k], ys[k + 1]) > 0.25 and min(ys[k], ys[k + 1]) < PIER_UP and not (fl[k] & 32 and fl[k + 1] & 32) and len(wtree.query(SLine([A, B]).buffer(0.3, quad_segs=2), predicate='intersects')) and SHEET[1] is None:   # (a deck on fill whose edge hangs over a walk: the audit — none, WALK_CLEAR)
                    counts['bridges: deck edge on fill over a walk or apron, no wall'] += 1; OVER_WALK.append([round((A[0] + B[0]) / 2, 1), round((A[1] + B[1]) / 2, 1)])
        counts['bridges: points where a wall would stand on paving (none stands)'] += sum(1 for k in range(len(pp)) if fl[k] & 192)
        for e, n in ((0, r['nd'][0]), (-1, r['nd'][-1])):                        # a deck that meets a way on the ground meets it at the ground's level: no step
            if ys[e] > 0.05 and SHEET[1] is None and any(n in q['nd'] and not q.get('struct') for q in GROUND_AT.get(n, ())):
                counts['bridges: decks meeting the ground with a step over 5 cm'] += 1; STEPS.append([round(pp[e][0], 1), round(pp[e][1], 1), round(ys[e], 2)])
        # (freeway) the deck is written about its LANES' middle: each point moved to the right of the map's line by the
        # shift xsec.py lays (placement, the median), the header's widths its lanes' half and its widest shoulders, each
        # point's edges drawn in from them (bits 8–23: the deck's edges), its lanes' edges drawn in where a lane tapers
        # (bits 32–39 left, 40–47 right, decimetres: tilework.js draws its lane lines 3.66 m apart from the side kept),
        # and bit 31 where its left edge is the middle of a paved median: a concrete barrier stands there (half of it
        # on each direction's edge)
        PX, PZ, FW = [q[0] for q in pp], [q[1] for q in pp], [0] * len(pp); wl_h, wr_h = wl, wr; crossed = set()
        if r.get('xs'):
            xs_ = r['xs']; t_ = xs_['tw'] / 2; Nn = normals(pp); sh_ = [XS.shift_at(r, d) for d in cl]; md_ = [XS.median_at(r, d) for d in cl]
            for k_, e_ in ((0, 0), (len(pp) - 1, -1)):                              # (at a joint with the way it goes on into, both ends moved across the joint's own line — the bisector the page squares both to —, so that two ways shifted by different amounts meet on one cross-section, no slit between them)
                w1 = joint_w(r, pp, cl, k_, e_)
                if w1 is not None: ux_, uz_ = unit(*w1); ux_, uz_ = (ux_, uz_) if e_ else (-ux_, -uz_); Nn[k_] = (-uz_, ux_)
            lp_, wl_h, wr_h = xs_laid(r, pp, cl, Nn)                                 # (xsec4: the one reader of where the deck lies — sgrid's too)
            el_, er_ = xs_edges(r, lp_, Nn)
            for k in range(len(pp)):
                PX[k], PZ[k] = lp_[k]
                tl_ = max(0.0, wl_h - (t_ + md_[k][0] - TL[k])); tr_ = max(0.0, wr_h - (t_ + xs_['shr'] - TR[k]))
                for E_, bit_ in ((el_, 1), (er_, 2)):                            # (w43: its paving out to where it was seen to end, on a side open to no other deck — or where its barrier was seen to stand between the two)
                    if E_[k] is None or not (fl[k] & bit_ or E_[k][1]) or bit_ == 1 and md_[k][1]: continue
                    counts['decks: points whose paving ends where it was seen to'] += 1
                    if bit_ == 1: tl_ = max(0.0, wl_h - (t_ + E_[k][0]))
                    else: tr_ = max(0.0, wr_h - (t_ + E_[k][0]))
                    if E_[k][1]: fl[k] |= bit_
                Wd_, ta_, tb_ = int(round(wl_h * 10)) + int(round(wr_h * 10)), min(255, int(round(tl_ * 10))), min(255, int(round(tr_ * 10)))
                if ta_ + tb_ > Wd_ - 1: crossed.add(k)
                a_, b_ = never_past(Wd_, ta_, tb_, 'deck')
                c_, d_ = never_past(int(round(xs_['tw'] * 10)), min(255, int(round(TLl[k] * 10))), min(255, int(round(TRl[k] * 10))), 'lanes')
                FW[k] = a_ << 8 | b_ << 16 | c_ << 32 | d_ << 40 | (1 << 31 if md_[k][1] else 0)
                counts['freeway: points on a paved median (its barrier)'] += 1 if md_[k][1] else 0
            XEND[(r['id'], 0)] = (sh_[0] - t_ - md_[0][0] + TL[0], sh_[0] - t_ + TLl[0], sh_[0] + t_ - TRl[0], sh_[0] + t_ + xs_['shr'] - TR[0])
            XEND[(r['id'], 1)] = (sh_[-1] - t_ - md_[-1][0] + TL[-1], sh_[-1] - t_ + TLl[-1], sh_[-1] + t_ - TRl[-1], sh_[-1] + t_ + xs_['shr'] - TR[-1])
        else:
            for k in range(len(pp)):
                Wd_, ta_, tb_ = int(round(wl * 10)) + int(round(wr * 10)), min(255, int(round(TL[k] * 10))), min(255, int(round(TR[k] * 10)))
                if ta_ + tb_ > Wd_ - 1: crossed.add(k)
                a_, b_ = never_past(Wd_, ta_, tb_, 'deck')
                FW[k] = a_ << 8 | b_ << 16 | a_ << 32 | b_ << 40 | (1 << 31 if r['tg'].get('dive') and r['tg']['dive'] != 'own' and not r['cls'].endswith('_link') and not fl[k] >> 24 & 1 else 0) | (RAIL_L if r['tg'].get('dive') and not r['cls'].endswith('_link') else 0)   # (31/12/2026: not where a street of two directions on one floor goes down — W 120th Street under I-405: painted lines between them) (1/1/2027: either way each direction's left line is drawn though that side is open, RAIL_L: Sepulveda's two yellow lines beside its barrier shine in the laser's own brightness, at x −109.6 and −106.9) (w47: a street in its own open cut: the strip between its two directions has a barrier at either side; in the tunnel each has its wall)
        # (xsec4) a row whose deck edges, drawn in, would pass each other lies wholly beyond the line it is drawn in to (in
        # the other deck): it is left out (bit 3), as terminal_sides leaves out a row wholly within, and it takes its
        # nearest drawn row's edges — the segment from it to a row that is drawn is then that row's width, square (held
        # at 1 dm instead, the edge swung 7 m across in 1.4 m and its parapet's faces stood inside out: (2423, −774))
        keep_ = [k for k in range(len(pp)) if k not in crossed]
        for k in crossed:
            if not keep_: break
            if k - 1 in crossed and k + 1 in crossed: continue                     # (between two such rows: its edges, held 1 dm apart, as they were — the segments either side are not drawn, and decks.py's audit of a hidden row reads them: given a drawn row's width, three points of a ramp beside I-105 read as holes, t3)
            j_ = min(keep_, key=lambda q: abs(q - k)); fl[k] |= 8; FW[k] = (FW[k] & ~(0xFFFF << 8)) | (FW[j_] & (0xFFFF << 8))
            counts['xsec4: rows left out: their drawn-in edges would pass each other (in the deck they are drawn in to)'] += 1
        if r.get('xs') and len(pp) > 1: LAIDE[id(r)] = (list(cl), [wl_h - ((FW[k] >> 8) & 255) / 10 for k in range(len(pp))], [wr_h - ((FW[k] >> 16) & 255) / 10 for k in range(len(pp))])
        # each segment goes to the tile its middle lies in; a tile's run of them is one entry
        cur, run, s0 = None, [], 0.0
        def reach_pt(k, i, j, w, far=0.3 * GRID):
            """(xsec4) the end's point reached 2–4 dm past the joint along w, on the grid (GRID a metre): of the grid points there,
            the one nearest the joint's own cross line through the end's TRUE place (PX, PZ unrounded) — each of the two
            ends rounded on its own put them 0.15 m apart across the joint at (3248.1, 3694.8): a step in both edges"""
            L_ = math.hypot(*w) or 1.0; ux_, uz_ = w[0] / L_, w[1] / L_; tx, tz = (PX[k] - i * T) * GRID, (PZ[k] - j * T) * GRID; best = None
            for ix in range(int(math.floor(tx + far * ux_)) - 2, int(math.floor(tx + far * ux_)) + 4):
                for iz in range(int(math.floor(tz + far * uz_)) - 2, int(math.floor(tz + far * uz_)) + 4):
                    a_ = (ix - tx) * ux_ + (iz - tz) * uz_
                    if not far - 0.1 * GRID <= a_ <= far + 0.1 * GRID: continue                                 # (tried 3–4.5 dm, t8: two ends up to 0.9 m apart — the joints check's pairing (0.8 m) lost 17 joints, lips > 3 cm 18 → 31: back to 2–4)
                    c_ = (abs((ix - tx) * -uz_ + (iz - tz) * ux_), abs(a_ - far))
                    if best is None or c_ < best[0]: best = (c_, [ix, iz])
            return best[1] if best else [int(round(tx + far * ux_)), int(round(tz + far * uz_))]
        def one_row(k, i, j):
            """(xsec5, "one joint, one row" — the conductor's design, notes/w8-xsec4.md §3, §8) the point both pieces of a
            joint end ON, in the tile's decimetres — or None where the end still reaches past (reach_pt). A tile's edge
            cutting a way: its own point, the same for both pieces. Two ways of one road end to end (joint_w's pair) with
            lanes of one width: ONE point for both, rounded once — the map's node moved along the joint's normal by the
            mean of the two ways' shifts there (their lanes' middles, which the join's eases make one within 0.15 m) —, so
            both pieces end in the same cross-section: no reach past, no slit, and merge_pieces makes them one piece where
            their headers agree. Ways of two widths keep the reach: tilework.js draws the lane lines from the row's point
            (−tw/2 + 3.66 k), so a row shared by two widths cannot be written (LEFT, notes §C)"""
            if 0 < k < len(pp) - 1: return [int(round((PX[k] - i * T) * GRID)), int(round((PZ[k] - j * T) * GRID))]
            key = (r['id'], 0 if k == 0 else 1); pk = PAIRED.get(key); q = rmap_s.get(pk[0]) if pk else None
            if q is None or not q.get('xs') or not r.get('xs') or abs(q['xs']['tw'] - r['xs']['tw']) > 0.01: return None
            jk = tuple(sorted([key, pk]))
            if jk not in JPT:
                s_q = XS.shift_at(q, 0.0 if pk[1] == 0 else q['cl'][-1]); s_r = XS.shift_at(r, 0.0 if k == 0 else r['cl'][-1])
                if abs(s_q - s_r) > 0.15: JPT[jk] = None
                else:
                    m = (s_q + s_r) / 2; JPT[jk] = (int(round((pp[k][0] + Nn[k][0] * m) * GRID)), int(round((pp[k][1] + Nn[k][1] * m) * GRID)))
            g = JPT[jk]
            if g is None: return None
            counts['xsec5: joint ends written on one row with the other piece'] += 1
            return [g[0] - int(round(i * T * GRID)), g[1] - int(round(j * T * GRID))]
        def flush():
            if cur and len(run) > 1:
                i, j = cur
                if square(i, j) is not None:
                    if SHEET[1] is None: DECK_PIECES.append(((i, j), len(SHEET[0][(i, j)]['f']), r['id']))   # (which way each piece is: decks.py's audits)
                    row = [[int(round((PX[k] - i * T) * GRID)), int(round((PZ[k] - j * T) * GRID)), int(round(ys[k] * 100)), fl[k] | FW[k]] for k in run]   # (on a grid of GRID a metre: in whole decimetres, as until 27/12, a line's points lay up to 7 cm off it, and by a joint, 2 m apart, its edges wavered by 6°)
                    # where this piece goes on into another — the same way cut by a tile's edge, or the way the map
                    # joins end to end — its end is written with a point more, at the joint less w (GRID a metre), and the
                    # other's with the joint plus w: the page squares a piece's end to its last segment, so both ends
                    # are then one cross-section (each squared to its own segment, two ends 0.6° apart left a slit 7 cm
                    # wide 7 m out across I-405's lanes where the exit to Inglewood Ave leaves it)
                    both = len(row) == 2 and all(joint_w(r, pp, cl, k, e) is not None and off_(ys[k]) > HT_UP for e, k in ((0, run[0]), (-1, run[-1])))
                    row0 = [q[:] for q in row]
                    for e, k in ((0, run[0]), (-1, run[-1])):
                        if off_(ys[k]) <= HT_UP: continue                                # (on the ground the street's own surface is under it; below it, in a cut, the walls of two pieces meet at the joint as the parapets do)
                        w1 = joint_w(r, pp, cl, k, e)
                        if w1 is None: continue
                        op_ = one_row(k, i, j) if XS.ON and r.get('xs') else None                # (xsec5: the end ON the joint, on the row both pieces share — before the point 2 m back is put from it, so both ends square to the same cross-section)
                        if op_: row[e] = op_ + row[e][2:]
                        nb_ = row0[-2] if e else row0[1]; seg = math.hypot(row0[e][0] - nb_[0], row0[e][1] - nb_[1])
                        room = (0.35 if both else 0.8) * seg                             # (never past the point before it; a piece of one segment with a joint at each end gives each a third of it)
                        sx, sz = (row[e][0] - nb_[0]) / max(1e-9, seg), (row[e][1] - nb_[1]) / max(1e-9, seg); L1 = math.hypot(*w1)
                        turn = math.acos(max(-1.0, min(1.0, abs(sx * w1[0] + sz * w1[1]) / L1)))
                        need = (max(wl, wr) * math.tan(turn) + 0.2) * GRID                 # (the cross-section put there must not cross the one before it within the deck: a fold)
                        w = next(((m * w1[0], m * w1[1]) for m in ((1, 2) if seg < 4.5 * GRID else (2, 1)) if need <= m * L1 <= room), None)   # (2 m where there is room, else 1 m: the same direction either way, which is all the page squares to) (w25: 1 m first where the line bends so that its pieces are short: 2 m straight on along the joint's direction left the curve by 11 cm, a corner of 15° in both edge lines)
                        if w is None:
                            counts['bridges: deck ends not squared: no room for it in the piece'] += 1
                            if XS.ON and r.get('xs'):                                    # (xsec: … and not squared, it still reaches past the joint: bench #42, I-405 north at (3887, 4179), a 2-point piece between two)
                                more_ = min(0.4, max(0.0, max(wl, wr) * math.tan(turn) - 0.3))   # (B1: how much further than its reach the slant opens at the deck's edge — but the further reach pushes that edge sideways by its own slant: not where by more than 5 cm. At (4162, 4429), 10° off, it closed nothing of 2 m and put a step of 0.11 m in the edge)
                                if more_ * math.tan(turn) > 0.05: more_ = 0.0
                                k_e = len(row) - 1 if e else 0; row[k_e] = reach_pt(k, i, j, w1, (0.3 + more_) * GRID) + row[k_e][2:]   # (B1: … and as much further as its own slant opens at the deck's edge: at (3884, 4183), 2.7° off, a wedge of 0.14 m stood open 10 m out — a wheel with no deck) (xsec5: an end not squared — no room for the point 2 m back — keeps the reach even where a shared row was found: its last segment's own slant squared it, 11° off the other piece's at (4162.7, 4429.6), a fold and a wedge (scratch bake a2))
                            continue
                        d = cl[k] - math.hypot(*w) / GRID if e else cl[k] + math.hypot(*w) / GRID
                        q = [row[e][0] - w[0], row[e][1] - w[1], int(round((HT.height(r['hp'], d) if r['hp'] else 0.0) * 100)), (row[e][3] & nb_[3] & 255 & ~16) | (row[e][3] & ~255)]   # (its bits those both its neighbours have: each of the two segments then has a parapet, a wall, a bridge, exactly where the one segment had — with the end's bits a ramp's first 2 m stood a parapet each side inside the freeway's lanes)
                        if e: row.insert(len(row) - 1, q)
                        else: row.insert(1, q)
                        counts['bridges: deck ends squared to the joint they share'] += 1
                        if XS.ON and r.get('xs'):                                        # (xsec: with the cross-section rule on, the two ends' points are the lanes' middles of two ways moved by two shifts, each rounded to decimetres: a sliver of 0.1 m opened at a joint — the bench, I-405 at (2991, 3410), a wheel with no deck. Each end reaches 2 dm past the joint along w: the two overlap, no sliver)
                            k_e = len(row) - 1 if e else 0; row[k_e] = (op_ or reach_pt(k, i, j, w)) + row[k_e][2:]
                    SHEET[0][(i, j)]['f'].append([kind, (1 if bridge else 0) | (2 if r.get('xs', {}).get('surface') == 'asphalt' or r['tg'].get('dive') == 'own' and XS.paved_with(r) == 'asphalt' else 0) | (4 if r['tg'].get('ref') in XS.DATA['surface']['shoulders_as_lanes']['refs'] or re.split('[~#@]', str(r['id']))[0] in XS.DATA['surface']['shoulders_as_lanes']['ways'] else 0) | (8 if re.split('[~#@]', str(r['id']))[0] in XS.DATA['surface']['dirt']['ways'] else 0) | (16 if carpool_asphalt(r) else 0) | (32 if last_lane_asphalt(r) else 0) | (int(round(lane_of(r) * 100)) << 8 if r['tg'].get('dive') else 0 if kind > 1 or not r.get('xs') or abs(r['xs']['lw'] - FWY_LANE) < 0.005 else int(round(r['xs']['lw'] * 100)) << 8), int(round(wl_h * 10)), int(round(wr_h * 10)), r['lanes'], int(round(run0[0] * 10))] + [v for q in row for v in (dm(q[0]), dm(q[1]), q[2], q[3])])
        run0 = [0.0]
        for k in range(len(pp) - 1):
            mx, mz = (pp[k][0] + pp[k + 1][0]) / 2, (pp[k][1] + pp[k + 1][1]) / 2; t = (int(math.floor(mx / T)), int(math.floor(mz / T)))
            if t != cur:
                flush(); cur, run, run0 = t, [k], [cl[k]]
            run.append(k + 1)
        flush(); counts['structures'] += 1; counts['structure m'] += cl[-1]
        if any(f_ & 32 for f_ in fl):                                             # its piers, where it is drawn as a bridge: about every PIER_EVERY, each column on free ground (PIER_*)
            Y = lambda d: HT.height(r['hp'], d) if r['hp'] else 0.0
            w, c = wl + wr, (wr - wl) / 2; m0 = 1 if w <= 11 else 2 if w <= 24 else 3
            if r.get('xs'):                                                        # (xsec4: the bents stand under the deck AS LAID — the line and header the tiles have (xs_laid) —, not under the map's line with one mean width: with the rule on a ramp moved up to 10 m beside its map line had its bents tested where the deck is not)
                pp = list(zip(PX, PZ)); wl, wr = wl_h, wr_h; w, c = wl + wr, (wr - wl) / 2; m0 = 1 if w <= 11 else 2 if w <= 24 else 3
            BENT = {}
            def bent(d):
                if d not in BENT:
                    (x, z), i = at(pp, cl, d); BENT[d] = bent_at(x, z, *unit(pp[i + 1][0] - pp[i][0], pp[i + 1][1] - pp[i][1]), w, c, m0, Y(d) - 1.6 - 1.3, r)
                return BENT[d]
            free = lambda d: bent(d) is not None
            goes_on = lambda n: goes_on_as_bridge(r, n, Y(0.0) if n == r['nd'][0] else Y(cl[-1]))
            def up_at(d):                                                         # (drawn as a bridge at d: between two points that are)
                k = min(len(pp) - 2, max(0, bisect.bisect_right(cl, d) - 1)); return bool(fl[k] & 32 and fl[k + 1] & 32) or (bool(fl[k] & 32) and abs(cl[k] - d) < 1e-6)
            steps = [d for d in range(0, int(cl[-1]) + 1)]; up_ = [Y(d) > PIER_UP and up_at(d) for d in steps]
            k = 0
            while k < len(steps):
                if not up_[k]: k += 1; continue
                e = k
                while e + 1 < len(steps) and up_[e + 1]: e += 1
                lo, hi = float(steps[k]), float(steps[e])
                s0 = -PIER_SPAN / 2 if k == 0 and goes_on(r['nd'][0]) else lo
                s1 = cl[-1] + PIER_SPAN / 2 if e == len(steps) - 1 and goes_on(r['nd'][-1]) else hi
                SPAN_WHO[0] = (r['id'], r['cls'], round(cl[-1]))
                for d in place_piers(free, lo, min(hi, cl[-1] - 0.5), s0, s1, PIER_EVERY, lambda d: at(pp, cl, d)[0]):
                    (x, z), i = at(pp, cl, d)
                    offs, usual = bent(d); ux, uz = unit(pp[i + 1][0] - pp[i][0], pp[i + 1][1] - pp[i][1])
                    for o in offs: column(x - uz * o, z + ux * o)
                    point('q', x, z, [int(round(math.degrees(math.atan2(pp[i + 1][1] - pp[i][1], pp[i + 1][0] - pp[i][0])))), int(round(Y(d) * 10)), 2, int(round((wl + wr) * 10)), int(round((wr - wl) / 2 * 10))] + ([] if usual else [int(round(o * 10)) for o in offs]))
                    counts['piers'] += 1; counts['piers: bents with their columns moved across to free ground'] += 0 if usual else 1
                k = e + 1
    PLACED = []                                                                    # the parked cars of the world's own sheet: (x, z, heading, their street)
    def clear(x, z, deg, own, lay):
        """may a parked car stand here: not on a crossing nor on another street's roadway (streets.py: the roadway comes first)"""
        ok = S['car_clear'](x, z, deg, own, lay)
        if SHEET[1] is None:
            if ok: PLACED.append((x, z, deg, own, lay))
            else: S['audit']['parked cars kept off a crossing or another street\'s roadway'] += 1
        return ok
    def plant_tree(x, z, kd, hq, hh, tn=None):
        """(run 4, sides) one tree or palm of a row: its kind (TREE_KINDS or PALM_KINDS), its height (m; none: its kind's own by the seed)"""
        if kd in PALM_KINDS: point('p', x, z, [PALM_KINDS[kd], int(round((hq if hq else 11 + hh % 70 / 10.0) * 10))], [1])
        else: kk = TREE_KINDS[kd]; point('p', x, z, [kk, int(round(hq / TREE_UNIT_H[kk] * 10)) if hq else tree_size(kk, hh)] + ([TREE_TINTS[tn]] if tn else []), [0])
    def lay_streets():
        """what the streets are made of and what stands along them, into the sheet being laid"""
        for ri, r in enumerate(roads):
            if r['bridge']:
                if not r['esa']: structure(r)
                continue
            counts['roads'] += 1; counts['road_m'] += r['cl'][-1]
            # (the streets of the hotel place's box too: the kerbs there are the world's now, and what stands along a kerb
            # goes where the kerb is. What that place knew of its streets' trees is in TREES; its own block stays its own.)
            p, cl = r['p'], r['cl']; seed = h32('road', r['name'] or r['id'])
            species = TREES.get(r['name'], -1 if seed % 100 < 4 else (1 if seed % 100 < 28 else 0))                       # a street is planted with one kind: none, palms, or trees —
            kind = TREE_KIND.get(r['name'], 0 if (seed >> 12) % 100 < 38 else (1 if (seed >> 12) % 100 < 86 else 2))        # figs, round-headed trees or gums (engine/plants.js)
            own = lambda x, z: ESA_BLOCK[0] < x < ESA_BLOCK[1] and ESA_BLOCK[2] < z < ESA_BLOCK[3]
            every = 12.0 + (seed >> 8) % 7
            for side in (1, -1):
                trow = side_row(r, side, STREET_TREES)                                 # (round 9, sides) a row's street trees stand in the grass strip, in place of the street's own rule on that side
                for a, b in S['sides'].get((ri, side), ()):
                    seg = sub(p, cl, a, b)
                    if len(seg) < 2: continue
                    if trow is not None:
                        gs = (r.get('strip') or {}).get(side, 0.0); o_ = max(gs / 2, ST_TREE_IN) if gs > 0 else ST_TREE_IN
                        line = offset(seg, r.get('sh', 0.0) + side * (r['hw'] + o_)); ll_ = lens(line)
                        if trow.get('at') is not None:                                     # (trees at places a row names: each taken to the strip's middle nearest it, within 3 m; run 4: an entry may carry its own kind and h)
                            Ls = SLine(line); ats = [q if isinstance(q, dict) else dict(at=q) for q in trow['at']]
                            ds = [(Ls.project(SPoint(*q['at'])), q) for q in ats if Ls.distance(SPoint(*q['at'])) < 3.0]
                        else:
                            ds = []; d = trow.get('first', trow['every'] / 2) if a == min(q[0] for q in S['sides'][(ri, side)]) else trow['every'] / 2
                            while d < ll_[-1] - 1.5: ds.append((d, {})); d += trow['every']
                        for d, q in ds:
                            if 1.5 <= d < ll_[-1] - 1.5 or (q.get('at') and 0.3 <= d < ll_[-1] - 0.3):   # (run 4: a tree at its seen place keeps it to within 0.3 m of a run's end — beside a drive's apron)
                                (x, z), _ = at(line, ll_, d); hh = h32('t', round(x), round(z))
                                if not paved(x, z, 0.8, skip=SAME.setdefault(r['name'], frozenset(o['id'] for o in roads if o['name'] == r['name']))) and not own(x, z):   # (its own street's ways do not count: the strip lies within 0.8 m of their kerb by its nature)
                                    kd, hq = q.get('kind', trow['kind']), q.get('h', trow.get('h'))
                                    plant_tree(x, z, kd, hq, hh, q.get('tint'))
                                    counts['street trees a row plants'] += 1
                    elif species >= 0 and r['cls'] != 'motorway':
                        back = offset(seg, r.get('sh', 0.0) + side * (r['hw'] + ST.side_of(r, side)[1] + TREE_BACK.get(r['name'], 1.6))); bl = lens(back); d = 5.0 + (seed >> 4) % 6
                        while d < bl[-1] - 3:
                            (x, z), _ = at(back, bl, d); hh = h32('t', round(x), round(z))
                            if looked_at(x, z): counts['street trees the rule would stand where a row says none'] += 1
                            elif not paved(x, z, 0.8) and not own(x, z): point('p', x, z, [kind, tree_size(kind, hh)] if species == 0 else [0, int((11 + hh % 70 / 10.0) * 10)], [species])
                            d += every
                    if r['prof'][-1 if side > 0 else 0][0] in 'pq':                      # cars parked along the kerb, nose the way that side's traffic goes; about one place in three taken
                        line = offset(seg, r.get('sh', 0.0) + side * (r['hw'] - 1.2)); ll = lens(line); d = 7.5 + h32('kerb', r['id'], side, round(a)) % 50 / 10.0
                        full_ = KERB_CARS.get(r['id'], (34, 34))[1 if side > 0 else 0]   # (w25: as full as the kerb was seen from above, a car in 6.4 m of it the most; one place in three where nothing was seen. GUESSED which places)
                        while d < ll[-1] - 7.5:
                            (x, z), i = at(line, ll, d); hh = h32('kerb car', round(x * 2), round(z * 2))
                            f = unit(line[i + 1][0] - line[i][0], line[i + 1][1] - line[i][1])
                            if hh % 100 < full_ and not own(x, z) and clear(x, z, math.degrees(math.atan2(f[1], f[0])), ri, r['layer']):
                                point('p', x, z, [int(round(math.degrees(math.atan2(side * f[1], side * f[0])))), (hh >> 12) % 10], [5]); counts['cars at the kerb'] += 1
                            d += 6.4
                    if SHEET[1] is not None: pass
                    elif LAMPS.get(ri):
                        # the map's own street lamps (highway=street_lamp) along this way: one at each, on its side, where
                        # the drawn kerb lets it stand (place_standing) — and no other on this way
                        kerb = offset(seg, r.get('sh', 0.0) + side * (r['hw'] + 0.6)); kl = lens(kerb)
                        for sd, d in LAMPS[ri]:
                            if sd == side and a <= d <= b: LIGHT_SEEDS.append((kerb, kl, max(0.0, min(kl[-1], d - a)), side, r['id']))
                    elif r['cls'] in ('trunk', 'primary', 'secondary', 'tertiary') and r['tg'].get('lit') != 'no':
                        # else a light every LIGHT_EVERY along each walk's run (GUESSED), looked for from the way's line out
                        # on its side; where it stands is the drawn kerb's (place_standing)
                        kerb = offset(seg, r.get('sh', 0.0) + side * (r['hw'] + 0.6)); kl = lens(kerb); d = 9.0 if side > 0 else 31.0
                        while d < kl[-1] - 2:
                            LIGHT_SEEDS.append((kerb, kl, d, side, r['id']))
                            d += LIGHT_EVERY
        for q in TREES_ROWS:                                                            # (run 4, sides) a lot's trees and palms, each where its row says (not on a roadway; what stands on a walk standing.py moves off it as any tree)
            x, z = q['at']
            if paved(x, z, 0.8):                                                       # (w25: a trunk read a little too near a roadway — a drive's half width is a rule's — goes to the nearest place beside it, 1.4 m at most)
                c_ = next(((x + math.cos(a_ * math.pi / 8) * d_, z + math.sin(a_ * math.pi / 8) * d_) for d_ in (0.35, 0.7, 1.05, 1.4) for a_ in range(16) if not paved(x + math.cos(a_ * math.pi / 8) * d_, z + math.sin(a_ * math.pi / 8) * d_, 0.8)), None)
                if c_ is None: counts['trees a row places: on a roadway (left out)'] += 1; ROW_OUT.append([round(x, 1), round(z, 1), q['kind']]); continue
                x, z = c_; counts['trees a row places: moved off a roadway\'s edge'] += 1
            plant_tree(x, z, q['kind'], q.get('h'), h32('t', round(x), round(z)), q.get('tint')); counts['trees a row places'] += 1
        if ROW_OUT: print(' trees a row places that stand on a roadway, left out:', ROW_OUT, flush=True); ROW_OUT.clear()
        for (x, z), name in S['medians']:                                               # palms down the planted medians that have them
            hh = h32('t', round(x), round(z))
            if name in MEDIANS and 'tree' in MEDIANS[name]: point('p', x, z, [MEDIANS[name]['tree'], tree_size(MEDIANS[name]['tree'], hh)], [0])
            elif any(n in name for n in MEDIAN_PALMS): point('p', x, z, [0, int((14 + hh % 60 / 10.0) * 10)], [1])
        for kind, pts in S['bands']: strip(kind, pts)
        for kd, pts in S.get('parkways', ()): strip(kd, pts, 'ks')                    # (round 9, sides) the grass strips between kerb and walk: `ks`, as `k`, kind 4 (laid on the walk's strip); run 4: another kind of strip its own (streets.py STRIP_KIND)
        if REDKERBS and SHEET[1] is None: red_kerbs()
        for kind, pts in S['polys']: area('o', [kind], pts)
        for kerb, back in S['corners']:                                                 # centimetres: how many points the kerb has; the outline — its first point, then the steps
            mx, mz = kerb[len(kerb) // 2]; i, j = int(math.floor(mx / T)), int(math.floor(mz / T))
            if not inb(mx, mz): continue
            c = [(int(round((x - i * T) * 100)), int(round((z - j * T) * 100))) for x, z in kerb + back]; out = [len(kerb), c[0][0], c[0][1]]
            for a, b in zip(c, c[1:]): out += [b[0] - a[0], b[1] - a[1]]
            SHEET[0][(i, j)]['c'].append(out)
        for kind, ring, runs in S['walks']:                                             # what of a walk, a kerb, a median lay on a roadway and was cut from it: outlines, their kerbs
            mx = sum(q[0] for q in ring) / len(ring); mz = sum(q[1] for q in ring) / len(ring); i, j = int(math.floor(mx / T)), int(math.floor(mz / T))
            if not inb(mx, mz): continue
            c = [(int(round((x - i * T) * 100)), int(round((z - j * T) * 100))) for x, z in ring]; out = [kind, len(runs)] + [v for a, n in runs for v in (a, n)] + [c[0][0], c[0][1]]
            for a, b in zip(c, c[1:]): out += [b[0] - a[0], b[1] - a[1]]
            SHEET[0][(i, j)]['w'].append(out)
        for ty, wcm, pts in S['marks']: lines('m', [ty, wcm], pts, 100)
        for kind, x, z, a in S['figures']:
            i, j = int(math.floor(x / T)), int(math.floor(z / T))
            if inb(x, z): SHEET[0][(i, j)]['y'].append([kind, int(round((x - i * T) * 100)), int(round((z - j * T) * 100)), int(round(a))])
        if not PLACED_THINGS: place_standing()
        for key, x, z, rest, head in PLACED_THINGS:
            if key == 'p' and head[0] in (2, 3) and own_box(x, z): continue
            if key == 's' and len(rest) > 4:                                       # (a street-name blade: its words go in the tile's list `sn`, the pole keeps their number)
                if not inb(x, z): continue
                names = SHEET[0][(int(math.floor(x / T)), int(math.floor(z / T)))]['sn']
                if rest[4] not in names: names.append(rest[4])
                rest = rest[:4] + [names.index(rest[4])]
            point(key, x, z, rest, head)
            if SHEET[1] is None: counts[{'s': 'signal poles', 2: 'street lights', 3: 'street lights on utility poles', 4: 'stop signs'}[key if key == 's' else head[0]]] += 1
    LIGHT_SEEDS, PLACED_THINGS, GROUND = [], [], []
    LAMPS = collections.defaultdict(list)                                          # road index → [(side, metres along)]: the map's street lamps, each given to the nearest street on the ground it stands beside
    rid_ri = {r['id']: ri for ri, r in enumerate(roads)}
    for nid, tg in W.ntag.items():
        if tg.get('highway') != 'street_lamp' or nid not in W.xz: continue
        x, z = W.xz[nid]; best = None
        for ax, az, bx, bz, hw, tag in seggrid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            ri = rid_ri.get(tag)
            if ri is None or roads[ri]['bridge']: continue
            dd, t = ST.seg_dist((x, z), (ax, az), (bx, bz))
            if hw - 1.0 <= dd <= hw + 10.0 and (best is None or dd - hw < best[0]): best = (dd - hw, ri, (ax, az), (bx, bz), t)
        if best is None: counts['standing: the map\'s street lamps by no street'] += 1; continue
        _, ri, A_, B_, t = best; r = roads[ri]; k = next(k for k in range(len(r['p']) - 1) if r['p'][k] == A_ and r['p'][k + 1] == B_)
        side = 1 if (B_[0] - A_[0]) * (z - A_[1]) - (B_[1] - A_[1]) * (x - A_[0]) > 0 else -1
        LAMPS[ri].append((side, r['cl'][k] + (r['cl'][k + 1] - r['cl'][k]) * t)); counts['standing: the map\'s street lamps'] += 1
    def own_box(x, z): return ESA_BLOCK[0] < x < ESA_BLOCK[1] and ESA_BLOCK[2] < z < ESA_BLOCK[3]
    def place_standing():
        """the lights, the STOP posts and the signal poles, each from the drawn kerb and tested (standing.py), once: the
        hotel place's sheet takes the world's"""
        G = SD.Ground({k: v for k, v in tiles.items()}, service, built); A = S['audit']; GROUND[:] = [G]
        if os.environ.get('STANDING_DUMP'):
            import pickle; pickle.dump(dict(tiles={k: {q: list(v) for q, v in t.items()} for k, t in tiles.items()}, service=[dict(p=sv['p'], hw=sv['hw']) for sv in service], lights=LIGHT_SEEDS, signs=S['signs'], poles=S['poles']), open(os.environ['STANDING_DUMP'], 'wb'))
        # the utility poles a light may hang on: frontage.py poles_of(W), THE one place they are read from (worker frontage
        # builds the poles and their wires; a branch without it hangs none)
        try: from frontage import poles_of
        except ImportError: poles_of = None
        upoles = [(x, z) for n, x, z, kind, volt, on in poles_of(W) if kind == 'pole' and (volt or 0) < 100000] if poles_of else []
        for key, x, z, rest, head in SD.place(G, LIGHT_SEEDS, S['signs'], S['poles'], A, upoles):
            PLACED_THINGS.append((key, x, z, rest, head))
    lay_streets()
    # Two ways of one deck (the same kind, width and lanes) that go on one from the other (joint_w's pairs) and whose
    # pieces lie in the same tile are written as ONE piece: the page squares a cross-section inside a piece to the points
    # either side of it, so there is no joint left to square — a way of one short segment (I-405 north is cut into a
    # 3.8 m way by the exit to Hawthorne Blvd, 27 m wide) took no point of its own, and a joint squared to a vector of
    # whole decimetres missed its direction by 3°: a wedge 0.6 m wide at its edge
    def merge_pieces():
        where = collections.defaultdict(dict)                                     # tile → index → road id
        for (ij, k, rid) in DECK_PIECES: where[ij][k] = rid
        merged = 0
        for ij, rid_at in where.items():
            F = tiles[ij]['f']; alive = dict(rid_at); ends = {}
            while True:
                byfirst = {}
                for k, rid in alive.items(): byfirst[(F[k][6], F[k][7])] = byfirst.get((F[k][6], F[k][7]), []) + [k]
                done = False
                for a, ra in list(alive.items()):
                    for b in byfirst.get((F[a][-4], F[a][-3]), ()):
                        if b == a or F[a][0] != F[b][0] or (F[a][1] ^ F[b][1]) & ~1 or F[a][2:5] != F[b][2:5] or abs(F[a][-2] - F[b][8]) > 1: continue   # (f[1]: what it is paved with must be one; the map's bridge tag draws nothing: bit 5 of each point does)
                        rb = alive[b]; ea = ends.get(a, (ra, 1)); eb = (rb, 0)
                        if PAIRED.get(ea) != eb: continue
                        fa, fb = F[a][-1], F[b][9]                                  # (the joint's one point: a parapet, hiding, the 3 cm raise where both have it; an abutment, a bridge drawn, no wall where either has; each edge drawn in as the more of the two — the point twice, with its two pieces' normals, was a bow-tie whose half faced down: a hole)
                        fl_ = (fa & fb & 15) | ((fa | fb) & 240) | max((fa >> 8) & 255, (fb >> 8) & 255) << 8 | max((fa >> 16) & 255, (fb >> 16) & 255) << 16
                        # (xsec5: … and the freeway's bits above 23 — merged again since one joint is one row: a paved median's barrier
                        # (31) where both have it; the lanes' edges drawn in (32–39, 40–47) as the more of the two; a tunnel's cover,
                        # a portal (24, 25), the slopes (48, 49), drawn in to a shared line (50) where either has)
                        fl_ |= (fa & fb & (1 << 31)) | max((fa >> 32) & 255, (fb >> 32) & 255) << 32 | max((fa >> 40) & 255, (fb >> 40) & 255) << 40 | ((fa | fb) & (3 << 24 | 3 << 48 | 1 << 50))
                        F[a] = F[a][:-1] + [fl_] + F[b][10:]
                        ends[a] = ends.get(b, (rb, 1)); F[b] = None; del alive[b]; merged += 1; done = True; break
                    if done: break
                if not done: break
            keep_ = [k for k in range(len(F)) if F[k] is not None]; new = {k: n for n, k in enumerate(keep_)}
            tiles[ij]['f'] = [F[k] for k in keep_]
            for n_, (ij2, k, rid) in enumerate(DECK_PIECES):
                if ij2 == ij: DECK_PIECES[n_] = (ij, new.get(k), rid)
        DECK_PIECES[:] = [q for q in DECK_PIECES if q[1] is not None]
        counts['bridges: ways of one deck going on one from another written as one piece'] = merged
    merge_pieces()
    def even_joints():
        """(w45) one deck running on into the next, their drawn edges a few decimetres apart — the one's paving seen on the aerial picture to its end, the other's by the rule —: the wider is drawn in to the other's edge there, as at any join of two widths"""
        E = []
        for ij, t in tiles.items():
            for fi, F in enumerate(t.get('f', ())):
                n = (len(F) - 6) // 4
                if n < 2 or F[0] > 1: continue
                for end, k, a_, b_ in ((0, 0, 0, 1), (1, n - 1, n - 2, n - 1)):
                    ux, uz = F[6 + 4 * b_] - F[6 + 4 * a_], F[7 + 4 * b_] - F[7 + 4 * a_]; l = math.hypot(ux, uz) or 1e-9; E.append((ij[0] * T + F[6 + 4 * k] / 10, ij[1] * T + F[7 + 4 * k] / 10, ux / l, uz / l, F[8 + 4 * k] / 100, ij, fi, end))
        grid = collections.defaultdict(list)
        for q in E: grid[(int(q[0] // 3), int(q[1] // 3))].append(q)
        near = lambda x, z: [q for dx in (-1, 0, 1) for dz in (-1, 0, 1) for q in grid.get((int(x // 3) + dx, int(z // 3) + dz), ())]
        for A_ in E:
            if A_[7] != 1: continue
            N = [q for q in near(A_[0], A_[1]) if q[5:7] != A_[5:7] and math.hypot(q[0] - A_[0], q[1] - A_[1]) < 1.5 and abs(q[4] - A_[4]) < 0.3]
            if len(N) != 1 or N[0][7] != 0 or math.hypot(N[0][0] - A_[0], N[0][1] - A_[1]) > 0.8 or A_[2] * N[0][2] + A_[3] * N[0][3] < 0.9: continue
            B_ = N[0]; Fa, Fb = tiles[A_[5]]['f'][A_[6]], tiles[B_[5]]['f'][B_[6]]; ka, kb = (len(Fa) - 6) // 4 - 1, 0
            for head, sh in ((2, 8), (3, 16)):
                aside = ((B_[0] - A_[0]) * -A_[3] + (B_[1] - A_[1]) * A_[2]) * (10 if head == 2 else -10)       # (31/12/2026: the next one's line may begin a hand to the side of this one's end: I-105's ramp at (688, -1018), 0.2 m)
                ea, eb = Fa[head] - ((Fa[9 + 4 * ka] >> sh) & 255), Fb[head] - ((Fb[9 + 4 * kb] >> sh) & 255) - aside; d = int(round(abs(ea - eb)))
                if not 1 <= d <= 16: continue
                if d > 7:                                                          # (31/12/2026: up to a metre and a half: a shoulder that yields to a freeway beside it at another height — terminal_sides — from the way's first point on, three of them; not where the paving is seen to begin or end there)
                    P_, w_ = (A_, ea) if ea > eb else (B_, eb + aside); s_ = -1 if head == 2 else 1; c_ = (P_[0] - P_[3] * s_ * w_ / 10, P_[1] + P_[2] * s_ * w_ / 10)
                    if any(q[0] == 'LR'[head - 2] and min(math.dist(q[1][0], c_), math.dist(q[1][-1], c_)) < 8.0 for q in XS.EDGES): continue
                F, k0 = (Fa, ka) if ea > eb else (Fb, kb); n = (len(F) - 6) // 4; s = 0.0; Lt = max(6.0, DECK_TAPER * d / 10); ks = range(k0, -1, -1) if k0 else range(n); last = None
                for k in ks:
                    if last is not None: s += math.hypot(F[6 + 4 * k] - F[6 + 4 * last], F[7 + 4 * k] - F[7 + 4 * last]) / 10
                    last = k
                    if s >= Lt: break
                    v = (F[9 + 4 * k] >> sh) & 255; F[9 + 4 * k] += min(255 - v, int(round(d * (1 - s / Lt)))) << sh
                counts['bridges: a step of some decimetres where one deck runs on into the next, evened out'] += 1
    even_joints()
    if SHEET[1] is None:                                                           # (xsec: the terminals' description made whole, then each terminal's gore paved to its nose)
        TERM_WHOLE.clear(); TERM_WHOLE.update(terminals_whole(roads)); carry_terminals(tiles, counts); gore_aprons(tiles, counts)
    lane_rails(tiles, roads, counts)                                               # (xsec3: with the rule on, no rail in a laid lane — before the fill's closing walls: a side whose parapet it takes out gets its fill closed where it is not another's fill; run after them, it left the fill open — whole bake o3, fill_open 1 → 10 places)
    walls_closing_fill(tiles, counts)
    rails_on_outer_edges(tiles, counts, within)
    if SHEET[1] is None: gore_rails(tiles, counts)
    xsec_audit(tiles, roads)
    # The walls are tested where the page draws them. structure() tests a wall's foot (bits 6, 7) and an abutment (bit
    # 4) on its own way's points every 6 m; the piece the page gets has more — a point 2 m from each joint (squaring an
    # end to the joint) and, merged, the joint itself inside a piece — and the page squares each cross-section to the
    # points either side of it in the piece. So a foot can move off what was tested: the fill wall of I-405 by El Segundo
    # Blvd, on the segment to its joint with its bridge, came to stand 0.3 m into the walk at (2306, 736). Once the pieces
    # are final, every wall and abutment is tested again on the cross-section tilework.js draws (its normal from the
    # neighbours either side, its edges drawn in): over paving, there is none, as in structure()
    def walls_as_drawn():
        n_side = n_abut = 0
        for ij, t in tiles.items():
            ox, oz = ij[0] * T, ij[1] * T
            for F in t.get('f', ()):
                n = (len(F) - 6) // 4
                if n < 2: continue
                X = [F[6 + 4 * i] / 10 + ox for i in range(n)]; Z = [F[7 + 4 * i] / 10 + oz for i in range(n)]; H = [F[8 + 4 * i] / 100 for i in range(n)]
                fl = [F[9 + 4 * i] for i in range(n)]
                U = [unit(X[min(n - 1, i + 1)] - X[max(0, i - 1)], Z[min(n - 1, i + 1)] - Z[max(0, i - 1)]) for i in range(n)]
                WL = [F[2] / 10 - ((f >> 8) & 255) / 10 for f in fl]; WR = [F[3] / 10 - ((f >> 16) & 255) / 10 for f in fl]
                def ft(i, o): return X[i] - U[i][1] * o, Z[i] + U[i][0] * o
                new = fl[:]
                for i in range(n - 1):
                    j = i + 1
                    if max(H[i], H[j]) <= WALL_UP or ((fl[i] & 32) and (fl[j] & 32)): continue     # (on the ground, or a bridge's span: no wall)
                    for bit, side in ((64, 1), (128, 2)):
                        if not (((fl[i] & side) and (fl[j] & side)) or fl[i] & (CLOSE_L if side == 1 else CLOSE_R)) or ((fl[i] & bit) and (fl[j] & bit)): continue   # (no edge there nor a wall closing fill (walls), or no wall already)
                        A = ft(i, -WL[i] if bit == 64 else WR[i]); B = ft(j, -WL[j] if bit == 64 else WR[j])
                        if len(ttree.query(SLine([A, B]).buffer(0.3, quad_segs=2), predicate='intersects')) or any(paved(x, z, 0.3) for x, z in (A, B, ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2))):
                            new[i] |= bit; new[j] |= bit; n_side += 1
                            if max(H[i], H[j]) > 0.25 and min(H[i], H[j]) < PIER_UP and len(wtree.query(SLine([A, B]).buffer(0.3, quad_segs=2), predicate='intersects')):   # (the audit, as in structure(): a deck on fill whose edge hangs over a walk)
                                counts['bridges: deck edge on fill over a walk or apron, no wall'] += 1; OVER_WALK.append([round((A[0] + B[0]) / 2, 1), round((A[1] + B[1]) / 2, 1)])
                for i in range(n):
                    if fl[i] & 16 and over_paving(X[i], Z[i], U[i][0], U[i][1], WL[i], WR[i]): new[i] &= ~16; n_abut += 1
                for i in range(n): F[9 + 4 * i] = new[i]
        counts['bridges: walls tested again where the page draws them: segments of wall left out, their foot on paving'] = n_side
        counts['bridges: walls tested again where the page draws them: abutments left out, their foot on paving'] = n_abut
    walls_as_drawn()
    gore_rails(tiles, counts)
    walls_closing_fill(tiles, counts, audit=True)
    edges_audit(tiles, counts, within)
    # (paint, round 7) the paint of entrances, exits and joins of ramps, laid from the terminals' descriptions on the decks
    # as drawn (paint.py): the deck points whose edge line gives way flagged (bits 51–53), each tile's `fp`, the audits
    PAINT_AUDIT.clear(); rid_ = {r['id']: r for r in roads}
    PAINT_AUDIT.update(PT.run(tiles, TERMINALS, counts, ways=W.ways, signs=dict(roads=roads, ntag=W.ntag, paved=paved),
                              hov=[(ij, k) for ij, k, rid in DECK_PIECES if rid in rid_ and PT.carpool_left(rid_[rid]['tg'])]))
    for t in tiles.values(): t.pop('fo', None)                                       # (w28: where one goes in and out of a freeway's carpool lane: a broken line for the double one — freeway.json `openings` —, a tile's `fo`: [deck, its first segment, the one past its last])
    for ij, k, rid in DECK_PIECES:
        q = XS.main_row(rid_[rid]['tg']) if rid in rid_ and k is not None and ij in tiles else None
        if not q or not q.get('openings') or not PT.carpool_left(rid_[rid]['tg']): continue
        F = tiles[ij]['f'][k]; Zs = [F[7 + 4 * i] / 10 + ij[1] * T for i in range((len(F) - 6) // 4)]; way_ = 'S' if Zs[-1] > Zs[0] else 'N'
        on = [any(w_ == way_ and a <= (u_ + v_) / 2 <= b for w_, a, b in q['openings']) for u_, v_ in zip(Zs, Zs[1:])]; i = 0
        while i < len(on):
            j = i
            while j < len(on) and on[j]: j += 1
            if j > i: tiles[ij].setdefault('fo', []).extend([k, i, j]); counts['carpool lanes: m where one goes in and out'] += sum(math.hypot(F[10 + 4 * m] - F[6 + 4 * m], F[11 + 4 * m] - F[7 + 4 * m]) / 10 for m in range(i, j))
            i = max(j, i + 1)
    # (w41) the line beside a lane that joins or leaves: none where an exit's lane opens (the freeway's edge line goes out with the lane), a dotted one, 3 ft in every 15, over the first
    # 90 m past an entrance's painted nose (both in the aerial picture): a tile's `fd`: [deck, its first segment, the one after its last, which line, 0 none · 1 dotted, …]
    for t in tiles.values(): t.pop('fd', None)
    begins = collections.defaultdict(list); dots = {}
    for r in roads:
        if r['cls'] == 'motorway': begins[r['nd'][0]].append(r)
    for (n, _), xz_ in W.abreast.items():
        q, d_ = next((q for q in begins[n] if any(k_['laid'].get(1) and k_['nd'][-1] == n for k_ in roads if k_['cls'] != 'motorway')), None), 0.0
        while q is not None and d_ < 90.0 and q['id'] not in dots:
            dots[q['id']] = 90.0 - d_; d_ += q['cl'][-1]; nx = begins[q['nd'][-1]]; q = nx[0] if len(nx) == 1 and nx[0]['lanes'] == q['lanes'] else None
    for ij, k, rid in DECK_PIECES:
        r = rid_.get(rid)
        if r is None or k is None or ij not in tiles or r['cls'] != 'motorway' or not (r['tg'].get('opens') or rid in dots): continue
        F = tiles[ij]['f'][k]; m = (len(F) - 6) // 4; s_ = F[5] / 10; j = m - 1
        if rid in dots:
            j = 0
            while j < m - 1 and s_ < dots[rid]: s_ += math.hypot(F[10 + 4 * j] - F[6 + 4 * j], F[11 + 4 * j] - F[7 + 4 * j]) / 10; j += 1
        if j > 0: tiles[ij].setdefault('fd', []).extend([k, 0, j, F[4] - 1, 1 if rid in dots else 0]); counts['freeways: pieces with a dotted line, or none, beside a lane that joins or leaves'] += 1
    for run in OPPOSITE:                                                            # (w25: opposite_sides' yellow lines, 15 cm wide)
        for (ax, az, ah, an), (bx, bz, bh, bn) in zip(run, run[1:]):
            q = [(ax - an[0] * 0.075, az - an[1] * 0.075, ah), (ax + an[0] * 0.075, az + an[1] * 0.075, ah), (bx + bn[0] * 0.075, bz + bn[1] * 0.075, bh), (bx - bn[0] * 0.075, bz - bn[1] * 0.075, bh)]
            for tri in ((0, 1, 2), (0, 2, 3)):
                a, b, c = (q[i] for i in tri)
                if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0: b, c = c, b
                ij = (int((a[0] + b[0] + c[0]) / 3 // T), int((a[1] + b[1] + c[1]) / 3 // T))
                if ij not in tiles: continue
                fp = tiles[ij].setdefault('fp', []); row = next((v for v in fp if v[0] == 1), None)
                if row is None: row = [1]; fp.append(row)
                for x, z, h in (a, b, c): row += [int(round((x - ij[0] * T) * 100)), int(round((z - ij[1] * T) * 100)), int(round(h * 100))]
    # (w43) where a ramp's paving is far wider than its lane its edge lines run along the paving's edges (`stripes`), not beside the lane: the page paints none there (a point's bits 51, 52)
    for ij, k, rid in DECK_PIECES:
        w_ = re.split('[~#@]', str(rid))[0]
        if k is None or ij not in tiles or not any(w_ in q[3] and q[5] < 90 for q in XS.EDGES): continue
        F = tiles[ij]['f'][k]; m = (len(F) - 6) // 4; P = [(ij[0] * T + F[6 + 4 * a] / 10, ij[1] * T + F[7 + 4 * a] / 10) for a in range(m)]; N_ = normals(P); t_ = rid_[rid]['xs']['tw'] / 2
        for a in range(m):
            for sd, sg, no_ in (('L', -1, 51), ('R', 1, 52)):
                e_ = XS.edge_seen(P[a][0] + sg * N_[a][0] * t_, P[a][1] + sg * N_[a][1] * t_, sg * N_[a][0], sg * N_[a][1], sd, w_)
                if e_ and e_[2] and not F[9 + 4 * a] >> no_ & 1: F[9 + 4 * a] |= 1 << no_; counts['decks: points whose edge line runs along the paving\'s edge'] += 1
    # (w43) white lines painted on a deck where they were seen (freeway.json `stripes`): across a shoulder too wide to be one, along a lane kept apart; laid on it 2 m at a time
    for row in XS.DATA.get('stripes', {}).get('rows', ()):
        near_r = [r for r in roads if r.get('xs') and r.get('hp') and any(abs(x - row['at'][0]) < 160 and abs(z - row['at'][1]) < 160 for x, z in r['p'])]
        def height_on(x, z):
            best = None
            for r in near_r:
                for k, (a, b) in enumerate(zip(r['p'], r['p'][1:])):
                    d, t = ST.seg_dist((x, z), a, b)
                    if d < 18.0 and (best is None or d - r['xs']['tw'] / 2 < best[0]): best = (d - r['xs']['tw'] / 2, HT.height(r['hp'], r['cl'][k] + (r['cl'][k + 1] - r['cl'][k]) * t))
            return best[1] if best else None
        for L_ in row['lines']:
            P = resample([(L_[k], L_[k + 1]) for k in range(0, len(L_), 2)], 2.0); N_ = normals(P); H_ = [height_on(*p) for p in P]
            if None in H_: counts['painted on a deck: lines with no deck under them (left out)'] += 1; continue
            counts['painted on a deck: lines as seen'] += 1; w_ = row['w'] / 2
            for k in range(len(P) - 1):
                q = [(P[k][0] - N_[k][0] * w_, P[k][1] - N_[k][1] * w_, H_[k]), (P[k][0] + N_[k][0] * w_, P[k][1] + N_[k][1] * w_, H_[k]), (P[k + 1][0] + N_[k + 1][0] * w_, P[k + 1][1] + N_[k + 1][1] * w_, H_[k + 1]), (P[k + 1][0] - N_[k + 1][0] * w_, P[k + 1][1] - N_[k + 1][1] * w_, H_[k + 1])]
                for tri in ((0, 1, 2), (0, 2, 3)):
                    a, b, c = (q[i] for i in tri)
                    if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0: b, c = c, b
                    ij = (int((a[0] + b[0] + c[0]) / 3 // T), int((a[1] + b[1] + c[1]) / 3 // T))
                    if ij not in tiles: continue
                    fp = tiles[ij].setdefault('fp', []); col_ = 1 if row.get('yellow') else 0; rw = next((v for v in fp if v[0] == col_), None)
                    if rw is None: rw = [col_]; fp.append(rw)
                    for x, z, h in (a, b, c): rw += [int(round((x - ij[0] * T) * 100)), int(round((z - ij[1] * T) * 100)), int(round(h * 100))]
    # … and once more for the hotel place's own page: the same streets, cut to that place's ground (ESA_GROUND), with
    # nothing but streets in them. So its page draws its streets from these tiles too, and the one set of rules holds
    # whether the place is seen from a car in the world or on foot from its own page.
    keep = counts.copy(); place = collections.defaultdict(lambda: collections.defaultdict(list)); SHEET[:] = [place, ESA_GROUND]
    lay_streets()
    SHEET[:] = [tiles, None]; counts.clear(); counts.update(keep)
    place = {ij: {k: v for k, v in t.items() if k in 'kocmypsw'} for ij, t in place.items()}
    counts['corners'] = S['audit']['corners']
    def bed(x, z, deg):
        """does a lot's car stand on a planted bed (a median's, an island's): then the stall is not there"""
        on = S['on_bed'](x, z, deg) > 0.3
        if on: S['audit']['lot cars kept off a planted bed'] += 1
        return on
    if SHEET[1] is None:
        for court, sf in DRIVE_COURTS:                                                 # (run 8b, sides) a court a drives row saw paved: an area of its surface (tiles `a` kind 5, under the ways)
            if sf in ('brick pavers', 'red pavers', 'concrete'): area('a', [{'brick pavers': 5, 'red pavers': 6, 'concrete': 2}[sf]], [tuple(q) for q in court]); counts['courts paved as a row says'] += 1   # (run 9: concrete courts, tiles `a` kind 2)   # (run 9: red brick pavers, tiles `a` kind 6)
    for sv in service:
        if sv['esa']: continue
        pv = DRIVE_SURFACE.get(str(sv['id'])) or next((sf for (bx0, bx1, bz0, bz1), sf in DRIVE_PAVE_BOX if all(bx0 <= x_ <= bx1 and bz0 <= z_ <= bz1 for x_, z_ in sv['p'])), None)
        lines('r', [int(round(sv['hw'] * 10)), 3 if pv == 'brick pavers' else 4 if pv == 'red pavers' else 5 if pv == 'concrete' else 1], rdp(sv['p'], 0.3)); counts['service'] += 1; counts['drives paved as a row says'] += 1 if pv else 0
        if sv['kind'] != 'parking_aisle' or sv['id'] in SITE_AISLES: continue
        # stalls on both sides of a lot's aisle, nose in; a little over half of them taken (a working morning)
        p = sv['p']; cl = lens(p)
        for side in (-1, 1):
            d = 4.0 + (h32('lot', sv['id'], side) % 20) / 10.0; his = []
            for sx, sz in [r_['stall'] for r_ in LOTS.values() if r_['aisle'] == sv['id']]:   # (w26: a stall lots.json names is one of the row's, wherever the aisle's end lies since: the row is laid from it — and it is left empty)
                (_, t_), k_ = min((ST.seg_dist((sx, sz), p[q], p[q + 1]), q) for q in range(len(p) - 1)); f = unit(p[k_ + 1][0] - p[k_][0], p[k_ + 1][1] - p[k_][1]); s_ = cl[k_] + (cl[k_ + 1] - cl[k_]) * t_; (x, z), _ = at(p, cl, s_)
                if ((sx - x) * right(f)[0] + (sz - z) * right(f)[1]) * side > 0: d = 4.0 + (s_ - 4.0) % 2.75; his.append((sx, sz))
            run = []                                                               # (round 7: a run of stalls side by side on a straight piece of the aisle — written once, `sl`)
            def flush_stalls():
                if len(run) >= 2:
                    (x0, z0), (x1, z1), (lx, lz) = run[0][0], run[-1][0], run[0][1]; n_ = len(run)
                    i_, j_ = int(math.floor(x0 / T)), int(math.floor(z0 / T))
                    if inb(x0, z0): SHEET[0][(i_, j_)]['sl'].append([int(round((x0 - i_ * T) * 100)), int(round((z0 - j_ * T) * 100)), int(round((x1 - x0) / (n_ - 1) * 100)), int(round((z1 - z0) / (n_ - 1) * 100)), int(round(lx * 100)), int(round(lz * 100)), n_])
                run.clear()
            while d < cl[-1] - 4.0:
                (x, z), i = at(p, cl, d); f = unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]); rt = right(f); off = sv['hw'] + 2.55
                cx, cz = x + rt[0] * side * off, z + rt[1] * side * off; fx, fz = x + rt[0] * side * (off + 2.2), z + rt[1] * side * (off + 2.2)
                hh = h32('car', round(cx * 2), round(cz * 2))
                k = side if (hh >> 8) % 4 else -side                                        # mostly nose in to the kerb, away from the aisle
                stall = min(ST.seg_dist((cx, cz), a_, b_)[0] for a_, b_ in zip(p, p[1:])) > off - 0.45 and not paved(cx, cz, 2.2, sv['id']) and not paved(fx, fz, 0.4, sv['id']) and not built(cx, cz) and not built(fx, fz) and not any(by_street(cx + rt[0] * side * e_, cz + rt[1] * side * e_) for e_ in (-2.4, 0.0, 2.6)) \
                    and all(under_deck(cx + rt[0] * side * e_, cz + rt[1] * side * e_, 2.2, None) is None for e_ in (-2.4, 0.0, 2.6))   # (E: … nor over a street's walk: where a lot's lane comes in from it; w27: nor in a freeway's fill, nor under a deck too low for a car)
                if stall and not S['on_bed'](cx, cz, math.degrees(math.atan2(rt[1], rt[0]))) > 0.3:   # (round 7, frontage: the stall's lines painted on the aisle's side — 5.25 m from the aisle's edge, white 4 in; a run's lines one record)
                    base = (lambda e: (x + f[0] * e + rt[0] * side * (sv['hw'] + 0.15), z + f[1] * e + rt[1] * side * (sv['hw'] + 0.15)))
                    ln_ = (rt[0] * side * 5.25, rt[1] * side * 5.25)
                    b0, b1 = base(-1.375), base(1.375)
                    if run and (math.hypot(b0[0] - run[-1][0][0], b0[1] - run[-1][0][1]) > 0.05 or abs(ln_[0] - run[-1][1][0]) + abs(ln_[1] - run[-1][1][1]) > 0.05
                                or (len(run) >= 2 and math.hypot(b1[0] - run[-1][0][0] - (run[1][0][0] - run[0][0][0]), b1[1] - run[-1][0][1] - (run[1][0][1] - run[0][0][1])) > 0.05)): flush_stalls()   # (a run is straight, its stalls side by side)
                    if not run: run.append((b0, ln_))
                    run.append((b1, ln_))
                    counts['frontage: lot stalls painted'] += 1
                else: flush_stalls()
                if hh % 100 < 58 and stall and not any(math.hypot(cx - v_[0], cz - v_[1]) < 2.0 for v_ in his) and not bed(cx, cz, math.degrees(math.atan2(rt[1], rt[0]))) \
                        and clear(cx, cz, math.degrees(math.atan2(rt[1], rt[0])), None, 0):
                    point('p', cx, cz, [int(round(math.degrees(math.atan2(rt[1] * k, rt[0] * k)))), (hh >> 12) % 10], [5]); counts['parked cars'] += 1
                d += 2.75
            flush_stalls()
    S['audit']['parked cars on a crossing or another street\'s roadway'] = sum(1 for x, z, deg, own, lay in PLACED if not S['car_clear'](x, z, deg, own, lay))
    bed_cars = [(round(x, 1), round(z, 1)) for x, z, deg, own, lay in PLACED if lay == 0 and S['on_bed'](x, z, deg) > 0.3]   # (median: a lot in the middle is that lot)
    S['audit']['parked cars standing on a planted bed'] = len(bed_cars)
    if os.environ.get('STREETS_WHERE') and bed_cars:                               # (… and where, for whoever looks: <file>.cars.json)
        json.dump(bed_cars, open(os.environ['STREETS_WHERE'] + '.cars.json', 'w'))

    # ── buildings, lots, greens, the railway ──
    # (round 7: a building's kind and its facts are frontage.py's — FR.Frontage reads the map's facts into one row each,
    # settles its kind from what it IS, never its size alone; bkind below is the rule before, kept only for the audit's
    # "before" column)
    FRT = FR.Frontage(W); FRONTAGE[0] = FRT
    def bkind(tg, h, area):
        b = tg.get('building', 'yes'); nm = tg.get('name', '')
        if b in ('roof', 'carport', 'canopy') or tg.get('amenity') == 'fuel': return 8
        if b in ('parking', 'garage', 'garages') or tg.get('parking') == 'multi-storey' or tg.get('amenity') == 'parking': return 6 if area > 500 else 4
        if b in ('house', 'detached', 'residential', 'semidetached_house', 'bungalow', 'terrace', 'shed', 'hut'): return 0
        if b in ('apartments', 'dormitory'): return 1 if h >= 7 or area > 320 else 0
        if b == 'hotel' or tg.get('tourism') == 'hotel': return 7
        if b in ('industrial', 'warehouse', 'manufacture', 'hangar'): return 4
        if b in ('retail', 'supermarket', 'kiosk') or tg.get('shop') or tg.get('amenity') in ('restaurant', 'fast_food', 'cafe', 'bank', 'pharmacy'): return 5
        if b in ('office', 'commercial') or 'DIRECTV' in nm: return 2 if h >= 22 else 3
        if h >= 22: return 2
        if area < 330 and h < 9.5: return 0
        if area > 1800: return 4 if h32('k', tg.get('name', ''), int(area)) % 3 else 3
        return 3
    def add_building(wid, tg, nd):
        p = W.pts(nd)
        if W.esa(nd):                                                             # (B2) a building of the hotel place's box is that place's (town.js, a plain block) — but one with a SEEN row is the tiles', from its row, and the place leaves out the ids listed (streets.js HELD): one source, never drawn twice
            if not SIDES_ON or str(wid) not in SIDES.get('buildings', {}): return
            HELD_IN_BOX.add(str(wid))
        if len(p) < 4 or not near(p) or tg.get('location') == 'underground' or tg.get('building') in ('no',) or wid in SITE_WAYS: return
        if wid in CARPORTS:                                                        # the strip on the alley is the site's (its carport, the floor over it)
            X, q = CARPORTS[wid], p[:-1] if p[0] == p[-1] else p; out = []
            for a, b in zip(q, q[1:] + q[:1]):
                if a[0] <= X: out.append(a)
                if (a[0] <= X) != (b[0] <= X): t = (X - a[0]) / (b[0] - a[0]); out.append((X, a[1] + (b[1] - a[1]) * t))
            if len(out) < 3: return
            p = out + out[:1]
        sd = tg.get('start_date', '')
        if sd[:4].isdigit() and int(sd[:4]) > 2022: return
        rg = ring(p, 0.35)
        if not rg: return
        q, ar = rg
        hv = tg.get('height', '').replace(' m', ''); hsrc = 'map'
        try: h = float(hv)
        except ValueError:
            lv = tg.get('building:levels', '')
            if lv.replace('.', '').isdigit() and float(lv) > 0: h = float(lv) * 3.3; hsrc = 'guess: its storeys × 3.3 m'
            else: h = (H_DEFAULT.get(tg.get('building')) or next(v for a_, v in H_BY_AREA if ar < a_)) * (0.9 + (h32('h', wid) % 30) / 100.0); hsrc = 'guess: its kind\'s height (H_DEFAULT, H_BY_AREA)'
        h = max(2.4, min(h, 300.0))
        prow = SIDES.get('buildings', {}).get(str(wid)) if SIDES_ON else None
        if prow and prow.get('pieces'):                                            # (run 4, sides) a row that cuts its building into pieces along the street (x or z from–to), each with its own storeys, roof …: one building row, several bodies — the rest keeps the map's id and the row's own values
            g0 = SPolygon(q).buffer(0); rest, out = g0, []
            base_row = {k_: v_ for k_, v_ in prow.items() if k_ != 'pieces'}
            for k_, pc in enumerate(prow['pieces']):
                cut_ = sbox(pc['x'][0], -1e7, pc['x'][1], 1e7) if 'x' in pc else sbox(-1e7, pc['z'][0], 1e7, pc['z'][1])
                out.append(('%s#%d' % (wid, k_ + 1), g0.intersection(cut_), dict(base_row, **{k2: v2 for k2, v2 in pc.items() if k2 not in ('x', 'z')})))
                rest = rest.difference(cut_)
            for pid, part, row_ in [(wid, rest, base_row)] + out:
                for pp in (list(part.geoms) if hasattr(part, 'geoms') else [part]):
                    if pp.is_empty or pp.geom_type != 'Polygon' or pp.area < 6: continue
                    rg_ = ring(list(pp.exterior.coords), 0.05)
                    if not rg_: continue
                    r = FRT.add(pid, tg, rg_[0], h, hsrc, rg_[1]); r['before'] = bkind(tg, h, rg_[1]); r['seen_row'] = row_
                    if pid != wid: counts['buildings: pieces a row cuts'] += 1
            return
        r = FRT.add(wid, tg, q, h, hsrc, ar); r['before'] = bkind(tg, h, ar)
    for wid, (tg, nd) in sorted(W.ways.items()):
        if 'building' in tg: add_building(wid, tg, nd); continue
        if 'highway' in tg: continue
        if tg.get('railway') == 'light_rail' and tg.get('bridge') and not W.esa(nd):
            p = W.pts(nd)
            if len(p) > 1 and near(p):                                             # (at the heights the system gives its track — a line of the tiles has one height: drawn in pieces of at most 10 m, each at its middle's height)
                tp = HT.RAILS.get(wid); full = lens(p); q = rdp(p, 0.15)
                hq = (lambda d, tp=tp, full=full, ql=lens(q): HT.height(tp, d * full[-1] / max(1e-9, ql[-1]))) if tp else (lambda d: 9.0)
                qp = resample(q, 10.0); qc = lens(qp)
                for k in range(len(qp) - 1): lines('e', [0, int(round(hq((qc[k] + qc[k + 1]) / 2) * 10)), 20], [qp[k], qp[k + 1]])
                piers(q, hq, 0, 28.0, h32('pier', wid)); counts['rail bridges'] += 1; counts['rail bridges: pieces drawn at the system\'s heights'] += len(qp) - 1
            continue
        if tg.get('aeroway') in ('runway', 'taxiway') and tg.get('area') != 'yes':
            p = W.pts(nd)
            if len(p) > 1 and near(p): lines('r', [300 if tg['aeroway'] == 'runway' else 120, 2], rdp(p, 0.5))
            continue
        if len(nd) < 4 or nd[0] != nd[-1] or W.esa(nd): continue
        kind = None
        if tg.get('amenity') == 'parking' and tg.get('parking') not in ('multi-storey', 'underground', 'rooftop'): kind = 0
        elif tg.get('landuse') in ('grass', 'meadow', 'recreation_ground', 'village_green', 'cemetery') or tg.get('leisure') in ('park', 'pitch', 'garden', 'golf_course', 'dog_park') or tg.get('natural') in ('scrub', 'grassland', 'wood'): kind = 1
        elif tg.get('aeroway') == 'apron' or (tg.get('highway') == 'pedestrian'): kind = 2
        elif tg.get('landuse') in ('construction', 'brownfield', 'railway'): kind = 3
        elif tg.get('natural') == 'water' or tg.get('leisure') == 'swimming_pool': kind = 4
        if kind is None and tg.get('landuse') in ('industrial', 'commercial', 'retail', 'residential', 'military'):
            p = W.pts(nd); rg = ring(p, 1.5) if near(p) else None
            if rg and len(rg[0]) <= 400: big_area('u', [1 if tg['landuse'] == 'residential' else 0], rg[0]); counts['land use'] += 1
            continue
        if kind is None: continue
        p = W.pts(nd)
        if not near(p): continue
        rg = ring(p, 0.8 if kind != 4 else 0.3)
        if rg and len(rg[0]) <= 220:
            (big_area if rg[1] > 20000 else area)('a', [kind], rg[0]); counts['areas'] += 1
            if kind == 1 and rg[1] > 150:                                          # a few trees on a green, where its own outline allows
                q = rg[0]; xs = [v[0] for v in q]; zs = [v[1] for v in q]; n = min(30, int(rg[1] / 420))
                for k in range(n * 3):
                    hh = h32('g', wid, k); x = min(xs) + (hh % 1000) / 1000 * (max(xs) - min(xs)); z = min(zs) + ((hh >> 10) % 1000) / 1000 * (max(zs) - min(zs))
                    ins = False
                    for a in range(len(q)):
                        (x0, z0), (x1, z1) = q[a], q[(a + 1) % len(q)]
                        if (z0 > z) != (z1 > z) and x < x0 + (z - z0) / (z1 - z0) * (x1 - x0): ins = not ins
                    if ins and n > 0 and not looked_at(x, z): kd = (1, 0, 1, 2)[(hh >> 20) % 4]; point('p', x, z, [kd, tree_size(kd, hh)], [0]); n -= 1
    for rid, (tg, mem) in W.rels.items():
        if len(mem) == 1 and mem[0] in W.ways: add_building('r' + rid, tg, W.ways[mem[0]][1])
    FRT.settle()                                                                   # (B: the kinds, once every building is read — a kind may come from its neighbours)
    FRT.split()                                                                    # (31/12/2026: a building of several heights becomes several bodies, as the laser survey has it)
    for r in FRT.rows:
        eave, bx = FRT.tile_row(r); q = r['q']
        area('b', [int(round(eave * 10)), r['kind']], q); counts['buildings'] += 1
        cx = sum(v[0] for v in q) / len(q); cz = sum(v[1] for v in q) / len(q)
        if inb(cx, cz): SHEET[0][(int(math.floor(cx / T)), int(math.floor(cz / T)))]['bx'].append(bx)   # (bx: beside b, one for one — frontage.py tile_row)
    for n, tg in W.ntag.items():
        if tg.get('natural') == 'tree' and n in W.xz:
            x, z = W.xz[n]
            if not (ESA_BOX[0] < x < ESA_BOX[1] and ESA_BOX[2] < z < ESA_BOX[3]):
                hh = h32('n', round(x / 90), round(z / 90)); kd = (1, 0, 1, 2)[hh % 4]                                   # (trees the map has one by one: of a kind with their neighbours)
                if FR.is_palm(tg): point('p', x, z, [0, int((12 + h32('t', round(x), round(z)) % 80 / 10.0) * 10)], [1]); counts['frontage: trees the map says are palms, planted palms'] += 1   # (round 7: the map's genus / leaf type)
                else: point('p', x, z, [kd, tree_size(kd, h32('t', round(x), round(z)))], [0])
    for wid, (tg, nd) in W.ways.items():                                           # (round 7: a row of trees the map draws as a line — palms where it says so)
        if tg.get('natural') != 'tree_row' or W.esa(nd): continue
        P = W.pts(nd)
        if len(P) < 2 or not near(P): continue
        for k, (x, z) in enumerate(resample(P, 8.0)):
            if FR.is_palm(tg): point('p', x, z, [0, int((12 + h32('tr', wid, k) % 80 / 10.0) * 10)], [1])
            else: kd = (1, 0, 1, 2)[h32('tr', wid) % 4]; point('p', x, z, [kd, tree_size(kd, h32('tr', wid, k))], [0])
            counts['frontage: trees of tree rows'] += 1
    # the trees and palms, every rule's (along a street, in a median, on a green, the map's own), tested as the lights are
    # (standing.py settle: the audit's test; moved away from the roadway up to 2 m, else not planted) — in both sheets alike
    G = GROUND[0]; moved = {}
    for sheet in (tiles, place):
        for (i, j), t in sheet.items():
            if not t.get('p'): continue
            keep_ = []
            for q in t['p']:
                if q[0] in (0, 1):
                    x, z = q[1] / 10 + i * T, q[2] / 10 + j * T; key = (round(x, 1), round(z, 1))
                    if key not in moved: moved[key] = SD.settle(G, SD.KIND[q[0]][0], x, z, SD.KIND[q[0]][1], (q[4] / 10) or SD.KIND[q[0]][2])
                    got = moved[key]
                    if got is None:
                        if sheet is tiles: counts['standing: trees and palms not planted (no legal place within 2 m)'] += 1
                        continue
                    if got[2]:
                        q = list(q); q[1], q[2] = int(round((got[0] - i * T) * 10)), int(round((got[1] - j * T) * 10))
                        if sheet is tiles: counts['standing: trees and palms moved off a roadway\'s edge'] += 1
                keep_.append(q)
            t['p'] = keep_
    return tiles, roads, service, counts, S, place

# ── a route: the lane a car keeps, and the path it drives along it ─────────────────────────────────────────────────────────
def meta_v(q):
    """(xsec) a leg's speed, m/s: its first way's"""
    sg = q.get('segs') or []; return sg[0]['rec'].get('v', 15.0) if sg and sg[0].get('kind') == 'r' else 10.0

JOINT_MOST = 4.5                                                                   # m: over more than one lane from a piece straight to the next, on the spot (at a crossing), counts double: he goes straight on and changes lanes further on (Torrance Blvd at Village Lane: two lanes over the crossing, 7.3 m)
def lane_plan(los, Ls, before, after, change=100.0, near_cost=None, sooner=False):
    """Which lane a car keeps on each piece of a street (the pieces differ in their lanes): [(the lane it comes into the
    piece in, the lane it leaves it in)], a lane being its metres to the right of the centre line. Of all plans the one
    that moves the car sideways least, given that it ends in the lane its next turn is made from (the left one for a
    left turn, the right one for a right), that a lane is changed within a piece only where the piece is `change` long
    (100 m on a street; on a freeway's ramps, cut into short pieces where others join and leave, 40 m), and
    that a turn is finished in the near lane (the kerb's after a right turn — that counts for more — the middle's after
    a left) where that lane goes on for 60 m (where a ramp has joined, side by side, `near_cost` a metre: it comes in in
    its own lane, not across the gore).   los: each piece's lanes · Ls: its length · before, after: the turns (±1, 0)"""
    best = {}                                                                      # the lane a plan leaves the piece in → (what it costs, the plan)
    for j, lo in enumerate(los):
        nxt = {}
        for e in lo:
            if j == 0:
                near = lo[-1] if before > 0 else lo[0] if before < 0 else None
                c, pl = ((near_cost or (1.2 if before > 0 else 0.3)) * abs(e - near) if near is not None and (Ls[0] >= 60 or near_cost) else 0.0), []
            else: c, pl = min(((c + abs(x - e) * (1.0 + (0.02 * j if sooner else 0.0)) + max(0.0, abs(x - e) - JOINT_MOST), pl) for x, (c, pl) in best.items()), key=lambda t: t[0])   # (B1, `sooner`: before a turn from a bay the map cuts up, of two plans alike the one that moves over sooner; B3, JOINT_MOST)
            for x in lo:
                if x != e and Ls[j] < change: continue
                cc = c + (abs(x - e) + 0.5 if x != e else 0.0)
                if x not in nxt or cc < nxt[x][0]: nxt[x] = (cc, pl + [(e, x)])
        best = nxt
    want = los[-1][0] if after < 0 else los[-1][-1] if after > 0 else None
    return best[want][1] if want in best else min(best.values(), key=lambda t: t[0])[1]

ACCEL_FULL, ACCEL_TAPER = 130.0, 213.0                                            # m: the lane to join on at its full width, then its taper (50:1 for 3.66 m, HDM 504.2(3), and the 30 m before it in which no car goes over into it: xsec.usable) (the first GUESSED)
BESIDE = 150.0                                                                      # m: so far before its point an entrance's lane runs beside the freeway's (xsec.py: the side-by-side stretch, and the blend before it)
LANE_END_SHORT = 200.0                                                             # m: a lane that ends with a way shorter than this ends past it, over its taper
def accel_lanes(W):
    """(B3) A ramp that joins a freeway where the map gives the freeway no lane more beyond the point: its lane does not end at the point — it
    did, at a concrete wall across it (Crenshaw Blvd onto I-405 south) —, it runs on beside the freeway's as a lane to join on and tapers off (HDM
    504.2, the entrance's parallel lane and its 50:1 taper). The freeway's way beyond is cut there and its first piece has the lane
    → {piece: (the way's id, from d, to d)} — or a list of such, for a way made of several"""
    ins, outs, ramp = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list); out = {}
    for wid, (tg, nd) in W.ways.items():
        if tg.get('oneway') != 'yes' or not (tg.get('lanes') or '').isdigit() or len(nd) < 2: continue
        if tg.get('highway') == 'motorway' and tg.get('ref'): outs[nd[0]].append(wid); ins[nd[-1]].append(wid)
        elif tg.get('highway') == 'motorway_link': ramp[nd[-1]].append(wid)
    for n in sorted(ramp, key=str):
        if len(ins[n]) != 1 or len(outs[n]) != 1 or len(ramp[n]) != 1: continue
        a, b, r = ins[n][0], outs[n][0], ramp[n][0]; (ta, na), (tb, nb), (tr, nr) = W.ways[a], W.ways[b], W.ways[r]
        if int(tb['lanes']) > int(ta['lanes']): continue
        nd = [q for q in nb if q in W.xz]; p = [W.xz[q] for q in nd]; pr = [W.xz[q] for q in nr if q in W.xz]; pa = [W.xz[q] for q in na if q in W.xz]
        if len(p) < 2 or len(pr) < 2 or len(pa) < 2 or (nd[0], nd[-1]) != (nb[0], nb[-1]): continue
        u = unit(p[1][0] - p[0][0], p[1][1] - p[0][1]); clr = lens(pr); q_ = at(pr, clr, max(0.0, clr[-1] - 30.0))[0]
        if (q_[0] - p[0][0]) * -u[1] + (q_[1] - p[0][1]) * u[0] <= 0: continue          # (it joins from the left: a freeway's own branch, not an entrance)
        cl = lens(p); seen_ = XS.DATA.get('accel', {}).get(b); s = sum(seen_) if seen_ else ACCEL_FULL + ACCEL_TAPER
        if cl[-1] < 150.0: continue
        tg2 = dict(tb, lanes=str(int(tb['lanes']) + 1), accel='yes'); tg2.pop('turn:lanes', None)   # (accel: xsec.py's word for it)
        last_ = b + ('~0' if cl[-1] < s + 40.0 else '~1'); ins[nd[-1]] = [last_ if q == b else q for q in ins[nd[-1]]]   # (the next entrance's way before it is this one's last piece)
        if last_.endswith('~0'): del W.ways[b]; W.ways[last_] = (tg2, nd); out[last_] = (b, 0.0, cl[-1]); continue
        k = max(i for i in range(len(p)) if cl[i] <= s); m = '%s~j' % b; (x, z), _ = at(p, cl, s); W.xz[m] = (x, z); W.nodes[m] = (LAT0 - z / KZ, LON0 + x / KX)
        del W.ways[b]; W.ways[b + '~0'] = (tg2, nd[:k + 1] + [m]); W.ways[b + '~1'] = (tb, [m] + nd[k + 1:]); out[b + '~0'] = (b, 0.0, s); out[b + '~1'] = (b, s, cl[-1])
    # (w25) … and where a lane ends and the way that has it is short — past an entrance the map gives the lane 12 to 134 m more
    # (28 m on I-405 north past Inglewood Ave) —: it closed over 20 m, its white edge line bent across it. In the aerial picture
    # its asphalt runs on some 150 to 240 m past the map's point, narrowing (the 50:1 taper of HDM 504.2): the lane goes on into
    # the way or ways after it for that taper, one way made of them ([(the way's id, from d, to d), …])
    n_lanes = lambda w: int(W.ways[w][0]['lanes']) if (W.ways[w][0].get('lanes') or '').isdigit() else 0; meets, joins = collections.Counter(), collections.Counter(); outs = collections.defaultdict(list)
    length = lambda w: lens([W.xz[q] for q in W.ways[w][1] if q in W.xz])[-1]
    for wid, (tg, nd) in W.ways.items():
        if len(nd) < 2: continue
        if tg.get('highway') == 'motorway' and tg.get('oneway') == 'yes': outs[nd[0]].append(wid)
        elif tg.get('highway') == 'motorway_link': meets[nd[0]] += 1; meets[nd[-1]] += 1; joins[nd[-1]] += 1
    for b in sorted(w for w, (tg, nd) in W.ways.items() if tg.get('highway') == 'motorway' and tg.get('oneway') == 'yes' and tg.get('ref') and not tg.get('accel') and len(nd) > 1):
        if b not in W.ways or os.environ.get('LANE_ENDS') == '0': continue                                                # (made part of such a way itself)
        tb, nb = W.ways[b]; nx = outs[nb[-1]]
        if len(nx) != 1 or meets[nb[-1]] or n_lanes(b) < 2 or n_lanes(nx[0]) != n_lanes(b) - 1 or length(b) >= LANE_END_SHORT or (tb.get('turn:lanes') or '').startswith('merge_to_right'): continue
        chain, D, c, e = [], 0.0, nx[0], nb[-1]
        while c is not None and '~' not in c and n_lanes(c) == n_lanes(b) - 1 and not W.ways[c][0].get('accel') and D < ACCEL_TAPER + BESIDE:
            chain.append(c); D += length(c); e = W.ways[c][1][-1]; nx = outs[e]; c = nx[0] if len(nx) == 1 and not meets[e] else None
        S = min(ACCEL_TAPER, D - (BESIDE if joins[e] else 25.0))                    # (25 m short of the next thing that happens on the road, and never a scrap of a way left; done where the next entrance's lane comes to run beside)
        if S < 45.0: continue
        tc = W.ways[chain[0]][0]; t2 = dict(tc, lanes=str(n_lanes(b)), accel='end'); t2.pop('turn:lanes', None); nodes, parts, at_d = [], [], 0.0
        for c in chain:
            tg, nc = W.ways[c]; nd = [q for q in nc if q in W.xz]; p = [W.xz[q] for q in nd]; cl = lens(p); room = S - at_d; nodes += nd[1 if nodes else 0:1]
            if tg.get('bridge') not in (None, 'no'): t2['bridge'] = tg['bridge']
            if room > 1.0 and cl[-1] <= room + (25.0 if c != chain[-1] else 1e-6): nodes += nd[1:]; parts.append((c, 0.0, cl[-1])); at_d += cl[-1]; del W.ways[c]; continue   # (… or a little more than the taper, where the rest of the way would be a scrap)
            if room > 1.0:
                k = min(range(len(p)), key=lambda i: abs(cl[i] - room))              # (cut at a point the way has, where one lies within half a metre: a cut beside it left the rest going back to it first)
                if abs(cl[k] - room) < 0.5 and 0 < k < len(p) - 1: m, room, k = nd[k], cl[k], k - 1
                else: k = max(i for i in range(len(p)) if cl[i] <= room); m = '%s~j' % c; (x, z), _ = at(p, cl, room); W.xz[m] = (x, z); W.nodes[m] = (LAT0 - z / KZ, LON0 + x / KX)
                nodes += nd[1:k + 1] + [m]; parts.append((c, 0.0, room)); del W.ways[c]; W.ways[c + '~1'] = (tg, [m] + [q for q in nd[k + 1:] if q != m]); out[c + '~1'] = (c, room, cl[-1]); outs[m].append(c + '~1')
            break
        W.ways[chain[0] + '~0'] = (t2, nodes); out[chain[0] + '~0'] = parts; outs[nodes[0]] = [chain[0] + '~0']
    # (w41) … and an exit's lane opens beside the freeway's last one over the 60 to 70 m before its painted nose, its white line leaving the freeway's (the aerial
    # picture; World.terminals_seen `wedge`): the freeway's way there, or ways, one piece with the lane more, closed where it begins and as wide at the ramp as it has
    # come to be (`opens`: over how many metres it opens). The map lets the ramp begin at one point, and the lane stood there at its full breadth
    whole = lambda w, d0, d1: [(o, a + max(d0, s0) - s0, a + min(d1, s0 + b_ - a) - s0) for o, a, b_, s0 in stretch(w) if min(d1, s0 + b_ - a) - max(d0, s0) > 1e-6]
    def stretch(w):                                                                # what of the map's ways a piece is made of: (way, from, to, where in the piece it begins)
        v = out.get(w); v = [(w, 0.0, length(w))] if v is None else v if isinstance(v, list) else [v]; s0, o_ = 0.0, []
        for o, a, b_ in v: o_.append((o, a, b_, s0)); s0 += b_ - a
        return o_
    for n, (opens, nose, ramp_) in sorted(W.wedge.items(), key=str):
        need = opens - nose; ends_ = lambda n_: [w for w, (tg, nd) in W.ways.items() if tg.get('highway') == 'motorway' and tg.get('oneway') == 'yes' and nd[-1] == n_ and len(nd) > 1]
        c = ends_(n)
        if len(c) != 1 or need < 10.0: continue
        chain, got, lanes_ = [], 0.0, n_lanes(c[0]); c = c[0]
        while got < need - 1.0:
            if n_lanes(c) != lanes_ or W.ways[c][0].get('accel'): break
            chain.append(c); got += length(c); s_ = W.ways[c][1][0]; nx = ends_(s_)
            if len(nx) != 1 or meets[s_] or got >= need - 1.0: break
            c = nx[0]
        if not chain: continue
        need = min(need, got); cut = got - need; nodes, parts = [], []
        if cut < 25.0: cut, need = 0.0, got                                                   # (no scrap of a way left before it)
        tc = W.ways[chain[0]][0]; t2 = dict(tc, lanes=str(lanes_ + 1), opens='%.1f' % (min(need, got - cut if cut else got) + nose)); t2.pop('turn:lanes', None); far_ = chain[-1]
        for c in chain[::-1]:
            tg, nc = W.ways[c]; nd = [q for q in nc if q in W.xz]; p = [W.xz[q] for q in nd]; cl = lens(p); L_ = cl[-1]
            if tg.get('bridge') not in (None, 'no'): t2['bridge'] = tg['bridge']; t2['layer'] = tg.get('layer', '1')
            if c == far_ and cut > 0:
                k = min(range(len(p)), key=lambda i: abs(cl[i] - cut))
                if abs(cl[k] - cut) < 0.5 and 0 < k < len(p) - 1: m, cut, k = nd[k], cl[k], k - 1
                else: k = max(i for i in range(len(p)) if cl[i] <= cut); m = '%s~w' % c; (x, z), _ = at(p, cl, cut); W.xz[m] = (x, z); W.nodes[m] = (LAT0 - z / KZ, LON0 + x / KX)
                a_ = [(o, d0, d1) for o, d0, d1 in whole(c, 0.0, cut)]; b_ = whole(c, cut, L_); W.ways[c + '~u'] = (tg, nd[:k + 1] + ([m] if nd[k] != m else [])); nodes += [m] + [q for q in nd[k + 1:] if q != m]
                out.pop(c, None); del W.ways[c]; out[c + '~u'] = a_; parts += b_
            else: parts += whole(c, 0.0, L_); nodes += nd[1 if nodes else 0:]; out.pop(c, None); del W.ways[c]
        W.ways[chain[0] + '~x'] = (t2, nodes); out[chain[0] + '~x'] = parts; HAUDIT['freeways: an exit\'s lane opens before its painted nose'] += 1
    return out

LEVEL_MOST, LEVEL_EASE, LEVEL_BEND = 0.7, (30.0, 150.0), 0.0012                                       # m: two decks this near one height that lie over or against one another are one surface · from where they part, a ramp is back at its own height after so many metres, and so many more a metre of difference
def one_level(roads):
    """(w25) Where a ramp's deck lies over or against the deck of the road it leaves or joins it has that road's height at
    the very place. heights_sys.py ties the two along the MAP's lines; drawn, the ramp lies beside the freeway's lanes, its
    line moved across by its own normal, so its points fall metres along from there: over a freeway that falls 2 % its
    end stood 9 cm up, a step across his lane at (2243, 909) — nothing while the freeways' heights were guessed and level
    there. From where the two part the ramp goes back to its own height, gently. A freeway leads a ramp; of two ramps the
    one with more lanes, then the one with the lower number → what was done"""
    A = collections.Counter(); ends = collections.defaultdict(list); through = collections.defaultdict(list)
    R = [r for r in roads if r.get('struct') and r.get('hp') and r.get('xs')]; num = lambda r: int(re.match(r'\d+', r['id']).group())
    for r in R:
        ends[r['nd'][0]].append(r); ends[r['nd'][-1]].append(r)
        if r['cls'] == 'motorway':
            for n in set(r['nd']): through[n].append(r)
    rank = lambda r: (r['cls'] == 'motorway', r['lanes'], -num(r)); most = 0.0; by50 = collections.defaultdict(list); meets = collections.Counter(n for r in roads for n in set(r['nd'])); HOLDS = {}
    for r in R:
        if r['cls'] != 'motorway':
            for c in {(int(x // 50), int(z // 50)) for x, z in resample(r['p'], 20.0)}: by50[c].append(r)
    for r in sorted((q for q in R if q['cls'] != 'motorway'), key=rank, reverse=True):
        near = {}
        for n in (r['nd'][0], r['nd'][-1]):
            for q in through[n] + ends[n]:
                near[id(q)] = q
                if q['cls'] != 'motorway':
                    for m in (q['nd'][0], q['nd'][-1]): near.update({id(o): o for o in through[m] + ends[m]})
        on_ = {id(q) for n in (r['nd'][0], r['nd'][-1]) if meets[n] == 2 for q in ends[n]}                             # (a way that only goes on as this one is no road beside it: held to its last metres, the ramp had 25 m to climb 30 cm to the freeway in — a hump at (2420, −538))
        lead = [q for q in near.values() if q is not r and id(q) not in on_ and rank(q) > rank(r)]
        cells = {(int(x // 50) + a, int(z // 50) + b) for x, z in r['p'] for a in (-1, 0, 1) for b in (-1, 0, 1)}
        across = [q for q in {id(o): o for c in cells for o in by50.get(c, ())}.values() if q is not r and rank(q) > rank(r)]   # (ramps the other way, side by side with it: an exit and an entrance at one street are one roadway there)
        if not lead and not across: continue
        pp = resample_bend(r['p'], 6.0); cl = lens(pp); k_ = r['cl'][-1] / (cl[-1] or 1.0); st = [d * k_ for d in cl]; Nn = normals(pp); n_ = len(pp); dy = [None] * n_
        for k in range(n_):
            s = XS.shift_at(r, st[k]); x, z = pp[k][0] + Nn[k][0] * s, pp[k][1] + Nn[k][1] * s; u = (Nn[k][1], -Nn[k][0]); best = None   # (u: along r — its right is Nn = (−uz, ux))
            for q, sense in [(q, 1) for q in lead] + [(q, -1) for q in across]:
                P = q['p']
                for i in range(len(P) - 1):
                    (ax, az), (bx, bz) = P[i], P[i + 1]; ex, ez = bx - ax, bz - az; l2 = ex * ex + ez * ez
                    if l2 < 1e-9: continue
                    t = ((x - ax) * ex + (z - az) * ez) / l2
                    if not -1e-6 <= t <= 1 + 1e-6: continue                          # (past its end: another way's to say)
                    l = math.sqrt(l2)
                    if sense * (ex * u[0] + ez * u[1]) / l < 0.7: continue
                    lat = ((x - ax) * -ez + (z - az) * ex) / l; qd = q['cl'][i] + l * t; t_ = q['xs']['tw'] / 2; sq = XS.shift_at(q, qd)
                    lo, hi = sq - t_ - XS.median_at(q, qd)[0], sq + t_ + q['xs']['shr']; wl_, wr_ = r['xs']['tw'] / 2 + XS.median_at(r, st[k])[0], r['xs']['tw'] / 2 + r['xs']['shr']; a, b = (lat - wl_, lat + wr_) if sense > 0 else (lat - wr_, lat + wl_)
                    if min(hi, b) - max(lo, a) < -0.3 or sense < 0 and lat > 0: continue      # (the other way: on its left)
                    h = HT.height(q['hp'], qd) - HT.height(r['hp'], st[k])
                    if abs(h) <= LEVEL_MOST and (best is None or (rank(q), -abs(lat - sq)) > best[0]): best = ((rank(q), -abs(lat - sq)), h)
            if best: dy[k] = best[1]
        held = [k for k in range(n_) if dy[k] is not None]
        if not held or max(abs(dy[k]) for k in held) < 0.005: continue
        c = [0.0] * n_; EASE = {}
        def eased(q, on):
            """from where the two part (point q; on: 1 past it, −1 before it) → (how much of the difference is left so many metres on, over how many it goes, the ways it goes on into): it sets out with the slope the difference has there, or the ramp broke its grade at the very point (3.7 % at (2419, −541): 1.7 m/s² at 64 km/h)"""
            if (q, on) in EASE: return EASE[(q, on)]
            w = [i for i in held if 0.5 < (st[q] - st[i]) * on <= 15.0]; m = max(-0.06, min(0.06, (dy[q] - dy[w[0 if on > 0 else -1]]) / ((st[q] - st[w[0 if on > 0 else -1]]) * on))) if w else 0.0
            chain, room, o, e = [], abs((st[-1] if on > 0 else 0.0) - st[q]), r, 1 if on > 0 else 0; want = max(LEVEL_EASE[0] + LEVEL_EASE[1] * abs(dy[q]), 4 * abs(m) / LEVEL_BEND)
            while room * 0.95 < want:                                                # (the next way, where nothing else meets the two)
                n = o['nd'][-1 if e else 0]; nx = [x for x in ends[n] if x is not o and x['cls'] != 'motorway']
                if meets[n] != 2 or len(nx) != 1 or any(nx[0] is x for x, _ in chain) or nx[0] is r: break
                o = nx[0]; e = 0 if o['nd'][0] == n else 1; lo, hi = HOLDS.get(id(o), (o['cl'][-1], 0.0)); free = lo if e == 0 else o['cl'][-1] - hi   # (as far as that way is held to a road of its own)
                if free < 5.0: break
                chain.append((o, e)); room += free; e = 1 - e
                if id(o) in HOLDS: break
            L = min(want, 0.95 * room)
            def f(d):
                t = min(1.0, d / max(L, 1e-6)); return dy[q] * (1 - t * t * (3 - 2 * t)) + m * L * t * (1 - t) ** 2
            EASE[(q, on)] = (f, L, chain); return EASE[(q, on)]
        for k in range(n_):
            if dy[k] is not None: c[k] = dy[k]; continue
            a = max((q for q in held if q < k), default=None); b = min((q for q in held if q > k), default=None)
            if a is not None and b is not None and st[b] - st[a] < 60.0: c[k] = dy[a] + (dy[b] - dy[a]) * (st[k] - st[a]) / (st[b] - st[a]); continue
            for q, on in ((a, 1), (b, -1)):
                if q is not None: c[k] += eased(q, on)[0](abs(st[k] - st[q]))
        ds = sorted({d for d, _ in r['hp']} | {round(d, 3) for d in st}); r['hp'] = [(d, HT.height(r['hp'], d) + HT.height(list(zip(st, c)), d)) for d in ds]; HOLDS[id(r)] = (st[held[0]], st[held[-1]])
        for q, on in ((held[-1], 1), (held[0], -1)):                                 # (… and on into the ways it goes on in)
            f_, L_, chain = eased(q, on); s0 = abs((st[-1] if on > 0 else 0.0) - st[q])
            for o, e in chain:
                if s0 >= L_: break
                Lo = o['cl'][-1]; ds = sorted({d for d, _ in o['hp']} | {5.0 * i for i in range(int(Lo // 5) + 1)} | {Lo}); o['hp'] = [(d, HT.height(o['hp'], d) + f_(s0 + (Lo - d if e else d))) for d in ds]; s0 += Lo; A['one level: … and the way after it'] += 1
        A['one level: ramps brought to the height of the road beside them'] += 1; A['one level: m of them'] += int(sum(st[k + 1] - st[k] for k in range(n_ - 1) if abs(c[k]) > 0.005)); most = max(most, max(abs(q) for q in c))
    A['one level: the most, cm'] = round(most * 100); return A

def cut_ways(W, cuts):
    """cuts each way of the streets in `cuts` ({name: [(x, z)]}) at each point: at its node within 1.5 m of the way's
    nearest point to it, or at a new node there (none within 2 m of the way's ends, none farther than 6 m from the way)
    → how many cuts. The pieces are ways '<id>~<k>' with the way's tags."""
    made = 0
    for wid, (tg, nd) in sorted(W.ways.items()):
        pts = cuts.get(tg.get('name')) if tg.get('highway') in ROAD else None
        if not pts: continue
        nd = [n for n in nd if n in W.xz]; p = [W.xz[n] for n in nd]
        if len(p) < 2: continue
        cl = lens(p); at_ = set()
        for c in pts:
            best = None
            for k in range(len(p) - 1):
                d, t = ST.seg_dist(c, p[k], p[k + 1])
                if best is None or d < best[0]: best = (d, k, t)
            d, k, t = best; s = cl[k] + (cl[k + 1] - cl[k]) * t
            if d > 6.0 or s < 2.0 or s > cl[-1] - 2.0: continue
            near_k = min(range(len(p)), key=lambda i: abs(cl[i] - s))
            if abs(cl[near_k] - s) < 1.5: at_.add(near_k); continue
            n = '%s~n%d' % (wid, len(at_)); (x, z), _ = at(p, cl, s); W.xz[n] = (x, z); W.nodes[n] = (LAT0 - z / KZ, LON0 + x / KX)
            nd.insert(k + 1, n); p.insert(k + 1, (x, z)); cl = lens(p); at_ = {i + 1 if i > k else i for i in at_}; at_.add(k + 1)
        if not at_: continue
        del W.ways[wid]; ks = sorted(at_)
        for j, (a, b) in enumerate(zip([0] + ks, ks + [len(nd) - 1])): W.ways['%s~%d' % (wid, j)] = (tg, nd[a:b + 1])
        made += len(ks)
    return made

RAMP_CUT = 0.05                                                                    # m: a ramp is cut where it is this much off the ground, all but at the end of its sag — at HT_UP it still fell by 2.7 %, and the fade put 1 % on that: the car came off it with a jolt (the exit to Artesia Blvd at (4511, 5001), 5.5 % down: 1.71 m/s², the limit 1.5)
def split_by_height(W, roads, prof):
    """cuts each way that is partly up and partly on the ground where it leaves the ground (a node is put there) →
    {piece's way id: (the way's id, from d, to d)}. A freeway is a structure all along: it is not cut."""
    pieces = {}
    for r in roads:
        hp = prof.get(r['id'])
        if r['cls'] == 'motorway' or not hp or max(off_(h) for _, h in hp) <= HT_UP or min(off_(h) for _, h in hp) > HT_UP: continue
        cuts = []; up_ = RAMP_CUT if r['cls'].endswith('_link') else HT_UP
        for (d0, h0), (d1, h1) in zip(hp, hp[1:]):
            if (h0 > up_) != (h1 > up_): cuts.append(d0 + (d1 - d0) * (up_ - h0) / (h1 - h0))
            if (h0 < -up_) != (h1 < -up_): cuts.append(d0 + (d1 - d0) * (-up_ - h0) / (h1 - h0))
        cuts.sort()
        cuts = [d for d in cuts if 2.0 < d < r['cl'][-1] - 2.0]
        # (no piece ON THE GROUND shorter than GROUND_PIECE_MIN is cut off a way that leaves it: it stays with the piece up,
        # which comes down to the ground over its own length (GROUND_FADE). A stub cut off on the ground is a street's to
        # lay out, an arm of the crossing it ends at, too short for a kerb's end and a corner — and where a height cut
        # falls moves with every change of heights: 094a9c4 lowered Hawthorne Blvd's way down from its raised street by
        # I-105 and its cut fell 2 m from its end, a 2 m arm whose corner with the ramp beside it crossed itself). A ramp
        # has its own rule below, the stricter one (no piece shorter than 20 m, up or down: then it is not cut at all)
        if not r['cls'].endswith('_link'):
            ends_ = [0.0] + cuts + [r['cl'][-1]]; drop = set()
            for i, (a, b) in enumerate(zip(ends_, ends_[1:])):
                if b - a < GROUND_PIECE_MIN and off_(HT.height(hp, (a + b) / 2)) <= HT_UP: drop |= {i - 1, i}
            if drop: cuts = [d for i, d in enumerate(cuts) if i not in drop]; HAUDIT['heights: pieces on the ground too short to cut off, left with the piece up'] += 1
        if r['cls'].endswith('_link'):                                # (where a ramp leaves the ground within its foot and the rise of a curve to HT_UP — 15 m — it is held, as every ramp that meets a street at grade is, not cut; and no cut leaves a piece shorter than 20 m — a 3 m piece up at the Nash St exit's start, drawn in to the narrower ramp before it, left a wheel with no deck (bake3). A ramp that runs on the ground beyond its foot is cut as before: its piece on the ground is a street's to lay out)
            f0, f1 = FEET.get(r['id'], (0.0, 0.0))
            cuts = [d for d in cuts if not (f0 > 0 and d <= f0 + 15.0) and not (f1 > 0 and d >= r['cl'][-1] - f1 - 15.0)]
            ends_ = [0.0] + cuts + [r['cl'][-1]]
            if any(b - a < 20.0 for a, b in zip(ends_, ends_[1:])): cuts = []
        # (w41) where it lies on its freeway's lanes' side as seen (`laid`) it is a deck to its very end, on the ground or not: its lane, its shoulder and the gore are the freeway's own there, and no street's strip with kerbs
        if cuts and r.get('laid', {}).get(1) and off_(HT.height(hp, (cuts[-1] + r['cl'][-1]) / 2)) <= HT_UP: cuts = cuts[:-1]; HAUDIT['heights: ramps on the ground beside their freeway, a deck there too'] += 1
        if cuts and r.get('laid', {}).get(0) and off_(HT.height(hp, cuts[0] / 2)) <= HT_UP: cuts = cuts[1:]; HAUDIT['heights: ramps on the ground beside their freeway, a deck there too'] += 1
        if not cuts: continue
        tg, nd = W.ways.pop(r['id']); ends = [0.0] + cuts + [r['cl'][-1]]; out = [nd[0]]; k = 1; part = 0
        for c in cuts + [None]:
            while k < len(nd) and (c is None or r['cl'][k] < c - 1e-6): out.append(nd[k]); k += 1
            if c is None: break
            (x, z), i = at(r['p'], r['cl'], c); n = '%s@%d' % (r['id'], part)
            W.xz[n] = (x, z); W.nodes[n] = (LAT0 - z / KZ, LON0 + x / KX); out.append(n)
            W.ways['%s#%d' % (r['id'], part)] = (tg, out); pieces['%s#%d' % (r['id'], part)] = (r['id'], ends[part], ends[part + 1]); part += 1; out = [n]
        W.ways['%s#%d' % (r['id'], part)] = (tg, out); pieces['%s#%d' % (r['id'], part)] = (r['id'], ends[part], ends[part + 1])
    return pieces

def via_test(t, rec):
    """does a way belong to a stage of a route: ('name', names…), ('ref', ref) (a motorway), ('way', id), ('any',) (any
    road, not a service way: a stretch he never named, taken the quickest way)"""
    if t[0] == 'any': return 'cls' in rec
    if t[0] == 'name': return rec.get('name') in t[1:]
    if t[0] == 'ref': return rec.get('cls') == 'motorway' and rec.get('tg', {}).get('ref') == t[1]
    if t[0] == 'ways': return rec['id'] in t[1:]                                    # (E: any of a car park's own ways)
    return rec['id'] == t[1]

TURNED_ROUND = []                                                                # (B2: where a drive would have turned round on a divided road, and goes round by the next streets instead)
def plan(W, roads, service, a, b, via=None, on=(None, None), bar=()):
    """the cheapest way over roads and service ways between the nodes nearest two points → [(way, node ids in travel order)].
    via: the stages it runs through, in order (via_test); between two stages a ramp may come, or the few metres across a
    divided road's middle (a way shorter than 40 m). on: (B3) the one-way roadways whose kerbs the car stands at, at either end"""
    g = collections.defaultdict(list)
    def link(rec, kind, v, ow, rev):
        nd = rec['nd']
        for k in range(len(nd) - 1):
            d = rec['cl'][k + 1] - rec['cl'][k]; c = d / v
            if not rev: g[nd[k]].append((nd[k + 1], c, (kind, rec['id'])))
            if not ow or rev: g[nd[k + 1]].append((nd[k], c, (kind, rec['id'])))
    for r in roads:
        if r['id'] not in bar and way_of(r['id']) not in bar: link(r, 'r', r['v'], r['oneway'], r['rev'])   # (bar: (B4) the ways a drive could not be driven by: another_way; or that driving.json says it does not take: every piece of them)
    for s in service: link(s, 's', 3.5, s['oneway'] and s['id'] in LOT_WAYS, False)      # (E: a car park's one-way lanes are driven one way)
    def snap(p, only=None):
        best = None
        for n in g:
            x, z = W.xz[n]; d = math.hypot(x - p[0], z - p[1])
            if best is None or d < best[0]: best = (d, n)
        return best[1]
    if via:
        # (B2) No route turns round on a divided road — out of one roadway, across its middle and back along the other: the two
        # lines lie some 12 m apart and a car's own circle (some 11 m) has no room there (from Green Farm Market home, Rosecrans
        # Avenue: two left turns in 12 m, a wheel over the walk). That turn is left out for this route and the search made again:
        # it goes round by the next streets. (B4: the TURN — (from, at, to), points of the map —, not the piece across the middle, with
        # which the way straight on to the other side was gone: from W Artesia Boulevard to S Vermont Avenue north.)
        name_ = {r['id']: r.get('name') for r in roads if r['oneway']}; cls_ = {r['id']: r['cls'] for r in roads}; no = set()
        for _ in range(24):
            legs = staged(g, W, roads, service, snap, a, b, via, on, no); turn_ = None
            E_ = [(way, n_, m_) for way, nd_ in legs for n_, m_ in zip(nd_, nd_[1:])]; H_ = [unit(W.xz[m_][0] - W.xz[n_][0], W.xz[m_][1] - W.xz[n_][1]) for _, n_, m_ in E_]; dot = lambda i, j: H_[i][0] * H_[j][0] + H_[i][1] * H_[j][1]
            def along_(i, sg_, d_=15.0):                                          # the point d_ back along the way from edge i's end (on from its beginning)
                j = i
                while 0 <= j < len(E_):
                    A_, B_ = (W.xz[E_[j][2]], W.xz[E_[j][1]]) if sg_ < 0 else (W.xz[E_[j][1]], W.xz[E_[j][2]]); l_ = math.hypot(B_[0] - A_[0], B_[1] - A_[1])
                    if l_ >= d_: return (A_[0] + (B_[0] - A_[0]) * d_ / l_, A_[1] + (B_[1] - A_[1]) * d_ / l_)
                    d_ -= l_; j += sg_
                return None
            for i in range(len(E_) - 1):
                (kd_, id_), q_ = E_[i][0], E_[i + 1][0]; nm_ = name_.get(id_) if kd_ == 'r' else None
                # (B4: … nor within its own width at any point: by a lane the map draws round in the median, 7 m between the way there and the way back 15 m from where it turns)
                if kd_ == q_[0] == 'r' and dot(i, i + 1) < -0.2:
                    a_, b_ = along_(i, -1), along_(i + 1, 1)
                    if a_ and b_ and math.hypot(a_[0] - b_[0], a_[1] - b_[1]) < 9.0: turn_ = (i, i + 1); break
                if not nm_: continue
                if q_[0] == 'r' and name_.get(q_[1]) == nm_ and dot(i, i + 1) < 0.2: turn_ = (i, i + 1); break      # (B3: … nor round the median's nose, where the two roadways meet in one point: Crenshaw Boulevard north, to the kerb of its southbound side at Triple-T; 0.2: the two come to the point at a slant)
                far_, links_ = 0.0, True
                for j in range(i + 1, len(E_) - 1):
                    if E_[j][0][0] == 'r' and name_.get(E_[j][0][1]) == nm_: break     # (still on the roadway, not across it)
                    far_ += math.hypot(W.xz[E_[j][2]][0] - W.xz[E_[j][1]][0], W.xz[E_[j][2]][1] - W.xz[E_[j][1]][1]); links_ = links_ and cls_.get(E_[j][0][1], '').endswith('_link')
                    if far_ > (40.0 if links_ else 25.0): break                    # (B4: by the map's links up to 40 m: W Artesia Boulevard's middle at 99 Ranch is 33 m of them, the two inner lanes 12.6 m apart; by a street that crosses, 25)
                    q_ = E_[j + 1][0]
                    if q_[0] == 'r' and (name_.get(q_[1]) == nm_ and dot(i, j + 1) < -0.7 or dot(i, j + 1) < -0.9 and links_ and cls_.get(q_[1]) in ('primary_link', 'secondary_link', 'tertiary_link')): turn_ = (j, j + 1); break      # (… or into a lane back in the median itself)
                if turn_: break
            if not turn_: break
            (_, n1_, m1_), (_, _, k1_) = E_[turn_[0]], E_[turn_[1]]; no.add((n1_, m1_, k1_)); TURNED_ROUND.append(tuple(round(c) for c in W.xz[m1_]))
        return legs
    s, e = snap(a), snap(b)
    pq, cost, prev = [(0.0, s)], {s: 0.0}, {}
    while pq:
        c, n = heapq.heappop(pq)
        if n == e: break
        if c > cost.get(n, 1e18): continue
        for m, w, way in g[n]:
            if c + w < cost.get(m, 1e18): cost[m] = c + w; prev[m] = (n, way); heapq.heappush(pq, (c + w, m))
    if e not in prev and e != s: raise SystemExit('no way between the two points')
    path, ways = [e], []
    while path[-1] != s: n, way = prev[path[-1]]; ways.append(way); path.append(n)
    path.reverse(); ways.reverse()
    legs = []
    for k, way in enumerate(ways):
        if legs and legs[-1][0] == way: legs[-1][1].append(path[k + 1])
        else: legs.append((way, [path[k], path[k + 1]]))
    return legs

def staged(g, W, roads, service, snap, a, b, via, on=(None, None), no=()):
    """(no: (B4) the turns left out, (from, at, to) — and with any of them no turning round on the spot either, which would be the way about it)"""
    rec = {('r', r['id']): r for r in roads}; rec.update({('s', s['id']): s for s in service})
    glue = lambda r: r.get('cls', '').endswith('_link') or (r['cl'][-1] < 40.0 and 'cls' in r)
    S = len(via); s = snap(a)
    if not any(via_test(via[0], rec[way]) or glue(rec[way]) for m, w, way in g[s]):   # (B3: before Triple-T a car park's lane ends at the kerb, nearer the car than any node of Crenshaw Boulevard)
        own = {n for n in g for m, w, way in g[n] if via_test(via[0], rec[way])}; s = min(own, key=lambda n: math.hypot(W.xz[n][0] - a[0], W.xz[n][1] - a[1])) if own else s
    def beside(id_, p, start):
        """(B3) a divided road's roadway the car stands at: its last point behind the car where it draws out, the first ahead where it draws in —
        the nearest point of all was the other roadway's (Sepulveda Boulevard at Manhattan Village, drawn out of into the traffic coming the other way)"""
        r = rec.get(('r', id_)) if id_ else None
        if not r or not r['oneway']: return None
        d = min((ST.seg_dist(p, r['p'][k], r['p'][k + 1]) + (k,) for k in range(len(r['p']) - 1)), key=lambda q: q[0]); d = r['cl'][d[2]] + d[1] * (r['cl'][d[2] + 1] - r['cl'][d[2]]); fw = not r['rev']
        behind = [n for n, c in zip(r['nd'], r['cl']) if (c <= d + 0.01 if fw == start else c >= d - 0.01)]
        return (behind[-1] if fw == start else behind[0]) if behind else None
    s = beside(on[0], a, True) or s
    ends = {n for n in g for m, w, way in g[n] if via_test(via[-1], rec[way])} | {m for n in g for m, w, way in g[n] if via_test(via[-1], rec[way])}
    e = beside(on[1], b, False) or min(ends, key=lambda n: math.hypot(W.xz[n][0] - b[0], W.xz[n][1] - b[1]))
    pq, cost, prev = [(0.0, s, 0, '')], {(s, 0, ''): 0.0}, {}; end = None               # (a state: where, on which stage, and — only with turns left out — from which point it came)
    while pq:
        c, n, st, p_ = heapq.heappop(pq)
        if n == e and st == S - 1: end = (n, st, p_); break
        if c > cost.get((n, st, p_), 1e18): continue
        for m, w, way in g[n]:
            if no and (m == p_ or (p_, n, m) in no): continue
            r = rec[way]; o_ = n if no else ''
            for t in (st, st + 1):
                if t >= S or not (via_test(via[t], r) or (t == st and glue(r))): continue
                if c + w < cost.get((m, t, o_), 1e18): cost[(m, t, o_)] = c + w; prev[(m, t, o_)] = (n, st, p_, way); heapq.heappush(pq, (c + w, m, t, o_))
    if end is None:
        far = collections.Counter(t for (n, t, _) in cost); tip = [W.xz[n] for (n, t, _) in cost if t == max(far)]
        raise SystemExit('no way through the stages %s: reached stage %d (%s) at %d nodes, e.g. %s; the end node %s at %s' % (via, max(far), via[max(far)], far[max(far)], [tuple(round(c) for c in q) for q in tip[:6]], e, tuple(round(c) for c in W.xz[e])))
    path, ways, k = [e], [], end
    while k in prev: n, st, p_, way = prev[k]; ways.append(way); path.append(n); k = (n, st, p_)
    path.reverse(); ways.reverse(); legs = []
    for k, way in enumerate(ways):
        if legs and legs[-1][0] == way: legs[-1][1].append(path[k + 1])
        else: legs.append((way, [path[k], path[k + 1]]))
    return legs

def parked(roads, service, spec):
    """the car standing at the end of a route home, and him beside it looking at it: {x, z, a (radians: the way the nose
    points, as atan2(dz, dx)), eye: [x, z], at: [x, z]}"""
    if isinstance(spec['park'], dict):                                             # a place that knows the stall itself (a lot, a court behind a gate): x, z, a, eye — and y where the ground is not the street's
        P = spec['park']; out = dict(x=round(P['x'], 2), z=round(P['z'], 2), a=round(P['a'], 4), eye=[round(P['eye'][0], 2), round(P['eye'][1], 2)], at=[round(v_, 2) for v_ in P.get('at', (P['x'], P['z']))])   # (E: `at`: what he looks at, the car if not said: in a car park, the door)
        if 'y' in P: out['y'] = round(P['y'], 3)
        return out
    key, side, nose, stand = spec['park'][:4]; b = spec['b']
    cands = [r for r in roads if r['name'] == key] + [s for s in service if s['id'] == key]
    best = None
    for r in cands:
        for k in range(len(r['p']) - 1):
            d, t = ST.seg_dist(b, r['p'][k], r['p'][k + 1])
            if best is None or d < best[0]: best = (d, r, k, t)
    _, r, k, t = best; (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]; u = unit(bx - ax, bz - az); rt = (-u[1], u[0])
    px, pz = ax + (bx - ax) * t, az + (bz - az) * t
    want = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}[side]; sg = 1 if rt[0] * want[0] + rt[1] * want[1] > 0 else -1   # which of the way's sides that is
    if nose == 0:                                                                  # square to an alley, nose in, its middle 2.9 m beyond the alley's edge
        hw = r.get('hw', 2.5); o = spec['park'][4] if len(spec['park']) > 4 else hw + 2.9; x, z = px + rt[0] * sg * o, pz + rt[1] * sg * o; a = math.atan2(rt[1] * sg, rt[0] * sg)
        eye = (x - rt[0] * sg * 5.5 + u[0] * 2.0, z - rt[1] * sg * 5.5 + u[1] * 2.0)       # before the stall, a little to one side of it
    else:                                                                          # along the kerb, 1.1 m off it, on the walk beside it to look at it from
        # (park[4]: how far in from the kerb's line its middle stands; 1.15 m as the two kerbs by home were built)
        hw = r['hw']; o = hw - (spec['park'][4] if len(spec['park']) > 4 else 1.15); x, z = px + rt[0] * sg * o, pz + rt[1] * sg * o; dirn = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}[nose]
        f = 1 if u[0] * dirn[0] + u[1] * dirn[1] > 0 else -1; a = math.atan2(u[1] * f, u[0] * f)
        e = hw + 1.6 if stand == 'walk' else -1.4                                  # on the walk beside it, or out in the way
        eye = (px + rt[0] * sg * e - u[0] * f * 3.8, pz + rt[1] * sg * e - u[1] * f * 3.8)
    return dict(x=round(x, 2), z=round(z, 2), a=round(a, 4), eye=[round(eye[0], 2), round(eye[1], 2)], at=[round(x, 2), round(z, 2)])

def shown(rec):
    """what the screen calls a road: a street its name; a freeway its number and name; a ramp where it goes"""
    tg = rec.get('tg', {}); en = lambda s: s.replace(' ', '-', 1).replace('-East', ' Đông').replace('-West', ' Tây').replace('-North', ' Bắc').replace('-South', ' Nam').replace(' East', ' Đông').replace(' West', ' Tây').replace(' North', ' Bắc').replace(' South', ' Nam')
    if rec.get('cls') == 'motorway': return (en(tg['ref'].split(';')[0]) + (' · ' + rec['name'] if rec['name'] else '')) if tg.get('ref') else rec['name']
    if rec.get('cls', '').endswith('_link'):
        d = tg.get('destination:ref', '').split(';'); st = tg.get('destination:street') or tg.get('destination', '')
        if d[0]: return 'Nhánh lên ' + ' / '.join(en(x) for x in d if x)
        return ('Lối ra ' + st.split(';')[0]) if st else 'Nhánh nối'
    return rec['name']

def xs_shifts(s, p):
    """(freeway) at each point of p — a piece of a route's leg along s — how far its lanes lie to the right of the map's
    line (xsec.py: placement, the median); 0 off the freeways"""
    if s.get('kind') != 'r': return [0.0] * len(p)
    recs = [q for q in (s.get('recs') or [s['rec']]) if q.get('xs')]
    if not recs: return [0.0] * len(p)
    sg = 1.0 if s.get('fwd', True) else -1.0; out = []; hint = {}
    for x, z in p:
        best = None
        for q in recs:
            P = q['p']; k0 = hint.get(id(q), 0)
            for k in (range(len(P) - 1) if id(q) not in hint else range(max(0, k0 - 3), min(len(P) - 1, k0 + 12))):
                d, t = ST.seg_dist((x, z), P[k], P[k + 1])
                if best is None or d < best[0]: best = (d, q, k, t)
        if best is None: out.append(0.0); continue
        _, q, k, t = best; hint[id(q)] = k
        d_ = q['cl'][k] + (q['cl'][k + 1] - q['cl'][k]) * t; lo_, hi_ = XS.usable(q, d_)
        out.append(sg * XS.shift_at(q, d_)); BOUNDS[len(out) - 1] = (lo_ - XS.shift_at(q, d_), hi_ - XS.shift_at(q, d_)) if sg > 0 else None
    return out
LAID_NOCUT = os.environ.get('XSEC_NOCUT') == '1'                                   # (xsec2, tried: no exit/entrance cut of a ramp laid by design — whole bake n4: 25 held against n3's 21, new faults at (3273, 3652); off)
LANE_HINT = [None]                                                               # (data/bench.py only: (point, right) → the whole route's offset right of the map's line there, or None)
BOUNDS = {}                                                                        # (xs_shifts: for each point of the piece last asked, the lanes a car may keep to there, about the shift)

def fwy_offsets(pts, sidx, los, before, after, xsh=None, xbd=None, skip_in=0, skip_out=0):
    """A freeway's lane, point by point (metres right of its line). The car comes in on the side it joined by (before:
    +1 the right, −1 the left), keeps that lane, and moves over one lane at a time to the side it leaves by (after) —
    each move centred 300 m from the next, the last one centred 450 m before it leaves; then the whole is eased (a
    Gaussian, σ 45 m), so that a move takes some 150 m: five seconds at 65 mph, as a driver does it."""
    cl = lens(pts); L = cl[-1]; lo0, lo1 = los[sidx[0]], los[sidx[-1]]
    r_in = 0 if before >= 0 else len(lo0) - 1; r_out = 0 if after >= 0 else len(lo1) - 1   # lanes counted from the right
    # (xsec2) a lane the map adds at an entrance (drops at an exit) for less than the lane change needs: the car comes in on
    # (leaves from) the through lane beside it — its S was laid on the ramp's side-by-side stretch (xsec.py xs['skip'])
    # — on that way only (counted from its side, the next way's lanes are one fewer: the same lane there is the outermost)
    sk0 = (1 if before >= 0 else -1) if skip_in and len(lo0) > 1 else 0; sk1 = (1 if after >= 0 else -1) if skip_out and len(lo1) > 1 else 0
    m = abs(r_out - r_in); sg = 1 if r_out > r_in else -1
    end = max(0.35 * L, L - 450.0); gap = min(300.0, (end - min(300.0, 0.2 * L)) / max(1, m))
    centres = [end - gap * (m - 1 - c) for c in range(m)]
    raw = []
    for i, d in enumerate(cl):
        lo = los[sidx[i]]; r = max(0, min(len(lo) - 1, r_in + sg * sum(1 for c in centres if d >= c) + (sk0 if sidx[i] == sidx[0] and sk0 and sidx[i] != sidx[-1] else 0) + (sk1 if sidx[i] == sidx[-1] and sk1 and sidx[i] != sidx[0] else 0))); o_ = lo[len(lo) - 1 - r]; bd_ = xbd[i] if xbd else None
        if LANE_HINT[0] is not None:                                               # (the bench, data/bench.py: the lane the whole route kept here, read off the last bake's line)
            a_, b_ = pts[max(0, i - 2)], pts[min(len(pts) - 1, i + 2)]; o_ref = LANE_HINT[0](pts[i], right(unit(b_[0] - a_[0], b_[1] - a_[1])))
            if o_ref is not None: o_ = min(lo, key=lambda v: abs(v - o_ref))
        if bd_: o_ = max(bd_[0], min(bd_[1], o_))                                  # (not in a lane that tapers away: xsec.usable)
        raw.append(o_ + (xsh[i] if xsh else 0.0))
    out, S = [], 45.0
    for i, d in enumerate(cl):
        a, b = bisect.bisect_left(cl, d - 3 * S), bisect.bisect_right(cl, d + 3 * S); w = [math.exp(-0.5 * ((cl[j] - d) / S) ** 2) for j in range(a, b)]
        out.append(sum(raw[j] * w[j - a] for j in range(a, b)) / sum(w))
    return out

def blend(A, B, D, Db=None, r=0.0):
    """joins line A's end to line B's start where they run side by side at a slant (a ramp leaving a freeway or joining
    it, a street's lanes moving over where its pieces meet): A is cut back by D, B by Db (D too if not given), and an S
    runs between; where the two head apart where A ends, an arc of radius r (less where there is no room) turns from the
    one to the other → (points, where B's part begins)

    The S goes from a point of A to the point of B abreast of it, more of B and less of A as it goes (smoothly: no turn
    at either end), so it keeps between the two lines as they curve and where one begins before the other ends. Past
    A's end A is run on with B's shape (moved over onto A's end: the kink between them rounded), and before B's start
    B is run back straight. Straight lines run on from where each was cut and mixed — a cubic through the cuts'
    tangents before that — bowed out wherever a line curved between its cut and the joint or the two met at an angle:
    11 m past a freeway's lanes where a ramp curved up to it, 10 m out over the grass between two ramps, 9 m into the
    far lanes of Inglewood Avenue where it bends 13°."""
    la, lb = lens(A), lens(B); D = max(5.0, min(D, 0.45 * la[-1])); Db = max(5.0, min(D if Db is None else Db, 0.45 * lb[-1]))
    q = at(B, lb, min(lb[-1], 2.0))[0]; b = unit(q[0] - B[0][0], q[1] - B[0][1]); E = 400.0
    Be = [(B[0][0] - b[0] * E, B[0][1] - b[1] * E)] + list(B); le = lens(Be)       # B run back straight before its start
    def proj(pt, k0=None):                                                         # → (distance, where along Be, segment) of Be's point nearest pt
        best = None
        for k in (range(len(Be) - 1) if k0 is None else range(max(0, k0 - 8), min(len(Be) - 1, k0 + 9))):
            d, t = ST.seg_dist(pt, Be[k], Be[k + 1])
            if best is None or d < best[0]: best = (d, le[k] + (le[k + 1] - le[k]) * t, k)
        return best
    _, xa, _ = proj(A[-1]); PB = at(Be, le, xa)[0]; dA = (PB[0] - A[-1][0], PB[1] - A[-1][1])   # B abreast of A's end
    Bsh = [(x - dA[0], z - dA[1]) for x, z in sub(Be, le, xa, le[-1])]             # B on from there, moved over onto A's end
    pa = at(A, la, max(0.0, la[-1] - 2.0))[0]; a = unit(A[-1][0] - pa[0], A[-1][1] - pa[1])
    q = at(Be, le, min(le[-1], xa + 2.0))[0]; bb = unit(q[0] - PB[0], q[1] - PB[1])
    th = math.acos(max(-1.0, min(1.0, a[0] * bb[0] + a[1] * bb[1])))
    e = Db - (xa - E)                                                              # how far past A's end the S ends (less than 0: before)
    ref = A + Bsh[1:]
    if r > 0 and th > math.radians(1.5) and e > 2.0:
        tau = min(r * math.tan(th / 2), D - 1.0, e - 1.0)
        if tau > 0.5: ref = fillet(A, Bsh, tau / math.tan(th / 2))
    lr = lens(ref); c0 = la[-1] - D; c1 = max(c0 + 5.0, lr[-1] - (lb[-1] - Db) if e > 0 else la[-1] + e)
    n = max(4, int(c1 - c0)); mid = []; k0 = None; x = Db + E
    for i in range(1, n + 1):
        t = i / n; w = t * t * t * (t * (6 * t - 15) + 10); pt, _ = at(ref, lr, c0 + (c1 - c0) * t)   # (smoother than smoothstep: no step in the bend at either end, so no kick to the wheel)
        _, x, k0 = proj(pt, k0); qb = at(Be, le, x)[0]
        mid.append((pt[0] + (qb[0] - pt[0]) * w, pt[1] + (qb[1] - pt[1]) * w))
    A2, B2 = sub(A, la, 0, c0), sub(B, lb, max(0.0, x - E), lb[-1]); BLEND_S[:] = [len(A2), len(A2) + len(mid) - 1]   # (where the S is: for a look at it)
    return A2 + mid[:-1] + B2, len(A2) + len(mid) - 1
BLEND_S = [0, 0]
STAGES = [None]                                                                    # (xsec3: a tool's list — route() appends (stage, leg, points) at each stage of the line, for a curvature dump; None in a bake)
def _stage(name, k, pts):
    if STAGES[0] is not None: STAGES[0].append((name, k, [tuple(p) for p in pts]))

def straight_cuts(A, la, B, lb, Da, Db, least=5.0, force=False, least_b=None):
    """how far back along A and on along B an S joining them may reach (at most Da, Db): as far as each runs on
    straight from the joint (within 10°) — an S laid into a piece that bends away (a ramp curving up onto its freeway
    from where it was joined) bowed outwards by metres — and on to `least` where it bends a little more (within
    25°: an S much shorter than that the car cannot keep to) → (Da, Db)"""
    def heading(L, ll, d): _, i = at(L, ll, d); j = min(i + 1, len(L) - 1); return unit(L[j][0] - L[i][0], L[j][1] - L[i][1])
    ta, tb = heading(A, la, la[-1] - 1.0), heading(B, lb, 1.0); ok = lambda u, t, deg=10: u[0] * t[0] + u[1] * t[1] > math.cos(math.radians(deg))
    lb_ = least if least_b is None else least_b                                    # (`least_b`: B's own, where the S is laid mostly in one of them)
    def reach(L, ll, at_end, t, most, lst):
        d = min(5.0, most)
        while d + 2.0 <= min(most, 0.45 * ll[-1]) and ok(heading(L, ll, ll[-1] - d - 2.0 if at_end else d + 2.0), t): d += 2.0
        while d + 2.0 <= min(lst, most, 0.45 * ll[-1]) and ok(heading(L, ll, ll[-1] - d - 2.0 if at_end else d + 2.0), t, 25): d += 2.0   # (up to `least` where it bends a little more, not where it turns)
        return d
    def turned(L, ll, at_end, t, d):                                               # how far back (or on) the line first heads more than 60° off the joint's heading — a turn into the piece, not its own bend
        e = 2.0
        while e <= d and ok(heading(L, ll, ll[-1] - e if at_end else e), t, TURNED): e += 2.0
        return e if e <= d else d
    if force:                                                                       # (`force`: to `least` whatever the bend — joining a piece too short for an S of its own; but not back round the turn that led into it: an S laid from a link of 22 m back into the 135° left from Inglewood Ave onto I-405 north looped the car round)
        fa, fb = min(least, Da, 0.45 * la[-1]), min(lb_, Db, 0.45 * lb[-1])
        return max(reach(A, la, True, ta, Da, least), turned(A, la, True, ta, fa)), max(reach(B, lb, False, tb, Db, lb_), turned(B, lb, False, tb, fb))
    return reach(A, la, True, ta, Da, least), reach(B, lb, False, tb, Db, lb_)

def fillet(A, B, r):
    """joins line A's end to line B's start with an arc of radius r (less where there is no room) → points"""
    a = unit(A[-1][0] - A[-2][0], A[-1][1] - A[-2][1]); b = unit(B[1][0] - B[0][0], B[1][1] - B[0][1])
    cross = a[0] * b[1] - a[1] * b[0]; dot = max(-1.0, min(1.0, a[0] * b[0] + a[1] * b[1])); th = math.acos(dot)
    if th < math.radians(10 if r < 50 else 1.5) or abs(cross) < 1e-6: return A + B   # (a wide arc rounds a kink of a few degrees too)
    ex, ez = B[0][0] - A[-1][0], B[0][1] - A[-1][1]
    t = (ex * b[1] - ez * b[0]) / cross; u = (ex * a[1] - ez * a[0]) / cross      # A.end + a·t = B.start + b·u
    la, lb = lens(A), lens(B)
    tau = r * math.tan(th / 2); room = min(la[-1] + t, lb[-1] - u) * 0.92
    if room < 1.0: return A + B
    if tau > room: tau = room; r = tau / math.tan(th / 2)
    def cutA(d):                                                                   # A, ending d before the corner
        L = la[-1] + t - d
        if L <= la[-1]: return sub(A, la, 0, L)
        return A + [(A[-1][0] + a[0] * (L - la[-1]), A[-1][1] + a[1] * (L - la[-1]))]
    def cutB(d):
        s = u + d
        if s >= 0: return sub(B, lb, s, lb[-1])
        return [(B[0][0] + b[0] * s, B[0][1] + b[1] * s)] + B
    A2, B2 = cutA(tau), cutB(tau)
    sg = 1 if cross > 0 else -1; nr = right(a); t1 = A2[-1]; ox, oz = t1[0] + nr[0] * r * sg, t1[1] + nr[1] * r * sg
    f0 = math.atan2(t1[1] - oz, t1[0] - ox); n = max(3, int(r * th / 0.8)); arc = [(ox + r * math.cos(f0 + sg * th * k / n), oz + r * math.sin(f0 + sg * th * k / n)) for k in range(1, n)]
    return A2 + arc + B2

def cornered(A, B, r):
    """(B4) A turned into B by an arc (fillet) — and where a line still bends as it leaves the crossing (a divided road's V: West Carson Street
    from Madrona Avenue), so that the arc, laid for the way its first metre points, ends beside it (2 m, a step the car went up on the corner's walk
    by): each line cut where the two really cross, and the arc laid between them as they run there"""
    def step(L, la):                                                               # the sharpest corner left within 40 m past where A began to turn (degrees)
        q = resample(L, 0.5); n0 = max(1, int((la - 40.0) * 2)); h = [math.atan2(q[i + 1][1] - q[i][1], q[i + 1][0] - q[i][0]) for i in range(n0, min(len(q) - 1, n0 + 160))]
        return max([abs((h1 - h0 + math.pi) % (2 * math.pi) - math.pi) for h0, h1 in zip(h, h[1:])] or [0.0])
    J = fillet(A, B, r); la, lb = lens(A), lens(B); w = step(J, la[-1])
    if w < math.radians(35): return J
    X = SLine(sub(A, la, max(0.0, la[-1] - 40.0), la[-1])).intersection(SLine(sub(B, lb, 0.0, min(lb[-1], 40.0)))); X = [X] if X.geom_type == 'Point' else [q for q in getattr(X, 'geoms', []) if q.geom_type == 'Point']
    def on(L, ll, q): d, k, t = min((ST.seg_dist((q.x, q.y), L[k], L[k + 1]) + (k,))[::2] + (ST.seg_dist((q.x, q.y), L[k], L[k + 1])[1],) for k in range(len(L) - 1)); return ll[k] + (ll[k + 1] - ll[k]) * t
    best = (w, J)
    for q in X:
        sa, sb = on(A, la, q), on(B, lb, q)
        if sa < 5.0 or sb > lb[-1] - 5.0: continue
        J2 = fillet(sub(A, la, 0.0, sa), sub(B, lb, sb, lb[-1]), r); w2 = step(J2, sa)
        if w2 < best[0] - 1e-6: best = (w2, J2)
    if best[1] is not J: CORNERED.append((round(A[-1][0]), round(A[-1][1]), round(math.degrees(w)), round(math.degrees(best[0]))))
    return best[1]
CORNERED = []                                                                      # (cornered: where, how sharp the corner was, how sharp it is)

TURNED = 60                                                                        # degrees: a forced S is not laid back past a bend of more than this (see straight_cuts)
WHEELBASE = 2.775                                                                 # a 2014 Camry
def drive_line(raw, rl, vref):
    """A car's path along a line: its back axle is steered at a point of the line a little way ahead (the faster, the
    further: 0.8 s of travel, 3 m at least, 12 m at most), with wheels that turn no further than a Camry's and hands
    that turn the wheel no faster than a turn a second. What comes out bends smoothly into every turn and holds
    straight where the line only wavers — which the line itself, taken as the path, did not. The car's middle goes
    from the line's start to its end: the axle starts half a wheelbase behind the line and stops as far short of it.
    → ([(x, z, heading, curvature)] every half metre of the axle's travel, for each of them where on the line the
       car's middle then is (metres along it), the furthest the axle strays from the line)

    Headings: atan2(dz, dx), running on past ±180°; curvature + bends to the right (x east, z south)."""
    A = WHEELBASE / 2
    b = unit(raw[1][0] - raw[0][0], raw[1][1] - raw[0][1]); e = unit(raw[-1][0] - raw[-2][0], raw[-1][1] - raw[-2][1])
    ext = [(raw[0][0] - b[0] * A, raw[0][1] - b[1] * A)] + raw + [(raw[-1][0] + e[0] * d, raw[-1][1] + e[1] * d) for d in (4.0, 8.0, 12.0, 16.0)]
    el = lens(ext); L = rl[-1]                                                     # along ext, the axle is at sp and the car's middle at sp + A: on the line itself, at sp
    x, z = ext[0]; th = math.atan2(b[1], b[0]); delta, sp, ds, out, on, stray, step = 0.0, 0.0, 0.25, [], [], 0.0, 0
    STRAY_AT[:] = [None]
    while step < 240000:                                                            # (60 km: a cap of 15 km cut the drives from Torrance to the hotel short)
        best = None; d = sp
        while d <= min(el[-1], sp + 1.5):                                           # where on the line the axle now is (it never goes back)
            (qx, qz), _ = at(ext, el, d); e2 = (qx - x) ** 2 + (qz - z) ** 2
            if best is None or e2 < best[0]: best = (e2, d)
            d += 0.05
        sp = best[1]; dev = math.sqrt(best[0])
        if dev > stray: stray = dev; STRAY_AT[0] = (round(dev, 2), round(sp, 1), round(x, 1), round(z, 1))
        if dev > 1.2: STRAY_AT.append((round(dev, 2), round(sp, 1), round(x, 1), round(z, 1)))
        if sp >= L - 0.01: x -= math.cos(th) * (sp - L); z -= math.sin(th) * (sp - L); break   # there, to the centimetre
        v = max(1.0, vref[min(len(vref) - 1, int(sp / L * (len(vref) - 1)))])
        ahead = min(24.0, max(3.0, 0.8 * v)); (tx, tz), _ = at(ext, el, sp + ahead)   # (0.8 s ahead: at 100 km/h a point 12 m off had the car weave as it settled after a change of lane)
        dx, dz = tx - x, tz - z; dist = math.hypot(dx, dz) or 1e-6
        alpha = (math.atan2(dz, dx) - th + math.pi) % (2 * math.pi) - math.pi
        want = max(-0.59, min(0.59, math.atan(WHEELBASE * 2 * math.sin(alpha) / dist)))
        turn = 0.43 * ds / v; delta += max(-turn, min(turn, want - delta))
        if step % 2 == 0: out.append((x, z, th, math.tan(delta) / WHEELBASE)); on.append(min(L, sp))
        th += math.tan(delta) / WHEELBASE * ds; x += math.cos(th) * ds; z += math.sin(th) * ds; step += 1
    out.append((x, z, th, math.tan(delta) / WHEELBASE)); on.append(L)
    return out, on, stray

# ── (B3) a drive that would be held for a wheel on a kerb or for a sawn wheel has its line mended there and is driven again ──
# What the audits find on the path as driven is taken out where it is found, as a hand at the wheel would: a wheel on a kerb, a median's
# nose or off a deck's edge — the line is moved over by what is missing and MEND_GAP more, over MEND_W m either way; the sideways push
# growing faster than the limit — the line is rounded there. Only a held drive is touched, at most MEND_ROUNDS times, and what comes out is
# held to the same audits as any other; index.json `mended` says where and by how much.
MEND_ROUNDS, MEND_W, MEND_GAP, MEND_MOST = 6, 22.0, 0.15, 1.8
MENDED = {}                                                                         # {route: [what was done]}
ANOTHER = {}                                                                        # (B4) {route: [the ways it could not be driven by]}
FEEL_LIMITS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'route-feel.json')))
def mended(raw, mends):
    for m in mends or ():
        cl = lens(raw); n = len(raw); own = [i for i in range(n) if abs(cl[i] - m['s']) < 150.0]
        if not own: continue
        i0 = min(own, key=lambda i: (raw[i][0] - m['x']) ** 2 + (raw[i][1] - m['z']) ** 2); a, b = m.get('from', 0.0), m.get('to', 0.0)   # (the fault's own length: at full strength over it)
        def bell(d): t = (d - b if d > b else a - d if d < a else 0.0) / m['w']; return max(0.0, 1.0 - t * t) ** 3
        w = [min(1.0, min(cl[i], cl[-1] - cl[i]) / 12.0) * bell(cl[i] - cl[i0]) if abs(cl[i] - cl[i0]) < m['w'] + max(b, -a) else 0.0 for i in range(n)]
        if m['what'] == 'push':
            N = normals(raw); raw = [(x + nx * m['by'] * t, z + nz * m['by'] * t) if t > 0 else (x, z) for (x, z), (nx, nz), t in zip(raw, N, w)]
        else:
            h = m['by']; sm = list(raw)
            for _ in range(3):
                P = [(0.0, 0.0)]
                for x, z in sm: P.append((P[-1][0] + x, P[-1][1] + z))
                sm = [((P[min(n, i + h + 1)][0] - P[max(0, i - h)][0]) / (min(n, i + h + 1) - max(0, i - h)), (P[min(n, i + h + 1)][1] - P[max(0, i - h)][1]) / (min(n, i + h + 1) - max(0, i - h))) if w[i] > 0 or abs(cl[i] - cl[i0]) < m['w'] + 3 * h else sm[i] for i in range(n)]
            raw = [(x + (q[0] - x) * t, z + (q[1] - z) * t) if t > 0 else (x, z) for (x, z), q, t in zip(raw, sm, w)]
    return raw
def mends_for(r, down, felt, before=()):
    """what to mend on route r, from its wheels (decks.wheels) and its feel → [{what, s, x, z, w, by, …}] (none: nothing here that a line can mend)"""
    P = r['pts']; n = len(P) // 2; hd = [v / 1e5 for v in r['hd']]; y = [v / 1000 for v in r['y']] if r.get('y') else [0.0] * n; out = []
    g = lambda i: (y[min(n - 1, i + 3)] - y[max(0, i - 3)]) / max(1e-6, 0.5 * (min(n - 1, i + 3) - max(0, i - 3)))
    def bad(k, d):                                                                  # do its wheels meet something with the car d metres to the right of its line at k
        x, z, h = P[2 * k] / 1000, P[2 * k + 1] / 1000, hd[k]; fx, fz, nx, nz = math.cos(h), math.sin(h), -math.sin(h), math.cos(h)
        for al in DK.WHEELS['along']:
            fl = y[k] + g(k) * al
            for o in DK.WHEELS['off']:
                px, pz = x + fx * al + nx * (o + d), z + fz * al + nz * (o + d)
                if on_site(px, pz): continue
                q = down.first(px, pz, fl + DK.WHEELS['from'], DK.WHEELS['reach'])
                if q and q[0] - fl > DK.WHEELS['rise'] or fl > 0.3 and (not q or q[0] - fl < -0.09): return True
        return False
    _, kerbs, holes, _ = DK.wheels(r, down, skip=on_site); hits = sorted([(q[0], q[2]) for q in kerbs] + [(q[0], q[2]) for q in holes]); runs = []
    for h in hits:
        if runs and h[0] - runs[-1][-1][0] <= 8.0: runs[-1].append(h)
        else: runs.append([h])
    for q in runs:
        side = 1 if sum(o for _, o in q) > 0 else -1 if sum(o for _, o in q) < 0 else 0; k0, k1 = int(round(q[0][0] * 2)), int(round(q[-1][0] * 2)); km = (k0 + k1) // 2; got = None
        for sd in ([-side] if side else [1, -1]):
            d = next((0.1 * j for j in range(1, 40) if not any(bad(min(n - 1, max(0, k)), sd * 0.1 * j) for k in range(k0 - 1, k1 + 2))), None)
            if d is not None and (got is None or d < abs(got)): got = sd * d
        if got is None: continue
        out.append(dict(what='push', s=km / 2.0, x=P[2 * km] / 1000, z=P[2 * km + 1] / 1000, w=MEND_W, by=round(math.copysign(min(MEND_MOST, abs(got) + MEND_GAP), got), 2), **{'from': (k0 - km) / 2.0, 'to': (k1 - km) / 2.0}))
    m = felt['m'] if felt else {}; lim = FEEL_LIMITS['sideJerk']
    if m.get('sideJerk', 0) >= lim and not out:                                       # (once the wheels are clear: a push at the same place may be what it is)
        s_, v_ = re.match(r'(\d+) m at (\d+)', m['sideJerkAt']).groups(); k = min(n - 1, int(s_) * 2); again = sum(1 for q in before if q['what'] == 'ease' and math.hypot(q['x'] - P[2 * k] / 1000, q['z'] - P[2 * k + 1] / 1000) < 40.0); v = int(v_) / 3.6
        out.append(dict(what='ease', s=k / 2.0, x=P[2 * k] / 1000, z=P[2 * k + 1] / 1000, w=max(30.0, 2.5 * v), by=int(round(max(4, 0.5 * v) * (1 + 0.5 * again)))))
    return out

BAR_MOST = 4                                                                       # (another_way: how often a drive looks for another way before it is held)
def another_way(W, roads, service, spec, r, why):
    """(B4) a drive that would be held though its line was mended: the ways it goes by where it fails, from the first such place on — left out,
    the next search goes round by other streets (from 99 Ranch home: round the median of W Artesia Boulevard, then by S Vermont Avenue, whose
    line the map breaks at a crossing) → [way, …]; never the first way nor the last, where the car stands"""
    n = len(r['pts']) // 2; at_ = sorted({float(q) for w in why for q in re.findall(r'(?:at |, )(\d+(?:\.\d+)?) m(?= \(-?\d| at |\)|,|$)', w)}); at_ = [q for q in at_ if q * 2 < n]
    if not at_: return []
    pts = [(r['pts'][2 * int(q * 2)] / 1000, r['pts'][2 * int(q * 2) + 1] / 1000) for q in at_ if q < at_[0] + 40.0]; legs = plan(W, roads, service, spec['a'], spec['b'], spec.get('via'), (spec.get('a_way'), spec.get('b_way')), spec.get('bar') or ())
    ids = [way for way, _ in legs]; out = []
    for q in pts:
        E_ = [(ST.seg_dist(q, W.xz[n_], W.xz[m_])[0], way[1]) for way, nd in legs for n_, m_ in zip(nd, nd[1:]) if way[0] == 'r' and way not in (ids[0], ids[-1])]
        if E_: d, w_ = min(E_); out += [w_] if d < 25.0 and w_ not in out else []
    return out

def way_of(wid):
    """the map's way a piece was cut from (split_by_height: '<id>#<k>', cut_ways: '<id>~<k>')"""
    return re.split('[#~]', str(wid))[0]

WHOLE_JOINED = []                                                                  # (for the log: the ways cut by height whose pieces a route's lane plan took as one, route by route)

def whole_ways(segs):
    """a leg's pieces for its lane plan: consecutive pieces of one way of the map joined into the way as the map has it —
    its points without the nodes a cut put in (split_by_height's '<id>@<k>': a point on the way's own line), the record
    of its first piece (the same tags: lanes, profile, speed) and every piece's record in 'recs' (their islands). The
    heights go on being read of the pieces (q['segs']). Only a cut by height is undone here: a way cut where a known
    width begins (cut_ways, '~', at a node of the map) is a change of the street's plan, its pieces' widths their own"""
    out = []
    for s in segs:
        if out and s['kind'] == 'r' and out[-1]['kind'] == 'r' and way_of(out[-1]['rec']['id']) == way_of(s['rec']['id']) and out[-1]['nd'][-1] == s['nd'][0] and s['fwd'] == out[-1]['fwd'] and '@' in str(s['nd'][0]):
            o = out[-1]; WHOLE_JOINED.append(way_of(s['rec']['id']))
            o['p'] = o['p'][:-1] + s['p'][1:]; o['nd'] = o['nd'][:-1] + s['nd'][1:]; o['recs'] = o['recs'] + [s['rec']]
            continue
        out.append(dict(s, recs=[s['rec']]) if s['kind'] == 'r' else dict(s))
    return out

STRAY_AT = [None]                                                                  # (for a look at it: the worst stray, then every stretch over 1.2 m)

def bare(name):
    """(B1) a street's name without the side of town the map puts before it on some of its ways: "South Inglewood Avenue"
    becomes "Inglewood Avenue" at the point where it splits, and is one street"""
    return re.sub(r'^(North|South|East|West) (?=\S+ \S)', '', name or '')

def crossed(W, n, name):
    """(B1) does a street of another name meet the street `name` at the node n (its links and service ways aside)?"""
    if not hasattr(W, 'names_at'):
        W.names_at = collections.defaultdict(set)
        for tg, nd in W.ways.values():
            if tg.get('highway') in ROAD and not tg['highway'].endswith('_link'):
                for n_ in nd: W.names_at[n_].add(bare(tg.get('name')))
    return bool(W.names_at.get(n, set()) - {bare(name)})

SHORT_LEG = 60.0                                                                 # m: a piece of a street shorter than this has no lane plan of its own (GUESSED: a change of lane takes some 60 m)
EASE_MOST = 1.0                                                                  # m: how far the easing of a fast leg's small kinks may take its line off its lane (GUESSED)
KERB_ROOM = 1.5                                                                  # m from the car's middle to a kerb: its wheels' 0.8, some 0.2 that the axle runs inside the line in a bend, half a metre (GUESSED)
MEDIAN_ROOM = 1.0                                                                # m from the car's middle to a raised median on its left: its wheels' 0.8 and 0.2 that the axle runs inside the line (GUESSED)
MEDIAN_KEPT = []                                                                 # (B2: where a route's line was moved off a median: (x, z, how much, m))
KERB_KEPT = []                                                                    # (B1: where a route's line was moved off a kerb: (x, z, how much, m))
SPLIT_SEEN = []                                                                   # (B1: the splits the routes' lines were straightened at: (x, z, how far the slant was taken out, m) — for the count)
def split_runs(W, segs, at_end):
    """(B1) THE PLACES WHERE A STREET SPLITS INTO A PAIR OF ROADWAYS, or a pair joins into one again. The map draws both
    roadways to the ONE point in the street's middle: the last 10–50 m of each is a slant, and no lane — a lane runs on
    beside the street's middle. A route that follows it swings in and out again, and its lane, counted from the map's line,
    steps by the roadway's distance from the middle (5–7 m) at that point. So on a leg's run of one-way pieces that begins or
    ends at such a point the roadway is taken as it lies further on — its distance from its twin's line held — and the lanes
    are counted from the middle between the two, which is where the street's own middle line runs on.
    → [(first piece, last piece, twin's line at the start or None, … at the end or None, the piece before is the street,
    the piece after is)]"""
    def twin(n, name, rid, start):
        e = -1 if start else 0                                                       # (where ours begins the other ends)
        two = [q for q in at_end[n] if q['oneway'] and bare(q['name']) == name and q['id'] != rid and q['nd'][e] == n and not q['cls'].endswith('_link') and q['cls'] != 'motorway']
        if len(two) != 1 or not any(not q['oneway'] and bare(q['name']) == name for q in at_end[n]): return None
        q, out, seen = two[0], [], set(); L = 0.0
        while q is not None and q['id'] not in seen and L < 120.0:
            seen.add(q['id']); p = q['p'][::-1] if start else list(q['p']); out += p if not out else p[1:]; L = lens(out)[-1]; m = q['nd'][0 if start else -1]
            nx = [o for o in at_end[m] if o['oneway'] and bare(o['name']) == name and o['nd'][e] == m and o['id'] not in seen and o['id'] != rid and not o['cls'].endswith('_link')]; q = nx[0] if len(nx) == 1 else None
        return out
    one = [s['kind'] == 'r' and s['rec']['oneway'] and s['rec']['name'] and s['rec']['cls'] not in ('motorway', 'motorway_link', 'trunk', 'trunk_link') and not s['rec']['cls'].endswith('_link') for s in segs]
    runs, j = [], 0
    while j < len(segs):
        if not one[j]: j += 1; continue
        k = j
        while k + 1 < len(segs) and one[k + 1]: k += 1
        t0, t1 = twin(segs[j]['nd'][0], bare(segs[j]['rec']['name']), segs[j]['rec']['id'], True), twin(segs[k]['nd'][-1], bare(segs[k]['rec']['name']), segs[k]['rec']['id'], False)
        if t0 or t1: runs.append((j, k, t0, t1, j > 0 and segs[j - 1]['kind'] == 'r', k + 1 < len(segs) and segs[k + 1]['kind'] == 'r'))
        j = k + 1
    return runs
def in_merge(x, z, nodes=None):
    """(B3) how far in from the outer kerb laid straight on where a divided road becomes one street (streets.py MERGES) the point lies —
    paved as far as that kerb, past the roadways' own widths — (−99: at none; nodes: only at a crossing with one of these)"""
    got = -99.0
    for a, b, n, _ in ST.MERGES:
        if abs(a[0] - x) > 80.0 or abs(a[1] - z) > 80.0 or nodes is not None and not set(n) & nodes: continue
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 1.0: continue
        ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; t = (x - a[0]) * ux + (z - a[1]) * uz; o = (z - a[1]) * ux - (x - a[0]) * uz   # (o: to the right of the kerb as it runs from the one arm to the next clockwise: the road's side)
        if 0.0 <= t <= L and 0.0 < o < 12.0: got = max(got, o)
    return got
def unslant(p, twin):
    """p: a roadway's line from the point it shares with its twin's (`twin`, from there too), points a few metres apart →
    (how far along the slant reaches, its distance from the middle between the two beyond it, the points up to there as they
    lie beside that middle: the middle's own points, one for each of p's; the distances between the two lines; where along p each is)"""
    cl = lens(p); M, sep = [], []
    for (x, z), d in zip(p, cl):
        if d > 90.0 or len(twin) < 2: break
        b = None
        for a_, b_ in zip(twin, twin[1:]):
            dd, t = ST.seg_dist((x, z), a_, b_)
            if b is None or dd < b[0]: b = (dd, (a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t))
        sep.append(b[0]); M.append(((x + b[1][0]) / 2, (z + b[1][1]) / 2))
    if len(M) < 4 or max(sep) < 2.0: return None
    top = max(sep); k = next(i for i, v in enumerate(sep) if v >= 0.9 * top); half = sep[k] / 2
    if k < 2 or half > 12.0: return None                                            # (two roadways far apart are two streets)
    for _ in range(8): M = [M[0]] + [((M[i - 1][0] + 2 * M[i][0] + M[i + 1][0]) / 4, (M[i - 1][1] + 2 * M[i][1] + M[i + 1][1]) / 4) for i in range(1, len(M) - 1)] + [M[-1]]
    return k, half, M, sep, cl

def route(W, roads, service, S, spec):
    rid = {r['id']: r for r in roads}; sid = {s['id']: s for s in service}
    at_end = collections.defaultdict(list)                                         # a node → the roads that begin or end at it
    for q_ in roads:
        for nd_ in (q_['nd'][0], q_['nd'][-1]): at_end[nd_].append(q_)
    legs = plan(W, roads, service, spec['a'], spec['b'], spec.get('via'), (spec.get('a_way'), spec.get('b_way')), spec.get('bar') or ())
    head, tail = spec.get('head'), spec.get('tail')
    if head:
        while legs and legs[0][0][0] == 's': legs.pop(0)
    if tail:
        while legs and legs[-1][0][0] == 's': legs.pop()
    parts = []                                                                     # dicts: p (centre line in travel order), rec, kind
    for (kind, wid), nd in legs:
        rec = rid[wid] if kind == 'r' else sid[wid]
        p = [W.xz[n] for n in nd]
        if kind == 'r' and len(nd) > 1:                                            # (w41: a ramp laid beside its freeway as seen begins, or ends, on its own lane abreast of the node, not at the node in the freeway's middle: its road does so too, make_roads)
            if (nd[0], nd[1]) in W.abreast: p[0] = W.abreast[(nd[0], nd[1])]
            if (nd[-1], nd[-2]) in W.abreast: p[-1] = W.abreast[(nd[-1], nd[-2])]
        fwd = rec['nd'].index(nd[0]) < rec['nd'].index(nd[1]) if nd[0] != nd[1] else True
        parts.append(dict(p=p, rec=rec, kind=kind, fwd=fwd, nd=nd))
    # consecutive pieces of one street read as one leg (a way is often cut where its lane count changes); and the pieces
    # cut off ONE way of the map (by its height, split_by_height '#'; where a known width begins, cut_ways '~') are one
    # leg whether the way has a name or not: a cut by height is a matter of what is drawn as deck and what as ground, and
    # the plan of a way — its lanes, a route's line over it — is made of the map's way as it is before any cut. (A ramp,
    # which has no name, cut in two by its height was two legs: the line blended between them at the cut and moved with
    # the heights — 1.11 m at Inglewood Ave between two solvers.)
    merged = []
    def near_split(q):                                                             # is this a roadway of a pair that begins or ends where the pair meets the undivided street
        r_ = q['rec']
        if not r_['oneway'] or not r_['name'] or r_['cls'].endswith('_link') or r_['cls'] == 'motorway': return False
        return any(any(not o['oneway'] and bare(o['name']) == bare(r_['name']) for o in at_end[n_]) and sum(1 for o in at_end[n_] if o['oneway'] and bare(o['name']) == bare(r_['name']) and not o['cls'].endswith('_link')) == 2 for n_ in (r_['nd'][0], r_['nd'][-1]))
    def lead(p):                                                                   # the point p's heading at its beginning is read to: the next one, or 6 m on where the map's own first step is a metre or two (at Torrance Blvd × Village Lane that step points backwards — the street and its roadway were two legs, and the car drove up the lane to turn left and swung over two lanes on the crossing)
        c = lens(p); return p[1] if c[1] >= 3.0 or c[-1] < 3.0 else at(p, c, min(c[-1], 6.0))[0]
    def past_slant(q, start):                                                      # which way a piece runs at its beginning (its end): a roadway of a split past the map's slant (streets.py VEE)
        p = q['p'] if start else q['p'][::-1]; c = lens(p); far_ = near_split(q) and c[-1] > ST.VEE + 6.0
        a_, b_ = (at(p, c, ST.VEE)[0], at(p, c, min(c[-1], ST.VEE + 20.0))[0]) if far_ else (p[0], lead(p))
        u = unit(b_[0] - a_[0], b_[1] - a_[1]); return u if start else (-u[0], -u[1])
    for q in parts:
        if merged and q['kind'] == 'r' and merged[-1]['kind'] == 'r' and way_of(merged[-1]['segs'][-1]['rec']['id']) == way_of(q['rec']['id']) and merged[-1]['segs'][-1]['nd'][-1] == q['nd'][0]:
            merged[-1]['segs'].append(q); continue
        if merged and q['kind'] == 'r' and merged[-1]['kind'] == 'r' and q['rec']['name'] and (merged[-1]['segs'][-1]['rec']['name'] == q['rec']['name'] or bare(merged[-1]['segs'][-1]['rec']['name']) == bare(q['rec']['name']) and (near_split(merged[-1]['segs'][-1]) or near_split(q))):   # (B1: at a split the two names are one street; elsewhere West and East of a street stay two legs)
            m = merged[-1]; mp_ = m['segs'][-1]['p']; la_, lb_ = lead(mp_[::-1]), lead(q['p']); a = unit(mp_[-1][0] - la_[0], mp_[-1][1] - la_[1]); b = unit(lb_[0] - q['p'][0][0], lb_[1] - q['p'][0][1])   # (w28: the way its LAST piece heads where this one begins — asked of its first piece, a street or a freeway that bends 25° along its way was two legs at the bend, and the bend a turn: on I-405 the car went over five lanes to the left for it, into the carpool lane, and back)
            if a[0] * b[0] + a[1] * b[1] > (0.7 if near_split(m['segs'][-1]) or near_split(q) else 0.9): m['segs'].append(q); continue   # (B1: near a split the map's slant is no turn — split_runs)
            if near_split(m['segs'][-1]) or near_split(q):                              # (B3: … however steep: each roadway's way past its slant counts — Torrance Blvd at Village Lane opens at 43°, was two legs, each with its lanes planned alone, and the car went over two lanes on the crossing)
                a, b = past_slant(m['segs'][-1], False), past_slant(q, True)
                if a[0] * b[0] + a[1] * b[1] > 0.9: m['segs'].append(q); continue
        q['segs'] = [q]; merged.append(q)
    # (B3) A piece of a street too short to change lanes on is no leg of its own: where it runs straight on from the same street, or the
    # street from it — also where the two names differ by a side of town —, it is that leg's. (Its lanes planned alone, the car took the
    # left-turn lane for the last 17 m of West Redondo Beach Boulevard; and turned left into the 14 m of South Sepulveda Boulevard
    # within the crossing at Rosecrans Avenue only to cross three lanes at once into North Sepulveda's right one.)
    long_ = lambda m: sum(lens(q_['p'])[-1] for q_ in m['segs']); k_ = 1
    while k_ < len(merged):
        m, q = merged[k_ - 1], merged[k_]
        if m['kind'] == q['kind'] == 'r' and m['rec']['name'] and not m['segs'][-1]['rec']['cls'].startswith(('motorway', 'trunk')) and bare(m['segs'][-1]['rec']['name']) == bare(q['segs'][0]['rec']['name']) and min(long_(m), long_(q)) < SHORT_LEG:
            pa_, pb_ = m['segs'][-1]['p'], q['segs'][0]['p']; a = unit(pa_[-1][0] - pa_[-2][0], pa_[-1][1] - pa_[-2][1]); b = unit(pb_[1][0] - pb_[0][0], pb_[1][1] - pb_[0][1])
            if a[0] * b[0] + a[1] * b[1] > 0.9: m['segs'] += q['segs']; del merged[k_]; continue
        k_ += 1
    def trim_start(q, pt):
        """starts leg q at the point of its centre line nearest pt"""
        s0 = q['segs'][0]; p = s0['p']; cl = lens(p); best = (1e18, 0.0)
        for k in range(len(p) - 1):
            ax, az = p[k]; bx, bz = p[k + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
            t = max(0.0, min(1.0, ((pt[0] - ax) * (bx - ax) + (pt[1] - az) * (bz - az)) / L2)); d = math.hypot(ax + (bx - ax) * t - pt[0], az + (bz - az) * t - pt[1])
            if d < best[0]: best = (d, cl[k] + math.sqrt(L2) * t)
        s0['p'] = sub(p, cl, best[1], cl[-1])
    def trim_end(q, pt):
        s0 = q['segs'][-1]; p = s0['p']; cl = lens(p); best = (1e18, 0.0)
        for k in range(len(p) - 1):
            ax, az = p[k]; bx, bz = p[k + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
            t = max(0.0, min(1.0, ((pt[0] - ax) * (bx - ax) + (pt[1] - az) * (bz - az)) / L2)); d = math.hypot(ax + (bx - ax) * t - pt[0], az + (bz - az) * t - pt[1])
            if d < best[0]: best = (d, cl[k] + math.sqrt(L2) * t)
        s0['p'] = sub(p, cl, 0, best[1])
    # A ramp's mouth the map draws from a street's middle line, across that street's lanes (onto I-405 north from Inglewood
    # Ave: 22 m of link at 45° over the southbound lanes, less than 13 m of it off the pavement, then the ramp heading west),
    # is no leg: the turn is made from the street onto the ramp beyond it. (Laid along it, the turn's arc became a hairpin
    # of 5 m and an S back onto the ramp, and the car left its line by 7 m.) A piece is such a mouth where less than 15 m of
    # it lies off the pavement of the street it leaves (that street's piece at the mouth: its half width) — or, where a
    # ramp ends in one, of the street it joins. A longer ramp is left as it is.
    def off_pavement(q, street, at_start):                                         # how much of q's line lies off the street's pavement, from the street's end
        S_ = street['segs'][-1 if at_start else 0]['rec']; P, hw_ = S_['p'], S_['hw']
        L = [pt for s_ in q['segs'] for pt in s_['p']]
        if not at_start: L = L[::-1]
        ll = lens(L); on = lambda pt: min(ST.seg_dist(pt, P[i], P[i + 1])[0] for i in range(len(P) - 1)) <= hw_
        if not on(L[0]): return ll[-1]
        d = 0.0
        while d + 0.5 <= ll[-1] and on(at(L, ll, d + 0.5)[0]): d += 0.5
        return ll[-1] - d
    is_link = lambda q: q['kind'] == 'r' and q['rec']['cls'].endswith('_link')
    is_street = lambda q: q['kind'] == 'r' and not q['rec']['cls'].startswith(('motorway', 'trunk')) and not q['rec']['cls'].endswith('_link')
    k_ = 1
    while k_ < len(merged) - 1:
        q, pv, nx = merged[k_], merged[k_ - 1], merged[k_ + 1]
        if is_link(q) and ((is_street(pv) and is_link(nx) and off_pavement(q, pv, True) < 15.0) or (is_link(pv) and is_street(nx) and off_pavement(q, nx, False) < 15.0)): del merged[k_]; continue
        k_ += 1
    # (B3) … and one whose mouth is only its first segment, across the lanes, and which then runs on beside the street (Crenshaw Blvd onto
    # I-405 south: 10 m of the map's line at 38°, then north like the boulevard): no turn is made there — the car goes over from the
    # street's lane on that side onto the ramp's. (Turned into and out of again within 15 m, the wheel was sawn at: 10 m/s³.)
    mouth_side = {}
    for pv, q in zip(merged, merged[1:]):
        if not (is_street(pv) and is_link(q)) or len(q['segs'][0]['p']) < 3: continue
        s0_ = q['segs'][0]; p_, sp_ = s0_['p'], pv['segs'][-1]['p']; us_ = unit(sp_[-1][0] - sp_[-2][0], sp_[-1][1] - sp_[-2][1]); u0_, u1_ = unit(p_[1][0] - p_[0][0], p_[1][1] - p_[0][1]), unit(p_[2][0] - p_[1][0], p_[2][1] - p_[1][1])
        if math.hypot(p_[1][0] - p_[0][0], p_[1][1] - p_[0][1]) > 15.0 or lens(p_)[-1] < 45.0 or us_[0] * u0_[0] + us_[1] * u0_[1] > 0.95 or us_[0] * u1_[0] + us_[1] * u1_[1] < 0.985: continue
        s0_['p'], s0_['nd'] = p_[1:], s0_['nd'][1:]; q['p'] = s0_['p']; mouth_side[id(q)] = 1 if us_[0] * u0_[1] - us_[1] * u0_[0] > 0 else -1
    if head and merged: trim_start(merged[0], head[-1])
    elif spec.get('begin') and merged: trim_start(merged[0], spec['begin'])            # (a route that begins part way along a way — at a gate on an alley — begins where it is told, not at the map's node)
    if tail and merged: trim_end(merged[-1], tail[0])
    elif spec.get('via') and merged: trim_end(merged[-1], spec['b'])               # (a route through stages ends where it is told, not at the map's node)
    # the turn each leg ends with (+1 right, −1 left, 0 straight on)
    def heading_out(q): p = q['segs'][-1]['p']; return unit(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1])
    def heading_in(q): p = q['segs'][0]['p']; return unit(p[1][0] - p[0][0], p[1][1] - p[0][1])
    seq = ([dict(manual=head, v=spec.get('head_v', 3.2), name=spec.get('head_name', ''))] if head else []) + merged + ([dict(manual=tail, v=spec.get('tail_v', 3.2), name=spec.get('tail_name', ''))] if tail else [])
    def hin(q): return unit(q['manual'][1][0] - q['manual'][0][0], q['manual'][1][1] - q['manual'][0][1]) if 'manual' in q else heading_in(q)
    def hout(q): return unit(q['manual'][-1][0] - q['manual'][-2][0], q['manual'][-1][1] - q['manual'][-2][1]) if 'manual' in q else heading_out(q)
    turns = []
    def street(q, end): return '' if 'manual' in q or q['segs'][end]['kind'] != 'r' else (q['segs'][end]['rec']['name'] or '')
    for k in range(len(seq) - 1):
        a, b = hout(seq[k]), hin(seq[k + 1]); c = a[0] * b[1] - a[1] * b[0]; d = a[0] * b[0] + a[1] * b[1]
        same = street(seq[k], -1) and street(seq[k], -1) == street(seq[k + 1], 0)   # (the same street bending at a junction is gone along, not turned into: a turn there only past 60°)
        turns.append(0 if d > (0.5 if same else 0.87) else (1 if c > 0 else -1))
    FW = ('motorway', 'motorway_link', 'trunk_link')
    fwy = [('segs' in q and q['segs'][0]['kind'] == 'r' and q['segs'][0]['rec']['cls'] in FW) for q in seq]
    fjoin = [False] * len(turns)
    for k in range(len(seq) - 1):
        a, b = seq[k], seq[k + 1]
        if 'manual' in a or 'manual' in b or not (fwy[k] and fwy[k + 1]): continue          # (both a freeway's or its ramps': a slip from one to the other)
        A, B = hout(a), hin(b)
        if A[0] * B[0] + A[1] * B[1] < 0.87: continue                              # (a ramp's end at a street: a turn as any other)
        # a ramp leaves a freeway or joins it, at a slant: which side it does so on — where the other's line lies, some 60 m on,
        # seen from the freeway's (or, ramp to ramp, the first's) line at the joint
        main_first = not (a['segs'][0]['rec']['cls'] == 'motorway_link' and b['segs'][0]['rec']['cls'] == 'motorway')
        if main_first:
            o = b['segs'][0]['p'] if len(b['segs'][0]['p']) > 1 else b['segs'][-1]['p']; c0 = lens(o); P = at(o, c0, min(60.0, c0[-1]))[0]; R = a['segs'][-1]['p'][-1]; U = A
        else:
            o = a['segs'][-1]['p']; c0 = lens(o); P = at(o, c0, max(0.0, c0[-1] - 60.0))[0]; R = b['segs'][0]['p'][0]; U = B
        side = (P[0] - R[0]) * -U[1] + (P[1] - R[1]) * U[0]
        turns[k] = 1 if side > 0 else -1; fjoin[k] = True
        # … but where a ramp runs on into a wider one which another ramp joins at the same node, side by side, its lanes
        # run on as that way's lanes on ITS side — away from the other ramp: the car comes in on that side (the other
        # ramp's lanes are the other's). (Steered to the side the next way's line bends to, or to the lane its next turn
        # wants, the car crossed into the other ramp's lanes before the two had met, and through its parapet: towards I-105
        # from I-405 north, and from Atwood Way onto the I-105 connector.)
        ra_, rb_ = a['segs'][-1]['rec'], b['segs'][0]['rec']
        if ra_['cls'] == rb_['cls'] == 'motorway_link' and rb_['lanes'] > ra_['lanes']:
            other = [q_ for q_ in at_end[ra_['nd'][-1]] if q_ is not ra_ and q_['cls'] == 'motorway_link' and q_['nd'][-1] == ra_['nd'][-1]]
            if other:
                o_ = other[0]['p']; c0_ = lens(o_); P_ = at(o_, c0_, max(0.0, c0_[-1] - 30.0))[0]; R_ = ra_['p'][-1]
                turns[k] = -1 if (P_[0] - R_[0]) * -A[1] + (P_[1] - R_[1]) * A[0] > 0 else 1
    # (B1) a link that leaves a street to one side — a slip road, a lane that crosses to a side street — is left for from the
    # lane on that side, whatever the angle it begins at (turns: only a turn of 30° and more has a lane of its own)
    slip = [0] * len(turns)
    for k in range(len(seq) - 1):
        if id(seq[k + 1]) in mouth_side and not turns[k]: slip[k] = mouth_side[id(seq[k + 1])]; continue
        if turns[k] or 'manual' in seq[k] or 'manual' in seq[k + 1] or not is_street(seq[k]) or seq[k + 1]['rec']['cls'] not in ('primary_link', 'secondary_link', 'tertiary_link'): continue
        o = [pt for s_ in seq[k + 1]['segs'] for pt in s_['p']]; c0 = lens(o); P_ = at(o, c0, min(60.0, c0[-1]))[0]; R_ = seq[k]['segs'][-1]['p'][-1]; U_ = hout(seq[k]); side_ = (P_[0] - R_[0]) * -U_[1] + (P_[1] - R_[1]) * U_[0]
        if abs(side_) > 3.0: slip[k] = 1 if side_ > 0 else -1
    def s_jerk(L, at_, v):                                                         # how fast the sideways push changes along an S and 30 m either side of it, at speed v (m/s³; the line's, before a car smooths it: more than it will feel)
        a_, b_ = max(3, at_[0] - 15), min(len(L) - 4, at_[1] + 15); ks = []
        for i in range(a_, b_ + 1):
            h0 = math.atan2(L[i][1] - L[i - 3][1], L[i][0] - L[i - 3][0]); h1 = math.atan2(L[i + 3][1] - L[i][1], L[i + 3][0] - L[i][0])
            ks.append((((h1 - h0 + math.pi) % (2 * math.pi) - math.pi) / max(1e-6, math.hypot(L[i + 3][0] - L[i - 3][0], L[i + 3][1] - L[i - 3][1]) / 2), math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1])))
        return max((abs(ks[j + 3][0] - ks[j][0]) / max(1e-6, sum(q[1] for q in ks[j + 1:j + 4])) * v ** 3 for j in range(len(ks) - 3)), default=0.0)
    def pav_off(pts, k):                                                          # how far pts run off the union of the pavements of legs k−2 … k+1 and of the ways that meet theirs at their ends (most, m)
        recs = {}
        for q in seq[max(0, k - 2):k + 2]:
            for s_ in q.get('segs', []):
                if s_['kind'] != 'r': continue
                recs[id(s_['rec'])] = s_['rec']
                for nd_ in (s_['rec']['nd'][0], s_['rec']['nd'][-1]):
                    for q_ in at_end[nd_]: recs[id(q_)] = q_
        worst = 0.0
        for pt in pts[::2]:
            best = min((ST.seg_dist(pt, P_[i], P_[i + 1])[0] - (XS.reach(r_) if XS.ON and r_.get('xs') else r_.get('hw', 3.0)) for r_ in recs.values() for P_ in (r_['p'],) for i in range(len(P_) - 1)), default=0.0)   # (xsec3: with the rule on a freeway's or ramp's pavement is where xsec lays it — as the route's `outside` audit reads it (rgrid) —: measured from the map's line with the map's width, every S at a terminal laid by design lay "3.4 m off" and the shortest was kept, a 29 m S at 4.6 m/s³ — bench b1, #13)
            worst = max(worst, best)
        return worst
    # each leg's lane line
    lines_, meta = [], []
    for k, q in enumerate(seq):
        if 'manual' in q: lines_.append(list(q['manual'])); meta.append(dict(v=q['v'], lo=-1.0, hi=1.0, name=q['name'])); continue
        before = turns[k - 1] if k > 0 else 0; after = (turns[k] or slip[k]) if k < len(turns) else 0
        pts, offs, sidx, xsh, xbd = [], [], [], [], []; segs = whole_ways(q['segs']); to = 'left' if after < 0 else 'right' if after > 0 else None
        if to == 'left' and segs[-1]['kind'] == 'r' and any(c == 'c' for c, _ in segs[-1]['rec']['prof']):   # a left turn from a street with a middle lane: into that lane for the last 70 m
            s = segs[-1]; c0 = lens(s['p'])
            segs[-1:] = [dict(s, p=sub(s['p'], c0, 0, c0[-1] - 70)), dict(s, p=sub(s['p'], c0, c0[-1] - 70, c0[-1]), to=to)] if c0[-1] > 95 else [dict(s, to=to)]
        else: segs[-1] = dict(segs[-1], to=to)
        # (B1) a turn bay the map cuts into several ways is one bay: its lanes are the car's from where they begin, not on the last
        # piece only (La Cienega from Imperial: 61 m of bay, the last piece 16 m — the car crossed three lanes at the limit line)
        bay_ = False
        for j_ in range(len(segs) - 2, -1, -1):
            r_, n_ = segs[j_], segs[j_ + 1]
            if not to or r_['kind'] != 'r' or n_['kind'] != 'r' or n_.get('to') != to or sum(lens(s_['p'])[-1] for s_ in segs[j_ + 1:]) > 120.0: break
            if to == 'left' and any(c == 'c' for c, _ in r_['rec']['prof']): break         # (a middle lane both directions turn from is no bay: into it for the last 70 m only, above — taken for one, the car kept to it for 200 m and more, round its islands, against the traffic)
            if fwy[k] or len(ST.lane_offsets(r_['rec'], r_['fwd'], to)) <= len(ST.lane_offsets(r_['rec'], r_['fwd'], None)): break
            if any(n0_ != segs[-1]['nd'][-1] and crossed(W, n0_, r_['rec']['name']) for s_ in segs[j_ + 1:] for n0_ in s_['nd']): break   # (a bay ends at its own crossing: past one, the lanes on that side are the other direction's)
            segs[j_] = dict(r_, to=to); bay_ = True
        los = [[1.3] if s['kind'] == 's' else ST.lane_offsets(s['rec'], s['fwd'], s.get('to')) for s in segs]; Ls = [lens(s['p'])[-1] for s in segs]
        pin = {}                                                                   # past an island in the middle lane the car keeps to a lane beside it: index in pts → the lane there
        runs_ = split_runs(W, segs, at_end) if not fwy[k] else []; mids = [0.0] * len(segs)   # (B1: each piece's lanes counted from the street's middle: how far right of it the roadway's line lies)
        shape = []
        for j0, j1, t0, t1, b0, b1 in runs_:
            line_ = [];
            for s_ in segs[j0:j1 + 1]: line_ += resample(s_['p'], 2.0) if not line_ else resample(s_['p'], 2.0)[1:]
            u0 = unslant(line_, t0) if t0 else None; u1 = unslant(line_[::-1], t1) if t1 else None
            if not u0 and not u1: continue
            h0, h1 = (u0 or u1)[1], (u1 or u0)[1]; shape.append((j0, j1, u0, u1, h0, h1))
            tot = sum(Ls[j0:j1 + 1]); a_ = 0.0
            for j in range(j0, j1 + 1): mids[j] = h0 + (h1 - h0) * (a_ + Ls[j] / 2) / tot; a_ += Ls[j]
        if shape: los = [[o + m_ for o in lo] for lo, m_ in zip(los, mids)]
        plan_ = lane_plan(los, Ls, before, after, 40.0 if fwy[k] else 100.0, 3.0 if fwy[k] and k and fjoin[k - 1] else None, sooner=bay_)
        if LANE_HINT[0] is not None and fwy[k]:                                     # (the bench only, data/bench.py: on a ramp the lanes the whole route kept — by their number, read off the last bake's line)
            def hinted(s, lo, e, keep):
                P_ = s['p']; c_ = lens(P_); d_ = min(c_[-1] * 0.5, 15.0); (x_, z_), i_ = at(P_, c_, d_ if e == 0 else c_[-1] - d_)
                o = LANE_HINT[0]((x_, z_), right(unit(P_[i_ + 1][0] - P_[i_][0], P_[i_ + 1][1] - P_[i_][1])))
                return keep if o is None else min(lo, key=lambda v: abs(v - o))
            plan_ = [(hinted(s, lo, 0, a_), hinted(s, lo, 1, b_)) if s['kind'] == 'r' else (a_, b_) for s, lo, (a_, b_) in zip(segs, los, plan_)]
        for s, L, (first, last) in zip(segs, Ls, plan_):
            p = resample(s['p'], 2.0); cl = lens(p); k0 = len(pts); BOUNDS.clear(); xsf = xs_shifts(s, p); bnd = dict(BOUNDS)
            d0 = max(0.15 * L, L - 145.0); d1 = min(max(d0 + 30.0, L - 80.0), L - 12.0)   # a change of lane is over well before the piece is
            fq = XS.ON and fwy[k] and first != last
            if fq: d0 = min(d0, max(0.15 * L, d1 - 5.0 * meta_v(seq[k])))           # (xsec: on a ramp at speed the change takes 5 s of driving where the piece has room — 30 m at 46 km/h sawed the wheel at 4 m/s³, the S12 connector — and eases in and out to the third derivative)
            for i, pt in enumerate(p):
                t = 0.0 if d1 <= d0 else max(0.0, min(1.0, (cl[i] - d0) / (d1 - d0))); t = t * t * t * (t * (6 * t - 15) + 10) if fq else t * t * (3 - 2 * t)
                o = first + (last - first) * t
                if bnd.get(i): o = max(bnd[i][0], min(bnd[i][1], o))             # (freeway: not in a lane that tapers away — xsec.usable)
                o += xsf[i]                                                        # (freeway: its lanes where xsec.py lays them — the map's placement, the median)
                if pts and math.hypot(pt[0] - pts[-1][0], pt[1] - pts[-1][1]) < 0.3: offs[-1] = (offs[-1] + o) / 2; xsh[-1] = (xsh[-1] + xsf[i]) / 2; continue   # where two pieces of the street meet
                pts.append(pt); offs.append(o); sidx.append(len(los) and segs.index(s)); xsh.append(xsf[i]); xbd.append(bnd.get(i))
            for rec_ in (s.get('recs') or [s['rec']] if s['kind'] == 'r' else []):     # (each piece's islands, where a way is cut: the pieces' own)
                if not rec_.get('isl'): continue
                beside = ST.lane_offsets(rec_, s['fwd'], None)[0] + mids[segs.index(s)]
                for a, b in rec_['isl']:
                    ends = [at(rec_['p'], rec_['cl'], d)[0] for d in (a, b)]
                    for i in range(k0, len(pts)):
                        if ST.seg_dist(pts[i], ends[0], ends[1])[0] < 2.6: pin[i] = max(offs[i], beside)
        # (B1) the slants at a split taken out (split_runs), the lanes counted from the street's middle all along the leg: the
        # middle runs on from the street between the two roadways, so neither it nor the lane steps at the split
        apart = set()                                                              # (the points straightened, and 12 m either way: their room is tested here, not by the kerb rule below)
        for j0, j1, u0, u1, h0, h1 in shape:
            i0 = next(i for i, v in enumerate(sidx) if v == j0); i1 = max(i for i, v in enumerate(sidx) if v == j1); run = pts[max(0, i0 - (1 if j0 else 0)):i1 + 1]; i0 = max(0, i0 - (1 if j0 else 0))
            cl_ = lens(run); N_ = normals(run); half = [h0 + (h1 - h0) * d / (cl_[-1] or 1.0) for d in cl_]; new = [(x - n[0] * h, z - n[1] * h) for (x, z), n, h in zip(run, N_, half)]
            near = [segs[j]['rec'] for j in range(max(0, j0 - 1), min(len(segs), j1 + 2)) if segs[j]['kind'] == 'r'] + [q_ for u_, n_ in ((u0, segs[j0]['nd'][0]), (u1, segs[j1]['nd'][-1])) if u_ for q_ in at_end[n_] if not q_['cls'].startswith('motorway')]   # (the crossing's own ways too: their paving is where a turn into a roadway is made)
            beyond_ = lambda x, z, at_={segs[j0]['nd'][0], segs[j1]['nd'][-1]}: max(-9.0, in_merge(x, z, at_))   # (B3: … and the paving out to the kerb laid straight on where the roadways become one street: the room there is to that kerb)
            def room_(x, z): return max(beyond_(x, z), max((q_['hw'] - min(ST.seg_dist((x + 0.0, z), a_, b_)[0] for a_, b_ in zip(offset(q_['p'], q_.get('sh', 0.0)) if q_.get('sh') else q_['p'], (offset(q_['p'], q_['sh']) if q_.get('sh') else q_['p'])[1:])) for q_ in near), default=0.0))
            for u, end in ((u0, False), (u1, True)):
                if not u: continue
                kz, hz, M, sep, ld = u; NM = normals(M); sg = -1.0 if end else 1.0      # (ld: along the ROADWAY's line — the slant is longer than the middle beside it)
                most = 0.0
                for i, d in enumerate(cl_):
                    d_ = cl_[-1] - d if end else d
                    if d_ > ld[kz]: continue
                    g = min(len(M) - 2, max(0, bisect.bisect_right(ld, d_, 0, len(M)) - 1)); t_ = max(0.0, min(1.0, (d_ - ld[g]) / max(1e-6, ld[g + 1] - ld[g])))
                    x, z = M[g][0] + (M[g + 1][0] - M[g][0]) * t_, M[g][1] + (M[g + 1][1] - M[g][1]) * t_; n = (NM[g][0] * sg, NM[g][1] * sg); s_ = sep[g] + (sep[g + 1] - sep[g]) * t_
                    o_ = offs[i0 + i] - (mids[sidx[i0 + i]] if mids[sidx[i0 + i]] else 0.0); v = max(hz, s_ / 2)   # (its lane's distance from the roadway's line; the roadway's from the middle)
                    while v > s_ / 2 + 0.1 and room_(x + n[0] * (v + o_), z + n[1] * (v + o_)) < 1.3: v -= 0.1   # (… no further out than the paving gives a car room: where the roadways pinch, with them)
                    apart.update(range(i0 + i - 6, i0 + i + 7)); most = max(most, v - s_ / 2); new[i] = (x + n[0] * (v - half[i]), z + n[1] * (v - half[i]))
                SPLIT_SEEN.append((round(run[-1 if end else 0][0]), round(run[-1 if end else 0][1]), round(most, 1)))
            for i, pt_ in enumerate(new):
                if i == 0 and j0 or i == len(new) - 1 and j1 < len(segs) - 1: continue        # (the shared point is the street's own)
                pts[i0 + i] = pt_; offs[i0 + i] += half[i] - (mids[sidx[i0 + i]] or 0.0)
                if i0 + i in pin: pin[i0 + i] += half[i] - (mids[sidx[i0 + i]] or 0.0)
        # What kinks are left in the centre line (World.curve leaves those where roads meet): eased, about 5 m to
        # either side; the line's ends, at the junctions, stay put.
        # (xsec3, round 8) with the cross-section rule on, the leg's centre is the line its deck is laid on — the map's line
        # moved by xsec's shift (placement, median, a ramp's aux move at a terminal: what structure() draws the deck
        # about) — and the lane's offset is taken from THAT line. The shift carried in the lane's offset was smoothed with
        # it (some 290 passes at a ramp's 18 m/s, σ ≈ 24 m) while the map's line was not: at the Hawthorne Blvd exit the
        # move that straightens the mapper's bend (22° out at the node, back within 15–45 m) was blurred away and the bend
        # came through into the lane (k −0.0087 /m at +26 m; the car −0.0054, 3.02–3.07 m/s³ — the curvature dump,
        # notes/w8-xsec3.md §1). One line for the deck and the car. On a RAMP only: there the shift is the aux move alone
        # (ramps are centred), geometry that undoes the map's slant; a freeway's own shift (placement, the median, eases
        # at 50:1) is a slow lane offset and stays in fwy_offsets' easing (σ 45 m) — taken into the centre at 12 passes
        # its 5 m samples' kinks sawed the wheel at 105 km/h (bench b1: 4.15–4.56 m/s³ at #1–#3)
        laid_c = XS.ON and os.environ.get('XSEC_LAIDC', '1') == '1' and fwy[k] and q['segs'][0]['rec']['cls'] != 'motorway' and any(abs(h_) > 1e-6 for h_ in xsh)
        if laid_c:
            N0 = normals(pts); pts = [(x + nx * h_, z + nz * h_) for (x, z), (nx, nz), h_ in zip(pts, N0, xsh)]; offs = [o - h_ for o, h_ in zip(offs, xsh)]
        _stage('map', k, pts); laid_ = [(x + nx * o, z + nz * o) for (x, z), (nx, nz), o in zip(pts, normals(pts), offs)]
        for _ in range(12): pts = [pts[0]] + [((pts[i - 1][0] + 2 * pts[i][0] + pts[i + 1][0]) / 4, (pts[i - 1][1] + 2 * pts[i][1] + pts[i + 1][1]) / 4) for i in range(1, len(pts) - 1)] + [pts[-1]]
        _stage('centre12', k, pts)
        # … and where one of the street's ways gives way to the next at a slant (a divided road's carriageway running
        # into the undivided road: the map's lines meet in a Y), eased over some 40 m either way: the lanes shift there
        # in a taper (about 60 m at 35 mph), not in an S of 25 m
        zone = set()
        for i in range(1, len(pts) - 1):
            if sidx[i] != sidx[i - 1]:
                a0 = math.atan2(pts[i][1] - pts[max(0, i - 4)][1], pts[i][0] - pts[max(0, i - 4)][0]); a1 = math.atan2(pts[min(len(pts) - 1, i + 4)][1] - pts[i][1], pts[min(len(pts) - 1, i + 4)][0] - pts[i][0])
                if abs((a1 - a0 + math.pi) % (2 * math.pi) - math.pi) > math.radians(4): zone |= set(range(max(1, i - 20), min(len(pts) - 1, i + 21)))
        for _ in range(60 if zone else 0): pts = [pts[0]] + [((pts[i - 1][0] + 2 * pts[i][0] + pts[i + 1][0]) / 4, (pts[i - 1][1] + 2 * pts[i][1] + pts[i + 1][1]) / 4) if i in zone else pts[i] for i in range(1, len(pts) - 1)] + [pts[-1]]
        # where a street's pieces differ in lanes the lane's place in it steps sideways: taken over some 60 m, as a driver drifts across
        # … but not across an island: beside one the car is in its lane, and drifts into the pocket only once past it
        for i, o in pin.items(): offs[i] = o
        vleg = q['segs'][0]['rec']['v'] if q['segs'][0]['kind'] == 'r' else 4.2       # (… and as long as the speed asks: some 5 s of driving — at 40 mph some 90 m, not the 60 m of a 25 mph street, where it pushed the car sideways at 3.5 m/s³)
        for _ in range(max(130, int(130 * (vleg / 12.0) ** 2))): offs = [offs[0]] + [pin[i] if i in pin else (offs[i - 1] + 2 * offs[i] + offs[i + 1]) / 4 for i in range(1, len(offs) - 1)] + [offs[-1]]
        if pin:                                                                    # (… and the corner that leaves at the island's end is rounded: a hand does not snap the wheel over)
            for _ in range(24): offs = [offs[0]] + [(offs[i - 1] + 2 * offs[i] + offs[i + 1]) / 4 for i in range(1, len(offs) - 1)] + [offs[-1]]
        if fwy[k] and q['segs'][0]['rec']['cls'] == 'motorway':
            _rp = seq[k - 1]['segs'][-1]['rec'] if k > 0 and seq[k - 1].get('segs') and seq[k - 1]['segs'][-1]['kind'] == 'r' else None
            _rn = seq[k + 1]['segs'][0]['rec'] if k + 1 < len(seq) and seq[k + 1].get('segs') and seq[k + 1]['segs'][0]['kind'] == 'r' else None
            sk_in = bool(XS.ON and _rp and _rp['cls'] != 'motorway' and ((_rp.get('xs') or {}).get('skip') or {}).get(1))
            sk_out = bool(XS.ON and _rn and _rn['cls'] != 'motorway' and ((_rn.get('xs') or {}).get('skip') or {}).get(0))
            offs = fwy_offsets(pts, sidx, los, before, after, [0.0] * len(xsh) if laid_c else xsh, xbd, sk_in, sk_out)
        N = normals(pts); line_k = [(x + nx * o, z + nz * o) for (x, z), (nx, nz), o in zip(pts, N, offs)]
        # (B1) Easing a kink takes the line across its inside: where that brought it nearer the kerb on its right than a car needs (KERB_ROOM from
        # its middle), it is moved back by what is missing, eased over some 15 m either way. (Each piece's own kerb, abreast of
        # the piece and 6 m on, the narrowest counts: where a lane ends the kerb steps in at the node, and a little before it.)
        if not fwy[k] and any(s_['kind'] == 'r' for s_ in segs):
            rc_ = [(s_['rec'], offset(s_['rec']['p'], s_['rec'].get('sh', 0.0)) if s_['rec'].get('sh') else s_['rec']['p']) for s_ in segs if s_['kind'] == 'r']; lack = [0.0] * len(line_k); D_ = normals(line_k)
            for i, (x, z) in enumerate(line_k):
                if i < 8 or i > len(line_k) - 9 or i in apart: continue                            # (the ends are the crossings')
                got = None
                for q_, P_ in rc_:
                    mine_ = None
                    for a_, b_ in zip(P_, P_[1:]):
                        L2 = (b_[0] - a_[0]) ** 2 + (b_[1] - a_[1]) ** 2 or 1e-9; t = ((x - a_[0]) * (b_[0] - a_[0]) + (z - a_[1]) * (b_[1] - a_[1])) / L2; e_ = 6.0 / math.sqrt(L2)
                        if (-e_ if a_ is P_[0] else -0.02) <= t <= (1 + e_ if b_ is P_[-1] else 1.02): o_ = (x - a_[0]) * D_[i][0] + (z - a_[1]) * D_[i][1] - t * ((b_[0] - a_[0]) * D_[i][0] + (b_[1] - a_[1]) * D_[i][1]); r_ = q_['hw'] - o_ if o_ > 0 else 99.0; mine_ = r_ if mine_ is None or abs(o_) < abs(q_['hw'] - mine_) else mine_   # (o_: how far right of the piece's middle: its kerb, never the median)
                    if mine_ is not None: got = mine_ if got is None or mine_ < got else got
                if got is not None and got > 0.0: lack[i] = min(max(0.0, KERB_ROOM - got), max(0.0, (x - laid_[i][0]) * D_[i][0] + (z - laid_[i][1]) * D_[i][1]))   # (… and no more than easing brought it over from its lane as laid)
            if max(lack) > 0.02:
                KERB_KEPT.append((round(line_k[lack.index(max(lack))][0]), round(line_k[lack.index(max(lack))][1]), round(max(lack), 2)))
                e_ = [max(lack[max(0, i - 9):i + 10]) for i in range(len(lack))]
                for _ in range(24): e_ = [e_[0]] + [(e_[i - 1] + 2 * e_[i] + e_[i + 1]) / 4 for i in range(1, len(e_) - 1)] + [e_[-1]]
                N_ = normals(line_k); line_k = [(x - n[0] * v, z - n[1] * v) for (x, z), n, v in zip(line_k, N_, e_)]
        # (B2) and the same on its left: the drift into a turn bay begins, eased, some metres before the median gives way to the bay
        # (Artesia Boulevard before Kingsdale Avenue: a wheel on the median's nose). Nearer a raised median than MEDIAN_ROOM the
        # line is moved back to the right by what is missing, a metre at most, eased as above.
        if not fwy[k] and any(s_['kind'] == 'r' for s_ in segs):
            if 'raised_tree' not in S:
                rs_ = [q_ for kd_, ring_, _r in S['walks'] if kd_ in (ST.MEDIAN, ST.MEDIAN_GREEN, ST.MEDIAN_MULCH) and len(ring_) > 2 for q_ in [SPolygon(ring_).buffer(0)] if not q_.is_empty]
                S['raised_tree'] = (STRtree(rs_), rs_)
            tree_, rs_ = S['raised_tree']; lack = [0.0] * len(line_k); D_ = normals(line_k)
            for i, (x, z) in enumerate(line_k):
                if i < 8 or i > len(line_k) - 9 or i in apart: continue                            # (the ends are the crossings')
                pt_ = SPoint(x, z)
                for h_ in tree_.query(pt_.buffer(MEDIAN_ROOM)):
                    q_ = rs_[int(h_)]; d_ = q_.distance(pt_)
                    if d_ >= MEDIAN_ROOM: continue
                    if d_ > 0.0:
                        n_ = shapely_near(q_, pt_)[0]
                        if (n_.x - x) * D_[i][0] + (n_.y - z) * D_[i][1] > 0.0: continue            # (on its right: not this rule's)
                    lack[i] = max(lack[i], min(1.0, MEDIAN_ROOM - d_))
            if max(lack) > 0.02:
                MEDIAN_KEPT.append((round(line_k[lack.index(max(lack))][0]), round(line_k[lack.index(max(lack))][1]), round(max(lack), 2)))
                e_ = [max(lack[max(0, i - 9):i + 10]) for i in range(len(lack))]
                for _ in range(24): e_ = [e_[0]] + [(e_[i - 1] + 2 * e_[i] + e_[i + 1]) / 4 for i in range(1, len(e_) - 1)] + [e_[-1]]
                line_k = [(x + n[0] * v, z + n[1] * v) for (x, z), n, v in zip(line_k, D_, e_)]
        _stage('centre', k, pts); _stage('lane', k, line_k)
        if STAGES[0] is not None: STAGES[0].append(('offs', k, list(offs)))
        if vleg >= 15.0 and len(line_k) > 40:                                      # at 35 mph and more the map's small kinks are eased further (some 8 m either way: a 3° kink at 40 mph pushed the car sideways at 5 m/s³); the ends stay put
            sm = list(line_k)
            for _ in range(3):
                P = [(0.0, 0.0)]
                for x, z in sm: P.append((P[-1][0] + x, P[-1][1] + z))
                sm = [((P[min(len(sm), i + 5)][0] - P[max(0, i - 4)][0]) / (min(len(sm), i + 5) - max(0, i - 4)), (P[min(len(sm), i + 5)][1] - P[max(0, i - 4)][1]) / (min(len(sm), i + 5) - max(0, i - 4))) for i in range(len(sm))]
            m = len(line_k); w = [min(1.0, max(0.0, (min(i, m - 1 - i) - 12) / 8.0)) for i in range(m)]
            w = [t * min(1.0, EASE_MOST / max(1e-6, math.hypot(s[0] - a[0], s[1] - a[1]))) for a, s, t in zip(line_k, sm, w)]   # (B3: a kink, not a bend: a ramp that turns through 105° in 20 m — Crenshaw Boulevard onto I-405 south — was cut by 3 m and more, off its deck)
            line_k = [(a[0] + (s[0] - a[0]) * t, a[1] + (s[1] - a[1]) * t) for a, s, t in zip(line_k, sm, w)]
            _stage('sm15', k, line_k)
        # … and on a freeway, where the line is straight (it turns less than 1° within the stretch eased), a kink the
        # map leaves is eased over some 2 s of driving either way: at 105 km/h a kink of 0.4° eased over 18 m pushed the
        # car sideways 0.13 m/s² on I-405 north at (3384, 3750), where a straight road gives nothing to feel (0.12)
        if vleg >= 25.0 and len(line_k) > 40:
            hb = max(5, int(round(vleg / 2.0)))                                    # (half a box of 2 m points: 3 boxes of ~2 s of driving)
            sm = list(line_k)
            for _ in range(3):
                P = [(0.0, 0.0)]
                for x, z in sm: P.append((P[-1][0] + x, P[-1][1] + z))
                sm = [((P[min(len(sm), i + hb + 1)][0] - P[max(0, i - hb)][0]) / (min(len(sm), i + hb + 1) - max(0, i - hb)), (P[min(len(sm), i + hb + 1)][1] - P[max(0, i - hb)][1]) / (min(len(sm), i + hb + 1) - max(0, i - hb))) for i in range(len(sm))]
            m = len(line_k); hd_ = [math.atan2(line_k[min(i + 1, m - 1)][1] - line_k[max(i - 1, 0)][1], line_k[min(i + 1, m - 1)][0] - line_k[max(i - 1, 0)][0]) for i in range(m)]
            tv_ = [0.0]
            for i in range(1, m): tv_.append(tv_[-1] + abs((hd_[i] - hd_[i - 1] + math.pi) % (2 * math.pi) - math.pi))
            W3 = 3 * hb
            def mask(i): turn = math.degrees(tv_[min(m - 1, i + W3)] - tv_[max(0, i - W3)]); return min(1.0, max(0.0, (1.5 - turn) / 0.5))
            w = [min(1.0, max(0.0, (min(i, m - 1 - i) - 3 * hb) / (2.0 * hb))) * mask(i) for i in range(m)]
            line_k = [(a[0] + (s[0] - a[0]) * t, a[1] + (s[1] - a[1]) * t) for a, s, t in zip(line_k, sm, w)]
            _stage('sm25', k, line_k)
        lines_.append(line_k)
        rec = q['segs'][0]['rec']
        if q['kind'] == 's': meta.append(dict(v=4.2, lo=-1.1, hi=1.1, name=''))
        else: meta.append(dict(v=rec['v'], rec=rec, name=shown(rec)))
    # join them with arcs
    line = lines_[0]; marks = [0]                                                  # marks: index in `line` where each leg begins
    for k in range(1, len(lines_)):
        def step_(A, B):                                                            # how far B begins to the side of A's end
            ta_ = unit(A[-1][0] - A[-2][0], A[-1][1] - A[-2][1]); return abs(ta_[0] * (B[0][1] - A[-1][1]) - ta_[1] * (B[0][0] - A[-1][0]))
        if fjoin[k - 1] and lens(line)[-1] > 30 and (lens(lines_[k])[-1] > 30 or (lens(lines_[k])[-1] > 12 and step_(line, lines_[k]) > 0.4)):   # (a ramp piece of 12–30 m that begins beside the last is joined by an S too, in its short way: met by a corner, the lanes of two pieces 2.3 m apart where a ramp of three lanes narrows to two, onto I-405 north from Hawthorne Blvd, stepped the car sideways)
            # An exit ramp the map begins at its freeway's middle line: its line first crosses the freeway's lanes to the
            # side it leaves by. That stretch is no lane: the ramp's line is taken from where it has crossed the car's
            # lane (its line run on), within its first 120 m — followed from the middle line, the car swung in across a
            # lane and back out where the 405 lets off for Hawthorne Blvd.
            ra = seq[k - 1]['segs'][-1]['rec'] if seq[k - 1].get('segs') and seq[k - 1]['segs'][-1]['kind'] == 'r' else None
            rb = seq[k]['segs'][0]['rec'] if seq[k].get('segs') and seq[k]['segs'][0]['kind'] == 'r' else None
            laid_ = lambda q_: XS.ON and bool((q_.get('xs') or {}).get('laid') or (q_.get('xs') or {}).get('aux') and any(abs(v_) > 0.5 for v_ in q_['xs']['aux']))   # (xsec2: a ramp laid by design at its terminal — xsec.py aux — does not cross the freeway's lanes: its line is a lane from the node; cut where its blend bends, the S was joined to a straight run-on of it, 0.5 m off the real lane — the Hawthorne Blvd exit, 3.07 m/s³)
            if ra and rb and ra['cls'] == 'motorway' and rb['cls'] != 'motorway' and not (LAID_NOCUT and laid_(rb)) and not rb.get('laid', {}).get(0):
                la_ = lens(line); q0 = at(line, la_, max(0.0, la_[-1] - 10.0))[0]; ta_ = unit(line[-1][0] - q0[0], line[-1][1] - q0[1])
                Bk = lines_[k]; lbk = lens(Bk); sd = 1 if turns[k - 1] >= 0 else -1      # (the side it leaves by: right, or left)
                off = lambda pt: sd * ((pt[0] - line[-1][0]) * -ta_[1] + (pt[1] - line[-1][1]) * ta_[0])   # (> 0: beyond the car's lane, on that side)
                if off(Bk[0]) < -1.0:
                    j = 1
                    while j < len(Bk) - 1 and lbk[j] < 120.0 and off(Bk[j]) < 0.0: j += 1
                    # … and from where it has also turned onto its own course: the bend that ends its crossing (turning back,
                    # by more than half a degree in the next 10 m) is no lane either. Begun before it, the joint's arc
                    # turned the car out to the crossing's slant (16° where I-405 lets off for Hawthorne Blvd) and the
                    # ramp's bend then threw it back the other way: 3.7 m/s³ sideways at 64 km/h.
                    hb = lambda i: math.atan2(Bk[i + 1][1] - Bk[i][1], Bk[i + 1][0] - Bk[i][0])
                    def back(i):                                                   # how far B turns back towards the car's lane in the 10 m from i (radians)
                        i2 = next((m for m in range(i, len(Bk) - 1) if lbk[m] >= lbk[i] + 10.0), None)
                        return -sd * ((hb(i2) - hb(i) + math.pi) % (2 * math.pi) - math.pi) if i2 is not None else 0.0
                    while j < len(Bk) - 2 and lbk[j] < 120.0 and lbk[-1] - lbk[j] > 40.0 and back(j) > math.radians(0.5): j += 1
                    if j < len(Bk) - 1 and lbk[j] < 120.0 and lbk[-1] - lbk[j] > 30.0: lines_[k] = Bk[j:]
            if ra and rb and ra['cls'] != 'motorway' and rb['cls'] == 'motorway' and not (LAID_NOCUT and laid_(ra)) and not ra.get('laid', {}).get(1):
                # The same where a ramp joins: the map ends it at the freeway's middle line, its last stretch across the
                # lanes. Its line ends where it reaches the car's lane (the side it joins from: turns), and before the bend
                # that leads it across (turning away from its side by more than half a degree in 10 m). Where the ramp from
                # I-405 north joins I-105 west, that bend and then the joint's arc back made 3.8 m/s³ at 40 km/h.
                Bk = lines_[k]; lbk = lens(Bk); q1 = at(Bk, lbk, min(10.0, lbk[-1]))[0]; tb_ = unit(q1[0] - Bk[0][0], q1[1] - Bk[0][1]); sd = 1 if turns[k - 1] >= 0 else -1
                off = lambda pt: sd * ((pt[0] - Bk[0][0]) * -tb_[1] + (pt[1] - Bk[0][1]) * tb_[0])   # (> 0: on the ramp's own side of the car's lane)
                la_ = lens(line); m0 = min(marks[-1], len(line) - 1)
                ha = lambda i: math.atan2(line[i + 1][1] - line[i][1], line[i + 1][0] - line[i][0])
                def away(i, d=10.0):                                               # how far the line turns away from its side in the d metres before i (radians)
                    i0 = next((m for m in range(i, m0 - 1, -1) if la_[m] <= la_[i] - d), None)
                    return -sd * ((ha(min(i, len(line) - 2)) - ha(i0) + math.pi) % (2 * math.pi) - math.pi) if i0 is not None else 0.0
                if off(line[-1]) < -1.0 and away(len(line) - 1, 30.0) > math.radians(2.0):   # (only a line that bends across: where the car merely keeps a lane further over, nothing is cut)
                    j = len(line) - 1
                    while j > m0 and la_[-1] - la_[j] < 120.0 and off(line[j]) < 0.0: j -= 1
                    while j > m0 and la_[j] - la_[m0] > 40.0 and away(j) > math.radians(0.5): j -= 1
                    if j > m0 and la_[j] - la_[m0] > 30.0: line = line[:j + 1]
            la, lb = lens(line), lens(lines_[k]); short = lb[-1] < 40.0 or la[-1] - la[min(marks[-1], len(la) - 1)] < 40.0   # (a piece too short for an S of its own on either side)
            vj = max(meta[k - 1].get('v', 10.0), meta[k].get('v', 10.0) if k < len(meta) else 10.0)   # (at speed a longer S: some 2.5 s of driving on either side)
            Da, Db = straight_cuts(line, la, lines_[k], lb, max(70.0, 2.5 * vj), max(70.0, 2.5 * vj), max(30.0, 2.5 * vj), short)
            ra_ = seq[k - 1]['segs'][-1]['rec'] if seq[k - 1].get('segs') and seq[k - 1]['segs'][-1]['kind'] == 'r' else None; rb_ = seq[k]['segs'][0]['rec'] if seq[k].get('segs') and seq[k]['segs'][0]['kind'] == 'r' else None
            if XS.ON and ra_ and rb_ and (ra_['cls'] == 'motorway') != (rb_['cls'] == 'motorway') and any(q['cls'] != 'motorway' and (any(abs(v) > 0.5 for v in (q.get('xs') or {}).get('aux') or ()) or q.get('laid', {}).get(1 if q is ra_ else 0)) for q in (ra_, rb_)):
                # (xsec, round 7) a terminal laid by design (xsec.py aux): at the node the ramp's lanes ARE the freeway's
                # outer lanes, side by side up to the nose — so the car does not cut across the gore: an entrance's S lies
                # wholly on the freeway after the node (A cut back 5 m), an exit's wholly on the freeway before it (B cut
                # 5 m): the car keeps the lane the ramp's lane becomes (bake: 18 routes over the gore of the S12 merge)
                L0 = 2.0 * max(70.0, 2.5 * vj)
                # (… and where the ramp's lane is not yet tangent to the freeway's at the node — the aux lane's ease ends there —
                # the S begins back on the side-by-side stretch, short of the nose — the paving is one there —: 5 m left a
                # kink, the wheel sawn at 4.1 m/s³ at the S12 merge)
                jn = seq[k]['segs'][0]['nd'][0] if seq[k].get('segs') else None; jx = W.xz.get(jn) if jn else None; back = 5.0
                for Tm in TERMINALS:
                    if jx and Tm.get('nose') and math.hypot(Tm['node'][0] - jx[0], Tm['node'][1] - jx[1]) < 1.0 and Tm['ramp']['way'].split('#')[0] in (ra_['id'].split('#')[0], rb_['id'].split('#')[0]):
                        back = 5.0                                               # (tried: back to 8 m short of the nose — bake t4: the S cut over the gore at the Inglewood Ave and I-105 entrances north; left at 5 m)
                Da, Db = (min(back, 0.45 * (la[-1] - la[min(marks[-1], len(la) - 1)])), min(L0, 0.45 * lb[-1])) if rb_['cls'] == 'motorway' else (min(L0, 0.45 * (la[-1] - la[min(marks[-1], len(la) - 1)])), min(back, 0.45 * lb[-1]))
                # (xsec2) where xsec.py laid the ramp's lane as the freeway's line offset for a side-by-side stretch as long
                # as the lane change needs (xs['side']: an entrance's before its node, an exit's after it), the S lies THERE,
                # on that stretch — both lanes paved side by side, the auxiliary lane — and 5 m into the freeway's side:
                # laid on the freeway past an entrance's node it ran off the freeway's deck (no lane beside there) — bake n1,
                # the Inglewood Ave entrance north, 78 wheels on no deck and 3.75 m/s³
                rmp = ra_ if rb_['cls'] == 'motorway' else rb_; sl = ((rmp.get('xs') or {}).get('side') or {}).get(1 if rmp is ra_ else 0)
                if sl:
                    la0 = la[-1] - la[min(marks[-1], len(la) - 1)]
                    Da, Db = (min(sl, 0.9 * la0), min(5.0, 0.45 * lb[-1])) if rmp is ra_ else (min(5.0, 0.45 * la0), min(sl, 0.9 * lb[-1]))
                    # (xsec3) … and the S keeps the length the jerk limit asks at the ramp's speed (60·d·v³/L³ ≤ AUX_J, d a lane):
                    # where the ramp's piece before it is shorter (an earlier S where two ramps join took the rest — the
                    # Inglewood Ave entrance north: 24 m for 3.66 m, k ±0.02 /m, 3.6 m/s³ at 35 km/h), what it lacks is taken
                    # on the freeway's side of the node over the lane the map adds there (an exit: drops), as far as that way
                    # runs and on into the first half of its taper (50:1, HDM 504.2(3): the lane narrows 0.07 m in a metre, the car
                    # moves in faster than that) — 50 m left 3.85 m/s³ at 60 km/h there
                    fw_ = rb_ if rmp is ra_ else ra_; vr_ = rmp.get('v') or 18.0; need_ = (60.0 * XS.L * vr_ ** 3 / XS.AUX_J) ** (1 / 3)
                    oth_ = [q_ for q_ in at_end[jn] if q_ is not fw_ and q_['cls'] == 'motorway'] if jn else []
                    if Da + Db < need_ and oth_ and fw_['xs']['tw'] > max(q_['xs']['tw'] for q_ in oth_) + 1.0:
                        if rmp is ra_: Db = max(Db, min(need_ - Da, fw_['cl'][-1] + 0.5 * XS.RATIO * XS.L, 0.45 * lb[-1]))
                        else: Da = max(Da, min(need_ - Db, fw_['cl'][-1] + 0.5 * XS.RATIO * XS.L, 0.45 * la0))
                        XS.AUDIT['xsec: S taken on past the node over the lane the map adds or drops'] += 1
                # (w41) a ramp laid as it was seen: its line begins beside the car's lane and leaves at its own slant. An exit's S lies about where that slant, run
                # back, comes out of the middle of the car's lane — the car goes straight on into the ramp —, an entrance's from the ramp's end over the lane that runs on beside
                if rmp.get('laid', {}).get(1 if rmp is ra_ else 0):
                    if rmp is ra_: Da, Db = min(5.0, 0.45 * la[-1]), min(max(100.0, 4.5 * vj), 0.45 * lb[-1])
                    else:
                        ta_, qa_ = unit(line[-1][0] - at(line, la, max(0.0, la[-1] - 10.0))[0][0], line[-1][1] - at(line, la, max(0.0, la[-1] - 10.0))[0][1]), at(lines_[k], lb, min(lb[-1], 25.0))[0]; q0_ = lines_[k][0]
                        o0_ = abs((q0_[0] - line[-1][0]) * -ta_[1] + (q0_[1] - line[-1][1]) * ta_[0]); o1_ = abs((qa_[0] - line[-1][0]) * -ta_[1] + (qa_[1] - line[-1][1]) * ta_[0]); back_ = o0_ / max(0.02, (o1_ - o0_) / min(lb[-1], 25.0))
                        Da, Db = min(back_ + max(35.0, 1.6 * vj), 0.45 * (la[-1] - la[min(marks[-1], len(la) - 1)])), min(8.0, 0.45 * lb[-1])
            # The S lies where the two pieces' pavements are one: where it runs more than 0.8 m off the union of the
            # pavements of the pieces it joins (theirs, the legs before and after, and the ways that meet them at their
            # ends), it is moved on — cut back less along A, laid further along B — to the first that keeps within 0.5 m
            # of them (or, if none does, the one that keeps nearest). Laid back from the merge onto I-405 north over the
            # ramps' own last pieces, the S of 70 m crossed the gore by 1.1–2 m and the loop's parapet from Hawthorne Blvd.
            _stage('cutA', k, line); _stage('cutB', k, lines_[k])
            if STAGES[0] is not None: STAGES[0].append(('DaDb', k, [(Da, Db)]))
            cand = blend(line, lines_[k], Da, Db, vj * vj / 1.5); worst = pav_off(cand[0][BLEND_S[0]:BLEND_S[1] + 1], k)
            if os.environ.get('SDBG'): print('  S at leg', k, 'Da %.0f Db %.0f worst %.2f jerk~ %.1f' % (Da, Db, worst, s_jerk(cand[0], BLEND_S, vj)), 'A end', tuple(round(v) for v in line[-1]))
            if worst > 0.8:
                # (… and of those that keep within 0.5 m, the one whose sideways push changes most gently — the S moved up
                # against the loop's own bend swung the car from its right into a left at 7 m/s³)
                fits, best_ = [], (worst, cand)
                for fa, fb in [(fa, fb) for fa in (1.0, 0.85, 0.7, 0.55, 0.4, 0.3, 0.2) for fb in (1.0, 1.3, 1.6, 2.0, 2.5)]:
                    c2 = blend(line, lines_[k], max(5.0, Da * fa), Db * fb, vj * vj / 1.5); w2 = pav_off(c2[0][BLEND_S[0]:BLEND_S[1] + 1], k)
                    if w2 <= 0.5: fits.append((s_jerk(c2[0], BLEND_S, vj), w2, fa, fb, c2))
                    if w2 < best_[0]: best_ = (w2, c2)
                cand = min(fits, key=lambda q: q[0])[4] if fits else best_[1]
                if os.environ.get('SDBG'): print('   → %s' % (('jerk~ %.1f worst %.2f fa %.2f fb %.1f' % min(fits, key=lambda q: q[0])[:4]) if fits else 'none fits: %.2f' % best_[0]))
            line, at_b = cand; marks.append(at_b); _stage('blend', k, line); continue
        # straight on along the same street, from one piece of it to the next, where their lanes do not meet (one
        # piece has more lanes, or is a carriageway of its own): the car drifts across in an S over some 25–60 m,
        # instead of stepping sideways (or back) at the seam
        A, B = line, lines_[k]; ta = unit(A[-1][0] - A[-2][0], A[-1][1] - A[-2][1]); tb = unit(B[1][0] - B[0][0], B[1][1] - B[0][1])
        if slip[k - 1] and ta[0] * tb[0] + ta[1] * tb[1] > math.cos(math.radians(25)):
            # (B1) … and it is left for where its line has come across to the car's lane: the map begins it at the street's own
            # line, on the far side of that lane, and an S laid from there swung the car out the other way first
            off_ = lambda pt: slip[k - 1] * ((pt[0] - A[-1][0]) * -ta[1] + (pt[1] - A[-1][1]) * ta[0]); cb_ = lens(B)
            j = next((i for i in range(len(B)) if off_(B[i]) >= 0.0), None)
            if j and cb_[j] < 90.0 and cb_[-1] - cb_[j] > 15.0:
                ah_ = (B[j][0] - A[-1][0]) * ta[0] + (B[j][1] - A[-1][1]) * ta[1]
                if ah_ > 0.5: A = line = line + [(A[-1][0] + ta[0] * ah_, A[-1][1] + ta[1] * ah_)]
                B = lines_[k] = B[j:]; tb = unit(B[1][0] - B[0][0], B[1][1] - B[0][1])
        if ta[0] * tb[0] + ta[1] * tb[1] > math.cos(math.radians(25)):
            ex, ez = B[0][0] - A[-1][0], B[0][1] - A[-1][1]; side = abs(ta[0] * ez - ta[1] * ex); ahead = ta[0] * ex + ta[1] * ez
            if (side > 0.4 or ahead < -0.5) and lens(A)[-1] > 30 and lens(B)[-1] > 30:
                # (A is cut back no further than its last piece goes — not into the turn before it — and B takes
                # the rest: the S is as long either way)
                vj = max(meta[k - 1].get('v', 10.0), meta[k].get('v', 10.0))   # (at speed a longer S)
                la = lens(A); lb = lens(B); D = max(25.0, min(max(60.0, 2.5 * vj), 20.0 + 12.0 * side)); Da = min(D, 0.45 * (la[-1] - la[min(marks[-1], len(la) - 1)]))
                wa = seq[k - 1]['segs'][-1]['rec']['w'] if seq[k - 1].get('segs') and seq[k - 1]['segs'][-1]['kind'] == 'r' else 0.0
                wb = seq[k]['segs'][0]['rec']['w'] if seq[k].get('segs') and seq[k]['segs'][0]['kind'] == 'r' else 0.0
                if wa and wb and wb > wa + 1.0: Da = 5.0                          # (a piece widening into a lane more: the car moves over once it is there)
                elif wa and wb and wa > wb + 1.0: Da = min(2 * D - 5.0, 0.45 * (la[-1] - la[min(marks[-1], len(la) - 1)]))   # (narrowing: it is over before)
                # (… and only as far as either runs on in the direction of the joint: an S laid into a piece that
                # bends away — a ramp curving up onto its freeway — bowed outwards by metres)
                widen, narrow = wa and wb and wb > wa + 1.0, wa and wb and wa > wb + 1.0
                Da, Db = straight_cuts(A, la, B, lb, Da, 2 * D - Da, 5.0, False, 5.0)   # (on a street only as far as each piece runs straight: an S laid into a bend bowed out by metres, onto the walk)
                line, at_b = blend(A, B, Da, Db, max(13.0, vj * vj / 1.5)); marks.append(at_b); continue   # (where the pieces meet at an angle, an arc for the street's speed: 1.5 m/s² sideways)
        slow = 'manual' in seq[k - 1] or 'manual' in seq[k] or seq[k - 1].get('kind') == 's' or seq[k].get('kind') == 's'
        r = 5.0 if slow else (6.5 if turns[k - 1] > 0 else 13.0)
        ua = unit(line[-1][0] - line[-2][0], line[-1][1] - line[-2][1]); ub = unit(lines_[k][1][0] - lines_[k][0][0], lines_[k][1][1] - lines_[k][0][1])
        if not slow and k - 1 < len(slip) and slip[k - 1]:                          # (B1: onto a slip road: its arc begins no more than 8 m before the two lines cross — a wide one cut the median's end)
            c_ = max(-1.0, min(1.0, ua[0] * ub[0] + ua[1] * ub[1])); r = max(r, min(meta[k - 1].get('v', 10.0) ** 2 / 1.5, 8.0 / max(1e-3, math.tan(math.acos(c_) / 2))))
        elif not slow and turns[k - 1] == 0 and ua[0] * ub[0] + ua[1] * ub[1] > math.cos(math.radians(25)):   # (straight on where the street's pieces meet a few degrees apart: an arc for the street's speed, 1.5 m/s² sideways, as far as there is room — not a corner)
            vj = max(meta[k - 1].get('v', 10.0), meta[k].get('v', 10.0)); r = max(r, vj * vj / 1.5)
        n0 = len(line); line = cornered(line, lines_[k], r); marks.append(min(len(line) - 1, max(0, n0 - 1)))
    raw = resample(line, 0.5); _stage('joined', -1, raw)
    for _ in range(10):                                                            # take the kinks out; the ends stay put
        raw = [raw[0]] + [((raw[i - 1][0] + 2 * raw[i][0] + raw[i + 1][0]) / 4, (raw[i - 1][1] + 2 * raw[i][1] + raw[i + 1][1]) / 4) for i in range(1, len(raw) - 1)] + [raw[-1]]
    raw = mended(raw, spec.get('mend')); _stage('raw10', -1, raw)
    # which leg a point belongs to: the nearest leg's own line
    def leg_of(pt, hint):
        best = None
        for k in range(max(0, hint - 1), min(len(lines_), hint + 3)):
            for i in range(0, len(lines_[k]) - 1):
                ax, az = lines_[k][i]; bx, bz = lines_[k][i + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
                t = max(0.0, min(1.0, ((pt[0] - ax) * (bx - ax) + (pt[1] - az) * (bz - az)) / L2)); d = math.hypot(ax + (bx - ax) * t - pt[0], az + (bz - az) * t - pt[1])
                if best is None or d < best[0] - 1e-6: best = (d, k)
        return best[1]
    lgrid = {}                                                                     # (a leg's segments by 25 m square: the nearest is looked for among a few)
    for k, ln in enumerate(lines_):
        for i in range(len(ln) - 1):
            (ax, az), (bx, bz) = ln[i], ln[i + 1]
            for gx in range(int((min(ax, bx) - 30) // 25), int((max(ax, bx) + 30) // 25) + 1):
                for gz in range(int((min(az, bz) - 30) // 25), int((max(az, bz) + 30) // 25) + 1): lgrid.setdefault((gx, gz), []).append((k, i))
    def leg_of(pt, hint):
        best = None
        for k, i in lgrid.get((int(pt[0] // 25), int(pt[1] // 25)), ()):
            if not (hint - 1 <= k < hint + 3): continue
            ax, az = lines_[k][i]; bx, bz = lines_[k][i + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
            t = max(0.0, min(1.0, ((pt[0] - ax) * (bx - ax) + (pt[1] - az) * (bz - az)) / L2)); d = math.hypot(ax + (bx - ax) * t - pt[0], az + (bz - az) * t - pt[1])
            if best is None or d < best[0] - 1e-6 or (abs(d - best[0]) <= 1e-6 and k < best[1]): best = (d, k)
        return best[1] if best else hint
    def legs_of(pts):
        out, hint = [], 0
        for pt in pts: hint = max(hint, leg_of(pt, hint)); out.append(hint)
        return out
    # The lane's line is not yet a path a car can keep: it is the map's line, with the map's small kinks, and its arcs
    # begin at once. So a car is driven along it here (drive_line), and what its back axle traces is the route.
    rl = lens(raw); rleg = legs_of(raw); n = len(raw)
    # How far the joined line is ever outside the pavement of the streets it goes along (each street's half width
    # from its middle line, by the map, of the leg it is on and the legs either side, and of the streets that begin or
    # end where theirs do: a freeway's next way, where the map begins its exit ramp at the freeway's middle line and the
    # car keeps to the outer lane until the ramp leaves): an arc into a turn and an S between lanes keep within it.
    # places/south-bay/checks.mjs holds the route to that. (An S made of straight lines run on from its ends swung 10 m
    # out over the grass between two ramps, and no other check saw it.)
    rgrid = {}
    for k, q in enumerate(seq):
        recs = {}
        for s in q.get('segs', []):
            recs[id(s['rec'])] = s['rec']
            if s['kind'] == 'r':
                for nd_ in (s['rec']['nd'][0], s['rec']['nd'][-1]):
                    for q_ in at_end[nd_]: recs[id(q_)] = q_
        for rec_ in recs.values():
            P, hw_ = rec_['p'], (XS.reach(rec_) if rec_.get('xs') else rec_.get('hw', 3.0))   # (freeway: its lanes where xsec.py lays them)
            if rec_.get('sh'): P = offset(P, rec_['sh'])                         # (round 7, oneway: a one-way roadway laid sh off its line — its pavement is there)
            for i in range(len(P) - 1):
                (ax, az), (bx, bz) = P[i], P[i + 1]
                for gx in range(int((min(ax, bx) - 30) // 25), int((max(ax, bx) + 30) // 25) + 1):
                    for gz in range(int((min(az, bz) - 30) // 25), int((max(az, bz) + 30) // 25) + 1): rgrid.setdefault((gx, gz), []).append((k, ax, az, bx, bz, hw_))
    def outside_at(pt, k):
        best = None
        for kk, ax, az, bx, bz, hw_ in rgrid.get((int(pt[0] // 25), int(pt[1] // 25)), ()):
            if not (k - 1 <= kk <= k + 1): continue
            d, _ = ST.seg_dist(pt, (ax, az), (bx, bz)); best = d - hw_ if best is None else min(best, d - hw_)
        return 0.0 if best is None else min(best, -in_merge(*pt)) if best > 0.0 else best   # (a part drawn by hand has no street of the map's) (B3: … nor is a line outside that lies on the paving where two roadways become one street)
    outside = max([(outside_at(raw[i], rleg[i]), rl[i]) for i in range(0, n, 2) if 'manual' not in seq[rleg[i]]] or [(0.0, 0.0)])   # (not on a part drawn by hand: a garage's floors, a hotel's lot)
    rh = [math.atan2(raw[min(i + 4, n - 1)][1] - raw[max(i - 4, 0)][1], raw[min(i + 4, n - 1)][0] - raw[max(i - 4, 0)][0]) for i in range(n)]
    vref = []
    for i in range(n):
        a, b = max(0, i - 4), min(n - 1, i + 4); k = abs((rh[b] - rh[a] + math.pi) % (2 * math.pi) - math.pi) / max(1e-6, rl[b] - rl[a])
        vref.append(min(meta[rleg[i]]['v'], math.sqrt(1.9 / max(1e-4, k))))
    for i in range(n - 2, -1, -1): vref[i] = min(vref[i], math.sqrt(vref[i + 1] ** 2 + 2 * 1.7 * (rl[i + 1] - rl[i])))
    for i in range(1, n): vref[i] = min(vref[i], math.sqrt(vref[i - 1] ** 2 + 2 * 1.45 * (rl[i] - rl[i - 1])) if i > 1 else vref[i])
    sim, on, stray = drive_line(raw, rl, vref)
    _stage('sim', -1, [(x, z) for x, z, _, _ in sim])
    if os.environ.get('STRAYS'):                                                   # (STRAYS=1: where the driven path leaves the lane's line by more than 1.2 m, printed)
        runs = []
        for dev, sp, x, z in STRAY_AT[1:]:
            if runs and sp - runs[-1][1] < 5: runs[-1] = (max(runs[-1][0], dev), sp, runs[-1][2], runs[-1][3], runs[-1][4] if runs[-1][0] >= dev else (x, z))
            else: runs.append((dev, sp, sp, 0, (x, z)))
        print(' strays of', spec['id'], 'worst', STRAY_AT[0], 'stretches', [(r[0], r[2], r[1], r[4]) for r in runs][:20], flush=True)
    if spec.get('dbg') is not None: spec['dbg'].update(seq=seq, lines=lines_, raw=raw, turns=turns, fjoin=fjoin, sim=sim)   # for tools that look into a route
    p = [(x, z) for x, z, th, k in sim]; th = [q[2] for q in sim]; kap = [q[3] for q in sim]
    cl = lens(p); PM = 2                                                           # points to a metre
    # Where the street is straight: for 20 m either way — or, faster, for 2 s of driving either way — the lane's line
    # turns by no more than 0.6° all told (so not where it changes lane either: at 100 km/h a change of lane is spread
    # over 150 m, and 20 m of it hardly turn). There a car's wheel is held still — places/south-bay/checks.mjs holds the
    # drive to that.
    tv = [0.0]
    for i in range(1, n): tv.append(tv[-1] + abs((rh[i] - rh[i - 1] + math.pi) % (2 * math.pi) - math.pi))
    hw = [max(40, int(round(4 * vref[i]))) for i in range(n)]                       # (points: two to a metre)
    calm = [i >= hw[i] and i + hw[i] < n and tv[i + hw[i]] - tv[i - hw[i]] < math.radians(0.6) for i in range(n)]
    straight, i = [], 0
    while i < n:
        if not calm[i]: i += 1; continue
        j2 = i
        while j2 + 1 < n and calm[j2 + 1]: j2 += 1
        if rl[j2] - rl[i] >= 40:                                                    # … in the path's own metres; at a freeway's speed (over 20 m/s) less a second's driving at either end (coming out of a bend the wheel is still being given back)
            a = next(k for k in range(len(on)) if on[k] >= rl[i]); b = next(k for k in range(len(on) - 1, -1, -1) if on[k] <= rl[j2])
            sa, sb = cl[a] + (vref[i] if vref[i] > 20 else 0.0), cl[b] - (vref[j2] if vref[j2] > 20 else 0.0)
            if sb - sa >= 40: straight.append([round(sa, 1), round(sb, 1)])
        i = j2 + 1
    legi = legs_of(p)
    # Heights. A part drawn by hand may climb (the floors of a parking structure): the path's points take its heights in
    # the order they come — such a part lies over itself in plan, level above level — and where the slope changes the
    # height is eased over some 6 m, as a floor is rounded where a ramp begins.
    yy = [0.0] * len(p)
    for which, ys in ((0, spec.get('head_y')), (len(seq) - 1, spec.get('tail_y'))):
        if not ys: continue
        M = seq[which]['manual']; j = 0; assert len(M) == len(ys)
        for i, pt in enumerate(p):
            if legi[i] != which: continue
            best = None
            for k in range(j, min(len(M) - 1, j + 14)):
                dist, t = ST.seg_dist(pt, M[k], M[k + 1])
                if best is None or dist < best[0] - 1e-9: best = (dist, k, t)
            _, j, t = best; yy[i] = ys[j] + (ys[j + 1] - ys[j]) * t
    # … and where the route runs on a structure (a freeway, a ramp, a street's bridge: heights.py, guessed), its deck's
    def deck(pt, segs, near):
        """the structure among segs nearest pt: (distance, where along it, its road, its segment, whether pt lies beyond its first or last point)"""
        best = None
        for s in segs:
            rec = s['rec']
            if s['kind'] != 'r' or not rec.get('hp'): continue
            P, cl0 = rec['p'], rec['cl']; k0 = near.get(rec['id'], None); rng = range(len(P) - 1) if k0 is None else range(max(0, k0 - 6), min(len(P) - 1, k0 + 7))
            for kk in rng:
                dd, t = ST.seg_dist(pt, P[kk], P[kk + 1])
                if best is None or dd < best[0]: best = (dd, cl0[kk] + (cl0[kk + 1] - cl0[kk]) * t, rec, kk, (kk == 0 and t <= 0.0) or (kk == len(P) - 2 and t >= 1.0))
        return best
    # A leg's ends are not where its road's are: the turn's arc and the joins cut the corner, so the path is already on
    # the next leg's road before its own leg ends, or still on the last one's after. Within 30 m of where a leg begins
    # or ends, then, the neighbouring leg's structure is looked at too: a point beyond its own road's end takes the
    # deck it lies along, and a point of a street on the ground that lies on a ramp's deck (within its half width)
    # takes the ramp's height — no step of half a metre where a street turns onto a ramp or one ramp runs on as the next.
    near_, nearx = {}, {}                                                          # (a road's segment nearest the last point: looked for near it)
    found = [False] * len(p)
    bnd = [i for i in range(1, len(p)) if legi[i] != legi[i - 1]]; bi = 0
    for i, pt in enumerate(p):
        q = seq[legi[i]]
        if 'manual' in q: continue
        best = deck(pt, q['segs'], near_)
        mine = best is not None and best[0] < max(15.0, best[2]['hw'] + 5.0)
        if mine: near_[best[2]['id']] = best[3]
        if not mine or best[4]:
            while bi < len(bnd) and cl[bnd[bi]] < cl[i] - 30.0: bi += 1
            for b in bnd[bi:]:
                if cl[b] > cl[i] + 30.0: break
                for k in (legi[b - 1], legi[b]):
                    if k == legi[i] or 'manual' in seq[k]: continue
                    alt = deck(pt, seq[k]['segs'], nearx.setdefault((k, b), {}))
                    if alt is None or alt[4]: continue
                    if alt[0] < (max(15.0, alt[2]['hw'] + 5.0) if mine else alt[2]['hw'] + 0.5):
                        nearx[(k, b)][alt[2]['id']] = alt[3]
                        if not mine or best[4]: best, mine = alt, True
        if mine: yy[i] = HT.height(best[2]['hp'], best[1]); found[i] = True
    # where the path crosses from one structure's line to the next's (merging, a lane or two out from either) and
    # neither is near enough: its height runs on from the one to the other, not down to the ground and back
    i = 0
    while i < len(p):
        if found[i] or yy[i]: i += 1; continue
        j = i
        while j < len(p) and not found[j] and not yy[j]: j += 1
        if 0 < i and j < len(p) and found[i - 1] and found[j] and cl[j] - cl[i - 1] < 120.0:
            for k in range(i, j): yy[k] = yy[i - 1] + (yy[j] - yy[i - 1]) * (cl[k] - cl[i - 1]) / (cl[j] - cl[i - 1])
        i = j
    if spec.get('dbg') is not None: spec['dbg'].update(yraw=list(yy), found=list(found), legi=list(legi), p=list(p), cl=list(cl))
    if any(yy):
        for _ in range(2):                                                           # (past either end the slope there goes on: over a window cut short, a route that begins on a freeway's slope began level, a bend at its fourth metre)
            q_ = [2 * yy[0] - v for v in yy[6:0:-1]] + yy + [2 * yy[-1] - v for v in yy[-2:-8:-1]]; yy = [sum(q_[i:i + 13]) / 13 for i in range(len(yy))]
    lim, band = [], []
    for i, k in enumerate(legi):
        m = meta[k]
        if not lim or lim[-1][1] != round(m['v'], 1): lim.append([round(cl[i], 1), round(m['v'], 1)])
    # the room a hand on the wheel has: how far left and right of the line the car's middle may go
    for i, pt in enumerate(p):
        m = meta[legi[i]]
        if 'rec' not in m: lo, hi = m['lo'], m['hi']
        else:
            rec = m['rec']; q = seq[legi[i]]; best = None
            for s in q['segs']:
                for a in range(len(s['p']) - 1):
                    ax, az = s['p'][a]; bx, bz = s['p'][a + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
                    t = max(0.0, min(1.0, ((pt[0] - ax) * (bx - ax) + (pt[1] - az) * (bz - az)) / L2)); cx, cz = ax + (bx - ax) * t, az + (bz - az) * t
                    d = math.hypot(cx - pt[0], cz - pt[1])
                    if best is None or d < best[0]: f = unit(bx - ax, bz - az); rt = right(f); best = (d, (pt[0] - cx) * rt[0] + (pt[1] - cz) * rt[1], s['rec'])
            off, rec = best[1], best[2]; off -= rec.get('sh', 0.0)                 # (round 7, oneway: from the middle of its lanes)
            lo = (-rec['hw'] + 1.2 if rec['oneway'] else 1.1) - off; hi = rec['hw'] - 1.2 - off - (rec.get('park', 0.0) if any(c in 'pq' for c, _ in rec['prof']) else 0.0)   # (not in among the parked cars)
            lo, hi = min(lo, -0.2), max(hi, 0.2)
        if not band or abs(band[-1][1] - lo) > 0.25 or abs(band[-1][2] - hi) > 0.25: band.append([round(cl[i], 1), round(lo, 2), round(hi, 2)])
    # signals and stop signs on the way: where the arm we come in along has its limit line (streets.py), there the bumper stops
    ctl = []
    for (kind, wid), nd in legs:
        if kind != 'r': continue
        rec = rid[wid]
        for a, n in zip(nd, nd[1:]):
            if n not in S['jat']: continue
            k = rec['nd'].index(n); sgn = -1 if rec['nd'].index(a) < k else 1      # the arm leaves the crossing this way along the road's own line
            l = S['legat'].get((rec['ri'], k, sgn))
            if l is None or l['stopd'] is None: continue
            j = l['j']; (qx, qz), i = at(rec['p'], rec['cl'], rec['cl'][k] + sgn * l['stopd'])
            f = unit(rec['p'][i + 1][0] - rec['p'][i][0], rec['p'][i + 1][1] - rec['p'][i][1]); u = (-f[0] * sgn, -f[1] * sgn)   # the way we travel
            over = lambda i: (p[i][0] - qx) * u[0] + (p[i][1] - qz) * u[1]            # how far past the line a point of the path is
            c = next((i for i in range(1, len(p)) if math.hypot(p[i][0] - qx, p[i][1] - qz) < 25 and over(i - 1) <= 0 < over(i) and math.cos(th[i]) * u[0] + math.sin(th[i]) * u[1] > 0.5), None)
            if c is None: continue
            if ctl and ctl[-1][2] == j['sig'] and cl[c] - ctl[-1][0] < 60: continue    # (the same crossing again)
            # the path is the back axle's and the bumper is 3.75 m ahead of it: it stops half a metre short of the line
            cross = cl[c - 1] + (cl[c] - cl[c - 1]) * -over(c - 1) / max(1e-9, over(c) - over(c - 1))
            if cross < 4.25: continue                                               # (w45: he pulls out from the kerb right at the line, his bumper past it: Fashion Way before Del Amo's drive)
            at_stop = cross - 4.25; bx, bz = at(p, cl, at_stop)[0]; bump = (bx + u[0] * 3.75 - qx) * u[0] + (bz + u[1] * 3.75 - qz) * u[1]
            assert -0.8 < bump < -0.05, ('the car would not stop at the line', spec['id'], round(at_stop, 1), round(bump, 2))
            ctl.append([round(at_stop, 1), 0 if j['signal'] else 1, j['sig'], 0 if abs(u[1]) >= abs(u[0]) else 1])
    # a gate on a part drawn by hand (the arm at a parking structure's portal): the bumper stops half a metre short of it
    for gx, gz in spec.get('gates', ()):
        c = next((i for i in range(1, len(p)) if abs(p[i][1] - gz) < 2.0 and (p[i - 1][0] - gx) * (p[i][0] - gx) <= 0 and yy[i] < 0.5), None)
        assert c is not None, ('the path does not pass a gate', spec['id'], gx, gz)
        ctl.append([round(cl[c] - 4.25, 1), 2, 0, 0])
    # a signal that governs this path where the map's crossing gives it no limit line (a centre's way in that a crossing's
    # signal governs too, some metres before the crossing's own point; a ramp's end at a street — streets.py stops
    # nobody on a ramp): the bumper stops half a metre short of each point given, for the nearest crossing's signal
    for sx, sz in spec.get('signals', ()):
        ahead = lambda i: (p[i][0] - sx) * math.cos(th[i]) + (p[i][1] - sz) * math.sin(th[i])
        c = next((i for i in range(1, len(p)) if math.hypot(p[i][0] - sx, p[i][1] - sz) < 9.0 and ahead(i - 1) <= 0 < ahead(i)), None)
        assert c is not None, ('the path does not pass a signal it was given', spec['id'], sx, sz)
        j = min((q for q in S['junctions'] if q['signal']), key=lambda q: math.hypot(q['p'][0] - sx, q['p'][1] - sz))
        assert math.hypot(j['p'][0] - sx, j['p'][1] - sz) < 60.0, ('no signal near a point said to be governed by one', spec['id'], sx, sz)
        ctl.append([round(cl[c] - 4.25, 1), 0, j['sig'], 0 if abs(math.sin(th[c])) >= abs(math.cos(th[c])) else 1])
    for sx, sz, hx_, hz_ in spec.get('mouths', ()):                                # (E: a car park's mouths at a signal: whichever he drives out by)
        ahead = lambda i: (p[i][0] - sx) * hx_ + (p[i][1] - sz) * hz_
        c = next((i for i in range(1, len(p)) if math.hypot(p[i][0] - sx, p[i][1] - sz) < 5.0 and ahead(i - 1) <= 0 < ahead(i) and math.cos(th[i]) * hx_ + math.sin(th[i]) * hz_ > 0.5), None)
        if c is None: continue
        j = min((q for q in S['junctions'] if q['signal']), key=lambda q: math.hypot(q['p'][0] - sx, q['p'][1] - sz))
        if cl[c] > 6.0: ctl.append([round(cl[c] - 4.25, 1), 0, j['sig'], 0 if abs(math.sin(th[c])) >= abs(math.cos(th[c])) else 1])
    # the turns, for the indicators: where the heading swings more than 35°
    hd, W12 = th, 12 * PM                                                          # 12 m of line
    tl, i = [], 0
    while i < len(p) - W12:
        dh = hd[min(i + W12, len(p) - 1)] - hd[i]
        if abs(dh) > math.radians(22):
            j2 = i
            while j2 < len(p) - W12 and abs(hd[j2 + W12] - hd[j2]) > math.radians(8): j2 += 1
            tot = hd[min(j2 + W12, len(p) - 1)] - hd[i]
            lead = 38.0 if meta[legi[i]]['v'] > 6.0 else 9.0                         # (some three seconds before the wheel turns: 38 m on a street, a few metres at a walk)
            if abs(tot) > math.radians(35): tl.append([round(max(tl[-1][1] if tl else 0, cl[i] - lead), 1), round(cl[min(j2 + W12, len(p) - 1)], 1), 1 if tot > 0 else -1, round(cl[i], 1)])
            i = j2 + W12
        else: i += 1
    names = []
    begins = {}                                                                    # (B1: a leg of two names — "South Inglewood Avenue", then "Inglewood Avenue" — shows each from where it begins: leg → [(index, name)])
    for k, q in enumerate(seq):
        sg = [s_ for s_ in q.get('segs', []) if s_['kind'] == 'r']; own = [i for i, k_ in enumerate(legi) if k_ == k]
        if not own or len({shown(s_['rec']) for s_ in sg}) < 2: continue
        begins[k] = [(own[0], shown(sg[0]['rec']))] + [(min(own, key=lambda i: math.hypot(p[i][0] - b_['p'][0][0], p[i][1] - b_['p'][0][1])), shown(b_['rec'])) for a_, b_ in zip(sg, sg[1:]) if shown(a_['rec']) != shown(b_['rec'])]
    for i, k in enumerate(legi):
        nm = meta[k].get('name', '') if k not in begins else [n_ for i_, n_ in begins[k] if i_ <= i][-1]
        if not names or names[-1][1] != nm: names.append([round(cl[i], 1), nm])
    if spec.get('park') == 'end':                                                  # a drive that ends in its stall by itself (a part drawn by hand: the hotel's aisle, the garage's level 3): the car as it stands there — its middle 1.39 m ahead of the back axle — and he on the way it came, 4.6 m back along the path (6 m behind its middle), looking at it
        hx, hz = math.cos(th[-1]), math.sin(th[-1]); ex = at(p, cl, max(0.0, cl[-1] - 4.6))[0]
        park = dict(x=round(p[-1][0] + hx * WHEELBASE / 2, 2), z=round(p[-1][1] + hz * WHEELBASE / 2, 2), a=round(math.atan2(hz, hx), 4), eye=[round(ex[0], 2), round(ex[1], 2)])
        park['at'] = [park['x'], park['z']]
        if abs(yy[-1]) > 0.01: park['y'] = round(yy[-1], 3)
    else: park = parked(roads, service, spec) if spec.get('park') else None
    places = {k: spec[k] for k in ('fromPlace', 'fromSpot', 'toPlace', 'toSpot') if k in spec}
    if 'way' in spec: places['via'] = spec['way']                                  # (the words he reads for the way it goes: `via` in the spec is its stages)
    if spec.get('edge'): places['edge'] = spec['edge']                             # (B3: 'out' — the road goes on past its end, and so does the car; 'in' — it begins on the move)
    return dict(id=spec['id'], name=spec['name'], frm=spec['from'], to=spec['to'], **places, home=spec.get('home'), park=park, by=spec.get('by'), note=spec.get('note'), length=round(cl[-1], 1), stray=round(stray, 2), outside=[round(outside[0], 2), round(outside[1], 1)],
                pts=[int(round(v * 1000)) for pt in p for v in pt], hd=[int(round(a * 1e5)) for a in th], k=[int(round(c * 1e6)) for c in kap],
                lim=lim, band=band, ctl=sorted(ctl), turns=tl, names=[[s, (names[k - 1][1] if n == 'Nhánh nối' and k and names[k - 1][1].startswith(('Nhánh', 'Lối ra')) else n)] for k, (s, n) in enumerate(names)], straight=straight, **(dict(y=[int(round(v * 1000)) for v in yy]) if any(yy) else {}))

# ── what the map does not say about this world's streets ──
# East Mariposa Avenue where the map gives it six lanes and no more: the satellite picture has two lanes each way and
# a middle lane for left turns between them (the kerb lanes wide), from Pacific Coast Highway to Nash Street.
# Maple between Pacific Coast Highway and Nash has the same five (the map has no lanes there); east of Nash and west of
# the highway it has not. Nash along the parking structure at number 940 (Atwood Way to Imperial Highway) likewise: two
# lanes each way and the middle lane, 18.5 m from kerb to kerb (Street View 12/2023; the map says four lanes).
# Each: the street, the lanes the map gives it (or any), where (x from, x to, z from, z to; None: anywhere), its lanes.
STRIPES = [('East Mariposa Avenue', 6, None, 'bbcff'),
           ('East Maple Avenue', None, (-60.0, 660.0, None, None), 'bbcff'),
           ('North Nash Street', 4, (None, None, -830.0, -610.0), 'bbcff')]
# What places/esa-el-segundo-2015 knows of the trees along its streets (his photographs, Street View), for the rule that
# plants every street's: 0 broad-leaved, 1 palms, -1 none. And the medians that carry a row of palms.
TREES = {'East Mariposa Avenue': 0, 'Continental Boulevard': 0, 'North Nash Street': 1, 'North Pacific Coast Highway': -1}
# … and of which kind its trees are (0 an Indian laurel fig, 1 a round-headed tree, 2 a gum): the figs of Mariposa and
# Continental are in his photographs of 2015. Elsewhere a street's kind is drawn by lot, one kind to a street.
TREE_KIND = {'East Mariposa Avenue': 0, 'Continental Boulevard': 0}
def tree_size(kind, hh):
    """a tree's crown radius in decimetres: a fig's 3.0–5.1 m, a round-headed tree's 2.0–3.1 m, a gum's 2.5–3.4 m (its
    height is five times that)"""
    return int(((3.0, 2.0, 2.5, 1.4, 0.9, 2.6)[kind] + hh % 22 / 10.0 * (1.0, 0.52, 0.42, 0.3, 0.15, 0.5)[kind]) * 10)   # (round 9, sides: 3 upright, 4 cypress, 5 flowering — engine/plants.js TREE_KINDS)
MEDIAN_PALMS = ('Pacific Coast Highway', 'East Maple Avenue')
# Continental Boulevard as his photographs of 22/9/2015 show it (IMG_1783–1786): its median is a bed of bark mulch
# with the big Indian laurel figs standing IN it, some 13 m apart; more figs stand back on the lawns that slope up from
# the walks (TREE_BACK: how far behind a street's walk its trees stand, 1.6 m where nothing is known).
MEDIANS = {'Continental Boulevard': dict(ground='mulch', every=13.0, tree=0)}
TREE_BACK = {'Continental Boulevard': 4.5}
# The walks that are known (streets.py lays a walk at the kerb, as wide as its kind of street has it): Continental's
# is one flag of 5 ft, scored across (the same photographs); Nash's west walk under the Green Line is about 2.5 m, a
# strip for the posts and the walk behind it (IMG_1787). {street: width, or [(box, width, side or None)]}
# (round 9, sides) The table lives in frontage_seen.json `walks` now, a row each with its source: {street, box (x from, x
# to, z from, z to; null: anywhere), side (n/s/e/w; null: both), walk m, strip m (the grass strip between kerb and walk:
# streets.py lays it on the walk's strip — tiles `ks`), cuts (where the street's ways are cut so that the row takes its
# stretch: a way is taken by its middle), src}. SIDES_ROWS=0: only the rows that were in this table before round 9.
SIDES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frontage_seen.json')))
SIDES_ON = os.environ.get('SIDES_ROWS', '1') == '1'
WALKS = {}
for _q in SIDES['walks']:
    if not SIDES_ON and _q.get('round9'): continue
    WALKS.setdefault(_q['street'], []).append((tuple(_q['box']) if _q.get('box') else (None, None, None, None), _q['walk'], _q.get('side')) + ((_q['strip'],) if _q.get('strip') else ()) + (((_q.get('strip_kind', 'grass'), tuple((tuple(k['from']), tuple(k['to']), k['kind']) for k in _q.get('strip_kinds', ()))),) if _q.get('strip') and (_q.get('strip_kind') or _q.get('strip_kinds')) else ()))   # (run 4: what the strip is — grass, grasses, earth, red pavers — and where along it another kind is: `strip_kinds` [{from, to, kind}])
# Streets whose width and lanes are known from the satellite picture: kerb to kerb, and its strips from the left kerb
# to the right ('q', 'p': where cars park; None: the map's own lanes, with a strip for parked cars along each kerb) —
# the whole street, or stretch by stretch: [((x from, x to, z from, z to; None: anywhere), width, strips)], a stretch
# taking each way of the street whose middle lies in its box (CUTS cuts a way where a stretch begins; between two
# widths the street tapers, as streets.py has it). Lairport: 16 m, a double yellow line, cars parked along both kerbs.
# Round home (the satellite picture at its closest, 28/11/2026, kerb to kerb to about half a metre): Emerald St is
# 14.7 m from Anza to Ladeene, 15.1 m along the church's lawn, 16.5 m from there to Earl, some 13.3 m beyond (seen
# from further off); Spencer St 16.2 m from Anza past the alley, 15.1 m by the business park at Earl; Anza Ave by
# number 20606 24.4 m — two lanes each way, the middle lane for left turns, a bike lane (these rules have none: it is
# in the strip by the kerb) and cars parked along both kerbs (Street View 2025) — and as wide where it comes to
# Spencer and to Emerald, where the map's lanes to turn from are kept (beyond those two it is not measured yet).
WIDTHS = {'Lairport Street': (16.0, 'qbfp'),
          'Emerald Street': [((3000.0, 3213.5, 8990.0, 9040.0), 14.7, 'qbfp'), ((3213.5, 3312.0, 8990.0, 9040.0), 15.1, 'qbfp'),
                             ((3312.0, 3415.0, 8990.0, 9040.0), 16.5, 'qbfp'), ((3415.0, 3810.0, 8990.0, 9040.0), 13.3, 'qbfp')],
          'Spencer Street': [((3000.0, 3250.0, 8590.0, 8640.0), 16.2, 'qbfp'), ((3250.0, 3415.0, 8590.0, 8640.0), 15.1, 'qbfp')],
          'Anza Avenue': [((3000.0, 3025.0, 8650.0, 8980.0), 24.4, 'qbbcffp'), ((3000.0, 3025.0, 8600.0, 9035.0), 24.4, None)]}
# … and where those stretches begin, a way of the street is cut (at its node nearest each point, or at a new one):
# Emerald at Ladeene, at the lawn's east end and at Earl; Spencer between the alley and Earl, and at Earl.
CUTS = {'Emerald Street': [(3213.0, 9017.0), (3312.0, 9017.0), (3415.0, 9017.0)], 'Spencer Street': [(3250.0, 8616.0), (3415.0, 8616.0)]}
# Service ways whose width is known: the alley behind 20606 Anza (the satellite picture and Street View): its asphalt
# runs from the block wall on its east to the buildings' aprons on its west — the site (anza.json) lays all of that;
# the tiles' own strip stays inside it.
ROADWAYS_SEEN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_seen.json')))['roadways']
LANES_READ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lanes_read.json')))['ways'] if os.environ.get('LANES_READ', '1') == '1' and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lanes_read.json')) else {}   # (w43: the roadways' lanes as painted, lanes.py; LANES_READ=0: without them, as lanes.py itself reads)
KERBS_READ, ROADWAYS_READ = (lambda q: (q['ways'], q.get('roadways', {})))(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_read.json')))) if os.environ.get('KERBS_READ', '1') == '1' and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_read.json')) else ({}, {})   # (w25) World.read_lines
WAY_CUTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_seen.json'))).get('cuts', {})   # (w46) World.cut_ways
WAYS_SEEN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_seen.json'))).get('ways', {}) if KERBS_READ else {}   # (w31) two-way streets measured one by one on the aerial picture: their strips from the left kerb to the right one, how wide each is, where their middle runs
VERGES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verges_read.json')))['ways'] if KERBS_READ and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verges_read.json')) else {}   # (w31) what lies behind each kerb: verges.py
LINKS_SEEN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_seen.json'))).get('links', {}) if KERBS_READ else {}   # (w46: World.links_seen)
ST.ISLAND_ROWS[:] = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerbs_seen.json'))).get('islands', []) if KERBS_READ else []   # (w31: what an island between two roadways is paved with where it was seen)
def dense_(off, step=30.0):
    'an offset known at a few places along a way, said every `step` metres (read_lines takes it from what was read within 45 m), the first and the last of them on to the way\'s two ends: one measured at a single place holds all along it'
    out = [[round(off[0][0] - step * i, 1), off[0][1]] for i in range(math.ceil(max(0.0, off[0][0]) / step), 0, -1)] + [list(off[0])]
    for (a_, m0), (b_, m1) in zip(off, off[1:]):
        k_ = max(1, math.ceil((b_ - a_) / step)); out += [[round(a_ + (b_ - a_) * i / k_, 1), round(m0 + (m1 - m0) * i / k_, 2)] for i in range(1, k_ + 1)]
    return out + [[round(off[-1][0] + step * i, 1), off[-1][1]] for i in range(1, 61)]
for w_, v_ in ROADWAYS_SEEN.items():
    if 'off' in v_ and w_ in ROADWAYS_READ: ROADWAYS_READ[w_][1] = dense_(v_['off'])
for w_, v_ in WAYS_SEEN.items(): KERBS_READ[w_] = [round(sum(v_['w']), 2), dense_(v_['off']), [], (KERBS_READ.get(w_) or [])[3] if len(KERBS_READ.get(w_) or []) > 3 else [0, 0, 0]]
LINES_A = collections.Counter()
KERB_CARS = {}                                                                     # way → how many of a hundred places along its left kerb, its right one, have a car (make_roads)
LAID = {}                                                                          # way → (its strips, their widths on the lines read on it, or None): make_roads
way0 = lambda w: re.split('[~#]', w)[0]                                            # (a piece's way in the map)
READ_C = {}                                                                        # way → (metres of it looked at, cars that stand along its left kerb, along its right one)
READ_1 = {}                                                                        # (w28) a divided street's roadway → its left kerb, its right one, metres from its line (−, +)
READ_W, READ_L, SEEN_0 = {}, {}, {}                                                # way → its width from kerb to kerb, read (World.read_lines) · the lines read on it, about its middle as drawn · its points as the map has them, where a `lines` row moves them
HAND_BOXES = [(-420.0, 1000.0, -965.0, 330.0),                                     # El Segundo between the hotel and the structure on Nash: measured street by street (frontage_seen.json, SEEN-ES)
              (2985.0, 3420.0, 8560.0, 9045.0), (4100.0, 4330.0, 8590.0, 9460.0)]  # the blocks of 20606 Anza Ave and 20710 Amie Ave: hand-built on their streets as measured
def by_hand(tg, p):
    """(w25) is this way's place and width known by eye or by hand — in a box where the streets were measured one by one, of a street WIDTHS speaks of there, or drawn by a `lines` row"""
    if not p: return False
    mx, mz = sum(x for x, _ in p) / len(p), sum(z for _, z in p) / len(p); inb = lambda b: (b[0] is None or b[0] <= mx) and (b[1] is None or mx <= b[1]) and (b[2] is None or b[2] <= mz) and (b[3] is None or mz <= b[3])
    if any(inb(b) for b in HAND_BOXES): return True
    wk = WIDTHS.get(tg.get('name'))
    if wk and (not isinstance(wk, list) or any(inb(q[0]) for q in wk)): return True
    return any(q['street'] == tg.get('name') and min(ST.seg_dist((mx, mz), a, b)[0] for a, b in zip(q['mid'], q['mid'][1:])) < 12.0 for q in KERB_LINES)
KERB_LINES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerb_widths.json'))).get('lines', []) if os.environ.get('SEEN_LINES', '1') == '1' else []   # (w25) World.seen_lines
KERB_WIDTHS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerb_widths.json')))['widths']   # (round 7, oneway) kerb-to-kerb widths known by sight (`seen`): read before WIDTHS
for _q in KERB_WIDTHS: _q['xz'] = ((_q['lon'] - LON0) * KX, -(_q['lat'] - LAT0) * KZ)
# (round 8, lines3) the SEEN PAIRS laid (kerb_widths.json `pairs` with `holds` and `lay`; SEEN.md G, I): each roadway's
# ways from the crossing's map line out to STOP_OFF + its hold are laid at the seen widths about the middle between
# the map's two lines (streets.py layout, r['seen_pair']); the ways are cut where the hold ends. SEEN_PAIRS=0: off.
SEEN_ON = os.environ.get('SEEN_PAIRS', '1') == '1'
SEEN_PAIRS = [q for q in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kerb_widths.json')))['pairs'] if q.get('holds') and q.get('lay') and not q['lay'].get('off')] if SEEN_ON else []   # (lay.off: a seen pair that could not be laid cleanly — its reason with it)
for _q in SEEN_PAIRS: _q['xz'] = ((_q['lon'] - LON0) * KX, -(_q['lat'] - LAT0) * KZ)
SEEN_SNAP = 8.0                           # m: a seen hold's end ("about 60 m") taken to a joint of the map's ways this near (GUESSED)
STOP_OFF = 10.0                           # m from a crossing street's map line back to the stop line it was seen from (GUESSED: half a roadway, a crosswalk, a gap)
SEEN_PLAN = []                            # [{q, key, P, cl, lo, hi}]: each seen roadway's line (its ways one into the next) and the stretch along it that is laid as seen


def seen_pair_plan(W):
    """(round 8, lines3) for each seen pair: each of its roadways' lines near the seen point (its one-way ways one into
    the next, up to 600 m either way), the crossing's node on it nearest the point, and the stretch from there out to
    STOP_OFF + hold → SEEN_PLAN; → {street: [(x, z)]}: where the ways are cut (the hold's end)"""
    SEEN_PLAN.clear(); cuts = collections.defaultdict(list)
    for q in SEEN_PAIRS:
        name, xing = q['street'], q['lay']['crossing']
        ways = {wid: [n for n in nd if n in W.xz] for wid, (tg, nd) in W.ways.items() if tg.get('name') == name and tg.get('highway') in ROAD and tg.get('oneway') == 'yes'}
        ways = {k: v for k, v in ways.items() if len(v) >= 2}
        first, last = collections.defaultdict(list), collections.defaultdict(list)
        for wid, nd in ways.items(): first[nd[0]].append(wid); last[nd[-1]].append(wid)
        xnodes = {n for wid, (tg, nd) in W.ways.items() if tg.get('name') == xing for n in nd}
        done = set()
        for wid, nd in sorted(ways.items()):
            p = [W.xz[n] for n in nd]
            dist, k, t = min((ST.seg_dist(q['xz'], a, b) + (i,) for i, (a, b) in enumerate(zip(p, p[1:]))), key=lambda v: v[0])[0], None, None
            if dist > 30.0: continue
            (ax, az), (bx, bz) = p[0], p[-1]
            key = ('NB' if bz < az else 'SB') if abs(bz - az) >= abs(bx - ax) else ('EB' if bx > ax else 'WB')
            if key not in q['roadways'] or key in done or key not in q['lay'].get('roadways', q['roadways']): continue
            done.add(key); chain = list(nd); used = {wid}; L = 0.0
            while L < 600.0:                                                      # (on along the roadway)
                nx = [w_ for w_ in first.get(chain[-1], ()) if w_ not in used]
                if len(nx) != 1: break
                used.add(nx[0]); add = ways[nx[0]][1:]; L += sum(math.hypot(W.xz[a][0] - W.xz[b][0], W.xz[a][1] - W.xz[b][1]) for a, b in zip([chain[-1]] + add, add)); chain += add
            L = 0.0
            while L < 600.0:                                                      # (… and back)
                pv = [w_ for w_ in last.get(chain[0], ()) if w_ not in used]
                if len(pv) != 1: break
                used.add(pv[0]); add = ways[pv[0]][:-1]; L += sum(math.hypot(W.xz[a][0] - W.xz[b][0], W.xz[a][1] - W.xz[b][1]) for a, b in zip(add, add[1:] + [chain[0]])); chain = add + chain
            P = [W.xz[n] for n in chain]; cl = lens(P)
            best = min((ST.seg_dist(q['xz'], a, b) + (i,) for i, (a, b) in enumerate(zip(P, P[1:]))), key=lambda v: v[0]); sq = cl[best[2]] + (cl[best[2] + 1] - cl[best[2]]) * best[1]
            ks = [i for i, n in enumerate(chain) if n in xnodes]
            if not ks: continue
            k0 = min(ks, key=lambda i: abs(cl[i] - sq)); sgn = 1 if sq > cl[k0] else -1
            hold = (q['lay'].get('hold_m_by') or {}).get(key, q['lay']['hold_m'])
            s0, s1 = cl[k0], cl[k0] + sgn * (STOP_OFF + hold)
            jn = min(range(len(cl)), key=lambda i: abs(cl[i] - s1))
            if abs(cl[jn] - s1) <= SEEN_SNAP and any(chain[jn] in (nd_[0], nd_[-1]) for nd_ in ways.values()): s1 = cl[jn]   # (the hold's end "about" so far: on a joint of the map's ways within SEEN_SNAP, no cut)
            if 2.0 < s1 < cl[-1] - 2.0 and abs(cl[jn] - s1) > 1e-6: cuts[name].append(at(P, cl, s1)[0])
            SEEN_PLAN.append(dict(q=q, key=key, P=P, cl=cl, lo=min(s0, s1), hi=max(s0, s1)))
    return cuts


def seen_of(name, p):
    """(round 8, lines3) the seen roadway a way of this street lies on, if its middle lies inside a seen stretch: the plan's item, or None"""
    if not SEEN_PLAN or len(p) < 2: return None
    cl = lens(p); (mx, mz), i = at(p, cl, cl[-1] / 2); f = unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1])
    for it in SEEN_PLAN:
        if it['q']['street'] != name: continue
        P, C = it['P'], it['cl']
        d, t, j = min((ST.seg_dist((mx, mz), a, b) + (j,) for j, (a, b) in enumerate(zip(P, P[1:]))), key=lambda v: v[0])
        g = unit(P[j + 1][0] - P[j][0], P[j + 1][1] - P[j][1])
        if d > 3.0 or f[0] * g[0] + f[1] * g[1] < 0.5: continue
        s = C[j] + (C[j + 1] - C[j]) * t
        if it['lo'] <= s <= it['hi']: return it
    return None
SERVICE_HW = {'365566065': 2.0}
# The home site, built by hand (anza.js from anza.json: the alley behind the building, the church's grounds on Emerald,
# the business park's front by Spencer and Earl). Buildings whose back on the alley the site builds (Street View: a
# carport under the floor above, closed garage doors, a plain wall): the tiles build each without the strip the site
# builds — {way: the x beyond which the site builds} (0.4–0.5 m more than the strip: the tiles' outline is simplified to
# 0.35 m, and their wall must not stand in front of the site's).
ANZA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'anza.json')))
CARPORTS = {f['way']: f['x'] - (f['depth'] + 0.4 if f['kind'] == 'carport' else 0.5) for f in ANZA['faces'] if f.get('way')}
# The planted islands in Maple's middle lane between Lairport and Nash (the satellite picture, 26/11/2026; x to about a
# metre): each from one end to the other. The one at x 383–397 is the refuge of the crosswalk in mid-block.
ISLANDS = {'East Maple Avenue': [((x0, -445.5), (x1, -445.5)) for x0, x1 in ((160.0, 197.6), (255.2, 268.6), (314.7, 348.5), (383.2, 391.2), (395.4, 397.6), (497.3, 538.2), (604.4, 640.1))],
           'West 190th Street': [((2606.0, 7147.5), (2720.5, 7146.8), 'paved')]}   # (w31: a bare kerbed island down the middle of its west arm at Anza Avenue: aerial 2022)
# Crosswalks that the map does not have (the satellite picture): [(one end, the other end)], across the street from kerb
# to kerb. Maple's, in mid-block, between the two parts of its refuge island.
CROSSWALKS = [((393.3, -455.0), (393.3, -428.0))]
# Sepulveda's median is planted (lawn and palms) north of Mariposa; south of it, along the hotel and the shops, it is a
# narrow paved one (the satellite picture of today; no picture of 2015 shows it).
MEDIAN_W = {'North Pacific Coast Highway': [((None, None, None, -80.0), 2.4)], 'South Pacific Coast Highway': 1.2}
# The parking structure at 940 N Nash St (garage.json: its plan and where that comes from). The world's place builds it
# by hand (garage.js), so the map's own block for it is left out of the tiles; the car's way in, up to level 3 and down
# again is drawn here from the same plan.
GARAGE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'garage.json')))
SITE_WAYS = {GARAGE['way']} | set(ANZA['ways'])
SITE_AISLES = set()                       # the aisles of a lot a site lays out itself (its stalls, its cars): the tiles park no cars along them
def held_far(roads, r, prof, beyond=1.0):
    """a ramp that meets a street at grade at its lower end, its line within `beyond` of the streets' edges there for a
    while (its foot): the node at its other end — or None"""
    p, cl = r['p'], r['cl']
    first = HT.height(prof, 0.0) <= HT.height(prof, cl[-1]); node = r['nd'][0] if first else r['nd'][-1]   # (the end at the street: the lower one)
    streets = [q for q in roads if q is not r and node in q['nd'] and q['cls'] not in FWY_SH and q['cls'] != 'trunk' and not q['bridge']]
    if not streets: return None
    def off(s):                                                                    # how far the ramp's line at s (from the street's end) is from the streets' lines, less their half widths
        (x, z), _ = at(p, cl, s if first else cl[-1] - s); best = 1e9
        for q in streets:
            for (ax, az), (bx, bz) in zip(q['p'], q['p'][1:]):
                L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L2))
                best = min(best, math.hypot(ax + (bx - ax) * t - x, az + (bz - az) * t - z) - q['w'] / 2)
        return best
    foot = 0.0
    while foot < cl[-1] / 2 and off(foot) < beyond: foot += 0.5
    return (r['nd'][-1] if first else r['nd'][0]) if foot > 0.0 else None
def ramp_mouths(roads, r, prof):
    """where a ramp that meets a street at grade crosses that street's walk, at each end it meets one low: (the street's
    name, a point on the ramp's line a walk's middle beyond the kerb, how much of the walk its deck takes) — the walk
    drops to an apron there"""
    p, cl = r['p'], r['cl']; out = []
    for first, node in ((True, r['nd'][0]), (False, r['nd'][-1])):
        if HT.height(prof, 0.0 if first else cl[-1]) > 0.3: continue
        streets = [q for q in roads if q is not r and q['cls'] not in FWY_SH and q['cls'] != 'trunk' and not q['bridge'] and node in q['nd']]
        if not streets: continue
        q = streets[0]
        def off(s):
            (x, z), _ = at(p, cl, s if first else cl[-1] - s); best = (1e9, None)
            for a_, b_ in zip(q['p'], q['p'][1:]):
                d, t = ST.seg_dist((x, z), a_, b_)
                if d - q['w'] / 2 < best[0]: best = (d - q['w'] / 2, unit(b_[0] - a_[0], b_[1] - a_[1]))
            return best
        s_ = 0.0
        while s_ < cl[-1] / 2 and off(s_)[0] < 1.5: s_ += 0.25
        (x, z), i = at(p, cl, s_ if first else cl[-1] - s_); f = unit(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]); g = off(s_)[1]
        sin = abs(f[0] * g[1] - f[1] * g[0]) or 1e-3
        tw = r['lanes'] * lane_of(r); shl, shr = sides_of(r)
        out.append((q['name'], (x, z), min(40.0, (tw + shl + shr) / max(sin, 0.35) + 1.0), r['id']))
    return out
def garage_ways(G=GARAGE):
    """the way from Nash in at the south portal, up the sloping bay to the stall on level 3 — and the way down and out
    again: each [(x, z, y)], keeping to the right of every aisle, its bends arcs a car can take"""
    F, R, ln = G['floor'], G['turn'], G['lane']; zS, zN = G['aisleS'], G['aisleN']; xW, xE = G['crossW'], G['crossE']; r0, r1 = G['rampW'], G['rampE']
    def slope(x, k): return (k - 1 + max(0.0, min(1.0, (x - r0) / (r1 - r0)))) * F          # the south bay's k-th run: level k at its west end, k + 1 at its east
    def arc(cx, cz, a0, a1, y, n=7): return [(cx + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + R * math.sin(math.radians(a0 + (a1 - a0) * i / n)), y) for i in range(n + 1)]
    def run(x0, x1, z, k):                                                          # along the south bay's k-th run, a point every 6 m
        n = max(1, int(abs(x1 - x0) / 6.0)); return [(x0 + (x1 - x0) * i / n, z, slope(x0 + (x1 - x0) * i / n, k)) for i in range(n + 1)]
    bay = G['x0'] + G['grid'] * G['park']['bay']; xs = bay + 0.4 + G['stallW'] * (G['park']['stall'] + 0.5); top = (G['park']['level'] - 1) * F   # his stall: its middle
    zin = zN - G['aisleW'] / 2; home = zin - 2.85                                   # the mouth of the stalls along the north wall; where the car's middle stands in one
    up = [(G['x0'] - 9.3, G['laneIn'], 0.0), (G['gateX'] + 7.0, G['laneIn'], 0.0), (r0 - 4.0, zS + ln, 0.0)]
    for k in (1, 2):
        up += run(r0, r1, zS + ln, k)                                               # east, up the slope
        y = k * F
        up += arc(xE + ln - R, zS + ln - R, 90, 0, y) + arc(xE + ln - R, zN - ln + R, 0, -90, y)       # round to the north bay, and west along it
        if k == 1: up += arc(xW - ln + R, zN - ln + R, -90, -180, y) + arc(xW - ln + R, zS + ln - R, 180, 90, y)   # round the west end to the next run
    up += [(xs + R + 19.0, zN - ln, top), (xs + R + 6.0, zin + 0.9 + R, top)] + arc(xs + R, zin + 0.9, 90, 180, top) + [(xs, home, top)]   # a swing out to the aisle's far side, and nose first into the stall
    down = [(xs, home, top), (xs, zin + 0.2, top)] + arc(xs + R, zin + 0.2, 180, 90, top)[1:]                      # out of it nose first (the car is not driven backwards here), east
    for k in (2, 1):
        y = k * F
        down += arc(xE - ln - R, zN + ln + R, -90, 0, y) + arc(xE - ln - R, zS - ln - R, 0, 90, y)       # round the east end to the south bay
        down += run(r1, r0, zS - ln, k)                                             # west, down the slope
        if k == 2: down += arc(xW + ln + R, zS - ln - R, 90, 180, F) + arc(xW + ln + R, zN + ln + R, 180, 270, F)   # round the west end, east along the north bay
    down += [(G['gateX'] + 9.0, G['lanesOut'][0], 0.0), (G['x0'] - 9.3, G['lanesOut'][0], 0.0)]
    return up, down
HELD_IN_BOX = set()                              # (B2) the map's buildings in the hotel place's box that the tiles build, because a row says what was SEEN there
ESA_GROUND = (-300.0, -280.0, 800.0, 260.0)   # the ground that place lays under itself (town.js): x0, z0, x1, z1 — its own page shows the streets within it
ESA_BLOCK = (-95.0, 52.0, -66.4, 132.0)   # the hotel's and the shops' own ground, behind the sidewalks (site.js): nothing of the streets' is planted there
# The hotel's way in from Mariposa (places/esa-el-segundo-2015/plan.js LOT.drive: x 28.5 … 37.5): the walk drops for it.
# … and the two portals of the parking structure on Nash (the visitors' two lanes; the three lanes of the south bay).
DRIVES = [('East Mariposa Avenue', (33.0, -66.0), 10.0),
          ('North Nash Street', (GARAGE['x0'] - 4.0, sum(GARAGE['lanesVisitor']) / 2, ), 8.4),
          ('North Nash Street', (GARAGE['x0'] - 4.0, (GARAGE['laneIn'] + GARAGE['lanesOut'][1]) / 2), 13.6)]

# ── the routes of this world ───────────────────────────────────────────────────────────────────────────────────────
# Extended Stay's lot is the hotel place's own (plan.js LOT, and site.js as built: looked at from above on 26/11/2026).
# The aisle on the east side is paved from x 37.5 to 43.5; north of z −54 the paving steps west: the forecourt
# (x 24–37, z −59…−54) and the way in between the sign's island and the planting on the boundary (x 29–37, z −68…−60).
# A car leaving keeps right up the aisle, swings west across the forecourt's mouth and leaves by the east half of the
# way in; a car arriving takes the west half and swings east into the aisle.
# ── the routes of this world: made by rule from the atlas and driving.json ──────────────────────────────────────────
# Every fact of where he went is data: the places and their spots are atlas/atlas.json's (one source); what only driving
# needs (how the car leaves a place and arrives at a spot, by a hand-built way or at a kerb; the ways he named between two
# places, as stages of streets; the words a route says) is driving.json's. The code knows kinds: a stall a site's plan
# gives, a drive that ends in its stall by itself ('end'), a kerb (the generic manoeuvre: the route ends on the street at
# b, the car stands by the kerb on that side, nose the way that side's traffic goes, he on the walk beside it); a named
# way; the quickest streets. A place of the atlas at level 1 with no spot (only `at`, its point) is given a kerb spot by
# the bake (kerb_spot below, from the streets' own kerbs) and gets its routes by the same rule.
HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = json.load(open(os.path.join(HERE, '..', '..', '..', 'atlas', 'atlas.json')))
DRIVING = json.load(open(os.path.join(HERE, 'driving.json')))
_LOTS = json.load(open(os.path.join(HERE, 'lots.json')))
LOT_AISLES, LOTS = _LOTS['aisles'], _LOTS['lots']                                 # (E) the car parks of the places he ate and shopped at: see lot_spot
LOT_WAYS = {w_ for r_ in LOTS.values() for w_ in r_['ways']}
REGION = 'south-bay'
AMIE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'amie.json')))
SITE_WAYS |= set(AMIE['ways'])
# The drive from Emerald St into the lot (the map's 635099109) does not meet the street at a node of it: the walk drops
# for it and the kerb opens here (its asphalt in amie.json: x 4304.6…4311.0).
DRIVES.append(('Emerald Street', (4307.8, 9009.5), 6.4))
# Kerb to kerb (the satellite picture of 30/11/2026 at 13.9 px/m, ±0.3 m; the conductor, BOARD 'SEEN for amie (2)'):
# Amie Ave 12.3 m (x 4210.7…4223.0) and Emerald St 12.9 m (z 9010.2…9023.2), cars parked along both kerbs. Emerald from
# Hawthorne to Amie was not measured: taken as the same (GUESSED). The grass strip both have between kerb and walk is not
# drawn (these rules put the walk at the kerb), nor Emerald's yellow middle line (a quiet street of two lanes has none here).
WIDTHS['Amie Avenue'] = [((4150.0, 4290.0, 8600.0, 9450.0), 12.3, 'qbfp')]   # (only the way by the house: other ways of that name lie kilometres north)
WIDTHS['Emerald Street'] = WIDTHS['Emerald Street'] + [((3810.0, 4330.0, 8990.0, 9040.0), 12.9, 'qbfp')]
STREET_TREES = {}                                                                  # (round 9, sides) frontage_seen.json `street_trees`: {street: [(box, side, row)]} — a kind (palm, fig, round, gum) and a spacing along the stretch, in the grass strip
ROW_OUT = []                                                                       # (w25) [x, z, kind]: trees rows place that stand on a roadway, left out (printed)
def looked_at(x, z): return any(b_[0] <= x <= b_[1] and b_[2] <= z <= b_[3] for _, b_, _ in STREET_TREES_NONE)   # (w25) in a box where the trees were seen one by one (or none): no rule plants there, whatever street or lot it goes by
STREET_TREES_NONE = []                                                             # (B2: or `rows` — the trees SEEN there have rows of their own, and the rule adds none) (run 6, sides) street_trees rows with `none`: where it was SEEN that the street's own rule (a tree every so many metres behind the walk, with no data behind it) plants nothing — [(street, box, side)]
for _q in SIDES.get('street_trees', ()):
    if SIDES_ON and (_q.get('none') or _q.get('rows')): STREET_TREES_NONE.append((_q['street'], tuple(_q['box']), _q.get('side'))); continue
    if SIDES_ON: STREET_TREES.setdefault(_q['street'], []).append((tuple(_q['box']) if _q.get('box') else (None, None, None, None), _q.get('side'), _q))
TREE_KINDS = {'fig': 0, 'round': 1, 'gum': 2, 'upright': 3, 'cypress': 4, 'flowering': 5, 'pine': 6, 'umbrella': 7, 'lollipop': 8, 'glossy': 9, 'weeping': 10, 'pollard': 11, 'shrub': 12}   # (the forms a row may name: engine/plants.js TREE_KINDS)
TREE_UNIT_H = {0: 2.14, 1: 2.9, 2: 5.1, 3: 3.4, 4: 4.4, 5: 1.9, 6: 5.0, 7: 2.2, 8: 3.33, 9: 2.4, 10: 2.6, 11: 2.0, 12: 2.0}   # (run 4, sides) each form's height in units of its crown's radius (engine/plants.js UNIT): a row's height h → the tiles' size h / this
TREE_TINTS = {'dark glossy': 6, 'dark': 7}                                          # (run 4, sides) a tree row's own crown tint (tiles.js TREE_TINT 6, 7)
PALM_KINDS = {'palm': 0, 'fan palm': 0, 'queen palm': 1}                            # (run 4, sides) the palms' forms (engine/plants.js PALM_KINDS)
TREES_ROWS = [q for q in SIDES.get('trees', ()) if SIDES_ON]                       # (run 4, sides) frontage_seen.json `trees`: a tree or palm of a lot, by kind, place and height, each with its source — it stands where the row says
ST_TREE_IN = 0.75                                                                  # m from the kerb's face to a street tree's trunk where its strip is narrow: its face 0.45 m behind the kerb (standing.py KERB_CLEAR) and a trunk of 0.2 m, + 0.1
def side_row(r, side, table):
    """(round 9, sides) the row of `table` ({street: [(box, side, row)]}) that takes road r's side (+1 right, -1 left): the
    way's middle point in its box, the side its walk faces (n, s, e, w; None both) — as streets.py takes WALKS rows"""
    rows = table.get(r['name'])
    if not rows or len(r['p']) < 2: return None
    k = min(len(r['p']) - 2, len(r['p']) // 2); (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]; l = math.hypot(bx - ax, bz - az) or 1.0
    mx, mz = (ax + bx) / 2, (az + bz) / 2; ox, oz = -(bz - az) / l * side, (bx - ax) / l * side
    faces = 'e' if ox > 0.7 else 'w' if ox < -0.7 else 's' if oz > 0.7 else 'n'
    for (xa, xb, za, zb), sd, row in rows:
        if (xa is None or xa <= mx) and (xb is None or mx <= xb) and (za is None or za <= mz) and (zb is None or mz <= zb) and (sd is None or sd == faces): return row
    return None
ST.CROSS_READ = json.load(open(os.path.join(HERE, 'cross_read.json'))) if os.environ.get('CROSS_READ', '1') == '1' and os.path.exists(os.path.join(HERE, 'cross_read.json')) else {}   # (w43: the crosswalks and limit lines beside his drives as painted; CROSS_READ=0: where the rules lay them, as stops.py itself asks)
ST.FIGS_READ[:] = ST.CROSS_READ.get('lanes', [])
ST.PAINT_ROWS[:] = [q for q in SIDES.get('paint', ()) if SIDES_ON and (q.get('stop') or q.get('figure') or q.get('mark') or q.get('crosswalk') or q.get('rail'))]   # (run 4, sides) a junction's paint where it was SEEN (streets.py)
REDKERBS = [q for q in SIDES.get('paint', ()) if SIDES_ON and q.get('kerb') == 'red']   # (round 9, sides) kerbs painted red (frontage_seen.json `paint` rows with `kerb`)
CENTRES = {}                                                                       # (round 9, sides) frontage_seen.json `paint`: the middle lines rows ask for on quiet streets
for _q in SIDES.get('paint', ()):
    if SIDES_ON and _q.get('line'): CENTRES.setdefault(_q['street'], []).append((tuple(_q['box']) if _q.get('box') else (None, None, None, None), _q['line'], tuple(map(tuple, _q['along'])) if _q.get('along') else None))   # (run 4: `along` [[x, z], [x, z]] — the line only between those two points, on the street's ways it passes; without it the whole way, taken by its middle point)
DRIVE_W = {}                                                                       # (round 9, sides) a drives row with `way`: that service way's apron is `width` wide (over 2 × its half width + 1.4)
DRIVE_SURFACE = {}; DRIVE_PAVE_BOX = []; DRIVE_COURTS = []
for _q in SIDES.get('drives', ()):                                                  # (round 9, sides) frontage_seen.json `drives`: ways in the map does not have — the walk drops, the kerb opens (as DRIVES)
    if not SIDES_ON: continue
    if _q.get('surface') and _q.get('box'): DRIVE_PAVE_BOX.append((tuple(_q['box']), _q['surface']))   # (run 8b) every service way of a lot's box in that surface
    if _q.get('surface') and _q.get('court'): DRIVE_COURTS.append((_q['court'], _q['surface']))        # (run 8b) … and a court seen paved (tiles `a` kind 5)
    if _q.get('way') and _q.get('surface'): DRIVE_SURFACE[str(_q['way'])] = _q['surface']   # (run 8, sides) a drive's paving SEEN: the way drawn in it (tiles `r` kind 3: brick pavers — tilework.js)
    if _q.get('way') and _q.get('way_w'): SERVICE_HW[str(_q['way'])] = float(_q['way_w']) / 2   # (run 9) the drive's own width SEEN (m): the service way laid that wide, not by its kind's default
    if _q.get('way') and not _q.get('width'): continue
    if not _q.get('way') and not _q.get('at'): continue                            # (run 9: a row that only paves a court)
    if _q.get('way'):
        DRIVE_W[_q['way']] = _q['width']
        for _k, (_n, _p, _w) in enumerate(DRIVES):                                 # (… and a way in the DRIVES list already, by its point: its width the row's)
            if _n == _q['street'] and _q.get('at') and math.hypot(_p[0] - _q['at'][0], _p[1] - _q['at'][1]) < 6.0: DRIVES[_k] = (_n, _p, _q['width'])
    else: DRIVES.append((_q['street'], tuple(_q['at']), _q['width']))
for _q in SIDES['walks']:                                                          # (round 9, sides) a walks row's own cuts
    if (SIDES_ON or not _q.get('round9')) and _q.get('cuts'): CUTS[_q['street']] = CUTS.get(_q['street'], []) + [tuple(c) for c in _q['cuts']]
CUTS['Emerald Street'] = CUTS['Emerald Street'] + [(4330.0, 9016.3)]   # (east of the lot's drive and the house next door it is not measured: the tiles' own width, as before)

# ── hueoi: the centre of shops on Inglewood Ave south of Marine Ave, Redondo Beach (Vons, Phở Huế Ơi) ──────────────────
# hueoi.json is its plan and says what each number rests on. The world's place builds it (hueoi.js): its buildings are
# left out of the tiles, and the tiles park no cars along its aisles (the site lays out its own stalls). Two routes end
# there, at the centre's way in at the signal opposite W 152nd St (the page fades there; the car is shown in a stall
# before the restaurant — which way in he took and where he parked are GUESSED): from the parking structure as the
# routes home begin, leaving I-405 for Inglewood Ave and turning NORTH; and from behind his home, his way home by
# Inglewood Ave the other way round (it begins on the alley at the gate with the bins). The map has no way for the way
# in (its mouth z 3258.8…3271.3, one signal with W 152nd St, whose node lies north of it): the last metres are drawn by hand (the plan's arrive.tail), and the walk drops for it (DRIVES).
HUEOI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hueoi.json')))
SITE_WAYS |= set(HUEOI['ways']); SITE_AISLES |= set(HUEOI['aisles'])
_z0, _z1, _zj = HUEOI['wayIn']['z0'], HUEOI['wayIn']['z1'], 3265.5                 # (the way in's mouth straddles the node where Inglewood's way north of it meets the one south: a drop on each)
DRIVES += [('Inglewood Avenue', (3098.0, (_z0 + _zj) / 2), _zj - _z0 + 0.6), ('Inglewood Avenue', (3098.0, (_zj + _z1) / 2 + 0.3), _z1 - _zj + 0.6)]
WALK_AREAS = [(2569.9, 4699.9, 8179.3, 9489.3), (3810.0, 4140.0, 7950.0, 8250.0)]   # where he may walk round home at Anza (his two boxes on the map, 29/11): x0, x1, z0, z1
# Paths a site's plan computes (driving.json points at them as '@<rule>#<part>'): the structure's ways down from his
# stall on level 3 and up to it (garage.json); his stall under the south wing at Anza (anza.json: the carport, the stall
# counted from the alley — which stall is GUESSED there): the car's middle 2.9 m in from the stall's opening, nose in.
def anza_stall(A=ANZA):
    H = A['house']; C = H['carports'][A['home']['carport']]; E0, E1 = H['outline'][C['edge']], H['outline'][(C['edge'] + 1) % len(H['outline'])]
    L = math.hypot(E1[0] - E0[0], E1[1] - E0[1]); U = ((E1[0] - E0[0]) / L, (E1[1] - E0[1]) / L); N = (U[1], -U[0])   # (the outline runs clockwise seen from above: out of the building is to the left of travel)
    s = (A['home']['stall'] + 0.5) * L / C['stalls']; P = (E0[0] + U[0] * s - N[0] * 2.9, E0[1] + U[1] * s - N[1] * 2.9)
    return dict(park=dict(x=P[0], z=P[1], a=math.atan2(-N[1], -N[0]), eye=(P[0] - U[0] * 1.0 + N[0] * 6.5, P[1] - U[1] * 1.0 + N[1] * 6.5), y=-0.015))
_UP, _DOWN = garage_ways()
PLAN_PATHS = {'garage_ways': dict(up=_UP, down=_DOWN), 'anza_stall': anza_stall()}

def resolve(v):
    """driving.json's '@<file>#<path>' (a value of a site's plan: a JSON file beside this folder) and '@<rule>#<part>' (PLAN_PATHS)"""
    if isinstance(v, str) and v.startswith('@'):
        src, path = v[1:].split('#'); cur = json.load(open(os.path.join(HERE, '..', src))) if src.endswith('.json') else PLAN_PATHS[src]
        for k in path.split('.'): cur = cur[int(k)] if isinstance(cur, (list, tuple)) else cur[k]
        return resolve(cur)
    if isinstance(v, list): return [resolve(x) for x in v]
    if isinstance(v, dict): return {k: resolve(x) for k, x in v.items()}
    return v
def stages_of(names):
    """driving.json's stage names (or stages written out) → the stages (via_test); a name for a list of names is that list"""
    out = []
    for n in names:
        t = DRIVING['stage'][n] if isinstance(n, str) else n
        if t[0] in ('name', 'ref', 'way', 'ways', 'any'): out.append(tuple(resolve(t)))
        else: out += stages_of(t)
    return out
NOSE = {'south': 'east', 'north': 'west', 'east': 'north', 'west': 'south'}       # (traffic keeps right: the kerb on a way's south side is passed going east)
def kerb_park(k):
    """the generic kerb: the route ends on the street at b; the car stands by that side's kerb, nose the way that side's traffic goes, he on the walk beside it"""
    return dict(b=tuple(k['b']), park=(k['street'], k['side'], NOSE[k['side']], 'walk') + ((k['inset'],) if 'inset' in k else ()), **({'b_way': k['way']} if k.get('way') else {}))
def ends(part, key):
    """a place's leave (or a spot's arrive) as a route's spec takes it"""
    part = resolve(dict(part)); out = {}
    for k, v in part.items():
        if k in ('stages', 'spot', 'guess', 'kerb', 'edge'): continue
        if k in ('head', 'tail'):
            out[k] = [tuple(p[:2]) for p in v]
            if v and len(v[0]) > 2: out[k + '_y'] = [p[2] for p in v]
        elif k in ('a', 'b', 'begin'): out[k] = tuple(v[:2])
        elif k in ('gates', 'signals'): out[k] = [tuple(p) for p in v]
        elif k == 'park' and isinstance(v, dict): out[k] = {q: (tuple(w) if isinstance(w, list) else w) for q, w in v.items() if q in ('x', 'z', 'a', 'eye', 'at', 'y')}
        else: out[k] = v
    if 'kerb' in part: out.update(kerb_park(part['kerb']))
    return out

def region_places(extra=None):
    """the places of this region from the atlas, with what driving needs: key, words, leave (its stages), spots with a car
    (each: arrive and its stages). extra: {place id: spots} the bake found itself (level-1 places: kerb_spot)"""
    out = []
    for p in ATLAS['places']:
        if p['region'] != REGION or p.get('level', 0) < 1: continue
        d = DRIVING['places'].get(p['id'])
        if p.get('far'):                                                            # (B3) a place outside the baked ground: a drive there ends at the edge, on the road that leaves for it (`edge`), and one from there begins there
            if d and d.get('edge'): e = dict(edge=d['edge'], stages=[d['edge']], edge_box=d.get('edge_box')); out.append(dict(id=p['id'], key=d.get('key', p['id']), frm=p['name'], short=p.get('short', p['name']), leave=dict(e, spot=None, **({'bar': d['leave_bar']} if d.get('leave_bar') else {})), arrive={None: dict(e, to=p['name'])}, spots=[None], far=True))   # (`leave_bar`: ways of the map the drive from there does not take)
            continue
        spots = [s for s in p.get('spots') or [] if s.get('car')] or [s for s in (extra or {}).get(p['id'], []) if s.get('car')]
        if not spots: continue
        if d:
            leave = dict(d['leave']); arr = {s['id']: dict(d['spots'][s['id']]['arrive']) for s in spots if s['id'] in d['spots']}
            out.append(dict(id=p['id'], key=d['key'], frm=d['from'], short=d.get('short', d['from'].split(' · ')[0]), leave=leave, arrive=arr, spots=[s['id'] for s in spots if s['id'] in arr]))
        else:                                                                       # a place with only its kerb (level 1): leaves and arrives there by the generic manoeuvre
            s = spots[0]
            if s.get('lot'):                                                        # (E) … or with a stall in its own car park: in and out by the lot's ways, whichever of its mouths is the quickest; the drive ends in the aisle beside the stall, as at his homes
                l = s['lot']; st = [['ways'] + l['ways']]; leave = dict(spot=s['id'], a=l['b'], stages=st, **({'mouths': l['mouths']} if l.get('mouths') else {}))
                arr = {s['id']: dict(b=l['b'], park=dict(x=s['car'][0], z=s['car'][1], a=l['a'], eye=s['foot'][:2], at=s['door']), to=p['name'], note='Xe đỗ trong bãi xe.', stages=st)}
            else:
                k = s['kerb']
                leave = dict(spot=s['id'], a=k['b'], begin=k['b'], stages=[['name', k['street']]], **({'a_way': k['way']} if k.get('way') else {}))
                arr = {s['id']: dict(kerb=k, to=p['name'], note='Xe đỗ sát lề ' + k['words'] + '.', stages=[['name', k['street']]])}
            out.append(dict(id=p['id'], key=p['id'], frm=p['name'], short=p.get('short', p['name']), leave=leave, arrive=arr, spots=[s['id']]))
    return out

def make_routes(places):
    """every ordered pair (a place's way out → each car spot of every other place): by each named way between them, else
    the quickest streets (its way out's stages, any road, its way in's stages). Ids <from>-<to>[-<via>][-<spot>]: the via's
    first word only where more than one named way joins the two, the spot only where the place has more than one; a
    named way may keep an id of its own (the eleven routes made first)"""
    P = {p['id']: p for p in places}; out = []
    named = [w for w in DRIVING['ways'] if w['from'] in P and w['to'] in P]
    def spot_of(w): return w.get('spot') or P[w['to']]['spots'][0]
    count = collections.Counter((w['from'], w['to'], spot_of(w)) for w in named)
    def spec_for(f, t, spot, w):
        F, Tp = P[f], P[t]; D = ends(F['leave'], 'leave'); A = ends(Tp['arrive'][spot], 'arrive')
        for k, v in (w.get('leave') or {}).items():
            if v is None: D.pop(k, None)
            else: D.update(ends({k: v}, 'leave'))
        for k, v in (w.get('arrive') or {}).items():
            if v is None: A.pop(k, None)
            else: A.update(ends({k: v}, 'arrive'))
        via_words = w.get('via'); by = w['by'] if 'by' in w else ('qua ' + via_words if via_words else None)
        rid = w.get('id') or '-'.join([F['key'], Tp['key']] + ([via_words.split()[0].lower()] if w.get('_n', 1) > 1 else []) + ([spot] if len(Tp['spots']) > 1 else []))
        spec = dict(D, **{k: v for k, v in A.items() if k not in ('signals', 'gates')}, id=rid, way=via_words,
                    fromPlace=f, fromSpot=F['leave']['spot'], toPlace=t, toSpot=spot,
                    gates=D.get('gates', []) + A.get('gates', []), signals=D.get('signals', []) + [tuple(s) for s in resolve(w.get('signals', []))] + A.get('signals', []))
        if w.get('stages') is not None: spec['via'] = w['stages']
        spec['from'] = F['frm']; spec['name'] = w.get('name') or ('%s → %s (%s)' % (F['short'], spec['to'], by) if by else '%s → %s' % (F['short'], spec['to']))
        if by: spec['by'] = by
        if Tp.get('far') or F.get('far'): spec['edge'] = 'out' if Tp.get('far') else 'in'; spec['edge_road'] = stages_of([(Tp if Tp.get('far') else F)['leave']['edge']]); spec['edge_to'] = t if Tp.get('far') else f
        if spec.get('park') is None and spec.get('edge') != 'out': spec['park'] = 'end'
        return spec
    done = set()
    for w in named:
        s = spot_of(w); w = dict(w, _n=count[(w['from'], w['to'], s)])
        if w.get('stages') is not None: w['stages'] = stages_of(w['stages'])
        out.append(spec_for(w['from'], w['to'], s, w)); done.add((w['from'], w['to'], s))
    for F in places:                                                               # the quickest streets where he named no way
        for Tp in places:
            if Tp is F or not paired(F['id'], Tp['id']): continue
            for s in Tp['spots'][:1] if F.get('far') else Tp['spots']:               # (B3: from a far place's scene one way on leads here, with no choice of a kerb: the home's own first)
                if (F['id'], Tp['id'], s) in done: continue
                st = stages_of(F['leave'].get('stages', [])) + [('any',)] + stages_of(Tp['arrive'][s].get('stages', []))
                sp = spec_for(F['id'], Tp['id'], s, dict(via='đường nhanh nhất', by='qua đường nhanh nhất', stages=st, _n=1))
                sp['rule'] = 'quickest'; out.append(sp)
    return out

HOME_KINDS = ('nhà', 'chỗ ở tạm', 'khách sạn')
def lived_then(a, b):
    """(B2) do the two atlas places share a day (each time's `from` to its `to`; YYYY and YYYY-MM their whole span)?"""
    lo = lambda d: (d + '-01-01')[:10] if len(d) == 4 else (d + '-01')[:10]; hi = lambda d: (d + '-12-31')[:10] if len(d) == 4 else (d + '-31')[:10]
    return any(lo(p['from']) <= hi(q['to']) and lo(q['from']) <= hi(p['to']) for p in a['times'] for q in b['times'])
def paired(f, t):
    """(B2) a place whose row says `routes: homes` (a shop, a market, a post office he went to from home) is joined only with the home he lived
    in at the time, so that the list does not grow by the square; checks.mjs reads the same rule"""
    P = {p['id']: p for p in ATLAS['places']}; a, b = P[f], P[t]
    if a.get('far') or b.get('far'):                                               # (B3) a far place: only the homes its row names, on days he had a car (in 2015 he came as a passenger)
        far_, home = (a, b) if a.get('far') else (b, a); src = far_['far']['from']; src = [src] if isinstance(src, str) else src
        cars = dict(times=[t_ for w_ in ATLAS['ways'] if w_['kind'] == 'car' for t_ in w_['times'] if REGION in t_.get('regions', [REGION])])
        return not home.get('far') and home['id'] in src and any(lived_then(dict(times=[t_]), home) and lived_then(dict(times=[t_]), cars) for t_ in far_['times'])
    if 'homes' not in (a.get('routes'), b.get('routes')): return True
    home = b if a.get('routes') == 'homes' else a
    return home.get('kind') in HOME_KINDS and home.get('routes') != 'homes' and lived_then(a, b)
ROUTES = make_routes(region_places())

# ── a place outside the baked ground (atlas `far`; his words of 25/11/2026: a drive to it changes scene, the freeway is not drawn) ──
# The drive leaves by the road its row in driving.json names (`edge`, a stage: a guess — no picture says which way he took) where that road
# crosses the edge of the ground nearest the place; it ends EDGE_SEE m before the edge, so that he never sees where the ground stops, still at the
# road's speed: the page changes to the place's scene there (engine/world/app.js, `edge`). The way back begins EDGE_IN m inside.
EDGE_SEE, EDGE_IN, EDGE_STOP = 800.0, 120.0, 100.0
def edge_point(W, roads, test, point, out, inside, S=None):
    """→ the node (its x, z) the drive ends at (out) or begins at: along the ways that pass `test`, from where they cross the edge nearest
    `point`; and where on the road it begins (else None): it begins at the road's speed, so not in a signal's crossing nor so near before
    one that he could not stop for its red (EDGE_STOP), but past it, clear of its crosswalk (Hawthorne Boulevard's first at the edge)"""
    nxt, prv = collections.defaultdict(list), collections.defaultdict(list)
    for r in roads:
        if not via_test(test, r): continue
        for a, b in zip(r['nd'], r['nd'][1:]):
            if not r['rev']: nxt[a].append(b); prv[b].append(a)
            if not r['oneway'] or r['rev']: nxt[b].append(a); prv[a].append(b)
    on = lambda n: inside(*W.xz[n]); far_ = lambda n: math.hypot(W.xz[n][0] - point[0], W.xz[n][1] - point[1])
    cross = [(far_(b), a, b) for a in nxt for b in nxt[a] if (on(a) and not on(b) if out else on(b) and not on(a))]
    if not cross: raise SystemExit('the road %s does not cross the edge of the baked ground' % (test,))
    _, a, b = min(cross); n, was, go, left = (a, b, prv, EDGE_SEE) if out else (b, a, nxt, EDGE_IN); trail = []
    while left > 0:
        cand = [m for m in go[n] if m != was]
        if not cand: raise SystemExit('the road %s ends %.0f m short of what is wanted from the edge' % (test, left))
        to = lambda q, o: unit(W.xz[q][0] - W.xz[o][0], W.xz[q][1] - W.xz[o][1]); u = to(n, was)
        m = max(cand, key=lambda q: to(q, n)[0] * u[0] + to(q, n)[1] * u[1])       # (on along the same roadway: the straightest of what follows)
        left -= math.hypot(W.xz[m][0] - W.xz[n][0], W.xz[m][1] - W.xz[n][1]); trail.append((n, was)); was, n = n, m
    begin = None
    if S is not None and not out:
        step = lambda m, w: max((q for q in nxt[m] if q != w), key=lambda q: sum(a * b for a, b in zip(unit(W.xz[q][0] - W.xz[m][0], W.xz[q][1] - W.xz[m][1]), unit(W.xz[m][0] - W.xz[w][0], W.xz[m][1] - W.xz[w][1]))), default=None)
        leg = lambda p, q: math.hypot(W.xz[q][0] - W.xz[p][0], W.xz[q][1] - W.xz[p][1]); d = 0.0; m, w = n, was
        while d > -60.0 and trail: d -= leg(w, m); m, w = trail.pop()                 # (from a little before it: it may lie in a crossing whose point is behind him)
        while d < EDGE_STOP:                                                      # (d: how far on from where he begins the node m is)
            q, ji = step(m, w), S['jat'].get(m)
            if q is None: break
            if ji is not None and S['junctions'][ji]['signal']:
                r = next(r for r in roads if m in r['nd'] and q in r['nd'] and abs(r['nd'].index(m) - r['nd'].index(q)) == 1); k = r['nd'].index(m); sgn = 1 if r['nd'].index(q) > k else -1; l = S['legat'].get((r['ri'], k, sgn))
                past = (max(l['lineD'], l['lineA']) if l else 0.0) + 6.0
                if d + past > 0:
                    a, b, left = m, q, past                                       # (so far on along the road's nodes: the arm may go on in the next way)
                    while b is not None and left > leg(a, b) - 4.0: left -= leg(a, b); a, b = b, step(b, a)
                    u = unit(W.xz[b][0] - W.xz[a][0], W.xz[b][1] - W.xz[a][1]) if b is not None else (0.0, 0.0); left = max(0.0, left); n, d, begin = a, -past, (W.xz[a][0] + u[0] * left, W.xz[a][1] + u[1] * left)
            d += leg(m, q); w, m = m, q
    return W.xz[n], begin

# ── a place from one line (atlas level 1: its point `at` [lat, lon], no spot): where the car stands and where he stands ──
# The rule of the streets' own kerbside parking (streets.py: S['sides'], the kerb's stretches with a walk behind them —
# cut where a crossing's corner or a driveway's apron is — and the parked cars' car_clear): on the street the place is
# on (its `street`, the map's name; else the nearest street on the ground), on the place's side of it, the car's middle
# where the stretch nearest the place's point lets it stand with its ends KERB_CLEAR m and more from any crossing's kerb
# and inside the stretch; then the kerb manoeuvre (kerb_park: parked()). He stands on the walk 6 m behind the car,
# looking at it (as at the hand-built spots), clear of a tree, a lamp or a pole by 2 m; the car's side KERB_GAP from the kerb's face; `walk` is the piece of walk there (KERB_WALK m either way along the kerb). The tiles know no
# hydrants or red kerbs: none is avoided.
KERB_CLEAR, KERB_WALK, CAR_HALF, KERB_REACH, CAR_SIDE, KERB_GAP, FOOT_BACK, FOOT_CLEAR = 6.0, 12.0, 2.4, 80.0, 0.915, 0.45, 6.0, 2.0   # (CAR_SIDE: a Camry's half width; KERB_GAP: its side from the kerb's face)
COMPASS = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}
def xz_of(ll): return ((ll[1] - LON0) * KX, -(ll[0] - LAT0) * KZ)
def kerb_spot(place, roads, S, tiles):
    P = xz_of(place.get('kerb_at') or place['at']); name = place.get('street')        # (B4: kerb_at: the point the kerb is looked for from, where the place's own lies in the middle of a centre between two streets: 99 Ranch)
    ground = lambda r: not r['bridge'] and r.get('cls') not in ('motorway', 'motorway_link', 'trunk_link', 'primary_link', 'secondary_link', 'tertiary_link') and r.get('name')
    best = None
    for ri, r in enumerate(roads):
        if not ground(r) or (name and r['name'] != name): continue
        for k in range(len(r['p']) - 1):
            d, t = ST.seg_dist(P, r['p'][k], r['p'][k + 1])
            if best is None or d < best[0]: best = (d, ri, k, t)
    if best is None: return None, 'no street%s near its point' % (' named ' + name if name else '')
    reach = place.get('reach', KERB_REACH)                                         # (B2: a centre whose point lies in the middle of its car park gives its own)
    if best[0] > reach: return None, 'the map has no%s street within %.0f m of its point (the nearest is %.0f m off): its blocks are not fetched' % (' ' + name if name else '', reach, best[0])
    _, ri, k, t = best; r = roads[ri]; (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]; u = unit(bx - ax, bz - az); rt = (-u[1], u[0])
    d0 = r['cl'][k] + t * (r['cl'][k + 1] - r['cl'][k]); sg = 1 if (P[0] - ax) * rt[0] + (P[1] - az) * rt[1] > 0 else -1
    nodes = set(r['nd']); cross = []                                                # where other streets meet it: their kerb from its node
    for q in roads:
        if q is r or q['bridge']: continue
        for n in set(q['nd']) & nodes: cross.append((r['cl'][r['nd'].index(n)], q.get('hw', 3.0)))
    runs = S['sides'].get((ri, sg), [])
    # (B2) the kerb where it is LAID on that side (a roadway with a turn bay lies off its line: Rosecrans Avenue, a metre), and the
    # walk as the tiles have it: raised for 6 m and more past either end of the car (a drive's apron or a corner ends it) and
    # under his feet
    edge = lambda d: sg * ST.laid_edge(r, d, sg)
    spot0 = at(r['p'], r['cl'], d0)[0]; walks_, aprons_ = [], []
    for (ti, tj), t in tiles.items():
        ox, oz = ti * T, tj * T
        if abs(ox + 250 - spot0[0]) > 500 or abs(oz + 250 - spot0[1]) > 500: continue
        def ring(v, k0):
            out, x, z = [], 0, 0
            for q in range(k0, len(v) - 1, 2): x += v[q]; z += v[q + 1]; out.append((ox + x / 100, oz + z / 100))
            return out
        for v in t.get('k', []):
            if v[0] not in (3, 4, 5): continue
            x = z = 0; A_, B_ = [], []
            for q in range((len(v) - 1) // 4): x += v[1 + 4 * q]; z += v[2 + 4 * q]; A_.append((ox + x / 100, oz + z / 100)); B_.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
            if len(A_) > 1: (aprons_ if v[0] == 5 else walks_).append(SPolygon(A_ + B_[::-1]).buffer(0))
        for v in t.get('w', []):
            if v[0] in (3, 4, 5) and len(v) > 2 + 2 * v[1] + 5: (aprons_ if v[0] == 5 else walks_).append(SPolygon(ring(v, 2 + 2 * v[1])).buffer(0))
        for v in t.get('c', []):
            if len(v) > 6: walks_.append(SPolygon(ring(v, 1)).buffer(0))
    wtree, atree = STRtree(walks_), STRtree(aprons_)
    def raised(x, z): q = SPoint(x, z); return any(walks_[int(k_)].distance(q) < 0.03 for k_ in wtree.query(q.buffer(0.03))) and not any(aprons_[int(k_)].contains(q) for k_ in atree.query(q))
    def off(d, o): (x, z), i_ = at(r['p'], r['cl'], max(0.0, min(r['cl'][-1], d))); u_ = unit(r['p'][i_ + 1][0] - r['p'][i_][0], r['p'][i_ + 1][1] - r['p'][i_][1]); e_ = d - max(0.0, min(r['cl'][-1], d)); return (x + u_[0] * e_ - u_[1] * sg * o, z + u_[1] * e_ + u_[0] * sg * o)   # (past the way's end: straight on)
    runs_on = lambda d: all(raised(*off(d + s_ * (CAR_HALF + 0.25 * j_), edge(d) + 0.4)) for s_ in (-1, 1) for j_ in range(int((KERB_CLEAR + 0.6) / 0.25) + 1))
    ok = lambda d: any(a + CAR_HALF + 0.2 <= d <= b - CAR_HALF - 0.2 for a, b in runs) and all(abs(d - c) >= CAR_HALF + KERB_CLEAR + hw for c, hw in cross) and runs_on(d)
    cand = sorted((abs(i * 0.5), d0 + i * 0.5) for i in range(-400, 401)); e = None
    for _, d in cand:                                                              # (B2: the first stretch of kerb that has room for the car AND a place for him by it)
        if not (0 <= d <= r['cl'][-1] and ok(d)): continue
        (bxz, i) = at(r['p'], r['cl'], d); u = unit(r['p'][i + 1][0] - r['p'][i][0], r['p'][i + 1][1] - r['p'][i][1]); rt = (-u[1], u[0])
        side = max(COMPASS, key=lambda c: COMPASS[c][0] * rt[0] * sg + COMPASS[c][1] * rt[1] * sg)
        kf = edge(d)                                                                   # (the kerb's face, from the way's line: the streets' own)
        kerb = dict(b=[round(bxz[0], 2), round(bxz[1], 2)], street=r['name'], side=side, words=shown(r), inset=round(r['hw'] - (kf - CAR_SIDE - KERB_GAP), 3), **({'way': r['id']} if r['oneway'] else {}))
        pk = parked(roads, [], dict(park=kerb_park(kerb)['park'], b=tuple(kerb['b'])))
        _, w = ST.side_of(r, sg); hw = kf
        hd = lambda dx, dz: round((math.degrees(math.atan2(dz, dx)) + 90) % 360, 1)
        # he stands on the walk FOOT_BACK m behind the car (on the way it came), looking at it, clear of a tree, a palm, a lamp,
        # a sign or a signal's pole by FOOT_CLEAR m (the tiles' own points); else the nearest such place further back or nearer
        nose = COMPASS[NOSE[side]]; fs = 1 if u[0] * nose[0] + u[1] * nose[1] > 0 else -1
        stuff = []
        for (ti, tj), t in tiles.items():
            if abs(ti * T + 250 - bxz[0]) > 300 or abs(tj * T + 250 - bxz[1]) > 300: continue
            stuff += [(q[1] / 10 + ti * T, q[2] / 10 + tj * T) for q in t.get('p', []) if q[0] in (0, 1, 2, 4)] + [(q[0] / 10 + ti * T, q[1] / 10 + tj * T) for q in t.get('s', [])]
        def stand(e):
            (q, _) = at(r['p'], r['cl'], max(0, min(r['cl'][-1], d - fs * e))); return (q[0] + rt[0] * sg * (hw + w / 2), q[1] + rt[1] * sg * (hw + w / 2))
        clear = lambda p: all(math.hypot(p[0] - x, p[1] - z) >= FOOT_CLEAR for x, z in stuff)
        near_ = lambda e: math.hypot(stand(e)[0] - pk['x'], stand(e)[1] - pk['z']) < 7.6 and all(raised(stand(e)[0] + ex, stand(e)[1] + ez) for ex, ez in ((0, 0), (0.25, 0), (-0.25, 0), (0, 0.25), (0, -0.25)))   # (by his car, and on the walk with both feet)
        e = next((e for e in [FOOT_BACK + k * 0.5 for k in range(13)] + [FOOT_BACK - k * 0.5 for k in range(1, 7)] if 0 <= d - fs * e <= r['cl'][-1] and near_(e) and clear(stand(e))), None)
        if e is not None: break
    else:
        return None, 'no stretch of kerb on its side of %s clear of its crossings within 200 m' % r['name']
    fx, fz = stand(e); cx, cz = pk['x'], pk['z']
    walk = [at(r['p'], r['cl'], max(0, min(r['cl'][-1], v)))[0] for v in [min(d, d - fs * e) - KERB_WALK + k * 2 for k in range(int((abs(e) + 2 * KERB_WALK) / 2) + 1)]]
    band = lambda o: [(round(x + rt[0] * sg * o, 2), round(z + rt[1] * sg * o, 2)) for x, z in walk]
    lo = [p for p in band(hw + 0.05)]; hi = [p for p in band(hw + w - 0.05)][::-1]
    return dict(id='le-duong', name='lề đường', car=[pk['x'], pk['z'], hd(math.cos(pk['a']), math.sin(pk['a'])), 0.0], foot=[round(fx, 2), round(fz, 2), hd(cx - fx, cz - fz)],
                street=r['name'], walk=[list(p) for p in lo + hi], kerb=kerb, clear=round(min([math.hypot(fx - x, fz - z) for x, z in stuff] or [99]), 2),
                src='the bake (world.py kerb_spot): the kerb of %s on the place\'s side, nearest its point, clear of crossings by %.0f m' % (r['name'], KERB_CLEAR)), None
          # (the places the atlas gives spots; main() adds those the bake finds a kerb for)

# ── (E) a stall in the place's own car park, instead of the kerb of the big street before it ──
# Nobody stands his car at the kerb of South Western Avenue to eat in a plaza with a car park. lots.json has a row for each such place: the
# lot's own ways (the map's service ways, any of whose mouths he may take), the aisle and the stall (its middle: one the tiles paint, near the
# door, left empty: which one was his no picture says, GUESSED), and where a person stands at the door. The stall is nose in from its aisle; he
# gets out at its tail, on the door's side, his face to the door. `aisles`: ways the map gives no kind, seen with stalls along them.
LOT_BACK, LOT_ASIDE = 3.5, 1.3                                                    # m: from the stall's middle back into the aisle, and to the door's side
def lot_spot(W, place, service, S, roads):
    row = LOTS.get(place['id'])
    if not row: return None, None
    sv = next((s for s in service if s['id'] == row['aisle']), None)
    if sv is None: return None, 'the map has no way %s, its aisle in lots.json' % row['aisle']
    sx, sz = row['stall']; d, k, t = min((ST.seg_dist((sx, sz), sv['p'][k], sv['p'][k + 1])[0], k, ST.seg_dist((sx, sz), sv['p'][k], sv['p'][k + 1])[1]) for k in range(len(sv['p']) - 1))
    (ax, az), (bx, bz) = sv['p'][k], sv['p'][k + 1]; px, pz = ax + (bx - ax) * t, az + (bz - az) * t
    if not sv['hw'] + 1.5 < d < sv['hw'] + 4.0: return None, 'its stall in lots.json lies %.1f m from the aisle' % d
    # the drive ends beside the stall: a point of the map of its own there
    nid = 'lot@' + place['id']; W.xz[nid] = (px, pz); W.nodes[nid] = (LAT0 - pz / KZ, LON0 + px / KX); sv['nd'] = sv['nd'][:k + 1] + [nid] + sv['nd'][k + 1:]; sv['p'] = sv['p'][:k + 1] + [(px, pz)] + sv['p'][k + 1:]; sv['cl'] = lens(sv['p'])
    n = unit(sx - px, sz - pz); u = (-n[1], n[0]); D = row['door']; hd = lambda dx, dz: round((math.degrees(math.atan2(dz, dx)) + 90) % 360, 1)
    sg = 1 if (D[0] - sx) * u[0] + (D[1] - sz) * u[1] >= 0 else -1; fx, fz = sx - n[0] * LOT_BACK + u[0] * sg * LOT_ASIDE, sz - n[1] * LOT_BACK + u[1] * sg * LOT_ASIDE
    # its mouths at a signal: he waits there for the light, before the walk (`mouths`: x, z, and the way out)
    rec_ = {r['ri']: r for r in roads}; mouths = []
    for q in service:
        if q['id'] not in row['ways']: continue
        for e, m in enumerate(q['nd']):
            ji = S['jat'].get(m)
            if ji is None or not S['junctions'][ji]['signal']: continue
            arms = [l['r'] for l in S['junctions'][ji]['legs']]
            for way in (q['p'][e:], q['p'][e::-1]):
                if len(way) < 2: continue
                cw = lens(way); v = 0.0
                while v < min(cw[-1], 45.0) and any(ST.line_dist(at(way, cw, v)[0], r_['p']) < r_['hw'] + ST.WALKW + 1.5 for r_ in arms): v += 0.5
                if v < min(cw[-1], 45.0): x_, z_ = at(way, cw, v)[0]; u_ = at(way, cw, max(0.0, v - 2.0))[0]; h_ = unit(u_[0] - x_, u_[1] - z_); mouths.append([round(x_, 2), round(z_, 2), round(h_[0], 3), round(h_[1], 3)])
    return dict(id='bai-xe', name='bãi xe', car=[round(sx, 2), round(sz, 2), hd(*n), 0.0], foot=[round(fx, 2), round(fz, 2), hd(D[0] - fx, D[1] - fz)], door=[round(D[0], 2), round(D[1], 2)],
                lot=dict(b=[round(px, 2), round(pz, 2)], a=round(math.atan2(n[1], n[0]), 4), ways=list(row['ways']), aisle=row['aisle'], **({'mouths': mouths} if mouths else {})),
                src='the bake (world.py lot_spot): a stall of the place\'s own car park (lots.json): GUESSED which one was his'), None

DOOR_FAR, DOOR_OUT, DOOR_EDGE = 50.0, 0.25, 3.0
DOOR_OVER = (12.0, 3.0)                                # a dot farther than this from where he stands hangs this high
def front_door(W, place, spot):
    """(B3) where the bright dot of a place's inside hangs when no picture shows its door (atlas: `door` null): on the front of the building
    its point lies in (else the nearest within 30 m) — of the walls that face him as he stands by his car, the spot nearest the
    place's point — a guess, said so in the atlas; too far off to be touched from the kerb (DOOR_FAR), it hangs over the walk's
    back edge beside him instead, on the place's side → [x, y, z]: y a man's eye's height, or, on a front that lies behind a car park,
    over the roofs of what is parked before it (DOOR_OVER: hidden by them, it could not be found)"""
    if place.get('dot'): return [float(v) for v in place['dot']]                      # (w41: said outright: the inside of a parked car has no door)
    if spot.get('door'): return [spot['door'][0], 1.5, spot['door'][1]]              # (E: where a person stands at the door, as it was seen: lots.json)
    P = xz_of(place['at']); F = spot['foot'][:2]; best = None
    for tg, nd in W.ways.values():
        if tg.get('building') in (None, 'no', 'roof'): continue
        p = W.pts(nd)
        if len(p) < 4 or min(math.hypot(x - P[0], z - P[1]) for x, z in p) > 200: continue
        g = SPolygon(p).buffer(0); d = g.distance(SPoint(P))
        if d < 30 and (best is None or d < best[0]): best = (d, p, g)
    if best:
        _, p, g = best; sg = 1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:])) > 0 else -1; hit = None
        for a, b in zip(p, p[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 1.5: continue
            n = ((b[1] - a[1]) / L * sg, -(b[0] - a[0]) / L * sg)                 # (out of the building)
            t = max(0.8 / L, min(1 - 0.8 / L, ((P[0] - a[0]) * (b[0] - a[0]) + (P[1] - a[1]) * (b[1] - a[1])) / L ** 2)) if L > 1.6 else 0.5
            q = (a[0] + (b[0] - a[0]) * t + n[0] * DOOR_OUT, a[1] + (b[1] - a[1]) * t + n[1] * DOOR_OUT)
            if (F[0] - q[0]) * n[0] + (F[1] - q[1]) * n[1] <= 0 or SLine([q, F]).crosses(g): continue
            d = math.hypot(q[0] - P[0], q[1] - P[1])
            if hit is None or d < hit[0]: hit = (d, q)
        if hit and math.hypot(hit[1][0] - F[0], hit[1][1] - F[1]) <= DOOR_FAR: return [round(hit[1][0], 2), DOOR_OVER[1] if math.hypot(hit[1][0] - F[0], hit[1][1] - F[1]) > DOOR_OVER[0] else 1.5, round(hit[1][1], 2)]
    w = spot['walk']; back = w[len(w) // 2:]; m = min(back, key=lambda q: math.hypot(q[0] - F[0] - (P[0] - F[0]) * 0.02, q[1] - F[1] - (P[1] - F[1]) * 0.02))
    u = unit(P[0] - F[0], P[1] - F[1]); return [round(m[0] + u[0] * 0.3, 2), 1.5, round(m[1] + u[1] * 0.3, 2)]
# ── bridges: how a bridge meets what is under it ──
# A bridge's piers (bents: one column under a ramp, two or three across a freeway's deck, a cap over them) stand on
# ground nothing else uses (world.py: ground_free, under_deck) — never on a street's pavement, a walk, an apron, the
# paving where streets meet, a service way, a site built by hand, or through a lower deck. Where the deck is more than
# PIER_UP high they stand about every PIER_EVERY metres, moved along the deck to where the ground is free; no span is
# longer than PIER_SPAN where there is free ground within it: 60 m, about the most a Caltrans cast-in-place box girder
# spans, and enough to carry a freeway across a six-lane street and its walks at the skews here (I-405 over Inglewood
# Ave: 36 m of pavement and walk at 50° is 47 m along the deck). A span with no free ground within it is left longer
# and counted. A column's footing within PIER_FOOT across; no two bents nearer than PIER_MIN.
PIER_UP, PIER_EVERY, PIER_SPAN, PIER_MIN, PIER_FOOT = 4.0, 34.0, 60.0, 12.0, 2.4   # (a column is 1.6 m square: its corners lie within 1.13 m of its middle)
PIER_EDGE = 1.5                            # (round 8, lines2) a column's middle from the nearest roadway (a street's strip, its gutter, the paving where streets meet, a service way): the standing rule's — its radius as standing.py tests it (0.8) + KERB_CLEAR 0.45 (AASHTO 1.5 ft from a curb's face, from memory) + 0.25 for the tiles' rounding of its place (dm) and its angle (degrees)
PIER_EDGE_ON = os.environ.get('PIER_EDGE', '1') == '1'
PIER_CLEAR, PIER_STRADDLE = 5.1, 14.0      # a straddle bent's cap clears the 5.1 m a street must have over it (16 ft 9 in, Caltrans HDM 309.2); its columns stand at most this far beyond the deck's edges
DECK_TAPER = 50.0 if XS.ON else 20.0                       # m along per metre a deck widens where it runs on from a narrower one (a lane added: about 1 in 20 each side) — round 7 freeway tried 50:1 on one side (HDM 504.2(3)) with xsec.py's shifts; back to 20 with them off (bake 7)
WALK_CLEAR = 0.5                          # m: a walk stops this short of the edge of a deck on fill, where its wall stands (the wall's foot is looked for 0.3 m round)
GROUND_FADE = 15.0                        # m: where a way leaves the ground (HT_UP) its piece off the ground comes down to meet the piece on it, no step
MOUTHS, HELD = [], set()                  # (set by the bake: the ramps held level across a street by rule, and where each crosses its walk)
STRETCHES = []                            # (round 7, streets) the stretches: lists of road indices of one street laid at one width
STREET_HITS = {}                          # (round 7, streets) {audit: [(x, z)]} — counted over the map and the corridor in main()
STREET_AUDIT = {}                         # (round 7, streets) index.json `street_audit`: {audit: {map, corridor, at}}
CORRIDOR = ('esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c')
UNPLANTED = []                            # (round 7, streets) trees and palms the bake did not plant: they stood on a carriageway (plant7.py)
STREET_A = {}                             # (round 7, streets) what the stretch rule did, and its audits (index.json `street_audit`)
def clear_view(tiles, found):
    """(E) from where he gets out in a place's own car park he sees its door: no parked car stands in the line from his eye to it (which stalls are taken is chance). → how many went"""
    from shapely.geometry import LineString, Polygon as SPolygon
    gone = 0
    for s in (s for v in found.values() for s in v if s.get('lot') and s.get('door')):
        (x0, z0), (x1, z1) = s['foot'][:2], s['door']; see = LineString([(x0, z0), (x1, z1)])
        for i in range(int((min(x0, x1) - 4) // T), int((max(x0, x1) + 4) // T) + 1):
            for j in range(int((min(z0, z1) - 4) // T), int((max(z0, z1) + 4) // T) + 1):
                t = tiles.get((i, j)); left = []
                for q in (t or {}).get('p', []):
                    if q[0] == 5:
                        cx, cz, a = q[1] / 10 + i * T, q[2] / 10 + j * T, math.radians(q[3]); ca, sa = math.cos(a), math.sin(a)
                        if see.distance(SPolygon([(cx + ca * u - sa * v, cz + sa * u + ca * v) for u, v in ((-2.4, -0.95), (2.4, -0.95), (2.4, 0.95), (-2.4, 0.95))])) < 0.2: gone += 1; continue
                    left.append(q)
                if t and 'p' in t: t['p'] = left
    return gone
def of_homes(t):
    """is a tile one of homes: what lies under everything there is yards (`g`)"""
    return sum(1 for b in t['b'] if b[1] in (0, 1, 9)) * 2 > len(t['b']) and len(t['b']) > 20
LOT_OVER, LOT_GAP = 32, 6.0                                                         # `a`: a lot's ground laid over what is under it (tilework.js: over the yards and the greens, under the drives); m: half of what lies between two rows and is paved with them
def lot_ground(tiles, counts, stand=()):
    """(26/12) A car park is paved, whatever the ground round it is: where a run of stalls stands on the ground of homes (a tile's `g`, the map's residential land `u`) or on a green of
    the map's, its stalls and what lies between its rows — the aisle, the ends — are laid as a lot's ground (`a`, kind 0 + LOT_OVER). The lawns the map or a row gives stay (all but the
    one the lot itself stands on, a park's). SEEN on the satellite picture of 26/12/2026 beside every place looked at; a quarter of the region's stalls stood on grass.
    stand: where he stands in a car park (x, z): its rows within 8 m, and the ground at his feet, are laid too where the map's own paving lies there, 5 cm lower than a lot."""
    from shapely.geometry import Polygon as SPolygon, Point as SPoint, box as sbox; from shapely.ops import unary_union; from shapely.strtree import STRtree
    P = lambda q, i, j: [(q[k] / 10 + i * T, q[k + 1] / 10 + j * T) for k in range(1, len(q) - 1, 2)]
    quads, n_, land = [], 0, {}
    for (i, j), t in tiles.items():
        land[(i, j)] = (1 if of_homes(t) else 0, [(q[0], SPolygon(P(q, i, j)).buffer(0)) for q in t.get('u', ()) if len(q) >= 7], [[q[0] & 15, SPolygon(P(q, i, j)).buffer(0), False, q[0] >= LOT_OVER] for q in t.get('a', ()) if len(q) >= 7])
    for (i, j), t in sorted(tiles.items()):
        for q in t.get('sl', ()):
            x, z, dx, dz, lx, lz = [v / 100 for v in q[:6]]; x += i * T; z += j * T; n = q[6] - 1; m = SPoint(x + dx * n / 2 + lx / 2, z + dz * n / 2 + lz / 2); on = []
            g, U, A = land.get((int(math.floor(m.x / T)), int(math.floor(m.y / T)))) or (0, (), ())   # (the ground of the square its middle lies in)
            for k, p in U:
                if p.contains(m): g = k
            for a in A:
                if a[1].contains(m): g = 1 if a[0] == 1 else 0; on += [a] if a[0] == 1 else []
            if any(a[3] and a[0] == 0 and a[1].contains(m) for a in A): g = 0                # (the map's own lot in a park: greens.py has laid it over the park already)
            if g != 1 and not (stand and any(SPoint(p_).distance(SLine([(x + lx / 2, z + lz / 2), (x + dx * n + lx / 2, z + dz * n + lz / 2)])) < 8.0 + math.hypot(lx, lz) / 2 for p_ in stand)): continue
            for a in on: a[2] = True                                               # (a green the lot stands on is no lawn beside it)
            d = math.hypot(dx, dz) or 1e-9; l = math.hypot(lx, lz) or 1e-9; ux, uz, vx, vz = dx / d * 0.3, dz / d * 0.3, lx / l * 0.4, lz / l * 0.4; n_ += n
            quads.append(SPolygon([(x - ux - vx, z - uz - vz), (x + dx * n + ux - vx, z + dz * n + uz - vz), (x + dx * n + ux + lx + vx * 0.7, z + dz * n + uz + lz + vz * 0.7), (x - ux + lx + vx * 0.7, z - uz + lz + vz * 0.7)]))
    counts['car parks: stalls whose ground was yards or a green, paved now'] = n_
    if not quads: return
    feet = STRtree(quads); quads += [sbox(x - 1.6, z - 1.6, x + 1.6, z + 1.6) for x, z in stand if any(quads[k].distance(SPoint(x, z)) < 8.0 for k in feet.query(SPoint(x, z).buffer(8.0)))]
    whole = unary_union([unary_union(quads).buffer(LOT_GAP, quad_segs=3).buffer(0.2 - LOT_GAP, quad_segs=3)] + quads)   # (… and what lies between two rows, up to twice LOT_GAP: the aisle, a lane, the strip between two rows nose to nose)
    rows = STRtree(quads); lawns = [a[1] for g, U, A in land.values() for a in A if a[0] in (1, 3, 4) and not a[2]]; tree = STRtree(lawns) if lawns else None; m2 = 0.0
    def whole_pieces(g):                                                           # (an outline of the tiles has no holes: a piece with one is cut in two through it)
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type != 'Polygon' or p.area < 2.0: continue
            if not p.interiors: yield p; continue
            c = p.interiors[0].centroid; x0, z0, x1, z1 = p.bounds
            for b in (sbox(x0 - 1, z0 - 1, c.x, z1 + 1), sbox(c.x, z0 - 1, x1 + 1, z1 + 1)): yield from whole_pieces(p.intersection(b))
    for g in getattr(whole, 'geoms', [whole]):
        near_ = [lawns[k] for k in tree.query(g)] if tree else []
        if near_: g = unary_union([g.difference(unary_union(near_)).buffer(-0.15, join_style=2).buffer(0.15, join_style=2)] + [quads[k] for k in rows.query(g, predicate='intersects')])   # (a lawn's edge over a stall: the stall is paved)
        x0, z0, x1, z1 = g.bounds if not g.is_empty else (0, 0, -1, -1)
        for i in range(int(math.floor(x0 / T)), int(math.floor(x1 / T)) + 1):
            for j in range(int(math.floor(z0 / T)), int(math.floor(z1 / T)) + 1):
                if (i, j) not in tiles: continue
                for p in whole_pieces(g.intersection(sbox(i * T, j * T, (i + 1) * T, (j + 1) * T))):
                    c = list(p.simplify(0.1).exterior.coords)[:-1]
                    if len(c) < 3: continue
                    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1])) < 0: c = c[::-1]
                    tiles[(i, j)].setdefault('a', []).append([LOT_OVER] + [int(round(v)) for x, z in c for v in ((x - i * T) * 10, (z - j * T) * 10)]); m2 += p.area; counts['car parks: pieces of ground'] += 1
    counts['car parks: ground paved, m2'] = int(round(m2))
OVER_WALK = []                            # [x, z]: a deck on fill whose edge hangs over a walk or an apron, no wall under it (index.json; none)
ABUT_OUT = []                             # [x, z, m]: where a bridge's end lies over paving, no abutment (written to index.json)
STEPS = []                                # [x, z, m]: where a deck meets a way on the ground with a step (written to index.json)
LONG_SPANS = []                           # [x, z, m]: the middle of each span left longer (written to index.json)
SPAN_WHO = [None]                         # (xsec4) the structure whose piers are being placed (SPAN_WHO=1 prints each long span's owner)
DESCRIBE_ONLY = True                      # (xsec3, round 8: still so for two ramps and for decks at another height — drawn in map-wide, #0 (two ramps part) met a parapet: bench b13; ONLY a freeway and a ramp beside it at one level are drawn in with the rule on: DRAW_FWY)
DRAW_FWY = XS.ON                          # (xsec3: one surface along a side-by-side stretch — each deck drawn in to the middle between the lanes' edges) (freeway, bake 6) terminal_sides only describes the terminals (index.json `terminals`): its drawing-in of ramps and shoulders is off — see notes/w7-freeway.md
_FORKS = None
def fork_at(x, z):
    """(w45) the row of freeway.json `forks` for the node there, or None"""
    global _FORKS
    if _FORKS is None: _FORKS = json.load(open(os.path.join(HERE, 'freeway.json'))).get('forks', {}).get('rows', [])
    return next((q for q in _FORKS if math.hypot(q['at'][0] - x, q['at'][1] - z) < 3.0), None)


GORE_SEEN, GORE_STEEP = 12.5, 1.6         # m (w41): at I-405's ramps the paving between the two lanes runs on, flush, to where they lie some 13 m apart (the aerial picture; no barrier, no barrels), and only then the earth begins · and no further than the ramp's lane lies this much above or below the freeway's
NOSE_GAP = 7.0                            # m (freeway): the physical nose of a gore, where its two travelled ways' edges are this far apart — HDM 504.2: the paved gore runs from where the edges part to "the 23-foot point" (read in the text by the survey; Figure 504.2A/B not legible)
TERM_MORE = {}                            # (xsec) ramp id → [(freeway id, the ramp's length, rows)]: a ramp beside a freeway away from its own ends (terminals_whole)
PAINT_AUDIT = {}                          # (paint) index.json `paint`: the audits of the terminals' paint and the freeway's signs (paint.py)
TERMINALS = []                            # (freeway → paint) every entrance, exit, and join or parting of two ramps: index.json `terminals` (README: "Terminals")
XEND = {}                                 # (freeway) (road id, 0 its start / 1 its end) → its deck's left edge, its lanes' left and right edges, its deck's right edge: metres right of the map's line, as written (the joins' audit)
DECK_PIECES = []                          # [((i, j), index in the tile's f, road id)]: each deck piece's way, for decks.py's audits
SITE_GROUND = [tuple(a) for a in HUEOI['walk']['area'] + AMIE['walk']['area']] + [(GARAGE['x0'], GARAGE['z0'], GARAGE['x1'], GARAGE['z1'])]   # x0, z0, x1, z1

# The cars of the hotel place's own page: from where to where each lane of them runs (Sepulveda south and north,
# Mariposa east and west: the ends of those roadways just beyond that place's ground), and the speed they keep (m/s).
ESA_TRAFFIC = [((-125.6, -279.9), (-116.5, 281.2), 15.0), ((-100.7, 267.9), (-108.5, -335.6), 15.0), ((-309.0, -79.5), (781.4, -80.3), 12.0), ((781.4, -80.3), (-309.0, -79.5), 12.0)]
ESA_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'esa-el-segundo-2015'))
FEEL_KEYS = ('arrived', 'over', 'lean', 'straightM', 'straightBy', 'straightLongest', 'wheelOnStraight', 'rollOnStraight', 'sideOnStraight', 'yawOnStraight', 'perMin', 'wheelRate', 'wheelRateAt', 'sideJerk', 'sideJerkAt', 'pedal', 'events', 'jerk', 'stops', 'redRun', 'reds', 'off', 'gate', 'garGrade', 'garGradeRate', 'yTop', 'grade', 'push', 'pushAt')   # (what index.json `feel` keeps of each route's measures)
ROUTE_AUDIT, HELD_ROUTES, DECK_AUDIT, FELT = {}, [], {}, {}   # (FELT: each built route's measures as driven, feel())
CLOSE_L, CLOSE_R = 1 << 26, 1 << 27       # a point's bits (walls): the segment from it to the next has a wall closing its fill on the left, right, where no parapet stands (tilework.js)
RAIL_L, RAIL_R = 1 << 28, 1 << 29         # a point's bits (parapet): the segment from it to the next has a rail on the left, right — its edge is the outer edge of the decks at its height there (walls_closing_fill; tilework.js)
END_CLOSED = 1 << 30                      # a point's bit (parapet): this end of the piece (its first or last point) is closed — a wall down to the ground and a rail across it (closing_ends; tilework.js)
RAIL_STARTS = []                          # [x, z, h, tile, piece, what is there]: where a rail on an outer edge begins at height facing its traffic (index.json `rail_starts`)
RAIL_ON = 8.0                             # m (parapet): a rail that begins within this of where another's run ends, behind it, goes on from it (the edges of two decks at a joint lie up to a lane and a shoulder apart — 6.1 m at (800, −919); GUESSED)
CUSH_GORE = 10.0                          # m (xsec5): two rails beginning at the two sides of one paved gore's end, at most this apart, are one nose (the gore at its nose: NOSE_GAP between the lanes, the shoulders beside — GUESSED bound)
CUSH_D, CUSH_ROWS, CUSH_PAIR = 0.9, 5, 3.0   # m, rows, m (parapet): a crash cushion's sand barrels — about 3 ft across (GUESSED: A81A not read), five rows; two rails beginning within 3 m of each other share one nose
WALL_UP = 0.005                           # m (walls): a deck's side is closed by its wall wherever it stands above the ground — not only from 0.25 m up, where its parapet begins: the 0–0.25 m under a ramp's low end was open, and an eye in the cut beside it saw in under the deck to the back of its far wall (esa-amie-inglewood 3254 m, bake walls/bake2)
FILL_SEAM = 0.2                           # m: a deck's edge is in another's fill where the point this far outside it is (a seam narrower than this between two decks side by side is taken as closed)
FILL_OPEN = []                            # [x, z, m, tile, piece]: a deck on fill open at its side (index.json; none)
FILL_THROUGH = []                         # [x, z, y, tile, piece]: half metres of a wall closing fill that stand over another deck lower down (index.json: the step between two decks a little apart in height)

XSEC_AUDIT = {}                           # (freeway) index.json `xsec`: the carriageways' cross-section — counts that are 0 by the rule, and what the rule did
XSEC_STEPS = []                           # [x, z, m, what]: each join or terminal whose edge or lane line steps (index.json `xsec_steps`)
def xsec_probe(tiles):
    """(freeway) a few deck points whose flags use the bits above 30, with what Python reads in them — checks.mjs reads
    the same numbers with the page's decoder (tilework.js deckBits): JavaScript's bit operators see 32 bits only"""
    want = {'ll': None, 'lr': None, 'med': None, 'slope': None}
    for (i, j), t in sorted(tiles.items()):
        for fi, f in enumerate(t.get('f', [])):
            for k in range((len(f) - 6) // 4):
                v = f[9 + 4 * k]; got = dict(ll=(v >> 32) & 255, lr=(v >> 40) & 255, med=(v >> 31) & 1, slope=(v >> 48) & 3)
                for key in want:
                    if want[key] is None and got[key]: want[key] = ['%d_%d' % (i, j), fi, k, got['ll'] / 10, got['lr'] / 10, got['med'], got['slope']]
    return [q for q in want.values() if q]


def xsec_audit(tiles, roads):
    """(freeway, round 7) the cross-section's audits, over the whole map: at every join of two ways of one road end to
    end (xsec.JOINS) the edge that runs on (the deck's and the lanes') steps sideways by more than 0.15 m; where no
    third way meets there, the other edge too; at every terminal (a mainline's two ways through a node a ramp meets)
    the mainline's edge away from the ramp; the two directions' paving overlapping; lanes narrower than 3.3 or wider
    than 4.0 m as the tiles draw them (a tapering lane apart: its taper is the lane ending)"""
    rid = {r['id']: r for r in roads}; XSEC_AUDIT.clear(); XSEC_STEPS[:] = []
    n_j = n_step = n_other = n_t = n_tstep = 0
    for a, b, keep, n, third, term in XS.JOINS:
        ea, eb = XEND.get((a, 1)), XEND.get((b, 0))
        if ea is None or eb is None: continue
        n_j += 1; x, z = rid[a]['p'][-1]
        kept = (0, 1) if keep < 0 else (2, 3); other = (2, 3) if keep < 0 else (0, 1)
        st = max(abs(ea[i] - eb[i]) for i in kept)
        if st > 0.15: n_step += 1; XSEC_STEPS.append([round(x, 1), round(z, 1), round(st, 2), 'join: the edge that runs on'])
        if not third:
            so = max(abs(ea[i] - eb[i]) for i in other)
            if so > 0.15: n_other += 1; XSEC_STEPS.append([round(x, 1), round(z, 1), round(so, 2), 'join, no third way: the other edge'])
        if term:
            n_t += 1
            if st > 0.15: n_tstep += 1
    XSEC_STEPS.sort()                                                              # (xsec5: one stated order — x, z —, whatever order the joins came in)
    XSEC_AUDIT['joins of two ways of one road end to end'] = n_j
    XSEC_AUDIT['joins: the edge that runs on (deck or lanes) steps > 0.15 m'] = n_step
    XSEC_AUDIT['joins with no third way: the other edge steps > 0.15 m'] = n_other
    XSEC_AUDIT['terminals: a mainline through a node a ramp meets'] = n_t
    XSEC_AUDIT['terminals: the mainline\'s edge away from the ramp steps > 0.15 m'] = n_tstep
    # the two directions' paving, as xsec.py lays it (lanes, shoulders, the median's)
    ov = 0.0; ovp = 0
    for r in roads:
        xs = r.get('xs')
        if not xs or 'gap' not in xs: continue
        for i, d in enumerate(xs['ds']):
            g = xs['gap'][i]
            if g is None: continue
            sl, med = XS.median_at(r, d)
            if med: continue                                                       # (paved to the middle: the two meet at the barrier)
            if g - 2 * sl < -0.1: ov += XS.STEP / 2; ovp += 1                          # (each direction counts its half)
    XSEC_AUDIT['two directions\' paving overlapping, m'] = round(ov, 1)
    # lanes as the tiles draw them (tilework.js: a deck's own lane width apart — deck_lane — from the side kept; a lane that tapers ends at the edge drawn in)
    bad = pts = 0
    for (ti, tj), t in tiles.items():
        for f in t.get('f', ()):
            if f[0] >= 2: continue
            nn = (len(f) - 6) >> 2; lw = deck_lane(f)
            for i in range(nn):
                v = f[9 + 4 * i]; tl, tr = ((v >> 32) & 255) / 10, ((v >> 40) & 255) / 10; pts += 1
                if (v >> 50) & 1 or (v & 8): continue                                    # (a ramp drawn in to the line it shares with its freeway or another ramp — bit 50 —, or not drawn: its lanes run on the other's paving there)
                if tl > lw + 0.05 or tr > lw + 0.05: bad += 1                 # (more than one lane's width drawn in on a side: a lane besides the tapering one is narrowed)
    XSEC_AUDIT['deck points'] = pts
    XSEC_AUDIT['lanes drawn in by more than their width (a tapering lane apart), points'] = bad
    XSEC_AUDIT.update({'rule: ' + k: v for k, v in sorted(XS.AUDIT.items())})


def walls_closing_fill(tiles, counts, audit=False):
    """(walls) The space under decks on fill is closed all round. A deck low enough to stand on fill leaves out its
    parapet — and with it its wall — on a side where another deck joins it (world.py structure(): the two are one
    pavement there). That is right only where the edge lies in the other's fill; where the two part (a gore) or one
    reaches past the other, the edge is the outside of the fill of both, and nothing closed it: at I-405's gore at
    (2429, −403) the eye on the ground saw in under the decks to the back of a far wall. The RULE, on the pieces as
    the page draws them (after merge_pieces): a segment of a deck's side, off the ground and not a bridge's span, with
    no parapet, has a wall closing its fill (bits CLOSE_L / CLOSE_R at its first point) wherever its edge, FILL_SEAM
    outside it, is not in another deck on fill at its height (−0.15 … +DEPTH; a bridge's span is no fill). So no wall
    stands within a fill two decks share, and none on paving (walls_as_drawn tests these feet too: the fill's underside
    closes it there, as for every wall). audit=True: the audits, from the tiles as written (FILL_OPEN)."""
    segs, pieces = [], []
    for (ti, tj), t in tiles.items():
        for fi, F in enumerate(t.get('f', ())):
            n = (len(F) - 6) // 4
            if n < 2: continue
            X = [F[6 + 4 * i] / 10 + ti * T for i in range(n)]; Z = [F[7 + 4 * i] / 10 + tj * T for i in range(n)]; H = [F[8 + 4 * i] / 100 for i in range(n)]; FL = [F[9 + 4 * i] for i in range(n)]
            WL = [F[2] / 10 - ((f >> 8) & 255) / 10 for f in FL]; WR = [F[3] / 10 - ((f >> 16) & 255) / 10 for f in FL]; R = []
            for i in range(n):
                a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1; R.append((-(Z[b] - Z[a]) / l, (X[b] - X[a]) / l))
            pieces.append(((ti, tj), fi, F, X, Z, H, FL, WL, WR, R))
            for i in range(n - 1):
                j = i + 1; P = [(X[i] - R[i][0] * WL[i], Z[i] - R[i][1] * WL[i]), (X[j] - R[j][0] * WL[j], Z[j] - R[j][1] * WL[j]), (X[j] + R[j][0] * WR[j], Z[j] + R[j][1] * WR[j]), (X[i] + R[i][0] * WR[i], Z[i] + R[i][1] * WR[i])]
                g = SPolygon(P).buffer(0)
                if not g.is_empty: segs.append((g, H[i], H[j], X[i], Z[i], X[j], Z[j], bool(FL[i] & 32 and FL[j] & 32), (ti, tj), fi))
    tree = STRtree([s[0] for s in segs])
    def h_at(s, x, z):
        dx, dz = s[5] - s[3], s[6] - s[4]; L2 = dx * dx + dz * dz or 1e-9; t = max(0.0, min(1.0, ((x - s[3]) * dx + (z - s[4]) * dz) / L2)); return s[1] + (s[2] - s[1]) * t
    def in_fill(x, z, y, own):
        for k in tree.query(SPoint(x, z), predicate='intersects'):
            s = segs[k]
            if (s[8], s[9]) != own and not s[7] and -0.15 <= h_at(s, x, z) - y < DK.DEPTH: return True
        return False
    def under(x, z, y, own):                                                      # (another deck below the wall's top, its surface over the ground: the wall would stand through it)
        for k in tree.query(SPoint(x, z), predicate='intersects'):
            s = segs[k]
            if (s[8], s[9]) != own and 0.25 < h_at(s, x, z) < y - 0.15: return True
        return False
    m_close = m_inside = m_open = m_soffit = 0.0; n_through = 0; cl = []
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X)
        for i in range(n - 1):
            j = i + 1
            if max(H[i], H[j]) <= WALL_UP or min(H[i], H[j]) < -0.05 or (FL[i] & 32 and FL[j] & 32): continue   # (on the ground, in a cut — its own walls and audit —, a bridge's span: fascia and soffit)
            L = math.hypot(X[j] - X[i], Z[j] - Z[i]); m = max(1, int(math.ceil(L / 0.5)))
            for bit, cb, nb, s, w0, w1 in ((1, CLOSE_L, 64, -1, WL[i], WL[j]), (2, CLOSE_R, 128, 1, WR[i], WR[j])):
                on = FL[i] & FL[j] & bit
                if on and not audit: continue
                out = []                                                          # (each sample: in another's fill or not, and the wall's foot under another deck)
                for q in range(m):
                    t = (q + 0.5) / m; rx, rz = R[i][0] + (R[j][0] - R[i][0]) * t, R[i][1] + (R[j][1] - R[i][1]) * t; w = w0 + (w1 - w0) * t; y = H[i] + (H[j] - H[i]) * t
                    x0, z0 = X[i] + (X[j] - X[i]) * t, Z[i] + (Z[j] - Z[i]) * t
                    if y <= WALL_UP: continue
                    out.append((in_fill(x0 + s * rx * (w + FILL_SEAM), z0 + s * rz * (w + FILL_SEAM), y, (ij, fi)), x0 + s * rx * w, z0 + s * rz * w, y))
                if not audit:
                    if not all(c for c, _, _, _ in out): F[9 + 4 * i] |= cb; FL[i] |= cb
                    continue
                wall = bool(on or FL[i] & cb); free = not (FL[i] & FL[j] & nb)
                for c, x, z, y in out:
                    if wall and not on and free and c: m_inside += L / m
                    if wall and not on and free and under(x, z, y, (ij, fi)): n_through += 1; FILL_THROUGH.append([round(x, 1), round(z, 1), round(y, 2), '%d_%d' % ij, fi])
                    if c: continue
                    if wall and not on: m_close += L / m
                    if wall and not free: m_soffit += L / m
                    if not wall:
                        m_open += L / m
                        for p in cl:
                            if math.hypot(p[0] - x, p[1] - z) < 20: p[2] += L / m; break
                        else: cl.append([round(x, 1), round(z, 1), L / m, '%d_%d' % ij, fi])
    if audit:
        FILL_OPEN[:] = [[p[0], p[1], round(p[2], 1), p[3], p[4]] for p in cl]
        counts['bridges: audit: a deck on fill open at its side (no wall, no deck on fill beside it at its height), m'] = round(m_open, 1)
        counts['bridges: audit: places where a deck on fill is open at its side'] = len(cl)
        counts['bridges: audit: walls closing fill that stand through a deck below them, half metres'] = n_through
        counts['bridges: walls closing fill where a side is open to another deck and its edge is not in the other\'s fill, m'] = round(m_close, 1)
        counts['bridges: of those, standing within another deck\'s fill (where two edges cross), m'] = round(m_inside, 1)
        counts['bridges: sides of fill closed by its underside, their foot on paving, m'] = round(m_soffit, 1)

KERB_UP = 0.15                            # m (parapet): a step down off a deck's edge higher than a kerb's (6 in, Caltrans HDM 303.2 type A — from memory, not read) is a drop that wants a rail
EDGE_OPEN = []                            # [x, z, m, tile, piece]: places where a deck's edge drops more than a kerb with no rail and no deck joining it at its height (index.json `edge_open`)
ENDS_OPEN = []                            # [x, z, y, tile, piece, end, why]: ends of pieces off the ground open to a drop, not at the data's edge (index.json `ends_open`)
EDGE_AUDIT = {}                           # (parapet) the counts of both, whole map and the corridor of the two routes (index.json `edge_audit`)
CORRIDOR = ('esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c')   # (ROUND7.md: the two routes; "the corridor" = within 60 m of their lines — an audit's place only, no rule reads it)
def deck_segments(tiles):
    """(parapet) every deck segment as the page draws it → (segs, pieces, tree): segs [(polygon, h0, h1, x0, z0, x1, z1,
    a bridge's span, tile, piece)], pieces [(tile, piece, F, X, Z, H, FL, WL, WR, R)] (the tiles' own f entries)"""
    segs, pieces = [], []
    for (ti, tj), t in sorted(tiles.items()):
        for fi, F in enumerate(t.get('f', ())):
            n = (len(F) - 6) // 4
            if n < 2: continue
            X = [F[6 + 4 * i] / 10 + ti * T for i in range(n)]; Z = [F[7 + 4 * i] / 10 + tj * T for i in range(n)]; H = [F[8 + 4 * i] / 100 for i in range(n)]; FL = [F[9 + 4 * i] for i in range(n)]
            WL = [F[2] / 10 - ((f >> 8) & 255) / 10 for f in FL]; WR = [F[3] / 10 - ((f >> 16) & 255) / 10 for f in FL]; R = []
            for i in range(n):
                a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1; R.append((-(Z[b] - Z[a]) / l, (X[b] - X[a]) / l))
            pieces.append(((ti, tj), fi, F, X, Z, H, FL, WL, WR, R))
            for i in range(n - 1):
                j = i + 1; P = [(X[i] - R[i][0] * WL[i], Z[i] - R[i][1] * WL[i]), (X[j] - R[j][0] * WL[j], Z[j] - R[j][1] * WL[j]), (X[j] + R[j][0] * WR[j], Z[j] + R[j][1] * WR[j]), (X[i] + R[i][0] * WR[i], Z[i] + R[i][1] * WR[i])]
                g = SPolygon(P).buffer(0)
                if not g.is_empty: segs.append((g, H[i], H[j], X[i], Z[i], X[j], Z[j], bool(FL[i] & 32 and FL[j] & 32), (ti, tj), fi))
        for gi, G in enumerate(t.get('ga', ())):                                  # (xsec: a terminal's paved gore, row by row — a deck at its height for what lies beside an edge)
            R_ = [(G[1 + 6 * k] / 10 + ti * T, G[2 + 6 * k] / 10 + tj * T, G[3 + 6 * k] / 100 + 0.01, G[4 + 6 * k] / 10 + ti * T, G[5 + 6 * k] / 10 + tj * T, G[6 + 6 * k] / 100 + 0.01) for k in range(G[0])]
            for a, b in zip(R_, R_[1:]):
                g = SPolygon([(a[0], a[1]), (b[0], b[1]), (b[3], b[4]), (a[3], a[4])]).buffer(0)
                if not g.is_empty: segs.append((g, (a[2] + a[5]) / 2, (b[2] + b[5]) / 2, (a[0] + a[3]) / 2, (a[1] + a[4]) / 2, (b[0] + b[3]) / 2, (b[1] + b[4]) / 2, False, (ti, tj), -1 - gi, (a[:3], b[:3], b[3:], a[3:])))
    return segs, pieces, STRtree([s[0] for s in segs])
def _seg_h(s, x, z):
    if len(s) > 10: return DK.apron_h(*s[10], x, z)                                  # (w41: a paved gore, across its slope too)
    dx, dz = s[5] - s[3], s[6] - s[4]; L2 = dx * dx + dz * dz or 1e-9; t = max(0.0, min(1.0, ((x - s[3]) * dx + (z - s[4]) * dz) / L2)); return s[1] + (s[2] - s[1]) * t
def beside(segs, tree, x, z, y, own):
    """(parapet) what lies at (x, z) beside a deck's edge at height y: None where another deck's surface is there at its
    height or over it by less than a deck's depth (it joins it, or its side closes it), else the height of what is
    below (the highest lower deck, else the ground at 0)"""
    low = None
    for k in tree.query(SPoint(x, z), predicate='intersects'):
        s = segs[k]
        if (s[8], s[9]) == own: continue
        h = _seg_h(s, x, z)
        if -KERB_UP <= h - y < DK.DEPTH: return None
        if h < y - KERB_UP and (low is None or h > low): low = h
    return 0.0 if low is None else (low if low < 0 else max(low, 0.0))
def edges_audit(tiles, counts, within):
    """(parapet) THE AUDIT of a deck's open edge and of an open end, over the whole map, from the tiles as written:
    - a deck's edge (each side, every half metre, FILL_SEAM outside it) that is above what lies beside it — the ground,
      a cut, a lower deck — by more than KERB_UP and has neither a parapet (its bits at both ends, or RAIL_L / RAIL_R)
      nor another deck's surface at its height beside it (EDGE_OPEN, places within 20 m one);
    - an end of a piece (its first or last cross-section, 0.3 m beyond it, at five points across) off the ground more than
      KERB_UP, not in a cut, open to a drop at any of them, and not at the data's edge (no point 5 m round it outside the
      box and blocks built): ENDS_OPEN, with why (on fill / a bridge drawn / an abutment; how many of the five open);
      closed by its own wall and rail (END_CLOSED) it is not open."""
    segs, pieces, tree = deck_segments(tiles); m_open = 0.0; cl = []; EDGE_OPEN.clear(); ENDS_OPEN.clear(); n_edge_end = 0
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X)
        for i in range(n - 1):
            j = i + 1
            if max(H[i], H[j]) <= KERB_UP or min(H[i], H[j]) < -0.05 or (FL[i] & 8 and FL[j] & 8): continue   # (on the ground, a kerb's height or less; in a cut: its walls and barriers, the cuts' audit; a deck lying wholly in a wider one: not drawn)
            L = math.hypot(X[j] - X[i], Z[j] - Z[i]); m = max(1, int(math.ceil(L / 0.5)))
            for bit, rb, s, w0, w1 in ((1, RAIL_L, -1, WL[i], WL[j]), (2, RAIL_R, 1, WR[i], WR[j])):
                if (FL[i] & FL[j] & bit) or FL[i] & rb: continue
                for q in range(m):
                    t = (q + 0.5) / m; rx, rz = R[i][0] + (R[j][0] - R[i][0]) * t, R[i][1] + (R[j][1] - R[i][1]) * t; w = w0 + (w1 - w0) * t; y = H[i] + (H[j] - H[i]) * t
                    x0, z0 = X[i] + (X[j] - X[i]) * t, Z[i] + (Z[j] - Z[i]) * t
                    if y <= KERB_UP: continue
                    lo = beside(segs, tree, x0 + s * rx * (w + FILL_SEAM), z0 + s * rz * (w + FILL_SEAM), y, (ij, fi))
                    if lo is None or y - lo <= KERB_UP: continue
                    m_open += L / m; x, z = x0 + s * rx * w, z0 + s * rz * w
                    for p in cl:
                        if math.hypot(p[0] - x, p[1] - z) < 20: p[2] += L / m; break
                    else: cl.append([round(x, 1), round(z, 1), L / m, '%d_%d' % ij, fi])
        for e, i, k in ((0, 0, 1), (1, n - 1, n - 2)):
            if H[i] <= KERB_UP or H[i] < -0.05 or FL[i] & END_CLOSED: continue
            ux, uz = X[i] - X[k], Z[i] - Z[k]; l = math.hypot(ux, uz) or 1; ux /= l; uz /= l; bad = 0
            for t in (-0.8, -0.4, 0.0, 0.4, 0.8):
                o = (WR[i] if t > 0 else WL[i]) * t; x, z = X[i] + R[i][0] * o + ux * 0.3, Z[i] + R[i][1] * o + uz * 0.3
                lo = beside(segs, tree, x, z, H[i], (ij, fi))
                if lo is not None and H[i] - lo > KERB_UP: bad += 1
            if not bad: continue
            if not all(within(X[i] + 5 * math.cos(a * math.pi / 4), Z[i] + 5 * math.sin(a * math.pi / 4)) for a in range(8)): n_edge_end += 1; continue
            ENDS_OPEN.append([round(X[i], 1), round(Z[i], 1), round(H[i], 2), '%d_%d' % ij, fi, e, ('a bridge drawn' if FL[i] & 32 else 'on fill') + (', its abutment' if FL[i] & 16 else '') + ', %d of 5 open' % bad])
    EDGE_OPEN[:] = [[p[0], p[1], round(p[2], 1), p[3], p[4]] for p in cl]
    EDGE_AUDIT.update({'a deck\'s edge over a drop of more than a kerb with no rail and no deck joining it at its height, m': round(m_open, 1),
                       'places of it (within 20 m one)': len(cl), 'ends of a piece open to a drop, not at the data\'s edge': len(ENDS_OPEN),
                       'ends of a piece open to a drop at the data\'s edge (left: the map goes on beyond it)': n_edge_end})
    counts['bridges: audit: a deck\'s edge over a drop with no rail, m'] = round(m_open, 1); counts['bridges: audit: ends of a piece open to a drop, not at the data\'s edge'] = len(ENDS_OPEN)
def rails_on_outer_edges(tiles, counts, within):
    """(parapet) THE RULE for the rail: a paved surface's outer edge carries the barrier — the edge of the decks taken
    together at one height, not each deck's own sides. A deck leaves out its parapet on a side another deck joins
    (structure()); where the two part (a gore) or one reaches past the other, the edge is the outside of both, and since
    round 6 a wall closed the fill there (walls_closing_fill) but no rail stood on it. On the pieces as the page draws
    them: a side segment off the ground (not in a cut, not hidden in a wider deck) with no parapet has a rail (RAIL_L /
    RAIL_R at its first point) wherever its edge, FILL_SEAM outside it — the seam the fill's rule uses — has no other
    deck's surface at its height (beside(): −KERB_UP … +DEPTH, a bridge's span counted too) and drops more than KERB_UP
    to what is there. So the rail begins where the gap between two decks opens, and none stands across a lane another
    deck goes on into; where a rail already stood nothing changes.
    THE RULE for an end: a piece off the ground ends against another surface at its height, at the data's edge, or
    closed: where its end cross-section (0.3 m beyond it, every 0.25 m across, from FILL_SEAM inside its edges) is open to a drop, that stretch of the end
    gets a wall down to the ground (a fascia where it is drawn as a bridge or its foot is on paving) and a rail on it
    (the tile's `x`: [x0, z0, x1, z1 (dm, in the tile), h (cm), the piece, 1 for a fascia], tilework.js), and the end's point the bit END_CLOSED — the same edge rule, across the end."""
    # first, a point where a side's edge goes from joined to open within a segment (and back), as structure() puts one
    # for a deck on fill (fill_beside) — here for every deck, a bridge drawn too: else the rail of the whole segment
    # stood on the part still joined, across the other deck's pavement (bake4: (790, −927), 10 routes held). Not within
    # a metre of a segment's end (cross-sections that near would cross within the deck), at most one a segment and side.
    segs, pieces, tree = deck_segments(tiles); n_put = 0
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X); put = []
        for i in range(n - 1):
            j = i + 1
            if max(H[i], H[j]) <= KERB_UP or min(H[i], H[j]) < -0.05 or (FL[i] & 8 and FL[j] & 8): continue
            L = math.hypot(X[j] - X[i], Z[j] - Z[i]); m = max(1, int(math.ceil(L / 0.5)))
            if L < 2.5: continue
            for bit, rb, s, w0, w1 in ((1, RAIL_L, -1, WL[i], WL[j]), (2, RAIL_R, 1, WR[i], WR[j])):
                if (FL[i] & FL[j] & bit) or FL[i] & rb: continue
                st = []
                for q in range(m):
                    t = (q + 0.5) / m; rx, rz = R[i][0] + (R[j][0] - R[i][0]) * t, R[i][1] + (R[j][1] - R[i][1]) * t; w = w0 + (w1 - w0) * t; y = H[i] + (H[j] - H[i]) * t
                    lo = beside(segs, tree, X[i] + (X[j] - X[i]) * t + s * rx * (w + FILL_SEAM), Z[i] + (Z[j] - Z[i]) * t + s * rz * (w + FILL_SEAM), y, (ij, fi))
                    st.append(y > KERB_UP and lo is not None and y - lo > KERB_UP)
                for q in range(m - 1):
                    if st[q] != st[q + 1]:
                        t = (q + 1) / m
                        if 1.0 <= t * L <= L - 1.0: put.append((i, round(t, 3)))
                        break
        if not put: continue
        put = sorted(set(put)); keep_ = []
        for i, t in put:
            if not keep_ or keep_[-1][0] != i: keep_.append((i, t))
        P = [F[6 + 4 * k: 10 + 4 * k] for k in range(n)]; out = []
        for k in range(n):
            out.append(P[k])
            for i, t in keep_:
                if i == k:
                    a, b = P[k], P[k + 1]; fa, fb = a[3], b[3]
                    mid = lambda at_: int(round(((fa >> at_) & 255) + (((fb >> at_) & 255) - ((fa >> at_) & 255)) * t)) << at_
                    # (w25: its edges and its LANES' edges where the segment has them there, the median's bit, the slopes', the shared line's: until 27/12 the lanes' drawing-in was lost at such a point, and by every gore the white and the
                    # yellow line jumped out by up to a lane's half and back within 3 m)
                    fl_ = (fa & fb & 15) | ((fa | fb) & 240) | mid(8) | mid(16) | mid(32) | mid(40) | (fa & fb & (1 << 31 | 1 << 24)) | ((fa | fb) & (3 << 48 | 1 << 50)) | (fa & (CLOSE_L | CLOSE_R))
                    out.append([round(a[0] + (b[0] - a[0]) * t, 1), round(a[1] + (b[1] - a[1]) * t, 1), int(round(a[2] + (b[2] - a[2]) * t)), fl_]); n_put += 1
        F[6:] = [v for p in out for v in p]
    counts['bridges: points put where a deck\'s edge goes from joined to open within a segment (rails)'] = n_put
    segs, pieces, tree = deck_segments(tiles); m_rail = 0.0; n_rail = 0; n_end = 0; m_end = 0.0
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X)
        for i in range(n - 1):
            j = i + 1
            if max(H[i], H[j]) <= KERB_UP or min(H[i], H[j]) < -0.05 or (FL[i] & 8 and FL[j] & 8): continue
            L = math.hypot(X[j] - X[i], Z[j] - Z[i]); m = max(1, int(math.ceil(L / 0.5)))
            for bit, rb, s, w0, w1 in ((1, RAIL_L, -1, WL[i], WL[j]), (2, RAIL_R, 1, WR[i], WR[j])):
                if (FL[i] & FL[j] & bit) or FL[i] & rb: continue
                for q in range(m):
                    t = (q + 0.5) / m; rx, rz = R[i][0] + (R[j][0] - R[i][0]) * t, R[i][1] + (R[j][1] - R[i][1]) * t; w = w0 + (w1 - w0) * t; y = H[i] + (H[j] - H[i]) * t
                    if y <= KERB_UP: continue
                    lo = beside(segs, tree, X[i] + (X[j] - X[i]) * t + s * rx * (w + FILL_SEAM), Z[i] + (Z[j] - Z[i]) * t + s * rz * (w + FILL_SEAM), y, (ij, fi))
                    if lo is not None and y - lo > KERB_UP:
                        F[9 + 4 * i] |= rb; FL[i] |= rb; m_rail += L; n_rail += 1; break
        for e, i, k in ((0, 0, 1), (1, n - 1, n - 2)):
            if H[i] <= KERB_UP or H[i] < -0.05: continue
            if not all(within(X[i] + 5 * math.cos(a * math.pi / 4), Z[i] + 5 * math.sin(a * math.pi / 4)) for a in range(8)): continue   # (at the data's edge: the map goes on beyond it)
            ux, uz = X[i] - X[k], Z[i] - Z[k]; l = math.hypot(ux, uz) or 1; ux /= l; uz /= l
            a0, a1 = -WL[i] + FILL_SEAM, WR[i] - FILL_SEAM; nq = max(1, int((a1 - a0) / 0.25))   # (from FILL_SEAM inside either edge: the deck's own sides are the side rule's)
            os_ = [a0 + (a1 - a0) * q / nq for q in range(nq + 1)]
            op = []
            for o in os_:
                lo = beside(segs, tree, X[i] + R[i][0] * o + ux * 0.3, Z[i] + R[i][1] * o + uz * 0.3, H[i], (ij, fi)); op.append(lo is not None and H[i] - lo > KERB_UP)
            if not any(op): continue
            runs, a = [], None
            for q, v in enumerate(op + [False]):
                if v and a is None: a = q
                if not v and a is not None: runs.append((max(0, a - 1), min(len(os_) - 1, q))); a = None   # (each stretch reaches to the last covered sample either side: no slit left at its ends)
            t_ = tiles[ij]; ox, oz = ij[0] * T, ij[1] * T
            for a, b in runs:
                A = (X[i] + R[i][0] * os_[a], Z[i] + R[i][1] * os_[a]); B = (X[i] + R[i][0] * os_[b], Z[i] + R[i][1] * os_[b])
                if e == 0: A, B = B, A                                                  # (written so that the rail's face, to the right of A → B, faces back onto the deck)
                t_.setdefault('x', []).append([int(round((A[0] - ox) * 10)), int(round((A[1] - oz) * 10)), int(round((B[0] - ox) * 10)), int(round((B[1] - oz) * 10)), int(round(H[i] * 100)), fi, 1 if FL[i] & (32 | 64 | 128) else 0])   # (last: 1 — a bridge drawn there, or a wall's foot on paving: a fascia, no wall down to the ground — a wall of fill never stands on paving; the whole file's check found 8 on a street, bake5)
                m_end += math.hypot(B[0] - A[0], B[1] - A[1])
            F[9 + 4 * i] |= END_CLOSED; FL[i] |= END_CLOSED; n_end += 1
    # THE NOSE: where such a rail begins at height facing the traffic of its own deck (a freeway's or a ramp's: one way,
    # along its line) it is not left a blunt end — Caltrans puts a crash cushion in front of a barrier's end at a gore
    # (Standard Plans 2026, sheet titles read: A76HA "Concrete Barrier Type 60MS Connection to Crash Cushion", A81A/B
    # "Crash Cushion - Sand Filled (Unidirectional)"; the sheets themselves NOT read). Its plain shape, GUESSED: an
    # array of sand barrels CUSH_D across, CUSH_ROWS rows, as wide at the rail's end as the rails that begin there
    # (two beginning within CUSH_PAIR of each other — a gore — are one nose) and one barrel at its front (tile `d`).
    ends_, old_, ix = [], [], {}                                             # (old_: where a parapet that stood before begins so — a partner at a nose, never given a cushion of its own: nothing changes where a rail stood)
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X)
        for k in range(n - 1): ix.setdefault((round(X[k + 1], 1), round(Z[k + 1], 1)), []).append((F, FL, k))
    def rail_at(FL, k, bit, rb): return 0 <= k < len(FL) - 1 and bool((FL[k] & FL[k + 1] & bit) or FL[k] & rb)
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X)
        if F[0] >= 2: continue                                                     # (a street's bridge: two ways, no gore)
        for bit, rb, s, W_ in ((1, RAIL_L, -1, WL), (2, RAIL_R, 1, WR)):
            for k in range(n - 1):
                if not rail_at(FL, k, bit, rb) or H[k] <= 0.3: continue
                if k > 0 and rail_at(FL, k - 1, bit, rb): continue
                if k == 0 and any(rail_at(FL2, k2, bit, RAIL_L if bit == 1 else RAIL_R) for F2, FL2, k2 in ix.get((round(X[0], 1), round(Z[0], 1)), ()) if F2 is not F): continue   # (the rail goes on from the piece before)
                fx, fz = unit(X[k + 1] - X[k], Z[k + 1] - Z[k])
                (ends_ if not (FL[k] & FL[k + 1] & bit) else old_).append((X[k] + s * R[k][0] * W_[k], Z[k] + s * R[k][1] * W_[k], H[k], fx, fz, -s * R[k][0], -s * R[k][1], (ij, fi)))
    # Which of them are a blunt end: not where a run of another rail (a parapet or such a rail, of another piece) ends
    # within CUSH_PAIR of it (back to back) or within RAIL_ON behind it, at its height (bake2: a ramp drawn from its freeway's middle line begins 6.2 m off where the
    # wider deck's parapet ends — its lane is that deck's outer lane going on, and the routes drive there: an array laid
    # 'clear of its travelled way' by its drawn line stood in it, (793, −926), 10 routes held) — the outer edge going on from piece to piece, offset at a joint (bake1: 83 starts, most of
    # them that). The rest get the cushion: two beginning within CUSH_PAIR of each other, each outside the other's edge,
    # along one traffic, are one nose (a gore), its array on the seam; one alone, its array just inside its edge. Rows
    # upstream of the end only while every barrel stays clear of every deck's travelled way (lanes × 12 ft about its
    # line) — never in a lane (bake1: an array laid without this stood in a ramp's lane at (793, −926): 10 routes held);
    # an end with no room for its first row is left (counted, index.json rail_starts with why).
    lanes_, rails_ = [], []
    for ij, fi, F, X, Z, H, FL, WL, WR, R in pieces:
        n = len(X); tw = (F[4] * deck_lane(F) if F[0] < 2 else max(0.5, WL[0] + WR[0] - 4.2)) / 2
        for k in range(n - 1):
            g = SPolygon([(X[k] - R[k][0] * tw, Z[k] - R[k][1] * tw), (X[k + 1] - R[k + 1][0] * tw, Z[k + 1] - R[k + 1][1] * tw), (X[k + 1] + R[k + 1][0] * tw, Z[k + 1] + R[k + 1][1] * tw), (X[k] + R[k][0] * tw, Z[k] + R[k][1] * tw)]).buffer(0)
            if not g.is_empty and not (FL[k] & 8 and FL[k + 1] & 8): lanes_.append((g, H[k], H[k + 1]))
            for bit, rb, s, W_ in ((1, RAIL_L, -1, WL), (2, RAIL_R, 1, WR)):
                if rail_at(FL, k, bit, rb) and not rail_at(FL, k + 1, bit, rb):   # (where a run of rail ends, going with the line)
                    rails_.append((X[k + 1] + s * R[k + 1][0] * W_[k + 1], Z[k + 1] + s * R[k + 1][1] * W_[k + 1], H[k + 1], (ij, fi)))
    ltree = STRtree([q[0] for q in lanes_]); rgrid = collections.defaultdict(list)
    for q in rails_: rgrid[(int(q[0] // 10), int(q[1] // 10))].append(q)
    def in_lane(x, z, h):
        return any(abs(min(q[1], q[2]) - h) < DK.DEPTH or abs(max(q[1], q[2]) - h) < DK.DEPTH for q in (lanes_[k] for k in ltree.query(SPoint(x, z).buffer(CUSH_D / 2), predicate='intersects')))
    def goes_on(g):
        return any(q[3] != g[7] and abs(q[2] - g[2]) < 0.5 and 1e-3 < math.hypot(q[0] - g[0], q[1] - g[1]) < (RAIL_ON if (q[0] - g[0]) * g[3] + (q[1] - g[1]) * g[4] < 0.5 else CUSH_PAIR) for i in (-1, 0, 1) for j in (-1, 0, 1) for q in rgrid.get((int(g[0] // 10) + i, int(g[1] // 10) + j), ()))
    blunt = [g for g in ends_ if not goes_on(g)]
    RAIL_STARTS[:] = [[round(g[0], 1), round(g[1], 1), round(g[2], 2), '%d_%d' % g[7][0], g[7][1], 'goes on from another rail' if g not in blunt else ''] for g in ends_]
    cand = blunt + old_; used = [False] * len(cand); n_nose = n_cush = n_left = 0
    gore_polys = [g[0] for g in GORES]
    for a, A in enumerate(blunt):
        if used[a]: continue
        grp = [A]; used[a] = True
        for b in range(a + 1, len(cand)):
            Bq = cand[b]
            dAB = math.hypot(Bq[0] - A[0], Bq[1] - A[1])
            if used[b] or Bq[7] == A[7] or Bq[3] * A[3] + Bq[4] * A[4] <= 0.9: continue
            if dAB >= CUSH_PAIR and not (dAB < CUSH_GORE and any(g.distance(SPoint(A[0], A[1])) < 3.5 and g.distance(SPoint(Bq[0], Bq[1])) < 3.5 for g in gore_polys)): continue   # (xsec5: … or the two rails that begin at the two sides of one paved gore's end — each within 3.5 m of it, a shoulder's width (Table 302.1's widest, 3.05 m, and a margin) — its nose, NOSE_GAP between the lanes and the shoulders beside: since no rail stands along the paved gore (lane_rails), both begin there, 3–9 m apart, and each was left blunt "alone")
            if (Bq[0] - A[0]) * A[5] + (Bq[1] - A[1]) * A[6] > 0.05 or (A[0] - Bq[0]) * Bq[5] + (A[1] - Bq[1]) * Bq[6] > 0.05: continue   # (each outside the other's edge)
            grp.append(Bq); used[b] = True
        if len(grp) < 2:                                                           # (a rail beginning alone, no gore: what lies upstream is its own or another deck's roadway, drawn or not — bake2: an array there stood where the routes drive, (793, −926). Left, listed)
            n_left += 1; RAIL_STARTS[ends_.index(A)][5] = 'blunt: begins alone, no gore (left)'; continue
        fx, fz = unit(sum(g[3] for g in grp), sum(g[4] for g in grp)); cx_, cz_ = -fz, fx   # (along the traffic, and across it)
        if False: pass
        else:
            Cx, Cz = sum(g[0] for g in grp) / len(grp), sum(g[1] for g in grp) / len(grp)
            o = [(g[0] - Cx) * cx_ + (g[1] - Cz) * cz_ for g in grp]; wn = max(o) - min(o) + CUSH_D; Cx, Cz = Cx + cx_ * (max(o) + min(o)) / 2, Cz + cz_ * (max(o) + min(o)) / 2
        h = min(g[2] for g in grp); c0 = max(1, int(math.ceil(wn / CUSH_D - 0.25))); out = [int(round(h * 100))]
        for r in range(CUSH_ROWS):
            m = max(1, int(round(c0 + (1 - c0) * r / max(1, CUSH_ROWS - 1)))); row = []
            for q in range(m):
                o = (q - (m - 1) / 2) * min(CUSH_D, wn / max(1, m) if r == 0 else CUSH_D); row.append((Cx - fx * (r + 0.5) * CUSH_D + cx_ * o, Cz - fz * (r + 0.5) * CUSH_D + cz_ * o))
            if any(in_lane(x, z, h) for x, z in row): break
            for x, z in row: out += [x, z]; n_cush += 1
        i_, j_ = int(math.floor(Cx / T)), int(math.floor(Cz / T))
        if len(out) < 3 or (i_, j_) not in tiles:
            n_left += 1
            for g in grp:
                if g in ends_: RAIL_STARTS[ends_.index(g)][5] = 'blunt: no room for a cushion clear of the lanes (left)'
            continue
        for g in [g for g in grp if g in ends_]: RAIL_STARTS[ends_.index(g)][5] = 'a crash cushion, %d rows' % ((len(out) - 1) // 2 and min(CUSH_ROWS, r + (0 if any(in_lane(x, z, h) for x, z in row) else 1)))
        tiles[(i_, j_)].setdefault('d', []).append(out[:1] + [int(round((v - (i_ if q % 2 == 0 else j_) * T) * 10)) for q, v in enumerate(out[1:])]); n_nose += 1
    counts['bridges: rails beginning at height facing their traffic, going on from another rail (no end)'] = len(ends_) - len(blunt); counts['bridges: blunt rail ends left (alone, no gore; or no room clear of the lanes)'] = n_left
    counts['bridges: rails beginning at height facing their traffic (on a deck\'s outer edge)'] = len(ends_); counts['bridges: crash cushions at their ends (noses)'] = n_nose; counts['bridges: crash cushions: barrels'] = n_cush
    counts['bridges: rails on a deck\'s outer edge where it parts from another (segments)'] = n_rail; counts['bridges: rails on a deck\'s outer edge where it parts from another, m'] = round(m_rail, 1)
    counts['bridges: ends of a piece closed (a wall and a rail across the open stretch)'] = n_end; counts['bridges: ends of a piece closed, m'] = round(m_end, 1)
def corridor_audit(routes):
    """(parapet) how many of EDGE_OPEN's places and ENDS_OPEN lie within 60 m of the two routes' lines (ROUND7.md)"""
    P = [(r['pts'][2 * k] / 1000.0, r['pts'][2 * k + 1] / 1000.0) for r in routes if r['id'] in CORRIDOR for k in range(0, len(r['pts']) // 2, 4)]
    G = collections.defaultdict(list)
    for x, z in P: G[(int(x // 60), int(z // 60))].append((x, z))
    def on(x, z): return any(math.hypot(x - a, z - b) < 60 for i in (-1, 0, 1) for j in (-1, 0, 1) for a, b in G.get((int(x // 60) + i, int(z // 60) + j), ()))
    EDGE_AUDIT['corridor: routes found'] = len({r['id'] for r in routes if r['id'] in CORRIDOR})
    EDGE_AUDIT['corridor: places of an open edge'] = sum(1 for p in EDGE_OPEN if on(p[0], p[1])); EDGE_AUDIT['corridor: m of an open edge'] = round(sum(p[2] for p in EDGE_OPEN if on(p[0], p[1])), 1)
    EDGE_AUDIT['corridor: ends open'] = sum(1 for p in ENDS_OPEN if on(p[0], p[1]))

def parapets(tiles):
    """the decks' parapets as the tiles stand them (tilework.js; rebuilt so by places/south-bay/checks.mjs, streets
    block): along a deck's piece, on a side whose bit is set at both its ends (or a rail on its outer edge stands, RAIL_L / RAIL_R; or across an end, `x`), where the deck is up more than 0.25 m at
    either → {25 m square: [(x0, z0, x1, z1, h0, h1)]}"""
    grid = collections.defaultdict(list)
    for (ti, tj), t in tiles.items():
        for f in t.get('f', ()):
            n = (len(f) - 6) >> 2
            X = lambda i: f[6 + 4 * i] / 10 + ti * T; Z = lambda i: f[7 + 4 * i] / 10 + tj * T; H = lambda i: f[8 + 4 * i] / 100; F = lambda i: f[9 + 4 * i]
            def R(i):
                a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X(b) - X(a), Z(b) - Z(a)) or 1; return (-(Z(b) - Z(a)) / l, (X(b) - X(a)) / l)
            for i in range(n - 1):
                E = lambda i, bit: -(f[2] - ((F(i) >> 8) & 255)) / 10 if bit == 1 else (f[3] - ((F(i) >> 16) & 255)) / 10   # (the edge as drawn: the header's width less the point's drawn-in, bits 8–23 — freeway, round 7)
                for bit in (1, 2):
                    if not (((F(i) & bit) and (F(i + 1) & bit)) or F(i) & (RAIL_L if bit == 1 else RAIL_R)) or not (H(i) > 0.25 or H(i + 1) > 0.25): continue   # (a rail on a deck's outer edge too: rails_on_outer_edges)
                    o, oj = E(i, bit), E(i + 1, bit); (ra, rb), (sa, sb) = R(i), R(i + 1); w = (X(i) + ra * o, Z(i) + rb * o, X(i + 1) + sa * oj, Z(i + 1) + sb * oj, H(i), H(i + 1))
                    for gx in range(int(math.floor(min(w[0], w[2]) / 25)), int(math.floor(max(w[0], w[2]) / 25)) + 1):
                        for gz in range(int(math.floor(min(w[1], w[3]) / 25)), int(math.floor(max(w[1], w[3]) / 25)) + 1): grid[(gx, gz)].append(w)
        for d in t.get('d', ()):                                                  # (a crash cushion's barrels at a rail's end: each a cross of two segments, so that a path through it crosses one)
            h = d[0] / 100
            for q in range(1, len(d) - 1, 2):
                x, z = d[q] / 10 + ti * T, d[q + 1] / 10 + tj * T; r_ = CUSH_D / 2
                for w in ((x - r_, z - r_, x + r_, z + r_, h, h), (x - r_, z + r_, x + r_, z - r_, h, h)): grid[(math.floor(x / 25), math.floor(z / 25))].append(w)
        for e in t.get('x', ()):                                                  # (a rail across a piece's end where it is open to a drop: rails_on_outer_edges)
            if e[4] <= 25: continue
            w = (e[0] / 10 + ti * T, e[1] / 10 + tj * T, e[2] / 10 + ti * T, e[3] / 10 + tj * T, e[4] / 100, e[4] / 100)
            for gx in range(int(math.floor(min(w[0], w[2]) / 25)), int(math.floor(max(w[0], w[2]) / 25)) + 1):
                for gz in range(int(math.floor(min(w[1], w[3]) / 25)), int(math.floor(max(w[1], w[3]) / 25)) + 1): grid[(gx, gz)].append(w)
    return grid
def through_parapet(r, walls):
    """where the route's path crosses a parapet standing at its own height (within 1.2 m), as the checks find it → [(m along, x, z)]"""
    P = r['pts']; Y = (lambda i: r['y'][i] / 1000) if r.get('y') else (lambda i: 0.0); out = []
    for i in range(0, len(P) - 2, 2):
        ax, az, bx, bz = P[i] / 1000, P[i + 1] / 1000, P[i + 2] / 1000, P[i + 3] / 1000
        for w in walls.get((math.floor(ax / 25), math.floor(az / 25)), ()):
            dx, dz, ex, ez = bx - ax, bz - az, w[2] - w[0], w[3] - w[1]; den = dx * ez - dz * ex
            if abs(den) < 1e-9: continue
            t = ((w[0] - ax) * ez - (w[1] - az) * ex) / den; u = ((w[0] - ax) * dz - (w[1] - az) * dx) / den
            if t < 0 or t > 1 or u < 0 or u > 1: continue
            y = Y(i >> 1) + (Y((i >> 1) + 1) - Y(i >> 1)) * t; h = w[4] + (w[5] - w[4]) * u
            if abs(y - h) < 1.2: out.append(((i >> 1) * 0.5, ax, az))
    return out
TERM_AUDIT = {}                           # (xsec) index.json `terminal_paving`: each terminal's paving between its two travelled ways, from where they meet to the nose
TERM_PLACES = []                          # [x, z, what, terminal number]: where (index.json `terminal_paving_at`)
def terminals_whole(roads):
    """(xsec, round 7; paint's request, NEED-CONDUCTOR.md 9/12 00:05) the terminals' description made whole: (1) the
    description goes on along the ramp's CHAIN of ways — past the end of the ramp's first way, the next ramp way on
    (an exit, a parting) or before (an entrance, a join), where it runs beside a freeway — to the nose (rows ordered from
    the node outwards, as before; out to 250 m); (2) two ramps that part or join are described ONCE (of the two
    descriptions, each the other's main, the one with more rows); (3) a description of fewer than 3 rows is left out
    (counted). The format is the README's, unchanged."""
    by_id = {r['id']: r for r in roads}; starts, ends = collections.defaultdict(list), collections.defaultdict(list)
    for r in roads:
        if r['cls'].endswith('_link') and r['oneway']: starts[r['nd'][0]].append(r); ends[r['nd'][-1]].append(r)
    A = collections.Counter(); out = []
    for Tm in TERMINALS:
        r = by_id.get(Tm['ramp']['way']); al = Tm.pop('along', None)
        if r is None: out.append(Tm); continue
        fwd = Tm['kind'] in ('exit', 'ramps part'); rows_n = len(Tm['line']); far = 0.0; seen = {r['id']}
        cur = r; base = r['cl'][-1]
        if al and Tm.get('nose') is None:                                          # (w41: its freeway's own way may be the shorter — 23 m past the exit to Hawthorne Boulevard, the ramp's 110 —: on beside the ways after it, or before it at an entrance)
            for a, rw in sorted(((rw[0] if fwd else base - rw[0], rw) for fid, Lc, rows in TERM_MORE.get(r['id'], ()) if fid != Tm['main']['way'] for rw in rows), key=lambda q: q[0]):
                if a <= al[-1] + 1.0 or a > 250.0: continue
                al.append(a); Tm['line'].append(rw[2]); Tm['main_lane_edge'].append(rw[3]); Tm['ramp_lane_edge'].append(rw[4]); Tm['ramp_outer_edge'].append(rw[5]); Tm['main_outer_edge'].append(rw[6])
                if Tm.get('side_by_side') is None and rw[1] >= 0.0: Tm['side_by_side'] = rw[4]
                if rw[1] >= GORE_SEEN: Tm['nose'] = rw[4]; Tm['nose_main'] = rw[3]; break
        while Tm.get('nose') is None and far < 250.0:
            nxt = starts[cur['nd'][-1]] if fwd else ends[cur['nd'][0]]
            if len(nxt) != 1 or nxt[0]['id'] in seen: break
            cur = nxt[0]; seen.add(cur['id']); more = TERM_MORE.get(cur['id'])
            if not more: break
            fid, Lc, rows = min(more, key=lambda m: 0 if m[0] == Tm['main']['way'] else 1)
            rows = sorted(rows, key=lambda rw: rw[0] if fwd else -rw[0])
            for rw in rows:
                a = base + (rw[0] if fwd else Lc - rw[0])
                if a > 250.0: break
                Tm['line'].append(rw[2]); Tm['main_lane_edge'].append(rw[3]); Tm['ramp_lane_edge'].append(rw[4]); Tm['ramp_outer_edge'].append(rw[5]); Tm['main_outer_edge'].append(rw[6])
                if Tm.get('side_by_side') is None and rw[1] >= 0.0: Tm['side_by_side'] = rw[4]
                if rw[1] >= (Tm.get('gap', GORE_SEEN) if 'laid' in Tm else NOSE_GAP): Tm['nose'] = rw[4]; Tm['nose_main'] = rw[3]; break
            base += Lc; far = base
        if Tm.get('nose') is None and 'laid' in Tm and 'gap' not in Tm and len(Tm['line']) > 3:           # (w41: a connector that runs on beside its freeway closer than that — I-105's onto I-405 south, 5 m from it 120 m before they meet: its gore is paved as far as the two are described together)
            Tm['nose'] = Tm['ramp_lane_edge'][-1]; Tm['nose_main'] = Tm['main_lane_edge'][-1]; A['gores paved as far as ramp and freeway run on together'] += 1
        if len(Tm['line']) > rows_n: A['descriptions taken on along the ramp\'s chain'] += 1
        if Tm.get('nose') is not None and len(Tm['line']) > rows_n: A['… and found their nose there'] += 1
        out.append(Tm)
    best = {}
    for i, Tm in enumerate(out):
        if Tm['kind'] in ('ramps part', 'ramps join'):
            key = (Tm['kind'], tuple(Tm['node']), frozenset((Tm['main']['way'], Tm['ramp']['way'])))
            if key in best and len(out[best[key]]['line']) >= len(Tm['line']): A['two ramps described twice: the shorter left out'] += 1; continue
            if key in best: A['two ramps described twice: the shorter left out'] += 1
            best[key] = i
    keep = set(best.values()) | {i for i, Tm in enumerate(out) if Tm['kind'] not in ('ramps part', 'ramps join')}
    final = []
    for i, Tm in enumerate(out):
        if i not in keep: continue
        if len(Tm['line']) < 3: A['descriptions of fewer than 3 rows left out'] += 1; continue
        final.append(Tm)
    A['terminals described'] = len(final); A['with their nose'] = sum(1 for t in final if t.get('nose'))
    TERMINALS[:] = final; return dict(A)
TERM_WHOLE = {}
def carry_terminals(tiles, counts):
    """(xsec5, round 9; decision 3: one description) a terminal whose description ends before its nose is carried on
    along the decks AS DRAWN — paint.py's carried_on, which paint used to do on its own after the gores were paved: the
    gore it then painted to the nose it found lay over the open V between two decks, no apron under it (paint off the
    paving 125.79 → 131.43 m², spanning triangles 22 → 27 at three such gores in bake a4). Done here, before
    gore_aprons, the description itself carries the rows and the nose, and the apron, the rails and the paint all read
    it — the conductor's choice (a), 14/12 07:57: the neutral area is paved to the physical nose and painted on. main_outer_edge is not carried: its carried rows repeat its last row (nothing reads it)."""
    D = PT.Decks(tiles); n_ = 0
    for Tm in TERMINALS:
        if Tm.get('nose') or len(Tm['main_lane_edge']) < 2: continue
        d, _ = PT.describe(Tm)
        if d is not None and not d['short'] and 'gap' not in Tm: continue                  # (w45, `gap`: a fork of two ramps, paved further — freeway.json `forks`)
        h0 = None
        for q in (Tm['main_lane_edge'][-1], Tm['node']):
            h0 = D.surface(q[0], q[1])
            if h0 is not None: break
        if h0 is None: continue
        t2 = PT.carried_on(D, Tm, h0)
        if t2 is None: continue
        d2, _ = PT.describe(t2)
        if d2 is None or d2['short']: continue
        k = d2['kn'] if 'gap' not in Tm else next((k for k, g in enumerate(d2['gap']) if g >= Tm['gap']), len(d2['gap']) - 1); m = len(t2['main_lane_edge']) - len(Tm['main_lane_edge'])
        for key in ('line', 'main_lane_edge', 'ramp_lane_edge', 'ramp_outer_edge'): Tm[key] = t2[key][:k + 1]
        Tm['main_outer_edge'] = (Tm['main_outer_edge'] + [Tm['main_outer_edge'][-1]] * m)[:k + 1] if Tm.get('main_outer_edge') else Tm.get('main_outer_edge')
        Tm['nose'] = Tm['ramp_lane_edge'][k]; Tm['nose_main'] = Tm['main_lane_edge'][k]; n_ += 1
    counts['terminals: descriptions carried on along the decks to their nose (xsec5)'] = n_
GORE_RAILS_OFF = False                    # (xsec) gore_rails on or off (see there)
GORES = []                                # (xsec) [(polygon, tile, index)]: each terminal's paved gore as written (tiles' `ga`)
GORE_STEP, GORE_SAME = 1.0, 0.1            # (the merge) a gore edge's height from one row to the next (m, or a 10 % grade if that is more); decks of the gore's own lying this near in height are one surface (m)
def gore_aprons(tiles, counts):
    """(xsec, round 7: "a terminal is one surface") where a ramp parts from or joins its main road, the paving between
    the two lanes' near edges from where they run side by side to the physical nose (NOSE_GAP apart: HDM 504.2's paved
    gore to the 23-ft point) is ONE surface: an apron — tiles' `ga`: [n, then n rows of (main lane edge x, z, h,
    ramp lane edge x, z, h)], decimetres local to the tile, centimetres — drawn 1 cm under the decks' own surfaces
    (where a deck's shoulder covers it, the deck shows; in the wedge between the two decks' edges, the V that was open
    before the nose with a rail on each side, it is the surface). Its heights are the decks' at its two edges, which
    the heights' system ties to one surface up to the nose (heights_sys NOSE). No rail stands on a deck's edge over it
    (gore_rails). Only terminals whose nose is found are paved."""
    D = DK.Down(tiles, raw=True); GORES.clear(); n_ = 0
    def tops(x, z): return sorted(y for y, tag in D.hits(x, z) if tag[0] == 'deck')
    left_out = 0
    for Tm in TERMINALS:
        if not Tm.get('nose'): continue
        me, re_ = Tm['main_lane_edge'], Tm['ramp_lane_edge']; n = min(len(me), len(re_))
        sb = Tm.get('side_by_side'); k0 = min(range(n), key=lambda k: math.hypot(re_[k][0] - sb[0], re_[k][1] - sb[1])) if sb else 0
        kn = min(range(n), key=lambda k: math.hypot(re_[k][0] - Tm['nose'][0], re_[k][1] - Tm['nose'][1]))
        if 'laid' in Tm and k0 > 0: k0 -= 1; re_ = list(re_); re_[k0] = me[k0]       # (w41: from the row before, as wide as a line there: the two decks' edges part between the two rows, and a metre and a half of edge stood open, with a rail on it)
        # (round 7, the merge) a point's height is that of the gore's OWN decks, not of the highest deck over the point:
        # where another road crosses above a terminal the highest is the flyover's (tile 4_-2 at (2432, −780): a gore
        # drawn from 6.6 m up to 20.8 m — two faces inside out in the browser). The row that begins is the one whose
        # two edges agree best (they lie on one surface: heights_sys NOSE); from there each edge takes the TOP of the
        # decks that go on from the row before (within GORE_STEP, or a 10 % grade over the rows' distance if that is
        # more: where two of the gore's own decks overlap a few centimetres apart it is the upper, as before), an edge
        # with none takes the other edge's, and only a row where neither edge goes on is left out and counted.
        cand = [(tops(*me[k]), tops(*re_[k])) for k in range(k0, kn + 1)]; pick = [None] * len(cand)
        both = [(min(abs(a - b) for a in A_ for b in B_), q) for q, (A_, B_) in enumerate(cand) if A_ and B_]
        if not both: continue
        q0 = min(both)[1]; a0, b0 = min(((a, b) for a in cand[q0][0] for b in cand[q0][1]), key=lambda ab: (abs(ab[0] - ab[1]), -ab[0]))
        a0 = max(y for y in cand[q0][0] if abs(y - a0) <= GORE_SAME); b0 = max(y for y in cand[q0][1] if abs(y - b0) <= GORE_SAME)
        pick[q0] = (a0, b0)
        for rng in (range(q0 + 1, len(cand)), range(q0 - 1, -1, -1)):
            pa, pb, qp = a0, b0, q0
            for q in rng:
                A_, B_ = cand[q]; d_ = math.hypot(me[k0 + q][0] - me[k0 + qp][0], me[k0 + q][1] - me[k0 + qp][1]); lim = max(GORE_STEP, 0.10 * d_)
                ga = [y for y in A_ if abs(y - pa) <= lim]; gb = [y for y in B_ if abs(y - pb) <= lim]
                if not ga and not gb:
                    if A_ or B_: left_out += 1
                    continue
                a = max(ga) if ga else max(gb); b = max(gb) if gb else max(ga)
                pick[q] = (a, b); pa, pb, qp = a, b, q
        if 'laid' in Tm: q_ = next((q for q in range(len(cand)) if pick[q] is not None and abs(pick[q][0] - pick[q][1]) > GORE_STEEP), None); pick = pick[:q_] + [None] * (len(pick) - q_) if q_ is not None else pick   # (w41: no steeper bank than that is paved)
        if 'laid' in Tm:                                                          # (w41: … and past what is painted none between two bridges: each has its own edge and rail there, with the drop between them — I-105's connector and I-405 over El Segundo Blvd)
            on_ = lambda p, y: any(tag[0] == 'deck' and tag[5] >= 0 and abs(h - y) < 0.05 and tiles[(tag[3], tag[4])]['f'][tag[5]][9 + 4 * tag[6]] & 32 for h, tag in D.hits(*p)); far_ = lens(me[k0:kn + 1])
            q_ = next((q for q in range(len(cand)) if pick[q] is not None and far_[q] > Tm['laid'] + 6.0 and on_(me[k0 + q], pick[q][0]) and on_(re_[k0 + q], pick[q][1])), None); pick = pick[:q_] + [None] * (len(pick) - q_) if q_ is not None else pick
        rows = [(me[k0 + q], pick[q][0], re_[k0 + q], pick[q][1]) for q in range(len(cand)) if pick[q] is not None]
        if len(rows) < 2: continue
        i, j = int(math.floor(rows[0][0][0] / T)), int(math.floor(rows[0][0][1] / T))
        if (i, j) not in tiles: continue
        out = [len(rows)]
        for (mx, mz), hm, (qx, qz), hq in rows: out += [int(round((mx - i * T) * 10)), int(round((mz - j * T) * 10)), int(round((hm - 0.01) * 100)), int(round((qx - i * T) * 10)), int(round((qz - j * T) * 10)), int(round((hq - 0.01) * 100))]
        rw_ = XS.BY_ID.get(Tm['ramp']['way'])                                        # (xsec5, G: the gore paved as its ramp is — asphalt where the ramp is asphalt (freeway.json surface), concrete else: a flag after the rows, tilework.js; it was concrete always)
        out.append(1 if rw_ is not None and rw_.get('xs', {}).get('surface') == 'asphalt' else 0)
        if 'laid' in Tm:                                                          # (w41: asphalt as far as it is painted, bits 4 up: so many rows; paler beyond)
            c_ = lens([r_[0] for r_ in rows]); out[-1] = 2 | (0 if out[-1] else 4) | (8 if Tm.get('beyond') == 'asphalt' else 0) | (max(2, sum(1 for v in c_ if v <= Tm['laid'] + 6.0)) << 4)   # (+ 4: of concrete there, as a ramp of concrete and its freeway are: I-105's connectors)
        tiles[(i, j)].setdefault('ga', []).append(out)
        poly = SPolygon([r_[0] for r_ in rows] + [r_[2] for r_ in rows][::-1]).buffer(0)
        GORES.append((poly, (i, j), len(tiles[(i, j)]['ga']) - 1)); n_ += 1
    counts['terminals: gores paved to the nose (xsec)'] = n_; counts["terminals: gore rows left out (no deck of the gore's own at the point)"] = left_out
LANE_RAILS = []                           # (xsec3) [x, z, m]: rails left out where a laid lane lies on them (index.json xsec: "rail left out: a lane lies on it")
def lane_rails(tiles, roads, counts):
    """(xsec3, round 8; the conductor's rule, with the cross-section rule on) A RAIL NEVER STANDS IN A LAID LANE: every
    deck edge's rail and parapet (bits 0 / 1, RAIL_L / RAIL_R) is tested against the lanes of every OTHER freeway and
    ramp as xsec.py lays them (the map's line + shift_at, tw wide, + 0.3 m — a wheel's margin — either side) at its own
    height (|Δy| ≤ KERB_UP, as the edges' audit takes "joined": with 0.5 m whole bake o2 left 72.6 m of edge open in 9 places); where the edge's point and the middles of both its segments lie in such
    a lane it is left out. Along a side-by-side stretch the freeway's and the ramp's lanes are one surface (the
    description, decision 3): the freeway's outer rail under the ramp's lane, the ramp's inner rail on the freeway's
    shoulder go; the outer rails stay (no lane lies on them). The other gates stay: a wheel on no deck, a step in
    height — what taking a rail out uncovers there is a meeting of decks that is not true, counted by them."""
    LANE_RAILS.clear()
    if not XS.ON: return
    OFFLEVEL = set(); segs_, _, tree_ = deck_segments(tiles)
    gore_q = [0]; GORE_GONE = []
    def on_gore(x, z, y):                                                          # (xsec5: a terminal's paved gore — gore_aprons, deck_segments' entries of index < 0 — at this level there)
        for k in tree_.query(SPoint(x, z), predicate='intersects'):
            s_ = segs_[k]
            if s_[9] < 0 and -KERB_UP <= _seg_h(s_, x, z) - y < DK.DEPTH: return True
        return False
    own = {(ij, k): rid for ij, k, rid in DECK_PIECES}
    G = collections.defaultdict(list); M = 0.3
    for r in roads:
        if not r.get('xs') or not r.get('hp') or r['cls'] not in ('motorway', 'motorway_link', 'trunk_link'): continue
        P, cl = r['p'], r['cl']; n = max(1, int(cl[-1] / 2.0)); hw = r['xs']['tw'] / 2 + M
        for m in range(n + 1):
            d = cl[-1] * m / n; (x, z), k = at(P, cl, d); k = min(k, len(P) - 2)
            u = unit(P[k + 1][0] - P[k][0], P[k + 1][1] - P[k][1]); s = XS.shift_at(r, d); cx, cz = x - u[1] * s, z + u[0] * s
            G[(int(cx // 10), int(cz // 10))].append((cx, cz, u, hw, HT.height(r['hp'], d), r['id']))
    def in_lane(x, z, y, rid):
        for gx in (-1, 0, 1):
            for gz in (-1, 0, 1):
                for cx, cz, u, hw, h, qid in G.get((int(x // 10) + gx, int(z // 10) + gz), ()):
                    if qid == rid: continue
                    if abs(h - y) > KERB_UP:                                                  # (xsec3: a lane at another level — the decks do not truly meet there: the rail stays, counted)
                        a = (x - cx) * u[0] + (z - cz) * u[1]; b = (x - cx) * -u[1] + (z - cz) * u[0]
                        if abs(a) <= 1.1 and abs(b) <= hw and abs(h - y) < 0.5: OFFLEVEL.add((round(x / 20), round(z / 20)))
                        continue
                    a = (x - cx) * u[0] + (z - cz) * u[1]; b = (x - cx) * -u[1] + (z - cz) * u[0]
                    if abs(a) <= 1.1 and abs(b) <= hw: return True
        return False
    n_, m_ = 0, 0.0
    for (ti, tj), t in tiles.items():
        for fi, f in enumerate(t.get('f', ())):
            n = (len(f) - 6) >> 2
            if n < 2: continue
            rid = own.get(((ti, tj), fi))
            X = [f[6 + 4 * i] / 10 + ti * T for i in range(n)]; Z = [f[7 + 4 * i] / 10 + tj * T for i in range(n)]; H = [f[8 + 4 * i] / 100 for i in range(n)]
            FL0 = [f[9 + 4 * i] for i in range(n)]; FL = list(FL0)
            def edge(i, bit):
                fl = FL0[i]; a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1; rx, rz = -(Z[b] - Z[a]) / l, (X[b] - X[a]) / l
                o = -(f[2] - ((fl >> 8) & 255)) / 10 if bit == 1 else (f[3] - ((fl >> 16) & 255)) / 10; return (X[i] + rx * o, Z[i] + rz * o)
            for bit, rail in ((1, RAIL_L), (2, RAIL_R)):
                has = [bool((FL0[i] & FL0[i + 1] & bit) or FL0[i] & rail) for i in range(n - 1)]   # (segment i → i+1 has a parapet or a rail)
                if not any(has): continue
                gone = [False] * (n - 1)
                for i in range(n - 1):
                    if not has[i]: continue
                    a, b = edge(i, bit), edge(i + 1, bit); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); m = max(1, int(math.ceil(L_ / 0.5)))
                    def joined(q):                                                  # (… and joined by what the edges' audit takes as joined: another deck's surface at its level FILL_SEAM outside — else taking the rail out opened the edge: whole bake o3, 24.4 m in 5 places)
                        t_ = q / m; ex, ez = a[0] + (b[0] - a[0]) * t_, a[1] + (b[1] - a[1]) * t_; cx_, cz_ = X[i] + (X[i + 1] - X[i]) * t_, Z[i] + (Z[i + 1] - Z[i]) * t_
                        l_ = math.hypot(ex - cx_, ez - cz_) or 1.0; y_ = H[i] + (H[i + 1] - H[i]) * t_
                        lo = beside(segs_, tree_, ex + (ex - cx_) / l_ * FILL_SEAM, ez + (ez - cz_) / l_ * FILL_SEAM, y_, ((ti, tj), fi))
                        px_, pz_ = ex + (ex - cx_) / l_ * FILL_SEAM, ez + (ez - cz_) / l_ * FILL_SEAM
                        if lo is None and on_gore(px_, pz_, y_): gore_q[0] += 1; return True   # (xsec5, F — the conductor's rule 14/12 07:57: … nor along a gore paved at its height before the nose: the neutral area is one paving with both decks; the rail begins at the nose, where the crash cushion stands)
                        return (lo is None or y_ - lo <= KERB_UP) and in_lane(ex, ez, y_, rid)   # (beside(): None = another deck's surface there at its level)
                    g0 = gore_q[0]
                    if all(joined(q) for q in range(m + 1)):
                        gone[i] = True; n_ += 1; m_ += L_
                        if gore_q[0] > g0: GORE_GONE.append((round(a[0], 1), round(a[1], 1), round(L_, 1)))
                        for p_ in LANE_RAILS:
                            if math.hypot(p_[0] - a[0], p_[1] - a[1]) < 20: p_[2] += L_; break
                        else: LANE_RAILS.append([round(a[0], 1), round(a[1], 1), L_])
                if not any(gone): continue
                for i in range(n):                                                 # (a point's parapet bit serves the segments either side: cleared where one of them is gone; a kept one keeps its rail as RAIL bits)
                    if any(gone[j] for j in (i - 1, i) if 0 <= j < n - 1): FL[i] &= ~bit
                for i in range(n - 1):
                    if gone[i]: FL[i] &= ~rail
                    elif has[i]: FL[i] |= rail
            for i in range(n): f[9 + 4 * i] = FL[i]
    counts['xsec5: of those, beside a gore paved at its level before the nose (segments)'] = len(GORE_GONE); counts['xsec5: of those, beside a gore paved at its level before the nose (m)'] = round(sum(q[2] for q in GORE_GONE))
    counts['xsec: rail left out: a lane lies on it (points)'] = n_; counts['xsec: rail left out: a lane lies on it (m)'] = round(m_)
    counts['xsec: rail left out: a lane lies on it (places within 20 m)'] = len(LANE_RAILS)
    counts['xsec: rail kept in a lane: its deck not at the edge\'s level (more than a kerb, under 0.5 m: the decks do not truly meet), places of 20 m'] = len(OFFLEVEL)
def gore_rails(tiles, counts):
    """(xsec) no rail and no barrier's end stands on a deck's edge over a terminal's paved gore (gore_aprons): the
    edge's parapet bits (0, 1) and its rail on an outer edge (RAIL_L / RAIL_R) are taken off where the edge lies over it"""
    if not GORES or not GORE_RAILS_OFF: return                                    # (OFF in the bake of 9/12: with it on, 718-1040 m of deck edge stood open to a drop beyond the gores — the gore's outline from the description's rows is not yet exact enough to take a rail off by; LEFT)
    from shapely.strtree import STRtree as _T
    polys = [g[0].buffer(0.3) for g in GORES]; tree = _T(polys); n_ = 0
    for (ti, tj), t in tiles.items():
        for f in t.get('f', ()):
            n = (len(f) - 6) >> 2
            if n < 2: continue
            X = [f[6 + 4 * i] / 10 + ti * T for i in range(n)]; Z = [f[7 + 4 * i] / 10 + tj * T for i in range(n)]
            FL0 = [f[9 + 4 * i] for i in range(n)]
            def edge(i, bit):
                fl = FL0[i]; a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1; rx, rz = -(Z[b] - Z[a]) / l, (X[b] - X[a]) / l
                o = -(f[2] - ((fl >> 8) & 255)) / 10 if bit == 1 else (f[3] - ((fl >> 16) & 255)) / 10; return (X[i] + rx * o, Z[i] + rz * o)
            def over(p): p = SPoint(*p); return any(polys[q].contains(p) for q in tree.query(p))
            for i in range(n):
                fl = FL0[i]
                for bit, rail in ((1, RAIL_L), (2, RAIL_R)):
                    if not (fl & bit or fl & rail): continue
                    e = edge(i, bit); pts_ = [e] + [((e[0] + q[0]) / 2, (e[1] + q[1]) / 2) for q in (edge(i - 1, bit) if i else None, edge(i + 1, bit) if i < n - 1 else None) if q]
                    if all(over(p) for p in pts_): fl = (fl & ~bit) & ~rail; n_ += 1   # (the point and the middles of both its segments over the gore: no segment that runs on past the gore loses its rail)
                f[9 + 4 * i] = fl
    counts['terminals: deck edges over a paved gore, their rail taken off (points, xsec)'] = n_
def terminal_paving(tiles, terms=None, walls=None):
    """(xsec, round 7) a terminal is ONE paving from where the ramp meets its main road to the physical nose: along the
    line the two share (TERMINALS `line`) and across it between the two lanes' near edges, every 2 m, as the page draws
    the decks (decks.Down on the raw heights): (a) a GAP or SLIT — a point there with no deck under it; (b) an OVERLAP —
    two decks' surfaces at one height (within 3 cm) over one point (two strips that meet by lying on one another: they
    flicker, and a wheel meets the upper one's edge); (c) a RAIL or a barrier's end between lanes that join — a parapet
    segment (world.parapets: what the checks rebuild) whose middle lies between the two lanes' near edges before the
    nose. → counts (whole map); TERM_PLACES lists each"""
    terms = TERMINALS if terms is None else terms; walls = parapets(tiles) if walls is None else walls
    D = DK.Down(tiles, raw=True); A = collections.Counter(); TERM_PLACES.clear()
    def cut(poly, nose):
        if not poly: return []
        if nose is None: return poly
        k = min(range(len(poly)), key=lambda i: math.hypot(poly[i][0] - nose[0], poly[i][1] - nose[1])); return poly[:k + 1]
    for ti_, Tm in enumerate(terms):
        line = cut(Tm.get('line') or [], Tm.get('nose')); me = cut(Tm.get('main_lane_edge') or [], Tm.get('nose_main') or Tm.get('nose')); re_ = cut(Tm.get('ramp_lane_edge') or [], Tm.get('nose'))
        if len(line) < 2 or len(me) < 2 or len(re_) < 2: A['terminals too short to look at (fewer than 2 rows)'] += 1; continue
        A['terminals looked at'] += 1; bad = collections.Counter()
        n = min(len(me), len(re_))
        sb = Tm.get('side_by_side'); k0 = min(range(n), key=lambda k: math.hypot(re_[k][0] - sb[0], re_[k][1] - sb[1])) if sb else 0
        if not Tm.get('nose'):                                                     # (no nose found: to where the two lanes' near edges, beside each other, are NOSE_GAP apart)
            for k in range(k0, n):
                if math.hypot(me[k][0] - re_[k][0], me[k][1] - re_[k][1]) > NOSE_GAP: n = k + 1; break
        for k in range(n):
            (ax, az), (bx, bz) = me[k], re_[k]; L = math.hypot(bx - ax, bz - az); m = max(1, int(L / 2.0))
            for q in range(m + 1):
                x, z = ax + (bx - ax) * q / m, az + (bz - az) * q / m
                hits = D.hits(x, z); h = [y for y, tag in hits if tag[0] == 'deck' and tag[5] >= 0]   # (the decks' strips; a paved gore — tag[5] < 0 — lies 1 cm under them)
                if not hits or not any(tag[0] == 'deck' for _, tag in hits): bad['gap'] += 1; TERM_PLACES.append([round(x, 1), round(z, 1), 'gap', ti_]); continue
                h.sort()
                if any(b - a < 0.03 for a, b in zip(h, h[1:])): bad['overlap'] += 1; TERM_PLACES.append([round(x, 1), round(z, 1), 'overlap', ti_])
        poly = SPolygon(me[:n] + re_[:n][::-1]).buffer(0) if n >= 2 else SPolygon()
        if not poly.is_empty:
            x0, z0, x1, z1 = poly.bounds; seen = set()
            for gx in range(int(math.floor(x0 / 25)), int(math.floor(x1 / 25)) + 1):
                for gz in range(int(math.floor(z0 / 25)), int(math.floor(z1 / 25)) + 1):
                    for w in walls.get((gx, gz), ()):
                        if id(w) in seen: continue
                        seen.add(id(w)); mx, mz = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
                        if poly.buffer(-0.3).contains(SPoint(mx, mz)): bad['rail'] += 1; TERM_PLACES.append([round(mx, 1), round(mz, 1), 'rail', ti_])
        for k_, v in bad.items(): A['points: ' + k_] += v
        if bad: A['terminals with a fault'] += 1
        for k_ in ('gap', 'overlap', 'rail'):
            if bad[k_]: A['terminals with a ' + k_] += 1
    TERM_AUDIT.clear(); TERM_AUDIT.update(A); return dict(A)
CUT_AUDIT = {}                            # the open cuts' audits over the whole map (index.json `cuts`): each 0
LIP = 0.08                                # m: how far an outline kept to the decimetre can lie off its true place (7 cm at a corner), and one to spare
WALL_T = 0.4                              # m: a cut's retaining wall, thick (GUESSED; tilework.js WALL_T)
def cut_pieces(tiles):
    """the decks the tiles draw below the ground, from their own entries (f) as tilework.js reads them → [(tile, entry
    index, [(x, z, D, flags, RX, RZ, WL, WR)])]: world coordinates, D the height (m) against the ground"""
    out = []
    for (i, j), t in tiles.items():
        for fi, f in enumerate(t.get('f', [])):
            n = (len(f) - 6) // 4
            if n < 2 or min(f[8 + 4 * k] for k in range(n)) >= -5: continue
            wl, wr = f[2] / 10, f[3] / 10
            P = [(f[6 + 4 * k] / 10 + i * T, f[7 + 4 * k] / 10 + j * T, f[8 + 4 * k] / 100, f[9 + 4 * k]) for k in range(n)]
            row = []
            for k, (x, z, d, fl) in enumerate(P):
                a, b = P[max(0, k - 1)], P[min(n - 1, k + 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
                row.append((x, z, d, fl, -(b[1] - a[1]) / l, (b[0] - a[0]) / l, wl - ((fl >> 8) & 255) / 10, wr - ((fl >> 16) & 255) / 10))
            out.append(((i, j), fi, row))
    return out

SLOPE_RUN = 2.0                           # m across per metre down: an open cut's planted slope, 1 : 2 (SEEN.md B: "planted earth slopes, about 1 : 2")
WING = 15.0                               # m (GUESSED): within this of a tunnel's mouth (a portal) its side is a wing wall, not a slope (SEEN.md B)
def slopes_in_cuts(tiles, pieces, A):
    """(freeway, round 7 E) an open cut's side is a planted earth slope (1 : SLOPE_RUN) with a W-beam guardrail along
    its shoulder — SEEN.md B — wherever there is ROOM for it: its footprint, from the deck's edge out to SLOPE_RUN × its
    depth, lies over nothing the map has put there — no street's paving, walk, crossing, service way, building, nor
    another deck (as the tiles have them) — and it is more than WING from a portal (there the wing walls stand). Else
    the vertical retaining wall and its barrier, as before. A point's bits 48 (left), 49 (right) say so (tilework.js)."""
    def pts(v, k0, sc, ox, oz, delta=False):
        out, x, z = [], 0, 0
        for q in range(k0, len(v) - 1, 2):
            if delta: x += v[q]; z += v[q + 1]; out.append((ox + x / sc, oz + z / sc))
            else: out.append((ox + v[q] / sc, oz + v[q + 1] / sc))
        return out
    cache = {}
    def blocked(i, j):
        if (i, j) in cache: return cache[(i, j)]
        t = tiles.get((i, j)); geo = []
        if t:
            ox, oz = i * T, j * T
            for v in t.get('k', []):
                n = (len(v) - 1) // 4; x = z = 0; P = []; Q = []
                for q in range(n): x += v[1 + 4 * q]; z += v[2 + 4 * q]; P.append((ox + x / 100, oz + z / 100)); Q.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
                if n >= 2: geo.append(SPolygon(P + Q[::-1]).buffer(0))
            for v in t.get('a', []): P = pts(v, 1, 10, ox, oz); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 else []
            for v in t.get('c', []): P = pts(v, 1, 100, ox, oz, True); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 else []
            for v in t.get('w', []): P = pts(v, 2 + 2 * v[1], 100, ox, oz, True); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 else []
            for v in t.get('r', []): P = pts(v, 2, 10, ox, oz); geo += [SLine(P).buffer(v[0] / 10)] if len(P) >= 2 else []
            for v in t.get('b', []): P = pts(v, 2, 10, ox, oz); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 and len(v) >= 8 else []
        cache[(i, j)] = STRtree(geo) if geo else None; cache[(i, j, 'g')] = geo; return cache[(i, j)]
    dk = []                                                                        # every deck's footprint (other pieces), as the tiles draw them
    for (i, j), t in tiles.items():
        for fi, f in enumerate(t.get('f', [])):
            n = (len(f) - 6) // 4
            if n < 2: continue
            P = [(f[6 + 4 * k] / 10 + i * T, f[7 + 4 * k] / 10 + j * T, f[9 + 4 * k]) for k in range(n)]
            for k in range(n - 1):
                (x0, z0, v0), (x1, z1, v1) = P[k], P[k + 1]; l = math.hypot(x1 - x0, z1 - z0) or 1.0; rx, rz = -(z1 - z0) / l, (x1 - x0) / l
                wl0, wr0 = f[2] / 10 - ((v0 >> 8) & 255) / 10, f[3] / 10 - ((v0 >> 16) & 255) / 10
                dk.append(((i, j), fi, SPolygon([(x0 - rx * wl0, z0 - rz * wl0), (x1 - rx * wl0, z1 - rz * wl0), (x1 + rx * wr0, z1 + rz * wr0), (x0 + rx * wr0, z0 + rz * wr0)]).buffer(0)))
    dtree = STRtree([g for _, _, g in dk]) if dk else None
    # (xsec4) a mouth is read ALONG THE ROAD, across a joint into the piece that goes on: with the cross-section rule on
    # the pieces of a way and the next are no longer written as one (each end reaches 0.3 m past the joint), and a piece
    # that began 9 m past a portal took a slope from its first metre — the wall of the piece before ended beside it, and
    # from the car at (2348, −528) the eye met the slope 6.9 m off where a wall stands 6.4 at most
    PL = []
    for ij, fi, row in pieces:
        S_ = [0.0]
        for k in range(1, len(row)): S_.append(S_[-1] + math.hypot(row[k][0] - row[k - 1][0], row[k][1] - row[k - 1][1]))
        PL.append((row, S_, [S_[k] for k in range(len(row)) if (row[k][3] >> 25) & 1] + [S_[k] for k in range(len(row)) if (row[k][3] >> 24) & 1]))
    def across(row, S_):
        """the portals of the pieces that go on from this one's ends (within 1 m, end to start), along this one's line"""
        out = []
        for row2, S2, P2 in PL:
            if row2 is row or not P2: continue
            if math.hypot(row2[0][0] - row[-1][0], row2[0][1] - row[-1][1]) < 1.0: out += [S_[-1] + p for p in P2]
            if math.hypot(row2[-1][0] - row[0][0], row2[-1][1] - row[0][1]) < 1.0: out += [-(S2[-1] - p) for p in P2]
        return out
    def goes_on(ij2, fi2, row):
        e = tiles[ij2]['f'][fi2]; m = (len(e) - 6) // 4; E_ = [(ij2[0] * T + e[6 + 4 * q] / 10, ij2[1] * T + e[7 + 4 * q] / 10) for q in (0, m - 1)]
        return min(math.hypot(a_[0] - b_[0], a_[1] - b_[1]) for a_ in E_ for b_ in (row[0], row[-1])) < 1.0
    BEHIND = []                                                                    # (31/12/2026) between two ramps, behind the head wall their paved floor ends at (freeway.json `beds`, `head`), the ground stands level between their walls: a slope began there and came out through the head wall
    for q in json.load(open(os.path.join(HERE, 'freeway.json')))['beds']['rows']:
        if not q.get('head'): continue
        (hx0, hz0), (hx1, hz1) = q['head']; hl = math.hypot(hx1 - hx0, hz1 - hz0); nx, nz = -(hz1 - hz0) / hl, (hx1 - hx0) / hl
        if bed_side(q, hx0 + nx, hz0 + nz) > 0: nx, nz = -nx, -nz
        BEHIND.append(SPolygon([(hx0, hz0), (hx1, hz1), (hx1 + nx * 20, hz1 + nz * 20), (hx0 + nx * 20, hz0 + nz * 20)]).buffer(0))
    for (ij, fi, row), (_, S, portals) in zip(pieces, PL):
        f = tiles[ij]['f'][fi]; n = len(row)
        more = across(row, S)
        if more: portals = portals + more; A['ground below 0: pieces whose mouth is read across a joint (xsec4)'] += 1
        for k in range(n - 1):
            (x0, z0, d0, f0, rx0, rz0, wl0, wr0), (x1, z1, d1, f1, rx1, rz1, wl1, wr1) = row[k], row[k + 1]
            if min(d0, d1) >= -0.05 or ((f0 >> 24) & 1 and (f1 >> 24) & 1): continue
            if portals and min(abs(S[k] - p) for p in portals) < WING and min(abs(S[k + 1] - p) for p in portals) < WING + 6: A['ground below 0: sides kept as wing walls by a mouth, segments'] += 1; continue
            for bit, sgn, w0, w1 in ((1, -1, wl0, wl1), (2, 1, wr0, wr1)):
                if not (f0 & f1 & bit): continue
                e0 = max(0.0, -d0) * SLOPE_RUN + 0.5; e1 = max(0.0, -d1) * SLOPE_RUN + 0.5
                g = SPolygon([(x0 + sgn * rx0 * (w0 + 0.3), z0 + sgn * rz0 * (w0 + 0.3)), (x1 + sgn * rx1 * (w1 + 0.3), z1 + sgn * rz1 * (w1 + 0.3)), (x1 + sgn * rx1 * (w1 + e1), z1 + sgn * rz1 * (w1 + e1)), (x0 + sgn * rx0 * (w0 + e0), z0 + sgn * rz0 * (w0 + e0))]).buffer(0)
                if g.is_empty: continue
                hit = any(h_.intersection(g).area > 1.0 for h_ in BEHIND)
                if dtree is not None and not hit:
                    for q in dtree.query(g, predicate='intersects'):
                        if (dk[q][0], dk[q][1]) != (ij, fi) and dk[q][2].intersection(g).area > (1.5 if goes_on(dk[q][0], dk[q][1], row) else 0.05): hit = True; break   # (w45: the deck that goes on from this one's end lies in the corner of the last piece's footprint: a wall stood there two metres long, its wing across the slope)
                if not hit:
                    x_, z_ = (x0 + x1) / 2, (z0 + z1) / 2
                    for i_ in (int(math.floor(x_ / T)) - 1, int(math.floor(x_ / T)), int(math.floor(x_ / T)) + 1):
                        for j_ in (int(math.floor(z_ / T)) - 1, int(math.floor(z_ / T)), int(math.floor(z_ / T)) + 1):
                            tr = blocked(i_, j_)
                            if tr is not None and any(cache[(i_, j_, 'g')][q].intersection(g).area > 0.05 for q in tr.query(g, predicate='intersects')): hit = True
                if hit: A['ground below 0: sides kept as walls, no room for a slope, segments'] += 1; continue
                f[9 + 4 * k] |= 1 << (47 + bit); A['ground below 0: sides a planted slope with a guardrail, segments'] += 1


def slopes_go_on(tiles, A):
    """(w45) a cut's planted slope that runs on into the next deck — cut at a square's edge, or the next way, of another width — has no end there: a tile's `fk`: which of its decks, a mask (1 / 2: the left / right one goes on before its
    first point, 4 / 8: past its last). The page closes a slope's end with a face across it (tilework.js): every five hundred metres one stood in the I-105's and I-405's cuts"""
    E = collections.defaultdict(list)                                                # (w46: asked of each side by itself, by where its edge ends: where two ramps come together the three decks' middles lie metres apart, the outer edges run on)
    for ij, t in tiles.items():
        t.pop('fk', None)
        for fi, e in enumerate(t.get('f', ())):
            n = (len(e) - 6) // 4
            for end, k, sg in ((0, 0, 0), (1, n - 1, n - 2)) if n >= 2 else ():
                sl = (e[9 + 4 * sg] >> 48) & e[9 + 4 * sg] & e[13 + 4 * sg] & 3
                if not sl: continue
                x, z = ij[0] * T + e[6 + 4 * k] / 10, ij[1] * T + e[7 + 4 * k] / 10; ux, uz = e[10 + 4 * sg] - e[6 + 4 * sg], e[11 + 4 * sg] - e[7 + 4 * sg]; l = math.hypot(ux, uz) or 1e-9; ux, uz = ux / l, uz / l
                for bit, o in ((1, -(e[2] / 10 - ((e[9 + 4 * k] >> 8) & 255) / 10)), (2, e[3] / 10 - ((e[9 + 4 * k] >> 16) & 255) / 10)):
                    if sl & bit: E[(int((x - uz * o) // 6), int((z + ux * o) // 6))].append((x - uz * o, z + ux * o, ux, uz, e[8 + 4 * k] / 100, ij, fi, end, bit))
    out = collections.defaultdict(int)
    for (cx, cz), L in E.items():
        for x, z, ux, uz, y, ij, fi, end, bit in L:
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for x2, z2, vx, vz, y2, ij2, fi2, end2, bit2 in E.get((cx + dx, cz + dz), ()):
                        if end2 == end or bit2 != bit or (ij2, fi2) == (ij, fi) or ux * vx + uz * vz < 0.9 or abs(y2 - y) > 0.6: continue
                        on = ((x2 - x) * ux + (z2 - z) * uz) * (1 if end else -1)      # (how far past this one's end the other begins; less than 0: they lie over one another so far)
                        if -4.5 < on < 0.8 and abs((z2 - z) * ux - (x2 - x) * uz) < 0.9: out[(ij, fi)] |= bit << (2 * end)
    for (ij, fi), m in sorted(out.items()):
        if m: tiles[ij].setdefault('fk', []).extend((fi, m)); A['ground below 0: ends of a planted slope that runs on into the next deck'] += bin(m).count('1')


def low_forks(tiles, A):
    """(w45) a fork's paved wedge, or a joint's, where the two ramps have gone below the ground: the ground each lies under gives way to it → those outlines"""
    out = []
    for _, ij, gi in GORES:
        g = tiles[ij]['ga'][gi]; n = g[0]                                          # (w46: of every paved wedge that lies below the ground, also where two ramps come together: three pieces of ground hung over the one by I-405)
        R_ = [[g[1 + 6 * k + q] / (100 if q % 3 == 2 else 10) for q in range(6)] for k in range(n)]; lo = [k for k in range(n) if min(R_[k][2], R_[k][5]) < -0.05]
        if not lo or lo[0] > n - 2: continue
        R_ = R_[max(0, lo[0] - 1):]; p = SPolygon([(ij[0] * T + r[0], ij[1] * T + r[1]) for r in R_] + [(ij[0] * T + r[3], ij[1] * T + r[4]) for r in R_[::-1]]).buffer(0)
        if not p.is_empty: out.append(p); A['ground opened over a paved wedge below it, m2'] += int(p.area)
    return out


def heads_in_cuts(tiles, beds, pieces, A):
    """(w45) where a bed between two decks of a cut ends against the ground, a face from it up to the ground (a tile's `fw`: x, z, height, x, z, height, cm, the bed to the left of the way from the first to the second): it was open there, and one saw under the ground"""
    import shapely
    for t in tiles.values(): t.pop('fw', None)
    if not beds: return
    segs = [(a, b) for _, _, row in pieces for a, b in zip(row, row[1:])]
    G = [SPolygon([(a[0] - a[4] * a[6], a[1] - a[5] * a[6]), (b[0] - b[4] * b[6], b[1] - b[5] * b[6]), (b[0] + b[4] * b[7], b[1] + b[5] * b[7]), (a[0] + a[4] * a[7], a[1] + a[5] * a[7])]).buffer(0) for a, b in segs]
    T_ = STRtree(G); goes = STRtree(G + [g for g, _, _ in GORES]); near = G + [g for g, _, _ in GORES]
    def height(x, z):
        q = next((q for q in (min(T_.query(SPoint(x, z).buffer(r_)), key=lambda q: G[q].distance(SPoint(x, z)), default=None) for r_ in (6.0, 12.0, 24.0)) if q is not None), None)      # (w46: a corner in the middle of a wide bed lies further than six metres from either deck: the end there stayed open)
        if q is None: return None
        (x0, z0, d0, *_), (x1, z1, d1, *_) = segs[q]; L2 = (x1 - x0) ** 2 + (z1 - z0) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - x0) * (x1 - x0) + (z - z0) * (z1 - z0)) / L2)); return d0 + (d1 - d0) * t
    B = shapely.union_all([g.buffer(0.04, join_style=2) for g in beds])
    W = [SPolygon([(a[0] + s_ * a[4] * a[w_], a[1] + s_ * a[5] * a[w_]), (b[0] + s_ * b[4] * b[w_], b[1] + s_ * b[5] * b[w_]), (b[0] + s_ * b[4] * (b[w_] + WALL_T), b[1] + s_ * b[5] * (b[w_] + WALL_T)), (a[0] + s_ * a[4] * (a[w_] + WALL_T), a[1] + s_ * a[5] * (a[w_] + WALL_T))]).buffer(0) for a, b in segs for bit, s_, w_ in ((1, -1, 6), (2, 1, 7)) if a[3] & b[3] & bit]; walls = STRtree(W) if W else None
    past = lambda x, z: 0.05 if walls is not None and len(walls.query(SPoint(x, z).buffer(0.12), predicate='intersects')) else 0.12      # (w46: at an end where the deck has its own wall the face stops in that wall: it stood out of it over the deck, and was seen from behind; 31/12/2026: five centimetres on, the corner itself: short of it the sky showed in a hair)
    for poly in getattr(B, 'geoms', [B]):
        P_ = list(shapely.geometry.polygon.orient(poly.simplify(0.1), 1.0).exterior.coords)
        for (ax, az), (bx, bz) in zip(P_, P_[1:]):
            L_ = math.hypot(bx - ax, bz - az)
            if L_ < 0.1: continue                                                          # (w46: a tenth, not three: a corner's short side left out was a slit in the wall)
            ux, uz = (bx - ax) / L_, (bz - az) / L_; m = max(1, int(math.ceil(L_ / 0.1))); free = []
            for k in range(m):
                s = (k + 0.5) / m * L_; q = SPoint(ax + ux * s + uz * 0.3, az + uz * s - ux * 0.3); free.append(not len(goes.query(q.buffer(0.1), predicate='intersects')) and not B.contains(q))
            k = 0
            while k < m:
                if not free[k]: k += 1; continue
                e = k
                while e < m and free[e]: e += 1
                s0, s1 = k / m * L_, e / m * L_; h0, h1 = height(ax, az), height(bx, bz); k = e
                if s1 - s0 < min(0.4, L_ - 1e-6) or h0 is None or h1 is None: continue
                a, b = h0 + (h1 - h0) * s0 / L_, h0 + (h1 - h0) * s1 / L_
                if min(a, b) > -0.1: continue
                s0, s1 = s0 - past(ax + ux * s0, az + uz * s0), s1 + past(ax + ux * s1, az + uz * s1)       # (w46: the tenth of a metre by the deck's own edge)
                x0, z0, x1, z1 = ax + ux * s0 - uz * 0.04, az + uz * s0 + ux * 0.04, ax + ux * s1 - uz * 0.04, az + uz * s1 + ux * 0.04; ij = (int((x0 + x1) / 2 // T), int((z0 + z1) / 2 // T))       # (31/12/2026: four centimetres in, where the bed itself ends (B is that much wider): the deck's own wall stood out past it by them, seen from behind)
                if ij in tiles: tiles[ij].setdefault('fw', []).extend(int(round(v * 100)) for v in (x0 - ij[0] * T, z0 - ij[1] * T, a, x1 - ij[0] * T, z1 - ij[1] * T, b)); A['an open cut: ends of a bed closed against the ground, m'] += s1 - s0


def bed_side(row, x, z):
    """(w46) how far a point lies on the paved side of the line where a row of freeway.json `beds` says the paving begins (`head`: two points); far where it says nothing"""
    if not row or not row.get('head'): return 1e9
    (x0, z0), (x1, z1) = row['head']; L = math.hypot(x1 - x0, z1 - z0); f = lambda a, b: ((x1 - x0) * (b - z0) - (z1 - z0) * (a - x0)) / L
    return f(x, z) * (1 if f(*row['at']) > 0 else -1)


def part_in_cuts(tiles, pieces, A):
    """(w45) in an open cut the ground between two decks is paved further than beds_in_cuts goes of itself where the aerial picture has it so (freeway.json `beds`: `at`, `r`; `reach` across, their heights up to `dh` apart): the walls that stand
    there on the two decks' facing sides are taken away, and beds_in_cuts lays the bed between them. A side is opened only over two segments in a row or more (a wall is there when both its ends have it: the point between them loses it)"""
    rows = json.load(open(os.path.join(HERE, 'freeway.json'))).get('beds', {}).get('rows', [])
    segs = [(ij, fi, k, a, b) for ij, fi, row in pieces for k, (a, b) in enumerate(zip(row, row[1:])) if any(math.hypot((a[0] + b[0]) / 2 - q['at'][0], (a[1] + b[1]) / 2 - q['at'][1]) < q['r'] + 40.0 for q in rows)]
    if not segs: return
    G = [SPolygon([(a[0] - a[4] * a[6], a[1] - a[5] * a[6]), (b[0] - b[4] * b[6], b[1] - b[5] * b[6]), (b[0] + b[4] * b[7], b[1] + b[5] * b[7]), (a[0] + a[4] * a[7], a[1] + a[5] * a[7])]).buffer(0) for _, _, _, a, b in segs]
    S = collections.defaultdict(set)
    for (ij, fi, k, a, b), g in zip(segs, G):
        mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; q = next((q for q in rows if math.hypot(q['at'][0] - mx, q['at'][1] - mz) < q['r']), None)
        if q is None or min(a[2], b[2]) >= -0.05 or ((a[3] >> 24) & 1 and (b[3] >> 24) & 1): continue
        for bit, s, w0, w1 in ((1, -1, a[6], b[6]), (2, 1, a[7], b[7])):
            if min(bed_side(q, p_[0] + s * p_[4] * w_, p_[1] + s * p_[5] * w_) for p_, w_ in ((a, w0), (b, w1))) < -0.3: continue
            rx, rz = s * (a[4] + b[4]) / 2, s * (a[5] + b[5]) / 2; w = (w0 + w1) / 2; ray = SLine([(mx + rx * (w + 0.05), mz + rz * (w + 0.05)), (mx + rx * (w + q['reach']), mz + rz * (w + q['reach']))])
            if any((o[0], o[1]) != (ij, fi) and abs((o[3][2] + o[4][2]) / 2 - (a[2] + b[2]) / 2) < q['dh'] and h.intersects(ray) for o, h in zip(segs, G)): S[(ij, fi, bit)].add(k)
    for (ij, fi, bit), ks in S.items():
        f = tiles[ij]['f'][fi]
        for k in ks:
            if k - 1 in ks and f[9 + 4 * k] & bit: f[9 + 4 * k] &= ~bit; A['an open cut: points of a wall between two decks taken away, the ground between them paved'] += 1


def beds_in_cuts(tiles, pieces, A, reach=6.5):
    """(w28) In an open cut two decks part, or come together, and for a few metres there is neither a wall between them nor the one's edge at the other's: a slit one saw through (I-405 at its joint with I-105, seven metres down). Where another deck lies
    within `reach` at about the same height what is between is laid with asphalt (a tile's `fp`, kind 2: triangles x, z, height, cm); where there is none the side gets its wall → those beds, the ground each covers"""
    import shapely
    H_, out, decks = {}, [], []
    for ij, fi, row in pieces:
        for k, (a, b) in enumerate(zip(row, row[1:])):
            H_[(ij, fi, k)] = (a, b); decks.append((ij, fi, SPolygon([(a[0] - a[4] * a[6], a[1] - a[5] * a[6]), (b[0] - b[4] * b[6], b[1] - b[5] * b[6]), (b[0] + b[4] * b[7], b[1] + b[5] * b[7]), (a[0] + a[4] * a[7], a[1] + a[5] * a[7])]).buffer(0)))
    if not decks: return out
    far = json.load(open(os.path.join(HERE, 'freeway.json')))['beds']['rows']                 # (w45: where the picture has it paved further than that)
    T_ = STRtree([g for _, _, g in decks]); wedge_ = [g for g, _, _ in GORES]; W_ = STRtree(wedge_) if wedge_ else None
    segs = [(ij, fi, k) for ij, fi, row in pieces for k in range(len(row) - 1)]          # (decks: a polygon a segment, in the pieces' order — a slope's are no decks)
    def height(x, z, own):
        best = None
        for q in T_.query(SPoint(x, z).buffer(1.5)):
            (x0, z0, d0, *_), (x1, z1, d1, *_) = H_[segs[q]]; d = decks[q][2].distance(SPoint(x, z)); L2 = (x1 - x0) ** 2 + (z1 - z0) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - x0) * (x1 - x0) + (z - z0) * (z1 - z0)) / L2))
            h_ = d0 + (d1 - d0) * t; d += 0.0 if abs(h_ - own) < 1.5 else 9.0                # (w46: not a road over it or far below)
            if best is None or d < best[0] - 1e-3: best = (d, h_)
        if best: return best[1]
        w_, v_ = 0.0, 0.0                                                                  # (w46: out in the middle of a wide bed: between the heights of the decks about it, the nearer the more)
        for q in T_.query(SPoint(x, z).buffer(24.0)):
            (x0, z0, d0, *_), (x1, z1, d1, *_) = H_[segs[q]]; d = decks[q][2].distance(SPoint(x, z)); L2 = (x1 - x0) ** 2 + (z1 - z0) ** 2 or 1e-9; t = max(0.0, min(1.0, ((x - x0) * (x1 - x0) + (z - z0) * (z1 - z0)) / L2)); h_ = d0 + (d1 - d0) * t
            if d < 24.0 and abs(h_ - own) < 2.5: w_ += 1 / d ** 4; v_ += h_ / d ** 4
        return v_ / w_ if w_ else own
    for ij, fi, row in pieces:
        for k, ((x0, z0, d0, f0, rx0, rz0, wl0, wr0), (x1, z1, d1, f1, rx1, rz1, wl1, wr1)) in enumerate(zip(row, row[1:])):
            if min(d0, d1) >= -0.05 or ((f0 >> 24) & 1 and (f1 >> 24) & 1): continue
            for bit, s, w0, w1 in ((1, -1, wl0, wl1), (2, 1, wr0, wr1)):
                if f0 & f1 & bit: continue
                mx, mz = (x0 + x1) / 2 + s * (rx0 + rx1) / 2 * ((w0 + w1) / 2 + 0.3), (z0 + z1) / 2 + s * (rz0 + rz1) / 2 * ((w0 + w1) / 2 + 0.3); p = SPoint(mx, mz)
                on_ = [q for q in T_.query(p, predicate='intersects') if decks[q][:2] != (ij, fi)]; near_h = lambda q: abs((H_[segs[q]][0][2] + H_[segs[q]][1][2]) / 2 - (d0 + d1) / 2) < 0.6
                if on_:                                                               # (31/12/2026) another deck a hand's breadth away at the same height: a slit between the two, narrower than a bed was looked for — it is laid too (W 120th Street's two directions, 0.2 m apart: the sky showed between them)
                    p = SPoint((x0 + x1) / 2 + s * (rx0 + rx1) / 2 * ((w0 + w1) / 2 + 0.07), (z0 + z1) / 2 + s * (rz0 + rz1) / 2 * ((w0 + w1) / 2 + 0.07))
                    if not any(near_h(q) for q in on_) or any(decks[q][:2] != (ij, fi) for q in T_.query(p, predicate='intersects')): continue
                e_ = SPoint((x0 + x1) / 2 + s * (rx0 + rx1) / 2 * ((w0 + w1) / 2 + 0.02), (z0 + z1) / 2 + s * (rz0 + rz1) / 2 * ((w0 + w1) / 2 + 0.02))   # (31/12/2026) this side's edge lies on another deck of the same floor whose own edge is a few centimetres further out: that one's side says what is beyond — with no bed found against THIS edge the segment got a wall, a slab four metres long and three high alone in the middle of Sepulveda Boulevard's cut
                if any(decks[q][:2] != (ij, fi) and near_h(q) for q in T_.query(e_, predicate='intersects')): A['an open cut: sides that lie on another deck of the same floor, segments'] += 1; continue
                if W_ is not None and len(W_.query(p, predicate='intersects')): continue        # (w46: a fork's own paved wedge lies there already: the two, a few centimetres apart, showed through one another in rags)
                far_row = next((q for q in far if math.hypot(q['at'][0] - mx, q['at'][1] - mz) < q['r']), None); reach_, dh = (far_row['reach'], far_row['dh']) if far_row else (reach, 1.2)
                E = [(x0 + s * rx0 * w0, z0 + s * rz0 * w0), (x1 + s * rx1 * w1, z1 + s * rz1 * w1), (x1 + s * rx1 * (w1 + reach_), z1 + s * rz1 * (w1 + reach_)), (x0 + s * rx0 * (w0 + reach_), z0 + s * rz0 * (w0 + reach_))]
                strip = SPolygon(E).buffer(0)
                if far_row and far_row.get('head'):
                    (hx0, hz0), (hx1, hz1) = far_row['head']; hl = math.hypot(hx1 - hx0, hz1 - hz0); hu, hv = (hx1 - hx0) / hl * 60.0, (hz1 - hz0) / hl * 60.0; hs = 1.0 if bed_side(far_row, hx0 - hv, hz0 + hu) > 0 else -1.0
                    strip = strip.intersection(SPolygon([(hx0 - hu, hz0 - hv), (hx1 + hu, hz1 + hv), (hx1 + hu - hv * hs * 3, hz1 + hv + hu * hs * 3), (hx0 - hu - hv * hs * 3, hz0 - hv + hu * hs * 3)]))
                    if strip.is_empty: continue
                near_ = [q for q in T_.query(strip, predicate='intersects') if decks[q][:2] != (ij, fi) and abs((H_[segs[q]][0][2] + H_[segs[q]][1][2]) / 2 - (d0 + d1) / 2) < dh]
                bed = None
                if near_:
                    U = shapely_union([decks[q][2] for q in T_.query(strip.buffer(1.0))] + ([wedge_[q] for q in W_.query(strip, predicate='intersects')] if W_ is not None else [])); edge = SLine(E[:2]); far_ = shapely_union([decks[q][2] for q in near_])
                    bed = [g for g in (getattr(strip.difference(U), 'geoms', None) or [strip.difference(U)]) if g.geom_type == 'Polygon' and g.area > 0.02 and g.distance(edge) < 0.05 and g.distance(far_) < 0.05]
                if bed:
                    for g in bed:
                        out.append(g); A['an open cut: the bed between two decks laid, m2'] += g.area
                        ij_ = (int(g.centroid.x // T), int(g.centroid.y // T))
                        if ij_ not in tiles: continue
                        fp = tiles[ij_].setdefault('fp', []); kd = 3 if far_row and far_row.get('surface') == 'concrete' else 2; r_ = next((v for v in fp if v[0] == kd), None)
                        if r_ is None: r_ = [kd]; fp.append(r_)
                        by = shapely_union([decks[q][2] for q in T_.query(g.buffer(1.0), predicate='intersects') if abs((H_[segs[q]][0][2] + H_[segs[q]][1][2]) / 2 - (d0 + d1) / 2) < dh + 0.6]); w_ = shapely.geometry.MultiPolygon([q_ for p_ in (g.buffer(0.01, join_style=2), g.buffer(0.8, join_style=2).intersection(by).difference(g).buffer(0.01, join_style=2)) for q_ in getattr(p_, 'geoms', [p_]) if q_.geom_type == 'Polygon'])   # (w46: it lies two centimetres lower than they do: where it ended at their edge one saw the sky through that step, a blue thread along the far one's edge. It runs on 0.8 m under them)
                        for t in [t for w1_ in getattr(w_, 'geoms', [w_]) if w1_.geom_type == 'Polygon' and w1_.intersects(g) for t in shapely.constrained_delaunay_triangles(w1_).geoms]:   # (31/12/2026: what goes under a deck is laid by itself, at that deck's own slope: one triangle from the one deck's edge to 0.8 m under the other's came out of it where the floor lies aslant between the two, and flickered)
                            P = list(t.exterior.coords)[:3]
                            if (P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[1][1] - P[0][1]) * (P[2][0] - P[0][0]) < 0: P[1], P[2] = P[2], P[1]
                            Q = [(int(round((x - ij_[0] * T) * 100)), int(round((z - ij_[1] * T) * 100))) for x, z in P]
                            if abs((Q[1][0] - Q[0][0]) * (Q[2][1] - Q[0][1]) - (Q[1][1] - Q[0][1]) * (Q[2][0] - Q[0][0])) < 8: continue      # (less than four square centimetres of it)
                            for (x, z), (qx, qz) in zip(P, Q): r_ += [qx, qz, int(round(height(x, z, (d0 + d1) / 2) * 100)) - (3 if reach_ <= 2.0 else 0)]     # (1/1/2027: a bed that only fills a slit lies three centimetres lower: at W 120th Street's lowest it came up through the two decks)
                elif not on_:
                    f = tiles[ij]['f'][fi]; f[9 + 4 * k] |= bit; f[13 + 4 * k] |= bit; A["an open cut's side given its wall, m"] += math.hypot(x1 - x0, z1 - z0)
    return out


def ground_with_cuts(tiles, roads):
    """Over an OPEN cut nothing of the surface is left: the tile's base ground becomes its square with the
    cuts taken out (h: outlines with no holes, as u's), and land use, areas, the paving where streets meet give way to
    the cut's footprint (its roadway and its walls); a building, a tree, a parked car in it is left out, a pole (a
    street light, a stop sign's post, a signal) is moved out of it to its edge. Over a COVERED tunnel the surface is
    left as it is. Then the audits, each 0: surface left over an open cut, things standing in it, a side without a
    wall, a covered stretch without a ceiling, a street broken over a covered tunnel."""
    A = collections.Counter(); polys = []; decks = []; floors = []
    part_in_cuts(tiles, cut_pieces(tiles), A)                                       # (w45: where the picture has the ground between two of them paved)
    pieces = cut_pieces(tiles)
    slopes_in_cuts(tiles, pieces, A)                                               # (freeway, round 7 E: an open cut's side is a planted slope where there is room)
    pieces = cut_pieces(tiles); beds = beds_in_cuts(tiles, pieces, A)              # (w28: what lies between two decks where they part)
    slopes_go_on(tiles, A); wedges = low_forks(tiles, A)
    pieces = cut_pieces(tiles); heads_in_cuts(tiles, beds + wedges, pieces, A); polys += [g.buffer(0.1, join_style=2) for g in beds + wedges]
    for ij, fi, row in pieces:
        for (x0, z0, d0, f0, rx0, rz0, wl0, wr0), (x1, z1, d1, f1, rx1, rz1, wl1, wr1) in zip(row, row[1:]):
            cov = (f0 >> 24) & 1 and (f1 >> 24) & 1
            L = (wl0 + (WALL_T if f0 & f1 & 1 else 0), wl1 + (WALL_T if f0 & f1 & 1 else 0)); R = (wr0 + (WALL_T if f0 & f1 & 2 else 0), wr1 + (WALL_T if f0 & f1 & 2 else 0))
            g = SPolygon([(x0 - rx0 * L[0], z0 - rz0 * L[0]), (x1 - rx1 * L[1], z1 - rz1 * L[1]), (x1 + rx1 * R[1], z1 + rz1 * R[1]), (x0 + rx0 * R[0], z0 + rz0 * R[0])]).buffer(0)
            if not cov and min(d0, d1) < -0.05:                                    # (31/12/2026) a side that is a planted slope has no wall: opened WALL_T wide where the cut begins, less than 0.2 m deep, the slope covered less than that and one saw the sky through a slit
                L_, R_ = ((0.0, 0.0) if (f0 >> 48) & 1 else (L[0] - wl0, L[1] - wl1)), ((0.0, 0.0) if (f0 >> 49) & 1 else (R[0] - wr0, R[1] - wr1))
                polys.append(SPolygon([(x0 - rx0 * (wl0 + L_[0]), z0 - rz0 * (wl0 + L_[0])), (x1 - rx1 * (wl1 + L_[1]), z1 - rz1 * (wl1 + L_[1])), (x1 + rx1 * (wr1 + R_[1]), z1 + rz1 * (wr1 + R_[1])), (x0 + rx0 * (wr0 + R_[0]), z0 + rz0 * (wr0 + R_[0]))]).buffer(0)); floors.append((g, min(d0, d1)))
            if cov:                                                                # (B1: at a tunnel's mouth the opening goes LIP in under the cover — the page's coping lies over it)
                l_ = math.hypot(x1 - x0, z1 - z0) or 1.0; ux_, uz_ = (x1 - x0) / l_ * LIP, (z1 - z0) / l_ * LIP
                for on_, x, z, rx, rz, a_, b_, s_ in (((f0 >> 25) & 1, x0, z0, rx0, rz0, L[0], R[0], 1), ((f1 >> 25) & 1, x1, z1, rx1, rz1, L[1], R[1], -1)):
                    if on_: polys.append(SPolygon([(x - rx * a_, z - rz * a_), (x + rx * b_, z + rz * b_), (x + rx * b_ + ux_ * s_, z + rz * b_ + uz_ * s_), (x - rx * a_ + ux_ * s_, z - rz * a_ + uz_ * s_)]).buffer(0)); A["a tunnel's mouth: the ground opened in under the cover"] += 1
            decks.append((ij, fi, g))
            for bit, sgn, w0, w1 in ((1, -1, wl0, wl1), (2, 1, wr0, wr1)):               # (a slope's footprint is opened too: the ground gives way to it)
                if cov or not (f0 >> (47 + bit)) & 1: continue
                e0 = max(0.0, -d0) * SLOPE_RUN; e1 = max(0.0, -d1) * SLOPE_RUN
                polys.append(SPolygon([(x0 + sgn * rx0 * w0, z0 + sgn * rz0 * w0), (x1 + sgn * rx1 * w1, z1 + sgn * rz1 * w1), (x1 + sgn * rx1 * (w1 + e1), z1 + sgn * rz1 * (w1 + e1)), (x0 + sgn * rx0 * (w0 + e0), z0 + sgn * rz0 * (w0 + e0))]).buffer(0))
    F = shapely_union(polys) if polys else SPolygon()
    A['open cut m2'] = int(F.area); A['tunnel: tiles opened'] = 0
    if F.is_empty: CUT_AUDIT.update(A); return F
    def holes_out(g):                                                              # (an outline has no holes: one with a hole is cut in two through it)
        todo, out = list(getattr(g, 'geoms', None) or [g]), []
        while todo:
            part = todo.pop()
            if part.geom_type != 'Polygon' or part.area <= 0.05: continue
            if not part.interiors: out.append(part); continue
            hx = SPolygon(part.interiors[0]).centroid.x; x0, z0, x1, z1 = part.bounds
            for half in (part.intersection(sbox(x0 - 1, z0 - 1, hx, z1 + 1)), part.intersection(sbox(hx, z0 - 1, x1 + 1, z1 + 1))): todo.extend(getattr(half, 'geoms', None) or [half])
        return out
    def outline(g, ox, oz): q = []; [q.extend((int(round((x - ox) * 10)), int(round((z - oz) * 10)))) for x, z in list(g.exterior.coords)[:-1]]; return q
    def pts(v, k0, sc, ox, oz, delta=False):
        out, x, z = [], 0, 0
        for q in range(k0, len(v) - 1, 2):
            if delta: x += v[q]; z += v[q + 1]; out.append((ox + x / sc, oz + z / sc))
            else: out.append((ox + v[q] / sc, oz + v[q + 1] / sc))
        return out
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; sq = sbox(ox, oz, ox + T, oz + T)
        if not sq.intersects(F) or sq.intersection(F).area < 0.01: continue
        Ft = F.intersection(sq); A['tunnel: tiles opened'] += 1; outl = []
        if not t.get('n'):                                                         # (as triangles, decimetres from the tile's corner: an outline with a long notch, rounded to decimetres, is not simple, and the page's ear cutting then drops a corner across the cut — the ground drawn over it, bake3)
            import shapely
            t['h'] = [[v for x, z in list(q.exterior.coords)[:3] for v in (int(round((x - ox) * 10)), int(round((z - oz) * 10)))] for q in shapely.constrained_delaunay_triangles(sq.difference(F)).geoms if q.area > 1e-6]
        for k in ('u', 'a', 'o'):                                                  # land use, areas, the paving where streets meet: the cut's footprint taken out
            new = []
            for v in t.get(k, []):
                P = pts(v, 1, 10, ox, oz); g = SPolygon(P).buffer(0) if len(P) >= 3 else None
                if g is None or not g.intersects(Ft) or g.intersection(Ft).area < 0.01: new.append(v); continue
                A['surface given way to an open cut: %s m2' % k] += g.intersection(Ft).area
                new.extend([v[0]] + outline(q, ox, oz) for q in holes_out(g.difference(F)))
            if k in t: t[k] = new
        for k, sc in (('r', 10), ('m', 100)):                                      # (31/12/2026) … and what is drawn along a line, a ribbon of paving or paint: broken off at the cut's edge (a service way of the airport lay on over Sepulveda Boulevard's open cut at the tunnel's mouth, (-116, -1302))
            new = []
            for v in t.get(k, []):
                P = pts(v, 2, sc, ox, oz); g = SLine(P) if len(P) >= 2 else None
                if g is None or g.intersection(Ft).length < 0.1: new.append(v); continue
                A['surface given way to an open cut: %s m' % k] += g.intersection(Ft).length; rest = g.difference(F.buffer(0.1 if k == 'm' else 0.1 + min(3.0, v[0] / 10)))   # (a ribbon ends half its width short of the edge: at its very edge the end of one that comes to it slantwise hung over)
                for q in getattr(rest, 'geoms', None) or [rest]:
                    if q.length > 0.3: new.append(list(v[:2]) + [int(round(c)) for x, z in q.coords for c in ((x - ox) * sc, (z - oz) * sc)])
            if k in t: t[k] = new
        for k in ('k', 'c', 'w'):                                                  # … and a walk, an apron, a median: what of it lies off the cut, as an outline with no kerb
            new = []
            for v in t.get(k, []):
                if k == 'k':
                    n = (len(v) - 1) // 4; x = z = 0; P = []; Q = []
                    for q in range(n): x += v[1 + 4 * q]; z += v[2 + 4 * q]; P.append((ox + x / 100, oz + z / 100)); Q.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
                    P = P + Q[::-1]; kd = v[0]
                else: P = pts(v, 1 if k == 'c' else 2 + 2 * v[1], 100, ox, oz, True); kd = 3 if k == 'c' else v[0]
                g = SPolygon(P).buffer(0) if len(P) >= 3 else None
                if g is None or kd not in (3, 5, 6, 7, 8) or g.intersection(Ft).area < 0.05: new.append(v); continue
                A['surface given way to an open cut: %s m2' % k] += g.intersection(Ft).area
                for q in holes_out(g.difference(F)):
                    if q.area < 0.3: continue
                    c = [(int(round((x - ox) * 100)), int(round((z - oz) * 100))) for x, z in list(q.exterior.coords)[:-1]]; row = [kd, 0]
                    for (x0, z0), (x1, z1) in zip([(0, 0)] + c, c): row += [x1 - x0, z1 - z0]
                    (new if k == 'w' else outl).append(row)
            if k in t: t[k] = new
        if outl: t.setdefault('w', []).extend(outl)
        keep, keepx = [], []
        for v, vx in zip(t.get('b', []), t.get('bx', [None] * len(t.get('b', [])))):
            P = pts(v, 2, 10, ox, oz)
            if len(P) >= 3 and SPolygon(P).buffer(0).intersection(Ft).area > 0.01: A['buildings left out of an open cut'] += 1; continue
            keep.append(v); keepx.append(vx)
        if 'b' in t: t['b'] = keep
        if 'bx' in t: t['bx'] = keepx
        def out_of(x, z):                                                          # (a pole: to the cut's edge and 0.3 m beyond, the nearest way out)
            p = SPoint(x, z); e = F.exterior if F.geom_type == 'Polygon' else None
            from shapely.ops import nearest_points
            q = nearest_points(F.boundary, p)[0]; l = math.hypot(q.x - x, q.y - z) or 1e-9; return q.x + (q.x - x) / l * 0.3, q.y + (q.y - z) / l * 0.3
        keep = []
        for v in t.get('p', []):
            x, z = ox + v[1] / 10, oz + v[2] / 10
            if not Ft.contains(SPoint(x, z)): keep.append(v); continue
            if v[0] in (2, 4): x, z = out_of(x, z); v = [v[0], int(round((x - ox) * 10)), int(round((z - oz) * 10))] + v[3:]; A['poles moved out of an open cut'] += 1; keep.append(v)
            else: A['trees and parked cars left out of an open cut'] += 1
        if 'p' in t: t['p'] = keep
        for v in t.get('s', []):
            x, z = ox + v[0] / 10, oz + v[1] / 10
            if Ft.contains(SPoint(x, z)): x, z = out_of(x, z); v[0], v[1] = int(round((x - ox) * 10)), int(round((z - oz) * 10)); A['signal poles moved out of an open cut'] += 1
        for k_, v in enumerate(t.get('q', [])):                                    # (w25) a bent whose foot stands in a cut's planted slope: its columns go down to the cut's own floor (qd: which bent, how deep in decimetres; tilework.js)
            q = SPoint(ox + v[0] / 10, oz + v[1] / 10)
            if Ft.contains(q) and not any(g.contains(q) for g, _ in floors): t.setdefault('qd', []).extend([k_, int(round(-10 * min((d for g, d in floors if g.distance(q) < 40.0), default=-1.0)))]); A["columns that stand in a cut's slope, down to its floor"] += 1
    # ── the audits, over the whole map, from the tiles as written ──
    left = 0.0; things = 0
    def feet(v, ox, oz):
        """where a bent's columns stand, as tilework.js stands them: a row's own offsets, or by its kind and width"""
        x, z, a = ox + v[0] / 10, oz + v[1] / 10, math.radians(v[2]); s_, c_ = math.sin(a), math.cos(a); kind = v[4] if len(v) > 4 else 0
        if kind == 2: w = v[5] / 10; m = 1 if w <= 11 else 2 if w <= 24 else 3; O = [o / 10 for o in v[7:]] or [v[6] / 10 + (0 if m == 1 else (k / (m - 1) - 0.5) * w * 0.62) for k in range(m)]
        elif kind == 1: O = [-4.2, 4.2]
        else: O = [o / 10 for o in v[5:]] or [0.0]
        return [(x - s_ * o, z + c_ * o) for o in O]
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; sq = sbox(ox, oz, ox + T, oz + T)
        if not sq.intersects(F): continue
        Ft = F.intersection(sq).buffer(-0.1)                                       # (a decimetre in: the outlines are written in decimetres, a point off by up to 7 cm)
        if Ft.is_empty: continue
        geo = []
        if not t.get('n') and not t.get('h'): geo.append(sq)
        for g in t.get('h', []): geo.append(SPolygon(pts(g, 0, 10, ox, oz)).buffer(0))
        for k in ('u', 'a', 'o'): geo += [SPolygon(pts(v, 1, 10, ox, oz)).buffer(0) for v in t.get(k, []) if len(v) >= 7]
        for v in t.get('k', []):
            n = (len(v) - 1) // 4; x = z = 0; P = []; Q = []
            for q in range(n): x += v[1 + 4 * q]; z += v[2 + 4 * q]; P.append((ox + x / 100, oz + z / 100)); Q.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
            if n >= 2: geo.append(SPolygon(P + Q[::-1]).buffer(0))
        for v in t.get('c', []): P = pts(v, 1, 100, ox, oz, True); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 else []
        for v in t.get('w', []): P = pts(v, 2 + 2 * v[1], 100, ox, oz, True); geo += [SPolygon(P).buffer(0)] if len(P) >= 3 else []
        for v in t.get('r', []): P = pts(v, 2, 10, ox, oz); geo += [SLine(P).buffer(v[0] / 10)] if len(P) >= 2 else []
        for v in t.get('m', []): P = pts(v, 2, 100, ox, oz); geo += [SLine(P).buffer(max(0.05, v[1] / 200))] if len(P) >= 2 else []
        for g in geo: left += g.intersection(Ft).area
        things += sum(1 for v in t.get('b', []) if len(v) >= 8 and SPolygon(pts(v, 2, 10, ox, oz)).buffer(0).intersection(Ft).area > 0.01)
        things += sum(1 for v in t.get('p', []) if Ft.contains(SPoint(ox + v[1] / 10, oz + v[2] / 10)))
        things += sum(1 for v in t.get('s', []) if Ft.contains(SPoint(ox + v[0] / 10, oz + v[1] / 10)))
        things += sum(1 for k_, v in enumerate(t.get('q', [])) if k_ not in t.get('qd', [])[::2] and any(Ft.contains(SPoint(x, z)) for x, z in feet(v, ox, oz)))   # (w28: by its columns, not by the middle of its beam: a bent stands astride a ramp in a cut)
        things += sum(1 for v in t.get('y', []) if Ft.contains(SPoint(ox + v[1] / 100, oz + v[2] / 100)))
    A['audit: surface left over an open cut, m2'] = round(left, 2); A['audit: things standing in an open cut'] = things
    # a side of an open cut with no wall: where no wall is drawn (bits 0, 1) and no other deck's footprint lies beside it
    decks += [(None, None, g.buffer(0.35, join_style=2)) for g in beds + [g for g, _, _ in GORES]]; dtree = STRtree([g for _, _, g in decks]); side = 0.0; bare_ = []   # (w46: a fork's paved wedge lies beside it as a bed does)
    for ij, fi, row in pieces:
        for (x0, z0, d0, f0, rx0, rz0, wl0, wr0), (x1, z1, d1, f1, rx1, rz1, wl1, wr1) in zip(row, row[1:]):
            if min(d0, d1) >= -0.05 or ((f0 >> 24) & 1 and (f1 >> 24) & 1): continue
            for bit, s, w0, w1 in ((1, -1, wl0, wl1), (2, 1, wr0, wr1)):
                if f0 & f1 & bit: continue
                mx, mz = (x0 + x1) / 2 + s * (rx0 + rx1) / 2 * ((w0 + w1) / 2 + 0.3), (z0 + z1) / 2 + s * (rz0 + rz1) / 2 * ((w0 + w1) / 2 + 0.3)
                if not any(decks[k][0] != ij or decks[k][1] != fi for k in dtree.query(SPoint(mx, mz), predicate='intersects')): side += math.hypot(x1 - x0, z1 - z0); bare_.append((round(mx, 1), round(mz, 1), round(d0, 1)))
    A['audit: an open cut\'s side without a wall, m'] = round(side, 1)
    if bare_: print(' an open cut: sides without a wall at', bare_[:30], flush=True)
    # a covered stretch without a ceiling: the tunnels' metres the heights cover against those the tiles draw covered
    # (every half metre of a tunnel the heights cover: a piece drawn covered there — bits 24 at both its ends — within
    # half a metre of its line)
    cseg = [SLine([(p[0], p[1]), (q[0], q[1])]) for ij, fi, row in pieces for p, q in zip(row, row[1:]) if (p[3] >> 24) & 1 and (q[3] >> 24) & 1]
    ctree = STRtree(cseg) if cseg else None; want = 0.0; bare = 0.0
    for r in roads:
        if r['tg'].get('tunnel') in (None, 'no') or not r.get('hp'): continue
        L = r['cl'][-1]; n = max(2, int(L / 0.5)); ds = [L * k / n for k in range(n + 1)]
        for a, b in zip(ds, ds[1:]):
            if HT.height(r['hp'], a) > cover_from(r) or HT.height(r['hp'], b) > cover_from(r): continue
            (mx_, mz_), i_ = at(r['p'], r['cl'], (a + b) / 2); ux_, uz_ = unit(r['p'][i_ + 1][0] - r['p'][i_][0], r['p'][i_ + 1][1] - r['p'][i_][1]); o_ = XS.shift_at(r, (a + b) / 2)
            want += b - a; m = SPoint(mx_ - uz_ * o_, mz_ + ux_ * o_)                    # (on its lanes' middle, where the tiles draw it: xsec.py's shift — freeway)
            if ctree is None or not len(ctree.query(m.buffer(0.5), predicate='intersects')): bare += b - a
    A['tunnel: m covered by the heights'] = round(want, 1); A['audit: a covered stretch without a ceiling, m'] = round(bare, 1)
    # a place's walking ground (the sites' areas, the boxes round home, the hotel place's ground) over an open cut
    grounds = [sbox(a, b, c, d) for a, b, c, d in SITE_GROUND] + [sbox(x0, z0, x1, z1) for x0, x1, z0, z1 in WALK_AREAS] + [sbox(*ESA_GROUND)]
    A['audit: places\' walking ground over an open cut'] = sum(1 for g in grounds if g.intersection(F).area > 0.01)
    # a street broken over a covered tunnel: along each way on the ground that crosses a covered stretch, every metre
    # over it — its roadway across (its half width less 0.3 m) paved, and what lies a metre beyond each of its edges (a
    # median, a walk, a planted strip, nothing) as it is 8 m before and 8 m after the tunnel's footprint, where those two agree
    cg = []
    for ij, fi, row in pieces:
        for p, q in zip(row, row[1:]):
            if (p[3] >> 24) & 1 and (q[3] >> 24) & 1:
                cg.append(SPolygon([(p[0] - p[4] * p[6], p[1] - p[5] * p[6]), (q[0] - q[4] * q[6], q[1] - q[5] * q[6]), (q[0] + q[4] * q[7], q[1] + q[5] * q[7]), (p[0] + p[4] * p[7], p[1] + p[5] * p[7])]).buffer(0))
    C = shapely_union(cg) if cg else SPolygon(); kinds = []
    if not C.is_empty:
        for (i, j), t in tiles.items():
            ox, oz = i * T, j * T
            if not sbox(ox, oz, ox + T, oz + T).intersects(C.buffer(60)): continue
            for v in t.get('k', []):
                n = (len(v) - 1) // 4; x = z = 0; P = []; Q = []
                for q in range(n): x += v[1 + 4 * q]; z += v[2 + 4 * q]; P.append((ox + x / 100, oz + z / 100)); Q.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
                if n >= 2: kinds.append((SPolygon(P + Q[::-1]).buffer(0), 'road' if v[0] in (0, 1) else 'walk' if v[0] in (3, 5) else 'median'))
            for v in t.get('o', []): P = pts(v, 1, 10, ox, oz); kinds += [(SPolygon(P).buffer(0), 'road')] if len(P) >= 3 else []
            for v in t.get('c', []): P = pts(v, 1, 100, ox, oz, True); kinds += [(SPolygon(P).buffer(0), 'walk')] if len(P) >= 3 else []
            for v in t.get('w', []): P = pts(v, 2 + 2 * v[1], 100, ox, oz, True); kinds += [(SPolygon(P).buffer(0), 'walk' if v[0] in (3, 5) else 'median')] if len(P) >= 3 else []
        ktree = STRtree([g for g, _ in kinds])
        def what(x, z):
            hit = {kinds[k][1] for k in ktree.query(SPoint(x, z), predicate='intersects')}
            return 'road' if 'road' in hit else 'median' if 'median' in hit else 'walk' if 'walk' in hit else ''
        broken = 0; streets_over = 0
        broken_at = []
        for r in roads:
            # (round 7, the merge) a roadway is read where the layout laid it: its two edges d metres along its map line
            # (streets.laid_edge — a one-way roadway lies sh off its line and its median edge gives way to a pocket);
            # about the map's line ± half the width its own median and walk were read as breaks (23 m on oneway's bake)
            if r.get('struct') or not (SLine(r['p']).intersects(C) or (r.get('sh') and SLine(offset(r['p'], r['sh'])).intersects(C))): continue
            streets_over += 1; L = r['cl'][-1]
            def st(d):
                (x, z), k = at(r['p'], r['cl'], max(0.0, min(L, d))); ux, uz = unit(r['p'][k + 1][0] - r['p'][k][0], r['p'][k + 1][1] - r['p'][k][1]); return x, z, -uz, ux
            def edges(d): dd = max(0.0, min(L, d)); return ST.laid_edge(r, dd, -1), ST.laid_edge(r, dd, 1)
            def mid(d): x, z, nx, nz = st(d); eL, eR = edges(d); o = (eL + eR) / 2; return x + nx * o, z + nz * o
            on = [d for d in [k * 1.0 for k in range(int(L) + 1)] if C.contains(SPoint(*mid(d)))]
            if not on: continue
            d0, d1 = on[0], on[-1]
            def beyond(d, s): x, z, nx, nz = st(d); eL, eR = edges(d); o = (eL - 1.0) if s < 0 else (eR + 1.0); return what(x + nx * o, z + nz * o)
            for d in on:
                x, z, nx, nz = st(d); eL, eR = edges(d); n_ = int((eR - eL - 0.6) / 0.5) + 1
                bad = any(what(x + nx * o, z + nz * o) != 'road' for o in [eL + 0.3 + k * 0.5 for k in range(max(1, n_))])
                for s in (-1, 1):
                    k4, ka, now_ = beyond(d0 - 8.0, s), beyond(d1 + 8.0, s), beyond(d, s)
                    # what lies beyond an edge stays what it is before and after the tunnel — but a median may give way to a pocket's lane (a roadway) there: that is the street's own shape, not a break
                    if k4 == ka and now_ != k4 and not (k4 == 'median' and now_ == 'road') and not (k4 == 'road' and now_ == 'median'): bad = True   # (31/12/2026: … nor the nose of a divided road's median beside a way that goes across between its two roadways: at the way's two ends the roadways, between them the median — La Cienega Boulevard at the ramps, (2310, -681))
                if bad and len(broken_at) < 12: broken_at.append([round(mid(d)[0], 1), round(mid(d)[1], 1), r.get('name') or '', str(r.get('id', ''))])
                broken += bad
        A['audit: a street broken over a covered tunnel, at'] = broken_at
        A['tunnel: ways on the ground over a covered stretch'] = streets_over; A['audit: a street broken over a covered tunnel (metres)'] = broken
    CUT_AUDIT.update({k: (round(v, 2) if isinstance(v, float) else v) for k, v in A.items()})
    return F

def on_site(x, z): return any(a <= x <= c and b <= z <= d for a, b, c, d in SITE_GROUND)
def feel(routes):
    """how each route drives, measured with the page's own driving (engine/world/drive.js) by tools/route-feel.mjs against
    the limits the browser's checks read too (tools/route-feel.json) → {id: {m: measures, why: [what is over a limit]}}.
    The motion is the page's: a stand-in written here would drift from it. Without node the bake fails — it never skips."""
    tool = os.path.join(HERE, '..', '..', '..', 'tools', 'route-feel.mjs')
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(routes, f, separators=(',', ':')); name = f.name
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(YELLOW, f, separators=(',', ':')); yname = f.name   # (each signal's yellow, as the page will have it from index.json)
    try: out = subprocess.run(['node', tool, name, '--yellow', yname], capture_output=True, text=True)
    except FileNotFoundError: raise SystemExit('the routes\' feel: no node to run tools/route-feel.mjs — a route\'s motion is measured with the page\'s own driving, or the bake does not finish')
    finally: os.remove(name); os.remove(yname)
    if out.returncode: raise SystemExit('the routes\' feel: tools/route-feel.mjs failed:\n' + out.stderr)
    got = json.loads(out.stdout)
    for i, v in got.items():                                                       # (B2: said by name where the test on a straight street had nothing long enough to measure on: route-feel.mjs straightOf)
        if v['m'].get('straightBy') == 'none': print(' %s: on a straight street — not measured: longest straight %.0f m' % (i, v['m']['straightLongest']), flush=True)
        elif v['m'].get('straightBy') == 'longest': print(' %s: on a straight street — measured on its longest straight, %.0f m' % (i, v['m']['straightLongest']), flush=True)
    return got
def audit(r, walls=None, down=None, felt=None):
    """what is wrong with a route's line, as the checks measure it → [why, …] (empty: nothing)"""
    why = []
    if down is not None:                                                          # a deck under every wheel, and no kerb or parapet: the checks' rays down at the six wheel points, every 0.5 m (decks.py)
        _, kerbs, holes, _ = DK.wheels(r, down, skip=on_site)
        if holes: why.append('a wheel has no deck under it %d time(s) (at %s)' % (len(holes), ', '.join('%.1f m (%.1f, %.1f)' % (q[0], q[3], q[4]) for q in holes[:3])))
        if kerbs: why.append('a wheel meets a %s %d time(s) (at %s)' % ('parapet' if any(q[6][0] == 'parapet' for q in kerbs) else 'deck\'s edge' if any(q[6][0] == 'deck' for q in kerbs) else kerbs[0][6][0], len(kerbs), ', '.join('%.1f m (%.1f, %.1f) %.2f m up' % (q[0], q[3], q[4], q[5]) for q in kerbs[:3])))
    if r['outside'][0] > 1.0: why.append('the line leaves the pavement by %.2f m (at %.0f m)' % tuple(r['outside']))
    if walls is not None:
        hit = through_parapet(r, walls)
        if hit: why.append('the path crosses a parapet %d time(s) (at %s)' % (len(hit), ', '.join('%.0f m (%.0f, %.0f)' % q for q in hit[:4])))
    if felt is not None: why += felt['why']                                       # (how it drives — the page's own driving against the checks' limits, feel(); it took the place of an estimate of the slope's push here, the same kind)
    return why
def census(W, out):
    """(B0c) what this bake laid, counted (tools/census.mjs: the one measure the checks use too) → census.json beside this
    script, with the named streets' lines it is counted along (census-streets.json); and what fell against the base, said aloud"""
    lines = collections.defaultdict(list)
    for wid, (tg, nd) in sorted(W.ways.items()):
        if tg.get('highway') in ROAD and tg.get('name') and tg.get('area') != 'yes':
            p = [(int(round(x)), int(round(z))) for x, z in W.pts([n for n in nd if '~' not in n])]; p = [q for k, q in enumerate(p) if k == 0 or q != p[k - 1]]
            if len(p) > 1: lines[tg['name']].append([v for q in p for v in q])
    with open(os.path.join(HERE, 'census-streets.json'), 'w', encoding='utf-8') as f:
        f.write('{"note": "Written by the bake (world.py census): the named streets\' lines, metres, x and z in turn; read by tools/census.mjs. Map data (c) OpenStreetMap contributors, ODbL.",\n"streets": {\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, separators=(',', ':')) for k, v in sorted(lines.items())) + '\n}}\n')
    tool = os.path.join(HERE, '..', '..', '..', 'tools', 'census.mjs')
    for a in (['write', out, os.path.join(HERE, 'census.json')], ['falls']):
        r = subprocess.run(['node', tool, *a], capture_output=True, text=True); print(' ' + r.stdout.strip().replace('\n', '\n '), r.stderr.strip()[:400], flush=True)
        if a[0] == 'write' and r.returncode: raise SystemExit('the census failed')
def main():
    out = sys.argv[1]; W = World(sys.argv[2:])
    # The tiles this run makes: El Segundo's square as before (x −1000…2000, z −2000…1000), and every tile within 1 km of
    # a route or in the ground round home where he may walk. (Its data: fetch.py, blocks.txt.)
    # The box it builds, and beyond it each 1 km block fetched for a place of the atlas (blocks.txt: b<I>_<J> … `# for <place
    # id>`) while that place is at level 1 or more: a place further off is given its map by fetching its blocks — fetch.py
    # --add, then the comment — and its level; only what lies in those blocks comes in. A block beyond the box fetched for
    # no place, or for a place at level 0, is not built.
    bounds = (-1000.0, 5000.0, -2000.0, 10500.0); t0 = time.time()
    lv = {p['id']: p.get('level', 0) for p in ATLAS['places']}
    for l in open(os.path.join(HERE, 'blocks.txt')):
        m = re.match(r'b(-?\d+)_(-?\d+)\s', l); f = re.search(r'#\s*for\s+(\S+)', l)
        if m and f and lv.get(f.group(1), 0) >= 1:
            I, J = int(m.group(1)), int(m.group(2)); b = (1000.0 * I, 1000.0 * (I + 1), 1000.0 * J, 1000.0 * (J + 1))
            if b[0] < bounds[0] or b[1] > bounds[1] or b[2] < bounds[2] or b[3] > bounds[3]: MORE_BOXES.append(b)   # (B3: whole, also where the box cuts it: Hawthorne Boulevard runs on past z 10 500 towards the lighthouse)
    tiles, roads, service, counts, S, place = build(W, bounds); print('built in %.0f s' % (time.time() - t0), flush=True)
    ground_with_cuts(tiles, roads); print(' ground below 0:', CUT_AUDIT, flush=True)
    print(' terminals described (xsec):', TERM_WHOLE, flush=True)
    terminal_paving(tiles); print(' terminals\' paving (xsec):', TERM_AUDIT, flush=True)
    # the decks' audits, over every deck of the map (decks.py: the decks as the page draws them, from the tiles): each a
    # list of places, written to index.json `decks` with where each is
    if os.environ.get('DECKS_DUMP'):
        import pickle; pickle.dump(dict(tiles={k: dict(v) for k, v in tiles.items()}, pieces=DECK_PIECES, roads=[{k: r.get(k) for k in ('id', 'nd', 'p', 'cl', 'cls', 'hp', 'struct', 'lanes', 'w', 'tg')} for r in roads]), open(os.environ['DECKS_DUMP'], 'wb'))
    t1 = time.time(); DECK_AUDIT.update(DK.audits(tiles, DECK_PIECES, roads, HT.height, CLEAR=HT.CLEAR, HT_UP=HT_UP))
    print(' decks\' audits (%.0f s):' % (time.time() - t1), {k: len(DK._places(v)) for k, v in DECK_AUDIT.items()}, flush=True)
    # the places of the atlas at level 1 with no spot: their kerb spot by rule (kerb_spot), then the routes of every place
    found, unplaced = {}, []; DOORS_FOUND = {}
    for p in ATLAS['places']:
        if p['region'] != REGION or p.get('level', 0) < 1 or p.get('spots') or not p.get('at'): continue
        # (B2: `street` may be a list, in order: the first of them that has a kerb for him within reach)
        tried = []; sp, why = lot_spot(W, p, service, S, roads)                                # (E: its own car park first)
        if why: tried.append(why)
        for nm_ in ([] if sp else p['street'] if isinstance(p.get('street'), list) else [p.get('street')]):
            sp, why = kerb_spot(dict(p, street=nm_), roads, S, tiles)
            if sp: break
            tried.append(why)
        why = ' · '.join(tried)
        if sp and any(not i_.get('door') for i_ in p.get('inside') or []): DOORS_FOUND[p['id']] = front_door(W, p, sp); print(' place %s: the dot of its inside at %s' % (p['id'], DOORS_FOUND[p['id']]), flush=True)
        if sp: found[p['id']] = [sp]; print(' place %s: %s, car %s, he %s' % (p['id'], 'its stall by way ' + sp['lot']['aisle'] if sp.get('lot') else 'its kerb spot on ' + sp['street'], sp['car'], sp['foot']), flush=True)
        else: unplaced.append(dict(id=p['id'], why=why)); print(' place %s: NO kerb spot:' % p['id'], why, flush=True)
    specs = make_routes(region_places(found)) if found else ROUTES
    routes, failed, made_of = [], [], {}                                             # (made_of: the spec each was made from)
    for spec in [s for s in specs if not os.environ.get('ONLY') or s['id'] in os.environ['ONLY'].split(',')]:   # (ONLY=id,…: a quick bake of some routes, while working on them)
        spec = dict(spec)
        t1 = time.time()
        try:
            if spec.get('edge'):                                                    # (B3)
                P_ = next(p for p in ATLAS['places'] if p['id'] == spec['edge_to']); out_ = spec['edge'] == 'out'
                box_ = spec.get('edge_box')                                         # (w25: `edge_box` — the ground a road leaves where its own map ends inside the great box: Torrance Boulevard at x 2000)
                within_ = (lambda x, z: box_[0] <= x <= box_[1] and box_[2] <= z <= box_[3]) if box_ else lambda x, z: bounds[0] < x < bounds[1] and bounds[2] < z < bounds[3] or any(a <= x <= b and c <= z <= d for a, b, c, d in MORE_BOXES)
                e_, b_ = edge_point(W, roads, spec['edge_road'][0], xz_of(P_['far']['point']), out_, within_, S); spec['b' if out_ else 'a'] = e_
                if not out_: spec['begin'] = b_ or e_
                print(' route %s: %s the ground at (%.0f, %.0f)' % (spec['id'], 'leaves' if out_ else 'comes onto', *e_), flush=True)
            for k in ('a', 'b'):
                if spec.get(k) is None: la, lo = spec[k + '_ll']; spec[k] = ((lo - LON0) * KX, -(la - LAT0) * KZ)
            routes.append(route(W, roads, service, S, spec)); made_of[spec['id']] = spec
        except (SystemExit, AssertionError) as e:                                   # (a route the map gives no way for, or whose own asserts fail: held with why, the bake goes on)
            if spec.get('rule') != 'quickest' and not spec['toPlace'] in found and not spec['fromPlace'] in found: raise
            failed.append(dict(id=spec['id'], fromPlace=spec['fromPlace'], toPlace=spec['toPlace'], toSpot=spec['toSpot'], why=['the builder could not make it: %s' % (e,)])); print(' route %s FAILED: %s' % (spec['id'], e), flush=True); continue
        print(' route %s in %.0f s' % (spec['id'], time.time() - t1) + (' · ways cut by height planned whole: %s' % sorted(set(WHOLE_JOINED)) if WHOLE_JOINED else ''), flush=True); WHOLE_JOINED.clear()
    n_ = clear_view(tiles, found); print(' his own car parks: %d parked cars that stood between him and the door taken away' % n_, flush=True); counts['parked cars'] -= n_
    # where his car is put at the end of a route home no car of the street's stands (those were put along the kerbs
    # first): none within a car's length and a metre of it, front or back, in its own lane of parking
    gone = 0
    for P in [r['park'] for r in routes if r.get('park')]:
        ca, sa = math.cos(P['a']), math.sin(P['a'])
        for i in range(int((P['x'] - 20) // T), int((P['x'] + 20) // T) + 1):
            for j in range(int((P['z'] - 20) // T), int((P['z'] + 20) // T) + 1):
                t = tiles.get((i, j))
                if not t: continue
                left = []
                for q in t.get('p', []):
                    if q[0] == 5:
                        dx, dz = q[1] / 10 + i * T - P['x'], q[2] / 10 + j * T - P['z']
                        if abs(dx * ca + dz * sa) < 5.8 and abs(dz * ca - dx * sa) < 2.4: gone += 1; continue
                    left.append(q)
                t['p'] = left
    counts['cars at the kerb'] -= gone
    # … nor within a car and a half's width (2.2 m) of the line of one of his drives, where that runs on the ground
    cells = collections.defaultdict(list); way = set()
    for (i, j), t in tiles.items():
        for q in t.get('p', []):
            if q[0] == 5: x, z = q[1] / 10 + i * T, q[2] / 10 + j * T; cells[(int(x // 10), int(z // 10))].append((x, z, (i, j), id(q)))
    for r in routes:
        for k in range(0, len(r['pts']) // 2, 4):
            if r.get('y') and r['y'][k] > 1000: continue
            x, z = r['pts'][2 * k] / 1000.0, r['pts'][2 * k + 1] / 1000.0; cx, cz = int(x // 10), int(z // 10)
            for u in (-1, 0, 1):
                for v in (-1, 0, 1): way.update((c[2], c[3]) for c in cells.get((cx + u, cz + v), ()) if (c[0] - x) ** 2 + (c[1] - z) ** 2 < 2.3 ** 2)
    for ij in {w_[0] for w_ in way}: tiles[ij]['p'] = [q for q in tiles[ij]['p'] if (ij, id(q)) not in way]
    counts['cars at the kerb'] -= len(way); counts["parked cars that stood in a drive's way, taken away"] = len(way)
    keep = {(i, j) for i in range(-2, 4) for j in range(-4, 2)}
    for r in routes:
        for k in range(0, len(r['pts']) // 2, 40):
            x, z = r['pts'][2 * k] / 1000.0, r['pts'][2 * k + 1] / 1000.0
            for i in range(int((x - 1000) // T), int((x + 1000) // T) + 1):
                for j in range(int((z - 1000) // T), int((z + 1000) // T) + 1):
                    if max(T * i - x, 0, x - T * (i + 1)) ** 2 + max(T * j - z, 0, z - T * (j + 1)) ** 2 < 1000.0 ** 2: keep.add((i, j))
    for x0, x1, z0, z1 in WALK_AREAS:
        keep |= {(i, j) for i in range(int(x0 // T), int(x1 // T) + 1) for j in range(int(z0 // T), int(z1 // T) + 1)}
    tiles = {k: v for k, v in tiles.items() if k in keep}
    import plant7                                                                  # (round 7) nothing planted stands on a carriageway
    UNPLANTED[:] = plant7.unplant(tiles); counts['trees and palms not planted: on a carriageway'] = len(UNPLANTED)
    # round 7 (frontage.py): the buildings' detail within its reach of a route offered or a place of the atlas, the names'
    # boards, power lines, poles, walls, fences, hedges, bus stops, the backs of homes; the audits and the table
    spots = [(s_['car'][0], s_['car'][1]) for p in ATLAS['places'] if p.get('region') == REGION for s_ in p.get('spots', []) if s_.get('car')] + \
            [(s_['car'][0], s_['car'][1]) for sps in found.values() for s_ in sps]
    t1 = time.time(); FRONT_AUDIT.update(FRONTAGE[0].finish(tiles, routes, spots, counts)); FRONT_AUDIT['before'] = FRONTAGE[0].before(); print(' frontage (%.0f s):' % (time.time() - t1), FRONT_AUDIT['audit'], flush=True)
    # what stands, against every surface a car is driven on at its height (standing.py; the survey's test of round 7):
    # whole map and the corridor of the two routes he drives (60 m of their lines) — index.json `standing`
    t1 = time.time(); G = SD.Ground(tiles)                                         # (the trees and palms once more against the tiles as written: whatever was laid after build's own pass)
    for (i, j), t in tiles.items():
        keep_ = []
        for q in t.get('p', []):
            if q[0] in (0, 1):
                x, z = q[1] / 10 + i * T, q[2] / 10 + j * T; got = SD.settle(G, SD.KIND[q[0]][0], x, z, SD.KIND[q[0]][1], (q[4] / 10) or SD.KIND[q[0]][2])
                if got is None: counts['standing: trees and palms not planted (no legal place within 2 m)'] += 1; continue
                if got[2]: q = list(q); q[1], q[2] = int(round((got[0] - i * T) * 10)), int(round((got[1] - j * T) * 10)); counts['standing: trees and palms moved off a roadway\'s edge'] += 1
            keep_.append(q)
        if 'p' in t: t['p'] = keep_
    STANDING.update(SD.audit(tiles, [r for r in routes if r['id'] in CORRIDOR_ROUTES]))
    STANDING['placing'] = {k[len('standing: '):]: v for k, v in sorted(list(S['audit'].items()) + list(counts.items())) if k.startswith('standing: ')}
    STANDING['not_built'] = SD.NOT_BUILT
    print(' what stands (%.0f s):' % (time.time() - t1), {k: [v['IN'], v['EDGE'], v['WALK']] for k, v in STANDING['kinds'].items()}, STANDING['placing'], flush=True)
    import greens; greens.over(tiles, counts); print(' laid over the park round it:', {k[8:-29]: v for k, v in counts.items() if k.startswith('greens: ')}, flush=True)
    lot_ground(tiles, counts, [tuple(sp_['foot'][:2]) for v_ in found.values() for sp_ in v_ if sp_.get('lot')]); print(' car parks paved where the ground round them is not:', {k: v for k, v in counts.items() if k.startswith('car parks')}, flush=True)
    os.makedirs(os.path.join(out, 'tiles'), exist_ok=True)
    for f in os.listdir(os.path.join(out, 'tiles')): os.remove(os.path.join(out, 'tiles', f))
    index, total = [], 0
    # the lanes the other cars drive (A3, traffic.py), from the same roads and crossings the streets above are laid by
    st = collections.Counter(); LN = traffic.lanes(roads, S, HT.height, st); TR = traffic.rows(LN)
    for key, t in tiles.items():
        if TR.get(key): t['tr'] = TR[key]
    print(' the other cars\' lanes: %d, %.0f km' % (len(LN), sum(l.L for l in LN) / 1000), dict(st), flush=True)
    for (i, j), t in sorted(tiles.items()):
        body = json.dumps(dict(v=1, i=i, j=j, g=1 if of_homes(t) else 0, **{k: t[k] for k in sorted(t)}), separators=(',', ':'))
        with open(os.path.join(out, 'tiles', f'{i}_{j}.json'), 'w') as f: f.write(body)
        index.append([i, j, len(body), len(t['b'])]); total += len(body)
    # (round 7, streets) the streets' audits, each over the whole map and the corridor of the two routes (60 m round the
    # lines of esa-att and att-anza-1a…2c): the stretch rule's (STREET_HITS) and the lines' and planted things' as the
    # tiles hold them (lines7.py)
    import lines7
    t1 = time.time(); hits = dict(STREET_HITS); hits.update(lines7.audit(out))
    hits['divided roadways short of room for their pockets (lanes narrowed or laid outward: kerb-to-kerb to be seen)'] = [tuple(q['at']) for q in ST.SHORT]   # (round 7, oneway)
    cor = [SLine([(r['pts'][k] / 1000.0, r['pts'][k + 1] / 1000.0) for k in range(0, len(r['pts']), 20)]).buffer(60.0, resolution=4) for r in routes if r['id'] in CORRIDOR]
    cor = shapely_union(cor) if cor else None
    from shapely.prepared import prep as _prep
    pc = _prep(cor) if cor is not None else None
    STREET_AUDIT.clear()
    for k, v in hits.items():
        inc = [q for q in v if pc is not None and pc.contains(SPoint(q[0], q[1]))]
        STREET_AUDIT[k] = dict(map=len(v), corridor=len(inc), at=[[round(q[0], 1), round(q[1], 1)] for q in inc][:200])
    STREET_AUDIT['stretch rule'] = {k: v for k, v in STREET_A.items()}
    STREET_AUDIT['pockets short of room'] = [dict(q, latlon=[round(LAT0 - q['at'][1] / KZ, 5), round(LON0 + q['at'][0] / KX, 5)]) for q in ST.SHORT]   # (round 7, oneway: each with its shortfall and what was assumed)
    print(' streets\' audit (%.0f s):' % (time.time() - t1), {k: (v['map'], v['corridor']) for k, v in STREET_AUDIT.items() if 'map' in v}, STREET_A, flush=True)
    # the hotel place's streets, for its own page (a module of its own: that page is one file) — and the lanes the cars
    # of that page keep: each a route like the car's own (the lane's line as a car drives it), cut to that place's
    # ground, a point every 2 m; with it the speed they keep and where a car's middle stops for which signal
    # (B2) … and what the rows of frontage_seen.json lay beside those streets: the buildings the tiles hold there, their boards, the lots'
    # fronts, closes, poles with their wires and lights, small things — the same on that page as in the world
    on_ = lambda x, z: ESA_GROUND[0] <= x < ESA_GROUND[2] and ESA_GROUND[1] <= z < ESA_GROUND[3]
    for (i, j), t in tiles.items():
        if not (i * T < ESA_GROUND[2] and (i + 1) * T > ESA_GROUND[0] and j * T < ESA_GROUND[3] and (j + 1) * T > ESA_GROUND[1]): continue
        at_ = lambda x, z: on_(i * T + x / 10, j * T + z / 10); pl_ = place[(i, j)] if (i, j) in place else {}; put_ = lambda k, v: pl_.setdefault(k, []).append(v)
        for b_, bx_ in zip(t.get('b', []), t.get('bx', [])):
            n_ = (len(b_) - 2) // 2; cx_, cz_ = i * T + sum(b_[2::2]) / n_ / 10, j * T + sum(b_[3::2]) / n_ / 10
            if ESA_BOX[0] < cx_ < ESA_BOX[1] and ESA_BOX[2] < cz_ < ESA_BOX[3]: put_('b', b_); put_('bx', bx_)
        if pl_.get('b') and t.get('nm'): pl_['nm'] = t['nm']
        for k_, a_ in (('a', 1), ('bl', 2), ('sk', 1), ('pw', 1), ('pl', 1)):
            for v in t.get(k_, []):
                if at_(v[a_], v[a_ + 1]): put_(k_, v)
        for v in t.get('p', []):
            if v[0] == 3 and at_(v[1], v[2]): put_('p', v)
        if pl_: place[(i, j)] = pl_
    body = json.dumps({f'{i}_{j}': dict(v=1, i=i, j=j, n=1, **{k: t[k] for k in sorted(t)}) for (i, j), t in sorted(place.items()) if any(t.values())}, separators=(',', ':'))
    lanes = []; G = ESA_GROUND
    for n, (a, b, v) in enumerate(ESA_TRAFFIC):
        r = route(W, roads, service, S, dict(id='esa-traffic-%d' % n, name='', a=a, b=b, **{'from': '', 'to': ''}))
        p = [(r['pts'][2 * k] / 1000.0, r['pts'][2 * k + 1] / 1000.0) for k in range(len(r['pts']) // 2)]
        ins = [k for k, (x, z) in enumerate(p) if G[0] + 2 <= x < G[2] - 2 and G[1] + 2 <= z < G[3] - 2]; k0, k1 = ins[0], ins[-1]
        assert k1 - k0 == len(ins) - 1 and (k1 - k0) / 2 > 400, ('a lane of the hotel place\'s traffic leaves its ground', n, k0, k1, len(ins))
        assert all(kind == 0 for _, kind, _, _ in r['ctl']), ('a stop sign on a lane of the hotel place\'s traffic', n, r['ctl'])
        # (a route's stop is its back axle's, 3.75 m behind the bumper; a car here is placed by its middle, 2.3 m behind its own)
        stops = [[round(s + 1.45 - k0 / 2.0, 1), j, g] for s, kind, j, g in r['ctl'] if k0 / 2.0 + 8 < s + 1.45 < k1 / 2.0]
        lanes.append(dict(v=v, stops=stops, p=[int(round(c * 10)) for pt in p[k0:k1 + 1:4] for c in pt]))
    with open(os.path.join(ESA_DIR, 'streets.js'), 'w') as f:
        f.write('/* Written by places/south-bay/data/world.py: do not edit. The streets of this place\'s ground as the South Bay world lays\n'
                '   them out (its tiles, cut to this ground, with nothing but streets in them: see TILE in that script), so that this\n'
                '   place\'s own page and the world draw one and the same street; and the lanes this page\'s cars keep along Sepulveda\n'
                '   and Mariposa (p: x, z in decimetres every 2 m; v: metres a second; stops: [metres along, junction, group] — where a\n'
                '   car\'s middle stops while that signal is not green). Map data (c) OpenStreetMap contributors, ODbL. */\n'
                'export const TILES = ' + body + ';\n'
                '/* the map\'s buildings of this ground that those tiles build, each from what was SEEN (frontage_seen.json): town.js leaves them out */\n'
                'export const HELD = ' + json.dumps(sorted(HELD_IN_BOX), separators=(',', ':')) + ';\n'
                'export const LANES = ' + json.dumps(lanes, separators=(',', ':')) + ';\n'
                'export const YELLOW = ' + json.dumps(YELLOW, separators=(',', ':')) + ';\n')
    # each route in a file of its own (a page loads the one it drives); routes.json lists them
    # where the car stands at the place a route leaves from: the stall a route to that spot ends in (a drive from a stall
    # under a house, or from the garage's third floor, begins there as surely as one arriving ends there)
    stands = {}                                                                    # (one pose a spot: the first route that ends there — the drives into a stall by themselves end a centimetre or two apart)
    for r in routes:
        if r.get('park') and 'toPlace' in r: stands.setdefault((r['toPlace'], r['toSpot']), r['park'])
    for r in routes:
        if 'fromPlace' in r: r['start'] = stands.get((r['fromPlace'], r['fromSpot']))
    # The routes' audit: what the checks would find wrong with a route's line, measured here on every route built, so that
    # no route brings it back unseen. A route that fails is HELD: built, but not offered (left out of routes.json and of
    # routes/, listed in index.json `held` with why): the page then says there is no drive from there yet.
    corridor_audit(routes)
    held = list(failed); walls = parapets(tiles); down = DK.Down(tiles, ground=True)              # (the decks and the ground's walks, aprons, medians: what the checks' rays meet)
    t1 = time.time(); FELT.clear(); FELT.update(feel([dict(r, kind='car') for r in routes])); print(' the routes\' feel, %d routes driven (%.0f s)' % (len(FELT), time.time() - t1), flush=True)
    MENDED.clear(); ANOTHER.clear()
    for i_, r in enumerate(routes):
        why = audit(r, walls, down, FELT[r['id']]); mends, bar_ = [], list(made_of[r['id']].get('bar') or [])
        def made(spec_):
            q_ = route(W, roads, service, S, spec_); q_.update({k: r[k] for k in ('start',) if k in r}); f_ = feel([dict(q_, kind='car')])[r['id']]; return q_, f_, audit(q_, walls, down, f_)
        def mended_(q_, f_, left__, spec_):                                        # (B3: a wheel on a kerb, a sawn wheel: the line mended there and driven again)
            ms = []
            for _ in range(MEND_ROUNDS):
                more = mends_for(q_, down, f_, ms)
                if not more: break
                ms += more; q_, f_, left__ = made(dict(spec_, mend=ms))
                if not left__: break
            return q_, f_, left__, ms
        if why:
            q, felt_, left_ = r, FELT[r['id']], why
            try:
                q, felt_, left_, mends = mended_(q, felt_, why, made_of[r['id']])
                while left_ and len(bar_) < 3 * BAR_MOST and made_of[r['id']].get('rule') == 'quickest':      # (B4: still held: by another way)
                    more = [w_ for w_ in another_way(W, roads, service, dict(made_of[r['id']], bar=bar_), q, left_) if w_ not in bar_]
                    if not more: break
                    bar_ = bar_ + more; q, felt_, left_ = made(dict(made_of[r['id']], bar=bar_)); mends = []
                    if left_: q, felt_, left_, mends = mended_(q, felt_, left_, dict(made_of[r['id']], bar=bar_))
            except (SystemExit, AssertionError) as e: left_ = left_ or why; print(' route %s: its mended line, or another way, could not be made: %s' % (r['id'], e), flush=True)
            if mends or bar_: print(' route %s: %s — mended %s%s → %s' % (r['id'], why, [(m['what'], round(m['s']), (round(m['x']), round(m['z'])), m['by']) for m in mends], ' · not by %s' % bar_ if bar_ else '', left_ or 'drives'), flush=True)
            if not left_:
                routes[i_], FELT[r['id']], why = q, felt_, []; made_of[r['id']] = dict(made_of[r['id']], bar=bar_)
                if mends: MENDED[r['id']] = [dict(what=m['what'], at=[round(m['x'], 1), round(m['z'], 1)], s=round(m['s']), by=m['by']) for m in mends]
                if bar_: ANOTHER[r['id']] = list(bar_)
        r = routes[i_]
        if why: held.append(dict(id=r['id'], **{k: r[k] for k in ('fromPlace', 'toPlace', 'toSpot') if k in r}, why=why))
    ROUTE_AUDIT.update({'routes whose line leaves the pavement by > 1.0 m': sum(1 for h in held if any(w.startswith('the line leaves') for w in h['why'])),
                  'routes driven over a limit of the checks (tools/route-feel.json)': sum(1 for h in held if any(w in FELT.get(h['id'], {}).get('why', []) for w in h['why'])),
                  'routes whose path crosses a parapet': sum(1 for h in held if any(w.startswith('the path crosses a parapet') for w in h['why'])),
                  'routes with a wheel where no deck is under it': sum(1 for h in held if any(w.startswith('a wheel has no deck') for w in h['why'])),
                  'routes with a wheel on a kerb (of the ground or a deck) or a parapet': sum(1 for h in held if any(w.startswith('a wheel meets') for w in h['why'])),
                  'routes over a line on red from some start clock (of all built)': sum(1 for v in FELT.values() if v['m'].get('reds')),
                  'lines crossed on red from some start clock (of all built)': sum(len(v['m'].get('reds') or []) for v in FELT.values())})
    HELD_ROUTES[:] = held
    if os.environ.get('HELD_DUMP'):                                                # (HELD_DUMP=<dir>: every route built, offered or held, written there — to look at a held one's line)
        os.makedirs(os.environ['HELD_DUMP'], exist_ok=True)
        for r in routes:
            with open(os.path.join(os.environ['HELD_DUMP'], r['id'] + '.json'), 'w') as f: json.dump(r, f, separators=(',', ':'))
    routes = [r for r in routes if r['id'] not in {h['id'] for h in held}]
    os.makedirs(os.path.join(out, 'routes'), exist_ok=True)
    for f in os.listdir(os.path.join(out, 'routes')): os.remove(os.path.join(out, 'routes', f))
    for r in routes: r['kind'] = 'car'                                             # (which way of going a route is for: atlas.ways' kind — round 6)
    for r in routes:
        with open(os.path.join(out, 'routes', r['id'] + '.json'), 'w') as f: json.dump(r, f, separators=(',', ':'))
    with open(os.path.join(out, 'routes.json'), 'w') as f:
        json.dump([dict(id=r['id'], name=r['name'], frm=r['frm'], to=r['to'], length=r['length'], home=r.get('home'), by=r.get('by'),
                        **{k: r[k] for k in ('kind', 'fromPlace', 'fromSpot', 'toPlace', 'toSpot', 'via', 'edge', 'park', 'start') if k in r}) for r in routes], f, separators=(',', ':'), ensure_ascii=False)
    # the spots the bake found (places at level 1): world/places.json, the atlas's shape of a spot (the page reads either);
    # the car's height there is where the route arriving at it ends
    for pid, sps in found.items():
        for sp in sps:
            r = next((r for r in routes if r.get('toPlace') == pid and r.get('toSpot') == sp['id'] and r.get('y')), None)
            if r: sp['car'][3] = round(r['y'][-1] / 1000.0, 3)
    with open(os.path.join(out, 'places.json'), 'w') as f:
        json.dump(dict(note='Written by places/south-bay/data/world.py: do not edit. The spots the bake found for the atlas\'s places at level 1 (a point and its times, no spot): at the kerb of its street (world.py kerb_spot). The shape of an atlas spot.',
                       places={pid: dict(spots=[{k: v for k, v in sp.items() if k != 'kerb'} for sp in sps], **({'door': DOORS_FOUND[pid]} if pid in DOORS_FOUND else {})) for pid, sps in found.items()}, unplaced=unplaced), f, ensure_ascii=False, indent=1)
    with open(os.path.join(out, 'index.json'), 'w') as f:
        json.dump(dict(v=1, tile=T, origin=[LAT0, LON0], bounds=bounds, tiles=index, held=HELD_ROUTES, route_audit=ROUTE_AUDIT, feel={k: {q: v['m'][q] for q in FEEL_KEYS} for k, v in sorted(FELT.items())}, signals=S['audit']['signals'], counts={k: whole(v) for k, v in counts.items()}, long_spans=LONG_SPANS, steps=STEPS, decks={k: dict(n=len(DK._places(v)), at=[list(q[0]) + [q[1]] for q in DK._places(v)]) for k, v in DECK_AUDIT.items()}, abutments_out=ABUT_OUT, over_walk=OVER_WALK, fill_open=FILL_OPEN, fill_through=FILL_THROUGH, rail_starts=RAIL_STARTS, edge_audit=EDGE_AUDIT, edge_open=EDGE_OPEN, ends_open=ENDS_OPEN, cuts=CUT_AUDIT, street_audit=STREET_AUDIT, frontage=FRONT_AUDIT, standing=STANDING, yellow=YELLOW, streets={k: whole(v) for k, v in sorted(S['audit'].items())}, terminals=TERMINALS, xsec_probe=xsec_probe(tiles), xsec=XSEC_AUDIT, xsec_steps=XSEC_STEPS, terminal_paving=TERM_AUDIT, terminals_whole=TERM_WHOLE, terminal_paving_at=TERM_PLACES, paint=PAINT_AUDIT, road_class=CLASS_AUDIT,
                       route_lines=dict(splits=sorted({(x, z) for x, z, _ in SPLIT_SEEN}), off_the_kerb=sorted({(x, z): m for x, z, m in sorted(KERB_KEPT)}.items()), no_turning_round=sorted(set(TURNED_ROUND)), mended=MENDED, another_way=ANOTHER, off_the_median=sorted({(x, z): m for x, z, m in sorted(MEDIAN_KEPT)}.items()))), f, separators=(',', ':'))   # (route_lines, B1: where the routes' lines were taken straight through a split, and moved back off a kerb)
    traffic.clear(out)                                                               # (the other cars' lanes that lie on what the tiles draw)
    print(len(index), 'tiles,', total // 1024, 'kB;', dict(counts))
    census(W, out)
    print(' the hotel place\'s own streets: %d squares, %d kB; its cars\' lanes:' % (len(place), len(body) // 1024), ['%d m at %.1f m/s, stops %s' % (len(l['p']) - 2, l['v'], l['stops']) for l in lanes])
    print(' roads eased into curves: %d (of their points %d moved, %.2f m at most; %d added)' % W.eased)
    print(' streets:', dict(sorted(S['audit'].items())))
    print(' cross-section (freeway):', XSEC_AUDIT, XSEC_STEPS[:20])
    print(' edges\' audit (parapet):', EDGE_AUDIT, '· ends open:', ENDS_OPEN)
    print(' routes\' audit:', ROUTE_AUDIT, '· held:', len(HELD_ROUTES), [(h['id'], h['why']) for h in HELD_ROUTES])
    for r in routes: print(' route', r['id'], r['length'], 'm · strays', r['stray'], 'm from the lane\'s line at most · the line', r['outside'][0], 'm outside the streets\' pavement at most (at', r['outside'][1], 'm) ·', round(sum(b - a for a, b in r['straight'])), 'm straight ·', len(r['ctl']), 'controls', r['ctl'], '· turns', r['turns'])

def whole(v):
    """a count to the nearest whole; a list of places (an audit may say where) as it is"""
    return v if isinstance(v, (list, tuple)) else round(v)

if __name__ == '__main__': main()
