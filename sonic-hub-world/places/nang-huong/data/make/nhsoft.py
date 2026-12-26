"""upholstery: cushions with stitched furrows, bolsters, slabs that turn down at their end"""
from nhkitchen import *
def _lines(a, b, seams, step, near=(.004, .012, .026)):
    """where a cushion's net has its lines from a to b: every step metres, and close together at each seam"""
    p = set(np.linspace(a, b, max(3, int(round((b - a) / step)) + 1)))
    for s in seams: p = {q for q in p if abs(q - s) > near[-1] * 1.15} | {s} | {s + e * d for d in near for e in (-1, 1)}
    return np.array(sorted(q for q in p if a - 1e-9 <= q <= b + 1e-9))
def _dent(q, seams, w):
    o = np.zeros_like(q)
    for s in seams: o = np.maximum(o, np.exp(-np.abs(q - s) / w))
    return o
def tuft(k, x0, z0, x1, z1, y0, y1, mat, gx=(), gz=(), r=.035, puff=.012, deep=.012, belt=None, bulge=.006, crease=.0022, seed=1, lm=90, step=.045, skip='', dome=0.):
    """a cushion standing on y0: sides that swell a little, a rounded rim, a top quilted along gx and gz (metres), a stitched line round it at the height belt. skip: sides that are not seen, of xXzZ; dome: how much higher its middle lies than its rim"""
    rg = np.random.default_rng(seed); ph = rg.uniform(0, 6.28, 6); R_ = min(r, (x1 - x0) * .3, (z1 - z0) * .3); c = min(.05, R_ * 1.2)
    X, Z = _lines(x0 + R_, x1 - R_, gx, step), _lines(z0 + R_, z1 - R_, gz, step); cells = [np.array([x0, *gx, x1]), np.array([z0, *gz, z1])]
    def top(x, z):
        def bump(q, e): i = np.clip(np.searchsorted(e, q) - 1, 0, len(e) - 2); t = (q - e[i]) / (e[i + 1] - e[i]) * 2 - 1; return 1 - np.abs(t) ** 2.6
        a, b = bump(x, cells[0]), bump(z, cells[1]); d = np.maximum(_dent(x, gx, .010), _dent(z, gz, .010)); f = np.maximum(_dent(x, gx, .045), _dent(z, gz, .045)); w = np.sin(x * 61 + z * 23 + ph[0]) * np.sin(z * 71 - x * 19 + ph[1]) + .6 * np.sin(x * 113 - z * 47 + ph[2]) * np.sin(z * 97 + ph[3])
        q = 1 - np.abs((x - x0) / (x1 - x0) * 2 - 1) ** 3.2; p = 1 - np.abs((z - z0) / (z1 - z0) * 2 - 1) ** 3.2; return dome * np.clip(q, 0, 1) ** .6 * np.clip(p, 0, 1) ** .6 + puff * a * b - deep * d + crease * w * f + .0012 * np.sin(x * 21 + ph[4]) * np.sin(z * 17 + ph[5])
    # the rim: an outline walked round, from the foot up and over
    def outline(d):
        P, N = [], []; q = max(c - d, .002); a0, a1, b0, b1 = x0 + d, x1 - d, z0 + d, z1 - d
        for (cx, cz, t0), ln in zip(((a1 - q, b1 - q, 0), (a0 + q, b1 - q, 90), (a0 + q, b0 + q, 180), (a1 - q, b0 + q, 270)), ('Z', 'x', 'z', 'X')):
            for t in np.radians(np.linspace(t0, t0 + 90, 4)): P.append((cx + q * math.cos(t), cz + q * math.sin(t))); N.append((math.cos(t), math.sin(t)))
            nx = {'Z': (a1 - q, b1, a0 + q, b1, X[::-1]), 'z': (a0 + q, b0, a1 - q, b0, X), 'x': (a0, b1 - q, a0, b0 + q, Z[::-1]), 'X': (a1, b0 + q, a1, b1 - q, Z)}[ln]; L = nx[4][1:-1]
            for v in L: P.append((v, nx[1]) if ln in 'zZ' else (nx[0], v)); N.append({'Z': (0, 1), 'z': (0, -1), 'x': (-1, 0), 'X': (1, 0)}[ln])
        return np.array(P), np.array(N)
    H = y1 - y0 - R_; ys = [(0., 0.)] + [(t * H, bulge * math.sin(math.pi * t)) for t in (.12, .3, .5, .7, .88)]
    if belt is not None: b = belt - y0; o = lambda h: bulge * math.sin(math.pi * min(h / H, 1)); ys = [q for q in ys if abs(q[0] - b) > .02] + [(b - .010, o(b - .010)), (b - .0025, o(b) - .0022), (b + .0025, o(b) - .0022), (b + .010, o(b + .010))]
    ys = sorted(ys) + [(H + R_ * math.sin(t), -R_ * (1 - math.cos(t))) for t in np.radians((0, 22, 42, 60, 76, 90))]; rows = []
    for h, out in ys:
        P, N = outline(-out if out < 0 else 0); P = P + N * max(out, 0); rows.append(np.stack([P[:, 0], np.full(len(P), y0 + h), P[:, 1]], 1)[::-1])
    rows = np.array(rows); e = rows[-1]; rows[-1, :, 1] += top(e[:, 0], e[:, 2]) * .85; rows[-2, :, 1] += top(e[:, 0], e[:, 2]) * .35
    du = np.roll(rows, -1, 1) - np.roll(rows, 1, 1); dv = np.gradient(rows, axis=0); N = nrm(np.cross(du, dv)); k.ring(rows, N, mat, lm=lm)
    x, z = np.meshgrid(X, Z[::-1]); k.net(np.stack([x, y1 + top(x, z), z], -1), mat, lm=lm)
def bolster(k, x0, x1, prof, mat, r=.05, lm=80, seams=(), step=.06, wob=.002, seed=1, crease=.003):
    """a stuffed shape drawn out along x: prof its outline [(z, y), …] anticlockwise seen from +x, its ends rounded by r; seams: stitched creases across it"""
    p = np.array(prof, float); c = p.mean(0); L = x1 - x0; rg = np.random.default_rng(seed); ph = rg.uniform(0, 6.28, 4); T = sorted({*np.linspace(r, L - r, max(3, int(L / step))), *(r * (1 - math.cos(t)) for t in np.radians((8, 26, 45, 64, 82))), *(L - r * (1 - math.cos(t)) for t in np.radians((8, 26, 45, 64, 82)))}); big = np.linalg.norm(p - c, axis=1); ax = np.linalg.svd(p - c, full_matrices=False)[2]; half = np.abs((p - c) @ ax.T).max(0); rows = []
    for t in T:
        e = min(t, L - t); q = r * (1 - math.sqrt(max(0, 1 - (1 - min(e / r, 1)) ** 2))); g = np.clip(1 - q / half, .05, 1); w = wob * np.sin(t * 23 + np.arange(len(p)) * .9 + ph[0]) + crease * np.exp(-e / .05) * np.sin(np.arange(len(p)) * 2.3 + ph[1]) * (e > r * .3); s = sum(np.exp(-((t - v) / .008) ** 2) for v in seams) * .008; o = c + (((p - c) @ ax.T) * g) @ ax + (p - c) * ((w - s) / big)[:, None]; rows.append(np.stack([np.full(len(p), x0 + t), o[:, 1], o[:, 0]], 1))
    rows = np.array(rows); du = np.roll(rows, -1, 1) - np.roll(rows, 1, 1); dv = np.gradient(rows, axis=0); N = nrm(np.cross(du, dv)); s = np.sign(((rows - rows.mean(1, keepdims=True)) * N)[2:-2].sum()); k.ring(rows, N * s, mat, lm=lm, flip=s < 0)
    for i, d in ((0, -1), (len(T) - 1, 1)): q = rows[i]; m = q.mean(0); n = len(q); t_ = np.array([[0, 1 + j, 1 + (j + 1) % n] for j in range(n)]); v = np.cross(q[1] - m, q[2] - m)[0]; k.add(np.concatenate([[m], q]), np.tile([d, 0, 0], (n + 1, 1)), np.zeros((n + 1, 2)), t_ if v * d > 0 else t_[:, ::-1], mat, lm=0)
def cushion(k, w, h, t, mat, seed=1, n=18, uv=None, flat=.55, full=2.6, soft=1.):
    """a scatter cushion lying flat, its middle on x, z 0, y 0 its underside: plump, its seam drawn in between the corners; flat: how much of its fullness lies above the seam; full: how far out it is as thick as in its middle (a folded quilt: 9); soft: how deep its creases are"""
    q = np.sin(np.linspace(-1, 1, n + 1) * np.pi / 2); u, v = np.meshgrid(q, q); rg = np.random.default_rng(seed); p = rg.uniform(0, 6.28, 6); b = np.clip((1 - np.abs(u) ** full) * (1 - np.abs(v) ** full), 0, 1) ** .52; pin = .075 if full < 4 else .012; e, f = 1 - pin * (1 - v ** 2), 1 - pin * (1 - u ** 2); c = (np.abs(u) * np.abs(v)) ** 1.5
    wr = (.009 * np.sin(u * 5 + p[0]) * np.sin(v * 4 + p[1]) + .005 * np.sin((u + v) * 9 + p[2]) + .006 * c * np.sin(np.arctan2(v, u) * 14 + p[4])) * (b * (1.15 - b) * 4 if full < 4 else b) * soft; rim = t * (1 - flat) + .012 * np.sin(u * 2.2 + p[3]) * np.sin(v * 1.9 + p[0])
    for s, a in ((1, flat), (-1, 1 - flat)): k.net(np.stack([u * w / 2 * e, rim + s * b * t * a + wr * (s > 0), -s * v * h / 2 * f], 2), mat, lm=60, uv=uv)
def oval(z0, z1, y0, y1, n=22, p=2.6, lean=0.):
    """a plump rounded outline in (z, y); lean: how far its top leans toward +z"""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False); c, s = np.cos(a), np.sin(a); f = lambda v: np.sign(v) * np.abs(v) ** (2 / p); z = (z0 + z1) / 2 + (z1 - z0) / 2 * f(c); y = (y0 + y1) / 2 + (y1 - y0) / 2 * f(s); return [(u + lean * (v - y0) / (y1 - y0), v) for u, v in zip(z, y)][::-1]
def elslab(k, x0, x1, zb, zf, y0, y1, t, mat, r=.055, lm=60, e=.026):
    """a padded slab over an arm that turns down before it to the floor: from zb (the back) to zf (the front, −z), t thick; its long edges rounded by e"""
    ri = .022; A = np.linspace(0, math.pi / 2, 7); P = [(zb, y1), (zf + r, y1)] + [(zf + r - r * math.sin(a), y1 - r + r * math.cos(a)) for a in A[1:]] + [(zf, y0), (zf + t, y0)] + [(zf + t + ri - ri * math.cos(a), y1 - t - ri + ri * math.sin(a)) for a in np.linspace(0, math.pi / 2, 4)] + [(zb, y1 - t)]; P = np.array(P); n = len(P)
    d = np.roll(P, -1, 0) - P; ln = np.linalg.norm(d, axis=1); d = d / np.maximum(ln, 1e-9)[:, None]; no = np.stack([d[:, 1], -d[:, 0]], 1); vn = no + np.roll(no, 1, 0); vn /= np.linalg.norm(vn, axis=1)[:, None]; m = vn / np.maximum((vn * no).sum(1), .5)[:, None]; s = np.sign(((P - P.mean(0)) * m).sum()); m, vn, no = m * s, vn * s, no * s; import mapbox_earcut as E
    T = np.radians((90, 66, 42, 20, 0)); rows = [(x0 + e * (1 - math.sin(a)), e * (1 - math.cos(a)), -math.sin(a), math.cos(a)) for a in T] + [(x1 - e * (1 - math.sin(a)), e * (1 - math.cos(a)), math.sin(a), math.cos(a)) for a in T[::-1]]; R_ = [np.c_[np.full(n, x), (P - m * q)[:, 1], (P - m * q)[:, 0]] for x, q, _, _ in rows]
    for i in range(n):
        j = (i + 1) % n; L = ln[i]
        if L < 1e-6: continue
        smooth = L < .03; na, nb = (vn[i], vn[j]) if smooth else (no[i], no[i]); nn = np.array([0, no[i][1], no[i][0]])
        for a in range(len(rows) - 1):
            q = np.array([R_[a][i], R_[a + 1][i], R_[a + 1][j], R_[a][j]]); N = np.array([[sx, v[1] * c, v[0] * c] for v, (_, _, sx, c) in ((na, rows[a]), (na, rows[a + 1]), (nb, rows[a + 1]), (nb, rows[a]))]); w = np.cross(q[1] - q[0], q[3] - q[0]) @ N.sum(0); u = np.array([[q_[0], 0] for q_ in q]); u[2:, 1] = L; k.add(q, N, u, [[0, 1, 2], [0, 2, 3]] if w > 0 else [[0, 2, 1], [0, 3, 2]], mat, u if a == 4 and L > .012 else None, lm)
    Q = P - m * e; T_ = E.triangulate_float64(Q, np.array([n], np.uint32)).reshape(-1, 3).astype(int)
    for x, sx in ((x0, -1), (x1, 1)): q = np.c_[np.full(n, x), Q[:, 1], Q[:, 0]]; w = np.cross(q[T_[:, 1]] - q[T_[:, 0]], q[T_[:, 2]] - q[T_[:, 0]])[:, 0]; t_ = T_.copy(); f = (w * sx) < 0; t_[f] = t_[f][:, ::-1]; k.add(q, np.tile([sx, 0, 0], (n, 1)), Q, t_, mat, Q, lm)
def turned(P, c, a):
    """an outline in (z, y) turned by a degrees round its middle, which comes to c"""
    P = np.array(P, float); m = (P.max(0) + P.min(0)) / 2; q = np.radians(a); x, y = (P - m).T; return [(c[0] + u * math.cos(q) - v * math.sin(q), c[1] + u * math.sin(q) + v * math.cos(q)) for u, v in zip(x, y)]
def seat(k, x0, x1, zf, zc, Z1, ph, xa=.28, xw=.22, m='leather2', arm=(0, 0)):
    """the beige corner sofa: x1 its arm by the door, x0 the window's end; zf the front of the long seat, zc of the chaise, Z1 its back (19/11/2013: the headrests laid forward; 4/7/2014: all but one of them raised; 25/9/2016: all upright; forward again in 2023). The arm's three squares pull out as stools (2/2/2014, 13/3/2019); arm: how far the door's arm has been shoved from its seat"""
    ZA = zf + .95; cw = .90; xc = x0 + cw; xi = x1 - xa; bays = np.linspace(xc, xi, 4); xe = xi + min(0, arm[0]); yb, ys, yt = .048, .225, .372; up = {'moi': (0, 1, 2, 3), 'he14': (0, 2, 3), 'n16': (0, 1, 2, 3)}.get(ph, ()); w = 'leatherd2'
    # what it stands on, and the plain band under the cushions
    k.box(x0 + .015, yb, zf + .030, xe - .001, ys, ZA - .02, m, r=.012, lm=60); k.box(x0 + .015, yb, zc + .04, xc - .040, ys, zf + .08, m, r=.012, lm=60); [k.box(x - .0015, yb + .004, zf + .0285, x + .0015, ys, zf + .032, w, lm=0) for x in bays[1:3]]; k.box(xc + .004, ys - .012, zf + .024, xe, ys + .004, zf + .038, w, lm=0); k.box(x0 + .03, ys - .012, zc + .030, xc - .032, ys + .004, zc + .044, w, lm=0); k.box(xc - .046, ys - .012, zc + .04, xc - .032, ys + .004, zf + .04, w, lm=0)
    for a, b, c, d in ((xe + .01, zf + .030 + arm[1], xe + xa - .01, zf + .150 + arm[1]), (xe + .01, ZA - .14 + arm[1], xe + xa - .01, ZA - .02 + arm[1]), (x0 + .02, zc + .03, x0 + .27, zc + .15), (xc - .28, zc + .03, xc - .03, zc + .15), (x0 + .02, ZA - .14, x0 + .27, ZA - .02), (bays[1] - .1, zf + .05, bays[1] + .1, zf + .17)): k.box(a, .012, b, c, yb, d, 'gloss', r=.003, lm=0); k.box(a, 0, b, c, .012, d, 'chrome', r=.002, lm=0)
    # three seats, each quilted in three by two; the chaise in three by five
    for i in range(3): a, b = bays[i], min(bays[i + 1], xe); tuft(k, a + .003, zf, b - .003, Z1 - .27, ys, yt, m, [a + (b - a) * q for q in (.34, .67)], [zf + .31], r=.028, belt=yt - .030, seed=3 + i, dome=.045)
    L = Z1 - .27 - zc; tuft(k, x0 + .012, zc, xc - .003, Z1 - .27, ys, yt + .012, m, [x0 + .012 + (cw - .015) * q for q in (.33, .67)], [zc + .30 + i * (L - .30) / 4 for i in range(4)], r=.028, belt=yt - .018, seed=9, dome=.036)
    # backs: a leaning pad in each bay, and the headrest over it
    E = [x0 + xw, *bays]; zb = Z1 - .02
    for i in range(4):
        a, b = E[i] + .003, E[i + 1] - .003; pad = [(ZA - .03, .39), (zb - .500, .39), (zb - .512, .425), (zb - .506, .465), (zb - .482, .505), (zb - .448, .538), (zb - .408, .562), (zb - .362, .578), (zb - .30, .588), (zb - .16, .590), (ZA - .03, .585), (ZA - .006, .55), (ZA - .006, .44)][::-1]; bolster(k, a, b, pad, m, r=.035, seed=20 + i)
        if i in up: P = turned(oval(0, .345, 0, .140, 30, 2.7), (zb - .230, .706) if ph != 'n16' else (zb - .212, .742), 31 if ph != 'n16' else 56); bolster(k, a, b, P, m, r=.030, seed=30 + i, seams=(.026, b - a - .026)); [k.cyl((x, .59, zb - .19), (x, .68, zb - .19), .007, 'chrome', n=8, caps=False) for x in (a + .10, b - .10)]
        else: P = turned(oval(0, .345, 0, .148, 30, 2.6), (zb - .226, .634), 0); bolster(k, a - .002, b + (.05 if i == 3 else .002), P, m, r=.050, seed=30 + i, seams=(.036, b - a - .036 + (.05 if i == 3 else 0)))
    k.box(x0 + xw - .02, .10, ZA - .08, xe, .575, ZA, m, r=.02, lm=30)
    # the arm by the door: a slab turned down before it, three padded squares let in outside
    ya = .540; X0, Z0, zw, za = xi, x1, zf, ZA; xi, x1, zf, ZA = xi + arm[0], x1 + arm[0], zf + arm[1], ZA + arm[1]; elslab(k, xi, x1, ZA, zf + .020, yb, ya, .075, m, r=.045); d = (ZA - zf - .102) / 3
    if ph in ('moi', 'n19'): k.box(xi + .004, yb, zf + .085, xi + .030, ya - .07, ZA - .004, w, lm=40); k.box(xi + .030, yb, zf + .085, x1 - .004, yb + .022, ZA - .004, w, lm=40); k.box(xi + .030, yb, ZA - .024, x1 - .004, ya - .07, ZA - .004, w, lm=40)
    else:
        k.box(xi + .004, yb, zf + .085, x1 - .034, ya - .07, ZA - .004, w, lm=40)
        for i in range(3):
            with k.at(x1 - .036, 0, zf + .098 + d * (i + .5), rz=-90): tuft(k, -(ya - .096), -(d - .012) / 2, -(yb + .012), (d - .012) / 2, 0, .032, m, r=.018, puff=.006, bulge=.002, lm=60, seed=40 + i, step=.08)
    for i in range(2):
        with k.at(xi + .012, 0, zf + .20 + .225 * i, rz=90): tuft(k, .33, -.104, ya - .083, .104, 0, .020, m, r=.014, puff=.004, bulge=.002, lm=60, seed=60 + i, step=.08)
    xi, x1, zf, ZA = X0, Z0, zw, za
    # the low arm at the window, two squares let in on the seat's side
    ze = zc + .9635; yw = .540; elslab(k, x0 - .005, x0 + xw - .02, ZA, ze, .30, yw, .07, m); k.box(x0 + .002, .30, ze + .05, x0 + xw - .045, yw - .06, ZA - .004, w, lm=30); d = (Z1 - .30 - ze - .07) / 2
    for i in range(2):
        with k.at(x0 + xw - .050, 0, ze + .078 + d * (i + .5), rz=-90): tuft(k, -(yw - .078), -(d - .016) / 2, -.415, (d - .016) / 2, 0, .022, m, r=.014, puff=.004, bulge=.002, lm=60, seed=50 + i, step=.08)
    k.solid((x0, 0, zf - .02), (x1, .9, max(Z1, ZA))); k.solid((x0, 0, zc), (xc, .6, zf + .05))
