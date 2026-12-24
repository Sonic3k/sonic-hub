import sys; sys.path[:0] = ["/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make", "/home/claude/nh/make"]
"""The parts such a street is made of: a front with its holes, windows, shutters, balconies, boards, tin roofs, tanks, wires, motorbikes, cars, washing.
A front is drawn standing at z = 0, x to the right, z out toward the reader (on(): a line on the ground given such axes)."""
import numpy as np, math, json; from kit import *; from things import beam
from things_out import moto, ell, wheel, loft, acbox, wire, pot, tankup, aerial; import plants as PL; from plants import cards, bush, tree, stem, blob
SG = json.load(open('/home/claude/nh/make/ngsign.json')); CL = ('#c0483c', '#e6e2d6', '#5a7fb0', '#d2a23c', '#7d9a78', '#a87a98', '#3f4a58', '#d98fa0', '#cfd8dc', '#8a3f4a')
R = lambda s: np.random.default_rng(abs(int(s)) + (7000 if s < 0 else 0))
def on(k, p, q, y=0.):
    """x from p to q (x, z), z out to its right hand"""
    p, q = np.array(p, float), np.array(q, float); d = (q - p) / np.linalg.norm(q - p); m = np.eye(4); m[:3, 0] = d[0], 0, d[1]; m[:3, 2] = -d[1], 0, d[0]; m[:3, 3] = p[0], y, p[1]; return k.at(m=m)
def put(k, f, *pos, **rot):
    with k.at(*pos, **rot): f()
def wall(k, x0, x1, y0, y1, mat, holes=(), z=0., lm=10): k.panel((x0, y0, z), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, mat, holes=[(a - x0, b - y0, c - x0, d - y0) for a, b, c, d in holes], lm=lm)
def poly(k, P, mat, y=None, up=True, lm=4):
    """a flat piece of ground or roof: any outline (x, z)"""
    import mapbox_earcut as E; P = np.array(P, float); T = E.triangulate_float64(P, np.array([len(P)], np.uint32)).reshape(-1, 3); X = np.stack([P[:, 0], np.full(len(P), y), P[:, 1]], 1); a, b, c = X[T[0]]; n = np.cross(b - a, c - a)[1]
    if (n > 0) != up: T = T[:, ::-1]
    k.add(X, np.tile([0, 1. if up else -1., 0], (len(P), 1)), P.copy(), T, mat, L=P.copy(), lm=lm)
def cell(i): x, y = i % 4, i // 4; e = .004; return [(x / 4 + e, 1 - (y + 1) / 4 + e), ((x + 1) / 4 - e, 1 - (y + 1) / 4 + e), ((x + 1) / 4 - e, 1 - y / 4 - e), (x / 4 + e, 1 - y / 4 - e)]
def picq(k, x0, y0, x1, y1, z, mat, uv, lm=0): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv=uv, lm=lm)
def sign(k, n, x0, y0, x1, y1, z, mat='signs', back='pl#8a8a86', th=.08, lm=14):
    """a board with its box behind it"""
    u0, v0, u1, v1 = SG[n]; picq(k, x0, y0, x1, y1, z + th, mat, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], lm); back and k.box(x0 - .015, y0 - .015, z, x1 + .015, y1 + .015, z + th - .004, back, lm=0, skip='z')
def win(k, x0, y0, x1, y1, i, deep=.13, sill='stucco#d9d5c9', hood=0., bars=None, lit=False, z=0., rev='stucco#cfcabd'):
    """a window in its hole: picture i of the sheet, the hole's sides, a sill, a little roof of concrete, bars"""
    picq(k, x0, y0, x1, y1, z - deep, 'winlit' if lit else 'wins', cell(i), 7 if x1 - x0 > .5 else 0)
    for q in (((x0, y0, z - deep), (x0, y0, z), (x0, y1, z), (x0, y1, z - deep))[::-1], ((x1, y0, z), (x1, y0, z - deep), (x1, y1, z - deep), (x1, y1, z))[::-1], ((x0, y1, z - deep), (x1, y1, z - deep), (x1, y1, z), (x0, y1, z))[::-1], ((x0, y0, z), (x1, y0, z), (x1, y0, z - deep), (x0, y0, z - deep))[::1]):
        a, b, c = (np.array(v, float) for v in q[:3]); n = np.cross(b - a, c - b); m = np.array([(x0 + x1) / 2, (y0 + y1) / 2, z - deep / 2]); q = q if n @ (m - a) > 0 else q[::-1]; k.quad(*q, rev, lm=0)
    if sill: k.box(x0 - .08, y0 - .07, z - .02, x1 + .08, y0, z + .07, sill, lm=0)
    if hood: k.box(x0 - .18, y1 + .10, z - .02, x1 + .18, y1 + .17, z + hood, 'concst', lm=6)
    if bars: grid(k, x0, y0, x1, y1, z + .05, bars, .13, .5)
def grid(k, x0, y0, x1, y1, z, c, dx=.13, dy=.45, t=.013):
    n = max(1, round((x1 - x0) / .5)); k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'rails#' + c.split('#')[1], uv=[(0, 0), (n, 0), (n, 1), (0, 1)], lm=0); [k.box(x0, y, z - t, x1, y + .02, z + t, c, lm=0) for y in np.linspace(y0, y1 - .02, max(2, int((y1 - y0) / dy) + 1))]
def balus(k, a, b, y, h=.8, mat='mt#c98f4e', step=.22, th=.15):
    """turned balusters under a rail, from a to b (x, z)"""
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); d = (b - a) / L; ry = -np.degrees(np.arctan2(d[2], d[0]))
    with k.at(*a, ry=ry):
        k.box(0, 0, -th / 2, L, .08, th / 2, mat, lm=0); k.box(-.03, h - .10, -th / 2 - .02, L + .03, h, th / 2 + .02, mat, lm=0); n = max(1, int(L / step))
        for i in range(n):
            with k.at((i + .5) * L / n, .08, 0): k.lathe([(.05, 0), (.03, .08), (.058, (h - .18) * .42), (.03, (h - .18) * .82), (.05, h - .18)], mat, 6)
def railing(k, a, b, y, h=.95, c='pl#3a3a3c', kind='bars'):
    """an iron railing: its frame of bars, what fills it a picture with the gaps cut out"""
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); d = (b - a) / L; ry = -np.degrees(np.arctan2(d[2], d[0]))
    with k.at(*a, ry=ry):
        [k.box(0, q, -.018, L, q + .035, .018, c, lm=0, skip='xX') for q in (.06, h - .035, *((h * .72,) if kind == 'x' else ()), *((h * .5,) if h > 2 else ()))]; [k.box(q, 0, -.018, q + .03, h, .018, c, lm=0, skip='yY') for q in (0, L - .03)]
        n = max(1, round(L / .5)); v = (0, h * .72 if kind == 'x' else h); m = ('railx' if kind == 'x' else 'rails') + '#' + c.split('#')[1]; j = max(1, int(L / 1.2))
        for i in range(j): x0, x1 = L * i / j, L * (i + 1) / j; k.quad((x0, .08, 0), (x1, .08, 0), (x1, v[1], 0), (x0, v[1], 0), m, uv=[(n * i / j, 0), (n * (i + 1) / j, 0), (n * (i + 1) / j, 1), (n * i / j, 1)], lm=0)
def awning(k, x0, x1, y0, z0, y1, z1, mat='tin#3f7a58', under='mt#5a554c', ribs=3, val=0):
    """a sheet of tin from (y0, z0) down to its edge (y1, z1)"""
    k.quad((x0, y1, z1), (x1, y1, z1), (x1, y0, z0), (x0, y0, z0), mat, lm=8); k.quad((x1, y1 - .02, z1), (x0, y1 - .02, z1), (x0, y0 - .02, z0), (x1, y0 - .02, z0), under, lm=0); [k.tube([(x, y0 - .05, z0), (x, y1 - .05, z1 - .04)], .014, under, n=4) for x in np.linspace(x0 + .06, x1 - .06, ribs)]; k.box(x0, y1 - .05, z1 - .02, x1, y1, z1, under, lm=0)
    if val: k.quad((x0, y1 - val, z1 + .005), (x1, y1 - val, z1 + .005), (x1, y1, z1 + .005), (x0, y1, z1 + .005), mat, lm=0, two=True)
def shutter(k, x0, x1, h, c='pl#8f969a', z=-.12):
    """a roller door let down, in its hole"""
    n = int(h / .16); [k.box(x0, .02 + i * h / n, z - .02, x1, .02 + (i + .84) * h / n, z + .012, c, lm=0, skip='zyxX') for i in range(n)]; k.quad((x0, 0, z - .012), (x1, 0, z - .012), (x1, h, z - .012), (x0, h, z - .012), 'pl#5f6568', lm=5); k.box((x0 + x1) / 2 - .12, .06, z + .012, (x0 + x1) / 2 + .12, .1, z + .03, 'me#c9ccd0', lm=0); [k.box(a, 0, z - .03, b, h, z + .05, 'pl#7d8488', lm=0) for a, b in ((x0 - .02, x0 + .04), (x1 - .04, x1 + .02))]
def lattice(k, x0, x1, h, c='pl#7f8c90', z=-.1):
    """a folding iron gate"""
    n = max(3, int((x1 - x0) / .16)); xs = np.linspace(x0, x1 - .014, n + 1); [k.box(x, .02, z - .010, x + .014, h, z + .010, c, lm=0) for x in xs]
    for y0 in np.arange(.12, h - .3, .72):
        for i in range(n): a, b = xs[i] + .007, xs[i + 1] + .007; k.tube([(a, y0, z), (b, y0 + .36, z)], .006, c, n=3, caps=False); k.tube([(b, y0, z), (a, y0 + .36, z)], .006, c, n=3, caps=False)
def room(k, x0, x1, h, depth, wall='stucco#d8d2c4', floor='paving#c8b8a4', goods=None, lamp=True, z=-.02):
    """what one sees through an open front; goods: which picture of shelves its walls wear"""
    b = lambda q: [((q % 2) * .5 + .002, .5 - (q // 2) * .5 + .002), ((q % 2) * .5 + .498, .5 - (q // 2) * .5 + .002), ((q % 2) * .5 + .498, .998 - (q // 2) * .5), ((q % 2) * .5 + .002, .998 - (q // 2) * .5)]
    d = -depth; k.quad((x0, 0, d), (x1, 0, d), (x1, h, d), (x0, h, d), wall, lm=7); k.quad((x0, 0, z), (x0, 0, d), (x0, h, d), (x0, h, z), wall, lm=7); k.quad((x1, 0, d), (x1, 0, z), (x1, h, z), (x1, h, d), wall, lm=7); k.quad((x0, 0.01, z), (x1, 0.01, z), (x1, 0.01, d), (x0, 0.01, d), floor, lm=7); k.quad((x0, h, d), (x1, h, d), (x1, h, z), (x0, h, z), 'stucco#d9d6cc', lm=6)
    if goods is not None: H = min(2.2, h - .3); k.quad((x0 + .1, .25, d + .05), (x1 - .1, .25, d + .05), (x1 - .1, .25 + H, d + .05), (x0 + .1, .25 + H, d + .05), 'goods', uv=b(goods), lm=9); k.quad((x0 + .04, .25, z - .2), (x0 + .04, .25, d + .1), (x0 + .04, .25 + H, d + .1), (x0 + .04, .25 + H, z - .2), 'goods', uv=b(goods), lm=9); k.quad((x1 - .04, .25, d + .1), (x1 - .04, .25, z - .2), (x1 - .04, .25 + H, z - .2), (x1 - .04, .25 + H, d + .1), 'goods', uv=b(goods), lm=9)
    if lamp: x = (x0 + x1) / 2; k.box(x - .6, h - .07, d * .4, x + .6, h - .03, d * .4 + .06, 'shoplit', lm=0); k.lamp('shop', 0, (x, h - .3, d * .4), r=.10)
def garment(k, kind, c, seed):
    """one thing hung up to dry, from the pole down, its middle at x 0"""
    g = R(seed); ph, am = g.uniform(0, 6.28), g.uniform(.012, .03); wave = lambda x, v: am * np.sin(x * 17 + ph) * (.3 + v) + .012 * np.sin(v * 9 + ph)
    def piece(L, Q, nu=4, nv=4):
        def f(u, v): (x0, y0), (x1, y1) = L(v), Q(v); x = (x0 + v * 0) * (1 - u) + (x1 + v * 0) * u; return np.array([x, (y0 + v * 0) * (1 - u) + (y1 + v * 0) * u, wave(x, v)])
        k.sheet(f, nu, nv, 'cl' + c, two=True, lm=0)
    if kind == 'shirt':
        w, h = g.uniform(.19, .24), g.uniform(.55, .70); piece(lambda v: (-w * (.92 + .08 * v), -.03 - h * v), lambda v: (w * (.92 + .08 * v), -.03 - h * v)); l = g.uniform(.16, .5)
        for s in (-1, 1): piece(lambda v: (s * w * .72 + s * v * l * .30, -.02 - .03 * v - v * l * .88), lambda v: (s * w * .98 + s * (.10 + v * l * .36), -.05 - v * l * .80), 2, 3)
    elif kind == 'trousers':
        w, h = g.uniform(.15, .19), g.uniform(.8, .98)
        for s in (-1, 1): piece(lambda v: (s * .004, -h * v), lambda v: (s * w * (1 - .16 * v) + s * .02 * v, -h * v), 2, 4)
    else: w, h = (g.uniform(.45, .8), g.uniform(.7, 1.05)) if kind == 'cloth' else (g.uniform(.28, .42), g.uniform(.4, .65)); piece(lambda v: (-w / 2, -h * v), lambda v: (w / 2, -h * v), 6, 4)
def wash(k, x0, x1, y, z, n, seed):
    """washing on a pole along x"""
    g = R(seed); k.cyl((x0, y + .02, z), (x1, y + .02, z), .012, 'me#a9acb0', n=5); q, i = x0 + .2, 0
    while i < n and q < x1 - .3: kind = ('shirt', 'shirt', 'towel', 'trousers', 'cloth', 'shirt')[g.integers(6)]; w = dict(shirt=.44, towel=.40, trousers=.38, cloth=.72)[kind]; put(k, lambda: garment(k, kind, CL[g.integers(len(CL))], seed * 31 + i), q + w / 2, y, z, ry=g.uniform(-14, 14)); q += w + g.uniform(.02, .16); i += 1
def washfar(k, x0, x1, y, z, n, seed):
    """washing as it shows from the ground many storeys below"""
    g = R(seed); q, i = x0 + .1, 0
    while i < n and q < x1 - .3: w = g.uniform(.32, .6); h = g.uniform(.5, .95); t = g.uniform(-.05, .05); k.quad((q, y - h, z - t), (q + w, y - h, z + t), (q + w * .96, y, z), (q + w * .04, y, z), 'cl' + CL[g.integers(len(CL))], lm=0); q += w + g.uniform(.02, .12); i += 1
def potted(k, x, y, z, s=1., seed=1, kind='fine'):
    g = R(seed); r, h = .13 * s, .22 * s; put(k, lambda: k.lathe([(r * .7, 0), (r * 1.08, h), (r * .9, h * .97), (1e-3, h * .9)], ('pl#a85a3a', 'pl#c8c4b8', 'pl#3a5a8a', 'pl#7a4a34')[seed % 4], 8, sharp=(1,)), x, y, z); n = int(13 * s); P, N = blob(g, n, (x, y + .22 * s + .20 * s, z), (.22 * s, .26 * s, .22 * s)); cards(k, P, N, .34 * s, kind, g)
def balcony(k, x0, x1, y, dep=1.0, kind='bars', c=None, plants=0, clothes=0, seed=1, slab='stucco#d3cec2', th=.12, h=.95):
    """a slab out of the wall with its rail; y: its floor"""
    k.box(x0, y - th, 0, x1, y, dep, slab, lm=7, skip='z'); c = c or 'pl#3a3a3c'; P = [((x0 + .04, .0), (x0 + .04, dep - .05)), ((x0 + .04, dep - .05), (x1 - .04, dep - .05)), ((x1 - .04, dep - .05), (x1 - .04, .0))]
    if kind == 'balus': [balus(k, a, b, y, .82, c) for a, b in P]
    elif kind == 'solid': k.box(x0, y, dep - .12, x1, y + h, dep, c, lm=8); [k.box(q, y, 0, q + .12, y + h, dep - .12, c, lm=8) for q in (x0, x1 - .12)]
    elif kind == 'cage': [railing(k, a, b, y, 2.55, c, 'bars') for a, b in P]; k.box(x0, y + 2.55, 0, x1, y + 2.58, dep, 'tin#8a5a4a', lm=5)
    elif kind != 'none': [railing(k, a, b, y, h, c, kind) for a, b in P]
    g = R(seed); [potted(k, g.uniform(x0 + .25, x1 - .25), y + (0 if g.random() < .6 or kind in ('balus', 'solid', 'cage') else 0), dep - .28, g.uniform(.8, 1.5), seed * 7 + i, ('fine', 'vine', 'broad', 'long')[g.integers(4)]) for i in range(plants)]
    if clothes: wash(k, x0 + .1, x1 - .1, y + 2.15, dep * .55, clothes, seed + 400)
def carwheel(k, x, y, z, r, w):
    """a wheel of few faces: its tread, its two sides, the rim"""
    a = np.linspace(0, 2 * np.pi, 15); T = np.array([[(x + r * np.cos(q), y + r * np.sin(q), z + s * w / 2) for q in a] for s in (-1, 1)]); k.ring(T, np.array([[(np.cos(q), np.sin(q), 0) for q in a]] * 2), 'mt#17181a', lm=0, closed=False)
    for s in (-1, 1): put(k, lambda: (k.disc(r, 0, 'mt#1c1d1f', 14), k.disc(r * .66, .004, 'me#a8abaf', 12), k.disc(r * .16, .008, 'mt#3a3c40', 6)), x, y, z + s * w / 2, rx=90 * s)
def car(k, col='#c9ccd0', kind='sedan', seed=0):
    """a parked car, 4.4 m along x, its nose toward +x"""
    L, W = dict(sedan=(4.45, .88), hatch=(3.75, .84), suv=(4.65, .92), van=(4.8, .93))[kind]; H = dict(sedan=1.46, hatch=1.50, suv=1.78, van=1.92)[kind]; b = -L / 2; f = L / 2; r = .31 if kind != 'suv' else .37; m = 'gl' + col
    bel = dict(sedan=.88, hatch=.92, suv=1.06, van=1.05)[kind]; hood = dict(sedan=.86, hatch=.90, suv=1.05, van=1.0)[kind]
    # the body: outlines of its cross-section along x, (x, foot, belt, half width)
    X = [(b, .42, bel * .72, .72), (b + .10, .26, bel * .96, .92), (b + .5, .22, bel, .99), (b + L * .33, .20, bel, 1.), (b + L * .62, .20, bel * .98, 1.), (f - .9, .21, hood, .985), (f - .28, .24, hood * .86, .93), (f - .05, .30, hood * .70, .82), (f, .40, hood * .56, .70)]
    G, NN = [], []
    for x, y0, y1, w in X: w *= W; G.append([(x, y0, -w * .90), (x, y0 + (y1 - y0) * .35, -w), (x, y0 + (y1 - y0) * .8, -w * .985), (x, y1, -w * .90), (x, y1 + .02, 0), (x, y1, w * .90), (x, y0 + (y1 - y0) * .8, w * .985), (x, y0 + (y1 - y0) * .35, w), (x, y0, w * .90)])
    skin = lambda P, mat, close=True: k.sheet(lambda u, v, P=np.array(P): _bil(P, u, v), len(P) * 2 - 2, 16, mat, lm=0)
    k.net(np.array(G), m, lm=0, thick=0); [k.add(np.array(q), np.tile([s, 0, 0], (9, 1)), np.zeros((9, 2)), [[0, i + 1, i] if s < 0 else [0, i, i + 1] for i in range(1, 8)], m) for q, s in ((G[0], -1), (G[-1], 1))]
    # the cabin: glass all round, a roof of the paint, posts
    c0, c1, c2, c3 = dict(sedan=(b + .55, b + 1.35, b + 2.55, b + 3.35), hatch=(b + .12, b + .55, b + 2.05, b + 2.80), suv=(b + .14, b + .50, b + 2.75, b + 3.45), van=(b + .06, b + .25, b + 3.35, b + 4.1))[kind]; w0, w1 = W * .90, W * .70; y0, y1 = bel, H
    P = lambda x, y, s, w: (x, y, s * w); q = [P(c0, y0, 1, w0), P(c3, y0 * .98, 1, w0), P(c2, y1 - .05, 1, w1), P(c1, y1 - .05, 1, w1)]; g = 'carglass'
    k.quad(q[0], q[1], q[2], q[3], g, lm=0); k.quad(*[(x, y, -z) for x, y, z in (q[1], q[0], q[3], q[2])], g, lm=0); k.quad(q[1], (q[1][0], q[1][1], -q[1][2]), (q[2][0], q[2][1], -q[2][2]), q[2], g, lm=0); k.quad((q[0][0], q[0][1], -q[0][2]), q[0], q[3], (q[3][0], q[3][1], -q[3][2]), g, lm=0)
    n = 5; k.net(np.array([[(x, y1 - .05 + h_, z) for z, h_ in ((-w1, 0), (-w1 * .8, .035), (0, .055), (w1 * .8, .035), (w1, 0))] for x in (c2 + .03, c1 - .03)]), m, lm=0)
    for s in (-1, 1):
        for a, d in ((q[0], q[3]), (q[1], q[2])): beam(k, (a[0], a[1], s * a[2]), (d[0], d[1], s * d[2]), .07, .03, m, lm=0)
        x = b + L * (.50 if kind != 'van' else .55); beam(k, (x, y0, s * (w0 + .004)), (x - .06, y1 - .05, s * (w1 + .004)), .07, .02, 'mt#16181a', lm=0); [k.box(x_, bel * .74, s * W * 1. - .006, x_ + .16, bel * .74 + .025, s * W * 1. + .012, 'me#a8aaae', lm=0) for x_ in (x - .22, x + .75)]; ell(k, (c3 - .32, y0 + .07, s * (W + .09)), (.07, .07, .10), m, 6, 4)
        for x_ in (b + L * .19, f - L * .185): carwheel(k, x_, r, s * (W - .09), r, .20); put(k, lambda: k.disc(r + .05, 0, 'mt#0c0c0d', 14), x_, r + .02, s * (W * 1.002), rx=90 * s)
        ell(k, (f - .16, hood * .66, s * W * .66), (.14, .075, .17), 'gl#dfe5e8', 7, 4); ell(k, (b + .07, bel * .74, s * W * .72), (.06, .10, .15), 'gl#a01c18', 6, 4)
    k.box(f - .05, .40, -.42, f + .012, hood * .56, .42, 'mt#1a1c1f', lm=0); k.box(f + .0, .36, -.24, f + .022, .47, .24, 'pl#e8e8e2', lm=0); k.box(b - .015, bel * .55, -.24, b + .02, bel * .55 + .11, .24, 'pl#e8e8e2', lm=0); k.solid((b, 0, -W), (f, 1.5, W))
def _bil(P, u, v): return P
def seated(k, seed=1): pass
def royal(k, x, z, h=9.2, seed=1, r=.21):
    """a royal palm: a grey ringed trunk, a green neck, a crown of fronds"""
    g = R(seed); P = np.array([(x, 0, z), (x + g.normal(0, .05), h * .35, z + g.normal(0, .05)), (x + g.normal(0, .10), h * .7, z + g.normal(0, .1)), (x + g.normal(0, .14), h, z + g.normal(0, .14))]); q = np.linspace(0, 1, 9); C = np.stack([np.interp(q * h, P[:, 1], P[:, i]) for i in range(3)], 1); rr = [r * (1.28 if t < .02 else 1.05 - .20 * t + .10 * math.exp(-((t - .4) / .22) ** 2)) for t in q]; k.tube([tuple(c) for c in C], rr, 'mt#8b8474', n=10); [k.lathe([(rr[3] * 1.01, y), (rr[3] * 1.02, y + .02)], 'mt#7d7668', 10) for y in ()]
    top = C[-1]; k.tube([tuple(top), tuple(top + [0, .75, 0]), tuple(top + [0, 1.5, 0])], [r * .92, r * .80, r * .42], 'mt#6f8f45', n=9); top = top + [0, 1.35, 0]
    for i in range(15):
        a = i * 2.4 + g.uniform(-.2, .2); up = g.uniform(.05, 1.15) if i > 4 else g.uniform(-.35, .1); L = g.uniform(3., 3.7); d = np.array([math.cos(a), 0, math.sin(a)]); side = np.cross(d, [0, 1., 0]); P, N, U, T = [], [], [], []; m = 6
        for j in range(m + 1):
            t = j / m; c = top + d * L * t * (1 - .16 * t) + np.array([0, up * L * t * .75 - 1.15 * L * t * t * .60, 0]); w = L * .21
            for s_ in (-1, 0, 1): P.append(c + side * w * s_ - [0, abs(s_) * .16 * L * math.sin(math.pi * min(1, t + .1)) * .6, 0]); N.append(nrm(np.array([0, 1., 0]) + d * .3 + side * s_ * .5)); U.append((t, .5 + s_ * .5))
        for j in range(m):
            for s_ in (0, 1): e = j * 3 + s_; T += [[e, e + 3, e + 4], [e, e + 4, e + 1]]
        k.add(np.array(P), np.array(N), np.array(U), T, 'frond')
    k.solid((x - .25, 0, z - .25), (x + .25, 3, z + .25))
def lamppost(k, x, z, arms=((1, 0), (-1, 0)), h=9.):
    k.tube([(x, 0, z), (x, h * .6, z), (x, h, z)], [.09, .07, .05], 'pl#6a7a70', n=8); k.box(x - .16, 0, z - .16, x + .16, .5, z + .16, 'pl#5f6f66', r=.02, lm=0)
    for ax, az in arms: p = [(x, h - .3, z), (x + ax * .8, h + .25, z + az * .8), (x + ax * 1.7, h + .35, z + az * 1.7)]; k.tube(p, .03, 'pl#6a7a70', n=6); c = np.array(p[-1]); ry = math.degrees(math.atan2(-az, ax)); put(k, lambda: (k.box(-.1, -.07, -.14, .62, .05, .14, 'pl#2f7a4c', r=.04, lm=0), k.box(.06, -.09, -.10, .52, -.071, .10, 'street_', lm=0)), *c, ry=ry); k.lamp('street', 0, tuple(c + np.array([ax * .3, -.16, az * .3])), r=.09)
def pole(k, x, z, h=8.6, ry=0):
    """a post of concrete with its cross-arms, boxes and a bundle of old wires"""
    with k.at(x, 0, z, ry=ry):
        k.tube([(0, 0, 0), (0, h, 0)], [.17, .11], 'concst', n=10); [k.box(-.85, y, -.05, .85, y + .08, .05, 'me#5a5c60', lm=0) for y in (h - .5, h - 1.3)]; [k.lathe([(.03, y + .08), (.05, y + .12), (.03, y + .16), (.045, y + .20), (.01, y + .24)], 'gl#7a4a34', 7) for y in ()]
        for y in (h - .5, h - 1.3):
            for q in (-.75, -.35, .35, .75): put(k, lambda: k.lathe([(.035, 0), (.055, .05), (.03, .09), (.05, .13), (.01, .18)], 'gl#7a4a34', 7), q, y + .08, 0)
        k.box(-.28, h * .40, .12, .28, h * .40 + .75, .36, 'pl#b8b8b0', r=.01, lm=0); k.box(-.18, h * .58, .12, .16, h * .58 + .36, .30, 'pl#8f9290', r=.01, lm=0); g = R(int(x * 13 + 500))
        for i in range(9): a = g.uniform(0, 6.28); y = h * .55 + g.uniform(-.5, 1.4); k.tube([(.16 * math.cos(a + t) * 1.2, y + .22 * math.sin(t * 1.7), .16 * math.sin(a + t) * 1.2) for t in np.linspace(0, 5.5, 9)], .014, 'mt#1c1c1e', n=3, caps=False)
    k.solid((x - .2, 0, z - .2), (x + .2, 3, z + .2))
def stool(k, c='pl#c8302a', s=1.): k.box(-.14 * s, .24 * s, -.14 * s, .14 * s, .27 * s, .14 * s, c, r=.01, lm=0); [beam(k, (a * .11 * s, .24 * s, b * .11 * s), (a * .15 * s, 0, b * .15 * s), .03, .02, c, lm=0) for a in (-1, 1) for b in (-1, 1)]
def parasol(k, h=2.3, r=1.25, c='cl#2a4f9a'):
    k.cyl((0, 0, 0), (0, h, 0), .02, 'me#b8babd', n=6); k.lathe([(.14, 0), (.16, .04), (.12, .10), (.02, .12)], 'concst', 12); n = 8; P = [(0, h + .02, 0)] + [(r * math.cos(a), h - .42 - (.05 if i % 2 else 0), r * math.sin(a)) for i, a in enumerate(np.linspace(0, 2 * math.pi, 2 * n + 1)[:-1])]; P = np.array(P); T = [[0, 1 + (i + 1) % (2 * n), 1 + i] for i in range(2 * n)]; N = nrm(P * [1, 0, 1] + [0, .9, 0]); k.add(P, N, P[:, [0, 2]], T, 'poin' + c[2:], lm=None)
