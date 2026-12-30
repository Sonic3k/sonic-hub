"""The grandmother's room as two photographs of 15 February 2018 have it, taken from the bed toward the south-west corner: the wardrobe of two doors, the low cabinet and all that stands in it, on it and under it, the bent armchair, the pillar with a chair folded against it.
The places the camera stood in were solved with the rings of the floor (40 cm) and the edges of the wardrobe and the cabinet; every piece was then measured on its own plane. Numbers are the house's own (x east, z away from the street, y from this floor); k is that room's, DX west and DZ north of them."""
from house_flowers import *
from house_dining import plasticbag
M.update(veneer18=dict(map='veneer18', color='#b99a88', tile=[1, 1], clamp=True, rough=.26), flame18=dict(map='flame18', color='#a48e86', tile=[1, 1], clamp=True, rough=.24), oldbrown=dict(map='mahogany', color='#7f7068', tile=[1.2, .6], rough=.30), thickbag=dict(color='#ffffff', rough=.34, two=True, thin=.4), greytweed=dict(map='finetweed', color='#ffffff', tile=[.24, .24], rough=1.), birch18=dict(map='birch', color='#ffffff', tile=[1.2, .6], rough=.36))
DX, DZ = .20, 1.67; WALL = -1.48
def back(k, z, y=0.): return k.at(WALL - DX, y, z - DZ, ry=90)                            # with its back to the west wall, at z; its own x runs north, its own z out of the wall
def at_(k, x, y, z, **o): return k.at(x - DX, y, z - DZ, **o)
def wardrobe18(k):
    """two doors in a frame, veneer in upright bands turned about the seam, a cornice of three steps; a strip of pale wood for a handle and a black shawl hung from it"""
    w, d, h = 1.328, .571, 1.76; a = w / 2; m = 'oldbrown'; V = lambda x0, y0, x1, y1, z, u0, u1: k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'veneer18', [[u0, 0], [u1, 0], [u1, 1], [u0, 1]], 40)
    k.box(-a, .07, 0, a, 1.715, d - .020, m, lm=30, grain='y'); k.box(-a + .03, 0, .02, a - .03, .07, d - .05, m, lm=0)
    for x0, x1, u0, u1 in ((-a, .021, 0., .355), (.021, a, .355, .70)):
        k.box(x0, .07, d - .020, x1, 1.715, d - .004, m, lm=0, grain='y'); V(x0 + .030, .105, x1 - .030, 1.685, d - .0005, u0, u1); [k.box(*v, 'mt#5c4030', lm=0) for v in ((x0 + .026, .10, d - .004, x0 + .030, 1.69, d + .001), (x1 - .030, .10, d - .004, x1 - .026, 1.69, d + .001), (x0 + .026, 1.685, d - .004, x1 - .026, 1.690, d + .001), (x0 + .026, .10, d - .004, x1 - .026, .105, d + .001))]
    k.quad((a + .0006, .07, d - .02), (a + .0006, .07, .0), (a + .0006, 1.715, .0), (a + .0006, 1.715, d - .02), 'veneer18', [[.70, 0], [1, 0], [1, 1], [.70, 1]], 40)
    for y0, y1, o in ((1.705, 1.722, .008), (1.722, 1.742, .018), (1.742, 1.760, .028)): k.box(-a - o, y0, 0, a + o, y1, d + o, m, r=.003, lm=0, grain='x')
    k.box(.026, .950, d, .040, 1.253, d + .024, 'pl#d9b27a', r=.002, lm=0); [k.box(.040, y, d, .049, y + .035, d + .006, 'pl#c9a268', lm=0) for y in (.985, 1.185)]; k.cyl((.010, .905, d - .002), (.010, .905, d + .003), .011, 'mt#5a4632', n=14); k.cyl((.010, .905, d + .003), (.010, .905, d + .0045), .004, 'black', n=8)
    u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 15)); g = rng(4); W_ = np.interp(v, [0, .12, .5, .8, 1.], [.045, .10, .20, .265, .19]); x = .026 - .006 - u * W_; y = 1.262 - v * .476 - .05 * u * (v > .7) * (v - .7) / .3; z = d + .012 + .030 * np.sin(u * 3.14) * (.5 + .5 * v) + .006 * np.sin(v * 31 + u * 4) * (u > .1); k.net(np.stack([x, y, z], 2), 'cl#101113', lm=0, two=True); k.solid((-a, 0, 0), (a, h, d))
def puffed(k, c, r, mat, seed, ry=0, n=(26, 14)):
    """a bag of thin plastic, full of air and soft things, lying: swollen, drawn into folds, flat underneath"""
    g = rng(seed); ph = g.uniform(0, 6.28, 6)
    with k.at(*c, ry=ry): a, b = np.meshgrid(np.linspace(0, 6.28319, n[0]), np.linspace(-1.5708, 1.5708, n[1])); f = 1 + .055 * np.sin(a * 3 + ph[0] + b * 2) + .045 * np.sin(a * 7 + ph[1] - b * 5) * np.cos(b) + .035 * np.sin(a * 11 + b * 9 + ph[2]) * np.cos(b) + .05 * np.sin(b * 6 + ph[3]); y = np.sin(b); q = np.clip(np.cos(b), 0, 1) ** .8; k.net(np.stack([np.cos(a) * q * r[0] * f, np.where(y < 0, y * .45, y) * r[1] * f, -np.sin(a) * q * r[2] * f], 2), mat, lm=0, two=True)
def ontop18(k):
    """on the wardrobe, 1.76 up: a black case under sheets of greyish plastic, a green bag with a red knot, tubes of paper in film. Own x north, z out of the wall"""
    k.box(-.65, 0, .10, -.02, .235, .54, 'cl#17181a', r=.03); [k.box(-.40 + i * .10, .09, .54, -.385 + i * .10, .13, .546, 'black', lm=0) for i in range(3)]
    for c, r, m, sd, ry in (((-.50, .275, .34), (.19, .110, .25), '8d8577', 11, 10), ((-.27, .265, .33), (.20, .100, .24), '7f776a', 12, -14), ((-.02, .205, .27), (.21, .085, .20), '968d7e', 13, 6), ((-.13, .16, .50), (.11, .120, .055), '8a8274', 14, 0)): puffed(k, c, r, 'thickbag#' + m, sd, ry)
    k.tube([(-.24, .345, .36), (-.21, .372, .38), (-.18, .350, .40)], .006, 'black', n=5)
    with k.at(.12, .0, .43, ry=-6): L = np.linspace(0, 1, 13); g = rng(6); S = np.array([(-.30 + .66 * t, .062 + .012 * math.sin(t * 9), .02 * math.sin(t * 5)) for t in L]); r = np.interp(L, [0, .08, .3, .6, .9, 1], [.02, .055, .075, .062, .040, .012]); a = np.linspace(0, 6.283, 15); k.net(np.array([[p + [0, max(-.060, math.cos(q) * rr * .85), math.sin(q) * rr * 1.2] + g.normal(0, .004, 3) for q in a] for p, rr in zip(S, r)]), 'thickbag#5fae78', lm=0, two=True)
    with k.at(-.20, .05, .47, ry=12, rz=20): k.box(-.05, -.03, -.03, .05, .04, .03, 'thickbag#e0482e', r=.02, lm=0)
    with k.at(.03, .11, .44): TO.ell(k, (0, 0, 0), (.035, .040, .030), 'thickbag#dfe6dc', 9, 6)
    for i, (x, z, r, c) in enumerate(((.36, .16, .030, 'b8ac96'), (.38, .24, .032, 'a89c86'), (.40, .32, .028, 'c4baa6'), (.40, .39, .030, 'b0a48e'), (.42, .20, .028, 'cfc6b2'))): y = .034 + (.055 if i == 4 else 0); k.cyl((x - .16, y, z), (x + .20, y + .004, z + .02), r, 'thickbag#' + c, n=11); k.cyl((x + .10, y, z + .012), (x + .13, y, z + .014), r * 1.07, 'thickbag#e6ddc8', n=11)
def bulbleg(k, x, z, h=.137, m='oldbrown'):
    with k.at(x, 0, z): k.lathe([(.001, 0), (.020, 0), (.026, .008), (.028, .020), (.024, .030), (.017, .036), (.027, .046), (.0335, .062), (.030, .078), (.019, .088), (.023, .094), (.029, .106), (.024, .118), (.030, .126), (.032, h)], m, 20)
def cabinet18(k, late=True):
    """the low cabinet: 1.58 m of dark wood on turned feet, glass before two shelves at the south, a door of flamed mahogany at the north. Behind the glass, as far as the photographs show it: a flowered vase, a cup with black dancers, a mask, a glass bowl of dry roses; goblets, two of them cobalt; a blue tin, a red box with a small white pot. late: what lay under it in 2018"""
    m = 'oldbrown'; a, d, T_ = .79, .430, .905; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.003, lm=0), **o}); zf = d - .004
    b(-a - .012, .878, 0, a + .012, T_, d + .012, r=.006, lm=34, grain='x'); b(-a, .862, 0, a, .878, d, grain='x'); b(-a, .135, 0, a, .195, d, r=.006, grain='x', lm=24); b(-a - .006, .128, .0, a + .006, .140, d + .006, r=.004, grain='x'); [b(x0, .195, 0, x1, .862, d, grain='y', lm=24) for x0, x1 in ((-a, -a + .022), (a - .030, a))]; b(.225, .195, 0, .262, .862, d, grain='y')
    k.box(-a + .02, .195, .0, a - .02, .862, .012, 'mt#474038', lm=24); k.box(-a + .022, .218, .012, .225, .226, d - .02, 'mt#8f8b7e', lm=24)
    k.box(.262, .195, d - .022, a - .030, .875, d - .004, m, lm=0); k.quad((.266, .200, d - .0032), (a - .032, .200, d - .0032), (a - .032, .872, d - .0032), (.266, .872, d - .0032), 'flame18', [[0, 0], [1, 0], [1, 1], [0, 1]], 40); [k.box(*q, 'mt#4a352c', lm=0) for q in ((.285, .218, d - .0033, a - .050, .2205, d - .0022), (.285, .852, d - .0033, a - .050, .8545, d - .0022), (.285, .218, d - .0033, .2875, .8545, d - .0022), (a - .0525, .218, d - .0033, a - .050, .8545, d - .0022))]
    for y in (.586, .628): k.cyl((.300, y, d - .003), (.300, y, d + .003), .015 if y > .6 else .011, 'mt#8a7a70', n=16)
    # the glass: two panes that slide past each other
    for x0, x1, z in ((-a + .024, -.185, d - .012), (-.215, .224, d - .020)): k.quad((x0, .226, z), (x1, .226, z), (x1, .862, z), (x0, .862, z), 'glass', lm=0); [k.box(x - .0012, .226, z - .003, x + .0012, .862, z + .001, 'pl#66757a', lm=0) for x in (x0, x1)]
    X = lambda z: 14.96 - z
    for y, d1 in ((.514, d - .055), (.665, d - .075)): k.box(-a + .024, y, .014, .224, y + .007, d1, 'glassjar', lm=0); k.box(-a + .024, y + .0008, d1 - .0015, .224, y + .0062, d1 - .0008, 'pl#5f7672', lm=0)
    # below
    with k.at(X(15.250), .226, .270): k.lathe([(.001, 0), (.026, 0), (.030, .006), (.040, .050), (.041, .085), (.030, .125), (.017, .152), (.016, .172), (.027, .200), (.030, .206), (.024, .200), (.012, .172)], 'gl#e9e7de', 24); [TO.ell(k, (math.sin(t) * .0395, .035 + .05 * i, math.cos(t) * .0395), (.008, .010, .004), 'gl#d8c8b4', 7, 5) for i, t in enumerate((.2, -.25, .1))]
    with k.at(X(15.145), .226, .300): k.lathe([(.001, 0), (.026, 0), (.029, .004), (.031, .062), (.029, .062), (.027, .006), (.001, .006)], 'gl#f0eee6', 22); k.tube([(.030, .048, 0), (.048, .046, .004), (.047, .022, .004), (.030, .016, 0)], .0035, 'gl#f0eee6', n=6); [(k.box(math.sin(t) * .0312 - .002, .020, math.cos(t) * .0312 - .001, math.sin(t) * .0312 + .002, .044, math.cos(t) * .0312 + .001, 'gl#17181a', lm=0), TO.ell(k, (math.sin(t) * .0315, .049, math.cos(t) * .0315), (.0035, .004, .002), 'gl#17181a', 6, 4), [k.tube([(math.sin(t + s_ * .06) * .0316, .036, math.cos(t + s_ * .06) * .0316), (math.sin(t + s_ * .22) * .0318, .044, math.cos(t + s_ * .22) * .0318)], .0013, 'gl#17181a', n=4) for s_ in (-1, 1)], [k.tube([(math.sin(t) * .0316, .022, math.cos(t) * .0316), (math.sin(t + s_ * .14) * .0316, .010, math.cos(t + s_ * .14) * .0316)], .0015, 'gl#17181a', n=4) for s_ in (-1, 1)]) for t in (-.75, 0., .75)]
    with k.at(X(15.17), .226, .355): k.lathe([(.001, .002), (.045, .003), (.062, .020), (.066, .034), (.060, .034), (.044, .010), (.001, .008)], 'glassjar', 26)
    with k.at(X(15.098), .322, .190, rx=-14): t = np.linspace(0, 6.283, 19); r = np.linspace(.12, 1, 6); mk = 'gl#c4a07c'; k.net(np.array([[(math.sin(a_) * .056 * q, .070 + math.cos(a_) * .078 * q, .040 * (1 - q ** 2.2) + .010 * math.exp(-(math.sin(a_) * q / .16) ** 2) * (abs(math.cos(a_) * q) < .4)) for a_ in t] for q in r])[:, ::-1], mk, lm=0, two=True); [TO.ell(k, (s_ * .022, .083, .036), (.0135, .0075, .006), 'black', 10, 5) for s_ in (-1, 1)]; TO.ell(k, (0, .034, .033), (.017, .005, .006), 'gl#7a4a34', 9, 5); [k.tube([(s_ * .010, .100, .039), (s_ * .024, .104, .036), (s_ * .036, .096, .028)], .0025, 'gl#6a4a38', n=5) for s_ in (-1, 1)]
    k.tube([(X(15.16), .29, .25), (X(15.155), .40, .16)], .006, 'gl#8a5a34', n=7); TO.ell(k, (X(15.152), .425, .145), (.018, .030, .008), 'gl#8a5a34', 9, 6); k.tube([(X(15.075), .235, .27), (X(15.07), .33, .24)], .0022, 'gl#d9b45a', n=5); TO.ell(k, (X(15.069), .345, .236), (.009, .016, .004), 'gl#d9b45a', 8, 5)
    with k.at(X(14.940), .226, .235):
        k.lathe([(.001, .003), (.050, 0), (.058, .006), (.098, .055), (.122, .098), (.118, .099), (.094, .058), (.052, .012), (.001, .010)], 'glassjar', 30); g = rng(8)
        for i in range(17): t_ = (i + .5) / 17; q = math.sqrt(t_) * .098; a_ = i * 2.4; p = np.array([math.cos(a_) * q, .105 + .085 * (1 - t_) + g.uniform(-.01, .02), math.sin(a_) * q]); dd = nrm(np.array([math.cos(a_) * t_, .9, math.sin(a_) * t_ + .4]) + g.normal(0, .2, 3)); rosebloom(k, p, dd, .019, ('e0d2b4', 'd8bfa4', 'e6dcc6', 'cfa894')[i % 4]) if i % 3 else petals(k, p, dd, .026, .015, 6, 'leafy#d9ccb0', .5, .5, 1, seg=2)
        for i in range(14): a_ = i * 2.4 + .6; leaflet(k, (math.cos(a_) * .06, .11 + .04 * g.random(), math.sin(a_) * .06), (math.cos(a_), g.uniform(-.1, .8), math.sin(a_)), g.uniform(.030, .050), .010, ('7a7a52', '8f8a60', '66684a')[i % 3])
    with k.at(X(14.79), .29, .12, rx=-12): k.cyl((0, 0, 0), (0, 0, .02), .070, 'gl#241c1a', n=26); k.cyl((0, 0, .02), (0, 0, .0215), .055, 'gl#4a3a34', n=26)
    # the glasses
    def goblet(x, z, c, h_=.118, r=.027, bell=0):
        with k.at(x, .5215, z): k.lathe([(.001, 0), (.026, 0), (.027, .0025), (.006, .008), (.0035, .014), (.0035, .048), (.008, .054), (r * .85, .066), (r, .086), (r * .93, h_), (r * .88, h_), (r * .94, .088), (r * .78, .069), (.001, .058)] if not bell else [(.001, .001), (.028, 0), (.026, .010), (.016, .050), (.006, .082), (.004, .100), (.010, .108), (.004, .118), (.001, .120)], 'glassjar' if c is None else 'gl#' + c, 18)
    for z_, zz, c, h_, r, bl in ((15.235, .20, None, .120, .027, 0), (15.180, .28, None, .130, .025, 0), (15.120, .20, None, .125, .028, 0), (15.062, .290, '1d2c86', .118, .029, 0), (15.075, .12, None, .130, .026, 0), (15.000, .270, 'e4e6e2', .120, .028, 1), (14.985, .15, None, .125, .026, 0), (14.930, .21, None, .135, .024, 0), (14.885, .30, 'dfe3e0', .118, .026, 1), (14.860, .17, None, .125, .028, 0), (14.800, .20, None, .120, .026, 0), (14.768, .30, '1d2c86', .112, .027, 0)): goblet(X(z_), zz, c, h_, r, bl)
    k.box(X(14.80) - .012, .5215, .335, X(14.80) + .012, .575, .355, 'gl#232326', r=.004, lm=0)
    # the top shelf
    with k.at(X(15.12), .672, .200): k.box(-.075, 0, -.035, .075, .038, .035, 'gl#232f72', r=.010); k.box(-.045, .038, -.028, .045, .058, .028, 'gl#2a3a86', r=.010); TO.ell(k, (-.095, .062, .02), (.040, .016, .018), 'gl#e6e4dc', 10, 6)
    with k.at(X(14.93), .672, .190): k.box(-.105, 0, -.050, .105, .046, .050, 'pa#b0342a', r=.003); [k.box(-.105, y, .0502, .105, y + .003, .0508, 'gl#d2a24a', lm=0) for y in (.008, .036)]; k.lathe([(.001, .046), (.018, .046), (.026, .060), (.020, .074), (.006, .080), (.007, .086), (.001, .088)], 'gl#eceae2', 16)
    for z_ in (14.80, 14.775):
        with k.at(X(z_), .672, .20): k.lathe([(.001, 0), (.012, 0), (.015, .040), (.013, .040), (.010, .004), (.001, .004)], 'glassjar', 12)
    for x in (.543, -.543): bulbleg(k, x, d - .075); k.box(x - .03, 0, .02, x + .03, .135, .08, m, lm=0)
    k.solid((-a, 0, 0), (a, T_, d))
    if not late: return
    # stowed under it: bags, boxes, newspapers; jars and bottles in the corner by the pillar
    with k.at(X(15.13), 0, .47, ry=6): g = rng(9); TO.ell(k, (0, .095, -.03), (.115, .050, .080), 'thickbag#cf4a44', 12, 8); TO.ell(k, (-.04, .040, .0), (.125, .042, .080), 'thickbag#e9e9ee', 12, 7); [k.add([(-.14 + i * .045, .030, .080 - .002 * abs(i - 2)), (-.105 + i * .045, .030, .080 - .002 * abs(i - 2)), (-.122 + i * .045, .066, .070)], [(0, .3, 1)] * 3, np.zeros((3, 2)), [[0, 1, 2]], 'pl#' + ('e8762a', '3a3f9a')[i % 2], lm=0) for i in range(6)]
    with k.at(X(14.850), 0, .435): k.box(-.125, 0, -.15, .125, .062, .11, 'pa#7a6440', r=.003); k.box(-.120, .062, -.15, .120, .112, .105, 'pa#e6e5e0', r=.005); k.box(-.118, .112, -.15, .118, .150, .100, 'pa#dcdedd', r=.006); [k.box(-.10 + .012 * i, .150 + .006 * i, -.14, .10 + .006 * i, .156 + .006 * i, .09 - .01 * i, 'pa#' + c, lm=0) for i, c in enumerate(('eceae0', 'd8dbd6', 'efece4'))]; k.box(-.070, .070, .1052, -.048, .100, .1058, 'pa#c8362c', lm=0); [TO.ell(k, (-.005 + .040 * i, .084 - .008 * i, .1055), (.012, .010, .0008), 'pa#e6cf3a', 9, 4) for i in (0, 1, 2)]
    with k.at(X(14.600), 0, .430, ry=-6): k.box(-.115, 0, -.16, .125, .050, .10, 'pa#6a4a34', r=.003); [k.box(-.115 + .010 * i, .055 + .009 * i, -.14, .100 + .008 * i, .063 + .009 * i, .10 - .012 * i, 'pa#' + c, lm=0) for i, c in enumerate(('d8d8d0', 'cfd2cc', 'dcdcd4', 'c9ccc4', 'd6d6cc', 'e2e0d6', 'cccfc8'))]; u, v = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(0, 1, 6)); k.net(np.stack([.005 + u * (.135 - .03 * v), .118 - .100 * v - .030 * (1 - u * u) * (1 - v) + .006 * np.sin(u * 9 + v * 5), .100 + .040 * v * (1 - u ** 4)], 2)[::-1], 'thickbag#d8382e', lm=0, two=True); k.box(-.11, .004, .1002, .11, .06, .1012, 'pa#e4ddd2', lm=0)
    k.box(X(14.27) - .10, .0, .34, X(14.27) + .10, .004, .56, 'pa#a8a89c', lm=0)
    with k.at(X(14.297), .004, .488): k.lathe([(.001, 0), (.021, 0), (.023, .003), (.023, .050), (.017, .056)], 'pl#ecebe2', 18); k.lathe([(.0195, .054), (.0195, .074), (.001, .076)], 'pl#e4c83a', 18); k.net(np.array([[(math.sin(t) * .0234, y, math.cos(t) * .0234) for t in np.linspace(-1.2, 1.2, 9)] for y in (.010, .044)]), 'pa#e8902e', lm=0); k.net(np.array([[(math.sin(t) * .0237, y, math.cos(t) * .0237) for t in np.linspace(-.6, .3, 5)] for y in (.012, .026)]), 'pa#5fa8d8', lm=0)
    with k.at(X(14.180), .0, .465): k.lathe([(.001, 0), (.046, 0), (.050, .006), (.050, .115), (.042, .130)], 'gl#a8874a', 24); k.lathe([(.045, .126), (.045, .146), (.001, .148)], 'pl#d8b83a', 24); [TO.ell(k, (math.cos(i * 2.4) * .0485, .020 + .0065 * i, math.sin(i * 2.4) * .0485), (.010, .007, .004), 'gl#c9a868', 6, 4) for i in range(14)]
    with k.at(X(14.128), .0, .440): k.lathe([(.001, 0), (.021, 0), (.022, .004), (.022, .070), (.010, .092), (.010, .100)], 'glassjar', 16); k.lathe([(.0205, .001), (.0205, .030), (.001, .031)], 'gl#4a4a4c', 14); k.lathe([(.0125, .098), (.0125, .114), (.001, .115)], 'pl#eceae4', 14)
    with k.at(X(14.075), .0, .400): k.lathe([(.001, 0), (.026, 0), (.027, .004), (.027, .105), (.011, .140), (.011, .152)], 'gl#2a3238', 16); k.lathe([(.013, .150), (.013, .170), (.001, .171)], 'pl#2a3f9a', 14)
def television18(k):
    """a black set of 32 inches on a flat foot; its disc player shows the maker's drop of water; left of it the player itself with its blue light, on that a folding frame of two pictures, an aerial behind"""
    with at_(k, -1.0876, .905, 14.561, ry=90):
        k.box(-.373, .055, -.045, .373, .497, 0, 'gl#121315', r=.006, lm=0); pq(k, -.356, .086, .356, .480, .0006, 'dvd', 40); k.box(-.012, .066, .0002, .012, .071, .0012, 'pl#8a8c90', lm=0); k.box(-.004, .060, .0002, .004, .063, .0012, 'pl#5fd05a', lm=0); k.box(-.215, 0, -.150, .215, .016, .085, 'gl#141518', r=.006); k.box(-.055, .016, -.060, .055, .070, -.030, 'gl#141518', r=.004, lm=0); k.box(-.20, .12, -.085, .20, .43, -.045, 'pl#1a1b1d', r=.02, lm=0)
    with at_(k, -1.265, .905, 15.155, ry=90): k.box(-.155, 0, -.100, .155, .042, .095, 'pl#a9acb2', r=.004); k.box(-.150, .010, .0952, .150, .030, .0960, 'gl#1a1b1f', lm=0); k.box(-.060, .017, .0962, .030, .023, .0968, 'pl#3a5af0', lm=0)
    for x, ry, w_ in ((-.078, 16, .128), (.052, -24, .118)):
        with at_(k, -1.250, .947, 15.176, ry=90):
            with k.at(x, 0, .0, ry=ry, rx=-4): k.box(-w_ / 2, 0, -.012, w_ / 2, .178, 0, 'gl#1a1614', r=.003, lm=0); pq(k, -w_ / 2 + .012, .016, w_ / 2 - .012, .160, .0008, 'collage', 0)
    k.tube([(-1.33 - DX, .96, 15.395 - DZ), (-1.345 - DX, 1.35, 15.40 - DZ)], .0022, 'chrome', n=5); k.tube([(-1.345 - DX, 1.35, 15.40 - DZ), (-1.345 - DX, 1.357, 15.40 - DZ)], .004, 'chrome', n=6); k.box(-1.40 - DX, .905, 15.34 - DZ, -1.28 - DX, .985, 15.46 - DZ, 'pl#24262a', r=.008)
def armchair18(k):
    """the armchair of bent birch, a small one: the arms, 51 cm high at the front, fall toward its back; a leg and an arm in one broad band, the seat hung low between two springs of laminated wood, its front higher than its back; one long tweed cushion with a roll folded over its head; a teal towel over the near arm, a checked scarf on the seat"""
    m = 'birch18'; S = cr([(.545, .000), (.522, .16), (.492, .34), (.452, .455), (.370, .503), (.20, .478), (.0, .438), (-.20, .398), (-.30, .380)], 5); R_ = cr([(.538, .014), (.20, .012), (-.20, .016), (-.385, .070), (-.430, .20), (-.375, .325), (-.300, .372)], 4)
    for s in (-1, 1):
        with k.at(s * .310, 0, 0, ry=-90): ribbon(k, S, .022, -.034, .034, m); ribbon(k, R_, .020, -.022, .022, m)
    [k.box(-.30, y - .012, z - .030, .30, y + .012, z + .030, m, r=.004, lm=0, grain='x') for y, z in ((.215, .47), (.12, -.34), (.018, -.18))]
    F = np.array([(.800, -.345), (.700, -.312), (.560, -.262), (.420, -.180), (.290, -.075), (.215, .045), (.205, .190), (.250, .380), (.315, .575), (.318, .665)]); n = cr(F, 3); d = np.gradient(n, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); up = np.stack([d[:, 1], -d[:, 0]], 1); u = np.linspace(-1, 1, 9); ix = np.arange(len(n)) / (len(n) - 1); q = .036 + .034 * np.clip(ix / .06, 0, 1) * np.clip((1 - ix) / .08, 0, 1); e = 1 - np.abs(u) ** 6
    top = np.array([[(x * .275, a[0] + v[0] * (.012 + w * f), a[1] + v[1] * (.012 + w * f)) for x, f in zip(u, e)] for a, v, w in zip(n, up, q)]); k.net(top, 'greytweed', lm=26, two=True); k.net(np.array([[(x * .275, a[0], a[1]) for x in u] for a, v in zip(n, up)])[::-1], 'greytweed', lm=0, two=True); k.net(np.array([[(x * .270, a[0] - v[0] * .014, a[1] - v[1] * .014) for x in (-1, 0, 1)] for a, v in zip(n, up)]), m, lm=0, two=True)
    for s in (-1, 1):
        with k.at(s * .289, 0, 0, ry=-90): ribbon(k, n[:, ::-1] + up[:, ::-1] * .004, .030, -.012, .012, m)
    i0 = 6; h = np.linspace(0, 1, 11); I = [min(i0, int(round(t * i0))) for t in h]; N_ = lambda t: (np.array([np.interp(t * i0, range(len(n)), n[:, c]) for c in (0, 1)]), nrm(np.array([np.interp(t * i0, range(len(n)), up[:, c]) for c in (0, 1)]))); hp = []
    for t in h: p, v = N_(t); hp.append(p + v * (.050 + .072 * max(0., math.sin(min(1., .06 + t * .97) * 3.14159)) ** .42))
    k.net(np.array([[(x * .274, a[0] - .010 * abs(x) ** 8, a[1] - .024 * abs(x) ** 8) for x in u] for a in hp]), 'greytweed', lm=26, two=True)                   # the roll at the head
    [k.net(np.array([[(s * .274, a[0] - .010, a[1] - .024) for a in hp], [(s * .268, p[0], p[1]) for p in [N_(t)[0] for t in h]]]), 'greytweed', lm=0, two=True) for s in (-1, 1)]
    arm = lambda z_: np.interp(z_, S[::-1, 0], S[::-1, 1])
    T_ = np.linspace(0, 1, 9); prof = [(-.056, -.150), (-.050, -.070), (-.042, .014), (0., .020), (.040, .014), (.048, -.045), (.052, -.115)]; k.net(np.array([[(-.310 + x + .003 * math.sin(t * 17 + y * 30), arm(-.105 + t * .195) + y + (.010 * math.sin(t * 7) if j in (0, 6) else 0), -.105 + t * .195) for t in T_] for j, (x, y) in enumerate(prof)]), 'terry#3f9a8c', lm=0, two=True)
    u_, v_ = np.meshgrid(np.linspace(0, 1, 17), np.linspace(0, 1, 9)); seat = lambda z_: np.interp(z_, n[6:, 1], n[6:, 0] + .088)
    zz = .0 + .24 * v_ + .30 * u_; xx = -.300 + .38 * u_ + .05 * np.sin(v_ * 3); k.net(np.stack([xx, seat(zz) + .010 + .030 * np.abs(np.sin(u_ * 7 + v_ * 4)) * (1 - .5 * u_) + .070 * np.exp(-((u_ - .22) / .16) ** 2) * np.sin(v_ * 3.14), zz + .02 * np.sin(u_ * 11)], 2)[::-1], 'plaid#a8a478', lm=0, two=True)
    zz = .0 + .13 * v_ + .16 * u_; k.net(np.stack([-.298 + .13 * u_, seat(zz) + .030 + .028 * np.abs(np.sin(u_ * 7 + v_ * 9)), zz], 2)[::-1], 'terry#3f9a8c', lm=0, two=True); k.solid((-.34, 0, -.42), (.34, .8, .62))
def carrier(k, w, d, h, mat, seed, n=22):
    """a shopping bag standing open: flat front, creased sides, its rim uneven, two loops"""
    g = rng(seed); t = np.linspace(0, 6.28319, n + 1); e = 5.; r = (np.abs(np.cos(t)) ** e + np.abs(np.sin(t)) ** e) ** (-1 / e); ph = g.uniform(0, 6.28, 4); R = []
    for y in np.linspace(0, 1, 8): f = 1 + .035 * np.sin(t * 5 + ph[0] + y * 6) * y + .03 * np.sin(t * 9 + ph[1] - y * 9); R.append(np.stack([np.cos(t) * r * w / 2 * f * (1 - .06 * y), np.full_like(t, y * h) + (.018 * np.sin(t * 3 + ph[2]) if y == 1 else 0), -np.sin(t) * r * d / 2 * f * (1 + .10 * math.sin(y * 3.1) - .25 * y * y)], 1))
    k.net(np.array(R), mat, lm=0, two=True); k.box(-w * .40, .02, -d * .3, w * .40, h * .80, d * .3, 'cl#e2dccb', r=.03, lm=0)
    for z in (-1, 1): k.tube([tuple(q) for q in cr([(-.05, h - .02, z * d * .30), (-.04, h + .05, z * d * .32), (.04, h + .05, z * d * .32), (.05, h - .02, z * d * .30)], 4)], .004, 'cl#1a1a1c', n=5)
def folded18(k):
    """a garden chair of white tube, green in it, folded and leant against the pillar's north edge; a pale towel over it"""
    with at_(k, -1.105, 0, 13.850, ry=84, rx=-5, s=.92):
        for s in (-1, 1): k.tube([tuple(q) for q in cr([(s * .20, 0, .10), (s * .20, .52, .05), (s * .19, .74, .035), (s * .12, .82, .030), (0, .835, .030)], 4)], .0105, 'pl#dcdccc', n=8)
        k.net(np.array([[(x, y, .045 - .02 * (y - .3)) for x in (-.18, 0, .18)] for y in (.16, .40, .70)]), 'pl#b9c49a', lm=0, two=True); [k.tube([(-.20, y, .065), (.20, y, .065)], .009, 'pl#dcdccc', n=7) for y in (.14, .72)]; u, v = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 8)); k.net(np.stack([-.17 + .20 * u + .02 * v, .755 - .30 * v + .010 * np.sin(u * 8), .068 + .012 * np.sin(u * 17 + v * 3)], 2)[::-1], 'terry#b4c2c2', lm=0, two=True); k.solid((-.21, 0, 0), (.21, .84, .12))
def room18(k, y, B, wallfan, hungsheet, bistro, pothos, the_bed):
    """as on the last day of the year of the cock, 15/2/2018"""
    with k.at(0, y, 0):
        with back(k, 16.421): wardrobe18(k)
        with back(k, 16.421, 1.76): ontop18(k)
        with back(k, 14.96): cabinet18(k)
        television18(k)
        with back(k, 14.980, 1.785): framed(k, .506, .40, 'collage', 'gl#16130f', .055); [k.ball(s, t_, .026, .0055, 'mt#a08a54', 5, 4) for s in np.linspace(-.275, .275, 21) for t_ in (-.028, .428)]; [k.ball(s, t_, .026, .0055, 'mt#a08a54', 5, 4) for t_ in np.linspace(0, .40, 14) for s in (-.281, .281)]
        with back(k, 14.497, 1.915): framed(k, .282, .205, 'pairframe', 'gl#b8903a', .035); [k.ball(s, t_, .026, .005, 'gl#e0be6a', 5, 4) for s in np.linspace(-.155, .155, 13) for t_ in (-.018, .223)]
        with back(k, 14.984, 1.490): framed(k, .154, .207, 'portrait', 'gl#8f8468', .018, .014)
        with back(k, 14.244): k.box(-.064, 1.560, 0, .064, 1.633, .030, 'pl#e2e0d4', r=.006, skip='z'); [k.box(s * .03 + q * .007 - .002, 1.590, .030, s * .03 + q * .007 + .002, 1.605, .0305, 'pl#2a2a2a', lm=0) for s in (-1, 1) for q in (-1, 1)]; [k.box(s * .03 - .013, 1.578, .030, s * .03 + .013, 1.615, .060, 'pl#1d1e20', r=.004, lm=0) for s in (-1, 1)]; [k.tube([tuple(p) for p in cr([(s * .03, 1.580, .045), (s * .03 - .06, 1.52, .06), (-.17 + s * .02, 1.42, .09), (-.24, 1.33, .16)], 4)], .003, 'black', n=5) for s in (-1, 1)]
        with back(k, 14.172): k.tube([(0, 2.80, .012), (0, 1.66, .012)], .007, 'pl#d2ccb8', n=5); [k.tube([tuple(p) for p in cr([(.012 + .008 * i, 2.80, .012), (.010 + .012 * i, 2.1, .016), (.016 + .006 * i, 1.3, .014), (.014 + .010 * i, .92, .018)], 5)], .0035, 'black', n=4) for i in range(3)]
        for z, h in ((14.48, 1.731), (14.385, 1.803), (15.957, 2.145)):
            with back(k, z): k.cyl((0, h, 0), (0, h, .012), .0035, 'mt#4a4a44', n=6)
        with at_(k, -.63, 0, 16.08, ry=180): armchair18(k)
        with at_(k, -.64, 0, 15.70): k.lathe([(.001, 0), (.135, 0), (.140, .006), (.125, .016), (.045, .026), (.036, .040), (.036, .20), (.001, .20)], 'pl#17181a', 26)      # something on a round black foot, the rest of it hidden by the chair
        with at_(k, 1.00, 0, 15.27, ry=180): the_bed(k, 'bedcloth', 1.60, 2.06)
        with at_(k, -.653, 0, 13.80, ry=86): bistro(k, 'mt#5f3a28')
        folded18(k)
        with at_(k, -.58, .105, 14.27, ry=66), k.at(rz=90): k.lathe([(.001, -.17), (.080, -.168), (.100, -.152), (.106, -.09), (.106, .09), (.100, .152), (.080, .168), (.001, .17)], 'cl#4b5562', 26)
        with at_(k, -.72, 0, 13.98, ry=-24): k.box(-.16, 0, -.11, .16, .055, .11, 'cl#8a7454', r=.02)
        # under the window: a low cupboard, papers with red edges, a red bag and a yellowish one
        with at_(k, -.10, 0, 17.075, ry=180): k.box(-.36, .02, 0, .534, .405, .338, 'pt#e2dccb', r=.004); [k.box(-.366, a, .0, .540, a + .018, .346, 'gl#a03a34', r=.003, lm=0) for a in (0, .395)]; k.box(.02, .02, .338, .024, .40, .3395, 'mt#8a8478', lm=0); k.solid((-.37, 0, 0), (.54, .6, .345))
        with at_(k, -.28, .415, 16.86, ry=184): [k.box(-.14 + .006 * i, .010 * i, -.10, .15 + .004 * i, .010 * i + .009, .10, 'pa#' + c, lm=0) for i, c in enumerate(('d8382e', 'eceae0', 'd0402e', 'e8dfd0', 'c8362c'))]
        with at_(k, -.42, .415, 16.91, ry=6): carrier(k, .27, .13, .47, 'thickbag#cf3428', 21)
        with at_(k, -.73, .0, 16.93): k.box(-.10, 0, -.12, .10, .70, .10, 'pa#b9a88a', r=.004)
        with at_(k, -.73, .70, 16.93): plasticbag(k, 0, 0, .115, .25, 'd9d6a0', 'thickbag')
        with at_(k, -.30, B.WG[2] - y, 17.132): pothos(k)
        with at_(k, -.70, B.WG[2] - y, 17.13): TO.ell(k, (0, .05, 0), (.028, .050, .024), 'gl#8a8f94', 10, 7); k.ball(0, .125, 0, .024, 'gl#8a8f94', 10, 8)
