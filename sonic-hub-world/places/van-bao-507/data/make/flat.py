"""Flat 507, 32 Vạn Bảo, as it was: walls and rooms (real metres: x east, z south, y up; 0,0 the living room's north-west corner)."""
from house import *
class D:                                                                             # what was measured, in one place
    H = 2.6; T = .22
    LIV = (0, 0, 5.5, 2.86); LOB = (5.5, 1.87, 6.3, 2.86); SOF = 2.25; NIC = (5.62, 0, 6.42, 1.77); PAR = (6.42, 0, 10.25, 2.86)
    ALC = (0, 3.0, 1.55, 4.5); MOUTH = 3.96; WC = (0, 4.6, 1.55, 6.1); KIT = (1.72, 3.0, 4.22, 6.1); BIG = (4.36, 3.0, 11.4, 6.1); LOG = (1.72, 6.32, 5.02, 7.4); BW = (-1.2, .1, -.22, 3.05); BE = (10.47, .08, 11.4, 2.78)
    MAIN = (.14, 1.16, 0, 2.06); BALC = (.57, 2.49, 0, 2.22); BALCT = 1.98; D1 = (5.56, 6.24, 0, 2.02); D2 = (2.02, 2.71, 0, 2.02); KO = (2.5, 3.68, 0, 2.09); DW = (.55, 1.22, 0, 2.0); DL = (2.26, 3.28, 0, 2.06)
    SW = (5.45, 6.16, .92, 2.15); SE = (6.8, 7.5, .92, 2.15); SC = (10.65, 11.25, .9, 2.12); BWIN = (3.71, 5.72, .8, 2.15); PD = (.12, .72, 0, 2.15); PW = (.78, 2.3, .85, 2.15); WW = (.6, 1.15, 1.5, 2.1); PART = (6.2, 3.86, 6.78, 6.1); PIER = (8.2, 8.8, .28)
    STUB = (1.55, 2.43, 1.74, 2.86); STEP = (1.55, .07); COR = (-.02, -18, 1.78, -.22)      # what is left of the old front wall: a stub to the south, a step in the north wall
def face(k, side, c, a0, a1, mat, holes=(), y0=0, y1=None, lm=None, **o):
    """a wall's face in the plane c, from a0 to a1 along the wall, looking to 'S' 'N' 'E' 'W'; holes: (a0, a1, y0, y1)"""
    y1 = D.H if y1 is None else y1; W, H = a1 - a0, y1 - y0
    if side == 'S': o_, u, f = (a0, y0, c), (1, 0, 0), lambda h: (h[0] - a0, h[1] - a0)
    if side == 'N': o_, u, f = (a1, y0, c), (-1, 0, 0), lambda h: (a1 - h[1], a1 - h[0])
    if side == 'E': o_, u, f = (c, y0, a1), (0, 0, -1), lambda h: (a1 - h[1], a1 - h[0])
    if side == 'W': o_, u, f = (c, y0, a0), (0, 0, 1), lambda h: (h[0] - a0, h[1] - a0)
    hs = [(f(h)[0], h[2] - y0, f(h)[1], h[3] - y0) for h in holes]; k.panel(o_, u, (0, 1, 0), W, H, mat, hs, lm=lm, **o)
def floor(k, r, mat, y=0, holes=(), lm=None, **o): x0, z0, x1, z1 = r; k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, [(h[0] - x0, z1 - h[3], h[2] - x0, z1 - h[1]) for h in holes], lm=lm, **o)
def ceil(k, r, mat, y=None, holes=(), lm=None): x0, z0, x1, z1 = r; k.panel((x0, D.H if y is None else y, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, mat, [(h[0] - x0, h[1] - z0, h[2] - x0, h[3] - z0) for h in holes], lm=lm)
def reveal(k, ax, c0, c1, h, mat, sill=None, lm=None, door=True):
    """the four inner sides of an opening through a wall from c0 to c1"""
    a0, a1, y0, y1 = h
    if ax == 'x': face(k, 'E', a0, c0, c1, mat, y0=y0, y1=y1, lm=lm); face(k, 'W', a1, c0, c1, mat, y0=y0, y1=y1, lm=lm); r = (a0, c0, a1, c1)
    else: face(k, 'S', a0, c0, c1, mat, y0=y0, y1=y1, lm=lm); face(k, 'N', a1, c0, c1, mat, y0=y0, y1=y1, lm=lm); r = (c0, a0, c1, a1)
    ceil(k, r, mat, y1, lm=lm)
    if y0 > 0: floor(k, r, sill or mat, y0, lm=lm)
def along(k, ax, c=0, y=0, s=1):
    """a frame whose x runs along the wall (east, or south), its z out of it: ax 'x': z is south (s 1) or north (-1); ax 'z': z is west (1) or east (-1)"""
    m = np.eye(4)
    if ax == 'x': m[2, 2] = s; m[:3, 3] = 0, y, c
    else: m[:3, 0] = 0, 0, 1; m[:3, 2] = -s, 0, 0; m[:3, 3] = c, y, 0
    return k.at(m=m)
def win(k, w, y0, y1, a0=0, cols=2, trans=None, mat='aluw', t=.045, d=.06, glass=True, panes=True, shift=0):
    """a window or door frame in its opening, in the plane z 0: uprights, a transom, glass"""
    x1 = a0 + w; b = lambda *q: k.box(*q, mat, r=.004, lm=0)
    b(a0, y0, -d / 2, a0 + t, y1, d / 2); b(x1 - t, y0, -d / 2, x1, y1, d / 2); b(a0 + t, y1 - t, -d / 2, x1 - t, y1, d / 2); b(a0 + t, y0, -d / 2, x1 - t, y0 + t * .8, d / 2); top = y1 - t
    if trans: b(a0 + t, trans - t / 2, -d / 2, x1 - t, trans + t / 2, d / 2)
    cw = (w - t) / cols
    for i in range(1, cols): b(a0 + i * cw, y0 + t * .8, -d / 2, a0 + i * cw + t, top, d / 2)
    if glass:
        for i in range(cols):
            for q0, q1 in ([(y0 + t * .8, trans - t / 2), (trans + t / 2, top)] if trans else [(y0 + t * .8, top)]): k.quad((a0 + i * cw + t, q0, 0), (a0 + (i + 1) * cw, q0, 0), (a0 + (i + 1) * cw, q1, 0), (a0 + i * cw + t, q1, 0), 'glass', lm=0, two=False)
def sash(k, w, h, y0=.02, mat='aluw', t=.05, d=.032, mid=(), glass=True, bars=0, handle=None):
    """a glazed leaf: hinge (or left edge) at x 0, in the plane z 0"""
    b = lambda *q: k.box(*q, mat, r=.004, lm=0); b(0, y0, -d / 2, t, h, d / 2); b(w - t, y0, -d / 2, w, h, d / 2); b(t, h - t, -d / 2, w - t, h, d / 2); b(t, y0, -d / 2, w - t, y0 + t * 1.3, d / 2)
    for m in mid: b(t, m - t / 2, -d / 2, w - t, m + t / 2, d / 2)
    if glass: k.quad((t, y0 + t, 0), (w - t, y0 + t, 0), (w - t, h - t, 0), (t, h - t, 0), 'glass', lm=0)
    if bars: [k.box(t, y, -.045, w - t, y + .012, -.033, mat, lm=0) for y in np.arange(y0 + .15, h - .06, bars)]
    if handle: x, y = handle; k.box(x - .012, y - .06, d / 2, x + .012, y + .06, d / 2 + .012, 'steel', r=.003, lm=0); k.tube([(x, y - .04, d / 2 + .01), (x, y - .04, d / 2 + .035), (x, y + .04, d / 2 + .035), (x, y + .04, d / 2 + .01)], .005, 'steel', n=6)
def casing(k, ax, c0, c1, h, mat='mahd', w=.07, out=.014, t=.035):
    """a door's lining and the boards round it on both sides"""
    a0, a1, y0, y1 = h; f = (lambda a, y, c, b, z, d: k.box(a, y, c, b, z, d, mat, r=.004, grain='y' if z - y > b - a else 'x')) if ax == 'x' else (lambda a, y, c, b, z, d: k.box(c, y, a, d, z, b, mat, r=.004, grain='y' if z - y > b - a else 'z'))
    f(a0, 0, c0 - out, a0 + t, y1, c1 + out); f(a1 - t, 0, c0 - out, a1, y1, c1 + out); f(a0, y1 - t, c0 - out, a1, y1, c1 + out)
    for c, d in ((c0 - out, c0), (c1, c1 + out)): f(a0 - w + t, 0, c, a0, y1 + w - t, d); f(a1, 0, c, a1 + w - t, y1 + w - t, d); f(a0, y1, c, a1, y1 + w - t, d)
def skirt(k, side, c, a0, a1, gaps=(), h=.09, t=.012, mat='trim'):
    s = {'S': 1, 'N': -1, 'E': 1, 'W': -1}[side]; cur = a0
    for g0, g1 in sorted(gaps) + [(a1, a1)]:
        if g0 - cur > .02: q = (cur, 0, c, g0, h, c + s * t) if side in 'SN' else (c, 0, cur, c + s * t, h, g0); k.box(*q, mat, r=.004, grain='x' if side in 'SN' else 'z', lm=30, skip='y')
        cur = max(cur, g1)
def crown(k, r, mat='trim', d=.045, h=.06):
    x0, z0, x1, z1 = r; H = D.H; k.box(x0, H - h, z0, x1, H, z0 + d, mat, r=.008, grain='x', skip='Yz', lm=30); k.box(x0, H - h, z1 - d, x1, H, z1, mat, r=.008, grain='x', skip='YZ', lm=30); k.box(x0, H - h, z0, x0 + d, H, z1, mat, r=.008, grain='z', skip='Yx', lm=30); k.box(x1 - d, H - h, z0, x1, H, z1, mat, r=.008, grain='z', skip='YX', lm=30)
DOOR = [arch(.12, .98, .58, 1.84, .1), rect(.12, .17, .58, .82)]
def door(k, ax, c, h, hinge, swing, inward, mat='mah', handle=True):
    """a room's door on its hinge: hinge 0 (the low end) or 1; swing in degrees; inward +1: opens to the wall's +z side"""
    a0, a1, y0, y1 = h; w = a1 - a0 - .07; x = a0 + .035 if hinge == 0 else a1 - .035
    base = 0 if ax == 'x' else -90
    with (k.at(x, .008, c) if ax == 'x' else k.at(c, .008, x)):
        a = base + (0 if hinge == 0 else 180) + swing
        with k.at(ry=a): s = w / .7; leaf(k, w, y1 - .043, mat, [[(px * s, py) for px, py in p] for p in DOOR], handle=(w - .075, 1.02) if handle else None)
def wallsolids(k):
    """the walls as the walker meets them (openings left free)"""
    s = lambda x0, z0, x1, z1, y0=0, y1=2.6: k.solid((x0, y0, z0), (x1, y1, z1)); L, O, N, P, A, C, K, B = D.LIV, D.LOB, D.NIC, D.PAR, D.ALC, D.WC, D.KIT, D.BIG; T = D.T; X = B[2] + T; Zs = B[3]
    s(-T, -T, D.MAIN[0], .07); s(D.MAIN[1], -T, D.STEP[0], .07); s(D.STEP[0], -T, P[2] + T, 0); s(D.MAIN[0], -T, D.MAIN[1], .07, 2.0)
    s(-T, 0, 0, D.BALC[0]); s(-T, D.BALC[1], 0, Zs + T); s(-T, D.BALC[0], 0, D.BALC[1], 2.2)
    for a, b in ((0, D.KO[0]), (D.KO[1], D.D1[0]), (D.D1[1], X)): s(a, L[3], b, B[1])
    s(L[2], 0, N[0], O[1]); s(L[2], N[3], P[0], O[1]); s(O[2], N[3], P[0], D.D2[0]); s(O[2], D.D2[1], P[0], L[3]); s(K[2], K[1], B[0], Zs); s(A[2], D.MOUTH, K[0], Zs); s(0, A[3], D.DW[0], C[1]); s(D.DW[1], A[3], A[2], C[1])
    for a, b in ((-T, D.DL[0]), (D.DL[1], X)): s(a, Zs, b, Zs + T)
    s(P[2], 0, P[2] + T, D.PD[0]); s(P[2], D.PD[1], P[2] + T, L[3]); s(B[2], B[1], X, Zs + T); s(D.D1[0] - .22, B[1], D.D1[0], B[1] + .28); s(D.PIER[0], B[1], D.PIER[1], B[1] + D.PIER[2])
