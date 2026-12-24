"""The ground floor: the hall with its basin and beds, the glass rooms on both sides, the corridor behind, the way to the stair and the stair hall."""
from parts import *; import seats as S, green as G
from plan import L as HA, S as SV, C as CO, E as EA, T as ST_, R1, R2, X0, X1, Z0, Z1, H, UP
OW, OE = (-1.412, .196), (1.412, .196)                                               # where the boards' pattern begins, west and (mirrored) east of the way in
CR = 'cream'
def tiles_(k, x0, z0, x1, z1, y=H, holes=(), o=(0, 0)): plane(k, x0, z0, x1, z1, 'ceiltile', y, up=False, holes=holes, o=o)
def fits(k, x0, z0, x1, z1, at, y=H, w=.6, l=.6, o=(0, 0), name='panel'):
    """a ceiling of panels with fittings let into it at the spots given"""
    tiles_(k, x0, z0, x1, z1, y, [(x - w / 2, z - l / 2, x + w / 2, z + l / 2) for x, z in at], o); [fitting(k, x, z, y, w, l, name) for x, z in at]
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
        with k.at(x, 0, z): y = G.pot(k, .125, .27, style='urn'); G.dieffenbachia(k, y, seed=i + 1, s=1.12, n=30)
    with k.at(.02, 0, -1.42):
        G.pedestal(k, .44)
        with k.at(0, .44, 0): G.bigvase(k, .36)
        if vase:
            with k.at(0, .79, 0): G.lilies(k, 0, 4, 36, .29, .46)
def model(k, w=1.95, d=.75, h=.76):
    """the campus to come, white blocks on green under a case, on a red table"""
    k.box(-w / 2, h - .05, -d / 2, w / 2, h, d / 2, 'wainscot', r=.004, lm=20); [k.cyl((sx * (w / 2 - .08), 0, sz * (d / 2 - .08)), (sx * (w / 2 - .16), h - .05, sz * (d / 2 - .1)), .018, 'tin2', n=8) for sx in (1, -1) for sz in (1, -1)]; k.box(-w / 2 + .1, .5, -.012, w / 2 - .1, .53, .012, 'tin2', lm=0)
    y = h + .012; k.box(-w / 2 + .03, h, -d / 2 + .03, w / 2 - .03, y, d / 2 - .03, 'mt#2f7a4a', lm=30, skip='y'); g = R(3); Q = lambda x0, z0, x1, z1, c, e=.001: k.quad((x0, y + e, z1), (x1, y + e, z1), (x1, y + e, z0), (x0, y + e, z0), 'mt#' + c, lm=0)
    Q(-.92, -.04, .92, .03, '3f4650'); [Q(x, -.32, x + .035, .32, '3f4650', .0014) for x in (-.42, .16, .66)]; Q(.74, -.30, .92, -.08, '3f8fc0', .002); Q(-.88, .08, -.62, .30, '59b04f', .002); Q(-.86, .11, -.64, .27, '6cc45e', .003)
    for x, z in [(x + g.normal(0, .008), z + g.normal(0, .006)) for x in np.arange(-.36, .64, .085) for z in (-.26, -.17, -.09, .09, .18, .27)]: s = g.uniform(.022, .036); hh = g.choice([.03, .035, .045, .06], p=[.4, .3, .2, .1]); k.box(x - s, y, z - s * .55, x + s, y + hh, z + s * .55, 'mt#e8e4d6', lm=0, skip='y')
    for x, z, r, hh in ((-.70, -.16, .035, .16), (.70, .18, .03, .11), (-.52, -.22, .03, .05)): k.cyl((x, y, z), (x, y + hh, z), r, 'mt#e8e4d6', n=16)
    y1 = h + .23; [k.quad(*p, 'wpane', lm=0) for p in (((-w / 2 + .02, h, d / 2 - .02), (w / 2 - .02, h, d / 2 - .02), (w / 2 - .02, y1, d / 2 - .02), (-w / 2 + .02, y1, d / 2 - .02)), ((-w / 2 + .02, y1, d / 2 - .02), (w / 2 - .02, y1, d / 2 - .02), (w / 2 - .02, y1, -d / 2 + .02), (-w / 2 + .02, y1, -d / 2 + .02)), ((-w / 2 + .02, h, -d / 2 + .02), (-w / 2 + .02, h, d / 2 - .02), (-w / 2 + .02, y1, d / 2 - .02), (-w / 2 + .02, y1, -d / 2 + .02)), ((w / 2 - .02, h, d / 2 - .02), (w / 2 - .02, h, -d / 2 + .02), (w / 2 - .02, y1, -d / 2 + .02), (w / 2 - .02, y1, d / 2 - .02)))]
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
    for r, sd in ((w2, 2), (e2, 4)): G.lowplants(k, r[0] + .12, r[1] + .15, r[2] - .12, r[3] - .15, y, sd, 26); G.stones(k, r[0] + .12, r[1] + .15, r[2] - .12, r[3] - .15, y, 13, sd + 3, (.07, .15))
    with k.at(-4.02, y, -2.75): G.dracaena(k, 2.05, 3, 2, 1.25, .20, .72)
    with k.at(4.12, y, -2.43): G.stump(k, 1.22, .078, 4, 1.05, .85)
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
    [plane(k, -2.6, 14.2 + .33 * i, 2.6, 14.53 + .33 * i, 'redtile', -.16 * (i + 1)) for i in range(4)]; plane(k, -8, Z1 + .4, 8, 17, 'pave', -.8, lm=8); plane(k, -34, 17, 40, 70, 'yard', -.8, lm=0); [plane(k, a, Z1 + .4, b, 17, 'yard', -.8, lm=0) for a, b in ((-34, -8), (8, 40))]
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
            with k.at(x, 0, 0): window(k, b1 - b0, h0, h1, cols if b1 - b0 > 2.2 else 2, trans)
        if blinds_:
            with along(k, side, 0, c):
                f = 1 if side in 'SW' else -1; x = min(f * b0, f * b1)
                with k.at(x - .05, 0, .07): blinds(k, b1 - b0 + .1, h1 + .06, h0 + .03, open_ if not isinstance(open_, (list, tuple)) else open_[i], seed + i, bmat)
        wx = (b0, b1); k.solid((b0, h0, q0), (b1, h1, q1)) if side in 'NS' else k.solid((q0, h0, b0), (q1, h1, b1))
    if side in 'NS': k.solid((a0, y0, min(c, o)), (a1, y1, max(c, o)))
    else: k.solid((min(c, o), y0, a0), (max(c, o), y1, a1))
    if sk: skirt(k, side, c, a0, a1, [(b0, b1) for b0, b1, h0, _ in wins if h0 < y0 + .1], mat=sk, y=y0)
def corridor(k):
    """behind the hall: cream walls, yellow doors, blue boards, a window at its far end"""
    z0, z1 = CO.Z; x0, x1 = CO.X; plane(k, x0, z0, x1, z1, 'greytile', o=(SV.R[2], z1)); la = [(x, -6.1) for x in np.arange(-25.8, 8, 2.9)]; fits(k, x0, z0, x1, z1, la, w=.6, l=.6, o=(0, z0))
    dn = [(R1.DOOR, 'no127', (100, 98)), (R2.DOOR, 'no125', (102, 97)), (-24.6, 'no103', (0, 0)), (2.2, 'no102', (0, 0))]; ds = [(-17.2, 'no104', 'y'), (R2.DOOR, 'no226', 'b')]; w = 1.3
    face(k, 'S', z0, x0, x1, CR, [(a - w / 2, a + w / 2, 0, 2.17) for a, _, _ in dn]); skirt(k, 'S', z0, x0, x1, [(a - w / 2 - .02, a + w / 2 + .02) for a, _, _ in dn])
    for a, n, o in dn: door2(k, 'S', a, z0, .15, w, open_=o, number=n, note=not o[0]); (None if o[0] else k.solid((a - w / 2, 0, z0 - .15), (a + w / 2, 2.2, z0)))
    cur = x0
    for a in sorted(a for a, _, o in dn if o[0]) + [x1 + w / 2]: k.solid((cur, 0, z0 - .15), (a - w / 2, H, z0)); cur = a + w / 2
    for a, b in ((x0, -12.4),): face(k, 'N', z1, a, SV.R[0], CR, [(c - w / 2, c + w / 2, 0, 2.17) for c, *_ in ds]); face(k, 'N', z1, SV.R[0], b, CR); k.solid((a, 0, z1), (b, H, z1 + .15)); skirt(k, 'N', z1, a, b, [(c - w / 2 - .02, c + w / 2 + .02) for c, *_ in ds])
    for c, n, kd in ds: door2(k, 'N', c, z1, .15, w, kind=kd, number=n, note=kd == 'y')
    face(k, 'N', z1, HA.PW[0], HA.PE[1], CR); k.solid((HA.PW[0], 0, z1), (HA.PE[1], H, z1 + .1)); skirt(k, 'N', z1, HA.PW[0], HA.PE[1]); face(k, 'N', z1, HA.EG, x1, CR); k.solid((HA.EG, 0, z1), (x1, H, z1 + .15)); [face(k, f, c, z1, z1 + .16, CR) for f, c in (('W', HA.PW[0]), ('E', HA.PE[1]))]
    face(k, 'W', x1, z0, z1, CR, [(-6.75, -5.45, 0, 2.17)]); door2(k, 'W', -6.1, x1, .15, w, number='no103'); k.solid((x1, 0, z0), (x1 + .2, H, z1)); outer(k, 'E', x0, z0, z1, [(-6.9, -5.3, 1.0, 2.6)], CR, blinds_=False)
    for a, p, wd in ((-7.0, 'board1', 2.4), (-12.5, 'board2', 2.2), (-17.0, 'board2', 2.4), (-1.9, 'board3', 1.8), (5.4, 'board1', 2.4)):
        with along(k, 'S', a, z0): noticeboard(k, wd, 1.2 if wd > 2 else .9, .98, p)
    with along(k, 'N', -14.2, z1): picture(k, .42, .65, 'house', 1.25, .02, 'alu')
    for a in (-19.2, -23.6):
        with k.at(a, 0, -5.12, ry=180): bench(k)
    for a in (-15.4, -11.0, 2.6):
        with k.at(a, 0, z1 - .12 if a > -4 or a < -13 else z0 + .12): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
    wall_paint(k)
def wall_paint(k):
    """the students' painting: on the back of the hall's end wall"""
    with along(k, 'N', .1, CO.Z[1]): k.quad((-2.05, .55, .002), (2.05, .55, .002), (2.05, 2.75, .002), (-2.05, 2.75, .002), 'wallpaint', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=26); k.box(1.62 + .3, 1.95, .002, 1.62 + .5, 2.25, .008, 'pl#5a7f92', lm=0); k.quad((1.93, 1.955, .0085), (2.11, 1.955, .0085), (2.11, 2.245, .0085), (1.93, 2.245, .0085), 'nosmoking', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def bench(k): 
    k.box(-.55, .40, -.18, .55, .44, .20, 'deskwood2', r=.004, lm=26); [k.box(s * .5 - .015, 0, z - .015, s * .5 + .015, .40, z + .015, 'blacksteel', lm=0) for s in (1, -1) for z in (-.15, .17)]; [k.box(-.5, .12, z - .01, .5, .14, z + .01, 'blacksteel', lm=0) for z in (-.15, .17)]; k.solid((-.55, 0, -.2), (.55, .5, .2))
def east(k):
    """the rooms behind the glass on the east (seen, not entered), the office with the blue chairs, the way round to the stair hall"""
    X_ = EA.X; g = HA.EG; a0, a1 = EA.SOFA; b0, b1 = EA.DESK
    glass(k, 'W', g, CO.Z[1], EA.WAY[0], joints=[-3.7, -2.6, -1.45, a1, -.35, 1.25, 2.3, b1], doors=[(-.35, 1.25, 0, 0)], y1=3.0); face(k, 'W', g, CO.Z[1], EA.WAY[0], 'plaster', y0=3.0, lm=0)
    plane(k, g, CO.Z[1], X_, EA.WAY[0], 'greytile', o=(g, a1)); fits(k, g, CO.Z[1], X_, a1, [(8.7, -3.6), (10.7, -3.6), (8.7, -1.5), (10.7, -1.5)], w=.6, l=1.2, o=(g, a1)); fits(k, g, a1, X_, b1, [(8.7, .5), (10.7, .5), (8.7, 2.3), (10.7, 2.3)], w=.6, l=1.2, o=(g, a1)); cassette(k, 9.7, 1.4, H); plane(k, g, b1, X_, EA.WAY[0], 'plaster', H, up=False)
    face(k, 'S', CO.Z[1], g, X_, CR); face(k, 'W', X_, CO.Z[1], EA.WAY[0], CR); wall(k, 'x', a1, .12, g + .05, X_, CR, solid=False); face(k, 'W', g + .05, a1 - .06, a1 + .06, CR); skirt(k, 'S', CO.Z[1], g, X_); skirt(k, 'N', a1 - .06, g + .05, X_); skirt(k, 'S', a1 + .06, g + .05, X_); skirt(k, 'W', X_, CO.Z[1], EA.WAY[0])
    glass(k, 'S', b1, g, X_, joints=[8.4, 9.6, 10.8], y1=3.0, solid=False); face(k, 'S', b1, g, X_, 'plaster', y0=3.0, lm=0); face(k, 'N', b1, g, X_, 'plaster', y0=3.0, lm=0)
    # the sofas, the cases of files, the prize cup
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
    office(k); way(k)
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
def way(k):
    """from the hall's east side to the doors of the stair hall: grey tiles, a wall of glass with squares of frost, the windows on the yard, a counter"""
    X_ = EA.X; w0, w1 = EA.WAY; p0, p1 = EA.P2; q0, q1 = EA.P3; gd = EA.GD
    plane(k, HA.EG, w0, p1, w1, 'greytile', o=(p1, q0)); plane(k, p0, w1, p1, Z1, 'greytile', o=(p1, q0)); plane(k, p1, q0, gd, Z1, 'greytile', o=(p1, q0)); fits(k, HA.EG, w0, p1, w1, [(8.6, 5.08), (11.4, 5.08)], o=(p1, q0)); fits(k, p0, w1, p1, Z1, [(12.85, 7.6), (12.85, 10.6)], o=(p1, q0)); fits(k, p1, q0, gd, Z1, [(15.4, 11.4), (18.2, 11.4), (21.0, 11.4)], o=(p1, q0), w=.6, l=.6)
    face(k, 'S', w0, X_, p1, CR); k.solid((HA.EG, 0, w0 - .1), (p1, H, w0)); face(k, 'S', w0, HA.EG, X_, CR) ; face(k, 'W', p1, w0, q0, CR); k.solid((p1, 0, w0), (p1 + .15, H, q0)); face(k, 'E', p0 + .1, w1, Z1, CR); face(k, 'N', w1, p0, p0 + .1, CR); skirt(k, 'S', w0, HA.EG, p1); skirt(k, 'W', p1, w0, q0); skirt(k, 'E', p0 + .1, w1, Z1)
    outer(k, 'N', Z1, p0 + .1, gd, [(12.4, 13.5, 1.0, 2.9), (16.35, 21.05, .2, 3.0)], CR, open_=[0., .8], seed=9)
    # the office behind the frost
    glass(k, 'S', q0, p1, gd, joints=[14.9, 16.1, 17.3, 18.5, 19.7, 20.9], y1=3.0, frost=(.06, 1.14)); face(k, 'S', q0, p1, gd, 'plaster', y0=3.0, lm=0); plane(k, p1, w0 + .2, gd, q0, 'greytile', o=(p1, q0)); fits(k, p1, w0 + .2, gd, q0, [(15.6, 8.4), (18.4, 8.4), (21.2, 8.4), (15.6, 6.0), (18.4, 6.0), (21.2, 6.0)], w=.6, l=1.2, o=(p1, q0)); face(k, 'S', w0 + .2, p1, gd, CR); face(k, 'E', p1, w0 + .2, q0, CR); face(k, 'W', gd, w0 + .2, q0, CR); block(k, 17.6, 6.7, 18.4, 7.5, 'white2', solid=False)
    with along(k, 'S', 19.8, w0 + .2): picture(k, 1.2, .8, 'poster1', 1.35, .03, 'mahd')
    for i, (x, z, a) in enumerate(((15.6, 8.6, 180), (20.4, 8.6, 180), (15.6, 6.2, 0), (20.6, 6.2, 0))):
        with k.at(x, 0, z, ry=a): S.table(k, 1.4, .7, .74, 'tabletop')
        with k.at(x, .74, z, ry=a + 180): S.pcset(k)
        with k.at(x, 0, z + (.7 if a else -.7), ry=a): S.tealchair(k, 'blueseat')
    # the counter by the doors
    with k.at(21.6, 0, 12.55): k.box(-.9, 0, -.3, .9, 1.02, .3, 'wainscot', lm=24, r=.004); k.box(-.94, 1.02, -.34, .94, 1.05, .34, 'white', lm=24, r=.004); k.solid((-.94, 0, -.34), (.94, 1.05, .34))
    with k.at(21.0, 1.05, 12.55): y = G.pot(k, .10, .16, 'potw', 'clay'); G.dieffenbachia(k, y, 14, .55, 15)
    for x, z in ((22.35, 12.08), (22.18, 12.06)):
        with k.at(x, 0, z): extinguisher(k, .55, .08)
def stairs(k):
    """the stair hall: cream and dark red squares set askew, the brown door, nine steps of speckled stone, the landing by its window, the flight up along the lane's wall"""
    x0, x1 = ST_.X; z0, z1 = ST_.Z; f = ST_.FAR; a0, b0, a1, b1 = ST_.F1; c0, d0, c1, d1 = ST_.F2; LY = ST_.LAND; D = (-.0, 0)
    plane(k, x0, z0, a0, z1, 'diag', o=(x0, 11.2)); dl = [(x, z) for x in (24.2, 26.2, 28.2) for z in (7.4, 9.4, 11.4)]; plane(k, x0, z0, a0, z1, 'plaster', H, up=False); [spot(k, x, z, H) for x, z in dl]
    glass(k, 'W', x0, z0, z1, joints=[q for q in (7.4, 8.6, 9.88, 10.42, 12.02)], doors=[(10.42, 12.02, 88, 88)], y1=3.0); face(k, 'W', x0, z0, z1, 'plaster', y0=3.0, lm=0); face(k, 'E', x0, z0, z1, 'plaster', y0=3.0, lm=0)
    with along(k, 'W', 11.22, x0 - .02): k.quad((-.45, 2.3, 0), (.45, 2.3, 0), (.45, 2.75, 0), (-.45, 2.75, 0), 'glassname', uv=[[1, 0], [0, 0], [0, 1], [1, 1]], lm=0)
    with along(k, 'W', 11.3, x0 - .25): hung(k, .36, .15, 2.78, 'exit', top=H)
    with along(k, 'S', 24.2, 10.6): hung(k, .7, .4, 2.25, 'sign_hall')
    face(k, 'S', z0, x0, f, CR); k.solid((x0, 0, z0 - .1), (f, H, z0)); skirt(k, 'S', z0, x0, f, mat='mahd')
    face(k, 'W', f, z0, b0, CR, [(8.8, 10.1, 0, 2.02)]); k.solid((f, 0, z0), (f + .15, H, b0)); skirt(k, 'W', f, z0, b0, [(8.8, 10.1)], mat='mahd'); door2(k, 'W', 9.45, f, .15, 1.3, 1.97, kind='b')
    with along(k, 'W', 10.52, f): picture(k, .45, .7, 'house', 1.15, .012, 'alu')
    block(k, 27.5, 12.2, 28.35, z1, CR)
    with along(k, 'W', 12.58, 27.5): picture(k, .5, .62, 'floors', 1.35, .015, 'alu')
    with k.at(28.55, 0, 12.35): extinguisher(k, .52, .08)
    outer(k, 'N', z1, x0, a0, [(23.05, 27.25, .2, 3.0)], CR, blinds_=False, cols=3, sk='mahd'); face(k, 'N', b1, a0, x1, CR, [(30.7, 32.0, 1.0, 2.9)], 0, UP + 3.1); face(k, 'W', a0, b1, z1, CR)
    for f_, c, h0, h1 in (('E', 30.7, 1.0, 2.9), ('W', 32.0, 1.0, 2.9)): face(k, f_, c, b1, z1 + .3, CR, y0=h0, y1=h1)
    plane(k, 30.7, b1, 32.0, z1 + .3, CR, 2.9, up=False); plane(k, 30.7, b1, 32.0, z1 + .3, 'white', 1.0)
    with along(k, 'N', 0, z1 + .2):
        with k.at(-32.0, 0, 0): window(k, 1.3, 1.0, 2.9, 3, None)
    k.solid((a0, 0, b1), (x1, UP + 3, z1)); n = 9; r = LY / n; t = (a1 - a0) / (n - 1)
    def step(i, y, box_): x_, z_, X_, Z_ = box_
    for i in range(n - 1): x = a0 + i * t; y = (i + 1) * r; plane(k, x - .02, b0, x + t, b1, 'stairstone', y, lm=30); face(k, 'W', x, b0, b1, 'stairstone', y0=y - r, y1=y - .02, lm=30); k.box(x - .02, y - .025, b0, x + .02, y + .001, b1, 'greysteel', lm=0)
    face(k, 'W', a1, b0, b1, 'stairstone', y0=LY - r, y1=LY, lm=30); plane(k, a1, b0, x1, b1, 'stairstone', LY, lm=30)
    m = 15; r2 = (UP - LY) / m; t2 = (d1 - d0) / (m - 1)
    for i in range(m - 1): z = d1 - i * t2; y = LY + (i + 1) * r2; plane(k, c0, z - t2, c1, z + .02, 'stairstone', y, lm=30); face(k, 'S', z, c0, c1, 'stairstone', y0=y - r2, y1=y - .02, lm=30); k.box(c0, y - .025, z - .02, c1, y + .001, z + .02, 'greysteel', lm=0)
    face(k, 'S', d0, c0, c1, 'stairstone', y0=UP - r2, y1=UP, lm=30)
    # what closes it in: the wall beside the lower flight, the wall between, the lane's wall with its window, the sides under the steps
    face(k, 'S', b0, a0, c0, CR, y0=0, y1=UP); face(k, 'E', c0, d0, b0, CR, y0=0, y1=UP); face(k, 'W', x1, z0, b1, CR, [(8.95, 10.2, 4.85, 6.85)], 0, UP + 3.1); k.solid((x1, 0, z0), (x1 + .3, UP + 3, z1)); k.solid((a0, 0, b0 - .12), (c0, UP - .05, b0)); k.solid((c0 - .12, 0, d0), (c0, UP - .05, b0))
    for f_, c in (('S', 8.95), ('N', 10.2)): face(k, f_, c, x1, x1 + .3, CR, y0=4.85, y1=6.85)
    plane(k, x1, 8.95, x1 + .3, 10.2, CR, 6.85, up=False); plane(k, x1, 8.95, x1 + .3, 10.2, 'white', 4.85)
    with along(k, 'W', 0, x1 + .2):
        with k.at(8.95, 0, 0): window(k, 1.25, 4.85, 6.85, 3, None)
    plane(k, a0, b0, a0 + .15, b1, CR, H, up=False); face(k, 'W', a0, b0, b1, CR, y0=H, y1=UP); face(k, 'E', a0 + .15, b0, b1, CR, y0=H, y1=UP); y = UP + 3.1; plane(k, a0, z0 - 1.8, x1, z1, 'plaster', y, up=False, holes=[(a0, z0 - 1.8, c0, b0), (c0, z0 - 1.8, x1, d0)]); fitting(k, 31.0, 11.75, y - .002, 1.2, .6); fitting(k, 33.1, 9.2, y - .002, .6, 1.2)
    rail = [(a0 + .1, .95 + r, b0 + .08), (a1 + .1, LY + .95, b0 + .08), (c0 + .08, LY + .95, b0 - .0), (c0 + .08, UP + .95, d0 + .3)]; k.tube(S.soft(rail), .025, 'mahd', n=10); [k.cyl((x, y - .95, b0 + .08), (x, y, b0 + .08), .009, 'tin2', n=6, caps=False) for x, y in [(a0 + .1 + (a1 - a0) * q, .95 + r + (LY - r) * q) for q in np.linspace(.04, .98, 8)]]; [k.cyl((c0 + .08, y - .95, z), (c0 + .08, y, z), .009, 'tin2', n=6, caps=False) for z, y in [(b0 + (d0 + .3 - b0) * q, LY + .95 + (UP - LY) * q) for q in np.linspace(.03, .97, 13)]]
    with k.at(33.3, LY, 12.1): y = G.pot(k, .19, .34, 'potdark', 'clay'); G.dieffenbachia(k, y, 21, 1.6, 27); k.solid((-.2, 0, -.2), (.2, 1., .2))
def shell(k, y1=3.75, up=True):
    """the building's own body, for the light alone: no sun or sky but by the windows"""
    a, b, c, d = X0 - .42, X1 + .42, Z0 - .42, Z1 + .42; q = 'shell'
    for f, p, a0, a1, hs in (('N', c, a, b, ()), ('S', c + .02, a, b, ()), ('S', d, a, b, [(-15, 9.3, -1, 4.3), (12.2, 13.7, .8, 3.1), (16.1, 21.3, 0, 3.2), (22.9, 27.4, 0, 3.2), (30.5, 32.2, .8, 3.1)]), ('W', a, c, d, [(-7.1, -5.1, .8, 2.8)]), ('E', b, c, d, [(8.75, 10.4, 4.6, 7.0)])): face(k, f, p, a0, a1, q, hs, -1, 7.6, lm=0)
    plane(k, a, c, 29.35, d, q, y1, lm=0); plane(k, 29.35, c, b, d, q, 7.55, lm=0); face(k, 'W', 29.35, c, d, q, y0=y1, y1=7.6, lm=0); face(k, 'S', -8.6, a, b, 'shellin', y0=-.1, y1=y1, lm=0); plane(k, a, c, b, d, q, -1.0, up=False, lm=0)
    for xd in (R1.DOOR, R2.DOOR):                                                    # the two rooms behind open doors, for the light on the leaves that stand in them
        for f, p, a0, a1 in (('S', -8.55, xd - 1.3, xd + 1.3), ('E', xd - 1.3, -8.55, -7.46), ('W', xd + 1.3, -8.55, -7.46)): face(k, f, p, a0, a1, 'litroom', y0=0, y1=H, lm=0)
        plane(k, xd - 1.3, -8.55, xd + 1.3, -7.46, 'litroom', H, up=False, lm=0); plane(k, xd - 1.3, -8.55, xd + 1.3, -7.46, 'litroom', 0, lm=0); k.lamp('panel', 1, (xd - .35, H - .05, -8.4), (.7, 0, 0), (0, 0, .5)); [k.lamp('panel', 1, (xd + q, H - .05, -8.4), (.5, 0, 0), (0, 0, .5)) for q in (-1.22, .72)]      # (one between the leaves, one behind each)
    for x0, x1 in ((-15.2, -4.25), (4.25, 9.3)): plane(k, x0, Z1 + .3, x1, d + .02, q, 3.05, lm=0)
def all_(vase=True):
    k = Kit(lm=26, small=.05); shell(k); hall(k, vase); service(k); waiting(k); corridor(k); east(k); stairs(k)
    for xd in (R1.DOOR, R2.DOOR): face(k, 'N', -7.455, xd - 1.3, xd + 1.3, 'litroom', [(xd - .67, xd + .67, 0, 2.17)], y0=0, y1=H, lm=0)      # (the rooms' own wall beside the doors: without it the leaves look into the back of the corridor's)
    return k
if __name__ == '__main__': k = all_(); m = k.done(); print(len(m['T']), 'triangles', len(m['lamps']), 'lamps', len(m['solids']), 'solids')
