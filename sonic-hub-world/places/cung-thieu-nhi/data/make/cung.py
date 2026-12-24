"""The third floor of the Children's Palace on Lý Thái Tổ: the stair behind the pierced screen, the long corridor, the drawing room, the table-tennis room.
Metres; x runs east along the corridor, y up, z south; 0, 0, 0: the corridor's west end at its north wall, on the third floor (its -z, the yard's side, is 8.5° east of north).
The block's length and depth are the map's, the bays, the stair and the screen the architect's drawing and pictures (EVIDENCE.md); how the rooms were furnished about 1999 is guessed. One state: c1999"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'nha-ba-ngoai', 'data', 'make')); sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from flat import *; import plants, mats; from xe import ell; M = mats.M
PH = ['c1999']; H = 3.3; L = 42.; CW = 2.6; NZ0, NZ1 = -6.2, -.2; SZ0, SZ1 = 2.8, 8.9; SX = 36.; DOWN = -3.6; RUN, RISE, N = .32, 1.8 / 11, 11; ZT = -.6; ZL = ZT - N * RUN; XA, XB, XC, XD = 36.0, 38.9, 39.1, 42.0
ART = (20., 33.); PONG = (6., 24.); DOOR = 2.15
pic = lambda m, r=.5, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=r, **k)
M.update(plants.MATS)
M.update({'terr': dict(map='c_terrazzo', color='#e6e2d8', tile=[1.5, 1.5], rough=.24), 'step': dict(map='c_terrazzo', color='#8f918e', tile=[1.5, 1.5], rough=.35), 'pt': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), 'lime': dict(map='limewash', nmap='paint_n', color='#ffffff', tile=[2.6, 2.6], rough=.9, nk=.3), 'oil': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.42, nk=.3),
 'screenw': dict(map='c_screen', color='#ffffff', tile=[1.68, 2.42], rough=.8, two=True, alpha='cut'), 'pane': dict(color='#dfeaea', rough=.06, opacity=.16, two=True), 'milk': dict(color='#e3ebe6', rough=.4, opacity=.8, two=True, shade=True, thin=.6), **{n: pic(n) for n in ['c_mythuat', 'c_bongban', 'c_ve', 'c_mua', 'c_dan', 'c_covua', 'c_banner', 'c_notice'] + [f'c_draw{i}' for i in range(8)]}})
for _n in ('tuber', 'tubec', 'tubes', 'tubep'): M[_n] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp=_n)
DADO, WALL = 'oil#d9c79a', 'lime#f0ecdc'; WOOD = 'doorp'; M['doorp'] = dict(color='#c9d2c2', nmap='paint_n', tile=[.6, .6], rough=.45, nk=.4)
def fw(k, side, c, a0, a1, holes=(), y0=0, y1=H, dado=1.25, lm=None):
    """a wall in two paints: oil below, lime above"""
    up = [(h[0], h[1], max(h[2], y0 + dado), h[3]) for h in holes if h[3] > y0 + dado]; lo = [(h[0], h[1], h[2], min(h[3], y0 + dado)) for h in holes if h[2] < y0 + dado]; face(k, side, c, a0, a1, DADO, lo, y0=y0, y1=y0 + dado, lm=lm); face(k, side, c, a0, a1, WALL, up, y0=y0 + dado, y1=y1, lm=lm)
def pqN(k, x0, y0, x1, y1, z, mat, lm=36): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)          # on a north wall, facing south
def pqS(k, x0, y0, x1, y1, z, mat, lm=36): k.quad((x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)          # on a south wall, facing north
def tube2(k, x, y, z, on, ry=0, L_=1.2):
    with k.at(x, y, z, ry=ry): k.box(-L_ / 2, 0, -.035, L_ / 2, .06, .035, 'pl#e8e8e2', lm=0); k.tube([(-L_ / 2 + .03, -.02, 0), (L_ / 2 - .03, -.02, 0)], .014, on, n=8); k.lamp(on, 2, (-L_ / 2 + .03, -.02, 0), (L_ - .06, 0, 0), r=.014)
def steelwin(k, x0, x1, y0, y1, z, m=1.05, c='pl#dfe3dc', openings=()):
    """a long window of steel bars and panes, a row of small ones above"""
    b = lambda *q: k.box(*q, c, lm=0); n = max(1, int(round((x1 - x0) / m))); w = (x1 - x0) / n; yt = y1 - .55
    for y in (y0, yt, y1 - .05): b(x0, y, z - .025, x1, y + .05, z + .025)
    for i in range(n + 1): b(x0 + i * w - .025, y0, z - .025, x0 + i * w + .025, y1, z + .025)
    for i in range(n): k.quad((x0 + i * w, y0, z), (x0 + (i + 1) * w, y0, z), (x0 + (i + 1) * w, y1, z), (x0 + i * w, y1, z), 'pane', lm=0); b(x0 + (i + .5) * w - .012, y0, z - .015, x0 + (i + .5) * w + .012, yt, z + .015)
def leaf(k, w, h, mesh=True):
    """a painted leaf, hinge at x 0: panel below, a glazed light above"""
    c = WOOD; s = .09; b = lambda *q: k.box(*q, c, r=.004); b(0, 0, -.02, s, h, .02); b(w - s, 0, -.02, w, h, .02); b(s, 0, -.02, w - s, .16, .02); b(s, .92, -.02, w - s, 1.04, .02); b(s, h - .1, -.02, w - s, h, .02); k.box(s, .16, -.008, w - s, .92, .008, c, lm=20); k.quad((s, 1.04, 0), (w - s, 1.04, 0), (w - s, h - .1, 0), (s, h - .1, 0), 'milk', lm=16, two=True); k.box(w - .05, .98, .02, w - .03, 1.10, .05, 'chrome', lm=0)
def doorway(k, x, side, sign=None, open_=False, w=1.5, h=DOOR):
    """a double door in the corridor's wall. side: -1 north, 1 south"""
    z0, z1 = (NZ1, 0) if side < 0 else (CW, SZ0); zc = 0 if side < 0 else CW; f = 'pl#aab8a4'
    for a, b in ((x - w / 2 - .07, x - w / 2), (x + w / 2, x + w / 2 + .07)): k.box(a, 0, z0 - .02, b, h + .07, z1 + .02, WOOD, r=.004)
    k.box(x - w / 2 - .07, h, z0 - .02, x + w / 2 + .07, h + .07, z1 + .02, WOOD, r=.004)
    if not open_:
        for s in (-1, 1):
            with k.at(x + s * w / 2, .005, (z0 + z1) / 2, ry=0 if s < 0 else 180): leaf(k, w / 2 - .003, h - .01)
        k.solid((x - w / 2, 0, z0), (x + w / 2, h, z1))
    else:
        for s in (-1, 1):
            with k.at(x + s * (w / 2 - .02), .005, z0 - .01 if side < 0 else z1 + .01, ry=(88 if s < 0 else 92) * (1 if side < 0 else -1)): leaf(k, w / 2 - .003, h - .01)
            q = sorted((z0 - .01 if side < 0 else z1 + .01, (z0 - .01 if side < 0 else z1 + .01) + side * w / 2)); k.solid((x + s * w / 2 - .06, 0, q[0]), (x + s * w / 2 + .06, h, q[1]))
    if sign:
        m, sw, sh = sign; y = h + .16
        if side < 0: k.box(x - sw / 2 - .02, y - .02, .0, x + sw / 2 + .02, y + sh + .02, .03, 'pl#2a5a7a', skip='z', lm=0); pqN(k, x - sw / 2, y, x + sw / 2, y + sh, .032, m)
        else: k.box(x - sw / 2 - .02, y - .02, CW - .03, x + sw / 2 + .02, y + sh + .02, CW, 'pl#6a5a3a', skip='Z', lm=0); pqS(k, x - sw / 2, y, x + sw / 2, y + sh, CW - .032, m)
def framed_(k, x, y, w, h, side, i, frame_='sofawood'):
    z = 0 if side < 0 else CW; s = 1 if side < 0 else -1; k.box(x - w / 2 - .03, y - .03, *sorted((z, z + s * .022))[:1], x + w / 2 + .03, y + h + .03, sorted((z, z + s * .022))[1], frame_, r=.004, skip='z' if s > 0 else 'Z', lm=0); (pqN if side < 0 else pqS)(k, x - w / 2, y, x + w / 2, y + h, z + s * .024, f'c_draw{i % 8}', 60)
def corridor(k, p):
    dn = [(4.0, ('c_covua', .9, .28), False), (13.0, ('c_dan', .9, .28), False), (30.5, ('c_mythuat', 1.5, .44), True)]; ds = [(2.4, ('c_dan', .9, .28), False), (15.0, ('c_bongban', 1.9, .42), True), (28.6, ('c_mua', .9, .28), False)]
    hole = lambda q: [(x - .75, x + .75, 0, DOOR) for x, *_ in q]; vents = lambda q, a: [(x, x + 2.2, 2.45, 2.95) for x in a]
    vn = [6.2, 9.2, 16., 22., 25.4]; vs = [5.2, 8.6, 18.4, 21.6, 24.8, 31.6]
    floor(k, (0, 0, L, CW), 'terr'); ceil(k, (0, 0, L, CW), 'pt#efeee4', H, lm=20); fw(k, 'S', 0, 0, SX, hole(dn) + vents(0, vn)); fw(k, 'N', CW, 0, L, hole(ds) + vents(0, vs)); fw(k, 'E', 0, 0, CW, [(.5, 2.1, .95, 2.75)]); fw(k, 'W', L, 0, CW, [(.5, 2.1, .95, 2.75)])
    for a in vn: reveal(k, 'x', NZ1, 0, (a, a + 2.2, 2.45, 2.95), WALL, door=False); [k.box(a + i * .55 - .02, 2.45, -.12, a + i * .55 + .02, 2.95, -.08, WOOD, lm=0) for i in range(5)]
    for a in vs: reveal(k, 'x', CW, SZ0, (a, a + 2.2, 2.45, 2.95), WALL, door=False); [k.box(a + i * .55 - .02, 2.45, CW + .08, a + i * .55 + .02, 2.95, CW + .12, WOOD, lm=0) for i in range(5)]
    for x, s, o in dn: reveal(k, 'x', NZ1, 0, (x - .75, x + .75, 0, DOOR), WALL); floor(k, (x - .75, NZ1, x + .75, 0), 'terr'); doorway(k, x, -1, s, o)
    for x, s, o in ds: reveal(k, 'x', CW, SZ0, (x - .75, x + .75, 0, DOOR), WALL); floor(k, (x - .75, CW, x + .75, SZ0), 'terr'); doorway(k, x, 1, s, o)
    for x in (0, L):                                                                       # a window at either end
        s = 1 if x == 0 else -1; k.at(0, 0, 0)
        for z in (.5, 1.28, 2.06): k.box(x - .03, .95, z, x + .03, 2.75, z + .04, 'pl#dfe3dc', lm=0)
        for y in (.95, 2.1, 2.71): k.box(x - .03, y, .5, x + .03, y + .04, 2.1, 'pl#dfe3dc', lm=0)
        k.quad((x, .95, .5), (x, .95, 2.1), (x, 2.75, 2.1), (x, 2.75, .5), 'pane', lm=0)
    k.solid((-.3, 0, 0), (0, H, CW)); k.solid((L, 0, NZ0), (L + .3, H, CW)); a = 0
    for x0, x1 in ((0, 3.25), (4.75, 12.25), (13.75, 29.75), (31.25, SX)): k.solid((x0, 0, NZ1), (x1, H, 0))
    for x0, x1 in ((0, 1.65), (3.15, 14.25), (15.75, 27.85), (29.35, L)): k.solid((x0, 0, CW), (x1, H, SZ0))
    [k.box(x0, 0, 0, x1, .11, .012, 'mt#6a6458', skip='zy', lm=20) for x0, x1 in ((0, 3.18), (4.82, 12.18), (13.82, 29.68), (31.32, SX))]; [k.box(x0, 0, CW - .012, x1, .11, CW, 'mt#6a6458', skip='Zy', lm=20) for x0, x1 in ((0, 1.58), (3.22, 14.18), (15.82, 27.78), (29.42, L))]
    # what hangs there: drawings in frames, the notice board; plants on the floor
    for i, x in enumerate((6.6, 8.0, 9.4, 10.8, 15.4, 17.0, 18.6, 20.2, 21.8, 23.4, 25.0, 26.6)): framed_(k, x, 1.42 + .05 * (i % 2), .62, .465, -1, i)
    for i, x in enumerate((17.4, 19.0, 20.6, 22.2, 23.8, 25.4)): framed_(k, x, 1.45, .62, .465, 1, i + 3)
    pqS(k, 5.2, 1.28, 7.6, 2.30, CW - .03, 'c_notice', 60); k.box(5.16, 1.24, CW - .028, 7.64, 2.34, CW, 'sofawood', r=.005, skip='Z', lm=0)
    for x, z, h in ((.5, .45, 1.1), (.5, 2.15, .9), (35.4, 2.2, 1.2), (12.0, 2.25, .8)):
        with k.at(x, 0, z): k.lathe([(.11, 0), (.16, .26), (.175, .27), (.15, .27)], 'mt#a85a3a', 20); k.disc(.15, .25, 'mt#4a3a2a', 18); k.solid((-.17, 0, -.17), (.17, .5, .17))
        r = np.random.default_rng(int(x * 7 + z)); P, N = plants.blob(r, 26, (x, .28 + h * .5, z), (.24, h * .45, .24), .4); plants.cards(k, P, N, .42, 'long' if x > 1 else 'broad', r)
    for x, z in ((10.0, 2.32), (26.6, 2.32)):                                              # benches along the wall
        k.box(x - .9, .42, z - .17, x + .9, .455, z + .17, 'honey', r=.006, grain='x'); [k.box(x + s * .75 - .03, 0, z - .14, x + s * .75 + .03, .42, z + .14, 'honey', r=.004, grain='y') for s in (-1, 1)]; k.solid((x - .9, 0, z - .17), (x + .9, .46, z + .17))
    [tube2(k, x, H - .08, CW / 2, 'tubec') for x in (4, 11, 18, 25, 32)]
    with k.at(33.4, 2.42, .0): wallclock(k, .15)
def art(k, p):
    """the drawing room: easels before a still life, the light through the screen"""
    x0, x1 = ART; z0, z1 = NZ0, NZ1; floor(k, (x0, z0, x1, z1), 'terr'); ceil(k, (x0, z0, x1, z1), 'pt#efeee4', H, lm=20); hn = [(a, a + 2.2, 2.45, 2.95) for a in (22., 25.4)]; fw(k, 'N', z1, x0, x1, [(29.75, 31.25, 0, DOOR)] + hn); fw(k, 'E', x0, z0, z1); fw(k, 'W', x1, z0, z1); fw(k, 'S', z0, x0, x1, [(x0 + .3, x1 - .3, .9, 2.95)]); reveal(k, 'x', z0 - .2, z0, (x0 + .3, x1 - .3, .9, 2.95), WALL, door=False); steelwin(k, x0 + .3, x1 - .3, .9, 2.95, z0 - .1)
    for b in ((x0 - .2, 0, z0, x0, H, z1), (x1, 0, z0, x1 + .2, H, z1), (x0, 0, z0 - .3, x1, H, z0)): k.solid(b[:3], b[3:])
    # the still life on its box under a cloth
    cx, cz = 24.0, -3.1; k.box(cx - .55, 0, cz - .4, cx + .55, .78, cz + .4, 'cl#b9b4a6', r=.02); k.box(cx - .60, .78, cz - .44, cx + .60, .80, cz + .44, 'linen', r=.008); k.solid((cx - .6, 0, cz - .45), (cx + .6, .8, cz + .45)); pl = 'mt#f2f0e8'
    with k.at(cx - .28, .80, cz - .1): vase(k, .34, .10, '4a6a8a')
    k.box(cx - .02, .80, cz - .22, cx + .20, 1.02, cz, pl, r=.004); k.ball(cx + .05, .89, cz + .22, .09, pl, 22, 14); k.cyl((cx + .38, .80, cz + .05), (cx + .38, 1.12, cz + .05), .12, pl, r1=.001, n=24); [k.ball(cx - .30 + i * .10, .845, cz + .24 + .03 * (i % 2), .045, 'gl#' + c, 14, 10) for i, c in enumerate(('d8402a', 'e8a02a', '7aa83a'))]
    # easels round it in two bows, a stool before each
    def easel(x, z, i, h=1.0):
        a = math.degrees(math.atan2(cx - x, cz - z))
        with k.at(x, 0, z, ry=a + 180):                                                    # its board looks away from the still life, at whoever draws
            w = 'pine'; [k.tube([(s * .30, 0, .16), (s * .05, 1.45, -.04)], .013, w, n=6) for s in (-1, 1)]; k.tube([(0, 1.42, -.05), (0, 0, -.42)], .013, w, n=6); k.box(-.30, .58, .06, .30, .61, .15, w, r=.004)
            with k.at(0, .61, .10, rx=-8): k.box(-.26, 0, -.008, .26, .40, .004, 'pa#c9b18a', lm=20); k.quad((-.24, .02, .006), (.24, .02, .006), (.24, .38, .006), (-.24, .38, .006), f'c_draw{i % 8}', [[0, 0], [1, 0], [1, 1], [0, 1]], 60)
            k.solid((-.3, 0, -.4), (.3, 1.4, .2))
        sx, sz = x + (x - cx) / math.hypot(x - cx, z - cz) * .62, z + (z - cz) / math.hypot(x - cx, z - cz) * .62
        with k.at(sx, 0, sz, ry=i * 31): k.box(-.15, .36, -.15, .15, .385, .15, 'honey', r=.006); [k.box(s * .12 - .015, 0, t * .12 - .015, s * .12 + .015, .36, t * .12 + .015, 'honey', lm=0) for s in (-1, 1) for t in (-1, 1)]; k.solid((-.15, 0, -.15), (.15, .38, .15))
    n = 0
    for R, As in ((2.0, (20, 62, 104, 146)), (3.35, (52, 74, 96, 118))):
        for a in As: x, z = cx + R * math.sin(math.radians(a)), cz + R * math.cos(math.radians(a)); n += 1; easel(x, z, n) if z0 + .9 < z < z1 - .75 and x < x1 - .6 else None
    # drawings pinned along the walls, a shelf with plaster shapes, a cupboard for paints
    for i in range(7): z = z0 + .55 + i * .82; k.quad((x0 + .008, 1.45, z + .5), (x0 + .008, 1.45, z), (x0 + .008, 1.82, z), (x0 + .008, 1.82, z + .5), f'c_draw{(i * 3) % 8}', [[0, 0], [1, 0], [1, 1], [0, 1]], 50); k.quad((x0 + .008, 1.95, z + .54), (x0 + .008, 1.95, z + .04), (x0 + .008, 2.32, z + .04), (x0 + .008, 2.32, z + .54), f'c_draw{(i * 5 + 2) % 8}', [[0, 0], [1, 0], [1, 1], [0, 1]], 50)
    for i in range(6): pqS(k, 26.0 + i * .60, 1.45, 26.5 + i * .60, 1.825, z1 - .008, f'c_draw{(i + 4) % 8}', 50)
    with east(k, x1 - .01, -3.4): k.box(-1.1, 0, 0, 1.1, .85, .42, 'honey', r=.006, grain='x'); k.box(-1.14, .85, 0, 1.14, .88, .46, 'honey', r=.006, grain='x'); [k.box(-1.06 + i * .54, .08, .42, -.56 + i * .54, .80, .43, 'pine', r=.004, grain='y') for i in range(4)]; [k.lathe([(.05, .88), (.045, 1.0), (.04, 1.0)], 'pl#' + c, 14) if False else None for c in ('a',)]; k.solid((-1.14, 0, 0), (1.14, .9, .46))
    for i, (z, c) in enumerate(((-4.3, 'd8402a'), (-4.05, '3a6ad0'), (-3.8, 'e8c02a'), (-3.55, '3f9a4a'), (-3.2, 'f2f0e8'))):
        with k.at(x1 - .24, .88, z): jar(k, .16, .055, 'dfe6e2', c) if i < 4 else k.box(-.1, 0, -.1, .1, .2, .1, pl, r=.004)
    with k.at(x1 - .02, 1.2, -5.2, ry=-90): k.box(-.6, 0, 0, .6, .9, .025, 'mt#24463a', r=.004); k.box(-.64, -.04, 0, .64, -.0, .05, 'honey', lm=0)
    [tube2(k, x, H - .08, z, 'tuber') for x in (22.6, 26.5, 30.4) for z in (-4.4, -2.0)]
def pong(k, p):
    x0, x1 = PONG; z0, z1 = SZ0, SZ1; floor(k, (x0, z0, x1, z1), 'terr'); ceil(k, (x0, z0, x1, z1), 'pt#efeee4', H, lm=20); hs = [(a, a + 2.2, 2.45, 2.95) for a in (8.6, 18.4, 21.6)]; fw(k, 'S', z0, x0, x1, [(14.25, 15.75, 0, DOOR)] + hs); fw(k, 'E', x0, z0, z1); fw(k, 'W', x1, z0, z1); fw(k, 'N', z1, x0, x1, [(x0 + .3, x1 - .3, 1.0, 2.95)]); reveal(k, 'x', z1, z1 + .2, (x0 + .3, x1 - .3, 1.0, 2.95), WALL, door=False); steelwin(k, x0 + .3, x1 - .3, 1.0, 2.95, z1 + .1)
    for b in ((x0 - .2, 0, z0, x0, H, z1), (x1, 0, z0, x1 + .2, H, z1), (x0, 0, z1, x1, H, z1 + .3)): k.solid(b[:3], b[3:])
    for i, x in enumerate((8.2, 11.4, 18.4, 21.6)):
        with k.at(x, 0, (z0 + z1) / 2 + .05):
            g = 'gl#1f5a44' if i % 3 else 'gl#24507a'; k.box(-.7625, .735, -1.37, .7625, .76, 1.37, g, r=.004, lm=30); w = 'mt#f2f2ea'; [k.box(s * .7625 - (.02 if s > 0 else 0), .7602, -1.37, s * .7625 + (.02 if s < 0 else 0), .7612, 1.37, w, skip='y', lm=0) for s in (-1, 1)]; [k.box(-.7625, .7602, t * 1.37 - (.02 if t > 0 else 0), .7625, .7612, t * 1.37 + (.02 if t < 0 else 0), w, skip='y', lm=0) for t in (-1, 1)]; k.box(-.0015, .7602, -1.37, .0015, .7611, 1.37, w, skip='y', lm=0)
            k.box(-.70, .66, -1.30, .70, .735, 1.30, 'pl#2a2c2a', skip='Y', lm=0); [k.box(s * .55 - .02, 0, t * .95 - .02, s * .55 + .02, .68, t * .95 + .02, 'iron', lm=0) for s in (-1, 1) for t in (-1, 1)]; [k.tube([(s * .55, .15, -.95), (s * .55, .15, .95)], .012, 'iron', n=5) for s in (-1, 1)]
            k.quad((-.90, .765, 0), (.90, .765, 0), (.90, .905, 0), (-.90, .905, 0), 'netm', [[0, 0], [18, 0], [18, 1.4], [0, 1.4]], 0, two=True); k.box(-.90, .895, -.006, .90, .912, .006, w, lm=0); [k.box(s * .90 - .012, .70, -.012, s * .90 + .012, .915, .012, 'iron', lm=0) for s in (-1, 1)]
            for a, b, c in ((-.3, .9, 'c8281e'), (.35, -1.0, '1a1a1c')):                    # a bat left at either end
                with k.at(a, .765, b, ry=35 * (1 + i)): k.lathe([(.001, 0), (.075, 0), (.077, .006), (.075, .012), (.001, .012)], 'mt#' + c, 20); k.box(-.012, 0, .07, .012, .02, .17, 'pine', r=.004, lm=0)
            k.ball(.12, .78, .5, .02, 'gl#f4f0e6', 12, 8); k.solid((-.78, 0, -1.4), (.78, .78, 1.4))
    k.box(x0 + .02, 0, z1 - 1.3, x0 + .55, .9, z1 - .2, 'honey', r=.006); k.solid((x0, 0, z1 - 1.3), (x0 + .55, .9, z1 - .2))
    for i in range(3):
        with k.at(x0 + .28, .9, z1 - 1.1 + i * .34): k.lathe([(.05, 0), (.05, .02), (.015, .04), (.012, .10), (.05, .16), (.06, .24), (.052, .24)], 'goldt', 18)
    M['goldt'] = dict(color='#d0a040', rough=.25, metal=1.)
    pqN(k, 16.6, 2.28 - .2, 19.0, 2.68 - .28, z0 + .02, 'c_banner', 40) if False else k.quad((x1 - .02, 2.1, 4.2), (x1 - .02, 2.1, 7.6), (x1 - .02, 2.53, 7.6), (x1 - .02, 2.53, 4.2), 'c_banner', [[0, 0], [1, 0], [1, 1], [0, 1]], 40)
    for x in (12.8, 16.9): k.box(x - .8, .40, z0 + .10, x + .8, .435, z0 + .42, 'honey', r=.006, grain='x'); [k.box(x + s * .65 - .03, 0, z0 + .13, x + s * .65 + .03, .40, z0 + .39, 'honey', lm=0) for s in (-1, 1)]; k.solid((x - .8, 0, z0 + .1), (x + .8, .45, z0 + .42))
    r = np.random.default_rng(6)
    with k.at(16.9, .435, z0 + .26): k.lathe([(.10, 0), (.13, .16), (.12, .16)], 'pl#e8c23a', 18); [k.ball(r.uniform(-.08, .08), .12 + r.uniform(0, .05), r.uniform(-.08, .08), .02, 'gl#' + ('f4f0e6' if i % 3 else 'f0a040'), 10, 7) for i in range(16)]
    for x in (13.6, 16.2):
        with k.at(x, H, 5.9): ceilfan(k, 'quat%d' % (1 if x < 15 else 2))
    [tube2(k, x, H - .08, z, 'tubep', 90) for x in (9.8, 13.2, 16.6, 20.0, 22.8) for z in (4.6, 7.1)]
M['netm'] = dict(map='covermesh', color='#2a4a3a', tile=[1, 1], rough=.9, two=True, alpha='cut')
def ceilfan(k, name, c='c9d6cc'):
    k.lathe([(.02, -.02), (.06, -.06), (.062, 0)], 'pl#' + c, 18); k.cyl((0, -.40, 0), (0, -.03, 0), .012, 'pl#' + c, n=8); k.lathe([(.001, -.60), (.09, -.595), (.13, -.54), (.13, -.48), (.09, -.44), (.03, -.41), (.02, -.38)], 'pl#' + c, 24)
    with k.moving(name, 0, -.49, 0, kind='spin'):
        for i in range(3):
            with k.at(0, -.49, 0, ry=i * 120): k.box(.10, -.004, -.02, .24, .004, .02, 'pl#' + c, lm=0); P = np.array([[(.20 + .50 * u, .010 + .028 * (v - .5), (v - .5) * (.13 + .02 * u)) for u in np.linspace(0, 1, 6)] for v in (1, 0)]); k.net(P, 'pl#' + c, lm=0, two=True)
def stairs(k, p):
    """the stair at the east end: dark terrazzo steps, flat white rails under a wooden hand-rail, the screen all up its north side"""
    x0, x1 = SX, L; z0, z1 = NZ0, 0; lo, hi = DOWN, H + 3.4
    fw(k, 'W', x1, z0, z1, y0=0, y1=hi); face(k, 'W', x1, z0, CW, WALL, [(.3, 2.2, lo, lo + 2.3)], y0=lo, y1=0); face(k, 'E', x0, z0, z1, WALL, y0=lo, y1=0); fw(k, 'E', x0, z0, z1, y0=0, y1=hi); ceil(k, (x0, z0, x1, z1), 'pt#efeee4', hi, lm=16)
    face(k, 'N', z1 - .001, x0, x1, WALL, y0=H, y1=hi, lm=16); face(k, 'N', CW, x0, x1, WALL, y0=lo, y1=0); face(k, 'E', x0, z1, CW, WALL, y0=lo, y1=0); floor(k, (x0, z0, x1, CW), 'terr', lo); ceil(k, (x0, ZT, x1, CW), 'pt#e6e4d8', -.22, lm=16); k.box(x0, -.22, ZT, x1, -.0005, ZT + .001, 'step', skip='xXyYZ', lm=16); floor(k, (x0, ZT, x1, 0), 'terr')
    # north: posts and panes, the screen before them
    for y0, y1 in ((lo + .2, -.35), (.15, H - .3), (H + .1, hi - .2)): steelwin(k, x0 + .1, x1 - .1, y0, y1, z0 - .05)
    for y0, y1 in ((lo, lo + .2), (-.35, .15), (H - .3, H + .1), (hi - .2, hi)): face(k, 'S', z0, x0, x1, WALL, y0=y0, y1=y1, lm=16); k.box(x0, y0, z0 - .2, x1, y1, z0 - .001, WALL, skip='Zxz', lm=8)
    def flight(xa, xb, z, y, d, n=N):
        """n steps from (z, y), going north (d -1) or south; up: +1"""
        dz, up = d; P = [(z, y)]
        for i in range(n): P += [(z + dz * i * RUN, y + up * (i + (1 if up > 0 else 0)) * RISE), (z + dz * (i + 1) * RUN, y + up * (i + (1 if up > 0 else 0)) * RISE)] if up > 0 else [(z + dz * i * RUN, y - (i + 1) * RISE), (z + dz * (i + 1) * RUN, y - (i + 1) * RISE)]
        for i in range(n):
            a, b = sorted((z + dz * i * RUN, z + dz * (i + 1) * RUN)); yt = y + (i + 1) * RISE if up > 0 else y - (i + 1) * RISE; k.box(xa, yt - .04, a - .01, xb, yt, b + .01, 'step', r=.006, lm=24); k.box(xa + .01, yt - RISE if up > 0 else yt, (z + dz * i * RUN) - .006, xb - .01, yt - .03 if up > 0 else yt + RISE - .03, (z + dz * i * RUN) + .006, 'step', lm=16)
        ze, ye = z + dz * n * RUN, y + up * n * RISE; q = .34; a, b = (z, y - q), (ze, ye - q); k.quad(*([(xa, a[1], a[0]), (xb, a[1], a[0]), (xb, b[1], b[0]), (xa, b[1], b[0])]), 'pt#e2dfd2', lm=16, two=True)
        for x in (xa, xb): k.add([(x, a[1], a[0]), (x, b[1], b[0]), (x, ye, ze), (x, y, z)], [[1 if x == xb else -1, 0, 0]] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]], 'pt#e2dfd2', lm=0); k.add([(x, a[1], a[0]), (x, b[1], b[0]), (x, ye, ze), (x, y, z)], [[-1 if x == xb else 1, 0, 0]] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 2, 1], [0, 3, 2]], 'pt#e2dfd2', lm=0)
    flight(XA, XB, ZT, 0, (-1, -1)); flight(XC, XD, ZL, -1.8, (1, -1)); flight(XC, XD, ZT, 0, (-1, 1)); flight(XA, XB, ZL, 1.8, (1, 1))
    for y in (-1.8, 1.8): k.box(x0, y - .16, z0, x1, y, ZL, 'step', skip='xXz', lm=24)
    # rails up the well between the flights
    def rail(x, za, ya, zb, yb):
        [k.tube([(x, ya + h, za), (x, yb + h, zb)], .011, 'pl#e6e6de', n=6) for h in (.25, .45, .65)]; beam(k, (x, ya + .90, za), (x, yb + .90, zb), .06, .05, 'honey', r=.012, lm=0); n = 5; [k.cyl((x, ya + (yb - ya) * i / n, za + (zb - za) * i / n), (x, ya + (yb - ya) * i / n + .88, za + (zb - za) * i / n), .012, 'pl#e6e6de', n=6) for i in range(n + 1)]
    rail(XB + .03, ZT, 0, ZL, -1.8); rail(XC - .03, ZL, -1.8, ZT, -3.6); rail(XC - .03, ZT, 0, ZL, 1.8); rail(XB + .03, ZL, 1.8, ZT, 3.6)
    for q in (XB + .02, XC - .02): k.solid((q - .06, DOWN, ZL), (q + .06, 3, ZT))
    # the way further up is shut by a low iron gate
    with k.at(XC, 0, ZT + .12): [k.box(0, y, -.012, XD - XC, y + .03, .012, 'pl#5f8a72', lm=0) for y in (.08, .92)]; [k.cyl((i * .13 + .06, .09, 0), (i * .13 + .06, .93, 0), .008, 'pl#5f8a72', n=6) for i in range(20)]
    k.solid((XC - .05, 0, ZT - .05), (XD + .2, 1.4, ZT + .18)); k.solid((x0 - .2, DOWN, z0), (x0, -.3, CW)); k.solid((x0, DOWN, z0 - .3), (x1, H, z0)); k.solid((x0 - .2, 0, z0), (x0, H, NZ1)); k.solid((x1, DOWN, z0), (x1 + .3, -.3, .3)); k.solid((x1, DOWN, 2.2), (x1 + .3, -.3, CW)); k.solid((x0, DOWN, CW), (x1, -.3, CW + .3)); k.solid((XA - .2, DOWN, ZT - .02), (XB, -1.9, ZT + .02))
    # the door to the terrace, its two leaves folded back
    reveal(k, 'z', x1, x1 + .2, (.3, 2.2, lo, lo + 2.3), WALL) if False else None
    for s, z in ((1, .3), (-1, 2.2)):
        with k.at(x1 - .02, lo + .005, z, ry=180 if s > 0 else 180): leaf(k, .92, 2.27)
        k.solid((x1 - .96, lo, z - .05), (x1, lo + 2.2, z + .05))
    k.quad((x1 + .9, lo - .5, -.6), (x1 + .9, lo - .5, 3.2), (x1 + .9, lo + 3, 3.2), (x1 + .9, lo + 3, -.6), 'daylight', lm=0); k.lamp('day', 1, (x1 + .02, lo + .05, .35), (0, 0, 1.8), (0, 2.2, 0)) if False else k.lamp('day', 1, (x1 + .02, lo + .05, 2.15), (0, 0, -1.8), (0, 2.2, 0)); k.solid((x1 + .25, lo, .2), (x1 + .4, lo + 2.3, 2.3))
    [tube2(k, x, y, 1.2, 'tubes') for x, y in ((39, -.32), (39, H - .08))]
    with k.at(37.0, lo, 2.2): k.lathe([(.11, 0), (.16, .26), (.175, .27), (.15, .27)], 'mt#a85a3a', 20)
    r = np.random.default_rng(3); P, N_ = plants.blob(r, 24, (37.0, lo + .75, 2.2), (.24, .4, .24), .4); plants.cards(k, P, N_, .42, 'long', r)
M['daylight'] = dict(color='#ffffff', rough=1., emi=(1., .98, .93), lamp='day')
CELL = (.42, .605)                                                                        # the screen's cells (pics.py: screen): every other column half a step aside
def openings(x0, x1, y0, y1):
    """the screen's holes with their middles in that part of it, as outlines anticlockwise seen from inside"""
    a, b = CELL; u, v = a * .27, b * .39; S = ((-.55, -1), (.55, -1), (1, -.45), (1, .45), (.55, 1), (-.55, 1), (-1, .45), (-1, -.45)); out = []
    for i in range(int(x0 / a) - 1, int(x1 / a) + 2):
        for j in range(int(y0 / b) - 2, int(y1 / b) + 2):
            x, y = (i + .5) * a, (j + .5 - (i % 2) * .5) * b
            if x0 < x < x1 and y0 < y < y1: out.append([(x + p * u, y + q * v) for p, q in S])
    return out
def band(k, c, r, a0, a1, t0, t1, mat, n=28):
    """what lies out there, one picture bent round the point c: from heading a0 to a1, from slope t0 to t1"""
    A = np.radians(np.linspace(a0, a1, n + 1)); P = [(c[0] + r * math.sin(a), c[1] + r * t, c[2] - r * math.cos(a)) for t in (t0, t1) for a in A]; N = [(-math.sin(a), 0, math.cos(a)) for t in (0, 1) for a in A]; U = [(i / n, t) for t in (0, 1) for i in range(n + 1)]
    k.add(P, N, U, [q for i in range(n) for q in ((i, i + 1, i + n + 2), (i, i + n + 2, i + n + 1))], mat, lm=0)
for _n in ('c_south', 'c_north'): M[_n] = dict(map=_n, color='#000000', emap=_n, emi=(1., 1., 1.), lamp='view', tile=[1, 1], clamp=True, rough=1., alpha='cut')
def outside(k, p):
    """the screen, a hand thick, its holes open right through where one looks out of them; beyond it the yard, beyond the south windows the
    neighbours (both are pictures of the city of this site, taken from here)"""
    z, z1 = -6.98, -7.10; k.quad((-1, -4.2, z), (L + .6, -4.2, z), (L + .6, H + 3.6, z), (-1, H + 3.6, z), 'screenw', [[-1, -4.2], [L + .6, -4.2], [L + .6, H + 3.6], [-1, H + 3.6]], 10)
    for r in ((ART[0] - .8, ART[1] + .8, .2, 3.6), (SX - .4, L + .4, DOWN - .3, H + 3.4)):
        for q in openings(*r):
            m = np.mean(q, 0)
            for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
                n = np.array([-(by - ay), bx - ax]); n = n / np.linalg.norm(n); k.add([(ax, ay, z), (bx, by, z), (bx, by, z1), (ax, ay, z1)], [(n[0], n[1], 0)] * 4, [(0, 0), (1, 0), (1, .12), (0, .12)], [[0, 1, 2], [0, 2, 3]] if n @ (m - (ax, ay)) > 0 else [[0, 2, 1], [0, 3, 2]], 'pt#ece9e0', lm=0)
    band(k, (15., 1.5, 13.), 28., 100, 260, -.467, .40, 'c_south'); band(k, (30., 1.5, -8.), 28., -85, 85, -.467, .40, 'c_north')
def cung(p, parts=None): k = Kit(lm=28); [f(k, p) for f in (parts or (corridor, art, pong, stairs, outside))]; return k
def made(p):
    m = cung(p).done(); P, N_, T = m['P'], m['N'], m['T']; g = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); b = (g * N_[T].mean(1)).sum(1) < -1e-9; T[b] = T[b][:, ::-1]; return m
def portals():
    """the open side of the screen, the south windows and the sky over the trees there, the corridor's two ends"""
    return [[-2, -5, -8.4, 46, 0, 0, 0, 12.4, 0], [6.2, .9, 9.6, 17.8, 0, 0, 0, 2.2, 0], [-14, -6, 36, 70, 0, 0, 0, 24, 0], [-14, 16, 9.4, 70, 0, 0, 0, 0, 27], [-1.2, .7, .2, 0, 2.3, 0, 0, 0, 2.2], [43.2, .7, .2, 0, 2.3, 0, 0, 0, 2.2]]
