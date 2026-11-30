#!/usr/bin/env python3
"""Turns the OpenStreetMap extracts of osm/ (fetch.py) into the ground of the Ba Đình world: its streets, lanes,
walks, medians, houses, trees and the poles with their wires, cut into squares the page builds as the walker comes.

usage: python3 city.py            (reads osm/*.osm, writes ../world/index.json and ../world/tiles/<i>_<j>.json)
Data (c) OpenStreetMap contributors, ODbL.

THE FRAME. Metres; x east, z south, y up. The origin is the inner north-west corner of the living room of flat 507 as
places/van-bao-507 draws it, on the ground: so the flat's own frame is this one turned (K4's long side runs 13.73°
south of east; see ../k4.js) and lifted 13.4 m. It was set from block K4's outline (OSM way 1292544279: 72.1 × 11.4 m)
and what the 2013 videos say of which way the flat looks: the end wall with the loggia and the big room's window faces
WNW (the evening sun comes straight in at 3:06 of MVI_3109), the gallery runs along the NNE side.

WHAT A PLACE KNOWS THAT THE MAP DOES NOT goes in the short lists below: SITES (what is built by hand and left out of
the squares), LATER (what was built after 2012 and is not in the years shown), WIDTH (the few streets whose width a
photograph or the satellite pictures give), KNOWN (the houses his photographs show, as they show them), CLEAR (where
his photographs show no tree).

THE MAP IS OF 2026. The squares show 1996–2012. Rules: a building OSM says was started after 2012 is left out, and so
is every building in LATER; where they stood, KNOWN has what his photographs show there. Everything else is drawn
as the map has it now — a guess for the years before, flagged so.

Where the map has no house along a street, houses are made up (FILL): Hanoi's street fronts are unbroken rows of
tube houses, three to six floors, three to six metres wide; the map has drawn perhaps one in three. They carry a
flag, so that the page can tell the drawn from the made-up.

TILE (lengths in decimetres, local to the square's north-west corner):
  b  [[h, kind, seed, era, x,z,…]]   buildings, outline counter-clockwise seen from above. h: height of the walls (dm);
                                     kind: 0 tube house 1 estate block 2 tower 3 office/hotel 4 villa (hip roof)
                                     5 school 6 temple (tiled roof) 7 shed 8 low; era: 0 always, 1 made up (FILL),
                                     2 shown only from 2010 (Lotte rising), 3 open roof, 4 traced by machine,
                                     5 read off his photographs (KNOWN)
  bs [spec or null, …]               beside b, one each: what his photographs show of the house (KNOWN)
  r  [[hw, kind, x,z,…]]             roadways along a centre line: hw half width (dm); kind 0 asphalt road 1 concrete
                                     lane 2 paved path 3 steps
  w  [[hw, x,z,…]]                   walks (raised 15 cm, a kerb on both edges), along their own centre line
  d  [[hw, x,z,…]]                   medians (raised 20 cm, planted)
  a  [[kind, x,z,…]]                 areas: 0 green 1 paved yard 2 school yard 3 water 4 bare ground
  m  [[type, x,z,…]]                 painted lines: 0 white broken 1 white solid 2 a zebra crossing's bars
                                     (x,z,x,z: across the road, its two ends)
  t  [[x, z, s, kind]]               trees: s crown radius (dm); kind 0 xà cừ 1 bằng lăng 2 sấu 3 bàng 4 phượng
  p  [[x,z,x,z,…]]                   a row of poles along one side of one street, wired from each to the next
"""
import xml.etree.ElementTree as ET, glob, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'world')
LAT_O, LON_O = 21.0342227, 105.8161668        # flat 507's model origin, on the ground (see THE FRAME)
KX = math.cos(math.radians(LAT_O)) * 111320.0; KZ = 110574.0
TILE = 160.0
BOUNDS = (-640.0, 1000.0, -720.0, 500.0)       # the world: x0, x1, z0, z1 (metres); nothing outside is kept

def xy(lat, lon): return ((lon - LON_O) * KX, (LAT_O - lat) * KZ)

# ── what a place knows ──────────────────────────────────────────────────────────────────────────────────────────
SITES = {
    # block K4 (32 Vạn Bảo) and the villas' plot north of its yard: built by ../k4.js (world frame, metres)
    'k4': {'ways': [1292544279], 'boxes': [[(-11.0, 9.8), (61.0, 27.2), (63.9, 14.8), (-7.9, -3.2)]]},
    # The two schools: their buildings are the squares' (one builder for every house), the site only keeps made-up
    # houses out of the grounds and hands ../schools.js what it adds (the gate, the yard, the flag, the wall).
    # Tiểu học Nguyễn Bá Ngọc as it was, at 18 ngõ 294 Đội Cấn, in the grounds of the đình of Kim Mã Thượng. The gate:
    # where the lane from Đội Cấn (ngõ 294, then ngách 294/8) comes into the grounds — the 2014 photos (IMG_4963–4970)
    # look down that lane at two yellow posts under a green board with the school's name. The lane's mouth on Đội
    # Cấn has two white posts (IMG_4959–4960).
    # The grounds stop short of ngách 294/8, which comes from the east to the gate and turns north along them, then
    # west along their north side: the houses lining the lane up to the gate are the lane's (made up, as the photos
    # show houses there).
    'nbn': {'ways': [], 'draw': 'city', 'boxes': [[(-392.0, -392.0), (-344.2, -392.0), (-344.8, -339.8), (-392.0, -339.8)]],
            'gate': dict(at=(-344.5, -362.6), face=(1.0, 0.0), width=3.2, posts='#e3c45a', board='#2f7a55', words=['TRƯỜNG TIỂU HỌC', 'NGUYỄN BÁ NGỌC']),
            'mouth': dict(at=(-311.2, -412.4), along=(-5.8, 50.6), width=3.6)},
    # THCS Thống Nhất, 42 ngõ 210 Đội Cấn (on the map of 2026: Ngọc Hà, its second site): its ground and three buildings.
    # The gate: on the lane along the ground's east side, at the point nearest the lane's bend (a guess: no photograph).
    # The map draws the ground's east side on the middle of ngõ 210: the wall stands back from the lane by its half width.
    'tn': {'ways': [], 'draw': 'city', 'boxes': [[(434.0, -42.0), (432.0, 25.5), (493.5, 26.9), (495.8, -38.8)]],
           'gate': dict(at=(494.7, -6.9), face=(1.0, 0.0), width=4.0, posts='#e8d9a0', board='#1f4f8a', words=['TRƯỜNG THCS', 'THỐNG NHẤT'])},
}
# where the made-up houses (FILL) follow what a photograph shows rather than the street's usual run: the plot across
# ngõ 34 from K4's gallery, where the 2013 clip (MVI_3110, 1:16–1:28) looks down on villas of two and three floors
# under red tiled roofs, with arched windows. The map has no house there at all.
STYLES = [([(8.5, -36.5), (68.0, -26.0), (60.5, 6.5), (12.5, -4.0), (7.5, -9.5)], dict(villa=0.6, levels=[2, 3, 3, 3]))]

# buildings the map does not say enough about: (kind, floors)
KIND = {1286509451: (5, 2)}            # Nguyễn Bá Ngọc's school building, by the đình (2 floors: a guess)

# ── HOUSES READ OFF HIS PHOTOGRAPHS. Each: where it stands — `at`, a point inside a house the map has, or `poly`, its
#    outline read off the photograph (what the map has there is taken away) — and what the photograph shows: f floors;
#    c paint (a name of citywork.js's PAINTS, or r,g,b); fd the compass bearing its front looks to; st its storeys above
#    the ground floor, one letter each (B balcony with balusters, I balcony with iron rails, W windows with a ledge,
#    C windows in a cage, L louvred doors on a balcony); s its side walls ('raw' concrete or 'paint'); t a terrace with a
#    balustrade along the front; ac the storeys with an air conditioner (up to); ri what stands on the roof (citywork.js:
#    huts, pavilions on posts, canopies, rebar, tanks, placed in fractions of the roof across its front and in from it);
#    k its kind (1 an estate block, 4 under a hip roof). The poses: the photogrammetry of EVIDENCE.md ("the frames").
def front_box(c, brg, w, d):
    """a house whose front's middle is c, looking to the compass bearing brg, w wide and d deep"""
    fx, fz = math.sin(math.radians(brg)), -math.cos(math.radians(brg))
    rx, rz = -fz, fx
    a = (c[0] - rx * w / 2, c[1] - rz * w / 2); b = (c[0] + rx * w / 2, c[1] + rz * w / 2)
    return [a, b, (b[0] - fx * d, b[1] - fz * d), (a[0] - fx * d, a[1] - fz * d)]
def grid_box(c, L, W):
    """a block on K4's grid (its long side 13.73° south of east), its middle c, L long and W wide"""
    ux, uz, vx, vz = 0.9714, 0.2373, -0.2373, 0.9714
    return [(c[0] + sx * ux * L / 2 + sy * vx * W / 2, c[1] + sx * uz * L / 2 + sy * vz * W / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
CLEAR = [
    dict(at=(-4.18, 11.07), b=(198, 246), r=(5, 90)),     # from the parents' balcony, 216° (MVI_3109 4:06–4:10)
    dict(at=(-4.18, 11.07), b=(255, 318), r=(3, 19)),     # from the parents' balcony down on ngõ 3 Vạn Phúc (4:22): shrubs only
    dict(at=(9.0, 1.2), b=(292, 352), r=(3, 32)),         # from the stair at the fifth floor, 321° (MVI_3109 0:06)
]
KNOWN = [
    # from the parents' balcony (MVI_3109, the frames at 4:06–4:10, looking 216°, the evening of 15 June 2013):
    # the house across the yard with the terrace: three floors, a white balustrade of turned balusters along its front,
    # on it a pavilion on two white columns under a green gable (its cream pediment to us) and, beside it, a lower one
    # under a red hip roof. Its front stands square to that look, 14 m off (the balustrade's height and the rails'
    # spacing): not as the traced footprint lies.
    dict(poly=front_box((-11.7, 21.55), 36, 6.9, 8.0), f=3, c='cream', fd=36, st='BW', t=1, ac=0, s='paint',
         ri=[['pav', 0.03, 0.5, 0.12, 0.62, 'gable', 'green', 'col', 2.8, 1.3, 'cream'], ['pav', 0.5, 0.97, 0.06, 0.7, 'hip', 'red', 'steel', 2.2, 1.0]]),
    # left of it, 20 m off: the cream-yellow house of seven floors, big four-pane windows in white frames, a balcony
    # with a white rail on the sixth, air conditioners on every floor (three on the top one's ledge)
    dict(at=(-9.5, 34.5), f=7, c=(0.96, 0.87, 0.62), fd=10, st='WWWWBW', ac=6, s='paint', ri=[['tank', 0.5, 0.4]]),
    # right of it, 30–36 m off: the narrow box of six floors and its parapet (its top 21–23 m up by the frame), no
    # window on the two sides we see (the east one in shadow, grey; the north one lit, beige), the stair's hut on its
    # north-east corner and the bars of the next floor sticking up; the rest of the plot west of it, low
    dict(poly=[(-28.1, 28.3), (-35.6, 28.6), (-35.6, 34.1), (-28.1, 34.1)], f=6, c=(0.86, 0.8, 0.68), fd=180, st='WWWWWW', s='paint',
         ri=[['hut', 0.62, 0.97, 0.72, 0.99, 'flat', None, 'none'], ['rebar', [[0.03, 0.97], [0.3, 0.97], [0.03, 0.4], [0.97, 0.3], [0.97, 0.03], [0.5, 0.03]]]]),
    dict(poly=[(-35.6, 28.6), (-42.1, 28.9), (-41.8, 36.5), (-35.6, 36.3)], f=3, c='grey', fd=180, s='raw'),
    # in front of the box, on ngõ 3 Vạn Phúc: two houses of three floors under one red hip roof, yellow, a balcony
    dict(at=(-35.0, 26.8), k=4, f=3, c='yellow', fd=85, st='BW'),
    dict(at=(-35.0, 22.9), k=4, f=3, c='yellow', fd=85, st='BB'),
    # behind the terrace, 45 m off: the cream house of five floors, one window and an air conditioner on the face we
    # see, on its roof an open frame of steel under a red pyramid with the tanks under it
    dict(poly=front_box((-31.3, 45.6), 38, 4.4, 9.0), f=5, c='cream', fd=38, st='WWWW', ac=3, s='paint',
         ri=[['pav', 0.06, 0.94, 0.12, 0.88, 'pyr', 'red', 'steel', 2.6, 1.7], ['tank', 0.4, 0.5], ['tank', 0.65, 0.55]]),
    # from the parents' balcony looking down on ngõ 3 Vạn Phúc (MVI_3109 4:22, looking 285°, 22° down): the row of
    # fronts across the lane, 21–23 m off, from the left: yellow, five floors; cream, five floors, big windows in white
    # frames; three floors, a balustrade on the first, a terrace under a red awning; white, three floors, a balcony of
    # plants on the second, a terrace of turned balusters; three floors under a blue awning. Each front's width read
    # off where it meets the next along the lane (x −23.3); the plots as deep as the map's (20 m)
    dict(poly=front_box((-23.3, 14.75), 90, 6.1, 20.0), f=5, c='yellow', fd=90, st='WWWW', ac=3, s='raw', aw=0),
    dict(poly=front_box((-23.3, 9.75), 90, 3.9, 20.0), f=5, c='cream', fd=90, st='WWWW', ac=2, s='raw', aw=0),
    dict(poly=front_box((-23.3, 5.25), 90, 5.1, 20.0), f=3, c=(0.9, 0.85, 0.76), fd=90, st='BW', t=1, s='raw', aw=0,
         ri=[['canopy', 0.04, 0.96, 0.02, 0.4, (0.72, 0.2, 0.17), 2.3]]),
    dict(poly=front_box((-23.3, -0.45), 90, 6.3, 20.0), f=3, c='white', fd=90, st='WB', t=1, ac=1, s='raw', aw=0, ri=[['tank', 0.5, 0.6]]),
    dict(poly=front_box((-23.3, -5.7), 90, 4.2, 20.0), f=3, c=(0.93, 0.9, 0.82), fd=90, st='BW', s='raw', aw=1, awc=(0.25, 0.5, 0.8)),
    # from the stair at the fifth floor (MVI_3109 0:06, looking 321°): where the tower of 2016 stands, the two estate
    # blocks of five floors of before — the west one grey, its panels' joints showing, small hoods over the windows; the
    # east one blue-grey, a cage on most windows and a room of blue panels built out on top
    # (where the frame sees them, not where the 2013 picture seemed to have them: the west one's face 26 m off by its
    # storeys, from past the frame's left edge to behind the opening's left jamb; the east one's west end 6° right of
    # the middle, 32 m off by its cages)
    dict(poly=[(-40.0, -24.0), (-10.0, -24.0), (-10.0, -15.0), (-40.0, -15.0)], k=1, f=5, fh=2.9, c='ktgrey', cg=0.06, ex=0.03),
    dict(poly=[(-7.5, -34.0), (8.5, -34.0), (8.5, -24.0), (-7.5, -24.0)], k=1, f=5, fh=3.2, c='bluegrey', cg=0.55, ex=0.15),
    # and in front of the east one, lower down to the right of the stair's opening: three floors, light blue, rails
    # and cages on the floors over the ground one
    dict(poly=[(-2.5, -24.0), (1.0, -24.0), (1.0, -16.0), (-2.5, -16.0)], k=1, f=3, fh=3.0, c=(0.74, 0.84, 0.92), cg=0.6, ex=0.0),
]

# the line along which the evening sun came into 507's loggia (see "the evening sun reached the loggia" below): the
# loggia (world frame), the sun's bearing and height at 18:05 on 15 June 2013, the sill's height
# the band of the end wall the sun came in at — the loggia and the big room's window, the flat's x 1.35…7.82 on its end
# wall (z 8.6) — in the world frame; the sun's bearing and height then; the sills' height over the ground
SUN_LINE = dict(band=((-8.67, -0.73), (-10.21, 5.55)), bearing=292.5, height=6.5, sill=14.4)

LATER = {   # built after 2012 (or named so): left out; the year is the year it was finished
    727570329: 2014, 727570330: 2014,          # Lotte Center (rising from 2010: drawn as a construction then, see LOTTE)
    840982441: 2018, 840982442: 2018, 840982443: 2018, 840982444: 2018, 1280512699: 2018,   # Vinhomes Metropolis
    840982447: 2018, 840982448: 2018, 840982449: 2018, 1280512693: 2018,                    # Capital Place
    1280512697: 2018,                                                                        # Vinschool Metropolis
    858790610: 2015, 543310525: 2015,                                                        # Green One UN House
}
LATER[698273211] = 2016        # Chung cư Văn phòng Trung ương Đảng (by ngõ 19 Liễu Giai): not in the picture of 13/6/2013

NAMES_LATER = ('Dolce', 'Golden Armor', 'Lancaster', 'Metropolis', 'Capital Place', 'Lotte')
LOTTE = [727570330]                    # the tower: from 2010 a rising shell (era 2)
# ── THE STREETS AS THEY WERE (2002–2012), where the map of 2026 has them otherwise. Read off the archive pictures of
#    20/8/2002 (GeoEye, 1 m) and 13/6/2013 (Pléiades, 0.5 m; Esri Wayback), straightened across the road into a ruler
#    (the kerbs, the medians' edges and the painted centre lines read to about a metre). What changed since, and when:
#    · the flyover Nguyễn Chí Thanh – Kim Mã – Liễu Giai: begun 6/2/2013, opened October 2013 (VOV; VnEconomy) — not there;
#    · Kim Mã between Liễu Giai and Vạn Bảo: today a fenced metro site and a one-lane track (the map calls it residential,
#      footway, construction); then one two-way carriageway of four lanes, 16–23 m kerb to kerb, its centre line from
#      z 437 at the Daewoo crossing to 408 at x −120, a belt of big trees along its north side;
#    · Đào Tấn east of Liễu Giai: today a dual carriageway cut through that belt of trees; then a lane of about 9 m along
#      the belt's north edge (the westbound carriageway's line, moved to where the 2013 picture has the lane);
#    · Liễu Giai: its median narrowed and its carriageways widened in July–October 2021, Kim Mã to Đội Cấn (Nhân Dân,
#      16/7/2021): in 2013 the median was 11–11.5 m kerb to kerb north of Đào Tấn (rulers at z −250 and −100) and about
#      9 m south of it (2002), each carriageway 14–15 m, the walks about 5 m. ──
PAST_DROP = {817461258}                                      # Đào Tấn's eastbound carriageway through the trees
PAST_DROP_NAMES = ('Cầu vượt Nguyễn Chí Thanh',)
KM_PAST = [(-330, 440.0), (-314, 437.0), (-300, 434.5), (-260, 424.5), (-200, 414.0), (-160, 409.5), (-120, 408.0), (-80, 410.5), (-40, 413.5), (6, 417.0), (20, 418.5)]
DT_PAST = [(-266, 324.0), (-216, 335.0), (-203, 338.0), (-141, 350.0), (-132, 352.0), (-90, 360.0), (-59, 368.0), (-21, 394.0)]
PAST_WAYS = {                                                # way: (the line its nodes are moved onto, tag overrides, half width)
    1578710661: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    1578710662: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    1578710664: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    1578710665: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    1578710666: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    951487938: (KM_PAST, dict(highway='secondary', oneway='no', lanes='4'), 9.5),
    37927459: (DT_PAST, dict(highway='tertiary', oneway='no', lanes='2'), 4.5),
}
OPEN_BOXES = [(-372, -290, 376, 458)]   # big crossings with no median through them then (x0, x1, z0, z1): the Daewoo crossing, 2002
PAVE = [((-372, 449), (-300, 436), 12.0), ((-333, 378), (-345, 460), 18.0)]   # its asphalt between the streets' ends (from, to, half width)
PAST_XS = {                                                  # a dual carriageway's cross-section then: median, carriageway, walk (m)
    'Phố Liễu Giai': [(-1e9, 30, (11.5, 14.5, 5.0)), (30, 1e9, (9.0, 14.5, 5.0))],   # (from z, to z, section)
}
WIDTH = {                              # curb to curb where known (metres), by name
    'Phố Vạn Bảo': 6.5, 'Ngõ 34 Phố Vạn Bảo': 3.2, 'Phố Đội Cấn': 10.5, 'Phố Vạn Phúc': 11.0,
}

MAJOR = ('primary', 'primary_link', 'secondary', 'secondary_link', 'tertiary', 'tertiary_link')
CARRIAGE = MAJOR + ('residential', 'unclassified', 'living_street', 'service', 'pedestrian')


def load():
    nodes, ways, rels = {}, {}, {}
    for f in sorted(glob.glob(os.path.join(HERE, 'osm', '*.osm'))):
        r = ET.parse(f).getroot()
        for n in r.iter('node'):
            nodes[int(n.get('id'))] = (float(n.get('lat')), float(n.get('lon')), {t.get('k'): t.get('v') for t in n.iter('tag')})
        for w in r.iter('way'):
            ways[int(w.get('id'))] = ([int(nd.get('ref')) for nd in w.iter('nd')], {t.get('k'): t.get('v') for t in w.iter('tag')})
        for rl in r.iter('relation'):
            rels[int(rl.get('id'))] = ([(m.get('type'), int(m.get('ref')), m.get('role')) for m in rl.iter('member')], {t.get('k'): t.get('v') for t in rl.iter('tag')})
    return nodes, ways, rels


# ── geometry ──
def dist_seg(p, a, b):
    ax, az = a; bx, bz = b; px, pz = p; dx, dz = bx - ax, bz - az; L = dx * dx + dz * dz
    t = 0 if L == 0 else max(0, min(1, ((px - ax) * dx + (pz - az) * dz) / L))
    qx, qz = ax + dx * t, az + dz * t
    return math.hypot(px - qx, pz - qz)

def dist_line(p, pts):
    return min(dist_seg(p, pts[i], pts[i + 1]) for i in range(len(pts) - 1)) if len(pts) > 1 else 1e9

def inside(p, poly):
    x, z = p; c = False; n = len(poly)
    for i in range(n):
        x1, z1 = poly[i]; x2, z2 = poly[(i + 1) % n]
        if (z1 > z) != (z2 > z) and x < (x2 - x1) * (z - z1) / (z2 - z1) + x1: c = not c
    return c

def area(poly):
    return 0.5 * sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))

def ccw(poly):  # counter-clockwise seen from above with x east, z south: the shoelace in (x, z) is then negative
    return poly if area(poly) < 0 else poly[::-1]

def offset(pts, d):
    """the polyline moved d metres to its right (looking along it; x east, z south: right is (−dz, dx))"""
    out = []
    n = len(pts)
    for i in range(n):
        if i == 0: dx, dz = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
        elif i == n - 1: dx, dz = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]
        else:
            ax, az = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]; bx, bz = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
            la, lb = math.hypot(ax, az) or 1, math.hypot(bx, bz) or 1
            dx, dz = ax / la + bx / lb, az / la + bz / lb
        L = math.hypot(dx, dz) or 1; nx, nz = -dz / L, dx / L
        k = 1.0
        if 0 < i < n - 1:
            ax, az = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]; la = math.hypot(ax, az) or 1
            cos = (nx * -az / la + nz * ax / la); k = 1 / max(0.35, cos)
        out.append((pts[i][0] + nx * d * k, pts[i][1] + nz * d * k))
    return out

def densify(pts, step):
    out = [pts[0]]
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return out

def length(pts): return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))

def along(pts, s):
    """the point s metres along the polyline, and the unit direction there"""
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if s <= L or i == len(pts) - 2:
            t = 0 if L == 0 else min(1, s / L)
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), ((b[0] - a[0]) / (L or 1), (b[1] - a[1]) / (L or 1))
        s -= L

def cut(pts, s0, s1):
    """the part of a polyline from s0 to s1 metres along it"""
    out = []; s = 0
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L == 0: continue
        if s + L >= s0 and s <= s1:
            t0 = max(0, (s0 - s) / L); t1 = min(1, (s1 - s) / L)
            p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0); p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
            if not out: out.append(p0)
            out.append(p1)
        s += L
    return out


class Grid:
    """things filed by the 10 m squares their box touches, for 'is anything near here' asked a million times"""
    def __init__(self, cell=10.0): self.c = cell; self.m = {}
    def add(self, box, item):
        x0, z0, x1, z1 = box
        for i in range(int(math.floor(x0 / self.c)), int(math.floor(x1 / self.c)) + 1):
            for j in range(int(math.floor(z0 / self.c)), int(math.floor(z1 / self.c)) + 1): self.m.setdefault((i, j), []).append(item)
    def near(self, x0, z0, x1, z1):
        seen = set(); out = []
        for i in range(int(math.floor(x0 / self.c)), int(math.floor(x1 / self.c)) + 1):
            for j in range(int(math.floor(z0 / self.c)), int(math.floor(z1 / self.c)) + 1):
                for it in self.m.get((i, j), ()):
                    if id(it) not in seen: seen.add(id(it)); out.append(it)
        return out

def bbox(pts, pad=0.0):
    xs = [p[0] for p in pts]; zs = [p[1] for p in pts]
    return (min(xs) - pad, min(zs) - pad, max(xs) + pad, max(zs) + pad)


# ── the streets ──
def floors(R):
    """the floors of a tube house the map does not give: as his photographs and clips of 2010–2014 show the lanes round K4
    and ngõ 294 (3: 12%, 4: 30%, 5: 32%, 6: 18%, 7: 8%)"""
    r = R.random()
    return 3 if r < 0.12 else 4 if r < 0.42 else 5 if r < 0.74 else 6 if r < 0.92 else 7

def classify(t):
    hw = t.get('highway'); name = t.get('name') or ''
    if hw == 'construction' and (name.startswith('Phố') or name.startswith('Đường')):   # torn up for the metro since: a street then
        hw = t.get('construction') if t.get('construction') in MAJOR + ('residential',) else 'tertiary'; t = dict(t, highway=hw)
    if hw in ('footway', 'path', 'cycleway'):
        if t.get('footway') in ('sidewalk', 'crossing') or t.get('area') == 'yes': return None
        return dict(kind=2, hw=0.9, walk=0.0, major=False)
    if hw == 'steps': return dict(kind=3, hw=0.8, walk=0.0, major=False)
    if hw not in CARRIAGE: return None
    if t.get('area') == 'yes' or t.get('service') in ('parking_aisle',) and not name: return None
    lanes = None
    try: lanes = int(t.get('lanes', '').split(';')[0])
    except ValueError: pass
    one = t.get('oneway') in ('yes', '1', '-1')
    if hw in ('primary', 'primary_link', 'secondary', 'secondary_link'):
        w = (lanes or (3 if one else 4)) * 3.4 if not hw.endswith('link') else (lanes or 1) * 3.6 + 1.0
        walk = 5.0 if not hw.endswith('link') else 0.0
        return dict(kind=0, hw=w / 2, walk=walk, major=True, one=one, lanes=lanes or (3 if one else 4))
    if hw in ('tertiary', 'tertiary_link'):
        w = WIDTH.get(name) or max(8.0, (lanes or 2) * 3.6 + 2.5)
        return dict(kind=0, hw=w / 2, walk=3.0, major=True, one=one, lanes=lanes or 2)
    if hw in ('residential', 'unclassified', 'living_street'):
        if name in WIDTH: w = WIDTH[name]
        elif name.startswith('Phố') or name.startswith('Đường'): w = 7.0
        elif name.startswith('Ngõ') or name.startswith('Khu'): w = 4.2
        else: w = 4.5
        walk = 1.4 if (name.startswith('Phố') or name.startswith('Đường')) else 0.0
        return dict(kind=0 if walk else 1, hw=w / 2, walk=walk, major=False, one=one, lanes=lanes or 2)
    if hw in ('service', 'pedestrian'):
        if name in WIDTH: w = WIDTH[name]
        elif name.startswith('Ngõ'): w = 3.6
        elif name.startswith('Ngách'): w = 2.8
        elif name.startswith('Hẻm'): w = 2.2
        elif t.get('service') == 'alley': w = 2.6
        elif t.get('service') == 'driveway': w = 3.0
        else: w = 3.2
        try: w = float((t.get('width') or '').replace('m', '').strip() or w)
        except ValueError: pass
        return dict(kind=1, hw=w / 2, walk=0.0, major=False, one=one, lanes=1)
    return None


def main():
    nodes, ways, rels = load()
    P = {i: xy(la, lo) for i, (la, lo, t) in nodes.items()}
    x0b, x1b, z0b, z1b = BOUNDS
    inb = lambda p: x0b - 60 < p[0] < x1b + 60 and z0b - 60 < p[1] < z1b + 60

    # site boxes from their ways
    site_ways = set(); site_boxes = []; site_blds = {}
    for k, s in SITES.items():
        site_ways.update(s['ways']); site_boxes.extend(s['boxes'])

    # roads (as they were: PAST_WAYS' nodes moved onto their old lines first, so the lanes that meet them follow)
    def onto(p, line):
        best = None
        for i in range(len(line) - 1):
            a, b = line[i], line[i + 1]; dx, dz = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dz * dz or 1
            t_ = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L2)); q = (a[0] + dx * t_, a[1] + dz * t_)
            d = math.hypot(p[0] - q[0], p[1] - q[1])
            if best is None or d < best[0]: best = (d, q)
        return best
    moved = 0
    for wid, (line, tags, hw) in PAST_WAYS.items():
        if wid not in ways: continue
        for n in ways[wid][0]:
            if n in P:
                d, q = onto(P[n], line)
                if d < 30: P[n] = q; moved += 1
    roads = []
    for wid, (nds, t) in ways.items():
        if wid in PAST_DROP or any(k in (t.get('name') or '') for k in PAST_DROP_NAMES): continue
        if wid in PAST_WAYS: t = dict(t, **PAST_WAYS[wid][1])
        c = classify(t)
        if not c: continue
        if wid in PAST_WAYS: c['hw'] = PAST_WAYS[wid][2]
        pts = [P[n] for n in nds if n in P]
        if len(pts) < 2 or not any(inb(p) for p in pts): continue
        # drop points closer than 0.3 m to the one before
        q = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - q[-1][0], p[1] - q[-1][1]) > 0.3: q.append(p)
        if len(q) < 2: continue
        roads.append(dict(id=wid, name=t.get('name') or '', hwy=t.get('highway'), nodes=[n for n in nds if n in P], pts=q, **c))
    # ── a dual carriageway's cross-section as it was (PAST_XS): each carriageway of a pair is put back at its old width
    #    and distance from the pair's middle line, the middle line kept (the map's two centre lines, averaged) ──
    xs_n = 0
    for name, bands in PAST_XS.items():
        ones = [r for r in roads if r['name'] == name and r.get('one') and r['major']]
        orig = {id(r): r['pts'] for r in ones}                          # every pair read from the map's lines, not from moved ones
        for r in ones:
            pts = r['pts']; L = length(pts)
            if L < 8: continue
            mid = along(pts, L / 2)[0]
            band = next((b_ for b_ in bands if b_[0] <= mid[1] < b_[1]), None)
            if not band: continue
            med, cw, walk = band[2]
            pts = orig[id(r)]; mid = along(pts, length(pts) / 2)[0]
            others = [orig[id(o)] for o in ones if o is not r and length(orig[id(o)]) >= 8]
            if not others: continue
            o = min(others, key=lambda o: dist_line(mid, o))
            if not (6 < dist_line(mid, o) < 36): continue                 # a pair (not a slip road at a crossing)
            new_pts = []
            for p in pts:
                d, q = onto(p, o)
                if d < 1: new_pts.append(p); continue
                mx, mz = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2; ux, uz = (p[0] - q[0]) / d, (p[1] - q[1]) / d
                new_pts.append((mx + ux * (med / 2 + cw / 2), mz + uz * (med / 2 + cw / 2)))
            r['pts'] = new_pts; r['hw'] = cw / 2; r['walk'] = walk; xs_n += 1
    for k, (a_, b_, hw_) in enumerate(PAVE):
        roads.append(dict(id=-1 - k, name='', hwy='pave', nodes=[], pts=[a_, b_], kind=0, hw=hw_, walk=0.0, major=False, one=False, lanes=1))
    print('past streets: %d nodes moved onto old lines, %d carriageways put back to their old cross-section' % (moved, xs_n))
    byNode = {}
    for r in roads:
        if r['kind'] <= 1:
            for n in r['nodes']: byNode.setdefault(n, []).append(r)
    # where roads meet: each node shared by two roads or more, and how far its walks keep back from it
    junc = {}
    for n, rs in byNode.items():
        if len(rs) >= 2 or (len(rs) == 1 and rs[0]['nodes'].count(n) > 1):
            junc[n] = max(r['hw'] + r['walk'] for r in rs)

    # dual carriageways: the oneway majors, paired with the nearest opposite one
    ones = [r for r in roads if r['major'] and r.get('one')]
    for r in ones:
        r['med'] = []
        pts = r['pts']; L = length(pts)
        for s in [L * (k + 0.5) / max(1, int(L / 12)) for k in range(max(1, int(L / 12)))]:
            p, d = along(pts, s); best = None
            for o in ones:
                if o is r: continue
                bx = bbox(o['pts'], 50)
                if not (bx[0] < p[0] < bx[2] and bx[1] < p[1] < bx[3]): continue
                dl = dist_line(p, o['pts'])
                if dl < 45:
                    # opposite direction?
                    for i in range(len(o['pts']) - 1):
                        a, b = o['pts'][i], o['pts'][i + 1]
                        if dist_seg(p, a, b) <= dl + 0.01:
                            L2 = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
                            if (d[0] * (b[0] - a[0]) + d[1] * (b[1] - a[1])) / L2 < -0.7: best = dl if best is None else min(best, dl);
                            break
            if best is not None: r['med'].append((s, best))

    # ── buildings ──
    blds = []; bgrid = Grid(10)
    LATER_N = set(LATER); later_polys = []
    for wid, (nds, t) in ways.items():
        if 'building' not in t and 'building:part' not in t: continue
        if 'building:part' in t and wid not in LOTTE: continue
        pts = [P[n] for n in nds if n in P]
        if len(pts) < 4: continue
        if pts[0] == pts[-1]: pts = pts[:-1]
        if not any(inb(p) for p in pts): continue
        name = t.get('name') or ''
        era = 0
        if wid in LOTTE: era = 2
        elif wid in LATER_N or any(k in name for k in NAMES_LATER): later_polys.append(pts); continue
        try:
            if int((t.get('start_date') or '0')[:4]) > 2012: continue
        except ValueError: pass
        if wid in site_ways: continue
        cx = sum(p[0] for p in pts) / len(pts); cz = sum(p[1] for p in pts) / len(pts)
        sk = next((k for k, s in SITES.items() if s.get('draw') != 'city' and any(inside((cx, cz), b) for b in s['boxes'])), None)
        if sk:   # inside a site that builds its own: handed over in sites.json
            site_blds.setdefault(sk, []).append(dict(id=wid, tags={a: b for a, b in t.items() if a in ('building', 'name', 'amenity', 'building:levels', 'height', 'roof:shape')}, pts=[[round(x, 2), round(z, 2)] for x, z in ccw(pts)]))
            continue
        A = abs(area(pts)); bt = t.get('building') or 'yes'
        R = random.Random(wid)
        lv = None
        try: lv = float(t.get('building:levels'))
        except (TypeError, ValueError): pass
        try: hgt = float((t.get('height') or '').replace('m', ''))
        except ValueError: hgt = None
        kind = 0
        if bt in ('apartments', 'residential') and A > 250: kind = 1
        elif bt in ('school', 'kindergarten', 'university'): kind = 5
        elif bt in ('pagoda', 'temple', 'shrine') or t.get('amenity') == 'place_of_worship' or t.get('historic'): kind = 6
        elif bt in ('roof', 'carport'): kind = 7
        elif bt in ('tank', 'shed', 'garage', 'kiosk', 'hut', 'toilets'): kind = 8
        elif bt in ('office', 'commercial', 'hotel', 'government', 'hospital', 'retail') or A > 900: kind = 3
        if lv is None:
            if kind == 7: lv = 1
            elif kind == 8: lv = 1
            elif kind == 6: lv = 1.5
            elif kind == 5: lv = 3
            elif kind == 1: lv = 5
            elif kind == 3: lv = R.choice([4, 5, 6, 7])
            elif A < 20: lv = R.choice([2, 3, 3])
            elif A < 600: lv = floors(R)
            else: lv = R.choice([4, 5, 6])
        if wid in KIND: kind, lv = KIND[wid]
        if lv >= 11 and kind in (0, 1, 3): kind = 2
        if kind == 0 and 120 < A < 420 and lv <= 3 and R.random() < 0.45: kind = 4
        h = hgt if hgt else (lv * 3.3 + (0.8 if kind not in (7, 8) else 0))
        if kind == 7: h = 3.6
        if kind == 8: h = max(2.2, min(h, 3.0))
        poly = ccw(pts)
        b = dict(id=wid, pts=poly, h=h, kind=kind, seed=wid % 9973, era=era, name=name, guess=(t.get('building:levels') is None and not hgt and wid not in KIND))
        blds.append(b); bgrid.add(bbox(poly), b)

    # ── areas ──
    areas = []
    for wid, (nds, t) in ways.items():
        pts = [P[n] for n in nds if n in P]
        if len(pts) < 4 or nds[0] != nds[-1]: continue
        if not any(inb(p) for p in pts): continue
        k = None
        if t.get('leisure') in ('park', 'garden', 'pitch', 'playground') or t.get('landuse') in ('grass', 'recreation_ground', 'village_green') or t.get('natural') in ('wood', 'scrub', 'grassland'): k = 0
        elif t.get('amenity') in ('school', 'kindergarten', 'university', 'college'): k = 2
        elif t.get('natural') == 'water' or t.get('water'): k = 3
        elif t.get('amenity') == 'parking' or t.get('landuse') == 'construction': k = 1
        if k is None: continue
        areas.append(dict(kind=k, pts=ccw(pts[:-1] if pts[0] == pts[-1] else pts), id=wid, name=t.get('name') or ''))
    # where the later towers stand, what was there before (2002, 2013): trees and lawn among paths
    agrid = Grid(20)
    for a in areas: agrid.add(bbox(a['pts']), a)

    # ── the ground pieces ──
    R0 = random.Random(507)
    rib = []; walks = []; meds = []; marks = []; trees = []; poles = []
    rgrid = Grid(10)
    for r in roads:
        rib.append((r['hw'], r['kind'], r['pts']))
        rgrid.add(bbox(r['pts'], r['hw'] + r['walk'] + 0.5), r)
    for r in roads:
        if r['walk'] <= 0: continue
        sides = (1,) if r.get('one') and r['major'] else (1, -1)
        L = length(r['pts'])
        # where the walk stops short: each junction along the road; where the median stops: each road that goes off on
        # the median's side (a crossing, not a lane joining from the walk's side)
        stops = []; mstops = []
        s = 0
        for i, n in enumerate(r['nodes']):
            if i > 0: s += math.hypot(P[n][0] - P[r['nodes'][i - 1]][0], P[n][1] - P[r['nodes'][i - 1]][1])
            if n in junc and len(byNode.get(n, [])) >= 2:
                # the street going on under the same name (the map cuts streets into many ways) is not a crossing
                others = [o for o in byNode[n] if o is not r and not (o['name'] and o['name'] == r['name'] and o.get('one') == r.get('one'))]
                if others: stops.append((s, max(o['hw'] + 0.6 for o in others) + 1.0))
                a_ = P[r['nodes'][max(0, i - 1)]]; b_ = P[r['nodes'][min(len(r['nodes']) - 1, i + 1)]]
                dx, dz = b_[0] - a_[0], b_[1] - a_[1]; dl = math.hypot(dx, dz) or 1; lx, lz = dz / dl, -dx / dl     # r's left
                for o in others:
                    k = o['nodes'].index(n) if n in o['nodes'] else -1
                    for kk in (k - 1, k + 1):
                        if 0 <= kk < len(o['nodes']) and k >= 0:
                            q = P[o['nodes'][kk]]; vx, vz = q[0] - P[n][0], q[1] - P[n][1]; vl = math.hypot(vx, vz) or 1
                            if (vx * lx + vz * lz) / vl > 0.5: mstops.append((s, o['hw'] + 2.5))
        spans = [(0.0, L)]
        for (sj, rj) in stops:
            nxt = []
            for (a, b) in spans:
                if sj + rj <= a or sj - rj >= b: nxt.append((a, b)); continue
                if sj - rj > a: nxt.append((a, sj - rj))
                if sj + rj < b: nxt.append((sj + rj, b))
            spans = nxt
        for side in sides:
            c = r['hw'] + r['walk'] / 2
            line = offset(r['pts'], c * side)
            for (a, b) in spans:
                if b - a < 1.5: continue
                seg = cut(line, a * length(line) / max(1e-6, L), b * length(line) / max(1e-6, L))
                if len(seg) >= 2: walks.append((r['walk'] / 2, seg if side > 0 else seg))
                # street trees, on the big streets, a tree every 9–14 m in the walk, a metre in from the kerb
                if r['major'] and r['walk'] >= 2.5:
                    tl = offset(r['pts'], (r['hw'] + 1.1) * side)
                    s2 = a + R0.uniform(2, 8)
                    while s2 < b - 2:
                        p, d = along(tl, s2 * length(tl) / max(1e-6, L))
                        big = r['hwy'] in ('primary', 'secondary')
                        trees.append((p[0], p[1], R0.uniform(3.2, 4.8) if big else R0.uniform(2.4, 3.6), 0))
                        s2 += R0.uniform(9, 14) if big else R0.uniform(10, 18)
        # the median of a dual carriageway: half of it with each carriageway, on its left
        if r.get('med'):
            gaps = r['med']
            g = sorted(x[1] for x in gaps)[len(gaps) // 2]
            half = (g - 2 * r['hw']) / 2
            if half > 0.4:
                mline = offset(r['pts'], -(r['hw'] + half / 2)); Lr = length(r['pts']); mspans = [(0.0, Lr)]
                for (sj, rj) in mstops:
                    nxt = []
                    for (a, b) in mspans:
                        if sj + rj <= a or sj - rj >= b: nxt.append((a, b)); continue
                        if sj - rj > a: nxt.append((a, sj - rj))
                        if sj + rj < b: nxt.append((sj + rj, b))
                    mspans = nxt
                for (a, b) in mspans:
                    if b - a < 2: continue
                    seg = cut(mline, a * length(mline) / max(1e-6, Lr), b * length(mline) / max(1e-6, Lr))
                    # and none inside a big crossing's box
                    run = []
                    for p in densify(seg, 1.0) + [None]:
                        if p is not None and not any(bx[0] < p[0] < bx[1] and bx[2] < p[1] < bx[3] for bx in OPEN_BOXES): run.append(p); continue
                        if len(run) >= 2 and length(run) >= 2: meds.append((half / 2, run))
                        run = []
                if half > 1.2:
                    ml = offset(r['pts'], -(r['hw'] + half / 2 + 0.05))
                    s2 = R0.uniform(3, 9); Lm = length(ml)
                    while s2 < Lm - 3:
                        p, d = along(ml, s2); trees.append((p[0], p[1], R0.uniform(2.2, 3.2), 1)); s2 += R0.uniform(8, 12)
        # lines on the road
        if r['kind'] == 0 and r['major']:
            lanes = r.get('lanes') or 2
            if r.get('one') and lanes >= 2:
                for k in range(1, lanes):
                    marks.append((0, offset(r['pts'], -r['hw'] + 2 * r['hw'] * k / lanes)))
            elif not r.get('one') and r['hw'] >= 3.5:
                marks.append((0, r['pts']))
    # zebra crossings: OSM's marked crossings on the roads
    for n, (la, lo, t) in nodes.items():
        if t.get('highway') != 'crossing' or t.get('crossing') in ('unmarked', 'no'): continue
        p = P[n]
        if not inb(p): continue
        best = None
        for r in byNode.get(n, []):
            if r['kind'] == 0: best = r
        if not best: continue
        i = best['nodes'].index(n); pts = best['pts']
        a = P[best['nodes'][max(0, i - 1)]]; b = P[best['nodes'][min(len(best['nodes']) - 1, i + 1)]]
        dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1; ux, uz = dx / L, dz / L
        w = best['hw'] - 0.3
        marks.append((2, [(p[0] - uz * w, p[1] + ux * w), (p[0] + uz * w, p[1] - ux * w)]))

    # OSM's own trees
    for n, (la, lo, t) in nodes.items():
        if t.get('natural') == 'tree' and inb(P[n]): trees.append((P[n][0], P[n][1], 3.0, 0))
    # trees in the green areas
    for a in areas:
        if a['kind'] != 0: continue
        bx = bbox(a['pts']); A = abs(area(a['pts'])); n = min(80, int(A / 90))
        for k in range(n):
            p = (R0.uniform(bx[0], bx[2]), R0.uniform(bx[1], bx[3]))
            if inside(p, a['pts']) and not any(dist_line(p, r['pts']) < r['hw'] + r['walk'] + 1 for r in rgrid.near(p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1)):
                trees.append((p[0], p[1], R0.uniform(2.5, 4.5), 0))

    # ── FOOTPRINTS: the houses the map has not drawn, from Microsoft's footprints traced by machine from aerial pictures
    #    (Global ML Building Footprints, 2026-02 release, ODbL; ms/footprints.json, this world's part). Where the map has a
    #    house, the map's is kept. A footprint that is a row of tube houses run together (long, at most 26 m deep) is cut
    #    into houses 3.4–5.6 m wide across its length, as the fronts stand. Heights are not traced: three to seven floors,
    #    flagged as a guess. What stands where a building of after 2012 now stands (LATER) is left out with it. ──
    ms = json.load(open(os.path.join(HERE, 'ms', 'footprints.json')))
    def clip(poly, nx, nz, c):
        out = []
        for k in range(len(poly)):
            a, b = poly[k], poly[(k + 1) % len(poly)]
            da = nx * a[0] + nz * a[1] - c; db = nx * b[0] + nz * b[1] - c
            if da <= 0: out.append(a)
            if (da <= 0) != (db <= 0):
                t = da / (da - db); out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        return out
    def minbox(poly):
        best = None
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]; l = math.hypot(b[0] - a[0], b[1] - a[1])
            if l < 0.5: continue
            ux, uz = (b[0] - a[0]) / l, (b[1] - a[1]) / l
            us = [p[0] * ux + p[1] * uz for p in poly]; vs = [-p[0] * uz + p[1] * ux for p in poly]
            A = (max(us) - min(us)) * (max(vs) - min(vs))
            if best is None or A < best[0]: best = (A, ux, uz, min(us), max(us), min(vs), max(vs))
        return best
    # a traced roof often hangs over a lane (and the lanes here are 2–4 m wide): each piece is cut back to the lane's edge
    # on the side where most of it stands, where the lane runs along it for 1.5 m or more (what is left under 6 m² goes).
    # In front of a school's gate the ground is kept clear (the gate stands at the end of its lane in his photographs).
    gates = [(st['gate']['at'], st['gate']['face'], st['gate']['width']) for st in SITES.values() if st.get('gate')]
    def clear_of_roads(pc):
        for r in rgrid.near(*bbox(pc, 3)):
            if r['hwy'] == 'pave' or r['kind'] > 1: continue
            w = r['hw'] + r['walk'] + 0.15; q = r['pts']
            for k in range(len(q) - 1):
                a, b = q[k], q[k + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1])
                if L < 0.5: continue
                ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, nz = -uz, ux
                ds = [(p[0] - a[0]) * nx + (p[1] - a[1]) * nz for p in pc]; ts = [(p[0] - a[0]) * ux + (p[1] - a[1]) * uz for p in pc]
                if min(L, max(ts)) - max(0.0, min(ts)) < 1.5: continue                      # not alongside this stretch
                if min(ds) >= w or max(ds) <= -w: continue                                   # clear of it
                an = a[0] * nx + a[1] * nz
                sides = [clip(pc, -sd * nx, -sd * nz, -sd * an - w) for sd in (1, -1)]       # what is left on either side
                sides = [q_ for q_ in sides if len(q_) >= 3 and abs(area(q_)) >= 6]
                if not sides: return None
                pc = max(sides, key=lambda q_: abs(area(q_)))
        for (g, fc, gw) in gates:
            ax_, az_ = -fc[1], fc[0]
            loc = [((p[0] - g[0]) * fc[0] + (p[1] - g[1]) * fc[1], (p[0] - g[0]) * ax_ + (p[1] - g[1]) * az_) for p in pc]
            if not any(-1.5 < f_ < 4.0 and abs(s_) < gw / 2 + 1.0 for f_, s_ in loc) and not (min(f_ for f_, s_ in loc) < -1.5 and max(f_ for f_, s_ in loc) > 4.0 and min(s_ for f_, s_ in loc) < gw / 2 + 1 and max(s_ for f_, s_ in loc) > -gw / 2 - 1): continue
            cf = sum(f_ for f_, s_ in loc) / len(loc)
            if cf < 1.25: pc = clip(pc, fc[0], fc[1], fc[0] * g[0] + fc[1] * g[1] - 1.5)          # behind the gate: keep 1.5 m back
            else: pc = clip(pc, -fc[0], -fc[1], -(fc[0] * g[0] + fc[1] * g[1]) - 4.0)          # in front: keep 4 m off
            if len(pc) < 3 or abs(area(pc)) < 6: return None
        return pc
    msn = 0; msskip = 0; mscut = 0; DROPS = []
    for f in ms:
        poly = [tuple(p) for p in f['pts']]
        if len(poly) < 3: continue
        A = abs(area(poly))
        if A < 12: continue
        cx = sum(p[0] for p in poly) / len(poly); cz = sum(p[1] for p in poly) / len(poly)
        if not inb((cx, cz)): continue
        bx = bbox(poly)
        if any(inside((cx, cz), b['pts']) or inside((sum(p[0] for p in b['pts']) / len(b['pts']), sum(p[1] for p in b['pts']) / len(b['pts'])), poly) for b in bgrid.near(*bx)): msskip += 1; continue
        if any(inside((cx, cz), lp) or inside((sum(p[0] for p in lp) / len(lp), sum(p[1] for p in lp) / len(lp)), poly) for lp in later_polys): msskip += 1; continue
        site = next((k for k, st in SITES.items() if any(inside((cx, cz), q) for q in st['boxes'])), None)
        if site and SITES[site].get('draw') != 'city': continue
        mb = minbox(poly)
        if mb is None: continue
        _, ux, uz, u0, u1, v0, v1 = mb
        L, D = u1 - u0, v1 - v0
        if D > L: ux, uz, u0, u1, v0, v1, L, D = -uz, ux, v0, v1, -u1, -u0, D, L
        R = random.Random(int(abs(cx * 7919 + cz * 104729)) % 2147483647)
        pieces = [poly]
        if not site and L > 7.5 and D <= 26 and A < 3000:
            cuts = [u0]; t = u0
            while t < u1 - 6.0: t += R.uniform(3.4, 5.6); cuts.append(min(t, u1))
            if u1 - cuts[-1] > 0.01: cuts[-1] = u1
            pieces = []
            for a_, b_ in zip(cuts, cuts[1:]):
                pc = clip(clip(poly, -ux, -uz, -a_), ux, uz, b_)
                if len(pc) >= 3 and abs(area(pc)) > 6: pieces.append(pc)
        for pc0 in pieces:
            pc = clear_of_roads(pc0)
            if pc is None:
                mscut += 1; DROPS.append((abs(area(pc0)), sum(p[0] for p in pc0) / len(pc0), sum(p[1] for p in pc0) / len(pc0))); continue
            if len(pc) != len(pc0) or any(abs(p[0] - q_[0]) + abs(p[1] - q_[1]) > 1e-6 for p, q_ in zip(pc, pc0)): mscut += 1
            A2 = abs(area(pc)); Rp = random.Random(int(abs(sum(p[0] * 31 + p[1] * 17 for p in pc)) * 10) % 2147483647)
            sty = next((st for q, st in STYLES if all(inside(p, q) for p in pc)), None)
            if site: kind, lv = 5, 3
            elif A2 > 900: kind, lv = 3, Rp.choice([4, 5, 6])
            else:
                kind = 0; lv = Rp.choice(sty['levels']) if sty else Rp.choice([2, 3, 3]) if A2 < 20 else floors(Rp)
                if lv <= 3 and len(pc) == 4 and 60 < A2 < 420 and Rp.random() < (sty['villa'] if sty else 0.12): kind = 4
            b = dict(id=-2, pts=ccw(pc), h=lv * 3.3 + 0.8, kind=kind, seed=Rp.randrange(9973), era=4, name='', guess=True)
            blds.append(b); bgrid.add(bbox(b['pts']), b); msn += 1
    print('footprints:', msn, 'houses from the machine-traced footprints,', msskip, 'footprints left out (the map has them, or built later),', mscut, 'cut back off a lane,', len(DROPS), 'of them standing on one (left out)')
    if os.environ.get('DROPS'): json.dump(DROPS, open('/tmp/drops.json', 'w'))

    # ── FILL: the street fronts the map left empty (off since the machine-traced footprints came in: kept for a
    #    world without them) ──
    def free(poly, own=None, road=None):
        bx = bbox(poly)
        for b in bgrid.near(*bx):
            if b is own: continue
            bb = bbox(b['pts'])
            if bb[2] < bx[0] or bb[0] > bx[2] or bb[3] < bx[1] or bb[1] > bx[3]: continue
            if any(inside(p, b['pts']) for p in poly) or any(inside(p, poly) for p in b['pts']): return False
            cx = sum(p[0] for p in poly) / 4; cz = sum(p[1] for p in poly) / 4
            if inside((cx, cz), b['pts']): return False
        for r in rgrid.near(*bx):
            m = 0.05 if r is road else 0.3
            for p in poly + [((poly[0][0] + poly[2][0]) / 2, (poly[0][1] + poly[2][1]) / 2)]:
                if dist_line(p, r['pts']) < r['hw'] + r['walk'] + m: return False
        for a in agrid.near(*bx):
            if any(inside(p, a['pts']) for p in poly): return False
        if any(any(inside(p, sb) for p in poly) for sb in site_boxes): return False
        return True
    made = 0
    for r in (roads if not os.path.exists(os.path.join(HERE, 'ms', 'footprints.json')) else []):
        if r['kind'] > 1: continue
        front = r['major'] or r['name'].startswith('Phố') or r['name'].startswith('Ngõ') or r['name'].startswith('Ngách') or r['hwy'] == 'residential'
        if not front: continue
        sides = (1,) if r.get('one') and r['major'] else (1, -1)
        R = random.Random(r['id'])
        L = length(r['pts'])
        for side in sides:
            back = r['hw'] + r['walk'] + 0.2
            line = offset(r['pts'], back * side); Ll = length(line)
            s = R.uniform(0.5, 3)
            while s < Ll - 3:
                w = R.uniform(3.4, 5.6) if not r['major'] else R.uniform(4.0, 7.0)
                dpt = R.uniform(9, 16) if r['major'] or r['name'].startswith('Phố') else R.uniform(7, 12)
                p0, d = along(line, s); p1, d1 = along(line, s + w)
                nx, nz = -d[1] * side, d[0] * side
                poly = [p0, p1, (p1[0] + nx * dpt, p1[1] + nz * dpt), (p0[0] + nx * dpt, p0[1] + nz * dpt)]
                if free(poly, road=r):
                    sty = next((st for bx, st in STYLES if all(inside(p, bx) for p in poly)), None)
                    lv = R.choice(sty['levels']) if sty else floors(R) if not r['major'] else R.choice([3, 4, 4, 5, 5, 6, 7])
                    kind = 4 if (lv <= 3 and R.random() < (sty['villa'] if sty else 0.18)) else 0
                    b = dict(id=-1, pts=ccw(poly), h=lv * 3.3 + 0.8, kind=kind, seed=R.randrange(9973), era=1, name='', guess=True)
                    blds.append(b); bgrid.add(bbox(b['pts']), b); made += 1
                    s += w + (R.uniform(0, 0.25) if R.random() < 0.9 else R.uniform(1, 3))
                else:
                    s += 1.0
    print('fill:', made, 'houses made up along the streets')

    # ── the evening sun reached the loggia: at 3:06 of MVI_3109 (June 2013, about 18:05) the sun comes straight in at
    #    507's loggia, on the fifth floor. So nothing in the sun's path then stood above the line from the sun to the
    #    loggia. A house whose height is not known (made up, or the map gives no floors) and that stands in that path is
    #    kept under the line. The sun then: bearing 292.5°, 6.5° up (engine/sun.js); the loggia's sill 14.4 m up. ──
    (ax, az), (bx, bz) = SUN_LINE['band']; ub = math.radians(SUN_LINE['bearing']); ux, uz = math.sin(ub), -math.cos(ub)
    ex, ez = bx - ax, bz - az; det = ex * uz - ez * ux
    def along_sun(x, z):
        # x, z = A + s·(B − A) + t·u: the point is in the sunlit band's path if 0 ≤ s ≤ 1 (a little either side) and t > 0
        px, pz = x - ax, z - az
        s_ = (px * uz - pz * ux) / det; t_ = (ex * pz - ez * px) / det
        return t_ if -0.08 < s_ < 1.08 and t_ > 0.3 else None
    capped = 0
    for b in blds:
        if not b.get('guess'): continue
        best = None; Pb = b['pts']
        for k in range(len(Pb)):
            p, q = Pb[k], Pb[(k + 1) % len(Pb)]; n = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 0.5))
            for m in range(n):
                t_ = along_sun(p[0] + (q[0] - p[0]) * m / n, p[1] + (q[1] - p[1]) * m / n)
                if t_ is not None: best = t_ if best is None else min(best, t_)
        if best is None or best > 160: continue
        # what stands on a house's roof counts too: a parapet, the stair hut and a little tiled roof on it (up to 3.9 m)
        top = SUN_LINE['sill'] + best * math.tan(math.radians(SUN_LINE['height'])) - 0.4 - (3.9 if b['kind'] == 0 else 0.7)
        if b['h'] > top:
            fl = max(1, int((top - 0.8) / 3.3)); b['h'] = fl * 3.3 + 0.8; capped += 1
            if b['kind'] in (1, 2, 3): b['kind'] = 0
    print('sun line:', capped, 'houses of unknown height kept under the evening sun\'s line to the loggia')

    # ── poles: concrete poles along the streets that are not the big ones, wired from each to the next ──
    for r in roads:
        if r['kind'] != 0 and not r['name'].startswith('Ngõ'): continue
        if r['hwy'] in ('primary', 'primary_link', 'pave'): continue
        R = random.Random(r['id'] + 7)
        side = 1 if R.random() < 0.5 else -1
        line = offset(r['pts'], (r['hw'] + (r['walk'] * 0.85 if r['walk'] else 0.25)) * side); Ll = length(line)
        if Ll < 25: continue
        row = []; s = R.uniform(2, 12)
        while s < Ll - 2:
            p, d = along(line, s); row.append(p); s += R.uniform(26, 38)
        if len(row) >= 2: poles.append(row)

    # ── TREES from the aerial picture of 13/6/2013 (trees.py → trees/crowns.json): where each crown was and how wide.
    #    They replace the rows laid out by rule above. A trunk under a crown that hangs over a roadway stands at the
    #    roadway's edge; one that would stand in a house is dropped. The kind: by street where it is written down —
    #    Kim Mã: old xà cừ along the median, bằng lăng beside (Tiền Phong; VTC 2014–2017 on the rows cut for the metro);
    #    Đội Cấn: xà cừ (VnExpress, "những mố cây nguy hiểm"); the Văn Cao–Liễu Giai axis: bằng lăng (VnExpress, "hoa
    #    bằng lăng khoe sắc") — elsewhere, the lanes and yards, the common trees of Hanoi's quarters in turn: sấu, bàng,
    #    bằng lăng, and xà cừ for the widest crowns; in the two school yards phượng and bằng lăng ("bằng lăng được trồng phổ
    #    biến tại nhiều trường học, cùng với hoa phượng đỏ", Báo Mới) — which tree stood where in those yards is not known.
    #    Codes: 0 xà cừ, 1 bằng lăng, 2 sấu, 3 bàng, 4 phượng. ──
    CROWNS = os.path.join(HERE, 'trees', 'crowns.json')
    if os.path.exists(CROWNS):
        STREET_TREES = {'Phố Kim Mã': (0, 1, 4.5), 'Phố Đội Cấn': (0, 0, 0), 'Phố Liễu Giai': (1, 1, 99)}   # (big kind, small kind, radius from which big)
        trees = []; moved = dropped = 0
        for (x, z, rr) in json.load(open(CROWNS)):
            if not inb((x, z)): continue
            best = None
            for r in rgrid.near(x - 14, z - 14, x + 14, z + 14):
                if r['kind'] > 1: continue
                pts = r['pts']
                for k in range(len(pts) - 1):
                    a, b = pts[k], pts[k + 1]; L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 or 1
                    t_ = max(0, min(1, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / L2))
                    px, pz = a[0] + (b[0] - a[0]) * t_, a[1] + (b[1] - a[1]) * t_; d = math.hypot(x - px, z - pz)
                    if best is None or d < best[0]: best = (d, px, pz, r)
            tx, tz = x, z
            if best and best[0] < best[3]['hw'] - 0.2:
                d, px, pz, r = best; nx, nz = (x - px, z - pz) if d > 0.05 else (1.0, 0.0); l = math.hypot(nx, nz) or 1
                tx, tz = px + nx / l * (r['hw'] + 0.7), pz + nz / l * (r['hw'] + 0.7); moved += 1
            if any(inside((tx, tz), b['pts']) for b in bgrid.near(tx - 1, tz - 1, tx + 1, tz + 1)): dropped += 1; continue
            street = best[3]['name'] if best and best[0] < best[3]['hw'] + best[3]['walk'] + 5 else ''
            h = int(abs(x * 13.7 + z * 7.3)) % 20
            school = any(inside((tx, tz), b_) for s_ in SITES.values() if s_.get('gate') for b_ in s_['boxes'])
            if school:                                 # a school yard: phượng and bằng lăng, the trees of every school here
                kind = 4 if rr >= 3.5 and h % 3 != 2 else (1 if h % 2 else 3)
            elif street in STREET_TREES:
                big, small, rb = STREET_TREES[street]; kind = big if rr >= rb else small
            elif rr >= 5.5: kind = 0
            else: kind = [2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 1, 1, 1, 0, 0, 2, 3, 1, 2][h]
            trees.append((tx, tz, rr, kind))
        print('trees from the 2013 picture:', len(trees), '(', moved, 'trunks moved to a roadway\'s edge,', dropped, 'dropped in houses )')

    # ── CLEAR: where his photographs look across the roofs and no tree stands over them, the trees the 2013 picture
    #    gives there go (a crown read where there was none, or one gone by then): from a point, between two bearings
    #    and two distances ──
    ncl = 0
    for cl in CLEAR:
        (ax, az), (b0, b1), (r0, r1) = cl['at'], cl['b'], cl['r']
        keep = []
        for tr in trees:
            dx, dz = tr[0] - ax, tr[1] - az; d = math.hypot(dx, dz); brg = (math.degrees(math.atan2(dx, -dz)) + 360) % 360
            if r0 <= d <= r1 and b0 <= brg <= b1: ncl += 1; continue
            keep.append(tr)
        trees[:] = keep
    print('clear:', ncl, 'trees left out where his photographs show none')

    # ── KNOWN: the houses read off his photographs ──
    nk = 0
    for kn in KNOWN:
        spec = {k: v for k, v in kn.items() if k not in ('at', 'poly', 'k')}
        if 'poly' in kn:
            poly = ccw([tuple(p) for p in kn['poly']]); c = (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))
            gone = [b for b in blds if inside((sum(p[0] for p in b['pts']) / len(b['pts']), sum(p[1] for p in b['pts']) / len(b['pts'])), poly) or inside(c, b['pts'])]
            for b in gone: blds.remove(b)
            kind = kn.get('k', 0)
            b = dict(id=-5, pts=poly, h=kn.get('f', 4) * kn.get('fh', 3.3) + 0.6, kind=kind, seed=int(abs(c[0] * 131 + c[1] * 71)) % 9973, era=5, name='', guess=False, spec=spec)
            blds.append(b); bgrid.add(bbox(poly), b); nk += 1
        else:
            hit = [b for b in blds if inside(kn['at'], b['pts'])]
            for b in hit:
                b['spec'] = spec; b['guess'] = False
                if 'k' in kn: b['kind'] = kn['k']
                if 'f' in kn: b['h'] = kn['f'] * kn.get('fh', 3.3) + 0.6
            nk += len(hit)
            if not hit: print('KNOWN: no house at', kn['at'])
    print('known:', nk, 'houses as his photographs show them')

    # ── into squares ──
    def tile_of(x, z): return (int(math.floor(x / TILE)), int(math.floor(z / TILE)))
    tiles = {}
    def T(k): return tiles.setdefault(k, {'b': [], 'bs': [], 'r': [], 'w': [], 'd': [], 'a': [], 'm': [], 't': [], 'p': []})
    dm = lambda v: int(round(v * 10))
    def loc(k, pts):
        ox, oz = k[0] * TILE, k[1] * TILE
        out = []
        for p in pts: out += [dm(p[0] - ox), dm(p[1] - oz)]
        return out
    def inworld(p): return x0b <= p[0] <= x1b and z0b <= p[1] <= z1b
    for b in blds:
        cx = sum(p[0] for p in b['pts']) / len(b['pts']); cz = sum(p[1] for p in b['pts']) / len(b['pts'])
        if not inworld((cx, cz)): continue
        k = tile_of(cx, cz); T(k)['b'].append([dm(b['h']), b['kind'], b['seed'], b['era']] + loc(k, b['pts'])); T(k)['bs'].append(b.get('spec'))
    def split(pts):
        """a line cut where it crosses from one square to the next (each piece keeps the point it crosses at)"""
        out = []; cur = [pts[0]]; ck = tile_of(*pts[0])
        for i in range(1, len(pts)):
            a, b = pts[i - 1], pts[i]
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 4))
            for j in range(1, n + 1):
                p = (a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n)
                k = tile_of(*p)
                if k != ck:
                    cur.append(p); out.append((ck, cur)); cur = [p]; ck = k
                elif j == n: cur.append(p)
        if len(cur) >= 2: out.append((ck, cur))
        return out
    def simplify(pts):
        out = [pts[0]]
        for i in range(1, len(pts) - 1):
            a, b, c = out[-1], pts[i], pts[i + 1]
            if dist_seg(b, a, c) > 0.04: out.append(b)
        out.append(pts[-1]); return out
    for hw, kind, pts in rib:
        for k, seg in split(pts):
            if not inworld(seg[0]) and not inworld(seg[-1]): continue
            seg = simplify(seg)
            if len(seg) >= 2: T(k)['r'].append([dm(hw), kind] + loc(k, seg))
    for hw, pts in walks:
        for k, seg in split(pts):
            if not inworld(seg[0]) and not inworld(seg[-1]): continue
            seg = simplify(seg)
            if len(seg) >= 2: T(k)['w'].append([dm(hw)] + loc(k, seg))
    for hw, pts in meds:
        for k, seg in split(pts):
            seg = simplify(seg)
            if len(seg) >= 2 and (inworld(seg[0]) or inworld(seg[-1])): T(k)['d'].append([dm(hw)] + loc(k, seg))
    for typ, pts in marks:
        if typ == 2:
            k = tile_of(*pts[0]); T(k)['m'].append([2] + loc(k, pts)); continue
        for k, seg in split(pts):
            seg = simplify(seg)
            if len(seg) >= 2 and inworld(seg[0]): T(k)['m'].append([typ] + loc(k, seg))
    for a in areas:
        cx = sum(p[0] for p in a['pts']) / len(a['pts']); cz = sum(p[1] for p in a['pts']) / len(a['pts'])
        if not inworld((cx, cz)): continue
        k = tile_of(cx, cz); T(k)['a'].append([a['kind']] + loc(k, a['pts']))
    for (x, z, s, kind) in trees:
        if not inworld((x, z)): continue
        # not in a roadway, not in a house
        if any(dist_line((x, z), r['pts']) < r['hw'] + 0.4 for r in rgrid.near(x - 1, z - 1, x + 1, z + 1)): continue
        if any(inside((x, z), b['pts']) for b in bgrid.near(x - 1, z - 1, x + 1, z + 1)): continue
        k = tile_of(x, z); T(k)['t'].append([dm(x - k[0] * TILE), dm(z - k[1] * TILE), dm(s), kind])
    for row in poles:
        k = tile_of(*row[0])
        if inworld(row[0]): T(k)['p'].append(loc(k, row))

    os.makedirs(os.path.join(OUT, 'tiles'), exist_ok=True)
    for f in glob.glob(os.path.join(OUT, 'tiles', '*.json')): os.remove(f)
    total = 0
    for k, v in tiles.items():
        v = {a: b for a, b in v.items() if b and (a != 'bs' or any(x is not None for x in b))}
        s = json.dumps(v, separators=(',', ':'))
        total += len(s)
        open(os.path.join(OUT, 'tiles', '%d_%d.json' % k), 'w').write(s)
    # ── the sites built by hand: their outlines as the map has them (../k4.js, ../schools.js read sites.json) ──
    sites = {}
    for k, s in SITES.items():
        out = []
        for wid in s['ways']:
            if wid not in ways: continue
            nds, t = ways[wid]; pts = [P[n] for n in nds if n in P]
            if pts and pts[0] == pts[-1]: pts = pts[:-1]
            out.append(dict(id=wid, tags={a: b for a, b in t.items() if a in ('building', 'name', 'amenity', 'building:levels', 'religion', 'historic')}, pts=[[round(x, 2), round(z, 2)] for x, z in ccw(pts)]))
        sites[k] = dict(ways=out, inside=site_blds.get(k, []), boxes=[[[round(x, 2), round(z, 2)] for x, z in b] for b in s['boxes']], **{a: s[a] for a in ('gate', 'mouth', 'draw') if a in s})
    json.dump(sites, open(os.path.join(OUT, 'sites.json'), 'w'), separators=(',', ':'), ensure_ascii=False)

    # ── the far skyline: whatever stands 24 m or more, as a box turned to its longest side, drawn where the squares
    #    are not loaded (a stand-in seen from far: the squares draw the real one near) ──
    far = []
    for b in blds:
        if b['h'] < 24 or b['era'] == 1: continue
        pts = b['pts']; best = None
        for i in range(len(pts)):
            a, c = pts[i], pts[(i + 1) % len(pts)]; l = math.hypot(c[0] - a[0], c[1] - a[1])
            if l < 0.5: continue
            ux, uz = (c[0] - a[0]) / l, (c[1] - a[1]) / l
            us = [p[0] * ux + p[1] * uz for p in pts]; vs = [-p[0] * uz + p[1] * ux for p in pts]
            A = (max(us) - min(us)) * (max(vs) - min(vs))
            if best is None or A < best[0]: best = (A, ux, uz, min(us), max(us), min(vs), max(vs))
        A, ux, uz, u0, u1, v0, v1 = best
        cu, cv = (u0 + u1) / 2, (v0 + v1) / 2
        cx, cz = cu * ux - cv * uz, cu * uz + cv * ux
        far.append([round(cx, 1), round(cz, 1), round(u1 - u0, 1), round(v1 - v0, 1), round(math.atan2(uz, ux), 3), round(b['h'], 1), b['kind'], b['era'], tile_of(cx, cz)[0], tile_of(cx, cz)[1]])
    json.dump(far, open(os.path.join(OUT, 'far.json'), 'w'), separators=(',', ':'))

    # ── named points the walker can be taken to (the "Đi tới" list): on the walk of a street, at its nearest to a point
    #    of the life (K4's gate, a school), looking along it ──
    def on_street(names, near, side=1):
        best = None
        for r in roads:
            if r['name'] not in names: continue
            pts = r['pts']
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]; L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 or 1
                t = max(0, min(1, ((near[0] - a[0]) * (b[0] - a[0]) + (near[1] - a[1]) * (b[1] - a[1])) / L2))
                p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); d = math.hypot(p[0] - near[0], p[1] - near[1])
                if best is None or d < best[0]: best = (d, p, a, b, r)
        d, p, a, b, r = best
        l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uz = (b[0] - a[0]) / l, (b[1] - a[1]) / l
        # to the side the point of the life is on, onto the walk (or the lane's edge)
        nx, nz = -uz, ux
        if (near[0] - p[0]) * nx + (near[1] - p[1]) * nz < 0: nx, nz = -nx, -nz
        off = r['hw'] + (r['walk'] / 2 if r['walk'] else -0.6)
        x, z = p[0] + nx * off, p[1] + nz * off
        return [round(x, 2), round(z, 2), round(math.degrees(math.atan2(ux, -uz)) % 360, 1)]
    points = dict(
        ngo34=on_street(['Ngõ 34 Phố Vạn Bảo'], (20.0, -14.0)),
        vanbao=on_street(['Phố Vạn Bảo'], (60.0, -40.0)),
        kimma=on_street(['Phố Kim Mã'], (110.0, 400.0)),
        lieugiai=on_street(['Phố Liễu Giai'], (-200.0, 0.0)),
        doican=on_street(['Phố Đội Cấn'], (-60.0, -330.0)),
        ngo294=on_street(['Ngõ 294 Phố Đội Cấn'], (-340.0, -360.0)),
        ngo210=on_street(['Ngõ 210 Phố Đội Cấn'], (430.0, -10.0)),
    )
    index = dict(frame=dict(lat=LAT_O, lon=LON_O, x='east', z='south', unit='m'), tile=TILE, bounds=BOUNDS, points=points,
                 tiles=sorted([list(k) for k in tiles]), counts=dict(buildings=len(blds), made=made, roads=len(rib), walks=len(walks), trees=len(trees), poles=sum(len(r) for r in poles), far=len(far)))
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), separators=(',', ':'))
    print('tiles:', len(tiles), '·', round(total / 1024), 'kB ·', index['counts'])


if __name__ == '__main__':
    main()
