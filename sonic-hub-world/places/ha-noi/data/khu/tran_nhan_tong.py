"""Phố Trần Nhân Tông before Thống Nhất park, front to front: its ground by years, for thong_nhat.py (which lays it over its own and packs both).

Kerbs, roadways and medians are read out of the street's own file, ../city/drawn/tran-nhan-tong.txt (the lines `lay`, `area`), so that there is one place where they are written down; what is finer, or was
other in other years, is here: the walk along the lake with its beds round the trees, the forecourt of the main gate, the garden strip before the park's fence, the ground before the hotel. How it was
measured, what is guessed: EVIDENCE.md.

A place is (s, q): metres along the street from Lê Duẩn, metres from its line, toward the park plus, toward the lake minus."""
import re
from lay import *
O_, U_, V_ = np.array([3097., 503.]), np.array([.9306, -.366]), np.array([.366, .9306])
at = lambda s, q: tuple(float(v) for v in O_ + U_ * s + V_ * q)
def sq(*c): return ring(*[v for s, q in c for v in at(s, q)])
def box_(s0, q0, s1, q1): return sq((s0, q0), (s1, q0), (s1, q1), (s0, q1))
def oval(s, q, a, b, n=28): return sq(*[(s + a * math.cos(2 * math.pi * k / n), q + b * math.sin(2 * math.pi * k / n)) for k in range(n)])
to = lambda P: np.stack([(np.asarray(P, float) - O_) @ U_, (np.asarray(P, float) - O_) @ V_], -1)                # region's metres → (s, q)
RENEWED, LAKESIDE = 2001.6, 2010.9                                                                               # the old wall gone and the garden laid out (between 30/3/2000 and 5/11/2002); the lake's walk paved anew with its shore (thong_nhat.py: tshore)

# ── what is written down in the street's own file ──
def read():
    road, green, edge = [], [], []
    for line in open(HERE + '../city/drawn/tran-nhan-tong.txt'):
        w = re.split(r'\s#\s', line)[0].split() if not line.startswith('#') else []
        if len(w) < 3 or w[0] not in ('lay', 'area') or w[1] not in ('road', 'green'): continue
        P = [[float(v) for v in q.split(':')] for q in w[2:]]
        if w[0] == 'area': (road if w[1] == 'road' else green).append(sq(*P)); continue
        road.append(sq(*[(s, a) for s, a, _ in P], *[(s, b) for s, _, b in P[::-1]])); edge.append(P)
    return road, green, edge
_road, MEDIANS, _edge = read()
north, south = (lambda s, i=i: next(float(np.interp(s, [p[0] for p in E], [p[i] for p in E])) for E in (_edge if i == 1 else _edge[1:]) if E[0][0] <= s <= E[-1][0]) for i in (1, 2))      # the kerb by the lake, the kerb by the park
JUNCTION = sq((2, -40), (3.4, -35), (7.7, -20.5), (15, -13.6), (17, -10), (17, 27), (14.6, 28.2), (12.6, 30.4), (11.4, 34), (10.4, 42), (4, 42))                   # (where the street begins, in the middle of Lê Duẩn)
ROAD = unary_union([JUNCTION, *[g.buffer(.03) for g in _road]]).difference(unary_union(MEDIANS)).buffer(-.03)

# ── what lies beside the roadway ──
HOTEL = sq((3, -62), (3.4, -35), (7.7, -20.5), (15, -13.6), (22.5, -6.6), (27.5, -3.9), (33, -3.3), (80, -3), (90, -2.8), (90.6, -9), (96, -9), (96, -62))
SHOPS = sq((89.8, -2.8), (110, -2.8), (131, -2.9), (134.6, -3), (134.6, -19.2), (131.2, -19.2), (131.2, -9.2), (89.8, -9.2))
YARD = sq((134.5, -3), (150, -3.3), (170, -3.9), (200, -4.2), (209, -4.6), (215, -5.6), (220, -8.2), (223.6, -12.6), (226, -20), (227.6, -34), (214.4, -34), (214.4, -25), (210, -19.6), (134.5, -19.4))
WALK = sq((254.2, -8.2), (256.5, -7), *[(s, north(s) - .02) for s in np.arange(262, 549, 6.)], (549, -11), (554, -12.3), (560, -14.2), (566, -16.5), (570.5, -19.5), (573.5, -24), (575.5, -30), (571.6, -30), (569, -25.6), (564, -22), (556, -20.4), (540, -19.4), (480, -18.4), (380, -17.8), (340, -17.6), (311, -17), (290, -15.6), (268, -16.2), (262, -19), (250.5, -19), (252.7, -14.5), (252.9, -10.5))
CORNER = sq((597.5, -36), (597.4, -22), (597.6, -15.8), (599.6, -12.8), (603, -11.4), (640, -10.6), (656, -10.8), (656, -17.2), (603, -17.2), (601, -36))
HOUSES = sq((11.4, 34), (12.6, 30.4), (15.4, 27.6), (19, 26.3), (24, 25.9), (58, 25.6), (72, 25.2), (73.6, 26.6), (73.6, 30), (16.4, 30), (15.4, 34))
LANE = sq((72.6, 25.4), (86, 27.6), (86, 33), (84.6, 40), (83.6, 66), (75.4, 66), (74.6, 40), (73.4, 30))
FRONT = sq((85.4, 31.2), (92, 32.2), (108, 32.3), (120, 32.8), (150, 32.9), (200, 33), (206, 33.6), (206, 37.8), (85.4, 37.8))
STALLS = sq((205.8, 33.2), (212, 34.5), (243, 36.3), (262, 36.5), (262, 40), (216, 40), (205.8, 38))
SQUARE = sq((243, 11), (269, 9.6), (334, 5), (331, 41.4), (300, 42), (262, 40), (262, 36.3), (243, 36.3))                # the forecourt of the main gate: asphalt from the roadway to the wall
VERGE = sq((340.5, 14.3), (341.8, 12), (343.5, 10.2), (346.5, 8.2), (350, 7), *[(s, south(s) + .02) for s in np.arange(356, 556, 6.)], (555, 3.2), (559, 5.5), (563, 8.8), (572, 10), (585, 11), (598, 11.5), (640, 11.8), (648, 12.6), (653, 16), (655.5, 22), (655.5, 24), (646, 24), (646, 16.4), (556, 16.4), (553, 9.4), (343.8, 9.4), (342.4, 14.3))
GARDEN = sq((331, 41.4), (333, 36), (335.5, 30), (337.4, 23), (340.4, 14.4), (342.6, 9.4), (553, 9.4), (556, 16.2), (646, 16.2), (656, 23), (656, 37.4), (649, 37.5), (640, 34), (517, 34), (515, 33), (360, 33.4), (345, 34.4), (337, 38), (334, 41.4))
PHO = solid(unary_union([g.buffer(.02) for g in (ROAD, *MEDIANS, HOTEL, SHOPS, YARD, WALK, CORNER, HOUSES, LANE, FRONT, STALLS, VERGE)]), 2)      # (here the city's own things may stand: its lamps, its trees and cars as the street's file has them)
FENCE = [(331.4, 41.2), (334, 39.8), (338, 37), (345, 34.5), (360, 33.5), (515, 33.1), (517, 34.1), (640, 34.1), (649, 37.6)]                      # the park's fence since the garden lies before it
WALL = [(331.4, 41.2), (335.6, 34), (341, 26), (348, 22.6), (360, 22), (552, 21.6), (648, 22.4), (652.4, 26), (651, 37.6)]                          # … and its wall before that
CUT = sq((318, -20), (672, -20), (672, 37.6), (649, 37.6), *[p for p in FENCE[::-1][1:]], (318, 41.2))                                             # what the map calls park and lies before the fence

# ── the beds round the trees of the walk by the lake: where each lies along the street, half its length ──
BEDS = [(266.3, 2.4), (289.3, 2.1), (305.5, 2.4), (322.3, 1.8), (330, 1.6), (338, 2.4), (354, 2.8), (364, 1.7), (371.5, 1.9), (379.6, 1.8), (387, 1.9), (395, 1.9), (401.3, 1.4), (408, 1.4), (413.5, 1.7), (421, 1.6), (428.6, 1.3), (454.6, 1.7), (460.8, 2.2), (468.4, 1.2), (476.6, 1.7), (485, 1.5), (494.6, 1.9), (500.4, 1.3), (509.6, 1.4), (517.6, 1.9), (526.4, 1.6), (533, 1.6), (537.6, 1.6), (543.6, 1.3)]
bed = lambda s, h, d=2.0: sq(*[(v, north(v) + e) for v, e in ((s - h, -.75), (s + h, -.75), (s + h, -.75 - d), (s - h, -.75 - d))])
# … the garden: the ways that cross it, the lawns between them, the beds of flowers in those, as khu/thong-nhat/vuon-hoa.js has them (street pictures of January 2017, laid straight)
ACROSS = [(397.8, 1.6), (448, 2.5), (502, 1.5), (551.4, 3.6)]
PANELS = [(349.6, 396.2), (399.4, 445.5), (450.5, 500.5), (503.5, 547.8)]
OVALS = [(359, 17.1, 8.4, 2.1), (371.9, 17.1, 3.1, 1.9), (385.5, 17.1, 7.5, 2.1), (404.6, 17.1, 2.7, 1.9), (422.3, 17.2, 10.6, 2.1), (442, 17.1, 2.6, 1.9), (457, 17.1, 3.5, 2), (476.6, 17.1, 7.9, 2.1), (495.5, 17.1, 3, 1.9), (514.5, 17.1, 8.4, 2.1), (527.4, 17.1, 2.8, 1.8), (539.2, 17.1, 6.8, 2.1)]
CORNER_ = sq((331, 41.4), (333, 36), (335.5, 30), (337.4, 23), (340.4, 14.4), (342.6, 9.4), (349.4, 9.4), (349.4, 23), (350.6, 34.2), (337, 38))      # where the garden begins, beside the forecourt: all of it paved, before the ticket house and the green cabin

# the crowns of June 2012 between the walk and the water, each with its trunk on the nearest piece of lawn: s, q, sort (stands.py: KIND), height; and what grows thick along the southern shore of the islet
SHORE = [(263.5, -27.6, 1, 11), (282.2, -16.7, 5, 10), (299.8, -15.9, 1, 12), (313.6, -18.8, 1, 12), (331.4, -31.6, 4, 9), (330.2, -19.9, 1, 11), (340.8, -19.7, 0, 13), (352.5, -26, 4, 9), (370.4, -19.5, 1, 12), (380.6, -25.6, 4, 9), (388.4, -19.8, 0, 14), (412, -22.6, 7, 8), (420.6, -23.4, 4, 9), (428.4, -24.2, 1, 11), (456.4, -19.6, 1, 12), (466, -25.5, 4, 9), (474.4, -19.8, 1, 12), (486.4, -25, 7, 8), (495.4, -20.2, 11, 13), (504.8, -20.8, 1, 12), (529.4, -20.1, 1, 12), (539.4, -20.6, 1, 12), (546.8, -31.2, 4, 9), (566, -27, 1, 13)]
ISLET = [(271.6, -46.4, 1, 8), (273.4, -43.2, 8, 3.4), (274.6, -41, 3, 3), (276.4, -39.3, 8, 2.7), (278.3, -38.5, 10, 3.6), (280.4, -38.2, 8, 3), (282.6, -38, 3, 3.3), (284.6, -38.1, 8, 2.6), (286.6, -38.4, 10, 3.9), (288.6, -38.8, 8, 3.1), (290.4, -39.4, 3, 2.8), (292.2, -40, 8, 3.6), (294.2, -40.9, 8, 2.7), (296.2, -41.9, 10, 3.4), (298.2, -42.9, 8, 3.2), (300.2, -44, 3, 3), (302, -45.4, 8, 2.8), (277.2, -42.2, 1, 7.5), (281, -41.4, 5, 8), (285.2, -41.2, 4, 7), (289.4, -42, 1, 8), (293.6, -43.6, 8, 5.4), (297.6, -45.4, 5, 7.6), (278.6, -46, 5, 9), (285.6, -45, 8, 5), (292.4, -47, 1, 9)]
def lay(G, own_park, own_tq, lake_, shore):
    """all of it over what thong_nhat.py laid there: G its Ground, own_tq the block of the lake, lake_ the water, shore(w) the strip so wide along it"""
    old, new = dict(to=RENEWED), dict(frm=RENEWED)
    # the hotel's ground, the walks before the houses
    G.add(HOTEL, 1, 34, 13, net=2); G.add(sq((38, -6.2), (76, -6.2), (76, -3.02), (38, -3.02)), 6, 2, 9, edge=0, net=1); G.add(sq((29.4, -14), (33, -7.6), (39, -6.2), (72, -6.2), (77, -8), (84, -15), (84, -31), (13, -31), (13, -24)), 6, 6, 13, edge=0, net=2)      # (red blocks along the kerb, slabs of granite where one drives up, the bay where cars wait)
    G.add(SHOPS, 1, 14, 13); G.add(YARD, 1, 14, 13); G.add(sq((164.6, -4.1), (169.4, -4.2), (170.4, -19.4), (163.8, -19.4)), 6, 9, 13.2, edge=0, net=2); G.add(CORNER, 1, 14, 13); G.add(HOUSES, 1, 14, 13); G.add(LANE, 2, 20, 2)
    G.add(FRONT, 1, 14, 13); G.add(STALLS, 6, 20, 1, net=2)
    # the walk by the lake: slabs of cement, then blocks; the beds round the trees; lawns between it and the shore, ways through them
    G.add(WALK, 1, 14, 13, to=LAKESIDE).add(WALK, 1, 33, 13, frm=LAKESIDE)
    for s, h in BEDS: G.add(bed(s, .7, 1.4), 5, 17, 13, edge=0, net=0, to=LAKESIDE).add(bed(s, h).buffer(.13, join_style=2), 6, 31, 22, net=0, frm=LAKESIDE).add(bed(s, h), 5, 35, 25, edge=0, net=0, frm=LAKESIDE)
    inner = own_tq.difference(WALK.buffer(.3)).difference(shore(5.2)).difference(lake_.buffer(5.2)); cross = unary_union([box_(s - w, -60, s + w, -15) for s, w in ((318, 1.6), (347, 2), (374.4, 1.2), (404, 1.2), (433.6, 3.4), (449, 1.6), (471, 1.4), (490, 1.6), (511, 1.6), (543.6, 1.8), (557, 1.4))])
    SOUTH = box_(262, -60, 578, -15); G.add(inner.intersection(SOUTH), 6, 33, 13, net=2, frm=LAKESIDE); lawn = unary_union([q.buffer(-.9, join_style=1).buffer(.8, join_style=1) for q in parts(inner.intersection(SOUTH).difference(cross), 9)]); G.add(solid(lawn, 6), 5, 16, 16, net=3, frm=LAKESIDE); G.add(solid(lawn, 6), 5, 16, 13, edge=0, to=LAKESIDE)
    star = sq((505, -30), (513, -29.6), (517.6, -38), (530, -37), (537, -42), (541, -38), (543, -28), (537, -22), (526, -20), (518, -23.6), (508, -27.4)); G.add(star.intersection(own_tq).difference(lake_.buffer(3.6)), 6, 22, 16.5, net=2, frm=LAKESIDE); G.add(box_(523.6, -34.4, 530.6, -28.2), 5, 25, 34, net=0, frm=LAKESIDE)
    # the forecourt: one sheet of asphalt; the garden: trodden earth and thin grass before a wall, since 2001 grey blocks, lawns and ovals of flowers before a fence that one sees through
    G.add(SQUARE, 0, 0, 0)
    strip = unary_union([VERGE, GARDEN]).buffer(.01); G.add(strip, 5, 17, 11, **old); G.add(solid(strip.intersection(unary_union([box_(346, 13, 402, 21), box_(412, 13.5, 470, 20.6), box_(482, 13, 545, 20.4), box_(566, 14, 646, 20)])), 4), 5, 16, 12, edge=0, **old); G.add(strip.intersection(box_(342, 9, 556, 11.8)), 6, 26, 11.5, edge=0, net=2, **old)
    G.add(strip, 5, 17, 13, **new); walks = unary_union([box_(343, 4, 379, 14.2), box_(343, 9.4, 556, 14.2), box_(345, 20.2, 648, 22.5), box_(552, 2, 658, 14.6), CORNER_, sq((640, 11), (658, 11), (658, 26), (650, 26), (646, 20.6), (640, 14.6)), *[box_(s - w, 3, s + w, 21) for s, w in ACROSS], box_(446.4, 20, 450.6, 33.4), *[box_(s - 1.2, 14, s + 1.2, 21) for s in (585, 612)]])
    G.add(strip.intersection(walks), 6, 32, 13, edge=1, net=2, **new)
    keep = unary_union([box_(s - w - .25, 3, s + w + .25, 21) for s, w in ACROSS] + [box_(s - 1.45, 14, s + 1.45, 21) for s in (585, 612)])
    G.add(solid(strip.intersection(box_(379.4, 3, 532.6, 9.2)).difference(keep), 2), 5, 16, 15, **new); G.add(box_(367.2, 8.6, 371, 11.4), 5, 17, 15, **new)
    G.add(solid(strip.intersection(unary_union([box_(a, 14.2, b, 20.1) for a, b in PANELS] + [box_(557.4, 14.9, 644, 20.1)])).difference(box_(583.6, 14, 586.4, 21)).difference(box_(610.6, 14, 613.4, 21)), 2), 5, 16, 16, **new); G.add(solid(GARDEN.intersection(box_(350.8, 22.8, 648, 33)).difference(box_(446, 20, 451, 34)).buffer(-.4).buffer(.4), 4), 5, 16, 15, **new)
    for s, q, a, b in OVALS: G.add(oval(s, q, a, b), 5, 35, 22, net=0, **new)
    # the medians, then the roadway over whatever still reaches into it
    for g, k in zip(MEDIANS, (35, 16, 16, 16, 35, 35)): G.add(g, 3, k, 16, net=0)
    G.add(ROAD, 0, 0, 0)
