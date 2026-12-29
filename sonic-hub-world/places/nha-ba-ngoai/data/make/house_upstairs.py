"""The two floors above. Up the stair, on the first of them: to the left the grandmother's room, over the dining room; to the right the long bedroom, over the long room, down to a barred door and a balcony over the yard.
On the top floor: to the left the garden (house_terrace.py), to the right one small bedroom. That is how he tells it; the pictures fit it:
  the grandmother's room   two of the wall with the door, two through that door across the head of the stair to the door opposite (2003), four of its west wall (15/2/2018). Solved against its tiles (40 cm a ring) and the
                           television: 3.36 m wide and about 5 m long; from its door to the one opposite 3.4 m, a palm more or less
  the long bedroom         one from the floor of it (2003), two down its length (3/1/2016), solved against the room's width and the mats; it is drawn in the numbers of a room 3.36 m wide and made smaller as a whole (house_make.py: in_long),
                           since the joints of the floor below say 3.01
  the small bedroom        none: what is in it is guessed
x east, y up, z away from the street; own axes of what stands by a wall as in house.py (north, east, south, west). B: the measures of the frame a room is drawn in."""
from house_things import *
W, T = 1.68, .2
M.update(foammat=dict(map='foammat', color='#e8e0bc', tile=[.716, .716], rough=.36), redcloth=dict(map='redcloth', color='#ffffff', tile=[.95, .95], rough=.95), nemvang=dict(map='nemvang', color='#d6d6d0', tile=[.70, .70], rough=.50), nemdo=dict(map='nemdo', color='#ffffff', tile=[.86, .86], rough=.9), flowerheap=dict(map='flowerheap', color='#ffffff', tile=[.62, .62], rough=.95), rugdark=dict(pic('rugdark', .97), two=True), reedmat=dict(pic('reedmat', .85), two=True), rosettes=dict(map='rosettes', color='#ffffff', tile=[.42, .42], rough=.95, two=True),
 kinhhoa=dict(map='kinhhoa', color='#ffffff', tile=[.32, .32], rough=.30, two=True, thin=.62), toon=dict(map='toon', color='#000000', emap='toon', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.12), blackiron=dict(color='#1b1c1e', rough=.5, metal=.2), walnut=dict(map='pine', color='#77758f', tile=[1.2, .6], rough=.34), panelw=dict(map='sofa', color='#a5e2f6', tile=[1.2, .6], rough=.30), birchlight=dict(map='pine', color='#d2d2c8', tile=[1.2, .6], rough=.38), tweed=dict(map='tweed', color='#ffffff', tile=[.13, .13], rough=.98), porcelain=dict(color='#e9ece9', rough=.10))
def upstairs(k, p):
    D = D_()
    with D.in_long(k): long_bedroom(k, p, D.LONG)
    with D.in_grans(k): grandmothers(k, p, D.GRANS)
    heads(k, p, D)
    with D.in_small(k): little_bedroom(k, p, D.SMALL)
def D_(): import house_make as D; return D
def jambs(k, c0, c1, h, mat): a0, a1, y0, y1 = h; face(k, 'E', a0, c0, c1, mat, y0=y0, y1=y1, lm=30); face(k, 'W', a1, c0, c1, mat, y0=y0, y1=y1, lm=30); ceil(k, (a0, c0, a1, c1), mat, y1, lm=30)
def gridleaf(k, w, h, lever=1, m='doorw'):
    """a door of the upper floor: a fielded panel below, above it glass under a bow, before the glass a net of cream bars"""
    leaf_(k, w, h, m, scroll=None, g=(1.00, h - .12), lever=lever); c = 'mt#e8dcb4'; s = .078; g0, g1 = 1.00, h - .12
    [k.box(x - .005, g0, -.022, x + .005, g1 - .02, -.014, c, lm=0) for x in np.linspace(s + .085, w - s - .085, 5)]; [k.box(s, y - .005, -.026, w - s, y + .005, -.018, c, lm=0) for y in np.linspace(g0 + .10, g1 - .22, 5)]
def doorway(k, c0, c1, h, y, wall, leaf=None, m='doorw'):
    """an opening from c0 to c1 in z: its three sides, a lining and boards of dark wood; leaf: (z of the hinge, which side: 0 the west, turn)"""
    jambs(k, c0, c1, h, wall)
    with k.at(0, y, 0): casing(k, 'x', c0, c1, (h[0], h[1], 0, h[3] - y), m, w=.10)
    if leaf:
        z, a = leaf
        with k.at(h[0] + .038, y + .008, z, ry=a): gridleaf(k, h[1] - h[0] - .076, h[3] - y - .045)
# ── the long bedroom ──
def long_bedroom(k, p, B):
    late = p >= 'e'; y, UH, L = B.UP, B.UH, B.L; x0, x1 = -W, W; wall = 'pt#eee6cc' if late else 'pt#ebe3cc'; DB, WB, DL = B.DB, B.WB, B.DL; at = k.at
    floor(k, (x0, 0, x1, L), 'figg', y); ceil(k, (x0, 0, x1, L), 'pt#efece2', UH); face(k, 'S', 0, x0, x1, wall, [DB, WB], y0=y, y1=UH); face(k, 'N', L, x0, x1, wall, [DL], y0=y, y1=UH); face(k, 'E', x0, 0, L, wall, y0=y, y1=UH); face(k, 'W', x1, 0, L, wall, y0=y, y1=UH)
    doorway(k, L, B.HALL[1], DL, y, wall, (L - .03, 97))
    # the end wall: the door to the balcony in its frame of dark wood over a white sill, an iron gate inside it; a window beside it, its iron toward the room
    jambs(k, -T, 0, DB, wall); k.box(DB[0], y, -T, DB[1], DB[2], .012, 'pt#ece9e0', lm=30)
    with at(0, DB[2], 0): casing(k, 'x', -T, 0, (DB[0], DB[1], 0, DB[3] - DB[2]), 'doorw', w=.11)
    with at(DB[0] + .05, DB[2] + .02, -.075): gate(k, DB[1] - DB[0] - .10, DB[3] - DB[2] - .09, late)
    with at(DB[0] + .045, DB[2] + .010, -T - .03, ry=94): gridleaf(k, .88, DB[3] - DB[2] - .06)                                                      # (the wooden leaf stands open outside, along the balcony)
    jambs(k, -T, 0, WB, 'pt#f3f1ea'); k.box(WB[0] - .02, WB[2] - .035, -T, WB[1] + .02, WB[2], .022, 'pt#f3f1ea', r=.004, lm=30); shutwindow(k, WB, -.15, y + 2.06)
    with at(-.175, y + 1.48, 0): fuseboard(k, UH - y - 1.48)
    k.tube([(1.40, UH, .012), (1.40, y + 1.12, .012), (1.40, y + 1.06, .020)], .0035, 'pl#4a4438', n=5); k.box(1.386, y + .99, .008, 1.414, y + 1.06, .034, 'pl#8a7a5a', r=.008, lm=0)
    for z in (2.55, 6.30):
        with west(k, x0, z, y + 2.45): tubelamp(k, 1.23, on='tubeu')
    (bedroom2016 if late else bedroom2003)(k, p, y, L)
def gate(k, w, h, bars):
    """black iron: a frame with a rail across it and a lock; since some year between 2003 and 2016 upright bars from top to bottom"""
    m = 'blackiron'; t = .030; b = lambda *q: k.box(*q, m, r=.002, lm=0); b(0, 0, -.015, t, h, .015); b(w - t - .010, 0, -.015, w, h, .015); b(t, 0, -.012, w - t, t, .012); b(t, h - t, -.012, w - t, h, .012); b(t, 1.225, -.012, w - t, 1.255, .012); b(w - .17, 1.200, -.020, w - .03, 1.262, .020); k.solid((0, 0, -.05), (w, h, .05))
    if bars: [k.box(x - .0055, .01, -.0055, x + .0055, h - .01, .0055, m, lm=0) for x in np.linspace(t, w - t - .01, 16)[1:-1]]
def shutwindow(k, wn, z, rail, m='doorw', iron=True):
    """two leaves of figured glass shut in dark wood, lights above a rail; cream iron on the side of the room"""
    a, b_, y0, y1 = wn; b = lambda *q, **o: k.box(*q, m, r=.004, lm=0, **o); mid = (a + b_) / 2; t = .045; d = .022
    for x, w in ((a, t), (b_ - t, t), (mid - .055, .11)): b(x, y0, z - d, x + w, y1, z + d, grain='y')
    for y, h in ((y0, .055), (rail, .060), (y1 - t, t)): b(a, y, z - d, b_, y + h, z + d, grain='x')
    for u, v in ((a + t, mid - .055), (mid + .055, b_ - t)):
        for p, q in ((y0 + .055, rail), (rail + .060, y1 - t)): k.quad((u, p, z), (v, p, z), (v, q, z), (u, q, z), 'kinhhoa', lm=26)
    if iron: pq(k, a, y0 + .01, b_, y0 + .01 + (b_ - a) * .92, -.045, 'grille', lm=0); [k.box(x - .006, y0 + (b_ - a) * .92, -.050, x + .006, y1, -.040, 'mt#ece8dc', lm=0) for x in np.linspace(a, b_, 8)[1:-1]]
def openwindow(k, wn, rail, out, m='doorw'):
    """the same window with its leaves swung out against the wall"""
    a, b_, y0, y1 = wn; t = .045; d = .020; w = (b_ - a) / 2 - .01; z = -.15; b = lambda *q, **o: k.box(*q, m, r=.004, lm=0, **o)
    for x in (a, b_ - t): b(x, y0, z - .024, x + t, y1, z + .024, grain='y')
    for y in (y0, y1 - t): b(a, y, z - .024, b_, y + t, z + .024, grain='x')
    for s, x in ((1, a), (-1, b_)):
        with k.at(x, 0, out - .024, ry=s * 112):
            q = lambda u, y, v, y_, g: b(*((u, y, -d, v, y_, d) if s > 0 else (-v, y, -d, -u, y_, d)), grain=g); [q(u, y0 + .01, u + t, y1 - .01, 'y') for u in (0, w - t)]; [q(0, y, w, y + t, 'x') for y in (y0 + .01, rail, y1 - .01 - t)]
            for p, r in ((y0 + .01 + t, rail), (rail + t, y1 - .01 - t)): u, v = (t, w - t) if s > 0 else (t - w, -t); k.quad((u, p, 0), (v, p, 0), (v, r, 0), (u, r, 0), 'kinhhoa', lm=0)
    pq(k, a, y0 + .01, b_, y0 + .01 + (b_ - a) * .92, -.045, 'grille', lm=0); [k.box(x - .006, y0 + (b_ - a) * .92, -.050, x + .006, y1, -.040, 'mt#ece8dc', lm=0) for x in np.linspace(a, b_, 8)[1:-1]]
def fuseboard(k, up):
    """an old board with two porcelain fuses, a socket and a round switch, its wires going up under clips and one that hangs"""
    k.box(-.105, 0, 0, .105, .37, .018, 'honey#b8ad98', r=.003, grain='y'); [(k.box(-.085, y, .018, -.030, y + .070, .050, 'gl#d8b86a', r=.006, lm=0), k.box(-.080, y + .026, .050, -.035, y + .044, .060, 'gl#e6cf94', r=.003, lm=0)) for y in (.05, .20)]; k.box(-.005, .215, .018, .080, .320, .042, 'pl#e9e7dd', r=.006, lm=0); [k.cyl((.022 + i * .030, .285, .042), (.022 + i * .030, .285, .0425), .0045, 'black', n=8) for i in (0, 1)]; k.cyl((.040, .245, .042), (.040, .245, .056), .020, 'pl#d9d5c6', n=18); k.cyl((.045, .10, .018), (.045, .10, .040), .024, 'pl#4a4038', n=16)
    for x in (-.052, -.040): k.tube([(x, .27, .024), (x, .36, .022), (x, up, .008)], .0035, 'pl#c9bfa4', n=5)
    [k.box(-.060, y, 0, -.032, y + .012, .014, 'steelm', lm=0) for y in (.55, .85, 1.15) if y < up]; k.tube([tuple(q) for q in cr([(.045, .08, .02), (.075, -.10, .012), (.055, -.34, .010), (.085, -.62, .012)], 5)], .0022, 'black', n=4)
def panelbed(k, w, d, cloth, fall=.05, head=.80, m='panelw'):
    """a bed of flat boards faced with dark veneer: a plain panel at its head, a thin mattress let in, the spread tucked round it"""
    b = lambda *q, **o: k.box(*q, m, **{**dict(r=.006), **o}); b(-w / 2 - .05, 0, -d / 2 - .045, w / 2 + .05, head, -d / 2, grain='x'); [b(s * w / 2 - (.024 if s > 0 else 0), .13, -d / 2, s * w / 2 + (.024 if s < 0 else 0), .39, d / 2, grain='z') for s in (-1, 1)]; b(-w / 2, .13, d / 2 - .024, w / 2, .39, d / 2, grain='x'); k.box(-w / 2 + .10, 0, -d / 2 + .15, w / 2 - .10, .13, d / 2 - .30, 'pl#1c1816', skip='yY', lm=0)
    nu, nv = 23, 27; a = w / 2 - .018; e = d / 2 - .016; s = np.linspace(-1, 1, nu) * (a + fall); t = np.linspace(-d / 2 + .01, e + fall, nv); s, t = np.meshgrid(s, t); x = np.clip(s, -a, a); side = np.abs(s) - np.abs(x); z = np.minimum(t, e); foot = t - z; dn = np.maximum(side, foot)
    y = .455 - dn - .03 * np.exp(-((a - np.abs(x)) / .05)) - .03 * np.exp(-((e - z) / .05)) + (.006 * np.sin(x * 11 + z * 4) + .004 * np.sin(z * 17 - x * 6)) * (dn < 1e-6); k.net(np.stack([x + np.sign(s) * np.minimum(side, .02) * .8, y, z + np.minimum(foot, .02) * .8], 2)[::-1], cloth, lm=34, two=True, uv=np.stack([s + 2, 4 - t], 2)[::-1]); k.solid((-w / 2, 0, -d / 2 - .04), (w / 2, .5, d / 2))
def rumpled(k, w, d, h, mat, seed, nu=17, nv=15, under=None):
    """a blanket thrown down: folds that run together, thick in the middle, its rim on what it lies on"""
    g = rng(seed); u, v = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(-1, 1, nv)); e = np.clip(1 - np.maximum(np.abs(u), np.abs(v)) ** 4, 0, 1) ** .5; a = [g.uniform(0, 6.28) for _ in range(6)]; r = 1 + .10 * np.sin(np.arctan2(v, u) * 3 + a[0]) + .06 * np.sin(np.arctan2(v, u) * 5 + a[1]); y = h * e * (.62 + .24 * np.sin(u * 5.2 + v * 2.1 + a[2]) + .17 * np.sin(v * 7.4 - u * 2.6 + a[3]) + .10 * np.sin(u * 11 + a[4])); k.net(np.stack([u * w / 2 * r, np.maximum(y, .002), v * d / 2 * r], 2)[::-1], mat, lm=30, two=True, uv=np.stack([(u + 1) * w / 2, (1 - v) * d / 2], 2)[::-1])
def edgemattress(k, w, h, t, mat, side):
    """a mattress that stands on its long edge against the wall (its back at z 0), its corners round, a welt along each rim"""
    r = .16; P = []
    for sx, sy, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)): P += [(sx * (w / 2 - r) + r * math.cos(math.radians(a0 + q)), h / 2 + sy * (h / 2 - r) + r * math.sin(math.radians(a0 + q))) for q in np.linspace(0, 90, 6)]
    Q = P + P[:1]
    for z, s in ((t, 1), (0, -1)): k.add([(0, h / 2, z + s * .012)] + [(x, y, z) for x, y in Q], [[0, 0, s]] * (len(Q) + 1), [(0, h / 2)] + Q, [[0, i + 1, i + 2] if s > 0 else [0, i + 2, i + 1] for i in range(len(P))], mat, L=[(0, h / 2)] + Q, lm=34)
    A = np.concatenate([[0], np.cumsum([math.hypot(Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1]) for i in range(len(P))])]); n = np.array([nrm(np.array([x - np.clip(x, -w / 2 + r, w / 2 - r), y - np.clip(y, r, h - r), 0]) + 1e-9) for x, y in Q]); B = [0, .5, 1]
    V = np.array([[(x + nn[0] * .012 * math.sin(math.pi * b), y + nn[1] * .012 * math.sin(math.pi * b), t * b) for (x, y), nn in zip(Q, n)] for b in B]); k.add(V.reshape(-1, 3), np.tile(n, (3, 1)), np.array([[(a_, b * t) for a_ in A] for b in B]).reshape(-1, 2), [q for j in range(2) for i in range(len(P)) for q in ([j * len(Q) + i, j * len(Q) + i + 1, (j + 1) * len(Q) + i + 1], [j * len(Q) + i, (j + 1) * len(Q) + i + 1, (j + 1) * len(Q) + i])], side, lm=20)
    [k.tube([(x, y, z) for x, y in P], .011, side, n=6, closed=True) for z in (.004, t - .004)]; k.solid((-w / 2, 0, 0), (w / 2, h, t + .02))
def oldtv(k, w=.66, h=.54, d=.46, c='me#a9aba6', pict='toon'):
    """a tube set of the early 2000s, grey silver: a flat face, a grille for its voice under it, a deep back"""
    k.box(-w / 2, 0, -.06, w / 2, h, .02, c, r=.016); k.box(-w / 2 + .035, .115, .018, w / 2 - .035, h - .030, .024, 'pl#26282a', r=.004, lm=0); a, b, e, f = -w / 2 + .058, w / 2 - .058, .135, h - .048
    if pict: pq(k, a, e, b, f, .0246, pict, 40)
    else: pq(k, a, e, b, f, .0246, 'tvglass', 30)
    k.box(-w / 2 + .06, .030, .018, w / 2 - .06, .092, .023, 'pl#5f625f', r=.003, lm=0); [k.box(-w / 2 + .07 + i * .014, .036, .023, -w / 2 + .074 + i * .014, .086, .0236, 'pl#2a2c2d', lm=0) for i in range(int((w - .14) / .014))]; k.add(*frustum((-w / 2 + .02, .02, w / 2 - .02, h - .02), (-w * .28, .10, w * .28, h * .72), -.06, -d), 'pl#4a4c4b', lm=20)
def luckycat(k, h=.20, c='3f8fc4'):
    """a fat cat of glazed china in blue trousers, a paw at its cheek"""
    s = h / .20; m = 'porcelain'; k.lathe([(.001, 0), (.052 * s, 0), (.062 * s, .012 * s), (.066 * s, .045 * s), (.058 * s, .085 * s)], 'gl#' + c, 20); k.lathe([(.058 * s, .085 * s), (.050 * s, .105 * s), (.036 * s, .118 * s), (.001, .120 * s)], m, 20); TO.ell(k, (0, .150 * s, .004 * s), (.058 * s, .046 * s, .050 * s), m, 16, 10); [TO.ell(k, (q * .036 * s, .188 * s, 0), (.014 * s, .018 * s, .008 * s), m, 8, 6) for q in (-1, 1)]; TO.ell(k, (.052 * s, .112 * s, .026 * s), (.014 * s, .030 * s, .014 * s), m, 8, 6)
    [TO.ell(k, (q * .020 * s, .156 * s, .050 * s), (.0065 * s, .0045 * s, .004 * s), 'gl#1c1a1a', 7, 5) for q in (-1, 1)]; TO.ell(k, (0, .144 * s, .054 * s), (.004 * s, .003 * s, .003 * s), 'gl#d8707a', 6, 4); [TO.ell(k, (q * .034 * s, .142 * s, .040 * s), (.010 * s, .007 * s, .006 * s), 'gl#eab0ae', 7, 5) for q in (-1, 1)]; k.lathe([(.050 * s, .104 * s), (.054 * s, .110 * s), (.048 * s, .116 * s)], 'gl#c8303a', 18); k.box(-.022 * s, .040 * s, .060 * s, .022 * s, .078 * s, .068 * s, 'gl#e8c84a', r=.004, lm=0)
def plaintable(k, w, d, h, m='darkw', glass=False, body=0):
    """a table of dark veneer; body: how much of its breadth is cupboard below"""
    b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-w / 2, h - .030, 0, w / 2, h, d, grain='x'); b(-w / 2 + .03, h - .11, .03, w / 2 - .03, h - .03, d - .03, grain='x')
    if glass: k.box(-w / 2 + .01, h, .01, w / 2 - .01, h + .006, d - .01, 'gl#c6cfca', r=.001, lm=30)
    if body: b(-w / 2, .04, 0, -w / 2 + body, h - .03, d - .02, grain='y'); [b(-w / 2 + .012 + i * body / 2, .07, d - .022, -w / 2 + (i + 1) * body / 2 - .012, h - .05, d - .006, grain='y') for i in (0, 1)]; [k.ball(-w / 2 + body / 2 + q * .03, h * .55, d + .002, .010, 'chrome', 8, 6) for q in (-1, 1)]
    for x in (([] if body else [-w / 2 + .03]) + [w / 2 - .03]): [k.box(x - .024, 0, z - .024, x + .024, h - .03, z + .024, m, r=.004, grain='y') for z in (.04, d - .04)]
    k.solid((-w / 2, 0, 0), (w / 2, h + .06, d))
def backpack(k):
    """a school bag of black cloth with red panels, slumped against what stands behind it"""
    n = 13
    with k.at(rx=-9): S = [[(x * (.165 + .02 * math.sin(t * 3)) * f, t * .44, z * f * .085 + .09 - .02 * t) for x, z in [(math.copysign(abs(math.cos(a)) ** .5, math.cos(a)), math.copysign(abs(math.sin(a)) ** .5, math.sin(a))) for a in np.linspace(0, 6.283, 21)]] for t, f in ((0, .82), (.06, 1.), (.35, 1.04), (.7, 1.), (.9, .86), (1., .45))]; k.net(np.array(S)[:, ::-1], 'cl#1d1c22', lm=24, two=True); k.box(-.115, .06, .150, .115, .24, .195, 'cl#a8283c', r=.020); k.box(-.075, .28, .150, .075, .34, .178, 'cl#8a2436', r=.012); k.tube([(-.035, .43, .06), (-.03, .485, .05), (.03, .485, .05), (.035, .43, .06)], .007, 'cl#1d1c22', n=6)
    k.solid((-.17, 0, 0), (.17, .44, .20))
def bedroom2016(k, p, y, L):
    """as on the third of January 2016: the children sat on the mats before the television"""
    x0, x1 = -W, W; at = k.at
    k.box(x0 + .015, y + .001, .02, x1 - .015, y + .013, 7.42, 'foammat', skip='yxXz', lm=60)
    with at(.75, y + .012, 1.13): panelbed(k, 1.62, 2.06, 'redcloth')
    with at(1.14, y + .45, .82, ry=8): rumpled(k, .86, 1.10, .33, 'flowerheap', 5)
    with at(1.06, y + .70, .74, ry=24, rx=7): pillow(k, .58, .38, .16, 'cl#eac08c')
    with at(.30, y + .455, .42, ry=30): k.box(-.07, 0, -.035, .07, .035, .035, 'cl#2a2628', r=.012, lm=0)
    # the second bed, lower and narrower, across its foot: pale green, a yellow blanket thrown over the far end and down its side, a grey one by the wall
    with at(1.12, y + .012, 3.20):
        k.box(-.50, .02, -.98, .50, .31, .98, 'brownw', r=.008, grain='z'); k.box(-.505, .31, -.985, .505, .335, .985, 'mt#c8a878', r=.004); k.box(-.50, .335, -.98, .50, .53, .98, 'cl#ccd6bf', r=.035); k.solid((-.5, 0, -.98), (.5, .56, .98))
        s, t = np.meshgrid(np.linspace(-.82, .30, 21), np.concatenate([np.linspace(-1.20, -.99, 5), np.linspace(-.97, .18, 18)])); d_, e_ = np.clip(-.50 - s, 0, None), np.clip(-.98 - t, 0, None); on = (d_ <= 0) & (e_ <= 0); wob = .020 * np.sin(t * 15 + 1) + .012 * np.sin(t * 27)
        X = np.where(d_ > 0, -.512 - .035 * np.minimum(d_ * 6, 1) + wob * np.minimum(d_ * 5, 1), s); Y = .546 - np.maximum(d_, e_) - .35 * np.minimum(d_, e_) + (.018 * (1 + np.sin(s * 13 + t * 5)) + .012 * (1 + np.sin(t * 17 - s * 8))) * on * np.clip((t + .98) / .12, 0, 1) + .02 * np.exp(-((t - .10) / .07) ** 2) * on; Z = np.where(e_ > 0, -.990 - .016 * np.minimum(e_ * 8, 1), t + .035 * np.sin(s * 9) * np.clip((t + .98) / .2, 0, 1))
        k.net(np.stack([X, np.maximum(Y, .10), Z], 2)[::-1], 'cl#c9a94e', lm=30, two=True, uv=np.stack([s + 1, 1 - t], 2)[::-1])
    with at(1.30, y + .540, 2.66, ry=-14): rumpled(k, .54, .68, .17, 'cl#a9adae', 8, 13, 11)
    with at(1.44, y + .535, 3.02, ry=20): rumpled(k, .34, .46, .10, 'cl#d6a86a', 9, 11, 9)
    with at(.98, y + .548, 3.94, ry=68): k.box(-.024, 0, -.085, .024, .022, .085, 'pl#8f9496', r=.006, lm=0); [k.box(-.012 + (i % 3) * .010, .022, -.05 + (i // 3) * .018, -.006 + (i % 3) * .010, .0245, -.042 + (i // 3) * .018, 'pl#e2e4e2', lm=0) for i in range(15)]
    with east(k, x1 - .02, 5.84, y + .012):
        with at(rx=-3.2): edgemattress(k, 1.98, 1.74, .17, 'nemvang', 'cl#5f7fae')
    # along the west wall: a pale desk by the door, the table with the television turned to the room, a desk with a sheet of glass; what lies about it
    with west(k, x0 + .01, 1.02, y + .012): k.box(-.82, .70, 0, .82, .735, .62, 'pt#dcd8cc', r=.004, lm=40); [k.box(s * .79 - .015, 0, .03, s * .79 + .015, .70, .58, 'pt#cfcabd', r=.003) for s in (-1, 1)]; k.box(-.77, .10, .02, .77, .68, .035, 'pt#cfcabd'); k.solid((-.82, 0, 0), (.82, .8, .62))
    with west(k, x0 + .30, .62, y + .748): papers(k, .30, .21, .03, 7, 3);
    with west(k, x0 + .34, 1.24, y + .748): papers(k, .21, .30, .06, 9, 6);
    with west(k, x0 + .16, 1.62, y + .748): bookrow(k, .30, seed=61)
    with west(k, x0 + .01, 3.83, y + .012): plaintable(k, 1.06, 1.06, .64, 'darkw')
    with at(-.80, y + .652, 4.02, ry=59): oldtv(k); luckies(k)
    with west(k, x0 + .01, 5.06, y + .012): plaintable(k, 1.10, .74, .70, 'darkw', True, .50)
    with west(k, x0 + .30, 5.24, y + .718): cloths_(k, ('3a4a6a', 'b8b4a8', '6a2f38'));
    with west(k, x0 + .26, 4.72, y + .718): jar(k, .17, .05, 'c9d0cc', '8a3a32')
    with at(-.86, y + .012, 2.32, ry=78): backpack(k)
    for c, a, b, q in (('5f6f78', (-.57, .012, 4.30), (-.60, .80, 4.22), .020), ('8f7a54', (-.53, .012, 4.24), (-.585, .70, 4.17), .015)): k.cyl((a[0], y + a[1], a[2]), (b[0], y + b[1], b[2]), q, 'pa#' + c, n=12)      # two rolls stood against the table's edge
    with at(-.46, y + .012, 4.36): plasticbag(k, 0, 0, .075, .20, 'cf9ac0');
    with at(-.98, y + .012, 4.96, ry=70): softbag(k)
    with at(-.72, y + .012, 4.98): k.ball(0, .036, 0, .036, 'gl#e09a34', 14, 9, .92); k.ball(0, .070, 0, .005, 'mt#5f7a34', 6, 4)
    with at(-.70, y + .012, 5.18, ry=66): k.box(-.17, 0, -.030, .17, .032, .030, 'pl#1f2022', r=.006, lm=0); [k.box(-.13 + i * .07, .032, -.018, -.09 + i * .07, .0335, .018, 'pl#3a3c3e', lm=0) for i in range(4)]; k.tube([tuple(q) for q in cr([(-.17, .015, 0), (-.30, .006, .08), (-.52, .006, .02), (-.70, .02, -.14)], 5)], .004, 'black', n=5); k.box(-.115, .034, -.016, -.075, .075, .016, 'pl#e6e4da', r=.004, lm=0)
    with at(-.86, y + .012, 4.52): k.lathe([(.001, 0), (.036, 0), (.040, .01), (.040, .15), (.018, .19), (.016, .205)], 'glassjar', 16); k.lathe([(.018, .200), (.018, .222), (.001, .222)], 'pl#c8602a', 12)
    with at(-.80, y + .012, 4.36): k.lathe([(.001, .004), (.030, .004), (.040, .085), (.036, .085), (.028, .010), (.001, .008)], 'gl#eceae2', 18)
    # behind the one who took the picture: a wardrobe, a rail of clothes, boxes. Guessed
    with west(k, x0 + .01, 6.62, y + .012): wardrobe(k, 1.10, 1.94, .54, 'brownw', 2)
    with west(k, x0 + .24, 6.60, y + 1.955): k.box(-.42, 0, -.18, .02, .22, .18, 'pa#a88a5a', r=.004); k.box(.08, 0, -.16, .40, .16, .16, 'cl#4a5a6a', r=.03)
    with south(k, .62, L - .01, y): boxstack(k, late=True)
    with at(1.42, y, 7.36, ry=-90): stfan(k)
def luckies(k):
    """on the television: the two cats, papers and small frames between them"""
    with k.at(-.22, .54, -.12, ry=-24): luckycat(k, .20)
    with k.at(.20, .54, -.16, ry=-30): luckycat(k, .135, '5f9a6a')
    with k.at(-.02, .54, -.18): k.box(-.10, 0, -.05, .06, .055, .05, 'pa#d9cfb0', r=.003); k.box(-.08, .055, -.04, .07, .080, .05, 'pa#e8e4d6', r=.002, lm=0)
    with k.at(-.02, .54, -.06, rx=-14): framed(k, .085, .065, 'portrait', 'gl#8a6a3a', .010, .006)
def plasticbag(k, x, z, r, h, c): import house_dining as E; E.plasticbag(k, x, z, r, h, c)
def softbag(k):
    """a bag of rose cloth let fall by the desk"""
    g = rng(3); n = 17; S = []
    for t, f in ((0, .78), (.10, 1.), (.42, .92), (.72, .62), (.92, .34), (1., .10)): S.append([(math.cos(a) * .19 * f * (1 + .10 * math.sin(a * 3 + t * 4)) + .05 * t, .40 * t, math.sin(a) * .13 * f * (1 + .12 * math.sin(a * 4 - t * 5))) for a in np.linspace(0, 6.283, n)])
    k.net(np.array(S)[:, ::-1], 'cl#c04a72', lm=24, two=True)
def boxstack(k, late):
    """a low cupboard by the door with boxes stacked on it: white ones showed through that door in 2003"""
    k.box(-.52, 0, 0, .52, .74, .40, 'brownw', r=.006, grain='x'); [k.box(-.50 + i * .505, .05, .40, -.005 + i * .505, .70, .412, 'brownw', r=.004, grain='y') for i in (0, 1)]; [k.ball(q * .04, .42, .420, .011, 'chrome', 8, 6) for q in (-1, 1)]; g = rng(12); y = .742
    for i in range(6): h = .075 + .02 * (i % 2); k.box(.12 + .012 * math.sin(i * 2.1), y, .06, .44 + .012 * math.sin(i * 2.1), y + h, .34, 'pa#' + ('e9e8e2', 'dfe2e4', 'efece4')[i % 3], r=.003); k.box(.20 + .012 * math.sin(i * 2.1), y + .018, .340, .36 + .012 * math.sin(i * 2.1), y + h - .018, .3408, 'pa#' + ('6a7f96', '8a4a42', '5f6a5a')[i % 3], lm=0); y += h + .002
    k.box(-.44, .742, .08, -.10, .94, .34, 'pa#b08c58', r=.004); k.box(-.40, .942, .10, -.14, 1.06, .32, 'pa#c9a878', r=.004); k.solid((-.52, 0, 0), (.52, 1.2, .42))
def fanhead_(k, c='pl#dfe3e2'):
    """the head of a fan, its blades still: motor, cage, three blades one sees through"""
    with k.at(0, 0, 0): k.cyl((0, 0, -.13), (0, 0, .02), .055, c, n=16); [k.tube([(math.cos(a) * r_, math.sin(a) * r_, z_) for a in np.linspace(0, 6.283, 25)[:-1]], .0028, 'chrome', n=4, closed=True) for r_, z_ in ((.20, .045), (.20, .095), (.12, .128))]
    with k.at(0, 0, .07):
        for i in range(12): a = i * .5236; k.tube([(math.cos(a) * .03, math.sin(a) * .03, .072), (math.cos(a) * .12, math.sin(a) * .12, .058), (math.cos(a) * .20, math.sin(a) * .20, .0), (math.cos(a) * .12, math.sin(a) * .12, -.050)], .0016, 'chrome', n=3, caps=False)
        for i in range(3):
            a0 = i * 2.094; u, v = np.meshgrid(np.linspace(-.42, .42, 6), np.linspace(.22, 1, 5)); k.net(np.stack([np.cos(a0 + u * (1.2 - .2 * v)) * v * .175, np.sin(a0 + u * (1.2 - .2 * v)) * v * .175, u * .045 * (1.3 - v * .5)], 2), 'glassjar', lm=0, two=True)
        k.lathe([(.001, 0), (.030, 0)], c, 14)
def stfan(k):
    """a fan on a post"""
    k.lathe([(.001, 0), (.19, 0), (.20, .012), (.19, .030), (.06, .045), (.030, .06)], 'pl#5f8f9a', 26); k.cyl((0, .05, 0), (0, .98, 0), .013, 'chrome', n=10)
    with k.at(0, 1.06, 0): fanhead_(k)
    k.solid((-.2, 0, -.2), (.2, 1.2, .2))
def wallfan(k):
    """a fan on an arm from the wall, its cord with a knob to pull"""
    c = 'pl#e4e6e2'; k.box(-.055, -.09, 0, .055, .09, .045, c, r=.012, lm=0); k.tube([(0, .0, .04), (0, .02, .12), (0, .09, .16)], .016, c, n=10)
    with k.at(0, .16, .20, rx=14): fanhead_(k, c)
    k.tube([(.03, -.09, .03), (.032, -.42, .034)], .0016, 'pl#cfcabb', n=4); k.ball(.032, -.43, .034, .009, c, 8, 6)
def bedroom2003(k, p, y, L):
    """as two children sat on its floor in 2003: rugs and a reed mat, toys, a red mattress stood against the wall, the bed in the corner; what the years before had is not known"""
    x0, x1 = -W, W; at = k.at
    for (a, b, c, d), t in (((-.95, 2.35, 1.10, 3.75), 0), ((-1.02, 3.85, 1.12, 5.32), 1)): k.box(a, y + .001, b, c, y + .010, d, 'cl#4a4442', skip='yY', lm=0); q = [[0, 0], [1, 0], [1, 1], [0, 1]]; k.quad((a, y + .0105, d), (c, y + .0105, d), (c, y + .0105, b), (a, y + .0105, b), 'rugdark', q if t else q[2:] + q[:2], 40)
    k.quad((-1.10, y + .0125, 7.05), (1.05, y + .0125, 7.05), (1.05, y + .0125, 5.40), (-1.10, y + .0125, 5.40), 'reedmat', [[0, 0], [1, 0], [1, 1], [0, 1]], 40)
    with at(.75, y, 1.13): panelbed(k, 1.62, 2.06, 'greenfl')
    with at(.95, y + .45, .62, ry=12): rumpled(k, 1.00, .84, .26, 'flowerheap', 15)
    with at(1.22, y + .62, .44, ry=-12, rx=9): pillow(k, .54, .36, .14, 'cl#c3c6cc')
    with at(.32, y + .455, 1.30, ry=-30): rumpled(k, .42, .34, .08, 'cl#c46a3a', 16, 11, 9)
    with at(1.30, y, 3.05): k.box(-.36, .16, -.72, .36, .40, .72, 'darkw', r=.008, grain='z'); [k.box(a, 0, b, a + .06, .16, b + .06, 'darkw', lm=0) for a in (-.33, .27) for b in (-.68, .62)]; k.box(-.35, .40, -.71, .35, .415, .71, 'cl#7a4a3a', r=.003, lm=30); k.solid((-.36, 0, -.72), (.36, .5, .72))
    with at(1.34, y + .42, 2.78, ry=10): rumpled(k, .50, .60, .16, 'cl#33343c', 17, 11, 9)
    with east(k, x1 - .02, 4.72, y):
        with at(rx=-3.0): edgemattress(k, 1.86, 1.88, .13, 'nemdo', 'cl#5a3034')
    with east(k, x1, 1.86, y + 1.40): hungsheet(k, .36, .50, 'officecal', .08)
    # the west side: a set of glossy black with the television, blue water in its great bottle, a cloth over a rail
    with west(k, x0 + .01, 2.62, y): blackset(k)
    if p >= 'b':
        with at(-1.20, y, 1.62): waterstand(k)
    with west(k, x0 + .10, 3.94, y): k.cyl((-.42, 1.62, .06), (.42, 1.62, .06), .012, 'chrome', n=8); [k.cyl((s * .42, 0, .06), (s * .42, 1.62, .06), .012, 'chrome', n=8) for s in (-1, 1)]; [k.box(s * .42 - .02, 0, -.10, s * .42 + .02, .02, .24, 'mt#3a3c3e', lm=0) for s in (-1, 1)]; hungcloth(k, -.18, .44, 1.62, 1.10, 'rosettes', 1); hungcloth(k, .20, .30, 1.62, .78, 'cl#8a8f9a', 2); k.solid((-.44, 0, -.08), (.44, 1.6, .22))
    toys(k, y)
    with west(k, x0 + .01, 6.62, y): wardrobe(k, 1.10, 1.94, .54, 'brownw', 2)
    with south(k, .62, L - .01, y): boxstack(k, late=False)
    with at(1.36, y, 6.72, ry=-90): stfan(k)
def hungcloth(k, x, w, y, l, mat, seed):
    """cloth hung over a rail, its folds opening downward"""
    u, v = np.meshgrid(np.linspace(-1, 1, 19), np.linspace(0, 1, 9)); f = .010 + .030 * v; k.net(np.stack([x + u * w / 2 * (1 + .10 * v), y + .012 - v * l, .075 + f * np.sin(u * 9 + seed) + .010 * v], 2)[::-1], mat, lm=28, two=True, uv=np.stack([(u + 1) * w * .62, (1 - v) * l], 2)[::-1])
def blackset(k):
    """a low cabinet of black gloss behind glass with a hi-fi in it, a tube television on it"""
    m = 'gl#0f0f12'; k.box(-.52, .02, 0, .52, .05, .44, m, r=.004); k.box(-.52, .54, 0, .52, .57, .46, m, r=.004); [k.box(x, .05, 0, x + .02, .54, .43, m, r=.002) for x in (-.52, .16, .50)]; k.box(-.50, .05, 0, .50, .54, .012, m); k.quad((-.50, .06, .425), (.16, .06, .425), (.16, .53, .425), (-.50, .53, .425), 'glass', lm=0); [(k.box(-.40, a, .06, .08, a + .11, .36, 'pl#1d1f22', r=.004, lm=0), [k.box(-.36 + i * .05, a + .03, .36, -.33 + i * .05, a + .05, .363, 'me#9a9c9e', lm=0) for i in range(8)]) for a in (.07, .20, .33)]; k.box(.22, .07, .10, .46, .50, .40, 'pl#17181a', r=.006, lm=0); [k.cyl((.34, q, .40), (.34, q, .404), r_, 'pl#2c2e31', n=20) for q, r_ in ((.18, .085), (.38, .055))]; k.solid((-.52, 0, 0), (.52, .6, .46))
    with k.at(-.02, .572, .30): oldtv(k, .62, .50, .40, 'pl#2b2d30', None)
def waterstand(k):
    """a dark stand with a great bottle of blue plastic turned over on it"""
    k.box(-.16, 0, -.16, .16, .90, .16, 'gl#17181b', r=.012); k.box(-.10, .62, .160, .10, .84, .166, 'pl#2a2c30', r=.004, lm=0); [k.box(s * .045 - .012, .72, .166, s * .045 + .012, .76, .205, 'pl#' + c, r=.004, lm=0) for s, c in ((-1, 'c23a34'), (1, '3a6ac2'))]; k.lathe([(.055, .88), (.060, .93), (.130, 1.00), (.135, 1.03), (.130, 1.08), (.135, 1.12), (.130, 1.17), (.135, 1.21), (.132, 1.32), (.115, 1.36), (.001, 1.37)], 'gl#7fa6c8', 26); k.solid((-.16, 0, -.16), (.16, 1.3, .16))
def toys(k, y):
    """what lay about on the rugs: a toy organ, blocks, a box of cars, a green cup"""
    with k.at(-.62, y + .012, 5.05, ry=28): k.box(-.24, 0, -.055, .24, .035, .055, 'pl#e9ecf0', r=.012); k.box(-.245, .0, -.060, .245, .015, .060, 'pl#2f56b8', r=.010, lm=0); [k.box(-.21 + i * .032, .035, .000, -.183 + i * .032, .044, .045, 'pl#' + ('f2f0ea', 'e8562a', 'f2f0ea', 'f0c232', 'f2f0ea', '3f9a5a')[i % 6], r=.002, lm=0) for i in range(13)]; [k.cyl((-.16 + i * .08, .035, -.030), (-.16 + i * .08, .046, -.030), .014, 'pl#' + c, n=12) for i, c in enumerate(('d23a34', '3a7ad2', 'f0c232', '3f9a5a', 'e8862a'))]
    with k.at(-.28, y + .012, 4.42, ry=-20): k.box(-.17, 0, -.12, .17, .13, .12, 'pa#d9cfae', r=.004); k.box(-.165, .02, .1202, .165, .11, .1206, 'pa#c2452e', lm=0); [k.box(-.10 + i * .10, .10, -.05 + .03 * (i % 2), -.02 + i * .10, .155, .02 + .03 * (i % 2), 'pl#' + c, r=.010, lm=0) for i, c in enumerate(('3a62b8', 'd8b02a', 'c8362c'))]
    g = rng(5)
    for i, c in enumerate(('c8362c', '2f56b8', '3f9a5a', 'e8b02a', 'e8762a', '2f56b8', 'c8362c')):
        with k.at(-.70 + g.uniform(0, 1.0), y + .012, 4.55 + g.uniform(0, 1.05), ry=g.uniform(0, 90)): k.box(-.022, 0, -.022, .022, .044, .022, 'pl#' + c, r=.004, lm=0)
    with k.at(-.36, y + .014, 5.86): k.lathe([(.001, 0), (.026, 0), (.032, .055), (.029, .055), (.024, .006), (.001, .006)], 'pl#3f8a4a', 16)
# ── the grandmother's room ──
def grandmothers(k, p, B):
    late = p >= 'e'; y, UH = B.UP, B.UH; x0, z0, x1, z1 = B.GRAN; wall = 'pt#ece4c8' if late else 'pt#ebe3c8'; DG, WG = B.DG, B.WG; at = k.at
    floor(k, B.GRAN, 'figg', y, lm=70); ceil(k, B.GRAN, 'pt#efece2', UH); face(k, 'S', z0, x0, x1, wall, [DG], y0=y, y1=UH); face(k, 'N', z1, x0, x1, wall, [WG], y0=y, y1=UH); face(k, 'E', x0, z0, z1, wall, y0=y, y1=UH); face(k, 'W', x1, z0, z1, wall, y0=y, y1=UH)
    a, b, d = 12.22, 12.46, .17; face(k, 'E', x0 + d, a, b, wall, y0=y, y1=UH, lm=34); face(k, 'N', a, x0, x0 + d, wall, y0=y, y1=UH, lm=34); face(k, 'S', b, x0, x0 + d, wall, y0=y, y1=UH, lm=34); k.solid((x0, y, a), (x0 + d, UH, b))               # the pillar in the west wall
    doorway(k, B.HALL[3], z0, DG, y, wall, (z0 + .035, -97)); k.box(x0 + d, y + 2.53, z0, x1, y + 2.555, z0 + .018, 'pl#e4dec8', r=.002, lm=0)                                                      # (a strip for wires over the door)
    with at(DG[0] + .038, y + .008, z0 + .035, ry=-97): doorsheets(k, DG[1] - DG[0] - .076)
    # the window looks out at the back, over the neighbour's low roof: black iron, leaves of dark wood opened outward
    jambs(k, z1, z1 + T, WG, 'pt#f1efe6'); k.box(WG[0] - .02, WG[2] - .035, z1 - .03, WG[1] + .02, WG[2], z1 + T, 'pt#f1efe6', r=.004, lm=30); pq(k, WG[1], WG[2], WG[0], y + 1.95, z1 + .05, 'grilledark', lm=0); m = 'doorw'; z = z1 + .11; q = lambda *v, **o: k.box(*v, m, r=.004, lm=0, **o)
    for x in (WG[0], WG[1] - .05, (WG[0] + WG[1]) / 2 - .03): q(x, WG[2], z - .025, x + (.06 if x > WG[0] and x < WG[1] - .06 else .05), WG[3], z + .025, grain='y')
    for h, t in ((WG[2], .05), (y + 1.95, .07), (WG[3] - .05, .05)): q(WG[0], h, z - .025, WG[1], h + t, z + .025, grain='x')
    [k.quad((u, y + 2.02, z), (v, y + 2.02, z), (v, WG[3] - .05, z), (u, WG[3] - .05, z), 'kinhhoa', lm=24) for u, v in ((WG[0] + .05, -.28), (-.22, WG[1] - .05))]; [k.box(x - .006, y + 1.95, z1 + .045, x + .006, WG[3], z1 + .055, 'mt#2f2a28', lm=0) for x in np.linspace(WG[0], WG[1], 9)[1:-1]]
    with east(k, x1, 12.2, y + 2.45): tubelamp(k, 1.23, on='tubeu')
    # by the door since long: shelves toward the room, the little board, the clock
    with west(k, x0 + .01, 11.38, y): shelfunit(k)
    with north(k, -.13, z0, y + 1.25): wallpanel(k)
    with north(k, .27, z0, y + 1.86): cuckoo(k)
    k.tube([tuple(v) for v in cr([(-.13, y + 1.62, z0 + .008), (-.14, y + 1.95, z0 + .006), (-.11, y + 2.30, z0 + .008), (-.13, y + 2.54, z0 + .008)], 4)], .0035, 'pl#b8a48a', n=5); k.tube([tuple(v) for v in cr([(.34, y + 1.82, z0 + .06), (.27, y + 1.55, z0 + .03), (.30, y + 1.30, z0 + .02), (.38, y + 1.34, z0 + .02), (.40, y + 1.58, z0 + .03), (.36, y + 1.80, z0 + .06)], 5)], .004, 'mt#a88a5a', n=5)
    (room2018 if late else room2003)(k, p, y, B)
def doorsheets(k, w):
    """two calendars on the open door: a little tree in a dish, another behind it with a rose edge"""
    with k.at(w, 0, 0, ry=180):
        with k.at(.36, 1.02, .052): k.box(-.17, .0, 0, .17, .66, .002, 'pa#efeae0', lm=0); k.box(-.170, .22, .002, .170, .66, .003, 'pa#d23a86', lm=0); k.box(-.145, .25, .003, .145, .64, .004, 'pa#e6ded0', lm=0)
        with k.at(.42, 1.10, .058): hungsheet(k, .33, .82, 'bonsai', .10)
def shelfunit(k):
    """white shelves the length of the wall beside the door, deeper below, their back and boards grey-white; glass slides before the middle; boxes, papers and bags on its head, silver pots, frames, postcards, tins"""
    c = 'pt#c4ccce'; w, h, d = 1.62, 1.86, .36; a = w / 2; Y = [.06, .52, .93, 1.18, 1.55, h - .02]; s_ = .18; k.box(-a, 0, 0, a, h, .010, c, lm=54); [k.box(x, 0, .010, x + .018, h, d, c, r=.002) for x in (-a, s_, a - .018)]; [k.box(-a, y - .010, .010, a, y + .010, d + (.012 if y == .52 else 0), c, r=.002) for y in Y]; at = k.at
    [k.box(-a + .02 + i * (w - .04) / 4, .075, d - .008, -a + .015 + (i + 1) * (w - .04) / 4, .505, d + .006, 'pt#d3d9da', r=.003) for i in range(4)]; [k.ball(-a + .02 + (i + (.90 if i % 2 == 0 else .10)) * (w - .04) / 4, .42, d + .016, .012, 'pl#e6e2d0', 8, 6) for i in range(4)]; k.box(-a, -.001, d - .03, a, .06, d - .01, 'pt#9aa2a4')
    for u, v, z in ((-.40, s_ + .01, d - .012), (.20, .58, d - .012), (.52, a - .02, d - .022)): k.quad((u, .54, z), (v, .54, z), (v, h - .04, z), (u, h - .04, z), 'glass', lm=0)
    with at(-.60, 1.561, .18): k.box(-.12, 0, -.08, .20, .13, .06, 'pl#1b1c1f', r=.008); k.box(-.10, .02, .06, .18, .11, .064, 'pl#2f3236', lm=0); [k.cyl((q, .065, .064), (q, .065, .068), .032, 'pl#0f1012', n=16) for q in (-.04, .13)]
    with at(-.22, 1.561, .14): framed(k, .13, .17, 'portrait', 'gl#c9a45a', .014, .010)
    with at(-.02, 1.561, .18): framed(k, .11, .15, 'portrait', 'gl#b8863a', .012, .010)
    with at(.30, 1.191, .16): k.lathe([(.001, 0), (.045, 0), (.062, .04), (.050, .085), (.028, .10), (.010, .115), (.012, .125), (.001, .13)], 'chrome', 20); k.tube([(.055, .045, 0), (.095, .06, 0), (.105, .10, 0)], [.010, .008, .006], 'chrome', n=7); k.tube([(-.055, .07, 0), (-.095, .075, 0), (-.095, .035, 0), (-.058, .025, 0)], .004, 'chrome', n=6)
    with at(.48, 1.191, .16): k.lathe([(.001, 0), (.035, 0), (.048, .03), (.040, .07), (.044, .075), (.036, .075)], 'chrome', 18)
    with at(-.62, 1.191, .16): k.box(-.05, 0, -.04, .05, .11, .04, 'pl#1e1f22', r=.010); k.cyl((0, .055, .04), (0, .055, .075), .026, 'pl#101114', n=16)
    with at(-.44, 1.191, .18): k.box(-.055, 0, -.05, .055, .095, .05, 'pa#d8b45a', r=.004); [k.box(-.050 + i * .020, .004, .0502, -.042 + i * .020, .091, .0506, 'pa#8a6a2a', lm=0) for i in range(6)]
    with at(-.20, 1.191, .12): k.box(-.10, 0, 0, .10, .15, .004, 'pa#d9d2bc', lm=0)
    with at(.02, 1.191, .10): k.box(-.14, 0, 0, .14, .16, .004, 'pa#a8c4d8', lm=0); k.box(-.14, 0, .0041, .14, .06, .0046, 'pa#5a6a5a', lm=0)
    with at(.66, 1.191, .13): framed(k, .16, .24, 'portrait', 'gl#1d1a18', .016, .012)
    with at(.44, 1.561, .12): framed(k, .20, .16, 'collage', 'gl#c9a45a', .014, .0)
    with at(-.58, .941, .16): papers(k, .24, .18, .09, 7, 21)
    with at(-.20, .941, .16): bookrow(k, .26, h=.19, seed=31)
    with at(.05, .941, .18): k.box(-.09, 0, -.06, .09, .15, .06, 'pl#24262a', r=.008)
    with at(.36, .941, .16): k.box(-.12, 0, -.07, .12, .10, .07, 'pa#3a6a4a', r=.004); k.box(-.10, .10, -.06, .10, .16, .06, 'pa#c0503a', r=.004)
    with at(.64, .941, .15): jar(k, .15, .045, 'c9d0cc', '8a3a32')
    with at(-.56, .531, .18): bookrow(k, .36, h=.24, seed=50)
    with at(-.10, .531, .18): k.box(-.15, 0, -.09, .15, .22, .09, 'pl#2b2d31', r=.010)
    with at(.38, .531, .17): bookrow(k, .34, h=.22, seed=51)
    with at(.68, .531, .16): jar(k, .18, .05, 'd9c48a', '7a3a2a')
    with at(-.70, h - .011, .16): k.box(-.055, 0, -.09, .055, .34, .10, 'pl#dd7a80', r=.004); plasticbag(k, .20, 0, .10, .13, 'cfd4d8')
    with at(-.24, h - .011, .17, ry=7): [k.box(-.19 + .012 * i, .028 * i, -.12, .19 + .008 * i, .028 * i + .024, .13, 'pa#' + v, r=.002, lm=0) for i, v in enumerate(('d9b83a', 'e6e2d6', 'c9ccd2'))]
    with at(.14, h - .011, .17, ry=-9): [k.box(-.17 + .010 * i, .034 * i, -.12, .17 + .006 * i, .034 * i + .030, .13, 'pa#' + v, r=.002, lm=0) for i, v in enumerate(('d9a0b0', 'b8322e', 'e9e7e0', '2f62a8'))]
    with at(.42, h - .011, .16): k.lathe([(.001, 0), (.045, 0), (.055, .04), (.030, .10), (.012, .13), (.001, .14)], 'gl#b8423a', 18)
    k.solid((-a, 0, 0), (a, h, d))
def wallpanel(k):
    """a quilted board by the door with a round thermometer, a switch and two hooks"""
    k.box(-.100, 0, 0, .100, .32, .010, 'pl#dcd6c4', r=.003); [k.box(-.098 + i * .028, .003, .010, -.096 + i * .028, .317, .0106, 'pl#c4bca6', lm=0) for i in range(8)]; [k.box(-.098, .02 + i * .030, .010, .098, .022 + i * .030, .0106, 'pl#c4bca6', lm=0) for i in range(10)]; k.cyl((-.050, .058, .010), (-.050, .058, .030), .036, 'pl#e6d8a0', n=22); k.cyl((-.050, .058, .030), (-.050, .058, .0305), .026, 'pl#f4f0dc', n=20); k.box(.020, .026, .010, .090, .098, .026, 'pl#d8b468', r=.006, lm=0); k.box(.047, .048, .026, .063, .076, .034, 'pl#b8903a', lm=0); k.box(-.045, .275, .010, .030, .305, .030, 'pl#8a7a5a', r=.004, lm=0); [k.tube([(x, .26 - i * .06, .014), (x + .016, .235 - i * .06, .024), (x - .014, .21 - i * .06, .016)], .0045, 'rust', n=5) for i, x in enumerate((0, .006))]
def cuckoo(k):
    """the clock like a hut of black leaves, its weights on their chains"""
    m = 'blackw'; k.box(-.095, 0, 0, .095, .20, .095, m, r=.006); [beam(k, (0, .305, .055), (s * .170, .175, .055), .130, .016, m, r=.003, lm=0) for s in (-1, 1)]; k.lathe([(.001, .34), (.10, .335), (.105, .345), (.06, .37), (.001, .375)], 'gl#6a2a1a', 20)
    with k.at(0, .092, .096, rx=90): k.lathe([(.052, 0), (.056, .006), (.050, .010)], m, 24); k.disc(.050, .004, 'pl#e6dcc0', 24)
    [k.box(-.0016, .092, .1005, .0016, .092 + l, .1010, 'black', lm=0) if q == 0 else k.tube([(0, .092, .1008), (.030, .078, .1008)], .0016, 'black', n=4) for q, l in ((0, .040), (1, 0))]; g = rng(2)
    for i in range(16): a = i / 16 * 6.283; TO.ell(k, (math.cos(a) * .105 + g.normal(0, .006), .10 + math.sin(a) * .135, .085), (.036 * g.uniform(.7, 1.1), .030, .012), m, 7, 5)
    k.box(-.018, .180, .094, .018, .235, .100, 'gl#3a2018', lm=0); [k.tube([(s * .030, -.0, .050), (s * .031, -.38 - .14 * (s > 0), .050)], .0016, 'mt#a88a4a', n=4) for s in (-1, 1)]; [TO.ell(k, (s * .031, -.42 - .14 * (s > 0), .050), (.014, .040, .014), 'mt#4a2f20', 9, 7) for s in (-1, 1)]; k.box(-.003, -.24, .030, .003, .0, .034, 'mt#6a4a2a', lm=0)
    with k.at(0, -.25, .034, rx=90): k.disc(.020, 0, 'mt#6a4a2a', 16)
def room2018(k, p, y, B):
    """as on the last day of the year of the cock, 15/2/2018"""
    x0, z0, x1, z1 = B.GRAN; at = k.at
    with west(k, x0 + .01, 14.80, y): wardrobe(k, 1.28, 1.93, .56, 'walnut')
    with west(k, x0 + .01, 14.80, y + 1.93): ontopward(k)
    with west(k, x0 + .01, 14.80, y): folds_at(k, -.24)
    with west(k, x0 + .01, 13.31, y): glasscabinet(k)
    with at(x0 + .23, y + 1.07, 12.90, ry=90): tvset(k, .735, .42); pq(k, -.345, .105, .345, .475, .0192, 'dvd', 40)
    with west(k, x0 + .19, 13.52, y + 1.07): k.box(-.17, 0, -.10, .17, .045, .12, 'pl#1b1c1f', r=.004); k.box(-.10, .046, -.02, .10, .20, .0, 'gl#3a2a20', r=.004); k.box(-.085, .060, .0, .085, .185, .0015, 'pa#8a8478', lm=0); k.box(.110, .046, -.02, .170, .19, .0, 'gl#3a2a20', r=.004); k.tube([(-.15, .045, -.06), (-.152, .30, -.062)], .0016, 'chrome', n=4)
    with west(k, x0, 13.33, y + 1.97): framed(k, .62, .48, 'collage', 'gl#16130f', .055); [k.ball(s, t_, .026, .007, 'mt#8f8a78', 5, 4) for s in np.linspace(-.33, .33, 21) for t_ in (-.028, .508)]
    with west(k, x0, 12.80, y + 2.12): framed(k, .32, .26, 'pairframe', 'gl#b08a3a', .035)
    with west(k, x0, 13.33, y + 1.66): framed(k, .150, .215, 'portrait', 'gl#7a5a44', .018, .016)
    with west(k, x0, 12.54, y): k.box(-.065, 1.73, 0, .065, 1.815, .030, 'pl#eceae2', r=.006, skip='z'); [k.box(s * .03 + q * .007 - .002, 1.765, .030, s * .03 + q * .007 + .002, 1.780, .0305, 'pl#2a2a2a', lm=0) for s in (-1, 1) for q in (-1, 1)]; [k.box(s * .03 - .014, 1.752, .030, s * .03 + .014, 1.792, .062, 'pl#1d1e20', r=.004, lm=0) for s in (-1, 1)]
    k.tube([tuple(q) for q in cr([(x0 + .06, y + 1.76, 12.57), (x0 + .09, y + 1.66, 12.62), (x0 + .14, y + 1.56, 12.72), (x0 + .16, y + 1.48, 12.80)], 4)], .003, 'black', n=5); k.tube([(x0 + .015, y + 2.80, 12.485), (x0 + .018, y + 1.95, 12.490), (x0 + .05, y + 1.80, 12.520)], .006, 'pl#cfc9b4', n=5); k.tube([tuple(q) for q in cr([(x0 + .02, y + 2.80, 12.475), (x0 + .03, y + 2.30, 12.478), (x0 + .02, y + 1.60, 12.480), (x0 + .03, y + .10, 12.476)], 6)], .0035, 'black', n=4)
    with east(k, x1, 13.36, y + 1.86): wallfan(k)
    with east(k, x1, 11.62, y + 1.24): hungsheet(k, .40, .58, 'officecal')
    with at(-.80, y, 14.42, ry=-155):
        recliner(k)
        with at(.02, .50, .07, rx=-6, ry=12): pillow(k, .42, .36, .11, 'plaid#b9b089')
    with at(.79, y, 14.05, ry=180): the_bed(k, 'bedcloth', 1.60, 2.06)
    with at(-.98, y, 12.10, ry=62): bistro(k)
    with at(-1.36, y, 12.62): bottlesby(k)
    with at(-1.02, y, 12.72, ry=70): bolster(k)
    foldedchair(k, x0 + .19, 12.08, y)
    # under the window a low cupboard with red edges, on it papers and bags
    with south(k, -.02, z1 - .01, y): k.box(-.66, .02, 0, .66, .50, .36, 'pt#e2dccb', r=.005); [k.box(-.67, a, .0, .67, a + .025, .375, 'gl#7a2428', r=.003) for a in (0, .50)]; [k.box(x, .02, .355, x + .025, .50, .372, 'gl#7a2428', r=.002, lm=0) for x in (-.665, -.013, .640)]; k.solid((-.67, 0, 0), (.67, .7, .38))
    with south(k, .42, z1 - .20, y + .526): papers(k, .32, .22, .07, 9, 14);
    with south(k, .10, z1 - .20, y + .526): k.box(-.15, 0, -.10, .15, .08, .10, 'pa#d8b83a', r=.004); k.box(-.13, .08, -.09, .13, .12, .09, 'pa#7a3a6a', r=.003)
    with at(-.44, y + .60, z1 - .22): plasticbag(k, 0, 0, .17, .46, 'c4242a')
    with at(-.72, y + .56, z1 - .19): plasticbag(k, 0, 0, .13, .48, 'd9d2a0')
    with at(-.10, B.WG[2], z1 + .045): pothos(k)
def bolster(k):
    """a round dark cushion on the floor"""
    with k.at(0, .14, 0, rz=90): k.lathe([(.001, -.25), (.10, -.245), (.135, -.21), (.142, -.10), (.142, .10), (.135, .21), (.10, .245), (.001, .25)], 'cl#434a56', 22)
def pothos(k):
    """green trails from a pot on the sill outside, among the iron"""
    with k.at(.24, 0, .10): k.lathe([(.001, 0), (.055, 0), (.075, .10), (.080, .11), (.070, .11), (.001, .095)], 'mt#9a6a4a', 16)
    import house_terrace as HT; g = rng(23); Lf = []
    for x1, y1 in ((-.30, .62), (-.42, .34), (.36, .52), (-.12, .74), (.06, .46)):
        Q = cr([(.24, .11, .10), (.24 + (x1 - .24) * .4, .24 + y1 * .3, .08), (x1, y1, .055), (x1 + .04, y1 - .16, .050)], 5); k.tube([tuple(q) for q in Q], .0035, 'mt#7f9a4a', n=4, caps=False)
        for q in Q[2::2]: a = g.uniform(0, 6.28); Lf.append((q, nrm(np.array([math.cos(a), -.35, .5 * math.sin(a)])), nrm(np.array([.2 * math.cos(a), .4, -.8])), g.uniform(.055, .085), .026, int(g.integers(3))))
    HT.leaves_(k, Lf, ('7fb04a', '6f9f42', 'a9c46a'))
def foldedchair(k, x, z, y):
    """a folding chair of cream steel and green leathercloth, shut and leaned against the shelves' end; a towel over it"""
    with k.at(x, y, z, ry=82, rx=-9):
        for s in (-1, 1): k.tube([tuple(q) for q in cr([(s * .19, .0, .10), (s * .19, .40, .07), (s * .19, .80, .05), (s * .15, .90, .045), (0, .915, .045)], 5)], .011, 'mt#d8d2bc', n=8)
        k.box(-.17, .52, .040, .17, .86, .066, 'cl#9fae94', r=.012); k.box(-.18, .10, .075, .18, .46, .105, 'cl#9fae94', r=.012); u, v = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 9)); k.net(np.stack([.06 + u * .085 + .01 * v, .925 - v * .42, .070 + .006 * np.sin(u * 7 + v * 4) + .012 * v], 2)[::-1], 'terry#c2d3e0', lm=0, two=True)
def room2003(k, p, y, B):
    """before: the grandfather's desk and chair (2000), the low cabinet with boxes on it, a plank bed with a reed mat by the door wall where guests sat (2003), a wardrobe with a looking glass (about 2005)"""
    x0, z0, x1, z1 = B.GRAN; at = k.at
    with west(k, x0 + .01, 14.80, y): mirrorwardrobe(k)
    with west(k, x0 + .01, 13.31, y): glasscabinet(k)
    with west(k, x0 + .20, 12.86, y + 1.075): k.box(-.22, 0, -.12, .20, .16, .12, 'pa#e6e8ea', r=.004); k.box(-.21, .02, .1202, .19, .07, .1206, 'pa#2f56a0', lm=0); k.box(-.18, .16, -.10, .16, .21, .10, 'pa#c9b48a', r=.004)
    with west(k, x0 + .22, 13.36, y + 1.075): cloths_(k, ('3a5a4a', 'b8b4a8'), .26, .20)
    with at(x0 + .20, y + 1.075, 12.62): k.lathe([(.001, 0), (.034, 0), (.040, .11), (.036, .11), (.030, .008), (.001, .008)], 'glassjar', 16)
    with west(k, x0, 13.62, y + 1.52): framed(k, .34, .42, 'rockart', 'gl#c8642a', .035)
    with west(k, x0, 13.10, y + 1.70): framed(k, .24, .32, 'sketch', 'gl#1d1a18', .025)
    k.tube([tuple(q) for q in cr([(x0 + .02, y + 2.80, 12.60), (x0 + .025, y + 2.30, 12.60), (x0 + .03, y + 1.98, 12.61)], 5)], .0035, 'pl#8a8a80', n=4); k.tube([tuple(q) for q in cr([(x0 + .03, y + 1.98, 12.60), (x0 + .04, y + 1.82, 12.57), (x0 + .035, y + 1.70, 12.60), (x0 + .045, y + 1.84, 12.64), (x0 + .03, y + 1.98, 12.62)], 5)], .004, 'cl#b8323a', n=5); k.box(x0 + .012, y + 1.58, 12.555, x0 + .055, y + 1.66, 12.645, 'pl#1b1a1a', r=.008, lm=0); k.tube([tuple(q) for q in cr([(x0 + .03, y + 1.58, 12.60), (x0 + .03, y + 1.30, 12.64), (x0 + .08, y + 1.10, 12.70)], 5)], .0035, 'black', n=4)
    with at(.79, y, 14.05, ry=180): the_bed(k, 'cl#e6e2d6', 1.60, 2.06)
    # the plank bed: a reed mat over boards
    with at(.86, y, 11.02): k.box(-.80, .30, -.46, .80, .38, .46, 'darkw', r=.006, grain='x'); [k.box(a, 0, b, a + .07, .30, b + .07, 'darkw', r=.004, lm=0) for a in (-.78, .71) for b in (-.44, .37)]; k.box(-.79, .22, .40, .79, .30, .44, 'darkw', lm=0); k.box(-.80, .381, -.46, .80, .386, .46, 'cl#5f7a4a', lm=0); k.quad((-.79, .3875, .45), (.79, .3875, .45), (.79, .3875, -.45), (-.79, .3875, -.45), 'reedmat', [[0, 0], [1, 0], [1, .55], [0, .55]], 36); k.solid((-.8, 0, -.46), (.8, .5, .46))
    with at(-.02, y, 11.62, ry=20): plasticstool(k, 'b8242a')
    with at(.42, y, 11.86, ry=-12): plasticstool(k, 'b8242a')
    with at(.42, y + .455, 11.86, ry=30): k.lathe([(.001, 0), (.06, 0), (.10, .012), (.098, .015), (.06, .004), (.001, .004)], 'gl#f0eee6', 24); [k.box(-.045 + i * .05, .008, -.02, -.01 + i * .05, .030, .02, 'mt#c89a4a', r=.004, lm=0) for i in (0, 1)]
    if p in ('a1995', 'b1999'): grandfathersdesk(k, x1, 12.36, y)
    else:
        with east(k, x1 - .01, 12.34, y): k.box(-.42, .02, 0, .42, .78, .42, 'brownw', r=.006, grain='x'); [k.box(-.40, .06 + i * .24, .42, .40, .28 + i * .24, .434, 'brownw', r=.004, grain='x') for i in range(3)]; [k.ball(q * .20, .17 + i * .24, .440, .011, 'mt#a8883a', 8, 6) for i in range(3) for q in (-1, 1)]; k.solid((-.42, 0, 0), (.42, .8, .44))
        with at(x1 - .24, y + .782, 12.50): k.lathe([(.001, 0), (.058, 0), (.060, .01), (.060, .22), (.040, .27), (.034, .30), (.036, .33), (.001, .335)], 'pl#a8323a', 20)
        with at(x1 - .24, y + .782, 12.20): k.lathe([(.001, 0), (.045, 0), (.062, .04), (.050, .085), (.028, .10), (.010, .115), (.012, .125), (.001, .13)], 'gl#e8ece8', 20)
        with east(k, x1, 12.34, y + 1.30): hungsheet(k, .34, .50, 'bankcal')
def grandfathersdesk(k, x1, z, y):
    """a desk of honey-brown wood with one drawer, books and bottles below it, a tray with the tea things on it; a high-backed chair, a red stool, a calendar on the wall"""
    with east(k, x1 - .01, z, y):
        m = 'honey'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-.50, .73, 0, .50, .76, .52, grain='x'); b(-.48, .56, .02, .48, .73, .49, grain='x'); b(-.44, .58, .49, .44, .715, .502, grain='x'); k.tube([(-.05, .65, .504), (-.045, .648, .520), (.045, .648, .520), (.05, .65, .504)], .006, 'mt#3a342c', n=6); [b(s * .48 - .02, 0, a, s * .48 + .02, .56, a + .04, grain='y') for s in (-1, 1) for a in (.02, .45)]; b(-.46, .14, .03, .46, .16, .46, grain='x'); k.solid((-.5, 0, 0), (.5, .8, .52))
        with k.at(-.28, .161, .20): bookrow(k, .26, h=.22, seed=71)
        for i, (x, h, c, q) in enumerate(((.02, .26, '2a1a14', 'c9a23a'), (.12, .28, '1f3a28', 'd8d4c8'), (.21, .24, '4a2a18', '8a2a22'), (.31, .27, '24303a', 'c9a23a'))):
            with k.at(x, .161, .22): k.lathe([(.001, 0), (.036, 0), (.036, h * .62), (.014, h * .80), (.013, h * .94)], 'gl#' + c, 14); k.lathe([(.015, h * .92), (.015, h), (.001, h)], 'pl#' + q, 10)
        with k.at(.12, .762, .26): k.box(-.20, 0, -.14, .20, .012, .14, 'gl#e8e8e2', r=.010)
        with k.at(.18, .774, .24): k.lathe([(.001, 0), (.045, 0), (.070, .035), (.062, .075), (.032, .092), (.010, .100), (.012, .112), (.001, .116)], 'gl#c9b8a0', 22); k.tube([(-.055, .055, 0), (-.05, .15, 0), (.05, .15, 0), (.055, .055, 0)], .005, 'mt#8a9a4a', n=7); k.tube([(.060, .035, 0), (.095, .060, 0), (.110, .088, 0)], [.012, .009, .007], 'gl#c9b8a0', n=8)
        for a, c in ((-.02, 'e8dcd8'), (-.11, 'dfe4e6')):
            with k.at(a, .774, .30): k.lathe([(.001, 0), (.022, 0), (.034, .045), (.031, .045), (.020, .005), (.001, .005)], 'gl#' + c, 16)
        with k.at(-.33, .762, .16): k.lathe([(.001, 0), (.050, 0), (.052, .01), (.052, .15), (.045, .16), (.001, .165)], 'gl#8a2a22', 20)
        with k.at(-.34, .762, .36, ry=-12, rx=-18): k.box(-.07, 0, 0, .07, .11, .004, 'pa#f0eee6', lm=0); k.box(-.07, .11, 0, .07, .118, .006, 'mt#4a4c4e', lm=0)
    with east(k, x1, z - .18, y + 1.34): hungsheet(k, .40, .56, 'officecal')
    with k.at(x1 - .92, y, z + .06, ry=90): D_().officechair(k, '1d1d20')
    with k.at(x1 - .98, y, z + .66, ry=8): plasticstool(k, 'b8242a')
def mirrorwardrobe(k):
    """red-brown, a looking glass in one of its two doors, a key in the lock"""
    w, h, d = 1.24, 1.94, .55; m = 'redbox'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-w / 2, .08, 0, w / 2, h - .04, d - .022, grain='y'); b(-w / 2 - .02, h - .04, 0, w / 2 + .02, h, d + .02, grain='x'); b(-w / 2 + .02, 0, .03, w / 2 - .02, .08, d - .05, grain='x')
    for s in (-1, 1):
        a, e = sorted((s * .004, s * (w / 2 - .003))); f = .055; b(a, .10, d - .022, a + f, h - .05, d, grain='y'); b(e - f, .10, d - .022, e, h - .05, d, grain='y'); b(a + f, .10, d - .022, e - f, .10 + f, d, grain='x'); b(a + f, h - .05 - f, d - .022, e - f, h - .05, d, grain='x'); x_ = 'mirror' if s < 0 else m; k.quad((a + f, .10 + f, d - .010), (e - f, .10 + f, d - .010), (e - f, h - .05 - f, d - .010), (a + f, h - .05 - f, d - .010), x_, lm=30 if s > 0 else 0)
    k.cyl((-.034, 1.02, d), (-.034, 1.02, d + .020), .004, 'chrome', n=8); k.cyl((-.034, 1.02, d + .020), (-.034, 1.02, d + .023), .011, 'chrome', n=12); k.solid((-w / 2, 0, 0), (w / 2, h, d))
    with k.at(.10, h, .26): cloths_(k, ('6a7a8a', 'b8a88a'), .40, .30); k.box(-.56, 0, -.16, -.20, .24, .16, 'pa#b08c58', r=.004)
# ── where the stair comes out, on both floors ──
def heads(k, p, D):
    """the landing with the black wardrobe beside the way from door to door (2003); above it the landing between the garden and the small room"""
    x0, z0, x1, z1 = D.HALL; y = D.UP
    with west(k, x0 + .01, z1 - .65, y): blackwardrobe(k)
    with north(k, -.26, z0, y + 2.60): k.box(-.17, 0, 0, .17, .10, .010, 'pl#1b1917', lm=0); [k.box(-.165, .012 + i * .018, .010, .165, .020 + i * .018, .018, 'mt#4a4640', lm=0) for i in range(5)]
    with north(k, -1.22, z0, y + 1.32): k.box(-.045, 0, 0, .045, .09, .022, 'pl#e2dfd2', r=.005, lm=0); k.box(-.012, .030, .022, .012, .060, .030, 'pl#cfcab8', lm=0)
    with east(k, D.UPX, 10.86, y + 2.36): tubelamp(k, .62, on='tubev')
    with east(k, D.UPX, 10.86, D.TP + 2.10): tubelamp(k, .62, on='tubev')
    doorway(k, z1, D.GRAN[1], D.DT, D.TP, 'pt#e6dfc9');
    with k.at(x0 + .16, D.TP, 9.9, ry=90): k.lathe([(.001, 0), (.12, 0), (.15, .26), (.155, .27), (.140, .27), (.12, .02), (.001, .02)], 'pl#4a7a9a', 20); [k.tube([(.02 * i, .02, .01 * i), (.05 * i, 1.15, -.10)], .011, 'mt#b0905a', n=6) for i in (-1, 1)]
    with west(k, x0 + .02, 8.92, D.TP): D.sandals(k, -.14, 0, .16, '3a5a7a', 8); D.sandals(k, .14, 0, .18, '7a3a34', -6)
def blackwardrobe(k, w=1.26, h=2.06, d=.56):
    """black-brown, its doors under one bow with a spray of leaves on it, fluted from head to foot; bags under sheets of plastic heaped on it to the ceiling"""
    m = 'blackw'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); b(-w / 2, .0, 0, w / 2, h - .26, d - .024, grain='y'); t = np.linspace(0, math.pi, 17); P = [(w / 2 * math.cos(a), h - .26 + .24 * math.sin(a)) for a in t]
    with k.at(0, 0, d - .024): k.add([(0, h - .26, 0)] + [(x_, y_, 0) for x_, y_ in P], [[0, 0, 1]] * 18, [(y_, x_) for x_, y_ in [(0, h - .26)] + P], [[0, i + 1, i + 2] for i in range(16)], m, lm=30); k.add([(0, h - .26, -d + .024)] + [(x_, y_, -d + .024) for x_, y_ in P], [[0, 0, -1]] * 18, [(y_, x_) for x_, y_ in [(0, h - .26)] + P], [[0, i + 2, i + 1] for i in range(16)], m, lm=20)
    k.net(np.array([[(x_, y_, z) for x_, y_ in P] for z in (0, d - .024)]), m, lm=20, two=True); ribbon(k, cr([(x_ * 1.012, y_ + .008) for x_, y_ in P], 2), .036, d - .030, d + .006, m)
    for i in range(9): x = -w / 2 + .10 + i * (w - .20) / 8; hh = h - .26 + .24 * math.sqrt(max(0, 1 - (x / (w / 2)) ** 2)) - .07; k.box(x - .016, .16, d - .024, x + .016, hh, d - .010, m, r=.007, lm=0, grain='y')
    b(-w / 2 - .012, 0, d - .030, w / 2 + .012, .12, d + .004, grain='x'); k.box(-.004, .12, d - .024, .004, h - .05, d - .008, 'gl#0e0a09', lm=0); [k.box(s * .045 - .010, 1.10, d - .012, s * .045 + .010, 1.22, d - .004, 'mt#a8883a', r=.003, lm=0) for s in (-1, 1)]; [petals(k, (s * .030, h - .30 + .035 * q, d - .006), (s * .5, .4 - .3 * q, 1), .040, .018, 5, 'mt#7a5a2a', .3, .4) for s, q in ((-1, 0), (1, 0), (0, 1), (0, -1))]
    with k.at(-.02, h - .13, .28): sheeted(k, 1.10, .50, .36, 'aeb6ba', 5)
    with k.at(.30, h - .02, .22): k.box(-.20, 0, -.16, .20, .30, .16, 'pa#8a7448', r=.004)
    k.solid((-w / 2, 0, 0), (w / 2, h, d))
# ── the small bedroom of the top floor ──
def little_bedroom(k, p, B):
    """no picture shows it: a narrow bed, a desk, a wardrobe of cloth on poles, a window toward the street over the roof of the room below"""
    late = p >= 'e'; y, TH = B.TP, B.TH; x0, z0, x1, z1 = B.LITTLE; wall = 'pt#e9e4d0'; WN, DN = B.WN, B.DN; at = k.at
    floor(k, B.LITTLE, 'figb', y); ceil(k, B.LITTLE, 'pt#efece2', TH); face(k, 'S', z0, x0, x1, wall, [WN], y0=y, y1=TH); face(k, 'N', z1, x0, x1, wall, [DN], y0=y, y1=TH); face(k, 'E', x0, z0, z1, wall, y0=y, y1=TH); face(k, 'W', x1, z0, z1, wall, y0=y, y1=TH)
    doorway(k, z1, B.HALL[1], DN, y, wall, (z1 - .03, 97)); jambs(k, z0 - T, z0, WN, 'pt#f1efe6'); k.box(WN[0] - .02, WN[2] - .035, z0 - T, WN[1] + .02, WN[2], z0 + .022, 'pt#f1efe6', r=.004, lm=30)
    with at(0, 0, z0): openwindow(k, WN, WN[3] - .30, -T)
    with west(k, x0, 6.62, y + 2.22): tubelamp(k, 1.23, on='tubev')
    with at(1.12, y, 6.52): panelbed(k, 1.02, 1.94, 'quilt')
    with at(1.12, y + .455, 5.84): pillow(k, .52, .34, .12, 'cl#d9dde0')
    with at(1.16, y + .455, 7.10, ry=5): k.box(-.36, 0, -.20, .36, .07, .20, 'flowerheap', r=.03, lm=24); k.box(-.34, .07, -.18, .34, .125, .18, 'flowerheap', r=.025, lm=24)
    with west(k, x0 + .01, 5.98, y): k.box(-.52, .70, 0, .52, .73, .52, 'honey', r=.005, grain='x'); k.box(-.50, .60, .02, .50, .70, .48, 'honey', r=.004, grain='x'); [k.box(s * .49 - .02, 0, a, s * .49 + .02, .60, a + .04, 'honey', r=.004) for s in (-1, 1) for a in (.02, .44)]; k.solid((-.52, 0, 0), (.52, .74, .52))
    with west(k, x0 + .16, 6.16, y + .73): bookrow(k, .42, seed=81)
    with west(k, x0 + .30, 5.72, y + .73): papers(k, .21, .29, .04, 6, 19);
    with at(x0 + .20, y + .73, 5.60, ry=40): tablelamp(k)
    with at(-.94, y, 5.98, ry=-90): foldchair(k, '2a3a5a')
    with west(k, x0 + .02, 7.24, y): clothwardrobe(k)
    with at(1.24, y, 7.86, ry=192): stfan(k)
    with east(k, x1, 6.42, y + 1.36): k.box(-.46, 0, 0, .46, .022, .20, 'honey', r=.003, grain='x'); [k.box(s * .34 - .012, -.12, 0, s * .34 + .012, 0, .16, 'honey', r=.003, lm=0) for s in (-1, 1)]; k.box(-.42, .022, .03, -.18, .17, .18, 'pa#c9a878', r=.004); k.box(.26, .022, .04, .40, .13, .16, 'gl#3f6a8a', r=.006)
    with east(k, x1 - .015, 6.40, y + 1.382): bookrow(k, .34, seed=83)
    with east(k, x1, 7.62, y + 1.34): hungsheet(k, .34, .50, 'bonsai' if late else 'bankcal')
def clothwardrobe(k, w=.82, h=1.66, d=.46):
    """a wardrobe of cloth on a frame of poles, its front rolled a hand to one side"""
    u, v = np.meshgrid(np.linspace(0, 1, 33), np.linspace(0, 1, 7)); q = u * (2 * d + w); x = np.where(q < d, -w / 2, np.where(q < d + w, -w / 2 + (q - d), w / 2)); z = np.where(q < d, q, np.where(q < d + w, d, d - (q - d - w))); f = .008 * np.sin(q * 34) * np.sin(v * 3.1); k.net(np.stack([x + f * (np.abs(x) > w / 2 - .01) * np.sign(x), .04 + v * (h - .04), z + f * (z > d - .01)], 2), 'cl#7f8f9f', lm=24, two=True); k.box(-w / 2 - .01, h, -.0, w / 2 + .01, h + .03, d + .01, 'cl#6f7f90', r=.012, lm=24); k.box(-.004, .05, d + .006, .004, h - .02, d + .012, 'pl#d9dde0', lm=0); k.solid((-w / 2, 0, 0), (w / 2, h, d))
# ── the balcony over the yard ──
def balcony(k, p, B):
    """a shelf of concrete the width of the yard: a low kerb, over it cream iron in upright oblongs with a ring in some, a thick rail. Seen through the open door in 2003 and through the bars of the gate in 2016; how deep it is, is guessed"""
    D = D_(); x0, _, x1, z1 = B.YARD; y = B.UP; a, b = z1 - 1.0, z1; c = 'cast#e2dac6' if p < 'f' else 'cast#efeadb'; r = 'mt#e4d9bc'
    k.box(x0, y - .17, a, x1, y - .03, b, c, r=.008, lm=26, skip='xXY'); floor(k, (x0, a + .11, x1, b), 'yardcement', y - .03, lm=30); k.box(x0, y - .03, a, x1, y + .32, a + .11, c, r=.010, lm=26, skip='xX')
    k.box(x0, y + .925, a + .02, x1, y + .985, a + .09, 'pt#d9cba6', r=.014, lm=20); k.box(x0, y + .455, a + .048, x1, y + .475, a + .062, r, lm=0); n = 23
    for i in range(n): x = x0 + (i + .5) * (x1 - x0) / n; k.box(x - .007, y + .32, a + .048, x + .007, y + .925, a + .062, r, lm=0)
    for i in range(1, n - 1, 3): x = x0 + (i + 1.) * (x1 - x0) / n; k.tube([(x + .062 * math.cos(t), y + .70 + .062 * math.sin(t), a + .055) for t in np.linspace(0, 6.283, 17)[:-1]], .0055, r, n=5, closed=True)
    for dy, dz in ((0, 0), (.07, .16)): k.tube([(x0, y + 1.42 + dy, a - .55 + dz), (0, y + 1.385 + dy, a - .55 + dz), (x1, y + 1.42 + dy, a - .55 + dz)], .0035, 'pl#4f9a94', n=5)          # two lines for washing
    with k.at(1.52, y - .03, b - .24): k.lathe([(.001, 0), (.11, 0), (.14, .22), (.15, .23), (.135, .23), (.001, .20)], 'mt#9a6a4a', 18); D.plantin(k, 'spider', .20, rng(17))
    k.box(x0, B.UH + .10, z1 - .55, x1, B.UH + .18, z1, 'dull#cfc8ba', r=.006, lm=16)
# ── what stands in these rooms and nowhere else ──
def wardrobe(k, w=1.26, h=1.92, d=.56, m='brownw', doors=3):
    """the big wardrobe of polished veneer: plain doors edge to edge, a thin head and foot"""
    b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); b(-w / 2, .08, 0, w / 2, h - .03, d - .022, grain='y'); b(-w / 2 - .02, h - .03, -.0, w / 2 + .02, h, d + .02, r=.008, grain='x'); b(-w / 2 + .02, 0, .02, w / 2 - .02, .08, d - .05, grain='x'); u = w / doors
    for i in range(doors): b(-w / 2 + i * u + .003, .095, d - .022, -w / 2 + (i + 1) * u - .003, h - .04, d, grain='y')
    x = -w / 2 + u * (doors - 1); k.box(x - .030, .96, d, x - .012, 1.14, d + .012, 'mt#b08a4a', r=.003, lm=0); k.box(x + .012, .96, d, x + .030, 1.14, d + .012, 'mt#b08a4a', r=.003, lm=0); k.solid((-w / 2, 0, 0), (w / 2, h, d))
def ontopward(k):
    """what lies on it: a black case, bags of clothes, papers rolled up"""
    k.box(-.52, 0, .06, .20, .20, .46, 'cl#1c1e20', r=.04); [k.box(x, .20, .22, x + .10, .225, .25, 'black', r=.008, lm=0) for x in (-.22,)]
    with k.at(-.17, .16, .28): sheeted(k, .92, .52, .19, 'b9bdb8', 3)
    with k.at(.36, 0, .26): plasticbag(k, 0, 0, .19, .20, '3f8a4a'); plasticbag(k, .12, .10, .10, .14, 'd2452e')
    [k.cyl((.30, .035 + .05 * (i % 2), .12 + .045 * i), (.62, .040 + .05 * (i % 2), .10 + .05 * i), .022, 'pa#' + c, n=9) for i, c in enumerate(('d8d2bf', 'c9c4b4', 'e0dccb', 'cfc6ae'))]
def glasscabinet(k):
    """the long low cabinet: glass doors over shelves of goblets and vases, a door of figured veneer, turned feet; books and boxes stowed under it"""
    m = 'brownw'; w, d = 1.62, .44; y0, y1 = .22, 1.07; q_ = .20; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-w / 2 - .02, y1 - .03, -.0, w / 2 + .02, y1, d + .02, r=.008, grain='x'); b(-w / 2, y0, 0, w / 2, y0 + .035, d, grain='x'); [b(x - .012, y0 + .035, .0, x + .012, y1 - .03, d - .01, grain='y') for x in (-w / 2 + .012, q_, w / 2 - .012)]; k.box(-w / 2 + .02, y0 + .03, .0, w / 2 - .02, y1 - .03, .012, 'mt#4a3a34', lm=20)
    b(q_ + .014, y0 + .040, d - .022, w / 2 - .026, y1 - .035, d - .002, grain='y'); [k.ball(q_ + .055, y, d + .010, .012, m, 9, 6) for y in (.62, .70)]; x0, x1 = -w / 2 + .024, q_ - .012
    k.box(x0, .56, .014, x1, .566, d - .05, 'glassjar', lm=0); k.quad((x0, y0 + .035, d - .014), (-.28, y0 + .035, d - .014), (-.28, y1 - .03, d - .014), (x0, y1 - .03, d - .014), 'glass', lm=0); k.quad((-.34, y0 + .035, d - .024), (x1, y0 + .035, d - .024), (x1, y1 - .03, d - .024), (-.34, y1 - .03, d - .024), 'glass', lm=0); [k.box(q - .003, y0 + .035, d - .028, q + .003, y1 - .03, d - .010, 'steelm', lm=0) for q in (-.28, -.34)]
    for i, (x, z, c) in enumerate(((-.72, .16, 'dfe6e8'), (-.61, .24, 'dfe6e8'), (-.50, .15, '24348a'), (-.39, .25, 'dfe6e8'), (-.28, .16, 'dfe6e8'), (-.17, .24, '24348a'), (-.06, .16, 'dfe6e8'), (.06, .24, 'dfe6e8'))):
        with k.at(x, .567, z): k.lathe([(.001, 0), (.030, 0), (.031, .003), (.005, .010), (.004, .062), (.022, .082), (.033, .115), (.030, .145), (.0285, .145), (.030, .115), (.018, .085)], 'gl#' + c if c != 'dfe6e8' else 'glassjar', 18)
    for x, z, h_, kd_ in ((-.70, .20, .26, 'white'), (-.46, .22, .22, 'bw'), (.08, .20, .22, 'bw')): vase_at(k, x, y0 + .036, z, h_, .055, kd_)
    with k.at(-.16, y0 + .036, .22): k.lathe([(.04, 0), (.09, .03), (.12, .09), (.112, .09), (.08, .03), (.001, .01)], 'glassjar', 24); [petals(k, (math.cos(i * 2.4) * .05, .10 + .02 * (i % 3), math.sin(i * 2.4) * .05), (math.cos(i * 2.4) * .6, 1, math.sin(i * 2.4) * .6), .028, .024, 6, 'leafy#' + ('e6dcc0', 'd9c49a', 'e8e2d0')[i % 3], .4, .45, 2) for i in range(7)]
    [turned(k, s * (w / 2 - .10), d - .08, y0, .080, m) for s in (-1, 1)]; [k.box(s * (w / 2 - .10) - .03, 0, .03, s * (w / 2 - .10) + .03, y0, .09, m, lm=0) for s in (-1, 1)]
    with k.at(-.52, 0, .28): k.box(-.17, 0, -.13, .17, .10, .11, 'pa#8a7448', r=.004); k.box(-.16, .10, -.12, .16, .17, .10, 'pa#e8e4da', r=.006); k.box(-.13, .115, .1005, -.02, .155, .1015, 'pa#d23a2e', lm=0)
    with k.at(-.14, 0, .28): papers(k, .32, .24, .10, 8, 5)
    with k.at(.20, 0, .29): k.box(-.15, 0, -.11, .15, .05, .11, 'pa#c22c28', r=.004); papers(k, .28, .20, .13, 6, 14)
    with k.at(-.78, 0, .30): plasticbag(k, 0, 0, .09, .15, 'e08a92')
    k.solid((-w / 2, 0, 0), (w / 2, y1, d))
def bottlesby(k):
    for x, z, h, r, c, q in ((0, 0, .17, .055, 'b8862a', '2a2a2c'), (.12, .04, .11, .030, 'e6c23a', 'e6e4da'), (.02, .13, .20, .032, '3a4a3a', 'e6e6e4'), (.14, -.08, .22, .034, '5a4a3a', '1a1a1c')):
        with k.at(x, 0, z): k.lathe([(.001, 0), (r, 0), (r, h * .72), (r * .45, h * .86), (r * .45, h * .92)], 'gl#' + c, 16); k.lathe([(r * .5, h * .90), (r * .5, h), (.001, h)], 'pl#' + q, 12)
def recliner(k):
    """the armchair of bent birch: two springs of laminated wood for sides, a long dark cushion in one fall with a roll at the head"""
    m = 'birchlight'; S = cr([(.36, .020), (.05, .012), (-.26, .022), (-.375, .085), (-.345, .24), (-.20, .42), (-.02, .555), (.18, .600), (.33, .585), (.385, .520), (.372, .36), (.352, .18), (.34, .035)], 4)
    for s in (-1, 1):
        with k.at(s * .305, 0, 0, ry=-90): ribbon(k, S * [1, 1], .024, -.030, .030, m)
    [k.box(-.30, y - .012, z - .025, .30, y + .012, z + .025, m, r=.004, lm=0, grain='x') for y, z in ((.32, .345), (.17, -.30), (.022, -.20))]; F = np.array([(1.04, -.500), (.98, -.470), (.80, -.390), (.60, -.300), (.44, -.205), (.365, -.10), (.375, .06), (.410, .22), (.430, .34), (.405, .385)]); n = cr(F, 3); d = np.gradient(n, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); up = np.stack([d[:, 1], -d[:, 0]], 1); u = np.linspace(-1, 1, 9); ix = np.arange(len(n)); q = .054 + .046 * np.clip((ix + .6) / 1.2, 0, 1) * np.clip((8.4 - ix) / 1.3, 0, 1); e = 1 - np.abs(u) ** 6
    top = np.array([[(x * .275, a[0] + v[0] * (.012 + w * f), a[1] + v[1] * (.012 + w * f)) for x, f in zip(u, e)] for a, v, w in zip(n, up, q)]); k.net(top, 'tweed', lm=26, two=True); bot = np.array([[(x * .275, a[0], a[1]) for x in u] for a, v in zip(n, up)]); k.net(bot[::-1], 'tweed', lm=0, two=True); k.net(np.array([[(x * .270, a[0] - v[0] * .014, a[1] - v[1] * .014) for x in (-1, 0, 1)] for a, v in zip(n, up)]), m, lm=0, two=True)
    for s in (-1, 1):
        with k.at(s * .289, 0, 0, ry=-90): ribbon(k, n[:, ::-1] + up[:, ::-1] * .006, .034, -.012, .012, m)
    with k.at(-.305, .615, .12): w_ = np.linspace(-1, 1, 7); k.net(np.array([[(-.045 - .02 * abs(t) if s < 0 else (.045 + .02 * abs(t) if s > 0 else 0), .010 - (.16 + .02 * math.sin(t * 5)) * abs(s) , t * .09) for t in w_] for s in (-1, -.2, .2, 1)]), 'terry#3f9a90', lm=0, two=True)
    k.solid((-.33, 0, -.38), (.33, .9, .39))
def the_bed(k, cloth, w=1.46, d=2.02):
    """a bed: a frame of dark wood with a low headboard, a mattress, its cover laid smooth and falling a hand down the sides, a pillow under it"""
    k.box(-w / 2, .08, -d / 2, w / 2, .32, d / 2, 'brownw', r=.008, grain='z'); k.box(-w / 2, .0, -d / 2 - .045, w / 2, .90, -d / 2, 'brownw', r=.012, grain='x'); k.box(-w / 2 + .02, .32, -d / 2 + .02, w / 2 - .02, .50, d / 2 - .02, 'cl#e6e2d8', r=.05); g = rng(3); nu, nv = 25, 29; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); a = w / 2 + .012; F = .20; s = (u - .5) * 2 * (a + F); x = np.clip(s, -a, a); side = np.clip(np.abs(s) - a, 0, None); z0, z1 = -d / 2 + .34, d / 2 + .012; t = v * (z1 - z0 + F) + z0; z = np.minimum(t, z1); foot = np.clip(t - z1, 0, None)
    y = .515 - np.maximum(side, foot) + .012 * np.exp(-((z - z0 - .12) / .10) ** 2) + (.004 * np.sin(x * 9 + z * 3) + .003 * np.sin(z * 14 - x * 5)) * (side + foot < 1e-6); wv = .012 * np.sin(z * 17) * (side > .02) ; wf = .012 * np.sin(x * 15) * (foot > .02); P = np.stack([x + np.sign(s) * (np.minimum(side, .02) * .6 + wv), y, z + np.minimum(foot, .02) * .6 + wf], 2); k.net(P[::-1], cloth, lm=34, two=True, uv=np.stack([s + 2, 3 - t], 2)[::-1])
    with k.at(-.33 if w > 1.2 else 0, .505, -d / 2 + .215): pillow(k, .60, .38, .13, 'cl#dcd6c6')
    if w > 1.2:
        with k.at(.33, .505, -d / 2 + .215): pillow(k, .60, .38, .13, 'cl#d2ccd4')
    k.solid((-w / 2, 0, -d / 2 - .03), (w / 2, .55, d / 2))
def folds_at(k, x=.18):
    """a dark coat on its hanger from the wardrobe's door"""
    with k.at(x, 1.06, .565): u, v = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(0, 1, 8)); w_ = .05 + .085 * np.clip(v * 3.2, 0, 1) ** .7; k.net(np.stack([u * w_, .28 - v * .62, .030 + .030 * (1 - u * u) + .006 * np.sin(u * 7 + v * 3)], 2)[::-1], 'cl#15161a', lm=0, two=True); k.box(-.008, .26, .0, .008, .34, .012, 'mt#c9a878', lm=0)
def tablelamp(k): k.lathe([(.001, 0), (.060, 0), (.062, .010), (.030, .020), (.008, .024)], 'gl#2f6a4a', 22); k.tube([(0, .02, 0), (0, .20, -.03), (.0, .33, .03)], .007, 'chrome', n=7); k.lathe([(.020, .345), (.070, .275), (.074, .272), (.018, .350)], 'gl#2f6a4a', 20)
