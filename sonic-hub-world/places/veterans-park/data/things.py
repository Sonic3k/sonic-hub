"""What stands in the park: the concrete tables, their bins and benches, the railing over the lower road, the fence round the fig, lamps, the children's two climbing frames, gulls, the cars along the shore and above. Shapes by his pictures; no name, no sign's words, blank plates."""
import math, json, os, numpy as np
from kit import nrm
import plan as P
from plan import Y, L
from land import bar, along
import ground as GR
HERE = os.path.dirname(os.path.abspath(__file__))
def rounded(p, k=5, r=.035):
    """an outline with its corners taken round"""
    p = np.array(p, float); n = len(p); O = []
    for i in range(n):
        a, b, c = p[i - 1], p[i], p[(i + 1) % n]; u, v = a - b, c - b; lu, lv = np.hypot(*u), np.hypot(*v); d = min(r, lu * .45, lv * .45); s, e = b + u / lu * d, b + v / lv * d
        for t in np.linspace(0, 1, k): O.append((1 - t) ** 2 * s + 2 * t * (1 - t) * b + t * t * e)
    return np.array(O)
HALF = [(.55, 0), (.70, .05), (.90, .36), (.90, .40), (.60, .40), (.585, .30), (.54, .20), (.46, .145), (.37, .135), (.29, .16), (.225, .23), (.20, .34), (.205, .47), (.25, .58), (.34, .655), (.40, .68)]
def table(g, x, z, a, bin_=None):
    """a table and its two seats on two frames, all cast in one pale concrete (IMG_7875, 7877)"""
    y = Y(x, z) + .055; out = np.array(HALF + [(-u, v) for u, v in HALF[::-1]])
    with g.at(x, y, z, ry=-a):                                                         # its long way is its own z, north at −z
        for s in (-.62, .62):
            with g.at(0, 0, s, rx=-90): g.extrude([(u, v) for u, v in out], -.085, .085, 'cast', lm=20, bottom=True)          # (an outline in x and height, pulled along z)
        def plank(x0, x1, y0, y1, l, b=.03): O = [(x0 + b, y0), (x1 - b, y0), (x1, y0 + b), (x1, y1 - .012), (x1 - .012, y1), (x0 + .012, y1), (x0, y1 - .012), (x0, y0 + b)]; m = g.at(0, 0, 0, rx=-90); m.__enter__(); g.extrude([(u, v) for u, v in O], -l / 2, l / 2, 'cast', lm=20, bottom=True); m.__exit__(None, None, None)
        plank(-.43, .43, .68, .77, 2.14, .04); plank(.57, .91, .40, .475, 2.14); plank(-.91, -.57, .40, .475, 2.14)
        if bin_: v, u = bin_; bin(g, u * -1 if False else u, -v)
def bin(g, x, z):
    """a square bin of the same concrete, a tin dome on four legs over its mouth"""
    b = .305; p = rounded([(x - b, z - b), (x + b, z - b), (x + b, z + b), (x - b, z + b)], 5, .07); g.extrude(p, 0, .665, 'cast', lm=16, top=False, smooth=True); q = rounded([(x - b - .012, z - b - .012), (x + b + .012, z - b - .012), (x + b + .012, z + b + .012), (x - b - .012, z + b + .012)], 5, .075); g.extrude(q, .672, .80, 'cast', lm=16, smooth=True)
    with g.at(x, 0, z):
        g.disc(.205, .803, 'dark', 20, True); [g.cyl((.215 * math.cos(t), .80, .215 * math.sin(t)), (.215 * math.cos(t), 1.03, .215 * math.sin(t)), .017, 'black', n=6, caps=False) for t in (.8, 2.37, 3.94, 5.5)]
        g.lathe([(.375, 1.005), (.375, 1.012), (.335, 1.055), (.24, 1.105), (.12, 1.13), (1e-3, 1.138)], 'dome', 28); g.lathe([(1e-3, 1.12), (.24, 1.09), (.335, 1.04), (.372, 1.0)], 'domein', 24)
def bench(g, x, z, a):
    """a seat of the same make, its back drawn up in a bow; it looks at the sea (IMG_7869, 7876)"""
    y = Y(x, z) + .055
    with g.at(x, y, z, ry=-(a - 270) + 0):                                              # its front is its own −x (west), its long way z
        t = np.linspace(0, 1, 15); bow = [(-.62 + 1.24 * q, .60 + .23 * math.sin(math.pi * q) ** .8) for q in t]; O = [(-1.05, .22), (1.05, .22), (1.05, .60)] + [(u, v) for u, v in bow[::-1]] + [(-1.05, .60)]
        with g.at(.20, 0, 0, ry=90): 
            with g.at(0, 0, 0, rx=-90): g.extrude([(u, v) for u, v in O], -.06, .06, 'cast', lm=16, bottom=True)
        for s in (-.90, .90): g.box(-.30, 0, s - .16, .26, .60, s + .16, 'cast', r=.015, lm=14)
        g.box(-.32, .40, -.80, .16, .48, .80, 'cast', r=.01, lm=14)
def pickets(g, pts, H=1.0, step=1.83, gap=.108, mat='iron', post=.026, base=.10, up=.0, w=.008):
    """a railing of upright bars between posts"""
    Q, t = along(pts, step)
    for i, (p, d) in enumerate(zip(Q, t)):
        y = Y(*p); a = -math.degrees(math.atan2(d[1], d[0]))
        with g.at(p[0], y, p[1], ry=a): g.box(-post, -.1, -post, post, H + up + .03, post, mat, lm=0)
        if i + 1 == len(Q): break
        r = Q[i + 1]; y1 = Y(*r); [g.add(*bar((p[0], y + h_, p[1]), (r[0], y1 + h_, r[1]), .020 if h_ > .5 else .014, .016), mat) for h_ in (H, base)]; L_ = np.hypot(*(r - p)); n = int(L_ / gap); e = (r - p) / L_; s = np.array([-e[1], e[0]])
        for k in range(1, n):
            f = k / n; c = p + (r - p) * f; yy = y + (y1 - y) * f; V = []; 
            for u, v in ((-w, -w), (w, -w), (w, w), (-w, w)): q = c + e * u + s * v; V.append(q)
            for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)): A, B = V[a_], V[b_]; g.quad((B[0], yy + base, B[1]), (A[0], yy + base, A[1]), (A[0], yy + H + up, A[1]), (B[0], yy + H + up, B[1]), mat, lm=0)
def shorelamp(g, x, z, H, a):
    """a lamp by the lower road: a dark ribbed post, an arm drawn over like a crook, a bell of glass; a small floodlight at its back (IMG_7870, 7876)"""
    with g.at(x, Y(x, z), z, ry=a):                                                      # the arm along +x
        g.lathe([(.17, 0), (.17, .35), (.12, .42), (.105, .9), (.085, 1.0), (.062, H - .55), (.085, H - .52), (.085, H - .46), (.05, H - .42), (.04, H - .12), (.055, H - .08), (.015, H + .05)], 'black', 12, sharp=(1, 2)); g.tube([(0, H - .34, 0), (.22, H - .06, 0), (.62, H + .10, 0), (1.0, H + .02, 0), (1.18, H - .16, 0), (1.20, H - .26, 0)], .026, 'black', 7); g.tube([(.05, H - .62, 0), (.28, H - .36, 0), (.46, H - .02, 0)], .016, 'black', 5)
        with g.at(1.20, H - .72, 0): g.lathe([(.02, .48), (.07, .46), (.11, .40), (.17, .30), (.18, .26)][::-1], 'black', 14); g.lathe([(1e-3, -.06), (.07, -.03), (.13, .06), (.155, .18), (.16, .27)], 'glass', 14)
        g.box(-.42, H - .50, -.13, -.12, H - .22, .13, 'black', lm=0); g.box(-.05, 1.55, -.17, .02, 2.15, .17, 'plate', lm=0)
def acorn(g, x, z, H):
    """a lamp of the walks: a slim pale post, a white acorn (IMG_7873, 7875)"""
    with g.at(x, Y(x, z), z): g.lathe([(.19, 0), (.19, .22), (.135, .30), (.12, .75), (.095, .82), (.055, H - 1.15), (.06, H - .85), (.12, H - .78), (.12, H - .70), (.07, H - .66)], 'postc', 12, sharp=(1, 2, 4)); g.lathe([(.075, H - .67), (.15, H - .56), (.18, H - .38), (.165, H - .20), (.09, H - .06), (.02, H + .02)], 'acorn', 16); g.lathe([(.13, H - .80), (.13, H - .66), (.08, H - .64)], 'black', 12)
def twin(g, x, z, H, a=96):
    with g.at(x, Y(x, z), z, ry=a):
        g.lathe([(.24, 0), (.24, .5), (.16, .6), (.11, 1.0), (.07, H - .5), (.09, H - .45), (.03, H)], 'black', 12)
        for s in (-1, 1):
            g.tube([(0, H - .40, 0), (s * .5, H - .22, 0), (s * 1.0, H - .05, 0), (s * 1.45, H - .02, 0), (s * 1.70, H - .16, 0)], .032, 'black', 7); g.tube([(0, H - .75, 0), (s * .45, H - .52, 0), (s * .85, H - .12, 0)], .02, 'black', 5)
            with g.at(s * 1.70, H - .72, 0): g.lathe([(.04, .54), (.10, .48), (.17, .32), (.18, .28)][::-1], 'black', 14); g.lathe([(1e-3, -.06), (.08, -.02), (.14, .08), (.165, .20), (.165, .29)], 'glass', 14)
def netfence(g, pts, H=1.12, step=3.0):
    """chain-link on galvanised posts, along the car park's edge (IMG_7867)"""
    Q, _ = along(pts, step)
    for i, p in enumerate(Q):
        y = Y(*p); g.cyl((p[0], y - .1, p[1]), (p[0], y + H + .03, p[1]), .030, 'zinc', n=8)
        if i + 1 == len(Q): break
        r = Q[i + 1]; y1 = Y(*r); g.cyl((p[0], y + H, p[1]), (r[0], y1 + H, r[1]), .022, 'zinc', n=7, caps=False); g.quad((p[0], y + .04, p[1]), (r[0], y1 + .04, r[1]), (r[0], y1 + H, r[1]), (p[0], y + H, p[1]), 'net', lm=0)
def gull(g, x, z, a, young=False):
    """a gull at rest: white, slate wings, black tips, a yellow bill"""
    with g.at(x, Y(x, z) + .02, z, ry=90 - a, s=1.05):                                                  # its head to +x
        t = np.linspace(0, 1, 9); rows = []; N = []; c = [(-.215, .185, .012), (-.16, .190, .042), (-.08, .200, .068), (.0, .205, .080), (.07, .205, .076), (.115, .225, .058), (.135, .265, .040), (.150, .305, .036), (.168, .335, .034)]
        an = np.arange(10) / 10 * 2 * math.pi
        for i, (cx, cy, r) in enumerate(c): d = np.array([1, 0]) if i < 5 else np.array([.35, .94]); u = np.array([-d[1], d[0], 0]); rows.append([np.array([cx, cy, 0]) + u * r * 1.05 * math.sin(q) + np.array([0, 0, 1]) * r * math.cos(q) for q in an]); N.append([u * math.sin(q) + np.array([0, 0, 1]) * math.cos(q) for q in an])
        g.ring(rows, N, 'gull' if not young else 'gully', chart=False, flip=True); g.ball(.182, .350, 0, .040, 'gull' if not young else 'gully', n=10, m=7); g.cyl((.212, .346, 0), (.268, .335, 0), .013, 'bill', r1=.004, n=6); g.ball(.197, .358, .034, .005, 'black', n=5, m=4); g.ball(.197, .358, -.034, .005, 'black', n=5, m=4)
        for s in (-1, 1):                                                              # the folded wings
            P_ = np.array([[(.075, .235, .066), (.02, .252, .070), (-.08, .238, .064), (-.19, .206, .036), (-.29, .190, .010)], [(.085, .205, .084), (.02, .205, .094), (-.08, .195, .083), (-.19, .188, .045), (-.29, .184, .012)], [(.07, .175, .078), (.01, .168, .084), (-.07, .165, .074), (-.18, .176, .040), (-.28, .178, .010)]]) * [1, 1, s]; g.net(P_[::-1] if s > 0 else P_, 'slate' if not young else 'gullw', lm=0, two=True)
            g.quad((-.21, .200, .034 * s), (-.30, .186, .011 * s), (-.30, .178, .011 * s), (-.21, .180, .037 * s), 'black', lm=0, two=True); g.cyl((.0, .14, .028 * s), (.012, 0, .030 * s), .0055, 'leg', n=5, caps=False); g.box(.0, -.002, .018 * s, .05, .004, .042 * s, 'leg', lm=0)
        g.quad((-.20, .186, -.030), (-.20, .186, .030), (-.26, .176, .034), (-.26, .176, -.034), 'gull', lm=0, two=True)
def awning(g, x, z, a, w=3.05):
    """a blue canopy on four thin legs, put up for an afternoon (IMG_7873, 7875)"""
    y = Y(x, z)
    with g.at(x, y, z, ry=a):
        h_ = w / 2
        for i in (-1, 1):
            for j in (-1, 1): g.box(i * h_ - .02, 0, j * h_ - .02, i * h_ + .02, 2.12, j * h_ + .02, 'alu', lm=0)
        top = (0, 3.02, 0); K = [(-h_ - .04, 2.15, h_ + .04), (h_ + .04, 2.15, h_ + .04), (h_ + .04, 2.15, -h_ - .04), (-h_ - .04, 2.15, -h_ - .04)]
        for i in range(4):
            p, q = np.array(K[i]), np.array(K[(i + 1) % 4]); n = nrm(np.cross(q - p, np.array(top) - p)); [g.add([p, q, top], [n * s] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], 'awning', np.array([(0, 0), (3, 0), (1.5, 1.8)]), 5) for s in (1, -1)]; d = np.array([0, .20, 0]); g.quad(p - d, q - d, q, p, 'awning', lm=0, two=True)
        for i in (-.55, .55): g.box(i - .38, .70, -.9, i + .38, .74, .9, 'alu', lm=0); [g.cyl((i + sx, 0, sz), (i + sx, .70, sz), .014, 'alu', n=5) for sx in (-.3, .3) for sz in (-.8, .8)]
def play(g):
    """the children's corner: a ship to climb with sails of sheet metal, slides, a hexagon of shade over each (OpenStreetMap: two frames; their shape by IMG_7877)"""
    def shade(x, z, R=3.6, H=3.4):
        y = Y(x, z)
        with g.at(x, y, z):
            t = np.arange(6) * math.pi / 3; top = np.array([0, H + 1.15, 0]); V = np.stack([R * np.cos(t), np.full(6, H), -R * np.sin(t)], 1)
            for i in range(6): a, b = V[i], V[(i + 1) % 6]; n = nrm(np.cross(b - a, top - a)); [g.add([a, b, top], [n * s] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], 'tinroof') for s in (1, -1)]; g.cyl((a[0] * .62, 0, a[2] * .62), (a[0] * .62, H + .35, a[2] * .62), .06, 'blue', n=8)
    def deck(x, z, w, d, h_): y = Y(x, z); g.box(x - w / 2, y + h_ - .08, z - d / 2, x + w / 2, y + h_, z + d / 2, 'blue', lm=0); [g.cyl((x + sx * w / 2, y, z + sz * d / 2), (x + sx * w / 2, y + h_ + 1.5, z + sz * d / 2), .055, 'blue', n=8) for sx in (-1, 1) for sz in (-1, 1)]; [g.box(*q, 'sail', lm=0) for q in ((x - w / 2, y + h_ + .1, z - d / 2 - .02, x + w / 2, y + h_ + .95, z - d / 2 + .02), (x - w / 2, y + h_ + .1, z + d / 2 - .02, x + w / 2, y + h_ + .95, z + d / 2 + .02))]
    def slide(x, z, a, h_, l=3.4):
        with g.at(x, Y(x, z), z, ry=a): t = np.linspace(0, 1, 7); p = np.stack([l * t, h_ * (1 - t) ** 1.35 + .28, np.zeros(7)], 1); [g.net(np.stack([p + [0, .22 * abs(s) , s * .26] for s in (-1, -.8, .8, 1)]), 'blue', lm=0, two=True)]
    shade(48.9, 78.0); deck(48.2, 77.0, 2.4, 2.4, 1.5); deck(51.0, 78.6, 1.6, 1.6, 1.2); slide(49.6, 79.0, -60, 1.5); slide(46.8, 76.4, 160, 1.5); y = Y(45.6, 77)
    for x, z, h0 in ((45.0, 76.2, 3.2), (45.2, 76.3, 4.6), (52.6, 77.6, 3.0)): t = np.linspace(-1, 1, 7); g.net(np.stack([[(x + .35 * (1 - q * q) + s * .06, y + h0 + q * .72, z + s * .55) for q in t] for s in (-1, 1)]), 'sail', lm=0, two=True)
    g.cyl((45.1, y, 76.25), (45.1, y + 6.0, 76.25), .05, 'blue', n=8); g.quad((45.1, y + 5.55, 76.25), (45.7, y + 5.55, 76.25), (45.7, y + 5.95, 76.25), (45.1, y + 5.95, 76.25), 'red', lm=0, two=True)
    shade(61.0, 63.2, 3.3, 3.2); deck(60.4, 62.6, 2.2, 2.2, 1.35); deck(62.9, 63.8, 1.6, 1.6, 1.0); slide(61.4, 65.0, -80, 1.35); slide(59.0, 62.0, 170, 1.35)
    for x, z, c in ((41.5, 77.5, 'red'), (39.4, 79.6, 'blue'), (56.0, 57.5, 'red'), (65.8, 56.2, 'blue')): y = Y(x, z); g.box(x - .3, y, z - .3, x + .3, y + .75, z + .3, c, r=.08, lm=0)
    pickets(g, [(29.4, 85.0), (46.4, 71.4), (49.4, 70.9), (59.2, 75.9)], H=1.05, step=2.4, gap=.12)
CAR = os.path.join(HERE, 'cars.json')
def cars(g):
    """cars along the lower road with their noses to the sea, and beside his place in the car park above: plain bodies, no make's; which stood where: IMG_7867 to 7876 as far as they show it, the rest GUESSED"""
    if not os.path.exists(CAR): return
    J = json.load(open(CAR)); r = np.random.default_rng(12)
    def put(x, z, a, k, c, y=None):
        """a: which way its nose points, from north"""
        with g.at(x, Y(x, z) if y is None else y, z, ry=90 - a):
            for part in J[k % len(J)]:
                A = (part['P'], part['N'], np.zeros((len(part['P']), 2)), part['T'], part['mat'])
                if part['mat'] == 'carpaint':
                    with g.tinted(c): g.add(*A, lm=0); g.K[-1] = g.K[-1] * .86
                else: g.add(*A, lm=0)
    # from the south end north, as far as his pictures go: a blue car, a camper van (here a tall one), grey, a black pick-up, grey, white; then white and dark ones, a van
    row = {103: (0, '#31435c'), 99.5: (1, '#2a2d30'), 96: (1, '#5d6266'), 92.6: (2, '#1d1f22'), 89: (2, '#3a3d42'), 85.6: (1, '#6d7278'), 82: (1, '#dfe1e2'), 78.6: (0, '#26282c'), 75: (0, '#e3e4e4'), 71.6: (1, '#e8e8e6'), 68: (0, '#22252a'), 64.6: (0, '#d9dbdc'), 61: (0, '#dfe0e0'), 57.6: (1, '#1b1d20'), 54: (0, '#8d9399'), 50.6: (0, '#2b3f5a')}
    S = [p for p in GR.SHORE if -40 < p[1] < 106]; Q, t = along(S, 3.35)
    for (x, z), (a, b) in zip(Q, t):
        k = min(row, key=lambda q: abs(q - z)); 
        if abs(k - z) < 1.75: kind, c = row[k]
        elif r.random() < .22: continue
        else: kind, c = int(r.integers(4)), ('#dcdedf', '#22252a', '#8d9399', '#b7bcc0', '#5b1f22', '#2b3f5a', '#e6e6e2', '#4a4d50')[int(r.integers(8))]
        n = np.array([-b, a]); f = np.array([a, b]); p = np.array([x, z]) + n * 4.3 + f * -.2; put(*p, math.degrees(math.atan2(a, -b)) - 90 + 32 + 0, kind, c)
    z = 93.55
    for x, k, c in ((55.0, 0, '#0c0d0f'), (52.4, 1, '#5b6470'), (63.0, 0, '#8d9399'), (68.2, 1, '#2b2e33'), (73.5, 0, '#dcdedf'), (44.4, 1, '#d9dbdc'), (39.2, 0, '#5b1f22'), (31.4, 1, '#22252a')): put(x, z, 0, k, c)
    for x, z_, a, k, c in ((3.8, 112.0, 40, 1, '#e8e8e6'), (.6, 114.6, 40, 0, '#a5351f'), (15, 118.8, 180, 0, '#8d9399'), (22.9, 118.8, 0, 1, '#e4e5e5'), (36, 118.8, 0, 2, '#33363b'), (46.6, 108.0, 180, 1, '#b7bcc0'), (57, 108.0, 180, 0, '#23262a'), (12, 126, 32, 1, '#22252a'), (27, 126, 32, 0, '#e6e6e2')): put(x, z_, a, k, c)
def shore(g):
    """the seaward edge of the lower walk: a row of tarred timbers, and further on a low rail of them (IMG_7869, 7876)"""
    r = np.random.default_rng(9); Q, t = along([p for p in GR.SHORE if -44 < p[1] < 112], .62)
    for i, (p, d) in enumerate(zip(Q, t)):
        n = np.array([d[1], -d[0]]); q = p + n * 1.78; h_ = .62 + .16 * r.random() + (.34 if i % 7 == 0 else 0); w = .13 + .03 * r.random(); y = Y(*p) + .1; a = -math.degrees(math.atan2(d[1], d[0]))
        with g.at(q[0], y - .7, q[1], ry=a): g.box(-w, 0, -w, w, .7 + h_, w, 'timber', lm=0)
def boards(g):
    """the board where the walks part, its face left blank; the parking machines; the rocks behind the car park's fence"""
    x, z = 1.5, 40.7; y = Y(x, z); g.lathe_ = None
    with g.at(x, y, z, ry=25): g.lathe([(.20, 0), (.20, .10), (.12, .2), (.08, .5), (.06, .95)], 'postw', 12); g.cyl((0, .9, 0), (0, 2.75, 0), .045, 'postw', n=10); g.box(-.30, 1.15, -.03, .30, 2.45, .03, 'boardb', r=.01, lm=10); g.box(-.27, 1.25, .031, .27, 2.05, .034, 'boardw', lm=0); g.ball(0, 2.82, 0, .07, 'postw', n=10, m=6)
    r = np.random.default_rng(4)
    for x, z, s in ((45.2, 88.4, 1.05), (43.2, 88.0, .8), (41.4, 88.6, .95), (39.4, 88.2, .7), (47.6, 88.7, .75), (37.0, 88.4, .6)):          # rough brown stones, breast high
        n, m = 11, 8; y = Y(x, z); P_ = []
        for j in range(m + 1): f = -math.pi / 2 + math.pi * j / m; P_.append([np.array([x + s * .75 * math.cos(f) * math.cos(a) * (1 + .22 * math.sin(3 * a + j) + .10 * r.normal()), y + s * .55 + s * .85 * math.sin(f) * (1 + .12 * math.sin(2 * a)), z - s * .6 * math.cos(f) * math.sin(a) * (1 + .2 * math.sin(2 * a + 2 * j) + .10 * r.normal())]) for a in np.arange(n) / n * 2 * math.pi])
        P_ = np.array(P_); P_ = np.concatenate([P_, P_[:, :1]], 1); g.net(P_, 'rock', lm=0)
    for x in (33.4, 45.9, 58.6): y = Y(x, 90.2); g.cyl((x, y, 90.1), (x, y + 1.0, 90.1), .03, 'zinc', n=7); g.box(x - .09, y + 1.0, 90.02, x + .09, y + 1.35, 90.18, 'meter', r=.05, lm=0)
def build(g):
    for x, z, a, b in P.TABLES: table(g, x, z, a, b)
    for b in P.BENCHES: bench(g, *b)
    pickets(g, [p for p in GR.RAIL if p[1] < 114 and p[1] > 80.6]); pickets(g, [(-30.9, 77.6)] + [p for p in GR.RAIL if p[1] < 77]); pickets(g, P.FENCE + [(8.2, 12.0), (8.8, 3.0)], H=1.18, step=3.0, gap=.105, mat='flat', post=.035, base=.12, up=.06, w=.010); pickets(g, [(-20.6, 21.4), (-25.8, 12.6), (-26.4, 2.0)], H=1.18, step=3.0, gap=.105, mat='flat', post=.035, base=.12, up=.06, w=.010)
    for x, z, H in P.LAMPS: shorelamp(g, x, z, H, 0 if z < 90 else 35)
    for x, z, H in P.POSTS: acorn(g, x, z, H)
    for x, z, H in P.TWIN: twin(g, x, z, H)
    netfence(g, [(27.6, 90.6), (36, 89.4), (60, 88.6), (82, 89.0)]); play(g); shore(g); boards(g); cars(g)
    for i, (x, z, a) in enumerate(P.GULLS): gull(g, x, z, a, young=i in (1, 9))
    awning(g, -23.6, 14.6 + 9.0, 8); awning(g, -31.0, 18.6, 4); awning(g, 29.0, 33.5, 20)
