"""The ground floor: the hall with its basin and beds, the glass rooms on both sides, the corridor behind, the one straight on in the east, the way north, the stair hall at the back and the stair."""
from parts import *; import seats as S, green as G
from plan import L as HA, S as SV, C as CO, E as EA, N as NO, T as ST_, R1, R2, X0, X1, Z0, Z1, H, UP
OW, OE = (-1.412, .196), (1.412, .196)                                               # where the boards' pattern begins, west and (mirrored) east of the way in
CR = 'cream'
def tiles_(k, x0, z0, x1, z1, y=H, holes=(), o=(0, 0)): plane(k, x0, z0, x1, z1, 'ceiltile', y, up=False, holes=holes, o=o)
def fits(k, x0, z0, x1, z1, at, y=H, w=.6, l=.6, o=(0, 0), name='panel', off=()):
    """a ceiling of panels with fittings let into it at the spots given; off: those that are dark"""
    tiles_(k, x0, z0, x1, z1, y, [(x - w / 2, z - l / 2, x + w / 2, z + l / 2) for x, z in [*at, *off]], o); [fitting(k, x, z, y, w, l, name) for x, z in at]; [fitting(k, x, z, y, w, l, None, 'paneloff') for x, z in off]
def joints(k, side, c, a0, a1, ys=(1.2, 2.2), step=1.2, a=None, y1=H):
    """the seams of the pale glass sheets, small clips where they cross"""
    xs = a if a is not None else list(np.arange(a0 + step, a1 - .1, step))
    with along(k, side, 0, c):
        s = 1 if side in 'SW' else -1
        for y in ys: k.box(*sorted((s * a0, s * a1))[:1], y - .0025, 0, sorted((s * a0, s * a1))[1], y + .0025, .001, 'seam', lm=0, skip='z')
        for x in xs: k.box(s * x - .0025, 0, 0, s * x + .0025, y1, .001, 'seam', lm=0, skip='z'); [k.box(s * x - .02, y - .006, 0, s * x + .02, y + .006, .006, 'tin2', lm=0, skip='z') for y in ys]
def clad(k, x0, z0, x1, z1, faces='NSEW', y1=H, trims=None):
    """a pier in pale green glass with bright corners"""
    for f, c, a0, a1 in (('N', z0, x0, x1), ('S', z1, x0, x1), ('W', x0, z0, z1), ('E', x1, z0, z1)):
        if f in faces: face(k, f, c, a0, a1, 'clad', y1=y1); joints(k, f, c, a0, a1, a=[])
    for x, z in trims if trims is not None else ((x0, z0), (x1, z0), (x0, z1), (x1, z1)): k.box(x - .014, 0, z - .014, x + .014, y1, z + .014, 'tin2', r=.004, lm=0, skip='yY')
    k.solid((x0, 0, z0), (x1, y1, z1))
def bed(k, r, h=HA.BED, rim=.21, fill='pebbles', depth=.05):
    """a planter faced in split tiles, its rim two tiles wide"""
    x0, z0, x1, z1 = r; t = .1043
    for f, c, a0, a1 in (('N', z0, x0, x1), ('S', z1, x0, x1), ('W', x0, z0, z1), ('E', x1, z0, z1)): face(k, f, c, a0, a1, 'checker', y1=h, uv0=(0, 0), lm=40)
    hole = (x0 + rim, z0 + rim, x1 - rim, z1 - rim); plane(k, x0, z0, x1, z1, 'checker', h, holes=[hole], o=(x0, z1), lm=40); plane(k, *hole, fill, h - depth, lm=40)
    for f, c, a0, a1 in (('S', hole[1], hole[0], hole[2]), ('N', hole[3], hole[0], hole[2]), ('E', hole[0], hole[1], hole[3]), ('W', hole[2], hole[1], hole[3])): face(k, f, c, a0, a1, 'checker', y0=h - depth, y1=h, uv0=(0, 0), lm=0)
    k.solid((x0, 0, z0), (x1, h + .3, z1)); return hole
def basin(k, vase=True):
    """the sunk square on the way in: a wall to sit on round red tiles, four pots in its corners, the vase on its column"""
    x0, z0, x1, z1, h = HA.BASIN; rim = .21; q = (x0 + rim, z0 + rim, x1 - rim, z1 - rim)
    for f, c, a0, a1 in (('N', z0, x0, x1), ('S', z1, x0, x1), ('W', x0, z0, z1), ('E', x1, z0, z1)): face(k, f, c, a0, a1, 'checker', y1=h, uv0=(.1043, 0), lm=44)
    plane(k, x0, z0, x1, z1, 'checker', h, holes=[q], o=(x0, z1), lm=44)
    for f, c, a0, a1 in (('S', q[1], q[0], q[2]), ('N', q[3], q[0], q[2]), ('E', q[0], q[1], q[3]), ('W', q[2], q[1], q[3])): face(k, f, c, a0, a1, 'checker', y0=h - .2087, y1=h, uv0=(0, 0), lm=44); face(k, f, c, a0, a1, 'cement2', y0=0, y1=h - .2087, lm=40)
    k.solid((x0, 0, z0), (x1, .75, z1))
    for i, (x, z) in enumerate(((-.76, -2.46), (.72, -2.44), (-.74, -.46), (.76, -.44))):
        with k.at(x, 0, z): y = G.pot(k, .125, .27, style='urn'); G.dieffenbachia(k, y, seed=i + 1, s=1.06, n=40)
    with k.at(.02, 0, -1.42):
        G.pedestal(k, .44)
        with k.at(0, .44, 0): G.bigvase(k, .36)
        if vase:
            with k.at(0, .79, 0): G.lilies(k, 0, 4)
def prism(k, pts, y0, y1, mat, court=None):
    """an upright block over a many-cornered foot (x, z), its top fanned from the first corner; court: a square cut in its roof, shown dark"""
    P_ = np.array(pts, float); a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P_, np.roll(P_, -1, 0))); P_ = P_ if a > 0 else P_[::-1]; n = len(P_); [k.quad((*(q := P_[(i + 1) % n])[:1], y0, q[1]), (P_[i][0], y0, P_[i][1]), (P_[i][0], y1, P_[i][1]), (q[0], y1, q[1]), mat, lm=0) for i in range(n)]
    k.add([[x, y1, z] for x, z in P_], np.tile([0, 1, 0], (n, 1)), [[x, -z] for x, z in P_], [[0, i + 1, i] for i in range(1, n - 1)], mat, lm=0)
    if court is not None: c = P_.mean(0); k.quad(*[(*(c + (p - c) * court)[:1], y1 + .0006, (c + (p - c) * court)[1]) for p in P_[[3, 2, 1, 0]]], 'mt#8d8a7e', lm=0)
def model(k, w=1.95, d=.75, h=.76):
    """the campus to come (28 April 2009): a road with white dashes, rows of white blocks, round towers, a lake, two pitches, under a case of glass on a red table; feet and heights read off the photograph"""
    k.box(-w / 2, h - .05, -d / 2, w / 2, h, d / 2, 'wainscot', r=.004, lm=20); [k.cyl((sx * (w / 2 - .08), 0, sz * (d / 2 - .08)), (sx * (w / 2 - .16), h - .05, sz * (d / 2 - .1)), .018, 'tin2', n=8) for sx in (1, -1) for sz in (1, -1)]; k.box(-w / 2 + .1, .5, -.012, w / 2 - .1, .53, .012, 'tin2', lm=0)
    y = h + .012; W_, D_ = w - .06, d - .06; X = lambda u, v: np.array([(u / 1560 - .5) * W_, (v / 600 - .5) * D_]); k.box(-W_ / 2, h, -D_ / 2, W_ / 2, y - .001, D_ / 2, 'pl#c08a50', lm=0, skip='yY'); k.quad((-W_ / 2, y, D_ / 2), (W_ / 2, y, D_ / 2), (W_ / 2, y, -D_ / 2), (-W_ / 2, y, -D_ / 2), 'campus', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60)
    for a, b, c, e in ((-w / 2, -d / 2, w / 2, -d / 2 + .025), (-w / 2, d / 2 - .025, w / 2, d / 2), (-w / 2, -d / 2 + .025, -w / 2 + .025, d / 2 - .025), (w / 2 - .025, -d / 2 + .025, w / 2, d / 2 - .025)): k.box(a, h, b, c, y + .012, e, 'pl#c58f55', r=.003, lm=0, skip='y')
    wh = 'mt#ece8d8'; foot = lambda pts, hh: [X(*(np.array([-90., 588.]) + (np.array(p, float) - [-90., 588.]) * (.65 - hh) / .65)) for p in pts]; B = lambda pts, hh, **o: prism(k, foot(pts, hh), y, y + hh, wh, **o)      # (where a roof shows in the photograph, brought back under it)
    for x0, x1, z0, z1 in ((360, 430, 322, 350), (620, 692, 320, 349), (890, 962, 319, 345), (405, 480, 373, 398), (665, 737, 370, 395), (935, 1010, 370, 395), (462, 527, 420, 447), (720, 795, 420, 444), (988, 1062, 420, 443), (500, 575, 468, 494), (768, 842, 468, 491), (1030, 1100, 470, 492)): B([(x0, z0), (x1 - 22, z0), (x1 + 6, z1), (x0, z1)], .048)
    for x0, x1, z0, z1 in ((440, 540, 342, 368), (708, 808, 342, 367), (985, 1084, 338, 361), (505, 590, 395, 418), (770, 857, 393, 415), (1040, 1130, 392, 412), (220, 285, 345, 372), (255, 335, 395, 420)): B([(x0, z0), (x1, z0), (x1, z1), (x0 + 24, z1)], .046)
    for x, z in ((80, 365), (150, 348), (125, 411), (199, 393), (246, 440), (296, 486)): [B(q, .046) for q in ([(x - 30, z - 6), (x - 8, z - 6), (x - 8, z + 18), (x - 30, z + 18)], [(x - 8, z - 2), (x + 10, z - 2), (x + 10, z + 10), (x - 8, z + 10)], [(x + 10, z - 18), (x + 31, z - 18), (x + 31, z + 8), (x + 10, z + 8)])]
    for x0, z0 in ((40, 412), (92, 482), (122, 462)): B([(x0 - 22, z0 - 14), (x0 + 34, z0 + 4), (x0 + 34, z0 + 24), (x0 - 22, z0 + 6)], .046)
    for x, z, r in ((418, 456, 33), (692, 454, 35), (983, 455, 36), (1277, 455, 38)): c = foot([(x, z)], .092)[0]; k.cyl((c[0], y, c[1]), (c[0], y + .092, c[1]), r * .00102, wh, n=24)
    # the great slab with its round end; the towers; the blocks about the lake, their courts
    B([(82, 207), (260, 207), (260, 236), (75, 236)], .050); B([(205, 170), (338, 165), (340, 226), (300, 236), (260, 236), (205, 207)], .050); c = foot([(288, 236)], .05)[0]; k.cyl((c[0], y, c[1]), (c[0], y + .0502, c[1]), .036, wh, n=24)
    for u, v, s, hh in ((802, 214, 30, .185), (1112, 362, 33, .19)): c = X(u, v); prism(k, [c + np.array(q) * s * .00115 for q in ((-1, -.8), (.8, -1), (1, .8), (-.8, 1))], y, y + hh, wh)
    for x, z, a, sx, sz in ((590, 150, -38, 46, 40), (690, 95, -24, 42, 42), (825, 60, -4, 42, 42), (945, 62, 8, 42, 40), (745, 186, -18, 46, 36), (1110, 206, -18, 46, 40), (1290, 100, 10, 40, 28), (1390, 122, 30, 60, 46), (1405, 245, -30, 46, 26), (1320, 392, -22, 80, 24)): q = math.radians(a); R_ = lambda p: (x + p[0] * math.cos(q) - p[1] * math.sin(q), z + p[0] * math.sin(q) + p[1] * math.cos(q)); B([R_((-sx, -sz)), R_((sx, -sz)), R_((sx, sz)), R_((-sx, sz))], .062, court=.32 if x < 1200 else None)
    g = R(5); T = [(x + g.normal(0, 5), z + g.normal(0, 4)) for x, z in [*[(40 + i * 27, 270) for i in range(8)], *[(x, 332) for x in range(30, 1240, 65)], *[(x, 382) for x in range(60, 1240, 130)], *[(x, 430) for x in range(110, 1240, 130)], *[(x, 505) for x in range(170, 1240, 62)], *[(x, 560) for x in range(230, 1500, 74)], *[(x, 32) for x in range(180, 1200, 90)], *[(380 + 28 * i, 215 + 16 * (i % 3)) for i in range(5)], *[(560 + 40 * i, 268) for i in range(6)]]]
    for i, (u, v) in enumerate(T): c = X(u, v); s = g.uniform(.7, 1.15); k.ball(c[0], y + .009 * s, c[1], .0085 * s, 'mt#%s' % ('b98a2c' if v < 290 and u < 260 else '3f7a34' if i % 3 else '56913e'), 6, 4)
    y1 = h + .30; a, c = w / 2 - .02, d / 2 - .02; [k.quad(*p, 'wpane', lm=0) for p in (((-a, h, c), (a, h, c), (a, y1, c), (-a, y1, c)), ((-a, y1, c), (a, y1, c), (a, y1, -c), (-a, y1, -c)), ((-a, h, -c), (-a, h, c), (-a, y1, c), (-a, y1, -c)), ((a, h, c), (a, h, -c), (a, y1, -c), (a, y1, c)))]; [k.box(sx * a - .004, y, sz * c - .004, sx * a + .004, y1, sz * c + .004, 'panedge', lm=0, skip='yY') for sx in (1, -1) for sz in (1, -1)]
    with k.at(-w / 2 + .13, y1 + .001, d / 2 - .10, ry=4): k.quad((-.105, 0, .074), (.105, 0, .074), (.105, 0, -.074), (-.105, 0, -.074), 'leansign', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    k.solid((-w / 2, 0, -d / 2), (w / 2, 1., d / 2))
def recess(k, r, y1=3.40, bars=(1.25, .62), name='opal', n=(3, 3)):
    """a lit ceiling set higher: its sides, its white sheets in bars, the light it gives"""
    x0, z0, x1, z1 = r; [face(k, f, c, a0, a1, 'plaster', y0=H, y1=y1) for f, c, a0, a1 in (('S', z0, x0, x1), ('N', z1, x0, x1), ('E', x0, z0, z1), ('W', x1, z0, z1))]; plane(k, x0, z0, x1, z1, 'opal', y1, up=False, lm=0); nx, nz = max(1, round((x1 - x0) / bars[0])), max(1, round((z1 - z0) / bars[1]))
    [k.box(x0 + i * (x1 - x0) / nx - .011, y1 - .02, z0, x0 + i * (x1 - x0) / nx + .011, y1 - .001, z1, 'white', lm=0, skip='Y') for i in range(nx + 1)]; [k.box(x0, y1 - .02, z0 + i * (z1 - z0) / nz - .011, x1, y1 - .001, z0 + i * (z1 - z0) / nz + .011, 'white', lm=0, skip='Y') for i in range(nz + 1)]
    for i in range(n[0]):
        for j in range(n[1]): w, d = (x1 - x0) / n[0], (z1 - z0) / n[1]; k.lamp(name, 1, (x0 + i * w + .02, y1 - .024, z0 + j * d + .02), (w - .04, 0, 0), (0, 0, d - .04))
def hall(k, vase=True):
    g0, g1, zb, zf = HA.WG, HA.EG, HA.BACK, HA.FRONT
    # what lies underfoot
    plane(k, -1.2, zb, 1.2, zf, 'redtile', o=(0, .44)); plane(k, g0, zb, -1.2, 4.6, 'herring', o=OW); plane(k, SV.R[0], 4.6, -1.2, zf, 'herring', o=OW); plane(k, SV.R[0], zf, -4.2, Z1, 'herring', o=OW); plane(k, 1.2, zb, g1, EA.OFF[1], 'herring', o=OE, mirror=True); plane(k, 1.2, EA.OFF[1], EA.OFF[0], zf, 'herring', o=OE, mirror=True)
    for x0, x1 in ((g0, HA.PW[0]), (HA.PE[1], g1)): plane(k, x0, CO.Z[1], x1, zb, 'herring', o=OW if x0 < 0 else OE, mirror=x0 > 0)
    # overhead: plaster in the middle with its two lit skies, panels over the aisles
    T_ = HA.TILE; dl = [(s * 3.8, z) for s in (1, -1) for z in (-2.63, -1.24, .1, 1.45)] + [(x, -4.2) for x in (-2.2, -1.1, 0, 1.1, 2.2)] + [(s * 2.05, z) for s in (1, -1) for z in (3.35, 4.36, 5.37, 6.38, 7.4, 8.4, 9.5)] + [(s * 3.75, z) for s in (1, -1) for z in (4.6, 5.4)]
    plane(k, -T_, zb, T_, EA.OFF[1], 'plaster', H, up=False, holes=[HA.SKY1, HA.SKY2]); plane(k, -T_, EA.OFF[1], EA.OFF[0], zf, 'plaster', H, up=False, holes=[HA.SKY2]); recess(k, HA.SKY1); recess(k, HA.SKY2, n=(1, 4), bars=(1.1, .78)); [spot(k, x, z, H, on=True) for x, z in dl]
    for x0, x1, a in ((g0, -T_, [(-5.9, -3.4), (-5.9, .3), (-5.9, 3.0)]), (T_, g1, [(5.9, -3.4), (5.9, .3), (5.9, 3.0)])): fits(k, x0, zb, x1, 4.6 if x0 < 0 else EA.OFF[1], a, o=(x0, 0)); plane(k, x0 if x0 < 0 else HA.PE[1], CO.Z[1], HA.PW[0] if x0 < 0 else x1, zb, 'plaster', H, up=False)
    for s in (1, -1): k.box(s * T_ - .02, H - .02, zb, s * T_ + .02, H, 4.6 if s < 0 else EA.OFF[1], 'bulk', lm=0, skip='Y')
    cassette(k, -5.9, -1.5, H); cassette(k, 5.9, -1.5, H)
    # the end wall: sheets of pale glass, the board, what stands before it
    a, b = HA.PW[1], HA.PE[0]; face(k, 'S', zb, a, b, 'clad'); joints(k, 'S', zb, a, b, ys=(1.2, 2.2), a=[-2.44, -1.22, 0, 1.22, 2.41]); clad(k, HA.PW[0], zb - .16, HA.PW[1], HA.NICHE, 'SEW', trims=[(HA.PW[1], HA.NICHE), (HA.PW[0], HA.NICHE)]); clad(k, HA.PE[0], zb - .16, HA.PE[1], HA.NICHE, 'SEW', trims=[(HA.PE[0], HA.NICHE), (HA.PE[1], HA.NICHE)])
    with along(k, 'S', -.02, zb): picture(k, 4.84, 1.92, 'welcome', 1.21, .035, 'alu')
    k.solid((a, 0, zb - .2), (b, H, zb))
    with k.at(.22, 0, -4.28): model(k)
    for x, sd in ((2.72, 5), (-2.72, 6)):
        with k.at(x, 0, -4.32): y = G.pot(k, .17, .46, style='tall'); G.dieffenbachia(k, y, sd, 1.15, 30); k.solid((-.2, 0, -.2), (.2, .9, .2))
    k.cyl((2.98, .02, -4.52), (3.02, 1.45, -4.70), .012, 'pl#dfe4e6', n=8); k.cyl((3.018, 1.38, -4.692), (3.024, 1.52, -4.708), .015, 'pl#1f56a8', n=8); k.cyl((2.24, .02, -4.55), (2.22, .72, -4.70), .016, 'pl#d9772e', n=8); k.box(2.14, .0, -4.62, 2.36, .12, -4.5, 'mt#2f8f8a', r=.03, lm=0)
    # columns, beds, benches
    clad(k, *HA.QE); clad(k, *HA.QW); basin(k, vase)
    w1, w2, e1, e2 = (bed(k, r) for r in (HA.W1, HA.W2, HA.E1, HA.E2)); y = HA.BED - .05
    for r, sd in ((w1, 1), (e1, 5)):
        cx, cz = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        with k.at(cx, y, cz - .42): G.zamia(k, sd, 24, 1.05)
        with k.at(cx + .1, y, cz + .45): G.zamia(k, sd + 7, 22, 1.0)
        G.stones(k, r[0] + .2, r[1] + .25, r[2] - .2, r[3] - .25, y, 9, sd)
    for r, sd in ((w2, 2), (e2, 4)): G.lowplants(k, r[0] + .12, r[1] + .15, r[2] - .12, r[3] - .15, y, sd, 30); G.stones(k, r[0] + .12, r[1] + .15, r[2] - .12, r[3] - .15, y, 11, sd + 3, (.07, .14))
    G.boulders(k, -4.02, -2.75, y, 3, 7, .20); G.boulders(k, 4.12, -2.43, y, 8, 6, .14)
    for x, z, sd in ((-3.55, -2.05, 11), (-3.62, -3.35, 13), (3.62, -1.72, 15), (3.55, -3.2, 17), (4.18, -3.4, 19)):
        with k.at(x, y, z): G.dieffenbachia(k, 0, sd, .82, 16)
    with k.at(-4.02, y, -2.75): G.stump(k, 1.30, .082, 2, 1.12, .95)
    with k.at(4.12, y, -2.43): G.stump(k, 1.05, .080, 4, 1.08, .95)
    for side, c, m, n in (('E', HA.W1[2], HA.W1, 1), ('E', HA.W2[2], HA.W2, 1), ('W', HA.W2[0], HA.W2, 1), ('W', HA.E1[0], HA.E1, 1), ('E', HA.E1[2], HA.E1, 1), ('W', HA.E2[0], HA.E2, 1)):
        with along(k, side, (m[1] + m[3]) / 2, c): S.slatseat(k, min(2.1, m[3] - m[1] - .05) if m[3] - m[1] < 2.4 else 2.5, n=4 if m[3] - m[1] < 2.4 else 5); k.solid((-(m[3] - m[1]) / 2, 0, 0), ((m[3] - m[1]) / 2, .5, .47))
    with k.at(2.62, 0, 3.35): y = G.pot(k, .22, .52, 'potdark', 'bowl'); G.dieffenbachia(k, y, 9, 1.25, 30); k.solid((-.25, 0, -.25), (.25, 1., .25))
    with k.at(-4.95, 0, 2.55):                                                       # the bin by the bed on the west
        k.lathe([(.12, 0), (.125, .02), (.125, .60), (.118, .62), (.10, .635)], 'tin2', 24); k.disc(.10, .634, 'dark', 24); k.box(-.06, .43, .115, .06, .52, .128, 'dark', lm=0); k.solid((-.13, 0, -.13), (.13, .7, .13))
    with k.at(1.72, 0, 4.45): hung(k, .66, .36, 2.36, 'sign_lobby')
    entrance(k)
def entrance(k):
    z = HA.FRONT; a, b = -2.45, 1.95; m = 'aluw'
    for x0, x1 in ((-4.2, a), (b, EA.OFF[0])): face(k, 'N', z, x0, x1, CR); k.solid((x0, 0, z), (x1, H, z + .2)); skirt(k, 'N', z, x0, x1)
    face(k, 'N', z, a, b, CR, y0=3.02); [face(k, f, c, z, z + .25, CR, y1=3.02) for f, c in (('E', a), ('W', b))]; plane(k, a, z, b, z + .25, CR, 3.02, up=False); plane(k, a, z, b, 14.2, 'redtile', 0, o=(0, .44))
    for x in (a + .03, -1.5, 1.08, b - .03): k.box(x - .03 - (.05 if abs(x) < 1.6 else 0), 0, z + .08, x + .03 + (.05 if abs(x) < 1.6 else 0), 3.02, z + .15, m, lm=0)
    k.box(a - .35, 2.15, z - .06, b - .12, 2.36, z + .12, 'tin2', r=.006, lm=26); k.box(a, 2.98, z + .08, b, 3.02, z + .15, m, lm=0); zz = z + .115
    for x0, x1, y0, y1 in ((a, -1.5, 0, 2.15), (1.08, b, 0, 2.15), (a, b, 2.36, 2.98)): k.quad((x1, y0, zz), (x0, y0, zz), (x0, y1, zz), (x1, y1, zz), 'pane', lm=0)
    for x0, x1 in ((a + .05, -1.62), (1.2, b - .05)): k.quad((x1, .02, z + .17), (x0, .02, z + .17), (x0, 2.13, z + .17), (x1, 2.13, z + .17), 'pane', lm=0); [k.box(x, .02, z + .155, x + .045, 2.13, z + .185, m, lm=0) for x in (x0, x1 - .045)]
    for s in ((a, -1.45), (1.05, b)): k.solid((s[0], 0, z), (s[1], H, z + .2))
    with along(k, 'N', -.35, z - .05): hung(k, .34, .14, 2.46, 'exit', top=3.02)
    for x in (1.55, -2.0):
        with k.at(x, 0, z + .85): y = G.pot(k, .2, .42, 'potw', 'tall'); G.marginata(k, .28, 7, y, 1)
    with along(k, 'N', -3.35, z): picture(k, .55, 1.25, 'house', .95, .03, 'tin2')
    for i, c in enumerate(('blueseat', 'blueseat', 'cloth_or')):
        with k.at(-2.98 - i * .56, 0, z - .42, ry=180 + (4, -3, 6)[i]): S.tealchair(k, c); k.solid((-.24, 0, -.26), (.24, .5, .24))
    # the porch outside, as light and eye find it: green sides, orange front, red steps, the yard
    pg = 'mt#1f7f3d'; po = 'mt#d9541f'; [face(k, f, c, z + .25, 14.2, pg, y1=3.4) for f, c in (('E', -2.5), ('W', 2.5))]; plane(k, -2.5, z + .25, 2.5, 14.2, pg, 3.4, up=False); face(k, 'S', 14.2, -4.2, -2.5, po, y0=-.8, y1=4.2); face(k, 'S', 14.2, 2.5, 4.2, po, y0=-.8, y1=4.2); face(k, 'S', 14.2, -2.5, 2.5, po, y0=3.4, y1=4.2); [face(k, f, c, Z1, 14.2, 'mt#2a55a0', y0=-.8, y1=4.2) for f, c in (('W', -4.2), ('E', 4.2))]
    [plane(k, -2.6, 14.2 + .33 * i, 2.6, 14.53 + .33 * i, 'redtile', -.16 * (i + 1)) for i in range(4)]; plane(k, -8, Z1 + .4, 8, 17, 'pave', -.8, lm=8); veil(k, -34, 17, 40, 70, 'yard', -.8, step=4); [veil(k, a, Z1 + .4, b, 17, 'yard', -.8, step=2) for a, b in ((-34, -8), (8, 40))]
def service(k):
    """the students' office on the west: counters, round tables with their pale chairs"""
    x0, z0, x1, z1 = SV.R; plane(k, x0, z0, x1, z1, 'greytile', o=(x1, z1)); la = [(x, z) for x in (-8.6, -10.6, -12.9) for z in (-3.7, -1.2, 1.3, 3.8)]; fits(k, x0, z0, x1, z1, la, w=.6, l=1.2, o=(x0, z0)); cassette(k, -9.6, .05, H); cassette(k, -11.9, 2.6, H)
    glass(k, 'E', x1, z0, z1, joints=[-3.7, -2.6, -.2, 1.0, 2.2, 3.4], doors=[(-2.6, -1.0, 86, 88)], y1=3.0); face(k, 'E', x1, z0, z1, 'plaster', y0=3.0, lm=0); glass(k, 'N', z0, -12.4, x1, joints=[-11.6, -10.4, -9.2, -8.2, -7.3], doors=[(-8.2, -7.3, 82)], y1=3.0, frost=None); face(k, 'N', z0, -12.4, x1, 'plaster', y0=3.0, lm=0); k.box(-12.4, .1, z0 - .004, -11.6, 1.14, z0 + .004, 'pl#3f6a62', lm=0)
    glass(k, 'S', z1, x0, x1, joints=[-14.0, -12.8, -11.6, -9.4, -8.0], doors=[(-11.4, -9.8, 95, 95)], y1=3.0); face(k, 'S', z1, x0, x1, 'plaster', y0=3.0, lm=0)
    face(k, 'E', x0, z0, z1, CR); face(k, 'S', z0, x0, -12.4, CR); k.solid((x0 - .2, 0, z0), (x0, H, z1)); k.solid((x0, 0, z0 - .1), (-12.4, H, z0)); skirt(k, 'E', x0, z0, z1)
    for z in (-4.3, 3.26): block(k, -11.55, z - .45, -10.65, z + .45, 'white2')
    for a in (-1.9, 1.35):
        with k.at(-10.2, 0, a, ry=90): S.counter(k, 3.0)
        k.solid((-10.85, 0, a - 1.5), (-10.15, 1.1, a + 1.5))
    with k.at(-10.33, 1.15, -3.2): G.flowers(k, 0, 3)
    for i, z in enumerate((-2.7, -1.2, .6, 2.1)):
        with k.at(-10.5, .745, z, ry=-90 + (6, -8, 4, -5)[i]): S.pcset(k)
        with k.at(-11.5, 0, z + .1, ry=90): S.tealchair(k, 'blueseat')
    for (x, z), sd in (((-8.25, -3.35), 1), ((-8.35, 2.55), 2)):
        with k.at(x, 0, z): S.roundtable(k)
        for i in range(4):
            a = math.radians(45 + 90 * i + (8, -6, 5, -9)[i] + sd * 9)
            with k.at(x + math.cos(a) * .82, 0, z + math.sin(a) * .82, ry=math.degrees(math.atan2(-math.cos(a), -math.sin(a)))): S.plychair(k)
        k.solid((x - 1.0, 0, z - 1.0), (x + 1.0, .8, z + 1.0))
    with k.at(-6.98, 0, -4.55): y = G.pot(k, .20, .30, 'potw', 'tall'); G.marginata(k, 1.35, 3, .1, 2); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
    for z, w, gl in ((-3.2, 1.2, True), (-1.9, 1.2, False), (.2, 1.6, True), (3.4, 1.2, True)):
        with k.at(x0 + .44, 0, z, ry=90): S.cabinet(k, w, 1.25 if not gl else 1.9, .42, gl, 'wainscot' if gl else 'oak', int(z * 7) + 50)
        k.solid((x0, 0, z - w / 2), (x0 + .45, 1.9, z + w / 2))
    with along(k, 'E', 1.9, x0): picture(k, .6, .84, 'poster4', 1.55)
    with along(k, 'E', -.9, x0, 2.2): clock(k, .16, (13, 37))
    for x, z, s in ((-9.4, -1.9, 'sign_dvsv'), (-9.4, 1.4, 'sign_dvsv')):
        with k.at(x, 0, z, ry=90): hung(k, .5, .2, 2.5, s)
def waiting(k):
    """the bay west of the porch: a row of chairs by the windows"""
    x0, z0, x1, z1 = SV.R[0], SV.R[3], -4.2, Z1; W_ = [(-14.65, -9.95), (-8.65, -4.55)]; la = [(x, z) for x in (-13.0, -9.6, -6.4) for z in (6.4, 9.2, 11.6)]; fits(k, x0, z0, -HA.TILE, HA.FRONT, [q for q in la if q[1] < 10.2], w=.6, l=1.2, o=(-HA.TILE, z0)); fits(k, x0, HA.FRONT, x1, z1, [q for q in la if q[1] > 10.9], w=.6, l=1.2, o=(-HA.TILE, z0)); plane(k, -HA.TILE, HA.FRONT, x1, HA.FRONT + .001, 'plaster', H, up=False, lm=0)
    outer(k, 'N', z1, x0, x1, [(a, b, .2, 3.0) for a, b in W_], CR); face(k, 'W', x1, HA.FRONT, z1, CR); k.solid((x1, 0, HA.FRONT), (x1 + .1, H, z1)); face(k, 'E', x0, z0, z1, CR, [(7.35, 8.65, 0, 2.17)]); k.solid((x0 - .2, 0, z0), (x0, H, z1)); door2(k, 'E', 8.0, x0, kind='y', number='no104'); skirt(k, 'E', x0, z0, z1, [(7.35, 8.65)]); skirt(k, 'W', x1, HA.FRONT, z1)
    for i, x in enumerate(np.arange(-13.9, -10.2, .62)):
        with k.at(x, 0, 12.2, ry=180 + R(i).normal(0, 4)): S.tealchair(k, 'blueseat'); k.solid((-.24, 0, -.26), (.24, .5, .24))
    with along(k, 'E', 10.6, x0): noticeboard(k, 1.8, .9, 1.0, 'board3')
    with k.at(-4.62, 0, 12.5): y = G.pot(k, .2, .36, 'pl#a85a3a', 'clay'); G.dracaena(k, 1.5, 2, 9, .85, .1, .8); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
def outer(k, side, c, a0, a1, wins, mat, y1=H, y0=0, depth=.3, cols=3, trans=None, blinds_=True, seed=1, rows=None, open_=.0, sk='skirt', bmat='blind'):
    """an outside wall with its windows: (a0, a1, y0, y1) each; blinds before them"""
    if rows: bands(k, side, c, a0, a1, rows, wins)
    else: face(k, side, c, a0, a1, mat, wins, y0, y1)
    s = 1 if side in 'NW' else -1; o = c + s * depth
    for i, (b0, b1, h0, h1) in enumerate(wins):
        q0, q1 = sorted((c, o))
        if side in 'NS': face(k, 'E', b0, q0, q1, mat, y0=h0, y1=h1); face(k, 'W', b1, q0, q1, mat, y0=h0, y1=h1); plane(k, b0, q0, b1, q1, mat, h1, up=False); plane(k, b0, q0, b1, q1, 'white', h0)
        else: face(k, 'S', b0, q0, q1, mat, y0=h0, y1=h1); face(k, 'N', b1, q0, q1, mat, y0=h0, y1=h1); plane(k, q0, b0, q1, b1, mat, h1, up=False); plane(k, q0, b0, q1, b1, 'white', h0)
        with along(k, side, 0, o - s * .08):
            f = 1 if side in 'SW' else -1; x = min(f * b0, f * b1)
            with k.at(x, 0, 0): window(k, b1 - b0, h0, h1, cols if b1 - b0 > 2.1 else 2 if b1 - b0 > .9 else 1, trans)
        if blinds_:
            with along(k, side, 0, c):
                f = 1 if side in 'SW' else -1; x = min(f * b0, f * b1)
                with k.at(x - .05, 0, .07): blinds(k, b1 - b0 + .1, h1 + .06, h0 + .03, open_ if not isinstance(open_, (list, tuple)) else open_[i], seed + i, bmat)
        wx = (b0, b1); k.solid((b0, h0, q0), (b1, h1, q1)) if side in 'NS' else k.solid((q0, h0, b0), (q1, h1, b1))
    if side in 'NS': k.solid((a0, y0, min(c, o)), (a1, y1, max(c, o)))
    else: k.solid((min(c, o), y0, a0), (max(c, o), y1, a1))
    if sk: skirt(k, side, c, a0, a1, [(b0, b1) for b0, b1, h0, _ in wins if h0 < y0 + .1], mat=sk, y=y0)
def corridor(k):
    """behind the hall: cream walls, yellow doors, blue boards, a window at its far end; in the east it goes on to the corridor north (north())"""
    z0, z1 = CO.Z; x0, x1 = CO.X; xn = NO.X[0]; plane(k, x0, z0, x1, z1, 'greytile', o=(SV.R[2], z1)); la = [(x, -6.1) for x in np.arange(-31.6, 14, 2.9)]; fits(k, x0, z0, x1, z1, la, w=.6, l=.6, o=(0, z0))
    dn = [(R1.DOOR, 'no127', (100, 98)), (R2.DOOR, 'no125', (102, 97)), (-24.6, 'no103', (0, 0)), (-29.4, 'no101', (0, 0)), (2.2, 'no102', (0, 0)), (8.6, 'no106', (0, 0))]; ds = [(-17.2, 'no104', 'y'), (R2.DOOR, 'no226', 'b'), (-27.2, 'no105', 'y')]; w = 1.3
    face(k, 'S', z0, x0, xn, CR, [(a - w / 2, a + w / 2, 0, 2.17) for a, _, _ in dn]); skirt(k, 'S', z0, x0, xn, [(a - w / 2 - .02, a + w / 2 + .02) for a, _, _ in dn])
    for a, n, o in dn: door2(k, 'S', a, z0, .15, w, open_=o, number=n, note=not o[0]); (None if o[0] else k.solid((a - w / 2, 0, z0 - .15), (a + w / 2, 2.2, z0)))
    cur = x0
    for a in sorted(a for a, _, o in dn if o[0]) + [xn + w / 2]: k.solid((cur, 0, z0 - .15), (a - w / 2, H, z0)); cur = a + w / 2
    for a, b in ((x0, -12.4),): face(k, 'N', z1, a, SV.R[0], CR, [(c - w / 2, c + w / 2, 0, 2.17) for c, *_ in ds]); face(k, 'N', z1, SV.R[0], b, CR); k.solid((a, 0, z1), (b, H, z1 + .15)); skirt(k, 'N', z1, a, b, [(c - w / 2 - .02, c + w / 2 + .02) for c, *_ in ds])
    for c, n, kd in ds: door2(k, 'N', c, z1, .15, w, kind=kd, number=n, note=kd == 'y')
    face(k, 'N', z1, HA.PW[0], HA.PE[1], CR); k.solid((HA.PW[0], 0, z1), (HA.PE[1], H, z1 + .1)); skirt(k, 'N', z1, HA.PW[0], HA.PE[1]); face(k, 'N', z1, HA.EG, x1, CR); k.solid((HA.EG, 0, z1), (x1, H, z1 + .15)); [face(k, f, c, z1, z1 + .16, CR) for f, c in (('W', HA.PW[0]), ('E', HA.PE[1]))]; skirt(k, 'N', z1, HA.EG, x1)
    outer(k, 'E', x0, z0, z1, [(-6.9, -5.3, 1.0, 2.6)], CR, blinds_=False)
    for a, p, wd in ((-7.0, 'board1', 2.4), (-12.5, 'board2', 2.2), (-17.0, 'board2', 2.4), (-1.9, 'board3', 1.8), (5.2, 'board1', 2.4)):
        with along(k, 'S', a, z0): noticeboard(k, wd, 1.2 if wd > 2 else .9, .98, p)
    with along(k, 'N', 10.4, z1): noticeboard(k, 2.4, 1.2, .98, 'board2')
    with along(k, 'N', -14.2, z1): picture(k, .42, .65, 'house', 1.25, .02, 'alu')
    for a in (-11.6, -14.9, -19.4, -23.0):                                             # loudspeakers high on the wall, one after another down the corridor
        with along(k, 'S', a, z0, 2.62): k.box(-.07, -.12, 0, .07, .12, .11, 'speaker', r=.01, lm=0)
    for a in (-19.2, -23.6, -25.0):
        with k.at(a, 0, -5.12, ry=180): bench(k)
    for a in (-15.4, -11.0, 2.6):
        with k.at(a, 0, z1 - .12 if a > -4 or a < -13 else z0 + .12): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
def wall_paint(k, side, a, c):
    """the students' painting on a cream wall, the plate beside it (22 April 2009: between the cream room and the stair, seventeen seconds before its doors)"""
    with along(k, side, a, c): k.quad((-2.05, .55, .002), (2.05, .55, .002), (2.05, 2.75, .002), (-2.05, 2.75, .002), 'wallpaint', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=26); k.box(1.62 + .3, 1.95, .002, 1.62 + .5, 2.25, .008, 'pl#5a7f92', lm=0); k.quad((1.93, 1.955, .0085), (2.11, 1.955, .0085), (2.11, 2.245, .0085), (1.93, 2.245, .0085), 'nosmoking', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def north(k):
    """from the corridor behind the hall north to the doors of the stair hall: the painting, a wall of glass with squares of frost, the office behind it"""
    x0, x1 = NO.X; a0, b0, a1, b1 = NO.P; z1 = CO.Z[0]; w = 1.3; plane(k, x0, b1, x1, z1, 'greytile', o=(SV.R[2], CO.Z[1])); plane(k, a0, b0, a1, b1, 'greytile', o=(SV.R[2], CO.Z[1])); fits(k, x0, b1, x1, z1, [(13.0, z) for z in (-9.4, -12.4, -15.4, -18.4)], o=(x0, z1)); fits(k, a0, b0, a1, b1, [(10.0, -22.3), (13.0, -22.3)], o=(x0, z1))
    dw = [(-9.4, 'no107'), (-13.0, 'no109')]; de = [(-6.1, 'no103'), (-9.2, 'no108')]
    face(k, 'E', x0, b1, z1, CR, [(a - w / 2, a + w / 2, 0, 2.17) for a, _ in dw]); face(k, 'W', x1, b0, CO.Z[1], CR, [(a - w / 2, a + w / 2, 0, 2.17) for a, _ in de]); face(k, 'S', b0, a0, a1, CR); [door2(k, 'E', a, x0, .15, w, number=n, note=True) for a, n in dw]; [door2(k, 'W', a, x1, .15, w, number=n, note=i == 1) for i, (a, n) in enumerate(de)]
    for r in (((x0 - .15, b1), (x0, z1)), ((x1, b0), (x1 + .2, CO.Z[1])), ((a0, b0 - .2), (a1, b0))): k.solid((r[0][0], 0, r[0][1]), (r[1][0], H, r[1][1]))
    skirt(k, 'E', x0, b1, z1, [(a - w / 2 - .02, a + w / 2 + .02) for a, _ in dw]); skirt(k, 'W', x1, b0, CO.Z[1], [(a - w / 2 - .02, a + w / 2 + .02) for a, _ in de]); skirt(k, 'S', b0, a0, a1)
    wall_paint(k, 'W', -14.1, x1)
    for a, s, c, p, wd in ((-15.6, 'E', x0, 'board1', 2.4), (-18.5, 'E', x0, 'board2', 2.4), (-18.6, 'W', x1, 'board3', 1.8)):
        with along(k, s, a, c): noticeboard(k, wd, 1.2 if wd > 2 else .9, .98, p)
    with k.at(14.02, 0, -11.2): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
    with k.at(13.86, 0, -23.3): y = G.pot(k, .2, .42, 'potw', 'tall'); G.marginata(k, 1.2, 11, y, 2); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
    glass(k, 'N', b1, a0, x0, joints=[9.62, 10.72], y1=3.0, frost=(.06, 1.28), up=.125); [face(k, s, b1, a0, x0, 'plaster', y0=3.0, lm=0) for s in 'NS']
def bench(k): 
    k.box(-.55, .40, -.18, .55, .44, .20, 'deskwood2', r=.004, lm=26); [k.box(s * .5 - .015, 0, z - .015, s * .5 + .015, .40, z + .015, 'blacksteel', lm=0) for s in (1, -1) for z in (-.15, .17)]; [k.box(-.5, .12, z - .01, .5, .14, z + .01, 'blacksteel', lm=0) for z in (-.15, .17)]; k.solid((-.55, 0, -.2), (.55, .5, .2))
def east(k):
    """the rooms behind the glass on the east (seen, not entered), the office with the blue chairs, the corridor that runs straight on"""
    X_ = EA.X; g = HA.EG; a0, a1 = EA.SOFA; b0, b1 = EA.DESK
    glass(k, 'W', g, CO.Z[1], EA.WAY[0], joints=[-3.7, -2.6, -1.45, a1, -.35, 1.25, 2.3, b1], doors=[(-.35, 1.25, 0, 0)], y1=3.0); face(k, 'W', g, CO.Z[1], EA.WAY[0], 'plaster', y0=3.0, lm=0)
    plane(k, g, CO.Z[1], X_, EA.WAY[0], 'greytile', o=(g, a1)); fits(k, g, CO.Z[1], X_, a1, [(8.7, -3.6), (10.7, -3.6), (8.7, -1.5), (10.7, -1.5)], w=.6, l=1.2, o=(g, a1)); fits(k, g, a1, X_, b1, [(8.7, .5), (10.7, .5), (8.7, 2.3), (10.7, 2.3)], w=.6, l=1.2, o=(g, a1)); cassette(k, 9.7, 1.4, H); plane(k, g, b1, X_, EA.WAY[0], 'plaster', H, up=False)
    face(k, 'S', CO.Z[1], g, X_, CR); face(k, 'W', X_, CO.Z[1], EA.WAY[0], CR); wall(k, 'x', a1, .12, g + .05, X_, CR, solid=False); face(k, 'W', g + .05, a1 - .06, a1 + .06, CR); skirt(k, 'S', CO.Z[1], g, X_); skirt(k, 'N', a1 - .06, g + .05, X_); skirt(k, 'S', a1 + .06, g + .05, X_); skirt(k, 'W', X_, CO.Z[1], EA.WAY[0])
    glass(k, 'S', b1, g, X_, joints=[8.4, 9.6, 10.8], y1=3.0, solid=False); face(k, 'S', b1, g, X_, 'plaster', y0=3.0, lm=0); face(k, 'N', b1, g, X_, 'plaster', y0=3.0, lm=0)
    # the sofas, the cases of files, the prize cup, the portraits and papers on the walls
    with k.at(9.9, 0, -4.38): S.sofa(k, 1.9)
    with k.at(11.5, 0, -2.6, ry=-90): S.sofa(k, 1.9)
    with k.at(8.4, 0, -.95, ry=180): S.sofa(k, 1.3)
    with k.at(9.8, 0, -2.6): S.glasstable(k)
    with k.at(8.0, 0, -4.45): S.cabinet(k, 1.2, 1.85, .4, True, seed=11)
    with k.at(7.95, 1.85, -4.65): k.lathe([(.05, 0), (.05, .02), (.012, .05), (.014, .12), (.06, .17), (.075, .28), (.07, .28), (.05, .18)], 'brass', 18)
    with along(k, 'S', 10.0, CO.Z[1]): picture(k, .9, .64, 'poster1', 1.6, .025, 'brass')
    for i, z in enumerate((-3.9, -3.55, -3.2)):
        with along(k, 'W', z, X_): picture(k, .24, .32, 'poster3', 1.55 + .06 * (i % 2), .015, 'mahd')
    # the desk in the next room, the wardrobe
    with k.at(9.0, 0, 1.2, ry=-90): k.box(-.75, 0, -.35, .75, .72, .35, 'wainscot', lm=24, r=.004); k.box(-.8, .72, -.4, .8, .75, .4, 'wainscot', lm=30, r=.004)
    with k.at(9.8, 0, 1.2, ry=-90): S.tealchair(k)
    with k.at(11.55, 0, 2.0, ry=-90): S.cabinet(k, .95, 1.85, .45, False, 'benchwood', 3)
    with along(k, 'S', 8.6, a1 + .06): picture(k, .5, .7, 'poster0', 1.5)
    office(k); eastway(k)
def office(k):
    """desks, blue chairs, a window on the yard: behind the glass south-east of the hall"""
    x0, z0, x1, z1 = EA.OFF; plane(k, x0, z0, x1, HA.FRONT, 'greytile', o=(x0, z0)); plane(k, 4.2, HA.FRONT, x1, z1, 'greytile', o=(x0, z0)); la = [(x, z) for x in (5.4, 8.0, 10.6) for z in (7.2, 9.4)]; fits(k, x0, z0, x1, HA.FRONT, la, w=.6, l=1.2, o=(x0, z0)); fits(k, 4.2, HA.FRONT, x1, z1, [(6.2, 11.7), (9.6, 11.7)], w=.6, l=1.2, o=(x0, z0))
    glass(k, 'W', x0, z0, 7.95, joints=[6.9], y1=3.0); block(k, x0 - .02, 7.95, x0 + .44, 8.4, CR); glass(k, 'W', x0, 8.4, HA.FRONT, joints=[9.5], y1=3.0); face(k, 'W', x0, z0, HA.FRONT, 'plaster', y0=3.0, lm=0); glass(k, 'N', z0, x0, x1, joints=[4.3, 5.5, 6.7, 7.9, 9.1, 10.3], y1=3.0); face(k, 'N', z0, x0, x1, 'plaster', y0=3.0, lm=0)
    face(k, 'W', x1, z0, z1, CR); k.solid((x1, 0, z0), (x1 + .1, H, z1)); face(k, 'N', HA.FRONT, x0, 4.2, CR); face(k, 'E', 4.2, HA.FRONT, z1, CR); outer(k, 'N', z1, 4.2, x1, [(4.55, 8.9, .2, 3.0)], CR, open_=.35, seed=5)
    for i, (x, z, a) in enumerate(((5.6, 7.6, 0), (7.6, 7.6, 0), (9.8, 7.6, 0), (6.6, 10.4, 180), (9.4, 10.4, 180))):
        with k.at(x, 0, z, ry=a): k.box(-.7, .72, -.35, .7, .75, .35, 'tabletop', r=.004, lm=30, grain='x'); [k.box(s * .68 - .015, 0, -.33, s * .68 + .015, .72, .33, 'tabletop', lm=20) for s in (1, -1)]; k.box(-.66, .3, .28, .66, .7, .3, 'tabletop', lm=20)
        with k.at(x, .75, z + (.05 if a == 0 else -.05), ry=a + 180): S.pcset(k)
        with k.at(x + .1, 0, z + (-.75 if a == 0 else .75), ry=a + (4, -8, 6, 3, -5)[i]): S.tealchair(k, 'blueseat')
    with k.at(11.5, 0, 9.0, ry=-90): S.cabinet(k, 1.2, 1.9, .42, True, 'benchwood', 21)
    k.solid((x0 + .1, 0, z0 + .2), (x1, H, z1))
def eastway(k):
    """the corridor straight east: its doors, and the glass ones at its end (shut)"""
    g = HA.EG; X_ = EA.X; w0, w1 = EA.WAY; e, b = EA.END, EA.BACK; w = 1.3; plane(k, g, w0, b, w1, 'greytile', o=(g, w1)); fits(k, g, w0, e, w1, [(x, (w0 + w1) / 2) for x in np.arange(8.9, 25, 2.9)], o=(g, w0)); fits(k, e, w0, b, w1, [(26.5, (w0 + w1) / 2)], o=(g, w0))
    dn = [(14.4, 'no110'), (18.6, 'no111'), (22.6, 'no112')]; ds = [(16.2, 'no113'), (20.8, 'no114')]; q = lambda L_: [(a - w / 2, a + w / 2, 0, 2.17) for a, _ in L_]; s_ = lambda L_: [(a - w / 2 - .02, a + w / 2 + .02) for a, _ in L_]
    face(k, 'S', w0, g, b, CR, q(dn)); k.solid((g, 0, w0 - .15), (b, H, w0)); skirt(k, 'S', w0, g, b, s_(dn)); face(k, 'N', w1, X_, b, CR, q(ds)); k.solid((X_, 0, w1), (b, H, w1 + .15)); skirt(k, 'N', w1, X_, b, s_(ds)); [door2(k, 'S', a, w0, .15, w, number=n, note=i != 1) for i, (a, n) in enumerate(dn)]; [door2(k, 'N', a, w1, .15, w, number=n, note=i == 0) for i, (a, n) in enumerate(ds)]
    glass(k, 'W', e, w0, w1, doors=[(w0 + .18, w1 - .18, 0, 0)], joints=[w0 + .18, w1 - .18], y1=3.0); face(k, 'W', e, w0, w1, 'plaster', y0=3.0, lm=0); face(k, 'W', b, w0, w1, CR); k.solid((b, 0, w0), (b + .2, H, w1))
    for a, p, wd, s, c in ((11.0, 'board3', 1.8, 'S', w0), (16.6, 'board1', 2.4, 'S', w0), (13.6, 'board2', 2.2, 'N', w1), (18.6, 'board3', 1.8, 'N', w1)):
        with along(k, s, a, c): noticeboard(k, wd, 1.2 if wd > 2 else .9, .98, p)
    with along(k, 'W', (w0 + w1) / 2, b): picture(k, .8, 1.1, 'poster2', 1.1, .03, 'alu')
    with k.at(24.6, 0, w0 + .3): y = G.pot(k, .2, .42, 'potw', 'tall'); G.marginata(k, 1.3, 13, y, 2); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
    with along(k, 'W', (w0 + w1) / 2, 12.0): hung(k, .36, .15, 2.72, 'exit', top=H)
def flights(k, y0):
    """three flights of nine steps round the core, from the floor at y0 to the one above: west along the outer wall, south, east"""
    xa, xb, xc = ST_.XS; za, zb, zc, zd = ST_.ZS; n = ST_.N; r = UP / (3 * n); t = (xc - xb) / (n - 1); u = (zc - zb) / (n - 1); m = 'stairstone'; L1, L2 = y0 + n * r, y0 + 2 * n * r
    for i in range(n):
        x, y = xc - i * t, y0 + (i + 1) * r; face(k, 'E', x, za, zb, m, y0=y - r, y1=y - .02, lm=30); k.box(x - .02, y - .025, za, x + .02, y + .001, zb, 'greysteel', lm=0); i < n - 1 and plane(k, x - t, za, x + .01, zb, m, y, lm=30)
        z, y = zb + i * u, L1 + (i + 1) * r; face(k, 'N', z, xa, xb, m, y0=y - r, y1=y - .02, lm=30); k.box(xa, y - .025, z - .02, xb, y + .001, z + .02, 'greysteel', lm=0); i < n - 1 and plane(k, xa, z - .01, xb, z + u, m, y, lm=30)
        x, y = xb + i * t, L2 + (i + 1) * r; face(k, 'W', x, zc, zd, m, y0=y - r, y1=y - .02, lm=30); k.box(x - .02, y - .025, zc, x + .02, y + .001, zd, 'greysteel', lm=0); i < n - 1 and plane(k, x - .01, zc, x + t, zd, m, y, lm=30)
    plane(k, xa, za, xb, zb, m, L1, lm=30); plane(k, xa, zc, xb, zd, m, L2, lm=30)
    # the rail on the core's three sides
    p = [(xc + .1, y0 + .95, zb - .07), (xb - .07, L1 + .95, zb - .07), (xb - .07, L2 + .95, zc + .07), (xc + .1, y0 + UP + .95, zc + .07)]; k.tube(p, .022, 'mahd', n=10); [k.box(*np.minimum(a, b), *np.maximum(a, b), 'tin2', lm=0) for q, s in zip(p, p[1:]) for f in (.12, .5, .88) for c in [np.array(q) * (1 - f) + np.array(s) * f] for a, b in [(c + [-.008, -.05, -.008], c + ([.008, -.03, .075] if abs(q[2] - s[2]) < .01 and c[2] < zb else [.008, -.03, .008] if abs(q[2] - s[2]) > .01 else [.008, -.03, .008]))]]
def soffits(k, y0, th=.2):
    """the undersides of those flights, as one sees them from the storey below"""
    xa, xb, xc = ST_.XS; za, zb, zc, zd = ST_.ZS; d = UP / 3; m = 'plaster'; L1, L2 = y0 + d - th, y0 + 2 * d - th
    k.quad((xc, y0 - th, zb), (xb, L1, zb), (xb, L1, za), (xc, y0 - th, za), m, lm=13, two=True); plane(k, xa, za, xb, zb, m, L1, up=False); k.quad((xb, L1, zb), (xb, L2, zc), (xa, L2, zc), (xa, L1, zb), m, lm=13, two=True); plane(k, xa, zc, xb, zd, m, L2, up=False); k.quad((xb, L2, zd), (xc, y0 + UP - th, zd), (xc, y0 + UP - th, zc), (xb, L2, zc), m, lm=13, two=True)
def bars3(k, w, y0, y1, cols=2):
    """a window of three rows"""
    window(k, w, y0, y1, cols); [k.box(.05, y0 + (y1 - y0) * i / 3 - .025, -.03, w - .05, y0 + (y1 - y0) * i / 3 + .025, .03, 'aluw', lm=0) for i in (1, 2)]
def stairhall(k):
    """the house's own hall at the back, behind the school's glass doors: squares of cream and dark red set askew, the brown door and the rules, nine steps of speckled stone, a landing by its window, the list of
    floors on the pier, the way out beside it, the keeper's counter; its other half, behind the squares of frost, with the painting of hills"""
    x0, x1 = ST_.X; z0, z1 = ST_.Z; f = ST_.FAR; xa, xb, xc = ST_.XS; za, zb, zc, zd = ST_.ZS; d0, d1 = ST_.DOOR; o0, o1 = ST_.OUT; p0, p1 = NO.P[1], NO.P[3]; org = (8.074, -21.293); xs, zs = ST_.STEP; xe = ST_.EAST
    for r in ((xc, za, f, zb), (f, za, x0, zs), (x0, z0, x1, zs), (xs, zs, x1, z1), (x1, p1, xe, z1)): plane(k, *r, 'diag', o=org)
    L_ = [(7.2, -20.2), (4.95, -20.2), (7.2, -17.8)]; q = lambda x, z: (x - .6, z - .3, x + .6, z + .3); cl = lambda r, L: plane(k, *r, 'plaster', H, up=False, holes=[q(*l) for l in L]); cl((f, za, x0, zs), ()); cl((x0, z0, x1, zs), L_[:2]); cl((xs, zs, x1, z1), L_[2:]); cl((x1, p1, xe, z1), [(10.1, -19.0)]); [fitting(k, x, z, H, 1.2, .6) for x, z in (*L_, (10.1, -19.0))]
    plane(k, xc, za, f, zb, 'plaster', UP - .3, up=False); face(k, 'W', f, za, zb, 'plaster', y0=H, y1=UP - .3); [spot(k, x, z, H) for x in (7.12, 5.4, 3.65) for z in (-25.5, -23.6, -21.7) if not (x < 3.8 and z < -24)]
    # the school's doors, open; its name on the glass; the sign to the way out
    glass(k, 'E', x1, p0, p1, joints=[d0, d1], doors=[(d0, d1, -88, -90)], y1=3.0, H=2.32, up=.125); [face(k, s, x1, p0, p1, 'plaster', y0=3.0, lm=0) for s in 'EW']; m = (d0 + d1) / 2
    with along(k, 'E', -22.28, x1 + .02): k.quad((-.30, 2.31, 0), (.30, 2.31, 0), (.30, 2.61, 0), (-.30, 2.61, 0), 'glassname', uv=[[1, 0], [0, 0], [0, 1], [1, 1]], lm=0)
    with along(k, 'E', -22.28, x1 + .08): hung(k, .36, .15, 2.70, 'exit', top=H)
    with along(k, 'N', 7.535, -21.685): hung(k, .74, .4, 2.47, 'sign_hall')
    with k.at(x1 + .70, 1.42, d0 - .062, ry=0): k.quad((-.045, 0, -.004), (.045, 0, -.004), (.045, .10, -.004), (-.045, .10, -.004), 'pl#f0c81e', lm=0, two=True)
    # its walls
    face(k, 'S', z0, x0, x1, CR); k.solid((x0, 0, z0 - .2), (x1, H, z0)); face(k, 'W', x1, z0, p0, CR); k.solid((x1, 0, z0), (x1 + .15, H, p0)); w = 1.3
    face(k, 'N', z1, xs, xe, CR, [(6.35, 7.65, 0, 2.17)]); k.solid((xs, 0, z1), (xe, H, z1 + .2)); door2(k, 'N', 7.0, z1, .15, w, kind='b'); face(k, 'W', xe, p1, z1, CR); k.solid((xe, 0, p1), (xe + .15, H, z1))
    face(k, 'N', zs, f, xs, CR); face(k, 'E', xs, zs, z1, CR); k.solid((f, 0, zs), (xs, H, z1))
    for s, c, a, b, g_ in (('S', z0, x0, x1, ()), ('W', x1, z0, p0, ()), ('N', zs, f, xs, ()), ('E', xs, zs, z1, ()), ('W', xe, p1, z1, ()), ('N', z1, xs, xe, [(6.33, 7.67)]), ('E', x0, z0, za, [(o0, o1)])): skirt(k, s, c, a, b, g_, mat='mahd')
    with along(k, 'E', -17.75, xs): picture(k, 1.5, 1.0, 'hills', 1.29, .035, 'mahd', .085)
    with along(k, 'E', -19.37, xs): k.box(-.12, .1, 0, .12, 2.24, .10, 'bdoor2', r=.004, lm=20); k.quad((-.20, 2.28, .003), (-.02, 2.28, .003), (-.02, 2.50, .003), (-.20, 2.50, .003), 'house2', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    face(k, 'E', f, zb, zs, CR, [(-21.28, -19.91, 0, 2.02)]); door2(k, 'E', -20.595, f, .15, 1.37, 1.97, kind='p'); skirt(k, 'E', f, zb, zs, [(-21.3, -19.89)], mat='mahd')
    with along(k, 'E', -21.68, f): picture(k, .62, .94, 'house', 1.07, .012, 'alu')
    # the wall to the west: the pier with the list of floors, the way out (a pair of glass doors, light over them)
    face(k, 'E', x0, z0, za, CR, [(o0, o1, 0, 2.97)]); face(k, 'S', o0, x0 - .3, x0, CR, y1=2.97); face(k, 'N', o1, x0 - .3, x0, CR, y1=2.97); plane(k, x0 - .3, o0, x0, o1, CR, 2.97, up=False); plane(k, x0 - .3, o0, x0, o1, 'stairstone', .001, lm=0); k.solid((x0 - .3, 0, z0), (x0, H, za))
    with along(k, 'E', 0, x0 - .2):
        with k.at(-o1, 0, 0): window(k, o1 - o0, 0, 2.97, 2, 2.32); [handle(k, (o1 - o0) / 2 + s * .1, 0, .8, 1.35) for s in (1, -1)]
    with along(k, 'E', -24.005, x0): k.quad((-.34, 1.19, .02), (.34, 1.19, .02), (.34, 2.10, .02), (-.34, 2.10, .02), 'floors', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.quad((-.35, 1.17, .024), (.35, 1.17, .024), (.35, 2.15, .024), (-.35, 2.15, .024), 'wpane', lm=0); [k.cyl((x, y, 0), (x, y, .03), .011, 'blacksteel', n=10) for x in (-.32, .32) for y in (1.21, 2.12)]
    with k.at(x0 + .14, 0, za - .1): extinguisher(k, .52, .08); k.solid((-.1, 0, -.1), (.1, .5, .1))
    with along(k, 'S', 3.1, za, 1.42): k.box(-.05, -.05, 0, .05, .05, .04, 'pl#c0231f', r=.01, lm=0)
    with k.at(7.4, 0, -24.12): k.box(-.85, 0, -.3, .85, 1.07, .3, 'wainscot', lm=24, r=.004); k.box(-.9, 1.07, -.34, .9, 1.11, .34, 'white', lm=24, r=.004); k.solid((-.9, 0, -.34), (.9, 1.11, .34)); k.box(-.62, 1.11, -.1, -.38, 1.17, .12, 'blacksteel', r=.02, lm=0); k.tube([(-.6, 1.19, -.1), (-.5, 1.2, -.12), (-.4, 1.19, -.1)], .02, 'blacksteel', n=8); k.box(.1, 1.11, -.12, .4, 1.125, .1, 'pa#f0ede2', lm=0); k.box(.48, 1.11, .0, .60, 1.16, .1, 'pl#e2c41e', lm=0)
    with k.at(7.2, 0, -25.2, ry=0): S.tealchair(k, 'blueseat')
    for x, z in ((8.99, -23.29), (8.86, -23.38)):
        with k.at(x, 0, z): extinguisher(k, .46, .066); k.solid((-.1, 0, -.1), (.1, .5, .1))
    # the stair in its block: the steps of this storey, those of the next seen from below and closed with a chain
    T_ = 2 * UP + 1.2; flights(k, 0); flights(k, UP); soffits(k, UP); soffits(k, 2 * UP); wn = (-.45, 1.2); W_ = [(*wn, 1.36, 3.3), (*wn, UP + 1.36, UP + 3.3)]
    face(k, 'S', za, xa, f, CR, W_, 0, T_); face(k, 'S', za, f, x0, CR, (), 0, H); face(k, 'E', xa, za, zd, CR, (), 0, T_); face(k, 'N', zd, xa, f, CR, (), 0, T_); face(k, 'N', zb, xb, f, CR, (), 0, T_); face(k, 'W', xb, zb, zc, CR, (), 0, T_); face(k, 'S', zc, xb, f, CR, (), 0, T_)
    for a, b, h0, h1 in W_:
        face(k, 'E', a, za - .3, za, CR, y0=h0, y1=h1); face(k, 'W', b, za - .3, za, CR, y0=h0, y1=h1); plane(k, a, za - .3, b, za, CR, h1, up=False); plane(k, a, za - .3, b, za, 'white', h0)
        with along(k, 'S', 0, za - .2):
            with k.at(a, 0, 0): bars3(k, b - a, h0, h1)
    k.box(xa, UP - .31, za, xa + .1, UP, zd, 'plaster', lm=13); k.solid((xa - .2, 0, za - .3), (x0, T_, za)); k.solid((xa - .2, 0, za), (xa, T_, zd)); k.solid((xa, UP, zd), (f, T_, zd + .15)); k.solid((xb, 0, zb), (f, T_, zc)); k.solid((f - .15, 0, zc), (f, UP - .1, zs))
    with k.at(xa + .50, UP / 3, za + .34): y = G.pot(k, .17, .42, 'potw', 'tall'); G.dieffenbachia(k, y, 21, 2.5, 15); k.solid((-.2, 0, -.2), (.2, 1., .2))
    fitting(k, (xa + xb) / 2, (za + zb) / 2, UP * 4 / 3 - .202, .6, .6); fitting(k, (xa + xb) / 2, (zc + zd) / 2, UP * 5 / 3 - .202, .6, .6); fitting(k, (xa + xb) / 2, (za + zb) / 2, UP * 7 / 3 - .202, .6, .6)
    k.tube([(xc + .3, UP + .86, za + .04), (xc + .3, UP + .74, (za + zb) / 2 - .3), (xc + .3, UP + .74, (za + zb) / 2 + .3), (xc + .3, UP + .86, zb - .04)], .008, 'pl#d9d4c8', n=6); k.solid((xc + .25, UP, za), (xc + .35, UP + 1, zb))
    with along(k, 'E', (za + zb) / 2, xc + .3): k.box(-.2, UP + .5, 0, .2, UP + .72, .01, 'pl#e8e6de', lm=0); k.quad((-.19, UP + .51, .011), (.19, UP + .51, .011), (.19, UP + .71, .011), (-.19, UP + .71, .011), 'sign_shut', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    # the floor above, as light finds it (its own shapes: rooms.py)
    a, b, c, d = f, -23.66, 8.2, -17.9; [face(k, s, q, *r, 'shellin', y0=UP, y1=UP + 2.9, lm=0, step=1.2) for s, q, r in (('S', b, (a, c)), ('N', d, (a, c)), ('W', c, (b, d)))]; veil(k, xc, b, c, d, 'shellin', UP - .01, step=1.2); veil(k, a, b, c, d, 'shellin', UP + 2.92, up=False, step=1.2); [k.lamp('panel', 1, (x, UP + 2.88, z), (.6, 0, 0), (0, 0, .6)) for x, z in ((3.6, -20.9), (6.2, -20.9))]
    # outside the way out: two steps, a light roof, shrubs in pots
    plane(k, .9, o0 - .6, x0 - .3, o1 + .4, 'pave', -.02, lm=8); k.quad((.6, 2.95, o0 - .5), (.6, 2.95, o1 + .35), (x0 - .3, 3.2, o1 + .35), (x0 - .3, 3.2, o0 - .5), 'greenpane', lm=0); [k.cyl((.75, -.6, z), (.75, 2.95, z), .03, 'greysteel', n=8) for z in (o0 - .4, o1 + .25)]
    for x, z, s in ((2.5, o0 - .15, 4), (1.6, o1 + .12, 6), (1.2, o0 - .2, 9)):
        with k.at(x, -.02, z): y = G.pot(k, .22, .34, 'pl#8a4638', 'clay'); G.dieffenbachia(k, y, s, 1.9, 26)
def veil(k, x0, z0, x1, z1, m, y, up=True, step=3.):
    """a level hidden sheet in squares. The second look at the light (glow.c: written) reads such a sheet off its corners: it must face him who sees it, and its corners must not lie far apart"""
    X_, Z_ = (np.linspace(a, b, max(1, math.ceil((b - a) / step)) + 1) for a, b in ((x0, x1), (z0, z1))); [plane(k, a, c, b, d, m, y, up=up, lm=0) for a, b in zip(X_, X_[1:]) for c, d in zip(Z_, Z_[1:])]
def hull(k, rects, y0, y1, holes=(), t=.35, m='shell', top=None, foot=True):
    """the building round some rooms, for the light alone: the outline of these floors taken together, t out from their walls, its faces turned to the rooms; holes: (side, plane, a0, a1, y0, y1); top, foot: which of them have a lid, a floor"""
    Q = [(a - t, b - t, c + t, d + t) for a, b, c, d in rects]; xs = sorted({v for q in Q for v in (q[0], q[2])}); zs = sorted({v for q in Q for v in (q[1], q[3])}); inn = lambda x, z: any(a < x < c and b < z < d for a, b, c, d in Q); mid = lambda v: [(p + q) / 2 for p, q in zip(v, v[1:])]; mx, mz = mid(xs), mid(zs)
    def line(side, c, vals, on):
        a = None
        for v, o in zip(vals, on + [False]):
            if o and a is None: a = v
            if not o and a is not None: face(k, side, c, a, v, m, [(h[2], h[3], h[4], h[5]) for h in holes if (h[0] in 'NS') == (side in 'NS') and abs(h[1] - c) < .9 and h[3] > a and h[2] < v], y0, y1, lm=0, step=1.6); a = None
    for i, x in enumerate(xs): L, R_ = [i > 0 and inn(mx[i - 1], z) for z in mz], [i < len(mx) and inn(mx[i], z) for z in mz]; line('E', x, zs, [r and not l for l, r in zip(L, R_)]); line('W', x, zs, [l and not r for l, r in zip(L, R_)])
    for j, z in enumerate(zs): L, R_ = [j > 0 and inn(x, mz[j - 1]) for x in mx], [j < len(mz) and inn(x, mz[j]) for x in mx]; line('S', z, xs, [r and not l for l, r in zip(L, R_)]); line('N', z, xs, [l and not r for l, r in zip(L, R_)])
    for i, q in enumerate(Q): (top is None or i in top) and veil(k, *q, m, y1, up=False); (foot is True or foot and i in foot) and veil(k, *q, m, y0)
def shell(k):
    """the building's own body, for the light alone: no sun or sky but by the windows"""
    main, wing, block_ = (X0, Z0, X1, Z1), (3.85, -26.75, 14.2, Z0), (-2.85, -23.66, 3.2, Z0); q = 'shell'
    hull(k, [main, wing, block_], -1, 3.75, [('S', Z1, -15, 9.3, -1, 4.3), ('W', X0, -7.1, -5.1, .8, 2.8), ('N', -23.66, -.6, 1.35, 1.2, 3.45), ('W', 3.8, -26.3, -24.3, -.3, 3.3)], top=(0, 1))
    hull(k, [block_, (1.9, -23.66, 8.2, -17.9)], 3.75, 9.6, [('N', -23.66, -.6, 1.35, 5.2, 7.45)], foot=False)
    for xd in (R1.DOOR, R2.DOOR):                                                    # the two rooms behind open doors, for the light on the leaves that stand in them
        for f, p, a0, a1 in (('S', -8.55, xd - 1.3, xd + 1.3), ('E', xd - 1.3, -8.55, -7.46), ('W', xd + 1.3, -8.55, -7.46)): face(k, f, p, a0, a1, 'litroom', y0=0, y1=H, lm=0, step=1.2)
        veil(k, xd - 1.3, -8.55, xd + 1.3, -7.46, 'litroom', H, up=False, step=1.2); veil(k, xd - 1.3, -8.55, xd + 1.3, -7.46, 'litroom', 0, step=1.2); k.lamp('panel', 1, (xd - .35, H - .05, -8.4), (.7, 0, 0), (0, 0, .5)); [k.lamp('panel', 1, (xd + q_, H - .05, -8.4), (.5, 0, 0), (0, 0, .5)) for q_ in (-1.22, .72)]      # (one between the leaves, one behind each)
    for x0, x1 in ((-15.2, -4.25), (4.25, 9.3)): plane(k, x0, Z1 + .3, x1, Z1 + .44, q, 3.05, lm=0)
def all_(vase=True):
    k = Kit(lm=26, small=.05); shell(k); hall(k, vase); service(k); waiting(k); corridor(k); north(k); east(k); stairhall(k)
    for xd in (R1.DOOR, R2.DOOR): face(k, 'N', -7.455, xd - 1.3, xd + 1.3, 'litroom', [(xd - .67, xd + .67, 0, 2.17)], y0=0, y1=H, lm=0, step=1.2)      # (the rooms' own wall beside the doors: without it the leaves look into the back of the corridor's)
    [k.solid((a, 0, Z1 + .15), (b, 3, 14.6)) for a, b in ((X0, -3.), (3., X1))]             # (the way in leads to the street, not along the front)
    return k
if __name__ == '__main__': k = all_(); m = k.done(); print(len(m['T']), 'triangles', len(m['lamps']), 'lamps', len(m['solids']), 'solids')
