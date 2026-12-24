"""Trường tiểu học Nguyễn Bá Ngọc, the old campus at the end of ngõ 294 Đội Cấn, in its own metres: x to the east along the lane, z to the south, 0, 0 the north-eastern corner of the two-storey block, y 0 the lane's ground.
Out of: class pictures of 1997-2001 (the block, its rail, the row with the pink roof, the stage, the trees), 20/11/2001 (gallery, tiles, stage), 1/3/2014 (gate, the yard seen through it), pictures from above 2000-2014 (plan, roofs, canopies).
era 98: as in the class pictures; era 14: as on 1/3/2014"""
from common import *
OX, OZ, RY = -572.0, -86.4, 23.7
def here(k, **q): return k.at(OX, G0, OZ, ry=RY, **q)
Y0, Y1, Y2, L0, LT, BAY = .45, 3.95, 7.40, 22.2, 29.6, 3.7                               # ground floor, first floor, roof slab; length of the classrooms, one bay
def style(era): return dict(w='stucco#f3f0e8', trim='stucco#f3f0e8', in_='stucco#ece8dc', dado='mt#5f8f86', door='mt#d9cfae', rail='mt#4a7d58', base='concrete#b8b3a8') if era == '98' else dict(w='stucco#dda750', trim='stucco#f4efe2', in_='stucco#efe6c8', dado='mt#d2b068', door='mt#ddd0a2', rail='mt#e8e8e4', base='concrete#a89f92')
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
    for s in (-1, 1): k.box(s * .50 - .02, 0, -.18, s * .50 + .02, .66, -.13, col, lm=0); k.box(s * .50 - .02, 0, .13, s * .50 + .02, .66, .18, col, lm=0); k.box(s * .50 - .02, .06, -.18, s * .50 + .02, .10, .62, col, lm=0); k.box(s * .50 - .02, 0, .56, s * .50 + .02, .38, .61, col, lm=0)
    if seat: k.box(-.55, .38, .38, .55, .41, .66, col, lm=6)
def room(k, x0, z0, x1, z1, y, S, SG, era, seed=1, full=True):
    """a classroom: x0 its back windows, x1 the gallery's wall; blackboard on the north end, desks facing it"""
    h = 3.2; k.quad((x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), 'gflower' if era == '98' else 'whitetile#d9d2c2', lm=5); k.quad((x0, y + h, z0), (x1, y + h, z0), (x1, y + h, z1), (x0, y + h, z1), 'stucco#efece2', lm=3)
    for (ax, az), (bx, bz) in (((x0, z0), (x1, z0)), ((x1, z1), (x0, z1))): L = abs(bx - ax); d = np.sign(bx - ax); k.panel((ax, y, az), (d, 0, 0), (0, 1, 0), L, 1.1, S['dado'], lm=4); k.panel((ax, y + 1.1, az), (d, 0, 0), (0, 1, 0), L, h - 1.1, S['in_'], lm=4)
    with k.at(x0, y, z1, ry=90):                                               # the back wall, windows with iron bars to the neighbours' side
        W = z1 - z0; H = [(.7, 1.0, 2.1, 2.6), (3.0, 1.0, 4.4, 2.6), (5.3, 1.0, 6.7, 2.6)] if W > 6 else [(.6, 1., 1.8, 2.4)]; wall(k, W, h, S['in_'], H, lm=4, depth=.14); [window(k, *q, z=-.12, n=2, rows=3, mat=S['door'], glass='gl#8fa0a0', grille='mt#2a4a3a') for q in H]
    if not full: return
    xm = (x0 + x1) / 2
    with k.at(xm, y, z0): k.box(-1.6, .85, .02, 1.6, 2.05, .05, 'mt#1f4a3a', lm=10); [k.box(*q, 'mt#8a5a34', lm=0) for q in ((-1.66, .80, .02, 1.66, .85, .07), (-1.66, 2.05, .02, 1.66, 2.10, .07), (-1.66, .85, .02, -1.6, 2.05, .07), (1.6, .85, .02, 1.66, 2.05, .07))]; k.box(-1.6, .78, .05, 1.6, .80, .13, 'mt#8a5a34', lm=0); SG.put(k, 'nam', -.75, 2.30, .02, lm=10); SG.put(k, 'ngay', -1.25, 1.86, .052, lm=0, thick=0)
    with k.at(xm + 1.55, y, z0 + 1.0): k.box(-.6, .72, -.3, .6, .76, .3, 'mt#8a5a34', lm=8); k.box(-.56, .1, -.27, .56, .72, -.24, 'mt#8a5a34', lm=4); [k.box(q - .03, 0, -.27, q + .03, .72, .27, 'mt#8a5a34', lm=0) for q in (-.55, .55)]
    r = np.random.default_rng(seed)
    for i in range(3):
        for j in range(5):
            with k.at(x0 + 1.05 + i * (x1 - x0 - 2.1) / 2 + r.normal(0, .02), y, z0 + 2.3 + j * .98 + r.normal(0, .03), ry=r.normal(0, 1.2)): desk(k)
    for i in (0, 1):                                                           # tubes and a fan
        with k.at(xm, y + h, z0 + 2.4 + i * 2.8): k.box(-.65, -.10, -.04, .65, -.03, .04, 'pl#e8e8e4', lm=0); k.box(-.6, -.135, -.018, .6, -.10, .018, 'tubes', lm=0); k.lamp('tube', 2, (0, -.14, 0), (.6, 0, 0), (0, 0, 0), .018, 0)
    with k.at(xm, y + h, z0 + 3.8): k.cyl((0, -.45, 0), (0, 0, 0), .015, 'pl#e8e8e4', n=6); k.lathe([(1e-3, -.56), (.09, -.54), (.10, -.47), (.03, -.43)], 'pl#e8e8e4', 10); [k.box(.1, -.505, -.05, .62, -.497, .05, 'pl#e8e8e4', lm=0) if a == 0 else None for a in (0,)]; [_blade(k, a) for a in (0, 120, 240)]
def _blade(k, a):
    with k.at(0, -.5, 0, ry=a): k.box(.1, -.004, -.055, .62, .004, .055, 'pl#e8e8e4', lm=0)
def front(k, W, y, h, S, era, seed=1, doors=True):
    """the inner wall of one classroom's length, seen from the gallery: x along it from its south end; doors stand open, shutters with panes"""
    H = [(.60, 0, 1.75, 2.45), (2.35, .9, 3.6, 2.45), (4.1, .9, 5.35, 2.45), (5.7, 0, 6.85, 2.45)]; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, h, S['w'], [(a, b, c, d) for a, b, c, d in H], lm=9)
    for a, b, c, d in H:
        for q, s in (((a, b, 0), 1), ((c, b, 0), -1)): skin(k, [(q[0], b, 0), (q[0], b, -.16), (q[0], d, -.16), (q[0], d, 0)], None, (q[0] + 9 * s, b, 0), S['w'], 4)
        skin(k, [(a, d, 0), (c, d, 0), (c, d, -.16), (a, d, -.16)], None, (a, -9, 0), S['w'], 4); skin(k, [(a, b, 0), (c, b, 0), (c, b, -.16), (a, b, -.16)], None, (a, 99, 0), S['base'], 4); frame(k, a, b, c, d, -.02, .06, S['door'], d=.08, sill=b > 0)
        r = np.random.default_rng(seed + int(a * 10)); w = (c - a - .12) / 2
        if b > 0:                                                              # a window: iron bars, two leaves with panes, one or both folded back on the wall
            [k.cyl((x, b + .06, -.10), (x, d - .06, -.10), .008, 'mt#2c5642', n=4, caps=False) for x in np.linspace(a + .12, c - .12, 9)]; [k.box(a + .06, y_ - .012, -.108, c - .06, y_ + .012, -.092, 'mt#2c5642', lm=0) for y_ in (b + .5, b + 1.05)]
            for q, sg in ((a + .06, 1), (c - .06, -1)):
                an = r.choice([-4, -100, -158, -164]) if era == '98' else r.choice([-3, -3, -95, -160])
                with k.at(q, b + .06, .015, ry=an if sg > 0 else 180 - an): leaf(k, w, d - b - .12, S['door'], panels=3, glass=3, gmat='gl#7f8f90' if era == '14' else 'mt#c9c0a4', lm=8)
        else:
            for q, sg in ((a + .06, 1), (c - .06, -1)):
                an = r.choice([-104, -150, -168]) if doors else -3
                with k.at(q, .02, .02, ry=an if sg > 0 else 180 - an): leaf(k, w, d - .10, S['door'], panels=4, glass=2, gmat='gl#6f8084' if era == '14' else 'mt#cfc6a8', lm=8)
def twostorey(k, SG, era):
    S = style(era); W = -9.0; inner = -2.0; Z = [i * BAY for i in range(7)]; ZS = [L0, L0 + BAY, LT]
    # the plinth, its steps toward the yard, the slab of the first floor, the roof
    k.box(W, 0, 0, 0.05, Y0, L0, S['base'], skip='y', lm=6, mats={'Y': 'smallsq' if era == '14' else 'oldcement#d8d2c6'}); [k.box(.05, 0, z - 1.3, .05 + .32 * (3 - j), Y0 * j / 3, z + 1.3, 'oldcement#cfc8ba' if era == '98' else 'rtile#d8b0a0', skip='y', lm=6) for z in (BAY * 3.1, BAY * 5.0) for j in (1, 2)]
    k.quad((inner, Y1, L0), (0, Y1, L0), (0, Y1, 0), (inner, Y1, 0), 'gflower', lm=12); k.quad((inner, Y1 - .13, 0), (0, Y1 - .13, 0), (0, Y1 - .13, L0), (inner, Y1 - .13, L0), 'stucco#eeebe2', lm=6); k.quad((inner, Y2 - .13, 0), (.0, Y2 - .13, 0), (.0, Y2 - .13, LT), (inner, Y2 - .13, LT), 'stucco#eeebe2', lm=5)
    for z in Z: k.box(inner, Y1 - .42, z - .11, -.3, Y1 - .13, z + .11, S['trim'], skip='Y', lm=6); k.box(inner, Y2 - .45, z - .11, -.3, Y2 - .13, z + .11, S['trim'], skip='Y', lm=6)
    for y, h in ((Y0, Y1 - .13 - Y0), (Y1, Y2 - .13 - Y1)):
        for i in range(3):
            with k.at(inner, y, (i + 1) * 2 * BAY, ry=90): front(k, 2 * BAY, y, h, S, era, seed=i + int(y * 7))
            room(k, W + .2, i * 2 * BAY + .1, inner - .16, (i + 1) * 2 * BAY - .1, y, S, SG, era, seed=i, full=(y < 1) or i in (0, 1))
    ec = 'stucco#ece6d8' if era == '98' else 'stucco#dba44c'
    for (ax, az, bx, bz) in ((W, 0, W, LT), (0.05, 0, W, 0), (W, LT, 0.05, LT)):                                  # the outside to the neighbours: west, north, south
        L = math.hypot(bx - ax, bz - az); u = ((bx - ax) / L, 0, (bz - az) / L); H = [(a, y + 1., a + 1.4, y + 2.6) for y in (Y0, Y1) for i in range(3) for a in (i * 7.4 + .8, i * 7.4 + 3.1, i * 7.4 + 5.4)] if L > 25 else []; k.panel((ax, 0, az), u, (0, 1, 0), L, Y2 + .35, ec, H, lm=5); 
    # the front: posts, the deep band, the sunshade with its fins, rail and wire
    for i, z in enumerate(Z + ZS[1:]):
        c = S['trim'] if era == '98' else 'stucco#dda750'; k.box(-.33, 0, z - .17, .05, Y1 - .72, z + .17, c, skip='yY', lm=12); k.box(-.33, Y1 - .72, z - .17, .05, Y2, z + .17, S['trim'], skip='yY', lm=12)
    bays = list(zip(Z[:-1], Z[1:])) + [(L0, ZS[1]), (ZS[1], LT)]; stair = len(Z) - 1
    for i, (a, b) in enumerate(bays):
        a, b = a + .17, b - .17; L = b - a; st_ = i >= stair
        if not st_:
            k.box(-.22, Y1 - .72, a, .03, Y1 + .20, b, S['trim'], lm=12, skip='zZ'); k.box(-.30, 2.72, a - .04, .34, 2.81, b + .04, S['trim'], lm=12); [k.box(-.28, 2.81, z - .045, .05, Y1 - .72, z + .045, S['trim'], skip='yY', lm=8) for z in (a + L / 3, a + 2 * L / 3)]
            with k.at(-.08, 0, b, ry=90):
                if era == '98':
                    hooprail(k, L, Y1 + .20, Y1 + .93, S['rail']); k.box(0, Y1 + .93, -.13, L, Y1 + 1.10, .10, S['trim'], lm=10, skip='xX'); m = 'mt#c9b48e'
                    for j in range(4): x = j * L / 4; k.box(x, Y1 + 1.10, -.02, x + .025, Y1 + 1.52, .0, m, lm=0); k.quad((x + .02, Y1 + 1.13, -.01), (x + L / 4, Y1 + 1.13, -.01), (x + L / 4, Y1 + 1.50, -.01), (x + .02, Y1 + 1.50, -.01), 'chain', lm=0)
                    for y_ in (Y1 + 1.11, Y1 + 1.51): k.box(0, y_ - .012, -.022, L, y_ + .012, .002, m, lm=0)
                else: k.box(0, Y1 + .20, -.10, L, Y1 + .42, .08, S['trim'], lm=10, skip='xX'); railbars(k, L, Y1 + .42, Y1 + 1.15, S['rail'])
        k.box(-.24, Y2 - .45, a, .03, Y2, b, S['trim'], lm=10, skip='zZY')
    k.box(.05, Y2 - .02, -.05, .45, Y2 + .10, LT + .05, S['trim'], lm=10); k.box(W, Y2 + .1, -.02, .06, Y2 + .35, LT + .02, S['trim'], lm=8, skip='y', mats={'Y': 'concrete#6e6c68'})
    for z in (Z[3] + .26, Z[5] + .26): k.cyl((.10, .1, z), (.10, Y2, z), .055, 'pl#c3cad0', n=8)                                    # the rain pipes
    if era == '14':
        gable(k, W - .1, -.1, .15, L0 + .3, Y2 + .35, 1.25, 'tin#a5463a', along='z', over=.35, wall='tin#a5463a'); SG.put(k, 'banner', 0, 0, 0, thick=0) if 0 else None
        with k.at(.09, Y1 - .70, 13.4, ry=90): SG.put(k, 'banner', 0, 0, 0, lm=12, thick=.0)
        with k.at(.06, 0, 9.4, ry=90):
            for j in range(3): f = lambda u, v, j=j: np.array([.1 + (j + u) * 2.9, 3.05 - .75 * v - .12 * np.sin(np.pi * u) * v, .10 + 1.45 * v]); k.sheet(f, 8, 4, 'awn#dfe6f0', lm=8, uv='unit' if 0 else None)
    else:
        with k.at(.12, Y1 + .22, 17.9, ry=90): SG.put(k, 'loiich', 0, 0, 0, lm=16)
        with k.at(.10, 3.15, Z[3], ry=90, rx=-8): horn(k)
        with k.at(.10, 3.15, Z[5], ry=60, rx=-8): horn(k)
    stairs(k, S, era)
def horn(k):
    """a grey horn loudspeaker, its mouth toward +z"""
    with k.at(0, 0, .10, rx=90): k.lathe([(.05, 0), (.055, .12), (.09, .24), (.16, .34), (.23, .40), (.225, .405), (.15, .34), (.08, .24), (.03, .12)], 'pl#9aa3a0', 18, sharp=(4, 5)); k.lathe([(1e-3, .05), (.045, .06), (.05, .25), (1e-3, .32)], 'pl#8a928f', 10)
    k.box(-.02, -.02, -.04, .02, .02, .12, 'me#6a6e70', lm=0); k.box(-.07, -.07, .06, .07, .07, .2, 'pl#8a928f', lm=0)
def stairs(k, S, era):
    """the open stairwell at the south end: up toward the south, back toward the north"""
    x0, x1, xm = -3.7, -.45, -2.05; za, zb = L0 + 1.0, L0 + 4.55; n = 12; r = (Y1 - Y0) / 2 / n; t = (zb - za) / n; T = 'oldcement#d8d0c2'; ym = Y0 + (Y1 - Y0) / 2
    k.quad((-9., Y0, LT), (.05, Y0, LT), (.05, Y0, L0), (-9., Y0, L0), T, lm=6); k.quad((.05, 0, LT), (.05, 0, L0), (.05, Y0, L0), (.05, Y0, LT), S['base'], lm=6); [k.box(.05, 0, L0 + .3, .05 + .32 * (3 - j), Y0 * j / 3, L0 + 3.4, T, skip='y', lm=6) for j in (1, 2)]
    for fl, (a, b) in enumerate(((xm + .12, x1), (x0, xm - .12))):
        P = [(za if fl == 0 else zb, Y0 if fl == 0 else ym)]
        for i in range(n):
            z0 = za + i * t if fl == 0 else zb - i * t; z1 = z0 + (t if fl == 0 else -t); y = (Y0 if fl == 0 else ym) + (i + 1) * r; k.box(a, y - r, min(z0, z1), b, y, max(z0, z1), T, skip='y', lm=8)
        ya, yb = (Y0, ym) if fl == 0 else (Y1, ym)                             # the flight's underside and its white cheek
        k.quad(*([(b, ya - .12, za), (a, ya - .12, za), (a, yb - .17, zb), (b, yb - .17, zb)] if 1 else []), 'stucco#eeebe2', lm=6)
        for x, sx in ((b, 1),) if fl == 0 else ((b, 1), (a, -1)): Q = [(x + sx * .02, ya - .15, za - .1), (x + sx * .02, yb - .20, zb), (x + sx * .02, yb + .22, zb), (x + sx * .02, ya + .22, za - .1)]; skin(k, Q, None, (x + sx * 9, 2, 25), S['trim'], 10); skin(k, [(x - sx * .10, *q[1:]) for q in Q], None, (x - sx * 9, 2, 25), S['trim'], 6); skin(k, [Q[3], Q[2], (x - sx * .10, *Q[2][1:]), (x - sx * .10, *Q[3][1:])], None, (x, 99, 25), S['trim'], 6)
        x = b - .04; d = np.array([0, yb - ya, zb - za]); L = np.linalg.norm(d); pts = [np.array([x, ya + .22, za]) + d * q for q in np.linspace(0, 1, 15)]
        [k.cyl(tuple(p), tuple(p + [0, .62, 0]), .008, S['rail'], n=4, caps=False) for p in pts]; k.cyl(tuple(pts[0] + [0, .64, 0]), tuple(pts[-1] + [0, .64, 0]), .022, S['rail'] if era == '98' else 'mt#9a5a38', n=6); k.cyl(tuple(pts[0] + [0, .08, 0]), tuple(pts[-1] + [0, .08, 0]), .008, S['rail'], n=4)
    k.box(x0 - .1, ym - .14, zb, x1 + .3, ym, LT - .1, T, lm=8); k.box(-.2, ym - .14, zb + .15, .03, ym + .85, LT - .17, S['trim'], lm=10)
    k.box(x0 - .1, Y1 - .14, L0 - .05, 0, Y1, za + .02, 'gflower', lm=10); 
    with k.at(-.08, 0, ZS_ := L0 + 3.6, ry=90): k.box(1.05, Y1 - .4, -.14, 3.5, Y1 + .2, .11, S['trim'], lm=10); (hooprail if era == '98' else railbars)(k, 2.45, Y1 + .2, Y1 + .93, S['rail'], 0) if 0 else None
    k.panel((x0 - .1, Y0, L0 + .02), (1, 0, 0), (0, 1, 0), 1.7, Y2 - Y0 - .13, S['in_'], lm=6); k.panel((x0 - .1, Y0, LT - .1), (0, 0, -1), (0, 1, 0), 7.5, Y2 - Y0 - .13, S['in_'], lm=5); k.panel((.0, Y0, LT - .1), (-1, 0, 0), (0, 1, 0), 3.8, Y2 - Y0 - .13, S['in_'], lm=5)
def rowhouse(k, L, D, era, SG, seed=1, door='mt#1f4a38', ridge=3.35, eave=2.9):
    """a one-storey row, its verandah toward +z: x 0…L, z 0 the edge of the verandah, −D its back"""
    w = 'stucco#efece4' if era == '98' else 'stucco#dfae58'; tr = 'stucco#f3f0e8'; v = 1.7; n = max(2, round(L / 3.4)); s = L / n; roof = 'tin#dc8f96' if era == '98' else 'tin#a94a3d'
    k.box(0, 0, -D, L, Y0, 0, 'oldcement#cfc8bb', skip='y', lm=6); [k.box(a - 1.1, 0, 0, a + 1.1, Y0 * j / 3, .30 * (3 - j), 'oldcement#cfc8bb', skip='yz', lm=6) for a in (s * .5, s * (n - .5)) for j in (1, 2)]
    H = []
    for i in range(n):
        a = i * s; H += [(a + .5, Y0, a + 1.5, 2.75), (a + 1.95, 1.35, a + 3.0, 2.65)]
    k.panel((0, Y0, -v), (1, 0, 0), (0, 1, 0), L, eave + .55 - Y0, w, [(a, b - Y0, c, d - Y0) for a, b, c, d in H], lm=8); r = np.random.default_rng(seed)
    for a, b, c, d in H:
        k.quad((a, b, -v - .16), (c, b, -v - .16), (c, d, -v - .16), (a, d, -v - .16), 'mt#14181a' if b > 1 else 'mt#1a1d1c', lm=0) if b > 1 else None
        for q, s_ in ((a, 1), (c, -1)): skin(k, [(q, b, -v), (q, b, -v - .16), (q, d, -v - .16), (q, d, -v)], None, (q + 9 * s_, b, -v), w, 4)
        skin(k, [(a, d, -v), (c, d, -v), (c, d, -v - .16), (a, d, -v - .16)], None, (a, -9, -v), w, 4); frame(k, a, b, c, d, -v - .02, .05, door, d=.07, sill=b > 1)
        if b > 1: [k.cyl((x, b, -v - .06), (x, d, -v - .06), .009, 'mt#1f4a38', n=4, caps=False) for x in np.linspace(a + .1, c - .1, 8)]; [k.box(a, y - .01, -v - .07, c, y + .01, -v - .05, 'mt#1f4a38', lm=0) for y in (b + .4, b + .9)]
        wd = (c - a) / 2 - .03
        for q, sg in ((a + .03, 1), (c - .03, -1)):
            an = r.choice([-100, -155, -165])
            with k.at(q, b + .02, -v + .02, ry=an if sg > 0 else 180 - an): leaf(k, wd, d - b - .05, door, panels=3, glass=0, lm=8)
        if b > 1: k.box(a + .2, d + .16, -v - .02, c - .2, d + .42, -v + .012, 'mt#17231d', lm=0)                                  # the pierced blocks over the window
    ix0, ix1 = .2, L - .2; k.quad((ix0, Y0 + .005, -v - .16), (ix1, Y0 + .005, -v - .16), (ix1, Y0 + .005, -D + .2), (ix0, Y0 + .005, -D + .2), 'oldcement#a8a296', lm=3); k.panel((ix0, Y0, -D + .2), (1, 0, 0), (0, 1, 0), ix1 - ix0, 2.8, 'stucco#ded8c8', lm=3); k.quad((ix0, Y0 + 2.8, -D + .2), (ix1, Y0 + 2.8, -D + .2), (ix1, Y0 + 2.8, -v - .16), (ix0, Y0 + 2.8, -v - .16), 'stucco#d8d4c8', lm=2)
    for i in range(n):
        for j in range(3):
            for q in range(2):
                with k.at((i + .3 + q * .42) * s, Y0, -v - 1.3 - j * 1.05, ry=90): desk(k)
    for x in (0, L): d = -1 if x == 0 else 1; skin(k, [(x, 0, -D), (x, 0, 0), (x, Y0, 0), (x, Y0, -v), (x, eave + .55, -v), (x, eave + .55, -D)], None, (x + 9 * d, 1, -3), w, 5)
    k.panel((L, 0, -D), (-1, 0, 0), (0, 1, 0), L, eave + .55, w, lm=4)
    for i in range(n + 1): x = min(max(i * s, .13), L - .13); k.box(x - .13, Y0, -.32, x + .13, eave - .02, -.06, tr, skip='yY', lm=14)
    k.box(0, eave - .24, -.29, L, eave + .02, -.09, tr, lm=8, skip='Y'); k.quad((0, eave - .02, -v), (L, eave - .02, -v), (L, eave - .02, -.09), (0, eave - .02, -.09), 'stucco#e8e4d8', lm=5)
    o = .42; rz = -D / 2; yr = eave + ridge; e = ridge / (D / 2) * o; up = np.array([L / 2, 60, rz])
    for z0, z1 in ((o, rz), (-D - o, rz)): Q = [(-.35, eave + .05 - e, z0), (L + .35, eave + .05 - e, z0), (L + .35, yr, z1), (-.35, yr, z1)]; skin(k, Q, None, up, roof, 12); skin(k, [np.array(p) - [0, .05, 0] for p in Q], None, up - [0, 150, 0], 'mt#8a5f5c' if era == '98' else 'mt#6a3a34', 4)
    for x in (0, L): d = -1 if x == 0 else 1; skin(k, [(x, eave + .5, -v), (x, eave + .5, -D), (x, yr - .05, rz)], None, (x + 9 * d, 4, rz), w, 5); skin(k, [(x, eave + .0, -.1), (x, eave + .55, -v), (x, yr - .05, rz)], None, (x + 9 * d, 4, rz), w, 5)
    k.tube([(-.35, yr + .02, rz), (L + .35, yr + .02, rz)], .07, roof.replace('tin', 'mt'), n=6)
def planter(k, L, D, h=.36, mat='stucco#e9e6dc'):
    """a kerbed bed, x 0…L, z 0…D"""
    for q in ((0, 0, L, .12), (0, D - .12, L, D), (0, .12, .12, D - .12), (L - .12, .12, L, D - .12)): k.box(q[0], 0, q[1], q[2], h, q[3], mat, lm=10, skip='y')
    k.quad((.12, h - .08, D - .12), (L - .12, h - .08, D - .12), (L - .12, h - .08, .12), (.12, h - .08, .12), 'mt#5a4634', lm=4)
def thuja(k, x, z, y, h, r, seed=1):
    g = np.random.default_rng(seed); n = int(170 * h / 2); t = g.random(n) ** .8; a = g.uniform(0, 6.283, n); q = r * (1 - t) ** .75 * g.uniform(.8, 1.05, n); P = np.stack([x + q * np.cos(a), y + .1 + h * t, z + q * np.sin(a)], 1); N = nrm(np.stack([np.cos(a), np.full(n, .5), np.sin(a)], 1)); cards(k, P, N, .55, 'fine', g, '#8fae7a')
def dracaena(k, x, z, y, h, seed=1, col='#b0404a'):
    g = np.random.default_rng(seed); k.cyl((x, y, z), (x, y + h * .55, z), .02, 'mt#7a6a55', n=5)
    for i in range(18): a = i * 2.4; d = np.array([np.cos(a), 0, np.sin(a)]); L = h * g.uniform(.35, .55); up = g.uniform(.2, 1.1); P = [np.array([x, y + h * .5 + .02 * i * .5, z]) + d * L * t + [0, up * L * t - L * t * t * .7, 0] for t in np.linspace(0, 1, 4)]; w = np.cross(d, [0, 1., 0]) * .035; Q = np.array([[p - w * (1 - .8 * t), p + w * (1 - .8 * t)] for p, t in zip(P, np.linspace(0, 1, 4))]); k.net(Q, 'cloth2' + col, lm=0)
def bang(k, x, z, h, r, seed, n=420, trunk=.17):
    """a bàng (Indian almond): a straight trunk, branches in storeys, big leaves"""
    g = np.random.default_rng(seed); top = np.array([x + .25, h * .9, z - .1]); stem(k, [(x, .0, z), (x + .08, h * .45, z), tuple(top)], trunk, m=9); P, N = [], []
    for lv, (yy, rr, m) in enumerate(((.46, 1., 7), (.64, .82, 6), (.82, .55, 5), (.95, .3, 3))):
        for i in range(m):
            a = i / m * 6.283 + lv * .5 + g.uniform(-.2, .2); q = r * rr * g.uniform(.8, 1.05); b = np.array([x + .25 * yy, h * yy, z]); e = b + [np.cos(a) * q, h * .05 + g.uniform(-.1, .35), np.sin(a) * q]; k.tube([tuple(b), tuple((b + e) / 2 + [0, .12, 0]), tuple(e)], (trunk * .42, trunk * .3, trunk * .12), 'bark', n=5); c = int(n * rr / 16); t = g.uniform(.28, 1.02, c); p = b + (e - b) * t[:, None] + g.normal(0, .30, (c, 3)) * [1, .5, 1]; P.append(p); N.append(np.tile([np.cos(a) * .3, 1., np.sin(a) * .3], (c, 1)))
    cards(k, np.concatenate(P), np.concatenate(N), 1.0, 'broad', g, '#ffffff')
def stage(k, SG, dressed=True):
    """the stage before the block's northern bays: x its depth (0 at the block), z 0…8"""
    D, L, h = 4.3, 8.0, .60; k.box(0, 0, 0, D, h, L, 'oldcement#d2cabd', skip='y', lm=10, mats={'X': 'medal', 'z': 'medal', 'Z': 'medal'}); k.box(D - .06, h - .05, -.04, D + .05, h, L + .04, 'oldcement#ddd6ca', lm=0)
    for z in (-.9, L):
        for j in (1, 2): a = .30 * (j - 1) if z < 0 else 0; k.box(D - 1.9, 0, z + (0 if z < 0 else 0) + (.45 * (j - 1) if z < 0 else 0), D - .5, h * j / 3, z + (.9 if z < 0 else .9 - .45 * (j - 1)), 'oldcement#cfc7ba', skip='y', lm=8, mats={'z': 'fret', 'Z': 'fret', 'X': 'fret'})
    if not dressed: return
    y1 = 4.3; [k.cyl((.55, h, z), (.55, y1, z), .03, 'me#8a8e90', n=6) for z in (.15, L / 2, L - .15)]; k.cyl((.55, y1, .1), (.55, y1, L - .1), .025, 'me#8a8e90', n=6)
    f = lambda u, v: np.stack([.62 + .045 * np.sin(u * 150 + 2 * np.sin(u * 23)) * (.55 + .45 * v) + 0 * v, y1 - .02 - (y1 - h - .04) * v, L - .15 - (L - .3) * u]); k.sheet(f, 190, 4, 'cl#1c6e60', lm=16)
    with k.at(.75, 2.95, L - 1.9, ry=90): SG.put(k, 'tongket', 0, 0, 0, lm=16, thick=.02)
    with k.at(1.25, h, 3.2, ry=90): k.box(-.35, 0, -.25, .35, 1.0, .25, 'cl#b01f2a', r=.02, lm=12); [flowerpot(k, 0, 1.0, 0, .16, s, col=c) for s, c in ((3, 'd06a9a'),)]
    for z, s in ((.8, 11), (5.6, 12), (7.2, 13)): flowerpot(k, 1.1, h, z, .22, s, big=True)
def flowerpot(k, x, y, z, r, seed, col='d06a9a', big=False):
    g = np.random.default_rng(seed)
    with k.at(x, y, z):
        k.lathe([(1e-3, 0), (r * .62, 0), (r * .95, r * 1.1), (r, r * 1.25), (r * .9, r * 1.25), (1e-3, r * 1.15)], 'pl#dfe4ea' if big else 'mt#b7925a', 14, sharp=(1, 3, 4)); n = 60 if big else 34
        a, t = g.uniform(0, 6.283, n), g.random(n); P = np.stack([np.cos(a) * r * 1.25 * np.sqrt(t), r * 1.3 + r * (2.6 if big else 1.4) * (1 - t * .6) * g.random(n) ** .5, np.sin(a) * r * 1.25 * np.sqrt(t)], 1); cards(k, P, nrm(P * [1, .4, 1] + [0, .3, 0]), .30 if big else .2, 'broad', g, '#a8c08a')
        [ell(k, tuple(p * 1.03 + [0, .02, 0]), (.028, .024, .028), 'mt#' + col, 6, 4) for p in P[:: 3 if big else 2]]
def flagpole(k, x, z, h=8.2, flag=True, r=.045):
    k.cyl((x, 0, z), (x, h, z), r, 'pl#dfe2e2', r1=r * .6, n=8); k.box(x - .22, 0, z - .22, x + .22, .30, z + .22, 'oldcement#cfc8bb', lm=8, skip='y'); ell(k, (x, h + .05, z), (.06, .06, .06), 'gl#c9a23a', 8, 6)
    if flag: k.net(np.array([[(x + .04 + 1.45 * u, h - .15 - .95 * v - .10 * u * u, z + .10 * np.sin(u * 5.5 + v) * u) for u in np.linspace(0, 1, 10)] for v in np.linspace(0, 1, 5)]), 'flag', lm=10, uv=np.array([[(u, 1 - v) for u in np.linspace(0, 1, 10)] for v in np.linspace(0, 1, 5)]), two=False)
def yard(k, SG, era):
    ring = [(0.05, -1.2), (17.2, -1.2), (17.2, -.4), (26.4, -.4), (26.4, 8.7), (15.7, 8.7), (15.7, 30.3), (0.05, 30.3)]
    if era == '98':
        flat(k, ring, .0, 'yardcon#ece4d6', lm=9); [k.box(a, .001, -1.1, a + .025, .004, 30.2, 'mt#5d574e', lm=0) for a in (3.2, 6.4, 9.6, 12.8)]; [k.box(.2, .001, z, 15.8, .004, z + .025, 'mt#5d574e', lm=0) for z in (3.2, 6.4, 9.6, 12.8, 16., 19.2, 22.4, 25.6, 28.8)]
        with k.at(.75, 0, 1.4): stage(k, SG)
        flagpole(k, 5.6, .9); bang(k, 3.9, 25.8, 6.8, 3.7, 4, 580); bang(k, 11.0, 25.4, 6.4, 3.3, 7, 460); tree(k, 14.2, 20.4, 0, 4.6, 2.0, 230, 'long', .9, seed=9, trunk=.08); g = np.random.default_rng(5); [ell(k, (14.2 + g.normal(0, .8), 3.7 + g.normal(0, .5), 20.4 + g.normal(0, .8)), (.10, .09, .10), 'mt#d884b8', 6, 4) for _ in range(60)]
        for a, b, s in ((3.0, 3.6, 1), (8.0, 4.2, 2)):
            with k.at(a, 0, 27.4):
                planter(k, b, 1.5); bush(k, .2, .2, b - .2, 1.3, .3, .75, 150, 'broad', .42, s); thuja(k, .7, .75, .3, 1.9, .42, s); thuja(k, b - .8, .7, .3, 1.7, .40, s + 5); dracaena(k, b * .5, .8, .3, 1.5, s); bush(k, b * .28, .3, b * .28 + .9, 1.2, .3, 1.15, 90, 'fine', .4, s + 9, '#b8c27a')
        for z, s in ((10.6, 21), (15.2, 22), (22.4, 23)):
            with k.at(13.9, 0, z): planter(k, 1.3, 2.6); bush(k, .15, .2, 1.15, 2.4, .3, .9, 110, 'broad', .42, s); thuja(k, .6, 1.9, .3, 1.8, .38, s)
        for i, (x, z, a) in enumerate(((7.2, 13.4, 3), (9.4, 13.6, -4))):                                                              # the benches the class stood on
            with k.at(x, 0, z, ry=a): k.box(-.95, .40, -.13, .95, .44, .13, 'mt#9a6238', lm=8); [k.box(s * .8 - .03, 0, -.10, s * .8 + .03, .40, .10, 'mt#9a6238', lm=0) for s in (-1, 1)]
    else:
        flat(k, ring, .0, 'rtile', lm=9); bang(k, 8.2, 16.8, 8.6, 5.6, 4, 900, .24); bang(k, 12.2, 25.0, 6.8, 3.2, 7, 380)
        with k.at(.75, 0, 1.4): stage(k, SG, dressed=False)
        # the light roof over the stage: a low gable of sheet on trusses
        X0, X1, Z0, Zm, Z1 = 1.0, 8.0, 1.2, 5.4, 9.6; W_ = 'pl#e4e7e8'
        for za, zb in ((Z0, Zm), (Z1, Zm)): skin(k, [(X0, 3.05, za), (X1, 3.05, za), (X1, 3.95, zb), (X0, 3.95, zb)], None, (4, 60, 5), 'tin#e6e8e6', 10); skin(k, [(X0, 3.03, za), (X1, 3.03, za), (X1, 3.93, zb), (X0, 3.93, zb)], None, (4, -60, 5), 'mt#d9dad4', 6)
        for x in (X0 + .1, (X0 + X1) / 2, X1 - .1):
            k.tube([(x, 2.95, Z0), (x, 3.85, Zm), (x, 2.95, Z1)], .03, W_, n=5); k.tube([(x, 2.95, Z0), (x, 2.95, Z1)], .025, W_, n=5); [k.cyl((x, 2.95, z), (x, 2.95 + .9 * (1 - abs(z - Zm) / 4.2), z), .014, W_, n=4) for z in np.linspace(Z0, Z1, 9)[1:-1]]; [k.cyl((x, 0, z), (x, 2.98, z), .04, W_, n=7) for z in (Z0 + .05, Z1 - .05)]
        with k.at(18.9, 0, 5.3): k.cyl((0, 0, 0), (0, 4.5, 0), .062, 'pl#eef0ee', n=10); [k.tube([(0, 4.35 + s, 0), (-1.6, 4.75 + s * .6, .9), (-3.4, 4.5 + s, 1.9)], .02, 'pl#eef0ee', n=5) for s in (0, .22)]
        for x, z, s in ((14.6, 10.5, 1), (14.6, 14.2, 2), (14.7, 18.6, 3), (3.6, 28.4, 4), (7.8, 28.5, 5), (11.6, 28.4, 6)): flowerpot(k, x, 0, z, .26, s, big=True, col='c8504a' if s % 2 else 'd9d9d0')
def dinh(k, era):
    """what the yard has to its north: the hall of Đình Kim Mã Thượng with its dark roof, its gate posts, the grey side house"""
    w = 'stucco#d9cfb8'; k.box(0.6, 0, -9.6, 12.4, 3.3, -1.9, w, lm=5, skip='y'); R = 'clay#8a6a5c'
    e = .9; y0, y1 = 3.1, 6.6; zm = -5.75; up = np.array([6, 50, zm])
    for zz in (-1.9 + e, -9.6 - e): Q = [(-.2, y0, zz), (13.2, y0, zz), (12.0, y1, zm), (1.0, y1, zm)]; skin(k, Q, None, up, R, 8); skin(k, [np.array(p) - [0, .1, 0] for p in Q], None, up - [0, 100, 0], 'mt#5a4238', 3)
    for x, xr in ((-.2, 1.0), (13.2, 12.0)): Q = [(x, y0, -1.9 + e), (x, y0, -9.6 - e), (xr, y1, zm)]; skin(k, Q, None, up, R, 8); skin(k, [np.array(p) - [0, .1, 0] for p in Q], None, up - [0, 100, 0], 'mt#5a4238', 3)
    k.box(.8, y1 - .05, zm - .16, 12.2, y1 + .28, zm + .16, 'mt#8a7a6a', lm=6); [k.tube([(x, y1 + .1, zm), (x + s * .35, y1 + .5, zm), (x + s * .2, y1 + .85, zm)], (.12, .08, .03), 'mt#8a7a6a', n=6) for x, s in ((.9, -1), (12.1, 1))]
    k.box(.2, 0, -1.35, 17.0, 2.1, -1.2, 'stucco#dcd2ba' if era == '98' else 'stucco#e0b05a', lm=8, skip='y')                                                      # the wall between
    for x, z, h in ((18.7, 3.3, 3.55), (17.3, .2, 3.35)): post(k, x, z, h)
    k.box(17.0, 0, -7.2, 21.4, 3.5, -2.2, 'stucco#a9aaa8' if era == '14' else 'stucco#c9c3b4', lm=6, skip='y'); gable(k, 17.0, -7.2, 21.4, -2.2, 3.5, 1.5, 'clay', along='x', over=.5, wall='stucco#a9aaa8', lm=6)
def post(k, x, z, h):
    """a gate post of the đình: white, dark lines round its panels, a lantern box with a relief in it, a finial"""
    d = 'mt#4a3a38'; w = 'stucco#f6f4ee'
    with k.at(x, 0, z):
        k.box(-.42, 0, -.42, .42, .16, .42, 'mt#7a6a66', lm=8); k.box(-.36, .16, -.36, .36, .34, .36, 'mt#5a4a4a', lm=8); k.box(-.24, .34, -.24, .24, h - .95, .24, w, lm=12, skip='yY'); k.box(-.33, h - 1.0, -.33, .33, h - .92, .33, w, lm=6); k.box(-.30, h - .92, -.30, .30, h - .22, .30, w, lm=12); k.box(-.36, h - .22, -.36, .36, h - .13, .36, w, lm=6)
        for a in (0, 90, 180, 270):
            with k.at(ry=a):
                for x0, y0, x1, y1, z_ in ((-.17, .46, .17, h - 1.1, .243), (-.23, h - .86, .23, h - .28, .303), (-.17, h - .80, .17, h - .34, .303)):
                    for q in ((x0, y0, x1, y0 + .025), (x0, y1 - .025, x1, y1), (x0, y0, x0 + .025, y1), (x1 - .025, y0, x1, y1)): k.box(q[0], q[1], z_ - .01, q[2], q[3], z_ + .004, d, lm=0)
                k.tube([(-.06, h - .74, .305), (.0, h - .60, .33), (.07, h - .50, .33), (.10, h - .46, .31)], (.045, .06, .05, .02), d, n=6)                    # (a dark relief in its frame)
        k.lathe([(.26, h - .13), (.20, h - .02), (.24, h + .10), (.17, h + .26), (.05, h + .40), (1e-3, h + .46)], 'mt#e8dccb', 12)
def pinkhouse(k):
    """the pink villa behind the southern row"""
    p, t = 'stucco#eab4a0', 'stucco#f2d8c8'; k.box(0.2, 0, 39.6, 10.0, 10.6, 49, p, lm=4, skip='y')
    with k.at(10.0, 0, 39.58, ry=180):
        for y in (4.2, 7.6):
            for x in (1.2, 4.3, 7.3): k.quad((x, y, .01), (x + 1.5, y, .01), (x + 1.5, y + 1.7, .01), (x, y + 1.7, .01), 'gl#30404e', lm=6); frame(k, x - .08, y - .08, x + 1.58, y + 1.78, .06, .09, t); k.box(x + .72, y, .01, x + .78, y + 1.7, .04, 'pl#e8ecee', lm=0); k.box(x, y + 1.1, .01, x + 1.5, y + 1.15, .04, 'pl#e8ecee', lm=0)
        for y in (3.3, 6.7, 10.1): k.box(-.1, y, 0, 9.9, y + .22, .35, t, lm=6)
        k.box(3.6, 6.7, 0, 6.6, 6.92, 1.2, t, lm=6); balus(k, (3.7, 1.15), (6.5, 1.15), 6.92, .75, 'mt#e2b8a4')
    gable(k, 0.0, 39.4, 10.2, 49.2, 10.6, 1.6, 'clay', along='x', over=.4, wall=p, lm=4)
def ground_walls(k, era):
    """walls that close the yard toward its neighbours"""
    w = 'stucco#ddd8ca' if era == '98' else 'stucco#dcae5c'; k.box(24.6, 0, 7.6, 26.6, 2.6, 7.8, w, lm=8, skip='y'); k.box(24.5, 0, 7.8, 24.7, 2.6, 28.3, w, lm=5, skip='y'); k.box(12.9, 0, 30.4, 15.7, 2.4, 30.6, w, lm=5, skip='y'); k.box(15.7, 0, 28.3, 24.7, 2.4, 28.5, w, lm=5, skip='y')
def boards(SG):
    B = '#1c5fa8'
    SG.add('nam', 1.5, .26, [('t', 'NĂM ĐIỀU BÁC HỒ DẠY', 'sans', '#f6e27a', .5, .5, .52)], bg='#b3202a', px=90); SG.add('ngay', 1.1, .13, [('t', 'Thứ hai ngày 25 tháng 5 năm 1998', 'ital', '#e8ece4', .5, .5, .62)], bg='#1f4a3a', px=110, old=0)
    SG.add('loiich', 5.2, .92, [('f', .03, .03, '#e8eef4'), ('t', 'VÌ LỢI ÍCH TRĂM NĂM TRỒNG NGƯỜI', 'anton', '#f4f7fa', .5, .5, .50)], bg=B, px=110); SG.add('banner', 6.9, .74, [('t', 'TRƯỜNG TIỂU HỌC NGUYỄN BÁ NGỌC', 'sans', '#ffffff', .43, .47, .50, 'c', .84)], bg='#2f6fd0', px=90)
    SG.add('tongket', 4.1, .95, [('t', 'LỄ TỔNG KẾT', 'anton', '#f2efe4', .5, .24, .34), ('t', 'NĂM HỌC 1997 - 1998', 'anton', '#f2efe4', .5, .72, .36)], bg='#1c6e60', px=110, old=.04)
def shapes(k, SG, era):
    with here(k):
        twostorey(k, SG, era)
        with k.at(12.8, 0, 30.3, ry=180): rowhouse(k, 17.6, 7.4, era, SG, 3)
        with k.at(15.7, 0, 8.6, ry=-90): rowhouse(k, 19.6, 8.6, era, SG, 5, ridge=2.9)
        yard(k, SG, era); dinh(k, era); pinkhouse(k); ground_walls(k, era)
