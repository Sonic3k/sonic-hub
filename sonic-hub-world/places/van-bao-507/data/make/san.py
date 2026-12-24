"""The yard behind 32 Vạn Bảo and the lane to its gate, in the block's own metres (x east, y up from the fifth floor, z south; the ground at -13.4).
The yard: film 3110 of 9 June 2013, 423 of its frames solved as one model (sfm/yardmap.py) and tied to the block by the stair's cameras: the storage shed beside the stair, the estate's water tank, the old wall with its iron stakes, the
neighbour's room, court and slab behind it, where every motorbike stood (91.6 s from straight above; 61-68 s and 151-158 s from the hall and the landing below). ± 0.2 m; heights of what is seen from above only ± 0.4 m.
The lane: Street View of April 2017 and September 2018 through the gate: the row of motorbikes along number 34's wall, the orange sheets over it, the leaning tree, the tea stall at the block's corner. That they were there in 2013 already is a guess."""
from quarter import *; from block32 import wall, up, dn, cap; import things_out as TO
E_ = np.array([-2.9, -.46, -2.63])                                                                        # where the film's eye was when it looked down over the rail
def sight(y0, y1):
    """what was drawn at the level y0 of the film's first frame of reference, moved along its sight lines to the level y1"""
    return about(E_, (y1 - E_[1]) / (y0 - E_[1]))
OLD, CEM, DARK = 'oldwall#c9b48e', 'oldcement', 'greywash#8f8a7e'
M.update(oldwall=dict(map='greywash', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.93, nk=1.1), rag=dict(color='#ffffff', rough=.95, two=True), sunsheet=dict(color='#ffffff', rough=.95, two=True, thin=.45))
import json; YP = json.load(open('/home/claude/vb/make/pic/yardpic.json')); M.update(yardpic=dict(map='yardpic', color='#ffffff', tile=[1, 1], clamp=True, rough=.9))
P2 = lambda p, y: (float(p[0]), float(y), float(p[1]))
def uvp(n, p): x, y, w, h, x0, z0, x1, z1, _ = YP['at'][n]; W, H = YP['size']; return (x + (p[0] - x0) / (x1 - x0) * w) / W, 1 - (y + (p[1] - z0) / (z1 - z0) * h) / H
def flat_(k, n, P, y, lm=12):
    """a level piece wearing its own picture from straight above (yd/yardpic2.py)"""
    skin(k, [P2(p, y) for p in P], [uvp(n, p) for p in P], P2(np.mean(P, 0), y + 30), 'yardpic', lm)
def lid(k, n, x0, z0, x1, z1, y, h, c='mt#8f979c', lm=10): k.box(x0, y, z0, x1, y + h - .001, z1, c, skip='Y', lm=0); flat_(k, n, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y + h, lm)
def upright(k, pts, y0, y1, mat, see, lm=8):
    """walls along a line of points (x, z), seen from the side `see` lies on"""
    for a, b in zip(pts[:-1], pts[1:]): skin(k, [P2(a, y0), P2(b, y0), P2(b, y1), P2(a, y1)], None, see, mat, lm)
def thick(k, pts, y0, y1, w, mat, top, lm=8, out=1):
    """a wall w thick along a line of points: its faces and its coping; out: which side the thickness goes (1: to the left of the way walked)"""
    P = np.array(pts, float); d = np.gradient(P, axis=0); n = np.stack([d[:, 1], -d[:, 0]], 1); n = n / np.linalg.norm(n, axis=1)[:, None] * out; Q_ = P + n * w
    for i in range(len(P) - 1):
        a, b, c, e = P[i], P[i + 1], Q_[i + 1], Q_[i]; m = (a + b) / 2; skin(k, [P2(a, y0), P2(b, y0), P2(b, y1), P2(a, y1)], None, P2(m - n[i] * 9, y1), mat, lm); skin(k, [P2(e, y0), P2(c, y0), P2(c, y1), P2(e, y1)], None, P2(m + n[i] * 9, y1), mat, lm / 2); skin(k, [P2(a, y1), P2(b, y1), P2(c, y1), P2(e, y1)], None, P2(m, y1 + 30), top, lm)
    for i, s in ((0, -1), (-1, 1)): skin(k, [P2(P[i], y0), P2(Q_[i], y0), P2(Q_[i], y1), P2(P[i], y1)], None, P2(P[i] + d[i] / np.linalg.norm(d[i]) * 9 * s, y1), mat, lm / 2)
    return Q_
def slabbox(k, P, y0, y1, mat, top, lm=5):
    """an upright block on any outline (x, z)"""
    c = np.mean(P, 0); n = len(P)
    for i in range(n): a, b = np.array(P[i], float), np.array(P[(i + 1) % n], float); m = (a + b) / 2; o = np.array([b[1] - a[1], a[0] - b[0]]); o = o if o @ (m - c) > 0 else -o; skin(k, [P2(a, y0), P2(b, y0), P2(b, y1), P2(a, y1)], None, P2(m + o * 9, y1), mat, lm)
    skin(k, [P2(p, y1) for p in P], None, P2(c, y1 + 30), top, lm)
def bike(k, x, z, ry, c, kd='wave', cv=None, y=G0, solid=True):
    with k.at(x, y, z, ry=ry): moto(k, c, kd, cv)
    if solid: a = np.radians(ry); dx, dz = abs(np.cos(a)) * .72 + abs(np.sin(a)) * .2, abs(np.sin(a)) * .72 + abs(np.cos(a)) * .2; k.solid((x - dx, y, z - dz), (x + dx, y + 1.0, z + dz))
def pot(k, x, z, r, h, c, y=G0, plant=None, seed=1, ph=.4):
    with k.at(x, y, z): k.lathe([(r * .72, 0), (r * .95, h * .85), (r, h), (r * .86, h), (r * .82, h * .86), (1e-3, h * .84)], c, 14)
    if plant: bush(k, x - r * 1.3, z - r * 1.3, x + r * 1.3, z + r * 1.3, y + h * .8, ph, int(26 + 60 * ph), plant, .26 + .2 * ph, seed)
# ─────────────────────────────────────────────── the storage shed right beside the stair
SX, SZ0, SZ1, SY = -2.46, -2.62, .40, -10.76                                                                # its west wall, its north and south ends, its roof (the rim stands .21 over it)
def shed(k):
    w = 'limewhite#e6cfb4'
    with k.light(20):
        wall(k, 'x', SX, SZ0, SZ1, G0, SY + .21, -1, w); wall(k, 'z', SZ1, SX, -.30, G0, SY + .21, 1, w); wall(k, 'z', SZ0, SX, -.30, G0, SY + .21, -1, w, [(-1.92, G0, -1.02, G0 + 1.96)])
        # its roof: a floor of cement with a rim on three sides, stained as the film has it
        flat_(k, 'shed', [(SX, SZ0), (-.30, SZ0), (-.30, SZ1), (SX, SZ1)], SY, 18)
        for q in ((SX - .02, SZ0 - .02, SX + .29, SZ1 + .07), (SX + .29, SZ1 - .18, -1.10, SZ1 + .07), (SX + .29, SZ0 - .02, -.84, SZ0 + .25)): k.box(q[0], SY - .02, q[1], q[2], SY + .21, q[3], 'oldcement#d8d2c4', r=.014, skip='y', lm=20)
        # the door in its north wall, toward the foot of the stair: boards on two rails, a hasp (a guess: from above one sees only that the shed stands there)
        for x0, x1 in ((-1.92, -1.475), (-1.465, -1.02)): k.box(x0 + .02, G0 + .03, SZ0 + .02, x1 - .005, G0 + 1.94, SZ0 + .055, 'greywash#6f8a7c', r=.004, grain='y', lm=26); [k.box(x0 + .03, G0 + y, SZ0 - .004, x1 - .015, G0 + y + .10, SZ0 + .022, 'greywash#5f7a6e', r=.004, lm=0) for y in (.25, 1.0, 1.70)]
        k.box(-1.96, G0, SZ0 - .015, -1.90, G0 + 2.0, SZ0 + .05, 'greywash#5a7066', lm=0); k.box(-1.04, G0, SZ0 - .015, -.98, G0 + 2.0, SZ0 + .05, 'greywash#5a7066', lm=0); k.box(-1.96, G0 + 1.94, SZ0 - .015, -.98, G0 + 2.0, SZ0 + .05, 'greywash#5a7066', lm=0); k.box(-1.53, G0 + 1.02, SZ0 - .025, -1.41, G0 + 1.06, SZ0 - .004, 'mt#4a4540', lm=0); k.box(-1.495, G0 + .92, SZ0 - .035, -1.445, G0 + 1.0, SZ0 - .012, 'mt#8a7a4a', r=.004, lm=0)
        k.box(-1.95, G0, SZ0 - .30, -.99, G0 + .10, SZ0, 'oldcement', lm=14); k.box(SX - .012, SY - .55, -1.72, SX + .02, SY - .20, -1.12, 'gl#1f2021', lm=0); [k.box(SX - .03, SY - .55, z, SX - .012, SY - .20, z + .03, 'mt#7f7a6c', lm=0) for z in np.linspace(-1.72, -1.15, 5)]
    k.solid((SX - .02, G0, SZ0), (-.30, SY + .2, SZ1 + .02))
    # on the roof, along 207's cage: two big pots, three small white ones, leaves; the grey tap; a dark jacket and a cloth thrown over the rim to dry
    y = SY
    # (their places from the film's picture of this roof straight from above: yd/ortho.py)
    pot(k, -.78, -1.0, .21, .26, 'mt#a58a78', y, 'broad', 501, .10); pot(k, -.70, -.50, .25, .12, 'mt#8fa0bc', y); pot(k, -.67, -.48, .17, .26, 'mt#b0a894', y, 'long', 502, .12); [pot(k, -.70, z, .085, .15, 'mt#d8d0c4', y, 'fine' if i else None, 503 + i, .10) for i, z in enumerate((-.21, -.02, .17))]
    k.box(-.86, y, -2.58, -.44, y + .10, -1.36, 'oldcement#8f8576', lm=8); bush(k, -.80, -2.52, -.50, -1.42, y + .06, .5, 170, 'long', .30, 408); bush(k, -.72, -1.62, -.48, -1.12, y + .06, .4, 40, 'broad', .24, 410); bush(k, -.74, .24, -.44, .40, y + .05, .4, 40, 'long', .26, 409)
    k.box(-1.03, y, -.44, -.95, y + .22, -.36, 'mt#c9ccd0', r=.01, lm=0); k.tube([(-.99, y + .20, -.40), (-1.06, y + .22, -.40), (-1.08, y + .17, -.40)], .012, 'mt#a9b4bc', n=6)
    k.sheet(lambda u, v: np.array([SX - .07 + .34 * u + .02 * np.sin(v * 7), y + .225 + .02 * np.sin(u * 9 + v * 4) - .5 * np.clip(.20 - u, 0, 1) * 2.2, -1.66 + .28 * v + .05 * u]), 12, 8, 'rag#1b1d22', two=True, lm=0)
def foot(k):
    """what stands along the shed's foot: the planted strip behind its kerb, the bar with the towels, the white tub, pots, the light slab of the yard with its square drain"""
    y = G0; k.box(-3.12, y, -2.72, -3.04, y + .14, -.22, 'oldcement#b9b2a2', r=.008, lm=16); up(k, -3.04, -1.48, SX, -.22, y + .05, 'mt#4f4636', 6); bush(k, -3.02, -1.42, -2.50, -.26, y + .05, .62, 150, 'fine', .5, 511, tint='#b9cfa4'); bush(k, -2.96, -1.0, -2.55, -.4, y + .05, .9, 40, 'broad', .4, 512)
    k.cyl((SX, y + 1.42, -1.58), (-3.50, y + 1.40, -1.56), .016, 'mt#8a8c90', n=6); k.cyl((-3.48, y, -1.56), (-3.48, y + 1.42, -1.56), .018, 'mt#8a8c90', n=6)
    for x, w, h, c in ((-3.18, .56, .62, '#e8b7ae'), (-2.72, .34, .5, '#22242a')): k.sheet(lambda u, v, x=x, w=w, h=h: np.array([x + (u - .5) * w, y + 1.425 - h * abs(v - .5) * 2, -1.575 + (.03 + .012 * np.sin(u * 11)) * np.sign(v - .5) * np.clip(abs(v - .5) * 8, 0, 1)]), 8, 10, 'rag' + c, two=True, lm=0)
    with k.at(-2.68, y, -2.06, ry=4): import_basin(k)
    for i, (x, z, r, h, p) in enumerate(((-3.20, -1.28, .16, .22, 'fine'), (-3.22, -2.30, .16, .22, 'long'), (-3.48, -2.28, .15, .2, 'broad'), (-3.36, -2.58, .17, .24, 'fine'), (-3.78, -2.58, .19, .24, 'long'), (-4.12, -2.40, .14, .2, 'fine'))): pot(k, x, z, r, h, ('mt#b9b2a4', 'mt#a5694a', 'mt#8f8a80')[i % 3], y, p, 520 + i, .28 + .12 * (i % 3))
    up(k, -5.30, -2.80, -3.12, -.24, y + .015, 'yardcon#fff6e8', 14); k.box(-5.14, y, -2.18, -4.57, y + .035, -1.80, 'mt#9aa0a2', r=.006, lm=0); k.box(-5.10, y + .035, -2.0, -4.61, y + .037, -1.98, 'mt#5f6466', lm=0)
def import_basin(k):
    """a white enamelled tub on a low stand, dark water in it"""
    k.box(-.20, .30, -.29, .20, .52, .29, 'gl#e8eae8', r=.03, skip='Y'); k.box(-.21, .50, -.30, -.155, .525, .30, 'gl#eef0ee', r=.008); k.box(.155, .50, -.30, .21, .525, .30, 'gl#eef0ee', r=.008); k.box(-.21, .50, -.30, .21, .525, -.25, 'gl#eef0ee', r=.008); k.box(-.21, .50, .25, .21, .525, .30, 'gl#eef0ee', r=.008); k.box(-.16, .42, -.26, .16, .43, .26, 'gl#1b2024', lm=0); [k.box(x, 0, z, x + .03, .31, z + .03, 'mt#7a756a', lm=0) for x in (-.17, .14) for z in (-.26, .23)]
def leanto(k):
    """south of the shed, against the block: the kitchen the ground floor built on, its flat roof level with the shed's rim, brown grating hung from its edge; between it and the tank a white foam box with soil in it, a blue umbrella"""
    y = G0; X, Z0_, Z1_, R = -1.335, SZ1 + .07, 3.84, -10.35
    with k.light(12): k.box(X, R - .12, Z0_, -.30, R - .002, Z1_, 'concrete#b5afa3', r=.006); flat_(k, 'lean', [(X, Z0_), (-.30, Z0_), (-.30, Z1_), (X, Z1_)], R, 14); k.box(X + .10, y, Z0_, -.30, R - .12, Z1_ - .05, 'greywash#c2b8a4', skip='yY', lm=8)
    [k.box(X + .005, R - 1.05, z, X + .03, R - .12, z + .022, 'mt#6a4f3c', lm=0) for z in np.arange(Z0_ + .02, Z1_ - .02, .075)]; [k.box(X, R - h, Z0_, X + .035, R - h + .035, Z1_, 'mt#5d4434', lm=0) for h in (1.05, .60, .18)]
    k.box(X + .07, y + .02, 1.05, X + .10, y + 1.92, 1.80, 'pl#5d6a5e', lm=8); [k.box(*q, 'mt#4a5248', lm=0) for q in ((X + .055, y, 1.0, X + .10, y + 1.97, 1.05), (X + .055, y, 1.80, X + .10, y + 1.97, 1.85), (X + .055, y + 1.92, 1.0, X + .10, y + 1.97, 1.85))]; k.box(X + .08, y + .95, 2.35, X + .10, y + 1.75, 3.35, 'gl#241f1b', lm=4); [k.box(X + .06, y + .93, z, X + .08, y + 1.77, z + .018, 'mt#8a8378', lm=0) for z in np.arange(2.35, 3.36, .125)]
    k.box(-2.34, y, .52, -1.40, y + .40, .82, 'pl#dedcd4', r=.012, lm=10); k.box(-2.30, y + .30, .56, -1.44, y + .405, .78, 'mt#cfc8bc', lm=8)
    with k.at(-2.30, y + .30, 1.28, rx=62, rz=20):
        a = np.linspace(0, 2 * np.pi, 9); h_ = lambda q: -.30 * q ** 1.6
        for i in range(8):
            for q0, q1, c in ((0, .55, '#4f6aa8'), (.55, .88, '#4763a2'), (.88, 1., '#d9dde4')): P = [(.46 * q * np.cos(t), h_(q), .46 * q * np.sin(t)) for q, t in ((q0, a[i]), (q1, a[i]), (q1, a[i + 1]), (q0, a[i + 1]))][(1 if q0 == 0 else 0):]; skin(k, P, None, (0, 30, 0), 'rag' + c, lm=0)
        k.cyl((0, -.62, 0), (0, .05, 0), .008, 'me#8f9196', n=5)
    with k.at(-1.10, y, 7.02): k.cyl((0, 0, 0), (0, .52, 0), .13, 'mt#a58a72', n=14); k.disc(.125, .521, 'mt#c9a88a', 14)
    k.box(-1.88, y, 6.44, -1.36, y + .02, 6.74, 'mt#6a665c', lm=0); [k.box(-1.86 + i * .10, y + .02, 6.46, -1.82 + i * .10, y + .024, 6.72, 'mt#2a2826', lm=0) for i in range(5)]; k.solid((X, G0, Z0_), (-.30, R, Z1_)); k.solid((-2.42, G0, .50), (X, G0 + .5, .84))
def tank2(k):
    """the estate's water tank: a slab 1.15 m high with a cut corner, its hatches, a sheet spread to dry"""
    S = [(-5.18, -.21), (-2.56, -.24), (-2.53, 8.70), (-4.20, 8.70), (-5.24, 7.02)]; y = G0 + 1.15; c = np.mean(S, 0)
    for i in range(5): a, b = np.array(S[i]), np.array(S[(i + 1) % 5]); skin(k, [P2(a, G0), P2(b, G0), P2(b, y), P2(a, y)], None, P2((a + b) / 2 + ((a + b) / 2 - c) * 9, y), 'oldcement#a9a292', 14)
    flat_(k, 'tank', S, y, 16); lid(k, 'tank', -4.98, 2.46, -4.17, 3.14, y, .045); lid(k, 'tank', -3.17, 2.10, -2.66, 2.62, y, .05, 'mt#6a5140'); lid(k, 'tank', -5.13, 5.29, -4.48, 6.12, y, .05)
    k.net(np.array([[[-3.37 + .84 * u + .02 * np.sin(v * 8), y + .010 + .010 * abs(np.sin(u * 9 + v * 13)), 6.52 + 1.46 * v + .03 * np.sin(u * 6)] for u in np.linspace(0, 1, 9)][::-1] for v in np.linspace(0, 1, 13)]), 'rag#e4e3df', two=True)
    for q in ((-5.28, -.2, -2.57, 6.9), (-4.9, 6.9, -2.57, 7.7), (-4.4, 7.7, -2.57, 8.62)): k.solid((q[0], G0, q[1]), (q[2], y, q[3]))
# ─────────────────────────────────────────────── the old wall, and what is behind it
W1 = [(-8.44, -11.4), (-8.44, -6.0), (-8.38, -.6), (-8.02, 1.3), (-7.71, 3.2), (-7.55, 4.3), (-7.27, 5.8), (-6.74, 7.45), (-6.08, 9.1), (-5.35, 10.6), (-4.6, 11.9)]
def westwall(k):
    Q_ = thick(k, W1[:3], G0, G0 + 1.86, .22, OLD, 'oldcement#a8a294', 14, -1); Q_ = thick(k, W1[2:], G0, G0 + 1.52, .46, 'oldwall#b59d78', 'oldwall#8a745a', 12, -1)
    rng = np.random.default_rng(31)                                                                       # damp and broken plaster, brick showing
    for i in range(26): z = rng.uniform(-10.8, 5.2); x = np.interp(z, [p[1] for p in W1[:6]], [p[0] for p in W1[:6]]) + .012; y = G0 + rng.uniform(.05, .9); w_, h_ = rng.uniform(.2, .7), rng.uniform(.10, .34); k.quad((x, y, z + w_), (x, y, z), (x, y + h_, z + .04), (x, y + h_ * .8, z + w_ - .05), ('oldwall#8f6a4c', 'oldwall#7d7466', 'oldwall#a08a68')[i % 3], lm=0)
    for i, z in enumerate((-10.4, -8.6, -6.9, -5.05, -3.3, -1.7)): k.box(-8.56, G0 + 1.8, z - .02, -8.52, G0 + 2.52 + .05 * (i % 2), z + .02, 'mt#4a3f38', lm=0)
    for h in (2.06, 2.28, 2.46): wire(k, (-8.54, G0 + h, -11.3), (-8.54, G0 + h, -1.7), .05, .008); wire(k, (-8.54, G0 + h, -1.7), (-7.6, G0 + h + .1, 7.0), .12, .008)
    # planks and a post fallen against it, the earth and dead wood behind it in the south
    for a, b, r in (((-7.86, G0 + .2, 2.2), (-8.62, G0 + 2.05, 3.55), .055), ((-8.0, G0 + 1.46, 2.9), (-9.6, G0 + 1.62, 2.2), .05), ((-8.3, G0 + 1.5, 3.3), (-11.2, G0 + 1.0, 4.6), .07), ((-8.4, G0 + 1.4, 2.6), (-11.0, G0 + .9, 3.7), .06)): k.cyl(a, b, r, 'bark', n=7, lm=0)
    skin(k, [(-14.2, G0 + .72, 1.7), (-14.2, G0 + .72, 13), (-4.95, G0 + .72, 13), (-6.45, G0 + .72, 9.2), (-7.65, G0 + .72, 5.8), (-8.3, G0 + .72, 1.7)], None, (-11, 40, 6), 'mt#4a4034', 4)
    for q in ((-8.75, -11.5, -8.22, 0.), (-8.6, 0., -7.9, 1.8), (-8.4, 1.8, -7.6, 4.3), (-8.1, 4.3, -7.2, 5.9), (-7.7, 5.9, -6.7, 7.5), (-7.2, 7.5, -6.0, 9.2), (-6.5, 9.2, -5.3, 10.7), (-5.8, 10.7, -4.5, 12.0)): k.solid((q[0], G0, q[1]), (q[2], G0 + 1.8, q[3]))
    # its foot: ferns, two white bowls, pots, what seeds itself
    for i, (x, z, r, h, c, p) in enumerate(((-8.20, -1.55, .14, .16, 'mt#e2ded2', None), (-8.18, -2.35, .19, .16, 'mt#e6e3d8', 'fine'), (-8.20, -2.82, .18, .15, 'mt#e6e3d8', None), (-8.18, -5.22, .16, .22, 'mt#7a4a4a', 'broad'), (-8.16, -5.65, .15, .2, 'mt#b9b2a4', 'long'))): pot(k, x, z, r, h, c, G0, p, 540 + i, .3)
    bush(k, -8.36, -4.7, -7.95, -3.1, G0, .75, 150, 'fine', .5, 545, tint='#cfe0b4'); bush(k, -8.38, -1.4, -7.98, -.5, G0, .8, 80, 'broad', .4, 546, tint='#d8e6bc'); bush(k, -8.38, -9.4, -8.0, -6.0, G0, .55, 120, 'broad', .4, 547, tint='#cfe0b4'); hang(k, (-8.40, -9.6), (-8.40, -5.6), G0 + .9, G0 + 2.0, 190, (1, 0), 'broad', .42, 548)
def neighbour(k):
    """the plot behind the wall, its corners found from the fifth floor's hall and the lower landing at once (yd/tri2.py): a room with a pale flat roof that hangs over its door, a cemented court, two low slabs, a shed with a rimmed roof and ribs, ribbed iron behind it"""
    f = G0 + .08; up(k, -13.6, -9.4, -8.66, -1.2, f, 'yardcon#fffaf2', 5); up(k, -13.7, -14.8, -8.66, -9.4, f, 'yardcon#d8d2c8', 4)
    R = [(-9.0, -2.44), (-11.5, -1.85), (-10.73, 1.87), (-8.62, 1.19)]; slabbox(k, R, -10.14, -10.004, 'oldcement#cfcabc', 'concrete#dcd8cc', 6); flat_(k, 'room', R, -10.0); dn(k, -11.4, -2.2, -9.0, -1.2, -10.145, 'greywash#a59d8e', 4)
    slabbox(k, [(-8.99, -1.76), (-11.08, -1.28), (-10.60, 1.78), (-8.75, 1.14)], G0, -10.14, 'oldwall#7a674e', 'mt#6a6256', 9); q = np.array([(-8.98, -1.78), (-11.09, -1.295)]); T = (q[1] - q[0]) / np.linalg.norm(q[1] - q[0]); o = np.array([T[1], -T[0]]); o = o if o[1] < 0 else -o; L = np.linalg.norm(q[1] - q[0])
    from lane34 import frame
    with frame(k, q[0], T, o): k.quad((0, G0, .005), (L, G0, .005), (L, -10.14, .005), (0, -10.14, .005), 'stucco#d6a443', lm=10, two=True); k.quad((0, G0, .009), (L, G0, .009), (L, G0 + .5, .009), (0, G0 + .5, .009), 'stucco#d9c9a0', lm=6, two=True); k.box(.93, f, .0, 1.80, f + 2.02, .05, 'greywash#4e2a22', r=.006, grain='y', lm=16); [k.box(.96 + i * .205, f + .03, .05, 1.14 + i * .205, f + 1.98, .062, 'greywash#5a3228', r=.004, grain='y', lm=0) for i in range(4)]; [k.box(*b, 'greywash#6a4030', lm=0) for b in ((.88, f, 0, .94, f + 2.08, .075), (1.79, f, 0, 1.85, f + 2.08, .075), (.88, f + 2.02, 0, 1.85, f + 2.08, .075))]
    thick(k, [(-8.36, 1.28), (-10.78, 2.04)], G0, -9.94, .30, 'oldwall#8a7a60', 'mt#7d7565', 8, 1); cap(k, P2((-11.52, -1.80), -10.0), P2((-10.76, 1.84), -10.0), .11, .10, 'oldcement#7f7a70')
    S = [(-11.05, -1.88), (-13.05, -9.33), (-17.65, -8.4), (-16.4, -.65)]; slabbox(k, S, G0 - .4, -12.504, 'oldwall#5f594e', 'concrete#8b8882', 6); flat_(k, 'slab', S, -12.5, 10); S2 = [(-17.07, .2), (-16.4, 3.75), (-13.4, 3.15), (-14.1, -.62)]; slabbox(k, S2, G0 - .4, -12.404, 'oldwall#5f594e', 'concrete#7f7c76', 4); flat_(k, 'slab2', S2, -12.4, 8)
    k.box(-17.25, G0, -.47, -16.81, -12.17, -.05, 'mt#9a6a52', lm=6); [k.box(-17.26, G0 + .15 + i * .22, -.48, -16.80, G0 + .17 + i * .22, -.04, 'mt#c9b8a4', lm=0) for i in range(5)]
    k.cyl((-11.89, -12.5, -5.44), (-12.07, -9.73, -5.57), .034, 'mt#3f3b36', n=6); k.box(-12.30, -9.75, -5.60, -11.86, -9.70, -5.54, 'mt#d9d4c6', lm=0); T0 = (-12.07, -9.78, -5.57); wire(k, T0, (-17.0, -11.4, -.3), .3, .008); wire(k, T0, (-18.8, -11.7, -5.9), .35, .008); wire(k, T0, (-10.2, -10.0, -2.16), .12, .008); wire(k, T0, (-14.0, -10.9, -13.4), .3, .008)
    P = np.array([(-12.95, -4.55), (-13.62, -4.98)]); k.sheet(lambda u, v: np.array([P[0, 0] + (P[1, 0] - P[0, 0]) * u + .03 * np.sin(v * 5), -10.52 - 1.15 * (1 - v) - .10 * u, P[0, 1] + (P[1, 1] - P[0, 1]) * u + .04 * np.sin(u * 7 + v * 3)]), 7, 9, 'rag#e6ddcf', two=True, lm=0)
    k.sheet(lambda u, v: np.array([-14.5 - .62 * u + .05 * np.sin(v * 6), -10.44 - 1.05 * (1 - v) - .05 * u, -5.62 + .07 * np.sin(u * 9 + v * 4)]), 9, 8, 'rag#d9b45e', two=True, lm=0)
    # behind the slabs: a low terrace wall with pots on it, the strip of garden and its long wall
    skin(k, [(-24.6, G0 + .3, -14), (-16.4, G0 + .3, -14), (-16.4, G0 + .3, 5), (-24.6, G0 + .3, 5)], None, (-18, 40, -4), 'mt#4f4a38', 2); thick(k, [(-18.95, -8.6), (-17.55, .2)], G0, -12.28, .22, 'oldwall#6f675a', 'oldcement#8f8b80', 6, 1); thick(k, [(-21.2, -9.5), (-20.2, -.3), (-19.7, 4.6)], G0, -12.0, .2, 'oldwall#b5a27c', 'oldcement#8f8b80', 5, 1)
    for x, z, c, p in ((-18.55, -7.05, 'mt#e6e3da', 'long'), (-18.4, -6.15, 'mt#8a8478', 'long'), (-18.2, -4.6, 'mt#a5694a', 'broad')): pot(k, x, z, .16, .24, c, -12.28, p, int(-z * 10) + 900, .5)
    # the shed to the north: its roof sunk within a rim, two ribs, a hose; cream front with a barred window under the overhang, a whitewashed side
    S = [(-12.95, -10.17), (-18.75, -8.95), (-19.4, -12.7), (-13.6, -13.9)]; slabbox(k, S, -11.14, -10.984, 'oldcement#8a857a', 'concrete#8f8c86', 6); flat_(k, 'nwshed', S, -10.98, 10); c = np.mean(S, 0); [cap(k, P2(np.array(S[i]) + (c - S[i]) * .025, -10.98), P2(np.array(S[(i + 1) % 4]) + (c - S[(i + 1) % 4]) * .025, -10.98), .24, .15, 'oldcement#a8a49a') for i in range(4)]
    for a, b in (((-16.91, -10.09), (-17.59, -12.96)), ((-15.18, -10.04), (-15.7, -13.21))): cap(k, P2(a, -10.98), P2(b, -10.98), .15, .10, 'oldcement#5f5b54')
    t = np.linspace(-.3, np.pi + .5, 18); k.tube([(-16.4 + 2.1 * np.cos(a) * .9, -10.80 + .05 * np.sin(a * 3), -11.6 + 1.25 * np.sin(a) * (1 if a < 2 else .8)) for a in t], .02, 'mt#5fa08c', n=5); k.cyl((-18.6, -10.88, -10.3), (-17.2, -10.86, -9.3), .022, 'mt#b9bcc0', n=5)
    W_ = [(-13.42, -10.42), (-18.55, -9.32), (-19.1, -12.5), (-13.98, -13.6)]; slabbox(k, W_, G0, -11.14, 'stucco#d9cba4', 'mt#6a6256', 7); a, b = np.array(W_[1]), np.array(W_[0]); T = (b - a) / np.linalg.norm(b - a); o = np.array([-T[1], T[0]]); o = o if o[1] > 0 else -o
    with frame(k, a, T, o): k.quad((0, G0, .01), (np.linalg.norm(b - a), G0, .01), (np.linalg.norm(b - a), -11.14, .01), (0, -11.14, .01), 'greywash#d6e0e8', lm=8, two=True)
    a, b = np.array(W_[0]), np.array(W_[3]); T = (b - a) / np.linalg.norm(b - a); o = np.array([-T[1], T[0]]); o = o if o[0] > 0 else -o
    with frame(k, a, T, o): k.box(1.18, -12.45, -.02, 2.06, -11.48, .012, 'gl#24282a', lm=0); [k.box(x, -12.45, .01, x + .02, -11.48, .03, 'mt#5a4a3c', lm=0) for x in np.linspace(1.2, 2.02, 6)]; k.quad((0, G0, .012), (3.2, G0, .012), (3.2, G0 + .75, .012), (0, G0 + .75, .012), 'oldwall#7f786a', lm=5, two=True)
    skin(k, [P2(p, -10.86) for p in ((-13.55, -13.95), (-19.4, -12.74), (-19.8, -14.7), (-13.95, -15.9))], None, (-16, 40, -14), 'tin#5f8790', 6)
    lay_old(k)
def lay_old(k):
    """the long low house at the big block's foot, as the film has it from the landing"""
    with k.at(m=MY):
        lay(k, 'Back', [(-24.4, -9.4, -12.9), (-20.4, -9.4, -12.9), (-20.4, -9.4, 2.2), (-24.4, -9.4, 2.2)], 5); skin(k, [(-20.4, -9.4, -13), (-20.4, -9.4, 2.2), (-20.2, -10.1, 2.2), (-20.2, -10.1, -13)], None, (0, -9, -5), 'tin#6a3f42', lm=5); skin(k, [(-20.9, GS, -13), (-20.9, GS, 2.2), (-20.9, -9.4, 2.2), (-20.9, -9.4, -13)], None, (0, -9, -5), 'stucco#8a8f86', lm=4); [k.box(-20.93, GS + .9, z, -20.86, GS + 2.0, z + 1.1, 'gl#2a2b29', lm=0) for z in (-11.6, -8.4, -5.0, -1.6)]
def northend(k):
    """the yard's north end, under the wing: a low wall with a dark strip behind it, the dead trunk that the creeper climbs to the third floor's sheets, its canopy over the old wall's end, bushes by the hall's steps"""
    thick(k, [(-8.4, -12.16), (-5.35, -12.26)], G0, G0 + .92, .16, 'oldwall#9a9080', 'oldcement#a39d90', 10, 1); up(k, -8.65, -14.8, -5.3, -12.3, G0 + .03, 'yardcon#a8a298', 4); up(k, -5.3, -13.45, -4.09, -12.2, G0 + .02, 'yardcon#c8c2b8', 4)
    k.tube([(-6.18, G0, -12.02), (-6.22, G0 + 1.7, -12.05), (-6.33, G0 + 3.6, -12.10), (-6.48, G0 + 5.4, -12.14), (-6.5, G0 + 6.0, -12.13)], [.15, .135, .12, .11, .07], 'bark', n=9); [k.tube([(-6.42, G0 + h, -12.12), (-6.42 + a, G0 + h + .5, -12.12 + b)], [.05, .02], 'bark', n=5, lm=0) for h, a, b in ((4.6, -.7, .3), (5.1, .4, .35), (5.3, -.5, -.3))]
    V = '#d3e2ac'; bush(k, -7.3, -12.6, -5.8, -11.4, G0 + 4.6, 1.5, 420, 'vine', .5, 551, tint=V); bush(k, -9.6, -12.4, -7.75, -9.9, G0 + 4.4, 1.2, 800, 'vine', .46, 552, tint='#b4c896'); hang(k, (-7.7, -12.2), (-7.75, -11.0), G0 + 2.6, G0 + 5.0, 190, (1, 0), 'vine', .42, 553, tint=V); hang(k, (-7.3, -11.7), (-5.95, -11.7), G0 + 3.0, G0 + 5.4, 260, (0, 1), 'vine', .44, 554, tint=V)
    bush(k, -9.0, -11.9, -7.3, -10.9, G0, 1.1, 140, 'broad', .5, 556, tint='#bccf9e'); bush(k, -6.9, -12.1, -5.25, -11.45, G0, 1.25, 330, 'broad', .42, 555, tint='#c4dca4'); bush(k, -5.5, -12.15, -4.6, -11.7, G0, .9, 130, 'fine', .5, 557, tint='#c9dfa8')
    [k.box(*q, lm=0) for q in ((-7.6, G0, -13.2, -7.1, G0 + .55, -12.7, 'mt#6a5a48'), (-6.6, G0, -13.3, -5.9, G0 + .35, -12.9, 'mt#4a4a4c'))]; k.solid((-8.65, G0, -16), (-4.2, G0 + 3, -12.12)); k.solid((-6.36, G0, -12.2), (-6.02, G0 + 3, -11.86)); k.solid((-6.9, G0, -12.2), (-4.6, G0 + 1, -11.5))
def planter(k):
    """along the stair tower's west foot: a low kerb and what grows behind it"""
    k.box(-5.28, G0, -10.3, -5.16, G0 + .20, -4.2, 'oldcement#aaa496', r=.008, lm=12); up(k, -5.16, -10.3, -4.12, -4.2, G0 + .12, 'mt#4f4636', 5); up(k, -5.28, -4.2, -4.12, -2.8, G0 + .10, 'oldcement#c4bdae', 8); bush(k, -5.2, -5.6, -4.3, -4.3, G0 + .1, 1.0, 190, 'broad', .5, 561, tint='#cfe0b4'); bush(k, -5.2, -10.1, -4.3, -6.0, G0 + .1, .95, 420, 'fine', .55, 562, tint='#c9dab0'); bush(k, -5.1, -9.0, -4.4, -7.4, G0 + .3, 1.3, 90, 'broad', .5, 563, tint='#d8e6bc'); k.solid((-5.3, G0, -10.3), (-4.1, G0 + .9, -4.2))
def trees(k):
    """the mango over the lane's bend, the pale tree at the villa's corner, the broad-leaved one in the neighbour's court, what fills the wild corner behind the wall"""
    with k.at(m=MY):
        g_ = GS; tree(k, -5.75, 10.1, g_, 10.5, 4.3, 3000, 'long', .80, 81, .2, (-.5, -.6), 16, tint='#ccd3c2', bare=.38); fr = np.random.default_rng(83); [k.ball(-6.15 + 4.0 * d[0], GS + 7.35 + 2.75 * d[1], 9.6 + 4.0 * d[2], .055, 'cl' + ('#b9bd6a', '#a8b35c', '#c9c27c')[j % 3], 5, 4) for j, d in enumerate(nrm(fr.normal(0, 1, (170, 3)) + [-.25, .1, -.55]))]; tree(k, -3.3, 12.0, g_, 8.8, 1.5, 620, 'broad', .62, 83, .09, (.1, .1), 7, tint='#e6eec0', bare=.42); tree(k, -9.6, 10.2, g_, 7.6, 2.6, 620, 'long', .9, 82, .13, (.2, -.4), 7, tint='#ccd3c2', bare=.36)
    tree(k, -19.3, -7.0, G0, 6.4, 2.25, 1000, 'fine', .60, 75, .13, (.45, .1), 10, tint='#d6e6c6', bare=.3); bush(k, -19.6, -2.8, -17.6, 3.4, G0 + .5, 1.7, 420, 'broad', .55, 77, tint='#cfe0bc'); bush(k, -20.6, -8.8, -18.9, -3.0, G0 + .4, 1.3, 260, 'broad', .5, 79, tint='#cfe0bc'); bush(k, -23.8, -12.0, -20.8, -8.2, G0, 1.9, 200, 'fine', .7, 78, tint='#d6e6c6')
    tree(k, -9.55, -8.05, G0, 4.15, 1.75, 560, 'long', .74, 84, .08, (.1, 0), 9, tint='#dcebb8', bare=.34); bush(k, -9.2, -8.9, -7.9, -6.9, G0 + .7, 1.3, 150, 'long', .7, 85, tint='#d3e4ae'); tree(k, -8.16, -5.95, G0, 2.6, .5, 84, 'broad', .5, 86, .03, (.05, 0), 5, tint='#f0f2a4', bare=.45)
    bush(k, -13.0, 5.6, -8.0, 11.6, G0 + .5, 3.6, 1250, 'broad', .8, 88, tint='#c6d9a0'); bush(k, -12.6, 2.9, -8.8, 6.2, G0 + .6, 2.5, 620, 'broad', .7, 89, tint='#d3e4ae'); bush(k, -10.4, 7.6, -7.6, 10.4, G0 + .6, 2.9, 420, 'broad', .8, 90, tint='#d8e8b0'); [palm_(k, *q) for q in ((-10.8, 3.95, 2.6, 571), (-9.7, 3.3, 1.2, 572))]; bush(k, -8.6, 5.8, -7.4, 9.4, G0 + 1.2, 1.4, 240, 'broad', .6, 573, tint='#cfe0a4')
def palm_(k, x, z, h, seed): palm(k, x, z, G0 + .7, h, 9, .95, seed)
def bikes2(k):
    """where every motorbike stood on that afternoon"""
    for q in ((-7.83, -.45, 92, '#e4e4e0', 'vespa'), (-5.88, -1.55, 88, '#7a2a2a', 'wave'), (-8.02, -6.6, 84, '#1c1e22', 'vespa'), (-7.92, -9.9, 86, '#c9c2b4', 'vespa'), (-5.86, -5.45, 80, '#20242a', 'wave'), (-6.0, -8.1, 88, '#c9ccd0', 'vespa'), (-.92, 8.15, 262, '#16181c', 'wave'), (-1.70, 4.62, 264, '#141518', 'wave')): bike(k, *q)
    bike(k, -2.10, 5.15, 268, '#a02020', 'wave', '#dcdad6'); bike(k, -2.02, 2.95, 250, '#9c1f1f', 'wave', '#d3d2ce')
    for x, z, ry, c, kd in ((26.05, -9.4, 95, '#23262c', 'wave'), (19.55, -2.9, 100, '#30343a', 'wave'), (26.6, 11.0, 60, '#30343a', 'wave'), (20.45, 16.4, 84, '#9aa0a6', 'vespa')):
        with k.at(x, -13.28, z, ry=ry): moto(k, c, kd)
def tarp(k):
    """the blue tarpaulin at the bend, tied to the villa's wall, motorbikes under it"""
    with k.at(m=MY):
        f0, f1, b0, b1, ap = np.array([-2.55, -10.72, 11.35]), np.array([.55, -10.75, 11.2]), np.array([-2.15, -10.0, 12.95]), np.array([.7, -10.1, 12.8]), np.array([-.6, -9.55, 12.4]); m = np.array([-1.0, -10.55, 11.25]); u = (0, 40, 12)
        for q in ((f0, m, ap), (m, f1, ap), (f1, b1, ap), (b1, b0, ap), (b0, f0, ap)): skin(k, list(q), None, u, 'cl#2f74c9', lm=14); skin(k, [p - np.array([0, .012, 0]) for p in q], None, (0, -40, 12), 'cl#2a63a8', lm=6)
        k.cyl(tuple(f0), tuple(m), .018, 'mt#b5502f', n=5); k.cyl(tuple(m), tuple(f1), .018, 'mt#b5502f', n=5); [k.cyl((p[0], GS, p[2]), tuple(p), .02, 'mt#8a8c90', n=5) for p in (f0, f1)]
        for x, z, ry, c in ((-1.95, 12.55, 95, '#23262c'), (-1.25, 12.55, 88, '#8e2430'), (-.5, 12.55, 92, '#1c2230'), (.2, 12.45, 86, '#c9ccd0')):
            with k.at(x, GS, z, ry=ry): moto(k, c, 'wave' if c != '#c9ccd0' else 'vespa')
def yardground(k):
    with k.light(8):
        for z0, z1 in ((-11.8, -6.4), (-6.4, -.2), (-.2, 7.0), (7.0, 15.2)): skin(k, [(-8.5, G0, z0), (-.30, G0, z0), (-.30, G0, z1), (-8.5, G0, z1)], None, (-4, 40, 0), 'yardcon')
        skin(k, [(-.30, G0, 6.1), (9.9, G0, 6.1), (9.9, G0, 13.6), (-.30, G0, 14.3)], None, (5, 40, 5), 'yardcon'); skin(k, [(9.9, G0, 5.4), (18.7, G0, 5.4), (18.7, G0, 11.4), (9.9, G0, 13.6)], None, (15, 40, 5), 'yardcon')
# ─────────────────────────────────────────────── the lane from the gate to the yard
def lane(k):
    """lane 32 as one sees it through the gate: along number 34's wall a row of motorbikes under orange sheets, a bench; across from them more motorbikes, the leaning tree, the tea stall against the block's corner"""
    y = G0; r = np.random.default_rng(41); zw = lambda x: np.interp(x, (4., 11.4, 15., 18.95), (10.75, 9.95, 9.55, 9.75)) - .02
    C = ('#1c1e22', '#8a1c1c', '#23262c', '#9aa0a6', '#1b2a44', '#7a1c22', '#30343a', '#c9ccd0', '#16181c', '#5a1a1c')
    for i, x in enumerate((17.05, 16.28, 15.55, 14.75, 13.95, 13.2, 12.3, 11.5, 10.6, 9.75, 8.7, 7.8)):
        bike(k, x + r.uniform(-.06, .06), zw(x) - .98 + r.uniform(-.06, .10), -90 - 14 + r.uniform(-5, 5), C[i % 10], 'vespa' if i in (3, 7, 10) else 'wave')
    for i, (x, z, ry) in enumerate(((17.2, 6.25, 118), (16.45, 6.30, 114), (15.72, 6.28, 120), (15.02, 6.20, 112), (10.95, 7.25, 100))[:4]): bike(k, x, z, ry, C[(i * 3 + 2) % 10], 'wave')
    # the orange sheets on their poles: the nearer one low, the further one drawn up to the tree's side; their undersides, the hem that hangs
    for P in (((17.75, 2.30, 9.62), (17.45, 2.42, 7.55), (13.3, 2.62, 7.30), (13.1, 2.36, 9.62)), ((13.5, 2.62, 9.66), (13.6, 2.86, 7.25), (9.3, 3.35, 6.95), (9.2, 2.55, 9.98))):
        a, b, c, d = (np.array([p[0], y + p[1], p[2]]) for p in P); f = lambda u, v, a=a, b=b, c=c, d=d: ((1 - u)[..., None] * ((1 - v)[..., None] * a + v[..., None] * b) + u[..., None] * ((1 - v)[..., None] * d + v[..., None] * c)) - np.array([0, 1., 0]) * (.34 * np.sin(np.pi * u) * np.sin(np.pi * v) + .03 * np.sin(u * 13 + v * 5) + .02 * np.sin(v * 17))[..., None]
        u, v = np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 9)); G_ = f(u, v); n0 = np.cross(G_[4, 8] - G_[4, 7], G_[5, 7] - G_[4, 7])[1]; k.net(G_ if n0 > 0 else G_[:, ::-1], 'sunsheet#d8653a', lm=12, two=False)
        [wire(k, tuple(p), tuple(q), .05, .007, mat='mt#c9c4b4') for p, q in ((b, (18.3, y + 3.0, 5.6)), (c, (14.3, y + 2.75, 6.62)))] if a[0] > 15 else [wire(k, tuple(p), tuple(q), .04, .007, mat='mt#c9c4b4') for p, q in ((b, (14.36, y + 2.95, 6.82)), (c, (9.25, y + 3.75, 6.37)))]
        for p, q in ((a, b), (b, c), (c, d)): wire(k, tuple(p), tuple(q), .04, .006, mat='mt#c9c4b4')
    k.box(8.9, y + .40, 8.05, 9.12, y + .44, 9.25, 'greywash#7a5a40', r=.006, lm=12); [k.box(8.94, y, z, 9.08, y + .40, z + .05, 'greywash#6a4c36', lm=0) for z in (8.15, 9.1)]
    # the leaning tree with feathery leaves: its foot by the garden's edge, its trunk over the lane, the crown from the gate to the block
    T_ = [(14.2, y - .05, 6.05), (14.22, y + 1.3, 6.22), (14.38, y + 2.7, 6.75), (14.75, y + 4.1, 7.55), (15.1, y + 5.3, 8.2)]; k.tube(T_, [.20, .17, .15, .12, .09], 'bark', n=10); q = np.array(T_[2])
    for e, w in (((13.0, y + 5.2, 6.6), .08), ((16.4, y + 5.6, 7.0), .08), ((14.3, y + 6.2, 9.2), .07), ((12.6, y + 6.3, 8.0), .06), ((16.6, y + 6.4, 8.8), .06)): e = np.array(e); m = (q + e) / 2 + [0, .35, 0]; k.tube([tuple(q), tuple(m), tuple(e)], [.10, w, .035], 'bark', n=7)
    bush(k, 11.6, 5.7, 17.8, 10.2, y + 4.5, 2.5, 1500, 'fine', .78, 581, tint='#dcebb0'); bush(k, 12.9, 4.6, 17.2, 7.2, y + 3.6, 1.9, 420, 'fine', .7, 582, tint='#d3e2b0'); k.solid((13.95, y, 5.85), (14.48, y + 2.2, 6.4))
    r_ = np.random.default_rng(12); [k.ball(14.8 + 1.8 * r_.normal(), y + r_.uniform(5.2, 6.8), 7.6 + 1.6 * r_.normal(), .05, 'cl#d9688f', 5, 3) for _ in range(34)]
    # the tea stall at the block's corner: boards of brown ply on a frame, corrugated sheet over it, a white canvas let down, blue plastic chairs, a low table with glasses
    x0, x1, z0, z1, B_ = 11.72, 13.72, 4.70, 6.15, 'greywash#b8773a'; k.box(x0, y, z0, x1, y + 2.1, z0 + .03, B_, lm=12); k.box(x0, y, z0, x0 + .03, y + 2.1, z1, B_, lm=12); k.box(x1 - .03, y, z0, x1, y + 2.0, z1 - .55, B_, lm=12); k.box(x0 + .05, y, z1 - .52, x1 - .75, y + .88, z1 - .05, B_, lm=14); k.box(x0 + .03, y + .88, z1 - .56, x1 - .72, y + .92, z1 - .01, 'greywash#8a5a30', r=.005, lm=14)
    [k.box(x, y, z, x + .06, y + 2.35, z + .06, 'greywash#6a4c36', lm=0) for x in (x0, x1 - .06) for z in (z0, z1 - .06)]; q = [(x0 - .15, y + 2.62, z0 - .1), (x1 + .25, y + 2.62, z0 - .1), (x1 + .25, y + 2.18, z1 + .75), (x0 - .15, y + 2.18, z1 + .75)]; skin(k, q, None, (12, 40, 5), 'tin#8f8a80', 10); skin(k, [np.array(p) - [0, .015, 0] for p in q], None, (12, -40, 5), 'mt#4f4a42', 6)
    k.sheet(lambda u, v: np.array([x1 + .22 - .02 * np.sin(v * 9), y + 2.2 - 1.05 * (1 - v), z1 + .72 - 1.5 * u + .05 * np.sin(u * 8 + v * 3)]), 9, 6, 'rag#dedbd2', two=True, lm=0); k.cyl((x1 + .22, y + 1.15, z1 + .75), (x1 + .22, y + 1.15, z1 - .8), .02, 'mt#9aa08a', n=6); k.solid((x0 - .05, y, z0), (x1, y + 2.4, z1))
    for x, z, a in ((14.25, 5.45, 160), (14.75, 5.0, 200), (13.0, 6.55, 20)):
        with k.at(x, y, z, ry=a): chairblue(k)
    k.box(13.95, y + .42, 4.75, 14.45, y + .45, 5.15, 'pl#8a2a26', r=.006, lm=8); [k.box(x, y, z, x + .035, y + .42, z + .035, 'pl#8a2a26', lm=0) for x in (13.98, 14.38) for z in (4.78, 5.08)]; [k.cyl((14.05 + i * .11, y + .45, 4.92 + .06 * (i % 2)), (14.05 + i * .11, y + .55, 4.92 + .06 * (i % 2)), .03, 'gl#b9c4b4', n=10) for i in range(4)]; [k.lathe_at(k, *q_) if False else None for q_ in ()]
    with k.at(12.35, y + .92, 5.85): k.lathe([(.07, 0), (.10, .03), (.105, .12), (.05, .17), (.03, .20), (1e-3, .21)], 'gl#7a8a9a', 14)
    [k.cyl((12.6 + i * .10, y + .92, 5.88), (12.6 + i * .10, y + 1.14, 5.88), .036, 'gl#' + c, n=10) for i, c in enumerate(('c8a03a', '8a4a2a', 'd8d2b4'))]
    # the white lamp on its bent arm at the block's corner
    k.tube([(11.68, y + 3.35, 6.36), (11.9, y + 3.75, 6.6), (12.35, y + 3.95, 6.9)], .024, 'pl#e6e8e6', n=7); k.tube([(12.2, y + 3.92, 6.82), (12.75, y + 3.98, 7.1)], [.06, .045], 'pl#e9ebe9', n=9)
def chairblue(k):
    b = 'pl#2f56a8'; k.box(-.21, .40, -.20, .21, .425, .21, b, r=.01); [k.tube([(s * .19, 0, z), (s * .17, .40, z * .85)], [.022, .026], b, n=6) for s in (-1, 1) for z in (-.20, .20)]; [k.box(x - .022, .425, -.235 - .02, x + .022, .80, -.215, b, r=.006, lm=0) for x in np.linspace(-.16, .16, 5)]; k.box(-.20, .76, -.265, .20, .83, -.235, b, r=.012); [k.tube([(s * .20, .425, .16), (s * .22, .62, .12), (s * .21, .64, -.2)], .016, b, n=6) for s in (-1, 1)]; k.solid((-.22, 0, -.26), (.22, .8, .22))
def yard2(k):
    for f in (yardground, shed, foot, leanto, tank2, westwall, neighbour, northend, planter, trees, bikes2, tarp, lane):
        with k.tagged('san ' + f.__name__): f(k)
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); yard2(k); m = k.done(); print(len(m['T']), 'triangles'); t = {}; [t.__setitem__(a, t.get(a, 0) + n) for a, n in k.tags]; print(t)
