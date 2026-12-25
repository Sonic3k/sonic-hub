"""the altar corner by the front door as the film of 2/2023 shows it: the carved table with its cupboard, the box of friezes on it,
the black stand with three incense bowls, vases, cups, a brass fruit stand; a carved flower stand on either side"""
from nhjoin import *
W_, B_ = 'altarr', 'lacq'
def turned(k, prof, mat, n=26, reps=1., v0=0., v1=1., lm=0):
    """a turned wall whose picture runs round it reps times and from its foot to its rim once"""
    p = np.array(prof, float); d = np.gradient(p, axis=0); no = np.stack([d[:, 1], -d[:, 0]], 1); no /= np.linalg.norm(no, axis=1)[:, None] + 1e-9; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; s = v0 + (v1 - v0) * s / s[-1]; a = np.linspace(0, 2 * np.pi, n + 1); c, q = np.cos(a), np.sin(a); m = len(p)
    P = np.array([[r * c[j], y, r * q[j]] for r, y in p for j in range(n + 1)]); N = np.array([[u * c[j], v, u * q[j]] for u, v in no for j in range(n + 1)]); U = np.array([[1 - j / n * reps, t] for t in s for j in range(n + 1)]); T = []
    for i in range(m - 1):
        for j in range(n): e = i * (n + 1) + j; T += [[e, e + n + 1, e + n + 2], [e, e + n + 2, e + 1]]
    T = np.array(T); x = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); f = (x * N[T].mean(1)).sum(1) < 0; T[f] = T[f][:, ::-1]; k.add(P, N, U, T, mat, lm=lm)
def porcelain(k, prof, n=24, reps=1., v0=.04, v1=.96, inside=.004):
    turned(k, prof, 'bluewhite', n, reps, v0, v1); r, h = prof[-1]; k.lathe([(r, h), (r - inside, h + .001), (r - inside, h - .02), (1e-4, h - .021)], 'pl#eef0ee', n)
def bars(k, P, w=.011, d=.018, mat=W_):
    """a frame of square bars along a path of right angles, in the plane of x and y"""
    for (x0, y0), (x1, y1) in zip(P, P[1:]): k.box(min(x0, x1) - w / 2, min(y0, y1) - w / 2, -d / 2, max(x0, x1) + w / 2, max(y0, y1) + w / 2, d / 2, mat, r=.0025, lm=0, grain='x' if abs(x1 - x0) > abs(y1 - y0) else 'y')
def fret(k, x0, x1, y0, y1, cells):
    """key pattern between two rails"""
    w = (x1 - x0) / cells; h = y1 - y0; bars(k, [(x0, y1), (x1, y1)]); S = [(.0, 0), (0, .80), (.80, .80), (.80, .22), (.30, .22), (.30, .55), (.58, .55)]
    for i in range(cells): f = i % 2; X = x0 + i * w; q = lambda u, v: (X + (1 - u if f else u) * w, y0 + v * h); bars(k, [q(u, v) for u, v in S]); bars(k, [q(.80, .22), q(.80, 0), q(1., 0)]); bars(k, [q(.55, .80), q(.55, 1.)])
def bracket(k, s, x, y, h=.20):
    """steps of the key pattern beside a leg; s: which way it reaches"""
    q = lambda u, v: (x + s * u * .165, y - v * h); bars(k, [q(0, 0), q(0, 1), q(.28, 1), q(.28, .62), q(.62, .62), q(.62, .30), q(1, .30), q(1, 0)]); bars(k, [q(0, .72), q(.14, .72), q(.14, .28), q(.42, .28), q(.42, .10)])
def band(k, W, D_, y0, y1, e, mat, reps, lm=70):
    """a carved band round the front and both sides of a box, e in from its edge"""
    w, a, b = W / 2 - e, 0., D_ - e; k.quad((-w, y0, b), (w, y0, b), (w, y1, b), (-w, y1, b), mat, [[0, 0], [reps, 0], [reps, 1], [0, 1]], lm); s = reps * D_ / W
    k.quad((w, y0, b), (w, y0, a), (w, y1, a), (w, y1, b), mat, [[.2, 0], [.2 + s, 0], [.2 + s, 1], [.2, 1]], lm); k.quad((-w, y0, a), (-w, y0, b), (-w, y1, b), (-w, y1, a), mat, [[.5, 0], [.5 + s, 0], [.5 + s, 1], [.5, 1]], lm)
def slab(k, W, D_, y0, y1, e, r=.005, lm=40, mat=W_): k.box(-W / 2 + e, y0, 0, W / 2 - e, y1, D_ - e, mat, r=r, grain='x', lm=lm)
def leg(k, x, z, h, sx, sz, w=.062):
    """square above, curved below, on a hoof turned outward"""
    Y = np.array([h, h * .55, h * .40, h * .22, .09, .045, .0]); o = np.array([0, 0, .002, -.004, -.006, .004, .006]); q = np.array([1, 1, .97, .80, .74, .98, .90]) * w; sweep(k, [(x + sx * u, y, z + sz * u) for y, u in zip(Y, o)], q, q, W_, c=.006, lm=40); k.box(x + sx * .012 - .024, 0, z + sz * .012 - .024, x + sx * .012 + .024, .030, z + sz * .012 + .024, W_, r=.008, lm=0)
def incense(k, seed=1, n=13):
    """an incense bowl of blue and white, its burnt sticks curled over"""
    g = np.random.default_rng(seed); porcelain(k, [(.050, 0), (.058, .006), (.064, .03), (.069, .075), (.074, .100), (.078, .108)], 26); k.lathe([(.072, .098), (.03, .101), (1e-4, .102)], 'pl#b8a88c', 20)
    for i in range(n):
        a, r, H = g.uniform(0, 6.28), g.uniform(0, .035), g.uniform(.10, .17); b = a + g.uniform(-.5, .5); t = np.linspace(0, 1, 7); reach = g.uniform(.02, .10); P = [(r * math.cos(a) + reach * u ** 2.2 * math.cos(b), .098 + H * math.sin(u * g.uniform(1.75, 2.3)) , r * math.sin(a) + reach * u ** 2.2 * math.sin(b)) for u in t]; k.tube(P, .0013, 'pl#7a3b34', n=4)
def altartable(k, W=1.10, Dp=.575):
    """its front looks along +z, its back stands at z 0"""
    h = .88; w = W / 2; q = .034
    for sx in (-1, 1):
        for sz, z in ((-1, q), (1, Dp - q)): leg(k, sx * (w - q), z, h - .045, sx, sz)
    slab(k, W, Dp, h - .046, h - .020, .004, .006); slab(k, W, Dp, h - .022, h, -.012, .008, 60); yt = h - .046; a = w - 2 * q + .004
    with k.at(0, 0, Dp - q): fret(k, -a, a, yt - .115, yt - .012, 9); bracket(k, 1, -a, yt - .125, .23); bracket(k, -1, a, yt - .125, .23)
    for s in (-1, 1):
        with k.at(s * (w - q), 0, 0, ry=90): fret(k, -(Dp - 2 * q), -2 * q + .004, yt - .115, yt - .012, 4); bracket(k, 1, -(Dp - 2 * q), yt - .125, .20); bracket(k, -1, -2 * q, yt - .125, .20)
    # the cupboard between the legs, on a stepped foot
    c, z0, z1 = .335, .06, Dp - .105; [k.box(-c - e, y0, z0 - e * .2, c + e, y1, z1 + e, W_, r=.006, grain='x', lm=30) for y0, y1, e in ((0, .034, .050), (.034, .066, .034), (.066, .098, .017))]; k.box(-c, .098, z0, c, yt - .02, z1, W_, r=.003, grain='y', lm=40)
    from nhkitchen import kdoor
    with k.at(0, 0, z1): kdoor(k, -c + .012, -.002, .112, yt - .14, 0, 'solid', 1, W_, low=.44); kdoor(k, .002, c - .012, .112, yt - .14, 0, 'solid', -1, W_, low=.44)
    # the box on it: mouldings and two carved bands
    slab(k, W, Dp, h, h + .022, .004, .006); slab(k, W, Dp, h + .022, h + .040, .016, .006); k.box(-w + .034, h + .040, 0, w - .034, h + .110, Dp - .034, W_, lm=0, skip='Z'); band(k, W, Dp, h + .040, h + .110, .032, 'cartouche', 1.); slab(k, W, Dp, h + .110, h + .126, .022, .005); k.box(-w + .046, h + .126, 0, w - .046, h + .240, Dp - .046, W_, lm=0, skip='Z'); band(k, W, Dp, h + .126, h + .240, .044, 'frieze', 1.); slab(k, W, Dp, h + .240, h + .254, .032, .005); slab(k, W, Dp, h + .254, h + .272, .014, .006, 60); y = h + .272
    # the carved ornaments on its two front corners
    from nhcut import oval, petal
    O = [(0, 0), (.165, 0), (.165, .022), (.135, .030), (.120, .050), (.092, .052), (.078, .078), (.050, .080), (.034, .108), (.016, .124), (0, .118)]; Hh = [oval((.030, .040), .013, .020), oval((.070, .032), .015, .012), oval((.108, .022), .015, .008), oval((.022, .084), .009, .014), oval((.054, .062), .009, .008)]
    for s in (-1, 1):
        M = np.eye(4); M[0, 0] = -s; M[:3, 3] = s * (w - .026), y, Dp - .030
        with k.at(m=M): sawn(k, [O, *Hh], -.008, .008, W_, lm=0)
        M = np.zeros((4, 4)); M[3, 3] = 1; M[2, 0] = -.80; M[1, 1] = 1; M[0, 2] = s; M[:3, 3] = s * (w - .034), y, Dp - .024
        with k.at(m=M): sawn(k, [O, *Hh], -.008, .008, W_, lm=0)
    return y
def onaltar(k, y):
    """what stands on it"""
    st = lambda x0, x1, z0, z1, h: (k.box(x0, y + h - .014, z0, x1, y + h, z1, B_, r=.003, lm=0), k.box(x0 + .012, y + h - .030, z0 + .012, x1 - .012, y + h - .014, z1 - .012, B_, lm=0), [k.box(a, y, b, a + .022, y + h - .03, b + .022, B_, r=.003, lm=0) for a in (x0 + .006, x1 - .028) for b in (z0 + .006, z1 - .028)], k.box(x0 + .02, y + .006, z1 - .020, x1 - .02, y + h - .05, z1 - .014, B_, lm=0))
    st(-.285, .285, .10, .30, .115); st(-.095, .095, .12, .29, .155); st(-.20, .20, .30, .40, .055); st(-.075, .075, .305, .385, .105)
    for x, h, s in ((-.185, .115, 1), (0, .155, 2), (.185, .115, 3)): put(k, lambda: incense(k, s), x, y + h, .20)
    [put(k, lambda: porcelain(k, [(.010, 0), (.016, .006), (.019, .024)], 12, .5, .5, .9, .002), i * .042 - .084, y + .055, .37) for i in range(5)]
    for x, z in ((-.40, .16), (.40, .16)): put(k, lambda: k.lathe([(.034, 0), (.036, .006), (.030, .014), (.040, .06), (.052, .115), (.050, .15), (.030, .185), (.022, .215), (.026, .25), (.040, .272), (.037, .272), (.020, .235)], 'gl#d9dccb', 22), x, y, z)
    for x, z in ((-.335, .29), (.345, .30)): put(k, lambda: porcelain(k, [(.026, 0), (.028, .006), (.040, .05), (.044, .09), (.034, .125), (.019, .150), (.020, .168), (.029, .182)], 20), x, y, z)
    put(k, lambda: porcelain(k, [(.030, 0), (.034, .01), (.036, .055), (.030, .082), (.018, .094), (.018, .104)], 18), -.44, y, .33)
    put(k, lambda: k.lathe([(.045, 0), (.046, .008), (.030, .018), (.016, .034), (.015, .048), (.030, .060), (.082, .068), (.086, .076), (.080, .076), (.030, .070), (1e-4, .070)], 'brass', 26), .235, y, .43)
def flowerstand(k, h=.80, w=.29):
    """a tall carved stand: a square top over a carved apron, four slender curved legs, a shelf between them"""
    m = 'standw'; a = w / 2; [k.box(-a + e, y0, -a + e, a - e, y1, a - e, m, r=.005, lm=30, grain='x') for y0, y1, e in ((h - .018, h, 0), (h - .034, h - .018, .010), (h - .105, h - .034, .024), (h - .118, h - .105, .012))]
    for i in range(4):
        with k.at(ry=90 * i): k.quad((-a + .026, h - .102, a - .0235), (a - .026, h - .102, a - .0235), (a - .026, h - .036, a - .0235), (-a + .026, h - .036, a - .0235), 'frieze', [[.1, 0], [.4, 0], [.4, 1], [.1, 1]], lm=0); fretty = h - .118; sweep(k, [(a - .030 + u, y, a - .030 + u) for y, u in ((fretty, .002), (h * .72, .010), (h * .55, .002), (h * .30, -.008), (.10, -.004), (.03, .006), (0, .010))], [.034, .036, .026, .022, .024, .032, .030], [.034, .036, .026, .022, .024, .032, .030], m, c=.005, lm=0)
        with k.at(0, 0, 0, ry=90 * i):
            with k.at(0, 0, a - .030): [bars(k, [(s * (a - .046), h - .124), (s * (a - .046), h - .20), (s * (a - .070), h - .20), (s * (a - .070), h - .155), (s * (a - .100), h - .155), (s * (a - .100), h - .124)], .009, .012, m) for s in (-1, 1)]
    k.box(-a + .036, .155, -a + .036, a - .036, .172, a - .036, m, r=.004, lm=0); k.solid((-a, 0, -a), (a, h, a))
def altarcorner(k, ph):
    X, Z = D.HALL[2], D.HALL[3]
    with k.at(6.05, 0, Z - .004, ry=180): y = altartable(k); onaltar(k, y); k.solid((-.56, 0, 0), (.56, 1.2, .59))
    for x, z, on in ((5.345, 7.98, 1), (6.86, 7.99, 0)):
        with k.at(x, 0, z):
            flowerstand(k)
            if on: put(k, lambda: porcelain(k, [(.045, 0), (.05, .004), (.095, .022), (.118, .034)], 26, 2., .55, .95), 0, .80, 0)
            else: put(k, lambda: (vase(k, .20, .055, 'e6e9e4'), flowers(k, ['e6c84a', 'f0dc7a', 'd8ae32'], n=16, h=.20, sp=.11, y=.18, seed=6, r=.020)), 0, .80, 0)
    # the lotus picture, dark in its frame, on the front door's wall
    w, h, m = .84, .82, 'lacq'
    with k.at(X, 1.74, 7.66, ry=-90): [k.box(*q, .004, *p, .030, m, r=.004, lm=0) for q, p in (((-w / 2, -h / 2), (w / 2, -h / 2 + .06)), ((-w / 2, h / 2 - .06), (w / 2, h / 2)), ((-w / 2, -h / 2 + .06), (-w / 2 + .06, h / 2 - .06)), ((w / 2 - .06, -h / 2 + .06), (w / 2, h / 2 - .06)))]; k.picture((-w / 2 + .055, -h / 2 + .055, .016), (w / 2 - .055, -h / 2 + .055, .016), (w / 2 - .055, h / 2 - .055, .016), (-w / 2 + .055, h / 2 - .055, .016), 'lotusdark', lm=60)
