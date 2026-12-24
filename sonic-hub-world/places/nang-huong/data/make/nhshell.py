"""walls, floors, ceilings, glass walls, doors and windows"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make']
from kit import *; from things import *; from nhplan import *
def face(k, side, c, a0, a1, mat, holes=(), y0=0, y1=None, lm=None, **o):
    """a wall's face in the plane c, from a0 to a1, looking to 'S' (+z) 'N' (-z) 'E' (+x) 'W' (-x); holes (a0, a1, y0, y1)"""
    y1 = D.H if y1 is None else y1; W, H = a1 - a0, y1 - y0
    o_, u, f = dict(S=((a0, y0, c), (1, 0, 0), lambda h: (h[0] - a0, h[1] - a0)), N=((a1, y0, c), (-1, 0, 0), lambda h: (a1 - h[1], a1 - h[0])), E=((c, y0, a1), (0, 0, -1), lambda h: (a1 - h[1], a1 - h[0])), W=((c, y0, a0), (0, 0, 1), lambda h: (h[0] - a0, h[1] - a0)))[side]
    k.panel(o_, u, (0, 1, 0), W, H, mat, [(f(h)[0], h[2] - y0, f(h)[1], h[3] - y0) for h in holes], lm=lm, **o)
def floor(k, r, mat, y=0, holes=(), lm=None, **o): x0, z0, x1, z1 = r; k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, [(h[0] - x0, z1 - h[3], h[2] - x0, z1 - h[1]) for h in holes], lm=lm, **o)
def ceil(k, r, mat, y=None, holes=(), lm=None, **o): x0, z0, x1, z1 = r; k.panel((x0, D.H if y is None else y, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, mat, [(h[0] - x0, h[1] - z0, h[2] - x0, h[3] - z0) for h in holes], lm=lm, **o)
def reveal(k, ax, c0, c1, h, mat, sill=None, lm=40):
    """the inner sides of an opening through a wall from c0 to c1; ax: the way the wall runs"""
    a0, a1, y0, y1 = h
    if ax == 'x': face(k, 'E', a0, c0, c1, mat, y0=y0, y1=y1, lm=lm); face(k, 'W', a1, c0, c1, mat, y0=y0, y1=y1, lm=lm); r = (a0, c0, a1, c1)
    else: face(k, 'S', a0, c0, c1, mat, y0=y0, y1=y1, lm=lm); face(k, 'N', a1, c0, c1, mat, y0=y0, y1=y1, lm=lm); r = (c0, a0, c1, a1)
    ceil(k, r, mat, y1, lm=lm); y0 > 0 and floor(k, r, sill or mat, y0, lm=lm)
def along(k, ax, c=0, y=0, s=1):
    """a frame whose x runs along the wall (x or z), its z out of it"""
    m = np.eye(4)
    if ax == 'x': m[2, 2] = s; m[:3, 3] = 0, y, c
    else: m[:3, 0] = 0, 0, 1; m[:3, 2] = -s, 0, 0; m[:3, 3] = c, y, 0
    return k.at(m=m)
def skirt(k, side, c, a0, a1, gaps=(), h=.1, t=.014, mat='skirt', y=0):
    s = {'S': 1, 'N': -1, 'E': 1, 'W': -1}[side]; cur = a0
    for g0, g1 in sorted(gaps) + [(a1, a1)]:
        if g0 - cur > .02: q = (cur, y, c, g0, y + h, c + s * t) if side in 'SN' else (c, y, cur, c + s * t, y + h, g0); k.box(*q, mat, r=.004, grain='x' if side in 'SN' else 'z', lm=30, skip='y')
        cur = max(cur, g1)
def casing(k, ax, c0, c1, h, mat='whitedoor', w=.05, out=.016, t=.035):
    """a door's lining and the boards round it on both sides"""
    a0, a1, y0, y1 = h; f = (lambda a, y, c, b, z, d: k.box(a, y, c, b, z, d, mat, r=.004)) if ax == 'x' else (lambda a, y, c, b, z, d: k.box(c, y, a, d, z, b, mat, r=.004))
    f(a0, 0, c0 - out, a0 + t, y1, c1 + out); f(a1 - t, 0, c0 - out, a1, y1, c1 + out); f(a0, y1 - t, c0 - out, a1, y1, c1 + out)
    for c, d in ((c0 - out, c0), (c1, c1 + out)): f(a0 - w, 0, c, a0, y1 + w, d); f(a1, 0, c, a1 + w, y1 + w, d); f(a0, y1, c, a1, y1 + w, d)
def whiteleaf(k, w, h, knob=True):
    """a white door leaf with one long raised panel; hinge at x 0"""
    leaf(k, w, h, 'whitedoor', [rect(.12, .16, w - .12, h - .16)], t=.038, deep=.004)
    for s in (1, -1): k.cyl((w - .06, .98, s * .019), (w - .06, .98, s * .045), .012, 'steel', n=10, caps=False); k.ball(w - .06, .98, s * .062, .025, 'steel', 14, 8)
def recess(k, r, top, ph):
    """a hole in the low ceiling, its lip, the hidden shelf behind it where the tubes lie, and the higher ceiling"""
    x0, z0, x1, z1 = r; H, L, G, T = D.H, D.LIP, D.COVE, D.H2; hh = H + L
    for side, c, a0, a1 in (('E', x0, z0, z1), ('W', x1, z0, z1), ('S', z0, x0, x1), ('N', z1, x0, x1)): s = {'E': 'W', 'W': 'E', 'S': 'N', 'N': 'S'}[side]; face(k, side, c, a0, a1, 'ceilw', y0=H, y1=hh, lm=60)
    X0, Z0, X1, Z1 = x0 - G, z0 - G, x1 + G, z1 + G; floor(k, (X0, Z0, X1, Z1), 'ceilw', y=hh, holes=[r], lm=30)
    for side, c, a0, a1 in (('E', X0, Z0, Z1), ('W', X1, Z0, Z1), ('S', Z0, X0, X1), ('N', Z1, X0, X1)): face(k, side, c, a0, a1, 'ceilw', y0=hh, y1=T, lm=40)
    ceil(k, (X0, Z0, X1, Z1), top, T, lm=70)
    n = 'cove' if ph != 'trong' else None; g = G * .55; y = hh + .025
    for a, b in (((x0 - g, z0), (x0 - g, z1)), ((x1 + g, z0), (x1 + g, z1)), ((x0, z0 - g), (x1, z0 - g)), ((x0, z1 + g), (x1, z1 + g))):
        a, b = np.array([a[0], y, a[1]]), np.array([b[0], y, b[1]]); k.cyl(a, b, .012, 'tubew' if 0 else 'white', n=6, caps=False); k.lamp('cove' + r_name(r), 2, a, b - a, r=.012)
def r_name(r): return {D.RD: 'd', D.RL: 'l', D.RF: 'f'}.get(r, 'p')
def glasswall(k, g, open_=(), handles=()):
    """four white sliding leaves on two tracks in their frame, on the wooden step; open_: how far each is slid (m)"""
    z0, z1, y0, y1 = g; y0 = D.SILL; c = -.06
    with along(k, 'z', c):                                                        # x runs along z; its z looks to -x (outside): so inside is -z
        b = lambda *q, m='upvc', r=.004: k.box(*q, m, r=r, lm=0); b(z0, y0, -.045, z0 + .05, y1, .045); b(z1 - .05, y0, -.045, z1, y1, .045); b(z0 + .05, y1 - .05, -.045, z1 - .05, y1, .045); b(z0 + .05, y0, -.045, z1 - .05, y0 + .045, .045)
        n = 4; w = (z1 - z0 - .1) / n; h0, h1 = y0 + .045, y1 - .05
        for i in range(n):
            q = z0 + .05 + i * w + (open_[i] if i < len(open_) else 0); d = -.02 if i in (1, 2) else .02; s = .065; a, e = q - (.03 if i else 0), q + w + (.03 if i < n - 1 else 0)
            b(a, h0, d - .016, a + s, h1, d + .016); b(e - s, h0, d - .016, e, h1, d + .016); b(a + s, h1 - s, d - .016, e - s, h1, d + .016); b(a + s, h0, d - .016, e - s, h0 + s * 1.15, d + .016); k.quad((a + s, h0 + s, d), (e - s, h0 + s, d), (e - s, h1 - s, d), (a + s, h1 - s, d), 'glassd', lm=0)
            if i in (1, 2): x = e - s / 2 if i == 1 else a + s / 2; k.box(x - .012, 1.0, d - .03, x + .012, 1.16, d - .016, 'steel', r=.003, lm=0); k.tube([(x, 1.03, d - .028), (x, 1.03, d - .055), (x, 1.13, d - .055), (x, 1.13, d - .028)], .005, 'steel', n=6)
    # the wooden step before it
    k.box(-.10, 0, z0 - .02, .115, D.SILL, z1 + .02, 'joind', r=.006, grain='z')
    for i in range(n):                                                                 # (a leaf slid behind its neighbour leaves a way out)
        a = z0 + .05 + i * w; o = open_[i] if i < len(open_) else 0
        if not o: k.solid((-.16, 0, a - (.05 if i == 0 else 0)), (.02, 2.1, a + w + (.05 if i == n - 1 else 0)))
def barwindow(k, ax, c, w, out, mat='upvc', bars=11):
    """a sliding window with level bars before it; out: which way is outside (+1, -1)"""
    a0, a1, y0, y1 = w
    with along(k, ax, c + out * .07, s=1):
        b = lambda *q, m='offwhite': k.box(*q, m, r=.003, lm=0); m = (a0 + a1) / 2; tr = y0 + (y1 - y0) * .42
        b(a0, y0, -.03, a0 + .045, y1, .03); b(a1 - .045, y0, -.03, a1, y1, .03); b(a0 + .045, y1 - .045, -.03, a1 - .045, y1, .03); b(a0 + .045, y0, -.03, a1 - .045, y0 + .045, .03); b(a0 + .045, tr - .025, -.03, a1 - .045, tr + .025, .03)
        for x0, x1, d in ((a0 + .045, m + .02, .012), (m - .02, a1 - .045, -.012)):
            for q0, q1 in ((y0 + .045, tr - .025), (tr + .025, y1 - .045)): b(x0, q0, d - .01, x0 + .035, q1, d + .01); b(x1 - .035, q0, d - .01, x1, q1, d + .01); b(x0 + .035, q1 - .03, d - .01, x1 - .035, q1, d + .01); b(x0 + .035, q0, d - .01, x1 - .035, q0 + .03, d + .01); k.quad((x0 + .03, q0 + .02, d), (x1 - .03, q0 + .02, d), (x1 - .03, q1 - .02, d), (x0 + .03, q1 - .02, d), 'glassd', lm=0)
    with along(k, ax, c - out * .0, s=1):
        k.box(a0, y0, -.008, a0 + .02, y1, .008, 'cream', lm=0); k.box(a1 - .02, y0, -.008, a1, y1, .008, 'cream', lm=0)
        for y in np.linspace(y0 + .04, y1 - .05, bars): k.box(a0 + .02, y - .006, -.006, a1 - .02, y + .006, .006, 'cream', lm=0)
def frontdoor(k, open_=0):
    """dark red, two unequal leaves in a broad frame on the hall's side: two rows of panels on the wide leaf, one on the narrow"""
    a0, a1, y0, y1 = D.DF; x = D.HALL[2]; m = 'darkw'; f = .05; f_ = lambda *q, **o: k.box(*q, m, r=.006, **o)
    f_(x - .02, 0, a0, x + .16, y1, a0 + f, grain='y'); f_(x - .02, 0, a1 - f, x + .16, y1, a1, grain='y'); f_(x - .02, y1 - f, a0 + f, x + .16, y1, a1 - f, grain='z'); [f_(x - .022, 0, q, x, y1 + .05, q + .05, grain='y') for q in (a0 - .05, a1)]; f_(x - .022, y1, a0, x, y1 + .05, a1, grain='z')
    s = 5.83; h = y1 - f - .01; W1, W2 = s - a0 - f, a1 - f - s
    with k.at(x + .03, .005, a0 + f, ry=-90):                                     # wide leaf: its x runs along +z, seen from the hall it is the left one
        c = W1 / 2; leaf(k, W1 - .003, h, m, [rect(.10, 1.03, c - .05, h - .13), rect(c + .05, 1.03, W1 - .10, h - .13), rect(.10, .16, c - .05, .86), rect(c + .05, .16, W1 - .10, .86)], t=.045)
    with k.at(x + .03, .005, a1 - f, ry=-90 + (open_ and -100)):
        with k.at(-W2 if not open_ else -W2, 0, 0): leaf(k, W2 - .003, h, m, [rect(.09, 1.03, W2 - .09, h - .13), rect(.09, .16, W2 - .09, .86)], t=.045, handle=(.055, 1.0))
    with along(k, 'z', x): k.cyl((s - .03, .1, .0), (s - .03, 2.08, .0), .008, 'iron', n=6, caps=False); [k.box(s - .045, q, -.012, s - .015, q + .05, .012, 'iron', lm=0) for q in (.12, .7, 1.15, 1.6, 2.0)]
    k.solid((x - .02, 0, a0), (x + .16, 2.2, a1))
def shell(k, ph):
    X, Z = D.HALL[2], D.HALL[3]; wall = 'wallw' if ph == 'trong' else 'green'; room = 'greyw' if ph != 'trong' else 'wallw'; top = 'sky' if ph == 'trong' else 'green'; P, Q = D.PIER, D.PIL; H = D.H; T = D.T; wx, wz = D.WCX, D.WCZ
    with k.light(70):
        kf = D.KF; floor(k, (0, 0, X, Z), 'boards', holes=[(wx, 0, X, wz), (kf, wz, X, Q[3]), (6.05, Q[3], X, 6.57)], turn=1); floor(k, (kf, wz, X, Q[3]), 'greyg'); floor(k, (6.05, Q[3], X, 6.57), 'blackg', y=.002)
        late = ph in ('n19', 'n23'); rs = (D.RD, D.RL) if late else (D.RD, D.RL, D.RF); ceil(k, (0, 0, X, Z), 'ceilw', holes=[*rs, (wx, 0, X, wz)])
        for r in rs: recess(k, r, top, ph)
        # the street's side with its two glass walls and the pier between
        for a0, a1, g in ((0, P[1], D.GD), (P[3], Z, D.GL)): face(k, 'E', 0, a0, a1, wall, [(g[0], g[1], 0, g[3])]); reveal(k, 'z', -.12, 0, (g[0], g[1], 0, g[3]), wall, lm=24)
        face(k, 'N', P[1], P[0], P[2], wall); face(k, 'E', P[2], P[1], P[3], wall); face(k, 'S', P[3], P[0], P[2], wall)
        face(k, 'N', Z, 0, X, wall, [D.DP]); face(k, 'W', X, Q[3], Z, wall, [D.DF])
        face(k, 'S', 0, 0, wx, wall, [D.D1, D.D2]); face(k, 'W', wx, 0, wz, wall, [D.DW]); face(k, 'S', wz, wx, X, wall); face(k, 'W', X, wz, Q[1], wall); face(k, 'N', Q[1], Q[0], X, wall); face(k, 'W', Q[0], Q[1], Q[3], wall); face(k, 'S', Q[3], Q[0], X, wall)
    # skirting
    e = .05; skirt(k, 'N', Z, 0, X, [(D.DP[0] - e, D.DP[1] + e)]); skirt(k, 'W', X, Q[3], Z, [(D.DF[0] - e, D.DF[1] + e)]); skirt(k, 'S', 0, 0, wx, [(D.D1[0] - e, D.D1[1] + e), (D.D2[0] - e, D.D2[1] + e)]); skirt(k, 'W', wx, 0, wz, [(D.DW[0] - e, D.DW[1] + e)]); skirt(k, 'S', P[3], 0, P[2]); skirt(k, 'E', P[2], P[1], P[3]); skirt(k, 'N', P[1], 0, P[2]); skirt(k, 'W', Q[0], Q[1], Q[3]); skirt(k, 'S', Q[3], Q[0], X)
    glasswall(k, D.GD, (0, 0, .86, 0)); glasswall(k, D.GL, (.70, 0, 0, 0))
    if late:
        for x, z in ((5.35, 5.45), (6.35, 5.45), (5.35, 6.2), (6.35, 7.4)): k.cyl((x, H, z), (x, H - .006, z), .055, 'white', n=20); k.cyl((x, H - .0065, z), (x, H - .008, z), .042, 'spot', n=18); k.lamp('spot', 0, (x, H - .05, z), r=.035)
    for r, m in ((D.CR, room), (D.SR, room)):
        x0, z0, x1, z1 = r; h = 2.66
        with k.light(52):
            floor(k, r, 'boards', turn=1); ceil(k, r, 'ceilw', h); w = D.WCR if r is D.CR else D.WSR; d = D.D1 if r is D.CR else D.D2; face(k, 'S', z0, x0, x1, m, [w], y1=h); face(k, 'N', z1, x0, x1, m, [d], y1=h); face(k, 'E', x0, z0, z1, m, y1=h); face(k, 'W', x1, z0, z1, m, y1=h); reveal(k, 'x', z0 - .2, z0, w, m); reveal(k, 'x', z1, 0, d, 'whitedoor', lm=0); floor(k, (d[0], z1, d[1], 0), 'boards', turn=1)
        skirt(k, 'S', z0, x0, x1); skirt(k, 'N', z1, x0, x1, [(d[0] - e, d[1] + e)]); skirt(k, 'E', x0, z0, z1); skirt(k, 'W', x1, z0, z1); barwindow(k, 'x', z0 - .04, w, -1); casing(k, 'x', z1, 0, d)
    x0, z0, x1, z1 = D.PR
    with k.light(52):
        L = D.PLOW; pas = D.PAS; w = D.WPR; floor(k, D.PR, 'boards', turn=1); ceil(k, (L, z0, x1, z1), 'ceilw', H); ceil(k, (x0, z0, L, z1), 'ceilw', D.H2); face(k, 'W', L, z0, z1, 'ceilw', y0=H, y1=D.H2); face(k, 'S', z0, x0, x1, wall, [D.DP], y1=D.H2); face(k, 'N', z1, x0, x1, wall, [w], y1=D.H2); face(k, 'E', x0, z0, z1, wall, y1=D.H2); face(k, 'W', x1, z0, z1, wall, [pas]); reveal(k, 'x', z1, z1 + .2, w, wall); reveal(k, 'x', Z, z0, D.DP, 'whitedoor', lm=0); floor(k, (D.DP[0], Z, D.DP[1], z0), 'boards', turn=1); floor(k, (x1, pas[0], D.CL[0], pas[1]), 'boards', turn=1); floor(k, (wx, D.DW[0], D.WC[0], D.DW[1]), 'blackg', y=.006, lm=30); reveal(k, 'z', x1, D.CL[0], pas, wall, lm=30)
        c = D.CL; floor(k, c, 'boards', turn=1); ceil(k, c, 'ceilw', H); face(k, 'S', c[1], c[0], c[2], wall); face(k, 'N', c[3], c[0], c[2], wall); face(k, 'E', c[0], c[1], c[3], wall, [pas]); face(k, 'W', c[2], c[1], c[3], wall)
    skirt(k, 'S', z0, x0, x1, [(D.DP[0] - e, D.DP[1] + e)]); skirt(k, 'N', z1, x0, x1); skirt(k, 'E', x0, z0, z1); skirt(k, 'W', x1, z0, z1, [pas[:2]]); barwindow(k, 'x', z1 + .04, w, 1); casing(k, 'x', Z, z0, D.DP); casing(k, 'z', wx, D.WC[0], D.DW)
    # the bathroom behind the kitchen: beige to the hip, a band, white above
    x0, z0, x1, z1 = D.WC
    with k.light(44):
        floor(k, D.WC, 'bathfl', y=.015); ceil(k, D.WC, 'ceilw', 2.4)
        for s, c, a, b, hs in (('S', z0, x0, x1, []), ('N', z1, x0, x1, []), ('E', x0, z0, z1, [D.DW]), ('W', x1, z0, z1, [])): lo = [(h[0], h[1], h[2], h[3]) for h in hs]; face(k, s, c, a, b, 'wallfoot', lo, y1=.95); face(k, s, c, a, b, 'bathband', lo, y0=.95, y1=1.05, uv0=(0, 0)); face(k, s, c, a, b, 'walltop', lo, y0=1.05, y1=2.4)
    k.box(wx, 0, D.DW[0], x0, .03, D.DW[1], 'greyg', r=.004)
    frontdoor(k, ph == 'n23'); [k.box(*q, 'joind', r=.003, lm=0) for q in ((6.02, 0, D.PIL[3], 6.05, .004, 6.60), (6.05, 0, 6.57, X, .004, 6.60))]
    X1 = X + .20; Y = 2.5
    with k.light(40): floor(k, (X1, 4.5, X1 + 2.6, 7.4), 'greyg', y=-.01); ceil(k, (X1, 4.5, X1 + 2.6, 7.4), 'ceilw', Y); face(k, 'W', X1 + 2.6, 4.5, 7.4, 'wallw', y1=Y); face(k, 'S', 4.5, X1, X1 + 2.6, 'wallw', y1=Y); face(k, 'N', 7.4, X1, X1 + 2.6, 'wallw', y1=Y); face(k, 'E', X1, 4.5, 7.4, 'wallw', [D.DF], y1=Y)
    # doors as they mostly stand: corner room and second room ajar inwards, parents' open into the room, the WC's ajar
    with k.at(D.D1[1] - .035, .008, D.CR[3] - .02, ry=96): whiteleaf(k, .745, 2.03)
    with k.at(D.D2[0] + .035, .008, D.SR[3] - .02, ry=84 if ph != 'trong' else 2): whiteleaf(k, .75, 2.03)
    with k.at(D.DP[1] - .035, .008, D.PR[1] + .02, ry=-62): whiteleaf(k, .745, 2.03)
    with k.at(D.WC[0] + .02, .035, D.DW[0] + .035, ry=-22): whiteleaf(k, .6, 2.0)
def wallsolids(k):
    """the walls as the walker meets them"""
    X, Z = D.HALL[2], D.HALL[3]; s = lambda x0, z0, x1, z1, y0=0, y1=2.6: k.solid((x0, y0, z0), (x1, y1, z1)); P, Q = D.PIER, D.PIL; wx, wz = D.WCX, D.WCZ
    s(-.12, -.2, 0, D.GD[0]); s(-.12, D.GD[1], P[2], D.GL[0]) if 0 else None; s(-.12, P[1] - .2, 0, P[1]); s(P[0] - .12, P[1], P[2], P[3]); s(-.12, P[3], 0, D.GL[0]); s(-.12, D.GL[1], 0, Z + .2)
    for a, b in ((-.3, D.D1[0]), (D.D1[1], D.D2[0]), (D.D2[1], X + .2)): s(a, D.CR[3], b, 0)
    for a, b in ((-.3, D.DP[0]), (D.DP[1], X + .2)): s(a, Z, b, D.PR[1])
    s(X, wz, X + .2, D.DF[0]); s(X, D.DF[1], X + .2, Z); s(*Q); s(wx, 0, D.WC[0], D.DW[0]); s(wx, D.DW[1], D.WC[0], wz); s(wx, D.WC[3], X, wz); s(X, 0, X + .2, wz)
    s(-.4, -4.0, X + .2, D.CR[1]); s(-.4, D.CR[1], D.CR[0], D.CR[3]); s(D.CR[2], D.CR[1], D.SR[0], D.CR[3]); s(D.SR[2], D.SR[1], X + .2, D.SR[3])
    s(-.4, D.PR[1], D.PR[0], D.PR[3]); s(-.4, D.PR[3], D.PR[2] + .2, D.PR[3] + .2); s(D.PR[2], D.PR[1], D.CL[0], D.PAS[0]); s(D.PR[2], D.PAS[1], D.CL[0], D.PR[3]); s(D.CL[0], D.CL[3], X + .2, D.CL[3] + .1); s(X, Z, X + .2, D.CL[3] + .1)
