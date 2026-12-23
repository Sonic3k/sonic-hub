"""The balconies, the loggia, the last bay of the gallery: what is seen from the rooms without going out."""
from flat import *
def slats(k, w, y0, y1, step=.135, h=.035, d=.03, mat='slat', posts=3, back=-1, x0=0):
    """a cage of level bars of angle iron, painted brown, on uprights behind them: in the plane z 0"""
    for y in np.arange(y0, y1 - .01, step): k.box(x0, y, 0, x0 + w, y + .004, d * back, mat, lm=0); k.box(x0, y, 0, x0 + w, y + h, .004 * back, mat, lm=0)
    for x in np.linspace(x0, x0 + w - .035, posts): k.box(x, y0 - .02, d * back, x + .035, y1, (d + .035) * back, mat, lm=0)
def westbalcony(k, y, bw=None, lo=.40, hi=2.46, deck='decking', top=None):
    x0, z0, x1, z1 = bw or D.BW; H = top or D.H
    with k.light(60): floor(k, (x0, z0, -.0, z1), deck, y=-.015); ceil(k, (x0 - .1, z0 - .1, x1, z1 + .1), 'concrete', H); face(k, 'W', x1, z0, z1, 'ext', [D.BALC], y0=-.2)
    k.box(x0 - .06, -.06, z0, x1, -.018, z1, 'mt#4a3a34', skip='Y', lm=12)
    with along(k, 'z', x0, s=1): slats(k, z1 - z0, .06, H, posts=3, x0=z0, back=1 if bw is None else -1)      # (seen from the stair the blind hides the uprights, they stand behind the bars)
    for z, s in ((z0, 1), (z1, -1)):
        with along(k, 'x', z, s=s): slats(k, x1 - x0, .06, H, posts=2, x0=x0, back=1)
    # one wide bamboo blind hung outside the bars, two feet short of the floor (3110:78-88); under it a rusted angle iron, dark beams
    a, b = z0 + .03, z1 - .05
    UB = np.array([[a, lo], [b, lo], [b, hi], [a, hi]]); k.quad((x0 - .03, lo, a), (x0 - .03, lo, b), (x0 - .03, hi, b), (x0 - .03, hi, a), 'bamboo', uv=UB, lm=60); k.quad((x0 - .031, lo, b), (x0 - .031, lo, a), (x0 - .031, hi, a), (x0 - .031, hi, b), 'bamboo', uv=UB[[1, 0, 3, 2]], lm=60);      # the same gaps from either side k.cyl((x0 - .03, lo, a), (x0 - .03, lo, b), .012, 'mt#8a7a68', n=8)
    for z in np.linspace(a + .25, b - .25, 5): k.cyl((x0 - .024, lo, z), (x0 - .024, hi, z), .0025, 'mt#cdbf9a', n=4, caps=False)
    k.box(x0 - .07, -.075, z0 - .03, x0 - .06, .0, z1 + .03, 'mt#8f4a2c', lm=0); k.box(x0 - .07, -.08, z0 - .03, x1, -.07, z0 - .02, 'mt#5a3026', lm=0); [k.box(x0 - .02, -.18, z, x1, -.08, z + .05, 'mt#4a2824', lm=0) for z in (z0 + .1, (z0 + z1) / 2, z1 - .2)]
    # white boxes of plants along the bars
    g = R(31)
    for i in range(3):
        z = .72 + i * .52
        with west(k, x0 + .09, z + .24): k.box(0, 0, 0, .48, .15, .16, 'pl#ecebe4', r=.006); [k.box(.02 + j * .046, .015, .16, .052 + j * .046, .165, .166, 'pl#f4f3ee', r=.004, lm=0) for j in range(10)]; k.box(.02, .14, .02, .46, .145, .14, 'mt#3b2a1c', lm=0)
        for j in range(9):
            with k.at(x0 + .15 + g.uniform(-.03, .05), .14, z - .2 + j * .05): plant(k, g, .1 + .08 * g.random(), 9, ('5a7a3a', '7a9a4a', '4a6a34', '8a5a5a')[g.integers(4)])
    # a climbing plant at the south end
    for i in range(70): t = g.random(); y_ = .3 + 2.0 * t; z = z1 - .12 - .5 * g.random() * (1 - abs(t - .6)); leaf1(k, x0 + .06 + .1 * g.random(), y_, z, g, .045, ('6a9a3a', '8ab84a', '4f7f34')[i % 3])
    k.solid((x0 - .1, 0, z0), (x0 + .02, 2.2, z1)); k.solid((x0, 0, z0 - .06), (x1, 2.2, z0 + .02)); k.solid((x0, 0, z1 - .02), (x1, 2.2, z1 + .06)); k.solid((x0, 0, .7), (x0 + .28, .3, 2.05))
def leaf1(k, x, y, z, g, L, c, mat='leafy'):
    a, b = g.uniform(0, 6.283), g.uniform(-.9, .5); d = np.array([math.cos(a) * math.cos(b), math.sin(b), math.sin(a) * math.cos(b)]); s = nrm(np.cross(d, [0, 1, .1])); u = np.cross(s, d); w = L * .32; p = np.array([x, y, z]); P = np.array([[p + d * L * t + s * q * w * math.sin(math.pi * min(.1 + t * .9, 1)) + u * (abs(q) * w * .25 - .12 * L * t * t) for q in (-1, 0, 1)] for t in (0, .35, .7, 1)]); k.net(P, f'{mat}#{c}', two=True)
def plant(k, g, h, n, c, sp=1.):
    for i in range(n): a = g.uniform(0, 6.283); r = h * .25 * g.random(); leaf1(k, r * math.cos(a) * sp, h * (.25 + .6 * g.random()), r * math.sin(a) * sp, g, h * g.uniform(.45, .8), c)
def loggia(k, y):
    """hung on the south face: slats all round, above them white sashes that slide; washing, basins, the gas (video 2:31–3:07)"""
    x0, z0, x1, z1 = D.LOG; H = D.H; w = x1 - x0; zc = z1
    with k.light(64): floor(k, (x0, z0, x1, z1), 'terracotta', y=-.01); ceil(k, (x0 - .1, z0, x1 + .1, z1 + .1), 'wallwhite', H); face(k, 'S', z0, x0, x1, 'wallwhite', [D.DL], y0=-.3); face(k, 'S', z0, x1, D.BIG[2] + D.T, 'ext', [D.SW, D.SE, D.SC], y0=-.3, lm=40); face(k, 'S', z0, -.22, x0, 'ext', [D.WW], y0=-.3, lm=40)
    k.box(x0 - .06, -.2, zc, x1 + .06, .02, zc + .07, 'ext', lm=30)
    with along(k, 'x', zc + .03): slats(k, w + .08, .08, H, posts=5, x0=x0 - .04, back=-1)
    for x, s in ((x0 - .03, 1), (x1 + .03, -1)):
        with along(k, 'z', x, s=s): slats(k, z1 - z0, .08, H, posts=2, x0=z0, back=-1)
    # the white frames inside the slats: a rail at .9, sashes above it
    with along(k, 'x', zc - .035):
        k.box(x0, 0, -.03, x1, .05, .03, 'aluw', r=.004, lm=0); k.box(x0, .88, -.03, x1, .94, .03, 'aluw', r=.004, lm=0); k.box(x0, H - .05, -.03, x1, H, .03, 'aluw', r=.004, lm=0)
        n = 5
        for i in range(n + 1): x = x0 + i * (w - .05) / n; k.box(x, 0, -.03, x + .05, H, .03, 'aluw', r=.004, lm=0)
        for i in range(n):
            a = x0 + i * (w - .05) / n + .05; b = a + (w - .05) / n - .05; s = .28 if i in (1, 3) else 0
            with k.at(a + s, .94, -.012 if s else .012): sash(k, (b - a), H - 1.0, y0=.01, t=.04)
    for x, s in ((x0 + .035, 1), (x1 - .035, -1)):
        with along(k, 'z', x, s=s): win(k, z1 - z0 - .07, .94, H, z0, cols=2, t=.045, d=.05); k.box(z0, .88, -.03, z1 - .07, .94, .03, 'aluw', r=.004, lm=0)
    k.solid((x0 - .1, 0, z1 - .06), (x1 + .1, 2.2, z1 + .1)); k.solid((x0 - .1, 0, z0), (x0 + .06, 2.2, z1)); k.solid((x1 - .06, 0, z0), (x1 + .1, 2.2, z1))
    # the washing rail of steel along the bars, hangers on it; hangers by the wall
    zz = z0 + .42; k.cyl((3.3, 1.9, zz), (4.92, 1.9, zz), .012, 'chrome', n=10); [k.tube([(x, H, zz), (x, 2.05, zz), (x, 1.9, zz)], .006, 'chrome', n=6) for x in (3.4, 4.8)]; g = R(41); cs = ('d9c26a', '8fc2a0', 'e8e6da', '4a7fc0', '9fd0b0', 'e07a5a')
    for i in range(14):
        x = 3.45 + i * .075 + g.uniform(-.03, .03)
        with k.at(x, 1.9, zz, ry=90 + g.uniform(-16, 16)): hanger(k, cs[i % 6])
    with south(k, 4.6, z0 + .0, 0): pass
    for i in range(10):
        with k.at(3.52 + i * .06, 2.12, z0 + .1, ry=90 + g.uniform(-12, 12)): hanger(k, ('e07a5a', 'e8e6da', '5a9ad0')[i % 3])
    k.cyl((3.45, 2.13, z0 + .1), (4.2, 2.13, z0 + .1), .008, 'chrome', n=8)
    for x, c, ln, ww in ((4.62, '7a2438', .52, .4), (4.86, 'c9b8a0', .46, .26), (2.62, 'a03a4a', .4, .34), (2.98, 'd8d2c6', .5, .22)):                      # washing: a dark-red towel, a flowered cloth, floor cloths by the door
        with k.at(x, 1.9 - ln if x > 3.3 else 1.62 - ln + .3, zz + .02 if x > 3.3 else z1 - .1): folds(k, ww, ln, 'cloth' + '#' + c, n=3, d=.015, seed=int(x * 9), lm=40)
    # west end: the steel rack with basins, the microwave on it
    with k.at(2.05, 0, z0 + .5, ry=90):
        for x in (-.32, .32):
            for z in (-.17, .17): k.cyl((x, 0, z), (x, 1.12, z), .011, 'chrome', n=8, caps=False)
        for yy in (.16, .46, .76, 1.1):
            for z in np.linspace(-.17, .17, 6): k.cyl((-.32, yy, z), (.32, yy, z), .0055, 'chrome', n=6, caps=False)
        for x, yy, z, a, c, (w_, d_, h_) in ((-.12, 1.12, 0, 5, 'bfe08a', (.34, .28, .11)), (.14, 1.12, .02, -8, 'e6e0b8', (.36, .3, .12)), (-.02, 1.2, 0, 14, 'dff0f2', (.3, .26, .1)), (-.14, .78, 0, 0, 'f0d23a', (.3, .26, .1)), (.16, .78, 0, 9, '6ab84a', (.28, .25, .13)), (.0, .48, 0, 0, 'e8e6de', (.42, .3, .14)), (.1, .18, 0, 6, '3aa0b8', (.36, .3, .16))):
            with k.at(x, yy, z, ry=a): basin(k, w_, d_, h_, c)
        for i in range(6):
            with k.at(-.22 + i * .08, .8, -.06): bottle(k, .2, .028, ('8a5a2a', 'e8d9a0', 'c83a2a', '4a8a4a')[i % 4], 'e8c23a')
        k.solid((-.34, 0, -.19), (.34, 1.2, .19))
    with k.at(2.05, 1.32 * 0 + .0, z0 + .0): pass
    with k.at(2.12, 1.3, z0 + .93, ry=125): k.box(-.24, 0, -.17, .24, .28, .17, 'pl#d9d6cc', r=.01); k.box(-.21, .03, .17, .1, .25, .176, 'gl#17171a', r=.004, lm=0); k.box(.13, .04, .17, .22, .25, .175, 'pl#b8b6ae', lm=0)
    k.box(1.86, 1.27, z0 + .74, 2.4, 1.3, z0 + 1.02, 'chrome', lm=0); [k.cyl((x, 0, z0 + .98), (x, 1.27, z0 + .98), .012, 'chrome', n=8, caps=False) for x in (1.88, 2.38)]
    with k.at(2.72, 0, z1 - .22): k.sheet(lambda u, v: np.array([(.13 + .03 * np.sin(v * 9)) * np.cos(u * 6.283) * (1 - .3 * v), .42 * v, (.1 + .02 * np.sin(v * 8 + 1)) * np.sin(u * 6.283) * (1 - .3 * v)]), 18, 8, 'leafy#e8461f', lm=0)
    # by the wall going east: gas, tubs, the blue bin
    with k.at(3.75, 0, z0 + .24): k.lathe([(.14, 0), (.15, .02), (.15, .46), (.12, .55), (.05, .58), (.05, .66)], 'pl#2f5fa8', 22); k.solid((-.15, 0, -.15), (.15, .6, .15))
    with k.at(4.3, 0, z0 + .3): [k.lathe([(.2, .1 * i), (.25, .1 * i + .2), (.262, .1 * i + .21), (.24, .1 * i + .2), (.19, .1 * i + .01)], 'mt#' + c, 24) for i, c in enumerate(('b4552e', 'c9834a', 'a8482a'))]; k.solid((-.24, 0, -.24), (.24, .4, .24))
    with k.at(4.76, 0, z0 + .5): k.lathe([(.15, 0), (.19, .36), (.2, .37), (.18, .36), (.14, .02)], 'pl#2f4f8a', 22); k.solid((-.18, 0, -.18), (.18, .4, .18))
def hanger(k, c):
    k.tube([(0, -.0, 0), (.012, .02, 0), (.0, .035, 0), (-.015, .022, 0)], .003, 'pl#' + c, n=5); k.tube([(0, 0, 0), (0, -.03, 0), (.1, -.07, 0), (.2, -.13, 0), (.19, -.15, 0), (-.19, -.15, 0), (-.2, -.13, 0), (-.1, -.07, 0), (0, -.03, 0)], .0045, 'pl#' + c, n=5)
def eastcage(k, y):
    """the parents' balcony: a narrow slab in a cage over the street, one cage for both windows, a tin sheet over it, the flag"""
    x0, z0, x1, z1 = D.BE; H = D.H
    with k.light(56): floor(k, (x0, z0, x1, z1), 'concrete', y=-.02); face(k, 'E', x0, z0, z1, 'ext', [D.PD, D.PW], y0=-.3); face(k, 'N', z1, x0, x1 + D.T, 'ext', y0=-.3, lm=30)
    k.box(x0, -.16, z0, x1 + .05, -.02, z1, 'concrete', skip='Y', lm=30)
    with along(k, 'z', x1 + .03, s=-1): slats(k, z1 - z0, .05, 2.45, posts=3, x0=z0, back=1)
    with along(k, 'x', z0, s=1): slats(k, x1 - x0, .05, 2.45, posts=2, x0=x0, back=1)
    with along(k, 'x', z1, s=-1): slats(k, x1 - x0, .05, 2.45, posts=2, x0=x0, back=1)
    # the big room's own window stands out as far as the cage; slats before it, blinds before the slats (video 1:29-1:33)
    xo = D.BIG[2] + D.T; zE = D.BIG[3] + D.T; face(k, 'E', xo, z1, zE, 'ext', [D.BWIN], y0=-.3, lm=40); a0, a1, y0, y1 = D.BWIN
    with along(k, 'z', xo + .16, s=-1): slats(k, a1 - a0 + .3, y0 - .06, 2.42, posts=4, x0=a0 - .15, back=1)
    for z in (a0 - .15, a1 + .15):
        with along(k, 'x', z, s=1): slats(k, .16, y0 - .06, 2.42, posts=2, x0=xo, back=1)
    for a, b in ((3.62, 4.6), (4.72, 5.8)): U_ = np.array([[b, .95], [a, .95], [a, 2.35], [b, 2.35]]); k.quad((xo + .2, .95, b), (xo + .2, .95, a), (xo + .2, 2.35, a), (xo + .2, 2.35, b), 'bamboo', uv=U_, lm=50); k.quad((xo + .201, .95, a), (xo + .201, .95, b), (xo + .201, 2.35, b), (xo + .201, 2.35, a), 'bamboo', uv=U_[[1, 0, 3, 2]], lm=50)
    X = xo + .75; k.add([[x0, 2.66, z0 - .2], [x0, 2.66, zE + .1], [X, 2.44, zE + .1], [X, 2.44, z0 - .2]], [[.17, .98, 0]] * 4, [[0, 0], [7, 0], [7, 1.8], [0, 1.8]], [[0, 1, 2], [0, 2, 3]], 'tinroof', lm=0); k.add([[x0, 2.655, zE + .1], [x0, 2.655, z0 - .2], [X, 2.435, z0 - .2], [X, 2.435, zE + .1]], [[-.17, -.98, 0]] * 4, [[0, 0], [7, 0], [7, 1.8], [0, 1.8]], [[0, 1, 2], [0, 2, 3]], 'tinroof', lm=30)
    with k.at(x1 - .28, .02, 2.2, ry=90): acunit(k)
    with k.at(x0 + .3, 0, z0 + .1, rx=-6): [k.box(s * .2 - .015, 0, -.02, s * .2 + .015, 2.0, .02, 'alu', r=.004, lm=0) for s in (-1, 1)]; [k.box(-.2, .25 + i * .28, -.02, .2, .28 + i * .28, .03, 'alu', r=.003, lm=0) for i in range(7)]
    k.cyl((x1 + .1, .2, z0 + .12), (x1 + .16, 2.3, z0 + .1), .012, 'mt#8a6a3a', n=8)
    with k.at(x1 + .16, 1.35, z0 + .1, ry=-8): fl = lambda u, v: np.array([u * .5 * (1 - .22 * (1 - v)), .85 * v - .28 * u, .06 * np.sin(u * 7 + v * 3) * u + .02 * np.sin(v * 11)]); k.sheet(fl, 16, 16, 'flag', two=True, uv='unit', lm=0)
    k.solid((x1 - .02, 0, z0), (x1 + .08, 2.2, z1)); k.solid((x0, 0, z0 - .06), (x1, 2.2, z0 + .02)); k.solid((x1 - .5, 0, 1.78), (x1, .7, 2.65))
def acunit(k): k.box(-.4, 0, -.14, .4, .56, .14, 'pl#d8d6cc', r=.01); k.box(-.36, .04, .14, .18, .52, .146, 'pl#c4c2b8', lm=0); [k.tube([(-.09 + r * math.cos(a), .28 + r * math.sin(a), .152) for a in np.linspace(0, 6.283, 25)[:-1]], .003, 'pl#9a988e', n=4, closed=True) for r in (.06, .12, .18, .225)]; k.box(.2, .06, .14, .38, .5, .143, 'pl#cfcdc2', lm=0)
def porch(k, y):
    """what the front door opens on: the last bay of the gallery behind the gate of upright bars"""
    x0, _, x1, z1 = D.COR; H = D.H; z0 = -3.2
    with k.light(50): floor(k, (x0, z0, x1, z1 + .0), 'cement', y=-.02); ceil(k, (x0 - .3, z0, x1, z1), 'oldwhite', H + .2); face(k, 'W', x1, z0, z1, 'oldwhite', y0=-.02, y1=H + .2); face(k, 'N', -D.T, x0, x1, 'oldwhite', [D.MAIN], y0=-.02, y1=H + .2)
def outsides(k, y='2013'): westbalcony(k, y); loggia(k, y); eastcage(k, y)
