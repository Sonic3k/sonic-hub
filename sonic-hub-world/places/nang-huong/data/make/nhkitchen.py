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
def kdoor(k, x0, x1, y0, y1, z, kind='solid', hand=1, m=KW, low=None, pm=None, flush=False):
    """a cupboard door on a front at z: 'solid' a raised panel, 'flat' one board, 'louvre' slats, 'glass'; hand: which side its bow handle is on (0: a drawer, None: none), flush: a plate let into the wood instead; pm: the panel's wood when it is another than the frame's"""
    f = .058 if y1 - y0 > .25 else .03; g = .0025; x0 += g; x1 -= g; t = .018; b = lambda *q, **o: k.box(*q, m, r=.003, lm=0, **o); pm = pm or m
    if kind in ('plain', 'flat'): k.box(x0, y0, z, x1, y1, z + t, m, r=.004, grain='x', lm=50)
    else: b(x0, y0, z, x0 + f, y1, z + t, grain='y'); b(x1 - f, y0, z, x1, y1, z + t, grain='y'); b(x0 + f, y0, z, x1 - f, y0 + f, z + t, grain='x'); b(x0 + f, y1 - f, z, x1 - f, y1, z + t, grain='x')
    if kind == 'solid': field(k, rect(x0 + f, y0 + f, x1 - f, y1 - f), [(0, z + .006), (.004, z + .006), (min(.03, (y1 - y0) / 5), z + .015)], pm, lm=0); a, b_, c, d, e = x0 + f, y0 + f, x1 - f, y1 - f, .0035 if f > .05 else .002; [k.box(*q, 'pl#2e140c', lm=0) for q in ((a, b_, z + .006, c, b_ + e, z + .0072), (a, d - e, z + .006, c, d, z + .0072), (a, b_ + e, z + .006, a + e, d - e, z + .0072), (c - e, b_ + e, z + .006, c, d - e, z + .0072))]
    elif kind in ('plain', 'flat'): pass
    elif kind == 'boarded':                                                          # upright boards set back in the frame, a groove between each two
        k.box(x0 + f, y0 + f, z, x1 - f, y1 - f, z + .009, m, skip='z', lm=0, grain='y'); q = x1 - x0 - 2 * f; n = max(2, round(q / .055)); [k.box(x0 + f + q * i / n - .0014, y0 + f, z + .0088, x0 + f + q * i / n + .0014, y1 - f, z + .0095, 'dark', lm=0) for i in range(n + 1)]
    elif kind == 'louvre':
        k.box(x0 + f, y0 + f, z, x1 - f, y1 - f, z + .004, m, skip='z', lm=0); [beam(k, (x0 + f, y, z + .01), (x1 - f, y, z + .01), .02, .005, m, up=(0, .8, -.6), lm=0) for y in np.arange(y0 + f + .008, y1 - f - .008, .024)]
    else: k.quad((x0 + f, y0 + f, z + .009), (x1 - f, y0 + f, z + .009), (x1 - f, y1 - f, z + .009), (x0 + f, y1 - f, z + .009), 'glassd', lm=0)
    if hand is None: return
    if flush:
        x = (x0 + x1) / 2 if hand == 0 else x1 - f / 2 if hand > 0 else x0 + f / 2; y = (y0 + y1) / 2 if low is None else low; a, b_ = (.044, .014) if hand == 0 else (.014, .044); k.box(x - a, y - b_, z + t - .001, x + a, y + b_, z + t + .0025, 'steel', r=.001, lm=0); k.box(x - a + .006, y - b_ + .006, z + t + .0024, x + a - .006, y + b_ - .006, z + t + .0030, 'pl#4b4a46', lm=0); return
    if hand == 0: x = (x0 + x1) / 2; y = (y0 + y1) / 2; k.tube([(x - .055, y, z + t), (x - .045, y, z + t + .020), (x, y, z + t + .026), (x + .045, y, z + t + .020), (x + .055, y, z + t)], .005, 'steel', n=6)
    else: x = x1 - f / 2 if hand > 0 else x0 + f / 2; y = (y1 - .092 if y0 < 1 else y0 + .092) if low is None else low; k.tube([(x, y - .056, z + t), (x, y - .044, z + t + .020), (x, y, z + t + .026), (x, y + .044, z + t + .020), (x, y + .056, z + t)], .005, 'steel', n=6)
BAR = [(4.60, 4.025), (4.39, 4.36), (5.20, 4.87), (6.78, 4.87), (6.78, 4.445), (5.19, 4.37)]; CANOPY = [(4.70, 4.03), (4.61, 4.27), (5.48, 4.80), (6.78, 4.87), (6.78, 4.44), (5.47, 4.45)]      # (4/7/2014, 25/9/2016; its kitchen side from the pillar on, 10/3/2015)
def grow(P, d):
    p = np.array(P, float); A = ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; q = p if A > 0 else p[::-1]; return [tuple(v) for v in inset(q, -d)]
def cabinets(k, ph):
    """the fitted cupboards, measured from the photographs of 4/7/2014 and 25/9/2016 and the film of 12/2/2023 together (each edge to a centimetre or two)"""
    X, Z = D.HALL[2], D.WCZ; yb, yt = .085, .745; cf = Z + .605; sx = X - .627; late = ph in ('n19', 'n23')
    # tiles: the back wall from the corner by the bathroom, the wall with the stove
    k.panel((D.WCX, .78, Z + .006), (1, 0, 0), (0, 1, 0), X - D.WCX, 1.21, 'greentile', lm=60); k.panel((X - .006, .78, Z), (0, 0, 1), (0, 1, 0), D.PIL[1] - Z, 1.21, 'greentile', lm=60); k.panel((X, .78, D.PIL[1] - .006), (-1, 0, 0), (0, 1, 0), X - D.PIL[0], 1.21, 'greentile', lm=60)
    def twin(w=.125, h=.070): k.box(-w / 2, -h / 2, 0, w / 2, h / 2, .009, 'pl#e9e7de', r=.003, lm=0); [k.box(a - .003, b - .004, .009, a + .003, b + .004, .0094, 'dark', lm=0) for a in (-.036, -.018, .018, .036) for b in (-.010, .010)]      # a double socket on the tiles
    for x, y in ((7.050, 1.100), (4.892, 1.343), (4.890, 1.143)): put(k, twin, x, y, Z + .007)
    put(k, twin, X - .007, 1.115, 3.290, ry=-90)
    # base cupboards: three flat drawers, doors to the corner; under the sink a plain board over two doors, louvred till 2016, panels after; two taller doors under the stove
    x0 = 5.32; pw = 'cabp'; fr, pn = ('cabo', 'cabb') if late else (KW, pw)
    k.box(x0, .0, Z, x0 + .02, yt, cf + .02, KW, r=.003, grain='y', lm=40); k.box(x0 + .02, 0, Z, X, yb, cf - .010, 'joind', lm=20, skip='zy'); k.box(sx + .010, 0, Z, X, yb, D.PIL[1], 'joind' if not late else KW, lm=20, skip='Xy'); k.quad((x0 + .02, yb, cf - .002), (sx + .004, yb, cf - .002), (sx + .004, yt, cf - .002), (x0 + .02, yt, cf - .002), KW, lm=30); k.box(sx + .002, yb, cf, X, yt, D.PIL[1], KW, lm=30, skip='XyYz')      # (nothing inside: the sink's wide basin hangs into the corner)
    with k.at(0, 0, cf):
        for i in range(3): kdoor(k, x0 + .02, 5.637, yb + i * .220, yb + .216 + i * .220, 0, 'flat', 0)
        kdoor(k, 5.637, 5.891, yb, yt, 0, 'solid', 1, pm=pw); kdoor(k, 5.891, 6.272, yb, yt, 0, 'solid', 1, pm=pw); kdoor(k, 6.272, 6.640, yb, yt, 0, 'solid', -1, pm=pw)
    gone = ph == 'n16'                                                                # (on 25/9/2016 the left door under the sink was off)
    with k.at(sx, 0, 0, ry=-90):
        kd = 'solid' if late else 'louvre'; zc = cf + .0185; k.box(zc, .592, 0, 3.212, yt, .018, KW, r=.003, lm=0, grain='x'); k.box(3.217, .662, 0, 4.005, yt, .018, KW, r=.003, lm=0, grain='x'); [k.box(a + .012, y - .0015, .018, b - .012, y + .0015, .0184, 'dark', lm=0) for a, b, y in ((zc, 3.212, .690), (zc, 3.212, .634), (3.217, 4.005, .706))]
        gone or kdoor(k, zc - .002, 2.772, yb, .588, 0, kd, 1, fr, pm=pn); kdoor(k, 2.772, 3.212, yb, .588, 0, kd, -1, fr, pm=pn); ph_ = 'cabw' if late else pn; kdoor(k, 3.217, 3.612, yb, .658, 0, 'solid', 1, fr, pm=ph_); kdoor(k, 3.612, 4.005, yb, .658, 0, 'solid', -1, fr, pm=ph_)      # (the film: knots in the panels under the sink, a straight grain in these)
        if ph == 'n23': k.box(3.424, .527, .0140, 3.456, .561, .0175, 'pl#a5806f', r=.002, lm=0)
        if ph in ('n19', 'n23'): k.box(4.008, yb, 0, 4.10, yt, .016, KW, lm=0, grain='y')
        else: kdoor(k, 4.008, 4.366, yb, yt - .003, 0, 'solid', -1, fr, pm=pn)      # a narrow one runs on before the pillar, as far as the bar (10/3/2015)
    if gone:                                                                          # what one saw in there: the drain, a yellow basket, bottles
        k.quad((sx - .001, yb + .01, 2.360), (sx - .001, yb + .01, 2.760), (sx - .001, .580, 2.760), (sx - .001, .580, 2.360), 'black', lm=0); q = sx - .004
        k.box(q - .012, yb + .012, 2.375, q, .245, 2.655, 'pl#d9a81e', r=.008, lm=0); [k.box(q - .0125, .125 + j * .040, 2.392 + i * .032, q - .0118, .150 + j * .040, 2.408 + i * .032, 'pl#5a4410', lm=0) for i in range(8) for j in range(3)]; k.tube([(q, .575, 2.62), (q - .004, .47, 2.61), (q - .004, .43, 2.56), (q - .004, .40, 2.50), (q, .39, 2.40)], .020, 'pl#a9aca8', n=10)
        for z, h, c in ((2.45, .36, '3a5a34'), (2.52, .33, '5a7a3a'), (2.60, .30, '2a3a5a'), (2.70, .40, '4a4a4c')): k.box(q - .006, .16, z - .022, q - .001, h, z + .022, 'pl#' + c, r=.002, lm=0)
    # black stone with the steel sink set in: a wide basin and a narrow one
    a0, a1, b0, b1, bm = 6.715, 7.185, 2.078, 2.914, 2.594; F = cf + .03; k.panel((x0, .78, F), (1, 0, 0), (0, 0, -1), X - x0, F - Z, 'blackg', [(a0 - x0, 0, a1 - x0, F - b0)], lm=60); k.panel((sx - .03, .78, D.PIL[1]), (1, 0, 0), (0, 0, -1), X - sx + .03, D.PIL[1] - F, 'blackg', [(a0 - sx + .03, D.PIL[1] - b1, a1 - sx + .03, D.PIL[1] - F)], lm=60); k.box(x0, .745, cf + .01, sx - .03, .78, F, 'blackg', r=.004, skip='Yz', lm=20); k.box(sx - .03, .745, F, sx - .01, .78, D.PIL[1], 'blackg', r=.004, skip='YX', lm=20); k.box(x0, .745, Z, x0 + .02, .78, F, 'blackg', skip='YX', lm=20)
    k.box(sx - .036, .7455, F - .014, sx - .012, .7795, F + .014, 'blackg', lm=0)      # the two stones meet
    sink(k, a0, a1, b0, b1, bm)
    if ph not in ('n19', 'n23'): e, u, v = D.PIL[1], D.PIL[0], 4.388; k.box(sx - .03, .745, e, u, .78, v, 'blackg', skip='YXz', lm=20); k.panel((sx - .03, .78, v), (1, 0, 0), (0, 0, -1), u - sx + .03, v - e, 'blackg', lm=60); k.box(sx + .010, 0, e, u, yb, v - .006, 'joind', lm=20, skip='Xyz'); k.box(sx + .002, yb, e, u, yt, v - .006, KW, lm=20, skip='XyYz'); k.solid((sx - .03, 0, e), (u, 1.0, v))
    # gas hob
    k.box(6.735, .781, 3.245, 7.165, .789, 4.020, 'gloss', r=.003, lm=0)
    for z in (3.394, 3.860):
        with k.at(6.965, .789, z): k.lathe([(.055, 0), (.055, .014), (.035, .02), (.03, .024), (1e-4, .026)], 'mt#3a3a3c', 18); [k.tube([(.11 * math.cos(a), .0, .11 * math.sin(a)), (.11 * math.cos(a), .03, .11 * math.sin(a)), (.035 * math.cos(a), .036, .035 * math.sin(a))], .004, 'mt#1b1b1c', n=5) for a in np.arange(4) * 1.5708 + .4]
    for z in (3.580, 3.738): k.cyl((6.930, .789, z), (6.930, .794, z), .021, 'steelm', n=18); k.cyl((6.930, .794, z), (6.930, .812, z), .016, 'pl#c9ccca', n=16)
    # on the wall: a board along the top, another along the foot, the doors between
    uz = Z + .341; ux = X - .348; y0, y1 = 1.391, 2.194; ya, yc = y0 + .047, y1 - .062; xe = 5.335
    if ph == 'trong': k.box(4.62, 1.755, Z, xe - .022, 2.13, Z + .53, KW, r=.003, grain='x', lm=40); k.box(4.60, 2.13, Z, xe, 2.165, Z + .57, KW, r=.006, grain='x'); put(k, lambda: (kdoor(k, 4.63, xe - .03, 1.765, 2.12, 0, 'solid', 0)), 0, 0, Z + .53)
    k.box(xe - .022, y0, Z, xe, y1, uz, KW, r=.003, grain='y', lm=60); k.box(xe, ya, Z, ux, ya + .018, uz, KW, grain='x', lm=30); k.box(xe, yc - .018, Z, X, yc, uz, KW, grain='x', lm=30); k.box(xe, y0, Z + .004, X, y1, Z + .02, KW, grain='x', lm=30); k.panel((xe, ya + .018, Z + .0205), (1, 0, 0), (0, 1, 0), 5.985 - xe, yc - ya - .036, 'pl#d3d6d2', lm=30); [k.box(x - .010, ya, Z, x + .010, yc, uz, KW, grain='y', lm=30) for x in (5.990, 6.362, 6.606)]; k.box(6.372, 1.782, Z + .02, 6.596, 1.798, uz, KW, lm=0); k.box(xe, y1 - .016, Z, X, y1, uz, KW, grain='x', lm=30)
    with k.at(0, 0, uz):
        k.box(xe - .022, yc, 0, ux + .002, y1, .020, KW, r=.004, grain='x', lm=40); k.box(xe - .022, y0, 0, ux + .002, ya, .016, KW, r=.004, grain='x', lm=40); a, b, mid = xe - .020, 5.982, 5.668
        for u, v, h in ((a, mid - .001, 1), (mid + .001, b, -1)):                       # two glazed doors without an upright where they meet
            k.box(u, ya, 0, v, ya + .072, .018, KW, r=.003, grain='x', lm=0); k.box(u, yc - .058, 0, v, yc, .018, KW, r=.003, grain='x', lm=0); e = (u, u + .056) if h > 0 else (v - .056, v); k.box(e[0], ya + .072, 0, e[1], yc - .058, .018, KW, r=.003, grain='y', lm=0); u_, v_ = (u + .056, v) if h > 0 else (u, v - .056); k.quad((u_, ya + .072, .009), (v_, ya + .072, .009), (v_, yc - .058, .009), (u_, yc - .058, .009), 'glassd', lm=0, two=True); x = v - .10 if h > 0 else u + .10; k.tube([(x - .062, ya + .036, .018), (x - .052, ya + .036, .036), (x + .052, ya + .036, .036), (x + .062, ya + .036, .018)], .005, 'chrome', n=6)
        kdoor(k, 5.984, 6.362, ya, yc, 0, 'solid', 1, pm=pw); kdoor(k, 6.606, ux - .008, ya, yc, 0, 'solid', -1, pm=pw)
    k.box(xe + .004, 1.784, Z + .022, 5.978, 1.791, uz - .02, 'greenedge', lm=0); k.box(xe + .004, 1.784, uz - .0205, 5.978, 1.791, uz - .0200, 'pl#24413a', lm=0)
    if ph != 'trong':                                                                 # where the cupboard over the refrigerator was taken away its side has stayed raw
        q = xe - .0225; k.box(q - .0012, 1.755, Z + .008, q, 2.13, uz - .002, 'pa#8f6238' if ph != 'n23' else 'pa#c08a55', lm=20)
        if ph == 'n23': k.box(q - .0022, 1.785, Z + .030, q - .0011, 2.105, uz - .036, 'pa#8e5836', lm=20, grain='y')
    with k.at(ux, 0, 0, ry=-90):                                                    # its x runs along z
        zl, zs, zr, z3, z4, z5 = 2.050, 2.476, 2.913, 3.253, 3.656, 4.034; c0, d0 = 1.283, 1.335; m0, n0 = 1.379, 1.444; h0 = 1.537; top = yc
        [k.box(z, y, -.33, z + .02, top, 0, KW, grain='y', lm=30) for z, y in ((zl, c0), (zr - .02, c0), (z3 - .02, m0), (z5 - .002, h0))]; k.box(zl, d0, -.33, zr, d0 + .016, 0, KW, lm=30); k.box(zr, n0 - .016, -.33, z3, n0, 0, KW, lm=30); k.box(z3, h0, -.33, z5 + .018, h0 + .018, 0, KW, lm=30); k.box(zl, top - .016, -.33, z5 + .018, top, 0, KW, lm=30); k.box(zl, d0, -.326, zr, top, -.31, 'pl#dfe3e0', lm=20)
        k.box(2.03, yc, -.33, z5 + .020, y1, .020, KW, r=.004, grain='x', lm=40); k.box(zl, c0, -.33, zr, d0, .014, KW, r=.004, grain='x', lm=20); k.box(zr, m0, -.33, z3, n0, .014, KW, r=.004, grain='x', lm=20)
        kdoor(k, 2.066, zs, d0 + .002, yc, 0, 'glass', 1); kdoor(k, zs, zr, d0 + .002, yc, 0, 'glass', -1); kdoor(k, zr, z3, n0 + .002, yc, 0, 'solid', -1, pm=pw); kdoor(k, z3, z4, h0, yc, 0, 'solid', 1, pm=pw); kdoor(k, z4, z5 + .016, h0, yc, 0, 'solid', -1, pm=pw)
        for y in (1.385, 1.735):                                                      # wire racks for the dishes behind the glass
            for z in (-.28, -.05): k.cyl((zl + .02, y, z), (zr - .02, y, z), .004, 'chrome', n=6, caps=False)
            for i in range(27): k.cyl((zl + .035 + i * .030, y, -.28), (zl + .035 + i * .030, y, -.05), .002, 'chrome', n=4, caps=False)
            if y > 1.5 and ph == 'n23': [k.tube([(zl + .035 + i * .030, y, -.20), (zl + .035 + i * .030, y + .035, -.17), (zl + .035 + i * .030, y, -.14)], .0018, 'chrome', n=4, caps=False) for i in range(27)]
        hood(k)
    k.tube([(6.65, 2.19, Z + .16), (6.65, 2.30, Z + .16), (6.647, 2.38, Z + .152), (6.635, 2.430, Z + .130), (6.615, 2.458, Z + .085), (6.59, 2.466, Z)], .060, 'silver', n=14); [k.tube([(6.65 + .0625 * math.cos(a), y, Z + .16 + .0625 * math.sin(a)) for a in np.linspace(0, 6.283, 15)[:-1]], .003, 'silverd', n=4, closed=True) for y in np.arange(2.21, 2.33, .022)]
    k.solid((x0, 0, Z), (X, 1.0, F)); k.solid((sx - .03, 0, cf), (X, 1.0, D.PIL[1]))
def sink(k, a0, a1, b0, b1, bm):
    """a steel sink of two basins with a rolled rim, a tall bent tap swung over the wide one, a thin one beside it for drinking water"""
    r = .016; w = [(a0 + .024, b0 + .030, a1 - .092, bm - .012), (a0 + .024, bm + .012, a1 - .100, b1 - .034)]; y = .7835
    k.panel((a0, y, b1), (1, 0, 0), (0, 0, -1), a1 - a0, b1 - b0, 'steelm', [(p[0] - a0, b1 - p[3], p[2] - a0, b1 - p[1]) for p in w], lm=0); [k.box(*q, 'steelm', r=.002, lm=0) for q in ((a0 - .004, .779, b0 - .004, a0 + .003, .7855, b1 + .004), (a1 - .003, .779, b0 - .004, a1 + .004, .7855, b1 + .004), (a0, .779, b0 - .004, a1, .7855, b0 + .003), (a0, .779, b1 - .003, a1, .7855, b1 + .004))]
    for u0, v0, u1, v1 in w:
        q = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; e = .018; c = [(u0 + e, v0 + e), (u1 - e, v0 + e), (u1 - e, v1 - e), (u0 + e, v1 - e)]
        for i in range(4): j = (i + 1) % 4; k.quad((c[j][0], .625, c[j][1]), (c[i][0], .625, c[i][1]), (q[i][0], y, q[i][1]), (q[j][0], y, q[j][1]), 'steelm', lm=0, two=True)
        k.quad((c[3][0], .625, c[3][1]), (c[2][0], .625, c[2][1]), (c[1][0], .625, c[1][1]), (c[0][0], .625, c[0][1]), 'steelm', lm=0, two=True); x_, z_ = (u0 + u1) / 2, (v0 + v1) / 2; k.cyl((x_, .625, z_), (x_, .6275, z_), .036, 'silverd', n=18)
    x, z = 7.120, 2.572; R_, H = .096, 1.046; u = np.array([-.40, 0, -.917]); b_ = np.array([x, 0, z]); t = np.linspace(0, math.pi, 14); k.cyl((x, .78, z), (x, .835, z), .023, 'chrome', n=16); k.tube([(x, .83, z), (x, H, z)] + [tuple(b_ + u * R_ * (1 - math.cos(a)) + np.array([0, H + R_ * math.sin(a), 0])) for a in t[1:]] + [tuple(b_ + u * R_ * 2 + np.array([0, H - .012, 0]))], .0115, 'chrome', n=10); k.cyl((x, .856, z + .010), (x, .856, z + .062), .016, 'chrome', n=12); k.tube([(x, .862, z + .058), (x - .004, .905, z + .070)], .006, 'chrome', n=8)
    x, z = 7.150, 2.862; k.cyl((x, .78, z), (x, .800, z), .014, 'chrome', n=12); k.tube([(x, .79, z), (x, .905, z), (x - .004, .955, z - .022), (x - .012, .990, z - .052), (x - .020, 1.000, z - .082), (x - .028, .988, z - .108), (x - .032, .966, z - .120)], .0055, 'chrome', n=8); k.cyl((x, .838, z), (x, .838, z - .034), .008, 'chrome', n=10); k.box(x - .006, .834, z - .062, x + .006, .842, z - .030, 'chrome', r=.002, lm=0)
def hood(k):
    """the slim steel hood under the short doors: a sloping face with a black slatted grille high up and its buttons, a foot of steel, a visor of dark glass under it; one lamp (drawn along the cupboards' front, x along the wall, z out from the doors)"""
    a, b = 3.256, 3.956; P = [(-.33, 1.424), (.138, 1.424), (.146, 1.430), (.143, 1.444), (.072, 1.502), (.030, 1.534), (-.33, 1.534)]      # its section: out from the doors, up
    for (z0, y0), (z1, y1) in zip(P[1:], P[2:]): k.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), 'silver', lm=0, two=True)
    for x in (a, b): [k.quad((x, P[0][1], P[0][0]), (x, P[i][1], P[i][0]), (x, P[i + 1][1], P[i + 1][0]), (x, P[0][1], P[0][0]), 'silverd', lm=0, two=True) for i in range(1, len(P) - 1)]
    p, q = np.array([1.444, .143]), np.array([1.534, .030]); d = q - p; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); face = lambda x, v, o=0.: (x, *(p + d * v + n * o)); c = (a + b) / 2 - .004      # the sloping face: v from its foot up, o out of it
    w, v0, v1 = .186, .47, .87; m_, g_ = (v0 + v1) / 2, (v1 - v0) / 2; k.net(np.array([[face(c + s_ * (w - .030) + r * .030 * math.cos(t), m_ + g_ * r * math.sin(t), .002) for s_, t in [(1, t) for t in np.linspace(-1.571, 1.571, 9)] + [(-1, t) for t in np.linspace(1.571, 4.712, 9)] + [(1, -1.571)]] for r in (1., .001)]), 'pl#141517', lm=0, two=True)
    for i in range(30): x = c - .150 + i * .0104; k.quad(face(x, .70, .0024), face(x + .0040, .70, .0024), face(x + .0040, .82, .0024), face(x, .82, .0024), 'pl#5d6164', lm=0, two=True)
    [k.cyl(face(c + s_, .57, .002), face(c + s_, .57, .008), .0065, 'pl#8d9193', n=10) for s_ in (-.030, .006, .062)]; k.quad(face(b - .125, .62, .001), face(b - .085, .62, .001), face(b - .085, .78, .001), face(b - .125, .78, .001), 'pl#e6e6e0', lm=0, two=True)
    k.box(a + .038, 1.374, .118, b - .010, 1.424, .124, 'gl#4d5c58', lm=0); k.box(a + .038, 1.368, .114, b - .010, 1.376, .130, 'steelm', r=.002, lm=0); [k.box(x, 1.372, -.05, x + .006, 1.424, .124, 'pl#1b1c1d', lm=0) for x in (a + .036, b - .014)]
    k.quad((a, 1.4235, .138), (a, 1.4235, -.33), (b, 1.4235, -.33), (b, 1.4235, .138), 'silverd', lm=0, two=True)
    for z in (3.32, 3.62): k.box(z, 1.4215, -.20, z + .27, 1.4232, .08, 'pl#6f7476', lm=0)
    k.box(3.69, 1.4205, .02, 3.81, 1.4232, .09, 'hoodl', lm=0); k.lamp('hood', 1, (3.69, 1.419, .02), (.12, 0, 0), (0, 0, .07))
def bar(k, ph):
    """the bar: a bend of slatted wood under black stone, a round post, a wooden canopy of the same outline, a hanging rack, a glazed case against the pillar"""
    P = BAR; q = [(6.779 if x > 6.7 else x, z) for x, z in grow(P, -.045)]; (xa, za), (xb, zb) = q[0], q[1]; zi = lambda x: za + (zb - za) * (x - xa) / (xb - xa); x0 = 5.340; hol = [q[0], (x0, zi(x0)), (x0, 4.715), (6.779, 4.715)] + q[2:]      # (towards the kitchen: low cupboards, an open niche over them under the stone)
    k.extrude(q, 0, .700, 'bard', lm=50, top=True); k.extrude(hol, .700, .845, 'bard', lm=40, top=False); k.extrude(q, .845, .90, 'bard', lm=50, top=False, bottom=True); k.extrude(grow(P, .0), .90, .94, 'blackg', lm=60, bottom=True)
    L = math.hypot(6.779 - x0, zb - zi(x0)) - .004; w = L / 4
    with k.at(6.777, 0, zb, ry=180 - math.degrees(math.atan2(zb - za, xb - xa))):
        for j in range(4):                                                            # plain boards with small dark bows
            u, v = j * w + .0025, (j + 1) * w - .0025; k.box(u, .085, 0, v, .690, .018, 'cabw', r=.004, grain='y', lm=50); x = v - .035 if j % 2 == 0 else u + .035; k.tube([(x, .505, .018), (x, .515, .036), (x, .555, .042), (x, .595, .036), (x, .605, .018)], .005, 'mt#3b2f2a', n=6)
    # a broom in the gap by the pillar (10/3/2015)
    k.cyl((6.700, .42, 4.430), (6.735, 1.045, 4.432), .0125, 'pa#c39a5c', n=9); k.cyl((6.717, .72, 4.431), (6.7335, 1.012, 4.432), .0135, 'pl#1f9a72', n=9, caps=False)
    with k.at(6.690, .0, 4.430, rz=-3): k.sheet(lambda u, v: np.array([np.interp(v, [0, .35, 1], [.060, .050, .014]) * np.cos(-u * 6.2832) * (1 + .10 * np.sin(u * 63)), .03 + .42 * v, np.interp(v, [0, .35, 1], [.022, .020, .013]) * np.sin(-u * 6.2832)]), 24, 5, 'pa#c8b27a', lm=0, two=True)
    def slats(p0, p1, rows, lo, hi, out=.026):
        d = p1 - p0; L = np.linalg.norm(d); d /= L; a = math.degrees(math.atan2(-d[1], d[0]))
        with k.at(p0[0], 0, p0[1], ry=a):
            for y, h in zip(rows, hi if isinstance(hi, (list, tuple)) else [hi] * len(rows)): k.box(lo, y, 0, h or L, y + .046, out, 'barw', r=.004, grain='x', lm=30)
    R_ = [.094 + i * .0943 for i in range(8)]; a0, b0 = np.array([4.452, 4.346]), np.array([5.212, 4.825]); slats(a0, b0, R_, .012, [.54, .53, .51, .50, .49, .54, .44, .42]); slats(a0, b0, R_, .688, 0); slats(b0, np.array([6.735, 4.825]), R_, .0, 0)
    k.cyl((4.64, .94, 4.235), (4.64, 2.086, 4.235), .024, 'barw', n=18, lm=40); k.extrude(CANOPY, 2.085, 2.146, 'barw', lm=50, bottom=True)
    # the rack: two bent rails one over the other, a wire running to and fro between them, rungs across the lower one; hung on two rods
    r0 = [(5.10, 4.05), (5.05, 4.13), (5.12, 4.23), (5.69, 4.70), (6.38, 4.735), (6.47, 4.66), (6.40, 4.52), (5.80, 4.46), (5.26, 4.07), (5.16, 4.03)]; lo_, hi_ = 1.830, 1.905
    for y in (lo_, hi_): k.tube([(x, y, z) for x, z in r0], .008, 'chrome', n=8, closed=True)
    F_, B_ = np.array([(5.12, 4.23), (5.69, 4.70), (6.38, 4.735)]), np.array([(5.26, 4.07), (5.80, 4.46), (6.40, 4.52)]); along = lambda L, t: np.array([np.interp(t, [0, .5, 1], L[:, j]) for j in (0, 1)])
    for i in range(22): a, b = along(F_, i / 21), along(B_, i / 21); k.cyl((a[0], lo_, a[1]), (b[0], lo_, b[1]), .0025, 'chrome', n=5, caps=False)
    for L in (F_, B_): k.tube([(*along(L, i / 28)[[0]], (lo_, hi_)[i % 2], *along(L, i / 28)[[1]]) for i in range(29)], .002, 'chrome', n=4)
    for x, z in ((5.05 + .10, 4.23), (6.05, 4.67)): k.cyl((x, hi_, z), (x, 2.085, z), .010, 'chrome', n=10); k.cyl((x, 2.070, z), (x, 2.085, z), .026, 'chrome', n=14); k.cyl((x - .02, hi_, z + .05), (x + .02, hi_, z - .13), .006, 'chrome', n=6)
    # the case
    x0, x1, z0, z1, y0, y1 = 6.45, 6.775, 4.462, 4.82, .94, 2.085; w = .040; k.tube([(x0 - .001, 1.34, z0 + .02), (x0 - .026, 1.36, z0 + .02), (x0 - .026, 1.48, z0 + .02), (x0 - .001, 1.50, z0 + .02)], .005, 'chrome', n=6)
    for x in (x0, x1 - w):
        for z in (z0, z1 - w): k.box(x, y0, z, x + w, y1, z + w, 'barw', r=.003, grain='y', lm=30)
    for y in (y0, y1 - w): k.box(x0, y, z0, x1, y + w, z1, 'barw', r=.003, grain='z', lm=30)
    [k.box(x0 + .02, y, z0 + .02, x1 - .02, y + .008, z1 - .02, 'greenedge', lm=0) for y in (1.36, 1.78)]; k.quad((x0 + .015, y0 + w, z0 + w), (x0 + .015, y0 + w, z1 - w), (x0 + .015, y1 - w, z1 - w), (x0 + .015, y1 - w, z0 + w), 'glassd', lm=0, two=True); k.quad((x0 + w, y0 + w, z1 - .015), (x1 - w, y0 + w, z1 - .015), (x1 - w, y1 - w, z1 - .015), (x0 + w, y1 - w, z1 - .015), 'glassd', lm=0, two=True); k.quad((x1 - .003, y0, z0), (x1 - .003, y0, z1), (x1 - .003, y1, z1), (x1 - .003, y1, z0), 'joind', lm=20, two=True)
    k.solid((4.46, 0, 4.02), (5.25, 1.0, 4.62)); k.solid((5.0, 0, 4.37), (6.78, 1.0, 4.88))
def fridge(k, ph):
    """the silver one with six doors, 1.74 high: the same on 4/7/2014 and on 25/9/2016; whether it still stood there after 1/2017 no picture tells; gone by 12/2/2023"""
    if ph in ('trong', 'n23'): return
    x0, z0, w, h, Z = 4.44, D.WCZ + .09, .71, 1.74, 2.530; f = .055; k.box(x0, .02, z0, x0 + w, h, Z, 'pl#a9aea9', r=.006, lm=60); k.box(x0 + .02, 0, z0 + .05, x0 + w - .02, .03, Z - .02, 'black', lm=0)
    g = lambda a, b, c, e: k.box(x0 + a, b, Z + .004, x0 + c, e, Z + f, 'silver', r=.012, lm=60)
    g(0, .945, .362, h); g(.420, .945, w, h); g(0, .70, .33, .915); g(.336, .70, w, .915); g(0, .40, w, .692); g(0, .05, w, .392); k.box(x0 + .358, .96, Z + f - .010, x0 + .424, h - .012, Z + f - .002, 'pl#2a2f31', r=.003, lm=0); [k.box(x0 + .01, y, Z + f - .006, x0 + w - .01, y + .02, Z + f + .012, 'silverd', r=.006, lm=0) for y in (.920, .672, .372)]; k.box(x0 + .386, 1.23, Z + f - .002, x0 + .394, 1.24, Z + f, 'pl#3ad08a', lm=0); k.solid((x0, 0, z0), (x0 + w, h, Z + f))
    if ph == 'n16':                                                                   # three small magnets
        for x, y, w_, h_, c in ((.215, 1.545, .060, .040, 'd8b98a'), (.225, 1.445, .062, .052, '7a3a2c'), (.560, 1.525, .050, .038, 'd9c08c')): k.box(x0 + x - w_ / 2, y - h_ / 2, Z + f, x0 + x + w_ / 2, y + h_ / 2, Z + f + .004, 'pa#' + c, r=.001, lm=0)
def pot(k, r, h, c='steelm', lid=True):
    k.lathe([(r * .92, 0), (r, .01), (r, h), (r * 1.03, h + .003), (r * 1.03, h + .006), (r * .97, h + .004)], c, 24); [k.tube([(s * r, h * .75, -.03), (s * (r + .035), h * .8, -.025), (s * (r + .035), h * .8, .025), (s * r, h * .75, .03)], .006, 'mt#9ab82a' if lid == 2 else 'mt#1c1c1e', n=6) for s in (-1, 1)]
    if lid: k.lathe([(r, h + .004), (r * .8, h + .02), (r * .3, h + .032), (1e-4, h + .034)], c, 24); k.lathe([(.008, h + .034), (.018, h + .05), (.016, h + .058), (1e-4, h + .06)], 'mt#9ab82a' if lid == 2 else 'mt#1c1c1e', 12)
def kettle(k): k.lathe([(.078, 0), (.08, .02), (.08, .055)], 'pl#141416', 26); k.lathe([(.08, .055), (.075, .19), (.07, .205)], 'steelm', 26); k.lathe([(.07, .205), (.06, .222), (.02, .228), (1e-4, .228)], 'pl#141416', 26); k.tube([(.07, .19, 0), (.12, .19, 0), (.125, .1, 0), (.08, .06, 0)], .011, 'pl#141416', n=8); k.box(-.095, .17, -.015, -.065, .2, .015, 'steelm', r=.004, lm=0)
def dishrack(k, ph):
    """the pink plastic rack by the corner: a rim, slats down to its tray, an arched foot at either end; plates on edge in it"""
    m = 'pl#e2829f'; a, b, h = .235, .155, .150; [k.box(*q, m, r=.004, lm=0) for q in ((-a, h - .016, -b, a, h, -b + .012), (-a, h - .016, b - .012, a, h, b), (-a, h - .016, -b, -a + .012, h, b), (a - .012, h - .016, -b, a, h, b), (-a + .02, .034, -b + .02, a - .02, .042, b - .02), (-a, 0, -b - .01, a + .01, .008, b + .01))]
    for i in range(15): x = -a + .022 + i * (2 * a - .044) / 14; [beam(k, (x, .040, s_ * (b - .022)), (x, h - .008, s_ * (b - .007)), .006, .004, m, up=(0, 0, 1), lm=0) for s_ in (-1, 1)]
    for i in range(9): z = -b + .024 + i * (2 * b - .048) / 8; [beam(k, (s_ * (a - .022), .040, z), (s_ * (a - .007), h - .008, z), .006, .004, m, up=(1, 0, 0), lm=0) for s_ in (-1, 1)]
    for s_ in (-1, 1): k.sheet(lambda u, v: np.array([s_ * (a - .015 + .010 * v) + 0 * u, .040 - (.040 - .034 * np.sin(math.pi * np.clip((u - .14) / .72, 0, 1)) ** .8) * v, (u - .5) * 2 * b]), 14, 2, m, lm=0, two=True)
    if ph != 'n16':
        for i, (r, c) in enumerate(((.078, 'eef0ee'), (.082, 'f2f0ea'), (.080, 'e8ecec'))): put(k, lambda: plate(k, r, c), -.165 + i * .024, .115, .02, rz=82)
        for i, (r, c) in enumerate(((.105, 'cdb3ac'), (.115, 'eef0f0'), (.118, 'dfe8ee'))): put(k, lambda: plate(k, r, c), .115 + i * .036, .145, .035, rz=84, ry=-24)
        put(k, lambda: k.lathe([(.040, 0), (.046, .008), (.050, .075), (.047, .075), (1e-4, .014)], 'gl#8a4a52', 20), -.02, .042, -.04)
    else:                                                                             # (25/9/2016: strainers, a wooden slice, a rice pot's bowl among them)
        for i, (r, c) in enumerate(((.085, '5d7f4a'), (.092, 'dfe4e2'), (.090, '8f9694'), (.088, 'd9dedd'))): put(k, lambda: plate(k, r, c), -.150 + i * .026, .125, .01, rz=80)
        put(k, lambda: k.lathe([(.050, 0), (.078, .030), (.086, .075), (.082, .075), (1e-4, .012)], 'gl#eeeee8', 26), .055, .110, .02, rx=62); put(k, lambda: k.lathe([(.030, 0), (.085, .028), (.092, .032), (.080, .030), (1e-4, .010)], 'steelm', 26), .125, .12, .06, rx=70, ry=-20)
        [k.cyl((x, .06, z), (x + dx, y, z - .02), .006, c, n=6) for x, z, dx, y, c in ((-.105, -.08, -.05, .36, 'pl#1b1b1c'), (-.085, -.10, .00, .33, 'pl#1b1b1c'), (.075, -.02, .012, .31, 'steelm'))]; k.box(-.012, .255, -.092, .056, .345, -.084, 'pa#6a3420', r=.02, lm=0); k.cyl((.022, .06, -.088), (.022, .26, -.088), .008, 'pa#6a3420', n=8)
def chops(k, ph):
    """what leaned in the corner behind the rack: boards and trays"""
    if ph != 'n16':                                                                   # a light board on the back wall; on the other a white one and a green tray before it
        with k.at(6.675, .780, D.WCZ + .075, rx=-8): k.extrude([(-.085, 0), (.085, 0), (.085, -.018), (-.085, -.018)], 0, .30, 'pine', lm=0); k.extrude([(-.085, 0), (.085, 0), (.085, -.018), (-.085, -.018)], .30, .335, 'pine', lm=0)
        with k.at(7.225, .782, 1.952, ry=-90, rx=-8): k.box(-.180, 0, -.020, .175, .315, -.006, 'pl#dfe4dc', r=.030, lm=0); k.box(-.150, .005, -.002, .165, .270, .014, 'pl#8ac43a', r=.026, lm=0); k.box(-.115, .035, .0142, .130, .240, .0150, 'pl#7ab52c', lm=0)
    else:                                                                             # a round pale-green one and a white, a round brown one beside them
        with k.at(7.150, .782, 1.905, ry=-62, rx=-9): k.cyl((0, .158, -.006), (0, .158, .008), .158, 'pl#b9bf62', n=40); k.box(-.060, 0, -.024, .185, .290, -.012, 'pl#dfe2d6', r=.020, lm=0)
        with k.at(7.010, .782, 1.860, ry=-38, rx=-10): k.cyl((0, .128, -.006), (0, .128, .008), .128, 'pa#5a2f1e', n=36)
def kitchenware(k, ph):
    """what stood about, from the photographs of each time"""
    X, Z = D.HALL[2], D.WCZ
    if ph in ('trong', 'n23'): return
    # behind the corner's glass: plates and bowls in the wire racks
    with k.at(X - .348, 0, 0, ry=-90):
        if ph != 'n16':
            k.box(2.16, 1.742, -.29, 2.52, 1.790, -.05, 'pl#eef0f0', r=.012, lm=0); k.box(2.20, 1.790, -.27, 2.32, 1.90, -.08, 'pl#d5d9de', r=.010, lm=0); [put(k, lambda: plate(k, .095, 'f0f0ec'), 2.60 + i * .036, 1.84, -.16, rz=84) for i in range(3)]; put(k, lambda: bowl(k, .065, .06), 2.80, 1.745, -.16)
            [put(k, lambda: plate(k, .11, 'eeeeea'), 2.20, 1.392 + i * .012, -.16) for i in range(3)]; [put(k, lambda: plate(k, .10, 'e8eaea'), 2.36 + i * .034, 1.49, -.17, rz=82) for i in range(3)]; [put(k, lambda: plate(k, .105, c), 2.60 + i * .040, 1.495, -.16, rz=78) for i, c in enumerate(('dfe8f2', '3a62b0', '1f2226', 'cdb893'))]
        else:
            put(k, lambda: k.lathe([(.045, 0), (.090, .045), (.100, .075), (.096, .075), (1e-4, .012)], 'gl#f0f1ee', 26), 2.24, 1.80, -.16, rz=52); put(k, lambda: k.lathe([(.055, 0), (.110, .050), (.122, .085), (.118, .085), (1e-4, .012)], 'gl#f0f1ee', 28), 2.40, 1.83, -.17, rz=58); put(k, lambda: k.lathe([(.055, 0), (.120, .050), (.132, .080), (.128, .080), (1e-4, .012)], 'gl#e8ece8', 28), 2.60, 1.84, -.16, rz=64)
            put(k, lambda: plate(k, .105, '9db43a'), 2.70, 1.86, -.21, rz=76); [put(k, lambda: plate(k, .100, c), 2.745 + i * .026, 1.835, -.15, rz=76) for i, c in enumerate(('b9b48c', '2a2c2e', 'd9d6c4', '3a3c3e'))]
            [put(k, lambda: bowl(k, .032, .03), 2.17 + i * .065, 1.392, -.12) for i in range(2)]; put(k, lambda: k.lathe([(.05, 0), (.095, .035), (.105, .06), (.10, .06), (1e-4, .012)], 'gl#eceeea', 26), 2.36, 1.47, -.17, rz=62); [put(k, lambda: plate(k, .105, 'eceeec'), 2.58 + i * .040, 1.495, -.16, rz=78) for i in range(6)]
    # behind the sliding panes of the other: glasses on the shelf, a cup, a box; in the open niche a canister, a jar
    q = 1.7915
    for i in range(6 if ph != 'n16' else 7): h = (.095, .11, .10, .12, .09, .10, .11)[i]; put(k, lambda: (k.lathe([(.026, 0), (.031, h), (.029, h), (.024, .008), (1e-4, .008)], 'cup', 12)), 5.42 + i * .062, q, Z + .20 + .05 * (i % 2))
    if ph != 'n16': k.box(5.755, q, Z + .15, 5.905, q + .085, Z + .27, 'pl#3a54b8', r=.006, lm=0); put(k, lambda: k.lathe([(.045, 0), (.068, .012), (.070, .030), (.052, .046), (.030, .075), (.034, .082), (1e-4, .084)], 'gl#2f8a5c', 24), 5.80, ya_(), Z + .20); k.box(6.390, 1.799, Z + .12, 6.470, 1.965, Z + .30, 'pl#a3b3e0', r=.010, lm=0); put(k, lambda: (jar(k, .10, .034, 'e8e4da', '2f3fb8')), 6.42, ya_(), Z + .27); k.box(6.445, ya_(), Z + .23, 6.520, ya_() + .055, Z + .31, 'pa#efeae6', r=.012, lm=0)
    else:
        put(k, lambda: k.lathe([(.030, 0), (.034, .02), (.030, .060), (.024, .105), (.028, .112), (1e-4, .112)], 'gl#7f97c8', 16), 5.44, q, Z + .27); put(k, lambda: cup(k, .040, .088, 'ddd8c6'), 5.905, q, Z + .24); [put(k, lambda: k.lathe([(.030, 0), (.036, .10), (.034, .10), (.028, .008), (1e-4, .008)], 'cup', 12), x, ya_(), Z + .20) for x in (5.84, 5.91)]
        k.box(6.425, 1.799, Z + .16, 6.560, 1.985, Z + .29, 'cup', r=.010, lm=0); k.box(6.432, 1.802, Z + .165, 6.553, 1.940, Z + .285, 'pl#c4c8cc', r=.008, lm=0); put(k, lambda: jar(k, .105, .034, 'a8a294', 'c8281e'), 6.535, ya_(), Z + .27)
        put(k, lambda: (k.cyl((0, 0, 0), (.020, -.075, .004), .005, 'pa#c79a3a', n=6), k.box(.004, -.125, -.004, .040, -.070, .006, 'pa#c79a3a', r=.008, lm=0), k.box(.010, -.235, -.006, .046, -.128, .008, 'pa#7a2a1c', r=.010, lm=0)), 6.395, 1.545, Z + .362)      # a small wooden thing hung at the niche's edge
        k.box(5.36, 2.196, Z + .06, 5.60, 2.40, Z + .26, 'pl#17181a', r=.006, lm=0)      # a black box on top
    # the microwave and what lay on it
    with k.at(5.63, .78, Z + .325):
        k.box(-.235, .012, -.18, .235, .285, .165, 'pl#bdb9b0', r=.008, lm=40); k.box(-.232, .018, .165, .105, .280, .182, 'pl#a9a59c', r=.006, lm=0); k.box(-.200, .045, .182, .070, .250, .1835, 'gloss', lm=0); k.box(.108, .018, .165, .232, .280, .180, 'pl#b9b5aa', r=.004, lm=0); k.box(.122, .225, .180, .218, .262, .1812, 'pl#1c1d1c', lm=0); [k.box(.126 + i * .032, .205 - j * .026, .180, .150 + i * .032, .222 - j * .026, .1814, 'pl#3c3b38', lm=0) for i in range(3) for j in range(4)]; k.box(.122, .040, .180, .218, .092, .1812, 'pl#8f8b80', lm=0)
        if ph != 'n16':                                                              # (4/7/2014: a wrapper, a small wooden pot, a black ladle at its side)
            put(k, lambda: k.sheet(lambda u, v: np.array([(u - .5) * .26, .010 + .075 * np.abs(np.sin(u * 4.1 + v * 2.2)) * np.sin(math.pi * v) ** .6 + .055 * u * v, (.5 - v) * .20]), 12, 8, 'pl#e6e8ec', lm=0, two=True), -.08, .285, .02); put(k, lambda: k.lathe([(.034, 0), (.044, .02), (.046, .085), (.040, .085), (1e-4, .02)], 'pa#7a4a2c', 18), .130, .285, -.06); put(k, lambda: (k.cyl((0, 0, 0), (.02, .22, 0), .006, 'pl#19191a', n=6), k.ball(.028, .245, 0, .034, 'mt#26282a', 12, 8, sy=.7)), .262, .055, -.10)
        else: k.box(-.18, .285, -.13, .19, .298, .13, 'pl#cfd2cf', r=.004, lm=0); [put(k, lambda: k.lathe([(.055, 0), (.105, .018), (.125, .026), (.122, .029), (.10, .021), (1e-4, .008)], 'gl#eef0ee', 28), x, .298 + i * .021, z, rz=r) for i, (x, z, r) in enumerate(((.02, .0, 0), (.04, .01, 3), (.05, -.01, -4), (.06, .02, 5)))]
    with k.at(6.715, .782, Z + .235, ry=-9): dishrack(k, ph)
    chops(k, ph)
    if ph in ('moi', 'he14'):                                                         # pots and a tub on the counter
        with k.at(6.205, .78, Z + .330, ry=20): pot(k, .125, .095, 'steelm', False)
        with k.at(6.375, .78, Z + .545, ry=64): k.lathe([(.078, 0), (.085, .01), (.085, .066), (.090, .072), (.080, .070), (1e-4, .02)], 'gl#c9c8c6', 24); k.lathe([(.086, .073), (.070, .090), (.028, .100), (1e-4, .101)], 'gl#c9c8c6', 24); k.lathe([(.010, .100), (.018, .116), (.014, .124), (1e-4, .126)], 'mt#1c1c1e', 12); k.tube([(.08, .055, 0), (.14, .062, 0), (.19, .066, 0)], .010, 'pl#1c1c1e', n=8)
        with k.at(5.900, .784, Z + .560, ry=8): k.lathe([(.080, 0), (.094, .006), (.104, .072), (.109, .076), (.100, .075), (.090, .012), (1e-4, .010)], 'pl#a9d6d8', 26)
        with k.at(5.985, .780, Z + .560, ry=6): k.box(-.105, 0, -.070, .130, .006, .055, 'pl#3fae86', r=.003, lm=0)
        k.sheet(lambda u, v: np.array([7.063 - .012 * np.sin(v * 5) - .02 * np.abs(u - .5), 1.150 - .215 * v, 2.590 + (.030 + .055 * np.sin(v * 2.9)) * (u - .5) * 1.6 + .010 * np.sin(v * 9 + u * 4)]), 8, 12, 'cl#8a5f42', lm=0, two=True)      # a cloth over the tap
        with k.at(6.94, .781, 3.055, ry=30): k.lathe([(.075, 0), (.115, .030), (.122, .075), (.118, .075), (1e-4, .012)], 'gl#b9b9b6', 26); k.lathe([(.120, .076), (.080, .096), (.02, .104), (1e-4, .104)], 'cup', 24); k.tube([(-.028, .102, 0), (-.026, .130, 0), (.026, .130, 0), (.028, .102, 0)], .004, 'chrome', n=6)
        with k.at(6.965, .815, 3.394): pot(k, .108, .092, 'steelm', False)
        with k.at(6.965, .815, 3.860): k.lathe([(.08, 0), (.115, .02), (.130, .05), (.125, .05), (.11, .022), (1e-4, .012)], 'mt#26201f', 24); k.tube([(-.13, .045, 0), (-.30, .06, 0)], .010, 'pl#1c1c1e', n=8)
        with k.at(6.80, .782, 3.045): k.lathe([(.05, 0), (.095, .012), (.125, .024), (.121, .027), (.09, .015), (1e-4, .008)], 'gl#f1f0ea', 30)
    if ph == 'n16':                                                                   # (25/9/2016)
        for i in range(2): put(k, lambda: k.lathe([(.052, 0), (.086, .030), (.100, .062), (.096, .062), (.080, .030), (1e-4, .012)], 'gl#eceeea', 28), 5.865, .780 + i * .030, Z + .575)
        with k.at(6.195, .781, Z + .470, ry=-25): k.lathe([(.095, 0), (.125, .020), (.140, .060), (.135, .060), (.118, .022), (1e-4, .012)], 'mt#1a1b1c', 26); k.tube([(.13, .052, 0), (.29, .075, 0)], .011, 'pl#141416', n=8)
        for x, z, h, r, c, cap in ((7.226, 2.190, .085, .029, '3a2c18', '17171a'), (7.226, 2.290, .110, .026, 'e6e7e2', 'eef0ee')): put(k, lambda: (k.lathe([(r * .92, 0), (r, .008), (r, h * .82), (r * .45, h * .96), (r * .45, h), (1e-4, h)], 'pl#' + c, 18), k.cyl((0, h, 0), (0, h + .022, 0), .006, 'pl#' + cap, n=8), k.box(-.030, h + .020, -.006, .008, h + .030, .006, 'pl#' + cap, r=.003, lm=0)), x, .782, z)
        put(k, lambda: (k.lathe([(.032, 0), (.034, .02), (.031, .10), (.033, .19), (.012, .235), (.012, .25), (1e-4, .25)], 'pl#3f9a34', 20), k.cyl((0, .035, 0), (0, .135, 0), .0338, 'pl#d8d84a', n=20, caps=False), k.cyl((0, .25, 0), (0, .285, 0), .012, 'pl#2f7a2a', n=10)), 7.226, .782, 2.412); put(k, lambda: k.lathe([(.028, 0), (.036, .095), (.034, .095), (.028, .010), (1e-4, .010)], 'cup', 16), 7.226, .782, 2.590)
        with k.at(6.720, .782, 3.020, ry=8): k.box(-.10, 0, -.065, .10, .012, .065, 'pine', r=.003, lm=0); k.lathe([(.018, .012), (.036, .030), (.034, .050), (1e-4, .058)], 'mt#b01c18', 16)
        with k.at(6.965, .815, 3.394): pot(k, .10, .09, 'steelm', True)
    if ph == 'n19':
        with k.at(6.965, .815, 3.394): pot(k, .10, .09, 'steelm', True)
        with k.at(6.35, .78, 1.98): kettle(k)
        return
    for x, z, h, r, c, cap, lab in ((6.700, 4.180, .262, .031, '8a4a1c', 'e8c22a', 'c8402a'), (6.690, 4.258, .250, .025, '3a1410', 'c8242a', 'c02a26'), (6.700, 4.330, .205, .026, 'd8dc8a', 'e2e23a', 'd9dc4a')): put(k, lambda: bottle(k, h, r, c, cap, label=lab), x, .78, z)      # three bottles on the narrow end of the stone (10/3/2015)
    with k.at(6.93, 1.455, 4.045, rz=90): k.lathe([(1e-4, 0), (.095, .004), (.112, .030), (.108, .030), (.090, .010), (1e-4, .008)], 'mt#141415', 28); k.tube([(-.095, .020, .03), (-.17, .018, .07), (-.205, .016, .09)], .011, 'pa#6a4630', n=8)      # a frying pan hung beside the hood
    # the vase of pink flowers on the refrigerator
    with k.at(4.78, 1.74, 2.17): k.lathe([(.040, 0), (.046, .01), (.034, .05), (.030, .10), (.040, .16), (.062, .215), (.058, .216), (.036, .16), (1e-4, .10)], 'gl#2e1a1c', 22); flowers(k, ['e0586c', 'ea7f8e', 'd24a62', 'f09aa2'], n=46, h=.24, sp=.215, y=.19, seed=3, r=.024, leaf='3f6a34')
    if ph in ('moi', 'he14'): barthings14(k, ph)
    else: barthings16(k)
    # glasses hung under the rack, a flask in the case
    for i, (x, z) in enumerate(((5.86, 4.60), (6.07, 4.63), (6.16, 4.56), (6.25, 4.64), (6.34, 4.57))):
        with k.at(x, 1.828, z, rx=180): k.lathe([(.034, 0), (.030, .003), (.005, .008), (.004, .080), (.020, .096), (.035, .125), (.037, .150), (.031, .190), (.029, .190), (.035, .150), (.033, .125), (.018, .098)], 'cup', 18); [k.tube([(r_ * math.cos(a), y, r_ * math.sin(a)) for a in np.linspace(0, 6.283, 17)[:-1]], .0011, 'pl#dfe8e8', n=4, closed=True) for r_, y in ((.034, .001), (.030, .190))]
    with k.at(6.63, 1.369, 4.62): k.lathe([(.040, 0), (.058, .012), (.060, .045), (.044, .070), (.016, .095), (.013, .150), (.017, .156), (1e-4, .156)], 'gl#12161a', 26)
    [put(k, lambda: k.lathe([(.024, 0), (.03, .09), (.028, .09), (.022, .008), (1e-4, .008)], 'cup', 12), 6.55 + .1 * (i % 2), y, 4.70 + .06 * (i // 2)) for i in range(4) for y in (1.369, 1.789)]
def ya_(): return 1.4562                                                              # the foot of the wall cupboards, inside
def barthings14(k, ph):
    """on the bar, an evening's cooking (4/7/2014); half a year before, the lasting part of it"""
    from nhhall import heap
    with k.at(5.545, .94, 4.655, ry=152): kettle(k)
    with k.at(6.13, .94, 4.755, ry=-4): k.box(-.20, 0, -.085, .20, .085, .085, 'pl#a9ada6', r=.010, lm=0); [k.box(-.192 + i * .024, .012, .0852, -.178 + i * .024, .074, .0860, 'pl#7f837c', lm=0) for i in range(16)]; k.box(-.175, .06, -.05, -.02, .115, .05, 'pa#8a6a58', r=.02, lm=0)
    with k.at(6.00, 1.045, 4.755, ry=-14, rx=-28): k.box(-.105, 0, -.004, .105, .150, .004, 'pa#eef1f4', r=.002, lm=0); k.quad((-.105, .045, .0045), (.105, .045, .0045), (.105, .150, .0045), (-.02, .150, .0045), 'pa#2a7ad0', lm=0)
    if ph == 'moi': return
    with k.at(5.93, .941, 4.625, ry=-10): heap(k, .36, .15, .085, 'pl#2a62c8', 66)      # a blue bag
    with k.at(6.225, .94, 4.625): bottle(k, .225, .031, 'cfe0e8', '2a5ab8', label='4a86c8', mat='cup')
    with k.at(6.31, .94, 4.70): bottle(k, .30, .026, 'c9b98a', 'b08a50', mat='cup')
    with k.at(4.885, .941, 4.395): k.lathe([(.045, 0), (.085, .022), (.122, .052), (.128, .062), (.120, .060), (.080, .026), (1e-4, .010)], 'gl#8fae1e', 30); [k.ball(.055 * math.cos(a), .030, .055 * math.sin(a), .024, 'gl#7f9a2a', 9, 6) for a in np.arange(5) * 1.26]
    with k.at(4.775, .941, 4.225): k.lathe([(.022, 0), (.036, .02), (.042, .055), (.039, .055), (.030, .016), (1e-4, .010)], 'gl#f1f0ea', 20); [k.ball(.016 * math.cos(a), .050, .016 * math.sin(a), .012, 'mt#6fae3a', 7, 5) for a in np.arange(3) * 2.1]
    with k.at(4.70, .941, 4.135, ry=-46): k.box(-.075, 0, -.010, .075, .018, .010, 'pl#c8202a', r=.004, lm=0)
    with k.at(5.10, .941, 4.50, ry=-32): put(k, lambda: heap(k, .17, .15, .075, 'pl#dfe5df', 60), -.10, 0, -.07); put(k, lambda: heap(k, .17, .11, .055, 'cl#a8452a', 61), -.02, 0, -.02); put(k, lambda: heap(k, .24, .13, .055, 'cl#dca184', 62), .14, 0, .00); [k.ball(.02 + i * .035, .018, .075 + .01 * (i % 2), .020, 'mt#b9b23a', 8, 6) for i in range(4)]
    with k.at(5.17, .941, 4.665, ry=-30): k.box(-.02, 0, -.006, .11, .008, .006, 'pl#2f9a3a', r=.003, lm=0); k.box(-.02, 0, .008, .10, .008, .020, 'pl#2f9a3a', r=.003, lm=0); k.box(-.13, .002, .004, -.02, .005, .012, 'steelm', lm=0)
    # a blue bag hung on the rack, a towel down the refrigerator's side, a white mat before the stone
    with k.at(5.09, 1.835, 4.12, ry=-40):                                              # (thin plastic, drawn in at its ears, heavy and broad at its foot)
        def bagged(u, v): a = -u * 2 * np.pi; r = np.interp(v, [0, .05, .14, .34, .66, .84, 1], [.020, .092, .118, .108, .088, .034, .022]); w = np.interp(v, [0, .2, .8, 1], [.02, .04, .15, .22]); return np.array([r * np.cos(a) * (1 + w * np.sin(u * 56.5 + v * 3) + .05 * np.sin(u * 19 + v * 9)), -.43 + .45 * v - .012 * np.cos(a) * (v < .3) + .004 * np.sin(u * 44), r * .80 * np.sin(a) * (1 + w * np.sin(u * 50.3 + 2 - v * 4) + .05 * np.sin(u * 25 + v * 8))])
        k.sheet(bagged, 60, 22, 'pl#4a90d2', lm=0, two=True)
    k.sheet(lambda u, v: np.array([5.158 + .010 * np.sin(v * 9 + u * 3) + .05 * (1 - v) ** 2, .62 + .46 * v - .03 * np.sin(u * 3.1), 2.575 - .19 * u * (.35 + .65 * (1 - v)) - .05 * v]), 16, 14, 'cl#e2dac4', lm=0, two=True)
    with k.at(4.88, 0, 3.19, ry=-4): k.box(-.225, .002, -.33, .225, .012, .33, 'cl#ece8dc', r=.003, lm=60)
def barthings16(k):
    """on the bar, 25/9/2016: the carved Di Lặc at its end, a flask, a kettle, tins, a white teapot, a wooden boat full of boxes"""
    with k.at(4.785, .94, 4.360, ry=-62): dilac(k, .675)
    with k.at(4.985, .94, 4.470): k.lathe([(.046, 0), (.050, .01), (.050, .10), (.040, .150), (.036, .175)], 'mt#8a5e48', 24); k.lathe([(.036, .175), (.034, .200), (.012, .210), (1e-4, .210)], 'pl#2a2422', 20); k.tube([(-.046, .150, 0), (-.085, .150, 0), (-.088, .06, 0), (-.050, .045, 0)], .008, 'pl#2a2422', n=8)
    with k.at(5.120, .94, 4.515, ry=150): k.cyl((0, 0, 0), (0, .070, 0), .068, 'pl#141416', n=28); k.cyl((0, .070, 0), (0, .215, 0), .066, 'steelm', n=28); k.lathe([(.067, .215), (.060, .232), (1e-4, .236)], 'pl#141416', 26); k.tube([(.064, .212, 0), (.108, .205, 0), (.112, .09, 0), (.070, .070, 0)], .011, 'pl#141416', n=8)
    with k.at(5.395, .94, 4.530): k.box(-.055, 0, -.050, .055, .170, .050, 'pl#19191b', r=.012, lm=0)
    with k.at(5.330, .94, 4.620, ry=200): k.lathe([(.046, 0), (.050, .008), (.050, .098), (.046, .098), (1e-4, .014)], 'gl#eef0ec', 24); k.tube([(.049, .080, 0), (.078, .078, 0), (.078, .030, 0), (.049, .026, 0)], .006, 'gl#eef0ec', n=8)
    with k.at(5.505, .94, 4.690): k.cyl((0, 0, 0), (0, .160, 0), .055, 'pl#2146a0', n=26); k.cyl((0, .035, 0), (0, .075, 0), .0555, 'pl#8fb0dc', n=26, caps=False); k.cyl((0, .160, 0), (0, .170, 0), .056, 'pl#dfe3e6', n=26); k.cyl((0, .170, 0), (0, .365, 0), .052, 'pl#8fb51e', n=26); k.cyl((0, .235, 0), (0, .300, 0), .0525, 'pl#d4e07a', n=26, caps=False); k.cyl((0, .365, 0), (0, .388, 0), .053, 'pl#c3d94a', n=26)
    with k.at(5.880, .94, 4.755): k.lathe([(.045, 0), (.066, .020), (.068, .070), (.050, .098), (.020, .106), (.012, .118), (1e-4, .122)], 'gl#eceee8', 26); k.tube([(.062, .045, 0), (.092, .070, 0), (.100, .100, 0)], [.013, .010, .007], 'gl#eceee8', n=8); k.tube([(-.064, .080, 0), (-.100, .078, 0), (-.100, .035, 0), (-.066, .030, 0)], .006, 'gl#eceee8', n=6)
    with k.at(6.215, .94, 4.745, ry=-3): k.sheet(lambda u, v: np.array([(u - .5) * .44 * (.80 + .20 * v), .012 + (.060 + .055 * np.abs(2 * u - 1) ** 2.2) * np.abs(2 * v - 1) ** 1.6, (.5 - v) * .17 * np.sqrt(np.clip(1 - .92 * (2 * u - 1) ** 2, 0, 1))]), 20, 10, 'pa#8a4f26', lm=0, two=True); [k.box(x - a, .05, z - b, x + a, .05 + h, z + b, 'pa#' + c, r=.003, lm=0) for x, z, a, b, h, c in ((-.085, 0, .055, .025, .125, 'dfe6e4'), (-.02, .012, .05, .020, .150, 'e8ecec'), (.045, -.010, .055, .022, .110, 'cfe0ea'), (.02, .035, .07, .010, .085, 'eceeea'))]; k.box(-.13, .150, -.03, .06, .185, .03, 'pa#5aa83a', r=.010, lm=0); k.box(-.09, .100, .0265, .03, .118, .0275, 'pa#2a5aa8', lm=0)
    # behind it, under the stone and on the floor of the kitchen (10/3/2015): bags and a box in the niche, a blue bin with its bag, a mop, basins, a can of oil
    from nhhall import heap
    with k.at(6.50, .702, 4.545, ry=8): heap(k, .34, .17, .125, 'pl#2a78cc', 71)
    with k.at(6.22, .702, 4.525, ry=-6): heap(k, .30, .16, .115, 'pl#e9ecee', 72)
    k.box(5.80, .702, 4.465, 6.02, .815, 4.590, 'pa#c3cc6a', r=.002, lm=0); k.quad((6.015, .708, 4.4645), (5.805, .708, 4.4645), (5.805, .775, 4.4645), (6.015, .775, 4.4645), 'pa#dfe3a8', lm=0)
    with k.at(6.455, 0, 4.185): k.lathe([(.088, 0), (.092, .006), (.122, .268), (.128, .272), (.124, .278), (.116, .270), (.086, .012), (1e-4, .010)], 'pl#3f7fd0', 28); k.sheet(lambda u, v: np.array([(.128 + .010 * np.sin(u * 44) * v) * np.cos(-u * 6.2832) * (1 + .10 * v), .272 + .012 * np.sin(u * 25) - .055 * v, (.128 + .010 * np.sin(u * 44) * v) * np.sin(-u * 6.2832) * (1 + .10 * v)]), 36, 3, 'pl#a9c4e4', lm=0, two=True)
    k.cyl((6.555, .06, 4.305), (6.600, .660, 4.330), .0105, 'pl#dfe3e6', n=10); k.cyl((6.598, .640, 4.329), (6.604, .715, 4.333), .013, 'pl#2f6fd0', n=10); k.tube([(6.604, .715, 4.300), (6.606, .748, 4.292), (6.608, .764, 4.333), (6.606, .748, 4.374), (6.604, .715, 4.366)], .007, 'pl#2f6fd0', n=6)
    with k.at(6.04, 0, 4.185): k.lathe([(.110, 0), (.150, .012), (.188, .105), (.196, .112), (.184, .108), (.108, .014), (1e-4, .012)], 'pl#2a55b8', 30); k.lathe([(.105, .070), (.150, .084), (.176, .168), (.186, .174), (.172, .170), (.145, .090), (1e-4, .086)], 'pl#e2476a', 30)
    with k.at(6.275, 0, 4.330): k.lathe([(.052, 0), (.060, .012), (.060, .175), (.030, .225), (.018, .235)], 'cup', 18); k.lathe([(.056, .012), (.056, .120), (1e-4, .121)], 'gl#d9a92a', 18); k.cyl((0, .235, 0), (0, .262, 0), .021, 'pl#2450b0', n=14)
    k.tube([(5.62, .944, 4.80), (5.70, .944, 4.84), (5.78, .944, 4.80), (5.74, .944, 4.75), (5.84, .944, 4.845), (5.92, .944, 4.83)], .0035, 'pl#17171a', n=5)
def tallcup(k, ph):
    """from 2017 in the bar's place: a cupboard from floor to ceiling against the pillar, used from both sides (film of 2/2023). Towards the kitchen a black counter under a row of three doors; towards the front door a niche over a white one; its plain end looks to the hall"""
    x0, z0, x1, z1 = D.TC; m = KW; H = D.H; mid = (z0 + z1) / 2; k.box(x0, 0, z0 + .012, x0 + .032, H, z1 - .012, 'tallw', r=.004, grain='y', lm=70); xi = x0 + .032; W = (x1 - xi) / 3; k.box(x0 - .010, H - .055, z0 - .012, x1, H, z1 + .012, m, r=.008, grain='x', lm=30)
    # the kitchen's side
    k.box(xi, .09, z0 + .02, x1, .745, mid, m, lm=30, skip='Xxz'); k.box(xi, 0, z0 + .05, x1, .09, mid, 'joind', lm=0, skip='Xx'); k.box(xi, .745, z0 - .012, x1, .78, mid, 'blackg', r=.004, lm=60); k.quad((x1, .78, mid - .004), (xi, .78, mid - .004), (xi, 1.355, mid - .004), (x1, 1.355, mid - .004), 'backglass', lm=40); k.quad((x1 - .003, .78, z0), (x1 - .003, .78, mid - .004), (x1 - .003, 1.330, mid - .004), (x1 - .003, 1.330, z0), 'backglass', lm=20, two=True); k.box(xi, 1.335, z0 + .02, x1, H - .055, mid, m, lm=30, skip='Xx'); k.box(xi, 1.318, z0 + .012, x1, 1.336, mid, m, r=.003, lm=20)
    with k.at(0, 0, z0 + .02, ry=180):
        for i in range(3):
            a, b = -(xi + (i + 1) * W), -(xi + i * W); kdoor(k, a, b, 1.345, H - .15, 0, 'solid', (-1, -1, 1)[i], m, low=1.475, pm='cabp', flush=True); kdoor(k, a, b, .62, .742, 0, 'flat', 0, m, flush=True); kdoor(k, a, b, .095, .615, 0, 'solid', (-1, 1, 1)[i], m, low=.515, pm='cabp', flush=True)
        k.box(-x1, H - .145, 0, -xi, H - .055, .014, m, r=.003, grain='x', lm=30)
    # the front door's side
    k.box(xi, .09, mid, x1, 1.075, z1 - .02, m, lm=30, skip='XxzY'); k.box(xi, 0, mid, x1, .09, z1 - .05, 'joind', lm=0, skip='Xx'); k.box(xi, 1.075, mid, x1, 1.115, z1 + .010, 'whitest', r=.004, lm=60); k.quad((xi, 1.115, mid + .004), (x1, 1.115, mid + .004), (x1, 1.955, mid + .004), (xi, 1.955, mid + .004), 'backglass', lm=40); k.box(xi, 1.135, mid + .006, x1, 1.150, mid + .012, 'black', lm=0); k.box(xi, 1.875, mid, x1, 1.955, z1 - .030, 'black', lm=0); k.box(xi, 1.955, mid, x1, H - .055, z1 - .02, m, lm=30, skip='Xx'); k.box(xi, 1.950, mid, x1, 1.990, z1 - .006, m, r=.004, grain='x', lm=20)
    with k.at(0, 0, z1 - .02):
        for i in range(3): a, b = xi + i * W, xi + (i + 1) * W; kdoor(k, a, b, 1.995, H - .06, 0, 'solid', -1 if i % 2 else 1, m, low=2.095, pm='cabp', flush=True); kdoor(k, a, b, .955, 1.070, 0, 'flat', 0, m, flush=True); kdoor(k, a, b, .095, .950, 0, 'solid', (1, 1, -1)[i], m, low=.845, pm='cabp', flush=True)
    k.solid((x0, 0, z0), (x1, 2.5, z1))
    if ph == 'n19': put(k, lambda: dilac(k, .60), 5.72, 1.115, z1 - .17); put(k, lambda: (vase(k, .26, .06, 'c8d4dc'), flowers(k, ['d84a5a', 'e87a8a'], n=12, h=.22, sp=.10, y=.22, seed=4, r=.024)), 6.42, 1.115, z1 - .17)
    # the carved stool at its end
    with k.at(5.06, 0, 4.36, ry=6): stooltop(k)
def stooltop(k, W=.34, Dp=.27, h=.30):
    """a low stool of red wood: a framed top over a cut apron, four short legs with a rail between them"""
    from nhjoin import sweep
    m = 'cabw'; a, b = W / 2, Dp / 2; k.box(-a, h - .020, -b, a, h, b, m, r=.006, grain='x', lm=40); k.box(-a + .012, h - .032, -b + .012, a - .012, h - .020, b - .012, m, r=.003, lm=0)
    for sx in (-1, 1):
        for sz in (-1, 1): sweep(k, [(sx * (a - .032), h - .032, sz * (b - .032)), (sx * (a - .030), h * .45, sz * (b - .030)), (sx * (a - .018), 0, sz * (b - .018))], [.032, .028, .026], [.032, .028, .026], m, c=.004)
    for s in (-1, 1): k.box(-a + .046, h - .066, s * (b - .034) - .006, a - .046, h - .032, s * (b - .034) + .006, m, r=.004, lm=0, grain='x'); k.box(s * (a - .034) - .006, h - .066, -b + .046, s * (a - .034) + .006, h - .032, b - .046, m, r=.004, lm=0, grain='z'); k.box(-a + .044, .09, s * (b - .026) - .007, a - .044, .108, s * (b - .026) + .007, m, r=.003, lm=0, grain='x'); k.box(s * (a - .026) - .007, .12, -b + .044, s * (a - .026) + .007, .138, b - .044, m, r=.003, lm=0, grain='z')
    k.solid((-a, 0, -b), (a, h, b))
def roundstool(k, R_=.29, h=.50, m='birch'):
    """a round stool of bent birch: a seat on four legs that turn in under it"""
    from nhjoin import sweep
    from nhjoin import board; board(k, [(R_ * math.cos(a), R_ * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)[:-1]], h - .026, h, m, r=.004, lm=60)
    for i in range(4): a = math.radians(45 + 90 * i); d = np.array([math.cos(a), math.sin(a)]); q = lambda r, y: (d[0] * r, y, d[1] * r); sweep(k, [q(R_ * .30, h - .037), q(R_ * .62, h - .037), q(R_ * .76, h - .044), q(R_ * .84, h - .066), q(R_ * .87, h - .10), q(R_ * .89, h * .5), q(R_ * .93, 0)], .050, .020, m, side=(-d[1], 0, d[0]), c=.003, lm=0)
    k.solid((-R_, 0, -R_), (R_, h, R_))
def lastkitchen(k):
    """what stood about on 12/2/2023: a ribbed plastic bowl, a cup stand under a purple cloth, soap, a caddy of scourers behind the sink, an orange cloth over its edge, the round stool with a folded blanket under it"""
    from nhhall import heap; Z = D.WCZ
    # two carrier bags in the tall cupboard's niche, white over blue
    for x, z, r, q in ((5.93, 4.71, 3, 1.), (5.585, 4.66, 62, .86)):
        with k.at(x, 1.142, z, ry=r): k.box(-.205 * q, 0, -.070, .205 * q, .10 * q, .070, 'pl#2c66b4', r=.010, lm=0); k.box(-.203 * q, .095 * q, -.066, .203 * q, .335 * q, .066, 'pl#eef0f3', r=.012, lm=0); [k.tube([(-.07 * q, .33 * q, sz * .06), (-.05 * q, .385 * q, sz * .062), (.05 * q, .385 * q, sz * .062), (.07 * q, .33 * q, sz * .06)], .005, 'pl#e4e7ea', n=6) for sz in (-1, 1)]
    with k.at(5.790, .78, 1.895): k.lathe([(.070, 0), (.076, .004), (.086, .018), (.138, .100), (.160, .140), (.172, .146), (.172, .152), (.162, .153), (.150, .146), (.082, .022), (1e-4, .012)], 'pl#dcd6ca', 40); [k.tube([(.0875 * math.cos(a), .022, .0875 * math.sin(a)), (.137 * math.cos(a), .098, .137 * math.sin(a)), (.156 * math.cos(a), .133, .156 * math.sin(a))], .0022, 'pl#cfc8ba', n=4, caps=False) for a in np.linspace(0, 2 * math.pi, 45)[:-1]]
    with k.at(6.960, .781, 1.872, ry=28):                                             # a steel stand for cups on a white dish, a cloth thrown over it
        k.box(-.105, 0, -.080, .105, .008, .080, 'pl#eef0f0', r=.004, lm=0); k.box(-.098, .008, -.073, .098, .013, .073, 'pl#e2e4e4', r=.002, lm=0); [k.tube([(-.082, .013, z), (-.070, .190, z), (.060, .200, z), (.074, .013, z)], .0035, 'chrome', n=6) for z in (-.045, .045)]; [k.cyl((-.078, y, -.045), (-.078, y, .045), .003, 'chrome', n=6) for y in (.06, .13)]
        k.sheet(lambda u, v: np.stack([np.interp(v, [0, .20, .30, .62, .72, 1], [-.112, -.098, -.074, .062, .088, .104]) + .006 * np.sin(u * 13 + v * 5), np.interp(v, [0, .20, .30, .62, .72, 1], [.085, .185, .207, .214, .180, .016]) + .008 * np.sin(u * 7 + v * 3) - .030 * np.abs(2 * u - 1) ** 3 * np.sin(math.pi * v), (.5 - u) * (.150 + .02 * np.sin(v * 6))], 0), 12, 26, 'cl#7c2f92', lm=0, two=True)
    with k.at(6.960, .781, 2.035): k.lathe([(.027, 0), (.030, .008), (.030, .095), (.016, .118), (.012, .122), (1e-4, .122)], 'cup', 20); k.cyl((0, .004, 0), (0, .048, 0), .0285, 'gl#d98f96', n=20); k.cyl((0, .122, 0), (0, .148, 0), .010, 'pl#f2f2ee', n=12); k.box(-.034, .148, -.008, .010, .160, .008, 'pl#f2f2ee', r=.004, lm=0)
    with k.at(7.235, .783, 2.289, ry=-86):                                            # the white caddy: slotted, a steel lid and scourers in it
        k.box(-.105, 0, -.036, .105, .006, .036, 'pl#eceeee', lm=0); [k.box(*q, 'pl#eceeee', r=.002, lm=0) for q in ((-.105, 0, .032, .105, .018, .036), (-.105, .064, .032, .105, .086, .036), (-.105, 0, -.036, .105, .086, -.032), (-.105, 0, -.036, -.100, .086, .036), (.100, 0, -.036, .105, .086, .036))]; [k.box(-.104 + i * .0230, .016, .032, -.093 + i * .0230, .066, .036, 'pl#eceeee', lm=0) for i in range(10)]; k.box(-.098, .008, -.030, .098, .060, .028, 'pl#2c2e30', lm=0)
        put(k, lambda: k.lathe([(1e-4, .030), (.030, .028), (.052, .010), (.056, 0), (.050, .004), (1e-4, .022)], 'steelm', 24), -.045, .092, .0, rz=24, rx=26); put(k, lambda: heap(k, .095, .062, .055, 'mt#5c5f62', 9), .048, .078, .0)
    # the cloth over the counter's edge before the sink: one end hangs square, the other to a point
    def cloth(u, v): y = np.interp(u, [0, .33, .40, .60, .80, 1], [.110, .100, .092, .150, .085, .020]); w = np.clip((v - .30) / .70, 0, 1); return np.array([np.where(v < .30, 6.700 - (v / .30) * .082, 6.6165 - .006 * np.sin(u * 15) * w), np.where(v < .30, .7905 + .004 * np.sin(u * 20), .7885 - y * w), 2.362 + .478 * u + .010 * np.sin(v * 5) * (u - .5)])
    k.sheet(cloth, 34, 14, 'pa#de6a58', two=True, lm=0)
    # by the drawers' side: a box of sockets under the wall cupboard, a red wire from it to the wall's
    k.box(5.300, 1.320, Z + .008, 5.440, 1.389, Z + .052, 'pl#e9e7de', r=.004, lm=0); [k.box(5.340 + a - .003, 1.355 + b - .004, Z + .052, 5.340 + a + .003, 1.355 + b + .004, Z + .0524, 'dark', lm=0) for a in (-.012, .008) for b in (-.016, .016)]; k.tube([(5.302, 1.372, Z + .022), (5.22, 1.362, Z + .014), (5.10, 1.352, Z + .012), (4.99, 1.351, Z + .012), (4.952, 1.350, Z + .012)], .0025, 'pl#b8322a', n=5)
    with k.at(4.885, 0, 2.165): roundstool(k)
    put(k, lambda: (heap(k, .45, .30, .085, 'cl#b0aca0', 44), put(k, lambda: heap(k, .40, .26, .060, 'cl#a5a197', 45), .02, .052, -.01)), 4.880, 0, 2.060, ry=8)
    with k.at(4.93, .002, 4.78, ry=20): k.box(-.10, 0, -.07, .10, .008, .07, 'pa#f0eee6', lm=0); k.box(-.085, .008, -.055, .09, .013, .06, 'pa#e6e4dc', lm=0)
    put(k, lambda: k.lathe([(.040, 0), (.052, .004), (.050, .012), (1e-4, .014)], 'gl#1d1a18', 24), 5.09, .300, 4.38); put(k, lambda: k.box(-.045, 0, -.022, .045, .010, .022, 'pl#7a2a26', r=.003, lm=0), 5.60, .781, 4.30, ry=20)      # a small dark dish on the carved stool, a red thing on the black counter
def kitchen(k, ph):
    cabinets(k, ph); fridge(k, ph); tallcup(k, ph) if ph in ('n19', 'n23') else bar(k, ph)
    kitchenware(k, ph); ph == 'n23' and lastkitchen(k)