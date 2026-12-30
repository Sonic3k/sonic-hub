"""Helpers for the school: walls with openings of any outline, mouldings, leaves of doors and windows. A wall is laid in a frame of its own: x along it to the right as one faces it, y up, its face at z 0, the wall behind it (z < 0)."""
import sys, math, numpy as np; sys.path.insert(0, '/home/claude/sch/make')
from kit import *
import mapbox_earcut as _E
def arch(x0, x1, y0, ys, yc, n=12):
    """an opening's outline, anticlockwise from its lower left: sides up to ys, a flat arch up to yc"""
    w = (x1 - x0) / 2; h = yc - ys
    if h < 1e-4: return [(x0, y0), (x1, y0), (x1, ys), (x0, ys)]
    R = (h * h + w * w) / (2 * h); cy = yc - R; a = math.asin(min(1, w / R)); c = (x0 + x1) / 2
    return [(x0, y0), (x1, y0)] + [(c + R * math.sin(t), cy + R * math.cos(t)) for t in np.linspace(a, -a, n + 1)]
def arcpts(x0, x1, ys, yc, n=14):
    w = (x1 - x0) / 2; h = yc - ys; R = (h * h + w * w) / (2 * h); cy = yc - R; a = math.asin(min(1, w / R)); c = (x0 + x1) / 2; return [(c + R * math.sin(t), cy + R * math.cos(t)) for t in np.linspace(-a, a, n + 1)]
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def poly(k, outer, holes, mat, z=0., back=False, lm=None, uv=None):
    """a flat piece with holes, seen from the front (z+); back: from behind"""
    R = [np.array(outer, float)] + [np.array(h, float) for h in holes]; V = np.concatenate(R); T = _E.triangulate_float64(V, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); keep = abs(s) > 1e-9; T, s = T[keep], s[keep]; T[s < 0] = T[s < 0][:, ::-1]; n = [0, 0, 1.]
    L = V.copy()
    if back: T = T[:, ::-1]; n = [0, 0, -1.]; L = V * [-1, 1]
    k.add(np.c_[V, np.full(len(V), z)], np.tile(n, (len(V), 1)), (L + k.rng.random(2) * 3) if uv is None else uv, T, mat, L, lm)
def reveal(k, hole, z0, z1, mat, lm=None, skip=()):
    """the inner sides of an opening, from z0 (front) to z1 (behind)"""
    H = np.array(hole, float); n = len(H); i = 0
    while i < n:                                                # runs of nearly straight-on edges share one skin
        run = [i]; 
        while run[-1] + 1 < n:
            a = H[(run[-1] + 1) % n] - H[run[-1]]; b = H[(run[-1] + 2) % n] - H[(run[-1] + 1) % n]; ca = a @ b / max(1e-9, np.hypot(*a) * np.hypot(*b))
            if ca < .92: break
            run.append(run[-1] + 1)
        P = np.array([H[j % n] for j in run] + [H[(run[-1] + 1) % n]]); d = np.diff(P, axis=0); ln = np.hypot(d[:, 0], d[:, 1]); s = np.r_[0, np.cumsum(ln)]; fn = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(ln, 1e-9)[:, None]; vn = np.r_[fn[:1], (fn[1:] + fn[:-1]) / 2, fn[-1:]]; vn = nrm(vn); m = len(P)
        if s[-1] > 1e-4 and i not in skip:
            A = np.c_[P, np.full(m, z0)]; B = np.c_[P, np.full(m, z1)]; N = np.c_[vn, np.zeros(m)]; L = np.r_[np.c_[s, np.zeros(m)], np.c_[s, np.full(m, abs(z1 - z0))]]; T = [t for j in range(m - 1) for t in ([j, j + 1, m + j + 1], [j, m + j + 1, m + j])]; T = np.array(T); a, b, c = (np.r_[A, B][T[0]][q] for q in range(3))
            if np.cross(b - a, c - a) @ np.r_[fn[0], 0] < 0: T = T[:, ::-1]
            k.add(np.r_[A, B], np.r_[N, N], L[:, ::-1] + k.rng.random(2) * 3, T, mat, L, lm)
        i = run[-1] + 1
def wall(k, outer, holes, mat, T=.5, inner=None, lm=None, rev=None, lmr=None, ilm=None, skip=()):
    """a wall's face with its openings and their sides; inner: what its other face wears (none: not drawn)"""
    poly(k, outer, holes, mat, 0, lm=lm); [reveal(k, h, 0, -T, rev or mat, lmr or lm, skip) for h in holes]
    if inner: poly(k, outer, holes, inner, -T, True, lm=ilm or lm)
def band(k, pts, w, d, mat, z=0., side=0., closed=False, lm=0):
    """a moulding along a line on the wall: w wide (side 0: about the line, 1: all of it outward of it, to the left of its run), d thick"""
    P = np.array(pts, float); n = len(P); t = np.zeros_like(P); t[1:-1] = nrm(P[2:] - P[1:-1]) + nrm(P[1:-1] - P[:-2]); t[0] = P[1] - P[0]; t[-1] = P[-1] - P[-2]; t = nrm(t); nn = np.stack([-t[:, 1], t[:, 0]], 1); a = P + nn * w * (.5 + side / 2); b = P - nn * w * (.5 - side / 2)
    f = lambda q, zz: np.c_[q, np.full(n, zz)]; rows = [(f(b, z), f(b, z + d), -nn), (f(b, z + d), f(a, z + d), None), (f(a, z + d), f(a, z), nn)]
    for A, B, N in rows:
        Q = np.r_[A, B]; N3 = np.tile([0, 0, 1.], (2 * n, 1)) if N is None else np.r_[np.c_[N, np.zeros(n)], np.c_[N, np.zeros(n)]]; T = np.array([q for j in range(n - 1) for q in ([j, j + 1, n + j + 1], [j, n + j + 1, n + j])]); c = np.cross(Q[T[0][1]] - Q[T[0][0]], Q[T[0][2]] - Q[T[0][0]])
        if c @ N3[0] < 0: T = T[:, ::-1]
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k.add(Q, N3, np.r_[np.c_[s, np.zeros(n)], np.c_[s, np.full(n, w)]], T, mat, None, 0)
def prism(k, pts, x0, x1, mat, lm=0, ends=True):
    """an outline in (z, y) run along x from x0 to x1"""
    P = np.array(pts, float); A = ((P[:, 0] * np.roll(P[:, 1], -1)) - (np.roll(P[:, 0], -1) * P[:, 1])).sum(); P = P[::-1] if A < 0 else P; n = len(P)                                     # anticlockwise in (z, y)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; d = b - a; l = np.hypot(*d)
        if l < 1e-6: continue
        N = np.array([0, -d[0], d[1]]) / l; ch = lm and l * lm >= 1.2; m = 1 if ch or x1 - x0 < .9 else min(140, int(math.ceil((x1 - x0) / .62)))                             # (too narrow for a chart: it takes its light on corners, and then on enough of them)
        X = np.linspace(x0, x1, m + 1); Q = np.r_[np.c_[X, np.full(m + 1, a[1]), np.full(m + 1, a[0])], np.c_[X, np.full(m + 1, b[1]), np.full(m + 1, b[0])]]; L = np.r_[np.c_[X - x0, np.zeros(m + 1)], np.c_[X - x0, np.full(m + 1, l)]]; T = np.array([t for j in range(m) for t in ([j, j + 1, m + j + 2], [j, m + j + 2, m + j + 1])])
        if np.cross(Q[1] - Q[0], Q[m + 2] - Q[0]) @ N < 0: T = T[:, ::-1]
        k.add(Q, np.tile(N, (2 * m + 2, 1)), L + k.rng.random(2) * 3, T, mat, L if ch else None, lm if ch else 0)
    if ends:
        T = _E.triangulate_float64(P, np.array([n], np.uint32)).reshape(-1, 3).astype(int)
        for x, s in ((x0, -1), (x1, 1)):
            Q = np.c_[np.full(n, x), P[:, 1], P[:, 0]]; t = T.copy(); a, b, c = Q[t[:, 0]], Q[t[:, 1]], Q[t[:, 2]]; q = np.cross(b - a, c - a)[:, 0]; t[q * s < 0] = t[q * s < 0][:, ::-1]; k.add(Q, np.tile([s, 0, 0], (n, 1)), P, t, mat, P if lm else None, lm)
def pic(k, x0, y0, x1, y1, mat, z=0., lm=None, two=False, uv=((0, 0), (1, 0), (1, 1), (0, 1))):
    """a picture on a wall"""
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z); k.quad(a, b, c, d, mat, uv, lm)
    if two: k.quad(b, a, d, c, mat, (uv[1], uv[0], uv[3], uv[2]), lm)
def leaf(k, w, h, mat, t=.045, y0=0., edge='mt#33211d', lm=0, back=None):
    """a leaf hung at x 0, reaching to x w: a picture on either face"""
    g = [(0, 0), (1, 0), (1, 1), (0, 1)]; k.quad((0, y0, t / 2), (w, y0, t / 2), (w, y0 + h, t / 2), (0, y0 + h, t / 2), mat, g, lm); k.quad((w, y0, -t / 2), (0, y0, -t / 2), (0, y0 + h, -t / 2), (w, y0 + h, -t / 2), back or mat, [(1, 0), (0, 0), (0, 1), (1, 1)], lm)
    k.box(0, y0, -t / 2, w, y0 + h, t / 2, edge, skip='zZ', lm=0)
def frame(k, x0, y0, x1, y1, w, d, mat, z=0., bottom=True):
    """four bars round an opening, their faces at z"""
    k.box(x0, y0, z - d, x0 + w, y1, z, mat, lm=0); k.box(x1 - w, y0, z - d, x1, y1, z, mat, lm=0); k.box(x0 + w, y1 - w, z - d, x1 - w, y1, z, mat, lm=0)
    if bottom: k.box(x0 + w, y0, z - d, x1 - w, y0 + w, z, mat, lm=0)
def ringbox(k, x0, y0, x1, y1, w, d, mat, z=0.):
    """a flat square ring standing out d from the wall"""
    k.box(x0, y0, z, x0 + w, y1, z + d, mat, skip='z', lm=0); k.box(x1 - w, y0, z, x1, y1, z + d, mat, skip='z', lm=0); k.box(x0 + w, y0, z, x1 - w, y0 + w, z + d, mat, skip='zxX', lm=0); k.box(x0 + w, y1 - w, z, x1 - w, y1, z + d, mat, skip='zxX', lm=0)
def rail(k, x0, x1, y0, y1, mat, n=9, z=0., t=.014, top=.04, scroll=False):
    """an iron rail: bars between two rods, a pipe on top; scroll: curls under the pipe"""
    k.box(x0, y1 - top, z - top / 2, x1, y1, z + top / 2, mat, lm=0); k.box(x0, y0, z - t, x1, y0 + t * 1.6, z + t, mat, lm=0)
    for x in np.linspace(x0, x1, n + 2)[1:-1]: k.box(x - t / 2, y0, z - t / 2, x + t / 2, y1 - top, z + t / 2, mat, skip='yY', lm=0)
    if scroll:
        yy = y1 - top - .15; k.box(x0, yy - .16, z - t / 2, x1, yy - .16 + t, z + t / 2, mat, lm=0); q = np.linspace(x0, x1, n + 2)
        for a, b in zip(q[:-1], q[1:]):
            for s, x in ((1, a + (b - a) * .28), (-1, b - (b - a) * .28)): th = np.linspace(-math.pi * .5, math.pi * 1.05, 8); k.tube([(x + s * math.cos(v) * (b - a) * .20 * (1 - .25 * i / 8), yy - .01 + math.sin(v) * .062, z) for i, v in enumerate(th)], t * .36, mat, n=3, caps=False)
def far(k): return k.X[-1]
def round_(k, P, N, m, **o):
    """a ring whose faces look the way its normals do, whichever way its rows were laid"""
    P, N = np.asarray(P, float), np.asarray(N, float); a, b, c = P[:-1], np.roll(P[:-1], -1, 1), np.roll(P[1:], -1, 1); k.ring(P, N, m, lm=0, flip=bool((np.cross(b - a, c - a) * (N[:-1] + N[1:])).sum() < 0), **o)
def bag(k, c, pocket, w=.225, d=.155, h=.125, sag=.22):
    """a school bag lying on its back: soft cloth, round-cornered seen from above, flat below, higher at the end where the books are, a pocket on it with its zip, two straps and a loop to hang it by; w, d: half its length and width"""
    t = np.linspace(0, 2 * np.pi, 22, endpoint=False); sq = lambda v, p: np.sign(v) * np.abs(v) ** p; m = 'cl#' + c; s_ = 'cl#131417'; a, b = w / .225, d / .155
    def pad(w, d, h, y0, m, e=.55, sag=.0, cx=0., cz=0.):
        R = [(.90, 0), (1., .22), (1., .52), (.93, .80), (.74, .95), (.40, 1.), (.06, 1.)]; P = np.array([[(cx + w * r * float(sq(np.cos(q), e)), y0 + h * f * (1 + sag * float(np.cos(q)) * r) + .008 * math.sin(q * 3 + r * 5) * (f > .3) * r * (r > .5), cz + d * r * float(sq(np.sin(q), e))) for q in t] for r, f in R]); N = nrm(np.cross(np.roll(P, -1, 1) - np.roll(P, 1, 1), np.gradient(P, axis=0))); N = N * np.sign(((P[1:4] - P[1:4].mean(1, keepdims=True)) * N[1:4]).sum(-1).mean()); N[-2:] = [0, 1, 0]; round_(k, P, N, m); q = P[-1].mean(0); j = len(t); k.add(np.r_[P[-1], [q]], np.tile([0, 1., 0], (j + 1, 1)), np.zeros((j + 1, 2)), [[i, j, (i + 1) % j] for i in range(j)], m)
    pad(w, d, h, 0, m, .6, sag); pad(.120 * a, .115 * b, .040, h - .013, 'cl#' + pocket, .5, .1, -.05 * a, .0); k.tube([(-.13 * a, h + .010, .1135 * b), (-.05 * a, h + .012, .1155 * b), (.03 * a, h + .014, .1135 * b)], .0035, 'mt#8d8f92', n=4)
    for s in (-1, 1): k.tube([(.17 * a, h * .92, s * .06 * b), (.235 * a, h * .86, s * .075 * b), (.275 * a, h * .58, s * .095 * b), (.285 * a, h * .26, s * .115 * b), (.255 * a, .012, s * .145 * b), (.16 * a, .010, s * .18 * b), (.02 * a, .010, s * .185 * b), (-.12 * a, .03, s * .165 * b)], .011, s_, n=5)
    k.tube([(.215 * a, h, -.03), (.25 * a, h + .04, 0), (.215 * a, h, .03)], .007, s_, n=4)
