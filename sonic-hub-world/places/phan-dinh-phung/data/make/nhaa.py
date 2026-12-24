"""The main building: three storeys of ochre lime wash, nineteen bays. Its front to the south (z 0); read off photographs of May 2008 and the all-round picture of 3/6/2021 laid straight (rect.py)"""
from sk import *; from smats import DK, DK2
BAY, N, X0 = 4.3, 19, .78; X1 = X0 + N * BAY; L1, L2, L3, TOP = .39, 5.12, 9.42, 13.62; YR = TOP + .24; ZC, ZP, ZB, ZN = -.5, -3.4, -10.75, -11.2; PT = .35      # corridor's outer and inner faces, the classrooms' far wall
ctr = lambda i: X0 + (i + .5) * BAY
WW = .725; Y2, H2_, Y3, H3_ = 5.98, 2.68, 10.34, 2.68                                                              # half a window's width
FLAGC = (('d24a8a', '2a3f8f', 'c8302a'), ('c8302a', '3fa6c0', '3f9a5a'), ('3f8a8f', 'c8302a', 'e3b52a'), ('d88ab0', 'e3b52a', '2f57b0'), ('c8302a', 'e3c23a', '6a3a8f'), ('6a3a8f', 'c8302a', '3f9a5a'))      # the cloth flags on the piers, three to a holder
R14 = (5, 6); ROOMS = [(1, 2), (3, 4), (5, 6), (7, 8), (10, 11), (12, 13), (14, 15), (16, 17)]
def keystone(k, x, y0, y1, w=.47, d=.2):
    """a white scroll over an arch: three flutes, broader at the top, curled at the head and at the foot"""
    h = y1 - y0
    for s in (-1, 0, 1):
        c = x + s * w * .325; e = .86 if s else 1.; prof = [(0, y0), (d * .50 * e, y0), (d * .62 * e, y0 + h * .05), (d * .50 * e, y0 + h * .12), (d * .46 * e, y0 + h * .2), (d * .74 * e, y0 + h * .62), (d * .92 * e, y0 + h * .82), (d * 1.05 * e, y0 + h * .92), (d * .95 * e, y1), (0, y1)]
        prism(k, prof, c - w * .145 * (1 if s else 1.05), c + w * .145 * (1 if s else 1.05), 'white')
    k.box(x - w * .52, y1 - h * .10, 0, x + w * .52, y1 + .02, d * .86, 'white', skip='z', lm=0)
def ornament(k, x):
    """the white plaster figure between two windows: three square rings under a shell, a tongue down to the lintel; over it the sill of the window above with its band of leaves"""
    T = .07; z = .05
    for a, b in ((-.80, -.28), (.28, .80)): ringbox(k, x + a, 9.14, x + b, 9.62, T, z, 'white')
    ringbox(k, x - .335, 9.12, x + .335, 9.73, T + .01, z + .02, 'white'); k.box(x - .20, 9.60, 0, x + .20, 9.80, .085, 'white', r=.02, skip='z', lm=0)
    for q in np.linspace(-1, 1, 7): a = q * .95; k.tube([(x + math.sin(a) * .06, 9.64, .09), (x + math.sin(a) * .22, 9.66 + math.cos(a) * .19, .085)], [.018, .036], 'white', n=5)
    k.ball(x, 9.655, .09, .055, 'white', 8, 6)
    P = [(-.11, 8.66), (.11, 8.66), (.165, 9.14), (-.165, 9.14)]
    with k.at(x, 0, 0): poly(k, P, [], 'white', .10, lm=0); [k.quad(*q, 'white', lm=0) for q in (((-.11, 8.66, 0), (-.11, 8.66, .10), (-.165, 9.14, .10), (-.165, 9.14, 0)), ((.11, 8.66, .10), (.11, 8.66, 0), (.165, 9.14, 0), (.165, 9.14, .10)), ((-.11, 8.66, 0), (.11, 8.66, 0), (.11, 8.66, .10), (-.11, 8.66, .10)))]
    k.box(x - .84, 9.88, 0, x + .84, 10.14, .055, 'white', skip='z', lm=0); prism(k, [(0, 10.13), (.06, 10.13), (.10, 10.20), (.17, 10.24), (.17, 10.33), (0, 10.33)], x - WW - .20, x + WW + .20, 'white')
    for q in np.linspace(-.55, .55, 9): k.tube([(x + q - .055, 9.95, .058), (x + q, 10.07, .066), (x + q + .055, 9.95, .058)], .014, 'mt#d2cdc0', n=3, caps=False)
def irons(k, w, y, h, z, curls=False):
    """a window's iron rail, painted cream: a picture of it, its hand-rail in the round"""
    pic(k, -w, y, w, y + h, 'railc' if curls else 'railp', z, 0, True); k.box(-w, y + h - .012, z - .024, w, y + h + .022, z + .024, 'mt#cfc4a8', skip='xX', lm=0)
def openwin(k, y, h, deep=.41, top=.78, curls=True, round_=False):
    """a corridor's window: its dark frame stands at the wall's inner face, four louvred lights over a bar, an iron rail half-way out; nothing else between inside and out"""
    z = -deep; t = .11; W = WW; frame(k, -W, y, W, y + h, .10, t, DK, z, True); a = y + h - top; k.box(-W + .10, a, z - t + .02, W - .10, a + .09, z, DK, lm=0); w = (2 * W - .20) / 4
    for i in range(4):
        q = -W + .10 + i * w; hh = top - .19 - (.10 if round_ and i in (0, 3) else 0); pic(k, q, a + .09, q + w, a + .09 + hh, 'glouv', z - .05, 0, True)
        if hh < top - .19: k.box(q, a + .09 + hh, z - .08, q + w, y + h - .10, z - .04, DK, lm=0)
    irons(k, W - .02, y + .05, .50, -.24, curls)
def bracket(k, x):
    """a white bent arm under the eaves"""
    w = .125; prism(k, [(0, 11.38), (.09, 11.36), (.12, 11.42), (.12, 12.0), (.17, 12.45), (.32, 12.90), (.62, 13.26), (1.02, 13.46), (1.30, 13.50), (1.30, TOP), (0, TOP)], x - w, x + w, 'white')
def door2(k, y, h, w=1.36, open_=(0, 0), inner=0, trans=.62):
    """a pair of glazed leaves under a light, in a hole w by h from floor y; open_: how far each leaf stands open into the corridor (degrees)"""
    W = w / 2; frame(k, -W, y, W, y + h, .085, .17, DK, .015, False); k.box(-W + .085, y + h - trans, -.155, W - .085, y + h - trans + .085, .012, DK, lm=0); k.box(-W + .085, y + h - trans + .085, -.10, W - .085, y + h - .085, -.06, DK, lm=0) if False else None
    for a, b in ((-W + .085, 0), (0, W - .085)): pic(k, a, y + h - trans + .085, b, y + h - .085, 'casetop', -.08, 0, True)
    pane(k, -W + .12, y + h - trans + .1, W - .12, y + h - .1, -.08); k.box(-W, y - .002, -PT, W, y + .012, .0, 'mt#6d6258', skip='yxX', lm=0)
    lw = W - .087; lh = h - trans - .02
    for s, a in zip((-1, 1), open_):
        with k.at(s * (W - .085), y + .014, .0 if a else -.06, ry=s * a if s < 0 else a):
            if s < 0: gleaf(k, lw, lh, 'doorleaf', .045, .32)
            else:
                with k.at(0, 0, 0, ry=180): gleaf(k, lw, lh, 'doorleaf', .045, .32)
def classwin(k, y, h, shut=100, case=150, curls=True, inside=True):
    """a classroom's window, seen from outside: louvred shutters without, two narrow leaves to a side that fold on each other; glazed casements within, thrown back on the wall; the rail between them"""
    frame(k, -WW, y, WW, y + h, .08, .12, DK2, -.16, True); k.box(-WW + .08, y + h - .74, -.28, WW - .08, y + h - .665, -.16, DK2, lm=0); w = WW - .08; hh = h - .84; v = w / 2
    for s in (-1, 1):
        op = shut < 170; an = (180 - shut) if 40 < shut < 170 else 96     # folded back in the opening, or shut across it
        with k.at(s * w, y + .08, -.10, ry=an * s if op else 0):
            if s < 0: leaf(k, v, hh, 'slouv', .03, edge=DK2)
            else:
                with k.at(0, 0, 0, ry=180): leaf(k, v, hh, 'slouv', .03, edge=DK2)
            with k.at(-s * v, 0, 0, ry=(-168 if s < 0 else 168) if op else 0):
                if s < 0: leaf(k, v, hh, 'slouv', .03, edge=DK2)
                else:
                    with k.at(0, 0, 0, ry=180): leaf(k, v, hh, 'slouv', .03, edge=DK2)
        if inside:
            with k.at(s * w, y + .08, -.46, ry=case if s < 0 else -case):
                if s < 0: gleaf(k, w, hh, 'casement', .04)
                else:
                    with k.at(0, 0, 0, ry=180): gleaf(k, w, hh, 'casement', .04)
            with k.at(s * w, y + h - .66, -.46, ry=(case - 8) if s < 0 else -(case - 8)):
                if s < 0: gleaf(k, w, .58, 'casetop', .04)
                else:
                    with k.at(0, 0, 0, ry=180): gleaf(k, w, .58, 'casetop', .04)
    if inside: frame(k, -WW, y, WW, y + h, .07, .06, DK2, -.40, True); k.box(-WW + .07, y + h - .74, -.46, WW - .07, y + h - .665, -.40, DK2, lm=0)
    for i in range(4): a = -w + i * v; pic(k, a, y + h - .665, a + v, y + h - .08, 'glouv', -.2, 0, True)
    irons(k, w, y + .08, .50, -.06, curls)
def front(k):
    H1 = [arch(ctr(i) - 1.57, ctr(i) + 1.57, .0 if i in (0, 9) else L1 - .02, 3.60, 4.20) for i in range(N)]; H2 = [rect(ctr(i) - WW, Y2, ctr(i) + WW, Y2 + H2_) for i in range(N)]; H3 = [arch(ctr(i) - WW, ctr(i) + WW, Y3, Y3 + H3_ - .18, Y3 + H3_ + .02, 6) for i in range(N)]
    wall(k, rect(X0, 0, X1, 5.30), H1, 'ochre', .5, 'ochre2', 14, lmr=10); wall(k, rect(X0, 5.30, X1, TOP + .06), H2 + H3, 'ochre', .5, None, 14, lmr=10); poly(k, rect(X0, 9.2, X1, TOP + .06), H3, 'corr', -.5, True, lm=3)
    # the course over the arcade: a ledge on small blocks
    prism(k, [(0, 5.40), (.05, 5.41), (.06, 5.47), (.15, 5.51), (.16, 5.60), (0, 5.64)], X0, X1, 'ochre', 10); k.box(X0, 5.27, 0, X1, 5.30, .055, 'white', skip='z', lm=0)
    for x in np.arange(X0 + .06, X1 - .2, .30): k.box(x, 5.30, 0, x + .235, 5.405, .085, 'white', skip='z', lm=0)
    for i in range(N):
        x = ctr(i); band(k, arcpts(x - BAY / 2 + .02, x + BAY / 2 - .02, 3.94, 4.86, 16), .17, .07, 'white'); band(k, arcpts(x - 1.57, x + 1.57, 3.60, 4.20, 14), .045, .02, 'ochre2', side=1); keystone(k, x, 4.27, 5.10)
        if i not in (0, 9): parapet(k, x)
        with k.at(x, 0, 0): openwin(k, Y2, H2_); prism(k, [(0, Y2 - .27), (.10, Y2 - .27), (.17, Y2 - .20), (.18, Y2 - .02), (0, Y2 - .0)], -WW - .21, WW + .21, 'ochre'); k.box(-WW, Y2 - .02, -.50, WW, Y2, .02, 'ochre', skip='yzxXZ', lm=0)
        with k.at(x, 0, 0): openwin(k, Y3, H3_ - .16, round_=True); k.box(-WW - .20, Y3 - .02, 0, WW + .20, Y3 + .03, .18, 'ochre', skip='z', lm=0)
        # the head of the upper window: a white block at either side, brick on edge over it
        band(k, arcpts(-WW - .14 + x, WW + .14 + x, Y3 + H3_ - .17, Y3 + H3_ + .05, 10), .40, .035, 'brickr', side=1); [k.box(x + s * (WW + .20) - .19, 12.26, 0, x + s * (WW + .20) + .19, 13.12, .045, 'white', skip='z', lm=0) for s in (-1, 1)]
        ornament(k, x)
    for i in range(N + 1):
        x = X0 + i * BAY; a, b = max(X0, x - .575), min(X1, x + .575)
        for y0, y1, d in ((2.96, 3.06, .05), (3.06, 3.20, .10), (3.20, 3.28, .16), (3.28, 3.34, .10)): k.box(a - (d if x > X0 else 0), y0, 0, b + (d if x < X1 else 0), y1, d, 'white', skip='z', lm=0)
        k.box(max(X0, x - .10), 2.70, 0, min(X1, x + .10), 2.96, .07, 'white', skip='z', lm=0)
        k.box(a - .04, 0, 0, b + .04, .80, .07, 'ochre', skip='z', lm=10); prism(k, [(0, .80), (.12, .80), (.13, 1.02), (.06, 1.12), (0, 1.12)], a - .06, b + .06, 'ochre'); k.box(max(X0, x - .11), .60, .07, min(X1, x + .11), 1.24, .15, 'ochre', lm=0); prism(k, [(0, .12), (.18, .12), (.17, .22), (.07, .36), (0, .36)], a - .10, b + .10, 'ochre'); k.solid((a - .05, 0, -.5), (b + .05, 3.2, .12))
        for q in (-.42, .42):
            if X0 < x + q < X1: bracket(k, x + q)
        # red brick laid in a band from window to window under the eaves, two thin courses below it
        l, r = max(X0, x - BAY / 2 + WW + .39), min(X1, x + BAY / 2 - WW - .39)
        for y0, y1 in ((12.72, 13.20), (12.57, 12.63), (12.36, 12.42)): k.box(l, y0, 0, r, y1, .022, 'brickr', skip='z', lm=10 if y1 - y0 > .2 else 0)
    [pipe(k, X0 + i * BAY) for i in (1, 5, 9, 13, 16)]
    # eaves: a white slab, its deep cream lip
    k.box(X0 - 1.2, TOP, -.5, X1 + 1.2, TOP + .08, 1.46, 'ceilw', skip='z', lm=6); k.box(X0 - 1.2, TOP - .05, 1.36, X1 + 1.2, TOP + .32, 1.52, 'cream', lm=8)
def roof(k):
    a, b, f, n = X0 - 1.2, X1 + 1.2, 1.46, ZN - 1.2; zr = (f + n) / 2; yr = YR + (f - zr) * math.tan(math.radians(28)); q = 7.4
    U = lambda *p: p
    for P in ([(a, YR, f), (b, YR, f), (b - q, yr, zr), (a + q, yr, zr)], [(b, YR, n), (a, YR, n), (a + q, yr, zr), (b - q, yr, zr)]): slope(k, P, 'roofA')
    slope(k, [(b, YR, f), (b, YR, n), (b - q, yr, zr)], 'roofA'); slope(k, [(a, YR, n), (a, YR, f), (a + q, yr, zr)], 'roofA')
    for P in ([(a + q, yr, zr), (b - q, yr, zr)], [(a, YR, f), (a + q, yr, zr)], [(b, YR, f), (b - q, yr, zr)], [(a, YR, n), (a + q, yr, zr)], [(b, YR, n), (b - q, yr, zr)]): k.tube([P[0], P[1]], .13, 'mt#8a5a48', n=6)
def slope(k, P, mat, lm=6, two=False):
    """a flat piece of roof, its tiles laid along its lower edge (the first two corners)"""
    P = np.array(P, float); n = nrm(np.cross(P[1] - P[0], P[-1] - P[0])); 
    if n[1] < 0: n = -n; P = P[[1, 0, *range(len(P) - 1, 1, -1)]] if len(P) > 3 else P[[1, 0, 2]]; n = nrm(np.cross(P[1] - P[0], P[-1] - P[0]))
    e = nrm(P[1] - P[0]); f = np.cross(n, e); L = np.stack([(P - P[0]) @ e, (P - P[0]) @ f], 1); T = [[0, i, i + 1] for i in range(1, len(P) - 1)]; k.add(P, np.tile(n, (len(P), 1)), L, T, mat, L, lm)
    if two: k.add(P, np.tile(-n, (len(P), 1)), L, [t[::-1] for t in T], 'ceilw', L, lm)
def back(k, stage='cu'):
    """the north side, toward the school next door"""
    with k.at(0, 0, ZN, ry=180):                                        # (x runs west to the right hand here)
        C = [-ctr(i) for i in range(N)]; H1 = [rect(c - WW, 1.35, c + WW, 3.75) for c in C]; H2 = [rect(c - WW, Y2, c + WW, Y2 + H2_) for c in C]; H3 = [rect(c - WW, Y3, c + WW, Y3 + H3_) for c in C]
        poly(k, rect(-X1, 0, -X0, TOP + .06), H1 + H2 + H3, 'ochre', 0, lm=7); [reveal(k, h, 0, -.45, 'ochre', 6) for h in H2]
        for i, c in enumerate(C):
            with k.at(c, 0, 0):
                near = i in (R14[0] - 1, *R14, R14[1] + 1); classwin(k, Y2, H2_, shut=(100 if i != R14[0] else 82) if near else 176 if i % 3 else 4, curls=near, inside=i in R14 or i in (3, 4, 7, 8)); k.box(-WW - .14, Y2 - .14, 0, WW + .14, Y2 - .01, .1, 'ochre', skip='z', lm=0)
                for y, h in ((1.35, 2.4), (Y3, H3_)): pic(k, -WW, y, 0, y + h, 'dlouv', -.08, 0); pic(k, 0, y, WW, y + h, 'dlouv', -.08, 0)
        prism(k, [(0, 5.42), (.05, 5.43), (.15, 5.55), (.15, 5.60), (0, 5.63)], -X1, -X0, 'ochre', 6); k.box(-X1 - 1.2, TOP, -.5, -X0 + 1.2, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(-X1 - 1.2, TOP - .06, 1.06, -X0 + 1.2, TOP + .26, 1.20, 'white', lm=4)
def ends(k, stage='cu'):
    for x, ry, s in ((X0, -90, -1), (X1, 90, 1)):
        with k.at(x, 0, 0, ry=ry):                                      # west: x runs from north to south to the right hand
            z0, z1 = (ZN, 0) if s < 0 else (0, -ZN); c = (-1.95 if s < 0 else 1.95); W2 = rect(c - .55, Y2, c + .55, Y2 + H2_); W3 = rect(c - .55, Y3, c + .55, Y3 + H3_); D = rect(c - .62, L1, c + .62, 3.1); wn = [rect(q - .55, y, q + .55, y + 2.4) for q in ((-6.2, -9.2) if s < 0 else (6.2, 9.2)) for y in (1.4, 6.35, 10.5)]; cm, ct = ('casement', 'casetop') if s < 0 else ('casedark', 'casedark')
            wall(k, rect(z0, 0, z1, TOP + .06), [W2, W3] + ([D] if s < 0 else []) + (wn if s < 0 else wn), 'ochre', .45, None, 8, lmr=6)
            for y, h in ((Y2, H2_), (Y3, H3_)):
                with k.at(c, 0, 0):
                    frame(k, -.55, y, .55, y + h, .09, .14, DK, -.31); k.box(-.46, y + h - .78, -.44, .46, y + h - .69, -.31, DK, lm=0); [pic(k, a, y + h - .69, a + .23, y + h - .09, 'glouv', -.38, 0, True) for a in (-.46, -.23, 0, .23)]; irons(k, .53, y + .05, .50, -.18, True)
                    if s < 0 and y == Y2:                               # its casements stand open into the corridor
                        for q, an in ((-1, 96), (1, 104)):
                            with k.at(q * .46, y + .10, -.45, ry=an if q < 0 else -an):
                                if q < 0: gleaf(k, .46, h - .90, 'casement', .04)
                                else:
                                    with k.at(0, 0, 0, ry=180): gleaf(k, .46, h - .90, 'casement', .04)
            for q in ((-6.2, -9.2) if s < 0 else (6.2, 9.2)):
                for y in (1.4, 6.35, 10.5): pic(k, q - .55, y, q, y + 2.4, cm, -.30, 0, True); pic(k, q, y, q + .55, y + 2.4, cm, -.30, 0, True); s < 0 and pane(k, q - .5, y + .05, q + .5, y + 2.35, -.30); frame(k, q - .55, y, q + .55, y + 2.4, .07, .08, DK, -.26)
            prism(k, [(0, 5.40), (.05, 5.41), (.15, 5.51), (.16, 5.60), (0, 5.64)], z0, z1, 'ochre', 6); k.box(z0 - 1.2, TOP, -.4, z1 + 1.4, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(z0 - 1.2, TOP - .05, 1.06, z1 + 1.45, TOP + .32, 1.22, 'cream', lm=4)
            if s < 0:
                with k.at(c, 0, -.1): pic(k, -.62, L1, .62, 3.1, 'ringgate', 0, 0, True)
def arcade(k, posters=True):
    """the ground floor's walk: patterned floor, arched glazed doors with rooms behind them, beams"""
    z0, z1 = ZP, ZC; k.panel((X0 + BAY, L1, z1 + .5), (1, 0, 0), (0, 0, -1), X1 - X0 - BAY - .45, z1 + .5 - z0, 'patfl', lm=10, uv0=(0, 0)); C = L2 - .38; k.panel((X0, C, z0), (1, 0, 0), (0, 0, 1), X1 - X0, z1 - z0, 'ceilw', lm=7)
    H = [arch(ctr(i) - 1.28, ctr(i) + 1.28, L1, 2.72, 3.18) for i in range(1, N) if i != 9] + [arch(ctr(9) - 1.35, ctr(9) + 1.35, L1, 2.9, 3.3)]; OP = {2: 1, 5: 1, 6: 3, 8: 1, 11: 1, 12: 2, 14: 1, 15: 3, 17: 1}
    with k.at(0, 0, z0):
        wall(k, rect(X0 + BAY - .15, L1, X1 - .4, C), H, 'ochre2', PT, None, 10, lmr=8)
        for i in range(1, N):
            x = ctr(i)
            if i == 9: continue
            o = OP.get(i, 0)
            for j in range(4):                                          # four leaves: the outer pair stands shut; the middle ones are folded back over them where a class has its door open
                a = x - 1.24 + j * .62; shut = j in (0, 3) or not (o & (1 if j == 1 else 2))
                if shut: pic(k, a, L1 + .02, a + .62, L1 + 2.33, 'archdoor', -.10, 0, True); pane(k, a + .06, L1 + .62, a + .56, L1 + 2.27, -.10)
                else:
                    s = -1 if j == 1 else 1
                    with k.at(x + s * .62, L1 + .02, -.05, ry=-158 if s < 0 else 158):
                        if s < 0: gleaf(k, .60, 2.31, 'archdoor', .04, .26)
                        else:
                            with k.at(0, 0, 0, ry=180): gleaf(k, .60, 2.31, 'archdoor', .04, .26)
            pic(k, x - 1.28, 2.72, x + 1.28, 3.20, 'archtop', -.10, 0, True); pane(k, x - 1.24, 2.74, x + 1.24, 3.17, -.105); band(k, arcpts(x - 1.25, x + 1.25, 2.72, 3.15, 12), .08, .07, DK, -.13); k.box(x - 1.28, 2.67, -.16, x + 1.28, 2.77, -.04, DK, lm=0); [k.box(x + q - .035, L1, -.14, x + q + .035, 2.70, -.05, DK, lm=0) for q in (-1.245, 1.245)]
            k.solid((x - 1.3, L1, -.3), (x + 1.3, 3, .02)) if not o else k.solid((x - 1.3, L1, -.9), (x + 1.3, 3, .02))
        k.solid((X0 + BAY - .15, 0, -PT), (ctr(9) - 1.35, 4, 0)); k.solid((ctr(9) + 1.35, 0, -PT), (X1, 4, 0))
        with k.at(ctr(11) - 1.24, 0, 0): k.box(.17, L1 + 1.50, -.075, .45, L1 + 1.71, -.072, 'pa#efeee8', skip='z', lm=0); pic(k, .17, L1 + 1.50, .45, L1 + 1.71, 'sign18', -.071, 0)
    for r in ROOMS:                                                     # the rooms behind them, bare: pale green wash, seen through their panes
        x0, x1 = X0 + r[0] * BAY + .15, X0 + (r[1] + 1) * BAY - .15; W, D = x1 - x0, z0 - PT - ZB; k.panel((x0, L1, z0 - PT), (1, 0, 0), (0, 0, -1), W, D, 'plank', lm=2); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=1.5)
        for o, u, w in (((x0, L1, z0 - PT), (0, 0, -1), D), ((x1, L1, ZB), (0, 0, 1), D), ((x0, L1, ZB), (1, 0, 0), W)): k.panel(o, u, (0, 1, 0), w, C - L1, 'roomg', lm=2)
        k.box(x1 - .05, L1 + 1.1, -9.0, x1, L1 + 2.35, -5.4, 'boardp', lm=0)
        for zz in (-9.6, -7.9, -6.2): 
            for q in range(4): xx = x0 + 1.1 + q * 1.5; k.box(xx, L1 + .72, zz - .6, xx + .4, L1 + .76, zz + .6, 'pine#d8b98a', lm=0); k.box(xx - .45, L1 + .42, zz - .6, xx - .2, L1 + .45, zz + .6, 'pine#c9a05c', lm=0); [k.box(xx + .17, L1, zz + e, xx + .21, L1 + .72, zz + e + .04, 'me#3a3c3e', lm=0) for e in (-.5, .46)]
    for i in range(1, N): x = X0 + i * BAY; k.box(x - .15, C - .34, z0, x + .15, C, z1, 'ceilw', skip='YzZ', lm=16); k.box(x - .24, L1, z0, x + .24, C, z0 + .10, 'ochre2', skip='zyY', lm=8); k.box(x - .5, L1, z1 - .06, x + .5, C, z1, 'ochre2', skip='ZyY', lm=8)
    hall9(k, z0, C)
def corridor(k, y=L2, full=True):
    """the second floor's: doors on the north side, open windows on the south"""
    z0, z1 = ZP, ZC; C = y + 3.98; a, b = X0 + .42, X1 - .42; lm = 14 if full else 4
    k.panel((a, y, z1 + .02), (1, 0, 0), (0, 0, -1), b - a, z1 + .02 - z0, 'whitefl', lm=lm, uv0=(0, .1)); k.panel((a, C, z0), (1, 0, 0), (0, 0, 1), b - a, z1 - z0, 'ceilw', lm=8 if full else 3)
    H = [rect(ctr(i) - .68, y, ctr(i) + .68, y + 3.06) for i in range(1, N - 1) if i != 9] if full else []
    with k.at(0, 0, z0):
        wall(k, rect(X0 + (BAY - .15 if full else .42), y, X1 - .42, C), H, 'corr', PT, None, 12 if full else 4, lmr=8)
        if not full:
            for i in range(1, N - 1): x = ctr(i); [pic(k, x + q, y, x + q + .62, y + 2.42, 'doordark', .02, 0) for q in (-.62, 0)]; frame(k, x - .70, y, x + .70, y + 3.06, .08, .05, DK, .05, False)
    if not full:
        for i in range(1, N): x = X0 + i * BAY; k.box(x - .13, C - .3, z0, x + .13, C, z1, 'ceilw', skip='Yz', lm=0)
        return
    poly(k, rect(X0, y, X1, C), [rect(ctr(i) - WW, Y2, ctr(i) + WW, Y2 + H2_) for i in range(N)], 'corr', -.5, True, lm=12)      # the inside of the yard's wall: here, where the light is worked out indoors
    # black tiles run round the walk's whole length, and round the floor at the head of the stairs
    B = lambda xa, za, xb, zb: k.box(xa, y - .01, za, xb, y + .002, zb, 'blacks', skip='yxXzZ', lm=lm); e = X0 + BAY + .16; f = b - .35
    for z in (z0 + .30, z1 - .48): B(e, z, f, z + .17)
    B(e, z0 + .47, e + .17, z1 - .48); B(f - .17, z0 + .47, f, z1 - .48); g = X0 + BAY - .52; B(a + .24, z0 + .30, g, z0 + .47); B(a + .24, z1 - .48, g, z1 - .31); B(g - .17, z0 + .47, g, z1 - .48); B(a + .24, z0 + .47, a + .41, z1 - .48)
    for i in range(1, N):
        x = X0 + i * BAY; k.box(x - .13, C - .30, z0, x + .13, C, z1, 'ceilw', skip='YzZ', lm=8); k.box(x - .21, y, z0, x + .21, C - .30, z0 + .085, 'corr', skip='zyY', lm=10); k.box(x - .21, y, z1 - .085, x + .21, C - .30, z1, 'corr', skip='ZyY', lm=10); console(k, x, z0 + .085, 1, C); console(k, x, z1 - .085, -1, C)
        if i < N - 1: k.lathe_at = None; xl = x + BAY / 2; zl = (z0 + z1) / 2; k.cyl((xl, C, zl), (xl, C - .035, zl), .10, 'mt#bdb6a4', n=14); k.cyl((xl, C - .035, zl), (xl, C - .10, zl), .055, 'mt#4f4a40', r1=.075, n=12)
    r = np.random.default_rng(4); h = .64
    for i in range(1, N - 1):                                          # the white foot of both walls, where the ochre stops short of the floor
        x = X0 + i * BAY
        for q, (z, s) in enumerate(((z0 + .004, 1), (z1 - .004, -1))):
            segs = [(x + .21, ctr(i) - .68), (ctr(i) + .68, x + BAY - .21)] if s > 0 and i != 9 else [(x + .21, x + BAY - .21)]
            for u, v in segs:
                f = r.random() * .5; g = f + (v - u) / 8.6; P = ((u, y, z), (v, y, z), (v, y + h, z), (u, y + h, z)) if s > 0 else ((v, y, z), (u, y, z), (u, y + h, z), (v, y + h, z)); k.quad(*P, 'skirt', [(f, 0), (g, 0), (g, 1), (f, 1)], 10)
        for z, s in ((z0 + .089, 1), (z1 - .089, -1)): f = r.random() * .9; P = ((x - .21, y, z), (x + .21, y, z), (x + .21, y + h, z), (x - .21, y + h, z)); k.quad(*(P if s > 0 else (P[1], P[0], P[3], P[2])), 'skirt', [(f, 0), (f + .05, 0), (f + .05, 1), (f, 1)], 10)
    OP = {R14[0]: (168, 165), R14[1]: (172, 118)}
    for i in range(1, N - 1):
        if i == 9: continue
        with k.at(ctr(i), 0, z0):
            o = OP.get(i, [(0, 0), (92, 96), (0, 0), (88, 0), (95, 90)][(i * 7) % 5]); door2(k, y, 3.06, open_=o)
            if not o[0] or not o[1]: k.solid((-.7, y, -.2), (.7, y + 2.6, .02))
    k.solid((X0 + BAY - .15, y, z0 - PT), (ctr(R14[0]) - .66, y + 2.6, z0)); k.solid((ctr(R14[0]) + .66, y, z0 - PT), (ctr(R14[1]) - .66, y + 2.6, z0)); k.solid((ctr(R14[1]) + .66, y, z0 - PT), (X1, y + 2.6, z0)); k.solid((X0, y, z1), (X1, y + 2.6, z1 + .5))
    for x, s in ((X0 + BAY - .15, 1), (X1 - BAY - .15, 1)):              # an arch closes it off at either end
        with k.at(x, 0, 0, ry=-90): wall(k, rect(z0, y, z1, C), [arch(z0 + .32, z1 - .32, y, y + 2.75, y + 3.3, 10)], 'corr', .3, 'corr', 10, lmr=8); k.solid((z0, y, -.3), (z0 + .32, y + 2.6, 0)); k.solid((z1 - .32, y, -.3), (z1, y + 2.6, 0))
    with k.at(ctr(R14[1]), 0, z0): pic(k, -.36, y + 3.12, .36, y + 3.12 + .203, 'sign14', .012, 24)
    # two bins and a broom that stood there; the papers stuck up by a door
    for x, z in ((X0 + 8 * BAY + .5, z1 - .22), (X0 + 14 * BAY - .5, z1 - .22)): bin_(k, x, y, z)
    for i, q in ((3, 1.15), (7, -1.1), (11, 1.2), (13, -1.15)): k.quad((ctr(i) + q - .11, y + 1.55, z0 + .006), (ctr(i) + q + .11, y + 1.55, z0 + .006), (ctr(i) + q + .11, y + 1.86, z0 + .006), (ctr(i) + q - .11, y + 1.86, z0 + .006), 'pa#e6e4dc', lm=0)
def stairs(k):
    """at the west end, between the arch and the gable: up along the west wall, back along the east one"""
    a, b = X0 + .45, X0 + BAY - .15; m = (a + b) / 2; n, w, t = 14, .10, .31; zs = -4.15; ze = zs - (n - 1) * t; h = (L2 - L1) / (2 * n); ym = L1 + n * h; C2 = L2 + 3.98
    k.panel((a, L1, ZC + .5), (1, 0, 0), (0, 0, -1), b - a + .15, ZC + .5 - ZB, 'tile30', lm=10, uv0=(0, 0)); k.panel((a, ym, ze), (1, 0, 0), (0, 0, -1), b - a, ze - ZB, 'tile30', lm=8, uv0=(0, 0)); k.panel((a, ym - .16, ZB), (1, 0, 0), (0, 0, 1), b - a, ze - ZB, 'ceilw', lm=5)
    B = lambda xa, za, xb, zb, y=L1: k.box(xa, y - .01, za, xb, y + .003, zb, 'blacks', skip='yxXzZ', lm=10); B(a + .36, zs + .06, b - .06, zs + .22); B(a + .36, -.72, b - .06, -.56); B(a + .36, zs + .22, a + .52, -.72); B(b - .22, zs + .22, b - .06, -.72)
    B(a + .3, ze - .30, b - .3, ze - .16, ym); B(a + .3, ZB + .22, b - .3, ZB + .36, ym); B(a + .3, ZB + .36, a + .44, ze - .30, ym); B(b - .44, ZB + .36, b - .3, ze - .30, ym)
    for f, (x0, x1, y0, d) in enumerate(((a, m - w, L1, -1), (m + w, b, ym, 1), (a, m - w, L2, -1), (m + w, b, L2 + n * h, 1))):
        if f == 3: continue
        lo = f > 1; e = .30
        for i in range(n):
            z = (zs if d < 0 else ze) + d * i * t; y = y0 + i * h; zb = z + d * (t if i < n - 1 else .02)
            q0, q1 = (z + (.024 if d < 0 else -.024), zb); T4 = [(0, 0), (1, 0), (1, 1), (0, 1)]; L0, L1_ = (x0, x1) if d < 0 else (x1, x0); g = 0 if lo else 14
            k.quad((L0, y + h, q0), (L1_, y + h, q0), (L1_, y + h, q1), (L0, y + h, q1), 'steppic', T4, g); k.quad((L0, y + h - .042, q0), (L1_, y + h - .042, q0), (L1_, y + h, q0), (L0, y + h, q0), 'steppic', [(0, 0), (1, 0), (1, .13), (0, .13)], 0 if lo else 30); k.quad((L0, y, z), (L1_, y, z), (L1_, y + h - .042, z), (L0, y + h - .042, z), 'steppic#cdbfb0', [(0, .3), (1, .3), (1, .75), (0, .75)], g); k.quad((L0, y + h - .042, z), (L1_, y + h - .042, z), (L1_, y + h - .042, q0), (L0, y + h - .042, q0), 'steppic#8f8072', T4, 0)
        # its soffit and its open side
        za, zb = ((zs, ze - .0) if d < 0 else (ze, zs)); P = ((x0, y0 - .22, za), (x1, y0 - .22, za), (x1, y0 + n * h - .22, zb), (x0, y0 + n * h - .22, zb)); k.quad(*(P if d > 0 else P)[::-1] if d < 0 else (P[1], P[0], P[3], P[2])[::-1], 'ceilw', lm=5)
        xs = x1 if x0 < m - .5 else x0; s = 1 if xs == x1 else -1; pts = [(za, y0 - .22), (zb, y0 + n * h - .22)] + [q for i in range(n - 1, -1, -1) for q in (((za + d * i * t), y0 + (i + 1) * h), ((za + d * i * t), y0 + i * h))]
        with k.at(xs, 0, 0, ry=90 if s > 0 else -90): poly(k, [(-z if s > 0 else z, y) for z, y in pts], [], 'ceilw', 0, lm=6)
        # square iron bars, a broad brown rail
        xr = m - w + .03 if xs == x1 else m + w - .03; I = 'mt#1f1b19'
        for i in range(n):
            for q in (.25, .75): z = za + d * (i + q) * t; k.box(xr - .009, y0 + (i + 1) * h, z - .009, xr + .009, y0 + (i + q) * h + .90, z + .009, I, skip='yY', lm=0)
        z2, y2 = za + d * n * t, y0 + n * h; hrail(k, (xr, y0 + .92, za - d * .05), (xr, y2 + .92, z2)); k.box(xr - .02, y0, za - d * .05 - .02, xr + .02, y0 + .90, za - d * .05 + .02, I, lm=0); D = np.array([0, n * h, d * n * t]); 
        for q in (.10, .78): p = np.array([xr, y0 + q + .02, za]); k.tube([tuple(p + D * .04), tuple(p + D * .98)], .010, I, n=4)
    k.tube([(m - w + .03, ym + .92, ze - .0), (m - w + .03, ym + .93, ze - .16), (m, ym + .93, ze - .24), (m + w - .03, ym + .93, ze - .16), (m + w - .03, ym + .92, ze)], .04, 'rail3', n=8)
    # the walls round them
    k.add(*skin((b, L1, ZP), (0, 0, -1), (0, 1, 0), ZP - ZB, C2 - L1, (-1, 0, 0)), 'corr', skin.L, 8)
    H = [rect(-1.95 - .55 - ZN, Y2, -1.95 + .55 - ZN, Y2 + H2_), rect(-1.95 - .62 - ZN, L1, -1.95 + .62 - ZN, 3.1)] + [rect(q - .55 - ZN, y, q + .55 - ZN, y + 2.4) for q in (-6.2, -9.2) for y in (1.4, 6.35)]
    with k.at(X0 + .45, 0, ZN, ry=-90): poly(k, rect(.45, L1, -ZN - .5, C2), H, 'corr', 0, True, 8)
    k.panel((a, L1, ZB), (1, 0, 0), (0, 1, 0), b - a, C2 - L1, 'corr', [(ctr(0) - WW - a, Y2 - L1, ctr(0) + WW - a, Y2 + H2_ - L1)], lm=7); k.panel((a, C2, ZB), (1, 0, 0), (0, 0, 1), b - a, ZP - ZB, 'ceilw', lm=5)
    k.panel((a, L2 - .38, ZP), (1, 0, 0), (0, 0, 1), b - a + .15, ZC - ZP, 'ceilw', lm=6); k.quad((a, L2 - .38, zs), (b, L2 - .38, zs), (b, L2 - .38, ZP), (a, L2 - .38, ZP), 'ceilw', lm=6); k.panel((a, L2, ZP), (1, 0, 0), (0, 0, -1), b - a, ZP - zs, 'whitefl', lm=9, uv0=(0, 0))
    k.quad((a, L2 - .38, zs), (a, L2, zs), (m - w, L2, zs), (m - w, L2 - .38, zs), 'ceilw', lm=0); k.quad((m - w, L2 - .38, zs), (m - w, L2, zs), (b, L2, zs), (b, L2 - .38, zs), 'ceilw', lm=0)
    # old white at the foot of the walls, as upstairs
    for y, S in ((L1, (((a, ZC), (a, zs)), ((b, zs), (b, ZP)))), (L2, (((a, ZC), (a, zs)), ((b, zs), (b, ZP))))):
        for (xa, za), (xb, zb) in S:
            f = .1 + .3 * (y > 1); g = f + abs(zb - za) / 8.6; q = .004 if xa == a else -.004; P = ((xa + q, y, za), (xb + q, y, zb), (xb + q, y + .6, zb), (xa + q, y + .6, za)); k.quad(*P, 'skirt', [(f, 0), (g, 0), (g, 1), (f, 1)], 8)
    # the way on up is shut with a folding gate; so is the hole under the second flight
    c = (a + m - w) / 2; hw = (m - w - a) / 2
    with k.at(c, L2, zs + .12): pic(k, -hw, 0, hw, 2.5, 'foldgate', 0, 0, True); k.box(-hw, 2.5, -.03, hw, 2.57, .03, 'mt#8d8262', lm=0); k.solid((-hw, 0, -.08), (hw, 2.4, .08))
    with k.at((m + w + b) / 2, L1, zs + .02): pic(k, -hw, 0, hw, 1.95, 'foldgate', 0, 0, True); k.box(-hw, 1.95, -.02, hw, 2.0, .02, 'mt#8d8262', lm=0); k.solid((-hw, 0, -.08), (hw, 2.4, .08))
    # the door to the yard's corner: two leaves of iron, open inward; steps down
    with k.at(ctr(0), 0, -.42):
        for s, an in ((-1, 78), (1, 70)):
            with k.at(s * 1.5, L1, 0, ry=an if s < 0 else -an):
                if s < 0: pic(k, 0, 0, 1.45, 2.75, 'ringgate', 0, 0, True)
                else: pic(k, -1.45, 0, 0, 2.75, 'ringgate', 0, 0, True)
    k.box(ctr(0) - 1.55, 2.86 + L1, -.46, ctr(0) + 1.55, 2.94 + L1, -.36, 'mt#b7a56a', lm=0)
    for i, q in enumerate((.36, .72)): k.box(ctr(0) - 1.55, 0, -.1, ctr(0) + 1.55, L1 - .13 * (i + 1), q, 'stept', r=.01, lm=10, skip='yz')
    k.solid((m - w, L1, ze), (m + w, L1 + 1.6, zs)); k.solid((m - w, L2, ze), (m + w, L2 + 1.2, zs)); k.solid((X0, 0, ZN), (X0 + .45, 9, ZC)); k.solid((b, 0, ZB), (b + .3, 9, ZP)); k.solid((X0, 0, ZN), (X0 + BAY, 9, ZB)); k.solid((X0 + .45, L1, ZP - .02), (X0 + .47, L1, ZP))
def skin(o, u, v, W, H, n):
    o, u, v = (np.array(q, float) for q in (o, u, v)); L = np.array([[0, 0], [W, 0], [W, H], [0, H]], float); P = o + L[:, :1] * u + L[:, 1:] * v; T = np.array([[0, 1, 2], [0, 2, 3]]); T = T[:, ::-1] if np.cross(u, v) @ np.array(n, float) < 0 else T; skin.L = L; return P, np.tile(np.array(n, float), (4, 1)), L, T
def shells(k, y=L2):
    """the other classrooms, bare: floor, walls, ceiling, their windows open on the north"""
    C = y + 4.0
    for r in ROOMS:
        if r == R14: continue
        x0, x1 = X0 + r[0] * BAY + .15, X0 + (r[1] + 1) * BAY - .15; W, D = x1 - x0, ZP - PT - ZB; k.panel((x0, y, ZP - PT), (1, 0, 0), (0, 0, -1), W, D, 'plank', lm=3); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=2); k.panel((x0, y, ZP - PT), (0, 0, -1), (0, 1, 0), D, C - y, 'roomw', lm=3); k.panel((x1, y, ZB), (0, 0, 1), (0, 1, 0), D, C - y, 'roomw', lm=3)
        k.panel((x0, y, ZB), (1, 0, 0), (0, 1, 0), W, C - y, 'roomw', [(ctr(i) - WW - x0, Y2 - y, ctr(i) + WW - x0, Y2 + H2_ - y) for i in r], lm=3); k.panel((x1, y, ZP - PT), (-1, 0, 0), (0, 1, 0), W, C - y, 'roomw', [(x1 - ctr(i) - .68, 0, x1 - ctr(i) + .68, 3.06) for i in r[::-1]], lm=3); k.box(x1 - .05, y + 1.1, -9.0, x1, y + 2.35, -5.4, 'boardp', lm=0)
def building(k, stage='cu', inside=True):
    front(k); roof(k); back(k, stage); ends(k, stage)
    if inside: arcade(k); corridor(k); corridor(k, L3, False); stairs(k); shells(k)
def pipe(k, x):
    """a rain pipe down the front, round the course over the arcade and on down beside its pier"""
    m = 'mt#c4a86a'; k.cyl((x, 5.74, .10), (x, 13.58, .10), .055, m, n=9, caps=False); [k.cyl((x, y, .10), (x, y + .07, .10), .068, m, n=9) for y in (7.1, 8.9, 10.7, 12.4)]; k.tube([(x, 5.76, .10), (x, 5.62, .16), (x, 5.52, .24), (x, 5.30, .24), (x, 5.16, .16), (x, 4.10, .13), (x - .08, 3.90, .17), (x - .42, 3.62, .26), (x - .50, 3.40, .27), (x - .50, 1.2, .24), (x - .50, .2, .24)], .05, m, n=8)
def flags3(k, x, y, cols, s=1):
    """three small flags of coloured cloth in a white holder on a pier"""
    with k.at(x, y, .17): 
        poly(k, [(-.10, 0), (.10, 0), (.19, .30), (-.19, .30)], [], 'mt#e9e7e0', .05, lm=0); k.quad((-.19, .30, 0), (-.19, .30, .05), (-.10, 0, .05), (-.10, 0, 0), 'mt#d8d6ce', lm=0); k.quad((.10, 0, 0), (.10, 0, .05), (.19, .30, .05), (.19, .30, 0), 'mt#d8d6ce', lm=0)
        for i, c in enumerate(cols):
            a = (i - 1) * .42 + .04 * s; e = np.array([math.sin(a), math.cos(a)]); L = 1.12; k.cyl((e[0] * .05, .05, .02), (e[0] * L, .05 + e[1] * L, .02 + .05 * i), .008, 'mt#d9d2c0', n=4, caps=False); f = -1 if i == 0 else 1
            G = [[(e[0] * (L - v * .50) + f * u * .13 * (1 - .45 * v) + .025 * math.sin(v * 5 + u * 4 + i), .05 + e[1] * (L - v * .50) - u * (.50 - .22 * v), .02 + .05 * i + .045 * math.sin(u * 4 + v * 4 + i)) for u in np.linspace(0, 1, 5)] for v in np.linspace(0, 1, 5)]; k.net(np.array(G), 'cl#' + c, two=True, lm=0)
def parapet(k, x):
    """between two piers of the arcade: a base of ochre plaster, a course of pierced blocks, a coping of dark red tiles over a yellow beam"""
    a, b = x - 1.57, x + 1.57; k.box(a, 0, -.36, b, .40, -.06, 'ochre', skip='yxX', lm=10); k.box(a, .40, -.14, b, .455, -.02, 'white', skip='xXz', lm=10); k.box(a, .40, -.38, b, .455, -.14, 'ochre2', skip='xXZy', lm=10); [pic(k, a, .455, b, .895, 'lattice', z, 12 if z > -.2 else 9, True) for z in (-.13, -.25)]
    for q in (.840, 2.200): k.box(a + q - .002, .455, -.249, a + q + .10, .895, -.131, 'white', skip='zZyY', lm=0)
    k.box(a, .895, -.13, b, .955, -.05, 'white', skip='xXz', lm=10); k.box(a, .895, -.36, b, 1.0, -.13, 'ochre2', skip='xXZY', lm=12); k.box(a, 1.0, -.40, b, 1.05, .03, 'coping', r=.014, lm=12, grain='x'); k.box(a, .955, -.12, b, 1.0, .015, 'coping', skip='xXzY', lm=0, grain='x'); k.solid((a - .01, 0, -.42), (b + .01, 1.6, .05))
def pane(k, x0, y0, x1, y1, z=0.):
    """old window glass, dusty: seen through, a little white where the light strikes along it"""
    k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'pane', [(0, 0), (1, 0), (1, 1), (0, 1)], 0)
def gleaf(k, w, h, mat, t=.045, low=0., y0=0., edge='mt#2a1b19'):
    """a glazed leaf hung at x 0, reaching to x w: its picture on either face with the panes cut out, glass between them down to `low` of its height"""
    leaf(k, w, h, mat, t, y0, edge); pane(k, .06 * (1 if w > 0 else -1), y0 + h * low, w - .06 * (1 if w > 0 else -1), y0 + h - .06)
def hall9(k, z0, C):
    """behind the entrance: the foot of the third staircase, a bench, the steel gate folded back at either hand"""
    xc = ctr(9); x0, x1 = xc - 1.98, xc + 1.98; k.panel((x0, L1, z0), (1, 0, 0), (0, 0, -1), x1 - x0, z0 - ZB, 'whitefl', lm=6); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), x1 - x0, z0 - ZB, 'ceilw', lm=5)
    k.panel((x0, L1, z0 - PT), (0, 0, -1), (0, 1, 0), z0 - PT - ZB, C - L1, 'ochre2', lm=5); k.panel((x1, L1, ZB), (0, 0, 1), (0, 1, 0), z0 - PT - ZB, C - L1, 'ochre2', lm=5); k.panel((x0, L1, ZB), (1, 0, 0), (0, 1, 0), x1 - x0, C - L1, 'ochre2', lm=5)
    n, t, a, b = 14, .30, xc + .02, x1 - .02; h = (L2 - L1) / (2 * n); zs = -5.6
    for i in range(n): z = zs - i * t; y = L1 + i * h; k.box(a, L1 if i > 9 else y, z - t - .02, b, y + h, z, 'stepb', skip='yz', lm=10)
    [k.box(a - .03, L1 + i * h, zs - i * t - .16, a - .01, L1 + (i + 5.6) * h, zs - i * t - .14, 'mt#1d1a18', skip='yY', lm=0) for i in range(n)]; k.tube([(a - .02, L1 + 5.6 * h, zs - .1), (a - .02, L1 + (n + 5) * h, zs - n * t)], .045, 'rail3', n=7)
    k.box(x0 + .12, L1, -5.3, x0 + .56, L1 + .74, -4.0, 'pine#8a5a34', lm=0); k.solid((x0, L1, -5.4), (x0 + .6, L1 + .8, -3.9)); k.solid((a - .1, 0, ZB), (x1, 3, zs)); k.solid((x0, 0, ZB), (x1, 3, zs - 1.2))
    k.box(xc - .26, L1 + 2.02, z0 - .02, xc + .26, L1 + 2.24, z0 - .005, 'mt#d98aa4', lm=0); pic(k, xc - .26, L1 + 2.02, xc + .26, L1 + 2.24, 'signvp', z0 - .003, 0)
    with k.at(xc, 0, -.30):                                             # the gate of steel tubes in the arch: bars over it, a leaf folded in on either side
        g = 'mt#c9c2ac'; [k.box(q - .02, L1, -.02, q + .02, 3.42, .02, g, lm=0) for q in (-1.53, 1.53)]; k.box(-1.55, 2.47, -.025, 1.55, 2.53, .025, g, lm=0); k.box(-1.57, 3.39, -.04, 1.57, 3.45, .04, 'mt#d8d4c8', lm=0); [k.box(q - .010, 2.53, -.010, q + .010, 3.39, .010, g, skip='yY', lm=0) for q in np.linspace(-1.44, 1.44, 23)]
        for s, an in ((-1, 74), (1, 82)):
            with k.at(s * 1.51, L1, 0, ry=an if s < 0 else -an):
                if s < 0: pic(k, 0, .02, 1.42, 2.08, 'ringgate', 0, 0, True)
                else: pic(k, -1.42, .02, 0, 2.08, 'ringgate', 0, 0, True)
            k.solid((min(s * 1.51, s * 1.05), 0, -1.45), (max(s * 1.51, s * 1.05), 2.4, .05))
    k.solid((x0 - .3, 0, ZB - .2), (x1 + .3, 3, ZB + .15)); k.solid((x0 - .3, 0, ZB), (x0, 3, z0)); k.solid((x1, 0, ZB), (x1 + .3, 3, z0))
def console(k, x, z, s, C, w=.11):
    """the small white bracket where a beam meets a wall (s: which way the beam runs from it)"""
    with k.at(x, 0, z, ry=0 if s > 0 else 180): prism(k, [(0, C - .72), (.05, C - .70), (.07, C - .56), (.13, C - .42), (.26, C - .345), (.30, C - .30), (0, C - .30)], -w, w, 'ceilw')
def bin_(k, x, y, z, c='24507e'):
    with k.at(x, y, z): k.lathe([(1e-3, 0), (.13, 0), (.16, .32), (.168, .33), (.150, .33), (.12, .02), (1e-3, .02)], 'pl#' + c, 16)
def hrail(k, p, q, mat='rail3', w=.05, h=.032):
    """a broad wooden hand-rail from p to q: flat below, rounded over"""
    p, q = np.array(p, float), np.array(q, float); d = nrm(q - p); s = nrm(np.cross(d, [0, 1, 0])); u = np.cross(s, d); O = [(-1, -1), (1, -1), (1.06, -.2), (.86, .62), (.45, .96), (-.45, .96), (-.86, .62), (-1.06, -.2)]; Nn = [(-.7, -.7), (.7, -.7), (1, 0), (.8, .6), (.3, .95), (-.3, .95), (-.8, .6), (-1, 0)]
    m = 8; P = [[p + (q - p) * t + s * a * w + u * b * h for a, b in O] for t in np.linspace(0, 1, m)]; k.ring(P, [[nrm(s * a + u * b) for a, b in Nn] for _ in range(m)], mat, lm=0, flip=True); 
    for c, e in ((P[0], -d), (P[-1], d)): k.add(c, np.tile(e, (8, 1)), np.zeros((8, 2)), [[0, i, i + 1] if e @ d > 0 else [0, i + 1, i] for i in range(1, 7)], mat)
