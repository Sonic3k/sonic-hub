"""The court before the altar: the paving, the bodhi tree with its lanterns, the stone lion, orchids, the white seated one, the offering chest, the low yellow fence. x east, y up, z south."""
import numpy as np, math
import figures as F, sdf
from altar import card, unit, cluster, stems, tub, TEA, YORC, ROSE, YEL, LILY
def view(eye, az, up, f=1201.8, W=1600, H=1200):
    """a camera that stood there: gives where a picture's point lies at a depth (along its axis)"""
    a, e = math.radians(az), math.radians(up); F_ = np.array([math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e)]); R = np.array([math.cos(a), 0, math.sin(a)]); U = np.cross(R, F_); eye = np.array(eye, float); return lambda u, v, d: eye + (F_ + R * (u - W / 2) / f - U * (v - H / 2) / f) * d
V76 = view((-8.62, 1.35, -7.80), 133.6, 11.0)                              # where he stood for IMG_9076 (the trunk, the lanterns, the orchids are laid out from it)
def ground(g):
    # poured concrete in slabs with saw cuts, the band of stamped slate before the altar, the bed under the tree
    P0, P1 = -10.32, -6.90; W, E_ = -13.2, -5.35
    def slab(x0, z0, x1, z1, mat, lm, y=0): g.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], mat, uv=[[x0, -z1], [x1, -z1], [x1, -z0], [x0, -z0]], lm=lm)
    slab(W, P0, E_, P1, 'slate', 30); slab(-15.98, P0, W, P1, 'concrete', 14); slab(-15.98, P1, E_, -1.0, 'concrete', 26); slab(-15.98, -14.2, E_, P0, 'concrete', 24); slab(-15.98, -1.0, E_, 7.2, 'concrete', 20)
    slab(-46, -.65, -15.98, 7.2, 'concrete', 8); slab(-46, -28.4, -22, -14.2, 'concrete', 6); slab(-22, -28.4, E_, -14.2, 'concrete', 13); slab(E_, -28.4, -1.7, -17.2, 'concrete', 8); g.quad([-1.7, 0, -17.2], [2.35, 0, -17.2], [2.35, 0, -28.4], [-1.7, 0, -28.4], 'concrete', lm=7)
    J = [((W, P0), (E_, P0)), ((W, P1), (E_, P1)), ((-15.9, -3.1), (E_, -3.1)), ((-15.9, .7), (E_, .7)), ((-12.2, P1), (-12.2, 7.2)), ((-8.4, P1), (-8.4, 7.2)), ((-12.2, -14.2), (-12.2, P0)), ((-8.4, -14.2), (-8.4, P0)), ((-46, 3.4), (E_, 3.4)), ((-20, -.6), (-20, 7.2)), ((-24, -.6), (-24, 7.2)), ((-28, -.6), (-28, 7.2)), ((-22, -14.2), (-22, -28)), ((-14, -14.2), (-14, -28)), ((-46, -20.6), (E_, -20.6))]
    for (a, b), (c, d) in J: v = unit([c - a, 0, d - b]); n = np.array([-v[2], 0, v[0]]) * .007; p, q = np.array([a, .0016, b]), np.array([c, .0016, d]); g.quad(p + n, q + n, q - n, p - n, 'joint', lm=0) if np.cross(q - p, -n * 2)[1] > 0 else g.quad(p - n, q - n, q + n, p + n, 'joint', lm=0)
def lantern6(g, p, R=.150, seed=0, cord=.6):
    """a six-sided lantern of printed cloth in two storeys, each wider at its foot, their undersides showing; a knot and a tassel hang from it"""
    x, y, z = p; a = np.arange(7) * math.pi / 3 + .3 * seed; k = R / .150
    def band(r0, y0, r1, y1, m, pic=False, both=False):
        for i in range(6):
            A, B = (np.array([math.cos(t), -math.sin(t)]) for t in (a[i], a[i + 1])); q = [[x + A[0] * r0, y0, z + A[1] * r0], [x + B[0] * r0, y0, z + B[1] * r0], [x + B[0] * r1, y1, z + B[1] * r1], [x + A[0] * r1, y1, z + A[1] * r1]]; g.quad(*q, m, uv=[[0, 0], [1, 0], [1, 1], [0, 1]] if pic else None, lm=0)
            if both: g.quad(q[1], q[0], q[3], q[2], 'clothin', lm=0)
    band(R, y, R * .90, y + .098 * k, 'clothl', True); band(R * .90, y + .098 * k, R * .42, y + .128 * k, 'clothr'); band(R * .56, y - .040 * k, R, y, 'clothr'); band(R * .74, y - .118 * k, R * .59, y - .043 * k, 'clothl', True); band(R * .12, y - .165 * k, R * .74, y - .118 * k, 'clothr')
    for i in range(6):
        A = np.array([math.cos(a[i]), 0, -math.sin(a[i])])
        for r0, y0, r1, y1 in ((R, y, R * .90, y + .098 * k), (R * .74, y - .118 * k, R * .59, y - .043 * k)): g.cyl([x + A[0] * r0, y0, z + A[2] * r0], [x + A[0] * r1, y1, z + A[2] * r1], .0034, 'gold', n=4, caps=False)
    g.ball(x, y - .185 * k, z, .020, 'silkred', n=10, m=6); g.cyl([x, y - .230 * k, z], [x, y - .195 * k, z], .008, 'gold', n=6)
    for i in range(12): t = i * .5236; g.quad(*[[x + q * math.cos(t) + s * .003, h, z + q * math.sin(t)] for q, h, s in ((.013, y - .37 * k, -1), (.013, y - .37 * k, 1), (.006, y - .23 * k, 1), (.006, y - .23 * k, -1))], 'silkred', two=True, lm=0)
    g.cyl([x, y + .125 * k, z], [x, y + .125 * k + cord, z], .0025, 'silkred', n=4, caps=False); g.lamp('cloth', 0, [x, y + .045 * k, z], r=.035)
def bez(P, n=9):
    """a smooth way through points"""
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P)):
        for t in np.linspace(0, 1, n, endpoint=i == len(P) - 1 and True or False): a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
def tree(g):
    """the bodhi tree: several stems out of one foot, laid out from IMG_9076; its crown by the aerial picture"""
    r = np.random.default_rng(12); v = V76; base = np.array([-6.62, 0, -6.05])
    def S(px, r0, r1, n=6): P = [base + [.10 * (p[0] - 1360) / 100 * .5, .0, 0] if len(p) == 1 else v(*p) for p in px]; return bez(P, n), r0, r1
    foot = lambda dx, dz: base + np.array([dx, 0, dz])
    st = [([foot(-.05, -.05), v(708, 700, 2.45), v(690, 430, 2.45), v(610, 260, 2.5), v(570, 100, 2.6), v(545, -60, 2.8), v(500, -330, 3.4)], .15, .07), ([foot(.0, -.16), v(690, 640, 2.7), v(620, 470, 2.75), v(560, 330, 2.7), v(505, 250, 2.6)], .10, .075),
        ([v(610, 262, 2.52), v(500, 238, 2.42), v(400, 252, 2.35), v(280, 245, 2.35), v(150, 215, 2.4), v(48, 132, 2.5), v(-10, 40, 2.7), v(-90, -160, 3.0)], .085, .045), ([v(-10, 40, 2.7), v(-190, -40, 3.0), v(-420, -60, 3.5)], .032, .014), ([v(280, 245, 2.35), v(60, 130, 2.5), v(-140, 30, 2.8)], .030, .012),
        ([foot(.14, .02), v(760, 700, 2.6), v(872, 580, 2.65), v(985, 390, 2.7), v(1070, 295, 2.75), v(1150, 200, 2.8), v(1310, 85, 2.9), v(1480, 5, 3.1), v(1700, -120, 3.6)], .115, .040), ([v(872, 580, 2.65), v(960, 540, 2.8), v(1140, 395, 2.9), v(1310, 372, 3.0), v(1500, 262, 3.1), v(1610, 225, 3.3), v(1850, 160, 3.9)], .070, .022),
        ([foot(.05, .10), v(745, 660, 2.9), v(790, 420, 3.0), v(815, 240, 3.0), v(880, 100, 3.1), v(930, -80, 3.3), v(990, -330, 3.9)], .085, .040), ([foot(.0, .12), v(715, 560, 3.1), v(735, 300, 3.2), v(760, 160, 3.2), v(735, 30, 3.3), v(690, -160, 3.7)], .065, .028), ([v(690, 430, 2.45), v(745, 250, 2.6), v(800, 40, 2.8), v(850, -140, 3.2)], .060, .030),
        ([v(545, -60, 2.8), v(420, -190, 3.2), v(250, -330, 3.9)], .055, .020), ([v(1150, 200, 2.8), v(1190, 40, 2.9), v(1230, -170, 3.3)], .045, .018), ([v(930, -80, 3.3), v(1100, -250, 3.7), v(1300, -400, 4.3)], .040, .016)]
    ends = []
    for P, a, b in st: Q = bez(P, 5); rr = np.linspace(a, b, len(Q)); rr[0] *= 1.25 if Q[0][1] < .2 else 1; g.tube(Q, rr, 'bark', n=10 if a > .06 else 7, lm=0, caps=False); ends += [(q, w) for q, w in zip(Q, rr) if q[1] > 2.0]
    with g.at(*base): g.lathe([(.42, -.02), (.33, .06), (.24, .20), (.19, .42)], 'bark', n=14, lm=0)
    # the crown: boughs out to an egg-shaped skin, twigs from them, a leaf at every hand's breadth, hanging
    c0, R_ = np.array([-6.3, 5.0, -5.2]), np.array([4.7, 3.1, 4.6]); E = np.array([q for q, _ in ends]); lv = []
    boughs = []
    for i in range(84):
        d = unit(r.normal(0, 1, 3) * [1, .9, 1]); d[1] = d[1] if d[1] > -.55 else -.55 + .1 * r.random(); t = c0 + d * R_ * (.72 + .28 * r.random()); s = E[np.argmin(((E - t) ** 2).sum(1) + (E[:, 1] > t[1] + .8) * 4)]; m = (s + t) / 2 + np.array([0, .35 + .3 * r.random(), 0]) + r.normal(0, .12, 3); Q = bez([s, m, t], 5); L = np.linalg.norm(t - s); g.tube(Q, np.linspace(.012 + .006 * L, .005, len(Q)), 'bark', n=5, lm=0, caps=False); boughs.append(Q)
    low = [(-8.7, 2.75, -8.6), (-8.1, 2.55, -8.9), (-7.4, 2.62, -9.2), (-6.7, 2.60, -9.3), (-9.2, 2.85, -7.9), (-9.4, 2.9, -6.9), (-9.3, 2.75, -5.6), (-8.6, 2.62, -4.6), (-7.5, 2.55, -3.6), (-6.0, 2.6, -9.0), (-5.2, 2.75, -8.4), (-8.9, 2.60, -9.3), (-7.9, 2.42, -8.35), (-8.4, 2.45, -8.0)]           # the boughs that hang low over the altar (9050, 9064)
    for t in low: t = np.array(t); s = E[np.argmin(((E - t - [0, 1.2, 0]) ** 2).sum(1))]; Q = bez([s, (s + t) / 2 + [0, .75, 0], t + [0, .22, 0], t], 5); g.tube(Q, np.linspace(.022, .004, len(Q)), 'bark', n=5, lm=0, caps=False); boughs += [Q, Q, Q]
    for Q in boughs:
        for k in range(17):
            i = int(len(Q) * (.35 + .65 * r.random())) - 1; p = Q[min(i, len(Q) - 1)]; d = unit(r.normal(0, 1, 3) * [1, .45, 1]); L = .35 + .5 * r.random(); W = [p, p + d * L * .5 + [0, .03, 0], p + d * L - [0, .12 * L, 0]]; g.tube(W, [.0045, .0035, .002], 'twig', n=3, lm=0, caps=False)
            for t in np.arange(.18, 1.02, .115 / L): q = W[0] * (1 - t) + W[2] * t + [0, .03 * math.sin(3.1 * t), 0]; lv.append(q)
    n = 0
    for q in lv:
        if q[1] < 2.22: continue
        a = r.random() * 6.283; s = .125 + .055 * r.random(); t = np.array([math.cos(a), 0, math.sin(a)]); down = unit([.35 * r.normal(), -1, .35 * r.normal()]); t = unit(t - down * (t @ down)); k = int(r.choice(4, p=[.40, .32, .20, .08])); u0 = k * .25; hw, hh = s * .40, s * .5; c = q + down * hh; A = t * hw; p = [c + down * hh - A, c + down * hh + A, c - down * hh + A, c - down * hh - A]
        g.quad(*p, 'bode', uv=[[u0, 0], [u0 + .25, 0], [u0 + .25, 1], [u0, 1]], lm=0); n += 1
    print('  bodhi leaves', n); return boughs
def build(g):
    r = np.random.default_rng(31); ground(g); tree(g)
    g.solid([-7.15, 0, -6.5], [-5.3, 3, -4.4]); g.solid([-8.35, 0, -7.1], [-7.65, 1.2, -6.4]); g.solid([-8.0, 0, -6.5], [-7.4, 1.4, -5.9]); g.solid([-7.2, 0, -7.65], [-6.4, 1.2, -6.4])
    # the bed under it: soil, a ring of field stones
    with g.at(-6.35, 0, -5.45): g.disc(1.12, .035, 'soil', n=28, lm=14); [g.ball(1.14 * math.cos(a), .05, 1.14 * math.sin(a), .13 + .05 * r.random(), 'stone', n=9, m=6, sy=.62) for a in np.arange(26) * .2417 if not (3.4 < a < 4.4)]
    # the lion on its block, on the edge between slate and concrete, looking north-west to the altar's front
    with g.at(-8.02, 0, -6.78, ry=-62): sdf.put(g, F.lion(), 'marble')
    # the orchids in their green tub on a white iron stand, dressed with yellow net
    ox, oz = -7.72, -6.22
    with g.at(ox, 0, oz):
        for a in np.arange(4) * 1.5708 + .4: g.tube([[.14 * math.cos(a), .50, .14 * math.sin(a)], [.20 * math.cos(a), .30, .20 * math.sin(a)], [.15 * math.cos(a), .12, .15 * math.sin(a)], [.22 * math.cos(a), .0, .22 * math.sin(a)]], .009, 'whitei', n=6)
        for R, y in ((.215, .50), (.20, .50), (.11, .50), (.16, .13)): g.lathe([(R - .006, y - .006), (R + .006, y - .006), (R + .006, y + .006), (R - .006, y + .006)], 'whitei', n=24, lm=0)
        for k in range(8): a = k * .7854; g.tube([[.11 * math.cos(a), .5, .11 * math.sin(a)], [.16 * math.cos(a + .3), .5, .16 * math.sin(a + .3)], [.205 * math.cos(a), .5, .205 * math.sin(a)]], .005, 'whitei', n=5)
        g.lathe([(.12, .51), (.135, .53), (.175, .70), (.190, .80), (.200, .81), (.200, .835), (.185, .835)], 'tubceladon', n=22, lm=0, sharp=(3, 4, 5)); g.disc(.185, .82, 'soil', n=20)
        for i in range(66):                                                # long narrow leaves that arch over
            a = r.random() * 6.283; L = .55 + .38 * r.random(); s = .35 + .75 * r.random(); w = .011 + .004 * r.random(); o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); t = np.linspace(0, 1, 7); C = np.array([o * (.04 + s * L * k ** 1.5 * .8) + [0, .82 + L * (k - .42 * s * k ** 2.6), 0] for k in t]); W = w * (1 - t ** 5)[:, None] * q; g.net(np.array([C - W, C + W]), 'blade2', lm=0, two=True)
        for i in range(9):                                                 # spikes of yellow orchids
            a = i * .70 + r.random() * .4; o = np.array([math.cos(a), 0, math.sin(a)]); H = .62 + .28 * r.random(); P = [o * (.05 + .16 * k ** 1.3) + [0, .82 + H * k, 0] for k in np.linspace(0, 1, 6)]; g.tube(P, .0045, 'stalk', n=5, caps=False); [cluster(g, np.array(P[5]) * (1 - k) + np.array(P[2]) * k, 1, .035, r, 'bloom', YORC, (.095, .095), look=(o[0], .1, o[2])) for k in np.linspace(0, 1, 9)]
        for i in range(9): a = i * .698; o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); t = np.linspace(0, 1, 7); u = np.linspace(-1, 1, 7); g.net(np.array([[o * (.19 + .13 * math.sin(k * 3.14) + .015 * math.sin(m * 7 + i)) + q * m * (.03 + .13 * math.sin(math.pi * min(1, k * .8 + .2))) + [0, .84 - .42 * k * (1 - .25 * m * m) + .05 * math.sin(k * 3.14), 0] for m in u] for k in t]), 'net', lm=0, two=True)
        for i in range(3): a = i * 2.1 + .9; o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); s = np.linspace(0, 2 * math.pi, 15); g.net(np.array([[o * (.24 + w) + q * (.13 * math.cos(k)) + [0, .77 + .10 * math.sin(k), 0] for k in s] for w in (-.03, .06)]), 'net', lm=0, two=True)
    # the white stone one that sits behind, on a low block
    with g.at(-6.72, 0, -5.02, ry=-58): g.box(-.36, 0, -.28, .36, .46, .28, 'stone2', r=.02, lm=16); sdf.put(g, [(V + [0, .46, 0]) if i == 0 else V for i, V in enumerate(F.white())], 'marble')
    # the offering chest: carved red wood, words on the side to the court
    with g.at(-6.82, 0, -7.02, ry=-105):
        g.box(-.54, .055, -.33, .54, 1.14, .33, 'chest', r=.008, lm=26, grain='x', skip='Z'); g.box(-.59, 1.14, -.38, .59, 1.20, .38, 'chest', r=.010, lm=24, grain='x'); g.box(-.57, .0, -.36, .57, .11, .36, 'chest', r=.008, lm=16); g.picture([-.54, .11, .331], [.54, .11, .331], [.54, 1.14, .331], [-.54, 1.14, .331], 'carving', lm=44); g.box(-.16, 1.200, -.02, .16, 1.2015, .02, 'dark', lm=0)
    # a lamp of glass and iron on a drum of glazed clay
    with g.at(-7.42, 0, -6.58, ry=12):
        g.lathe([(.12, .0), (.13, .03), (.145, .12), (.155, .30), (.145, .47), (.125, .58), (.12, .62)], 'drum', n=20, lm=0); g.disc(.12, .62, 'drum', n=20); [g.box(x - .011, .63, z - .011, x + .011, 1.13, z + .011, 'iron', lm=0) for x in (-.115, .115) for z in (-.115, .115)]; g.box(-.14, .62, -.14, .14, .645, .14, 'iron', lm=0); g.box(-.135, 1.12, -.135, .135, 1.15, .135, 'iron', lm=0); g.box(-.09, 1.15, -.09, .09, 1.18, .09, 'iron', lm=0)
        for q in (([-.115, .645, .115], [.115, .645, .115], [.115, 1.12, .115], [-.115, 1.12, .115]), ([.115, .645, .115], [.115, .645, -.115], [.115, 1.12, -.115], [.115, 1.12, .115]), ([.115, .645, -.115], [-.115, .645, -.115], [-.115, 1.12, -.115], [.115, 1.12, -.115]), ([-.115, .645, -.115], [-.115, .645, .115], [-.115, 1.12, .115], [-.115, 1.12, -.115])): g.quad(*q, 'pane', lm=0)
    # ── what hangs in the tree ──
    L6 = [(V76(405, 195, 2.05), 1), (V76(196, 455, 4.6), 2), (V76(1244, 520, 3.9), 3), ((-9.72, 2.52, -8.30), 0), ((-8.35, 2.62, -10.9), 4), ((-10.4, 2.95, -4.6), 5), ((-7.6, 2.9, -3.0), 2), ((-5.4, 3.0, -9.0), 1)]
    for p, s in L6: lantern6(g, p, seed=s, cord=.55)
    lantern6(g, V76(1545, 510, 4.4), R=.13, seed=3, cord=.5)
    for p in (V76(72, 385, 3.4), V76(-260, 420, 4.0), (-4.7, 2.35, -4.0), (-8.0, 2.55, -2.6)):                     # green pots on wires, their plants hanging over
        p = np.array(p, float)
        with g.at(*p): g.disc(.075, -.13, 'potgreen', n=16, up=False); g.lathe([(.075, -.13), (.105, -.02), (.125, .06), (.128, .075), (.112, .075)], 'potgreen', n=16, lm=0); [g.cyl([.12 * math.cos(a), .07, .12 * math.sin(a)], [0, .55, 0], .0016, 'steel', n=3, caps=False) for a in (0, 2.09, 4.19)]
        cluster(g, p + [0, .10, 0], 16, .15, r, 'tea', TEA, (.17, .17), look=(0, 1, 0)); cluster(g, p + [0, .10, 0], 5, .15, r, 'bloom', ROSE, (.05, .05))
    for i in range(46):                                                    # clear rods and small glass stars of light, unlit by day
        a, q = r.random() * 6.283, r.random() ** .5; x, z = -6.6 + 4.3 * q * math.cos(a), -5.6 + 4.2 * q * math.sin(a); y = 2.55 + 1.2 * r.random(); g.cyl([x, y, z], [x, y + .30, z], .0065, 'rod', n=6, lm=0); g.cyl([x, y + .30, z], [x, y + .62, z], .0012, 'steel', n=3, caps=False)
    for i in range(26): a, q = r.random() * 6.283, r.random() ** .5; x, z = -6.4 + 3.9 * q * math.cos(a), -5.6 + 3.9 * q * math.sin(a); y = 2.9 + 1.5 * r.random(); g.ball(x, y, z, .022, 'ledb' if i % 3 else 'ledg', n=6, m=4)
    with g.at(-9.05, 0, -8.80): g.quad([-.13, .009, .44], [.13, .009, .44], [.13, .009, -.44], [-.13, .009, -.44], 'mat', lm=30)      # the red mat before the yellow cloth (9059), the blue cross of tape
    for a in (28, -34):
        with g.at(-8.76, 0, -7.47, ry=a + 60): g.quad([-.19, .0045, .024], [.19, .0045, .024], [.19, .0045, -.024], [-.19, .0045, -.024], 'tape', lm=0)
    barrel(g, -6.35, -9.35, r, 1.45); barrel(g, -5.75, -10.9, r, 1.25); flood(g); fence(g, r)
def flood(g):
    """the pole by the bamboo with two lamps at its head: the white light that lies over the court in his pictures (9091)"""
    x, z = -4.1, -13.1; g.solid([x - .12, 0, z - .12], [x + .12, 3, z + .12]); g.cyl([x, 0, z], [x, 6.7, z], .055, 'iron', n=9); g.cyl([x - .35, 6.55, z + .10], [x + .35, 6.55, z - .10], .025, 'iron', n=6)
    for s in (-1, 1):
        c = np.array([x + s * .34, 6.62, z - s * .10]); f = unit([-.55 + .22 * s, -.62, .62 - .1 * s]); a = unit(np.cross(f, [0, 1, 0])); b = np.cross(f, a) * -1; q = [c + f * .07 + a * u + b * v for u, v in ((-.16, -.11), (.16, -.11), (.16, .11), (-.16, .11))]; g.quad(*(q if np.dot(np.cross(q[1] - q[0], q[3] - q[0]), f) > 0 else q[::-1]), 'floodl', lm=0)
        for i in range(4): p0, p1 = q[i], q[(i + 1) % 4]; g.quad(p1, p0, p0 - f * .10, p1 - f * .10, 'iron', lm=0, two=True)
        u, v = q[1] - q[0], q[3] - q[0]; u, v = (u, v) if np.dot(np.cross(u, v), f) > 0 else (v, u); g.lamp('flood', 1, q[0] + f * .01, u, v); g.lamp('spill', 0, c + f * .16, r=.05)
def barrel(g, x, z, r, h):
    """a half barrel with a clipped shrub in it"""
    g.solid([x - .42, 0, z - .42], [x + .42, 1.2, z + .42])
    with g.at(x, 0, z):
        n = 22; g.lathe([(.27, .0), (.315, .22), (.335, .44)], 'stave', n=n, lm=0); g.lathe([(.310, .44), (.300, .38)], 'stave', n=n, lm=0); g.disc(.335, .44, 'stave', n=n, r0=.310); g.disc(.302, .385, 'soil', n=n); [g.lathe([(R + .004, y), (R + .009, y + .002), (R + .009, y + .036), (R + .004, y + .038)], 'iron', n=n, lm=0) for R, y in ((.283, .06), (.328, .34))]
    for i in range(6): a = i * 1.05 + r.random() * .4; o = np.array([math.cos(a), 0, math.sin(a)]); P = [np.array([x, .38, z]) + o * k * .30 + [0, (h - .38) * k ** .8 * .8, 0] for k in np.linspace(0, 1, 5)]; g.tube(P, [.015, .012, .009, .006, .003], 'twig', n=5, caps=False); [card(g, P[2 + j % 3] + r.normal(0, .10, 3) + [0, .1, 0], unit(np.cross([0, 1, 0], o) + r.normal(0, .3, 3)) * .15, unit([o[0] * .4, 1, o[2] * .4]) * .16, 'tea', TEA[j % 2]) for j in range(9)]
def fence(g, r):
    """the low yellow iron fence along the avenue: posts of plaster with pale caps, bars, a row of rings at the foot; flowers and pots along it"""
    x = -5.1; Z = [-11.9, -10.0, -8.0, -5.6, -3.2, -.8, 1.6, 4.0, 6.4]
    for z in Z: g.box(x - .17, 0, z - .17, x + .17, 1.02, z + .17, 'post', lm=12); g.box(x - .22, 1.02, z - .22, x + .22, 1.10, z + .22, 'cap', r=.012, lm=10)
    for a, b in zip(Z[:-1], Z[1:]):
        if a == -8.0: continue                                             # the gate to the pavement stands open there
        g.solid([x - .12, 0, a - .2], [x + .12, 1.2, b + .2]); a, b = a + .17, b - .17
        for y in (.10, .27, .84): g.box(x - .012, y, a, x + .012, y + .026, b, 'yellowi', lm=0)
        n = int((b - a) / .125); [g.cyl([x, .29, a + (b - a) * (k + .5) / n], [x, .85, a + (b - a) * (k + .5) / n], .0065, 'yellowi', n=5, caps=False) for k in range(n)]; m = int((b - a) / .145)
        for k in range(m): c = a + (b - a) * (k + .5) / m; t = np.linspace(0, 2 * math.pi, 11); g.tube([[x, .199 + .066 * math.sin(q), c + .066 * math.cos(q)] for q in t], .006, 'yellowi', n=4, caps=False)
    for i in range(15): z = -11.5 + 1.2 * i; k = i % 3; stems(g, x + .55 + .15 * r.random(), .15, z, 5, .85, .6, r, 'tea', TEA, .13, cards=2, bow=.3) if not -8.2 < z < -5.8 else None; cluster(g, (x + .5, .75 + .25 * r.random(), z), 7, .30, r, 'bloom', ROSE if k else LILY, (.075, .075)) if not -8.2 < z < -5.8 else None
    for z in (-9.7, -8.9, -4.6, -3.9, -1.9, .4): tub(g, x - .42, z, r, .85 + .3 * r.random(), R=.15, leaves=20, bloom=4, pot='terracotta' if z < -5 else 'potdark')
