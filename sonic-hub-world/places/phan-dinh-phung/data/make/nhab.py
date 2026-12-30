"""The other houses round the yard. B on the east (photographs of 2005 and 2008; the all-round picture of 2021), the old single-storey classrooms C on the south with the yellow wall beside them and the row along Cửa Bắc (photographs of 2005 to 2008), what was built in 2008-2009 in their place."""
import contextlib, plants; from sk import *; from smats import DK, DK2; from nhaa import slope, pic, bitpic, frame; from things_out import ell
# ── B ──
BL = (.30, 3.85, 7.56, 11.30)                                          # its floors, and the underside of its eaves
def whole(k):
    """the school's own sets, where one can stand under the arches; not those for the streets, seen from over the wall"""
    return not hasattr(k, 'least')
def baluster(k, x0, x1, y, h, mat='white'):
    k.box(x0, y, -.32, x1, y + .09, -.08, mat, lm=8); k.box(x0, y + h - .11, -.34, x1, y + h, -.06, mat, lm=8); n = max(2, int((x1 - x0) / .235)); w = (x1 - x0) / n
    for i in range(n): k.lathe_at = None; q = x0 + (i + .5) * w; vase(k, q, y + .09, -.20, h - .20, mat)
def vase(k, x, y, z, h, mat):
    with k.at(x, y, z): k.lathe([(.045, 0), (.045, .04), (.03, .07), (.062, h * .36), (.052, h * .5), (.026, h * .78), (.045, h * .92), (.045, h)], mat, 6)
def bays(k, n, w, floors=3, glazed=(), doors=(3, 4, 5), end=None, top4=False, below=None):
    """a front of n bays each w wide, from x 0 to the right; the walk behind it 2.1 m deep. doors: which are open to the yard, two steps up; below: behind which of them, on the ground floor, there is a door and not a window (every other one, if nothing is said)"""
    D = 2.1; W = n * w; P = .46; lv = BL; F = 4 if top4 else 3; H = []
    g = lambda i: (i + .5) * w
    H1 = [arch(g(i) - w / 2 + P, g(i) + w / 2 - P, BL[0] - .02, 2.78, 3.36, 10) for i in range(n)]
    H2 = [arch(g(i) - w / 2 + P * .82, g(i) + w / 2 - P * .82, 4.78, 6.55, 7.02, 8) for i in range(n)]; H3 = [arch(g(i) - w / 2 + P * .82, g(i) + w / 2 - P * .82, 8.50, 10.45, 10.92, 8) for i in range(n)]
    top = 15.25 if top4 else 11.42; H4 = [rect(g(i) - w / 2 + P * .7, 12.25, g(i) + w / 2 - P * .7, 14.35) for i in range(n)] if top4 else []
    wall(k, rect(0, 0, W, top), H1 + H2 + H3 + H4, 'cream', .34, None, 9, lmr=7); k.box(0, 3.66, 0, W, 3.78, .09, 'cream', skip='z', lm=6)
    for i in range(n):
        x = g(i); a, b = x - w / 2, x + w / 2
        band(k, arcpts(a + P - .02, b - P + .02, 2.80, 3.39, 10), .26, .03, 'bricka', side=1); k.box(x - .12, 3.28, 0, x + .12, 3.70, .12, 'white', skip='z', lm=0)
        l, r = a + P * .82, b - P * .82
        k.box(l, 3.92, 0, r, 4.66, .03, 'brickw', skip='z', lm=8); k.box(l - .03, 4.66, -.02, r + .03, 4.78, .10, 'white', skip='z', lm=0); k.box(l, 7.70, 0, r, 8.38, .03, 'brickw', skip='z', lm=8); k.box(l - .03, 8.38, -.02, r + .03, 8.50, .10, 'white', skip='z', lm=0); k.box(l, 7.54, 0, r, 7.66, .08, 'cream', skip='z', lm=0)
        if top4: k.box(l, 11.75, 0, r, 12.2, .03, 'brickw', skip='z', lm=6); k.box(a, 12.55, -.1, b, 12.60, -.05, 'white', lm=0); k.box(a, 12.35, -.1, b, 12.40, -.05, 'white', lm=0)
        for y0, y1, d in ((2.44, 2.54, .05), (2.54, 2.68, .09), (2.68, 2.78, .13), (.92, 1.02, .07)): k.box(max(0, a - P) if i else 0, y0, 0, a + P, y1, d, 'white', skip='z', lm=0); (i == n - 1 and k.box(b - P, y0, 0, b, y1, d, 'white', skip='z', lm=0))
        if i in doors: [k.box(a + P - .1, 0, -.02, b - P + .1, .30 - .1 * (j + 1), .32 * (j + 1), 'stept', skip='yz', lm=8) for j in range(2)]
        else: baluster(k, a + P, b - P, BL[0], .74); k.solid((a, 0, -.4), (b, 1.3, .1))
        k.solid((a - P if i else 0, 0, -.36), (a + P, 3, .1)); 
        if i in glazed:
            m = (r - l) / 4; [pic(k, l + j * m, 4.80, l + (j + 1) * m, 6.56, 'bwin', -.20, 0, True, ((0, 0), (1, 0), (1, .97), (0, .97))) for j in range(4)]; poly(k, arch(l, r, 6.55, 6.56, 7.02, 8), [], 'mt#1f2422', -.20, lm=0); [k.box(l + j * m - .025, 4.8, -.22, l + j * m + .025, 6.95 - .35 * abs(j - 2) / 2, -.16, 'mt#1c1615', lm=0) for j in range(5)]; k.box(l, 6.52, -.22, r, 6.60, -.16, 'mt#1c1615', lm=0)
    # behind the arches: floors, the inner wall with its doors and windows
    for f in range(F):
        y = (BL[0], BL[1], BL[2], 11.42)[f]; C = (3.70, 7.46, 11.28, 15.1)[f]; k.panel((0, y, -.0), (1, 0, 0), (0, 0, -1), W, D, 'whitefl' if f else 'patfl', lm=5); k.panel((0, C, -D), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=5); k.panel((0, y, -D), (1, 0, 0), (0, 1, 0), W, C - y, 'cream', lm=6)
        for i in range(n):
            x = g(i)
            with k.at(x, y, -D):
                if (i in below if below and not f else (i + f) % 2 == 0): frame(k, -.68, 0, .68, 2.55, .07, .05, DK2, .05, False); pic(k, -.61, 0, 0, 2.48, 'olddoor' if f else 'archdoor', .03, 0); pic(k, 0, 0, .61, 2.48, 'olddoor' if f else 'archdoor', .03, 0)
                else: frame(k, -.75, .9, .75, 2.45, .07, .05, DK2, .05); pic(k, -.68, .97, 0, 2.38, 'bwin', .03, 0); pic(k, 0, .97, .68, 2.38, 'bwin', .03, 0)
    k.solid((0, 0, -D - .3), (W, 3, -D))
    if whole(k):                                                         # what one sees from under the arches: the back of that front, and the two ends of the walk (a shut door in the one by the main building)
        poly(k, rect(0, 0, W, 3.70), H1, 'cream', -.34, True, lm=7); q = (D - .34) / 2
        for x, turn in ((.01, 90), (W - .01, -90)):
            with k.at(x, BL[0], -(D + .34) / 2, ry=turn):
                poly(k, rect(-q, 0, q, top - .15 - BL[0]), [], 'cream', 0, lm=6)
                if n == 6 and turn > 0: frame(k, -.52, 0, .52, 2.3, .07, .05, DK2, .05, False); pic(k, -.46, 0, 0, 2.24, 'olddoor', .03, 0); pic(k, 0, 0, .46, 2.24, 'olddoor', .03, 0)
    k.box(-.2, top, -.4, W + .2, top + .10, .85, 'ceilw', skip='z', lm=5); k.box(-.2, top - .05, .78, W + .2, top + .26, .90, 'cream', lm=5)
def B(k, new=False):
    with k.at(68.3, 0, 27.1, ry=-90): bays(k, 9, 3.333, glazed=(2, 3, 4, 5, 6), doors=(2, 3, 4), top4=new, below=(0, 2, 3, 4, 5, 6, 8))      # (19/3/2005, 09:22 and 09:23: which are open, which have a balustrade, a window in the second only)
    with k.at(73.3, 0, 3.9, ry=-90): bays(k, 6, 3.53, doors=(2, 3))
    with k.at(73.3, 0, .1, ry=-90):                                    # the plain piece by the main building, its three pierced windows
        H = [rect(1.5, y, 2.3, y + 2.1) for y in (.75, 4.7, 8.4)]; wall(k, rect(0, 0, 3.8, 11.42), H, 'cream', .3, None, 8, lmr=6); [pic(k, 1.5, y, 2.3, y + 2.1, 'brickgrid', -.12, 0, True) for y in (.75, 4.7, 8.4)]; k.box(0, 11.42, -.4, 4, 11.52, .85, 'ceilw', skip='z', lm=5); k.box(0, 11.37, .78, 4, 11.68, .9, 'cream', lm=5); k.solid((0, 0, -.4), (3.8, 3, .1))
    T1 = 15.4 if new else 11.6
    k.quad((68.3, 0, 27.1), (73.3, 0, 27.1), (73.3, T1, 27.1), (68.3, T1, 27.1)[:3], 'cream', lm=5) if False else None
    if whole(k):                                                         # the bit of front between its two wings
        with k.at(73.3, 0, 25.08, ry=-90): poly(k, rect(0, 0, 2.03, 11.42), [], 'cream', 0, lm=7); k.box(0, 3.66, 0, 2.02, 3.78, .09, 'cream', skip='z', lm=0); k.box(0, 11.42, -.4, 2.02, 11.52, .85, 'ceilw', skip='z', lm=5); k.box(0, 11.37, .78, 2.02, 11.68, .90, 'cream', lm=5)
    with k.at(73.3, 0, 27.1, ry=180): poly(k, rect(0, 0, 5.0, T1), [], 'cream', 0, lm=6); [(frame(k, 2.0, y, 3.4, y + 1.9, .07, .06, DK2, .06), pic(k, 2.07, y + .07, 2.7, y + 1.83, 'bwin', .03, 0), pic(k, 2.7, y + .07, 3.33, y + 1.83, 'bwin', .03, 0)) for y in (1.0, 4.9, 8.6)]; k.solid((0, 0, -.3), (5, 3, .05))
    with k.at(76.2, 0, 57.1, ry=0): poly(k, rect(-7.9, 0, 0, T1), [], 'cream', 0, lm=5)
    # the bodies behind, their roofs
    e = .03 if whole(k) else 0; k.box(70.4, 0, 27.1 + e, 76.2, T1, 57.1 - e, 'gflat', skip='yx', lm=3); k.box(75.4, 0, .1, 82.4, 11.6, 27.1, 'gflat', skip='yx', lm=3); m = 'roofsheet' if new else 'roofold'
    for x0, x1, z0, z1, y in ((67.4, 76.9, 26.3, 57.8, T1 + .15), (72.4, 83.2, -.2, 27.5, 11.68)):
        whole(k) and k.quad((x0 + .02, y - .02, z0 + .02), (x1 - .02, y - .02, z0 + .02), (x1 - .02, y - .02, z1 - .02), (x0 + .02, y - .02, z1 - .02), 'ceilw', lm=1.5)      # (what one sees from below of the eaves at its ends)
        xm = (x0 + x1) / 2; yr = y + 1.55; q = 3.2; slope(k, [(x0, y, z0), (x0, y, z1), (xm, yr, z1 - q), (xm, yr, z0 + q)], m, 3); slope(k, [(x1, y, z1), (x1, y, z0), (xm, yr, z0 + q), (xm, yr, z1 - q)], m, 3); slope(k, [(x0, y, z1), (x1, y, z1), (xm, yr, z1 - q)], m, 3); slope(k, [(x1, y, z0), (x0, y, z0), (xm, yr, z0 + q)], m, 3)
def stairshut(k):
    """what the east house shows to the last arches of the arcade: a plain wall (its stair is behind it; a guess)"""
    k.quad((82.45, 0, .09), (73.2, 0, .09), (73.2, 11.4, .09), (82.45, 11.4, .09), 'cream', lm=5)
# ── the old C: one storey, a walk behind flat arches ──
def Cold(k):
    """the old classrooms: one storey of nine low arches before a narrow walk, a deep roof of old tiles that runs on past them to the east (seven photographs of 2005 and 2006 solved together, one of them down the court: EVIDENCE.md)"""
    n, w = 9, 3.005; W = n * w; D = 1.51; fl = .49; c = .152; O = 'DWDFWDDWD'; ys, yc, yb = 2.544, 2.83, 2.86; E = 5.5      # each bay from the east: D a door, W a window, F a door with one leaf open; E how far the roof goes on
    with k.at(59.40, 0, 54.65, ry=180):                                  # (x runs west)
        for i in range(n + 1): a, b = max(0, i * w - c), min(W - (.006 if whole(k) else 0), i * w + c); k.box(a, fl, -.304, b, ys, 0, 'yel', skip='yY', lm=10); k.box(a - .012, fl, -.316, b + .012, fl + .16, .012, 'yel#b99b62', skip='yY', lm=0)
        A_ = lambda i: arcpts(i * w + c, (i + 1) * w - c, ys, yc, 14)
        P = [(0, yb), (0, ys)] + [p for i in range(n) for p in [(i * w + c, ys)] + A_(i)[1:-1] + [((i + 1) * w - c, ys)]] + [(W, ys), (W, yb)]; poly(k, P[::-1], [], 'white', 0, lm=10); poly(k, [(x, 3.125) if y == yb and whole(k) else (x, y) for x, y in P][::-1], [], 'white', -.304, True, 8)      # the band of white between the arches and the eaves; behind it goes up to the ceiling
        for i in range(n): k.net(np.array([[(x, y, z) for x, y in A_(i)] for z in ((-.304, 0) if whole(k) else (0, -.304))]), 'white', lm=8)
        k.panel((0, fl, 0), (1, 0, 0), (0, 0, -1), W, D, 'drive', lm=9); k.panel((0, 3.12, -D), (1, 0, 0), (0, 0, 1), W, D - .28, 'ceilw', lm=5); e = .006 if whole(k) else 0; k.box(0, 0, -.30, W - e, fl - .012, .004, 'terrazzo#d2bdb2', skip='yzY', lm=8); k.box(0, fl - .012, -.30, W - e, fl + .002, .016, 'terrapink#cfc2b7', skip='yz', lm=8); k.solid((0, 0, -D - .3), (W, 3, -D))
        k.quad(*(((-.006, 0, -D), (-.006, 0, 0), (-.006, 3.17, 0), (-.006, 3.17, -D)) if whole(k) else ((.005, fl, -D), (.005, fl, 0), (.005, 3.12, 0), (.005, 3.12, -D))), 'yel', lm=7); q = [(W - .005, fl, 0), (W - .005, fl, -D), (W - .005, 3.12, -D), (W - .005, 3.12, 0)]; k.quad(*([q[1], q[0], q[3], q[2]] if whole(k) else q), 'yel', lm=7)
        with k.at(0, 0, -D):
            HO = [rect((i + .5) * w - .58, fl, (i + .5) * w + .58, fl + 2.21) for i in range(n) if O[i] == 'F'] + [rect((i + .5) * w - .43, fl + .95, (i + .5) * w + .43, fl + 2.22) for i in range(n) if O[i] == 'W' and i != 4]; wall(k, rect(0, fl, W, 3.12), HO, 'yel', .22, None, 10, lmr=6); k.box(0, fl, 0, W, fl + .14, .012, 'yel#8f7a50', skip='z', lm=0)
            for i in range(n):
                with k.at((i + .5) * w + (.04 if O[i] != 'W' else 0), fl, 0):
                    if O[i] in 'DF':
                        frame(k, -.64, 0, .64, 2.28, .06, .06, DK, .05, False); pic(k, -.58, 0, 0, 2.21, 'cdoor', .03, 0)
                        if O[i] == 'D': pic(k, 0, 0, .58, 2.21, 'cdoor', .03, 0)
                        else:
                            with k.at(.57, 0, -.03, ry=97): leaf(k, .57, 2.20, 'cdoor', .04)
                        k.box(-.20, 2.36, .01, .20, 2.46, .03, 'mt#d8d4c8', skip='z', lm=0)      # the plate of its class
                    else:                                                # a broad window: louvred leaves folded to either side of its iron, or shut over it
                        frame(k, -.886, .90, .886, 2.28, .06, .07, DK, .04)
                        for a, b in ((-.825, -.455), (.455, .825)) + (((-.41, -.02), (.02, .41)) if i == 4 else ()): pic(k, a, .96, b, 2.21, 'clouv', .035, 0)
                        for a in (-.433, .433) + ((0,) if i == 4 else ()): k.box(a - .023, .95, 0, a + .023, 2.22, .05, DK, skip='z', lm=0)
                        if i != 4: pic(k, -.43, .95, .43, 2.22, 'grille', -.05, 0, True); [k.box(s * .42 - .02, .95, .04, s * .42 + .02, 2.22, .36, DK, skip='z', lm=0) if i == 7 and s > 0 else None for s in (-1, 1)]
            # the rooms behind, seen through what stands open: three bays to a room
            k.panel((0, fl, 0), (1, 0, 0), (0, 0, -1), W, 6.0, 'patfl#a9a08c', lm=2); k.panel((0, 3.25, -6.0), (1, 0, 0), (0, 0, 1), W, 6., 'ceilw', lm=2); k.panel((0, fl, -6.0), (1, 0, 0), (0, 1, 0), W, 2.76, 'roomg', [(q - .6, .85, q + .6, 2.0) for q in ((i + .5) * w for i in range(n))], lm=2.5); [k.panel((q, fl, 0), (0, 0, -1), (0, 1, 0), 6., 2.76, 'roomg', lm=2) for q in (.14, 3 * w, 6 * w)]; [k.panel((q, fl, -6.), (0, 0, 1), (0, 1, 0), 6., 2.76, 'roomg', lm=2) for q in (3 * w - .1, 6 * w - .1, W - .14)]
            with k.at(0, 0, -.12): k.box(3 * w + .02, fl + .8, -4.6, 3 * w + .06, fl + 1.95, -1.4, 'boardp', lm=0)
        # red steps before the doors; before each window, and a little beyond it, a bed of earth: ochre, its foot and its broad cap white
        B_ = [((i + .5) * w - 2.18, (i + .5) * w + 2.18) for i in range(n) if O[i] == 'W']; S_ = [0] + [x for q in B_ for x in q] + [W]
        for a, b in zip(S_[::2], S_[1::2]): [(k.box(a, 0, 0, b, y - .012, z, 'terrazzo#d2bdb2', skip='yzY', lm=8), k.box(a, y - .012, 0, b, y, z + .012, 'terrapink#cfc2b7', skip='yz', lm=8)) for y, z in ((.326, .22), (.163, .51))]
        for j, (a, b) in enumerate(B_):
            k.box(a, .09, 0, b, .32, .56, 'yel#e0b45a', skip='yYz', lm=8); k.box(a - .015, 0, 0, b + .015, .09, .58, 'white#cfc8b6', skip='yz', lm=0); [k.box(*q, 'white#dcd7c9', r=.012, lm=0) for q in ((a - .02, .32, .40, b + .02, .45, .60), (a - .02, .32, 0, a + .17, .45, .40), (b - .17, .32, 0, b + .02, .45, .40))]; k.box(a + .1, .28, 0, b - .1, .385, .41, 'earth', skip='y', lm=0)
            plants.bush(k, a + .25, .06, b - .25, .36, .39, .25, 42, 'fine', .24, 40 + j); r = np.random.default_rng(70 + j); hasattr(k, 'least') or [plants.bush(k, x, .05, x + .22, .35, .39, .23, 7, 'broad', .20, 50 + int(x * 9)) for x in r.uniform(a + .3, b - .5, 6)]; k.solid((a, 0, 0), (b, 1.2, .61))
        for i in range(n + 1): k.solid((i * w - c, 0, -.30), (i * w + c, 3, .02))
        # the eaves' beam, ochre with rain down it; the tiles over it, laid on past the last arch with no beam, dark battens under them, to a gable; a pale joint runs up them near the last arch
        prism(k, [(.0, yb - .01), (.38, yb), (.42, yb + .03), (.52, 3.09), (.65, 3.12), (.65, 3.16), (0, 3.18)], -.12, W + .10, 'cream#f2dcaa', 9); whole(k) and [k.quad((a, 2.90, .4275), (b, 2.90, .4275), (b, 3.10, .531), (a, 3.10, .531), 'mould', [(a, .55), (b, .55), (b, 1.), (a, 1.)], 8) for a, b in ((-.12, W * .5), (W * .5, W + .10))]
        z0, z1, y0 = .76, -8.95, 3.19; zr = (z0 + z1) / 2; t = .605; yr = y0 + (z0 - zr) * t; xa, xb = -E, W + .05
        slope(k, [(xa, y0, z0), (xb, y0, z0), (xb, yr, zr), (xa, yr, zr)], 'roofold', 8); slope(k, [(xb, y0, z1), (xa, y0, z1), (xa, yr, zr), (xb, yr, zr)], 'roofold', 5); yq = y0 + (z0 + D) * t - .07; k.quad((xa + .02, y0 - .05, z0 - .02), (xa + .02, yq, -D), (0, yq, -D), (0, y0 - .05, z0 - .02), 'mt#4a3a2e', lm=0)
        eave(k, (xa, y0, z0), (xb, y0, z0)); k.tube([(xa, yr + .04, zr), (xb, yr + .04, zr)], .10, 'mt#8d7566', n=7); k.tube([(.40, y0 + .05, z0), (.40, yr + .05, zr)], .075, 'mt#b9b0a0', n=7); k.tube([(xa, y0 + .03, z0), (xa, yr + .04, zr), (xa, y0 + .03, z1)], .07, 'mt#9a8776', n=6)
        g = [(z0 + .10, y0 - .36), (z0 + .10, y0 + .10), (zr, yr + .30), (z1 - .15, y0 + .10), (z1 - .15, y0 - .36), (z1 + .35, y0 - .36)]; prism(k, g + [(0, y0 - .38)], W + .05, W + .28, 'oldyel#b7ad94', 6)      # the coping of the west gable
        poly_side(k, W, 1, [(0, 0), (-8.6, 0), (-8.6, y0 + .1), (zr, yr - .12), (0, y0 + .1)], 'oldyel'); poly_side(k, -E + .25, -1, [(-D, 0), (-8.6, 0), (-8.6, y0 + .1), (zr, yr - .12), (-D, yq + .05)], 'oldyel')
        with k.at(0, 0, -D): poly(k, rect(-E + .25, 0, 0, yq), [], 'yel#d9bd7c', 0, lm=6); k.box(-E + .25, 0, 0, 0, .20, .02, 'footing#dcc272', skip='z', lm=0)
        k.quad((0, 0, 0), (0, 0, -D), (0, y0 - .02, -D), (0, y0 - .02, 0), 'oldyel', lm=6)
        with k.at(0, 0, -8.6, ry=180):                                  # its back, on the bicycles' side: old wash, shut windows high in it
            poly(k, rect(-W, 0, E - .25, y0 + .1), [rect(-q - .6, fl + .85, -q + .6, fl + 2.0) for q in ((i + .5) * w for i in range(n))], 'oldyel#c9bd9c', 0, lm=7); [([pic(k, a, fl + .85, a + .6, fl + 2.0, 'clouv', -.05, 0, True) for a in (-q - .6, -q)], k.box(-q - .72, fl + .72, 0, -q + .72, fl + .83, .10, 'oldyel', skip='z', lm=0)) for q in ((i + .5) * w for i in range(n))]
        k.solid((-E, 0, -8.8), (W, 3, -D)); k.solid((W - .05, 0, -8.8), (W + .10, 3, .02)); k.solid((-.1, 0, -D), (.05, 3, 0))
    # between it and the east house: a low wall (a guess), and the ground before the whole, in the light it has with this house on it
    k.box(64.7, 0, 56.2, 68.4, 2.3, 56.4, 'oldyel', skip='yxX', lm=6); k.box(64.7, 2.3, 56.16, 68.4, 2.37, 56.44, 'grey', skip='xX', lm=0); k.solid((64.7, 0, 56.1), (68.5, 2.4, 56.5)); k.panel((32.0, .007, 56.3), (1, 0, 0), (0, 0, -1), 41.5, 3.6, 'slabs', lm=8, uv0=(32.0, -56.3))
def eave(k, a, b, h=.052, out=.012):
    """the feet of the lowest row of tiles along an eave from a to b (its right hand as one looks at it)"""
    a, b = np.array(a, float), np.array(b, float); L = float(np.linalg.norm(b - a)); e = (b - a) / L; n = np.cross(e, [0, 1., 0]) * out; whole(k) and k.quad(tuple(a + n - [0, h, 0]), tuple(b + n - [0, h, 0]), tuple(b + n + [0, .006, 0]), tuple(a + n + [0, .006, 0]), 'tileedge', [(0, 0), (L, 0), (L, 1), (0, 1)], 6)
def poly_side(k, x, s, pts, mat, lm=6):
    """a gable: an outline in (z, y) at x, seen from the side s"""
    with k.at(x, 0, 0, ry=90 * s): poly(k, [((-z if s > 0 else z), y) for z, y in pts], [], mat, 0, lm=lm)
def vents(k, x, y, mat='xvent', n=3, s=.24, gap=.10, z=.02):
    w = n * s + (n - 1) * gap
    for i in range(n): a = x - w / 2 + i * (s + gap); k.box(a, y, z - .015, a + s, y + s, z - .01, 'dark', skip='xXyYz', lm=0); pic(k, a, y, a + s, y + s, mat, z, 0)
def southwall(k, tiles=True, rubble=False):
    """the yellow wall that closed the yard on the south, west of the old classrooms and three metres before them: panels between shallow piers, three crossed vents to a panel in white rings, two green shutters with a lip of sheet; the old tiled shed behind it, higher than it, until it was pulled down (photographs of 2006 to 2008; its place and its parts from that of 10/9/2006, whose camera the ball court gives)"""
    x0, z0 = SW; W = x0 - 3.2; h = 2.42
    with k.at(x0, 0, z0, ry=180):                                       # (x runs west)
        G = [(16.82, 19.57), (23.47, 26.36)]; H = [rect(a, .02, b, 2.18) for a, b in G]; wall(k, rect(0, 0, W, h), H, 'oldyel', .22, 'oldyel', 11, lmr=6); k.box(-.04, h, -.27, W, h + .07, .06, 'grey', lm=5); k.box(0, 0, 0, W, .20, .035, 'footing#dcc272', skip='z', lm=6); whole(k) and [k.quad(*q, 'oldyel', lm=8) for q in ([(-.02, 0, -.22), (-.02, 0, 0), (-.02, h, 0), (-.02, h, -.22)], [(W, 0, 0), (W, 0, -.22), (W, h, -.22), (W, h, 0)])]
        for x in (.13, 3.23, 6.38, 9.62, 13.1, 16.55, 19.86, 23.18, 26.62, W - .15): k.box(x - .15, 0, 0, x + .15, h, .07, 'oldyel', skip='z', lm=8)
        for x in (1.73, 5.07, 8.27, 11.64, 14.86): vents(k, x, 1.54, 'xvent', 3, .24, .18, .024); [ringbox(k, x + q - .155, 1.505, x + q + .155, 1.815, .028, .035, 'white') for q in (-.42, 0, .42)]
        k.box(14.54, 1.91, .0, 15.32, 2.21, .015, 'mt#d8d4c8', skip='z', lm=0); pic(k, 14.56, 1.93, 15.30, 2.19, 'signvp', .021 if whole(k) else .016, 0)
        for a, b in G: shutter2(k, a, b, 2.16)
        k.solid((-.05, 0, -.3), (W, 2.8, .12))
        if tiles: oldshed(k, W)
        if rubble: heap(k, 1.6, W - 1, -5.6, -.9, 1.35, 560, 3)
def heap(k, x0, x1, z0, z1, h, n, seed, mats=('mt#b0664e', 'mt#c08a72', 'mt#a39a8c', 'mt#cdbfa8', 'mt#8d5240')):
    """broken bricks and plaster in a long heap"""
    r = np.random.default_rng(seed); f = lambda x, z: h * max(0, 1 - ((z - (z0 + z1) / 2) / ((z1 - z0) / 2)) ** 2) * min(1, (x - x0) * .6, (x1 - x) * .6) * (.75 + .3 * math.sin(x * 1.7 + seed) * math.sin(x * .6)); nx, nz = max(8, int((x1 - x0) * 1.6)), 8; X, Z = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(z1, z0, nz + 1)); Y = np.vectorize(f)(X, Z); k.net(np.stack([X, Y + .01, Z], 2), 'earth#a87a62', lm=5)
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1); y = f(x, z); s = r.uniform(.05, .16)
        with k.at(x, y, z, ry=r.uniform(0, 360), rx=r.uniform(-40, 40), rz=r.uniform(-40, 40)): k.box(-s, -s * .35, -s * .5, s, s * .35, s * .5, mats[int(r.integers(len(mats)))], lm=0)
def shed(k, x0, z0, x1, z1, h, mat, roof, pitch=27, facing='E', lm=8, over=.55):
    """a long low house with a gable at each end, its ridge along z"""
    k.box(x0, 0, z0, x1, h, z1, mat, skip='yY', lm=lm); xm = (x0 + x1) / 2; yr = h + (x1 - x0) / 2 * math.tan(math.radians(pitch)); t = math.tan(math.radians(pitch)); a, b = x0 - over, x1 + over; y = h - over * t + .10
    slope(k, [(b, y, z1 + .3), (b, y, z0 - .3), (xm, yr + .10, z0 - .3), (xm, yr + .10, z1 + .3)], roof, lm); slope(k, [(a, y, z0 - .3), (a, y, z1 + .3), (xm, yr + .10, z1 + .3), (xm, yr + .10, z0 - .3)], roof, lm); k.tube([(xm, yr + .12, z0 - .3), (xm, yr + .12, z1 + .3)], .11, 'mt#7a5a4a', n=6); k.box(b - .06, y - .14, z0 - .3, b, y + .01, z1 + .3, 'mt#54402f', lm=0)
    for z, s in ((z0, -1), (z1, 1)):
        with k.at(0, 0, z, ry=0 if s > 0 else 180): poly(k, [(x0 * s, h), (x1 * s, h), (xm * s, yr)] if s > 0 else [(-x1, h), (-x0, h), (-xm, yr)], [], mat, 0, lm=lm)
    k.solid((x0, 0, z0), (x1, h, z1))
def shutter(k, x0, x1, y0, y1, mat='roofgreen'):
    pic(k, x0, y0, x1, y1, mat, .05, 9, uv=((0, 0), ((x1 - x0), 0), ((x1 - x0), y1 - y0), (0, y1 - y0))); frame(k, x0 - .05, y0, x1 + .05, y1 + .05, .06, .05, 'mt#37463c', .07, False)
def row(k):
    """the row along Cửa Bắc: what opened out of it, from the gate northward, as the photographs of 5/9/2007 show it (six of them solved together for where each thing is), that of the stall (12/5/2008), and from the stairs' foot (19/5/2008)"""
    y0, t = rowhouse(k); g = np.random.default_rng(9); X1 = ROWX[1]; L = ROWZ[1] - ROWZ[0]
    with k.at(X1, 0, ROWZ[1], ry=90):                                  # facing the yard; x runs north from the end by the gate
        [k.box(x - .15, 0, 0, x + .15, 3.2, .09, 'oldyel', skip='yz', lm=7) for x in (.15, 3.1, 7.35, 11.4, 15.1, 17.62, 18.74, 23.6, 26.15, 29.2, L - .15)]; [k.box(a, 0, 0, b, .24, .05, 'footing#dcc272', skip='z', lm=6) for a, b in (((0, .35), (2.8, 7.55), (8.42, 15.35), (17.5, 17.8), (18.56, 24.12), (24.97, 26.60), (28.65, 30.4), (31.4, L)) if whole(k) else ((0, L),))]; V = 'xvent#7a7264'      # (its dark foot stops at what opens)
        shutter(k, .35, 2.8, .05, 2.2, 'tin#dcdcd4'); vents(k, 1.55, 2.56, V, 5, .26, .10)
        frame(k, 4.43, .95, 7.03, 2.19, .07, .06, 'mt#2a2320', .05); k.box(4.50, 1.0, -.02, 6.96, 2.14, .01, 'mt#1c1a18', skip='zxXyY', lm=0); [k.box(4.50 + i * .147, 1.0, .02, 4.515 + i * .147, 2.14, .035, 'mt#5d5a50', lm=0) for i in range(17)]; vents(k, 5.5, 2.45, V, 5, .30, .11)
        k.box(7.66, 2.08, .04, 8.30, 2.33, .06, 'mt#d8d4c8', skip='zZ', lm=0); bitpic(k, 7.66, 2.08, 8.30, 2.33, 'signtc', .061); frame(k, 7.55, 0, 8.42, 2.02, .06, .05, 'mt#2f463c', .05, False); pic(k, 7.61, .02, 8.36, 1.98, 'olddoor', .03, 0); vents(k, 9.7, 2.52, V, 3, .26, .10)
        for a, b in ((12.20, 13.36), (13.65, 14.80)):                    # two windows shut with green sheet, a board over the first: stationery and copies
            shutter(k, a, b, .80, 2.46, 'roofgreen#7fb09a'); k.box(a - .10, .66, 0, b + .10, .75, .12, 'oldyel', skip='z', lm=0)
        k.box(12.14, 1.63, .08, 13.36, 2.46, .12, 'mt#c9ccca', skip='zZ', lm=0); bitpic(k, 12.14, 1.63, 13.36, 2.46, 'signvpp', .121); vents(k, 13.5, 2.62, V, 3, .24, .10)
        k.box(15.45, .02, -.04, 17.42, 2.35, .012, 'mt#1d1a17', skip='zxXyY', lm=0); k.box(15.35, 2.35, 0, 17.5, 2.5, .07, 'mt#6d6a5c', skip='z', lm=0)     # a store open to the yard, two white leaves folded back, blue crates in it
        for s, x in ((-1, 15.45), (1, 17.42)):
            with k.at(x, 0, .03, ry=158 if s < 0 else -158): k.box(0 if s < 0 else -.62, .05, -.02, .62 if s < 0 else 0, 2.3, .02, 'mt#d9dbd4', lm=0)
        [crate(k, 15.95 + .5 * (i % 3), .02 + .28 * (i // 3), .30, ('1f57a8', '1f57a8', 'b8261f')[i % 3], i) for i in range(6)]
        for j in range(11):                                              # the end where the tiles had slipped: rows of old boards and felt laid over it like shingles
            u = .05 + j * .083; x = -.45 + g.uniform(-.1, .1); end = 2.1 + 2.0 * min(1, j / 5) + g.uniform(-.45, .35)
            while x < end: w = min(g.uniform(.45, 1.15), end - x + .1); z = .56 - u * 4.265; e = g.normal(0, .022, 4); d = g.uniform(.40, .47); k.quad((x, y0 + (.58 - z) * t + .062 + abs(e[0]), z + .05), (x + w, y0 + (.58 - z) * t + .062 + abs(e[1]), z + .05), (x + w + e[2], y0 + (.58 - z + d) * t + .035, z - d + .05), (x + e[3], y0 + (.58 - z + d) * t + .035, z - d + .05), ('mt#5b4b42', 'mt#66544a', 'mt#4b4039', 'mt#75625a', 'mt#5a4238')[int(g.integers(5))], lm=0); x += w - .03
        q = lambda x, u: (x, y0 + u * 4.265 * t + .10, .58 - u * 4.265); k.quad(q(2.6, .80), q(3.9, .84), q(4.0, .97), q(2.9, .985), 'tin#8fb2c0', lm=0); k.quad(q(1.0, .17), q(1.9, .14), q(2.2, .30), q(1.3, .34), 'tin#b9b5ac', lm=0)
        frame(k, 17.80, 0, 18.56, 2.3, .05, .05, 'mt#c9c9c0', .06, False); k.box(17.84, .02, .01, 18.52, 2.26, .04, 'mt#d5d8d4', lm=0); k.box(17.94, .85, .04, 18.42, 2.06, .05, 'mt#c2c7c4', lm=0); vents(k, 18.2, 2.60, 'xvent#6f665a', 1, .32, .1); [crate(k, 18.18, .30 * i, .42, '1f57a8', i) for i in range(4)]; k.box(17.86, 1.22, .20, 18.54, 1.225, .64, 'pa#d9d8d0', lm=0)
        canteen(k, 18.95, 22.35); V = 'xvent#6f665a'; vents(k, 20.0, 2.68, V, 2, .26, .10); vents(k, 21.5, 2.68, V, 2, .26, .10)
        frame(k, 24.12, 0, 24.97, 2.34, .07, .05, 'mt#2b211c', .05, False); pic(k, 24.18, .02, 24.91, 2.28, 'olddoor#8a7a68', .03, 0); k.quad((25.22, 1.61, .012), (25.49, 1.61, .012), (25.49, 1.98, .012), (25.22, 1.98, .012), 'pa#e6e3d8', lm=0); shutter(k, 26.60, 28.65, .05, 2.28, 'tin#cfd0c8'); vents(k, 27.22, 2.58, V, 2, .30, .10); vents(k, 28.12, 2.58, V, 2, .30, .10)
        # the north end: an awning of pale cloth with a striped skirt let down over a second stall's tables
        a, b, zf, n = 29.7, L + .25, 1.92, 14
        for i in range(n):
            u, v = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; k.net(np.array([[(x, 2.80 - .40 * s - .06 * math.sin(math.pi * s), .06 + (zf - .06) * s) for x in (u, v)] for s in np.linspace(0, 1, 5)]), 'cl#e4dfd0', two=True, lm=0)
            for j in range(3): p, q_ = u + (v - u) * j / 3, u + (v - u) * (j + 1) / 3; k.quad((p, 2.05, zf + .01), (q_, 2.05, zf + .01), (q_, 2.40, zf), (p, 2.40, zf), 'cl#' + ('8f7a5a', 'e9e4d6', 'c8bfa8')[j], lm=0, two=True)
        k.cyl((a, 2.40, zf), (b, 2.40, zf), .016, 'me#a9acae', n=6); [k.tube([(x, 1.95, .04), (x, 2.38, zf - .02)], .013, 'me#a9acae', n=5) for x in (a + .1, b - .1)]
        frame(k, 30.4, 0, 31.4, 2.15, .06, .05, 'mt#3f6b58', .05, False); [pic(k, e, .02, e + .45, 2.09, 'cdoor#9fc4b4', .03, 0) for e in (30.45, 30.90)]; table(k, 32.2, 1.25); stool(k, 33.2, .55, 'c4241c')
def canteen(k, x0, x1):
    """the stall as on 12/5/2008, 07:55: an awning of striped cloth let down on a pipe, a row of little flags on a string under it, a white panel on the wall with a clock, a small oven on a shelf and bunches of packets hung up, before it a case of glass and steel in three shelves, a red trolley with a cold box, bottles in a crate, red stools, two old chairs (stex3.py draws the small things; nobody's name on any)"""
    z1, y1, y0 = 1.80, 2.16, 2.60; r = np.random.default_rng(5); S = 'mt#bcbebf'; m = (x0 + 1.15 + x1 - .10) / 2
    def bit(p0, q0, p1, q1, z, uv, mat='stallbits', lean=0., two=False, lm=0): u0, v0, u1, v1 = uv if mat != 'stallbits' else (uv[0], .5 + uv[1] / 2, uv[2], .5 + uv[3] / 2); k.quad((p0, q0, z), (p1, q0, z), (p1, q1, z - lean), (p0, q1, z - lean), mat, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], lm, two=two)
    aw = lambda x, t: (x, y0 + (y1 - y0) * t - .05 * math.sin(math.pi * t) + .012 * math.sin(x * 5 + t * 3), .04 + (z1 - .04) * t); X = np.linspace(x0 - .12, x1 + .12, 9); Z = np.linspace(0, 1, 6)
    k.net(np.array([[aw(x, t) for x in X] for t in Z[::-1]]), 'awning', two=True, uv=np.array([[(x, .03 + t * .94) for x in X] for t in Z]), lm=7); k.cyl((x0 - .16, y1 - .02, z1), (x1 + .16, y1 - .02, z1), .036, 'mt#8b8c8a', n=9); [k.tube([(x, 1.95, .04), (x, y1 - .03, z1 - .02)], .014, S, n=5) for x in (x0 - .07, x1 + .07)]
    for i in range(26):                                                 # what the trees had let fall on it
        x, t, q, w = r.uniform(x0, x1), r.uniform(.1, 1) ** .7, r.uniform(0, 6.28), r.uniform(.03, .05); i_, j_ = int(r.integers(4)), int(r.integers(4)); P = [(x + w * (c * math.cos(q) - s * math.sin(q)), t + w * (c * math.sin(q) + s * math.cos(q)) / 1.85) for c, s in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.quad(*[(aw(*p)[0], aw(*p)[1] + .012, aw(*p)[2]) for p in P], 'dry', [((i_ + e) / 4, (j_ + f) / 4) for e, f in ((.03, .03), (.97, .03), (.97, .97), (.03, .97))], 0)
    k.cyl((x0 + .1, y1 + .005, z1 - .36), (x1 - .1, y1 + .005, z1 - .36), .003, 'mt#5a5a58', n=3, caps=False)
    for i in range(10):
        if i in (5,): continue
        x = x0 + .22 + i * .285; bit(x, 1.86, x + .235, 2.165, z1 - .36 + .012 * (i % 2), (.0062, .545, .1812, .998) if i % 2 == 0 else (.1937, .545, .3687, .998), lean=.03 * math.sin(i * 2.1), two=True)
    # the panel on the wall, its clock, the shelf with the oven, what hung there
    k.box(x0 + .98, .9, .0, x1 - .42, 2.34, .025, 'mt#d2cdc0', skip='z', lm=9); [k.box(x, .9, .0, x + .05, 2.36, .045, 'mt#8c7a55', skip='z', lm=0) for x in (x0 + .93, x1 - .42)]; cx, cy = x0 + 1.98, 1.98; bit(cx - .155, cy - .155, cx + .155, cy + .155, .042, (.3815, .5135, .6185, .9875)); k.cyl((cx, cy, .025), (cx, cy, .04), .15, 'mt#17171a', n=22, caps=False)
    k.box(x0 + 1.2, 1.36, .02, x1 - .5, 1.385, .38, 'mt#a99a7c', lm=0); o = x0 + 2.32; k.box(o, 1.385, .05, o + .47, 1.67, .37, 'pl#dedbd2', r=.01, lm=0); bit(o + .005, 1.39, o + .465, 1.665, .372, (.628, .515, .998, .998))
    for x, y, c, n in ((x0 + .66, 1.70, 0, 6), (x0 + .64, 1.44, 0, 4), (x0 + 1.48, 1.72, 1, 7), (x0 + 1.52, 1.50, 1, 5), (x0 + 1.18, 1.62, 1, 3)):
        for i in range(n):
            u = c * .5 + r.uniform(.02, .30) + (.0 if y > 1.5 else .1) * (1 - c); w, h, q = .17, .115, r.uniform(-22, 22)
            with k.at(x + r.uniform(-.07, .07), y + r.uniform(-.07, .07), .07 + .045 * i, rz=q, ry=r.uniform(-24, 24)): k.quad((-w, -h, 0), (w, -h, 0), (w, h, .0), (-w, h, .0), 'packs', [(u, .005), (u + .17, .005), (u + .17, .235), (u, .235)], 0)
    # the case: two halves, three shelves, bags and buns in two rows on each
    a, b, za, zb = x0 + 1.15, x1 - .10, .98, 1.52; k.box(a, .12, za, b, .54, zb, 'mt#a9a6a0', skip='Z', lm=6); [bit(p, .12, q, .54, zb, (.627 + .002 * i, .006, .997 - .002 * i, .494), lm=6) for i, (p, q) in enumerate(((a, m), (m, b)))]; k.quad((a - .002, .12, za), (a - .002, .12, zb), (a - .002, .54, zb), (a - .002, .54, za), 'stallbits', [(u, .5 + v / 2) for u, v in [(.70, .01), (.90, .01), (.90, .49), (.70, .49)]], 6)
    [k.box(a - .004, y0_, zb - .012, b + .004, y1_, zb + .010, S, lm=0) for y0_, y1_ in ((.095, .135), (.53, .56), (1.335, 1.365))]; [k.box(x - .014, .12, z - .012, x + .014, 1.34, z + .012, S, lm=0) for x in (a + .012, m, b - .012) for z in (za + .012, zb)]; [k.box(x - .012, 1.335, za, x + .012, 1.362, zb, S, lm=0) for x in (a + .012, b - .012)]; k.box(a, 1.335, za, b, 1.36, za + .024, S, lm=0)
    [(k.cyl((x, .05, z - .02), (x, .05, z + .02), .05, 'mt#2a2a2b', n=10), k.box(x - .02, .05, z - .012, x + .02, .12, z + .012, S, lm=0)) for x in (a + .1, m, b - .1) for z in (za + .08, zb - .08)]
    for y in (.80, 1.07): k.box(a + .01, y, za + .02, b - .01, y + .008, zb - .02, 'glass', lm=0); k.box(a, y - .006, zb - .028, b, y + .014, zb - .016, S, lm=0)
    k.box(a + .01, .54, za + .02, b - .01, .548, zb - .02, 'mt#b9bab8', skip='yxXzZ', lm=6); k.box(a, 1.345, za, b, 1.356, zb, 'glass', lm=0); k.quad((a, .56, zb - .004), (b, .56, zb - .004), (b, 1.335, zb - .004), (a, 1.335, zb - .004), 'glass', [(0, 0), (1, 0), (1, 1), (0, 1)], 0); k.quad((a, .56, za), (a, .56, zb), (a, 1.335, zb), (a, 1.335, za), 'glass', [(0, 0), (1, 0), (1, 1), (0, 1)], 0)
    for j, y in enumerate((.549, .809, 1.079)):
        for i, (p, q) in enumerate(((a + .02, m - .01), (m + .01, b - .02))):
            for z, c, e in ((zb - .30, 1 - i, .05), (zb - .16, i, .045), (zb - .055, i, .03)):
                if e == .045: c, sh = 1 - i, .06
                else: sh = 0
                v = 1 - (j + 1) * .25; bit(p + sh, y, q - sh * .3, y + .252, z, (c * .5 + .002, v + .003, c * .5 + .498, v + .247) if (i + j) % 2 or e != .05 else (c * .5 + .498, v + .003, c * .5 + .002, v + .247), 'packs', e, two=e == .05)
    for i in range(9): ell(k, (m + .40 + .085 * (i % 5) + .03 * (i // 5), 1.395 + .05 * (i // 5), 1.18 + .11 * ((i * 2) % 3) * .8), (.075, .036, .048), 'mt#' + ('c98a3e', 'd8a052', 'b9782f', 'cf9648')[i % 4], 9, 6)
    k.box(m + .33, 1.36, 1.10, m + .86, 1.368, 1.40, 'me#b9b6ae', lm=0)
    for dx, c in ((.20, 'd2601c'), (.47, 'e0b818'), (.56, 'b0202a'), (2.02, 'c8451c')): k.cyl((a + dx, 1.36, 1.24), (a + dx, 1.50, 1.24), .030, 'pl#' + c, n=11); k.cyl((a + dx, 1.50, 1.24), (a + dx, 1.585, 1.24), .013, 'pl#' + ('f0c21c' if c != 'e0b818' else 'c8281e'), r1=.005, n=7)
    k.cyl((m + .02, 1.36, 1.22), (m + .02, 1.47, 1.22), .040, 'pl#cfd8dc', n=11, caps=False); [k.cyl((m + .02 + .02 * math.cos(q), 1.38, 1.22 + .02 * math.sin(q)), (m + .02 + .055 * math.cos(q), 1.61 + .02 * (i % 3), 1.22 + .055 * math.sin(q)), .005, 'pl#' + ('2f9ad0', 'e6c81e')[i % 2], n=4, caps=False) for i, q in enumerate(np.linspace(0, 6.0, 10))]
    for i in range(6): k.box(m + .12 + .075 * (i % 3), 1.36 + .045 * (i // 3), 1.12, m + .19 + .075 * (i % 3), 1.403 + .045 * (i // 3), 1.24, 'pa#' + ('c8322c', 'e3b52a', '3f8a4f', '2f6fb8', 'd85a8f', 'e8862a')[i], lm=0)
    k.solid((a, 0, .9), (b, 1.4, 1.55))
    # the trolley with its cold box, a crate of empties under it, one of full bottles before it
    t = x0 + .66; R = 'pl#c21f24'; q = np.linspace(0, np.pi / 2, 5)
    for z, h in ((1.47, 1.10), (1.02, .98)): k.tube([(t - .27, .07, z), (t - .27, h - .07, z)] + [(t - .27 + .07 * (1 - math.cos(e)), h - .07 + .07 * math.sin(e), z) for e in q] + [(t + .27 - .07 * (1 - math.cos(e)), h - .07 + .07 * math.sin(e), z) for e in q[::-1]] + [(t + .27, h - .07, z), (t + .27, .07, z)], .015, R, n=7)
    [k.box(t - .27, y, 1.02, t + .27, y + .022, 1.47, R, lm=0) for y in (.15, .455)]; [k.cyl((t + e, .045, z - .015), (t + e, .045, z + .015), .045, 'mt#26262a', n=10) for e in (-.25, .25) for z in (1.04, 1.45)]
    k.box(t - .245, .478, 1.04, t + .245, .835, 1.45, R, r=.014, lm=0); k.box(t - .252, .835, 1.035, t + .252, .875, 1.457, 'pl#e9e6df', r=.008, lm=0); k.box(t - .25, .875, 1.04, t + .25, .925, 1.452, R, r=.016, lm=0); bit(t - .225, .50, t + .225, .815, 1.4515, (.003, .006, .372, .494)); crate(k, t, .172, 1.24, 'b81f24', 2); k.solid((t - .3, 0, 1.0), (t + .3, 1.1, 1.5))
    crate(k, t - .02, 0, 1.76, 'c4241c', 5)
    for i in range(12): x, z = t - .165 + .098 * (i % 4), 1.66 + .098 * (i // 4); c = ('c86a14', 'd8a01c', '2a1614', 'c8461c', 'b8c4c0', 'd8901c')[(i * 5) % 6]; k.cyl((x, .03, z), (x, .19, z), .029, 'gl#' + c, n=9, caps=False); k.cyl((x, .19, z), (x, .275, z), .029, 'gl#a9b4b0', r1=.012, n=9, caps=False); k.cyl((x, .275, z), (x, .29, z), .014, 'mt#' + ('c8322c', 'e0c22a', 'd9d9d6')[i % 3], n=8)
    for x, ry in ((x0 + .28, 8), (x0 + .02, -6)):                       # two old school chairs against the wall
        with k.at(x - .0, 0, .34, ry=ry): B = 'pine#6d5642'; F = 'mt#3a3531'; k.box(-.18, .43, -.17, .18, .447, .17, B, lm=0); k.box(-.19, .68, -.20, .19, .86, -.185, B, r=.004, lm=0); [k.tube([(s * .17, 0, .17), (s * .17, .43, .15), (s * .17, .44, -.16), (s * .17, .86, -.205)], .010, F, n=5) for s in (-1, 1)]; [k.tube([(s * .17, 0, -.20), (s * .17, .43, .0)], .010, F, n=5) for s in (-1, 1)]
    bit(x0 + .10, .4495, x0 + .44, .4497, .44, (.378, .006, .622, .494)) if False else k.quad((x0 + .12, .4505, .46), (x0 + .44, .4505, .50), (x0 + .46, .4505, .24), (x0 + .14, .4505, .20), 'stallbits', [(u, .5 + v / 2) for u, v in [(.378, .006), (.622, .006), (.622, .494), (.378, .494)]], 0)
    for x, z, c in ((x0 + .05, 1.18, 'c4241c'), (x0 - .55, 1.05, 'c4241c'), (x1 + .5, 1.3, '2a62b0'), (x1 + .9, 1.75, 'c4241c')): stool(k, x, z, c)
def gate(k, new=False):
    """the way in from Cửa Bắc: two piers, leaves of iron, and inside it the blue arched roof over the bicycles' queue"""
    x = -7.1; z0, z1 = 43.6, 48.8
    for z in (z0, z1): k.box(x - .35, 0, z - .35, x + .35, 3.3, z + .35, 'yel', lm=9); k.box(x - .45, 3.3, z - .45, x + .45, 3.46, z + .45, 'white', lm=0); k.box(x - .3, 3.46, z - .3, x + .3, 3.7, z + .3, 'yel', lm=0); k.solid((x - .4, 0, z - .4), (x + .4, 3, z + .4))
    gm = 'mt#2f5546' if new else 'mt#54605a'; k.box(x - .05, 3.0, z0 + .35, x + .05, 3.1, z1 - .35, gm, lm=0)
    for s, zz, an in ((1, z0 + .36, 97), (-1, z1 - .36, -97)):           # both leaves swung in
        with k.at(x + .02, 0, zz, ry=-90 * s + an):
            w = (z1 - z0) / 2 - .4; frame(k, 0, .12, w, 2.55, .05, .04, gm, .02); k.box(0, .9, -.02, w, .95, .02, gm, lm=0); k.box(0, .14, -.01, w, .9, .005, gm, lm=0); [k.box(q, .95, -.009, q + .02, 2.75, .009, gm, lm=0) for q in np.arange(.1, w, .13)]
    if new: k.box(x - .12, 3.25, z0 + .3, x - .04, 4.55, z1 - .3, 'mt#1f4f96', lm=0); pic_x(k, x - .121, 3.25, z0 + .3, 4.55, z1 - .3, 'signgate', -1); [flagp(k, x, 4.5, z0 + .5 + i * .84, c) for i, c in enumerate(('c8201c', 'e3b52a', '2f6fb0', 'c8201c', 'e3b52a', 'c8201c'))]
    else: k.box(x - .10, 3.1, z0 + .3, x + .02, 3.85, z1 - .3, 'mt#1f4f96', lm=0); pic_x(k, x - .101, 3.1, z0 + .3, 3.85, z1 - .3, 'signgate', -1)
def flagp(k, x, y, z, c):
    k.cyl((x, y, z), (x, y + 1.3, z), .012, 'mt#c9c4b8', n=5, caps=False); r = np.random.default_rng(int(z * 100)); k.sheet(lambda u, v: np.array([x - .02 + .10 * np.sin(v * 3 + u * 4) * u, y + 1.28 - .62 * v - .25 * u * (1 - v), z + .52 * u * (1 - v * .9)]), 4, 4, 'redflag' if c == 'c8201c' else 'cl#' + c, lm=0, two=c != 'c8201c')
def pic_x(k, x, y0, z0, y1, z1, mat, s, lm=0):
    """a picture on a face that looks along x (s: which way)"""
    if s < 0: k.quad((x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0), mat, [(0, 0), (1, 0), (1, 1), (0, 1)], lm)
    else: k.quad((x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1), mat, [(0, 0), (1, 0), (1, 1), (0, 1)], lm)
def canopy(k, x0=-5.6, x1=-1.6, z0=44.4, z1=48.6):
    """a low vault of blue sheet on pipes"""
    n = 10; a = np.linspace(-1, 1, n + 1); h = lambda t: 2.45 + .75 * (1 - t * t); P = [[(x, h(t), (z0 + z1) / 2 + t * (z1 - z0) / 2) for t in a] for x in np.linspace(x0, x1, 5)]; k.net(np.array(P), 'blue', two=True, lm=6)
    for x in np.linspace(x0 + .05, x1 - .05, 3): k.tube([(x, h(t) - .03, (z0 + z1) / 2 + t * (z1 - z0) / 2) for t in a], .022, 'mt#3a4650', n=5); [k.cyl((x, 0, z), (x, 2.45, z), .03, 'mt#3a4650', n=6, caps=False) for z in (z0, z1)]; [k.solid((x - .05, 0, z - .05), (x + .05, 2.4, z + .05)) for z in (z0, z1)]
def westwall(k, x=-7.1, spans=((-14.6, 43.3), (49.1, 58)), new=False):
    for a, b in spans: k.box(x - .12, 0, a, x + .12, 2.5, b, 'oldyel', skip='y', lm=8); k.box(x - .2, 2.5, a, x + .2, 2.6, b, 'grey', lm=0); k.solid((x - .15, 0, a), (x + .15, 2.6, b))
def southwest(k):
    """the shed in the corner by the gate, its wide door"""
    W = 3.95; zf = SW[1] + 1.5
    with k.at(3.15, 0, zf, ry=180): poly(k, rect(0, 0, W, 2.9), [], 'oldyel', 0, lm=9); k.box(0, 0, 0, W, .22, .04, 'footing#dcc272', skip='z', lm=5); shutter(k, .8, 3.1, .05, 2.3, 'tin#b9b7ac'); slope(k, [(.0, 2.75, .6), (W + .4, 2.75, .6), (W + .4, 4.7, -3.2), (.0, 4.7, -3.2)], 'roofred#d8c2b4', 6); whole(k) and k.quad((0, 4.67, -3.2), (W + .4, 4.67, -3.2), (W + .4, 2.72, .6), (0, 2.72, .6), 'pine#6d5a48', lm=4); vents(k, 1.95, 2.5, 'xvent#7a7264', n=4, s=.2); k.solid((0, 0, -.4), (W, 3, .05))
    k.box(3.05, 0, SW[1], 3.25, 2.8, zf + .06, 'oldyel', skip='y', lm=5); k.solid((3.0, 0, SW[1] - .1), (3.3, 2.8, zf + .1))        # (where the shed meets the yellow wall)
    k.box(-.8, 0, zf, -.6, 2.6, 62, 'oldyel', skip='y', lm=5); k.box(-7.1, 0, 57.9, -.6, 2.6, 58.1, 'oldyel', skip='y', lm=6); k.solid((-7.1, 0, 57.8), (-.6, 2.6, 58.2))
# ── 2008 and after ──
def hoarding(k):
    """corrugated sheets round the works, as the photograph of 12/5/2008 has them: grey ones right across the yard from the east house to the old tree, dark green ones on from there, that turn at a corner toward the yellow wall; the opening left beside that wall and the grey lane from it to the bicycles are a guess"""
    P = [((67.9, 47.6), (46.0, 45.6), 'hoardg', 2.12), ((46.0, 45.6), (32.5, 46.5), 'hoardg', 2.12), ((31.75, 46.15), (25.2, 45.9), 'hoard', 2.55), ((25.2, 45.9), (25.15, 49.2), 'hoard', 2.55), ((32.35, 46.5), (32.35, 63.5), 'hoardg', 2.12), ((32.35, 63.5), (46.2, 63.5), 'hoardg', 2.12), ((SW[0] - .1, 57.2), (SW[0] - .1, SW[1] + .1), 'hoardg', 2.12)]      # (the last: where the shed's gable had stood)
    for m, ((x0, z0), (x1, z1), mat, H_) in enumerate(P):
        L = math.hypot(x1 - x0, z1 - z0); n = max(2, int(L / 1.05))
        with k.at(x0, 0, z0, ry=math.degrees(math.atan2(-(z1 - z0), x1 - x0))):
            r = np.random.default_rng(int(L * 10))
            for i in range(n): a = i * L / n; h = H_ + r.uniform(-.05, .05); d = .02 * (i % 2); k.quad((a, 0, d), (a + L / n + .03, 0, d), (a + L / n + .03, h, d), (a, h, d), mat, lm=8, two=True)
            for i in range(0, n, 3): k.box(i * L / n, 0, -.09, i * L / n + .05, H_ - .06, -.03, 'mt#4d463c', lm=0)
            s = max(1, int(L / 3)) if abs(z1 - z0) > .1 and abs(x1 - x0) > .1 else 1; [k.solid((i * L / s - .02, 0, -.12), ((i + 1) * L / s + .02, 2.6, .06)) for i in range(s)]
def works(k):
    """behind the sheets: brick heaps, the first columns of the new house, and by the gate the footings of the hall (seen from the second floor; from the air on 13/10/2008)"""
    heap(k, 33, 64, 56.4, 62.6, 1.5, 700, 8); r = np.random.default_rng(2)
    for i in range(9):
        for z in (52.6, 56.0, 62.2):
            if i == 8: continue                                         # (that one would stand in the way to the bicycles)
            x = 65.2 - i * 4.29; h = 3.9 if i < 5 else 1.2; k.box(x - .22, 0, z - .22, x + .22, h, z + .22, 'grey', lm=0); [k.cyl((x + a, h, z + b), (x + a, h + .9, z + b), .012, 'mt#7a4a34', n=4, caps=False) for a in (-.14, .14) for b in (-.14, .14)]
    k.box(65.6, 3.7, 52.2, 47.6, 3.95, 62.8, 'grey', lm=4); [k.cyl((x, 0, z), (x, 3.7, z), .04, 'mt#a5793f', n=5, caps=False) for x in np.arange(48.5, 65, 1.5) for z in (54.2, 58.4, 61.5)]
    for x in (-2.4, 3.6, 9.6, 15.2): k.box(x - .3, 0, 60, x + .3, .45, 91.5, 'grey', skip='y', lm=3)
    for z in (60, 68, 76, 84, 91.2): k.box(-2.6, 0, z, 15.4, .45, z + .5, 'grey', skip='y', lm=3)
def Cnew(k):
    """four storeys on open arches, seven bays and a wing (laid straight out of the picture of 3/6/2021)"""
    w = 4.29; n = 8; W = n * w; LV = (.12, 3.95, 8.10, 12.20); D = 2.4; Yt = 16.2
    def block(n, W, D, wing=False):
        P = .48; H = [arch(i * w + P, (i + 1) * w - P, .0, 2.95, 3.55, 10) for i in range(n)]; U = []
        for i in range(n): x = (i + .5) * w; U += [rect(x - 1.16, 5.22, x + 1.16, 7.38), rect(x - 1.16, 8.95, x + 1.16, 11.45), arch(x - 1.16, x + 1.16, 13.05, 15.0, 15.62, 8)]
        wall(k, rect(0, 0, W, 3.86), H, 'yel', .55, 'yel', 9, lmr=7, skip=(0,) if whole(k) else ()); wall(k, rect(0, 3.86, W, Yt), U, 'yel', .32, 'yel', 9, lmr=7); k.box(0, 3.84, 0, W, 3.98, .28, 'yel', skip='z', lm=6)
        for i in range(n):
            x = (i + .5) * w; vents(k, x, 4.42, n=3, s=.42, gap=.36, z=.03 if whole(k) else .012); k.box(x - 1.16, 5.12, -.05, x + 1.16, 5.17, .02, 'white', lm=0)
            for y0 in (7.62, 11.70): k.box(x - 1.16, y0, 0, x + 1.16, y0 + .56, .02, 'brickw', skip='z', lm=6); k.box(x - 1.32, y0 + .60, 0, x + 1.32, y0 + .74, .16, 'yel', skip='z', lm=0); k.box(x - 1.16, y0 + .78, 0, x + 1.16, y0 + 1.30, .02, 'brickw', skip='z', lm=6)
            for y0, y1 in ((8.95, 9.38), (13.05, 13.48)): k.box(x - 1.16, y1, -.14, x + 1.16, y1 + .05, -.08, 'white', lm=0); [k.box(x - 1.16 + j * .116, y0, -.13, x - 1.14 + j * .116, y1, -.10, 'white', skip='yY', lm=0) for j in range(21)]
            band(k, arcpts(x - 1.17, x + 1.17, 15.0, 15.64, 8), .20, .05, 'white', side=1)
        for i in range(n + 1):
            x = i * w; a, b = max(0, x - .42), min(W, x + .42); k.box(a, 3.98, 0, b, 13.2, .14, 'yel', skip='z', lm=6); k.box(a - .05, 13.2, 0, b + .05, 13.34, .20, 'yel', skip='z', lm=0); p0, p1 = max(0, x - P), min(W, x + P)
            for y0, y1, d in ((0, .42, .16), (.42, .54, .20), (.90, 1.10, .10), (2.75, 2.95, .12)): k.box(p0 - (.0 if x <= 0 else .06), y0, 0, p1 + (0 if x >= W else .06), y1, d, 'yel' if y0 != .42 else 'mt#c9702e', skip='' if whole(k) else 'z', lm=0)
            for q in (-.17, .17):
                if 0 < x + q < W: prism(k, [(0, 14.7), (.18, 14.66), (.24, 15.3), (.55, 15.95), (.55, Yt), (0, Yt)], x + q - .08, x + q + .08, 'mt#5d2722')
            k.solid((p0, 0, -.55), (p1, 3, .15))
            if i < n: k.box(x + P, 0, -.58, x + w - P, .123, .02, 'grey', skip='yzxX', lm=6)      # the edge of its floor, between the piers
        if whole(k): [k.quad(*q, 'yel', lm=6) for q in ([(0, 0, -.55), (0, 0, 0), (0, 3.86, 0), (0, 3.86, -.55)], [(W, 0, 0), (W, 0, -.55), (W, 3.86, -.55), (W, 3.86, 0)])]
        for f in range(4):
            y, C = LV[f], (3.8, 7.95, 12.05, 16.1)[f]; k.panel((0, y, 0), (1, 0, 0), (0, 0, -1), W, D if f else D, 'whitefl', lm=5); k.panel((0, C, -D), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=4)
            if f:
                k.panel((0, y, -D), (1, 0, 0), (0, 1, 0), W, C - y, 'yel', lm=5)
                for i in range(n):
                    with k.at((i + .5) * w, y, -D): frame(k, -1.1, .9, .2, 2.4, .06, .05, DK2, .05); pic(k, -1.04, .96, -.45, 2.34, 'bwin', .03, 0); pic(k, -.45, .96, .14, 2.34, 'bwin', .03, 0); frame(k, .45, 0, 1.35, 2.3, .06, .05, DK2, .05, False); pic(k, .5, 0, 1.3, 2.25, 'olddoor', .03, 0)
        k.box(-.6, Yt, -.4, W + .6, Yt + .10, .95, 'ceilw', skip='z', lm=4); k.box(-.6, Yt - .05, .88, W + .6, Yt + .34, 1.0, 'yel', lm=4)
    with k.at(63.72, 0, 55.06, ry=180): block(n, W, D)                  # (x runs west)
    with k.at(68.2, 0, 50.53, ry=180): block(1, 4.48, D)
    with k.at(63.72, 0, 50.53, ry=-90): poly(k, rect(0, 0, 4.53, Yt), [arch(.55, 4.0, 0, 2.95, 3.55, 8), rect(.7, 5.22, 3.8, 7.38), rect(.7, 8.95, 3.8, 11.45), arch(.7, 3.8, 13.05, 15.0, 15.62, 8)], 'yel', 0, lm=7); H = arch(.55, 4.0, 0, 2.95, 3.55, 8); whole(k) and (poly(k, rect(0, 0, 4.53, 3.8), [H], 'yel', -.30, True, lm=7), reveal(k, H, 0, -.30, 'yel', 7, (0,)), k.quad((4.53, 0, 0), (4.53, 0, -.30), (4.53, 3.8, -.30), (4.53, 3.8, 0), 'yel', lm=6))
    # open to the south yard on the ground; closed above
    x1, x0 = 63.72 + 4.48, 63.72 - W; k.panel((x0, .12, 57.4), (1, 0, 0), (0, 0, -1), x1 - x0, .01, 'whitefl', lm=2); k.panel((x0, .12, 65.6), (1, 0, 0), (0, 0, -1), x1 - x0, 8.2, 'whitefl', lm=4); k.panel((x0, 3.8, 57.4), (1, 0, 0), (0, 0, 1), x1 - x0, 8.2, 'ceilw', lm=3); k.panel((63.72, .118, 57.5), (1, 0, 0), (0, 0, -1), 4.48, 4.6, 'whitefl', lm=4); k.panel((63.72, 3.8, 52.9), (1, 0, 0), (0, 0, 1), 4.48, 4.6, 'ceilw', lm=3)
    with k.at(x0, 0, 65.6): U = [rect((i + .5) * w - 1.2, y, (i + .5) * w + 1.2, y + 1.7) for i in range(n) for y in (5.0, 9.1, 13.2)]; wall(k, rect(0, 3.8, W + 4.48, Yt), [], 'yel', .2, None, 5); [(pic(k, (i + .5) * w - 1.2 + j * .8, y, (i + .5) * w - 1.2 + (j + 1) * .8, y + 1.7, 'bwin', .02, 0)) for i in range(n + 1) for y in (5.0, 9.1, 13.2) for j in range(3)]
    for i in range(n + 2): x = min(x1 - .3, x0 + i * w); [k.box(x - .3, 0, z - .3, x + .3, 3.8, z + .3, 'yel', lm=5) for z in (60.5, 65.2)]; [k.solid((x - .3, 0, z - .3), (x + .3, 3, z + .3)) for z in (60.5, 65.2)]
    for x, s in ((x0, -1), (x1, 1)):
        with k.at(x, 0, 0, ry=90 * s): poly(k, [(-65.6, 3.8), (-55.06, 3.8), (-55.06, Yt), (-65.6, Yt)] if s > 0 else [(55.06, 3.8), (65.6, 3.8), (65.6, Yt), (55.06, Yt)], [], 'yel', 0, lm=5)
    y = Yt + .36; a, b, c, d = x0 - 1, x1 + .6, 54.0, 66.6; zr = (c + d) / 2; yr = y + 3.1; q = 5.; whole(k) and k.quad((a + .02, y - .02, c + .02), (b - .02, y - .02, c + .02), (b - .02, y - .02, d - .02), (a + .02, y - .02, d - .02), 'ceilw', lm=1.5); slope(k, [(b, y, c), (a, y, c), (a + q, yr, zr), (b - q, yr, zr)], 'roofred', 4); slope(k, [(a, y, d), (b, y, d), (b - q, yr, zr), (a + q, yr, zr)], 'roofred', 4); slope(k, [(a, y, c), (a, y, d), (a + q, yr, zr)], 'roofred', 4); slope(k, [(b, y, d), (b, y, c), (b - q, yr, zr)], 'roofred', 4); slope(k, [(68.8, y, 49.6), (63.2, y, 49.6), (63.2, y + 1.6, 54.2), (68.8, y + 1.6, 54.2)], 'roofred', 4)
@contextlib.contextmanager
def full(k):
    """what stands right on a street keeps its small parts there too (sets_out.py: Far leaves them out)"""
    if not hasattr(k, 'drop'): yield; return
    was = k.drop, k.least, k.thin; k.drop = k.drop - {'mt', 'white', 'grey'}; k.least, k.thin = .05, .008; yield; k.drop, k.least, k.thin = was
def hall(k):
    """the sports hall by the gate: cream walls, ochre arches round fan windows under a wine-red band, white brackets under flat eaves, a low annex along Cửa Bắc (street pictures of January 2017; from the air its roof is there on 5/12/2009)"""
    x0, x1, z0, z1, h, Y = -2.7, 15.4, 60., 91., 8.95, 6.0; ALONG, ACROSS = [67.2 + 5.03 * i for i in range(5)], [1.32, 6.35, 11.38]
    def side(a, b, C, low):
        poly(k, rect(a, 0, b, h - .3), [], 'cream', 0, lm=7); poly(k, rect(a, Y, b, h - .4), [], 'mt#5a2a30', .02, lm=5)
        for q in C:
            arc = lambda r, n=17: [(q + r * math.cos(t), Y + r * math.sin(t)) for t in np.linspace(0, math.pi, n)]; disc = lambda r, n=20: [(q + r * math.cos(t), Y + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]
            poly(k, arc(1.95), [], 'yel', .05, lm=0); poly(k, arc(1.42), [], 'mt#2b3a3c', .07, lm=0); poly(k, disc(.74), [], 'yel', .09, lm=0); poly(k, disc(.64), [], 'cream', .10, lm=0)
            [k.tube([(q + r * math.cos(t), Y + r * math.sin(t), .085) for r in (.72, 1.43)], .022, 'mt#d8d2bf', n=4, caps=False) for t in np.radians((22.5, 45, 67.5, 90, 112.5, 135, 157.5))]
        for q in [C[0] - 2.515 + 5.03 * i for i in range(len(C) + 1)]:       # between the arches a slim pier with its square, over it the bracket
            k.box(q - .14, 3.72, 0, q + .14, Y - .5, .07, 'cream', skip='zyY', lm=0); k.box(q - .34, Y - .5, 0, q + .34, Y - .02, .13, 'yel', skip='z', lm=0); k.box(q - .13, Y - .39, .13, q + .13, Y - .13, .155, 'white', skip='z', lm=0); k.box(q - .045, h - 1.55, .02, q + .045, h - .4, .10, 'white', skip='z', lm=0); k.box(q - .045, h - .52, .02, q + .045, h - .4, .86, 'white', skip='z', lm=0)
        k.box(a, 3.55, 0, b, 3.72, .10, 'yel', skip='z', lm=5); k.box(a - .95, h - .4, -.3, b + .95, h, .95, 'cream', lm=5)
        for q, y0, y1, w in low: frame(k, q - w, y0, q + w, y1, .07, .06, 'mt#4a5a50', .06); [pic(k, q - w + .06 + i * (2 * w - .12) / 3, y0 + .06, q - w + .06 + (i + 1) * (2 * w - .12) / 3, y1 - .06, 'bwin', .03, 0) for i in range(3)]
    with full(k):
        with k.at(x0, 0, 0, ry=-90): side(z0, z1, ALONG, [(62.2, 1.4, 3.4, 1.0), (88.6, 1.0, 2.9, .9)])
        with k.at(x1, 0, 0, ry=90): side(-z1, -z0, [-z for z in ALONG[::-1]], [(-z, 1.0, 2.9, .9) for z in [62.2] + ALONG])
        with k.at(0, 0, z1): side(x0, x1, ACROSS, [(q, 1.0, 2.9, .9) for q in (ACROSS[0], ACROSS[2])]); frame(k, 5.35, 0, 7.35, 2.6, .07, .05, 'mt#3f6b58', .05, False); pic(k, 5.42, 0, 6.35, 2.53, 'olddoor#7fae98', .03, 0); pic(k, 6.35, 0, 7.28, 2.53, 'olddoor#7fae98', .03, 0)
        with k.at(0, 0, z0, ry=180): side(-x1, -x0, [-q for q in ACROSS[::-1]], [])
        k.box(-4.9, 0, 64.5, x0, 3.7, 85.5, 'cream', skip='yYX', lm=6); k.box(-5.45, 3.7, 64.0, x0, 4.12, 86., 'cream', skip='X', lm=5)
        with k.at(-4.9, 0, 0, ry=-90):
            for z in np.arange(66.2, 85, 2.36): frame(k, z - .45, 1.9, z + .45, 3.05, .05, .05, 'mt#4a5a50', .05); pic(k, z - .41, 1.94, z, 3.01, 'bwin', .03, 0); pic(k, z, 1.94, z + .41, 3.01, 'bwin', .03, 0)
    a, b, c, d, y = x0 - .95, x1 + .95, z0 - .95, z1 + .95, h; xm = (a + b) / 2; yr = y + 2.4; q = 6; slope(k, [(b, y, d), (b, y, c), (xm, yr, c + q), (xm, yr, d - q)], 'tin#a3493b', 4); slope(k, [(a, y, c), (a, y, d), (xm, yr, d - q), (xm, yr, c + q)], 'tin#a3493b', 4); slope(k, [(b, y, c), (a, y, c), (xm, yr, c + q)], 'tin#a3493b', 4); slope(k, [(a, y, d), (b, y, d), (xm, yr, d - q)], 'tin#a3493b', 4); k.solid((-4.9, 0, z0), (x1, 5, z1))
# ── the walls on the streets ──
WEST = [(-7.2, 58.0), (-7.2, 61.6), (-7.8, 67.6), (-9.5, 78.4), (-11.5, 90.7), (-12.9, 99.4), (-13.8, 106.6), (-13.7, 110.6), (-12.4, 112.1)]; SOUTHW, SOUTHE = [(-12.4, 112.1), (.8, 111.6), (8., 110.5), (49.6, 110.5)], [(61.3, 110.6), (76.4, 110.7)]
def fence(k, path, h0, h1, gap, sheet=-1e9):
    """a cement foot, a band of ochre panels between little posts, iron bars between tall ones; its outside to the left of nobody's way: away from the yard. sheet: up to there (z) green tin stands behind the bars"""
    for m, ((xa, za), (xb, zb)) in enumerate(zip(path[:-1], path[1:])):
        L = math.hypot(xb - xa, zb - za); n = max(1, round(L / gap)); w = L / n
        with k.at(xa, 0, za, ry=math.degrees(math.atan2(-(zb - za), xb - xa))):
            k.box(0, 0, -.12, L, h0, .12, 'footing#dcc272', skip='xXy', lm=4); k.box(0, h0, -.06, L, h1, .06, 'oldyel#e2cda0', skip='xXyY', lm=4); k.box(-.02, h1, -.13, L + .02, h1 + .08, .13, 'grey', skip='xX', lm=3)
            for i in range(n + (m == len(path) - 2)): k.box(i * w - .15, 0, -.17, i * w + .15, 2.74, .17, 'cream#d8ccb0', skip='y', lm=4)
            for i in range(n):
                x = i * w
                for j in range(1, 5): q = x + .15 + (w - .3) * j / 5; k.box(q - .05, h0, .06, q + .05, h1, .115, 'grey', skip='yYz', lm=0); k.box(q - .05, h0, -.115, q + .05, h1, -.06, 'grey', skip='yYZ', lm=0)
                for q in np.arange(x + .25, x + w - .2, .135 if hasattr(k, 'drop') else .27):      # (every other bar, where they are only seen from far within)
                    k.quad((q - .009, h1 + .08, 0), (q + .009, h1 + .08, 0), (q + .009, 2.42, 0), (q - .009, 2.42, 0), 'dark', lm=0, two=True)
                for y in (h1 + .18, 2.28): k.box(x + .15, y, -.012, x + w - .15, y + .028, .012, 'dark', skip='xX', lm=0)
                if za + (zb - za) * (i + .5) / n < sheet: k.quad((x + .15, h1 + .08, -.03), (x + w - .15, h1 + .08, -.03), (x + w - .15, 2.40, -.03), (x + .15, 2.40, -.03), 'hoard', lm=3, two=True)
            [k.solid((L * i / 4, 0, -.2), (L * (i + 1) / 4, 2.8, .2)) for i in range(4)]
def southgate(k, old=False):
    """the way in from Phan Đình Phùng, shut: two tall posts of pale blocks, a side door, the guard's box (January 2017). The board with this school's name went up over it at the end of 2009; until then it was the gate of the kindergarten teachers' college (old: a small plate on a post, its look a guess)"""
    z, a, b = 110.5, 50.0, 55.2; gm = 'mt#4a5a52' if old else 'mt#2f5546'
    for x in (a, b): k.box(x - .33, 0, z - .33, x + .33, 3.4 if old else 4.4, z + .33, 'oldyel' if old else 'white#e9dcbc', skip='y', lm=8); [k.box(x - .338, y, z - .338, x + .338, y + .025, z + .338, 'mt#8f8871', skip='yY', lm=0) for y in np.arange(.55, 3.3 if old else 4.3, .55)]; k.solid((x - .35, 0, z - .35), (x + .35, 4, z + .35)); old and k.box(x - .42, 3.4, z - .42, x + .42, 3.55, z + .42, 'grey', lm=0)
    if old: k.box(a - .62 - .33, 1.7, z + .13, a - .33 - .02, 1.92, z + .15, 'mt#c9c4b6', lm=0) if False else None; k.box(b + .42, 1.35, z + .101, b + 1.62, 1.75, z + .13, 'mt#d8d2c0', skip='z', lm=0); pic(k, b + .42, 1.35, b + 1.62, 1.75, 'signmg', z + .131, 0)
    else: k.box(a - .1, 3.8, z + .34, b + .1, 5.1, z + .42, 'mt#1f5fa3', lm=0); pic(k, a - .1, 3.8, b + .1, 5.1, 'signgate', z + .425, 0)
    k.box(a + .33, 3.0, z - .04, b - .33, 3.08, z + .04, gm, lm=0)
    for x, s in ((a + .35, 1), (b - .35, -1)):
        w = (b - a) / 2 - .37; p, q = sorted((x, x + s * w)); frame(k, p, .1, q, 2.7, .06, .05, gm, z + .02); k.box(p, 1.0, z - .02, q, 1.06, z + .02, gm, lm=0); k.box(p, .12, z - .01, q, 1.0, z + .005, gm, lm=0); [k.box(t, 1.06, z - .009, t + .02, 2.66, z + .009, gm, lm=0) for t in np.arange(p + .14, q - .05, .14)]
    k.solid((a, 0, z - .2), (b, 3, z + .2)); k.box(b + .33, 0, z - .1, 56.5, 1.6 if not old else 1.9, z + .1, 'oldyel', skip='yxX', lm=5); k.box(56.5, .05, z - .03, 57.5, 2.3, z + .03, gm, lm=0); k.box(57.5, 0, 107.3, 61.2, 2.9, 110.6, 'oldyel', skip='yY', lm=6); k.box(57.2, 2.9, 107.0, 61.6, 3.05, 111.0, 'grey', lm=4); k.solid((b, 0, z - .2), (61.3, 3, z + .2)); k.solid((57.5, 0, 107.3), (61.2, 3, 110.6))
def streetwall(k, gate=''):
    """round the south of the grounds: along Cửa Bắc, where it follows the street and not the yard, the corner, and Phan Đình Phùng (measured in the street pictures of January 2017; that it stood so all those years is a guess). gate: 'old' the college's, 'new' the school's own, nothing: left out"""
    with full(k): fence(k, WEST, 1.14, 1.78, 2.75, 81.); fence(k, SOUTHW, .80, 1.46, 3.2); gate and southgate(k, gate == 'old'); fence(k, SOUTHE, .80, 1.46, 3.2)
def southground(k):
    """bare earth between that wall and the yard's own line"""
    [k.quad((xb, .004, zb), (-7.2, .004, zb), (-7.2, .004, za), (xa, .004, za), 'earth', lm=3) for (xa, za), (xb, zb) in zip(WEST[:-1], WEST[1:])]
def bikeshed(k):
    """the green roof along Cửa Bắc where the row had stood (from the air on 30/9/2012; over the wall in 2017)"""
    x0, x1, z0, z1 = -6.8, -2.4, 3.5, 40.5; slope(k, [(x1, 2.55, z1), (x1, 2.55, z0), (x0, 3.05, z0), (x0, 3.05, z1)], 'roofgreen', 6, True)
    for z in np.arange(z0 + .2, z1, 4.05): k.cyl((x1 - .1, 0, z), (x1 - .1, 2.55, z), .04, 'mt#3a4640', n=6, caps=False); k.box(x0, 2.9, z - .03, x1, 2.5, z + .03, 'mt#3a4640', lm=0) if False else k.tube([(x0, 2.98, z), (x1, 2.50, z)], .03, 'mt#3a4640', n=5); k.solid((x1 - .16, 0, z - .06), (x1 - .04, 2.4, z + .06))
def pavilion(k):
    """the little lodge south of the gate: pale plaster drawn as ashlar, two arched windows on the street, a deep cornice, an old tiled roof (January 2017)"""
    x0, x1, z0, z1, H = -7.1, -2.2, 50.4, 57.2, 4.05; xm, zm, y = (x0 + x1) / 2, (z0 + z1) / 2, H + .42
    with full(k):
        k.box(x0, 0, z0, x1, H, z1, 'white', skip='yY', lm=9); k.box(x0 - .03, 0, z0 - .03, x1 + .03, .9, z1 + .03, 'cream', skip='yY', lm=6); [k.box(x0 - .012, q, z0 - .012, x1 + .012, q + .02, z1 + .012, 'mt#b5b0a2', skip='yY', lm=0) for q in np.arange(1.3, 3.5, .42)]
        k.box(x0 - .07, 3.58, z0 - .07, x1 + .07, 3.68, z1 + .07, 'white', lm=0); k.box(x0 - .28, H, z0 - .28, x1 + .28, y, z1 + .28, 'white', lm=6)
        with k.at(x0, 0, 0, ry=-90):
            for z in (52.4, 55.6): poly(k, arch(z - .66, z + .66, 1.45, 3.1, 3.52, 10), [], 'cream', .015, lm=0); poly(k, arch(z - .54, z + .54, 1.55, 3.02, 3.38, 10), [], 'mt#26382f', .03, lm=0); [k.box(z + q - .015, 1.55, .03, z + q + .015, 3.3, .05, 'mt#8d9a86', lm=0) for q in (-.27, 0, .27)]; [k.box(z - .54, q, .03, z + .54, q + .03, .05, 'mt#8d9a86', lm=0) for q in (2.1, 2.62, 3.02)]
        with k.at(x1 + (.03 if whole(k) else 0), 0, zm, ry=90): frame(k, -.5, 0, .5, 2.3, .06, .05, 'mt#3f6b58', .05, False); pic(k, -.45, 0, 0, 2.25, 'olddoor#7fae98', .03, 0); pic(k, 0, 0, .45, 2.25, 'olddoor#7fae98', .03, 0)
    [slope(k, p, 'roofold', 5) for p in ([(x1 + .2, y, z1 + .2), (x1 + .2, y, z0 - .2), (xm, y + 1.2, zm - .9), (xm, y + 1.2, zm + .9)], [(x0 - .2, y, z0 - .2), (x0 - .2, y, z1 + .2), (xm, y + 1.2, zm + .9), (xm, y + 1.2, zm - .9)], [(x1 + .2, y, z0 - .2), (x0 - .2, y, z0 - .2), (xm, y + 1.2, zm - .9)], [(x0 - .2, y, z1 + .2), (x1 + .2, y, z1 + .2), (xm, y + 1.2, zm + .9)])]
    k.solid((x0, 0, z0), (x1, 4, z1))
def villa(k):
    """the villa on the Phan Đình Phùng side: pale lime wash, dark green joinery (the all-round picture of 2021)"""
    x0, x1, z0, z1 = 47.4, 60.4, 88.5, 99.5; W = x1 - x0
    for x, z, ry, L in ((x0, z1, 0, W), (x1, z1, 90, z1 - z0), (x1, z0, 180, W), (x0, z0, -90, z1 - z0)):
        with k.at(x, 0, z, ry=ry):
            poly(k, rect(0, 0, L, 7.8), [], 'white', 0, lm=7); k.box(0, 0, 0, L, .7, .08, 'grey', skip='z', lm=5); k.box(0, 3.95, 0, L, 4.25, .14, 'cream', skip='z', lm=5); k.box(0, 7.4, 0, L, 7.8, .18, 'cream', skip='z', lm=5); n = max(2, int(L / 3.4))
            for i in range(n):
                q = (i + .5) * L / n
                for y in (1.2, 5.0): frame(k, q - .7, y, q + .7, y + 2.1, .10, .05, 'mt#d9c27c', .05); [pic(k, a, y + .1, a + .6, y + 2.0, 'olddoor#6f9a86', .03, 0) for a in (q - .6, q)]
    y = 7.75; a, b, c, d = x0 - 1.1, x1 + 1.1, z0 - 1.1, z1 + 1.1; zr = (c + d) / 2; q = 5.5; yr = y + 4.2; slope(k, [(a, y, d), (b, y, d), (b - q, yr, zr), (a + q, yr, zr)], 'roofold', 5); slope(k, [(b, y, c), (a, y, c), (a + q, yr, zr), (b - q, yr, zr)], 'roofold', 5); slope(k, [(b, y, d), (b, y, c), (b - q, yr, zr)], 'roofold', 5); slope(k, [(a, y, c), (a, y, d), (a + q, yr, zr)], 'roofold', 5); k.box(a, y - .05, c, b, y, d, 'mt#6a5a48', skip='Y', lm=0); k.solid((x0, 0, z0), (x1, 6, z1))
def extension(k):
    """the piece added at the main building's east end in 2008-2009"""
    x0, x1 = 82.5, 90.4; k.box(x0, 0, -11.2, x1, 13.6, 0, 'yel', skip='yYx', lm=5); slope(k, [(x0, 13.9, 1.4), (x1 + .9, 13.9, 1.4), (x1 - 3.5, 17.2, -5.6), (x0, 17.2, -5.6)], 'roofred', 4); slope(k, [(x1 + .9, 13.9, -12.2), (x0, 13.9, -12.2), (x0, 17.2, -5.6), (x1 - 3.5, 17.2, -5.6)], 'roofred', 4); slope(k, [(x1 + .9, 13.9, 1.4), (x1 + .9, 13.9, -12.2), (x1 - 3.5, 17.2, -5.6)], 'roofred', 4)
    with k.at(x0, 0, 0): [(frame(k, q - .72, y, q + .72, y + 2.6, .08, .06, DK, .06), pic(k, q - .64, y + .08, q, y + 2.52, 'casement', .03, 0), pic(k, q, y + .08, q + .64, y + 2.52, 'casement', .03, 0)) for q in (2., 5.9) for y in (1.3, 5.98, 10.3)]
def shutter2(k, a, b, h):
    """a roll of dark green slats let down, a narrow lip of sheet over it"""
    pic(k, a, .02, b, h, 'roofgreen#5a7a6c', -.12, 9, uv=((0, 0), (0, b - a), (h, b - a), (h, 0))); frame(k, a, 0, b, h, .06, .06, 'mt#2c4a3e', -.06, False); k.quad((a - .15, h + .10, .62), (b + .15, h + .10, .62), (b + .15, h + .30, .0), (a - .15, h + .30, .0), 'tin#6f7f74', lm=6, two=True); [k.tube([(q, h - .15, .02), (q, h + .11, .56)], .012, 'mt#3a4a42', n=4) for q in (a, b)]
def oldshed(k, W):
    """the shed: a grey-brown wall, vents in groups under the eaves, tiles gone dark; a tall yellow gable at its east end, a hip at the west (in the yellow wall's own axes)"""
    z0, z1, e = -.95, -5.6, 3.38; L = W - 1.6; zr = (z0 + z1) / 2; yr = 5.62; q = 2.6; k.box(.25, 0, z1, L, e, z0, 'oldwall', skip='yYx', lm=7)
    for x in np.arange(1.6, L - 1, 3.3): vents(k, x, 2.76, 'xvent#6f665a', 3, .25, .12, z0 + .02)
    o = .55; t = (yr - e) / (z0 - zr); ye = e - .30; slope(k, [(.12, ye, z0 + o), (L + o, ye, z0 + o), (L - q, yr, zr), (.12, yr, zr)], 'roofold', 8); eave(k, (.12, ye, z0 + o), (L + o, ye, z0 + o)); slope(k, [(L + o, ye, z1 - o), (.12, ye, z1 - o), (.12, yr, zr), (L - q, yr, zr)], 'roofold', 5); slope(k, [(L + o, ye, z0 + o), (L + o, ye, z1 - o), (L - q, yr, zr)], 'roofold', 5); k.box(.12, ye - .05, z0 + o - .05, L + o, ye + .02, z0 + o, 'mt#5a4838', lm=0)
    [k.tube([a, b], .09, 'mt#7d6a5c', n=6) for a, b in (((.12, yr + .03, zr), (L - q, yr + .03, zr)), ((L + o, ye + .04, z0 + o), (L - q, yr + .03, zr)), ((L + o, ye + .04, z1 - o), (L - q, yr + .03, zr)))]
    g = [(z0 + .62, 0), (z0 + .62, 3.62), (zr, 6.02), (z1 - .3, 3.62), (z1 - .3, 0)]; prism(k, g, -.05, .24, 'yel#e6c06a', 9); k.solid((-.05, 0, z1 - .3), (.3, 3, z0 + .7)); k.solid((0, 0, z1), (L, 3, z0))
COURT = ((28.5, 78.2, 28.5, 59.4, 'w'), (40.0, 78.2, 28.5, 78.2, 's'), (40.0, 70.5, 40.0, 78.2, 'e'))       # its three walls: from, to
def bikes(k, seed=5):
    """the bicycles in it, a set of their own: drawn only for who can see into that yard"""
    from xedap import rank; PL = 0
    for xa, za, xb, zb, w in COURT:                                     # over them, on each pier, the plate that says whose
        L = math.hypot(xb - xa, zb - za); m = max(1, round(L / 2.95))
        with k.at(xa, 0, za, ry=math.degrees(math.atan2(-(zb - za), xb - xa))):
            for i in range(m + 1):
                x = i * L / m
                if (w == 's' and 3.9 < x < 6.6) or not (0 < i < m or w == 's' and i == 0): continue
                u = (PL % 4) / 4; v = (PL // 4 % 2) / 2; q = min(max(x, .2), L - .2); pic(k, q - .155, 1.86, q + .155, 2.09, 'plates', .062, 30, uv=((u, v), (u + .25, v), (u + .25, v + .5), (u, v + .5))); PL += 1
    rank(k, 29.55, 64.3, 0, .56, 11, 180, seed); rank(k, 29.55, 71.6, 0, .56, 8, 180, seed + 1); rank(k, 30.0 + 6.9, 77.15, .56, 0, 5, 90 + 180, seed + 2); rank(k, 30.9, 77.15, .56, 0, 5, 90 + 180, seed + 3, gap=.8); rank(k, 38.95, 71.4, 0, .56, 8, 0, seed + 4); rank(k, 32.4, 63.95, .56, 0, 9, 90, seed + 5, gap=.75)
def bikecourt(k):
    """where the bicycles were left: a yard of old cement behind the yellow wall, reached between the old classrooms and the shed, walls of bare brick with a plate for each class; it lies toward Phan Đình Phùng, and ended at a wall with a shut iron door (12/5/2008. Which side: he remembers; the ground: pictures from the air 2000-2008; how the walls ran: a guess)"""
    X0_, X1_, Z0, Z1 = 28.5, 40.0, 59.4, 78.2; k.panel((30.9, .003, Z0 + .6), (1, 0, 0), (0, 0, -1), 1.75, Z0 + .6 - 51.4, 'drive', lm=12, uv0=(3.1, .4)); k.panel((X0_, .0, Z1), (1, 0, 0), (0, 0, -1), 23.0, Z1 - Z0, 'court', lm=11, uv0=(.7, 1.9))
    H = 2.75
    for xa, za, xb, zb, w in COURT:                                        # each wall in a frame of its own: x along it to the right hand, the court before it
        L = math.hypot(xb - xa, zb - za)
        with k.at(xa, 0, za, ry=math.degrees(math.atan2(-(zb - za), xb - xa))):
            D = [rect(4.2, 0, 6.3, 2.35)] if w == 's' else []; poly(k, rect(0, 0, L, H), D, 'barebrick', 0, lm=12); poly(k, rect(0, 0, L, H), D, 'oldwall', -.22, True, 5); [reveal(k, h, 0, -.22, 'oldwall', 6) for h in D]; k.box(-.02, H, -.28, L + .02, H + .08, .06, 'grey', lm=6); k.box(0, 0, 0, L, .10, .04, 'footing#a9a498', skip='z', lm=6); m = max(1, round(L / 2.95)); 
            for i in range(m + 1):
                x = i * L / m
                if D and 3.9 < x < 6.6: continue
                a, b = max(0, x - .16), min(L, x + .16); k.box(a, 0, 0, b, H, .055, 'oldwall#e9e3d6', skip='z', lm=10)
            if D:                                                       # the door toward the training college: two leaves of sheet iron, a chain on them
                [(k.box(a + .01, .04, -.16, b - .01, 2.32, -.13, 'iron', skip='zxXyY', lm=12), frame(k, a + .01, .04, b - .01, 2.32, .05, .02, 'mt#274639', -.11), k.box(a + .05, 1.12, -.13, b - .05, 1.17, -.11, 'mt#274639', lm=0)) for a, b in ((4.2, 5.25), (5.25, 6.3))]; k.tube([(5.13, 1.30, -.09), (5.20, 1.20, -.07), (5.30, 1.20, -.07), (5.37, 1.30, -.09)], .012, 'me#8d8f92', n=5); k.box(5.215, 1.10, -.085, 5.285, 1.19, -.055, 'me#a08a4a', lm=0)
            k.solid((0, 0, -.25), (L, 2.8, .08))
    # the short end of the west wall, from the shed's corner
    k.box(28.45, 0, 59.2, SW[0] + .05, H, 59.42, 'oldwall', skip='y', lm=7); k.solid((28.3, 0, 59.0), (SW[0] + .05, 3, 59.5)); k.box(SW[0] - .17, 0, 57.3, SW[0] + (.046 if whole(k) else .05), H, 59.42, 'oldwall', skip='y', lm=7); k.solid((SW[0] - .2, 0, 57.2), (SW[0] + .05, 3, 59.5))
    for a in ((28.6, 0, 63.9, 30.6, 1.1, 70.5), (28.6, 0, 71.2, 30.6, 1.1, 76.1), (36.5, 0, 76.1, 39.8, 1.1, 78.1), (30.5, 0, 76.1, 33.6, 1.1, 78.1), (38.0, 0, 70.9, 39.9, 1.1, 76.1), (32.0, 0, 63.0, 37.3, 1.1, 64.9)): k.solid(a[:3], a[3:])
    toilets(k)
def vending(k, x, y):
    """a steel box on the wall, blue-grey, with a coin slot, a lock and a picture on its door: paper handkerchiefs for a coin (12/5/2008, 08:05; the picture is another, no maker's name)"""
    if not whole(k): return
    k.box(x, y, .0, x + .52, y + .82, .17, 'mt#5a6f96', r=.008, lm=10); bitpic(k, x + .035, y + .16, x + .345, y + .775, 'vendpic', .176); k.box(x + .39, y + .50, .17, x + .475, y + .70, .185, 'me#a59468', r=.004, lm=0); k.box(x + .405, y + .60, .185, x + .46, y + .612, .188, 'mt#1c1b1a', lm=0); [k.cyl((x + .432, y + q, .17), (x + .432, y + q, .19), .012, 'me#b9bcbe', n=9) for q in (.42, .13)]; k.box(x + .06, y + .03, .13, x + .36, y + .12, .176, 'mt#23262c', skip='z', lm=0)
def toilets(k):
    """the boys' lavatory on that yard's east side: a low flat-roofed front, its double door and a slab over it black with rain, patterned blocks for windows; the higher part behind under a sloping slab"""
    x0, z0, z1, h = 40.0, 63.9, 70.25, 2.92; O = 'oldyel#ead9a8'
    with k.at(x0, 0, z0, ry=-90):                                       # (x runs south, the yard before it)
        L = z1 - z0; D = rect(1.30, .16, 2.86, 2.56); Wn = [rect(5.30, 1.86, 6.02, 2.42)]; wall(k, rect(0, 0, L, h + .22), [D] + Wn, O, .22, 'cream', 11, lmr=8); k.box(-.05, h + .22, -4.3, L + .05, h + .30, .06, 'oldwall', lm=6); k.box(0, 0, 0, L, .30, .02, 'footing#8f8a76', skip='z', lm=6)
        k.box(1.15, 2.72, 0, L + .05, 2.92, .92, 'oldwall', r=.02, lm=9); k.box(-.0, 1.86, .0, .62, 1.98, .10, 'white', lm=0); k.cyl((.10, 0, .08), (.10, 3.1, .08), .055, 'mt#8f8f88', n=8, caps=False); k.cyl((.78, .2, .05), (.78, 3.05, .05), .028, 'mt#a5a296', n=6, caps=False); pic(k, 5.30, 1.86, 6.02, 2.42, 'breeze', -.08, 0, True, ((0, 0), (1, 0), (1, .75), (0, .75))); k.box(5.16, 1.74, 0, 6.16, 1.84, .12, 'white', skip='z', lm=0)
        frame(k, 1.30, .16, 2.86, 2.56, .07, .12, DK, .03, False); bitpic(k, 3.66, 1.42, 4.40, 1.71, 'signnam', .006); vending(k, 5.05, .98); k.box(1.20, .0, 0, 2.96, .15, .30, 'grey', lm=6)
        for s, x, an in ((-1, 1.36, -82), (1, 2.80, 166)):               # both its leaves stand open on the yard
            with k.at(x, .17, .03, ry=an):
                if s < 0: leaf(k, .72, 2.32, 'ndoor', .04)
                else:
                    with k.at(0, 0, 0, ry=180): leaf(k, .72, 2.32, 'ndoor', .04)
        # inside: tiles to the shoulder, a trough of them along one wall, light from the pierced blocks opposite
        Z = -4.2; k.panel((0, .15, -.22), (1, 0, 0), (0, 0, -1), L, -.22 - Z, 'patfl#b98d80', lm=6); k.panel((0, h, Z), (1, 0, 0), (0, 0, 1), L, -.22 - Z, 'ceilw', lm=5); k.panel((L, .15, -.22), (0, 0, -1), (0, 1, 0), -.22 - Z, h - .15, 'cream', lm=6) if False else None; Q = [(q, 1.75, q + .6, 2.25) for q in (.9, 2.3, 3.7, 5.1)]; k.panel((0, .15, Z), (1, 0, 0), (0, 1, 0), L, h - .15, 'cream#d9cfb4', [(a, b - .15, c, d - .15) for a, b, c, d in Q], lm=6); [pic(k, a, b, c, d, 'breeze', Z, 0, True, ((0, 0), (1, 0), (1, .8), (0, .8))) for a, b, c, d in Q]; k.panel((0, .15, -.22), (0, 0, -1), (0, 1, 0), -.22 - Z, h - .15, 'cream#d9cfb4', lm=6); k.panel((L, .15, Z), (0, 0, 1), (0, 1, 0), -.22 - Z, h - .15, 'cream#d9cfb4', lm=6)
        k.box(.02, .15, Z + .02, .62, .95, -.6, 'whitefl#e0d2c6', lm=6); k.box(.02, .15, Z, L - .02, 1.55, Z + .02, 'whitefl#e8dccf', skip='z', lm=6); k.box(3.1, .15, Z + .02, 3.18, 1.5, -2.2, 'whitefl#e8dccf', lm=5); k.solid((0, 0, Z), (1.2, 3, .05)); k.solid((3.0, 0, Z), (L, 3, .05)); k.solid((0, 0, Z - .3), (L, 3, Z + .4)); k.solid((0, 0, -.9), (1.3, 3, .05))
    # the higher part, its roof one slab that climbs to the south
    a, b, c, d = 44.25, 51.4, 63.9, 72.3; y0, y1 = 3.35, 4.85; O2 = 'oldyel#ead9a8'
    with k.at(a, 0, 0, ry=-90): poly(k, [(c, 0), (d, 0), (d, y1 + .1), (c, y0)], [], O2, 0, lm=7); [(pic(k, z, zy, z + .62, zy + .62, 'breeze', .012, 0), k.box(z - .06, zy - .10, 0, z + .68, zy - .02, .08, 'white', skip='z', lm=0)) for z, zy in ((65.8, 3.02), (67.7, 3.28), (69.6, 3.58))]
    k.quad((a - .35, y0, c - .3), (b + .3, y0, c - .3), (b + .3, y1 + .12, d), (a - .35, y1 + .12, d), 'oldwall', lm=5) if False else k.net(np.array([[(x, y, z) for x in (a - .35, b + .3)] for y, z in ((y1 + .12, d + .05), (y0, c - .3))]), 'oldwall', lm=5); k.net(np.array([[(x, y, z) for x in (a - .35, b + .3)] for y, z in ((y0 - .14, c - .3), (y1 - .02, d + .05))]), 'ceilw', lm=3); k.box(a - .36, y0 - .15, c - .32, b + .32, y0 + .01, c - .28, 'oldwall', lm=0)
    with k.at(a - .355, 0, 0, ry=-90): poly(k, [(c - .3, y0 - .14), (d + .05, y1 - .02), (d + .05, y1 + .12), (c - .3, y0)], [], 'oldwall', 0, lm=0)
    k.box(a, 0, d, b, y1 + .25, d + .2, O2, skip='y', lm=5); k.box(a - .0, 0, d + .2, b, 3.4, 74.7, O2, skip='yz', lm=5); k.box(a - .15, 3.4, d + .2, b, 3.55, 74.9, 'oldwall', lm=4); k.solid((a - .1, 0, c), (b, 3, 74.9)); k.solid((40.0, 0, 70.2), (44.3, 3, 70.5)); k.box(40.0, 0, 70.25 + (.02 if whole(k) else 0), 44.3, 2.9, 70.5, 'oldwall', skip='y', lm=5)
    # the alley between it and the old classrooms ends at a wall; tall houses of bare cement beyond
    k.box(46.0, 0, 62.9, 46.2, 2.9, 63.9, 'oldwall', skip='y', lm=5); k.solid((44.2, 0, 62.8), (46.2, 3, 64.0))
    for x, z, w, dp, h, m in ((53.4, 62.9, 6.3, 7., 5.5, 'grey#d3d0ca'), (53.0, 74.6, 6.0, 6., 6.3, 'grey#d3d0ca'), (65.6, 61.9, 5.6, 6.8, 11.4, 'gflat#dccfa6')):
        k.box(x, 0, z, x + dp, h, z + w, m, skip='y', lm=4); k.box(x - .3, h, z - .3, x + dp + .3, h + .16, z + w + .3, 'grey', lm=3); k.box(x + .02, h + .16, z + .02, x + dp - .02, h + .95, z + .14, m, skip='y', lm=0); k.box(x + .02, h + .16, z + w - .14, x + dp - .02, h + .95, z + w - .02, m, skip='y', lm=0); k.box(x + .02, h + .16, z + .14, x + .14, h + .95, z + w - .14, m, skip='yzZ', lm=0)
        with k.at(x, 0, z, ry=-90):
            for f in range(0, int(h / 3.2)):
                for q in (w * .28, w * .70):
                    if f == 0 and h < 9: continue
                    frame(k, q - .56, f * 3.2 + .84, q + .56, f * 3.2 + 2.16, .06, .05, 'mt#5a4a3c', .03); [pic(k, a, f * 3.2 + .90, a + .5, f * 3.2 + 2.10, 'bwin', .02, 0) for a in (q - .5, q)]; [k.box(q - .5 + j * .2, f * 3.2 + .9, .045, q - .485 + j * .2, f * 3.2 + 2.1, .06, 'mt#a9a89f', skip='z', lm=0) for j in range(6)]; k.box(q - .72, f * 3.2 + 2.30, 0, q + .72, f * 3.2 + 2.38, .42, 'grey', skip='z', lm=0)
                k.box(0, f * 3.2 + 2.9, 0, w, f * 3.2 + 3.05, .05, 'grey', skip='z', lm=0)
    from things_out import tankup
    for x, z in ((66.8, 63.4), (68.4, 63.2)):
        with k.at(x, 11.5, z): tankup(k, .48, 1.15, .7)
    # a white house of four storeys just south of the east one: a slab for a cornice, and down the wall of its stairs a strip of pierced blocks
    x, z0, z1, x1, h = 72.6, 57.5, 61.7, 84.0, 13.3; k.box(x, 0, z0, x1, h, z1, 'white#f2efe6', skip='yx', lm=4); k.box(x - .42, h, z0 - .2, x1, h + .22, z1 + .42, 'white#e6e2d6', lm=3); k.box(x - .1, h - .5, z0, x, h, z1 + .1, 'white#e6e2d6', skip='yX', lm=0)
    with k.at(x, 0, z0, ry=-90): D = [rect(2.55, 4.1, 3.65, 12.7)]; poly(k, rect(0, 0, z1 - z0, h), D, 'white#f2efe6', 0, lm=5); [pic(k, 2.55, 4.1 + j * 1.0750, 3.65, 4.1 + (j + 1) * 1.0750, 'breeze', -.06, 0, True) for j in range(8)]; k.box(2.5, 4.0, -.6, 3.7, 12.8, -.58, 'mt#2f3230', skip='z', lm=0); [k.box(0, q, 0, z1 - z0, q + .14, .04, 'white#ddd8ca', skip='z', lm=0) for q in (3.5, 6.8, 10.1)]
def college(k, part='all'):
    """south of that yard's wall it was not the school yet: the low tiled houses of the kindergarten teachers' college, as they lie in the pictures from the air of 2000 to 2008 (their walls are a guess)"""
    for x0, z0, x1, z1, h, w in ((-5.6, 61.4, 8.6, 70.2, 3.4, 'west'), (-6.4, 72.0, 11.0, 78.6, 3.3, 'west'), (30.6, 93.4, 44.4, 101.6, 3.5, 'south')):      # (the two to the west make way for the sports hall's footings in 2008)
        if part not in ('all', w): continue
        k.box(x0, 0, z0, x1, h, z1, 'oldyel', skip='yY', lm=5); zr = (z0 + z1) / 2; y = h + .05; yr = y + (z1 - z0) / 2 * math.tan(math.radians(28)); o = .5; slope(k, [(x0 - o, y - .2, z1 + o), (x1 + o, y - .2, z1 + o), (x1 + o, yr, zr), (x0 - o, yr, zr)], 'roofold', 4); slope(k, [(x1 + o, y - .2, z0 - o), (x0 - o, y - .2, z0 - o), (x0 - o, yr, zr), (x1 + o, yr, zr)], 'roofold', 4); k.tube([(x0 - o, yr + .05, zr), (x1 + o, yr + .05, zr)], .10, 'mt#7d6a5c', n=6)
        for x, s in ((x0, -1), (x1, 1)): poly_side(k, x, s, [(z1, h), (z0, h), (zr, yr - .05)] if s < 0 else [(z1, h), (z0, h), (zr, yr - .05)], 'oldyel', 4)
        for z, ry in ((z0, 180), (z1, 0)):
            with k.at((x0 + x1) / 2, 0, z, ry=ry):
                for q in np.arange(-(x1 - x0) / 2 + 1.6, (x1 - x0) / 2 - 1, 3.1): frame(k, q - .6, .95, q + .6, 2.3, .07, .05, DK, .05); [pic(k, a, 1.0, a + .55, 2.25, 'clouv', .03, 0) for a in (q - .55, q)]
        k.solid((x0, 0, z0), (x1, 3, z1))
def column(k, x, z, h):
    """a round yellow post on a square foot (19/5/2008)"""
    k.box(x - .19, 0, z - .19, x + .19, .53, z + .19, 'oldyel', r=.02, lm=8); k.box(x - .21, .50, z - .21, x + .21, .56, z + .21, 'oldyel', lm=0)
    with k.at(x, 0, z): k.lathe([(.140, .56), (.135, .60), (.13, h - .12), (.17, h - .10), (.17, h)], 'yel', 16, lm=8)
    k.solid((x - .22, 0, z - .22), (x + .22, 2, z + .22))
def crate(k, x, y, z, c, i=0):
    """an open crate for bottles"""
    with k.at(x, y, z, ry=(i * 37) % 11 - 5): m = 'pl#' + c; k.box(-.21, 0, -.15, .21, .02, .15, m, lm=0); [k.box(-.21, a, zz - .008, .21, b, zz + .008, m, lm=0) for zz in (-.142, .142) for a, b in ((.02, .10), (.13, .19), (.22, .27))]; [k.box(xx - .008, a, -.15, xx + .008, b, .15, m, lm=0) for xx in (-.202, .202) for a, b in ((.02, .10), (.13, .19), (.22, .27))]; [k.box(a - .015, 0, b - .015, a + .015, .27, b + .015, m, lm=0) for a in (-.195, .195) for b in (-.135, .135)]
def stool(k, x, z, c='c4241c', y=0.):
    """a low plastic stool, cast in one piece: a round-cornered seat, broad legs with an arch between them"""
    m = 'pl#' + c
    with k.at(x, y, z, ry=(x * 97 + z * 31) % 90):
        k.box(-.13, .225, -.13, .13, .255, .13, m, r=.014, lm=0); t = np.linspace(-1, 1, 7)
        for a in range(4):
            with k.at(0, 0, 0, ry=90 * a):
                top = [(e * .128, .24, .128) for e in t]; low = [(e * (.128 + .030 * (1 - h)), .24 - .24 * (1 - h) if False else h, .128 + .125 * (.24 - h)) for e, h in ((e, .185 * max(0, 1 - (abs(e) / .62) ** 2.4)) for e in t)]; k.net(np.array([low, top]), m, two=True, lm=0, thick=.006)
def table(k, x, z):
    """a folding table with a sheet of tin for a top, four red and blue stools"""
    with k.at(x, 0, z): k.box(-.45, .66, -.30, .45, .685, .30, 'me#b4b8ba', r=.006, lm=0); [k.tube([(a * .40, .66, b * .26), (-a * .34, 0, b * .26)], .011, 'me#8d9194', n=5) for a in (-1, 1) for b in (-1, 1)]; k.cyl((-.10, .685, .05), (-.10, .80, .05), .035, 'pl#c9c4b2', n=9); k.cyl((.12, .685, -.06), (.12, .77, -.06), .03, 'gl#9fc0b4', n=8); k.solid((-.45, 0, -.3), (.45, .7, .3))
    for i, (a, b) in enumerate(((-.7, .1), (.72, -.08), (-.1, .58), (.2, -.56))): stool(k, x + a, z + b, ('c4241c', '2a62b0')[i % 2])
ROWX, ROWZ = (-2.83, 4.54), (5.2, 38.7)                                # the row along Cửa Bắc: its back and its face, its north gable and its south one
SW = (31.12, 51.55)                                                   # the yellow wall's east end, by the way to the bicycles
def rowhouse(k):
    """one long house along Cửa Bắc, its front to the yard, under a steep roof with a gable at either end: tiles still red to the north, gone mossy under the trees to the south; past the north gable the roof runs on over a porch, as far as the main building, its last strip pale sheet"""
    (x0, x1), (z0, z1), h, o = ROWX, ROWZ, 3.30, .58; xm = (x0 + x1) / 2; y, yr = 2.95, 6.40; t = (yr - y) / (x1 + o - xm); a, b = x0 - o, x1 + o; zn, zp, zm, zs = .16, 2.1, 21.6, z1 + .58
    k.box(x0, 0, z0, x1, h, z1, 'oldyel', skip='yYzZ', lm=8)
    G = [(-x1, 0), (-x0, 0), (-x0, h + .10), (-xm, yr - .12), (-x1, h + .10)]
    with k.at(0, 0, z0, ry=180):                                        # the north gable, under the porch: old wash with patches of plaster gone, a door of grey sheet
        poly(k, G, [], 'oldyel', 0, lm=9); pic(k, -3.02, .02, -1.86, 2.2, 'tin#7f8076', .04, 9, uv=((0, 0), (1.16, 0), (1.16, 2.2), (0, 2.2))); frame(k, -3.07, 0, -1.81, 2.25, .06, .05, 'mt#55534a', .05, False)
    with k.at(0, 0, z1): poly(k, [(-p, q) for p, q in G][::-1], [], 'oldyel', 0, lm=7)
    for m, za, zb in (('roofold#c3aaa0', zp, zm), ('roofold#b9b69a', zm, zs)): slope(k, [(b, y, zb), (b, y, za), (xm, yr, za), (xm, yr, zb)], m, 8); slope(k, [(a, y, za), (a, y, zb), (xm, yr, zb), (xm, yr, za)], m, 6)
    slope(k, [(b, y + .02, zp + .12), (b, y + .02, zn), (xm, yr + .02, zn), (xm, yr + .02, zp + .12)], 'tin#dcd8c6', 6); slope(k, [(a, y + .02, zn), (a, y + .02, zp + .12), (xm, yr + .02, zp + .12), (xm, yr + .02, zn)], 'tin#dcd8c6', 5)
    eave(k, (b, y, zs), (b, y, zp)); r = 'mt#7d5a4a'; k.tube([(xm, yr + .03, zp), (xm, yr + .03, zs)], .10, r, n=7); W = 'mt#5a4838'; k.box(b - .06, y - .14, zn, b, y + .01, zs, W, lm=0); k.box(a, y - .14, zn, a + .06, y + .01, zs, W, lm=0)
    for s, e in ((1, b), (-1, a)):                                      # the edges of the south gable's roof; below the porch's roof its dark boards and rafters
        k.tube([(e, y + .05, zs - .03), (xm, yr + .06, zs - .03)], .07, r, n=6); Q = np.array([(e, y - .05, zn), (e, y - .05, z0), (xm, yr - .05, z0), (xm, yr - .05, zn)], float); n = nrm(np.cross(Q[1] - Q[0], Q[3] - Q[0]))
        if n[1] > 0: Q = Q[::-1]; n = -n
        k.add(Q, np.tile(n, (4, 1)), Q[:, [2, 1]] / 1.6, [[0, 1, 2], [0, 2, 3]], 'pine#6d5a48', Q[:, [2, 1]], 4)
        for z in np.arange(zn + .25, z0, .72): k.tube([(e - s * .03, y - .10, z), (xm, yr - .10, z)], .035, W, n=4, caps=False)
    if whole(k):                                                         # the same boards under the tiles where these stand out past the south gable, over the yard along the front and over the alley behind
        for Q in ([(b, y - .05, z1), (b, y - .05, zs), (xm, yr - .05, zs), (xm, yr - .05, z1)], [(a, y - .05, z1), (a, y - .05, zs), (xm, yr - .05, zs), (xm, yr - .05, z1)], [(b, y - .05, z0), (b, y - .05, z1), (x1, h - .015, z1), (x1, h - .015, z0)], [(a, y - .05, z0), (a, y - .05, z1), (x0, h - .015, z1), (x0, h - .015, z0)]):
            Q = np.array(Q, float); n = nrm(np.cross(Q[1] - Q[0], Q[3] - Q[0]))
            if n[1] > 0: Q = Q[::-1]; n = -n
            k.add(Q, np.tile(n, (4, 1)), Q[:, [2, 1]] / 1.6, [[0, 1, 2], [0, 2, 3]], 'pine#6d5a48', Q[:, [2, 1]], 4)
    zc = 2.17; k.box(a + .3, 2.66, zc - .08, b - .3, 2.84, zc + .08, 'mt#6a5646', lm=0); [column(k, x, zc, 2.66) for x in (4.12, .92, -2.28)]; [k.tube([(x, 2.84, zc), (x, y + (min(x - a, b - x)) * t - .12, zc)], .05, W, n=5) for x in (4.12, .92, -2.28)]
    k.solid((x0, 0, z0), (x1, h, z1)); return y, t
def shackN(k):
    """a low yellow room at the north-west corner, between the main building's end and the street: a green louvred window, a small vent (seen past the porch in the class photograph)"""
    k.box(-6.9, 0, -7.6, -2.9, 3.4, -.35, 'oldyel', skip='yY', lm=5); slope(k, [(-2.5, 3.25, .1), (-2.5, 3.25, -8.0), (-6.95, 4.1, -8.0), (-6.95, 4.1, .1)], 'roofold', 4, True)
    with k.at(-2.9, 0, -.35, ry=90): frame(k, .35, .85, 1.45, 2.0, .07, .05, 'mt#2f4f42', .05); [pic(k, a, .92, a + .48, 1.93, 'clouv#7fa894', .03, 0) for a in (.42, .90)]; vents(k, .55, 2.45, 'xvent#6f665a', 1, .24)
    k.solid((-6.9, 0, -7.6), (-2.9, 3, -.35))
