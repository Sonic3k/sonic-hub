"""The parts the city's fronts are put together from: ground floors, upper floors, tops, and the walls and gates of a street where no house stands. Each is built in metres in a frame of its own: x to the right
as one stands before it (0…w), y up (0…h), the wall's face at z 0, what stands out of it at z > 0 (toward the street), rooms at z < 0.
What takes the house's own paint wears 'paint' (lime wash, clean), 'paintold' (the same after thirty rainy seasons), 'paintmark' (what runs down under a sill, the stencils of those who drill concrete) or
'painttin' (sheet), 'paintnet' (a building site's net): white here. All else wears its own colour. Shapes are kept light (a street corner shows 150 of these): a bar is two faces at right angles, a sash one pierced sheet, a shelf of goods a picture (skins.py).
python3 capture.py [name …] : pictures of them side by side → /home/claude/vb/sheets/h/mods.jpg"""
import sys, math, numpy as np; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/rt2'); sys.path.insert(0, '/home/claude/vb/sfm')
from kit import *; import mats, plants; from quarter import skin
import block32 as BB; M = mats.M
_p = lambda m, t, **k: dict(map=m, color='#ffffff', tile=t, rough=.9, **k)
M.update(paint=_p('limefresh', [4., 4.]), paintold=_p('rain', [4.2, 1.]), paintmark=_p('marks', [1., 1.], alpha='cut'), painttin=_p('tin', [.76, .76]), paintnet=dict(color='#ffffff', rough=.95), old=_p('rain', [4.2, 1.]), mark=_p('marks', [1., 1.], alpha='cut'), hedge=_p('hedge', [1.6, 1.6]), goods=_p('goods', [1., 1.]), goodsh=_p('goods', [1., 1.], two=True), signs=_p('signs', [1., 1.]), ngoi=_p('ngoi', [1.2, 1.2]),
 tilewall=dict(map='tilewall', color='#ffffff', tile=[1., 1.], rough=.35), lit=dict(color='#ffffff', rough=.8), bar=dict(color='#ffffff', rough=.7, two=True), rag=dict(color='#ffffff', rough=.95, two=True, thin=.25), sht=dict(color='#ffffff', rough=.6, two=True))
MODS = {}
def mod(name, kind, w=4.2, h=None, **tags):
    def reg(f): MODS[name] = dict(name=name, kind=kind, w=w, h=h or dict(ground=3.7, floor=3.25, top=1.0, wall=2.2)[kind], build=f, tags=tags); return f
    return reg
P, PO = 'paint', 'paintold'
CEM = '#a39e93'                                                                    # cement plaster that was never painted
# ─── what the parts are made of ───
def face(k, x0, y0, x1, y1, z, mat, lm=None, uv=None):
    """an upright quad seen from the street; a pane has finer light than a wall: by night one sees a room through it (kitbake.py, seen)"""
    k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv, 18 if lm and mat.startswith('gl') else lm)
def cell(name, i, a=0., b=0., c=1., d=1.):
    """one cell of a picture that holds several (skins.py), or the part a, b … c, d of it, as the four corners of a quad"""
    W, H, n = dict(goods=(.25, .5, 4), marks=(.25, .5, 4))[name]; e = .004; x, y = (i % n) * W, 1 - H * (i // n + 1); f = lambda u, v: [x + e + u * (W - 2 * e), y + e + v * (H - 2 * e)]; return [f(a, b), f(c, b), f(c, d), f(a, d)]
SIGN = {'hotel': (0, .375, .25, 1), 'pho': (.25, .375, .5, 1), 'photo': (.5, .375, .75, 1), 'rooms': (.75, .375, 1, 1), 'cafe': (0, .1875, .3333, .375), 'hair': (.3333, .1875, .6667, .375), 'beer': (.6667, .1875, 1, .375), 'bikes': (0, 0, .3333, .1875), 'net': (.3333, 0, .6667, .1875), 'drugs': (.6667, 0, 1, .1875)}
def storey(k, w, h, mat, u0=None):
    """the last panel laid wears its picture once from its foot to its top (what runs down begins under the storey above)"""
    U = k.U[-1]; y = U[:, 1] - U[:, 1].min(); U[:, 1] = .004 + .992 * y / max(y.max(), 1e-6); U[:, 0] += (k.rng.random() * 4.2 if u0 is None else u0)
def flat(k, x0, y0, x1, y1, z, mat, holes=(), lm=None):
    """an upright wall seen from the street, pierced: whole walls wear 'paintold' and 'old' storey by storey"""
    k.panel((x0, y0, z), (1., 0, 0), (0, 1., 0), x1 - x0, y1 - y0, mat, [(a - x0, b - y0, c - x0, d - y0) for a, b, c, d in holes], lm, uv0=(0., 0.) if mat.split('#')[0] in ('paintold', 'old') else None)
    if mat.split('#')[0] in ('paintold', 'old'): storey(k, x1 - x0, y1 - y0, mat)
def reveal(k, x0, y0, x1, y1, z, d, mat, foot=None):
    """the four cheeks of an opening, d deep"""
    a, b = z - d, z; k.quad((x0, y0, b), (x0, y0, a), (x0, y1, a), (x0, y1, b), mat, lm=8); k.quad((x1, y0, a), (x1, y0, b), (x1, y1, b), (x1, y1, a), mat, lm=8); k.quad((x0, y1, b), (x0, y1, a), (x1, y1, a), (x1, y1, b), mat, lm=8); e = .003 if y0 < .01 else 0; k.quad((x0, y0 + e, a), (x0, y0 + e, b), (x1, y0 + e, b), (x1, y0 + e, a), foot or mat, lm=8)
def upwall(k, a, b, c, d, mat, lm=8):
    """a wall that looks another way: its four corners from the lower left, the picture once from foot to top"""
    k.quad(a, b, c, d, mat, lm=lm); storey(k, 0, 0, mat)
def pier(k, x0, y0, x1, y1, z, mat=P, back=0.):
    """what stands out of a wall by z: its front, its two cheeks"""
    flat(k, x0, y0, x1, y1, z, mat); [k.quad((x, y0, back if s < 0 else z), (x, y0, z if s < 0 else back), (x, y1, z if s < 0 else back), (x, y1, back if s < 0 else z), P if mat == PO else mat, lm=8) for x, s in ((x0, -1), (x1, 1))]
def wall(k, w, h, holes=(), depth=.2, mat=P, z=0., x0=0., y0=0., cheek=None, foot=None):
    flat(k, x0, y0, w, h, z, mat, holes); [reveal(k, *q, z, depth, cheek or (P if mat.startswith('paint') else mat), foot or ('pave#b8a898' if q[1] < .02 else None)) for q in holes]
def dark(k, x0, y0, x1, y1, z=-.2, c='gl#1b1e20'): face(k, x0, y0, x1, y1, z, c, 6)
def sash(k, x0, y0, x1, y1, z, n, frame, pane, t=.055, bars=(), d=.035, lm=0):
    """a window or a door of n leaves: one pane behind, before it one pierced sheet for all its frames; bars: cross bars as shares of its height, or (share, what fills below it); no pane: one sees into the room as it is built"""
    if pane: face(k, x0, y0, x1, y1, z, pane, 6)
    s = (x1 - x0) / n; ys = [y0 + t * 1.5] + [y0 + (y1 - y0) * b for b in bars] + [y1 - t]; H = []
    for i in range(n):
        for j in range(len(ys) - 1): H.append((x0 + i * s + t, ys[j] + (t / 2 if j else 0), x0 + (i + 1) * s - t, ys[j + 1] - (t / 2 if j < len(ys) - 2 else 0)))
    flat(k, x0, y0, x1, y1, z + d, frame, H, lm)
def bars(k, A, B, r, mat, front=(0, 0, 1.)):
    """straight bars from A[i] to B[i], each as two faces at right angles, their edge to the front"""
    A, B = np.asarray(A, float).reshape(-1, 3), np.asarray(B, float).reshape(-1, 3)
    if not len(A): return
    d = nrm(B - A); f = np.asarray(front, float); f = nrm(f - (d @ f)[:, None] * d); s = np.cross(d, f); r = np.broadcast_to(np.asarray(r, float), (len(A),))[:, None]; L, C, R = -s * r, f * r, s * r; n1, n2 = nrm(f - s), nrm(f + s); V, N, T = [], [], []
    for i in range(len(A)):
        for (p, q), n in (((L[i], C[i]), n1[i]), ((C[i], R[i]), n2[i])): v = len(V); V += [A[i] + p, A[i] + q, B[i] + q, B[i] + p]; N += [n] * 4; T += [[v, v + 1, v + 2], [v, v + 2, v + 3]]
    V, N, T = np.array(V), np.array(N), np.array(T); g = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = np.where(((g * N[T[:, 0]]).sum(1) < 0)[:, None], T[:, ::-1], T); k.add(V, N, V[:, [0, 1]] + V[:, [2, 2]], T, mat)
def upright(k, X, y0, y1, z, r, mat, front=(0, 0, 1.)): X = np.asarray(X, float); o = np.ones(len(X)); bars(k, np.stack([X, o * y0, o * z], 1), np.stack([X, o * y1, o * z], 1), r, mat, front)
def level(k, x0, x1, Y, z, r, mat): Y = np.asarray(Y, float); o = np.ones(len(Y)); bars(k, np.stack([o * x0, Y, o * z], 1), np.stack([o * x1, Y, o * z], 1), r, mat)
def out(k, X, Y, z0, z1, r, mat, front=(0, 1., 0)): X, Y = (np.asarray(q, float).ravel() for q in np.broadcast_arrays(X, Y)); o = np.ones(len(X)); bars(k, np.stack([X, Y, o * z0], 1), np.stack([X, Y, o * z1], 1), r, mat, front)
def grille(k, x0, y0, x1, y1, z, c, dx=.12, dy=.62, r=.007): n = max(2, int((x1 - x0) / dx)); upright(k, np.linspace(x0 + .02, x1 - .02, n + 1), y0, y1, z, r, 'bar' + c); level(k, x0, x1, np.linspace(y0 + .03, y1 - .03, max(2, int((y1 - y0) / dy) + 1)), z + .004, r * 1.2, 'bar' + c)
def lid(k, x0, y0, z0, x1, y1, z1, mat, skip='z', lm=0): k.box(x0, y0, z0, x1, y1, z1, mat, skip=skip, lm=lm)
def louvres(k, x0, y0, x1, y1, z, c, n=2, open_=0.):
    """louvred shutters shut before an opening: one pierced sheet over the slats"""
    face(k, x0, y0, x1, y1, z, 'louv' + c, 30); s = (x1 - x0) / n; m = (y0 + y1) / 2; t = .06; flat(k, x0, y0, x1, y1, z + .014, 'pl' + c, [(x0 + i * s + t, a, x0 + (i + 1) * s - t, b) for i in range(n) for a, b in ((y0 + .08, m - .035), (m + .035, y1 - .07))], 0)
def flung(k, x0, x1, y0, y1, c, z=.05):
    """the same thrown open: a leaf on the wall on either side"""
    w = (x1 - x0) / 2 - .02
    for a, b in ((x0 - w - .02, x0 - .02), (x1 + .02, x1 + w + .02)): louvres(k, a, y0, b, y1, z, c, 1); [k.quad((x, y0, 0) if s < 0 else (x, y0, z + .014), (x, y0, z + .014) if s < 0 else (x, y0, 0), (x, y1, z + .014) if s < 0 else (x, y1, 0), (x, y1, 0) if s < 0 else (x, y1, z + .014), 'pl' + c, lm=0) for x, s in ((a, -1), (b, 1))]
def awning(k, x0, x1, y, d, drop, mat, under='mt#6a645a', z0=.0, val=.0, vm=None):
    """a sheet or a cloth that falls from the wall to its edge; val: how deep its fringe hangs"""
    q = [(x0, y, z0), (x1, y, z0), (x1, y - drop, d), (x0, y - drop, d)]; skin(k, q, None, ((x0 + x1) / 2, y + 40, d), mat, 8); skin(k, [np.array(p) - [0, .015, 0] for p in q], None, ((x0 + x1) / 2, y - 40, d), under, 4)
    if val: k.quad((x0, y - drop - val, d), (x1, y - drop - val, d), (x1, y - drop, d), (x0, y - drop, d), vm or mat, lm=0, two=True)
def slab(k, w, d=.95, t=.12, x0=0., x1=None, y=0., mat=P): k.box(x0, y - t, 0, w if x1 is None else x1, y, d, mat, lm=10, skip='z')
def rail(k, w, d, h, kind, c, x0=0., x1=None, step=.13):
    """a balcony's rail at its edge and at its two ends"""
    x1 = w if x1 is None else x1; m = 'bar' + c; Z = np.arange(.1, d - .06, step)
    if kind == 'bars':
        upright(k, np.arange(x0 + .03, x1 - .01, step), .06, h, d - .02, .009, m); level(k, x0, x1, [.08], d - .02, .012, m); k.box(x0, h - .02, d - .045, x1, h + .015, d, 'mt' + c, lm=0, skip='z')
        for x in (x0 + .02, x1 - .02): bars(k, [(x, .06, z) for z in Z], [(x, h, z) for z in Z], .009, m, (-1. if x < w / 2 else 1., 0, 0)); out(k, [x], [h], 0, d, .016, m)
    elif kind == 'inox':
        Y = (.16, .36, .56, .76); level(k, x0, x1, Y, d - .03, .014, m); level(k, x0, x1, [h], d - .03, .028, m); upright(k, np.linspace(x0 + .03, x1 - .03, 5), 0, h, d - .03, .022, m); [out(k, [x] * 5, [*Y, h], 0, d - .03, .016, m, (-1. if x < w / 2 else 1., .5, 0)) for x in (x0 + .03, x1 - .03)]
    elif kind == 'balus':
        k.box(x0, h - .10, d - .16, x1, h, d + .02, c, lm=8); k.box(x0, 0, d - .15, x1, .08, d, c, lm=8, skip='y'); [k.box(x, .08, d - .17, x + .16, h - .1, d + .02, c, lm=8, skip='yY') for x in (x0, x1 - .16)]; n = int((x1 - x0 - .4) / .215); [_bal(k, x, .08, d - .075, h - .18, c) for x in np.linspace(x0 + .29, x1 - .29, n)]
        [k.box(x, h - .10, 0, x + .14, h, d - .16, c, lm=0, skip='z') for x in (x0, x1 - .14)]
    elif kind == 'solid': k.box(x0, 0, d - .10, x1, h - .05, d, c, lm=10, skip='y'); k.box(x0 - .02, h - .05, d - .13, x1 + .02, h, d + .03, c, lm=8); [k.box(x, 0, 0, x + .10, h - .02, d - .10, c, lm=8, skip='zZy') for x in (x0, x1 - .10)]
    elif kind == 'glass': k.box(x0, .06, d - .025, x1, h - .06, d - .012, 'gl#8fb0ad', lm=4); level(k, x0, x1, [h], d - .02, .026, 'bar#c9ccd0'); upright(k, np.linspace(x0 + .04, x1 - .04, 4), 0, h, d - .02, .022, 'bar#c9ccd0'); out(k, [x0 + .03, x1 - .03], [h, h], 0, d, .02, 'bar#c9ccd0')
def _bal(k, x, y, z, h, c, r=.055):
    """a turned baluster, four-sided"""
    with k.at(x, y, z, ry=45): k.lathe([(r * .6, 0), (r, .16 * h), (r * .62, .5 * h), (r * .5, .66 * h), (r * .9, .82 * h), (r * .6, h)], c, 4)
def cage(k, x0, x1, y0, y1, d, c, dx=.13, dy=.46, r=.009, top=True):
    """iron bars over the whole opening of a balcony, round its three sides and over it"""
    m = 'bar' + c; upright(k, np.arange(x0 + .02, x1, dx), y0, y1, d - .01, r, m); Y = np.arange(y0 + .02, y1 + .01, dy); level(k, x0, x1, Y, d - .006, r * 1.3, m); Z = np.arange(.14, d - .05, .19)
    for x, s in ((x0 + .01, -1.), (x1 - .01, 1.)): bars(k, [(x, y0, z) for z in Z], [(x, y1, z) for z in Z], r, m, (s, 0, 0)); out(k, [x] * len(Y), Y, 0, d, r * 1.2, m, (s, .4, 0))
    if top: out(k, np.arange(x0 + .3, x1, .42), y1, 0, d, r, m)
CLO = ('#c0483c', '#e6e2d6', '#5a7fb0', '#d2a23c', '#7d9a78', '#a87a98', '#3f4a58', '#d98fa0', '#cfd8dc', '#2f3d5c', '#e9e4dc', '#8a3f4a')
def clothes(k, x0, x1, y, z, n, seed, rod=True):
    """washing on a pole: shirts, trousers, towels, a sheet, each a few faces"""
    g = np.random.default_rng(seed); q = x0 + .08
    if rod: level(k, x0, x1, [y + .02], z, .012, 'bar#a9acb0')
    for i in range(n):
        kd = g.choice(5, p=[.42, .16, .2, .14, .08]); w = (.46, .34, .36, .30, .80)[kd]; h = (.62, .88, .55, .42, .95)[kd] * g.uniform(.85, 1.12)
        if q + w > x1: break
        c = 'rag' + CLO[g.integers(len(CLO))]; a = q; b = q + w; t = g.uniform(-.10, .10); F = lambda x, v: (x, y - v, z + t * (x - a) / w + .035 * math.sin(9 * x + seed) * v)
        if kd == 0:
            m = w * .24; k.quad(F(a + m, h), F(b - m, h), F(b - m, 0), F(a + m, 0), c, lm=0); s = g.uniform(.22, .5); [k.quad(F(x0_, s), F(x1_, s), F(x3, .0), F(x2, .0), c, lm=0) if e < 0 else k.quad(F(x0_, s), F(x1_, s), F(x3, 0), F(x2, 0), c, lm=0) for e, x0_, x1_, x2, x3 in ((-1, a, a + m * .8, a + m * .45, a + m), (1, b - m * .8, b, b - m, b - m * .45))]
        elif kd == 1: [k.quad(F(u, h), F(v, h), F(p, 0), F(o, 0), c, lm=0) for u, v, o, p in ((a + .02, a + w * .40, a, a + w * .5), (a + w * .60, b - .02, a + w * .5, b))]
        else: k.quad(F(a, h), F(b, h), F(b, 0), F(a, 0), c, lm=0)
        q += w + g.uniform(.02, .18)
def ac(k, x, y, z=0., c='#d9d9d4'):
    """an outdoor unit on its two brackets, its fan to the street"""
    k.box(x - .39, y, z + .04, x + .39, y + .54, z + .32, 'pl' + c, lm=0, skip='z')
    with k.at(x - .1, y + .27, z + .323, rx=90): k.disc(.205, 0, 'mt#55585a', 9)
    face(k, x + .19, y + .06, x + .36, y + .48, z + .322, 'mt#bdbdb6', 0); [k.box(x + a - .015, y - .05, z, x + a + .015, y, z + .33, 'mt#6a6c70', lm=0, skip='z') for a in (-.3, .3)]
def pots(k, x0, x1, y, z, n, seed, h=.45, leaf=7, kind=None):
    g = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + g.uniform(-.05, .05); r = .10 + .05 * g.random(); q = .18 + .08 * g.random()
        with k.at(x, y, z, ry=float(g.uniform(0, 60))): k.lathe([(r * .72, 0), (r, q)], ('pl#a85a3a', 'pl#d9d6cc', 'mt#8a8378', 'pl#3a62a8')[g.choice(4, p=[.45, .25, .22, .08])], 6)
        plants.bush(k, x - .2, z - .14, x + .2, z + .14, y + q, h * g.uniform(.7, 1.25), leaf, kind or ('broad', 'fine', 'long')[g.integers(3)], .34, seed * 7 + i)
def streak(k, x0, x1, y, h, i=0, z=.004, mat='paintmark'):
    """what runs down the wall under a sill (0 wide, 1 narrow), a pipe (2), a slab's corner (3)"""
    face(k, x0, y - h, x1, y, z, mat, 10, cell('marks', i))
def cables(k, w, y=3.52, z=.2, n=3, seed=1):
    """the black bundle of wires that runs from front to front over the shops: it meets the next house's at the same height"""
    g = np.random.default_rng(seed); X = np.linspace(0, w, 5)
    for i in range(n): dy = -.05 * i; s = .05 + .05 * g.random(); Y = y + dy - 4 * s * (X / w) * (1 - X / w); Z = z + .02 * i + .03 * np.sin(X * 2.1 + i); Z[0] = Z[-1] = z + .02 * i; bars(k, np.stack([X[:-1], Y[:-1], Z[:-1]], 1), np.stack([X[1:], Y[1:], Z[1:]], 1), .012 + .008 * (i == 0), 'bar#1b1c1e')
def meters(k, x, y, z=.0, n=3):
    """electric meters in their glazed iron box, a pipe down to them"""
    k.box(x, y, z, x + .19 * n + .04, y + .42, z + .15, 'mt#8f9694', lm=0, skip='z'); [face(k, x + .035 + .19 * i, y + .09, x + .185 + .19 * i, y + .33, z + .152, 'gl#c9d0d0', 0) for i in range(n)]; upright(k, [x + .1], y + .42, y + 1.1, z + .02, .014, 'bar#3a3c3e')
def board(k, x0, y0, x1, y1, z, c, d=.09, name=True):
    """a board before the front; its face is left for the words the page hangs there (boards.py)"""
    k.box(x0, y0, z, x1, y1, z + d, ('pl' + c) if c[0] == '#' else c, lm=8, skip='z')
    if name: k.board_ = (x0, y0, x1, y1, z + d)
def blade(k, x, y0, y1, d, what, z=.12, t=.1, c='#c9ccce'):
    """a sign that stands out from the front, to be read along the street"""
    u0, v0, u1, v1 = SIGN[what]; uv = [[u0 + .003, v0 + .003], [u1 - .003, v0 + .003], [u1 - .003, v1 - .003], [u0 + .003, v1 - .003]]; k.quad((x + t, y0, z + d), (x + t, y0, z), (x + t, y1, z), (x + t, y1, z + d), 'signs', uv, 0); k.quad((x, y0, z), (x, y0, z + d), (x, y1, z + d), (x, y1, z), 'signs', uv, 0); k.box(x, y0, z, x + t, y1, z + d, 'pl' + c, lm=0, skip='xXz'); out(k, [x + t / 2] * 2, [y0 + .1, y1 - .1], 0, z, .014, 'bar#6a6c70')
def sill(k, x0, x1, y, d=.1, t=.07, mat=P): k.box(x0, y - t, 0, x1, y, d, mat, lm=0, skip='z')
def hood(k, x0, x1, y, d=.5, t=.08, mat=P): k.box(x0, y, 0, x1, y + t, d, mat, lm=8, skip='z')
# ─── walls and gates along a street where no house stands ───
# What the photographs of 2010 to 2015 show everywhere: a wall of brick and plaster a little over a man's height, a pillar every three metres or so, a cement plinth, a coping of cement gone black, the stencils
# of the concrete drillers. Yellow with white mouldings round offices of state, schools and embassies; railings on a plinth before villas and parks; corrugated sheet round building sites.
CO = 'old#857f73'
def coping(k, x0, x1, y, t=.08, front=.05, back=.20, mat=CO): k.box(x0, y - t, -back, x1, y, front, mat, lm=10, skip='xX')
def ends(k, w, h, d=.15, mat=P): k.quad((0, 0, -d), (0, 0, 0), (0, h, 0), (0, h, -d), mat, lm=8); k.quad((w, 0, 0), (w, 0, -d), (w, h, -d), (w, h, 0), mat, lm=8)
def pillar(k, x, y1, s=.38, z=.06, mat=P, cap=CO, d=None):
    """a pillar in the run of a wall, square, with its cap: from the street's side (d None) or on all four sides"""
    b = -(d or .15); pier(k, x, 0, x + s, y1, z, mat, b); (d and k.quad((x + s, 0, b), (x, 0, b), (x, y1, b), (x + s, y1, b), P, lm=8)); k.box(x - .04, y1, b - .04, x + s + .04, y1 + .07, z + .04, cap, lm=8, skip=''); k.box(x + .04, y1 + .07, b + .04, x + s - .04, y1 + .12, z - .04, cap, lm=0, skip='y')
@mod('w_wall', 'wall', w=3.4)
def wl(k, w, h):
    flat(k, 0, .42, w, h - .08, 0, PO); k.box(0, 0, 0, w, .42, .03, 'old#8c8679', lm=10, skip='yzxX'); pier(k, 0, .42, .34, h - .08, .045, PO); coping(k, 0, w, h); k.box(-.03, h, -.21, .37, h + .06, .08, CO, lm=0, skip='y'); ends(k, w, h - .08); streak(k, 2.1, 3.1, .95, .5, 4, .003)
@mod('w_old', 'wall', w=3.4)
def wl(k, w, h):
    """older: the plaster fallen off its bricks, a creeper hanging over from the yard"""
    flat(k, 0, 0, w, h - .06, 0, PO); coping(k, 0, w, h, .06, .03, .18); ends(k, w, h - .06); g = np.random.default_rng(4)
    for cx, cy, a, b in ((.95, .42, .62, .34), (2.6, 1.42, .40, .24)): t = np.linspace(0, 2 * np.pi, 12)[:-1]; q = 1 + .22 * g.normal(size=11); skin(k, [(cx + a * q_ * math.cos(s), max(.01, cy + b * q_ * math.sin(s)), .003) for q_, s in zip(q, t)], None, (cx, cy, 9), 'brick#cdb9ae', 10)
    streak(k, 1.7, 2.6, .62, .62, 4); streak(k, .4, 1.4, 1.85, .95, 5); plants.hang(k, (1.1, 0), (3.2, 0), h - .75, h + .12, 15, (0, 1), 'vine', .52, 5)
@mod('w_iron', 'wall', w=3.4, open=1)
def wl(k, w, h):
    """a low wall and iron railings on it: villas set back in their gardens, parks"""
    k.box(0, 0, -.2, w, .62, 0, P, lm=10, skip='xXy'); k.box(0, .62, -.24, w, .69, .04, CO, lm=8, skip='xX'); pillar(k, 0, 2.0, .36, .05, P, d=.27); X = np.arange(.47, w - .02, .128); upright(k, X, .69, 2.02, -.10, .009, 'bar#26302b'); level(k, .36, w, [.84, 1.80], -.10, .017, 'bar#26302b'); bars(k, [(x, 2.02, -.10) for x in X], [(x, 2.12, -.10) for x in X], .017, 'bar#26302b')
@mod('w_state', 'wall', w=3.4)
def wl(k, w, h):
    """round offices of state, schools, embassies, as Lê Hồng Phong and Lý Thường Kiệt were photographed in 2015: ochre plaster gone dark from above, a coping of small black tiles, square holes under it, pillars with round heads"""
    H = h - .17; q = [(x - .15, 1.40, x + .15, 1.70) for x in (.98, 1.94, 2.90)]; flat(k, 0, .36, w, H, 0, PO, q); k.box(0, 0, 0, w, .36, .04, 'old#918b7e', lm=10, skip='yzxX')
    for a, b, c, d in q: reveal(k, a, b, c, d, 0, .09, P); face(k, a, b, c, d, -.09, 'mt#2c2b26', 0); k.box(a, b + .125, -.06, c, b + .175, -.02, P, lm=0, skip='xXz'); k.box(a + .125, b, -.06, a + .175, d, -.02, P, lm=0, skip='yYz')
    for z0, z1, s in ((.12, -.075, 1), (-.27, -.075, -1)): k.quad(*(((0, H - .03, z0), (w, H - .03, z0), (w, h, z1), (0, h, z1)) if s > 0 else ((w, H - .03, z0), (0, H - .03, z0), (0, h, z1), (w, h, z1))), 'ngoi#8f918f', lm=10)
    k.quad((0, H - .03, 0), (w, H - .03, 0), (w, H - .035, .12), (0, H - .035, .12), 'mt#4a4842', lm=0); level(k, 0, w, [h], -.075, .035, 'bar#4a4c4a'); ends(k, w, H); pillar(k, 0, h - .02, .44, .08, P, 'limefresh#d9cfb2'); t = np.radians(np.linspace(0, 180, 9)); A = [(.22 + .20 * math.cos(q_), h + .10 + .22 * math.sin(q_)) for q_ in t]; skin(k, [(x, y, .06) for x, y in A], None, (.22, h, 9), 'limefresh#d9cfb2', 0)
    P_ = np.array([[(x, y, z) for x, y in A] for z in (.06, -.21)]); N_ = np.array([[(math.cos(q_), math.sin(q_), 0) for q_ in t]] * 2); k.ring(P_, N_, 'limefresh#c9bfa4', closed=False, lm=0, flip=True)
@mod('w_screen', 'wall', w=3.4)
def wl(k, w, h):
    """green sheet behind black iron on a low yellow wall, pillars with a moulded foot and head: the fences of Trần Phú and Điện Biên Phủ"""
    k.box(0, 0, -.12, w, .58, .02, P, lm=10, skip='xXyz'); k.box(0, .58, -.17, w, .66, .07, 'limefresh#d9cfb2', lm=8, skip='xXz'); face(k, .4, .66, w, 1.92, -.10, 'pl#2f5a48', 8); X = np.arange(.52, w - .02, .15); upright(k, X, .66, 2.08, -.04, .010, 'bar#1f2422'); level(k, .4, w, [.80, 1.66, 1.90], -.035, .014, 'bar#1f2422'); W_ = 'limefresh#d9cfb2'
    pier(k, 0, 0, .44, h - .06, .08, P, -.15); [k.box(-.03, a, -.15, .47, b, .12, W_, lm=0, skip='z') for a, b in ((0, .50), (1.86, 1.93), (h - .06, h + .04))]; k.box(.08, .10, .12, .36, .40, .135, P, lm=0, skip='z')
@mod('w_board', 'wall', w=3.4, open=1)
def wl(k, w, h):
    """round schools and institutes: a foot of brown tiles, white pillars, and in every bay a printed picture stretched where railings would be"""
    k.box(0, 0, -.16, w, .86, .0, 'brick#8f6a58', lm=10, skip='xXyz'); k.box(0, .86, -.18, w, .92, .03, 'old#a89a8c', lm=0, skip='xXz'); W_ = 'limefresh#e9e6dc'; k.box(-.02, 0, -.20, .34, .86, .06, 'brick#7a5546', lm=0, skip='yz'); k.box(-.02, .86, -.20, .34, h, .06, W_, lm=8, skip='yz'); k.box(-.05, h, -.23, .37, h + .06, .09, W_, lm=0, skip='')
    a, b, c, d = .42, .98, w - .10, h - .16; face(k, a, b, c, d, -.02, 'pl#ffffff', 4) if 0 else face(k, a, b, c, d, -.02, P, 6); k.quad((c, b, -.05), (a, b, -.05), (a, d, -.05), (c, d, -.05), 'mt#b9bcbc', lm=4); m = (c - a); y = lambda q: b + (d - b) * q; x = lambda q: a + m * q
    face(k, a, y(.0), c, y(.20), -.016, 'pl#e6ebee', 0); t = np.linspace(0, 2 * np.pi, 15)[:-1]; skin(k, [(x(.24) + .30 * math.cos(s), y(.60) + .30 * math.sin(s), -.014) for s in t], None, (x(.24), y(.6), 9), 'pl#dfe9c8', 0); skin(k, [(x(.24) + .19 * math.cos(s), y(.58) + .19 * math.sin(s), -.011) for s in t], None, (x(.24), y(.58), 9), 'pl#3f8a4a', 0)
    [face(k, x(u0), y(v0), x(u1), y(v1), -.014, 'pl' + q, 0) for u0, v0, u1, v1, q in ((.46, .70, .94, .82, '#f2f4f2'), (.46, .52, .86, .60, '#e8d25a'), (.46, .36, .92, .42, '#dfe6ea'), (.08, .06, .60, .13, '#b3303a'))]; upright(k, [a, c], b, d, -.015, .014, 'bar#c9cccc'); level(k, a, c, [b, d], -.015, .014, 'bar#c9cccc')
@mod('w_panel', 'wall', w=3.4, h=2.6)
def wl(k, w, h):
    """the ramp of a flyover: a wall of cast panels, their joints like the joints of big bricks, a coping under the railing's foot"""
    Q = 'concrete#b9c1bf'; flat(k, 0, 0, w, h - .22, 0, Q); k.box(0, h - .22, -.12, w, h, .10, 'concrete#c6cbc8', lm=8, skip='xXz'); G = 'mt#6f7674'; H = h - .22
    for j, y in enumerate((H * .36, H * .72)): face(k, 0, y - .010, w, y + .010, .003, G, 0)
    for j, (y0, y1) in enumerate(((0, H * .36), (H * .36, H * .72), (H * .72, H))): [face(k, x - .010, y0, x + .010, y1, .003, G, 0) for x in ((.85, 2.55) if j % 2 else (.02, 1.70))]
    streak(k, .5, 1.3, H, 1.1, 3); streak(k, 2.2, 3.1, H, .8, 5)
def leafy(k, O, T, z, n, wide, box, mat):
    """a leaf of thin iron: its middle vein from O to T, n veins to either side of it, its edge through their ends; what would reach over the panel (box) ends at its frame"""
    O, T = np.array(O, float), np.array(T, float); L = np.hypot(*(T - O)); d = (T - O) / L; m = np.array([-d[1], d[0]]); A, B = [O], [T]; lo, hi = np.array(box[:2]), np.array(box[2:])
    def cut(p, q): v = q - p; s = [((hi if v[i] > 0 else lo)[i] - p[i]) / v[i] for i in (0, 1) if abs(v[i]) > 1e-9]; return p + v * max(0., min([1.] + s))
    for s in (1, -1):
        E = [O]
        for i in range(n): u = .10 + .80 * i / (n - 1); p = O + d * L * u; a = math.radians(42 - 14 * u); q = cut(p, p + (d * math.cos(a) + m * s * math.sin(a)) * wide * L * math.sin(math.pi * min(.98, u * .86 + .14)) ** .7); A.append(p); B.append(q); E.append(q)
        E.append(T); A += E[:-1]; B += E[1:]
    A, B = (np.c_[np.array(q), np.full(len(q), z)] for q in (A, B)); bars(k, A, B, np.r_[.018, np.full(len(A) - 1, .011)], mat)
@mod('w_leaf', 'wall', w=3.4, open=1)
def wl(k, w, h):
    """panels of pale green sheet behind leaves of black iron, three to a panel, between dark posts on a low wall of grey stone, a clipped hedge at their foot: round the park of a market house on Liễu Giai (2017)"""
    y0 = .52; k.box(0, 0, -.22, w, y0, .0, 'old#6d6e70', lm=10, skip='xXyz'); k.box(0, y0, -.24, w, y0 + .06, .03, 'old#8b8c8d', lm=8, skip='xXz')
    k.box(0, y0 + .06, .02, w, y0 + .30, .24, 'hedge#c9dcae', lm=8, skip='xXz'); n = 26; g = np.random.default_rng(6); plants.cards(k, np.stack([g.uniform(.05, w - .05, n), y0 + .28 + g.uniform(-.05, .06, n), g.uniform(.04, .24, n)], 1), np.stack([g.normal(0, .3, n), np.ones(n), np.full(n, .5)], 1), .22, 'fine', g, '#b7d08e')
    a, b, y1, I = .05, w - .04, h - .06, 'bar#17211d'; face(k, a, y0 + .06, b, y1, -.14, 'mt#41705a', 8); box = (a, y0 + .16, b, y1 - .02); O = (w / 2, y0 + .12)
    for T, n, c in (((a + .10, y1 - .05), 8, .34), ((b - .10, y1 - .05), 8, .34), ((w / 2, y1 - .02), 5, .26)): leafy(k, O, T, -.10, n, c, box, I)
    k.box(-.04, y0 + .06, -.17, .05, h, -.06, 'mt#1b2420', lm=0, skip='y'); level(k, 0, w, [y0 + .14, y1], -.10, .017, I); upright(k, [w / 2], y0 + .1, y1, -.09, .012, 'bar#5c7f6c')
@mod('w_canopy', 'wall', w=3.4, h=3.3, open=1)
def wl(k, w, h):
    """a roof of dark canvas on black posts, its edge cut in scallops: where the motorbikes stand behind such screens"""
    C, S, D, y = 'cl#39435a', 'bar#1b2024', .55, h - .62; awning(k, 0, w, h, D, .50, C, 'cl#2c3344', z0=-2.5); n = 8; s = w / n
    for i in range(n): skin(k, [(i * s, y + .12, D + .004)] + [(i * s + s / 2 - s / 2 * math.cos(q), y - .02 - .13 * math.sin(q), D + .004) for q in np.linspace(0, math.pi, 7)] + [((i + 1) * s, y + .12, D + .004)], None, (i * s + s / 2, y, 9), C, 0)
    upright(k, [.10], 0, h - .5, D - .12, .045, S); upright(k, [.10], 0, h - .06, -2.38, .045, S); level(k, 0, w, [h - .54], D - .10, .035, S); level(k, 0, w, [h - .05], -2.40, .035, S); bars(k, [(.10, h - .06, -2.4)], [(.10, h - .55, D - .1)], .03, S)
@mod('w_sheet', 'wall', w=3.4, h=2.4, open=1)
def wl(k, w, h):
    """corrugated sheet on a frame round a building site"""
    for i, (a, b, z, t) in enumerate(((0, 1.14, 0, .0), (1.12, 2.28, .012, .03), (2.26, w, .0, .01))): k.quad((a, .03 + t, z), (b, .03, z), (b, h - .02 - t, z), (a, h - .02, z), 'painttin', lm=10); k.quad((b, .03, z - .006), (a, .03 + t, z - .006), (a, h - .02, z - .006), (b, h - .02 - t, z - .006), 'painttin', lm=10)
    lid(k, 0, h - .06, -.03, w, h, .03, 'mt#8b9194', 'xXy'); [k.box(x, 0, -.075, x + .05, h - .02, -.025, 'mt#5a5f60', lm=0, skip='yY') for x in (.1, 1.8)]; level(k, 0, w, [.45, 1.9], -.03, .022, 'bar#5a5f60'); face(k, .5, .75, 1.05, 1.5, .009, 'paintmark', 0, cell('marks', 7, .1, .1, .9, .9))
@mod('w_hedge', 'wall', w=3.4, open=1)
def wl(k, w, h):
    """a clipped hedge behind a knee-high wall: rounded, its sides not quite straight, its edges broken by the shoots grown since. What waves along it comes round to where it began, so that the next piece goes on, mirrored or not"""
    k.box(0, 0, -.18, w, .40, 0, P, lm=10, skip='y'); k.box(0, .40, -.21, w, .46, .03, CO, lm=8); g = np.random.default_rng(9); b, z0 = .235, -.47
    S = np.array([(b - .03, 0), (b + .012, .80), (b - .015, 1.28), (b * .74, 1.49), (0, 1.55), (-b * .74, 1.49), (-b + .015, 1.28), (-b - .012, .80), (-b + .03, 0)]); m = len(S); o = nrm(np.gradient(S, axis=0)[:, ::-1] * [1, -1]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(S, axis=0).T))]; X = np.linspace(0, w, 12)
    wave = lambda x, c: .020 * np.sin(2 * np.pi * (2 * x / w + c * .31)) + .015 * np.sin(2 * np.pi * (5 * x / w + c * .47)); R = np.array([[S[c] + o[c] * wave(x, c) * (0 < c < m - 1) for c in range(m)] for x in X]); V = np.stack([np.repeat(X, m), R[..., 1].ravel(), z0 + R[..., 0].ravel()], 1); n = np.tile(np.stack([0 * o[:, 0], o[:, 1], o[:, 0]], 1), (len(X), 1))
    k.add(V, n, np.stack([np.repeat(X, m), np.tile(s, len(X))], 1), [t for a in range(len(X) - 1) for c in range(m - 1) for q in [a * m + c] for t in ((q, q + m, q + m + 1), (q, q + m + 1, q + 1))], 'hedge')
    for x, d in ((0, -1), (w, 1)): e = np.c_[np.full(m, x), S[:, 1], z0 + S[:, 0]]; f = [(0, c, c + 1) for c in range(1, m - 1)]; k.add(e, np.tile((d, 0, 0), (m, 1)), np.c_[S[:, 0], S[:, 1]], [t if d < 0 else t[::-1] for t in f], 'hedge')
    def shoots(n, y0, y1, z, r, up, out, size): e = g.choice([1., 1., -1.], n); x = (np.arange(n) + g.random(n)) / n * w; plants.cards(k, np.stack([x, g.uniform(y0, y1, n), z0 + e * z + g.uniform(-r, r, n)], 1), np.stack([g.normal(0, .35, n), np.full(n, up), e * out], 1), size, 'fine', g, '#a9bd8b')
    shoots(64, 1.42, 1.52, b - .05, .02, .9, 1., .25); shoots(28, 1.52, 1.57, 0, .14, 1., .1, .25); shoots(42, .55, 1.40, b - .005, .01, .25, 1., .23)
@mod('w_gate', 'wall', w=3.4, gate=1, open=1)
def wl(k, w, h):
    """two leaves of iron between pillars: sheet below, bars above"""
    c = 'sht#41594f'; b_ = 'bar#41594f'; [pillar(k, x, 2.14, .40, .06, P, d=.34) for x in (0, w - .40)]; z = -.14
    for a, b in ((.41, 1.69), (1.71, 2.99)):
        flat(k, a, .06, b, 1.16, z, c, lm=8); k.box(a + .06, .16, z, b - .06, 1.06, z + .012, 'mt#41594f', lm=0, skip='z'); upright(k, np.linspace(a + .02, b - .02, 11), 1.16, 2.06, z, .009, b_); level(k, a, b, [.08, 1.16, 1.30, 1.98], z + .004, .020, b_); upright(k, [a + .02, b - .02], .06, 2.1, z + .004, .024, b_)
    k.box(1.62, .95, z + .01, 1.78, 1.12, z + .05, 'mt#2a2c2c', lm=0, skip='z'); k.quad((.4, .004, .06), (3., .004, .06), (3., .004, -.34), (.4, .004, -.34), 'pave#b8b0a4', lm=6)
@mod('w_bars', 'wall', w=3.4, gate=1, open=1)
def wl(k, w, h):
    """two thin leaves of iron hung in a gap of the wall itself, no pillars of their own: sheet to the knee, bars above, all of it gone to rust (the forsaken embassy's on Kim Mã, 11/10/2014)"""
    z = -.12; k.quad((0, .004, .06), (w, .004, .06), (w, .004, -.34), (0, .004, -.34), 'pave#b0a894', lm=6)
    for a, b in ((.04, w / 2 - .01), (w / 2 + .01, w - .04)): flat(k, a, .06, b, .72, z, 'sht#7c5a41', lm=8); upright(k, np.linspace(a + .02, b - .02, 9), .72, 2.12, z, .008, 'bar#6f4f39'); level(k, a, b, [.08, .72, 1.42, 2.06], z, .013, 'bar#6f4f39')
@mod('w_gate2', 'wall', w=3.4, gate=1, open=1)
def wl(k, w, h):
    """sheet iron to the top, rust red, under a little roof of cement"""
    c = '#7d3b2c'; [pillar(k, x, 2.16, .34, .04, PO, d=.30) for x in (0, w - .34)]; z = -.12; k.box(-.10, 2.30, -.52, w + .10, 2.38, .42, 'old#8f897c', lm=10); k.box(.34, 2.16, -.2, w - .34, 2.30, -.04, 'old#a39e93', lm=8, skip='xX')
    for a, b in ((.35, 1.69), (1.71, 3.05)): flat(k, a, .05, b, 2.14, z, 'sht' + c, lm=8); [k.box(p, q, z, r, s, z + .014, 'mt' + c, lm=0, skip='z') for p, q, r, s in ((a + .08, .16, (a + b) / 2 - .04, .95), ((a + b) / 2 + .04, .16, b - .08, .95), (a + .08, 1.08, (a + b) / 2 - .04, 2.02), ((a + b) / 2 + .04, 1.08, b - .08, 2.02))]
    k.box(1.60, .95, z + .01, 1.68, 1.12, z + .05, 'mt#22201e', lm=0, skip='z'); face(k, 2.4, 1.35, 2.85, 1.65, z + .017, 'mark' + c, 0, cell('marks', 6, .02, .3, .98, .95)); k.quad((.34, .004, .06), (3.06, .004, .06), (3.06, .004, -.34), (.34, .004, -.34), 'pave#b8b0a4', lm=6)
@mod('w_slide', 'wall', w=3.4, h=3.5, gate=1, open=1)
def wl(k, w, h):
    """a school's or an office's gate: yellow pillars with pointed heads, leaves of cream steel, the board on a frame high over them, blue, its words left out (Ba Đình and Cầu Giấy, 2015)"""
    for x in (0, w - .42):
        pier(k, x, 0, x + .42, 2.25, .06, P, -.34); k.quad((x + .42, 0, -.34), (x, 0, -.34), (x, 2.25, -.34), (x + .42, 2.25, -.34), P, lm=8); k.box(x - .04, 2.25, -.38, x + .46, 2.33, .10, WM, lm=0)
        with k.at(x + .21, 2.33, -.14, ry=45): k.lathe([(.27, 0), (.01, .30)], P, 4)
    c = '#d8d0b8'; z = -.12
    for a, b in ((.43, 1.69), (1.71, 2.97)): flat(k, a, .06, b, .92, z, 'sht' + c, lm=8); upright(k, np.linspace(a + .03, b - .03, 10), .92, 1.86, z + .01, .012, 'bar' + c); level(k, a, b, [.08, .92, 1.72], z + .014, .024, 'bar' + c); upright(k, [a + .02, b - .02], .06, 1.95, z + .012, .026, 'bar' + c)
    upright(k, [.30, w - .30], 2.3, 3.5, -.30, .03, 'bar#6a6c70'); k.box(.12, 2.72, -.30, w - .12, 3.46, -.20, 'pl#d9dde0', lm=8); k.box(.17, 2.77, -.20, w - .17, 3.41, -.185, 'pl#24549c', lm=8, skip='z'); face(k, .55, 2.90, w - .55, 2.95, -.182, 'pl#e6c24a', 0); k.quad((.42, .004, .1), (w - .42, .004, .1), (w - .42, .004, -.34), (.42, .004, -.34), 'pave#b8b0a4', lm=6)
@mod('w_door', 'wall', w=3.4, gate=1)
def wl(k, w, h):
    """a small iron door in a wall, a slab over it, the blue plate of its number left blank"""
    flat(k, 0, 0, w, h - .07, 0, PO, [(1.15, 0, 2.05, 1.98)]); reveal(k, 1.15, 0, 2.05, 1.98, 0, .12, P, 'pave#b8a898'); coping(k, 0, 1.0, h, .07, .04, .18); coping(k, 2.2, w, h, .07, .04, .18); k.box(.95, h - .10, -.19, 2.25, h, .46, 'old#8f897c', lm=10); ends(k, w, h - .07); z = -.10; c = '#5d7a86'
    flat(k, 1.15, .03, 2.05, 1.98, z, 'pl' + c, lm=8); [k.box(p, q, z, r, s, z + .014, 'pl' + c, lm=0, skip='z') for p, q, r, s in ((1.22, .12, 1.98, .86), (1.22, .96, 1.57, 1.88), (1.63, .96, 1.98, 1.88))]; k.box(1.18, .92, z + .01, 1.24, 1.06, z + .05, 'mt#22201e', lm=0, skip='z'); k.box(2.22, 1.62, 0, 2.40, 1.76, .012, 'pl#1f4f9c', lm=0, skip='z'); streak(k, 2.35, 3.25, 1.5, .9, 6, .003)
def eave(k, w, y, d=.72, drop=.30): awning(k, 0, w, y, d, drop, 'ngoi#f2917a', 'pine#8a6a52'); k.box(0, y - drop - .07, d - .05, w, y - drop + .005, d + .01, 'pl#e6dfcd', lm=0, skip='xXz')
@mod('v_win', 'floor', w=3.6, h=3.3, villa=1, inst=1)
def u(k, w, h):
    """a villa of the nineties, as they stand along Vạn Bảo: smooth cream paint, a window in dark wood with a grille before it, a cornice between the storeys"""
    q = (.85, .88, 2.75, 2.38); wall(k, w, h, [q], .16, P); sash(k, *q, -.16, 4, 'pl#4a3a30', 'gl#2c373c', bars=(.74,)); grille(k, *q, -.05, '#2a2d2d', .16, .75, .008); k.box(.72, .78, 0, 2.88, .88, .10, P, lm=0, skip='z'); k.box(.74, 2.38, 0, 2.86, 2.47, .16, P, lm=0, skip='z'); k.box(0, h - .16, 0, w, h, .09, P, lm=8, skip='xXz'); streak(k, .9, 1.7, .76, .6, 1)
@mod('v_eave', 'floor', w=3.6, h=3.3, villa=1, inst=1)
def u(k, w, h):
    """the same with a strip of red tiles out over the storey below"""
    q = (1.0, 1.0, 2.6, 2.42); wall(k, w, h, [q], .16, P); sash(k, *q, -.16, 3, 'pl#4a3a30', 'gl#2c373c', bars=(.74,)); grille(k, *q, -.05, '#2a2d2d', .16, .75, .008); eave(k, w, .30); k.box(.88, .90, 0, 2.72, 1.0, .10, P, lm=0, skip='z'); k.box(0, h - .12, 0, w, h, .07, P, lm=8, skip='xXz')
@mod('v_balc', 'floor', w=3.6, h=3.3, villa=1, inst=1)
def u(k, w, h):
    """a balcony behind a white rail, glazed doors in dark wood"""
    q = (.7, .02, 2.9, 2.40); wall(k, w, h, [q], .16, P); sash(k, *q, -.16, 4, 'pl#4a3a30', 'gl#2c373c', bars=(.30, .78)); face(k, q[0] + .06, q[1] + .08, q[2] - .06, .70, -.152, 'pl#5a4738', 0); slab(k, w, 1.05, .14); rail(k, w, 1.05, .95, 'bars', '#d9d6cc'); k.box(0, h - .12, 0, w, h, .07, P, lm=8, skip='xXz')
@mod('v_hall', 'ground', w=3.6, h=3.5, villa=1, shut=1)
def g(k, w, h):
    """its ground floor behind the garden wall: a broad door of dark wood and glass"""
    q = (.6, .12, 3.0, 2.62); wall(k, w, h, [q], .2, P); sash(k, *q, -.2, 4, 'pl#4a3528', 'gl#30383a', bars=(.34, .80)); face(k, q[0] + .06, q[1] + .08, q[2] - .06, .94, -.192, 'pl#5a4030', 0); k.box(.4, 0, 0, 3.2, .12, .7, 'old#a59f92', lm=8, skip='yz'); k.box(0, 0, 0, w, .34, .04, 'old#a39c8c', lm=8, skip='xXyz'); k.box(.45, 2.62, 0, 3.15, 2.74, .5, P, lm=0, skip='z')
# ─── walls of the quarter round Vạn Bảo, as pictures of 2017 show them: villas, embassies, sports grounds, a works site ───
TILE = 'ngoi#f2917a'
def hat(k, x0, x1, z0, z1, y, up, mat=TILE, over=.07):
    """a small roof of tiles with four slopes on a pillar"""
    a, b, c, d, m, e = x0 - over, x1 + over, z0 - over, z1 + over, (x0 + x1) / 2, (z0 + z1) / 2; p = [(a, y, d), (b, y, d), (b, y, c), (a, y, c)]
    for i in range(4): u, v = p[i], p[(i + 1) % 4]; skin(k, [u, v, (m, y + up, e)], None, ((u[0] + v[0]) * 4 - 7 * m, y + 9, (u[2] + v[2]) * 4 - 7 * e), mat, 4)
    k.quad(p[3], p[2], p[1], p[0], 'mt#6f4a40', lm=0)
def tiled(k, x0, x1, y, up, f=.17, b=-.31, mat=TILE):
    """a coping of tiles with two slopes, its ridge along the wall"""
    m = (f + b) / 2; k.quad((x0, y, f), (x1, y, f), (x1, y + up, m), (x0, y + up, m), mat, lm=10); k.quad((x1, y, b), (x0, y, b), (x0, y + up, m), (x1, y + up, m), mat, lm=6); k.quad((x0, y - .03, 0), (x1, y - .03, 0), (x1, y, f), (x0, y, f), 'mt#7a5a4e', lm=0); level(k, x0, x1, [y + up], m, .03, 'bar#8f4638')
@mod('w_villa', 'wall', w=3.4, h=2.72)
def wl(k, w, h):
    """round the villas: cream pillars under hats of red tile, between them black iron before black sheet on a foot of plaster"""
    flat(k, .3, 0, w, .60, 0, PO); k.box(0, .60, -.17, w, .68, .05, P, lm=8, skip='xX'); face(k, .46, .68, w, 2.02, -.09, 'pl#2c3335', 10); b_ = 'bar#1d2224'; X = np.arange(.58, w - .02, .142); upright(k, X, .68, 2.22, -.03, .010, b_); level(k, .46, w, [.80, 1.62, 2.02], -.026, .015, b_); bars(k, [(x, 2.22, -.03) for x in X], [(x, 2.31, -.03) for x in X], .017, b_)
    pier(k, 0, 0, .46, 2.30, .08, P, -.30); k.quad((.46, 0, -.30), (0, 0, -.30), (0, 2.30, -.30), (.46, 2.30, -.30), P, lm=6)
    for a, b, e in ((0, .16, .03), (1.98, 2.04, .025), (2.30, 2.38, .05)): k.box(-e, a, -.30 - e, .46 + e, b, .08 + e, P, lm=0, skip='')
    hat(k, 0, .46, -.30, .08, 2.38, .27); streak(k, .9, 2.4, .60, .5, 5, .003)
@mod('w_tiled', 'wall', w=3.4, h=2.55)
def wl(k, w, h):
    """a garden wall of cream plaster under a coping of red tiles, short black spikes over it"""
    flat(k, 0, .34, w, 1.78, 0, PO); k.box(0, 0, 0, w, .34, .035, 'old#97907f', lm=10, skip='yzxX'); pier(k, 0, .34, .40, 1.78, .05, PO); tiled(k, 0, w, 1.78, .26); ends(k, w, 1.78); X = np.arange(.10, w - .02, .16); upright(k, X, 1.98, 2.48, -.07, .009, 'bar#1d2224'); level(k, 0, w, [2.12, 2.40], -.066, .013, 'bar#1d2224'); streak(k, 1.5, 2.5, 1.62, .6, 6, .003)
@mod('w_slats', 'wall', w=3.4, h=4.6)
def wl(k, w, h):
    """an embassy's: smooth pale panels twice a man's height and more, above the first metre a row of upright slats before a wall, a flat band along the top"""
    k.quad((0, 0, 0), (w, 0, 0), (w, 1.15, 0), (0, 1.15, 0), P, lm=14); k.box(0, 1.15, -.16, w, 1.22, .0, P, lm=0, skip='xXz'); k.quad((0, 1.22, -.16), (w, 1.22, -.16), (w, h - .42, -.16), (0, h - .42, -.16), 'concrete#b9b6ad', lm=14); k.box(0, h - .42, -.16, w, h, .02, P, lm=10, skip='xXz'); k.quad((w, 0, -.17), (0, 0, -.17), (0, h, -.17), (w, h, -.17), P, lm=4)
    for x in np.arange(.045, w - .05, .1705): k.quad((x, 1.22, 0), (x + .085, 1.22, 0), (x + .085, h - .42, 0), (x, h - .42, 0), P, lm=8); k.quad((x, 1.22, -.16), (x, 1.22, 0), (x, h - .42, 0), (x, h - .42, -.16), P, lm=0); k.quad((x + .085, 1.22, 0), (x + .085, 1.22, -.16), (x + .085, h - .42, -.16), (x + .085, h - .42, 0), P, lm=0)
    k.box(-.012, 0, 0, .012, 1.15, .004, 'mt#77756d', lm=0, skip='z')
@mod('w_court', 'wall', w=3.4, h=6.4, open=1)
def wl(k, w, h):
    """round tennis courts: sheet up to over one's head, above it a net on tall posts"""
    for i, (a, b, z, s) in enumerate(((0, 1.14, 0, 0), (1.12, 2.28, .012, .02), (2.26, w, 0, 0))): k.quad((a, .05 + s, z), (b, .05, z), (b, 2.40 - s, z), (a, 2.40, z), 'painttin', lm=10); k.quad((b, .05, z - .006), (a, .05 + s, z - .006), (a, 2.40, z - .006), (b, 2.40 - s, z - .006), 'painttin', lm=6)
    k.box(0, 0, -.10, w, .10, .02, 'old#8f897c', lm=8, skip='xXz'); level(k, 0, w, [2.40], .0, .022, 'bar#4c5a54'); k.box(.02, 0, -.09, .09, h, -.02, 'mt#5b6a64', lm=0, skip='yY'); n = 'bar#31463d'; upright(k, np.arange(.30, w, .283), 2.42, h - .05, -.055, .0045, n); level(k, 0, w, np.arange(2.70, h - .1, .30), -.055, .0045, n); level(k, 0, w, [2.55, 4.4, h - .05], -.055, .012, n)
@mod('w_hoard', 'wall', w=3.4, h=3.1)
def wl(k, w, h):
    """a printed hoarding round a works site: towers to come before a pale sky, the builders' words left out, black and yellow stripes along its foot"""
    z = .0; q = lambda x0, y0, x1, y1, c, e=0.: k.quad((x0, y0, z + e), (x1, y0, z + e), (x1, y1, z + e), (x0, y1, z + e), 'pl' + c, lm=0 if e else 12)
    q(0, .42, w, h - .04, '#a9cbe0'); q(0, .42, w, 1.02, '#4f7f4c', .002); q(0, 1.55, w, 2.0, '#c4dcea', .002); g = np.random.default_rng(8)
    for x0, x1, y1, c in ((.20, .62, 2.52, '#dfe6ea'), (.66, .98, 2.10, '#b9c9d4'), (1.04, 1.52, 2.72, '#e8ecee'), (1.60, 1.90, 1.86, '#c7d4dc')):
        q(x0, .96, x1, y1, c, .004); [q(x0 + .04, y, x1 - .04, y + .035, '#7f9db4', .006) for y in np.arange(1.10, y1 - .08, .105)]
    for x in np.arange(.06, 2.1, .23): s = g.uniform(.07, .13); q(x, .80, x + 2 * s, .90 + 1.6 * s, ('#3c6a3a', '#5d8f4f')[int(x * 10) % 2], .008)
    q(2.16, .42, w, h - .04, '#f1f2f1', .009); q(2.30, 2.35, 2.92, 2.62, '#1f5f9f', .011); [q(2.30, y, 2.30 + l, y + .045, '#7d8b96', .011) for y, l in ((2.05, .92), (1.93, .80), (1.81, .88), (1.35, .55), (1.23, .70))]; q(2.30, 1.48, 3.22, 1.66, '#c93a35', .011)
    q(0, 0, w, .42, '#1f2020'); n = 9; s = w / n
    for i in range(n): k.quad((i * s, .02, .004), (i * s + s * .5, .02, .004), (min(w, i * s + s * .95), .40, .004), (i * s + s * .45, .40, .004), 'pl#e3b321', lm=0)
    k.box(0, h - .04, -.05, w, h, .02, 'mt#8b9194', lm=0, skip='xX'); k.quad((w, 0, -.03), (0, 0, -.03), (0, h - .04, -.03), (w, h - .04, -.03), 'mt#9aa0a2', lm=4); [k.box(x, 0, -.09, x + .05, h - .04, -.03, 'mt#5a5f60', lm=0, skip='yYZ') for x in (.4, 2.1)]
@mod('w_rubble', 'wall', w=3.4, h=1.75, open=1)
def wl(k, w, h):
    """a knee-high wall of rough stones with a railing on it: along a slope, round a park"""
    y1 = .72; k.quad((0, 0, 0), (w, 0, 0), (w, y1, 0), (0, y1, 0), 'old#8b867b', lm=10); k.quad((w, 0, -.32), (0, 0, -.32), (0, y1, -.32), (w, y1, -.32), 'old#8b867b', lm=6); k.box(0, y1, -.36, w, y1 + .09, .04, 'old#a7a195', lm=8, skip='xX'); g = np.random.default_rng(12); nx, ny = 8, 3; X = np.array([[(i + .35 * (j % 2) * (0 < i < nx)) * w / nx + (g.normal(0, .06) if 0 < i < nx else 0) for i in range(nx + 1)] for j in range(ny + 1)]); Y = np.array([[j * y1 / ny + (g.normal(0, .040) if 0 < j < ny else 0) for i in range(nx + 1)] for j in range(ny + 1)])
    for j in range(ny):
        for i in range(nx):
            c = np.array([[X[j, i], Y[j, i]], [X[j, i + 1], Y[j, i + 1]], [X[j + 1, i + 1], Y[j + 1, i + 1]], [X[j + 1, i], Y[j + 1, i]]]); m = c.mean(0); c = m + (c - m) * .86; k.quad(*[(x, max(.01, y), .018) for x, y in c], ('concrete#c2bdb0', 'concrete#aaa69b', 'concrete#d6d0c2', 'concrete#bfb2a2')[int(g.integers(4))], lm=0)
    b_ = 'bar#3f6a58'; upright(k, np.arange(.10, w - .02, .15), y1 + .09, h - .10, -.16, .009, b_); level(k, 0, w, [y1 + .22, h - .10], -.156, .016, b_); k.box(.0, y1 + .09, -.19, .05, h, -.13, 'mt#3f6a58', lm=0, skip='y')
@mod('w_rings', 'wall', w=2.35, h=.52, open=1)
def wl(k, w, h):
    """the railing on the stone of Kim Mã's wall (laid out squarely from the lower road, 4/2017): between square posts panels of thin iron, rings under the top rail an arm's length apart, below them two close rows of rings, a bar in the middle"""
    I, a, b = 'bar#73787e', .115, w - .068; k.box(0, 0, -.0225, .045, h, .0225, 'mt#868c93', lm=4, skip='y'); y0, y1, y2 = .085, .37, .50; upright(k, [a, (a + b) / 2, b], 0, y2, 0, .008, I); level(k, a, b, [y0, y1, y2], 0, .007, I); level(k, .045, a, [y0, y1], 0, .006, I); level(k, b, w, [y0, y1], 0, .006, I)
    def ring(cx, cy, r, n=9, t=.0055):
        q = np.linspace(0, 2 * np.pi, n + 1); [k.quad(*[(cx + (r + d) * math.cos(u), cy + (r + d) * math.sin(u), 0) for u, d in ((q[i], -t), (q[i], t), (q[i + 1], t), (q[i + 1], -t))], I, lm=0) for i in range(n)]
    n = 17; s = (b - a) / n; H = (y1 - y0) / 2
    for i in range(n): [ring(a + s * (i + .5), y0 + H * (j + .5), .062) for j in (0, 1)]
    for i in range(5): ring(a + (b - a) * (i + .5) / 5, (y1 + y2) / 2, .060)
# ─── a building going up ───
# The city of 2013 stood full of them: a raw frame of concrete, floor over floor, wrapped in green net on steel scaffolding from the third floor up, bricked in from below. Nothing glazed, nothing lit but a bulb.
RAW = 'concrete#dcd8ce'; NW, NH = 4.3, 3.4
def raw(k, w, h, deep=6.):
    """one bay of a floor: the slab over it with its beam, a column at its left, another behind, dark at the back"""
    k.box(0, h - .16, -deep, w, h, .06, RAW, lm=8, skip='xXzY'); k.box(0, h - .52, -.34, w, h - .16, -.04, RAW, lm=8, skip='xXY'); k.box(0, 0, -.44, .42, h - .52, -.02, RAW, lm=8, skip='yY'); k.box(1.7, 0, -4.4, 2.1, h - .16, -4., RAW, lm=4, skip='yYz'); face(k, 0, 0, w, h - .16, -deep, 'mt#c9c4b8', 4); k.quad((0, .003, -.02), (w, .003, -.02), (w, .003, -deep), (0, .003, -deep), 'old#8a867c', lm=6)
def props(k, X, h, z): upright(k, X, 0, h, z, .028, 'bar#9a5a38'); [k.box(x - .09, h - .02, z - .4, x + .09, h + .06, z + .4, 'pine#8a6a48', lm=0) for x in X]
@mod('b_frame', 'floor', w=NW, h=NH, site=1)
def b(k, w, h):
    raw(k, w, h); props(k, (1.1, 2.3, 3.5), h - .24, -1.5); level(k, .42, w, [.55, 1.05], .0, .022, 'bar#a88a5a'); g = np.random.default_rng(3); k.box(2.6, 0, -2.9, 3.9, .34, -2.2, 'pine#9a7a52', lm=6, skip='y')
    for x, d in ((1.6, .9), (2.9, 1.3)): Y = np.linspace(h - .16, h - .16 - d, 4); X = x + .10 * np.sin(np.arange(4) * 1.4); bars(k, np.stack([X[:-1], Y[:-1], np.full(3, -.9)], 1), np.stack([X[1:], Y[1:], np.full(3, -.9)], 1), .012, 'bar#1c1d1f')
    k.box(2.86, h - .16 - 1.42, -.94, 2.94, h - .16 - 1.30, -.86, 'lit#fff0d0', lm=0)
@mod('b_net', 'floor', w=NW, h=NH, site=1)
def b(k, w, h):
    """behind scaffolding and a green net, patched and dusty, tied at every floor and hollow between: where a slab lies behind it, it shows lighter"""
    k.box(0, h - .16, -3., w, h, .06, RAW, lm=6, skip='xXzY'); k.box(0, 0, -.44, .42, h - .16, -.02, RAW, lm=6, skip='yYz'); face(k, 0, 0, w, h - .16, -3., 'mt#3a3835', 3); c = 'bar#b08a3a'; X = np.array([.1, 1.52, 2.94, 4.2]); upright(k, X, 0, h, .34, .024, c); upright(k, X, 0, h, 1.12, .024, c); level(k, 0, w, [.02, 1.68], 1.14, .02, c); k.box(0, 1.62, .36, w, 1.66, 1.10, 'pine#8a6f4c', lm=6, skip='xX')
    # the net: four widths of it side by side, each of its own age; lighter where a slab lies behind, hollow between the floors
    for i, (a, b, c_) in enumerate(((0, 1.12, .62), (1.06, 2.2, .84), (2.14, 3.3, .70), (3.24, w, .55))):
        for v0, v1, q in ((0, .07, 1.35), (.07, .90, 1.), (.90, 1., 1.42)):
            U, V = np.meshgrid(np.linspace(a, b, 5), np.linspace(v0, v1, 4 if v1 - v0 > .5 else 2)); Z = 1.20 + .02 * (i % 2) + np.sin(np.pi * V) ** .7 * (.07 + .09 * np.sin((U - a) / (b - a) * np.pi)) + .025 * np.sin(U * 21 + i) * np.sin(np.pi * V); e = min(1., c_ * q); k.net(np.stack([U, V * h, Z], -1), 'paintnet#' + ''.join('%02x' % int(255 * min(1, e * t) ** (1 / 2.2)) for t in (1., 1., .95)), lm=10)
    skin(k, [(2.6, .9, 1.40), (3.15, .85, 1.40), (3.2, 2.2, 1.41), (2.65, 2.25, 1.41)], None, (2.9, 1.6, 9), 'paintnet#e9f0ea', 8); skin(k, [(.55, 2.0, 1.40), (1.0, 2.1, 1.41), (.85, 2.75, 1.40)], None, (.8, 2.3, 9), 'mt#24241f', 0)
@mod('b_brick', 'floor', w=NW, h=NH, site=1)
def b(k, w, h):
    """bricked in, not yet plastered: holes for the windows, the frame left grey"""
    k.box(0, h - .52, -.3, w, h, .05, RAW, lm=8, skip='xXz'); k.box(0, 0, -.3, .42, h - .52, .03, RAW, lm=8, skip='yYz'); q = (1.35, .92, 3.15, 2.42); flat(k, .42, 0, w, h - .52, -.03, 'brick#d9b9a8', [q]); reveal(k, *q, -.03, .22, 'brick#b89a8c'); face(k, q[0], q[1], q[2], q[3], -2.4, 'mt#2b2a28', 3); k.box(1.15, 2.42, -.05, 3.35, 2.56, .0, RAW, lm=0, skip='z'); g = np.random.default_rng(6)
    for x, y, a, b in ((.75, 1.9, .28, .5), (3.75, .6, .3, .4)): t = np.linspace(0, 2 * np.pi, 9)[:-1]; skin(k, [(x + a * math.cos(s) * r, y + b * math.sin(s) * r, -.026) for s, r in zip(t, 1 + .25 * g.normal(size=8))], None, (x, y, 9), 'old#a39e93', 8)
    level(k, 1.35, 3.15, [1.45], -.10, .022, 'bar#a88a5a'); [face(k, x, y, x + .1, y + .09, -.027, 'mt#201d1b', 0) for x, y in ((.62, 1.15), (3.5, 1.15), (.62, 2.3), (3.5, 2.3))]
def holed(k, w, h, q):
    """walls poured with the frame: the marks of the forms, a square hole to a bay, the slab's edge a hand further out"""
    C1 = 'concrete#d6d2c8'; flat(k, 0, 0, w, h, 0, C1, [q]); reveal(k, *q, 0, .34, C1); a, b, c, d = q; k.quad((a, b, -.34), (c, b, -.34), (c, b, -4.), (a, b, -4.), 'old#8a867c', lm=4); k.quad((a, d, -4.), (c, d, -4.), (c, d, -.34), (a, d, -.34), 'concrete#9a968c', lm=4); face(k, a - .6, b - .4, c + .6, d + .4, -4., 'mt#8f8b80', 3)
    k.box(0, h - .10, 0, w, h, .035, C1, lm=0, skip='xXz'); [k.box(0, y, 0, w, y + .012, .006, 'old#a39e92', lm=0, skip='xXz') for y in (.62, 1.24)]; streak(k, a + .1, c - .2, b, .5, 2, .004)
@mod('b_hole', 'floor', w=3.1, h=NH, site=1)
def b(k, w, h): holed(k, w, h, (.52, .55, 2.58, 2.72))
@mod('b_hall', 'ground', w=6.2, h=4.6, site=1, shut=1)
def b(k, w, h):
    """the storeys at the foot of such a tower: wide openings between piers"""
    holed(k, w, h, (.6, .9, 5.6, 3.7)); k.box(0, 0, 0, .5, h, .16, 'concrete#d6d2c8', lm=8, skip='yYz')
@mod('b_foot', 'ground', w=NW, h=4.0, site=1, shut=1)
def b(k, w, h):
    """at the foot: steel for the next floor, form boards, sacks, a heap of sand"""
    raw(k, w, h, 7.); props(k, (1.5, 3.4), h - .24, -2.4); k.quad((0, .004, 1.2), (w, .004, 1.2), (w, .004, -.02), (0, .004, -.02), 'old#8f897c', lm=6)
    for i, (y, z) in enumerate(((.06, -.9), (.06, -.72), (.13, -.81))): bars(k, [(.6 + .05 * i, y + .02 * j, z + .05 * (j % 3)) for j in range(4)], [(w + .0, y + .02 * j, z + .05 * (j % 3)) for j in range(4)], .014, 'bar#7a4a30', (0, 1., .6))
    k.box(2.5, 0, -2., 3.9, .62, -1.3, 'pine#a88454', lm=8, skip='y'); [k.box(2.5, y, -1.31, 3.9, y + .012, -1.29, 'mt#5a4630', lm=0) for y in (.12, .26, .40, .52)]; [k.box(.62 + .44 * (i % 3) + .1 * (i // 3), .16 * (i // 3), -1.95, 1.03 + .44 * (i % 3) + .1 * (i // 3), .16 * (i // 3) + .15, -1.4, 'mt#b9b2a2', lm=0, skip='y') for i in range(6)]
    with k.at(3.2, 0, -3.4): k.lathe([(1.0, 0), (.75, .32), (.25, .68), (.02, .74)], 'old#c2b08a', 9)
@mod('b_top', 'top', w=NW, site=1)
def t(k, w, h):
    """the slab poured last, the steel of the next columns standing out of it"""
    k.box(0, 0, -.5, w, .40, .06, RAW, lm=8, skip='xXyz'); [upright(k, x + np.array([.05, .16, .27, .37]), .40, 1.45 + .12 * (x > 1), z, .012, 'bar#6f452e') for x, z in ((0, -.08), (0, -.36))]; level(k, .02, .42, [.62, .82, 1.02], -.05, .008, 'bar#6f452e'); level(k, 0, w, [.95, 1.4], .02, .02, 'bar#a88a5a'); upright(k, [1.45, 2.9], .40, 1.42, .0, .022, 'bar#a88a5a')
# ─── the blocks of flats of the seventies and eighties (khu tập thể) ───
# Four and five storeys of concrete panels, a bay of 3 to 3.3 m, a storey of 3.2 (32 Vạn Bảo, measured). Every balcony has been built out by its own household: a cage woven like bricks on brackets of angle iron,
# tin on top, a box of sheet with sliding panes, a tank inside; the walls between ochre or lime, patched with bare cement (photographed in 2008).
KW, KH = 3.3, 3.2
def panels(k, w, h, holes=(), mat=PO): wall(k, w, h, holes, .14, mat); k.box(0, -.02, 0, w, .035, .012, 'old#8c8679', lm=0, skip='xXz'); k.box(-.012, 0, 0, .012, h, .010, 'old#8c8679', lm=0, skip='yYz')
def brackets(k, X, y, d, c='#5a4638'): [bars(k, [(x, y - .02, .0), (x, y - .55, .02)], [(x, y - .02, d), (x, y - .04, d * .92)], .018, 'bar' + c, (1., .3, .2)) for x in X]
def woven(k, x0, x1, y0, y1, d, c, dx=.33, dy=.165, r=.007):
    """bars laid like the joints of a brick wall: long ones level, short ones upright, staggered from row to row"""
    m = 'bar' + c; Y = np.arange(y0, y1 + .01, dy); level(k, x0, x1, Y, d, r, m); A, B = [], []
    for j in range(len(Y) - 1): X = np.arange(x0 + (.5 * dx if j % 2 else 0) + .01, x1, dx); A += [(x, Y[j], d) for x in X]; B += [(x, Y[j + 1], d) for x in X]
    bars(k, A, B, r, m)
    for x, s in ((x0, -1.), (x1, 1.)): Z = np.arange(.16, d, .36); out(k, [x] * len(Y[::2]), Y[::2], 0, d, r, m, (s, .3, 0)); bars(k, [(x, y0, z) for z in Z], [(x, y1, z) for z in Z], r, m, (s, 0, 0))
@mod('k_cage', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    a, b = (.3, .75, 1.3, 2.2), (1.7, .0, 2.6, 2.25); panels(k, w, h, [a, b]); sash(k, *a, -.14, 2, 'pl#7d8f86', 'gl#2b3334', bars=(.5,)); sash(k, *b, -.14, 1, 'pl#7d8f86', 'gl#2b3334', bars=(.5,)); k.box(0, -.08, 0, w, .0, 1.30, 'old#8f897c', lm=8, skip='z'); brackets(k, (.15, 1.65, 3.15), -.06, 1.25); k.box(0, 0, 1.24, w, .30, 1.28, 'tin#8a7a68', lm=8, skip='y'); woven(k, .01, w - .01, .30, 2.62, 1.27, '#7a5644'); awning(k, -.03, w + .03, 2.98, 1.62, .36, 'tin#6f5c4c'); clothes(k, .2, 3.1, 2.42, .85, 6, 51); k.box(2.2, .02, .45, 3.1, .85, 1.05, 'pl#6f8fa8', lm=0, skip='y'); pots(k, .2, 1.4, .02, 1.05, 2, 52, .6)
@mod('k_cage2', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    """a square mesh before the window, once green, a sheet over it, the unit hung under"""
    a = (.55, .85, 2.35, 2.25); panels(k, w, h, [a]); sash(k, *a, -.14, 3, 'pl#c9c4b0', 'gl#30383a', bars=(.68,)); c = '#4f8f76'; k.box(.35, .56, 0, 2.55, .62, .62, 'tin#8d9a92', lm=0, skip='z'); upright(k, np.arange(.37, 2.55, .155), .62, 2.40, .60, .007, 'bar' + c); level(k, .36, 2.54, np.arange(.66, 2.41, .205), .60, .007, 'bar' + c)
    for x, s in ((.37, -1.), (2.53, 1.)): bars(k, [(x, .62, z) for z in (.2, .4)], [(x, 2.4, z) for z in (.2, .4)], .007, 'bar' + c, (s, 0, 0)); Y = np.arange(.66, 2.41, .41); out(k, [x] * len(Y), Y, 0, .6, .007, 'bar' + c, (s, .3, 0))
    awning(k, .25, 2.65, 2.62, .85, .20, 'tin#4f7f8f'); clothes(k, .5, 2.4, 2.2, .42, 3, 57); ac(k, 2.75, .02); pots(k, .45, 1.5, .62, .42, 2, 58, .4); streak(k, .3, 2.6, .55, .5, 0); k.quad((2.72, 1.5, .003), (3.2, 1.45, .003), (3.25, 2.5, .003), (2.8, 2.6, .003), 'concrete#c4bfb2', lm=8)
@mod('k_tin', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    """the balcony become a room: a box of grey sheet on brackets, a row of sliding panes"""
    q = (.35, 1.0, 2.95, 2.1); D = 1.30; k.box(0, -.1, 0, w, 0, D, 'old#8f897c', lm=8, skip='zY'); brackets(k, (.12, 1.65, 3.18), -.08, 1.2); flat(k, 0, 0, w, h - .12, D, 'tin#8d9a9c', [q], 10); face(k, *q, D - .05, 'gl#39454a', 5); [k.box(x, 1.0, D - .04, x + .05, 2.1, D + .03, 'pl#d9dcd8', lm=0, skip='yYz') for x in (.33, 1.17, 2.04, 2.92)]; [k.box(.33, y, D - .04, 2.97, y + .05, D + .03, 'pl#d9dcd8', lm=0, skip='xXz') for y in (.96, 2.08)]
    [k.quad(*(((x, 0, 0), (x, 0, D), (x, h - .12, D), (x, h - .12, 0)) if x < 1 else ((x, 0, D), (x, 0, 0), (x, h - .12, 0), (x, h - .12, D))), 'tin#7f8c90', lm=8) for x in (0, w)]; awning(k, -.05, w + .05, h - .06, 1.75, .24, 'tin#8a4038'); flat(k, 1.9, .10, 3.15, .90, D + .008, 'tin#7a93a0', (), 10); ac(k, 1.0, .22, D); face(k, 0, h - .1, w, h, 0, PO, 0)
@mod('k_open', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    """as it was built: a balcony behind its breast of cement, washing across it"""
    wall(k, w, h, [(.25, .0, 3.05, 2.75)], 1.1, PO); a, b = (.5, .0, 1.35, 2.15), (1.7, .85, 2.8, 2.1); flat(k, .25, 0, 3.05, 2.75, -1.1, P, [a, b]); sash(k, *a, -1.18, 1, 'pl#5f7f70', 'pl#4f6c60', bars=(.5,)); sash(k, *b, -1.18, 2, 'pl#5f7f70', 'gl#2b3334'); flat(k, .25, 0, 3.05, .82, 0, 'old#c9c2b2'); k.quad((3.05, 0, -.12), (.25, 0, -.12), (.25, .82, -.12), (3.05, .82, -.12), 'limefresh#c9c2b2', lm=6); k.box(.2, .82, -.16, 3.1, .90, .05, 'old#a59f92', lm=0, skip='z'); clothes(k, .4, 2.95, 2.45, -.25, 6, 61); pots(k, .4, 1.4, .90, -.05, 2, 62, .4)
@mod('k_win', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    """a panel with its window, a grille that bellies out for the flower pots, cement where a leak was mended"""
    a = (.95, .85, 2.35, 2.25); panels(k, w, h, [a]); sash(k, *a, -.14, 3, 'pl#6f8f7a', 'gl#2b3334', bars=(.66,)); hood(k, .8, 2.5, 2.34, .5); X = np.linspace(.98, 2.32, 10); c = 'bar#8a8f8a'; bars(k, [(x, 2.25, .03) for x in X], [(x, 1.35, .05) for x in X], .007, c); bars(k, [(x, 1.35, .05) for x in X], [(x, .92, .32) for x in X], .007, c); level(k, .96, 2.34, [2.22, 1.8, 1.36], .05, .010, c); level(k, .96, 2.34, [.92], .32, .011, c); k.quad((.96, .85, .0), (2.34, .85, .0), (2.34, .92, .32), (.96, .92, .32), 'sht#8a8f8a', lm=0); pots(k, 1.05, 2.3, .87, .16, 3, 66, .32); k.quad((.1, .2, .003), (.72, .12, .003), (.68, 1.5, .003), (.16, 1.3, .003), 'concrete#c4bfb2', lm=8); upright(k, [3.08], 0, h, .05, .04, 'bar#b9b4a6'); streak(k, .9, 2.4, .78, .75, 0)
@mod('k_gallery', 'floor', w=KW, h=KH, slab=1)
def u(k, w, h):
    """the gallery side: a long balcony past the doors, its rail of upright slats of cement"""
    flat(k, 0, 0, w, h, -1.5, 'limefresh#e3cf96', (), 10); k.quad((0, h - .14, 0), (0, h - .14, -1.5), (w, h - .14, -1.5), (w, h - .14, 0), 'limefresh#e6e2d6', lm=8); k.quad((0, 0, 0), (w, 0, 0), (w, 0, -1.5), (0, 0, -1.5), 'old#a8765f', lm=8); k.box(0, h - .30, -.16, w, h, .0, P, lm=8, skip='xXzY'); k.box(0, .0, -.16, w, .12, .0, P, lm=8, skip='xXzy'); k.box(0, .88, -.18, w, .98, .02, P, lm=8, skip='xXz'); [k.box(x, .12, -.13, x + .10, .88, -.03, P, lm=0, skip='yYz') for x in np.arange(.30, w - .05, .24)]; pier(k, 0, 0, .24, h, .02, P, -.2)
    for x, y, a, b, c, n in ((.6, .0, .85, 2.1, '#8a4a34', 1), (1.9, .9, 1.0, 1.25, '#9a4a38', 2)): louvres(k, x, y, x + a, y + b, -1.485, c, n)
    clothes(k, .3, 2.0, 2.4, -.1, 3, 68); k.box(2.95, .0, -.6, 3.2, .45, -.25, 'pl#5a7f9a', lm=0, skip='yz')
@mod('k_kiosk', 'ground', trade='kiosk', late=.5, w=KW, h=KH + .1, slab=1)
def g(k, w, h):
    """a shop cut into the foot of the block"""
    wall(k, w, h, [(.2, .0, 3.1, 2.4)], .2, PO); room(k, .2, 3.1, 2.4, 1.9, '#b9b2a4', z=-.9); rack(k, .25, 1.65, .05, 2.3, -1.88, 0); rack(k, 1.65, 3.05, .05, 2.3, -1.88, 1); cabinet(k, .35, 2.1, -.45, .95, .15, 0); awning(k, -.05, w + .05, 2.72, 1.7, .42, 'cl#3a7a5a', z0=.02, val=.16); board(k, .12, 2.76, 2.50, 3.22, .02, '#c4161c', .05); stools(k, [(.55, .62), (1.1, .75), (2.5, .6), (2.95, .8)]); strung(k, .25, 3.05, 1.9, 2.38, .02, 0); ac(k, 2.92, 2.62)
@mod('k_door', 'ground', w=KW, h=KH + .1, slab=1, shut=1)
def g(k, w, h):
    a, b = (.4, .0, 1.35, 2.15), (1.8, .9, 2.9, 2.15); wall(k, w, h, [a, b], .14, PO); irondoor(k, *a, -.12, '#7f8f86'); sash(k, *b, -.14, 2, 'pl#7d8f86', 'gl#2b3334'); grille(k, *b, -.03, '#8f8a80', .13, .6); hood(k, .2, 3.1, 2.35, .6); k.box(0, 0, 0, w, .5, .02, 'old#8f897c', lm=8, skip='xXyz'); ac(k, 2.4, 2.5); meters(k, .05, 1.35, 0, 1); streak(k, 1.75, 2.95, .88, .38, 1)
@mod('k_shop', 'ground', trade='work', way=1, w=KW, h=KH + .1, slab=1, shut=1)
def g(k, w, h):
    """built out over the pavement in brick and tin, its shutter down"""
    D = 1.5; flat(k, 0, 0, w, 2.75, D, PO, [(.3, 0, 3.0, 2.3)], 10); [upwall(k, *(((x, 0, 0), (x, 0, D), (x, 2.75, D), (x, 2.95, 0)) if x < 1 else ((x, 0, D), (x, 0, 0), (x, 2.95, 0), (x, 2.75, D))), 'old' + CEM) for x in (0, w)]; roller(k, .3, 0, 3.0, 2.3, D - .10, '#9aa1a4'); k.quad((-.08, 2.72, D + .25), (w + .08, 2.72, D + .25), (w + .08, 3.02, 0), (-.08, 3.02, 0), 'tin#8a4a3a', lm=8); k.quad((-.08, 2.71, D + .25), (-.08, 3.01, 0), (w + .08, 3.01, 0), (w + .08, 2.71, D + .25), 'mt#6a645a', lm=4); face(k, 0, 2.9, w, h, 0, PO, 0); board(k, .3, 2.32, 3.0, 2.70, D, '#1c4fa0', .05); streak(k, 1.2, 2.2, 1.9, .95, 5, D - .09, 'mark#9aa1a4')
# ─── schools, hospitals, offices of state, villas ───
# Orange yellow with cream mouldings; woodwork green or red brown in small panes, a slab over each window, units of the air conditioner under them; long galleries for schools (photographs of 2009 to 2016).
IW, IH = 3.6, 3.5; WM = 'limefresh#ece4cd'
@mod('i_win', 'floor', late=0.1, w=IW, h=IH, inst=1)
def u(k, w, h): q = (.65, .85, 2.95, 2.6); wall(k, w, h, [q], .18, PO); sash(k, *q, -.18, 4, 'pl#7a3428', 'gl#33403f', bars=(.38, .72)); hood(k, .5, 3.1, 2.7, .55, .10, WM); sill(k, .55, 3.05, .85, .10, .10, WM); pier(k, 0, 0, .30, h, .12, P); k.box(.3, h - .16, 0, w, h, .06, WM, lm=0, skip='xXz'); ac(k, 2.4, .08); streak(k, .6, 1.8, .74, .7, 0)
@mod('i_gal', 'floor', late=0.1, w=IW, h=IH, inst=1)
def u(k, w, h):
    """a school's gallery: doors and windows two metres in, a breast wall, pillars"""
    flat(k, 0, 0, w, h, -2., 'limefresh#ead08e', (), 10); k.quad((0, h - .12, 0), (0, h - .12, -2.), (w, h - .12, -2.), (w, h - .12, 0), 'limefresh#e6e2d6', lm=8); k.quad((0, 0, 0), (w, 0, 0), (w, 0, -2.), (0, 0, -2.), 'old#b0a08c', lm=8); k.box(0, h - .34, -.2, w, h, .02, P, lm=8, skip='xXzY'); k.box(0, .0, -.2, w, 1.0, .0, P, lm=10, skip='xXyz'); k.box(0, 1.0, -.24, w, 1.08, .04, WM, lm=0, skip='xXz'); pier(k, 0, 0, .32, h, .06, P, -.26); sash(k, .6, .02, 1.6, 2.4, -1.97, 2, 'pl#3f6f8a', 'pl#4f7f98', bars=(.6,)); sash(k, 1.9, .9, 3.3, 2.4, -1.97, 3, 'pl#3f6f8a', 'gl#33403f', bars=(.7,))
@mod('i_door', 'ground', w=IW, h=3.9, inst=1, shut=1)
def g(k, w, h):
    """the way in: steps, a pair of glazed doors under a slab on two pillars, a board over it left without its words"""
    q = (.75, .45, 2.85, 2.85); wall(k, w, h, [q], .2, PO, cheek=P); sash(k, *q, -.2, 4, 'pl#7a3428', 'gl#36444a', bars=(.30, .78)); [k.box(.35 - .12 * i, 0, 0, 3.25 + .12 * i, .45 - .15 * i, 1.5 + .30 * i, 'old#a9a294', lm=8, skip='yz') for i in range(3)]; k.box(.2, 3.0, 0, 3.4, 3.16, 1.7, WM, lm=8, skip='z'); [k.box(x, .45, 1.30, x + .26, 3.0, 1.56, P, lm=8, skip='yY') for x in (.32, 3.02)]; board(k, .5, 3.22, 3.1, 3.75, .02, '#8f1a1c', .06, False); [k.box(.5, y, .08, 3.1, y + .04, .10, 'pl#d9b24a', lm=0, skip='xXz') for y in (3.22, 3.71)]; pier(k, 0, 0, .2, h, .1, P); k.box(0, 0, 0, w, .45, .04, 'old#8f897c', lm=8, skip='xXyz')
@mod('i_state', 'floor', late=0.08, w=IW, h=4.0, inst=1)
def u(k, w, h):
    """an office of the French years, still an office: ochre with cream mouldings, tall windows in dark green"""
    q = (1.0, .75, 2.6, 3.05); wall(k, w, h, [q], .2, PO, cheek=WM); sash(k, *q, -.2, 2, 'pl#24513f', 'gl#2c3a3a', bars=(.26, .5, .74)); [pier(k, a, .75, a + .2, 3.05, .06, WM) for a in (.80, 2.6)]; k.box(.72, 3.05, 0, 2.88, 3.24, .14, WM, lm=8, skip='z'); k.box(.95, 3.24, 0, 2.65, 3.34, .22, WM, lm=0, skip='z'); sill(k, .72, 2.88, .75, .16, .14, WM); pier(k, 0, 0, .5, h - .3, .10, P); [k.box(0, y, .10, .5, y + .04, .112, WM, lm=0, skip='xXz') for y in np.arange(.5, h - .5, .62)]; k.box(0, h - .30, 0, w, h - .12, .18, WM, lm=8, skip='xXz'); k.box(0, h - .12, 0, w, h, .30, WM, lm=8, skip='xXz'); streak(k, .75, 2.85, .6, .55, 0)
def arch(k, cx, y, rx, ry, t, z, mat, n=6, a0=20.):
    """a moulding round the head of an opening"""
    s = np.radians(np.linspace(180 - a0, a0, n + 1)); A = [(cx + rx * math.cos(q), y + ry * math.sin(q)) for q in s]; B_ = [(cx + (rx + t) * math.cos(q), y + (ry + t) * math.sin(q)) for q in s]; [k.quad((*A[i], z), (*A[i + 1], z), (*B_[i + 1], z), (*B_[i], z), mat, lm=0) for i in range(n)]; return A
@mod('i_french', 'floor', late=0.25, w=IW, h=IH + .5, inst=1, villa=1)
def u(k, w, h):
    """a villa's upper floor: a window under a flat arch in a cream frame, green louvres folded back"""
    q = (1.1, .75, 2.5, 2.85); wall(k, w, h, [q], .2, PO, cheek=P); sash(k, *q, -.2, 2, 'pl#c9c6b4', 'gl#2c3636', bars=(.34, .68)); flung(k, q[0], q[2], q[1], q[3], GR, .05); A = arch(k, 1.8, 2.60, .80, .52, .17, .05, WM); skin(k, [(q[0], q[3], .008)] + [(x, y, .008) for x, y in A] + [(q[2], q[3], .008)], None, (1.8, 2.9, 9), 'gl#2c3636', 0); sill(k, .95, 2.65, .75, .14, .12, WM); k.box(0, .0, 0, w, .14, .07, WM, lm=0, skip='xXz'); k.box(0, h - .16, 0, w, h, .10, P, lm=0, skip='xXz'); streak(k, 1.0, 2.6, .62, .5, 1); upright(k, [.12], 0, h, .06, .045, 'bar#a8a08a')
@mod('v_door', 'ground', w=IW, h=4.0, villa=1, shut=1)
def g(k, w, h):
    """a villa's ground floor over its cellar holes: steps up to a panelled door with a light over it, a little tiled roof"""
    q = (1.15, .75, 2.45, 3.1); wall(k, w, h, [q], .22, PO, cheek=P); sash(k, 1.15, .75, 2.45, 2.72, -.2, 2, 'pl#5a3a28', 'pl#4a2f20', bars=(.42,)); sash(k, 1.15, 2.72, 2.45, 3.1, -.2, 3, 'pl#5a3a28', 'gl#4a4438'); [k.box(.95 - .1 * i, 0, 0, 2.65 + .1 * i, .75 - .187 * i, .55 + .3 * i, 'old#a59f92', lm=8, skip='yz') for i in range(4)]; [pier(k, a, .75, a + .18, 3.1, .06, WM) for a in (.97, 2.45)]; k.box(.88, 3.1, 0, 2.72, 3.28, .14, WM, lm=8, skip='z'); awning(k, .8, 2.8, 3.72, .95, .28, 'clay#c9a898', 'pine#6a4a38'); k.box(0, 0, 0, w, .75, .06, 'old#a39c8c', lm=8, skip='xXyz'); [face(k, x, .25, x + .4, .5, .065, 'mt#22211e', 0) for x in (.25, 3.0)]; pots(k, .1, .9, 0, .5, 2, 91, .9)
# ─── offices, hotels, towers of before 2013 ───
@mod('o_band', 'floor', late=0.18, w=4.2, h=3.4, office=1)
def u(k, w, h): wall(k, w, h, [(.0, .95, w, 2.65)], .12); face(k, 0, .95, w, 2.65, -.10, 'gl#3d5058', 6); [k.box(x - .025, .95, -.10, x + .025, 2.65, -.03, 'pl#c9cdce', lm=0, skip='yYz') for x in np.linspace(.03, w - .03, 5)]; k.box(0, 2.65, 0, w, 2.72, .14, P, lm=0, skip='xXz'); k.box(0, .88, 0, w, .95, .06, P, lm=0, skip='xXz')
@mod('o_pier', 'floor', late=0.18, w=4.2, h=3.4, office=1)
def u(k, w, h): face(k, 0, 0, w, h, -.12, 'gl#46606c', 6); [k.box(x, 0, -.12, x + .42, h, .10, P, lm=8, skip='yYz') for x in (0, 1.4, 2.8)]; k.box(0, 0, -.12, w, .5, .02, P, lm=8, skip='xXz'); [k.box(0, y, -.12, w, y + .05, -.05, 'pl#c9cdce', lm=0, skip='xXz') for y in (1.4, 2.6)]
@mod('o_flat', 'floor', w=4.2, h=3.3, tower=1)
def u(k, w, h): a, b = (.3, .0, 2.2, 2.7), (2.7, .8, 3.9, 2.3); wall(k, w, h, [a, b], .9); face(k, .3, 0, 2.2, 2.7, -.9, P, 6); sash(k, .5, .02, 2.05, 2.4, -.89, 3, 'pl#e6e8e6', 'gl#3a464c'); sash(k, *b, -.14, 2, 'pl#e6e8e6', 'gl#3a464c'); upright(k, np.arange(.34, 2.2, .14), .06, 1.02, -.04, .009, 'bar#d9dcd8'); level(k, .3, 2.2, [.08, 1.04], -.04, .02, 'bar#d9dcd8'); k.box(0, 0, 0, w, .14, .05, P, lm=0, skip='xXz'); clothes(k, .4, 2.1, 2.3, -.4, 3, 81); ac(k, 2.45, .05)
@mod('o_dark', 'floor', late=.15, w=4.2, h=3.4, office=1)
def u(k, w, h):
    """dark green glass from slab to slab, its frames hardly lighter (the tower of 2014 where Liễu Giai meets Đội Cấn)"""
    F = 'pl#50656a'; face(k, 0, 0, w, .95, .0, 'gl#294341', 5); face(k, 0, .95, w, h, .0, 'gl#1d3533', 6); [k.box(x - .022, 0, 0, x + .022, h, .045, F, lm=0, skip='yYz') for x in np.linspace(.022, w - .022, 5)]; [k.box(0, y, 0, w, y + .04, .04, F, lm=0, skip='xXz') for y in (.0, .95, 2.3)]
    [face(k, x0, y0, x0 + 1.0, y1, .004, 'gl' + c, 2) for x0, y0, y1, c in ((.05, .99, 2.3, '#35524f'), (2.13, .99, 2.3, '#264340'), (3.17, 2.34, h, '#304c49'), (1.09, 2.34, h, '#182e2c'))]      # (a blind let down here and there)
@mod('o_slat', 'floor', late=.08, w=4.2, h=3.4, office=1)
def u(k, w, h):
    """the side of a tower its stairs and lifts are on: grey slats from floor to floor, a grating, two small square windows"""
    Q = [(2.15, 1.15, 2.80, 1.85), (3.25, 1.15, 3.90, 1.85)]; q = (.35, .75, 1.65, 2.45); flat(k, 0, 0, w, h, 0, 'mt#8b9497', [*Q, q], 8); face(k, *q, -.12, 'mt#3b4245', 4); upright(k, np.arange(q[0] + .06, q[2], .11), q[1], q[3], -.02, .016, 'bar#a4acae')
    for a in Q: sash(k, *a, -.06, 1, 'pl#a9b1b3', 'gl#2f3a3f', bars=(.5,))
    upright(k, [x for x in np.arange(.06, w, .125) if not (q[0] - .04 < x < q[2] + .04 or any(a[0] - .04 < x < a[2] + .04 for a in Q))], .06, h - .02, .012, .020, 'bar#a7afb1'); k.box(0, .0, 0, w, .07, .05, 'mt#9aa3a5', lm=0, skip='xXz')
@mod('i_plain', 'floor', late=.08, w=4.4, h=3.6, inst=1)
def u(k, w, h):
    """smooth plaster, a thin ledge at every floor, a window of a fixed pane between two that are pushed open at the foot (the market house beside that tower)"""
    q = (1.2, 1.05, 3.1, 2.25); F = 'pl#b9c0c3'; wall(k, w, h, [q], .14, P); sash(k, *q, -.12, 3, F, 'gl#36424a'); k.box(0, h - .16, 0, w, h - .08, .07, P, lm=6, skip='xXz'); s = (q[2] - q[0]) / 3
    for x in (q[0] + .02, q[2] - s + .02):
        a, b, c, d = (x, q[1] + .08, .30), (x + s - .04, q[1] + .08, .30), (x + s - .04, q[3] - .04, -.02), (x, q[3] - .04, -.02); k.quad(a, b, c, d, 'gl#4a5b64', lm=4); bars(k, [a, b, a], [d, c, b], .020, F)
@mod('i_void', 'floor', late=.08, w=4.4, h=3.7, inst=1)
def u(k, w, h):
    """a storey left open between its pillars, bare within"""
    q = (.28, 1.0, w - .22, 3.05); wall(k, w, h, [q], .40, P); a, b, c, d = q; k.quad((a, b, -.40), (c, b, -.40), (c, b, -5.), (a, b, -5.), 'old#8f9396', lm=4); k.quad((a, d, -5.), (c, d, -5.), (c, d, -.40), (a, d, -.40), 'limefresh#aeb3b6', lm=4); face(k, a - .28, b - .5, c + .22, d + .2, -5., 'limefresh#a7acaf', 3); pier(k, 2.1, b, 2.5, d, -2.6, 'limefresh#9fa5a8', -3.0); k.box(0, h - .16, 0, w, h - .08, .07, P, lm=6, skip='xXz')
@mod('o_lobby', 'ground', late=.35, w=4.2, h=4.0, office=1, tower=1)
def g(k, w, h):
    """glass from the floor to a band of polished stone, a slab of a canopy, two steps, light within"""
    S1, S2 = 'mt#5f5c5a', 'mt#a5a098'; room(k, .4, w, h - .7, 5., '#cfc8ba', 'pave#cfc6b8', z=-2.2, y0=.30); k.box(1.4, .30, -3.2, 3.2, 1.35, -2.6, 'pine#7a5236', lm=6, skip='yz'); face(k, 1.2, 1.7, 3.4, 2.6, -4.98, 'pl#8a5a3a', 4); [k.box(x - .03, .30, -.32, x + .03, h - .7, -.24, 'pl#b9bdbe', lm=0, skip='yYz') for x in (.43, 1.65, 2.85, w - .03)]; k.box(.4, 2.5, -.32, w, 2.56, -.24, 'pl#b9bdbe', lm=0, skip='xXz'); k.box(0, h - .7, -.3, w, h, .06, S1, lm=8, skip='xXz'); k.box(0, h - .82, 0, w, h - .7, 1.3, 'pl#c3c6c6', lm=8, skip='z'); k.box(0, 0, -.4, .4, h - .82, .06, S1, lm=8, skip='yYz'); [k.box(0, 0, 0, w, .30 - .15 * i, .4 + .32 * i, S2, lm=8, skip='xXyz') for i in range(2)]; k.quad((0, .30, .0), (w, .30, .0), (w, .30, -.32), (0, .30, -.32), S2, lm=6)
# ─── works, markets, stores, halls ───
@mod('h_win', 'floor', late=0.05, w=4.6, h=3.8, hall=1)
def u(k, w, h):
    """a bay of a hall: plaster between flat pillars, a band of steel windows high up, one pane in four a louvre"""
    q = (.55, 2.05, w - .10, 3.25); wall(k, w, h, [q], .16, PO); sash(k, *q, -.16, 6, 'pl#6f8288', 'gl#46565a', t=.04, bars=(.5,)); [face(k, q[0] + i * .6583 + .04, 2.68, q[0] + (i + 1) * .6583 - .04, 3.2, -.12, 'louv#8f9a9a', 0) for i in (1, 4)]; pier(k, 0, 0, .42, h, .14, P); k.box(.42, h - .22, 0, w, h, .10, P, lm=0, skip='xXz'); sill(k, .5, w - .05, 2.05, .10, .09); streak(k, .55, 2.2, 1.95, 1.2, 0); streak(k, 2.6, 4.2, 1.95, 1.2, 1)
@mod('h_gate', 'ground', w=4.6, h=4.4, hall=1, shut=1, way=1)
def g(k, w, h):
    """the way in for lorries: a wide shutter under a slab, a small door cut beside it, a lamp"""
    q = (.60, .0, 4.0, 3.45); wall(k, w, h, [q], .2, PO, foot='old#9a9488'); roller(k, *q, -.18, '#7f98a8'); hood(k, .3, 4.3, 3.62, 1.1, .14); pier(k, 0, 0, .34, h, .14, P); k.box(.34, h - .22, 0, w, h, .10, P, lm=0, skip='xXz'); [k.box(x, 0, .0, x + .18, .9, .20, 'pl#d9b43a', lm=0, skip='yz') for x in (.40, 4.02)]; streak(k, 1.4, 2.5, 1.9, 1.05, 6, -.172, 'mark#7f98a8'); k.box(2.2, 3.9, 0, 2.5, 4.05, .3, 'mt#8a8c8c', lm=0, skip='z')
# ─── upper floors of the houses along a street (nhà ống) ───
# 3.5 to 4.5 m wide, a storey of 3 to 3.4 m; before 1990 a door and a window in lime wash and a balcony with cement balusters or bars, since then whole walls of doors behind steel rails, tiles, blue glass. Old
# balconies are caged and roofed with sheet; a unit of the air conditioner on every second front; washing and pots everywhere.
WH, BR, GR, TE = '#e9eae8', '#6b4430', '#3f6f57', '#3f7f7a'                          # white enamelled aluminium, stained wood, the green and the blue-green of old shutters
@mod('u_inox', 'floor', street=1, lane=1, era='new')
def u(k, w, h):
    q = (.55, .0, 3.65, 2.42); wall(k, w, h, [q], .16); sash(k, *q, -.16, 4, 'pl' + WH, 'gl#3a464c', bars=(.80,)); slab(k, w); rail(k, w, .95, .98, 'inox', '#c9ccd0'); ac(k, 3.5, 2.55); pots(k, .1, .9, 0, .70, 2, 3, .6)
@mod('u_iron', 'floor', street=1, lane=1, era='new')
def u(k, w, h):
    q = (.75, .0, 3.45, 2.5); wall(k, w, h, [q], .16); sash(k, .75, .0, 3.45, 2.06, -.16, 4, 'pl' + BR, 'pl#573423', bars=(.30, .62)); sash(k, .75, 2.08, 3.45, 2.5, -.16, 4, 'pl' + BR, 'gl#2a3034'); slab(k, w, .9); rail(k, w, .9, .95, 'bars', '#1d1f20'); pots(k, .3, 1.6, 0, .66, 3, 4); hood(k, .6, 3.6, 2.62, .5)
@mod('u_balus', 'floor', street=1, lane=1, era='old')
def u(k, w, h):
    a, b = (1.0, .0, 2.3, 2.42), (2.75, .85, 3.75, 2.35); wall(k, w, h, [a, b], .16, PO); louvres(k, *a, -.15, GR); louvres(k, *b, -.15, GR); hood(k, .85, 3.9, 2.5, .3); slab(k, w, .8); rail(k, w, .8, .82, 'balus', 'limefresh#d9d3c4'); clothes(k, .1, 1.4, 2.2, .5, 2, 14); streak(k, 2.7, 3.8, .80, .75, 1)
@mod('u_cage', 'floor', street=1, lane=1, era='old')
def u(k, w, h):
    """a balcony shut in: a breast of cement, bars over it, a sheet on top, the household's washing within"""
    a, b = (.7, .0, 1.9, 2.3), (2.5, .9, 3.7, 2.2); wall(k, w, h, [a, b], .16, PO); sash(k, *a, -.16, 2, 'pl#8a9a8c', 'gl#2f3a38', bars=(.45,)); sash(k, *b, -.16, 2, 'pl#8a9a8c', 'gl#2f3a38'); slab(k, w, 1.05); rail(k, w, 1.05, .8, 'solid', 'limefresh#cfcabd'); cage(k, .02, w - .02, .8, 2.72, 1.04, '#7d6a58'); awning(k, -.05, w + .05, 3.05, 1.45, .34, 'tin#8a4038'); clothes(k, .3, 3.9, 2.38, .72, 7, 11); pots(k, 2.4, 3.9, .80, .92, 2, 5, .35)
@mod('u_cage2', 'floor', street=1, lane=1, era='old')
def u(k, w, h):
    """bars from floor to sheet, painted once white"""
    a = (1.1, .0, 3.1, 2.35); wall(k, w, h, [a], .16, PO); sash(k, *a, -.16, 3, 'pine#7a5236', 'gl#33302b', bars=(.4, .75)); slab(k, w, 1.0); cage(k, .0, w, .0, 2.55, 1.0, '#c3c6bf', .14, .5); awning(k, 0, w, 2.88, 1.3, .30, 'tin#5b7f94'); pots(k, .2, 1.6, .02, .72, 3, 77, .8); clothes(k, 1.7, 4.0, 2.3, .6, 4, 21); ac(k, 3.65, .35, .02)
@mod('u_win', 'floor', street=1, lane=1, era='old')
def u(k, w, h):
    Q = [(.5, .85, 1.75, 2.3), (2.45, .85, 3.7, 2.3)]; wall(k, w, h, Q, .16, PO)
    for i, q in enumerate(Q): sash(k, *q, -.16, 3, 'pl#d9d6c6', 'gl#38434a', bars=(.72,)); grille(k, q[0], q[1], q[2], q[3], -.05, '#cfccbd', .125, .72); hood(k, q[0] - .14, q[2] + .14, 2.38, .45); sill(k, q[0] - .06, q[2] + .06, .85, .08); streak(k, q[0] - .02, q[2] + .02, .78, .78, i)
    ac(k, 2.1, .95); streak(k, 1.7, 2.3, .9, .9, 2)
@mod('u_shut', 'floor', street=1, lane=1, era='french')
def u(k, w, h):
    """two tall windows in plaster frames, louvred shutters, one pair thrown open"""
    Q = [(.6, .55, 1.6, 2.45), (2.6, .55, 3.6, 2.45)]; wall(k, w, h, Q, .16, PO); louvres(k, *Q[0], -.13, TE); a = Q[1]; sash(k, *a, -.16, 2, 'pl#6a7f78', 'gl#2a3234', bars=(.36, .70)); flung(k, a[0], a[2], a[1], a[3], TE)
    for q in Q: k.box(q[0] - .14, 2.47, 0, q[2] + .14, 2.58, .12, P, lm=0, skip='z'); sill(k, q[0] - .1, q[2] + .1, .55, .1, .10); streak(k, q[0] - .06, q[2] + .06, .45, .45, 1)
    k.box(0, h - .16, 0, w, h, .10, P, lm=8, skip='xXz'); k.box(0, 0, 0, w, .10, .06, P, lm=0, skip='xXz')
@mod('u_arch', 'floor', street=1, era='french')
def u(k, w, h):
    """a front of the 1920s: a round-headed door between flat pillars, mouldings gone black, a shallow balcony of bent iron"""
    a = (1.45, .0, 2.75, 2.2); wall(k, w, h, [a], .18, PO); louvres(k, *a, -.15, TE); t = np.radians(np.linspace(0, 180, 9)); A = [(2.1 + .65 * math.cos(s), 2.2 + .45 * math.sin(s)) for s in t]; skin(k, [(x, y, .006) for x, y in A], None, (2.1, 2.3, 9), 'gl#2a3234', 0); B_ = [(2.1 + .80 * math.cos(s), 2.2 + .60 * math.sin(s)) for s in t]
    for i in range(8): p, q, r, s = A[i], A[i + 1], B_[i + 1], B_[i]; k.quad((*p, .05), (*s, .05), (*r, .05), (*q, .05), P, lm=0); k.quad((*s, .05), (*s, 0), (*r, 0), (*r, .05), P, lm=0)
    for x in (.12, .92, 3.0, 3.8): pier(k, x, .0, x + .28, h - .36, .07, P); k.box(x - .04, h - .48, 0, x + .32, h - .36, .11, P, lm=0, skip='z')
    for x in (.56, 3.44): face(k, x - .13, .9, x + .13, 2.0, .012, P, 0); k.box(x - .10, 2.05, 0, x + .10, 2.25, .05, P, lm=0, skip='z')
    k.box(0, h - .30, 0, w, h - .14, .16, P, lm=8, skip='xXz'); k.box(0, h - .14, 0, w, h, .22, PO, lm=0, skip='xXz'); slab(k, w, .55, .14, .9, 3.3, mat=PO); X = np.linspace(.94, 3.26, 17); bars(k, [(x, .05, .50) for x in X], [(x, .45, .60) for x in X], .009, 'bar#2a2c2a'); bars(k, [(x, .45, .60) for x in X], [(x, .92, .50) for x in X], .009, 'bar#2a2c2a'); level(k, .92, 3.28, [.06, .92], .50, .016, 'bar#2a2c2a'); [out(k, [x, x], [.45, .92], 0, .5, .012, 'bar#2a2c2a') for x in (.93, 3.27)]
@mod('u_deco', 'floor', street=1, era='french')
def u(k, w, h):
    """the streamlined front of the 1930s and 40s: grey washed stone, a long balcony of cement with three pipes, a band over the door"""
    S_ = 'old#b5b0a4'; a, b = (.75, .0, 1.75, 2.3), (2.15, .8, 3.55, 2.2); wall(k, w, h, [a, b], .18, 'old#c4bfb2'); sash(k, *a, -.18, 2, 'pl#5f7f78', 'gl#2c3636', bars=(.34, .68)); sash(k, *b, -.18, 3, 'pl#5f7f78', 'gl#2c3636', bars=(.6,)); k.box(0, 2.42, 0, w, 2.56, .5, S_, lm=8, skip='z'); [k.box(0, y, 0, w, y + .05, .035, S_, lm=0, skip='xXz') for y in (2.80, 2.95)]; slab(k, w, .85, .14, mat=S_); k.box(0, 0, .74, w, .45, .85, S_, lm=8, skip='y'); [k.box(x, 0, 0, x + .1, .45, .74, S_, lm=0, skip='yzZ') for x in (0, w - .1)]
    level(k, 0, w, [.60, .74, .90], .80, .020, 'bar#4f5f5a'); upright(k, [.05, 1.4, 2.8, 4.15], .45, .9, .80, .018, 'bar#4f5f5a'); ac(k, 3.75, 2.58, .02)
@mod('u_wood', 'floor', street=1, h=3.0, era='quarter')
def u(k, w, h):
    """a timber gallery of the old quarter: boards and louvres between posts, a turned rail, all of it near black"""
    W1, W2 = 'pine#6a4630', 'pine#523524'; k.box(0, -.10, 0, w, .06, .62, W2, lm=8, skip='xXz'); [k.box(x, .06, .50, x + .11, h - .22, .61, W2, lm=0, skip='yYz') for x in (0, 1.36, 2.72, w - .11)]; k.box(0, h - .22, .46, w, h - .06, .64, W1, lm=8, skip='xXz'); level(k, .1, w - .1, [.16, .86], .56, .030, 'bar#5a3a28'); upright(k, np.arange(.2, w - .1, .155), .16, .86, .56, .017, 'bar#5a3a28')
    face(k, 0, 0, w, h, 0, W1, 10); [louvres(k, a, .10, b, 2.35, .01, '#5f4030', 2) for a, b in ((.55, 1.75), (2.45, 3.65))]; [k.box(x, 0, 0, x + .08, h - .22, .05, W2, lm=0, skip='yYz') for x in (.38, 1.84, 2.28, 3.74)]; k.quad((0, h - .06, .62), (0, h - .06, 0), (w, h - .06, 0), (w, h - .06, .62), W2, lm=6); clothes(k, 1.9, 3.4, 2.4, .35, 3, 44)
@mod('u_small', 'floor', street=1, h=2.6, era='quarter')
def u(k, w, h):
    """the low upper storey of a house of the 1800s: lime wash, one small window of boards, a pierced panel of glazed tile to let the heat out"""
    a = (1.45, .75, 2.45, 1.85); wall(k, w, h, [a], .2, PO); [k.box(a[0] + s, a[1], -.12, a[0] + s + .48, a[3], -.08, 'pine#6a4630', lm=0, skip='z') for s in (.01, .51)]; k.box(a[0] - .1, a[1] - .1, 0, a[2] + .1, a[1], .06, 'pine#5a3a28', lm=0, skip='z'); streak(k, 1.4, 2.5, .65, .65, 1); X = [.55, .80, 3.05, 3.30, 3.55]; [face(k, x, 1.25, x + .2, 1.45, .004, 'pl#3f6a5a', 0) for x in X]; [face(k, x + .06, 1.31, x + .14, 1.39, .006, 'mt#1c1d1b', 0) for x in X]; [pier(k, x, 0, x + .22, h, .10, PO) for x in (0, w - .22)]; k.box(-.02, h - .32, 0, .26, h - .22, .14, P, lm=0, skip='z'); k.box(w - .26, h - .32, 0, w + .02, h - .22, .14, P, lm=0, skip='z')
@mod('u_alu', 'floor', street=1, lane=1, era='new')
def u(k, w, h):
    q = (.35, .75, 3.85, 2.45); wall(k, w, h, [q], .12); sash(k, *q, -.12, 4, 'pl#e4e6e4', 'gl#4b5a60', bars=(.70,)); hood(k, 0, w, 2.6, .5, .12); k.box(0, 0, 0, w, .12, .06, P, lm=0, skip='xXz'); k.box(1.0, .30, .02, 1.02, .75, .04, 'mt#8a8c8e', lm=0, skip='z'); ac(k, 3.2, .08); streak(k, .3, 2.0, .74, .62, 0)
@mod('u_french', 'floor', street=1, era='new')
def u(k, w, h):
    """the neo-classical fronts of the 2000s: a round-headed door between flat pillars, a curved iron rail with gilt"""
    q = (1.25, .0, 2.95, 2.5); wall(k, w, h, [q], .16); sash(k, 1.25, 0, 2.95, 2.08, -.16, 4, 'pl#f0eee6', 'gl#3b474d', bars=(.35,)); sash(k, 1.25, 2.10, 2.95, 2.5, -.16, 2, 'pl#f0eee6', 'gl#3b474d'); W_ = 'limefresh#f0ebde'
    for x in (.12, .90, 3.06, 3.84): pier(k, x, .0, x + .24, h - .25, .08, W_); k.box(x - .04, h - .44, 0, x + .28, h - .25, .13, W_, lm=0, skip='z'); k.box(x - .03, 0, 0, x + .27, .16, .12, W_, lm=0, skip='z')
    k.box(0, h - .25, 0, w, h - .06, .18, W_, lm=8, skip='xXz'); k.box(1.15, 2.52, 0, 3.05, 2.66, .10, W_, lm=0, skip='z'); slab(k, w, .7, .16, .75, 3.45); X = np.linspace(.80, 3.40, 20); bars(k, [(x, .02, .60) for x in X], [(x, .50, .74) for x in X], .009, 'bar#23211f'); bars(k, [(x, .50, .74) for x in X], [(x, .92, .64) for x in X], .009, 'bar#23211f'); level(k, .78, 3.42, [.03, .92], .64, .018, 'bar#23211f'); level(k, .78, 3.42, [.50], .745, .016, 'bar#b5924a'); [out(k, [x, x], [.5, .92], 0, .64, .014, 'bar#23211f') for x in (.79, 3.41)]
@mod('u_tile', 'floor', street=1, lane=1, era='new')
def u(k, w, h):
    """laid with small tiles, a wide window of coloured glass behind bars"""
    q = (.4, .7, 3.8, 2.5); wall(k, w, h, [q], .12, 'tilewall', cheek='tilewall'); sash(k, *q, -.12, 4, 'pl#b9bec0', 'gl#3f5a66', bars=(.65,)); k.box(.3, .60, 0, 3.9, .70, .12, 'mt#8f8a84', lm=0, skip='z'); grille(k, .4, .7, 3.8, 2.5, -.03, '#c0c3c6', .17, .9); k.box(0, 0, 0, w, .10, .05, P, lm=0, skip='xXz'); ac(k, 3.3, .02)
@mod('u_blue', 'floor', street=1, era='new')
def u(k, w, h):
    """blue glass that gives back the sky, between bands of paint: the narrow fronts put up from 2005 on"""
    face(k, .22, .42, w - .22, h - .12, .10, 'gl#4d87a3', 6); X = np.linspace(.22, w - .22, 4); [k.box(x - .03, .42, .10, x + .03, h - .12, .15, 'pl#dfe3e2', lm=0, skip='yYz') for x in X]; k.box(.22, 1.98, .10, w - .22, 2.04, .14, 'pl#dfe3e2', lm=0, skip='xXz'); k.box(0, 0, 0, w, .42, .22, P, lm=8, skip='xXz'); k.box(0, h - .12, 0, w, h, .18, P, lm=8, skip='xXz'); [k.box(x, .42, 0, x + .22, h - .12, .16, P, lm=8, skip='yYz') for x in (0, w - .22)]; k.box(0, .17, .22, w, .23, .235, 'pl#c98a4a', lm=0, skip='xXz')
@mod('u_pierce', 'floor', street=1, era='office')
def u(k, w, h):
    """a shop for clothes that has shut its upper floors behind screens: panes of black glass, between them white blocks with a round hole each (the corner of Kim Mã and Nguyễn Chí Thanh)"""
    face(k, 0, 0, w, h, -.10, 'gl#17191c', 5); k.box(0, 0, -.10, 1.05, h, .05, 'mt#1b1c1f', lm=0, skip='yYz'); k.box(0, h - .10, -.10, w, h, .06, 'mt#1b1c1f', lm=0, skip='xXz'); n, m = 9, 10; dx, dy = (w - 1.05) / n, (h - .10) / m
    for j in range(m):
        k.box(1.05, j * dy, -.06, w, j * dy + dy * .22, .02, 'pl#d9dbd8', lm=0, skip='xXz')
        for i in range(n): k.box(1.05 + i * dx, j * dy + dy * .22, -.06, 1.05 + i * dx + dx * .22, (j + 1) * dy, .02, 'pl#d9dbd8', lm=0, skip='yYz')
@mod('u_glass', 'floor', street=1, era='office')
def u(k, w, h):
    face(k, 0, 0, w, h, .0, 'gl#46606b', 6); [k.box(x - .03, 0, 0, x + .03, h, .07, 'pl#c9cdce', lm=0, skip='yYz') for x in np.linspace(.03, w - .03, 5)]; [k.box(0, y, 0, w, y + .06, .06, 'pl#c9cdce', lm=0, skip='xXz') for y in (.0, .85, h - .06)]; face(k, .06, .06, w - .06, .85, .005, 'gl#2f4048', 4)
@mod('u_bare', 'floor', street=1, lane=1, side=1, era='old')
def u(k, w, h):
    """cement never painted: a window behind bars, a hole bricked up, a pipe"""
    C1 = 'old' + CEM; q = (.75, .95, 2.05, 2.2); wall(k, w, h, [q], .14, C1, cheek='old#8f897c'); sash(k, *q, -.14, 2, 'pl#9aa39a', 'gl#2f383a'); grille(k, *q, -.04, '#6f6a60', .12, .62); hood(k, .62, 2.18, 2.28, .4, .07, C1); streak(k, .7, 2.1, .95, .9, 0, .004, 'mark' + CEM); k.box(0, 0, 0, w, .09, .05, C1, lm=0, skip='xXz'); face(k, 2.75, .9, 3.6, 2.1, .004, 'brick#c9a898', 10); upright(k, [3.95], 0, h, .05, .035, 'bar#c9ccc6'); streak(k, 3.6, 4.2, h, 1.1, 2, .004, 'mark' + CEM); ac(k, 2.6, .12)
@mod('u_tin', 'floor', street=1, lane=1, era='old')
def u(k, w, h):
    """a storey put on in sheet: a frame of angle iron, sliding panes, whatever sheet there was"""
    q = (.5, 1.0, 3.5, 2.1); flat(k, 0, 0, w, h, .30, 'tin#8d9a9c', [q], 10); face(k, *q, .24, 'gl#39454a', 5); [k.box(x, 1.0, .25, x + .05, 2.1, .33, 'pl#d9dcd8', lm=0, skip='yYz') for x in (.48, 1.48, 2.48, 3.47)]; [k.box(.48, y, .25, 3.52, y + .05, .33, 'pl#d9dcd8', lm=0, skip='xXz') for y in (.97, 2.08)]; k.box(0, -.06, 0, w, .06, .34, 'mt#6a6258', lm=0, skip='xXz'); [k.quad(*(((x, 0, 0), (x, 0, .3), (x, h, .3), (x, h, 0)) if x < 1 else ((x, 0, .3), (x, 0, 0), (x, h, 0), (x, h, .3))), 'tin#8d9a9c', lm=8) for x in (0, w)]; flat(k, 2.7, .08, 3.95, .92, .306, 'tin#7a8f86', (), 10); awning(k, -.05, w + .05, h - .12, .95, .22, 'tin#8a4038', z0=.3); ac(k, 1.1, .25, .3)
def signed(k, w, h, c, stripes, y0=1.35, y1=2.15):
    """a whole storey behind a sign on its frame, lamps on arms over it: what colour the sheet is, what is painted on it [(x0, y0, x1, y1, colour), …], where the lettered band hangs"""
    face(k, 0, 0, w, h, 0, PO, 10); storey(k, w, h, PO); k.box(.05, .10, .02, w - .05, h - .25, .20, 'pl' + c, lm=8, skip='z'); k.box(.05, y0, .20, w - .05, y1, .22, 'pl#e8e6e0', lm=0, skip='z'); k.board_ = (.05, y0, w - .05, y1, .22)
    for a, b, d, e, q in stripes: face(k, a, b, d, e, .204, 'pl' + q, 0)
    bars(k, [(x, h - .25, .15) for x in (1., 2.1, 3.2)], [(x, h - .02, .62) for x in (1., 2.1, 3.2)], .012, 'bar#3a3c3e'); [k.box(x - .09, h - .06, .56, x + .09, h + .02, .70, 'mt#2c2e30', lm=0) for x in (1., 2.1, 3.2)]
for n_, c_, s_, y_ in (('u_board', '#2b5fa8', ((.5, .55, 3.6, .74, '#f0d23c'), (.9, 2.45, 3.3, 2.75, '#e8e6e0')), (1.35, 2.15)),                                  # blue, red, green, white, yellow
                       ('u_board_r', '#9d2b29', ((.35, 2.52, 2.5, 2.80, '#f0cf4a'), (.35, .42, 1.5, .98, '#ece6da'), (1.8, .60, 3.8, .72, '#f0cf4a')), (1.22, 2.24)),
                       ('u_board_g', '#2f7348', ((.4, .46, 3.75, .60, '#e6e6d8'), (.4, .74, 2.6, .86, '#e6e6d8'), (2.7, 2.40, 3.8, 2.86, '#e9d65a')), (1.18, 2.05)),
                       ('u_board_w', '#dedbd1', ((.4, .42, 1.45, 1.20, '#3a6aa8'), (1.7, .52, 3.8, .64, '#8f3230'), (1.7, .84, 3.3, .94, '#6d6f72'), (.05, 2.62, 4.0, 2.74, '#b5322e')), (1.48, 2.38)),
                       ('u_board_y', '#cfa62f', ((.4, .46, 3.8, .62, '#8c2a26'), (.4, .80, 2.4, .94, '#8c2a26'), (.9, 2.42, 3.3, 2.70, '#2c4f8c')), (1.25, 2.12))):
    mod(n_, 'floor', street=1, era='new', trade='glass')(lambda k, w, h, c=c_, s=s_, y=y_: signed(k, w, h, c, s, *y))
@mod('u_hotel', 'floor', street=1, era='new', hotel=1, way=1)
def u(k, w, h):
    """a floor of a narrow hotel: two rooms' windows with a rail before each, the sign that runs up the front"""
    Q = [(.62, .25, 1.82, 2.35), (2.38, .25, 3.58, 2.35)]; wall(k, w, h, Q, .16); W_ = 'limefresh#efe9da'
    for q in Q: sash(k, *q, -.16, 2, 'pl' + BR, 'gl#33424a', bars=(.36,)); k.box(q[0] - .1, 2.36, 0, q[2] + .1, 2.48, .10, W_, lm=0, skip='z'); k.box(q[0] - .08, .15, 0, q[2] + .08, .25, .28, W_, lm=0, skip='z'); upright(k, np.linspace(q[0], q[2], 9), .25, .95, .24, .009, 'bar#1f2120'); level(k, q[0] - .04, q[2] + .04, [.32, .95], .24, .014, 'bar#1f2120')
    k.box(0, h - .14, 0, w, h, .09, W_, lm=0, skip='xXz'); ac(k, 2.1, .06); blade(k, .14, .05, h - .05, .72, 'hotel', .10, .12)
# ─── ground floors ───
# Along every street a shop: the whole width open under a board, tubes near the front, shelves to the ceiling, wares over the threshold; when shut, slats, a lattice of steel or folding iron. In the old quarter an
# awning of rusty tin or striped cloth hangs at three metres with the board under it, and the black bundle of wires runs from front to front (Đồng Xuân, Hàng Chiếu, Hàng Bồ, Lãn Ông in 2013 and 2015).
def tube(k, x, y, z, L=1.2): k.box(x - L / 2, y - .03, z - .035, x + L / 2, y, z + .035, 'lit#f2f6f4', lm=0, skip='Y'); k.lamp('tube', 1, (x - L / 2, y - .034, z - .035), (L, 0, 0), (0, 0, .07))
def bulb(k, x, y, z, drop=.5): bars(k, [(x, y + drop, z)], [(x, y + .1, z)], .006, 'bar#1c1d1f'); k.box(x - .035, y, z - .035, x + .035, y + .09, z + .035, 'lit#fff0d0', lm=0, skip='Y'); k.lamp('bulb', 0, (x, y + .03, z), r=.05)
def room(k, x0, x1, h, d, c='#cfcabd', floor='old#a39a8c', z=-.9, y0=0., lamp=True):
    """what the street sees of a room: back, cheeks, floor, ceiling, a tube at z"""
    e = y0 + .004; face(k, x0, y0, x1, h, -d, 'stucco' + c, 8); k.quad((x0, y0, 0), (x0, y0, -d), (x0, h, -d), (x0, h, 0), 'stucco' + c, lm=8); k.quad((x1, y0, -d), (x1, y0, 0), (x1, h, 0), (x1, h, -d), 'stucco' + c, lm=8); k.quad((x0, e, 0), (x1, e, 0), (x1, e, -d), (x0, e, -d), floor, lm=8); k.quad((x0, h, -d), (x1, h, -d), (x1, h, 0), (x0, h, 0), 'stucco#d9d6cc', lm=6)
    if lamp: tube(k, (x0 + x1) / 2, h - .01, z)
def rack(k, x0, x1, y0, y1, z, i, a=0., b=0., c=1., d=1.): face(k, x0, y0, x1, y1, z, 'goods', 8, cell('goods', i, a, b, c, d))
def rackside(k, x, z0, z1, y0, y1, i, s, a=0., c=1.):
    """shelves along a side wall: s 1 seen from the right, -1 from the left"""
    q = cell('goods', i, a, 0., c, 1.); k.quad(*(((x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1)) if s > 0 else ((x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0))), 'goods', q, 8)
def strung(k, x0, x1, y0, y1, z, i, n=2):
    """wares hung in a row under the awning"""
    for j in range(n): a, b = x0 + (x1 - x0) * j / n, x0 + (x1 - x0) * (j + 1) / n; u = .5 * (j % 2); k.quad((a, y0, z), (b, y0, z + .03), (b, y1, z + .02), (a, y1, z), 'goodsh', cell('goods', i, u, .52, u + .48, .98 if i in (0, 2, 5) else .9), 0)
def cabinet(k, x0, x1, z0, h, d, i, c='#a9b8ba', top='#c9ccce'):
    """a glazed counter with wares in it: z0 its back, d how far it comes forward of the wall's face"""
    k.box(x0, 0, z0, x1, h, d, 'pl' + c, lm=8, skip='yzY'); face(k, x0 + .04, .12, x1 - .04, h - .06, d + .003, 'goods', 6, cell('goods', i, 0, .30, 1., .74)); k.box(x0 - .02, h, z0 - .02, x1 + .02, h + .04, d + .02, 'pl' + top, lm=6, skip='yz')
def crate(k, x, z, w, d, h, i, c='#b8322c', u=0.):
    """a crate or a basket, what lies in it seen from above"""
    k.box(x, 0, z, x + w, h, z + d, 'pl' + c, lm=0, skip='yYz'); k.quad((x + .01, h - .02, z + d - .01), (x + w - .01, h - .02, z + d - .01), (x + w - .01, h + .03, z + .01), (x + .01, h + .03, z + .01), 'goods', cell('goods', i, u, .2, u + .4, .5), 0)
def sacks(k, S, seed=1):
    """open sacks of rice, their mouths turned down, a label on each: (x, z, radius, height, colour of the sack, of the rice)"""
    for x, z, r, h, c, q in S:
        with k.at(x, 0, z): k.lathe([(r * .82, 0), (r, h * .55), (r * .96, h), (r * .80, h * .98)], 'cl' + c, 8, sharp=(2,)); k.disc(r * .82, h * .97, 'mt' + q, 8)
        face(k, x - .07, h + .05, x + .07, h + .22, z, 'sht#f2efe4', 0)
def stools(k, S, C=('#b8322c', '#3a62a8')): [k.box(x - .15, 0, z - .15, x + .15, .27, z + .15, 'pl' + C[i % len(C)], lm=0, skip='y') for i, (x, z) in enumerate(S)]
def table(k, x, z, h=.52, w=.36, d=.30, c='#b9bdc0'): k.box(x - w, h - .025, z - d, x + w, h, z + d, 'me' + c, lm=0); upright(k, [x - w + .03, x + w - .03], 0, h - .02, z + d - .03, .014, 'bar#9a9da0'); upright(k, [x - w + .03, x + w - .03], 0, h - .02, z - d + .03, .014, 'bar#9a9da0')
def roller(k, x0, y0, x1, y1, z, c):
    """a shutter of slats, its guides, its foot with the lock"""
    k.quad((x0, y0 + .06, z), (x1, y0 + .06, z), (x1, y1, z), (x0, y1, z), 'louv' + c, lm=10); k.box(x0, y0, z - .01, x1, y0 + .07, z + .025, 'pl' + c, lm=0, skip='xXyz'); [k.box(x, y0, z, x + .05, y1, z + .05, 'mt#7d8284', lm=0, skip='yYz') for x in (x0, x1 - .05)]; k.box((x0 + x1) / 2 - .12, y0 + .20, z, (x0 + x1) / 2 + .12, y0 + .27, z + .02, 'mt#3f4244', lm=0, skip='z')
def lattice(k, x0, x1, y1, z, c, n=12, back=None):
    """a gate of upright channels that folds along its crossing links"""
    if back: face(k, x0, 0, x1, y1, z - .06, back, 6)
    m = 'bar' + c; X = np.linspace(x0 + .02, x1 - .02, n); upright(k, X, 0, y1, z, .013, m); level(k, x0, x1, [.03, y1 - .02], z + .004, .018, m); A, B = [], []
    for y in (.25, 1.05, 1.85):
        for i in range(n - 1): s = 1 if i % 2 else -1; A.append((X[i], y + .13 - .13 * s, z + .012)); B.append((X[i + 1], y + .13 + .13 * s, z + .012)); A.append((X[i], y + .13 + .13 * s, z + .012)); B.append((X[i + 1], y + .13 - .13 * s, z + .012))
    A, B = np.array(A), np.array(B); d = nrm(B - A); q = np.stack([-d[:, 1], d[:, 0], 0 * d[:, 0]], 1) * .009; P_ = np.stack([A - q, B - q, B + q, A + q], 1).reshape(-1, 3); T = np.concatenate([np.array([[0, 1, 2], [0, 2, 3]]) + 4 * i for i in range(len(A))]); k.add(P_, np.tile([0, 0, 1.], (len(P_), 1)), P_[:, :2], T, m)
def irondoor(k, x0, y0, x1, y1, z, c):
    """sheet iron below, bars before something dark above"""
    m = y0 + 1.02; face(k, x0, m, x1, y1, z - .03, 'gl#241d1a', 5); flat(k, x0, y0, x1, m, z, 'pl' + c, lm=8); k.box(x0 + .08, y0 + .10, z, x1 - .08, m - .08, z + .012, 'pl' + c, lm=0, skip='z'); upright(k, np.linspace(x0 + .03, x1 - .03, 7), m, y1, z, .008, 'bar' + c); level(k, x0, x1, np.linspace(m + .3, y1 - .03, 3), z + .003, .009, 'bar' + c)
def bike(k, x, z, ry, c):
    """a motorbike on its stand, as one makes it out in the half dark of a house: wheels, body, seat, bars"""
    with k.at(x, 0, z, ry=ry):
        for a in (-.60, .63):
            with k.at(a, .29, 0, rx=90): k.disc(.29, 0, 'sht#17181a', 10, r0=.21); k.disc(.07, .0, 'sht#8a8c90', 6)
        S = [(.50, .98, .05, .07), (.44, .78, .15, .12), (.30, .44, .10, .12), (0., .42, .10, .11), (-.36, .60, .13, .13), (-.80, .72, .06, .06)]; t = np.linspace(0, 2 * np.pi, 7)[:-1]; P_ = np.array([[(a, y + h * np.sin(q), w * np.cos(q)) for q in t] for a, y, h, w in S]); N = P_ - np.array([[(a, y, 0)] for a, y, h, w in S]); k.ring(P_, nrm(N), 'pl' + c, lm=0); k.box(-.72, .74, -.12, .02, .84, .12, 'mt#1b1c1f', lm=0, skip='y'); bars(k, [(.42, 1.0, -.33)], [(.42, 1.0, .33)], .02, 'bar#1b1c1f', (0, 1., 0)); bars(k, [(.62, .3, 0)], [(.46, .92, 0)], .03, 'bar#8f9196')
def dummy(k, x, z, c, c2, y=.12):
    """a figure in a shop window in a frock"""
    with k.at(x, y, z): k.lathe([(1e-3, 1.62), (.075, 1.52), (.07, 1.40), (.035, 1.33)][::-1], 'pl#e4d6c8', 6); k.lathe([(.20, .42), (.11, .92), (.15, 1.14), (.05, 1.32)], 'cl' + c, 7); k.lathe([(.12, 0), (.02, .04), (.02, .42)], 'me#8a8c90', 5)
def shopfront(k, w, h, y=2.72, c=P): [k.box(x, 0, -.3, x + .12, y, .02, c, lm=8, skip='yYz') for x in (0, w - .12)]; k.box(0, y, -.3, w, h, .0, c, lm=8, skip='xXz')
@mod('g_shop', 'ground', trade='shop', late=0.55, street=1)
def g(k, w, h):
    """a household shop: packets to the ceiling, a glazed counter, crates on the step"""
    room(k, .12, w - .12, 2.72, 3.2); shopfront(k, w, h); [rack(k, a, b, .05, 2.4, -3.18, i) for a, b, i in ((.15, 1.45, 0), (1.45, 2.75, 1), (2.75, 4.05, 0))]; rackside(k, .13, -2.9, -.5, .05, 2.4, 0, 1); rackside(k, w - .13, -2.9, -.5, .05, 2.4, 1, -1); cabinet(k, .5, 2.7, -.85, .95, -.35, 0); board(k, .04, 2.74, w - .04, h - .10, .03, '#1f55a0'); awning(k, -.05, w + .05, 2.74, 1.25, .26, 'cl#3a62a8', z0=.13, val=.16); [crate(k, x, z, .46, .38, .30, i, c, u) for x, z, i, c, u in ((.2, .12, 0, '#b8322c', 0.), (.75, .18, 0, '#3a7a4a', .5), (3.1, .14, 1, '#c9a24a', .2))]; strung(k, .3, 3.9, 1.98, 2.42, .42, 0); cables(k, w, h - .06, .22, 3, 1)
@mod('g_flower', 'ground', trade='flower', late=0.6, street=1)
def g(k, w, h):
    """a florist: buckets of flowers on steps out over the pavement, sorted by colour, a stand made up for somebody's opening day beside them (Kim Mã, 2013-2017: a dozen in a row)"""
    room(k, .12, w - .12, 2.72, 3.0, '#d9d2c2'); shopfront(k, w, h); board(k, .04, 2.74, w - .04, h - .10, .03, '#c22a5a'); q = np.random.default_rng(41); C = ('#b3202e', '#e58aa8', '#e6c22c', '#efece0', '#8a55a8', '#e27a30', '#d8386f', '#f0d9c0', '#c9364a', '#eae3a0')
    def head(p, r, col, out):
        a = np.linspace(0, 2 * np.pi, 6)[:-1] + q.uniform(0, 1); o = nrm(np.asarray(out, float)); u = nrm(np.cross(o, [.3, 1., .2])); v = np.cross(o, u); d = np.cos(a)[:, None] * u + np.sin(a)[:, None] * v; P_ = np.vstack([p + r * d, p + o * r * .75]); T_ = np.array([(i, (i + 1) % 5, 5) for i in range(5)]); T_ = T_ if np.cross(P_[1] - P_[0], P_[5] - P_[0]) @ (o + d[0]) > 0 else T_[:, ::-1]
        k.add(P_, np.vstack([nrm(d + o * .8), o]), np.zeros((6, 2)), T_, 'mt' + col)
    def bunch(x, y, z, r, col, pail, n=7):
        k.lathe([(r * .52, 0), (r * .66, .27)], 'pl' + pail, 7) if not (x or y or z) else None
        with k.at(x, y, z): k.lathe([(r * .52, 0), (r * .66, .27)], 'pl' + pail, 7); k.lathe([(r * .60, .26), (r * .95, .44), (r * .6, .50), (.002, .52)], 'mt#4a6a34', 6)
        for i in range(n): t = i * 2.4; f = 0 if i == 0 else .72 if i < 6 else .95; o = np.array([math.cos(t) * f, 1. - .35 * f, math.sin(t) * f]); head(np.array([x + math.cos(t) * r * f * .95, y + .50 + .07 * (1 - f), z + math.sin(t) * r * f * .95]), r * .42, col, o)
    for j, (y, z, m) in enumerate(((.02, .95, 7), (.22, .52, 7), (.50, .10, 6), (.80, -.34, 6), (1.12, -.78, 5))):
        j and k.box(.16, 0 if j < 2 else y - .05, z - .20, w - .16, y, z + .20, 'mt#8f8a80', lm=0, skip='y')
        for i in range(m):
            x = .30 + (w - .60) * (i + .5) / m + q.uniform(-.04, .04)
            if j < 3 and x > w - 1.05: continue
            bunch(x, y, z + q.uniform(-.03, .03), .215, C[int((i * 3 + j * 2) % len(C))], ('#2f3f7a', '#1f2a26', '#8fa3ad', '#7a2f3a')[int(q.integers(4))])
    c = np.array([w - .52, 1.12, .62]); [k.cyl((c[0] + a, 0, c[2] + b), (c[0] + a * .3, 1.2, c[2] + b * .2), .012, 'bar#6a4a30', n=4, caps=False) for a, b in ((-.26, .14), (.26, .14), (0, -.34))]
    for i in range(30): t = i * 2.4; f = math.sqrt(i / 30); p = c + [math.cos(t) * f * .40, math.sin(t) * f * .58, .10 - .14 * f]; head(p, .092, ('#c22436', '#e6c22c', '#efece0')[0 if f < .5 else 1 if f < .8 else 2], (math.cos(t) * f * .8, math.sin(t) * f * .8 + .2, 1.))
    skin(k, [(c[0] + math.cos(t) * .47, c[1] + math.sin(t) * .66, c[2] - .07) for t in np.linspace(0, 2 * np.pi, 13)[:-1]], None, tuple(c + [0, 0, 9]), 'mt#3f5f30', 0); awning(k, -.05, w + .05, 2.74, 1.1, .22, 'cl#4f8a5a', z0=.13, val=.14)
@mod('g_pho', 'ground', trade='pho', way=1, late=0.85, street=1)
def g(k, w, h):
    """a noodle shop: the pot and the glass box at the front, low steel tables, plastic stools out to the pavement"""
    room(k, .10, w - .10, 2.75, 3.8, '#e6e2d0', 'old#a88a7a'); shopfront(k, w, h, 2.75); flat(k, .12, 0, w - .12, 1.3, -3.78, 'tilewall', (), 6); k.box(.30, 0, -.62, 1.80, .88, -.02, 'me#b4b8bc', lm=6, skip='yz'); k.box(.28, .88, -.64, 1.82, .92, 0, 'me#d0d3d6', lm=0, skip='yz')
    with k.at(.66, .92, -.32): k.lathe([(.20, 0), (.21, .40), (.16, .41), (.02, .46)], 'me#c4c7ca', 9)
    k.box(1.02, .92, -.55, 1.74, 1.44, -.08, 'gl#c3d0cc', lm=0, skip='yz'); face(k, 1.06, .95, 1.70, 1.38, -.076, 'goods', 0, cell('goods', 1, 0, .02, .9, .17)); [table(k, x, z) for x, z in ((2.6, -1.0), (3.45, -1.0), (2.6, -2.3), (3.45, -2.3), (3.2, .85))]; stools(k, [(2.2, -.75), (2.2, -1.4), (3.0, -1.75), (3.86, -1.7), (2.75, .7), (3.7, 1.0), (3.2, 1.35), (1.1, .5)]); board(k, .04, 2.77, w - .04, h - .10, .03, '#c2261f'); blade(k, w - .16, 1.75, 2.72, .55, 'pho', .16, .08); cables(k, w, h - .06, .22, 3, 2)
@mod('g_cafe', 'ground', trade='cafe', late=0.9, street=1, lane=1)
def g(k, w, h):
    """a café: brown wood, a wide pane, low wooden stools before it, plants"""
    a, b = (.25, .0, 1.35, 2.35), (1.65, .7, 3.9, 2.35); wall(k, w, h, [a, b], .12); room(k, .2, 4.0, 2.6, 3.2, '#a8805a', 'pine#7a5236', lamp=False); face(k, .22, 0, 3.98, 1.05, -3.19, 'pine#5a3a26', 6); bulb(k, 1.5, 1.95, -1.5, .62); bulb(k, 3.1, 1.95, -1.5, .62); sash(k, *b, -.10, 3, 'pine#5a3a26', None, bars=(.7,)); k.box(2.3, 0, -2.7, 3.98, 1.05, -2.2, 'pine#5a3a26', lm=6, skip='yzX'); rack(k, 2.35, 3.95, 1.35, 2.25, -3.18, 5); [face(k, x, 1.35, x + .42, 1.95, -3.18, 'pl' + c, 0) for x, c in ((.45, '#e6dcc4'), (1.05, '#2c3a34'), (1.62, '#8a2f2a'))]; [table(k, x, -1.35, .62, .34, .30, '#7a5236') for x in (2.0, 3.2)]; [k.box(x, 0, -.12, x + .07, 2.35, .02, 'pine#5a3a26', lm=0, skip='yYz') for x in (.25, 1.28)]; awning(k, -.05, w + .05, 2.9, 1.3, .35, 'cl#7a3a2a', val=.18); board(k, .4, 2.98, 3.8, 3.52, .02, 'pine#5a3a26', .05)
    for x in (1.9, 2.75, 3.55): k.box(x - .18, 0, .55, x + .18, .42, .91, 'pine#8a5f3a', lm=0, skip='y'); [k.box(x + q, 0, .30, x + q + .24, .27, .52, 'pl#7a4a2a', lm=0, skip='yz') for q in (-.3, .08)]
    pots(k, .02, .25, 0, .35, 1, 14, 1., 10); pots(k, 1.36, 1.64, 0, .25, 1, 15, .8, 10); cables(k, w, h - .05, .2, 2, 3)
@mod('g_glass', 'ground', trade='glass', late=0.65, street=1)
def g(k, w, h):
    """frocks behind glass, bright: the newer kind of shop"""
    room(k, .08, w - .08, 2.8, 3., '#efece4', 'pave#d9d2c4', z=-.8); shopfront(k, w, h, 2.8); [k.box(x, 0, -.1, x + .05, 2.8, -.05, 'mt#3a3c3e', lm=0, skip='yYz') for x in (.1, 1.4, 2.7, w - .15)]; [k.box(.1, y, -.1, w - .1, y + .07, -.05, 'mt#3a3c3e', lm=0, skip='xXz') for y in (0, 2.2)]; dummy(k, .75, -.6, '#b83a5a', ''); dummy(k, 3.4, -.6, '#2f4a78', ''); rack(k, .15, 2.1, .2, 2.5, -2.98, 2); rack(k, 2.1, 4.05, .2, 2.5, -2.98, 2, 0, 0, 1, 1); rackside(k, .09, -2.8, -1.2, .2, 2.4, 4, 1); rackside(k, w - .09, -2.8, -1.2, .2, 2.4, 2, -1); board(k, .04, 2.86, w - .04, h - .1, .02, '#2a2a2c'); k.box(0, 0, 0, w, .10, .35, 'mt#8c8880', lm=6, skip='xXyz'); cables(k, w, h - .05, .24, 2, 4)
@mod('g_roller', 'ground', trade='work', way=1, street=1, lane=1, shut=1)
def g(k, w, h):
    """shut: slats from side to side under the board, the drillers' stencil on them"""
    q = (.35, .0, 3.85, 2.62); wall(k, w, h, [q], .14); roller(k, *q, -.12, '#b7ad95'); board(k, .04, 2.72, w - .04, h - .10, .05, '#b9322e', .10); streak(k, .7, 1.75, 1.75, 1.05, 5, -.112, 'mark#b7ad95'); streak(k, 2.55, 3.5, 1.35, .95, 7, -.112, 'mark#b7ad95'); cables(k, w, h - .06, .24, 3, 5)
@mod('g_roller2', 'ground', trade='work', way=1, street=1, lane=1, shut=1)
def g(k, w, h):
    """slats before the shop, beside them the door to the house"""
    a, b = (.30, .0, 2.75, 2.7), (3.05, .0, 3.95, 2.45); wall(k, w, h, [a, b], .14, PO); roller(k, *a, -.12, '#7f929e'); sash(k, *b, -.13, 1, 'pl#74492f', 'pl#5f3a24', bars=(.42,)); hood(k, -.02, w + .02, 2.92, .7); board(k, .5, 3.08, 3.1, 3.58, .06, '#e8e4d8', .06); meters(k, 3.1, 2.98, .0, 2); streak(k, 1.0, 2.0, 1.7, 1., 6, -.112, 'mark#7f929e'); cables(k, w, h - .05, .24, 2, 6)
@mod('g_folding', 'ground', trade='work', street=1, lane=1, shut=1)
def g(k, w, h):
    """a lattice gate drawn half across, the household's motorbikes in the dark behind it"""
    q = (.45, .0, 3.75, 2.62); wall(k, w, h, [q], .2, PO); room(k, .45, 3.75, 2.62, 3.0, '#b9c4bb', 'old#a08a7c', lamp=False); lattice(k, .45, 2.5, 2.6, -.08, '#5f7f6e', 12); upright(k, np.linspace(2.52, 2.76, 6), 0, 2.6, -.08, .013, 'bar#5f7f6e'); bike(k, 3.15, -1.3, 82, '#7a1c1c'); bike(k, 2.3, -1.6, 98, '#2a3a5a'); awning(k, -.05, w + .05, 3.05, 1.3, .32, 'tin#3f7a5a'); board(k, .02, 3.10, w - .02, h - .05, .02, '#2f6f4a', .06); meters(k, .03, 1.5, .0, 1); cables(k, w, h - .04, .2, 3, 7)
@mod('g_house', 'ground', street=1, lane=1, shut=1)
def g(k, w, h):
    """no shop: four leaves of stained wood over a step, a window behind bars, a slab above"""
    a, b = (.55, .15, 2.35, 2.75), (2.85, 1.1, 3.75, 2.4); wall(k, w, h, [a, b], .16); sash(k, .55, .15, 2.35, 2.33, -.16, 4, 'pl#7a4f33', 'pl#63402a', bars=(.3, .65)); sash(k, .55, 2.35, 2.35, 2.75, -.16, 4, 'pl#7a4f33', 'gl#2a3032'); sash(k, *b, -.16, 2, 'pl#7a4f33', 'gl#333c40'); grille(k, *b, -.04, '#2a2c2e', .12, .6); k.box(.35, 0, 0, 2.55, .15, .42, 'pave#b3ada2', lm=8, skip='yz'); k.box(0, 0, 0, w, .45, .025, 'pave#8f8b84', lm=8, skip='xXyz'); hood(k, 0, w, 2.95, .75, .12); pots(k, 2.75, 3.95, 0, .35, 2, 34, .7); meters(k, 2.45, 1.75, 0, 1); cables(k, w, h - .06, .2, 2, 8)
@mod('g_booth', 'ground', w=1.7, h=2.5, shut=1)
def g(k, w, h):
    """a guard's box before an embassy or a villa's gate: painted sheet to the hip, panes above, a desk behind them"""
    wall(k, w, h, [(.10, .98, w - .10, 2.02)], .05, P); sash(k, .10, .98, w - .10, 2.02, -.05, 2, 'pl#f1f2ef', 'gl#4a5b60', .05); k.box(-.05, 2.30, -.05, w + .05, 2.42, .12, 'pl#dfe2df', lm=0, skip='z'); k.box(.0, .0, 0, w, .10, .025, 'old#8c8679', lm=0, skip='z'); k.box(.14, .30, 0, w - .14, .74, .012, 'pl#3f6f9c', lm=0, skip='z')
@mod('g_gate', 'ground', lane=1, villa=1, shut=1)
def g(k, w, h):
    """a house behind its yard: a wall, two leaves of pale sheet in turquoise frames, a creeper"""
    flat(k, 0, 0, w, h, -1.7, PO, (), 8); k.quad((0, .004, 0), (w, .004, 0), (w, .004, -1.7), (0, .004, -1.7), 'pave#b5ada0', lm=6); louvres(k, .7, .1, 1.9, 2.4, -1.685, GR); [k.box(x, 0, -.32, x + .36, 2.45, .0, P, lm=8, skip='yz') for x in (0, 2.6)]; [k.box(x - .04, 2.45, -.36, x + .40, 2.55, .04, CO, lm=0) for x in (0, 2.6)]; flat(k, 2.96, 0, w, 1.95, -.06, PO, (), 8); coping(k, 2.96, w, 2.03, .08, -.02, .26); gateleaf(k, .37, 1.47, -.16); gateleaf(k, 1.49, 2.59, -.16); plants.hang(k, (2.7, -.05), (4.2, -.05), 1.35, 2.3, 12, (0, 1), 'vine', .5, 31)
def gateleaf(k, a, b, z, h=2.2, c1='#d3cabb', c2='#4f9f90'):
    """a leaf of a yard's gate: pale sheet in a turquoise frame, scrolls of iron over it (Tây Hồ, 2012)"""
    m = 1.12; flat(k, a, .06, b, m, z, 'sht' + c1, lm=8); [k.box(*q, 'pl' + c2, lm=0, skip='z') for q in ((a, .06, z, a + .05, h, z + .03), (b - .05, .06, z, b, h, z + .03), (a, .06, z, b, .11, z + .03), (a, m - .02, z, b, m + .04, z + .03), (a, h - .05, z, b, h, z + .03))]; x = (a + b) / 2; s = (b - a) / 2 - .12; Q = [(x - s, .3), (x - s + .1, .2), (x + s - .1, .2), (x + s, .3), (x + s, m - .22), (x + s - .1, m - .12), (x - s + .1, m - .12), (x - s, m - .22)]; bars(k, [(*q, z + .01) for q in Q], [(*q, z + .01) for q in Q[1:] + Q[:1]], .014, 'bar' + c2); upright(k, np.linspace(a + .05, b - .05, 8)[1:-1], m, h - .04, z + .01, .008, 'bar' + c2); t = np.linspace(0, 2 * np.pi, 9); R = [(x + .2 * math.cos(q), (m + h) / 2 + .2 * math.sin(q), z + .015) for q in t]; bars(k, R[:-1], R[1:], .009, 'bar' + c2)
@mod('g_lattice', 'ground', trade='quarter', street=1, shut=1)
def g(k, w, h):
    """a shop with its lattice drawn shut from wall to wall, its shelves behind it in the dark"""
    q = (.18, .0, w - .18, 2.7); wall(k, w, h, [q], .14, PO); face(k, *q, -1.2, 'goods#4a4540', 5, cell('goods', 7)); [k.quad(*(((x, 0, 0), (x, 0, -1.2), (x, 2.7, -1.2), (x, 2.7, 0)) if x < 1 else ((x, 0, -1.2), (x, 0, 0), (x, 2.7, 0), (x, 2.7, -1.2))), 'stucco#8a857a', lm=5) for x in (.18, w - .18)]; k.quad((.18, .004, 0), (w - .18, .004, 0), (w - .18, .004, -1.2), (.18, .004, -1.2), 'old#8a7a6c', lm=5); lattice(k, .18, w - .18, 2.68, -.06, '#7a6a58', 19); board(k, .3, 2.78, w - .3, 3.36, .04, '#6e1420', .06); awning(k, -.04, w + .04, 3.42, 1.1, .26, 'tin#7a4a38'); cables(k, w, h - .55, .26, 5, 9)
@mod('g_sheet', 'ground', street=1, lane=1, shut=1)
def g(k, w, h):
    """four leaves of painted sheet iron with bars at eye height, shut: half the doors of the alleys"""
    q = (.45, .0, 3.75, 2.55); wall(k, w, h, [q], .14, PO); c = '#6d8a96'; face(k, .45, 1.62, 3.75, 2.28, -.17, 'gl#22262a', 4); s = 3.3 / 4; flat(k, *q, -.12, 'pl' + c, [(.45 + i * s + .08, 1.62, .45 + (i + 1) * s - .08, 2.28) for i in range(4)], 8)
    for i in range(4): a = .45 + i * s; k.box(a + .08, .14, -.12, a + s - .08, 1.48, -.105, 'pl' + c, lm=0, skip='z'); upright(k, np.linspace(a + .14, a + s - .14, 5), 1.62, 2.28, -.12, .007, 'bar' + c); upright(k, [a], 0, 2.55, -.115, .008, 'bar#3a4448')
    k.box(2.02, .98, -.11, 2.18, 1.16, -.06, 'mt#22201e', lm=0, skip='z'); hood(k, .2, 4.0, 2.72, .6, .10, 'old#a39e93'); k.box(0, 0, 0, .45, .4, .02, 'old#8c8679', lm=0, skip='yz'); meters(k, .02, 1.45, 0, 2); k.box(4.0, 1.75, 0, 4.16, 1.88, .012, 'pl#1f4f9c', lm=0, skip='z'); streak(k, 3.8, 4.2, 2.7, 1.2, 1); face(k, .45, 2.95, 3.75, 3.4, .004, 'mt#24282a', 0); [k.box(x, 2.95, .0, x + .1, 3.4, .05, P, lm=0, skip='yYz') for x in np.arange(.75, 3.7, .33)]; cables(k, w, h - .05, .2, 2, 10)
def stall(k, w, h, back, sides, awn, val, bc, by=(2.42, 2.98), rack3=None, wood=False):
    """a shop of the old quarter: its goods up to the ceiling on three sides, the board under a low awning, wires over it"""
    room(k, .10, w - .10, 2.62, 3.4, '#b5ad9c', 'old#8f8070', z=-.55); shopfront(k, w, h, 2.62, 'pine#5a3a28' if wood else P); n = len(back); s = (w - .2) / n; [rack(k, .1 + i * s, .1 + (i + 1) * s, .02, 2.5, -3.38, q) for i, q in enumerate(back)]; rackside(k, .11, -3.3, -.25, .02, 2.5, sides[0], 1); rackside(k, w - .11, -3.3, -.25, .02, 2.5, sides[1], -1); board(k, .25, by[0], w - .25, by[1], .06, bc, .05); awning(k, -.06, w + .06, 3.12, 1.45, .48, awn, z0=.0, val=val); cables(k, w, 3.24, .30, 6, sides[0] + 11)
@mod('g_silk', 'ground', trade='silk', late=0.45, street=1, h=3.6)
def g(k, w, h):
    """silk and clothes: bolts to the ceiling, frocks hung out before the door"""
    stall(k, w, h, (3, 3, 2), (3, 2), 'cl#e9e4d6', .22, '#6e1420', wood=True); [k.box(x, 0, z, x + a, .55, z + .5, 'pine#6a4630', lm=0, skip='yzY') for x, z, a in ((.2, -.35, 1.3),)]; k.quad((.2, .56, .14), (1.5, .56, .14), (1.5, .60, -.35), (.2, .60, -.35), 'goods', cell('goods', 3, 0, .1, .9, .4), 0); dummy(k, 1.95, .12, '#c23a5a', '', .0); dummy(k, 2.45, .02, '#2f7a8a', '', .0); strung(k, 2.75, 4.0, 1.15, 2.3, .16, 2, 2); strung(k, .15, .95, 1.25, 2.3, .20, 2, 1)
@mod('g_fete', 'ground', trade='fete', late=0.45, street=1, h=3.6)
def g(k, w, h):
    """paper lanterns, masks, toys, red and gold from the ceiling to the kerb (Hàng Mã, Hàng Lược)"""
    stall(k, w, h, (5, 5, 0), (5, 5), 'tin#7d4a38', 0, '#c4161c'); strung(k, .1, 4.1, 1.35, 2.38, .35, 5, 4); strung(k, .1, 4.1, 1.75, 2.62, 1.0, 5, 3); [crate(k, x, z, .55, .45, .42, i, c, u) for x, z, i, c, u in ((.15, .05, 5, '#d3202a', .1), (.8, .12, 0, '#e9c23a', .3), (2.7, .06, 5, '#c4161c', .5), (3.4, .1, 0, '#3a62a8', 0.))]
@mod('g_herb', 'ground', trade='herb', late=0.35, street=1, h=3.6)
def g(k, w, h):
    """drawers and jars, sacks with their mouths turned down: herbs, sweets, rice (Lãn Ông, Hàng Buồm, Hàng Đường)"""
    stall(k, w, h, (6, 6, 1), (6, 6), 'cl#8a9a92', .20, '#7a1d18', wood=True); cabinet(k, .25, 1.75, -.75, .95, -.30, 6, '#8a5a3a', '#b98a5a'); sacks(k, [(.45, .35, .23, .50, '#5a8fc0', '#e6dcc0'), (.95, .42, .23, .48, '#e9e4d6', '#c9a06a'), (1.45, .35, .22, .50, '#d98a3a', '#efe6cc'), (2.6, .38, .23, .50, '#e9e4d6', '#8a5a3a'), (3.1, .32, .22, .46, '#5a8fc0', '#a83a2a'), (3.6, .4, .23, .5, '#e0c24a', '#e9e0c4'), (.7, -.12, .23, .7, '#e9e4d6', '#d9c48a'), (3.35, -.12, .23, .7, '#d98a3a', '#6a4a30')])
@mod('g_tin', 'ground', trade='tin', late=0.3, street=1, h=3.6)
def g(k, w, h):
    """pots, buckets, brooms, whatever is made of tin or plastic, stacked over the step (Hàng Thiếc, Hàng Bồ, Đồng Xuân)"""
    stall(k, w, h, (7, 0, 7), (7, 0), 'tin#8f9698', 0, '#1c4fa0'); strung(k, .1, 2.0, 1.6, 2.45, .25, 7, 2); 
    for x, z, r, y, c, n in ((.4, .3, .22, .30, '#c23a30', 3), (.95, .35, .20, .28, '#3a62a8', 4), (3.0, .3, .24, .34, '#b9bdc0', 3), (3.6, .35, .20, .3, '#3f8a4a', 4)):
        for i in range(n):
            with k.at(x, i * y * .55, z): k.lathe([(r * .72, 0), (r, y)], 'pl' + c, 8)
    upright(k, [2.05, 2.15, 2.27], .1, 1.55, .15, .012, 'bar#b98a4a'); [k.box(x - .11, 0, .10, x + .11, .32, .20, 'mt#b5803a', lm=0, skip='yz') for x in (2.03, 2.27)]
@mod('g_planks', 'ground', trade='quarter', street=1, h=3.4, shut=1)
def g(k, w, h):
    """a front of the 1800s: lime wash, a shop's opening closed with boards that slide in one by one, one of them out; the dark passage beside it"""
    a, b = (.45, .35, 2.75, 2.35), (3.05, .0, 3.8, 2.2); wall(k, w, h, [a, b], .22, PO, foot='old#8f897c'); face(k, *a, -.7, 'mt#1f1b18', 3); face(k, *b, -2.2, 'mt#1a1715', 3); X = np.linspace(.45, 2.75, 12); [k.box(x + .008, .35, -.14, x + .20, 2.35, -.10 + .012 * (i % 2), 'pine#%s' % ('6a4a34', '5f4230', '73523a')[i % 3], lm=0, skip='yYz') for i, x in enumerate(X[:-1]) if i != 7]; [k.box(p, q, -.06, r, s, .05, 'pine#4a3022', lm=0, skip='z') for p, q, r, s in ((.38, .27, 2.82, .36), (.38, 2.35, 2.82, 2.48), (3.0, 2.2, 3.85, 2.32))]; board(k, .75, 2.56, 2.45, 3.0, .03, '#3a2216', .04); [pier(k, x, 0, x + .2, h, .10, PO) for x in (0, w - .2)]; meters(k, 2.80, 1.4, 0, 1); streak(k, .4, 1.6, .30, .3, 4); streak(k, 1.6, 2.8, .30, .3, 4); cables(k, w, h - .05, .24, 5, 17)
@mod('g_hotel', 'ground', trade='hotel', late=1, street=1)
def g(k, w, h):
    """the way into a narrow hotel: polished black stone, glass doors, a desk under warm light, plants either side"""
    S = 'pl#2b2b2e'; room(k, .45, 3.75, 2.75, 3.4, '#c4a878', 'pave#c9b79c', z=-1.8, y0=.15); k.box(1.5, .15, -2.9, 3.6, 1.25, -2.4, 'pine#6a3c22', lm=6, skip='yz'); k.box(1.45, 1.25, -2.95, 3.65, 1.31, -2.33, 'pl#2b2422', lm=0, skip='yz'); face(k, .5, .15, 3.7, 2.68, -3.38, 'pine#5a3420', 6); [face(k, x - .15, 1.95, x + .15, 2.25, -3.36, 'pl#efeadf', 0) for x in (1.75, 2.25, 2.75, 3.25)]; [face(k, x - .012, 2.08, x + .012, 2.21, -3.355, 'pl#1c1d1f', 0) for x in (1.75, 2.25, 2.75, 3.25)]; face(k, .62, 1.25, 1.28, 2.15, -3.36, 'pl#c9a24a', 0); face(k, .67, 1.30, 1.23, 2.10, -3.35, 'cl#4f7a6a', 0); k.box(.47, .15, -2.6, 1.05, .52, -1.1, 'cl#7a2f2a', lm=0, skip='y'); k.box(.47, .52, -2.6, .68, .92, -1.1, 'cl#8a3a33', lm=0, skip='yx'); [k.quad((3.74, 1.3, z), (3.74, 1.3, z + .8), (3.74, 1.9, z + .8), (3.74, 1.9, z), 'cl' + c, lm=0) for z, c in ((-2.2, '#7a5a34'), (-1.1, '#3f5f78'))]; [pier(k, a, 0, b, h - .85, .06, S, -.2) for a, b in ((0, .45), (3.75, w))]; k.box(0, 2.75, -.2, w, h, .06, S, lm=6, skip='xXz'); [k.box(x, .15, -.18, x + .05, 2.75, -.12, 'me#c9a24a', lm=0, skip='yYz') for x in (.45, 1.26, 2.07, 2.88, 3.70)]; k.box(.45, 2.3, -.18, 3.75, 2.35, -.12, 'me#c9a24a', lm=0, skip='xXz'); k.box(.2, 0, 0, 4.0, .15, .7, 'pave#b5ada0', lm=8, skip='yz'); board(k, .3, 2.95, 3.9, 3.6, .06, '#4a1f1a', .07); awning(k, .6, 3.6, 2.95, 1.2, .22, 'cl#7a1c22', z0=.13, val=.2); pots(k, .02, .5, 0, .3, 1, 38, 1., 10); pots(k, 3.7, 4.18, 0, .3, 1, 39, 1., 10)
# ─── temples, communal houses, pagodas ───
@mod('m_gate', 'ground', w=4.0, h=3.6, temple=1, shut=1)
def g(k, w, h):
    """a pagoda's gate as Thái Cam's stood in 2013: ochre, an arch between two pillars with buds on their heads, a panel over it, columns of characters worn to grey strokes"""
    a = (1.15, .0, 2.85, 2.25); wall(k, w, h, [(1.15, 0, 2.85, 2.5)], .35, PO, foot='old#8f897c'); face(k, 1.15, 0, 2.85, 2.5, -2.6, 'mt#2a2c22', 3); face(k, 1.3, .3, 2.7, 2.1, -2.58, 'hedge#8a8a7a', 3); [k.quad((x, .0, -.35), (x + .7, 0, -.55), (x + .7, 2.2, -.55), (x, 2.2, -.35), 'sht#5a3224', lm=4) for x in (1.17,)]
    A = arch(k, 2.0, 2.0, .85, .42, .001, .0, P, 8, 0.); [k.quad((*A[i], .004), (*A[i + 1], .004), (A[i + 1][0], 2.52, .004), (A[i][0], 2.52, .004), PO, lm=0) for i in range(8)]
    for x in (.62, 2.92): pier(k, x, 0, x + .46, 3.1, .14, P); [k.box(x - .05, y0, 0, x + .51, y1, .20, WM, lm=0, skip='z') for y0, y1 in ((0, .30), (2.55, 2.64), (3.1, 3.2))]; face(k, x + .10, .45, x + .36, 2.40, .145, 'limefresh#e9e2cd', 4); [face(k, x + .17, .60 + i * .26, x + .29, .76 + i * .26, .149, 'mt#3a362e', 0) for i in range(7)]
    k.box(1.08, 2.62, 0, 2.92, 3.12, .08, WM, lm=8, skip='z'); [face(k, 1.45 + i * .30, 2.74, 1.65 + i * .30, 3.0, .085, 'mt#2f2c26', 0) for i in range(4)]; streak(k, .02, .6, 3.4, 1.4, 1); streak(k, 3.4, 3.98, 3.4, 1.5, 0)
    for x in (.85, 3.15):
        with k.at(x, 3.2, .07): k.lathe([(.16, 0), (.10, .08), (.19, .20), (.13, .34), (.01, .50)], P, 6)
@mod('m_hall', 'ground', w=4.0, h=3.4, temple=1, shut=1)
def g(k, w, h):
    """a hall under deep eaves: dark red leaves with bars above and panels below between round posts, a stone step, ochre at the sides"""
    flat(k, 0, 0, w, h, -.9, PO, (), 8); R = 'pl#5f2019'; flat(k, .35, .32, 3.65, 2.55, -.86, R, lm=8); s = 3.3 / 6
    for i in range(6): a = .35 + i * s; upright(k, [a, ], .32, 2.55, -.84, .02, 'bar#451610'); face(k, a + .07, 1.55, a + s - .07, 2.35, -.85, 'mt#1c0f0c', 0); upright(k, np.linspace(a + .12, a + s - .12, 4), 1.55, 2.35, -.84, .010, 'bar#6a251c'); k.box(a + .08, .5, -.86, a + s - .08, 1.35, -.845, R, lm=0, skip='z')
    for x in (.18, 3.82):
        with k.at(x, .32, -.12): k.lathe([(.15, 0), (.14, .1), (.125, .12), (.12, 2.8)], 'pl#5f2019', 8, sharp=(1,))
        with k.at(x, .20, -.12): k.lathe([(.20, 0), (.20, .12)], 'pave#b5afa2', 8)
    k.box(0, 0, 0, w, .20, .28, 'pave#a9a396', lm=8, skip='xXyz'); k.quad((0, .20, .28), (w, .20, .28), (w, .20, -.9), (0, .20, -.9), 'pave#a5785f', lm=8); k.box(0, 2.72, -.24, w, 2.96, -.02, 'pine#5a2a1c', lm=6, skip='xXz'); face(k, 1.2, 2.62, 2.8, 3.05, .0, 'pl#7a1c18', 4); [face(k, 1.45 + i * .32, 2.72, 1.67 + i * .32, 2.95, .004, 'pl#c9a24a', 0) for i in range(4)]; k.quad((0, h, -.9), (w, h, -.9), (w, h - .15, .35), (0, h - .15, .35), 'pine#5f3a28', lm=6)
# ─── what a house ends in ───
# Red and green sheet over nearly every roof by 2012, on posts or on a low pitch; steel tanks, aerials, pots along the parapet; tiles only on what is older than 1954, on villas and on temples.
def steeltank(k, x, z, y=.0, r=.42, h=1.05, leg=.34):
    """(its stand low and of stout angle iron: on thin high legs the drum hung in the air over a roof seen from the street)"""
    with k.at(x, y, z): k.lathe([(1e-3, leg), (r, leg), (r, leg + h), (r * .3, leg + h + .18)], 'me#c3c7ca', 9, sharp=(1, 2)); [k.box(sx * r * .78 - .035, 0, sz * r * .6 - .035, sx * r * .78 + .035, leg, sz * r * .6 + .035, 'mt#6d6a64', lm=0, skip='yY') for sx in (-1, 1) for sz in (-1, 1)]; k.box(-r * .86, leg - .07, -r * .7, r * .86, leg, r * .7, 'mt#6d6a64', lm=0)
    with k.at(x, y + leg + h * .42, z): k.lathe([(r + .004, 0), (r + .004, h * .16)], 'pl#2a5fb0', 9)
def aerial(k, x, z, y0, h=1.7): upright(k, [x], y0, y0 + h, z, .014, 'bar#7a7c80'); level(k, x - .5, x + .45, [y0 + h - .12], z, .009, 'bar#8f9196'); out(k, np.linspace(x - .45, x + .4, 6), y0 + h - .12, z - .3, z + .3, .005, 'bar#8f9196')
def slope(k, x0, x1, y0, z0, y1, z1, mat, under='pine#6a4a38', t=.05):
    """a pitch of a roof from its eave (y0, z0) to its ridge, seen from above and from below, its edge to the street"""
    k.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), mat, lm=8); k.quad((x0, y0 - t, z0), (x0, y1 - t, z1), (x1, y1 - t, z1), (x1, y0 - t, z0), under, lm=5); k.quad((x0, y0 - t, z0), (x1, y0 - t, z0), (x1, y0, z0), (x0, y0, z0), mat, lm=0)
@mod('t_parapet', 'top', street=1, lane=1)
def t(k, w, h): flat(k, 0, 0, w, .82, 0, PO, (), 10); k.box(0, .82, -.18, w, .92, .06, CO, lm=8, skip='xX'); k.quad((w, 0, -.12), (0, 0, -.12), (0, .82, -.12), (w, .82, -.12), P, lm=6)
@mod('t_balus', 'top', street=1)
def t(k, w, h): W_ = 'limefresh#e6e0d0'; k.box(0, 0, -.16, w, .12, .08, W_, lm=8, skip='xXz'); k.box(0, .80, -.16, w, .92, .06, W_, lm=8, skip='xX'); [k.box(x, 0, -.2, x + .22, 1.0, .09, W_, lm=8, skip='yz') for x in (0, w - .22)]; [_bal(k, x, .12, -.05, .68, W_, .065) for x in np.linspace(.40, w - .40, 14)]
@mod('t_tin', 'top', h=2.6, street=1, lane=1)
def t(k, w, h):
    """the top terrace under a sheet on posts: washing, a tank, the head of the stair behind"""
    flat(k, 0, 0, w, .78, 0, PO, (), 10); k.box(0, .78, -.14, w, .86, .04, CO, lm=8, skip='xXz'); upright(k, [.08, w / 2, w - .08], .8, 2.42, -.07, .026, 'bar#5a6a74'); slope(k, -.12, w + .12, 2.34, .62, 2.72, -2.6, 'tin#8f4a40', 'tin#8a7f78'); face(k, 0, .4, w, 2.6, -2.3, 'old' + CEM, 6); face(k, 2.4, .4, 3.2, 2.2, -2.29, 'mt#4a3a30', 4); clothes(k, .3, 3.9, 2.12, -.8, 7, 41); steeltank(k, .75, -1.7, .3); pots(k, 1.5, 3.9, .86, -.05, 3, 43, .5)
@mod('t_rail', 'top', street=1, lane=1)
def t(k, w, h):
    """a low wall with an iron rail, crowded with pots; behind it the steel tank and the aerial"""
    flat(k, 0, 0, w, .40, 0, PO, (), 8); k.box(0, .40, -.14, w, .47, .05, CO, lm=8, skip='xXz'); upright(k, np.arange(.1, w, .15), .47, 1.02, -.05, .008, 'bar#3a4a44'); level(k, 0, w, [.98], -.05, .018, 'bar#3a4a44'); pots(k, .1, 2.6, .30, -.32, 5, 45, .75, 8); steeltank(k, 3.3, -1.5, .2); aerial(k, 1.7, -1.9, .3, 1.8)
@mod('t_flat', 'top', street=1, slab=1, inst=1)
def t(k, w, h):
    """a slab that runs out over the wall, its edge black with rain; what the last floor has built on it"""
    k.quad((0, .28, .62), (0, .28, 0), (w, .28, 0), (w, .28, .62), 'old#b5afa2', lm=6); flat(k, 0, 0, w, .28, 0, PO, (), 6); flat(k, 0, .28, w, .52, .62, 'old#b0a999', (), 8); k.quad((0, .52, .62), (w, .52, .62), (w, .52, -.6), (0, .52, -.6), 'old#8a857a', lm=4); steeltank(k, .8, -1.9, .3); aerial(k, 2.9, -2.2, .4, 1.6)
@mod('t_hip', 'top', street=1, lane=1)
def t(k, w, h):
    """a low pitch of sheet over the last floor, its gutter along the street"""
    flat(k, 0, 0, w, .42, 0, PO, (), 8); slope(k, -.1, w + .1, .40, .75, 1.45, -3.6, 'tin#5f86a0', 'mt#8a857a'); k.box(-.1, .30, .70, w + .1, .42, .82, 'mt#7f8a86', lm=0, skip='xXz'); [k.box(x, -.1, .02, x + .05, .36, .07, 'mt#6a6c68', lm=0, skip='yYz') for x in (.4, w - .45)]
@mod('t_tile', 'top', street=1, era='quarter')
def t(k, w, h):
    """a roof of small old tiles that comes down to the street between the two party walls, which step up beyond it and end in a pillar"""
    flat(k, 0, 0, w, .30, 0, PO, (), 8); slope(k, .16, w - .16, .16, .62, 2.05, -3.0, 'ngoi', 'pine#5a3a28', .07); [k.box(x, .06, .0, x + .06, .16, .58, 'pine#4a3022', lm=0, skip='yz') for x in np.arange(.35, w - .3, .52)]
    for x0, x1 in ((0, .17), (w - .17, w)):
        S = [(.05, .55), (-1.05, .98), (-2.1, 1.62), (-3.0, 2.28)]
        for (za, ya), (zb, yb) in zip(S[:-1], S[1:]): [k.quad(*(((x, ya - .55, zb), (x, ya - .55, za), (x, ya + .12, za), (x, ya + .12, zb)) if s < 0 else ((x, ya - .55, za), (x, ya - .55, zb), (x, ya + .12, zb), (x, ya + .12, za))), P, lm=6) for x, s in ((x0, -1), (x1, 1))]; k.quad((x0, ya + .12, za), (x1, ya + .12, za), (x1, ya + .12, zb), (x0, ya + .12, zb), CO, lm=0); k.quad((x0, ya - .3, za), (x1, ya - .3, za), (x1, ya + .12, za), (x0, ya + .12, za), P, lm=0)
        k.box(x0 - .03, -.05, -.06, x1 + .03, .78, .22, P, lm=8, skip='z'); k.box(x0 - .06, .78, -.10, x1 + .06, .86, .26, CO, lm=0)
@mod('t_ped', 'top', street=1, era='french')
def t(k, w, h):
    """the head of a front of the French years: a cornice, a breast wall swept up to a round pediment, its shield left blank, an urn at either end"""
    k.box(0, 0, -.1, w, .14, .20, P, lm=8, skip='xXz'); k.box(0, .14, -.1, w, .22, .28, PO, lm=0, skip='xXz'); X = np.linspace(0, w, 15); Y = .62 + .82 * np.where(np.abs(X - w / 2) < 1.35, np.sqrt(np.clip(1 - ((X - w / 2) / 1.35) ** 2, 0, 1)) * .9 + .1, 0)
    skin(k, [(0, .22, 0), (w, .22, 0)] + [(x, y, 0) for x, y in zip(X[::-1], Y[::-1])], None, (w / 2, .5, 9), P, 10); skin(k, [(0, .22, -.14), (w, .22, -.14)] + [(x, y, -.14) for x, y in zip(X[::-1], Y[::-1])], None, (w / 2, .5, -9), P, 6); [k.quad((X[i], Y[i], .06), (X[i + 1], Y[i + 1], .06), (X[i + 1], Y[i + 1], -.18), (X[i], Y[i], -.18), CO, lm=0) for i in range(14)]; [k.quad((X[i], Y[i] - .09, .06), (X[i + 1], Y[i + 1] - .09, .06), (X[i + 1], Y[i + 1], .06), (X[i], Y[i], .06), 'old#b5ab96', lm=0) for i in range(14)]
    s = np.linspace(0, 2 * np.pi, 11)[:-1]; skin(k, [(w / 2 + .42 * math.cos(q), .80 + .30 * math.sin(q), .05) for q in s], None, (w / 2, .8, 9), 'limefresh#d9cfb2', 6); streak(k, .1, 1.3, .60, .38, 1); streak(k, 2.9, 4.1, .60, .38, 0)
    for x in (.18, w - .18):
        with k.at(x, .62, -.04): k.lathe([(.10, 0), (.07, .10), (.17, .30), (.10, .44), (.02, .56)], P, 7)
@mod('t_neo', 'top', street=1, era='new')
def t(k, w, h):
    """a small gable to the street under dark red tiles, a round eye in it: the alley houses of the 1990s and 2000s"""
    k.box(0, 0, -.1, w, .16, .22, P, lm=8, skip='xXz'); skin(k, [(.25, .16, 0), (w - .25, .16, 0), (w / 2, 1.75, 0)], None, (w / 2, .6, 9), P, 10); s = np.linspace(0, 2 * np.pi, 11)[:-1]; skin(k, [(w / 2 + .26 * math.cos(q), .82 + .26 * math.sin(q), .006) for q in s], None, (w / 2, .8, 9), 'gl#2c363a', 0); a, b = np.array([.0, .10]), np.array([w / 2, 1.92])
    for sg in (1, -1):
        f = (lambda x: x) if sg > 0 else (lambda x: w - x); p = lambda q, z, d=0.: (f(q[0]), q[1] - d, z); Q = [p(a, .30), p(a, -2.6), p(b, -2.6), p(b, .30)]; k.quad(*(Q[::-1] if sg > 0 else Q), 'clay#a88a80', lm=8); E = [p(a, .30, .10), p(b, .30, .10), p(b, .30), p(a, .30)]; k.quad(*(E if sg > 0 else [E[1], E[0], E[3], E[2]]), 'limefresh#e6e0d0', lm=0); U_ = [p(a, .30, .10), p(a, -.1, .10), p(b, -.1, .10), p(b, .30, .10)]; k.quad(*(U_ if sg > 0 else U_[::-1]), 'limefresh#d9d3c4', lm=0)
@mod('t_villa', 'top', w=3.6, villa=1)
def t(k, w, h):
    """a steep roof of red tiles that comes far out over the wall on brackets of dark wood"""
    flat(k, 0, 0, w, .5, 0, PO, (), 8); slope(k, 0, w, -.02, .92, 2.95, -2.35, 'clay#c4a294', 'pine#5f3a2a', .08); R = 'bar#5a2f22'
    for x in (.45, 2.25): bars(k, [(x, -.62, .03), (x, -.62, .03), (x, .30, .04)], [(x, .04, .80), (x, .34, .03), (x, .04, .84)], .034, R, (1., .2, .3))
    [k.box(x, .02, .1, x + .05, .10, .88, 'pine#5f3a2a', lm=0, skip='zY') for x in np.arange(.15, w, .60)]; level(k, 0, w, [-.03], .95, .05, 'bar#8a8a80')
@mod('t_temple', 'top', w=4.0, temple=1)
def t(k, w, h):
    """old tiles in a long sweep to a ridge of plaster"""
    P_ = [(-.06, .95), (.42, .1), (1.15, -.95), (2.15, -2.1)]
    for (ya, za), (yb, zb) in zip(P_[:-1], P_[1:]): k.quad((0, ya, za), (w, ya, za), (w, yb, zb), (0, yb, zb), 'ngoi#ffe9dc', lm=8)
    k.quad((0, -.12, .95), (0, .34, .1), (w, .34, .1), (w, -.12, .95), 'pine#5a3426', lm=5); k.quad((0, -.13, .95), (w, -.13, .95), (w, -.05, .95), (0, -.05, .95), 'pine#6a4030', lm=0); [k.box(x, -.10, .2, x + .07, .02, .92, 'pine#4a2a1e', lm=0, skip='zY') for x in np.arange(.2, w, .5)]; k.box(0, 2.10, -2.28, w, 2.42, -2.02, 'old#b5aa94', lm=8, skip='xXyz'); flat(k, 0, 0, w, .2, 0, PO, (), 6)
@mod('x_hatch', 'floor', w=1.1, h=1.2, extra=1)
def u(k, w, h): k.box(0, 0, -.02, w, h, .02, 'pl#8f9a94', lm=0, skip='z'); face(k, .08, .08, w - .08, h - .08, .021, 'gl#2c3436', 6); upright(k, np.arange(.18, 1.0, .125), .06, h - .06, .032, .007, 'bar#b5b8b0')
# ─── blocks of flats whose doors give on a gallery along the street (khu tập thể Giảng Võ, about 1980: B1, B5, B6, B8 and the end of A5, photographed from the street in 2017) ───
# Fins of bare concrete from the ground to the roof, a room's width apart; between them on every floor the gallery's breast, once ochre, black with rain, and a metre and a half behind it the flats' doors and windows.
# One household has let plants hang over the breast, the next has put up bars, a sheet, a blind. Two such bays side by side make one fin of their two halves.
GW, GH, GD, FI, FC = 3.2, 3.0, 1.45, 'old#8b8475', 'concrete#b5ad9d'
def fins(k, w, h, z0=-GD, z1=.34): [k.box(a, 0, z0, b, h, z1, FC, lm=8, skip='yYz') for a, b in ((0, .11), (w - .11, w))]
def gallery(k, w, h, bare=0):
    """a bay of it: the flat's own wall far back, ceiling and floor, the breast with its coping, the slab's edge"""
    T = h - .15; a, b = (.42, .0, 1.22, 2.04), (1.66, .95, 2.74, 2.0); k.panel((0, 0, -GD), (1., 0, 0), (0, 1., 0), w, T, P, [a, b], 8); sash(k, *a, -GD - .06, 1, 'pl#5d7466', 'pl#4c6156', bars=(.52,)); sash(k, *b, -GD - .06, 2, 'pl#5d7466', 'gl#20272a', bars=(.6,))
    k.quad((0, .0, 0), (w, .0, 0), (w, .0, -GD), (0, .0, -GD), 'concrete#85796a', lm=6); k.quad((0, T, 0), (0, T, -GD), (w, T, -GD), (w, T, 0), 'limefresh#b9b09c', lm=8); k.box(0, T, -.06, w, h, .05, FI, lm=8, skip='xXz')
    if not bare: flat(k, .11, 0, w - .11, .82, 0, PO, (), 10); k.quad((w - .11, 0, -.10), (.11, 0, -.10), (.11, .82, -.10), (w - .11, .82, -.10), P, lm=5); k.box(.11, .82, -.13, w - .11, .90, .04, FI, lm=8, skip='xX'); streak(k, .3, w - .3, .80, .62, 0, .003)
    fins(k, w, h)
@mod('k_gal', 'floor', late=.3, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """the gallery as it was built, a line with a towel and a shirt left on it"""
    gallery(k, w, h); clothes(k, 1.9, 2.9, 2.35, -.62, 2, 79)
@mod('k_gal2', 'floor', late=.3, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """bars from the breast to the ceiling, pots behind them, a creeper through them"""
    gallery(k, w, h); c = 'bar#7f8a86'; upright(k, np.arange(.18, w - .12, .155), .90, h - .15, .02, .008, c); level(k, .11, w - .11, [1.35, 2.2], .022, .010, c); pots(k, .3, 2.0, .90, -.24, 4, 72, .5, 8); plants.bush(k, 1.5, -.25, 3.0, .28, .62, .95, 16, 'fine', .5, 73); plants.hang(k, (1.4, .05), (3.05, .05), .12, .98, 16, (0, 1), 'vine', .42, 74)
@mod('k_gal3', 'floor', late=.3, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """shut in with a sheet and a row of panes, a cloth let down over the rest"""
    gallery(k, w, h); q = (.35, 1.30, 1.95, 2.25); T = h - .15; flat(k, .11, .90, 2.10, T, -.03, 'tin#8ea3ad', [q], 10); sash(k, *q, -.07, 3, 'pl#c9cdc8', 'gl#39454a'); skin(k, [(2.10, 1.25, .05), (w - .11, 1.18, .10), (w - .11, T, .0), (2.10, T, .0)], None, (2.6, 2., 9), 'cl#8a7a5e', 8); ac(k, 2.55, .16, .0)
@mod('k_gal4', 'floor', late=.3, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """a garden: pots on the breast, a bush that hangs far down over it"""
    gallery(k, w, h); pots(k, .25, 2.95, .90, -.04, 5, 75, .6, 9); plants.bush(k, .3, -.2, 2.7, .55, .50, 1.05, 30, 'broad', .55, 76); plants.hang(k, (.3, .08), (2.8, .08), -.25, .95, 26, (0, 1), 'vine', .5, 77)
@mod('k_side', 'floor', late=.12, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """the last bay and the gable: a plain ochre wall, a window with green shutters, a unit hung beside it"""
    q = (1.05, .95, 2.15, 2.25); wall(k, w, h, [q], .16, PO, cheek=P); louvres(k, *q, -.10, '#46705c', 2); sill(k, .95, 2.25, .95, .08, .07, FI); streak(k, .8, 2.4, .86, .74, 0); k.box(0, h - .13, 0, w, h, .03, FI, lm=8, skip='xXz'); ac(k, 2.72, .5)
@mod('k_stairs', 'floor', late=.35, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """where the stairs are: nothing behind the breast but the dark and the underside of a flight"""
    T = h - .15; face(k, 0, 0, w, T, -3.2, 'limefresh#7d7363', 4); k.quad((0, 0, 0), (w, 0, 0), (w, 0, -3.2), (0, 0, -3.2), 'concrete#756c5e', lm=5); k.quad((0, T, 0), (0, T, -3.2), (w, T, -3.2), (w, T, 0), 'limefresh#8f8674', lm=6); k.box(0, T, -.06, w, h, .05, FI, lm=8, skip='xXz')
    k.quad((.2, .1, -1.7), (.2, .1, -2.9), (w - .2, T, -2.9), (w - .2, T, -1.7), 'limefresh#8f8674', lm=6); k.quad((.2, .1, -1.7), (w - .2, T, -1.7), (w - .2, T + .14, -1.7), (.2, .24, -1.7), FI, lm=0); [upwall(k, *(((x, 0, -3.2), (x, 0, 0), (x, T, 0), (x, T, -3.2)) if x < 1 else ((x, 0, 0), (x, 0, -3.2), (x, T, -3.2), (x, T, 0))), 'old#7d7364', 6) for x in (.11, w - .11)]
    flat(k, .11, 0, w - .11, .86, 0, 'old#8f8676', (), 10); k.quad((w - .11, 0, -.10), (.11, 0, -.10), (.11, .86, -.10), (w - .11, .86, -.10), FI, lm=5); k.box(.11, .86, -.13, w - .11, .93, .04, FI, lm=8, skip='xX'); streak(k, .3, w - .3, .84, .62, 0, .003); fins(k, w, h)
@mod('k_under', 'ground', late=.2, w=GW, h=GH + .3, slab=1, khu=1, shut=1)
def g(k, w, h):
    """the foot of it: open between the fins, dark, a door far back; the shops are built out before it"""
    D = 3.4; T = h - .16; a = (.5, .0, 1.4, 2.1); flat(k, 0, 0, w, T, -D, 'old#9a8e78', [a], 5); irondoor(k, *a, -D - .05, '#6f7d74'); k.quad((0, .004, 0), (w, .004, 0), (w, .004, -D), (0, .004, -D), 'concrete#7f786b', lm=6); k.quad((0, T, 0), (0, T, -D), (w, T, -D), (w, T, 0), 'limefresh#a39a86', lm=6)
    k.box(0, T, -.06, w, h, .05, FI, lm=8, skip='xXz'); fins(k, w, h, -.6); meters(k, 1.75, 1.35, -D, 3)
@mod('t_slab', 'top', w=GW, khu=1)
def t(k, w, h):
    """the roof's slab, thin and black with rain, run out as far as the fins, a low edge behind it"""
    k.box(0, 0, -.8, w, .20, .36, FI, lm=8, skip='xXz'); flat(k, 0, .20, w, .42, -.30, 'old#8f8676', (), 6); k.quad((0, .42, -.30), (w, .42, -.30), (w, .42, -.8), (0, .42, -.8), 'concrete#857d6e', lm=4)
@mod('k_gal5', 'floor', late=.3, w=GW, h=GH, slab=1, khu=1)
def u(k, w, h):
    """washing on a pole, a unit on the breast, a pot"""
    gallery(k, w, h); clothes(k, 1.0, 2.9, 2.35, -.42, 5, 78); ac(k, .75, .12, .0); pots(k, 2.2, 2.9, .90, -.05, 1, 80, .5, 8)
# The same galleries with their fins painted as the breasts are, and a roof whose edge is a red gone brown: the row of four storeys on the south side of Kim Mã by Vạn Bảo (his pictures of 23/11/2010 and 1/5/2011; 11/10/2014)
def painted(f):
    def u(k, w, h):
        global FI, FC; was = FI, FC; FI, FC = 'paintold', 'paintold'
        try: f(k, w, h)
        finally: FI, FC = was
    u.__doc__ = f.__doc__; return u
for n_ in ('gal', 'gal2', 'gal3', 'gal4', 'gal5', 'side'): mod('r_' + n_, 'floor', late=.3 if n_ != 'side' else .12, w=GW, h=GH, slab=1, khu=1)(painted(MODS['k_' + n_]['build']))
@mod('t_red', 'top', w=GW, h=.5, khu=1)
def t(k, w, h):
    """the roof's edge run out over the fins, a dark red that rain has made brown; an aerial and a low cistern far back"""
    k.box(0, .06, -.9, w, .50, .40, 'old#6d4540', lm=8, skip='xXz'); k.box(0, 0, -.1, w, .06, .30, 'old#52352f', lm=6, skip='xXz'); aerial(k, 1.1, -2.6, .3, 1.5); k.box(1.9, .3, -3.4, 2.9, .86, -2.5, 'old#6f6a62', lm=4)
# The long blocks of the diplomatic quarter over against it, a pale yellow: on every floor two shelves of cement run the whole length, over the windows and under them, and between a narrow window and a wide one hang two units, one over the other (11/10/2014)
@mod('y_win', 'floor', late=.12, w=4.2, h=3.3, inst=1)
def u(k, w, h):
    a, b = (.30, .92, 1.30, 2.32), (2.16, .92, 4.00, 2.32); Y = 'limefresh#f0e6c4'; wall(k, w, h, [a, b], .16, P); sash(k, *a, -.16, 2, 'pl#d9dad4', 'gl#33403f'); sash(k, *b, -.16, 4, 'pl#d9dad4', 'gl#33403f')
    k.box(0, 2.46, 0, w, 2.58, .46, Y, lm=8, skip='xXz'); k.box(0, .70, 0, w, .84, .34, Y, lm=8, skip='xXz'); [ac(k, 1.73, y_) for y_ in (.98, 1.66)]; streak(k, .4, 1.6, .69, .4, 0); streak(k, 2.4, 3.8, .69, .34, 1)
@mod('w_pylon', 'wall', w=8.6, h=7.2, gate=1, open=1, khu=1)
def g(k, w, h):
    """the old gate of a school on Nam Cao (2017): two slabs of concrete of unequal height, a beam run through both of them and out over the way in, a leaf of rusty sheet, a bougainvillea grown over the pier"""
    pier(k, 0, 0, .75, 2.35, .22, PO, -.22); k.box(-.04, 2.35, -.26, .79, 2.44, .26, CO, lm=8); k.quad((.75, 0, -.22), (0, 0, -.22), (0, 2.35, -.22), (.75, 2.35, -.22), P, lm=6)
    for a, b, z0, z1, t in ((4.95, 5.70, -.50, .45, 7.2), (6.75, 7.50, .05, 1.0, 6.05)): pier(k, a, 0, b, t, z1, PO, z0); k.quad((b, 0, z0), (a, 0, z0), (a, t, z0), (b, t, z0), P, lm=6); k.box(a, t - .02, z0, b, t, z1, 'old#b9ab8c', lm=6, skip='xXzZy')
    k.box(.30, 4.12, -.18, 8.45, 4.74, .24, 'limefresh#c79257', lm=10); k.box(.30, 4.74, -.18, 8.45, 4.76, .24, 'old#a5784a', lm=4, skip='y')
    R = 'painttin#b06a4c' if 0 else 'mt#a4583c'; k.box(.80, .12, -.10, 2.95, 1.95, -.05, R, lm=8); upright(k, np.arange(.88, 2.95, .17), 1.95, 2.18, -.075, .012, 'bar#7f4a34'); [k.box(.80, y, -.05, 2.95, y + .05, -.02, 'mt#8a4a34', lm=0, skip='z') for y in (.5, 1.2)]; k.box(5.70, .05, -.06, 6.75, 2.25, .0, R, lm=8)
    plants.bush(k, -.5, -.5, 2.2, .7, 1.35, 1.7, 46, 'broad', .6, 81); plants.bush(k, -.3, .1, 1.9, .75, 1.6, 1.35, 16, 'fine', .42, 82, '#ff5fc8'); plants.hang(k, (-.4, .28), (1.5, .28), .5, 1.9, 22, (0, 1), 'vine', .55, 83)
