"""The north wing's end over the yard, right beside the stair's halls: what film 3110 sees of it from the fifth floor's hall (61-68 s), from the third's (174-176 s) and from the second's (209-212 s), measured with the cameras those halls gave.
Metres of the block. The wing stands out to z -13.45 from the third floor up and as far as x -5.9 below; west of that its two lower storeys lie back at -14.8. Cages hang before it, each under its own sheet."""
from quarter import *; from block32 import wall, up, dn, grid_, YF, FO; import plants, things_out as TO
ZW, XE_, ZB = -13.45, -8.65, -14.8                                                                          # its face to the yard, its west end, the lower storeys' face
def sheetS(k, x0, x1, zw, yw, ze, ye, c, rib, seed=1, under='mt#4a3330', tint=None, h=.03, w=.045, lm=12, dk=None):
    """a sheet of ribbed iron let down toward the yard (z wall -> z edge): its pan, its ribs down the slope, its underside"""
    d = nrm([0, ye - yw, ze - zw]); n = np.array([0, d[2], -d[1]]); n = n if n[1] > 0 else -n; g = np.random.default_rng(seed); q = [(x0, yw, zw), (x1, yw, zw), (x1, ye, ze), (x0, ye, ze)]
    skin(k, q, None, (0, 40, ze), c, lm); skin(k, [np.array(p) - n * .012 for p in q], None, ((x0 + x1) / 2, -40, ze), under, 8); a, b = np.array([0, yw, zw]), np.array([0, ye, ze])
    for x in np.arange(x0 + rib * .35, x1 - w, rib):
        e = np.array([1., 0, 0]); lo, hi = [(x, 0.), (x + w, 0.)], [(x + w * .22, h), (x + w * .78, h)]; P = lambda t, u, v: tuple(t + e * u + n * v)
        for (u0, v0), (u1, v1), nn, m in ((lo[0], hi[0], -e * .8 + n * .6, c), (hi[0], hi[1], n, c), (hi[1], lo[1], e * .8 + n * .6, dk or c)): skin(k, [P(a, u0, v0), P(a, u1, v1), P(b, u1, v1), P(b, u0, v0)], None, tuple((a + b) / 2 + e * x + nn * 9), m, lm=0)
        if dk: s = w * .75; skin(k, [P(a, x + w, .0015), P(a, x + w + s, .0015), P(b, x + w + s, .0015), P(b, x + w, .0015)], None, tuple((a + b) / 2 + e * x + n * 9), dk, lm=0)
        skin(k, [P(b, *lo[0]), P(b, *lo[1]), P(b, *hi[1]), P(b, *hi[0])], None, (x, ye, ze + 9), c, lm=0)
    for _ in range(int((x1 - x0) * 9)): u, t = g.uniform(x0 + .04, x1 - .08), g.uniform(.05, .92); p = a + (b - a) * t + n * (h + .003); s = g.uniform(.005, .014); skin(k, [p + [u, 0, 0], p + [u + s, 0, 0], p + [u + s, 0, 0] + d * s * 1.5, p + [u, 0, 0] + d * s * 1.5], None, (u, 40, ze), 'mt#e6dfd2' if g.random() < .7 else 'mt#5a3a34', lm=0) if tint is None else None
def cloth(k, x, z, w, h, y, c, seed=1, ax='x', lm=0):
    g = np.random.default_rng(seed); p = g.uniform(0, 6, 2); f = lambda u, v: (x + (u - .5) * w, y - h * (1 - v), z + .02 * np.sin(u * 9 + p[0] + v * 2)) if ax == 'x' else (x + .02 * np.sin(u * 9 + p[0]), y - h * (1 - v), z + (u - .5) * w); k.sheet(lambda u, v: np.array(f(u, v)), 8, 6, 'rag' + c, two=True, lm=lm)
def ac2(k, x, y, z=None):
    """an outdoor machine on its feet, its back to the wing's wall: a grille of fine bars over a dark wheel"""
    with k.at(x, y, ZW if z is None else z):
        k.box(-.40, .03, .08, .40, .58, .36, 'pl#d6d8d8', r=.012, lm=10); k.box(-.37, .06, .361, .17, .55, .3625, 'mt#1f2224', lm=0); [k.box(-.37, .07 + i * .022, .363, .17, .079 + i * .022, .372, 'pl#d0d2d2', lm=0) for i in range(22)]; [k.box(q, .06, .366, q + .012, .55, .374, 'pl#d0d2d2', lm=0) for q in (-.37, -.10, .158)]
        with k.at(-.10, .305, .3626, rx=90): k.disc(.205, 0, 'mt#0f1112', 20)
        [k.box(q, -.02, .10, q + .05, .03, .34, 'me#6a6c70', lm=0) for q in (-.34, .29)]; k.box(.405, .30, .15, .41, .46, .3, 'pl#b9bbbc', lm=0)
def yardwing(k):
    M.setdefault('rag', dict(color='#ffffff', rough=.95, two=True)); M.setdefault('oldwall', dict(map='greywash', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.93, nk=1.1))
    CR, DK, OC, GY = 'limewhite#cfc1ae', 'gl#241f1b', 'stucco#d6b97c', 'greywash#74777c'; XR = -5.9; g = np.random.default_rng(65)
    with k.light(9):
        # ─ the walls, storey by storey: the fifth's grey with damp as far as its cage, cream and streaked beyond; ochre below
        wall(k, 'z', ZW, XR, FO, -.92, 3.1, 1, GY, (), 14); wall(k, 'z', ZW, XE_, XR, -.92, 3.1, 1, CR, [(-8.05, .95, -5.98, 2.62)], 12); wall(k, 'z', ZW, XR, FO, -3.2, -.92, 1, OC, [(-5.35, -2.55, -4.35, -1.3)], 12); wall(k, 'z', ZW, XE_, XR, -3.2, -.92, 1, OC, [(-8.3, -2.95, -6.1, -1.05)], 10)
        wall(k, 'z', ZW, -5.6, FO, -6.55, -3.2, 1, CR, [(-5.06, -5.75, -4.68, -4.35)], 14); wall(k, 'z', ZW, XE_, -5.6, -6.55, -3.2, 1, OC, [(-8.6, -6.4, -5.6, -4.66)], 8); wall(k, 'z', ZW, XR, FO, G0, -6.55, 1, OC, [(-5.85, -9.0, -4.95, -7.72)], 10)
        wall(k, 'x', XE_, -24.5, ZB, G0, 3.1, -1, 'stucco#b9ad94', (), 3); wall(k, 'x', XE_, ZB, ZW, -6.55, 3.1, -1, 'stucco#b9ad94', (), 4); wall(k, 'z', ZB, XE_, XR, G0, -6.55, 1, 'limewhite#e6e4dc', [(-8.1, -8.9, -7.1, -7.3), (-7.6, G0, -6.75, G0 + 2.0)], 6); wall(k, 'x', XR, ZB, ZW, G0, -6.55, -1, OC, (), 6); dn(k, XE_, ZB, XR, ZW, -6.55, 'greywash#b5aea0', 5)
        for (x0, y0, x1, y1), z, c in (((-8.1, -8.9, -7.1, -7.3), ZB, DK), ((-7.6, G0, -6.75, G0 + 2.0), ZB, 'pl#6a5a48'), ((-5.35, -2.55, -4.35, -1.3), ZW, DK), ((-8.3, -2.95, -6.1, -1.05), ZW, DK), ((-8.6, -6.4, -5.6, -4.66), ZW, DK), ((-5.85, -9.0, -4.95, -7.72), ZW, 'gl#3a3f42')): skin(k, [(x0, y0, z - .14), (x1, y0, z - .14), (x1, y1, z - .14), (x0, y1, z - .14)], None, (x0, y0, 20), c, lm=5); [skin(k, [(x, y0, z), (x, y0, z - .14), (x, y1, z - .14), (x, y1, z)], None, (x + s * 9, y0, z), OC, lm=5) for x, s in ((x0, 1), (x1, -1))]
        for y in (0., -3.2, -6.4): k.box(XE_ - .02, y - .17, ZW - .02, FO, y - .02, ZW + .05, 'greywash#a59d90', lm=6)
        # streaks under the fifth's window, and the damp on the grey
        for i in range(16): x = g.uniform(-8.4, -6.0); w_ = g.uniform(.03, .10); k.quad((x, -.88, ZW + .004), (x + w_, -.88, ZW + .004), (x + w_ * .7, g.uniform(-.3, .3), ZW + .004), (x, g.uniform(-.3, .3), ZW + .004), 'limewhite#%s' % ('a08a72', '8f7d68', 'b39c82')[i % 3], lm=0)
    # ─ the fifth floor. The cage round the machine beside the hall's opening, circles set in its bars; the wide window; the hung box with its cement board and plants; the ledge with the second machine
    B = 'pl#c9c6bc'; z = -13.08; x0, x1, y0, y1 = -5.08, -4.16, .74, 2.42; bar = lambda *q: k.box(*q, B, lm=0)
    for y in np.arange(y0 + .02, y1 + .01, .16): bar(x0, y, z - .005, x1, y + .008, z + .004); [bar(x - .004, y, ZW, x + .004, y + .008, z) for x in (x0, x1)]
    for x in (x0, x0 + .27, x0 + .54, x0 + .60, x1): bar(x - .006, y0, z - .006, x + .006, y1, z + .006); 
    [bar(x - .006, y0, q, x + .006, y1, q + .010) for x in (x0, x1) for q in (ZW + .01, ZW + .18)]; [k.box(x0 - .02, y, z - .02, x1 + .02, y + .03, z + .025, 'mt#9a8a72', lm=0) for y in (y0 - .02, y1)]; k.box(x0 - .02, y0 - .05, ZW, x1 + .02, y0 - .02, z + .02, 'greywash#8f8676', lm=6)
    for x in (x0 + .13, x1 - .16):
        for y in np.arange(y0 + .10, y1 - .05, .32): t = np.linspace(0, 2 * np.pi, 13); k.tube([(x + .040 * np.cos(a), y + .058 * np.sin(a), z + .010) for a in t], .0045, B, n=4, caps=False)
    ac2(k, -4.68, .84)
    k.tube([(-4.24, 2.9, ZW + .06), (-4.30, 1.6, ZW + .42), (-4.62, .3, ZW + .40), (-4.9, -.9, ZW + .1)], .013, 'pl#cfccc4', n=6); wire(k, (-4.1, 1.93, ZW + .52), (-8.7, 1.72, ZW + .62), .05, .007)
    x0, x1, y0, y1 = -8.05, -5.98, .95, 2.62; k.box(x0, y0, ZW - .12, x1, y1, ZW - .10, 'gl#2c3a44', lm=6); W_ = 'pl#e4e2dc'
    for x, w_ in ((x1 - .07, .07), (x1 - .80, .06), (x1 - 1.40, .06), (x0, .07)): k.box(x, y0, ZW - .10, x + w_, y1, ZW + .02, W_, lm=0)
    for y in (y0, y1 - .06): k.box(x0, y, ZW - .10, x1, y + .06, ZW + .02, W_, lm=0)
    [k.box(x1 - .74, y0 + .08 + j * .062, ZW - .095, x1 - .09, y0 + .115 + j * .062, ZW - .075, 'pl#3a4650', lm=0) for j in range(25)]; k.box(x1 - .74, y0 + .80, ZW - .1, x1 - .07, y0 + .85, ZW - .06, W_, lm=0); k.box(x1 - 1.33, y0 + .06, ZW - .098, x1 - .81, y1 - .06, ZW - .085, 'cl#8f8272', lm=8); k.box(x0 + .07, y0 + .06, ZW - .098, x1 - 1.41, y1 - .06, ZW - .07, 'louv#c9ccc8', lm=20); k.box(x1 + .02, .3, ZW, x1 + .17, 2.9, ZW + .06, 'limewhite#e6e2d8', lm=8)
    X0, X1, Z1 = -7.42, -5.96, -12.86; k.box(X0, .30, ZW, X1, .36, Z1, 'decking#8a7f70', lm=8); [k.box(x, .22, ZW, x + .035, .30, Z1, 'mt#8a7a62', lm=0) for x in (X0, X1 - .035)]; [k.tube([(x, .27, Z1 + .02), (x, -.20, ZW)], .018, 'mt#8a7a62', n=5) for x in (X0 + .02, X1 - .02)]
    k.box(X1 - .03, .38, ZW, X1, .92, Z1 - .20, 'oldcement#d2d0c8', r=.004, lm=18); k.box(X1 - .025, .38, Z1 - .2, X1 - .005, .56, Z1, 'oldcement#c4c1b8', lm=8); k.tube([(X1, .92, Z1 - .2), (X1, .56, Z1)], .014, B, n=5)
    grid_(k, Z1, X0, X1, .36, 2.5, .18, .30, B, .008, 'x'); [grid_(k, x, ZW, Z1, .95, 2.5, .29, .30, B, .008) for x in (X0, X1)]; [k.tube([(X1 + .008, .72 + .085 * np.sin(a), ZW + .25 + .055 * np.cos(a)) for a in np.linspace(0, 2 * np.pi, 13)], .0045, B, n=4, caps=False)]
    for i, x in enumerate((-7.15, -6.7, -6.25)): plants.bush(k, x - .22, ZW + .1, x + .22, Z1 - .02, .62, .7, 46, ('broad', 'long', 'broad')[i], .34, 640 + i); k.box(x - .16, .36, ZW + .1, x + .16, .62, Z1 - .08, 'mt#9a8f80', lm=0)
    plants.bush(k, -7.72, ZW + .2, -7.3, Z1 + .15, .5, .8, 34, 'long', .5, 644, tint='#c9705e')
    k.box(XE_ + .05, -1.02, ZW, -6.35, -.92, -12.76, 'oldwall#a49c80', r=.01, lm=16)
    ac2(k, -7.18, -.90)
    k.tube([(-6.75, -.62, ZW + .22), (-6.62, -.50, ZW + .28), (-6.40, -.72, ZW + .30), (-6.12, -1.02, ZW + .26), (-6.0, -1.5, ZW + .08), (-5.98, -3.0, ZW + .06)], .021, 'pl#eeece6', n=7)
    # ─ the fourth floor: the red sheet beside the hall over a small white cage; west of it the long white cage under its own sheet, linen and leaves in it
    sheetS(k, -6.13, FO - .03, ZW, -1.0, -12.57, -1.22, 'greywash#a85c58', .20, 11, dk='greywash#5f2c2e'); sheetS(k, -8.52, -6.35, -12.78, -.965, -12.19, -1.21, 'greywash#c07a76', .125, 12, dk='greywash#5a2a2e')
    P_ = 'pl#ece9e0'; grid_(k, -13.0, -5.5, -4.2, -2.75, -1.28, .115, .29, P_, .013, 'x'); [grid_(k, x, ZW, -13.0, -2.75, -1.28, .11, .29, P_, .013) for x in (-5.5, -4.2)]; k.box(-5.52, -2.82, ZW, -4.18, -2.75, -12.98, 'greywash#8a8272', lm=6); k.box(-5.35, -2.55, ZW - .1, -4.35, -1.3, ZW - .06, 'gl#3c4648', lm=5); [k.box(x, -2.55, ZW - .06, x + .05, -1.3, ZW + .01, P_, lm=0) for x in (-5.35, -4.87, -4.40)]
    X0, X1, Z1 = XE_ + .05, -6.36, -12.57; k.box(X0, -3.06, ZW, X1, -2.96, Z1, 'decking#8a8276', lm=8); grid_(k, Z1, X0, X1, -2.95, -1.12, .105, .175, P_, .014, 'x'); grid_(k, Z1 - .07, X0, X1, -2.95, -1.12, .16, .24, 'pl#cfccc4', .010, 'x'); [grid_(k, x, ZW, Z1, -2.95, -1.12, .22, .175, P_, .014) for x in (X0, X1)]; [k.box(X0, y, Z1 - .02, X1, y + .035, Z1 + .02, P_, lm=0) for y in (-2.97, -1.14)]
    for i, (x, w, h, c) in enumerate(((-6.75, .42, .62, '#e9e6df'), (-7.25, .5, .74, '#dfe2e4'), (-7.8, .36, .55, '#c9b9a4'), (-8.25, .4, .66, '#8fa9bd'))): cloth(k, x, -12.98 - .05 * (i % 2), w, h, -1.32, c, 20 + i)
    k.cyl((X0, -1.31, -13.0), (X1, -1.31, -13.0), .01, 'me#a9acb0', n=5); plants.bush(k, -6.95, -13.3, -6.42, -12.65, -2.9, .85, 70, 'long', .5, 650, tint='#cfe3b0'); plants.bush(k, -8.4, -13.2, -7.3, -12.65, -2.92, .5, 60, 'broad', .34, 651); k.box(-7.1, -2.95, -13.0, -6.6, -2.62, -12.7, 'pl#d9dde0', r=.02, lm=0)
    # ─ the third floor: a window with a mauve curtain and a cream sheet over it, the wooden post, the cage with curtains, washing, two cement pots; over it the long green sheets with the creeper on them
    k.box(-5.06, -5.75, ZW - .1, -4.68, -4.35, ZW - .08, 'rag#8a6a78', lm=6); [k.box(*q, W_, lm=0) for q in ((-5.12, -5.8, ZW - .1, -5.05, -4.3, ZW + .03), (-4.69, -5.8, ZW - .1, -4.62, -4.3, ZW + .03), (-5.12, -5.84, ZW - .1, -4.62, -5.75, ZW + .06))]; k.box(-5.0, -5.75, ZW - .06, -4.76, -5.42, ZW - .02, 'rag#e9e6e0', r=.02, lm=0); k.tube([(-4.55, -3.3, ZW + .03), (-4.57, -5.2, ZW + .035), (-4.45, -5.62, ZW + .05)], .012, 'mt#2a2c30', n=5)
    sheetS(k, -5.42, -4.2, ZW, -4.12, -13.02, -4.30, 'greywash#e6dcc4', .10, 13, 'mt#8a8272', tint=0, h=.02, dk='greywash#a89c84')
    k.box(-5.88, -6.4, ZW - .06, -5.62, -4.3, ZW + .03, 'greywash#7a4a2c', r=.006, grain='y', lm=16)
    X0, X1, Z1 = XE_ + .05, -5.98, -12.82; R_ = 'mt#c9b9a4'; k.box(X0, -6.16, ZW, X1 + .06, -6.06, Z1 + .02, 'concrete#a59d90', lm=8); grid_(k, Z1, X0, X1, -6.04, -4.75, .36, .30, R_, .017, 'x'); grid_(k, X1, ZW, Z1, -6.04, -4.75, .31, .30, R_, .017); [k.box(x, -6.06, Z1 - .025, x + .05, -4.72, Z1 + .025, 'mt#d5cdbd', lm=0) for x in (X0, -7.3, X1 - .05)]
    for i, (x, w, h, y, c) in enumerate(((-6.5, .30, 1.5, -4.6, '#6a4048'), (-6.85, .34, 1.5, -4.6, '#8a6472'), (-7.4, .34, 1.5, -4.6, '#5a3438'), (-6.98, .42, .74, -4.68, '#d98a2c'), (-7.9, .5, .9, -4.66, '#54789c'))): cloth(k, x, ZW + .12 + .06 * (i % 3), w, h, y, c, 40 + i)
    for j, c in enumerate(('#d9d2bc', '#7f9a6a', '#d98a3c', '#ece6d6', '#a8483c', '#7f9a6a', '#d98a3c', '#ece6d6')): cloth(k, -6.18, ZW + .34, .30, .155, -4.66 - .15 * j, c, 50)
    for x, r_, c in ((-6.16, .16, '#c9bfae'), (-6.95, .16, '#b5a894')): k.box(x - r_, -6.05, -13.38, x + r_, -5.76, -13.10, 'oldcement' + c, r=.01, lm=10); plants.bush(k, x - .2, -13.4, x + .2, -13.05, -5.8, .22, 14, 'broad', .3, int(700 - x * 10))
    [k.ball(-6.16 + a, -5.66 + b, -13.24 + c_, .05, 'cl#d8382e', 7, 5) for a, b, c_ in ((0, 0, 0), (.07, .02, .03), (-.07, .01, .02), (.02, .05, -.05), (-.03, -.02, .07))]
    sheetS(k, -7.02, -5.76, ZW, -4.60, -12.10, -4.98, 'greywash#587d80', .125, 14, 'mt#7c8f9c', tint=0, h=.022, dk='greywash#2c4a4e'); sheetS(k, -9.42, -6.78, ZW + .02, -4.55, -12.04, -4.92, 'greywash#7a9ea0', .125, 15, 'mt#8296a4', tint=0, h=.022, dk='greywash#3a5c60')
    for x in (X0 + .02, -7.28, X1 - .03): k.tube([(x, -4.94, -12.14), (x, -5.42, Z1)], .014, 'mt#8a8c90', n=5)
    # the creeper: over the lower end of the sheets, up their joint, down in a curtain to the dead trunk in the yard
    V_ = '#dcebb8'; plants.bush(k, -7.05, -13.1, -5.85, -12.1, -4.78, .16, 150, 'broad', .34, 660, tint='#b9cf9c'); plants.bush(k, -7.5, -12.9, -6.5, -12.5, -4.72, .2, 70, 'broad', .32, 661, tint='#c4d8a4'); plants.bush(k, -7.3, -12.35, -6.0, -11.85, -5.05, .4, 170, 'vine', .5, 662, tint=V_); plants.hang(k, (-7.15, -11.98), (-6.05, -12.02), -8.2, -4.95, 420, (0, 1), 'vine', .5, 663, tint=V_); plants.hang(k, (-6.7, -11.85), (-6.2, -12.3), -8.4, -5.2, 160, (1, 0), 'vine', .46, 664, tint=V_)
    [k.tube([(x + .1 * np.sin(q * 2.3), y, -12.02 + .06 * np.cos(q * 1.7)) for q, y in enumerate(np.linspace(-4.9, -8.2, 7))], .012, 'bark', n=4, lm=0) for x in (-6.9, -6.5, -6.2)]
    # blue and white cladding on the cages' west side
    for i in range(14): y = -5.5 + i * .41; k.quad((XE_ - .06, y, -13.72), (XE_ - .06, y, -12.88), (XE_ - .06, y + .41, -12.88), (XE_ - .06, y + .41, -13.72), 'tin' + ('#7fa4cc' if i % 2 else '#dfe6ea'), lm=6, two=True)
    # ─ the second floor: a white cage beside the hall with plants in and before it, the window with dark bars under a lintel of wood, a dark green sheet over both
    grid_(k, -13.02, -4.92, -4.2, -9.05, -7.6, .12, .17, P_, .012, 'x'); [grid_(k, x, ZW, -13.02, -9.05, -7.6, .11, .17, P_, .012) for x in (-4.92, -4.2)]; k.box(-5.95, -9.18, ZW, -4.15, -9.06, -12.9, 'concrete#a59d90', lm=8); grid_(k, -13.08, -5.88, -4.95, -9.05, -7.62, .145, .30, 'mt#4a3a32', .017, 'x'); grid_(k, -5.88, ZW, -13.08, -9.05, -7.62, .13, .30, 'mt#4a3a32', .017)
    k.box(-5.62, -7.72, ZW, -4.86, -7.44, ZW + .10, 'greywash#a8642c', r=.006, grain='x', lm=12); [k.box(x, -9.0, ZW - .1, x + .06, -7.72, ZW + .01, W_, lm=0) for x in (-5.85, -5.45, -5.02)]; k.box(-5.85, -8.42, ZW - .1, -4.95, -8.36, ZW + .01, W_, lm=0); k.box(-5.0, -7.75, ZW, -4.9, -9.05, ZW + .04, 'limewhite#e0b070', lm=6)
    sheetS(k, -5.62, FO - .03, ZW, -7.30, -12.55, -7.62, 'greywash#466a68', .125, 16, 'mt#c4c6c4', tint=0, h=.022, dk='greywash#243c3e')
    plants.bush(k, -5.9, -13.25, -4.95, -12.75, -9.05, .62, 96, 'broad', .42, 670, tint='#e2f2b8'); plants.bush(k, -4.9, -13.3, -4.3, -12.85, -9.05, .7, 34, 'fine', .36, 671, tint='#d3e8b0'); k.box(-4.75, -8.6, -13.32, -4.42, -8.32, -13.06, 'pl#1f2022', r=.01, lm=0); plants.bush(k, -4.85, -13.35, -4.3, -13.0, -8.4, .5, 40, 'long', .4, 672)
    # a red cloth on a line just outside the first floor's hall (3110: 210-212 s)
    y = -9.6; wire(k, (FO - .10, y + 1.27, -13.0), (FO - .10, y + 1.27, -10.6), .03, .004); k.sheet(lambda u, v: np.array([FO - .10 + .012 * np.sin(u * 11 + v * 2) + .03 * (1 - v), y + .72 + .54 * v, -12.24 + .47 * u + .015 * np.sin(v * 5)]), 9, 7, 'cl#a3262e', two=True, lm=0)

if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); yardwing(k); m = k.done(); print(len(m['T']), 'triangles')
