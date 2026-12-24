"""The two towers. CT1 off its own front laid straight from three standpoints (2/2017): every band, window and balcony where it is there; its lane end off the street pictures of 10/2014 and the flat's own plan.
The side away from the court nobody photographed: it repeats the front's order, flat. CT2: its three lower storeys and portal as measured, the storeys over them in CT1's manner."""
from ngpart import *; from ngplan import *
CR, PK, PL_ = 'ctcream', 'ctpink', 'ctpale'; YW = 54.1                                # above this both paints are white
def band(k, x0, x1, y0, y1, mat, wins=(), lm=2.2, cells=(0, 1, 2, 3), seed=1, deep=.16, top=YW):
    """an upright strip of wall x0…x1 with a window a storey; wins: (x0, x1, y0, y1 over the floor) in every storey"""
    g = R(seed)
    for ya, yb, m in ((y0, min(y1, top), mat), (max(y0, top), y1, CR)):
        if yb <= ya: continue
        H = []
        for f in range(N + 4):
            y = Y1 + f * ST
            for a, b, c, d in wins:
                if y + c >= y0 and y + d <= y1 and ya <= y + c and y + d <= yb: H.append((a, y + c, b, y + d))
        wall(k, x0, x1, ya, yb, m, H, lm=lm)
        for a, c, b, d in H: win(k, a, c, b, d, cells[g.integers(len(cells))], deep, None, lit=g.random() < .42, rev=m); k.box(a - .07, c - .09, -.01, b + .07, c - .01, .09, m, lm=0, skip='z')
def loggia(k, x0, x1, dep, y0, y1, seed, mat=PK, clothes=.45, rail=True, glassy=False, plants=None):
    """a stack of balconies let into the wall between x0 and x1: white parapets, a rail on them, doors at the back, what people hang there"""
    g = R(seed)
    for f in range(N + 4):
        y = Y1 + f * ST
        if y < y0 - .1 or y + 2.7 > y1: continue
        k.box(x0, y - .42, -.11, x1, y + .86, .0, CR, lm=3, skip='xX'); k.quad((x0, y, -.11), (x1, y, -.11), (x1, y, -dep), (x0, y, -dep), 'paving#c08a78', lm=3); k.quad((x0, y - .42, -dep), (x1, y - .42, -dep), (x1, y - .42, -.11), (x0, y - .42, -.11), 'ctwall', lm=3)
        [k.quad(*q, mat if y < YW else CR, lm=2) for q in (((x0, y, -.0), (x0, y, -dep), (x0, y + ST - .42, -dep), (x0, y + ST - .42, 0)), ((x1, y, -dep), (x1, y, 0), (x1, y + ST - .42, 0), (x1, y + ST - .42, -dep)))]; w = x1 - x0
        j = (1 if g.random() < .6 else 3) if glassy else (0, 2, 0, 2, 3)[g.integers(5)]; u, v = j % 2 * .5, .5 - j // 2 * .5; picq(k, x0, y, x1, y + ST - .42, -dep, 'backlit' if g.random() < .4 else 'backs', [(u + .003, v + .003), (u + .497, v + .003), (u + .497, v + .497), (u + .003, v + .497)], 4)
        rail and [k.box(x0, q, -.075, x1, q + .035, -.04, 'me#b4b8ba', lm=0, skip='xXz') for q in (y + .98, y + 1.12)]
        if plants is not None and f == plants[0]: plants[1](k, x0, x1, y)
        elif g.random() < clothes: washfar(k, x0 + .15, x1 - .15, y + 2.35, -dep * .45, int(g.integers(3, 6)), int(seed * 50 + f))
        q = g.random()
        if q < .12: k.quad((x0, y + 2.0, .25), (x1, y + 2.0, .25), (x1, y + 2.75, -.02), (x0, y + 2.75, -.02), 'cl#2f9a80', lm=0)
        elif q < .3 and not (plants and f == plants[0]): k.box((x0 + x1) / 2 - .4, y + 1.9, -dep, (x0 + x1) / 2 + .4, y + 2.45, -dep + .3, 'pl#d9d9d4', lm=0)
        elif q < .45 and not (plants and f == plants[0]): cards(k, *(lambda P: (P, np.tile([0, .6, .8], (len(P), 1))))(np.stack([g.uniform(x0 + .2, x1 - .2, 9), y + .95 + g.uniform(0, .35, 9), g.uniform(-.35, -.1, 9)], 1)), .6, 'fine', g)
def his(k, x0, x1, y):
    """his own two balconies: the flower boxes with their periwinkles along the rail, the hanging pots (his pictures of 7/2014)"""
    g = R(77); n = 60; P = np.stack([g.uniform(x0 + .15, x1 - .15, n), y + 1.02 + g.uniform(0, .32, n), g.uniform(-.38, .02, n)], 1); cards(k, P, np.tile([0, .6, .8], (n, 1)), .40, 'fine', g); [k.box(a, y + .84, -.36, a + .62, y + 1.02, -.12, 'pl#e4e2da', lm=0) for a in np.arange(x0 + .2, x1 - .7, .72)]
    for p in P[:34] + np.array([0, .12, .10]): k.ball(*p, .042, 'mt#d8345a', 5, 3)
    for a in np.linspace(x0 + .6, x1 - .6, 3): put(k, lambda: pot(k, .12, .2, 'pl#b8a898'), a, y + 2.05, -.30); P = np.stack([a + g.normal(0, .16, 14), y + 2.0 + g.uniform(-.45, .30, 14), -.30 + g.normal(0, .14, 14)], 1); cards(k, P, np.tile([0, .5, .9], (14, 1)), .36, 'vine', g, '#e8ffb0')
def front_(k, y0, y1, flat=False, seed=3):
    """the court's side of the upper storeys, x along a; flat: the side away from it, without what stands out"""
    out = 0. if flat else 1.5; w = (.68, 2.03)
    for s in (-1, 1):
        S = lambda a, b: (a, b) if s > 0 else (-b, -a)
        band(k, *S(6.2, 6.9), y0, y1 - 1., PL_, seed=1); band(k, *S(4.6, 6.2), y0, y1 - 1., PL_, [(*S(4.72, 6.12), *w)], seed=seed + 10 * s + 1); band(k, *S(2.45, 4.6), y0, y1 - 1., CR); band(k, *S(.88, 2.45), y0, y1 - 1., PL_, [(*S(.95, 2.36), *w)], seed=seed + 10 * s + 2)
        with k.at(0, 0, out):
            for a, b in ((6.9, 7.5), (10.0, 11.65), (14.15, 15.05)): band(k, *S(a, b), y0, y1, PK)
            for i, (a, b) in enumerate(((7.5, 10.0), (11.65, 14.15))): loggia(k, *S(a, b), 1.35, y0, y1, seed + 100 * s + i * 7)
            wall(k, *S(7.5, 10.0), y1 - .75, y1, CR); wall(k, *S(11.65, 14.15), y1 - .75, y1, CR)
        if out: [k.quad((q, y0, z0), (q, y0, z1), (q, min(y1, YW), z1), (q, min(y1, YW), z0), PK, lm=2) or k.quad((q, YW, z0), (q, YW, z1), (q, y1, z1), (q, y1, z0), CR, lm=2) for q, z0, z1 in ((S(6.9, 15.05)[0], 0, out), (S(6.9, 15.05)[1], out, 0))]
        band(k, *S(15.05, 18.6), y0, y1 - 1., CR, [(*S(15.9, 17.3), *w)], seed=seed + 10 * s + 3)
        # the crown over each stack of balconies
        with k.at(0, 0, out): a, b = S(4.0, 17.9); k.box(a, y1 - .2, -8., b, y1 + 2.3, .75, CR, lm=2); k.box(a - .12, y1 + 2.3, -8.1, b + .12, y1 + 2.5, .87, CR, lm=0)
    band(k, -.88, .88, y0, y1 - 1., CR)
def endfront(k, y0, y1, seed, his_=False, turn=False):
    """an end of the tower, 16.4 m: two big balconies side by side between pink strips, a column of windows on either hand. x as seen from outside"""
    W = OF - OB; q = (lambda a, b: (a, b)) if not turn else (lambda a, b: (W - b, W - a))   # x 0: the court's corner
    w = (.68, 2.03); band(k, *q(0, 2.45), y0, y1, CR, [(*q(.95, 2.35), *w)], seed=seed); band(k, *q(2.45, 3.62), y0, y1, PK); band(k, *q(12.55, 13.7), y0, y1, PK); band(k, *q(13.7, W), y0, y1, CR, [(*q(13.85, 15.25), *w)], seed=seed + 1); band(k, *q(7.92, 8.05), y0, y1, CR)
    for i, (a, b) in enumerate(((3.62, 7.92), (8.05, 12.55))):
        with k.at(0, 0, 1.02): loggia(k, *q(a, b), 1.02, y0, y1, seed + 20 + i, CR, .5, True, True, (FLAT, his) if his_ else None); wall(k, *q(a, b), y1 - .75, y1, CR)
    with k.at(0, 0, 1.02): [k.quad((c, y0, z0), (c, y0, z1), (c, y1, z1), (c, y1, z0), CR, lm=2) for c, z0, z1 in ((q(3.62, 12.55)[0], -1.02, 0), (q(3.62, 12.55)[1], 0, -1.02))]
def podium(k):
    """CT1's three storeys of offices: grey granite, five bays, the residents' way in, the great way in under its canopy, the coffee shop"""
    m = 'podium'; F1 = 1.05; ty = (0, 13.28); X0, X1 = -18.75, 18.75
    H = [(-17.05, F1, -14.67, 4.45), (-14.2, 1.6, -11.75, 4.4), (-9.75, 1.6, -7.6, 4.4), (-7.1, 1.6, -5.2, 4.4), (-3.03, F1, 2.62, 4.25), (4.62, 1.5, 9.84, 4.0), (11.8, F1, 16.96, 4.6)]
    for c in BAYS: H += [(c - 2.55, 5.95, c + 2.55, 7.6), (c - 2.55, 9.72, c + 2.55, 12.05)]
    wall(k, X0, X1, 0, 13.4, m, H, lm=9); g = R(5)
    for q in H[7:]: n = 2; win(k, *q, 0, .22, None, rev=m) if 0 else [win(k, q[0] + (q[2] - q[0]) * i / n, q[1], q[0] + (q[2] - q[0]) * (i + 1) / n, q[3], (14, 15)[(i + int(q[0])) % 2], .22, None, lit=g.random() < .25, rev=m) for i in range(n)]
    for q in (H[1], H[2], H[3]): win(k, *q, 15, .22, None, rev=m, lit=True)
    k.quad((4.62, 1.5, -.2), (9.84, 1.5, -.2), (9.84, 4.0, -.2), (4.62, 4.0, -.2), 'gl#3a1c1e', lm=5); [k.box(*b, 'alu', lm=0) for b in ((4.62, 1.5, -.2, 9.84, 1.56, -.05), (4.62, 3.94, -.2, 9.84, 4.0, -.05), (4.62, 1.5, -.2, 4.68, 4.0, -.05), (9.78, 1.5, -.2, 9.84, 4.0, -.05))]
    for x in (-18.0, -10.8, -3.6, 3.6, 10.8, 18.0): k.box(x - .55, 4.9 if abs(x) in (3.6, 10.8) else 0, 0, x + .55, 13.3, .22, m, lm=6, skip='z')      # the pillars
    k.box(X0, 0, 0, X1, .9, .10, 'dgranite', lm=8, skip='z') if 0 else None
    # the cornice
    P = np.array([(X0, OF), (X0, 0.), (X1, 0.), (X1, OF)]); O = lambda d: [(X0 - d, OF), (X0 - d, d), (X1 + d, d), (X1 + d, OF)]
    for (d0, y0_), (d1, y1_), lm in (((0., 13.2), (.62, 13.42), 4), ((.62, 13.42), (.70, 13.62), 0), ((.70, 13.62), (1.30, 13.72), 4), ((1.30, 13.72), (1.30, 14.92), 5), ((1.30, 14.92), (1.42, 14.92), 0), ((1.42, 14.92), (1.42, 15.08), 0)):
        a, b = O(d0), O(d1); [k.quad((a[i][0], y0_, a[i][1]), (a[i + 1][0], y0_, a[i + 1][1]), (b[i + 1][0], y1_, b[i + 1][1]), (b[i][0], y1_, b[i][1]), m, lm=lm) for i in range(3)]
    a = O(1.42); poly(k, a, 'concst', 15.08, True, 1.5)
    # the ends, standing back: a shop below, a band of windows, their own ledge with the letters on it
    for s in (-1, 1):
        S = lambda a, b: (a, b) if s > 0 else (-b, -a); a, b = S(18.75, 25.9)
        with k.at(0, 0, OF):
            q = [(*S(20.1, 24.9)[:1], .55, S(20.1, 24.9)[1], 3.3), (S(19.6, 25.0)[0], 5.4, S(19.6, 25.0)[1], 7.7)]; wall(k, a, b, 0, 14.0, m, q, lm=7); [win(k, q[1][0] + 2.7 * i, 5.4, q[1][0] + 2.7 * (i + 1), 7.7, 14 + i, .2, None, rev=m, lit=i == 0) for i in (0, 1)]
            with k.at(0, .55, 0): room(k, q[0][0], q[0][2], 2.7, 2.6, 'stucco#d8c8a8', 'boards', goods=0 if s < 0 else 1); k.quad((q[0][0], .0, -.05), (q[0][2], .0, -.05), (q[0][2], 2.75, -.05), (q[0][0], 2.75, -.05), 'seethru', lm=0); [k.box(x, 0, -.1, x + .06, 2.75, 0, 'mt#3a2a22', lm=0) for x in np.linspace(q[0][0], q[0][2] - .06, 4)]
            sign(k, 'cloth' if s < 0 else 'drug', q[0][0] + .6, 3.45, q[0][2] - .6, 4.35, .0, 'signlit'); k.box(a - (.35 if s < 0 else 0), 13.9, -.05, b + (.35 if s > 0 else 0), 14.3, .35, m, lm=4); s < 0 and picq(k, -25.6, 14.45, -23.9, 15.35, .05, 'signs', (lambda u: [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])])(SG['ct1']), 14)
        x = S(18.75, 18.75)[0]; k.quad(*(((x, 0, OF), (x, 0, 0), (x, 13.3, 0), (x, 13.3, OF)) if s < 0 else ((x, 0, 0), (x, 0, OF), (x, 13.3, OF), (x, 13.3, 0))), m, lm=6)
    # what is written on it: what kind of rooms they are
    [picq(k, c - 1.6, 8.55, c + 1.6, 9.2, .015, 'signs', (lambda u: [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])])(SG['office']), 14) for c in (-7.2, 7.2)]; sign(k, 'cafe', 11.7, 4.9, 17.0, 6.35, .05, 'signlit', lm=16)
    # the residents' way in: a passage with cream walls and a tiled foot, the lift at its end, letter boxes, a board with notices (what it holds inside nobody photographed)
    x0, y_, x1, yt = H[0]; d = 7.5; q3 = lambda p, a, b, mt, lm, **o: k.quad(p, tuple(np.add(p, a)), tuple(np.add(np.add(p, a), b)), tuple(np.add(p, b)), mt, lm=lm, **o); fo = 1.2
    for s_, x in ((1, x0), (-1, x1)):
        for ya, yb, mt, e in ((y_, y_ + fo, 'lobbytile', .012), (y_ + fo, yt, 'lobbyw', 0)): z0, z1 = (0, -d) if s_ > 0 else (-d, 0); k.quad((x + s_ * e, ya, z0), (x + s_ * e, ya, z1), (x + s_ * e, yb, z1), (x + s_ * e, yb, z0), mt, lm=16)
        k.box(min(x, x + s_ * .02), y_ + fo, -d, max(x, x + s_ * .02), y_ + fo + .05, 0, 'mt#6a4a3a', lm=0)
    q3((x0, y_, -d), (x1 - x0, 0, 0), (0, yt - y_, 0), 'dgranite', 16); q3((x0, yt, -d), (x1 - x0, 0, 0), (0, 0, d), 'lobbyw', 12); q3((x0, y_, 0), (x1 - x0, 0, 0), (0, 0, -d), 'lobbyfl', 16)
    # the two doors along it, the lift: a steel frame, two leaves, what storey it stands at, its call button
    for z in (-3.6, -5.6): k.box(x1 - .06, y_, z, x1 - .012, y_ + 2.12, z + .92, 'mt#5a4030', lm=10); [k.box(x1 - .075, y_, a, x1 - .01, y_ + 2.18, a + .06, 'mt#8a8076', lm=0) for a in (z - .06, z + .92)]; k.box(x1 - .075, y_ + 2.12, z - .06, x1 - .01, y_ + 2.18, z + .98, 'mt#8a8076', lm=0); k.box(x1 - .10, y_ + 1.0, z + .08, x1 - .06, y_ + 1.04, z + .20, 'me#c9ccce', lm=0)
    c = (x0 + x1) / 2 - .22; w_ = .48
    [k.box(a, y_, -d, b, y_ + 2.30, -d + .09, 'steelm', lm=12) for a, b in ((c - w_ - .14, c - w_), (c + w_, c + w_ + .14))]; k.box(c - w_ - .14, y_ + 2.12, -d, c + w_ + .14, y_ + 2.42, -d + .09, 'steelm', lm=12); [k.box(a, y_, -d, b, y_ + 2.12, -d + .03, 'steelm', lm=14) for a, b in ((c - w_, c - .004), (c + .004, c + w_))]; k.box(c - w_, y_ + .001, -d, c + w_, y_ + .012, -d + .10, 'me#8a8c8e', lm=0)
    k.box(c - .17, y_ + 2.20, -d + .09, c + .17, y_ + 2.34, -d + .097, 'mt#0c0d10', lm=0); [k.box(c + a, y_ + 2.23 + b, -d + .097, c + a + u, y_ + 2.23 + b + v, -d + .099, 'liftled', lm=0) for a, b, u, v in ((-.02, .0, .012, .08), (.03, .0, .012, .08), (-.02, .0, .06, .010), (-.02, .036, .06, .010), (-.02, .072, .06, .010), (-.11, .02, .03, .012), (-.1015, .032, .013, .012))]
    k.box(c + w_ + .24, y_ + .98, -d, c + w_ + .36, y_ + 1.28, -d + .02, 'me#c6c9cb', lm=0); [k.box(c + w_ + .28, y_ + t, -d + .02, c + w_ + .32, y_ + t + .04, -d + .026, 'liftled', lm=0) for t in (1.07, 1.16)]
    # letter boxes in five rows, the board, a fire box, the lamps, the plant by the way in
    for r_ in range(5):
        for i in range(8): z = -2.05 - .23 * i; k.box(x0 + .012, y_ + .92 + .19 * r_, z - .22, x0 + .20, y_ + .92 + .19 * r_ + .182, z, 'mt#%s' % ('aab2b4' if (i + r_) % 7 else '9ba3a6'), lm=0, skip='x'); k.box(x0 + .20, y_ + 1.04 + .19 * r_, z - .17, x0 + .204, y_ + 1.055 + .19 * r_, z - .05, 'mt#24282a', lm=0)
    k.box(x1 - .045, y_ + 1.12, -2.45, x1 - .012, y_ + 2.02, -1.10, 'mt#7a5236', lm=0); q3((x1 - .046, y_ + 1.16, -2.41), (0, 0, 1.27), (0, .82, 0), 'mt#2f6b4c', 20)
    for i, (z, y, a, b, t) in enumerate(((-2.34, .42, .21, .30, 'f4f2ea'), (-2.08, .40, .21, .30, 'f1efe4'), (-1.82, .44, .30, .21, 'efe6b4'), (-1.47, .38, .21, .30, 'f4f2ea'), (-2.30, .08, .21, .30, 'eef0f2'), (-2.02, .06, .30, .21, 'f2d9d4'), (-1.62, .05, .21, .30, 'f4f2ea'))):
        q3((x1 - .049, y_ + 1.16 + y, z), (0, 0, a), (0, b, 0), 'poin#' + t, 0); [q3((x1 - .051, y_ + 1.16 + y + b - .045 - .03 * n, z + .025), (0, 0, a * (.62 if n % 4 == 3 else .8) - .01), (0, .008, 0), 'mt#5a5c60', 0) for n in range(int(b / .03) - 2)]
    k.box(x1 - .16, y_ + .72, -6.95, x1 - .012, y_ + 1.42, -6.40, 'mt#b3261e', lm=0); k.box(x1 - .165, y_ + .78, -6.90, x1 - .158, y_ + 1.36, -6.45, 'mt#d8dcdc', lm=0)
    for z in (-1.7, -4.3, -6.6): k.box((x0 + x1) / 2 - .62, yt - .07, z - .10, (x0 + x1) / 2 + .62, yt, z + .10, 'white_', lm=0, skip='y'); k.box((x0 + x1) / 2 - .60, yt - .085, z - .05, (x0 + x1) / 2 + .60, yt - .07, z + .05, 'lobbylit', lm=0); k.lamp('lobby', 1, ((x0 + x1) / 2 - .5, yt - .16, z), (1.0, 0, 0), r=.03) if 0 else k.lamp('lobby', 0, ((x0 + x1) / 2, yt - .34, z), r=.09)
    potted(k, x0 + .35, y_, -.8, 2.2, 8, 'long')
    # the great way in: a hall seen through its opening, the canopy with its gilt edge on three stays
    x0, y_, x1, yt = H[4]; d = 6.; [k.quad(*q, mt, lm=6) for q, mt in ((((x0, y_, 0), (x0, y_, -d), (x0, yt, -d), (x0, yt, 0)), 'stucco#c9a184'), (((x1, y_, -d), (x1, y_, 0), (x1, yt, 0), (x1, yt, -d)), 'stucco#c9a184'), (((x0, y_, -d), (x1, y_, -d), (x1, yt, -d), (x0, yt, -d)), 'stucco#8a5a44'), (((x0, yt, -d), (x1, yt, -d), (x1, yt, 0), (x0, yt, 0)), 'stucco#efe6d4'), (((x0, y_, 0), (x1, y_, 0), (x1, y_, -d), (x0, y_, -d)), 'stepst#d8b8a0'))]; [k.box(x, y_, -3.2, x + .5, yt, -2.7, 'stucco#c9a184', lm=5) for x in (-1.9, 1.0)]; [k.box(x, yt - .05, -2., x + .5, yt - .01, -1.5, 'shoplit', lm=0) or k.lamp('shop', 0, (x + .25, yt - .3, -1.7), r=.1) for x in (-1.6, .8)]; [potted(k, x, y_, -.7, 2.4, 20 + i, 'broad') for i, x in enumerate((-2.6, 2.2))]
    k.box(-4.9, 4.42, 0, 4.7, 4.56, 2.75, 'mt#cfc8b8', lm=6); k.box(-4.95, 4.40, 2.75, 4.75, 5.0, 2.85, 'mt#c9a24a', lm=6); [k.box(*q, 'mt#c9a24a', lm=0) for q in ((-4.95, 4.40, 0, -4.85, 5.0, 2.75), (4.65, 4.40, 0, 4.75, 5.0, 2.75))]; [k.cyl((x, 5.0, 2.3), (x, 7.9, .1), .035, 'me#a8acae', n=6) for x in (-3.1, 0., 3.1)]
    # the coffee shop: glass, a dark warm room behind it
    x0, y_, x1, yt = H[6]
    with k.at(0, y_, 0): room(k, x0, x1, yt - y_, 4.2, 'stucco#6a4030', 'boards', goods=None); k.quad((x0, 0, -.12), (x1, 0, -.12), (x1, yt - y_, -.12), (x0, yt - y_, -.12), 'seethru', lm=0); [k.box(x, 0, -.16, x + .05, yt - y_, -.08, 'mt#1c1a1a', lm=0) for x in np.linspace(x0, x1 - .05, 5)]; [put(k, lambda: (k.lathe([(.05, 0), (.03, .05), (.03, .68), (.38, .70), (.38, .73), (1e-3, .73)], 'mt#4a2a1c', 12), [k.box(a - .2, .42, -.2, a + .2, .46, .2, 'mt#5a3424', lm=0) or k.box(a - .2, .42, -.22, a + .2, .9, -.18, 'mt#5a3424', lm=0) for a in (-.7, .7)]), x, 0, z) for x, z in ((x0 + 1.1, -1.3), (x0 + 3.4, -1.6), (x0 + 2.2, -3.))]
    def steps(a, b, o, n, ret=.9):
        for i in range(n): t = (n - i) / n; e = (o - .0) * (1 - t * .0) - i * .30; y = F1 * (i + 1) / n; k.box(a + i * .30 * ret, 0 if i == 0 else F1 * i / n, .0, b - i * .30 * ret, y, max(.25, e), 'stepst', lm=8, skip='z' if i else 'zy')
    steps(-18.55, -13.2, 2.05, 6, .55); steps(-4.7, 4.5, 3.05, 6, .5); steps(10.9, 17.4, 1.95, 6, .5)
    k.box(-13.0, .6, .02, -12.2, 1.15, .36, 'pl#dcdcd6', lm=0); k.box(-12.1, .6, .02, -11.3, 1.15, .36, 'pl#dcdcd6', lm=0)
def tower1(k):
    y0, y1 = Y1, Y1 + N * ST + .5
    podium(k); front_(k, y0, y1)
    with k.at(0, 0, OF):
        for s in (-1, 1): S = lambda a, b: (a, b) if s > 0 else (-b, -a); band(k, *S(18.6, 22.3), y0, y1, PK); band(k, *S(22.3, 24.6), y0, y1, CR, [(*S(22.62, 24.18), .68, 2.03)], seed=60 + s); band(k, *S(24.6, 25.9), y0, y1, PK)
        [k.quad((q, y0, z0), (q, y0, z1), (q, y1 - 1., z1), (q, y1 - 1., z0), CR, lm=2) for q, z0, z1 in ((-18.6, 0, -OF), (18.6, -OF, 0))]
    W = OF - OB
    with k.at(A0, 0, OF, ry=-90):                                                       # the end toward the lane: x runs from the court's corner to the back
        with k.at(m=np.diag([1., 1., 1., 1.])): pass
    with on(k, (A0, OB), (A0, OF)): wall(k, 0, W, 0, y0, 'podium', [(1.2, 1.4, 4.2, 4.2), (6.2, 1.4, 9.4, 4.2), (11.6, 1.4, 14.6, 4.2), (1.2, 5.5, 4.2, 7.7), (6.2, 5.5, 9.4, 7.7), (11.6, 5.5, 14.6, 7.7), (1.2, 9.6, 4.2, 12.), (6.2, 9.6, 9.4, 12.), (11.6, 9.6, 14.6, 12.)], lm=5); [win(k, a, b, a + 3., b + d, 14, .2, None, rev='podium', lit=a > 11) for a in (1.2, 6.3, 11.6) for b, d in ((1.4, 2.8), (5.5, 2.2), (9.6, 2.4))]; k.box(-.3, 13.9, 0, W + .3, 14.3, .35, 'podium', lm=3); endfront(k, y0, y1, 210, True, True)
    with on(k, (A1, OF), (A1, OB)): wall(k, 0, W, 0, y0, 'podium', [(1.2, 5.5, 4.2, 7.7), (6.2, 5.5, 9.4, 7.7), (11.6, 5.5, 14.6, 7.7), (1.2, 9.6, 4.2, 12.), (6.2, 9.6, 9.4, 12.), (11.6, 9.6, 14.6, 12.)], lm=3); [win(k, a, b, a + 3., b + d, 15, .2, None, rev='podium') for a in (1.2, 6.3, 11.6) for b, d in ((5.5, 2.2), (9.6, 2.4))]; k.box(-.3, 13.9, 0, W + .3, 14.3, .35, 'podium', lm=2); endfront(k, y0, y1, 230)
    with on(k, (A1, OB), (A0, OB)):                                                     # the side away from the court
        L = A1 - A0; wall(k, 0, L, 0, y0, 'podium', lm=2)
        with k.at(L / 2, 0, 0): front_(k, y0, y1, True, 40)
        for s in (0, 1): S = (lambda a, b: (a, b)) if s == 0 else (lambda a, b: (L - b, L - a)); band(k, *S(0, 1.3), y0, y1, PK); band(k, *S(1.3, 3.6), y0, y1, CR, [(*S(1.7, 3.2), .68, 2.03)], seed=80 + s); band(k, *S(3.6, 7.3), y0, y1, PK)
    # the roofs, low walls round them, the lifts' house, the tanks
    a, b = A0 - .0, A1; poly(k, [(a, OB), (b, OB), (b, OF), (18.6, OF), (18.6, 0), (-18.6, 0), (-18.6, OF), (a, OF)], 'concst', y1 - .9, True, 1); k.box(-7.5, y1 - 1, -15., 7.5, y1 + 3.4, -6.5, CR, lm=1.5); k.box(-7.8, y1 + 3.4, -15.3, 7.8, y1 + 3.65, -6.2, CR, lm=0); [put(k, lambda: tankup(k, 1.1, 2.2, .6), x, y1 - .9, -12.) for x in (-12., -15.5, 12., 15.5)]; [k.box(*q, CR, lm=0) for q in ((A0, y1 - .9, OB, A0 + .15, y1 + .3, OF), (A1 - .15, y1 - .9, OB, A1, y1 + .3, OF), (A0, y1 - .9, OB, A1, y1 + .3, OB + .15))]
    k.solid((A0, 0, OB), (A1, 60, OF)); k.solid((-18.75, 0, OF), (18.75, 60, -.0))
def tower2(k):
    """CT2 across the court: black granite round its door, glass to left and right, the storeys of flats above"""
    a0, a1, o0, o1 = CT2; W = a1 - a0; n = 17; y1 = Y1 + n * ST + .5; m = 'podium#b4aca6'
    with on(k, (a1, o0), (a0, o0)):                                                     # its front, seen from the court: x runs from its east corner
        q0, q1 = a1 - PORT[1], a1 - PORT[0]; g = R(9)
        for a, b in ((0, q0), (q1, W)):
            H = [(a + 1.2, 1.5, b - .15 if a == 0 else b - 1.2, 4.1), (a + 1.2, 6.2, b - .15 if a == 0 else b - 1.2, 8.9), (a + 1.2, 10.2, b - .15 if a == 0 else b - 1.2, 12.7)]; wall(k, a, b, 0, Y1, m, H, lm=6)
            for h in H: j = 3; [win(k, h[0] + (h[2] - h[0]) * i / j, h[1], h[0] + (h[2] - h[0]) * (i + 1) / j, h[3], (14, 15)[(i + int(h[1])) % 2], .18, None, rev=m, lit=g.random() < .3) for i in range(j)]
            k.box(a - .3 if a == 0 else a, Y1 - .4, 0, b if a == 0 else b + .3, Y1, .35, m, lm=3)
        d = 1.0; dk = 'dgranite#6a6664'; k.box(q0, 0, 0, q0 + 1.5, 10.6, d, dk, lm=7, skip='z'); k.box(q1 - 1.5, 0, 0, q1, 10.6, d, dk, lm=7, skip='z'); k.box(q0 - .15, 7.6, 0, q1 + .15, 9.7, d + .15, dk, lm=7, skip='z'); k.box(q0 - .35, 9.7, 0, q1 + .35, 10.1, d + .45, dk, lm=5, skip='z'); wall(k, q0 + .2, q1 - .2, 10.1, Y1 + .8, dk, [(q0 + 1.2, 10.4, q1 - 1.2, 11.9)], lm=5); [win(k, q0 + 1.2 + i * (q1 - q0 - 2.4) / 4, 10.4, q0 + 1.2 + (i + 1) * (q1 - q0 - 2.4) / 4, 11.9, 15, .12, None, rev=dk) for i in range(4)]; k.box(q0 + .1, Y1 + .7, 0, q1 - .1, Y1 + 1.1, .4, dk, lm=0)
        u = SG['tower2']; picq(k, q0 + 1.6, 8.05, q1 - 1.6, 9.2, d + .16, 'signlit', [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])], 16); u = SG['ct2']; picq(k, (q0 + q1) / 2 - 1.5, 12.3, (q0 + q1) / 2 + 1.5, 13.9, .03, 'signlit', [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])], 14)
        x0, x1 = q0 + 1.5, q1 - 1.5; dp = 3.2; f = 1.05; k.quad((x0, f, d), (x1, f, d), (x1, f, -dp), (x0, f, -dp), 'stepst#c8b0a0', lm=6); k.quad((x0, 7.6, -dp), (x1, 7.6, -dp), (x1, 7.6, d), (x0, 7.6, d), 'mt#3a3836', lm=4); [k.quad(*q, dk, lm=5) for q in (((x0, f, d), (x0, f, -dp), (x0, 7.6, -dp), (x0, 7.6, d)), ((x1, f, -dp), (x1, f, d), (x1, 7.6, d), (x1, 7.6, -dp)))]; k.quad((x0, f, -dp), (x1, f, -dp), (x1, 4.2, -dp), (x0, 4.2, -dp), 'gl#3a4446', lm=5); [k.box(x, f, -dp, x + .07, 4.2, -dp + .08, 'me#8a8e90', lm=0) for x in np.linspace(x0, x1 - .07, 7)]; k.box(x0, 4.2, -dp, x1, 7.6, -dp + .02, 'gl#2c3436', lm=4); [k.box(x0 + 1.2 + i * 2.3, 4.05, -dp + .3, x0 + 2.2 + i * 2.3, 4.10, -dp + .5, 'shoplit', lm=0) or k.lamp('shop', 0, (x0 + 1.7 + i * 2.3, 3.8, -dp + .6), r=.1) for i in range(3)]
        yc = 4.35; k.extrude([(q0 - .6, d - .2), (q0 + 1.2, d + 2.1), (q1 - 1.2, d + 2.1), (q1 + .6, d - .2)][::-1], yc, yc + .42, 'me#8f969a', lm=5, bottom=True); cs = ('#d8285a', '#4ab0d8', '#d8c82a', '#e05a8a', '#5ad88a', '#e8a82a', '#d8241c'); [(k.cyl((x, yc + .4, d + 1.4), (x, yc + 2.6, d + 1.4), .014, 'pl#d8d8d0', n=5), k.sheet(lambda u, v: np.array([x + .03 + .55 * u * (1 - .5 * v), yc + 2.55 - 1.05 * v - .5 * u * (1 - v), d + 1.4 + .06 * np.sin(u * 5 + v * 4 + i)]), 5, 4, 'cl' + c, two=True, lm=0)) for i, (c, x) in enumerate(zip(cs, np.linspace(q0 + .5, q1 - .8, 7)))]
        for i in range(6): k.box(x0 - .1, f * i / 6, d - .05, x1 + .1, f * (i + 1) / 6, d + 2.0 - i * .32, 'stepst#c08a78', lm=7, skip='zy' if i == 0 else 'z')
        for x in (q0 + .75, q1 - .75): k.box(x - .75, 0, d, x + .75, 1.0, d + 2.0, 'dgranite#5a5654', lm=7); put(k, lambda: lion(k), x, 1.0, d + 1.1)
        [potted(k, x, f, -dp + 1., 2.6, 31 + i, 'long') for i, x in enumerate((x0 + .8, x1 - .8))]; k.solid((0, 0, -dp - (o1 - o0)), (W, 60, -.05)); k.solid((q0 - .1, 0, 0), (q0 + 1.6, 3, 3.0)); k.solid((q1 - 1.6, 0, 0), (q1 + .1, 3, 3.))
    with on(k, (a1, o1), (a1, o0)): D_ = o1 - o0; wall(k, 0, D_, 0, Y1, m, lm=3); [win(k, a, b, a + 2.4, b + 2.1, 14, .02, None, z=.03) for a in (3., 9., 15., 20.) for b in (1.6, 6., 10.)]; k.box(-.3, Y1 - .4, 0, D_ + .3, Y1, .35, m, lm=2); side2(k, D_, Y1, y1, 310)
    with on(k, (a0, o0), (a0, o1)): wall(k, 0, D_, 0, Y1, m, lm=3); [win(k, a, b, a + 2.4, b + 2.1, 14, .02, None, z=.03) for a in (3., 9., 15., 20.) for b in (1.6, 6., 10.)]; k.box(-.3, Y1 - .4, 0, D_ + .3, Y1, .35, m, lm=2); side2(k, D_, Y1, y1, 320)
    with on(k, (a0, o1), (a1, o1)): wall(k, 0, W, 0, Y1, m, lm=2); side2(k, W, Y1, y1, 330)
    with on(k, (a1, o0), (a0, o0)): side2(k, W, Y1, y1, 300)
    poly(k, [(a0, o0), (a1, o0), (a1, o1), (a0, o1)], 'concst', y1 - .3, True, 1); k.box(6, y1 - .3, 36, 16, y1 + 3.6, 46, CR, lm=1.5)
def side2(k, W, y0, y1, seed):
    """a side of CT2's flats: windows and balconies by turns between pink and white strips"""
    c = W / 2; w = (.68, 2.03)
    for s in (-1, 1):
        S = lambda a, b: (c + a, c + b) if s > 0 else (c - b, c - a); e = W / 2
        band(k, *S(0, 1.1), y0, y1, CR, top=YW + 6); band(k, *S(1.1, 2.9), y0, y1, PL_, [(*S(1.3, 2.7), *w)], seed=seed + s, top=YW + 6); band(k, *S(2.9, 4.4), y0, y1, PK, top=YW + 6); band(k, *S(4.4, 6.9), y0, Y1 + .02, PK); loggia(k, *S(4.4, 6.9), 1.3, y0, y1, seed + 5 * s, PK, .4); wall(k, *S(4.4, 6.9), y1 - .75, y1, CR); band(k, *S(6.9, 8.6), y0, y1, PK, top=YW + 6); band(k, *S(8.6, e), y0, y1, CR, [(*S(9.0, 10.5), *w)], seed=seed + 3 * s, top=YW + 6)
def lion(k):
    """a guardian lion of red stone on its base, 1.5 m, made of round lumps"""
    m = 'podium#c98a70'; k.box(-.40, 0, -.45, .40, .42, .45, m, r=.03, lm=8); [ell(k, c, r, m, 12, 8) for c, r in (((0, .80, -.12), (.27, .38, .34)), ((0, 1.02, .10), (.25, .34, .22)), ((0, 1.42, .14), (.27, .27, .26)), ((0, 1.36, .36), (.16, .13, .12)), ((-.17, 1.62, .06), (.08, .09, .06)), ((.17, 1.62, .06), (.08, .09, .06)), ((-.17, .62, .28), (.085, .24, .09)), ((.17, .62, .28), (.085, .24, .09)), ((-.18, .47, .38), (.10, .07, .13)), ((.18, .47, .38), (.10, .07, .13)), ((-.26, .58, -.14), (.13, .18, .24)), ((.26, .58, -.14), (.13, .18, .24)))]; [ell(k, (.24 * math.cos(a), 1.40 + .24 * math.sin(a), .02), (.075, .075, .07), m, 7, 5) for a in np.linspace(-.6, math.pi + .6, 9)]
def ngct():
    k = Kit(lm=5, small=.05)
    with k.at(FC[0], G0, FC[1], ry=RY): tower1(k); tower2(k)
    return k
if __name__ == '__main__': m = ngct().done(); print(len(m['T']), 'triangles', len(m['solids']), 'solids'); from ngmats import M; print({n for n in m['mats'] if n not in M and n.split('#')[0] not in M})
