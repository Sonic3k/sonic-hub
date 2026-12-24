"""what stood in the hall: the leather sofa and the walnut table of 11/2013, the screen's television, the altar, the dining set, and what came later"""
from nhkitchen import *
def puff(k, x0, y0, z0, x1, y1, z1, mat, r=.04, bulge=.02, gx=(), gz=(), gd=.012, gw=.02, lm=40, nx=None, nz=None, steps=4):
    """a cushion: upright sides, a rounded rim, a swelling top with stitched furrows at gx, gz"""
    r = min(r, (y1 - y0) * .9, (x1 - x0) * .45, (z1 - z0) * .45); m = 5; a = np.linspace(0, math.pi / 2, m); rows = []; nrmls = []
    def outline(d):
        P, N = [], []; rc = max(r - d, 0)
        for cx, cz, a0 in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270)):
            for t in np.radians(np.linspace(a0, a0 + 90, 5)): P.append((cx + rc * math.cos(t), cz + rc * math.sin(t))); N.append((math.cos(t), math.sin(t)))
        return np.array(P), np.array(N)
    ys = [(0, y0, 0)] + [(r * (1 - math.cos(t)), y1 - r + r * math.sin(t), t) for t in np.linspace(0, math.pi / 2, steps + 1)]
    for d, y, t in ys: P, N = outline(d); rows.append(np.stack([P[:, 0], np.full(len(P), y), P[:, 1]], 1)[::-1]); nrmls.append(np.stack([N[:, 0] * math.cos(t), np.full(len(P), math.sin(t)), N[:, 1] * math.cos(t)], 1)[::-1])
    k.ring(np.array(rows), np.array(nrmls), mat, lm=lm); X0, X1, Z0, Z1 = x0 + r, x1 - r, z0 + r, z1 - r; nx = nx or max(8, int((X1 - X0) / .035)); nz = nz or max(8, int((Z1 - Z0) / .035))
    def f(u, v):
        x = X0 + (X1 - X0) * u; z = Z1 - (Z1 - Z0) * v; q = (1 - abs(2 * u - 1) ** 4) * (1 - abs(2 * v - 1) ** 4); h = bulge * q
        for g in gx: h = h - gd * np.exp(-((x - g) / gw) ** 2) * q ** .3
        for g in gz: h = h - gd * np.exp(-((z - g) / gw) ** 2) * q ** .3
        return np.stack([x, y1 + h, z], -1)
    u, v = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1)); k.net(f(u, v), mat, lm=lm)
def roll(k, x0, x1, r, mat, sq=1., lm=40, n=16):
    """a fat roll along x with rounded ends, its axis at y 0, z 0"""
    L = x1 - x0; t = np.linspace(0, 1, 11); e = np.minimum(t, 1 - t) * L; w = np.sqrt(np.clip(1 - np.clip(1 - e / (r * .8), 0, 1) ** 2, .02, 1)); a = np.linspace(0, 2 * math.pi, n, endpoint=False); P = np.array([[[x0 + L * q, r * s * math.sin(b) * sq, r * s * math.cos(b)] for b in a] for q, s in zip(t, w)]); N = np.array([[[0, math.sin(b), math.cos(b)] for b in a] for q in t]); N[0] = N[0] * .3 + [-1, 0, 0]; N[-1] = N[-1] * .3 + [1, 0, 0]; k.ring(P, nrm(N), mat, lm=lm, flip=True)
    for i, s in ((0, -1), (10, 1)): c = P[i]; k.add(np.concatenate([[c.mean(0)], c]), np.tile([s, 0, 0], (n + 1, 1)), np.zeros((n + 1, 2)), [[0, 1 + j, 1 + (j + 1) % n] if s > 0 else [0, 1 + (j + 1) % n, 1 + j] for j in range(n)][::1 if s < 0 else 1], mat, flip=s > 0) if 0 else None
def sofa(k, ph):
    """beige leather, a long seat with a chaise on the window's side, four backs with headrests that tilt (19/11/2013)"""
    m = 'leather2'; Z1 = 8.13; zf = 7.10; x0, x1 = .27, 3.56; ax = .30; xs = [x1 - ax - i * .70 for i in range(5)]
    # base, feet
    k.box(x0 + .02, .07, zf + .03, x1 - .02, .27, Z1 - .02, m, r=.02, lm=40); k.box(x0 + .02, .07, 6.16, 1.13, .27, zf + .1, m, r=.02, lm=40)
    for q in ((x1 - .34, zf + .08, x1 - .04, zf + .34), (x1 - .34, 7.75, x1 - .04, 8.0), (x0 + .08, 6.22, x0 + .34, 6.42), (.80, 6.22, 1.08, 6.42), (1.9, zf + .1, 2.2, zf + .3)): k.box(q[0], 0, q[1], q[2], .07, q[3], 'gloss', r=.004, lm=0)
    # seat: three squares, and the chaise with its furrows
    for i in range(3): a, b = xs[i + 1], xs[i]; puff(k, a + .003, .262, zf, b - .003, .43, 7.86, m, .045, .018, [(a + b) / 2], [7.42], .010, .018)
    puff(k, x0 + .20, .262, 6.13, xs[3] - .003, .43, 7.86, m, .045, .014, [x0 + .20 + (xs[3] - x0 - .20) * q for q in (.33, .67)], [6.62, 7.12, 7.55], .010, .018)
    # arms: the door's end broad with stitched panels outside, the window's end short
    puff(k, x1 - ax, .07, zf + .0, x1 - .03, .555, 8.10, m, .03, .0); puff(k, x1 - ax - .01, .555, zf - .02, x1, .635, 8.12, m, .035, .006)
    for i in range(3): z = zf + .05 + i * .335; k.at(0, 0, 0); put(k, lambda: puff(k, z, -.51, -.03, z + .32, -.03, .022, m, .02, .008, lm=30) if 0 else k.box(x1 - .04, .10, z, x1 - .005, .52, z + .32, m, r=.022, lm=40), 0, 0, 0)
    puff(k, x0, .07, 6.90, x0 + .20, .52, 8.10, m, .03, .0); puff(k, x0 - .01, .52, 6.84, x0 + .27, .60, 8.12, m, .035, .006)
    # backs: a leaning cushion and a headrest rolled over it
    for i in range(4):
        a, b = xs[i + 1] if i < 4 else 0, xs[i]
        if i == 3: a = x0 + .20
        with k.at((a + b) / 2, .39, 7.70, rx=-78): puff(k, -(b - a) / 2 - .012, -.14, -.02, (b - a) / 2 + .012, .08, .27, m, .07, .020, lm=40, steps=5)
        with k.at((a + b) / 2, .635, 7.80, rx=-66): puff(k, -(b - a) / 2 - .018, -.10, -.02, (b - a) / 2 + .018, .075, .235, m, .085, .012, lm=40, steps=6)
    k.box(x0 + .05, .2, 7.95, x1 - .05, .60, Z1, m, r=.03, lm=20)
    k.solid((x0, 0, 7.05), (x1, .9, Z1)); k.solid((x0, 0, 6.12), (1.16, .6, 7.1))
def cushions(k, ph):
    q = lambda x, y, z, c, ry=0, rx=-68, rz=0, w=.44, t=.15: put(k, lambda: pillow(k, w, w, t, c, n=12), x, y, z, ry=ry, rx=rx, rz=rz)
    R_, G = 'cl#7a1b27', 'cl#55585a'
    if ph == 'moi': q(3.10, .60, 7.50, R_, -40, -60); q(1.42, .62, 7.60, R_, 18, -62); q(.86, .60, 7.62, R_, 10, -66); q(.95, .52, 7.35, G, 8, -30)
    elif ph == 'he14': q(2.98, .50, 7.42, R_, -20, -8); q(1.05, .50, 7.30, R_, 30, -20); q(.72, .60, 7.50, R_, 5, -62); q(.90, .48, 6.98, G, 20, -8)
    elif ph == 'n16': q(2.95, .60, 7.60, 'cl#c9c0b2', -12, -62); q(2.6, .62, 7.62, 'cl#2f4f5a', 8, -62); q(1.5, .60, 7.58, 'cl#e6dfd2', 6, -62); q(.75, .60, 7.5, 'cl#2f4f5a', 10, -60)
    elif ph == 'n19': q(3.02, .60, 7.60, 'cl#8a9298', -14, -62); q(1.1, .60, 7.55, 'cl#3c5a62', 10, -62); q(.72, .60, 7.50, 'cl#cfc6b4', 6, -62)
def rtube(w, h, r, n=7):
    """a rectangle with rounded corners, anticlockwise from the lower right (x, y)"""
    o = []
    for cx, cy, a0 in ((w / 2 - r, r, -90), (w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180)): o += [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.radians(np.linspace(a0, a0 + 90, n))]
    return o
def lowtable(k, x, z, ph):
    """the walnut table bent round its ends, black glass on top, open underneath (19/11/2013)"""
    W, Dp, H = 1.24, .76, .355; m = 'walnut'
    with k.at(x, .065, z):
        A, B = np.array(rtube(W, H, .075)), np.array(rtube(W - .09, H - .09, .045)) + [0, .045]; n = len(A); L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[A, A[:1]], axis=0).T))]
        for P, s, lm in ((A, 1, 60), (B, -1, 40)):
            t = np.gradient(np.r_[P[-1:], P, P[:1]], axis=0)[1:-1]; N = nrm(np.stack([t[:, 1], -t[:, 0]], 1)) * s; rows = np.array([np.c_[P, np.full(n, zz)] for zz in (Dp / 2, -Dp / 2)]); nn = np.array([np.c_[N, np.zeros(n)]] * 2); U = np.stack([np.r_[[np.r_[L[:-1], L[-1]]] * 2], np.r_[[np.zeros(n + 1), np.full(n + 1, Dp)]]], 2) if 0 else None
            Q = np.concatenate([rows, rows[:, :1]], 1); M_ = np.concatenate([nn, nn[:, :1]], 1); uv = np.stack([np.tile(np.array([0, Dp])[:, None], (1, n + 1)), np.tile(L, (2, 1))], 2); T = [t_ for i in range(n) for t_ in ([i, i + 1, n + 1 + i + 1], [i, n + 1 + i + 1, n + 1 + i])]; T = np.array(T); T = T[:, ::-1] if s > 0 else T; k.add(Q.reshape(-1, 3), M_.reshape(-1, 3), uv.reshape(-1, 2), T, m, np.stack([uv[..., 1], uv[..., 0]], 2).reshape(-1, 2), lm)
        for zz, s in ((Dp / 2, 1), (-Dp / 2, -1)): T = [t_ for i in range(n) for t_ in ([i, (i + 1) % n, n + (i + 1) % n], [i, n + (i + 1) % n, n + i])]; T = np.array(T); k.add(np.r_[np.c_[A, np.full(n, zz)], np.c_[B, np.full(n, zz)]], np.tile([0, 0, s], (2 * n, 1)), np.r_[A, B], T if s > 0 else T[:, ::-1], m, lm=0)
        k.box(-W / 2 + .10, H + .001, -Dp / 2 + .025, W / 2 - .10, H + .007, Dp / 2 - .025, 'blackglass', r=.002, lm=60); k.box(-W / 2 + .05, .05, -.008, W / 2 - .05, H - .05, .008, m, lm=30)
        for sx in (-1, 1):
            for sz in (-1, 1): k.cyl((sx * .48, -.065, sz * .28), (sx * .48, 0, sz * .28), .028, 'pl#151517', n=12)
    k.solid((x - W / 2, 0, z - Dp / 2), (x + W / 2, .43, z + Dp / 2))
def teaset(k, x, y, z):
    """the white tea things on their tray"""
    with k.at(x, y, z, ry=12):
        k.box(-.19, 0, -.12, .19, .012, .12, 'pl#e6e4dc', r=.005, lm=0); [k.box(*q, 'pl#e6e4dc', r=.004, lm=0) for q in ((-.19, .012, -.12, .19, .026, -.11), (-.19, .012, .11, .19, .026, .12), (-.19, .012, -.11, -.18, .026, .11), (.18, .012, -.11, .19, .026, .11))]
        put(k, lambda: (k.lathe([(.035, 0), (.055, .02), (.062, .05), (.05, .085), (.03, .098), (.012, .104), (.014, .116), (1e-4, .12)], 'gl#f4f3ef', 22), k.tube([(.055, .04, 0), (.085, .06, 0), (.1, .09, 0)], [.012, .009, .006], 'gl#f4f3ef', n=8), k.tube([(-.055, .075, 0), (-.085, .08, 0), (-.09, .045, 0), (-.058, .03, 0)], .006, 'gl#f4f3ef', n=6)), .10, .012, -.02)
        for i, (a, b) in enumerate(((-.13, -.06), (-.03, -.07), (-.13, .05), (-.03, .05))): put(k, lambda: (plate(k, .052), k.lathe([(.018, .006), (.032, .02), (.036, .045), (.034, .045), (.02, .012), (1e-4, .012)], 'gl#f4f3ef', 16)), a, .012, b)
def tissue(k, c='silver'): k.box(-.12, 0, -.06, .12, .075, .06, c, r=.004, lm=0); k.sheet(lambda u, v: np.array([(u - .5) * .12 * (1 - .4 * v), .075 + .075 * v + .012 * np.sin(u * 9), .012 * np.sin(u * 7 + v * 3)]), 9, 6, 'pa#f6f5f2', lm=0, two=True)
def pstool(k, c='e9e6d8', h=.44):
    """a plastic stool: broad moulded legs joined by a skirt and a rung"""
    k.box(-.15, h - .028, -.13, .15, h, .13, 'pl#' + c, r=.013, lm=30); q = lambda *a: k.add(np.array(a, float), np.tile(nrm(np.cross(np.array(a[1]) - a[0], np.array(a[3]) - a[0])), (4, 1)), [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'pl2#' + c, lm=0)
    for sx in (-1, 1):
        for sz in (-1, 1):
            T, B = (sx * .145, h - .02, sz * .125), (sx * .172, 0, sz * .152); w = .075
            p = [B, (B[0] - sx * w * .8, 0, B[2]), (T[0] - sx * w * 1.15, T[1], T[2]), T]; q(*(p if sx * sz < 0 else p[::-1])); p = [B, (B[0], 0, B[2] - sz * w * .8), (T[0], T[1], T[2] - sz * w * 1.15), T]; q(*(p if sx * sz > 0 else p[::-1]))
    for y0, y1, e in ((h - .10, h - .02, .004), (.16, .20, .018)):
        for s in (-1, 1): k.box(-.14 - e * .5, y0, s * (.125 + e) - .003, .14 + e * .5, y1, s * (.125 + e) + .003, 'pl#' + c, lm=0); k.box(s * (.145 + e) - .003, y0, -.12 - e * .5, s * (.145 + e) + .003, y1, .12 + e * .5, 'pl#' + c, lm=0)
    k.solid((-.16, 0, -.15), (.16, h, .15))
def basket(k, c='1f3f9a'):
    k.lathe([(.10, 0), (.105, .01), (.135, .26), (.142, .262), (.142, .27), (.13, .27), (.10, .012), (1e-4, .012)], 'pl#' + c, 20)
def wbasket(k, c='1f3f9a', bag_=True):
    """a square blue basket of plastic lattice, a thin bag hung in it"""
    B, T_, H = .095, .125, .27; w = lambda y: B + (T_ - B) * y / H; m = 'pl#' + c
    for r_ in range(4):
        with k.at(0, 0, 0, ry=90 * r_):
            for u in np.linspace(-1, 1, 8)[:-1]: beam(k, (u * w(0), .004, w(0)), (u * w(H), H, w(H)), .012, .004, m, up=(0, 0, 1), lm=0)
            for y in (.012, .055, .098, .141, .184, .227): beam(k, (-w(y), y, w(y)), (w(y), y, w(y)), .004, .014, m, lm=0)
            beam(k, (-w(H), H - .008, w(H)), (w(H), H - .008, w(H)), .010, .026, m, lm=0)
    k.box(-B, 0, -B, B, .006, B, m, lm=0); q = np.random.default_rng(4).uniform(0, 6, 3); f = lambda a: 1 / max(abs(math.cos(a)), abs(math.sin(a)))
    def bag(u, v):
        a = -u * 2 * math.pi; e = np.array([1 / np.maximum(np.abs(np.cos(b)), np.abs(np.sin(b))) for b in np.atleast_1d(a).ravel()]).reshape(np.shape(a)) ** .8; y = np.interp(v, [0, .75, .85, 1], [.05, H + .015, H + .02, H - .055]); r_ = np.interp(v, [0, .75, .85, 1], [.080, .112, .128, .140]) * e * (1 + .05 * np.sin(u * 44 + q[0]) + .04 * np.sin(u * 27 + v * 6 + q[1])); return np.array([r_ * np.cos(a), y + .008 * np.sin(u * 31 + q[2]), r_ * np.sin(a)])
    bag_ and k.sheet(bag, 40, 9, 'cup', lm=0, two=True)
def cube(k): puff(k, -.20, .0, -.20, .20, .40, .20, 'leather2', .03, .008); k.solid((-.2, 0, -.2), (.2, .4, .2))
def aircon(k, L=.80):
    """a split unit's indoor half: its back at z 0"""
    o = [(0, 0), (.13, 0), (.19, .05), (.205, .12), (.20, .24), (.17, .29), (0, .295)]; n = len(o)
    with k.at(0, 0, 0): k.extrude([(z, -y) for z, y in o], -L / 2, L / 2, 'pl#f1f0ea', lm=0, bottom=True) if 0 else None
    P = np.array(o)
    for i in range(n - 1): a, b = P[i], P[i + 1]; k.quad((-L / 2, a[1], a[0]), (L / 2, a[1], a[0]), (L / 2, b[1], b[0]), (-L / 2, b[1], b[0]), 'pl#f1f0ea', lm=40)
    for s in (-1, 1): q = [[s * L / 2, y, z] for z, y in o]; T = [[0, i, i + 1] for i in range(1, n - 1)]; k.add(q, [[s, 0, 0]] * n, P, T if s < 0 else [t[::-1] for t in T], 'pl#e9e8e1', lm=0)
    k.box(-L / 2 + .05, .012, .11, L / 2 - .05, .045, .186, 'pl#24262a', lm=0); k.box(-L / 2 + .04, .035, .15, L / 2 - .04, .042, .20, 'pl#f1f0ea', r=.003, lm=0)
def tv(k, on, w=1.09, h=.635):
    """the television of 2014 on its ring"""
    k.box(-w / 2, .05, -.03, w / 2, .05 + h, .012, 'gl#0b0b0d', r=.004, lm=30); k.quad((-w / 2 + .016, .068, .0125), (w / 2 - .016, .068, .0125), (w / 2 - .016, .036 + h, .0125), (-w / 2 + .016, .036 + h, .0125), 'tvshow', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('screen', 1, (-w / 2 + .02, .07, .02), (w - .04, 0, 0), (0, h - .04, 0)); k.box(-.05, .02, -.02, .05, .06, .0, 'silver', r=.004, lm=0)
    t = np.linspace(0, 2 * math.pi, 40, endpoint=False); k.tube([(.24 * math.cos(a), .008, .02 + .12 * math.sin(a)) for a in t], .008, 'silver', n=8, closed=True); k.box(-.03, .0, -.10, .03, .012, .12, 'silver', r=.003, lm=0)
def tower(k): k.box(-.085, 0, -.085, .085, .012, .085, 'gloss', r=.004, lm=0); k.box(-.045, .012, -.05, .045, .56, .05, 'gl#101012', r=.006, lm=30); k.box(-.04, .05, .05, .04, .54, .054, 'mt#1a1a1c', lm=0)
def telly(k, ph, x=1.64, z=4.30):
    with k.at(x, .624, z): tv(k, True)
    for s in (-.73, .73): put(k, lambda: tower(k), x + s, .624, z + .02)
    # under it: the subwoofer, boxes, a player
    k.box(.56, .07, 4.20, .72, .40, 4.42, 'gl#121214', r=.004, lm=0); y = .392
    k.box(1.20, y, 4.16, 1.42, y + .045, 4.36, 'pl#dcdcda', r=.004, lm=0); k.box(1.46, y, 4.14, 1.90, y + .055, 4.42, 'gloss', r=.003, lm=0); k.box(1.28, y + .02, 4.361, 1.29, y + .026, 4.363, 'led', lm=0); k.box(1.92, y, 4.18, 2.12, y + .02, 4.36, 'pa#2a6ab8', lm=0); k.box(1.93, y + .02, 4.19, 2.11, y + .035, 4.35, 'pa#c8b83a', lm=0)
    with k.at(.72, 1.043, 4.22, ry=20): k.box(-.05, 0, -.02, .05, .012, .02, 'pl#2a5a8a', lm=0); field(k, [(-.05, .012), (.05, .012), (.065, .09), (0, .15), (-.065, .09)], [(0, 0), (.004, .01), (.012, .012)], 'gl#5fb8dc', lm=0)
def altar(k):
    """the yellow carved altar against the boarded back of the screen (4/7/2014)"""
    m = 'altarw'; x0, x1, z0, z1, H = .56, 1.95, 3.30, 3.945, 1.24; W = x1 - x0
    with k.at((x0 + x1) / 2, 0, z1, ry=180):                                       # looks to the dining side: its own z runs to the front
        d = z1 - z0; w = W / 2; k.box(-w, H - .05, 0, w, H, d + .03, m, r=.012, grain='x', lm=60); k.box(-w + .02, H - .085, .01, w - .02, H - .05, d + .01, m, r=.008, grain='x'); k.box(-w + .04, .16, .02, w - .04, H - .085, d - .03, m, r=.004, grain='x', lm=60)
        for s in (-1, 1): k.box(s * (w - .06) - .03, .10, d - .06, s * (w - .06) + .03, H - .085, d - .005, m, r=.01, grain='y'); [k.ball(s * (w - .06), y, d + .002, .020, m, 10, 7) for y in np.linspace(.22, H - .14, 12)]
        k.box(-w, .12, 0, w, .17, d + .02, m, r=.012, grain='x')
        foot = [(-w + .02, .12), (-w + .0, 0), (-w + .13, 0), (-w + .17, .05), (-.30, .06), (-.18, .02), (.18, .02), (.30, .06), (w - .17, .05), (w - .13, 0), (w, 0), (w - .02, .12)]
        with k.at(0, 0, d - .02): field(k, foot[::1], [(0, 0), (0, .02), (.006, .026)], m, lm=0)
        # panels: a middle door between two pairs of carved ones
        for a, b in ((-w + .11, -w + .30), (-w + .32, -.20), (-.18, .18), (.20, w - .32), (w - .30, w - .11)):
            for y0, y1 in ((.22, .40), (.44, .92), (.96, H - .12)):
                q = rect(a, y0, b, y1)
                with k.at(0, 0, d - .03): field(k, q, [(0, 0), (.0, .012), (.012, .016), (.022, .004), (.028, .004), (.045, .014)], m, lm=0)
                c, e = (a + b) / 2, (y0 + y1) / 2; rr = min(b - a, y1 - y0) * .26
                with k.at(c, e, d - .014): [k.ball(rr * 1.05 * math.cos(t), rr * (1.6 if y1 - y0 > .3 else .7) * math.sin(t), .0, rr * .30, m, 8, 5, sy=.9) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]; k.ball(0, 0, 0, rr * .5, m, 10, 6)
        # the raised step at its back, fretwork at both ends
        k.box(-w + .10, H, .02, w - .10, H + .14, .22, m, r=.006, grain='x'); k.box(-w + .08, H + .14, .01, w - .08, H + .165, .25, m, r=.008, grain='x')
        for s in (-1, 1): X = s * (w - .03); [k.tube([(X, H + y0, z_), (X, H + y1, z_ + dz)], .008, m, n=6) for y0, y1, z_, dz in ((0, .22, .06, 0), (.22, .22, .06, .10), (.22, .12, .16, 0), (.12, .12, .16, .12), (.12, .0, .28, .0), (0, .07, .40, .06))]
        # on it: bowl of incense, vases, candle lamps, fruit
        put(k, lambda: k.lathe([(.05, 0), (.07, .02), (.085, .07), (.08, .1), (.075, .1), (.078, .07), (1e-4, .06)], 'gl#e8e4d8', 24), 0, H, .42); [k.cyl((q * .012, H + .06, .42), (q * .02, H + .30, .42 + .01 * q), .0022, 'mt#a83a2a', n=4) for q in (-2, -1, 0, 1, 2)]
        for s in (-1, 1): put(k, lambda: (vase(k, .26, .06, 'dfe4ea'), flowers(k, ['e8c23a', 'f0d86a', 'd8a82a'], n=16, h=.24, sp=.11, y=.22, seed=5 + s, r=.022)), s * .42, H, .40); put(k, lambda: (k.lathe([(.035, 0), (.04, .01), (.012, .03), (.012, .16), (.03, .18)], 'brass', 16), k.lathe([(.022, .18), (.026, .22), (.012, .27), (1e-4, .28)], 'candle', 12)), s * .24, H, .44)
        with k.at(-.36, H, .52): [k.tube([(-.07 + i * .025, .02, 0), (-.05 + i * .025, .05, .05), (-.02 + i * .02, .10, .07), (0, .14, .02)], [.012, .018, .017, .006], 'mt#e2c22e', n=7) for i in range(6)]
        k.lamp('altar', 0, (0, H + .28, .5), r=.02)
    k.solid((x0, 0, z0), (x1, 1.3, z1))
def dchair(k, m='dinew'):
    """the dining chair: a tall bowed back of slats"""
    W, Dp, sh, H = .43, .42, .45, 1.0; a = W / 2 - .02
    for x in (-a, a): beam(k, (x * .96, 0, Dp / 2 - .02), (x * .96, sh - .02, Dp / 2 - .025), .036, .04, m, up=(0, 0, 1), r=.004); P = [(x, 0, -Dp / 2 - .05), (x, .25, -Dp / 2 + .0), (x, sh, -Dp / 2 + .01), (x, .72, -Dp / 2 - .03), (x, H - .03, -Dp / 2 - .10)]; [beam(k, P[i], P[i + 1], .030, .040, m, up=(0, 0, 1), r=.004) for i in range(4)]
    k.box(-W / 2, sh - .025, -Dp / 2, W / 2, sh, Dp / 2 + .01, m, r=.01, grain='z', lm=40); [k.box(-a + .017, sh - .080, z - .01, a - .017, sh - .025, z + .01, m, lm=52) for z in (Dp / 2 - .03, -Dp / 2 + .02)]; [k.box(x - .009, sh - .080, -Dp / 2 + .032, x + .009, sh - .025, Dp / 2 - .046, m, lm=52) for x in (-a, a)]; [beam(k, (x, .20, -Dp / 2 + .012), (x, .18, Dp / 2 - .042), .016, .026, m, lm=0) for x in (-a, a)]; k.box(-a + .009, .185, -.01, a - .009, .21, .01, m, lm=0)
    t = np.linspace(-1, 1, 9); z = lambda y: np.interp(y, [sh, .72, H], [-Dp / 2 + .01, -Dp / 2 - .03, -Dp / 2 - .10])
    top = [(x * (a + .018), H - .02 + .035 * (1 - x * x), z(H) - .02 * (1 - x * x)) for x in t]; [beam(k, top[i], top[i + 1], .022, .085, m, up=(0, 1, 0), r=.004, lm=0) for i in range(8)]; beam(k, (-a + .016, .56, z(.56) - .004), (a - .016, .56, z(.56) - .004), .018, .05, m, r=.003, lm=52)
    for x in np.linspace(-a + .06, a - .06, 6): P = [(x, y, z(y) - .008 - .014 * (1 - (x / a) ** 2)) for y in (.58, .72, .86, H - .05)]; [beam(k, P[i], P[i + 1], .010, .030, m, up=(1, 0, 0), lm=0) for i in range(3)]
    k.solid((-W / 2, 0, -Dp / 2 - .1), (W / 2, .95, Dp / 2))
def dining(k, ph):
    """a light-coloured table with a glass top and six slat-backed chairs"""
    m = 'dinew'; x0, x1, z0, z1, H = .80, 2.30, .92, 1.70, .745
    if ph == 'n23': x0, x1, z0, z1 = 1.0, 2.5, 1.5, 2.28
    for x in (x0 + .045, x1 - .045):
        for z in (z0 + .045, z1 - .045): k.box(x - .04, 0, z - .04, x + .04, .60, z + .04, m, r=.005, grain='y', lm=30); k.box(x - .045, .61, z - .045, x + .045, H - .03, z + .045, m, r=.005, grain='y', lm=30)
    k.box(x0 + .05, H - .12, z0 + .02, x1 - .05, H - .03, z0 + .045, m, r=.003, grain='x', lm=30); k.box(x0 + .05, H - .12, z1 - .045, x1 - .05, H - .03, z1 - .02, m, r=.003, grain='x', lm=30); k.box(x0 + .02, H - .12, z0 + .05, x0 + .045, H - .03, z1 - .05, m, r=.003, grain='z', lm=30); k.box(x1 - .045, H - .12, z0 + .05, x1 - .02, H - .03, z1 - .05, m, r=.003, grain='z', lm=30)
    k.box(x0, H - .03, z0, x1, H, z1, m, r=.006, grain='x', lm=60); k.box(x0 + .005, H + .001, z0 + .005, x1 - .005, H + .008, z1 - .005, 'glasstop', r=.003, lm=0); k.solid((x0, 0, z0), (x1, H, z1))
    Q = {'he14': [(1.22, 1.98, 0), (1.80, 1.93, 0), (1.78, .56, 180), (2.62, 1.22, 90)], 'moi': [(1.22, 1.96, 0), (1.80, 1.96, 0), (1.25, .56, 180), (1.80, .56, 180)], 'n16': [(1.22, 1.96, 0), (1.80, 1.96, 0), (1.25, .62, 180), (1.80, .62, 180)], 'n19': [(1.22, 1.96, 0), (1.80, 1.96, 0), (1.25, .62, 180), (1.80, .62, 180)], 'n23': [(2.0, 2.52, 4)]}[ph]
    for x, z, r in Q: put(k, lambda: dchair(k), x, 0, z, ry=180 + r)
def leafy(k, x, y0, z, n, R_, hh, c, rg):
    """a pot of glossy leaves"""
    with k.at(x, y0, z):
        k.lathe([(.028, 0), (.040, .05), (.043, .06), (.036, .056), (1e-4, .05)], 'gl#ece8de', 18)
        for q in range(n):
            a = q * 2.4; l = R_ * rg.uniform(.7, 1.1); up = rg.uniform(.35, 1.25); d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); w_ = l * .24; h0 = .055 + hh * rg.uniform(.1, 1)
            k.sheet(lambda u, v: np.array([(d[0] * l * v * math.cos(up)) + e[0] * w_ * (u - .5) * 2 * np.sin(np.pi * np.clip(v * .92 + .06, 0, 1)), h0 + l * v * math.sin(up) - .35 * l * v * v, (d[1] * l * v * math.cos(up)) + e[1] * w_ * (u - .5) * 2 * np.sin(np.pi * np.clip(v * .92 + .06, 0, 1))]), 2, 5, 'blade#' + c[q % len(c)], lm=0, two=True)
def dressings(k, ph):
    """the small things on tables and shelves"""
    H = .752
    if ph == 'he14':
        put(k, lambda: (plate(k, .12), [k.at(0, 0, 0) and k.tube([(.09 * math.cos(a), .02, .09 * math.sin(a)), (.03 * math.cos(a + .6), .05, .03 * math.sin(a + .6)), (.05 * math.cos(a + 2), .055, .05 * math.sin(a + 2))], .004, 'mt#3f7f2a', n=4) for a in np.arange(22) * .53]), 1.75, H, 1.42); put(k, lambda: bowl(k, .11, .07), 1.40, H, 1.20); put(k, lambda: bowl(k, .06, .05), 1.28, H, 1.02); put(k, lambda: bottle(k, .24, .033, '3a1a10', 'c8322c'), 1.05, H, 1.12)
        put(k, lambda: k.sheet(lambda u, v: np.array([.10 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .12 * np.sin(u * 31)), .16 * np.sin(v * 1.5) + .001, .08 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .12 * np.sin(u * 25 + 1))]), 24, 8, 'pl#d8d8c0', lm=0), 1.02, H, 1.38)
        # the low table: remote controls, tissue box, bottle, a cup
        put(k, lambda: pstool(k, '2f55b4'), 1.90, 0, 3.02, ry=12)                                    # (the blue one before the altar, 4/7/2014)
        y = .43; put(k, lambda: tissue(k), 2.10, y, 6.22, ry=-12); put(k, lambda: bottle(k, .23, .032, 'cfe0e8', '2a5ab8', label='2a6ab8', mat='cup'), 1.86, y, 6.16); [put(k, lambda: k.box(-.09, 0, -.022, .09, .018, .022, 'pl#' + c, r=.005, lm=0), x, y, z, ry=r) for x, z, r, c in ((2.0, 6.48, 20, 'e6e6e2'), (2.32, 6.28, -8, 'c8c8c6'), (2.18, 6.60, 5, '1c1c1f'))]; put(k, lambda: bowl(k, .055, .05), 1.92, y, 6.36); put(k, lambda: wbasket(k, bag_=False), 3.16, 0, 6.02); put(k, lambda: (pstool(k), k.at(0, .05, 0)), .52, 0, 5.12)
        put(k, lambda: standfan(k, 1.12, 'd8dade', '8d9296', 'b8c4c8', .22), .34, 0, .42, ry=30)
    if ph == 'moi':                                                                   # Tết: 2/2/2014, each thing where that evening's picture has it
        y = .43; teaset(k, 2.76, y, 6.14); wh = 'gl#f4f3ef'; rg = np.random.default_rng(22)
        put(k, lambda: (k.lathe([(.05, 0), (.12, .035), (.15, .045), (.125, .04), (1e-4, .008)], 'gl#58a63c', 24), [k.ball(-.04 + .052 * math.cos(a), .06, .052 * math.sin(a), .032, 'mt#e8772a', 12, 8) for a in np.arange(5) * 1.257], [k.ball(.075 + rg.normal(0, .022), .045 + abs(rg.normal(0, .016)), rg.normal(0, .034), .0115, 'gl#241326', 8, 6) for _ in range(30)]), 2.12, y, 6.54)
        put(k, lambda: (k.lathe([(.13, 0), (.15, .02), (.15, .045), (.14, .045), (.13, .012), (1e-4, .008)], 'gl#eab4bc', 8), [k.box(q[0] - .012, .010, q[1] - .008, q[0] + .012, .024, q[1] + .008, 'mt#' + ('f0e6dc', 'c8384a', 'e8c8a0', 'f4f0ea')[n % 4], r=.003, lm=0) for n, q in enumerate(rg.normal(0, .045, (18, 2)))]), 2.32, y, 6.36, ry=20)
        for x, z, r in ((2.58, 6.45, 12), (2.45, 6.30, 30)): put(k, lambda: (k.box(-.055, 0, -.055, .055, .072, .055, wh, r=.016, lm=0), k.box(-.058, .074, -.058, .058, .092, .058, wh, r=.012, lm=0), k.ball(0, .100, 0, .011, wh, 10, 8)), x, y, z, ry=r)
        put(k, lambda: (k.lathe([(.050, 0), (.058, .012), (.060, .055), (.054, .064)], 'cup', 20), k.cyl((0, .004, 0), (0, .036, 0), .048, 'mt#8c5c38', n=16)), 2.34, y, 6.13); put(k, lambda: (k.box(-.075, 0, -.05, .075, .085, .05, 'cup', r=.012, lm=0), k.box(-.066, .004, -.042, .066, .040, .042, 'pa#ece6d8', r=.006, lm=0)), 1.97, y, 6.32, ry=10)
        for x, z in ((1.80, 6.50), (1.79, 6.38)): put(k, lambda: k.lathe([(.030, 0), (.034, .01), (.038, .11), (.034, .11), (.030, .014), (1e-4, .014)], 'gl#12231c', 16), x, y, z)
        [put(k, lambda: k.box(-.09, 0, -.022, .09, .018, .022, 'pl#' + c, r=.005, lm=0), x, y, z, ry=r) for x, z, r, c in ((2.62, 6.60, 38, 'e9e9e4'), (2.84, 6.52, -12, '1c1c1f'))]
        [put(k, lambda: k.box(-a / 2, 0, -b / 2, a / 2, h_, b / 2, m_, r=.006, lm=0), x, .118, z, ry=r) for x, z, r, a, b, h_, m_ in ((2.76, 6.08, 6, .24, .14, .10, 'pa#e4e0ee'), (2.50, 6.08, -3, .24, .13, .15, 'pa#8d7f74'), (2.24, 6.09, 4, .22, .12, .14, 'pa#dcd6e6'), (2.02, 6.10, -8, .17, .12, .08, 'pl#4f9a3a'))]
        [put(k, lambda: cube(k), x, 0, z, ry=r) for x, z, r in ((2.62, 5.47, 8), (2.17, 5.41, 1), (1.55, 5.62, 5))]
        x0, x1, z0, z1 = .55, 3.82, 5.15, 7.12; k.box(x0, .001, z0, x1, .012, z1, 'cl#b9ab99', r=.003, lm=0, skip='y'); k.quad((x0 + .004, .013, z1 - .004), (x1 - .004, .013, z1 - .004), (x1 - .004, .013, z0 + .004), (x0 + .004, .013, z0 + .004), 'rug', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60); put(k, lambda: wbasket(k), 2.60, .013, 5.83, ry=6)
        put(k, lambda: bottle(k, .30, .036, '1c1a10', 'efe6cc'), 1.98, .013, 5.89)
    if ph == 'n16': teaset(k, .70, .43, 5.42); put(k, lambda: plate(k, .11), 1.18, .43, 5.60); [put(k, lambda: cup(k, .032, .07, '9ac83a'), x, .43, z) for x, z in ((1.06, 5.32), (.92, 5.72))]
    if ph == 'n19':                                                                   # an evening with guests, 13/3/2019: fruit and glasses on the low table, small things along the ledge and in the box shelves
        y = .43; rg = np.random.default_rng(31); glass = lambda: k.lathe([(.030, 0), (.034, .006), (.038, .10), (.036, .10), (.031, .012), (1e-4, .012)], 'cup', 18)
        put(k, lambda: (plate(k, .125), [k.ball(*(rg.normal(0, .040, 2)[0], .024 + abs(rg.normal(0, .010)), rg.normal(0, .040)), .017, 'mt#' + ('e8c65a', 'dcb040', 'f0d47c')[n % 3], 7, 5, sy=.55) for n in range(38)]), 2.04, y, 6.62)
        with k.at(1.97, y, 6.30): k.lathe([(.05, 0), (.095, .012), (.115, .028), (.105, .024), (1e-4, .006)], 'gl#6cbf3a', 24)
        for n in range(9): a = n * .7; put(k, lambda: k.sheet(lambda u, v: np.array([(u - .5) * .062, .020 * np.sin(np.pi * u) * (1 - v * .6) + v * .016, (v - .5) * .022]), 7, 3, 'mt#d3dd7a', lm=0, two=True), 1.97 + .052 * math.cos(a), y + .022, 6.30 + .052 * math.sin(a), ry=a * 57)
        put(k, lambda: (plate(k, .095), [k.ball(x, .034, z, .034, 'mt#c2452e', 16, 10, sy=.85) for x, z in ((-.034, .012), (.036, -.016))], k.cyl((.036, .052, -.016), (.036, .055, -.016), .029, 'mt#efdfae', n=16)), 1.90, y, 6.12)
        [put(k, glass, x, y, z) for x, z in ((2.66, 6.52), (2.60, 6.16), (1.84, 6.56), (1.80, 6.44), (2.24, 6.72))]; put(k, lambda: k.box(-.085, 0, -.055, .085, .012, .055, 'pl#e2679a', r=.004, lm=0), 2.62, y, 6.33, ry=14); put(k, lambda: (k.box(-.085, 0, -.055, .085, .048, .055, 'cup', r=.01, lm=0), k.box(-.07, .003, -.042, .07, .02, .042, 'mt#e0b264', r=.004, lm=0)), 2.40, y, 6.55, ry=-8)
        with k.at(1.70, y, 6.26, ry=20): [k.box(-.075, 0, z, .075, .012, z + .012, 'pl#f1f0ec', r=.003, lm=0) for z in (-.03, .018)]; [k.tube([(.018 * math.cos(b) * q + x, .012 + .036 + .034 * math.sin(b) * q, z) for b in np.linspace(0, 6.283, 13)], .0026, 'pl#f1f0ec', n=4, caps=False) for z in (-.024, .024) for x in (-.050, 0, .050) for q in (1., .55)]; k.box(-.065, .012, -.016, .065, .085, .016, 'pa#f7f6f2', lm=0)
        with k.at(2.20, 0, 5.72, ry=16):                                                  # a small carton with its flaps open
            c_ = 'pa#c39f70'; [k.box(*q, c_, lm=0) for q in ((-.14, 0, -.10, .14, .006, .10), (-.14, 0, -.10, .14, .15, -.096), (-.14, 0, .096, .14, .15, .10), (-.14, 0, -.10, -.136, .15, .10), (.136, 0, -.10, .14, .15, .10))]; k.box(-.13, .015, .100, .13, .115, .101, 'pa#efeae4', lm=0); k.box(-.13, .015, .101, .13, .045, .102, 'pa#8a5aa0', lm=0); [k.quad(*q, c_, lm=0, two=True) for q in (((-.14, .15, .10), (.14, .15, .10), (.14, .19, .165), (-.14, .19, .165)), ((.14, .15, -.10), (-.14, .15, -.10), (-.14, .20, -.155), (.14, .20, -.155)))]
        # the ledge behind the sofa: two blue bottles and a green plant; the box shelves: a gilt picture, a photograph in a white frame
        for x in (.90, .77): put(k, lambda: k.lathe([(.018, 0), (.040, .008), (.050, .040), (.042, .075), (.016, .100), (.012, .140), (.017, .148), (.013, .146)], 'gl#17389a', 22), x, .926, 8.19)
        leafy(k, .55, .926, 8.17, 36, .165, .20, ('4f8a3a', '6aa348', '3f7430'), rg); leafy(k, .42, 1.862, 8.17, 12, .07, .05, ('6a9a4a', '4f8a3a'), rg)
        with k.at(.80, 1.862, 8.20, ry=180, rx=-8): k.box(-.13, 0, -.012, .13, .20, 0, 'me#c0953c', r=.004, lm=0); k.box(-.104, .026, 0, .104, .174, .002, 'mt#8f7a34', lm=0); [k.box(x, y1, .002, x + .036, y1 + .026, .003, 'mt#5d6b2c', lm=0) for x, y1 in ((-.08, .05), (-.015, .08), (.04, .055))]
        with k.at(.47, 1.452, 8.20, ry=180, rx=-8): k.box(-.055, 0, -.010, .055, .135, 0, 'pl#f1efea', r=.003, lm=0); k.box(-.042, .016, 0, .042, .119, .002, 'mt#6d87a8', lm=0); k.box(-.030, .016, .002, .030, .060, .003, 'mt#d8cbb8', lm=0)
    if ph == 'n19':
        [put(k, lambda: cube(k), x, 0, z, ry=r) for x, z, r in ((3.40, 6.52, 8), (3.55, 6.02, -6), (3.22, 5.62, 14))]; put(k, lambda: pstool(k, 'cfcac0'), .62, 0, 5.25)
def corner(k, ph):
    """by the front door and along the sofa's wall past the parents' door"""
    X, Z = D.HALL[2], D.HALL[3]; m = 'bookw'
    k.box(X - .012, 1.30, 6.62, X, 1.49, 6.88, 'pl#e8e8e2', r=.004, lm=0); k.box(X - .014, 1.36, 6.64, X - .011, 1.45, 6.86, 'gl#15171a', lm=0); k.box(X - .010, 1.32, 6.46, X, 1.395, 6.57, 'pl#efefea', r=.003, lm=0); k.box(X - .0115, 1.36, 6.53, X - .010, 1.372, 6.542, 'led', lm=0)       # the meter's box, a switch
    k.box(X - .06, 2.28, 5.02, X, 2.39, 5.18, 'pl#e4e2d8', r=.005, lm=0); k.box(X - .09, 2.24, 5.22, X, 2.43, 5.41, 'pl#d8d2bc', r=.008, lm=0); put(k, lambda: k.lathe([(.07, 0), (.072, .006), (.05, .01), (1e-4, .012)], 'pl#a8a08a', 20), X - .09, 2.335, 5.315, rz=90); k.box(X - .01, .30, 7.58, X, .37, 7.70, 'pl#efefea', r=.003, lm=0)
    if ph == 'trong': return
    if ph != 'n23' and ph != 'n19':
        for y, z0, z1 in ((1.775, 6.92, 7.92), (2.095, 7.28, 8.26)):
            k.box(X - .19, y, z0, X, y + .022, z1, m, r=.003, grain='z', lm=40); [k.box(X - .15, y - .045, z - .011, X, y, z + .011, m, r=.003, lm=0) for z in (z0 + .05, z1 - .05)]; [k.box(X - .022, y - .16, z - .011, X, y - .045, z + .011, m, r=.003, lm=0) for z in (z0 + .05, z1 - .05)]
        with k.at(X - .10, 2.117, 7.55, ry=-90): vase(k, .12, .035, '2f6f7a')                                                                       # small vases, a zebra, a pot; an owl from 2016
        with k.at(X - .10, 2.117, 7.95, ry=-90): vase(k, .17, .05, '1f3a6a')
        z_ = 7.42 if ph == 'n16' else 7.10; y_ = 2.117 if ph == 'n16' else 1.797
        with k.at(X - .10, y_, z_ + (0 if ph != 'n16' else -.0), ry=0): k.sheet(lambda u, v: np.array([.035 * np.cos(-u * 6.283) * np.sin(math.pi * np.clip(v, .02, .98)) ** .5, .085 + .032 * np.sin(-u * 6.283) * np.sin(math.pi * np.clip(v, .02, .98)) ** .5, (v - .5) * .17]), 14, 10, 'mt#cfc9bb', lm=0); [k.cyl((sx * .018, 0, sz * .06), (sx * .02, .075, sz * .055), .006, 'mt#6a665e', n=6) for sx in (-1, 1) for sz in (-1, 1)]; k.tube([(0, .10, .07), (0, .14, .09), (0, .145, .115)], [.02, .016, .009], 'mt#cfc9bb', n=8)
        with k.at(X - .10, 1.797, 7.52): k.lathe([(.035, 0), (.055, .05), (.05, .055), (1e-4, .045)], 'gl#e8e2d4' if ph != 'n16' else 'mt#8a6a4a', 16); flowers(k, ['7a1f3a', '9a2f4a'] if ph != 'n16' else ['5a7a3a', '4a6a2f'], n=14, h=.09, sp=.07, y=.04, seed=8, r=.018)
        if ph == 'n16':
            with k.at(X - .10, 1.797, 7.10, ry=-90): k.lathe([(.05, 0), (.075, .05), (.07, .12), (.055, .17), (.02, .185), (1e-4, .186)], 'gl#d8a83a', 20); [k.ball(s * .028, .13, .055, .022, 'gl#f4f0e4', 10, 7) for s in (-1, 1)]; [k.ball(s * .028, .13, .072, .011, 'gl#1a1a1a', 8, 6) for s in (-1, 1)]
            k.tube([(X - .11, 1.76, 6.99 + 0), (X - .11, 1.60, 6.99)], .004, 'chrome', n=6); k.box(X - .125, 1.45, 6.975, X - .10, 1.61, 7.005, 'pl#3a3a3c', r=.004, lm=0)
    if ph in ('moi', 'he14'):
        k.box(X - .36, .04, 7.02, X - .02, .42, 7.72, m, r=.004, lm=40); [k.box(X - .378, .06 + i * .18, 7.04 + j * .335, X - .36, .225 + i * .18, 7.365 + j * .335, m, r=.004, lm=0) for i in range(2) for j in range(2)]; [k.ball(X - .385, .145 + i * .18, 7.20 + j * .335, .012, 'brass', 8, 6) for i in range(2) for j in range(2)]; k.solid((X - .38, 0, 7.0), (X, .42, 7.74))        # a chest with four small drawers
        with k.at(X - .2, .42, 7.25): k.sheet(lambda u, v: np.array([.13 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .1 * np.sin(u * 31)), .20 * np.sin(v * 1.5) + .001, .17 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5]), 24, 8, 'cl#26262a', lm=0)
        with k.at(5.30, 0, Z - .19, ry=180): cooler(k)
    if ph in ('n16', 'n19'):                                                         # the shoe cabinet with a vase of twigs
        x0, x1 = 5.46, 6.44; z0 = Z - .38; y1 = .98
        if ph == 'n16':
            k.box(x0, .05, z0, x1, y1 - .025, Z, m, r=.004, grain='y', lm=50); k.box(x0 - .015, y1 - .025, z0 - .02, x1 + .015, y1, Z, m, r=.005, grain='x', lm=40); k.box(x0 + .02, 0, z0 + .03, x1 - .02, .05, Z, 'joind', lm=0)
            with k.at((x0 + x1) / 2, 0, z0, ry=180): w = (x1 - x0) / 2; [kdoor(k, a, b, .08, .66, 0, 'solid', h, m) for a, b, h in ((-w + .01, -.163, 1), (-.163, .163, 1), (.163, w - .01, -1))]; [kdoor(k, a, b, .67, .94, 0, 'solid', 0, m) for a, b in ((-w + .01, -.163), (-.163, .163), (.163, w - .01))]
            k.solid((x0, 0, z0), (x1, y1, Z))
            with k.at(5.92, y1, Z - .2): k.lathe([(.05, 0), (.045, .01), (.05, .10), (.035, .18), (.05, .26), (.047, .26), (.032, .18), (1e-4, .02)], 'cup', 20); flowers(k, ['7a9a6a', '6a8a5a', '8aa87a'], n=46, h=.62, sp=.30, y=.16, seed=11, r=.012, leaf='6a8a5e', leaves=2.2)
            with k.at(5.70, y1, Z - .2, ry=30): helmet(k, '2a7ac8', .9)
            with k.at(6.22, y1, Z - .2): k.sheet(lambda u, v: np.array([.17 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .1 * np.sin(u * 31)), .10 * np.sin(v * 1.5) + .001, .13 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5]), 24, 8, 'cl#c8ccd0', lm=0)
            with k.at(X - .28, 0, 7.82, ry=-90): pstool(k, 'e9e8e4')
            with k.at(X - .22, 0, 7.10): k.box(-.17, 0, -.24, .17, .34, .24, 'bookw', r=.004, lm=30); k.box(-.15, .34, -.17, .15, .70, .12, 'pl#dfe4e4', r=.02, lm=0)
    if ph in ('he14', 'n16', 'moi'):
        w, h = .36, .70; x = 4.86; k.quad((x + w / 2, 1.24, Z - .004), (x - w / 2, 1.24, Z - .004), (x - w / 2, 1.24 + h, Z - .004), (x + w / 2, 1.24 + h, Z - .004), 'calend', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.tube([(x - .08, 1.94, Z - .006), (x, 2.02, Z - .008), (x + .08, 1.94, Z - .006)], .002, 'mt#c83a2a', n=4)
    if ph != 'n23':                                                                  # shoes on the black stone, a mat
        rs = np.random.default_rng(3)
        for i, (x, z, r) in enumerate(((7.0, 5.15, 80), (6.98, 5.38, 95), (6.75, 5.55, 70), (7.02, 6.02, 100), (6.98, 6.22, 85), (6.7, 6.28, 40))):
            c = ('2a2a2c', '5a3a26', '1c1c20', '3a4a5a', '6a4a3a', '222226')[i]
            for s in (-1, 1):
                with k.at(x, .003, z + s * .055, ry=r + s * 4): sandal(k, c)
        k.box(6.30, .003, 5.55, 6.62, .012, 6.18, 'cl#6a5a78' if ph != 'n16' else 'cl#7a7a80', r=.003, lm=0)
    if ph == 'n16':
        with k.at(4.42, 0, 7.72, ry=170): armchair(k); 
        with k.at(-.92, 0, .30): meal(k)
def sandal(k, c, s=1):
    P = [(.045 * math.cos(a) * (1.0 if math.sin(a) > 0 else .8), .125 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18)[:-1]]; k.extrude([(x, z) for x, z in P], 0, .018, 'mt#' + c, lm=0); k.sheet(lambda u, v: np.array([(u - .5) * .09, .018 + .045 * np.sin(math.pi * u), .02 + .07 * v]), 8, 4, 'mt#' + c, lm=0, two=True)
def armchair(k):
    """the pale tub armchair on splayed legs (25/9/2016)"""
    m = 'cl#b9b2a4'; puff(k, -.30, .26, -.26, .30, .44, .32, m, .05, .02); n = 26; t = np.linspace(-1, 1, n)
    def S(u, v): a = (u * 2 - 1) * 2.05; r = .39 - .02 * v; h = .40 + (.44 - .20 * np.abs(u * 2 - 1) ** 2.4) * v; return np.array([r * np.sin(a) * (1.0 + .06 * v), h, -r * np.cos(a) * .92 - .02 * v + .02])
    k.sheet(S, 30, 8, m, lm=40, two=True); k.sheet(lambda u, v: S(u, v) * np.array([.80, 1, .80])[:, None, None] + np.array([0, 0, 0])[:, None, None], 30, 8, m, lm=40, two=True); u = np.linspace(0, 1, 31); top = [S(q, 1.) for q in u]; k.tube([(p[0] * .9, p[1], p[2] * .9) for p in top], .042, m, n=10); k.box(-.29, .20, -.27, .29, .28, .30, m, r=.03, lm=30)
    for sx in (-1, 1):
        for sz in (-1, 1): k.cyl((sx * .22, .22, sz * .20), (sx * .30, 0, sz * .28), .020, 'pl#1c1614', r1=.012, n=10)
    with k.at(0, .62, -.14, rx=70): pillow(k, .40, .34, .13, 'cl#e2d8d2', n=10)
    k.solid((-.26, 0, -.26), (.26, .8, .26))                                  # (round: its corners do not stand in the way of the door)
def blinds(k, ph):
    """the striped cloth: a scalloped pelmet and the blind drawn up behind it (from 11/2013)"""
    if ph == 'trong': return oldcurtains(k)
    for g, n in ((D.GD, 6), (D.GL, 6)):
        z0, z1 = g[0] - .02, g[1] + .02; L = z1 - z0; top = g[3] + .012; N = 90
        def pel(u, v): b = np.abs(np.sin(u * n * math.pi)) ** .6; return np.array([.045 + .012 * np.sin(u * 40) * (1 - v) + 0 * u, top - (.23 + .055 * b) * (1 - v), z1 - L * u])
        k.sheet(pel, N, 4, 'stripes', lm=60, two=True, uv=np.stack(np.meshgrid(np.linspace(0, L, N + 1), np.linspace(0, .3, 5)), 2)); k.box(.0, top, z0, .06, top + .02, z1, 'joind', r=.003, lm=0)
        P = [(.016, -.03), (.010, -.26), (.020, -.30), (.008, -.27), (.020, -.33), (.006, -.29), (.016, -.35), (.004, -.32)]
        k.sheet(lambda u, v: np.array([np.interp(v, np.linspace(1, 0, 8)[::-1], [p[0] for p in P][::-1]) + .004 * np.sin(u * 23), top + np.interp(v, np.linspace(1, 0, 8)[::-1], [p[1] for p in P][::-1]) + .012 * np.sin(u * n * math.pi * 2) * (1 - v), z1 - .02 - (L - .04) * u]), 60, 14, 'stripesv', lm=40, two=True, uv=np.stack(np.meshgrid(np.linspace(0, L, 61), np.linspace(0, .7, 15)), 2))
        k.tube([(.03, top - .3, z1 - .12), (.03, .95, z1 - .12), (.045, .80, z1 - .115), (.03, .95, z1 - .105), (.03, top - .3, z1 - .105)], .0016, 'pl#e8e6dc', n=4)
def oldcurtains(k):
    """the seller's: thin cream curtains with a grey head on rods, a net valance (20/8/2013)"""
    for g, at_ in ((D.GD, ((.25, .42), (3.45, .55))), (D.GL, ((5.2, .45), (7.75, .62)))):
        z0, z1 = g[0], g[1]; y = 2.24; k.cyl((.10, y, z0 - .12), (.10, y, z1 + .12), .012, 'steel', n=10); [k.ball(.10, y, z, .025, 'steel', 12, 8) for z in (z0 - .13, z1 + .13)]
        k.sheet(lambda u, v: np.array([.07 + .012 * np.sin(u * 60), y - .02 - (.24 + .06 * np.abs(np.sin(u * 7 * math.pi)) ** .6) * (1 - v), z1 - (z1 - z0) * u]), 80, 4, 'oldcur', lm=40, two=True)
        for z, w in at_:
            with k.at(.12, .03, z, ry=90): folds(k, w, 1.90, 'oldcur', n=7, d=.045, seed=int(z * 10), lm=50); 
            with k.at(.12, 1.93, z, ry=90): folds(k, w, .33, 'oldtop', n=7, d=.045, seed=int(z * 10), lm=50, seg=4)
            for i in range(6):
                with k.at(.10, y, z - w / 2 + (i + .5) * w / 6): k.tube([(.024 * math.cos(a), .024 * math.sin(a), 0) for a in np.linspace(0, 6.283, 13)[:-1]], .004, 'steel', n=5, closed=True)
def cooling(k, ph):
    with k.at(0, 2.17, 6.48, ry=90): aircon(k)
    with k.at(0, 2.165, 1.95, ry=90): aircon(k)
def ceilinglamps(k, ph):
    """what hangs in the recesses: the seller's glass chandelier, later flat lamps"""
    for r in (D.RD, D.RL) if ph in ('n19', 'n23') else (D.RD, D.RL, D.RF):
        x, z = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        with k.at(x, D.H2, z):
            if ph == 'trong' and r is not D.RF: k.lathe([(.30, -.02), (.30, 0)], 'brass', 30); [k.tube([(q * math.cos(a), -.02, q * math.sin(a)), (q * .96 * math.cos(a), -.10 - .05 * (1 - q / .3), q * .96 * math.sin(a))], .010, 'cup', n=5) for q in (.28, .20, .11) for a in np.linspace(0, 6.283, int(q * 90))[:-1]]; k.lamp('chand', 0, (0, -.08, 0), r=.05)
            else: k.lathe([(.23, -.0), (.235, -.03), (.21, -.075), (.12, -.10), (1e-4, -.105)][::-1], 'shadew', 34); k.lathe([(.245, -.012), (.245, 0)], 'white', 34); k.lamp('ceil' + r_name(r), 0, (0, -.05, 0), r=.05)
def clock_(k, ph):
    """the clock between the two bedroom doors"""
    with k.at(3.53, 2.30, .0): wallclock(k, .085, 'face1', 'joind')
def pictures(k, ph):
    Z = D.HALL[3] - .03
    if ph == 'n16': put(k, lambda: frame(k, 1.02, .82, 'lotuspic', 'darkw', .07, .04), 2.40, 1.68, Z, ry=180)
    if ph == 'n23': put(k, lambda: frame(k, 1.52, .98, 'lakepic', 'darkw', .08, .045), 2.12, 1.66, Z, ry=180)
    if ph in ('n19',): put(k, lambda: frame(k, 1.52, .98, 'lakepic', 'darkw', .08, .045), 2.12, 1.66, Z, ry=180); put(k, lambda: pendulum(k), 3.51, 2.02, Z - .10, ry=180, s=.9)
    if ph in ('moi', 'he14'): k.tube([(2.02, 2.24, Z), (2.03, 2.10, Z - .02), (2.00, 2.0, Z - .02), (2.05, 1.93, Z - .03), (1.98, 1.95, Z - .02), (2.04, 1.88, Z - .03)], .002, 'mt#a84a3a', n=4)      # the bare wires of a lamp that was never hung
from house import pendulum
def meal(k):
    """25/9/2016: the family's meal on a leaf-printed cloth laid on the floor, from the kitchen's side to the sofa"""
    x0, x1, z0, z1 = 2.52, 6.02, 5.05, 6.32; H = .012; rng = np.random.default_rng(16)
    k.sheet(lambda u, v: np.array([x0 + (x1 - x0) * u, .006 + .007 * np.sin(u * 23) * np.sin(v * 9 + u * 6) ** 2 + .003, z1 - (z1 - z0) * v]), 60, 24, 'leafcloth', lm=50)
    at = lambda f, x, z, r=0: put(k, f, x, H, z, ry=r)
    greens = lambda n, R_, c: [k.sheet(lambda u, v, a=a, q=q: np.array([math.cos(a) * (q + (u - .5) * .06) - math.sin(a) * (v - .5) * .07, .03 + .05 * (1 - q / R_) + .02 * np.sin(u * 9 + a) * np.sin(v * 7), math.sin(a) * (q + (u - .5) * .06) + math.cos(a) * (v - .5) * .07]), 4, 4, 'blade#' + c[i % len(c)], lm=0) for i, (a, q) in enumerate(zip(np.arange(n) * 2.4, R_ * np.sqrt((np.arange(n) + .5) / n)))]
    lumps = lambda n, R_, r_, c, h=.03: [k.ball(R_ * math.sqrt((i + .5) / n) * math.cos(i * 2.4), h + r_ * .5 * (1 - i / n), R_ * math.sqrt((i + .5) / n) * math.sin(i * 2.4), r_ * rng.uniform(.8, 1.2), 'mt#' + c[i % len(c)], 8, 5) for i in range(n)]
    for x, z in ((5.42, 5.52), (5.05, 5.86), (3.42, 5.42), (3.30, 5.95)): at(lambda: (plate(k, .13), greens(26, .11, ('5a9a3a', '7ab84a', '4a8a34'))), x, z)
    with k.at(3.02, H, 5.66, ry=12): basin(k, .36, .27, .09, '8ac43a'); greens(34, .15, ('9ac85a', '8abf4a', 'b4d87a'))
    for x, z, c, n, r_ in ((5.28, 5.70, ('b8742e', 'd0924a'), 16, .024), (4.72, 5.48, ('d8b23a', 'c89a2a'), 14, .020), (4.42, 5.72, ('c8863a', 'b06a28', 'd8a050'), 18, .028), (4.02, 5.52, ('a83a22', 'c8502a'), 12, .024), (3.86, 5.88, ('3a2418', '5a3a24'), 16, .020), (4.92, 6.06, ('e8e4d8',), 20, .024), (4.30, 6.06, ('7a4a2a', '9a6238'), 14, .024), (3.48, 5.66, ('e8d8a0', 'e87a3a', 'd8c86a'), 18, .015), (2.78, 5.98, ('4a2a1c', '6a4028'), 16, .020)): at(lambda: (plate(k, .125), lumps(n, .09, r_, c)), x, z)
    for i, (x, z) in enumerate(((5.72, 5.36), (5.78, 5.78), (5.70, 6.14), (5.10, 5.22), (4.56, 5.20), (4.06, 5.20), (3.62, 5.20), (3.06, 5.24), (2.70, 5.36), (5.22, 6.20), (4.64, 6.20), (4.0, 6.20), (3.58, 6.18), (3.04, 6.16))): at(lambda: (bowl(k, .056, .055), lumps(5, .025, .016, ('f1efe6',), .036) if i % 3 else None), x, z); i % 2 == 0 and at(lambda: [k.cyl((-.11, .004, s * .004), (.11, .005, s * .007), .0024, 'mt#8a5a34', n=5) for s in (-1, 1)], x + .02, z + (.09 if z < 5.7 else -.09), rng.uniform(-20, 20))
    for x, z in ((5.02, 5.62), (4.60, 5.92), (4.18, 5.78), (3.70, 5.70)): at(lambda: (bowl(k, .042, .03), k.disc(.036, .024, 'gl#5a2a12', 16)), x, z)
    at(lambda: (k.lathe([(.06, 0), (.10, .05), (.115, .085), (.11, .085), (.095, .05), (1e-4, .012)], 'gl#f0efe8', 26), k.disc(.10, .066, 'gl#b87a3a', 22)), 3.62, 6.02); at(lambda: tissue(k, 'pa#e8f0ea'), 4.86, 5.30, 14)
def altar2(k):
    """the darker altar in the nook (12/11/2017)"""
    X = D.HALL[2]; m = 'darkw'
    with k.at(X, 0, 7.50, ry=-90):
        w, d, H = .72, .56, 1.16; k.box(-w, H - .05, 0, w, H, d + .03, m, r=.012, grain='x', lm=50); k.box(-w + .04, .14, .02, w - .04, H - .05, d - .03, m, r=.004, grain='x', lm=50); k.box(-w, .10, 0, w, .15, d + .01, m, r=.012, grain='x'); [k.box(s * (w - .06) - .04, 0, d - .08, s * (w - .06) + .04, .12, d, m, r=.01) for s in (-1, 1)]
        for a, b in ((-w + .08, -.24), (-.20, .20), (.24, w - .08)):
            with k.at(0, 0, d - .03): field(k, rect(a, .22, b, H - .12), [(0, 0), (.0, .012), (.012, .016), (.022, .004), (.05, .014)], m, lm=0)
        k.box(-.62, 1.30, .0, .62, 2.12, .03, 'gl#1c1410', r=.006, lm=0); [k.box(-.52 + i * .30, 1.40, .03, -.38 + i * .30, 2.0, .045, 'brass', r=.004, lm=0) for i in range(4)]; k.box(-w + .1, H, .02, w - .1, H + .12, .2, m, r=.006, lm=30)
        put(k, lambda: k.lathe([(.05, 0), (.07, .02), (.085, .07), (.08, .1), (.075, .1), (.078, .07), (1e-4, .06)], 'gl#3a5a9a', 24), 0, H, .38); [put(k, lambda: (vase(k, .28, .06, 'e8c23a'), flowers(k, ['e8c23a', 'd84a3a'], n=14, h=.24, sp=.1, y=.24, seed=6 + s, r=.022)), s * .5, H, .34) for s in (-1, 1)]; [put(k, lambda: k.lathe([(.022, 0), (.026, .16), (.022, .22), (.012, .27), (1e-4, .28)], 'candle', 12), s * .26, H, .4) for s in (-1, 1)]; k.lamp('altar', 0, (0, H + .28, .45), r=.02); k.solid((-w, 0, 0), (w, 1.3, d))
def leaving(k):
    """the last weeks: things on the low table, pushed askew, bags, two flower stands, a ladder, a board leaning, the blind come loose (12/2 and 25/2/2023)"""
    TBL = (2.24, 6.13, 15)
    with k.at(TBL[0], .43, TBL[1], ry=TBL[2]):
        at = lambda f, x, z, r=0: put(k, f, x, 0, z, ry=r)
        at(lambda: k.lathe([(.06, 0), (.10, .05), (.118, .062), (.106, .058), (.07, .012), (1e-4, .008)], 'gl#c8242a', 24), -.47, -.25); at(lambda: (tissue(k, 'pa#e6ecec'), k.box(-.1205, .012, -.0605, .1205, .045, .0605, 'pa#2f7a86', r=.003, lm=0)), -.47, -.04, -35); at(lambda: bottle(k, .31, .043, '16301a', 'd8b84a', label='dcd8c8'), -.48, .16)
        with k.at(-.17, 0, .15, ry=-22):
            for z in (-.13, .13): k.tube([(-.2, .10, z), (.2, .10, z), (.2, .02, z), (-.2, .02, z)], .007, 'pl#d8487a', n=6, closed=True)
            [k.box(-.19 + i * .06, .02, -.13, -.17 + i * .06, .03, .13, 'pl#d8487a', lm=0) for i in range(7)]
        with k.at(.12, 0, -.05): vase(k, .15, .05, 'eceae4'); flowers(k, ['a83048', 'c84a5a', 'd87a80'], n=30, h=.15, sp=.13, y=.13, seed=9, r=.018)
        at(lambda: k.lathe([(.045, 0), (.05, .006), (.012, .03), (.012, .07), (.035, .12), (.030, .20), (.055, .25), (.052, .25), (.027, .20), (.030, .125), (1e-4, .08)], 'cup', 24), .13, .19); at(lambda: heap(k, .24, .18, .10, 'pl#e8e9e6', 27), .29, .02); at(lambda: (k.cyl((0, 0, 0), (0, .012, 0), .15, 'gl#17181a', n=28), [k.ball(-.07 + .035 * i, .032, .02 - .012 * i, .022, 'mt#a82a4a', 8, 6) for i in range(4)]), .33, .22)
    for x, z, r, seat in ((3.55, 6.02, 10, True), (3.72, 6.52, 14, False)):              # carved stands for flower pots
        with k.at(x, 0, z, ry=r):
            m = 'joind'; k.box(-.21, .90, -.21, .21, .93, .21, m, r=.01, lm=30); k.box(-.17, .82, -.17, .17, .90, .17, m, r=.004, lm=30); k.box(-.205, .795, -.205, .205, .82, .205, m, r=.008, lm=30); [k.box(a - .026, .842, s * .1705 - .001, a + .026, .878, s * .1705 + .001, 'dark', lm=0) for s in (-1, 1) for a in (-.10, 0, .10)]; [k.box(s * .1705 - .001, .842, a - .026, s * .1705 + .001, .878, a + .026, 'dark', lm=0) for s in (-1, 1) for a in (-.10, 0, .10)]
            for a in (-1, 1):
                for b in (-1, 1): P = [(a * .175, .80, b * .175), (a * .190, .66, b * .190), (a * .165, .42, b * .165), (a * .160, .20, b * .160), (a * .185, .04, b * .185), (a * .195, 0, b * .195)]; [beam(k, P[i], P[i + 1], .036, .036, m, up=(0, 0, 1), r=.005, lm=0) for i in range(5)]
            for s_ in (-1, 1): k.box(-.16, .715, s_ * .172 - .008, .16, .80, s_ * .172 + .008, m, lm=0); k.box(s_ * .172 - .008, .715, -.16, s_ * .172 + .008, .80, .16, m, lm=0); k.box(-.145, .20, s_ * .150 - .010, .145, .225, s_ * .150 + .010, m, lm=0); k.box(s_ * .150 - .010, .20, -.145, s_ * .150 + .010, .225, .145, m, lm=0)
            seat and k.lathe([(.15, .93), (.17, .945), (.165, .965), (.10, .985), (1e-4, .99)], 'cl#6f3f5e', 22); k.solid((-.2, 0, -.2), (.2, .93, .2))
    with k.at(5.54, 0, 2.98, ry=60): [beam(k, (s * .22, 0, .30), (s * .16, 1.30, 0), .04, .02, 'silver', lm=0) for s in (-1, 1)]; [beam(k, (s * .22, 0, -.32), (s * .16, 1.30, -.03), .03, .02, 'silver', lm=0) for s in (-1, 1)]; [k.box(-.2, y_, .28 - y_ * .22, .2, y_ + .02, .36 - y_ * .22, 'silver', lm=0) for y_ in (.28, .56, .84, 1.12)]; k.solid((-.25, 0, -.35), (.25, 1.3, .35))
    with k.at(.86, 0, 4.46, rz=16): k.box(-.012, 0, -.50, .012, 1.26, .50, 'mt#a59f95', r=.002, lm=40); k.box(-.013, .40, -.50, .013, .43, .50, 'mt#8b857b', lm=0)
    k.solid((.48, 0, 3.96), (.90, 1.2, 4.96)); k.tube([(.478, 2.45, 4.62), (.50, 2.2, 4.66), (.49, 2.0, 4.58), (.54, 1.8, 4.64), (.49, 1.62, 4.60)], .004, 'mt#1c1d20', n=5)
    put(k, lambda: heap(k, .9, .7, .42, 'pl#17181b', 21), 3.0, .40, 7.35); put(k, lambda: heap(k, .6, .5, .3, 'pl#c8c9c6', 22), 2.2, .42, 7.45); put(k, lambda: k.box(-.25, 0, -.18, .25, .34, .18, 'pa#b08a5a', r=.004, lm=30), 4.6, 0, 4.7, ry=30); put(k, lambda: k.box(-.2, 0, -.2, .2, .30, .2, 'pa#a8825a', r=.004, lm=30), 5.0, 0, 4.55, ry=8); put(k, lambda: heap(k, .5, .4, .25, 'pl#dfe0dc', 23), 5.0, 0, 7.6); [k.box(X_, .001, Z_, X_ + .12, .004, Z_ + .07, 'pa#e8e4da', lm=0) for X_, Z_ in ((3.3, 3.5), (4.0, 2.6), (4.4, 5.6), (1.5, 5.2))]
    # on the sofa's long end: a pink stool upside down, two sheets of paper; the plant still on its ledge; the blind let down over half the glass
    with k.at(.50, .455, 7.30, ry=12): k.box(-.15, 0, -.12, .15, .02, .12, 'pl#d79aa4', r=.008, lm=0); [k.box(a * .13 - .022, .015, b * .10 - .018, a * .13 + .022, .21, b * .10 + .018, 'pl#d79aa4', r=.006, lm=0) for a in (-1, 1) for b in (-1, 1)]; [k.box(-.13, .05, b * .10 - .006, .13, .09, b * .10 + .006, 'pl#d79aa4', lm=0) for b in (-1, 1)]
    for x, z, r in ((.74, 6.86, 14), (.80, 6.95, -12)): put(k, lambda: k.box(-.105, 0, -.148, .105, .0015, .148, 'pa#f2f4f6', lm=0), x, .462 + r * .0001, z, ry=r)
    leafy(k, .55, .926, 8.17, 36, .165, .20, ('4f8a3a', '6aa348', '3f7430'), np.random.default_rng(31))
    z0, z1 = 6.52, 8.02; k.sheet(lambda u, v: np.array([.016 + .006 * np.sin(v * 38) + .004 * np.sin(u * 17), 2.02 - 1.62 * (1 - v) - .10 * u * (1 - v), z1 - (z1 - z0) * u]), 40, 40, 'stripes', lm=40, two=True, uv=np.stack(np.meshgrid(np.linspace(0, z1 - z0, 41), np.linspace(0, 1.6, 41)), 2))
def heap(k, w, d, h, mat, seed=1):
    """a folded or thrown cloth, a bag"""
    r = R(seed); a, b, c = r.uniform(0, 6, 3); k.sheet(lambda u, v: np.array([(u - .5) * w * (1 + .06 * np.sin(v * 9 + a)), h * (1 - np.abs(2 * u - 1) ** 5) * (1 - np.abs(2 * v - 1) ** 5) * (.8 + .2 * np.sin(u * 11 + b) * np.sin(v * 9 + c)) + .002, (.5 - v) * d * (1 + .05 * np.sin(u * 11 + b))]), 18, 14, mat, lm=40)
def firstday(k):
    """20/8/2013: what they had brought along that day: water, a box fan, a cloth on the floor"""
    put(k, lambda: (k.lathe([(.062, 0), (.076, .012), (.078, .09), (.072, .10), (.078, .11), (.078, .20), (.060, .255), (.024, .285), (.022, .30)], 'cup', 24), k.cyl((0, .282, 0), (0, .318, 0), .026, 'pl#1d4fb4', n=16), k.lathe([(.0785, .115), (.0785, .175)], 'pa#dfe9f4', 24), k.lathe([(.079, .13), (.079, .15)], 'pa#c23a3a', 24)), 2.60, .626, 4.24)
    put(k, lambda: bottle(k, .155, .026, 'e6a436', 'b83a22'), 2.76, .626, 4.40)
    with k.at(1.80, 0, 3.28, ry=180):                                                 # the box fan, its face to the dining side
        k.box(-.17, .03, -.07, .17, .39, .07, 'pl#e4e2db', r=.05, lm=0); k.box(-.10, 0, -.09, .10, .04, .09, 'pl#8e9296', r=.012, lm=0); k.cyl((0, .19, .066), (0, .19, .074), .138, 'pl#26282b', n=32); [k.lathe([(q, 0), (q + .004, .004), (q, .008)], 'pl#5a5e62', 32) if 0 else k.tube([(q * math.cos(a), .19 + q * math.sin(a), .078) for a in np.linspace(0, 2 * math.pi, 33)], .0022, 'pl#c9ccce', n=4, caps=False) for q in (.045, .075, .105, .135)]; [k.tube([(.03 * math.cos(a), .19 + .03 * math.sin(a), .079), (.136 * math.cos(a), .19 + .136 * math.sin(a), .079)], .0020, 'pl#c9ccce', n=4, caps=False) for a in np.arange(12) * math.pi / 6]; k.cyl((0, .19, .074), (0, .19, .084), .030, 'pl#d9dadb', n=18)
        for a in np.arange(5) * 1.2566: d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); P = [d * .03 - e * .012, d * .125 - e * .030, d * .128 + e * .042, d * .03 + e * .016]; k.add([[q[0], .19 + q[1], .0748] for q in P], [[0, 0, 1.]] * 4, [[0, 0]] * 4, [[0, 1, 2], [0, 2, 3]], 'pl#6d7f92', lm=0)
        k.box(-.13, .335, .064, .13, .375, .074, 'pl#c9c6be', r=.003, lm=0); [k.cyl((x, .355, .072), (x, .355, .086), .012, 'pl#4a4c50', n=12) for x in (-.09, .09)]; k.box(-.045, .343, .073, .045, .367, .0755, 'pl#b8322c', lm=0); k.tube([(-.06, .39, 0), (-.05, .43, 0), (.05, .43, 0), (.06, .39, 0)], .008, 'pl#d6d4cc', n=6); k.solid((-.17, 0, -.09), (.17, .4, .09))
    k.tube([(1.80, .06, 3.36), (1.86, .008, 3.60), (1.62, .008, 3.80), (1.20, .008, 3.86), (.80, .008, 3.98), (.58, .10, 4.02)], .0035, 'pl#e8e6e0', n=5)
    q = np.random.default_rng(3).uniform(0, 6, 4); k.sheet(lambda u, v: np.array([.92 + .17 * (u * 2 - 1) * (1 + .15 * np.sin(v * 9 + q[0])), .004 + .030 * np.maximum(0, np.sin(u * 8 + q[1]) * np.sin(v * 7 + q[2])) * np.sin(np.pi * u) * np.sin(np.pi * v), 3.46 - .13 * (v * 2 - 1) * (1 + .2 * np.sin(u * 7 + q[3]))]), 16, 12, 'cl#5f9484', lm=0, two=True)
def hall(k, ph):
    blinds(k, ph); cooling(k, ph); ceilinglamps(k, ph); corner(k, ph); pictures(k, ph)
    if ph not in ('trong', 'n23'): clock_(k, ph)
    if ph == 'trong': firstday(k); return
    sofa(k, ph); cushions(k, ph)
    if ph in ('moi', 'he14', 'n16'): telly(k, ph); altar(k)
    if ph == 'n19': put(k, lambda: tv(k, True), 1.86, .455, 4.26); [put(k, lambda: tower(k), x, .455, 4.24) for x in (1.24, 2.50)]; altar2(k); k.box(1.66, .245, 4.12, 2.04, .30, 4.40, 'gloss', r=.003, lm=0)
    put(k, lambda: lowtable(k, 0, 0, ph), 2.24, 0, 6.13, ry=15) if ph == 'n23' else lowtable(k, *{'he14': (2.34, 6.42), 'moi': (2.36, 6.36), 'n16': (.82, 5.50)}.get(ph, (2.36, 6.42)), ph); dining(k, ph); dressings(k, ph)
    if ph == 'n23': leaving(k)
