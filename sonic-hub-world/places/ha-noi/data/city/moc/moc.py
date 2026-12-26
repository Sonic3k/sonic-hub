"""The landmarks along Phan Đình Phùng, Quán Thánh and Hoàng Diệu, each in axes of its own: x to the right as one faces it from the street, z out to the street, y up from the pavement; PLACE says where those axes lie in the region.
Outlines: OpenStreetMap (the ways are named in each); heights and faces: the all-round pictures of 2014 and 2017; which year had what: the pictures from the air of 2000 to 2017 (README.md)"""
import sys, math, numpy as np; sys.path.insert(0, '/home/claude/sch/make')
from sk import *; import smats; M = smats.M; P = smats.P
M.update(oldbrick=P('oldbrick', '#b5a59b', 1.62, .95, nmap='concrete_n', nk=.8), rubble=P('rubble', '#e8e2d6', 1.7, .95, nmap='concrete_n', nk=.9), ashlar=P('ashlar', '#ece8de', 1.7, .9, nmap='concrete_n', nk=.4), openwork=dict(map='openwork', color='#ffffff', tile=[1, 1], clamp=True, rough=.9, alpha='cut', two=True),
 rose=dict(map='rose', color='#ffffff', tile=[1, 1], clamp=True, rough=.3), tablet=dict(map='tablet', color='#ffffff', tile=[1, 1], clamp=True, rough=.85), cy=P('limefresh', '#f0d694', 3, nmap='lime_n', nk=.35), cy2=P('limefresh', '#e2b75c', 3, nmap='lime_n', nk=.35), grass=dict(map='leaves', color='#5f7f3f', tile=[1.6, 1.6], rough=.95) if False else P('oldcement', '#5d7a3c', 1.2, .98), bronze=dict(color='#8a6a34', rough=.4, metal=.5), pink=P('ashlar', '#d9a493', 1.7, .5), gran=P('ashlar', '#f1ece2', 1.7, .6), glassb=dict(color='#3b4d58', rough=.08, shine=1), cone=dict(map='tin', nmap='tin_n', color='#ffffff', tile=[1.5, 1.5], rough=.6, nk=.5))
M.update(soot=P('soot', '#ffffff', 7., .95, nmap='concrete_n', nk=.6), wash=P('wash', '#ffffff', 6., .95, nmap='concrete_n', nk=.45), bush=P('bush', '#ffffff', 1., .95), blooms=P('blooms', '#ffffff', 1.1, .95))
DARK = 'mt#171513'; WOOD = 'plank#5a3c30'
PLACE = {                                                            # x, z in the region, and how far the axes are turned (degrees, against the clock from above)
 'cua-bac': (1894.6, -1744.95, 196.4), 'nha-tho': (1811.4, -1799.0, 24.9), 'bot-nuoc': (2510.7, -1996.7, 0.), 'den-quan-thanh': (1313.65, -1743.6, -66.4), 'liet-si': (1908.0, -1182.0, 110.), 'quoc-hoi': (1745.6, -1230.9, 106.1), 'nha-tho-lon': (3240.9, -961.9, 148.)}

# ── what several of them have ──
def ring(k, X, Z, y0, y1, out, mat, lm=8):
    """a course round a house that is 2X by 2Z about the origin, standing out from its walls"""
    k.box(-X - out, y0, Z, X + out, y1, Z + out, mat, lm=lm); k.box(-X - out, y0, -Z - out, X + out, y1, -Z, mat, lm=lm); k.box(X, y0, -Z, X + out, y1, Z, mat, lm=lm, skip='zZ'); k.box(-X - out, y0, -Z, -X, y1, Z, mat, lm=lm, skip='zZ')
def swept(k, X0, Z0, y0, X1, Z1, y1, mat, lift=.55, n=9, m=6, lm=4, thick=.16):
    """a tiled roof on four sides, hollow in its fall, its corners turned up: from the eaves X0 by Z0 (halves) at y0 to X1 by Z1 at y1"""
    for side in range(4):
        A, B, C, D = (X0, Z0, X1, Z1) if side % 2 == 0 else (Z0, X0, Z1, X1); s = np.linspace(-1, 1, 2 * n + 1); s = np.sign(s) * np.abs(s) ** .8; t = np.linspace(0, 1, m + 1); G = np.zeros((m + 1, len(s), 3))
        for i, tt in enumerate(t): h = y0 + (y1 - y0) * (.62 * tt + .38 * tt ** 2.2) + lift * np.abs(s) ** 5 * (1 - tt) ** 2; o = 1 + .035 * np.abs(s) ** 5 * (1 - tt) ** 2; G[i] = np.stack([s * (A + (C - A) * tt) * o, h, (B + (D - B) * tt) * o], 1)
        with k.at(ry=90 * side):
            k.net(G, mat, lm); k.net(G[:2, ::-1] - [0, thick, 0], 'mt#4a3428', 0); e = G[0]; k.net(np.stack([e - [0, thick, 0], e]), 'mt#8a7768', 0)
    for sx in (-1, 1):
        for sz in (-1, 1):
            t = np.linspace(0, 1, m + 1); k.tube([(sx * (X0 + (X1 - X0) * q) * (1 + .035 * (1 - q) ** 2), y0 + (y1 - y0) * (.62 * q + .38 * q ** 2.2) + lift * (1 - q) ** 2 + .07, sz * (Z0 + (Z1 - Z0) * q) * (1 + .035 * (1 - q) ** 2)) for q in t], .11, 'mt#b9ab98', 5)
def gable(k, x0, x1, hw, y0, y1, mat='roofA', over=.45, lm=4, ends=False):
    """two slopes along x, their ridge over z 0"""
    d = (y1 - y0) / hw; a = hw + over; e = y0 - over * d
    for s in (1, -1):
        q = [(x0, e, s * a), (x1, e, s * a), (x1, y1, 0), (x0, y1, 0)]; k.quad(*(q if s > 0 else [q[1], q[0], q[3], q[2]]), mat, lm=lm); k.box(x0, e - .16, s * a - .06, x1, e, s * a + .06, 'cy2', lm=0)
    k.box(x0, y1 - .05, -.14, x1, y1 + .12, .14, 'mt#a5604c', lm=0)

# ── the north gate of the citadel, 1805 (way 185531691); its pavilion was not there on 30/3/2000 and is on 5/11/2002 ──
GW, GH, GD, GB = 7.6, 8.7, 20.6, .45
def cua_bac(k):
    th = math.degrees(math.atan(GB / GH)); L = GH / math.cos(math.radians(th)); dents = [[(x + r * math.cos(t) * (1 + .1 * math.sin(3 * t)), y + r * .9 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)[:-1]] for x, y, r in ((-4.7, 6.75, .52), (-3.75, 7.35, .42))]
    A = arch(-2.15, 2.15, 0, 2.85, 5.0, 14)
    with k.at(rx=-th):
        poly(k, [(-GW, 0), (GW, 0), (GW - GB, L), (-GW + GB, L)], [rect(-2.75, 0, 2.75, 6.1)] + dents, 'oldbrick', 0, lm=20); wall(k, rect(-2.75, 0, 2.75, 6.1), [A], 'grey', 1.35, None, 20, 'ashlar', 14)
        for x, y, r in ((-4.7, 6.75, .52), (-3.75, 7.35, .42)):
            with k.at(x, y, 0, rx=90): k.lathe([(.01, -.30), (r * .5, -.26), (r * .85, -.14), (r * 1.06, .01)][::-1], 'oldbrick#9a8a80', 14, 0)
        for i in range(13):                                                                 # the dressed stones of the jambs, long and short by turns
            y0 = i * .466; w = .62 if i % 2 else .86
            for s in (-1, 1): k.box(s * 2.17, y0 + .008, -.02, s * (2.17 + w), y0 + .458, .10, 'ashlar', skip='z', lm=10)
        prism(k, [(0, 6.04), (.12, 6.06), (.18, 6.16), (.30, 6.2), (.30, 6.32), (0, 6.36)], -3.05, 3.05, 'ashlar', 8); k.box(-1.22, 6.86, 0, 1.22, 7.92, .1, 'ashlar', skip='z', lm=12); pic(k, -1.05, 6.96, 1.05, 7.82, 'tablet', .104, 24); prism(k, [(0, 7.92), (.2, 7.94), (.22, 8.02), (0, 8.06)], -1.4, 1.4, 'ashlar', 0)
        k.box(-6.55, 4.0, 0, -5.55, 4.66, .05, 'white', skip='z', lm=12)                      # (the marble slab of 1882)
        poly(k, [(x, y) for x, y in arch(-2.15, 2.15, 0, 2.85, 5.0, 14)], [], WOOD, -1.3, lm=8); k.box(-.03, 0, -1.3, .03, 5.0, -1.24, DARK, lm=0); [k.box(-2.1, y, -1.3, 2.1, y + .16, -1.25, 'mt#33221b', lm=0) for y in (.5, 2.0, 3.4)]
        for s in (-1, 1): k.box(s * 2.75, 0, 0, s * 4.4, .55, .42, 'ashlar', skip='z', lm=8)     # the stone footing beside the way
    a, b, c, d = GW, GW - GB, GD, GD - GB
    k.quad((a, 0, 0), (a, 0, -c), (b, GH, -d), (b, GH, -GB), 'oldbrick', lm=12); k.quad((-a, 0, -c), (-a, 0, 0), (-b, GH, -GB), (-b, GH, -d), 'oldbrick', lm=12); k.quad((a, 0, -c), (-a, 0, -c), (-b, GH, -d), (b, GH, -d), 'oldbrick', lm=5)
    with k.at(0, 0, -GD / 2):
        X, Z = GW - GB, GD / 2 - GB; ring(k, X, Z, GH - .02, GH + .3, .24, 'grey', 10); ring(k, X, Z, GH + .3, GH + .44, .12, 'ashlar', 6); k.box(-X, GH - .1, -Z, X, GH + .42, Z, 'terracotta', lm=6, skip='yxXzZ')
        y = GH + .44; px = np.linspace(-X + .1, X - .1, 7); pz = np.linspace(-Z + .1, Z - .1, 9)
        def run(q, horizontal, at):
            for u in q: (k.box(u - .13, y, at - .13, u + .13, y + 1.08, at + .13, 'grey', lm=6), k.box(u - .18, y + 1.08, at - .18, u + .18, y + 1.17, at + .18, 'ashlar', lm=0)) if horizontal else (k.box(at - .13, y, u - .13, at + .13, y + 1.08, u + .13, 'grey', lm=6), k.box(at - .18, y + 1.08, u - .18, at + .18, y + 1.17, u + .18, 'ashlar', lm=0))
            for u, v in zip(q[:-1], q[1:]):
                if horizontal: k.quad((u + .13, y + .12, at), (v - .13, y + .12, at), (v - .13, y + .8, at), (u + .13, y + .8, at), 'openwork', [(0, 0), (1, 0), (1, 1), (0, 1)], 6); k.box(u + .13, y + .8, at - .07, v - .13, y + .94, at + .07, 'grey', lm=4, skip='xX'); k.box(u + .13, y, at - .09, v - .13, y + .12, at + .09, 'grey', lm=0, skip='xXy')
                else: k.quad((at, y + .12, u + .13), (at, y + .12, v - .13), (at, y + .8, v - .13), (at, y + .8, u + .13), 'openwork', [(0, 0), (1, 0), (1, 1), (0, 1)], 6); k.box(at - .07, y + .8, u + .13, at + .07, y + .94, v - .13, 'grey', lm=4, skip='zZ'); k.box(at - .09, y, u + .13, at + .09, y + .12, v - .13, 'grey', lm=0, skip='zZy')
        run(px, True, Z - .05); run(px, True, -Z + .05); run(pz[1:-1], False, X - .05); run(pz[1:-1], False, -X + .05)
def cua_bac_lau(k):
    y = GH + .42
    with k.at(0, 0, -8.5):
        k.box(-5.1, y, -5.1, 5.1, y + .22, 5.1, 'ashlar', lm=6, skip='y'); y += .22; H1 = y + 3.1
        for side in range(4):
            with k.at(ry=90 * side): wall(k, rect(-3.7, y, 3.7, H1 + 1.2), [rect(-1.0, y, 1.0, y + 2.45), rect(-3.0, y + .85, -1.75, y + 2.3), rect(1.75, y + .85, 3.0, y + 2.3)], 'cream', .2, None, 6) if False else None
            with k.at(ry=90 * side):
                with k.at(0, 0, 3.7): wall(k, rect(-3.7, y, 3.7, H1 + 1.2), [rect(-1.0, y, 1.0, y + 2.45), rect(-3.0, y + .85, -1.75, y + 2.3), rect(1.75, y + .85, 3.0, y + 2.3)], 'cream', .16, None, 6); pic(k, -1.0, y, 1.0, y + 2.45, 'plank#7a4a34', -.15, 4, uv=((0, 0), (.5, 0), (.5, .6), (0, .6))); [pic(k, a, y + .85, a + 1.25, y + 2.3, 'plank#7a4a34', -.15, 0, uv=((0, 0), (.3, 0), (.3, .4), (0, .4))) for a in (-3.0, 1.75)]
                for x in (-4.7, -1.75, 1.75): k.cyl((x, y, 4.7), (x, H1 + .1, 4.7), .15, 'mah#b0644a', n=8, lm=0); k.cyl((x, y - .02, 4.7), (x, y + .12, 4.7), .23, 'ashlar', n=8, lm=0)
                k.box(-4.8, H1 - .25, 4.62, 4.8, H1 + .02, 4.78, 'mah#a05a42', lm=0)
        swept(k, 6.2, 6.2, H1 - .15, 3.6, 3.6, H1 + 1.45, 'roofA'); y2 = H1 + 1.4
        for side in range(4):
            with k.at(ry=90 * side):
                with k.at(0, 0, 3.0): poly(k, rect(-3.0, y2, 3.0, y2 + 1.25), [], 'cream', 0, lm=4); [k.box(x, y2 + .3, 0, x + .9, y2 + .95, .03, 'plank#7a4a34', skip='z', lm=0) for x in (-2.4, -.45, 1.5)]
        swept(k, 4.4, 4.4, y2 + 1.1, 1.5, .1, y2 + 3.35, 'roofA', .5); k.box(-1.7, y2 + 3.25, -.13, 1.7, y2 + 3.62, .13, 'mt#b9ab98', lm=0); [k.lathe([(.16, y2 + 3.2), (.2, y2 + 3.7), (.05, y2 + 4.1)], 'mt#b9ab98', 6) if x is None else k.box(x - .16, y2 + 3.3, -.16, x + .16, y2 + 4.0, .16, 'mt#b9ab98', lm=0) for x in (-1.7, 1.7)]

# ── the church, 1931 (way 698018249; its bell tower 1286978679, the lantern over its crossing 698018248) ──
def church(k):
    W0, WE, TX0, TX1, S, N, C = -31.75, -5.9, -5.9, 8.4, 8.1, -8.8, 4.35; EA, TA, EC, RI = 9.35, 13.1, 17.2, 21.4        # west end, south and north walls, the clerestory's half width; eaves and top of the aisles, eaves and ridge of the nave
    def base(x0, x1): k.box(x0, 0, 0, x1, 1.0, .12, 'grey', skip='z', lm=8)
    def canopy(x0, x1, y=8.55, d=.95): prism(k, [(0, y), (d, y), (d, y + .1), (0, y + .55)], x0, x1, 'cy2'); k.quad((x0, y + .1, d + .05), (x1, y + .1, d + .05), (x1, y + .58, 0), (x0, y + .58, 0), 'roofA', lm=4)
    def aisle(x0, x1, z, n):
        """an aisle's wall with its windows by twos, a little eight-sided one over them, tiles over all"""
        with k.at(0, 0, z):
            w = (x1 - x0) / n; H = []
            for i in range(n): c = x0 + (i + .5) * w; H += [rect(c - 1.05, 3.6, c - .15, 5.6), rect(c + .15, 3.6, c + 1.05, 5.6), [(c + .42 * math.cos(t), 7.1 + .42 * math.sin(t)) for t in (np.arange(8) + .5) * math.pi / 4]]
            wall(k, rect(x0, 0, x1, EA), H, 'cy', .28, None, 9, lmr=0); base(x0, x1); prism(k, [(0, 2.9), (.1, 2.92), (.1, 3.08), (0, 3.12)], x0, x1, 'cy2'); canopy(x0, x1)
            for h in H: q = np.array(h); pic(k, *q.min(0), *q.max(0), 'glassb', -.26, 0)
            for i in range(n):
                c = x0 + (i + .5) * w
                for a in (-1.05, .15): [k.box(a + c + j * .225 - .012, 3.6, -.12, a + c + j * .225 + .012, 5.6, -.095, 'mt#4a4a44', lm=0, skip='yY') for j in (1, 2, 3)]
            for i in range(n + 1): x = x0 + i * w; k.box(max(x0, x - .3), 0, 0, min(x1, x + .3), EA - .5, .3, 'cy', skip='z', lm=6)
    def slope(x0, x1, z0, y0, z1, y1, ribs=0):
        k.quad(*([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)] if z0 > z1 else [(x1, y0, z0), (x0, y0, z0), (x0, y1, z1), (x1, y1, z1)]), 'roofA', lm=5)
        for x in np.linspace(x0, x1, ribs + 1)[1:-1] if ribs else (): prism(k, [(z0, y0), (z0, y0 + .5), (z1, y1 + .55), (z1, y1)], x - .22, x + .22, 'cy', 0)
    def arcade(x0, x1, y0, y1, n, z=0., mat='cy', lm=8):
        """a row of small round-headed openings under the eaves"""
        w = (x1 - x0) / n; H = [arch(x0 + i * w + w * .2, x0 + (i + 1) * w - w * .2, y0 + 1.5, y1 - 1.15, y1 - .85, 6) for i in range(n)]; wall(k, rect(x0, y0, x1, y1), H, mat, .3, None, lm, lmr=0); poly(k, rect(x0, y0 + 1.4, x1, y1 - .8), [], 'glassb', -.29, lm=0); prism(k, [(0, y1 - .6), (.12, y1 - .58), (.3, y1 - .2), (.42, y1 - .05), (0, y1)], x0, x1, 'cy2', 0); prism(k, [(0, y0 + 1.2), (.1, y0 + 1.22), (.1, y0 + 1.4), (0, y0 + 1.42)], x0, x1, 'cy2')
    # nave: aisles, clerestory, roof
    aisle(-17.3, WE, S, 3); aisle(W0, -28.5, S, 1)
    with k.at(0, 0, S): poly(k, rect(-28.5, 0, -17.3, EA), [], 'cy', 0, lm=5)
    slope(W0, WE, S + .55, EA - .1, C, TA, 7)
    with k.at(0, 0, C): arcade(W0, WE + 1.2, TA - .3, EC, 26)
    with k.at(0, 0, N, ry=180): poly(k, rect(-WE - 1, 0, -W0, EA), [], 'cy', 0, lm=3); 
    slope(W0, WE, N - .4, EA - .1, -C - .7, TA)
    with k.at(0, 0, -C - .7, ry=180): poly(k, rect(-WE - 1, TA - .3, -W0, EC), [], 'cy', 0, lm=3)
    with k.at(0, 0, -.35): gable(k, W0 + .1, WE + 4, C + .35, EC, RI)
    # the west front: a gable between two shoulders, a great round-headed recess with three lancets in it
    with k.at(W0, 0, 0, ry=-90):
        out = [(N, 0), (S, 0), (S, EA), (C + .4, TA + .8), (C + .4, EC + .3), (0, RI + .9), (-C - 1.1, EC + .3), (-C - 1.1, TA + .8), (N, EA)]; big = arch(-3.0, 3.0, 10.2, 14.2, 17.2, 14); door = arch(-1.5, 1.5, 0, 3.4, 4.9, 10); wall(k, out, [big, door], 'cy', .7, None, 8, lmr=5); band(k, arcpts(-3.35, 3.35, 14.2, 17.55, 16), .5, .14, 'cy2'); L = [arch(x - .55, x + .55, 10.9, h, h + .55, 6) for x, h in ((-1.7, 13.4), (0, 14.9), (1.7, 13.4))]; 
        with k.at(0, 0, -.7): wall(k, [(-3.0, 10.2), (3.0, 10.2)] + big[2:], L, 'cy', .2, None, 6, lmr=0); poly(k, rect(-2.6, 10.6, 2.6, 15.6), [], 'glassb', -.19, lm=0)
        poly(k, door, [], WOOD, -.68, lm=4); base(N, -2.2); base(2.2, S); prism(k, [(0, 5.6), (1.3, 5.6), (1.3, 5.75), (0, 6.5)], -2.4, 2.4, 'cy2'); k.quad((-2.5, 5.75, 1.4), (2.5, 5.75, 1.4), (2.5, 6.55, 0), (-2.5, 6.55, 0), 'roofA', lm=4); prism(k, [(0, 9.4), (.16, 9.44), (.2, 9.7), (0, 9.75)], N, S, 'cy2')
    # the south arm: its gable to the street with the rose window
    G0, G1, SZ = -2.75, 5.25, 13.85; gc = 1.25; GE, GR = 16.3, 20.9
    with k.at(0, 0, SZ):
        circ = [(gc + 2.75 * math.cos(t), 11.6 + 2.75 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 29)[:-1]]; slits = [rect(gc + s * x - .13, 9.6, gc + s * x + .13, h) for s in (-1, 1) for x, h in ((3.05, 11.2), (3.45, 12.1))]
        out = [(TX0, 0), (TX1, 0), (TX1, EA), (G1 + .15, 12.6), (G1 + .15, GE), (gc + .5, GR + .5), (gc - .5, GR + .5), (G0 - .15, GE), (G0 - .15, 12.6), (TX0, EA)]; wall(k, out, [circ] + slits, 'cy', .55, None, 11, lmr=6); [poly(k, h, [], DARK, -.3, lm=0) for h in slits]
        pic(k, gc - 2.4, 9.2, gc + 2.4, 14.0, 'rose', -.5, 12); poly(k, [(gc + 2.8 * math.cos(t), 11.6 + 2.8 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 29)[:-1]], [[(gc + 2.3 * math.cos(t), 11.6 + 2.3 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 29)[:-1]]], 'cy', -.48, lm=8)
        band(k, arcpts(gc - 3.1, gc + 3.1, 11.9, 15.0, 18), .34, .16, 'cy2'); band(k, [(G1 + .3, GE - .1), (gc, GR + .75)], .4, .22, 'cy2', side=0); band(k, [(gc, GR + .75), (G0 - .3, GE - .1)], .4, .22, 'cy2')
        for i in range(5):                                                                    # a stair of little arches up the gable
            for s in (-1, 1): x = gc + s * (.45 + i * .72); y = GR - 1.5 - i * .72; k.box(x - .2, y - .75, 0, x + .2, y, .07, 'cy2', skip='z', lm=0)
        base(TX0, TX1); canopy(TX0 - .1, TX1 + .1, 8.4, 1.1); band(k, [(gc + 1.15 * math.cos(t), 5.3 + 1.15 * math.sin(t)) for t in (np.arange(9) + .5) * math.pi / 4], .2, .1, 'cy2'); band(k, [(gc + .55 * math.cos(t), 5.3 + .55 * math.sin(t)) for t in (np.arange(9) + .5) * math.pi / 4], .1, .06, 'cy2'); [(k.box(gc + s * 4.6 - .75, 3.6, 0, gc + s * 4.6 + .75, 5.6, .06, 'cy2', skip='z', lm=0), pic(k, gc + s * 4.6 - .6, 3.72, gc + s * 4.6 + .6, 5.48, 'glassb', .065)) for s in (-1, 1)]
        for x in (TX0 + .35, G0, G1, TX1 - .35): k.box(x - .35, 0, 0, x + .35, 7.9, .32, 'cy', skip='z', lm=6)
    with k.at(gc, 0, 0, ry=-90): gable(k, 3.5, SZ - .3, G1 - gc, GE - .1, GR, over=.5)
    for s, x in ((-1, TX0), (1, TX1)):                                                        # the arm's sides: a lean-to each, little arches over it
        with k.at(x, 0, 0, ry=90 * s): 
            a, b = (-SZ, -4.4) if s > 0 else (4.4, SZ); poly(k, rect(a, 0, b, EA), [], 'cy', 0, lm=6)
        xi = G1 + .1 if s > 0 else G0 - .1; q = [(x + s * .4, EA - .2, SZ), (x + s * .4, EA - .2, 4.2), (xi, 12.6, 4.2), (xi, 12.6, SZ)]; k.quad(*(q if s > 0 else q[::-1][2:] + q[::-1][:2]) if s > 0 else (q[1], q[0], q[3], q[2]), 'roofA', lm=5)
        with k.at(xi, 0, 0, ry=90 * s): a, b = (-SZ + .5, -4.4) if s > 0 else (4.4, SZ - .5); arcade(a, b, 12.2, GE, 9, lm=5)
    # east of it: the choir and its apse; north: the sacristies (no picture of them: plain)
    k.extrude([(TX1, 7.45), (12.2, 7.45), (12.6, 4.2), (16.0, 2.2), (17.2, -2.0), (16.0, -5.4), (12.5, -7.4), (TX1, -8.0)], 0, 9.0, 'cy', 4, top=False); A = [(12.6, 4.6), (16.3, 2.5), (17.7, -2.0), (16.3, -5.8), (12.5, -7.9)]
    for p, q in zip(A[:-1], A[1:]): k.add([(p[0], 8.9, p[1]), (q[0], 8.9, q[1]), (11.6, 14.6, -.6)], np.tile(nrm(np.cross(np.array([q[0] - p[0], 0, q[1] - p[1]]), np.array([11.6 - p[0], 5.7, -.6 - p[1]]))) * (1 if np.cross(np.array([q[0] - p[0], 0, q[1] - p[1]]), np.array([11.6 - p[0], 5.7, -.6 - p[1]]))[1] > 0 else -1), (3, 1)), [(0, 0), (4, 0), (2, 6)], [[0, 1, 2]] if np.cross(np.array([q[0] - p[0], 0, q[1] - p[1]]), np.array([11.6 - p[0], 5.7, -.6 - p[1]]))[1] > 0 else [[0, 2, 1]], 'roofA', [(0, 0), (4, 0), (2, 6)], 4)
    with k.at(0, 0, 4.35): poly(k, rect(5, 8, 12, EC), [], 'cy', 0, lm=4)
    with k.at(0, 0, -.35): gable(k, 5, 12.4, 4.7, EC, RI - .4); 
    k.quad((12.2, 8, 4.35), (12.2, 8, -5.05), (12.2, EC, -5.05), (12.2, EC, 4.35), 'cy', lm=3); slope(TX1, 12.4, 7.8, 8.9, 4.35, 12.4); k.box(-6, 0, -24.6, 8.4, 9.2, -8, 'cy', lm=2, skip='yZ')
    with k.at(gc, 0, 0, ry=90): gable(k, 3.5, 17.6, 4, GE - .1, GR, over=.5, lm=3); k.box(-4, 9, -.01, 4, GE, 17.4, 'cy', lm=2, skip='yYz') if False else None
    k.box(gc - 4, 9, -17.5, gc + 4, GE, -4, 'cy', lm=2, skip='yYZ')
    with k.at(gc, 0, -17.5, ry=180): poly(k, [(-4, 9), (4, 9), (4, GE), (0, GR + .4), (-4, GE)], [], 'cy', 0, lm=3)
    k.quad((-6.4, 9.1, -8), (-6.4, 9.1, -25), (gc, 12.6, -25), (gc, 12.6, -8), 'roofA', lm=2); k.quad((8.8, 9.1, -25), (8.8, 9.1, -8), (gc, 12.6, -8), (gc, 12.6, -25), 'roofA', lm=2)
    # the lantern over the crossing: eight sides, each with four openings, and its roof
    with k.at(gc, 0, -.3):
        R = 5.55; w = R * math.tan(math.pi / 8); 
        for i in range(8):
            with k.at(ry=i * 45):
                with k.at(0, 0, R): wall(k, rect(-w, 16.5, w, 26.4), [arch(-w + .35 + j * (2 * w - .7) / 4 + .13, -w + .35 + (j + 1) * (2 * w - .7) / 4 - .13, 22.3, 24.5, 24.95, 6) for j in range(4)], 'cy', .3, None, 8, lmr=0); poly(k, rect(-w, 22, w, 25.2), [], DARK, -.29, lm=0); prism(k, [(0, 21.3), (.14, 21.35), (.2, 21.7), (0, 21.8)], -w - .08, w + .08, 'cy2'); prism(k, [(0, 25.6), (.15, 25.65), (.45, 26.2), (.55, 26.4), (0, 26.45)], -w - .22, w + .22, 'cy2')
                a, b = R + .85, (R + .85) * math.tan(math.pi / 8); n = nrm(np.array([0, a, 5.4])); k.add([(-b, 26.35, a), (b, 26.35, a), (0, 31.75, 0)], np.tile(n, (3, 1)), [(0, 0), (2 * b, 0), (b, 8)], [[0, 1, 2]], 'roofA', [(0, 0), (2 * b, 0), (b, 8)], 6)
        k.lathe([(.35, 31.4), (.4, 32.0), (.12, 32.6)], 'cy2', 8); k.box(-.06, 32.5, -.06, .06, 34.4, .06, 'mt#c9c3b2', lm=0); k.box(-.5, 33.6, -.05, .5, 33.74, .05, 'mt#c9c3b2', lm=0)
    # the bell tower: a square shaft held by stepped buttresses, three slits up each face, the bells behind three arches, a roof in two pitches
    with k.at(-22.95, 0, 12.6):
        T = 3.45
        for i in range(4):
            with k.at(ry=90 * i):
                with k.at(0, 0, T):
                    sl = [rect(x - .24, 11.0, x + .24, 18.4) for x in (-1.0, 0, 1.0)]; be = [arch(x - .62, x + .62, 27.0, 29.6, 30.2, 8) for x in (-1.75, 0, 1.75)]; wall(k, rect(-T, 0, T, 32.0), sl + be, 'cy', .4, None, 9, lmr=0); [poly(k, h, [], DARK, -.35, lm=0) for h in sl]; poly(k, rect(-2.6, 26.8, 2.6, 30.4), [], DARK, -.39, lm=0)
                    for h in sl: c = (h[0][0] + h[1][0]) / 2; [k.box(c - .24, y, -.25, c + .24, y + .1, -.02, 'cy2', lm=0) for y in np.arange(11.6, 18.3, .75)]
                    for y, d in ((8.7, .3), (20.2, .22), (25.9, .3), (31.2, .4)): prism(k, [(0, y), (d * .5, y + .04), (d, y + .3), (0, y + .5)], -T - d, T + d, 'cy2')
                    k.quad((-T - .55, 31.9, .55), (T + .55, 31.9, .55), (2.3, 34.2, -T + 2.3), (-2.3, 34.2, -T + 2.3), 'roofA', lm=8); poly(k, rect(-2.0, 34.0, 2.0, 35.4), [arch(x - .4, x + .4, 34.3, 34.9, 35.15, 5) for x in (-1.1, 0, 1.1)], 'cy', -T + 2.0, lm=5); b = 2.55; n = nrm(np.array([0, b, 3.3])); k.add([(-b, 35.35, -T + b), (b, 35.35, -T + b), (0, 38.6, -T)], np.tile(n, (3, 1)), [(0, 0), (2 * b, 0), (b, 4)], [[0, 1, 2]], 'roofA', [(0, 0), (2 * b, 0), (b, 4)], 8)
                for s in (-1, 1):                                                               # its buttresses, a cap of tiles on every step
                    for y0, y1, w, d in ((0, 9.4, 1.5, 1.5), (9.4, 14.6, 1.2, 1.0), (14.6, 20.2, .95, .55)):
                        a, b = sorted((s * T, s * (T - w))); k.box(a, y0, T, b, y1, T + d, 'cy', skip='zy', lm=7); k.quad((a - .08, y1 - .1, T + d + .1), (b + .08, y1 - .1, T + d + .1), (b + .08, y1 + d * .9, T), (a - .08, y1 + d * .9, T), 'roofA', lm=0); [k.add([(x, y1 - .1, T + d + .06), (x, y1 - .1, T), (x, y1 + d * .9, T)][::1 if e > 0 else -1], np.tile([e, 0, 0], (3, 1)), [(0, 0), (1, 0), (1, 1)], [[0, 1, 2]], 'cy') for x, e in ((a, -1), (b, 1))]
        for i in range(4):
            with k.at(ry=90 * i): k.box(-T, 0, T, T, 1.0, T + .1, 'grey', skip='z', lm=6)
        k.box(-.06, 38.4, -.06, .06, 41.0, .06, 'mt#c9c3b2', lm=0); k.box(-.65, 40.0, -.05, .65, 40.16, .05, 'mt#c9c3b2', lm=0)
        # the porch before it
        with k.at(0, 0, T):
            k.quad((-3.0, 5.0, 3.5), (3.0, 5.0, 3.5), (1.9, 7.0, .1), (-1.9, 7.0, .1), 'roofA', lm=8); [k.add([(s * 3.0, 5.0, 3.5), (s * 3.0, 5.0, 0), (s * 1.9, 7.0, .1)][::s], np.tile(nrm(np.array([s * 2., 1.1, 0])), (3, 1)), [(0, 0), (3.5, 0), (3.4, 2.3)], [[0, 1, 2]], 'roofA', [(0, 0), (3.5, 0), (3.4, 2.3)], 6) for s in (-1, 1)]; k.box(-2.75, 4.5, 0, 2.75, 4.98, 3.2, 'cy2', lm=6, skip='z'); k.box(-2.4, 7.0, 0, 2.4, 7.4, .3, 'cy2', lm=0, skip='z')
            for x in (-2.4, 2.4): k.box(x - .28, 0, 2.6, x + .28, 4.5, 3.15, 'cy', lm=7); k.box(x - .4, 3.9, 2.45, x + .4, 4.5, 3.3, 'cy2', lm=0)
            pic(k, -1.3, 0, 1.3, 3.9, 'plank#4a342a', .02, 6, uv=((0, 0), (.6, 0), (.6, .9), (0, .9))); [k.box(-1.3 + i * .37, 0, .02, -1.27 + i * .37, 3.9, .05, DARK, lm=0) for i in range(8)]

# ── the water tower at Hàng Đậu, 1894 (way 242518340): eighteen bays round, three storeys, fifty-four windows ──
HR = 9.55
def bot_nuoc(k):
    st = math.pi / 18; w = HR * math.tan(st)
    k.lathe([(HR + .75, 0), (HR + .75, .55), (HR + .62, .7), (HR + .3, .72)], 'ashlar', 36, 6, sharp=(1, 2))
    for i in range(18):
        with k.at(ry=i * 20):
            with k.at(0, 0, HR):
                wall(k, rect(-w, .6, w, 6.75), [arch(-1.17, 1.17, .6, 4.75, 5.55, 9)], 'ashlar', .34, None, 11, lmr=5); poly(k, rect(-1.25, .6, 1.25, 5.6), [], 'rubble', -.34, lm=9)
                for j in range(9): t = -.62 + j * .155; R_ = 2.0; c = 5.55 - 1.27; x, y = 1.42 * math.sin(t * 1.55), 4.32 + 1.62 * math.cos(t * 1.35); k.box(x - .11, y - .05, 0, x + .11, y + .42, .07, 'ashlar#d9d4c8' if j % 2 else 'ashlar', skip='z', lm=0)
                k.box(-1.17, 3.95, -.34, 1.17, 4.12, -.22, 'ashlar', skip='zxX', lm=0); k.box(-.27, 1.35, -.34, .27, 3.45, -.32, 'grey#b9b2a2', skip='z', lm=0)                 # the blind window and the toothed stones round it
                for j in range(6):
                    y = 1.2 + j * .4; q = .56 if j % 2 == 0 else .42
                    for s in (-1, 1): k.box(s * .27, y, -.34, s * q, y + .39, -.24, 'ashlar', skip='z', lm=0)
                k.box(-.5, 3.45, -.34, .5, 3.72, -.22, 'ashlar', skip='z', lm=0); k.box(-.62, 1.02, -.34, .62, 1.2, -.2, 'ashlar', skip='z', lm=0)
                win = rect(-.2, 8.15, .2, 9.6); wall(k, rect(-w, 6.75, w, 11.05), [rect(-1.22, 7.0, 1.22, 10.8)], 'ashlar', .1, None, 9, lmr=0); poly(k, rect(-1.25, 6.95, 1.25, 10.85), [win], 'rubble', -.1, lm=8); poly(k, win, [], DARK, -.35, lm=0)
                for j in range(5):
                    y = 8.05 + j * .33; q = .48 if j % 2 == 0 else .36
                    for s in (-1, 1): k.box(s * .2, y, -.1, s * q, y + .32, -.01, 'ashlar', skip='z', lm=0)
                k.box(-.42, 9.6, -.1, .42, 9.88, 0, 'ashlar', skip='z', lm=0); k.box(-.55, 7.9, -.1, .55, 8.07, .06, 'ashlar', skip='z', lm=0)
            with k.at(0, 0, HR - .35):
                v = (HR - .35) * math.tan(st); win = arch(-.24, .24, 13.1, 14.45, 14.62, 5); wall(k, rect(-v, 11.6, v, 17.2), [win], 'ashlar', .4, None, 9, lmr=0); poly(k, win, [], DARK, -.35, lm=0); frame_ = [(-.46, 12.95), (.46, 12.95), (.46, 14.9), (-.46, 14.9)]; poly(k, frame_, [win], 'ashlar#d3cdbf', .05, lm=0); prism(k, [(0, 15.6), (.12, 15.62), (.2, 15.8), (0, 15.9)], -v - .03, v + .03, 'ashlar', 0)
                for s in (-.5, .5): k.box(s * v - .52, 17.2, -.35, s * v + .52, 17.9, .06, 'ashlar', lm=5, skip='y')
                k.box(-v, 17.15, -.35, v, 17.3, .02, 'ashlar', lm=0, skip='xXy')
        with k.at(ry=i * 20 + 10):
            with k.at(0, 0, HR / math.cos(st)):                                                # a pier between two bays, its head under the arches
                k.box(-.5, .6, -.2, .5, 4.55, .34, 'ashlar', skip='zy', lm=8); k.box(-.56, 4.5, -.2, .56, 4.62, .4, 'ashlar', skip='z', lm=0); k.box(-.52, 4.62, -.2, .52, 5.0, .36, 'ashlar', skip='z', lm=0); k.box(-.64, 5.0, -.2, .64, 5.2, .5, 'ashlar', skip='z', lm=0); k.box(-.42, 6.75, -.2, .42, 11.0, .1, 'ashlar', skip='z', lm=5)
            with k.at(0, 0, (HR - .35) / math.cos(st)): k.box(-.4, 11.6, -.2, .4, 17.2, .1, 'ashlar', skip='z', lm=5)
    k.lathe([(HR + .05, 11.0), (HR + .35, 11.12), (HR + .5, 11.35), (HR + .5, 11.5), (HR - .3, 11.66)], 'ashlar', 54, 5, sharp=(2, 3))
def bot_mai(k, c): k.lathe([(HR - .3, 17.25), (.5, 21.3)], 'cone' + c, 36, 4); k.lathe([(.55, 21.2), (.55, 21.75), (.02, 22.1)], 'cone' + c, 12, 0)

# ── the Quán Thánh temple's front: four pillars, the gate with the bell over it (way 1498023654), the openwork wall round its trees (698018287, 698018284, 698018286) ──
def den_quan_thanh(k):
    """x along the front (south to north), z out over the street of Thanh Niên"""
    WHT = 'ashlar#f2eee4'
    def pillar(x, z, h, w=.9):
        k.box(x - w / 2 - .2, 0, z - w / 2 - .2, x + w / 2 + .2, .5, z + w / 2 + .2, WHT, lm=8, skip='y'); k.box(x - w / 2 - .1, .5, z - w / 2 - .1, x + w / 2 + .1, 1.1, z + w / 2 + .1, WHT, lm=8, skip='y'); k.box(x - w / 2, 1.1, z - w / 2, x + w / 2, h - 1.9, z + w / 2, WHT, lm=9, skip='yY')
        for s in range(4):
            with k.at(x, 0, z, ry=90 * s): ringbox(k, -w / 2 + .1, 1.35, w / 2 - .1, h - 2.15, .07, .035, 'grey#d9d2c2', w / 2)
        k.box(x - w / 2 - .14, h - 1.9, z - w / 2 - .14, x + w / 2 + .14, h - 1.7, z + w / 2 + .14, WHT, lm=0); k.box(x - w / 2 + .02, h - 1.7, z - w / 2 + .02, x + w / 2 - .02, h - 1.0, z + w / 2 - .02, WHT, lm=6); k.box(x - w / 2 - .2, h - 1.0, z - w / 2 - .2, x + w / 2 + .2, h - .82, z + w / 2 + .2, WHT, lm=0)
        with k.at(x, 0, z): k.lathe([(.34, h - .82), (.44, h - .55), (.3, h - .2), (.42, h + .1), (.2, h + .5), (.02, h + .75)], WHT, 8)
    for x, h in ((-7.6, 6.2), (-3.4, 8.2), (3.4, 8.2), (7.6, 6.2)): pillar(x, 9.0, h, 1.0 if h > 7 else .85)
    for s in (-1, 1):                                                                       # screens between the pillars of either side, a picture in plaster on each
        a, b = sorted((s * 3.95, s * 7.15)); k.box(a, 0, 8.75, b, 3.1, 9.25, WHT, lm=9, skip='xX'); ringbox(k, a + .35, .8, b - .35, 2.6, .09, .05, 'grey#cfc8b8', 9.25); k.box(a - .1, 3.1, 8.6, b + .1, 3.3, 9.4, 'grey', lm=0); prism(k, [(9.45, 3.3), (9.0, 3.75), (8.55, 3.3)], a, b, 'roofold')
    # the gate: three doors below, a chamber for the bell above
    A = arch(-1.35, 1.35, 0, 2.7, 3.55, 9); B = [arch(s * 3.35 - .7, s * 3.35 + .7, 0, 2.0, 2.6, 7) for s in (-1, 1)]; wall(k, rect(-4.45, 0, 4.45, 4.3), [A] + B, WHT, .7, None, 11, lmr=6); poly(k, A, [], 'plank#6a3a2a', -.55, lm=5); [poly(k, h, [], 'plank#6a3a2a', -.55, lm=0) for h in B]
    k.box(-4.45, 0, -5.2, 4.45, 4.3, -.7, WHT, lm=5, skip='yZ'); k.box(-4.7, 4.3, -5.45, 4.7, 4.55, .25, WHT, lm=5); ringbox(k, -1.7, 3.62, 1.7, 4.2, .06, .05, 'grey#cfc8b8'); [k.box(x - .16, 0, 0, x + .16, 4.3, .16, WHT, skip='z', lm=0) for x in (-4.3, -2.2, 2.2, 4.3)]
    with k.at(0, 0, -2.6):
        for i in range(4):
            with k.at(ry=90 * i):
                d = 1.9 if i % 2 == 0 else 2.7; hw = 2.7 if i % 2 == 0 else 1.9
                with k.at(0, 0, d): wall(k, rect(-hw, 4.55, hw, 7.0), [arch(-.7, .7, 4.95, 6.0, 6.45, 7)], WHT, .3, None, 9, lmr=0); poly(k, rect(-.8, 4.9, .8, 6.5), [], DARK, -.29, lm=0); k.box(-hw - .1, 6.85, 0, hw + .1, 7.05, .14, WHT, skip='z', lm=0)
        swept(k, 3.75, 2.95, 7.0, 1.9, .1, 8.7, 'roofold', .5); k.box(-2.1, 8.6, -.12, 2.1, 8.95, .12, WHT, lm=0); [k.box(s * 2.1 - .18, 8.6, -.14, s * 2.1 + .18, 9.35, .14, WHT, lm=0) for s in (-1, 1)]
def den_tuong(k):
    """the wall of openwork: from the gate along Thanh Niên and round the corner along Quán Thánh"""
    ox, oz, t_ = PLACE['den-quan-thanh']; ct, st = math.cos(math.radians(t_)), math.sin(math.radians(t_)); WHT = 'ashlar#e6e2d8'; L = [[(1315.4, -1739.6), (1324.1, -1719.3), (1329.2, -1721.9), (1352.3, -1733.5), (1385.0, -1749.6)], [(1305.1, -1769.1), (1311.9, -1747.6)]]; L = [[(ox + (x - ox) * ct - (z - oz) * st, oz + (x - ox) * st + (z - oz) * ct) for x, z in l] for l in L]
    for l in L:
        for (ax, az), (bx, bz) in zip(l[:-1], l[1:]):
            n = math.hypot(bx - ax, bz - az); m = max(1, round(n / 2.7)); w = n / m
            with k.at(ax - ox, 0, az - oz, ry=math.degrees(math.atan2(-(bz - az), bx - ax))):
                for i in range(m):
                    x = i * w; k.box(x - .2, 0, -.2, x + .2, 2.0, .2, WHT, lm=7, skip='y'); k.box(x - .28, 2.0, -.28, x + .28, 2.12, .28, WHT, lm=0); k.lathe([(.12, 2.12), (.2, 2.3), (.12, 2.5), (.02, 2.62)], WHT, 6) if False else k.box(x - .13, 2.12, -.13, x + .13, 2.45, .13, WHT, lm=0)
                    k.box(x + .2, 0, -.13, x + w - .2, .62, .13, WHT, lm=7, skip='xXy'); k.quad((x + .2, .62, 0), (x + w - .2, .62, 0), (x + w - .2, 1.55, 0), (x + .2, 1.55, 0), 'openwork', [(0, 0), (1, 0), (1, 1), (0, 1)], 6); k.box(x + .2, 1.55, -.14, x + w - .2, 1.72, .14, WHT, lm=6, skip='xX'); k.box(x + .2, 1.72, -.2, x + w - .2, 1.8, .2, 'grey', lm=0, skip='xX')

# ── the monument to the war dead in Bắc Sơn: a gate of pale granite hollowed on every side, an urn in it, pillars with bronze lanterns along the street ──
def liet_si(k):
    G = 'gran'
    for y0, y1, x, z in ((0, .9, 24, 19), (.9, 1.8, 15, 13), (1.8, 2.7, 9.5, 9.5)):
        k.box(-x, y0, -z, x, y1, z, G, lm=3, skip='y')
        n = 5
        for i in range(n): k.box(-5.2, y0, z, 5.2, y0 + (y1 - y0) * (n - i) / (n + 1), z + .36 * (i + 1), G, lm=4, skip='zy')
    y = 2.7; W = 5.4; H = 12.6
    for i in range(4):
        with k.at(ry=90 * i):
            with k.at(0, 0, W):
                hole = [(-2.9, y), (2.9, y), (2.9, y + 5.6), (1.7, y + 7.2), (1.2, y + 8.6), (-1.2, y + 8.6), (-1.7, y + 7.2), (-2.9, y + 5.6)]; wall(k, rect(-W, y, W, y + H), [hole], G, 1.5, None, 8, 'bronze#b98f4c', 5)
                with k.at(0, 0, -1.5): poly(k, [(-3.9, y), (3.9, y), (3.9, y + 9), (-3.9, y + 9)], [[(-2.0, y), (2.0, y), (2.0, y + 5.2), (1.2, y + 6.4), (-1.2, y + 6.4), (-2.0, y + 5.2)]], 'bronze#b98f4c', 0, lm=5)
    k.box(-W, y + H, -W, W, y + H + .01, W, G, lm=3, skip='y'); k.box(-4.2, y + 9.2, -4.2, 4.2, y + 9.4, 4.2, G, lm=0)
    with k.at(0, y, 0): k.lathe([(1.0, 0), (.9, .5), (.45, .7), (.5, 1.3), (1.0, 1.9), (1.05, 2.5), (.75, 2.7), (.85, 2.9)], 'bronze#7a5a30', 16, 0, sharp=(1,)); [k.cyl((0, 1.6, 0), (s * 1.35, 2.6, 0), .1, 'bronze#7a5a30', n=6) for s in (-1, 1)]
    for x in (-9.5, -4.6, 4.6, 9.5):                                                         # along the street
        h = 5.4 if abs(x) < 6 else 3.9
        k.box(x - .62, 0, 50.6, x + .62, h, 51.8, G, lm=8, skip='y'); [k.box(x + a - .07, h, 51.2 + b - .07, x + a + .07, h + 1.15, 51.2 + b + .07, 'bronze', lm=0) for a in (-.55, .55) for b in (-.55, .55)]; k.box(x - .68, h + 1.15, 50.52, x + .68, h + 1.4, 51.88, 'bronze', lm=0); k.box(x - .3, h, 50.9, x + .3, h + .9, 51.5, 'glassb#b9d0d0', lm=0)
    for s in (-1, 1): a, b = sorted((s * 11.0, s * 27.0)); k.box(a, 0, 50.8, b, 1.75, 51.5, 'pink', lm=7, skip='y'); k.box(a, 0, 51.5, b, .5, 51.9, 'grey', lm=0, skip='y')
    k.box(-10.8, 0, 19, 10.8, .06, 51.8, 'slabs', lm=2, skip='y'); [k.box(s * 11.4 if s > 0 else -26.5, 0, 24, 26.5 if s > 0 else -11.4, .32, 49.5, 'grass', lm=2, skip='y') for s in (-1, 1)]

# ── what stands west of the dig at Hoàng Diệu: the hall of Ba Đình until 2008, then the National Assembly going up, done in 2014 (ways 695966191, 695966192, 695966197) ──
def hoi_truong(k):
    """the old hall: a plain white block with a colonnade, its roof pale, dark red at the corners (from the air, 2000 to 2004)"""
    with k.at(-8, 0, 26):
        k.box(-27, 0, -17, 27, 14.5, 17, 'white', lm=2, skip='y'); k.box(-29, 14.5, -19, 29, 15.6, 19, 'white', lm=2); k.box(-25, 15.6, -15, 25, 16.1, 15, 'cream', lm=2, skip='y')
        for i in range(4):
            with k.at(ry=90 * i): d = 17 if i % 2 == 0 else 27; hw = 27 if i % 2 == 0 else 17; [k.box(x - .45, 0, d, x + .45, 14.5, d + 1.6, 'white', lm=2, skip='zyY') for x in np.linspace(-hw + .5, hw - .5, 13 if hw > 20 else 9)]; [pic(k, x + .9, 2, x + 3.2, 12.5, 'glassb', d + .03) for x in np.linspace(-hw + .5, hw - .5, 13 if hw > 20 else 9)[:-1]]
def quoc_hoi(k, bare=False):
    """a square of a hundred metres, notched all round, a drum in its middle; bare: as it was being built, floors of raw concrete, two cranes over it (raw to its roof on 3/11/2013)"""
    MT = 'concrete' if bare else 'gran'; H1, H2 = 19.7, 29.2; k.box(-50, 0, -50, 50, 6.5, 50, MT, lm=1.4, skip='y')
    for i in range(4):
        with k.at(ry=90 * i):
            for a, b in ((-50, -38.5), (-27.5, -16), (-5.5, 5.5), (16, 27.5), (38.5, 50)):               # the bays that stand out, white fins before glass
                k.box(a, 6.5, 40.6, b, H1 if not bare else H1 - 2, 50, MT, lm=1.4, skip='zy' if not bare else 'zy')
                if not bare: pic(k, a + .4, 7, b - .4, H1 - .8, 'glassb', 50.03); [k.box(x - .16, 6.5, 50, x + .16, H1, 50.8, MT, lm=0, skip='zyY') for x in np.arange(a + .4, b, .9)]
            k.box(-40.6, H1 - .01, 30, 40.6, H2, 40.6, MT, lm=1.4, skip='zy')
            if not bare: pic(k, -40, H1 + 1, 40, H2 - 1.2, 'glassb', 40.63); [k.box(x - .18, H1, 40.6, x + .18, H2, 41.5, MT, lm=0, skip='zyY') for x in np.arange(-40.2, 40.4, 1.34)]
            else:
                for y in np.arange(6.5, H2, 3.8): k.box(-41, y, 40.6, 41, y + .35, 42.5, MT, lm=0, skip='z'); [k.box(x - .3, y, 41.6, x + .3, y + 3.8, 42.2, MT, lm=0, skip='yY') for x in np.linspace(-40, 40, 13)] if y + 3.8 < H2 + 2 else None
            k.box(-50, 6.4, 40.6, 50, 6.6, 50, MT, lm=1.4)
    k.box(-40.6, H2 - .02, -40.6, 40.6, H2, 40.6, MT, lm=1.4, skip='y'); k.lathe([(30, H2), (30, 36.5), (29, 37.2), (12, 39)] if not bare else [(30, H2), (30, 36)], 'mt#5f8f7f' if not bare else MT, 48, 2, sharp=(1, 2))
    if not bare: k.disc(12, 39, 'mt#5f8f7f', 48); k.cyl((0, 39, 0), (0, 49, 0), .14, 'mt#d9d9d4', n=6); k.quad((0, 45.6, 0), (4.2, 45.4, 1.2), (4.2, 48.2, 1.2), (0, 48.4, 0), 'redflag')
    else:
        for x, z, h, r in ((-24, 30, 58, 30), (34, -20, 64, 200)):
            [k.cyl((x + a, 0, z + b), (x + a, h, z + b), .09, 'mt#d9a52a', n=4) for a in (-.8, .8) for b in (-.8, .8)]; [k.box(x - .85, y, z - .85, x + .85, y + .1, z + .85, 'mt#d9a52a', lm=0) for y in np.arange(2, h, 3)]
            with k.at(x, h, z, ry=r): k.box(-14, 0, -.5, 46, .25, .5, 'mt#d9a52a', lm=0); k.box(-14, 1.3, -.08, 46, 1.45, .08, 'mt#d9a52a', lm=0); [k.cyl((q, .2, 0), (q + 1.5, 1.4, 0), .06, 'mt#d9a52a', n=4) for q in np.arange(-13, 45, 3)]; k.box(-14, -1.8, -.9, -11, 0, .9, 'concrete', lm=0); k.box(-1, -1.5, -1, 1, 1.2, 1, 'mt#d9a52a', lm=0)
# ── Nhà thờ Lớn, 1886, at the end of Phố Nhà Thờ (way 28912942). Its front read off a picture of 29/8/2010 and one of 9/2013, the body behind it off one taken from a tall building: README.md. y is up from the street; the front stands on its steps, 1.45 m over it ──
def lancet(c, w, y0, y1, n=5, lean=2.05):
    """a pointed opening's outline: half as wide as w, its point at y1, upright to lean times w under it"""
    h = lean * w; R = (h * h + w * w) / (2 * w); a = math.acos((R - w) / R); r = [(c + w - R + R * math.cos(t), y1 - h + R * math.sin(t)) for t in np.linspace(0, a, n + 1)]; return [(c - w, y0), (c + w, y0)] + r + [(2 * c - x, y) for x, y in r[-2::-1]]
def splay(k, a, b, z0, z1, mat, lm=0):
    """the slanting sides between an opening's outline on the wall and a smaller one behind it"""
    A, B = np.c_[np.array(a), np.full(len(a), z0)], np.c_[np.array(b), np.full(len(b), z1)]
    for i in range(len(a)):
        j = (i + 1) % len(a); q = [A[i], A[j], B[j], B[i]]; k.quad(*map(tuple, q), mat, lm=lm)
def pier(k, x0, y0, x1, y1, d, mat, lm=6):
    """a buttress against a wall: its face and two sides, what ran down it upright"""
    k.quad((x0, y0, d), (x1, y0, d), (x1, y1, d), (x0, y1, d), mat, lm=lm); k.quad((x0, y0, 0), (x0, y0, d), (x0, y1, d), (x0, y1, 0), mat, lm=lm); k.quad((x1, y0, d), (x1, y0, 0), (x1, y1, 0), (x1, y1, d), mat, lm=lm)
def ledge(k, pts, x0, x1, mat, m=2):
    """a small moulding along a wall, from its outline in (z, y): m stretches, however long, and a hand's breadth at either end, where it runs into what stands before it and is dark"""
    X = np.r_[x0, np.linspace(x0 + .14, x1 - .14, m + 1), x1]; P = np.array(pts, float); A = (P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]).sum(); P = P if A > 0 else P[::-1]
    for (za, ya), (zb, yb) in zip(P, np.roll(P, -1, 0)):
        if abs(za) + abs(zb) < 1e-6: continue                                                 # (what lies on the wall)
        for a, b in zip(X[:-1], X[1:]): k.quad((b, ya, za), (a, ya, za), (a, yb, zb), (b, yb, zb), mat, lm=0)
def bar(k, x0, x1, y0, y1, d, mat):
    """a flat bar, its two faces only"""
    k.quad((x0, y0, d), (x1, y0, d), (x1, y1, d), (x0, y1, d), mat, lm=0); k.quad((x1, y0, -d), (x0, y0, -d), (x0, y1, -d), (x1, y1, -d), mat, lm=0)
def stick(k, x, z, r, y0, y1, mat, cap=False):
    """a square upright: four faces, whatever its height"""
    c = [(x - r, z + r), (x + r, z + r), (x + r, z - r), (x - r, z - r)]
    for (xa, za), (xb, zb) in zip(c, c[1:] + c[:1]): k.quad((xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za), mat, lm=0)
    if cap: k.quad(*[(a, y1, b) for a, b in c], mat, lm=0)
def coping(k, X, Z, w, y0, y1, mat):
    """a rail round an oblong: outer sides, inner sides, top"""
    o, i = [(-X, Z), (X, Z), (X, -Z), (-X, -Z)], [(-X + w, Z - w), (X - w, Z - w), (X - w, -Z + w), (-X + w, -Z + w)]
    for q in range(4):
        A, B, C, D = (np.array(v) for v in (o[q], o[(q + 1) % 4], i[(q + 1) % 4], i[q])); L = np.linalg.norm(B - A); T = [0, .5 / L, .5, 1 - .5 / L, 1]                    # (half a metre at either end lies in the posts and is dark)
        for u, v in zip(T[:-1], T[1:]): (a, b), (c, d), (e, f), (g, h) = A + (B - A) * u, A + (B - A) * v, D + (C - D) * v, D + (C - D) * u; k.quad((a, y0, b), (c, y0, d), (c, y1, d), (a, y1, b), mat, lm=0); k.quad((e, y0, f), (g, y0, h), (g, y1, h), (e, y1, f), mat, lm=0); k.quad((a, y1, b), (c, y1, d), (e, y1, f), (g, y1, h), mat, lm=0)
P_, TI, TO, TD = 1.45, 3.65, 9.6, 6.6; ST = (6.95, 12.6, 18.15, 23.85, 28.85); ROW = ((7.2, 10.1), (12.8, 15.85), (18.4, 21.55), (24.05, 27.2)); LX = (5.1, 6.55, 8.0)
def cathedral(k):
    S_, L_, W_, F_, G_ = 'soot', 'wash#e2d6c1', 'wash', 'wash#aaa196', 'wash#b4aa9b'                 # soot; the pale sides of openings; the body; the front's foot; the spires over its windows
    def window(c, y0, y1, W=.45, w=.25, blind=False, sl=None):
        """an opening of the front: pale slanting sides, and louvres at their end, or (blind) a pale wall"""
        o, i = lancet(c, W, y0, y1), lancet(c, w, y0 + .1, y1 - (W - w) * 1.5); splay(k, o, i, 0, -.3, L_); poly(k, i, [], L_ if blind else DARK, -.3 if blind else -.40, lm=0)
        if not blind:
            t = y1 - (W - w) * 1.5 - 2.05 * w; m = sl or max(3, int((t - y0) / .4)); d = (t - y0 - .1) / m
            for q in range(m + 1): u = w if q < m else w * .72; a = y0 + .1 + q * d; k.quad((c - u, a, -.28), (c + u, a, -.28), (c + u, a + d * .62, -.38), (c - u, a + d * .62, -.38), 'mt#453e35', lm=0)
        return o
    def spire(c, y, h, w=.25, z=.02): k.add([(c - w, y, z), (c + w, y, z), (c, y + h, z)], np.tile((0, 0, 1.), (3, 1)), [(0, 0), (.6, 0), (.3, h)], [(0, 1, 2)], G_)
    def stepped(x0, x1, out, y=0., top=5, base=None):
        """a buttress that draws in a little at every storey; on each step a sloping stone, in each storey a pale niche under its little spire"""
        c = (x0 + x1) / 2
        for i in range(top):
            d, e = out * (1 - i * .19), out * (1 - (i + 1) * .19) if i < top - 1 else 0.; pier(k, x0, y, x1, ST[i] - .1, d, F_ if i == 0 else S_, 7); prism(k, [(0, ST[i] - .1), (d + .08, ST[i] - .1), (d + .08, ST[i] + .04), (e, ST[i] + .62), (0, ST[i] + .62)], x0 - .05, x1 + .05, S_, 0)
            a = max(y, P_) + (1.75 if i == 0 else 1.0); b = a + 2.0; poly(k, lancet(c, .23, a, b, 3), [], L_, d + .012, lm=0); spire(c, b - .1, 1.75, .22, d + .012); y = ST[i] - .1
    def courses(x0, x1, which=range(5)): [ledge(k, [(0, ST[i] - .16), (.16, ST[i] - .12), (.22, ST[i] + .06), (0, ST[i] + .16)], x0, x1, S_) for i in which]
    def storeys(x0, x1, H, y0, lm, door=()):
        """a tower's wall: paler to the first course, dark over it"""
        if y0 < ST[0]: poly(k, rect(x0, y0, x1, ST[0]), [h for h in H if h[0][1] < ST[0]] + list(door), F_, 0, lm=lm)
        a = max(y0, ST[0]); poly(k, rect(x0, a, x1, ST[4]), [h for h in H if h[0][1] > a], S_, 0, lm=lm)
    zig = lambda x0, x1, y, n: [k.add([(x0 + (x1 - x0) * (i + a) / n, y + b, .14) for a, b in ((.1, 0), (.9, 0), (.5, .22))], np.tile((0, 0, 1.), (3, 1)), [(0, 0), (.3, 0), (.15, .2)], [(0, 1, 2)], L_) for i in range(n)]
    # the two towers: the front, the outer side, and the inner side and the back where they rise over the roof
    for s in (-1, 1):
        a, b = sorted((s * TI, s * TO)); X = [s * x for x in LX]; c = X[1]; w = b - a
        with k.at(0, 0, 0):
            door, din = lancet(c, .88, P_, 5.85, 7), lancet(c, .56, P_, 5.2, 7); H = [window(x, *ROW[i]) for i in range(4) for x in X] + [window(c + o, 3., 5.65, .33, .2) for o in (-1.55, 1.55)]; storeys(a, b, H, 0, 10, [door]); splay(k, door, din, 0, -.45, L_); poly(k, din, [], WOOD, -.45, lm=4); k.box(c - .02, P_, -.45, c + .02, 5.1, -.42, DARK, lm=0, skip='zyY')
            band(k, [(c - .98, P_)] + [(c + (x - c) * 1.12, y + .08) for x, y in door[2:][::-1]] + [(c + .98, P_)], .14, .12, L_); [spire(x, ROW[i][1] - .12, 1.6) for i in range(4) for x in X]; courses(a + .87, b - .87); stepped(min(s * TI, s * (TI + .85)), max(s * TI, s * (TI + .85)), .75); stepped(min(s * 8.75, s * TO), max(s * 8.75, s * TO), .75)
        with k.at(s * TO, 0, 0, ry=90 * s):                                                      # (blind here, and buttresses out to the body's full width)
            u0, u1 = (0, TD) if s > 0 else (-TD, 0); m = (u0 + u1) / 2; H = [window(m + o, *ROW[i], blind=True) for i in range(4) for o in (-1.4, 0, 1.4)]; storeys(u0, u1, H, 0, 7); courses(u0 + .87, u1 - .87); stepped(u0, u0 + .85, .8); stepped(u1 - .85, u1, .8); [spire(m + o, ROW[i][1] - .12, 1.6) for i in range(4) for o in (-1.4, 0, 1.4)]
        with k.at(s * TI, 0, 0, ry=-90 * s): u0, u1 = (-TD, 0) if s > 0 else (0, TD); m = (u0 + u1) / 2; H = [window(m + o, *ROW[3]) for o in (-1.4, 0, 1.4)]; storeys(u0, u1, H, 18.2, 6); courses(u0, u1, (3, 4)); [spire(m + o, ROW[3][1] - .12, 1.4) for o in (-1.4, 0, 1.4)]
        with k.at(0, 0, -TD, ry=180): H = [window(-x, *ROW[i], sl=4) for i in (2, 3) for x in X] + [window(-x, *ROW[1], sl=4) for x in X]; storeys(-b, -a, H, 7., 6); courses(-b, -a, (1, 2, 3, 4)); [spire(-x, ROW[i][1] - .12, 1.6) for i in (1, 2, 3) for x in X]
        with k.at((a + b) / 2, 0, -TD / 2):                                                      # the open parapet, a post on every corner
            X_, Z = w / 2 + .08, TD / 2 + .08; k.box(-X_, ST[4] - .1, -Z, X_, ST[4] + .12, Z, S_, lm=4); coping(k, X_, Z, .3, ST[4] + .12, ST[4] + .34, S_); coping(k, X_ + .04, Z + .04, .34, 30.25, 30.55, S_)
            for q, along, at in ((X_, 1, Z - .15), (X_, 1, -Z + .15), (Z, 0, X_ - .15), (Z, 0, -X_ + .15)):
                for u in np.linspace(-q + .16, q - .16, 9)[1:-1]: stick(k, *((u, at) if along else (at, u)), .1, ST[4] + .34, 30.25, 'wash#cfc6b6')
            for x in (-X_ + .1, X_ - .1):
                for z in (-Z + .1, Z - .1): stick(k, x, z, .24, ST[4], 31.2, S_, True); stick(k, x, z, .13, 31.2, 31.5, S_, True)
    # the middle: the great door, a row of five small lancets, the rose, the saint in his niche among pairs of lancets, the clock under the gable, the cross
    with k.at(0, 0, -.35):
        big, door = lancet(0, 1.95, P_, 7.95, 9, 1.65), lancet(0, 1.36, P_, 7.15, 9, 1.75); disc = lambda x, y, r, n=24: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]; ro, ri = disc(0, 13.35, 1.5), disc(0, 13.35, 1.06); no, ni = lancet(0, .62, 15.9, 19.35), lancet(0, .44, 16.0, 19.05)
        side = [window(x, *q, .36, .2) for x in (-3.17, 3.17) for q in ((9.55, 11.9), (12.7, 15.0), (15.95, 18.4))] + [window(x, 9.6, 11.3, .3, .15, sl=3) for x in (-1.5, -.75, 0, .75, 1.5)] + [window(x, *q, .24, .13, sl=3) for x in (-1.6, -1.02, 1.02, 1.6) for q in ((15.9, 17.3), (17.75, 19.15))]
        top = [(-TI, 20.35), (-TI, 6.95), (TI, 6.95), (TI, 20.35), (0, 22.7)]; arch_ = [q for q in big[2:] if q[1] > 6.951]; xa = np.interp(6.95, *zip(*sorted((y, x) for x, y in big[2:12]))); poly(k, [(-TI, 0), (TI, 0), (TI, 6.95), (xa, 6.95)] + [q for q in big[2:12] if q[1] < 6.95][::-1] + [(1.95, P_), (-1.95, P_)] + [(-x, y) for x, y in big[2:12] if y < 6.95] + [(-xa, 6.95), (-TI, 6.95)], [], F_, 0, lm=10)
        poly(k, [(-TI, 6.95), (-xa, 6.95)] + [(-x, y) for x, y in big[2:12] if y > 6.95] + [(x, y) for x, y in big[2:11][::-1] if y > 6.95] + [(xa, 6.95), (TI, 6.95), (TI, 20.35), (0, 22.7), (-TI, 20.35)], [ro, no] + side, S_, 0, lm=10)
        mid = [((a + c) / 2, (b + d) / 2) for (a, b), (c, d) in zip(big, door)]; splay(k, big, mid, 0, -.22, L_); splay(k, mid, door, -.30, -.6, L_); poly(k, mid, [door], L_, -.22, lm=0) if False else splay(k, mid, mid, -.22, -.30, S_)
        poly(k, door, [], WOOD, -.6, lm=5); k.box(-.03, P_, -.6, .03, 4.75, -.55, DARK, lm=0, skip='yYz'); k.box(-1.36, 4.72, -.6, 1.36, 4.95, -.42, 'mt#3b2620', lm=0, skip='z')
        for t in range(6): a = math.pi / 6 + t * math.pi / 3; e = np.array([math.cos(a), math.sin(a)]); n = np.array([-e[1], e[0]]); o = np.array([0, 5.75]); q = [o + e * .16, o + e * .42 - n * .15, o + e * .70, o + e * .42 + n * .15]; k.quad(*[(x, y, -.58) for x, y in q], 'mt#8f8779', lm=0)
        splay(k, ro, ri, 0, -.35, L_); poly(k, ri, [], 'mt#6f7480', -.36, lm=0); rg = lambda r, w, d, z, n=16: band(k, [(r * math.cos(t), 13.35 + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)], w, d, 'mt#3c3833', z); rg(.2, .08, .06, -.36, 8); rg(.62, .05, .05, -.36)
        for t in np.arange(12) * math.pi / 6: band(k, [(.2 * math.cos(t), 13.35 + .2 * math.sin(t)), (1.06 * math.cos(t), 13.35 + 1.06 * math.sin(t))], .05, .05, 'mt#3c3833', -.36)
        [poly(k, disc(x, y, .2, 8), [], 'wash#d9b98c', .012, lm=0) for x in (-1.55, 1.55) for y in (11.9, 14.85)]
        for y, z in ((9.3, 0), (15.45, 0)): ledge(k, [(0, y - .3), (.14, y - .28), (.14, y), (.24, y + .05), (.24, y + .16), (0, y + .24)], -TI, TI, S_, 4); zig(-TI + .05, TI - .05, y - .27, 22)
        splay(k, no, ni, 0, -.45, L_); poly(k, ni, [], L_, -.45, lm=0)
        with k.at(0, 16.05, -.18): k.lathe([(.25, 0), (.22, .8), (.18, 1.35), (.11, 1.75), (.13, 1.9), (.10, 2.1), (.01, 2.18)], 'white', 8, 0)
        poly(k, disc(0, 20.65, .92), [disc(0, 20.65, .74)], 'mt#3a3834', .10, lm=0); poly(k, disc(0, 20.65, .74), [], 'mt#e9e6da', .08, lm=0); [k.quad(*[(x * math.cos(t) - y * math.sin(t), 20.65 + x * math.sin(t) + y * math.cos(t), .10) for x, y in ((.52, -.04), (.68, -.04), (.68, .04), (.52, .04))], DARK, lm=0) for t in np.arange(12) * math.pi / 6]; [k.quad(*[(x * math.cos(t) - y * math.sin(t), 20.65 + x * math.sin(t) + y * math.cos(t), .11) for x, y in ((-.08, -.035), (r, -.02), (r, .02), (-.08, .035))], DARK, lm=0) for r, t in ((.42, 1.15), (.62, -.35))]
        band(k, [(TI, 20.4), (0, 22.85)], .3, .4, S_, -.2); band(k, [(0, 22.85), (-TI, 20.4)], .3, .4, S_, -.2); k.box(-.18, 22.7, -.18, .18, 25.9, .18, 'wash#cfc6b6', lm=0, skip='y'); k.box(-1.2, 24.3, -.17, 1.2, 24.65, .17, 'wash#cfc6b6', lm=0)
        for x in (-2.33, 2.33): pier(k, x - .33, 0, x + .33, 9.0, .42, F_); pier(k, x - .3, 9.0, x + .3, 21.0, .32, S_); k.box(x - .24, 21.0, -.2, x + .24, 21.9, .28, S_, lm=0, skip='y'); k.add([(x - .3, 21.9, .34), (x + .3, 21.9, .34), (x + .3, 21.9, -.26), (x - .3, 21.9, -.26), (x, 22.75, .04)], [(0, .3, 1), (.6, .3, .5), (0, .3, -1), (-.6, .3, -.5), (0, 1, 0)], np.zeros((5, 2)), [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], S_)
        [(poly(k, lancet(x, .3, 3.4, 6.2, 4), [], L_, .012, lm=0), spire(x, 6.1, 1.5, .3)) for x in (-3.17, 3.17)]
    # the body: aisles under tiles with a stepped rib over every buttress, the nave's tall pairs of lancets over them, a short arm on either side, and the end with its three
    XN, XA, EN, RI, TA, EA, Z1 = 4.8, 9.97, 19.7, 23.4, 13.6, 6.9, -55.2; U = [8.2 + 5.6 * i for i in range(10)]; C1, C2 = 31.9, 38.5
    for s in (-1, 1):
        f = (lambda z: z) if s > 0 else (lambda z: -z)                                           # how far back → along the wall in the wall's own axes
        def run(x, y0, y1, a, b, H, mat, lm): p, q = sorted((f(a), f(b))); poly(k, rect(p, y0, q, y1), H, mat, 0, lm=lm)
        def lights(c, y0, y1, W=.4, w=.26, d=.22): o, i = lancet(c, W, y0, y1, 4), lancet(c, w, y0 + .1, y1 - .2, 4); splay(k, o, i, 0, -d, L_); poly(k, i, [], 'glassb', -d, lm=0); return o
        with k.at(s * XN, 0, 0, ry=90 * s):
            H = [lights(f(a + 2.8 + o), 14.0, 18.1) for a in U[:9] for o in (-.9, .9) if not C1 - .5 < a + 2.8 + o < C2 + .5]; run(XN, TA - .5, EN, TD, U[9] + 1.7, H, W_, 6); run(XN, 5.8, TA - .4, -Z1 - .1, U[9] + 1.7, [], W_, 4)
            for a in U: u = f(a); pier(k, u - .25, TA - .4, u + .25, EN - .5, .42, W_, 5); prism(k, [(0, EN - .5), (.42, EN - .5), (0, EN - .1)], u - .25, u + .25, W_, 0)
            p, q = sorted((f(TD), f(U[9] + 1.7))); ledge(k, [(0, EN - .3), (.3, EN - .2), (.36, EN), (0, EN + .05)], p, q, W_, 12)
        with k.at(s * XA, 0, 0, ry=90 * s):
            H = [lights(f(a + 2.8 + o), 1.9, 4.6) for a in U[:8] for o in (-.95, .95) if not C1 - .6 < a + 2.8 + o < C2 + .6]; run(XA, 0, EA, TD, -Z1, H, 'wash#fff4de', 6); p, q = sorted((f(TD), f(-Z1))); ledge(k, [(0, EA - .3), (.3, EA - .2), (.36, EA), (0, EA + .05)], p, q, W_, 12)
            for a in U[:9]:
                if C1 < a < C2: continue
                u = f(a); pier(k, u - .3, 0, u + .3, 6.4, .75, W_, 5); g = (TA - EA) / (XA - XN); prism(k, [(.8, 6.4), (.8, 7.5), (.35, 8.0), (.1, 7.6)] + [q for i in range(6) for q in ((-.75 * i, 7.75 + g * (.75 * i + .1)), (-.75 * i - .55, 7.75 + g * (.75 * i + .65)))] + [(-(XA - XN) + .1, TA + .75), (-(XA - XN) + .1, TA - .2), (0, EA - .3)], u - .2, u + .2, W_, 0)
        q = [(s * (XA + .4), EA - .15, -TD), (s * (XA + .4), EA - .15, Z1), (s * XN, TA, Z1), (s * XN, TA, -TD)]; k.quad(*(q if s > 0 else (q[1], q[0], q[3], q[2])), 'roofA', lm=3)
        # the arm: its gable outward, two tall lancets and a round over them
        with k.at(s * 10.25, 0, 0, ry=90 * s): a, b = sorted((f(C1), f(C2))); m = (a + b) / 2; H = [lights(m + o, 4.6, 9.6, .5, .34) for o in (-.8, .8)]; r = disc(m, 12.6, .75, 14); poly(k, [(a, 0), (b, 0), (b, 15.2), (m, 18.1), (a, 15.2)], H + [r], W_, 0, lm=6); poly(k, r, [], 'glassb', -.15, lm=0); band(k, [(b + .1, 15.2), (m, 18.35)], .3, .35, S_, -.1); band(k, [(m, 18.35), (a - .1, 15.2)], .3, .35, S_, -.1)
        for z, sg in ((-C1, 1), (-C2, -1)):
            with k.at(0, 0, z, ry=0 if sg > 0 else 180): a, b = sorted((s * sg * XN, s * sg * 10.25)); poly(k, rect(a, 5, b, 15.2), [], W_, 0, lm=5)
        with k.at(0, 0, -(C1 + C2) / 2):
            h = (C2 - C1) / 2 + .15
            for sg in (1, -1): q = [(s * 2.6, 15.1, sg * h), (s * 10.2, 15.1, sg * h), (s * 10.2, 18.1, 0), (s * 2.6, 18.1, 0)]; k.quad(*(q if s * sg > 0 else (q[1], q[0], q[3], q[2])), 'roofA', lm=4)
        # the aisle's far end, under its sloping coping; past it a low ring round the end, as the map has it
        with k.at(0, 0, Z1, ry=180): a, b = -s * XN, -s * XA; q = [(a, 0), (b, 0), (b, EA + .5), (a, TA + .5)]; poly(k, q if a < b else [q[1], q[0], q[3], q[2]], [], W_, 0, lm=4); pier(k, min(-s * XA, -s * XA + .5 * s), 0, max(-s * XA, -s * XA + .5 * s), 7.8, .5, W_, 5)
        R = [(7.45, Z1), (6.96, -60.4), (3.2, -65.4)]; T_ = [(4.8, Z1), (4.8, -60.3), (2.95, -65.3)]
        for (a, b), (c, d) in zip(zip(R[:-1], R[1:]), zip(T_[:-1], T_[1:])):
            q = [(s * a[0], 0, a[1]), (s * b[0], 0, b[1]), (s * b[0], 4.4, b[1]), (s * a[0], 4.4, a[1])]; k.quad(*(q if s > 0 else (q[1], q[0], q[3], q[2])), W_, lm=4); q = [(s * a[0] * 1.03, 4.3, a[1]), (s * b[0] * 1.03, 4.3, b[1]), (s * d[0], 6.6, d[1]), (s * c[0], 6.6, c[1])]; k.quad(*(q if s > 0 else (q[1], q[0], q[3], q[2])), 'roofA', lm=3)
        L = math.hypot(4.8 - 2.95, 5.0); an = math.degrees(math.atan2(5.0, 4.8 - 2.95))                            # its slanting faces, a lancet over a lancet
        with k.at(s * (4.8 + 2.95) / 2, 0, -62.8, ry=s * (90 + (90 - an))): H = [lights(0, 7.4, 10.3, .42, .3), lights(0, 13.0, 16.2, .42, .3)]; poly(k, rect(-L / 2, 5.5, L / 2, EN), H, W_, 0, lm=5)
    with k.at(0, 0, -65.3, ry=180): H = [lights(0, 7.0, 17.8, .58, .44, .3), lights(-1.75, 7.0, 15.2, .44, .32, .3), lights(1.75, 7.0, 15.2, .44, .32, .3)]; poly(k, rect(-2.95, 0, 2.95, EN), H, W_, 0, lm=6)
    e = .4; k.quad((XN + e, EN - .1, -2.8), (XN + e, EN - .1, -60.3), (0, RI, -59.6), (0, RI, -2.8), 'roofA', lm=4); k.quad((-XN - e, EN - .1, -60.3), (-XN - e, EN - .1, -2.8), (0, RI, -2.8), (0, RI, -59.6), 'roofA', lm=4); k.box(-.14, RI - .1, -59.6, .14, RI + .14, -2.8, W_, lm=0); k.add([(-XN - e, EN - .1, -2.8), (XN + e, EN - .1, -2.8), (0, RI, -2.8)], np.tile((0, 0, 1.), (3, 1)), [(0, 0), (10, 0), (5, 3.5)], [(0, 1, 2)], S_)
    for a, b in (((XN + e, -60.3), (3.2, -65.7)), ((3.2, -65.7), (-3.2, -65.7)), ((-3.2, -65.7), (-XN - e, -60.3))): V = np.array([(a[0], EN - .1, a[1]), (b[0], EN - .1, b[1]), (0, RI, -59.6)]); N = np.cross(V[1] - V[0], V[2] - V[0]); k.add(V, np.tile(nrm(N), (3, 1)), np.array([(0, 0), (np.hypot(*(np.array(a) - b)), 0), (np.hypot(*(np.array(a) - b)) / 2, 6.)]), [(0, 1, 2)], 'roofA')
    k.quad((-TI, 19.4, -.4), (TI, 19.4, -.4), (TI, 19.4, -TD), (-TI, 19.4, -TD), S_, lm=2)                      # (what lies between the towers behind the gable)
    # nine steps up to the front, light iron at their foot, small trees in pots before the doors
    n, t, z0 = 9, .33, 13.3; pr = [(0, 0)]
    for i in range(n): pr += [(z0 - i * t, P_ * i / n), (z0 - i * t, P_ * (i + 1) / n)]
    prism(k, pr[1:] + [(0, P_), (0, 0)], -9.7, 9.7, 'slabs#b7b3aa', 8); R_ = 'mt#8e918c'; zf = 13.7
    def irons(at, x0, x1):
        with k.at(*at):
            [bar(k, x0, x1, y, y + .045, .02, R_) for y in (.12, .75, 1.32)]
            for x in np.arange(x0 + .07, x1, .14): bar(k, x - .014, x + .014, .05, 1.5, .012, R_)
            for x in np.linspace(x0, x1, max(2, round((x1 - x0) / 2.7) + 1)): stick(k, x, 0, .035, 0, 1.45, R_)
    irons((0, 0, zf), -10.4, 10.4); irons((10.4, 0, zf, 90), 0, 5.5); irons((-10.4, 0, zf, 90), 0, 5.5)
    for x in (-5.6, -2.75, 2.75, 5.6):
        with k.at(x, P_, 1.7):
            k.lathe([(.24, 0), (.36, .42), (.38, .48), (.30, .48)], 'mt#8a8578', 10, 0); k.tube([(0, .4, 0), (.10, .8, .03), (-.05, 1.2, 0), (.03, 1.65, 0)], .05, 'mt#4b3d30', 5, 0)
            for a, b, r in ((.30, 1.0, .32), (-.34, 1.25, .30), (.05, 1.72, .28)): 
                with k.at(a, b, 0): k.lathe([(r * .8, -.05), (r, .02), (r * .55, .15), (.01, .18)], 'bush#cfe0a0', 8, 0)
    # the garden in the square, inside its dark railing: the mast, and before it Our Lady of bronze on her stone
    GR = 'mt#1f4638'; Q_ = 'wash#f6f2ea'
    for x, z, s in ((13.85, 7.3, 1), (-13.85, 4.2, -1)):
        for px, f in ((x, True), (x - s * 3.1, False)):
            stick(k, px, z, .29, 0, 2.0, Q_); stick(k, px, z, .37, 2.0, 2.12, Q_, True); prism(k, [(z - .34, 2.12), (z + .34, 2.12), (z, 2.55)], px - .30, px + .30, Q_, 0); [k.quad((px - s * .291, a, z - .17), (px - s * .291, a, z + .17), (px - s * .291, b, z + .17), (px - s * .291, b, z - .17), 'wash#cfc9bd', lm=0) for a, b in ()]
            if f: stick(k, px, z, .035, 2.5, 2.95, Q_); bar(k, px - .16, px + .16, 2.72, 2.79, z + .03, Q_) if False else k.box(px - .16, 2.72, z - .035, px + .16, 2.79, z + .035, Q_, lm=0)
        for hx, turn in ((x - s * .3, 90 - s * 14), (x - s * 2.8, 90 + s * 11)):                    # (both leaves pushed back)
            with k.at(hx, 0, z - .1, ry=turn):
                stick(k, 0, 0, .03, .06, 1.75, GR); stick(k, 1.25, 0, .03, .06, 2.0, GR); [bar(k, 0, 1.25, y, y + .045, .02, GR) for y in (.12, .95, 1.45)]; [bar(k, u - .011, u + .011, .12, 1.45, .011, GR) for u in np.arange(.13, 1.2, .125)]
                q = [(0, 1.6), (.3, 1.62), (.6, 1.78), (.9, 1.95), (1.25, 1.98)]; band(k, q, .05, .02, GR, -.01); [bar(k, u - .009, u + .009, 1.48, np.interp(u, *zip(*q)), .009, GR) for u in (.25, .5, .75, 1.0)]
    E = lambda t, k_=1.: (.1 + 4.8 * k_ * math.cos(t), 29.8 + 7.3 * k_ * math.sin(t))
    for x, z, r, c in ((-2.0, 31.4, 1.02, ''), (2.4, 32.0, 1.05, ''), (-2.9, 26.4, .42, '#e6efb8'), (2.9, 26.6, .4, '#e6efb8'), (-.2, 34.6, .36, '#eef3c0'), (3.6, 29.2, .34, '#eef3c0'), (-3.5, 29.6, .34, '#eef3c0')):
        with k.at(x, .1, z): k.lathe([(r * .62, 0), (r * .86, r * .22), (r * .98, r * .56), (r, r * .92), (r * .92, r * 1.28), (r * .70, r * 1.6), (r * .38, r * 1.8), (.01, r * 1.87)], 'bush' + c, 16 if r > 1 else 9, 0)                  # (two balls as high as a man, clipped; small ones)
    for i in range(22):                                                                       # low leaves and flowers along the railing
        a, b = i * 2 * math.pi / 22, (i + 1) * 2 * math.pi / 22; p, q, u, v = E(a, .93), E(b, .93), E(b, .76), E(a, .76); m = 'blooms' if i % 3 else 'bush#d8e2ac'; h = .34 + .07 * (i % 2)
        k.quad((q[0], .1, q[1]), (p[0], .1, p[1]), (p[0] * .985 + .0015, h, 29.8 + (p[1] - 29.8) * .985), (q[0] * .985 + .0015, h, 29.8 + (q[1] - 29.8) * .985), m, lm=0); k.quad((v[0], .1, v[1]), (u[0], .1, u[1]), (u[0], h - .05, u[1]), (v[0], h - .05, v[1]), m, lm=0)
        k.quad((q[0] * .985 + .0015, h, 29.8 + (q[1] - 29.8) * .985), (p[0] * .985 + .0015, h, 29.8 + (p[1] - 29.8) * .985), (v[0], h - .05, v[1]), (u[0], h - .05, u[1]), m, lm=0)
    I_ = 'mt#23272a'; V = [E(t) for t in np.linspace(0, 2 * math.pi, 17)]; G = [E(t, .97) for t in np.linspace(0, 2 * math.pi, 25)]
    k.add([(.1, .16, 29.8)] + [(x, .14, z) for x, z in G[:-1]], np.tile((0, 1., 0), (25, 1)), [(.1, 29.8)] + G[:-1], [(0, i + 1, (i % 24) or 24) if i else (0, 1, 24) for i in range(24)], 'bush#c4cf9a')
    for (x0, z0_), (x1, z1) in zip(V[:-1], V[1:]):
        l = math.hypot(x1 - x0, z1 - z0_)
        with k.at(x0, 0, z0_, ry=-math.degrees(math.atan2(z1 - z0_, x1 - x0))):
            bar(k, 0, l, 0, .2, .09, 'grey'); k.quad((0, .2, .09), (l, .2, .09), (l, .2, -.09), (0, .2, -.09), 'grey', lm=0); [bar(k, 0, l, y, y + .04, .018, I_) for y in (.3, .92, 1.08)]; stick(k, 0, 0, .045, .2, 1.32, I_); stick(k, 0, 0, .075, 1.32, 1.42, I_, True)
            for x in np.arange(.14, l - .05, .14): bar(k, x - .011, x + .011, .22, 1.24, .008, I_)
    with k.at(0, 0, 25.6): k.box(-.36, .1, -.36, .36, 1.9, .36, 'mt#28423a', lm=0, skip='y'); k.tube([(0, 1.9, 0), (0, 7, 0), (0, 13.2, 0)], .07, 'mt#7f8a84', 7, 0)
    with k.at(0, 0, 29.2):
        for r, a, b in ((1.25, .1, .5), (.95, .5, .8), (.62, .8, 2.35), (.76, 2.35, 2.6), (.64, 2.6, 2.85), (.52, 2.85, 3.1)): k.box(-r, a, -r, r, b, r, 'wash#e6e0d4', lm=6 if b - a > 1 else 0, skip='y')
        with k.at(0, 3.1, 0):
            k.lathe([(.50, 0), (.47, .18), (.37, .55), (.33, 1.05), (.30, 1.45), (.34, 1.75), (.31, 1.95), (.15, 2.1), (.16, 2.22), (.17, 2.38), (.13, 2.5), (.17, 2.62), (.01, 2.6)], 'mt#5f4f39', 16, 0); k.tube([(-.36, 1.25, .16), (-.30, 1.5, .30), (-.13, 1.62, .33)], .09, 'mt#5f4f39', 6, 0)
            with k.at(.22, 1.62, .18): k.lathe([(.10, 0), (.15, .15), (.13, .38), (.07, .44), (.10, .54), (.09, .64), (.01, .69)], 'mt#5f4f39', 8, 0)
            k.tube([(-.28, .35, .36), (-.22, 3.0, .30)], .018, 'mt#5f4f39', 5, 0); k.box(-.40, 2.72, .29, -.05, 2.76, .32, 'mt#5f4f39', lm=0)
def flowers(k):
    """the boxes of flowers that close the square to cars along the street: of white cement, their corners cut"""
    for i, (x, z) in enumerate(((-9.1, 39.6), (-7.0, 39.9), (-5.0, 40.2), (-2.8, 40.5), (-.5, 40.8), (1.6, 41.1), (3.9, 41.4), (6.6, 41.7), (9.2, 42.1))):
        with k.at(x, 0, z, ry=-8 + (i * 37) % 11 - 5):
            c = [(-.72, .20), (-.62, .32), (.62, .32), (.72, .20), (.72, -.20), (.62, -.32), (-.62, -.32), (-.72, -.20)]; Q = 'wash#f4f1ea'
            for (a, b), (e, f) in zip(c, c[1:] + c[:1]): k.quad((a, .06, b), (e, .06, f), (e * 1.06, .74, f * 1.08), (a * 1.06, .74, b * 1.08), Q, lm=12)
            q = [(-.66, .26), (.66, .26), (.66, -.26), (-.66, -.26)]; u = [(-.56, .18), (.56, .18), (.56, -.18), (-.56, -.18)]; m = ('blooms', 'bush#dfe8b4', 'blooms')[i % 3]; h = .98 + .05 * (i % 2)
            for (a, b), (e, f), (g, o), (c_, d) in zip(q, q[1:] + q[:1], u[1:] + u[:1], u): k.quad((a, .68, b), (e, .68, f), (g, h, o), (c_, h, d), m, lm=0)
            k.quad(*[(a, h, b) for a, b in u], m, lm=0)

def one(f, *a, seed=5, lm=12):
    def g(): k = Kit(lm=lm, seed=seed); f(k, *a); return k
    return g
SETS = {'nl': ('nha-tho-lon', one(cathedral, lm=8)), 'nl-hoa': ('nha-tho-lon', one(flowers, lm=8)), 'cb': ('cua-bac', one(cua_bac)), 'cb-lau': ('cua-bac', one(cua_bac_lau)), 'nt': ('nha-tho', one(church, lm=8)), 'bn': ('bot-nuoc', one(bot_nuoc, lm=8)), 'bn-nau': ('bot-nuoc', one(bot_mai, '#8a6656')), 'bn-trang': ('bot-nuoc', one(bot_mai, '#eceeec')), 'bn-kem': ('bot-nuoc', one(bot_mai, '#d9c4a0')),
 'qt': ('den-quan-thanh', one(den_quan_thanh, lm=8)), 'qt-tuong': ('den-quan-thanh', one(den_tuong, lm=6)), 'ls': ('liet-si', one(liet_si, lm=6)), 'qh-cu': ('quoc-hoi', one(hoi_truong, lm=2)), 'qh-xay': ('quoc-hoi', one(quoc_hoi, True, lm=2)), 'qh': ('quoc-hoi', one(quoc_hoi, lm=2))}
if __name__ == '__main__':
    for n, (p, f) in SETS.items(): m = f().done(); print(n, len(m['T']), 'triangles', len(m['P']), 'corners', len(m['charts']), 'charts', 'y', round(float(m['P'][:, 1].min()), 2), round(float(m['P'][:, 1].max()), 2), sorted({q.split('#')[0] for q in m['mats']} - set(M)))
