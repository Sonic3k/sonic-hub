"""python3 bikes.py : what drives and stands in the streets, as it was about in June 2013: underbone motorbikes and scooters with their riders, bicycles, cars, a city bus → ../kit/traffic.json, traffic.bin
Each as it is seen near by, from some thirty metres on, and far off (three shapes). x forward, y up, z to the right, metres; the ground at y 0. Every corner carries its paint, what of its paint is thrown anew for each one (paint,
shirt, trousers, helmet …), how it shines, whether it is a lamp or turns with a wheel, and how open it lies to the sky (glowpack.py). Nobody in particular, no makes, no plates to read. It needs nothing of the city's own data"""
import os, json, gzip, struct, time, numpy as np; import mods; from mods import M, Kit; from kit import nrm; from glowpack import Place, lin
OUT = '/home/claude/hn/kit/'; TEX = '/home/claude/vb/make/tex'; SKY = np.ones((64, 128, 3), np.float32); SKY[32:] = .30; REF = .65
OWN, PAINT, SHIRT, LEGS, HAT, SHIRT2, LEGS2, HAT2, SKIN = range(9); MATT, SATIN, GLOSS, CHROME, GLASS, HEAD, TAIL, LIT = range(8)
BLACK, TYRE, STEEL, SEAT = '#17181a', '#141416', '#9a9ca0', '#1a1a1c'
class Shape:
    """quads with their corners; q: how fine (2 near, 1 further on, 0 far off)"""
    def __init__(s, q): s.q = q; s.P, s.N, s.F, s.A = [], [], [], []; s.n = 0; s.turn = 0
    def put(s, P, N, F, c, slot=OWN, shine=MATT):
        P = np.asarray(P, float).reshape(-1, 3); s.P.append(P); s.N.append(nrm(np.asarray(N, float).reshape(-1, 3))); s.F.append(np.asarray(F, int).reshape(-1, 4) + s.n); s.A.append(np.c_[np.array([np.sqrt(lin(k)) for k in c]) if isinstance(c, list) else np.tile(np.sqrt(lin(c)), (len(P), 1)), np.tile([slot, shine, s.turn], (len(P), 1))]); s.n += len(P)
    def net(s, P, c, slot=OWN, shine=MATT, closed=True, out=None):
        """a skin over rows of points; its outside away from `out` (a point a row; else each row's middle); one colour, or a list with one for each row"""
        P = np.asarray(P, float); R, n = P.shape[:2]; d = np.gradient(P, axis=0); e = (np.roll(P, -1, 1) - np.roll(P, 1, 1)) if closed else np.gradient(P, axis=1); N = np.cross(e, d); m = P.mean(1, keepdims=True) if out is None else np.asarray(out, float).reshape(R, 1, 3); N *= np.sign(((P - m) * N).sum() + 1e-12)
        for r in (0, R - 1):                                     # a row drawn to a point looks along the shape
            if np.ptp(P[r], axis=0).max() < .012: N[r] = (P[r].mean(0) - P[1 if r == 0 else R - 2].mean(0))
        if isinstance(c, list): c = [k for k in c for _ in range(n)]
        s.put(P, N, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(R - 1) for i in range(n if closed else n - 1)], c, slot, shine)
    def loft(s, S, c, slot=OWN, shine=GLOSS, n=8, p=2.):
        """through ellipses across x: (x, y, half height, half width), squarer the larger p"""
        a = (np.arange(n) + .5) / n * 2 * np.pi; f = lambda v: np.sign(v) * np.abs(v) ** (2 / p); s.net([[(x, y + h * f(np.sin(t)), w * f(np.cos(t))) for t in a] for x, y, h, w in S], c, slot, shine)
    def tube(s, path, r, c, slot=OWN, shine=SATIN, n=6):
        P = np.asarray(path, float); k = len(P); r = np.broadcast_to(np.asarray(r, float), (k,)); t = nrm(np.gradient(P, axis=0)); a = nrm(np.cross(t[0], [0, 1, 0] if abs(t[0][1]) < .9 else [1, 0, 0])); g = np.arange(n) / n * 2 * np.pi; rows = []
        for i in range(k): a = nrm(a - (a @ t[i]) * t[i]); b = np.cross(t[i], a); rows.append(P[i] + (np.outer(np.cos(g), a) + np.outer(np.sin(g), b)) * r[i])
        s.net(rows, c, slot, shine)
    def ball(s, c0, r, c, slot=OWN, shine=MATT, n=8, m=5, a1=np.pi):
        a = np.arange(n) / n * 2 * np.pi; r = np.broadcast_to(r, (3,)); s.net([[(c0[0] + r[0] * np.sin(t) * np.cos(b), c0[1] + r[1] * np.cos(t), c0[2] + r[2] * np.sin(t) * np.sin(b)) for b in a] for t in np.linspace(0, a1, m + 1)], c, slot, shine, out=np.tile(c0, (m + 1, 1)))
    def box(s, x0, y0, z0, x1, y1, z1, c, slot=OWN, shine=MATT, skip=''):
        lo, hi = np.array([x0, y0, z0], float), np.array([x1, y1, z1], float)
        for k, f in enumerate('xXyYzZ'):
            if f in skip: continue
            ax, u, v = k // 2, (k // 2 + 1) % 3, (k // 2 + 2) % 3; P = np.zeros((4, 3)); P[:, ax] = hi[ax] if k % 2 else lo[ax]; P[:, u] = [lo[u], hi[u], hi[u], lo[u]]; P[:, v] = [lo[v], lo[v], hi[v], hi[v]]; n = np.zeros(3); n[ax] = 1 if k % 2 else -1; s.put(P, np.tile(n, (4, 1)), [[0, 1, 2, 3]], c, slot, shine)
    def quad(s, P, n, c, slot=OWN, shine=MATT): s.put(P, np.tile(n, (4, 1)), [[0, 1, 2, 3]], c, slot, shine)
    def wheel(s, x, y, r, w, turn, z=0., spokes=6, rim=STEEL):
        """tyre, rim and spokes, that turn about the hub"""
        s.turn = turn; q = s.q; n = (8, 9, 14)[q]; g = np.arange(n) / n * 2 * np.pi; ring = lambda R, Z: [(x + R * np.cos(a), y + R * np.sin(a), z + Z) for a in g]; b = r * (.76 if w < .2 else .66); at = lambda k: [(x, y, z)] * k
        if q == 0: s.net([ring(r, -w / 2), ring(r, w / 2)], TYRE, out=at(2)); s.net([ring(r, w * .5), ring(.01, w * .5)], '#46484b', out=at(2)); s.net([ring(r, -w * .5), ring(.01, -w * .5)], '#46484b', out=at(2)); s.turn = 0; return
        s.net([ring(b, -w * .34), ring(r * .93, -w * .5), ring(r, 0), ring(r * .93, w * .5), ring(b, w * .34)] if q > 1 else [ring(b, -w * .4), ring(r, -w * .3), ring(r, w * .3), ring(b, w * .4)], TYRE, out=at(5 if q > 1 else 4))
        if w > .15:
            for e in (-1, 1):                                     # a dished cover, darker between its spokes
                s.net([ring(b, e * w * .36), ring(b * .86, e * w * .31)], rim, shine=SATIN, out=at(2)); s.net([ring(b * .86, e * w * .31), ring(b * .30, e * w * .27)], '#3b3d40', out=at(2)); s.net([ring(b * .30, e * w * .33), ring(.01, e * w * .36)], rim, shine=SATIN, out=at(2))
                for k in range(7 if q > 1 else 0): a = k / 7 * 2 * np.pi; d = np.array([np.cos(a), np.sin(a), 0]); t = np.array([-np.sin(a), np.cos(a), 0]) * .026; o = np.array([x, y, z + e * w * .34]); s.quad([o + d * b * .28 - t, o + d * b * .9 - t * .8, o + d * b * .9 + t * .8, o + d * b * .28 + t], [0, 0, e], rim, shine=SATIN)
        else:
            if q > 1: s.net([ring(b * 1.02, w * .3), ring(b * .9, 0), ring(b * 1.02, -w * .3)], rim, shine=CHROME, out=at(3))
            for k in range(spokes if q > 1 else 0): a = k / spokes * 2 * np.pi; d = np.array([np.cos(a), np.sin(a), 0]); e = np.array([-np.sin(a), np.cos(a), 0]) * (.022 if spokes < 9 else .006); o = np.array([x, y, z]); s.quad([o + d * .03 - e, o + d * b - e * .7, o + d * b + e * .7, o + d * .03 + e], [0, 0, 1], rim, shine=CHROME)
            s.tube([(x, y, z - w * .7), (x, y, z + w * .7)], r * .16, STEEL, n=6 if q > 1 else 3)
        s.turn = 0
def fork(s, x, y, top, dx=.055):
    for z in (-1, 1): s.tube([(x, y, z * dx), (top[0] + .02, top[1], z * dx * .9)], .018, STEEL, shine=CHROME, n=5 if s.q > 1 else 3)
def grips(s, y=1.0, x=.40):
    s.tube([(x - .06, y, -.33), (x + .02, y + .02, -.12), (x + .02, y + .02, .12), (x - .06, y, .33)], .014, BLACK, n=5 if s.q > 1 else 3)
    if s.q > 1:
        for z in (-1, 1): s.tube([(x - .01, y + .01, z * .24), (x + .02, y + .15, z * .29)], .005, STEEL, n=3); s.ball((x + .02, y + .185, z * .30), (.014, .036, .058), BLACK, shine=SATIN, n=6, m=3)
def guard(s, x, r, a0, a1, k, w, c, slot, shine): s.net([[(x + R * np.cos(a), r + R * np.sin(a), z) for z, R in ((-w, r + .03), (0, r + .05), (w, r + .03))] for a in np.linspace(a0, a1, k)], c, slot, shine, closed=False, out=[(x, r, 0)] * k)
def underbone(s, stand=False, chrome=False, basket=False):
    """the step-through everybody had: thin 17-inch wheels, a leg shield, a long flat seat"""
    q = s.q; s.wheel(.62, .285, .285, .075, 1); s.wheel(-.62, .285, .285, .08, 2)
    if q == 0: s.loft([(.52, .78, .22, .10), (.25, .50, .14, .12), (-.2, .56, .16, .13), (-.85, .74, .06, .07)], '#ffffff', PAINT, n=5); s.loft([(.05, .76, .03, .10), (-.7, .82, .04, .10)], SEAT, n=4); return
    n = 8 if q > 1 else 5; dull = CHROME if chrome else GLOSS; c2 = ('#c9cbce', OWN) if chrome else ('#ffffff', PAINT)
    # the front: head with its lamp, leg shield, mudguard
    s.loft([(.34, 1.0, .02, .05), (.42, 1.01, .055, .10), (.51, .985, .055, .085), (.565, .97, .03, .05)], '#ffffff', PAINT, n=n)
    if q > 1: s.ball((.553, .968, 0), (.03, .045, .062), '#e9ece8', shine=HEAD, n=8, m=4)
    else: s.quad([(.575, .93, -.055), (.575, .93, .055), (.565, 1.01, .055), (.565, 1.01, -.055)], [1, 0, 0], '#e9ece8', shine=HEAD)
    s.net([[(x + d * np.cos(a), y, w * np.sin(a)) for a in np.linspace(-1.33, 1.33, 5)] for x, y, d, w in ((.47, .90, .02, .135), (.46, .74, .05, .19), (.36, .52, .08, .205), (.22, .34, .09, .16))], '#ffffff', PAINT, GLOSS, closed=False, out=[(.2, .9, 0), (.2, .74, 0), (.1, .52, 0), (0, .34, 0)])
    guard(s, .62, .285, .25, 2.6, 7 if q > 1 else 4, .055, *c2, dull); fork(s, .62, .285, (.46, .86, 0))
    # the frame's back, the side panels up to the tail, the seat
    s.loft([(.40, .80, .10, .055), (.24, .56, .09, .06), (.02, .50, .08, .07), (-.16, .56, .13, .105), (-.42, .66, .10, .125), (-.72, .735, .06, .085), (-.92, .77, .025, .05)], '#ffffff', PAINT, n=n)
    s.loft([(.06, .725, .012, .05), (-.02, .765, .04, .115), (-.30, .80, .05, .135), (-.58, .845, .05, .12), (-.74, .855, .035, .09), (-.78, .85, .01, .05)], SEAT, shine=SATIN, n=n)
    s.box(-.16, .19, -.10, .20, .40, .10, '#6e7074', shine=SATIN); s.tube([(.20, .30, 0), (.34, .32, 0)], .055, '#85878b', n=6); s.tube([(.10, .22, .12), (-.30, .25, .13), (-.86, .34, .15)], [.022, .03, .042], '#a9abae', shine=CHROME, n=6); s.ball((-.925, .765, 0), (.03, .035, .07), '#a01a14', shine=TAIL, n=6, m=3)
    if q > 1:
        guard(s, -.62, .285, .9, 3.0, 6, .06, *(c2 if chrome else (BLACK, OWN)), dull); s.box(-.965, .50, -.095, -.955, .66, .095, '#e6e6e0'); s.tube([(-.55, .86, -.12), (-.86, .88, -.11), (-.90, .88, 0), (-.86, .88, .11), (-.55, .86, .12)], .011, STEEL, shine=CHROME, n=4)
        for z in (-1, 1): s.ball((.47, .80, z * .15), (.03, .028, .03), '#c8661c', shine=GLOSS, n=5, m=3); s.ball((-.90, .70, z * .11), (.03, .025, .03), '#c8661c', shine=GLOSS, n=5, m=3); s.tube([(0, .25, z * .10), (0, .25, z * .24)], .014, BLACK, n=4); s.tube([(-.60, .30, z * .10), (-.32, .62, z * .12)], .02, STEEL, shine=CHROME, n=4)
        s.net([[(.02, .20 + .30 * v, -.115), (-.6, .23 + .10 * v, -.115)] for v in (0, .35)], '#3a3b3d', closed=False, out=[(0, .3, 0)] * 2)
        if basket:
            for z in np.linspace(-.15, .15, 5): s.quad([(.58, .78, z - .006), (.84, .84, z - .006), (.84, .84, z + .006), (.58, .78, z + .006)], [0, 1, 0], STEEL); s.quad([(.84, .84, z - .006), (.88, 1.06, z - .006), (.88, 1.06, z + .006), (.84, .84, z + .006)], [1, 0, 0], STEEL)
            s.tube([(.58, 1.04, -.17), (.88, 1.06, -.17), (.88, 1.06, .17), (.58, 1.04, .17)], .008, STEEL, n=4)
    grips(s)
    if stand: s.tube([(-.08, .24, -.09), (-.12, .01, -.24)], .013, BLACK, n=4)
def scooter(s, stand=False, big=False):
    """an automatic: a broad apron, a floor for the feet, a full tail; big: tall wheels and a little screen"""
    q = s.q; r = .275 if big else .235; s.wheel(.64, r, r, .095, 1, spokes=5, rim='#8d8f93'); s.wheel(-.60, r, r, .105, 2, spokes=5, rim='#8d8f93')
    if q == 0: s.loft([(.52, .80, .24, .14), (.38, .42, .10, .15), (-.1, .40, .10, .15), (-.4, .60, .16, .16), (-.9, .72, .05, .06)], '#ffffff', PAINT, n=5); s.loft([(-.02, .78, .03, .11), (-.7, .82, .04, .11)], SEAT, n=4); return
    n = 8 if q > 1 else 5; s.loft([(.33, 1.02, .02, .07), (.40, 1.03, .06, .13), (.50, 1.0, .06, .11), (.56, .98, .03, .06)], '#ffffff', PAINT, n=n)
    if q > 1: s.ball((.548, .985, 0), (.028, .042, .072), '#e9ece8', shine=HEAD, n=8, m=4)
    else: s.quad([(.57, .95, -.06), (.57, .95, .06), (.56, 1.02, .06), (.56, 1.02, -.06)], [1, 0, 0], '#e9ece8', shine=HEAD)
    # the apron, its inner side dark, down into the floor
    rows = [(.40, .95, .09, .115), (.40, .80, .13, .175), (.40, .62, .14, .20), (.36, .44, .12, .19), (.24, .31, .08, .165)]
    s.net([[(x + d * np.cos(a), y, w * np.sin(a)) for a in np.linspace(-1.45, 1.45, 6)] for x, y, d, w in rows], '#ffffff', PAINT, GLOSS, closed=False, out=[(x - .3, y, 0) for x, y, d, w in rows]); s.net([[(x + .03, y, w * .96 * t) for t in (-1, 0, 1)] for x, y, d, w in rows], '#26272a', shine=SATIN, closed=False, out=[(x + .3, y, 0) for x, y, d, w in rows])
    s.box(-.14, .285, -.165, .30, .33, .165, '#26272a', shine=SATIN); guard(s, .64, r, .35, 2.5, 6 if q > 1 else 4, .07, '#ffffff', PAINT, GLOSS); fork(s, .64, r, (.50, .60, 0), .065)
    s.loft([(-.08, .40, .10, .11), (-.16, .50, .20, .155), (-.40, .57, .19, .175), (-.68, .65, .13, .155), (-.88, .72, .06, .10), (-.95, .74, .025, .06)], '#ffffff', PAINT, n=n, p=2.4)
    s.loft([(.0, .735, .012, .06), (-.08, .775, .04, .125), (-.34, .80, .045, .15), (-.62, .84, .045, .135), (-.80, .85, .015, .07)], SEAT, shine=SATIN, n=n)
    s.box(-.62, .19, -.12, -.20, .33, -.05, '#54565a', shine=SATIN); s.tube([(-.30, .28, .13), (-.55, .30, .15), (-.92, .36, .16)], [.03, .05, .055], '#3a3b3e', shine=SATIN, n=6); s.ball((-.935, .735, 0), (.03, .045, .10), '#a01a14', shine=TAIL, n=7, m=3)
    if q > 1:
        s.box(-1.0, .45, -.095, -.99, .61, .095, '#e6e6e0'); s.tube([(-.58, .87, -.13), (-.88, .90, -.11), (-.93, .90, 0), (-.88, .90, .11), (-.58, .87, .13)], .013, '#b9bbbe', shine=CHROME, n=4); s.box(-.97, .60, -.04, -.93, .64, .04, BLACK)
        for z in (-1, 1): s.ball((.50, .80, z * .13), (.035, .025, .045), '#c8661c', shine=GLOSS, n=5, m=3)
        if big: s.net([[(.52 - .10 * v, 1.04 + .26 * v, (.17 - .04 * v) * t) for t in (-1, 0, 1)] for v in (0, .5, 1)], '#8fa3a8', shine=GLASS, closed=False, out=[(.2, 1.1, 0)] * 3)
    grips(s, 1.02, .39)
    if stand: s.tube([(-.10, .28, -.10), (-.13, .01, -.24)], .013, BLACK, n=4)
def limb(s, P, r, c, slot):
    s.tube(P, r, c, slot, MATT, 6 if s.q > 1 else 3)
def head(s, x, y, slot=HAT, mask=None, hood=None, hat=False, glasses=True, long_=False, slotS=SHIRT, bare=False):
    q = s.q; n = 8 if q > 1 else 5
    if q == 0: s.ball((x, y + .03, 0), (.135, .135, .115), '#d9c896' if hat else '#ffffff', OWN if hat else slot, GLOSS, n=5, m=2); return
    s.ball((x, y - .005, 0), (.092, .118, .076), '#ffffff', SKIN, MATT, n=n, m=5 if q > 1 else 3); s.ball((x - .035, y + .005, 0), (.078, .108, .083), '#16110f', shine=SATIN, n=n, m=4 if q > 1 else 3)
    if q > 1: s.ball((x + .088, y - .012, 0), (.022, .026, .015), '#ffffff', SKIN, n=5, m=3)
    if mask: s.ball((x + .040, y - .048, 0), (.066, .052, .068), mask, n=7 if q > 1 else 4, m=4 if q > 1 else 2)
    if glasses and q > 1: s.ball((x + .068, y + .026, 0), (.03, .021, .066), '#0d0d10', shine=GLASS, n=7, m=3)
    if hood: s.net([[(x + a * np.cos(t) - .035, y + h, b * np.sin(t)) for t in np.linspace(.75, 2 * np.pi - .75, 9)] for h, a, b in ((-.24, .15, .19), (-.12, .10, .12), (.0, .105, .10), (.09, .09, .09))], '#ffffff', slotS, closed=False, out=[(x, y + h, 0) for h in (-.24, -.12, 0, .09)])
    if long_: s.loft([(x - .13, y - .16, .15, .055), (x - .075, y - .05, .12, .085)], '#16110f', shine=SATIN, n=6)
    if hat:
        k = 14 if q > 1 else 8; g = np.arange(k) / k * 2 * np.pi; cone = lambda S: [[(x - .01 + R * np.cos(a), y + h, R * np.sin(a)) for a in g] for R, h in S]; s.net(cone(((.215, .055), (.11, .14), (.004, .215))), '#dccb9a', out=[(x, y - .3, 0)] * 3); s.net(cone(((.212, .052), (.004, .19))), '#a8956a', out=[(x, y + 1, 0)] * 2); return
    if bare: return
    # the half helmet, its rim and little peak
    k = 11 if q > 1 else 6; g = np.arange(k) / k * 2 * np.pi; s.net([[(x - .018 + .128 * R * np.cos(a), y + .035 + h - .02 * (np.cos(a) < -.2) * (R > .8), .108 * R * np.sin(a)) for a in g] for R, h in ((1.0, 0), (1.0, .035), (.86, .085), (.50, .118), (.02, .127))[0 if q > 1 else 1:]], '#ffffff', slot, GLOSS, out=[(x - .018, y, 0)] * (5 if q > 1 else 4))
    if q > 1: s.net([[(x + .10 + d * np.cos(t), y + .042 - d * .15, .085 * np.sin(t) * (1 + d * 2)) for t in np.linspace(-1.35, 1.35, 5)] for d in (0, .075)], BLACK, shine=SATIN, closed=False, out=[(x, y - .3, 0)] * 2)
def rider(s, x=-.30, seat=.83, slotS=SHIRT, slotL=LEGS, slotH=HAT, floor=False, sleeves=False, jacket=False, reach=(.345, 1.03, .29), slim=1., mask=None, hat=False, behind=False, lean=0., long_=False, glasses=True, pedal=False, bare=False, skirt=False):
    """on a saddle at (x, seat), looking along +x: hands to the grips (or on the one before him), feet to the pegs, the floor or the pedals"""
    q = s.q; w, b = slim, lean; n = 9 if q > 1 else 6
    if q == 0: s.net([[(cx + h * np.cos(a), y, d * np.sin(a)) for a in (np.arange(6) + .5) / 6 * 2 * np.pi] for y, cx, h, d in ((seat - .06, x - .02, .15, .18 * w), (seat + .38, x + .07 + b * .6, .15, .22 * w), (seat + .58, x + .11 + b, .05, .07))], '#ffffff', slotS, MATT); s.loft([(x - .05, seat, .09, .15), (x + .38, seat - .12, .10, .17), (x + .34, .40, .10, .15)], '#ffffff', slotL, MATT, n=4); head(s, x + .15 + b, seat + .725, slotH, hat=hat); return
    g = (np.arange(n) + .5) / n * 2 * np.pi; f = lambda v: np.sign(v) * np.abs(v) ** .85; S = [(seat - .02, x - .02, .13, .165 * w), (seat + .10, x, .13, .160 * w), (seat + .25, x + .035 + b * .3, .112, .150 * w), (seat + .40, x + .07 + b * .6, .122, .180 * w), (seat + .505, x + .095 + b * .85, .090, .175 * w), (seat + .56, x + .11 + b, .055, .085)]; S = S if q > 1 else [S[0], S[2], S[3], S[5]]
    s.net([[(cx + h * f(np.cos(a)), y, d * f(np.sin(a))) for a in g] for y, cx, h, d in S], '#ffffff', slotS, MATT); hx, hy = x + .155 + b * 1.15, seat + .725; s.tube([(x + .11 + b, seat + .54, 0), (hx - .01, hy - .07, 0)], .046, '#ffffff', SKIN, MATT, n=6 if q > 1 else 4); head(s, hx, hy, slotH, mask, jacket, hat, glasses, long_, slotS, bare)
    for z in (-1, 1):
        A, H = np.array([x + .095 + b * .85, seat + .475, z * .175 * w]), np.array([reach[0], reach[1], z * reach[2]]); K = (A + H) / 2 + [-.06, -.11, z * .05]
        if sleeves or jacket: limb(s, [A, (A + K) / 2, K, H - (H - K) * .06], [.060, .056, .050, .036], '#ffffff', slotS)
        else: limb(s, [A, A + (K - A) * .55, A + (K - A) * .8], [.062, .058, .06], '#ffffff', slotS); limb(s, [A + (K - A) * .6, K, H], [.042, .040, .028], '#ffffff', SKIN)
        if q > 1: s.ball(tuple(H), (.045, .032, .040), '#d6d0c2' if jacket else '#ffffff', OWN if jacket else SKIN, n=5, m=3)
        if pedal: F, L = np.array([-.06 + z * .13, .33 + z * .08, z * .12]), np.array([.14 + z * .06, .74 + z * .08, z * .11])
        elif behind: L, F = np.array([x + .38, seat - .08, z * .23]), np.array([x + .16, .36, z * .20])
        elif floor: L, F = np.array([.16, .72, z * .12]), np.array([.12, .385, z * .09])
        else: L, F = np.array([.14, .72, z * .165]), np.array([.02, .31, z * .175])
        B = np.array([x - .02, seat + .03, z * .085]); limb(s, [B, (B + L) / 2 + [0, .02, 0], L, F + [0, .03, 0]], [.098, .090, .070, .050], '#ffffff', slotL); s.ball((F[0] + .06, F[1] - .02, F[2]), (.13, .042, .046), '#5a4436' if floor else '#2a2320', n=6 if q > 1 else 4, m=3 if q > 1 else 2)
    if skirt and q > 1: s.net([[(x + .02 + u * .40, seat + .07 - u * .10 - .30 * v, (.19 + .02 * v) * t) for t in (-1, -.4, .4, 1)] for u, v in ((0, 0), (1, 0), (1.05, .6), (1.0, 1.2))], '#ffffff', slotS, closed=False, out=[(x, seat - .5, 0)] * 4)
def bag(s, x, y, z, r, c): s.ball((x, y, z), r, c, n=8 if s.q > 1 else 5, m=5 if s.q > 1 else 3)
def cycle(s, basket=True):
    q = s.q; col = ('#ffffff', PAINT, GLOSS)
    for x in (-.53, .53): s.wheel(x, .33, .33, .032, 1 if x > 0 else 2, spokes=14 if q > 1 else 6)
    if q == 0: s.tube([(-.5, .4, 0), (.4, .75, 0)], .03, *col, n=4); return
    n = 5 if q > 1 else 3; A, B, H, T = (-.06, .29, 0), (-.20, .86, 0), (.36, .80, 0), (.41, .64, 0)
    for p in ([A, B], [(-.17, .74, 0), H], [A, T], [H, T], [T, (.53, .33, .045)], [T, (.53, .33, -.045)]): s.tube(p, .015, *col, n=n)
    if q > 1:
        for z in (-.045, .045): s.tube([B, (-.53, .33, z)], .009, *col, n=3); s.tube([A, (-.53, .33, z)], .010, *col, n=3)
        for x in (-.53, .53): s.net([[(x + .36 * np.cos(a), .33 + .36 * np.sin(a), z) for z in (-.022, .022)] for a in np.linspace(.35, 2.9, 7)], '#ffffff', PAINT, GLOSS, closed=False, out=[(x, .33, 0)] * 7)
    s.tube([(.17, .97, -.27), (.32, .99, -.14), (.32, .99, .14), (.17, .97, .27)], .012, STEEL, shine=CHROME, n=4); s.tube([H, (.33, .99, 0)], .012, STEEL, n=4); s.ball((-.24, .89, 0), (.14, .035, .08), '#2a1c16', shine=SATIN, n=6, m=3)
    if basket: s.net([[(.60 + a, y, b) for a, b in ((-.12 * k, -.16 * k), (.14 * k, -.16 * k), (.14 * k, .16 * k), (-.12 * k, .16 * k))] for y, k in ((.70, .8), (.93, 1.05))], '#8d8f92', out=[(.6, .7, 0), (.6, .93, 0)])
def baskets(s):
    """what a street vendor has behind her: two bamboo baskets of fruit, a tray across"""
    for z in (-1, 1): s.net([[(-.55 + R * np.cos(a), y, z * .31 + R * .8 * np.sin(a)) for a in np.arange(8) / 8 * 2 * np.pi] for R, y in ((.16, .36), (.25, .66), (.25, .70))], '#a98552', out=[(-.55, y, z * .31) for y in (.36, .66, .70)]); s.ball((-.55, .69, z * .31), (.23, .10, .18), ('#c8452a', '#7da23c')[z > 0], n=8, m=3, a1=np.pi / 2)
    s.box(-.80, .86, -.30, -.34, .90, .30, '#b08a58')
def parcel(s): s.box(-.93, .87, -.25, -.50, 1.20, .25, '#b08a5c'); s.box(-.935, .87, -.03, -.495, 1.205, .03, '#d8c9a0', shine=SATIN)
# a car's measures: length, width, height; its hubs (front, rear) and the wheels' radius; how high the hood's front edge, the windscreen's foot, the belt line and the rear edge lie; where along it the windscreen's
# foot and top, the rear window's top and foot are; the posts between the side windows, each at the belt and at the roof; how high the crease along the side runs
CAR = dict(sedan=dict(L=4.30, W=1.70, H=1.46, ax=(1.31, -1.24), r=.30, y=(.71, .90, .95, .93), g=(1.10, .30, -.98, -1.55), posts=((.03, .01), (-1.02, -.88)), k=.69),
           hatch=dict(L=3.55, W=1.60, H=1.49, ax=(1.11, -1.26), r=.275, y=(.75, .93, .99, .99), g=(1.02, .40, -1.46, -1.70), posts=((-.02, -.03), (-.98, -.95)), k=.71),
           van=dict(L=4.58, W=1.77, H=1.74, ax=(1.48, -1.27), r=.32, y=(.83, 1.04, 1.09, 1.09), g=(1.36, .54, -1.98, -2.21), posts=((.24, .22), (-.72, -.73), (-1.64, -1.62)), k=.77))
def car(s, kind, band=None):
    """a sedan, a small hatchback, a seven-seater. Its parts share their edges: sides cut out round the wheels, bumpers and the lamps' bands bent round the corners, hood, deck, roof; windows and posts are pieces of one skin. band: the colour of a stripe along its doors"""
    K = CAR[kind]; q = s.q; l, w, H, r = K['L'] / 2, K['W'] / 2, K['H'], K['r']; (xf, xr), (yh, yc, yb, yd), (c0, r0, r1, c1), posts, yk = K['ax'], K['y'], K['g'], K['posts'], K['k']; PLAIN, BODY, DARK, RIM = '#ffffff', PAINT, '#0e0f11', '#b4b7ba'
    top = lambda x: float(np.interp(x, (-l + .07, c1, c0, l - .12), (yd, yb, yc, yh)))
    if q == 0:                                                       # far off: a hull, dark windows, a roof, four wheels
        S = [(l - .01, .50, .16, w * .80), (l - .22, .53, .24, w * .96), (c0 + .05, .55, top(c0) - .56, w), (c1, .58, yb - .59, w), (-l + .20, .59, yd - .62, w * .96), (-l + .01, .58, yd - .69, w * .82)]; s.loft(S, PLAIN, BODY, n=6, p=4.)
        a = (np.arange(6) + .5) / 6 * 2 * np.pi; sq = lambda v: np.sign(v) * np.abs(v) ** .5
        for (x, y, h, d), sg in ((S[0], 1), (S[-1], -1)): s.put([(x, y + h * sq(np.sin(t)), d * sq(np.cos(t))) for t in a], [[sg, 0, 0]] * 6, [[0, 1, 2, 3], [0, 3, 4, 5]], PLAIN, BODY, GLOSS)
        ring = lambda y, a, b, z: [(a, y, -z), (a, y, z), ((a + b) / 2, y, z), (b, y, z), (b, y, -z), ((a + b) / 2, y, -z)]; s.net([ring(yc - .03, c0, c1, w * .92), ring(H - .06, r0, r1, w * .70)], ['#0c1013', '#2b3841'], shine=GLASS)
        s.net([ring(H - .06, r0 + .02, r1 - .02, w * .71), ring(H, r0 - .25, r1 + .25, w * .45)], PLAIN, BODY, GLOSS, out=[(0, 0, 0)] * 2); s.quad([(r0 - .25, H, -w * .45), (r0 - .25, H, w * .45), (r1 + .25, H, w * .45), (r1 + .25, H, -w * .45)], [0, 1, 0], PLAIN, BODY, GLOSS)
        for sg in (-1, 1):
            for x, y0, y1, z0, z1, c, sh in ((l + .004, .49, .60, .36, .70, '#c9d0d4', HEAD), (-l - .004, .61, .73, .42, .72, '#a3150f', TAIL)): s.quad([(x, y0, sg * w * z0), (x, y0, sg * w * z1), (x, y1, sg * w * z1), (x, y1, sg * w * z0)], [np.sign(x), 0, 0], c, shine=sh)
        s.box(-l + .4, .18, -w * .85, l - .4, .32, w * .85, DARK, skip='Y'); g = np.arange(8) / 8 * 2 * np.pi
        for x, t in ((xf, 1), (xr, 2)):
            for z in (-1, 1):
                ring = lambda e, d: [(x + e * r * np.cos(a), r + e * r * np.sin(a), z * d) for a in g]; s.turn = t; s.net([ring(1, w - .22), ring(1, w + .005)], TYRE, out=[(x, r, 0)] * 2); s.put(ring(1, w + .005), [[0, 0, z]] * 8, [[0, 1, 2, 3], [0, 3, 4, 5], [0, 5, 6, 7]], '#46484b'); s.turn = 0
        return
    fine = q > 1; R = r + .05; xs, xe = xf + R, xr - R; NA = 7 if fine else 4
    slim = lambda x: 1 - .05 * np.clip((abs(x) - (l - .95)) / .5, 0, 1) ** 2                                             # (narrower towards its ends)
    zz = lambda x, y: w * slim(x) - float(np.interp(y, (.18, .30, yk, yk + .05, 1.0), (.055, .018, 0, .014, .060)))          # how far out its side lies there
    # ── the sides, cut out round the wheels
    for z in (-1, 1):
        def skin(X, Y, c=PLAIN, slot=BODY, shine=GLOSS, up=0.): s.net([[(x, y, z * (zz(x, y) + up)) for x, y in zip(X, row)] for row in Y], c, slot, shine, closed=False, out=[(0, np.mean(row), 0) for row in Y])
        for hub in (xf, xr):
            a = np.linspace(0, np.pi, NA + 1); X = hub + R * np.cos(a); E = r + R * np.sin(a); skin(X, [E, [yk] * len(X), [yk + .05] * len(X), [top(x) for x in X]] if fine else [E, [yk] * len(X), [top(x) for x in X]])
            # inside its arch it is dark
            Xa, Ya = np.r_[X[0], X, X[-1]], np.r_[.17, E, .17]; s.net([[(x, y, z * (zz(x, y) if j else w - .27)) for x, y in zip(Xa, Ya)] for j in (0, 1)], '#0a0a0b', closed=False, out=[(hub, 9, z * w)] * 2); s.quad([(hub - R, .15, z * (w - .27)), (hub + R, .15, z * (w - .27)), (hub + R, r + R, z * (w - .27)), (hub - R, r + R, z * (w - .27))], [0, 0, z], '#0a0a0b')
        X = np.linspace(xf - R, xr + R, 5 if fine else 3); rows = [.27, .46, yk, yk + .05, None] if fine else [.27, .46, yk, None] if band else [.27, yk, None]; Y = [[top(x) if y is None else y for x in X] for y in rows]
        tone = ['#cdcdcd', '#f2f2f2', '#d6d6d6', '#ffffff', '#ffffff'] if fine else PLAIN                                  # (a little darker under the crease)
        if band: skin(X, Y[:2]); skin(X, Y[1:3], band, OWN); skin(X, Y[2:])
        else: skin(X, Y, tone)
        skin(X[[0, -1]], [[.17] * 2, [.27] * 2], '#17181a', OWN, SATIN, -.012)
        if fine:                                                     # the doors' joints, their handles, the mirrors
            for x0, xm, x1 in ((xf - R - .09, xf - R - .07, c0 - .12), (posts[0][0],) * 3, (xr + R + .03, xr + R - .03, posts[1][0] - .05)):
                P = [(x0, .28), (xm, yk), (x1, top(x1) - .004)]; s.net([[(x - .0055, y, z * (zz(x, y) + .004)), (x + .0055, y, z * (zz(x, y) + .004))] for x, y in P], '#08090a', closed=False, out=[(0, y, 0) for _, y in P])
            for x in (posts[0][0] + .15, posts[1][0] + .16): y = yk + .10; e = zz(x, y); s.quad([(x - .09, y - .013, z * (e + .022)), (x + .09, y - .013, z * (e + .022)), (x + .09, y + .013, z * (e + .022)), (x - .09, y + .013, z * (e + .022))], [0, 0, z], PLAIN, BODY, GLOSS); s.quad([(x - .09, y + .013, z * (e - .01)), (x + .09, y + .013, z * (e - .01)), (x + .09, y + .013, z * (e + .022)), (x - .09, y + .013, z * (e + .022))], [0, 1, 0], PLAIN, BODY, GLOSS)
            x, y = c0 - .20, top(c0 - .20) + .015; M = [[(x + e * a - .03 * j, y + (h0 if b < 0 else h1), z * Z) for a, b in ((1, -1), (1, 1), (-.4, 1), (-.4, -1))] for j, (e, h0, h1, Z) in enumerate(((.045, .0, .05, w - .05), (.075, -.005, .115, w + .06), (.05, .005, .105, w + .17)))]; s.net(M, PLAIN, BODY, GLOSS)
            s.quad(M[2], [0, 0, z], PLAIN, BODY, GLOSS); s.quad([(M[1][3][0] - .004, y + .005, z * (w + .055)), (M[2][3][0] - .004, y + .012, z * (w + .16)), (M[2][2][0] - .004, y + .098, z * (w + .16)), (M[1][2][0] - .004, y + .105, z * (w + .055))], [-1, 0, 0], '#66727a', shine=GLASS)
    # ── its two ends: a path round the corners from one side to the other
    def plan(sg, xa):
        D = l - abs(xa); half = [(0, 1.), (.50, .965), (.82, .84), (.96, .58), (1., 0)] if fine else [(0, 1.), (.72, .90), (1., 0)]; e = w * slim(xa) - .012
        P = [(sg * (abs(xa) + D * a), e * b) for a, b in half]; return P + [(x, -z) for x, z in P[-2::-1]]
    F, B = plan(1, xs), plan(-1, xe); n = len(F); mid = n // 2; yt = [top(xe), yd + .008, yd, yd, yd] if fine else [top(xe), yd, yd]; yt = yt + yt[-2::-1]                    # (yt: the rear edge's heights)
    def at_(P, sg, k, y, i):
        """the point k of such a path at the height y, i further in; at its ends it is the side's own edge"""
        x, z = P[k]; e = k in (0, n - 1); return (x, y, np.sign(z) * zz(x, y)) if e else (x - sg * i * min(1, 2.2 * (1 - abs(z) / w) + .25), y, z * (1 - .5 * i / w))
    def round_(P, sg, rows, c, slot=BODY, shine=GLOSS, k0=0, k1=None):
        """a band along such a path: rows of (height, how far in); heights may be a list, one a point"""
        k1 = n - 1 if k1 is None else k1; G = []
        for y, i in rows: G.append([at_(P, sg, k, y[k] if isinstance(y, list) else y, i) for k in range(k0, k1 + 1)])
        s.net(G, c, slot, shine, closed=False, out=[(sg * (l - 1.2), g[0][1], 0) for g in G]); return G
    for P, sg in ((F, 1), (B, -1)):
        round_(P, sg, [(.17, .07), (.27, .015)], '#17181a', OWN, SATIN); round_(P, sg, [(.27, .010), (.46, -.012), (.525, .006)] if fine else [(.27, .01), (.52, .0)], PLAIN); round_(P, sg, [(.515, .020), (.545, .024)], '#0b0c0d', OWN, MATT)
    def piece(G, sg, a0, a1, b0, b1, c, shine, slot=OWN, off=.005):
        """a piece of one field of a band: from a0 to a1 along it, from b0 to b1 of its height"""
        G = np.array(G); at = lambda a, b: (G[0][0] * (1 - a) + G[0][1] * a) * (1 - b) + (G[1][0] * (1 - a) + G[1][1] * a) * b; Q = np.array([at(a0, b0), at(a1, b0), at(a1, b1), at(a0, b1)]); m = nrm(np.cross(Q[1] - Q[0], Q[3] - Q[0])[None])[0]; m = m if m @ [sg, 0, np.sign(Q[:, 2].mean()) * .3] > 0 else -m; s.quad(Q + m * off, m, c, slot, shine)
    # the front: lamps, grille, plate
    edge = [top(xs), yh + .045, yh + .015, yh, yh] if fine else [top(xs), yh + .03, yh]; edge = edge + edge[-2::-1]; ins = lambda P: [(P, 0)]
    lamp = '#dfe5e8'; Y0 = [(.535, .012), (edge, .055)]
    part = lambda G, k: [[row[k], row[k + 1]] for row in G]
    if not fine:
        G = round_(F, 1, [Y0[0], ([yk if j in (0, n - 1) else .535 + .6 * (edge[j] - .535) for j in range(n)], .0378), Y0[1]], PLAIN); G = [G[0], G[2]]
        for k in range(n - 1): m_ = k > mid - 1; a = lambda a0, a1: (1 - a1, 1 - a0) if m_ else (a0, a1); (piece(part(G, k), 1, *a(.62, 1), .12, .88, lamp, HEAD) if k in (0, n - 2) else (piece(part(G, k), 1, *a(0, .30), .12, .88, lamp, HEAD), piece(part(G, k), 1, *a(.42, 1), .10, .80, '#131416', SATIN)))
    for k in range(n - 1 if fine else 0):
        o = min(k, n - 2 - k); c = (PLAIN, BODY, GLOSS)
        c = [(PLAIN, BODY, GLOSS), (['#59636a', '#8f9aa1'], OWN, GLOSS), (['#59636a', '#8f9aa1'], OWN, GLOSS), ('#131416', OWN, SATIN)][o]
        G = round_(F, 1, [Y0[0], ([yk if j in (0, n - 1) else .535 + .6 * (edge[j] - .535) for j in range(n)], .0378), Y0[1]] if fine and o == 0 else Y0, *c, k0=k, k1=k + 1)
        if fine and o == 2: e = (.30, .78) if k == 2 else (.22, .70); piece(G, 1, *e, .20, .80, '#f4f6f6', HEAD)                            # (the lamp proper, and at its outer end the blinker)
        if fine and o == 1: e = (.12, .42) if k == 1 else (.58, .88); piece(G, 1, *e, .16, .78, '#c8823c', SATIN)
    if fine:
        for y in (.60, .655): s.quad([(l - .025, y, -w * .50), (l - .025, y, w * .50), (l - .032, y + .018, w * .50), (l - .032, y + .018, -w * .50)], [1, .2, 0], '#aeb2b6', shine=CHROME)
        s.quad([(l + .008, .30, -w * .52), (l + .008, .30, w * .52), (l + .014, .385, w * .46), (l + .014, .385, -w * .46)], [1, 0, 0], '#0c0d0e', shine=SATIN)
    s.quad([(l + .020, .40, -.235), (l + .020, .40, .235), (l + .020, .51, .235), (l + .020, .51, -.235)], [1, 0, 0], '#e4e4de')
    # the hood, the dark gap before the windscreen
    f = [at_(F, 1, k, edge[k], .055) for k in range(n)]; T = [F[k][1] / F[0][1] for k in range(n)]; foot = lambda c, y, wd, b: [(c + b * (1 - t * t), y + .02 * (1 - t * t), t * wd) for t in T]
    C = foot(c0 + .05, yc, zz(c0, yc), .17); rows = []
    for u in ((0, .10, .5, 1) if fine else (0, .3, 1)): rows.append([tuple(np.array(a) * (1 - u) + np.array(b) * u + [0, .045 * np.sin(np.pi * min(1, u * .9 + .1)) * (1 - t * t) + (.02 if 0 < u < .2 else 0) * (1 - t ** 4), 0]) for a, b, t in zip(f, C, T)])
    s.net(rows, PLAIN, BODY, GLOSS, closed=False, out=[(p[mid][0], 0, 0) for p in rows])
    # ── the cabin: windscreen, rear window, roof; between them on each side windows and posts, all of one skin
    zr = w * .715; yr = H - .085; tq = [-1, -.6, 0, .6, 1] if fine else [-1, 0, 1]; GL = ['#0b0f12', '#1b262d', '#4a5c68'] if fine else ['#0b0f12', '#3a4a55']; V = (0, .5, 1) if fine else (0, 1)
    pane = lambda xa, ya, za, ba, xb, yb_, zb, bb: [[((xa + ba * (1 - t * t)) * (1 - v) + (xb + bb * (1 - t * t)) * v, (ya * (1 - v) + yb_ * v) + .015 * np.sin(np.pi * v), t * (za * (1 - v) + zb * v)) for t in tq] for v in V]
    G = pane(c0, yc + .012, w * .86, .15, r0, yr + .03, zr * .93, .07); s.net(G, GL, shine=GLASS, closed=False, out=[(g[0][0] - 1, 0, 0) for g in G]); wA = [g[0] for g in G], [g[-1] for g in G]
    s.net([C, [(p[0][0], p[0][1], p[0][2]) for p in [((c0 + .15 * (1 - t * t), yc + .012, t * w * .86),) for t in T]]], '#101113', shine=SATIN, closed=False, out=[(0, 0, 0)] * 2)
    boot = kind == 'sedan'; yg = yb + (.012 if boot else .05); xg = c1 + (0 if boot else .02); G = pane(xg, yg, w * .82, -.13 if boot else -.05, r1, yr + .03, zr * .93, -.05); s.net(G, GL, shine=GLASS, closed=False, out=[(g[0][0] + 1, 0, 0) for g in G]); wB = [g[0] for g in G], [g[-1] for g in G]
    for j, z in enumerate((-1, 1)):
        line = lambda xb_, xt: [(xb_ * (1 - v) + xt * v, top(xb_) * (1 - v) + yr * v, z * ((zz(xb_, top(xb_)) - .006) * (1 - v) + zr * v + .022 * np.sin(np.pi * v))) for v in V]
        A = [line(c0 - .15, r0 - .09)]; [A.extend((line(a + .035, b + .03), line(a - .035, b - .03))) for a, b in posts]; last = A[-1]
        for i in range(len(A) - 1): glass = i % 2 == 0; s.net([[A[i][v], A[i + 1][v]] for v in range(len(V))], GL if glass else '#111214', shine=GLASS if glass else SATIN, closed=False, out=[(0, g[1], 0) for g in A[i]])
        ends = lambda row: row[0] if row[0][2] * z > 0 else row[-1]; xt_ = at_(B, -1, 0 if z > 0 else n - 1, yt[0], .05)
        for t3 in ((A[0][0], ends(C), wA[j][0]), (last[0], xt_, wB[j][0])): s.quad([*t3, t3[2]], [0, .5, z], PLAIN, BODY, GLOSS)
        for a, b in ((wA[j], A[0]), (last, wB[j])): s.net([[a[v], b[v]] for v in range(len(V))], PLAIN, BODY, GLOSS, closed=False, out=[(-.3, g[1] - .5, 0) for g in a])
    X = (0, .14, .5, .86, 1) if fine else (0, .5, 1); tr = [-1, -.90, -.45, 0, .45, .90, 1] if fine else [-1, -.90, 0, .90, 1]; roof = []
    for u in X: e = np.sin(np.pi * u) ** .5; roof.append([((r0 - (.09 if abs(t) == 1 else -.02) + .07 * (1 - t * t)) * (1 - u) + (r1 + (.05 if abs(t) == 1 and not boot else .12 if abs(t) == 1 else -.02) - .05 * (1 - t * t)) * u, yr + (0 if abs(t) == 1 else .032 + .053 * (1 - t * t) * e), t * zr if abs(t) == 1 else t * zr * (1.035 if fine else 1)) for t in tr])
    s.net(roof, PLAIN, BODY, GLOSS, closed=False, out=[(p[0][0], 0, 0) for p in roof])
    # ── the rear: deck or tailgate, lamps, plate
    lo_, hi_ = yk, .865 if boot else yd - .02
    rows = [(.535, .012), (lo_, .012), (hi_, .035), (yt, .05)] if fine else [(.535, .012), (yk, .022), (yt, .05)]
    rear = {}
    for j in range(len(rows) - 1):
        for k0, k1, c in ((0, 1, None), (1, 2, 'T'), (2, 3, 'T' if boot else None), (3, n - 4, None), (n - 4, n - 3, 'T' if boot else None), (n - 3, n - 2, 'T'), (n - 2, n - 1, None)) if fine and j == 1 else ((0, n - 1, None),): rear[(j, k0)] = round_(B, -1, rows[j:j + 2], *(('#a3150f', OWN, TAIL) if c else (PLAIN, BODY, GLOSS)), k0=k0, k1=k1)
    for sg in (-1, 1):
        if fine:
            G = rear[(1, (2 if boot else 1) if sg > 0 else (n - 4 if boot else n - 3))]; piece(G, -1, .08, .92, *((.08, .34) if boot else (.10, .30)), '#d07a2a', SATIN); piece(G, -1, .08, .92, *((.42, .60) if boot else (.36, .50)), '#e2e2de', SATIN)
        else:
            G = [rear[(j, 0)][-1 if j else 0] for j in (0, 1)]; f = lambda y: (y - .535) / (yd - .535); k = 1 if sg > 0 else n - 3; e = (0, .42) if boot else (0, .20); piece(part(G, k), -1, *(e if sg > 0 else (1 - e[1], 1 - e[0])), f(lo_), f(hi_), '#a3150f', TAIL); k = 0 if sg > 0 else n - 2
            e = (.80, 1) if boot else (.62, 1); piece(part(G, k), -1, *(e if sg > 0 else (1 - e[1], 1 - e[0])), f(lo_), f(hi_), '#a3150f', TAIL)
    y = .60 if boot else .62; s.quad([(-l - .008, y, .235), (-l - .008, y, -.235), (-l + .002, y + .12, -.235), (-l + .002, y + .12, .235)], [-1, .1, 0], '#e4e4de')
    if fine: s.quad([(-l - .012, y + .145, .30), (-l - .012, y + .145, -.30), (-l - .004, y + .175, -.30), (-l - .004, y + .175, .30)], [-1, .1, 0], '#b4b8bc', shine=CHROME)
    b = [at_(B, -1, k, yt[k], .05) for k in range(n)]; T2 = [B[k][1] / B[0][1] for k in range(n)]; D = [(xg - .13 * (1 - t * t) if boot else xg - .05 * (1 - t * t), yg, t * w * .82) for t in T2]
    s.net([b, [tuple(np.array(p) * .5 + np.array(o) * .5 + [0, .022 * (1 - t * t), 0]) for p, o, t in zip(b, D, T2)], D] if boot and fine else [b, D], PLAIN, BODY, GLOSS, closed=False, out=[(-l + .6, 0, 0)] * (3 if boot and fine else 2))
    s.box(-l + .35, .15, -w * .78, l - .35, .30, w * .78, '#0a0a0b', skip='Yy')
    # ── the wheels, each in its arch
    m = 13 if fine else 9; g = np.arange(m) / m * 2 * np.pi
    for x, t in ((xf, 1), (xr, 2)):
        for z in (-1, 1):
            s.turn = t; z0 = z * (w - .115); ring = lambda e, d: [(x + e * r * np.cos(a), r + e * r * np.sin(a), z0 + z * d) for a in g]; at = lambda e, d: np.array([x + e[0] * r, r + e[1] * r, z0 + z * d])
            s.net([ring(1, -.09), ring(1, .07)], TYRE, out=[(x, r, z0)] * 2); s.net([ring(1, .07), ring(.60, .088)], '#1b1b1d', out=[(x, r, z0 - z)] * 2); I = np.arange(m)
            if fine: s.net([ring(.60, .086), ring(.53, .055)], RIM, shine=SATIN, out=[(x, r, z0 - z)] * 2)
            d = ring(.54 if fine else .60, .05 if fine else .086); s.put(d, [[0, 0, z]] * m, [[0, i, i + 1, min(i + 2, m - 1)] for i in range(1, m - 1, 2)], '#2a2c2f' if fine else '#85888b', shine=SATIN)
            if fine:
                for k in range(5): a = k / 5 * 2 * np.pi; u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]) * .085; s.quad([at(u * .06 - v, .072), at(u * .56 - v * .8, .066), at(u * .56 + v * .8, .066), at(u * .06 + v, .072)], [0, 0, z], RIM, shine=SATIN)
            s.turn = 0
def sign(s, x, y, c='#f2efe4'): s.box(x - .09, y - .01, -.17, x + .09, y + .115, .17, c, shine=LIT, skip='y')
def taxi(s): car(s, 'hatch', '#1d4f9a' if s.q else None); sign(s, .10, CAR['hatch']['H'])
def seven(s): car(s, 'van', '#1c7a4c' if s.q else None); sign(s, .10, CAR['van']['H'])
def bus(s, L=9.6, W=2.48, H=3.05):
    """a city bus: red below, yellow to the windows, white above them"""
    l, w = L / 2, W / 2; q = s.q; RED, YEL, WHI, GLA = '#b8221c', '#e9b52a', '#eceae2', '#12171a'
    for z in (-1, 1):
        for y0, y1, c, sh in ((.36, .82, RED, GLOSS), (.82, 1.32, YEL, GLOSS), (1.32, 2.30, GLA, GLASS), (2.30, 2.86, WHI, GLOSS)): X = np.linspace(-l + .10, l - .10, 9 if q > 1 else 3); n = len(X); s.put([(x, y, z * (w - (.05 if y > 2.5 else 0))) for y in (y0, y1) for x in X], [[0, 0, z]] * (2 * n), [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)], c, shine=sh)
        if q > 0:
            for x in np.linspace(-l + .55, l - .9, 8 if q > 1 else 5): s.quad([(x - .045, 1.32, z * (w + .004)), (x + .045, 1.32, z * (w + .004)), (x + .045, 2.30, z * (w + .004)), (x - .045, 2.30, z * (w + .004))], [0, 0, z], WHI, shine=GLOSS)
        if z > 0 and q > 0:
            for x in (l - 1.35, -.3): s.quad([(x - .48, .44, w + .006), (x + .48, .44, w + .006), (x + .48, 2.26, w + .006), (x - .48, 2.26, w + .006)], [0, 0, 1], '#1b2124', shine=GLASS); s.quad([(x - .025, .44, w + .010), (x + .025, .44, w + .010), (x + .025, 2.26, w + .010), (x - .025, 2.26, w + .010)], [0, 0, 1], YEL)
    for sg in (-1, 1):
        for y0, y1, c, sh in ((.36, .95, RED if sg > 0 else YEL, GLOSS), (.95, 1.18, YEL if sg > 0 else RED, GLOSS), (1.18, 2.36, GLA, GLASS), (2.36, 2.88, '#1c1d20' if sg > 0 else WHI, SATIN)): s.put([(sg * (l - (.05 if y < 2 else .14) + .06 * (abs(t) < .5)), y, t * w) for y in (y0, y1) for t in (-1, -.4, .4, 1)], [[sg, 0, .5 * t] for y in (0, 1) for t in (-1, -.4, .4, 1)], [[i, i + 1, i + 5, i + 4] for i in range(3)], c, shine=sh)
        for z in (-1, 1): s.box(sg * (l - .02) - .03, .62, z * (w - .40) - .16, sg * (l - .02) + .06, .84, z * (w - .40) + .16, '#e6e9e8' if sg > 0 else '#a01a14', shine=HEAD if sg > 0 else TAIL)
    s.quad([(l - .04, 2.46, -.75), (l - .04, 2.46, .75), (l - .07, 2.78, .75), (l - .07, 2.78, -.75)], [1, 0, 0], '#e8a83a', shine=LIT); s.net([[(x, y, z) for x, z in ((l - a, -w + a), (l - a, w - a), (-l + a, w - a), (-l + a, -w + a))] for a, y in ((.06, 2.86), (.35, H - .06), (.9, H))], WHI, shine=GLOSS, out=[(0, 0, 0)] * 3); s.quad([(-l + .9, H, -w + .9), (l - .9, H, -w + .9), (l - .9, H, w - .9), (-l + .9, H, w - .9)], [0, 1, 0], WHI)
    if q > 0: s.box(-1.6, H, -.7, .8, H + .16, .7, '#d6d4cc', skip='y')
    s.box(-l + .3, .25, -w + .12, l - .3, .40, w - .12, '#0c0d0e', skip='Y')
    for x, t in ((2.75, 1), (-1.95, 2)):
        for z in (-1, 1): s.wheel(x, .46, .46, .28, t, z * (w - .16), rim='#8f9194')
# ── who there is ── sort: 0 motorbike 1 bicycle 2 car 3 bus 4 a motorbike that stands; how often, in the morning, at six, at nine; axle: where its wheels' hubs are (x of the front, x of the rear, y)
R = {}; LAMPS = {k: [CAR[c]['L'] / 2 - .05, (CAR[c]['y'][0] + .54) / 2, CAR[c]['W'] / 2 * .70, CAR[c]['L'] / 2 - (.20 if c == 'van' else .07), .80 if c == 'sedan' else CAR[c]['y'][3] - .10, CAR[c]['W'] / 2 * (.78 if c == 'sedan' else .90)] for k, c in dict(sedan='sedan', hatch='hatch', van='van', taxi='hatch', taxi7='van').items()}; LAMPS['bus'] = [4.86, .73, .84, 4.86, .73, .84]    # (where their lamps are, for the glow at night: ahead, up, aside; the rear ones: behind, up, aside)
def look(name, sort, w, axle, paint=None):                          # (paint: the name the page paints it by, where that is another)
    def reg(f): R[name] = (sort, w, axle, f, paint or name); return f
    return reg
U, S_, G_, Y = (.62, -.62, .285), (.64, -.60, .235), (.64, -.60, .275), (.53, -.53, .33)
look('man', 0, (16, 18, 20), U)(lambda s: (underbone(s), rider(s)))
look('jeans', 0, (10, 12, 16), U)(lambda s: (underbone(s, chrome=True, basket=True), rider(s, sleeves=True, mask='#3c4248', slim=1.03), bag(s, -.53, 1.12, 0, (.10, .20, .15), '#2c3138')))
look('two', 0, (14, 16, 18), U)(lambda s: (underbone(s), rider(s, x=-.17, sleeves=True), rider(s, x=-.58, seat=.87, slotS=SHIRT2, slotL=LEGS2, slotH=HAT2, reach=(-.33, 1.02, .16), slim=.88, behind=True, mask='#e2c2cc', long_=True)))
look('parcel', 0, (6, 5, 2), U)(lambda s: (underbone(s), parcel(s), rider(s, sleeves=True, mask='#8a9a88')))
look('sun', 0, (20, 12, 0), S_)(lambda s: (scooter(s), rider(s, x=-.27, seat=.84, floor=True, jacket=True, slim=.92, mask='#e8ddd0', skirt=True)))
look('office', 0, (14, 14, 16), S_)(lambda s: (scooter(s), rider(s, x=-.27, seat=.84, floor=True, mask='#2c3238'), bag(s, -.40, .98, .20, (.16, .12, .05), '#241f1c')))
look('girl', 0, (10, 14, 20), S_)(lambda s: (scooter(s), rider(s, x=-.27, seat=.84, floor=True, slim=.86, mask='#cfe0ea', long_=True, glasses=False)))
look('pair', 0, (8, 10, 14), G_)(lambda s: (scooter(s, big=True), rider(s, x=-.16, seat=.85, floor=True), rider(s, x=-.56, seat=.88, slotS=SHIRT2, slotL=LEGS2, slotH=HAT2, reach=(-.30, 1.03, .17), slim=.86, behind=True, long_=True, glasses=False)))
look('shop', 0, (6, 9, 4), S_)(lambda s: (scooter(s), rider(s, x=-.27, seat=.84, floor=True, sleeves=True, slim=.9, mask='#d9b8c4'), bag(s, .24, .52, .0, (.10, .15, .13), '#c9d6c0'), bag(s, .30, .60, -.16, (.05, .13, .09), '#d8472e')))
look('old', 0, (5, 5, 3), U)(lambda s: (underbone(s, chrome=True), rider(s, sleeves=True, lean=.03, glasses=False)))
look('hat', 1, (5, 4, 1), Y)(lambda s: (cycle(s, False), baskets(s), rider(s, x=-.25, seat=.92, reach=(.17, .99, .27), sleeves=True, slim=.88, hat=True, mask='#e6d8c4', pedal=True, glasses=False)))
look('pupil', 1, (5, 6, 3), Y)(lambda s: (cycle(s), rider(s, x=-.25, seat=.92, reach=(.17, .99, .27), slim=.84, pedal=True, glasses=False, bare=True)))
hubs = lambda k: (*CAR[k]['ax'], CAR[k]['r'])
look('sedan', 2, (4, 4, 4), hubs('sedan'))(lambda s: car(s, 'sedan'))
look('hatch', 2, (2, 2, 2), hubs('hatch'))(lambda s: car(s, 'hatch'))
look('van', 2, (2, 2, 2), hubs('van'))(lambda s: car(s, 'van'))
look('taxi', 2, (3, 3, 4), hubs('hatch'))(taxi)
look('taxi7', 2, (3, 3, 4), hubs('van'), 'taxi')(seven)
look('bus', 3, (1, 1, 1), (2.75, -1.95, .46))(bus)
look('p_wave', 4, (5, 5, 5), U)(lambda s: underbone(s, True))
look('p_dream', 4, (2, 2, 2), U)(lambda s: underbone(s, True, True, True))
look('p_scooter', 4, (5, 5, 5), S_)(lambda s: scooter(s, True))
look('p_big', 4, (2, 2, 2), G_)(lambda s: scooter(s, True, True))
def shade(P, N, T):
    """how open each corner lies to the sky over the ground (0…1)"""
    k = Kit(lm=0, seed=3, small=.1); k.add(P, N, np.zeros((len(P), 2)), T, 'mt'); k.quad((-60, -60, -60), (-59, -60, -60), (-59, -59, -60), (-60, -59, -60), 'paint', lm=8); m = k.done(); pl = Place(m, M, TEX, 256, 64, .02, None); g = Kit(lm=6); g.quad((-60, 0, 60), (60, 0, 60), (60, 0, -60), (-60, 0, -60), 'pave#8a8a84', lm=6); pl.scene(None, SKY, [], (), 0, others=[g.done()]); _, V = pl.light(4, 40, 3); return np.clip(V[:len(P)] @ [.3, .59, .11] / REF, 0, 1)
def main():
    t0 = time.time(); V, A, F, info = [], [], [], []; nv = nf = 0
    for name, (sort, w, axle, f, paint) in R.items():
        at = []
        for q in (2, 1, 0):
            s = Shape(q); f(s); P, N, Q, a = (np.concatenate(x) for x in (s.P, s.N, s.F, s.A)); wrong = (np.cross(P[Q[:, 2]] - P[Q[:, 0]], P[Q[:, 3]] - P[Q[:, 1]]) * N[Q].mean(1)).sum(1) < 0; Q[wrong] = Q[wrong][:, ::-1]; T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]); v = shade(P, N, T)   # (every quad's front is where its corners look)
            pad = -len(Q) % 16; Q = np.concatenate([Q, np.repeat(Q[-1:, :1], 4, 1).repeat(pad, 0)]) if pad else Q; code = a[:, 3].astype(int) | a[:, 4].astype(int) << 4 | a[:, 5].astype(int) << 8; V.append(np.concatenate([np.round(P * 1000), code[:, None]], 1).astype(np.int16)); A.append(np.concatenate([np.round(N * 127) + 128, np.round(np.sqrt(v) * 255)[:, None], np.round(a[:, :3] * 255), np.zeros((len(P), 1))], 1).clip(0, 255).astype(np.uint8)); F.append(Q + nv); at.append([nf // 16, len(Q) // 16]); nv += len(P); nf += len(Q)
        info.append(dict(**({'lamp': LAMPS[name]} if name in LAMPS else {}), n=paint, s=sort, w=list(w), axle=list(axle), at=at)); print(name, 'triangles', [32 * c for _, c in at], round(time.time() - t0), 's', flush=True)
    V, A, F = np.concatenate(V), np.concatenate(A), np.concatenate(F).astype(np.uint16); assert nv < 65536; b = bytearray(); at = {}
    for k, x in (('pos', V.T), ('att', A.T), ('quad', F.T)): b.extend(b'\0' * (-len(b) % 4)); at[k] = [len(b), int(x.size)]; b.extend(np.ascontiguousarray(x).tobytes())
    j = json.dumps(dict(at=at), separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 4); open(OUT + 'traffic.bin', 'wb').write(gzip.compress(b'HNK1' + struct.pack('<I', len(j)) + j + bytes(b), 9, mtime=0)); json.dump(dict(corners=nv, quads=nf, looks=info), open(OUT + 'traffic.json', 'w'), separators=(',', ':')); print({f: os.path.getsize(OUT + f) for f in ('traffic.json', 'traffic.bin')}, nv, 'corners', nf, 'quads', round(time.time() - t0), 's')
if __name__ == '__main__': main()
