"""What stood in the home at the third staircase on the evening of 12/9/2010, one function a thing, after his own pictures (the number after a thing is the picture it was read from). Metres; each thing stands on y 0, its
front to +z. What is printed on boxes, bags and books comes from one sheet drawn for it (stair3tex.py: h3print); no maker's name, no face."""
import json; from house import *; from bedrooms import guitar
PR = json.load(open(HERE + '/tex/h3print.json')); BAG = dict(ring=(0, 0, 420, 560), back=(420, 0, 840, 560), chips=(0, 560, 420, 1120), corn=(420, 560, 840, 1120), cake1=(0, 1120, 420, 1352), cake2=(420, 1120, 840, 1352))
def uvof(name, part=(0, 0, 1, 1)):
    """a printed thing's corners on the sheet, or of a part of it (x0, y0, x1, y1 from its lower left)"""
    if name in BAG: x0, y0, x1, y1 = BAG[name]; a, b, c, d = (x0 + 2) / 840, 1 - (y1 - 2) / 1352, (x1 - 2) / 840, 1 - (y0 + 2) / 1352
    else: a, b, c, d = PR['at'][name]
    X0, Y0, X1, Y1 = part; w, h = c - a, d - b; return [[a + w * X0, b + h * Y0], [a + w * X1, b + h * Y0], [a + w * X1, b + h * Y1], [a + w * X0, b + h * Y1]]
def face(k, x0, y0, x1, y1, z, name, part=(0, 0, 1, 1), mat='h3print', lm=0): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv=uvof(name, part), lm=lm)
def dial(k, r, y, name, n=24, mat='h3print', part=(0, 0, 1, 1), lm=0, r0=0):
    """a round picture lying flat, looking up"""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False); a, _, c, _ = uvof(name, part); P = np.r_[[[0, y, 0]], np.c_[r * np.cos(t), np.full(n, y), -r * np.sin(t)]]; U = np.r_[[[.5, .5]], np.c_[.5 + .5 * np.cos(t), .5 + .5 * np.sin(t)]]; U = np.array(a) + U * (np.array(c) - np.array(a)); k.add(P, np.tile([0, 1, 0], (n + 1, 1)), U, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], mat, P[:, [0, 2]], lm)
# ── shapes of its own ──
def rod(k, pts, w, d, mat, side=(1, 0, 0), n=7, lm=0, step=.3, caps=True):
    """a half-round moulding along pts (on the face it is glued to): w wide, d proud; side: its width's direction, so that side × way points at the viewer"""
    P = np.array(pts, float); Q = [P[0]]
    for a, b in zip(P[:-1], P[1:]): m = max(1, int(np.ceil(np.linalg.norm(b - a) / step))); Q += [a + (b - a) * i / m for i in range(1, m + 1)]
    P = np.array(Q); t = nrm(np.gradient(P, axis=0)); s = np.array(side, float); f = nrm(np.cross(s, t)); th = np.linspace(math.pi, 0, n); c, q = np.cos(th)[None, :, None], np.sin(th)[None, :, None]; X = P[:, None] + s * (w / 2) * c + f[:, None] * d * q; N = nrm(s * c / w * 2 + f[:, None] * q / d); k.ring(X, N, mat, closed=False, lm=lm, chart=bool(lm))
    if caps:
        for i, sg in ((0, -1), (-1, 1)): m = n; T = [[0, j, j + 1] for j in range(1, m - 1)]; T = np.array(T); T = T[:, ::-1] if sg > 0 else T; k.add(X[i], np.tile(t[i] * sg, (n, 1)), np.zeros((n, 2)), T, mat)
def rr(w, h, r, n=3):
    """a rectangle with round corners, anticlockwise: a section to pull along a way"""
    a, b = w / 2 - r, h / 2 - r; t = np.linspace(0, math.pi / 2, n + 1); return [(sx * a + r * math.cos(u + o), sy * b + r * math.sin(u + o)) for sx, sy, o in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for u in t]
def sweep(k, path, sec, mat, side=(1, 0, 0), scale=None, lm=0, caps=True, grain=True):
    """a closed section [(along side, along way × side)] pulled along a path; scale: how large it is at each point (one number, or two)"""
    P = np.array(path, float); t = np.zeros_like(P); t[1:-1] = P[2:] - P[:-2]; t[0] = P[1] - P[0]; t[-1] = P[-1] - P[-2]; t = nrm(t); s = np.array(side, float); s = nrm(s - (t @ s)[:, None] * t); f = np.cross(t, s); S = np.array(sec, float); sc = np.ones((len(P), 2)) if scale is None else np.array([(q, q) if np.isscalar(q) else q for q in scale], float); X = P[:, None] + s[:, None] * (S[None, :, :1] * sc[:, None, :1]) + f[:, None] * (S[None, :, 1:] * sc[:, None, 1:])
    du = np.roll(X, -1, 1) - np.roll(X, 1, 1); dv = np.gradient(X, axis=0); N = nrm(np.cross(du, dv)); bad = np.linalg.norm(np.cross(du, dv), axis=2) < 1e-12
    for i in np.flatnonzero(bad.any(1)): N[i] = np.where(bad[i][:, None], (t[i] if i else -t[i])[None], N[i])
    k.ring(X, N, mat, lm=lm, chart=bool(lm))
    if caps:
        for i, sg in ((0, -1), (len(P) - 1, 1)):
            m = len(S); c = X[i].mean(0); T = np.array([[0, 1 + j, 1 + (j + 1) % m] for j in range(m)]); T = T if sg > 0 else T[:, ::-1]; k.add(np.r_[[c], X[i]], np.tile(t[i] * sg, (m + 1, 1)), np.r_[[[0, 0]], S], T, mat)
def film(P, seed, size, f=(24, 85), n=10, sharp=2.6):
    """the sharp folds of thin plastic, as a shift for points in metres: ridges in many directions"""
    g = R(seed); y = np.zeros(P.shape[:-1])
    for _ in range(n): d = nrm(g.normal(size=3)); y += g.uniform(.4, 1) * (1 - np.abs(np.sin((P @ d) * g.uniform(*f) + g.uniform(0, 9)))) ** sharp
    return size * (y / n * 2 - .5)
def sack(k, w, d, h, mat, seed=1, nu=34, nv=17, slump=.0, ears=True, crumple=.03, open_=False):
    """a carrier bag of thin plastic, full of something, set down: flat below, sunk above, its two handles standing up"""
    g = R(seed); u, v = np.meshgrid(np.linspace(0, 2 * np.pi, nu + 1), np.linspace(0, 1, nv + 1)); q = np.interp(v, (0, .10, .16, .38, .62, .84, 1), (.02, .86, .97, 1.04, .90, .52, .05)); y = np.interp(v, (0, .10, .16, .38, .62, .84, 1), (0, .0, .07, .42, .80, .97, .93)); lob = 1 + .10 * np.sin(2 * u + g.uniform(0, 6)) + .07 * np.sin(3 * u + g.uniform(0, 6)) + .04 * np.sin(5 * u + g.uniform(0, 6))
    P = np.stack([q * lob * np.cos(u) * w / 2, y * h * (1 + .10 * np.sin(u + g.uniform(0, 6)) + .07 * np.sin(2 * u + g.uniform(0, 6))), -q * lob * np.sin(u) * d / 2], 2); a = film(P, seed + 7, crumple) * np.clip(v * 7, 0, 1); out = np.stack([np.cos(u), .35 + 0 * u, -np.sin(u)], 2); P = P + out * a[..., None]; P[..., 1] = np.maximum(P[..., 1], .001); P[:, -1] = P[:, 0]; k.net(P, mat)
    if ears:
        for s in (1, -1):
            a = g.uniform(-.5, .5); c, q = math.cos(a), math.sin(a); L = [( -.055, .90 * h, 0), (-.060, 1.10 * h, .01 * s), (-.034, 1.28 * h, .022 * s), (.012, 1.31 * h, .03 * s), (.046, 1.16 * h, .022 * s), (.050, .90 * h, 0)]; L = np.array([(x * c, y_, z + s * .022 + x * q) for x, y_, z in L]); t = np.linspace(0, 5, 21); L = np.stack([np.interp(t, range(6), L[:, i]) for i in range(3)], 1); wd = np.stack([0 * t, 0 * t, .014 + .004 * np.sin(t * 5)], 1); wd = wd @ np.array([[c, 0, q], [0, 1, 0], [-q, 0, c]]); k.net(np.stack([L - wd, L + film(L, seed + 3, .010)[:, None] * [0, 0, 1], L + wd], 1), mat, two=True)
def packet(k, w, h, t, name, seed=1, mat='h3bags', fin=.045, nu=22, nv=26):
    """a blown-up bag of crisps lying on its back, welded across both ends; top edge away from the reader"""
    g = R(seed); u, v = np.meshgrid(np.linspace(-1, 1, nu + 1), np.linspace(-1, 1, nv + 1)); lim = 1 - 2 * fin / h; q = np.clip(1 - (np.abs(v) / lim) ** 3.2, 0, 1) ** .62 * np.clip(1 - np.abs(u) ** 2.8, 0, 1) ** .60; end = np.clip((np.abs(v) - lim) / (1 - lim), 0, 1); wv = np.exp(-np.clip(lim - np.abs(v), 0, 1) / .20)
    cr = wv * (np.sin(u * 17 + g.uniform(0, 6)) * .5 + np.sin(u * 29 + g.uniform(0, 6)) * .3) * .008 * (1 - end) * (q > .02); P = np.stack([u * w / 2 * (1 - .10 * q ** .8 + .05 * wv * (1 - end)), .003 + q * t + cr + end * .006 * np.abs(np.sin(u * 4 + g.uniform(0, 3))) + .0012 * end * np.sign(np.sin(v * h * 900)), -v * h / 2 * (1 - .05 * (1 - np.abs(u) ** 2) * q.max())], 2); P[..., 1] += film(P, seed + 5, .012, (18, 60), 8) * q ** .6; P[..., 1] = np.maximum(P[..., 1], .001)
    a, _, c, _ = uvof(name); a, c = np.array(a), np.array(c); U = np.stack([a[0] + (c[0] - a[0]) * (u + 1) / 2, a[1] + (c[1] - a[1]) * (v + 1) / 2], 2); k.net(P, mat, uv=U, lm=0)
def lump(k, w, d, h, mat, seed=1, n=26, rough=.35, uv=None):
    """cloth in a heap, its middle at the origin: round, sunk here and there, folds running to its rim"""
    g = R(seed); u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1)); X, Z = u * np.sqrt(1 - .5 * v ** 2), v * np.sqrt(1 - .5 * u ** 2); r = np.hypot(X, Z); t = np.arctan2(Z, X); y = np.clip(1 - r ** 2.4, 0, 1) ** .62
    for _ in range(4): cx, cz, s, q = g.uniform(-.7, .7), g.uniform(-.7, .7), g.uniform(.18, .42), g.uniform(-.34, .16); y = y * (1 + q * np.exp(-((X - cx) ** 2 + (Z - cz) ** 2) / (s * s)))
    for _ in range(7): a, b, q = g.uniform(0, np.pi), g.uniform(-.8, .8), g.uniform(.05, .13) * rough / .35; e = X * np.cos(a) + Z * np.sin(a) - b + .14 * np.sin(4 * (Z * np.cos(a) - X * np.sin(a)) + g.uniform(0, 6)); y = y * (1 - q * np.exp(-(e / .05) ** 2)) + q * .6 * np.exp(-((e - .09) / .06) ** 2) * np.clip(1 - r ** 3, 0, 1)
    s = 1 + .07 * np.sin(t * 3 + g.uniform(0, 6)) + .05 * np.sin(t * 7 + g.uniform(0, 6)); k.net(np.stack([X * w / 2 * s, np.maximum(y * h, .0015), -Z * d / 2 * s], 2), mat, uv=uv)
def folded(k, w, d, h, mat, layers=3, seed=1):
    """a blanket folded and laid down: its layers rounded at the front, one on the other, a little out of true"""
    g = R(seed); t = h / layers
    for i in range(layers):
        with k.at(g.normal(0, .008), i * t, g.normal(0, .006), ry=g.normal(0, 1.2)):
            n = 14; x = np.linspace(-w / 2, w / 2, n + 1); th = np.r_[np.linspace(-np.pi / 2, np.pi / 2, 7)]; rows = [(-d / 2, t)] + [(d / 2 - t / 2 + t / 2 * math.cos(a), t / 2 + t / 2 * math.sin(a)) for a in th[::-1]] ; Q = np.array([[(X, y + (.006 * math.sin(X * 17 + i * 2 + z * 9) if y > t * .4 else 0), z + .004 * math.sin(X * 23 + i)) for X in x] for z, y in rows[::-1]]); k.net(Q, mat)
            for sg in (-1, 1): p = [(z, y) for z, y in rows]; p = p + [(-d / 2, 0)]; c = np.array([[sg * w / 2, y, z] for z, y in p]); T = np.array([[0, j, j + 1] for j in range(1, len(c) - 1)]); nn = np.cross(c[1] - c[0], c[2] - c[0])[0]; T = T if nn * sg > 0 else T[:, ::-1]; k.add(c, np.tile([sg, 0, 0], (len(c), 1)), c[:, [2, 1]], T, mat, lm=0)
def ballx(k, x, y, z, rx_, ry_, rz_, mat, n=14, m=9, turn=0, tilt=0, lean=0):
    """an egg: its three half-lengths, turned about the upright, tipped, leant"""
    with k.at(x, y, z, ry=turn, rx=tilt, rz=lean), k.at(m=np.diag([rx_, ry_, rz_, 1.])): k.ball(0, 0, 0, 1., mat, n, m)
def curve(P, m=8):
    P = np.array(P, float); t = np.linspace(0, len(P) - 1, m * (len(P) - 1) + 1); i = np.clip(t.astype(int), 0, len(P) - 2); f = (t - i)[:, None]; g = lambda j: P[np.clip(j, 0, len(P) - 1)]; return .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * f + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * f ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * f ** 3)
def stem(k, P, r, mat, m=6, n=8):
    """a bent, tapering tube through few points"""
    P = np.array(P, float); r = np.array(r, float) if not np.isscalar(r) else np.full(len(P), float(r)); k.tube(curve(P, m), curve(r[:, None], m)[:, 0], mat, n=n)
def holed(k, outer, holes, z, mat, uv, lm=None):
    """a flat face looking to +z with a hole or several in it: outlines [(x, y)], uv: points → picture"""
    import mapbox_earcut as E
    holes = [holes] if np.ndim(holes[0]) == 1 else holes; rings = [np.array(q, float) for q in [outer, *holes]]; P = np.concatenate(rings); T = E.triangulate_float64(P, np.cumsum([len(q) for q in rings]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; k.add(np.c_[P, np.full(len(P), z)], np.tile([0, 0, 1], (len(P), 1)), uv(P), T, mat, P, lm)
def lining(k, hole, z0, z1, mat):
    """the inside of a hole, from z0 (deep) to z1: seen from within"""
    p = np.array(hole, float); A = ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum(); p = p if A > 0 else p[::-1]; n = len(p); X = np.stack([np.c_[p, np.full(n, z)] for z in (z0, z1)]); d = np.roll(p, -1, 0) - np.roll(p, 1, 0); N = nrm(np.c_[-d[:, 1], d[:, 0], np.zeros(n)]); k.ring(X, np.stack([N, N]), mat, lm=0, flip=True)
def stadium(x0, y0, x1, y1, r, n=5): t = np.linspace(0, math.pi / 2, n + 1); return [(cx + r * math.cos(u + o), cy + r * math.sin(u + o)) for cx, cy, o in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, math.pi / 2), (x0 + r, y0 + r, math.pi), (x1 - r, y0 + r, 1.5 * math.pi)) for u in t]
# ─────────────────────────────────────────────── the wall unit and what it holds
U0, U1, U2, U3 = .02, .65, 1.58, 2.19; ZU, ZL, UT = .48, .555, 1.94; SM, S1, S2, T1, T2 = .69, 1.254, 1.543, 1.015, 1.40; RL = .495                  # wardrobe, television's bay, books' bay; how deep above and below; the top; the shelves; the rail over the doors
def knob(k, x, y, z):
    with k.at(x, y, z, rx=90): k.lathe([(.006, 0), (.0052, .006), (.0095, .009), (.0125, .015), (.0118, .020), (.0070, .024), (1e-4, .0255)], 'gl#5e1c0c', 12)
def pull(k, x, y0, y1, z):
    """a bowed handle of brass on two feet (030, 034)"""
    [k.box(x - .009, y - .010, z, x + .009, y + .010, z + .0035, 'h3brass', r=.0015, lm=0) for y in (y0, y1)]; k.tube([(x, y0, z + .002), (x, y0 + .002, z + .018), (x, y0 + .014, z + .027), (x, (y0 + y1) / 2, z + .030), (x, y1 - .014, z + .027), (x, y1 - .002, z + .018), (x, y1, z + .002)], [.0042, .0042, .0050, .0062, .0050, .0042, .0042], 'h3brass', n=8)
def unit(k):
    """wardrobe, television's bay, books' bay: burr and straight veneer, every edge a half-round bead (024, 030, 032, 034, 059)"""
    rim, burr, door = 'h3rim', 'h3burr', 'h3door'; r, m, s1, s2, t1, t2 = RL, SM, S1, S2, T1, T2; pw = .030; up, on = (1, 0, 0), (0, -1, 0)
    # the wardrobe: one tall door over two rows of drawers
    zw = .585; a, b = U0, U1 - .012; k.box(a, .07, .01, b, UT, zw - .02, door, r=.003, grain='y', skip='z', lm=30); [rod(k, [(x, 0, zw - .020), (x, UT, zw - .020)], .030, .018, rim) for x in (a + .016, b - .016)]; [rod(k, [(a + .03, y, zw - .020), (b - .03, y, zw - .020)], w, d, rim, on) for y, w, d in ((UT - .018, .036, .020), (.086, .032, .018), (.598, .026, .016))]
    k.box(a + .033, .613, zw - .022, b - .033, UT - .038, zw - .004, door, r=.0025, grain='y'); pull(k, b - .062, 1.13, 1.25, zw - .004); [k.box(a + .033, y0, zw - .022, b - .033, y1, zw - .005, burr, r=.0025, grain='x') for y0, y1 in ((.105, .338), (.346, .583))]; [knob(k, x, y, zw - .005) for x in (a + .12, b - .13) for y in (.222, .465)]
    for x0, x1, bays in ((U1, U2, 2), (U2, U3, 1)):
        a, b = x0 + pw, x1 - pw
        k.box(x0, .07, .012, x0 + .018, r, ZL - .02, door, lm=30); k.box(x1 - .018, .07, .012, x1, r, ZL - .02, door, lm=30); k.box(x0, r, .012, x0 + .018, UT, ZU - .02, door, lm=30, grain='y'); k.box(x1 - .018, r, .012, x1, UT, ZU - .02, door, lm=30, grain='y'); k.box(a, .075, .02, b, .10, ZL - .02, door, lm=30)
        for q in (x0 + pw / 2, x1 - pw / 2):                      # the posts: round below, a bow back to the shallower part, round again to the top
            sec = rr(pw - .001, .030, .0135, 4); path = [(q, 0, ZL - .016), (q, .17, ZL - .016), (q, .34, ZL - .016), (q, r - .01, ZL - .016)]; sweep(k, path, sec, rim, caps=False); sweep(k, curve([(q, r + .012, ZL - .016), (q, r + .052, ZL - .019), (q, r + .10, ZU + .012), (q, r + .150, ZU - .012), (q, m + .01, ZU - .016)], 3), sec, rim); sweep(k, [(q, y, ZU - .016) for y in np.linspace(m + .012, UT, 5)], sec, rim)
        rod(k, [(a, .086, ZL - .024), (b, .086, ZL - .024)], .034, .026, rim, on); k.box(x0, r - .014, .02, x1, r + .008, ZL - .012, door, lm=20); rod(k, [(a - .002, r - .001, ZL - .020), (b + .002, r - .001, ZL - .020)], .030, .026, rim, on); rod(k, [(x0 + .001, r + .004, ZL - .006), (x1 - .001, r + .004, ZL - .006)], .018, .008, rim, on)
        w = (b - a) / bays
        for i in range(bays): k.box(a + i * w + .0015, .105, ZL - .024, a + (i + 1) * w - .0015, r - .018, ZL - .007, burr if bays == 2 else door, r=.0025, grain='y', lm=60); pull(k, a + w - .034 if (bays == 2 and i == 0) else a + i * w + .034, .262, .352, ZL - .007)
        k.box(a, m - .025, .02, b, m, ZU - .004, door, lm=48); rod(k, [(a, m - .012, ZU - .010), (b, m - .012, ZU - .010)], .032, .024, rim, on); zf = ZU - .004
        if bays == 2:                                             # the long drawer with a slot for the player, a small one beside it
            xm = a + .53; rod(k, [(xm + .011, r + .012, zf - .006), (xm + .011, m - .026, zf - .006)], .020, .012, rim); k.box(xm + .023, r + .014, zf - .018, b - .001, m - .029, zf, burr, r=.0025, grain='x'); knob(k, (xm + b) / 2 + .01, (r + m) / 2, zf); y0, y1 = r + .014, m - .029; h = stadium(a + .028, r + .060, xm - .036, r + .128, .024); holed(k, rect(a + .001, y0, xm - .001, y1), h, zf, burr, lambda p: p[:, ::1], 60); lining(k, h, zf - .10, zf, 'mt#1c0f08'); k.quad((a + .02, r + .05, zf - .10), (xm - .03, r + .05, zf - .10), (xm - .03, r + .14, zf - .10), (a + .02, r + .14, zf - .10), 'dark', lm=0)
            k.box(a + .050, r + .064, .16, xm - .058, r + .120, zf - .022, 'gl#17181b', r=.004, lm=0); face(k, a + .054, r + .068, xm - .062, r + .116, zf - .0215, 'dvd', mat='h3gloss')
        else: k.box(a, r + .014, zf - .018, b, m - .029, zf, door, r=.0025, grain='x', lm=60); [knob(k, x, (r + m) / 2, zf) for x in (a + .10, b - .13)]
        for y in ((s1, s2) if bays == 2 else (t1, t2)): k.box(x0 + .018, y - .022, .02, x1 - .018, y, ZU - .02, door, lm=48); rod(k, [(a, y - .011, ZU - .024), (b, y - .011, ZU - .024)], .028, .018, rim, on)
        k.box(x0, UT - .022, .012, x1, UT, ZU - .012, door, lm=30); rod(k, [(a, UT - .014, ZU - .026), (b, UT - .014, ZU - .026)], .030, .022, rim, on); g0 = s2 if bays == 2 else t2; k.box(x0 + .018, (s1 if bays == 2 else m), .012, x1 - .018, UT, .02, door, skip='z', lm=30, grain='y'); c = (a + b) / 2
        for i, z in ((0, ZU - .030), (1, ZU - .040)): p, q = (a if i else c - .02), (c + .02 if i else b); k.quad((p, g0 + .004, z), (q, g0 + .004, z), (q, UT - .03, z), (p, UT - .03, z), 'glass', lm=0); e = q if i else p; k.box(e - .0015, g0 + .004, z - .002, e + .0015, UT - .03, z + .002, 'gl#7fa396', lm=0)
        [k.box(x - .018, UT - .046, ZU - .044, x + .018, UT - .030, ZU - .024, 'gl#17181a', r=.002, lm=0) for x in (a + .05, b - .05)]
    k.solid((0, 0, 0), (U3, UT, ZL))
def television(k):
    """a dark grey tube set, 21 inches, switched off: a flat front with cut lower corners, its loudspeakers folded back at both sides (029, 034, 035)"""
    a = 'pl#4a4e52'; Y = .43; f = [(-.150, 0), (.150, 0), (.212, .055), (.212, Y), (-.212, Y), (-.212, .055)]; h = [(-.176, .098), (.176, .098), (.182, .13), (.184, .26), (.182, .382), (.176, .404), (-.176, .404), (-.182, .382), (-.184, .26), (-.182, .13)]; holed(k, f, h, .05, a, lambda p: p, 0)
    lining(k, h, .026, .05, 'pl#565b61'); k.sheet(lambda u, v: np.array([(u - .5) * .372, .094 + v * .314, .024 + .010 * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)]), 12, 9, 'h3screen', uv='unit', lm=0); face(k, -.205, .016, .205, .067, .0506, 'tvfoot')
    k.box(-.034, .076, .05, .034, .088, .0508, 'pl#8d9196', lm=0)                                                # (a plate where the maker's name was)
    side = [(.212, .05), (.262, -.045), (.262, -.13), (.205, -.24), (.16, -.38)]                                  # seen from above: the loudspeaker's slant, the flank, the tube's back
    for sx in (1, -1):
        for i, ((x0, z0), (x1, z1)) in enumerate(zip(side[:-1], side[1:])):
            y0, y1 = (.055, Y) if i == 0 else (.03, Y - .004) if i == 1 else (.04, Y - .03) if i == 2 else (.07, Y - .09); c = a if i < 2 else 'pl#2a2c30'; p = [(sx * x0, y0, z0), (sx * x1, y0 + (.0 if i < 2 else .03), z1), (sx * x1, y1 - (0 if i < 2 else .05), z1), (sx * x0, y1, z0)]; p = p if sx > 0 else [p[1], p[0], p[3], p[2]]; k.quad(*p, c, lm=0)
            if i == 0: d = nrm(np.array([z0 - z1, 0, x1 - x0])) * [sx, 1, 1] * .0012; q = lambda s, y: np.array([sx * (x0 + (x1 - x0) * s), y, z0 + (z1 - z0) * s]) + d; p = [q(.14, .11), q(.88, .11), q(.88, .39), q(.14, .39)]; p = p if sx > 0 else [p[1], p[0], p[3], p[2]]; k.quad(*p, 'h3dots#5c6066', uv=[[0, 0], [.075, 0], [.075, .28], [0, .28]], lm=0)
    top = [(-.262, -.045), (-.212, .05), (.212, .05), (.262, -.045), (.262, -.13), (.205, -.24), (-.205, -.24), (-.262, -.13)]; P = np.array([(x, Y - (.004 if z < 0 else 0) - (.03 if z < -.2 else 0), z) for x, z in top]); k.add(P, np.tile([0, 1, 0], (8, 1)), P[:, [0, 2]], [[0, i, i + 1] for i in range(1, 7)], a, lm=0)
    [k.quad(*q, a, lm=0) for q in (((.150, 0, .05), (.150, 0, -.04), (.212, .055, -.02), (.212, .055, .05)), ((-.150, 0, -.04), (-.150, 0, .05), (-.212, .055, .05), (-.212, .055, -.02)))]; k.box(-.15, .0, -.20, .15, .02, .045, 'pl#2a2c30', lm=0); k.box(-.19, .04, -.30, .19, .36, -.20, 'pl#26282c', r=.03, lm=0)
def ontv(k):
    """on the set: two black adapters with their leads, the rod of an aerial, a thick bundle of cables going up behind the shelf (029, 035, 039)"""
    k.box(-.175, 0, -.055, -.070, .052, .012, 'pl#17181a', r=.007, lm=0); k.box(-.058, 0, -.05, -.02, .062, -.012, 'pl#1b1c1e', r=.005, lm=0); [stem(k, P, .0032, 'pl#131415', n=5) for P in ([(-.085, .03, .005), (-.075, .085, 0), (-.05, .15, -.03), (.0, .16, -.06), (.03, .12, -.08)], [(-.04, .06, -.03), (-.028, .10, -.03), (.0, .105, -.05), (.03, .07, -.07)], [(-.12, .05, -.03), (-.11, .13, -.05), (-.02, .19, -.08), (.05, .15, -.10)])]
    k.cyl((.055, .012, -.04), (-.11, .155, -.02), .0042, 'gl#3a3d42', r1=.0032, n=7); k.ball(-.112, .157, -.02, .0065, 'pl#d8c48a', 8, 6); [stem(k, [(.03 + i * .007, .0, -.03 - i * .004), (.045 + i * .005, .06, -.07), (.02 + i * .006, .135, -.10), (.0 + i * .009, .19, -.09), (-.012 + i * .009, .25, -.05)], .0048, 'pl#0f1011', n=6) for i in range(5)]; k.box(.0, .10, -.115, .05, .122, -.075, 'pl#121314', r=.003, lm=0)
def hifi(k):
    """a loudspeaker box with a silver front: a dark round port behind a three-armed web in a screwed plate, four knobs; below a bowed groove and in it a hollow like a petal; in its side a black cone (033, 034)"""
    k.box(-.095, 0, -.21, .095, .30, .055, 'pl#1d1e20', r=.003, lm=0); s = 'h3silver'; cy, cx, r0 = .228, -.022, .0345
    [k.quad(*q, 'pl#b8babb', lm=0) for q in (((.095, 0, .071), (.095, 0, .05), (.095, .30, .05), (.095, .30, .071)), ((-.095, 0, .05), (-.095, 0, .071), (-.095, .30, .071), (-.095, .30, .05)), ((-.095, .30, .071), (.095, .30, .071), (.095, .30, .05), (-.095, .30, .05)))]
    half = lambda y: .083 * np.clip(1 - np.clip((.168 - y) / .150, 0, 1) ** (2 / .95), 0, 1) ** .375; ys = .168 - .150 * np.sin(np.linspace(0, np.pi / 2, 13)); U_ = [(-half(y), y) for y in ys] + [(half(y), y) for y in ys[-2::-1]]                       # the groove's bow, from its left end down and up to its right end
    port = [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 33)[:-1]]; q = np.array(uvof('hifi')); holed(k, rect(-.095, .001, .095, .300), [port, U_], .0712, 'h3print', lambda p: q[0] + (p - [-.095, .001]) / [.190, .299] * (q[2] - q[0]), 0)
    t = np.linspace(0, 2 * np.pi, 41); ring = lambda prof_, m_: k.net(np.array([[(cx + r * math.cos(a), cy + r * math.sin(a), z) for a in t] for r, z in prof_]), m_, lm=0); o = np.array([(cx + float(np.clip(.066 * math.cos(a), -.052, .052)), cy + .054 * math.sin(a)) for a in t[:-1]]); holed(k, o, [(cx + .046 * math.cos(a), cy + .046 * math.sin(a)) for a in t[:-1:2]], .0742, s, lambda p: p, 0); k.net(np.array([[(x, y, z) for x, y in np.r_[o, o[:1]]] for z in (.0712, .0742)]), s, lm=0)
    ring(((.046, .0742), (.0445, .0800), (.0385, .0812), (.0345, .0770)), s); ring(((.0345, .0770), (.0300, .0690), (.0200, .050), (.0150, .034), (.001, .033)), 'gl#1a1b1d'); [k.cyl((cx, cy, .062), (cx + .034 * math.cos(a), cy + .034 * math.sin(a), .075), .0019, 'pl#d8dadb', n=6) for a in np.radians((95, 215, 335))]; k.cyl((cx, cy, .060), (cx, cy, .066), .006, 'pl#d8dadb', n=10); [k.ball(cx + .0495 * math.cos(a), cy + .0475 * math.sin(a), .0745, .0022, s, 6, 3) for a in np.linspace(0, 2 * np.pi, 13)[:-1] + .2]
    for y in (.277, .249, .221, .193):
        with k.at(.070, y, .0712, rx=90): k.lathe([(.0095, 0), (.0092, .008), (.0078, .0105), (1e-4, .011)], s, 14, sharp=(1,))
    p = np.array(U_); d = nrm(np.gradient(p, axis=0)); n_ = np.c_[-d[:, 1], d[:, 0]]; at_ = lambda e, z: np.c_[p + n_ * e, np.full(len(p), z)]                      # (n_ looks into the bow)
    for (e0, z0), (e1, z1), m_ in (((0, .0712), (.0025, .0655), 'gl#54575a'), ((.0025, .0655), (.0060, .0650), 'gl#2e3033'), ((.0060, .0650), (.0085, .0722), s)): k.net(np.stack([at_(e0, z0), at_(e1, z1)]), m_, lm=0)
    def tongue(u, v): y = .168 - v * .1415; h = np.maximum(half(y) - .0085, .0005); x = (2 * u - 1) * h; w = np.maximum(.050 * (1 - np.clip((.168 - y) / .098, 0, 1) ** 1.35), 1e-4); q_ = np.clip(1 - np.abs(x) / w, 0, 1); return np.array([x, y, .0722 + .003 * (1 - (2 * u - 1) ** 2) - .024 * np.sin(q_ * np.pi / 2) ** 1.4 * np.clip((.168 - y) / .010, 0, 1) ** .5 * (1 - np.clip((.168 - y) / .098, 0, 1)) ** .6])
    u, v = np.meshgrid(np.linspace(0, 1, 21), np.linspace(1, 0, 15)); k.net(np.moveaxis(tongue(u, v), 0, -1), s, lm=0)
    o = [(.0952, .150 + .105 * math.sin(a), -.075 + .052 * math.cos(a)) for a in np.linspace(0, -2 * np.pi, 29)]; c = np.array([.0962, .150, -.075]); k.add(np.r_[[c], o], np.tile([1, 0, 0], (30, 1)), np.r_[[[0, 0]], np.array(o)[:, [2, 1]]], [[0, 1 + i, 2 + i] for i in range(28)], 'h3dots#6e7072', lm=0)
def tuner(k):
    """the black box lying on it, a grey one on that (029, 034)"""
    k.box(-.178, 0, -.22, .178, .060, .05, 'gl#121315', r=.004, lm=0); face(k, -.174, .003, .174, .057, .0506, 'tuner', mat='h3gloss'); k.box(-.075, .060, -.10, .055, .077, .035, 'pl#6f737a', r=.005, lm=0); [k.box(-.060 + i * .013, .077, .012, -.052 + i * .013, .0795, .022, 'pl#3f4348', lm=0) for i in range(8)]
def chick(k):
    """a green wind-up toy: a bell of a bird with a comb, round eyes, a small beak, a key at its side (033)"""
    g = 'gl#17903a'; k.box(-.034, 0, -.026, .034, .012, .028, g, r=.004, lm=0); k.box(-.030, .012, -.022, .030, .026, .024, g, r=.004, lm=0); k.box(-.012, .008, .024, .012, .024, .030, 'mt#15241a', r=.002, lm=0); k.lathe([(.031, .022), (.033, .034), (.031, .050), (.025, .068), (.017, .084), (.009, .094), (1e-4, .097)], g, 18); [ballx(k, 0, y, z, .004, .010, .009, g, 8, 6) for y, z in ((.100, .006), (.104, -.004), (.098, -.013))]; [ballx(k, 0, y + .006, z + .002, .0044, .005, .005, 'gl#d85a2a', 7, 5) for y, z in ((.100, .006), (.106, -.004))]
    for s in (-1, 1): [k.ball(s * x, .068, z, r_, 'gl#' + c, 10, 7) for x, z, r_, c in ((.0175, .0165, .0088, 'e8a08a'), (.0190, .0190, .0070, 'f4f2ec'), (.0205, .0225, .0042, '15161a'))]
    ballx(k, 0, .052, .031, .0052, .0072, .007, 'gl#e88a24', 9, 6); k.ball(0, .058, .034, .0028, 'gl#f2e2b0', 6, 4); k.cyl((-.034, .012, .008), (-.047, .012, .008), .0028, g, n=7); k.box(-.058, .006, .006, -.046, .019, .010, g, r=.002, lm=0); [k.box(x - .009, 0, .024, x + .009, .006, .040, g, r=.003, lm=0) for x in (-.017, .017)]
def speaker(k):
    """a small pale loudspeaker with a bowed head, a cloth front (039, 048)"""
    o = arch(-.055, 0, .055, .172, .018, 10); field(k, o, [(0, -.13), (0, .0), (.004, .004)], 'pl#c9ccca'); i = arch(-.043, .040, .043, .158, .013, 10); field(k, i, [(0, .004), (.003, .0068)], 'h3dots#b9bdbc'); k.box(-.018, .016, .004, .018, .024, .005, 'pl#8f9596', lm=0)
def stereo(k):
    """a tape deck of pale metal, a thin player on it, a red box on that (032, 039, 048)"""
    k.box(-.205, .008, -.26, .205, .084, .0, 'pl#8d8b80', r=.003, lm=0); face(k, -.205, .008, .205, .084, .0008, 'stereo'); [k.cyl((x, 0, -.03), (x, .01, -.03), .012, 'pl#1a1a1c', n=8) for x in (-.17, .17)]
    with k.at(-.004, .085, -.012): k.box(-.180, 0, -.22, .180, .038, .0, 'gl#1b1c1f', r=.003, lm=0); face(k, -.180, .0, .180, .038, .0008, 'dvd')
    with k.at(-.118, .124, -.045, ry=3): k.box(-.080, 0, -.12, .080, .050, .0, 'gl#b3151a', r=.002, lm=0); face(k, -.079, .001, .079, .049, .0006, 'redbox', mat='h3gloss'); k.box(-.012, .046, -.004, .016, .053, .002, 'pa#f0ece2', lm=0)
def duck(k, s=1.):
    with k.at(s=s): ballx(k, 0, .030, -.004, .026, .028, .034, 'gl#e6bb18', 14, 9); k.ball(0, .068, .008, .0205, 'gl#e9c022', 12, 8); ballx(k, 0, .064, .030, .010, .0042, .009, 'gl#d8641e', 9, 6); [k.ball(s_ * .010, .073, .0245, .0030, 'gl#121214', 6, 4) for s_ in (-1, 1)]; stem(k, [(0, .040, -.028), (0, .052, -.040), (0, .060, -.046)], [.012, .007, .002], 'gl#e6bb18', 3, 7); [ballx(k, s_ * .024, .034, -.004, .006, .014, .020, 'gl#dcae14', 8, 6) for s_ in (-1, 1)]
def gourd(k):
    """the blue-and-white bottle, two bellies and a stopper (032, 059)"""
    k.lathe([(.020, 0), (.024, .003), (.040, .022), (.042, .040), (.030, .062), (.021, .072), (.024, .084), (.026, .096), (.017, .112), (.011, .128), (.010, .142), (.013, .146), (.011, .152), (.005, .160), (1e-4, .163)], 'gl#e8ecee', 22); b = 'gl#3a5a9e'; g = R(4); [k.lathe([(r + .0006, y), (r + .0006, y + .0022)], b, 22) for r, y in ((.0252, .004), (.0215, .073), (.0112, .127))]; [ballx(k, .0385 * math.cos(a), .034 + .010 * math.sin(3 * a), .0385 * math.sin(a), .0045, .009, .0045, b, 7, 5, turn=0) for a in np.linspace(0, 6.28, 11)[:-1]]; [ballx(k, .0232 * math.cos(a), .091, .0232 * math.sin(a), .003, .005, .003, b, 6, 4) for a in np.linspace(.3, 6.58, 8)[:-1]]
def teapot(k, s=1., c='e9ecea', blue=True):
    with k.at(s=s):
        k.lathe([(.026, 0), (.028, .003), (.046, .020), (.050, .040), (.044, .060), (.030, .070), (.026, .072), (.024, .078), (.010, .084), (.007, .088), (.010, .094), (1e-4, .099)], 'gl#' + c, 20); stem(k, [(.040, .026, 0), (.066, .040, 0), (.080, .062, 0), (.092, .074, 0)], [.011, .008, .006, .005], 'gl#' + c, 4, 8); stem(k, [(-.044, .058, 0), (-.070, .066, 0), (-.080, .046, 0), (-.066, .026, 0), (-.046, .022, 0)], .0044, 'gl#' + c, 4, 7)
        if blue: [ballx(k, .046 * math.cos(a), .042, .046 * math.sin(a), .006, .010, .006, 'gl#4a68a8', 7, 5) for a in (.9, 1.6, 2.3)]; k.lathe([(.0296, .0685), (.0286, .0705)], 'gl#4a68a8', 20)
def tumbler(k, h=.088, r=.029):
    """a glass stood on its mouth, a gilt band round it"""
    k.lathe([(r, 0), (r * .985, .010), (r * .90, h - .006), (r * .84, h), (1e-4, h)], 'cup', 14); k.lathe([(r * .996, .010), (r * .99, .014)], 'h3brass', 14)
def chinadog(k):
    """a white china dog with a brown patch, sitting (032, 059)"""
    w, b = 'gl#ece7dd', 'gl#b0672c'; ballx(k, 0, .058, -.010, .040, .058, .046, w, 14, 10); ballx(k, 0, .088, .012, .031, .036, .030, w, 12, 8); [stem(k, [(s * .020, .075, .026), (s * .022, .035, .040), (s * .022, .008, .044)], [.013, .010, .011], w, 3, 8) for s in (-1, 1)]; [ballx(k, s * .034, .020, .008, .017, .020, .034, w, 10, 7) for s in (-1, 1)]; [ballx(k, s * .036, .008, .034, .012, .008, .018, w, 8, 6) for s in (-1, 1)]
    k.ball(0, .134, .018, .031, w, 14, 9); ballx(k, 0, .124, .046, .015, .012, .016, w, 10, 7); k.ball(0, .129, .061, .0050, 'gl#1c1614', 7, 5); [k.ball(s * .013, .141, .044, .0036, 'gl#1c1614', 7, 5) for s in (-1, 1)]; [ballx(k, s * .030, .132, .008, .007, .022, .013, b, 9, 7, lean=s * 14) for s in (-1, 1)]; ballx(k, .012, .150, .010, .020, .014, .020, b, 9, 6); ballx(k, -.026, .070, -.026, .017, .028, .024, b, 9, 7); stem(k, [(.026, .015, -.044), (.052, .020, -.030), (.056, .032, -.008)], [.010, .008, .004], w, 3, 7)
def books(k):
    """a row of comics; on them two piles lying and some old ones standing; at the left end three fallen over; a black torch before them (031, 033, 034)"""
    L = PR['books']; tot = sum(b[0] for b in L); x = 0; g = R(3); a, b, c, d = PR['at']['row']
    for w, h in L:
        z = g.uniform(-.004, .002); k.box(x + .0003, 0, -.118, x + w - .0003, h, z, 'pa#d9cfb8', lm=0, skip='yZ', mats={'x': 'pa#cfc6b4', 'X': 'pa#cfc6b4'}); u0, u1 = a + (c - a) * x / tot, a + (c - a) * (x + w) / tot; k.quad((x + .0003, 0, z), (x + w - .0003, 0, z), (x + w - .0003, h, z), (x + .0003, h, z), 'h3print', uv=[[u0, b], [u1, b], [u1, b + (d - b) * h / .176], [u0, b + (d - b) * h / .176]], lm=0); x += w
    for name, x0, wide in (('pileA', .004, .196), ('pileB', .208, .184)):
        a, b, c, d = PR['at'][name]; th = PR['lies'][name]; tot_ = sum(th); y = .1765 + tot_; acc = 0
        for t in th:
            dx, dz = g.uniform(-.004, .005), g.uniform(-.006, .002); y -= t; v1, v0 = d - (d - b) * acc / tot_, d - (d - b) * (acc + t) / tot_; acc += t; X0, X1 = x0 + dx, x0 + dx + wide * g.uniform(.95, 1); k.box(X0, y, -.128, X1, y + t - .0004, dz, 'pa#e2dac6', lm=0, skip='yZ', mats={'Y': 'pa#c4c8d0'}); k.quad((X0, y, dz), (X1, y, dz), (X1, y + t - .0004, dz), (X0, y + t - .0004, dz), 'h3print', uv=[[a, v0], [c, v0], [c, v1], [a, v1]], lm=0)
    a, b, c, d = PR['at']['old']; x = .402
    for i in range(8): w = .0148; h = .126 - .004 * (i % 3); k.box(x, .1765, -.105, x + w - .0004, .1765 + h, -.004 * (i % 2), 'pa#bfb291', lm=0, skip='yZ'); u0, u1 = a + (c - a) * i / 8, a + (c - a) * (i + 1) / 8; z = -.004 * (i % 2); k.quad((x, .1765, z), (x + w - .0004, .1765, z), (x + w - .0004, .1765 + h, z), (x, .1765 + h, z), 'h3print', uv=[[u0, b], [u1, b], [u1, d], [u0, d]], lm=0); x += w
    for i, (y, rz, c1) in enumerate(((.0, 0, 'e9e4d6'), (.013, -3, 'e2dccb'), (.027, -9, 'd6c8ac'))):          # fallen over at the left end, their pages to the front
        with k.at(.002 + i * .004, y, .035, rz=rz): k.box(0, 0, -.052, .125, .012, .052, 'pa#' + c1, r=.001, lm=0, mats={'Y': 'pa#' + ('b8322c', 'd8d2c4', 'a88a5a')[i]})
    with k.at(.462, 0, .030): k.lathe([(.0225, 0), (.0235, .004), (.0235, .042), (.0180, .052)], 'gl#141517', 8, sharp=(1, 2)); k.lathe([(.0165, .050), (.0165, .134)], 'chrome', 18); k.lathe([(.0180, .132), (.0215, .146), (.0225, .152), (.0225, .172), (.0210, .176), (1e-4, .176)], 'gl#17181a', 20); [k.lathe([(.0170, y), (.0170, y + .002)], 'gl#2a2b2e', 18) for y in (.062, .124)]; k.box(-.004, .096, .0150, .004, .112, .0185, 'gl#141517', r=.002, lm=0)
    with k.at(.262, 0, .028): ballx(k, 0, .009, 0, .015, .010, .012, 'h3brass', 12, 8); [k.lathe([(r, y), (r, y + .0012)], 'mt#6a4a14', 12) for r, y in ((.0128, .012), (.0088, .016))]; ballx(k, -.015, .006, .004, .005, .005, .005, 'h3brass', 8, 6)
    k.ball(.392, .006, .030, .0062, 'gl#141416', 9, 6); k.box(.150, .001, .022, .205, .006, .034, 'pa#5a5244', lm=0)
def discs(k):
    """a pile of discs in their cases, a torn plastic bag on it (031, 032)"""
    a, b, c, d = PR['at']['discs']; g = R(9)
    for i in range(16): y = i * .0104; dx, dz = g.uniform(-.004, .006), g.uniform(-.006, .004); v0, v1 = b + (d - b) * i / 16, b + (d - b) * (i + 1) / 16; k.box(dx, y, -.125, dx + .142, y + .0098, dz, 'gl#2a2d33', lm=0, skip='Z'); k.quad((dx, y, dz), (dx + .142, y, dz), (dx + .142, y + .0098, dz), (dx, y + .0098, dz), 'h3print', uv=[[a, v0], [c, v0], [c, v1], [a, v1]], lm=0)
    u, v = np.meshgrid(np.linspace(0, 1, 13), np.linspace(0, 1, 10)); P = np.stack([-.004 + u * .19, .1675 + .010 * np.sin(u * 5) + 0 * v, .012 - v * .13], 2); P[..., 1] += film(P, 31, .030, (30, 90), 9) - np.clip(u - .80, 0, 1) * .10; P[..., 1] = np.maximum(P[..., 1], .1668); k.net(P, 'h3film#6a3a4a', two=True)
def clock(k):
    """a clock in a bowed case of orange wood, gilt round its face (031, 032)"""
    o = arch(-.052, 0, .052, .128, .030, 12); field(k, o, [(0, -.045), (0, .010), (.004, .015)], 'gl#8f3f16', cap='h3rim#e8a070'); k.box(-.056, -.004, -.048, .056, .008, .020, 'h3brass', r=.002, lm=0)
    with k.at(0, .074, .015, rx=90): k.lathe([(.0445, 0), (.0445, .006), (.0405, .009), (.0385, .0065)], 'h3brass', 30, sharp=(1,)); dial(k, .0388, .0062, 'clock', 30, 'h3gloss'); k.disc(.0385, .0082, 'glass', 24)
def blackbox(k):
    k.box(-.125, 0, -.17, .125, .080, .0, 'pl#141519', r=.006, lm=0); [k.box(-.121, .006 + i * .0092, -.001, .121, .0105 + i * .0092, .0022, 'pl#212329', r=.001, lm=0) for i in range(8)]; [k.box(.1245, .006 + i * .0092, -.165, .1268, .0105 + i * .0092, -.005, 'pl#212329', lm=0) for i in range(8)]
def plug(k): k.lathe([(.013, 0), (.0145, .004), (.0145, .060), (.012, .070), (.012, .080), (1e-4, .081)], 'gl#121315', 14); [k.cyl((s * .0055, .08, 0), (s * .0055, .096, 0), .0016, 'steel', n=6) for s in (-1, 1)]
def saline(k):
    """a soft bottle with a nozzle, its label green; beside it cotton buds in a tub (031, 048)"""
    k.lathe([(.029, 0), (.032, .004), (.032, .110), (.027, .130), (.014, .148), (.012, .152)], 'h3soft', 20); k.lathe([(.0145, .150), (.0145, .168), (.011, .170), (.0085, .184), (.0050, .200), (.0030, .206), (1e-4, .207)], 'pl#eef0f0', 16, sharp=(1,)); t = np.linspace(0, 2 * np.pi, 25); a, _, c, _ = uvof('saline'); P = np.array([[(.0324 * math.cos(q), y, -.0324 * math.sin(q)) for q in t] for y in (.028, .096)]); U = np.array([[(a[0] + (c[0] - a[0]) * ((q / 6.2832 + .25) % 1.0001), v) for q in t] for v in (a[1], c[1])]); k.net(P, 'h3print', uv=U, lm=0)
def buds(k):
    k.lathe([(.024, 0), (.026, .003), (.027, .050)], 'h3soft', 18); g = R(11); [k.cyl((r * math.cos(a), .006, r * math.sin(a)), (r * 1.1 * math.cos(a), .058 + g.uniform(-.004, .004), r * 1.1 * math.sin(a)), .0022, 'mt#eef0ee', n=5) for a, r in zip(g.uniform(0, 6.28, 26), .021 * np.sqrt(g.random(26)))]
def ontheshelves(k):
    m, s1, s2, t1, t2 = SM, S1, S2, T1, T2
    with k.at(.952, m, .395): television(k)
    with k.at(.952, m + .431, .33): ontv(k)
    with k.at(1.340, m, .385): hifi(k)
    with k.at(1.372, m + .3005, .40): tuner(k)
    with k.at(1.488, m, .430, ry=-14): chick(k)
    [stem(k, P, .003, 'pl#17181a', n=5) for P in ([(1.225, m + .18, .24), (1.232, m + .09, .30), (1.236, m + .01, .36), (1.222, m + .004, .40)], [(1.222, m + .22, .22), (1.240, m + .11, .26), (1.232, m + .004, .33)])]
    for x, ry in ((.742, 4), (1.478, -3)):
        with k.at(x, s1, .435, ry=ry): speaker(k)
    with k.at(1.030, s1, .428): stereo(k)
    with k.at(1.350, s1, .400, ry=24): duck(k)
    with k.at(1.392, s1, .375, ry=-30): duck(k, .82)
    with k.at(1.330, s1, .335): k.lathe([(.014, 0), (.020, .02), (.018, .05), (.010, .066), (1e-4, .074)], 'gl#2f58a8', 12); k.ball(0, .080, .004, .013, 'gl#3a68b8', 10, 7)
    # behind the glass: a glass shelf half way with tumblers on their mouths, the tea things; below it bottle, cups, a small gilt clock, a red book, the china dog
    y = s2 + .180; k.box(.684, y - .006, .06, 1.300, y, .35, 'h3plate', lm=0); k.box(.684, y - .006, .350, 1.300, y, .3512, 'gl#8fbcac', lm=0)
    for i, x in enumerate((.790, .862, .934, 1.006, 1.078)):
        with k.at(x, y, .22 + .02 * (i % 2)): tumbler(k)
    with k.at(1.150, y, .22): k.lathe([(.022, 0), (.034, .012), (.036, .030), (.028, .044), (.030, .047), (.010, .056), (.007, .060), (1e-4, .066)], 'gl#e6eae9', 18)
    with k.at(1.236, y, .21): teapot(k, .82)
    [k.box(x - .022, y, .285, x + .022, y + .014, .315, 'pa#' + c, r=.001, lm=0) for x, c in ((.80, '3a4a9a'), (1.02, 'd88aa0'))]
    with k.at(.745, s2, .33): gourd(k)
    with k.at(.930, s2, .30):
        k.lathe([(.100, 0), (.118, .010), (.115, .0105), (.098, .003), (1e-4, .003)], 'gl#d9dedd', 26)
        for a in np.linspace(0, 6.283, 6)[:-1]:
            with k.at(.062 * math.cos(a), .003, .062 * math.sin(a) + .01): k.lathe([(.013, 0), (.023, .012), (.025, .026), (.0235, .026), (.020, .012), (1e-4, .005)], 'gl#e8ecec', 14); k.lathe([(.0253, .021), (.0254, .0225)], 'gl#4a68a8', 14)
    with k.at(1.085, s2, .30, ry=12): teapot(k, .72)
    with k.at(.905, s2, .10, rx=-8): field(k, rect(-.066, 0, .066, .132), [(0, -.02), (0, .004), (.004, .007), (.014, .007), (.018, .002)], 'gl#e8e2cc'); field(k, rect(-.047, .019, .047, .113), [(0, .003), (.004, .003)], 'h3brass'); field(k, rect(-.040, .026, .040, .106), [(0, .0035), (.002, .0035)], 'pa#eef0e4')
    [k.box(x - .020, s2, .425, x + .020, s2 + .016, .445, 'gl#15161a', r=.002, lm=0) for x in (1.135, 1.185)]; k.cyl((1.21, s2 + .006, .43), (1.33, s2 + .006, .435), .0055, 'pl#e8c23a', n=8); k.cyl((1.22, s2 + .006, .447), (1.345, s2 + .006, .445), .0055, 'pl#2f8a4a', n=8)
    with k.at(1.318, s2, .345, rz=0, ry=-6), k.at(rx=-14): k.box(-.060, 0, -.030, .070, .150, .0, 'cl#8f1a26', r=.003, lm=0, mats={'X': 'pa#e4ddcc', 'Y': 'pa#e4ddcc'})
    with k.at(1.462, s2, .325, ry=-28): chinadog(k)
    a = U2 + .036
    with k.at(a, m, .438): books(k)
    with k.at(a + .008, t1, .372): discs(k)
    with k.at(a + .305, t1, .385): blackbox(k)
    with k.at(a + .262, t1 + .085, .352): clock(k)
    with k.at(a + .462, t1, .350): plug(k)
    with k.at(a + .502, t1, .300, ry=-20): saline(k)
    with k.at(a + .500, t1, .392): buds(k)
    # over the clock: a picture in a gilt frame (a painting of our own: whose portrait stood there is not drawn), a dark green box, small bottles, a long box of trinkets
    with k.at(a + .225, t2 + .006, .235, rx=-9): framed(k, .185, .250, 'h3paint', 'gilt', y=.125)
    with k.at(a + .432, t2, .270, rz=0, ry=-7): k.box(-.038, 0, -.075, .038, .205, 0, 'gl#12251c', r=.0015, lm=0); face(k, -.038, 0, .038, .205, .0006, 'gift', mat='h3gloss')
    with k.at(a + .050, t2, .385): k.lathe([(.020, 0), (.022, .003), (.022, .062), (.016, .074)], 'pl#eceeec', 16); k.lathe([(.0145, .072), (.0145, .092), (1e-4, .093)], 'pl#f4f5f4', 14, sharp=(1,))
    with k.at(a + .024, t2, .340): bottle(k, .085, .015, 'dfe6e4', 'c8a0b0', .5)
    for x, z, r, h, c, q in ((.140, .39, .017, .036, 'cfe0dc', 'h3brass'), (.196, .36, .020, .042, 'd8b060', 'h3brass'), (.236, .40, .012, .030, 'e8d0c0', 'pl#c84a6a'), (.268, .37, .014, .026, 'e6e2da', 'pl#d8d8d6')):
        with k.at(a + x, t2, z): k.lathe([(r * .9, 0), (r, .003), (r, h * .7), (r * .55, h * .8)], 'gl#' + c, 14); k.lathe([(r * .6, h * .78), (r * .6, h * 1.15), (1e-4, h * 1.18)], q, 12, sharp=(1,))
    with k.at(a + .425, t2, .395): k.box(-.092, 0, -.055, .092, .040, .0, 'gl#17181b', r=.003, lm=0); k.box(-.082, .006, .0, .082, .034, .001, 'gl#3a4046', lm=0); [ballx(k, x, .019, .003, .008, .010, .004, 'gl#' + c, 8, 5) for x, c in ((-.062, 'e8508a'), (-.040, 'e8c8a0'), (-.018, 'f0f0ec'), (.010, '4a7ac0'), (.036, 'c8a24a'), (.062, 'd8d2c8'))]
    [k.box(a + x - .017, t2, .432, a + x + .017, t2 + h, .447, 'gl#' + c, r=.002, lm=0) for x, h, c in ((.118, .012, '1b1c1f'), (.160, .014, '26282c'), (.310, .018, 'c8344e'), (.300, .008, '7a1f34'))]
    # on its top: a keepsake plate on a stand, sheets of paper, a grey-blue box, something red at the end
    with k.at(1.170, UT, .20, rx=-13):
        with k.at(0, .128, 0, rx=90): k.lathe([(1e-4, 0), (.074, 0), (.080, .004), (.118, .014), (.122, .0155), (.121, .018), (.082, .0085), (.075, .0072)], 'gl#eef0ee', 36); dial(k, .1165, .0086, 'plate', 36, 'h3gloss')
        for s in (-1, 1): stem(k, [(s * .058, .0, -.045), (s * .054, .05, -.022), (s * .050, .10, -.018)], .0052, 'gl#17181a', 3, 6); stem(k, [(s * .058, .003, -.045), (s * .058, .003, .034), (s * .055, .030, .042)], .0052, 'gl#17181a', 3, 6)
    k.box(1.715, UT, .08, 1.965, UT + .010, .37, 'pa#aebfd6', r=.001, lm=0); k.box(1.735, UT + .010, .11, 1.950, UT + .016, .35, 'pa#e4e8ec', lm=0); k.box(1.590, UT + .001, .16, 1.695, UT + .082, .27, 'pl#8a94a2', r=.012, lm=0); k.box(1.623, UT + .060, .2702, 1.655, UT + .068, .2708, 'pl#3a4048', lm=0)
    with k.at(.80, UT, .27, ry=8): lump(k, .24, .20, .085, 'cl#a8302a', 14);
    with k.at(.715, UT, .30): k.box(-.05, 0, -.08, .05, .035, .08, 'pa#d8cfc0', r=.002, lm=0)
def framed(k, w, h, pic, kind='gilt', y=0, mount=0):
    """a picture under glass in one of the frames of the house: gilt with beads, dark gold, orange wood, black lacquer; its middle at y (0: hung by it)"""
    x0, y0, x1, y1 = -w / 2, y - h / 2, w / 2, y + h / 2; st = dict(gilt=('h3brass', [(0, 0), (0, .012), (.004, .017), (.012, .014), (.016, .010), (.022, .012), (.026, .006)]), dark=('h3gold', [(0, 0), (0, .016), (.005, .024), (.014, .021), (.022, .011), (.030, .013), (.034, .006)]), wood=('h3rim#f0c088', [(0, 0), (0, .014), (.004, .018), (.022, .018), (.028, .012), (.031, .006)]), black=('gl#15110f', [(0, 0), (0, .022), (.006, .030), (.022, .026), (.028, .015), (.040, .018), (.048, .006)]))[kind]; field(k, rect(x0, y0, x1, y1), st[1], st[0], cap='pa#eceae2'); i = st[1][-1][0]
    if kind in ('gilt', 'dark'):                                    # a string of beads along the inner edge
        r = .0046 if kind == 'gilt' else .0054; q = .0135 if kind == 'gilt' else .0215; z = .0125 if kind == 'gilt' else .013
        for a, b, c, d in ((x0 + q, y0 + q, x1 - q, y0 + q), (x0 + q, y1 - q, x1 - q, y1 - q), (x0 + q, y0 + q, x0 + q, y1 - q), (x1 - q, y0 + q, x1 - q, y1 - q)): n = int(max(abs(c - a), abs(d - b)) / (r * 2.9)); [k.ball(a + (c - a) * j / n, b + (d - b) * j / n, z, r, st[0], 5, 2) for j in range(n)]
    j = i + mount; k.picture((x0 + j, y0 + j, .0068), (x1 - j, y0 + j, .0068), (x1 - j, y1 - j, .0068), (x0 + j, y1 - j, .0068), pic, lm=60); k.quad((x0 + i, y0 + i, .0085), (x1 - i, y0 + i, .0085), (x1 - i, y1 - i, .0085), (x0 + i, y1 - i, .0085), 'glass', lm=0)
# ─────────────────────────────────────────────── the seats of dark red wood
def chips(k, x0, x1, y, z, w, u0=0.):
    """flakes gone from the polish along an edge that looks forward and up"""
    d = w / 2 * .707; u1 = u0 + (x1 - x0) / 1.2; k.quad((x0, y - d, z + d + .0007), (x1, y - d, z + d + .0007), (x1, y + d + .0007, z - d), (x0, y + d + .0007, z - d), 'h3chips', uv=[[u0, 0], [u1, 0], [u1, 1], [u0, 1]], lm=0)
def armchair(k, L=.76, backs=1, D_=.63):
    """one of the set: seat of boards at 29 cm, the front of two boards with a groove between, posts faced with two boards, arms on turned buns, in the back a lattice of straight and bowed bars (013, 015, 037, 039, 041, 044)"""
    m = 'h3set'; S = .29; pw = .100; H = .845
    for sx in (-1, 1):
        x = sx * (L / 2 - pw / 2); k.box(x - .047, 0, D_ - .095, x + .047, .30, D_ - .022, m, r=.004, grain='y', lm=30); k.box(x - .047, 0, .035, x + .047, .455, .095, m, r=.004, grain='y', lm=30)
        for q in (-1, 1): k.box(x + q * .0255 - .0235, .178, D_ - .030, x + q * .0255 + .0235, .505, D_, m, r=.004, grain='y', lm=40)
        k.box(x - .0035, .180, D_ - .028, x + .0035, .503, D_ - .006, 'mt#2a0d07', lm=0); k.box(x - .049, .455, .03, x + .049, .504, D_ - .028, m, r=.005, grain='z', lm=40); k.box(x - .030, .30, D_ - .075, x + .030, .457, D_ - .028, m, r=.003, grain='y', lm=0); k.box(x - .024, .180, .08, x + .024, S - .004, D_ - .09, m, r=.003, grain='z', lm=24)
        for j, z in enumerate((.205, .262, .319)): b = [(x + sx * (.004 + .020 * math.sin(math.pi * t)), S - .004 + t * (.458 - S + .004), z) for t in np.linspace(0, 1, 6)]; sweep(k, b, rr(.013, .032, .004, 2), m, (1, 0, 0), caps=False)
        [k.cyl((x + sx * .016, y, .19), (x + sx * .016, y, .335), .004, m, n=6) for y in (.345, .405)]
        for z, y in ((.125, .012), (D_ - .062, 0)):
            with k.at(x, .504 + y * .5, z): k.lathe([(.024, 0), (.036, .006), (.0425, .018), (.0425, .026), (.036, .037), (.024, .042)], m, 20)
        way = curve([(x, .592, .055), (x, .580, .20), (x, .566, .38), (x, .5625, D_ - .10), (x, .5635, D_ - .02), (x, .5635, D_ + .014)], 4); n = len(way); sc = np.ones((n, 2)); e = np.clip((way[:, 2] - (D_ - .026)) / .040, 0, 1); sc[:, 0] = np.sqrt(np.clip(1 - e ** 2 * .86, 0, 1)); sc[:, 1] = np.sqrt(np.clip(1 - e ** 2 * .45, 0, 1)); sweep(k, way, rr(.078, .034, .014, 3), m, (1, 0, 0), sc)
    x0, x1 = -L / 2 + pw - .006, L / 2 - pw + .006; n = max(4, int(round((x1 - x0) / .115))); w = (x1 - x0) / n
    for i in range(n): k.box(x0 + i * w + .0012, S - .024, .075, x0 + (i + 1) * w - .0012, S, D_ - .085, m, r=.0015, grain='z', lm=48)     # the seat's boards run back to front and end at a rail
    k.box(x0, S - .024, D_ - .086, x1, S, D_ - .012, m, r=.004, grain='x', lm=48); [k.box(x0, y0, D_ - .034, x1, y1, D_ - .006, m, r=.004, grain='x', lm=40) for y0, y1 in ((.180, .233), (.2365, S - .001))]; k.box(x0, .182, D_ - .032, x1, S - .004, D_ - .010, 'mt#2a0d07', lm=0); k.box(x0, .15, .10, x1, .20, .13, m, r=.003, grain='x', lm=0)
    with k.at(0, 0, .072, rx=-6.5):
        T = H - .003; k.box(-L / 2 + .03, S + .10, -.016, L / 2 - .03, S + .145, .014, m, r=.004, grain='x', lm=0); bw = (L - .06) / backs if backs > 1 else L - .23
        for i in range(backs):
            c = 0 if backs == 1 else -L / 2 + .03 + (i + .5) * bw; W = min(.53, bw - .05) / 2; y0, y1 = S + .135, T - .080; k.box(c - W, T - .084, -.017, c + W, T, .017, m, r=.006, grain='x', lm=40)
            for s in (-1, 1): ribbon(k, [(c + s * (W - .025), T - .080), (c + s * (W - .028), (y0 + T) / 2), (c + s * (W - .021), S + .10)], .050, -.015, .015, m)
            a, b, f = c - W + .048, c + W - .048, .011; h = np.linspace(0, 1, 7); X = lambda p, q, q1, q2, bend: [(p + (q - p) * t, q1 + (q2 - q1) * t + bend * math.sin(math.pi * t)) for t in h]
            [ribbon(k, X(p, q, u, v, bd), .042, -f, f - e, m) for p, q, u, v, bd, e in ((a, c, y1, y0, 0, 0), (b, c, y1, y0, 0, 0), (c + .004, a, y1, y0, .050, .0006), (c - .004, b, y1, y0, .050, .0012))]
    chips(k, x0 + .01, x1 - .01, S - .0045, D_ - .0045, .016)                                       # the polish worn off along the seat's front edge and the posts' tops (013, 037, 039)
    for sx in (-1, 1): chips(k, sx * (L / 2 - pw / 2) - .045, sx * (L / 2 - pw / 2) + .045, .5005, D_ + .0006, .013, .4 if sx > 0 else .1)
    k.solid((-L / 2, 0, 0), (L / 2, .8, D_))
def teatable(k, W=.98, D_=.50):
    """the low table of the set: legs with a stepped edge, a deep apron, under the glass a lattice; the glass lies on four buns (000, 003, 031, 038, 043, 045)"""
    m = 'h3set'; A = .44; hw, hd = W / 2, D_ / 2
    for sx in (-1, 1):
        for sz in (-1, 1): x, z = sx * (hw - .040), sz * (hd - .040); k.box(x - .037, 0, z - .037, x + .037, A - .078, z + .037, m, r=.004, grain='y', lm=30); k.box(x - sx * .037 - .010, 0, z - .024, x - sx * .037 + .010, A - .08, z + .024, m + '#ffc8a0', r=.003, grain='y', lm=0); k.box(x - .024, 0, z - sz * .037 - .010, x + .024, A - .08, z - sz * .037 + .010, m + '#ffc8a0', r=.003, grain='y', lm=0)
    for s in (-1, 1): k.box(-hw, A - .080, s * hd - (.024 if s > 0 else 0), hw, A, s * hd + (0 if s > 0 else .024), m, r=.004, grain='x', lm=48); k.box(s * hw - (.024 if s > 0 else 0), A - .080, -hd + .024, s * hw + (0 if s > 0 else .024), A, hd - .024, m, r=.004, grain='z', lm=48)
    k.box(-hw + .02, A - .016, -hd + .02, hw - .02, A - .006, hd - .02, m, lm=24); [k.cyl((sx * (hw - .035), A - .002, sz * (hd - .035)), (sx * (hw - .035), A + .006, sz * (hd - .035)), .02, m, n=12) for sx in (-1, 1) for sz in (-1, 1)]
    for sx in (-1, 1):
        for sz in (-1, 1):
            with k.at(sx * (hw - .035), A + .002, sz * (hd - .035)): k.lathe([(.022, 0), (.035, .008), (.040, .020), (.037, .032), (.024, .040)], m, 18)
    T = A + .042; [k.box(-hw - .008, T, s * hd - (.062 if s > 0 else .008), hw + .008, T + .030, s * hd + (.008 if s > 0 else .062), m, r=.006, grain='x', lm=48) for s in (-1, 1)]; [k.box(s * hw - (.062 if s > 0 else .008), T, -hd + .054, s * hw + (.008 if s > 0 else .062), T + .030, hd - .054, m, r=.006, grain='z', lm=48) for s in (-1, 1)]
    with k.at(0, T + .014, 0, rx=90):                                   # the lattice: bars crossing, as in the backs
        a, b = -hw + .056, hw - .056; y0, y1 = -hd + .056, hd - .056; c = [a + (b - a) * i / 2 for i in range(3)]; [ribbon(k, p, .030, -.010, .010 - e, m) for i in range(2) for p, e in (([(c[i], y0), (c[i + 1], y1)], 0), ([(c[i], y1), (c[i + 1], y0)], .0006))]
    k.box(-hw - .002, T + .031, -hd - .002, hw + .002, T + .037, hd + .002, 'h3plate', lm=0); [k.box(*q, 'gl#7fae9e', lm=0) for q in ((-hw - .002, T + .031, hd + .002, hw + .002, T + .037, hd + .0032), (-hw - .0032, T + .031, -hd, -hw - .002, T + .037, hd), (hw + .002, T + .031, -hd, hw + .0032, T + .037, hd))]
    return T + .037
def stool(k):
    """the small square stool of the set (013, 015)"""
    m = 'h3set'; [k.box(sx * .135 - .021, 0, sz * .135 - .021, sx * .135 + .021, .255, sz * .135 + .021, m, r=.003, grain='y', lm=24) for sx in (-1, 1) for sz in (-1, 1)]; [k.box(-.13, .205, s * .140 - .010, .13, .252, s * .140 + .010, m, r=.003, grain='x', lm=0) for s in (-1, 1)]; [k.box(s * .140 - .010, .205, -.13, s * .140 + .010, .252, .13, m, r=.003, grain='z', lm=0) for s in (-1, 1)]; k.box(-.13, .07, -.012, .13, .10, .012, m, r=.003, grain='x', lm=0); [k.box(s * .13 - .010, .07, -.13, s * .13 + .010, .10, .13, m, r=.003, grain='z', lm=0) for s in (-1, 1)]; k.box(-.172, .252, -.172, .172, .285, .172, m, r=.007, grain='x', lm=60); k.box(-.128, .2852, -.128, .128, .2856, .128, m + '#d8b0a0', lm=40); k.solid((-.17, 0, -.17), (.17, .3, .17))
def keyboard(k, L=.94):
    """a big electric keyboard, 61 keys, black: a deep front under the keys, behind them a sloping panel with a small screen, at both ends thick cheeks curving down to the front (017, 037, 039, 041, 044). Its keys lie .09 above its feet"""
    b = 'pl#1a1b1e'; g = 'gl#141518'; x0, x1 = -L / 2, L / 2; body = [(.150, .0), (.178, .012), (.190, .040), (.188, .068), (.055, .068), (.050, .090), (-.150, .128), (-.180, .124), (-.192, .100), (-.192, .012), (-.180, 0)]
    with k.at(rz=90): k.extrude([(y, z) for z, y in body], -x1, -x0, b, top=True, bottom=True, lm=0)
    p = lambda s, x: (x, .0908 + s * .0380, .050 - s * .200); k.quad(p(.02, x0 + .012), p(.02, x1 - .012), p(.98, x1 - .012), p(.98, x0 + .012), 'h3print', uv=uvof('keys'), lm=0)
    k.box(x0 + .02, .030, .1865, x1 - .02, .033, .1905, 'pl#2b2d31', lm=0); k.cyl((.02, .044, .186), (.02, .044, .1915), .006, 'pl#3a3d42', n=10)
    for s in (-1, 1): q = s * (L / 2 - .031); sweep(k, curve([(q, .040, .190), (q, .070, .176), (q, .092, .130), (q, .096, .060), (q, .116, -.050), (q, .131, -.150)], 2), rr(.062, .026, .011, 2), g, (1, 0, 0), [(.94, .7)] + [(1, 1)] * 10)
    a, c = x0 + .064, x1 - .064; n = 36; w = (c - a) / n
    for i in range(n): k.box(a + i * w + .0006, .068, .052, a + (i + 1) * w - .0006, .0905, .180, 'gl#efeee6', skip='xXyz', lm=0)
    [k.box(a + (i + .69) * w, .0905, .054, a + (i + 1.31) * w, .1015, .136, 'gl#101113', r=.0014, skip='yz', lm=0) for i in range(n - 1) if i % 7 in (0, 1, 3, 4, 5)]; k.box(a, .0895, .046, c, .0930, .0525, 'cl#6a1a1e', lm=0)
def kbstand(k, W=.86, H=.62):
    """its stand: two black boards on sledge feet, a rail and a panel between (011, 013, 044)"""
    b = 'pl#17181b'
    for s in (-1, 1): x = s * W / 2; k.box(x - .011, .035, -.055, x + .011, H, .075, b, r=.003, lm=24); sweep(k, [(x, .016, -.20), (x, .024, -.17), (x, .026, 0), (x, .024, .18), (x, .015, .225)], rr(.040, .030, .010, 2), 'gl#141518', (1, 0, 0), [(.8, .5), (1, 1), (1, 1), (1, 1), (.8, .5)]); k.box(x - .014, H - .012, -.15, x + .014, H, .15, b, r=.003, lm=0)
    k.box(-W / 2, H - .17, -.050, W / 2, H - .02, -.036, b, r=.002, lm=24); k.box(-W / 2, .10, -.02, W / 2, .135, .0, b, r=.003, lm=0); k.solid((-W / 2, 0, -.2), (W / 2, H, .2))
def tin(k):
    """a round red biscuit tin (044, 046)"""
    r, h = .125, .058; t = np.linspace(0, 2 * np.pi, 49); a, _, c, _ = uvof('tin'); k.net(np.array([[(r * math.cos(q), y, -r * math.sin(q)) for q in t] for y in (.002, h - .012)]), 'h3gloss', uv=np.array([[(a[0] + (c[0] - a[0]) * min(.9999, (q / np.pi) % 1.0) if i < 48 else a[0] + (c[0] - a[0]) * .9999, v) for i, q in enumerate(t)] for v in (a[1], c[1])]), lm=0); k.lathe([(r + .0022, h - .014), (r + .0028, h - .004), (r + .0010, h), (r - .006, h), (r - .008, h - .0025), (r - .010, h - .0025)], 'gl#a8141a', 40); dial(k, r - .009, h - .0023, 'tinlid', 40, 'h3gloss'); k.lathe([(r - .002, 0), (r + .001, .002)], 'gl#c8a24a', 40)
def hamper(k, w=.30, d=.42, h=.17, c='6fb6e0'):
    """a low blue basket with six-sided holes, toys in it (039, 046)"""
    a, b = w / 2, d / 2; q = lambda s, y: [(-a * s, y, b * s), (a * s, y, b * s), (a * s, y, -b * s), (-a * s, y, -b * s)]; lo, hi = q(.86, .012), q(1., h - .02)
    for i in range(4): j = (i + 1) % 4; W = np.linalg.norm(np.subtract(hi[j], hi[i])); u = W / .19; k.quad(lo[i], lo[j], hi[j], hi[i], 'h3bask#' + c, uv=[[0, 0], [u, 0], [u, (h - .032) / .14], [0, (h - .032) / .14]], lm=0, two=True)
    k.box(-a * .87, 0, -b * .87, a * .87, .014, b * .87, 'pl#' + c, r=.004, lm=0); p = [(x * 1.01, h - .012, z * 1.01) for x, _, z in hi]; [k.tube([p[i], p[(i + 1) % 4]], .0075, 'pl#' + c, n=8) for i in range(4)]; g = R(8)
    for _ in range(15):
        x, z = g.uniform(-a * .62, a * .62), g.uniform(-b * .68, b * .68); col = ('d8322c', 'e8c23a', '3a9a4a', '2f5ab0', 'e88aa0', 'f0f0ea', 'e8802a')[g.integers(7)]
        with k.at(x, .02 + g.uniform(0, .07), z, ry=g.uniform(0, 180), rx=g.uniform(-30, 30)): k.ball(0, .025, 0, g.uniform(.018, .030), 'gl#' + col, 10, 7) if g.random() < .5 else k.box(-.03, 0, -.018, .03, .032, .018, 'gl#' + col, r=.005, lm=0)
def monitor(k):
    """a cream tube monitor of 17 inches on its foot (031, 045)"""
    c = 'pl#d9d3bd'; c2 = 'pl#cfc8b0'; k.lathe([(.118, 0), (.124, .004), (.120, .014), (.085, .024), (.050, .030), (.046, .058)], c, 30)
    with k.at(0, .058, .040, rx=-8):
        W, H = .187, .345; f = [(-W + .012, 0), (W - .012, 0), (W, .016), (W + .002, H - .02), (W - .012, H), (-W + .012, H), (-W - .002, H - .02), (-W, .016)]; h = [(-.146, .070), (.146, .070), (.153, .085), (.156, .20), (.153, .306), (.146, .318), (-.146, .318), (-.153, .306), (-.156, .20), (-.153, .085)]; holed(k, f, h, .060, c, lambda p: p, 0); lining(k, h, .036, .060, 'pl#b8b19a'); k.sheet(lambda u, v: np.array([(u - .5) * .316, .064 + v * .260, .034 + .014 * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)]), 12, 9, 'h3screen#c8d0d4', uv='unit', lm=0); face(k, -.172, .010, .172, .058, .0606, 'crtfoot')
        with k.at(rx=0): P = np.array([[(x * s, y0 + (y1 - y0) * t, z) for x, t in (((W), 0), ((W), 1), ((-W), 1), ((-W), 0))] for z, s, y0, y1 in ((-.36, .56, .10, .25), (-.26, .74, .06, .29), (-.12, .97, .012, .333), (.0, 1.0, .0, H), (.060, 1.0, .0, H))]); d1 = np.roll(P, -1, 1) - P
        for i in range(4): j = (i + 1) % 4; k.net(np.stack([P[:, i], P[:, j]], 1), c if i != 1 else c2, lm=0)
        for s in (1, -1): p = [(s * W * .985, .08, -.13), (s * W * .80, .08, -.240), (s * W * .80, .25, -.240), (s * W * .985, .27, -.13)]; o = np.array([s * .0016, 0, 0]); p = [np.array(v) + o for v in p]; p = p if s > 0 else [p[1], p[0], p[3], p[2]]; k.quad(*p, 'h3dots#d3ccb4', uv=[[0, 0], [.11, 0], [.11, .18], [0, .18]], lm=0)
        k.box(-.145, H, -.10, .145, H + .012, .0, c2, r=.004, lm=0)
def carousel(k):
    """a toy roundabout under a clear drum: scalloped rims of yellow-green, a printed sky inside, a tent of green and orange (031, 045)"""
    y_ = 'gl#c9dc1e'; scal = lambda r, y, h, n=18: [ballx(k, r * math.cos(a), y, r * math.sin(a), .0105, h, .0105, y_, 6, 4) for a in np.linspace(0, 2 * np.pi, n + 1)[:-1]]; k.lathe([(.062, 0), (.066, .003), (.066, .008), (.064, .010)], y_, 28); k.lathe([(.0645, .009), (.0645, .040)], 'gl#eaa0b8', 28); [ballx(k, .0648 * math.cos(a), .018 + .012 * (i % 2), .0648 * math.sin(a), .0045, .0045, .0045, 'gl#' + ('d8324a', 'f8f0ea')[i % 2], 5, 3) for i, a in enumerate(np.linspace(0, 2 * np.pi, 25)[:-1])]; k.lathe([(.0645, .040), (.069, .044), (.069, .054), (.050, .058), (1e-4, .058)], y_, 28); scal(.068, .055, .010)
    k.lathe([(.055, .058), (.055, .148)], 'cup', 28); k.lathe([(.047, .058), (.047, .148)], 'gl#4a9ad8', 24); k.lathe([(.0474, .058), (.0474, .072)], 'gl#eef4f8', 24)
    for a, y, w in ((.3, .118, 1.), (1.5, .100, .8), (2.6, .124, 1.1), (3.9, .106, .9), (5.2, .120, 1.)): [ballx(k, .047 * math.cos(a + d), y + e, .047 * math.sin(a + d), .0065 * w, .0050 * w, .0065 * w, 'gl#f4f8fa', 6, 4) for d, e in ((-.16, 0), (0, .003), (.16, 0))]
    k.lathe([(.058, .146), (.070, .150), (.070, .160), (.060, .162)], y_, 28); scal(.069, .150, .009)
    for i in range(8):                                                                            # the tent: eight gores, green and orange in turn
        a0, a1 = i * math.pi / 4, (i + 1) * math.pi / 4; rows = [[(r * math.cos(a), y, -r * math.sin(a)) for a in np.linspace(a0, a1, 4)] for r, y in ((.064, .160), (.040, .170), (.018, .186), (.004, .203))]; k.net(np.array(rows), 'gl#' + ('6ac02a' if i % 2 else 'ee8a2a'), lm=0)
    k.ball(0, .205, 0, .006, y_, 8, 6)
def cap(k, c='1c2420', band='b8202a'):
    """an officer's peaked cap (002, 059)"""
    t = np.linspace(0, 2 * np.pi, 33); rows = [(.090, 0), (.092, .036), (.108, .062), (.128, .080), (.124, .092), (.070, .098), (1e-4, .100)]; P = np.array([[(r * math.cos(a) * (1.0), y + .012 * math.sin(-a) * min(1, y / .06) + (.016 * max(0, math.sin(-a)) if y > .07 else 0), -r * 1.06 * math.sin(a)) for a in t] for r, y in rows]); k.net(P, 'cl#' + c); k.lathe([(.0925, .004), (.0935, .034)], 'cl#' + band, 32); k.sheet(lambda u, v: np.array([(.091 + .052 * v) * np.sin((u - .5) * 2.1), .008 - .026 * v, (.096 + .048 * v) * np.cos((u - .5) * 2.1)]), 14, 3, 'gl#121315', two=True, lm=0); k.ball(0, .050, .104, .011, 'h3brass', 10, 6); k.tube([(.093 * math.sin(a), .012, .099 * math.cos(a)) for a in np.linspace(-1.1, 1.1, 13)], .0032, 'h3brass', n=5)
# ─────────────────────────────────────────────── the floor of that evening
def sheetof(k, x, z, ry, half, y, seed, w=.80, d=.57, crumple=1.):
    """a newspaper opened out: one of the two sheets drawn, its folds still in it, an edge lifting here and there"""
    g = R(seed); nu, nv = 18, 13; u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); h = .0016 + .0045 * np.exp(-((u - .5) / .035) ** 2) * g.uniform(.4, 1) + .0035 * np.exp(-((v - .5) / .05) ** 2) * g.uniform(.3, 1); P = np.stack([(u - .5) * w, h, (.5 - v) * d], 2); P[..., 1] += np.clip(film(P, seed, .020 * crumple, (9, 30), 7, 3.), 0, .014 * crumple)
    for cu, cv in ((0, 0), (1, 0), (0, 1), (1, 1)): q = g.uniform(0, 1) ** 2 * .030; P[..., 1] += q * np.clip(1 - np.hypot((u - cu) * w, (v - cv) * d) / .16, 0, 1) ** 2
    with k.at(x, y, z, ry=ry): k.net(P, 'h3news', uv=np.stack([.004 + u * .992, (v * .992 + .004 + (0 if half else 1)) / 2], 2), lm=110)
def rosette(k, r, h, mat, lobes=7, twist=.6, rows=4):
    """a shell of cream from a star nozzle"""
    n = lobes * 2; t = np.linspace(0, 2 * np.pi, n + 1); R_ = [(1., 0), (1.02, .30), (.62, .72), (.02, 1.)][:rows]; P = np.array([[(r * q * (1 + (.16 if i % 2 else -.12) * (q > .1)) * math.cos(a + twist * y), h * y, -r * q * (1 + (.16 if i % 2 else -.12) * (q > .1)) * math.sin(a + twist * y)) for i, a in enumerate(t)] for q, y in R_]); k.net(P, mat, lm=0)
def rose(k, r, mat, seed=1, heart=None):
    """a rose of cream: petals round a bud, each a bowed sheet"""
    g = R(seed); k.lathe([(r * .30, 0), (r * .34, r * .35), (r * .24, r * .62), (r * .10, r * .70), (1e-4, r * .66)], heart or mat, 9)
    for ring, (n, q, hh, tilt) in enumerate(((3, .42, .80, .10), (5, .72, .66, .34), (6, 1.0, .40, .60))):
        for i in range(n):
            a = i * 2 * np.pi / n + ring * .7 + g.uniform(-.1, .1); w = 1.25 * np.pi / n * 1.25; u, v = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(0, 1, 3)); rad = r * (q * (.50 + .50 * v) + tilt * .30 * v ** 2) * (1 - .06 * u ** 2); th = a + u * w * (.62 + .38 * v); y = r * hh * v * (1 - .22 * u ** 2) - r * .10 * tilt * v ** 3; k.net(np.stack([rad * np.cos(th), y, -rad * np.sin(th)], 2), mat, two=True, thick=r * .02, lm=0)
def curl(k, r, L, mat, seed=1):
    """a shaving of chocolate, rolled up"""
    g = R(seed); t = np.linspace(0, g.uniform(4.6, 7.0), 10); v = np.linspace(-1, 1, 3); P = np.array([[(L / 2 * q, r * (1 - .055 * a) * math.sin(a) + r, r * (1 - .055 * a) * math.cos(a) + .10 * r * q * q) for a in t] for q in v]); k.net(P, mat, two=True, lm=0)
def cherry(k, mat, stem_, seed=1): g = R(seed); k.ball(0, .0105, 0, .0110, mat, 14, 9, sy=.92); a = g.uniform(0, 6.28); stem(k, [(0, .019, 0), (.008 * math.cos(a), .034, .008 * math.sin(a)), (.026 * math.cos(a), .052, .026 * math.sin(a))], [.0011, .0010, .0018], stem_, 4, 5)
def cake(k):
    """the birthday cake as it was before it was cut: dark glaze, milk chocolate piped round it, seven roses of cream with lime-green leaves, shavings dark and white behind them, three cherries (019, 020, 022). In its open white box"""
    w = 'pa#eeede6'; k.box(-.155, 0, -.150, .155, .003, .150, w, lm=60); [k.box(*q, w, r=.0008, lm=0) for q in ((-.158, 0, .148, .158, .024, .151), (-.158, 0, -.151, .158, .024, -.148), (-.158, 0, -.148, -.155, .024, .148), (.155, 0, -.148, .158, .024, .148))]
    t = np.linspace(0, 2 * np.pi, 97)[:-1]; o = np.array([((.137 + .008 * abs(math.sin(a * 12))) * math.cos(a), (.137 + .008 * abs(math.sin(a * 12))) * math.sin(a)) for a in t]); k.extrude(o, .003, .0042, 'pa#f8f7f2', lm=0)
    for a in np.linspace(0, 6.283, 37)[:-1]:                    # (holes pressed in the paper lace)
        with k.at(.137 * math.cos(a), 0, .137 * math.sin(a)): k.disc(.0035, .0045, 'pa#bfbdb2', 6)
    R0, H = .116, .060; k.lathe([(R0, .004), (R0 + .001, .010), (R0, H - .010), (R0 - .003, H - .003), (R0 - .010, H)], 'gl#241009', 56); n = 56; a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = np.r_[[[0, H + .0012, 0]], np.c_[(R0 - .010) * np.cos(a), np.full(n, H), -(R0 - .010) * np.sin(a)]]; k.add(P, np.tile([0, 1, 0], (n + 1, 1)), np.c_[.5 + P[:, 0] / (2 * R0), .5 - P[:, 2] / (2 * R0)], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], 'h3cake', P[:, [0, 2]], 160)
    c = 'gl#8d5940'; g = R(3)
    for q in np.linspace(-12, 192, 23):                         # round the back of the top edge
        with k.at((R0 - .009) * math.cos(math.radians(q)), H - .003, -(R0 - .009) * math.sin(math.radians(q)), ry=q * 2): rosette(k, .0125, .0125, c)
    for i, q in enumerate(np.linspace(0, 360, 31)[:-1]):        # round its foot
        with k.at((R0 + .006) * math.cos(math.radians(q)), .004, -(R0 + .006) * math.sin(math.radians(q)), ry=q): rosette(k, .0130, .0150, c)
    for i, q in enumerate(np.linspace(202, 338, 6)):            # on the front ribbed drapes from the edge down to the foot, a shell between them
        P = curve([((R0 + e) * math.cos(math.radians(q + d)), y, -(R0 + e) * math.sin(math.radians(q + d))) for d, y, e in ((-9, H - .008, .001), (-7, .036, .005), (-1, .020, .008), (6, .022, .008), (10, .030, .003))], 2); sec = [(.0085 * (1 + .16 * math.cos(6 * u)) * math.cos(u), .0085 * (1 + .16 * math.cos(6 * u)) * math.sin(u)) for u in np.linspace(0, 2 * np.pi, 13)[:-1]]; sweep(k, P, sec, c, (0, 1, 0), [.45, .7] + [1] * (len(P) - 4) + [.6, .25])
        with k.at((R0 + .003) * math.cos(math.radians(q + 13)), .044, -(R0 + .003) * math.sin(math.radians(q + 13)), ry=q + 13), k.at(rz=-78): rosette(k, .0095, .0090, c)
    lime = 'gl#a6cf3a'
    for i, q in enumerate(np.linspace(0, 360, 21)[:-1]):        # leaves
        r = .058 + g.uniform(-.004, .008); L = g.uniform(.024, .034)
        with k.at(.004 + r * math.cos(math.radians(q)), H + .001, -.028 - r * .80 * math.sin(math.radians(q)), ry=q + g.uniform(-18, 18), rz=g.uniform(4, 20)): u, v = np.meshgrid(np.linspace(0, 1, 6), np.linspace(-1, 1, 3)); wd = .0105 * np.sin(np.pi * u ** .7) ** .8; k.net(np.stack([u * L, .004 * (1 - np.abs(v)) * -1 + .005 + .003 * np.sin(u * 14 + v * 2) * np.abs(v), -v * wd], 2), lime, two=True, thick=.0008, lm=0)
    for i, (x, z, y, r, m_, tilt, q) in enumerate(((-.001, -.034, .014, .0245, 'f0dede', 0, 0), (-.041, -.034, .006, .0215, 'f2e2e2', 20, 200), (.029, -.058, .008, .0190, 'eed6d8', 22, 60), (-.012, -.064, .008, .0200, 'e4e79a', 20, 110), (-.026, .000, .004, .0235, 'eceda8', 24, 230), (.018, .006, .004, .0235, 'f2dfe0', 24, 300), (.043, -.024, .005, .0215, 'e6e89c', 22, 350))):
        with k.at(x, H + y, z, ry=q), k.at(rz=-tilt): rose(k, r, 'h3cream#' + m_, 20 + i)
    for i, (q, ivory) in enumerate(((166, 0), (134, 1), (106, 0), (74, 1), (44, 0), (12, 1))):          # shavings
        X, Z = .083 * math.cos(math.radians(q)), -.004 - .083 * math.sin(math.radians(q))
        for j in range(7):
            with k.at(X + g.uniform(-.016, .016), H + .002 + (j // 4) * .008, Z + g.uniform(-.015, .015), ry=g.uniform(0, 360), rx=g.uniform(-40, 40), rz=g.uniform(-25, 25)): curl(k, g.uniform(.0050, .0085), g.uniform(.016, .026), 'h3cream#' + ('ece4bc' if ivory else '34170f'), 40 + i * 10 + j)
    for x, z, m_, s_ in ((-.058, -.052, 'gl#b00d14', 'mt#7a1a18'), (.063, -.012, 'gl#b00d14', 'mt#7a1a18'), (.008, -.086, 'gl#0f7a2f', 'mt#3a8a3a')):
        with k.at(x, H + .010, z): cherry(k, m_, s_, int(abs(x) * 1000))
    for x, z in ((-.090, .030), (.092, .024)):                   # two thin candles, not lit yet (022)
        with k.at(x, H - .002, z, rz=5 if x < 0 else -4): k.cyl((0, 0, 0), (0, .052, 0), .0027, 'gl#e88a9a', n=9); [k.cyl((.0029 * math.cos(a), y, .0029 * math.sin(a)), (.0029 * math.cos(a + .5), y + .004, .0029 * math.sin(a + .5)), .0007, 'gl#f6e6e6', n=4) for y, a in zip(np.arange(.002, .048, .004), np.arange(0, 12) * .5)]; k.cyl((0, .052, 0), (0, .058, 0), .0006, 'mt#2a2624', n=4)
def jellies(k, spots, seed=6):
    g = R(seed)
    for i, (x, z, n, s) in enumerate(spots):
        for j in range(n):
            up = g.random() < .22; X, Z = x + g.normal(0, s), z + g.normal(0, s * .8)
            with k.at(X, .001 if up else .0165, Z, ry=g.uniform(0, 360)), k.at(rx=0 if up else 90 + g.uniform(-10, 20)):
                k.lathe([(.0205, 0), (.0198, .0016), (.0175, .004), (.0160, .018), (.0138, .025), (.0080, .030), (1e-4, .031)], 'h3jelly#' + ('6d6590', '7a7098', '5d567e', '86799c')[g.integers(4)], 11)
                with k.at(rx=180): q = int(g.integers(3)); dial(k, .0212, .0004, 'lids', 12, 'h3gloss', (q / 3 + .01, 0, (q + 1) / 3 - .01, 1))
def paperplate(k, r=.115):
    """a white paper plate, its rim pressed in flutes"""
    n = 72; t = np.linspace(0, 2 * np.pi, n + 1); P = np.array([[(q * math.cos(a), y + (f * (1 if i % 2 else -1)), -q * math.sin(a)) for i, a in enumerate(t)] for q, y, f in ((r * .02, .002, 0), (r * .70, .002, 0), (r * .76, .004, .0004), (r * .94, .013, .0011), (r, .0145, .0014))]); k.net(P, 'pa#f1f1ed', two=True, thick=.0008, lm=0)
def melon(k, n=11, seed=5):
    """pieces of watermelon on their plate (023, 027)"""
    paperplate(k); g = R(seed)
    for i in range(n):
        a = i * 2.4; r = .062 * math.sqrt((i + .4) / n); y = .004 + (.026 if i > 6 else 0)
        with k.at(r * math.cos(a), y, r * math.sin(a), ry=g.uniform(0, 360), rx=g.uniform(-10, 10)):
            L, w, h = g.uniform(.040, .058), g.uniform(.030, .040), g.uniform(.026, .036); P = np.array([(-L / 2, 0, w / 2), (L / 2, 0, w / 2), (L / 2, 0, -w / 2), (-L / 2, 0, -w / 2), (-L / 2 + .006, h, 0), (L / 2 - .008, h * .9, 0)])
            for f, c in (((0, 1, 5, 4), 0), ((2, 3, 4, 5), 0), ((1, 2, 5), 1), ((3, 0, 4), 1)): q = P[list(f)]; nn = nrm(np.cross(q[1] - q[0], q[2] - q[0])); k.add(q, np.tile(nn, (len(q), 1)), q[:, :2], [[0, 1, 2]] + ([[0, 2, 3]] if len(q) > 3 else []), 'gl#' + ('cf2a26' if c == 0 else 'dc4038'), lm=0)
            for _ in range(5): s = 1 if g.random() < .5 else -1; u, v = g.uniform(-.7, .7), g.uniform(.2, .7); ballx(k, u * L / 2, h * v, s * w / 2 * (1 - v) + s * .0006, .0022, .0034, .0012, 'gl#17100d', 6, 4)
def persimmon(k, r=.034, seed=1):
    """a green persimmon, round and shining, a small dry cap on it (027, 029, 030)"""
    g = R(seed); c = ('7f9a2a', '8fa832', '9cae38', '748f28')[g.integers(4)]; t = np.linspace(-90, 90, 11); k.lathe([(max(1e-4, r * math.cos(math.radians(a)) ** .92), r * .90 * math.sin(math.radians(a)) - (.05 * r if a == 90 else 0)) for a in t], 'gl#' + c, 18)
    for i in range(4): a = i * math.pi / 2 + .3; u, v = np.meshgrid(np.linspace(0, 1, 3), np.linspace(-1, 1, 3)); L = r * .40; w = .22 * r * np.sin(np.pi * (.30 + .62 * u)); k.net(np.stack([u * L * math.cos(a) - v * w * math.sin(a), r * (.885 + .05 * u ** 2 + .04 * np.abs(v)), u * L * math.sin(a) + v * w * math.cos(a)], 2)[::-1], 'mt#8a7a4a', two=True, lm=0)
    k.cyl((0, r * .86, 0), (0, r * 1.02, 0), .0022, 'mt#5a4a28', n=5, caps=False)
def slices(k):
    """peeled fruit in slices on a printed plate (046, 047)"""
    k.lathe([(.055, 0), (.060, .003), (.105, .014), (.108, .016), (.106, .017), (.062, .0055)], 'gl#eeefec', 34); dial(k, .062, .0056, 'dish', 34, 'h3gloss'); g = R(12)
    for i in range(12):
        a = i * 2.4; r = .046 * math.sqrt(i / 12)
        with k.at(r * math.cos(a) + .012, .008 + (.012 if i > 6 else 0), r * math.sin(a), ry=g.uniform(0, 360), rx=g.uniform(-24, 24)): ballx(k, 0, .006, 0, .024, .0075, .011, 'gl#e09a1e', 9, 6)
def fishlet(k, c, seed=1):
    """a fat little plastic fish out of the game"""
    ballx(k, 0, 0, 0, .026, .017, .014, 'gl#' + c, 10, 6); u, v = np.meshgrid(np.linspace(0, 1, 4), np.linspace(-1, 1, 5)); k.net(np.stack([.021 + u * .020, v * (.004 + .015 * u), 0 * u], 2), 'gl#' + c, two=True, thick=.003, lm=0); [k.ball(-.014, .006, s * .0105, .0046, 'gl#f4f2ec', 8, 5) for s in (-1, 1)]; [k.ball(-.0165, .0062, s * .0125, .0024, 'gl#141416', 6, 4) for s in (-1, 1)]; ballx(k, -.002, .017, 0, .010, .006, .003, 'gl#' + c, 8, 5); k.tube([(-.0255 + .001 * math.cos(a), .0 + .0045 * math.sin(a), .0045 * math.cos(a)) for a in np.linspace(0, 6.28, 9)[:-1]], .0014, 'gl#' + c, n=5, closed=True)
def toybox(k):
    """a fishing game in its box, the fishes seen through a round window in the lid (021, 025, 026)"""
    W, D_, H = .19, .15, .118; a, b, c, d = PR['at']['toytop']; uv = lambda p: np.c_[a + (c - a) * (p[:, 0] + W) / (2 * W), b + (d - b) * (p[:, 1] + D_) / (2 * D_)]
    face(k, -W, 0, W, H, D_, 'toylong', lm=60)
    with k.at(ry=180): face(k, -W, 0, W, H, D_, 'toylong', lm=60)
    for s, ry in ((1, 90), (-1, -90)):
        with k.at(ry=ry): face(k, -D_, 0, D_, H, W, 'toyshort', lm=60)
    h = [(-.015 + .112 * math.cos(t) * (1 + .06 * math.cos(2 * t)), .012 + .082 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]]
    with k.at(0, H, 0, rx=-90): holed(k, rect(-W, -D_, W, D_), h, 0, 'h3print', uv, 80); lining(k, h, -.055, 0, 'pa#c8d4e6'); k.quad((-.14, -.10, -.054), (.11, -.10, -.054), (.11, .11, -.054), (-.14, .11, -.054), 'pl#24408a', lm=40); q = [(x, y, .0015) for x, y in h]; k.add(np.array(q), np.tile([0, 0, 1], (len(q), 1)), np.array(q)[:, :2], [[0, i, i + 1] for i in range(1, len(q) - 1)], 'glass', lm=0)
    g = R(4)
    for i, (x, z, c_) in enumerate(((-.080, -.030, '2f9a3a'), (-.030, -.050, 'd8322c'), (.030, -.046, 'e8b820'), (.072, -.010, '2f9a3a'), (-.055, .018, 'd8322c'), (.000, .000, 'e88ab0'), (.046, .034, 'e8b820'), (-.010, .046, '2f9a3a'), (-.092, .012, 'e8802a'))):
        with k.at(x, H - .034 + .006 * (i % 3), z - .01, ry=g.uniform(0, 360), rx=g.uniform(-50, 50)): fishlet(k, c_, i)
    k.solid((-W, 0, -D_), (W, H, D_))
def balloon(k, r, c, mat='h3rubber'):
    """a balloon lying on the floor, its knot to one side"""
    q = np.linspace(.10, math.pi - 1e-3, 18); prof_ = [(1e-4, -r * 1.24), (.010, -r * 1.235), (.004, -r * 1.19), (.006, -r * 1.17)] + [(r * math.sin(a) * (1 - .10 * max(0, math.cos(a)) ** 1.5), -r * math.cos(a) * (1.14 if a < 1.57 else 1.0)) for a in q]; k.lathe(prof_, f'{mat}#{c}', 34)
def deer(k):
    """a bouncing deer of yellow rubber, blown up: a barrel on four stubby legs, horns, round eyes, red spots (044, 046, 047, 048)"""
    q = 'h3rubber#e6b61a'; y0 = .235; a, b, c = .158, .163, .232
    v = np.linspace(0, np.pi, 27); u = np.linspace(0, 2 * np.pi, 41); V, U_ = np.meshgrid(v, u, indexing='ij'); s = np.sin(V) ** .80; P = np.stack([a * np.cos(U_) * s * (1 - .10 * np.cos(V)), y0 + b * np.sin(U_) * s * (1 - .05 * np.cos(V)) + .014 * np.cos(V) ** 2, c * np.cos(V)], 2); k.net(P[::-1], q)
    for sx in (-1, 1):
        for sz, lean in ((-.150, -.012), (.140, .016)): stem(k, [(sx * .092, 0, sz + lean), (sx * .092, .012, sz + lean), (sx * .088, .05, sz + lean * .6), (sx * .078, .10, sz), (sx * .060, .17, sz * .92)], [.030, .043, .041, .045, .062], q, 3, 15); k.box(sx * .092 - .002, .0, sz + lean + .026, sx * .092 + .002, .020, sz + lean + .046, 'mt#9a7410', lm=0) if sz > 0 else None
    stem(k, [(0, .27, .135), (0, .36, .200), (0, .435, .232), (0, .50, .250), (0, .505, .300), (0, .485, .350), (0, .468, .386), (0, .462, .402)], [.100, .080, .068, .078, .068, .050, .038, .014], q, 4, 22); [k.ball(s_ * .012, .476, .402, .0032, 'mt#8a6a12', 6, 4) for s_ in (-1, 1)]; k.tube([(.030 * math.sin(t), .452 - .006 * math.cos(t * 1.4), .372 + .026 * math.cos(t)) for t in np.linspace(-1.25, 1.25, 11)], .0016, 'mt#a07c14', n=5)
    for s_ in (-1, 1):
        stem(k, [(s_ * .030, .555, .235), (s_ * .044, .600, .222), (s_ * .056, .645, .222), (s_ * .052, .690, .232), (s_ * .044, .712, .238)], [.022, .018, .016, .013, .006], q, 3, 10); stem(k, [(s_ * .054, .635, .222), (s_ * .074, .662, .232), (s_ * .090, .690, .242)], [.014, .012, .006], q, 3, 9); stem(k, [(s_ * .062, .545, .232), (s_ * .094, .553, .216), (s_ * .124, .545, .206), (s_ * .134, .538, .204)], [.014, .023, .017, .005], q, 3, 10)
        with k.at(s_ * .0585, .520, .305, ry=s_ * 58): ballx(k, 0, 0, 0, .0205, .0225, .010, 'gl#f2f1ec', 14, 9); ballx(k, 0, .001, .0052, .0135, .0160, .0075, 'gl#101114', 12, 8); k.ball(-.0045 * s_, .0075, .0115, .0032, 'gl#f6f6f4', 7, 5)
    stem(k, [(0, .285, -.215), (0, .325, -.245), (0, .345, -.252)], [.030, .020, .006], q, 4, 12)
    for sx in (-1, 1):
        for zz, dy in ((-.13, .030), (-.055, -.050), (.040, -.050), (.095, .045), (.010, .055)): e = max(0, 1 - (zz / c) ** 2) ** .40 * (1 - .10 * zz / c); X = a * e * max(0, 1 - (dy / b / e) ** 2) ** .5; n_ = nrm(np.array([sx * X / a ** 2, dy / b ** 2, zz / c ** 2 * .6])); t1_ = nrm(np.cross([0, 1, 0], n_)); t2_ = np.cross(n_, t1_); C = np.array([sx * X, y0 + dy + .014 * (zz / c) ** 2, zz]) + n_ * .0016; o = [C + .0145 * (math.cos(w) * t1_ + math.sin(w) * t2_) - n_ * .0011 for w in np.linspace(0, 2 * np.pi, 17)[:-1]]; k.add(np.array([C] + o), np.tile(n_, (17, 1)), np.zeros((17, 2)), [[0, 1 + i, 1 + (i + 1) % 16] for i in range(16)], 'gl#c8261e', lm=0)
    k.solid((-.16, 0, -.25), (.16, .6, .38))
def tissuebox(k): k.box(-.115, 0, -.055, .115, .075, .055, 'pa#b56a2e', r=.001, lm=30); k.box(-.060, .0752, -.008, .060, .0756, .008, 'mt#3a1c0c', lm=0); g = R(2); [ballx(k, x, .038, .0553, .010, .008, .0008, 'pa#d89a5a', 8, 4) for x in np.linspace(-.095, .095, 8)]
