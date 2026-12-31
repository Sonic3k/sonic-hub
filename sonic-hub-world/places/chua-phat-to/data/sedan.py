"""A four-door car of the usual shape, for the two that stand close to the court: no maker's design, no badge, blank plates. Its nose looks to −z, its wheels stand on y = 0; metres."""
import numpy as np, math
from skimage.measure import marching_cubes
AX, AZ, R = -1.42, 1.41, .335                                              # the axles, the wheels' radius
def poly(P, z, y):
    """how far a point is from an outline (inside: below nought); z, y arrays"""
    P = np.array(P, float); d = np.full(z.shape, 1e9); s = np.zeros(z.shape, bool)
    for a, b in zip(P, np.roll(P, -1, 0)):
        e = b - a; w0, w1 = z - a[0], y - a[1]; t = np.clip((w0 * e[0] + w1 * e[1]) / (e @ e), 0, 1); d = np.minimum(d, np.hypot(w0 - t * e[0], w1 - t * e[1])); c = (a[1] > y) != (b[1] > y); s ^= c & (z < (b[0] - a[0]) * (y - a[1]) / ((b[1] - a[1]) if b[1] != a[1] else 1e-9) + a[0])
    return np.where(s, -d, d)
def smax(a, b, k): h = np.clip(.5 - .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)
def smin(a, b, k): return -smax(-a, -b, k)
def curve(P, n=8):
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P)):
        for t in np.linspace(0, 1, n, endpoint=i == len(P) - 1): a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o
LOW = [*curve([(-2.40, .26), (-2.445, .44), (-2.42, .62), (-2.30, .735), (-1.95, .83), (-1.40, .915), (-.92, .985)], 5), *curve([(-.90, .99), (.2, .985), (1.30, 1.005), (1.62, 1.045), (2.02, 1.075), (2.28, 1.06), (2.41, .98), (2.44, .74), (2.40, .32)], 5), (2.30, .24), (-2.30, .20)]
UP = [*curve([(-1.02, .90), (-.60, 1.15), (-.12, 1.385), (.30, 1.445), (.72, 1.435), (1.12, 1.335), (1.62, 1.10), (1.80, .98)], 6), (1.80, .85), (-1.02, .85)]
WIN = [curve([(-.66, 1.03), (-.30, 1.235), (.02, 1.365), (.34, 1.392), (.74, 1.375), (1.06, 1.28), (1.33, 1.10)], 5) + [(1.30, 1.045)], [(.335, 1.0), (.335, 1.45), (.415, 1.45), (.415, 1.0)]]          # the side glass, the pillar between the doors
def fields(step, y0=.12, y1=1.52, z0=-2.52, z1=2.52):
    x = np.arange(0, 1.02, step); y = np.arange(y0, y1, step); z = np.arange(z0, z1, step); Z, Y = np.meshgrid(z, y, indexing='ij'); lo = poly(LOW, Z, Y); up = poly(UP, Z, Y); win = np.maximum(poly(WIN[0], Z, Y), -poly(WIN[1], Z, Y)); X = x[:, None, None]
    plan = np.interp(z, [-2.46, -2.30, -2.0, -1.4, 0, 1.4, 2.1, 2.36, 2.46], [.66, .765, .835, .895, .915, .905, .855, .80, .74])[None, :, None]; tum = np.interp(y, [.12, .30, .55, .74, .80, .98, 1.08], [.05, .025, .0, .012, .020, .055, .085])[None, None, :]
    body = smax(lo[None], X - (plan - tum), .055); arch = 1e9 + 0 * body
    for a in (AX, AZ): arch = np.minimum(arch, np.maximum(np.hypot(Z - a, Y - R)[None] - (R + .045), .60 - X))
    body = smax(body, -arch, .012); gw = np.interp(y, [.85, 1.0, 1.45], [.84, .80, .575])[None, None, :] * np.interp(z, [-1.02, -.4, .5, 1.3, 1.8], [.93, .985, 1., .97, .88])[None, :, None]; green = smax(up[None], X - gw, .05)
    front = np.maximum(np.maximum(X - (gw - .075), Z[None] - .02), np.maximum(1.0 - Y[None], Y[None] - 1.372)); back = np.maximum(np.maximum(X - (gw - .085), .86 - Z[None]), np.maximum(1.10 - Y[None], Y[None] - 1.375)); side = np.maximum(win[None], .45 - X); hole = np.minimum(np.minimum(front, back), side)
    return x, y, z, X, Y[None], Z[None], body, green, hole
def skinned(f, x, y, z, keep):
    F = np.concatenate([f[:0:-1], f], 0); V, T, _, _ = marching_cubes(F, 0., spacing=(x[1] - x[0],) * 3); V = V + [-x[-1], z[0], y[0]]; V = V[:, [0, 2, 1]]; fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T[:, ::-1] if (fn * (V[T].mean(1) - V.mean(0))).sum() < 0 else T
    if keep < 1:
        try: import fast_simplification as Q; V, T = Q.simplify(V.astype(np.float32), T.astype(np.int32), 1 - keep); V = V.astype(float)
        except ImportError: pass
    fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, i], fn) for i in range(3)]; return V, N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None], T
MADE = {}
def parts(step=.022, keep=.10):
    if MADE: return MADE
    x, y, z, X, Y, Z, body, green, hole = fields(.0125, .80, 1.50, -1.12, 1.92); MADE['paint'] = [skinned(np.maximum(green - .009, -hole), x, y, z, .085)]; MADE['glass'] = [skinned(green, x, y, z, .02)]
    x, y, z, X, Y, Z, body, green, hole = fields(step); on = lambda a, b: skinned(np.maximum(a - .0045, b), x, y, z, .11); band = lambda y0, y1: np.maximum(y0 - Y, Y - y1); MADE['paint'].append(skinned(body, x, y, z, keep))
    nose = np.maximum(np.maximum(.46 - X, band(.600 + (X - .46) * .16, .725 + (X - .46) * .10)), Z + 1.93); tail = np.maximum(np.maximum(.36 - X, band(.80, .96)), 2.02 - Z); MADE['lens'] = [on(body, nose)]; MADE['red'] = [on(body, tail)]
    MADE['black'] = [on(body, np.maximum(np.maximum(X - .60, band(.30, .50)), Z + 2.2)), on(body, np.maximum(np.maximum(X - .40, band(.60, .672)), Z + 2.2)), on(body, np.maximum(band(.10, .245), np.abs(Z) - 1.05)), on(body, np.maximum(np.maximum(X - .72, band(.24, .36)), 2.2 - Z))]; return MADE
def build(g, x, z, ry, colour):
    Q = parts(); L = lambda s, V: np.array(V, float) * [s, 1, 1]
    with g.at(x, 0, z, ry=ry):
        for k, mat in (('paint', 'carpaint#' + colour.lstrip('#')), ('glass', 'carglass'), ('lens', 'carlens'), ('red', 'carred'), ('black', 'carblack')):
            for V, N, T in Q[k]: g.add(V, N, V[:, [0, 2]], T, mat)
        side = lambda y, z_: float(np.interp(z_, [-2.46, -2.30, -2.0, -1.4, 0, 1.4, 2.1, 2.36], [.66, .765, .835, .895, .915, .905, .855, .80]) - np.interp(y, [.12, .30, .55, .74, .80, .98, 1.08], [.05, .025, .0, .012, .020, .055, .085]))
        for s in (-1, 1):
            for zz in ([(-.80, .30), (-.83, .55), (-.80, .80), (-.72, .965)], [(.36, .27), (.37, .60), (.375, .97)], [(1.02, .30), (1.14, .55), (1.30, .74), (1.36, .985)]): g.tube([L(s, [side(b, a) + .0015, b, a]) for a, b in zz], .0042, 'carblack', n=4, caps=False)                             # the doors' lines
            for a in (.16, 1.12): g.tube([L(s, [side(.86, a) + q, .86, a + d]) for q, d in ((.0, -.075), (.022, -.05), (.022, .05), (.0, .075))], .010, 'carpaint#' + colour.lstrip('#'), n=5, caps=False)
            g.tube([L(s, [side(.98, a) * .985, 1.005, a]) for a in np.linspace(-.72, 1.40, 7)], .008, 'chrome', n=4, caps=False); m = L(s, [.955, 1.06, -.60])
            with g.at(*m): g.ball(0, 0, 0, .075, 'carpaint#' + colour.lstrip('#'), n=12, m=8, sy=.72); g.quad([-.055, -.04, .066], [.055, -.04, .066], [.055, .04, .066], [-.055, .04, .066], 'carglass', lm=0)
            g.cyl(L(s, [.86, 1.035, -.62]), L(s, [.93, 1.045, -.61]), .018, 'carblack', n=6)
            for a in (AX, AZ):
                with g.at(s * .80, R, a, rz=-90 * s):                       # a wheel: tyre, rim, ten spokes, the dark well behind them (its axis along y here, out is up)
                    g.lathe([(R * .70, -.11), (R * .96, -.105), (R, -.07), (R, .07), (R * .96, .105), (R * .70, .112)], 'tyre', n=30, lm=0); g.lathe([(R * .70, .112), (R * .66, .085), (R * .62, .02)], 'rim2', n=30, lm=0); g.disc(R * .66, .015, 'carblack', n=24); g.lathe([(R * .16, .095), (R * .12, .100), (.001, .102)], 'rim2', n=16, lm=0)
                    for k in range(5):
                        for d in (-.16, .16): t = k * 1.2566 + d; c, q = np.array([math.cos(t), 0, math.sin(t)]), np.array([-math.sin(t), 0, math.cos(t)]); w0, w1 = .012, .016; r0, r1 = R * .13, R * .67; A = [c * r0 - q * w0, c * r0 + q * w0, c * r1 + q * w1, c * r1 - q * w1]; A = [p + [0, .092 if i < 2 else .088, 0] for i, p in enumerate(A)]; g.quad(*(A if np.cross(A[1] - A[0], A[3] - A[0])[1] > 0 else A[::-1]), 'rim2', lm=0)
            g.box(s * .60, .10, AX - .36, s * .62, .72, AX + .36, 'carblack', lm=0); g.box(s * .60, .10, AZ - .36, s * .62, .72, AZ + .36, 'carblack', lm=0)
        g.quad([.17, .38, -2.452], [-.17, .38, -2.452], [-.17, .50, -2.452], [.17, .50, -2.452], 'plate', lm=0); g.quad([-.17, .62, 2.452], [.17, .62, 2.452], [.17, .74, 2.452], [-.17, .74, 2.452], 'plate', lm=0); g.box(-.80, .16, -2.2, .80, .24, 2.2, 'carblack', lm=0)
