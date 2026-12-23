"""What stands in the flat, one function a thing. Metres; each thing stands on y 0 about x 0, its front to +z.
at(ry=): 0 looks south, 90 east, 180 north, -90 west."""
import numpy as np, math
from kit import Kit, nrm
R = lambda *a: np.random.default_rng(a)
def beam(k, p, q, w, h, mat, up=(0, 1, 0), r=0., **o):
    """a bar from p to q, w across and h along up"""
    p, q = np.asarray(p, float), np.asarray(q, float); d = q - p; L = np.linalg.norm(d); x = d / L; u = np.asarray(up, float); u = nrm(u - (u @ x) * x); z = np.cross(x, u); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = x, u, z, p
    with k.at(m=m): k.box(0, -h / 2, -w / 2, L, h / 2, w / 2, mat, r=r, grain='x', **o)
def ribbon(k, pts, w, z0, z1, mat, lm=0):
    """a bent bar cut from a board: along pts (x, y), w wide in the board, from z0 to z1"""
    P = np.asarray(pts, float); t = np.gradient(P, axis=0); n = nrm(np.stack([-t[:, 1], t[:, 0]], 1)); a, b = P + n * w / 2, P - n * w / 2; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); m = len(P); T = [t for i in range(m - 1) for t in ([i, i + 1, m + i + 1], [i, m + i + 1, m + i])]
    e = lambda q, z: np.c_[q, np.full(m, z)]; k.add(np.r_[e(b, z1), e(a, z1)], np.tile([0, 0, 1], (2 * m, 1)), np.r_[np.c_[s, 0 * s], np.c_[s, 0 * s + w]], T, mat, lm=lm); k.add(np.r_[e(a, z0), e(b, z0)], np.tile([0, 0, -1], (2 * m, 1)), np.r_[np.c_[s, 0 * s], np.c_[s, 0 * s + w]], T, mat, lm=lm)
    N = np.c_[n, 0 * s]; k.add(np.r_[e(a, z1), e(a, z0)], np.r_[N, N], np.r_[np.c_[s, 0 * s], np.c_[s, 0 * s + z1 - z0]], T, mat, lm=lm); k.add(np.r_[e(b, z0), e(b, z1)], np.r_[-N, -N], np.r_[np.c_[s, 0 * s], np.c_[s, 0 * s + z1 - z0]], T, mat, lm=lm)
def inset(poly, d):
    """an outline (anticlockwise) drawn in by d"""
    p = np.asarray(poly, float); a, b = nrm(p - np.roll(p, 1, 0)), nrm(np.roll(p, -1, 0) - p); na, nb = np.stack([-a[:, 1], a[:, 0]], 1), np.stack([-b[:, 1], b[:, 0]], 1); m = na + nb; return p + m * (d / np.maximum((1 + (na * nb).sum(1)), .2))[:, None]
def field(k, poly, steps, mat, back=False, lm=None, cap=None):
    """a face worked in steps: steps = [(inset, z), …] from the rim inwards, then flat. poly anticlockwise as seen from +z"""
    import mapbox_earcut as E
    rows = [np.c_[inset(poly, d) if d else np.asarray(poly, float), np.full(len(poly), z)] for d, z in steps]; n = len(poly)
    for A, B in zip(rows[:-1], rows[1:]):
        for i in range(n):
            j = (i + 1) % n; P = np.array([A[i], A[j], B[j], B[i]]); nn = np.cross(P[1] - P[0], P[2] - P[0]); 
            if np.linalg.norm(nn) < 1e-12: nn = np.cross(P[2] - P[0], P[3] - P[0])
            nn = nrm(nn); u = P[:, :2] if abs(P[1][0] - P[0][0]) > abs(P[1][1] - P[0][1]) else P[:, 1::-1]; k.add(P, [nn] * 4, u, [[0, 1, 2], [0, 2, 3]], mat, lm=0)
    q = rows[-1]; t = E.triangulate_float64(q[:, :2].copy(), np.array([n], np.uint32)).reshape(-1, 3).astype(int); a, b, c = q[t[:, 0]], q[t[:, 1]], q[t[:, 2]]; s = np.cross(b - a, c - a)[:, 2]; t[s < 0] = t[s < 0][:, ::-1]; k.add(q, np.tile([0, 0, 1], (n, 1)), q[:, 1::-1], t, cap or mat, q[:, :2], lm)
def arch(x0, y0, x1, y1, rise, n=12, ear=.0):
    """a panel with a bowed head: anticlockwise from the lower left"""
    t = np.linspace(0, math.pi, n + 1); cx, w = (x0 + x1) / 2, (x1 - x0) / 2 - ear; top = [(cx + w * math.cos(a), y1 - rise + rise * math.sin(a)) for a in t]; return [(x0, y0), (x1, y0)] + ([(x1, y1 - rise)] if ear else []) + top + ([(x0, y1 - rise)] if ear else [])
rect = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def leaf(k, w, h, mat, panels, t=.038, handle=None, metal='steel', deep=.007):
    """a panelled door leaf: hinge at x 0, both faces worked; panels: outlines"""
    for s in (1, -1):
        with k.at(m=np.diag([s, 1, s, 1.]) if s > 0 else np.array([[-1, 0, 0, w], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1.]])):
            holes = [(min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)) for p in panels]; k.panel((0, 0, t / 2), (1, 0, 0), (0, 1, 0), w, h, mat, holes, turn=1)
            for p, b in zip(panels, holes):
                if s < 0: p = [(w - x, y) for x, y in p][::-1]; b = (w - b[2], b[1], w - b[0], b[3])
                q = np.asarray(p, float); m = len(q)                                   # the board round a bowed head, up to its square
                if m > 4:
                    top = [i for i in range(m) if q[i][1] > b[1] + 1e-6]; pts = q[top]
                    for i in range(len(pts) - 1): a, c = pts[i], pts[i + 1]; k.add([[a[0], a[1], t / 2], [c[0], c[1], t / 2], [c[0], b[3], t / 2], [a[0], b[3], t / 2]], [[0, 0, 1]] * 4, [[a[1], a[0]], [c[1], c[0]], [b[3], c[0]], [b[3], a[0]]], [[0, 2, 1], [0, 3, 2]] if c[0] < a[0] else [[0, 1, 2], [0, 2, 3]], mat, lm=0)
                field(k, p, [(0, t / 2), (.004, t / 2 + .004), (.012, t / 2 + .003), (.02, t / 2 - deep), (.026, t / 2 - deep), (.055, t / 2 - .001)], mat)
    k.box(0, 0, -t / 2, w, h, t / 2, mat, skip='zZ', grain='y')
    if handle:
        x, y = handle
        for s in (1, -1): k.box(x - .02, y - .11, s * t / 2, x + .02, y + .11, s * (t / 2 + .004), metal, r=.002, lm=0); k.cyl((x, y + .04, s * t / 2), (x, y + .04, s * (t / 2 + .045)), .008, metal, n=8, caps=False); d = -1 if x > w / 2 else 1; k.tube([(x, y + .04, s * (t / 2 + .045)), (x + d * .03, y + .042, s * (t / 2 + .05)), (x + d * .11, y + .036, s * (t / 2 + .048))], [.009, .009, .007], metal, n=8)
def pillow(k, w, h, t, mat, n=14, puff=.55, uv=None):
    """lying flat, its middle on x, z 0; y 0 its underside"""
    u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1)); e = 1 - .07 * (1 - np.abs(v) ** 2) ; f = 1 - .07 * (1 - np.abs(u) ** 2); b = np.clip((1 - u ** 4) * (1 - v ** 4), 0, 1) ** puff
    for s in (1, -1): P = np.stack([u * w / 2 * e, t / 2 + s * b * t / 2, -s * v * h / 2 * f], 2); k.net(P, mat, uv=uv)
def folds(k, w, h, mat, n=7, d=.03, seed=1, two=True, gather=1., seg=10, uv=None, lm=None, hem=0.):
    """cloth hung from y h, w wide, in folds: its hanging edge at z 0"""
    r = R(seed); m = n * 8; u = np.linspace(0, 1, m + 1); ph = np.cumsum(np.r_[0, r.uniform(.75, 1.25, m)]); ph = ph / ph[-1] * n * 2 * np.pi; am = np.interp(u, np.linspace(0, 1, n + 2), r.uniform(.7, 1.2, n + 2)); rows = []
    for j in range(seg + 1):
        v = j / seg; y = h * v; dr = (1 - v) * r.uniform(-.1, .1) * d; z = np.sin(ph + (1 - v) * .5 * np.sin(u * 5)) * d * am * (1 - .35 * v) + dr; x = (u - .5) * w * (gather + (1 - gather) * v) + np.sin(2 * ph) * d * .25; rows.append(np.stack([x, np.full(m + 1, y) - hem * np.cos(ph * .5) * (1 - v), z], 1))
    rows = np.array(rows); U = np.stack(np.meshgrid(np.linspace(0, w * 1.5, m + 1), np.linspace(0, h, seg + 1)), 2) if uv is None else uv; k.net(rows, mat, two=two, uv=U, lm=lm)
# ── the sofa set of dark wood, its backs of crossed bars and bows ──
def back(k, W, bays, y0, y1, mat, t=.035):
    """a back: posts, rails and in every bay two diagonals and four bows"""
    p, rl = .05, .05; k.box(-W / 2 - .01, y1 - rl, -t / 2 - .006, W / 2 + .01, y1, t / 2 + .006, mat, r=.005, grain='x'); k.box(-W / 2, y0, -t / 2, W / 2, y0 + rl, t / 2, mat, r=.003, grain='x'); bw = (W - p) / bays
    for i in range(bays + 1): k.box(-W / 2 + i * bw, y0, -t / 2, -W / 2 + i * bw + p, y1 - rl, t / 2, mat, r=.004, grain='y')
    for i in range(bays):
        x0, x1 = -W / 2 + i * bw + p, -W / 2 + (i + 1) * bw; a, b = y0 + rl, y1 - rl; cx, cy, w, h = (x0 + x1) / 2, (a + b) / 2, x1 - x0, b - a; f = .011
        ribbon(k, [(x0, a), (x1, b)], .024, -f, f, mat); ribbon(k, [(x0, b), (x1, a)], .024, -f, f - .001, mat); s = np.linspace(0, 1, 9)
        for sx in (-1, 1):
            for sy in (-1, 1):
                A, C, B = np.array([cx + sx * w / 2, cy]), np.array([cx + sx * w * .13, cy + sy * h * .13]), np.array([cx, cy + sy * h / 2]); q = [(1 - u) ** 2 * A + 2 * u * (1 - u) * C + u * u * B for u in s]; ribbon(k, q, .022, -f + .001, f - .002, mat)
def sofa(k, W=1.95, bays=3, mat='sofawood', D=.74, solid=True):
    H = .93; s = .41; pw = .06
    with k.at(0, 0, -D / 2 + .05, rx=-6): back(k, W - .1, bays, .46, H, mat)
    for sx in (-1, 1):
        x = sx * (W / 2 - pw / 2)
        for z in (-D / 2 + .045, D / 2 - .05): k.box(x - pw / 2, 0, z - pw / 2, x + pw / 2, .6, z + pw / 2, mat, r=.005, grain='y')
        k.box(x - .045, .6, -D / 2 + .01, x + .045, .635, D / 2 + .015, mat, r=.01, grain='z'); k.box(x - .018, .08, -D / 2 + .07, x + .018, .15, D / 2 - .08, mat, r=.003, grain='z'); k.box(x - .02, s - .1, -D / 2 + .07, x + .02, s, D / 2 - .08, mat, r=.003, grain='z')
        for z in np.linspace(-D / 2 + .16, D / 2 - .17, 4): k.box(x - .01, s, z - .02, x + .01, .6, z + .02, mat, grain='y', lm=0)
    n = bays; w = (W - 2 * pw) / n
    for i in range(n): k.box(-W / 2 + pw + i * w + .002, s - .022, -D / 2 + .06, -W / 2 + pw + (i + 1) * w - .002, s, D / 2 - .02, mat, r=.006, grain='x')
    k.box(-W / 2 + pw, s - .1, D / 2 - .06, W / 2 - pw, s - .022, D / 2 - .035, mat, r=.004, grain='x'); k.box(-W / 2 + pw, .3, -D / 2 + .05, W / 2 - pw, .46, -D / 2 + .075, mat, grain='x')
    if solid: k.solid((-W / 2, 0, -D / 2), (W / 2, .9, D / 2))
def turned(k, x, z, h, w, mat):
    """a small table's leg: square above, turned below"""
    k.box(x - w / 2, h * .62, z - w / 2, x + w / 2, h, z + w / 2, mat, r=.004, grain='y')
    with k.at(x, 0, z): a = w / 2; k.lathe([(a * .7, 0), (a * .8, .02), (a * .55, .035), (a * .8, h * .12), (a * .95, h * .3), (a * .7, h * .48), (a * .55, h * .52), (a * .95, h * .55), (a * .9, h * .58), (a * .6, h * .6), (a * .95, h * .62)], mat, 12)
def coffee(k, W=1.15, D=.62, H=.47, mat='sofawood'):
    a, b = W / 2 - .05, D / 2 - .05
    for x in (-a, a):
        for z in (-b, b): k.box(x - .03, 0, z - .03, x + .03, H - .05, z + .03, mat, r=.005, grain='y')
    for z in (-b, b): k.box(-a + .03, H - .13, z - .012, a - .03, H - .05, z + .012, mat, r=.003, grain='x'); k.box(-a + .03, .13, z - .012, a - .03, .165, z + .012, mat, r=.003, grain='x')
    for x in (-a, a): k.box(x - .012, H - .13, -b + .03, x + .012, H - .05, b - .03, mat, r=.003, grain='z'); k.box(x - .012, .13, -b + .03, x + .012, .165, b - .03, mat, r=.003, grain='z')
    for x in np.linspace(-a + .07, a - .07, 13): k.box(x - .022, .165, -b - .01, x + .022, .178, b + .01, mat, r=.002, grain='z', lm=0)
    # its top: a frame, and under the glass the same bars and bows as the sofa's back
    k.box(-W / 2, H - .05, -D / 2, W / 2, H - .012, -D / 2 + .07, mat, r=.005, grain='x'); k.box(-W / 2, H - .05, D / 2 - .07, W / 2, H - .012, D / 2, mat, r=.005, grain='x'); k.box(-W / 2, H - .05, -D / 2 + .07, -W / 2 + .07, H - .012, D / 2 - .07, mat, r=.004, grain='z'); k.box(W / 2 - .07, H - .05, -D / 2 + .07, W / 2, H - .012, D / 2 - .07, mat, r=.004, grain='z')
    k.box(-W / 2 + .06, H - .045, -D / 2 + .06, W / 2 - .06, H - .03, D / 2 - .06, mat, grain='x')
    with k.at(0, H - .03, 0, rx=-90):
        w, h = W - .14, D - .14; s = np.linspace(0, 1, 9)
        for cx in (-w / 4, w / 4):
            for q in ([(cx - w / 4, -h / 2), (cx + w / 4, h / 2)], [(cx - w / 4, h / 2), (cx + w / 4, -h / 2)]): ribbon(k, q, .022, 0, .014, mat)
            for sx in (-1, 1):
                for sy in (-1, 1): A, C, B = np.array([cx + sx * w / 4, 0]), np.array([cx + sx * w * .065, sy * h * .13]), np.array([cx, sy * h / 2]); ribbon(k, [(1 - u) ** 2 * A + 2 * u * (1 - u) * C + u * u * B for u in s], .02, 0, .0135, mat)
        k.box(-.02, -h / 2, 0, .02, h / 2, .0165, mat, grain='y', lm=0)
    k.box(-W / 2 + .004, H - .0115, -D / 2 + .004, W / 2 - .004, H - .0035, D / 2 - .004, 'glasstop', r=.002, lm=0); k.solid((-W / 2, 0, -D / 2), (W / 2, H, D / 2))
def cornertable(k, W=.56, H=.5, mat='sofawood'):
    a = W / 2 - .04
    for x in (-a, a):
        for z in (-a, a): k.box(x - .025, 0, z - .025, x + .025, H - .03, z + .025, mat, r=.004, grain='y')
    for s in (-a, a): k.box(-a + .025, H - .1, s - .011, a - .025, H - .03, s + .011, mat, r=.003, grain='x'); k.box(s - .011, H - .1, -a + .025, s + .011, H - .03, a - .025, mat, r=.003, grain='z')
    k.box(-a, .15, -a, a, .168, a, mat, r=.003, grain='x'); k.box(-W / 2, H - .03, -W / 2, W / 2, H, W / 2, mat, r=.007, grain='x'); k.solid((-W / 2, 0, -W / 2), (W / 2, H, W / 2))
def stool(k, W=.36, H=.44, mat='sofawood', D=None, turn=False):
    D = D or W; a, b = W / 2 - .035, D / 2 - .035
    for x in (-a, a):
        for z in (-b, b): turned(k, x, z, H - .03, .042, mat) if turn else k.box(x - .02, 0, z - .02, x + .02, H - .03, z + .02, mat, r=.004, grain='y')
    for s in (-1, 1): k.box(-a, H - .09, s * b - .01, a, H - .03, s * b + .01, mat, r=.003, grain='x', lm=0); k.box(s * a - .01, H - .09, -b, s * a + .01, H - .03, b, mat, r=.003, grain='z', lm=0); k.box(-a, .12, s * b - .009, a, .15, s * b + .009, mat, r=.003, grain='x', lm=0)
    k.box(-W / 2, H - .03, -D / 2, W / 2, H, D / 2, mat, r=.007, grain='x'); k.box(-W / 2 + .05, H, -D / 2 + .05, W / 2 - .05, H + .002, D / 2 - .05, mat, grain='x', lm=0)
def chair(k, mat='chairwood', seat=None, W=.43, D=.43, sh=.45, H=.95, slats=5):
    """the dining chair: slats down its back between two rails"""
    a, b = W / 2 - .02, D / 2 - .02
    for x in (-a, a): beam(k, (x, 0, b), (x * .97, sh - .02, b - .01), .036, .036, mat, up=(0, 0, 1), r=.004); beam(k, (x, 0, -b - .035), (x, sh, -b), .034, .036, mat, up=(0, 0, 1), r=.004); beam(k, (x, sh - .01, -b), (x * .97, H - .02, -b - .075), .032, .034, mat, up=(0, 0, 1), r=.004)
    for z in (b - .01, -b): k.box(-a, sh - .075, z - .01, a, sh - .02, z + .01, mat, r=.003, grain='x', lm=0)
    for x in (-a, a): k.box(x - .01, sh - .075, -b, x + .01, sh - .02, b, mat, r=.003, grain='z', lm=0); k.box(x - .009, .17, -b - .02, x + .009, .195, b, mat, r=.003, grain='z', lm=0)
    k.box(-a, .23, -b - .026, a, .255, -b - .008, mat, r=.003, grain='x', lm=0); k.box(-W / 2, sh - .02, -D / 2 + .01, W / 2, sh + .004, D / 2 + .012, seat or mat, r=.009, grain='z')
    z = lambda y: -b - .075 * (y - sh) / (H - sh - .02)
    for y, hh in ((H - .05, .07), (sh + .13, .035)): beam(k, (-a, y, z(y)), (a, y, z(y)), .02, hh, mat, r=.005)
    for x in np.linspace(-a + .06, a - .06, slats): beam(k, (x, sh + .14, z(sh + .14)), (x, H - .08, z(H - .08)), .01, .026, mat, up=(1, 0, 0), r=.002, lm=0)
    k.solid((-W / 2, 0, -D / 2 - .06), (W / 2, .9, D / 2))
def windsor(k, mat='honey'):
    """the round-backed chair with spindles"""
    k.box(-.21, .43, -.2, .21, .455, .21, mat, r=.012, grain='z')
    for x in (-1, 1):
        for z in (-1, 1): k.cyl((x * .15, .43, z * .14), (x * .2, 0, z * .2), .015, mat, r1=.011, n=10)
        k.cyl((x * .172, .2, -.165), (x * .172, .2, .165), .008, mat, n=8, caps=False)
    k.cyl((-.172, .2, 0), (.172, .2, 0), .008, mat, n=8, caps=False); t = np.linspace(0, math.pi, 25); hoop = [(.2 * math.cos(a) * (1.08 if .5 < a < 2.6 else 1), .455 + .52 * math.sin(a) ** .75, -.18 - .12 * math.sin(a) ** .75) for a in t]; k.tube(hoop, .011, mat, n=8)
    for i in range(7): x = -.135 + i * .045; h = .52 * (1 - (x / .216) ** 2) ** .38; k.cyl((x * .85, .455, -.18), (x * 1.06, .455 + h - .01, -.18 - .12 * h / .52), .0055, mat, n=6, caps=False)
    k.solid((-.21, 0, -.3), (.21, .9, .21))
