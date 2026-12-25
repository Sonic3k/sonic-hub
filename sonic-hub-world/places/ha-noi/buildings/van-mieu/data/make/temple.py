"""Văn Miếu – Quốc Tử Giám in shapes. Where things stand is the map's (OpenStreetMap, laid into the axes of local.py), how they look is what photographs
of 2000–2018 show, heights are read off those photographs against people and doors: good to a hand or two. Parts:
  front   the forecourt with its four pillars and the great gate        nhapdao, thanhdat   the first two courts        khue   the pavilion
  well    the well of heaven's clarity and the stele houses             great   the court and the two halls               thaihoc   the rebuilt academy (2000)"""
from tk import *
AX = dict(dtm=1.4, kvc=.3, dthm=-.8, db=-.2, th=-1.5)
def cotvuong(g, x, z, y0, s, h, mat='voi', doi=None, top=None, face=(1,), cap=1., quay=0):
    """a square pillar with a waist at its foot, a couplet down its front, a head with a panel"""
    B = lambda a, y, b, m=mat, r=.02, lm=8: g.box(x - a, y, z - a, x + a, b, z + a, m, r=r, skip='y', lm=lm); e = s / 2
    B(e * 1.38, y0, y0 + .42); B(e * 1.20, y0 + .42, y0 + .52); B(e * 1.42, y0 + .52, y0 + .62); B(e * 1.12, y0 + .62, y0 + .78); B(e * 1.30, y0 + .78, y0 + .86); B(e, y0 + .86, y0 + h)
    if doi:
        for f in face:
            with g.at(x, 0, z, ry={1: 0, -1: 180, 2: 90, -2: -90}[f]): g.quad((-s * .36, y0 + 1.05, e + .012), (s * .36, y0 + 1.05, e + .012), (s * .36, y0 + h - .12, e + .012), (-s * .36, y0 + h - .12, e + .012), doi, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10)
    y = y0 + h; B(e * 1.22, y, y + .10); B(e * 1.42, y + .10, y + .20)
    if top:
        q = e * 1.18; B(q, y + .20, y + .20 + q * 2)
        for ry in (0, 90, 180, 270):
            with g.at(x, 0, z, ry=ry): g.quad((-q * .86, y + .26, q + .012), (q * .86, y + .26, q + .012), (q * .86, y + .14 + q * 2, q + .012), (-q * .86, y + .14 + q * 2, q + .012), 'tuong', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=8)
        y = y + .20 + q * 2; B(e * 1.42, y, y + .09); B(e * 1.62, y + .09, y + .19); B(e * 1.2, y + .19, y + .30); y += .30
        g.thu(top, x, y, z, s * (1.18 if top == 'nghe' else 1.22), quay, mat)      # a lion-dog, or four phoenixes back to back
    return y
def maivom(g, a, b, y, h, over=.35, mat='voicu', lift=.32, r=None, tg=0, **k):
    """a small roof of mortar over a gate"""
    g.roof(a + over, b + over, y, y + h, r=r if r is not None else a * .55, tg=tg, lift=lift, out=.10, mat=mat, under=mat, nu=14, nv=4, th=.10, lm=6, ulm=4, ridge='voi', rw=.13, rh=.16, tip=.28, mep=mat, **k)
def tamquan(g):
    """Văn Miếu Môn: two storeys of lime, pierced by arches"""
    X, ZF, ZB, H = 3.75, 3.1, -3.6, 4.35
    dr = arch(2.2, 3.05, 0, .42, 14); win = [rect(s * 2.62 - .46, 1.75, s * 2.62 + .46, 3.05) for s in (-1, 1)]
    g.thick([(-X, 0), (X, 0), (X, H), (-X, H)], [dr], ZF, ZF - .55, 'voi'); g.thick([(-X, 0), (X, 0), (X, H), (-X, H)], [arch(2.5, 3.2, 0, .42, 14)], ZB + .5, ZB, 'voi')
    for s in (-1, 1):
        g.panel((s * X, 0, ZF if s > 0 else ZB), (0, 0, -s), (0, 1, 0), ZF - ZB, H, 'voi'); q = s * 1.75; g.panel((q, .42, ZB + .5 if s > 0 else ZF - .55), (0, 0, s), (0, 1, 0), ZF - ZB - 1.05, 3.6, 'voi', turn=0); g.panel((q, .42, ZF - .55 if s > 0 else ZB + .5), (0, 0, -s), (0, 1, 0), ZF - ZB - 1.05, 3.6, 'voi')
        x = s * 2.62; g.quad((x - .55, 1.62, ZF + .02), (x + .55, 1.62, ZF + .02), (x + .55, 3.2, ZF + .02), (x - .55, 3.2, ZF + .02), 'dakhuyet', lm=0); g.quad((x - .48, 1.68, ZF + .05), (x + .48, 1.68, ZF + .05), (x + .48, 3.12, ZF + .05), (x - .48, 3.12, ZF + .05), 'votrien', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        for a, b, c, d in ((x - .62, 1.52, x + .62, 1.66), (x - .62, 3.14, x + .62, 3.26), (x - .62, 1.62, x - .52, 3.2), (x + .52, 1.62, x + .62, 3.2)): g.box(a, b, ZF, c, d, ZF + .09, 'voi', r=.01, skip='z', lm=0)
        for a, b, c, d in ((x - .62, 3.46, x + .62, 3.54), (x - .62, 4.10, x + .62, 4.18), (x - .62, 3.5, x - .55, 4.14), (x + .55, 3.5, x + .62, 4.14)): g.box(a, b, ZF, c, d, ZF + .06, 'voi', skip='z', lm=0)
        g.box(s * 1.58 - .17, .42, ZF, s * 1.58 + .17, 4.15, ZF + .12, 'voi', r=.01, skip='z', lm=8); g.quad((s * 1.58 - .13, .95, ZF + .135), (s * 1.58 + .13, .95, ZF + .135), (s * 1.58 + .13, 4.0, ZF + .135), (s * 1.58 - .13, 4.0, ZF + .135), 'doi1' if s > 0 else 'doi2', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        cotvuong(g, s * 4.05, ZF + .10, 0, .74, 3.85, 'voi', 'doi1' if s > 0 else 'doi2', 'nghe', quay=-55 * s); cotvuong(g, s * 4.0, ZB - .02, 0, .62, 3.7, 'voi', None, 'phuong')
        with g.at(s * 1.02, .42, ZF - .62, ry=s * 82): g.box(-.02 if s > 0 else -1.05, 0, -.04, 1.05 if s > 0 else .02, 2.5, .04, 'sonphang', r=.01, lm=6)
    a = arch(2.2, 3.05, 0, .42, 14); g.quad((-1.08, 2.42, ZF - .5), (1.08, 2.42, ZF - .5), (1.08, 3.2, ZF - .5), (-1.08, 3.2, ZF - .5), 'vang', lm=8, two=True)
    r0 = np.array(arch(2.2, 3.05, 0, .42, 14)); r1 = np.array([(p[0] * 1.17, .42 + (p[1] - .42) * 1.07) for p in r0]); g.net(np.stack([np.c_[r1, np.full(len(r1), ZF + .045)], np.c_[r0, np.full(len(r0), ZF + .045)]]), 'voi', 8)
    g.slab(-1.75, -ZF + .55, 1.75, -ZB - .5, 'gach', .42, .3, 'dabac', lm=8); g.box(-1.75, .10, ZF - .6, 1.75, .42, ZF + .0, 'dabac', skip='y', lm=8); g.box(-1.75, .10, ZB, 1.75, .42, ZB + .55, 'dabac', skip='y', lm=8)
    g.panel((-1.75, 4.02, ZB + .5), (1, 0, 0), (0, 0, 1), 3.5, ZF - ZB - 1.05, 'voi', lm=6)
    with g.at(z=ZF): g.steps(-1.45, 1.45, .0, .42, 3, .32)
    with g.at(z=ZB, ry=180): g.steps(-1.45, 1.45, .0, .42, 3, .32)
    # the terrace and its parapet
    for z in (ZF, ZB): g.box(-4.2, H, z - .1 if z > 0 else z - .22, 4.2, H + .10, z + .22 if z > 0 else z + .1, 'voi', r=.02, lm=6); g.box(-4.3, H + .10, z - .05 if z > 0 else z - .32, 4.3, H + .19, z + .32 if z > 0 else z + .05, 'voicu', r=.02, lm=6)
    for s in (-1, 1): g.box(s * X - .1 if s > 0 else s * X - .22, H, ZB, s * X + .22 if s > 0 else s * X + .1, H + .19, ZF, 'voi', r=.02, lm=6)
    g.panel((-X, H + .19, ZF), (1, 0, 0), (0, 0, -1), 2 * X, ZF - ZB, 'dalat', [(X - 2.6, 1.2, X + 2.6, 5.4)], lm=5)
    y0, y1 = H + .19, H + .92
    def lan(x0, z0, x1, z1, k):
        d = np.array([x1 - x0, z1 - z0]); L = np.linalg.norm(d)
        with g.at(x0, 0, z0, ry=-math.degrees(math.atan2(d[1], d[0]))):
            g.box(0, y0, -.10, L, y0 + .10, .10, 'voi', lm=0); g.box(0, y1 - .10, -.13, L, y1, .13, 'voicu', r=.015, lm=5)
            for i in range(k): a, b = L * i / k + .13, L * (i + 1) / k - .13; g.quad((a, y0 + .1, 0), (b, y0 + .1, 0), (b, y1 - .1, 0), (a, y1 - .1, 0), 'lancan', lm=0); g.box(L * (i + 1) / k - .13, y0, -.12, L * (i + 1) / k + .13, y1 + .08, .12, 'voi', r=.012, skip='y', lm=0)
    lan(-3.7, ZF + .05, 3.7, ZF + .05, 5); lan(-3.7, ZB - .05, 3.7, ZB - .05, 5); [lan(s * 3.72, ZB, s * 3.72, ZF, 4) for s in (-1, 1)]
    # the upper storey
    U, D, y, t = 2.72, 2.05, H + .19, 7.62
    with g.at(z=-.25):
        op = [arch(1.42, 2.58, 0, y + .02, 12), arch(.88, 2.36, -1.74, y + .02, 10), arch(.88, 2.36, 1.74, y + .02, 10)]; O = [(-U, y), (U, y), (U, t), (-U, t)]
        g.thick(O, op, D, D - .42, 'voi'); g.thick(O, op, -D + .42, -D, 'voi')
        for s in (-1, 1):
            with g.at(ry=s * 90): g.thick([(-D, y), (D, y), (D, t), (-D, t)], [arch(1.3, 2.45, 0, y + .02, 12)], U, U - .4, 'voi')
        g.flat(-U + .3, -D + .3, U - .3, D - .3, 'gach', y + .02, lm=6); g.panel((-U + .3, t - .25, -D + .3), (1, 0, 0), (0, 0, 1), 2 * U - .6, 2 * D - .6, 'voi', lm=5)
        for z, s in ((D, 1), (-D, -1)):
            for x in (-2.55, -1.02, 1.02, 2.55): g.box(x - .14, y, z if s > 0 else z - .07, x + .14, t, z + .07 if s > 0 else z, 'voi', skip='z' if s > 0 else 'Z', lm=0)
            for x in (-1.72, 0, 1.72): w = .55 if x else .80; g.box(x - w, t - .36, z if s > 0 else z - .05, x + w, t - .08, z + .05 if s > 0 else z, 'voi', skip='z' if s > 0 else 'Z', lm=0)
        g.quad((-.72, t - .34, D + .065), (.72, t - .34, D + .065), (.72, t - .10, D + .065), (-.72, t - .10, D + .065), 'b_vmm', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        with g.at(0, y + .95, 0): g.lathe([(.33, 0), (.31, .06), (.27, .3), (.25, .62), (.17, .78), (.02, .84)], 'dong', 14); g.cyl((0, .84, 0), (0, 2.1, 0), .025, 'go', n=6)        # the bell that hangs there
        for k, (o, h) in enumerate(((.10, .09), (.22, .08))): g.box(-U - o, t + .09 * k, -D - o, U + o, t + .09 * k + h, D + o, 'voi', lm=5)
        maivom(g, U, D, t + .17, .75, .42, lift=.42, r=2.2, tg=0, hip=True)
        n0, n1 = t + .62, t + 1.32; g.box(-2.25, n0, -1.55, 2.25, n1, 1.55, 'voi', skip='y', lm=7)
        for z, s in ((1.55, 1), (-1.55, -1)):
            for x, w in ((0, .78), (-1.55, .52), (1.55, .52)): g.box(x - w, n0 + .22, z - .01 if s > 0 else z - .03, x + w, n1 - .12, z + .03 if s > 0 else z + .01, 'voicu', lm=0)
        maivom(g, 2.25, 1.55, n1, .62, .32, lift=.42, r=1.75, tg=.45, hip=True)
        yy = n1 + .74; g.nguyet(0, yy, 0, .34); [g.cuon((s * 1.45, yy - .05, 0), (s * 1., 0), .55, 'voi', 1.1, 12, 1, .2) for s in (-1, 1)]
    # the panels beside it, the two small gates
    for s in (-1, 1):
        g.box(s * 4.95 - .55, 0, 1.75, s * 4.95 + .55, 2.62, 2.35, 'voi', skip='y', lm=8); g.box(s * 4.95 - .62, 2.62, 1.65, s * 4.95 + .62, 2.78, 2.45, 'voicu', r=.02, lm=5); g.quad((s * 4.95 - .46, .42, 2.365), (s * 4.95 + .46, .42, 2.365), (s * 4.95 + .46, 2.42, 2.365), (s * 4.95 - .46, 2.42, 2.365), 'longho', [[0, 0], [1, 0], [1, 1], [0, 1]] if s > 0 else [[1, 0], [0, 0], [0, 1], [1, 1]], lm=12)
        with g.at(s * 6.45, 0, 1.95): congnho(g)
def congnho(g, w=.95, W=1.0, H=2.95, D=.65, door='sonphang', open_=0, y=.10, bien=None):
    """a small gate: an arch under two little roofs"""
    o = [(-W, 0), (W, 0), (W, H), (-W, H)]; h = arch(w, 2.1, 0, y, 10); g.thick(o, [h], D, -D, 'voi', rim=False)
    for s in (-1, 1): g.panel((s * W, 0, D if s > 0 else -D), (0, 0, -s), (0, 1, 0), 2 * D, H, 'voi'); [g.box(s * W * .86 - .13, 0, z if z > 0 else z - .07, s * W * .86 + .13, H, z + .07 if z > 0 else z, 'voi', skip='z' if z > 0 else 'Z', lm=0) for z in (D, -D)]
    g.box(-w / 2 - .3, 0, D, w / 2 + .3, y, D + .32, 'dabac', r=.01, skip='yz', lm=0)
    if door and not open_: g.quad((-w / 2 - .02, y, D - .40), (w / 2 + .02, y, D - .40), (w / 2 + .02, y + 2.12, D - .40), (-w / 2 - .02, y + 2.12, D - .40), door, lm=6, two=True)
    if door and open_:
        for s in (-1, 1):
            with g.at(s * w / 2, y, -D + .15, ry=s * 100): g.box(0 if s < 0 else -w / 2, 0, -.025, w / 2 if s < 0 else 0, 2.0, .025, door, lm=0)
    for z, s in ((D, 1), (-D, -1)): g.box(-.62, 2.42, z if s > 0 else z - .05, .62, 2.80, z + .05 if s > 0 else z, 'voicu', skip='z' if s > 0 else 'Z', lm=0); g.quad((s * -.42, 2.46, z + s * .06), (s * .42, 2.46, z + s * .06), (s * .42, 2.76, z + s * .06), (s * -.42, 2.76, z + s * .06), bien or 'voi', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    maivom(g, W, D, H, .34, .24, lift=.24, r=.6); g.box(-.74, H + .24, -.42, .74, H + .72, .42, 'voi', skip='y', lm=5); [g.box(x - .17, H + .36, .42, x + .17, H + .62, .44, 'voicu', skip='z', lm=0) for x in (-.48, 0, .48)]; maivom(g, .74, .42, H + .72, .34, .24, lift=.26, r=.62, tg=.4)
def congvom(g, w=1.15, W=1.12, H=2.72, D=.55, tron=True, bien=None, h=2.15, y=.06):
    """a lime gate under a rounded head (beside the pavilion), or a small one with a step on top"""
    hd = [(W, 0), (W, H - .35)] + [(W * .82 * math.cos(a), H - .35 + .72 * math.sin(a)) for a in np.linspace(0, math.pi, 13)] + [(-W, H - .35), (-W, 0)] if tron else rect(-W, 0, W, H)
    g.thick(hd, [arch(w, h, 0, y, 12)], D, -D, 'voitrang'); g.box(-w / 2, 0, -D, w / 2, y, D, 'dabac', skip='y', lm=0)
    for s in (-1, 1): [g.box(s * W * .84 - .12, 0, z if z > 0 else z - .06, s * W * .84 + .12, H - .38, z + .06 if z > 0 else z, 'voitrang', skip='z' if z > 0 else 'Z', lm=0) for z in (D, -D)]
    if tron: [g.box(-W - .08, H - .42, z, W + .08, H - .30, z + .1, 'voi', r=.01, lm=0) for z in (D, -D - .1)]
    else: g.box(-W - .14, H, -D - .14, W + .14, H + .12, D + .14, 'voicu', r=.02, lm=5); g.box(-W * .75, H + .12, -D * .8, W * .75, H + .3, D * .8, 'voicu', skip='y', lm=0); g.box(-W * .4, H + .3, -D * .5, W * .4, H + .55, D * .5, 'voicu', r=.04, skip='y', lm=0)
    if bien:
        for z, s in ((D + .07, 1), (-D - .07, -1)): g.quad((s * -.42, H - .30, z), (s * .42, H - .30, z), (s * .42, H + .02, z), (s * -.42, H + .02, z), bien, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def tuongtrang(g, a, b, h=1.7, k=2.3, mat='voitrang', o=.58, step=0):
    """the pale wall of the inner courts, with small fretted openings"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(1, int(L / k)); y = h * .52; H = [((L / n) * (i + .5) - o / 2, y, (L / n) * (i + .5) + o / 2, y + o) for i in range(n)] if L > 2 else []
    with g.at(a[0], 0, -a[1], ry=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))):
        t = .15; g.panel((0, 0, t), (1, 0, 0), (0, 1, 0), L, h, mat, H); g.panel((L, 0, -t), (-1, 0, 0), (0, 1, 0), L, h, mat, [(L - q[2], q[1], L - q[0], q[3]) for q in H])
        for q in H: g.reveal(rect(*q), t, -t, mat, lm=0, foot=True); g.quad((q[0], q[1], 0), (q[2], q[1], 0), (q[2], q[3], 0), (q[0], q[3], 0), 'vothung', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        g.box(-.05, h, -t - .10, L + .05, h + .08, t + .10, 'voi', r=.012, lm=5); g.gable(-.05, L + .05, t + .04, h + .08, .14, 'voicu', 5); g.box(0, 0, -t - .05, L, .22, t + .05, 'voicu', skip='y', lm=5)
def tuonglancan(g, a, b, k=2.85, mat='voixam'):
    """the wall on either side of the middle gate, as the panoramas of 2018 have it: grey plaster, a pier every three metres, between them a panel sunk in its frame and over it a row of small turned balusters under the coping"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(1, round(L / k)); w = L / n; t, y0, y1, y2 = .13, 1.20, 1.32, 1.70; H = [(i * w + .34, .40, (i + 1) * w - .34, y0 - .12) for i in range(n)]
    with g.at(a[0], 0, -a[1], ry=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))):
        g.panel((0, 0, t), (1, 0, 0), (0, 1, 0), L, y0, mat, H); g.panel((L, 0, -t), (-1, 0, 0), (0, 1, 0), L, y0, mat, [(L - q[2], q[1], L - q[0], q[3]) for q in H]); g.box(0, 0, -t - .05, L, .24, t + .05, 'voicu', skip='y', lm=5)
        for q in H:
            for s in (1, -1): z = s * (t - .045); g.reveal(rect(*q), s * t, z, mat, lm=0, foot=True); g.quad(*(((q[0], q[1], z), (q[2], q[1], z), (q[2], q[3], z), (q[0], q[3], z)) if s > 0 else ((q[2], q[1], z), (q[0], q[1], z), (q[0], q[3], z), (q[2], q[3], z))), mat, lm=5)
        g.box(0, y0, -t - .05, L, y1, t + .05, 'voicu', r=.012, lm=5); g.box(-.03, y2, -t - .07, L + .03, y2 + .13, t + .07, 'voicu', r=.015, lm=5)
        for i in range(n):
            m = int((w - .36) / .155)
            for j in range(m):
                with g.at((i + .5) * w + (j - (m - 1) / 2) * .155, 0, 0): g.lathe([(.030, y1), (.052, y1 + .11), (.030, y1 + .25), (.046, y2)], mat, 6)
        for i in range(n + 1): x = i * w; g.box(x - .16, 0, -t - .09, x + .16, y2 + .19, t + .09, mat, r=.01, skip='y', lm=5); g.box(x - .20, y2 + .19, -t - .13, x + .20, y2 + .27, t + .13, 'voicu', r=.01, lm=5)
def cotgieng(g, x, H=.95):
    """a post of the parapet with its stepped cap"""
    g.box(x - .165, 0, -.165, x + .165, H, .165, 'voi', skip='yY', lm=6)
    for s in (1, -1): g.box(x - .10, .16, s * .165 - .012, x + .10, H - .12, s * .165 + .012, 'voi', skip='yY', lm=0)
    g.box(x - .195, H, -.195, x + .195, H + .045, .195, 'voi', skip='Y', lm=0); g.box(x - .235, H + .045, -.235, x + .235, H + .095, .235, 'voi', r=.012, lm=0)
    with g.at(x, H + .095, 0): q = math.sqrt(2); g.lathe([(.205 * q, 0), (.190 * q, .035), (.105 * q, .115), (.070 * q, .130), (.060 * q, .165), (.004, .180)], 'voi', 4, a0=45, a1=405)
def langieng(g, a, b, seq):
    """a length of parapet between two posts, along points (u, v): under a coping of three steps panels pierced (p: glazed tiles, 1.43 m) and panels plain (b: .68 m) by turns, a pier of .33 between them, as measured off a panorama of 3/2018
    and seen in the photographs of 14–16/10/2011. Drawn out or drawn in a little so that the row comes out even"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); w = {'p': 1.43, 'b': .68}; k = (L - .33) / (sum(w[q] for q in seq) + .335 * (len(seq) + 1)); y0, y1, e = .17, .585, .10
    with g.at(a[0], G0, -a[1], ry=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))):
        x, H = .165 + .335 * k, []
        for q in seq: H.append((x, x + w[q] * k, q)); x += (w[q] + .335) * k
        for s in (1, -1): g.panel((0 if s > 0 else L, 0, s * e), (s, 0, 0), (0, 1, 0), L, .73, 'voi', [((p, y0, q, y1) if s > 0 else (L - q, y0, L - p, y1)) for p, q, _ in H], lm=7)
        for p, q, c in H:
            d = 0 if c == 'p' else .062                            # (how far in the panel lies behind the face)
            for s in (1, -1):
                g.panel((p, y0, s * e) if s > 0 else (q, y0, s * e), (s, 0, 0), (0, 0, -s), q - p, e - d, 'voi', lm=0); g.panel((p, y1, s * d) if s > 0 else (q, y1, s * d), (s, 0, 0), (0, 0, s), q - p, e - d, 'voi', lm=0)
                for x, f in ((p, 1), (q, -1)): z0, z1 = (s * d, s * e); g.quad((x, y0, z1 if f * s > 0 else z0), (x, y0, z0 if f * s > 0 else z1), (x, y1, z0 if f * s > 0 else z1), (x, y1, z1 if f * s > 0 else z0), 'voi', lm=0)
                if c == 'b': g.panel((p if s > 0 else q, y0, s * d), (s, 0, 0), (0, 1, 0), q - p, y1 - y0, 'voi', lm=6)
            if c == 'p': n = round((q - p) / .286); [g.quad((p, y0, z), (q, y0, z), (q, y1, z), (p, y1, z), 'guogieng', [[0, 0], [n / 2, 0], [n / 2, 1], [0, 1]], lm=0) for z in (.03, -.03)]
        for y, h, d in ((.72, .055, .135), (.775, .055, .185), (.83, .05, .140)): g.box(0, y, -d, L, y + h, d, 'voi', skip='xX', lm=5 if y > .8 else 0)
        g.box(0, 0, -.125, L, .10, .125, 'voi', skip='xXy', lm=0)
def aovuong(g, u0, v0, u1, v1, y=-.62, water='nuocxanh', lily=0, cua=(), giua=()):
    """a pond in a brick basin behind its low stone parapet. cua: gates of iron in it, (side, where along it); giua: posts between the corners, (side, where)"""
    for a, b, c, d in ((u0, v0, u1, v0), (u1, v0, u1, v1), (u1, v1, u0, v1), (u0, v1, u0, v0)):
        L = math.hypot(c - a, d - b); e = np.array([c - a, d - b]) / L; g.panel((c, y - .3, -d), (-e[0], 0, e[1]), (0, 1, 0), L, G0 - y + .3 + .06, 'vo', lm=5)
    g.flat(u0, v0, u1, v1, water, y, lm=5)
    for n, a, b in (('s', (u0, v0), (u1, v0)), ('e', (u1, v0), (u1, v1)), ('n', (u1, v1), (u0, v1)), ('w', (u0, v1), (u0, v0))):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; at = sorted([(0, 0)] + [(x, 0) for q, x in giua if q == n] + [(x + s * 1.25, s) for q, x in cua if q == n for s in (-1, 1)] + [(L, 0)])
        for (p, i), (q, j) in zip(at[:-1], at[1:]):
            with g.at((a + d * p)[0], G0, -(a + d * p)[1], ry=math.degrees(math.atan2(d[1], d[0]))):
                cotgieng(g, 0)
                if i < 0 < j:
                    for k in (0, 1): m = (q - p) / 2; g.quad((.165 + k * (m - .165), .04, 0), (m + k * (m - .165), .04, 0), (m + k * (m - .165), .90, 0), (.165 + k * (m - .165), .90, 0), 'tho', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
            if i < 0 < j: continue
            l = q - p; f = 'p' if n in 'ew' and cua else 'b'; r = lambda m: (l - .33) / (sum((1.43, .68)[(x + (f == 'b')) % 2] for x in range(m)) + .335 * (m + 1)); m = min(range(1, 22, 2), key=lambda m: abs(math.log(r(m)))); langieng(g, a + d * p, a + d * q, ''.join(('pb', 'bp')[f == 'b'][x % 2] for x in range(m)))
    for k in range(lily): a = g.rng.random(3); r = .8 + .7 * a[2]; x, z = u0 + 1 + (u1 - u0 - 2) * a[0], v0 + 1 + (v1 - v0 - 2) * a[1]; t = a[2] * 6.28; c, s = math.cos(t) * r, math.sin(t) * r; g.add([[x - c + s, y + .015, -(z - s - c)], [x + c + s, y + .015, -(z + s - c)], [x + c - s, y + .015, -(z + s + c)], [x - c - s, y + .015, -(z - s + c)]], [[0, 1, 0]] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'sung', lm=0)
# ── wooden halls ──
def khung(g, xs, zs, y0, ye, rise, wood='son', r=.17, base=.10, skip=(), xa=True, inner=None, foot='da', yx=None, beam=.26, ridge=None, chan=0):
    """posts at every x and z (heights follow the slope: rise(z) over the eave's height), ties along and across. skip: (i, j) left out"""
    for i, x in enumerate(xs):
        for j, z in enumerate(zs):
            if (i, j) not in skip: g.cot(x, z, y0, ye + rise(z) - .10, r if j in (0, len(zs) - 1) else r * 1.18, wood, base, foot=foot, chan=chan, n=10 if not chan or j in (0, len(zs) - 1) else 14)
    for j, z in enumerate(zs):                                      # (ridge: how far to either side the roof's own ridge runs: the inner ties stop there, the end slopes come down beyond)
        h = ye + rise(z) - .10 - beam; e = xs[-1] if ridge is None or j in (0, len(zs) - 1) else min(xs[-1], ridge); g.xa((-e, z), (e, z), h, .13, beam, wood)
    if xa:
        for i, x in enumerate(xs):
            if ridge is not None and abs(x) > ridge + .1: continue
            for a, b in zip(zs[:-1], zs[1:]): h = ye + min(rise(a), rise(b)) - .10 - beam; g.xa((x, a), (x, b), h - .05, .14, beam + .04, wood)
def nen(g, a, b, y, mat='gach', side='dabac', kerb=.34, lm=7, z0=None):
    """a hall's floor: a kerb of stone round it"""
    g.box(-a, -.1, -b, a, y, b, side, skip='yY', lm=6); t = kerb
    for x0, z0_, x1, z1 in ((-a, b - t, a, b), (-a, -b, a, -b + t), (-a, -b + t, -a + t, b - t), (a - t, -b + t, a, b - t)): g.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0_, side, lm=6)
    g.panel((-a + t, y, b - t), (1, 0, 0), (0, 0, -1), 2 * (a - t), 2 * (b - t), mat, lm=lm)
def hoi(g, x, b, y0, y, f, mat='voitrang', t=.32, sx=1, cap='voi', inner=None, win=None, lm=6):
    """a gable wall at x under a two-sided roof: b its half depth, f(z) how high the roof's underside is there"""
    zs = np.linspace(-b, b, 13); top = [(z, f(z) - .02) for z in zs]; o = [(-b, y0)] + [(b, y0)] + [(z, h) for z, h in reversed(top)]
    with g.at(x, 0, 0, ry=90 * sx): W = [win] if win else []; g.face([(-p[0] * sx * 1. if False else p[0] * (-1 if sx > 0 else 1), p[1]) for p in o], W, mat, t / 2, lm=lm); g.face([(p[0] * (-1 if sx > 0 else 1), p[1]) for p in o], W, inner or mat, -t / 2, True, lm); [g.reveal(h, t / 2, -t / 2, mat, lm=0, foot=True) for h in W]
    for s in (-1, 1): g.box(x - t / 2, y0, s * b - .02, x + t / 2, f(b) - .02, s * b + .02, mat, lm=0)
def daitrung(g, name='b_dtm', a=3.65, b=2.55, ye=3.0, yr=4.95, y=.52, wood='son', roofmat='ngoi', over=.95, gw='voitrang', doors=True, sg=2, orn=True, posts=(-1.32, 1.32)):
    """a gate of three bays between two gable walls: Đại Trung Môn, Đại Thành Môn, the gate of Thái Học"""
    nen(g, a + .15, b + .25, y, 'gach'); H = yr - ye; B = b + over; f = lambda z: ye + H * (1 - ((1 + .16) * abs(z) / B - .16 * (abs(z) / B) ** 2)) - .16; xs = [-a + .22, *posts, a - .22]; zs = (-b + .25, 0, b - .25)
    khung(g, xs, zs, y, 0, f, wood, .15)
    for s in (-1, 1): hoi(g, s * (a + .02), b, y - .02, y, f, gw, .30, s); cotvuong_ = None
    g.roof(a + .30, B, ye, yr, sag=.16, lift=0, mat=roofmat, nu=16, nv=5, ridge='voi', rw=.24, rh=.30)
    if orn:
        g.nguyet(0, yr + .26, 0, .26)
        for s in (-1, 1): g.cuon((s * (a - .25), yr + .16, 0), (-s, 0), .62, 'voi', 1.15, 12, 1, .2); g.rong(s * 1.9, s * .55, yr + .20, 0, .55, r=.07); g.box(s * (a + .3) - .16, yr - .1, -.2, s * (a + .3) + .16, yr + .62, .2, 'voi', r=.03, lm=0)
    if doors:
        for x0, x1 in zip(xs[:-1], xs[1:]):
            w = (x1 - x0 - .34) / 2; mid = abs(x0 + x1) < .1
            for s in (-1, 1):
                xh = x0 + .17 if s < 0 else x1 - .17
                with g.at(xh, y, .02, ry=(-s * 96 if mid or True else 0)):
                    u = [[0, 0], [w, 0], [w, 2.4], [0, 2.4]]; q = [(0, .12, 0), (-s * w, .12, 0), (-s * w, 2.30, 0), (0, 2.30, 0)]; q = q if s < 0 else [q[1], q[0], q[3], q[2]]; g.quad(*q, 'song' if wood == 'son' else 'buc', [[0, 0], [1, 0], [1, 1], [0, 1]] if False else ([[0, 0], [.75, 0], [.75, 2.4], [0, 2.4]] if wood == 'son' else [[0, 0], [.75, 0], [.75, 2.7], [0, 2.7]]), lm=0, two=True)
            g.box(x0, y, -.07, x1, y + .12, .07, wood, r=.01, lm=0); g.xa((x0, 0), (x1, 0), y + 2.34, .10, .16, wood)
    if name: g.quad((-1.0, f(0) - .98, .10), (1.0, f(0) - .98, .10), (1.0, f(0) - .32, .16), (-1.0, f(0) - .32, .16), name, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0, two=False); 
    if name: z = b - .10; g.quad((-.72, f(z) - .66, z), (.72, f(z) - .66, z), (.72, f(z) - .16, z + .14), (-.72, f(z) - .16, z + .14), name, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    for s in ((1, -1) if sg == 2 else (1,)):
        with g.at(ry=0 if s > 0 else 180): g.steps(-1.15, 1.15, b + .25, y, 3, .34)
def khue(g):
    """Khuê Văn Các: a red room with round windows on four white piers. Its measures: solved from a panorama of 3/2018 by the well (the piers 4.84 m from side to side, the gallery 5.0, the rail 4.66 up), its window, struts and
    colours from the photographs of 14–16/10/2011: a ring that stands free in a square opening, sixteen short rays from it to the frame, nothing inside it; the lacquer faded to a dull rose"""
    y = .60; nen(g, 3.4, 3.4, y, 'gach', 'dabac', .42)
    for ry in (0, 180):
        with g.at(ry=ry): g.steps(-1.35, 1.35, 3.4, y, 4, .33)
    P, e, t = 2.05, .37, 3.78; W, V, N = 'sonkhue', 'sonkhuep', 'sonkhuen'; O = P + e
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * P, sz * P; g.box(x - e - .03, y, z - e - .03, x + e + .03, y + .23, z + e + .03, 'voi', r=.015, skip='y', lm=8); g.box(x - e, y + .23, z - e, x + e, t, z + e, 'voitrang', skip='yY', lm=8)
            for ry in (0, 90, 180, 270):
                with g.at(x, 0, z, ry=ry): g.quad((-e + .10, y + .36, e + .008), (e - .10, y + .36, e + .008), (e - .10, t - .14, e + .008), (-e + .10, t - .14, e + .008), 'mayda', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10)
    for s in (-1, 1): g.box(-P, t - .27, s * P - .14, P, t - .02, s * P + .14, W, r=.02, lm=0); g.box(s * P - .14, t - .27, -P, s * P + .14, t - .02, P, W, r=.02, lm=0)
    for ry in (0, 90, 180, 270):
        with g.at(ry=ry): g.box(-O - .02, t, O - .30, O + .02, t + .10, O + .02, 'voitrang', skip='z', lm=6); g.box(-P + e, t - .05, O - .10, P - e, t + .002, O + .006, 'sonmoi', lm=0)
    for k in np.linspace(-1.5, 1.5, 5): g.box(-2.3, t + .04, k - .06, 2.3, t + .20, k + .06, W, lm=0)
    F, B, R = t + .32, 2.50, 1.77; g.box(-B, F - .06, -B, B, F, B, V, r=.01, lm=6)
    # the band of scrolls and the gallery's rail: between its two posts the middle of each side is open but for a low bar
    for ry in (0, 90, 180, 270):
        with g.at(ry=ry):
            X, Y = np.meshgrid(np.linspace(-B, B, 13), [t + .112, t + .145, t + .215, F - .062]); g.net(np.stack([X, Y, np.full_like(X, B - .018)], -1), 'dienkhue', 0, uv=np.stack([(X + B) / 2.5, (Y - t - .10) / (F - .055 - t - .10)], -1)); g.box(-B - .02, t + .08, B - .06, B + .02, t + .115, B + .015, W, lm=0); g.box(-B - .03, F - .06, B - .06, B + .03, F + .012, B + .03, W, lm=0)
            for x in (-B + .05, -.90, .90): g.box(x - .05, F, B - .10, x + .05, F + .66, B, N, lm=0); g.box(x - .065, F + .66, B - .115, x + .065, F + .70, B + .015, N, lm=0); g.box(x - .045, F + .70, B - .095, x + .045, F + .745, B - .005, N, r=.012, lm=0)
            for x0, x1 in ((-B + .1, -.95), (.95, B - .05)):
                for h, k, m in ((.04, .05, W), (.24, .045, N), (.50, .06, N)): g.box(x0, F + h, B - .05 - k / 2, x1, F + h + k, B - .05 + k / 2, m, lm=0)
                for x in np.linspace(x0, x1, 13)[1:-1]: g.box(x - .016, F + .285, B - .064, x + .016, F + .50, B - .036, N, skip='yYz', lm=0)
            g.box(-.85, F + .20, B - .075, .85, F + .25, B - .025, N, lm=0); g.box(-.85, F + .03, B - .07, .85, F + .08, B - .03, W, lm=0); [g.box(x - .03, F + .08, B - .07, x + .03, F + .20, B - .03, N, skip='yY', lm=0) for x in (-.30, .30)]
    # the room: posts, boards with a couplet, the ring and its rays
    T, h0, h1, hw = F + 2.30, F + .46, F + 2.12, .83; c = (h0 + h1) / 2; o, i = .745, .635
    for ry in (0, 90, 180, 270):
        with g.at(ry=ry):
            g.thick(rect(-R, F, R, T), [rect(-hw, h0, hw, h1)], R, R - .07, V, lm=8); g.cyl((-R, F, R), (-R, T + .02, R), .13, W, n=12, caps=False, lm=6)
            for s in (-1, 1):
                g.box(s * (hw + .06) - .06, F, R - .09, s * (hw + .06) + .06, T, R + .06, W, r=.01, skip='yY', lm=0); g.box(s * 1.50 - .035, F, R, s * 1.50 + .035, T, R + .035, W, skip='yYz', lm=0)
                g.quad((s * 1.235 - .13, F + .52, R + .010), (s * 1.235 + .13, F + .52, R + .010), (s * 1.235 + .13, T - .34, R + .010), (s * 1.235 - .13, T - .34, R + .010), ('kvdoi1' if s > 0 else 'kvdoi2') + '#c9a49a', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
            for a, b, k in ((h0 - .13, h0, .07), (h1, h1 + .10, .07), (T - .10, T + .04, .06), (F + .02, F + .12, .05)): g.box(-R, a, R - .06, R, b, R + k, W, lm=0)
            g.thick(disk(0, c, o, 30), [disk(0, c, i, 30)], R + .035, R - .045, N, lm=0)
            for k in range(16): a = k * math.pi / 8; d = np.array([math.cos(a), math.sin(a), 0]); q = hw / max(abs(d[0]), abs(d[1])); m = np.array([0, c, R - .005]); g.cyl(m + d * (o - .02), m + d * (q + .01), .026, W, n=5, caps=False)
            # struts under the eaves, knots carved on them
            for x in (-R, -hw - .06, hw + .06, R): S = np.array([[x, T - .92, R + .10], [x, T - .50, R + .36], [x, T + .02, R + 1.12]]); g.tube(S, .055, W, 5, caps=False); [g.ball(*(S[0] * (1 - q) ** 2 + 2 * S[1] * q * (1 - q) + S[2] * q * q), .078, W, 6, 4, .8) for q in (.25, .42, .59, .76)]
        with g.at(ry=ry + 45): S = np.array([[0, T - .92, R * 1.414 + .10], [0, T - .46, R * 1.414 + .52], [0, T + .10, R * 1.414 + 1.72]]); g.tube(S, .062, W, 5, caps=False); [g.ball(*(S[0] * (1 - q) ** 2 + 2 * S[1] * q * (1 - q) + S[2] * q * q), .088, W, 6, 4, .8) for q in (.22, .36, .50, .64, .78)]
    g.quad((-.42, T - .36, R + .075), (.42, T - .36, R + .075), (.42, T - .02, R + .115), (-.42, T - .02, R + .115), 'b_kvc', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    g.flat(-R, -R, R, R, V, F + .012, lm=5); g.panel((-R, T + .02, -R), (1, 0, 0), (0, 0, 1), 2 * R, 2 * R, V, lm=4)
    # two roofs of tube tiles
    g.skirt(1.72, 1.72, 3.12, 3.12, T + .92, T + .06, .42, 'ngoiong', 20, .16, under='ruido', rmat='voicu', rw=.17, rh=.17, p=5, lm=7); [g.cuon((sx * 3.28, T + .53, sz * 3.28), (sx * .7, sz * .7), .42, 'voicu', 1.0, 10, 1, .2) for sx in (-1, 1) for sz in (-1, 1)]
    g.box(-1.74, T, -1.74, 1.74, T + .94, 1.74, V, skip='yY', lm=0)      # (the loft: one looked through under the lower roof)
    K = T + .80; g.box(-1.78, K, -1.78, 1.78, K + .42, 1.78, V, skip='yY', lm=6)
    g.roof(2.36, 2.36, K + .38, K + 1.62, r=1.28, tg=.42, sag=.22, lift=.34, out=.12, mat='ngoiong', under='ruido', nu=16, nv=5, ridge='voicu', rw=.17, rh=.20, lm=7, tip=.42)
    for w, y0, up, o_, n in ((3.12, T + .06, .42, .16, 26), (2.36, K + .38, .34, .12, 20)):      # the round ends of the tiles along both eaves
        for ry in (0, 90, 180, 270):
            with g.at(ry=ry):
                for i in range(n): k = -1 + 2 * (i + .5) / n; e_ = abs(k) ** 5; p = np.array([k * w + o_ * e_ * np.sign(k), y0 + up * e_ - .035, w + o_ * e_]); g.cyl(p - [0, -.03, .10], p + [0, 0, .022], .056, 'voicu', n=7, lm=0)
    Y = K + 1.62 + .16; g.nguyet(0, Y, 0, .30, 'voicu'); [g.cuon((s * 1.15, Y - .05, 0), (s * .8, 0), .5, 'voicu', 1.1, 12, 1, .2) for s in (-1, 1)]
def nhabia(g, L=16.5, W=5.0, roofmat='ngoibia'):
    """a stele house: a long open roof on two rows of posts; the steles stand in it (bia), their faces to the well"""
    y = .36; nen(g, L / 2, W / 2, y, 'san', 'dabac', .30, 8); b = W / 2; ye, yr = 2.62, 4.35; B = b + .62; H = yr - ye; f = lambda z: ye + H * (1 - ((1.2) * abs(z) / B - .2 * (abs(z) / B) ** 2)) - .16
    n = 8; xs = np.linspace(-L / 2 + .35, L / 2 - .35, n); khung(g, xs, (-b + .32, b - .32), y, 0, f, 'gocu', .15, .08, ridge=L / 2 - 1.3); g.roof(L / 2 + .62, B, ye, yr, r=L / 2 - 1.35, tg=.42, sag=.2, lift=.42, out=.16, mat=roofmat, nu=26, nv=5, ridge='voi', rw=.20, rh=.24, tip=.42)
    for s in (-1, 1): g.box(s * (L / 2 - 1.35) - .14, yr + .1, -.16, s * (L / 2 - 1.35) + .14, yr + .52, .16, 'voi', r=.03, lm=0)
def rua(g, x, z, y, ry, h=1.55, w=.98, t=.20, s=1., k=0):
    """a stele on its tortoise, which looks towards +z"""
    with g.at(x, y, z, ry=ry):
        g.box(-.62 * s, 0, -.80, .62 * s, .06, .62, 'da', skip='y', lm=0)
        P = [[(math.sin(a) * .60 * s * r, .06 + .40 * (1 - r ** 2.6), -.10 + math.cos(a) * .74 * r) for a in np.linspace(0, 2 * math.pi, 13)] for r in (1, .93, .72, .30)]; g.net(P, 'dabia', 0)
        g.box(-.10, .10, .52, .10, .34, .86, 'dabia', lm=0, skip='zZ'); g.ball(0, .30, .92, .155, 'dabia', 8, 5, .82)
        for sx in (-1, 1): g.box(sx * .46 * s - .09, .05, .30, sx * .46 * s + .09, .17, .52, 'dabia', skip='y', lm=0); g.box(sx * .46 * s - .09, .05, -.60, sx * .46 * s + .09, .17, -.42, 'dabia', skip='y', lm=0)
        y0 = .36; W = w / 2; o = [(-W, 0), (W, 0), (W * .97, h - .20)] + [(W * .97 * math.cos(a), h - .20 + .20 * math.sin(a) ** .8) for a in np.linspace(.2, math.pi - .2, 7)] + [(-W * .97, h - .20)]
        for q, bk in ((t / 2, False), (-t / 2, True)):
            import mapbox_earcut as E
            p = np.array(o); T = E.triangulate_float64(p, np.array([len(p)], np.uint32)).reshape(-1, 3).astype(int); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; sg = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[sg < 0] = T[sg < 0][:, ::-1]; T = T[:, ::-1] if bk else T
            U = np.stack([p[:, 0] / w * (-1 if bk else 1) + .5, p[:, 1] / h], 1); g.add(np.c_[p[:, 0], p[:, 1] + y0, np.full(len(p), q - .10)], np.tile([0, 0, -1. if bk else 1.], (len(p), 1)), U, T, 'bia', p * ([-1, 1] if bk else [1, 1]), 14)
        n = len(o); p = np.array(o + [o[0]]); d = np.gradient(p, axis=0); no = nrm(np.stack([d[:, 1], -d[:, 0], np.zeros(n + 1)], 1)); A = np.c_[p[:, 0], p[:, 1] + y0, np.full(n + 1, t / 2 - .10)]; B = np.c_[p[:, 0], p[:, 1] + y0, np.full(n + 1, -t / 2 - .10)]; T = []
        for i in range(1, n): T += [[i, n + 1 + i + 1, i + 1], [i, n + 1 + i, n + 1 + i + 1]]
        g.add(np.concatenate([A, B]), np.concatenate([no, no]), np.concatenate([p, p + [.2, 0]]), T if True else 0, 'dabia', lm=0)
def dinhbia(g):
    """the small open house in the middle of each side: white piers, the oldest steles in it"""
    y = .52; a, b = 3.2, 3.25; nen(g, a, b, y, 'san', 'dabac', .32, 8); ye, yr = 3.05, 5.1; t = 1.15
    for sx in (-1, 1):
        for sz in (-1, 1): g.box(sx * (a - .25) - (t if sx > 0 else 0), y, sz * (b - .30) - .19, sx * (a - .25) + (0 if sx > 0 else t), ye + .25, sz * (b - .30) + .19, 'voitrang', skip='y', lm=8); g.quad((sx * (a - .25) - sx * (t - .16) - .13, y + .5, sz * (b - .30) + sz * .20), (sx * (a - .25) - sx * (t - .16) + .13, y + .5, sz * (b - .30) + sz * .20), (sx * (a - .25) - sx * (t - .16) + .13, ye - .1, sz * (b - .30) + sz * .20), (sx * (a - .25) - sx * (t - .16) - .13, ye - .1, sz * (b - .30) + sz * .20), 'doi1', [[0, .4], [1, .4], [1, 1], [0, 1]], lm=0, two=True)
        g.box(sx * (a - .25) - .19, y, -b + .3, sx * (a - .25) + .19, ye + .25, -b + 1.35, 'voitrang', skip='y', lm=8); g.box(sx * (a - .25) - .19, y, b - 1.35, sx * (a - .25) + .19, ye + .25, b - .3, 'voitrang', skip='y', lm=8)
    f = lambda z: ye + .35 + (yr - ye) * .5 * (1 - abs(z) / b); [g.cot(x, z, y, 4.1, .15, 'gocu', .08) for x in (-1.2, 1.2) for z in (-1.2, 1.2)]
    for z in (-1.2, 1.2): g.xa((-2.9, z), (2.9, z), 3.55, .14, .24, 'gocu')
    for x in (-1.2, 1.2): g.xa((x, -2.9), (x, 2.9), 3.70, .14, .24, 'gocu')
    for z in (-b + .3, b - .3): g.xa((-a + .2, z), (a - .2, z), ye - .02, .20, .26, 'gocu')
    g.roof(a + .72, b + .72, ye + .12, yr, r=1.75, tg=.40, sag=.2, lift=.46, out=.16, mat='ngoibia', nu=18, nv=6, ridge='voi', rw=.20, rh=.26, tip=.48)
    for s in (-1, 1): g.steps(-1.15, 1.15, b, y, 3, .32) if s > 0 else None
    g.cuon((1.55, yr + .2, 0), (.8, 0), .45, 'voi', 1.1, 10, 1, .2); g.cuon((-1.55, yr + .2, 0), (-.8, 0), .45, 'voi', 1.1, 10, 1, .2)
# ── the great halls ──
def slope(he, hr, B, sag): return lambda z: he + (hr - he) * (1 - ((1 + sag) * abs(z) / B - sag * (abs(z) / B) ** 2)) - .16
def huongan(g, x, z, y, w=1.9, d=.75, h=1.12, ry=0, mat='vang'):
    """an altar table, gilt on red"""
    with g.at(x, y, z, ry=ry): g.box(-w / 2, h - .10, -d / 2, w / 2, h, d / 2, 'sonmoi', r=.012, lm=0); g.box(-w / 2 + .05, .16, -d / 2 + .05, w / 2 - .05, h - .10, d / 2 - .05, mat, skip='yY', lm=10); g.box(-w / 2, 0, -d / 2, w / 2, .16, d / 2, 'sonden', r=.015, skip='y', lm=0); return y + h
def dothe(g, x, z, y, w=1.7, hoa=True):
    """what stands on an altar: an incense bowl, candles, vases with flowers, a tray of fruit"""
    g.lathe if 0 else None
    with g.at(x, y, z):
        with g.at(0, 0, .05): g.lathe([(.09, 0), (.15, .05), (.17, .13), (.14, .17), (.12, .15)], 'dong', 12); [g.cyl((math.cos(k * 2.1) * .05, .14, math.sin(k * 2.1) * .05), (math.cos(k * 2.1) * .07, .42, math.sin(k * 2.1) * .07), .004, 'daydo', n=4) for k in range(5)]
        for s in (-1, 1):
            with g.at(s * w * .22, 0, .02): g.lathe([(.07, 0), (.03, .05), (.025, .18), (.06, .20), (.02, .22)], 'vangtron', 9); g.cyl((0, .22, 0), (0, .36, 0), .022, 'daydo', n=7); g.lathe([(.010, .37), (.016, .39), (.002, .43)], 'nen', 6)
            if hoa:
                with g.at(s * w * .38, 0, -.02): g.lathe([(.05, 0), (.085, .08), (.075, .18), (.04, .25), (.055, .30)], 'trangsu', 10); [g.ball(math.cos(k * 1.3) * .10 * (k % 3) / 2, .42 + .05 * (k % 4), math.sin(k * 1.3) * .10 * (k % 3) / 2, .06, 'mt#e8c23a' if s > 0 else 'mt#d8607a', 5, 3) for k in range(7)]; [g.cyl((0, .28, 0), (math.cos(k * 1.3) * .08, .42, math.sin(k * 1.3) * .08), .006, 'mt#4f7a3a', n=4) for k in range(5)]
        for k in range(5): g.ball((k % 3 - 1) * .07, .06 + .08 * (k // 3), .22 + .02 * (k % 2), .05, 'mt#d99a2e' if k % 2 else 'mt#7fa03a', 6, 4)
def tuongtho(g, x, z, y, s=1., mat='sonmoi', ry=0, base=True):
    """a seated statue in red and gold on its throne"""
    with g.at(x, y, z, ry=ry, s=s):
        if base: g.box(-.62, 0, -.55, .62, .85, .55, 'vang', r=.02, skip='y', lm=8); g.box(-.68, .85, -.60, .68, .93, .60, 'sonmoi', r=.015, lm=0)
        o = .93 if base else 0
        g.box(-.50, o, -.46, -.42, o + .95, .30, 'vangtron', r=.02, lm=0); g.box(.42, o, -.46, .50, o + .95, .30, 'vangtron', r=.02, lm=0); g.box(-.50, o, -.48, .50, o + 1.45, -.40, 'vang', r=.02, lm=6)
        g.lathe([(.40, o), (.43, o + .10), (.40, o + .42), (.34, o + .62), (.30, o + .95), (.20, o + 1.14), (.09, o + 1.20), (.085, o + 1.26)], mat, 14)
        with g.at(0, 0, .18): g.lathe([(.36, o), (.38, o + .30), (.30, o + .48), (.05, o + .52)], mat, 12)
        for sx in (-1, 1): g.tube([(sx * .27, o + 1.02, 0), (sx * .36, o + .78, .16), (sx * .14, o + .72, .38)], [.10, .11, .07], mat, 7)
        g.ball(0, o + 1.42, .02, .155, 'mt#d8b48c', 12, 9, 1.18); g.box(-.05, o + 1.02, .12, .05, o + 1.28, .20, 'den', r=.02, lm=0); g.lathe([(.165, o + 1.50), (.17, o + 1.58), (.11, o + 1.70), (.10, o + 1.76), (.02, o + 1.78)], 'vangtron', 12); [g.box(sx * .30 - .14, o + 1.60, -.02, sx * .30 + .14, o + 1.63, .03, 'vangtron', lm=0) for sx in (-1, 1)]
def hac(g, x, z, y, s=1., mat='dong', ry=0):
    """a crane standing on a tortoise"""
    with g.at(x, y, z, ry=ry, s=s):
        P = [[(math.sin(a) * .30 * r, .05 + .22 * (1 - r ** 2.4), math.cos(a) * .42 * r) for a in np.linspace(0, 2 * math.pi, 11)] for r in (1, .9, .6, .02)]; g.net(P, mat, 0); g.ball(0, .18, .50, .08, mat, 7, 5)
        for sx in (-1, 1): g.cyl((sx * .08, .22, .02), (sx * .07, 1.02, -.02), .028, mat, n=6)
        g.ball(0, 1.22, -.05, .21, mat, 9, 7, .95); g.tube([(0, 1.24, -.18), (0, 1.22, -.42), (0, 1.02, -.62)], [.15, .11, .02], mat, 7); g.tube([(0, 1.30, .10), (0, 1.52, .22), (0, 1.80, .18), (0, 2.08, .10), (0, 2.26, .17)], [.12, .075, .055, .05, .062], mat, 7); g.tube([(0, 2.27, .16), (0, 2.27, .30), (0, 2.25, .52)], [.065, .03, .01], mat, 6)
def longden(g, x, z, y, r=.24, on='longden', h=None):
    """a red silk lantern on its cord"""
    with g.at(x, y, z): g.lathe([(r * .38, -r * .78), (r * .80, -r * .55), (r, 0), (r * .80, r * .55), (r * .38, r * .78)], on, 12); g.box(-r * .40, r * .76, -r * .40, r * .40, r * .88, r * .40, 'vangtron', lm=0); g.box(-r * .40, -r * .88, -r * .40, r * .40, -r * .76, r * .40, 'vangtron', lm=0); g.cyl((0, r * .88, 0), (0, r * .88 + .35, 0), .006, 'daydo', n=4); g.cyl((0, -r * .88, 0), (0, -r * .88 - .32, 0), .02, 'daydo', r1=.012, n=5); g.lamp(on, 0, (0, 0, 0), r=r * .5)
def dentreo(g, x, z, y, s=.20):
    """a glass lantern in a wooden frame, burning"""
    with g.at(x, y, z): g.lathe([(s * .5, -s * 1.1), (s * .72, -s * .5), (s * .72, s * .5), (s * .5, s)], 'densang', 6); g.lathe([(s * .55, -s * 1.25), (s * .60, -s * 1.1)], 'vangtron', 6); g.lathe([(s * .60, s), (s * .85, s * 1.15), (s * .2, s * 1.5)], 'den', 6); g.cyl((0, s * 1.5, 0), (0, s * 1.5 + .8, 0), .006, 'den', n=4); g.lamp('den', 0, (0, 0, 0), r=s * .6)
def cuasong(g, x0, x1, z, y, h=2.45, n=None, mat='song', open_=(), sill=.16, ang=78):
    """a bay closed by leaves (turned bars above, boards below); open_: those that stand open"""
    n = n or max(2, int(round((x1 - x0) / .72))); w = (x1 - x0) / n; t = .75 if mat == 'song' else .75; hh = 2.4 if mat == 'song' else 2.7; g.box(x0, y, z - .07, x1, y + sill, z + .07, 'son' if mat == 'song' else 'go', r=.01, lm=0)
    for k in range(n):
        a = x0 + w * k; uv = [[k * t, 0], [k * t + t, 0], [k * t + t, hh], [k * t, hh]]
        if k in open_:
            s = 1 if k < n / 2 else -1; xh = a if s > 0 else a + w
            with g.at(xh, y + sill, z, ry=ang * s): g.quad((0, 0, 0) if s > 0 else (-w, 0, 0), (w, 0, 0) if s > 0 else (0, 0, 0), (w, h - sill, 0) if s > 0 else (0, h - sill, 0), (0, h - sill, 0) if s > 0 else (-w, h - sill, 0), mat, uv, lm=0, two=mat != 'song')
        else: g.quad((a, y + sill, z), (a + w, y + sill, z), (a + w, y + h, z), (a, y + h, z), mat, uv, lm=5, two=mat != 'song')
def daibai(g):
    """Đại Bái Đường: nine bays, open front and back"""
    y = .56; A, Bf = 14.5, 4.85; ye, yr, B = 3.18, 7.0, 5.95; f = slope(ye, yr, B, .16); xs = [-14.1, -11.1, -8.05, -5.0, -1.9, 1.9, 5.0, 8.05, 11.1, 14.1]; zs = [-4.35, -1.75, 1.75, 4.35]
    nen(g, A, Bf, y, 'san', 'dabac', .42, 7); khung(g, xs, zs, y, 0, f, 'son', .185, .12, skip={(0, j) for j in range(4)} | {(9, j) for j in range(4)}, ridge=12.3, chan=.42)
    g.roof(A + 1.35, B, ye, yr, r=12.4, tg=.36, sag=.16, lift=.62, out=.22, mat='ngoi', under='rui', nu=44, nv=7, ridge='voi', rw=.30, rh=.38, tip=.75, p=9)
    for s in (-1, 1):
        o = [(-Bf + .1, y - .02), (Bf - .1, y - .02), (Bf - .1, 3.25), (-Bf + .1, 3.25)]
        with g.at(s * (A - .20), 0, 0, ry=90 * s): g.thick(o, [], .17, -.17, 'voinha')
        for zz, q in ((4.35, 1), (-4.35, -1)): cuasong(g, *sorted((s * 14.2, s * 11.1)), zz, y, 2.5); cuasong(g, *sorted((s * 11.1, s * 8.05)), zz, y, 2.5) if q < 0 else None
    for i in range(9):                                             # the carved boards under the eaves
        for z in (4.35, -4.35): x0, x1 = xs[i] + .15, xs[i + 1] - .15; h = f(z) - .36; g.box(x0, h - .34, z - .03, x1, h - .02, z + .03, 'son', lm=0); g.quad((x0 + .1, h - .32, z + .035), (x1 - .1, h - .32, z + .035), (x1 - .1, h - .06, z + .035), (x0 + .1, h - .06, z + .035), 'vang', lm=5) if z > 0 else None
    for s in (-1, 1):                                              # broad low steps before the middle bays
        g.box(-9.6, y * .33, Bf, 9.6, y * .66, Bf + .38, 'dabac', r=.012, skip='yz', lm=7) if s > 0 else None
    g.box(-9.6, 0, Bf + .35, 9.6, y * .33, Bf + .76, 'dabac', r=.012, skip='yz', lm=7); [g.box(x - .17, 0, Bf, x + .17, .62, Bf + .95, 'dabac', r=.03, skip='yz', lm=0) for x in (-9.75, -5.0, 5.0, 9.75)]
    g.rong(-4.6, -.75, yr + .30, 0, 1.05, r=.17, n=40); g.rong(4.6, .75, yr + .30, 0, 1.05, r=.17, n=40); g.nguyet(0, yr + .32, 0, .46); [g.box(s * 12.4 - .20, yr + .2, -.22, s * 12.4 + .20, yr + .85, .22, 'voi', r=.04, lm=0) for s in (-1, 1)]; [g.cuon((s * 11.9, yr + .30, 0), (-s, 0), .55, 'voi', 1.1, 10, 1, .2) for s in (-1, 1)]
    # (what stands in it: noi.py)
def thuongdien(g):
    """Thượng Điện: nine bays, walls on three sides, a front of doors; Confucius, the four companions, the ten wise"""
    y = .62; A, Bf = 14.5, 6.8; ye, yr, B = 3.30, 8.1, 7.45; f = slope(ye, yr, B, .16); xs = [-14.1, -11.1, -8.05, -5.0, -1.9, 1.9, 5.0, 8.05, 11.1, 14.1]; zs = [-6.4, -4.3, -1.6, 1.6, 4.3, 6.4]
    nen(g, A, Bf, y, 'san', 'dabac', .42, 7); khung(g, xs, zs, y, 0, f, 'sonden', .19, .12, skip={(i, j) for i in (0, 9) for j in range(6)} | {(i, 0) for i in range(10)}, ridge=12.1, chan=.48)
    g.roof(A + 1.30, B, ye, yr, r=12.2, tg=.38, sag=.16, lift=.62, out=.22, mat='ngoi', under='rui', nu=44, nv=8, ridge='voi', rw=.30, rh=.38, tip=.75, p=9)
    for s in (-1, 1):
        with g.at(s * (A - .20), 0, 0, ry=90 * s): g.thick([(-Bf + .1, y - .02), (Bf - .1, y - .02), (Bf - .1, 3.4), (-Bf + .1, 3.4)], [], .19, -.19, 'voinha')
    g.box(-A + .2, y - .02, -Bf + .15, A - .2, 3.45, -Bf + .53, 'voinha', skip='y', lm=7)
    for i in range(9): m = 'song'; o = {4: (0, 1, 3, 4), 3: (1, 2), 5: (1, 2)}.get(i, ()); cuasong(g, xs[i] + .12, xs[i + 1] - .12, 4.3, y, 2.75, 5 if i == 4 else 4, 'song', o)
    for i in range(9): x0, x1 = xs[i] + .15, xs[i + 1] - .15; h = f(4.3) - .36; g.box(x0, y + 2.75, 4.27, x1, h, 4.33, 'sonphang', lm=5); g.quad((x0 + .1, h - .9, 4.34), (x1 - .1, h - .9, 4.34), (x1 - .1, h - .55, 4.34), (x0 + .1, h - .55, 4.34), 'vang', lm=5) if 2 < i < 6 else None
    # (the strip between the two halls lies as high as their floors)
    # (what stands in it: noi.py)
def vu(g, L=24.3, D=7.2, y=.40, wood='son', roofmat='ngoi', gw='voitrang', bays=9, ye=2.85, yr=5.0, front='open', wt='voinha', closed=2, foot='da', win=False, over=.95, stuff=True):
    """a side hall, its open front towards +z, a wall behind and at both ends"""
    b = D / 2; a = L / 2; nen(g, a, b, y, 'san' if wood == 'son' else 'gach', 'dabac', .34, 7); B = b + over; f = slope(ye, yr, B, .14); xs = list(np.linspace(-a + .30, a - .30, bays + 1)); zs = (-b + .35, -b * .30, b * .38, b - .32)
    khung(g, xs, zs, y, 0, f, wood, .15, .10, foot=foot, skip={(i, j) for i in (0, bays) for j in range(4)} | {(i, 0) for i in range(bays + 1)})
    for s in (-1, 1): hoi(g, s * (a - .16), b, y - .02, y, f, gw, .32, s, win=rect(-.45, 1.45, .45, 2.65) if win else None); 
    if win:
        for s in (-1, 1):
            with g.at(s * (a - .16), 0, 0, ry=90 * s): g.quad((-.45, 1.45, .10), (.45, 1.45, .10), (.45, 2.65, .10), (-.45, 2.65, .10), 'votrien', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); [g.box(*q, 'datrang', lm=0) for q in ((-.55, 1.35, .14, .55, 1.45, .22), (-.55, 2.65, .14, .55, 2.75, .22), (-.55, 1.45, .14, -.45, 2.65, .22), (.45, 1.45, .14, .55, 2.65, .22))]
    g.box(-a + .3, y - .02, -b + .02, a - .3, ye + .25, -b + .34, wt, skip='yY', lm=6); g.roof(a + .28, B, ye, yr, sag=.14, lift=0, mat=roofmat, nu=22, nv=6, ridge='voi', rw=.26, rh=.32)
    for s in (-1, 1): g.box(s * (a + .28) - .20, yr - .1, -.24, s * (a + .28) + .20, yr + .72, .24, 'voi', r=.03, lm=0); g.box(s * (a + .06) - .20, y, b - .12, s * (a + .06) + .20, ye + .45, b + .30, gw, r=.015, skip='y', lm=0); g.box(s * (a + .06) - .26, ye + .45, b - .16, s * (a + .06) + .26, ye + .75, b + .55, 'voi', r=.04, lm=0)
    m = 'song' if wood == 'son' else 'buc'; zc = b * .38
    for i in range(bays):
        e = i < closed or i >= bays - closed
        if front == 'closed' or e: cuasong(g, xs[i] + .12, xs[i + 1] - .12, zc, y, 2.35, 4, m, (1, 2) if front == 'closed' and i in (bays // 2, 1, bays - 2) else ()); x0, x1 = xs[i] + .12, xs[i + 1] - .12; g.box(x0, y + 2.35, zc - .03, x1, f(zc) - .3, zc + .03, wood if wood != 'son' else 'sonphang', lm=5)
    g.box(-a, 0, b, a, y * .5, b + .36, 'dabac', r=.012, skip='yz', lm=7)
    if stuff:                                                      # what was laid out in them: cases, shelves, pictures on the wall
        for i in range(closed, bays - closed):
            x = (xs[i] + xs[i + 1]) / 2; w = (xs[i + 1] - xs[i]) * .40; g.box(x - w, y, -b + .55, x + w, y + .92, -b + 1.15, 'go' if wood != 'son' else 'sonden', r=.015, skip='y', lm=0); g.quad((x - w * .9, 1.55, -b + .36), (x + w * .9, 1.55, -b + .36), (x + w * .9, 2.55, -b + .36), (x - w * .9, 2.55, -b + .36), 'nhungdo' if i % 2 else 'bienkem', lm=5); [g.box(x + d - .12, y + .92, -b + .7, x + d + .12, y + .92 + .16 + .12 * ((i * 3 + k) % 3), -b + .95, ('mt#c9b27a', 'mt#8a3a2a', 'mt#5f7f8a', 'mt#d8d2c2')[(i + k) % 4], lm=0) for k, d in enumerate(np.linspace(-w * .7, w * .7, 5))]
# ── the academy, built again in 1999–2000 (Khu Thái Học): bare dark ironwood, long pale-jointed bricks, stone kerbs ──
def daudao(g, a, b, y, out, s=.8):
    """the great curled corners of the new roofs"""
    for sx in (-1, 1):
        for sz in (-1, 1): g.cuon((sx * (a + out), y, sz * (b + out)), (sx * .7, sz * .7), s, 'voi', 1.0, 12, 1, .17); g.cuon((sx * (a - .9), y - .05, sz * (b - .9)), (sx * .7, sz * .7), s * .7, 'voi', 1.1, 10, 1, .2)
def tiende(g):
    """Tiền đường: nine bays under one great roof; exhibitions in it"""
    y = .72; A, Bf = 15.4, 5.75; ye, yr, B = 3.45, 8.55, 7.15; f = slope(ye, yr, B, .16); xs = [-15.0, -11.9, -8.6, -5.3, -2.0, 2.0, 5.3, 8.6, 11.9, 15.0]; zs = [-5.3, -2.3, 2.3, 4.0, 5.35]
    nen(g, A, Bf, y, 'gach', 'datrang', .40, 7); khung(g, xs, zs, y, 0, f, 'go', .20, .12, skip={(i, j) for i in (0, 9) for j in range(5)} | {(i, 0) for i in range(10) if i not in (4, 5)}, ridge=13.0)
    g.roof(A + 1.35, B, ye, yr, r=13.1, tg=.36, sag=.16, lift=.85, out=.30, mat='ngoimoi', under='rui', nu=44, nv=8, ridge='voi', rw=.32, rh=.42, tip=0, p=8); daudao(g, A + 1.35, B, ye + .85, .30, .95)
    for s in (-1, 1): g.box(s * (A - .55), y - .02, -Bf + .15, s * (A - .15), 3.55, Bf - 1.0, 'moi', skip='y', lm=7) if s > 0 else g.box(-A + .15, y - .02, -Bf + .15, -A + .55, 3.55, Bf - 1.0, 'moi', skip='y', lm=7); g.box(*( (s * 13.2 if s > 0 else -15.2), y - .02, Bf - 1.30, (15.2 if s > 0 else -13.2), 3.6, Bf - .92), 'moi', skip='y', lm=7); g.cot(s * 14.95, Bf - .45, y, 3.5, .20, 'go', .12)
    for x0, x1 in ((-15.2, -4.6), (4.6, 15.2)): g.box(x0, y - .02, -Bf + .15, x1, 3.6, -Bf + .5, 'moi', skip='y', lm=6)
    for i in range(1, 8): o = {4: (1, 2, 3, 4), 2: (1, 2), 6: (1, 2)}.get(i, ()); cuasong(g, xs[i] + .14, xs[i + 1] - .14, 4.0, y, 2.7, 6 if i == 4 else 4, 'buc', o, .22, 84); x0, x1 = xs[i] + .14, xs[i + 1] - .14; g.box(x0, y + 2.7, 3.97, x1, f(4.0) - .34, 4.03, 'go', lm=5)
    for s in (-1, 1): g.box(s * 12.55 - .55, y, 3.96, s * 12.55 + .55, 3.55, 4.04, 'go', lm=5)
    # three flights of white stone
    for x, w in ((0, 5.6), (-11.0, 1.5), (11.0, 1.5)):
        with g.at(x, 0, 0): g.steps(-w / 2, w / 2, Bf, y, 5, .32, 'datrang')
    for s in (-1, 1): g.box(s * 13.1 - .2, yr + .25, -.24, s * 13.1 + .2, yr + .85, .24, 'voi', r=.04, lm=0); g.cuon((s * 12.4, yr + .34, 0), (-s, 0), .7, 'voi', 1.1, 11, 1, .2)
    # (what stands in it: noi.py)
def noi(g, L=4.9, w=3.9):
    """the way between the front hall and the rear one"""
    y = .72; f = lambda z: 3.0; g.box(-w, -.1, -L / 2, w, y, L / 2, 'datrang', skip='yY', lm=5); g.panel((-w, y, L / 2), (1, 0, 0), (0, 0, -1), 2 * w, L, 'gach', lm=7); [g.cot(sx * x, z, y, h, .17, 'go', .10) for sx in (-1, 1) for x, h in ((3.4, 3.3), (1.7, 4.5)) for z in (-1.7, 1.7)]
    with g.at(ry=90): g.roof(L / 2 + .6, w + .75, 3.15, 5.7, sag=.12, lift=0, mat='ngoimoi', nu=6, nv=5, ridge='voi', rw=.24, rh=.28, barge=False)
    for sx in (-1, 1): g.box(sx * 3.4 - .05, y, -L / 2, sx * 3.4 + .05, y + .9, L / 2, 'go', lm=5)
def haude(g):
    """Hậu đường: below, Chu Văn An and the academy's story; above, the kings who founded and upheld it. A stair at either end"""
    y = .72; A, Bf = 16.6, 6.9; ye, B = 3.55, 8.0; xs = [-16.2, -12.6, -9.0, -5.4, -2.0, 2.0, 5.4, 9.0, 12.6, 16.2]; zs = [-6.5, -4.0, 0.0, 4.0, 6.5]; W = 'go'; F = 4.35                 # F: the upper floor
    nen(g, A, Bf, y, 'gach', 'datrang', .40, 7)
    for i, x in enumerate(xs):
        for j, z in enumerate(zs):
            if i in (0, 9) or j in (0, 4) or (j == 2 and 3 < i < 6): continue
            g.cot(x, z, y, (8.4 if j in (1, 3) and 1 < i < 8 else F), .21, W, .12)
    for z in (-4.0, 0, 4.0): e = 12.6 if z else 10.6; g.xa((-e, z), (e, z), F - .42, .20, .32, W)                  # (cut away over the two stairs)
    for x in xs[1:9]: g.xa((x, -6.4), (x, 6.4), F - .46, .18, .30, W)
    for x in np.linspace(-15.6, 15.6, 27): [g.box(x - .05, F - .16, z0, x + .05, F - .03, z1, W, lm=0) for z0, z1 in (((-6.6, -2.9), (3.5, 6.6)) if 10.5 < abs(x) < 12.5 else ((-6.6, 6.6),))]
    # the walls below: brick at the ends and behind, doors before
    for s in (-1, 1): g.box(*((A - .55, y - .02, -Bf + .15, A - .15, F, Bf - .15) if s > 0 else (-A + .15, y - .02, -Bf + .15, -A + .55, F, Bf - .15)), 'moi', skip='y', lm=6)
    g.box(-A + .15, y - .02, -Bf + .15, A - .15, F, -Bf + .5, 'moi', skip='y', lm=6)
    for x0, x1 in ((-16.4, -4.2), (4.2, 16.4)): g.box(x0, y - .02, Bf - .5, x1, F, Bf - .15, 'moi', skip='y', lm=6)
    # the lower roof runs round like a skirt
    H1 = 6.05; a0, b0 = 13.6, 5.0; a1, b1 = A + 1.4, B
    g.skirt(a0, b0, a1, b1, H1, ye, .9, 'ngoimoi', 44); daudao(g, a1, b1, ye + .9, .28, 1.0)
    # the upper floor, the gallery round its room
    hole = [(-14.9 - 1.0, 9.0 + 13.9 - 0, 0, 0)]
    g.box(-A + .5, F - .03, -Bf + .4, A - .5, F + .05, Bf - .4, W, skip='yY', lm=0); st = [(-12.36, -2.9, -10.64, 3.5), (10.64, -2.9, 12.36, 3.5)]
    g.panel((-A + .5, F + .05, Bf - .4), (1, 0, 0), (0, 0, -1), 2 * A - 1, 2 * Bf - .8, 'go', [(a + A - .5, Bf - .4 - d, c + A - .5, Bf - .4 - b) for a, b, c, d in st], 6, turn=0); g.panel((-A + .5, F - .03, -Bf + .4), (1, 0, 0), (0, 0, 1), 2 * A - 1, 2 * Bf - .8, 'go', [(a + A - .5, b + Bf - .4, c + A - .5, d + Bf - .4) for a, b, c, d in st], 5)
    n = 17; h = (F + .05 - y) / n; X, Z = 11.5, 3.35
    for s in (-1, 1):
        for k in range(n - 1): z = Z - .385 * k; g.box(s * X - .78, y + h * (k + 1) - .05, z - .40, s * X + .78, y + h * (k + 1), z, W, lm=5)
        for q in (-.82, .82): g.beam([(s * X + q, y + .05, Z + .2), (s * X + q, F + .0, Z - 6.2)], .08, .30, W); g.beam([(s * X + q, y + 1.0, Z), (s * X + q, F + .95, Z - 6.16)], .07, .08, W); [g.cyl((s * X + q, y + h * (k + 1), Z - .385 * k - .2), (s * X + q, y + h * (k + 1) + .92, Z - .385 * k - .2), .022, W, n=5, caps=False) for k in range(0, n - 1, 2)]
        for q in (-.90, .90): x = s * X + q; g.box(x - .04, F + .9, -2.9, x + .04, F + .98, 3.5, W, lm=0); [g.cyl((x, F + .05, z), (x, F + .92, z), .02, W, n=5, caps=False) for z in np.linspace(-2.8, 3.4, 12)]
        g.box(s * X - .94, F + .9, 3.46, s * X + .94, F + .98, 3.54, W, lm=0); [g.cyl((s * X + q, F + .05, 3.5), (s * X + q, F + .92, 3.5), .02, W, n=5, caps=False) for q in (-.6, -.2, .2, .6)]
    T = 8.15; a2, b2 = 12.75, 4.15
    for s in (1, -1):
        with g.at(ry=0 if s > 0 else 180):
            for i in range(7): x0 = -a2 + 2 * a2 * i / 7; x1 = x0 + 2 * a2 / 7; m = i in (2, 3, 4) and s > 0; cuasong(g, x0 + .12, x1 - .12, b2, F + .05, 2.6, 5, 'buc', (1, 2, 3) if m else (), .16, 84); g.box(x0 + .1, F + 2.62, b2 - .04, x1 - .1, T, b2 + .04, W, lm=5); g.cot(x0, b2, F + .05, T + .1, .17, W, 0)
            g.cot(a2, b2, F + .05, T + .1, .17, W, 0)
        with g.at(ry=90 * s): g.box(-b2, F + .05, a2 - .06, b2, T, a2 + .06, W, lm=6)
    g.roof(a2 + 1.75, b2 + 1.75, T, 11.9, r=11.2, tg=.38, sag=.18, lift=.85, out=.28, mat='ngoimoi', under='rui', nu=40, nv=7, ridge='voi', rw=.32, rh=.40, tip=0, p=8); daudao(g, a2 + 1.75, b2 + 1.75, T + .85, .28, .95); [(g.box(s * 11.2 - .2, 12.1, -.24, s * 11.2 + .2, 12.75, .24, 'voi', r=.04, lm=0), g.cuon((s * 10.5, 12.2, 0), (-s, 0), .7, 'voi', 1.1, 11, 1, .2)) for s in (-1, 1)]
    # a low lime rail on the skirt roof (it shows from the court behind)
    for s in (1, -1): g.box(-13.4, 5.95, s * 4.98 - .06, 13.4, 6.05 + .55, s * 4.98 + .06, 'voi', skip='y', lm=5)
    # (what stands in it: noi.py)
def lau(g, what='chuong'):
    """the bell's and the drum's pavilions: four wooden posts, a room of louvres under two roofs"""
    y = .60; nen(g, 3.55, 3.55, y, 'gach', 'datrang', .45, 7); W = 'gocu'; P = 2.05
    for ry in (0, 180): 
        with g.at(ry=ry): g.steps(-1.2, 1.2, 3.55, y, 4, .32, 'datrang')
    for sx in (-1, 1):
        for sz in (-1, 1): g.cot(sx * P, sz * P, y, 5.0, .26, W, .16, foot='datrang'); [g.xa((sx * P, sz * P), (sx * P, sz * (P + .75)), h, .14, .2, W) for h in (3.15,)]; g.xa((sx * P, sz * P), (sx * (P + .75), sz * P), 3.15, .14, .2, W)
    for z in (-P, P): g.xa((-P, z), (P, z), 3.05, .22, .34, W); g.xa((-P, z), (P, z), 3.95, .16, .22, W)
    for x in (-P, P): g.xa((x, -P), (x, P), 3.10, .22, .34, W); g.xa((x, -P), (x, P), 4.00, .16, .22, W)
    g.box(-P, 3.35, -P, P, 3.45, P, W, lm=5)
    for ry in (0, 90, 180, 270):
        with g.at(ry=ry): [g.box(x - .03, 3.45, P - .04, x + .03, 3.98, P + .04, W, skip='yY', lm=0) for x in np.linspace(-1.75, 1.75, 17)]
    g.skirt(1.85, 1.85, 3.45, 3.45, 5.35, 4.15, .72, 'ngoimoi', 22, .24, rw=.20, rh=.22, p=5); [g.cuon((sx * 3.69, 4.87, sz * 3.69), (sx * .7, sz * .7), .62, 'voi', 1.0, 11, 1, .19) for sx in (-1, 1) for sz in (-1, 1)]
    g.box(-1.9, 5.25, -1.9, 1.9, 5.85, 1.9, W, skip='yY', lm=5); g.roof(2.65, 2.65, 5.80, 7.55, r=1.45, tg=.42, sag=.2, lift=.55, out=.20, mat='ngoimoi', nu=18, nv=5, ridge='voi', rw=.22, rh=.26, lm=6, tip=0); [g.cuon((sx * 2.85, 6.35, sz * 2.85), (sx * .7, sz * .7), .55, 'voi', 1.0, 10, 1, .19) for sx in (-1, 1) for sz in (-1, 1)]; [g.cuon((s * 1.3, 7.75, 0), (s * .8, 0), .45, 'voi', 1.1, 9, 1, .2) for s in (-1, 1)]
    if what == 'chuong':
        with g.at(0, y + .55, 0): g.lathe([(.60, 0), (.58, .10), (.52, .20), (.50, .75), (.47, 1.30), (.38, 1.58), (.18, 1.70), (.02, 1.72)], 'dong', 20); g.lathe([(.535, .22), (.555, .27), (.535, .32)], 'dong', 20); g.lathe([(.505, .78), (.525, .83), (.505, .88)], 'dong', 20); g.tube([(-.12, 1.70, 0), (-.10, 1.95, 0), (.10, 1.95, 0), (.12, 1.70, 0)], .05, 'dong', 7); g.cyl((0, 1.95, 0), (0, 2.85, 0), .035, 'den', n=6)
        g.cyl((-1.15, y + 1.0, -.2), (.35 - .9, y + 1.0, -.05), .07, 'gocu', n=8)
    else:
        with g.at(0, y + 1.75, 0, rx=90): g.lathe([(.62, -.62), (.74, -.30), (.77, 0), (.74, .30), (.62, .62)], 'sonmoi', 22); [(g.disc(.625, e * .62, 'mt#c7a36a', 26, up=e > 0), g.disc(.60, e * .6215, 'mt#a47c46', 26, up=e > 0, r0=.585), g.disc(.115, e * .6225, 'mt#4a2f1a', 20, up=e > 0, r0=.098), g.disc(.075, e * .6225, 'mt#4a2f1a', 16, up=e > 0, r0=.062), g.disc(.030, e * .6225, 'mt#4a2f1a', 12, up=e > 0), [g.disc(.012, e * .6225, 'mt#4a2f1a', 6, up=e > 0) if 0 else None]) for e in (-1, 1)]; [g.ball(.655 * math.cos(a), e * .56, .655 * math.sin(a), .022, 'vangtron', 5, 3) for a in np.linspace(0, 2 * math.pi, 29)[:-1] for e in (-1, 1)]; [g.lathe([(.635, s * .58 - .03), (.65, s * .58), (.635, s * .58 + .03)], 'vangtron', 22) for s in (-1, 1)]
        for s in (-1, 1): g.box(s * .85 - .06, y, -.5, s * .85 + .06, y + 1.85, -.38, 'sonmoi', r=.01, lm=0); g.box(s * .85 - .06, y, .38, s * .85 + .06, y + 1.85, .5, 'sonmoi', r=.01, lm=0); g.box(s * .85 - .06, y + .9, -.5, s * .85 + .06, y + 1.02, .5, 'sonmoi', r=.01, lm=0)
        for z in (-.44, .44): g.box(-.9, y + .28, z - .05, .9, y + .40, z + .05, 'sonmoi', r=.01, lm=0)
def nho(g, L, D, ye=2.6, yr=4.3, mat='voitrang', roofmat='ngoi', door=1, y=.18, over=.55, windows=2):
    """a small plain house of the grounds (café, stores, the keepers' rooms), its door to +z"""
    a, b = L / 2, D / 2; f = slope(ye, yr, b + over, .1); g.box(-a - .1, 0, -b - .1, a + .1, y, b + .1, 'dabac', skip='y', lm=5); H = [(a - .5 + .0, y, a + .5, 2.15)]
    ww = [(a + q - .45, 1.0, a + q + .45, 2.1) for q in (np.linspace(-a + 1.2, a - 1.2, windows) if windows else [])]; ww = [w for w in ww if abs((w[0] + w[2]) / 2 - a) > 1.1]
    g.panel((-a, y, b), (1, 0, 0), (0, 1, 0), L, ye - y, mat, [(h[0], h[1] - y, h[2], h[3] - y) for h in H + ww], 7); g.panel((a, y, -b), (-1, 0, 0), (0, 1, 0), L, ye - y, mat, lm=6)
    for h in H + ww: m = 'go'; g.quad((h[0] - a, h[1], b - .12), (h[2] - a, h[1], b - .12), (h[2] - a, h[3], b - .12), (h[0] - a, h[3], b - .12), m, lm=6); g.reveal(rect(h[0] - a, h[1], h[2] - a, h[3]), b, b - .12, mat, lm=0, foot=True)
    for s in (-1, 1): hoi(g, s * a, b, y, y, f, mat, .02, s, lm=6)
    g.roof(a + .30, b + over, ye, yr, sag=.1, lift=0, mat=roofmat, under='rui', nu=12, nv=4, ridge='voi', rw=.22, rh=.24)
