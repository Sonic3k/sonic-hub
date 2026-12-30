"""The table of the last evening of the year, 9 February 2013. Two photographs from either end of it were solved with the room; every dish, bowl and glass was then read off on the table's own plane in both and set at the middle of the two (they agree to 6 cm); how wide each is, by circles laid through its rim. x along the table toward the street, z across it toward the counter, metres."""
from house_things import *
def plate13(k, r, c='f2f2ee'): k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .016), (r, .021), (r * .985, .023), (r * .62, .007), (.001, .006)], 'gl#' + c, 22); china(k, [(r * .72, .0112), (r * .93, .0172), (r * .985, .0236)], 22, 4, True)
def bowl13(k, r=.107, h=.068): k.lathe([(r * .37, 0), (r * .42, .010), (r * .75, h * .44), (r * .98, h * .88), (r, h), (r * .963, h), (r * .65, h * .44), (.001, h * .30)], 'gl#eef0ec', 22); china(k, [(r * .757, h * .44), (r * .935, h * .74), (r * .990, h * .90)], 22, 4)
def scattered(g, r, q): a, b = g.uniform(0, 6.283), r * q * math.sqrt(g.random()); return math.cos(a) * b, math.sin(a) * b
def pickles(k, r=.088, seed=1):
    """shallots and radish out of their brine"""
    plate13(k, r); g = rng(131, seed)
    heaped(k, r * .74, .022, (3, 1), 60 + seed, .010, (25, 7), .14)
    for i in range(9): u, w = scattered(g, r, .66); lump(k, u, .012 + .022 * (1 - (u * u + w * w) / (r * r * .6)), w, g.uniform(.009, .016), .0048, .0062, 'mt#' + ('e9dfc2', 'dccda4', 'f1ebd8', 'd3c08e')[i % 4], seed + i, (7, 4), .16, g.uniform(0, 180))
def stalks(k, r=.073, seed=2, shell=True):
    """spring onions cut to a finger's length, white at one end; a few slices of cucumber"""
    if shell: plate13(k, r)
    g = rng(132, seed)
    for i in range(13): a = .5 + g.normal(0, .12); o = np.array([g.normal(0, .010), .018 + .006 * (i % 4), (i - 6) * .0062]); d = np.array([math.cos(a), 0, math.sin(a)]) * .050; k.tube([tuple(o - d), tuple(o)], .0042, 'mt#e8eed2', n=5); k.tube([tuple(o), tuple(o + d * .9)], [.0042, .0034], 'mt#' + ('9cc454', '7fb03c')[i % 2], n=5)
    for i in range(7):
        with k.at(-.028 + .010 * i, .022 + .002 * i, -.040 + .004 * (i % 2), ry=30, rx=24): k.extrude([(-.019, 0), (.019, 0), (.012, .013), (0, .0165), (-.012, .013)], 0, .0035, 'mt#' + ('b4d27c', 'a3c866')[i % 2], lm=0, bottom=True)
def platter(k, r=.102):
    """the big dish with a painted border, blue-black and brick red; green slices and onion stalks on it"""
    k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .017), (r, .022), (r * .985, .024)], 'gl#8a4438', 26); k.lathe([(.001, .006), (r * .60, .0075), (r * .74, .0125)][::-1][::-1], 'gl#e6ddd0', 26); k.lathe([(r * .74, .0125), (r * .90, .0185)], 'gl#2c3450', 26); k.lathe([(r * .90, .0185), (r * .985, .0242)], 'gl#a8503e', 26)
    for i in range(9): a = i * .698; TO.ell(k, (math.cos(a) * r * .82, .0165, math.sin(a) * r * .82), (.009, .0016, .009), 'gl#' + ('d8743c', 'e6dccb', 'c8483a')[i % 3], 8, 4)
    with k.at(-.008, .003, .010, s=.82): stalks(k, .1, 5, False)
    g = rng(133)
    for i in range(9):
        with k.at(-.036 + .0085 * i, .018 + .003 * (i % 3), -.026, ry=62 + g.normal(0, 6), rx=20): k.box(-.030, 0, -.008, .030, .004, .008, 'mt#' + ('a8cc52', '96bf42', 'b8d468')[i % 3], r=.0018, lm=0)
def coldcuts(k, r=.083):
    """brawn in slices, laid like roof tiles"""
    plate13(k, r); g = rng(134)
    for j, (z0, n) in enumerate(((-.024, 6), (.024, 6))):
        for i in range(n):
            with k.at(-.042 + .0165 * i, .018 + .003 * (i % 2), z0 + g.normal(0, .003), ry=g.normal(0, 9), rz=-24): k.box(-.022, 0, -.024, .022, .0055, .024, 'mt#' + ('c08e84', 'b57d74', 'd0a498', 'a86f68')[(i + j) % 4], r=.0025, lm=0)
def sausages(k, r=.084, wedges=0, seed=3):
    """pink sausage in slanting slices; wedges: blocks of pressed pork on them"""
    plate13(k, r); g = rng(135, seed)
    for i in range(17):
        a = i * 2.4; q = r * .72 * math.sqrt((i + .5) / 17)
        with k.at(math.cos(a) * q, .013 + .012 * (1 - i / 17), math.sin(a) * q, ry=math.degrees(-a), rz=g.uniform(-22, -8)): TO.ell(k, (0, 0, 0), (.025, .0028, .017), 'mt#' + ('dc8f8a', 'd48480', 'e39b94')[i % 3], 10, 3)
    for i in range(wedges):
        a = i * 2.2 + .4; q = r * (.18 + .34 * ((i * .618) % 1))
        with k.at(math.cos(a) * q, .028 + .010 * (i % 2), math.sin(a) * q, ry=g.uniform(0, 360), rx=g.uniform(-10, 10)): k.extrude([(0, 0), (.047, 0), (.036, .030), (.015, .040)], 0, .026, 'mt#' + ('d9b7ac', 'cfa79b', 'e2c6ba')[i % 3], lm=0, bottom=True)
def ricebig(k):
    """one of the eating bowls, filled with rice to a round heap as high again as itself"""
    bowl13(k, .061, .056); g = rng(140); f = np.linspace(-.25, 1.5708, 10); t = np.linspace(0, 2 * np.pi, 31); b = np.array([[1 + .016 * math.sin(a * 7 + p * 5) + .012 * math.sin(a * 13 - p * 11) for a in t] for p in f]); k.net(np.array([[(.0545 * math.cos(p) * b[j, i] * math.cos(a), .056 + .058 * math.sin(p) * b[j, i], -.0545 * math.cos(p) * b[j, i] * math.sin(a)) for i, a in enumerate(t)] for j, p in enumerate(f)]), 'feast', lm=0, uv=np.array([[food(3, 0, .5 + .46 * (1 - j / 9) * math.cos(a), .5 + .46 * (1 - j / 9) * math.sin(a)) for a in t] for j in range(10)]))
def heapleaves(k, n, R, h, seed, which=0, L=(.056, .080), wide=(.80, 1.02), tilt=30, reach=100, ruffle=.16, y=0., out=1.):
    """leaves torn and heaped: n of them lying every way on a dome R wide and h high, each lapping over the next, its lip ruffled. which: 0 lettuce, 1 perilla, 2 coriander (the picture herbs17)"""
    g = rng(181, seed); c0 = 1 - math.cos(math.radians(reach)); nu, nv = (5, 6) if which == 0 else (3, 4); U, V = np.linspace(-1, 1, nu), np.linspace(0, 1, nv)
    for i in range(n):
        t = (i + .5) / n; a = i * 2.39996 + g.uniform(-.35, .35); th = math.acos(1 - t * c0); p = np.array([R * math.sin(th) * math.cos(a), h * math.cos(th), -R * math.sin(th) * math.sin(a)]) * out; m = nrm(p / [R * R, h * h, R * R] + g.normal(0, math.tan(math.radians(tilt)) * .6, 3) / R); q = g.normal(0, 1, 3) + [0, .5, 0]; d = nrm(q - m * (q @ m)); s_ = np.cross(m, d); l = g.uniform(*L); w = l * g.uniform(*wide); ph = g.uniform(0, 6.28, 2)
        G = np.array([[p + [0, y, 0] + d * l * (v - .5) + s_ * (w / 2) * u + m * (.06 * l - .17 * l * (2 * v - 1) ** 2 - .15 * w * u * u + ruffle * w * abs(u) ** 1.3 * math.sin(v * 13 + ph[0] + (2.2 if u > 0 else 0)) + ruffle * .8 * w * v ** 3 * math.sin(u * 5 + ph[1])) for u in U] for v in V])
        G[..., 1] = np.maximum(G[..., 1], y - .004); k.net(G, 'herbs17', lm=0, two=True, uv=np.array([[((which + .5 + .49 * u) / 4, .01 + .98 * v) for u in U] for v in V]))
def greens13(k, seed):
    """a bowl heaped with torn lettuce, the leaves small and frilled, a dome of them"""
    bowl13(k, .102, .070)
    with k.at(0, .052, 0): mound(k, .074, .040, 'leafy#7fa643', seed, 0, (15, 4), .2); heapleaves(k, 40, .080, .062, seed, reach=96)
def sauce13(k, c='e9e3c8'): k.lathe([(.022, 0), (.026, .004), (.046, .018), (.048, .022), (.045, .022), (.024, .007), (.001, .006)], 'gl#f0f1ee', 22); k.disc(.037, .0135, 'gl#' + c, 18); g = rng(136); [k.ball(*(lambda q: (q[0], .0145, q[1]))(scattered(g, .034, 1.)), .0026, 'mt#f4f0dc', 5, 3) for _ in range(14)]
def soda13(k):
    """a small bottle of red drink, a red label round its waist, its cap red"""
    k.lathe([(.001, .002), (.026, .002), (.030, .012), (.030, .060)], 'gl#3a1410', 18); k.lathe([(.0302, .050), (.0318, .056), (.0318, .112), (.0302, .118)], 'pl#d42a2c', 20); k.lathe([(.0302, .118), (.030, .135), (.020, .162), (.0135, .172), (.0135, .180)], 'gl#c9a4a2', 18); k.lathe([(.0155, .176), (.0155, .196), (.013, .199), (.001, .199)], 'pl#d42a2c', 16); [k.box(-.012, y, .0316, .012, y + .006, .0322, 'pl#f0e6e2', lm=0) for y in (.074, .088)]
def tumbler(k, c=None, h=.092, r=.040):
    k.lathe([(r * .78, 0), (r * .84, .004), (r, h), (r * .955, h), (r * .84, .012), (.001, .011)], 'glassjar', 16)
    if c: k.lathe([(.001, .0125), (r * .82, .0125), (r * .895, h * .56)], 'tea#' + c, 14); k.disc(r * .895, h * .56, 'tea#' + c, 14)
def evening13(k):
    P = lambda x, z, y=0., **o: k.at(x, y, z, **o)
    for x, z in ((-.310, .025), (.160, -.215)):
        with P(x, z, 0, m=np.diag([.785, .90, .785, 1])): dish(k, 0, 0, 'curry')
    for x, z, kind, r, y in ((-.454, .200, 'bun', .088, 0), (.185, .185, 'bun', .088, .0), (-.105, -.290, 'chicken', .092, 0), (.557, .157, 'chicken', .092, 0), (-.050, -.040, 'mix', .105, .018), (.482, -.010, 'mix', .093, .014)):
        with P(x, z, y): dish(k, 0, 0, kind, r)
    for x, z, f in ((-.560, .015, lambda: greens13(k, 1)), (.354, .114, lambda: greens13(k, 2)), (-.235, -.205, lambda: pickles(k, .070, 1)), (.063, -.115, lambda: pickles(k, .072, 7)), (-.360, -.130, lambda: stalks(k)), (.310, -.160, lambda: platter(k)), (.485, -.180, lambda: coldcuts(k)), (.140, .012, lambda: sausages(k, .084, 5, 7)), (-.130, .092, lambda: sausages(k, .084, 6, 4)), (-.510, -.150, lambda: sausages(k, .084, 5, 5)), (.420, .257, lambda: ricebig(k)), (.620, -.020, lambda: sauce13(k)), (-.090, -.165, lambda: sauce13(k, 'c9a050'))):
        with P(x, z): f()
    for i, (x, z) in enumerate(((-.148, .345), (.196, .335), (.311, -.347), (.690, -.170), (.700, .080), (-.380, -.335), (-.735, -.200), (-.590, -.355), (-.010, -.372))): ricebowl(k, x, z, i)
    for x, z, c in ((.026, .190, 'c98f2a'), (-.236, .236, None), (.290, .345, 'c98f2a'), (.600, -.262, None), (.742, -.040, '2a0f14'), (-.268, -.362, None), (-.545, .290, '2a0f14'), (-.640, -.150, '2a0f14'), (-.490, -.345, None)):
        with P(x, z): tumbler(k, c)
    with P(.493, -.318): k.lathe([(.0185, 0), (.0250, .050), (.0262, .052), (.0240, .052), (.0172, .003), (.001, .002)], 'pl#eceadf', 18)
    for x, z in ((-.345, .312), (-.655, -.050)):
        with P(x, z): soda13(k)
    for x, z, a in ((.60, -.17, 24), (-.62, -.315, 170), (-.40, -.28, 186), (.06, -.352, 178), (.27, .330, 62), (-.70, .200, 100)): chopsticks(k, x, z, a)
