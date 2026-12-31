"""The walks round the garden and the house at its north end. Where things stand: the map (OpenStreetMap), the aerial picture (USGS/NAIP) and what several of his pictures give together (EVIDENCE.md); the walls' painting is drawn anew.
The garden's frame: x to the right hand of one who looks up to the house, z down the garden, y up from the paths; the garden's middle is the origin."""
import numpy as np, math
from plan import *
U_ = lambda v: np.asarray(v, float) / max(np.linalg.norm(v), 1e-9)
def band(g, x0, z0, x1, z1, y, lm=8, along=None):
    """the running key of small stones: whole turns of it (.284 m each) from one end to the other"""
    a = along or ('x' if x1 - x0 > z1 - z0 else 'z'); L = (x1 - x0) if a == 'x' else (z1 - z0); n = max(1, round(L / .2838)) / 4
    g.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], 'key', uv=[[0, 0], [n, 0], [n, 1], [0, 1]] if a == 'x' else [[n, 0], [n, 1], [0, 1], [0, 0]], lm=lm)
def flat(g, x0, z0, x1, z1, y, mat, lm=6, uv=None, turn=0):
    """a level piece, seen from above; its picture lies by the garden's own metres"""
    q = [[x0, -z1], [x1, -z1], [x1, -z0], [x0, -z0]] if uv is None else uv
    if turn and uv is None: q = [[b, a] for a, b in q]
    g.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], mat, uv=q, lm=lm)
def under(g, x0, z0, x1, z1, y, mat, lm=5): g.quad([x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1], mat, uv=[[x0, z0], [x1, z0], [x1, z1], [x0, z1]], lm=lm)
def shaft(g, prof, mat, n=20, per=4, deep=.078, a0=0., flat=0.):
    """a fluted shaft: prof [(r, y)], n flutes with sharp edges between them (flat: how much of each is the strip between two)"""
    t = np.linspace(0, 2 * math.pi, n * per, endpoint=False) + a0; f = (np.arange(n * per) % per) / per; k = 1 - deep * np.sin(np.pi * np.clip((f - flat / 2) / (1 - flat), 0, 1)) ** .8; dk = np.gradient(np.concatenate([k, k, k]))[n * per:2 * n * per] / (2 * math.pi / (n * per)); P, N = [], []
    nr = np.stack([np.cos(t) * k + np.sin(t) * dk, np.zeros_like(t), -(np.sin(t) * k - np.cos(t) * dk)], 1); nr /= np.linalg.norm(nr, axis=1)[:, None]
    for r, y in prof: P.append(np.stack([r * k * np.cos(t), np.full(len(t), y), -r * k * np.sin(t)], 1)); N.append(nr)
    g.ring(P, N, mat, lm=0)
def doric(g, x, z, y0, y1, d=COL_D, mat='column', solid=True, n=20, per=4):
    """a column of the walks: no base, twenty flutes, a round cushion and a square slab on top"""
    r = d / 2; h = y1 - y0; rt = r * .87; t = h - .30
    with g.at(x, y0, z):
        shaft(g, [(r, 0), (r * .99, h * .25), (r * .955, h * .55), (rt, t)], mat, n, per); g.lathe([(rt, t - .002), (rt * 1.05, t + .02), (rt * 1.03, t + .035), (rt * 1.09, t + .055), (rt * 1.20, t + .115), (rt * 1.26, t + .150), (rt * 1.24, t + .170)], mat, 20, 0); s = rt * 1.34; g.box(-s, t + .170, -s, s, t + .245, s, mat, lm=0); g.box(-s * 1.05, t + .245, -s * 1.05, s * 1.05, h, s * 1.05, mat, lm=0)
        if solid: g.solid([-r, 0, -r], [r, 2, r])
def acanthus(g, a, r0, r1, y0, y1, w, mat):
    """a leaf of a capital: it climbs the bell and curls over"""
    c, s = math.cos(a), -math.sin(a); o = np.array([c, 0, s]); q = np.array([-s, 0, c]); K = [(r0, y0, .7), (r0 + .012, y0 + (y1 - y0) * .45, 1.), (r0 + .030, y0 + (y1 - y0) * .80, .86), (r1, y1, .60), (r1 + .030, y1 - .030, .34)]; P = []
    for r, y, k in K: P.append([o * (r - .014) + [0, y, 0] - q * w * k / 2, o * (r + .010) + [0, y, 0], o * (r - .014) + [0, y, 0] + q * w * k / 2])
    g.net(np.array(P)[:, ::-1] if np.cross(P[0][2] - P[0][0], np.array([0, 1, 0])) @ o < 0 else np.array(P), mat, lm=0, two=True)
def corinth(g, x, z, y0, y1, d, red=1.35, mat='column', solid=True):
    """a column of the house's porch: a plinth and two rolls below, the lowest part smooth and dark red, flutes over it, a capital of leaves and curls"""
    r = d / 2; h = y1 - y0; rt = r * .86; cap = d * 1.12; t = h - cap
    with g.at(x, y0, z):
        g.box(-r * 1.38, 0, -r * 1.38, r * 1.38, .10, r * 1.38, mat, lm=0); g.lathe([(r * 1.34, .10), (r * 1.40, .135), (r * 1.34, .175), (r * 1.14, .195), (r * 1.10, .225), (r * 1.17, .245), (r * 1.22, .275), (r * 1.15, .305), (r * 1.02, .32), (r, .36)], mat, 24, 0)
        g.lathe([(r, .36), (r * .995, red)], 'columnr', 24, 0); shaft(g, [(r * 1.0, red), (r * .975, red + (t - red) * .5), (rt, t - .06)], mat, 24, 4, .050); g.disc(r * 1.0, red, mat, 24, True); g.lathe([(rt, t - .06), (rt * 1.07, t - .035), (rt * 1.0, t - .01), (rt * .92, t), (rt * .98, t + cap * .45), (rt * 1.16, t + cap * .80), (rt * 1.22, t + cap * .86)], mat, 20, 0)
        for i in range(8): acanthus(g, i * math.pi / 4, rt * .95, rt * 1.20, t + .01, t + cap * .40, rt * .72, mat); acanthus(g, (i + .5) * math.pi / 4, rt * 1.0, rt * 1.30, t + cap * .14, t + cap * .64, rt * .72, mat)
        for i in range(4):
            a = (i + .5) * math.pi / 2; o = np.array([math.cos(a), 0, -math.sin(a)]); q = np.array([o[2], 0, -o[0]])
            for s in (-1, 1): c = o * rt * 1.42 + q * s * .035 + [0, t + cap * .76, 0]; e = o; T = np.linspace(0, 1, 9); g.tube([c + (o * math.cos(k * 8) + np.array([0, 1, 0]) * math.sin(k * 8)) * cap * .115 * (1 - .8 * k) for k in T], .016, mat, n=5, caps=False)
            a = i * math.pi / 2; o = np.array([math.cos(a), 0, -math.sin(a)]); g.ball(*(o * rt * 1.26 + [0, t + cap * .92, 0]), .035, mat, 8, 6)
        s = rt * 1.62; e = rt * .22; O = []
        for i in range(4):                                                                          # the slab: its four sides bent inward
            for f in np.linspace(-1, 1, 7)[:-1]: a = i * math.pi / 2; u = f * (s - .02); v = s - e * (1 - f * f); O.append((u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)))
        g.extrude(O, t + cap * .86, h, mat, lm=0, bottom=True)
        if solid: g.solid([-r * 1.3, 0, -r * 1.3], [r * 1.3, 2, r * 1.3])
def rail(g, p, q, y0, h=1.0, n=None, mat='railm'):
    """a dark railing: posts, two bars, a crossed square with a small boss in every field"""
    p, q = np.array(p, float), np.array(q, float); L = np.hypot(*(q - p)); n = n or max(1, round(L / 1.22)); a = math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])); w = L / n; b = .10; t = h - .16
    with g.at(p[0], y0, p[1], ry=a):
        g.box(0, h - .045, -.022, L, h, .022, mat, lm=0); g.box(0, b, -.016, L, b + .032, .016, mat, lm=0); g.box(0, t, -.014, L, t + .026, .014, mat, lm=0)
        for i in range(n + 1): g.box(i * w - .02, 0, -.02, i * w + .02, h, .02, mat, lm=0)
        for i in range(n):
            x, y = (i + .5) * w, (b + t) / 2
            for sx, sy in ((1, 1), (1, -1)): g.tube([[x - w / 2 * sx, b + .02, 0] if sy > 0 else [x - w / 2, t, 0], [x + w / 2 * sx, t, 0] if sy > 0 else [x + w / 2, b + .02, 0]], .010, mat, n=4, caps=False)
            g.box(x - .008, b, -.008, x + .008, t, .008, mat, lm=0); g.box(i * w, y - .008, -.008, (i + 1) * w, y + .008, .008, mat, lm=0); g.lathe
            with g.at(x, y, 0, rx=90): g.cyl([0, -.02, 0], [0, .02, 0], .042, mat, n=10)
        g.solid([0, 0, -.05], [L, h, .05])
def lantern(g, x, y, z, drop=.75):
    """a bronze lantern on a chain: a round cap, a drum of pale glass, a ring under it"""
    with g.at(x, y - drop, z):
        g.cyl([0, 0, 0], [0, drop, 0], .006, 'iron', n=5, caps=False); [g.tube([[0, .16, 0], [.10 * math.cos(a), .02, .10 * math.sin(a)]], .004, 'iron', n=4, caps=False) for a in (0, 2.094, 4.189)]
        g.lathe([(.125, -.03), (.120, -.005), (.070, .035), (.020, .055), (.001, .058)], 'iron', 14, 0); g.lathe([(.098, -.30), (.098, -.035)], 'lanternglass', 14, 0); g.lathe([(.001, -.345), (.085, -.335), (.115, -.315), (.115, -.295), (.098, -.29)], 'iron', 14, 0); [g.box(.098 * math.cos(a) - .006, -.31, .098 * math.sin(a) - .006, .098 * math.cos(a) + .006, -.02, .098 * math.sin(a) + .006, 'iron', lm=0) for a in np.arange(6) * 1.0472]
def coffers(g, x0, z0, x1, z1, y, nx, nz, deep=.17, rib=.16):
    """a ceiling of sunk squares: white ribs, a gilt moulding round each, a flower at its heart"""
    wx, wz = (x1 - x0) / nx, (z1 - z0) / nz; r = rib / 2; H = [(i * wx + r, j * wz + r, (i + 1) * wx - r, (j + 1) * wz - r) for i in range(nx) for j in range(nz)]; g.panel([x0, y, z0], [1, 0, 0], [0, 0, 1], x1 - x0, z1 - z0, 'beam', H, lm=6)
    for a, b, c, d in H:
        X0, Z0, X1, Z1 = x0 + a, z0 + b, x0 + c, z0 + d; e = .075; Y = y + deep; A = [(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)]; B = [(X0 + e, Z0 + e), (X1 - e, Z0 + e), (X1 - e, Z1 - e), (X0 + e, Z1 - e)]
        for i in range(4): j = (i + 1) % 4; p, q, s, t = A[i], A[j], B[j], B[i]; L = math.hypot(q[0] - p[0], q[1] - p[1]); g.quad([p[0], y, p[1]], [q[0], y, q[1]], [s[0], y + .10, s[1]], [t[0], y + .10, t[1]], 'coffer', uv=[[0, 0], [L, 0], [L - e, .09], [e, .09]], lm=0); g.quad([t[0], y + .10, t[1]], [s[0], y + .10, s[1]], [s[0], Y, s[1]], [t[0], Y, t[1]], 'cofferin', lm=0)
        under(g, B[0][0], B[0][1], B[2][0], B[2][1], Y, 'cofferin', lm=5); m, n, k = (X0 + X1) / 2, (Z0 + Z1) / 2, min(wx, wz) * .185
        for u, v in (((1, 0), (0, 1)),): C = [np.array([m, Y - .055, n])] + [np.array([m + k * math.cos(q), Y - .018, n + k * math.sin(q)]) for q in np.arange(8) * math.pi / 4]; uv = [[.5, .5]] + [[.5 + .5 * math.cos(q), .5 + .5 * math.sin(q)] for q in np.arange(8) * math.pi / 4]; g.add(C, [[0, -1, 0]] * 9, uv, [[0, 1 + i, 1 + (i + 1) % 8] for i in range(8)], 'flower')
def fringe(g, p, q, y, out, step=.49, mat='antefix', back=False):
    """the row of small upright palm leaves along a roof's edge"""
    p, q = np.array(p, float), np.array(q, float); L = np.hypot(*(q - p)); n = int(round(L / step)); d = (q - p) / L; o = np.array(out, float); K = np.array([(-.075, 0), (.075, 0), (.092, .075), (.062, .15), (.030, .175), (0, .215), (-.030, .175), (-.062, .15), (-.092, .075)]) * [1.35, 1.4]
    for i in range(n):
        c = p + d * (i + .5) * L / n; A = np.array([[c[0] + d[0] * u, y + v, c[1] + d[1] * u] for u, v in K]); T = np.array([[0, k, k + 1] for k in range(1, 8)]); m = np.cross(A[1] - A[0], A[4] - A[0]) @ np.array([o[0], 0, o[1]]) < 0; w = np.array([o[0], 0, o[1]]); g.add(A + w * .012, np.tile(w, (9, 1)), K, T[:, ::-1] if m else T, mat); g.add(A - w * .012, np.tile(-w, (9, 1)), K, T if m else T[:, ::-1], mat)
def slope(g, a, b, c, d, mat='roofm', step=.49, high=.075, lm=3):
    """a tiled roof between its eave a → b and its top d ← c: a round cover tile every .49 m (eight to a bay: 0583), flat pans between"""
    a, b, c, d = (np.asarray(q, float) for q in (a, b, c, d)); L = np.linalg.norm(b - a); n = int(round(L / step)); nn = U_(np.cross(b - a, d - a)); S = np.linalg.norm(d - a); F = [(0, 0.), (.04, .60), (.13, 1.), (.27, 1.), (.36, .60), (.40, 0.)]; u, h = [], []
    for i in range(n): u += [(i + f) / n for f, _ in F]; h += [k * high for _, k in F]
    u.append(1.); h.append(0.); u, h = np.array(u), np.array(h); P = np.array([(a + (b - a) * u[:, None]) + nn * h[:, None], (d + (c - d) * u[:, None]) + nn * h[:, None]]); uv = np.array([np.stack([u * n * step, np.zeros(len(u))], 1), np.stack([u * n * step, np.full(len(u), S)], 1)]); g.net(P, mat, lm=lm, uv=uv)
def entab(g, p, q, y, out, white=.34, red=.30, corn=.20, w=.50):
    """what lies on the columns from p to q (their line's middle): a white beam, a dark red band, a white cornice that stands out. out: towards the garden"""
    p, q, o = np.array(p, float), np.array(q, float), np.array(out, float); d = U_(q - p); L = np.hypot(*(q - p)); a = math.degrees(math.atan2(-(q - p)[1], (q - p)[0])); f = 1 if np.cross([d[0], 0, d[1]], [0, 1, 0])[[0, 2]] @ o > 0 else -1; h = w / 2
    with g.at(p[0], y, p[1], ry=a):
        g.box(0, 0, -h, L, white, h, 'white', skip='xXY', lm=5); g.box(0, white, -h, L, white + red, h, 'band', skip='xXYy', lm=5); g.box(0, white - .05, h * f, L, white, (h + .035) * f, 'white', skip='xX', lm=0)
        for y0, y1, e in ((white + red, white + red + corn * .35, .05), (white + red + corn * .35, white + red + corn * .7, .14), (white + red + corn * .7, white + red + corn, .25)): g.box(0, y0, -h, L, y1, h, 'white', skip='xXyY', lm=4) if False else g.box(0, y0, (h + e) * f, L, y1, -h * f, 'white', skip='xX', lm=4)
def bench(g, x, z, ry=90, L=1.5):
    """a white marble slab on two curled iron feet"""
    with g.at(x, WALK_Y, z, ry=ry):
        g.box(-L / 2, .42, -.20, L / 2, .475, .20, 'marble', r=.006, lm=10); g.solid([-L / 2, 0, -.2], [L / 2, .48, .2])
        for s in (-1, 1):
            for t in (-1, 1): g.tube([[s * L * .36, .42, t * .05], [s * L * .36, .30, t * .17], [s * L * .36, .16, t * .10], [s * L * .36, .04, t * .16], [s * L * .36, .0, t * .20]], .013, 'iron', n=6)
            g.box(s * L * .36 - .012, .40, -.17, s * L * .36 + .012, .42, .17, 'iron', lm=0)
def bays(a, b, n): return [a + (b - a) * i / n for i in range(n + 1)]
WB, WF = COL_H + .11, SOUTH_Y                                 # the wall's painted height; the south walk's floor
SQUARES = tuple(range(0, 22, 2))                       # (every other bay from the north end: 0644, 0645, 0712, 0713)
def walkfloor(g, s):
    """red terrazzo in fields, bands of small stones between white marble at every column, a square of white lines in every other field"""
    x0, x1 = XC - .45, XW; y = WALK_Y; q = lambda a, b: (min(s * a, s * b), max(s * a, s * b))
    def strip(a, b, z0, z1, mat, along=None, lm=8):
        X0, X1 = q(a, b)
        if mat == 'key': band(g, X0, z0, X1, z1, y, lm)
        else: flat(g, X0, z0, X1, z1, y, mat, lm)
    for k in range(NB + 1):
        z = cz(k); e = 1.0 if k == NB else .5
        if k < NB: strip(x0 + .74, x1 - .24, z + .33, z + B - .33, 'redfloor', lm=8); strip(x0 + .16, x0 + .50, z + .42, z + B - .42, 'key'); strip(x0, x0 + .16, z, z + B, 'marble'); strip(x0 + .50, x0 + .74, z + .33, z + B - .33, 'marble'); strip(x1 - .24, x1, z, z + B, 'marble'); strip(x0 + .16, x0 + .50, z, z + .42, 'marble'); strip(x0 + .16, x0 + .50, z + B - .42, z + B, 'marble')
        for a, b, m in ((-.33, -.175, 'marble'), (-.175, .175, 'key'), (.175, .33, 'marble')):
            if m == 'key' and k in (0, NB): m = 'marble'
            if (k == 0 and b <= 0) or (k == NB and a >= 0): continue
            strip(x0 + .50, x1 - .24, z + max(a, 0 if k == 0 else -9), z + min(b, 0 if k == NB else 9), m)
        if k < NB and k in SQUARES: X0, X1 = q((x0 + x1) / 2 + .28 - .62, (x0 + x1) / 2 + .28 + .62); g.quad([X0, y + .010, z + B / 2 + .62], [X1, y + .010, z + B / 2 + .62], [X1, y + .010, z + B / 2 - .62], [X0, y + .010, z + B / 2 - .62], 'square' if k % 4 in (0, 1) else 'squareb', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    X = s * x0; a, b = (X, 0, ZS), (X, 0, ZN); a, b = (a, b) if s > 0 else (b, a); a, b = b, a; L = ZS - ZN
    for i in range(8): p = np.array(a) + (np.array(b) - a) * i / 8; r = np.array(a) + (np.array(b) - a) * (i + 1) / 8; g.quad(p, r, r + [0, y, 0], p + [0, y, 0], 'marble', lm=6)
def walk(g, s):
    """one of the two long walks: columns, what lies on them, the ceiling of coffers, the painted wall, the roof"""
    x = s * XC; W = s * XW; y0 = WALK_Y; top = y0 + COL_H; walkfloor(g, s)
    for k in range(1, NB + 1): doric(g, x, cz(k), y0, top)
    entab(g, (x, ZN + .35), (x, ZS), top, (-s, 0)); a, b = sorted((s * (XC + .25), W))
    for k in range(NB): coffers(g, a, cz(k) + .13, b, cz(k + 1) - .13, top + .10, 3, 3, deep=.16, rib=.15); g.box(a, top - .06, cz(k) - .13, b, top + .10, cz(k) + .13, 'beam', skip='xXY', lm=5) if k else None
    g.box(a, top - .06, ZS - .13, b, top + .10, ZS + .13, 'beam', skip='xXY', lm=5)
    for k in range(NB):                                                                              # the wall: a garland's bay, then a window's
        z0, z1 = cz(k), cz(k + 1); win = k % 2 == 1; p, q = (z1, z0) if s < 0 else (z0, z1); d = -1 if s < 0 else 1; o = [W, y0, p]; u = [0, 0, d]; hole = [(1.54, .88, 2.56, 2.90)] if win else []
        u = [0, 0, d]; n = np.cross(u, [0, 1, 0]); 
        if n[0] * -s < 0: p, q, d = q, p, -d; o = [W, y0, p]; u = [0, 0, d]
        P = []; xs = [0, B / 2 - .51, B / 2 + .51, B] if win else [0, B]; ys = [0, .88, 2.90, WB] if win else [0, WB]; L = np.array([[a_, b_] for b_ in ys for a_ in xs]); T = []; nx = len(xs)
        for j in range(len(ys) - 1):
            for i in range(nx - 1):
                if win and i == 1 and j == 1: continue
                c = j * nx + i; T += [[c, c + 1, c + nx + 1], [c, c + nx + 1, c + nx]]
        g.add(np.array(o) + L[:, :1] * np.array(u) + L[:, 1:] * np.array([0, 1., 0]), [[-s, 0, 0]] * len(L), L / [B, 4.0], T, 'walls' if win else 'wallg', L, 12)
        for e in (0,): g.add(np.array([[W - s * .012, y0, p - d * .13], [W - s * .012, y0, p + d * .13], [W - s * .012, y0 + 3.62, p + d * .13], [W - s * .012, y0 + 3.62, p - d * .13]]), [[-s, 0, 0]] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'wallcol', [[0, 0], [.26, 0], [.26, 3.62], [0, 3.62]], 10)
        if win:
            zc = p + d * B / 2; f = .11; I = W + s * .075                                             # a yellow frame with a gable, a lattice of marble, day behind it
            for a_, b_, y_, z_ in ((-.51 - f, -.51, .88 - f, 2.90 + f), (.51, .51 + f, .88 - f, 2.90 + f)): g.box(W - s * .05, y0 + y_, zc + a_, W, y0 + z_, zc + b_, 'yellowf', skip='X' if s > 0 else 'x', lm=8)
            for a_, b_ in ((.88 - f, .88), (2.90, 2.90 + f)): g.box(W - s * .05, y0 + a_, zc - .51, W, y0 + b_, zc + .51, 'yellowf', skip='X' if s > 0 else 'x', lm=8)
            G = np.array([[W - s * .055, y0 + 3.02, zc - s * .74], [W - s * .055, y0 + 3.02, zc + s * .74], [W - s * .055, y0 + 3.40, zc]]); G = G[[1, 0, 2]] if np.cross(G[1] - G[0], G[2] - G[0])[0] * -s < 0 else G; g.add(G, [[-s, 0, 0]] * 3, [[0, 0], [1.5, 0], [.75, .34]], [[0, 1, 2]], 'yellowf', [[0, 0], [1.5, 0], [.75, .34]], 10); G_ = G * [1, .62, .66] + [-s * .004, (y0 + 3.02 + .055) * 1 - (y0 + 3.02) * .62, zc * .34]; g.add(G_, [[-s, 0, 0]] * 3, [[0, 0], [1.5, 0], [.75, .34]], [[0, 1, 2]], 'gable', [[0, 0], [.9, 0], [.45, .22]], 10); g.box(W - s * .09, y0 + 2.98, zc - .76, W, y0 + 3.03, zc + .76, 'yellowd', skip='X' if s > 0 else 'x', lm=0)
            O_ = W + s * .335; [g.quad([W, y0 + .88, zc + a_], [O_, y0 + .88, zc + a_], [O_, y0 + 2.90, zc + a_], [W, y0 + 2.90, zc + a_], 'cream', lm=0, two=True) for a_ in (-.51, .51)]; [g.quad([W, y0 + h_, zc - .51], [O_, y0 + h_, zc - .51], [O_, y0 + h_, zc + .51], [W, y0 + h_, zc + .51], 'cream', lm=0, two=True) for h_ in (.88, 2.90)]
            Q = [[I - s * .04, y0 + .88, zc - s * .51 * -1], [I - s * .04, y0 + .88, zc + s * .51 * -1], [I - s * .04, y0 + 2.90, zc + s * .51 * -1], [I - s * .04, y0 + 2.90, zc - s * .51 * -1]]; LAT = ('latticeb', 'lattice', 'latticec')[(k // 2) % 3]; g.quad(Q[1], Q[0], Q[3], Q[2], LAT, uv=[[1, 0], [0, 0], [0, 1], [1, 1]], lm=0); g.quad(*[[q_[0] + s * .09, q_[1], q_[2]] for q_ in Q], LAT, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); g.box(I - .02, y0 + .80, zc - .56, I + .02, y0 + .88, zc + .56, 'white', lm=0)
    g.box(W - s * .02, y0, ZN, W, y0 + .13, ZS + 5, 'marble', skip='zZX' if s > 0 else 'zZx', lm=6); g.solid([min(W, W + s * .4), 0, ZN], [max(W, W + s * .4), 5, ZS + 5.5])
    # the roof leans from the wall down to the garden; its outside is only a wall with a cornice
    ye, yr = top + ENT, top + ENT + 1.62; xe, xr = s * (XC - .52), s * (XW + .35); a, b, c, d = [xe, ye, ZS + 5.6], [xe, ye, ZN + .3], [xr, yr, ZN + .3], [xr, yr, ZS + 5.6]; Q = (a, b, c, d) if s < 0 else (b, a, d, c); Q = Q if np.cross(np.subtract(Q[1], Q[0]), np.subtract(Q[3], Q[0]))[1] > 0 else (Q[1], Q[0], Q[3], Q[2]); slope(g, *Q); fringe(g, (xe - s * .02, ZN + .4), (xe - s * .02, ZS - .1), ye - .02, (-s, 0)); g.box(xe - .012, ye - .03, ZN + .3, xe + .012, ye + .065, ZS - .1, 'antefix', skip='zZ', lm=0); g.box(xr - .10, yr - .02, ZN + .3, xr + .10, yr + .09, ZS + 5.6, 'ridge', lm=3)
    zz = (ZN + .3, ZS + 5.3); O = s * (XW + .33); p0, p1 = (O, zz[0]), (O, zz[1]); a, b = ([O, -1.9, zz[1]], [O, -1.9, zz[0]]) if s > 0 else ([O, -1.9, zz[0]], [O, -1.9, zz[1]]); H = yr + 1.9 - .02; w_ = np.cross(np.subtract(b, a), [0, 1, 0]); a, b = (a, b) if w_[0] * s > 0 else (b, a)
    hol = []
    for k in range(1, NB, 2): zc = cz(k) + B / 2; t = abs(zc - a[2]); hol.append((t - .51, 1.9 + y0 + .88, t + .51, 1.9 + y0 + 2.90))
    g.panel(a, U_(np.subtract(b, a)), [0, 1, 0], abs(zz[1] - zz[0]), H, 'cream', hol, lm=3)
    for k in (4, 8, 12, 16, 20): lantern(g, s * (XC + .60), top + .02, cz(k) + B / 2)          # (by the columns, every fourth bay: 0580, 0594, 0644, 0712, 0713)
    for k in ((5, 15) if s < 0 else (7, 15)): bench(g, s * (XC + .55), cz(k) + B / 2, 90)          # (0580, 0594, 0644, 0645, 0646, 0712, 0713; the east walk's second one by its other)
    x0 = XC - .45; [g.box(min(s * (x0 - .30 * (i + 1)), s * x0), 0, c - .86, max(s * (x0 - .30 * (i + 1)), s * x0), WALK_Y / 2, c + .86, 'marble', lm=6) for c in CROSS for i in range(1)]      # two steps where a cross path meets the walk, a rail beside them
    for c in CROSS[:1]:                                                                              # (only the northern one has them: 0580, 0712, 0713; none by 0645's)
        for e in (-.95, .95): g.tube([[s * (x0 - 1.0), .0, c + e], [s * (x0 - 1.0), .86, c + e], [s * (x0 - .1), 1.12, c + e], [s * (x0 + .15), 1.12, c + e], [s * (x0 + .15), WALK_Y, c + e]], .018, 'iron', n=6); g.solid([min(s * (x0 - 1.0), s * x0), 0, c + e - .04], [max(s * (x0 - 1.0), s * x0), 1.2, c + e + .04])
def arch(g, o, u, W, H, a, b, spring, mat, thick, lm=8):
    """a wall W by H with an arched opening from a to b (its round part begins at spring), seen from both sides"""
    o, u = np.array(o, float), np.array(u, float); v = np.array([0, 1., 0]); n = np.cross(u, v); r = (b - a) / 2; m = (a + b) / 2; t = np.linspace(math.pi, 0, 17); A = [(m + r * math.cos(k), spring + r * math.sin(k)) for k in t]; import mapbox_earcut as E
    P = np.array([(0, 0), (a, 0), (a, spring)] + A[1:-1] + [(b, spring), (b, 0), (W, 0), (W, H), (0, H)], float); T = E.triangulate_float64(P, np.array([len(P)], np.uint32)).reshape(-1, 3).astype(int); X = o + P[:, :1] * u + P[:, 1:] * v
    for q, w in ((0., 1), (-thick, -1)): Y = X + n * q; f = np.cross(Y[T[:, 1]] - Y[T[:, 0]], Y[T[:, 2]] - Y[T[:, 0]]) @ (n * w) < 0; S = T.copy(); S[f] = S[f][:, ::-1]; g.add(Y, [n * w] * len(P), P, S, mat, P, lm)
    C = [(a, 0), (a, spring)] + A[1:-1] + [(b, spring), (b, 0)]
    for (x0, y0), (x1, y1) in zip(C, C[1:]): p, q = o + u * x0 + v * y0, o + u * x1 + v * y1; Q = [p, q, q - n * thick, p - n * thick]; mid = o + u * m + v * spring * .6; Q = Q if np.cross(Q[1] - Q[0], Q[3] - Q[0]) @ (mid - p) > 0 else Q[::-1]; g.quad(*Q, mat, lm=6)
def house(g):
    """the house's front: a porch of eight columns over a stair, a terrace on it, the upper floor with its gable, a wing at each side"""
    Z = ZN; F = Z + .38; Y = PORCH_Y; Yt = 5.68; ZB = Z - 4.0; XE = 14.45; xs = (1.83, 4.92, 8.0, 11.09)
    for s in (-1, 1): a, b = sorted((s * 1.52, s * XE)); g.box(a, 0, Z - .6, b, .72, Z + .72, 'white', lm=8); g.box(a, .72, Z - .6, b, Y - .07, Z + .02, 'base', skip='yY', lm=6); g.box(a, Y - .07, Z - .6, b, Y, Z + .08, 'marble', lm=8); g.solid([a, 0, Z - .6], [b, Y - .3, Z + .72])
    flat(g, -XE, ZB, XE, Z - .60, Y, 'redfloor', lm=6); 
    for i in range(9): x = -XE + 2 * XE * i / 8; [(flat(g, max(-XE, x + a), ZB + .3, min(XE, x + b), Z - .7, Y + .002, m, 6) if m == 'marble' or abs(x) > XE - .1 else band(g, x + a, ZB + .3, x + b, Z - .7, Y + .002, 6)) for a, b, m in ((-.33, -.175, 'marble'), (-.175, .175, 'key'), (.175, .33, 'marble')) if max(-XE, x + a) < min(XE, x + b) - .01]
    for s in (-1, 1):
        for x in xs: corinth(g, s * x, Z, .72, Yt, .72, red=1.38)
        P = [s * (1.83 + .45)] + [s * x for x in xs[1:]] + [s * 14.0]
        for p, q in zip(P, P[1:]): a, b = sorted((p + s * .42, q - s * .42)); rail(g, (a, Z - .02), (b, Z - .02), Y, 1.0)
        x = s * 14.2; g.box(x - .36, .72, Z - .36, x + .36, Yt - .78, Z + .36, 'white', lm=8, solid=True); g.box(x - .42, .72, Z - .42, x + .42, .92, Z + .42, 'white', lm=0); g.box(x - .40, Yt - .78, Z - .40, x + .40, Yt - .70, Z + .40, 'white', lm=0); g.box(x - .37, Yt - .70, Z - .37, x + .37, Yt - .10, Z + .37, 'white', lm=4); g.box(x - .48, Yt - .10, Z - .48, x + .48, Yt, Z + .48, 'white', lm=0)
        for i in range(3):
            with g.at(x + (i - 1) * .24, 0, Z + .34): acanthus(g, -math.pi / 2, .02, .10, Yt - .69, Yt - .30, .26, 'column')
    # the stair, a white wall at each side
    n = 7; t = .285; W0, W1 = 1.18, 1.52
    for i in range(n): g.box(-W0, 0, F - .1, W0, Y * (n - i) / n, F - .1 + t * (i + 1), 'marble', skip='yz', lm=7)
    for s in (-1, 1):
        x0, x1 = sorted((s * W0, s * W1)); zf = F - .1 + t * n + .05; zt = F - .1; P = [(zf, 0), (zf, .46), (zt, Y + .34), (zt, 0)]
        for x, w in ((x0, -1), (x1, 1)): V = np.array([[x, y, z] for z, y in P]); T = np.array([[0, 1, 2], [0, 2, 3]]); T = T if np.cross(V[1] - V[0], V[2] - V[0])[0] * w > 0 else T[:, ::-1]; g.add(V, [[w, 0, 0]] * 4, P, T, 'white', P, 8)
        g.quad([x0, 0, zf], [x1, 0, zf], [x1, .46, zf], [x0, .46, zf], 'white', lm=6); g.quad([x0, .46, zf], [x1, .46, zf], [x1, Y + .34, zt], [x0, Y + .34, zt], 'white', lm=6); g.quad([x0, Y, zt], [x1, Y, zt], [x1, Y + .34, zt], [x0, Y + .34, zt], 'white', lm=0, two=True); g.tube([[s * (W0 - .02), Y + .92, zt - .05], [s * (W0 - .02), Y + .88, zt + .05], [s * (W0 - .02), .98, zf - .05], [s * (W0 - .02), .86, zf + .06]], .019, 'iron', n=6); g.solid([x0, 0, zt], [x1, Y, zf])
    # what lies on the columns; the terrace's parapet with its slots
    X = XE + .1; bx = lambda y0, y1, e, m, lm=6: g.box(-X, y0, Z - .38, X, y1, F + e, m, skip='xXz', lm=lm)
    bx(Yt, Yt + .29, 0, 'white'); bx(Yt + .29, Yt + .39, .05, 'white'); bx(Yt + .39, Yt + .78, 0, 'peach'); bx(Yt + .78, Yt + .90, .08, 'white'); bx(Yt + .90, Yt + 1.02, .20, 'white'); bx(Yt + 1.02, Yt + 1.17, .32, 'white'); T0 = Yt + 1.17
    g.box(-X, T0, F - .10, X, T0 + .10, F + .16, 'sand', skip='xXy', lm=5); g.box(-X, T0 + .78, F - .10, X, T0 + .93, F + .17, 'sand', skip='xX', lm=5); w = .385; k = int(2 * X / w)
    for i in range(k + 1): x = -X + i * 2 * X / k; g.box(max(-X, x - .125), T0 + .10, F - .06, min(X, x + .125), T0 + .78, F + .13, 'sand', skip='yY', lm=0)
    flat(g, -X, ZB, X, F - .1, T0, 'sand', lm=4); xx = [-XE, -11.09, -8.0, -4.92, -1.83, 1.83, 4.92, 8.0, 11.09, XE]
    for i in range(9): coffers(g, xx[i] + (.14 if i else 0), ZB, xx[i + 1] - (.14 if i < 8 else 0), Z - .38, Yt + .06, 3 if 0 < i < 8 else 2, 4, deep=.18, rib=.17)
    for x in xx[1:-1]: g.box(x - .14, Yt - .10, ZB, x + .14, Yt + .06, Z - .38, 'beam', skip='zZY', lm=5)
    for x in (-9.5, -3.4, 0, 3.4, 9.5): lantern(g, x, Yt, Z - 2.0, .85)
    # the porch's back wall: painted bays, a tall door with the inner court's day behind it, dark windows and doors in yellow frames
    H = Yt + .06 - Y; op = [(-1.15, 0, 1.15, 3.25)]; wi = [(2.45, 1.24, 3.32, 2.76), (6.05, 1.24, 6.98, 2.76), (8.80, 1.24, 9.72, 2.76), (11.60, 1.24, 12.48, 2.76)]; wi = wi + [(-c, b, -a, d) for a, b, c, d in wi]; hol = [(a + XE, b, c + XE, d) for a, b, c, d in op + wi]; xs_ = sorted({0, 2 * XE, *[h[0] for h in hol], *[h[2] for h in hol], *[XE + s * q for s in (-1, 1) for q in (1.83, 4.92, 8.0, 11.09)]}); ys_ = sorted({0, H, *[h[1] for h in hol], *[h[3] for h in hol]})
    for i in range(len(xs_) - 1):
        a, b = xs_[i], xs_[i + 1]; m = (a + b) / 2 - XE; bay = int(abs(m) > 1.83) + int(abs(m) > 4.92) + int(abs(m) > 8.0) + int(abs(m) > 11.09); mat = 'wallp'
        for c, d in zip(ys_, ys_[1:]):
            y = (c + d) / 2
            if any(h[0] < m + XE < h[2] and h[1] < y < h[3] for h in hol): continue
            g.quad([a - XE, Y + c, ZB], [b - XE, Y + c, ZB], [b - XE, Y + d, ZB], [a - XE, Y + d, ZB], mat, uv=[[a / 3.92, c / H], [b / 3.92, c / H], [b / 3.92, d / H], [a / 3.92, d / H]], lm=9)
    for a, b, c, d in wi:
        f = .13; [g.box(p, Y + q, ZB, r_, Y + s_, ZB + .07, 'yellowf', skip='z', lm=6) for p, q, r_, s_ in ((a - f, b, a, d + f), (c, b, c + f, d + f), (a, d, c, d + f))]; g.quad([a, Y + b, ZB - .14], [c, Y + b, ZB - .14], [c, Y + d, ZB - .14], [a, Y + d, ZB - .14], 'glassd', lm=0); [g.box(a + (c - a) * i / 4 - .012, Y + b, ZB - .13, a + (c - a) * i / 4 + .012, Y + d, ZB - .10, 'iron', lm=0) for i in range(1, 4)]; [g.box(a, Y + b + (d - b) * i / 6 - .012, ZB - .13, c, Y + b + (d - b) * i / 6 + .012, ZB - .10, 'iron', lm=0) for i in range(1, 6)]
        m = (a + c) / 2; G = [[m - .5 * (c - a) - .24, Y + d + f, ZB + .06], [m + .5 * (c - a) + .24, Y + d + f, ZB + .06], [m, Y + d + f + .36, ZB + .06]]; g.add(G, [[0, 0, 1]] * 3, [[0, 0], [1, 0], [.5, .3]], [[0, 1, 2]], 'yellowf', [[0, 0], [1.3, 0], [.65, .36]], 10); g.add([[m + (q[0] - m) * .62, q[1] + (.055 if k < 2 else -.075), q[2] + .006] for k, q in enumerate(G)], [[0, 0, 1]] * 3, [[0, 0], [1, 0], [.5, .3]], [[0, 1, 2]], 'gable', [[0, 0], [.8, 0], [.4, .23]], 10)
        for p, w in ((a, 1), (c, -1)): g.quad([p, Y + b, ZB], [p, Y + b, ZB - .14], [p, Y + d, ZB - .14], [p, Y + d, ZB], 'yellowd', lm=0, two=True)
    for x in (-11.09, -8.0, -4.92, 4.92, 8.0, 11.09): g.quad([x - .17, Y, ZB + .016], [x + .17, Y, ZB + .016], [x + .17, Y + 3.92, ZB + .016], [x - .17, Y + 3.92, ZB + .016], 'wallcol', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=9)     # painted columns behind the real ones (0581)
    D = 9.0; ZD = ZB - D                                                                             # the hall behind the door, open at its far end
    for x, w in ((-1.6, 1), (1.6, -1)): a, b = ([x, Y, ZB - .1], [x, Y, ZD]); g.quad(*((b, a) if w > 0 else (a, b))[::-1] if False else ((a, b) if np.cross(np.subtract(b, a), [0, 1, 0])[0] * w > 0 else (b, a)), *[[q[0], Y + 3.9, q[2]] for q in (((a, b) if np.cross(np.subtract(b, a), [0, 1, 0])[0] * w > 0 else (b, a))[::-1])], 'creamw', lm=3)
    flat(g, -1.6, ZD, 1.6, ZB, Y - .001, 'marble', lm=4); under(g, -1.6, ZD, 1.6, ZB, Y + 3.9, 'beam', lm=3); g.quad([-1.6, Y, ZB - .1], [-1.15, Y, ZB - .1], [-1.15, Y + 3.9, ZB - .1], [-1.6, Y + 3.9, ZB - .1], 'beam', lm=0, two=True); g.quad([1.15, Y, ZB - .1], [1.6, Y, ZB - .1], [1.6, Y + 3.9, ZB - .1], [1.15, Y + 3.9, ZB - .1], 'beam', lm=0, two=True); g.box(-1.15, Y + 3.25, ZB - .2, 1.15, Y + 3.9, ZB - .02, 'beam', lm=0)
    [g.quad([a, Y, ZD], [b, Y, ZD], [b, Y + 3.9, ZD], [a, Y + 3.9, ZD], m, lm=0) for a, b, m in ((-1.6, -1.0, 'creamw'), (-1.0, 1.0, 'courtlight'), (1.0, 1.6, 'creamw'))]; [g.cyl([x, Y, ZD + .5], [x, Y + 3.9, ZD + .5], .17, 'white', n=14, caps=False) for x in (-.55, .55)]
    g.lamp('court', 1, [-1.0, Y, ZD + .02], [2.0, 0, 0], [0, 3.9, 0])
    for p, q in ((-1.15, -1.28), (1.15, 1.28)): g.box(min(p, q), Y, ZB, max(p, q), Y + 3.38, ZB + .08, 'yellowf', skip='z', lm=6)
    g.box(-1.28, Y + 3.25, ZB, 1.28, Y + 3.40, ZB + .10, 'yellowf', skip='z', lm=6); [g.solid([a, 0, ZB - .4], [b, 5, ZB]) for a, b in ((-XE, -1.15), (1.15, XE))]; g.solid([-1.6, 0, ZB - .7], [1.6, 5, ZB - .4])
    # the upper floor
    y0, y1 = T0, 12.0; [g.quad([a, y0, ZB], [b, y0, ZB], [b, 11.15, ZB], [a, 11.15, ZB], 'creamw', lm=5) for a, b in ((-XE, -3.95), (3.95, XE))]; Zp = ZB + .22; 
    [g.quad([a, c, Zp], [b, c, Zp], [b, d, Zp], [a, d, Zp], 'creamw', lm=5) for a, b, c, d in ((-3.95, -2.55, y0, 11.15), (-1.65, -.75, y0, 11.15), (.75, 1.65, y0, 11.15), (2.55, 3.95, y0, 11.15), (-2.55, -1.65, y0 + 2.75, 11.15), (1.65, 2.55, y0 + 2.75, 11.15), (-.75, .75, y0 + 3.0, 11.15))]
    for a, b, h, m in ((-2.55, -1.65, 2.75, 'glassd'), (1.65, 2.55, 2.75, 'glassd'), (-.75, .75, 3.0, 'doorb')): g.quad([a, y0, Zp - .14], [b, y0, Zp - .14], [b, y0 + h, Zp - .14], [a, y0 + h, Zp - .14], m, lm=0); [g.box(p, y0, Zp - .14, q, y0 + h + .16, Zp + .05, 'white', skip='z', lm=0) for p, q in ((a - .16, a), (b, b + .16))]; g.box(a - .20, y0 + h, Zp - .14, b + .20, y0 + h + .18, Zp + .08, 'white', skip='z', lm=0)
    def pil(x, z, w=.20, top=11.15): g.box(x - w, y0, z, x + w, top - .52, z + .08, 'white', skip='zy', lm=4); g.box(x - w - .02, top - .52, z, x + w + .02, top - .10, z + .10, 'peach', skip='z', lm=0); g.box(x - w - .07, top - .10, z, x + w + .07, top, z + .14, 'white', skip='z', lm=0)
    [pil(s * x, Zp, .26) for s in (-1, 1) for x in (3.62, 1.20)]
    for s in (-1, 1):
        q = np.linspace(4.35, XE - .35, 7); [pil(s * x, ZB, .15) for x in q]
        for i in range(6): a, b = sorted((s * (q[i] + .32), s * (q[i + 1] - .32))); m = (a + b) / 2; g.box(a, y0, ZB, b, 10.10, ZB + .035, 'sandl', skip='z', lm=5); G = [[a - .06, 10.32, ZB + .06], [b + .06, 10.32, ZB + .06], [m, 10.32 + .30, ZB + .06]]; g.add(G, [[0, 0, 1]] * 3, [[0, 0], [1, 0], [.5, .3]], [[0, 1, 2]], 'peach'); g.box(a - .10, 10.24, ZB, b + .10, 10.33, ZB + .10, 'white', skip='z', lm=0)
        for x in (5.9, 9.2, 12.4): g.box(s * x - .07, 8.75, ZB + .10, s * x + .07, 9.15, ZB + .26, 'iron', lm=0)
    for a, b, z in ((-XE, -3.95, ZB), (-3.95, 3.95, Zp), (3.95, XE, ZB)): g.box(a, 11.15, z - .3, b, 11.32, z + .13, 'white', skip='zy' if False else 'z', lm=4); g.box(a, 11.32, z - .3, b, 11.72, z + .05, 'mauve', skip='zyY', lm=4); g.box(a, 11.72, z - .3, b, 11.84, z + .16, 'white', skip='z', lm=0); g.box(a, 11.84, z - .3, b, 12.02, z + .36, 'white', skip='z', lm=0)
    for a, b in ((-XE - .1, -4.1), (4.1, XE + .1)): slope(g, [a, 12.02, ZB + .42], [b, 12.02, ZB + .42], [b, 14.2, ZB - 6.2], [a, 14.2, ZB - 6.2]); fringe(g, (a, ZB + .44), (b, ZB + .44), 12.0, (0, 1), step=.40)
    zf = Zp + .40; g.add([[-4.1, 12.02, Zp + .1], [4.1, 12.02, Zp + .1], [0, 13.25, Zp + .1]], [[0, 0, 1]] * 3, [[0, 0], [8, 0], [4, 1.2]], [[0, 1, 2]], 'creamw', [[0, 0], [8, 0], [4, 1.2]], 5)
    for s in (-1, 1):
        for u, v, e, m in ((0, .13, .0, 'white'), (.13, .24, .1, 'white')): g.add(np.array([[s * 4.2, 12.02 + u, zf + e], [0, 13.28 + u, zf + e], [0, 13.28 + v, zf + e], [s * 4.2, 12.02 + v, zf + e], [s * 4.2, 12.02 + u, Zp], [0, 13.28 + u, Zp]]), [[0, 0, 1]] * 4 + [[0, -1, .2]] * 2, [[0, 0], [4, 0], [4, .1], [0, .1], [0, .3], [4, .3]], [[0, 2, 1], [0, 3, 2]] if s > 0 else [[0, 1, 2], [0, 2, 3]], m); g.quad(*([[s * 4.2, 12.02 + u, Zp], [0, 13.28 + u, Zp], [0, 13.28 + u, zf + e], [s * 4.2, 12.02 + u, zf + e]][::1 if s > 0 else -1]), m, lm=0)
        Q = [[s * 4.3, 12.25, zf + .12], [s * 4.3, 12.25, ZB - 6], [0, 13.55, ZB - 6], [0, 13.55, zf + .12]]; Q = Q if np.cross(np.subtract(Q[1], Q[0]), np.subtract(Q[3], Q[0]))[1] > 0 else [Q[1], Q[0], Q[3], Q[2]]; slope(g, *Q)
    # the wings
    for s in (-1, 1):
        a, b = s * 14.55, s * 20.25; x0, x1 = min(a, b), max(a, b); wz = F; u = lambda x: x - x0; W = x1 - x0; m = (x0 + x1) / 2; ho = [(W / 2 - 1.18 + i * .82, 8.2, W / 2 - .54 + i * .82, 10.4) for i in range(3)]
        g.panel([x0, 5.05, wz], [1, 0, 0], [0, 1, 0], W, 6.95, 'creamw', [(p, q - 5.05, r_, t_ - 5.05) for p, q, r_, t_ in ho], lm=5); g.quad([x0, -1.9, wz - .02], [x1, -1.9, wz - .02], [x1, 5.05, wz - .02], [x0, 5.05, wz - .02], 'creamw', lm=4) if False else None
        for p, q, r_, t_ in ho: g.quad([x0 + p, q, wz - .16], [x0 + r_, q, wz - .16], [x0 + r_, t_, wz - .16], [x0 + p, t_, wz - .16], 'glassd', lm=0); [g.box(x0 + c_ - .08, q - .16, wz - .16, x0 + c_ + .08, t_ + .16, wz + .06, 'white', skip='z', lm=0) for c_ in (p - .08, r_ + .08)]; [g.box(x0 + p, q + (t_ - q) * i / 6 - .012, wz - .15, x0 + r_, q + (t_ - q) * i / 6 + .012, wz - .12, 'iron', lm=0) for i in range(1, 6)]
        g.box(x0 + W / 2 - 1.36, 8.04, wz - .1, x0 + W / 2 + 1.36, 8.2, wz + .10, 'white', skip='z', lm=0); g.box(x0 + W / 2 - 1.36, 10.4, wz - .1, x0 + W / 2 + 1.36, 10.58, wz + .10, 'white', skip='z', lm=0)
        for c, d, e, mt in ((11.84, 12.0, .06, 'white'), (12.0, 12.42, .02, 'mauve'), (12.42, 12.58, .16, 'white'), (12.58, 12.74, .34, 'white')): g.box(x0 - e, c, ZB - 5, x1 + e, d, wz + e, mt, skip='z', lm=4)
        g.add([[x0 - .3, 12.74, wz + .05], [x1 + .3, 12.74, wz + .05], [m, 13.62, wz + .05]], [[0, 0, 1]] * 3, [[0, 0], [6, 0], [3, .9]], [[0, 1, 2]], 'creamw', [[0, 0], [6, 0], [3, .9]], 5)
        for v in (-1, 1): Q = [[m + v * (W / 2 + .42), 12.74, wz + .40], [m + v * (W / 2 + .42), 12.74, ZB - 5], [m, 13.70, ZB - 5], [m, 13.70, wz + .40]]; Q = Q if np.cross(np.subtract(Q[1], Q[0]), np.subtract(Q[3], Q[0]))[1] > 0 else [Q[1], Q[0], Q[3], Q[2]]; slope(g, *Q); p, q = np.array([m + v * (W / 2 + .42), 12.70, wz + .38]), np.array([m, 13.66, wz + .38]); w_ = np.array([0, .13, 0]); Q2 = [p, q, q + w_, p + w_]; g.quad(*(Q2 if v < 0 else Q2[::-1]), 'white', lm=0) if True else None; Q3 = [p + [0, -.0, 0], q, q - [0, 0, .33], p - [0, 0, .33]]; g.quad(*(Q3[::-1] if v < 0 else Q3), 'white', lm=0)
        fringe(g, (m + s * -(W / 2 + .44), wz + .3), (m + s * -(W / 2 + .44), ZB + .5), 12.72, (-s, 0), step=.40)
        # the wing's side towards the terrace, with a small window; its corner with the walk
        X = a; A, Bz = (wz, ZB) if s < 0 else (ZB, wz); p, q = [X, T0, wz], [X, T0, ZB]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * -s > 0 else (q, p); L = wz - ZB; h0 = 1.4; g.panel(pq[0], U_(np.subtract(pq[1], pq[0])), [0, 1, 0], L, 12.0 - T0, 'creamw', [(L / 2 - .42, 1.45, L / 2 + .42, 2.95)], lm=5); g.quad(*[[X + s * .12, T0 + y, z] for y, z in ((1.45, (wz + ZB) / 2 - s * -.42), (1.45, (wz + ZB) / 2 + s * -.42), (2.95, (wz + ZB) / 2 + s * -.42), (2.95, (wz + ZB) / 2 - s * -.42))], 'glassd', lm=0, two=True)
        o = b; p, q = [o, -1.9, wz], [o, -1.9, ZB - 5]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * s > 0 else (q, p); g.quad(pq[0], pq[1], [pq[1][0], 12.0, pq[1][2]], [pq[0][0], 12.0, pq[0][2]], 'creamw', lm=3)
        # where the walk ends: an arch into a small dark hall with a bronze gate; where the porch ends: another
        A0, A1 = sorted((s * (XC - .3), s * XW)); y = WALK_Y; arch(g, [A0, y, wz], [1, 0, 0], A1 - A0, 4.7, 1.35 if s > 0 else A1 - A0 - 3.75, 3.75 if s > 0 else A1 - A0 - 1.35, 2.15, 'creamw', .45); g.solid([A0, 0, wz - .5], [A0 + (1.35 if s > 0 else A1 - A0 - 3.75), 5, wz]); g.solid([A0 + (3.75 if s > 0 else A1 - A0 - 1.35), 0, wz - .5], [A1, 5, wz])
        flat(g, A0, ZB, A1, wz - .4, y, 'redfloor', lm=4); under(g, A0, ZB, A1, wz - .4, y + 4.4, 'beam', lm=3); g.quad([A0, y, ZB], [A1, y, ZB], [A1, y + 4.4, ZB], [A0, y + 4.4, ZB], 'walls', uv=[[0, 0], [1.3, 0], [1.3, 1], [0, 1]], lm=5); p, q = [s * XW, y, wz - .4], [s * XW, y, ZB]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * -s > 0 else (q, p); g.quad(pq[0], pq[1], [pq[1][0], y + 4.4, pq[1][2]], [pq[0][0], y + 4.4, pq[0][2]], 'walls', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=5)
        xg = s * (XC + 2.35); [g.box(xg - 1.0 + .25 * i - .012, y, ZB + .06, xg - 1.0 + .25 * i + .012, y + 2.6, ZB + .09, 'iron', lm=0) for i in range(9)]; [g.box(xg - 1.0, y + .02 + .52 * i, ZB + .05, xg + 1.0, y + .06 + .52 * i, ZB + .10, 'iron', lm=0) for i in range(6)]; g.solid([A0, 0, ZB - .3], [A1, 5, ZB + .12])
        p, q = [s * XE, Y, F - .4], [s * XE, Y, ZB]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * -s > 0 else (q, p); L = abs(p[2] - q[2]); arch(g, pq[0], U_(np.subtract(pq[1], pq[0])), L, Yt + .06 - Y, L / 2 - 1.1, L / 2 + 1.1, 2.3, 'creamw', .5); [g.box(min(s * (XE + .17 * i), s * (XE + .17 * (i + 1))), WALK_Y, (p[2] + q[2]) / 2 - 1.1, max(s * (XE + .17 * i), s * (XE + .17 * (i + 1))), Y - .2 * i, (p[2] + q[2]) / 2 + 1.1, 'marble', lm=6) for i in range(3)]; [g.solid([min(s * XE, s * (XE + .5)), 0, a_], [max(s * XE, s * (XE + .5)), 5, b_]) for a_, b_ in ((ZB, (p[2] + q[2]) / 2 - 1.1), ((p[2] + q[2]) / 2 + 1.1, F - .3))]
def fence(g, p, q, y0, w=.80, h=1.05, mat='railm', mesh=True):
    """the terrace's railing (0640, 0641): square posts on feet, a frame in every field, a cross and an upright with a boss where they meet, a net of thin wire over it"""
    p, q = np.array(p, float), np.array(q, float); L = np.hypot(*(q - p)); n = max(1, round(L / w)); w = L / n; a = math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])); b0, b1, t0 = .165, .225, h - .115
    with g.at(p[0], y0, p[1], ry=a):
        g.box(0, h - .065, -.030, L, h, .030, mat, lm=0); g.box(0, b0, -.022, L, b1, .022, mat, lm=0); g.box(0, t0 - .012, -.018, L, h - .065, .018, mat, lm=0)
        for i in range(n + 1): g.box(i * w - .034, 0, -.030, i * w + .034, h - .06, .030, mat, lm=0)
        for i in range(n):
            x0, x1 = i * w + .034, (i + 1) * w - .034; x, y = (x0 + x1) / 2, (b1 + t0) / 2
            for u, v in ((x0, t0), (x0, b1)): g.tube([[u, v, 0], [x1 + x0 - u, b1 + t0 - v, 0]], .010, mat, n=4, caps=False)
            for c in (x0, x1 - .016): g.box(c, b1, -.014, c + .016, t0, .014, mat, lm=0)
            g.box(x - .008, b1, -.008, x + .008, t0, .008, mat, lm=0); g.box(x0, y - .008, -.008, x1, y + .008, .008, mat, lm=0)
            with g.at(x, y, 0, rx=90): g.cyl([0, -.022, 0], [0, .022, 0], .040, mat, n=12)
            if mesh: g.quad([x0, b1, .012], [x1, b1, .012], [x1, t0, .012], [x0, t0, .012], 'wire', uv=[[0, 0], [x1 - x0, 0], [x1 - x0, t0 - b1], [0, t0 - b1]], lm=0)
        g.solid([0, 0, -.05], [L, h, .05])
def stonecol(g, x, z, y, top):
    """a column of brown stone: a square foot, two rolls with a hollow between, flutes with flat strips between them, drums, a capital of leaves (0617, 0640)"""
    r = .285; h = top - y; cap = .62; t = h - cap; rt = r * .86
    with g.at(x, y, z):
        g.box(-.345, 0, -.345, .345, .107, .345, 'stonecol', lm=0); g.lathe([(.345, .107), (.366, .128), (.372, .152), (.362, .178), (.336, .192), (.318, .204), (.312, .220), (.322, .234), (.336, .240), (.344, .256), (.336, .274), (.312, .282), (.306, .296), (.292, .306), (r, .325)], 'stonecol', 28, 0)
        shaft(g, [(r, .325), (r * .985, h * .3), (r * .94, h * .6), (rt, t)], 'stonecol', 20, 6, .085, 0., .26)
        for k in range(1, 6): v = k * .80 * (h / 4.45); v < t - .1 and g.lathe([(np.interp(v, [0, h * .3, h * .6, t], [r, r * .985, r * .94, rt]) * 1.002, v + .003), (np.interp(v, [0, h * .3, h * .6, t], [r, r * .985, r * .94, rt]) * 1.002, v - .003)][::-1], 'stonecol#8f7856', 20, 0)
        g.lathe([(rt, t), (rt * 1.08, t + .02), (rt * 1.02, t + .045), (rt * .94, t + .06), (rt * 1.0, t + cap * .5), (rt * 1.18, t + cap * .84), (rt * 1.24, t + cap * .88)], 'stonecol', 20, 0)
        for i in range(8): acanthus(g, i * math.pi / 4, rt * .97, rt * 1.24, t + .05, t + cap * .45, rt * .74, 'stonecol'); acanthus(g, (i + .5) * math.pi / 4, rt * 1.0, rt * 1.36, t + cap * .18, t + cap * .72, rt * .74, 'stonecol')
        for i in range(4): a = (i + .5) * math.pi / 2; o = np.array([math.cos(a), 0, -math.sin(a)]); g.ball(*(o * rt * 1.52 + [0, t + cap * .80, 0]), .052, 'stonecol', 10, 7)
        s = rt * 1.42; g.box(-s, t + cap * .88, -s, s, h, s, 'stonecol', lm=0); g.solid([-.33, 0, -.33], [.33, 2, .33])
def south(g):
    """the walk at the garden's foot, level with its paths: white columns on a marble bench towards the garden, stone ones outside, an open terrace with a railing over the drive (0617-0619, 0632-0641)"""
    y = SOUTH_Y; X = XC - .45; hb = .447; Z0, Z1 = ZS + .33, ZS + SD; Zr = Z1 + SR; Z2 = Zr + .10; top = WALK_Y + COL_H; N = SN; w = SB; K = [w / 2 + w * i for i in range(5)]; b = .315
    for s in (-1, 1):
        # the bench: its white slab, a slab of rose marble under each column, three grey ones between two; the key along its top
        lo = lambda p, q: (min(s * p, s * q), max(s * p, s * q)); a, c = lo(GAP, X); g.box(a, hb - .047, ZS - .34, c, hb, Z0 + .015, 'marble', skip='y', lm=9); g.box(a + .012 * (s > 0), y, ZS - .32, c - .012 * (s < 0), hb - .047, Z0 - .02, 'marbleg', skip='yYz', lm=6); g.solid([a, y, ZS - .34], [c, .47, Z0])
        F = [(GAP, K[0] - b, 'marbleg', 1)]
        for i, k in enumerate(K[:4]): F += [(k - b, k + b, 'marbler', 1), (k + b, min(X, K[i + 1] - b), 'marbleg', 3)]
        for p, q, m, n in F:
            for i in range(n): u, v = lo(p + (q - p) * i / n + .0015, p + (q - p) * (i + 1) / n - .0015); g.quad([u, y, Z0], [v, y, Z0], [v, hb - .047, Z0], [u, hb - .047, Z0], m, uv=[[u * 1.3 + i * .7, 0], [v * 1.3 + i * .7, 0], [v * 1.3 + i * .7, .4], [u * 1.3 + i * .7, .4]], lm=9)
        p, q = (Z0, ZS - .32) if s < 0 else (ZS - .32, Z0); g.quad([s * GAP, y, p], [s * GAP, y, q], [s * GAP, hb - .047, q], [s * GAP, hb - .047, p], 'marbleg', uv=[[p, 0], [q, 0], [q, .4], [p, .4]], lm=8)
        for i in range(4): u, v = lo(K[i] + .40, min(X - .1, K[i + 1] - .40)); band(g, u, ZS - .175, v, ZS + .175, hb + .003, 9)
        for k in K[:4]: doric(g, s * k, ZS, hb, top)
        for k in K: stonecol(g, s * k, Z1, y, top)
    flat(g, -GAP, ZS - .37, GAP, Z0, y + .004, 'marble', lm=8)                                      # the threshold between the bench's two halves
    # its floor and the terrace's: a band of the key between marble at every column, one along the stone columns, red fields
    C = sorted([s * k for s in (-1, 1) for k in K]); e = .165; bz = .37; V = [-19.2] + C + [19.2]
    for x in C:
        for z0, z1 in ((Z0, Z1 - bz), (Z1 + bz, Zr - .13)): flat(g, x - b, z0, x - e, z1, y, 'marble', lm=7); flat(g, x + e, z0, x + b, z1, y, 'marble', lm=7); band(g, x - e, z0 + .02, x + e, z1 - .02, y, 8); flat(g, x - e, z0, x + e, z0 + .02, y, 'marble', lm=0); flat(g, x - e, z1 - .02, x + e, z1, y, 'marble', lm=0)
        flat(g, x - b, Z1 - bz, x + b, Z1 + bz, y, 'marble', lm=5)
    for i in range(len(V) - 1):
        p, q = V[i] + (b if i else 0), V[i + 1] - (b if i < len(V) - 2 else 0)
        for z0, z1 in ((Z0, Z1 - bz), (Z1 + bz, Zr - .13)):
            if z0 > Z1 and p > K[1]: continue                                                      # (the ramp, below)
            flat(g, p, z0, q, z1, y, 'redfloors', lm=8)
        flat(g, p, Z1 - bz, q, Z1 - .175, y, 'marble', lm=7); flat(g, p, Z1 + .175, q, Z1 + bz, y, 'marble', lm=7); band(g, p + .03, Z1 - .175, q - .03, Z1 + .175, y, 8); [flat(g, u, Z1 - .175, u + .03, Z1 + .175, y, 'marble', lm=0) for u in (p, q - .03)]
    flat(g, -19.2, Zr - .13, 19.2, Z2, y, 'marble', lm=7); fence(g, (-19.2, Zr), (19.2, Zr), y)
    # the ramp that goes down eastwards behind the stone columns, its own railing towards the walk, two bars for the hand on each side (0639, 0640; where it ends is a guess)
    r0, r1, dn = K[1] + .75, 19.2, 1.0; za, zb = Z1 + bz + .06, Zr - .13; flat(g, K[1] + b, Z1 + bz, r0, Zr - .13, y, 'redfloors', lm=7)
    g.quad([r0, y, zb], [r1, y - dn, zb], [r1, y - dn, za], [r0, y, za], 'cream', lm=6); g.quad([r0, y - 1.2, za], [r1, y - 1.2, za], [r1, y, za], [r0, y, za], 'cream', lm=4); g.quad([r1, y - 1.2, zb], [r0, y - 1.2, zb], [r0, y, zb], [r1, y, zb], 'cream', lm=4); g.quad([r1, y - 1.2, zb], [r1, y, zb], [r1, y, za], [r1, y - 1.2, za], 'cream', lm=4)
    flat(g, r0, Z1 + bz, r1, za, y, 'marble', lm=5); fence(g, (r0 - .02, za - .03), (18.8, za - .03), y, mesh=False)
    for z in (za + .09, zb - .09):
        for h in (.72, .88): g.tube([[r0 - .32, h, z], [r0 + .1, h, z], [r1 - .3, h - dn * .96, z]], .019, 'railm', n=8)
        for i in range(8): u = r0 + .3 + i * 1.75; v = -dn * (u - r0) / (r1 - r0); u < r1 - .2 and g.cyl([u, v, z], [u, v + .88, z], .016, 'railm', n=6, caps=False)
    # over the railing: a clipped green edge, a low parapet with a round top and holes at its foot, the wall down to the drive
    P0, P1 = Zr + 1.95, Zr + 2.28; flat(g, -19.6, Z2, 19.6, P0, y - .62, 'soil', lm=3); g.quad([-19.6, y - .62, Z2], [19.6, y - .62, Z2], [19.6, y, Z2], [-19.6, y, Z2], 'cream', lm=4)
    A = [(P0, y - .62), (P0, y + .06), (P0 + .03, y + .15), (P0 + .10, y + .20), (P1 - .10, y + .20), (P1 - .03, y + .15), (P1, y + .06), (P1, y - .30)]
    for (a, u), (c, v) in zip(A, A[1:]): g.quad(*[[19.6, u, a], [-19.6, u, a], [-19.6, v, c], [19.6, v, c]], 'parapet', lm=4)
    for i in range(52): x = -19.1 + i * .75; g.box(x - .06, y - .14, P0 - .006, x + .06, y - .04, P0 - .002, 'slot', skip='z', lm=0)
    g.quad([-19.6, -8.0, P1], [19.6, -8.0, P1], [19.6, y - .3, P1], [-19.6, y - .3, P1], 'cream', lm=3)
    entab(g, (-XC, ZS), (XC, ZS), top, (0, -1)); entab(g, (-XC - 5.4, Z1), (XC + 5.4, Z1), top, (0, 1))
    for i in range(N): x = -XC + w * i; coffers(g, x + .13, ZS + .25, x + w - .13, Z1 - .25, top + .10, 2, 3, deep=.16, rib=.15); g.box(x - .13, top - .06, ZS + .25, x + .13, top + .10, Z1 - .25, 'beam', skip='zZY', lm=5); i > 0 and i < N and None
    ye, yr = top + ENT, top + ENT + 1.35; zm = ZS + SD / 2; ym = yr                                 # its roof: one slope to the garden, one to the sea
    for a, b_, c, d in (([XC - .52, ye, ZS - .52], [-XC + .52, ye, ZS - .52], [-XC - 4.9, ym, zm], [XC + 4.9, ym, zm]), ([-XC - 5.8, ye, Z1 + .52], [XC + 5.8, ye, Z1 + .52], [XC + 4.9, ym, zm], [-XC - 4.9, ym, zm])): slope(g, a, b_, c, d)
    fringe(g, (-XC + .5, ZS - .54), (XC - .5, ZS - .54), ye - .02, (0, -1)); g.box(-XC + .5, ye - .03, ZS - .532, XC - .5, ye + .065, ZS - .508, 'antefix', skip='xX', lm=0); g.box(-XC - 4.9, ym - .02, zm - .1, XC + 4.9, ym + .09, zm + .1, 'ridge', lm=3)
    for i in range(N): lantern(g, -XC + w * (i + .5), top + .02, ZS + (1.15 if i % 2 else 3.35))    # one in every bay, near and far in turn (0617)
    for s in (-1, 1):                                                                               # the ends of the two long walks: a railing across, a painted wall with a latticed window behind it (0644, 0712); the south walk's own ends lie between
        a, b_ = sorted((s * X, s * XW)); E = ZS + .45; Zw = Z1 + .4; flat(g, a, ZS, b_, E, WALK_Y, 'redfloors', lm=6); g.quad([a, y, E], [b_, y, E], [b_, WALK_Y, E], [a, WALK_Y, E], 'marble', lm=6)
        p, q = [s * X, y, ZS], [s * X, y, E]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * -s > 0 else (q, p); g.quad(pq[0], pq[1], [pq[1][0], WALK_Y, pq[1][2]], [pq[0][0], WALK_Y, pq[0][2]], 'marble', lm=6); under(g, a + .4, ZS + .13, b_, Zw, top + .08, 'beam', lm=4)
        rail(g, (s * (X + .12), E - .08), (s * (XW - .02), E - .08), WALK_Y, 1.08, n=4); endwall(g, a, b_, Zw, y, top)
        p, q = [s * XW, y, ZS], [s * XW, y, Zw]; pq = (p, q) if np.cross(np.subtract(q, p), [0, 1, 0])[0] * -s > 0 else (q, p); g.quad([pq[0][0], WALK_Y, pq[0][2]], [pq[1][0], WALK_Y, pq[1][2]], [pq[1][0], top + .1, pq[1][2]], [pq[0][0], top + .1, pq[0][2]], 'wallg', uv=[[0, 0], [1.25, 0], [1.25, 1.025], [0, 1.025]], lm=8); g.quad(pq[0], pq[1], [pq[1][0], WALK_Y, pq[1][2]], [pq[0][0], WALK_Y, pq[0][2]], 'cream', lm=5)
        g.solid([min(s * 19.2, s * 19.6), y, ZS], [max(s * 19.2, s * 19.6), 4, Z2]); g.box(min(s * 19.25, s * 19.6), y - .6, Zw, max(s * 19.25, s * 19.6), y + 1.05, Z2, 'cream', lm=4)
def endwall(g, a, b, z, low, top):
    """what closes a long walk at its south end: painted as the wall beside it, a window with a lattice in its middle, its foot plain where the sunk walk runs under it"""
    c = (a + b) / 2; W = b - a; y0 = WALK_Y; hw, s0, s1, f, H, t = .625, .88, 2.75, .11, top + .1 - y0, .34
    def face(mat, w, h0, h1, uv, lm):                                                               # a wall's face about the window, in the frame of who looks at it
        xs, ys = [-w / 2, -hw, hw, w / 2], [h0, s0, s1, h1]; L = np.array([[p, q] for q in ys for p in xs]); T = []
        for j in range(3):
            for i in range(3):
                if i == 1 and j == 1: continue
                k = j * 4 + i; T += [[k, k + 1, k + 5], [k, k + 5, k + 4]]
        g.add(np.column_stack([L, np.zeros(len(L))]), [[0, 0, 1]] * len(L), uv(L), T, mat, L + [w / 2, 0], lm)
    with g.at(c, y0, z, ry=180):
        face('walls', W, 0, H, lambda L: np.column_stack([(L[:, 0] + 1.96) / B, L[:, 1] / 4.]), 11); g.quad([-W / 2, low - y0, 0], [W / 2, low - y0, 0], [W / 2, 0, 0], [-W / 2, 0, 0], 'cream', lm=5)
        for x in (-W / 2 + .13, W / 2 - .13): g.quad([x - .13, 0, .012], [x + .13, 0, .012], [x + .13, 3.62, .012], [x - .13, 3.62, .012], 'wallcol', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=8)
        for p, q in ((-hw - f, -hw), (hw, hw + f)): g.box(p, s0 - f, 0, q, s1 + f, .05, 'yellowf', skip='z', lm=8)
        for p, q in ((s0 - f, s0), (s1, s1 + f)): g.box(-hw, p, 0, hw, q, .05, 'yellowf', skip='z', lm=8)
        g.add([[-.90, s1 + .13, .055], [.90, s1 + .13, .055], [0, s1 + .52, .055]], [[0, 0, 1]] * 3, [[0, 0], [1.8, 0], [.9, .39]], [[0, 1, 2]], 'yellowf'); g.add([[-.56, s1 + .19, .059], [.56, s1 + .19, .059], [0, s1 + .43, .059]], [[0, 0, 1]] * 3, [[0, 0], [1.2, 0], [.6, .24]], [[0, 1, 2]], 'gable'); g.box(-.92, s1 + .09, 0, .92, s1 + .14, .09, 'yellowd', skip='z', lm=0)
        for x in (-hw, hw): g.quad([x, s0, 0], [x, s0, -t], [x, s1, -t], [x, s1, 0], 'cream', lm=0, two=True)
        for h in (s0, s1): g.quad([-hw, h, 0], [hw, h, 0], [hw, h, -t], [-hw, h, -t], 'cream', lm=0, two=True)
        g.quad([-hw, s0, -.16], [hw, s0, -.16], [hw, s1, -.16], [-hw, s1, -.16], 'lattice', uv=[[0, 0], [1.25, 0], [1.25, 1], [0, 1]], lm=0, two=True); g.box(-W / 2, low - y0, -t, W / 2, 3., 0, 'cream', skip='xXyYzZ') if False else None
    with g.at(c, y0, z + t): face('cream', W, low - y0 - 1.3, H + .4, lambda L: L, 3)
    s = -1 if c < 0 else 1; x = a if s > 0 else b; p, q = ([x, low, z], [x, low, z + t]) if s > 0 else ([x, low, z + t], [x, low, z]); g.quad(p, q, [x, y0 + H, q[2]], [x, y0 + H, p[2]], 'cream', lm=4)          # its free end, towards the sunk walk
    g.solid([a, low, z], [b, 5, z + t])
def build(g, parts=None):
    on = lambda n: parts is None or n in parts
    if on('walks'): walk(g, -1); walk(g, 1)
    if on('house'): house(g)
    if on('south'): south(g)
