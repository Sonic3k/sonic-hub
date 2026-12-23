"""His corner, the big room, the parents' room (video 0:00–1:47, 3:41–4:49; photographs of 22/9/2012 and 25/5/2013)."""
from flat import *
from kitchen import cloth_over
MH = 'mah'
def paneldoor(k, x0, x1, y0, y1, z, m=MH, split=.3, hand=None, t=.02):
    """a wardrobe's door: a tall raised panel over a short one"""
    g = .003; x0 += g; x1 -= g; f = .07; ys = y0 + (y1 - y0) * split; ps = [rect(x0 + f, y0 + f, x1 - f, ys - f * .45), rect(x0 + f, ys + f * .45, x1 - f, y1 - f)]
    k.panel((x0, y0, z + t), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, m, [(p[0][0] - x0, p[0][1] - y0, p[2][0] - x0, p[2][1] - y0) for p in ps], turn=1)
    for p in ps: field(k, p, [(0, z + t), (.004, z + t + .004), (.012, z + t + .003), (.02, z + t - .006), (.03, z + t - .006), (.055, z + t - .0)], m)
    k.box(x0, y0, z, x1, y1, z + t, m, skip='zZ', lm=0)
    if hand: x = x1 - .035 if hand > 0 else x0 + .035; h = (y0 + y1) / 2 + .02; k.tube([(x, h - .09, z + t), (x, h - .09, z + t + .03), (x, h + .09, z + t + .03), (x, h + .09, z + t)], .006, 'steel', n=8)
def his(k, y='2013'):
    X0, Z0, X1, Z1 = D.BIG; dw = 'deskwood'
    # the desk against the west wall, its north end under the little shelf
    dz0, dz1, dd, dh = Z0 + .03, 4.08, .56, .74
    with west(k, X0, dz1):                                                             # its own x runs north
        L = dz1 - dz0; k.box(0, dh - .025, 0, L, dh, dd, dw, r=.006, grain='x'); k.box(.0, 0, .02, .02, dh - .025, dd - .03, dw, grain='y'); k.box(L - .02, 0, .02, L, dh - .025, dd - .03, dw, grain='y'); k.box(.02, .3, .02, L - .02, dh - .025, .035, dw, grain='x', lm=20)
        k.box(L - .46, .06, .03, L - .44, dh - .14, dd - .04, dw, grain='y'); k.box(L - .44, .06, .03, L - .02, .08, dd - .04, dw, lm=20); k.box(L - .44, dh - .16, .03, L - .02, dh - .145, dd - .04, dw, lm=30); k.box(L - .435, .085, dd - .05, L - .025, dh - .17, dd - .032, dw, r=.004, grain='y'); k.tube([(L - .4, .42, dd - .032), (L - .4, .42, dd - .01), (L - .4, .54, dd - .01), (L - .4, .54, dd - .032)], .005, 'steel', n=6); k.box(.02, dh - .11, .03, L - .46, dh - .095, dd - .06, dw, lm=30)
        k.solid((0, 0, 0), (L, dh, dd))
        with k.at(L - .23, dh - .143, .28): papers(k, .2, .28, .03, 5, 3); 
        with k.at(L - .2, dh - .1, .3): box(k, .16, .05, .2, '3a6a9a')
        desk2013(k, L, dh, dd, y) if y != '2008' else deskfmv(k, L, dh)
    with k.at(5.12, 0, 3.6, ry=-90): chair(k, 'chairwood', 'seatyellow', sh=.45, H=.93, slats=4)
    # the pier by his door: the switch, his bag at its foot
    px, pz = D.D1[0] - .11, Z0 + .28
    with north(k, px, pz, 1.28): switch(k, .085, .085, 1)
    with k.at(5.32, 0, 3.52, ry=24):
        bag = lambda w, h, d, z0, c, lean: k.sheet(lambda u, v: np.array([w / 2 * np.sign(np.cos(u * 6.283)) * np.abs(np.cos(u * 6.283)) ** .6 * (1 - .28 * v ** 3), h * v, z0 + d / 2 * np.sign(np.sin(u * 6.283)) * np.abs(np.sin(u * 6.283)) ** .7 * (1 - .35 * v ** 2) - lean * v]), 28, 12, 'cl#' + c, lm=0)
        bag(.32, .46, .18, 0, '1c1e22', .05); bag(.25, .26, .08, .12, '24272c', .03); k.ball(0, .455, -.05, .08, 'cl#1c1e22', 14, 8, sy=.3); k.tube([(.1, .4, .06), (.13, .25, .12), (.11, .06, .11)], .01, 'mt#8ac23a', n=6); k.tube([(-.1, .4, .06), (-.13, .25, .12), (-.11, .06, .11)], .01, 'mt#8ac23a', n=6); k.tube([(-.04, .46, -.04), (0, .52, -.04), (.04, .46, -.04)], .008, 'cl#17181b', n=6); k.solid((-.18, 0, -.12), (.18, .5, .16))
    # the shelf of keepsakes on the north wall, hooks and the power strip under it
    with north(k, 4.42, Z0, 1.52):
        m = 'shelfwood'; w, h, d, t = .62, .92, .19, .02; b = lambda *q, **o: k.box(*q, m, r=.002, lm=40, **o); [b(x, 0, 0, x + t, h, d, grain='y') for x in (0, w - t)]; [b(t, yy, 0, w - t, yy + t, d, grain='x') for yy in (0, .3, .52, h - t)]; b(t, 0, 0, w - t, h, .005); b(.36, .3 + t, .0, .36 + t, .52, d, grain='y'); b(.2, .52 + t, 0, .2 + t, .74, d, grain='y'); b(.2, .72, 0, w - t, .72 + t, d, grain='x')
        with k.at(.13, t, .1, ry=20): beast(k, 'f2f1ec', '1c1c1e')
        with k.at(.31, t, .1): k.lathe([(.035, 0), (.05, .05), (.046, .052), (.03, .01)], 'gl#e9e6da', 16); plant(k, R(5), .1, 16, '4f6a3a')
        with k.at(.5, t, .1): [k.lathe([(.027, .0 + i * .017), (.027, .017 + i * .017)], 'gl#' + c, 14) for i, c in enumerate(('f1efe8', 'e06a3a', 'f1efe8', '3a7ab8', 'f1efe8', '6ab04a', 'f1efe8'))]; [k.cyl((x, .02, 0), (x * 3.2, .24, z), .003, 'steel', n=5) for x, z in ((.01, .0), (-.012, .01))]
        with k.at(.11, .32, .1): cup(k, .038, .09, 'f2f0e8'); k.lathe([(.0385, .03), (.0385, .07)], 'gl#f0c23a', 14)
        with k.at(.21, .32, .11): k.lathe([(.02, 0), (.028, .02), (.018, .05), (.022, .06)], 'gl#b8d8b0', 12)
        with k.at(.48, .32, .1): k.lathe([(.03, 0), (.045, .05), (.04, .08), (.05, .1), (.046, .1), (.035, .06)], 'gl#f0eee6', 16); plant(k, R(8), .16, 14, '6a5a5e')
        with k.at(.41, .54, .1, ry=-12): beast(k, 'b88a62', '9a6a44', 1.15)
        with k.at(.09, .54, .1): k.lathe([(.025, 0), (.03, .03), (.012, .09), (.02, .12), (1e-4, .13)], 'gl#6a6e6a', 12)
        with k.at(t + .01, .74, d - .02): bookrow(k, w - .06, .16, .14, 12, cs=['f0eee6', 'e9e6dc', 'f3f1ea', 'dfe3e6', 'e8e0cc'], thick=(.008, .016))
    k.box(4.5, 1.40, Z0, 5.02, 1.435, Z0 + .008, 'steel', r=.003, lm=0); [k.tube([(x, 1.418, Z0 + .008), (x, 1.40, Z0 + .03), (x, 1.36, Z0 + .035), (x, 1.35, Z0 + .055), (x, 1.37, Z0 + .06)], .004, 'steel', n=6) for x in np.linspace(4.56, 4.96, 5)]
    k.box(4.4, 1.04, Z0, 4.46, 1.36, Z0 + .035, 'pl#17171a', r=.006, lm=0); k.box(4.418, 1.32, Z0 + .035, 4.442, 1.335, Z0 + .038, 'led', lm=0); [k.box(4.395, yy, Z0 + .035, 4.465, yy + .06, Z0 + .09, 'pl#1b1b1e', r=.006, lm=0) for yy in (1.08, 1.17, 1.25)]
    for dx, c in ((0, '1c1c1f'), (.02, 'dcdcd8'), (.04, '1c1c1f')): wire(k, [(4.42 + dx, 1.06, Z0 + .06), (4.41 + dx, .95, Z0 + .07), (4.43 + dx * 1.4, .82, Z0 + .04), (4.42 + dx, .7, Z0 + .03)], c)
    # the calendar with the lotus on the west wall
    with west(k, X0, 4.62, 1.48): k.picture((0, .0, .006), (.34, .0, .006), (.34, .64, .006), (0, .64, .006), 'calendar1', lm=60); k.cyl((.17, .64, .004), (.17, .67, .004), .002, 'steel', n=5)
    with west(k, X0, 5.17, 2.42): tubelamp(k, 1.23, on='tubeg')
    # the bed along the west wall, its head to the south wall
    bx0, bx1, bz0, bz1 = X0 + .02, 5.28, 4.12, Z1 - .02
    k.box(bx0, .08, bz0, bx1, .3, bz1, MH, r=.006, grain='z'); [k.box(x, 0, z, x + .06, .08, z + .06, MH, lm=0) for x in (bx0, bx1 - .06) for z in (bz0, bz1 - .06)]; k.box(bx0, .08, bz1 - .04, bx1, .72, bz1, MH, r=.012, grain='x'); k.sheet(lambda u, v: np.array([bx0 + .02 + u * (bx1 - bx0 - .04), .3 + .15 * np.clip(np.minimum(np.minimum(u, 1 - u) * 26, np.minimum(v, 1 - v) * 50), 0, 1) ** .35 + .004 * np.sin(u * 9 + v * 13), bz1 - .05 - v * (bz1 - bz0 - .07)]), 20, 34, 'plaid', lm=70); k.solid((bx0, 0, bz0), (bx1, .5, bz1))
    with k.at((bx0 + bx1) / 2, .45, bz1 - .3): roll(k, .86, .17, 'quilt', 4)
    with k.at((bx0 + bx1) / 2 - .05, .74, bz1 - .3, rx=-16, ry=-4): pillow(k, .56, .36, .12, 'dots')
    # the clothes rail with a white shirt, the tower fan, by the window
    x0, x1, zz = 5.38, 5.8, 5.9
    for x in (x0, x1): k.cyl((x, .02, zz), (x, 1.36, zz), .011, 'chrome', n=10); k.cyl((x, .02, zz - .18), (x, .02, zz + .15), .011, 'chrome', n=10); k.ball(x, 1.37, zz, .02, 'chrome', 12, 8)
    k.cyl((x0, 1.34, zz), (x1, 1.34, zz), .011, 'chrome', n=10); k.cyl((x0, .2, zz), (x1, .2, zz), .008, 'chrome', n=8)
    with k.at(5.59, 1.31, zz): shirt(k, 'cl#eef0f1')
    k.solid((x0 - .02, 0, zz - .05), (x1 + .02, 1.4, zz + .05))
    with k.at(5.92, 0, 5.4, ry=-120): towerfan(k)
    wire(k, [(5.95, .02, 5.5), (5.8, .008, 5.75), (5.6, .008, 5.6), (5.5, .008, 5.95), (5.45, .3, Z1 - .01)], 'e8e8e4')
    with south(k, 5.42, Z1, .3): socket(k)
    wardrobes(k, y)
def beast(k, c, c2, s=1.):
    """a little horse, or with dark bands a zebra"""
    with k.at(s=s):
        k.ball(0, .075, 0, .026, 'gl#' + c, 14, 8); k.sheet(lambda u, v: np.array([-.045 + .09 * v, .078 + .02 * np.cos(u * 6.283) * (1 + .1 * np.sin(v * 9)), .017 * np.sin(u * 6.283)]), 12, 8, 'gl#' + c, lm=0)
        for x, z in ((-.036, .01), (-.034, -.01), (.036, .01), (.034, -.01)): k.cyl((x, .07, z), (x * 1.05, 0, z), .006, 'gl#' + c, r1=.005, n=7)
        k.cyl((.038, .085, 0), (.066, .125, 0), .014, 'gl#' + c, r1=.009, n=9); k.cyl((.06, .125, 0), (.09, .108, 0), .011, 'gl#' + c, r1=.007, n=9); [k.cyl((.06, .132, z), (.058, .147, z * 1.4), .003, 'gl#' + c2, n=5) for z in (.005, -.005)]; k.tube([(-.045, .085, 0), (-.06, .07, 0), (-.06, .04, 0)], .003, 'gl#' + c2, n=5)
        if c2 == '1c1c1e':
            for i in range(7): x = -.036 + i * .012; k.tube([(x, .078 + .0208 * math.cos(a), .0178 * math.sin(a)) for a in np.linspace(-2.2, 2.2, 9)], .0021, 'gl#' + c2, n=4, caps=False)
def roll(k, w, r, mat, seed=1):
    """a quilt rolled up and laid across: its axis along x"""
    g = R(seed); a, b, c = g.uniform(0, 6.28, 3); k.sheet(lambda u, v: np.array([(v - .5) * w * (1 + .03 * np.sin(u * 12.566 + a)), r * (1 + np.sin(-u * 6.283) * (.93 + .05 * np.sin(v * 9 + b) + .04 * np.sin(u * 18.85 + v * 7))), r * 1.12 * np.cos(-u * 6.283) * (.96 + .05 * np.sin(v * 7 + c) + .03 * np.sin(u * 18.85))]), 34, 22, mat, lm=50)
    for s in (-1, 1): t = np.linspace(0, 5.5 * math.pi, 60); k.tube([(s * w * .5 * 1.0, r + r * .92 * (1 - q / 5.5 / math.pi * .86) * math.sin(q), r * 1.02 * (1 - q / 5.5 / math.pi * .86) * math.cos(q)) for q in t], .012, mat, n=6, caps=False)
def shirt(k, mat, w=.42, h=.72):
    """a shirt on a hanger, its hook at the origin"""
    k.tube([(0, 0, 0), (.012, .02, 0), (0, .035, 0), (-.012, .025, 0)], .0025, 'steel', n=5); k.tube([(0, 0, 0), (0, -.03, 0), (.18, -.1, 0), (-.18, -.1, 0), (0, -.03, 0)], .006, 'mt#c9a45a', n=6)
    for s in (1, -1): k.sheet(lambda u, v: np.array([(u - .5) * w * (1 - .1 * v + .06 * np.sin(v * 5)) , -.05 - .07 * np.abs(2 * u - 1) ** 1.4 * (v > .999) - h * (1 - v) - (.05 * np.abs(2 * u - 1)) * v, s * (.035 * np.sin(np.clip(u, 0, 1) * math.pi) ** .6 + .012 * np.sin(u * 19 + s) * (1 - v) + .008 * np.sin(u * 31 + v * 4))]), 26, 14, mat, two=True, lm=0)
    for sx in (-1, 1): k.sheet(lambda u, v: np.array([sx * (w * .46 + .045 * np.cos(u * 6.283) + .04 * (1 - v)), -.1 - .36 * (1 - v), .05 * np.sin(u * 6.283) + .008 * np.sin(v * 12)]), 12, 8, mat, two=True, lm=0)
    k.sheet(lambda u, v: np.array([.055 * np.cos(u * 6.283), -.065 + .045 * v, .04 * np.sin(u * 6.283) + .01 * v]), 14, 2, mat, two=True, lm=0)
def desk2013(k, L, dh, dd, y):
    """what is on his desk in the video's first ten seconds: the laptop, two speakers, the router, mice, a nest of wires"""
    with k.at(.53, dh, .3): laptop(k)
    for x, a in ((.24, 14), (.82, -12)):
        with k.at(x, dh, .16, ry=a): k.box(-.042, 0, -.045, .042, .19, .045, 'pl#17171a', r=.01); k.box(-.036, .012, .045, .036, .178, .048, 'mt#101012', r=.004, lm=0); x < .5 and k.box(-.004, .02, .048, .004, .026, .05, 'ledblue', lm=0)
    with k.at(.94, dh, .22, ry=-14): k.box(-.09, 0, -.065, .09, .032, .065, 'pl#e6e8e9', r=.012); [k.cyl((s * .075, .03, -.06), (s * .08, .21, -.075), .0045, 'pl#1a1a1c', n=7) for s in (-1, 1)]; [k.box(-.06 + i * .02, .012, .065, -.054 + i * .02, .016, .0665, 'led', lm=0) for i in range(4)]
    with k.at(.88, dh, .4, ry=20): k.box(-.07, 0, -.05, .07, .026, .05, 'pl#17171a', r=.006)
    for x, z, a in ((.8, .44, 10), (.95, .42, -30)):
        with k.at(x, dh, z, ry=a): k.sheet(lambda u, v: np.array([.03 * np.cos(-u * 6.283) * np.cos(v * 1.5), .032 * np.sin(v * 1.5) + .001, .052 * np.sin(-u * 6.283) * np.cos(v * 1.5)]), 16, 6, 'gl#141416', lm=0)
    with k.at(.14, dh, .32, ry=-14): k.sheet(lambda u, v: np.array([.09 * np.cos(-u * 6.283) * np.cos(v * 1.5), .045 * np.sin(v * 1.5) + .001, .055 * np.sin(-u * 6.283) * np.cos(v * 1.5)]), 18, 6, 'cl#1b1b1e', lm=0)
    with k.at(.16, dh, .46, ry=30): k.box(-.08, 0, -.055, .08, .012, .055, 'pa#e8d98a', lm=0); k.box(-.07, .012, -.05, .06, .02, .05, 'pa#dfe9f2', lm=0)
    g = R(13)
    for i in range(10): a = np.array([g.uniform(.1, .95), dh + .004, g.uniform(.06, .2)]); b = np.array([g.uniform(.2, 1.02), dh + .004, g.uniform(.04, .14)]); m_ = (a + b) / 2 + [g.uniform(-.1, .1), .012 * g.random(), g.uniform(-.05, .1)]; wire(k, [a, m_, b], ('1a1a1c', 'd8d6cc', '1a1a1c', '8a2a2a')[i % 4], .0024)
def deskfmv(k, L, dh):
    """the Fujitsu he had from the autumn of 2005 to 2008: machine and screen in one grey-beige slab, a cream keyboard, black speakers (his pictures of January 2011)"""
    with k.moving('fmv', .53, dh, .22, kind='only', since=2006), k.at(.53, dh, .22):
        a, b = 'pl#cfccbc', 'pl#b9b6a6'; k.extrude([(-.15, -.08), (.15, -.08), (.17, .0), (.13, .09), (-.13, .09), (-.17, .0)], 0, .016, b, lm=0); k.extrude([(-.07, -.05), (.07, -.05), (.09, .02), (-.09, .02)], .016, .075, b, lm=0)
        with k.at(0, .062, -.01, rx=-7):
            k.box(-.205, 0, -.075, .205, .36, .0, a, r=.012, lm=0); k.box(-.17, .03, -.10, .17, .33, -.07, b, r=.02, lm=0); [k.box(x, .36, -.06, x + .07, .3605, -.02, 'pl#8f8c7e', lm=0) for x in (-.10, .04)]; k.box(-.172, .068, -.002, .160, .324, .0012, 'gl#0c0d10', lm=0); k.quad((-.166, .074, .002), (.154, .074, .002), (.154, .318, .002), (-.166, .318, .002), 'screen', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('screen', 1, (-.166, .074, .005), (.32, 0, 0), (0, .244, 0))
            [k.box(x + (i % 6) * .008, .022 + (i // 6) * .008, .0, x + .005 + (i % 6) * .008, .026 + (i // 6) * .008, .0008, 'pl#8f8c7e', lm=0) for x in (-.18, .13) for i in range(18)]; k.box(.05, .03, .0, .066, .046, .003, b, r=.004, lm=0); [k.box(-.075 + i * .014, .035, .0, -.070 + i * .014, .039, .001, 'led' if i == 2 else 'pl#6f6d62', lm=0) for i in range(3)]; k.box(.170, .10, .0, .186, .118, .001, 'pa#3a5a9a', lm=0)
        for x, r_ in ((-.27, 10), (.27, -10)):
            with k.at(x, 0, -.06, ry=r_): k.box(-.04, 0, -.045, .04, .19, .045, 'pl#17171a', r=.01, lm=0); k.box(-.034, .012, .045, .034, .178, .048, 'mt#101012', r=.004, lm=0)
        with k.at(-.02, 0, .19, ry=1.5):
            k.box(-.225, 0, -.085, .225, .022, .085, 'pl#ddd8c4', r=.008, lm=0)
            for j in range(6):
                for x0, x1, n in ((-.212, .075, 14), (.085, .135, 3), (.145, .212, 4)):
                    if j == 0 and x0 > .08: continue
                    w = (x1 - x0) / n; [k.box(x0 + q * w + .001, .021, -.068 + j * .024 + (0 if j else -.006), x0 + (q + 1) * w - .001, .031, -.048 + j * .024 + (0 if j else -.006), 'pl#e6e2d0' if n != 14 or 1 <= q <= 12 else 'pl#cbc7b4', skip='y', lm=0) for q in range(n) if not (j == 5 and n == 14 and 4 <= q <= 9)]
                j == 5 and k.box(-.212 + 4 * .0205, .021, -.068 + 5 * .024, -.212 + 10 * .0205, .031, -.048 + 5 * .024, 'pl#e6e2d0', skip='y', lm=0)
        with k.at(.29, 0, .2, ry=-8): k.sheet(lambda u, v: np.array([.031 * np.cos(-u * 6.283) * np.cos(v * 1.5), .034 * np.sin(v * 1.5) + .001, .055 * np.sin(-u * 6.283) * np.cos(v * 1.5)]), 16, 6, 'gl#ece9de', lm=0)
        wire(k, [(.29, .004, .15), (.33, .004, .06), (.24, .004, -.03), (.16, .02, -.09)], 'c9c6b8', .0022); wire(k, [(-.02, .004, .1), (.06, .004, .05), (.02, .004, -.02), (.05, .03, -.08)], 'c9c6b8', .0022)
    with k.at(.16, dh, .48, ry=24): papers(k, .22, .16, .035, 5, 7, ('f3f1ea', 'd8e4ee', 'c83a3a', 'f0d23a'))
    with k.at(.95, dh, .2, ry=-14): k.box(-.09, 0, -.065, .09, .03, .065, 'pl#dcdcd4', r=.01); [k.box(-.06 + i * .02, .011, .065, -.054 + i * .02, .015, .0665, 'led', lm=0) for i in range(4)]
    with k.at(.93, dh, .42): cup(k, .036, .09, '3a6fa8'); [k.cyl((0, .03, 0), (x, .17, z), .003, 'mt#' + c, n=5) for x, z, c in ((.02, .01, '2a3a8a'), (-.02, .012, 'c83a2a'), (.008, -.018, '2a2a2c'))]
def desk2005(k):
    """the big office machine of 2005 with its tube screen, which had this desk before the Fujitsu came in October (after the hub's own list of his machines; no picture shows it)"""
    dz1, dh = 4.08, .74; a, b, c = 'pl#d8d2bc', 'pl#c2bca6', 'pl#a39d88'
    with west(k, D.BIG[0], dz1):
        with k.at(.53, dh, .24, ry=2):
            k.box(-.13, 0, -.12, .13, .02, .12, b, r=.01, lm=0); k.box(-.06, .02, -.06, .06, .045, .06, b, lm=0)
            with k.at(0, .045, 0, rx=-4):
                k.box(-.195, 0, .06, .195, .365, .15, a, r=.018, lm=0); k.box(-.18, .015, -.10, .18, .35, .06, a, r=.03, lm=0); k.box(-.13, .04, -.21, .13, .29, -.10, b, r=.04, lm=0); [k.box(-.12 + i * .03, .35, -.08, -.105 + i * .03, .352, .04, c, lm=0) for i in range(9)]
                k.box(-.166, .062, .149, .166, .332, .1512, 'gl#101214', lm=0); k.quad((-.158, .070, .152), (.158, .070, .152), (.158, .324, .152), (-.158, .324, .152), 'screen', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('screen', 1, (-.158, .070, .155), (.316, 0, 0), (0, .254, 0)); [k.box(.06 + i * .022, .026, .15, .072 + i * .022, .034, .153, c, r=.002, lm=0) for i in range(4)]; k.box(.150, .024, .15, .162, .036, .153, 'led', lm=0)
        for x, r_ in ((.23, 12), (.84, -12)):
            with k.at(x, dh, .15, ry=r_): k.box(-.042, 0, -.05, .042, .20, .05, a, r=.01, lm=0); k.box(-.034, .05, .05, .034, .19, .0525, c, r=.004, lm=0); k.cyl((0, .025, .05), (0, .025, .056), .008, c, n=10)
        with k.at(.50, dh, .45, ry=1):
            k.box(-.23, 0, -.09, .23, .024, .085, a, r=.008, lm=0)
            for j in range(6):
                for x0, x1, n in ((-.217, .075, 14), (.085, .135, 3), (.145, .216, 4)):
                    if j == 0 and x0 > .08: continue
                    w = (x1 - x0) / n; [k.box(x0 + q * w + .001, .022, -.070 + j * .0245 - (0 if j else .006), x0 + (q + 1) * w - .001, .033, -.049 + j * .0245 - (0 if j else .006), 'pl#e6e0cc' if n != 14 or 1 <= q <= 12 else 'pl#c9c3ae', skip='y', lm=0) for q in range(n) if not (j == 5 and n == 14 and 4 <= q <= 9)]
                j == 5 and k.box(-.217 + 4 * .0209, .022, -.070 + 5 * .0245, -.217 + 10 * .0209, .033, -.049 + 5 * .0245, 'pl#e6e0cc', skip='y', lm=0)
        with k.at(.82, dh, .45, ry=-6): k.box(-.10, 0, -.09, .10, .003, .10, 'cl#2f4a7a', lm=0); k.sheet(lambda u, v: np.array([.031 * np.cos(-u * 6.283) * np.cos(v * 1.5), .003 + .034 * np.sin(v * 1.5), .055 * np.sin(-u * 6.283) * np.cos(v * 1.5)]), 16, 6, 'gl#dcd6c2', lm=0)
        wire(k, [(.82, dh + .004, .40), (.76, dh + .004, .30), (.68, dh + .004, .20), (.62, dh + .02, .10)], 'c9c3ae', .0022); wire(k, [(.50, dh + .004, .36), (.42, dh + .004, .30), (.36, dh + .004, .20), (.40, dh + .03, .10)], 'c9c3ae', .0022)
        # the tower, under the desk
        with k.at(.30, 0, .06):
            k.box(-.10, .012, 0, .10, .46, .44, a, r=.008, lm=60); k.box(-.096, .016, .438, .096, .456, .452, 'pl#ddd8c4', r=.008, lm=0); [k.box(-.078, y, .450, .078, y + .042, .4545, b, r=.003, lm=0) for y in (.395, .343)]; k.box(-.05, .30, .450, .05, .322, .4545, b, r=.002, lm=0); k.cyl((0, .22, .45), (0, .22, .458), .013, c, n=14); k.box(-.03, .19, .451, -.02, .195, .4535, 'led', lm=0); [k.box(-.07, .05 + i * .014, .451, .07, .054 + i * .014, .4525, c, lm=0) for i in range(8)]; k.solid((-.10, 0, 0), (.10, .46, .45))
def laptop(k, open_=106):
    """his HP Pavilion dv4: glossy black with a silver rim, the screen left on"""
    w, d = .335, .24; k.box(-w / 2, .004, -d / 2, w / 2, .03, d / 2, 'gl#121216', r=.007); k.box(-w / 2 + .004, .03, -d / 2 + .004, w / 2 - .004, .0312, d / 2 - .004, 'gl#1a1a20', lm=0, skip='y'); k.tube([(-w / 2, .028, d / 2), (w / 2, .028, d / 2), (w / 2, .028, -d / 2), (-w / 2, .028, -d / 2)], .002, 'steel', n=4, closed=True)
    for j in range(6):
        n = 15 if j else 16; [k.box(-w / 2 + .018 + i * (w - .036) / n + .001, .0312, -d / 2 + .035 + j * .019, -w / 2 + .018 + (i + 1) * (w - .036) / n - .001, .0345, -d / 2 + .035 + (j + 1) * .019 - .002, 'pl#0c0c0f', lm=0, skip='y') for i in range(n) if not (j == 5 and 4 <= i <= 9)]; j == 5 and k.box(-w / 2 + .018 + 4 * (w - .036) / n, .0312, -d / 2 + .13, -w / 2 + .018 + 10 * (w - .036) / n, .0345, -d / 2 + .147, 'pl#0c0c0f', lm=0, skip='y')
    k.box(-.045, .0312, d / 2 - .075, .045, .0318, d / 2 - .028, 'steelm', lm=0, skip='y'); k.box(-.045, .0312, d / 2 - .026, .045, .0325, d / 2 - .012, 'steel', lm=0, skip='y')
    for x, c in ((w / 2 - .035, '3a7ac8'), (w / 2 - .06, '5a9ad8')): k.box(x, .0312, d / 2 - .026, x + .018, .0316, d / 2 - .008, 'pa#' + c, lm=0, skip='y')
    with k.at(0, .024, -d / 2 + .004, rx=90 - open_):
        k.box(-w / 2, 0, -.012, w / 2, .235, 0, 'gl#101014', r=.004, lm=0); k.box(-w / 2 + .012, .02, 0, w / 2 - .012, .223, .001, 'gl#08080a', skip='z', lm=0); a, b = w / 2 - .019, .0; k.quad((-a, .03, .0015), (a, .03, .0015), (a, .217, .0015), (-a, .217, .0015), 'screen', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('screen', 1, (-a, .03, .004), (2 * a, 0, 0), (0, .187, 0))
def wardrobes(k, y):
    """the row of wardrobes that cuts his corner off: 1.88 high; doors to the big room, a study desk with shelves in its south end that faces his corner"""
    x0, z0, x1, z1 = D.PART; H = 1.88; zn = 5.05; H0 = .06
    k.box(x0 + .02, H0, z0, x1 - .02, H - .045, zn, MH, skip='xX', grain='y'); k.box(x0 + .03, 0, z0 + .02, x1 - .03, H0, z1, 'trim', lm=20, skip='yY'); k.box(x0 - .02, H - .045, z0 - .025, x1 + .025, H, z1, MH, r=.012, grain='z')
    with k.at(x1 - .02, 0, 0, ry=90):                 # toward the big room: its own x runs north (minus z)
        for a, b, h in ((-4.24, -3.87, -1), (-4.6, -4.24, 1), (-5.05, -4.6, 1)): paneldoor(k, a, b, H0 + .01, H - .05, .0, hand=h)
        k.box(-z1, H0, -.02, -5.05, H - .045, .02, 'ply', r=.003, grain='y'); k.box(-6.0, 1.7, .02, -5.16, 1.73, .03, 'steel', lm=0); [k.tube([(-5.94 + i * .1, 1.715, .03), (-5.94 + i * .1, 1.69, .05), (-5.94 + i * .1, 1.68, .06), (-5.94 + i * .1, 1.7, .065)], .003, 'steel', n=5) for i in range(8)]
        if y in ('2012', '2013'):
            for i, (c, h) in enumerate((('c9bfa6', .82), ('6a6058', .7), ('5a4a3a', .78), ('2a2420', 1.2))): k.box(-5.95 + i * .1 + (.05 if i == 3 else 0), 1.7 - h, .034, -5.925 + i * .1 + (.05 if i == 3 else 0), 1.7, .04, 'cl#' + c, lm=0)
        else:
            for i, (m_, w_, h_) in enumerate((('cl#e8e6e0', .40, .70), ('cl#5a6a7a', .42, .74), ('cl#3a4658', .42, .72), ('cl#a8b89a', .38, .62), ('cl#8f8a84', .42, .78), ('cl#4a5a72', .36, .86))):
                with k.at(-5.92 + i * .145, 1.70, .10 + .035 * (i % 2), ry=62 + 9 * (i % 3)): shirt(k, m_, w_, h_)
    with k.at(x0 + .02, 0, 0, ry=-90):                # toward his corner: its own x runs south
        paneldoor(k, 3.87, 4.3, H0 + .01, H - .05, .0); paneldoor(k, 4.3, 4.75, H0 + .01, H - .05, .0, split=.36); k.box(4.75, H0 + .01, -.02, zn, H - .05, .012, MH, grain='y'); k.box(4.67, 1.0, .02, 4.69, 1.3, .035, 'brass', r=.004, lm=0); k.box(4.66, .9, .02, 4.7, .95, .028, 'steel', lm=0); k.tube([(4.68, .92, .03), (4.685, .88, .035), (4.675, .84, .03)], .004, 'steel', n=5)
        # the desk in its niche, shelves over it
        a, b, d = zn, z1 - .02, .55; k.box(a, H0, -.02, a + .025, H - .045, .02, MH, grain='y'); k.box(b, 0, -.55, b + .02, H - .045, .02, MH, grain='y'); k.box(a, H0, -d + .0, b, H - .045, -d + .015, MH, skip='z', grain='x'); k.box(a + .001, H0, -d, a + .002, H - .045, 0, MH, lm=40)
        k.box(a + .025, .73, -d + .015, b, .76, .05, MH, r=.006, grain='x'); k.box(a + .025, .08, -d + .02, a + .4, .73, -.02, MH, grain='y'); [k.box(a + .035, .1 + i * .21, -.02, a + .395, .3 + i * .21, 0, MH, r=.005, grain='x', lm=40) for i in range(3)]; [k.box(a + .18, .19 + i * .21, .0, a + .25, .205 + i * .21, .018, 'steel', r=.003, lm=0) for i in range(3)]
        for yy in (1.22, 1.54): k.box(a + .025, yy, -d + .015, b, yy + .02, -d + .3, MH, r=.003, grain='x')
        with k.at(a + .04, 1.24, -d + .27): bookrow(k, .72, .27, .2, 21, lean=.12, cs=['2f5fa8', '2f7f4a', 'e8c23a', '1f4f8a', '3a8f5a', 'd8d2c0', '1f3f7a', 'e8763a'])
        with k.at(a + .04, 1.56, -d + .27): bookrow(k, .6, .24, .2, 23, lean=.1)
        with k.at(a + .8, 1.24, -d + .18, rx=0): papers(k, .22, .2, .09, 7, 5, ('c83a3a', 'f3f0e8', '3a7fb8', 'f0d23a'))
        for x, h, r, c in ((.18, .22, .035, 'eef0f0'), (.27, .24, .033, 'f0f0ec'), (.38, .17, .028, 'dfe9ee')):
            with k.at(a + x, .76, -.36): bottle(k, h, r, c, 'eef0f0', label='c8d8e8')
        with k.at(a + .28, .76, -.2): k.box(-.05, 0, -.04, .05, .1, .04, 'pa#f0eee8', r=.004)
        with k.at(a + .62, .76, -.3, ry=8): basin(k, .3, .2, .1, 'eceae4', slot=1); k.box(-.13, .08, -.08, .13, .12, .08, 'pa#c83a4a', lm=0); k.box(-.12, .12, -.07, .12, .135, .06, 'pa#e8e4da', lm=0)
        with k.at(a + .6, .87, -.44, rx=-14): k.box(-.09, 0, 0, .09, .13, .006, 'pa#efe6d2', lm=0); k.ball(-.02, .06, .008, .022, 'mt#c84a4a', 10, 6)
        for i, (x, z, c) in enumerate(((.1, -.1, 'e8c8d0'), (.2, -.06, 'c84a5a'), (.32, -.08, 'f0e4d0'), (.16, -.14, '8ab0c8'))):
            with k.at(a + x, .76, z, ry=i * 37): k.box(-.05, 0, -.035, .05, .004, .035, 'pa#' + c, lm=0)
        k.solid((a, 0, -d), (b, 1.9, .05))
    with k.at(6.04, D.SW[2], 6.2, ry=6): k.box(-.1, 0, -.05, .1, .28, .05, 'mt#1b1a1d', r=.004); k.sheet(lambda u, v: np.array([.085 * np.cos(-u * 6.283) * (1 - .5 * v), .26 + .1 * v + .025 * np.sin(u * 25), .04 * np.sin(-u * 6.283) * (1 + .4 * v)]), 26, 5, 'leafy#f0607a', lm=0); k.tube([(-.04, .28, .05), (-.03, .38, .05), (.03, .38, .05), (.04, .28, .05)], .003, 'mt#1b1a1d', n=4)
    k.solid((x0, 0, z0), (x1, H, z1))
    # on top: the globe, a glass-shaded lamp, bags
    with k.at(6.52, H, 5.05, ry=40): globe(k, .15)
    with k.at(6.45, H, 4.72): k.lathe([(.06, 0), (.062, .012), (.02, .02), (.014, .1), (.02, .12)], 'gl#17171a', 18); k.lathe([(.03, .12), (.1, .17), (.13, .25), (.128, .25), (.096, .172), (.026, .124)], 'cup', 24)
    with k.at(6.45, H, 4.2): k.sheet(lambda u, v: np.array([.2 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .1 * np.sin(u * 31)), .24 * np.sin(v * 1.5) + .001, .15 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .12 * np.sin(u * 25 + 1))]), 28, 10, 'cl#d9b48a', lm=0); k.ball(.06, .12, .06, .09, 'mt#d8443a', 12, 8); k.ball(-.08, .1, .03, .08, 'mt#e8a63a', 12, 8)
    with k.at(6.45, H, 5.6): k.box(-.17, 0, -.22, .17, .15, .22, 'pa#e8dcc8', r=.01); k.box(-.1, .15, -.14, .12, .24, .1, 'pa#d8b0b8', r=.02)
def curtain(k, x0, x1, y0, y1, mat, n=6, d=.045, seed=1, lm=60):
    """a curtain drawn together, in the frame's plane z 0"""
    with k.at((x0 + x1) / 2, y0, 0): folds(k, x1 - x0, y1 - y0, mat, n=n, d=d, seed=seed, two=True, lm=lm, seg=8)
def big(k, y='2013'):
    X0, Z0, X1, Z1 = D.BIG; m = 'shelfwood'
    # the shelves by his door, floor to near the ceiling: the rows of 25/5/2013
    sx0, sx1, sd = 6.95, 8.2, .28; ys = [.1, .48, .81, 1.14, 1.47, 1.8, 2.13, 2.46]
    with north(k, sx0, Z0):
        W = sx1 - sx0; mid = .45; b = lambda *q, **o: k.box(*q, m, r=.003, **o); [b(x, 0, 0, x + .022, 2.48, sd, grain='y') for x in (0, W - .022)]; [b(.022, yy - .022, .006, W - .022, yy, sd, grain='x') for yy in ys]; k.box(.022, .08, 0, W - .022, 2.46, .006, m, skip='z', grain='x', lm=40); k.box(.022, 0, .03, W - .022, .078, sd - .02, m, lm=20)
        [b(mid, a, .006, mid + .02, a + .308, sd - .01, grain='y') for a in (1.47, .48, 2.13)]; [b(.86, a, .006, .88, a + .308, sd - .01, grain='y') for a in ys[1:-1]]; b(.3, 1.8, .006, .32, 2.108, sd - .01, grain='y')
        z = sd - .03
        with k.at(.03, 1.47, z): realbooks(k, 'row2', .47, h=.305)
        with k.at(mid + .03, 1.47, z): realbooks(k, 'row2b', .14, h=.31)
        with k.at(.89, 1.47, z): bookrow(k, W - .925, .27, .18, 45, cs=['e8e2d2', 'd8dce0', 'c8d0d8', '7fb0d0', '3a5a8a']); 
        with k.at(mid + .17, 1.47, z): bookrow(k, .24, .26, .18, 31, cs=['e8e2d2', 'c8d0d8', '8ab0c8', 'b83a3a', '3a5a8a', 'e6c23a', '2a4a3a', 'f0ece0'])
        with k.at(.03, 1.14, z): realbooks(k, 'row3', .82, h=.29)
        with k.at(.89, 1.14, z): bookrow(k, W - .925, .25, .18, 46, cs=['c83a4a', '8a2a24', 'd8455a', 'e8c23a', 'f0ece0', 'b83a3a'])
        with k.at(.34, 1.8, z): realbooks(k, 'mag', .5, h=.29)
        with k.at(.89, 1.8, z): bookrow(k, W - .925, .28, .18, 33, cs=['7fb0d0', '6a9ac0', 'd8e2e8', 'e8b8c8', 'f0e0c0', '9fc8d8'], thick=(.006, .012))
        with k.at(.03, .81, z): realbooks(k, 'row4', .3, h=.3)
        with k.at(.34, .81, z): bookrow(k, .3, .29, .2, 34, lean=.2, cs=['f0eee6', '3a7fb8', 'e8e2d2', 'c83a3a', 'd8dde2'])
        with k.at(.76, .81, z - .11): papers(k, .22, .28, .09, 7, 8, ('b83a3a', '3a8f5a', 'f3f0e8', 'e8c23a', '2f5fa8')); 
        with k.at(.89, .81, z): bookrow(k, W - .925, .3, .2, 35, cs=['3a8fc0', 'e8c23a', 'f0eee6', '2f6fa8', 'd8e4ea'])
        with k.at(.03, .48, z): bookrow(k, .48, .27, .2, 36)
        with k.at(.89, .48, z): bookrow(k, W - .925, .28, .2, 48, cs=['3a6fa8', 'e8e6dc', 'c8d4dc'])
        with k.at(mid + .03, .48, z): bookrow(k, .38, .28, .2, 37, cs=['e8e6dc', 'f0eee6', 'c8d4dc', 'd8c8a8'])
        with k.at(.2, .1, z - .1): papers(k, .3, .2, .22, 9, 9)
        with k.at(.62, .1, z - .1): papers(k, .3, .2, .3, 11, 10, ('8a2a2a', 'f3f0e8', '2f5fa8', 'd8d2c2'))
        with k.at(1.0, .1, z - .1): papers(k, .3, .2, .16, 6, 11)
        with k.at(.12, 1.8, z - .1): k.ball(0, .06, 0, .06, 'gl#e9e2b8', 16, 10); k.lathe([(.058, .07), (.045, .1), (1e-4, .125)], 'gl#4a9ac8', 16); k.ball(-.02, .05, .05, .018, 'gl#e8a0b0', 8, 6); k.ball(0, .13, 0, .012, 'gl#e8c23a', 8, 5)
        g = R(17)
        for i in range(10):
            with k.at(.08 + i * .12, 2.13, .14 + g.uniform(-.03, .03)): doll(k, g, g.uniform(.07, .12)) if i % 3 else vase(k, .11, .035, ('e8e2f0', 'c8d8e0', 'f0e8d8')[i // 3 % 3])
        k.solid((0, 0, 0), (W, 2.4, sd))
    # the ledge over his door: a row of small clay figures
    g = R(5)
    for i in range(9):
        with k.at(D.D1[0] - .06 + i * .1, D.D1[3] + .086, Z0 + .11, ry=g.uniform(-30, 30)): doll(k, g, g.uniform(.055, .1))
    # the wall between: the clock, a small angel hung on a thread, the tube light high above
    with north(k, 8.5, Z0 + .28, 2.02): wallclock(k, .15)
    with north(k, 8.7, Z0 + .28, 1.62): k.cyl((0, 0, .01), (0, .2, .01), .001, 'mt#d8c8a0', n=4); k.ball(0, -.02, .02, .018, 'gl#f0d8c0', 8, 6); k.lathe([(.03, -.09), (.012, -.035), (1e-4, -.034)], 'mt#c8322c', 10); [k.ball(s * .028, -.045, .012, .02, 'mt#f4f2ec', 8, 5, sy=.6) for s in (-1, 1)]; k.cyl((0, -.09, .02), (0, -.2, .02), .003, 'mt#c8322c', n=5)
    with north(k, 7.9, Z0 + .28, 2.5): tubelamp(k, 1.23, on='tubeb')
    # the shelves over the piano
    with north(k, 8.8, Z0, 1.33): pianoshelf(k, y)
    if y != '2008':
        with north(k, 9.05, Z0): piano(k, y)
    else: studydesk(k, Z0)
    with k.at(8.2, 0, 3.55, ry=12): standfan(k, .82, 'd9dcdc', 'c8caca', 'dfe3e4', .2, move='fan2', tilt=-4)
    # the window: air conditioner, pelmet, curtains, a folding table, chairs
    with east(k, X1, 0):
        k.box(3.36, 2.2, 0, 4.2, 2.46, .2, 'pl#eef0ee', r=.02); k.box(3.39, 2.205, .15, 4.17, 2.225, .204, 'pl#5a5e60', r=.004, lm=0); k.box(3.38, 2.23, .2, 4.18, 2.234, .202, 'pl#c8caca', lm=0); k.box(4.0, 2.32, .2, 4.14, 2.35, .2015, 'pl#c0c4c6', lm=0)
        gold = 'goldleaf'
        with k.at(0, 0, .09): curtain(k, 3.08, 3.74, .06, 2.16, gold, 7, .05, 3); curtain(k, 5.68, 6.02, .06, 2.16, gold, 4, .05, 5)
        with k.at(0, 0, .15): curtain(k, 3.02, 3.38, 1.98, 2.42, gold, 5, .03, 7); curtain(k, 4.2, 6.0, 1.98, 2.42, gold, 22, .03, 8)
        k.box(3.02, 2.41, .02, 6.08, 2.45, .17, 'wallwhite', r=.004, lm=30)
    with south(k, 0, Z1):
        with k.at(0, 0, .1): curtain(k, -11.28, -10.62, .06, 2.16, gold, 7, .05, 11)
        with k.at(0, 0, .16): curtain(k, -11.28, -10.5, 1.98, 2.42, gold, 9, .03, 12)
        k.box(-11.36, 2.41, .02, -10.48, 2.45, .18, 'wallwhite', r=.004, lm=30)
    if y == '2013':
        foldtable(k, 10.86, 4.25)
        with k.at(10.62, 0, 4.92, ry=-75): chair(k, 'chairdark'); 
        with k.at(10.62, .455, 4.92, ry=30): k.sheet(lambda u, v: np.array([.17 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .6 * (1 + .09 * np.sin(u * 37)), .17 * np.sin(v * 1.5), .13 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .6 * (1 + .1 * np.sin(u * 25))]), 28, 9, 'cl#b8c4a0', lm=0)
        with k.at(11.02, 0, 5.3, ry=-85): windsor(k, 'honey')
        with k.at(10.3, 0, 5.28, ry=215): chair(k, 'chairdark')
        with k.at(10.17, .6, 5.47, ry=215): cloth_over(k, .3, .34, 'cl#c8283a')
        # the south-east corner: boxes, the plastic drawers, his sister's desk
        with k.at(10.4, 0, 5.8): [k.box(-.17, i * .32, -.16, .17, i * .32 + .315, .16, 'pa#' + c, r=.005) for i, c in enumerate(('b08a5a', 'c8485a', 'c9a27a', 'd86a7a'))]; k.solid((-.18, 0, -.18), (.18, 1.2, .18))
        with south(k, 10.18, Z1, 0): tabi(k)
        with south(k, 9.5, Z1, 0): herdesk(k)
        with k.at(9.0, 0, 5.24, ry=172): chair(k, 'chairdark', 'seatyellow')
        with k.at(9.85, 0, 5.36, ry=30): k.sheet(lambda u, v: np.array([.17 * np.cos(-u * 6.283) * (1 - .3 * v ** 3), .4 * v, .12 * np.sin(-u * 6.283) * (1 - .3 * v ** 2) - .04 * v]), 24, 9, 'cl#2b2f3a', lm=0)
    elif y == '2012':
        with k.at(10.55, 0, 4.75, ry=-70): chair(k, 'chairdark')
        with k.at(9.35, 0, 4.62, ry=-130): windsor(k, 'honey')
        with k.at(10.3, 0, 5.28, ry=215): chair(k, 'chairdark')
        with k.at(10.4, 0, 5.8): [k.box(-.17, i * .32, -.16, .17, i * .32 + .315, .16, 'pa#' + c, r=.005) for i, c in enumerate(('b08a5a', 'c9a27a'))]; k.solid((-.18, 0, -.18), (.18, .64, .18))
        with south(k, 10.18, Z1, 0): tabi(k)
        with south(k, 9.5, Z1, 0): herdesk(k)
        with k.at(9.0, 0, 5.24, ry=172): chair(k, 'chairdark', 'seatyellow')
    elif y == '2009':
        keyboard(k, 10.92, 4.42)
        with k.at(10.45, 0, 5.15, ry=-120): windsor(k, 'honey')
        with south(k, 9.5, Z1, 0): herdesk(k)
        with k.at(9.0, 0, 5.24, ry=172): chair(k, 'chairdark')
    else:
        with k.at(10.95, 0, 4.95): k.box(-.24, .66, -.36, .24, .69, .36, 'pl#eceae4', r=.006); [k.box(x, 0, z, x + .035, .66, z + .035, 'chairdark', lm=0) for x in (-.22, .185) for z in (-.34, .305)]; k.solid((-.24, 0, -.36), (.24, .7, .36))
        with k.at(10.95, .69, 4.95, ry=70): papers(k, .3, .22, .09, 6, 14, ('f3f1ea', 'dfe8f0', 'c83a4a', 'f0d23a'))
    herbed(k, y)
    with k.at(8.6, 0, 4.4): pass
def studydesk(k, Z0):
    """where the piano came to stand in 2009: a study desk of honey-coloured wood by the window, its grey lamp, books and papers, three chairs (the reportage of 23 April 2008)"""
    m = 'honey'; w, d, h = 1.62, .60, .75; x0 = 8.86
    with north(k, x0, Z0):
        k.box(0, h - .03, 0, w, h, d, m, r=.006, grain='x', lm=90); k.box(.02, h - .14, .04, w - .02, h - .03, d - .04, m, grain='x', lm=30, skip='Y'); [k.box(x, 0, z, x + .05, h - .03, z + .05, m, lm=16) for x in (.02, w - .07) for z in (.03, d - .08)]; k.box(w - .46, .10, .03, w - .03, h - .14, d - .05, m, r=.004, grain='y')
        for i in range(3): k.box(w - .45, .12 + i * .16, d - .05, w - .04, .27 + i * .16, d - .035, m, r=.005, grain='x', lm=40); k.ball(w - .245, .195 + i * .16, d - .028, .011, 'brass', 8, 5)
        k.solid((0, 0, 0), (w, h, d)); T = h
        with k.at(.06, T, .27, ry=0): bookrow(k, .30, .27, .2, 71, lean=.08, cs=['f3f1ea', 'c83a3a', '3a7fb8', 'e8c23a', '2a4a3a', 'e8e6e0', '3a5a8a'], thick=(.008, .02))
        with k.at(.44, T, .15): k.lathe([(.05, 0), (.055, .01), (.05, .11), (.045, .11), (.045, .02)], 'pl#3a9a5a', 16); [k.cyl((0, .03, 0), (x, .20 + .02 * i % .05, z), .0035, 'mt#' + c, n=5) for i, (x, z, c) in enumerate(((.03, .01, '2a3a9a'), (-.03, .012, 'c83a2a'), (.01, -.028, '2a2a2c'), (-.012, .03, '3a8f5a'), (.026, -.02, 'e8b83a')))]
        # the lamp: a square foot, two arms, a wide flat head
        with k.at(.98, T, .13):
            k.box(-.07, 0, -.07, .07, .16, .06, 'pl#b9bdc0', r=.01, lm=0); beam(k, (0, .15, 0), (.13, .47, .03), .022, .014, 'pl#8f9498', lm=0); beam(k, (.13, .47, .03), (-.10, .56, .22), .022, .014, 'pl#8f9498', lm=0)
            with k.at(-.13, .56, .27, rx=8, ry=-14): k.box(-.23, -.02, -.075, .23, .022, .075, 'pl#c3c7ca', r=.014, lm=0); k.box(-.20, -.024, -.055, .20, -.0195, .055, 'pl#f2f0e8', lm=0)
        for x, z, a, w_, d_, c in ((.62, .36, 8, .36, .26, 'f4f3ee'), (.66, .37, -6, .20, .27, 'eef2f6'), (1.02, .40, -12, .20, .28, 'f4f3ee'), (1.26, .36, 14, .30, .21, 'eef0ea')):
            with k.at(x, T, z, ry=a): k.sheet(lambda u, v: np.array([(u - .5) * w_, .004 + .010 * np.abs(np.sin(u * math.pi)) ** .5, -(v - .5) * d_]), 10, 3, 'pa#' + c, lm=0)
        for x, z, a, c, c2 in ((1.36, .22, 6, 'c8323a', 'f0d23a'), (.34, .44, -10, '2f9a8f', 'e8e6c0'), (1.44, .44, 22, '3a6fb8', 'f0ece0')):
            with k.at(x, T, z, ry=a): k.box(-.09, 0, -.125, .09, .016, .125, 'pa#' + c, r=.003, lm=0); k.box(-.07, .016, -.10, .06, .0166, -.05, 'pa#' + c2, lm=0)
        with k.at(1.42, T, .1): papers(k, .24, .17, .11, 8, 33, ('f3f1ea', 'e8b8c0', 'dfe8f0', 'c83a4a', 'f3f1ea'))
    for x, z, a, f in ((9.18, 4.06, 6, 'w'), (9.72, 4.12, -8, 'c'), (10.30, 4.05, -22, 'w')):
        with k.at(x, 0, z, ry=180 + a): windsor(k, 'honey') if f == 'w' else chair(k, 'chairdark')
def studyshelf(k):
    """the same boards in April 2008: a painted teapot, frames and small pots above, discs, papers and a green bag below"""
    w, d, t = 1.86, .24, .022; z = d - .02; g = R(44)
    with k.at(.03, .782, z): bookrow(k, .55, .22, .16, 81, cs=['e8e2d2', 'c8dce4', 'b83a3a', '3a6fa8', 'f0ece0'], thick=(.008, .02), lean=.1)
    for x, c in ((.72, 'c8d8e0'), (.86, 'e8c8b0'), (1.0, 'd8d0c0'), (1.6, 'c8b8d8'), (1.72, 'f0e0c8')):
        with k.at(x, .782, .12): doll(k, g, g.uniform(.09, .15))
    with k.at(1.32, .782 + .12, .07, rx=-7): frame(k, .26, .2, 'print1', t=.02)
    with k.at(.16, .322, .12): k.lathe([(.05, 0), (.075, .03), (.08, .08), (.055, .12), (.02, .13), (.024, .14), (1e-3, .155)], 'gl#e6ecee', 20); k.tube([(.07, .06, 0), (.11, .08, 0), (.13, .115, 0)], [.014, .011, .008], 'gl#e6ecee', n=8); k.tube([(-.07, .1, 0), (-.12, .09, 0), (-.11, .04, 0), (-.075, .035, 0)], .006, 'gl#7fa3c4', n=6); k.lathe([(.0765, .05), (.0805, .07), (.0805, .085)], 'gl#7fa3c4', 20)
    with k.at(.36, .322 + .11, .07, rx=-7): frame(k, .18, .22, 'print3', mat='gl#c8a03a', t=.02)
    for x, c in ((.52, '6fa8b8'), (.62, 'e8e2d2'), (.90, 'd8a8a0')):
        with k.at(x, .322, .13): cup(k, .036, .08, c)
    with k.at(1.0, .322 + .13, .08, rx=-6): frame(k, .2, .26, 'print2', t=.03)
    with k.at(1.40, .322, z): bookrow(k, .42, .28, .16, 82, cs=['3a5a8a', 'e8e6dc', '7a8a9a', 'c8a03a'], thick=(.012, .03), lean=.2)
    with k.at(1.0, .572, .12): papers(k, .26, .18, .06, 4, 15)
    with k.at(.10, .022, .12): bottle(k, .17, .03, 'f0eee8', 'e8e6e0')
    with k.at(.33, .022, .12): [k.lathe([(.06, i * .011), (.06, i * .011 + .010)], 'gl#' + ('c9d2d8', '8fa0b0', 'e0dcd0', 'a8b8c0')[i % 4], 20) for i in range(5)]; k.disc(.06, .056, 'gl#cfd8dc', 20) if hasattr(k, 'disc') else None
    for x, h, s_ in ((.78, .16, 3), (1.05, .20, 5), (1.36, .13, 7)):
        with k.at(x, .022, .12): papers(k, .26, .2, h, int(h * 90), 90 + s_, ('f3f1ea', 'e8c8d0', 'e8eef2', 'f0ece0', 'd8b0bc'))
    with k.at(1.62, .022, .13): k.sheet(lambda u, v: np.array([.11 * np.cos(-u * 6.283) * (1 - .25 * v ** 2) * (1 + .1 * np.sin(u * 25)), .24 * v, .08 * np.sin(-u * 6.283) * (1 - .3 * v ** 2) * (1 + .12 * np.sin(u * 19 + 1))]), 24, 7, 'cl#6fcf3a', lm=0); k.ball(0, .22, 0, .07, 'cl#6fcf3a', 12, 6, sy=.5)
def keyboard(k, x, z):
    """the electric keyboard on its folding stand of yellow wood, by the window (20/9/2009)"""
    with k.at(x, 0, z, ry=90):
        for s in (-1, 1): beam(k, (-.42, .02, s * .13), (.42, .68, s * .12), .034, .022, 'pine#e8a84a', up=(0, 0, 1), lm=0); beam(k, (.42, .02, s * .10), (-.42, .68, s * .09), .034, .022, 'pine#e8a84a', up=(0, 0, 1), lm=0)
        for q in (-.42, .42): k.box(q - .02, .67, -.17, q + .02, .70, .17, 'pine#e8a84a', lm=0); k.box(q - .02, 0, -.2, q + .02, .035, .2, 'pine#e8a84a', lm=0)
        b = 'pl#22252b'; k.box(-.48, .70, -.17, .48, .775, .02, b, r=.012); k.box(-.48, .70, .02, .48, .735, .17, b, r=.008); keys(k, -.45, .45, .735, .03, .16); k.box(-.12, .775, -.13, .12, .778, -.06, 'gl#2f4a5a', lm=0); [k.box(-.4 + i * .035, .775, -.12, -.38 + i * .035, .779, -.10, 'pl#8a9098', lm=0) for i in range(7)]; [k.box(.16 + i * .035, .775, -.12 + j * .03, .18 + i * .035, .779, -.105 + j * .03, 'pl#8a9098', lm=0) for i in range(7) for j in range(2)]; [k.cyl((q, .776, -.05), (q, .778, -.05), .04, 'mt#101216', n=16) for q in (-.40, .40)]
        k.solid((-.48, 0, -.2), (.48, .78, .2))
def guitar(k):
    """his guitar, laid on the bed (22/9/2012): the sound board up, the neck along x"""
    t = np.linspace(0, 2 * np.pi, 49)[:-1]; r = lambda a: .155 + .035 * np.cos(2 * a) + .022 * np.cos(a) - .012 * np.cos(4 * a); o = [(-.0 + 1.28 * r(a) * np.cos(a + np.pi), 1.02 * r(a + .0) * np.sin(a)) for a in t]
    k.extrude(o, 0, .092, 'mt#6a3a1e', lm=0); k.extrude([(x * .985, z * .985) for x, z in o], .092, .096, 'gl#d98a2c', lm=40); k.cyl((.045, .0962, 0), (.045, .0968, 0), .05, 'mt#1c120c', n=26); k.cyl((.045, .096, 0), (.045, .0963, 0), .060, 'mt#5a3a20', n=26); k.box(-.15, .096, -.075, -.125, .104, .075, 'mt#2a1810', lm=0)
    k.box(.10, .080, -.028, .66, .104, .028, 'mt#3a2214', r=.004, lm=0); k.box(.66, .076, -.038, .84, .094, .038, 'mt#4a2a18', r=.004, lm=0); [k.box(.14 + .5 * (1 - .92 ** i) * 1.6, .104, -.026, .143 + .5 * (1 - .92 ** i) * 1.6, .1055, .026, 'steel', lm=0) for i in range(12)]; [k.cyl((-.137, .106, -.022 + i * .0088), (.70, .108, -.020 + i * .008), .0007, 'steel', n=3) for i in range(6)]; [k.cyl((.70 + i * .045, .085, s * .038), (.70 + i * .045, .085, s * .058), .006, 'steel', n=6) for i in range(3) for s in (-1, 1)]
def doll(k, g, h):
    cs = ('f2ecdc', 'e8b0b8', 'c8dcb8', 'f0d8a0', 'd8c8b8', 'b8d0e0', 'f0c8b0'); c = cs[g.integers(7)]; r = h * .3
    k.lathe([(r * .8, 0), (r * 1.1, h * .1), (r * .85, h * .35), (r * .4, h * .55)], 'gl#' + c, 12); k.ball(0, h * .72, 0, h * .25, 'gl#f0dcc4' if g.random() < .6 else 'gl#' + c, 12, 8); d = cs[g.integers(7)]; k.lathe([(h * .26, h * .74), (h * .2, h * .9), (1e-4, h)], 'gl#' + d, 12); [k.ball(s * r * .9, h * .38, r * .3, h * .08, 'gl#' + d, 7, 5) for s in (-1, 1)]
def pianoshelf(k, y):
    """dark red boards of uneven bays over the piano (video 1:36)"""
    m = 'shelfwood'; w, d, t = 1.86, .24, .022; b = lambda *q, **o: k.box(*q, m, r=.003, lm=50, **o); H = 1.06
    [b(x, 0, 0, x + t, H, d, grain='y') for x in (0, w - t)]; [b(t, yy, 0, w - t, yy + t, d, grain='x') for yy in (0, .3, H - t)]; b(t, .76, 0, w - t, .76 + t, d, grain='x'); b(.72, .32, 0, .72 + t, .56, d, grain='y'); b(.72, .55, 0, 1.36, .55 + t, d, grain='x'); b(1.36, .32, 0, 1.36 + t, .76, d, grain='y'); b(.62, 0, 0, .62 + t, .3, d, grain='y'); b(1.2, 0, 0, 1.2 + t, .3, d, grain='y')
    if y == '2008': return studyshelf(k)
    z = d - .02
    with k.at(.03, .782, z): bookrow(k, .8, .22, .16, 41, cs=['7fb4d0', '9fc8d8', '6aa0c0', 'c8dce4', 'e8e2d2', '8ab8a8'], thick=(.005, .01), lean=.0)
    with k.at(.86, .782, z): bookrow(k, .24, .22, .16, 42, cs=['c9a05a', 'b88a4a', 'e0c890', '8a5a2a'])
    with k.at(1.24, .782, .12): cup(k, .035, .07, 'd8b0a0')
    with k.at(1.42, .782, .12): vase(k, .1, .04, 'e8e2ea')
    with k.at(1.66, .782, .12): vase(k, .12, .045, 'c8a0a8'); flowers(k, ['d8a0b8', 'e8c8d0', 'b87a9a'], n=9, h=.12, sp=.08, y=.1, seed=6, leaf='5a7a4a')
    with k.at(.2, .322 + .16, .06, rx=-7): frame(k, .24, .32, 'print2', t=.03)
    with k.at(.06, .322, .17): doll(k, R(3), .16)
    with k.at(.38, .322, z): bookrow(k, .32, .2, .15, 43, cs=['e8d23a', '3a7a3a', 'f0ece0', '2a2a30', 'c8a23a', '8ab03a'])
    with k.at(.36, .54, .12): k.box(0, 0, -.08, .3, .02, .1, 'pa#f0e23a', lm=0)
    with k.at(.86, .322, .12): k.lathe([(.05, 0), (.075, .05), (.07, .07), (.05, .06)], 'gl#7a2a3a', 18); plant(k, R(9), .17, 26, '4a7a3a')
    with k.at(1.04, .322, .13): cup(k, .04, .06, 'dfe4e4')
    with k.at(1.2, .322 + .13, .08, rx=-6): frame(k, .2, .26, 'print1', mat='gl#1a1a1c', t=.035)
    with k.at(1.3, .322, .17): k.cyl((0, .035, -.01), (0, .035, .01), .034, 'gl#d8dce0', n=18)
    with k.at(1.4, .322, z): bookrow(k, .42, .28, .16, 44, cs=['3a6fa8', '2f5f98', 'e8e6dc', '4a7fb8', 'c8d4e0'], thick=(.012, .03), lean=.2)
    for i, (x, h, c) in enumerate(((.8, .14, 'pa#d8909a'), (1.0, .12, 'pa#b8c8a0'))):
        with k.at(x, .572, .12): doll(k, R(20 + i), h)
    with k.at(1.18, .572, .12): cup(k, .04, .09, '9fc89a')
    with k.at(.2, .022, .12): papers(k, .32, .21, .2, 16, 13, ('f3f1ea', 'e8eef2', 'dfe8f0', 'f0ece0'))
    g = R(23)
    for i in range(5):
        with k.at(.7 + i * .1, .022, .12 + g.uniform(-.03, .03)): doll(k, g, g.uniform(.08, .15))
    with k.at(1.42, .022 + .1, .08, rx=-8): frame(k, .26, .2, 'print3', mat='gl#c8a03a', t=.02)
    with k.at(1.7, .022, .12): doll(k, R(31), .17)
def piano(k, y):
    """the black Yamaha upright, 1.52 wide, under its fringed cover (photographs of 20/9/2009)"""
    b = 'gl#0a0a0c'; w = 1.52
    k.box(0, .12, .03, w, .62, .36, b, r=.004); k.box(.03, .05, .06, w - .03, .13, .34, b, lm=0); k.box(-.004, 0, .02, .05, .07, .6, b, r=.006); k.box(w - .05, 0, .02, w + .004, .07, .6, b, r=.006); k.box(0, .62, .03, w, 1.19, .34, b, r=.004); k.box(-.012, 1.19, .02, w + .012, 1.215, .365, b, r=.008)
    for x in (0, w - .05): k.box(x, .6, .3, x + .05, .78, .6, b, r=.012); k.box(x + .004, .07, .52, x + .046, .6, .565, b, r=.006)
    k.box(.05, .6, .32, w - .05, .66, .6, b, r=.004)
    lid = y != '2009'
    if lid: k.box(.05, .73, .32, w - .05, .748, .59, b, r=.006); k.box(.05, .66, .575, w - .05, .735, .595, b, r=.004)
    else: keys(k, .06, w - .06, .665, .4, .585); k.box(.05, .67, .32, w - .05, .7, .4, b, r=.004, lm=0); beam(k, (.05, .72, .385), (w - .05, .72, .385), .02, .008, 'brass', lm=0); k.quad((.05, .72, .39), (w - .05, .72, .39), (w - .05, .98, .35), (.05, .98, .35), b, lm=40)
    [k.box(w / 2 + x - .02, .04, .36, w / 2 + x + .02, .055, .47, 'brass', r=.006, lm=0) for x in (-.13, 0, .13)]
    # the cover: cream with leaves, its front edge in four scallops with a gold fringe
    top = 1.218; n = 66; sc = lambda u: .16 + .10 * np.abs(np.sin(np.clip(u, 0, 1) * 4 * math.pi)) ** .75
    k.sheet(lambda u, v: np.array([-.015 + u * (w + .03), 0 * u + top, .38 - v * .37]), 20, 6, 'jacquard', lm=60)
    k.sheet(lambda u, v: np.array([-.015 + u * (w + .03), top - (1 - v) * sc(u), .384 + .012 * np.sin(u * 50) * (1 - v) + .006]), n, 7, 'jacquard', lm=60); g = np.linspace(0, 1, 230)
    for u in g: s = sc(u); x = -.015 + u * (w + .03); k.box(x, top - s - .035, .388, x + .0045, top - s, .391, 'cl#d9b765', lm=0, skip='xXzy')
    k.sheet(lambda u, v: np.array([-.017 - .006 * np.sin(u * 20), top - (1 - v) * (.2 + .05 * np.sin(u * 3)), .01 + (u) * .375]), 14, 6, 'jacquard', lm=40, two=True); k.sheet(lambda u, v: np.array([0 * u + w + .017, top - (1 - v) * .2, .385 - u * .375]), 8, 4, 'jacquard', lm=30, two=True)
    with k.at(.2, top + .002, .2, ry=4): papers(k, .3, .24, .1, 5, 4, ('2f4f8a', 'c83a7a', '1f3f7a', 'c8285a', '2a5a8a')) if y == '2013' else None
    if y == '2009':                                                                    # the little glass piano on its blue foot beside the roses
        with k.at(.30, top + .002, .2, ry=16): [k.ball(-.045 + i * .03, .022, 0, .02, 'gl#2f7fc0', 10, 7) for i in range(4)]; k.box(-.07, .042, -.03, .07, .048, .03, 'cup', lm=0); k.box(-.06, .048, -.025, .05, .085, .02, 'cup', lm=0); k.box(-.06, .085, -.027, .055, .14, -.022, 'cup', lm=0)
    with k.at(.62, top + .002, .2): k.lathe([(.05, 0), (.075, .06), (.085, .1), (.07, .15), (.075, .16), (.07, .16), (.06, .14)], 'gl#8ab03a', 20); [k.sheet(lambda u, v, a=a: np.array([(.0865) * np.cos(-(a + (u - .5) * .4)) * np.sin(.5 + v * 1.9) ** .6, .01 + .14 * v, (.0865) * np.sin(-(a + (u - .5) * .4)) * np.sin(.5 + v * 1.9) ** .6]), 5, 8, 'gl#4a4048', lm=0) for a in np.arange(5) * 1.2566]; flowers(k, ['8a4a8a', 'b07ac0', '6a2f5a', 'c8a0d8', 'd8c890'], n=26, h=.17, sp=.16, y=.13, seed=9, r=.026, leaf='5a8a3a')
    if y == '2013':                                                                   # dolls wrapped in clear film at the far end, a red bag
        for x, z in ((1.2, .47), (1.32, .5), (1.42, .45)):
            with k.at(x, .75, z): k.lathe([(.05, 0), (.06, .05), (.045, .14), (.03, .2), (1e-4, .24)], 'cup', 14); doll(k, R(int(x * 100)), .15)
    k.solid((0, 0, 0), (w, 1.25, .6))
    with k.at(.78, 0, .95): pianostool(k)
def keys(k, x0, x1, y, z0, z1):
    n = 52; w = (x1 - x0) / n
    for i in range(n): k.box(x0 + i * w + .0006, y, z0, x0 + (i + 1) * w - .0006, y + .018, z1, 'gl#f0eee4', skip='yz', lm=0)
    for i in range(n - 1):
        if (i + 5) % 7 in (0, 1, 3, 4, 5): k.box(x0 + (i + .68) * w, y + .018, z0, x0 + (i + 1.32) * w, y + .03, z0 + .105, 'gl#0c0c0e', skip='yz', lm=0)
def pianostool(k):
    b = 'gl#0c0c0e'; W, Dp, H = .56, .34, .5
    for x in (-1, 1):
        for z in (-1, 1): beam(k, (x * (W / 2 - .04), H - .12, z * (Dp / 2 - .04)), (x * (W / 2 - .03), 0, z * (Dp / 2 - .03)), .036, .036, b, up=(0, 0, 1), r=.004)
    k.box(-W / 2 + .01, H - .13, -Dp / 2 + .01, W / 2 - .01, H - .07, Dp / 2 - .01, b, r=.004); bt = [(-.17, -.07), (0, -.07), (.17, -.07), (-.17, .07), (0, .07), (.17, .07)]
    def S(u, v):
        x, z = (u - .5) * W, -(v - .5) * Dp; e = np.clip(np.minimum(np.minimum(u, 1 - u) * W, np.minimum(v, 1 - v) * Dp) / .03, 0, 1); h = H - .07 + .06 * e ** .4
        for bx, bz in bt: h = h - .02 * np.exp(-((x - bx) ** 2 + (z - bz) ** 2) / .0006)
        return np.array([x, h, z])
    k.sheet(S, 44, 28, 'leather', lm=0); [k.ball(x, H - .03, z, .009, b, 8, 4) for x, z in bt]; k.solid((-W / 2, 0, -Dp / 2), (W / 2, H, Dp / 2))
def foldtable(k, x, z):
    """a small folding table, a pale board on crossed steel legs"""
    with k.at(x, 0, z, ry=90): k.box(-.46, .685, -.24, .46, .705, .24, 'pine', r=.008, grain='x'); [k.tube([(-.4, .0, s * .2), (.0, .35, s * .19), (.4, .68, s * .18)], .009, 'chrome', n=8) for s in (-1, 1)]; [k.tube([(.4, .0, s * .17), (0, .35, s * .17), (-.4, .68, s * .17)], .009, 'chrome', n=8) for s in (-1, 1)]; [k.cyl((q, h, -.2), (q, h, .2), .009, 'chrome', n=8) for q, h in ((-.4, .01), (.4, .01))]; k.solid((-.46, 0, -.24), (.46, .7, .24))
    with k.at(x + .03, .706, z + .22, ry=84): k.box(-.15, 0, -.1, .15, .004, .1, 'pa#dfe9f2', lm=0)
def tabi(k):
    """the tower of plastic drawers with grey flowers: its own x runs west from its east end"""
    w, d, H = .62, .42, 1.86; k.box(0, .04, 0, w, H, d - .02, 'pl#e6e8e6', r=.01); k.box(.02, 0, .03, w - .02, .04, d - .05, 'pl#c8cac8', lm=0); n = 7; h = (H - .07) / n
    for i in range(n):
        y0 = .05 + i * h
        for a, b in (((.008, .235), (.24, w - .008)) if i == n - 1 else ((.008, w - .008),)):
            k.box(a, y0, d - .02, b, y0 + h - .008, d + .012, 'pl#f1f2f0', r=.006, lm=0); k.quad((a + .012, y0 + .012, d + .0128), (b - .012, y0 + .012, d + .0128), (b - .012, y0 + h - .02, d + .0128), (a + .012, y0 + h - .02, d + .0128), 'tabi', lm=30); c = (a + b) / 2; k.tube([(c - .045, y0 + h * .5, d + .012), (c - .03, y0 + h * .5 - .008, d + .034), (c + .03, y0 + h * .5 - .008, d + .034), (c + .045, y0 + h * .5, d + .012)], .006, 'chrome', n=8)
    [k.box(w, y, .03, w + .004, y + .006, d - .05, 'pl#cdd0ce', lm=0) for y in np.arange(.08, H, .045)]
    with k.at(.24, H, .2): k.lathe([(.11, 0), (.14, .05), (.145, .1), (.13, .18), (.115, .2), (1e-4, .2)], 'mah', 24)
    k.cyl((.44, H + .06, .02), (.5, H + .06, .4), .055, 'mt#5a5f56', n=18)
    with k.at(.3, 1.18, d + .03): k.tube([(0, 0, 0), (.03, -.05, .01), (.1, -.16, .0), (.04, -.2, .01), (-.02, -.1, 0), (.0, 0, 0)], .006, 'mt#d83a6a', n=6)
    k.solid((0, 0, 0), (w, H, d))
def herdesk(k):
    """his sister's desk of pale wood, piled with papers, notes stuck on the wall over it (video 1:14, 1:22)"""
    m = 'pine'; w, d, h = .94, .52, .74; k.box(0, h - .025, 0, w, h, d, m, r=.006, grain='x'); k.box(.02, h - .12, .03, w - .02, h - .025, d - .03, m, grain='x', lm=40, skip='Y'); k.box(.04, .1, .03, .34, h - .12, d - .03, m, r=.004, grain='y'); k.box(.05, .11, d - .03, .33, h - .13, d - .015, m, r=.005, grain='y'); k.ball(.3, .5, d - .008, .012, 'brass', 8, 5)
    [k.box(x, 0, z, x + .045, .12 if x < .3 else h - .12, z + .045, m, lm=0) for x in (.04, .3, w - .07) for z in (.04, d - .08)]
    for x, z, a, hh, s in ((.72, .22, 5, .2, 3), (.46, .2, -8, .1, 5), (.2, .3, 10, .06, 7), (.6, .4, 20, .03, 9), (.34, .4, -14, .02, 11)):
        with k.at(x, h, z, ry=a): papers(k, .3, .22, hh, 3 + int(hh * 50), s, ('f3f1ea', 'e8eef2', 'dfe8f0', 'f0e8d8', 'c8d8e8', 'e8d8dc'))
    with k.at(.1, h, .1): k.lathe([(.05, 0), (.052, .01), (.012, .02), (.01, .3)], 'pl#5a5e64', 14); beam(k, (0, .3, 0), (.12, .46, .1), .02, .012, 'pl#5a5e64', lm=0); beam(k, (.1, .46, .09), (.28, .42, .14), .06, .03, 'pl#4a4e54', lm=0)
    with k.at(.84, h, .08): cup(k, .035, .1, '3a7fb8'); [k.cyl((0, .03, 0), (x, .17, z), .003, 'mt#' + c, n=5) for x, z, c in ((.02, .01, 'c83a2a'), (-.02, .01, '2a2a2c'), (.01, -.01, '3a5ab8'), (-.01, .02, 'e8b83a'))]
    g = R(2)
    for i in range(8):
        with k.at(.12 + (i % 4) * .22 + g.uniform(-.03, .03), 1.12 + (i // 4) * .2 + g.uniform(-.03, .03), .002, rz=g.uniform(-6, 6)): k.box(-.036, -.036, 0, .036, .036, .001, 'pa#' + ('8ac8e8', 'f0e06a', '8ac8e8', 'f0b0c0')[i % 4], skip='z', lm=0)
    with k.at(.14, 1.55, .004, rz=4): k.box(-.012, -.22, 0, .012, .1, .012, 'mt#e0a0a0', lm=0); k.ball(0, .12, .01, .03, 'brass', 10, 6); k.box(-.05, -.27, 0, .05, -.22, .01, 'mt#3a3a40', lm=0); k.box(-.012, .14, 0, .012, .2, .01, 'mt#e8e0d0', lm=0)
    k.solid((0, 0, 0), (w, h, d))
def herbed(k, y='2013'):
    """her bed along the wardrobes: a pale frame on turned feet, the dark-green flowered mattress"""
    x0, x1, z0, z1 = 6.82, 7.84, 4.02, 6.06; m = 'honey'
    k.box(x0, .16, z0, x1, .32, z1, m, r=.006, grain='z'); [k.cyl((x, 0, z), (x, .17, z), .024, m, r1=.034, n=12) for x in (x0 + .05, x1 - .05) for z in (z0 + .05, z1 - .06)]; k.box(x0, .16, z1 - .035, x1, .82, z1, m, r=.01, grain='x')
    k.sheet(lambda u, v: np.array([x0 + .015 + u * (x1 - x0 - .03), .32 + .13 * np.clip(np.minimum(np.minimum(u, 1 - u) * 26, np.minimum(v, 1 - v) * 50), 0, 1) ** .35 + .004 * np.sin(u * 7 + v * 11), z1 - .05 - v * (z1 - z0 - .07)]), 20, 34, 'greenfl' if y in ('2012', '2013') else 'bluefl', lm=70); k.solid((x0, 0, z0), (x1, .45, z1))
    if y == '2012':
        with k.at(7.20, .452, 4.62, ry=64): guitar(k)
    if y in ('2008', '2009'):
        with k.at(7.34, .45, 5.35, ry=-3): k.sheet(lambda u, v: np.array([(u - .5) * .78, .07 * np.clip(np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 14, 0, 1) ** .4 + .006 * np.sin(u * 15) * np.cos(v * 9), -(v - .5) * .34]), 18, 8, 'mauve' if y == '2009' else 'cl#c8a8b8', lm=0)
    g = R(3)
    if y == '2013':
        for x, z, a, w_, d_, c in ((7.36, 4.75, 12, .42, .34, 'c8386a'), (7.5, 4.98, -20, .4, .36, 'e0c8d0'), (7.3, 5.15, 8, .44, .3, 'd8b0c0'), (7.55, 4.6, 30, .3, .26, 'e8e2d8')):
            with k.at(x, .448, z, ry=a): k.sheet(lambda u, v: np.array([(u - .5) * w_, .035 * (np.sin(u * math.pi) * np.sin(v * math.pi)) ** .3 + .012 * np.sin(u * 13 + z * 9) * np.cos(v * 11), -(v - .5) * d_]), 14, 12, 'cl#' + c, lm=0)
    with k.at(7.33, .45, 5.74, ry=3): pillow(k, .6, .38, .13, 'bluefl' if y in ('2012', '2013') else 'yellowfl')
def parents(k, y='2013'):
    X0, Z0, X1, Z1 = D.PAR; m = 'cab'; nx, nz0, _, nz1 = D.NIC
    # in the niche: open shelves of bedding at the north end, the two-door wardrobe south of them (video 4:43)
    fx = 6.38; H = 2.42; za, zb = .76, 1.76
    with west(k, nx + .005, zb):                                                       # its own x runs north, z to the east
        d = fx - nx - .005; L = zb - za; k.box(0, 0, 0, .02, H, d - .02, m, grain='y'); k.box(L - .02, 0, 0, L, H, d - .02, m, grain='y'); k.box(0, H, 0, zb, H + .03, d + .01, m, r=.008, grain='x'); k.box(.02, 0, .0, L - .02, .07, d - .03, 'trim', lm=20)
        for a, b, h in ((0, L / 2, 1), (L / 2, L, -1)): louvredoor(k, a + .003, b - .003, .075, 1.98, d - .02, h); k.box(a + .004, 2.0, d - .02, b - .004, H - .01, d - .002, m, r=.004, grain='x')
        k.box(.02, .07, .0, L - .02, H, .008, m, skip='z', lm=30)
        # the open part
        k.box(L, 0, 0, zb, H, .012, m, skip='z', grain='x', lm=40); k.box(zb - .02, 0, 0, zb, H, d - .04, m, grain='y')
        for yy in (.06, .5, .95, 1.4, 1.85): k.box(L, yy - .02, .012, zb - .02, yy, d - .05, m, r=.003, grain='x')
        g = R(14)
        for yy, n in ((.06, 5), (.5, 6), (.95, 6), (1.4, 5), (1.85, 4)):
            for i in range(n):
                w_, h_, d_ = g.uniform(.2, .34), g.uniform(.08, .17), g.uniform(.25, .36); x = L + .06 + (i % 3) * .21 + g.uniform(-.02, .04); y_ = yy + (i // 3) * .13; c = ('e8e4dc', '5a5e68', 'c8b8b0', '3a3f48', 'd8c8d0', '7a8a9a', 'b0a89a')[g.integers(7)]; s = g.uniform(0, 6)
                with k.at(min(x, zb - .16), y_, .25): k.sheet(lambda u, v: np.array([w_ / 2 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .35 * (1 + .07 * np.sin(u * 19 + s)), h_ * np.sin(v * 1.5) * (1 + .1 * np.sin(u * 13 + s)), d_ / 2 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .35]), 18, 7, 'cl#' + c, lm=0)
        k.solid((0, 0, 0), (zb, 2.2, d))
    # the bed, its head to the north wall, a board of the same wood behind it running on to a post
    bx0, bx1, bz1 = 6.66, 8.26, 2.08; bh = .47; bm = 'bedwood'
    k.box(bx0 - .03, .04, .08, bx1 + .03, .3, bz1 + .02, bm, r=.006, grain='z'); k.box(bx0 + .06, 0, .15, bx1 - .06, .04, bz1 - .1, 'dark', lm=0); k.sheet(lambda u, v: np.array([bx0 + u * (bx1 - bx0), .3 + (bh - .3) * np.clip(np.minimum(np.minimum(u, 1 - u) * 34, np.minimum(v, 1 - v) * 42), 0, 1) ** .35 + .004 * np.sin(u * 8 + v * 13), bz1 - v * (bz1 - .1)]), 26, 32, 'mauve', lm=80); k.solid((bx0, 0, 0), (bx1, .5, bz1))
    k.box(bx0 - .06, .3, .0, bx1 + .02, .94, .035, bm, r=.006, grain='x'); k.box(bx0 - .07, .94, 0, bx1 + .02, .985, .06, m, r=.008, grain='x'); [field(k, rect(bx0 - .02 + i * .53, .52, bx0 + .47 + i * .53, .9), [(0, .035), (.006, .041), (.02, .037), (.03, .037)], bm, lm=0) for i in range(3)]
    k.box(bx1 + .02, 0, .0, bx1 + .17, 2.12, .05, m, r=.006, grain='y')
    with k.at(7.3, bh, .52, ry=6): roll(k, .95, .15, 'greenfl', 9)
    with k.at(7.0, bh, .98, ry=-12): k.box(-.2, 0, -.13, .2, .02, .13, 'cl#1b1f2a', lm=0)
    with k.at(7.72, bh + .28, .24, rx=52, ry=-4): pillow(k, .52, .4, .13, 'cl#e6e9ec')
    with k.at(7.86, bh, .72, ry=24): k.sheet(lambda u, v: np.array([.4 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .05 * np.sin(u * 25) + .03 * np.sin(u * 44)), .15 * np.sin(v * 1.5) ** .7 * (1 + .13 * np.sin(u * 12 + 1) + .07 * np.sin(u * 31 + v * 9)), .33 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .06 * np.sin(u * 19) + .04 * np.sin(u * 38))]), 56, 14, 'cl#f0f1f0', lm=0)
    with k.at(7.82, bh + .16, .84, ry=24, rx=10): k.sheet(lambda u, v: np.array([(u - .5) * .46, .035 * np.sin(u * math.pi) ** .4 + .008 * np.sin(u * 17), -(v - .5) * .34]), 14, 10, 'yellowfl', lm=0)
    with k.at(7.86, bh + .2, .6, ry=20, rx=14): pillow(k, .5, .36, .1, 'cl#dfe6ee')
    # beside it the low cabinet with the telephone and the lamp, then the dresser under the wall cupboards
    k.box(8.46, .05, .02, 8.9, .5, .44, m, r=.004, grain='y'); k.box(8.45, .5, .01, 8.91, .525, .46, bm, r=.006, grain='x'); [k.box(8.47 + i * .215, .07, .44, 8.675 + i * .215, .48, .456, m, r=.005, grain='y') for i in range(2)]; [k.box(x, .22, .456, x + .02, .36, .475, 'steel', r=.004, lm=0) for x in (8.645, 8.695)]
    with k.at(8.62, .525, .26, ry=-20): k.box(-.09, 0, -.1, .09, .04, .1, 'pl#eceae0', r=.012); k.box(-.085, .04, -.1, -.035, .07, .1, 'pl#f1efe6', r=.015); [k.box(-.005 + i * .026, .04, -.04 + j * .026, .013 + i * .026, .046, -.024 + j * .026, 'pl#fbfaf4', r=.002, lm=0) for i in range(3) for j in range(4)]
    k.tube([(8.55 + .012 * math.cos(q), .53 - .1 * t, .4 + .05 * t + .012 * math.sin(q)) for q, t in zip(np.linspace(0, 50, 110), np.linspace(0, 1, 110))], .0028, 'pl#eceae0', n=4)
    with k.at(8.55, .525, .13): k.lathe([(.075, 0), (.078, .012), (.03, .02), (.014, .03), (.012, .2)], 'pl#6a6e74', 18); beam(k, (0, .2, 0), (-.02, .42, .05), .06, .03, 'pl#6a6e74', up=(0, 0, 1), r=.008, lm=0)
    dx0, dx1 = 8.92, 9.62; k.box(dx0, .72, .02, dx1, .75, .5, m, r=.006, grain='x'); k.box(dx0, .0, .03, dx0 + .02, .72, .48, m, grain='y'); k.box(dx1 - .02, 0, .03, dx1, .72, .48, m, grain='y'); k.box(dx0 + .02, .56, .03, dx1 - .02, .72, .47, m, grain='x', lm=40); [k.box(dx0 + .03 + i * .325, .58, .47, dx0 + .345 + i * .325, .705, .485, m, r=.004, grain='x') for i in range(2)]
    g = R(8)
    for i, (x, z, w_, h_, d_, c) in enumerate(((8.98, .2, .1, .14, .07, 'e8c23a'), (9.06, .12, .08, .2, .06, '3a7fb8'), (9.14, .24, .12, .1, .09, '6ab8d8'), (9.25, .14, .1, .16, .08, 'e8e2d8'), (9.34, .26, .13, .09, .1, '7ab04a'), (9.44, .15, .09, .19, .06, 'c8704a'), (9.52, .28, .1, .1, .08, '4a5a3a'), (9.02, .36, .12, .05, .1, 'f0e8d8'), (9.2, .38, .14, .04, .1, 'd84a5a'))):
        with k.at(x, .75, z, ry=g.uniform(-20, 20)): box(k, w_, h_, d_, c, mat='mt')
    with k.at(9.55, .75, .16): k.ball(0, .11, 0, .1, 'cl#e889b0', 14, 9); k.ball(0, .26, .01, .07, 'cl#e889b0', 14, 9); [k.ball(s * .05, .32, 0, .025, 'cl#e889b0', 8, 5) for s in (-1, 1)]
    k.solid((8.45, 0, 0), (dx1, .8, .5))
    # the wall cupboards with their rounded open end
    a, b, y0, y1, d = 8.62, 9.72, 1.5, 2.14, .34; k.box(a, y0, 0, b, y1, d - .02, m, r=.004, grain='x'); [k.box(a + .004 + i * .275, y0 + .004, d - .02, a + .271 + i * .275, y1 - .004, d, m, r=.004, grain='y') for i in range(4)]; [k.box(a + .245 + i * .55 + s * .05, y0 + .05, d, a + .265 + i * .55 + s * .05, y0 + .17, d + .02, 'steel', r=.004, lm=0) for i in range(2) for s in (0, 1)]
    q = [(a, 0)] + [(a - .2 * math.sin(t), (d - .02) * math.cos(t)) for t in np.linspace(math.pi / 2, 0, 9)]
    for yy in (y0, y0 + .3, y1 - .02): k.extrude(q, yy, yy + .02, m, lm=40, bottom=True)
    k.box(a - .2, y0, 0, a, y1, .01, m, skip='z', grain='y', lm=30)
    with k.at(a - .08, y0 + .02, .13): k.lathe([(.03, 0), (.04, .03), (.035, .07), (.03, .07)], 'gl#1d1c22', 14); flowers(k, ['d84a7a', 'e87a9a'], n=6, h=.16, sp=.05, y=.05, seed=2)
    with k.at(a - .08, y0 + .32, .12): box(k, .12, .03, .16, '5a4a6a')
    for i, c in enumerate(('5a4a42', 'b8a88a', 'c8c0a8', '8a8078')):
        with k.at(a + .2 + i * .22, y0 - .02, d - .06, ry=10 * (i - 1)): hanger(k, c)
    # the fan, a stool with a cloth, before the balcony door; its long curtain, the window's
    with k.at(9.62, 0, .78, ry=-150): standfan(k, .84, 'c8c0d4', 'd0c8dc', 'b8a8d0', .17, move='fan3', base=.16)
    with k.at(9.98, 0, .62): stool(k, .32, .44, 'chairdark'); k.box(-.15, .44, -.14, .14, .455, .13, 'cl#7a948c', r=.005, lm=0)
    with east(k, X1, 0):
        k.cyl((.02, 2.3, .1), (2.78, 2.3, .1), .014, 'steel', n=10); c = 'goldleaf'
        with k.at(0, 0, .1): curtain(k, .03, .78, .05, 2.28, c, 8, .045, 21, 70); curtain(k, 1.28, 2.5, .05, 2.28, c, 13, .045, 23, 70)
    # the desk on the south wall by the window, the old computer on it
    with south(k, 9.72, Z1):                                                           # its own x runs west
        w, d, h = 1.32, .6, .76; k.box(0, h - .028, 0, w, h, d, m, r=.007, grain='x'); k.box(w - .025, 0, .02, w, h - .028, d - .02, m, grain='y'); k.box(0, 0, .02, .025, h - .028, d - .02, m, grain='y'); k.box(.025, .3, .02, w - .025, h - .028, .035, m, lm=30, grain='x'); k.box(w - .42, .06, .04, w - .025, h - .03, d - .03, m, grain='y'); [k.box(w - .415, .08 + i * .21, d - .03, w - .03, .28 + i * .21, d - .014, m, r=.004, grain='x') for i in range(3)]
        with k.at(.62, h, .2, ry=6): lcd(k)
        for x in (.3, .9):
            with k.at(x, h, .14): k.box(-.05, 0, -.06, .05, .2, .06, 'pl#1b1b1e', r=.008)
        with k.at(.62, h, .42): k.box(-.22, 0, -.07, .22, .02, .07, 'pl#1a1a1d', r=.006); [k.box(-.21 + i * .028, .02, -.055 + j * .026, -.186 + i * .028, .026, -.033 + j * .026, 'pl#2a2a2e', lm=0) for i in range(15) for j in range(4)]
        with k.at(.98, h, .44): k.sheet(lambda u, v: np.array([.03 * np.cos(-u * 6.283) * np.cos(v * 1.5), .03 * np.sin(v * 1.5) + .001, .05 * np.sin(-u * 6.283) * np.cos(v * 1.5)]), 16, 6, 'gl#141416', lm=0)
        with k.at(1.12, h, .16): k.box(-.05, 0, -.04, .05, .17, .04, 'mt#d8682a', r=.012); k.cyl((0, .1, .038), (0, .1, .042), .035, 'gl#f0eee6', n=18)
        with k.at(.16, h, .36): basin(k, .18, .12, .09, 'e8eae6'); [k.box(-.06 + i * .03, .02, -.03, -.04 + i * .03, .16 - .02 * i, .02, 'pl#' + c, lm=0) for i, c in enumerate(('6ab84a', '2a2a2c', 'c8c8c4', '5a9a3a'))]
        with k.at(1.16, h, .42, ry=12): papers(k, .2, .14, .008, 3, 6)
        k.solid((0, 0, 0), (w, h, d))
    with k.at(8.62, 0, 2.02, ry=0): chair(k, 'chairdark')
    with k.at(8.62, .62, 1.79): cloth_over(k, .38, .36, 'cl#eceef0')
    # on the south wall: the calendar with a cloth hung over it, coats on hooks by the door
    with south(k, 7.75, Z1, 1.62): k.box(-.13, 0, 0, .13, .4, .008, 'pa#f0eee8', lm=40); k.sheet(lambda u, v: np.array([(u - .5) * .3 - .03, .1 + .34 * v, .03 + .015 * np.sin(u * 17)]), 14, 6, 'cl#3a9aa8', two=True, lm=0)
    with south(k, 7.02, D.D2[1] - .09, 0):                                              # on the inner side of the open door
        for i, (c, h, w_) in enumerate((('eef0f0', .82, .36), ('6a7270', .78, .34), ('7a68a8', .5, .3), ('8ac23a', .62, .28))):
            with k.at(.06 + i * .15, 1.84, .07 + .035 * (i % 2)): shirt(k, 'cl#' + c, w_, h)
    with south(k, 6.62, Z1, 1.28): switch(k, .12, .075, 2)
    with south(k, 8.2, Z1, 2.3): tubelamp(k, 1.23, on='tubep')
def louvredoor(k, x0, x1, y0, y1, z, hand, m='cab'):
    """a wardrobe door with a plain panel above and slats below"""
    f = .06; t = .02; b = lambda *q, **o: k.box(*q, m, r=.003, **o); b(x0, y0, z, x0 + f, y1, z + t, grain='y'); b(x1 - f, y0, z, x1, y1, z + t, grain='y'); ys = y0 + (y1 - y0) * .22; [b(x0 + f, q, z, x1 - f, q + f, z + t, grain='x') for q in (y0, ys, y1 - f)]
    field(k, rect(x0 + f, ys + f, x1 - f, y1 - f), [(0, z + .008), (.004, z + .006), (.02, z + .008)], 'bedwood'); k.box(x0 + f, y0 + f, z, x1 - f, ys, z + .004, m, skip='z', lm=0)
    for y in np.arange(y0 + f + .01, ys - .006, .022): beam(k, (x0 + f, y, z + .011), (x1 - f, y, z + .011), .019, .005, m, up=(0, .8, -.6), lm=0)
    hx = x1 - .03 if hand > 0 else x0 + .03; k.box(hx - .008, 1.0, z + t, hx + .008, 1.16, z + t + .02, 'steel', r=.004, lm=0)
def lcd(k, w=.41, h=.33):
    k.box(-.1, 0, -.08, .1, .012, .08, 'pl#17171a', r=.005); k.box(-.03, .01, -.03, .03, .16, -.01, 'pl#17171a', r=.004, lm=0); k.box(-w / 2, .08, -.03, w / 2, .08 + h, .02, 'pl#141416', r=.01); k.quad((-w / 2 + .018, .1, .0212), (w / 2 - .018, .1, .0212), (w / 2 - .018, .06 + h, .0212), (-w / 2 + .018, .06 + h, .0212), 'screenoff', lm=0)
from outside import plant, hanger
