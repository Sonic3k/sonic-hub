"""phố Cầu Gỗ, the house behind the shop: a passage beside the shop, a yard open to the sky, the long room, the stair hall, the kitchen, the room upstairs.
Metres; x east, y up, z away from the street; 0, 0, 0: the middle of the long room's front wall, inside, on the floor (its -z is 5° east of north).
What the photographs give: the long room is 3.36 m wide and 8.2 m deep, 3.12 m to its beams, the opening at its back 0.92 m, the front doors 2.53 m wide and 2.1 m high under a row of lights
(solved from two of them with their lenses: solve.py's numbers are kept here); the passage, the yard, the kitchen and the upper floor are drawn from pictures that show pieces of them, their sizes guessed.
A phase: a1995 b1999 c2004 d2008 e2010 f2013 g2018"""
import sys, os; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from flat import *; import plants, things_out as TO; from living import crt, tvset; from kitchen import kdoor, fridge2; import mats; M = mats.M
W, L, H, BE = 1.68, 8.2, 3.32, 3.12; T = .2; PH = ['a1995', 'b1999', 'c2004', 'd2008', 'e2010', 'f2013', 'g2018']
YARD = (-1.9, -3.1, 1.9, -.2); PASS = (-1.9, -9.6, -.82, -3.1); HALL = (-1.68, 8.4, 1.68, 10.3); KIT = (-1.68, 10.5, 1.68, 14.2); UP = 3.45; UH = 6.3; SKY = 9.4
DR = (-1.10, 1.43, 0, 2.63); LEAF = 2.10; OPEN = (-1.49, -.57, 0, 3.12); VENT = (.12, .95, 2.53, 3.10); PIL = (3.65, 4.05, .16)
cut = lambda m, c='#ffffff', r=.5, **k: dict(map=m, color=c, tile=[1, 1], clamp=True, rough=r, two=True, alpha='cut', **k)
pic = lambda m, r=.5, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=r, **k)
M.update(plants.MATS)
M.update({'pt': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), 'lime': dict(map='limewash', nmap='paint_n', color='#ffffff', tile=[2.6, 2.6], rough=.9, nk=.3), 'greyfloor': dict(map='cementgrey', color='#ffffff', tile=[1, 1], rough=.30), 'cream40': dict(map='creamtile40', color='#ffffff', tile=[1.2, 1.2], rough=.15),
 'whitew': dict(map='whitewall', color='#ffffff', tile=[1.2, 1.2], rough=.14), 'figg': dict(map='fig_green', color='#ffffff', tile=[.4, .4], rough=.34), 'figb': dict(map='fig_brown', color='#ffffff', tile=[.4, .4], rough=.34), 'garden': pic('garden', .38), 'lace': pic('lace', .7), 'seatrun': pic('seatrun', .95), 'patch': pic('patch', .95), 'bedcloth': dict(map='bedcloth', color='#ffffff', tile=[1.1, 1.1], rough=.95), 'pearl': dict(map='pearl', color='#ffffff', tile=[.55, .55], rough=.08),
 'doorscroll': cut('doorscroll'), 'transom': cut('transom'), 'balus': cut('balus'), 'balusdark': cut('balusdark'), 'grille': cut('grille'), 'fret': cut('fret', '#6e4a42', .3), 'altarfret': cut('altarfret', '#3a2624', .28), 'flaking': dict(cut('flaking', r=.95), two=False), 'calendar13': pic('calendar13', .4), 'cert': pic('cert', .25), 'collage': pic('collage', .2), 'river': pic('river', .25), 'win98': dict(map='win98', color='#000000', emap='win98', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.15),
 'doorw': dict(map='mahogany', color='#7a5148', tile=[1.2, .6], rough=.28), 'blackw': dict(map='sofa', color='#4a3330', tile=[1.2, .6], rough=.22), 'sofaw': dict(map='sofa', color='#7d544a', tile=[1.2, .6], rough=.24), 'lightw': dict(map='pine', color='#e9b878', tile=[1.2, .6], rough=.35), 'navy': dict(color='#2a3a46', map='cloth', nmap='weave_n', tile=[.3, .3], rough=.95, nk=.5), 'frost': dict(color='#dfe8e6', rough=.35, opacity=.72, two=True, shade=True, thin=.62), 'dull': dict(map='concrete', nmap='concrete_n', color='#c9c4ba', tile=[1.6, 1.6], rough=.95, nk=.7), 'rockw': dict(map='concrete', nmap='concrete_n', color='#7d746a', tile=[.5, .5], rough=.95, nk=1.4)})
ROOFLIGHT = (.25, 8.75, 1.45, 9.95)
PAINT = dict(a1995='pt#ece3c6', b1999='pt#ece3c6', c2004='lime#e6ddc2', d2008='lime#dcd9c0', e2010='pt#eceac4', f2013='pt#eef0ec', g2018='pt#e9ebe6')
new = lambda p: p >= 'f'; stair = lambda p: p >= 'e'
def pq(k, x0, y0, x1, y1, z, mat, lm=None, back=False): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm) if not back else k.quad((x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
# ── the front doors ──
def glassleaf(k, w, h, mat='doorw', t=.042, scroll='doorscroll', g=None):
    """a leaf, hinge at x 0 in the plane z 0: a raised panel below, above it a pane under a bow, iron scrolls before it"""
    s = .085; g0, g1 = g or (.96, h - .11); z = t / 2; b = lambda *q, **o: k.box(*q, mat, r=.004, **o)
    b(0, 0, -z, s, h, z, grain='y'); b(w - s, 0, -z, w, h, z, grain='y'); b(s, 0, -z, w - s, .17, z, grain='x'); b(s, g0 - .14, -z, w - s, g0, z, grain='x'); b(s, g1, -z, w - s, h, z, grain='x')
    for q in (1, -1):
        with k.at(0, 0, 0) if q > 0 else k.at(w, 0, 0, ry=180): field(k, rect(s, .17, w - s, g0 - .14), [(0, z), (.004, z - .012), (.03, z - .012), (.055, z - .002)], mat, lm=0)
    c, a = w / 2, (w - 2 * s) / 2; t_ = np.linspace(0, math.pi, 11); P = [(c + a * math.cos(u), g1 - .10 + .10 * math.sin(u)) for u in t_]
    for q in (z - .004, -z + .004):
        for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]): k.add([[x1, y1, q], [x0, y0, q], [x0, g1, q], [x1, g1, q]], [[0, 0, 1 if q > 0 else -1]] * 4, [[x1, y1], [x0, y0], [x0, g1], [x1, g1]], [[0, 1, 2], [0, 2, 3]] if q > 0 else [[0, 2, 1], [0, 3, 2]], mat, lm=0)
    k.quad((s, g0, -.004), (w - s, g0, -.004), (w - s, g1, -.004), (s, g1, -.004), 'frost', lm=30, two=True); pq(k, s + .01, g0 + .01, w - s - .01, g1 - .012, .012, scroll, lm=0)
def frontdoors(k, p):
    a0, a1, y0, y1 = DR; f = .05; b = lambda *q, **o: k.box(*q, 'doorw', r=.004, **o); zf = (-.13, -.02)
    b(a0, 0, zf[0], a0 + f, y1, zf[1], grain='y'); b(a1 - f, 0, zf[0], a1, y1, zf[1], grain='y'); b(a0 + f, y1 - f, zf[0], a1 - f, y1, zf[1], grain='x'); b(a0 + f, LEAF, zf[0], a1 - f, LEAF + .07, zf[1], grain='x'); w = (a1 - a0 - 2 * f) / 4
    for i in range(4):
        x = a0 + f + i * w
        if i: b(x - .02, LEAF + .07, zf[0], x + .02, y1 - f, zf[1], grain='y')
        k.quad((x + .02, LEAF + .07, -.08), (x + w - .02, LEAF + .07, -.08), (x + w - .02, y1 - f, -.08), (x + .02, y1 - f, -.08), 'frost' if p < 'e' else 'glass', lm=0); pq(k, x + .03, LEAF + .08, x + w - .03, y1 - f - .01, -.066, 'transom', lm=0)
    # the two leaves to the east stand open into the room, the others are shut
    for i, (hx_, ang) in enumerate(((0, 0), (1, 0))): 
        with k.at(a0 + f + i * w + .003, .006, -.06): glassleaf(k, w - .006, LEAF - .01)
    x = a0 + f + 2 * w
    with k.at(x + .02, .006, -.045, ry=-96): glassleaf(k, w - .006, LEAF - .01)
    with k.at(a1 - f - .003, .006, -.045, ry=-90): glassleaf(k, w - .006, LEAF - .01)
    k.solid((a0, 0, -.14), (x, LEAF, .02)); k.solid((x - .02, 0, -.03), (x + .06, LEAF, w)); k.solid((a1 - f - .05, 0, -.03), (a1, LEAF, w)); k.box(a0, -.001, -.2, a1, .012, .0, 'stone', skip='y')
# ── the room itself ──
def shell13(k, p):
    wall = PAINT[p]; fl = 'cream40' if new(p) else 'greyfloor'; z0, z1, d = PIL
    floor(k, (-W, 0, W, L), fl); ceil(k, (-W, 0, W, L), 'pt#f1efe6', H, lm=24)
    face(k, 'S', 0, -W, W, wall, [DR], y1=H); reveal(k, 'x', -.2, 0, DR, wall)
    for s, x, side in ((-1, -W, 'E'), (1, W, 'W')):
        face(k, side, x, 0, z0, wall, y1=H); face(k, side, x, z1, L, wall, y1=H); face(k, side, x - s * d, z0, z1, wall, y1=H, lm=30); face(k, 'N', z0, *sorted((x - s * d, x)), wall, y1=H, lm=30); face(k, 'S', z1, *sorted((x - s * d, x)), wall, y1=H, lm=30); k.solid(*[tuple(q) for q in ((min(x, x - s * d), 0, z0), (max(x, x - s * d), H, z1))])
    for a, b in ((z0 + .04, z1 - .04), (L - .22, L)): k.box(-W, BE, a, W, H, b, 'pt#f1efe6', skip='xXY')
    for z, q in ((0, 1), (z0 + .04, -1), (z1 - .04, 1), (L - .22, -1)): k.box(-W, H - .09, z, W, H, z + q * .09, 'pt#f1efe6', r=.03, skip='xXY')     # the plaster cornice
    for s in (-1, 1): [k.box(s * W, H - .09, a, s * (W - .09), H, b, 'pt#f1efe6', r=.03, skip='Y') for a, b in ((.09, z0), (z1, L - .3))]
    if stair(p): stepped(k, wall)
    else: face(k, 'N', L, -W, W, wall, [OPEN, VENT], y1=BE); reveal(k, 'x', L, L + T, OPEN, wall); reveal(k, 'x', L, L + T, VENT, wall); vent(k); k.solid((OPEN[1], 0, L), (W, H, L + T))
    face(k, 'N', L, -W, OPEN[0], wall, y1=BE) if stair(p) else None; k.solid((-W, 0, L), (OPEN[0], H, L + T))
    if new(p):
        g = 'mt#a8a298'; h = .11
        for q in ((-W, 0, DR[0], .012), (DR[1], 0, W, .012)): k.box(q[0], 0, q[1], q[2], h, q[3], g, skip='yz', lm=30)
        for s in (-1, 1): x = s * W; [k.box(x, 0, a, x - s * .012, h, b, g, skip='y', lm=30) for a, b in ((0, z0), (z1, L))]; k.box(x - s * d, 0, z0 - .012, x - s * (d + .012), h, z1 + .012, g, skip='y', lm=30); k.box(x, 0, z0 - .012, x - s * d, h, z0, g, skip='y', lm=0); k.box(x, 0, z1, x - s * d, h, z1 + .012, g, skip='y', lm=0)
        k.box(OPEN[1], 0, L - .012, W, h, L, g, skip='y', lm=30)
    if p == 'f2013' or p == 'g2018':                                                      # where the damp had lifted the paint, by the doors and under the mirror
        k.quad((W - .004, .11, .15), (W - .004, .11, 2.3), (W - .004, .95, 2.3), (W - .004, .95, .15), 'flaking', [[0, 0], [1, 0], [1, .9], [0, .9]], 30)
    if p in ('c2004', 'd2008'): k.quad((W - .004, 0, z1 + .02), (W - .004, 0, L - .05), (W - .004, .62, L - .05), (W - .004, .62, z1 + .02), 'flaking', [[0, 0], [1.6, 0], [1.6, .8], [0, .8]], 30); k.quad((W - .02, .7, L - .004), (W - .75, .7, L - .004), (W - .75, 2.6, L - .004), (W - .02, 2.6, L - .004), 'flaking', [[.2, .0], [.55, .0], [.55, .62], [.2, .62]], 30)
    frontdoors(k, p)
def vent(k):
    a0, a1, y0, y1 = VENT; [k.cyl((x, y0, L + .06), (x, y1, L + .06), .007, 'rust', n=6) for x in np.linspace(a0 + .06, a1 - .06, 9)]; [k.box(a0, y, L + .055, a1, y + .014, L + .065, 'rust', lm=0) for y in (y0 + .18, y0 + .38)]
def stepped(k, wall):
    """since the end of 2009: the wall under the stair cut down to three steps"""
    e = OPEN[1]; X = [e, e + .73, e + 1.46, W]; Y = [1.23, 1.65, 2.07]
    for i in range(3):
        x0, x1, y = X[i], X[i + 1], Y[i]; face(k, 'N', L, x0, x1, wall, y1=y); face(k, 'S', L + .12, x0, x1, wall, y1=y); k.box(x0, y - .001, L, x1, y, L + .12, wall, skip='y'); face(k, 'W', x0, L, L + .12, wall, y0=0 if not i else Y[i - 1], y1=y)
    k.solid((e, 0, L), (W, 2.1, L + .12))
# ── behind it: the stair, the hall, the way to the kitchen ──
RISE, RUN = UP / 18, .235; S0, S1 = -.52, 1.13
def reveal2(k, r, y0, y1, mat): x0, z0, x1, z1 = r; face(k, 'S', z0, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'N', z1, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'E', x0, z0, z1, mat, y0=y0, y1=y1, lm=30); face(k, 'W', x1, z0, z1, mat, y0=y0, y1=y1, lm=30)
def hall13(k, p):
    wall = PAINT[p]; x0, z0, x1, z1 = HALL; fl = 'cream40' if new(p) else 'figb'; m = 'dull#d8d0c0' if not new(p) else 'granite'
    floor(k, (x0, L, x1, z1), fl); dz = (-1.2, -.38, 0, 2.3); vt = (-.14, .74, 2.01, 2.34)
    face(k, 'E', x0, L, z1, wall, y1=UH); face(k, 'W', x1, L, z1, wall, y1=UH); face(k, 'N', z1, x0, x1, wall, [dz, vt] if stair(p) else [dz], y1=UH); reveal(k, 'x', z1, z1 + T, dz, wall); ceil(k, (x0, z0 - T, x1, z1), 'pt#efece2', UH, [ROOFLIGHT]); r_ = ROOFLIGHT; k.quad((r_[0], UH + .12, r_[1]), (r_[2], UH + .12, r_[1]), (r_[2], UH + .12, r_[3]), (r_[0], UH + .12, r_[3]), 'glass', lm=0); reveal2(k, r_, UH, UH + .12, 'pt#efece2')
    if stair(p): reveal(k, 'x', z1, z1 + T, vt, wall); pq(k, vt[1], vt[2], vt[0], vt[3], z1 + .05, 'transom', lm=0); face(k, 'S', L + T, x0, x1, wall, [(x0, x1, UP, UP + 2.1)] if False else [(-1.55, -.75, UP, UP + 2.1)], y0=H, y1=UH)
    else: face(k, 'S', L + T, x0, x1, wall, [OPEN, VENT, (-1.55, -.75, UP, UP + 2.1)], y1=UH)
    zf0, zf1 = L + T + .02, L + T + .90; zb0, zb1 = L + T + .97, z1 - .02                    # the two flights
    def flight(xa, ya, n, d, z0_, z1_):
        """n steps up from (xa, ya) toward d (+1 east, -1 west), a smooth slab under them"""
        P = [(xa, ya)]
        for i in range(n): P += [(xa + d * i * RUN, ya + (i + 1) * RISE), (xa + d * (i + 1) * RUN, ya + (i + 1) * RISE)]
        P += [(xa + d * n * RUN, ya + n * RISE - .20)] + ([(xa + d * RUN * .9, 0)] if ya == 0 else [(xa, ya - .20)])
        with k.at(0, 0, z1_, rx=-90): k.extrude(P, 0, z1_ - z0_, m, lm=30, bottom=True)
        for i in range(n): x_ = xa + d * i * RUN; k.box(x_ - d * .02, ya + (i + 1) * RISE - .035, z0_ - .001, x_ + d * RUN, ya + (i + 1) * RISE + .002, z1_ + .001, m, r=.006, lm=30)
    flight(S0, 0, 7, 1, zf0, zf1); lx = S0 + 7 * RUN; k.box(lx, 7 * RISE - .16, zf0, x1, 8 * RISE, zb1, m, r=.006, skip='XzZ'); flight(lx, 8 * RISE, 9, -1, zb0, zb1)
    x = lx - 9 * RUN; k.box(x0, UP - .13, z0 - T, x + .001, UP, z1, 'dull#cfc8ba' if not new(p) else 'dull#e2ded6', skip='xzZ')
    # rails: iron scrolls between dark wood
    def rail(a, b, zz, sc):
        (xa, ya), (xb, yb) = a, b; h = .74; n = max(1, int(round(abs(xb - xa) / .5)))
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n; q0, q1 = xa + (xb - xa) * u0, xa + (xb - xa) * u1; r0, r1 = ya + (yb - ya) * u0, ya + (yb - ya) * u1; k.quad((q0, r0 + .06, zz), (q1, r1 + .06, zz), (q1, r1 + h, zz), (q0, r0 + h, zz), sc, [[0, 0], [1, 0], [1, 1], [0, 1]], 0)
        beam(k, (xa, ya + h + .03, zz), (xb, yb + h + .03, zz), .055, .06, 'doorw', r=.012, lm=0)
    sc = 'balus' if stair(p) else 'balusdark'; rail((S0 + .05, RISE), (lx, 8 * RISE), zf1 + .035, sc); rail((lx, 8 * RISE), (x + .02, UP), zb0 - .035, sc)
    for q, y0, y1 in ((S0 + .03, 0, 1.08), (lx + .03, 7 * RISE, 8 * RISE + 1.7), (x, UP - .1, UP + .98)): k.box(q - .04, y0, zf1 + .0, q + .04, y1, zf1 + .07, 'doorw', r=.01, grain='y')
    k.box(x0, UP, z0 - T + .001, x0 + .001, UP + .001, z1, 'doorw', lm=0); rail((x, UP), (x, UP), zb0, sc) if False else None
    k.solid((S0, 0, zf0), (x1, .02, zf0 + .001)); k.solid((S0 + RUN * 3, 0, zf1), (x1, UP * .3, zb0)); k.solid((-.38, 0, zb0), (x1, 1.0, z1)) if True else None
    # the door to the kitchen: dark leaves, one stands open
    casing(k, 'x', z1, z1 + T, dz, 'doorw'); floor(k, (dz[0], z1, dz[1], z1 + T), fl)
    with k.at(dz[0] + .04, .006, z1 + T + .01, ry=-92): glassleaf(k, .74, 2.22, g=(1.05, 2.08), scroll='doorscroll')
    k.solid((dz[0], 0, z1 + T), (dz[0] + .1, 2.2, z1 + T + .75))
    if p >= 'd': shoes(k)
def shoes(k):
    with west(k, -W + .01, 9.9): k.box(-.32, 0, 0, .32, .78, .26, 'lightw#c9a884', r=.004); [sandals(k, -.2 + i * .2, .80 if False else .785, .13, c) for i, c in enumerate(('3a2f2a', '6a2f34', '2f3a4a'))]
def sandals(k, x, y, z, c): [k.box(x + s * .045 - .035, y, z - .11, x + s * .045 + .035, y + .025, z + .11, 'mt#' + c, r=.01, lm=0) for s in (-1, 1)]
# ── things the pictures show, by their time ──
def bench(k, w=1.9, bays=3, D=.72, runner=True, cush=2):
    """the carved bench: in every bay a board with the long-life sign, bars at its sides"""
    m = 'sofaw'; s, Hh, pw = .42, .98, .062
    for sx in (-1, 1):
        x = sx * (w / 2 - pw / 2)
        for z in (-D / 2 + .04, D / 2 - .05): k.box(x - pw / 2, 0, z - pw / 2, x + pw / 2, .62, z + pw / 2, m, r=.006, grain='y')
        k.box(x - .042, .62, -D / 2 + .02, x + .042, .66, D / 2 + .02, m, r=.012, grain='z'); k.box(x - .02, s - .11, -D / 2 + .07, x + .02, s, D / 2 - .08, m, r=.003, grain='z')
        for z in (-.12, .08): k.box(x - .012, s, z - .03, x + .012, .62, z + .03, m, lm=0)
        k.box(x - .012, .5, -D / 2 + .07, x + .012, .53, D / 2 - .08, m, lm=0)
    k.box(-w / 2 + pw, s - .025, -D / 2 + .05, w / 2 - pw, s, D / 2 - .015, m, r=.006, grain='x'); k.box(-w / 2 + pw, s - .11, D / 2 - .055, w / 2 - pw, s - .025, D / 2 - .03, m, r=.004, grain='x'); k.box(-w / 2 + pw, .28, -D / 2 + .05, w / 2 - pw, .46, -D / 2 + .075, m)
    with k.at(0, s, -D / 2 + .07, rx=-7):
        b0, b1 = .04, Hh - s; k.box(-w / 2, b1 - .055, -.02, w / 2, b1, .022, m, r=.008, grain='x'); k.box(-w / 2 + .02, b0, -.018, w / 2 - .02, b0 + .05, .018, m, r=.004, grain='x'); bw = (w - .1) / bays
        for i in range(bays + 1): x = -w / 2 + .05 + i * bw; k.box(x - .028, b0, -.018, x + .028, b1 - .055, .018, m, r=.004, grain='y')
        for i in range(bays):
            c = -w / 2 + .05 + (i + .5) * bw; q = .15; k.box(c - q - .02, b0 + .05, -.014, c - q, b1 - .055, .014, m, lm=0); k.box(c + q, b0 + .05, -.014, c + q + .02, b1 - .055, .014, m, lm=0); pq(k, c - q, b0 + .06, c + q, b0 + .36, .006, 'fret', lm=0); pq(k, c - q, b0 + .06, c + q, b0 + .36, -.006, 'fret', lm=0, back=True); k.box(c - q, b0 + .36, -.014, c + q, b0 + .38, .014, m, lm=0)
            for sx in (-1, 1): x = c + sx * (bw / 4 + q / 2 + .02); k.box(x - .011, b0 + .05, -.012, x + .011, b1 - .055, .012, m, lm=0)
    if runner: k.box(-w / 2 + pw + .02, s, -D / 2 + .09, w / 2 - pw - .02, s + .032, D / 2 - .03, 'seatrun', r=.012, lm=30) if False else runpad(k, w - 2 * pw - .04, D - .13, s)
    for i in range(cush):
        x = (-1 if i == 0 else 1) * (w / 2 - .30)
        with k.at(x, s + .04, -D / 2 + .19, rx=70): pillow(k, .40, .40, .13, 'patch', uv=np.stack(np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 15)), 2))
    k.solid((-w / 2, 0, -D / 2), (w / 2, .95, D / 2))
def runpad(k, w, d, y):
    P = [(-w / 2, y + .03, d / 2), (w / 2, y + .03, d / 2), (w / 2, y + .03, -d / 2), (-w / 2, y + .03, -d / 2)]; n = max(1, round(w / 1.0)); [k.quad((-w / 2 + i * w / n, y + .03, d / 2), (-w / 2 + (i + 1) * w / n, y + .03, d / 2), (-w / 2 + (i + 1) * w / n, y + .03, -d / 2), (-w / 2 + i * w / n, y + .03, -d / 2), 'seatrun', [[0, 0], [1, 0], [1, 1], [0, 1]], 40) for i in range(n)]
    k.quad((-w / 2, y, d / 2), (w / 2, y, d / 2), (w / 2, y + .03, d / 2), (-w / 2, y + .03, d / 2), 'cl#6d1420', lm=0)
def armchair(k): bench(k, .74, 1, .70, True, 0)
def teatable(k, w=1.25, d=.68, h=.52, cloth=True):
    """the table with slats below, glass over a lace cloth"""
    m = 'sofaw'
    for x in (-w / 2 + .05, w / 2 - .05):
        for z in (-d / 2 + .05, d / 2 - .05): k.box(x - .035, 0, z - .035, x + .035, h - .04, z + .035, m, r=.006, grain='y')
    for s in (-1, 1): k.box(-w / 2 + .08, h - .14, s * (d / 2 - .05) - .014, w / 2 - .08, h - .04, s * (d / 2 - .05) + .014, m, r=.003, grain='x'); k.box(s * (w / 2 - .05) - .014, h - .14, -d / 2 + .08, s * (w / 2 - .05) + .014, h - .04, d / 2 - .08, m, r=.003, grain='z'); k.box(s * (w / 2 - .05) - .012, .12, -d / 2 + .08, s * (w / 2 - .05) + .012, .16, d / 2 - .08, m, lm=0)
    for z in np.linspace(-d / 2 + .12, d / 2 - .12, 7): k.box(-w / 2 + .05, .16, z - .016, w / 2 - .05, .176, z + .016, m, lm=0)
    k.box(-w / 2, h - .04, -d / 2, w / 2, h, d / 2, m, r=.008, grain='x')
    if cloth: pq2(k, -w / 2 + .06, -d / 2 + .05, w / 2 - .06, d / 2 - .05, h + .0015, 'lace', 60)
    k.box(-w / 2 + .01, h + .003, -d / 2 + .01, w / 2 - .01, h + .010, d / 2 - .01, 'glasstop', lm=0); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def pq2(k, x0, z0, x1, z1, y, mat, lm=None): k.quad((x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
def clothsofa(k, seats, arm=(1, 1), D=.86):
    """a stretch of the dark cloth sofa of the nineties: fat seats, a rolled back"""
    w = seats * .62; t = np.linspace(0, 1, 13)
    prof = [(-.43, .02), (-.44, .5), (-.42, .74), (-.36, .83), (-.27, .84), (-.20, .78), (-.17, .62), (-.15, .47), (.30, .45), (.38, .42), (.42, .34), (.42, .08), (.40, .02)]
    for i in range(seats):
        x0 = -w / 2 + i * .62; rows = []
        for u in np.linspace(0, 1, 7): e = (1 - (2 * u - 1) ** 8); rows.append([(x0 + .62 * u, y * (1 - .02 * (1 - e)) , z * (.985 + .015 * e)) for z, y in prof])
        k.net(np.array(rows), 'navy', lm=26)
    for s, on in zip((-1, 1), arm):
        x = s * (w / 2 + (.10 if on else 0))
        if on: k.box(s * w / 2, .02, -.43, s * (w / 2 + .20), .60, .42, 'navy', r=.07, lm=26); k.cyl((s * (w / 2 + .10), .58, -.42), (s * (w / 2 + .10), .58, .42), .105, 'navy', n=14)
        else: k.add([(x, y, z) for z, y in prof], [[s, 0, 0]] * len(prof), [(z, y) for z, y in prof], [[0, i + 1, i] if s < 0 else [0, i, i + 1] for i in range(1, len(prof) - 1)], 'navy', lm=0)
    k.solid((-w / 2 - (.2 if arm[0] else 0), 0, -.43), (w / 2 + (.2 if arm[1] else 0), .8, .42))
def lacquer(k, w=1.25, d=.68, h=.46):
    """the black lacquered table, shell let into it, a shelf below"""
    k.box(-w / 2, h - .05, -d / 2, w / 2, h, d / 2, 'pearl', r=.012); k.box(-w / 2 + .06, .14, -d / 2 + .06, w / 2 - .06, .165, d / 2 - .06, 'gl#121012', r=.004)
    for x in (-1, 1):
        for z in (-1, 1): k.tube([(x * (w / 2 - .06), h - .05, z * (d / 2 - .06)), (x * (w / 2 - .035), h * .62, z * (d / 2 - .035)), (x * (w / 2 - .075), h * .3, z * (d / 2 - .075)), (x * (w / 2 - .03), .02, z * (d / 2 - .03))], [.034, .036, .024, .028], 'gl#121012', n=10)
    for s in (-1, 1): k.box(-w / 2 + .07, h - .12, s * (d / 2 - .055) - .012, w / 2 - .07, h - .05, s * (d / 2 - .055) + .012, 'gl#121012', r=.004); k.box(s * (w / 2 - .055) - .012, h - .12, -d / 2 + .07, s * (w / 2 - .055) + .012, h - .05, d / 2 - .07, 'gl#121012', r=.004)
    k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def roundstand(k, h=.72, r=.24):
    m = 'blackw'; k.lathe([(.001, h - .035), (r * .9, h - .035), (r, h - .02), (r, h - .008), (r * .96, h)], m, 28); k.disc(r * .96, h, m, 28, lm=30); k.lathe([(r * .86, h - .11), (r * .9, h - .1), (r * .84, h - .035)], m, 28); k.lathe([(.001, .20), (r * .62, .20), (r * .66, .215), (r * .62, .23), (.001, .23)], m, 24)
    for i in range(4):
        a = i * math.pi / 2 + .6; c, s = math.cos(a), math.sin(a); k.tube([(c * r * .82, h - .08, s * r * .82), (c * r * 1.02, h * .72, s * r * 1.02), (c * r * .74, h * .42, s * r * .74), (c * r * .66, h * .2, s * r * .66), (c * r * .98, .03, s * r * .98), (c * r * 1.08, .012, s * r * 1.08)], [.026, .03, .02, .018, .02, .016], m, n=8)
    k.solid((-r, 0, -r), (r, h, r))
def mirror(k, w=1.02, h=1.5, lean=9):
    """the great carved mirror, hung leaning into the room: its foot at y 0, back to z 0"""
    m = 'blackw'
    with k.at(0, 0, .035, rx=lean):
        f = .115; k.box(-w / 2, 0, -.02, w / 2, h, .0, m); k.quad((-w / 2 + f, f, .012), (w / 2 - f, f, .012), (w / 2 - f, h - f, .012), (-w / 2 + f, h - f, .012), 'mirror', lm=20)
        for (x0, y0, x1, y1) in ((-w / 2 - .03, -.03, w / 2 + .03, f), (-w / 2 - .03, h - f, w / 2 + .03, h + .02), (-w / 2, f, -w / 2 + f, h - f), (w / 2 - f, f, w / 2, h - f)): k.box(x0, y0, -.02, x1, y1, .035, m, r=.014, grain='x' if x1 - x0 > y1 - y0 else 'y'); k.box(x0 + .02, y0 + .02, .035, x1 - .02, y1 - .02, .05, m, r=.012, lm=0)
        for s in (-1, 1): k.box(s * (w / 2 + .03), .10, -.015, s * (w / 2 + .075), .30, .035, m, r=.015); k.box(s * (w / 2 + .03), h - .28, -.015, s * (w / 2 + .07), h - .06, .035, m, r=.015)
        for i in range(9): u = (i - 4) / 4; k.ball(u * w * .30, h + .03 + .11 * (1 - u * u), .015, .055 + .02 * (1 - abs(u)), m, 10, 7, 1.1)
        k.ball(0, -.055, .02, .05, m, 10, 7, .8)
def fan(k, name='quat', c='7fae97'):
    """the green ceiling fan"""
    k.lathe([(.02, -.02), (.06, -.06), (.062, 0)], 'pl#' + c, 18); k.cyl((0, -.36, 0), (0, -.03, 0), .012, 'pl#' + c, n=8); k.lathe([(.001, -.56), (.09, -.555), (.13, -.50), (.13, -.44), (.09, -.40), (.03, -.37), (.02, -.34)], 'pl#' + c, 24)
    with k.moving(name, 0, -.45, 0, kind='spin'):
        for i in range(3):
            with k.at(0, -.45, 0, ry=i * 120): k.box(.10, -.004, -.02, .24, .004, .02, 'pl#' + c, lm=0); P = np.array([[(.20 + .56 * u, .010 - .02 * v * 0 + (.028 * (v - .5)), (v - .5) * (.13 + .02 * u)) for u in np.linspace(0, 1, 6)] for v in (1, 0)]); k.net(P, 'pl#' + c, lm=0, two=True)
def pc(k, kind='beige'):
    c = 'd8d2bf' if kind == 'beige' else '1a1b1e'; k.box(-.19, .035, -.18, .19, .37, .06, 'pl#' + c, r=.02); k.box(-.14, .07, -.36, .14, .33, -.16, 'pl#' + c, r=.05); k.lathe([(.12, 0), (.12, .012), (.05, .035)], 'pl#' + c, 16); k.box(-.165, .062, .06, .165, .345, .064, 'pl#2a2c2e', lm=0)
    pq(k, -.15, .078, .15, .33, .0655, 'win98' if kind == 'beige' else 'screenoff', 40)
def tower(k, c='d8d2bf'): k.box(-.095, 0, -.21, .095, .40, .21, 'pl#' + c, r=.01); k.box(-.075, .31, .21, .075, .35, .216, 'pl#e8e4d6', lm=0); k.box(-.05, .26, .21, .05, .28, .214, 'pl#3a3a38', lm=0); k.box(-.012, .13, .21, .012, .15, .215, 'pl#6a8a5a', lm=0)
def keyb(k, c='d8d2bf'): k.box(-.22, 0, -.075, .22, .022, .075, 'pl#' + c, r=.006); [k.box(-.205 + i * .0275, .022, -.055 + j * .026, -.181 + i * .0275, .030, -.033 + j * .026, 'pl#efece2', lm=0) for i in range(15) for j in range(5)]
def foldchair(k, c='5a1a22'):
    """a folding chair: steel tube, a padded seat and back"""
    q = 'chrome'
    for s in (-1, 1): k.tube([(s * .21, .86, -.21), (s * .215, .45, -.07), (s * .22, .02, .21)], .011, q, n=8); k.tube([(s * .195, .44, .19), (s * .20, .22, .02), (s * .205, .02, -.22)], .011, q, n=8)
    k.tube([(-.21, .86, -.21), (-.17, .90, -.22), (.17, .90, -.22), (.21, .86, -.21)], .011, q, n=8); k.box(-.19, .43, -.17, .19, .47, .20, 'gl#' + c, r=.018)
    with k.at(0, .74, -.175, rx=-17): k.box(-.19, -.11, -.015, .19, .11, .015, 'gl#' + c, r=.014)
    k.tube([(-.22, .02, .21), (.22, .02, .21)], .010, q, n=6); k.tube([(-.205, .02, -.22), (.205, .02, -.22)], .010, q, n=6); k.solid((-.22, 0, -.22), (.22, .8, .22))
def steeltable(k, w=1.6, d=.78, h=.745):
    k.box(-w / 2, h - .028, -d / 2, w / 2, h, d / 2, 'pl#e4e2d6', r=.008); 
    for x in (-1, 1): 
        for s in (-1, 1): k.tube([(x * (w / 2 - .30), h - .03, s * .10), (x * (w / 2 - .24), h * .55, s * .12), (x * (w / 2 - .14), .03, s * (d / 2 - .10)), (x * (w / 2 - .12), .012, s * (d / 2 - .06))], .014, 'chrome', n=8)
        k.tube([(x * (w / 2 - .27), h * .8, -.11), (x * (w / 2 - .27), h * .8, .11)], .010, 'chrome', n=6)
    k.tube([(-w / 2 + .27, h * .8, 0), (w / 2 - .27, h * .8, 0)], .010, 'chrome', n=6); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def altar(k, carved):
    """the altar cabinet, its back to the wall"""
    if carved:
        w, h, d = 1.86, 1.42, .52; m = 'blackw'; k.box(-w / 2, h - .05, 0, w / 2, h, d + .03, m, r=.01, grain='x'); k.box(-w / 2 + .03, .10, .02, w / 2 - .03, h - .05, d - .04, m)
        for x in (-w / 2 + .05, -w / 6, w / 6, w / 2 - .05): k.box(x - .035, 0, d - .06, x + .035, h - .05, d, m, r=.008, grain='y')
        for y0, y1 in ((.12, .42), (.48, .80), (.86, 1.12), (1.16, 1.36)): pq(k, -w / 2 + .08, y0, w / 2 - .08, y1, d - .022, 'altarfret', lm=0)
        [k.box(-w / 2 + .06, y, d - .05, w / 2 - .06, y + .035, d - .01, m, r=.004, grain='x') for y in (.44, .81, 1.12)]
    else:
        w, h, d = 1.15, 1.30, .48; m = 'mahd'; k.box(-w / 2, .08, .01, w / 2, h - .04, d, m, r=.006, grain='y'); k.box(-w / 2 - .03, h - .04, 0, w / 2 + .03, h, d + .03, m, r=.01, grain='x'); [k.box(x, .14, d, x + w / 2 - .05, h - .30, d + .012, m, r=.006, grain='y') for x in (-w / 2 + .03, .02)]; k.box(-w / 2 + .03, h - .27, d, w / 2 - .03, h - .08, d + .012, m, r=.006, grain='x'); [k.ball(s * .05, .72, d + .025, .013, 'chrome', 8, 6) for s in (-1, 1)]
    with k.at(0, h, d / 2 - .02):
        bowl_(k, 0, 0, .10, .13); [k.cyl((x, .10, 0), (x + .01, .34, 0), .002, 'mt#a8342a', n=5) for x in (-.02, .0, .025)]; k.box(-.21, 0, -.13, .21, .02, -.02, 'gl#7a1a18', r=.004); k.box(-.19, .02, -.12, -.03, .26, -.10, 'gl#8f2a20', r=.004); k.box(.03, .02, -.12, .19, .26, -.10, 'gl#8f2a20', r=.004)
        with k.at(-w * .34, 0, 0): vase(k, .26, .075, '3f5a8a'); flowers(k, ('c8323a', 'e86a7a', 'f2e8da'), 13, .30, .14, 5, y=.24)
        with k.at(w * .34, 0, 0): vase(k, .26, .075, 'dfe3e0'); flowers(k, ('e8b83a', 'd9542a'), 11, .32, .13, 6, y=.24)
        with k.at(w * .17, 0, .06): plate(k, .13, 'd8d4c6'); [k.ball(math.cos(a) * .05, .05, math.sin(a) * .05, .042, 'gl#d9772a', 12, 8) for a in (0, 2.1, 4.2)]; k.ball(0, .11, 0, .042, 'gl#e08a34', 12, 8)
    k.solid((-w / 2, 0, 0), (w / 2, h, d))
def bowl_(k, x, z, r, h):
    with k.at(x, 0, z): bowl(k, r, h, 'e9e6da')
def teaset(k, tet=False):
    with k.at(0, 0, 0): k.lathe([(.001, 0), (.045, .002), (.07, .05), (.062, .10), (.03, .115), (.012, .13)], 'gl#f2f1ea', 20); k.tube([(.06, .05, 0), (.10, .07, 0), (.115, .11, 0)], [.012, .009, .007], 'gl#f2f1ea', n=8); k.tube([(-.055, .03, 0), (-.10, .045, 0), (-.095, .09, 0), (-.05, .095, 0)], .006, 'gl#f2f1ea', n=8)
    for i, (x, z) in enumerate(((.20, .10), (.22, -.08), (-.18, .13), (-.22, -.06), (.05, .17), (.0, -.17))):
        with k.at(x, 0, z): plate(k, .06); 
        with k.at(x, .012, z): cup(k, .034, .055)
    if tet:
        with k.at(-.42, 0, .02): k.lathe([(.10, 0), (.115, .01), (.12, .07), (.11, .085)], 'gl#c2242a', 20); k.disc(.11, .085, 'gl#e8b23a', 20)
        with k.at(.42, 0, -.02): plate(k, .13, 'f0ece0'); [k.ball(math.cos(a) * .055, .055, math.sin(a) * .055, .045, 'gl#e07a26', 12, 8) for a in (.4, 2.4, 4.5)]; k.ball(0, .12, 0, .045, 'gl#e58a30', 12, 8)
        with k.at(.32, 0, .19): plate(k, .09); [k.ball(math.cos(i * 2.4) * .035, .03, math.sin(i * 2.4) * .035, .018, 'gl#5a2a1c', 7, 5) for i in range(9)]
def kumquat(k, h=1.15, seed=4):
    r = np.random.default_rng(seed); k.lathe([(.15, 0), (.17, .02), (.22, .24), (.235, .27), (.215, .27)], 'gl#3f6a8a', 22); k.disc(.21, .25, 'mt#4a3a2a', 22); k.tube([(0, .24, 0), (.02, .5, .01), (0, .75, 0)], .022, 'bark', n=7); P, N = plants.blob(r, 95, (0, .26 + h * .52, 0), (.33, h * .44, .33), .4); plants.cards(k, P, N, .30, 'fine', r, '#a9c48a')
    P, N = plants.blob(r, 60, (0, .26 + h * .50, 0), (.37, h * .44, .37), 0); [k.ball(*q, .024, 'gl#e8871f', 8, 6) for q in P]; k.solid((-.25, 0, -.25), (.25, 1.0, .25))
def peach(k, h=1.7, seed=2, tinsel=False):
    """a branch in blossom in a jar, or the apricot tree of 2012 with its ribbons"""
    r = np.random.default_rng(seed); k.lathe([(.14, 0), (.19, .06), (.21, .2), (.13, .36), (.15, .42), (.12, .42)], 'gl#dfe4e2', 22); q = []
    def grow(p, d, L, w, n):
        e = p + d * L; k.tube([tuple(p), tuple(p + d * L * .5 + r.normal(0, .03, 3)), tuple(e)], [w, w * .8, w * .6], 'mt#4a3428', n=6)
        for t in np.linspace(.3, 1, 5): q.append(p + d * L * t + r.normal(0, .02, 3))
        if n: [grow(e, nrm(d + r.normal(0, .55, 3) + [0, .15, 0]), L * r.uniform(.55, .8), w * .6, n - 1) for _ in range(2 + (r.random() < .5))]
    grow(np.array([0, .3, 0]), nrm(np.array([.05, 1, .08])), h * .34, .022, 4)
    for p in q:
        for _ in range(3): k.ball(*(p + r.normal(0, .022, 3)), r.uniform(.007, .013), ['pl#e86a8a', 'pl#f0a0b4', 'pl#d9486e'][int(r.integers(3))], 4, 3)
    if tinsel: [k.box(*(q[i] - [.02, .12, .004]), *(q[i] + [.02, 0, .004]), 'pl#c8281e', lm=0) for i in range(3, len(q), 11)]
    k.solid((-.2, 0, -.2), (.2, .5, .2))
def bigvase(k, kind):
    k.lathe([(.07, 0), (.075, .008), (.098, .03), (.121, .06), (.138, .10), (.145, .15), (.141, .19), (.128, .23), (.106, .262), (.083, .285), (.072, .302), (.074, .32), (.088, .345), (.102, .36), (.088, .36), (.07, .32)], 'gl#c9a24a' if kind != 'tulips' else 'gl#d6b06a', 32)
    if kind == 'glad': flowers(k, ('e8d23a', 'f0dc5a'), 16, .52, .12, 3, y=.34)
    elif kind == 'tulips': flowers(k, ('d9467a', 'e86a90'), 9, .30, .16, 4, y=.34)
    elif kind == 'roses': flowers(k, ('b8141e', 'a01018'), 26, .30, .20, 8, y=.30, r=.026)
def intercom(k): k.box(-.055, 0, 0, .055, .19, .04, 'pl#e9e6da', r=.008, skip='z'); k.box(-.045, .02, .04, -.005, .17, .062, 'pl#f4f2ea', r=.01, lm=0); k.box(.012, .11, .04, .042, .15, .045, 'pl#3a4a5a', lm=0); wire(k, [(0, .19, .01), (0, .9, .008), (.02, 1.3, .008)], 'd8d4c8', .004)
def loft(k, S, mat, n=20):
    """the same skin through ellipses, rounder: three steps between each two of them"""
    from xe import curve; S = curve(S, 4); a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = np.array([[(x, y + max(h, .004) * np.sin(q), max(w, .004) * np.cos(q)) for q in a] for x, y, h, w in S]); d = np.gradient(P, axis=0); e = np.roll(P, -1, 1) - np.roll(P, 1, 1); N = nrm(np.cross(e, d)); c = np.array([[(x, y, 0)] for x, y, h, w in S]); s = np.sign(((P - c) * N).sum(-1).mean()); k.ring(P, N * s, mat, lm=0)
TO.loft = loft
def motorbike(k, col='#1a1c22', kind='wave'): TO.moto(k, col, kind); k.solid((-.95, 0, -.36), (.95, 1.05, .36))
def helmets(k):
    for i, (x, c) in enumerate(((-.40, '8a1a1e'), (-.14, 'c9ccce'), (.10, '1f4a9a'), (.34, 'b9bcbf'))):
        with k.at(x, 0, .0, ry=20 * i): k.lathe([(.125, 0), (.135, .04), (.13, .09), (.10, .14), (.05, .165), (.001, .17)], 'gl#' + c, 20)
def counter(k, bottles=True):
    """the light board counter that parted the front from the back"""
    k.box(-.68, 0, -.20, .68, 1.03, .20, 'pine#e6d3b4', r=.006, grain='y'); k.box(-.71, 1.03, -.22, .71, 1.06, .22, 'pine#f4e8d0', r=.006, grain='x'); k.solid((-.7, 0, -.2), (.7, 1.05, .2))
def certs(k):
    for i, x in enumerate((-.62, 0, .62)): k.box(x - .24, 0, 0, x + .24, .36, .02, 'gl#8a1a1c', r=.004, skip='z'); pq(k, x - .215, .025, x + .215, .335, .0215, 'cert', 40)
def framed(k, w, h, mat, frame_='gl#b08a3a', t=.05): k.box(-w / 2 - t, -t, 0, w / 2 + t, h + t, .025, frame_, r=.008, skip='z'); pq(k, -w / 2, 0, w / 2, h, .0265, mat, 40)
def plasticstool(k, c, h=.45, top=None):
    """a stool of coloured plastic, four spread legs"""
    s = .145; b = .19
    for x in (-1, 1):
        for z in (-1, 1): beam(k, (x * b, 0, z * b), (x * s * .86, h - .03, z * s * .86), .055, .04, 'pl#' + c, up=(-z, 0, x), r=.008, lm=0)
    k.box(-s - .015, h - .05, -s - .015, s + .015, h, s + .015, 'pl#' + c, r=.03); k.disc(s * .8, h + .0008, 'pl#' + (top or c), 20); k.solid((-b, 0, -b), (b, h, b))
def dishes(k, n=6, seed=1):
    r = np.random.default_rng(seed)
    for i in range(n): a = i / n * 6.28; bowl_(k, math.cos(a) * .58, math.sin(a) * .26, .058, .05)
    for x, z, q, c in ((0, 0, .12, '7a9a4a'), (-.25, .05, .11, 'a86a3a'), (.26, -.04, .12, 'd9c08a'), (.05, .17, .09, 'b83a2a'), (-.08, -.17, .10, 'e6e0d0')):
        with k.at(x, 0, z):
            plate(k, q); base = np.array([int(c[j:j + 2], 16) for j in (0, 2, 4)])
            for j in range(26): a_, d_ = r.uniform(0, 6.28), q * .66 * math.sqrt(r.random()); e_ = np.clip(base * r.uniform(.72, 1.2) + r.normal(0, 10, 3), 0, 255).astype(int); k.ball(math.cos(a_) * d_, .016 + .022 * (1 - d_ / q), math.sin(a_) * d_, q * r.uniform(.11, .19), 'mt#%02x%02x%02x' % tuple(e_), 6, 4, r.uniform(.45, .9))
    [k.box(math.cos(a) * .58 - .1, 0, math.sin(a) * .26 + .07, math.cos(a) * .58 + .1, .006, math.sin(a) * .26 + .082, 'pl#c9a26a', lm=0) for a in np.arange(n) / n * 6.28]
def tetballoons(k): [k.ball(x, y, z, .13, 'gl#' + c, 14, 10, 1.15) for x, y, z, c in ((0, 0, 0, 'd98a3a'), (.2, -.05, .05, 'c9ccd0'), (-.18, -.04, .02, 'd99ab8'), (.05, -.22, .08, 'd98a3a'), (.12, .16, 0, 'c9ccd0'))]
def frontoffice(k):
    """2004: two white desks, two machines, what lies on them"""
    for x, z, ry in ((-1.02, 1.55, 0), (.35, .95, 90)):
        pass
def furnish(k, p):
    """the long room as the photographs of the time have it"""
    XW, XE = -W, W
    # what stayed all the years: the mirror by the doors with its round stand
    with east(k, XE, 1.75, 1.02): mirror(k)
    with k.at(1.36, 0, 2.55): roundstand(k); 
    with k.at(1.36, .72, 2.55): bigvase(k, dict(a1995='glad', b1999='glad', d2008='tulips').get(p, 'none'))
    if p < 'e':
        with west(k, XW, .42, 1.62): intercom(k)
        with west(k, XW, 2.55, BE - .10): tubelamp(k, 1.23, on='tube')
        with west(k, XW, 6.7, BE - .10): tubelamp(k, 1.23, on='tubeb')
    else:
        with west(k, XW, 2.55, BE - .10): tubelamp(k, 1.23, on='tube')
        with west(k, XW, 6.7, BE - .10): tubelamp(k, 1.23, on='tubeb')
        with west(k, XW, 5.0, 1.62): k.box(-.05, 0, 0, .05, .19, .035, 'pl#4aa89a', r=.008, skip='z')
    if p >= 'b':                                                                         # the garden, from the pilaster to the corner, until the works of 2009
        if p < 'e':
            z0, z1, y0, y1 = L - .33 - 3.62, L - .33, .29, .29 + 2.54; k.quad((XE - .006, y0, z0), (XE - .006, y0, z1), (XE - .006, y1, z1), (XE - .006, y1, z0), 'garden', [[0, 0], [1, 0], [1, 1], [0, 1]], 34)
    if p in ('a1995', 'b1999'):
        with west(k, XW + .47, 1.95): clothsofa(k, 3, (1, 0) if False else (0, 0))
        with north(k, -.55, .50): clothsofa(k, 2, (0, 0))
        with k.at(XW + .46, 0, .52): k.box(-.43, .02, -.43, .42, .45, .42, 'navy', r=.05); k.box(-.44, .3, -.44, .44, .82, -.22, 'navy', r=.07); k.box(-.44, .3, -.44, -.22, .82, .44, 'navy', r=.07); k.solid((-.44, 0, -.44), (.44, .8, .44))
        with k.at(-.30, 0, 1.95, ry=90): lacquer(k)
        with k.at(-.30, .46, 1.95, ry=90): teaset(k, True)
        with k.at(.62, 0, 2.05): k.box(-.27, .02, -.27, .27, .42, .27, 'navy', r=.05); k.solid((-.27, 0, -.27), (.27, .42, .27))
        with west(k, XW, 3.05, 1.45): framed(k, .30, .45, 'calendar13', 'pa#e9e6da', .004) if p == 'a1995' else framed(k, .86, .56, 'river')
        with k.at(.35 if p == 'a1995' else .15, 0, 5.75, ry=90 if p == 'a1995' else 90): steeltable(k)
        with k.at(.35 if p == 'a1995' else .15, .745, 5.75, ry=90): dishes(k)
        for x, z, a in ((-.42, 5.3, 90), (-.42, 6.1, 90), (.88, 5.3, -90), (.88, 6.1, -90), (.2, 4.68, 0), (.25, 6.9, 180)):
            with k.at(x + (0 if p == 'a1995' else -.2), 0, z, ry=a): foldchair(k, '4a1a20' if p == 'a1995' else '1c1c1e')
    if p == 'a1995':
        with south(k, 1.02, L - .01): altar(k, False)
        with k.at(-1.30, 0, 3.32): kumquat(k)
    if p == 'b1999':
        with south(k, .62, L - .01): altar(k, True)
        with k.at(1.22, 0, 4.62, ry=-86): motorbike(k, '#141a2a')
        with k.at(-1.36, 0, 3.32): peach(k)
        with west(k, XW, 4.92): k.box(-.52, .70, .02, .52, .735, .58, 'pl#e6e3d8', r=.006); [k.box(x, 0, .04, x + .03, .70, .56, 'pl#dedbd0', r=.004) for x in (-.51, .48)]; k.box(-.48, .3, .05, .48, .66, .07, 'pl#dedbd0'); k.solid((-.52, 0, 0), (.52, .74, .58))
        with west(k, XW + .30, 4.92, .735): pc(k)
        with west(k, XW + .46, 4.90, .735): keyb(k)
        with west(k, XW + .30, 5.22): tower(k)
        with k.at(-.72, 0, 4.92, ry=-90): foldchair(k, '5a1a22')
    if p == 'c2004':
        with south(k, .62, L - .01): altar(k, True)
        for x, z, a in ((-1.18, 1.35, 90), (-1.18, 2.75, 90)):
            with k.at(x, 0, z, ry=a): k.box(-.60, .71, -.33, .60, .74, .33, 'pl#eceae2', r=.005); [k.box(u, 0, -.31, u + .025, .71, .31, 'pl#e2dfd6', r=.003) for u in (-.59, .565)]; k.box(.22, .1, -.29, .56, .69, .28, 'pl#e2dfd6', r=.004); [k.box(.24, .12 + j * .19, .28, .54, .29 + j * .19, .288, 'pl#efece4', r=.003, lm=0) for j in range(3)]; k.solid((-.6, 0, -.33), (.6, .74, .33))
            with k.at(x - .06, .74, z, ry=a): pc(k, 'black')
            with k.at(x + .19, .74, z + .02, ry=a): keyb(k, '2a2b2e')
            with k.at(x + .70, 0, z, ry=-90): k.box(-.22, .42, -.21, .22, .48, .21, 'cl#2a3a5a', r=.03); k.box(-.20, .60, -.23, .20, .96, -.18, 'cl#2a3a5a', r=.02); k.cyl((0, .08, 0), (0, .42, 0), .025, 'black', n=10); [k.tube([(0, .09, 0), (math.cos(q) * .26, .05, math.sin(q) * .26)], .014, 'black', n=6) for q in np.arange(5) * 1.257]; k.box(-.02, .45, -.23, .02, .66, -.20, 'black', lm=0); k.solid((-.24, 0, -.24), (.24, .9, .24))
        with k.at(-1.2, .74, 2.18): k.box(-.10, 0, -.12, .10, .06, .12, 'pl#dfe0dc', r=.012); papers(k, .21, .29, .05)
        with k.at(-1.22, .74, .92, ry=10): papers(k, .21, .29, .07, 6, 3)
        with west(k, XW + .22, 3.86): counter(k)
        with west(k, XW + .22, 3.86, 1.06): bookrow(k, .7, seed=5)
        with k.at(.10, 0, 6.05, ry=90): steeltable(k)
        for x, z, a in ((-.62, 5.6, 90), (-.62, 6.4, 90), (.78, 5.6, -90), (.78, 6.4, -90)):
            with k.at(x, 0, z, ry=a): foldchair(k, '1c1c1e')
        for z, n in ((1.9, 'quat1'), (5.65, 'quat2')):
            with k.at(0, H, z): fan(k, n)
        with west(k, XW, 6.3, 1.35): framed(k, .30, .45, 'calendar13', 'pa#e9e6da', .004)
    if p == 'd2008':
        with south(k, .62, L - .01): altar(k, True)
        with west(k, XW + .46, 2.35): bench(k, 1.95, 3)
        with south(k, -.90, 3.42): armchair(k) if False else None
        with k.at(-.62, 0, 3.30, ry=180): armchair(k)
        with k.at(-.62, 0, .82, ry=0): armchair(k)
        with k.at(-.62, 0, 2.05, ry=90): teatable(k)
        with k.at(-.62, .53, 2.05, ry=90): teaset(k, True)
        with west(k, XW + .22, 3.88): counter(k)
        with west(k, XW + .22, 3.88, 1.06): helmets(k)
        with west(k, XW, 2.1, 2.05): certs(k)
        with k.at(1.18, 0, 5.35, ry=-88): motorbike(k, '#1f4a8a', 'scooter')
        for z, n in ((1.9, 'quat1'), (5.65, 'quat2')):
            with k.at(0, H, z): fan(k, n)
        with west(k, XW, 6.2, 1.35): framed(k, .30, .45, 'calendar13', 'pa#e9e6da', .004)
        with k.at(.55, 0, .75, ry=200): foldchair(k, '5a1a22')
    if p >= 'e':
        # since the works the seats stand along the other wall, past the pilaster, the television under the stair
        with east(k, XE - .45, 5.35): bench(k, 1.95, 3, cush=2 if p == 'g2018' else 1)
        with k.at(.52, 0, 3.98 if p != 'e2010' else 4.05, ry=0): armchair(k)
        with k.at(-.52, 0, 5.45, ry=90): armchair(k)
        with k.at(.40, 0, 5.35, ry=90): teatable(k)
        with k.at(.40, .53, 5.35, ry=90): teaset(k, p == 'f2013')
        with south(k, .62, L - .02): k.box(-.82, 0, 0, .82, .50, .46, 'sofaw#8a5a50', r=.008, grain='x'); k.box(-.85, .50, -.01, .85, .54, .49, 'sofaw#9a6a5c', r=.008, grain='x'); [k.box(-.78 + i * .53, .06, .46, -.29 + i * .53, .44, .468, 'sofaw', r=.005, lm=0) for i in range(3)]; [k.ball(-.55 + i * .53, .25, .48, .012, 'chrome', 8, 6) for i in range(3)]; k.solid((-.85, 0, 0), (.85, .54, .49))
        with south(k, .62, L - .30, .54):
            k.box(-.42, .07, -.2, .42, .095, .2, 'gl#141214', r=.004); [k.cyl((s * .3, 0, 0), (s * .3, .07, 0), .025, 'steelm', n=12) for s in (-1, 1)]
        with k.at(.62, .635, L - .36, ry=180): (crt(k) if p < 'g' else tvset(k, .92, .54))
        with k.at(-.45, 0, 7.72): roundstand(k, .62, .20)
        with k.at(-.45, .62, 7.72): bigvase(k, 'roses' if p == 'f2013' else 'tulips' if p == 'g2018' else 'none')
        for z, n in ((1.9, 'quat1'), (5.65, 'quat2')):
            with k.at(0, H, z): fan(k, n)
        with k.at(-1.20, 0, 1.25, ry=92): motorbike(k, '#1f4a8a', 'scooter')
        if p == 'f2013':
            with k.at(1.18, 0, .74 + .1): peach(k, 1.9, 5, True)
            with k.at(1.25, 2.62, .5): tetballoons(k)
            for x, z in ((.0, 2.9), (-.35, 2.65), (.36, 2.75)): 
                with k.at(x, 0, z, ry=17 * x * 10): plasticstool(k, '2a5ab4', top='e6e2d2')
        if p == 'g2018':
            with k.at(-1.36, 0, 3.3): kumquat(k)
            with k.at(-1.30, 0, 7.4): plasticstool(k, 'b8242a')
# ── the kitchen at the back ──
def kitchen13(k, p):
    x0, z0, x1, z1 = KIT; n = new(p) or p == 'e2010'; wall = PAINT[p] if new(p) else 'lime#e4dfb8'; Hk = 2.95; dn = (-1.2, -.38, 0, 2.3); dS = (.62, 1.42, 0, 2.15); wn = (-1.10, .38, .95, 2.25)
    floor(k, KIT, 'cream40' if n else 'greyfloor'); ceil(k, KIT, 'pt#efece2', Hk); face(k, 'S', z0, x0, x1, wall, [dn], y1=Hk); face(k, 'N', z1, x0, x1, wall, [dS, wn], y1=Hk); face(k, 'E', x0, z0, z1, wall, y1=Hk); face(k, 'W', x1, z0, z1, wall, y1=Hk); reveal(k, 'x', z1, z1 + T, dS, wall); reveal(k, 'x', z1, z1 + T, wn, wall)
    # outside its window: a narrow gap, the neighbour's rose wall
    face(k, 'N', z1 + 1.25, -2.4, 2.4, 'lime#d8b3b0' if n else 'lime#cfc6b0', y0=-.1, y1=6.5); floor(k, (-2.4, z1 + T, 2.4, z1 + 1.25), 'dull', -.02); face(k, 'E', -2.4, z1 + T, z1 + 1.25, 'lime#cfc6b0', y1=6.5); face(k, 'W', 2.4, z1 + T, z1 + 1.25, 'lime#cfc6b0', y1=6.5); face(k, 'S', z1 + T, -2.4, 2.4, 'lime#d6cdb8', [dS, wn], y1=6.5)
    pq(k, wn[1], wn[2], wn[0], wn[3], z1 + .03, 'grille', lm=0); b = lambda *q: k.box(*q, 'doorw', r=.004, lm=0)
    for x in (wn[0], (wn[0] + wn[1]) / 2 - .025, wn[1] - .05): b(x, wn[2], z1 + .09, x + .05, wn[3], z1 + .15)
    b(wn[0], wn[3] - .05, z1 + .09, wn[1], wn[3], z1 + .15); b(wn[0], wn[2], z1 + .09, wn[1], wn[2] + .05, z1 + .15); w = (wn[1] - wn[0]) / 2
    for s in (0, 1):
        with k.at(wn[0] + .04 if not s else wn[1] - .04, wn[2] + .05, z1 + .17, ry=-78 if not s else 258): glassleaf(k, w - .08, wn[3] - wn[2] - .1, g=(.18, wn[3] - wn[2] - .2), scroll='doorscroll') if False else shutter_(k, w - .08, wn[3] - wn[2] - .1)
    casing(k, 'x', z1, z1 + T, dS, 'doorw')
    with k.at(dS[0] + .04, .006, z1 + .06): glassleaf(k, dS[1] - dS[0] - .08, 2.08, g=(.95, 1.98))
    k.solid((x0, 0, z1), (x1, 2.9, z1 + .1)); k.solid((x0, 0, z0 - T), (dn[0], 2.9, z0)); k.solid((dn[1], 0, z0 - T), (x1, 2.9, z0))
    with k.at(-.1, Hk, 12.3): k.box(-.62, -.05, -.035, .62, 0, .035, 'white', r=.006, skip='Y'); k.cyl((-.6, -.065, 0), (.6, -.065, 0), .0135, 'tubek', n=12, caps=False); k.lamp('tubek', 2, (-.6, -.065, 0), (1.2, 0, 0), r=.0135)
    if n:
        # white tiles, a counter in an L under them, light wood below and above, the hob
        k.panel((-.36, .86, z0 + .006), (1, 0, 0), (0, 1, 0), x1 + .36, 1.5, 'whitew'); k.panel((x1 - .006, .86, z0), (0, 0, 1), (0, 1, 0), 2.25, 1.5, 'whitew')
        k.box(-.34, .1, z0, x1, .82, z0 + .56, 'lightw', r=.004, grain='y'); k.box(-.36, .82, z0, x1, .86, z0 + .60, 'gl#d9d6cc', r=.006); k.box(x1 - .56, .1, z0 + .56, x1, .82, z0 + 1.75, 'lightw', r=.004, grain='y'); k.box(x1 - .60, .82, z0 + .60, x1, .86, z0 + 1.77, 'gl#d9d6cc', r=.006)
        for i in range(3): kd(k, -.31 + i * .48, .13, .45, .66, z0 + .56)
        for i in range(2):
            with k.at(x1 - .56, 0, z0 + .62 + (i + 1) * .56, ry=-90 - 0): kd(k, 0, .13, .53, .66, 0)
        with k.at(x1 - .32, 1.55, z0 + .62): [kd2(k, j) for j in range(2)]
        with k.at(.10, .86, z0 + .30): k.box(-.34, 0, -.19, .34, .05, .19, 'steelm', r=.01); [(k.lathe([(.055, .05), (.06, .062), (.03, .066)], 'black', 16), k.at(0, 0, 0)) for _ in (0,)]; [ring_(k, s * .17) for s in (-1, 1)]
        with k.at(.27, .92, z0 + .30): k.lathe([(.001, 0), (.13, 0), (.135, .01), (.135, .13), (.13, .135)], 'steelm', 24); k.lathe([(.135, .135), (.10, .16), (.02, .172), (.001, .172)], 'steelm', 24); k.ball(0, .185, 0, .014, 'black', 8, 6)
        with k.at(x1 - .30, .86, z0 + 1.15, ry=-90): k.box(-.23, 0, -.17, .23, .27, .17, 'pl#c9ccce', r=.01); k.box(-.20, .04, .17, .08, .24, .176, 'glassdark', lm=0); k.box(.11, .04, .17, .21, .24, .175, 'pl#3a3c40', lm=0)
        with k.at(x1 - .34, 0, z0 + 2.25, ry=-90): fridge13(k)
        k.solid((-.36, 0, z0), (x1, 1.0, z0 + .6)); k.solid((x1 - .6, 0, z0), (x1, 1.0, z0 + 1.77)); k.solid((x1 - .7, 0, z0 + 1.9), (x1, 1.7, z0 + 2.6))
        with k.at(-.62, 0, 12.55, ry=90): k.box(-.90, .72, -.42, .90, .75, .42, 'sofaw#8a5a50', r=.008, grain='x'); [k.box(a * .82 - .035, 0, b_ * .35 - .035, a * .82 + .035, .72, b_ * .35 + .035, 'sofaw', r=.005) for a in (-1, 1) for b_ in (-1, 1)]; k.box(-.86, .752, -.38, .86, .758, .38, 'glasstop', lm=0); k.solid((-.9, 0, -.42), (.9, .75, .42))
        with k.at(-.62, .76, 12.55, ry=90): dishes(k, 8, 2)
        for x, z, a in ((-1.32, 12.0, 90), (-1.32, 12.6, 90), (-1.32, 13.2, 90), (.08, 12.2, -90), (.08, 12.95, -90)):
            with k.at(x, 0, z, ry=a): chair(k, 'chairdark', seat='mt#4a1c20')
        with k.at(1.30, 0, 13.55, ry=-60): k.lathe([(.001, .0), (.42, .0), (.42, .025), (.001, .025)], 'pl#5a2a22', 30) if False else None
    else:
        # before: a tiled bench with a gas ring, a wooden food cupboard, the pale green refrigerator the picture of 2004 has through the opening
        k.box(.3, 0, z0, x1, .78, z0 + .58, 'dull#c9c2b2', r=.01); k.box(.28, .78, z0, x1, .82, z0 + .60, 'whitew', r=.004); k.panel((.28, .82, z0 + .006), (1, 0, 0), (0, 1, 0), x1 - .28, .6, 'whitew'); k.solid((.28, 0, z0), (x1, .82, z0 + .6))
        with k.at(.75, .82, z0 + .30): k.box(-.33, 0, -.18, .33, .06, .18, 'steelm', r=.01); [ring_(k, s * .16) for s in (-1, 1)]
        with k.at(1.32, .82, z0 + .3): k.lathe([(.001, 0), (.11, 0), (.12, .10), (.115, .14)], 'steelm', 22); k.lathe([(.115, .14), (.02, .17), (.001, .17)], 'steelm', 22)
        with k.at(x1 - .33, 0, z0 + 1.55, ry=-90): k.box(-.29, .04, -.28, .29, 1.36, .24, 'gl#b9c9b4' if p > 'b' else 'gl#d9dcd2', r=.02); k.box(-.285, .06, .24, .285, .92, .29, 'gl#c2d0bc' if p > 'b' else 'gl#e2e4da', r=.015); k.box(-.285, .94, .24, .285, 1.35, .29, 'gl#c2d0bc' if p > 'b' else 'gl#e2e4da', r=.015); k.box(-.26, .80, .29, -.23, .90, .31, 'chrome', lm=0); k.solid((-.29, 0, -.28), (.29, 1.36, .3))
        with k.at(x1 - .24, 0, z0 + 2.55, ry=-90): k.box(-.42, 0, -.20, .42, .82, .20, 'pine', r=.005, grain='y'); k.box(-.44, .82, -.22, .44, .85, .22, 'pine', r=.005, grain='x'); k.box(-.40, .85, -.18, .40, 1.62, .16, 'pine', r=.004, grain='y'); [k.box(s * .20 - .175, .9, .16, s * .20 + .175, 1.58, .175, 'covermesh', lm=0) for s in (-1, 1)]; [k.box(s * .2 - .18, y, .17, s * .2 + .18, y + .03, .185, 'pine', lm=0) for s in (-1, 1) for y in (.88, 1.56)]; k.solid((-.44, 0, -.22), (.44, 1.6, .22))
        with k.at(-.75, 0, 12.7, ry=0): k.box(-.42, .60, -.42, .42, .63, .42, 'pine', r=.006); [k.box(a * .36 - .02, 0, b_ * .36 - .02, a * .36 + .02, .60, b_ * .36 + .02, 'pine', r=.004) for a in (-1, 1) for b_ in (-1, 1)]; k.solid((-.42, 0, -.42), (.42, .63, .42))
        with k.at(-.75, .63, 12.7): bowl_(k, .1, .05, .07, .06); bowl_(k, -.14, -.1, .07, .06); k.lathe([(.05, 0), (.055, .2), (.03, .26), (.03, .3)], 'greenglass', 14)
        for x, z in ((-1.32, 12.35), (-.2, 12.95), (-.95, 13.45)):
            with k.at(x, 0, z): plasticstool(k, 'b8242a', .42)
def fridge13(k):
    k.box(-.30, .03, -.30, .30, 1.62, .26, 'me#a9adb0', r=.015); k.box(-.295, .05, .262, .295, 1.02, .315, 'me#b4b8ba', r=.02); k.box(-.295, 1.04, .262, .295, 1.61, .315, 'me#b4b8ba', r=.02); [k.box(-.27, a, .315, -.245, b, .345, 'chrome', r=.006, lm=0) for a, b in ((.62, .98), (1.08, 1.36))]; k.box(-.2, 1.62, -.2, .22, 1.70, .16, 'steelm', r=.03); k.solid((-.3, 0, -.3), (.3, 1.65, .32))
def kd(k, x, y, w, h, z): k.box(x, y, z, x + w, y + h, z + .018, 'lightw', r=.004, grain='y'); k.box(x + .05, y + .05, z + .018, x + w - .05, y + h - .05, z + .023, 'lightw#e8cda0', r=.003, grain='y', lm=0); k.box(x + w / 2 - .05, y + h - .035, z + .018, x + w / 2 + .05, y + h - .025, z + .035, 'chrome', lm=0)
def kd2(k, j):
    z = j * .56; k.box(0, 0, z, .32, .72, z + .55, 'lightw', r=.004, grain='y')
    with k.at(0, 0, z + .55, ry=-90): kd(k, .01, .01, .53, .70, 0)
def ring_(k, x):
    with k.at(x, .05, 0): k.lathe([(.05, 0), (.055, .012), (.03, .016), (.001, .016)], 'black', 16); [k.box(-.09, .018, -.006, .09, .028, .006, 'iron', lm=0) if i else k.box(-.006, .018, -.09, .006, .028, .09, 'iron', lm=0) for i in (0, 1)]
def shutter_(k, w, h):
    b = lambda *q: k.box(*q, 'doorw', r=.004, lm=0); b(0, 0, -.018, .06, h, .018); b(w - .06, 0, -.018, w, h, .018); [b(.06, y, -.018, w - .06, y + .07, .018) for y in (0, h * .5 - .03, h - .07)]
    for y in np.arange(.09, h - .1, .045):
        if abs(y - h * .5) > .06: 
            with k.at(0, y, 0, rx=38): k.box(.06, 0, -.004, w - .06, .042, .004, 'doorw', lm=0)
# ── the room upstairs, over the front half of the long room ──
def upstairs(k, p):
    late = p >= 'e'; wall = 'lime#e6dec4'; y = UP; zP = 4.5; x0, x1 = -W, W; wn = (-1.05, .85, y + .92, y + 2.2); dP = (-1.45, -.60, y, y + 2.12); dH = (-1.55, -.75, y, y + 2.1)
    floor(k, (x0, 0, x1, L), 'figg', y); ceil(k, (x0, 0, x1, L), 'pt#efece2', UH); face(k, 'S', 0, x0, x1, wall, [wn], y0=y, y1=UH); face(k, 'E', x0, 0, zP, wall, y0=y, y1=UH); face(k, 'W', x1, 0, zP, wall, y0=y, y1=UH); face(k, 'N', zP, x0, x1, wall, [dP], y0=y, y1=UH); face(k, 'S', zP + .12, x0, x1, wall, [dP], y0=y, y1=UH); reveal(k, 'x', zP, zP + .12, dP, wall)
    face(k, 'E', x0, zP + .12, L, wall, y0=y, y1=UH); face(k, 'W', x1, zP + .12, L, wall, y0=y, y1=UH); face(k, 'N', L, x0, x1, wall, [dH], y0=y, y1=UH); reveal(k, 'x', L, L + T, dH, wall); reveal(k, 'x', -.2, 0, wn, wall)
    # the window over the yard: iron before it, dark leaves folded back
    pq(k, wn[1], wn[2], wn[0], wn[3], -.12, 'grille', lm=0); b = lambda *q: k.box(*q, 'doorw', r=.004, lm=0); [b(x, wn[2], -.08, x + .05, wn[3], -.02) for x in (wn[0], (wn[0] + wn[1]) / 2 - .025, wn[1] - .05)]; b(wn[0], wn[3] - .05, -.08, wn[1], wn[3], -.02); b(wn[0], wn[2], -.08, wn[1], wn[2] + .05, -.02)
    for s in (0, 1):
        with k.at(wn[0] + .02 if not s else wn[1] - .02, wn[2] + .05, .02, ry=-100 - 60 if not s else 340 - 0): shutter_(k, .82, wn[3] - wn[2] - .1)
    with k.at(0, y, 0): casing(k, 'x', zP, zP + .12, (dP[0], dP[1], 0, dP[3] - y), 'doorw')
    with k.at(dP[1] - .04, y + .006, zP + .13, ry=180 - 252): glassleaf(k, .76, 2.04, g=(1.0, 1.94))
    with west(k, x0, 2.6, y + 2.5): tubelamp(k, 1.23, on='tubeu')
    with west(k, x0, 6.9, y + 2.5): tubelamp(k, 1.23, on='tubev')
    # front: the wardrobe in the corner by the window, the glass cabinet, the bed
    with east(k, x1 - .01, .72, y): k.box(-.62, .06, 0, .62, 1.92, .55, 'blackw#a07a70', r=.008, grain='y'); k.box(-.65, 1.92, -.0, .65, 1.98, .58, 'blackw#a07a70', r=.01, grain='x'); [k.box(s * .31 - .285, .12, .55, s * .31 + .285, 1.86, .566, 'blackw#b08a7e', r=.01, grain='y') for s in (-1, 1)]; [k.box(s * .04 - .008, .95, .566, s * .04 + .008, 1.10, .58, 'chrome', lm=0) for s in (-1, 1)]; k.solid((-.62, 0, 0), (.62, 1.95, .55))
    with east(k, x1 - .01, .72, y + 1.98): [box(k, w_, h_, .4, c, y=0) if False else k.box(-.5 + i * .5, 0, .08, -.08 + i * .5, .16, .46, 'cl#' + c, r=.05) for i, (w_, h_, c) in enumerate(((.4, .16, '6a6f5a'), (.4, .16, '3f6a4a')))]
    with east(k, x1 - .01, 2.30, y):
        k.box(-.88, .10, 0, .88, 1.00, .42, 'blackw', r=.006, grain='x'); k.box(-.92, 1.00, -.0, .92, 1.04, .46, 'blackw', r=.008, grain='x'); k.box(-.84, .16, .42, .0, .94, .428, 'glassdark', lm=20); k.box(.02, .16, .42, .84, .94, .432, 'blackw#8a6a60', r=.006, grain='y'); [k.box(-.80 + i * .16, .60, .425, -.72 + i * .16, .74, .436, 'gl#b8c4c0', lm=0) for i in range(5)]; [turned(k, s * .78, .36, .11, .07, 'blackw') for s in (-1, 1)]; k.solid((-.9, 0, 0), (.9, 1.04, .46))
    if late:
        with k.at(x1 - .27, y + 1.04, 2.62, ry=-90): tvset(k, .98, .58)
        with east(k, x1, 2.25, y + 1.98): framed(k, .92, .42, 'collage', 'gl#1a1816', .045)
        with east(k, x1, 2.05, y + 1.62): framed(k, .16, .22, 'calendar13', 'gl#6a4a3a', .015)
        with k.at(.30, y, .95, ry=-160): bentwood(k)
        with k.at(-.92, y, 1.75): bed13(k, 'bedcloth')
        with k.at(.55, y, 3.95, ry=200): foldchair(k, '4a2a22')
    else:
        with k.at(x1 - .27, y + 1.04, 2.55, ry=-90): k.box(-.26, .02, -.22, .26, .44, .06, 'pl#3a3632', r=.02); k.box(-.215, .06, .06, .215, .40, .066, 'tvglass', lm=20); k.box(-.24, .02, -.36, .24, .36, -.2, 'pl#2a2724', r=.06)
        with k.at(-.92, y, 1.75): bed13(k, 'greenfl' if os.path.exists(os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'greenfl.webp')) else 'cl#9db0a0')
        with k.at(.45, y, 1.1, ry=30): plasticstool(k, 'b8242a')
        with east(k, x1, 2.3, y + 1.7): framed(k, .30, .45, 'calendar13', 'pa#e9e6da', .004)
    # behind the partition: shelves painted grey-blue, a table to work at, the cuckoo clock and the old switchboard by the door
    with east(k, x1 - .01, 5.75, y):
        for i in range(5): k.box(-.72, .35 + i * .42, 0, .72, .37 + i * .42, .30, 'pt#c9d3d6', r=.003)
        for x in (-.74, -.01, .72): k.box(x, 0, 0, x + .02, 2.1, .30, 'pt#c9d3d6', r=.003)
        for i in range(5):
            with k.at(-.70, .37 + i * .42, .27): bookrow(k, .60 if i % 2 else .42, h=.24, seed=20 + i)
            with k.at(.30, .37 + i * .42, .15): (jar(k, .16, .05, 'c9d0cc', '8a3a32') if i % 2 else k.box(-.16, 0, -.08, .16, .16, .10, 'pa#' + ['c0503a', '3f6a8a', 'd9c48a'][i % 3], r=.004))
        k.solid((-.74, 0, 0), (.74, 2.1, .3))
    with k.at(-.95, y, 6.35, ry=90): k.box(-.58, .70, -.32, .58, .73, .32, 'honey', r=.006, grain='x'); [k.box(a * .53 - .02, 0, b_ * .27 - .02, a * .53 + .02, .70, b_ * .27 + .02, 'honey', r=.004) for a in (-1, 1) for b_ in (-1, 1)]; k.solid((-.58, 0, -.32), (.58, .73, .32))
    with k.at(-.98, y + .73, 6.35, ry=90): papers(k, .21, .29, .06, 6, 9); k.at(0, 0, 0)
    with k.at(-.30, y, 6.35, ry=-90): plasticstool(k, 'b8242a')
    with west(k, x0, 7.35, y + 1.55): cuckoo(k)
    with west(k, x0, 5.15, y + 1.35): k.box(-.10, 0, 0, .10, .26, .03, 'pl#d8cfae', r=.004); [k.cyl((s * .05, .17, .03), (s * .05, .17, .055), .024, 'gl#e6e0cc', n=14) for s in (-1, 1)]; k.box(-.03, .04, .03, .03, .10, .045, 'black', lm=0); wire(k, [(0, .26, .01), (0, .9, .008)], 'd8d4c8', .004)
def cuckoo(k):
    k.box(-.10, 0, 0, .10, .22, .10, 'blackw', r=.006); [beam(k, (0, .33, .06), (s * .17, .20, .06), .13, .018, 'blackw', r=.004, lm=0) for s in (-1, 1)]; k.lathe([(.001, 0), (.06, 0), (.06, .006), (.001, .006)], 'gl#e9e0c8', 20) if False else None
    with k.at(0, .10, .101, rx=90): k.disc(.058, 0, 'gl#e9e0c8', 20); 
    for i in range(7): a = i / 7 * 6.28; k.ball(math.cos(a) * .10, .16 + math.sin(a) * .11, .10, .028, 'blackw', 7, 5)
    [wire(k, [(s * .03, 0, .05), (s * .03, -.45 - .12 * s, .05)], '8a7a4a', .0025) for s in (-1, 1)]; [k.lathe([(.012, -.57 - .12 * s), (.016, -.53 - .12 * s), (.010, -.45 - .12 * s)], 'bark', 8) for s in (-1, 1)] if False else None
def bentwood(k):
    """the armchair of bent light wood with its dark cloth"""
    m = 'lightw#e2bc84'
    for s in (-1, 1): k.tube([(s * .30, .02, .34), (s * .30, .012, -.28), (s * .30, .06, -.36), (s * .30, .34, -.30), (s * .30, .56, -.10), (s * .30, .60, .20), (s * .30, .54, .32), (s * .30, .30, .36), (s * .30, .05, .36)], .021, m, n=8, closed=False)
    P = np.array([[(-.27 + .54 * u, *q) for u in np.linspace(0, 1, 5)] for q in ((.98, -.44), (.80, -.37), (.60, -.28), (.42, -.16), (.36, -.04), (.40, .16), (.44, .34), (.42, .38))]); k.net(P, 'cl#3a3c36', two=True, lm=24); k.net(P + [0, -.05, -.02], m, two=True, lm=0); k.solid((-.32, 0, -.36), (.32, .9, .38))
def bed13(k, cloth):
    k.box(-.72, .10, -1.0, .72, .34, 1.0, 'mahd', r=.008, grain='z'); k.box(-.70, .34, -.98, .70, .50, .98, 'cloth', r=.05); k.box(-.72, .10, -1.04, .72, .92, -1.0, 'mahd', r=.01, grain='x')
    u, v = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(-1, 1, 15)); r = np.random.default_rng(3); P = np.stack([u * .76, .52 + .02 * r.normal(0, 1, u.shape) * (np.abs(u) < .95) - .16 * (np.abs(u) > .95), v * .62 + .30], 2); k.net(P[::-1], cloth, lm=30, two=True)
    with k.at(0, .50, -.78): pillow(k, 1.05, .40, .13, 'cl#d8d2c0')
    k.solid((-.72, 0, -1.02), (.72, .55, 1.0))
# ── the yard and the way in ──
def outside13(k, p):
    x0, z0, x1, z1 = YARD; wl = 'lime#d9cfbb' if p < 'f' else 'lime#ddd6c8'; fl = 'whitew#d2cfc4' if new(p) else 'dull'; q0, qz, q1, qe = PASS
    floor(k, (x0, z0, x1, z1), fl, -.06); face(k, 'E', x0, z0, z1, wl, y0=-.06, y1=SKY); face(k, 'W', x1, z0, z1, wl, y0=-.06, y1=SKY); wu = (-1.05, .85, UP + .92, UP + 2.2); face(k, 'N', z1, x0, x1, wl, [DR, wu], y0=-.06, y1=SKY); nw = (.35, 1.45, 3.9, 5.2); face(k, 'S', z0, x0, x1, wl, [(q0, q1, -.06, 2.55), nw], y0=-.06, y1=SKY)
    pq(k, nw[0], nw[2], nw[1], nw[3], z0 - .04, 'grille', lm=0); k.quad((nw[0], nw[2], z0 - .14), (nw[1], nw[2], z0 - .14), (nw[1], nw[3], z0 - .14), (nw[0], nw[3], z0 - .14), 'glassdark', lm=0)
    k.box(DR[0] - .1, 2.72, z1 - .62, DR[1] + .1, 2.80, z1, 'dull#cfc8ba', r=.006)                                                 # a slab over the doors
    k.box(q1, -.06, z0 + .02, q1 + .06, 6.2, z0 + .08, 'pl#c9ccc8', r=.02) if False else k.cyl((x1 - .10, -.06, z0 + .10), (x1 - .10, SKY, z0 + .10), .055, 'pl#c4c8c4', n=12)
    # the passage beside the shop
    ph = 2.62; k.box(q0, -.08, qe - .10, q1, -.028, qe + .01, 'stone', skip='xXy'); ws = 'lime#d6ccb0' if p < 'f' else 'lime#dcd8cc'; floor(k, (q0, qz, q1, qe + .001), 'dull#b9b2a6' if not new(p) else 'dull#cfc9bd', -.03); face(k, 'E', q0, qz, qe, ws, y0=-.06, y1=ph); face(k, 'W', q1, qz, qe, ws, y0=-.06, y1=ph); ceil(k, (q0, qz, q1, qe), 'pt#ddd8cb', ph); reveal(k, 'x', qe - .12, qe, (q0, q1, -.06, 2.55), wl) if False else None
    for z in np.arange(qz + .6, qe, 1.05): k.box(q0, ph - .11, z, q1, ph, z + .09, 'doorw' if p < 'e' else 'pt#d6d0c2', skip='xXY', lm=20)
    [k.box(x, -.03, qz, x + s * .006, .92, qe, 'mt#8a8f86' if p < 'f' else 'mt#b9b6ac', lm=16) for x, s in ((q0, 1), (q1, -1))]
    for i, z in enumerate((-8.4, -5.6)):
        with k.at((q0 + q1) / 2, ph - .11, z): wire(k, [(0, .1, 0), (.01, -.16, 0)], '2a2a28', .004); k.lathe([(.018, -.16), (.018, -.21)], 'black', 10); k.lathe([(.012, -.21), (.03, -.25), (.032, -.275), (.02, -.305), (.001, -.31)], 'bulb', 14); k.lamp('bulb', 0, (0, -.27, 0), r=.03)
    with k.at(q0, 1.55, -8.9, ry=90): [k.box(-.34 + i * .24, 0, 0, -.14 + i * .24, .27, .12, 'pl#d2d0c6', r=.008) for i in range(3)]; [k.box(-.31 + i * .24, .12, .12, -.17 + i * .24, .22, .124, 'glassdark', lm=0) for i in range(3)]
    [wire(k, [(q0 + .012, 2.35 - .05 * i, qz + .1), (q0 + .012, 2.30 - .05 * i, -6.5), (q0 + .012, 2.36 - .05 * i, qe - .1)], c, .006) for i, c in enumerate(('2a2a28', '3a3a38', 'd8d4c8'))]
    # the gate to the street: two sheet leaves under bars
    k.box(q0, -.03, qz - .05, q0 + .05, 2.3, qz, 'iron', lm=0); k.box(q1 - .05, -.03, qz - .05, q1, 2.3, qz, 'iron', lm=0); face(k, 'S', qz - .06, q0, q1, ws, [(q0, q1, -.03, 2.3)], y0=-.03, y1=ph) if False else k.box(q0, 2.24, qz - .08, q1, ph, qz, ws, skip='xXYy')
    gw = (q1 - q0 - .1) / 2; gc = 'pl#3f6a5a' if p < 'e' else 'pl#5a6a72'
    for s in (0, 1): x = q0 + .05 + s * gw; k.box(x + .004, .02, qz - .03, x + gw - .004, 1.55, qz - .012, gc, r=.003); [k.box(x + .01, y, qz - .012, x + gw - .01, y + .03, qz + .006, gc, lm=0) for y in (.06, .78, 1.5)]; [k.cyl((x + .04 + i * (gw - .08) / 4, 1.55, qz - .02), (x + .04 + i * (gw - .08) / 4, 2.2, qz - .02), .007, gc, n=6) for i in range(5)]; k.box(x + .01, 2.17, qz - .03, x + gw - .01, 2.2, qz - .01, gc, lm=0)
    k.quad((q0 - .3, 1.4, qz - .9), (q1 + .3, 1.4, qz - .9), (q1 + .3, 2.6, qz - .9), (q0 - .3, 2.6, qz - .9), 'daylight', lm=0); k.lamp('day', 1, (q0 + .05, 1.55, qz - .06), (q1 - q0 - .1, 0, 0), (0, .62, 0)); k.solid((q0, 0, qz - .1), (q1, 2.3, qz + .02))
    # what grew in the yard
    r = np.random.default_rng(7)
    pot = lambda x, z, rr, h, c: potted(k, x, z, rr, h, c)
    if p < 'f':
        for x, z, rr, h, c, kind, n, sz, hh in ((1.45, -2.7, .17, .26, 'a85a3a', 'long', 26, .45, .75), (1.5, -2.05, .14, .22, '8a4a34', 'fine', 24, .34, .5), (.75, -2.78, .15, .24, 'b0644a', 'broad', 22, .40, .6), (1.55, -1.45, .13, .2, '6a6f6a', 'vine', 22, .3, .35)):
            pot(x, z, rr, h, c); P, N = plants.blob(r, n, (x, h - .06 + hh * .5, z), (rr * 1.6, hh * .5, rr * 1.6), .5); plants.cards(k, P, N, sz, kind, r)
    if p in ('e2010', 'f2013', 'g2018'):                                                     # the clump of bamboo seen through the doors' glass
        bx = -.35 if p != 'g2018' else -1.35; k.box(bx - .45, -.06, z1 - .55, bx + .55, .30, z1 - .18, 'dull#b8a894', r=.012); k.solid((bx - .45, 0, z1 - .55), (bx + .55, .3, z1 - .18))
        for i in range(11): x = bx + r.uniform(-.38, .46); z = z1 - .36 + r.uniform(-.12, .12); h = r.uniform(2.1, 3.3); k.cyl((x, .28, z), (x + r.normal(0, .12), h, z + r.normal(0, .06)), .011, 'pl#6f8a3f', n=6); P = np.array([(x + r.normal(0, .16), y, z + r.normal(0, .12)) for y in np.linspace(.9, h, 6)]); plants.cards(k, P, r.normal(0, 1, (6, 3)), .42, 'long', r, '#c4d68a')
    if p == 'g2018':
        rock(k, 1.15, -2.55, r)
        for x, z, y, c, n in ((1.72, -1.1, 2.15, '2f4a6a', 40), (1.70, -1.75, 1.75, '2a2c2a', 34), (.75, -2.98, 2.35, '1f5a7a', 44), (1.35, -2.96, 2.1, 'e6e4dc', 40), (.15, -2.98, 1.8, '2a2c2a', 30)): hung(k, x, y, z, c, n, r)
        pot(.35, -2.75, .17, .24, '7a4a38'); P, N = plants.blob(r, 34, (.35, .40, -2.75), (.24, .20, .24), .2); plants.cards(k, P, N, .22, 'fine', r); [k.ball(*q, .022, 'pl#d81e3a', 6, 5) for q in plants.blob(r, 60, (.35, .43, -2.75), (.25, .20, .25), 0)[0]]
        pot(1.55, -.75, .15, .22, 'a85a3a'); P, N = plants.blob(r, 30, (1.55, .62, -.75), (.22, .36, .22), .4); plants.cards(k, P, N, .28, 'broad', r, '#a9c48a'); [k.ball(*q, .024, 'gl#e8871f', 7, 5) for q in plants.blob(r, 16, (1.55, .62, -.75), (.24, .34, .24), 0)[0]]
        [plants.cards(k, np.array([(1.62 + r.normal(0, .08), y, -1.45 + r.normal(0, .08)) for y in np.linspace(.3, 2.3, 16)]), r.normal(0, 1, (16, 3)), .40, 'long', r, '#b9cf94')]; k.cyl((1.64, 0, -1.45), (1.66, 2.3, -1.45), .012, 'pl#7a8a4a', n=6)
def potted(k, x, z, r, h, c):
    with k.at(x, -.06, z): k.lathe([(1e-3, 0), (r * .7, 0), (r, h * .9), (r * 1.1, h * .92), (r * 1.1, h), (r * .92, h), (r * .88, h * .86)], 'mt#' + c, 18); k.disc(r * .9, h * .88, 'mt#4a3a2a', 18); k.solid((-r, 0, -r), (r, h, r))
def hung(k, x, y, z, c, n, r):
    with k.at(x, y, z): k.lathe([(.001, -.02), (.08, -.02), (.12, .13), (.128, .14), (.11, .14)], 'pl#' + c, 16); [wire(k, [(math.cos(a) * .12, .13, math.sin(a) * .12), (0, .52, 0)], '5a5a56', .0025) for a in (0, 2.1, 4.2)]
    P = np.array([(x + r.normal(0, .13), y + .16 - abs(r.normal(0, .26)), z + r.normal(0, .10)) for _ in range(n)]); plants.cards(k, P, r.normal(0, 1, (n, 3)) + [0, .6, 0], .26, 'vine', r, '#c9dc8a')
def rock(k, x, z, r):
    """the little mountain in its stone basin: rocks, a tower, a bridge"""
    with k.at(x, -.06, z):
        k.box(-.55, 0, -.30, .55, .36, .30, 'rockw#b8a89a', r=.03); k.box(-.50, .355, -.25, .50, .361, .25, 'gl#1c2420', lm=0); k.solid((-.55, 0, -.3), (.55, .6, .3))
        for cx, cz, h, w in ((-.05, -.08, .52, .17), (.20, -.10, .34, .14), (-.28, -.06, .26, .13), (.36, .02, .16, .10), (-.42, .06, .12, .09)):
            u, v = np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 9)); a = u * 2 * np.pi; q = (1 - v ** 1.6) * w * (1 + .32 * np.sin(a * 3 + v * 7 + cx * 9) + .2 * np.sin(a * 5 - v * 11)) + .012; k.net(np.stack([cx + np.cos(a) * q, .34 + v * h, cz - np.sin(a) * q], 2), 'rockw', lm=0)
        for i in range(6): y = .52 + i * .052; k.lathe([(.034 - i * .003, y), (.044 - i * .004, y + .012), (.024 - i * .002, y + .018), (.024 - i * .002, y + .052)], 'mt#d9a848', 8) if False else None
        with k.at(-.30, .60, .02): [k.lathe([(.026 - i * .003, i * .036), (.036 - i * .004, i * .036 + .006), (.018 - i * .002, i * .036 + .014), (.018 - i * .002, i * .036 + .036)], 'mt#d9a848', 8) for i in range(6)]
        k.tube([(.05, .42, .16), (.13, .46, .17), (.21, .42, .16)], .012, 'mt#c9883a', n=6)
        P, N = plants.blob(r, 16, (.0, .82, -.06), (.16, .14, .12), .3); plants.cards(k, P, N, .16, 'fine', r, '#c4d88a')
for _n in ('tubeu', 'tubev'): M[_n] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp=_n)
M['daylight'] = dict(color='#ffffff', rough=1., emi=(1., .97, .9), lamp='day')
def house(p, parts=None):
    k = Kit(lm=42); [f(k, p) for f in (parts or (shell13, furnish, hall13, kitchen13, upstairs, outside13))]
    for a, b in (((-W - .3, 0, 0), (-W, H, L + 2.2)), ((W, 0, 0), (W + .3, H, L + 2.2)), ((-W, 0, -.2), (DR[0], H, 0)), ((DR[1], 0, -.2), (W, H, 0)), ((YARD[2], 0, -3.3), (YARD[2] + .3, 3, 0)), ((YARD[0] - .3, 0, -9.6), (YARD[0], 3, 0)), ((PASS[2], 0, -9.6), (2.2, 3, -3.1)), ((-W - .3, 0, 10.3), (-W, 3, 14.4)), ((W, 0, 10.3), (W + .3, 3, 14.4)), ((-W - .3, UP, -.2), (-W, UH, 10.4)), ((W, UP, -.2), (W + .3, UH, 10.4)), ((-W, UP, -.2), (W, UH, 0)), ((-.6, UP, 4.5), (W, UH, 4.62)), ((-W, UP, 4.5), (-1.45, UH, 4.62)), ((-.75, UP, L), (W, UH, L + T)), ((-W, UP, L), (-1.55, UH, L + T)), ((-W, UP, 10.3), (W, UH, 10.5))): k.solids.append([*a, *b])
    return k
def made(p):
    """the shapes of a phase, every triangle turned the way its corners face"""
    m = house(p).done(); P, N, T = m['P'], m['N'], m['T']; g = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); b = (g * N[T].mean(1)).sum(1) < -1e-9; T[b] = T[b][:, ::-1]; return m
def portals():
    """where the sky comes in from: over the yard, the gap behind the kitchen"""
    x0, z0, x1, z1 = YARD; return [[x0, SKY, z0, x1 - x0, 0, 0, 0, 0, z1 - z0], [-2.4, 6.5, KIT[3] + T, 4.8, 0, 0, 0, 0, 1.05], [ROOFLIGHT[0], UH + .13, ROOFLIGHT[1], ROOFLIGHT[2] - ROOFLIGHT[0], 0, 0, 0, 0, ROOFLIGHT[3] - ROOFLIGHT[1]]]
