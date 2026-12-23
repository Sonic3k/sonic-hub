"""The long front to the street, storey by storey and flat by flat: cages, glazed-in balconies, sheets, blinds, washing — after two street pictures of April 2017 (geo/svpts.py), set by 507's own width; the wing that stands across its north end
by the same two and by the film of June 2013 from our own cage (3109: 268-272 s). What had changed in those four years nobody can say; bars and awnings of this age do not come and go."""
from quarter import *
XB, XF = 10.50, 11.50                                                       # the wall behind the balconies, the edge of their slabs
UNIT = {7: (-.11, 6.32), 6: (-6.55, -.11), 5: (-13.05, -6.55)}               # flat ..07, ..06, ..05: from north to south
YF = {5: 0., 4: -3.2, 3: -6.4, 2: -9.6, 1: -12.8}; ST = 3.2
CONC, DARK = 'greywash#b7a88c', 'gl#2b2a28'
def bars(k, z0, z1, y0, y1, x, c, dz=.12, dy=.42, t=.013, ends=True, xb=XB):
    """upright bars close together, a few flat ones across, and the two ends"""
    [k.box(x - t / 2, y0, z, x + t / 2, y1, z + t, c, lm=0, skip='yYx') for z in np.arange(z0, z1, dz)]; [k.box(x - .012, y, z0, x + .004, y + .022, z1, c, lm=0, skip='zZx') for y in np.arange(y0, y1 + .01, dy)]; [k.box(x - .02, y0, z, x + .015, y1, z + .035, c, lm=0) for z in (z0, (z0 + z1) / 2, z1 - .035)]
    if ends: [k.box(xb, y, z, x, y + .02, z + .018, c, lm=0, skip='xX') for z in (z0, z1 - .018) for y in np.arange(y0, y1 + .01, .3)]
def slats(k, z0, z1, y0, y1, x, c, dy=.125, h=.042, posts=4, ends=True, xb=XB):
    """flat bars laid level, close together, on a few posts: the look of 507's own cage"""
    [k.box(x - .01, y, z0, x + .012, y + h, z1, c, lm=0, skip='zZx') for y in np.arange(y0, y1, dy)]; [k.box(x - .03, y0 - .02, z, x - .008, y1, z + .04, c, lm=0) for z in np.linspace(z0, z1 - .04, posts)]
    if ends: [k.box(xb, y, z, x, y + h, z + .012, c, lm=0, skip='xX') for z in (z0, z1 - .012) for y in np.arange(y0, y1, dy)]
def glazed(k, z0, z1, y0, y1, x, n=3, c='pl#dfe2e1', skirt='tin#cfd3d1', glass='gl#5c6a6e', curtain=None):
    """a balcony shut in with sliding windows over a skirt of ribbed sheet"""
    ym = y0 + (y1 - y0) * .40; k.box(x - .03, y0, z0, x, ym, z1, skirt, lm=10); k.box(x - .03, ym, z0, x - .015, y1, z1, glass, lm=8)
    if curtain: k.box(x - .06, ym + .05, z0 + .05, x - .035, y1 - .04, z1 - .05, curtain, lm=8)
    [k.box(x - .03, ym, z, x + .02, y1, z + .055, c, lm=0) for z in np.linspace(z0, z1 - .055, n + 1)]; [k.box(x - .03, y, z0, x + .025, y + .055, z1, c, lm=0) for y in (ym, y1 - .055, ym + (y1 - ym) * .72)]
def awn(k, z0, z1, xa, ya, xb, yb, mat, under='mt#4a3f36', ribs=4):
    """a sheet roof from the wall (xa, ya) down to its edge (xb, yb)"""
    q = [(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)]; skin(k, q, None, (xa + 3, ya + 40, (z0 + z1) / 2), mat, 8); skin(k, [np.array(p) - [0, .015, 0] for p in q], None, (xa, ya - 40, (z0 + z1) / 2), under, 4); k.box(xb - .012, yb - .05, z0, xb + .006, yb + .004, z1, under, lm=0)
    [k.tube([(xa, ya - .06, z), (xb - .03, yb - .04, z)], .013, under, n=4) for z in np.linspace(z0 + .1, z1 - .1, ribs)]
CL = ('#c0483c', '#e6e2d6', '#5a7fb0', '#d2a23c', '#7d9a78', '#a87a98', '#3f4a58', '#d98fa0', '#cfd8dc', '#8a3f4a')
def garment(k, kind, c, seed):
    """one thing hung up to dry: from the pole down, its middle at x 0"""
    g = np.random.default_rng(seed); ph, am = g.uniform(0, 6.28), g.uniform(.012, .03); wave = lambda x, v: am * np.sin(x * 17 + ph) * (.3 + v) + .012 * np.sin(v * 9 + ph)
    def piece(L, R, nu=4, nv=4):
        """a strip between two edges, each given down its length (v 0…1)"""
        def f(u, v): (x0, y0), (x1, y1) = L(v), R(v); x = (x0 + v * 0) * (1 - u) + (x1 + v * 0) * u; return np.array([x, (y0 + v * 0) * (1 - u) + (y1 + v * 0) * u, wave(x, v)])
        k.sheet(f, nu, nv, 'cl' + c, two=True, lm=0)
    if kind == 'shirt':
        w, h = g.uniform(.19, .24), g.uniform(.55, .70); k.tube([(-w * .8, -.05, 0), (0, .02, 0), (w * .8, -.05, 0)], .005, 'pl#8a9aa0', n=4); piece(lambda v: (-w * (.92 + .08 * v), -.03 - h * v), lambda v: (w * (.92 + .08 * v), -.03 - h * v)); l = g.uniform(.16, .5)
        for s in (-1, 1): piece(lambda v: (s * w * .72 + s * v * l * .30, -.02 - .03 * v - v * l * .88), lambda v: (s * w * .98 + s * (.10 + v * l * .36), -.05 - v * l * .80), 2, 3)
    elif kind == 'trousers':
        w, h = g.uniform(.15, .19), g.uniform(.8, .98)
        for s in (-1, 1): piece(lambda v: (s * .004, -h * v), lambda v: (s * w * (1 - .16 * v) + s * .02 * v, -h * v), 3, 5)
    elif kind == 'cloth': w, h = g.uniform(.45, .8), g.uniform(.7, 1.05); piece(lambda v: (-w / 2, -h * v), lambda v: (w / 2, -h * v * 1.01), 7, 4)
    else: w, h = g.uniform(.15, .22), g.uniform(.4, .65); piece(lambda v: (-w, -h * v), lambda v: (w, -h * v), 4, 4)
def wash(k, a0, a1, y, at, n, seed, axis='z'):
    """washing on a pole, along the front (axis z) or along the lane (x)"""
    g = np.random.default_rng(seed); k.cyl((at, y + .02, a0) if axis == 'z' else (a0, y + .02, at), (at, y + .02, a1) if axis == 'z' else (a1, y + .02, at), .012, 'me#a9acb0', n=5); q = a0 + .3; i = 0
    while i < n and q < a1 - .2:
        kind = ('shirt', 'shirt', 'towel', 'trousers', 'cloth', 'shirt')[g.integers(6)]; c = CL[g.integers(len(CL))]; w = dict(shirt=.40, towel=.38, trousers=.36, cloth=.72)[kind]
        with (k.at(at, y, q + w / 2, ry=90 + g.uniform(-14, 14)) if axis == 'z' else k.at(q + w / 2, y, at, ry=g.uniform(-14, 14))): garment(k, kind, c, seed * 31 + i)
        q += w + g.uniform(.03, .22); i += 1
def back(k, z0, z1, y, c='stucco#a9b8a4', door='gl#46524e', h=3.0):
    """the wall behind an open balcony with its door and window"""
    k.quad((XB, y, z1), (XB, y, z0), (XB, y + h, z0), (XB, y + h, z1), c, lm=6); m = (z0 + z1) / 2; k.box(XB, y, m - 1.05, XB + .03, y + 2.15, m - .15, door, lm=5); k.box(XB, y + .9, m + .1, XB + .03, y + 2.1, m + 1.1, door, lm=5); [k.box(XB + .03, y + a, m + b, XB + .05, y + a + .05, m + b + 1.0, 'pl#c9cdc9', lm=0) for a, b in ((.9, .1), (2.05, .1), (2.1, -1.05))]
def box_ac(k, x, y, z):
    with k.at(x, y, z, ry=90): acbox(k)
def plate(k, y, z0, z1, x=XF, c=CONC, t=.2): k.box(XB - .02, y - t, z0, x, y, z1, c, lm=9)
def eastfront(k):
    H = ST - .2; mid = {u: (a + b) / 2 for u, (a, b) in UNIT.items()}
    with k.light(8):
        # the slabs' edges and the walls between neighbours, storey after storey
        for n in (5, 4, 3, 2): [plate(k, YF[n], a, b) for u, (a, b) in UNIT.items() if not (n == 5 and u == 7)]
        k.box(XB - .02, YF[2] - .2, -6.62, XF, 2.75, -6.48, CONC, skip='yY', lm=8); k.box(XB - .02, YF[2] - .2, -.18, XF, -.2, -.04, CONC, skip='y', lm=8); k.box(XF - .05, -.2, -.14, XF, 2.75, -.08, 'mt#6d6458', lm=0)
        k.box(XB - .02, YF[2] - .2, -13.05, XF - .1, 2.75, -12.93, CONC, skip='yY', lm=6)
    a7, b7 = UNIT[7]; a6, b6 = UNIT[6]; a5, b5 = UNIT[5]; m7, m6, m5 = mid[7], mid[6], mid[5]
    # fifth: 506 half open behind thin bars over a band of grey sheets, half shut in; 505 one long cage with green behind the washing
    y = 0.; back(k, m6, b6, y, 'stucco#b9b2a2'); bars(k, m6 + .06, b6 - .1, y + .72, y + 2.72, XF + .02, 'mt#b9b6aa', .13, .5); k.box(XF - .02, y + .02, a6 + .1, XF + .03, y + .70, b6 - .1, 'tin#a9a598', lm=12); box_ac(k, XF - .28, y + 1.62, b6 - .75); k.box(XF - .4, y + .72, m6 + .5, XF + .1, y + .8, m6 + 1.6, 'mt#6d6a62', lm=0); plants.bush(k, XF - .35, m6 + .5, XF + .1, m6 + 1.6, y + .8, .5, 60, 'broad', .36, 601)
    k.box(XF - .02, y + .72, a6 + .1, XF + .02, y + 2.72, m6 - .03, 'tin#d3d0c2', lm=12); k.box(XF + .02, y + 1.35, m6 - 1.75, XF + .035, y + 2.25, m6 - .65, 'gl#4a5458', lm=8); [k.box(XF + .02, y + 1.31, z, XF + .05, y + 2.29, z + .045, 'pl#dfe1dc', lm=0) for z in (m6 - 1.78, m6 - 1.22, m6 - .66)]
    back(k, a5, b5, y, 'stucco#9fc4a4', 'gl#58706a'); bars(k, a5 + .05, b5 - .1, y + .05, y + 2.7, XF + .32, 'mt#4f7f6a', .14, .44); wash(k, m5 + .3, b5 - .3, y + 2.4, XF + .05, 9, 602); wash(k, m5 - .2, b5 - .9, y + 2.1, XB + .55, 6, 603); glazed(k, a5 + .2, m5 - .1, y + .02, y + 2.6, XF, 4, 'pl#8fb6a6', 'tin#7fa391'); k.box(XB, y - .24, a5 + .05, XF + .4, y - .02, b5 - .06, 'mt#4a3a30', lm=8); box_ac(k, XF + .12, y + .25, m5 + .2)
    awn(k, a5, b5, XB, y + 3.02, XF + .75, y + 2.68, 'tin#6f6a62'); awn(k, a6, b6, XB, y + 3.05, XF + .35, y + 2.86, 'tin#8a867c')
    # fourth: 407 white bars over pale green; 406 shut in with white windows; 405 dark green with a conditioner and white washing
    y = YF[4]; back(k, a7, b7, y, 'stucco#aecdb8', 'gl#6d8f86'); [bars(k, p + .04, q - .04, y + .05, y + 2.72, XF + .30, 'mt#cfd0c8', .13, .55) for p, q in ((a7 + .05, m7), (m7, b7))]; wash(k, m7 + .3, b7 - .7, y + 2.3, XF - .1, 8, 604); wash(k, a7 + 1.4, m7 - .2, y + 2.35, XF - .1, 5, 605); k.box(XF - .35, y + .02, a7 + .2, XF + .2, y + .75, a7 + 1.2, 'cl#a8392c', lm=0); k.box(XB, y - .24, a7, XF + .36, y - .03, b7 + .05, 'mt#4a3f36', lm=8); awn(k, a7 - .05, b7 + .25, XB, y + 2.98, XF + .40, y + 2.76, 'tin#6d675c')
    [glazed(k, p + .1, q - .1, y + .02, y + 2.72, XF + .02, 3, curtain='cl#c9ccd0' if q == b6 else 'cl#b5bfc8') for p, q in ((a6, m6), (m6, b6))]; [k.box(XF + .06, y + .3 + i * .52, a6 + .1, XF + .068, y + .315 + i * .52, b6 - .1, 'mt#a9a79c', lm=0) for i in range(5)]; awn(k, a6, b6, XB, y + 3.0, XF + .5, y + 2.74, 'tin#8f8b80')
    back(k, a5, b5, y, 'stucco#4f7a66', 'gl#7a3f34'); bars(k, a5 + .05, b5 - .1, y + .05, y + 2.55, XF + .25, 'mt#41604f', .15, .5); box_ac(k, XF + .02, y + 1.25, m5 - .6); wash(k, m5 - .1, b5 - .8, y + 2.25, XF - .1, 7, 606); k.box(XF - .5, y + .02, m5 + 1.2, XF + .1, y + 1.1, b5 - .2, 'gl#8fa79f', lm=6); k.box(XB, y - .24, a5, XF + .3, y - .03, b5, 'pl#b9a23c', lm=8); awn(k, a5, b5, XB, y + 3.05, XF + .6, y + 2.62, 'tin#3f5a4c')
    # third: 307 blue striped blinds let down behind a low white cage, a cream eave over them; 306 a green eave, chequered boards, washing; 305 rust-red bars
    y = YF[3]; back(k, a7, b7, y, 'stucco#8fa3a8'); X_ = XF + .72; slats(k, a7 + .05, b7 + .3, y + .06, y + 1.0, X_, 'mt#c9cdca', .15, .03, 5); k.box(XB, y - .22, a7, X_ + .05, y - .02, b7 + .34, 'stucco#c3c4bc', lm=8); k.box(XB, y + 2.98, a7 - .05, X_ + .22, y + 3.08, b7 + .5, 'stucco#cdc6ae', lm=8)
    for p, q in ((a7 + .1, m7 - .06), (m7 + .06, b7 + .28)):
        n = 9; zz = np.linspace(p, q, n + 1); r = [.03 * np.sin(i * 1.9) for i in range(n + 1)]
        for i in range(n): skin(k, [(X_ - .02 + r[i] * .6, y + .92, zz[i]), (X_ - .02 + r[i + 1] * .6, y + .92, zz[i + 1]), (X_ - .02 + r[i + 1], y + 2.96, zz[i + 1]), (X_ - .02 + r[i], y + 2.96, zz[i])], [(.95, .0 + i * .5), (.95, .5 + i * .5), (0, .5 + i * .5), (0, 0 + i * .5)], (60, y, m7), 'stripes#a9c0cc', 8)
    back(k, a6, b6, y, 'stucco#8a8478'); awn(k, a6, b6, XF - .1, y + 3.0, XF + .72, y + 2.12, 'tin#4f7d63'); slats(k, a6 + .05, m6 + .9, y + .05, y + 2.2, XF + .3, 'mt#6d5a4c', .19, .03, 5); [k.box(XF + .28, y + .05, z, XF + .3, y + 2.2, z + .02, 'mt#6d5a4c', lm=0) for z in np.arange(a6 + .1, m6 + .9, .22)]
    [k.box(XF + .27, y + .06 + .3 * j, m6 + .95 + .28 * i, XF + .31, y + .34 + .3 * j, m6 + 1.21 + .28 * i, 'pl' + ('#8f8a80', '#a7a196', '#7d766a')[(i * 2 + j) % 3], lm=0) for i in range(8) for j in range(7)]; wash(k, a6 + .3, m6 + .7, y + 2.0, XF + .05, 9, 607); box_ac(k, XF + .02, y + .3, a6 + .75); k.box(XB, y - .24, a6, XF + .34, y - .03, b6, 'mt#5a4032', lm=8)
    back(k, a5, b5, y, 'stucco#8fb0a4'); bars(k, a5 + .05, b5 - .1, y + .05, y + 2.55, XF + .25, 'mt#8a4236', .16, .46); wash(k, m5, b5 - .4, y + 2.2, XF - .15, 5, 608); [plants.bush(k, XF - .3, z, XF + .2, z + .7, y + .1, .7, 44, 'broad', .4, 610 + i) for i, z in enumerate((a5 + .5, a5 + 2.0, m5 + .6))]; k.box(XF + .22, y - .62, a5, XF + .27, y - .02, b5, 'tin#4f8a7a', lm=10); awn(k, a5, b5, XB, y + 3.05, XF + .5, y + 2.62, 'tin#5a564e')
    # second: windows flush with the front, behind bars; a grey shutter; under them a bare band of concrete with small openings
    y = YF[2]
    for u, (p, q) in UNIT.items(): skin(k, [(XF + .01, y - .2, q), (XF + .01, y - .2, p), (XF + .01, y + .92, p), (XF + .01, y + .92, q)], None, (60, y, p), CONC, 10); skin(k, [(XF + .01, y + 2.5, q), (XF + .01, y + 2.5, p), (XF + .01, y + 3.0, p), (XF + .01, y + 3.0, q)], None, (60, y, p), CONC, 10)
    def win(p, q, n, fr, gl, cage=None, cur=None, d=.0):
        k.box(XF - .05, y + .92, p, XF - .03 + d, y + 2.5, q, gl, lm=8); [k.box(XF - .05, y + .92, z, XF + .03 + d, y + 2.5, z + .06, fr, lm=0) for z in np.linspace(p, q - .06, n + 1)]; [k.box(XF - .05, y + h, p, XF + .035 + d, y + h + .06, q, fr, lm=0) for h in (.92, 2.0, 2.44)]
        if cur: k.box(XF - .1, y + 1.0, p + .05, XF - .06, y + 2.4, q - .05, cur, lm=6)
        if cage: bars(k, p - .05, q + .05, y + .78, y + 2.55, XF + .42, cage, .16, .3, xb=XF)
    win(m7 + .1, b7 - .2, 4, 'pl#8a8478', 'gl#3a3f40', 'mt#7d7468'); win(a7 + .15, m7 - .15, 4, 'pl#8a8478', 'gl#4a4f4e', None, 'cl#b9b4a6'); win(m6 + .15, b6 - .15, 3, 'pl#e2e4e2', 'gl#55646a', 'mt#cfc9b4', 'cl#c3ccce'); k.box(XF - .02, y + .62, a6 + .35, XF + .10, y + 2.62, m6 - .1, 'tin#a5a49c', lm=12); box_ac(k, XF + .25, y + 1.2, a6 + .75); win(m5 + .2, b5 - .2, 4, 'pl#dfe2e0', 'gl#5a676a', 'mt#b9b4a4', 'cl#a9b4b8'); win(a5 + .3, m5 - .3, 3, 'pl#cfd2cf', 'gl#4a5256', 'mt#8a5a48')
    for z in (b7 - 1.2, a7 + 1.3, b6 - 1.4, a6 + 1.5, m5 + 1.2, m5 - 1.6):
        for i in range(3): k.box(XF - .0, y - .52, z + i * .2, XF + .015, y - .40, z + i * .2 + .13, DARK, lm=0)
    # first: the front goes down behind lean-to sheds of patched sheets in the garden
    y = YF[1]; skin(k, [(XF, G0, b7), (XF, G0, a5), (XF, YF[2] - .2, a5), (XF, YF[2] - .2, b7)], None, (60, y, 0), 'greywash#a99c84', 8)
    for z0, z1, d, h, c, w in ((2.6, 6.1, 2.2, 2.45, 'tin#7f8c86', 'stucco#b9a67c'), (-.4, 2.5, 2.6, 2.6, 'tin#8a7a68', 'stucco#8fa3a0'), (-4.2, -.6, 2.1, 2.5, 'tin#5f7f72', 'stucco#b5aa92'), (-8.6, -4.4, 2.5, 2.55, 'tin#8f8a80', 'stucco#9aa79a'), (-12.8, -8.8, 1.9, 2.4, 'tin#76806f', 'stucco#b0a890')):
        x1 = XF + d; awn(k, z0 - .1, z1 + .1, XF, G0 + h + .55, x1 + .35, G0 + h, c); skin(k, [(x1, G0, z1), (x1, G0, z0), (x1, G0 + h + .08, z0), (x1, G0 + h + .08, z1)], None, (60, G0, z0), w, 8); [skin(k, [(XF, G0, z), (x1, G0, z), (x1, G0 + h + .06, z), (XF, G0 + h + .5, z)], None, ((XF + x1) / 2, G0, z + s * 9), w, 6) for z, s in ((z0, -1), (z1, 1))]
        m = (z0 + z1) / 2; k.box(x1, G0 + .02, m + .1, x1 + .03, G0 + 2.05, m + .95, 'gl#4f6a62', lm=6); k.box(x1, G0 + .95, m - 1.25, x1 + .03, G0 + 1.9, m - .3, 'gl#33393a', lm=5); [k.box(x1 + .03, G0 + .95, z, x1 + .045, G0 + 1.9, z + .02, 'mt#8a8478', lm=0) for z in np.arange(m - 1.25, m - .3, .13)]
    k.quad((13.9, G0 + 2.75, 5.9), (13.9, G0 + 2.75, 3.4), (13.4, G0 + 2.95, 3.4), (13.4, G0 + 2.95, 5.9), 'cl#e2e4e0', lm=8, two=True)
    # the pipe down the south-east corner
    k.cyl((11.72, G0, 6.42), (11.72, 2.9, 6.42), .05, 'pl#9a9c98', n=10, lm=8); k.cyl((XF + .1, G0 + 3, -.11), (XF + .1, 2.8, -.11), .04, 'pl#8f8d84', n=8, lm=0)
def southface(k):
    """the wing's end to the lane, below our own floor: the big rooms' windows in their frames behind old grilles, a door of the first floor, pipes, meters, a bundle of wires (the film looks over it: 3109: 173-184 s; from the lane it is a guess)"""
    T1 = 6.32; g = np.random.default_rng(44)
    def win(x, y, w, h, fr, gl, cage, shade, n=3, cur=None):
        with k.at(x, y, T1):
            k.box(0, 0, -.12, w, h, -.10, gl, lm=8); [k.box(*q, 'greywash#a79a84', lm=0) for q in ((-.02, -.02, -.12, 0, h + .02, .0), (w, -.02, -.12, w + .02, h + .02, .0), (0, h, -.12, w, h + .02, .0))]; k.box(-.10, -.09, -.12, w + .10, 0, .09, 'concrete#a39d90', lm=10)
            [k.box(a, 0, -.10, a + .06, h, -.05, fr, lm=0) for a in np.linspace(0, w - .06, n + 1)]; [k.box(0, b, -.10, w, b + .06, -.045, fr, lm=0) for b in (0, h * .72, h - .06)]
            if cur: k.box(.05, h * .1, -.16, w - .05, h * .95, -.14, cur, lm=6)
            k.box(-.22, h + .20, 0, w + .22, h + .28, .52, 'concrete#8f897c', lm=12)
            if cage == 'box':
                z = .42; [k.box(a, -.04, z - .012, a + .014, h + .1, z, 'mt#8a7a66', lm=0, skip='yYz') for a in np.arange(-.08, w + .08, .125)]; [k.box(-.09, b, z - .004, w + .09, b + .022, z + .01, 'mt#8a7a66', lm=0) for b in (-.04, h * .33, h * .67, h + .08)]; [k.box(a, b, 0, a + .016, b + .02, z, 'mt#8a7a66', lm=0) for a in (-.09, w + .075) for b in np.arange(-.04, h + .1, .24)]; k.box(-.09, -.06, 0, w + .09, -.04, z, 'mt#6d6050', lm=0)
                for i in range(3): p = g.uniform(.05, w - .1); k.box(p - .08, -.04, .16, p + .08, .12, .32, ('mt#a5694a', 'pl#6f8a94', 'mt#8a8478')[i], r=.01, lm=0); plants.bush(k, p - .16, .1, p + .16, .4, .1, .42, 22, ('broad', 'long')[i % 2], .3, int(700 + x * 10 + y * 3 + i))
            else: [k.box(a, .02, -.03, a + .012, h - .02, -.018, 'mt#9a8f7c', lm=0, skip='yYz') for a in np.arange(.06, w, .11)]; [k.box(0, b, -.022, w, b + .02, -.01, 'mt#9a8f7c', lm=0) for b in (h * .3, h * .65)]
            if shade: skin(k, [(-.25, h + .18, .0), (w + .25, h + .18, .0), (w + .25, h - .12, .78), (-.25, h - .12, .78)], None, (w / 2, 40, 0), shade, 10); skin(k, [(-.25, h + .165, .0), (w + .25, h + .165, .0), (w + .25, h - .135, .78), (-.25, h - .135, .78)], None, (w / 2, -40, 0), 'mt#4a4038', 5)
    for n, a in ((4, ('pl#d9dcda', 'gl#48565a', 'box', 'tin#5f8a94', 'cl#c9cdd0')), (3, ('pl#8a6a52', 'gl#3a3530', 'flat', None, 'cl#b9ab8c')), (2, ('pl#d3d6d4', 'gl#4a5458', 'box', 'tin#8f4a40', None)), (1, ('pl#7f8f8a', 'gl#2f3331', 'flat', None, 'cl#a9b4a4'))):
        y = YF[n] + .92; win(5.55, y, 2.1, 1.32, *a[:4], cur=a[4]); win(10.05, y, 1.05, 1.32, a[0], a[1], 'flat', a[3] if n == 2 else None, 2, a[4])
        with k.at(8.35, YF[n] + 1.75, T1 + .02): acbox(k)
        k.tube([(8.1, YF[n] + 1.8, T1 + .1), (7.95, YF[n] + 1.3, T1 + .05), (7.9, YF[n] - .6, T1 + .04)], .018, 'pl#c9c9c4', n=5, caps=False)
    # the first floor's door to the lane, three steps, a sheet over it; the meters; a poster or two
    y = YF[1]; k.box(8.95, y, T1 - .1, 9.75, y + 2.05, T1 - .06, 'pl#5f7f86', lm=16); [k.box(q[0], q[1], T1 - .08, q[2], q[3], T1 + .02, 'pl#8a9a98', lm=0) for q in ((8.88, y, 8.95, y + 2.12), (9.75, y, 9.82, y + 2.12), (8.88, y + 2.05, 9.82, y + 2.12))]; [k.box(a, y + 1.1, T1 - .06, a + .015, y + 1.95, T1 - .04, 'pl#c9c4b4', lm=0) for a in np.arange(9.02, 9.7, .09)]; [k.box(8.8, G0, T1, 9.9, G0 + .15 * (3 - i), T1 + .30 * (i + 1), 'concrete#a59f92', lm=12) for i in range(3)]
    skin(k, [(8.5, y + 2.55, T1), (10.2, y + 2.55, T1), (10.2, y + 2.25, T1 + 1.0), (8.5, y + 2.25, T1 + 1.0)], None, (9, 40, 0), 'tin#7f8f86', 10); skin(k, [(8.5, y + 2.535, T1), (10.2, y + 2.535, T1), (10.2, y + 2.235, T1 + 1.0), (8.5, y + 2.235, T1 + 1.0)], None, (9, -40, 0), 'mt#4a4038', 5); [k.tube([(x, y + 1.9, T1 + .02), (x, y + 2.27, T1 + .9)], .012, 'mt#4a4038', n=4) for x in (8.6, 10.1)]
    for i in range(6): a = 4.35 + (i % 3) * .30; b = G0 + 1.55 + (i // 3) * .42; k.box(a, b, T1, a + .24, b + .34, T1 + .13, 'pl#c3c6c0', r=.01, lm=0); k.box(a + .05, b + .14, T1 + .13, a + .19, b + .28, T1 + .135, 'gl#2a2c2c', lm=0)
    for i in range(7): k.tube([(-.3, G0 + 3.05 + .02 * i, T1 + .04 + .012 * i), (3.6, G0 + 2.93 + .03 * i, T1 + .05 + .012 * i), (7.4, G0 + 3.02 + .02 * i, T1 + .04 + .012 * i), (11.6, G0 + 3.2 + .03 * i, T1 + .05 + .012 * i)], .009, 'mt#1f1f21', n=4, caps=False)
    for x, w in ((.55, .06), (4.85, .055), (11.35, .05)): k.cyl((x, G0, T1 + .07), (x, 2.7 if x > 5 else -.4, T1 + .07), w, 'pl#8f918c', n=8, lm=8); [k.box(x - w - .02, y_, T1, x + w + .02, y_ + .04, T1 + .14, 'mt#5a5a56', lm=0) for y_ in np.arange(G0 + 1, -1, 2.4)]
    for i in range(9): a, b = g.uniform(5.2, 8.2), G0 + g.uniform(1.0, 1.9); w, h = g.uniform(.16, .3), g.uniform(.2, .38); k.box(a, b, T1, a + w, b + h, T1 + .004, 'pa' + ('#e3dfd2', '#d5d9d8', '#dccfae')[i % 3], lm=0)
def northwing(k):
    """the end room of the north wing toward the street: its wall to the south wears its own picture from our cage, its balconies to the street under their sheets"""
    XE, ZN = 14.95, -13.05
    with k.at(-.67, .25, .75): patch(k, 'N_up', [(.0, .02), (.875, .02), (.875, .97), (.0, .97)], 7, .03); patch(k, 'N_low', [(.0, .30), (.79, .30), (.77, .97), (.53, .97), (.50, .83), (.27, .47), (.0, .47)], 7, .03)
    for n in (5, 4, 3, 2):
        y = YF[n]; x0, x1 = 12.35, 14.05
        if n >= 4: k.box(x0, y + 2.32, ZN, x1, y + 2.42, ZN + .48, 'greywash#a59a86', lm=10)
        if n == 5: k.box(x0 + .2, y + .84, ZN, x1 - .3, y + .9, ZN + .42, 'mt#5a5a50', lm=0); [k.box(x, y + .9, ZN + .38, x + .012, y + 2.2, ZN + .39, 'mt#6d6458', lm=0) for x in np.arange(x0 + .2, x1 - .3, .14)]
        if n == 4: skin(k, [(x0 - .1, y + 2.25, ZN), (x1 + .1, y + 2.25, ZN), (x1 + .1, y + 2.0, ZN + .62), (x0 - .1, y + 2.0, ZN + .62)], None, (13, 40, -5), 'tin#5f8a94', 10); [k.box(x, y + .55, ZN + .55, x + .012, y + 2.05, ZN + .56, 'mt#a08a68', lm=0) for x in np.arange(x0, x1, .15)]; [k.box(x0, y + h, ZN + .54, x1, y + h + .02, ZN + .565, 'mt#a08a68', lm=0) for h in (.55, .9, 1.3, 1.7, 2.03)]; [k.box(x, y + h, ZN, x + .02, y + h + .02, ZN + .56, 'mt#a08a68', lm=0) for x in (x0, x1) for h in (.55, 1.0, 1.5, 2.03)]
    for n in (5, 4, 3, 2):
        y = YF[n]
        for z0, z1, c, a, d in ((-17.1, -13.7, '#8a8478', '#3f4441' if n == 5 else '#6d7a70', 1.35 if n == 5 else .8), (-20.9, -17.5, '#7d5f4c', '#5a6a5c', .9), (-24.2, -21.3, '#a39c8c', '#7a4a3a', .8)):
            k.box(XE, y - .16, z0, XE + .85, y, z1, 'greywash#b0a488', lm=6); [k.box(XE + .84, y + .05, z, XE + .855, y + 2.45, z + .014, 'mt' + c, lm=0) for z in np.arange(z0, z1, .15)]; [k.box(XE + .83, y + h, z0, XE + .86, y + h + .022, z1, 'mt' + c, lm=0) for h in (.05, .55, 1.05, 1.6, 2.1, 2.43)]; k.quad((XE + .01, y, z1), (XE + .01, y, z0), (XE + .01, y + 2.5, z0), (XE + .01, y + 2.5, z1), 'gl#3a403e', lm=5)
            awn(k, z0 - .2, z1 + .2, XE, y + 2.95, XE + .9 + d * .6, y + 2.95 - d * .55, 'tin' + a); plants.bush(k, XE + .4, z0 + .4, XE + .95, z1 - .4, y + .3, .8, 60, 'broad', .42, 620 + n * 3 + int(-z0)) if n == 4 else None
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); eastfront(k); northwing(k); m = k.done(); print(len(m['T']), 'triangles')
