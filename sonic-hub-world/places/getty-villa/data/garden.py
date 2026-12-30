"""The garden: paths, hedges, beds, the drained pool, arbours, benches, bronzes."""
import numpy as np, math
from plan import *
from villa import flat, under, U_
import plants as V, bronze
from sdf import put
M2 = lambda P: [(-x, z) for x, z in P]
def ground(g):
    """the paths' tan aggregate under all, the beds' soil laid on it, gravel in the winding paths"""
    N = 12
    for i in range(N): z0, z1 = ZN + .4 + (ZS - ZN - .4) * i / N, ZN + .4 + (ZS - ZN - .4) * (i + 1) / N; [flat(g, a, z0, b, z1, 0, 'path', lm=7) for a, b in ((-XC + .45, -4.3), (4.3, XC - .45))]
    flat(g, -4.3, ZN + .4, 4.3, POOL['z0'] - POOL['tip'], 0, 'path', lm=7); flat(g, -4.3, POOL['z1'] + POOL['tip'], 4.3, ZS, 0, 'path', lm=7)
def bed(g, poly, mat='soil', y=.03): g.extrude([(x, z) for x, z in poly], 0, y, mat, lm=7, side=mat)
def beds(g, r):
    """the pieces of earth between the hedges' middles, by hand for the north end, the same on both sides"""
    for s in (-1, 1):
        q = lambda P: [(s * x, z) for x, z in P]
        bed(g, q([(1.26, -45.0), (1.26, -36.9), (2.5, -36.8), (4.25, -39.6), (3.72, -40.8), (3.55, -42.2), (3.9, -43.6), (4.6, -45.0)])); bed(g, q([(4.6, -45.0), (4.6, -43.9), (5.6, -44.0), (7.8, -44.0), (9.3, -42.6), (9.7, -40.9), (9.2, -39.3), (8.2, -38.6), (5.5, -38.9), (3.75, -36.0), (4.2, -34.95), (7.45, -34.9), (7.45, -27.95), (13.8, -27.95), (13.8, -45.0)]))
        bed(g, q([(4.0, -32.6), (5.4, -32.6), (5.4, 17.75), (4.0, 17.75)])); bed(g, q([(4.0, 19.55), (5.4, 19.55), (5.4, 32.3), (4.0, 32.3)]))
        for z0, z1 in ((-25.95, -11.45), (-9.45, 9.2), (27.7, 34.6)): bed(g, q([(7.45, z0), (13.8, z0), (13.8, z1), (7.45, z1)]))
        bed(g, q([(7.45, 11.2), (13.8, 11.2), (13.8, 25.7), (7.45, 25.7), (7.45, 20.6), (8.3, 20.3), (9.6, 19.9), (9.6, 17.3), (8.3, 16.9), (7.45, 16.7)])); bed(g, q([(1.0, 44.6), (1.0, 43.6), (2.3, 42.6), (2.75, 41.2), (2.3, 39.9), (1.1, 39.0), (1.1, 37.4), (3.6, 36.0), (5.6, 34.75), (13.8, 34.6), (13.8, 44.6)]))
    R = [(3.3, -32.7), (3.0, -33.5), (2.3, -34.35), (1.2, -34.9), (0, -35.05), (-1.2, -34.9), (-2.3, -34.35), (-3.0, -33.5), (-3.3, -32.7)]; p = POOL; A = [((p['apse'] - .1) * math.cos(t), p['z0'] - (p['tip'] - .1) * math.sin(t)) for t in np.linspace(math.pi, 0, 13)]; bed(g, R + [(-3.3, -31.7)] + A + [(3.3, -31.7)]); bed(g, [(x, -z - .30) for x, z in R + [(-3.3, -31.7)] + A + [(3.3, -31.7)]][::-1])
    for s in (-1, 1):                                                                               # the winding path of pebbles between the laurels
        for z0, z1 in ((-25.9, -11.5), (-9.4, 9.15), (11.25, 25.65), (27.75, 36.4)): t = np.linspace(z0, z1, int((z1 - z0) / .35) + 1); L = [(V_(s, z) - .56, z) for z in t]; R = [(V_(s, z) + .56, z) for z in t]; g.net(np.array([[(x, .036, z) for x, z in L], [(x, .036, z) for x, z in R]]), 'gravel', lm=7, uv=np.array([L, R]))
V_ = wavy
RING = [(5.40, -32.65), (3.42, -32.70), (3.18, -33.3), (2.72, -33.95), (2.05, -34.5), (1.1, -34.92), (0, -35.05)]
def hedges(g, r):
    H = lambda P, **k: V.hedge(g, r, P, **k)
    for s in (-1, 1):
        q = lambda P: [(s * x, z) for x, z in P]
        # the bed beside the middle path; the one round the bench; the ring round the pool's end
        H(q([(1.26, -44.7), (1.26, -36.95), (2.52, -36.80), (4.22, -39.55), (3.70, -40.85), (3.52, -42.2), (3.85, -43.5), (4.5, -44.7)]), w=.44)
        H(q([(13.4, -38.7), (9.6, -38.6), (8.3, -38.45), (5.55, -38.85), (3.78, -36.0), (4.25, -34.98), (7.46, -34.95), (7.46, -28.05), (8.9, -28.05)]), w=.46); H(q([(13.3, -28.05), (10.6, -28.05)]), w=.42)
        # along the pool: the inner row, broken where a path goes out to the rim
        H(q([(5.40, -32.65), (5.40, 17.85)]), w=.42, step=1.2); H(q([(5.40, 19.45), (5.40, 32.45)]), w=.42, step=1.2)
        # the beds beyond the long path: boxes with a ball at each corner
        H(q([(9.3, -25.85), (7.46, -25.85), (7.46, -21.3)]), w=.44); H(q([(7.46, -16.2), (7.46, -11.55), (10.5, -11.55)]), w=.44); H(q([(10.5, -9.35), (7.46, -9.35), (7.46, 9.1), (10.5, 9.1)]), w=.44, step=1.2); H(q([(10.5, 11.3), (7.46, 11.3), (7.46, 16.75)]), w=.44); H(q([(7.46, 20.55), (7.46, 25.6), (9.3, 25.6)]), w=.44); H(q([(9.3, 27.8), (7.46, 27.8), (7.46, 34.7)]), w=.44)
        for z0, z1 in ((-25.5, -11.75), (-9.15, 8.9), (11.5, 25.35), (28.0, 36.2)):                 # both sides of the winding path
            t = np.linspace(z0, z1, int((z1 - z0) / .42) + 1); [H([(wavy(s, z) + e * .80, z) for z in t], w=.40, h=.40, step=9, lm=8) for e in (-1, 1)]
        for z0, z1 in ((-25.85, -11.55), (-9.35, 9.1), (11.3, 25.6), (27.8, 44.2)): H(q([(13.55, z0), (13.55, z1)]), w=.44, step=1.2)
        for z in (-25.85, -11.55, -9.35, 9.1, 11.3, 25.6, 27.8): H(q([(12.35, z), (13.55, z)]), w=.42)
        H(q([(7.46, 34.7), (5.6, 34.75), (3.6, 35.95), (1.22, 37.3), (1.22, 38.75)]), w=.44); a = np.radians(np.linspace(-58, 58, 9)); H(q([(2.75 * math.cos(b) + 0, 41.3 + 2.75 * math.sin(b)) for b in a]), w=.42); H(q([(1.1, 44.3), (13.3, 44.3)]), w=.42, step=1.2)
        # clipped balls: at the corners, before the porch, along the walks
        for x, z, R, h in ((1.98, -37.4, .40, .84), (8.0, -28.6, .36, .74), (8.0, -25.3, .36, .74), (8.0, -12.1, .36, .74), (8.0, -8.8, .36, .74), (8.0, 8.55, .36, .74), (8.0, 11.85, .36, .74), (8.0, 25.05, .36, .74), (8.0, 28.35, .36, .74), (8.0, 34.1, .36, .74), (1.75, 37.75, .36, .74), (1.65, 43.8, .40, .8), (4.6, -44.2, .42, .9)): V.ballof(g, r, s * x, z, R, h)
        for i in range(21):
            z = cz(1.5 + i); 
            if min(abs(z - c) for c in CROSS) > 1.6 and z > -38: V.ballof(g, r, s * 13.05, z, .42, .95)
        for z in np.arange(-29.9, 31.5, 2.05):                                                    # ivy on frames beside the pool, a big one and a small one in turn
            if abs(z - SIDE) < 1.3 or ARB['z0'] - .4 < z < ARB['z1'] + .4: continue
            k = int(round((z + 29.9) / 2.05)) % 2; V.ballof(g, r, s * 4.68, z, .34 if k else .24, .62 if k else .42, ivy=True, n=14, m=8)
        V.ballof(g, r, s * 2.98, -32.75, .43, .80, ivy=True); V.ballof(g, r, s * 1.35, -34.42, .25, .44, ivy=True); V.ballof(g, r, s * 2.98, 32.45, .43, .80, ivy=True); V.ballof(g, r, s * 1.35, 34.12, .25, .44, ivy=True)
    P = [(-x, z) for x, z in RING] + [(x, z) for x, z in RING[::-1][1:]]; H(P, w=.44); H([(x, -z - .30) for x, z in P], w=.44)
def pool(g):
    """the long pool, drained that summer: a marble rim, walls and floor of worn blue paint, three round stubs of its pipes, slots under the rim"""
    p = POOL; X, z0, z1, c, y, d, A, tip = p['x'], p['z0'], p['z1'], p['coping'], p['y'], p['deep'], p['apse'], p['tip']; n = 15; t = np.linspace(0, math.pi, n)
    def outline(e): x, a = X - e, A - e * .9; N = [(a * math.cos(q), z0 + e - (tip) * math.sin(q)) for q in t]; S = [(-a * math.cos(q), z1 - e + (tip) * math.sin(q)) for q in t]; return [(x, z0 + e)] + N + [(-x, z0 + e), (-x, z1 - e)] + S + [(x, z1 - e)]
    O, I, L = outline(0), outline(c), outline(c + .05); k = len(O); R = lambda P, y: np.array([[x, y, z] for x, z in P])
    def strip(P, ya, Q, yb, mat, uv='len', lm=9):
        """from outline P at ya to outline Q at yb, seen from above or from inside; corner by corner"""
        a, b = R(P, ya), R(Q, yb); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([a, a[:1]]), axis=0), axis=1))])
        for i in range(k):
            j = (i + 1) % k; w = np.linalg.norm(b[i] - a[i]); 
            if np.linalg.norm(a[j] - a[i]) < 1e-4 and np.linalg.norm(b[j] - b[i]) < 1e-4: continue
            n_ = max(1, int(np.linalg.norm(a[j] - a[i]) / 4)); 
            for m in range(n_): u, v = m / n_, (m + 1) / n_; q = [a[i] + (a[j] - a[i]) * u, a[i] + (a[j] - a[i]) * v, b[i] + (b[j] - b[i]) * v, b[i] + (b[j] - b[i]) * u]; su, sv = s[i] + (s[i + 1] - s[i]) * u, s[i] + (s[i + 1] - s[i]) * v; g.quad(*q, mat, uv=[[su, 0], [sv, 0], [sv, w], [su, w]] if uv == 'len' else [[su, 0], [sv, 0], [sv, .8], [su, .8]], lm=lm)
    strip(O, .02, O, y - .09, 'marble'); E = outline(-.035); strip(E, y - .09, E, y - .005, 'marble', lm=6); strip(O, y - .09, E, y - .09, 'marble', lm=0); strip(E, y - .005, outline(.0), y, 'marble', lm=0); strip(O, y, I, y, 'marble', lm=12); strip(I, y, I, y - .10, 'marble', lm=6); strip(I, y - .10, L, y - .10, 'marble', lm=0); strip(L, y - .10, L, d, 'poolwall', uv='wall', lm=10)
    # the floor, in long bands that carry their own light
    for i in range(10): a, b = z0 + c + (z1 - z0 - 2 * c) * i / 10, z0 + c + (z1 - z0 - 2 * c) * (i + 1) / 10; flat(g, -X + c + .05, a, X - c - .05, b, d, 'poolfloor', lm=9)
    for s, zz in ((-1, z0 + c), (1, z1 - c)):
        a = A - (c + .05) * .9; P = [(0, zz)] + [(a * math.cos(q), zz + s * tip * math.sin(q)) for q in np.linspace(0, math.pi, 15)]; V3 = np.array([[x, d, z] for x, z in P]); g.add(V3, [[0, 1, 0]] * len(P), [[x, -z] for x, z in P], [[0, i + 1, i] if s < 0 else [0, i, i + 1] for i in range(1, 15)][::1] if False else [[0, i, i + 1] if s < 0 else [0, i + 1, i] for i in range(1, 15)], 'poolfloor', [[x, z] for x, z in P], 9)
    for z in (-19.6, -.85, 17.9):
        with g.at(0, d, z): g.cyl([0, 0, 0], [0, .42, 0], .27, 'poolpipe', n=24); g.lathe([(.20, .421), (.20, .30)][::-1], 'slot', 20, 0) if False else g.disc(.19, .423, 'slot', 20)
    for s in (-1, 1): [g.quad(*([[s * (X - c - .046), y - .16, z + .14 * s], [s * (X - c - .046), y - .16, z - .14 * s], [s * (X - c - .046), y - .115, z - .14 * s], [s * (X - c - .046), y - .115, z + .14 * s]]), 'slot', lm=0) for z in np.arange(-28.5, 31, 4.6)]
    for a, b, e, f in ((-X, -X + c, z0, z1), (X - c, X, z0, z1)): g.solid([a, 0, e], [b, y, f])
    for z in (z0 - .7, z1 + .1): g.solid([-X, 0, z], [X, y, z + .6]); 
    g.solid([-A, 0, z0 - tip], [A, y, z0]); g.solid([-A, 0, z1], [A, y, z1 + tip])
def arbour(g, r, s):
    """four square posts, white over dark red, beams and slats of grey wood, a vine over all of it"""
    a = ARB; xs, zs = (a['x0'], a['x1']), (a['z0'], a['z1']); h = 2.86; w = .20
    for x in xs:
        for z in zs: X = s * x; g.box(X - w - .015, 0, z - w - .015, X + w + .015, 1.02, z + w + .015, 'columnr', lm=8, solid=True); g.box(X - w, 1.02, z - w, X + w, h - .10, z + w, 'white', lm=8); g.box(X - w - .06, h - .10, z - w - .06, X + w + .06, h, z + w + .06, 'white', lm=0)
    for x in xs: g.box(s * x - .07, h, zs[0] - .55, s * x + .07, h + .24, zs[1] + .55, 'greywood', lm=5)
    for z in np.linspace(zs[0] - .4, zs[1] + .4, 9): g.box(s * xs[0] - .5 * s, h + .24, z - .04, s * xs[1] + .5 * s, h + .38, z + .04, 'greywood', lm=4)
    x0, x1 = sorted((s * xs[0] - .7 * s, s * xs[1] + .7 * s)); V.vines(g, r, (x0, h + .30, zs[0] - .75), (x1, h + .78, zs[1] + .75), 2300); 
    for (x, z), n, top in (((xs[0], zs[1]), 620, .4), ((xs[1], zs[0]), 700, .2), ((xs[1], zs[1]), 460, .8), ((xs[0], zs[0]), 160, 1.9)): X = s * x; V.vines(g, r, (X - .42, top, z - .42), (X + .42, h + .4, z + .42), n); g.tube([[X + .3, 0, z + .28], [X + .26, 1.0, z + .30], [X + .30, 2.0, z + .24], [X + .1, h + .3, z + .1]], [.045, .035, .03, .02], 'vinewood', n=6, caps=False)
    for z, d in ((zs[0] - .72, -1), (zs[1] + .72, 1)): V.vines(g, r, (x0 + .2, h - .42, z - .16), (x1 - .2, h + .5, z + .16), 760)
    for x in (x0 + .05, x1 - .05): V.vines(g, r, (x - .16, h - .35, zs[0] - .6), (x + .16, h + .5, zs[1] + .6), 620)
    for i in range(7): x = x0 + .5 + (x1 - x0 - 1) * r.random(); z = zs[0] - .5 + (zs[1] - zs[0] + 1) * r.random(); y = h + .05 - .28 * r.random(); [g.ball(x + r.normal(0, .026), y - .02 * k - .03 * r.random(), z + r.normal(0, .026), .0125, 'grapes', 6, 4) for k in range(9) for _ in range(2)]
    g.box(s * xs[1] - .24, 0, zs[0] + .25, s * xs[1] + .24, .42, zs[1] - .25, 'columnr', lm=6, solid=True)
def roundbench(g, s):
    """the half round bench of cast stone, a lion's leg at each end, and its floor of triangles"""
    cx, cz_, R = s * EX[0], EX[1], EX[2]; d = math.atan2(-s * 3.2, 4.1)                             # (it opens towards the pool's end)
    with g.at(cx, 0, cz_, ry=math.degrees(-d) if False else math.degrees(math.atan2(-s * 3.2, 4.1))):
        g.disc(R + .02, .035, 'paleslab', 48, lm=9); g.lathe([(R + .02, 0), (R + .02, .035)], 'paleslab', 48, 6); n = 48; t = np.linspace(0, 2 * math.pi, n, endpoint=False); r_ = 1.52; P = np.vstack([[[0, .040, 0]], np.stack([r_ * np.cos(t), np.full(n, .040), -r_ * np.sin(t)], 1)]); g.add(P, [[0, 1, 0]] * (n + 1), np.vstack([[[.5, .5]], np.stack([.5 + .5 * np.cos(t), .5 + .5 * np.sin(t)], 1)]), [[0, i + 1, (i + 1) % n + 1] for i in range(n)], 'roundfloor', P[:, [0, 2]], 14)
        a0, a1 = -14, 194; K = [(1.62, .035), (1.62, .36), (1.56, .39), (1.55, .425), (1.60, .445), (1.98, .43), (2.06, .50), (2.10, .90), (2.14, .97), (2.24, .985), (2.32, .95), (2.34, .10), (2.38, .07), (2.38, .035)]; g.lathe(K[::-1], 'stonebench', 44, 12, a0=a0, a1=a1, sharp=(12, 9, 8, 3))
        for a, z in ((a0, -1), (a1, 1)):                                                            # its two ends: the cut, and the lion's leg set against it
            b = math.radians(a); o = np.array([math.cos(b), 0, -math.sin(b)]); q = np.array([math.sin(b), 0, math.cos(b)]) * (1 if z < 0 else -1); E = np.array([o * k + [0, y, 0] for k, y in K]); import mapbox_earcut as MB; F = np.array([(k, y) for k, y in K], float); T = MB.triangulate_float64(F, np.array([len(F)], np.uint32)).reshape(-1, 3).astype(int); nn = np.cross(E[T[0, 1]] - E[T[0, 0]], E[T[0, 2]] - E[T[0, 0]]); g.add(E, [q] * len(E), F, T if nn @ q > 0 else T[:, ::-1], 'stonebench', F, 12)
            m = -1 if z < 0 else 1                                                                  # (which way the paving lies, in the frame of who looks at the cut)
            with g.at(*(o * 2.055), ry=math.degrees(math.atan2(q[0], q[2]))): put(g, PAW[m], 'stonebench'); g.box(min(0, m * .545), .035, 0, max(0, m * .545), .085, .165, 'stonebench', skip='z', lm=6); g.box(min(0, -m * .30), .035, 0, max(0, -m * .30), .955, .165, 'stonebench', skip='z', lm=6)
        for a in np.linspace(a0 + 6, a1 - 6, 12): b = math.radians(a); g.solid([1.9 * math.cos(b) - .3, 0, -1.9 * math.sin(b) - .3], [1.9 * math.cos(b) + .3, .98, -1.9 * math.sin(b) + .3])
PAW = None
def herm(g, x, z, ry, kind):
    """a bust on a white post that narrows to its foot, a small dark plate on its breast"""
    with g.at(x, 0, z, ry=ry):
        h = 1.34; a, b = .155, .185; P = [(-a, 0), (a, 0), (b, h - .05), (b - .03, h), (-b + .03, h), (-b, h - .05)]; d0, d1 = .11, .135
        for s in (1, -1): Q = np.array([[u, y, s * (d0 + (d1 - d0) * y / h)] for u, y in P]); g.add(Q, [[0, 0, s]] * 6, P, [[0, 1, 2], [0, 2, 5], [5, 2, 3], [5, 3, 4]] if s > 0 else [[2, 1, 0], [5, 2, 0], [3, 2, 5], [4, 3, 5]], 'post', P, 10)
        for i in range(6): p, q = P[i], P[(i + 1) % 6]; g.quad([p[0], p[1], d0 + (d1 - d0) * p[1] / h], [p[0], p[1], -d0 - (d1 - d0) * p[1] / h], [q[0], q[1], -d0 - (d1 - d0) * q[1] / h], [q[0], q[1], d0 + (d1 - d0) * q[1] / h], 'post', lm=0)
        g.box(-.085, h - .36, .13, .085, h - .24, .142, 'plaque', lm=0); g.solid([-.2, 0, -.15], [.2, 1.8, .15])
        with g.at(0, h - .09, 0): put(g, HEADS[kind], 'bronze')
HEADS = []
def pillar(g, x, z):
    """a low white post with a moulded head, a stone tub beside it"""
    w = .15; g.box(x - w - .03, 0, z - w - .03, x + w + .03, .12, z + w + .03, 'post', lm=0); g.box(x - w, .12, z - w, x + w, 1.02, z + w, 'post', lm=8, solid=True); g.box(x - w - .05, 1.02, z - w - .05, x + w + .05, 1.09, z + w + .05, 'post', lm=0); g.box(x - w - .09, 1.09, z - w - .09, x + w + .09, 1.15, z + w + .09, 'post', lm=0)
def trellis(g, x, z, s):
    """an arched gate of grey laths over the path that goes out to the rim"""
    w, h, d = .62, 1.75, .55; T = np.linspace(0, math.pi, 11)
    for e in (-d, d):
        A = [[x + e, 0, z - w], [x + e, h, z - w]] + [[x + e, h + w * math.sin(t), z - w * math.cos(t)] for t in T[1:-1]] + [[x + e, h, z + w], [x + e, 0, z + w]]; g.tube(A, .028, 'greywood', n=5); A2 = [[x + e, h * .0, z - w * .74], [x + e, h, z - w * .74]] + [[x + e, h + w * .74 * math.sin(t), z - w * .74 * math.cos(t)] for t in T[1:-1]] + [[x + e, h, z + w * .74], [x + e, 0, z + w * .74]]; g.tube(A2, .018, 'greywood', n=4)
    for t in T: g.cyl([x - d, h + w * math.sin(t), z - w * math.cos(t)], [x + d, h + w * math.sin(t), z - w * math.cos(t)], .016, 'greywood', n=4, caps=False)
    for q in (-w, w):
        for k in range(7): y = .12 + k * .27; [g.cyl([x - d, y, z + q], [x + d, y + .27 * v, z + q], .010, 'greywood', n=4, caps=False) for v in (1, -1) if y + .27 * v > 0]
        g.solid([x - d, 0, z + q - .06], [x + d, 1.8, z + q + .06])
def bronzes(g, r):
    D = [bronze.deer(-1), bronze.deer(1)]
    for s, S in ((-1, D[0]), (1, D[1])):
        with g.at(s * 2.35, .03, -42.35, ry=0): g.box(-.16, 0, -.48, .16, .035, .48, 'paleslab', lm=0); g.box(-.145, .035, -.46, .145, .10, .46, 'bronzebase', lm=0); g.solid([-.2, 0, -.5], [.2, 1.1, .5]); g.X[-1] = g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, .10], [0, 0, 1, 0], [0, 0, 0, 1.]]); put(g, S, 'bronze')
        with g.at(s * 1.88, 0, -42.15, ry=0): g.cyl([0, 0, 0], [0, .33, 0], .016, 'signb', n=6); g.quad([-.13, .30, .09], [.13, .30, .09], [.13, .39, -.07], [-.13, .39, -.07], 'plaque', lm=0, two=True)
    p = POOL
    with g.at(0, p['deep'], p['z0'] + .55): g.box(-.50, 0, -.42, .50, .46, .42, 'poolpipe', lm=8, solid=True); g.X.append(g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, .46], [0, 0, 1, 0], [0, 0, 0, 1.]])); put(g, ROCK[0], 'rock'); g.X.pop()
    with g.at(.05, p['deep'] + 1.12, p['z0'] + .62, ry=8): put(g, bronze.sleeper(), 'bronze')
    with g.at(0, p['deep'], p['z1'] - .55): g.box(-.50, 0, -.42, .50, .46, .42, 'poolpipe', lm=8, solid=True); g.X.append(g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, .46], [0, 0, 1, 0], [0, 0, 0, 1.]])); put(g, ROCK[1], 'rock'); g.X.pop()
    with g.at(0, p['deep'] + 1.16, p['z1'] - .60, ry=180): put(g, bronze.reveller(), 'bronze')
    with g.at(0, .0, 41.4): put(g, ROCK[2], 'rock'); g.solid([-.5, 0, -.4], [.5, 1.4, .4])
    with g.at(0, .56, 41.42, ry=180): put(g, bronze.seated(), 'bronze')
    for x, z, ry in ((-9.5, -2.95, 90), (9.6, -2.7, -90), (9.55, 3.6, -90)):                       # (the first off 0646, between the two palms)
        cloth, S = bronze.draped(1 if x < 0 else -1)
        with g.at(x, 0, z, ry=ry): g.cyl([0, 0, 0], [0, .52, 0], .26, 'post', n=28); g.cyl([0, .52, 0], [0, .60, 0], .235, 'bronzebase', n=24); g.solid([-.25, 0, -.25], [.25, 2, .25]); g.X.append(g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, .60], [0, 0, 1, 0], [0, 0, 0, 1.]])); g.net(cloth, 'bronze', lm=0); put(g, S, 'bronze'); g.X.pop()
    R = bronze.runner(1), bronze.runner(-1)
    for i, (x, z, ry) in enumerate(((-9.3, 22.9, 90), (9.3, 22.9, -90))):
        with g.at(x, 0, z, ry=ry): g.box(-.30, 0, -.45, .30, .30, .45, 'post', lm=0); g.solid([-.3, 0, -.45], [.3, 1.8, .45]); g.X.append(g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, .30], [0, 0, 1, 0], [0, 0, 0, 1.]])); put(g, R[i], 'bronze'); g.X.pop()
    for x, z, ry, k in ((-4.35, -36.5, 0, 1), (4.35, -36.5, 0, 0), (-9.3, -26.4 + 1.5, 90, 2), (9.3, -24.9, -90, 1), (-9.35, -16.2, 90, 0), (9.35, -16.2, -90, 2), (-9.3, 13.0, 90, 1), (9.3, 13.0, -90, 0), (-6.3, 36.4, 180, 2), (6.3, 36.4, 180, 1), (-11.9, -43.6, 45, 3), (11.9, -43.6, -45, 1)): herm(g, x, z, ry, k)
def plants(g, r):
    for s in (-1, 1):
        for x, z in ((2.5, -40.0), (6.28, -37.3)):
            V.oleander(g, r, s * x, z, .80, 1.22, n=230); V.hedge(g, r, [(s * x + .72 * math.cos(a), z + .72 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 21)[:-1]], w=.34, h=.34, closed=True, step=9)
        V.pomegranate(g, r, s * 10.4, -38.5, 2.7, (1.55, .95, 1.55)); V.pomegranate(g, r, s * 10.0, 39.2, 2.7, (1.7, 1.0, 1.7))
        with g.at(s * 10.4, 0, -38.5): g.lathe([(.86, .02), (.86, .13), (.82, .15), (.76, .13), (.75, .05)], 'terracotta', 30, 0); 
        for z in (15.0, 22.2): pillar(g, s * 8.75, z)
        trellis(g, s * 8.7, SIDE, s)
        for i in range(24): z = -34.0 + 5.6 * r.random() if i < 9 else -24.8 + 8 * r.random(); V.oleander(g, r, s * (8.5 + 1.6 * r.random()), z, .50, .85, n=30, uv='rose', ring=False)
        for i in range(34): z = [(-15.6, -12.2), (-8.8, 8.6), (11.9, 16.2), (20.8, 25.2), (28.4, 34)][i % 5]; z = z[0] + (z[1] - z[0]) * r.random(); V.oleander(g, r, s * (8.2 + 1.6 * r.random()), z, .42, .72, n=22, uv='rose', ring=False)
        for i in range(60): z = -33 + 66 * r.random(); x = 8.1 + 2.1 * r.random(); k = ('silver', 'lavender', 'strap', 'lavender')[i % 4]; min(abs(z - c) for c in (*CROSS, SIDE)) > 1.7 and not (ARB['z0'] - .6 < z < ARB['z1'] + .6 and x < 9.2) and V.tuft(g, r, s * x, z, k, .30, .40)
        for i in range(40): z = -30.5 + 61 * r.random(); abs(z - SIDE) > 1.2 and V.tuft(g, r, s * (4.35 + .55 * r.random()), z, 'strap' if i % 3 else 'silver', .16, .24, n=4)
        V.cover(g, r, [(s * 1.6, -44.4), (s * 1.6, -37.5), (s * 3.2, -38.4), (s * 3.4, -40.8), (s * 3.2, -44.4)], n=420, s=.085); V.cover(g, r, [(s * 4.4, -36.3), (s * 5.6, -38.4), (s * 7.6, -38.0), (s * 7.2, -35.4), (s * 4.6, -35.4)], n=240, s=.085); V.cover(g, r, [(s * 7.9, -44.6), (s * 13.2, -44.6), (s * 13.2, -39.1), (s * 9.9, -39.0), (s * 10.1, -41.5), (s * 9.2, -43.6)], n=380, s=.09); V.cover(g, r, [(s * 1.5, 38.0), (s * 6.5, 35.3), (s * 13.2, 35.0), (s * 13.2, 43.9), (s * 3.2, 43.9), (s * 3.2, 40.0)], n=520, s=.11)
        for i in range(16): V.tuft(g, r, s * (3.4 + 9.6 * r.random()), 36.6 + 7 * r.random(), ('strap', 'cover', 'silver')[i % 3], .45, .55)
        for i in range(12): V.oleander(g, r, s * (8.3 + 4.6 * r.random()), -44.2 + 4.8 * r.random(), .5, .9, n=26, uv='rose', ring=False) if i % 2 else V.tuft(g, r, s * (8.3 + 4.6 * r.random()), -33.5 + 5 * r.random(), 'lavender', .4, .5)
    for x, z in LAURELS: V.laurel(g, r, x, z, 3.15 + .15 * r.normal(), n=230)
    for x, z, h, L in PALMS: V.palm(g, r, x, z, h, L=L)
def small(g):
    """the paper notice on its stand, low lamps along the hedges, the plates before the statues"""
    with g.at(-3.45, 0, -34.95, ry=180): g.lathe([(.15, 0), (.15, .02), (.03, .035)], 'signb', 20, 0); g.cyl([0, .02, 0], [0, 1.02, 0], .017, 'signb', n=8); g.box(-.115, 1.02, -.012, .115, 1.05, .012, 'signb', lm=0); g.box(-.108, 1.05, -.006, .108, 1.36, .006, 'paper', lm=0)
    for s in (-1, 1):
        for z in (-29.0, -23.5, -13.5, -4.35, -.5, 6.0, 13.0, 22.5, 30.0): g.box(s * 7.95 - .07, 0, z - .07, s * 7.95 + .07, .22, z + .07, 'columnr', lm=0); g.lathe
def build(g, parts=None):
    global PAW, HEADS, ROCK
    r = np.random.default_rng(7); PAW = {k: bronze.paw(k) for k in (-1, 1)}; HEADS = [bronze.head(k) for k in range(4)]; ROCK = [bronze.rock((1.16, .72, .92), 1), bronze.rock((1.2, .74, .95), 5), bronze.rock((1.0, .58, .9), 9)]; on = lambda n: parts is None or n in parts
    if on('ground'): ground(g); beds(g, r)
    if on('pool'): pool(g)
    if on('hedges'): hedges(g, r)
    if on('arbour'): [arbour(g, r, s) for s in (-1, 1)]
    if on('bench'): [roundbench(g, s) for s in (-1, 1)]
    if on('bronzes'): bronzes(g, r)
    if on('plants'): plants(g, r)
    if on('small'): small(g)
ROCK = []
