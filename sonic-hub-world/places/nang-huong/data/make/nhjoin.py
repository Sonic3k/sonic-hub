"""joinery: bars that bend, boards with eased edges, boards sawn out in a pattern"""
from nhsoft import *
import mapbox_earcut as _E
def sweep(k, P, a, b, mat, side=(1, 0, 0), c=.003, lm=0, caps=True, uv0=None):
    """a bar of the section a × b along the points P: a lies along side, b square to it; its long edges are taken off by c"""
    P = np.asarray(P, float); n = len(P); a_, b_ = np.broadcast_to(np.asarray(a, float), (n,)), np.broadcast_to(np.asarray(b, float), (n,)); t = np.gradient(P, axis=0) if n > 2 else np.tile(P[-1] - P[0], (n, 1)); t = nrm(t); s = np.tile(np.asarray(side, float), (n, 1)); s = nrm(s - (s * t).sum(1, keepdims=True) * t); q = np.cross(t, s); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; off = k.rng.random(2) * 3
    sec = lambda i: [(-1, -1 + 2 * c / b_[i]), (-1, 1 - 2 * c / b_[i]), (-1 + 2 * c / a_[i], 1), (1 - 2 * c / a_[i], 1), (1, 1 - 2 * c / b_[i]), (1, -1 + 2 * c / b_[i]), (1 - 2 * c / a_[i], -1), (-1 + 2 * c / a_[i], -1)]
    R = np.array([[P[i] + s[i] * u * a_[i] / 2 + q[i] * v * b_[i] / 2 for u, v in sec(i)] for i in range(n)]); w = 0.
    for j in range(8):
        e, f = R[:, j], R[:, (j + 1) % 8]; d = f - e; no = nrm(np.cross(t, d)); no = no * np.sign((no * ((e + f) / 2 - P)).sum(1).mean()); wd = np.linalg.norm(d, axis=1).mean(); V = np.concatenate([e, f]); U = np.concatenate([np.c_[L, np.full(n, w)], np.c_[L, np.full(n, w + wd)]]) + off; w += wd; i = np.arange(n - 1); T = np.concatenate([np.stack([i, i + 1, i + n + 1], 1), np.stack([i, i + n + 1, i + n], 1)]); x = np.cross(V[T[0, 1]] - V[T[0, 0]], V[T[0, 2]] - V[T[0, 0]]) @ no[0]; k.add(V, np.concatenate([no, no]), U, T if x > 0 else T[:, ::-1], mat, np.concatenate([np.c_[L, np.zeros(n)], np.c_[L, np.full(n, wd)]]) if lm and wd > .012 else None, lm)
    if caps:
        for i, d in ((0, -1), (n - 1, 1)): V = R[i]; T = np.array([[0, j, j + 1] for j in range(1, 7)]); x = np.cross(V[1] - V[0], V[2] - V[0]) @ t[i] * d; k.add(V, np.tile(t[i] * d, (8, 1)), np.zeros((8, 2)), T if x > 0 else T[:, ::-1], mat, lm=0)
def board(k, poly, y0, y1, mat, r=.004, lm=40, dip=None, under=True):
    """a board of the outline poly [(x, z)] lying from y0 to y1, its upper edge eased by r"""
    p = np.array(poly, float); A = ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; p = p if A < 0 else p[::-1]; n = len(p); d = np.roll(p, -1, 0) - p; d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; no = np.stack([-d[:, 1], d[:, 0]], 1); no = no * np.sign(((p - p.mean(0)) * no).sum()); vn = no + np.roll(no, 1, 0); vn /= np.linalg.norm(vn, axis=1)[:, None]; m = vn / np.maximum((vn * no).sum(1), .5)[:, None]; q = p - m * r
    T = _E.triangulate_float64(q, np.array([n], np.uint32)).reshape(-1, 3).astype(int); off = k.rng.random(2) * 3
    def cap(o, y, up): V = np.c_[o[:, 0], np.full(n, y), o[:, 1]]; s = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])[:, 1]; t = T.copy(); f = (s > 0) != up; t[f] = t[f][:, ::-1]; k.add(V, np.tile([0, 1 if up else -1, 0], (n, 1)), o + off, t, mat, o, lm)
    cap(q, y1, True); under and cap(p, y0, False); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[p, p[:1]], axis=0), axis=1))]
    for i in range(n):
        j = (i + 1) % n; a, b = np.array([no[i][0], 0, no[i][1]]), nrm(np.array([no[i][0], 1, no[i][1]])); smooth = np.linalg.norm(p[j] - p[i]) < .03; N0 = [np.array([vn[v][0], 0, vn[v][1]]) if smooth else a for v in (i, j)]
        for V, N in (([[p[i][0], y0, p[i][1]], [p[j][0], y0, p[j][1]], [p[j][0], y1 - r, p[j][1]], [p[i][0], y1 - r, p[i][1]]], [N0[0], N0[1], N0[1], N0[0]]), ([[p[i][0], y1 - r, p[i][1]], [p[j][0], y1 - r, p[j][1]], [q[j][0], y1, q[j][1]], [q[i][0], y1, q[i][1]]], [nrm(N0[0] + [0, 1, 0]), nrm(N0[1] + [0, 1, 0])] * 1 + [nrm(N0[1] + [0, 1, 0]), nrm(N0[0] + [0, 1, 0])])):
            V = np.array(V); x = np.cross(V[1] - V[0], V[2] - V[0]) @ a; k.add(V, N, [[s[i], 0], [s[i + 1], 0], [s[i + 1], .03], [s[i], .03]], [[0, 1, 2], [0, 2, 3]] if x > 0 else [[0, 2, 1], [0, 3, 2]], mat, lm=0)
def sawn(k, rings, z0, z1, mat, lm=60, back=None, step=None):
    """a board sawn out in a pattern: rings [[(x, y), …]], the first the board's own edge, the others its openings; from z0 to z1, its faces and the sides of every cut"""
    R = [np.asarray(r, float) for r in rings]; area = lambda p: ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; R = [r if (area(r) > 0) == (i == 0) else r[::-1] for i, r in enumerate(R)]; V = np.concatenate(R); T = _E.triangulate_float64(V, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); off = k.rng.random(2) * 3
    p, q = V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]; x = p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0]; T[x < 0] = T[x < 0][:, ::-1]; T = T[np.abs(x) > 1e-12]; n = len(V)
    for z, s in ((z1, 1), (z0, -1)): k.add(np.c_[V, np.full(n, z)], np.tile([0, 0, s], (n, 1)), V + off, T if s > 0 else T[:, ::-1], mat, V, lm)
    for r in R:
        m = len(r); d = np.roll(r, -1, 0) - r; d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; no = np.stack([d[:, 1], -d[:, 0]], 1); pv = np.roll(no, 1, 0); vn = no + pv; soft = (no * pv).sum(1) > .5; vn = np.where(soft[:, None], vn / np.maximum(np.linalg.norm(vn, axis=1), 1e-9)[:, None], no); vp = np.where(soft[:, None], vn, pv); i = np.arange(m); j = (i + 1) % m
        P = np.concatenate([np.c_[r, np.full(m, z0)], np.c_[r[j], np.full(m, z0)], np.c_[r[j], np.full(m, z1)], np.c_[r, np.full(m, z1)]]); a, b = np.c_[vn, np.zeros(m)], np.c_[vp[j], np.zeros(m)]; Q = np.concatenate([a, b, b, a]); k.add(P, Q, P[:, :2] + off, np.concatenate([np.stack([i, i + m, i + 2 * m], 1), np.stack([i, i + 2 * m, i + 3 * m], 1)]), mat, lm=0)
def slatchair(k, m='dinew', H=.975, seat=None):
    """the dining chair: five slats bowed with the back, a deep top rail, a solid seat (seen near in the film of 2/2023, all round the table on 4/7/2014); seat: its wood, when that is another"""
    W, Dp, sh = .44, .43, .455; a = W / 2 - .019; zb = -Dp / 2 + .012; Y = np.array([0, .12, .25, .36, .46, .56, .66, .77, .87, H - .012]); Z = zb + np.array([-.058, -.030, -.008, 0, .002, -.004, -.018, -.042, -.068, -.092]); z = lambda y: np.interp(y, Y, Z)
    for s in (-1, 1): sweep(k, [(s * a * (1.0 if y > .3 else 1.0), y, q) for y, q in zip(Y, Z)], .034, [.040, .040, .040, .042, .042, .040, .037, .034, .031, .028], m, c=.004)
    F = Dp / 2 - .045; [sweep(k, [(s * (a + .006), sh - .030, F), (s * (a + .006), .24, F + .004), (s * (a + .002), 0, F + .022)], [.040, .036, .028], [.040, .036, .028], m, c=.004) for s in (-1, 1)]
    # the seat: a board with rounded corners, hollowed a little, rails under it
    r = .035; f = Dp / 2 + .008; w1, w0 = W / 2 + .012, W / 2 - .002; o = [(-w0, zb - .012), (w0, zb - .012)] + [(w1 - r + r * math.sin(t), f - r + r * math.cos(t)) for t in np.linspace(math.pi / 2, 0, 5)] + [(-w1 + r - r * math.sin(t), f - r + r * math.cos(t)) for t in np.linspace(0, math.pi / 2, 5)]; board(k, o, sh - .026, sh, seat or m, r=.007, lm=60)
    k.box(-a + .017, sh - .074, F - .008, a - .012, sh - .026, F + .010, m, grain='x', lm=40, skip='xXY'); k.box(-a + .017, sh - .080, zb - .006, a - .017, sh - .026, zb + .012, m, grain='x', lm=40, skip='xXY'); [k.box(s * a - .009, sh - .074, zb + .02, s * a + .009, sh - .026, F - .018, m, grain='z', lm=40, skip='zZY') for s in (-1, 1)]
    [sweep(k, [(s * a, .215, z(.215) + .016), (s * (a + .004), .200, F - .014)], .018, .026, m, side=(1, 0, 0), c=.002) for s in (-1, 1)]
    # back: top rail bowed in plan, a low rail, five slats that follow the posts
    bow = lambda x: .018 * (1 - (x / a) ** 2); t = np.linspace(-1, 1, 9)
    sweep(k, [(q * (a + .016), H - .045, z(H - .045) - bow(q * a) - .001) for q in t], .092, .024, m, side=(0, 1, -.22), c=.005, lm=50); sweep(k, [(q * (a - .016), sh + .040, z(sh + .04) - bow(q * a) * .3) for q in t[1:-1]], .034, .020, m, side=(0, 1, 0), c=.003)
    for x in np.linspace(-a + .070, a - .070, 5): sweep(k, [(x * (1 + .05 * (y - .5)), y, z(y) - bow(x) * np.interp(y, [.5, H], [.3, 1])) for y in (.515, .60, .69, .78, .85, H - .088)], .030, .011, m, c=.002)
    k.solid((-W / 2, 0, -Dp / 2 - .1), (W / 2, .95, Dp / 2))
def table(k, W=1.50, Dp=.80, H=.75, m='dinew', glass='tableglass'):
    """the dining table: legs with a notch cut round them under the frame, a sheet of glass on top"""
    w, d = W / 2, Dp / 2; q = .072
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * (w - .012 - q / 2), sz * (d - .012 - q / 2); k.box(x - q / 2, H - .155, z - q / 2, x + q / 2, H - .026, z + q / 2, m, r=.005, grain='y', lm=40); k.box(x - q / 2 + .006, H - .167, z - q / 2 + .006, x + q / 2 - .006, H - .155, z + q / 2 - .006, m, lm=0)
            sweep(k, [(x, H - .167, z), (x, H - .180, z), (x, H - .30, z), (x, 0, z)], [q - .012, q, q - .002, q - .022], [q - .012, q, q - .002, q - .022], m, c=.006, lm=40)
    for s in (-1, 1): k.box(-w + .085, H - .115, s * (d - .032) - .011, w - .085, H - .026, s * (d - .032) + .011, m, r=.003, grain='x', lm=40); k.box(s * (w - .032) - .011, H - .115, -d + .085, s * (w - .032) + .011, H - .026, d - .085, m, r=.003, grain='z', lm=40)
    k.box(-w, H - .026, -d, w, H, d, m, r=.006, grain='x', lm=60); k.box(-w + .004, H + .0015, -d + .004, w - .004, H + .0095, d - .004, glass, r=.002, lm=60); k.solid((-w, 0, -d), (w, H, d))
