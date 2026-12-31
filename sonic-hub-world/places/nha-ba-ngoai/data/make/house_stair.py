"""The stair of the house on phố Cầu Gỗ, from the ground to the top floor. Metres, the house's own axes: x east, z away from the street.
Every photograph that shows a piece of it was opened and measured: 1/1/2010 and 16/2/2013 (over the low wall: the first flight's rail, the post, the noses along the wall), May 2014 (from the long room: the whole of the last flight, both posts at the turns, the beams), 6/7/2014 (in the hall: its foot),
and the prints of 1998-2004 in which the same rail stands behind the high window. The places the cameras stood in and the edges were solved together. It is one and the same stair in all the years.
Eight steps east to a landing, three south along the eastern wall to another, seven back west. Toward the well each flight ends in a string of plaster, a hand thick: its upper edge runs along the noses, its lower one is the edge of the flight's underside.
On it stands cream iron under a dark moulded hand rail. At each turn the wood bends straight down into a post of the same moulding, and the rail that comes from below runs into that post's side.
Guessed: the storey above (on the same lines: six steps, three, seven), what the first landing looks like from below, the rails that guard the landings."""
from types import SimpleNamespace as NS
from house_things import *
XS, ZN, ZS = 1.843, 8.217, 10.87                                   # the well: its eastern wall at the far end, its northern and its southern one
EAST = lambda z: 1.755 + .085 * (z - 9.83)                         # that eastern wall does not run square: from the ends of the steps on it (16/2/2013, May 2014) and the corner behind the upper landing (1/1/2010, May 2014)
S1, SM, S3 = (9.107, 9.187), (.955, 1.035), (9.887, 9.967)         # the strings: the first flight's (z), that of the three steps along the wall (x), the last flight's (z)
ZR = (9.23, 9.53, 9.83); X3 = [1.04 - .204 * i for i in range(7)]  # the noses of the three; those of the last flight
HEAD, BEAM = X3[-1], (-.405, -.272)                                # where one steps out on both floors; the beam that carries that edge
ARCH14 = [(0, 0), (1, 0), (1, .855), (.982, .900), (.945, .928), (.890, .936), (.840, .938), (.808, .950), (.780, .972), (.720, .986), (.620, .990), (.5, 1), (.380, .990), (.280, .986), (.220, .972), (.192, .950), (.160, .938), (.110, .936), (.055, .928), (.018, .900), (0, .855)]      # the outline of the red board over the upper landing (May 2014): a low arch between two rounded shoulders
BX = -.405                                                         # where the wall behind the stair ends toward the corridor
IRON = 'mt#efe6c6'; WOOD = 'railw'
def climb(y, y1, y2, y3, x1):
    """a storey from the floor y: the heights of the steps of its three flights, the noses of the first"""
    return dict(y=y, X=x1, A=y1, B=y2, C=y3)
def storeys(UP, TP):
    r = (TP - UP) / 16; a, b = 1.65, 2.345
    low = climb(0, [.22, .415] + [.415 + (a - .415) * i / 6 for i in range(1, 7)], [a + (b - a) * i / 3 for i in (1, 2, 3)], [b + (UP - b) * i / 7 for i in range(1, 8)], [-.471, -.241] + [-.241 + .2135 * i for i in range(1, 7)])
    top = climb(UP, [UP + r * i for i in range(1, 7)], [UP + r * i for i in (7, 8, 9)], [UP + r * i for i in range(10, 17)], [-.030 + .214 * i for i in range(6)])
    return low, top
# ── bodies ──
def plate(k, P, ax, a, b, mat, sides='ab', rim=(), lm=78):
    """a flat body: the outline P (along, y) in the plane across ax, from a to b; sides: which of its two faces show (a the lower one); rim: the edges of the outline that show, by number"""
    import mapbox_earcut as E
    P = np.asarray(P, float); n = len(P); T = E.triangulate_float64(P, np.array([n], np.uint32)).reshape(-1, 3).astype(int); at = (lambda v: np.stack([P[:, 0], P[:, 1], np.full(n, v)], 1)) if ax == 'z' else (lambda v: np.stack([np.full(n, v), P[:, 1], P[:, 0]], 1)); e = np.array([0, 0, 1.] if ax == 'z' else [1., 0, 0])
    for q, v, s in (('a', a, -1), ('b', b, 1)):
        if q not in sides: continue
        X = at(v); t = T.copy(); c = np.cross(X[t[:, 1]] - X[t[:, 0]], X[t[:, 2]] - X[t[:, 0]]) @ e; t[c * s < 0] = t[c * s < 0][:, ::-1]; k.add(X, np.tile(e * s, (n, 1)), P, t, mat, P, lm)
    A, B = at(a), at(b); area = ((P[:, 0] * np.roll(P[:, 1], -1)) - (np.roll(P[:, 0], -1) * P[:, 1])).sum()
    for i in rim:
        j = (i + 1) % n; d = P[j] - P[i]; l = np.linalg.norm(d); o = np.array([d[1], -d[0]]) / l * np.sign(area); N = np.array([o[0], o[1], 0]) if ax == 'z' else np.array([0, o[1], o[0]]); Q = [A[i], A[j], B[j], B[i]]; t = [[0, 1, 2], [0, 2, 3]]
        if np.cross(Q[1] - Q[0], Q[2] - Q[0]) @ N < 0: t = [q[::-1] for q in t]
        L = [[0, 0], [l, 0], [l, abs(b - a)], [0, abs(b - a)]]; k.add(Q, [N] * 4, L, t, mat, L, lm)
# ── the hand rail ──
_H = .0467
_HALF = [(0, -_H), (.0225, -_H), (.0255, -.0425), (.0255, -.0245), (.0300, -.0195), (.0300, -.0105), (.0222, -.0050), (.0205, -.0020), (.0222, .0015), (.0285, .0060), (.0300, .0150), (.0290, .0280), (.0235, .0385), (.0130, .0450), (0, _H)]      # half its section, from the middle below to the middle above: 6 cm wide, 9.3 cm high; a round upper half, a deep groove, a fillet and a flat under it
def _profile():
    P = np.array(_HALF + [(-a, b) for a, b in _HALF[-2:0:-1]]); d = np.roll(P, -1, 0) - P; f = nrm(np.stack([d[:, 1], -d[:, 0]], 1)); Q, N = [], []
    for i in range(len(P)):
        a, b = f[i - 1], f[i]
        if a @ b < .62: Q += [P[i], P[i]]; N += [a, b]                # an edge keeps the light of both its sides
        else: Q.append(P[i]); N.append(nrm(a + b))
    return np.array(Q), np.array(N)
PROF = _profile()
def handrail(k, pts, mat=WOOD, step=.27):
    """the moulding drawn along pts (straight pieces in one upright plane), mitred where it bends; its round side is on the left of the way it goes: over a rail that climbs, outside on a post"""
    P = np.asarray(pts, float); D = nrm(np.diff(P, axis=0)); h = P[-1] - P[0]; e = nrm(np.array([h[0], 0, h[2]])); s = np.cross(e, [0, 1., 0]); U = [e * -d[1] + np.array([0, 1., 0]) * (d @ e) for d in D]; Q, N = PROF
    m = [U[0]] + [(a + b) / (1 + a @ b) for a, b in zip(U[:-1], U[1:])] + [U[-1]]; ring = lambda c, u: c + Q[:, :1] * s + Q[:, 1:] * u
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])):
        A, B = ring(a, m[i]), ring(b, m[i + 1]); n = max(1, int(np.ceil(np.linalg.norm(b - a) / step))); t = np.linspace(0, 1, n + 1); k.ring([A * (1 - q) + B * q for q in t], [N[:, :1] * s + N[:, 1:] * U[i]] * (n + 1), mat, lm=0, flip=True)
# ── the iron ──
_STRIP = [(.004, .030), (.054, .131), (.045, .149), (.016, .170), (.010, .194), (.014, .224), (.028, .251), (.051, .2645), (.077, .255), (.096, .231), (.100, .205), (.089, .185), (.071, .181), (.056, .193), (.055, .212), (.070, .218)]
def upright(k, y0, y1, high=0):
    """one upright of the rail from y0 to y1 (about 52 cm, read off the photograph of 16/2/2013 laid flat): a flat bar, over it strips four millimetres thick bent to a lozenge, two pairs of curls back to back, a lozenge the other way up. high: how far the bar goes on, up to the wood"""
    f = (y1 - y0) / .536; k.box(-.0088, y0, -.0035, .0088, y1 + high, .0035, IRON, lm=0, skip='yY')
    for s in (-1, 1):
        for g in ((lambda v: y0 + v * f), (lambda v: y1 - v * f)): ribbon(k, [(s * x, g(v)) for x, v in _STRIP], .0042, -.0075, .0075, IRON)
def flatbar(k, p, q, w=.007, h=.022): beam(k, p, q, w, h, IRON, lm=0)
def irons(k, at_, foot, bar, along, across, wood=None, tall=2):
    """uprights at the distances at_ along an axis ('x' or 'z') in the plane across: each from foot(at) to bar(at); every third goes on up to the wood"""
    for i, v in enumerate(at_):
        with (k.at(v, 0, across) if along == 'x' else k.at(across(v) if callable(across) else across, 0, v, ry=90)): upright(k, foot(v), bar(v), (wood(v) - bar(v)) if wood and i % 3 == tall else 0)
# ── a storey ──
def storey(k, S, wall, stone, H1=.547, H2=(1.278, .886), H3=.547, foot0=None, low=False, D=.19, slab=.27):
    """S: climb(…); H1, H3: how high the strings of the two long flights are; H2: where that of the three steps begins below, and its slope; foot0: where the first post stands; low: the ground's; D: how far under it each landing's lower side lies; slab: how thick the floor is from which it sets out (in the photograph of May 2014 nothing hangs lower there)"""
    X, A, B, C, y = S['X'], S['A'], S['B'], S['C'], S['y']; n = len(X); a, b = A[-1], B[-1]; i0 = 1 if low else 0; g1 = (A[-1] - A[i0]) / (X[-1] - X[i0]); g2 = (B[2] - B[0]) / .6; g3 = (C[-1] - C[0]) / (X3[0] - X3[-1])
    l1 = lambda x: A[i0] + (x - X[i0]) * g1; l2 = lambda z: B[0] + (z - ZR[0]) * g2 - .035; l3 = lambda x: C[0] + (X3[0] - x) * g3; f1 = lambda x: l1(x) - H1; f2 = lambda z: H2[0] + (z - S1[1]) * H2[1]; f3 = lambda x: l3(x) - H3; u1, u2 = a - D, b - D
    inv = lambda f, v, p, q: p + (v - f(p)) * (q - p) / (f(q) - f(p)); xb = BEAM[1]; w = wall
    # the strings: the first flight's stands on its first step behind the post, goes on under the landing; that of the three goes on under the last flight as far as the underside of the landing; the last one's ends in the beam
    ys = 0 if low else y - slab; xa = inv(f1, ys, 0, 1); x9 = inv(f1, u1, 0, 1); x0 = foot0 + .044 if low else X[0] - .012; end = X[-1]
    plate(k, [(x9, u1), (end, u1), (end, l1(end)), (x0, l1(x0))] + ([(x0, 0), (xa, 0)] if low else [(x0, y), (xb, y), (xb, ys), (xa, ys)]), 'z', *S1, w, 'ab', (3,)); cap_ = lambda p, q: beam(k, p, q, .092, .014, w, lm=30); cap_((x0, l1(x0) + .004, 9.147), (end, l1(end) + .004, 9.147))
    z9 = inv(f2, u2, 9, 10); plate(k, [(S1[1], f2(S1[1])), (z9, u2), (S3[0], u2), (S3[0], b), (ZR[2], b), (ZR[2], l2(ZR[2])), (S1[1], l2(S1[1]))], 'x', *SM, w, 'ab', (0,)); cap_((.995, l2(S1[1]) + .004, S1[1]), (.995, l2(ZR[2]) + .004, ZR[2])); k.box(SM[0] + .004, b - .043, ZR[2] + .004, SM[1] + .02, b, S3[1] + .01, stone, r=.007, skip='yXZ', lm=34)
    x3 = inv(f3, u2, 0, 1); xt = X3[-1]; P = [(.964, u2), (.964, l3(.964)), (xt + .012, l3(xt + .012)), (xt + .012, C[-1] - .032), (xb, C[-1] - .032), (xb, f3(xb)), (x3, u2)]; plate(k, P, 'z', *S3, w, 'ab', (0,)); cap_((.964, l3(.964) + .004, 9.927), (xt + .014, l3(xt + .014) + .004, 9.927))
    # the undersides: sloping under the flights, level under the landings (the first landing thickens to a beam where the three steps start: guessed)
    under = lambda P: k.quad(*P, w, lm=42); q = lambda x0, y0, x1, y1, z0, z1: under([(x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1)])
    q(xa, ys, x9, u1, ZN, S1[1]); None if low else q(xb, ys, xa, ys, ZN, S1[1]); e1, e2 = EAST(S1[1]), EAST(z9); q(x9, u1, e1, u1, ZN, S1[1]); under([(SM[1], f2(S1[1]), S1[1]), (e1, f2(S1[1]), S1[1]), (e2, u2, z9), (SM[1], u2, z9)]); k.quad((e1, f2(S1[1]), S1[1]), (SM[1], f2(S1[1]), S1[1]), (SM[1], u1, S1[1]), (e1, u1, S1[1]), w, lm=42)
    q(x3, u2, SM[0], u2, S3[0], ZS); under([(SM[0], u2, z9), (e2, u2, z9), (XS, u2, ZS), (SM[0], u2, ZS)]); k.quad((xb, f3(xb), S3[0]), (x3, u2, S3[0]), (x3, u2, ZS), (xb, f3(xb), ZS), w, lm=42)
    # treads and risers of ground stone; the first step of all is broad, its front white plaster that flakes under a band of stone
    t = lambda x0, z0, x1, z1, h, sk='': k.box(x0, h - .043, z0, x1, h, z1, stone, r=.007, lm=34, skip=sk); r_ = lambda x0, y0, z0, x1, y1, z1, sk: k.box(x0, y0, z0, x1, y1, z1, stone, skip=sk, lm=34)
    for i in range(n - 1):
        s = low and i == 0; t(X[i], ZN - .01, X[i + 1] + .02, S1[1] + .006 if s else S1[0] + .004, A[i])
        if s: r_(X[i] + .012, .115, ZN, X[i] + .05, A[i] - .04, S1[1], 'XYz'); k.box(X[i] + .015, 0, ZN, X[i + 1] + .02, A[i] - .043, S1[1] - .002, w, skip='yYzX', lm=40); k.quad((X[i] + .0142, 0, ZN), (X[i] + .0142, 0, S1[1] - .004), (X[i] + .0142, .115, S1[1] - .004), (X[i] + .0142, .115, ZN), 'stepfront', [[0, 0], [1, 0], [1, 1], [0, 1]], 40)
        else: r_(X[i] + .015, (A[i - 1] if i else y), ZN, X[i] + .03, A[i] - .04, S1[0] + .002, 'XyYzZ')
    r_(X[-1] + .015, A[-2], ZN, X[-1] + .03, a - .04, S1[0] + .002, 'XyYzZ'); t(X[-1], ZN - .01, EAST(ZR[0]) + .01, ZR[0] + .02, a, 'zX')
    for i, z in enumerate(ZR): h0 = [a, *B][i]; zn = ZR[i + 1] + .02 if i < 2 else ZS + .01; r_(SM[1] - .002, h0, z + .015, EAST(z) + .005, B[i] - .04, z + .03, 'xXyYZ'); t(SM[1] - .004, z, EAST(zn) + .005, zn, B[i], 'X' if i < 2 else 'XZ')
    t(X3[0] - .02, S3[1] - .004, SM[1] + .02, ZS + .01, b, 'XZz')
    for i in range(7):
        r_(X3[i] - .03, [b, *C][i], S3[1] - .004, X3[i] - .015, C[i] - .04, ZS, 'xyYzZ')
        if i < 6: t(X3[i + 1] - .02, S3[1] - .004, X3[i], ZS + .01, C[i], 'Z')
    return NS(l1=l1, l2=l2, l3=l3, f1=f1, f3=f3)
def rails(k, S, l, low, foot0):
    """the hand rails of a storey and the iron under them. low: the ground's, as measured; else the same over the steps of the guessed storey"""
    A, B, C, y, X = S['A'], S['B'], S['C'], S['y'], S['X']; b = B[-1]; zr, zb = 9.147, 9.927
    # the first flight: a flat bar above and one below, the wood 13 cm over the upper; the posts at the turns stand on the last tread and on the second landing
    if low: g = .952; bar = lambda x: 1.636 + g * (x - .4)
    else: g = (A[-1] - A[0]) / (X[-1] - X[0]); bar = lambda x: l.l1(x) + .655
    mid = lambda x: bar(x) + .1925; top2 = bar(SM[0]) + .257 + .073; g2 = .73 if low else (B[2] - B[0]) / .6; c2 = lambda z: top2 - _H * math.hypot(1, g2) + g2 * (z - 9.0995); ax = lambda z: .9625 + (z - 9.146) * .054; g3 = (C[-1] - C[0]) / (X3[0] - X3[-1])
    handrail(k, [(foot0, A[0] - .01 if low else y - .005, zr), (foot0, mid(foot0), zr), (.945, mid(.945), zr)]); handrail(k, [(.9625, A[-2] - .03, 9.1395), (.9625, c2(9.1395), 9.1395), (ax(9.905), c2(9.905), 9.905)])
    b3 = lambda x: l.l3(x) + .521; c3 = lambda x: b3(x) + .200; e = HEAD - .020; handrail(k, [(1., b - .01, zb), (1., c3(1.), zb), (e, c3(e), zb)])
    a0 = foot0 + .044; flatbar(k, (a0, bar(a0), zr), (.936, bar(.936), zr)); flatbar(k, (a0, bar(a0) - .525, zr), (.936, bar(.936) - .525, zr)); xs = [.843 - .237 * i for i in range(6) if .843 - .237 * i > a0 + .085]; irons(k, xs, lambda x: bar(x) - .525, bar, 'x', zr, lambda x: mid(x) - _H * math.hypot(1, g) + .006)
    b2 = lambda z: c2(z) - .200; flatbar(k, (ax(9.19), b2(9.19), 9.19), (ax(9.9), b2(9.9), 9.9)); irons(k, (9.275, 9.51, 9.745), l.l2, b2, 'z', ax, lambda z: c2(z) - _H * math.hypot(1, g2) + .006, 1)
    flatbar(k, (.955, b3(.955), zb), (e + .04, b3(e + .04), zb)); irons(k, [.844 - .2625 * i for i in range(4)], l.l3, b3, 'x', zb, lambda x: c3(x) - _H * math.hypot(1, g3) + .006)
    return NS(c1=mid, c2=c2, c3=c3, b3=b3, top=c3(e) + _H * math.hypot(1, g3))
def guard(k, y, p, q, h, x=HEAD - .041, n=2):
    """the rail that guards a landing beside the well, from z p to z q (guessed: as those of the flights): a post at p, the wood level, a flat bar under it and one over the floor"""
    top = y + h; c = top - _H; s = np.sign(q - p); handrail(k, [(x, y - .005, p), (x, c, p), (x, c, q)]); b = top - .257 + .0; lo = b - .525; zs = [p + (q - p) * (i + .5) / n for i in range(n)]
    for v in (b, lo): flatbar(k, (x, v, p + s * .04), (x, v, q))
    irons(k, zs, lambda z: lo, lambda z: b, 'z', x, lambda z: c - _H + .006, 1); k.solid((x - .03, y, min(p, q)), (x + .05, y + 1.1, max(p, q)))
def louvres(k, r, z):
    """five panes of glass aslant in a frame of grey metal, before the dark room behind"""
    x0, x1, y0, y1 = r; m = 'mt#8d9489'; [k.box(*q, m, lm=0) for q in ((x0, y0, z, x0 + .026, y1, z + .05), (x1 - .026, y0, z, x1, y1, z + .05), (x0, y0, z, x1, y0 + .014, z + .05), (x0, y1 - .014, z, x1, y1, z + .05))]; h = (y1 - y0 - .03) / 5
    for i in range(5): y = y0 + .016 + h * i; k.quad((x1 - .026, y, z + .008), (x0 + .026, y, z + .008), (x0 + .026, y + h * 1.02, z + .040), (x1 - .026, y + h * 1.02, z + .040), 'mt#14181a', lm=0); k.box(x0 + .026, y - .001, z + .004, x1 - .026, y + .004, z + .009, 'mt#59645f', lm=0)
    k.quad((x1, y0, z + .055), (x0, y0, z + .055), (x0, y1, z + .055), (x1, y1, z + .055), 'mt#0d0e0d', lm=0)
def ceilinglamp(k, y):
    """a brass rose on the ceiling, in it a white tube bent in a U, aslant (19/10/2004, May 2014)"""
    k.lathe([(.001, y - .034), (.030, y - .033), (.046, y - .026), (.060, y - .015), (.086, y - .010), (.090, y - .004), (.090, y)], 'gl#a9812e', 26); k.lathe([(.024, y - .034), (.026, y - .052), (.020, y - .056), (.001, y - .056)], 'pl#ece8dc', 14)
    d = nrm(np.array([.42, -.38, -.82])); s = nrm(np.cross(d, [0, 1., 0])); o = np.array([0, y - .045, 0]); k.cyl(o, o + d * .055, .020, 'pl#efeee6', n=14); a = o + d * .05; P = [a + s * .0115, a + s * .0115 + d * .12, a + s * .009 + d * .134, a + d * .140, a - s * .009 + d * .134, a - s * .0115 + d * .12, a - s * .0115]; k.tube([tuple(q) for q in P], .0072, 'pl#f7f6ef', n=8)
