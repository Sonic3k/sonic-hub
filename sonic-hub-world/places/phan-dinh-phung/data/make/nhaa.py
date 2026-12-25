"""The main building: three storeys of ochre lime wash, nineteen bays. Its front to the south (z 0); read off photographs of May 2008 and the all-round picture of 3/6/2021 laid straight (rect.py)"""
from sk import *; from smats import DK, DK2
BAY, N, X0 = 4.3, 19, .78; X1 = X0 + N * BAY; L1, L2, L3, TOP = .39, 5.12, 9.42, 13.62; YR = TOP + .24; ZC, ZP, ZB, ZN = -.5, -3.4, -10.75, -11.2; PT = .35      # corridor's outer and inner faces, the classrooms' far wall
ctr = lambda i: X0 + (i + .5) * BAY
WW = .725; Y2, H2_, Y3, H3_ = 5.98, 2.68, 10.34, 2.68                                                              # half a window's width
R14 = (5, 6); ROOMS = [(1, 2), (3, 4), (5, 6), (7, 8), (10, 11), (12, 13), (14, 15), (16, 17)]
def keystone(k, x, y0, y1, w=.36, d=.2):
    """a white scroll over an arch"""
    prof = [(0, y0), (d * .55, y0 + .02), (d * .8, y0 + (y1 - y0) * .35), (d, y1 - .12), (d * .9, y1), (0, y1)]
    for s in (-1, 0, 1): prism(k, [(z * (1 if s else .82), y) for z, y in prof], x + s * w * .33 - w * .15, x + s * w * .33 + w * .15, 'white')
def ornament(k, x):
    """the white plaster figure between two windows"""
    y = 8.78; ringbox(k, x - .74, y + .22, x - .24, y + .62, .075, .05, 'white'); ringbox(k, x + .24, y + .22, x + .74, y + .62, .075, .05, 'white'); ringbox(k, x - .29, y + .18, x + .29, y + .82, .08, .065, 'white'); prism(k, [(0, y - .10), (.10, y - .08), (.10, y + .42), (0, y + .44)], x - .13, x + .13, 'white'); k.box(x - .72, 9.84, 0, x + .72, 10.10, .045, 'white', skip='z', lm=0)
    for q in np.linspace(-.62, .62, 9): k.box(x + q - .03, 9.88, .045, x + q + .03, 10.06, .06, 'white', skip='zyY', lm=0)
def irons(k, w, y, h, z, curls=False):
    """a window's iron rail: a picture of it, its pipe in the round"""
    pic(k, -w, y, w, y + h, 'railc' if curls else 'railp', z, 0, True); k.box(-w, y + h - .012, z - .02, w, y + h + .024, z + .02, 'mt#6d5f4c', skip='xX', lm=0)
def openwin(k, y, h, deep=.14, top=.78, curls=False):
    """a corridor's window: a dark frame, louvres over a bar, an iron rail; nothing else between inside and out"""
    frame(k, -WW, y, WW, y + h, .085, .10, DK, -deep, True); k.box(-WW + .085, y + h - top, -deep - .10, WW - .085, y + h - top + .075, -deep, DK, lm=0)
    for i in range(4): a = -WW + .085 + i * (2 * WW - .17) / 4; b = a + (2 * WW - .17) / 4; pic(k, a, y + h - top + .075, b, y + h - .085, 'dlouv', -deep - .04, 0, True, ((.12, .54), (.88, .54), (.88, .93), (.12, .93)))
    irons(k, WW - .085, y + .10, .72, -deep - .05, curls)
def bracket(k, x):
    """a white bent arm under the eaves"""
    prism(k, [(0, 11.55), (.10, 11.53), (.13, 12.1), (.24, 12.7), (.50, 13.2), (1.02, 13.5), (1.40, TOP), (0, TOP)], x - .095, x + .095, 'white')
def door2(k, y, h, w=1.36, open_=(0, 0), inner=0, trans=.62):
    """a pair of glazed leaves under a light, in a hole w by h from floor y; open_: how far each leaf stands open into the corridor (degrees)"""
    W = w / 2; frame(k, -W, y, W, y + h, .07, .14, DK, -.04, False); k.box(-W + .07, y + h - trans, -.16, W - .07, y + h - trans + .07, -.04, DK, lm=0)
    for a, b in ((-W + .07, 0), (0, W - .07)): pic(k, a, y + h - trans + .07, b, y + h - .07, 'casetop', -.09, 0, True)
    lw = W - .072; lh = h - trans - .02
    for s, a in zip((-1, 1), open_):
        with k.at(s * (W - .07), y + .012, -.03 + (.03 if a else -.05), ry=s * a if s < 0 else a): 
            if s < 0: leaf(k, lw, lh, 'doorleaf', .045)
            else:
                with k.at(0, 0, 0, ry=180): leaf(k, lw, lh, 'doorleaf', .045)
def classwin(k, y, h, shut=100, case=95, curls=True, inside=True):
    """a classroom's window, seen from outside: louvred shutters without, glazed casements within"""
    frame(k, -WW, y, WW, y + h, .08, .12, DK2, -.16, True); k.box(-WW + .08, y + h - .74, -.28, WW - .08, y + h - .665, -.16, DK2, lm=0); w = WW - .08
    for s in (-1, 1):
        with k.at(s * w, y + .08, -.10, ry=(180 - shut) * s if s > 0 else -(180 - shut)):
            if s < 0: leaf(k, w, h - .84, 'dlouv', .04, edge=DK2)
            else:
                with k.at(0, 0, 0, ry=180): leaf(k, w, h - .84, 'dlouv', .04, edge=DK2)
        if inside:
            with k.at(s * w, y + .08, -.30, ry=case if s < 0 else -case):
                if s < 0: leaf(k, w, h - .84, 'casement', .04)
                else:
                    with k.at(0, 0, 0, ry=180): leaf(k, w, h - .84, 'casement', .04)
            with k.at(s * w, y + h - .66, -.30, ry=(case + 8) if s < 0 else -(case + 8)):
                if s < 0: leaf(k, w, .58, 'casetop', .04)
                else:
                    with k.at(0, 0, 0, ry=180): leaf(k, w, .58, 'casetop', .04)
    for i in range(4): a = -w + i * w / 2; pic(k, a, y + h - .665, a + w / 2, y + h - .08, 'dlouv', -.2, 0, True, ((.12, .54), (.88, .54), (.88, .93), (.12, .93)))
    irons(k, w, y + .16, .72, -.06, curls)
def front(k):
    H1 = [arch(ctr(i) - 1.55, ctr(i) + 1.55, .0 if i in (0, 9) else L1 - .02, 3.34, 3.98) for i in range(N)]; H2 = [rect(ctr(i) - WW, Y2, ctr(i) + WW, Y2 + H2_) for i in range(N)]; H3 = [arch(ctr(i) - WW, ctr(i) + WW, Y3, Y3 + H3_ - .18, Y3 + H3_ + .02, 6) for i in range(N)]
    wall(k, rect(X0, 0, X1, 5.30), H1, 'ochre', .5, 'ochre2', 14, lmr=10); wall(k, rect(X0, 5.30, X1, TOP + .06), H2 + H3, 'ochre', .5, None, 14, lmr=10); poly(k, rect(X0, 9.2, X1, TOP + .06), H3, 'corr', -.5, True, lm=3)
    # the course over the arcade: a ledge on small blocks
    prism(k, [(0, 5.42), (.05, 5.43), (.06, 5.49), (.15, 5.53), (.16, 5.60), (0, 5.63)], X0, X1, 'white', 10); 
    for x in np.arange(X0 + .12, X1 - .1, .285): k.box(x, 5.30, 0, x + .15, 5.415, .085, 'white', skip='z', lm=0)
    for i in range(N):
        x = ctr(i); band(k, arcpts(x - BAY / 2 + .02, x + BAY / 2 - .02, 4.00, 4.80, 14), .20, .07, 'white'); band(k, arcpts(x - 1.55, x + 1.55, 3.34, 3.98, 12), .045, .02, 'ochre2', side=1); keystone(k, x, 4.36, 5.12)
        if i not in (0, 9):                                             # the parapet between the piers
            k.box(x - 1.55, L1 - .02, -.36, x + 1.55, L1 + .06, -.08, 'ochre', lm=10); pic(k, x - 1.55, L1 + .06, x + 1.55, .90, 'lattice', -.10, 10, True); pic(k, x - 1.55, L1 + .06, x + 1.55, .90, 'lattice', -.24, 10, True); k.box(x - 1.55, .90, -.40, x + 1.55, 1.03, .04, 'terrazzo', r=.012, lm=10); k.solid((x - 1.56, 0, -.42), (x + 1.56, 1.6, .05))
        for y, h in ((Y2, H2_),):
            with k.at(x, 0, 0): openwin(k, y, h, curls=True); k.box(-WW - .16, y - .14, 0, WW + .16, y - .02, .13, 'ochre', skip='z', lm=0)
        with k.at(x, 0, 0): openwin(k, Y3, H3_ - .16, top=.66); k.box(-WW - .14, Y3 - .15, 0, WW + .14, Y3 - .02, .13, 'white', skip='z', lm=0); band(k, arcpts(-WW - .1, WW + .1, Y3 + H3_ - .15, Y3 + H3_ + .06, 8), .24, .03, 'brickr', side=1)
        ornament(k, x)
    for i in range(N + 1):
        x = X0 + i * BAY; a, b = max(X0, x - .60), min(X1, x + .60)
        for y0, y1, d in ((2.96, 3.06, .05), (3.06, 3.20, .10), (3.20, 3.28, .16), (3.28, 3.34, .10)): k.box(a - (d if x > X0 else 0), y0, 0, b + (d if x < X1 else 0), y1, d, 'white', skip='z', lm=0)
        k.box(max(X0, x - .16), 2.84, 0, min(X1, x + .16), 2.96, .07, 'white', skip='z', lm=0)
        k.box(a - .04, 0, 0, b + .04, .99, .07, 'ochre', skip='z', lm=10); k.box(a - .07, .99, 0, b + .07, 1.07, .11, 'ochre', skip='z', lm=0); k.box(a - .06, 0, 0, b + .06, .16, .12, 'ochre', skip='z', lm=8); k.box(max(X0, x - .30), .58, .07, min(X1, x + .30), .68, .11, 'ochre', lm=0); k.box(max(X0, x - .11), .44, .07, min(X1, x + .11), .80, .11, 'ochre', lm=0); k.solid((a - .05, 0, -.5), (b + .05, 3.2, .12))
        for q in (-.42, .42):
            if X0 < x + q < X1: bracket(k, x + q)
        # red brick laid in two lines from window to window under the eaves
        l, r = max(X0, x - BAY / 2 + WW + .1), min(X1, x + BAY / 2 - WW - .1)
        for y0, y1 in ((12.44, 12.62), (12.82, 13.02)): k.box(l, y0, 0, r, y1, .022, 'brickr', skip='z', lm=10)
    # rain pipes
    for i in (4, 10, 15): x = X0 + i * BAY + (.62 if i != 10 else -.62); k.cyl((x, 5.72, .09), (x, 13.6, .09), .055, 'mt#b9954a', n=8, caps=False); k.tube([(x, 5.72, .09), (x + .02, 5.56, .24), (x + .16, 5.2, .24), (x + .30, 4.8, .14), (x + .30, 1.1, .16)], .05, 'mt#c9a455', n=7)
    # eaves: a white slab, its lip
    k.box(X0 - 1.2, TOP, -.5, X1 + 1.2, TOP + .08, 1.46, 'ceilw', skip='z', lm=6); k.box(X0 - 1.2, TOP - .06, 1.36, X1 + 1.2, TOP + .28, 1.50, 'white', lm=8)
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
                near = i in (R14[0] - 1, *R14, R14[1] + 1); classwin(k, Y2, H2_, shut=(100 if i != R14[0] else 82) if near else 176 if i % 3 else 4, case=95, curls=near, inside=i in R14 or i in (3, 4, 7, 8)); k.box(-WW - .14, Y2 - .14, 0, WW + .14, Y2 - .01, .1, 'ochre', skip='z', lm=0)
                for y, h in ((1.35, 2.4), (Y3, H3_)): pic(k, -WW, y, 0, y + h, 'dlouv', -.08, 0); pic(k, 0, y, WW, y + h, 'dlouv', -.08, 0)
        prism(k, [(0, 5.42), (.05, 5.43), (.15, 5.55), (.15, 5.60), (0, 5.63)], -X1, -X0, 'ochre', 6); k.box(-X1 - 1.2, TOP, -.5, -X0 + 1.2, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(-X1 - 1.2, TOP - .06, 1.06, -X0 + 1.2, TOP + .26, 1.20, 'white', lm=4)
def ends(k, stage='cu'):
    for x, ry, s in ((X0, -90, -1), (X1, 90, 1)):
        with k.at(x, 0, 0, ry=ry):                                      # west: x runs from north to south to the right hand
            z0, z1 = (ZN, 0) if s < 0 else (0, -ZN); c = (-1.95 if s < 0 else 1.95); W2 = rect(c - .55, Y2, c + .55, Y2 + H2_); W3 = rect(c - .55, Y3, c + .55, Y3 + H3_); D = rect(c - .62, L1, c + .62, 3.1); wn = [rect(q - .55, y, q + .55, y + 2.4) for q in ((-6.2, -9.2) if s < 0 else (6.2, 9.2)) for y in (1.4, 6.35, 10.5)]
            wall(k, rect(z0, 0, z1, TOP + .06), [W2, W3] + ([D] if s < 0 else []) + (wn if s < 0 else wn), 'ochre', .45, None, 8, lmr=6)
            for y, h in ((Y2, H2_), (Y3, H3_)):
                with k.at(c, 0, 0): frame(k, -.55, y, .55, y + h, .08, .1, DK, -.14); k.box(-.47, y + h - .74, -.24, .47, y + h - .66, -.14, DK, lm=0); [pic(k, a, y + h - .66, a + .47, y + h - .08, 'casetop', -.18, 0, True) for a in (-.47, 0)]; irons(k, .47, y + .1, .74, -.1, True)
            for q in ((-6.2, -9.2) if s < 0 else (6.2, 9.2)):
                for y in (1.4, 6.35, 10.5): pic(k, q - .55, y, q, y + 2.4, 'casement', -.16, 0, True); pic(k, q, y, q + .55, y + 2.4, 'casement', -.16, 0, True); frame(k, q - .55, y, q + .55, y + 2.4, .07, .08, DK, -.12)
            prism(k, [(0, 5.42), (.05, 5.43), (.15, 5.55), (.15, 5.60), (0, 5.63)], z0, z1, 'white', 6); k.box(z0 - 1.2, TOP, -.4, z1 + 1.4, TOP + .08, 1.16, 'ceilw', skip='z', lm=4); k.box(z0 - 1.2, TOP - .06, 1.06, z1 + 1.45, TOP + .26, 1.20, 'white', lm=4)
            if s < 0:
                with k.at(c, 0, -.1): pic(k, -.62, L1, .62, 3.1, 'ringgate', 0, 0, True)
def arcade(k, posters=True):
    """the ground floor's walk: patterned floor, arched glazed doors, beams"""
    z0, z1 = ZP, ZC; k.panel((X0 + BAY, L1, z1 + .5), (1, 0, 0), (0, 0, -1), X1 - X0 - BAY - .45, z1 + .5 - z0, 'patfl', lm=9); C = L2 - .38; k.panel((X0, C, z0), (1, 0, 0), (0, 0, 1), X1 - X0, z1 - z0, 'ceilw', lm=7)
    H = [arch(ctr(i) - 1.28, ctr(i) + 1.28, L1, 2.72, 3.18) for i in range(1, N) if i != 9] + [arch(ctr(9) - 1.35, ctr(9) + 1.35, L1, 2.9, 3.3)]
    with k.at(0, 0, z0):
        wall(k, rect(X0 + BAY - .15, L1, X1 - .4, C), H, 'ochre2', PT, None, 10, lmr=8)
        for i in range(1, N):
            x = ctr(i)
            if i == 9: continue
            for j in range(4): a = x - 1.24 + j * .62; pic(k, a, L1 + .02, a + .62, L1 + 2.33, 'archdoor', -.12, 0)
            poly(k, [(x - 1.28, 2.72)] + [p for p in arch(x - 1.28, x + 1.28, 2.71, 2.72, 3.18)[2:]][::-1][::-1], [], 'mt#77795f', -.13, lm=0); band(k, arcpts(x - 1.25, x + 1.25, 2.72, 3.15, 12), .07, .06, DK, -.13); [k.box(x + q - .02, 2.72, -.13, x + q + .02, 2.72 + .44 * (1 - (q / 1.28) ** 2) , -.09, DK, lm=0) for q in (-.62, 0, .62)]; k.box(x - 1.28, 2.68, -.14, x + 1.28, 2.76, -.06, DK, lm=0)
            k.solid((x - 1.3, L1, -.3), (x + 1.3, 3, .02))
        k.solid((X0 + BAY - .15, 0, -PT), (ctr(9) - 1.35, 4, 0)); k.solid((ctr(9) + 1.35, 0, -PT), (X1, 4, 0))
    for i in range(1, N): x = X0 + i * BAY; k.box(x - .15, C - .34, z0, x + .15, C, z1, 'ceilw', skip='Yz', lm=7); k.box(x - .24, L1, z0, x + .24, C, z0 + .10, 'ochre2', skip='zyY', lm=8); k.box(x - .5, L1, z1 - .06, x + .5, C, z1, 'ochre2', skip='ZyY', lm=8)
    # the hall behind the entrance
    x0, x1 = ctr(9) - 1.98, ctr(9) + 1.98; k.panel((x0, L1, z0), (1, 0, 0), (0, 0, -1), x1 - x0, z0 - ZB, 'whitefl', lm=6); k.panel((x0, C, ZB), (1, 0, 0), (0, 0, 1), x1 - x0, z0 - ZB, 'ceilw', lm=5); k.panel((x0, L1, z0 - PT), (0, 0, -1), (0, 1, 0), z0 - PT - ZB, C - L1, 'ochre2', lm=5) if False else None
    k.panel((x0, L1, z0 - PT), (0, 0, -1), (0, 1, 0), z0 - PT - ZB, C - L1, 'ochre2', lm=5); k.panel((x1, L1, ZB), (0, 0, 1), (0, 1, 0), z0 - PT - ZB, C - L1, 'ochre2', lm=5); k.panel((x0, L1, ZB), (1, 0, 0), (0, 1, 0), x1 - x0, C - L1, 'ochre2', lm=5)
    with k.at(ctr(9), 0, ZB): frame(k, -1.1, L1, 1.1, 3.2, .09, .08, DK, .08, False); [pic(k, a, L1, a + .505, 3.11, 'archdoor', .04, 0) for a in (-1.01, -.505, 0, .505)]
    with k.at(ctr(9), 0, z0 + .04): pic(k, -1.35, L1, -.55, 2.85, 'foldgate', 0, 0, True); pic(k, .95, L1, 1.35, 2.85, 'foldgate', 0, 0, True); k.box(-1.4, 2.85, -.03, 1.4, 2.92, .03, 'mt#4a4636', lm=0)
    k.solid((x0 - .3, 0, ZB - .2), (x1 + .3, 3, ZB + .15)); k.solid((x0 - .3, 0, ZB), (x0, 3, z0)); k.solid((x1, 0, ZB), (x1 + .3, 3, z0))
def corridor(k, y=L2, full=True):
    """the second floor's: doors on the north side, open windows on the south"""
    z0, z1 = ZP, ZC; C = y + 3.98; a, b = X0 + .42, X1 - .42; lm = 14 if full else 4
    k.panel((a, y, z1 + .18), (1, 0, 0), (0, 0, -1), b - a, z1 + .18 - z0, 'whitefl', lm=lm); k.panel((a, C, z0), (1, 0, 0), (0, 0, 1), b - a, z1 - z0, 'ceilw', lm=8 if full else 3)
    H = [rect(ctr(i) - .68, y, ctr(i) + .68, y + 3.06) for i in range(1, N - 1) if i != 9] if full else []
    with k.at(0, 0, z0):
        wall(k, rect(X0 + (BAY - .15 if full else .42), y, X1 - .42, C), H, 'corr', PT, None, 12 if full else 4, lmr=8)
        if not full:
            for i in range(1, N - 1): x = ctr(i); pic(k, x - .62, y, x, y + 2.6, 'doorleaf', .02, 0); pic(k, x, y, x + .62, y + 2.6, 'doorleaf', .02, 0)
    if not full:
        for i in range(1, N): x = X0 + i * BAY; k.box(x - .13, C - .3, z0, x + .13, C, z1, 'ceilw', skip='Yz', lm=0)
        return
    poly(k, rect(X0, y, X1, C), [rect(ctr(i) - WW, Y2, ctr(i) + WW, Y2 + H2_) for i in range(N)], 'corr', -.5, True, lm=12)      # the inside of the yard's wall: here, where the light is worked out indoors
    for z in (z0 + .30, z1 - .42): k.box(a + .1, y - .01, z, b - .1, y + .002, z + .16, 'blacks', skip='yxXzZ', lm=lm)
    for i in range(0, N + 1, 3): x = max(a + .3, min(b - .5, X0 + i * BAY)); k.box(x, y - .01, z0 + .46, x + .16, y + .002, z1 - .42, 'blacks', skip='yxXzZ', lm=lm)
    for i in range(1, N):
        x = X0 + i * BAY; k.box(x - .13, C - .30, z0, x + .13, C, z1, 'ceilw', skip='YzZ', lm=8); k.box(x - .21, y, z0, x + .21, C - .30, z0 + .085, 'corr', skip='zyY', lm=10); k.box(x - .21, y, z1 - .085, x + .21, C - .30, z1, 'corr', skip='ZyY', lm=10)
        if i % 2: k.cyl((x + BAY / 2, C, (z0 + z1) / 2), (x + BAY / 2, C - .05, (z0 + z1) / 2), .09, 'mt#d8d3c4', n=12)
    r = np.random.default_rng(4)
    for i in range(1, N - 1):                                          # flaking whitewash at the foot of both walls
        x = X0 + i * BAY
        for q, (z, s) in enumerate(((z0 + .004, 1), (z1 - .004, -1))):
            segs = [(x + .21, ctr(i) - .68), (ctr(i) + .68, x + BAY - .21)] if s > 0 and i != 9 else [(x + .21, x + BAY - .21)]
            for u, v in segs:
                f = r.random() * .5; g = f + (v - u) / 8.6; h = .56; P = ((u, y, z), (v, y, z), (v, y + h, z), (u, y + h, z)) if s > 0 else ((v, y, z), (u, y, z), (u, y + h, z), (v, y + h, z)); k.quad(*P, 'skirt', [(f, 0), (g, 0), (g, 1), (f, 1)], 10)
        for z, s in ((z0 + .089, 1), (z1 - .089, -1)): f = r.random() * .9; P = ((x - .21, y, z), (x + .21, y, z), (x + .21, y + .5, z), (x - .21, y + .5, z)); k.quad(*(P if s > 0 else (P[1], P[0], P[3], P[2])), 'skirt', [(f, 0), (f + .05, 0), (f + .05, 1), (f, 1)], 10)
    OP = {R14[0]: (168, 165), R14[1]: (172, 118)}
    for i in range(1, N - 1):
        if i == 9: continue
        with k.at(ctr(i), 0, z0):
            o = OP.get(i, [(0, 0), (92, 96), (0, 0), (88, 0), (95, 90)][(i * 7) % 5]); door2(k, y, 3.06, open_=o)
            if not o[0] or not o[1]: k.solid((-.7, y, -.2), (.7, y + 2.6, .02))
    k.solid((X0 + BAY - .15, y, z0 - PT), (ctr(R14[0]) - .66, y + 2.6, z0)); k.solid((ctr(R14[0]) + .66, y, z0 - PT), (ctr(R14[1]) - .66, y + 2.6, z0)); k.solid((ctr(R14[1]) + .66, y, z0 - PT), (X1, y + 2.6, z0)); k.solid((X0, y, z1), (X1, y + 2.6, z1 + .5))
    for x, s in ((X0 + BAY - .15, 1), (X1 - BAY - .15, 1)):              # an arch closes it off at either end
        with k.at(x, 0, 0, ry=-90): wall(k, rect(z0, y, z1, C), [arch(z0 + .5, z1 - .5, y, y + 2.75, y + 3.2, 8)], 'corr', .3, 'corr', 10, lmr=8); k.solid((z0, y, -.3), (z0 + .5, y + 2.6, 0)); k.solid((z1 - .5, y, -.3), (z1, y + 2.6, 0))
    with k.at(ctr(R14[1]), 0, z0): pic(k, -.36, y + 3.12, .36, y + 3.12 + .203, 'sign14', .012, 24)
def stairs(k):
    """at the west end, between the arch and the gable: up along the west wall, back along the east one"""
    a, b = X0 + .45, X0 + BAY - .15; m = (a + b) / 2; n, w, t = 14, .10, .31; zs = -4.15; ze = zs - (n - 1) * t; h = (L2 - L1) / (2 * n); ym = L1 + n * h; C2 = L2 + 3.98
    k.panel((a, L1, ZC + .5), (1, 0, 0), (0, 0, -1), b - a + .15, ZC + .5 - ZB, 'whitefl', lm=9); k.panel((a, ym, ze), (1, 0, 0), (0, 0, -1), b - a, ze - ZB, 'whitefl', lm=8); k.panel((a, ym - .16, ZB), (1, 0, 0), (0, 0, 1), b - a, ze - ZB, 'ceilw', lm=5)
    for f, (x0, x1, y0, d) in enumerate(((a, m - w, L1, -1), (m + w, b, ym, 1), (a, m - w, L2, -1), (m + w, b, L2 + n * h, 1))):
        if f == 3: continue
        for i in range(n):
            z = (zs if d < 0 else ze) + d * i * t; y = y0 + i * h
            k.box(x0, y + h - .035, z - (0 if d > 0 else -.02), x1, y + h, z + d * (t if i < n - 1 else .02), 'stept', lm=0 if f > 1 else 14, skip='y'); k.quad(*(((x0, y, z), (x1, y, z), (x1, y + h - .035, z), (x0, y + h - .035, z)) if d < 0 else ((x1, y, z), (x0, y, z), (x0, y + h - .035, z), (x1, y + h - .035, z))), 'terrazzo', lm=0 if f > 1 else 10)
        # its soffit and its open side
        A, B = (zs, y0), ((ze - t if d < 0 else zs + t * 0), y0 + n * h); za, zb = ((zs, ze - .0) if d < 0 else (ze, zs)); P = ((x0, y0 - .22, za), (x1, y0 - .22, za), (x1, y0 + n * h - .22, zb), (x0, y0 + n * h - .22, zb)); k.quad(*(P if d > 0 else P)[::-1] if d < 0 else (P[1], P[0], P[3], P[2])[::-1], 'ceilw', lm=5)
        xs = x1 if x0 < m - .5 else x0; s = 1 if xs == x1 else -1; pts = [(za, y0 - .22), (zb, y0 + n * h - .22)] + [q for i in range(n - 1, -1, -1) for q in (((za + d * i * t), y0 + (i + 1) * h), ((za + d * i * t), y0 + i * h))]
        with k.at(xs, 0, 0, ry=90 if s > 0 else -90): poly(k, [(-z if s > 0 else z, y) for z, y in pts], [], 'ceilw', 0, lm=6)
        # iron balusters, a wooden rail
        xr = m - w + .03 if xs == x1 else m + w - .03
        for i in range(n): z = za + d * (i + .5) * t; y = y0 + (i + 1) * h; k.box(xr - .009, y, z - .009, xr + .009, y + .80, z + .009, 'mt#2f2a26', skip='yY', lm=0); k.box(xr - .009, y + h * .5, z + d * t * .5 - .009, xr + .009, y + .80 + h * .5, z + d * t * .5 + .009, 'mt#2f2a26', skip='yY', lm=0)
        k.tube([(xr, y0 + h + .86 - h * .5, za), (xr, y0 + n * h + .86 + h * .5, zb)], .036, 'mah', n=8)
    # the walls round them
    for y0, y1, fl in ((L1, L2 - .3, 0), (L2, C2, 1)):
        k.panel((b, y0, ZP + (.0 if fl else 0)), (0, 0, -1), (0, 1, 0), ZP - ZB, y1 - y0 + (.3 if not fl else 0), 'ochre2', lm=7) if False else None
    k.panel((b, L1, ZB), (0, 0, 1), (0, 1, 0), -ZB + ZP, C2 - L1, 'corr', lm=8) if False else None
    k.add(*skin((b, L1, ZP), (0, 0, -1), (0, 1, 0), ZP - ZB, C2 - L1, (-1, 0, 0)), 'corr', skin.L, 8)
    H = [rect(-1.95 - .55 - ZN, Y2, -1.95 + .55 - ZN, Y2 + H2_), rect(-1.95 - .62 - ZN, L1, -1.95 + .62 - ZN, 3.1)] + [rect(q - .55 - ZN, y, q + .55 - ZN, y + 2.4) for q in (-6.2, -9.2) for y in (1.4, 6.35)]
    with k.at(X0 + .45, 0, ZN, ry=-90): poly(k, rect(.45, L1, -ZN - .5, C2), H, 'corr', 0, True, 8)
    k.panel((a, L1, ZB), (1, 0, 0), (0, 1, 0), b - a, C2 - L1, 'corr', [(ctr(0) - WW - a, Y2 - L1, ctr(0) + WW - a, Y2 + H2_ - L1)], lm=7); k.panel((a, C2, ZB), (1, 0, 0), (0, 0, 1), b - a, ZP - ZB, 'ceilw', lm=5)
    k.panel((a, L2 - .38, ZP), (1, 0, 0), (0, 0, 1), b - a + .15, ZC - ZP, 'ceilw', lm=6); k.quad((a, L2 - .38, zs), (b, L2 - .38, zs), (b, L2 - .38, ZP), (a, L2 - .38, ZP), 'ceilw', lm=6); k.quad((a, L2, zs + .02), (b, L2, zs + .02), (b, L2, ZP - 0), (a, L2, ZP - 0), 'whitefl', lm=9) if False else k.panel((a, L2, ZP), (1, 0, 0), (0, 0, -1), b - a, ZP - zs, 'whitefl', lm=9)
    k.quad((a, L2 - .38, zs), (a, L2, zs), (m - w, L2, zs), (m - w, L2 - .38, zs), 'ceilw', lm=0); k.quad((m - w, L2 - .38, zs), (m - w, L2, zs), (b, L2, zs), (b, L2 - .38, zs), 'ceilw', lm=0)
    # the way on up is shut with a folding gate
    with k.at((a + m - w) / 2, L2, zs + .12): pic(k, -(m - w - a) / 2, 0, (m - w - a) / 2, 2.5, 'foldgate', 0, 0, True); k.box(-(m - w - a) / 2, 2.5, -.03, (m - w - a) / 2, 2.57, .03, 'mt#4a4636', lm=0); k.solid((-(m - w - a) / 2, 0, -.08), ((m - w - a) / 2, 2.4, .08))
    # the door to the yard's corner: two leaves of iron, open inward; steps down
    with k.at(ctr(0), 0, -.42):
        for s, an in ((-1, 78), (1, 70)):
            with k.at(s * 1.5, L1, 0, ry=an if s < 0 else -an):
                if s < 0: pic(k, 0, 0, 1.45, 2.75, 'ringgate', 0, 0, True)
                else: pic(k, -1.45, 0, 0, 2.75, 'ringgate', 0, 0, True)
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
