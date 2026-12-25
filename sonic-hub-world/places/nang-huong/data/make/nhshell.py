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
def skirt(k, side, c, a0, a1, gaps=(), h=.092, t=.013, mat='skirt', y=0):
    """a skirting board with a thinner lip along its top"""
    s = {'S': 1, 'N': -1, 'E': 1, 'W': -1}[side]; cur = a0; b = lambda y0, y1, d, g0, g1, **o: k.box(*((g0, y0, c, g1, y1, c + s * d) if side in 'SN' else (c, y0, g0, c + s * d, y1, g1)), mat, grain='x' if side in 'SN' else 'z', skip='y', **o)
    for g0, g1 in sorted(gaps) + [(a1, a1)]:
        if g0 - cur > .02: b(y, y + h * .84, t, cur, g0, r=.003, lm=30); b(y + h * .84, y + h, t * .55, cur, g0, r=.003, lm=0)
        cur = max(cur, g1)
CASE = ((.052, .070, .022), (.022, .052, .013), (.000, .022, .018))           # the moulding round a door: from, to (outward from the opening), how far it stands out
def casing(k, ax, c0, c1, h, mat='creamdoor', t=.03):
    """a door's lining with its stop, and the stepped moulding round it on both sides"""
    a0, a1, y0, y1 = h; f = (lambda a, y, c, b, z, d, r=.003, lm=0: k.box(a, y, c, b, z, d, mat, r=r, lm=lm)) if ax == 'x' else (lambda a, y, c, b, z, d, r=.003, lm=0: k.box(c, y, a, d, z, b, mat, r=r, lm=lm))
    f(a0, 0, c0 - .004, a0 + t, y1, c1 + .004, lm=30); f(a1 - t, 0, c0 - .004, a1, y1, c1 + .004, lm=30); f(a0 + t, y1 - t, c0 - .004, a1 - t, y1, c1 + .004, lm=30)
    m = (c0 + c1) / 2; f(a0 + t, 0, m - .02, a0 + t + .011, y1 - t, m + .02); f(a1 - t - .011, 0, m - .02, a1 - t, y1 - t, m + .02); f(a0 + t, y1 - t - .011, m - .02, a1 - t, y1 - t, m + .02)
    for q0, q1, d in CASE:
        for c, e in ((c0 - d, c0), (c1, c1 + d)): f(a0 - q1, 0, c, a0 - q0, y1 + q1, e, .004); f(a1 + q0, 0, c, a1 + q1, y1 + q1, e, .004); f(a0 - q0, y1 + q0, c, a1 + q0, y1 + q1, e, .004)
def knob(k, x, y, s):
    """a round steel knob with its lock on a plate"""
    with k.at(x, y, s * .019, ry=0 if s > 0 else 180): put_(k, lambda: k.lathe([(.034, 0), (.034, .006), (.026, .012), (.013, .016), (.013, .034), (.022, .040), (.029, .052), (.030, .064), (.024, .076), (.012, .082), (.011, .078), (1e-4, .078)], 'steel', 20), rx=90)
def put_(k, f, *p, **q):
    with k.at(*p, **q): f()
def whiteleaf(k, w, h, knob_=True):
    """a cream door leaf with one long raised panel; hinge at x 0"""
    leaf(k, w, h, 'creamdoor', [rect(.11, .15, w - .11, h - .14)], t=.038, deep=.006); [knob(k, w - .058, .96, s) for s in (1, -1)]
def recess(k, r, top, ph):
    """a hole in the low ceiling, its lip, the hidden shelf behind it where the tubes lie, and the higher ceiling"""
    x0, z0, x1, z1 = r; H, L, G, T = D.H, D.LIP, D.COVE, D.H2; hh = H + L
    for side, c, a0, a1 in (('E', x0, z0, z1), ('W', x1, z0, z1), ('S', z0, x0, x1), ('N', z1, x0, x1)): s = {'E': 'W', 'W': 'E', 'S': 'N', 'N': 'S'}[side]; face(k, side, c, a0, a1, 'ceilw', y0=H, y1=hh, lm=60)
    X0, Z0, X1, Z1 = x0 - G, z0 - G, x1 + G, z1 + G; floor(k, (X0, Z0, X1, Z1), 'ceilw', y=hh, holes=[r], lm=30)
    for side, c, a0, a1 in (('E', X0, Z0, Z1), ('W', X1, Z0, Z1), ('S', Z0, X0, X1), ('N', Z1, X0, X1)): face(k, side, c, a0, a1, 'ceilw', y0=hh, y1=T, lm=40)
    ceil(k, (X0, Z0, X1, Z1), top, T, lm=70)
    n = 'cove' if ph != 'trong' else None; g = G * .55; y = hh + .025
    for a, b in (((x0 - g, z0), (x0 - g, z1)), ((x1 + g, z0), (x1 + g, z1)), ((x0, z0 - g), (x1, z0 - g)), ((x0, z1 + g), (x1, z1 + g))):
        a, b = np.array([a[0], y, a[1]]), np.array([b[0], y, b[1]]); k.cyl(a, b, .012, 'white', n=6, caps=False); k.lamp('cove' + r_name(r), 2, a, b - a, r=.012)
def r_name(r): return {D.RD: 'd', D.RL: 'l', D.RF: 'f'}.get(r, 'p')
def glasswall(k, g, leaves, lock=None):
    """white sliding leaves in their frame on a wooden step with a moulded front, each as wide and where the photographs of 19/11/2013, 2/2/2014 and 4/7/2014 have it. leaves: (from, to, 0 on the room's track | 1 on the outer); lock: where the plate with its lever is"""
    z0, z1, y0, y1 = g; y0 = D.SILL
    with along(k, 'z', -.06):                                                     # x runs along z; its z looks to -x (outside): so inside is -z
        b = lambda *q, m='upvc', r=.004, **o: k.box(*q, m, r=r, lm=0, **o); b(z0, y0, -.048, z0 + .035, y1, .045); b(z1 - .05, y0, -.048, z1, y1, .045); b(z0 + .035, y1 - .05, -.048, z1 - .05, y1, .045); b(z0 + .035, y0, -.048, z1 - .05, y0 + .042, .045)
        h0, h1, s, f = y0 + .042, y1 - .045, .092, .100
        for a, e, t in leaves:
            d = .022 if t else -.022; b(a, h0, d - .017, a + s, h1, d + .017); b(e - s, h0, d - .017, e, h1, d + .017); b(a + s, h1 - s, d - .017, e - s, h1, d + .017); b(a + s, h0, d - .017, e - s, h0 + f, d + .017); k.quad((a + s, h0 + f, d), (e - s, h0 + f, d), (e - s, h1 - s, d), (a + s, h1 - s, d), 'glassd', lm=0)
            for q in ((a + s, h0 + f, a + s + .004, h1 - s), (e - s - .004, h0 + f, e - s, h1 - s), (a + s, h0 + f, e - s, h0 + f + .004)): k.box(q[0], q[1], d - .0165, q[2], q[3], d - .012, 'dark', lm=0)                    # the seal round the pane
        if lock: z, y = lock; f_ = -.022 - .017; b(z - .017, y - .10, f_ - .009, z + .017, y + .115, f_, m='pl#e4e6e6'); k.cyl((z, y - .055, f_ - .009), (z, y - .055, f_ - .034), .008, 'steelm', n=10); k.box(z - .098, y - .063, f_ - .040, z + .009, y - .047, f_ - .028, 'steelm', r=.004, lm=0); k.box(z - .003, y + .050, f_ - .0098, z + .003, y + .074, f_ - .009, 'dark', lm=0)
    # the step: a board with a nose, a bead under it, a low strip at the riser's foot
    q = lambda x0, y_, x1, y2, r: k.box(x0, y_, z0 - .02, x1, y2, z1 + .02, 'joind', r=r, grain='z'); q(-.10, y0 - .028, .118, y0, .010); q(-.10, D.BF, .022, y0 - .028, .002); q(.022, y0 - .050, .040, y0 - .032, .008); q(.022, 0, .038, .046, .006)
    for a, e, t in leaves: k.solid((-.16, 0, a - .02), (.02, 2.1, e + .02))
def barwindow(k, ax, c, w, out):
    """a window of ivory aluminium: two sliding panes over a lower fixed one, level bars before all of it on the room's side; out: which way is outside (+1, -1)"""
    a0, a1, y0, y1 = w; m_ = 'ivory'
    with along(k, ax, c + out * .07, s=1):
        b = lambda *q, m=m_: k.box(*q, m, r=.003, lm=0); m = (a0 + a1) / 2; tr = y0 + (y1 - y0) * .345; e = .04
        b(a0, y0, -.035, a0 + e, y1, .035); b(a1 - e, y0, -.035, a1, y1, .035); b(a0 + e, y1 - e, -.035, a1 - e, y1, .035); b(a0 + e, y0, -.035, a1 - e, y0 + e, .035); b(a0 + e, tr - .028, -.035, a1 - e, tr + .028, .035)
        k.quad((a0 + e, y0 + e, 0), (a1 - e, y0 + e, 0), (a1 - e, tr - .028, 0), (a0 + e, tr - .028, 0), 'glassd', lm=0)
        for x0, x1, d in ((a0 + e, m + .024, .014), (m - .024, a1 - e, -.014)): q0, q1 = tr + .028, y1 - e; g = .044; b(x0, q0, d - .012, x0 + g, q1, d + .012); b(x1 - g, q0, d - .012, x1, q1, d + .012); b(x0 + g, q1 - .036, d - .012, x1 - g, q1, d + .012); b(x0 + g, q0, d - .012, x1 - g, q0 + .036, d + .012); k.quad((x0 + g, q0 + .03, d), (x1 - g, q0 + .03, d), (x1 - g, q1 - .03, d), (x0 + g, q1 - .03, d), 'glassd', lm=0)
        b(m - .012, y1 - e - .30, -out * .014 - .016, m + .012, y1 - e - .22, -out * .014 + .016, m='steel')
    with along(k, ax, c - out * .0, s=1):
        [k.box(x - .012, y0, -.004, x + .012, y1, .004, m_, lm=0) for x in (a0 + .014, a1 - .014, a0 + .11, a1 - .11)]
        for y in np.arange(y0 + .02, y1 - .06, .10): k.cyl((a0, y, 0), (a1, y, 0), .0055, m_, n=6, caps=False)
def frontdoor(k, open_=0):
    """dark red, two unequal leaves in a broad frame on the hall's side: two rows of panels on the wide leaf, one on the narrow"""
    a0, a1, y0, y1 = D.DF; x = D.HALL[2]; m = 'darkw'; f = .05; f_ = lambda *q, **o: k.box(*q, m, r=.006, **o)
    f_(x - .02, 0, a0, x + .16, y1, a0 + f, grain='y'); f_(x - .02, 0, a1 - f, x + .16, y1, a1, grain='y'); f_(x - .02, y1 - f, a0 + f, x + .16, y1, a1 - f, grain='z'); [f_(x - .022, 0, q, x, y1 + .05, q + .05, grain='y') for q in (a0 - .05, a1)]; f_(x - .022, y1, a0, x, y1 + .05, a1, grain='z')
    s = 5.83; h = y1 - f - .01; W1, W2 = s - a0 - f, a1 - f - s
    with k.at(x + .03, .005, a0 + f, ry=-90):                                     # wide leaf: its x runs along +z, seen from the hall it is the left one
        c = W1 / 2; leaf(k, W1 - .003, h, m, [rect(.10, 1.03, c - .05, h - .13), rect(c + .05, 1.03, W1 - .10, h - .13), rect(.10, .16, W1 - .10, .83)], t=.045); k.box(.12, .922, .0445, W1 - .12, .931, .0455, 'pl#24100c', lm=0)
    with k.at(x + .03, .005, a1 - f, ry=-90 + (open_ and -100)):
        with k.at(-W2 if not open_ else -W2, 0, 0): leaf(k, W2 - .003, h, m, [rect(.09, 1.03, W2 - .09, h - .13), rect(.09, .16, W2 - .09, .83)], t=.045, handle=(.055, 1.0)); k.box(.11, .922, .0445, W2 - .11, .931, .0455, 'pl#24100c', lm=0)
    with along(k, 'z', x): k.cyl((s - .03, .1, .0), (s - .03, 2.08, .0), .008, 'iron', n=6, caps=False); [k.box(s - .045, q, -.012, s - .015, q + .05, .012, 'iron', lm=0) for q in (.12, .7, 1.15, 1.6, 2.0)]
    k.solid((x - .02, 0, a0), (x + .16, 2.2, a1))
def rot45floor(k, r, mat, y, lm=None):
    """a floor whose tiles lie cornerwise"""
    x0, z0, x1, z1 = r; P = np.array([[x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0]]); q = P[:, [0, 2]]; c = math.sqrt(.5); k.add(P, np.tile([0., 1, 0], (4, 1)), np.c_[(q[:, 0] - q[:, 1]) * c, (q[:, 0] + q[:, 1]) * c], [[0, 1, 2], [0, 2, 3]], mat, np.c_[q[:, 0], -q[:, 1]], lm)
def spotin(k, x, y, z, r=.05, lit=True): k.cyl((x, y, z), (x, y - .006, z), r + .008, 'white', n=20); k.cyl((x, y - .0065, z), (x, y - .008, z), r - .010, 'spot', n=18); lit and k.lamp('spot', 1, (x - .04, y - .012, z - .04), (.08, 0, 0), (0, 0, .08))
def shell(k, ph):
    X, Z = D.HALL[2], D.HALL[3]; wall = 'wallw' if ph == 'trong' else 'green'; room = 'lilac' if ph != 'trong' else 'wallw'; top = 'sky' if ph == 'trong' else 'green'; P, Q = D.PIER, D.PIL; H = D.H; T = D.T; wx, wz = D.WCX, D.WCZ
    late = ph in ('n19', 'n23'); K0, K1, K2, K3 = D.KC; KH = D.KH
    with k.light(70):
        kf = D.KL if late else D.KF; zs = 6.57 if not late else D.NK[1]; zq = Q[3] if late else 4.800; zg = D.TC[1] + .018 if late else zq; floor(k, (0, 0, X, Z), 'boards', holes=[(wx, 0, X, wz), (kf, wz, X, zg), (6.05, zq, X, zs)], turn=1); floor(k, (kf, wz, X, zg), 'greyg', uv0=(kf - 5.30, -.076)); floor(k, (6.05, zq, X, zs), 'blackg', y=.002); late and k.box(6.036, 0, Q[3], 6.062, .006, zs, 'mt#a9a8a4', r=.002, lm=0); late and (k.box(kf - .004, 0, wz, kf + .034, .009, D.TC[1] + .02, 'redw', r=.004, grain='z', lm=30), k.box(kf + .012, .0088, wz, kf + .016, .0095, D.TC[1] + .02, 'dark', lm=0))
        rs = (D.RD, D.RL) if late else (D.RD, D.RL, D.RF); ceil(k, (0, 0, X, Z), 'ceilw', holes=[*rs, (wx, 0, X, wz), D.KC])
        for r in rs: recess(k, r, top, ph)
        # the kitchen's ceiling is higher: its edge towards the hall, a white band on its two walls, a plate hung under it with its spots, a square cut into the plate cornerwise
        ceil(k, D.KC, 'ceilw', KH); face(k, 'E', K0, K1, K3, 'ceilw', y0=H, y1=KH); face(k, 'N', K3, K0, X, 'ceilw', y0=H, y1=KH); face(k, 'S', K1, K0, X, 'ceilw', y0=H, y1=KH); face(k, 'W', X, K1, K3, 'ceilw', y0=H, y1=KH)
        # the street's side with its two glass walls and the pier between
        for a0, a1, g in ((0, P[1], D.GD), (P[3], Z, D.GL)): face(k, 'E', 0, a0, a1, wall, [(g[0], g[1], 0, g[3])]); reveal(k, 'z', -.12, 0, (g[0], g[1], 0, g[3]), wall, lm=24)
        face(k, 'N', P[1], P[0], P[2], wall); face(k, 'E', P[2], P[1], P[3], wall); face(k, 'S', P[3], P[0], P[2], wall)
        face(k, 'N', Z, 0, X, wall, [D.DP]); face(k, 'W', X, Q[3], Z, wall, [D.DF])
        face(k, 'S', 0, 0, wx, wall, [D.D1, D.D2]); face(k, 'W', wx, 0, wz, wall, [D.DW]); face(k, 'S', wz, wx, X, wall); face(k, 'W', X, wz, Q[1], wall); face(k, 'N', Q[1], Q[0], X, wall); face(k, 'W', Q[0], Q[1], Q[3], wall); face(k, 'S', Q[3], Q[0], X, wall)
    x0, z0, x1, z1, y = D.KP; k.box(x0, y, z0, x1, KH, z1, 'ceilw', r=.004, lm=40, skip='Y'); [spotin(k, *q) for q in ((5.36, y, 3.34), (6.11, y, 3.33), (6.12, y, 2.70), *(((5.37, y, 2.69),) if ph != 'n23' else ()))]; ph == 'n23' and k.box(5.31, y - .003, 2.63, 5.43, y + .001, 2.75, 'joind', lm=0)
    with k.at(5.74, y, 3.01, ry=45): [k.box(*q, m, lm=0) for q, m in (((-.305, -.003, -.305, .305, .001, -.296), 'white'), ((-.305, -.003, -.305, -.296, .001, .305), 'white'), ((-.305, -.0015, .299, .305, .001, .305), 'pl#b9b6b0'), ((.299, -.0015, -.305, .305, .001, .305), 'pl#b9b6b0'))]
    # skirting
    e = .07; g = lambda d: (d[0] - e, d[1] + e); skirt(k, 'N', Z, 0, X, [g(D.DP)]); skirt(k, 'W', X, Q[3], Z, [(D.DF[0] - .05, D.DF[1] + .05)]); skirt(k, 'S', 0, 0, wx, [g(D.D1), g(D.D2)]); skirt(k, 'W', wx, 0, wz, [g(D.DW)]); skirt(k, 'S', P[3], 0, P[2]); skirt(k, 'E', P[2], P[1], P[3]); skirt(k, 'N', P[1], 0, P[2]); skirt(k, 'W', Q[0], Q[1], Q[3]); skirt(k, 'S', Q[3], Q[0], X)
    # which leaf stands where: the garden side's last one is slid behind its neighbour, the washing side's middle one behind the other (the ways out); on the evening of 2/2/2014 the door stood ajar
    glasswall(k, D.GD, ((2.97, 3.865, 1), (1.955, 2.96, 0), (1.965, 2.955, 1), (.16, 1.06, 1), (.165, .97, 0)), (.925, 1.02)); a = 5.695 if ph != 'moi' else 5.475; glasswall(k, D.GL, ((7.24, 8.085, 1), (6.515, 7.355, 0), (a, a + .82, 0), (a + .005, a + .815, 1)), (a + .775, 1.135))
    if late: [spotin(k, x, H, z, .047) for x, z in ((4.95, 5.35), (6.15, 5.55), (4.75, 6.55), (6.2, 7.35))]
    for r, m in ((D.CR, room), (D.SR, room)):
        x0, z0, x1, z1 = r; h = D.BH
        with k.light(52):
            floor(k, r, 'boards', turn=1); ceil(k, r, 'ceilw', h); w = D.WCR if r is D.CR else D.WSR; d = D.D1 if r is D.CR else D.D2; face(k, 'S', z0, x0, x1, m, [w], y1=h); face(k, 'N', z1, x0, x1, m, [d], y1=h); face(k, 'E', x0, z0, z1, m, y1=h); face(k, 'W', x1, z0, z1, m, y1=h); reveal(k, 'x', z0 - .2, z0, w, m); reveal(k, 'x', z1, 0, d, 'creamdoor', lm=0); floor(k, (d[0], z1, d[1], 0), 'boards', turn=1)
        k.box(d[0] + .03, 0, -.080, d[1] - .03, .008, -.045, 'pl#e2dccd', r=.003, lm=0); skirt(k, 'S', z0, x0, x1); skirt(k, 'N', z1, x0, x1, [g(d)]); skirt(k, 'E', x0, z0, z1); skirt(k, 'W', x1, z0, z1); barwindow(k, 'x', z0 - .04, w, -1); casing(k, 'x', z1, 0, d)
    with k.light(52): x0, z0, x1, z1 = D.SR; k.box(x0, 2.86, z0, x0 + .27, D.BH, z1, room, lm=30, skip='xYzZ')      # a beam along the second room's near wall
    x0, z0, x1, z1 = D.PR; trays = [(4.56, z, 5.21, z + .70) for z in (9.08, 9.94, 10.80, 11.66)]; ty = H + .028
    with k.light(52):
        L = D.PLOW; pas = D.PAS; w = D.WPR; floor(k, D.PR, 'boards', turn=1); ceil(k, (L, z0, x1, z1), 'ceilw', H, holes=trays)
        for t in trays: ceil(k, t, 'coffer', ty, lm=30); [face(k, s, c, a, b, 'ceilw', y0=H, y1=ty, lm=0) for s, c, a, b in (('E', t[0], t[1], t[3]), ('W', t[2], t[1], t[3]), ('S', t[1], t[0], t[2]), ('N', t[3], t[0], t[2]))]
        E = L + .16; ceil(k, (x0, z0, E, z1), 'ceilw', D.H2); face(k, 'W', E, z0, z1, 'ceilw', y0=H, y1=D.H2); floor(k, (L, z0, E, z1), 'ceilw', y=H + .001, lm=30); [face(k, s, c, L, E, 'ceilw', y0=H, y1=D.H2, lm=30) for s, c in (('S', z0), ('N', z1))]; face(k, 'S', z0, x0, x1, wall, [D.DP], y1=D.H2); face(k, 'N', z1, x0, x1, wall, [w], y1=D.H2); face(k, 'E', x0, z0, z1, wall, y1=D.H2); face(k, 'W', x1, z0, z1, wall, [pas]); reveal(k, 'x', z1, z1 + .2, w, wall); reveal(k, 'x', Z, z0, D.DP, 'creamdoor', lm=0); floor(k, (D.DP[0], Z, D.DP[1], z0), 'boards', turn=1); floor(k, (x1, pas[0], D.CL[0], pas[1]), 'boards', turn=1); floor(k, (wx, D.DW[0], D.WC[0], D.DW[1]), 'greyg', y=.006, lm=30); k.box(wx - .022, 0, D.DW[0], wx + .012, .008, D.DW[1], 'mt#8e9194', lm=0); reveal(k, 'z', x1, D.CL[0], pas, wall, lm=30)
        c = D.CL; gp = D.GP; floor(k, c, 'boards', turn=1); ceil(k, c, 'ceilw', H); face(k, 'S', c[1], c[0], c[2], wall); face(k, 'N', c[3], c[0], c[2], wall, [gp]); face(k, 'E', c[0], c[1], c[3], wall, [pas]); face(k, 'W', c[2], c[1], c[3], wall)
    k.box(D.DP[0] + .03, 0, Z + .05, D.DP[1] - .03, .008, Z + .085, 'pl#e2dccd', r=.003, lm=0); skirt(k, 'S', z0, x0, x1, [g(D.DP)]); skirt(k, 'N', z1, x0, x1); skirt(k, 'E', x0, z0, z1); skirt(k, 'W', x1, z0, z1, [pas[:2]]); barwindow(k, 'x', z1 + .04, w, 1); casing(k, 'x', Z, z0, D.DP); casing(k, 'z', wx, D.WC[0], D.DW)
    glassdoor(k)
    # the bathroom behind the kitchen: beige to the hip, a band, white above; in its far corner a pier with the drains, a recess beside it
    x0, z0, x1, z1 = D.WC; px, pz = D.WP; yb = (.785, .865)
    with k.light(44):
        rot45floor(k, D.WC, 'bathfl', .015); ceil(k, D.WC, 'ceilw', 2.4)
        for s, c, a, b, hs in (('S', z0, x0, x1, []), ('N', z1, x0, px, []), ('E', x0, z0, z1, [D.DW]), ('W', x1, z0, pz, []), ('W', px, pz, z1, []), ('N', pz, px, x1, [])): u = dict(S=a - 5.55, N=5.55 - b, E=-b, W=a)[s]; face(k, s, c, a, b, 'wallfoot', hs, y1=yb[0], uv0=(u, .40 - yb[0])); face(k, s, c, a, b, 'bathband', hs, y0=yb[0], y1=yb[1], uv0=(u + .105, 0)); face(k, s, c, a, b, 'walltop', hs, y0=yb[1], y1=2.4, uv0=(u, 0))
    k.box(wx - .02, 0, D.DW[0] + .03, x0 + .01, .022, D.DW[1] - .03, 'greyg', r=.004)
    frontdoor(k, 0); [k.box(*q, 'joind', r=.003, lm=0) for q in ((6.02, 0, D.PIL[3] if late else 4.800, 6.05, .004, 6.60), (6.05, 0, 6.57, X, .004, 6.60)) if not late or q[0] > 6.04 or True]
    X1 = X + .20; Y = 2.5
    with k.light(40): floor(k, (X1, 4.5, X1 + 2.6, 7.4), 'greyg', y=-.01); ceil(k, (X1, 4.5, X1 + 2.6, 7.4), 'ceilw', Y); face(k, 'W', X1 + 2.6, 4.5, 7.4, 'wallw', y1=Y); face(k, 'S', 4.5, X1, X1 + 2.6, 'wallw', y1=Y); face(k, 'N', 7.4, X1, X1 + 2.6, 'wallw', y1=Y); face(k, 'E', X1, 4.5, 7.4, 'wallw', [D.DF], y1=Y)
    # doors as they mostly stand: corner room and second room open inwards along the walls, the parents' into their room, the WC's inwards on its right hand
    lw = lambda d: d[1] - d[0] - .008
    with k.at(D.D1[1] - .004, .008, D.CR[3] - .02, ry=96): whiteleaf(k, lw(D.D1), 2.03)
    with k.at(D.D2[0] + .004, .008, D.SR[3] - .02, ry=99 if ph != 'trong' else 2): whiteleaf(k, lw(D.D2), 2.03)
    with k.at(D.DP[1] - .004, .008, D.PR[1] + .02, ry=-62 if ph != 'n23' else -71): whiteleaf(k, lw(D.DP), 2.03)
    with k.at(D.WC[0] + .02, .03, D.DW[1] - .004, ry=5): whiteleaf(k, lw(D.DW), 2.02)
def glassdoor(k):
    """in the passage's side: a white frame, a leaf of frosted glass with its handle, a light over it; behind it another bathroom, bright from its own window"""
    a0, a1, y0, y1 = D.GP; c = D.CL[3]; w = .05; b = lambda *q, m='upvc', r=.004: k.box(*q, m, r=r, lm=0); tr = 1.98
    b(a0, y0, c - .01, a0 + w, y1, c + .06); b(a1 - w, y0, c - .01, a1, y1, c + .06); b(a0 + w, y1 - w, c - .01, a1 - w, y1, c + .06); b(a0 + w, tr, c - .01, a1 - w, tr + w, c + .06); b(a0, 0, c - .02, a1, .03, c + .06, m='pl#6f7274')
    l0, l1 = a0 + w + .004, a1 - w - .004; s = .062; b(l0, .035, c, l0 + s, tr - .006, c + .04); b(l1 - s, .035, c, l1, tr - .006, c + .04); b(l0 + s, .035, c, l1 - s, .035 + s * 1.3, c + .04); b(l0 + s, tr - .006 - s, c, l1 - s, tr - .006, c + .04); [k.quad((l0 + p, u, c + .02), (l0 + p, v, c + .02), (l1 - p, v, c + .02), (l1 - p, u, c + .02), 'frost', lm=0) for p, u, v in ((s, .035 + s, tr - s), (-.004, tr + w, y1 - w))]
    b(l1 - s * .72, .97, c - .012, l1 - s * .28, 1.12, c); k.tube([(l1 - s / 2, 1.05, c - .012), (l1 - s / 2, 1.05, c - .045), (l1 - s / 2 - .10, 1.05, c - .045)], .008, 'upvc', n=8); k.solid((a0, 0, c - .02), (a1, 2.2, c + .06)); k.lamp('frost', 1, (l0 + s, .12, c - .012), (l1 - l0 - 2 * s, 0, 0), (0, 1.76, 0))
def wallsolids(k):
    """the walls as the walker meets them"""
    X, Z = D.HALL[2], D.HALL[3]; s = lambda x0, z0, x1, z1, y0=0, y1=2.6: k.solid((x0, y0, z0), (x1, y1, z1)); P, Q = D.PIER, D.PIL; wx, wz = D.WCX, D.WCZ; W = D.WC; C = D.CL; px, pz = D.WP
    s(-.12, -.2, 0, D.GD[0]); s(-.12, P[1] - .2, 0, P[1]); s(P[0] - .12, P[1], P[2], P[3]); s(-.12, P[3], 0, D.GL[0]); s(-.12, D.GL[1], 0, Z + .2)
    for a, b in ((-.3, D.D1[0]), (D.D1[1], D.D2[0]), (D.D2[1], X + .2)): s(a, D.CR[3], b, 0)
    for a, b in ((-.3, D.DP[0]), (D.DP[1], X + .2)): s(a, Z, b, D.PR[1])
    s(X, wz, X + .2, D.DF[0]); s(X, D.DF[1], X + .2, Z); s(*Q); s(wx, 0, W[0], D.DW[0]); s(wx, D.DW[1], W[0], wz); s(wx, W[3], X, wz); s(W[2], 0, X + .2, wz); s(px, pz, X, wz)
    s(-.4, -4.0, X + .2, D.CR[1]); s(-.4, D.CR[1], D.CR[0], D.CR[3]); s(D.CR[2], D.CR[1], D.SR[0], D.CR[3]); s(D.SR[2], D.SR[1], X + .2, D.SR[3])
    s(-.4, D.PR[1], D.PR[0], D.PR[3]); s(-.4, D.PR[3], D.PR[2] + .2, D.PR[3] + .2); s(D.PR[2], D.PAS[1], C[0], D.PR[3]); s(C[0], C[3], X + .2, C[3] + .1); s(C[2], Z, X + .2, C[3] + .1)