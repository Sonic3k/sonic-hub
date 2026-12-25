"""What a tree is made of, for trees.py: a trunk and boughs that part and thin out as wood does; lumps of leaves, each a dark mass with sprays standing off it; the shade the crown throws into itself."""
import math, numpy as np, numba as nb
TAU = 2 * math.pi
def unit(v): v = np.asarray(v, float); return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def lin(h): c = np.array([int(h[k:k + 2], 16) for k in (1, 3, 5)]) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
ROUGH, SPRAY, SMOOTH, MASS = 0, 1, 2, 4                              # (the layers the shader knows: two barks, whatever is cut out of the sheet, leaves without a hole)
CELL = dict(fine=(0, 0), fine2=(1, 0), broad=(2, 0), broad2=(3, 0), long=(0, 1), long2=(1, 1), heart=(2, 1), strand=(3, 1), blossom=(0, 3))
def path(P, n, wob=0., rng=None):
    """n points along a smooth line through these, at even steps; wob: how crooked it grew"""
    P = np.asarray(P, float); q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]; t = np.linspace(0, 1, 24, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.vstack(o + [P[-1:]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]; t = np.linspace(0, s[-1], n); o = np.stack([np.interp(t, s, o[:, k]) for k in range(3)], 1)
    if wob: w = rng.normal(0, wob, (n, 3)); w[0] = w[-1] = 0; o += (np.roll(w, 1, 0) + 2 * w + np.roll(w, -1, 0)) / 3 * [1, .4, 1]
    return o
class Tree:
    def __init__(s, seed): s.g = np.random.default_rng(seed); s.b = [[] for _ in range(6)]; s.n = 0; s.leafy = []; s.solid = []; s.bits = []; s.cards = []; s.fine = []
    def add(s, P, N, U, C, k, T):
        P = np.asarray(P, float); m = len(P); s.b[0].append(P); s.b[1].append(unit(N)); s.b[2].append(np.asarray(U, float)); s.b[3].append(np.broadcast_to(np.asarray(C, float), (m, 3)).copy()); s.b[4].append(np.full(m, k)); s.b[5].append(np.asarray(T, int).reshape(-1, 3) + s.n); s.n += m
    def done(s): return dict(zip('PNUCKT', (np.concatenate(q) for q in s.b)))
    # ── wood
    def tube(s, P, R, n, k, tint, lobes=None, rough=0., fine=False):
        """a round of wood along P, as thick as R at each point; lobes(ring, angle) → how far it stands out there; fine: a bough within the crown, left out from some way off"""
        P, R = np.asarray(P, float), np.asarray(R, float); m = len(P); d = unit(np.gradient(P, axis=0)); u = np.zeros((m, 3)); x = np.array([1., 0, 0]) if abs(d[0][0]) < .8 else np.array([0, 0, 1.])
        for i in range(m): x = unit(x - d[i] * (x @ d[i])); u[i] = x
        w = np.cross(d, u); a = np.arange(n) / n * TAU; r = R[:, None] * (1 + (lobes(np.arange(m)[:, None], a[None]) if lobes else 0) + (s.g.normal(0, rough, (m, n)) if rough else 0)); X = P[:, None] + r[..., None] * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None])
        N = unit(np.cross(np.roll(X, -1, 1) - np.roll(X, 1, 1), np.gradient(X, axis=0))); N = np.where(((N * (X - P[:, None])).sum(-1) < 0)[..., None], -N, N); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))] / 1.4; reps = max(1, round(TAU * R.max() * .8 / .7)); ix = np.r_[np.arange(n), 0]; U = np.stack([np.broadcast_to(np.arange(n + 1) / n * reps, (m, n + 1)), np.broadcast_to(L[:, None], (m, n + 1))], -1)
        q = np.arange(m - 1)[:, None] * (n + 1) + np.arange(n)[None]; T = np.stack([np.stack([q, q + 1, q + n + 1], -1), np.stack([q + 1, q + n + 2, q + n + 1], -1)], 2).reshape(-1, 3); fine and s.fine.append((s.n, s.n + X[:, ix].shape[0] * (n + 1))); s.add(X[:, ix].reshape(-1, 3), N[:, ix].reshape(-1, 3), U.reshape(-1, 2), tint, k, T); s.solid.append((P, R))
    def trunk(s, P, r, k, tint, n=10, foot=1.7, roots=3, lobe=.12, end=.8, rough=.02, wob=.02, tip=.55):
        """from under the ground to the fork, spread and lobed at its foot where the roots go down; past the fork it thins away among the limbs that come out of it"""
        P = np.asarray(P, float); L = float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()); y = np.array([-.10, .10, .34, .72, 1.12, 1.75]); y = y[y < L * .72]; y = np.r_[y, np.linspace(y[-1], L, max(2, int((L - y[-1]) / 1.2) + 1))[1:]]; c = path(P, 60, 0); t = np.linspace(0, L, 60); q = np.stack([np.interp(y, t, c[:, a]) for a in range(3)], 1); q[0, 1] = P[0][1] - .10; w = s.g.normal(0, wob, (len(y), 3)) * [1, 0, 1]; w[:3] = 0; w[-1] = 0; q += w; m = len(y)
        f = np.exp(-np.maximum(y, 0) / .36); R = r * (1 + (foot - 1) * f) * np.interp(y, [0, L], [1, end]); top, rt = q[-1].copy(), float(R[-1]); d = unit(q[-1] - q[-2]); q = np.vstack([q, q[-1] + d * rt * 1.5, q[-1] + d * rt * 2.6]); R = np.r_[R, rt * (.5 + tip * .5), rt * .16]; f = np.r_[f, 0, 0]; y = np.r_[y, L, L]; ph = s.g.uniform(0, TAU); s.tube(q, R, n, k, tint, lambda i, a: lobe * (f[i] * 1.5 + .3) * np.cos(a * roots + ph + .35 * np.asarray(y)[i]) * (1 + .4 * np.cos(a + ph * 2)), rough); return top, rt
    # ── leaves
    def mass(s, c, r, tint, n=7, bands=2, dent=.11):
        """the dark inside of a lump: a rough ball with no hole in it (the shader lays the leaves on it by itself)"""
        g = s.g; c, r = np.asarray(c, float), np.asarray(r, float); P = [[0, -1, 0]]; ph = g.uniform(0, TAU)
        for b in range(bands + 1): y = -1 + 2 * (b + 1) / (bands + 2); q = math.sqrt(1 - y * y); P += [[math.cos(ph + (a + .5 * (b % 2)) / n * TAU) * q, y, math.sin(ph + (a + .5 * (b % 2)) / n * TAU) * q] for a in range(n)]
        P = np.array(P + [[0, 1, 0]]); T = [[0, 1 + a, 1 + (a + 1) % n] for a in range(n)]; e = len(P) - 1
        for b in range(bands):
            p, q = 1 + b * n, 1 + (b + 1) * n
            for a in range(n): a1 = (a + 1) % n; T += [[p + a, q + a, p + a1], [p + a1, q + a, q + a1]] if b % 2 else [[p + a, q + a, q + a1], [p + a, q + a1, p + a1]]
        T += [[e, 1 + bands * n + (a + 1) % n, 1 + bands * n + a] for a in range(n)]; T = np.array(T); X = P * (1 + g.normal(0, dent, len(P)))[:, None] * r; f = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]]); T = np.where(((f * X[T].mean(1)).sum(1) < 0)[:, None], T[:, ::-1], T); s.add(c + X, P / r, np.zeros((len(P), 2)), tint, MASS, T); s.solid.append((c, r))
    def sprays(s, P, N, size, kind, tint, heart, tilt=(.3, 1.2), vary=.11, warm=.045, up=None, flat=0.):
        """cards of leaves at P, standing off the way N at every slant between these; heart: the crown's middle, that their light is reckoned from as well as from N; flat: so many of them lie nearly level, open to the sky, as leaves do"""
        g = s.g; P, N = np.asarray(P, float), unit(N); m = len(P); size = np.broadcast_to(size, m) * g.uniform(.82, 1.18, m); r = unit(g.normal(0, 1, (m, 3))); lie = g.random(m)[:, None] < flat; F = np.where(lie, unit(N * [.55, .3, .55] + [0, .9, 0]), N); side = unit(np.cross(F, r)); th = np.where(lie, g.uniform(0, .42, (m, 1)), g.uniform(*tilt, (m, 1))); f = F * np.cos(th) + side * np.sin(th); r2 = unit(g.normal(0, 1, (m, 3))) if up is None else np.broadcast_to(np.asarray(up, float), (m, 3)) + g.normal(0, .25, (m, 3)); u = unit(np.cross(f, r2)); v = np.cross(f, u); h = size[:, None] / 2
        P = np.round(P * 1000) / 1000; u, v = (np.round(q * h * 90) / 90 for q in (u, v)); h = np.linalg.norm(u, axis=1, keepdims=True); f = unit(np.cross(u, v)); X = np.stack([P - u - v, P + u - v, P + u + v, P - u + v], 1); X[:, 0] -= f * h * .3; X[:, 2] -= f * h * .3; E = unit(P - heart); n0 = np.round(unit(N * .62 + E * .5) * 127) / 127; nn = n0[:, None] + (X - P[:, None]) / (2 * h)[:, None] * .34; b = kind if isinstance(kind, (list, tuple)) else (kind, kind + '2') if kind + '2' in CELL else (kind,); cell = np.array([CELL[b[i]] for i in g.integers(0, len(b), m)], float); cu = np.array([[0, 1], [1, 1], [1, 0], [0, 0]], float); cu = cu[None] * .984 + .008; mir = g.random(m) < .5; cu = np.where(mir[:, None, None], np.stack([1 - cu[..., 0], cu[..., 1]], -1), cu); U = (cell[:, None] + cu) / 4
        lum = np.exp(g.normal(0, vary, m)); y = np.clip(g.normal(0, warm, m), -.2, .3); C = lin(tint) * (lum[:, None] * np.stack([1 + 1.3 * y, 1 + .35 * y, 1 - .8 * y], 1)) if isinstance(tint, str) else tint * lum[:, None]; q = np.arange(m)[:, None] * 4; T = np.concatenate([q + [0, 1, 3], q + [1, 2, 3]], 1).reshape(-1, 3); s.cards.append((s.n, P, u, v, n0, (cell[:, 1] * 4 + cell[:, 0]).astype(int) + 16 * mir, C)); s.add(X.reshape(-1, 3), nn.reshape(-1, 3), U.reshape(-1, 2), np.repeat(C, 4, 0), SPRAY, T); s.leafy.append((X, size))
    def lump(s, c, r, n, size, kind, tint, heart, low=-.35, core=.74, tilt=(.3, 1.2), out=(.80, 1.04), under=.22, ball=(7, 2), flat=.5):
        """under: how many of its sprays hang below it, over that dark inside"""
        g = s.g; c, r = np.asarray(c, float), np.asarray(r, float); n1 = max(2, int(round(n * under))) if under else 0; n0 = n - n1; i = np.arange(n0) + .5; y = 1 - (1 - low) * i / n0; a = i * 2.39996 + g.uniform(0, TAU); q = np.sqrt(np.maximum(0, 1 - y * y)); d = np.stack([np.cos(a) * q, y, np.sin(a) * q], 1)
        if n1: a = np.arange(n1) * 2.39996 + g.uniform(0, TAU); q = .85 * np.sqrt((np.arange(n1) + .5) / n1); d = np.concatenate([d, np.stack([np.cos(a) * q, -np.sqrt(1 - q * q), np.sin(a) * q], 1)])
        d = unit(d + g.normal(0, .13, d.shape)); o = g.uniform(*out, len(d)) * np.where(d[:, 1] < low, .84, 1)
        if core: s.mass(c + [0, r[1] * .04, 0], r * core * [1, .92, 1], (lin(tint) if isinstance(tint, str) else tint) * .56, *ball)
        s.sprays(c + d * r * o[:, None], d / r * r.mean(), size, kind, tint, heart, tilt, flat=flat)
def boughs(t, top, r0, lumps, m, k, tint, wob=.05, rise=.5, sides=(7, 5), taper=.30, first=.62, dip=.45, fork=(.8, 2.6), axis=np.array([0, 1., 0])):
    """from the fork to the lumps: a few limbs, each toward the lumps on its side, each of those parting again. As thick together as what they come out of"""
    g = t.g; L = np.array([c for c, _ in lumps]); d = unit(L - top); a0 = g.uniform(0, TAU); C = np.array([[math.cos(a0 + i / m * TAU), .55, math.sin(a0 + i / m * TAU)] for i in range(m)]); C = unit(C)
    for _ in range(8): w = np.argmax(d @ C.T, 1); C = np.array([unit(d[w == i].mean(0) + 1e-6) if (w == i).any() else C[i] for i in range(m)])
    ends = []
    for i in range(m):
        q = L[w == i]
        if not len(q): continue
        share = math.sqrt(len(q) / len(L)); r = r0 * max(.42, min(.9, share * 1.18)) * first / .62; far = q[np.argmax(np.linalg.norm(q - top, axis=1))]; e = q.mean(0) * .55 + far * .45 - [0, .05 * np.linalg.norm(far - top), 0]; D = e - top; l = np.linalg.norm(D); mid = top + D * [.40, .40 + .28 * rise, .40] + g.normal(0, wob * l, 3) * [1, .3, 1]; n = max(5, int(l / .95) + 2); s0 = top - axis * r0 * g.uniform(*fork); P = path([s0, s0 + axis * r0 * .8 + D * [.10, .12, .10], mid, e], n, wob * .45, g); R = r * (1 - (1 - taper) * np.linspace(0, 1, n) ** .85); R[0] *= 1.12; t.tube(P, R, sides[0], k, tint, rough=.03)
        for c in q:
            j = int(np.clip(np.argmin(np.linalg.norm(P - c, axis=1) + .9 * np.maximum(0, (P - c)[:, 1])) * g.uniform(.62, .92), 1, n - 2)); f = P[j]; dd = c - f; l2 = np.linalg.norm(dd)
            if l2 < .5: continue
            tan = unit(P[j + 1] - P[j - 1]); n2 = max(3, int(l2 / .9) + 1); Q = path([f, f + tan * l2 * .22 + dd * .16, f + dd * [.62, dip + .28, .62] + g.normal(0, wob * l2 * .8, 3), c], n2, wob * .3, g); rr = min(R[j] * .72, .035 + .030 * l2); t.tube(Q, rr * np.linspace(1, .34, n2), sides[1], k, tint, fine=True); ends.append((c, rr))
    return ends
# ── the shade within: how much of the light from each side gets through the leaves to a point
@nb.njit(parallel=True, fastmath=True, cache=True)
def through(P, N, D, lo, cell, dirs):
    n, m = len(P), len(dirs); out = np.zeros((n, m), np.float32); sh = D.shape
    for i in nb.prange(n):
        for j in range(m):
            dx, dy, dz = dirs[j]; s = .22; q = 0.
            # (a start a little way off the surface, so that a spray does not darken itself)
            x0 = P[i, 0] + N[i, 0] * .10; y0 = P[i, 1] + N[i, 1] * .10; z0 = P[i, 2] + N[i, 2] * .10
            while q < 7.:
                x = (x0 + dx * s - lo[0]) / cell - .5; y = (y0 + dy * s - lo[1]) / cell - .5; z = (z0 + dz * s - lo[2]) / cell - .5; a, b, c = int(math.floor(x)), int(math.floor(y)), int(math.floor(z))
                if a < 0 or b < 0 or c < 0 or a >= sh[0] - 1 or b >= sh[1] - 1 or c >= sh[2] - 1:
                    if s > 1.2: break
                    s += cell * .6; continue
                fx, fy, fz = x - a, y - b, z - c; v = 0.
                for u in range(2):
                    for w in range(2):
                        for e in range(2): v += D[a + u, b + w, c + e] * (fx if u else 1 - fx) * (fy if w else 1 - fy) * (fz if e else 1 - fz)
                q += v * cell * .6; s += cell * .6
            out[i, j] = math.exp(-q)
    return out
def shade(t, m, cover=.52, dense=2.2, cell=.28):
    """→ (sky: how much of the sky's light a point keeps; V: [a, x, y, z] — of a light that comes from the way d it keeps a + (x, y, z)·d)"""
    P, N = m['P'], m['N']; lo = P.min(0) - 1.; hi = P.max(0) + 1.; dim = np.ceil((hi - lo) / cell).astype(int); D = np.zeros(dim, np.float32)
    def put(X, w): q = np.floor((X - lo) / cell).astype(int); np.add.at(D, tuple(q.T), w)
    for X, size in t.leafy:
        k = 6; a = (np.arange(k) + .5) / k; u, v = np.meshgrid(a, a); u, v = u.ravel(), v.ravel(); Q = (X[:, None, 0] * ((1 - u) * (1 - v))[None, :, None] + X[:, None, 1] * (u * (1 - v))[None, :, None] + X[:, None, 2] * (u * v)[None, :, None] + X[:, None, 3] * ((1 - u) * v)[None, :, None]); put(Q.reshape(-1, 3), np.repeat(size ** 2 * cover * .5 / (k * k) / cell ** 3, k * k))
    for X, w in t.bits: put(X, np.full(len(X), w / len(X) / cell ** 3))
    G = np.stack(np.meshgrid(*[(np.arange(n) + .5) * cell for n in dim], indexing='ij'), -1) + lo
    for c, r in t.solid:
        if np.ndim(r) and np.ndim(c) == 1: q = (((G - c) / r) ** 2).sum(-1); D += np.clip(1.15 - q, 0, 1) * dense
        else:                                                         # (wood: what is thick enough to throw a shade)
            for a, b, ra, rb in zip(c[:-1], c[1:], r[:-1], r[1:]):
                if ra < .09: continue
                k = max(2, int(np.linalg.norm(b - a) / cell * 2)); X = a + (b - a) * np.linspace(0, 1, k)[:, None]; put(X, np.full(k, math.pi * ra * ra * np.linalg.norm(b - a) / k * 6 / cell ** 3))
    i = np.arange(96) + .5; y = 1 - 2 * i / 96; a = i * 2.39996; q = np.sqrt(1 - y * y); dirs = np.stack([np.cos(a) * q, y, np.sin(a) * q], 1); Tr = through(P, N, D, lo, cell, dirs); up = dirs[:, 1] > -.06; w = np.where(up, 1, .22) * (.30 + np.maximum(0, N @ dirs.T)); sky = (Tr * w).sum(1) / w.sum(1); A = np.c_[np.ones(96), dirs]; W = np.where(up, 1., .12) * np.where(dirs[:, 1] > .85, .5, 1); V = np.linalg.solve(A.T @ (A * W[:, None]), A.T @ (Tr * W).T).T; return sky, V
