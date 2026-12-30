"""python3 thong_nhat.py : Thống Nhất park, Thiền Quang lake and the streets round them, 1998 to 2018 → ../../world/khu/thong-nhat.json

What the ground is after: paths, lakes, islands, the little railway: the open map; which of them were there when, what they were paved with, where trees stand: eleven days of pictures from the
air between 30/3/2000 and 28/7/2017, his own pictures of 2007 to 2014, other people's of 2005 and 2006 (EVIDENCE.md beside this). Pale paving and crowns were read off the picture of
19/6/2012 by eye and by threshold: pale.json, crowns.json."""
import sys, zlib
from lay import *
import tran_nhan_tong as TNT, trong_vuon as TV
U, TQ_, PK = pickle.load(open(SRC + 'blocks.pkl', 'rb'))
rnd = lambda *a: zlib.crc32(repr(a).encode()) % 10000 / 10000
A_ = np.array([.366, .9306]); G_ = np.array([.9306, -.366]); FOUNT = np.array([3460.7, 577.2]); GATE = FOUNT - A_ * 161      # the park's axis from its main gate to the lake, across it, the fountain
ax = lambda s, q, o=FOUNT: tuple(o + A_ * s + G_ * q)                                                                            # a point so far down the axis, so far to its left as one comes in

park = poly(37933849); lake = unary_union([poly(11706972)]).buffer(0); isl = {'hoa-binh': poly(9964863), 'thong-nhat': poly(865855243)}; basin = lake
for g in isl.values(): lake = lake.difference(g)
walkway = U[1]; road = U[0]
# the piece of the city that is the quarter's: the park; west of it the circus, the tennis courts, the hotel that never came; the ground before the main gate; the block of Thiền Quang
WEST = ring(3180, 497, 3262, 472, 3330, 440, 3400, 420, 3400, 470, 3345, 560, 3350, 700, 3274, 729, 3229, 629, 3214, 612, 3196, 566, 3188, 530)
BEFORE = ring(3262, 480, 3300, 452, 3345, 425, 3390, 400, 3432, 384, 3440, 400, 3425, 430, 3380, 450, 3320, 470)
NDC = ring(3688, 470, 3740, 470, 3795, 782, 3750, 790, 3700, 560)                                                                # (the houses of Nguyễn Đình Chiểu stay the city's)
# Thiền Quang: all inside the kerbs of its four streets
tq_lake = max(parts(unary_union([g.buffer(.12) for k in ('16_0', '16_1', '17_0', '17_1', '18_0', '18_1') for t_, _, g in city(k) if t_ == 4])), key=lambda g: g.area)
TQ = max(parts(box(3240, 60, 3650, 420).difference(road.buffer(.05))), key=lambda g: g.area); PAGODAS = ring(3258, 172, 3300, 166, 3330, 196, 3342, 232, 3338, 272, 3322, 283, 3283, 292)
own_tq = solid(TQ.difference(walkway).difference(PAGODAS), 8)
own_park = solid(unary_union([park, WEST.intersection(PK), BEFORE.intersection(PK)]).difference(walkway).difference(NDC.difference(park)), 8).buffer(.06, join_style=2)
# ── Kim Liên and the line along Lê Duẩn ──
# the tunnel's two roadways on the map, each with its closed middle; how deep they lie: four in a hundred down to the mouths, level between them (EVIDENCE.md: 140 m closed, 405 m open)
LN = LineString([*way(37862085), *way(163843395)[1:], *way(709360971)[1:]]); LS = LineString([*way(38095070), *way(37862082)[1:], *way(163843403)[1:]]); PORT = {'n': [LN.project(Point(3652.5, 1449.2)), LN.project(Point(3521.6, 1495.5))], 's': [LS.project(Point(3523.9, 1508.4)), LS.project(Point(3657, 1460.4))]}
def deep(s, a, b, run=204, low=6.3):
    e = 0 if a <= s <= b else (a - s if s < a else s - b); t = max(0, 1 - e / run); t = t * t * (3 - 2 * t) * .45 + t * .55; return low * t + (.35 * math.sin(math.pi * (s - a) / (b - a)) if a < s < b else 0)
def sunk(l, a, b, run=206): return [[round(float(p.x), 2), round(float(p.y), 2), round(deep(s, a, b), 3)] for s in np.arange(max(0, a - run), min(l.length, b + run) + .1, 6.) for p in [l.interpolate(s)]]
HAM = {'n': sunk(LN, *PORT['n']), 's': sunk(LS, *PORT['s'])}
strip = lambda P: LineString([p[:2] for p in P]); core = unary_union([strip(HAM['n']).buffer(4.15, cap_style=2), strip(HAM['s']).buffer(4.15, cap_style=2), Polygon([p[:2] for p in HAM['n']] + [p[:2] for p in (HAM['s'] if np.hypot(*(np.array(HAM['s'][0][:2]) - HAM['n'][-1][:2])) < 60 else HAM['s'][::-1])]).buffer(0)])
SHUT = Polygon([LN.interpolate(PORT['n'][0]).coords[0], LS.interpolate(PORT['s'][1]).coords[0], *[LS.interpolate(s).coords[0] for s in np.linspace(PORT['s'][1], PORT['s'][0], 9)], *[LN.interpolate(s).coords[0] for s in np.linspace(PORT['n'][1], PORT['n'][0], 9)]]).buffer(4.15, join_style=2); TROUGH = solid(core.difference(SHUT), 40)
WIDE = {1: 2.1, 2: 3.75, 3: 5.45, 4: 7.2, 5: 8.9}; others = unary_union([LineString(way(i)).buffer(WIDE.get(int(t.get('lanes', 2)), 3.75), cap_style=2) for i, (n, t) in W.items() if t.get('highway') in ('primary', 'primary_link', 'tertiary') and len(n) > 1 and 'Hầm' not in t.get('name', '') and (lambda p: p[:, 0].max() > 3190 and p[:, 0].min() < 3990 and p[:, 1].max() > 1210 and p[:, 1].min() < 1640)(way(i))])
own_kl = solid(core.buffer(9, join_style=2).difference(others.buffer(.02)).intersection(ring(3312, 1420, 3530, 1455, 3560, 1440, 3640, 1420, 3930, 1240, 3940, 1330, 3700, 1500, 3560, 1530, 3312, 1530)).difference(park.buffer(6)).difference(unary_union([LN.buffer(3.9), LS.buffer(3.9)]).difference(core.buffer(.05))), 60)
# the track: on the map it lies on the kerb itself; here its middle runs 2.9 m beside the roadway
MAIN = LineString([*way(685021625), *way(685021668)[1:], *way(685021658)[1:], *way(391133906)[1:]]); NEXT = [i for i, (n, t) in W.items() if t.get('railway') == 'rail' and len(n) > 1 and i != 391133906 and np.hypot(*(way(i)[0] - way(391133906)[-1])) < .5]; MAIN = LineString([*MAIN.coords, *(c for i in NEXT[:1] for c in way(i)[1:])])
def beside(l, gap=2.9):
    S = np.arange(0, l.length, 5.); out = []
    for s in S:
        p, q = np.array(l.interpolate(s).coords[0]), np.array(l.interpolate(min(l.length, s + 1)).coords[0]); d = (q - p) / (np.linalg.norm(q - p) + 1e-9); w = np.array([-d[1], d[0]]); t = 0.
        if p[1] > 606 and p[1] < 1420: t = next((k for k in np.arange(-3, 9, .25) if road.distance(Point(p + w * k)) >= gap), 9.)
        out.append((p, w, min(t, 9)))
    T = np.array([t for _, _, t in out]); T = np.array([np.median(T[max(0, i - 9):i + 10]) for i in range(len(T))]); T = np.convolve(np.pad(T, 8, mode='edge'), np.ones(17) / 17, 'valid'); return LineString([p + w * t for (p, w, _), t in zip(out, T)])
RAY = beside(MAIN); CROSS = [(2979.4, 405.4, 8.5), (3208.4, 737.9, 4), (3431.7, 1187.5, 8), (3554, 1434.5, 10), (3581, 1488, 25), (3606.7, 1538.4, 9)]; gaps = unary_union([RAY.interpolate(RAY.project(Point(x, z))).buffer(r) for x, z, r in CROSS])
own_ray = solid(RAY.buffer(3.3, cap_style=2).intersection(ring(2985, 415, 3120, 560, 3190, 660, 3600, 1470, 3700, 1700, 3600, 1700, 3480, 1480, 3080, 700, 2960, 430)).difference(road.buffer(.02)), 30)
# between the park's fence and the walks of Lê Duẩn and Đại Cồ Việt the map leaves a strip that is nobody's: walk as well, in the stones of the walk beside it
HOUSED = unary_union([poly(i).buffer(.3) for i, (ns, t) in W.items() if 'building' in t and len(ns) > 3 and ns[0] == ns[-1]])
STRIPS = [q for q in parts(own_park.buffer(9).difference(own_park.buffer(.02)).difference(own_ray).difference(own_kl).difference(walkway).difference(road).difference(HOUSED).intersection(unary_union([ring(3400, 1085, 3440, 1085, 3580, 1380, 3660, 1385, 3660, 1450, 3560, 1450), ring(3870, 1300, 3990, 1236, 3968, 1196, 3860, 1258)]))) if q.area > 12]
WALKS = [(lay, g) for k in ('17_5', '17_6', '17_7', '18_6', '18_7', '19_6') if k in SQ for ty, lay, g in city(k) if ty == 1]
own_strip = unary_union([q.buffer(.04, join_style=2) for q in STRIPS])
# ── Nguyễn Đình Chiểu below Phố Vân Hồ 3 ── to the spring of 2017 the street ended there and the park came up to the walls of the houses (pictures from the air, 2000 to 2016); then a strip of it was taken: bare earth on 28/7/2017, a street with
# pale walks in October 2018. The hand's ring goes a little way in behind the first houses, whose footprints are left out of it
def homes(*ks):
    out = []
    for k in ks:
        t = SQ[k]; P_ = np.array(t['hp'], float).reshape(-1, 2) / 100 + [TS * v for v in map(int, k.split('_'))]; a = 0
        for n in t['hn']: g = Polygon(P_[a:a + n]); a += n; out.append(g if g.is_valid else g.buffer(0))
    return unary_union([g.buffer(.03) for g in out])
CUT, OPEN = 2017.328, 2018.0; HOMES = homes('19_4', '19_5', '19_6', '20_5', '20_6')
NEWBIG = ring(3838, 975.4, 3853.4, 972.4, 3857.5, 985, 3861.5, 1000, 3864.5, 1015, 3869.5, 1030, 3874.5, 1045, 3877, 1052, 3899.5, 1052, 3902, 1060, 3905, 1074, 3915, 1080, 3931, 1097, 3945, 1113.5, 3952, 1122, 3960, 1131, 3968, 1141, 3977, 1150, 3985, 1163, 3993, 1177, 3999, 1188, 4006, 1195, 4011.6, 1203.2, 3997.3, 1211.7, 3984, 1213, 3960, 1180, 3900, 1110, 3860, 1070, 3840, 1010)
own_new = solid(NEWBIG.difference(own_park.buffer(-.02)).difference(HOMES), 6); there = lambda ty: unary_union([g.buffer(.01) for k in ('19_4', '19_5', '19_6', '20_5', '20_6') for q, _, g in city(k) if q == ty]); ALL_ = own_new.buffer(.05); NRD = solid(there(0).intersection(ALL_)); NRW = solid(unary_union([there(1).intersection(ALL_), *[q.buffer(.03) for q in parts(own_new.difference(NRD), 4) if q.distance(own_park) < .3]]).difference(NRD))      # (on the park's side the walk goes up to the fence)
STREET = TNT.PHO.difference(TNT.box_(262, 13, 343, 45)); own = solid(unary_union([own_park, own_tq, own_kl, own_ray, own_strip, own_new.buffer(.02), TNT.PHO, TNT.SQUARE, TNT.GARDEN]).buffer(.02), 20)      # (STREET: Trần Nhân Tông, whose ground is laid here too, though the city's own lamps, trees and cars stand on it)
G = Ground()
for q in STRIPS: G.add(q.buffer(.04, join_style=2), 1, max(WALKS, key=lambda w: q.buffer(.4).intersection(w[1]).area)[0], 13, net=2)
G.add(unary_union([own_park, own_tq, own_new.buffer(.02)]), 5, 17, 10)                                                                                                            # under the trees: earth, leaves, thin grass
G.add(own_ray, 7, 7, 2, net=2); G.add(gaps.intersection(own_ray), 0, 0, 1, net=1)
# Kim Liên: until the summer of 2006 one broad roadway with a strip of green down its middle; then a pit behind fences; since 16 June 2009 the road that dives, planted ground beside it
mid = lambda a, b, w: LineString([((np.array(LN.interpolate(PORT['n'][0] - s).coords[0]) + np.array(LS.interpolate(PORT['s'][1] + s).coords[0])) / 2) for s in np.arange(a, b, 8.)]).buffer(w, cap_style=2)
G.add(own_kl, 0, 0, 0, net=1, to=2006.5).add(solid(mid(12, 205, 1.9).intersection(own_kl)), 3, 16, 16, net=0, to=2006.5); G.add(own_kl, 6, 26, 3, net=0, frm=2006.5, to=2009.45).add(TROUGH.buffer(1).intersection(own_kl), 5, 26, -480, net=0, frm=2006.5, to=2009.45)
G.add(own_kl, 5, 17, 14, net=0, frm=2009.45).add(SHUT.intersection(own_kl), 6, 8, 13, net=2, frm=2009.45).add(TROUGH, 7, 15, -790, edge=0, net=0, frm=2009.45)
# ── the park ──
ids = sorted(i for i, (ns, t) in W.items() if t.get('highway') in ('footway', 'path', 'service', 'pedestrian', 'steps', 'living_street') and len(ns) > 1 and (lambda l: l.intersection(park.buffer(3)).length > .5 * l.length)(LineString(way(i))))
P = lambda *n: [ids[q] for q in n]
pale = [q for p in json.load(open(HERE + 'pale.json')) for q in getattr(Polygon(p).buffer(0).buffer(-1.1).buffer(2.4).buffer(-1.3).simplify(.25), 'geoms', [Polygon(p).buffer(0).buffer(-1.1).buffer(2.4).buffer(-1.3).simplify(.25)]) if q.area > 42]      # (rounded: the picture gives steps)
hall = TNT.box_(434, 38, 462, 78); red = unary_union([TNT.box_(451.4, 85, 479.4, 98.4), TNT.box_(431.4, 89.4, 451.4, 98)]); plaza = ring(3492.5, 688.7, 3521, 679.5, 3533, 713.5, 3504, 724.5); yard = poly(1334256301); field = poly(1333448208); FR = Point(*FOUNT)
hotel = ring(3229, 628, 3288, 600, 3334, 693, 3332, 698, 3272, 727); circus = Point(3235, 543).buffer(26, quad_segs=12)
lawns = [ring(3290, 505, 3318, 498, 3340, 556, 3300, 592, 3288, 560), ring(3305, 600, 3322, 596, 3316, 640, 3300, 640), ring(3560, 430, 3600, 415, 3640, 440, 3625, 462, 3590, 470, 3572, 455), ring(3612, 418, 3655, 430, 3650, 452, 3622, 452), ring(3625, 590, 3655, 585, 3660, 640, 3632, 645), ring(3650, 660, 3690, 650, 3712, 700, 3690, 745, 3662, 720), ring(3530, 335, 3575, 325, 3590, 372, 3552, 372),
         ring(3665, 560, 3690, 560, 3700, 610, 3672, 640), ring(3690, 300, 3718, 300, 3726, 340, 3690, 335), ring(3300, 745, 3355, 722, 3362, 735, 3308, 760)]
# (a lawn runs out into the earth under the trees: no straight line between them)
wild = lambda g, by=.75, step=1.9: unary_union([Polygon([(x + by * math.sin(z * 1.31 + 2.1 * math.sin(x * .43)), z + by * math.sin(x * 1.17 + 2.3 * math.sin(z * .39))) for x, z in shapely.segmentize(q.simplify(.4), step).exterior.coords]).buffer(0) for q in parts(g)])
TV.early(G, own_park, own_new, lake, wild)
for g in lawns: G.add(wild(g).intersection(own_park), 5, 16, 10, to=TV.WORKS)
G.add(hotel, 5, 16, 5, to=2008.4).add(hotel, 5, 26, -350, net=0, frm=2008.4, to=2010.4).add(hotel, 5, 17, -350, net=0, frm=2010.4)      # (grass on the piles of 1995; the pit of 2008; what grew in it)
G.add(unary_union([ring(3229, 628, 3236, 625, 3279, 716, 3334, 693, 3342, 704, 3274, 729), ring(3282, 602, 3290, 599, 3340, 690, 3332, 698)]).difference(hotel), 6, 8, 2, frm=2009.4)
G.add(WEST.intersection(PK).difference(park).difference(hotel.buffer(9)).difference(ring(3262, 484, 3316, 470, 3345, 560, 3300, 600, 3284, 560)), 6, 8, 3)                      # (the circus's yard)
G.add(TNT.box_(154.6, 47.2, 190.8, 82), 6, 27, 6); G.add(TNT.box_(155, 84, 190, 128), 5, 16, 6, frm=2016.5).add(TNT.box_(155, 84, 190, 128), 6, 26, 4, frm=2015.5, to=2016.5)      # (the club's courts; behind them a pitch for football: bare earth on 12/2/2016, green on 8/12/2016)
# the old roads of the park: asphalt, a kerb of stone to the grass
A5 = path(P(5, 21, 12, 64), 5.2); A4 = path(P(15, 16, 17, 18, 20, 24, 77, 87, 63, 118, 23, 22, 37, 115, 116, 132, 19), 4.4); LANES = MultiLineString([[ax(a, q), ax(b, q)] for q in (-7.1, 7.1) for a, b in ((-136, -20), (20, 107))]); AX = path(LANES, 5.0, smooth=.4)
old = unary_union([A5, A4, AX, path(P(89, 90, 88), 4.6), path(P(0, 3), 9), path(P(10), 6), FR.buffer(25, quad_segs=16), ring(*ax(-160, -21), *ax(-160, 21), *ax(-148, 13), *ax(-134, 9.6), *ax(-134, -9.6), *ax(-148, -13)), ring(*ax(-70, -8), *ax(-70, 8), *ax(-64, 8), *ax(-64, -8)), ring(*ax(66, -8), *ax(66, 8), *ax(72, 8), *ax(72, -8)), ring(*ax(-9, -30), *ax(-9, 30), *ax(9, 30), *ax(9, -30)).intersection(FR.buffer(28))]).buffer(1.2).buffer(-1.2)
G.add(old.intersection(own_park).difference(lake), 0, 20, 0); KEPT = unary_union([AX.intersection(ring(*ax(-165, -30), *ax(-165, 30), *ax(0, 30), *ax(0, -30))), FR.buffer(26, quad_segs=16), ring(*ax(-161, -22), *ax(-161, 22), *ax(-130, 13), *ax(-130, -13)), ring(3588, 440, 3760, 440, 3760, 500, 3620, 545, 3588, 545)])      # (what stayed asphalt: the axis from the gate to the fountain, the road to the gate of Nguyễn Đình Chiểu: his picture of 1/7/2012)
NEWROAD = solid(old.intersection(own_park).difference(lake).difference(KEPT), 4); G.add(NEWROAD, 0, 36, 0, frm=TV.WORKS)      # concrete: his pictures of 22/4/2012
G.add(FR.buffer(23.5, quad_segs=16), 0, 20, 0, to=2008.5).add(FR.buffer(24.5, quad_segs=16), 6, 28, 0, net=2, frm=2008.5)
G.add(FR.buffer(12.6, quad_segs=16).difference(FR.buffer(9.0)), 6, 6, 1, net=2)
bed = lambda s0, s1, h: ring(*ax(s0, -h), *ax(s0, h), *ax(s1, h), *ax(s1, -h))
BEDS = [bed(-134, -70, 4.6), bed(-64, -27, 4.6), bed(27, 66, 4.6), bed(72, 105, 4.6)]                                                  # (in the photograph of 3/7/2005: a wall of pink stone, lawn on it, a carpet of flowers down the middle, clipped cones along both sides)
for g in BEDS: G.add(g, 5, 16, 30, net=0); G.add(g.buffer(-2.7, join_style=2), 5, 25, 44, net=0)
G.add(plaza, 6, 21, 3, to=2008.3).add(plaza, 6, 6, 3, frm=2008.3)
G.add(yard, 6, 8, 2)
G.add(hall.buffer(1), 6, 8, 12); G.add(red.buffer(.8), 6, 2, 14, frm=2001); G.add(unary_union([TNT.box_(444, 33, 452, 38), TNT.box_(450, 98, 482, 104.4)]).buffer(.4), 6, 8, 12, frm=2001)
# a playground between winding kerbs west of the hall, there from the winter of 2010 on (from the air: 9/2/2010, 19/6/2012, 3/11/2013)
PLAYG = unary_union([TNT.sq((419.6, 45.6), (425.6, 42.6), (431.4, 46), (431.4, 60.4), (424, 61.6), (419.2, 57)), *[LineString([TNT.at(*c) for c in l]).buffer(1.15) for l in ([(386, 49.6), (394, 45), (403.6, 42.4), (411, 45.6), (419.8, 50.6)], [(398, 48.4), (404.6, 46.6), (411, 50.4), (413.4, 55), (408, 60.4), (399.4, 61.4), (394.6, 57)], [(413.4, 55), (419.6, 55.4)], [(408, 60.4), (409.6, 66.4), (414.6, 69.6), (420, 66.6), (421, 60.4)], [(408.6, 63.8), (400, 64.8), (394.4, 68.4), (392, 74.6)])]]).buffer(.5).buffer(-.5)
G.add(solid(PLAYG, 3), 6, 18, 6, frm=2010.3)
# what was laid in 2010 to 2012: pale paving in winding walks and little squares, a brick yard by the pergola
new = unary_union([path(P(8, 95, 96, 97, 98, 102, 104, 105, 106, 107, 91, 92, 93, 94), 2.4), path(P(9, 81, 82, 83, 84, 85, 86, 78, 114, 120, 121, 125, 112, 123, 124, 113, 34, 35, 36, 33, 31, 57, 58, 59, 60, 61, 55, 56, 38, 41, 43, 44, 46, 65, 66, 67, 68, 72, 73, 74, 75, 76, 131, 48, 49, 50, 51), 2.0), *[q for q in pale if not q.intersects(FR.buffer(30)) and not q.intersects(hall.buffer(3)) and q.intersection(red.buffer(2)).area < .3 * q.area]])
new = solid(new.intersection(own_park).difference(old.buffer(-.2)).difference(field).difference(yard).difference(plaza).difference(lake.buffer(3)).difference(hall.buffer(1)).difference(red.buffer(1)), 3); G.add(TV.rest(new), 6, 18, 6, frm=2010.8)
pool = Point(3500, 471); G.add(pool.buffer(17), 6, 19, 6); G.add(pool.buffer(8.6), 9, 6, 6, net=0)
G.add(path(P(28, 122, 29), 5).intersection(own_park), 6, 19, 6)
# the strip toward the houses: lawn between the trees, pale walks since 2011, the walks of the two streets carried on across its ends; from the spring of 2017 bare earth, from 2018 the street
for g in (ring(3870, 1053.5, 3898, 1053.5, 3903, 1075, 3913, 1084, 3921, 1093, 3897, 1078, 3880, 1064), ring(3846, 978, 3852, 976, 3857.5, 999, 3860, 1012, 3868, 1032, 3871, 1044, 3862, 1040, 3853, 1008), ring(3962, 1160, 3976, 1164, 3990, 1187, 3984, 1192, 3970, 1176)): G.add(wild(g).intersection(own_new.buffer(-.6)), 5, 16, 10)
trail = lambda p, w: LineString(p).buffer(w / 2, quad_segs=4, join_style=1); own_east = unary_union([own_park, own_new])
G.add(unary_union([trail([(3839, 971), (3846, 984), (3853, 995), (3859.5, 1006)], 3.2), trail([(3864, 1050), (3869, 1060), (3872, 1076)], 2.6), trail([(3852, 1082), (3868, 1077.5), (3882, 1081), (3897, 1091)], 3), trail([(3921, 1096), (3930, 1108), (3938, 1118), (3949, 1130)], 3.2)]).intersection(own_east).difference(old.intersection(own_park).buffer(-.2)), 6, 18, 6, frm=2010.8, to=CUT)
near_ = lambda x, z: max((w for k in ('19_4', '19_5', '19_6', '20_5', '20_6') for ty, *w in city(k) if ty == 1), key=lambda w: Point(x, z).buffer(4).intersection(w[1]).area)[0]
G.add(ring(3838, 972, 3853.4, 969, 3854.4, 973.6, 3839, 977.4).intersection(own_new), 1, near_(3852, 965), 13, to=OPEN); G.add(ring(3984, 1208.2, 4007, 1196.2, 4013, 1203.5, 3997.3, 1212.6, 3984, 1213.6).intersection(own_new), 1, near_(3985, 1213), 13, to=OPEN)
G.add(unary_union([NRD, NRW]).buffer(.4).intersection(own_new).difference(unary_union([ring(3838, 972, 3853.4, 969, 3854.4, 973.6, 3839, 977.4), ring(3984, 1208.2, 4007, 1196.2, 4013, 1203.5, 3997.3, 1212.6, 3984, 1213.6)])), 6, 26, 2, net=0, frm=CUT, to=OPEN)
G.add(NRD, 0, 0, 0, net=1, frm=OPEN); G.add(NRW, 1, 22, 13, net=2, frm=OPEN)
TV.lay(G, own_park, own_new.difference(unary_union([NRD, NRW])), old, lake, new)
# islands
TV.island(G, path(P(71, 72), 3), solid(ring(3513, 1092, 3527, 1087, 3543, 1115, 3527, 1119).buffer(3.5).buffer(-1.5).difference(Point(3511, 1083).buffer(9)))); G.add(Point(3511, 1083).buffer(9), 6, 12, 5); G.add(Point(3511, 1083).buffer(3.4), 5, 25, 30, net=0)
G.add(ring(3409, 866, 3436, 865, 3441, 884, 3428, 892, 3414, 889), 6, 28, 5); G.add(path(P(39, 40, 42), 2.4), 6, 12, 5)
# the little railway: its bed of stones all round the lake, bricks beside it before the gate of Đại Cồ Việt
rail = [LineString(way(i)) for i in (1080880669, 1080880680)]; R_ = MultiLineString(rail)
east = ring(3640, 640, 3990, 1130, 3990, 1420, 3820, 1420, 3700, 900, 3600, 700); G.add(R_.buffer(3.6).difference(R_.buffer(1.1)).intersection(ring(3860, 1200, 3990, 1130, 3990, 1420, 3820, 1420)).intersection(own_park).difference(lake.buffer(1.5)), 6, 19, 5)
G.add(ring(3893, 1240, 3925, 1236, 3934, 1262, 3912, 1290, 3890, 1296, 3880, 1270).intersection(own_park).difference(lake.buffer(1.5)), 6, 19, 5)      # (the yard by the boats)
G.add(R_.buffer(1.15).intersection(own_park).difference(lake), 7, 7, 6)
# the lake and its edge: until 2009 rough stone, a strip of red bricks here and there; the winter of 2009 and 2010 the lake lay dry; from 2010 a broad pale walk all round it
shore = lambda w: solid(lake.buffer(w, quad_segs=3).difference(lake).intersection(own_park), 1); NORTH = ring(3380, 690, 3560, 660, 3680, 660, 3700, 760, 3560, 720, 3480, 760, 3390, 770)
G.add(shore(2.6).intersection(unary_union([NORTH, east])), 6, 19, 8, to=2009.8); G.add(shore(1.0), 6, 6, 10, to=2009.8)
G.add(shore(4.6), 6, 37, 8, frm=2009.8)
lk = solid(lake.intersection(own_park)); G.add(lk, 4, 4, -75, to=2009.8).add(lk, 5, 26, -260, net=0, frm=2009.8, to=2010.5).add(lk, 4, 4, -75, edge=0, frm=2010.5)
# ── Thiền Quang ──
tshore = lambda w: solid(tq_lake.buffer(w, quad_segs=3).difference(tq_lake).intersection(own_tq), 1); ISLET = Polygon(tq_lake.interiors[0])
G.add(own_tq, 5, 17, 13)
G.add(tshore(3.2).difference(ISLET.buffer(1)), 6, 14, 13, to=2010.9); G.add(tshore(4.2).difference(ISLET.buffer(1)), 6, 22, 13, frm=2010.9); G.add(ISLET, 6, 28, 13); G.add(ISLET.difference(ISLET.buffer(-2)), 5, 16, 13)
G.add(tq_lake.intersection(own_tq.buffer(2)), 4, 4, -75)
TNT.lay(G, own_park, own_tq, tq_lake, tshore)
MOMENTS = [(1998, 1998.5), (TNT.RENEWED, 2002.5), (2003, 2004.4), (2006.5, 2007.4), (2008.4, 2008.46), (2008.5, 2008.8), (2009.4, 2009.44), (2009.45, 2009.6), (2009.8, 2010.1), (2010.5, 2010.6), (2010.9, 2011.5), (2013, 2013.45), (CUT, CUT + .1), (OPEN, OPEN + .1)]
def stone(h, l):
    """the stone at a step: a broad coping and a wall down into a lake, a kerb along a road, a low wall of pink stone round the beds of the axis"""
    if l[2] <= -700: return None
    if l[0] == 4 or l[2] <= -200: return (29, 0, 60, 31) if h[1] == 37 else (22, 4, 50, 31) if h[1] == 22 else (30, 6, 42, 29)
    if h[2] >= 30: return (28, 3, 24, 28) if h[1] == 16 else None
    return (9, 1, 14, 9) if h[2] - l[2] >= 7 else None
# the street of 2018: its middle, and points along it so far to the right of the way as one goes down it (left: less than nothing), each with the way it runs
MIDDLE = linemerge(lines([i for i, (n, t) in W.items() if t.get('name') == 'Phố Nguyễn Đình Chiểu' and len(n) > 1])); MIDDLE = max((g for g in getattr(MIDDLE, 'geoms', [MIDDLE])), key=lambda g: g.intersection(own_new).length).intersection(own_new); MIDDLE = max(getattr(MIDDLE, 'geoms', [MIDDLE]), key=lambda g: g.length); MIDDLE = MIDDLE if MIDDLE.coords[0][1] < MIDDLE.coords[-1][1] else LineString(MIDDLE.coords[::-1]); MIDDLE = LineString(np.round(np.array(shapely.segmentize(MIDDLE, 3).coords), 3))
def along_(off, step, s0=4., s1=6.):
    out = []
    for s in np.arange(s0, MIDDLE.length - s1, step): p, q = (np.array(MIDDLE.interpolate(v).coords[0]) for v in (max(0, s - 1.5), min(MIDDLE.length, s + 1.5))); d = (q - p) / np.linalg.norm(q - p); c = np.array(MIDDLE.interpolate(s).coords[0]) + np.array([-d[1], d[0]]) * off; out.append((round(float(c[0]), 2), round(float(c[1]), 2), d))
    return out
kerb = lambda side: next(o for o in np.arange(2.5, 9, .1) if np.mean([NRD.buffer(.02).contains(Point(x, z)) for x, z, _ in along_(o * side, 9)]) < .5)
KW, KE = kerb(1), -kerb(-1); STREET_TREES = [(x, z) for x, z, d in along_(KE - 1.3, 8.4, 9) if NRW.buffer(-.55).contains(Point(x, z))]
# ── what grows there ──
ASHORE = {(3306.0, 190.0): (3308.2, 193.3), (3489.0, 1096.0): (3491.1, 1093.9), (3619.2, 1577.1): (3622.0, 1574.3), (3630.1, 1597.3): (3627.5, 1598.8), (3649.7, 1638.9): (3653.6, 1636.7), (3660.1, 1659.4): (3663.6, 1655.9), (3670.4, 1680.0): (3674.0, 1675.8), (3700.7, 1742.0): (3703.7, 1742.0), (3710.7, 1762.7): None, (3720.9, 1783.3): (3726.9, 1783.3),
          (3360.8, 347.6): (3362.0, 348.1), (3353.2, 348.8): (3352.4, 350.6), (3284.0, 215.0): (3285.5, 213.5), (3287.0, 233.0): (3288.8, 233.8), (3303.2, 588.8): (3302.7, 589.3), (3328.6, 597.2): (3327.3, 597.7), (3293.6, 573.6): (3294.1, 574.1), (3283.3, 555.1): (3281.6, 555.1), (3293.3, 593.6): (3293.1, 594.2), (3486.8, 422.4): (3486.0, 423.2), (3526.0, 413.6): (3525.4, 413.8),
          (3624.2, 689.6): (3622.1, 691.0), (3187.4, 713.0): (3186.7, 711.2), (3430.0, 802.0): (3430, 801.3), (3427.6, 834.8): (3429.5, 835.6), (3425.6, 1083.6): (3426, 1083.2), (3455.1, 1247.8): (3456.5, 1247.2), (3465.2, 1268.5): (3466.5, 1268.5), (3476.2, 1288.7): (3476, 1288.1), (3507.8, 1349.9): (3508.4, 1349.9), (3527.4, 1391.5): (3529.3, 1391.1), (3671.2, 408.8): (3671.7, 407.7), (3632.0, 629.2): (3630, 629.6), (3716.4, 650.0): (3715.2, 650.5), (3719.2, 663.6): (3718, 663.8), (3715.2, 632.8): (3714.6, 631.9), (3713.2, 637.6): (3712.5, 637.7), (3627.8, 1431.5): (3626, 1431.5), (3815.2, 1304.1): (3815.6, 1303.8)}      # (trees whose trunks came to stand in the water, on a roadway or in a house in some year, and where they stand instead: places/ha-noi/checks-ground.mjs finds them)
def trees():
    """rows [x, z, sort, height, throw, from, to]: the crowns of June 2012, their trunks off the paths; the sorts by how broad a crown is and where it stands (stands.py: KIND)"""
    S, _ = G.at(2013.45); green = unary_union([g for g, ty, lay, y, e, n in S if ty == 5 and lay in (16, 17) and 0 < y < 30]).buffer(-.7).difference(R_.buffer(1.8)); shut = unary_union([TNT.box_(571, 14, 588.5, 28.6), hall.buffer(2), red.buffer(2.5), PLAYG.buffer(.6), circus.buffer(3), poly(1081656865).buffer(2), hotel, Point(3511, 1083).buffer(12), STREET, TV.STAGED.buffer(3), *[TNT.oval(s, q, a + .8, b + .8) for s, q, a, b in TNT.OVALS]]); from shapely.prepared import prep; ok = prep(green); near = lake.buffer(9); tnear = tq_lake.buffer(8); gone_ = unary_union([NRD, NRW]).buffer(.9)
    out, grid = [], {}
    def add(x, z, kind, h, frm=0, to=9999, gap=3.4):
        c = (int(x // 6), int(z // 6))
        if any((x - a) ** 2 + (z - b) ** 2 < gap * gap for u in (-1, 0, 1) for v in (-1, 0, 1) for a, b in grid.get((c[0] + u, c[1] + v), [])): return
        grid.setdefault(c, []).append((x, z)); out.append([round(float(x), 1), round(float(z), 1), kind, round(h, 1), round(rnd(x, z), 2), frm, to])
    # the rows along the axis: tall dark trees on both sides, hedged walks between
    for s0, s1 in ((-128, -32), (32, 108)):
        for q in (-12.6, 12.6, -19.6, 19.6):
            for s in np.arange(s0, s1, 8.4): x, z = ax(s + rnd(s, q) * 1.2, q + rnd(q, s) * .8); ok.contains(Point(x, z)) and add(x, z, 0 if abs(q) < 15 else 1, (20 if abs(q) < 15 else 16) + 4 * rnd(x), gap=4)
    for a, b, k, h in ((295.0, 50.6, 0, 20), (297.8, 58.4, 0, 22), (298.2, 66.8, 0, 21), (290.2, 47.4, 1, 15), (288.6, 56.6, 1, 17), (327.6, 50.8, 0, 20), (324.9, 58.6, 0, 22), (331, 53.6, 1, 16), (330.2, 61.2, 1, 17), (336.8, 46.8, 1, 15)): add(*TNT.at(a, b), k, h)      # (either side of the funnel behind the main gate)
    TV.trees(add)
    for x, z, r in sorted(json.load(open(HERE + 'crowns.json')), key=lambda c: -c[2]):
        p = Point(x, z)
        if not own.contains(p) or shut.contains(p): continue
        if not ok.contains(p):
            q = shapely.ops.nearest_points(green, p)[0]
            if q.distance(p) > 2.6: continue
            x, z = q.x, q.y; p = q
        u = rnd(x, z, 1); wet = near.contains(p) or tnear.contains(p); tq = own_tq.contains(p)
        kind = (0 if u < .5 else 1 if u < .8 else 11 if u < .86 else 4) if r > 6.2 else (1 if u < .4 else 0 if u < .6 else 4 if u < .75 else 10 if u < .88 else 5) if r > 4.9 else (1 if u < .3 else 2 if u < .5 else 5 if u < .65 else 10 if u < .8 else 3) if r > 3.8 else (3 if u < .4 else 2 if u < .6 else 9 if u < .72 else 8)
        if wet and u > .55: kind = 4 if u < .72 else 7 if u < .86 else 8
        if tq: kind = [1, 5, 4, 7, 2][int(u * 5)] if not wet else [7, 4, 8, 7, 1][int(u * 5)]
        lo, hi = {0: (15, 20), 1: (11, 16), 2: (7, 11), 3: (5, 7.5), 4: (7, 10), 5: (10, 14), 7: (6, 9), 8: (6, 9), 9: (9, 13), 10: (7, 11), 11: (13, 18)}[kind]; add(x, z, kind, lo + (hi - lo) * min(1, max(0, (r - 3) / 4.2)) * .7 + (hi - lo) * .3 * rnd(z, x), to=CUT if gone_.contains(Point(x, z)) else 9999)
    # before the main gate: crowns over the bus stand, their trunks at the wall, off the asphalt; the broad tree at the garden's corner
    for a, b, k, h in ((247.4, 40.8, 1, 13), (252.8, 40.8, 10, 11), (259.4, 40.8, 1, 12), (266.4, 41.0, 1, 12.5), (274.8, 41.5, 1, 13.5), (283.2, 42.0, 0, 16), (346.6, 23.6, 1, 14.5), (344.6, 35.9, 1, 13), (352.6, 25.4, 5, 12), (363.4, 26.4, 1, 13)): add(*TNT.at(a, b), k, h, gap=2.2)
    for a, b, k, h in TNT.SHORE + TNT.ISLET: add(*TNT.at(a, b), k, h, gap=1.5)
    # the pagodas' ground and the ministry's corner across from the islet: crowns over the roofs, royal palms behind the fence
    for x, z in [(3286, 181), (3296, 180), (3306, 190), (3319, 200), (3328, 212), (3334, 226), (3336, 243), (3332, 254), (3324, 272), (3312, 275), (3300, 280), (3289, 279), (3284, 215), (3301, 215), (3287, 233), (3290, 268), (3283, 199)]: u = rnd(x, z); add(x, z, [1, 5, 10, 0][int(u * 4)], 9 + 6 * u)
    for x, z, k, h in [(3288, 358, 9, 13), (3290.5, 366, 9, 14), (3292.5, 380, 9, 13), (3293, 389, 2, 9), (3281, 351, 1, 14), (3283, 330, 1, 15), (3281, 316, 1, 16), (3279, 303, 5, 14), (3277, 408, 1, 13), (3267, 412, 9, 12)]: add(x, z, k, h)
    # young trees beside the road that dives and on the strip between its two roadways; crowns behind the track
    for l, k, o in ((LS, 's', 7.6), (LN, 'n', 0)):
        for s in np.arange(PORT['s'][1] + 22, PORT['s'][1] + 205, 9.) if k == 's' else []: p, q = np.array(l.interpolate(s).coords[0]), np.array(l.interpolate(s + 1).coords[0]); d = q - p; n = np.array([-d[1], d[0]]); c = p + n * o; own_kl.contains(Point(c)) and not TROUGH.buffer(.8).contains(Point(c)) and add(c[0], c[1], [1, 10, 2][int(rnd(s) * 3)], 4.5 + 1.5 * rnd(s, 3), 2009.6)
    for s in np.arange(330, RAY.length - 260, 23.):
        p, q = np.array(RAY.interpolate(s).coords[0]), np.array(RAY.interpolate(s + 1).coords[0]); n = np.array([-(q - p)[1], (q - p)[0]]); c = p + n * (4.6 + rnd(s)); rnd(s, 5) < .6 and not gaps.buffer(4).contains(Point(c)) and add(c[0], c[1], [1, 5, 10, 4][int(rnd(s, 6) * 4)], 5 + 5 * rnd(s, 7))
    for x, z in STREET_TREES: out.append([x, z, 2, round(5.2 + .9 * rnd(x, z), 1), round(rnd(z, x), 2), OPEN, 9999])                                                                  # (young almond trees between their props)
    # palms: on the island of Thống Nhất, by the square on the shore
    for x, z in [(3500, 1067), (3522, 1069), (3527, 1089), (3520, 1103), (3500, 1100), (3492, 1084), (3540, 1118), (3532, 1128), (3489, 1096), (3486, 695), (3489, 712), (3541, 690), (3545, 706), (3486, 727)]: add(x, z, 9, 10 + 3 * rnd(x), gap=2.4)
    return [[*to, *r[2:]] for r in out for to in [ASHORE.get((r[0], r[1]), r[:2])] if to]
# ── what stands there in rows ──
GATE0 = FOUNT - A_ * 160 - G_ * 1.3; DCV = np.array([3976.2, 1217.8]); face = lambda dx, dz: round(float(math.atan2(-dx, dz)), 3)
def rows():
    """[thing, x, over the street, z, angle, size, tone, from, to]: lamps, benches, bins, clipped cones: khu/thong-nhat/vat.js says what each is"""
    out = []; S, _ = G.at(2013.45); hard = unary_union([g for g, ty, lay, y, e, n in S if ty in (0, 6) and own_park.intersects(g)]); lawn = unary_union([g for g, ty, lay, y, e, n in S if ty == 5 and y < 20]); taken = []
    def put(kind, x, z, a=0., y=.1, size=1., tone=0, frm=0, to=9999, gap=1.6):
        if any((x - u) ** 2 + (z - v) ** 2 < gap * gap for u, v in taken): return False
        taken.append((x, z)); out.append([kind, round(float(x), 2), y, round(float(z), 2), a, size, tone, frm, to]); return True
    # the axis: cones and round bushes on the beds, lamps along both walks
    for s0, s1 in ((-134, -70), (-64, -27), (27, 66), (72, 105)):
        n = int((s1 - s0 - 4) // 5.2)
        for i in range(n + 1):
            for q in (-3.6, 3.6): x, z = ax(s0 + 2.4 + i * (s1 - s0 - 4.8) / n, q); put('tung', x, z, rnd(x) * 6, .3, 1.0 + .25 * rnd(z)) if 0 < i < n else put('bui', x, z, 0, .3, 1.05)
        for s in np.arange(s0 + 4, s1, 16):
            for q in (-10.6, 10.6): x, z = ax(s, q); put('den', x, z, 0, .1)
    # lamps and benches along the park's old roads
    def along(g, step, off, f, start=6.):
        for l in (g.geoms if hasattr(g, 'geoms') else [g]):
            s, side = start, 1
            while s < l.length - 3:
                p, q = l.interpolate(s), l.interpolate(min(l.length, s + .5)); d = np.array([q.x - p.x, q.y - p.y]); d /= np.linalg.norm(d) + 1e-9; n = np.array([-d[1], d[0]]) * side; f(np.array([p.x, p.y]) + n * off, -n, s); s += step; side = -side
    roads = linemerge(lines(P(5, 21, 12, 64, 15, 16, 17, 18, 20, 24, 77, 87, 63, 118, 23, 22, 37, 116, 132, 19, 90)))
    along(roads, 24, 3.3, lambda p, n, s: lawn.contains(Point(p)) and put('den5' if p[0] > 3640 and p[1] > 560 else 'den', *p, 0, .1)); along(roads, 31, 3.6, lambda p, n, s: lawn.buffer(-.3).contains(Point(p)) and put('ghe', *p, face(*n), .1), 15); along(roads, 88, 3.4, lambda p, n, s: lawn.contains(Point(p)) and put('thung', *p, face(*n), .1), 40)
    # benches that look at the lake; lamps by the water since 2010
    for g, dw in ((lake, 2.1),):
        for r in [g.exterior, *g.interiors] if g.geom_type == 'Polygon' else [q for k in g.geoms for q in [k.exterior, *k.interiors]]:
            l = LineString(r.coords); s = 7.
            while s < l.length:
                p, q = l.interpolate(s), l.interpolate((s + .5) % l.length); d = np.array([q.x - p.x, q.y - p.y]); d /= np.linalg.norm(d) + 1e-9; n = np.array([-d[1], d[0]]); n = n if not g.contains(Point(p.x + n[0] * .5, p.y + n[1] * .5)) else -n; u = np.array([p.x, p.y]) + n * 3.7
                if own_park.contains(Point(u)) and not hard.buffer(-.1).contains(Point(np.array([p.x, p.y]) + n * 7.5)): (put('ghe', *u, face(*-n), .08, to=2009.8), put('gheden', p.x + n[0] * 1.02, p.y + n[1] * 1.02, face(*-n), .08, frm=2010.5)); v = np.array([p.x, p.y]) + d * 6 + n * 4.2; own_park.contains(Point(v)) and not lake.contains(Point(v)) and put('den', *v, 0, .08, frm=2010.5)
                s += 17.5
    # the garden of 2011: white benches, low lamps
    along(linemerge(lines(P(8, 95, 96, 97, 98, 105, 106, 91, 92, 93, 94, 9, 82, 83, 84, 85, 78, 120, 113, 34, 57, 58, 59, 60))), 15, 1.9, lambda p, n, s: lawn.contains(Point(p)) and put('coc', *p, 0, .1, frm=2011)); along(linemerge(lines(P(8, 97, 105, 92, 94, 9, 83, 113, 34, 59))), 26, 2.2, lambda p, n, s: lawn.contains(Point(p)) and put('ghetrang', *p, face(*n), .1, frm=2011), 9)
    TV.rows(put, face)
    # along Trần Nhân Tông before the fence: lamps with five globes, benches without a back, bins; the bush by the ticket house
    for a, b in ((362.5, 20.45), (392, 20.45), (421.4, 20.45), (450.4, 19.4), (477.5, 20.45), (502.9, 19.2), (533.4, 20.45), (563, 20.45), (604, 20.45), (640, 20.45)): put('den5', *TNT.at(a, b), 0, .13, frm=TNT.RENEWED)
    for a in (355.5, 368, 383.4, 405, 414.6, 430, 441, 459, 470.6, 489, 511, 521.4, 537, 595, 622): put('bang', *TNT.at(a, 22.95), face(*-A_), .13, frm=TNT.RENEWED)
    for a, b in ((396, 13.6), (451.4, 13.5), (503.6, 18.5), (547.2, 13.6)): put('thung', *TNT.at(a, b), face(*-A_), .13, frm=TNT.RENEWED)
    put('bui', *TNT.at(327.6, 39.4), 0, 0, 2.7); put('bui', *TNT.at(330.4, 38.9), 1., 0, 2.2)
    # round the fountain
    for k in range(12): a = k * math.pi / 6 + .26; x, z = FOUNT + np.array([math.cos(a), math.sin(a)]) * 20.5; put('ghe', x, z, face(-math.cos(a), -math.sin(a)), 0) if k % 3 else put('den', x, z, 0, 0)
    # the street of 2018: posts with chains between them on both kerbs, tall lamps on the park's side, props about the young trees
    for o in (KW + .35, KE - .35):
        for x, z, d in along_(o, 2.3, 7, 9): NRW.contains(Point(x, z)) and out.append(['xich', x, .13, z, round(float(math.atan2(d[1], d[0])), 3), 1., 0, OPEN, 9999])
    for x, z, d in along_(KW + .9, 28.5, 12): NRW.contains(Point(x, z)) and out.append(['dencao', x, .13, z, face(d[1], -d[0]), 1., 0, OPEN, 9999])
    for x, z in STREET_TREES: out.append(['chong', x, .13, z, round(6 * rnd(x), 2), 1., 0, OPEN, 9999])
    # Thiền Quang: lamps with round globes, benches of cement that look at the water, bins
    l = LineString(tq_lake.exterior.coords); s = 5.; k = 0
    while s < l.length:
        p, q = l.interpolate(s), l.interpolate((s + .5) % l.length); d = np.array([q.x - p.x, q.y - p.y]); d /= np.linalg.norm(d) + 1e-9; n = np.array([-d[1], d[0]]); n = n if not tq_lake.contains(Point(p.x + n[0] * .5, p.y + n[1] * .5)) else -n; u = np.array([p.x, p.y]) + n * 4.6
        if own_tq.contains(Point(u)): put('cau' if k % 3 == 0 else 'ghe', *u, face(*-n), .13) if k % 9 != 4 else put('thung', *u, face(*-n), .13)
        s += 8.6; k += 1
    return out
def folk(RW):
    """[who or what, x, z, the way it looks, over the street, when (1 morning, 2 late afternoon, 4 evening), from, to, more]: street.js knows them all"""
    out = []; me = lambda dx, dz: round(float(math.atan2(dx, -dz)), 3); add = lambda *a, w=7, frm=0, to=9999, **q: out.append([*a, w, frm, to, *([q] if q else [])]); who = ['s_phone', 's_old', 's_back', 's_tea', 's_eat']
    # on the benches: one in three taken, more by the water; they sit as the bench looks
    for kind, x, y, z, a, *_ , frm, to in RW:
        if kind not in ('ghe', 'ghetrang') or rnd(x, z, 5) > .36: continue
        d = np.array([-math.sin(a), math.cos(a)]); u = np.array([math.cos(a), math.sin(a)]); w = [7, 3, 6, 1, 2, 3][int(rnd(z, x) * 6)]; two = rnd(x, z, 7) < .4
        for q in ((-.36, .34) if two else (rnd(x) * .8 - .4,)): p = np.array([x, z]) + u * q - d * .02; add(who[int(rnd(p[0]) * 3)], round(float(p[0]), 2), round(float(p[1]), 2), me(*d), round(y + .15, 2), w=w, frm=frm, to=to)
    # those who come at dawn to move together: before the fountain, on the square by the lake
    for o, u, v, n, m in ((ax(15.5, -8), -A_, G_, 3, 7), ((3508, 712), np.array([-.32, -.947]), np.array([.947, -.32]), 4, 6), ((3622, 404), np.array([.3, -.95]), np.array([.95, .3]), 4, 8)):
        for i in range(n):
            for j in range(m):
                p = np.array(o) - u * (i * 1.9) + v * (j * 1.7 + .5 * (i % 2)); add(['t_arms', 't_hip', 't_arms', 't_call'][int(rnd(p[0]) * 4)], round(float(p[0]), 2), round(float(p[1]), 2), me(*(u + v * (rnd(p[1]) - .5) * .15)), .04, w=1)
    # tea under a parasol: at the gates, by the boats, at the corner of the two lakes
    for x, z, dx, dz in ((*TNT.at(329.6, 31.8), -.5, -.85), (*TNT.at(562, 23.4), -.3, -.95), (*TNT.at(565.4, 23.9), .1, -1), (*TNT.at(478.6, 23.6), -.2, -1), (*TNT.at(372.6, 24.2), -.3, -.95), (3738, 459, .9, .2), (3899, 1236, -.8, -.6), (3560, 604, -.2, -.98), (3473.2, 1131, .4, .9), (3627, 657, -.9, .4)):
        d = np.array([dx, dz]) / math.hypot(dx, dz); u = np.array([d[1], -d[0]]); p = lambda a, b: [round(float(v), 2) for v in np.array([x, z]) + u * a + d * b]; add('tea', *p(0, 0), me(*d), .02, w=3); add('parasol', *p(.1, -.35), 0, .02, w=3); add('s_seller', *p(0, -.62), me(*d), .02, w=3); add('stool', *p(0, -.62), 0, .02, w=3)
        for a, b in ((-.8, .7), (0.05, .95), (.85, .65)): q = p(a, b); add('stool', *q, 0, .02, w=3); rnd(q[0]) < .75 and add(who[int(rnd(q[1]) * 5)], *q, me(-a, -b), .02, w=3)
    TV.folk(add, me)
    # with a rod at the water, two by two; a bicycle with balloons and sweets at each gate
    l = LineString(max(parts(lake), key=lambda g: g.area).exterior.coords)
    for s in (60, 64, 300, 540, 545, 900, 1180, 1186, 1500, 1820, 1825, 2100):
        p, q = l.interpolate(s % l.length), l.interpolate((s + .5) % l.length); d = np.array([q.x - p.x, q.y - p.y]); d /= np.linalg.norm(d) + 1e-9; n = np.array([-d[1], d[0]]); n = n if lake.contains(Point(p.x + n[0], p.y + n[1])) else -n; e = np.array([p.x, p.y]) - n * .75; own_park.contains(Point(e)) and (add('s_back', round(float(e[0]), 2), round(float(e[1]), 2), me(*n), .1, w=3), add('stool', round(float(e[0]), 2), round(float(e[1]), 2), 0, .1, w=3))
    for x, z, a in ((3922, 1259, .8), (3459, 1129, 1.2), (3745, 465, .2)): add('bike', x, z, a, 0, w=3); add('t_wait', round(x + .9 * math.cos(a), 2), round(z + .9 * math.sin(a), 2), round(a + 2, 2), 0, w=3)
    return out
def before():
    """who and what is before the main gate → folk: sellers under their sunshades and who stops by them, small groups that wait or talk; and the rows [car or not, x, z, the way it looks, when, from, to]: motorbikes nose
    to the wall, cars along it and with their backs to the garden's edge (street pictures of 26/9/2014, 1/2017, 10/2018, 6/2019; how many there were earlier: guessed after the city's traffic of the year)"""
    F, S = [], []; put = lambda what, a, b, way, y=0, w=7, frm=0, to=9999: F.append([what, *[round(v, 2) for v in TNT.at(a, b)], round(way, 3), y, w, frm, to]); look = lambda da, db: math.atan2(*[float(v) for v in (G_ * da + A_ * db) * np.array([1, -1])]); stand = ['t_wait', 't_call', 't_hip', 't_wait', 't_arms']
    for a, b, t, k in ((300.8, 36.9, 3.0, 1), (305.6, 38.6, 3.3, 2), (313.6, 38.4, 2.95, 3), (317.9, 37.2, 3.25, 4), (322.6, 35.6, 2.7, 5)):      # (khu/thong-nhat/truoc-cong.js: VENDORS)
        c, d = math.cos(t), math.sin(t); P = lambda u, v: (a + u * c - v * d, b + u * d + v * c); frm = 0 if k % 2 else 2002.3; put('s_seller', *P(-.7, -1.0), look(-d, c), 0, 3, frm); put('stool', *P(-.7, -1.0), 0, 0, 3, frm); put(stand[k % 5], *P(-.25, 1.15), look(d, -c), 0, 3, frm)
        if k != 3: put(stand[(k + 2) % 5], *P(.45, 1.25), look(d - .3, -c), 0, 3, frm)
    for i, (a, b, n) in enumerate(((295.5, 33.6, 2), (308.6, 33.4, 3), (314.4, 30.4, 2), (321.6, 30.6, 3), (289.4, 36.4, 2), (302.6, 29.4, 2), (327.4, 33.2, 2), (338.2, 27.4, 3), (344.6, 17.2, 2), (310.8, 44.6, 2), (305.6, 49.6, 3))):
        for j in range(n): t = j / n * 6.283 + 6 * rnd(i, 81); r = .48 + .1 * n; put(stand[int(rnd(i, j, 82) * 5)], a + r * math.cos(t), b + r * math.sin(t), look(-math.cos(t) + .5 * (rnd(i, j) - .5), -math.sin(t)), 0, [7, 3, 6, 7, 2][i % 5])
    for a, b, t in ((292.6, 31.4, .5), (326.4, 27.2, 2.4)): put('bike', a, b, look(math.cos(t), math.sin(t)), 0, 3); put('t_wait', a + .9, b + .3, look(-1, .2), 0, 3)
    row = lambda a0, b0, a1, b1, step, way, share, car, k, frm=0, to=9999: [S.append([car, *[round(v, 2) for v in TNT.at(a0 + (a1 - a0) * u, b0 + (b1 - b0) * u + .16 * (rnd(u, k) - .5))], round(float(math.atan2(*[float(v) for v in (G_ * way[0] + A_ * way[1])[::-1]]) + (.05 if car else .14) * (rnd(k, u) - .5)), 3), 7, frm, to]) for u in np.arange(.5 * step, math.hypot(a1 - a0, b1 - b0), step) / math.hypot(a1 - a0, b1 - b0) if rnd(u, k, 9) < share]
    row(269.4, 39.6, 296, 41.0, .76, (0, 1), .8, 0, 1, 0, 2016); row(323.4, 40.8, 326, 40.6, .76, (0, 1), .8, 0, 2); row(235, 38.6, 241.8, 38.6, .8, (0, 1), .8, 0, 3); row(336, 12.4, 341.2, 11.2, .95, (-.3, -1), .7, 0, 4)
    row(271, 38.2, 285, 38.9, 2.75, (0, -1), .5, 1, 5, 2008, 2016); row(271, 38.2, 297, 39.4, 2.62, (0, -1), .92, 1, 6, 2016); row(338.6, 15.4, 331.8, 33.6, 2.9, (-.95, -.32), .3, 1, 7, 2004, 2011); row(338.6, 15.4, 331.8, 33.6, 2.8, (-.95, -.32), .85, 1, 8, 2011)
    row(549.4, 16.4, 562.6, 16.9, .74, (0, -1), .85, 0, 9, 2004); row(353, 21.2, 357, 21.2, 1.3, (.9, .3), .6, 0, 10, 2004); row(469, 21.2, 474, 21.2, 1.5, (.9, .3), .6, 0, 11, 2004)
    return F, S
def walks():
    """the lines people stroll along: either side of the park's roads, the walk round Thiền Quang"""
    out = []
    road = linemerge(lines(P(5, 21, 12, 64, 15, 16, 17, 18, 24, 77, 87, 63, 118, 23, 37, 116, 90))); L = [shapely.offset_curve(q, s) for q in (road.geoms if hasattr(road, 'geoms') else [road]) for s in (1.3, -1.3)] + [LineString([ax(a, q), ax(b, q)]) for q in (-7.6, 7.6) for a, b in ((-140, -24), (24, 104))] + [LineString(tq_lake.buffer(2.3).exterior.coords)] + [LineString([TNT.at(*c) for c in l]) for l in ([(346, 11.8), (440, 11.6), (549, 11.8), (640, 13.2)], [(640, 21.4), (560, 21.3), (352, 21.3)], [(343.6, 11.4), (341.4, 20), (335, 31.4), (320, 36.2), (313.1, 40.2), (313.1, 46), (316.4, 58), (318.6, 78)], [(303.6, 80), (304.6, 58), (306.9, 46), (306.9, 40.2), (297.6, 35.4), (271, 34.2), (243, 33.6)], [(309, 47), (309, 39.6), (309.6, 30)], [(448.6, 6), (448.6, 34), (449.2, 44)], [(262, -13.4), (300, -12), (430, -12.6), (548, -14.6)])] + [LineString([TV.SAN.at(*c) for c in l]) for l in ([(-60, 8), (-14, 8.6), (13, 9.6), (51, 12.4)], [(-13, 16), (6, 12), (13, 8)])] + [LineString([TV.GIAN.at(*c) for c in l]) for l in ([(-8.5, -8), (-8.5, 6), (-4, 13), (12, 13)],)] + [LineString([(3627, 384), (3612, 367)]), LineString([(3646, 366), (3650, 400)]), LineString([(3628, 398), (3601, 390), (3589, 377)])]
    for g in L:
        for l in ln(g): out.append([round(v, 1) for v in np.array(LineString(np.array(l).reshape(-1, 2)).simplify(.25).coords).ravel().tolist()])
    return out
# buildings one knows the place by: their outlines on the map (khu/nha.js says in what manner each is)
NHA = {'cungtn': 865855240, 'bca': 1230813927, 'ttbca': 849263204, 'bca8': 849263203, 'nikko': 849263196, 'prime': 1252877639, 'handico': 593629810, 'kimdong': 869209661, 'tienphong': 1252904120, 'gelex': 839886261, 'hdi': 839886262, 'tqb': 839899594, 'cdc': 840583719, 'hq': 840583720, 'hoalu': 218403396}
nha = lambda: {k: [round(float(v), 2) for c in np.array(poly(i).simplify(.25).exterior.coords)[:-1] for v in c] for k, i in NHA.items() if i in W}
lots = lambda: {k: [round(float(v), 1) for c in np.array(poly(i).buffer(5, join_style=2).simplify(1.5).exterior.coords)[:-1] for v in c] for k, i in NHA.items() if i in W}
ln = lambda g: [[round(float(v), 2) for c in np.array(q.coords) for v in c] for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'LineString' and q.length > 1.2]
def apron(w=1.9):
    """the slope of cement round the lake and its islands: along every edge pairs of corners, the one on the walk's stone, the other so far out in the water"""
    out = []
    for g in parts(lake.intersection(own_park.buffer(1)), 50):
        for r in (g.exterior, *g.interiors):
            c = np.array(LineString(r.coords).simplify(.35).coords)[:-1]
            if len(c) < 4: continue
            d = np.roll(c, -1, 0) - c; d /= np.linalg.norm(d, axis=1)[:, None]; e = np.roll(d, 1, 0); n0, n1 = (np.stack([-q[:, 1], q[:, 0]], 1) for q in (e, d)); s = 1 if g.contains(Point(c[0] + (n1[0] + n0[0]) * .05 / max(.3, np.linalg.norm(n1[0] + n0[0])))) else -1; m = n0 + n1; m /= np.maximum(np.linalg.norm(m, axis=1), .2)[:, None]; k = 1 / np.maximum((m * n1).sum(1), .5); o = c + m * (s * w * k)[:, None]; out.append([s, *[round(float(v), 2) for a, b in zip(c, o) for v in (*a, *b)]])
    return out
def seams(step=4.6):
    """the joints across the park's roads of concrete"""
    out = []
    for ids_, w in ((P(5, 21, 12, 64), 5.2), (P(15, 16, 17, 18, 20, 24, 77, 87, 63, 118, 23, 22, 37, 115, 116, 132, 19), 4.4), (P(89, 90, 88), 4.6)):
        l_ = linemerge(lines(ids_))
        for l in getattr(l_, 'geoms', [l_]):
            for s in np.arange(step / 2, l.length, step):
                p, q = (np.array(l.interpolate(v).coords[0]) for v in (max(0, s - .4), min(l.length, s + .4))); d = (q - p) / np.linalg.norm(q - p); n = np.array([-d[1], d[0]]) * (w / 2 - .06); c = (p + q) / 2
                if NEWROAD.contains(LineString([c - n, c + n])): out += [round(float(v), 2) for v in (*(c - n), *(c + n))]
    return out
def drawn():
    """the lines that things are built along (khu/thong-nhat/*.js)"""
    gates = unary_union([Point(GATE0).buffer(17.5), LineString([(3300, 471), (3406, 428)]).buffer(.1), Point(way(ids[88])[0]).buffer(8), Point(DCV).buffer(8.6), Point(3440.2, 1142.9).buffer(8.6), Point(3312, 900.8).buffer(3.7), Point(3594, 1423.5).buffer(2.8), Point(3738.5, 463.1).buffer(2.3), Point(way(ids[0])[0]).buffer(13), Point(way(ids[6])[0]).buffer(4), Point(way(ids[10])[-1]).buffer(6)]); out = park.difference(TNT.CUT).exterior.simplify(.1); north_ = [TNT.at(*c) for c in TNT.FENCE]; pier = [[(262, 40.8), (270, 40.9), (297.6, 42.4)], [(322.4, 42.4), (331.4, 41.4), (334.2, 39.6)]]; edge_ = LineString(north_).buffer(.6)
    far = out.difference(gates).difference(edge_); front = TNT.box_(205, 20, 345, 62); by_new = own_new.buffer(2.2)
    # where the park met the houses to 2017: a wall in the gaps between them; at both ends of the later street the fence went across; since 2018 sheets of green tin before what was cut
    gap = LineString(np.array(NEWBIG.exterior.coords)[1:22]).difference(HOMES.buffer(.4)); across = [[(3842.4, 976.5), (3854.2, 973.8)], [(3984.6, 1208.4), (4006.8, 1196.4)]]; side_e = unary_union([q for q in parts(NRW, .5) if q.distance(LineString(MIDDLE.parallel_offset(KW + 1, 'left' if KW > 0 else 'right').coords)) > 1.2]); tin = shapely.simplify(side_e, .15).boundary.difference(NRD.buffer(.6)).intersection(box(3860, 1051.5, 4000, 1187)); tin = linemerge(tin) if hasattr(tin, 'geoms') else tin; tin = [q for q in getattr(tin, 'geoms', [tin]) if q.length > 4]
    return {'rao': ln(far.difference(front).difference(by_new)), 'raomoi': ln(far.intersection(by_new)), 'raocu': ln(MultiLineString(across)), 'tuongnha': ln(gap), 'ton': ln(MultiLineString(tin)), 'truc': [round(float(v), 2) for c in MIDDLE.simplify(.05).coords for v in c], 'dat': [round(float(v), 1) for c in NEWBIG.exterior.coords[:-1] for v in c], 'raogach': ln(MultiLineString([[TNT.at(*c) for c in l] for l in pier])), 'raotay': ln(LineString([TNT.at(*c) for c in ((214.5, 57), (216, 44.4), (222, 40.6), (262, 40.8))])), 'raobac': ln(LineString([TNT.at(*c) for c in TNT.FENCE[2:]]).difference(Point(TNT.at(449, 33.2)).buffer(2.6))), 'tuongbac': ln(LineString([TNT.at(*c) for c in TNT.WALL])), 'ray': ln(MultiLineString([q.simplify(.12) for q in rail])), 'bo': ln(LineString(max(parts(lake.intersection(own_park)), key=lambda g: g.area).exterior.simplify(.3).coords)), 'ham': HAM, **TV.rings(), 'ke': apron(), 'khe': seams(), 'mieng': [[round(float(v), 2) for v in l.interpolate(s).coords[0]] for l, k in ((LN, 'n'), (LS, 's')) for s in PORT[k]], 'raokl': ln(unary_union([g.exterior for g in parts(own_kl, 200)])), 'go': ln(max((shapely.offset_curve(RAY, s) for s in (2.5, -2.5)), key=lambda l: -l.distance(Point(3400, 1060))).difference(gaps).intersection(ring(3080, 612, 3700, 612, 3700, 1428, 3300, 1428)).simplify(.05)), 'sat': [round(float(v), 2) for c in RAY.simplify(.04).coords for v in c], 'chan': [[round(float(v), 2) for v in RAY.interpolate(RAY.project(Point(x, z))).coords[0]] + [r] for x, z, r in CROSS], 'gate': [round(float(v), 2) for v in GATE0], 'fount': [float(v) for v in FOUNT]}
if __name__ == '__main__':
    import time; t0 = time.time(); T = [m for _, m in MOMENTS]; SQS = squares(own, G, T, stone); pickle.dump(SQS, open(SRC + 'tn_squares.pkl', 'wb')); TR = trees(); RW = rows(); BF = before()
    ring_ = lambda g: [round(float(v), 1) for c in np.array(g.simplify(.4).exterior.coords)[:-1] for v in c]
    D = {'rings': [ring_(g) for g in parts(own.difference(STREET.buffer(.06, join_style=2)).buffer(-.3, join_style=2).buffer(.3, join_style=2), 60)], 'squares': {k: [[a, b, packed(L)] for a, b, L in spans(MOMENTS, r)] for k, r in SQS.items()}, 'trees': [v for r in TR for v in r], 'rows': RW, 'folk': folk(RW) + BF[0], 'stalls': BF[1], 'walks': walks(), 'nha': nha(), 'lot': lots(), 'lines': drawn()}
    os.makedirs('../../world/khu', exist_ok=True); f = '../../world/khu/thong-nhat.json'; json.dump(D, open(f, 'w'), separators=(',', ':')); import gzip; from collections import Counter; print(len(SQS), 'squares', len(TR), 'trees', dict(Counter(r[0] for r in RW)), os.path.getsize(f) // 1000, 'kB', len(gzip.compress(open(f, 'rb').read())) // 1000, 'kB packed', round(time.time() - t0), 's'); print({k: len(v) for k, v in D['lines'].items()})
