"""The main building: three storeys of ochre lime wash, nineteen bays. Its front to the south (z 0); read off photographs of May 2008 and the all-round picture of 3/6/2021 laid straight (rect.py)"""
from sk import *; from smats import DK, DK2
BITS = dict(vendpic=(.501, .001, .749, .499), flagcup=(.752, .3145, .9355, .498), signnam=(.751, .2055, .999, .3035), signvpp=(.001, .127, .499, .498), signtc=(.001, .017, .3115, .1235))      # stex3.py, stallbits: the small flat things that lie on one sheet with the stall's
def bitpic(k, x0, y0, x1, y1, what, z=0.):
    """one of them, its light on its corners"""
    u0, v0, u1, v1 = BITS[what]; k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'stallbits', [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], 0)
BAY, N, X0 = 4.3, 19, .78; X1 = X0 + N * BAY; L1, L2, L3, TOP = .39, 5.12, 9.42, 13.62; YR = TOP + .24; ZC, ZP, ZB, ZN = -.5, -3.4, -10.75, -11.2; PT = .35      # corridor's outer and inner faces, the classrooms' far wall
ctr = lambda i: X0 + (i + .5) * BAY
DW, DH = .75, 3.50                                                                                                    # half a classroom door's width, its height with the light over it (the photographs along the corridor, 12/5/2008: its head is level with the windows')
ZG = -4.95                                                                                                           # the folding gate under the stairs' second flight
D0, D0T, W0, ENDW = (2.37, 3.77), 3.25, (-2.65, -1.17, 3.25), (-5.6, -9.2)                                            # the stairs' door to the yard: from, to, its top; the shut lattice in the west wall: from, to (z), its top; the stairs' windows
XN = 3.55                                                                                                         # the middle of the stairs' window on the north: not its bay's (19/5/2008, 08:49, looking up the stairs from the door: it begins where the bay has its middle)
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
def door2(k, y, h, w=2 * DW, open_=(0, 0), inner=0, trans=.70):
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
    H1 = [rect(D0[0], 0, D0[1], D0T)] + [arch(ctr(i) - 1.57, ctr(i) + 1.57, .0 if i == 9 else L1 - .02, 3.60, 4.20) for i in range(1, N)]; H2 = [rect(ctr(i) - WW, Y2, ctr(i) + WW, Y2 + H2_) for i in range(N)]; H3 = [arch(ctr(i) - WW, ctr(i) + WW, Y3, Y3 + H3_ - .18, Y3 + H3_ + .02, 6) for i in range(N)]
    wall(k, rect(X0, 0, X1, 5.30), H1, 'ochre', .5, 'ochre2', 14, lmr=10); wall(k, rect(X0, 5.30, X1, TOP + .06), H2 + H3, 'ochre', .5, None, 14, lmr=10); poly(k, rect(X0, 9.2, X1, TOP + .06), H3, 'corr', -.5, True, lm=3)
    # the course over the arcade: a ledge on small blocks
    prism(k, [(0, 5.40), (.05, 5.41), (.06, 5.47), (.15, 5.51), (.16, 5.60), (0, 5.64)], X0, X1, 'ochre', 10); k.box(X0, 5.27, 0, X1, 5.30, .055, 'white', skip='z', lm=0)
    for x in np.arange(X0 + .06, X1 - .2, .30): k.box(x, 5.30, 0, x + .235, 5.405, .085, 'white', skip='z', lm=0)
    for i in range(N):
        x = ctr(i); band(k, arcpts(x - BAY / 2 + .02, x + BAY / 2 - .02, 3.94, 4.86, 16), .17, .07, 'white'); band(k, arcpts(x - 1.57, x + 1.57, 3.60, 4.20, 14), .045, .02, 'ochre2', side=1); keystone(k, x, 4.27, 5.10)
        if i not in (0, 9): parapet(k, x)
        with k.at(x, 0, 0): openwin(k, Y2, H2_); prism(k, [(0, Y2 - .27), (.10, Y2 - .27), (.17, Y2 - .20), (.18, Y2 - .02), (0, Y2 - .0)], -WW - .21, WW + .21, 'ochre'); k.box(-WW, Y2 - .02, -.50, WW, Y2 + .004, .02, 'ochre', skip='yzxXZ', lm=0)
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
    if not hasattr(k, 'least'):                                          # years of rain: black mould under a few of the sills and down the course below them, most of it by the flagstaffs (12/5/2008, 08:02)
        S = lambda a, b, y1, h, z, u: k.quad((a, y1 - h, z), (b, y1 - h, z), (b, y1, z), (a, y1, z), 'mould', [(u, 1 - h / .75), (u + b - a, 1 - h / .75), (u + b - a, 1), (u, 1)], 9)
        for i, u, h in ((7, 1.45, .46), (6, .1, .24), (2, 2.7, .2), (12, .85, .30), (15, 1.9, .22)): S(ctr(i) - WW - .15, ctr(i) + WW + .15, Y2 - .27, h, .006, u); S(ctr(i) - WW - .19, ctr(i) + WW + .19, Y2 - .03, .16, .186, u + .7)
        for a_, b_, u in ((30.2, 34.9, 1.2), (8.0, 10.2, .2), (53.0, 56.0, 1.6), (66.5, 69.6, .4)): S(a_, b_, 5.645, .20, .166, u)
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
        C = [-ctr(i) if i else -XN for i in range(N)]; H1 = [rect(c - WW, 1.35, c + WW, 3.75) for c in C]; H2 = [rect(c - WW, Y2, c + WW, Y2 + H2_) for c in C]; H3 = [rect(c - WW, Y3, c + WW, Y3 + H3_) for c in C]
        poly(k, rect(-X1, 0, -X0, TOP + .06), H1 + H2 + H3, 'ochre', 0, lm=7); [reveal(k, h, 0, -.45, 'ochre', 6) for h in H2]
        for i, c in enumerate(C):
            with k.at(c, 0, 0):
                near = i in (R14[0] - 1, *R14, R14[1] + 1); classwin(k, Y2, H2_, shut=(100 if i != R14[0] else 82) if near else 176 if i % 3 else 4, curls=near, case=150 if i else 0, inside=i in R14 or i in (0, 3, 4, 7, 8)); k.box(-WW - .14, Y2 - .14, 0, WW + .14, Y2 - .01, .1, 'ochre', skip='z', lm=0)
                for y, h in ((1.35, 2.4), (Y3, H3_)): pic(k, -WW, y, 0, y + h, 'dlouv', -.08, 0); pic(k, 0, y, WW, y + h, 'dlouv', -.08, 0)
        prism(k, [(0, 5.42), (.05, 5.43), (.15, 5.55), (.15, 5.60), (0, 5.63)], -X1, -X0, 'ochre', 6); k.box(-X1 - 1.2, TOP, -.5, -X0 + 1.2, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(-X1 - 1.2, TOP - .06, 1.06, -X0 + 1.2, TOP + .26, 1.20, 'white', lm=4)
def ends(k, stage='cu'):
    for x, ry, s in ((X0, -90, -1), (X1, 90, 1)):
        with k.at(x, 0, 0, ry=ry):                                      # west: x runs from north to south to the right hand
            z0, z1 = (ZN, 0) if s < 0 else (0, -ZN); c = (-1.95 if s < 0 else 1.95); e_ = WW if s < 0 else .55; W2 = rect(c - e_, Y2, c + e_, Y2 + H2_); W3 = rect(c - e_, Y3, c + e_, Y3 + H3_); D = rect(W0[0], L1, W0[1], W0[2]); QE = ENDW if s < 0 else (6.2, 9.2); wn = [rect(q - .55, y, q + .55, y + 2.4) for q in QE for y in (1.4, 6.35, 10.5)]; cm, ct = ('casement', 'casetop') if s < 0 else ('casedark', 'casedark')
            wall(k, rect(z0, 0, z1, TOP + .06), [W2, W3] + ([D] if s < 0 else []) + (wn if s < 0 else wn), 'ochre', .45, None, 8, lmr=6)
            for y, h in ((Y2, H2_), (Y3, H3_)):
                with k.at(c, 0, 0):
                    u = e_ - .09; frame(k, -e_, y, e_, y + h, .09, .14, DK, -.31); k.box(-u, y + h - .78, -.44, u, y + h - .69, -.31, DK, lm=0); [pic(k, a * u / 2, y + h - .69, (a + 1) * u / 2, y + h - .09, 'glouv', -.38, 0, True) for a in (-2, -1, 0, 1)]; irons(k, e_ - .02, y + .05, .50, -.18, True)
                    if s < 0 and y == Y2:                               # its casements stand open into the corridor
                        for q, an in ((-1, 96), (1, 168)):
                            with k.at(q * u, y + .10, -.45, ry=an if q < 0 else -an):
                                if q < 0: gleaf(k, u, h - .90, 'casement', .04)
                                else:
                                    with k.at(0, 0, 0, ry=180): gleaf(k, u, h - .90, 'casement', .04)
            for q in QE:
                for y in (1.4, 6.35, 10.5): pic(k, q - .55, y, q, y + 2.4, cm, -.30, 0, True); pic(k, q, y, q + .55, y + 2.4, cm, -.30, 0, True); s < 0 and pane(k, q - .5, y + .05, q + .5, y + 2.35, -.30); frame(k, q - .55, y, q + .55, y + 2.4, .07, .08, DK, -.26)
            prism(k, [(0, 5.40), (.05, 5.41), (.15, 5.51), (.16, 5.60), (0, 5.64)], z0, z1, 'ochre', 6); k.box(z0 - 1.2, TOP, -.4, z1 + 1.4, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(z0 - 1.2, TOP - .05, 1.06, z1 + 1.45, TOP + .32, 1.22, 'cream', lm=4)
            if s < 0:
                m = (W0[0] + W0[1]) / 2; w = (W0[1] - W0[0]) / 2; [pic(k, a, L1 + .03, a + w, 2.62, 'ringgate#fff6e2', -.44, 0, True) for a in (W0[0], m)]; k.box(W0[0], 2.62, -.48, W0[1], 2.68, -.40, 'mt#a49a78', lm=0); pic(k, W0[0], 2.68, W0[1], W0[2], 'ringtop#fff6e2', -.44, 0, True); k.box(m - .05, 1.42, -.50, m + .05, 1.52, -.45, 'me#8d8f92', lm=0)      # a lattice of two leaves, chained shut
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
    H = [rect(ctr(i) - DW, y, ctr(i) + DW, y + DH) for i in range(1, N - 1) if i != 9] if full else []
    with k.at(0, 0, z0):
        wall(k, rect(X0 + (BAY - .15 if full else .42), y, X1 - .42, C), H, 'corr', PT, None, 12 if full else 4, lmr=8)
        if not full:
            for i in range(1, N - 1): x = ctr(i); [pic(k, x + q, y, x + q + .68, y + 2.80, 'doordark', .02, 0) for q in (-.68, 0)]; frame(k, x - .76, y, x + .76, y + DH, .08, .05, DK, .05, False)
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
        if i in (1, 3, 5, 7, 10, 12, 14, 16): k.lathe_at = None; xl = x + BAY / 2; zl = (z0 + z1) / 2; k.cyl((xl, C, zl), (xl, C - .035, zl), .10, 'mt#bdb6a4', n=14); k.cyl((xl, C - .035, zl), (xl, C - .10, zl), .055, 'mt#4f4a40', r1=.075, n=12)
    r = np.random.default_rng(4); h = .64
    for i in range(1, N - 1):                                          # the white foot of both walls, where the ochre stops short of the floor
        x = X0 + i * BAY
        for q, (z, s) in enumerate(((z0 + .004, 1), (z1 - .004, -1))):
            segs = [(x + .21, ctr(i) - DW), (ctr(i) + DW, x + BAY - .21)] if s > 0 and i != 9 else [(x + .21, x + BAY - .21)]
            for u, v in segs:
                f = r.random() * .5; g = f + (v - u) / 8.6; P = ((u, y, z), (v, y, z), (v, y + h, z), (u, y + h, z)) if s > 0 else ((v, y, z), (u, y, z), (u, y + h, z), (v, y + h, z)); k.quad(*P, 'skirt', [(f, 0), (g, 0), (g, 1), (f, 1)], 10)
        for z, s in ((z0 + .089, 1), (z1 - .089, -1)): f = r.random() * .9; P = ((x - .21, y, z), (x + .21, y, z), (x + .21, y + h, z), (x - .21, y + h, z)); k.quad(*(P if s > 0 else (P[1], P[0], P[3], P[2])), 'skirt', [(f, 0), (f + .05, 0), (f + .05, 1), (f, 1)], 10)
    OP = {1: (0, 0), 2: (0, 0), 3: (0, 93), 4: (0, 86), R14[0]: (168, 165), R14[1]: (172, 118), 7: (91, 95)}      # (how they stood on the morning of 12/5/2008)
    for i in range(1, N - 1):
        if i == 9: continue
        with k.at(ctr(i), 0, z0):
            o = OP.get(i, [(0, 0), (92, 96), (0, 0), (88, 0), (95, 90)][(i * 7) % 5]); door2(k, y, DH, open_=o)
            if not o[0] or not o[1]: k.solid((-.7, y, -.2), (.7, y + 2.6, .02))
    k.solid((X0 + BAY - .15, y, z0 - PT), (ctr(R14[0]) - DW + .02, y + 2.6, z0)); k.solid((ctr(R14[0]) + DW - .02, y, z0 - PT), (ctr(R14[1]) - DW + .02, y + 2.6, z0)); k.solid((ctr(R14[1]) + DW - .02, y, z0 - PT), (X1, y + 2.6, z0)); k.solid((X0, y, z1), (X1, y + 2.6, z1 + .5))
    # three arches cross it, one where the stairs' hall begins, one at the near side of the middle bay, one before the last bay, that one shut with a door of its own shape (12/5 and 19/5/2008: every bay counted along the wall)
    for x, p, ys, yc in ((X0 + BAY - .15, .48, 3.13, 3.40), (X0 + 9 * BAY - .15, .59, 3.03, 3.22), (X1 - BAY - .15, .59, 3.03, 3.22)):
        with k.at(x, 0, 0, ry=-90):
            wall(k, rect(z0, y - .06, z1, C), [arch(z0 + p, z1 - p, y - .03, y + ys, y + yc, 10)], 'corr', .3, 'corr', 10, lmr=8); k.solid((z0, y, -.3), (z0 + p, y + 2.6, 0)); k.solid((z1 - p, y, -.3), (z1, y + 2.6, 0))
            for back in ((0, 1) if p > .5 else ()):                                          # a flat moulding a hand and a half over it, on either face
                with k.at(0 if not back else z0 + z1, 0, 0 if not back else -.3, ry=180 * back): band(k, arcpts(z0 + p - .18, z1 - p + .18, y + 3.19, y + 3.48, 14), .045, .03, 'corr', side=1, lm=0)
    with k.at(X1 - BAY - .15 - .12, 0, (z0 + z1) / 2, ry=-90):           # the door at the far end: two leaves, a bar, a light of four panes under the arch
        w = (z1 - z0) / 2 - p
        for s in (-1, 1):
            with k.at(s * (w - .06), y + .01, 0, ry=0 if s < 0 else 180): gleaf(k, w - .065, 2.56, 'archdoor', .05, .26)
        frame(k, -w, y, w, y + 2.70, .07, .14, DK, .05, False); k.box(-w, y + 2.60, -.09, w, y + 2.72, .06, DK, lm=0); pic(k, -w, y + 2.72, w, y + 3.22, 'archtop', 0, 0, True); pane(k, -w + .05, y + 2.74, w - .05, y + 3.18, -.01); band(k, arcpts(-w, w, y + 3.03, y + 3.22, 12), .07, .10, DK, -.04, side=-1); k.quad((-w, y, -.32), (w, y, -.32), (w, y + 3.25, -.32), (-w, y + 3.25, -.32), 'mt#3a2f28', lm=0); k.solid((-w, y, -.2), (w, y + 2.6, .1))
    with k.at(ctr(R14[1]), 0, z0): pic(k, -.36, y + DH + .05, .36, y + DH + .05 + .203, 'sign14', .012, 24)
    # a low dark bench under the window at the west end (19/5/2008); two bins that stood there; the papers stuck up by a door
    k.box(X0 + .50, y + .31, z0 + .42, X0 + .86, y + .36, z1 - .25, 'pine#4a372c', r=.006, lm=8); [k.box(X0 + .54, y, z, X0 + .82, y + .31, z + .05, 'mt#2c2420', lm=0) for z in (z0 + .55, (z0 + z1) / 2, z1 - .45)]; k.box(X0 + .83, y + .10, z0 + .44, X0 + .85, y + .27, z1 - .27, 'pine#3b2c24', lm=5)
    for x, z in ((21.95, z1 - .29), (70.9, z1 - .30)): bin_(k, x, y, z)
    for i, q in ((3, 1.15), (7, -1.1), (11, 1.2), (13, -1.15)): k.quad((ctr(i) + q - .11, y + 1.55, z0 + .006), (ctr(i) + q + .11, y + 1.55, z0 + .006), (ctr(i) + q + .11, y + 1.86, z0 + .006), (ctr(i) + q - .11, y + 1.86, z0 + .006), 'pa#e6e4dc', lm=0)
def stairs(k):
    """at the west end, between the walled-up arch and the gable: up along the west wall in seventeen steps, back along the east one in sixteen, all of 14.3 by 31 centimetres (the two photographs of 19/5/2008, 08:43, solved together; two flights so made reach the corridor to the centimetre)"""
    a, b = X0 + .45, X0 + BAY - .15; m = (a + b) / 2; w, t = .10, .31; h = (L2 - L1) / 33; zs = -3.08; ym = L1 + 17 * h; ze = zs - 16 * t; C2 = L2 + 3.98
    k.panel((a, L1, ZC), (1, 0, 0), (0, 0, -1), b - a + .15, ZC - ZB, 'tile40', lm=10, uv0=(.256, -.06)); k.panel((a, ym, ze), (1, 0, 0), (0, 0, -1), b - a, ze - ZB, 'tile40', lm=8, uv0=(0, 0)); k.panel((a, ym - .18, ZB), (1, 0, 0), (0, 0, 1), b - a, ze - ZB, 'ceilw', lm=5); k.quad((a, ym - .18, ze), (m - w, ym - .18, ze), (m - w, ym, ze), (a, ym, ze), 'ceilw', lm=0)
    B = lambda xa, za, xb, zb, y=L1: k.box(xa, y - .01, za, xb, y + .003, zb, 'blacks', skip='yxXzZ', lm=10); u, v = a + .344, b - .344 + .15; B(u, -2.96, v, -2.76); B(u, -.956, v, -.756); B(u, -2.76, u + .2, -.956); B(v - .2, -2.76, v, -.956)      # a band of black round the hall's floor
    q, r_ = ze - .34, ZB + .34; B(a + .3, q - .16, b - .3, q, ym); B(a + .3, r_, b - .3, r_ + .16, ym); B(a + .3, r_ + .16, a + .46, q - .16, ym); B(b - .46, r_ + .16, b - .3, q - .16, ym)
    flight(k, a, m - w, L1, zs, -1, 17, h, t, False, 1); flight(k, m + w, b, ym, ze, 1, 16, h, t, False, -1); zu = ZP + .01; flight(k, a, m - w, L2, zu, -1, 15, h, t, True, 1)
    k.tube([(m - w + .03, ym + .95, ze + .02), (m - w + .03, ym + .95, ze - .16), (m, ym + .95, ze - .24), (m + w - .03, ym + .95, ze - .16), (m + w - .03, ym + .95, ze + .02)], .055, 'railt', n=8)
    # the walls round them
    k.add(*skin((b, L1, ZP), (0, 0, -1), (0, 1, 0), ZP - ZB, C2 - L1, (-1, 0, 0)), 'corr', skin.L, 8)
    H = [rect(-1.95 - WW - ZN, Y2, -1.95 + WW - ZN, Y2 + H2_), rect(W0[0] - ZN, L1, W0[1] - ZN, W0[2])] + [rect(q - .55 - ZN, y, q + .55 - ZN, y + 2.4) for q in ENDW for y in (1.4, 6.35)]
    with k.at(X0 + .45, 0, ZN, ry=-90): poly(k, rect(.45, L1, -ZN - .5, C2), H, 'corr', 0, True, 8)
    k.panel((a, L1, ZB), (1, 0, 0), (0, 1, 0), b - a, C2 - L1, 'corr', [(XN - WW - a, Y2 - L1, XN + WW - a, Y2 + H2_ - L1)], lm=7); k.panel((a, C2, ZB), (1, 0, 0), (0, 0, 1), b - a, ZP - ZB, 'ceilw', lm=5)
    k.panel((a, L2 - .38, ZP), (1, 0, 0), (0, 0, 1), b - a + .15, ZC - ZP, 'ceilw', lm=6); k.quad((a, L2 - .38, ZP), (b, L2 - .38, ZP), (b, L2, ZP), (a, L2, ZP), 'ceilw', lm=0)
    with k.at(0, 0, ZC): poly(k, rect(a, L1, b + .15, L2 - .38), [rect(D0[0], L1, D0[1], D0T)], 'corr', 0, True, 9)
    # old white at the foot of the walls
    F = lambda xa, xb, y, za, zb, f: k.quad((xa, y, za), (xb, y, zb), (xb, y + .6, zb), (xa, y + .6, za), 'skirt', [(f, 0), (f + (abs(zb - za) + abs(xb - xa)) / 8.6, 0), (f + (abs(zb - za) + abs(xb - xa)) / 8.6, 1), (f, 1)], 8)
    F(a + .004, a + .004, L2, ZC, ZP, .45)                              # (upstairs only: below, the ochre goes down to the tiles, 19/5/2008)
    for xa, xb, dz in ((1.50, 1.78, .08), (a, 1.50, .18)): k.box(xa, L1, ZC - dz, xb, D0T + .55, ZC, 'corr', skip='zyxY' if xa == a else 'zyxY', lm=9)      # the wall beside the door comes forward in two shallow steps toward the corner
    # the way on up is shut with a folding gate; so is the hole under the second flight, a mesh of squares over that one up to the floor above (19/5/2008, 08:49)
    c = (a + m - w) / 2; hw = (m - w - a) / 2; Y = 'mt#8d8262'
    with k.at(c - hw, L2, zu + .10): folding(k, 2 * hw, 2.44); k.solid((0, 0, -.08), (2 * hw, 2.4, .08))
    # under the second flight it stands 1.9 m behind the first step: a post beside the steps, the gate from it to the wall, squares of wire over it as far as the steps above (19/5/2008, 08:49: its camera solved from the steps; that of 08:43 would show it if it stood any nearer)
    gx, W = 3.21, b - 3.21; top = ym - .22 + (ZG - ze) / t * h - L1
    with k.at(gx, L1, ZG):
        folding(k, W, 2.24); k.box(-.05, 0, -.025, 0, top, .025, Y, lm=0); k.solid((-.12, 0, -.08), (W, 2.4, .08))
        for y in np.arange(2.30 + .163, top, .163): k.tube([(0, y, 0), (W / 2, y, 0), (W, y, 0)], .0045, Y, n=4, caps=False)
        for x in np.arange(.163, W, .163): k.tube([(x, 2.28, .006), (x, (2.28 + top) / 2, .006), (x, top, .006)], .0045, Y, n=4, caps=False)
    for x, y, h_, t_, c_, g_ in ((.16, 0, 1.92, -9, '2b2f2c', .62), (.62, 0, 1.78, -12, '3a2f27', .70), (1.02, 0, 2.02, -8, '27302b', .52)):      # old boards put away behind it, leaning on one another
        with k.at(gx + x, L1, ZG - .34 - x * .22, rx=t_): k.box(0, y, -.02, g_, h_, .02, 'mt#' + c_, lm=7)
    # the window beside the first flight was shut that morning: dark casements nearly level with the wall, louvres closed behind them (19/5/2008, 08:43)
    with k.at(X0 + .45, 0, ENDW[0], ry=90):
        frame(k, -.56, 1.39, .56, 3.81, .07, .09, DK, -.02); pic(k, -.5, 1.45, 0, 3.75, 'dlouv', -.10, 0, True); pic(k, 0, 1.45, .5, 3.75, 'dlouv', -.10, 0, True)
        for s in (-1, 1):
            with k.at(s * .49, 1.46, -.05, ry=0 if s < 0 else 180): gleaf(k, .485, 2.28, 'casement', .04)
    door0(k)
    k.solid((m - w, L1, ze), (m + w, L1 + 1.6, zs)); k.solid((m - w, L2, ze), (m + w, L2 + 1.2, ZP)); k.solid((X0, 0, ZN), (X0 + .45, 9, ZC)); k.solid((b, 0, ZB), (b + .3, 9, ZP)); k.solid((X0, 0, ZN), (X0 + BAY, 9, ZB)); k.solid((X0 + .45, L1, ZP - .02), (X0 + .47, L1, ZP)); k.solid((X0, 0, ZC), (D0[0], 3.2, .12)); k.solid((D0[1], 0, ZC), (X0 + BAY, 3.2, .12))
def skin(o, u, v, W, H, n):
    o, u, v = (np.array(q, float) for q in (o, u, v)); L = np.array([[0, 0], [W, 0], [W, H], [0, H]], float); P = o + L[:, :1] * u + L[:, 1:] * v; T = np.array([[0, 1, 2], [0, 2, 3]]); T = T[:, ::-1] if np.cross(u, v) @ np.array(n, float) < 0 else T; skin.L = L; return P, np.tile(np.array(n, float), (4, 1)), L, T
def shells(k, y=L2):
    """the other classrooms, bare: floor, walls, ceiling, their windows open on the north"""
    C = y + 4.0
    for r in ROOMS:
        if r == R14: continue
        x0, x1 = X0 + r[0] * BAY + .15, X0 + (r[1] + 1) * BAY - .15; W, D = x1 - x0, ZP - PT - ZB; k.panel((x0, y, ZP - PT), (1, 0, 0), (0, 0, -1), W, D, 'plank', lm=3); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), W, D, 'ceilw', lm=2); k.panel((x0, y, ZP - PT), (0, 0, -1), (0, 1, 0), D, C - y, 'roomw', lm=3); k.panel((x1, y, ZB), (0, 0, 1), (0, 1, 0), D, C - y, 'roomw', lm=3)
        k.panel((x0, y, ZB), (1, 0, 0), (0, 1, 0), W, C - y, 'roomw', [(ctr(i) - WW - x0, Y2 - y, ctr(i) + WW - x0, Y2 + H2_ - y) for i in r], lm=3); k.panel((x1, y, ZP - PT), (-1, 0, 0), (0, 1, 0), W, C - y, 'roomw', [(x1 - ctr(i) - DW, 0, x1 - ctr(i) + DW, DH) for i in r[::-1]], lm=3); k.box(x1 - .05, y + 1.1, -9.0, x1, y + 2.35, -5.4, 'boardp', lm=0)
def building(k, stage='cu', inside=True):
    front(k); roof(k); back(k, stage); ends(k, stage)
    if inside: arcade(k); corridor(k); corridor(k, L3, False); stairs(k); shells(k)
def pipe(k, x):
    """a rain pipe down the front, round the course over the arcade and on down beside its pier"""
    m = 'mt#c4a86a'; k.cyl((x, 5.74, .10), (x, 13.58, .10), .055, m, n=9, caps=False); [k.cyl((x, y, .10), (x, y + .07, .10), .068, m, n=9) for y in (7.1, 8.9, 10.7, 12.4)]; k.tube([(x, 5.76, .10), (x, 5.62, .16), (x, 5.52, .24), (x, 5.30, .24), (x, 5.16, .16), (x, 4.10, .13), (x - .08, 3.90, .17), (x - .42, 3.62, .26), (x - .50, 3.40, .27), (x - .50, 1.2, .24), (x - .50, .2, .24)], .05, m, n=8)
def flags3(k, x, y, cols, s=1):
    """three small flags of coloured cloth in a white holder on a pier: they stand up out of it and the cloth hangs down along its pole (12/5/2008, 08:02 and 08:07)"""
    with k.at(x, y, .17):
        k.quad((-.17, -.02, .05), (.13, -.02, .05), (.20, .30, .05), (-.23, .30, .05), 'stallbits', [(.752 + .1835 * u, .3145 + .1835 * v) for u, v in ((.08, 0), (.92, 0), (1, 1), (0, 1))], 0); k.quad((-.23, .30, 0), (-.23, .30, .05), (-.17, -.02, .05), (-.17, -.02, 0), 'mt#d8d6ce', lm=0); k.quad((.13, -.02, 0), (.13, -.02, .05), (.20, .30, .05), (.20, .30, 0), 'mt#d8d6ce', lm=0)
        for i, c in enumerate(cols):
            a = (-.34, .0, .40)[i] + .03 * s; e = np.array([math.sin(a), math.cos(a)]); b = np.array([-.10 + .10 * i, .10]); L = (.98, 1.10, 1.06)[i]; zz = .02 + .045 * i; k.cyl((*b, zz), (*(b + e * L), zz), .008, 'mt#d9d2c0', n=4, caps=False); f = -1 if i == 0 else 1
            G = []
            for v in np.linspace(0, 1, 8):                                # down the pole: narrow at the tip, broad and folded lower down, its free corner lowest
                w = (.05 + .20 * v ** .8) * (1 - .25 * max(0, v - .8) / .2); q = b + e * (L * (1 - .60 * v)); G.append([(q[0] + f * w * u + .012 * math.sin(v * 7 + i), q[1] - .10 * u * v - .02 * math.cos(u * 9) * v, zz + .012 + .035 * math.sin(u * 7.5 + i * 2 + v * 1.4) * (.3 + v)) for u in np.linspace(0, 1, 9)])
            k.net(np.array(G), 'cl#' + c, two=True, lm=0)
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
    xc = ctr(9); x0, x1 = xc - 1.98, xc + 1.98; k.panel((x0, L1 + (0 if hasattr(k, 'least') else .002), z0), (1, 0, 0), (0, 0, -1), x1 - x0, z0 - ZB, 'whitefl', lm=6); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), x1 - x0, z0 - ZB, 'ceilw', lm=5)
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
def hallface(k):
    """the wall round the entrance's arch as one sees it from the hall behind it. Laid down with what stands about the yard (sets.py: xua, moi): the main building's own shapes have its face to the arcade only"""
    xc = ctr(9); poly(k, rect(xc - 1.98, L1 - .05, xc + 1.98, L2 - .38), [arch(xc - 1.35, xc + 1.35, L1, 2.9, 3.3)], 'ochre2', ZP - PT, True, lm=7)
def console(k, x, z, s, C, w=.11):
    """the small white bracket where a beam meets a wall (s: which way the beam runs from it)"""
    with k.at(x, 0, z, ry=0 if s > 0 else 180): prism(k, [(0, C - .72), (.05, C - .70), (.07, C - .56), (.13, C - .42), (.26, C - .345), (.30, C - .30), (0, C - .30)], -w, w, 'ceilw')
def bin_(k, x, y, z, c='24507e'):
    with k.at(x, y, z): k.lathe([(1e-3, 0), (.13, 0), (.16, .32), (.168, .33), (.150, .33), (.12, .02), (1e-3, .02)], 'pl#' + c, 16)
def folding(k, W, H, y0=0., rows=((-.24, -.62), (-.94, -1.32), (-1.64, -2.02))):
    """a folding gate of thin steel, W wide and H high: channels eleven centimetres apart between a bar above and one below, crossed two and two by flat links, one way before them and the other way behind (19/5/2008). rows: from where to where under its top the links run"""
    n = max(4, round(W / .109)); c = W / n; Y = 'mt#a89668'
    for i in range(n + 1): x = i * c; k.box(x - .009, y0 + .04, -.008, x + .009, y0 + H, .008, Y, skip='yY', lm=0)
    for a, b in rows:
        m = (a + b) / 2
        for u, v in ((a, m), (m, b)):
            if y0 + H + v < y0 + .05: continue
            for i in range(n):
                for z, (p, q) in ((.011, (i, i + 1)), (-.011, (i + 1, i))): A, B = np.array([p * c, y0 + H + v, z]), np.array([q * c, y0 + H + u, z]); e = nrm(B - A); f = np.array([-e[1], e[0], 0]) * .0065; Q = [A - f, B - f, B + f, A + f]; Q = Q if np.cross(Q[1] - Q[0], Q[3] - Q[0])[2] > 0 else Q[::-1]; k.quad(*[tuple(t) for t in Q], Y, lm=0, two=True)
    k.box(0, y0 + H, -.022, W, y0 + H + .06, .022, Y, lm=0); k.box(0, y0 + .012, -.014, W, y0 + .045, .014, Y, lm=0)
def srail(k, p, q, mat='railt'):
    """the stairs' rail: a heavy moulding of ground stone, twelve centimetres broad, a low ridge along its top (19/5/2008)"""
    p, q = np.array(p, float), np.array(q, float); d = nrm(q - p); s = nrm(np.cross(d, [0, 1, 0])); u = np.cross(s, d); O = [(-.060, -.050), (.060, -.050), (.060, .022), (.052, .034), (.040, .036), (.036, .050), (.022, .058), (-.022, .058), (-.036, .050), (-.040, .036), (-.052, .034), (-.060, .022)]
    m = 8; R = [[p + (q - p) * t + s * a + u * b for a, b in O] for t in np.linspace(0, 1, m)]; n = len(O)
    for i in range(n):                                                   # each face with its own two edges: the mouldings stay sharp
        a, b = O[i], O[(i + 1) % n]; e = np.array([b[0] - a[0], b[1] - a[1]]); nn = nrm(s * e[1] - u * e[0]); V = np.array([[r[i], r[(i + 1) % n]] for r in R]); L = np.array([[[t * np.linalg.norm(q - p), 0], [t * np.linalg.norm(q - p), np.hypot(*e)]] for t in np.linspace(0, 1, m)]).reshape(-1, 2) + [0, i * .13]; T = [x for j in range(m - 1) for x in ([2 * j, 2 * j + 2, 2 * j + 3], [2 * j, 2 * j + 3, 2 * j + 1])]; V = V.reshape(-1, 3); c = np.cross(V[2] - V[0], V[3] - V[0]); k.add(V, np.tile(nn, (2 * m, 1)), L, T if c @ nn > 0 else [t[::-1] for t in T], mat)
    for r, e in ((R[0], -d), (R[-1], d)):
        P = np.array(r); T = [[0, i, i + 1] for i in range(1, n - 1)]; c = np.cross(P[1] - P[0], P[2] - P[0]); k.add(P, np.tile(e, (n, 1)), np.array(O), T if c @ e > 0 else [t[::-1] for t in T], mat)
def hrail(k, p, q, mat='rail3', w=.05, h=.032):
    """a broad wooden hand-rail from p to q: flat below, rounded over"""
    p, q = np.array(p, float), np.array(q, float); d = nrm(q - p); s = nrm(np.cross(d, [0, 1, 0])); u = np.cross(s, d); O = [(-1, -1), (1, -1), (1.06, -.2), (.86, .62), (.45, .96), (-.45, .96), (-.86, .62), (-1.06, -.2)]; Nn = [(-.7, -.7), (.7, -.7), (1, 0), (.8, .6), (.3, .95), (-.3, .95), (-.8, .6), (-1, 0)]
    m = 8; P = [[p + (q - p) * t + s * a * w + u * b * h for a, b in O] for t in np.linspace(0, 1, m)]; k.ring(P, [[nrm(s * a + u * b) for a, b in Nn] for _ in range(m)], mat, lm=0, flip=True); 
    for c, e in ((P[0], -d), (P[-1], d)): k.add(c, np.tile(e, (8, 1)), np.zeros((8, 2)), [[0, i, i + 1] if e @ d > 0 else [0, i + 1, i] for i in range(1, 7)], mat)
def door0(k):
    """the door from the stairs' foot into the yard's corner, in the arch at the west end that was walled up round it: two leaves of iron rings swung back on the walls, an iron lattice over the bar (measured from the photographs down the stairs, whose floor is laid in tiles of forty centimetres)"""
    x0, x1 = D0; m = (x0 + x1) / 2; w = (x1 - x0) / 2 + .03
    k.box(x0, 2.66, -.52, x1, 2.72, -.44, 'mt#8d8262', lm=0); pic(k, x0, 2.72, x1, D0T, 'ringtop', -.48, 0, True)
    for x, a in ((x0, 133), (x1, 54)):                                  # the west leaf lies 133 degrees open, the east one 126
        with k.at(x, L1, -.50, ry=a): pic(k, 0, .03, w, 2.27, 'ringgate', 0, 0, True)
    k.box(x0, L1 - .13, -.5, x1, L1 + .004, .03, 'terrapink', r=.01, lm=10, skip='yz')
    for i, q in enumerate((.34, .66)): k.box(x0 - .16, 0, -.02, x1 + .16, L1 - .13 * (i + 1), q, 'stept', r=.01, lm=10, skip='yz')
def flight(k, x0, x1, y0, z0, d, n, h, t, lo, hand=1):
    """one flight of steps in three pieces of terrazzo, dark in the middle and pale at either side, from (y0, z0) up along z by d; its soffit, its open side, bars and a broad brown rail"""
    e = z0 + d * (n - 1) * t; T4 = [(0, 0), (1, 0), (1, 1), (0, 1)]; g = 0 if lo else 14; s_ = hand; low = abs(y0 - L1) < .01; A, B = (x0, x1) if d < 0 else (x1, x0)
    for i in range(n):
        z = z0 + d * i * t; y = y0 + i * h; zb = z + d * (t if i < n - 1 else .02); q0, q1 = z - d * .024, zb
        if low and not i: k.box(x1 if s_ > 0 else x0 - .10, y, min(q0, q1), x1 + .10 if s_ > 0 else x0, y + h - .001, max(q0, q1), 'stepb', skip='y', lm=0)      # the first of them runs out under the newel
        k.quad((A, y + h, q0), (B, y + h, q0), (B, y + h, q1), (A, y + h, q1), 'steppic', T4, g); k.quad((A, y + h - .042, q0), (B, y + h - .042, q0), (B, y + h, q0), (A, y + h, q0), 'steppic', [(0, 0), (1, 0), (1, .13), (0, .13)], 0 if lo else 30); k.quad((A, y, z), (B, y, z), (B, y + h - .042, z), (A, y + h - .042, z), 'steppic#cdbfb0', [(0, .3), (1, .3), (1, .75), (0, .75)], g); k.quad((A, y + h - .042, z), (B, y + h - .042, z), (B, y + h - .042, q0), (A, y + h - .042, q0), 'steppic#8f8072', T4, 0)
    P = np.array([(x0, y0 - .20, z0), (x1, y0 - .20, z0), (x1, y0 + (n - 1) * h - .20, e), (x0, y0 + (n - 1) * h - .20, e)], float); nn = np.cross(P[1] - P[0], P[3] - P[0]); k.quad(*[tuple(p) for p in (P if nn[1] < 0 else P[::-1])], 'ceilw', lm=5)
    s = hand; xs = x1 if s > 0 else x0; pts = [(z0, y0 - .20), (e, y0 + (n - 1) * h - .20), (e + d * .02, y0 + n * h)] + [q for i in range(n - 1, -1, -1) for q in ((z0 + d * i * t, y0 + (i + 1) * h), (z0 + d * i * t, y0 + i * h))]
    with k.at(xs, 0, 0, ry=90 if s > 0 else -90): poly(k, [(-z if s > 0 else z, y) for z, y in pts], [], 'ceilw', 0, lm=6)
    xr = xs + s * .03; I, J = 'mt#1f1b19', 'mt#2c4a63'                  # square iron bars, two to a step, a flat one along their feet and one below the hand
    for i in range(n - 1):                                              # two to a step up to a flat bar a hand and a half under the rail, every third on to the rail itself
        for j, q in enumerate((.25, .75)): z = z0 + d * (i + q) * t; k.box(xr - .008, y0 + (i + 1) * h - .06, z - .008, xr + .008, y0 + (i + q) * h + (.92 if (2 * i + j) % 3 == 2 else .70), z + .008, I, skip='yY', lm=0)
    y2 = y0 + (n - 1) * h; srail(k, (xr, y0 + .945, z0 - d * .08), (xr, y2 + .955, e)); k.cyl((xr, y0 + h, z0 + d * .15), (xr, y0 + .97, z0 + d * .15), .024, J, n=10, caps=False); k.box(xr - .009, y0 + (h if low else 0), z0 - d * .06 - .009, xr + .009, y0 + .92, z0 - d * .06 + .009, I, lm=0); D = np.array([0, (n - 1) * h, d * (n - 1) * t])
    for q, r in ((.13, .009), (.71, .013)): p = np.array([xr, y0 + q, z0 - d * .06]); D_ = D * (1 + .06 / abs(D[2])); k.tube([tuple(p + D_ * (.03 if q < .5 else 0)), tuple(p + D_ * .5), tuple(p + D_ * .99)], r, I, n=4)
    return e
def hallup(k):
    """the head of the stairs on the second floor: its window has casements, standing open inward, louvred shutters outside; the white foot of its wall, the mark that hands and shoulders left in the corner (12/5/2008)"""
    y = L2; x0, x1 = ctr(0) - WW, ctr(0) + WW; a, b = X0 + .45, X0 + BAY - .15; h = H2_ - .90
    for s, x, an in ((-1, x0 + .09, 82), (1, x1 - .09, 76)):
        with k.at(x, Y2 + .10, ZC - .03, ry=an if s < 0 else 180 - an): gleaf(k, WW - .10, h, 'casement', .04)
        with k.at(x, Y2 + .08, -.12, ry=-118 if s < 0 else -62): pic(k, 0, 0, WW - .08, h, 'plouv', 0, 0, True)
    for u, v, f in ((a, x0, .15), (x1, b, .52), (x0, x1, .30)):         # (seen from inside: x runs west to the right hand)
        g = f + (v - u) / 8.6; H = .62 if u != x0 else .48; k.quad((v, y, ZC - .004), (u, y, ZC - .004), (u, y + H, ZC - .004), (v, y + H, ZC - .004), 'skirt', [(f, 0), (g, 0), (g, H / .64), (f, H / .64)], 10)
    k.quad((b - .02, y + .42, ZC - .006), (b - .30, y + .42, ZC - .006), (b - .30, y + 1.42, ZC - .006), (b - .02, y + 1.42, ZC - .006), 'stain', [(0, 0), (1, 0), (1, 1), (0, 1)], 0)
