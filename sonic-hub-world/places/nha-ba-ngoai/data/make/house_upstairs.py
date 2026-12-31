"""The two floors above. Up the stair, on the first of them: to the left the grandmother's room, over the dining room; to the right the long bedroom, over the long room, down to a barred door and a balcony over the yard.
On the top floor: to the left the garden (house_terrace.py), to the right one small bedroom. That is how he tells it; the pictures fit it:
  the grandmother's room   two of the wall with the door, two through that door across the head of the stair to the door opposite (2003), four of its west wall (15/2/2018). Solved against its tiles (40 cm a ring) and the
                           television, then the furniture's own planes: 3.15 m wide at the door, 3.56 at the window, for its east wall runs aslant; 5.0 m long; from its door to the one opposite 3.4 m, a palm more or less
  the long bedroom         one from the floor of it (2003), two down its length (3/1/2016), solved against the room's width and the mats; it is drawn in the numbers of a room 3.36 m wide and made smaller as a whole (house_make.py: in_long),
                           since the joints of the floor below say 3.01
  the small bedroom        none: what is in it is guessed
x east, y up, z away from the street; own axes of what stands by a wall as in house.py (north, east, south, west). B: the measures of the frame a room is drawn in."""
from house_things import *; import house_gran18 as E18, house_gran03 as E03
W, T = 1.68, .2
M.update(foammat=dict(map='foammat', color='#cfd6a0', tile=[.716, .716], rough=.36), redcloth=dict(map='redcloth', color='#ffffff', tile=[.95, .95], rough=.95), nemvang=dict(map='nemvang', color='#d6d6d0', tile=[.70, .70], rough=.95), nemdo=dict(map='nemdo', color='#ffffff', tile=[.86, .86], rough=.9), flowerheap=dict(map='flowerheap', color='#ffffff', tile=[.62, .62], rough=.95), rugdark=dict(pic('rugdark', .97), two=True), reedmat=dict(pic('reedmat', .85), two=True), rosettes=dict(map='rosettes', color='#ffffff', tile=[.42, .42], rough=.95, two=True),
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
    leaf_(k, w, h, m, scroll=None, g=(1.00, h - .12), lever=lever, brass=False); c = 'mt#e8dcb4'; s = .078; g0, g1 = 1.00, h - .12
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
    with at(-.144, y + 1.46, 0): fuseboard(k, UH - y - 1.46)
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
    k.box(-.125, 0, 0, .125, .40, .018, 'pl#c9c3ae', r=.003, lm=20); [(k.box(-.085, y, .018, -.030, y + .070, .050, 'gl#d8b86a', r=.006, lm=0), k.box(-.080, y + .026, .050, -.035, y + .044, .060, 'gl#e6cf94', r=.003, lm=0)) for y in (.05, .20)]; k.box(-.005, .215, .018, .080, .320, .042, 'pl#e9e7dd', r=.006, lm=0); [k.cyl((.022 + i * .030, .285, .042), (.022 + i * .030, .285, .0425), .0045, 'black', n=8) for i in (0, 1)]; k.cyl((.040, .245, .042), (.040, .245, .056), .020, 'pl#d9d5c6', n=18); k.cyl((.045, .10, .018), (.045, .10, .040), .024, 'pl#4a4038', n=16)
    for x in (-.052, -.040): k.tube([(x, .27, .024), (x, .36, .022), (x, up, .008)], .0035, 'pl#c9bfa4', n=5)
    [k.box(-.060, y, 0, -.032, y + .012, .014, 'steelm', lm=0) for y in (.55, .85, 1.15) if y < up]; k.tube([tuple(q) for q in cr([(.045, .08, .02), (.075, -.10, .012), (.055, -.34, .010), (.085, -.62, .012)], 5)], .0022, 'black', n=4)
def panelbed(k, w, d, cloth, fall=.05, head=.80, m='panelw', over=(.05, .05)):
    """a bed of flat boards faced with dark veneer: a plain panel at its head, a thin mattress let in, the spread tucked round it"""
    b = lambda *q, **o: k.box(*q, m, **{**dict(r=.006), **o}); b(-w / 2 - over[0], 0, -d / 2 - .045, w / 2 + over[1], head, -d / 2, grain='x'); [b(s * w / 2 - (.024 if s > 0 else 0), .13, -d / 2, s * w / 2 + (.024 if s < 0 else 0), .39, d / 2, grain='z') for s in (-1, 1)]; b(-w / 2, .13, d / 2 - .024, w / 2, .39, d / 2, grain='x'); k.box(-w / 2 + .10, 0, -d / 2 + .15, w / 2 - .10, .13, d / 2 - .30, 'pl#1c1816', skip='yY', lm=0)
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
    with at(.75, y + .012, 1.19): panelbed(k, 1.50, 2.18, 'redcloth', head=.78, over=(.20, .05))
    with at(1.36, y + .455, .80, ry=9): k.box(-.36, 0, -.27, .34, .115, .27, 'flowerheap', r=.05); k.box(-.34, .105, -.25, .35, .215, .26, 'flowerheap', r=.05); rumpled(k, .80, .66, .24, 'flowerheap', 5)
    with at(1.32, y + .665, .76, ry=14, rx=9): pillow(k, .64, .44, .17, 'cl#e8b476')
    with at(.92, y + .455, 1.02, ry=-30): rumpled(k, .30, .22, .07, 'cl#a9adb8', 6, 9, 7)
    with at(.30, y + .455, .42, ry=30): k.box(-.07, 0, -.035, .07, .035, .035, 'cl#2a2628', r=.012, lm=0)
    # the second bed across its foot: a mattress 9 cm thick on a low box of boards, its far end laid over the red sheet; pale green with lighter bands, a yellow blanket thrown over its middle and down its side to the floor, a grey one by the wall
    with at(1.137, y + .012, 3.205):
        k.box(-.535, .02, -.905, .535, .385, 1.10, 'brownw', r=.006, grain='z'); k.box(-.540, .385, -.905, .540, .402, 1.112, 'mt#c8a878', r=.003); k.box(-.535, .404, -1.115, .535, .500, 1.115, 'cl#c9d3bb', r=.026); [k.quad((-.51, .5012, b_), (.51, .5012, b_), (.51, .5012, a_), (-.51, .5012, a_), 'cl#' + c_, lm=20) for a_, b_, c_ in ((.48, .58, 'dcdcc4'), (.62, .74, 'dccfb0'), (.80, .84, 'e4e4d2'), (-1.08, -.95, 'e3e2d0'))]; k.solid((-.535, 0, -.9), (.535, .5, 1.11))
        s, t = np.meshgrid(np.concatenate([np.linspace(-.93, -.56, 9), np.linspace(-.53, .42, 14)]), np.linspace(-.86, .44, 23)); d_ = np.clip(-.535 - s, 0, None); on = d_ <= 0; t = t + .16 * np.clip(s, -.6, .5) * (t > 0) + .05 * np.sin(s * 9); wob = .020 * np.sin(t * 15 + 1) + .014 * np.sin(t * 27); X = np.where(on, s, -.548 - .035 * np.minimum(d_ * 6, 1) + wob * np.minimum(d_ * 5, 1)); Y = .512 - d_ * 1.05 + (.018 * (1 + np.sin(s * 13 + t * 5)) + .012 * (1 + np.sin(t * 17 - s * 8))) * on + .022 * np.exp(-((t - .38) / .06) ** 2) * on
        P = np.stack([X, np.maximum(Y, .055), t], 2); U = np.stack([s + 1, 1 - t], 2); k.net(P[:18][::-1], 'cl#c9a94e', lm=30, two=True, uv=U[:18][::-1]); k.net(P[17:20][::-1], 'cl#ddd6ae', lm=0, two=True); k.net(P[19:][::-1], 'cl#bfa552', lm=0, two=True); k.net(np.array([P[j, 9:] + [0, .0022, 0] for j in (6, 7)])[::-1], 'cl#e0d8b0', lm=0, two=True)
    with at(1.42, y + .512, 2.42, ry=-14): rumpled(k, .56, .72, .19, 'cl#a9adae', 8, 13, 11)
    with at(1.54, y + .510, 2.92, ry=20): rumpled(k, .30, .44, .10, 'cl#d6a86a', 9, 11, 9)
    with at(1.162, y + .514, 4.005, ry=28): k.box(-.024, 0, -.100, .024, .022, .100, 'pl#8f9496', r=.006, lm=0); [k.box(-.012 + (i % 3) * .010, .022, -.06 + (i // 3) * .018, -.006 + (i % 3) * .010, .0245, -.052 + (i // 3) * .018, 'pl#e2e4e2', lm=0) for i in range(15)]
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
        k.cyl((0, 0, -.03), (0, 0, .025), .028, c, n=14)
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
    with at(.75, y, 1.19): panelbed(k, 1.50, 2.18, 'greenfl', head=.79, over=(.20, .05))
    with at(.95, y + .45, .62, ry=12): rumpled(k, 1.00, .84, .26, 'flowerheap', 15)
    with at(1.22, y + .62, .44, ry=-12, rx=9): pillow(k, .54, .36, .14, 'cl#c3c6cc')
    with at(.32, y + .455, 1.30, ry=-30): rumpled(k, .42, .34, .08, 'cl#c46a3a', 16, 11, 9)
    with at(1.30, y, 2.84): k.box(-.34, .16, -.50, .34, .56, .46, 'darkw', r=.008, grain='z'); [k.box(a, 0, b, a + .06, .16, b + .06, 'darkw', lm=0) for a in (-.31, .25) for b in (-.46, .36)]; k.box(-.33, .56, -.49, .33, .585, .45, 'cl#6a3a32', r=.003, lm=30); k.solid((-.34, 0, -.50), (.34, .6, .46))
    with at(1.18, y + .585, 2.62, ry=30): rumpled(k, .50, .44, .10, 'cl#2c2b32', 17, 11, 9)
    with at(1.44, y + .47, 1.42, ry=-8): k.box(-.19, 0, -.11, .19, .24, .11, 'cl#1a1a1e', r=.03); k.tube([(-.06, .235, 0), (-.05, .285, 0), (.05, .285, 0), (.06, .235, 0)], .008, 'cl#1a1a1e', n=6)
    k.box(1.42, y, 3.42, x1 - .01, y + .255, 5.18, 'darkw', r=.006, grain='z')                                   # (what the mattress stands on: a hand and a half high, dark; no more of it is to be seen)
    with east(k, x1 - .02, 4.30, y + .258):
        with at(rx=-3.0): edgemattress(k, 1.86, 1.70, .13, 'nemdo', 'cl#5a3034')
    with east(k, x1, 1.86, y + 1.40): hungsheet(k, .36, .50, 'officecal', .08)
    # the west side: a set of glossy black with the television, blue water in its great bottle, a cloth over a rail
    with west(k, x0 + .01, 2.62, y): blackset(k)
    if p >= 'b':
        with at(-1.03, y, 1.76, s=1.12): waterstand(k)
    with at(-1.23, y, 5.08): k.cyl((-.40, 1.62, 0), (.40, 1.62, 0), .012, 'chrome', n=8); [k.cyl((x, 0, 0), (x, 1.62, 0), .012, 'chrome', n=8) for x in (-.38, .16)]; [k.box(x - .02, 0, -.17, x + .02, .02, .17, 'mt#3a3c3e', lm=0) for x in (-.38, .16)]; hungcloth(k, .13, .42, 1.62, .84, 'rosettes', 1); hungcloth(k, -.21, .30, 1.62, .78, 'cl#8a8f9a', 2); k.solid((-.42, 0, -.08), (.42, 1.6, .10))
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
    e0, e1 = 1.47, 1.88; xe = lambda z: e0 + (e1 - e0) * (z - z0) / (z1 - z0); tilt = math.degrees(math.atan((e1 - e0) / (z1 - z0))); onwall = lambda z, h, out=0.: at(xe(z) - out, h, z, ry=-90 + tilt)          # (the east wall runs aslant, as it does in the dining room under it)
    R = (x0, z0, e1, z1); floor(k, R, 'figg', y, lm=70); ceil(k, R, 'pt#efece2', UH); face(k, 'S', z0, x0, e0, wall, [DG], y0=y, y1=UH); face(k, 'N', z1, x0, e1, wall, [WG], y0=y, y1=UH); face(k, 'E', x0, z0, z1, wall, y0=y, y1=UH)
    with onwall(z0, y): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), math.hypot(z1 - z0, e1 - e0), UH - y, wall)
    a, b, d = 12.25, 12.47, .337; face(k, 'E', x0 + d, a, b, wall, y0=y, y1=UH, lm=34); face(k, 'N', a, x0, x0 + d, wall, y0=y, y1=UH, lm=34); face(k, 'S', b, x0, x0 + d, wall, y0=y, y1=UH, lm=34); k.solid((x0, y, a), (x0 + d, UH, b))               # the pillar in the west wall
    if late: k.quad((x0 + d + .0008, y + .10, b - .004), (x0 + d + .0008, y + .10, a + .004), (x0 + d + .0008, y + 1.05, a + .004), (x0 + d + .0008, y + 1.05, b - .004), 'flaking', [[.02, .02], [.24, .02], [.24, .98], [.02, .98]], 30)
    doorway(k, B.HALL[3], z0, DG, y, wall, (z0 + .035, -97)); k.box(x0 + d, y + 2.53, z0, x1, y + 2.555, z0 + .018, 'pl#e4dec8', r=.002, lm=0)                                                      # (a strip for wires over the door)
    with at(DG[0] + .038, y + .008, z0 + .035, ry=-97): E03.calendars03(k, DG[1] - DG[0] - .076)
    # the window looks out at the back, over the neighbour's low roof: black iron, leaves of dark wood opened outward
    jambs(k, z1, z1 + T, WG, 'pt#f1efe6'); k.box(WG[0] - .02, WG[2] - .035, z1 - .03, WG[1] + .02, WG[2], z1 + T, 'pt#f1efe6', r=.004, lm=30); pq(k, WG[1], WG[2], WG[0], y + 1.95, z1 + .05, 'grilledark', lm=0); m = 'doorw'; z = z1 + .11; q = lambda *v, **o: k.box(*v, m, r=.004, lm=0, **o)
    for x in (WG[0], WG[1] - .05, (WG[0] + WG[1]) / 2 - .03): q(x, WG[2], z - .025, x + (.06 if x > WG[0] and x < WG[1] - .06 else .05), WG[3], z + .025, grain='y')
    for h, t in ((WG[2], .05), (y + 1.95, .07), (WG[3] - .05, .05)): q(WG[0], h, z - .025, WG[1], h + t, z + .025, grain='x')
    [k.quad((u, y + 2.02, z), (v, y + 2.02, z), (v, WG[3] - .05, z), (u, WG[3] - .05, z), 'kinhhoa', lm=24) for u, v in ((WG[0] + .05, -.28), (-.22, WG[1] - .05))]; [k.box(x - .006, y + 1.95, z1 + .045, x + .006, WG[3], z1 + .055, 'mt#2f2a28', lm=0) for x in np.linspace(WG[0], WG[1], 9)[1:-1]]
    with onwall(12.2, y + 2.45): tubelamp(k, 1.23, on='tubeu')
    # by the door since long: shelves toward the room, the little board, the carved bracket
    with at(0, y, 0), E18.back(k, 13.10): E03.shelves03(k)
    with north(k, -.177, z0, y + 1.21): wallpanel(k)
    with north(k, .200, z0, y + 1.72): E03.bracket03(k)
    k.tube([tuple(v) for v in cr([(-.130, y + 1.515, z0 + .008), (-.172, y + 1.56, z0 + .006), (-.176, y + 1.80, z0 + .006), (-.160, y + 2.05, z0 + .008), (-.168, y + 2.26, z0 + .008), (-.160, y + 2.54, z0 + .008)], 4)], .0035, 'pl#a8895e', n=5)
    if late:
        E18.room18(k, y, B, wallfan, hungsheet, bistro, pothos, the_bed)
        with onwall(13.36, y + 1.86): wallfan(k)
        with onwall(11.62, y + 1.24): hungsheet(k, .40, .58, 'officecal')
    else: room2003(k, p, y, B, onwall)
def wallpanel(k):
    """a quilted board by the door with a round thermometer, a switch and two hooks"""
    k.box(-.100, 0, 0, .100, .32, .010, 'pl#dcd6c4', r=.003); [k.box(-.098 + i * .028, .003, .010, -.096 + i * .028, .317, .0106, 'pl#c4bca6', lm=0) for i in range(8)]; [k.box(-.098, .02 + i * .030, .010, .098, .022 + i * .030, .0106, 'pl#c4bca6', lm=0) for i in range(10)]; k.cyl((-.050, .058, .010), (-.050, .058, .030), .036, 'pl#e6d8a0', n=22); k.cyl((-.050, .058, .030), (-.050, .058, .0305), .026, 'pl#f4f0dc', n=20); k.box(.020, .026, .010, .090, .098, .026, 'pl#d8b468', r=.006, lm=0); k.box(.047, .048, .026, .063, .076, .034, 'pl#b8903a', lm=0); k.box(-.045, .275, .010, .030, .305, .030, 'pl#8a7a5a', r=.004, lm=0); [k.tube([(x, .26 - i * .06, .014), (x + .016, .235 - i * .06, .024), (x - .014, .21 - i * .06, .016)], .0045, 'rust', n=5) for i, x in enumerate((0, .006))]
def pothos(k):
    """green trails from a pot on the sill outside, among the iron"""
    with k.at(.24, 0, .10): k.lathe([(.001, 0), (.055, 0), (.075, .10), (.080, .11), (.070, .11), (.001, .095)], 'mt#9a6a4a', 16)
    import house_terrace as HT; g = rng(23); Lf = []
    for x1, y1 in ((-.30, .62), (-.42, .34), (.36, .52), (-.12, .74), (.06, .46)):
        Q = cr([(.24, .11, .10), (.24 + (x1 - .24) * .4, .24 + y1 * .3, .08), (x1, y1, .055), (x1 + .04, y1 - .16, .050)], 5); k.tube([tuple(q) for q in Q], .0035, 'mt#7f9a4a', n=4, caps=False)
        for q in Q[2::2]: a = g.uniform(0, 6.28); Lf.append((q, nrm(np.array([math.cos(a), -.35, .5 * math.sin(a)])), nrm(np.array([.2 * math.cos(a), .4, -.8])), g.uniform(.055, .085), .026, int(g.integers(3))))
    HT.leaves_(k, Lf, ('7fb04a', '6f9f42', 'a9c46a'))
def room2003(k, p, y, B, onwall):
    """before: the grandfather's desk and chair (2000), the low cabinet with boxes on it, a plank bed with a reed mat by the door wall where guests sat and a small bed in the corner beyond it (2003), a wardrobe with a looking glass (about 2005; where it stood is guessed)"""
    x0, z0, x1, z1 = B.GRAN; at = k.at
    with west(k, x0 + .01, 14.80, y): mirrorwardrobe(k)
    with at(0, y, 0), E18.back(k, 14.96): E18.cabinet18(k, False)
    with west(k, x0 + .20, 12.86, y + .906): k.box(-.22, 0, -.12, .20, .16, .12, 'pa#e6e8ea', r=.004); k.box(-.21, .02, .1202, .19, .07, .1206, 'pa#2f56a0', lm=0); k.box(-.18, .16, -.10, .16, .21, .10, 'pa#c9b48a', r=.004)
    with west(k, x0 + .22, 13.36, y + .906): cloths_(k, ('3a5a4a', 'b8b4a8'), .26, .20)
    with at(x0 + .20, y + .906, 12.62): k.lathe([(.001, 0), (.034, 0), (.040, .11), (.036, .11), (.030, .008), (.001, .008)], 'glassjar', 16)
    with west(k, x0, 13.62, y + 1.52): framed(k, .34, .42, 'rockart', 'gl#c8642a', .035)
    with west(k, x0, 13.10, y + 1.70): framed(k, .24, .32, 'sketch', 'gl#1d1a18', .025)
    k.tube([tuple(q) for q in cr([(x0 + .02, y + 2.80, 12.60), (x0 + .025, y + 2.30, 12.60), (x0 + .03, y + 1.98, 12.61)], 5)], .0035, 'pl#8a8a80', n=4); k.tube([tuple(q) for q in cr([(x0 + .03, y + 1.98, 12.60), (x0 + .04, y + 1.82, 12.57), (x0 + .035, y + 1.70, 12.60), (x0 + .045, y + 1.84, 12.64), (x0 + .03, y + 1.98, 12.62)], 5)], .004, 'cl#b8323a', n=5); k.box(x0 + .012, y + 1.58, 12.555, x0 + .055, y + 1.66, 12.645, 'pl#1b1a1a', r=.008, lm=0); k.tube([tuple(q) for q in cr([(x0 + .03, y + 1.58, 12.60), (x0 + .03, y + 1.30, 12.64), (x0 + .08, y + 1.10, 12.70)], 5)], .0035, 'black', n=4)
    with at(1.07, y, 13.95, ry=180): the_bed(k, 'oldblanket', 1.15, 2.05)
    # the plank bed: a reed mat over boards
    with at(.675, y - .012, 10.96): k.box(-.82, .30, -.46, .82, .38, .46, 'darkw', r=.006, grain='x'); [k.box(a, .012, b, a + .07, .30, b + .07, 'darkw', r=.004, lm=0) for a in (-.80, .73) for b in (-.44, .37)]; k.box(-.81, .22, .40, .81, .30, .44, 'darkw', lm=0); k.box(-.82, .381, -.46, .82, .386, .46, 'cl#5f7a4a', lm=0); k.quad((-.81, .3875, .45), (.81, .3875, .45), (.81, .3875, -.45), (-.81, .3875, -.45), 'reedmat', [[0, 0], [1, 0], [1, .55], [0, .55]], 36); k.solid((-.82, 0, -.46), (.82, .5, .46))
    with at(.34, y, 11.72, ry=20): plasticstool(k, 'b8242a')
    with at(.80, y, 12.10, ry=-12): plasticstool(k, 'b8242a')
    with at(.80, y + .455, 12.10, ry=30): k.lathe([(.001, 0), (.06, 0), (.10, .012), (.098, .015), (.06, .004), (.001, .004)], 'gl#f0eee6', 24); [k.box(-.045 + i * .05, .008, -.02, -.01 + i * .05, .030, .02, 'mt#c89a4a', r=.004, lm=0) for i in (0, 1)]
    if p in ('a1995', 'b1999'): grandfathersdesk(k, onwall, 12.36, y)
    else:
        with onwall(12.34, y, .01): k.box(-.42, .02, 0, .42, .78, .42, 'brownw', r=.006, grain='x'); [k.box(-.40, .06 + i * .24, .42, .40, .28 + i * .24, .434, 'brownw', r=.004, grain='x') for i in range(3)]; [k.ball(q * .20, .17 + i * .24, .440, .011, 'mt#a8883a', 8, 6) for i in range(3) for q in (-1, 1)]; k.solid((-.42, 0, 0), (.42, .8, .44))
        with onwall(12.50, y + .782, .24): k.lathe([(.001, 0), (.058, 0), (.060, .01), (.060, .22), (.040, .27), (.034, .30), (.036, .33), (.001, .335)], 'pl#a8323a', 20)
        with onwall(12.20, y + .782, .24): k.lathe([(.001, 0), (.045, 0), (.062, .04), (.050, .085), (.028, .10), (.010, .115), (.012, .125), (.001, .13)], 'gl#e8ece8', 20)
        with onwall(12.34, y + 1.30): hungsheet(k, .34, .50, 'bankcal')
def grandfathersdesk(k, onwall, z, y):
    """a desk of honey-brown wood with one drawer, books and bottles below it, a tray with the tea things on it; a high-backed chair, a red stool, a calendar on the wall"""
    with onwall(z, y, .01):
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
    with onwall(z - .18, y + 1.34): hungsheet(k, .40, .56, 'officecal')
    with onwall(z + .06, y, .92), k.at(ry=180): D_().officechair(k, '1d1d20')
    with onwall(z + .66, y, .98): plasticstool(k, 'b8242a')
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
    with west(k, x0 + .01, z1 - .65, y): E03.wardrobe03(k)
    with north(k, -.26, z0, y + 2.60): k.box(-.17, 0, 0, .17, .10, .010, 'pl#1b1917', lm=0); [k.box(-.165, .012 + i * .018, .010, .165, .020 + i * .018, .018, 'mt#4a4640', lm=0) for i in range(5)]
    with north(k, -1.22, z0, y + 1.32): k.box(-.045, 0, 0, .045, .09, .022, 'pl#e2dfd2', r=.005, lm=0); k.box(-.012, .030, .022, .012, .060, .030, 'pl#cfcab8', lm=0)
    with east(k, D.UPX, 11.63, y + 2.36): tubelamp(k, .62, on='tubev')
    with east(k, D.UPX, 11.63, D.TP + 2.10): tubelamp(k, .62, on='tubev')
    doorway(k, z1, D.GRAN[1], D.DT, D.TP, 'pt#e6dfc9');
    with k.at(x0 + .16, D.TP, 9.9, ry=90): k.lathe([(.001, 0), (.12, 0), (.15, .26), (.155, .27), (.140, .27), (.12, .02), (.001, .02)], 'pl#4a7a9a', 20); [k.tube([(.02 * i, .02, .01 * i), (.05 * i, 1.15, -.10)], .011, 'mt#b0905a', n=6) for i in (-1, 1)]
    with west(k, x0 + .02, 8.92, D.TP): D.sandals(k, -.14, 0, .16, '3a5a7a', 8); D.sandals(k, .14, 0, .18, '7a3a34', -6)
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
def the_bed(k, cloth, w=1.46, d=2.02):
    """a bed: a frame of dark wood with a low headboard, a mattress, its cover laid smooth and falling a hand down the sides, a pillow under it"""
    k.box(-w / 2, .08, -d / 2, w / 2, .32, d / 2, 'brownw', r=.008, grain='z'); k.box(-w / 2, .0, -d / 2 - .045, w / 2, .90, -d / 2, 'brownw', r=.012, grain='x'); k.box(-w / 2 + .02, .32, -d / 2 + .02, w / 2 - .02, .50, d / 2 - .02, 'cl#e6e2d8', r=.05); g = rng(3); nu, nv = 25, 29; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); a = w / 2 + .012; F = .20; s = (u - .5) * 2 * (a + F); x = np.clip(s, -a, a); side = np.clip(np.abs(s) - a, 0, None); z0, z1 = -d / 2 + .34, d / 2 + .012; t = v * (z1 - z0 + F) + z0; z = np.minimum(t, z1); foot = np.clip(t - z1, 0, None)
    y = .515 - np.maximum(side, foot) + .012 * np.exp(-((z - z0 - .12) / .10) ** 2) + (.004 * np.sin(x * 9 + z * 3) + .003 * np.sin(z * 14 - x * 5)) * (side + foot < 1e-6); wv = .012 * np.sin(z * 17) * (side > .02) ; wf = .012 * np.sin(x * 15) * (foot > .02); P = np.stack([x + np.sign(s) * (np.minimum(side, .02) * .6 + wv), y, z + np.minimum(foot, .02) * .6 + wf], 2); k.net(P[::-1], cloth, lm=34, two=True, uv=np.stack([s + 2, 3 - t], 2)[::-1])
    with k.at(-.33 if w > 1.2 else 0, .505, -d / 2 + .215): pillow(k, .60, .38, .13, 'cl#dcd6c6')
    if w > 1.2:
        with k.at(.33, .505, -d / 2 + .215): pillow(k, .60, .38, .13, 'cl#d2ccd4')
    k.solid((-w / 2, 0, -d / 2 - .03), (w / 2, .55, d / 2))
def tablelamp(k): k.lathe([(.001, 0), (.060, 0), (.062, .010), (.030, .020), (.008, .024)], 'gl#2f6a4a', 22); k.tube([(0, .02, 0), (0, .20, -.03), (.0, .33, .03)], .007, 'chrome', n=7); k.lathe([(.020, .345), (.070, .275), (.074, .272), (.018, .350)], 'gl#2f6a4a', 20)
