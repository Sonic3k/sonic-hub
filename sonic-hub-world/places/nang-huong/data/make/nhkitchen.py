"""the kitchen as the seller fitted it (22/5/2013) and as the family used it (4/7/2014, 12/9/2014, 10/3/2015, 25/9/2016)"""
from nhshell import *
from house import tubelamp, switch, socket, bottle, jar, bowl, plate, cup, papers, bookrow, flowers, vase, helmet, standfan, towerfan, cooler, wallclock, frame, basin, fanhead
from kit import nrm; import cv2, house
KW = 'cabw'
def put(k, f, *p, **q):
    """what f draws, set down somewhere"""
    with k.at(*p, **q): f()
def dilac(k, H=.62):
    """the carved Di Lặc in the round: in front his relief (van-bao-507: house.dilac, from the photograph of 27/1/2009), behind a plain carved back. There he stood against a wall; here one walks round him"""
    z = np.load(house.HERE + '/pic/dilac.npz'); f = H / .62; h, w = z['d'].shape; W = H * w / h; M = (cv2.GaussianBlur(np.vstack([z['m'], np.repeat(z['m'][-1:], 90, 0)]).astype(np.float32), (0, 0), 4) > .5).astype(np.uint8)      # (below his feet it goes on: no rim where he stands)
    sd = cv2.GaussianBlur(cv2.distanceTransform(M, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - M, cv2.DIST_L2, 5), (0, 0), 2.5)[:h]; gh = 124; gw = int(gh * w / h); c = h / gh; g = lambda a: cv2.remap(a.astype(np.float32), *[q.astype(np.float32) for q in np.meshgrid(np.linspace(0, w - 1, gw + 1), np.linspace(0, h - 1, gh + 1))], cv2.INTER_LINEAR)
    S = g(sd); D = g(cv2.GaussianBlur(z['d'], (0, 0), 3.4)); X, Y = np.meshgrid(np.linspace(0, w - 1, gw + 1), np.linspace(0, h - 1, gh + 1)); gy, gx = np.gradient(cv2.GaussianBlur(sd, (0, 0), 3)); GX, GY = g(gx), g(gy); L = np.hypot(GX, GY) + 1e-6; on = S > 0; near = ~on & (S > -1.6 * c)
    X = np.where(near, X - GX / L * S, X); Y = np.where(near, np.minimum(Y - GY / L * S, h - 1), Y); up = np.where(on, S, 0); rim = lambda R: np.sqrt(1 - (1 - np.clip(up / R, 0, 1)) ** 2)                                  # (a corner outside is drawn in to his outline)
    Zf = f * (D + .010) * rim(16.); Zb = -f * (.030 * rim(26.) + .045 * rim(120.)); xy = np.stack([(X / (w - 1) - .5) * W, (1 - Y / (h - 1)) * H], 2); n = gw + 1; T = []
    for j in range(gh):
        for i in range(gw):
            q = [j * n + i, j * n + i + 1, (j + 1) * n + i, (j + 1) * n + i + 1]; o = [on.flat[e] for e in q]; ok = [on.flat[e] or near.flat[e] for e in q]; tri = ((0, 2, 3), (0, 3, 1)) if o[0] or o[3] else ((0, 2, 1), (1, 2, 3))
            for t in tri:
                if all(ok[e] for e in t) and any(o[e] for e in t): T.append([q[e] for e in t])
    T = np.array(T); used, inv = np.unique(T, return_inverse=True); T = inv.reshape(-1, 3); xy = xy.reshape(-1, 2)[used]; m = len(used); P = np.r_[np.c_[xy, Zf.reshape(-1)[used]], np.c_[xy, Zb.reshape(-1)[used]]]; A = np.r_[T, T[:, ::-1] + m]
    fn = np.cross(P[A[:, 1]] - P[A[:, 0]], P[A[:, 2]] - P[A[:, 0]]); N = np.zeros_like(P); [np.add.at(N, A[:, e], fn) for e in range(3)]; e = np.flatnonzero(up.reshape(-1)[used] <= 0); b = N[e] + N[e + m]; N[e] = N[e + m] = b; N = nrm(N + 1e-12)
    uv = np.c_[xy[:, 0] / W + .5, xy[:, 1] / H]; k.add(P[:m], N[:m], uv, T, 'dilac', lm=0); k.add(P[m:], N[m:], np.c_[.40 + .2 * uv[:, 0], .33 + .16 * uv[:, 1]], T[:, ::-1], 'dilac', lm=0)
def kdoor(k, x0, x1, y0, y1, z, kind='solid', hand=1, m=KW, low=None):
    """a cupboard door on a front at z: 'solid' a raised panel, 'louvre' slats, 'glass'; hand: which side its bow handle is on (0: a drawer)"""
    f = .055 if y1 - y0 > .25 else .03; g = .0025; x0 += g; x1 -= g; t = .018; b = lambda *q, **o: k.box(*q, m, r=.003, lm=0, **o)
    b(x0, y0, z, x0 + f, y1, z + t, grain='y'); b(x1 - f, y0, z, x1, y1, z + t, grain='y'); b(x0 + f, y0, z, x1 - f, y0 + f, z + t, grain='x'); b(x0 + f, y1 - f, z, x1 - f, y1, z + t, grain='x')
    if kind == 'solid': field(k, rect(x0 + f, y0 + f, x1 - f, y1 - f), [(0, z + .006), (.004, z + .006), (min(.03, (y1 - y0) / 5), z + .015)], m, lm=0)
    elif kind == 'louvre':
        k.box(x0 + f, y0 + f, z, x1 - f, y1 - f, z + .004, m, skip='z', lm=0); [beam(k, (x0 + f, y, z + .01), (x1 - f, y, z + .01), .02, .005, m, up=(0, .8, -.6), lm=0) for y in np.arange(y0 + f + .008, y1 - f - .008, .024)]
    else: k.quad((x0 + f, y0 + f, z + .009), (x1 - f, y0 + f, z + .009), (x1 - f, y1 - f, z + .009), (x0 + f, y1 - f, z + .009), 'glassd', lm=0)
    if hand == 0: x = (x0 + x1) / 2; y = (y0 + y1) / 2; k.tube([(x - .05, y, z + t), (x - .04, y, z + t + .024), (x + .04, y, z + t + .024), (x + .05, y, z + t)], .005, 'steel', n=6)
    else: x = x1 - f / 2 if hand > 0 else x0 + f / 2; y = (y1 - .13 if y0 < 1 else y0 + .13) if low is None else low; k.tube([(x, y - .05, z + t), (x, y - .035, z + t + .022), (x, y + .035, z + t + .022), (x, y + .05, z + t)], .005, 'steel', n=6)
BAR = [(5.00, 3.82), (4.66, 4.20), (5.20, 4.87), (6.78, 4.87), (6.78, 4.37), (5.44, 4.37)]
def grow(P, d):
    p = np.array(P, float); A = ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; q = p if A > 0 else p[::-1]; return [tuple(v) for v in inset(q, -d)]
def cabinets(k, ph):
    X, Z = D.HALL[2], D.WCZ; yb, yt = .10, .745; cf = Z + .56; sx = X - .56
    # tiles: the back wall from the corner by the bathroom, the wall with the stove
    k.panel((D.WCX, .78, Z + .006), (1, 0, 0), (0, 1, 0), X - D.WCX, 1.22, 'greentile', lm=60); k.panel((X - .006, .78, Z), (0, 0, 1), (0, 1, 0), D.PIL[1] - Z, 1.22, 'greentile', lm=60); k.panel((D.PIL[0], .78, D.PIL[1] - .006), (1, 0, 0), (0, 1, 0), .5, 1.22, 'greentile', lm=60) if 0 else None
    # base cupboards: three drawers, doors to the corner; louvres under the sink, doors under the stove
    x0 = 5.34; k.box(x0, .0, Z, x0 + .02, yt, cf + .02, KW, r=.003, grain='y'); k.box(x0 + .02, 0, Z, X, .09, cf - .03, 'joind', lm=20, skip='zy'); k.box(sx + .03, 0, Z, X, .09, D.PIL[1], 'joind', lm=20, skip='Xy'); k.box(x0 + .02, .09, Z, X, yt, cf - .002, KW, lm=30, skip='zy'); k.box(sx + .002, .09, cf, X, yt, D.PIL[1], KW, lm=30, skip='Xy')
    with k.at(0, 0, cf):
        for i in range(3): kdoor(k, x0 + .02, 5.68, .10 + i * .215, .31 + i * .215, 0, 'solid', 0)
        kdoor(k, 5.68, 5.97, .10, yt, 0, 'solid', 1); kdoor(k, 5.97, 6.33, .10, yt, 0, 'solid', 1); kdoor(k, 6.33, 6.70, .10, yt, 0, 'solid', -1)
    with k.at(sx, 0, 0, ry=-90): k.box(2.28, .60, 0, 3.12, yt, .018, KW, r=.003, lm=0); kdoor(k, 2.28, 2.70, .10, .60, 0, 'louvre', 1, low=.47); kdoor(k, 2.70, 3.12, .10, .60, 0, 'louvre', -1, low=.47); kdoor(k, 3.12, 3.47, .10, yt, 0, 'solid', 1); kdoor(k, 3.47, 3.82, .10, yt, 0, 'solid', -1); kdoor(k, 3.82, 4.10, .10, yt, 0, 'solid', -1)
    # black stone with the steel sink set in
    sk = (6.80, 2.38, 7.18, 3.02); k.panel((5.32, .78, cf + .03), (1, 0, 0), (0, 0, -1), X - 5.32, cf + .03 - Z, 'blackg', lm=60); k.panel((sx - .03, .78, D.PIL[1]), (1, 0, 0), (0, 0, -1), X - sx + .03, D.PIL[1] - cf - .03, 'blackg', [(sk[0] - sx + .03, D.PIL[1] - sk[3], sk[2] - sx + .03, D.PIL[1] - sk[1])], lm=60); k.box(5.32, .745, cf + .01, sx - .03, .78, cf + .03, 'blackg', r=.004, skip='Yz', lm=20); k.box(sx - .03, .745, cf + .03, sx - .01, .78, D.PIL[1], 'blackg', r=.004, skip='YX', lm=20); k.box(5.32, .745, Z, 5.34, .78, cf + .03, 'blackg', skip='YX', lm=20)
    for z0, z1 in ((2.38, 2.68), (2.72, 3.02)):
        q = [(6.80, z0), (7.18, z0), (7.18, z1), (6.80, z1)]
        for (a, b), (c, d) in zip(q, q[1:] + q[:1]): k.quad((c, .62, d), (a, .62, b), (a, .784, b), (c, .784, d), 'steelm', lm=0, two=True)
        k.quad((6.80, .62, z1), (7.18, .62, z1), (7.18, .62, z0), (6.80, .62, z0), 'steelm', lm=0)
    k.box(6.80, .77, 2.68, 7.18, .784, 2.72, 'steelm', r=.003, lm=0); k.box(6.785, .778, 2.365, 7.195, .784, 2.38, 'steelm', lm=0); k.box(6.785, .778, 3.02, 7.195, .784, 3.035, 'steelm', lm=0); k.box(6.785, .778, 2.38, 6.80, .784, 3.02, 'steelm', lm=0); k.box(7.18, .778, 2.38, 7.195, .784, 3.02, 'steelm', lm=0)
    t = np.linspace(0, math.pi, 12); k.cyl((7.22, .78, 2.70), (7.22, .82, 2.70), .022, 'chrome', n=12); k.tube([(7.22, .82, 2.70), (7.22, 1.0, 2.70)] + [(7.13 + .09 * math.cos(a), 1.0 + .09 * math.sin(a), 2.70) for a in t] + [(7.04, .96, 2.70)], .011, 'chrome', n=10); k.tube([(7.22, .84, 2.70), (7.20, .86, 2.63)], .007, 'chrome', n=8); k.tube([(7.22, .78, 2.98), (7.22, .93, 2.98)] + [(7.18 + .04 * math.cos(a), .93 + .04 * math.sin(a), 2.98) for a in t] + [(7.14, .91, 2.98)], .006, 'chrome', n=8)
    # gas hob
    k.box(6.79, .781, 3.27, 7.20, .789, 3.93, 'gloss', r=.003, lm=0)
    for z in (3.44, 3.76):
        with k.at(6.98, .789, z): k.lathe([(.055, 0), (.055, .014), (.035, .02), (.03, .024), (1e-4, .026)], 'mt#3a3a3c', 18); [k.tube([(.11 * math.cos(a), .0, .11 * math.sin(a)), (.11 * math.cos(a), .03, .11 * math.sin(a)), (.035 * math.cos(a), .036, .035 * math.sin(a))], .004, 'mt#1b1b1c', n=5) for a in np.arange(4) * 1.5708 + .4]
        k.cyl((6.815, .789, z), (6.815, .806, z), .017, 'pl#1c1c1e', n=14)
    # on the wall
    uz = Z + .33; ux = X - .33; y0, y1 = 1.44, 2.21
    if ph == 'trong': k.box(4.62, 1.79, Z, 5.31, 2.20, Z + .53, KW, r=.003, grain='x', lm=40); k.box(4.60, 2.20, Z, 5.33, 2.235, Z + .57, KW, r=.006, grain='x'); put(k, lambda: (kdoor(k, 4.63, 5.30, 1.80, 2.19, 0, 'solid', 0)), 0, 0, Z + .53)
    k.box(5.31, y0, Z, 5.33, y1, uz, KW, r=.003, grain='y'); k.box(5.33, y0, Z, ux, y0 + .02, uz, KW, grain='x', lm=30); k.box(5.33, y1 - .02, Z, X, y1, uz, KW, grain='x', lm=30); k.box(5.33, y0, Z + .004, X, y1, Z + .02, KW, grain='x', lm=30); k.box(6.05, y0, Z, 6.07, y1, uz, KW, grain='y', lm=30); k.box(6.40, y0, Z, 6.42, y1, uz, KW, grain='y', lm=0); k.box(6.58, y0, Z, 6.60, y1, uz, KW, grain='y', lm=0); k.box(6.42, 1.80, Z + .02, 6.58, 1.815, uz, KW, lm=0); k.box(5.30, y1, Z, X, y1 + .03, uz + .03, KW, r=.006, grain='x')
    with k.at(0, 0, uz): kdoor(k, 5.33, 5.70, y0, y1 - .02, 0, 'glass', 1); kdoor(k, 5.70, 6.06, y0, y1 - .02, 0, 'glass', -1); kdoor(k, 6.06, 6.41, y0, y1 - .02, 0, 'solid', -1); kdoor(k, 6.59, 6.95, y0, y1 - .02, 0, 'solid', -1)
    k.box(5.33, 1.80, Z + .02, 6.05, 1.808, uz - .02, 'greenedge', lm=0)
    with k.at(ux, 0, 0, ry=-90):                                                    # its x runs along z
        ya, yb_, yc = 1.34, 1.60, 2.19; k.box(2.08, ya, -.33, 2.10, yc, 0, KW, grain='y', lm=30); k.box(2.88, ya, -.33, 2.90, yc, 0, KW, grain='y', lm=30); k.box(3.21, ya, -.33, 3.23, yc, 0, KW, grain='y', lm=30); k.box(2.08, ya, -.33, 3.23, ya + .02, 0, KW, lm=30); k.box(3.23, yb_, -.33, 4.06, yb_ + .02, 0, KW, lm=30); k.box(4.04, yb_, -.33, 4.06, yc, 0, KW, grain='y', lm=30); k.box(2.08, yc - .02, -.33, 4.06, yc, 0, KW, lm=30); k.box(2.08, ya, -.326, 3.23, yc, -.31, 'pl#dfe3e0', lm=20); k.box(2.05, yc, -.33, 4.09, yc + .03, .03, KW, r=.006, grain='x')
        kdoor(k, 2.09, 2.49, ya, yc - .01, 0, 'glass', 1); kdoor(k, 2.49, 2.89, ya, yc - .01, 0, 'glass', -1); kdoor(k, 2.89, 3.22, ya, yc - .01, 0, 'solid', -1); kdoor(k, 3.23, 3.64, yb_, yc - .01, 0, 'solid', 1); kdoor(k, 3.64, 4.05, yb_, yc - .01, 0, 'solid', -1)
        for y in (1.42, 1.80):                                                        # wire racks for the dishes behind the glass
            for z in (-.28, -.05): k.cyl((2.10, y, z), (2.88, y, z), .004, 'chrome', n=6, caps=False)
            for i in range(26): k.cyl((2.12 + i * .03, y, -.28), (2.12 + i * .03, y, -.05), .002, 'chrome', n=4, caps=False)
        k.box(3.27, 1.52, -.33, 3.95, 1.60, .12, 'silver', r=.01, lm=40); k.box(3.27, 1.44, -.30, 3.95, 1.52, .16, 'silver', r=.02, lm=40); k.box(3.36, 1.548, .118, 3.86, 1.572, .124, 'pl#17181a', lm=0); [k.disc(0, 0, 'hoodl') if 0 else None for _ in ()]; k.box(3.32, 1.436, .02, 3.42, 1.441, .09, 'hoodl', lm=0); k.lamp('hood', 1, (3.32, 1.43, .02), (0, 0, .07), (.1, 0, 0))
    k.tube([(6.45, 2.24, Z + .16), (6.45, 2.36, Z + .16), (6.45, 2.43, Z + .13), (6.45, 2.45, Z)], .062, 'silver', n=14)
    # its ceiling: a plate a hand lower with four spots
    k.box(4.52, D.H - .055, 2.72, 6.02, D.H, 4.22, 'ceilw', r=.004, lm=40, skip='Y')
    for x, z in ((4.89, 3.20), (4.90, 3.78), (5.55, 3.19), (5.55, 3.79)): k.lathe([(1e-4, 0)], 'white') if 0 else None; k.cyl((x, D.H - .055, z), (x, D.H - .060, z), .052, 'white', n=20); k.cyl((x, D.H - .0605, z), (x, D.H - .062, z), .040, 'spot', n=18); k.lamp('spot', 0, (x, D.H - .10, z), r=.035)
    k.solid((x0, 0, Z), (X, 1.0, cf + .03)); k.solid((sx - .03, 0, cf), (X, 1.0, D.PIL[1]))
def bar(k, ph):
    """the bar: a bend of slatted wood under black stone, a round post, a wooden canopy of the same outline, a hanging rack, a glazed case against the pillar"""
    P = BAR; k.extrude(grow(P, -.045), 0, .90, 'joind', lm=50, top=False); k.extrude(grow(P, .0), .90, .94, 'blackg', lm=60, bottom=True)
    q = grow(P, -.045); A, B, C, E = (np.array(p) for p in ((4.66 + .055, 4.20 - .012), (5.20 + .02, 4.87 - .045), (6.78, 4.87 - .045), (5.0, 3.82)))
    def slats(p0, p1, rows, lo, hi, out=.028):
        d = p1 - p0; L = np.linalg.norm(d); d /= L; a = math.degrees(math.atan2(-d[1], d[0]))
        with k.at(p0[0], 0, p0[1], ry=a):
            for y in rows: k.box(lo * L, y, 0, hi * L, y + .052, out, 'join', r=.004, grain='x', lm=30)
    R = [.10 + i * .112 for i in range(7)]; a0, b0 = np.array([4.718, 4.205]), np.array([5.222, 4.828]); slats(a0, b0, R, .02, .52); slats(a0, b0, [y + .056 for y in R[:-1]], .62, .985); slats(np.array([5.222, 4.828]), np.array([6.735, 4.828]), [.06 + i * .078 for i in range(11)], .01, 1.)
    px, pz = 4.93, 4.03; k.cyl((px, .94, pz), (px, 2.20, pz), .024, 'join', n=18, lm=40); k.lathe([(.034, 0)], 'join') if 0 else None
    k.extrude(grow(P, .02), 2.20, 2.30, 'join', lm=50, bottom=True); k.extrude(grow(P, .045), 2.285, 2.31, 'join', lm=30, bottom=True)
    # the rack: two bent rails with rungs, hung on two rods
    r0 = [(4.86, 4.20), (4.98, 4.44), (5.42, 4.70), (6.02, 4.74), (6.16, 4.62), (6.02, 4.50), (5.52, 4.46), (5.12, 4.18), (4.96, 4.12)]
    for y in (1.80, 1.86): k.tube([(x, y, z) for x, z in r0], .007, 'chrome', n=8, closed=True)
    for i in range(16): t = i / 15; a = np.array([np.interp(t, [0, .3, 1], [4.98, 5.42, 6.02]), np.interp(t, [0, .3, 1], [4.44, 4.70, 4.74])]); b = np.array([np.interp(t, [0, .3, 1], [5.12, 5.52, 6.02]), np.interp(t, [0, .3, 1], [4.18, 4.46, 4.50])]); k.cyl((a[0], 1.80, a[1]), (b[0], 1.80, b[1]), .003, 'chrome', n=5, caps=False)
    for x, z in ((5.25, 4.44), (5.85, 4.62)): k.cyl((x, 1.86, z), (x, 2.20, z), .010, 'chrome', n=10); k.cyl((x, 2.18, z), (x, 2.20, z), .028, 'chrome', n=14); k.cyl((x - .1, 1.86, z - .1), (x + .1, 1.86, z + .1), .005, 'chrome', n=6)
    # the case
    x0, x1, z0, z1, y0, y1 = 6.44, 6.775, 4.40, 4.85, .94, 2.20; w = .035
    for x in (x0, x1 - w):
        for z in (z0, z1 - w): k.box(x, y0, z, x + w, y1, z + w, 'join', r=.003, grain='y', lm=30)
    for y in (y0, y1 - w): k.box(x0, y, z0, x1, y + w, z1, 'join', r=.003, grain='z', lm=30)
    [k.box(x0 + .02, y, z0 + .02, x1 - .02, y + .008, z1 - .02, 'greenedge', lm=0) for y in (1.36, 1.78)]; k.quad((x0 + .015, y0 + w, z0 + w), (x0 + .015, y0 + w, z1 - w), (x0 + .015, y1 - w, z1 - w), (x0 + .015, y1 - w, z0 + w), 'glassd', lm=0, two=True); k.quad((x0 + w, y0 + w, z1 - .015), (x1 - w, y0 + w, z1 - .015), (x1 - w, y1 - w, z1 - .015), (x0 + w, y1 - w, z1 - .015), 'glassd', lm=0, two=True); k.quad((x1 - .003, y0, z0), (x1 - .003, y0, z1), (x1 - .003, y1, z1), (x1 - .003, y1, z0), 'joind', lm=20, two=True)
    k.solid((4.70, 0, 3.86), (5.45, 1.0, 4.60)); k.solid((5.0, 0, 4.30), (6.78, 1.0, 4.88))
def fridge(k, ph):
    """from 2013 the silver six-door one, 1.73 high; from 2016 a grey French-door one, 1.80 (25/9/2016)"""
    x0, z0 = 4.44, D.WCZ + .09
    if ph in ('moi', 'he14'):
        w, d, h = .69, .74, 1.73; f = .055; Z = z0 + d; k.box(x0, .02, z0, x0 + w, h, Z, 'pl#a9aea9', r=.006, lm=60); k.box(x0 + .02, 0, z0 + .05, x0 + w - .02, .03, Z - .02, 'black', lm=0)
        g = lambda a, b, c, e: k.box(x0 + a, b, Z + .004, x0 + c, e, Z + f, 'silver', r=.012, lm=60)
        g(0, .93, .385, h); g(.392, .93, w, h); g(0, .70, .36, .92); g(.366, .70, w, .92); g(0, .40, w, .692); g(0, .05, w, .392); k.box(x0 + .355, .96, Z + f - .004, x0 + .40, h - .02, Z + f + .004, 'pl#33383a', r=.004, lm=0); [k.box(x0 + .01, y, Z + f - .006, x0 + w - .01, y + .02, Z + f + .012, 'silverd', r=.006, lm=0) for y in (.90, .672, .372)]; k.box(x0 + .37, 1.18, Z + f + .004, x0 + .378, 1.19, Z + f + .006, 'pl#3ad08a', lm=0); k.solid((x0, 0, z0), (x0 + w, h, Z + f))
    elif ph in ('n16', 'n19'):
        w, d, h = .74, .66, 1.79; f = .06; Z = z0 + d; k.box(x0 - .02, .02, z0, x0 + w, h, Z, 'pl#6f7477', r=.006, lm=60); g = lambda a, b, c, e: k.box(x0 + a, b, Z + .004, x0 + c, e, Z + f, 'greyf', r=.012, lm=60); g(-.02, .74, .355, h); g(.362, .74, w, h); g(-.02, .40, w, .73); g(-.02, .05, w, .39); [k.box(x0 + a, 1.0, Z + f, x0 + a + .02, 1.62, Z + f + .035, 'silver', r=.006, lm=0) for a in (.31, .39)]; [k.box(x0 + .05, y, Z + f, x0 + w - .07, y + .02, Z + f + .03, 'silver', r=.006, lm=0) for y in (.68, .345)]; k.box(x0 + .10, 1.30, Z + f, x0 + .22, 1.42, Z + f + .003, 'pl#22282c', lm=0); k.solid((x0, 0, z0), (x0 + w, h, Z + f))
def pot(k, r, h, c='steelm', lid=True):
    k.lathe([(r * .92, 0), (r, .01), (r, h), (r * 1.03, h + .003), (r * 1.03, h + .006), (r * .97, h + .004)], c, 24); [k.tube([(s * r, h * .75, -.03), (s * (r + .035), h * .8, -.025), (s * (r + .035), h * .8, .025), (s * r, h * .75, .03)], .006, 'mt#9ab82a' if lid == 2 else 'mt#1c1c1e', n=6) for s in (-1, 1)]
    if lid: k.lathe([(r, h + .004), (r * .8, h + .02), (r * .3, h + .032), (1e-4, h + .034)], c, 24); k.lathe([(.008, h + .034), (.018, h + .05), (.016, h + .058), (1e-4, h + .06)], 'mt#9ab82a' if lid == 2 else 'mt#1c1c1e', 12)
def kettle(k): k.lathe([(.078, 0), (.08, .02), (.08, .055)], 'pl#141416', 26); k.lathe([(.08, .055), (.075, .19), (.07, .205)], 'steelm', 26); k.lathe([(.07, .205), (.06, .222), (.02, .228), (1e-4, .228)], 'pl#141416', 26); k.tube([(.07, .19, 0), (.12, .19, 0), (.125, .1, 0), (.08, .06, 0)], .011, 'pl#141416', n=8); k.box(-.095, .17, -.015, -.065, .2, .015, 'steelm', r=.004, lm=0)
def kitchenware(k, ph):
    """what stood about, from the photographs of each time"""
    X, Z = D.HALL[2], D.WCZ
    if ph in ('trong', 'n23'): return
    # behind the glass: plates in the racks, cups on the shelf
    with k.at(D.HALL[2] - .33, 0, 0, ry=-90):
        for i in range(9): put(k, lambda: (plate(k, .095 + .012 * (i % 3 == 0))), 2.18 + i * .035, 1.52, -.16, rz=86)
        for i in range(7): put(k, lambda: (plate(k, .085, 'dfe8ea' if i % 2 else 'f2f0ea')), 2.56 + i * .042, 1.90, -.16, rz=84)
        for i in range(4): put(k, lambda: (bowl(k, .05, .055)), 2.17 + i * .09, 1.81, -.16)
    for i in range(7):
        for y, h in ((1.462, .10), (1.81, .09)): put(k, lambda: (k.lathe([(.024, 0), (.03, h), (.028, h), (.022, .008), (1e-4, .008)], 'cup', 12)), 5.42 + i * .085, y, Z + .17 + .05 * (i % 2))
    k.box(6.43, 1.82, Z + .08, 6.57, 1.95, Z + .28, 'pl#8fb4d8', r=.01, lm=0); put(k, lambda: (jar(k, .13, .04, 'e8e4da', 'c8402c')), 6.50, 1.46, Z + .2)
    # microwave, dish rack, boards, sink things, pots on the hob, the kettle on the bar
    with k.at(5.58, .78, Z + .27): k.box(-.23, .01, -.18, .23, .27, .17, 'pl#c9c4b8' if ph != 'n16' else 'pl#e9e8e2', r=.008, lm=40); k.box(-.215, .03, .17, .11, .25, .182, 'gloss', r=.004, lm=0); k.box(.12, .03, .17, .222, .25, .18, 'pl#d8d4c8', r=.004, lm=0); [k.cyl((.17, y, .18), (.17, y, .195), .02, 'pl#8a8478', n=14) for y in (.09, .16)]; k.box(-.15, .27, -.1, .1, .29, .08, 'pl#3aa03a', r=.004, lm=0); put(k, lambda: ([put(k, lambda: plate(k, .1, 'f4e8ea'), 0, i * .012, 0) for i in range(3)]), -.02, .29, 0)
    with k.at(6.22, .78, Z + .25):                                                  # the pink rack
        for y in (.02, .11): k.tube([(-.2, y, -.14), (.2, y, -.14), (.2, y, .14), (-.2, y, .14)], .005, 'pl#e88ab8', n=6, closed=True)
        for i in range(11): x = -.19 + i * .038; k.tube([(x, .11, -.14), (x, .015, -.13), (x, .015, .13), (x, .11, .14)], .003, 'pl#e88ab8', n=4)
        for i in range(4): put(k, lambda: (plate(k, .1)), -.12 + i * .06, .12, 0, rz=80)
        put(k, lambda: (bowl(k, .06, .06)), .1, .03, .05)
    with k.at(6.62, .78, Z + .07, rx=-9): k.box(-.17, 0, -.01, .17, .26, .008, 'pl#8ac43a', r=.02, lm=0); k.box(-.24, 0, -.03, -.02, .32, -.012, 'pine', r=.02, lm=0)
    with k.at(6.98, .815, 3.44): pot(k, .10, .09, 'steelm', 2)
    with k.at(6.98, .815, 3.76): k.lathe([(.08, 0), (.115, .02), (.135, .05), (.13, .05), (.11, .022), (1e-4, .012)], 'mt#26262a', 24); k.tube([(-.13, .045, 0), (-.30, .06, 0)], .010, 'pl#1c1c1e', n=8)
    [put(k, lambda: bottle(k, .25, .03, c, cap), 7.18, .78, 4.0 - i * .07) for i, (c, cap) in enumerate((('8a2a14', 'c83a2a'), ('b8861e', 'e8c22a')))]
    with k.at(5.72, .94, 4.66, ry=30) if ph != 'n19' else k.at(6.35, .78, 1.98): kettle(k)
    if ph in ('moi', 'he14'):
        with k.at(4.80, D.WCZ + .09 + .0 + 1.73 * 0, 0): pass
        with k.at(4.72, 1.73, 2.14): vase(k, .20, .06, '4a2a22'); flowers(k, ['e8607a', 'f0889a', 'd84a6a'], n=22, h=.24, sp=.17, y=.17, seed=3, r=.032, leaf='3f7a34')      # the pink flowers on the refrigerator
        with k.at(6.05, .94, 4.62, ry=10): basin(k, .26, .18, .09, 'f0f0ec'); k.box(-.10, .06, -.05, .08, .14, .06, 'pa#3a6ad0', r=.02, lm=0)
        with k.at(5.12, .94, 4.36): k.lathe([(.05, 0), (.13, .05), (.15, .06), (.125, .048), (1e-4, .008)], 'gl#a8d03a', 26); [k.ball(.06 * math.cos(a), .06, .06 * math.sin(a), .03, 'mt#d8c23a', 10, 7) for a in np.arange(5) * 1.26]
    if ph == 'he14':
        with k.at(6.33, .94, 4.6): bottle(k, .26, .034, '2a5ab8', '2a4a9a')
    if ph == 'n16':
        with k.at(4.98, .94, 4.30, ry=-52): dilac(k, .62)
        with k.at(6.10, .94, 4.62): basin(k, .28, .2, .1, 'eef0ee'); k.box(-.11, .05, -.06, .1, .17, .07, 'pa#e8f0f4', r=.02, lm=0)
        with k.at(5.95, .94, 4.70): k.cyl((0, 0, 0), (0, .22, 0), .042, 'pl#a8d83a', n=18); k.cyl((0, .22, 0), (0, .24, 0), .043, 'pl#e8f0c8', n=18)
        with k.at(5.52, .94, 4.60, ry=60): k.lathe([(.055, 0), (.06, .03), (.055, .17), (.045, .19)], 'steelm', 22); k.lathe([(.045, .19), (.02, .21), (1e-4, .212)], 'pl#1c1c1e', 18)
    if ph == 'n19': return
    # glasses hung under the rack, bottles in the case
    for i in range(6):
        with k.at(5.72 + (i % 3) * .10, 1.79, 4.60 + .08 * (i // 3), rx=180): k.lathe([(.032, 0), (.030, .003), (.004, .008), (.004, .075), (.022, .095), (.036, .135), (.032, .185), (.030, .185), (.034, .135), (.02, .098)], 'cup', 14)
    for i, (h, r, c) in enumerate(((.30, .037, '1a1410'), (.27, .042, '3a1a10'), (.24, .05, '141a14'))):
        with k.at(6.60, (1.37, 1.79, .98)[i], 4.55 + .05 * i): bottle(k, h, r, c, 'b8923a')
    for i in range(4):
        with k.at(6.55 + .1 * (i % 2), 1.37, 4.70 + .07 * (i // 2)): k.lathe([(.024, 0), (.03, .09), (.028, .09), (.022, .008), (1e-4, .008)], 'cup', 12)
def dresser(k):
    """what stood where the bar had been, by 11/2017: cupboards below and above, a niche between them for the carved Di Lặc"""
    x0, x1, z0, z1 = 5.30, 6.78, 4.42, 4.87; m = KW; k.box(x0, 0, z0, x1, .06, z1 - .03, 'joind', lm=0); k.box(x0, .06, z0, x1, .90, z1 - .02, m, lm=40, grain='y'); k.box(x0 - .01, .90, z0 - .02, x1, .94, z1 + .01, 'blackg', r=.004, lm=50); k.box(x0, 1.62, z0, x1, 2.36, z1 - .02, m, lm=40, grain='y'); k.box(x0 - .02, 2.36, z0, x1, 2.40, z1 + .02, m, r=.008, lm=30); [k.box(x, .94, z0, x + .025, 1.62, z1 - .02, m, grain='y', lm=30) for x in (x0, 5.98, x1 - .025)]; k.box(x0, .94, z0, x1, 1.62, z0 + .015, m, lm=40, grain='x')
    with k.at(0, 0, z1 - .02):
        for i in range(4): a = x0 + i * .37; kdoor(k, a, a + .37, .07, .89, 0, 'solid', 1 if i % 2 == 0 else -1); kdoor(k, a, a + .37, 1.63, 2.35, 0, 'solid', 1 if i % 2 == 0 else -1)
    put(k, lambda: dilac(k, .60), 5.64, .94, z1 - .20); put(k, lambda: (vase(k, .26, .06, 'c8d4dc'), flowers(k, ['d84a5a', 'e87a8a'], n=12, h=.22, sp=.10, y=.22, seed=4, r=.024)), 6.38, .94, z1 - .2); k.solid((x0, 0, z0), (x1, 2.4, z1))
def kitchen(k, ph):
    cabinets(k, ph); fridge(k, ph)
    if ph == 'n19': dresser(k)
    elif ph != 'n23': bar(k, ph)
    kitchenware(k, ph)
