"""The wall with the door of the grandmother's room as two photographs of 2003 have it: grey shelves in two depths and what stood on them, the open door with its calendars, the carved bracket, the black wardrobe seen through the door.
The two pictures were solved together; every board and most of the things were then measured on their own planes. Axes as in house_gran18.py."""
from house_gran18 import *
M.update(doorcal=dict(map='doorcal', color='#ffffff', tile=[1, 1], clamp=True, rough=.5), oldblanket=dict(map='oldblanket', color='#ffffff', tile=[.8, .8], rough=.98), ebony=dict(map='mahogany', color='#3a302e', tile=[1.2, .6], rough=.20))
def shelves03(k):
    """1.62 m of shelves: the third nearest the window deeper than the rest, one board there higher than its neighbour; cupboards below"""
    c, e = 'pt#c9cfcd', 'pt#868d8b'; a, u, h, d0, d1 = .813, -.155, 1.79, .364, .262; B0, B1 = (.895, 1.140, 1.533), (.895, 1.140, 1.462); at = k.at
    k.box(-a, 0, 0, a, h, .010, 'pt#dfe4e2', lm=54); k.box(-a, .0, .01, -a + .018, h, d0, e, r=.002); k.box(u - .009, .52, .01, u + .009, h, d0, e, r=.002); k.box(a - .018, .52, .01, a, h, d1, e, r=.002); k.box(-a, h - .020, .0, u + .009, h, d0 + .004, e, r=.002); k.box(u, h - .020, .0, a, h, d1 + .004, e, r=.002)
    for y in B0: k.box(-a + .018, y - .018, .01, u - .009, y, d0 - .004, e, r=.002)
    for y in B1: k.box(u + .009, y - .018, .01, a - .018, y, d1 - .004, e, r=.002)
    k.box(-a, .06, .010, a, .505, d0 - .02, c, lm=30); k.box(-a - .002, .503, .0, a, .522, d0 + .012, e, r=.003); k.box(-a, 0, .0, a, .06, d0 - .03, 'pt#8d9492', lm=0); n = 4; w = 2 * a / n
    for i in range(n): k.box(-a + i * w + .004, .070, d0 - .020, -a + (i + 1) * w - .004, .498, d0 - .004, 'pt#ccd2d0', r=.003); k.ball(-a + (i + (.90 if i % 2 == 0 else .10)) * w, .42, d0 + .006, .011, 'pl#e6e2d0', 8, 6)
    [k.quad((x0, .545, z), (x1, .545, z), (x1, h - .03, z), (x0, h - .03, z), 'glass', lm=0) for x0, x1, z in ((-.50, u - .012, d0 - .018), (.20, a - .02, d1 - .012))]; X = lambda z: 13.10 - z
    # on its head: a basket of pink plastic stood on end, a crumpled bag, papers that hang over the edge, a pile of files, a gourd
    with at(X(13.773), h, .20):
        k.box(-.073, 0, -.09, .073, .36, .07, 'pl#e58f8f', r=.006); [k.box(-.055, y, .0702, .055, y + .012, .0712, 'pl#5a3436', lm=0) for y in (.018, .330)]; [k.box(-.060 + i * .024, .05, .0702, -.056 + i * .024, .315, .0708, 'pl#cf7a7c', lm=0) for i in range(6)]
    puffed(k, (X(13.60), h + .055, .20), (.095, .085, .09), 'thickbag#e2dde0', 31); puffed(k, (X(13.53), h + .035, .27), (.09, .05, .07), 'thickbag#d5dbe6', 32)
    for i, (z, r_, c_) in enumerate(((13.47, -7, 'e8c63a'), (13.44, 5, 'eceae0'), (13.40, -12, '4f7fc0'), (13.36, 3, 'f0eee6'), (13.33, 9, 'e2bf4a'))):
        with at(X(z), h + .002 + .007 * i, .245, ry=r_): u_, v_ = np.meshgrid(np.linspace(-.105, .105, 5), np.linspace(-.12, .16, 7)); k.net(np.stack([u_, .012 * np.sin(u_ * 20 + i) - .40 * np.clip(v_ - .085 - .01 * i, 0, 1) ** 1.2, v_], 2)[::-1], 'pa#' + c_, lm=0, two=True)
    for y, t, r_, w_, dd, c_ in ((.000, .016, -4, .50, .24, 'c9c4b8'), (.016, .040, 6, .47, .24, 'b03a3a'), (.056, .012, -6, .44, .23, 'd98a96'), (.068, .062, 5, .46, .25, 'e9e8e4'), (.130, .016, -9, .42, .23, '3a78b8'), (.146, .020, 11, .40, .22, 'e4e8ec'), (.166, .012, -3, .38, .22, '5a9ad0'), (.178, .010, 16, .34, .20, '2f6aa8')):
        with at(X(13.14), h + y, .165, ry=r_): k.box(-w_ / 2, 0, -dd / 2, w_ / 2, t, dd / 2, 'pa#' + c_, r=.003, lm=0); (k.box(-w_ / 2 + .012, .006, dd / 2, w_ / 2 - .012, t - .006, dd / 2 + .0008, 'pa#f2f0ea', lm=0) if t > .03 else None)
    with at(X(12.95), h, .12): k.lathe([(.001, 0), (.040, 0), (.052, .035), (.050, .085), (.030, .125), (.016, .150), (.013, .170), (.018, .180), (.001, .185)], 'gl#8a4a34', 18); k.lathe([(.0165, .146), (.019, .152), (.0165, .158)], 'cl#c23a34', 12)
    # the higher board: a black radio, a white box, two pictures in one gilt frame
    with at(X(13.655), 1.533, .20): k.box(-.165, 0, -.07, .165, .125, .07, 'pl#17181b', r=.012); k.box(-.150, .012, .07, .150, .112, .074, 'pl#24262a', r=.002, lm=0); [k.cyl((s * .095, .060, .074), (s * .095, .060, .077), .040, 'pl#0f1012', n=18) for s in (-1, 1)]; k.box(-.045, .030, .074, .045, .066, .077, 'pl#3a3d42', lm=0); k.box(-.045, .080, .074, .045, .092, .076, 'pl#9a8a4a', lm=0); k.tube([(-.13, .125, 0), (-.13, .150, 0), (.13, .150, 0), (.13, .125, 0)], .006, 'pl#1d1e21', n=6)
    with at(X(13.500), 1.533, .16): k.box(-.030, 0, -.03, .030, .105, .03, 'pa#dcd9cf', r=.002)
    for x, r_ in ((X(13.376), 10), (X(13.258), -10)):
        with at(x, 1.533, .17, ry=r_, rx=-5): k.box(-.056, 0, -.008, .056, .205, 0, 'gl#c9ac72', r=.003, lm=0); pq(k, -.043, .016, .043, .188, .0008, 'portrait', 0)
    # the lower board beside it: a box of gilt cane at the back, silver tea things, white china
    with at(X(12.88), 1.462, .05): k.box(-.17, 0, -.02, .17, .23, .02, 'gl#b99a5c', r=.004); k.box(-.145, .02, .020, .145, .205, .022, 'pa#8a7a58', lm=0)
    with at(X(13.075), 1.462, .165): k.lathe([(.001, 0), (.040, 0), (.056, .035), (.048, .075), (.026, .090), (.010, .100), (.012, .110), (.001, .114)], 'chrome', 20); k.tube([(.050, .040, 0), (.082, .054, 0), (.092, .086, 0)], [.009, .007, .005], 'chrome', n=7); k.tube([(-.050, .064, 0), (-.084, .068, 0), (-.084, .032, 0), (-.052, .024, 0)], .0035, 'chrome', n=6)
    with at(X(12.990), 1.462, .180): k.lathe([(.001, 0), (.026, 0), (.030, .030), (.024, .064), (.030, .076), (.026, .076), (.001, .070)], 'chrome', 16)
    with at(X(12.925), 1.462, .180): k.lathe([(.001, 0), (.030, 0), (.044, .030), (.040, .070), (.026, .082), (.008, .092), (.010, .100), (.001, .104)], 'gl#e9e8e2', 20)
    with at(X(13.17), 1.462, .150): k.lathe([(.001, 0), (.016, 0), (.018, .05), (.010, .09), (.012, .10), (.001, .102)], 'gl#7d8a86', 14)
    # at breast height: an amber glass, a camera, a ribbed yellow box, scissors, cards and postcards leant against the back, a wedding portrait
    with at(X(13.838), 1.140, .22): k.lathe([(.001, 0), (.020, 0), (.023, .085), (.021, .085), (.018, .006), (.001, .006)], 'gl#b8863a', 14)
    with at(X(13.765), 1.140, .17): k.box(-.052, 0, -.03, .052, .074, .03, 'pl#1a1b1e', r=.008); k.box(-.030, .074, -.02, .034, .108, .02, 'pl#202125', r=.008); k.cyl((.006, .040, .03), (.006, .040, .058), .025, 'pl#0f1012', n=18)
    with at(X(13.688), 1.140, .235): k.box(-.052, 0, -.035, .052, .078, .035, 'pa#d9b45a', r=.003); [k.box(-.047 + i * .019, .003, .0352, -.040 + i * .019, .075, .0358, 'pa#a8842e', lm=0) for i in range(5)]
    with at(X(13.585), 1.140, .250): k.box(-.045, 0, -.02, .040, .012, .02, 'pl#d8662a', r=.004, lm=0); k.box(-.02, .012, -.03, .05, .024, .01, 'pl#c23a2c', r=.004, lm=0)
    with at(X(13.52), 1.140, .10, rx=-8): k.box(-.035, 0, 0, .035, .17, .006, 'pa#6a7270', lm=0); k.box(.038, 0, .004, .058, .165, .010, 'pa#8a918e', lm=0)
    with at(X(13.43), 1.140, .17, rx=-9): k.box(-.085, 0, 0, .085, .125, .004, 'pa#e6e2d2', lm=0); [k.box(-.06, .03 + .022 * i, .0042, .06 - .02 * (i % 2), .035 + .022 * i, .0046, 'pa#b9b09a', lm=0) for i in range(4)]
    with at(X(13.315), 1.140, .12, rx=-10): k.box(-.150, 0, 0, .110, .195, .004, 'pa#cfdbe4', lm=0); k.box(-.150, 0, .0042, .110, .055, .0046, 'pa#8fa3a8', lm=0); k.box(-.03, .04, .0048, .0, .13, .0052, 'pa#5f7486', lm=0); k.box(.005, .04, .0048, .035, .12, .0052, 'pa#e9e6de', lm=0)
    with at(X(13.045), 1.140, .15, rx=-9): k.box(-.105, 0, 0, .105, .165, .004, 'pa#6fb0d2', lm=0); k.box(-.105, 0, .0042, .105, .075, .0046, 'pa#54605a', lm=0); k.box(-.07, .070, .0048, .07, .100, .0052, 'pa#c9c2ae', lm=0); [k.box(-.08 + i * .030, .02, .0054, -.066 + i * .030, .062, .0058, 'pa#' + c_, lm=0) for i, c_ in enumerate(('2f3a4a', '8a3a34', '3a4a3a', 'c9b48a', '2a3040', '6a4a5a'))]
    with at(X(13.16), 1.140, .07, rx=-6): k.box(-.07, 0, 0, .07, .255, .004, 'pa#7d8e96', lm=0); k.box(-.045, .05, .0042, .045, .20, .0046, 'pa#48555c', lm=0)
    with at(X(12.84), 1.140, .11, rx=-7): framed(k, .175, .245, 'portrait', 'gl#1d1a18', .018, .012)
    # under it: small boxes, a sheet of paper on end, books lying, a black box; a dark bag
    for x, w_, h_, c_ in ((13.852, .05, .045, 'b8322e'), (13.795, .055, .038, 'e9e7e0'), (13.735, .05, .042, '2f8a5a'), (13.68, .05, .030, 'd8d4c8')):
        with at(X(x), .895, .26): k.box(-w_ / 2, 0, -.03, w_ / 2, h_, .03, 'pa#' + c_, r=.002, lm=0)
    with at(X(13.62), .895, .18, rx=-12): g = rng(41); u_, v_ = np.meshgrid(np.linspace(-.10, .10, 7), np.linspace(0, .215, 7)); k.net(np.stack([u_, v_, .02 * np.sin(u_ * 30 + v_ * 18) + .012 * g.normal(0, 1, u_.shape)], 2), 'pa#e9ebea', lm=0, two=True)
    with at(X(13.42), .895, .22, ry=8): [k.box(-.075 + .004 * i, .020 * i, -.05, .075 - .003 * i, .020 * i + .018, .05, 'pa#' + c_, r=.002, lm=0) for i, c_ in enumerate(('c9b48a', '8a3a34', 'd8a24a', 'e2dccb'))]
    with at(X(13.325), .895, .17): k.box(-.055, 0, -.05, .055, .115, .05, 'pl#24282a', r=.006)
    puffed(k, (X(13.03), .985, .13), (.15, .10, .10), 'cl#3b3c3d', 42)
    with at(X(12.62), .895, .13): bookrow(k, .36, h=.20, seed=31)
    # on the counter
    with at(X(13.80), .522, .20): k.lathe([(.001, 0), (.045, 0), (.058, .10), (.055, .10), (.042, .008), (.001, .008)], 'gl#1d1e20', 18); g = rng(43); [k.tube([(0, .02, 0), (g.uniform(-.06, .06), g.uniform(.22, .31), g.uniform(-.05, .05))], .0035, 'mt#' + ('9a7a4a', '6a4a30', 'c9b088')[i % 3], n=5) for i in range(9)]
    with at(X(13.68), .522, .24): k.net(np.array([[(-.05 + .10 * a_ * (1 - b_), .235 * b_, .02 * math.sin(a_ * 6)) for a_ in np.linspace(0, 1, 5)] for b_ in np.linspace(0, 1, 5)]), 'cl#e2c83e', lm=0, two=True)
    with at(X(13.44), .522, .19): bookrow(k, .30, h=.23, seed=50)
    with at(X(12.98), .522, .15): k.box(-.14, 0, -.10, .14, .20, .10, 'pa#8a7a5a', r=.004); k.box(-.141, .150, -.101, .141, .200, .101, 'pa#a08f6c', r=.004)
    with at(X(12.60), .522, .13): bookrow(k, .36, h=.22, seed=51)
    k.solid((-a, 0, 0), (a, h, d0))
def calendars03(k, w):
    """on the open door: a pine in a white dish under rocks of ink, behind it a longer sheet with a strip of dusk, a third with a rose border"""
    with k.at(w, 0, 0, ry=180):
        with k.at(.43, .930, .050): k.box(-.18, 0, 0, .18, .85, .0015, 'pa#f1eee8', lm=0); k.box(-.150, .185, .0016, .150, .665, .0024, 'pa#c22a86', lm=0); k.box(-.120, .215, .0025, .120, .635, .0032, 'pa#b9a08c', lm=0); k.box(-.03, .215, .0033, .10, .50, .0040, 'pa#3a2c30', lm=0); [k.box(-.13 + i * .038, .03 + j * .024, .0016, -.115 + i * .038, .042 + j * .024, .0020, 'pa#c98aa0', lm=0) for i in range(7) for j in range(5)]
        with k.at(.35, .885, .056): k.box(-.17, 0, 0, .17, .965, .0015, 'pa#f3f1ec', lm=0); k.box(-.115, .275, .0016, .115, .352, .0022, 'pa#4a4438', lm=0); k.box(-.05, .275, .0023, .02, .340, .0028, 'pa#1f1c1e', lm=0); [k.box(-.04, .185 + i * .009, .0016, -.015, .189 + i * .009, .0020, 'pa#4a4a80', lm=0) for i in range(5)]; [k.box(-.13 + i * .040, .03 + j * .022, .0016, -.118 + i * .040, .040 + j * .022, .0020, 'pa#a8a4a0', lm=0) for i in range(7) for j in range(5)]
        with k.at(.36, 1.270, .061): u, v = np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 1, 7)); k.net(np.stack([-.165 + .33 * u, .685 * v, .004 + .010 * (1 - v) * np.sin(u * 3.1)], 2), 'doorcal', lm=40, two=True, uv=np.stack([u, v], 2)); wire(k, [(-.06, .685, .004), (0, .725, .002), (.06, .685, .004)])
def bracket03(k):
    """a bracket carved into black leaves, on it a bowl of red lacquer with a gilt rim; from behind it a brown cord hangs in a loop, a cream plug at its head. The photograph cuts it off above the bowl"""
    m = 'blackw'; g = rng(2); k.box(-.150, .200, 0, .160, .222, .165, m, r=.004)
    for j, (y, n, r, z) in enumerate(((.185, 7, .040, .150), (.140, 7, .042, .140), (.100, 6, .042, .120), (.060, 5, .040, .090), (.030, 4, .034, .060))):
        for i in range(n): x = (i - (n - 1) / 2) * .300 / max(n - 1, 1) * (1 - .06 * j) + .005 + g.normal(0, .005); TO.ell(k, (x, y + g.normal(0, .006), z + g.normal(0, .006)), (r * .62, r * g.uniform(.75, 1.05), .020), m, 8, 6); (TO.ell(k, (x + .014, y - r * .7, z + .006), (.010, r * .55, .009), m, 7, 5) if (i + j) % 2 else None)
    k.box(-.115, .03, .0, .120, .200, .110, m, lm=0); [TO.ell(k, (x, .195, .160), (.030, .016, .014), m, 8, 5) for x in np.linspace(-.145, .155, 8)]
    with k.at(-.045, .222, .085): k.lathe([(.001, 0), (.052, 0), (.058, .006), (.078, .060), (.088, .118), (.100, .124), (.101, .131), (.086, .133), (.080, .118), (.050, .012), (.001, .010)], 'gl#8a2e1e', 28); k.lathe([(.0885, .1175), (.1015, .1235), (.1020, .1315), (.0855, .1340)], 'gl#c9a04a', 28)
    k.box(.020, .012, .010, .048, .040, .036, 'pl#e2d2a8', r=.004, lm=0); k.tube([tuple(q) for q in cr([(.034, .020, .030), (.040, -.10, .024), (.066, -.24, .018), (.070, -.36, .016), (.030, -.415, .016), (-.030, -.37, .016), (-.042, -.24, .018), (-.020, -.08, .022), (.010, .010, .028)], 5)], .0042, 'mt#a88a5a', n=6)
def wardrobe03(k, w=1.26, h=2.165, d=.55):
    """the black wardrobe on the landing: lacquer nearly black, its head a low bow with a gilt sprig on the seam, below it doors with a thin round rib every thirty centimetres; on it bags under sheets of plastic, up to the ceiling"""
    m = 'ebony'; s_ = h - .135; a = np.linspace(-1, 1, 17); top = [(x * w / 2, s_ + .135 * (1 - x * x)) for x in a]; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004, lm=0), **o})
    k.net(np.array([[(x, y, d - .020) for x, _ in top] for y in (0, s_)] + [[(x, y, d - .020) for x, y in top]]), m, lm=30); k.net(np.array([[(x, y, z) for x, y in top] for z in (d - .020, 0)]), m, lm=20, two=True)
    for s in (-1, 1): k.quad(*[(s * w / 2, y, z) for y, z in ((0, d - .02), (0, 0), (s_, 0), (s_, d - .02))][::s], m, None, 24)
    ribbon(k, [(x * 1.012, y + .006) for x, y in top], .030, d - .026, d + .008, m); b(-w / 2 - .010, 0, d - .030, w / 2 + .010, .11, d + .004, grain='x'); b(-w / 2, 1.640, d - .020, w / 2, 1.668, d - .006, grain='x')
    for x in (-.60, -.30, 0, .30, .60): k.tube([(x, .11, d - .016), (x, 1.64, d - .016)], .0125, m, n=9, caps=False); k.tube([(x, 1.668, d - .018), (x, s_ + .135 * (1 - (x / w * 2) ** 2) - .03, d - .018)], .0085, m, n=7, caps=False)
    for x in (-.45, -.15, .15, .45): k.net(np.array([[(x + q * .115, y, d - .020 + .010 * (1 - q * q)) for q in np.linspace(-1, 1, 7)] for y in (.16, 1.60)]), m, lm=0)
    [TO.ell(k, (dx, 1.875 + dy, d - .006), (rx_, ry_, .006), 'gl#8a6a34', 9, 6) for dx, dy, rx_, ry_ in ((0, 0, .013, .020), (-.016, .018, .012, .008), (.016, .018, .012, .008), (0, .034, .008, .014), (-.010, -.020, .010, .007), (.010, -.020, .010, .007))]; k.cyl((.020, 1.12, d - .02), (.020, 1.12, d - .004), .010, 'chrome', n=12)
    for c, r, col, sd in (((-.36, h + .03, .28), (.28, .22, .25), '8f9cab', 51), ((.05, h + .06, .30), (.26, .24, .24), '4a4f55', 52), ((.36, h - .02, .28), (.26, .24, .25), '9fa9b2', 53), ((-.10, h + .14, .36), (.30, .16, .18), 'b4bec8', 54)): puffed(k, c, r, 'thickbag#' + col, sd)
    k.net(np.array([[(.52 + q * .02, h - .10 + .26 * t, d - .03 - .10 * t) for q in (-1, 1)] for t in np.linspace(0, 1, 5)]), 'cl#b9ad94', lm=0, two=True); k.solid((-w / 2, 0, 0), (w / 2, h, d))
