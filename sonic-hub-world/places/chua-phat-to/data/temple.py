"""The temple's front as his pictures of 1/2/2022 show it: two roofs of red tiles with cream rims that sweep up at their corners, the doors in a recess, the lit windows, the board with its name.
x east, y up from the court, z south; metres. What each number rests on: EVIDENCE.md"""
import numpy as np, math
ZC, XF, XR, XU = -8.05, -15.98, -17.63, -16.79                          # its middle · the front wall, the doors' recess, the wall of the upper storey
HW, HS, HU = 6.2, 2.45, 4.95                                             # half as wide: the front wall, the recess, the upper wall
FLOOR, SOF = .62, 3.93                                                   # the floor inside over the court · the soffit under the lower roof
def faced(g, P, mat, up=None, off=None, **k):
    """a net laid so that it is seen from the side it should be: along `up`, or from away from the point `off`"""
    P = np.asarray(P, float); n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); d = np.asarray(up, float) if up is not None else P - np.asarray(off, float); g.net(P if (n * d).sum() > 0 else P[::-1], mat, **k)
def sweep(t, flat=.55, k=2.4):
    """how far up a corner's sweep is, 0…1, by how near the corner (t 0 at the middle, 1 at the tip)"""
    s = np.clip((np.abs(t) - flat) / (1 - flat), 0, 1); return s ** k
def rim4(X0, X1, Z0, Z1, reach=3.7, out=.42, k=2.4):
    """the line of a roof's rim all the way round (X0 its east side, X1 its west one), closed: points (x, z, how far up its sweep) — the four corners rise, and stand out a little in plan"""
    o = []
    for p, q in (((X0, Z0), (X0, Z1)), ((X0, Z1), (X1, Z1)), ((X1, Z1), (X1, Z0)), ((X1, Z0), (X0, Z0))):
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); n = int(L / .27); d = np.linspace(0, L, n + 1)[:-1]; r_ = min(reach, L * .46); s0, s1 = np.clip(1 - d / r_, 0, 1) ** k, np.clip(1 - (L - d) / r_, 0, 1) ** k; s = np.maximum(s0, s1); u = (q - p) / L; nn = np.array([-u[1], u[0]]); c = np.array([(X0 + X1) / 2, (Z0 + Z1) / 2]); nn = nn if nn @ ((p + q) / 2 - c) > 0 else -nn
        P = p + u * d[:, None] + nn * (out * s)[:, None] + u * (out * (s1 - s0))[:, None]; o.append(np.c_[P, s])
    o = np.concatenate(o); return np.vstack([o, o[:1]])
def roof4(g, R, y0, up, face, wallr, ys, inner, yi, lm=(26, 14, 18, 18), front=True, slopes='tileflat'):
    """a roof on its rim: the cream board, the raised band at each corner, the underside back to the walls (wallr: x0, x1, z0, z1 at height ys), the slopes up to a smaller rectangle (inner, at height yi). front: its east slope is laid elsewhere, tile by tile"""
    X0, X1, Z0, Z1 = R; E = rim4(*R); n = len(E); T = np.roll(E[:-1, :2], -1, 0) - np.roll(E[:-1, :2], 1, 0); T = np.vstack([T, T[:1]]); T /= np.linalg.norm(T, axis=1)[:, None]; I = np.stack([-T[:, 1], T[:, 0]], 1); c = np.array([(X0 + X1) / 2, (Z0 + Z1) / 2]); I *= np.sign(((c - E[:, :2]) * I).sum(1))[:, None]; y = y0 + up * E[:, 2]
    at = lambda k, dy: np.stack([E[:, 0] + I[:, 0] * k, y + dy, E[:, 1] + I[:, 1] * k], 1); mid = np.array([c[0], y0, c[1]]); cut = [0, *[i for i in range(1, n - 1) if E[i, 2] > .985 and E[i, 2] >= E[i - 1, 2] and E[i, 2] >= E[i + 1, 2]], n - 1]
    for i0, i1 in zip(cut[:-1], cut[1:]):                                   # side by side, so that the corners stay sharp
        q = slice(i0, i1 + 1)
        def side(k, dy):                                                    # (seen square to this side, not to the corner's own slant)
            P = at(k, dy)[q].copy(); return P
        faced(g, np.stack([side(.05, 0), side(0, .03), side(0, face - .03), side(.03, face)]), 'cream', off=mid, lm=lm[0]); faced(g, np.stack([side(.03, face), side(.12, face + .035), side(.22, face + .03)]), 'cream', up=[0, 1, 0], lm=lm[1])
        kk = E[q, 2]; hi = face + .05 + .34 * kk ** .8; rm = lambda w, h: np.stack([E[q, 0] + I[q, 0] * w, y[q] + h, E[q, 1] + I[q, 1] * w], 1); j = np.flatnonzero(kk > .02); br = np.flatnonzero(np.diff(j) > 1)
        for s in ([slice(j[0], j[br[0]] + 1), slice(j[br[0] + 1], j[-1] + 1)] if len(br) else [slice(j[0], j[-1] + 1)] if len(j) else []):
            if s.stop - s.start < 2: continue
            faced(g, np.stack([rm(.02, face)[s], rm(.0, hi)[s]]), 'cream', off=mid, lm=lm[2]); faced(g, np.stack([rm(.0, hi)[s], rm(.16, hi + .02)[s]]), 'cream', up=[0, 1, 0], lm=lm[2]); faced(g, np.stack([rm(.16, hi + .02)[s], rm(.20, face)[s]]), 'cream', up=mid - np.stack([rm(.16, hi)[s]] * 2), lm=lm[2])
        w0, w1, w2, w3 = wallr; ins = np.stack([E[q, 0] + I[q, 0] * .06, y[q] + .02, E[q, 1] + I[q, 1] * .06], 1); wl = np.stack([np.clip(E[q, 0], w1, w0), np.full(len(kk), ys), np.clip(E[q, 1], w2, w3)], 1); m = ins * .45 + wl * .55; m[:, 1] = ys + (y[q] - ys - .02) * .18; faced(g, np.stack([wl, m, ins]), 'soffit', up=[0, -1, 0], lm=lm[3])
        ax = E[(i0 + i1) // 2, 0]; east = abs(ax - X0) < .3
        if not (front and east): i_0, i_1, i_2, i_3 = inner; o_ = np.stack([E[q, 0] + I[q, 0] * .10, np.full(len(kk), y0 + face + .05), E[q, 1] + I[q, 1] * .10], 1); n_ = np.stack([np.clip(E[q, 0], i_1, i_0), np.full(len(kk), yi), np.clip(E[q, 1], i_2, i_3)], 1); faced(g, np.stack([o_, o_ * .5 + n_ * .5 - [0, .10, 0], n_]), slopes, up=[0, 1, 0], lm=6)
    for cx, cz, ix, iz in ((X0, Z0, inner[0], inner[2]), (X0, Z1, inner[0], inner[3]), (X1, Z0, inner[1], inner[2]), (X1, Z1, inner[1], inner[3])): u = np.linspace(0, 1, 16)[:, None]; P = np.array([[cx, 0, cz]]) + u * (np.array([[ix, 0, iz]]) - [[cx, 0, cz]]); P[:, 1] = y0 + face + .09 + .60 * (1 - u[:, 0]) ** 2.2 + u[:, 0] * (yi - y0 - face); g.tube(P, .12, 'cream', n=7, lm=10)
    return E
def tiles(g, xe, xw, z0, z1, ye, yw, pitch=.255, course=.33, cut=None, mat='tile'):
    """rows of round tiles from the rim (xe, ye) up to the wall (xw, yw), each course lying over the next; cut(z): how far in from the rim the slope begins there"""
    n = int(round(abs(z1 - z0) / pitch)); L = math.hypot(xw - xe, yw - ye); m = int(math.ceil(L / course)); ux, uy = (xw - xe) / L, (yw - ye) / L; nx, ny = -uy * np.sign(ux) * -1, abs(ux); seg = 6
    zs = np.linspace(z0, z1, n * seg + 1); w = np.abs(np.sin(np.pi * np.arange(n * seg + 1) / seg)) ** .8 * .068
    for r in range(m):
        a, b = r * course, min(L, (r + 1) * course + .02); rows = []
        for q, lift in ((a, -.012), (a, .024), (b, .004)): rows.append(np.stack([np.full(len(zs), xe + ux * q) + (-uy * np.sign(ux)) * 0 , ye + uy * q + lift + w, zs], 1))
        P = np.stack(rows); keep = np.ones(len(zs), bool)
        if cut is not None: c = cut(zs); keep = c <= a + course * .6
        if not keep.any(): continue
        k = np.flatnonzero(keep); s = slice(k.min(), k.max() + 1); faced(g, P[:, s], mat, up=[0, 1, 0], lm=0)
def window(g, x, z0, z1, y0, y1, glow='litwin', frame='whitef', deep=.09, bar=None):
    """a window in a wall that faces east: its frame, what shines through it"""
    f = .055; a, b = min(z0, z1), max(z0, z1)
    for q in ((a, y0, b, y0 + f), (a, y1 - f, b, y1), (a, y0 + f, a + f, y1 - f), (b - f, y0 + f, b, y1 - f)): g.box(x - deep, q[1], q[0], x + .015, q[3], q[2], frame, skip='x')
    g.quad([x - deep, y0 + f, b - f], [x - deep, y0 + f, a + f], [x - deep, y1 - f, a + f], [x - deep, y1 - f, b - f], glow, uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
    if bar: g.box(x - deep, y0 + f, (a + b) / 2 - .02, x - .02, y1 - f, (a + b) / 2 + .02, frame, skip='x')
def wall(g, x, z0, z1, y0, y1, mat, holes=(), lm=None):
    """a wall that faces east, from z0 (north) to z1; holes in its own metres (z0, y0, z1, y1)"""
    a, b = min(z0, z1), max(z0, z1); H = [(b - q[2], q[1] - y0, b - q[0], q[3] - y0) for q in holes]; g.panel([x, y0, b], [0, 0, -1], [0, 1, 0], b - a, y1 - y0, mat, H, lm=lm)
    for q in holes:                                                         # the holes' sides
        d = .12; Q = [([x, q[1], q[0]], [x - d, q[1], q[0]], [x - d, q[3], q[0]], [x, q[3], q[0]]), ([x - d, q[1], q[2]], [x, q[1], q[2]], [x, q[3], q[2]], [x - d, q[3], q[2]]), ([x, q[3], q[0]], [x - d, q[3], q[0]], [x - d, q[3], q[2]], [x, q[3], q[2]]), ([x - d, q[1], q[0]], [x, q[1], q[0]], [x, q[1], q[2]], [x - d, q[1], q[2]])]; [g.quad(*c[::-1], mat, lm=20) for c in Q]
def lantern(g, x, y, z, r=.205, mat='silk', cord=.32, seed=0):
    """a round red lantern on its cord: ribs, gold rims, a fringe and a tassel"""
    n, m = 24, 9; t = np.linspace(-1, 1, m); prof = [(r * (.34 + .66 * math.cos(a * 1.18) ** .9), y + r * .78 * math.sin(a * 1.18) / math.sin(1.18)) for a in t]; th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    P = np.array([[[x + R * (1 + .035 * math.cos(12 * a)) * math.cos(a), Y, z - R * (1 + .035 * math.cos(12 * a)) * math.sin(a)] for a in th] for R, Y in prof]); N = P - np.array([x, y, z]); N /= np.linalg.norm(N, axis=2)[..., None]; g.ring(P, N, mat, lm=0)
    top, bot = prof[-1][1], prof[0][1]; R = prof[0][0]
    for a, b in ((top - .004, top + .035), (bot - .035, bot + .004)): g.cyl([x, a, z], [x, b, z], R * .98, 'gold', n=16)
    k = 26
    for i in range(k):                                                     # the fringe: threads in tufts
        a = 2 * math.pi * i / k; q = R * .92; d = .012; px, pz = x + q * math.cos(a), z - q * math.sin(a); tx, tz = -math.sin(a) * d, -math.cos(a) * d; b = bot - .035; h = .15 + .012 * math.sin(i * 2.4 + seed)
        g.quad([px - tx, b - h, pz - tz], [px + tx, b - h, pz + tz], [px + tx, b, pz + tz], [px - tx, b, pz - tz], 'fringe', two=True, lm=0)
    g.cyl([x, bot - .26, z], [x, bot - .16, z], .012, 'gold', n=6); g.cyl([x, bot - .36, z], [x, bot - .26, z], .020, 'fringe', r1=.008, n=7); 
    for s in (-1, 1): g.cyl([x, top + .03, z + s * .05], [x, top + cord, z + s * .012], .0025, 'gold', n=4, caps=False)
def build(g):
    lo = ZC - HW, ZC + HW; r0, r1 = ZC - HS, ZC + HS
    # ── the lower storey: the front wall on both sides of the doors' recess ──
    win = dict(n=(-13.55, 1.05, -11.95, 2.55), s=(-4.15, 1.05, -2.55, 2.55))
    wall(g, XF, lo[0], r0, 0, SOF, 'stucco', [win['n']], lm=30); wall(g, XF, r1, lo[1], 0, SOF, 'stucco', [win['s']], lm=30)
    for q in win.values(): window(g, XF - .03, q[0], q[2], q[1], q[3], 'blind', deep=.08)
    g.quad([XR, 0, r0], [XF, 0, r0], [XF, 4.45, r0], [XR, 4.45, r0], 'stucco', lm=26); g.quad([XF, 0, r1], [XR, 0, r1], [XR, 4.45, r1], [XF, 4.45, r1], 'stucco', lm=26)
    g.quad([XF, 0, lo[1]], [XF - 9, 0, lo[1]][::1], [XF - 9, SOF, lo[1]], [XF, SOF, lo[1]], 'stucco', lm=14) if False else None
    SW = [(-19.0, 1.05, -17.0, 2.55), (-22.9, 1.05, -21.2, 2.55)]                # the windows of its two sides, with blinds (9032: the south side)
    for z, s in ((lo[0], -1), (lo[1], 1)):
        A, L = (XF, -1) if s < 0 else (-23.7, 1); W_ = XF + 23.7; H_ = [((q[0] if L > 0 else -q[2]) - (A if L > 0 else -A), q[1], (q[2] if L > 0 else -q[0]) - (A if L > 0 else -A), q[3]) for q in SW]; g.panel([A, 0, z], [L, 0, 0], [0, 1, 0], W_, SOF, 'stucco', H_, lm=18)
        for x0, y0, x1, y1 in SW:
            k = z - s * .07; p, q = (x0, x1) if s > 0 else (x1, x0); g.quad([p, y0, k], [q, y0, k], [q, y1, k], [p, y1, k], 'blind', lm=16); [g.box(min(x0, x1), y0 + .062 * i, min(k, k + s * .012), max(x0, x1), y0 + .062 * i + .004, max(k, k + s * .012), 'whitef', lm=0) for i in range(1, 24)]
            for a0, b0, a1, b1 in ((x0 - .05, y0 - .05, x1 + .05, y0), (x0 - .05, y1, x1 + .05, y1 + .05), (x0 - .05, y0, x0, y1), (x1, y0, x1 + .05, y1), ((x0 + x1) / 2 - .025, y0, (x0 + x1) / 2 + .025, y1)): g.box(a0, b0, min(z - s * .08, z + s * .015), a1, b1, max(z - s * .08, z + s * .015), 'whitef', lm=0)
    # the red band that steps along the wall (a line of tiles let into the plaster)
    for s, e in ((1, lo[0]), (-1, lo[1])):
        z = lambda k: ZC - s * k
        for a, b, y0, y1 in ((4.6, 4.63, 2.90, SOF), (3.15, 5.28, 2.88, 2.91), (5.28, 5.31, 2.62, 2.91), (5.31, 5.44, 2.62, 2.65), (5.44, 5.47, 2.50, 2.65), (5.47, 6.18, 2.50, 2.53), (3.15, 3.18, 2.62, 2.91), (2.75, 3.15, 2.62, 2.65)): g.box(XF - .005, y0, min(z(a), z(b)), XF + .012, y1, max(z(a), z(b)), 'redline', skip='x', lm=0)
    g.quad([XF + .012, 3.12, -4.62], [XF + .012, 3.12, -5.08], [XF + .012, 3.29, -5.08], [XF + .012, 3.29, -4.62], 'number', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    # ── the recess: three doorways, windows over them ──
    D = [(ZC - .93, ZC + .93), (ZC - 2.33, ZC - 1.42), (ZC + 1.42, ZC + 2.33)]; H = [(a, FLOOR, b, 3.25) for a, b in D]; T = [(ZC - .91, 3.37, ZC + .91, 3.90), (-10.36, 3.37, -9.52, 4.22), (-6.58, 3.37, -5.74, 4.22)]
    # (the soffit is lower than the side windows' heads in the pictures: the ceiling of the recess stands higher)
    TOP = 4.45; wall(g, XR, r0, r1, 0, TOP, 'stucco', H + T, lm=34)
    window(g, XR, *T[0][::2], T[0][1], T[0][3], 'litwin'); [window(g, XR, q[0], q[2], q[1], q[3], 'litwin') for q in T[1:]]
    for a, b in D:                                                         # door frames, their leaves standing open against the wall
        for q in ((a - .06, FLOOR, a, 3.31), (b, FLOOR, b + .06, 3.31), (a, 3.25, b, 3.31)): g.box(XR - .12, q[1], q[0], XR + .03, q[3], q[2], 'door', lm=24)
    def leaf(z0, z1, x=XR + .05):
        a, b = min(z0, z1), max(z0, z1); g.box(x, FLOOR + .01, a, x + .045, 3.23, b, 'door', lm=30); w = (b - a); m = .10
        for y0, y1 in ((FLOOR + .16, FLOOR + .95), (FLOOR + 1.08, FLOOR + 1.78), (FLOOR + 1.90, 3.12)):
            for c0, c1 in ((a + m, (a + b) / 2 - m / 3), ((a + b) / 2 + m / 3, b - m)):
                g.box(x + .045, y0, c0, x + .056, y1, c1, 'door', skip='x', lm=20); g.box(x + .056, y0 + .05, c0 + .04, x + .066, y1 - .05, c1 - .04, 'door', skip='x', lm=20)
    leaf(ZC - .95, ZC - 1.40); leaf(ZC + .95, ZC + 1.40)
    g.quad([XF, TOP, r1], [XR, TOP, r1], [XR, TOP, r0], [XF, TOP, r0], 'soffit', lm=20); g.quad([XF, SOF, r1], [XF, SOF, r0], [XF, TOP, r0], [XF, TOP, r1][::1], 'soffit', lm=12)
    # the threshold: the raised floor, two steps before it
    g.box(XR - .2, 0, r0, XF + .05, FLOOR, r1, 'slab', skip='yx', lm=24); 
    for k, (dx, y) in enumerate(((.45, .41), (.8, .21))): g.box(XF + .05, 0, r0 + .2, XF + dx, y, r1 - .2, 'slab', skip='yx', lm=20)
    # ── the soffit and the lower roof ──
    XE, Z0, Z1 = -14.45, ZC - 7.55, ZC + 7.55; XW = -23.7                       # (the front house reaches back to here; its west rim over the hall behind)
    roof4(g, (XE, -25.15, Z0, Z1), SOF + .02, .62, .42, (XF, XW, *lo), SOF, (XU, XW + 1.5, ZC - HU, ZC + HU), 5.32); tiles(g, XE - .10, XU + .02, Z0 + .5, Z1 - .5, SOF + .47, 5.28, cut=lambda z: np.clip((np.abs(z - ZC) - 5.6) * .9, 0, 9))
    # ── the upper storey ──
    y0u, SU = 5.0, 6.72; W = [(ZC + s * k - (.22 if True else 0), 5.60, ZC + s * k + .40, 6.24) for s, k in ()]; W = [(-10.62, 5.60, -10.02, 6.26), (-12.12, 5.60, -11.52, 6.26), (-6.10, 5.60, -5.50, 6.26), (-4.60, 5.60, -4.00, 6.26)]
    wall(g, XU, ZC - HU, ZC + HU, y0u, SU, 'stucco', W, lm=24); [window(g, XU - .02, q[0], q[2], q[1], q[3], 'litwin') for q in W]
    for z, s in ((ZC - HU, -1), (ZC + HU, 1)): a, b = ([XU, y0u, z], [XW + 1.5, y0u, z]) if s < 0 else ([XW + 1.5, y0u, z], [XU, y0u, z]); g.quad(a, b, [b[0], SU, z], [a[0], SU, z], 'stucco', lm=12)
    g.quad([XW + 1.5, y0u, ZC - HU], [XW + 1.5, y0u, ZC + HU], [XW + 1.5, SU, ZC + HU], [XW + 1.5, SU, ZC - HU], 'stucco', lm=8); XV, V0, V1 = -15.62, ZC - 6.35, ZC + 6.35
    roof4(g, (XV, -23.55, V0, V1), SU + .02, .66, .40, (XU, XW + 1.5, ZC - HU, ZC + HU), SU, (-18.75, -19.6, ZC - 3.6, ZC + 3.6), 8.42); tiles(g, XV - .10, -18.8, V0 + .5, V1 - .5, SU + .45, 8.45, cut=lambda z: np.clip((np.abs(z - ZC) - 3.6) * 1.15, 0, 9)); g.quad([-19.6, 8.42, ZC + 3.6], [-18.75, 8.42, ZC + 3.6], [-18.75, 8.42, ZC - 3.6], [-19.6, 8.42, ZC - 3.6], 'cream', lm=6); g.tube([[-19.2, 8.5, ZC - 3.7], [-19.2, 8.5, ZC + 3.7]], .16, 'cream', n=7, lm=8)
    # downlights in both soffits, lanterns along the lower one
    for z in (-14.9, -13.2, -11.5, -9.95, -8.2, -6.5, -4.9, -3.2, -1.5): g.cyl([-15.15, SOF - .006, z], [-15.15, SOF + .02, z], .085, 'downl', n=16); g.cyl([-15.15, SOF - .012, z], [-15.15, SOF + .02, z], .105, 'whitef', n=16); g.lamp('down', 1, [-15.225, SOF - .016, z - .075], [.15, 0, 0], [0, 0, .15])
    for z in (-12.6, -9.6, -6.6, -3.6): g.cyl([-16.2, SU - .006, z], [-16.2, SU + .02, z], .08, 'downoff', n=14)
    for i, z in enumerate((-15.70, -14.06, -12.37, -10.70, -9.11, -7.34, -5.66, -3.95, -2.25, -.55)): lantern(g, -14.9, 3.71 - .055 + (.30 if i in (0, 9) else 0) * .5, z, seed=i, cord=.24)
    # what comes out of the lit windows and the doors
    for z0, y0, z1, y1 in T: g.lamp('win', 1, [XR - .07, y0, z1], [0, 0, z0 - z1], [0, y1 - y0, 0])
    for z0, y0, z1, y1 in W: g.lamp('win', 1, [XU - .09, y0, z1], [0, 0, z0 - z1], [0, y1 - y0, 0])
    for i, x in enumerate((-15.9, -17.55, -19.2, -20.85, -22.5, -24.1)): lantern(g, x, 3.71 - .055, ZC + 7.10, seed=20 + i, cord=.24)              # … and along the south side (9032)
    for x in (-18.0, -20.6, -23.2): g.cyl([x, SOF - .006, -1.15], [x, SOF + .02, -1.15], .085, 'downl', n=16); g.cyl([x, SOF - .012, -1.15], [x, SOF + .02, -1.15], .105, 'whitef', n=16); g.lamp('down', 1, [x - .075, SOF - .016, -1.225], [.15, 0, 0], [0, 0, .15])
    # the board over the doors
    zb0, zb1, by0, by1 = ZC - 1.95, ZC + 1.95, 5.42, 6.42; x = XU + .07
    n = .14; O = [(zb0 + n, by0), (zb1 - n, by0), (zb1 - n, by0 + n), (zb1, by0 + n), (zb1, by1 - n), (zb1 - n, by1 - n), (zb1 - n, by1), (zb0 + n, by1), (zb0 + n, by1 - n), (zb0, by1 - n), (zb0, by0 + n), (zb0 + n, by0 + n)]
    g.box(XU, by0, zb0 + n, x, by1, zb1 - n, 'boarde', skip='xX', lm=10); g.box(XU, by0 + n, zb0, x, by1 - n, zb1, 'boarde', skip='xX', lm=10); u = lambda z: (zb1 - z) / (zb1 - zb0); v = lambda y_: (y_ - by0) / (by1 - by0)
    for a, b, c, d in ((zb0 + n, by0, zb1 - n, by1), (zb0, by0 + n, zb0 + n, by1 - n), (zb1 - n, by0 + n, zb1, by1 - n)): g.quad([x, b, c], [x, b, a], [x, d, a], [x, d, c], 'board', uv=[[u(c), v(b)], [u(a), v(b)], [u(a), v(d)], [u(c), v(d)]], lm=30)
    # ── the hall behind the doors: bright, a painted wall of leaves with rings of light, the gilded Buddha before it, balls of yellow flowers ──
    hx, hz, hy = -22.0, 4.75, 5.0; f = FLOOR
    g.quad([XR - .12, f, ZC + hz], [XR - .12, f, ZC - hz], [hx, f, ZC - hz], [hx, f, ZC + hz], 'hallfloor', lm=10); g.quad([hx, hy, ZC + hz], [hx, hy, ZC - hz], [XR - .12, hy, ZC - hz], [XR - .12, hy, ZC + hz], 'hallceil', lm=8)
    g.quad([hx, f, ZC + hz], [hx, f, ZC - hz], [hx, hy, ZC - hz], [hx, hy, ZC + hz], 'hallwall', lm=8); g.quad([hx, f, ZC - hz], [XR - .12, f, ZC - hz], [XR - .12, hy, ZC - hz], [hx, hy, ZC - hz], 'hallwall', lm=8); g.quad([XR - .12, f, ZC + hz], [hx, f, ZC + hz], [hx, hy, ZC + hz], [XR - .12, hy, ZC + hz], 'hallwall', lm=8)
    g.quad([XR - .121, f, ZC - hz], [XR - .121, f, ZC + hz], [XR - .121, hy, ZC + hz], [XR - .121, hy, ZC - hz], 'hallwall', lm=4) if False else None
    g.quad([hx + .05, 1.7, ZC + 1.9], [hx + .05, 1.7, ZC - 1.9], [hx + .05, 4.6, ZC - 1.9], [hx + .05, 4.6, ZC + 1.9], 'mural', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=20)
    g.box(hx + .1, f, ZC - 2.4, hx + 1.5, 1.55, ZC + 2.4, 'redcloth', lm=16); g.box(hx + .1, 1.55, ZC - .8, hx + .9, 2.0, ZC + .8, 'redcloth', lm=16)
    for k in range(6): g.quad([hx + 1.3 + k % 3 * 1.1 + .5, hy - .02, ZC + (-1.4 if k < 3 else 1.4) + .5], [hx + 1.3 + k % 3 * 1.1 - .5, hy - .02, ZC + (-1.4 if k < 3 else 1.4) + .5], [hx + 1.3 + k % 3 * 1.1 - .5, hy - .02, ZC + (-1.4 if k < 3 else 1.4) - .5], [hx + 1.3 + k % 3 * 1.1 + .5, hy - .02, ZC + (-1.4 if k < 3 else 1.4) - .5], 'halllamp', lm=0)
    for k in range(6): g.lamp('hall', 1, [hx + 1.3 + k % 3 * 1.1 - .5, hy - .03, ZC + (-1.4 if k < 3 else 1.4) - .5], [1, 0, 0], [0, 0, 1])
    # behind the front house: a narrower part with its ridge along the middle, then the hall with four corners of its own (their outlines: the aerial picture and the map)
    for s in (-1, 1):
        z, zt = ZC + s * 6.3, ZC + s * 6.95; a, b = ([-23.7, 0, z], [-32.4, 0, z]) if s < 0 else ([-32.4, 0, z], [-23.7, 0, z]); g.quad(a, b, [b[0], 4.0, z], [a[0], 4.0, z], 'stucco', lm=12); a, b, c, d = [-24.4, 4.34, zt], [-32.9, 4.34, zt], [-32.9, 7.55, ZC], [-24.4, 7.55, ZC]; g.quad(*((a, b, c, d) if s < 0 else (b, a, d, c)), 'tileflat', lm=5)
        a, b = ([-24.4, 4.0, zt], [-32.9, 4.0, zt]) if s < 0 else ([-32.9, 4.0, zt], [-24.4, 4.0, zt]); g.quad(a, b, [b[0], 4.40, zt], [a[0], 4.40, zt], 'cream', lm=8); e = [[-24.4, 4.0, zt], [-32.9, 4.0, zt], [-32.9, 4.0, z], [-24.4, 4.0, z]]; g.quad(*(e if np.cross(np.subtract(e[1], e[0]), np.subtract(e[3], e[0]))[1] < 0 else e[::-1]), 'soffit', lm=6)
    g.tube([[-22.4, 7.6, ZC], [-33.5, 7.6, ZC]], .13, 'cream', n=7, lm=6); B0, B1 = ZC - 7.9, ZC + 7.9
    for a, b, L in (([-32.4, 0, B0], [-46.0, 0, B0], 8), ([-46.0, 0, B1], [-32.4, 0, B1], 8), ([-46.0, 0, B0], [-46.0, 0, B1], 4), ([-32.4, 0, B1], [-32.4, 0, B0], 6)): g.quad(a, b, [b[0], 4.0, b[2]], [a[0], 4.0, a[2]], 'stucco', lm=L)
    roof4(g, (-31.7, -46.8, B0 - .75, B1 + .75), 4.0, .60, .40, (-32.4, -46.0, B0, B1), 3.98, (-35.6, -42.6, ZC - 1.6, ZC + 1.6), 7.9, lm=(8, 6, 6, 6), front=False); g.quad([-42.6, 7.9, ZC + 1.6], [-35.6, 7.9, ZC + 1.6], [-35.6, 7.9, ZC - 1.6], [-42.6, 7.9, ZC - 1.6], 'tileflat', lm=4); g.tube([[-35.4, 7.98, ZC], [-42.8, 7.98, ZC]], .14, 'cream', n=7, lm=5)
    g.solid([-46.4, 0, B0 - .15], [-32.2, 6, B1 + .15]); g.solid([-32.4, 0, ZC - 6.4], [XR + .1, 6, ZC + 6.4]); g.solid([XF - 4, 0, lo[0]], [XF + .05, 6, r0]); g.solid([XF - 4, 0, r1], [XF + .05, 6, lo[1]])
