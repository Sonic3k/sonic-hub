"""what stood in the hall: the leather sofa and the walnut table of 11/2013, the screen's television, the altar, the dining set, and what came later"""
from nhkitchen import *
from nhjoin import sawn, sweep
from nhsoft import cushion, tuft
from nhcloth import *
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
    for i, s in ((0, -1), (10, 1)): c = P[i]
def cushions(k, ph):
    a = np.sin(np.linspace(-1, 1, 19) * np.pi / 2); a, b = np.meshgrid(a, a); once = np.stack([(1 - a) / 2, (1 - b) / 2], 2)                # (a picture lies once over a cushion, seen from before the sofa)
    q = lambda x, y, z, c, ry=0, rx=-68, rz=0, w=.42, t=.14, h=None: put(k, lambda: cushion(k, w, h or w, t, c, seed=int(x * 97 + z * 31), uv=once if c.startswith('cush') else None), x, y, z, ry=ry, rx=rx, rz=rz)
    R_, G = 'cl#7a1b27', 'cl#55585a'
    if ph == 'moi': q(3.085, .515, 7.33, R_, 14, -62, rz=10, w=.45, t=.16); q(1.565, .470, 7.625, R_, 6, -47, rz=4, w=.47, t=.16); q(.755, .395, 7.41, G, 2, -9, w=.46, t=.14); q(.625, .515, 7.30, R_, 3, -12, rz=-11, w=.47, t=.16)
    elif ph == 'he14': q(2.865, .433, 7.482, R_, -2, -9, rz=7, t=.17); q(1.55, .520, 7.576, R_, 3, -38, rz=9, t=.15); q(1.13, .538, 7.577, 'bedpr', -8, -37, rz=7, w=.46, h=.42, t=.15); q(1.04, .427, 7.034, R_, 2, 7, w=.45, t=.17); q(.846, .445, 6.62, 'leafg', 0, -6, rz=16, w=.45, t=.16); q(.46, .47, 6.64, G, 20, -22, rz=-8); put(k, lambda: cloth(k, .62, .46, .225, 'cl#c2c676', 67), .56, .425, 6.98, ry=80)
    elif ph == 'n16': q(2.83, .60, 7.61, 'cushflower', -10, -60, rz=8, w=.46, t=.16); q(2.42, .57, 7.60, 'cushdeer', 9, -56, rz=-6, w=.46, t=.15); q(1.42, .57, 7.60, 'cushcity', 5, -56, rz=4, w=.46, t=.15); q(.78, .60, 7.56, 'cushdeer', 12, -60, rz=5, w=.46, t=.15)
    elif ph == 'n19': q(3.00, .60, 7.62, 'cushdeer', -12, -60, w=.46, t=.15); q(1.1, .60, 7.60, 'cushcity', 10, -60, w=.46, t=.15); q(.72, .60, 7.55, 'cushflower', 6, -60, w=.46, t=.15)
def cloth(k, w, d, h, mat, seed=1, n=24):
    """a thrown cloth: folds that run every way over what it fell on, its edge on the ground"""
    r = R(seed); p = r.uniform(0, 6.28, 8); u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1)); a = np.arctan2(v, u); q = np.maximum(np.abs(u), np.abs(v)); g = q * (1 + .10 * np.sin(a * 3 + p[0]) + .06 * np.sin(a * 7 + p[1])); s = np.where(q > 0, q / np.maximum(np.hypot(u, v), 1e-6), 1.) ** .55; x, z = u * s * w / 2 * (1 + .10 * np.sin(a * 3 + p[0])), v * s * d / 2 * (1 + .10 * np.sin(a * 5 + p[1])); f = np.sin(x * 31 + 9 * z + p[2] + 1.6 * np.sin(z * 17 + p[3])) * .5 + np.sin(z * 37 - 13 * x + p[4] + 1.4 * np.sin(x * 21 + p[5])) * .5; y = .003 + h * np.clip(1 - g ** 2.4, 0, 1) * (.72 + .28 * np.sin(x * 9 + p[6]) * np.sin(z * 11 + p[7])) + (.020 * f + .016) * np.clip(1 - q ** 6, 0, 1); c1, c2 = (1 - np.abs(np.sin(x * 47 + 21 * z + p[1] + 1.4 * np.sin(z * 27 + p[0])))) ** 2, (1 - np.abs(np.sin(z * 53 - 25 * x + p[3] + 1.2 * np.sin(x * 34 + p[2])))) ** 2; y = y + min(.016, h * .14) * (c1 + .8 * c2 - .55) * np.clip(1 - q ** 5, 0, 1); k.net(np.stack([x, y, -z], 2), mat, lm=60, two=False)
def rtube(w, h, r, n=7):
    """a rectangle with rounded corners, anticlockwise from the lower right (x, y)"""
    o = []
    for cx, cy, a0 in ((w / 2 - r, r, -90), (w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180)): o += [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.radians(np.linspace(a0, a0 + 90, n))]
    return o
def lowtable(k, x, z, ph):
    """the walnut table bent round its ends, black glass on top, open underneath (19/11/2013)"""
    W, Dp, H = 1.30, .80, .310; m = 'walnut' if ph not in ('n19', 'n23') else 'walnutr'                     # (redder since the woodwork was done over in 2017)
    with k.at(x, .050, z):
        A, B = np.array(rtube(W, H, .070)), np.array(rtube(W - .09, H - .09, .045)) + [0, .045]; n = len(A); L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[A, A[:1]], axis=0).T))]
        for P, s, lm in ((A, 1, 60), (B, -1, 40)):
            t = np.gradient(np.r_[P[-1:], P, P[:1]], axis=0)[1:-1]; N = nrm(np.stack([t[:, 1], -t[:, 0]], 1)) * s; rows = np.array([np.c_[P, np.full(n, zz)] for zz in (Dp / 2, -Dp / 2)]); nn = np.array([np.c_[N, np.zeros(n)]] * 2)
            Q = np.concatenate([rows, rows[:, :1]], 1); M_ = np.concatenate([nn, nn[:, :1]], 1); uv = np.stack([np.tile(np.array([0, Dp])[:, None], (1, n + 1)), np.tile(L, (2, 1))], 2); T = [t_ for i in range(n) for t_ in ([i, i + 1, n + 1 + i + 1], [i, n + 1 + i + 1, n + 1 + i])]; T = np.array(T); T = T[:, ::-1] if s > 0 else T; k.add(Q.reshape(-1, 3), M_.reshape(-1, 3), uv.reshape(-1, 2), T, m, np.stack([uv[..., 1], uv[..., 0]], 2).reshape(-1, 2), lm)
        for zz, s in ((Dp / 2, 1), (-Dp / 2, -1)): T = [t_ for i in range(n) for t_ in ([i, (i + 1) % n, n + (i + 1) % n], [i, n + (i + 1) % n, n + i])]; T = np.array(T); k.add(np.r_[np.c_[A, np.full(n, zz)], np.c_[B, np.full(n, zz)]], np.tile([0, 0, s], (2 * n, 1)), np.r_[A, B], T if s > 0 else T[:, ::-1], m, lm=0)
        k.box(-W / 2 + .075, H + .001, -Dp / 2 + .014, W / 2 - .075, H + .007, Dp / 2 - .014, 'blackglass', r=.002, lm=60); k.box(-W / 2 + .05, .05, -.008, W / 2 - .05, H - .05, .008, m, lm=30)
        for sx in (-1, 1):
            for sz in (-1, 1): k.cyl((sx * .52, -.050, sz * .30), (sx * .52, 0, sz * .30), .028, 'pl#151517', n=12)
    k.solid((x - W / 2, 0, z - Dp / 2), (x + W / 2, .367, z + Dp / 2))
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
    for y0, y1, e in ((h - .10, h - .02, .004), (.16, .20, .018)) if h > .36 else ((h - .11, h - .02, .005),):
        for s in (-1, 1): k.box(-.14 - e * .5, y0, s * (.125 + e) - .003, .14 + e * .5, y1, s * (.125 + e) + .003, 'pl#' + c, lm=0); k.box(s * (.145 + e) - .003, y0, -.12 - e * .5, s * (.145 + e) + .003, y1, .12 + e * .5, 'pl#' + c, lm=0)
    k.solid((-.16, 0, -.15), (.16, h, .15))
def basket(k, c='1f3f9a'):
    k.lathe([(.10, 0), (.105, .01), (.135, .26), (.142, .262), (.142, .27), (.13, .27), (.10, .012), (1e-4, .012)], 'pl#' + c, 20)
def wbasket(k, c='1f3f9a', bag_=True, B=.064, T_=.086, H=.20):
    """a square blue basket of plastic lattice, a thin bag hung in it"""
    w = lambda y: B + (T_ - B) * y / H; m = 'pl#' + c
    for r_ in range(4):
        with k.at(0, 0, 0, ry=90 * r_):
            for u in np.linspace(-1, 1, 8)[:-1]: beam(k, (u * w(0), .004, w(0)), (u * w(H), H, w(H)), .011 * T_ / .086, .004, m, up=(0, 0, 1), lm=0)
            for y in np.linspace(.008, H - .040, 7): beam(k, (-w(y), y, w(y)), (w(y), y, w(y)), .004, .011, m, lm=0)
            beam(k, (-w(H), H - .013, w(H)), (w(H), H - .013, w(H)), .008, .034, m, lm=0)
    k.box(-B, 0, -B, B, .006, B, m, lm=0); q = np.random.default_rng(4).uniform(0, 6, 3); f = lambda a: 1 / max(abs(math.cos(a)), abs(math.sin(a)))
    def bag(u, v):
        a = -u * 2 * math.pi; e = np.array([1 / np.maximum(np.abs(np.cos(b)), np.abs(np.sin(b))) for b in np.atleast_1d(a).ravel()]).reshape(np.shape(a)) ** .8; y = np.interp(v, [0, .75, .85, 1], [.04, H + .012, H + .016, H - .045]); r_ = np.interp(v, [0, .75, .85, 1], [B * .85, T_ * .90, T_ * 1.03, T_ * 1.12]) * e * (1 + .05 * np.sin(u * 44 + q[0]) + .04 * np.sin(u * 27 + v * 6 + q[1])); return np.array([r_ * np.cos(a), y + .008 * np.sin(u * 31 + q[2]), r_ * np.sin(a)])
    bag_ and k.sheet(bag, 40, 9, 'cup', lm=0, two=True)
def cube(k):
    """a leather stool, a little narrower above, its top hollowed, a seam round it"""
    tuft(k, -.142, -.132, .142, .132, .012, .350, 'leather2', r=.028, puff=-.010, belt=.308, bulge=.004, lm=60, seed=71); k.box(-.12, 0, -.11, .12, .014, .11, 'black', lm=0); k.solid((-.15, 0, -.14), (.15, .36, .14))
def aircon(k, L=.80, c='f1f0ea', slot='24262a', H=.278):
    """a split unit's indoor half: its back at z 0"""
    o = [(0, 0), (.13, 0), (.185, .045), (.200, .11), (.196, .225), (.165, .272), (0, .278)]; o = [(z, y * H / .278) for z, y in o]; n = len(o)
    P = np.array(o)
    for i in range(n - 1): a, b = P[i], P[i + 1]; k.quad((-L / 2, a[1], a[0]), (L / 2, a[1], a[0]), (L / 2, b[1], b[0]), (-L / 2, b[1], b[0]), 'pl#' + c, lm=40)
    for s in (-1, 1): q = [[s * L / 2, y, z] for z, y in o]; T = [[0, i, i + 1] for i in range(1, n - 1)]; k.add(q, [[s, 0, 0]] * n, P, T if s < 0 else [t[::-1] for t in T], 'pl#e9e8e1', lm=0)
    k.box(-L / 2 + .05, .012, .11, L / 2 - .05, .045, .186, 'pl#' + slot, lm=0); k.box(-L / 2 + .04, .035, .15, L / 2 - .04, .042, .20, 'pl#' + c, r=.003, lm=0)
def tv(k, on, w=1.09, h=.598):
    """the television of 2014 on its ring"""
    k.box(-w / 2, .05, -.03, w / 2, .05 + h, .012, 'gl#0b0b0d', r=.004, lm=30); k.quad((-w / 2 + .016, .068, .0125), (w / 2 - .016, .068, .0125), (w / 2 - .016, .036 + h, .0125), (-w / 2 + .016, .036 + h, .0125), 'tvshow' if on else 'smoke', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); on and k.lamp('screen', 1, (-w / 2 + .02, .07, .02), (w - .04, 0, 0), (0, h - .04, 0)); k.box(-.05, .02, -.02, .05, .06, .0, 'silver', r=.004, lm=0)
    t = np.linspace(0, 2 * math.pi, 40, endpoint=False); k.tube([(.24 * math.cos(a), .008, .02 + .12 * math.sin(a)) for a in t], .008, 'silver', n=8, closed=True); k.box(-.03, .0, -.10, .03, .012, .12, 'silver', r=.003, lm=0)
def tower(k): k.box(-.085, 0, -.085, .085, .012, .085, 'gloss', r=.004, lm=0); k.box(-.045, .012, -.05, .045, .56, .05, 'gl#101012', r=.006, lm=30); k.box(-.04, .05, .05, .04, .54, .054, 'mt#1a1a1c', lm=0)
def telly(k, ph, x=1.64, z=4.30):
    with k.at(x if ph != 'n16' else x - .05, .624, z, ry=0 if ph != 'n16' else 5): tv(k, True)
    for s in (-.73, .73) if ph != 'n16' else (.40,): put(k, lambda: tower(k), x + s, .624, z + .02 if ph != 'n16' else 4.135)
    if ph == 'n16':                                                                  # where the other loudspeaker had been: yellow orchids, a gilt plate on its stand
        with k.at(.78, .624, 4.27): k.lathe([(.050, 0), (.070, .02), (.078, .105), (.072, .110), (.066, .095), (1e-4, .092)], 'gl#1b1a1c', 24)
        rg = np.random.default_rng(44); [k.tube([(.78 + rg.normal(0, .02), .715, 4.27 + rg.normal(0, .02)), tuple(np.array((.78, .95, 4.27)) + rg.normal(0, .05, 3)), tuple(np.array((.78, 1.02, 4.27)) + rg.normal(0, .10, 3) * [1, .8, 1])], [.005, .004, .001], 'blade#4f7a34', n=4) for _ in range(12)]
        for a, h in ((-.10, 1.18), (.055, 1.27)):
            S = [np.array((.78 + a * t ** 1.5 * 1.1, .72 + (h - .72) * t, 4.27 + .03 * t)) for t in np.linspace(0, 1, 9)]; k.tube([tuple(p) for p in S], .0035, 'blade#6f8a3a', n=5)
            for p in S[4:]:
                for _ in range(2): put(k, lambda: [k.sheet(lambda u, v, b=b: np.array([math.cos(b) * .034 * v - math.sin(b) * (u - .5) * .026 * np.sin(np.pi * np.minimum(1, v * .9 + .1)), .010 * v ** 2, math.sin(b) * .034 * v + math.cos(b) * (u - .5) * .026 * np.sin(np.pi * np.minimum(1, v * .9 + .1))]), 3, 4, 'mt#' + ('d9cf4a', 'c9c03c', 'e4dc6a')[int(b) % 3], lm=0, two=True) for b in np.arange(5) * 1.257], *(p + rg.normal(0, .020, 3)), ry=rg.uniform(0, 360), rx=rg.uniform(40, 100))
        with k.at(.985, .624, 4.385, ry=30, rx=-14): k.box(-.075, 0, -.012, .075, .150, 0, 'gl#4a1c1e', r=.004, lm=0); put(k, lambda: k.lathe([(.060, 0), (.058, .006), (.040, .004), (.030, .009), (1e-4, .011)], 'me#c9a23a', 14), 0, .078, .001, rx=90); [k.ball(.052 * math.cos(b), .078 + .052 * math.sin(b), .003, .010, 'me#c9a23a', 8, 6) for b in np.arange(12) * .5236]
    if ph == 'n16':                                                                  # tea things at the bench's end (25/9/2016)
        with k.at(2.665, .624, 4.165, ry=139): k.lathe([(.040, 0), (.070, .02), (.080, .06), (.064, .11), (.036, .125), (.014, .132), (.016, .146), (1e-4, .15)], 'gl#f1efe8', 24); k.tube([(.07, .05, 0), (.11, .08, 0), (.125, .12, 0)], [.014, .011, .007], 'gl#f1efe8', n=8); k.tube([(-.07, .10, 0), (-.115, .105, 0), (-.12, .055, 0), (-.075, .035, 0)], .007, 'gl#f1efe8', n=6)
        with k.at(2.495, .624, 4.385, ry=-35): k.lathe([(.038, 0), (.043, .006), (.043, .120), (.039, .120), (1e-4, .012)], 'gl#eef0ee', 26); k.sheet(lambda u, v: np.array([.0434 * np.sin((u - .5) * 1.7), .030 + .060 * v, .0434 * np.cos((u - .5) * 1.7)]), 8, 2, 'gl#3f9fc4', lm=0); k.tube([(-.042, .098, 0), (-.076, .095, 0), (-.076, .035, 0), (-.042, .028, 0)], .007, 'gl#eef0ee', n=6)
        put(k, lambda: k.lathe([(.030, 0), (.036, .112), (.034, .112), (.028, .010), (1e-4, .010)], 'cup', 16), 2.625, .624, 4.350); put(k, lambda: bottle(k, .195, .030, '86b4cf', 'e6ecee'), 2.690, .624, 4.020)
    # under it: the subwoofer, boxes, a player
    k.box(.56, .07, 4.20, .72, .40, 4.42, 'gl#121214', r=.004, lm=0); y = .392
    k.box(1.20, y, 4.16, 1.42, y + .045, 4.36, 'pl#dcdcda', r=.004, lm=0); k.box(1.46, y, 4.14, 1.90, y + .055, 4.42, 'gloss', r=.003, lm=0); k.box(1.28, y + .02, 4.361, 1.29, y + .026, 4.363, 'led', lm=0); k.box(1.92, y, 4.18, 2.12, y + .02, 4.36, 'pa#2a6ab8', lm=0); k.box(1.93, y + .02, 4.19, 2.11, y + .035, 4.35, 'pa#c8b83a', lm=0)
    with k.at(.72, 1.043, 4.22, ry=20): k.box(-.05, 0, -.02, .05, .012, .02, 'pl#2a5a8a', lm=0); field(k, [(-.05, .012), (.05, .012), (.065, .09), (0, .15), (-.065, .09)], [(0, 0), (.004, .01), (.012, .012)], 'gl#5fb8dc', lm=0)
class worn:
    """for a while a thing is made in other woods: with worn(k, {'altarr': 'altarw'}): …"""
    def __init__(s, k, d): s.k, s.d = k, d
    def __enter__(s): s.was = s.k.add; s.k.add = lambda P, N, U, T, mat, *a, **o: s.was(P, N, U, T, s.d.get(mat, mat), *a, **o)
    def __exit__(s, *e): del s.k.add
def altar(k, ph):
    """the carved altar table with its back to the screen's boards, looking to the dining side (4/7/2014), in a golden varnish: the same that later stood by the front door, red-brown since the woodwork was done over in 2017"""
    from nhaltar import altartable, onaltar
    with k.at(1.10, 0, 3.76, ry=180):
        with worn(k, {'altarr': 'altarw', 'frieze': 'friezeg', 'cartouche': 'cartoucheg'}): y = altartable(k)
        onaltar(k, y); [put(k, lambda: (vase(k, .24, .055, 'dfe4ea'), flowers(k, ['e8c23a', 'f0d86a', 'd8a82a'], n=16, h=.24, sp=.11, y=.20, seed=5 + s, r=.022)), s * .49, y, .20) for s in (-1, 1)]; k.lamp('altar', 0, (0, y + .28, .42), r=.02); k.solid((-.56, 0, 0), (.56, 1.2, .59))
        if ph == 'he14':                                                              # a hand of bananas at its end
            with k.at(-.40, y, .42, ry=20): [k.tube([(-.10 * math.cos(a), .030 + .02 * i % .05, -.02 + .10 * math.sin(a) * .5 + (i - 2.5) * .030) for a in np.linspace(.35, 2.8, 8)], [.006, .014, .018, .019, .019, .018, .013, .005], 'mt#d3cf3c', n=8) for i in range(6)]
def ring_(k, a, b, rows, mat, n=48, p=3.2, wave=None, cut=None):
    """a dish of rounded outline: rows of (how much of its half length a and half width b, height), from its foot inward; wave(angle, row): how much higher the edge stands there"""
    t = np.linspace(0, 2 * math.pi, n + 1); c, s_ = np.cos(t), np.sin(t); f = lambda v: np.sign(v) * np.abs(v) ** (2 / p); X, Z = a * f(c), b * f(s_)
    if cut: m = (cut - 0.) / np.maximum(np.abs(X) + np.abs(Z), 1e-6); X, Z = X * np.minimum(m, 1), Z * np.minimum(m, 1)           # its corners cut off
    P = np.array([[(q * x, y + (wave(u, i) if wave else 0.), q * z) for x, z, u in zip(X, Z, t)] for i, (q, y) in enumerate(rows)]); k.net(P[:, ::-1], mat, lm=0, two=True)
def tet(k):
    """the evening of 2/2/2014, the third of Tết: every thing where that evening's two pictures have it, taken together with their cameras"""
    y = .367; wh = 'gl#f3f3ef'; rg = np.random.default_rng(22); at = lambda f, x, z, ry=0, h=y: put(k, f, x, h, z, ry=ry)
    # the tray: five cups turned down on their saucers, a tall pot
    def tray(): bump = lambda a, i: .016 * max(0, math.cos(a)) ** 8 * (i in (2, 3)) + .016 * max(0, -math.cos(a)) ** 8 * (i in (2, 3)); ring_(k, .208, .150, [(.86, .001), (.93, .010), (1., .030), (.965, .031), (.90, .010), (.5, .008), (.001, .008)], wh, 64, 9., bump, cut=.296)
    at(tray, 2.640, 6.080, 90)
    def turned_(): k.lathe([(.020, 0), (.030, .002), (.060, .012), (.062, .0145), (.058, .0145), (.030, .006), (1e-4, .006)], wh, 28); k.tube([(.0595 * math.cos(a), .0146, .0595 * math.sin(a)) for a in np.linspace(0, 6.283, 29)[:-1]], .0009, 'gl#6f86b8', n=4, closed=True); k.lathe([(.0365, .008), (.0370, .012), (.0335, .034), (.0245, .058), (.0195, .064), (.0195, .070), (.0165, .070), (1e-4, .067)], wh, 26); k.tube([(.031, .046, 0), (.047, .044, 0), (.050, .030, 0), (.0365, .022, 0)], .0032, wh, n=6)
    for x, z, r in ((2.690, 6.180, 200), (2.580, 6.172, 130), (2.565, 6.068, 160), (2.672, 6.066, 215), (2.700, 5.950, 100)): at(turned_, x, z, r, y + .008)
    def pot(): k.lathe([(.030, 0), (.036, .003), (.047, .028), (.052, .070), (.049, .096), (.038, .110), (.034, .113), (.037, .115), (.031, .127), (.016, .135), (.008, .138), (.007, .145), (.0105, .150), (.008, .156), (1e-4, .158)], wh, 32); k.tube([(.046, .046, 0), (.074, .062, 0), (.088, .094, 0), (.104, .118, 0)], [.016, .012, .0085, .0065], wh, n=10); k.tube([(-.044, .102, 0), (-.068, .108, 0), (-.084, .090, 0), (-.080, .056, 0), (-.048, .030, 0)], [.006, .0062, .0062, .006, .0055], wh, n=8)
    at(pot, 2.570, 5.955, -98, y + .009)
    # three square jars of basket-work china, their lids drawn up to a loop
    def jar(s=1.):
        N, H = 64, 14; t = np.linspace(0, 2 * math.pi, N + 1); f = lambda v: np.sign(v) * np.abs(v) ** (2 / 5.); rows = []
        for i in range(H + 1):
            v = i / H; w = (.0445 + .0105 * math.sin(math.pi * min(1, v * 1.08)) ** .8) * s; u = np.arange(N + 1); r = w + .0011 * s * np.where((u // 4 + int(v * 7.99)) % 2, 1, -1) * (0 < i < H); rows.append(np.stack([r * f(np.cos(t)), np.full(N + 1, v * .080 * s), r * f(np.sin(t))], 1))
        k.net(np.array(rows)[:, ::-1], wh, lm=0, two=True); ring_(k, .0510 * s, .0510 * s, [(.96, .079 * s), (1.03, .082 * s), (1.03, .087 * s), (.55, .101 * s), (.16, .112 * s), (.001, .113 * s)], wh, 32, 6.); k.tube([(.0085 * s * math.cos(a), (.121 + .0095 * math.sin(a)) * s, 0) for a in np.linspace(0, 6.283, 13)[:-1]], .0030 * s, wh, n=6, closed=True)
    at(jar, 2.402, 6.322, -8); at(jar, 2.287, 6.336, -10); at(lambda: jar(.80), 2.287, 6.204, -6)
    # a bowl of cut glass with biscuits, the sweets' box with its roses, a plate of fruit with a knife over it, a candle in its glass
    at(lambda: (k.lathe([(.028, 0), (.044, .002), (.061, .018), (.066, .034), (.063, .048), (.050, .061), (.028, .069), (.012, .071), (.012, .077), (1e-4, .078)], 'cup', 16), k.lathe([(.040, .003), (.057, .019), (.058, .027), (1e-4, .031)], 'mt#93602f', 14), [k.ball(.036 * math.cos(a) * q, .030, .036 * math.sin(a) * q, .012, 'mt#a97040', 8, 6, sy=.5) for q, m in ((1, 8), (.45, 4)) for a in np.arange(m) * 6.283 / m]), 2.103, 6.045)
    def sweets():
        k.lathe([(.098, 0), (.128, .004), (.146, .028), (.150, .040), (.146, .044)], 'gl#e6b3bd', 8); k.lathe([(.149, .040), (.152, .044), (.151, .050), (.139, .057), (.060, .062), (1e-4, .0625)], 'gl#efd0d2', 8); k.lathe([(.017, .062), (.013, .069), (.021, .075), (.019, .081), (1e-4, .083)], 'gl#eec9cc', 18); r_ = np.random.default_rng(5)
        for a0, q0 in ((150, .098), (185, .104), (215, .092), (330, .100), (300, .080), (75, .108), (120, .060)):
            for _ in range(7): a, q, s_ = np.radians(a0 + r_.normal(0, 11)), q0 + r_.normal(0, .014), r_.uniform(.006, .015); c = ('b9283c', 'cf4a5c', 'dc7f8a', 'e7a6a8', '86a06a', 'c96a4a')[int(r_.integers(6))]; h_ = .0628 - .0052 * max(0, (q - .06) / .08); k.lathe([(s_, h_ + .0004), (1e-4, h_ + .0009)], 'gl#' + c, 7) if q * 1.02 < .001 else put(k, lambda: k.lathe([(s_, 0), (s_ * .6, .0007), (1e-4, .0009)], 'gl#' + c, 7), q * math.cos(a), h_, q * math.sin(a), rz=0)
    at(sweets, 2.112, 6.255, 14)
    fr = lambda r_, c: ring_(k, r_, r_ * .94, [(.55, 0), (.62, .003), (1., .020), (.985, .022), (.60, .006), (.001, .005)], c, 44, 2., lambda a, i: .005 * math.sin(a * 9) * (i in (2, 3)))
    at(lambda: (fr(.103, wh), [k.box(a - .018, .007, b - .008, a + .018, .022, b + .008, c, r=.005, lm=0) for a, b, c in ((-.03, .02, 'mt#d6c65a'), (.015, .035, 'mt#c9bd52'), (.03, -.02, 'mt#ddd07a'), (-.02, -.03, 'mt#b7ac44'))]), 2.165, 6.530, 20); at(lambda: (k.box(-.010, 0, -.010, .112, .016, .010, 'mt#7d3324', r=.005, lm=0), k.box(-.118, .006, -.010, -.010, .008, .009, 'steelm', lm=0)), 2.262, 6.565, -86, y + .021)
    at(lambda: (k.lathe([(.022, 0), (.0255, .002), (.0255, .036), (.023, .036)], 'gl#d9dcda', 18), k.disc(.0225, .030, 'gl#e9e6de', 16)), 2.322, 6.460)
    # remote controls: a white one, a dark one still in its bag; a red pen; a folded paper by the window
    def zap(c, L=.21, b=True): k.box(-L / 2, 0, -.024, L / 2, .019, .024, 'pl#' + c, r=.006, lm=0); b and [k.box(-L * .38 + i * .017, .0188, -.016 + j * .013, -L * .38 + i * .017 + .010, .0202, -.016 + j * .013 + .008, 'pl#' + (('8d9094', 'a9adb0')[(i + j) % 2] if i < 9 or c != 'e9eae8' else ('c43a34', '3f9a4c', '3a62b8')[j]), lm=0) for i in range(11) for j in range(3)]
    at(lambda: zap('e9eae8'), 2.366, 6.562, 57); at(lambda: (zap('17181a', .17, False), k.box(-.100, .001, -.034, .100, .023, .034, 'cup', r=.006, lm=0)), 2.548, 6.498, 98); at(lambda: (k.box(-.05, 0, -.007, .035, .012, .007, 'pl#c21f24', r=.003, lm=0), k.box(.035, .001, -.006, .055, .010, .006, 'chrome', r=.002, lm=0)), 1.836, 6.608, 28); at(lambda: k.box(-.045, 0, -.011, .045, .016, .011, 'pa#efebe2', r=.003, lm=0), 1.714, 5.942, 84)
    # two leaf-green dishes: mandarins, dark grapes; a black dish; a food box; two black beakers with more remote controls standing in them
    at(lambda: (fr(.128, 'gl#68b544'), [k.ball(.050 * math.cos(a) * q, .034 + h_, .050 * math.sin(a) * q, .0275, 'mt#e2702a', 16, 11, sy=.86) for a, q, h_ in ((.2, 1, 0), (1.45, 1, 0), (2.7, 1, 0), (3.95, 1, 0), (5.2, 1, 0), (.6, .1, .020))]), 1.925, 6.500, 12)
    at(lambda: (fr(.112, 'gl#5fae40'), [k.ball(rg.normal(0, .036), .020 + abs(rg.normal(0, .013)), rg.normal(0, .036), rg.uniform(.0095, .0125), 'gl#1d1420', 9, 6) for _ in range(46)], [k.tube([(-.06 + .03 * n, .04, -.03), (-.02 + .03 * n, .055, .0), (.03 + .02 * n, .045, .04)], .0014, 'mt#6a5a34', n=4) for n in range(3)]), 1.702, 6.522, -10)
    at(lambda: (k.lathe([(.046, 0), (.066, .008), (.072, .030), (.068, .031), (.060, .012), (1e-4, .009)], 'gl#121314', 28), k.box(-.05, .020, -.010, .03, .024, .002, 'pl#c8202a', r=.001, lm=0), k.tube([(.055 * math.cos(a) * .5 + .012, .026, .02 * math.sin(a)) for a in np.linspace(0, 6.283, 13)[:-1]], .003, 'pl#e9e9e6', n=5, closed=True)), 1.565, 6.548, 30)
    at(lambda: (k.box(-.088, 0, -.052, .088, .088, .052, 'cup', r=.010, lm=0), k.box(-.095, .086, -.059, .095, .100, .059, 'pl#b8cce2', r=.005, lm=0), k.box(-.070, .099, -.036, .070, .104, .036, 'pl#d5e1ec', r=.003, lm=0), heap(k, .125, .070, .040, 'cl#ece8dc', 7)), 1.822, 6.262, 68)
    beaker = lambda h: k.lathe([(.031, 0), (.034, .005), (.0375, h), (.034, h), (.030, .010), (1e-4, .008)], 'gl#0e1012', 22)
    at(lambda: beaker(.112), 1.688, 6.212); at(lambda: beaker(.105), 1.540, 6.375); at(lambda: beaker(.100), 1.612, 6.330)
    for x, z, L, t, r_, c in ((1.690, 6.214, .205, 15, 60, '1a1c20'), (1.538, 6.372, .165, -6, 80, '3a3d42')):
        with k.at(x, y + .012, z, ry=r_, rz=-t): k.box(-.008, 0, -.021, .008, L, .021, 'pl#' + c, r=.003, lm=0); k.box(-.011, .06, -.025, .011, L + .018, .025, 'cup', r=.004, lm=0); k.box(.0082, L * .62, -.014, .0088, L * .9, .014, 'pl#7f868c', lm=0)
    # in the slot under the top: cartons, something of green plastic
    [put(k, lambda: k.box(-a / 2, 0, -b / 2, a / 2, h_, b / 2, m_, r=.004, lm=0), x, .097, z, ry=r) for x, z, r, a, b, h_, m_ in ((2.625, 5.965, 4, .045, .17, .16, 'pa#5aa544'), (2.495, 5.960, 6, .17, .15, .13, 'pa#e6e3ee'), (2.330, 5.955, -4, .14, .13, .17, 'pa#e0dcea'), (2.180, 5.965, 5, .15, .16, .15, 'pa#8b7a68'), (2.180, 5.965, 5, .12, .10, .165, 'pa#2c241f'), (1.965, 5.950, -3, .20, .15, .15, 'pa#dfe2ee'))]; put(k, lambda: heap(k, .24, .20, .12, 'pl#5fae3c', 8), 1.720, .097, 5.950)
    # the rug with its leaves, the three stools drawn out of the arm, a low plastic stool by the door left ajar, the paper basket with its bag, a bottle
    x0, x1, z0, z1 = .60, 3.53, 5.07, 7.07; k.box(x0, .001, z0, x1, .011, z1, 'cl#6b5f50', r=.003, lm=0, skip='y'); k.quad((x0 + .003, .0115, z1 - .003), (x1 - .003, .0115, z1 - .003), (x1 - .003, .0115, z0 + .003), (x0 + .003, .0115, z0 + .003), 'rug', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=70)
    for x, z, r in ((2.416, 5.372, 1), (2.012, 5.338, -8), (1.362, 5.572, 3)): put(k, lambda: cube(k), x, .012, z, ry=r)
    put(k, lambda: pstool(k, 'e7e8e2', .31), .205, 0, 5.005, ry=90, s=.92); put(k, lambda: wbasket(k, H=.235, B=.070, T_=.092), 2.450, .012, 5.765, ry=-26); put(k, lambda: bottle(k, .285, .037, '15180f', '101010', label='e2d9bd'), 1.872, .012, 5.806)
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
    """the table with its sheet of glass and the slat-backed chairs"""
    from nhjoin import table, slatchair
    x, z = {'n19': (1.655, 2.44), 'n23': (1.685, 2.43), 'he14': (1.53, 1.30)}.get(ph, (1.55, 1.31))
    with k.at(x, 0, z): table(k, glass='tableglass' if ph != 'n23' else 'tabledark')
    Q = {'he14': [(1.565, 2.07, 5), (1.905, 1.975, 1), (1.08, 1.76, 0), (1.425, .435, 181), (1.905, .445, 180)], 'moi': [(1.22, 1.98, 0), (1.80, 1.98, 0), (1.25, .62, 180), (1.80, .62, 180)], 'n16': [(1.22, 1.98, 0), (1.80, 1.98, 0), (1.25, .64, 180), (1.80, .64, 180)], 'n19': [(1.30, 2.86, 0), (1.95, 2.86, 0), (1.27, 2.03, 180), (1.92, 2.03, 180)], 'n23': [(2.08, 2.735, -2), (1.36, 2.78, 3), (1.99, 2.14, 178), (1.06, 2.11, 181)]}[ph]
    for a, b, r in Q: put(k, lambda: slatchair(k, seat='seatdark' if ph == 'n23' else None), a, 0, b, ry=180 + r)      # (by 12/2/2023 the seats and the table's top were dark, varnished anew)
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
    if ph == 'he14':                                                                  # the evening of 4/7/2014, each thing where the pictures have it
        put(k, lambda: (plate(k, .13), [k.tube([(.09 * math.cos(a), .02, .09 * math.sin(a)), (.03 * math.cos(a + .6), .06, .03 * math.sin(a + .6)), (.06 * math.cos(a + 2), .05, .06 * math.sin(a + 2))], .004, 'mt#3f7f2a', n=4) for a in np.arange(34) * .53]), 1.83, H, 1.26); put(k, lambda: bowl(k, .125, .085), 1.54, H, 1.25); put(k, lambda: bowl(k, .06, .05), 1.24, H, 1.03); put(k, lambda: bowl(k, .06, .05), 1.16, H, 1.08); put(k, lambda: bottle(k, .24, .033, '3a1a10', 'c8322c'), 1.09, H, 1.18); put(k, lambda: k.box(-.035, 0, -.07, .035, .008, .07, 'gl#1b1c20', r=.003, lm=0), 2.16, H, 1.05, ry=62)
        with k.at(1.03, H, 1.31):                                                     # fruit in a thin bag, its ears tied
            [k.ball(.045 * math.cos(a), .045, .045 * math.sin(a), .040, 'mt#c9b43a', 12, 8) for a in np.arange(5) * 1.257]; k.sheet(lambda u, v: np.array([np.interp(v, [0, .35, .7, .82, 1], [.10, .115, .055, .020, .050]) * np.cos(-u * 6.283) * (1 + .10 * np.sin(u * 31 + v * 4)), .005 + .24 * v, np.interp(v, [0, .35, .7, .82, 1], [.09, .10, .05, .016, .026]) * np.sin(-u * 6.283) * (1 + .10 * np.sin(u * 25 + 1 + v * 5))]), 30, 12, 'cup', lm=0, two=True)
        with k.at(.62, 0, 1.12, ry=87, s=.885): dchair(k, 'mahd')                             # (an older, darker chair by the window)
        with k.at(.95, 0, .60, ry=38): pstool(k); put(k, lambda: heap(k, .22, .20, .10, 'cl#c9cf5a', 64), 0, .44, 0)
        put(k, lambda: standfan(k, 1.09, 'dcdcd6', '4b5052', '39413f', .21), .25, 0, .38, ry=48)
        # along the ledge: a red bottle, the telephone, two bottles, a cloth
        y = .93; put(k, lambda: bottle(k, .16, .028, 'c01c24', 'e8e8e4'), .86, y, .115); put(k, lambda: bottle(k, .19, .030, '2f7fd0', 'e9ecee'), 2.03, y, .115); put(k, lambda: bottle(k, .17, .028, 'e6d21e', '2a8a3a'), 2.10, y, .12); put(k, lambda: heap(k, .24, .13, .055, 'cl#eef0ea', 65), 2.27, y, .115); put(k, lambda: heap(k, .12, .10, .03, 'cl#8fc05a', 66), 2.16, y, .12)
        with k.at(1.10, y, .11, ry=8): k.box(-.10, 0, -.07, .10, .035, .07, 'pl#9aa39a', r=.008, lm=0); k.box(-.095, .030, -.055, -.045, .065, .060, 'pl#8d968e', r=.010, lm=0); k.box(-.02, .035, -.03, .08, .038, .05, 'pl#c3cbc2', lm=0); k.cyl((.085, .03, -.05), (.085, .16, -.052), .003, 'pl#4a4e4c', n=6); k.tube([(-.09, .02, .06), (-.10, -.04, .10), (-.08, -.13, .105), (-.09, -.20, .09)], .004, 'pl#e8e8e2', n=5)
        # stools before the altar: a blue one, a low one of dark wood
        with k.at(1.82, 0, 3.445, ry=32): pstool(k, '3b45c4')
        with k.at(1.24, 0, 3.17, ry=2), worn(k, {'cabw': 'mahd'}): stooltop(k, .34, .26, .33)
        # the low table: bowl, bottle, tissues, remote controls, two dark mugs, nail clippers
        y = .367; put(k, lambda: tissue(k), 1.76, y, 6.15, ry=80); put(k, lambda: bottle(k, .21, .030, 'cfe0e8', '2a5ab8', label='2a6ab8', mat='cup'), 1.60, y, 6.39); [put(k, lambda: k.box(-a / 2, 0, -.022, a / 2, .018, .022, 'pl#' + c, r=.005, lm=0), x, y, z, ry=r) for x, z, r, c, a in ((1.74, 6.485, 81, 'e6e6e2', .13), (1.88, 6.705, 62, '3a3a3e', .15), (2.045, 6.58, 66, 'dededa', .18), (1.895, 6.125, 87, '2a2a2e', .19))]; put(k, lambda: bowl(k, .050, .042), 1.63, y, 6.57); put(k, lambda: k.box(-.030, 0, -.007, .030, .010, .007, 'silver', r=.003, lm=0), 2.245, y, 6.665, ry=60)
        [put(k, lambda: k.lathe([(.034, 0), (.038, .008), (.038, .085), (.034, .085), (.032, .012), (1e-4, .010)], 'gl#0d0f10', 18), x, y, z) for x, z in ((1.61, 6.285), (1.575, 6.19))]; put(k, lambda: wbasket(k, bag_=False, B=.064, T_=.086, H=.20), 2.855, 0, 6.215, ry=8)
        with k.at(.45, 0, 5.07, ry=14): [put(k, lambda: pstool(k, h=.40), 0, i * .030, 0, s=.75) for i in range(3)]
        put(k, lambda: bottle(k, .21, .030, 'cfe0e8', '2a5ab8', mat='cup'), .62, .624, 4.24)
    if ph == 'moi': tet(k)
    if ph == 'n16':                                                                   # 25/9/2016, the table shoved toward the window while the meal was laid: a tray with two bowls, a plate, remote controls, a glass, a black bag before a white carton
        y = .367; put(k, lambda: (k.box(-.115, 0, -.155, .115, .010, .155, 'pl#5f3f2c', r=.004, lm=0), [k.box(*q, 'pl#6a4732', r=.003, lm=0) for q in ((-.115, .010, -.155, .115, .024, -.145), (-.115, .010, .145, .115, .024, .155), (-.115, .010, -.145, -.105, .024, .145), (.105, .010, -.145, .115, .024, .145))]), 1.165, y, 5.645, ry=8)
        for x, z, c in ((1.155, 5.712, 'c9a77a'), (1.195, 5.580, 'b98f60')): put(k, lambda: (bowl(k, .052, .048), k.disc(.043, .036, 'gl#' + c, 16)), x, y + .010, z)
        put(k, lambda: (plate(k, .098), [k.ball(.045 * math.cos(a) * q, .018, .045 * math.sin(a) * q, .015, 'mt#' + c, 8, 6, sy=.6) for a, q, c in ((.3, 1, 'e9dcb4'), (1.7, 1, 'd9b56a'), (3.1, 1, 'efe6cf'), (4.4, 1, 'c98f4a'), (0, 0, 'f1ead6'))]), .985, y, 5.545); put(k, lambda: k.box(-.075, 0, -.006, .075, .004, .006, 'steelm', r=.001, lm=0), 1.345, y, 5.545, ry=70)
        for x, z, r in ((1.015, 6.020, 42), (1.010, 5.925, 38)): put(k, lambda: (k.box(-.095, 0, -.022, .095, .018, .022, 'pl#1d1e21', r=.005, lm=0), [k.box(-.080 + i * .020, .0178, -.013 + j * .013, -.080 + i * .020 + .010, .0190, -.013 + j * .013 + .007, 'pl#8b9095', lm=0) for i in range(7) for j in range(3)]), x, y, z, ry=r)
        put(k, lambda: k.lathe([(.030, 0), (.036, .085), (.034, .085), (.028, .010), (1e-4, .010)], 'cup', 16), .820, y, 5.915); put(k, lambda: k.box(-.055, 0, -.038, .055, .030, .038, 'pa#f1f0ec', r=.006, lm=0), .455, y, 6.005, ry=-12)
        with k.at(.505, y, 5.690, ry=84): k.box(-.125, 0, -.055, .125, .110, .055, 'gl#141416', r=.018, lm=0); k.box(-.127, .040, .050, .127, .118, .062, 'gl#17171a', r=.010, lm=0); [k.box(a - .010, .020, .060, a + .010, .062, .068, 'gl#0f0f11', r=.003, lm=0) for a in (-.06, .06)]; k.tube([(-.055, .112, 0), (-.045, .150, 0), (.045, .150, 0), (.055, .112, 0)], .008, 'gl#141416', n=8)
        put(k, lambda: k.box(-.13, 0, -.08, .13, .115, .08, 'pa#eeece7', r=.004, lm=0), .345, y, 5.665, ry=86); put(k, lambda: heap(k, .10, .07, .035, 'cl#3fa9a8', 5), 1.43, .002, 6.13)
        put(k, lambda: standfan(k, 1.0, 'bdbcb4', '707274', '6d7478', .215, base=.20), .83, 0, 4.785, ry=20); put(k, lambda: heap(k, .27, .19, .05, 'cl#e3e2de', 6), 1.14, .002, 4.965, ry=12)
    if ph == 'n19':                                                                   # an evening with guests, 13/3/2019: fruit and glasses on the low table, small things along the ledge and in the box shelves
        y = .367; q_ = k.at(-.05, 0, .135); q_.__enter__(); rg = np.random.default_rng(31); glass = lambda: k.lathe([(.030, 0), (.034, .006), (.040, .105), (.038, .105), (.031, .012), (1e-4, .012)], 'cup', 18)
        put(k, lambda: (plate(k, .14), [k.ball(*(rg.normal(0, .046, 2)[0], .026 + abs(rg.normal(0, .014)), rg.normal(0, .046)), .021, 'mt#' + ('ecd27a', 'e6c868', 'f2dc96')[n % 3], 7, 5, sy=.45) for n in range(40)]), 1.95, y, 6.43)
        with k.at(1.88, y, 6.10): k.lathe([(.05, 0), (.092, .012), (.112, .024), (.102, .021), (1e-4, .006)], 'gl#8fd020', 26)
        for n in range(11): a = n * .7; put(k, lambda: k.sheet(lambda u, v: np.array([(u - .5) * .066, .026 * np.sin(np.pi * u) * (1 - v * .6) + v * .020, (v - .5) * .026]), 7, 3, 'mt#eef0b4', lm=0, two=True), 1.88 + .050 * math.cos(a), y + .020 + .012 * (n % 2), 6.10 + .050 * math.sin(a), ry=a * 57)
        put(k, lambda: (plate(k, .10, 'dfe6ee'), k.ball(-.044, .046, .012, .044, 'mt#c9582c', 18, 12, sy=.92), k.ball(.042, .034, -.010, .040, 'mt#b23f2c', 16, 10, sy=.72), k.cyl((.042, .055, -.010), (.042, .058, -.010), .034, 'mt#f1dfae', n=18)), 1.72, y, 5.89, ry=30)
        [put(k, glass, x, y, z) for x, z in ((2.50, 6.29), (2.39, 5.96), (1.69, 6.49), (1.62, 6.51), (1.44, 6.32))]; put(k, lambda: k.box(-.10, 0, -.065, .10, .014, .065, 'pl#d8407c', r=.006, lm=0), 2.41, y, 6.17, ry=62); put(k, lambda: (k.box(-.105, 0, -.07, .105, .062, .07, 'cup', r=.012, lm=0), k.box(-.095, .060, -.06, .095, .066, .06, 'cup', r=.004, lm=0), [k.box(x, .004, -.03, x + .05, .018, .03, 'mt#e6b45a', r=.008, lm=0) for x in (-.07, .015)]), 2.31, y, 6.35, ry=58)
        jar_ = lambda: (k.cyl((0, 0, 0), (0, .022, 0), .029, 'pl#eceef0', n=18), k.cyl((0, .022, 0), (0, .046, 0), .0295, 'pl#23293a', n=18), k.cyl((0, .046, 0), (0, .058, 0), .029, 'pl#eceef0', n=18), k.cyl((0, .058, 0), (0, .066, 0), .036, 'pl#f4f4f2', n=18)); [put(k, jar_, x, y, z) for x, z in ((2.53, 6.40), (1.64, 6.41))]; put(k, lambda: k.box(-.065, 0, -.06, .065, .008, .06, 'cl#f0f0ee', r=.003, lm=0), 1.62, y, 6.28, ry=20); [put(k, lambda: k.lathe([(.036, 0), (.038, .008), (.038, .17), (.030, .172), (1e-4, .172)], 'gl#0f1012', 18), x, y, z) for x, z in ((1.49, 5.95), (1.45, 5.88))]
        with k.at(1.585, y, 6.01, ry=-52): [k.box(-.075, 0, z, .075, .012, z + .012, 'pl#f1f0ec', r=.003, lm=0) for z in (-.03, .018)]; [k.tube([(.018 * math.cos(b) * q + x, .012 + .036 + .034 * math.sin(b) * q + h_, z) for b in np.linspace(0, 6.283, 13)], .0028, 'pl#f1f0ec', n=4, caps=False) for z in (-.024, .024) for x in (-.050, 0, .050) for h_ in (0, .066) for q in (1., .55)]; k.box(-.065, .012, -.016, .065, .125, .016, 'pa#f7f6f2', lm=0)
        q_.__exit__(None, None, None)
        with k.at(2.065, 0, 5.69, ry=-20):                                                # a small carton with its flaps open
            c_ = 'pa#c39f70'; a, b, h_ = .105, .070, .135; [k.box(*q, c_, lm=0) for q in ((-a, 0, -b, a, .006, b), (-a, 0, -b, a, h_, -b + .004), (-a, 0, b - .004, a, h_, b), (-a, 0, -b, -a + .004, h_, b), (a - .004, 0, -b, a, h_, b))]; k.box(-a - .001, .004, -b - .001, a + .001, h_ - .004, b + .001, 'pa#efeae4', lm=0, skip='yY'); k.box(-a - .0015, .004, -b - .0015, a + .0015, .040, b + .0015, 'pa#5a4a9c', lm=0, skip='yY'); [k.quad(*q, c_, lm=0, two=True) for q in (((-a, h_, b), (a, h_, b), (a, h_ + .025, b + .055), (-a, h_ + .025, b + .055)), ((a, h_, -b), (-a, h_, -b), (-a, h_ + .040, -b - .045), (a, h_ + .040, -b - .045)), ((-a, h_, -b), (-a, h_, b), (-a - .06, h_ + .02, b), (-a - .06, h_ + .02, -b)), ((a, h_, b), (a, h_, -b), (a + .055, h_ + .035, -b), (a + .055, h_ + .035, b)))]
        with k.at(2.175, .097, 5.96, ry=-6):                                               # under it a tray of lidded cups, a tray of glasses with a jug, a ball
            k.box(-.16, 0, -.10, .16, .030, .10, 'pl#dfe1ea', r=.012, lm=0); [put(k, lambda: k.lathe([(.030, 0), (.034, .030), (.028, .052), (.010, .060), (.009, .070), (1e-4, .072)], 'gl#d6d4e8', 14), a, .026, b) for a in (-.04, .035, .11) for b in (-.045, .045)]; put(k, lambda: k.lathe([(.030, 0), (.034, .05), (.022, .085), (1e-4, .088)], 'gl#2f6a34', 12), -.12, .026, .03)
        with k.at(1.635, .097, 5.98, ry=2):
            k.box(-.19, 0, -.10, .19, .030, .10, 'pl#e4e4ea', r=.012, lm=0); [put(k, glass, a, .028, b, s=.85) for a in (-.14, -.05, .04) for b in (-.045, .045)]; k.box(.05, .028, -.07, .16, .045, .07, 'cl#eceaf0', r=.008, lm=0)
        with k.at(1.905, .097 + .052, 5.92, rx=90): k.cyl((0, -.06, 0), (0, .08, 0), .050, 'pl#d9d8e4', n=20); k.cyl((0, .08, 0), (0, .088, 0), .054, 'pl#eceaf2', n=20)
        k.ball(1.375, .097 + .046, 5.96, .046, 'mt#c2c03c', 16, 10)
        # the ledge behind the sofa: a dark blue vase, a green-blue lantern, a small gilt figure, a leafy plant; the box shelves: a gilt tree in a dark frame, a rabbit, a plant in a dark pot, under them a photograph in a pale frame
        put(k, lambda: k.lathe([(.022, 0), (.046, .010), (.052, .038), (.040, .072), (.015, .098), (.012, .142), (.018, .150), (.013, .148)], 'gl#14257e', 24), .83, .926, 8.18)
        put(k, lambda: (k.lathe([(.030, 0), (.034, .008), (.026, .014), (.036, .030), (.038, .075), (.026, .092), (.010, .100), (.012, .110), (1e-4, .114)], 'gl#1f7f8c', 6), k.tube([(-.030, .085, 0), (0, .140, 0), (.030, .085, 0)], .002, 'gl#1f7f8c', n=5)), .71, .926, 8.18); put(k, lambda: (k.lathe([(.016, 0), (.020, .006), (.012, .020), (.016, .036), (.010, .050), (1e-4, .054)], 'me#c79a3a', 12), k.ball(0, .060, 0, .010, 'me#c79a3a', 10, 7)), .575, .926, 8.18)
        leafy(k, .46, .926, 8.17, 40, .185, .24, ('4f8a3a', '6aa348', '3f7430'), rg); leafy(k, .45, 1.862, 8.15, 16, .075, .07, ('6a9a4a', '4f8a3a'), rg); put(k, lambda: k.lathe([(.030, 0), (.040, .05), (.043, .062), (.037, .060), (1e-4, .055)], 'gl#1d2024', 18), .45, 1.8625, 8.15, s=1.04)
        with k.at(.775, 1.864, 8.17, ry=180, rx=-9): w, h_ = .175, .215; k.box(-w, 0, -.014, w, h_, 0, 'pl#241610', r=.003, lm=0); [k.box(*q, 'pl#2c1b13', r=.003, lm=0) for q in ((-w, 0, 0, w, .026, .012), (-w, h_ - .026, 0, w, h_, .012), (-w, .026, 0, -w + .026, h_ - .026, .012), (w - .026, .026, 0, w, h_ - .026, .012))]; k.box(-w + .026, .026, 0, w - .026, h_ - .026, .002, 'me#8d6a24', lm=0); [k.box(x - .003, .03, .002, x + .003, .12, .0035, 'mt#3d2c10', lm=0) for x in (-.09, -.03, .035, .095)]; [put(k, lambda: k.ball(0, 0, 0, r_, 'me#b98e36', 8, 5), x, y1, .0025, s=(1, 1, .06)) for x, y1, r_ in ((-.09, .13, .036), (-.045, .145, .030), (-.01, .125, .034), (.04, .140, .038), (.085, .125, .032), (.115, .145, .024))]
        with k.at(1.07, 1.862, 8.12, ry=200): k.ball(0, .020, 0, .021, 'mt#d8c7a4', 12, 8, sy=.92); k.ball(0, .046, .010, .013, 'mt#d8c7a4', 10, 7); [k.ball(s_ * .006, .068, .006, .0055, 'mt#cdbb98', 8, 6, sy=2.4) for s_ in (-1, 1)]
        with k.at(.41, 1.452, 8.19, ry=180, rx=-8): k.box(-.105, 0, -.010, .105, .140, 0, 'pl#c9a878', r=.003, lm=0); k.box(-.088, .016, 0, .088, .124, .002, 'mt#7f98b4', lm=0); k.box(-.045, .016, .002, -.005, .078, .003, 'mt#dccdb8', lm=0); k.box(.008, .016, .002, .050, .084, .003, 'mt#5f7f98', lm=0)
    if ph == 'n19':
        [put(k, lambda: cube(k), x, 0, z, ry=r) for x, z, r in ((3.397, 6.885, 6), (3.557, 6.470, 2), (3.598, 6.100, 0))]; put(k, lambda: pstool(k, 'cfcac0'), 1.63, 0, 5.22, ry=12)
        with k.at(3.235, .926, 8.12, ry=183):                                             # a black quilted handbag on the ledge
            P = [(-.170, 0), (.170, 0), (.150, .195), (.135, .215), (-.135, .215), (-.150, .195)]; F, B_ = [[(x, y, z - s_ * y * .16) for x, y in P] for z, s_ in ((.062, 1), (-.062, -1))]; k.net(np.array([F + F[:1], B_ + B_[:1]]), 'mt#1a1a1d', lm=0, two=True); [k.net(np.array([[q[0], q[1]], [q[5], q[2]], [q[4], q[3]]]), 'mt#1a1a1d', lm=0, two=True) for q in (F, B_)]
            [k.tube([(a, .006, .0635), (b, .186, .0350)], .0011, 'pl#070708', n=4, caps=False) for a, b in [(q_, q_ - .150) for q_ in np.arange(.002, .165, .045)]]; [k.tube([(a, .006, .0635), (a + .150, .186, .0350)], .0011, 'pl#070708', n=4, caps=False) for a in np.arange(-.160, .002, .045)]; [k.tube([(-.10, .200, z), (-.085, .260, z * 1.4), (.0, .285, z * 1.5), (.085, .260, z * 1.4), (.10, .200, z)], .005, 'mt#1a1a1d', n=6) for z in (.030, -.030)]
        with k.at(3.515, .0, 7.735, ry=-38, rx=-7):                                       # a light blue rucksack against the sofa's arm
            k.box(-.145, 0, -.080, .145, .400, .070, 'cl#4b9fc0', r=.060, lm=0); k.box(-.115, .035, .055, .115, .215, .115, 'cl#5aabca', r=.035, lm=0); k.tube([(-.130, .04, .062), (-.135, .26, .066), (-.085, .372, .062), (0, .392, .060), (.085, .372, .062), (.135, .26, .066), (.130, .04, .062)], .0055, 'pl#8f9aa2', n=6); k.tube([(-.095, .200, .112), (0, .212, .116), (.095, .200, .112)], .004, 'pl#6d8894', n=5); k.tube([(-.035, .395, -.02), (-.030, .430, -.02), (.030, .430, -.02), (.035, .395, -.02)], .008, 'cl#3f8cab', n=6)
        put(k, lambda: heap(k, .36, .42, .10, 'cl#d98fb0', 91), 3.205, .540, 7.88); put(k, lambda: heap(k, .20, .16, .05, 'cl#7f8ca8', 92), 3.315, .540, 7.93)      # a pink jacket on the arm
def corner(k, ph):
    """by the front door and along the sofa's wall past the parents' door"""
    X, Z = D.HALL[2], D.HALL[3]; m = 'bookw'
    k.box(X - .012, 1.28, 6.58, X, 1.49, 6.88, 'pl#e8e8e2', r=.004, lm=0); k.box(X - .014, 1.335, 6.605, X - .011, 1.445, 6.855, 'gl#15171a', lm=0); k.box(X - .010, 1.295, 6.43, X, 1.365, 6.54, 'pl#efefea', r=.003, lm=0); k.box(X - .0115, 1.335, 6.505, X - .010, 1.347, 6.517, 'led', lm=0); k.box(X - .010, .28, 6.42, X, .35, 6.53, 'pl#efefea', r=.003, lm=0)       # the meter's box, a switch
    k.box(X - .06, 2.40, 5.05, X, 2.515, 5.20, 'pl#e4e2d8', r=.005, lm=0); k.box(X - .09, 2.33, 5.215, X, 2.52, 5.41, 'pl#d8d2bc', r=.008, lm=0); put(k, lambda: k.lathe([(.07, 0), (.072, .006), (.05, .01), (1e-4, .012)], 'pl#a8a08a', 20), X - .09, 2.425, 5.312, rz=90); k.box(X - .01, .30, 7.58, X, .37, 7.70, 'pl#efefea', r=.003, lm=0)
    if ph == 'trong': return
    if ph != 'n23' and ph != 'n19':
        for y, z0, z1 in ((1.775, 6.91, 7.91), (2.095, 7.28, 8.26)):
            k.box(X - .19, y, z0, X, y + .022, z1, m, r=.003, grain='z', lm=40); [k.box(X - .15, y - .045, z - .011, X, y, z + .011, m, r=.003, lm=0) for z in (z0 + .05, z1 - .05)]; [k.box(X - .022, y - .16, z - .011, X, y - .045, z + .011, m, r=.003, lm=0) for z in (z0 + .05, z1 - .05)]
        with k.at(X - .10, 2.117, 7.67, ry=-90): vase(k, .12, .035, '2f6f7a')                                                                       # small vases, a zebra, a pot; an owl from 2016
        with k.at(X - .10, 2.117, 7.97, ry=-90): vase(k, .17, .05, '1f3a6a')
        z_ = 7.42 if ph == 'n16' else 7.10; y_ = 2.117 if ph == 'n16' else 1.797
        with k.at(X - .15, y_, z_, s=1.12 if ph == 'n16' else 1.): k.sheet(lambda u, v: np.array([.035 * np.cos(-u * 6.283) * np.sin(math.pi * np.clip(v, .02, .98)) ** .5, .085 + .032 * np.sin(-u * 6.283) * np.sin(math.pi * np.clip(v, .02, .98)) ** .5, (v - .5) * .17]), 14, 10, 'mt#cfc9bb', lm=0); [k.cyl((sx * .018, 0, sz * .06), (sx * .02, .075, sz * .055), .006, 'mt#6a665e', n=6) for sx in (-1, 1) for sz in (-1, 1)]; k.tube([(0, .10, .07), (0, .14, .09), (0, .145, .115)], [.02, .016, .009], 'mt#cfc9bb', n=8)
        with k.at(X - .12, 1.797, 7.55): k.lathe([(.035, 0), (.055, .05), (.05, .055), (1e-4, .045)], 'gl#e8e2d4' if ph != 'n16' else 'mt#8a6a4a', 16); flowers(k, ['7a1f3a', '9a2f4a'] if ph != 'n16' else ['5a7a3a', '4a6a2f'], n=14, h=.09, sp=.07, y=.04, seed=8, r=.018)
        if ph == 'n16':
            with k.at(X - .15, 1.797, 7.10, ry=-90):                                    # an owl of yellow china, dark red its brows and wings
                k.lathe([(.048, 0), (.082, .035), (.098, .085), (.090, .130), (.062, .165), (.030, .178), (1e-4, .180)], 'gl#d6bd3c', 26)
                for s_ in (-1, 1): put(k, lambda: (k.cyl((0, 0, 0), (0, 0, .012), .032, 'gl#f1eee0', n=20), k.cyl((0, 0, .012), (0, 0, .016), .016, 'gl#141414', n=16)), s_ * .036, .128, .076); k.quad((s_ * .008, .150, .070), (s_ * .078, .152, .052), (s_ * .080, .206, .020), (s_ * .020, .172, .050), 'gl#5a1618', lm=0, two=True); k.sheet(lambda u, v, s_=s_: np.array([s_ * (.099 - .010 * v), .045 + .080 * u, -.055 + .085 * v * (1 - .4 * u)]), 5, 4, 'gl#7a2420', lm=0, two=True)
                k.quad((-.010, .108, .098), (.010, .108, .098), (.004, .092, .104), (-.004, .092, .104), 'gl#c8642a', lm=0, two=True)
            [k.tube([(X - .10, 1.772, z), (X - .10, 1.750, z), (X - .112, 1.740, z), (X - .124, 1.750, z)], .002, 'chrome', n=4) for z in np.linspace(7.02, 7.82, 7)]; k.box(X - .128, 1.610, 7.008, X - .112, 1.745, 7.034, 'pl#d9d9d4', r=.005, lm=0); k.box(X - .130, 1.490, 7.010, X - .110, 1.615, 7.032, 'pl#2b2b2d', r=.005, lm=0); put(k, lambda: k.lathe([(.024, 0), (.036, .012), (.016, .045), (.034, .078), (.030, .080), (1e-4, .06)], 'gl#4a2e22', 20), X - .12, 1.797, 7.79)      # hooks under the lower one, a brush on the first
    if ph in ('moi', 'he14'):
        k.box(X - .36, .04, 7.02, X - .02, .42, 7.72, m, r=.004, lm=40); [k.box(X - .378, .06 + i * .18, 7.04 + j * .335, X - .36, .225 + i * .18, 7.365 + j * .335, m, r=.004, lm=0) for i in range(2) for j in range(2)]; [k.ball(X - .385, .145 + i * .18, 7.20 + j * .335, .012, 'brass', 8, 6) for i in range(2) for j in range(2)]; k.solid((X - .38, 0, 7.0), (X, .42, 7.74))        # a chest with four small drawers
        with k.at(X - .2, .42, 7.25): k.sheet(lambda u, v: np.array([.13 * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .5 * (1 + .1 * np.sin(u * 31)), .20 * np.sin(v * 1.5) + .001, .17 * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .5]), 24, 8, 'cl#26262a', lm=0)
        with k.at(6.35, 0, Z - .19, ry=180): cooler(k)
    if ph == 'n16':                                                                  # the corner by the front door as the pictures of 25/9/2016 have it
        x0, x1 = 5.68, 7.07; z0 = Z - .405; y1 = 1.06; q = (x1 - x0) / 1.60                                  # the shoe cabinet: from the parents' door on two doors, two small drawers over a door, one broad door
        k.box(x0, .05, z0, x1, y1 - .025, Z, m, r=.004, grain='y', lm=50); k.box(x0 - .012, y1 - .025, z0 - .018, x1 + .012, y1, Z, m, r=.005, grain='x', lm=40); k.box(x0 + .02, 0, z0 + .03, x1 - .02, .05, Z, 'joind', lm=0)
        with k.at(x1, 0, z0, ry=180): kdoor(k, .010 * q, .575 * q, .07, 1.02, 0, 'solid', -1, m, low=.90); kdoor(k, .585 * q, .975 * q, .07, .655, 0, 'solid', 1, m, low=.54); [kdoor(k, .585 * q, .975 * q, y, y + .176, 0, 'solid', 0, m) for y in (.663, .843)]; kdoor(k, .985 * q, 1.285 * q, .07, 1.02, 0, 'solid', 1, m, low=.90); kdoor(k, 1.290 * q, 1.590 * q, .07, 1.02, 0, 'solid', -1, m, low=.90)
        k.solid((x0, 0, z0), (x1, y1, Z))
        with k.at(6.27, y1, Z - .21):                                                 # sprays of eucalyptus in a glass
            k.lathe([(.052, 0), (.046, .012), (.052, .10), (.040, .19), (.058, .27), (.055, .27), (.037, .19), (1e-4, .02)], 'cup', 22); flowers(k, ['5d7a5e', '4c6a50', '6d8a6c'], n=62, h=.62, sp=.42, y=.17, seed=11, r=.026, leaf='4f6a52', leaves=2.6)
        with k.at(5.78, y1, Z - .22, ry=30): helmet(k, '2f8fd4', .95)
        with k.at(6.86, y1, Z - .20, ry=6): k.box(-.14, 0, -.10, .10, .075, .08, 'pl#e6e6e0', r=.008, lm=0); put(k, lambda: heap(k, .34, .22, .13, 'cl#a9a6a0', 71), .02, .03, .02); k.box(-.22, 0, -.13, -.10, .05, -.02, 'pl#2f6fb0', r=.006, lm=0)
        put(k, lambda: bottle(k, .30, .042, 'd9701c', 'e08a2c', mat='cup'), 5.62, 0, 7.83); put(k, lambda: bottle(k, .28, .038, 'a3201c', 'c8322c', mat='cup'), 5.73, 0, 7.835)
        # a low chest, a drawer over a door; on it a white can of twenty litres and a flat white box, a pane of glass behind; a folding cart against the wall
        k.box(6.62, .02, 6.98, 7.05, .335, 7.505, m, r=.004, lm=40); k.box(6.605, .335, 6.965, 7.06, .350, 7.52, m, r=.004, grain='z', lm=30)
        with k.at(6.62, 0, 7.24, ry=-90): kdoor(k, -.255, .255, .235, .330, 0, 'flat', 0, m); kdoor(k, -.255, .255, .030, .230, 0, 'solid', None, m)
        k.solid((6.60, 0, 6.97), (7.06, .35, 7.52))
        with k.at(6.78, .350, 7.085, ry=-90): k.box(-.135, 0, -.11, .135, .345, .11, 'pl#e4e8e6', r=.032, lm=30); k.box(-.045, .345, -.03, -.005, .368, .03, 'pl#f2f4f2', r=.01, lm=0); k.tube([(.02, .340, 0), (.03, .380, 0), (.09, .380, 0), (.10, .340, 0)], .011, 'pl#e4e8e6', n=8)
        k.box(6.64, .350, 7.265, 6.94, .395, 7.495, 'pl#d9dfe2', r=.010, lm=0); k.box(6.98, .350, 7.27, 6.986, .520, 7.49, 'greenedge', lm=0)
        with k.at(X - .14, 0, 7.76, ry=-90, s=.80):
            for s in (-1, 1): k.tube([(s * .155, .10, .05), (s * .150, .55, -.02), (s * .125, .93, -.10)], .009, 'chrome', n=8); k.cyl((s * .185 - .018, .075, .06), (s * .185 + .018, .075, .06), .075, 'pl#1a1a1c', n=20)
            k.tube([(-.125, .93, -.10), (-.10, 1.0, -.115), (.10, 1.0, -.115), (.125, .93, -.10)], .015, 'pl#17171a', n=8); [k.cyl((-.15, y, z), (.15, y, z), .006, 'chrome', n=6) for y, z in ((.32, .015), (.58, -.025), (.80, -.075))]; k.box(-.17, .02, .05, .17, .035, .30, 'steel', r=.004, lm=0); [k.tube([(a, .80, -.07), (a + .03, .60, .0), (a - .01, .45, .02), (a + .02, .34, .03)], .005, 'pl#141416', n=5) for a in (-.06, .05)]
        put(k, lambda: heap(k, .30, .26, .24, 'pl#2a62b4', 81), 6.98, 0, 7.80); put(k, lambda: heap(k, .24, .20, .14, 'pl#dfe3e6', 82), 7.05, 0, 7.60)      # carrier bags on the floor
        put(k, lambda: k.sheet(lambda u, v: np.array([np.interp(v, [0, .10, .45, .75, .88, 1], [.02, .125, .130, .070, .035, .060]) * np.cos(-u * 6.283) * (1 + .09 * np.sin(u * 31 + v * 5)), .004 + .34 * v, np.interp(v, [0, .10, .45, .75, .88, 1], [.02, .105, .110, .055, .025, .040]) * np.sin(-u * 6.283) * (1 + .09 * np.sin(u * 25 + 1 - v * 4))]), 34, 14, 'pl#5fae7a', lm=0, two=True), 5.72, 0, 5.03)      # a green carrier bag by the pillar
        # the low white stools of plastic: one by the sofa, one at the kitchen's edge, one with a bowl on it before the bench, a blue one behind that
        with k.at(5.90, 0, 7.62, ry=-10): pstool(k, 'e9e8e0', .31)
        with k.at(5.605, 0, 2.70, ry=50): pstool(k, 'e6e6dc', .31)
        with k.at(3.655, 0, 3.875, ry=-62): pstool(k, 'e6e6dc', .31); put(k, lambda: (bowl(k, .056, .055), k.disc(.047, .040, 'gl#8a6a4a', 18), [k.cyl((-.09, .060 + .004 * j, -.012 + .014 * j), (.13, .066 + .004 * j, .016 + .010 * j), .0028, 'pa#6a4426', n=5) for j in range(2)]), .0, .31, .0)
        with k.at(4.12, 0, 3.22, ry=-30): pstool(k, 'e6e6dc', .31)
        with k.at(3.02, 0, 3.72, ry=14): pstool(k, '2a5ec0', .31)
        # a green mat of cloth before the kitchen's stone, a grey-blue rag on it
        k.sheet(lambda u, v: np.array([4.735 + .36 * v - .035 * u, .006 + .004 * np.sin(u * 9 + v * 4) ** 2, 3.10 + .70 * u - .10 * v]), 12, 6, 'cl#8fae8a', lm=40); put(k, lambda: heap(k, .46, .24, .022, 'cl#8d9ab4', 83), 6.13, 0, 3.02, ry=78)
    if ph in ('he14', 'n16', 'moi'):
        if ph == 'n16':
            with k.at(4.885, 1.235, Z - .004, ry=180): [k.box(-.150, y, 0, .150, y_, .004, 'pa#' + c, lm=0) for y, y_, c in ((.66, .69, 'a3271f'), (.50, .66, '59645a'), (.455, .50, 'b8301f'), (.20, .455, '2c2a2e'), (.165, .20, 'b8301f'), (0, .165, 'dcdcd6'))]; k.box(-.15, .055, .004, -.05, .145, .005, 'pa#5a6a78', lm=0); [k.box(-.03, .04 + i * .022, .004, .14, .046 + i * .022, .005, 'pa#8a8a88', lm=0) for i in range(5)]; k.box(-.10, .27, .004, .10, .40, .005, 'pa#6a6a72', lm=0); k.box(-.12, .53, .004, .06, .63, .005, 'pa#87938a', lm=0); k.tube([(-.07, .69, .002), (0, .80, .002), (.07, .69, .002)], .002, 'mt#b8301f', n=4)
        else: w, h = .36, .70; x = 4.86; k.quad((x + w / 2, 1.24, Z - .004), (x - w / 2, 1.24, Z - .004), (x - w / 2, 1.24 + h, Z - .004), (x + w / 2, 1.24 + h, Z - .004), 'calend', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.tube([(x - .08, 1.94, Z - .006), (x, 2.02, Z - .008), (x + .08, 1.94, Z - .006)], .002, 'mt#c83a2a', n=4)
    if ph != 'n23':                                                                  # shoes on the black stone, a mat
        if ph == 'he14':                                                              # (each where the picture of 4/7/2014 has it)
            for x, z, r, c in ((5.99, 5.19, 35, '1c1d1f'), (6.05, 5.29, 40, '1c1d1f'), (6.10, 5.50, -24, '30503f'), (6.19, 5.71, -20, '30503f'), (6.24, 5.49, -8, '8d8266'), (6.36, 5.72, -50, '8d8266'), (6.14, 6.01, 88, 'b5aa90'), (6.22, 6.15, 12, '17181a'), (6.24, 6.27, 30, '17181a'), (6.46, 4.98, 60, '5a4030'), (6.98, 6.66, 10, '6d6a60')):
                with k.at(x, .003, z, ry=r): sandal(k, c)
            with k.at(6.62, .003, 5.03, ry=70, rx=-38): sandal(k, 'cfc9cc'); k.box(-.040, .018, -.115, .040, .075, -.02, 'cl#7d5f74', r=.018, lm=0)
        for i, (x, z, r) in enumerate(() if ph == 'he14' else ((6.42, 5.36, 80), (6.70, 5.30, 95), (6.36, 5.56, 70), (6.62, 5.66, 100), (6.34, 5.80, 82), (6.60, 5.98, 92), (6.32, 6.08, 60), (6.55, 6.27, 88)) if ph == 'n16' else ((7.0, 5.15, 80), (6.98, 5.38, 95), (6.75, 5.55, 70), (7.02, 6.02, 100), (6.98, 6.22, 85), (6.7, 6.28, 40))):
            c = ('2a2a2c', '5a3a26', '1c1c20', '3a4a5a', '6a4a3a', '222226', '7a6a50', '4a5a3a')[i]
            for s in (-1, 1):
                with k.at(x, .003, z + s * .055, ry=r + s * 4): sandal(k, c)
        k.box(*{'he14': (5.51, .003, 5.14, 5.89, .022, 5.72), 'n16': (5.78, .003, 5.60, 6.18, .012, 6.20)}.get(ph, (6.30, .003, 5.55, 6.62, .012, 6.18)), 'cl#86607a' if ph != 'n16' else 'cl#4a4c78', r=.003, lm=0)
    if ph == 'n16':
        with k.at(3.22, 0, 3.30, ry=18): armchair(k)
        meal(k)
def sandal(k, c, s=1):
    P = [(.045 * math.cos(a) * (1.0 if math.sin(a) > 0 else .8), .125 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18)[:-1]]; k.extrude([(x, z) for x, z in P], 0, .018, 'mt#' + c, lm=0); k.sheet(lambda u, v: np.array([(u - .5) * .09, .018 + .045 * np.sin(math.pi * u), .02 + .07 * v]), 8, 4, 'mt#' + c, lm=0, two=True)
def armchair(k):
    """the pale tub armchair on splayed legs (25/9/2016)"""
    m = 'cl#b9b2a4'; puff(k, -.30, .26, -.26, .30, .44, .32, m, .05, .02); n = 26; t = np.linspace(-1, 1, n)
    def S(u, v): a = (u * 2 - 1) * 2.05; r = .39 - .02 * v; h = .40 + (.44 - .20 * np.abs(u * 2 - 1) ** 2.4) * v; return np.array([r * np.sin(a) * (1.0 + .06 * v), h, -r * np.cos(a) * .92 - .02 * v + .02])
    k.sheet(S, 30, 8, m, lm=40, two=True); k.sheet(lambda u, v: S(u, v) * np.array([.80, 1, .80])[:, None, None] + np.array([0, 0, 0])[:, None, None], 30, 8, m, lm=40, two=True); u = np.linspace(0, 1, 31); top = [S(q, 1.) for q in u]; k.tube([(p[0] * .9, p[1], p[2] * .9) for p in top], .042, m, n=10); k.box(-.29, .20, -.27, .29, .28, .30, m, r=.03, lm=30)
    for sx in (-1, 1):
        for sz in (-1, 1): k.cyl((sx * .22, .22, sz * .20), (sx * .30, 0, sz * .28), .020, 'pl#1c1614', r1=.012, n=10)
    a = np.sin(np.linspace(-1, 1, 19) * np.pi / 2); a, b = np.meshgrid(a, a); uv = np.stack([(1 + a) / 2, (1 - b) / 2], 2); put(k, lambda: cushion(k, .40, .40, .13, 'cushleaf', seed=3, uv=uv), .02, .60, -.10, rx=68, rz=4); put(k, lambda: cushion(k, .41, .40, .12, 'cushleaf', seed=4, uv=uv), -.02, .465, .08, rx=8, ry=-9)
    k.solid((-.26, 0, -.26), (.26, .8, .26))                                  # (round: its corners do not stand in the way of the door)
def blinds(k, ph):
    """the striped cloth: a scalloped head and the blind drawn up behind it (from 11/2013)"""
    if ph == 'trong': return oldcurtains(k)
    for g, n in ((D.GD, 'dining'), (D.GL, 'living')):
        z0, z1 = g[0] - .02, g[1] + (.02 if n == 'dining' else .01); L = z1 - z0; top = g[3] - .020; c0, unit, u0 = HALL[n]; to = glass(z1); pelmet(k, to, L, top, c0, unit, u0)
        if ph == 'n23': continue
        for i, (a, b) in enumerate(BAYS[n]):                                         # (the one by the sofa's end was let down on 25/9/2016)
            if ph == 'n16' and n == 'living' and i == 0: letdown(k, glass(b), b - a, top - .03, .30, u0=(b - 8.07) % .262 - .262); continue
            drawnup(k, glass(b), b - a, top, (.288, .252, .250, .262 if ph != 'n16' else .285)[i], u0 - (z1 - b)); z = a + .045; k.tube([(.036, top - .27, z), (.036, .55, z), (.044, .44, z + .006), (.036, .55, z + .013), (.036, top - .27, z + .013)], .0015, 'pl#e8e6dc', n=4)
        if ph == 'he14' and n == 'living': letdown(k, glass(7.45), 7.45 - 5.03, top - .06, .100, u0=7.45 - 7.28, mat='nightcloth', d=.034, lm=60, rod='cl#cfc8b8')      # of an evening the living room's was down, but for the leaf by the sofa (4/7/2014)
def oldcurtains(k):
    """the seller's: thin cream curtains with a grey head on rods, a net valance (20/8/2013)"""
    for g, at_ in ((D.GD, ((1.16, 2.02), (3.61, .52))), (D.GL, ((5.09, .46), (7.75, .62)))):
        z0, z1 = g[0], g[1]; y = 2.165; k.cyl((.10, y, z0 - .12), (.10, y, z1 + .12), .012, 'steel', n=10); [k.ball(.10, y, z, .025, 'steel', 12, 8) for z in (z0 - .13, z1 + .13)]
        k.sheet(lambda u, v: np.array([.07 + .012 * np.sin(u * 60), y - .02 - (.28 + .13 * np.abs(np.sin(u * 7 * math.pi)) ** .6) * (1 - v), z1 - (z1 - z0) * u]), 80, 4, 'oldcur', lm=40, two=True)
        for z, w in at_:
            n = 7 if w < 1 else 13; k0 = 6 if w < 1 else 12
            with k.at(.165, .02, z, ry=90): folds(k, w, 1.90, 'oldcur', n=n, d=.040, seed=int(z * 10), lm=50)
            with k.at(.165, 1.92, z, ry=90): folds(k, w, .27, 'oldtop', n=n, d=.040, seed=int(z * 10), lm=50, seg=4)
            for i in range(k0):
                with k.at(.10, y, z - w / 2 + (i + .5) * w / k0): k.tube([(.024 * math.cos(a), .024 * math.sin(a), 0) for a in np.linspace(0, 6.283, 13)[:-1]], .004, 'steel', n=5, closed=True)
def cooling(k, ph):
    with k.at(0, 2.20, 6.47, ry=90): aircon(k, .82)
    with k.at(0, 2.205 if ph == 'trong' else 2.185, 2.04 if ph == 'trong' else 1.93, ry=90): aircon(k, .82)
def ceilinglamps(k, ph):
    """what hangs in the recesses: the seller's glass chandelier, later flat lamps"""
    for r in (D.RD, D.RL) if ph in ('n19', 'n23') else (D.RD, D.RL, D.RF):
        x, z = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2 + (.135 if r is D.RF else 0)                # the one by the door is smaller, and hangs a little off the middle (4/7/2014, 25/9/2016)
        with k.at(x, D.H2, z, s=.65 if r is D.RF else 1.):
            if ph == 'trong' and r is not D.RF: k.lathe([(.30, -.02), (.30, 0)], 'brass', 30); [k.tube([(q * math.cos(a), -.02, q * math.sin(a)), (q * .96 * math.cos(a), -.10 - .05 * (1 - q / .3), q * .96 * math.sin(a))], .010, 'cup', n=5) for q in (.28, .20, .11) for a in np.linspace(0, 6.283, int(q * 90))[:-1]]; k.lamp('chand', 0, (0, -.08, 0), r=.05)
            else: k.lathe([(.225, -.022), (.21, -.060), (.15, -.092), (.07, -.106), (1e-4, -.109)][::-1], 'shadew', 36); k.lathe([(.225, -.024), (.262, -.030), (.275, -.018), (.262, -.004), (.24, 0)], 'silver', 36); [k.tube([(q * math.cos(a), y, q * math.sin(a)) for q, y in ((.075, -.1085), (.15, -.0945), (.208, -.0625))], .0022, 'pl#b9b4aa', n=4, caps=False) for a in np.linspace(0, 2 * math.pi, 33)[:-1]]; k.cyl((0, -.106, 0), (0, -.122, 0), .014, 'silver', n=12); k.lamp('ceil' + r_name(r), 0, (0, -.05, 0), r=.05)
def clock_(k, ph):
    """the clock between the two bedroom doors"""
    with k.at(3.53, 2.30, .0): wallclock(k, .085, 'face1', 'joind')
def pictures(k, ph):
    Z = D.HALL[3] - .03
    if ph == 'n16': put(k, lambda: frame(k, 1.02, .82, 'lotuspic', 'darkw', .07, .04), 2.40, 1.68, Z, ry=180)
    if ph in ('n19', 'n23'):
        with k.at(2.105, 1.655, Z, ry=180):                                           # the landscape over the sofa: a broad stepped frame, a gilt lip inside it
            w, q = .698, .371; k.quad((-w, -q, .016), (w, -q, .016), (w, q, .016), (-w, q, .016), 'lakepic', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60)
            for i0, i1, z0, z1, m_ in ((0, .014, .010, .024, 'brass'), (.014, .040, .010, .034, 'framew'), (.040, .078, .006, .052, 'framew'), (.078, .110, .0, .038, 'framew')):
                a, b, c, d = w + i0, q + i0, w + i1, q + i1; [k.box(*v, m_, r=.004, lm=0, grain=g_) for v, g_ in (((-c, b, z0, c, d, z1), 'x'), ((-c, -d, z0, c, -b, z1), 'x'), ((-c, -b, z0, -a, b, z1), 'y'), ((a, -b, z0, c, b, z1), 'y'))]
        put(k, lambda: longclock(k), 3.505, 2.19, Z - .131, ry=180)
    if ph in ('moi', 'he14'): k.tube([(2.02, 2.24, Z), (2.03, 2.10, Z - .02), (2.00, 2.0, Z - .02), (2.05, 1.93, Z - .03), (1.98, 1.95, Z - .02), (2.04, 1.88, Z - .03)], .002, 'mt#a84a3a', n=4)      # the bare wires of a lamp that was never hung
from house import pendulum, hands
def longclock(k):
    """the clock on the post: a round face in a dark ring, under it a narrow case that runs to a point, its small pane before a silver pendulum (13/3/2019, 12/2/2023)"""
    W_ = 'lacqw'; t = np.linspace(0, 2 * math.pi, 41)[:-1]
    put(k, lambda: k.lathe([(1e-4, .012), (.112, .012), (.114, .034), (.120, .042), (.132, .040), (.143, .030), (.147, .012), (.145, 0)], W_, 48), 0, 0, 0, rx=90); k.add(np.r_[[[0, 0, .0125]], np.c_[.113 * np.cos(t), .113 * np.sin(t), np.full(40, .0125)]], np.tile([0, 0, 1.], (41, 1)), np.r_[[[.5, .5]], np.c_[.5 + .5 * np.cos(t), .5 + .5 * np.sin(t)]], [[0, i + 1, (i + 1) % 40 + 1] for i in range(40)], 'face2', lm=0)
    with k.at(0, 0, .015): hands(k, .058, .088)
    o = [(.066, -.128), (.094, -.165), (.097, -.200), (.084, -.236), (.074, -.300), (.050, -.352), (.018, -.374), (0, -.376)]; o = o + [(-x, y) for x, y in o[-2::-1]]; pane = [(.024 * math.cos(a), -.196 + .024 * math.sin(a)) for a in np.linspace(0, math.pi, 9)] + [(.024 * math.cos(a), -.318 + .024 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 9)]
    sawn(k, [o, pane], .0, .034, W_, lm=0); k.quad((-.026, -.344, .008), (.026, -.344, .008), (.026, -.170, .008), (-.026, -.170, .008), 'mt#5b5a60', lm=0); 
    with k.moving('pendulum', 0, -.160, .013, swing='z', kind='pendulum'):
        k.box(-.0025, -.30, .012, .0025, -.160, .0145, 'silver', lm=0)
        with k.at(0, -.302, .012, rx=90): k.lathe([(1e-4, .006), (.014, .005), (.018, 0)], 'silver', 20)
    [k.box(s * .100 - .030, -.196, .010, s * .100 + .030, -.190, .016, W_, lm=0) for s in (-1, 1)]
def meal(k):
    """25/9/2016: the family's meal on a leaf-printed cloth laid on the floor before the sofa; each dish where the picture has it"""
    H = .012; rng = np.random.default_rng(16); C = np.array([[1.95, 5.215], [5.33, 5.315], [5.30, 6.550], [1.97, 6.445]])
    def cloth(u, v): p = [(C[0][i] * (1 - u) + C[1][i] * u) * (v) + (C[3][i] * (1 - u) + C[2][i] * u) * (1 - v) for i in (0, 1)]; return np.array([p[0], .006 + .007 * np.sin(u * 23) * np.sin(v * 9 + u * 6) ** 2 + .003, p[1]])
    k.sheet(cloth, 60, 24, 'leafcloth', lm=50); at = lambda f, x, z, r=0: put(k, f, x, H, z, ry=r)
    greens = lambda n, R_, c, y=.03, e=1.: [k.sheet(lambda u, v, a=a, q=q: np.array([math.cos(a) * (q * e + (u - .5) * .06) - math.sin(a) * (v - .5) * .07, y + .05 * (1 - q / R_) + .02 * np.sin(u * 9 + a) * np.sin(v * 7), math.sin(a) * (q + (u - .5) * .06) + math.cos(a) * (v - .5) * .07]), 4, 4, 'blade#' + c[i % len(c)], lm=0) for i, (a, q) in enumerate(zip(np.arange(n) * 2.4, R_ * np.sqrt((np.arange(n) + .5) / n)))]
    lumps = lambda n, R_, r_, c, h=.03: [k.ball(R_ * math.sqrt((i + .5) / n) * math.cos(i * 2.4), h + r_ * .5 * (1 - i / n), R_ * math.sqrt((i + .5) / n) * math.sin(i * 2.4), r_ * rng.uniform(.8, 1.2), 'mt#' + c[i % len(c)], 8, 5) for i in range(n)]
    sticks = lambda n, R_, c: [k.cyl((R_ * math.cos(i * 2.4) * .55 - .030 * math.cos(b_), .024 + .006 * (i % 3), R_ * math.sin(i * 2.4) * .55 - .030 * math.sin(b_)), (R_ * math.cos(i * 2.4) * .55 + .030 * math.cos(b_), .027 + .006 * (i % 3), R_ * math.sin(i * 2.4) * .55 + .030 * math.sin(b_)), .0055, 'mt#' + c[i % len(c)], n=5) for i, b_ in enumerate(rng.uniform(-.5, .5, n) + np.arange(n) % 3 * 1.1)]
    G, D_ = ('7cb84e', '98cc60', '66a446'), ('3a4a2a', '4a3a34', '2f4a26')
    # greens: a heap of lettuce straight on the cloth, a green tray of it, plates of herbs
    at(lambda: greens(44, .15, ('c6e67e', 'dcf29c', 'a8d462')), 4.65, 5.88); at(lambda: (basin(k, .33, .24, .055, '7fae2a'), greens(40, .13, ('cdea88', 'b8de6c', 'e2f4ac'), .05)), 2.83, 5.83, 6)
    for x, z, n, c in ((4.53, 5.63, 14, G), (4.52, 6.12, 24, D_), (4.05, 5.88, 16, D_), (3.39, 6.07, 18, D_), (3.18, 5.68, 28, ('4f8a34', '5f3f4a', '3f7a2e'))): at(lambda: (plate(k, .105, 'eef0ee'), greens(n, .080, c, .02)), x, z)
    at(lambda: sticks(8, .06, ('e2c34a', 'e87a3a')), 4.50, 5.66); [at(lambda: (plate(k, .108, 'f0f0ec'), sticks(24, .075, ('e2cf7a', 'e87a3a', '9ab86a', 'e6d28a'))), x, z, r) for x, z, r in ((4.11, 5.65, 0), (3.01, 5.53, 30))]
    # meats and fritters, noodles, a long dish of bread
    for x, z, c, n, r_ in ((4.34, 5.74, ('4a2618', '6a3a20', '3a1c12'), 20, .018), (4.32, 5.97, ('c8963a', 'd8a848', 'b8802c'), 14, .021), (3.99, 6.09, ('e0b02a', 'e8c03a'), 14, .021), (4.06, 6.29, ('7a4a34', '8f5c42', '6a3c2a'), 18, .017), (3.47, 5.84, ('b0522a', 'c4662e', '96401f'), 16, .019), (3.19, 5.98, ('8a5a40', '9f6c4e', '744530'), 20, .018), (3.03, 5.83, ('b86a2a', '8a4a20'), 12, .020)): at(lambda: (plate(k, .108, 'eef0ec'), lumps(n, .078, r_, c, .022)), x, z)
    for x, z in ((4.26, 6.22), (2.74, 5.61)): at(lambda: (plate(k, .108, 'eef0ec'), [k.sheet(lambda u, v, q=q: np.array([.074 * (1 - .25 * q) * np.cos(-u * 6.283) * np.cos(v * 1.45) ** .6 * (1 + .10 * np.sin(u * 31 + q)), .018 + .030 * np.sin(v * 1.5) + .012 * q, .074 * (1 - .25 * q) * np.sin(-u * 6.283) * np.cos(v * 1.45) ** .6 * (1 + .10 * np.sin(u * 25))]), 22, 6, 'mt#eeece4', lm=0) for q in range(2)]), x, z)
    with k.at(3.745, H, 5.850, ry=4):                                                 # a white dish heaped with cut bread
        ring_(k, .178, .125, [(.72, 0), (.80, .004), (1., .030), (.975, .031), (.80, .010), (.001, .009)], 'gl#f1f0ec', 48, 5.); q_ = np.random.default_rng(23)
        for i in range(34):
            l = i // 13; a, b = q_.uniform(-.12, .12) * (1 - .26 * l), q_.uniform(-.075, .075) * (1 - .26 * l); L = q_.uniform(.034, .046); put(k, lambda: (k.ball(0, 0, 0, L, 'mt#' + ('c8863e', 'd39a52', 'b87433')[i % 3], 10, 7, sy=.62), k.ball(.012, .004, 0, L * .82, 'mt#ead2a0', 9, 6, sy=.60)), a, .030 + .026 * l + q_.uniform(0, .008), b, ry=q_.uniform(0, 360), rx=q_.uniform(-25, 25), rz=q_.uniform(-25, 25))
    # bowls, some with rice; a big one of sauce, one with a green pattern; the small dishes of dipping sauce
    for i, (x, z) in enumerate(((4.84, 5.55), (5.02, 6.01), (4.65, 5.49), (4.09, 5.42), (3.67, 5.52), (3.42, 5.46), (4.25, 6.42), (3.62, 6.40), (4.65, 6.42), (2.66, 5.44), (3.01, 6.31), (2.98, 5.34))): at(lambda: (bowl(k, .056, .055), lumps(5, .025, .016, ('f1efe6',), .036) if i % 3 else None), x, z)
    for x, z in ((4.24, 5.85), (4.17, 5.99), (4.20, 6.08), (3.95, 5.76), (3.71, 5.72), (3.81, 6.11), (3.34, 5.80), (3.33, 5.94), (3.21, 5.83)): at(lambda: (bowl(k, .038, .028), k.disc(.033, .022, 'gl#7a3a1c', 16)), x, z)
    at(lambda: (k.lathe([(.05, 0), (.080, .040), (.088, .070), (.084, .070), (.074, .040), (1e-4, .012)], 'gl#f0efe8', 28), k.disc(.076, .054, 'gl#c89a6a', 24)), 3.18, 6.20); at(lambda: (k.lathe([(.045, 0), (.062, .020), (.066, .062), (.062, .062), (.056, .020), (1e-4, .012)], 'gl#e9ece2', 26), k.lathe([(.0645, .022), (.0668, .052)], 'gl#7fa85a', 26), k.disc(.058, .048, 'gl#c8642c', 22)), 3.62, 6.09)
    at(lambda: (k.box(-.122, 0, -.066, .122, .078, .066, 'pa#eef0ec', r=.012, lm=0), [k.box(-.105 + i * .050, .0125 + j * .030, .0662, -.105 + i * .050 + .032, .0125 + j * .030 + .020, .0672, 'pa#8dbb45', lm=0) for i in range(4) for j in range(2)], [k.box(-.105 + i * .050, .0782, -.045 + j * .036, -.105 + i * .050 + .032, .0790, -.045 + j * .036 + .022, 'pa#8dbb45', lm=0) for i in range(4) for j in range(3) if j != 1], k.sheet(lambda u, v: np.array([(u - .5) * .10 * (1 - .4 * v), .078 + .055 * v + .010 * np.sin(u * 9), .012 * np.sin(u * 7 + v * 3)]), 8, 5, 'pa#f8f8f5', lm=0, two=True)), 3.87, 5.475, 23); at(lambda: (k.box(-.15, 0, -.055, .15, .035, .055, 'cup', r=.006, lm=0), k.box(-.05, .0352, -.03, .05, .0360, .03, 'pa#c8d2dc', lm=0)), 2.60, 5.93, -78)
    for x, z, n_ in ((3.265, 5.715, 4), (4.50, 5.760, 3), (3.775, 5.665, 3)): at(lambda: [put(k, lambda: bowl(k, .056, .055), 0, .017 * i, 0) for i in range(n_)], x, z)              # bowls still in their stacks, a bundle of chopsticks across one, a packet of rice paper
    q_ = np.random.default_rng(29); at(lambda: (bowl(k, .074, .066), [k.cyl((-.125 + a, .069 + h, z_), (.115 + a, .066 + h, z_ + d), .0024, 'mt#6a4029', n=5) for a, h, z_, d in zip(q_.uniform(-.02, .02, 17), q_.uniform(0, .014, 17), q_.uniform(-.026, .026, 17), q_.uniform(-.012, .012, 17))]), 4.735, 6.020, 38); at(lambda: (k.lathe([(.075, 0), (.112, .010), (.116, .016), (.110, .015), (1e-4, .008)], 'gl#eef0ec', 28), k.box(-.105, .014, -.085, .105, .034, .085, 'pl#f4f4f1', r=.010, lm=0), k.box(-.045, .0342, -.030, .045, .0350, .030, 'pa#b9c4d8', lm=0)), 4.615, 5.555, 30)
    for x, z, r in ((2.86, 5.42, 18), (4.52, 6.46, 74), (4.03, 6.44, 20), (3.10, 6.42, 12)): at(lambda: [k.cyl((-.11, .004, s * .004), (.11, .005, s * .007), .0024, 'mt#5a3420', n=5) for s in (-1, 1)], x, z, r)
    at(lambda: (k.tube([(.03, .008, .006), (.075, .008, .026), (.105, .008, .020), (.08, .008, .004), (.03, .008, .002)], .005, 'pl#1c1c1e', n=6), k.tube([(.03, .008, -.006), (.075, .008, -.026), (.105, .008, -.020), (.08, .008, -.004), (.03, .008, -.002)], .005, 'pl#d8b81e', n=6), k.box(-.08, .006, -.007, .03, .009, .007, 'steelm', lm=0)), 3.91, 6.31, 30)

def lastday(k):
    """12/2/2023, the flat swept out, the furniture left where it stood (the two films of that afternoon)"""
    # blinds: at the living side two let down, one half up, a bare pane by the sofa; at the dining side three down, the last half up and askew
    t = D.GL[3] - .02; q = lambda a, b, f, *h, u=8.07: f(k, glass(b), b - a, t, *h, u0=(b - u) % .262 - .262); q(5.02, 5.93, letdown, .24, .26); q(5.95, 6.72, slack, .52, .42); q(6.74, 7.44, letdown, .50, .52); t = D.GD[3] - .02; q(2.98, 3.86, letdown, .74, .80, u=3.77); q(1.16, 2.95, letdown, .27, .25, u=3.77); q(.22, 1.12, slack, .34, .52, u=3.77)
    k.tube([(.476, 2.52, 4.63), (.479, 2.36, 4.61), (.481, 2.22, 4.52), (.480, 2.11, 4.38), (.479, 2.03, 4.24), (.478, 1.98, 4.12)], .0032, 'pl#1b1b1d', n=5)      # the television's cable, loose on the pier
    # the television and what lay round it: its ring, cables, a white box, a player and a tuner in the slot
    b = D.TV['base']; put(k, lambda: tv(k, False, 1.13, .655), 1.72, b, 4.24, ry=2); [k.tube([(1.28 + r * math.cos(a) * 1.35, b + .008 + .006 * (n % 2), 4.35 + r * .42 * math.sin(a)) for a in np.linspace(0, 6.283 * 1.15, 26)], .0045, 'pl#1b1b1d' if n else 'pl#e4e2da', n=6) for n, r in enumerate((.13, .16, .19))]; k.box(1.10, b, 4.30, 1.21, b + .028, 4.40, 'pl#e9e8e2', r=.004, lm=0); k.box(1.66, .355, 4.14, 2.06, .405, 4.38, 'pl#17181a', r=.003, lm=0); k.box(1.72, .405, 4.18, 1.98, .440, 4.36, 'pl#c9c8c2', r=.003, lm=0)
    with k.at(.70, .708, 4.40): k.lathe([(.034, 0), (.037, .008), (.037, .15), (.028, .19), (.012, .235), (.012, .285), (.015, .29), (.013, .30), (1e-4, .30)], 'gl#1f3a1c', 22); k.cyl((0, .235, 0), (0, .302, 0), .0145, 'mt#c8a03a', n=14); turnlabel(k, .0376, .035, .125, 'pa#d8a72e')
    with k.at(.80, .708, 4.24): vase(k, .16, .045, 'dfe4dc'); flowers(k, ['e6c230', 'f0d85a', 'd8ae22'], n=34, h=.34, sp=.17, y=.13, seed=12, r=.022, leaf='4f7a34')
    # plants on the shelves and the ledge
    put(k, lambda: (k.lathe([(.034, 0), (.040, .05), (.042, .068), (.038, .068), (1e-4, .055)], 'pl#5a5650', 18), flowers(k, ['b8607a', '6a8a3a', '8aa04a'], n=44, h=.12, sp=.10, y=.05, seed=14, r=.011, leaf='5f7f3a')), 3.22, 1.803, 8.17); put(k, lambda: (k.lathe([(.042, 0), (.056, .07), (.060, .105), (.055, .105), (1e-4, .09)], 'pl#eceae4', 10), flowers(k, ['b8202c', 'd02a38', '9a1828'], n=36, h=.13, sp=.12, y=.09, seed=15, r=.018, leaf='3f6a30')), 3.24, .926, 8.14); leafy(k, .34, .926, 8.15, 40, .15, .24, ('3f7a30', '5a9a3e', '2f6426'), np.random.default_rng(31)); put(k, lambda: k.lathe([(.05, 0), (.06, .04), (.062, .075), (.056, .075), (1e-4, .06)], 'pl#6a5a4a', 18), .34, .926, 8.15)
    # the chaise: a pink stool upside down, two sheets of paper
    with k.at(.42, .462, 7.02, ry=12): k.box(-.15, 0, -.12, .15, .02, .12, 'pl#d79aa4', r=.008, lm=0); [k.box(a * .13 - .022, .015, b * .10 - .018, a * .13 + .022, .21, b * .10 + .018, 'pl#d79aa4', r=.006, lm=0) for a in (-1, 1) for b in (-1, 1)]; [k.box(-.13, .05, b * .10 - .006, .13, .09, b * .10 + .006, 'pl#d79aa4', lm=0) for b in (-1, 1)]
    for x, z, r in ((.62, 6.60, 14), (.70, 6.68, -12)): put(k, lambda: k.box(-.105, 0, -.148, .105, .0015, .148, 'pa#f2f4f6', lm=0), x, .470 + r * .0001, z, ry=r)
    # the dining table: a pale plate on a dark board, a sheet of paper; a carton of a pump on the ledge behind the television's back
    H = .762; put(k, lambda: (k.sheet(lambda u, v: np.array([.176 * v * np.cos(-u * 6.2832) * (1 + .05 * np.sin(u * 19)), .011 - .003 * v ** 6, .138 * v * np.sin(-u * 6.2832) * (1 + .06 * np.sin(u * 25 + 1))]), 40, 3, 'gl#211a17', lm=0), put(k, lambda: k.lathe([(.060, 0), (.092, .006), (.112, .015), (.116, .017), (.112, .0185), (.090, .010), (1e-4, .007)], 'gl#cfc5a6', 40), -.012, .011, -.004)), 2.175, H, 2.575, ry=10); put(k, lambda: k.box(-.148, 0, -.105, .148, .0015, .105, 'pa#e4e2dc', lm=0), 1.765, H, 2.375, ry=16)
    with k.at(2.540, D.TV['base'], 3.875, ry=3): k.box(-.066, 0, -.050, .066, .365, .050, 'pa#a5142a', r=.003, lm=0); k.box(-.0665, .002, -.0505, -.036, .363, .0505, 'pa#e07a22', r=.002, lm=0); k.box(-.030, .285, -.0512, .052, .300, -.0505, 'pa#d9903a', lm=0); k.box(-.030, .232, -.0512, .056, .238, -.0505, 'pa#e8d8d4', lm=0); k.box(.020, .060, -.0512, .040, .180, -.0505, 'pa#e8d8d4', lm=0)
    with k.at(.55, .945, .13): k.lathe([(.034, 0), (.05, .02), (.052, .055), (.036, .085), (.030, .10), (.034, .108), (.028, .108), (1e-4, .09)], 'gl#4a3626', 18)
def turnlabel(k, r, y0, y1, mat, n=16, part=.62): a = np.linspace(-np.pi * part, np.pi * part, n) + np.pi / 2; [k.quad((r * math.cos(a[i + 1]), y0, r * math.sin(a[i + 1])), (r * math.cos(a[i]), y0, r * math.sin(a[i])), (r * math.cos(a[i]), y1, r * math.sin(a[i])), (r * math.cos(a[i + 1]), y1, r * math.sin(a[i + 1])), mat, lm=0) for i in range(n - 1)]
def heap(k, w, d, h, mat, seed=1):
    """a folded or thrown cloth, a bag"""
    r = R(seed); a, b, c = r.uniform(0, 6, 3); k.sheet(lambda u, v: np.array([(u - .5) * w * (1 + .06 * np.sin(v * 9 + a)), h * (1 - np.abs(2 * u - 1) ** 5) * (1 - np.abs(2 * v - 1) ** 5) * (.8 + .2 * np.sin(u * 11 + b) * np.sin(v * 9 + c)) + .002, (.5 - v) * d * (1 + .05 * np.sin(u * 11 + b))]), 18, 14, mat, lm=40)
def firstday(k):
    """20/8/2013: what they had brought along that day: water, a box fan, a cloth on the floor"""
    put(k, lambda: (k.lathe([(.062, 0), (.076, .012), (.078, .09), (.072, .10), (.078, .11), (.078, .20), (.060, .255), (.024, .285), (.022, .30)], 'cup', 24), k.cyl((0, .282, 0), (0, .318, 0), .026, 'pl#1d4fb4', n=16), k.lathe([(.0785, .115), (.0785, .175)], 'pa#dfe9f4', 24), k.lathe([(.079, .13), (.079, .15)], 'pa#c23a3a', 24)), 2.635, .626, 4.355)
    put(k, lambda: (k.lathe([(.024, 0), (.029, .008), (.030, .070), (.026, .078), (.030, .086), (.029, .110), (.012, .148), (.011, .160)], 'cup', 20), k.lathe([(.0302, .030), (.0302, .068)], 'pa#3a78c4', 20), k.cyl((0, .158, 0), (0, .178, 0), .013, 'pl#e2b81e', n=14)), 2.715, .626, 4.140)
    with k.at(1.615, 0, 3.86, ry=180, s=.80):                                          # the box fan by the slats, its face to the dining side
        k.box(-.17, .03, -.07, .17, .39, .07, 'pl#e4e2db', r=.05, lm=0); k.box(-.10, 0, -.09, .10, .04, .09, 'pl#8e9296', r=.012, lm=0); k.cyl((0, .19, .066), (0, .19, .074), .142, 'pl#17181a', n=36); [k.tube([(q * math.cos(a), .19 + q * math.sin(a), .078) for a in np.linspace(0, 2 * math.pi, 33)], .0022, 'pl#3a3d41', n=4, caps=False) for q in (.045, .075, .105, .135)]; [k.tube([(.03 * math.cos(a), .19 + .03 * math.sin(a), .079), (.136 * math.cos(a), .19 + .136 * math.sin(a), .079)], .0020, 'pl#3a3d41', n=4, caps=False) for a in np.arange(12) * math.pi / 6]; k.cyl((0, .19, .074), (0, .19, .084), .030, 'pl#c9a878', n=18)
        for a in np.arange(5) * 1.2566: d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); P = [d * .03 - e * .012, d * .125 - e * .030, d * .128 + e * .042, d * .03 + e * .016]; k.add([[q[0], .19 + q[1], .0748] for q in P], [[0, 0, 1.]] * 4, [[0, 0]] * 4, [[0, 1, 2], [0, 2, 3]], 'pl#2b2e33', lm=0)
        k.box(-.13, .335, .064, .13, .375, .074, 'pl#c9c6be', r=.003, lm=0); [k.cyl((x, .355, .072), (x, .355, .086), .012, 'pl#4a4c50', n=12) for x in (-.09, .09)]; k.box(-.045, .343, .073, .045, .367, .0755, 'pl#b8322c', lm=0); k.tube([(-.06, .39, 0), (-.05, .43, 0), (.05, .43, 0), (.06, .39, 0)], .008, 'pl#d6d4cc', n=6); k.solid((-.17, 0, -.09), (.17, .4, .09))
    k.tube([(1.50, .05, 3.90), (1.30, .008, 3.93), (1.00, .008, 3.90), (.80, .008, 3.98), (.58, .10, 4.02)], .0035, 'pl#e8e6e0', n=5)
    q = np.random.default_rng(3).uniform(0, 6, 4); k.sheet(lambda u, v: np.array([.38 + .20 * (u * 2 - 1) * (1 + .15 * np.sin(v * 9 + q[0])), .004 + .030 * np.maximum(0, np.sin(u * 8 + q[1]) * np.sin(v * 7 + q[2])) * np.sin(np.pi * u) * np.sin(np.pi * v), 2.66 - .20 * (v * 2 - 1) * (1 + .2 * np.sin(u * 7 + q[3]))]), 16, 12, 'cl#a9b6ae', lm=0, two=True); [put(k, lambda: sandal(k, '4d6a62'), x, .012, z, ry=r) for x, z, r in ((.42, 2.60, 62), (.40, 2.49, 70))]
def hall(k, ph):
    from nhsoft import seat
    blinds(k, ph); cooling(k, ph); ceilinglamps(k, ph); corner(k, ph); pictures(k, ph)
    if ph not in ('trong', 'n23'): clock_(k, ph)
    if ph == 'trong': firstday(k); return
    x0, zf, arm = {'moi': (.095, 7.045, (.025, 0)), 'he14': (.27, 7.035, (-.072, .070)), 'n16': (.060, 6.965, (-.060, 0)), 'n19': (.205, 7.100, (0, .100)), 'n23': (.075, 7.165, (0, 0))}.get(ph, (.27, 7.035, (0, 0)))      # it moved a little nearer to the wall and the window over the years
    seat(k, x0, x0 + 3.14, zf, zf - (.955 if ph != 'n19' else 1.0), zf + 1.095, ph, arm=arm)
    with k.at(x0 - .27, 0, zf - 7.035): cushions(k, ph)
    if ph in ('moi', 'he14', 'n16'): telly(k, ph); altar(k, ph)
    if ph in ('n19', 'n23'): from nhaltar import altarcorner; altarcorner(k, ph)
    if ph == 'n19': b = D.TV['base']; put(k, lambda: tv(k, True), 1.72, b, 4.24); [put(k, lambda: tower(k), x, b, 4.24) for x in (1.12, 2.52)]; k.box(1.66, .355, 4.12, 2.04, .41, 4.40, 'gloss', r=.003, lm=0)
    lowtable(k, *{'he14': (2.08, 6.36), 'moi': (2.094, 6.243), 'n16': (.86, 5.69), 'n23': (2.35, 6.45)}.get(ph, (1.965, 6.207)), ph); dining(k, ph); dressings(k, ph)
    if ph == 'n23': lastday(k)