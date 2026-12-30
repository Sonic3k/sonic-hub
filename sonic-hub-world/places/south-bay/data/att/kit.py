"""Shapes for a place, laid down in metres (x right, y up, z towards the reader; a face is seen from the side its
corners run anticlockwise). Every shape knows how its skin lies flat, so its light map comes out of the shape itself:
a big face gets a chart of its own, a small thing carries its light on its corners (lm=0).
    g = Kit(); with g.at(1, 0, 2, ry=90): g.box(0, 0, 0, .4, .7, .3, 'wood', r=.004)"""
import numpy as np, math
from contextlib import contextmanager
def rot(ax, d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a); m = np.eye(4)
    i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[ax]; m[i, i] = m[j, j] = c; m[i, j] = -s; m[j, i] = s; return m
def was_none(x): return x is None
def hexlin(h): c = np.array([int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def nrm(v): v = np.asarray(v, float); l = np.linalg.norm(v, axis=-1, keepdims=True); return v / np.where(l < 1e-12, 1, l)
class Kit:
    def __init__(g, lm=48, small=.05, seed=5):
        g.P, g.N, g.U, g.L, g.C, g.T, g.M = [], [], [], [], [], [], []      # points, normals, picture's uv (metres), light uv (metres in its chart), chart, triangles, material of each triangle
        g.nv = 0; g.mats = {}; g.charts = []; g.X = [np.eye(4)]; g.lm = lm; g.small = small; g.rng = np.random.default_rng(seed); g.tags = []; g.tag = ''; g.solids = []; g.tint = None; g.K = []; g.nodes = []; g.node = -1; g.D = []; g.lamps = []; g.doors = []; g.step = .34
    # ── where the next shapes go ──
    @contextmanager
    def at(g, x=0, y=0, z=0, ry=0, rx=0, rz=0, s=1, m=None):
        t = np.eye(4); t[:3, 3] = x, y, z; t = t @ rot('y', ry) @ rot('x', rx) @ rot('z', rz)
        if s != 1: t = t @ np.diag([*(np.ones(3) * s), 1])
        if m is not None: t = t @ m
        g.X.append(g.X[-1] @ t)
        try: yield g
        finally: g.X.pop()
    @contextmanager
    def tagged(g, name):
        was, g.tag = g.tag, name
        try: yield g
        finally: g.tag = was
    @contextmanager
    def light(g, lm):
        was, g.lm = g.lm, lm
        try: yield g
        finally: g.lm = was
    @contextmanager
    def moving(g, name, x=0, y=0, z=0, **k):
        """a part that moves on its own (a fan's blades, a clock's hand, a fish): its shapes are kept apart, about the point given; k: what the page needs to know of it"""
        p = g.X[-1] @ np.array([x, y, z, 1.]); g.nodes.append(dict(name=name, at=[float(q) for q in p[:3]], frame=[[round(float(q), 5) for q in r] for r in g.X[-1][:3, :3]], org=[x, y, z], **k)); was, g.node = g.node, len(g.nodes) - 1
        try: yield g
        finally: g.node = was
    @contextmanager
    def tinted(g, *c):
        c = hexlin(c[0]) if isinstance(c[0], str) else np.array(c, float); was, g.tint = g.tint, c * (1 if was_none(g.tint) else g.tint)
        try: yield g
        finally: g.tint = was
    def mat(g, name): return g.mats.setdefault(name, len(g.mats))
    # ── raw ──
    def add(g, P, N, U, T, mat, L=None, lm=None, flip=False):
        """points in the present frame; L: how the skin lies flat (metres) for a chart of its own; lm: texels a metre (0: light on the corners)"""
        tint = g.tint
        if '#' in mat: mat, h = mat.split('#'); tint = hexlin(h) * (1 if tint is None else tint)                                   # 'plastic#e8443a': a material and a colour laid over it
        P, N, U, T = np.asarray(P, float).reshape(-1, 3), np.asarray(N, float).reshape(-1, 3), np.asarray(U, float).reshape(-1, 2), np.asarray(T, int).reshape(-1, 3)
        m = g.X[-1]; Q = P @ m[:3, :3].T + m[:3, 3]; nn = nrm(N @ np.linalg.inv(m[:3, :3])); neg = np.linalg.det(m[:3, :3]) < 0
        if neg != flip: T = T[:, ::-1]
        lm = g.lm if lm is None else lm; ch = -1
        if L is not None and lm:
            L = np.asarray(L, float).reshape(-1, 2); lo = L.min(0); sz = (L.max(0) - lo); k = np.cbrt(abs(np.linalg.det(m[:3, :3]))); L = (L - lo) * k; sz = sz * k
            if min(sz) * lm >= 1.2 and max(sz) * lm >= 3: ch = len(g.charts); g.charts.append((sz[0], sz[1], lm))
        if ch < 0: L = np.zeros((len(P), 2))
        g.P.append(Q); g.N.append(nn); g.U.append(U); g.L.append(L); g.C.append(np.full(len(P), ch)); g.T.append(T + g.nv); g.M.append(np.full(len(T), g.mat(mat))); g.K.append(np.tile(np.ones(3) if tint is None else tint, (len(P), 1))); g.tags.append((g.tag, len(T))); g.D.append(np.full(len(T), g.node)); g.nv += len(P)
    # ── flat things ──
    def quad(g, a, b, c, d, mat, uv=None, lm=None, turn=0, two=False):
        """corners anticlockwise from the lower left; its picture is laid in metres from a unless uv gives the four corners' (0…1 pictures)"""
        a, b, c, d = (np.asarray(q, float) for q in (a, b, c, d)); n = nrm(np.cross(b - a, d - a)); e = nrm(b - a); f = np.cross(n, e); L = np.array([[(q - a) @ e, (q - a) @ f] for q in (a, b, c, d)])
        U = L if uv is None else np.array(uv, float)
        if turn and uv is None: U = U[:, ::-1]
        if uv is None: U = U + g.rng.random(2) * 3
        g.add([a, b, c, d], [n] * 4, U, [[0, 1, 2], [0, 2, 3]], mat, L, lm)
        if two: g.add([b, a, d, c], [-n] * 4, U[[1, 0, 3, 2]], [[0, 1, 2], [0, 2, 3]], mat, L[[1, 0, 3, 2]], lm)
    def picture(g, a, b, c, d, mat, lm=None): g.quad(a, b, c, d, mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
    def panel(g, o, u, v, W, H, mat, holes=(), lm=None, uv0=None, step=None, turn=0):
        """a wall's face from corner o along unit vectors u, v (seen from u × v), W by H metres, with holes [(u0, v0, u1, v1)]: one chart, no seams"""
        o, u, v = (np.asarray(q, float) for q in (o, u, v)); n = np.cross(u, v); xs = {0, W}; ys = {0, H}
        for h in holes: xs |= {min(max(h[0], 0), W), min(max(h[2], 0), W)}; ys |= {min(max(h[1], 0), H), min(max(h[3], 0), H)}
        if step: xs |= set(np.linspace(0, W, max(2, int(W / step) + 1))); ys |= set(np.linspace(0, H, max(2, int(H / step) + 1)))
        xs, ys = sorted(xs), sorted(ys); xs = [x for i, x in enumerate(xs) if not i or x - xs[i - 1] > 1e-6]; ys = [y for i, y in enumerate(ys) if not i or y - ys[i - 1] > 1e-6]
        L = np.array([[x, y] for y in ys for x in xs]); P = o + L[:, :1] * u + L[:, 1:] * v; T = []; nx = len(xs)
        for j in range(len(ys) - 1):
            for i in range(nx - 1):
                x, y = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
                if any(h[0] < x < h[2] and h[1] < y < h[3] for h in holes): continue
                k = j * nx + i; T += [[k, k + 1, k + nx + 1], [k, k + nx + 1, k + nx]]
        if not T: return
        U = L[:, ::-1].copy() if turn else L.copy(); g.add(P, np.tile(n, (len(P), 1)), U + (g.rng.random(2) * 3 if uv0 is None else np.array(uv0)), T, mat, L, lm)
    # ── boxes ──
    def box(g, x0, y0, z0, x1, y1, z1, mat, r=0., skip='', grain=None, lm=None, mats=None, solid=False):
        """skip: faces left out, of xXyYzZ (small: the low side). r: how much its edges are eased. grain: the axis its picture's u runs along. mats: {face: material}"""
        lo, hi = np.minimum((x0, y0, z0), (x1, y1, z1)).astype(float), np.maximum((x0, y0, z0), (x1, y1, z1)).astype(float); sz = hi - lo; r = min(r, sz.min() * .45); mats = mats or {}
        if solid: g.solid(lo, hi)
        dens = g.lm if lm is None else lm; big = dens and sorted(sz)[1] * dens >= 2.5 and sorted(sz)[2] >= g.small * 2
        F = {}; off = g.rng.random(2) * 3
        for k, (ax, sg) in enumerate([(0, -1), (0, 1), (1, -1), (1, 1), (2, -1), (2, 1)]):
            f = 'xXyYzZ'[k]; n = np.zeros(3); n[ax] = sg; ua, va = [a for a in (0, 1, 2) if a != ax]
            if grain is not None:
                ga = 'xyz'.index(grain)
                if ga == va: ua, va = va, ua
            elif sz[va] > sz[ua]: ua, va = va, ua
            if ax != 1 and grain is None and 1 in (ua, va): ua, va = (va, ua) if ua == 1 and sz[1] <= sz[va] * 1.0 else (ua, va)
            C = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = np.zeros(3); p[ax] = hi[ax] if sg > 0 else lo[ax]; p[ua] = (hi[ua] - r) if a else (lo[ua] + r); p[va] = (hi[va] - r) if b else (lo[va] + r); C.append(p)
            C = np.array(C); L = np.array([[p[ua] - lo[ua], p[va] - lo[va]] for p in C]); cw = np.cross(C[1] - C[0], C[3] - C[0]) @ n < 0
            F[f] = (C, n, L, ua, va, cw); 
            if f in skip: continue
            e1, e2 = np.linalg.norm(C[1] - C[0]), np.linalg.norm(C[3] - C[0]); ns = 1 if big or max(e1, e2) < .5 else min(8, int(np.ceil(max(e1, e2) / g.step)))
            if ns > 1:                                           # a long thin face takes its light on more than its four corners
                t = np.linspace(0, 1, ns + 1)[:, None]; a_, b_, c_, d_ = (0, 1, 2, 3) if e1 >= e2 else (0, 3, 2, 1); mix = lambda q: np.concatenate([q[a_] + (q[b_] - q[a_]) * t, q[d_] + (q[c_] - q[d_]) * t]); C2, L2 = mix(C), mix(L); i = np.arange(ns); j = i + ns + 1; T = np.concatenate([np.stack([i, i + 1, j + 1], 1), np.stack([i, j + 1, j], 1)])
                if (np.cross(C2[1] - C2[0], C2[ns + 1] - C2[0]) @ n) < 0: T = T[:, ::-1]
                g.add(C2, np.tile(n, (len(C2), 1)), L2 + off + k * .37, T, mats.get(f, mat)); F[f] += (len(g.C) - 1,); continue
            T = np.array([[0, 1, 2], [0, 2, 3]]); T = T[:, ::-1] if cw else T
            g.add(C, np.tile(n, (4, 1)), L + off + k * .37, T, mats.get(f, mat), L if big else None, dens)
            F[f] += (len(g.C) - 1,)
        if r <= 0: return
        def corner(f, p):                                        # which of a face's four corners is nearest p
            C = F[f][0]; return int(np.argmin(((C - p) ** 2).sum(1)))
        for ax in range(3):                                      # the twelve eased edges: between the two faces they join
            a, b = [q for q in range(3) if q != ax]
            for sa in (0, 1):
                for sb in (0, 1):
                    fa, fb = 'xXyYzZ'[2 * a + sa], 'xXyYzZ'[2 * b + sb]
                    if fa in skip and fb in skip: continue
                    if fa in skip: fa, fb = fb, fa
                    ends = []
                    for e in (0, 1):
                        p = np.zeros(3); p[ax] = hi[ax] if e else lo[ax]; p[a] = hi[a] if sa else lo[a]; p[b] = hi[b] if sb else lo[b]; ends.append(p)
                    ia, ib = [corner(fa, p) for p in ends], [corner(fb, p) for p in ends]; A, B = F[fa], F[fb]
                    P = np.array([A[0][ia[0]], A[0][ia[1]], B[0][ib[1]], B[0][ib[0]]]); N = np.array([A[1], A[1], B[1], B[1]]); T = np.array([[0, 1, 2], [0, 2, 3]])
                    el = sz[ax]; ns = 1 if big or el < .5 else min(8, int(np.ceil(el / .34)))
                    if ns > 1:
                        t = np.linspace(0, 1, ns + 1)[:, None]; P = np.concatenate([P[0] + (P[1] - P[0]) * t, P[3] + (P[2] - P[3]) * t]); N = np.concatenate([np.tile(A[1], (ns + 1, 1)), np.tile(B[1], (ns + 1, 1))]); i = np.arange(ns); j = i + ns + 1; T = np.concatenate([np.stack([i, i + 1, j + 1], 1), np.stack([i, j + 1, j], 1)])
                        if np.cross(P[1] - P[0], P[ns + 1] - P[0]) @ (A[1] + B[1]) < 0: T = T[:, ::-1]
                        la, lb = A[2][ia[0]], A[2][ia[1]]; U = np.concatenate([la + (lb - la) * t, la + (lb - la) * t + r]) + off; g.add(P, N, U, T, mats.get(fa, mat)); continue
                    if np.cross(P[1] - P[0], P[3] - P[0]) @ (A[1] + B[1]) < 0: T = T[:, ::-1]
                    U = np.array([A[2][ia[0]], A[2][ia[1]], A[2][ia[1]] + r, A[2][ia[0]] + r]) + off; g._edge(P, N, U, T, mats.get(fa, mat), A, [A[2][ia[0]], A[2][ia[1]], A[2][ia[1]], A[2][ia[0]]])
        for sx in (0, 1):
            for sy in (0, 1):
                for sz_ in (0, 1):
                    fs = ['xX'[sx], 'yY'[sy], 'zZ'[sz_]]
                    if any(f in skip for f in fs): continue
                    p = np.array([(lo, hi)[sx][0], (lo, hi)[sy][1], (lo, hi)[sz_][2]]); idx = [corner(f, p) for f in fs]; P = np.array([F[f][0][i] for f, i in zip(fs, idx)]); N = np.array([F[f][1] for f in fs]); T = np.array([[0, 1, 2]])
                    if np.cross(P[1] - P[0], P[2] - P[0]) @ N.sum(0) < 0: T = T[:, ::-1]
                    A = F[fs[0]]; q = A[2][idx[0]]; g._edge(P, N, np.array([q, q, q]) + off, T, mats.get(fs[0], mat), A, [q, q, q])
    def _edge(g, P, N, U, T, mat, A, L):
        """an eased edge: takes its light from the rim of the face it belongs to"""
        g.add(P, N, U, T, mat); i = A[6] if len(A) > 6 else None
        if i is not None and g.C[i][0] >= 0: k = np.cbrt(abs(np.linalg.det(g.X[-1][:3, :3]))); lo = A[2].min(0); g.C[-1][:] = g.C[i][0]; g.L[-1] = (np.array(L, float) - lo) * k
    # ── round things ──
    def ring(g, P, N, mat, U=None, closed=True, lm=None, capU=None, chart=True, flip=False):
        """a skin over rows of points: P (rows, n, 3), N alike; closed: each row goes round"""
        P, N = np.asarray(P, float), np.asarray(N, float); R, n = P.shape[:2]
        if closed: P = np.concatenate([P, P[:, :1]], 1); N = np.concatenate([N, N[:, :1]], 1); n += 1
        du = np.linalg.norm(np.diff(P, axis=1), axis=2); u = np.concatenate([np.zeros((R, 1)), np.cumsum(du, 1)], 1); u = np.tile(u.max(0, keepdims=True), (R, 1)) if R else u; dv = np.linalg.norm(np.diff(P, axis=0), axis=2).max(1); v = np.concatenate([[0], np.cumsum(dv)])
        L = np.stack([u, np.tile(v[:, None], (1, n))], 2); T = []
        for j in range(R - 1):
            for i in range(n - 1): k = j * n + i; T += [[k, k + 1, k + n + 1], [k, k + n + 1, k + n]]
        T = np.array(T); T = T[:, ::-1] if flip else T
        g.add(P.reshape(-1, 3), N.reshape(-1, 3), (L.reshape(-1, 2)[:, ::-1] + g.rng.random(2) * 3) if U is None else np.asarray(U).reshape(-1, 2), T, mat, L.reshape(-1, 2) if chart else None, lm)
    def lathe(g, prof, mat, n=20, lm=0, a0=0, a1=360, sharp=()):
        """turned round the y axis: prof = [(radius, y), …] from the bottom up, seen from outside; sharp: rows where it has an edge"""
        pr = np.array(prof, float); d = np.diff(pr, axis=0); fn = nrm(np.stack([d[:, 1], -d[:, 0]], 1)); rows = []; vn = []
        for i in range(len(pr)):
            a, b = fn[max(i - 1, 0)], fn[min(i, len(fn) - 1)]
            if i in sharp and 0 < i < len(pr) - 1: rows += [pr[i], pr[i]]; vn += [a, b]
            else: rows.append(pr[i]); vn.append(nrm(a + b) if np.linalg.norm(a + b) > 1e-6 else b)
        rows, vn = np.array(rows), np.array(vn); full = abs(a1 - a0) >= 360; t = np.radians(np.linspace(a0, a1, n + (not full), endpoint=not full)); c, s = np.cos(t), np.sin(t)
        P = np.stack([rows[:, :1] * c, np.tile(rows[:, 1:], (1, len(t))), -rows[:, :1] * s], 2); N = np.stack([vn[:, :1] * c, np.tile(vn[:, 1:], (1, len(t))), -vn[:, :1] * s], 2); g.ring(P, N, mat, closed=full, lm=lm)
    def disc(g, r, y, mat, n=20, up=True, lm=0, r0=0):
        t = np.linspace(0, 2 * math.pi, n, endpoint=False); O = np.stack([r * np.cos(t), np.full(n, y), -r * np.sin(t)], 1); I = np.stack([r0 * np.cos(t), np.full(n, y), -r0 * np.sin(t)], 1); P = np.concatenate([I, O]); T = []
        for i in range(n): j = (i + 1) % n; T += [[i, n + i, n + j]] + ([[i, n + j, j]] if r0 > 0 else [])
        T = np.array(T); g.add(P, np.tile([0, 1 if up else -1, 0], (2 * n, 1)), P[:, [0, 2]], T if up else T[:, ::-1], mat, P[:, [0, 2]], lm)
    def cyl(g, p, q, r, mat, r1=None, n=12, caps=True, lm=0):
        """a round bar from p to q"""
        p, q = np.asarray(p, float), np.asarray(q, float); d = q - p; L = np.linalg.norm(d); y = d / L; x = nrm(np.cross(y, [0, 0, 1] if abs(y[2]) < .9 else [1, 0, 0])); z = np.cross(x, y); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2] = x, y, z; m[:3, 3] = p; r1 = r if r1 is None else r1
        with g.at(m=m):
            g.lathe([(r, 0), (r1, L)], mat, n, lm)
            if caps: g.disc(r1, L, mat, n, True); g.disc(r, 0, mat, n, False)
    def tube(g, path, r, mat, n=8, lm=0, closed=False, caps=True):
        """a bent bar along points (r: one, or one a point)"""
        P = np.asarray(path, float); k = len(P); r = np.broadcast_to(np.asarray(r, float), (k,)); t = np.zeros_like(P); t[1:-1] = P[2:] - P[:-2]; t[0] = P[1] - P[0]; t[-1] = P[-1] - P[-2]
        if closed: t[0] = P[1] - P[-1]; t[-1] = P[0] - P[-2]
        t = nrm(t); a = nrm(np.cross(t[0], [0, 1, 0] if abs(t[0][1]) < .9 else [1, 0, 0])); rows, ns = [], []; th = np.linspace(0, 2 * math.pi, n, endpoint=False)
        for i in range(k): a = nrm(a - (a @ t[i]) * t[i]); b = np.cross(t[i], a); q = np.outer(np.cos(th), a) + np.outer(np.sin(th), b); rows.append(P[i] + q * r[i]); ns.append(q)
        if closed: rows.append(rows[0]); ns.append(ns[0])
        g.ring(rows, ns, mat, lm=lm)
        if caps and not closed:
            for i, s in ((0, -1), (k - 1, 1)): c = rows[i]; g.add(np.concatenate([[P[i]], c]), np.tile(t[i] * s, (n + 1, 1)), np.zeros((n + 1, 2)), [[0, 1 + j, 1 + (j + 1) % n] if s > 0 else [0, 1 + (j + 1) % n, 1 + j] for j in range(n)], mat)
    def ball(g, x, y, z, r, mat, n=16, m=10, sy=1, lm=0):
        with g.at(x, y, z): t = np.linspace(-90, 90, m + 1); g.lathe([(max(1e-5, r * math.cos(math.radians(a))), r * sy * math.sin(math.radians(a))) for a in t], mat, n, lm)
    def extrude(g, poly, y0, y1, mat, lm=None, top=True, bottom=False, smooth=False, side=None):
        """an outline [(x, z), …] pulled up from y0 to y1"""
        import mapbox_earcut as E
        p = np.asarray(poly, float); A = ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; p = p[::-1] if A > 0 else p; n = len(p)      # clockwise in (x, z): outside on the left hand… seen from above anticlockwise
        T = E.triangulate_float64(p, np.array([n], np.uint32)).reshape(-1, 3).astype(int)
        def cap(y, up):
            P = np.stack([p[:, 0], np.full(n, y), p[:, 1]], 1); a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; s = np.cross(b - a, c - a)[:, 1]; t = T.copy(); t[(s > 0) != up] = t[(s > 0) != up][:, ::-1]; g.add(P, np.tile([0, 1 if up else -1, 0], (n, 1)), p, t, mat, p, lm)
        if top: cap(y1, True)
        if bottom: cap(y0, False)
        q = np.concatenate([p, p[:1]]); d = np.diff(q, axis=0); ln = np.linalg.norm(d, axis=1); no = np.stack([-d[:, 1], np.zeros(n), d[:, 0]], 1) / np.maximum(ln, 1e-9)[:, None]; s = np.concatenate([[0], np.cumsum(ln)]); side = side or mat
        if smooth:
            vn = nrm(no + np.roll(no, 1, 0)); vn = np.concatenate([vn, vn[:1]]); P = np.concatenate([np.stack([q[:, 0], np.full(n + 1, y), q[:, 1]], 1) for y in (y0, y1)]); L = np.concatenate([np.stack([s, np.full(n + 1, y)], 1) for y in (y0, y1)]); g.add(P, np.concatenate([vn, vn]), L, [t for i in range(n) for t in ([i, i + 1, n + 2 + i], [i, n + 2 + i, n + 1 + i])], side, L, lm); return
        for i in range(n):
            if ln[i] < 1e-6: continue
            a, b = q[i], q[i + 1]; P = [[a[0], y0, a[1]], [b[0], y0, b[1]], [b[0], y1, b[1]], [a[0], y1, a[1]]]; L = [[0, 0], [ln[i], 0], [ln[i], y1 - y0], [0, y1 - y0]]; g.add(P, [no[i]] * 4, np.array(L) + [s[i], y0], [[0, 1, 2], [0, 2, 3]], side, L, lm)
    def sheet(g, fn, nu, nv, mat, lm=None, two=False, uv=None, close=False):
        """a surface fn(u, v) → point, u and v 0…1 (arrays): cloth, cushions, leaves. Its normals from its neighbours"""
        u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = np.asarray(fn(u, v), float); P = np.moveaxis(P, 0, -1) if P.shape[0] == 3 and P.ndim == 3 else P
        g.net(P, mat, lm, two, uv)
    def net(g, P, mat, lm=None, two=False, uv=None, thick=0):
        P = np.asarray(P, float); du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); N = nrm(np.cross(du, dv)); R, C = P.shape[:2]
        a = np.concatenate([np.zeros((R, 1)), np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=2), 1)], 1).mean(0); b = np.concatenate([np.zeros((1, C)), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2), 0)], 0).mean(1); L = np.stack(np.meshgrid(a, b), 2).reshape(-1, 2)
        if isinstance(uv, str) and uv == 'unit': U = np.stack(np.meshgrid(np.linspace(0, 1, C), np.linspace(0, 1, R)), 2).reshape(-1, 2)
        else: U = L if uv is None else np.asarray(uv).reshape(-1, 2)
        i, j = np.meshgrid(np.arange(C - 1), np.arange(R - 1)); k = (j * C + i).ravel(); T = np.concatenate([np.stack([k, k + 1, k + C + 1], 1), np.stack([k, k + C + 1, k + C], 1)])
        g.add(P.reshape(-1, 3), N.reshape(-1, 3), U, T, mat, L, lm)
        if two: g.add((P - N * thick).reshape(-1, 3), -N.reshape(-1, 3), U, T[:, ::-1], mat, L, lm)
    def lamp(g, name, kind, c, u=(0, 0, 0), v=(0, 0, 0), r=0, two=0):
        """what sends light, besides the glowing faces that are seen: kind 0 a ball, 1 a rectangle (light to u × v), 2 a tube along u"""
        m = g.X[-1]; f = lambda q: [float(x) for x in m[:3, :3] @ np.array(q, float)]; g.lamps.append(dict(name=name, kind=kind, c=[float(x) for x in (m @ np.array([*c, 1.]))[:3]], u=f(u), v=f(v), r=r, two=two))
    def solid(g, lo, hi):
        """what the walker cannot go through: a box in the place's own axes round the shape"""
        c = np.array([[(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[k][2], 1] for i in (0, 1) for j in (0, 1) for k in (0, 1)]) @ g.X[-1].T; a, b = c[:, :3].min(0), c[:, :3].max(0); g.solids.append([*a, *b])
    def done(g):
        P, N, U, L, C, T, M, K, D = (np.concatenate(q) for q in (g.P, g.N, g.U, g.L, g.C, g.T, g.M, g.K, g.D)); tags = np.concatenate([np.full(n, i) for i, n in enumerate([t[1] for t in g.tags])]) if g.tags else np.zeros(0, int); return dict(P=P, N=N, U=U, L=L, C=C, T=T, M=M, K=K, D=D, nodes=g.nodes, solids=g.solids, lamps=g.lamps, tag=np.array([t[0] for t in g.tags], object)[tags], mats=list(g.mats), charts=np.array(g.charts).reshape(-1, 3))
# ── the light map's page: charts laid on shelves ──
def pack(charts, W, pad=2):
    """charts: (w, h metres, texels a metre) → [(x, y, turned)] in texels, and the height used"""
    w = np.maximum(1, np.ceil(charts[:, 0] * charts[:, 2])).astype(int) + 1 + 2 * pad; h = np.maximum(1, np.ceil(charts[:, 1] * charts[:, 2])).astype(int) + 1 + 2 * pad; turned = h > w; w2, h2 = np.where(turned, h, w), np.where(turned, w, h); turned2 = w2 > W
    order = np.lexsort((-w2, -h2)); x = y = shelf = 0; at = np.zeros((len(charts), 3), int); free = []                          # free: the room left at the shelves' ends (x, y, w, h)
    for i in order:
        got = None
        for k in range(len(free) - 1, -1, -1):
            f = free[k]
            if w2[i] <= f[2] and h2[i] <= f[3]: got = k; break
        if got is not None:
            f = free.pop(got); at[i] = f[0], f[1], turned[i]
            if f[2] - w2[i] > 6: free.append((f[0] + w2[i], f[1], f[2] - w2[i], h2[i] if f[3] - h2[i] > 6 else f[3]))
            if f[3] - h2[i] > 6: free.append((f[0], f[1] + h2[i], f[2], f[3] - h2[i]))
            continue
        if x + w2[i] > W:
            if W - x > 6: free.append((x, y, W - x, shelf))
            y += shelf; x = 0; shelf = 0
        if not shelf: shelf = h2[i]
        at[i] = x, y, turned[i]
        if shelf - h2[i] > 6: free.append((x, y + h2[i], w2[i], shelf - h2[i]))
        x += w2[i]
    return at, y + shelf, pad
def lay(m, W, scale=1, maxH=None, pad=2):
    """light uv of every point in texels on a page W wide (−1: light on the corners); how high the page came out"""
    ch = m['charts'].copy()
    if not len(ch): return np.full((len(m['P']), 2), -1.), 1, scale
    while True:
        c = ch.copy(); c[:, 2] *= scale; at, H, p = pack(c, W, pad)
        if maxH is None or H <= maxH: break
        scale *= max(.8, min(.99, (maxH / H) ** .5))
    o = np.full((len(m['P']), 2), -1.); k = m['C'] >= 0; i = m['C'][k]; q = m['L'][k] * c[i, 2][:, None]; t = at[i, 2] > 0; q[t] = q[t][:, ::-1]; o[k] = at[i, :2] + p + .5 + q; return o, H, scale
