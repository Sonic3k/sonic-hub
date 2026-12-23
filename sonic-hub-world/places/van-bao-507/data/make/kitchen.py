"""The kitchen, the washing corner and the bathroom (video 2:05–2:31, 3:08–3:10)."""
from flat import *
KW = 'kitchenwood'
def kdoor(k, x0, x1, y0, y1, z, kind='solid', hand=1, m=KW):
    """a cupboard door on a front at z: 'solid' a raised panel, 'louvre' slats, 'glass'"""
    f = .055; b = lambda *q, **o: k.box(*q, m, r=.003, lm=0, **o); g = .0025; x0 += g; x1 -= g; t = .018
    b(x0, y0, z, x0 + f, y1, z + t, grain='y'); b(x1 - f, y0, z, x1, y1, z + t, grain='y'); b(x0 + f, y0, z, x1 - f, y0 + f, z + t, grain='x'); b(x0 + f, y1 - f, z, x1 - f, y1, z + t, grain='x')
    if kind == 'solid': field(k, rect(x0 + f, y0 + f, x1 - f, y1 - f), [(0, z + .006), (.004, z + .006), (.03, z + .015)], m, lm=0)
    elif kind == 'louvre':
        k.box(x0 + f, y0 + f, z, x1 - f, y1 - f, z + .004, m, skip='z', lm=0)
        for y in np.arange(y0 + f + .008, y1 - f - .008, .024): beam(k, (x0 + f, y, z + .01), (x1 - f, y, z + .01), .02, .005, m, up=(0, .8, -.6), lm=0)
    else: k.quad((x0 + f, y0 + f, z + .009), (x1 - f, y0 + f, z + .009), (x1 - f, y1 - f, z + .009), (x0 + f, y1 - f, z + .009), 'glass', lm=0)
    hx = x1 - f / 2 if hand > 0 else x0 + f / 2; hy = y1 - .1 if y0 < 1 else y0 + .1; k.box(hx - .008, hy - .045, z + t, hx + .008, hy + .045, z + t + .02, 'steel', r=.004, lm=0)
def kitchen(k, y='2013'):
    X0, Z0, X1, Z1 = D.KIT; ch, cd = .82, .63; L = Z1 - Z0
    with east(k, X1, Z0):                                                              # its own x runs south from the north wall
        X = lambda z: z - Z0
        a0 = 0. if y == '2013' else X(3.665)                                           # until the summer of 2012 at least the refrigerator stood at this end, the counter began after it (22/9/2012)
        k.box(a0, .1, .02, L, ch - .035, cd - .045, KW, skip='Xzy' if a0 else 'xXzy', lm=30); k.box(a0, 0, .03, L, .1, cd - .07, 'trim', skip='xXzyY', lm=30); k.box(a0, .085, cd - .07, L, .1, cd - .03, 'cream', lm=0)
        ds = [(3.03, 3.34, 'solid', 1), (3.34, 3.65, 'solid', -1), (3.65, 4.05, 'louvre', 1), (4.05, 4.45, 'louvre', -1), (4.45, 4.86, 'solid', 1), (4.86, 5.27, 'solid', 1), (5.27, 5.68, 'solid', -1), (5.68, 6.08, 'solid', -1)]
        for a, b, kind, h in [d for d in ds if X(d[0]) >= a0 - .02]: kdoor(k, X(a), X(b), .1, ch - .045, cd - .045, kind, h)
        # the black stone, with a hole for the sink
        zs, r = 3.98, .205; k.panel((a0, ch, cd), (1, 0, 0), (0, 0, -1), L - a0, cd, 'granite', [(X(zs) - r - a0, cd - .30 - r, X(zs) + r - a0, cd - .30 + r)], lm=70); k.box(a0, ch - .035, cd - .02, L, ch, cd, 'granite', r=.004, skip='Yz', lm=30)
        # sink: a round bowl in a steel tray with a grooved drainer
        cx, cz = X(zs), .30; t = np.linspace(0, 2 * math.pi, 37)[:-1]
        o = [(cx + .245 * math.cos(a), cz + .235 * math.sin(a)) for a in np.linspace(math.pi / 2, 1.5 * math.pi, 15)] + [(cx + .36, cz - .235)] + [(cx + .36 + .36 + .05 * math.cos(a), cz + .235 * math.sin(a) * (1 if abs(math.sin(a)) < 1 else 1)) for a in np.linspace(-math.pi / 2, math.pi / 2, 9)] + [(cx + .36, cz + .235)]
        import mapbox_earcut as E
        ring = [(cx + r * math.cos(a), cz + r * math.sin(a)) for a in t]; P = np.array(o + ring); T = E.triangulate_float64(P, np.array([len(o), len(P)], np.uint32)).reshape(-1, 3).astype(int); Q = np.c_[P[:, 0], np.full(len(P), ch + .004), P[:, 1]]; a_, b_, c_ = Q[T[:, 0]], Q[T[:, 1]], Q[T[:, 2]]; s = np.cross(b_ - a_, c_ - a_)[:, 1]; T[s < 0] = T[s < 0][:, ::-1]; k.add(Q, np.tile([0, 1, 0], (len(Q), 1)), P, T, 'steelm', lm=0)
        with k.at(cx, 0, cz): k.lathe([(r + .02, ch + .004), (r + .012, ch + .008), (r, ch + .004), (.2, ch - .02), (.185, ch - .11), (.14, ch - .145), (.03, ch - .15), (1e-4, ch - .15)], 'steelm', 36, lm=0)
        for i in range(10): xg = cx + .3 + i * .042; k.box(xg, ch + .004, cz - .17, xg + .014, ch + .009, cz + .17, 'steelm', r=.003, lm=0)
        k.tube([(cx + .02, ch + .24, .015), (cx + .02, ch + .24, .06)], .016, 'chrome', n=12); k.tube([(cx - .05, ch + .24, .05), (cx + .09, ch + .24, .05)], .013, 'chrome', n=12); k.tube([(cx + .02, ch + .25, .06), (cx + .03, ch + .33, .08), (cx + .06, ch + .34, .16), (cx + .07, ch + .32, .2)], .011, 'chrome', n=10)
        # tiles behind: white at the north end, cream further on, a border of brown flowers
        k.panel((0, ch, .004), (1, 0, 0), (0, 1, 0), X(3.51), 1.3, 'whitetile', lm=60); k.panel((X(3.51), ch, .004), (1, 0, 0), (0, 1, 0), L - X(3.51), .5, 'creamtile', lm=60, uv0=(0, 0)); k.panel((X(3.51), ch + .5, .005), (1, 0, 0), (0, 1, 0), L - X(3.51), .1, 'border', lm=60, uv0=(0, 0)); k.panel((X(3.51), ch + .6, .004), (1, 0, 0), (0, 1, 0), L - X(3.51), .12, 'creamtile', lm=60, uv0=(0, 0))
        # the cupboards on the wall
        uy, ut, ud = 1.5, 2.14, .33; a = X(3.52); k.box(a, uy, .0, L, ut, ud - .02, KW, skip='zZ', lm=36); k.box(a, uy, .005, L, ut, .012, KW, skip='z', lm=30); k.box(a - .012, ut, 0, L, ut + .03, ud + .015, KW, r=.006, grain='x')
        us = [(3.52, 3.93, 'glass', 1), (3.93, 4.34, 'glass', -1), (4.34, 4.75, 'solid', 1), (4.75, 5.16, 'solid', -1), (5.16, 5.57, 'solid', 1), (5.57, 5.8, 'solid', -1)]
        for p, q, kind, h in us: kdoor(k, X(p), X(q), uy + .004, ut - .004, ud - .02, kind, h)
        for yy in (uy + .3,): k.box(a + .02, yy, .015, X(4.34), yy + .012, ud - .04, KW, lm=0)
        for i in range(9):                                                           # plates standing in the glazed cupboards, bowls below
            with k.at(X(3.6) + i * .075, uy + .115, .15, rz=90): plate(k, .1)
        for i in range(7):
            with k.at(X(3.62) + i * .1, uy + .314, .15): bowl(k, .05, .05); 
            with k.at(X(3.62) + i * .1, uy + .345, .15): bowl(k, .05, .05)
        # the plate rack hung under them, the box for knives and chopsticks, the hood
        for z in (.04, .28): k.cyl((X(3.62), 1.24, z), (X(4.42), 1.24, z), .005, 'chrome', n=8); k.cyl((X(3.62), 1.31, z), (X(4.42), 1.31, z), .003, 'chrome', n=6)
        for i in range(21): k.cyl((X(3.62) + i * .04, 1.24, .04), (X(3.62) + i * .04, 1.24, .28), .0022, 'chrome', n=5, caps=False)
        for x in (X(3.62), X(4.42)): [k.cyl((x, 1.24, z), (x, uy, z), .005, 'chrome', n=6, caps=False) for z in (.04, .28)]
        for i in range(8):
            with k.at(X(3.68) + i * .042, 1.35, .16, rz=84): plate(k, .1 + .01 * (i % 3 == 0))
        for i in range(4):
            with k.at(X(4.08) + i * .085, 1.27, .16, rz=70): bowl(k, .055, .055)
        with k.at(X(4.52), 1.2, .12, rz=-16): k.box(-.06, 0, -.05, .06, .13, .05, 'pl#8a8a86', r=.006, skip='Y'); [k.cyl((x, .04, z), (x * 1.3, .26, z * 1.4), .0045, 'mt#' + c, n=6) for x, z, c in ((-.03, 0, '3a2a20'), (0, .02, '7a4a2a'), (.03, -.01, '2a2a2c'), (.02, .02, '9a6a3a'), (-.01, -.02, '5a3a2a'))]
        for xs in (X(3.55), X(4.46)):                                                     # the rack's two cheeks, rounded below
            with k.at(xs, 0, 0, m=np.array([[0, -1, 0, 0], [0, 0, 1, 0], [-1, 0, 0, 0], [0, 0, 0, 1.]]) @ np.eye(4)):
                pass
            q = [(0, uy), (.31, uy), (.31, 1.3), (.27, 1.21), (.18, 1.17), (0, 1.17)]; n = len(q); f = np.array([[.0, y, z] for z, y in q]); T3 = [[0, i, i + 1] for i in range(1, n - 1)]
            k.add(f + [xs - .011, 0, 0], [[-1, 0, 0]] * n, f[:, [1, 2]], T3 if np.cross(f[1] - f[0], f[2] - f[0])[0] < 0 else [t[::-1] for t in T3], KW, lm=0); k.add(f + [xs + .011, 0, 0], [[1, 0, 0]] * n, f[:, [1, 2]], [t[::-1] for t in T3] if np.cross(f[1] - f[0], f[2] - f[0])[0] < 0 else T3, KW, lm=0)
            for i in range(n):
                a_, b_ = f[i], f[(i + 1) % n]; nn = nrm(np.cross([1, 0, 0], b_ - a_)); c_ = f.mean(0); nn = nn if nn @ ((a_ + b_) / 2 - c_) > 0 else -nn; P4 = np.array([a_ + [xs - .011, 0, 0], b_ + [xs - .011, 0, 0], b_ + [xs + .011, 0, 0], a_ + [xs + .011, 0, 0]]); k.add(P4, [nn] * 4, P4[:, [1, 2]], [[0, 1, 2], [0, 2, 3]] if np.cross(P4[1] - P4[0], P4[2] - P4[0]) @ nn > 0 else [[0, 2, 1], [0, 3, 2]], KW, lm=0)
        k.box(X(4.98), uy - .06, 0, X(5.68), uy, .45, 'pl#2a2422', r=.01); k.box(X(4.98), uy - .075, .4, X(5.68), uy - .045, .46, 'steelm', r=.004, lm=0)
        # hob, pots, oil, seasonings on a small rack in the corner
        k.box(X(4.98), ch, .1, X(5.66), ch + .012, .52, 'gl#0b0b0d', r=.004); 
        for z in (5.15, 5.49):
            with k.at(X(z), ch + .012, .3): k.lathe([(.05, 0), (.052, .01), (.035, .018), (.03, .026), (1e-4, .027)], 'gl#2a2a2c', 18); [beam(k, (.03 * math.cos(a), .03, .03 * math.sin(a)), (.1 * math.cos(a), .034, .1 * math.sin(a)), .008, .012, 'gl#17171a', lm=0) for a in np.arange(4) * math.pi / 2 + .4]; k.tube([(.1 * math.cos(a), .03, .1 * math.sin(a)) for a in np.linspace(0, 6.283, 21)[:-1]], .004, 'gl#17171a', n=5, closed=True)
            k.cyl((X(z), ch + .006, .52), (X(z), ch + .006, .545), .016, 'pl#1a1a1c', n=12)
        with k.at(X(5.49), ch + .05, .3): k.lathe([(.075, 0), (.08, .005), (.08, .08), (.084, .083), (.076, .085), (.04, .105), (1e-4, .11)], 'steelm', 24); k.ball(0, .12, 0, .012, 'pl#17171a', 8, 6)
        with k.at(X(4.66), ch, .1): bottle(k, .29, .042, 'e8c832', '2a2a2c', label='e8e6f2', neck=.3)
        with k.at(X(4.72), ch, .3, ry=8): k.box(-.17, 0, -.1, .17, .006, .1, 'cl#e3ddd2', lm=0)
        with k.at(X(4.2), ch, .17): k.box(-.045, 0, -.04, .045, .07, .04, 'pa#e8e2d2', r=.003); k.ball(0, .09, 0, .04, 'mt#d8692a', 9, 6)
        rk = X(5.86); [k.cyl((x, ch, z), (x, ch + .5, z), .005, 'chrome', n=6, caps=False) for x in (rk - .13, rk + .13) for z in (.03, .15)]
        for yy in (ch + .02, ch + .24, ch + .44): k.box(rk - .13, yy, .03, rk + .13, yy + .006, .15, 'steelm', lm=0)
        cs = ('5a1a14', 'e8c23a', '2a1a14', 'b83a2a', 'f2ead2', '3a5a2a', '8ab83a')
        for yy, n in ((ch + .026, 4), (ch + .246, 4), (ch + .446, 3)):
            for i in range(n):
                with k.at(rk - .1 + i * .062, yy, .09): bottle(k, .16 if yy < 1.2 else .12, .022, cs[(i * 3 + n) % 7], ('c83a2a', 'e8e6e0', '2a6a3a')[i % 3], label='f0e4c0')
        with k.at(X(5.82), ch, .32): plate(k, .1)
        if y == '2013':                                                                # washing-up at the north end: two basins, plates and a steel bowl, the green bottles, the board
            with k.at(X(3.42), ch, .34, ry=12): basin(k, .4, .3, .1, 'a8324a', t=.008)
            with k.at(X(3.44), ch + .03, .33, ry=12): basin(k, .37, .27, .09, 'e9e2da')
            with k.at(X(3.34), ch + .06, .28, rx=20, rz=35): bowl(k, .11, .08, 'b9bcc0', 'me')
            with k.at(X(3.18), ch, .42, ry=-8): basin(k, .36, .28, .1, '8fae7a')
            with k.at(X(3.16), ch + .14, .42, rx=62, rz=10): plate(k, .13)
            with k.at(X(3.12), ch + .1, .36, rx=70): plate(k, .12)
            for z, zz in ((3.38, .1), (3.5, .07)):
                with k.at(X(z), ch, zz): bottle(k, .27, .038, '6fb82a', 'e8e6e0', label='4f9a2a', neck=.34)
            with k.at(X(3.2), ch, .06, rx=-9): k.box(-.13, 0, 0, .13, .36, .014, 'pl#efece2', r=.02)
        else:
            with k.at(X(3.62), 0, 0): fridge2(k)
            for z, zz in ((3.72, .1), (3.78, .2)):
                with k.at(X(z), ch, zz): bottle(k, .27, .038, '6fb82a', 'e8e6e0', label='4f9a2a', neck=.34)
        # on top of the cupboards: a jar, a dry branch in a pot
        with k.at(X(3.75), ut + .03, .17): k.lathe([(.07, 0), (.075, .01), (.12, .1), (.1, .2), (.05, .24), (.055, .27), (.045, .27)], 'mt#4a2f22', 22)
        with k.at(X(5.4), ut + .03, .17): k.lathe([(.06, 0), (.08, .05), (.07, .11), (.05, .13)], 'mt#3a241c', 18); g = R(6); [k.tube([(0, .1, 0), (a * .4, .22, b * .4), (a, .3 + .1 * g.random(), b)], [.004, .003, .001], 'mt#4a3a2c', n=5) for a, b in g.uniform(-.24, .24, (12, 2))]
        k.solid((a0, 0, 0), (L, .9, cd)); k.solid((X(3.5), 1.5, 0), (L, 2.2, .35))
    # the corner cupboard over the south wall, tiles beside the door, tools on hooks
    with south(k, X1, Z1):                                                              # its own x runs west from the corner
        w = X1 - D.DL[1]; k.box(.0, 1.5, 0, w - .02, 2.14, .31, KW, skip='z', lm=36); kdoor(k, .34, .62, 1.504, 2.136, .31, 'solid', 1); kdoor(k, .62, w - .02, 1.504, 2.136, .31, 'solid', -1); k.box(0, 2.14, 0, w - .01, 2.17, .345, KW, r=.006, grain='x')
        k.panel((0, 0, .004), (1, 0, 0), (0, 1, 0), w, .84, 'whitetile', lm=60); k.panel((0, .84, .004), (1, 0, 0), (0, 1, 0), w, .5, 'creamtile', lm=60, uv0=(0, .02)); k.panel((0, 1.34, .005), (1, 0, 0), (0, 1, 0), w, .1, 'border', lm=60, uv0=(0, 0)); k.panel((0, 1.44, .004), (1, 0, 0), (0, 1, 0), w, .08, 'creamtile', lm=60, uv0=(0, 0))
        for i, (c, h) in enumerate((('d8d2c8', .1), ('b83a2a', .14), ('e8e6e0', .09), ('8a8d90', .16), ('d9b23a', .08), ('f0eee8', .11))): x = .3 + i * .11; k.box(x - .006, 1.38, .005, x + .006, 1.392, .03, 'chrome', lm=0); k.box(x - .02, 1.375 - h, .012, x + .02, 1.375, .02, 'pl#' + c, r=.006, lm=0)
        with k.at(.62, 0, .16): basin(k, .3, .24, .2, '3f9ac0'); k.box(-.12, .15, -.09, .12, .19, .09, 'mt#7fae4a', lm=0)
    # the table by the west wall under its glass, the food cover, the chair with a cloth on it
    x0, x1, z0, z1, th = 1.76, 2.8, 4.17, 4.8, .76; tw = 'tablewood'
    for x in (x0 + .06, x1 - .05):
        for z in (z0 + .05, z1 - .05): turned(k, x, z, th - .03, .06, tw)
    for z in (z0 + .05, z1 - .05): k.box(x0 + .08, th - .13, z - .012, x1 - .08, th - .03, z + .012, tw, r=.003, grain='x')
    for x in (x0 + .06, x1 - .05): k.box(x - .012, th - .13, z0 + .08, x + .012, th - .03, z1 - .08, tw, r=.003, grain='z')
    k.box(x0, th - .03, z0, x1, th, z1, tw, r=.008, grain='x'); k.box(x0 + .002, th + .0005, z0 + .002, x1 - .002, th + .0085, z1 - .002, 'glasstop', r=.002, lm=0); k.solid((x0, 0, z0), (x1, th, z1)); T = th + .009
    with k.at(2.42, T, 4.55, ry=4): foodcover(k)
    with k.at(2.05, T, 4.42): bowl(k, .09, .07, '2a6a8a'); 
    with k.at(1.9, T, 4.6, ry=10): k.box(-.09, 0, -.07, .09, .14, .07, 'pa#d8463a', r=.004); 
    with k.at(1.93, T, 4.35): jar(k, .13, .04, 'f0eee6', '3a6fb8', label='e8c84a')
    with k.at(2.3, T, 4.27, ry=-20): k.lathe([(1e-4, .004), (.05, .006), (.058, .014), (.054, .014), (.045, .008)], 'gl#f2f1ec', 20); k.box(-.012, .008, .04, .012, .014, .2, 'gl#f2f1ec', r=.004, lm=0)
    with k.at(2.42, 0, 4.42): k.lathe([(.11, 0), (.13, .27), (.137, .275), (.137, .29), (.128, .29), (.11, .02)], 'pl#e6e8ea', 24); k.lathe([(.1312, .08), (.1335, .2)], 'pa#c8d4e0', 24)
    with k.at(2.32, 0, 3.92, ry=0): chair(k, 'tablewood', sh=.45, H=.96)
    with k.at(2.32, .62, 3.92 - .2): cloth_over(k, .36, .33, 'cl#e9ebee')
    fridge(k, X0 + .02, 4.86) if y == '2013' else None
    if y != '2013':
        with east(k, X1, 0): pass
    # lights, a socket, a pipe in the corner of the west wall
    with west(k, X0, 5.95, 2.32): tubelamp(k, 1.23, on='tubek')
    with k.at(2.9, 0, 4.4): downlight(k, D.H)
    with west(k, X0, 4.06, 1.32): switch(k, .12, .075, 2)
    k.cyl((X0 + .015, .1, 4.0), (X0 + .015, 1.3, 4.0), .012, 'cream', n=8)
def fridge2(k, w=.60, d=.64, h=1.62):
    """the silver one of the years before, two doors, magnets on the upper; what lay on top of it (22/9/2012): its own x runs south from its north end, z into the room"""
    m = 'me#b9bcbd'; x = -w; k.box(x, .05, .03, 0, h, d - .05, 'pl#8f979c', r=.01); k.box(x + .02, 0, .06, -.02, .05, d - .1, 'pl#2a2a2c', lm=0)
    k.box(x + .003, 1.12, d - .05, -.003, h - .003, d, m, r=.012); k.box(x + .003, .06, d - .05, -.003, 1.11, d, m, r=.012); [k.box(x + .025, a, d, x + .05, b, d + .03, 'pl#dfe1e0', r=.008, lm=0) for a, b in ((1.16, 1.42), (.72, 1.07))]
    for a, b, c in ((-.2, 1.5, '3a9a5a'), (-.13, 1.49, 'e8c23a'), (-.24, 1.44, 'e8c23a'), (-.16, 1.42, '3a9a5a')): k.box(a, b, d, a + .04, b + .035, d + .006, 'mt#' + c, r=.01, lm=0)
    with k.at(-.3, h, .3): k.box(-.27, 0, -.2, .27, .012, .2, 'pl#e6e8e8', r=.004); k.box(-.24, .012, -.17, .1, .05, .1, 'pa#d8dfe4', r=.006)
    with k.at(-.12, h + .012, .42): k.ball(0, .06, 0, .06, 'cl#e0a0a8', 12, 8); k.ball(-.02, .13, .01, .035, 'cl#e8c0b0', 10, 6)
    with k.at(-.5, h + .012, .45): jar(k, .09, .035, 'f2f0ea', '7a5a3a', label='d8c8a0')
    k.solid((x, 0, 0), (0, h, d))
def foodcover(k, w=.52, d=.38, h=.19):
    """a cream plastic cover of fine mesh over the dishes"""
    def S(u, v): a = (u - .5) * 2; b = (v - .5) * 2; r = np.maximum(np.abs(a), np.abs(b)); y = h * np.sqrt(np.clip(1 - r ** 6, 0, 1)) * (.93 + .07 * (1 - r)); return np.array([a * w / 2, y + .004, -b * d / 2])
    k.sheet(S, 22, 18, 'covermesh', lm=0); [k.tube([(-w / 2, .006, -d / 2), (w / 2, .006, -d / 2), (w / 2, .006, d / 2), (-w / 2, .006, d / 2)], .008, 'pl#e9e2cc', n=6, closed=True)]; k.box(-.04, h, -.012, .04, h + .018, .012, 'pl#e9e2cc', r=.005, lm=0)
def cloth_over(k, w, h, mat):
    """a cloth hung over a chair's back rail"""
    for s in (1, -1): k.sheet(lambda u, v: np.array([(u - .5) * w * (1 + .05 * np.sin(v * 7)), h * v * 1.0, s * (.022 + .012 * np.sin(u * 14 + s) * (1 - v)) + .0 * u]), 16, 8, mat, two=True, lm=0)
    k.sheet(lambda u, v: np.array([(u - .5) * w, h + .012 * np.sin(v * math.pi), (v - .5) * .046]), 6, 4, mat, lm=0)
def fridge(k, x, z, w=.79, d=.68, h=1.75):
    """the big grey refrigerator of 2013, its front to the east, a tap for water in the upper door"""
    with west(k, x, z + w):                                                            # its own x runs north, z to the east
        k.box(0, .05, 0, w, h, d - .06, 'pl#7f8f9c', r=.01); k.box(.02, 0, .04, w - .02, .05, d - .1, 'pl#2a2a2c', lm=0); m = 'me#a9adb0'
        k.box(.004, .72, d - .055, w - .004, h - .003, d, m, r=.016); k.box(.004, .06, d - .055, w - .004, .71, d, m, r=.016)
        k.box(.25, 1.14, d, .55, 1.52, d + .004, 'gl#22262a', r=.006, lm=0); k.box(.27, 1.16, d + .004, .53, 1.4, d + .006, 'pl#4a5056', lm=0); k.box(.33, 1.42, d + .004, .47, 1.5, d + .007, 'gl#0d1014', lm=0); k.box(.26, 1.14, d, .54, 1.165, d + .05, m, r=.006, lm=0)
        k.tube([(w - .07, .78, d + .0), (w - .07, .8, d + .05), (w - .07, 1.62, d + .05), (w - .07, 1.64, d)], .014, 'gl#2c2e32', n=10); k.tube([(.1, .6, d), (.11, .6, d + .05), (w - .11, .6, d + .05), (w - .1, .6, d)], .014, 'gl#2c2e32', n=10)
        with k.at(.2, h, .3): k.box(-.14, 0, -.12, .14, .16, .12, 'pa#d8d2c2', r=.004)
        with k.at(.52, h, .34): k.lathe([(.05, 0), (.055, .01), (.04, .1), (.06, .22), (.055, .22), (.036, .1)], 'cup', 18)
        for a, b, c in ((.12, 1.6, '3a9a5a'), (.2, 1.52, 'e8c23a'), (.65, 1.4, 'd84a3a')): k.box(a, b, d, a + .045, b + .045, d + .006, 'mt#' + c, r=.01, lm=0)
        k.solid((0, 0, 0), (w, h, d))
def wet(k, y='2013'):
    """the washing corner behind the fish tank's wall, and the bathroom beyond it (video 2:21-2:29)"""
    x0, z0, x1, z1 = D.ALC
    with west(k, 0, 4.42):                                                             # along the west wall, its own x runs north
        # the basin on its leg, the mirror over a shelf of bottles
        with k.at(.26, 0, .0):
            pass
            with k.at(0, 0, .16): k.lathe([(.1, 0), (.085, .03), (.065, .3), (.085, .66)], 'gl#efefea', 20)
            k.sheet(lambda u, v: np.array([.25 * np.cos(u * 6.283) * (.35 + .65 * np.sin(v * 1.5708) ** .6), .64 + .17 * v, .24 + .2 * np.sin(u * 6.283) * (.35 + .65 * np.sin(v * 1.5708) ** .6)][0:3])[[0, 1, 2]], 28, 8, 'gl#efefea', lm=0); k.sheet(lambda u, v: np.array([.235 * np.cos(-u * 6.283) * (1 - v * .92), .81 - .13 * np.sin(v * 1.5708), .25 + .175 * np.sin(-u * 6.283) * (1 - v * .92)]), 28, 8, 'gl#f3f3ef', lm=0)
            t = np.linspace(0, 6.283, 29)[:-1]; k.tube([(.243 * math.cos(a), .81, .245 + .187 * math.sin(a)) for a in t], .009, 'gl#f3f3ef', n=6, closed=True); k.tube([(0, .8, .05), (0, .9, .05), (0, .93, .1), (0, .9, .15)], .011, 'chrome', n=10); k.solid((-.24, 0, 0), (.24, .85, .43))
        k.box(.06, 1.12, 0, .46, 1.68, .012, 'mirror', skip='z', lm=0); k.box(.02, 1.04, 0, .52, 1.055, .12, 'glasstop', lm=0); [k.box(x, 1.03, 0, x + .015, 1.07, .1, 'chrome', lm=0) for x in (.05, .46)]
        for i, (c, h) in enumerate((('3a8fd0', .14), ('e86a8a', .11), ('f2f0ea', .16), ('5ab87a', .12), ('f0c23a', .1), ('e8e6e0', .15))):
            with k.at(.08 + i * .072, 1.056, .06): bottle(k, h, .019, c, ('e8e6e0', '2a6ab8')[i % 2])
        with k.at(.62, 0, 0):                                                          # the washing machine
            k.box(0, .02, .03, .56, .86, .56, 'pl#e9e9e5', r=.014); k.box(.02, .86, .05, .54, .885, .54, 'pl#dcdcd6', r=.01); k.box(.1, .886, .2, .46, .892, .5, 'gl#3a4148', r=.004, lm=0); k.box(.02, .885, .04, .54, .95, .14, 'pl#cfd2d4', r=.012); [k.cyl((.12 + i * .1, .93, .14), (.12 + i * .1, .93, .155), .016, 'pl#8a9096', n=12) for i in range(4)]; k.box(.04, .06, .56, .52, .7, .563, 'pl#e2e2dd', r=.002, lm=0); k.solid((0, 0, 0), (.56, .95, .57))
        for x, c, h in ((1.2, '3a7ac0', .28), (1.3, '58b06a', .24)):
            with k.at(x, 0, .12): bottle(k, h, .05, c, 'e8e6e0', neck=.4)
    # cloths over a rail on the north wall, tubs by the way in
    k.cyl((.7, 1.5, z0 + .05), (1.45, 1.5, z0 + .05), .008, 'chrome', n=8)
    for x, c, w, h, s in ((.86, 'e08fb0', .22, .44, 3), (1.12, '8fc4dc', .24, .52, 5), (1.34, 'b0a0d0', .16, .4, 7)):
        with k.at(x, 1.505 - h, z0 + .065): folds(k, w, h, 'cloth#' + c, n=2, d=.012, seed=s, lm=0)
    with k.at(1.22, 0, 3.22): k.lathe([(.14, 0), (.19, .15), (.2, .155), (.19, .15), (.13, .02)], 'pl#5a8fc0', 24); k.lathe([(.12, .1), (.17, .24), (.18, .245), (.16, .24), (.11, .12)], 'pl#6fb85a', 24)
    # the bathroom
    X0, Z0, X1, Z1 = D.WC
    with south(k, .78, Z1):                                                            # the toilet, its back to the south wall
        g = 'gl#f1f1ec'; k.box(-.19, .4, .02, .19, .76, .19, g, r=.03); k.box(-.2, .755, .01, .2, .79, .2, g, r=.012); k.cyl((0, .79, .1), (0, .797, .1), .018, 'chrome', n=12)
        k.sheet(lambda u, v: np.array([(.11 + .08 * v ** 1.6) * np.cos(u * 6.283), .38 * v, .33 + (.14 + .1 * v ** 1.6) * np.sin(u * 6.283)]), 28, 8, g, lm=0); s = lambda r0, r1, y0, y1: k.sheet(lambda u, v: np.array([(r0 + (r1 - r0) * v) * np.cos(-u * 6.283) * .8, y0 + (y1 - y0) * v, .33 + (r0 + (r1 - r0) * v) * np.sin(-u * 6.283)]), 28, 3, g, lm=0); s(.245, .16, .39, .395); s(.16, .03, .395, .22)
        with k.at(0, .4, .11, rx=8): o = [(.19 * math.cos(a), .21 + .215 * math.sin(a)) for a in np.linspace(0, 6.283, 29)[:-1]]; field(k, o, [(0, .0), (0, .018), (.012, .024)], g, lm=0)
        with k.at(.0, .79, .1): k.ball(0, .07, 0, .08, 'mt#e8b8cc', 14, 8, sy=.85)
        k.solid((-.2, 0, 0), (.2, .8, .6))
    with k.at(.18, 0, Z1 - .5): k.cyl((0, 2.12, -.32), (0, 2.12, .32), .165, 'gl#efefea', n=30); k.tube([(0, 1.96, .15), (0, 1.7, .2), (-.1, 1.5, .3), (-.13, 1.1, .35)], .007, 'chrome', n=6)
    k.tube([(.03, .9, 5.55), (.05, .7, 5.52), (.04, .5, 5.56), (.05, .32, 5.6)], .007, 'chrome', n=6)
    with k.at(.24, 0, 4.86): k.lathe([(.13, 0), (.16, .22), (.168, .225), (.155, .22), (.12, .02)], 'pl#b8322c', 24)
    for x, c, h in ((.68, '3a6fd8', .16), (.78, 'e8e2d2', .13), (.88, '3a8fd0', .17), (1.0, 'f2f0ea', .12), (1.08, '6ab87a', .14)):
        with k.at(x, D.WW[2], Z1 + .06): bottle(k, h, .024, c, ('e8e6e0', '2a6ab8')[int(x * 10) % 2])
    with k.at(.8, 0, 5.3): downlight(k, D.H, 'bulb')
    with k.at(.8, 0, 3.7): downlight(k, D.H, 'bulb')
