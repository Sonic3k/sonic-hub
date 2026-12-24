"""python3 furniture.py out [name…] : what stood along the walks round the lake, by its years: seats, lamps, hoops round the lawns, bins, the bus stop, cyclos, the photographers' boards, electric carts; what was there only for a
while (busts on the lawns, the board that looked forward to the thousand years, the blue raft beside the tower). In four parts, so that only what lies near is fetched and drawn. Kinds and years from pictures; where along
the bank each stood is a guess (EVIDENCE.md)."""
from arch import *
from square import times
from xe import limb, trunk
from things_out import ell
import json; from shapely.geometry import Polygon, Point
D = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../lake.json')); LAKE = Polygon(max(D['lake'], key=len)); TREES = np.array([t[:2] for t in D['trees']], float); Y = G + .13
one = lambda n, **o: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.8, **o)
M.update(p=dict(color='#ffffff', rough=.8), t_hoop=dict(map='t_hoop', color='#ffffff', tile=[.9, .34], alpha='cut', two=True, rough=.6), t_words=one('t_words', two=True), t_cube=one('t_cube'), t_emblem=one('t_emblem', alpha='cut', two=True), t_photos=one('t_photos', two=True), t_panel=one('t_panel'), t_jar=dict(map='t_jar', color='#ffffff', tile=[1, 1], rough=.4),
         t_red=dict(map='t_red', color='#ffffff', tile=[1.3, 1.3], rough=1.), t_poin=dict(map='t_poin', color='#ffffff', tile=[1., 1.], rough=1.), t_mix=dict(map='t_mix', color='#ffffff', tile=[1.2, 1.2], rough=1.), t_leafy=dict(map='g_lawn', color='#b4d488', tile=[.7, .7], rough=1.), t_book=one('t_book'), t_stage=one('t_stage', emi=(.55, .5, .45), flood=True), p_lit=dict(color='#ffffff', rough=.5, emi=(1.0, .82, .45)), p_neon=dict(color='#ffffff', rough=.5, emi=(1.1, .5, .6)))
WORD = lambda g, x0, y0, x1, y1, i, z=0.: board(g, x0, y0, x1, y1, 't_words', row(i, 8), z)
def both(g, x0, y0, x1, y1, i, z=.01): WORD(g, x0, y0, x1, y1, i, z); r = row(i, 8); g.quad((x1, y0, -z), (x0, y0, -z), (x0, y1, -z), (x1, y1, -z), 't_words', uv=[[r[0], r[1]], [r[2], r[1]], [r[2], r[3]], [r[0], r[3]]])
def bank(off, step, start=0.):
    """points along the bank, `off` metres from the water, about `step` apart: (x, z, the way to the water)"""
    L = LAKE.buffer(off, join_style=1).exterior; n = int(L.length // step)
    for i in range(n):
        p = L.interpolate((start + i * L.length / n) % L.length); q = LAKE.exterior.interpolate(LAKE.exterior.project(p)); x, z = p.x, p.y
        if 3292 < x < 3330 and -1330 < z < -1258 or math.hypot(x - 3505.6, z + 1343.2) < 7: continue                      # (Thuỷ Tạ stands on the water there; the foot of the bridge)
        if np.hypot(*(TREES - (x, z)).T).min() < 1.1: continue
        yield x, z, math.degrees(math.atan2(q.x - x, q.y - z))
LAWN = [Polygon(q[0], q[1:]) for q in D['lawn']]; grass = lambda x, z: any(q.contains(Point(x, z)) for q in LAWN)
def paved(L):
    """the same points, pushed away from the water until they stand off the grass"""
    for x, z, a in L:
        for d in np.arange(0, 9, .4):
            X, Z = x - d * math.sin(math.radians(a)), z - d * math.cos(math.radians(a))
            if not any(q.buffer(.5).contains(Point(X, Z)) for q in LAWN) and np.hypot(*(TREES - (X, Z)).T).min() > .9: yield X, Z, a; break
PART = lambda x, z: (0 if x < 3560 else 1) if z < -1190 else (2 if x < 3580 else 3)                                       # north-west, north-east, south-west, south-east
AX = np.array([(3787.1, -852.1), (3775.8, -890.8), (3750.4, -962.1), (3737.9, -1000.), (3711.7, -1077.4), (3695.5, -1129.5), (3678.1, -1179.), (3669.4, -1200.), (3602.3, -1346.), (3583.6, -1359.3), (3561.8, -1371.4), (3534.3, -1388.4), (3517.9, -1400.)]); SAX = np.r_[0, np.cumsum(np.hypot(*np.diff(AX, axis=0).T))]
def along(s, off=0.):
    """on Đinh Tiên Hoàng, s metres from its foot at Hàng Khay, off to the right as one goes north: (x, z, the way north)"""
    x, z = np.interp(s, SAX, AX[:, 0]), np.interp(s, SAX, AX[:, 1]); a = np.array([np.interp(s + 3, SAX, AX[:, 0]) - np.interp(s - 3, SAX, AX[:, 0]), np.interp(s + 3, SAX, AX[:, 1]) - np.interp(s - 3, SAX, AX[:, 1])]); a /= np.hypot(*a); return x - a[1] * off, z + a[0] * off, math.degrees(math.atan2(a[0], a[1]))
# ── people: hair, clothes, no features ──
TOPS = '#dfe3e6 #c9485a #3f6a94 #e8c86a #6a8a5a #2a3038 #d8a0b0 #8a5a3a #f0ece0 #4a5a8a #b8c8d0 #d8683a'.split(); LEGS = '#2a3038 #3a4a68 #23222a #6a6458 #30343c #8a8474'.split(); COATS = '#a8242c #2a3a5a #6a4a2e #3a5a3a #24242a #c87a3a #7a2a4a #8a8f98'.split()
def folk(g, x, z, a, r, h=None, top=None, legs=None, coat=False, y=0., arm=None, child=False, sit=False):
    """somebody seen from wherever, facing the way a (the frame's +z turned); arm: where his right hand is, before him"""
    f = r.random() < .5; h = h or (r.uniform(1.05, 1.3) if child else r.uniform(1.52, 1.62) if f else r.uniform(1.62, 1.74)); c = top or (COATS if coat else TOPS)[r.integers(8 if coat else 12)]; l = legs or LEGS[r.integers(6)]; long = f and r.random() < .6; T = 'p' + c; st = r.uniform(-.10, .12); hd = 1.22 if child else 1.
    with g.at(x, y - (.42 * h / 1.66 if sit else 0), z, ry=a - 90, s=h / 1.66):
        trunk(g, [(.74 if coat else .88, 0, .115, .172), (1.02, -.004, .095, .138), (1.22, .008, .108, .156), (1.35, .004, .094, .168), (1.44, -.004, .05, .06)], T, 8, 1); ell(g, (.018, 1.585, 0), (.080 * hd, .108 * hd, .072 * hd), 'p#c69a76', 7, 5); ell(g, (-.016, 1.612, 0), (.092 * hd, .100 * hd, .082 * hd), 'p#17120f', 7, 5); ell(g, (.004, 1.475, 0), (.046, .075, .046), 'p#c69a76', 6, 3)
        if long: g.box(-.10, 1.30, -.07, -.045, 1.60, .07, 'p#17120f', r=.02)
        for q in (-1, 1):
            if sit: limb(g, [(.0, .88, q * .08), (.40, .86, q * .10), (.42, .44, q * .10)], (.080, .062, .045), 'p' + l, 5, 1)
            else: limb(g, [(.0, .92, q * .075), (.02 + q * st * .5, .48, q * .085), (-.01 + q * st, .05, q * .09)], (.084, .062, .042), 'p' + l, 5, 1); g.box(-.06 + q * st, 0, q * .09 - .04, .16 + q * st, .07, q * .09 + .04, 'p#2a2320')
            S = (0, 1.345, q * .165); H = arm if arm and q > 0 else (.05 - q * st, .84, q * .21); E = tuple(np.array(S) * .5 + np.array(H) * .5 + (0 if arm and q > 0 else -.03, -.04, q * .03)); limb(g, [S, E, H], (.050, .044, .030), T, 5, 1); ell(g, H, (.034, .036, .03), 'p#c69a76', 5, 3)
def ring_(g, c, r, w, mat, n=14, ax='x'):
    P = [((0 if ax == 'x' else r * math.cos(t)) + c[0], r * math.sin(t) + c[1], (r * math.cos(t) if ax == 'x' else 0) + c[2]) for t in np.linspace(0, 2 * math.pi, n + 1)]; g.tube(P, w, mat, n=4)
def cyclo(g, x, z, a, seat='#a8242c', flowers=False, y=0.):
    """a cyclo: the seat between two wheels in front, whoever pedals sits behind (flowers None: without its hood)"""
    with g.at(x, y, z, ry=a):
        for q in (-1, 1): ring_(g, (q * .44, .33, .62), .32, .022, 'p#2a2a2c'); [g.tube([(q * .44, .33 + .3 * math.sin(t), .62 + .3 * math.cos(t)), (q * .44, .33 - .3 * math.sin(t), .62 - .3 * math.cos(t))], .005, 'p#c8ccd0', n=3) for t in (0, .8, 1.6, 2.4)]
        ring_(g, (0, .35, -1.05), .33, .022, 'p#2a2a2c'); g.box(-.40, .42, .25, .40, .54, .95, 'p' + seat, r=.03); g.box(-.40, .50, .12, .40, 1.06, .24, 'p' + seat, r=.03); [g.box(q * .42 - .03, .50, .18, q * .42 + .03, .74, .92, 'p#c8ccd0', r=.01) for q in (-1, 1)]; g.box(-.32, .16, 1.0, .32, .20, 1.32, 'p#c8ccd0')
        T = lambda *p: g.tube(list(p), .02, 'p#c8ccd0', n=5); T((-.3, .40, .2), (0, .52, -.5), (0, .35, -1.05)); T((.3, .40, .2), (0, .52, -.5)); T((0, .52, -.5), (0, .98, -.72)); g.box(-.10, .96, -.86, .10, 1.04, -.60, 'p#1a1a1c', r=.02); T((-.34, 1.02, .10), (.34, 1.02, .10)); T((0, .30, -.6), (0, .52, -.5))
        fn = lambda u, v: np.array([(2 * u - 1) * .46, 1.06 + .52 * np.sin(v * 1.9), .16 - .10 * v + .62 * (1 - np.cos(v * 1.9)) * .9]); flowers is None or (g.sheet(fn, 2, 5, 'p' + ('#c8281e' if flowers else '#24406a')), g.sheet(lambda u, v: fn(1 - u, v), 2, 5, 'p#8a8f98'))
        if flowers: g.box(-.42, .54, .26, .42, .80, .90, 't_mix', r=.08); g.box(-.3, .2, .98, .3, .46, 1.30, 't_poin', r=.06)
def cart(g, x, z, a, y=0.):
    """an open electric carriage: three benches under a roof"""
    with g.at(x, y, z, ry=a):
        g.box(-.74, .30, -2.1, .74, .46, 2.0, 'p#1f7a4a', r=.05); g.box(-.74, .46, 1.35, .74, .98, 2.05, 'p#f2f2ee', r=.12); g.box(-.70, .98, 1.30, .70, 1.02, 1.42, 'p#1a1a1c'); [(g.box(-.68, .46, s - .24, .68, .80, s + .24, 'p#8a4a2a', r=.04), g.box(-.68, .80, s - .28, .68, 1.24, s - .20, 'p#8a4a2a', r=.03)) for s in (.55, -.35, -1.25)]
        [g.tube([(q * .70, .46, s), (q * .70, 1.92, s)], .022, 'p#e8eaea', n=5) for q in (-1, 1) for s in (1.45, .2, -1.75)]; g.box(-.80, 1.90, -2.0, .80, 2.0, 1.75, 'p#f2f2ee', r=.05); [ring_(g, (q * .72, .28, s), .21, .07, 'p#1c1d1f', 10) for q in (-1, 1) for s in (1.55, -1.35)]; WORD(g, -.7, 2.0, .7, 2.22, 6, 1.70)
def seat_old(g):
    """a slab on two blocks, all of cast concrete"""
    g.box(-.80, .40, -.21, .80, .50, .21, 'm_conc', r=.012); [g.box(q * .56 - .16, 0, -.18, q * .56 + .16, .40, .18, 'm_conc') for q in (-1, 1)]
def seat_back(g):
    """speckled cast stone with a back, two bowed feet"""
    g.box(-.72, .40, -.20, .72, .47, .20, 'p#c9cac4', r=.02); g.quad((-.72, .50, -.19), (.72, .50, -.19), (.72, .86, -.27), (-.72, .86, -.27), 'p#d2d3cd'); g.quad((.72, .50, -.24), (-.72, .50, -.24), (-.72, .86, -.32), (.72, .86, -.32), 'p#c2c3bd'); g.quad((-.72, .86, -.27), (.72, .86, -.27), (.72, .86, -.32), (-.72, .86, -.32), 'p#dcddd6'); [g.box(q * .52 - .05, 0, -.17, q * .52 + .05, .40, .17, 'p#b9bab4') for q in (-1, 1)]; [g.box(q * .56 - .04, .40, -.27, q * .56 + .04, .62, -.20, 'p#b9bab4') for q in (-1, 1)]
def lamp_old(g):
    """the green post of before: one lantern with four panes under a little hat"""
    g.lathe([(.17, 0), (.15, .30), (.075, .42), (.06, 1.1), (.05, 3.0), (.075, 3.08), (.04, 3.2)], 'm_green', 7)
    P = [((q * .10, 3.22, w * .10), (q * .17, 3.62, w * .17)) for q, w in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i in range(4): (a, b), (c, d) = P[i], P[(i + 1) % 4]; g.quad(c, a, b, d, 'm_globe'); g.tube([a, b], .012, 'm_green', n=3)
    g.lathe([(.27, 3.62), (.12, 3.80), (.03, 3.88), (.015, 4.0)], 'm_green', 4); g.lathe([(.01, 3.62), (.27, 3.62)], 'm_green', 4)
def lamp_new(g):
    """since the walks were done up: five globes on an iron post"""
    g.lathe([(.19, 0), (.17, .34), (.09, .5), (.065, 1.2), (.055, 3.1), (.08, 3.16), (.03, 3.5)], 'm_green', 7); g.ball(0, 3.66, 0, .17, 'm_globe', 8, 5)
    for t in np.arange(4) * math.pi / 2 + .4: c, s = math.cos(t), math.sin(t); g.tube([(0, 3.0, 0), (.26 * c, 3.0, .26 * s), (.46 * c, 3.14, .46 * s)], .018, 'm_green', n=4); g.ball(.46 * c, 3.30, .46 * s, .15, 'm_globe', 7, 4)
def bust(g, i):
    """a head on a plinth, or a shape: white stone"""
    r = np.random.default_rng(40 + i); g.box(-.24, 0, -.24, .24, .95 + .1 * (i % 2), .24, 'p#c8c6be', r=.01); y = .95 + .1 * (i % 2)
    if i % 3: ell(g, (0, y + .16, 0), (.26, .18, .16), 'p#ecebe4', 8, 5); ell(g, (0, y + .46, .01), (.13, .18, .15), 'p#ecebe4', 8, 6)
    else: g.lathe([(.20, y), (.10, y + .25), (.24, y + .55), (.06, y + .9), (.12, y + 1.05), (.001, y + 1.15)], 'p#ecebe4', 9)
def shelter(g):
    """the bus stop: a bench behind a pane under a flat roof, its sign on a pole"""
    [g.tube([(x, 0, z), (x, 2.45, z)], .04, 'p#8f969a', n=5) for x in (-1.9, 1.9) for z in (-.55, .45)]; g.box(-1.9, .5, -.58, 1.9, 2.1, -.55, 'p#a9c4cc'); g.box(-1.5, .42, -.45, 1.5, .48, -.12, 'p#b8bcbe'); g.tube([(2.7, 0, .5), (2.7, 2.9, .5)], .035, 'p#d8dade', n=5)
def tower_raft(g):
    """where the lake's old turtle was looked after in 2011: a long white float under a blue sheet, moored before the tower"""
    x, z = 3566.5, -1033.5
    with g.at(x, G - .55, z, ry=28):
        g.box(-7.6, 0, -2.4, 7.6, .55, 2.4, 'p#e2e4e2', r=.06); g.box(-7.3, .55, -2.2, 7.3, .8, 2.2, 'p#2a62a8', r=.05); fn = lambda u, v: np.array([(2 * u - 1) * 6.4, .8 + 1.0 * np.sin(math.pi * v) ** .6, (2 * v - 1) * 2.1]); g.sheet(fn, 8, 6, 'p#2f6fb8'); [g.tube([(q * 7.4, .5, w * 2.2), (q * 7.4, 1.9, w * 2.2)], .03, 'p#c8ccd0', n=4) for q in (-1, 0, 1) for w in (-1, 1)]; [g.tube([(-7.4, 1.9, w * 2.2), (7.4, 1.9, w * 2.2)], .02, 'p#2f6fb8', n=4) for w in (-1, 1)]
    for i in range(16): a = 3.6 + i * .11; g.tube([(3579 + 15 * math.cos(a), G - 1.2, -1023.6 + 13 * math.sin(a)), (3579 + 15 * math.cos(a), G - .1, -1023.6 + 13 * math.sin(a))], .035, 'p#6a5a44', n=4)
def countdown(g):
    """at the head of Hàng Dầu: a board under a tiled roof that looked forward to October 2010"""
    with g.at(3541.6, Y, -1392.4, ry=128):
        [g.box(q * 2.3 - .16, 0, -.16, q * 2.3 + .16, 5.6, .16, 'm_lacq') for q in (-1, 1)]; g.box(-2.5, 1.9, -.12, 2.5, 5.6, .12, 'p#1f4a8a'); g.picture((-2.4, 2.0, .13), (2.4, 2.0, .13), (2.4, 5.5, .13), (-2.4, 5.5, .13), 't_panel'); g.picture((2.4, 2.0, -.13), (-2.4, 2.0, -.13), (-2.4, 5.5, -.13), (2.4, 5.5, -.13), 't_panel')
        with g.at(0, 5.6, 0): hip(g, 6.2, 1.9, 0, 1.0, 3.6, .3, curl=.35, nu=6, nv=3)
# the posts on the square before the statue of Lý Thái Tổ, in the statue's own frame (big.py: statue): a row on either side
C0, TH = np.array([3804.6, -1091.8]), math.degrees(math.atan2(-.962, .273)); SQUARE = [(s * 14.6, z) for s in (-1, 1) for z in (31., 43., 55., 67.)]
def at_(x, z): a = math.radians(TH); return float(C0[0] + x * math.cos(a) + z * math.sin(a)), float(C0[1] - x * math.sin(a) + z * math.cos(a))
def posts(): return [(x, z) for x, z, _ in bank(1.0, 34, 9)] + [at_(*p) for p in SQUARE]
def pieces(k):
    """all that stands in one part of the round"""
    g = Kit(lm=0); r = np.random.default_rng(k + 3); here = lambda x, z: PART(x, z) == k
    def each(L, fn, a=None, b=None, name='t', y=Y):
        with times(g, a, b, name):
            for x, z, ry in L:
                if here(x, z):
                    with g.at(x, y, z, ry=ry): fn(g)
    each(bank(1.9, 23), seat_old, None, '2003-12-31', 'seats'); each(bank(1.9, 23), seat_back, '2004-01-01', None, 'seats'); each(bank(1.0, 34, 9), lamp_old, None, '2003-12-31', 'lamps'); each(bank(1.0, 34, 9), lamp_new, '2004-01-01', None, 'lamps')
    def bin_(g): [(g.box(x - .19, .28, -.17, x + .19, .86, .17, 'p' + c, r=.02), g.box(x - .13, .68, .17, x + .13, .78, .175, 'p#1a1a1c')) for x, c in ((-.21, '#2f7a4a'), (.21, '#d8a02a'))]; g.box(-.44, .86, -.2, .44, .92, .2, 'p#4a5054'); [g.box(x - .02, 0, -.02, x + .02, .3, .02, 'p#4a5054') for x in (-.36, .36)]
    each([(x, z, a + 180) for x, z, a in paved(bank(2.6, 74, 30))], bin_, '2007-01-01', None, 'bins')
    # the outlets' blocks, one to every stretch of the bank; number 11 by where his picture shows it
    L = LAKE.buffer(.55, join_style=1).exterior; s0 = L.project(Point(3432., -1378.)); n = 12
    for i in range(n):
        p = L.interpolate((s0 + i * L.length / n) % L.length); q = LAKE.exterior.interpolate(LAKE.exterior.project(p)); x, z, ry = p.x, p.y, math.degrees(math.atan2(p.x - q.x, p.y - q.y))
        if not here(x, z) or 3292 < x < 3330 and -1330 < z < -1258: continue
        with g.at(x, Y, z, ry=ry): g.box(-.46, 0, -.40, .46, .78, .40, 'm_conc', r=.015); i == 0 and g.picture((-.45, .02, .405), (.45, .02, .405), (.45, .77, .405), (-.45, .77, .405), 't_cube'); g.solid((-.46, 0, -.40), (.46, .78, .40))
    # white hoops along the lawns, some years
    with times(g, '2003-01-01', '2009-12-31', 'hoops'):
        for ring in (q for poly in D['lawn'] for q in poly):
            P = np.array(ring, float); a, b = P, np.roll(P, -1, 0)
            if min(LAKE.exterior.distance(Point(*p)) for p in P[::max(1, len(P) // 8)]) > 16 or np.hypot(*(b - a).T).sum() < 14: continue
            for p, q in zip(a, b):
                l = np.hypot(*(q - p)); m = (p + q) / 2
                if l > .5 and here(*m): g.quad((p[0], Y, p[1]), (q[0], Y, q[1]), (q[0], Y + .34, q[1]), (p[0], Y + .34, p[1]), 't_hoop', uv=[[0, 0], [l, 0], [l, .34], [0, .34]])
    if k == 0:
        with times(g, None, '2004-12-31', 'posts'):                                                     # red and white posts along the kerb, on the way to the bridge
            for i in range(16): x, z = 3392 + i * 3.1, -1403.6 - i * 1.02; [g.box(x - .05, Y + .16 * j, z - .05, x + .05, Y + .16 * (j + 1), z + .05, 'p' + ('#c8281e' if j % 2 else '#f2f0ea')) for j in range(4)]
        for i in range(5): cyclo(g, 3331.5 + i * 1.5, -1246.5 + i * -2.0, 140, ('#a8242c', '#24406a', '#a8242c', '#8a6a2a', '#a8242c')[i], y=Y)
        with times(g, '2010-07-01', None, 'carts'): cart(g, 3352.6, -1391.0, 292); cart(g, 3358.2, -1392.9, 292); [g.tube([(3349.0, Y, -1387.4), (3349.0, Y + 2.7, -1387.4)], .035, 'p#d8dade', n=5)]
        with times(g, '2010-07-01', None, 'carts sign'), g.at(3349.0, Y + 2.2, -1387.4, ry=20): both(g, -.7, 0, .7, .34, 6)
        with times(g, '2009-06-01', '2010-10-31', 'countdown'): countdown(g)
        with times(g, None, '2009-12-31', 'photographers'):                                             # who took one's picture before the bridge, and showed what it would look like
            for i, (x, z, a) in enumerate(((3522.5, -1361.5, 60), (3412.0, -1403.5, 200), (3340.0, -1248.5, 235))):
                with g.at(x, Y, z, ry=a):
                    g.box(-.62, .35, -.02, .62, 1.75, .02, 'p#e8e6dc'); g.picture((-.60, .37, .025), (.60, .37, .025), (.60, 1.45, .025), (-.60, 1.45, .025), 't_photos'); WORD(g, -.62, 1.47, .62, 1.75, 4, .028); [g.tube([(q * .55, 0, .28), (q * .55, 1.7, -.02), (q * .55, 0, -.36)], .016, 'p#6a5a44', n=4) for q in (-1, 1)]
                    folk(g, 1.05, .1, 10, r, top='#d8d2c0', arm=(.30, 1.30, .02)); g.box(.98, 1.27, .42, 1.12, 1.37, .54, 'p#17181a', r=.01)
        with times(g, None, '2012-12-31', 'bus'), g.at(3470.5, Y, -1424.6, ry=152): shelter(g); g.box(-2.1, 2.45, -.75, 2.1, 2.55, .75, 'p#24508a'); WORD(g, -1.6, 2.12, 1.6, 2.44, 5, .46); g.box(2.45, 2.4, .48, 2.95, 2.9, .52, 'p#1c4fa0')
        with times(g, '2013-01-01', None, 'bus'), g.at(3470.5, Y, -1424.6, ry=152): shelter(g); g.box(-2.1, 2.45, -.75, 2.1, 2.55, .75, 'p#2f7a4a'); WORD(g, -1.6, 2.12, 1.6, 2.44, 5, .46); g.box(2.45, 2.4, .48, 2.95, 2.9, .52, 'p#1c4fa0')
    if k == 1:
        with times(g, None, '2012-12-31', 'bus'), g.at(3705.6, Y, -1062.0, ry=108): shelter(g); g.box(-2.1, 2.45, -.75, 2.1, 2.55, .75, 'p#24508a'); WORD(g, -1.6, 2.12, 1.6, 2.44, 5, .46)
    if k == 2:
        with times(g, '2011-04-03', '2011-12-31', 'raft'): tower_raft(g)
        with times(g, '2011-01-28', '2011-02-17', 'balloons'):                                           # Tết 2011: balloons with long tails over the water
            for i, c in enumerate(('#d8281e', '#f0c23a', '#2f7ac8', '#e87a2a', '#4a9a4a')): x, z, h = 3478 + i * 9, -1262 + i * 13, 11 + 3 * (i % 3); g.ball(x, G + h, z, .9, 'p' + c, 10, 7); g.tube([(x, G - .5, z), (x, G + h - .9, z)], .012, 'p#dfe3e6', n=3); fn = lambda u, v, x=x, z=z, h=h, i=i: np.array([x + (.8 + 3.4 * v), G + h + .5 * np.sin(v * 5 + i) + (u - .5) * .5 * (1 - v), z + .6 * np.sin(v * 3 + i)]); g.sheet(fn, 1, 8, 'p' + c); g.sheet(lambda u, v, fn=fn: fn(1 - u, v), 1, 8, 'p' + c)
    if k == 3:
        for a, b, fn in ((None, '2004-10-06', lamp_old), ('2004-10-07', None, lamp_new)):
            with times(g, a, b, 'lamps'):
                for p in SQUARE:
                    with g.at(at_(*p)[0], Y, at_(*p)[1]): fn(g)
        with times(g, '2004-10-01', '2006-12-31', 'busts'):
            p = LAKE.buffer(10.5, join_style=1).exterior
            for i in range(9): q = p.interpolate((p.project(Point(3728., -930.)) - i * 15) % p.length); np.hypot(*(TREES - (q.x, q.y)).T).min() > 1.2 and here(q.x, q.y) and shown(g, q, i)
        with times(g, '2010-06-01', '2010-12-31', 'emblems'):
            for s in range(60, 560, 40):
                for o in (-8.6, 8.6):
                    x, z, a = along(s, o)
                    with g.at(x, G + 6.6, z, ry=a): g.picture((-.8, 0, 0), (.8, 0, 0), (.8, 1.6, 0), (-.8, 1.6, 0), 't_emblem')
        with times(g, None, '2012-12-31', 'bus'), g.at(3737.6, Y, -957.6, ry=110): shelter(g); g.box(-2.1, 2.45, -.75, 2.1, 2.55, .75, 'p#24508a'); WORD(g, -1.6, 2.12, 1.6, 2.44, 5, .46)
        with times(g, '2013-01-01', None, 'bus'), g.at(3737.6, Y, -957.6, ry=110): shelter(g); g.box(-2.1, 2.45, -.75, 2.1, 2.55, .75, 'p#2f7a4a'); WORD(g, -1.6, 2.12, 1.6, 2.44, 5, .46)
        for i in range(4): cyclo(g, 3705.0 + i * 2.3, -829.6 + i * .5, 350, ('#24406a', '#a8242c', '#a8242c', '#8a6a2a')[i], y=Y)
    return g
def shown(g, q, i):
    """a bust at a point of the bank, its back to the water"""
    e = LAKE.exterior.interpolate(LAKE.exterior.project(q))
    with g.at(q.x, Y, q.y, ry=math.degrees(math.atan2(q.x - e.x, q.y - e.y))): bust(g, i)
ALL = {f'do_dac_{k + 1}': (lambda k=k: pieces(k), 3.) for k in range(4)}
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'bo-ho', 'lamps.js'), 'w').write('/* written by data/bo-ho/make/furniture.py: the globes along the bank and round the square of Lý Thái Tổ that light the ground about them at night, [x, height, z, how strong] (streets.js: LAMPS) */\nexport const GLOBES = ' + str([[round(x, 1), 3.6, round(z, 1), 1.1] for x, z in posts()]).replace(' ', '') + ';\n')
