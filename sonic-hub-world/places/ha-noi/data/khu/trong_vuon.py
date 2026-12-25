"""What lies and stands inside Thống Nhất park where his own pictures of 2007 to 2013 show it, for thong_nhat.py (which lays it over its own and packs both): the terrace under the green iron frames, the tiled square by the
children's railway, the garden in the north-east with its big square and its stage, the island, the walk round the lake. Which place is from which day, what is guessed: EVIDENCE.md.

The park was made over between the winter of 2009 and 2011: before it asphalt, tiles, earth and low leaves under the trees; after it roads of concrete, mown lawns, a walk of six-sided blocks round the lake."""
from lay import *
WORKS, TILED = 2010.8, 2003.0                                                                                       # (his picture of 17/5/2009 has the tiles already; since when they lay there: guessed)
TRACK = [LineString(way(i)) for i in (1080880669, 1080880680)]
class Beside:
    """a frame by the little railway: at(u, w): so far along it from the point nearest to (x, z), so far from it toward that point"""
    def __init__(s, x, z):
        l = min(TRACK, key=lambda l: l.distance(Point(x, z))); t = l.project(Point(x, z)); a, b, s.o = (np.array(l.interpolate(v).coords[0]) for v in (t - 6, t + 6, t)); s.d = (b - a) / np.linalg.norm(b - a); n = np.array([-s.d[1], s.d[0]]); s.n = n if (np.array([x, z]) - s.o) @ n > 0 else -n
    def at(s, u, w): return tuple(float(v) for v in s.o + s.d * u + s.n * w)
    def ring(s, *c): return ring(*[v for u, w in c for v in s.at(u, w)])
    def box(s, u0, w0, u1, w1): return s.ring((u0, w0), (u1, w0), (u1, w1), (u0, w1))
    def pit(s, u, w, h=.75): return s.box(u - h, w - h, u + h, w + h)
# ── the terrace: inland of the track, a lawn between; two frames stand on it, trees grow up through them out of square pits ──
GIAN = Beside(3697, 752)
TERRACE = GIAN.ring((-14, 5.4), (-12.6, 4), (12, 4), (13.4, 5.4), (13.4, 18.6), (12, 20), (-12.6, 20), (-14, 18.6)); TO_LAKE = GIAN.box(-9.6, -30, -7.4, 5)
FRAMES = [(-9.8, 8.6, 12., 5.2), (-3.6, 15.6, 12., 5.2)]                                                              # its first post along the track, its middle's distance from it, its length and width
PITS = [(-11.9, 12.2, 4, 10), (-7.6, 9.4, 1, 13), (-.9, 7.6, 10, 9), (4.6, 7.4, 1, 14), (9.6, 9, 5, 12), (11.4, 14.2, 1, 13), (6.6, 14.8, 10, 10), (.4, 16.6, 1, 14), (-6.8, 17.4, 0, 16), (-11.6, 6.4, 2, 9)]      # (u, w, sort of tree, height)
# ── the tiled square near the gate of Đại Cồ Việt: his pictures of 25/10/2009, 25/9/2011, 19/2/2012, 9/5/2013 ──
SAN = Beside(3911, 1120)
SQUARE = SAN.ring((-15, 6), (-13, 4), (12, 4), (14.4, 6.4), (14.4, 19), (11, 21.4), (-4, 21.4), (-15, 14)); ALLEY = unary_union([LineString([SAN.at(-13, 9), SAN.at(-34, 8.4), SAN.at(-60, 8.4)]).buffer(2.1, cap_style=2), LineString([SAN.at(12, 9), SAN.at(30, 9.6), SAN.at(52, 12), (3956, 1190), (3968, 1206)]).buffer(1.9, cap_style=2, join_style=1)])
SAN_PITS = [(-9.6, 7.8, 1, 14), (-8.4, 14.4, 0, 16), (-1.6, 18.4, 1, 13), (4.4, 7.2, 0, 17), (6.4, 17.6, 1, 14), (11.6, 11.6, 5, 13), (-2.2, 6.2, 1, 12)]
# ── the garden in the north-east: his pictures of 1/7/2012; the big square and the stage at its corner: from the air since 5/11/2002, as they are now since 19/6/2012 ──
NORTH_EAST = ring(3556, 300, 3745, 300, 3745, 466, 3608, 522, 3590, 500, 3566, 430); field = poly(1333448208); SAND = ring(3647, 371.5, 3672, 397, 3664, 405, 3654, 417, 3638, 405.5, 3634, 385.5)
STAGE = (3664.0, 418.0, .713, -.701, 14.0, 13.6); _s = np.array(STAGE[:2]); _u = np.array(STAGE[2:4]); _v = np.array([-_u[1], _u[0]]); stage = lambda a, b: tuple(float(q) for q in _s + _u * a + _v * b)      # its middle, the way its front runs, how broad, how deep; b: from the middle toward its back
STAGED = ring(*[q for a, b in ((-7, -6.8), (7, -6.8), (7, 6.8), (-7, 6.8)) for q in stage(a, b)])
LANES = unary_union([LineString([(3625, 382), (3611, 366.4)]).buffer(3, cap_style=2), LineString([(3627, 398.4), (3600, 390), (3588.6, 377)]).buffer(1.7, cap_style=2, join_style=1), LineString([(3662, 384), (3692, 383)]).buffer(1.6, cap_style=2), LineString([(3633, 371), (3630.4, 361)]).buffer(1.4, cap_style=2)])
PLOTS = [ring(3621.2, 379.4, 3622.8, 377.9, 3618.2, 372.6, 3616.6, 374.1), ring(3614.8, 372.2, 3616.4, 370.7, 3613.2, 367, 3611.6, 368.5)]                                            # (two beds in the lane to the north-west)
LONE = (3648.4, 371.2)                                                                                             # the one tree that stands in the square, a round bed about it
BANDS = [LineString([(3640 - 40 * .8 + o * .6, 392 + 40 * .6 + o * .8), (3640 + 40 * .8 + o * .6, 392 - 40 * .6 + o * .8)]).buffer(.45, cap_style=2) for o in np.arange(-32, 40, 8.)]
# ── the island of Thống Nhất, 16/9/2007 and 17/2/2013 ──
ISLE = poly(865855243)
def early(G, own_park, own_new, lake, wild):
    """under everything else: what grows between the paths. Till the works low leaves on both sides of the eastern road, down to the water; then lawns nearly everywhere, bare only where the crowns close"""
    east = ring(3640, 640, 3990, 1130, 3990, 1420, 3820, 1420, 3700, 900, 3600, 700); G.add(solid(wild(lake.buffer(17).intersection(east).intersection(own_park).buffer(-.6))), 5, 35, 11, edge=0, net=0, frm=TILED, to=WORKS)
    bare = unary_union([Point(x, z).buffer(r, quad_segs=5) for x, z, r in ((3392, 640, 21), (3410, 690, 17), (3366, 560, 15), (3540, 600, 14), (3520, 640, 16), (3436, 660, 13), (3350, 760, 16), (3380, 830, 15), (3420, 960, 14), (3660, 505, 12), (3700, 430, 12), (3850, 1060, 11), (3930, 1180, 9), (3700, 720, 10), (3470, 1230, 14), (3540, 1330, 13))])
    bare = wild(bare); G.add(own_park, 5, 16, 14, edge=0, frm=WORKS).add(solid(bare.intersection(own_park)), 5, 17, 14, edge=0, frm=WORKS); G.add(own_new.buffer(-1.4).difference(bare), 5, 16, 11, edge=0, frm=WORKS, to=2017.328)
def rest(new): return solid(new.difference(NORTH_EAST).difference(TERRACE.buffer(.2)).difference(unary_union([SQUARE, ALLEY]).buffer(.4)), 3)          # what the winding walks of 2011 cover besides
def lay(G, own_park, own_new, old, lake, new):
    """the paving, over the park's roads and before its lake"""
    both = unary_union([own_park, own_new]); dry = lake.buffer(1.2)
    # the terrace, a way from it over the track to the road by the lake; the square, the broad ways from it north and to the gate
    way_ = TO_LAKE.difference(old.buffer(-.2)); way_ = min(parts(way_), key=lambda g: g.distance(TERRACE)); T_ = unary_union([TERRACE, way_]).intersection(own_park)
    G.add(T_, 6, 38, 5, net=2)
    for u, w, *_ in PITS: G.add(GIAN.pit(u, w), 5, 17, 2, edge=0, net=0)
    S_ = unary_union([SQUARE, ALLEY]).buffer(.6).buffer(-.6); G.add(S_.intersection(both).difference(dry).difference(old.buffer(-.2)), 6, 38, 5, net=2, to=2017.328); G.add(S_.intersection(own_park).difference(dry).difference(old.buffer(-.2)), 6, 38, 5, net=2, frm=2017.328)
    for u, w, *_ in SAN_PITS: G.add(SAN.pit(u, w, .95), 6, 9, 22, edge=1, net=0).add(SAN.pit(u, w, .8), 5, 17, 18, edge=0, net=0)
    # the garden: red tiles between the lawns
    red = unary_union([new.intersection(NORTH_EAST), LANES]).buffer(.8).buffer(-.8).difference(field); G.add(solid(red.intersection(own_park).difference(old.buffer(-.2)), 3), 6, 39, 6, net=2, frm=WORKS)
    for q in PLOTS: G.add(q.buffer(.16, join_style=2), 6, 31, 24, net=0, frm=WORKS).add(q, 5, 25, 26, edge=0, net=0, frm=WORKS)
    G.add(SAND, 5, 26, 4, edge=0, to=WORKS); f = field.intersection(own_park); G.add(f, 6, 18, 5, net=2, frm=WORKS); G.add(unary_union(BANDS).intersection(f.buffer(-.5)), 6, 39, 5.6, edge=0, net=2, frm=WORKS); G.add(Point(LONE).buffer(2.6), 6, 9, 30, net=0, frm=WORKS).add(Point(LONE).buffer(2.35), 5, 35, 33, edge=0, net=0, frm=WORKS)
def island(G, ring_, across):
    """its ring of a walk: red six-sided blocks, since the works grey slabs; across: the paths between"""
    G.add(ring_, 6, 34, 5, net=2, to=WORKS).add(ring_, 6, 22, 5, net=2, frm=WORKS); G.add(across, 6, 34, 5, net=2, to=WORKS)
def trees(add):
    """those that stand in the paving"""
    for u, w, k, h in PITS: add(*GIAN.at(u, w), k, h, gap=1.6)
    for u, w, k, h in SAN_PITS: add(*SAN.at(u, w), k, h, gap=1.6)
    add(*LONE, 0, 14, WORKS)
def rows(put, face):
    """benches on the terrace and the square; in the garden round bushes and sago palms on the lawn's edge, white benches; on the island bins in the shape of a penguin, low lamps"""
    for u, w, s in ((-13.2, 9, 1), (12.6, 7, -1), (12.6, 16.6, -1)): put('ghe', *GIAN.at(u, w), face(*(GIAN.d * s)), .05)
    for u, w, d in ((-6, 5, SAN.n), (1.6, 5, SAN.n), (9, 5, SAN.n), (13.4, 14.6, -SAN.d), (2.4, 20.4, -SAN.n), (-5.8, 19.2, -SAN.n)): put('ghetrang', *SAN.at(u, w), face(*d), .05, frm=TILED)
    for u, w in ((-4.4, 11.6), (2.8, 13.2), (8.2, 13.6)): put('bang', *SAN.at(u, w), 1.1 * u, .05, frm=TILED)
    for x, z in ((3640.6, 362.6), (3636.4, 364.4), (3652.4, 361.4), (3668, 374), (3669.6, 386.6), (3612, 396), (3619.6, 384.6)): put('tue', x, z, x % 6.28, .14, 1., frm=WORKS)
    for x, z in ((3632.6, 366.6), (3645.6, 360.2), (3666.8, 379.6), (3611, 384), (3672, 391), (3608.4, 372.6), (3629, 357)): put('bui', x, z, z % 6.28, .14, .9, frm=WORKS)
    for x, z, dx, dz in ((3614.6, 379.8, .74, -.67), (3626.8, 371.4, -.74, .67), (3641, 358.6, .3, -.95), (3676, 381.2, 0, -1), (3684, 385.2, 0, 1), (3607, 387.4, .3, -.95), (3596.4, 383.6, .7, -.7)): put('ghetrang', x, z, face(dx, dz), .14, frm=WORKS)
    for x, z, dx, dz in ((3519.6, 1121, .4, .9), (3489.6, 1077, 1, 0), (3521.4, 1058.6, 0, 1), (3563, 1086, -.8, .5), (3571, 1121, -1, -.3), (3541.6, 1140.6, 0, -1)): put('canhcut', x, z, face(dx, dz), .12, frm=WORKS)
    ring_ = LineString([(3507, 1105), (3516, 1118), (3528, 1132), (3546, 1138), (3566, 1128), (3574, 1112), (3562, 1086), (3540, 1064), (3512, 1054), (3493, 1061), (3490, 1076), (3500, 1096)])
    for s in np.arange(4, ring_.length, 11.): p = ring_.interpolate(s); put('coc', p.x, p.y, 0, .1, frm=WORKS)
    for x, z in ((3617.4, 367.6), (3664, 371.6), (3624.4, 402.8), (3604.4, 394.4)): put('thung', x, z, 0, .14, frm=WORKS)
def folk(add, me):
    """small companies that stand about and talk: on the terrace, on the tiled square, in the garden (morning 1, late afternoon 2)"""
    for k, (x, z, n, w) in enumerate(((*GIAN.at(1.4, 11.6), 6, 3), (*GIAN.at(-7.6, 13.4), 4, 2), (*SAN.at(-6, 11.4), 7, 3), (*SAN.at(6.4, 12.4), 5, 2), (3630.6, 386.4, 5, 3), (3606.4, 362.6, 4, 2), (3524, 1106, 5, 3))):
        r = .42 + .11 * n
        for j in range(n): t = 6.283 * j / n + .5 * k + .25 * math.sin(3.1 * j + k); add(('t_wait', 't_hip', 't_arms', 't_wait', 't_call')[(2 * j + k) % 5], round(x + r * math.cos(t), 2), round(z + r * math.sin(t), 2), me(-math.cos(t), -math.sin(t)), .05, w=w, frm=TILED)
def rings():
    """lines and places things are built by (khu/thong-nhat/trong-vuon.js)"""
    r2 = lambda v: [round(float(q), 2) for q in v]; hedge = field.buffer(.75, join_style=1).exterior.difference(unary_union([LANES.buffer(.9), STAGED.buffer(6), ring(3600, 402, 3650, 402, 3650, 440, 3600, 440)])).intersection(NORTH_EAST)
    return {'khung': [r2([*GIAN.at(u + l / 2, w), *GIAN.d, l, b]) for u, w, l, b in FRAMES], 'hangrao': [r2(np.array(q.simplify(.12).coords).ravel()) for q in getattr(hedge, 'geoms', [hedge]) if q.length > 2], 'sankhau': r2(STAGE)}
