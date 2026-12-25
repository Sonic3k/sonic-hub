"""Trường tiểu học Nguyễn Bá Ngọc, the old campus at the end of ngõ 294 Đội Cấn, in its own metres: x to the east along the lane, z to the south, x 0 the front of the two-storey block, y 0 the yard (GATE metres below the lane's ground at the gate).
Out of: class pictures of 1997-2001 (the block, its rails and stair, the row with the pink roof, the stage, the trees, the horn), 20/11/2001 (gallery, tiles, stage), 1/3/2014 (gate, the yard seen through it), pictures from above 2000-2021 (plan, roofs, canopies, trees), press pictures of 2011-2020 (looked at and measured).
All of these hang in one ground plan (work: solve7, klass, bx4): what stands where was measured, not guessed, but for what README.md names.
era 98: 1990 to 2001, as in the class pictures; era 11: 2002 to 2011, tin on the block, red tiles in the yard, the light roof in its middle; era 14: from 2012 on, as on 1/3/2014"""
from common import *
import dinh as D_
from xe import cycle as xe_cycle
import common as _c, functools
leaf = functools.partial(_c.leaf, lean=True)                                    # (some three hundred leaves of doors and shutters stand here)
M['bangla'] = dict(M['leaves'], map='bangla', color='#ffffff', rough=.5)
OX, OZ, RY, GATE = -572.0, -86.4, 23.7, .13
# the ground that is mine, in the school's own metres: the block and its terrace, the village hall with its back wing, what stands behind the shrine and the old tree there, the lane to Đội Cấn
RING = [(-10.4, -3.2), (-1.0, -3.2), (-1.0, -14.2), (4.0, -14.2), (5.0, -20.6), (12.9, -20.6), (12.9, -15.9), (15.9, -15.9), (15.9, -20.4), (26.1, -20.4), (26.1, -12.0), (38.7, -12.0), (39.6, -25.), (40.6, -31.5), (45.6, -32.2), (45.4, -42.75), (50.5, -43.2), (51.9, -43.38), (56.1, -43.43), (58.4, -41.1), (58.4, -36.4), (61.7, -35.9), (67.4, -33.7), (67.7, -32.0), (70.4, -31.7), (71.0, -20.5), (69.3, -17.1), (62.8, -17.7), (61.0, .9), (59.2, 4.8), (59.2, 12.2), (48.0, 12.2), (48.0, 14.8), (26.7, 14.8), (26.7, 28.6), (24.9, 28.6), (24.9, 31), (17.8, 31), (17.8, 38.2), (13.2, 38.2), (13.2, 50.), (-.4, 50.), (-.4, 38.2), (-5.2, 38.2), (-5.2, 34.4), (-10.4, 34.4)]
# the same as the city sees it from 2003 on, when Đội Cấn is drawn by the city itself: at the street it ends a little inside its own floor, so that the city's ground runs in under it (engine/city/plot.js: lift)
RING03 = [p for p in RING if not (45.45 > p[0] > 45.35 or p in ((50.5, -43.2), (51.9, -43.38), (56.1, -43.43), (58.4, -41.1), (58.4, -36.4), (61.7, -35.9), (67.4, -33.7), (67.7, -32.0), (70.4, -31.7)))]
RING03[RING03.index((45.6, -32.2)) + 1:RING03.index((45.6, -32.2)) + 1] = [(45.45, -40.3), (45.9, -40.3), (45.9, -42.25), (50.5, -42.65), (51.4, -42.7), (51.4, -42.2), (56.3, -42.2), (57.9, -40.7), (57.9, -35.85), (61.5, -35.35), (67.0, -33.25), (67.35, -31.6), (70.4, -31.4)]
def here(k, **q): return k.at(OX, G0, OZ, ry=RY, **q)
Y0, Y1, Y2 = .30, 3.80, 7.62                                                     # ground floor, first floor, the roof slab's underside
HS, B0, B1, B2, B3, B4, RB = 2.86, 3.27, 3.90, 4.50, 4.67, 5.08, 7.43             # sunshade; the front's deep band; hoops, beam and wire of the rail; the roof beam's foot
ZN, ZS, W0, INN = -2.26, 26.75, -8.6, -2.05                                      # the block's ends, its back, the wall behind the galleries
POST = (-2.12, 1.45, 5.20, 8.95, 12.70, 16.45, 20.20, 23.35, 26.60)
ROOMS = ((ZN, 5.20), (5.20, 12.70), (12.70, 20.20), (20.20, 23.35)); SZ0, SZ1, SX0, SX1, SN = 21.05, 26.42, -1.16, -.10, 23.25       # classrooms from north to south; the stair's foot and head, its width; where the opening over it begins
def style(era): return {'98': dict(w='stucco#f3f0e8', trim='stucco#f3f0e8', in_='stucco#ece8dc', dado='mt#5f8f86', door='mt#d9cfae', rail='mt#4a7d58', base='concrete#b8b3a8', back='stucco#ece6d8'),
 '11': dict(w='stucco#dcb264', trim='stucco#efe6cc', in_='stucco#ece4c8', dado='mt#b9a878', door='mt#dccfa2', rail='mt#5a8a6a', base='concrete#ada598', back='stucco#d9ac58'),
 '14': dict(w='stucco#dda750', trim='stucco#f4efe2', in_='stucco#efe6c8', dado='mt#d2b068', door='mt#ddd0a2', rail='mt#e8e8e4', base='concrete#a89f92', back='stucco#dba44c')}[era]
def hooprail(k, L, y0, y1, mat, z=0):
    """the green iron rail: flat uprights, between each two a tall hoop with a small one in its foot, a thin bar down the middle"""
    n = max(1, round(L / .305)); s = L / n
    for i in range(n + 1): k.box(i * s - .013, y0, z - .004, i * s + .013, y1, z + .004, mat, lm=0)
    for y in (y0 + .05, y1 - .035): k.box(0, y - .006, z - .004, L, y + .006, z + .004, mat, lm=0)
    a = np.linspace(0, 2 * np.pi, 14, endpoint=False)
    for i in range(n):
        c = (i + .5) * s
        for rx, ry, yc in ((s * .47, .205, y0 + .262), (s * .27, .10, y0 + .157)): k.tube([(c + rx * np.cos(q), yc + ry * np.sin(q), z) for q in a], .0065, mat, n=4, closed=True, caps=False)
        k.box(c - .005, y0 + .055, z - .003, c + .005, y1 - .04, z + .003, mat, lm=0)
def railbars(k, L, y0, y1, mat, z=0):
    for y in np.linspace(y0 + .12, y1, 4): k.box(0, y - .02, z - .015, L, y + .02, z + .015, mat, lm=0)
    n = max(1, round(L / 1.2)); [k.box(i * L / n - .02, y0, z - .02, i * L / n + .02, y1, z + .02, mat, lm=0) for i in range(n + 1)]
def desk(k, seat=True, col='mt#a86f42'):
    """a bench-desk for two, all of a piece"""
    k.box(-.55, .66, -.20, .55, .69, .20, col, lm=6); k.box(-.52, .48, -.18, .52, .50, .16, col, lm=0)
    for s in (-1, 1): k.box(s * .50 - .02, 0, -.18, s * .50 + .02, .66, -.13, col, lm=0, skip='yY'); k.box(s * .50 - .02, 0, .13, s * .50 + .02, .66, .18, col, lm=0, skip='yY'); k.box(s * .50 - .02, .06, -.18, s * .50 + .02, .10, .62, col, lm=0); k.box(s * .50 - .02, 0, .56, s * .50 + .02, .38, .61, col, lm=0, skip='yY')
    if seat: k.box(-.55, .38, .38, .55, .41, .66, col, lm=6)
def room(k, x0, z0, x1, z1, y, S, SG, era, seed=1, full=True):
    """a classroom: x0 its back windows, x1 the gallery's wall; blackboard on the north end, desks facing it"""
    h = 3.3; k.quad((x0, y + .002, z1), (x1, y + .002, z1), (x1, y + .002, z0), (x0, y + .002, z0), 'gflower' if era == '98' else 'whitetile#d9d2c2', lm=5); k.quad((x0, y + h, z0), (x1, y + h, z0), (x1, y + h, z1), (x0, y + h, z1), 'stucco#efece2', lm=3)
    for (ax, az), (bx, bz) in (((x0, z0), (x1, z0)), ((x1, z1), (x0, z1))): L = abs(bx - ax); d = np.sign(bx - ax); k.panel((ax, y, az), (d, 0, 0), (0, 1, 0), L, 1.1, S['dado'], lm=4); k.panel((ax, y + 1.1, az), (d, 0, 0), (0, 1, 0), L, h - 1.1, S['in_'], lm=4)
    with k.at(x0, y, z1, ry=90):                                               # the back wall, windows with iron bars to the neighbours' side
        W = z1 - z0; H = [(.7, 1.0, 2.1, 2.6), (3.0, 1.0, 4.4, 2.6), (5.3, 1.0, 6.7, 2.6)] if W > 6 else [(.6, 1., 1.8, 2.4)]; wall(k, W, h, S['in_'], H, lm=4, depth=.14); [window(k, *q, z=-.12, n=2, rows=3, mat=S['door'], glass='gl#8fa0a0', grille='mt#2a4a3a') for q in H]
    if not full: return
    xm = (x0 + x1) / 2
    with k.at(xm, y, z0): blackboard(k, SG, era)
    with k.at(xm + 1.55, y, z0 + 1.0): teacher(k)
    r = np.random.default_rng(seed)
    for i in range(3):
        for j in range(5):
            with k.at(x0 + 1.05 + i * (x1 - x0 - 2.1) / 2 + r.normal(0, .02), y, z0 + 2.3 + j * .98 + r.normal(0, .03), ry=r.normal(0, 1.2)): desk(k)
    for i in (0, 1):                                                           # tubes and a fan
        with k.at(xm, y + h, z0 + 2.4 + i * 2.8): tubelight(k)
    with k.at(xm, y + h, z0 + 3.8): fan(k)
def blackboard(k, SG, era, t=2.30):
    """on a wall that looks toward +z, x 0 its middle: green, in a frame of wood, the date in chalk, over it the title of the five teachings"""
    k.box(-1.6, .85, .02, 1.6, 2.05, .05, 'mt#1f4a3a', lm=10); [k.box(*q, 'mt#8a5a34', lm=0) for q in ((-1.66, .80, .02, 1.66, .85, .07), (-1.66, 2.05, .02, 1.66, 2.10, .07), (-1.66, .85, .02, -1.6, 2.05, .07), (1.6, .85, .02, 1.66, 2.05, .07))]; k.box(-1.6, .78, .05, 1.6, .80, .13, 'mt#8a5a34', lm=0); SG.put(k, 'nam', -.75, t, .02, lm=10); SG.put(k, 'ngay' + era, -1.25, 1.86, .052, lm=0, thick=0)
def teacher(k): k.box(-.6, .72, -.3, .6, .76, .3, 'mt#8a5a34', lm=8); k.box(-.56, .1, -.27, .56, .72, -.24, 'mt#8a5a34', lm=4); [k.box(q - .03, 0, -.27, q + .03, .72, .27, 'mt#8a5a34', lm=0) for q in (-.55, .55)]
def tubelight(k): k.box(-.65, -.10, -.04, .65, -.03, .04, 'pl#e8e8e4', lm=0); k.box(-.6, -.135, -.018, .6, -.10, .018, 'tubes', lm=0); k.lamp('tube', 2, (0, -.14, 0), (.6, 0, 0), (0, 0, 0), .018, 0)
def rowroom(k, x0, x1, zf, zb, y, H, S, SG, era, seed):
    """a class-room of the tin-roofed rows from inside: x0 the end with the blackboard, zf the wall to the verandah with its holes H (x, y, x, y), zb the back; all of it guessed"""
    h, q, L, W = 2.54, .86, x1 - x0, zf - zb; r = np.random.default_rng(seed)
    for a, b, m in ((0, q, S['dado']), (q, h, S['in_'])):
        k.panel((x0, y + a, zb), (1, 0, 0), (0, 1, 0), L, b - a, m, lm=4); k.panel((x0, y + a, zf), (0, 0, -1), (0, 1, 0), W, b - a, m, lm=4); k.panel((x1, y + a, zb), (0, 0, 1), (0, 1, 0), W, b - a, m, lm=4)
        k.panel((x1, y + a, zf), (-1, 0, 0), (0, 1, 0), L, b - a, m, [(x1 - c, max(b_ - y - a, 0), x1 - a_, min(d - y - a, b - a)) for a_, b_, c, d in H if a_ > x0 and c < x1 and d - y > a and b_ - y < b], lm=5)
    with k.at(x0, y, (zf + zb) / 2, ry=90): blackboard(k, SG, era, 2.18)
    with k.at(x0 + 1.0, y, zb + .95, ry=90): teacher(k)
    n = int((L - 3.0) / 1.02) + 1
    for i in range(n):
        for j in range(3):
            with k.at(x0 + 2.25 + i * 1.02 + r.normal(0, .02), y, zb + W * (j + .5) / 3 + r.normal(0, .03), ry=90 + r.normal(0, 1.2)): desk(k)
    for t in (.32, .74):
        with k.at(x0 + L * t, y + h, (zf + zb) / 2, ry=90): tubelight(k)
    with k.at(x0 + L * .53, y + h, (zf + zb) / 2): fan(k)
def fan(k):
    k.cyl((0, -.45, 0), (0, 0, 0), .015, 'pl#e8e8e4', n=6); k.lathe([(1e-3, -.56), (.09, -.54), (.10, -.47), (.03, -.43)], 'pl#e8e8e4', 10); [k.box(.1, -.505, -.05, .62, -.497, .05, 'pl#e8e8e4', lm=0) if a == 0 else None for a in (0,)]; [_blade(k, a) for a in (0, 120, 240)]
def _blade(k, a):
    with k.at(0, -.5, 0, ry=a): k.box(.1, -.004, -.055, .62, .004, .055, 'pl#e8e8e4', lm=0)
def front(k, W, y, h, S, era, seed=1, doors=True, short=False):
    """the inner wall of one classroom's length, seen from the gallery: x along it from its south end; doors stand open, shutters with panes"""
    t = 2.42; H = [(.42, .9, 1.42, t), (1.85, 0, 2.80, t)] if short else [(.55, 0, 1.72, t), (2.30, .9, 3.52, t), (W - 3.35, .9, W - 2.13, t), (W - 1.75, 0, W - .58, t)]; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, h, S['w'], H, lm=9)
    for y0, y1, m in ((0, 1.1, S['dado']), (1.1, h, S['in_'])): k.panel((W, y0, -.16), (-1, 0, 0), (0, 1, 0), W, y1 - y0, m, [(W - c, max(b, y0) - y0, W - a, min(d, y1) - y0) for a, b, c, d in H], lm=6)                     # the same wall from inside the room
    for a, b, c, d in H:
        for q, s in (((a, b, 0), 1), ((c, b, 0), -1)): skin(k, [(q[0], b, 0), (q[0], b, -.16), (q[0], d, -.16), (q[0], d, 0)], None, (q[0] + 9 * s, b, 0), S['w'], 4)
        skin(k, [(a, d, 0), (c, d, 0), (c, d, -.16), (a, d, -.16)], None, (a, -9, 0), S['w'], 4); skin(k, [(a, b, 0), (c, b, 0), (c, b, -.16), (a, b, -.16)], None, (a, 99, 0), S['base'], 4); frame(k, a, b, c, d, -.02, .06, S['door'], d=.08, sill=b > 0)
        r = np.random.default_rng(seed + int(a * 10)); w = (c - a - .12) / 2
        if b > 0:                                                              # a window: iron worked in small shapes, two leaves with panes
            [k.cyl((x, b + .06, -.10), (x, d - .06, -.10), .008, 'mt#2c5642', n=4, caps=False) for x in np.linspace(a + .12, c - .12, 9)]; [k.box(a + .06, y_ - .012, -.108, c - .06, y_ + .012, -.092, 'mt#2c5642', lm=0) for y_ in (b + .38, b + .76, b + 1.14)]
            for q, sg in ((a + .06, 1), (c - .06, -1)):
                an = r.choice([-4, -4, -100, -158]) if era == '98' else r.choice([-3, -3, -3, -160])
                with k.at(q, b + .06, .015, ry=an if sg > 0 else 180 - an): leaf(k, w, d - b - .12, S['door'], panels=3, glass=3, gmat='gl#7f8f90' if era == '14' else 'mt#c9c0a4', lm=8)
        else:
            for q, sg in ((a + .06, 1), (c - .06, -1)):
                an = r.choice([-104, -150, -168]) if doors else -3
                with k.at(q, .02, .02, ry=an if sg > 0 else 180 - an): leaf(k, w, d - .10, S['door'], panels=4, glass=2, gmat='gl#6f8084' if era == '14' else 'mt#cfc6a8', lm=8)
def twostorey(k, SG, era):
    """the long block: its gallery to the yard on both floors, posts, a deep white band, a thin sunshade on fins, the rail in four parts"""
    S = style(era); X0 = -.27; gflr = 'oldcement#d8d2c6' if era == '98' else 'smallsq'
    # floors and ceilings: the plinth, the gallery upstairs with its opening over the stair, the roof's slab
    k.quad((W0, 0, ZN), (W0, 0, ZN), (W0, 0, ZN), (W0, 0, ZN), S['base']) if 0 else None
    flat(k, [(W0, ZN), (.05, ZN), (.05, ZS), (W0, ZS)], Y0, gflr, lm=6); k.box(.02, 0, ZN, .05, Y0, ZS, S['base'], skip='xyY', lm=6)
    st = 'oldcement#cfc8ba' if era == '98' else 'rtile#d8b0a0'
    for za, zb in ((2.2, 4.6), (9.6, 15.9), (19.0, 21.2)): k.box(.05, 0, za, .40, Y0 / 2, zb, st, skip='xy', lm=8)
    up = [(INN, ZN), (.05, ZN), (.05, SN), (SX0, SN), (SX0, SZ1), (.05, SZ1), (.05, 27.55), (INN, 27.55)]; flat(k, up, Y1, 'gflower', lm=12)
    lo = np.array(up, float); import mapbox_earcut as E; T = E.triangulate_float64(lo, np.array([len(lo)], np.uint32)).reshape(-1, 3).astype(int); P = np.stack([lo[:, 0], np.full(len(lo), Y1 - .13), lo[:, 1]], 1); q0, q1, q2 = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; sg = np.cross(q1 - q0, q2 - q0)[:, 1]; T[sg > 0] = T[sg > 0][:, ::-1]; k.add(P, np.tile([0, -1., 0], (len(P), 1)), lo, T, 'stucco#eeebe2', lo, 6)
    k.box(SX0 - .01, Y1 - .13, SN, SX0 + .0, Y1, SZ1, S['trim'], lm=0); k.box(SX0, Y1 - .13, SN - .02, .05, Y1, SN, S['trim'], lm=0)
    k.quad((INN, Y2, ZN), (.0, Y2, ZN), (.0, Y2, 26.7), (INN, Y2, 26.7), 'stucco#eeebe2', lm=5)
    for z in POST:
        if z < 23.: k.box(INN, Y1 - .42, z - .11, X0, Y1 - .13, z + .11, S['trim'], skip='Y', lm=6)
        k.box(INN, RB - .05, z - .11, X0, Y2, z + .11, S['trim'], skip='Y', lm=6)
    for y, h in ((Y0, Y1 - .13 - Y0), (Y1, Y2 - Y1)):
        for i, (za, zb) in enumerate(ROOMS):
            with k.at(INN, y, zb, ry=90): front(k, zb - za, y, h, S, era, seed=i + int(y * 7), short=i == 3)
            room(k, W0 + .2, za + .1, INN - .16, zb - .1, y, S, SG, era, seed=i, full=(y < 1 and i < 3) or (y > 1 and i in (0, 1)))
    # behind the stair: a closed store below, the gallery's back wall above, open to the terrace
    k.panel((INN, Y0, ZS), (0, 0, -1), (0, 1, 0), ZS - 23.35, Y1 - .13 - Y0, S['w'], [(1.0, 0, 1.9, 2.2)], lm=6)
    with k.at(INN - .05, Y0, ZS - 1.02, ry=90): leaf(k, .88, 2.18, S['door'], panels=4, lm=8)
    k.panel((INN, Y1, 26.62), (0, 0, -1), (0, 1, 0), 26.62 - 23.35, Y2 - Y1, S['w'], [], lm=6); k.panel((INN - .16, Y1, 23.35), (0, 0, 1), (0, 1, 0), 26.62 - 23.35, Y2 - Y1, S['back'], [], lm=3) if 0 else None
    k.panel((INN, Y0, 23.35), (0, 0, -1), (0, 1, 0), .01, 3, S['w'], lm=0) if 0 else None
    for (ax, az, bx, bz) in ((W0, ZN, W0, ZS), (0.05, ZN, W0, ZN), (W0, ZS, INN, ZS)):                                  # the outside to the neighbours: west, north, south
        L = math.hypot(bx - ax, bz - az); u = ((bx - ax) / L, 0, (bz - az) / L); H = [(a, y + 1., a + 1.4, y + 2.5) for y in (Y0, Y1) for za, zb in ROOMS[:3] for a in (za - ZN + .8, za - ZN + 3.1, za - ZN + 5.3)] if L > 25 else []; k.panel((ax, 0, az), u, (0, 1, 0), L, Y2 + .40, S['back'], H, lm=5)
    # posts
    for z in POST: k.box(X0, 0, z - .14, .05, B0, z + .14, S['w'] if era != '98' else S['trim'], skip='yY', lm=12); k.box(X0, B0, z - .14, .05, Y2 + .02, z + .14, S['trim'], skip='yY', lm=12)
    # the bays: band, sunshade with its fins, rail
    for i, (a, b) in enumerate(zip(POST[:-1], POST[1:])):
        a, b = a + .14, b - .14; L = b - a; last = i == 7; sb = i == 6
        k.box(-.22, B0, a, .03, B1, b, S['trim'], lm=12, skip='zZ') if not last else k.box(-.10, B0, a, .03, B1, b, S['trim'], lm=12, skip='zZ')
        if not last: k.box(-.27, HS, a - .04, .38, HS + .09, b + .04, S['trim'], lm=12); [k.box(-.27, HS + .09, z - .045, .05, B0, z + .045, S['trim'], skip='yY', lm=8) for z in (a + L / 3, a + 2 * L / 3)]
        with k.at(-.08, 0, b, ry=90): rail(k, L, S, era)
        k.box(-.24, RB, a, .03, Y2 + .02, b, S['trim'], lm=10, skip='zZY')
        if era == '14': k.box(-.10, 6.00, a, .03, 6.26, b, S['trim'], lm=10, skip='zZ')                                         # a white bar across every bay under the roof beam, seen in 2014
    with k.at(-.08, 0, 27.55, ry=90): rail(k, 27.55 - 26.74, S, era)
    with k.at(SX0 - .05, Y1, SZ1 - .02, ry=90): railbars(k, SZ1 - SN + .02, .03, .95, S['rail'])                                # what keeps one from falling into the stair
    with k.at(SX0 - .05, Y1, SN - .05): railbars(k, 1.02, .03, .95, S['rail'])
    k.box(-.20, B1 - .6, 26.74, .03, B1, 27.55, S['trim'], lm=8); k.box(INN, B1 - .02, 27.47, .03, B1 + .42, 27.55, S['trim'], lm=8)       # the landing's southern end: a low wall, a beam over it
    k.box(INN, B2, 27.46, .0, B3, 27.56, S['trim'], lm=6)
    k.box(.05, Y2 - .02, ZN - .05, .45, Y2 + .12, ZS + .05, S['trim'], lm=10); k.box(W0, Y2, ZN, .05, Y2 + .40, ZS, S['trim'], lm=8, skip='y', mats={'Y': 'concrete#6e6c68'})
    for z in (POST[3] + .24, POST[5] + .24): k.cyl((.10, .1, z), (.10, Y2, z), .055, 'pl#c3cad0', n=8)                                    # the rain pipes
    if era != '98':
        t = 'tin#a5463a' if era == '14' else 'tin#b25548'; gable(k, W0 + .05, ZN + .18, .1, ZS - .18, Y2 + .40, 1.30, t, along='z', over=.28, wall=t)
    if era == '98':
        with k.at(.075, B1 - .10, 16.20, ry=90): SG.put(k, 'loiich', 0, 0, 0, lm=16)
    else:
        with k.at(.09, B1 - .02, 16.30, ry=90): SG.put(k, 'banner', 0, 0, 0, lm=12, thick=.02)
        with k.at(.09, B1 - .02, 8.90, ry=90): SG.put(k, 'banner2', 0, 0, 0, lm=12, thick=.02)
    for z, r in ((16.0, 78), (8.6, 100)):
        with k.at(.30, 2.62, z, ry=r, rx=-6): horn(k)
    stairs(k, S, era); terrace(k, S, era)
def rail(k, L, S, era):
    """the gallery's rail over one bay: green hoops, a beam, a strip of wire net; white bars from about 2012 on"""
    if era == '14': k.box(0, B1, -.10, L, B1 + .10, .08, S['trim'], lm=8, skip='xX'); [k.box(0, y - .017, -.017, L, y + .017, .017, S['rail'], lm=0) for y in (4.18, 4.42, 4.66, 4.79, 4.93, 5.08)]; n = max(1, round(L / 1.2)); [k.box(i * L / n - .02, B1 + .1, -.02, i * L / n + .02, 5.08, .02, S['rail'], lm=0) for i in range(n + 1)]; return
    hooprail(k, L, B1, B2, S['rail']); k.box(0, B2, -.13, L, B3, .10, S['trim'], lm=10, skip='xX'); m = 'mt#c9b48e'; n = max(1, round(L / .9))
    for j in range(n + 1): x = min(j * L / n, L - .025); k.box(x, B3, -.02, x + .025, B4, .0, m, lm=0)
    for y_ in (B3 + .01, B4 - .01): k.box(0, y_ - .012, -.022, L, y_ + .012, .002, m, lm=0)
    k.quad((0, B3 + .02, -.01), (L, B3 + .02, -.01), (L, B4 - .02, -.01), (0, B4 - .02, -.01), 'chain', lm=0)
def horn(k):
    """a grey horn loudspeaker, its mouth toward +z"""
    with k.at(0, 0, .10, rx=90): k.lathe([(.05, 0), (.055, .12), (.09, .24), (.16, .34), (.23, .40), (.225, .405), (.15, .34), (.08, .24), (.03, .12)], 'pl#9aa3a0', 18, sharp=(4, 5)); k.lathe([(1e-3, .05), (.045, .06), (.05, .25), (1e-3, .32)], 'pl#8a928f', 10)
    k.box(-.02, -.02, -.04, .02, .02, .12, 'me#6a6e70', lm=0); k.box(-.07, -.07, .06, .07, .07, .2, 'pl#8a928f', lm=0)
def stairs(k, S, era):
    """one straight flight along the front of the last two bays, up toward the south, open to the yard: white cheeks, a rail like the gallery's, a grille and a low wall under it"""
    n = 21; r = (Y1 - Y0) / n; t = (SZ1 - SZ0) / (n - 1); T = 'oldcement#d8d0c2'; sl = r / t; yn = lambda z: Y0 + r + (z - SZ0) * sl                           # the noses' line
    for i in range(n - 1): z = SZ0 + i * t; k.box(SX0 + .1, max(Y0, Y0 + i * r - .1), z, SX1 - .1, Y0 + (i + 1) * r, z + t + .02, T, skip='xXy', lm=10)
    skin(k, [(SX0, yn(SZ0) - .42, SZ0 + .25), (SX1, yn(SZ0) - .42, SZ0 + .25), (SX1, Y1 - .36, SZ1), (SX0, Y1 - .36, SZ1)], None, (SX0, -60, 24), 'stucco#eeebe2', 6)
    for x0, x1 in ((SX0, SX0 + .10), (SX1 - .10, SX1)):
        lo_, hi = (SZ0 - .06, SZ1 + .02); P = [(lo_, Y0), (lo_, yn(lo_) + .06), (hi, yn(hi) + .06), (hi, yn(hi) - .30), (lo_ + .62, Y0)]
        for x, s in ((x0, -1), (x1, 1)): skin(k, [(x, y, z) for z, y in P], None, (x + 60 * s, 2, 24), S['trim'], 10)
        skin(k, [(x0, P[1][1], P[1][0]), (x1, P[1][1], P[1][0]), (x1, P[2][1], P[2][0]), (x0, P[2][1], P[2][0])], None, (x0, 99, 24), S['trim'], 6); skin(k, [(x0, P[3][1], P[3][0]), (x1, P[3][1], P[3][0]), (x1, P[4][1], P[4][0]), (x0, P[4][1], P[4][0])], None, (x0, -99, 24), S['trim'], 4); skin(k, [(x0, Y0, lo_), (x1, Y0, lo_), (x1, P[1][1], lo_), (x0, P[1][1], lo_)], None, (x0, 1, -99), S['trim'], 4)
        x = (x0 + x1) / 2; z1_ = 23.2 if x > -.6 else SZ1; Z = np.arange(lo_ + .08, SZ1 - .02, .152)
        for i, z in enumerate(Z): k.box(x - .006, yn(z) + .06, z - .012, x + .006, yn(z) + .70, z + .012, S['rail'], lm=0) if i % 2 == 0 else k.box(x - .004, yn(z) + .10, z - .005, x + .004, yn(z) + .66, z + .005, S['rail'], lm=0)
        a_ = np.linspace(0, 2 * np.pi, 12, endpoint=False)
        if era != '14': [k.tube([(x, yn(z + dz) + yc + b * np.sin(q), z + dz) for q in a_ for dz in (a * np.cos(q),)], .0065, S['rail'], n=4, closed=True, caps=False) for z in Z[1::2] for a, b, yc in ((.135, .20, .30), (.075, .10, .19))]
        D_.beam(k, (x, yn(lo_) + .70, lo_), (x, yn(SZ1) + .70, SZ1), .10, .17, S['trim'] if era != '14' else S['trim'], 8)
    # under the flight: a low wall with a small door, a grille between it and the cheek
    ys = lambda z: yn(z) - 1.02; za, zb = 23.5, 26.0; x = SX1 - .03; skin(k, [(x, 0, za), (x, 0, zb), (x, ys(zb), zb), (x, ys(za), za)], None, (60, 1, 25), S['w'], 10); skin(k, [(x - .1, 0, za), (x - .1, 0, zb), (x - .1, ys(zb), zb), (x - .1, ys(za), za)], None, (-60, 1, 25), S['w'], 4); [k.box(x - .055, ys(z), z - .008, x - .04, yn(z) - .28, z + .008, S['rail'], lm=0) for z in np.arange(za + .06, zb, .115)]
    with k.at(x + .012, .34, 25.88, ry=90): leaf(k, .62, 1.05, S['door'], panels=2, lm=6)
def terrace(k, S, era):
    """the low building south of the block: its flat roof is a terrace one walks on to from the stair's head"""
    x0, x1, z0, z1 = -9.9, INN, ZS, 33.6; block(k, x0, z0, x1, z1, 0, Y1 - .02, S['back'], None, lm=5, faces='SEW'); k.quad((x0, Y1 - .02, z1), (x1, Y1 - .02, z1), (x1, Y1 - .02, z0), (x0, Y1 - .02, z0), 'oldcement#b0a99c', lm=6)
    for a, b in (((x1 - .1, 27.62), (x1 - .1, z1 - .1)), ((x1 - .1, z1 - .1), (x0 + .1, z1 - .1)), ((x0 + .1, z1 - .1), (x0 + .1, z0 + .1))):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        with k.at(a[0], Y1 - .02, a[1], ry=ry): k.box(0, 0, -.06, L, .22, .06, S['trim'], lm=6); railbars(k, L, .22, .95, S['rail'] if era != '98' else 'mt#5a7a62')
    [k.quad((x1 + .01, .9, z), (x1 + .01, .9, z - 1.1), (x1 + .01, 2.1, z - 1.1), (x1 + .01, 2.1, z), 'gl#3c4444', lm=4) for z in ()]
def rowhouse(k, L, D, era, SG, seed=1, door='mt#1f4a38', ridge=3.15, eave=2.86, v=1.55, closed=0., n=None, x0=0.):
    """a one-storey row, its verandah toward +z: x 0…L, z 0 the edge of the verandah, −D its back; closed: this much of its left end is a room that comes forward to the verandah's edge"""
    w = {'98': 'stucco#efece4', '11': 'stucco#e2c07a', '14': 'stucco#dfb677'}[era]; tr = 'stucco#f3f0e8'; n = n or max(2, round((L - closed) / 3.35)); s = (L - closed) / n; roof = {'98': 'tin#dc8f96', '11': 'tin#c06a5c', '14': 'tin#b25c4e'}[era]; y0 = .34; C = closed
    k.box(0, 0, -D, L, y0, 0, 'oldcement#cfc8bb', skip='y', lm=6); [k.box(a - 1.15, 0, 0, a + 1.15, y0 * j / 3, .30 * (3 - j), 'oldcement#cfc8bb', skip='yz', lm=6) for a in (C + s * .5, C + s * (n - .5)) for j in (1, 2)]
    H = []
    for i in range(n):
        a = C + i * s; H += [(a + .45, y0, a + 1.45, 2.60), (a + 1.90, 1.22, a + 2.92, 2.42)] if i % 2 == 0 else [(a + .40, 1.22, a + 1.42, 2.42), (a + 1.86, y0, a + 2.86, 2.60)]
    k.panel((C, y0, -v), (1, 0, 0), (0, 1, 0), L - C, eave + .50 - y0, w, [(a - C, b - y0, c - C, d - y0) for a, b, c, d in H], lm=8); r = np.random.default_rng(seed)
    for a, b, c, d in H:
        for q, s_ in ((a, 1), (c, -1)): skin(k, [(q, b, -v), (q, b, -v - .16), (q, d, -v - .16), (q, d, -v)], None, (q + 9 * s_, b, -v), w, 4)
        skin(k, [(a, d, -v), (c, d, -v), (c, d, -v - .16), (a, d, -v - .16)], None, (a, -9, -v), w, 4); frame(k, a, b, c, d, -v - .02, .05, door, d=.07, sill=b > 1)
        if b > 1: [k.cyl((x, b, -v - .06), (x, d, -v - .06), .009, 'mt#1f4a38', n=4, caps=False) for x in np.linspace(a + .1, c - .1, 8)]; [k.box(a, y - .01, -v - .07, c, y + .01, -v - .05, 'mt#1f4a38', lm=0) for y in (b + .4, b + .8)]
        wd = (c - a) / 2 - .03
        for q, sg in ((a + .03, 1), (c - .03, -1)):
            an = r.choice([-100, -155, -165])
            with k.at(q, b + .02, -v + .02, ry=an if sg > 0 else 180 - an): leaf(k, wd, d - b - .05, door, panels=3, glass=0, lm=8)
        y_ = eave + .06; [k.box(a + q, y_, -v - .02, a + q + .26, y_ + .24, -v + .010, 'mt#20302a', lm=0) for q in (.10, .40, .70)]; [k.tube([(a + q, y_ + e0, -v + .014), (a + q + .26, y_ + e1, -v + .014)], .014, tr, n=4) for q in (.10, .40, .70) for e0, e1 in ((0, .24), (.24, 0))]             # pierced blocks, a cross in each, under the eave
    ix0, ix1 = C + .2, L - .2; k.quad((ix0, y0 + .005, -v - .16), (ix1, y0 + .005, -v - .16), (ix1, y0 + .005, -D + .2), (ix0, y0 + .005, -D + .2), 'oldcement#a8a296', lm=3); k.quad((ix0, y0 + 2.54, -D + .2), (ix1, y0 + 2.54, -D + .2), (ix1, y0 + 2.54, -v - .16), (ix0, y0 + 2.54, -v - .16), 'stucco#d8d4c8', lm=2)
    xm = (C + L) / 2; [rowroom(k, a, b, -v - .16, -D + .2, y0, H, style(era), SG, era, seed + j) for j, (a, b) in enumerate(((ix0, xm - .06), (xm + .06, ix1)))]                  # two class-rooms in each row (ten in all, four of them under tin)
    if C:                                                                      # the closed room at one end: plain walls, one window, a strip of glass under the eave
        k.panel((0, y0, -.02), (1, 0, 0), (0, 1, 0), C, eave - .10 - y0, w, [(.5, .95, C - .5, 2.05)], lm=10); [skin(k, [(q, .95 + y0, -.02), (q, .95 + y0, -.14), (q, 2.05 + y0, -.14), (q, 2.05 + y0, -.02)], None, (q + 9 * s_, 1, -.08), w, 6) for q, s_ in ((.5, 1), (C - .5, -1))]; [skin(k, [(.5, q, -.02), (C - .5, q, -.02), (C - .5, q, -.14), (.5, q, -.14)], None, (1, q + 9 * s_, -.08), w, 6) for q, s_ in ((.95 + y0, 1), (2.05 + y0, -1))]; window(k, .5, .95 + y0, C - .5, 2.05 + y0, z=-.10, n=2, rows=2, mat=door if era == '98' else 'alu', grille='mt#2c5642' if era == '98' else None); skin(k, [(C, y0, -v), (C, y0, -.02), (C, eave, -.02), (C, eave, -v)], None, (60, 1, -1), w, 8)
    for x in (0, L): d = -1 if x == 0 else 1; f0 = -.02 if C and x == 0 else -v; skin(k, [(x, 0, -D), (x, 0, 0), (x, y0, 0), (x, y0, f0), (x, eave + (.50 if f0 < -1 else 0), f0), *([(x, eave + .50, -v)] if f0 > -1 else []), (x, eave + .50, -D)], None, (x + 9 * d, 1, -3), w, 5)
    k.panel((L, 0, -D), (-1, 0, 0), (0, 1, 0), L, eave + .50, w, lm=4)
    for i in range(n + 1): x = min(max(C + i * s, .13), L - .13); k.box(x - .13, y0, -.30, x + .13, eave - .02, -.04, tr, skip='yY', lm=14)
    k.box(C, eave - .22, -.27, L, eave + .02, -.07, tr, lm=8, skip='Y'); k.quad((C, eave - .02, -v), (L, eave - .02, -v), (L, eave - .02, -.09), (C, eave - .02, -.09), 'stucco#e8e4d8', lm=5)
    o = .42; rz = -(D - .15) / 2; yr = eave + ridge; e = ridge / (D / 2) * o; up = np.array([L / 2, 60, rz]); X0, X1 = -.35, L + .35
    for z0, z1 in ((o, rz), (-D - o + .15, rz)): Q = [(X0, eave + .05 - e, z0), (X1, eave + .05 - e, z0), (X1, yr, z1), (X0, yr, z1)]; skin(k, Q, None, up, roof, 12); skin(k, [np.array(p) - [0, .05, 0] for p in Q], None, up - [0, 150, 0], 'mt#8a5f5c' if era == '98' else 'mt#6a3a34', 4); a, b, c_, d_ = (np.array(q) for q in Q); dn = np.array([0, .05, 0]); out = np.array([0, 0, 9. if z0 > z1 else -9.]); [skin(k, [p, q, q - dn, p - dn], None, (p + q) / 2 + n_, roof.replace('tin', 'mt'), lm) for p, q, n_, lm in ((a, b, out, 6), (a, d_, np.array([-9., 0, 0]), 4), (b, c_, np.array([9., 0, 0]), 4))]
    for x in (0, L): d = -1 if x == 0 else 1; skin(k, [(x, eave + .45, -v), (x, eave + .45, -D), (x, yr - .05, rz)], None, (x + 9 * d, 4, rz), w, 5); skin(k, [(x, eave + .0, -.1), (x, eave + .50, -v), (x, yr - .05, rz)], None, (x + 9 * d, 4, rz), w, 5)
    k.tube([(X0, yr + .02, rz), (X1, yr + .02, rz)], .07, roof.replace('tin', 'mt'), n=6)
    if era == '11':                                                            # a pipe with sprinklers on the ridge, against the heat (written of in 3/2011: a roof over these rooms might not rise above the communal house's)
        k.tube([(X0 + .25, yr + .16, rz), (X1 - .25, yr + .16, rz)], .014, 'pl#aeb8c0', n=5)
        for x in np.arange(X0 + .6, X1 - .4, 1.75): k.cyl((x, yr + .05, rz), (x, yr + .28, rz), .009, 'pl#8f989f', n=5); k.lathe([(1e-3, yr + .28), (.030, yr + .29), (1e-3, yr + .315)], 'me#a8a48c', 6) if 0 else k.box(x - .022, yr + .28, rz - .022, x + .022, yr + .305, rz + .022, 'me#a8a48c', lm=0)
    return dict(slope=lambda x, f: (x, eave + .05 - e + (ridge + e - .05) * f + .012, o + (rz - o) * f))
def planter(k, L, D, h=.36, mat='stucco#e9e6dc'):
    """a kerbed bed, x 0…L, z 0…D"""
    for q in ((0, 0, L, .12), (0, D - .12, L, D), (0, .12, .12, D - .12), (L - .12, .12, L, D - .12)): k.box(q[0], 0, q[1], q[2], h, q[3], mat, lm=10, skip='y')
    k.quad((.12, h - .08, D - .12), (L - .12, h - .08, D - .12), (L - .12, h - .08, .12), (.12, h - .08, .12), 'mt#5a4634', lm=4)
def thuja(k, x, z, y, h, r, seed=1):
    g = np.random.default_rng(seed); n = int(170 * h / 2); t = g.random(n) ** .8; a = g.uniform(0, 6.283, n); q = r * (1 - t) ** .75 * g.uniform(.8, 1.05, n); P = np.stack([x + q * np.cos(a), y + .1 + h * t, z + q * np.sin(a)], 1); N = nrm(np.stack([np.cos(a), np.full(n, .5), np.sin(a)], 1)); cards(k, P, N, .55, 'fine', g, '#8fae7a')
def dracaena(k, x, z, y, h, seed=1, col='#b0404a'):
    g = np.random.default_rng(seed); k.cyl((x, y, z), (x, y + h * .55, z), .02, 'mt#7a6a55', n=5)
    for i in range(18): a = i * 2.4; d = np.array([np.cos(a), 0, np.sin(a)]); L = h * g.uniform(.35, .55); up = g.uniform(.2, 1.1); P = [np.array([x, y + h * .5 + .02 * i * .5, z]) + d * L * t + [0, up * L * t - L * t * t * .7, 0] for t in np.linspace(0, 1, 4)]; w = np.cross(d, [0, 1., 0]) * .035; Q = np.array([[p - w * (1 - .8 * t), p + w * (1 - .8 * t)] for p, t in zip(P, np.linspace(0, 1, 4))]); k.net(Q, 'cloth2' + col, lm=0)
def bangcards(k, P, N, size, g, tint='#ffffff'):
    """the ringed leaves at a bàng's twig ends, at P facing about N"""
    pts, nn, uv, T, i = [], [], [], [], 0
    for p, n in zip(P, N):
        s = size * g.uniform(.80, 1.22); n = nrm(n + g.normal(0, .30, 3)); a = nrm(np.cross(n, g.normal(0, 1, 3))); b = np.cross(n, a); q = g.integers(4); u0, v0 = (q % 2) * .5, (q // 2) * .5
        for x, y, u, v in ((-1, -1, 0, 0), (1, -1, 1, 0), (1, 1, 1, 1), (-1, 1, 0, 1)): pts.append(p + (a * x + b * y) * s / 2 - n * .10 * s); nn.append(n); uv.append((u0 + .004 + .492 * u, 1 - v0 - .496 + .492 * v))
        T += [[i, i + 1, i + 2], [i, i + 2, i + 3]]; i += 4
    k.add(np.array(pts), np.array(nn), np.array(uv), T, 'bangla' + tint if tint != '#ffffff' else 'bangla'); V = np.array([[.80, .84, .78], [.92, .94, .84], [1., 1., .96], [1.10, 1.06, .92], [1.20, 1.10, .90], [.70, .76, .70], [1.02, .98, .86]]); k.K[-1] = np.clip(k.K[-1] * np.repeat(V[g.integers(0, len(V), len(P))], 4, 0), 0, 1.6)
def bang(k, x, z, h, r, seed, n=420, trunk=.17, bare=.40, lean=(0., 0.)):
    """a bàng (Indian almond): a trunk that may lean, branches in storeys that run out level, rings of broad leaves along them"""
    at = lambda t: np.array([x + .22 * t + lean[0] * t ** 1.25, h * t, z - .1 * t + lean[1] * t ** 1.25]); g = np.random.default_rng(seed); stem(k, [(x, .0, z), *[tuple(at(t)) for t in ((.45, .94) if lean == (0., 0.) else (.22, .45, .70, .94))]], trunk, m=9); P, N = [], []; lv = ((bare, 1., 8), (bare + .17, .90, 7), (bare + .33, .70, 6), (bare + .46, .46, 5), (.955, .20, 3)); tot = sum(a * b for _, a, b in lv)
    for i_, (yy, rr, m) in enumerate(lv):
        for i in range(m):
            a = i / m * 6.283 + i_ * .55 + g.uniform(-.2, .2); q = r * rr * g.uniform(.84, 1.06); b = at(yy); e = b + [np.cos(a) * q, h * .035 + g.uniform(-.08, .22), np.sin(a) * q]; mid = (b + e) / 2 + [0, .14, 0]; k.tube([tuple(b), tuple(mid), tuple(e)], (trunk * .42, trunk * .28, trunk * .10), 'bark', n=5)
            for sg in (-1, 1):
                for t0 in (.42, .70): s0 = b + (e - b) * t0 + [0, .10, 0]; a2 = a + sg * g.uniform(.5, .9); e2 = s0 + np.array([np.cos(a2), .08, np.sin(a2)]) * q * .34; k.tube([tuple(s0), tuple(e2)], (trunk * .16, trunk * .06), 'bark', n=4, caps=False) if q > 1.4 else None
            c = max(4, int(n * rr / tot)); t = g.uniform(.24, 1.03, c) ** .8; side = np.array([-np.sin(a), 0, np.cos(a)]); p = b + (e - b) * t[:, None] + side * (g.uniform(-.40, .40, c) * q * (.35 + .65 * t))[:, None] + np.stack([g.normal(0, .10, c), .10 + g.normal(0, .16, c), g.normal(0, .10, c)], 1); P.append(p); N.append(np.tile([np.cos(a) * .25, 1., np.sin(a) * .25], (c, 1)))
    bangcards(k, np.concatenate(P), np.concatenate(N), .80, g)
def stage(k, SG, L=8.2, D=4.4, h=.38, dressed=True, era='98'):
    """the stage: x its depth (0 at the block), z 0…L; its front of patterned tiles of 30 cm, a low step at its southern end"""
    k.box(0, 0, 0, D, h, L, 'oldcement#d2cabd', skip='y', lm=10); [k.quad(*p, 'medal', [[0, 0], [w / 1.5, 0], [w / 1.5, .2], [0, .2]], lm=8) for p, w in ((((D + .004, 0, L), (D + .004, 0, 0), (D + .004, .30, 0), (D + .004, .30, L)), L), (((0, 0, L + .004), (D, 0, L + .004), (D, .30, L + .004), (0, .30, L + .004)), D), (((D, 0, -.004), (0, 0, -.004), (0, .30, -.004), (D, .30, -.004)), D))]; k.box(D, h - .06, -.05, D + .06, h, L + .05, 'oldcement#ddd6ca', skip='x', lm=14); k.box(-.02, h - .06, L, D, h, L + .05, 'oldcement#ddd6ca', skip='zX', lm=12); k.box(-.02, h - .06, -.05, D, h, 0, 'oldcement#ddd6ca', skip='ZX', lm=12)
    k.box(D - 1.9, 0, L, D - .45, .17, L + .50, 'oldcement#cfc7ba', skip='y', lm=8, mats={'X': 'fret', 'Z': 'fret'})
    if not dressed: return
    y1 = 4.35; [k.cyl((.55, h, z), (.55, y1, z), .03, 'me#8a8e90', n=6) for z in (.15, L / 2, L - .15)]; k.cyl((.55, y1, .1), (.55, y1, L - .1), .025, 'me#8a8e90', n=6); k.cyl((D - .1, 0, .25), (D - .1, y1 + .2, .25), .045, 'mt#2c2a28', n=8)
    f = lambda u, v: np.stack([.62 + .045 * np.sin(u * 150 + 2 * np.sin(u * 23)) * (.55 + .45 * v) + 0 * v, y1 - .02 - (y1 - h - .04) * v, L - .15 - (L - .3) * u]); k.sheet(f, 190, 4, 'cl#1c6e60', lm=16)
    with k.at(.75, 2.72, L - 2.0, ry=90): SG.put(k, 'tongket', 0, 0, 0, lm=16, thick=.02)
    with k.at(1.25, h, L * .42, ry=90): k.box(-.62, 0, -.25, .62, 1.02, .25, 'cl#b01f2a', r=.02, lm=12); flowerpot(k, .36, 1.02, 0, .15, 3, col='d06a9a'); k.lathe([(1e-3, 1.02), (.16, 1.02), (.13, 1.06), (.10, 1.12), (1e-3, 1.13)], 'mt#b58a44', 12)
    for z, s in ((.8, 11), (L - 1.3, 12), (L - .5, 13)): flowerpot(k, 1.1, h, z, .22, s, big=True)
def flowerpot(k, x, y, z, r, seed, col='d06a9a', big=False):
    g = np.random.default_rng(seed)
    with k.at(x, y, z):
        k.lathe([(1e-3, 0), (r * .62, 0), (r * .95, r * 1.1), (r, r * 1.25), (r * .9, r * 1.25), (1e-3, r * 1.15)], 'pl#dfe4ea' if big else 'mt#b7925a', 14, sharp=(1, 3, 4)); n = 60 if big else 34
        a, t = g.uniform(0, 6.283, n), g.random(n); P = np.stack([np.cos(a) * r * 1.25 * np.sqrt(t), r * 1.3 + r * (2.6 if big else 1.4) * (1 - t * .6) * g.random(n) ** .5, np.sin(a) * r * 1.25 * np.sqrt(t)], 1); cards(k, P, nrm(P * [1, .4, 1] + [0, .3, 0]), .30 if big else .2, 'broad', g, '#a8c08a')
        [ell(k, tuple(p * 1.03 + [0, .02, 0]), (.028, .024, .028), 'mt#' + col, 6, 4) for p in P[:: 3 if big else 2]]
def flagpole(k, x, z, h=8.2, flag=True, r=.045):
    k.cyl((x, 0, z), (x, h, z), r, 'pl#dfe2e2', r1=r * .6, n=8); k.box(x - .22, 0, z - .22, x + .22, .30, z + .22, 'oldcement#cfc8bb', lm=8, skip='y'); ell(k, (x, h + .05, z), (.06, .06, .06), 'gl#c9a23a', 8, 6)
    if flag: k.net(np.array([[(x + .04 + 1.45 * u, h - .15 - .95 * v - .10 * u * u, z + .10 * np.sin(u * 5.5 + v) * u) for u in np.linspace(0, 1, 10)] for v in np.linspace(0, 1, 5)]), 'flag', lm=10, uv=np.array([[(u, 1 - v) for u in np.linspace(0, 1, 10)] for v in np.linspace(0, 1, 5)]), two=False)
def nam(k, x, z, h, seed, r=.055):
    """an araucaria in a pot: a straight stem, its branches in level whorls that grow shorter upward"""
    g = np.random.default_rng(seed); D_.pot_(k, x, z, .26, 'blue'); y0 = .34; k.cyl((x, y0, z), (x, h, z), r * .5, 'bark', r1=.012, n=6); n = max(4, int((h - .7) / .34)); P, N = [], []
    for i in range(n):
        y = .75 + (h - .85) * i / (n - 1) if n > 1 else .8; L = (h * .30) * (1 - i / n) ** .8 + .10
        for j in range(6): a = j * np.pi / 3 + i * .5; d = np.array([np.cos(a), .10, np.sin(a)]); t = np.linspace(.25, 1, 4); P += [np.array([x, y, z]) + d * L * q for q in t]; N += [np.array([d[0] * .3, 1, d[2] * .3])] * 4
    cards(k, np.array(P), np.array(N), .34, 'fine', g, '#7f9a72', drop=.05)
def yard(k, SG, era):
    fl = 'sancu' if era == '98' else 'yardtile'
    R = [(.0, ZN - .3), (-.3, -4.9), (12.95, -2.52), (12.95, -.2), (15.9, .1), (15.9, .95), (21.9, .95), (21.9, .2), (24.2, .2), (24.2, 4.8), (19.05, 4.8), (19.05, 24.4), (15.4, 24.4), (15.4, 27.9), (-2.06, 27.9), (-2.06, 26.74), (.05, 26.74)]; flat(k, R, .0, fl, lm=9)
    if era == '98': [k.box(a, .001, -2.0, a + .025, .004, 27.6, 'mt#5d574e', lm=0) for a in (3.2, 6.4, 9.6, 12.8)]; [k.box(.2, .001, z, 15.3, .004, z + .025, 'mt#5d574e', lm=0) for z in (0., 3.2, 6.4, 9.6, 12.8, 16., 19.2, 22.4)]
    if era == '98':
        with k.at(.62, 0, 5.4): stage(k, SG)
        flagpole(k, 6.2, 3.4); bang(k, 4.6, 18.8, 7.4, 3.6, 4, 620, .15); bang(k, 11.5, 20.3, 6.6, 3.1, 7, 430, .13); tree(k, 13.6, 22.6, 0, 4.4, 1.9, 210, 'long', .9, seed=9, trunk=.07); g = np.random.default_rng(5); [ell(k, (13.6 + g.normal(0, .8), 3.5 + g.normal(0, .5), 22.6 + g.normal(0, .8)), (.10, .09, .10), 'mt#d884b8', 6, 4) for _ in range(60)]
        for a, b, s in ((1.6, 3.7, 1), (8.4, 4.4, 2)):                                                                              # beds with kerbs before the southern row, steps between them
            with k.at(a, 0, 24.7): planter(k, b, 1.5); bush(k, .2, .2, b - .2, 1.3, .3, .75, 150, 'broad', .42, s); thuja(k, .7, .75, .3, 1.9, .42, s); thuja(k, b - .8, .7, .3, 1.7, .40, s + 5); dracaena(k, b * .5, .8, .3, 1.5, s); bush(k, b * .28, .3, b * .28 + .9, 1.2, .3, 1.15, 90, 'fine', .4, s + 9, '#b8c27a')
        for z, s in ((9.6, 21), (13.6, 22), (19.6, 23)):
            with k.at(16.5, 0, z): planter(k, 1.3, 2.6); bush(k, .15, .2, 1.15, 2.4, .3, 1.35, 150, 'fine', .42, s); thuja(k, .6, 2.2, .3, 1.8, .38, s)
        for i, (x, z, a) in enumerate(((7.2, 13.4, 3), (9.4, 13.6, -4))):                                                              # the benches the class stood on
            with k.at(x, 0, z, ry=a): k.box(-.95, .40, -.13, .95, .44, .13, 'mt#9a6238', lm=8); [k.box(s * .8 - .03, 0, -.10, s * .8 + .03, .40, .10, 'mt#9a6238', lm=0) for s in (-1, 1)]
        return
    # beds along the block, their kerbs white
    for z0, z1, s in ((9.9, 12.8, 1), (13.4, 16.2, 2), (16.8, 18.6, 3), (21.6, 24.6, 4)):
        with k.at(.75, 0, z0): planter(k, 1.35, z1 - z0, .34, 'stucco#e6dfcd'); bush(k, .2, .2, 1.15, z1 - z0 - .2, .28, .85, int(44 * (z1 - z0)), 'broad' if s % 2 else 'fine', .42, s)
    # the stage at the northern end, its gable roof of thin sheet on light trusses, turned a little with the hall behind it
    with k.at(.75, 0, -1.75): stage(k, SG, 6.4, 4.6, .38, False)
    canopy(k, era); awning(k)
    if era == '11': midroof(k); flagpole(k, 9.6, 2.6)
    else: trusses(k); flagpole(k, 9.6, 2.6)
    # the two bàng of the class pictures, grown and leaning out from the block toward the middle of the yard (pictures from above: their crowns lie three metres east of their feet); a bauhinia by the southern row; in 2012-2014 a dense small-leaved tree in its own box before the eastern row
    if era == '11': bang(k, 4.6, 18.7, 8.6, 4.1, 4, 640, .20, lean=(2.2, -1.9)); bang(k, 11.5, 20.2, 7.2, 3.1, 7, 430, .17, lean=(1.3, -.2)); tree(k, 1.5, 6.9, 0, 3.6, 1.2, 120, 'broad', .6, seed=3, trunk=.05)
    else: bang(k, 4.6, 18.7, 9.6, 4.6, 4, 880, .25, lean=(2.7, -2.3)); bang(k, 11.5, 20.2, 8.2, 3.4, 7, 480, .20, lean=(1.8, -.2)); tree(k, 17.35, 12.0, .30, 6.3, 2.7, 520, 'broad', .56, seed=41, trunk=.13, lean=(.15, 1.7), lumps=9, bare=.44, tint='#c4ccb4'); tree(k, 17.3, 16.9, .25, 4.6, 1.5, 190, 'broad', .5, seed=43, trunk=.06, lean=(.2, -.3), tint='#c4ccb4')
    tree(k, 13.9, 22.7, 0, 5.2 if era == '14' else 4.7, 2.2, 240, 'long', .9, seed=9, trunk=.085); g = np.random.default_rng(5); [ell(k, (13.9 + g.normal(0, .9), 4.0 + g.normal(0, .5), 22.7 + g.normal(0, .9)), (.10, .09, .10), 'mt#d884b8', 6, 4) for _ in range(46)]
    def kerb(x, z, a=1.0, b=1.0): [k.box(x + p, 0, z + q, x + c, .36, z + d, 'rtile#c89a86', lm=8, skip='y') for p, q, c, d in ((-a, -b, a, -b + .16), (-a, b - .16, a, b), (-a, -b + .16, -a + .16, b - .16), (a - .16, -b + .16, a, b - .16))]; k.quad((x - a + .16, .30, z + b - .16), (x + a - .16, .30, z + b - .16), (x + a - .16, .30, z - b + .16), (x - a + .16, .30, z - b + .16), 'mt#5a4634', lm=4)
    kerb(4.6, 18.7); kerb(11.5, 20.2); era == '14' and kerb(17.35, 12.2, .62, .95)
    for x, z, h, s in ((2.75, 7.6, 2.5, 1), (2.75, 10.2, 2.9, 2), (2.8, 13.9, 2.3, 3)): nam(k, x, z, h, s)
    for x, z, s in ((17.3, 9.5, 1), (17.4, 14.4, 2), (17.3, 16.9, 3), (3.6, 25.0, 4), (7.8, 25.1, 5), (12.6, 25.0, 6)): flowerpot(k, x, 0, z, .26, s, big=True, col='c8504a' if s % 2 else 'd9d9d0')
    # before the fence of the communal house they stand in a row, their front wheels to it; at its end, along the guard's room, the way round to the hall stays free
    for x, z, a, c in ((6.35, .22, 80, '#2c2c30'), (7.05, .30, 86, '#7a1c1c'))[:2 if era == '14' else 1]:
        with k.at(x, 0, z, ry=a): moto(k, c, 'wave')
    for x, z, a, c in ((7.72, -.02, 96, 'me#c46a94'), (8.14, .10, 100, 'me#6a4a94'), (8.60, .04, 97, 'me#3a6a9a'), (9.12, .20, 92, 'me#b8503a')):
        with k.at(x, 0, z, ry=a, s=.86): xe_cycle(k, c)
    for x, z, a, c in ((16.6, 20.6, 84, '#2a4a86'), (16.7, 21.5, 88, '#7a1c1c'), (16.6, 22.4, 92, '#2c2c30')):
        with k.at(x, 0, z, ry=a): moto(k, c, 'wave')
def canopy(k, era):
    """over the stage: a low gable of light sheet, its ridge across the yard, corners as measured from above"""
    A, B, C, D = np.array([[3.6, -2.5], [8.45, -1.8], [6.9, 5.9], [2.7, 4.85]]); W_ = 'pl#d8dcdc' if era == '14' else 'pl#cfd4d4'; m = 'tin#c9ccca' if era == '14' else 'tin#dcd9e4'; ye, yr = 3.42, 4.10; L, R = (A * .42 + D * .58), (B * .44 + C * .56)
    P = lambda q, y: (q[0], y, q[1])
    for a, b, c, d in ((A, B, R, L), (D, C, R, L)): Q = [P(a, ye), P(b, ye), P(c, yr), P(d, yr)]; skin(k, Q, None, (5, 60, 2), m, 10); skin(k, [np.array(q) - [0, .02, 0] for q in Q], None, (5, -60, 2), 'mt#b9bab6', 6)
    for t in (0., .34, .67, 1.):
        n, r, s = A + (B - A) * t, L + (R - L) * t, D + (C - D) * t; k.tube([P(n, ye - .05), P(r, yr - .06), P(s, ye - .05)], .026, 'mt#4a4642', n=5); k.tube([P(n, ye - .10), P(s, ye - .10)], .022, 'mt#4a4642', n=5); [k.tube([P(n + (s - n) * q, ye - .10), P(n + (s - n) * q, ye - .05 + (yr - ye) * (1 - abs(q - .55) / .55 * .95))], .012, 'mt#4a4642', n=4) for q in (.2, .38, .55, .72, .88)]
        if t in (0., 1.): [k.cyl(P(q, 0), P(q, ye), .038, W_, n=8) for q in (n, s)]
    for a, b in ((A, B), (D, C)): k.tube([P(a, ye - .06), P(b, ye - .06)], .022, 'mt#4a4642', n=5)
def awning(k):
    """between the block and the stage's roof: a narrow light sheet, and under it a tarpaulin striped blue and white that sags"""
    skin(k, [(.30, 3.24, -1.1), (.30, 3.24, 4.1), (2.7, 3.40, 4.1), (2.7, 3.40, -1.1)], None, (1, 60, 1), 'tin#d6d8d6', 8); skin(k, [(.30, 3.22, -1.1), (.30, 3.22, 4.1), (2.7, 3.38, 4.1), (2.7, 3.38, -1.1)], None, (1, -60, 1), 'mt#c4c5c0', 6)
    f = lambda u, v: np.stack([.42 + 3.6 * v, 3.16 + .10 * v - .42 * np.sin(np.pi * v) ** 1.3 * (.72 + .28 * np.sin(u * 9.)), -1.3 + 7.2 * u]); u, v = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 9)); k.net(np.moveaxis(f(u, v), 0, -1), 'awn#dfe6f0', 8, uv=np.stack([u * 1.4, v * 2.2], 2))
def midroof(k):
    """the light roof in the middle of the yard, there on every picture from above from 2002 to 2010: a gable on six posts"""
    x0, x1, z0, z1, ye, yr = 7.6, 15.4, 7.4, 14.2, 3.5, 4.75; zm = (z0 + z1) / 2; m = 'tin#dfe2ea'; rd = 'mt#6a2a22'
    for a in (z0, z1): Q = [(x0, ye, a), (x1, ye, a), (x1, yr, zm), (x0, yr, zm)]; skin(k, Q, None, (11, 60, zm), m, 10); skin(k, [np.array(q) - [0, .03, 0] for q in Q], None, (11, -60, zm), 'mt#8a8c88', 6)
    for x in (x0 + .5, (x0 + x1) / 2, x1 - .5):
        for z, s in ((z0 + .7, 1), (z1 - .7, -1)): k.cyl((x, 0, z), (x, ye + .22, z), .055, rd, n=8); [k.tube([(x, 2.55, z), (x, 3.0, z + q * .28), (x, ye + (.22 if q * s > 0 else -.02) - .06, z + q * .62)], .022, rd, n=5) for q in (-1, 1)]
        k.tube([(x, ye - .02, z0 + .1), (x, yr - .07, zm), (x, ye - .02, z1 - .1)], .035, rd, n=5); k.tube([(x, ye + .2, z0 + .7), (x, ye + .2, z1 - .7)], .03, rd, n=5)
    for t in (0., .33, .66, 1.):
        for a in (z0, z1): z = a + (zm - a) * t; y = ye + (yr - ye) * t - .055; k.box(x0, y - .02, z - .025, x1, y + .02, z + .025, rd, lm=0)
def trusses(k):
    """slender steel posts with light trusses over the yard's northern half; over the two southern bays the pictures from above of 2012-2015 show a shade cloth"""
    m = 'pl#e9ebe8'; X, Z, y = (8.9, 12.55, 16.2, 19.6, 23.1), (4.3, 8.0, 11.7), 3.95
    for x in X:
        for z in Z:
            if (x > 17 and z > 5) or (x < 9 and z < 5) or x == 19.6: continue
            q = 3.3 if x > 23 else z; r = .062 if x > 23 else .057 if (x, z) == (16.2, 8.0) else .045; x_ = 15.45 if (x, z) == (16.2, 8.0) else x; k.cyl((x_, 0, q), (x_, y + (.55 if x > 23 else 0), q), r, m, n=10); k.box(x_ - .11, 0, q - .11, x_ + .11, .015, q + .11, m, lm=0)
    def tr(a, b):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(4, int(L / .55)); k.tube([tuple(a), tuple(b)], .020, m, n=5); k.tube([tuple(a - [0, .32, 0]), tuple(b - [0, .32, 0])], .018, m, n=5); [k.tube([tuple(a + (b - a) * (i + (i % 2) * 0) / n - [0, .32 * (i % 2), 0]), tuple(a + (b - a) * (i + 1) / n - [0, .32 * ((i + 1) % 2), 0])], .010, m, n=4) for i in range(n)]
    for z in Z[1:]: tr((X[0], y, z), (X[2], y, z))
    tr((X[1], y, Z[0]), (X[3], y, Z[0])); tr((X[3], y, Z[0]), (X[4], y + .2, 3.3)); [tr((x, y, Z[0] if x > 9 else Z[1]), (x, y, Z[2])) for x in X[:3]]
    bulbs(k, (16.38, 3.22, 2.30), (19.87, 3.18, 2.40), .16, 4); bulbs(k, (16.38, 3.22, 2.30), (12.55, 3.05, 4.26), .20, 4); bulbs(k, (12.55, 3.05, 4.26), (8.94, 3.10, 7.96), .26, 5)
    for x0, x1 in ((8.96, 12.50), (12.60, 16.15)): k.sheet(lambda u, v: np.stack([x0 + (x1 - x0) * u, 3.985 - .17 * np.sin(np.pi * u) * np.sin(np.pi * v) - .03 * np.sin(u * 9 + v * 4), 8.04 + 3.62 * v]), 12, 12, 'cl#8d9a8e', lm=9, two=True)
def bulbs(k, a, b, sag, n):
    """a white cord from post to post with bare bulbs on it (the press picture of 10/2016)"""
    a, b = np.array(a, float), np.array(b, float); P = [a + (b - a) * t - [0, sag * 4 * t * (1 - t), 0] for t in np.linspace(0, 1, 13)]; k.tube([tuple(p) for p in P], .009, 'pl#e9e9e4', n=4)
    for i in range(n): t = (i + .5) / n; p = a + (b - a) * t - [0, sag * 4 * t * (1 - t), 0]; k.cyl(tuple(p), tuple(p - [0, .07, 0]), .017, 'pl#2e2e2c', n=6); ell(k, tuple(p - [0, .10, 0]), (.028, .036, .028), 'litb', 8, 5); k.lamp('bulb', 0, tuple(p - [0, .10, 0]), r=.045)
def pinkhouse(k):
    """the pink villa behind the southern row"""
    p, t = 'stucco#eab4a0', 'stucco#f2d8c8'; k.box(0.2, 0, 39.6, 10.0, 10.6, 49, p, lm=4, skip='y')
    with k.at(10.0, 0, 39.58, ry=180):
        for y in (4.2, 7.6):
            for x in (1.2, 4.3, 7.3): k.quad((x, y, .01), (x + 1.5, y, .01), (x + 1.5, y + 1.7, .01), (x, y + 1.7, .01), 'gl#30404e', lm=6); frame(k, x - .08, y - .08, x + 1.58, y + 1.78, .06, .09, t); k.box(x + .72, y, .01, x + .78, y + 1.7, .04, 'pl#e8ecee', lm=0); k.box(x, y + 1.1, .01, x + 1.5, y + 1.15, .04, 'pl#e8ecee', lm=0)
        for y in (3.3, 6.7, 10.1): k.box(-.1, y, 0, 9.9, y + .22, .35, t, lm=6)
        k.box(3.6, 6.7, 0, 6.6, 6.92, 1.2, t, lm=6); balus(k, (3.7, 1.15), (6.5, 1.15), 6.92, .75, 'mt#e2b8a4')
    gable(k, 0.0, 39.4, 10.2, 49.2, 10.6, 1.6, 'clay', along='x', over=.4, wall=p, lm=4)
def neighbours(k, era):
    """what looks over the roofs: the grey house of concrete behind the keeper's room, the low roofs beside it, the blue-grey house behind the shrine, the great old tree"""
    g = 'greywash#bdbab2'
    k.box(13.45, 0, -13.5, 16.6, 8.2 if era != '98' else 5.4, -6.0, g, lm=5, skip='y', mats={'Y': 'concrete#8a877f'})
    with k.at(13.2, 0, -5.99):
        for y in (4.6,) if era != '98' else (3.0,): k.quad((.55, y, .01), (3.15, y, .01), (3.15, y + 1.75, .01), (.55, y + 1.75, .01), 'gl#5a6a72', lm=8); frame(k, .50, y - .05, 3.20, y + 1.80, .06, .08, 'pl#e6e8e4'); [k.box(x, y, .01, x + .05, y + 1.75, .05, 'pl#e6e8e4', lm=0) for x in (1.40, 2.28)]; k.box(.5, y + 1.18, .01, 3.2, y + 1.23, .05, 'pl#e6e8e4', lm=0); [k.box(x, y, .06, x + .012, y + 1.75, .072, 'mt#7a7c78', lm=0) for x in np.arange(.7, 3.1, .22)]
    k.box(12.95, 0, -5.9, 16.3, 2.9, -1.5, 'greywash#c9c3b6', lm=4, skip='y', mats={'Y': 'concrete#a5a29a'}); k.box(12.9, 2.9, -1.6, 16.4, 3.05, -1.42, 'stucco#dcdad2', lm=4)
    b = 'stucco#b4bcc4' if era != '98' else 'greywash#c4bfb2'; k.box(16.7, 0, -15., 20.8, 9.6 if era != '98' else 6.2, -7.2, b, lm=4, skip='y', mats={'Y': 'concrete#8a877f'})
    if era != '98':
        with k.at(18.75, 6.35, -7.18): a = np.linspace(0, np.pi, 13); P = [(1.05 * np.cos(t), .95 * np.sin(t), .02) for t in a]; skin(k, P, None, (0, 0, 60), 'gl#4c5a66', 6); k.tube([(1.12 * np.cos(t), 1.02 * np.sin(t), .04) for t in a], .06, 'pl#eceeec', n=5); k.box(-1.15, -.06, 0, 1.15, .02, .10, 'pl#eceeec', lm=0); [k.tube([(0, 0, .05), (1.02 * np.cos(t), .93 * np.sin(t), .05)], .022, 'pl#eceeec', n=4) for t in (np.pi * .28, np.pi * .5, np.pi * .72)]
    tree(k, 20.4, -11.2 if era == '98' else -17.5, 0, 12.5, 5.6, 900, 'broad', 1.25, seed=12, trunk=.32, bare=.42)
def ground_walls(k, era):
    """walls that close the yard toward its neighbours"""
    w = {'98': 'stucco#ddd8ca', '11': 'stucco#dfba74', '14': 'stucco#dcae5c'}[era]; k.box(26.45, 0, 4.75, 26.62, 2.5, 24.4, w, lm=5, skip='y'); k.box(24.1, 0, 4.62, 27.3, 2.2, 4.78, w, lm=8, skip='y'); k.box(18.4, 0, 24.3, 26.6, 2.4, 24.46, w, lm=5, skip='y'); k.box(15.05, 0, 24.4, 15.2, 2.4, 34.2, w, lm=5, skip='y'); k.box(15.1, 0, 24.3, 18.5, 2.4, 24.46, w, lm=6, skip='y'); k.box(-2.0, 0, 34.1, 15.2, 2.6, 34.25, w, lm=4, skip='y')
    k.box(-8.6, 0, -2.75, .3, 3.0, -2.60, 'greywash#c4bcae', lm=4, skip='y')
def shapes(k, SG, era):
    with here(k):
        flat(k, RING, -.18, 'oldcement#8f877a', lm=1.2)                         # what lies between and behind the houses, so that the ground has no hole
        with k.at(0, -GATE, 0):                                                # the yard lies a hand's breadth lower than the lane
            twostorey(k, SG, era)
            with k.at(14.75, 0, 27.55, ry=180): q = rowhouse(k, 16.25, 6.55, era, SG, 3, n=5); patches(k, q['slope'], ((3.6, 5.3, 0., 1.),) if era != '98' else (), era)
            with k.at(18.72, 0, 6.35, ry=-90): q = rowhouse(k, 17.5, 7.75, era, SG, 5, ridge=2.75, closed=2.9, n=4); patches(k, q['slope'], ((.35, 2.6, .06, .92),) if era != '98' else (), era)
            if era != '98': porch(k, era)
            hipped(k, era); yard(k, SG, era)
            with D_.hall_at(k): D_.hall(k, era, SG)
            D_.fence(k, (1.75, -2.05), (9.2, -.72), mat='mt#8a6a48' if era == '98' else 'mt#6a4a34'); D_.guardhouse(k, SG, era)
            if era != '98': D_.shrine(k, SG, era); D_.burner(k, era)
            else: corner98(k)
            neighbours(k, era); pinkhouse(k); ground_walls(k, era)
def patches(k, at, P, era):
    """sheets of a darker red laid over an old roof"""
    for x0, x1, a, b in P: k.quad(at(x0, a), at(x1, a), at(x1, b), at(x0, b), 'tin#8a4238', lm=8)
def porch(k, era):
    """the lower roof before the middle of the southern row, on thin posts"""
    x0, x1 = 4.2, 12.6; skin(k, [(x0, 2.34, 25.55), (x1, 2.34, 25.55), (x1, 2.72, 27.35), (x0, 2.72, 27.35)], None, (8, 60, 20), 'tin#b0604e', 10); skin(k, [(x0, 2.31, 25.55), (x1, 2.31, 25.55), (x1, 2.69, 27.35), (x0, 2.69, 27.35)], None, (8, -60, 20), 'mt#7a5a52', 5); [k.cyl((x, 0, 25.75), (x, 2.36, 25.75), .035, 'pl#4a6a5a', n=7) for x in np.linspace(x0 + .15, x1 - .15, 4)]; k.box(x0, 2.28, 25.72, x1, 2.33, 25.78, 'pl#4a6a5a', lm=0)
def hipped(k, era):
    """the lower end of the eastern row toward the gate: a small room under a hipped roof"""
    w = {'98': 'stucco#efece4', '11': 'stucco#e2c07a', '14': 'stucco#dfb677'}[era]; r = {'98': 'tin#dc8f96', '11': 'tin#c06a5c', '14': 'tin#b25c4e'}[era]; x0, x1, z0, z1 = 18.98, 26.35, 4.80, 6.36; k.box(x0, 0, z0, x1, 2.62, z1, w, lm=8, skip='yYZ'); y, t = 2.56, 3.42; e = .24; f = .46
    skin(k, [(x0 - e, y - .06, z0 - f), (x1 + .1, y - .06, z0 - f), (x1 - .9, t, z1), (x0 + .9, t, z1)], None, (22, 60, 0), r, 10); skin(k, [(x0 - e, y - .06, z0 - f), (x0 - e, y, z1), (x0 + .9, t, z1)], None, (-40, 60, 5), r, 8); skin(k, [(x1 + .1, y - .06, z0 - f), (x1 + .1, y, z1), (x1 - .9, t, z1)], None, (80, 60, 5), r, 6); skin(k, [(x0 - e, y - .10, z0 - f), (x1 + .1, y - .10, z0 - f), (x1 + .1, y - .04, z1), (x0 - e, y - .04, z1)], None, (22, -60, 5), 'mt#7a5a52', 3); [skin(k, [(p[0], p[1], p[2]), (q[0], q[1], q[2]), (q[0], q[1] - .045, q[2]), (p[0], p[1] - .045, p[2])], None, n_, r.replace('tin', 'mt'), 6) for p, q, n_ in (((x0 - e, y - .06, z0 - f), (x1 + .1, y - .06, z0 - f), (22, 2, -60)), ((x0 - e, y - .06, z0 - f), (x0 - e, y, z1), (-60, 2, 5)), ((x1 + .1, y - .06, z0 - f), (x1 + .1, y, z1), (90, 2, 5)))]
    with k.at(20.3, .3, z0 - .01, ry=180): leaf(k, .9, 2.0, 'mt#1f4a38' if era == '98' else 'mt#8a8c88', panels=3, lm=8)
def corner98(k):
    """what the shrine's ground may have been before it stood there: bare earth and brick, a low wall, a small altar in the open (guessed: from above it is only a pale, open patch)"""
    w = 'limewhite#d9d2c0'; k.box(16.5, 0, .72, 21.9, 1.75, .90, w, lm=9, skip='y'); k.box(16.4, 1.75, .68, 22.0, 1.83, .94, 'concrete#a59d90', lm=5); k.box(21.75, 0, -4.5, 21.95, 1.75, .8, w, lm=6, skip='y')
    with k.at(19.0, 0, 1.25): k.box(-.42, 0, -.30, .42, .82, .30, 'stucco#c9b48c', lm=10, skip='y'); k.box(-.48, .82, -.34, .48, .90, .34, 'concrete#a59d90', lm=6); k.box(-.34, .90, -.24, .34, 1.42, .16, 'stucco#c9a45c', lm=10, skip='y'); k.quad((-.22, .92, .162), (.22, .92, .162), (.22, 1.34, .162), (-.22, 1.34, .162), 'mt#5a1f1a', lm=0); gable(k, -.42, -.30, .42, .26, 1.42, .28, 'clay', along='x', over=.10, wall='stucco#c9a45c', lm=6); k.lathe([(1e-3, .90), (.05, .90), (.065, .99), (.05, .99), (1e-3, .97)], 'gl#c8ced2', 10) if 0 else None
    flat(k, [(16.6, -4.6), (21.7, -4.6), (21.7, .70), (16.6, .70)], .02, 'sancu#b8a890', lm=5); bush(k, 17.0, -1.6, 19.4, .4, 0, 1.0, 120, 'broad', .5, 31); tree(k, 20.6, -2.2, 0, 5.4, 1.7, 170, 'broad', .8, seed=33, trunk=.09)
def boards(SG):
    B, BL = '#1c5fa8', '#2f6fd0'
    SG.add('nam', 1.5, .26, [('t', 'NĂM ĐIỀU BÁC HỒ DẠY', 'sans', '#f6e27a', .5, .5, .52)], bg='#b3202a', px=90); [SG.add('ngay' + e, 1.1, .13, [('t', t, 'ital', '#e8ece4', .5, .5, .62)], bg='#1f4a3a', px=110, old=0) for e, t in (('98', 'Thứ hai ngày 25 tháng 5 năm 1998'), ('11', 'Thứ hai ngày 8 tháng 9 năm 2008'), ('14', 'Thứ sáu ngày 28 tháng 2 năm 2014'))]
    SG.add('loiich', 7.0, .92, [('f', .03, .03, '#e8eef4'), ('t', 'VÌ LỢI ÍCH TRĂM NĂM TRỒNG NGƯỜI', 'anton', '#f4f7fa', .5, .5, .50, 'c', .94)], bg=B, px=110)
    SG.add('banner', 7.35, .76, [('t', 'VÌ LỢI ÍCH MƯỜI NĂM TRỒNG CÂY -', 'anton', '#f4f7fa', .5, .5, .50, 'c', .97)], bg=BL, px=100); SG.add('banner2', 7.35, .76, [('t', 'VÌ LỢI ÍCH TRĂM NĂM TRỒNG NGƯỜI', 'anton', '#f4f7fa', .44, .5, .50, 'c', .86)], bg=BL, px=100)
    SG.add('tongket', 4.1, .95, [('t', 'LỄ TỔNG KẾT', 'anton', '#f2efe4', .5, .24, .34), ('t', 'NĂM HỌC 1997 - 1998', 'anton', '#f2efe4', .5, .72, .36)], bg='#1c6e60', px=110, old=.04)
    g_ = '#dcab45'; SG.add('hoanh', 1.72, .34, [('t', '聖宮萬歲', 'han', g_, .5, .47, .62)], bg='#5a120e', px=130); [SG.add(q, .24, 1.70, [('t', c, 'han', g_, .5, .14 + i * .24, .105) for i, c in enumerate(t)], bg='#160d0a', px=130) for q, t in (('dcau1', '國泰民安'), ('dcau2', '風調雨順'))]
    v = lambda t: [('r', .0, .0, 1, .022, '#4a2a2a'), ('r', 0, .978, 1, 1, '#4a2a2a'), ('r', 0, 0, .11, 1, '#4a2a2a'), ('r', .89, 0, 1, 1, '#4a2a2a')] + [('t', c, 'han', '#1c1a1a', .5, .115 + i * .128, .082) for i, c in enumerate(t)]
    SG.add('cau1', .27, 1.41, v('千秋靈氣不虛無'), bg='#f5f2e8', px=260, old=.05); SG.add('cau2', .27, 1.41, v('萬代長存功自有'), bg='#f5f2e8', px=260, old=.05)
    SG.add('denmau', .90, .195, [('t', 'ĐỀN THỜ MẪU', 'serif', '#c9a84a', .5, .5, .50)], bg='#4a5450', px=260)
    SG.add('poster1', .50, .78, [('r', 0, 0, 1, .14, '#c03a4a'), ('t', 'CHUNG TAY', 'sans', '#f0e8c0', .5, .07, .045), ('r', .06, .20, .28, .34, '#d8b8a0'), ('r', .06, .42, .28, .56, '#c8d0c0'), ('r', .06, .64, .28, .78, '#d8c890'), ('rows', .34, .20, .94, .94, 11, '#dfe8f4', 4)], bg='#2a62b0', px=170)
    SG.add('poster2', .50, .78, [('r', 0, 0, 1, .13, '#b8283a'), *[('r', x, y, x + .24, y + .14, c) for x, y, c in ((.08, .22, '#4a6a9a'), (.62, .22, '#7a5a4a'), (.08, .46, '#5a7a5a'), (.62, .46, '#4a4a6a'), (.08, .70, '#9a7a4a'), (.62, .70, '#5a5a8a'))], ('rows', .36, .22, .58, .9, 9, '#8a3a4a', 7)], bg='#e8b8a4', px=170)
