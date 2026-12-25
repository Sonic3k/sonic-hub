"""Đình Kim Mã Thượng, the village's communal house that shares the school's ground, with the shrine of the Mothers beside it, the keeper's little house and the drum: in the school's own metres, y 0 the yard.
Out of: pictures from above 2000-2021 (roofs, how the hall is turned), 1/3/2014 (posts, wall, eaves seen from the gate), press pictures of 3/2011, 10/2016 and 1/2020 (looked at and measured, not used as pictures).
What no picture shows and is made the way such halls are made: the hall's inside, the middle of its front, everything here before 2000."""
from common import *
M.update(vay=dict(map='vay', nmap='vay_n', color='#ffffff', tile=[1.2, 1.2], rough=.9, nk=.8), fibro=dict(map='fibro', nmap='fibro_n', color='#ffffff', tile=[1.416, 1.2], rough=.95, nk=.7), yardtile=dict(map='yardtile', nmap='yardtile_n', color='#f0fffc', tile=[1.6, 1.6], rough=.6, nk=.4), lan=dict(map='lan', color='#ffffff', tile=[1, 1], clamp=True, rough=.85), hoathong=dict(map='hoathong', color='#ffffff', tile=[1, 1], clamp=True, rough=.9),
 **{n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=n != 'diem', rough=.9, two=True, alpha='cut') for n in ('rong', 'mattroi', 'phuong', 'phuong2', 'diem')})
TURN = 9.33                                                                    # the hall's front is not square with the school's block: going east it draws nearer
def hall_at(k): return k.at(.9, 0, -3.3, ry=-TURN)                             # its own metres: x along the front from post to post (0…11.1), −z to the back
WOOD, DARK, GILT, LAC = 'mt#432a1f', 'mt#2c1c16', 'mt#b8923f', 'mt#94281f'
def bend(k, eave0, eave1, top1, top0, mat, nu=10, nv=6, sag=0., lift=0., pw=6, lm=10, under=None, th=.07, seed=0):
    """a roof's slope between four corners (its eave from left to right as seen from outside, then its top from right to left), a little hollow, its lower corners drawn up"""
    a, b, c, d = (np.array(q, float) for q in (eave0, eave1, top1, top0)); u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = (a + (b - a) * u[..., None]) * (1 - v[..., None]) + (d + (c - d) * u[..., None]) * v[..., None]; P[..., 1] += -sag * np.sin(np.pi * v) + lift * np.abs(2 * u - 1) ** pw * (1 - v) ** 2.5
    W, H = np.linalg.norm(b - a), np.linalg.norm((c + d - a - b) / 2); e = (b - a) / W; U = np.stack([(P - a) @ e + seed * .37, v * H + seed * .21], 2); k.net(P, mat, lm, uv=U)
    if under: k.net((P - [0, th, 0])[:, ::-1], under, 0)
def beam(k, p, q, w, h, mat, lm=8, up=0.):
    """a bar with upright sides from p to q (its foot's middle line), w wide, h high"""
    p, q = np.array(p, float) + [0, up, 0], np.array(q, float) + [0, up, 0]; d = q - p; s = nrm(np.cross(d, [0, 1., 0])) * w / 2; H = np.array([0, h, 0]); c = (p + q) / 2
    for F, o in (([p - s, q - s, q - s + H, p - s + H], -s), ([p + s, q + s, q + s + H, p + s + H], s), ([p - s + H, q - s + H, q + s + H, p + s + H], H), ([p - s, q - s, q + s, p + s], -H), ([p - s, p + s, p + s + H, p - s + H], p - q), ([q - s, q + s, q + s + H, q - s + H], q - p)): skin(k, F, None, tuple(c + H / 2 + nrm(o) * 60), mat, lm)
def card(k, x0, y0, x1, y1, z, mat, flip=False, bow=0.):
    """a picture with a cut outline, standing: seen from both sides"""
    uv = [[0, 0], [1, 0], [1, 1], [0, 1]]; uv = [uv[i] for i in (1, 0, 3, 2)] if flip else uv; k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv, lm=0)
def lines(k, x0, y0, x1, y1, z, w, mat, d=.006):
    for q in ((x0, y0, x1, y0 + w), (x0, y1 - w, x1, y1), (x0, y0 + w, x0 + w, y1 - w), (x1 - w, y0 + w, x1, y1 - w)): k.box(q[0], q[1], z - .02, q[2], q[3], z + d, mat, lm=0)
def square_lathe(k, prof, mat, lm=10):
    """a square foot or cap: (half width, y) from below, all four sides alike"""
    for (a, y0), (b, y1) in zip(prof[:-1], prof[1:]):
        if abs(y1 - y0) < 1e-6: skin(k, [(-a, y0, -a), (a, y0, -a), (a, y0, a), (-a, y0, a)], None, (0, y0 + (9 if b < a else -9), 0), mat, lm) if a > b else skin(k, [(-b, y0, -b), (b, y0, -b), (b, y0, b), (-b, y0, b)], None, (0, y0 - 9, 0), mat, 0); continue
        for r in range(4):
            with k.at(ry=90 * r): skin(k, [(-a, y0, a), (a, y0, a), (b, y1, b), (-b, y1, b)], None, (0, (y0 + y1) / 2, 60), mat, lm)
def lantern(k, x, y, z, r=.17, col='#a8281e', pat=True, mat=None):
    """a round lantern on its cord, a tassel under it"""
    with k.at(x, y, z):
        k.cyl((0, r * .95, 0), (0, r * .95 + .28, 0), .006, DARK, n=4, caps=False); t = np.linspace(-78, 78, 9); k.lathe([(r * np.cos(np.radians(a)) * 1.06, r * .86 * np.sin(np.radians(a))) for a in t], mat or 'cl' + col, 16)
        for s in (-1, 1): k.lathe([(r * .30, s * r * .86 - .02), (r * .34, s * r * .86), (r * .30, s * r * .86 + .02)], GILT, 10)
        [k.tube([(r * 1.075 * np.cos(np.radians(a)) * np.cos(b), r * .87 * np.sin(np.radians(a)), r * 1.075 * np.cos(np.radians(a)) * np.sin(b)) for a in t], .0035, 'mt#7a1c16', n=3, caps=False) for b in np.arange(8) * np.pi / 4]
        k.lathe([(1e-3, -r * .86 - .16), (.022, -r * .86 - .15), (.014, -r * .86 - .02)], 'cl#b8322a', 7)
def lotus(k, y, s=1., mat='stucco#efebe0'):
    """what crowns a high post: a stepped cap, four tails of phoenixes that curl up and out, a bud between them"""
    with k.at(0, y, 0, s=s):
        square_lathe(k, [(.36, 0), (.36, .07), (.27, .10), (.24, .22), (.30, .25), (.30, .31), (.18, .34)], mat, 8); [k.box(-.10, .115, .245, .10, .205, .262, 'mt#a8382c', lm=0) if 0 else None for _ in (0,)]
        for r in range(4):
            with k.at(ry=90 * r): k.box(-.11, .12, .235, .11, .21, .256, 'mt#a8382c', lm=0)
            with k.at(ry=45 + 90 * r):
                P = [(0, .30, .10), (0, .42, .30), (0, .60, .36), (0, .78, .26), (0, .92, .27), (0, 1.02, .38), (0, .98, .46), (0, .91, .42)]; tt = np.linspace(0, 7, 22); k.tube([tuple(np.interp(q, range(8), [p[i] for p in P]) for i in range(3)) for q in tt], [float(np.interp(q, range(8), (.085, .10, .085, .07, .055, .045, .035, .02))) for q in tt], mat, n=7)
                for y_, z_, a in ((.52, .37, 40), (.66, .34, 25), (.82, .28, 10)): k.tube([(0, y_, z_), (0, y_ + .05, z_ + .10), (0, y_ + .14, z_ + .12)], (.035, .025, .008), mat, n=5)
        k.lathe([(.17, .33), (.14, .37), (.12, .42), (.15, .49), (.17, .56), (.165, .64), (.15, .72), (.12, .80), (.08, .88), (.05, .95), (.03, 1.02), (1e-3, 1.06)], mat, 12)
def relief(k, z, mats, half=.19, tall=.20):
    """a post's box: on each side a framed niche with a beast in it"""
    fr, bg = mats; e = half * .29; q = min(half, tall)
    for r in range(4):
        with k.at(ry=90 * r): lines(k, -half - e, -tall - e, half + e, tall + e, z + .002, .022, fr); lines(k, -half - .012, -tall - .012, half + .012, tall + .012, z + .002, .018, fr); k.quad((-half, -tall, z + .003), (half, -tall, z + .003), (half, tall, z + .003), (-half, tall, z + .003), 'lan' + bg, [[.5 - half / q / 2, .5 - tall / q / 2], [.5 + half / q / 2, .5 - tall / q / 2], [.5 + half / q / 2, .5 + tall / q / 2], [.5 - half / q / 2, .5 + tall / q / 2]] if half == tall else [[0, 0], [1, 0], [1, 1], [0, 1]], lm=14)
def highpost(k, era, h=4.10):
    """one of the two high posts at the ends of the hall's front"""
    w = 'stucco#f3f0e8' if era != '11' else 'stucco#efe3c4'; d = 'mt#4a3236'; f = 'stucco#8d8478' if era == '98' else 'mt#5c2c2a'
    square_lathe(k, [(.44, 0), (.44, .20), (.38, .22), (.36, .40), (.27, .52), (.25, .72), (.33, .86), (.33, .94), (.28, .96)], f, 8); k.box(-.25, .96, -.25, .25, h - .06, .25, w, lm=10, skip='yY'); square_lathe(k, [(.25, h - .16), (.31, h - .10), (.31, h - .02), (.31, h)], w, 8)
    for r in range(4):
        with k.at(ry=90 * r): lines(k, -.19, 1.08, .19, h - .26, .252, .035, d)
    k.box(-.31, h, -.31, .31, h + .62, .31, w, lm=14, skip='y')
    with k.at(0, h + .31, 0): relief(k, .31, (d, '#ffffff'))
    lotus(k, h + .62, 1., 'stucco#f4f1ea' if era != '98' else 'stucco#d9d2c2')
def panelled(k, w, h, n, mat=WOOD, y=0.):
    """a leaf of a wooden door: frame and raised panels"""
    k.box(0, y, -.025, w, y + h, .025, mat, lm=10); P = ((.05, .30), (.36, .58), (.64, .95)) if n == 3 else ((.05, .45), (.52, .95))
    for a, b in P:
        for z in (.025, -.031): k.box(.05, y + a * h, z, w - .05, y + b * h, z + .006, 'mt#5a3626', lm=0)
def altar(k):
    """the offerings' table, red and gilt, with what stands on it (the inside is not on any picture)"""
    k.box(-1.15, 0, -.42, 1.15, .14, .42, LAC, lm=8); k.box(-1.05, .14, -.36, 1.05, .98, .36, LAC, lm=12); k.box(-1.22, .98, -.46, 1.22, 1.08, .46, LAC, lm=10)
    for x0, x1 in ((-1.0, -.52), (-.46, .46), (.52, 1.0)): lines(k, x0, .24, x1, .88, .362, .03, GILT); k.box(x0 + .09, .34, .36, x1 - .09, .78, .37, 'mt#c29a48', lm=0); [ell(k, (x0 + (x1 - x0) * t, .56, .372), (.055, .10, .012), 'gl#8c2a20', 8, 5) for t in np.linspace(.28, .72, 3 if x1 - x0 > .7 else 2)]
    k.box(-1.22, 1.0, .455, 1.22, 1.06, .468, GILT, lm=0); [k.box(q - .05, .0, .30, q + .05, .16, .44, GILT, lm=0) for q in (-1.05, 1.05)]
    with k.at(0, 1.08, .05): k.lathe([(1e-3, 0), (.10, 0), (.13, .05), (.17, .16), (.16, .21), (.13, .21), (1e-3, .18)], 'gl#c8ced2', 16); g = np.random.default_rng(2); [k.cyl((q[0], .18, q[1]), (q[0] * 1.4, .46, q[1] * 1.4), .004, 'mt#a8402c', n=3, caps=False) for q in g.normal(0, .045, (14, 2))]
    for s in (-1, 1):
        with k.at(s * .46, 1.08, .02): k.lathe([(1e-3, 0), (.08, 0), (.03, .05), (.025, .20), (.06, .24), (.02, .28), (.02, .30)], 'gl#b48a3a', 12); k.cyl((0, .30, 0), (0, .50, 0), .022, 'pl#c8382c', n=8)
        with k.at(s * .86, 1.08, 0): k.lathe([(1e-3, 0), (.07, 0), (.11, .12), (.05, .30), (.08, .36)], 'gl#3c5a8c', 14); g = np.random.default_rng(5 + s); P = np.stack([g.normal(0, .12, 26), .46 + g.normal(0, .09, 26), g.normal(0, .10, 26)], 1); cards(k, P, nrm(P - [0, .3, 0]), .16, 'broad', g); [ell(k, tuple(p), (.035, .03, .035), 'mt#d8a03a' if i % 2 else 'mt#c23a4a', 6, 4) for i, p in enumerate(P[:12] * 1.05)]
    with k.at(-.02, 1.08, -.22): k.box(-.34, 0, -.08, .34, .12, .08, LAC, lm=0); k.box(-.26, .12, -.04, .26, .72, .02, LAC, lm=8); lines(k, -.26, .12, .26, .72, .021, .05, GILT)
def hall(k, era, SG):
    """the great hall: a tiled roof with two dragons turned to the sun, white bands down its gables to the high posts, an open porch of dark timber"""
    W, RX0, RX1, RZ, RY, EZ, EY, BZ, BY = 11.1, -.12, 11.22, -5.27, 6.05, .50, 2.52, -10.5, 2.80; old = era == '98'; roof = 'vay#e4fff8' if not old else 'vay#d4e2d6'; w = 'stucco#e6e0d0' if old else 'stucco#efebe0'; wt = 'limewhite#dcd5c4' if old else 'limewhite#ece7da'
    # the floor it stands on, a step before it
    k.box(.30, 0, -9.9, W - .30, .34, -.95, 'oldcement#b5aa9c', skip='yY', lm=6); k.quad((.30, .34, -.95), (W - .30, .34, -.95), (W - .30, .34, -9.9), (.30, .34, -9.9), 'yardtile#d9c4b4', lm=9); k.box(3.9, 0, -.95, 7.2, .17, -.55, 'oldcement#b9ae9f', skip='yz', lm=8); k.box(.30, .28, -.97, W - .30, .345, -.90, 'concrete#a59c90', lm=0)
    X = (.72, 2.65, 4.33, 6.77, 8.45, 10.38); Y = lambda z: EY + (RY - EY) * (EZ - z) / (EZ - RZ) - .14 if z > RZ else BY + (RY - BY) * (z - BZ) / (RZ - BZ) - .14
    for z, r in ((-1.30, .115), (-3.15, .13), (-4.35, .16), (-6.40, .16), (-8.0, .13)):
        for x in X[1:-1] if z in (-4.35, -6.40) else X:
            with k.at(x, 0, z): k.lathe([(r * 1.7, .34), (r * 1.75, .40), (r * 1.3, .47)], 'concrete#9a9286', 14, sharp=(1,)); k.cyl((0, .47, 0), (0, Y(z) - (.16 if z == -1.30 else .3), 0), r * 1.06, WOOD, r1=r * .94, n=14, caps=False)      # (each on its stone)
        for f in range(1): k.box(.2, Y(z) - .30, z - .07, W - .2, Y(z) - .10, z + .07, WOOD, lm=6)
    for x in X:
        for a, b, y in ((-1.30, -3.15, 2.62), (-3.15, -4.35, 3.55), (-4.35, -6.40, 4.55), (-6.40, -8.0, 3.7)): k.box(x - .065, y - .11, b, x + .065, y + .11, a, WOOD, lm=6)
        k.box(x - .055, 2.36, -1.30, x + .055, 2.52, .30, WOOD, lm=0); k.tube([(x, 1.95, -1.20), (x, 2.12, -.82), (x, 2.40, -.42)], .045, 'mt#5a3626', n=5)
    for z in np.arange(-1.0, -5., -.86): y = Y(z) - .02; k.box(.12, y - .05, z - .035, W - .12, y + .04, z + .035, DARK, lm=0)
    n = 30
    for i in range(n + 1): x = .02 + i * (W - .04) / n; beam(k, (x, EY - .12, EZ - .06), (x, Y(-1.35) + .0, -1.35), .05, .045, DARK, 0)                       # the rafters' ends under the eave
    k.box(RX0, EY - .15, EZ - .075, RX1, EY - .03, EZ - .045, 'mt#5a2a20', lm=6)
    # the roof
    bend(k, (RX0, EY, EZ), (RX1, EY, EZ), (RX1, RY, RZ), (RX0, RY, RZ), roof, 14, 8, sag=.11, lm=13, under=DARK, seed=1); bend(k, (RX1, BY, BZ), (RX0, BY, BZ), (RX0, RY, RZ), (RX1, RY, RZ), roof, 10, 6, sag=.10, lm=7, under=DARK, seed=5)
    band = 'stucco#a9a294' if old else 'stucco#b9b2a4'; k.box(RX0 + .05, RY - .10, RZ - .15, RX1 - .05, RY + .26, RZ + .15, band, lm=10); k.box(RX0, RY + .26, RZ - .19, RX1, RY + .33, RZ + .19, band, lm=8)
    m = W / 2; y = RY + .31; s = .98
    if not old: card(k, m - .50, y, m + .50, y + 1.0, RZ, 'mattroi#9a968c'); card(k, m - 2.25, y, m - .58, y + s, RZ + .02, 'rong#857f74'); card(k, m + .58, y, m + 2.25, y + s, RZ + .02, 'rong#857f74', True)
    for x, f in ((RX0 + .02, False), (RX1 - .92, True)): card(k, x, y - .05, x + .90, y + .85, RZ + .015, 'phuong#8a8478', not f)
    if not old: [card(k, x, y - .02, x + .62, y + .42, RZ - .02, 'phuong#8a8478', f) for x, f in ((2.05, False), (W - 2.67, True))]
    # the gables: a white wall up to the tiles, a white band over their edge down to the high post, stepped half way
    for x, sg in ((.16, -1), (W - .16, 1)):
        P = [(-1.05, .0), (-9.95, .0), (-9.95, Y(-9.95) + .08), (RZ, RY - .06), (-1.05, Y(-1.05) + .08)]; q = x + sg * .13
        skin(k, [(q, b, a) for a, b in P], None, (q + sg * 60, 2, -5), wt, 7); I = [(-1.05, 0.), (-9.95, 0.)] + [(z, BY + (RY - BY) * t - .10 * np.sin(np.pi * t) - .035) for z in np.linspace(-9.95, RZ, 7) for t in ((z - BZ) / (RZ - BZ),)] + [(z, EY + (RY - EY) * t - .11 * np.sin(np.pi * t) - .035) for z in np.linspace(RZ, -1.05, 9)[1:] for t in ((EZ - z) / (EZ - RZ),)]; skin(k, [(x - sg * .13, b, a) for a, b in I], None, (q - sg * 60, 2, -5), wt, 6); skin(k, [(q, 0, -1.05), (x - sg * .13, 0, -1.05), (x - sg * .13, Y(-1.05), -1.05), (q, Y(-1.05), -1.05)], None, (x, 1, 60), w, 8)
        xb = RX0 + .18 if sg < 0 else RX1 - .18; mz = (EZ + RZ) / 2 - .35; ym = Y(mz) + .10
        beam(k, (xb, RY - .02, RZ), (xb, ym + .20, mz), .34, .22, w, 10); k.box(xb - .19, ym - .05, mz - .02, xb + .19, ym + .56, mz + .38, w, lm=8); beam(k, (xb, ym - .16, mz + .3), (xb, EY + .16, EZ - .12), .34, .22, w, 10); beam(k, (xb, RY - .02, RZ), (xb, BY + .06, BZ + .1), .30, .16, 'stucco#b5ad9e', 5)
        k.quad(*([(xb - .17 - .001, .0, .0)] * 4), w) if 0 else None
    # the doors of the inner hall: closed at both sides, open in the middle, and the table with the offerings seen through them
    z = -3.15; top = 2.62
    k.box(.3, 2.62, z - .05, W - .3, 2.78, z + .05, WOOD, lm=6); k.box(.3, .34, z - .06, W - .3, .52, z + .06, WOOD, lm=6)
    for i, (a, b) in enumerate(zip(X[:-1], X[1:])):
        m_ = 4; L = (b - a - .26) / m_
        for j in range(m_):
            x0 = a + .13 + j * L
            if i == 2:
                hinge, an = (x0, 96) if j < 2 else (x0 + L, -96); inw = j in (1, 2)
                with k.at(a + .16 if j < 2 else b - .16, 0, z - (.04 + .06 * (j in (1, 2))), ry=an if j < 2 else 180 + an): panelled(k, L - .02, top - .54, 3, WOOD, .53)
            else:
                with k.at(x0 + .01, 0, z): panelled(k, L - .02, top - .54, 3, WOOD, .53)
        [k.box(a + .2 + q * (b - a - .4) / 9 - .012, 2.80, z - .02, a + .2 + q * (b - a - .4) / 9 + .012, 3.10, z + .02, 'mt#6a4028', lm=0) for q in range(10)]
    k.box(.3, 3.10, z - .05, W - .3, 3.2, z + .05, WOOD, lm=4)
    # behind: the wall with the sanctuary's opening, a red curtain drawn in it
    zb = -9.75; k.panel((.29, .34, zb), (1, 0, 0), (0, 1, 0), W - .58, 3.0, wt, [(3.9, 0, 6.6, 2.5)], lm=5); k.quad((4.19, .34, zb - .5), (6.89, .34, zb - .5), (6.89, 2.84, zb - .5), (4.19, 2.84, zb - .5), 'cl#7a1a18', lm=5)
    for P, s_ in (([(4.19, .34, zb), (4.19, .34, zb - .5), (4.19, 2.84, zb - .5), (4.19, 2.84, zb)], (9, 1, zb - .2)), ([(6.89, .34, zb), (6.89, .34, zb - .5), (6.89, 2.84, zb - .5), (6.89, 2.84, zb)], (0, 1, zb - .2)), ([(4.19, 2.84, zb), (6.89, 2.84, zb), (6.89, 2.84, zb - .5), (4.19, 2.84, zb - .5)], (5, 0, zb - .2)), ([(4.19, .342, zb), (6.89, .342, zb), (6.89, .342, zb - .5), (4.19, .342, zb - .5)], (5, 9, zb - .2))): skin(k, P, None, s_, 'mt#5a1512', 5)
    for sg, a, b in ((1, 4.15, 5.1), (-1, 6.93, 5.98)): f = lambda u, v, a=a, b=b: np.stack([a + (b - a) * u * (1 - .45 * v), 2.90 - 2.5 * v, zb - .12 + .05 * np.sin(u * 40)]); k.sheet(f, 40, 3, 'cl#a32420', lm=6, two=True)
    with k.at(5.55, .34, -8.55): altar(k)
    k.box(3.9, 2.86, zb + .02, 7.2, 3.36, zb + .08, LAC, lm=8); lines(k, 3.9, 2.86, 7.2, 3.36, zb + .081, .05, GILT); k.box(4.6, 2.72 + .35, -4.30, 6.5, 3.52, -4.24, LAC, lm=10); lines(k, 4.6, 3.07, 6.5, 3.52, -4.239, .045, GILT)
    SG.put(k, 'hoanh', 4.69, 3.125, -4.236, w=1.72, h=.34, lm=10, thick=0)
    for x, q in ((4.42, 'dcau2'), (6.68, 'dcau1')): k.box(x - .13, 1.0, -6.24, x + .13, 3.0, -6.20, LAC, lm=8); lines(k, x - .13, 1.0, x + .13, 3.0, -6.199, .03, GILT); SG.put(k, q, x - .10, 1.12, -6.196, w=.20, h=1.76, lm=12, thick=0)
    # its light: tubes under the beams (one bulb in the old days), so that columns, doors and the table can be made out by day
    for z, y, l in ((-2.25, 2.90, .55), (-5.35, 3.60, .55), (-7.55, 3.15, .55)) if not old else ((-2.25, 2.80, .0), (-6.2, 3.0, .0)):
        if l: k.box(5.55 - l, y - .02, z - .03, 5.55 + l, y + .02, z + .03, 'lit', lm=0); k.box(5.55 - l - .05, y + .02, z - .045, 5.55 + l + .05, y + .06, z + .045, 'pl#d8d8d2', lm=0); k.lamp('hall', 2, (5.55, y - .05, z), (l * .9, 0, 0), (0, 0, 0), .025, 0)
        else: k.cyl((5.55, y, z), (5.55, y + .5, z), .006, 'mt#2a2a28', n=4, caps=False); ell(k, (5.55, y - .05, z), (.035, .045, .035), 'lit', 8, 6); k.lamp('hallb', 0, (5.55, y - .05, z), (0, 0, 0), (0, 0, 0), .05, 0)
    if not old: [(lantern(k, x, 2.06, -.55, mat='litr'), k.lamp('lantern', 0, (x, 2.06, -.55), r=.20)) for x in (3.5, 5.55, 7.6)]
    # what the ground behind holds: the long back wing
    k.box(2.3, 0, -17.2, 8.8, 2.7, -10.3, 'greywash#c9c0b0', lm=3, skip='yY'); gable(k, 2.3, -17.2, 8.8, -10.6, 2.7, 2.3, roof, along='z', over=.35, wall='greywash#c9c0b0', lm=4, under=DARK)
    for x, sg in ((0, 1), (W, -1)):
        with k.at(x, 0, 0): highpost(k, era)
def fence(k, a, b, h=.92, mat='mt#7a5a3c', step=.115, gap=None):
    """a low thin fence of wooden pales between the school's yard and the hall"""
    a, b = np.array([a[0], 0, a[1]], float), np.array([b[0], 0, b[1]], float); L = np.linalg.norm(b - a); d = (b - a) / L; ry = -np.degrees(np.arctan2(d[2], d[0])); g = np.random.default_rng(4)
    with k.at(*a, ry=ry):
        for y in (.22, .68): k.box(0, y, -.018, L, y + .055, .018, mat, lm=0)
        for x in np.arange(0, L + .01, 1.55): k.box(x - .035, 0, -.035, x + .035, h + .06, .035, mat, lm=0)
        for x in np.arange(.06, L, step): y = h + g.normal(0, .008); k.box(x - .024, .08, .018, x + .024, y - .03, .032, mat, lm=0); skin(k, [(x - .024, y - .03, .025), (x + .024, y - .03, .025), (x, y + .012, .025)], None, (x, y, 9), mat, 0); skin(k, [(x - .024, y - .03, .025), (x + .024, y - .03, .025), (x, y + .012, .025)], None, (x, y, -9), mat, 0)
def lion(k, c1='#8c3c24', c2='#d9cfb8', c3='#4c7a68', c4='#b98a34'):
    """a small painted lion crouching on a post's cap, its head raised, to +x: brown-red, a white belly in folds, a mane of green and gold curls"""
    for q, r, m in (((-.06, .10, 0), (.17, .085, .10), c1), ((.07, .145, 0), (.085, .12, .095), c1), ((.115, .27, 0), (.080, .078, .076), c1), ((.185, .275, 0), (.052, .032, .056), c1), ((.180, .225, 0), (.045, .018, .048), c1), ((.195, .249, 0), (.030, .010, .040), '#e8dcc8'), ((.232, .300, 0), (.018, .016, .022), '#5a2418'), ((.13, .055, .075), (.085, .045, .038), c1), ((.13, .055, -.075), (.085, .045, .038), c1), ((-.15, .06, .085), (.080, .060, .045), c1), ((-.15, .06, -.085), (.080, .060, .045), c1), ((.19, .030, .075), (.032, .024, .040), c4), ((.19, .030, -.075), (.032, .024, .040), c4), ((.085, .350, .060), (.022, .040, .020), c1), ((.085, .350, -.060), (.022, .040, .020), c1)): ell(k, q, r, 'pl' + m, 9, 6)
    [ell(k, (.172, .308, s * .040), (.016, .016, .014), 'pl#efe8d8', 6, 4) for s in (-1, 1)]; [ell(k, (.186, .311, s * .043), (.007, .008, .008), 'pl#151210', 5, 4) for s in (-1, 1)]
    [ell(k, (.125 + .010 * i, .085 + .030 * i, 0), (.055, .018, .066), 'pl' + c2, 8, 4) for i in range(4)]                                                          # the folds of its belly
    for i in range(11): a = np.radians(-20 + i * 22); [ell(k, (.045 - .010 * (i % 2), .262 + .092 * np.sin(a), .092 * np.cos(a)), (.030, .030, .030), 'pl' + (c3 if i % 2 else c4), 6, 4)]
    for i in range(5): ell(k, (.00 - .052 * i, .225 - .022 * i, 0), (.030, .034, .024), 'pl' + (c4 if i % 2 else c3), 6, 4)
    k.tube([(-.20, .12, 0), (-.27, .20, 0), (-.25, .30, .02), (-.19, .33, .03)], (.030, .034, .028, .012), 'pl' + c4, n=7); [ell(k, (-.255 + .03 * i, .335 - .05 * i, .02), (.032, .040, .022), 'pl' + (c3 if i % 2 else c2), 6, 4) for i in range(3)]
def shrinepost(k, era, SG, key):
    """a post before the shrine: foot like a vase, a long panel with a line of verse to the front, a box with a beast, a lion on its cap"""
    y11 = era == '11'; w, d, f = ('stucco#e2b45e', 'mt#6a5a2c', 'stucco#8e9aa6') if y11 else ('stucco#f6f4ee', 'mt#4a2a2a', 'pl#552a27'); pw = 'stucco#f4f0e2'; b = .172
    k.box(-.30, 0, -.30, .30, .07, .30, f, lm=8, skip='y'); square_lathe(k, [(.265, .07), (.262, .12), (.20, .28), (.168, .42), (.180, .54), (.232, .68), (.246, .76), (.236, .82), (.19, .85)], f, 12); square_lathe(k, [(.19, .85), (.19, .925)], w, 8); k.box(-.215, .925, -.215, .215, .965, .215, d if not y11 else w, lm=6)
    k.box(-b, .965, -b, b, 2.52, b, w, lm=14, skip='yY'); square_lathe(k, [(b, 2.46), (.186, 2.49), (.186, 2.53), (.212, 2.58), (.228, 2.62)], w, 10)
    with k.at(-.134, 1.03, b + .003): SG.put(k, key, 0, 0, 0, w=.268, h=1.41, lm=34, thick=0)
    for r in (90, 180, 270):
        with k.at(ry=r): lines(k, -.134, 1.03, .134, 2.44, b + .002, .026, d); k.quad((-.108, 1.056, b + .003), (.108, 1.056, b + .003), (.108, 2.414, b + .003), (-.108, 2.414, b + .003), pw, lm=14) if y11 else None
    k.box(-.228, 2.62, -.228, .228, 3.05, .228, w, lm=16, skip='y')
    with k.at(0, 2.835, 0): relief(k, .228, (d, '#ffffff'), .142, .160)
    square_lathe(k, [(.228, 3.05), (.19, 3.14), (.19, 3.165)], w, 6); k.box(-.205, 3.165, -.205, .205, 3.20, .205, d if not y11 else w, lm=6); k.box(-.15, 3.20, -.15, .15, 3.30, .15, w, lm=6, skip='y')
    with k.at(0, 3.30, 0, ry=-90): lion(k)
def walllamp(k, s=1.):
    """a black street lantern on a bracket, out from the wall along z"""
    m = 'mt#1c1c1e'; k.tube([(0, .0, 0), (0, -.05, .10), (0, .0, .17)], .012, m, n=5); k.box(-.03, -.08, 0, .03, .08, .015, m, lm=0)
    with k.at(0, 0, .17): k.lathe([(.05, 0), (.075, .20), (.02, .22)], 'gl#cfd2cc', 6); k.lathe([(1e-3, .20), (.095, .20), (.05, .28), (.012, .33), (1e-3, .37)], m, 6); k.lathe([(1e-3, -.04), (.03, -.02), (.055, .0), (.05, .012)], m, 6); [k.cyl((.052 * np.cos(a), 0, .052 * np.sin(a)), (.078 * np.cos(a), .2, .078 * np.sin(a)), .006, m, n=3) for a in np.arange(6) * np.pi / 3]
def shrine(k, SG, era):
    """Đền thờ Mẫu, beside the gate: two posts with their verses, a broad wooden door up three steps, a tiled roof whose corners turn up"""
    y11 = era == '11'; w = 'stucco#e8c078' if y11 else 'stucco#f1eee6'; tr = 'mt#6a5a34' if y11 else 'mt#4c2a2a'; door = 'mt#1f1a1a' if y11 else 'mt#4e2622'; gran = 'mt#a08a80' if y11 else 'mt#b08a80'; HW, DT = 2.0, 2.47
    with k.at(18.175, 0, 1.0, ry=-1.7):
        # the wall with its door and its two pierced windows
        k.panel((-HW, 0, 0), (1, 0, 0), (0, 1, 0), 2 * HW, 3.56, w, [(HW - 1.02, .43, HW + 1.02, DT)], lm=16); k.box(-1.02, .43, -.30, 1.02, DT, -.28, 'mt#0e0b0a', lm=0)
        for x, s in ((-1.02, 1), (1.02, -1)): skin(k, [(x, .43, 0), (x, .43, -.12), (x, DT, -.12), (x, DT, 0)], None, (x + 9 * s, 1, 0), w, 6)
        skin(k, [(-1.02, DT, 0), (1.02, DT, 0), (1.02, DT, -.12), (-1.02, DT, -.12)], None, (0, -9, 0), w, 6); frame(k, -1.095, .43, 1.095, DT + .075, .03, .080, tr, d=.10, sill=False)
        for i in range(4):
            x0 = -1.01 + i * .505; k.box(x0, .45, -.10, x0 + .497, DT - .015, -.055, door, lm=18); k.box(x0 + .483, .45, -.055, x0 + .501, DT - .015, -.045, tr, lm=0) if i != 1 else None
            for q in (.165, .33): k.box(x0 + q - .002, .45, -.0555, x0 + q + .002, DT - .015, -.0540, tr, lm=0)                                 # the boards each leaf is made of
        k.box(-.08, 1.36, -.05, .22, 1.395, -.02, 'me#8a7a4a', lm=0); [k.box(x, 1.335, -.052, x + .035, 1.42, -.018, 'me#7a6a40', lm=0) for x in (-.05, .06, .16)]; k.box(.045, 1.25, -.050, .125, 1.335, -.015, 'me#8f939a', lm=0)
        for sx in (-1, 1):
            x = 1.66 * sx; lines(k, x - .235, 1.055, x + .235, 2.075, .030, .032, tr, d=.012); lines(k, x - .20, 1.09, x + .20, 2.04, .020, .068, w, d=.012); [k.quad((x - .130, y, .006), (x + .130, y, .006), (x + .130, y + .26, .006), (x - .130, y + .26, .006), 'hoathong', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=16) for y in (1.165, 1.435, 1.705)]
        # the board over the door, its frame with the corners set in
        for a, b, c, d_ in ((-.560, 2.655, .560, 3.185), (-.625, 2.715, .625, 3.125)): k.box(a, b, 0, c, d_, .035, tr, lm=8)
        k.box(-.545, 2.73, .035, .545, 3.11, .05, 'stucco#e9e6dc' if not y11 else 'stucco#efe9d8', lm=12); k.box(-.487, 2.80, .05, .487, 3.04, .062, tr, lm=0)
        with k.at(-.45, 2.8225, .066): SG.put(k, 'denmau', 0, 0, 0, w=.90, h=.195, lm=0, thick=0)
        for x in (-1.43, 1.43):
            with k.at(x, 2.74, 0): walllamp(k)
        # steps between the posts, of pinkish stone, and the low plinth they are let into
        k.box(-1.22, 0, 0, 1.22, .43, .42, gran, lm=14, skip='yz'); k.box(-1.30, 0, .42, 1.30, .29, .78, gran, lm=14, skip='yz'); k.box(-1.36, 0, .78, 1.36, .145, 1.16, gran, lm=14, skip='yz'); [k.box(-q, y - .03, z, q, y + .004, z + .012, 'mt#c8a89c', lm=0) for y, z, q in ((.43, .42, 1.225), (.29, .78, 1.305), (.145, 1.16, 1.365))]
        for a, b in ((-HW, -1.22), (1.22, HW)): k.box(a, 0, 0, b, .19, .92, 'stucco#c9a878' if not y11 else 'stucco#b8a080', lm=10, skip='yz')
        # the roof: a front and a back slope, hipped at both ends, its corners drawn up
        E, F, B, R, L_, Y0, Y1 = 2.10, 1.02, -5.3, -1.80, 1.45, 3.31, 4.30; roof = 'vay#f6edf9'
        bend(k, (-E, Y0, F), (E, Y0, F), (L_, Y1, R), (-L_, Y1, R), roof, 18, 5, sag=.10, lift=.34, pw=9, lm=12, under='mt#6a5a50', seed=2); bend(k, (E, Y0, F), (E, Y0, B), (L_, Y1, R - .9), (L_, Y1, R), roof, 14, 5, sag=.08, lift=.30, pw=9, lm=10, under='mt#6a5a50', seed=3); bend(k, (-E, Y0, B), (-E, Y0, F), (-L_, Y1, R), (-L_, Y1, R - .9), roof, 14, 5, sag=.08, lift=.30, pw=9, lm=7, under='mt#6a5a50', seed=4); bend(k, (E, Y0, B), (-E, Y0, B), (-L_, Y1, R - .9), (L_, Y1, R - .9), roof, 8, 4, sag=.1, lm=5, under='mt#6a5a50', seed=6); k.quad((-L_, Y1 - .01, R), (L_, Y1 - .01, R), (L_, Y1 - .01, R - .9), (-L_, Y1 - .01, R - .9), roof, lm=6)
        rb = 'stucco#c9bfa8'; k.box(-L_ - .05, Y1 - .06, R - .16, L_ + .05, Y1 + .20, R + .12, rb, lm=8); [beam(k, (sx * L_, Y1 - .02, R), (sx * (E - .26), Y0 + .16, F - .36), .20, .14, rb, 6) for sx in (-1, 1)]
        card(k, -.30, Y1 + .18, .30, Y1 + .78, R, 'mattroi#a8a294'); card(k, -1.42, Y1 + .18, -.34, Y1 + .80, R + .01, 'rong#948e80'); card(k, .34, Y1 + .18, 1.42, Y1 + .80, R + .01, 'rong#948e80', True); [card(k, a, Y1 + .12, a + .56, Y1 + .62, R - .01, 'phuong#948e80', f) for a, f in ((-L_ - .16, True), (L_ - .40, False))]
        for sx in (-1, 1):                                                       # the corners' phoenixes, turned out along the hips
            with k.at(sx * (E - .42), Y0 + .16, F - .22, ry=-24 if sx > 0 else 204): card(k, -.36, 0, .46, .86, 0, 'phuong2#a3957e')
        # the red board of tongues under the eaves
        def tongues(a, b, y, n):
            a, b = np.array(a, float), np.array(b, float); m = 12; t = np.linspace(0, 1, m + 1)
            for i in range(m): l0, l1 = (.34 * abs(2 * q - 1) ** 9 for q in (t[i], t[i + 1])); p, q = a + (b - a) * t[i], a + (b - a) * t[i + 1]; W_ = np.linalg.norm(b - a) / .60; k.quad((p[0], y - .20 + l0, p[2]), (q[0], y - .20 + l1, q[2]), (q[0], y + l1, q[2]), (p[0], y + l0, p[2]), 'diem', [[t[i] * W_, 0], [t[i + 1] * W_, 0], [t[i + 1] * W_, 1], [t[i] * W_, 1]], lm=0)
        tongues((-E, 0, F - .03), (E, 0, F - .03), Y0 - .02, 0); tongues((E - .03, 0, F), (E - .03, 0, B), Y0 - .02, 0)
        # its eastern side, grey, and the back
        gw = 'greywash#c4c4c4' if not y11 else 'greywash#d8c49a'; k.panel((HW, 0, 0), (0, 0, -1), (0, 1, 0), 5.2, 3.45, gw, lm=9); k.panel((-HW, 0, -5.2), (0, 0, 1), (0, 1, 0), 5.2, 3.45, gw, lm=4); k.panel((HW, 0, -5.2), (-1, 0, 0), (0, 1, 0), 2 * HW, 3.45, gw, lm=3)
    for x, z, key in ((16.38, 2.05, 'cau1'), (19.87, 2.15, 'cau2')):
        with k.at(x, 0, z): shrinepost(k, era, SG, key)
    # green things in pots before the wall
    if y11:
        [palm(k, x, z, .30, 1.15, 8, 1.15, s, (.06, .05), .035) for x, z, s in ((19.38, 1.75, 3), (19.52, 1.60, 8), (19.25, 1.62, 12))]; pot_(k, 19.38, 1.66, .24, y=.19); bush(k, 16.60, 1.35, 17.05, 1.85, .45, 1.5, 60, 'long', .42, 9); pot_(k, 16.82, 1.58, .22, y=.19)
    else: tree(k, 19.42, 2.42, .36, 2.0, .42, 140, 'broad', .32, seed=7, trunk=.020, bare=.35); [k.tube([(19.42, .40, 2.42), (19.42 + a, 1.0, 2.42 + b), (19.42 + 2.2 * a, 1.55, 2.42 + 1.8 * b)], (.016, .012, .007), 'bark', n=5) for a, b in ((.07, .03), (-.08, .02), (.02, -.07))]; bush(k, 19.20, 2.20, 19.64, 2.64, .36, .14, 60, 'fine', .16, 3); pot_(k, 19.42, 2.42, .30, 'blue'); bush(k, 16.40, 1.34, 17.12, 1.90, .50, 1.20, 190, 'broad', .30, 9); pot_(k, 16.76, 1.62, .27, y=.19)
def pot_(k, x, z, r=.24, kind='red', y=0.):
    """a big flower pot: brown clay, or white porcelain with blue hills round it"""
    blue = kind == 'blue'
    with k.at(x, y, z):
        k.lathe([(1e-3, 0), (r * .62, 0), (r * .66, r * .12), (r * .84, r * .5), (r, r * 1.12), (r * 1.10, r * 1.20), (r * 1.12, r * 1.32), (r * .94, r * 1.32), (1e-3, r * 1.2)], 'gl#b9c4d2' if blue else 'mt#8a4636', 20, sharp=(1, 5, 6, 7))
        if blue:
            g = np.random.default_rng(int(x * 100)); [k.lathe([(r * q, r * h0), (r * q2, r * h1)], 'gl#3a5486', 20) for q, h0, q2, h1 in ((1.108, 1.21, 1.127, 1.27), (.668, .10, .69, .16))]
            for i in range(22):                                                # hills and boats round it, flat on the glaze
                h = g.uniform(.42, .88); q = np.interp(h, [.12, .5, 1.12], [.66, .84, 1.0]) * r
                with k.at(ry=i * 360 / 22 + g.uniform(-6, 6)): ell(k, (0, h * r, q), (.055 * r / .3 * g.uniform(.6, 1.3), .040 * r / .3 * g.uniform(.5, 1.3), .004), 'gl#4a6494' if i % 3 else 'gl#33508a', 8, 4)
def drum(k, r=.29, L=.62):
    """the school's drum, slung on its side, its skins along x"""
    with k.at(0, 0, 0, rz=-90): k.lathe([(r, -L / 2), (r * 1.10, -L * .28), (r * 1.16, 0), (r * 1.10, L * .28), (r, L / 2)], 'gl#5c2018', 26); k.disc(r * .97, L / 2 + .002, 'mt#d2a868', 26); k.disc(r * .97, -L / 2 - .002, 'mt#d2a868', 26, up=False); [k.lathe([(r * 1.0, q - .022), (r * 1.035, q), (r * 1.0, q + .022)], 'mt#3a1a14', 26) for q in (L / 2 - .02, -L / 2 + .02)]; [ell(k, (r * 1.03 * np.cos(a), s * (L / 2 - .06), r * 1.03 * np.sin(a)), (.012, .012, .012), 'me#8a7a5a', 5, 4) for a in np.arange(24) * np.pi / 12 for s in (-1, 1)]
    for s in (-1, 1): k.tube([(s * L * .30, r * 1.02, 0), (s * L * .22, r + .20, 0)], .008, 'mt#3a2a22', n=4)
def waves(k, x0, x1, z0, y0, z1, y1, mat, x2=None, pitch=.177, amp=.024, under='mt#7a756a', nv=9, lm=0):
    """a slope of corrugated sheets, its waves real: from the eave (z0, y0) up to (z1, y1); x2: where its left side ends at the top"""
    n = int(round((x1 - x0) / pitch)) * 6; u = np.linspace(0, 1, n + 1); v = np.linspace(0, 1, nv + 1); x2 = x0 if x2 is None else x2; U, V = np.meshgrid(u, v); s = np.hypot(z1 - z0, y1 - y0); c = np.array([0, z0 - z1, y1 - y0]) / s; X = x0 + (x1 - x0) * U + (x2 - x0) * V * (1 - U); a = amp * np.cos((X - x0) / pitch * 2 * np.pi); P = np.stack([X, y0 + (y1 - y0) * V + a * c[1], z0 + (z1 - z0) * V + a * c[2]], 2)
    k.net(P, mat, lm, uv=np.stack([X - x0, V * s], 2)); k.net((P - [0, .012, 0])[:, ::-1], under, 0)
def guardhouse(k, SG, era):
    """the keeper's house between the hall and the shrine: one room under grey corrugated sheets, the drum under its eave. Its wall, door, window and roof are read off the picture of 10/2016"""
    old = era == '98'; w = {'98': 'stucco#e8e2d2', '11': 'stucco#e0b85c', '14': 'stucco#dcae5a'}[era]; roof = 'fibro#ddd6ca'; W, D, H = 4.25, 3.05, 2.44; Ye, Zt, Yt = 2.17, -3.15, 4.01; Y = lambda z: Ye + (.65 - z) * (Yt - Ye) / (.65 - Zt)
    with k.at(11.88, 0, 2.07, ry=-2.7):                                        # x along its front, z 0 the wall
        door, win = (.62, .0, 1.42, 1.95), (2.28, .86, 3.57, 1.92)
        wall(k, W, H, w, [door, win], lm=16, depth=.10)
        for (ax, az), (dx, dz), L in (((W, 0), (0, -1), D), ((W, -D), (-1, 0), W), ((0, -D), (0, 1), D)): k.panel((ax, 0, az), (dx, 0, dz), (0, 1, 0), L, H, w, lm=7)
        for x in (0, W): s = -1 if x == 0 else 1; skin(k, [(x, H, 0), (x, H, -D), (x, Y(-D) - .04, -D), (x, Y(0) - .04, 0)], None, (x + s * 9, 3, -1), w, 6)
        skin(k, [(0, H, -D), (W, H, -D), (W, Y(-D) - .04, -D), (0, Y(-D) - .04, -D)], None, (1, 3, -90), w, 4)
        if old:                                                                # a plain wooden door and shutters
            for i in (0, 1):
                with k.at(door[0] + .01 + i * .395, .02, -.06): leaf(k, .385, 1.92, 'mt#1f4a38', panels=3, lm=10)
            for i in (0, 1):
                with k.at(win[0] + .01 + i * .64, win[1] + .01, -.05): leaf(k, .63, 1.03, 'mt#1f4a38', panels=2, lm=10)
        else:
            a, b, c, d = door; frame(k, a, b, c, d, -.02, .050, 'alu', d=.06); k.quad((a, .72, -.05), (c, .72, -.05), (c, d, -.05), (a, d, -.05), 'gl#3c4442', lm=8); k.box(a, .03, -.07, c, .72, -.04, 'pl#b9b6a8', lm=8); k.box((a + c) / 2 - .045, .03, -.06, (a + c) / 2 + .045, d, -.015, 'alu', lm=0); k.box(a, .70, -.06, c, .76, -.015, 'alu', lm=0)
            a, b, c, d = win; window(k, a, b, c, d, z=-.06, n=2, rows=1, mat='alu', glass='gl#4a5450', w=.05); k.box(a - .05, b - .05, 0, c + .05, b, .04, 'alu', lm=0)
            for x, key in ((2.34, 'poster1'), (2.97, 'poster2')):
                with k.at(x, 1.08, -.02): SG.put(k, key, 0, 0, 0, w=.56, h=.79, lm=18, thick=0)
            k.box(1.52, 1.18, 0, 1.98, 1.55, .05, 'gl#2a2622', lm=8); k.box(.15, 1.18, 0, .37, 1.52, .07, 'pl#8a9a92', lm=6); k.box(.20, 1.60, 0, .32, 1.74, .02, 'mt#b8342c', lm=0); k.box(.88, 2.04, 0, 1.13, 2.15, .02, 'mt#6a665c', lm=0); [k.box(.89, y, .02, 1.12, y + .012, .028, 'mt#3a3834', lm=0) for y in (2.055, 2.08, 2.105, 2.13)]
            with k.at(3.60, 1.17, 0): k.box(0, 0, 0, .63, .57, .19, 'gl#b5241f', lm=10); k.quad((.10, .10, .192), (.53, .10, .192), (.53, .43, .192), (.10, .43, .192), 'gl#3a1814', lm=0); [k.cyl((x, .12, .195), (x, .36, .195), .062, m, n=10) for x, m in ((.21, 'pl#d8d4c8'), (.42, 'pl#c8a070'))]; k.box(.08, .245, .192, .55, .262, .20, 'pl#e8e4d8', lm=0)
        # the roof: one slope that falls to the yard, its eave on wooden brackets
        waves(k, -.55, W + .03, .65, Ye, Zt, Yt, roof, x2=-.74); [k.box(-.50 if z > -1 else -.62, Y(z) - .115, z - .03, W, Y(z) - .045, z + .03, 'mt#5a3a2a', lm=0) for z in (.52, -.35, -1.3, -2.2, -3.05)]
        for x in (.06, 2.01, W - .14): k.tube([(x, 1.72, .02), (x, 1.95, .30), (x, Y(.52) - .13, .52)], .032, 'mt#4a3426', n=5); k.box(x - .035, 1.66, 0, x + .035, Y(0) - .10, .05, 'mt#4a3426', lm=0); k.box(x - .028, Y(.52) - .18, 0, x + .028, Y(.52) - .115, .56, 'mt#4a3426', lm=0)
        with k.at(1.83, 1.72, .41, ry=-14): drum(k)
        for q in (-.20, .20): c, s = np.cos(np.radians(-14)), np.sin(np.radians(-14)); k.cyl((1.83 + q * c, 1.98, .41 - q * s), (1.83 + q * c, Y(.41) - .05, .41 - q * s), .007, 'mt#3a2a20', n=4, caps=False)
        if era == '14':                                                        # a chest for drinks with a glass case on it, against its eastern end
            with k.at(3.56, 0, .53): k.box(-.42, .06, -.28, .42, .34, .28, 'pl#2f62a8', lm=8); k.box(-.42, .34, -.28, .42, .92, .28, 'pl#e8ebea', lm=10); ell(k, (0, .62, .281), (.17, .17, .006), 'pl#d8763a', 18, 6); ell(k, (0, .62, .285), (.09, .09, .006), 'pl#f0ece4', 16, 6); k.box(-.36, .92, -.24, .36, 1.36, .24, 'gl#b9c4c4', lm=8); [k.box(*q, 'alu', lm=0) for q in ((-.37, .92, .23, -.34, 1.38, .25), (.34, .92, .23, .37, 1.38, .25), (-.37, 1.35, -.25, .37, 1.385, .25), (-.37, .91, .23, .37, .94, .25))]
def burner(k, era):
    """where votive paper is burnt, in the corner by the gate: in 2011 a small yellow arch (the grey round-topped wall of 2014 stands at the gate itself: lane.corner)"""
    m = 'stucco#e2b45e'
    if era == '11':
        with k.at(21.45, 0, .9): k.box(-.42, 0, -.50, .42, .50, .30, m, lm=10, skip='y'); a = np.linspace(0, np.pi, 13); P = [(-.40, .50), *[(-.40 * np.cos(t), 1.12 + .40 * np.sin(t)) for t in a], (.40, .50)]; I = [(-.24, .50), *[(-.24 * np.cos(t), 1.08 + .24 * np.sin(t)) for t in a], (.24, .50)]; [k.quad((p[0], p[1], .30), (q[0], q[1], .30), (r[0], r[1], .30), (s[0], s[1], .30), m, lm=8) for p, q, r, s in zip(P[:-1], I[:-1], I[1:], P[1:])]; [skin(k, [(p[0], p[1], .30), (q[0], q[1], .30), (q[0], q[1], -.50), (p[0], p[1], -.50)], None, (p[0] * 40, 40, -.1), m, 6) for p, q in zip(P[:-1], P[1:])]; skin(k, [(x, y, -.05) for x, y in I], None, (0, 1, 9), 'mt#14110f', 0); skin(k, [(x, y, -.50) for x, y in P], None, (0, 1, -9), m, 5)

def mend(pl, im, names):
    """the hall's inner walls go on a little behind the back wall, into the roof and under the floor; a texel there sees the sun or nothing at all, and its light would creep into the wall beside it. Such texels, and
    the page's empty ones round them, take the light of the wall's own nearest ones (pl: glowpack.Place after its light was made)"""
    import cv2, school; (r, c), P, _, M_, _ = pl.where(); t = lambda x, z, a: (x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)); u, v = t(P[:, 0] - school.OX, P[:, 2] - school.OZ, math.radians(school.RY)); x, z = t(u - .9, v + 3.3, -math.radians(TURN)); y = P[:, 1] - G0 + school.GATE
    W, EY, EZ, BY, BZ, RY, RZ = 11.1, 2.52, .50, 2.80, -10.5, 6.05, -5.27; f, b = (EZ - z) / (EZ - RZ), (z - BZ) / (RZ - BZ); under = np.where(z > RZ, EY + (RY - EY) * f - .11 * np.sin(np.pi * f), BY + (RY - BY) * b - .10 * np.sin(np.pi * b)) - .07; lime = np.array([n.startswith('limewhite') for n in names])[M_]; im = im.copy(); n = 0
    for on, inside in ((abs(x - .29) < .02, z > -9.40), (abs(x - W + .29) < .02, z > -9.40), (abs(z + 9.75) < .02, (x > .60) & (x < W - .60))):
        on = on & lime & (z > -10.2) & (z < -.9) & (y > -.2) & (y < 6.2); good = on & inside & (y > .46) & (y < under - .24)                      # (the cleaning of the light has carried the sun two or three texels in)
        if not good.any(): continue
        S, V = np.zeros(im.shape[:2], np.uint8), np.zeros(im.shape[:2], np.uint8); S[r[on], c[on]] = 1; V[r[good], c[good]] = 1; R = (cv2.dilate(S, np.ones((7, 7), np.uint8)) > 0) & ((S > 0) | (pl.tri < 0)) & (V == 0); a, k = im * V[..., None], V.astype(np.float32); w = np.ones((3, 3), np.float32)
        for _ in range(40):
            q, m = cv2.filter2D(a, -1, w, borderType=cv2.BORDER_CONSTANT), cv2.filter2D(k, -1, w, borderType=cv2.BORDER_CONSTANT); new = R & (k == 0) & (m > 0)
            if not new.any(): break
            a[new] = q[new] / m[new][:, None]; k[new] = 1
        R &= k > 0; im[R] = a[R]; n += int(R.sum())
    print('  mended:', n, 'texels of the hall', flush=True); return im
