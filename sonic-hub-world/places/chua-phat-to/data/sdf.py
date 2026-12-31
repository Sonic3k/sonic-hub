"""Round, grown and carved things: soft bodies put together from balls, bones and rings that run into one another, then skinned.
A body is a list of parts: (distance function, colour, how softly it joins). numpy, scikit-image; fast_simplification thins the skin where it is there."""
import numpy as np, math
from skimage.measure import marching_cubes
def rot(ax, d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a); return np.array({'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
def ell(c, r, R=None):
    c, r = np.array(c, float), np.array(r, float) * np.ones(3)
    def f(p):
        q = p - c; q = q if R is None else q @ R; k = np.linalg.norm(q / r, axis=-1); g = np.linalg.norm(q / (r * r), axis=-1); return np.where(g > 1e-9, k * (k - 1) / np.maximum(g, 1e-9), -r.min())
    f.box = (c - r.max(), c + r.max()); return f
def bone(a, b, ra, rb=None):
    a, b = np.array(a, float), np.array(b, float); rb = ra if rb is None else rb; ba = b - a; L = ba @ ba
    def f(p): h = np.clip(((p - a) @ ba) / L, 0, 1)[..., None]; return np.linalg.norm(p - a - ba * h, axis=-1) - (ra + (rb - ra) * h[..., 0])
    m = max(ra, rb); f.box = (np.minimum(a, b) - m, np.maximum(a, b) + m); return f
def path(P, r):
    P = [np.array(q, float) for q in P]; r = np.broadcast_to(np.array(r, float), (len(P),)); B = [bone(P[i], P[i + 1], r[i], r[i + 1]) for i in range(len(P) - 1)]
    def f(p): return np.min([b(p) for b in B], 0)
    f.box = (np.min([b.box[0] for b in B], 0), np.max([b.box[1] for b in B], 0)); return f
def box(c, h, r=.0, R=None):
    c, h = np.array(c, float), np.array(h, float)
    def f(p): q = p - c; q = q if R is None else q @ R; q = np.abs(q) - (h - r); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
    m = np.linalg.norm(h) if R is not None else h; f.box = (c - m, c + m); return f
def ring(c, R0, r, R=None):
    c = np.array(c, float)
    def f(p): q = p - c; q = q if R is None else q @ R; return np.hypot(np.hypot(q[..., 0], q[..., 2]) - R0, q[..., 1]) - r
    f.box = (c - R0 - r, c + R0 + r); return f
def spiral(c, n, r, w, turns=1.6, R=None):
    """a curl that lies on a face: a string wound to its middle (n: the way it looks)"""
    c, n = np.array(c, float), np.array(n, float); n /= np.linalg.norm(n); u = np.cross(n, [0, 1, 0]); u = u / np.linalg.norm(u) if np.linalg.norm(u) > .1 else np.array([1., 0, 0]); v = np.cross(n, u); t = np.linspace(0, 1, 11); a = t * turns * 2 * math.pi; q = r * (1 - .86 * t); return path([c + u * math.cos(b) * s + v * math.sin(b) * s + n * w * .9 * k for b, s, k in zip(a, q, t)], w * (1 - .25 * t))
def half(n, d):
    """all that lies on one side of a flat cut: p·n < d"""
    n = np.array(n, float); n /= np.linalg.norm(n); f = lambda p: p @ n - d; f.box = (np.full(3, -9.), np.full(3, 9.)); return f
def fat(f, r):
    """the same body, so much thicker"""
    g = lambda p: f(p) - r; g.box = (f.box[0] - r, f.box[1] + r); return g
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h), h
def skin(parts, step, keep=1., bump=None):
    """parts: [(f, colour, k)], in the order they are put on; k < 0: carved away with a soft edge of −k. → points, normals, triangles, colours"""
    lo = np.min([q[0].box[0] for q in parts if q[2] >= 0], 0) - 4 * step; hi = np.max([q[0].box[1] for q in parts if q[2] >= 0], 0) + 4 * step; n = np.ceil((hi - lo) / step).astype(int) + 1
    ax = [lo[i] + step * np.arange(n[i]) for i in range(3)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = np.full(n, 1e3); 
    for f, _, k in parts:
        b0, b1 = f.box; m = abs(k) * 2 + 5 * step; i0 = np.clip(np.floor((b0 - m - lo) / step).astype(int), 0, n); i1 = np.clip(np.ceil((b1 + m - lo) / step).astype(int) + 1, 0, n); s = tuple(slice(a, b) for a, b in zip(i0, i1))
        if any(b <= a for a, b in zip(i0, i1)): continue
        d = f(P[s])
        if k >= 0: D[s] = smin(D[s], d, max(k, 1e-6))[0]
        else: D[s] = -smin(-D[s], d, -k)[0]
    if bump is not None: D = D - bump(P)
    V, T, N, _ = marching_cubes(D, 0.0, spacing=(step,) * 3); V = V + lo; T = T[:, ::-1] if ((np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])) * (V[T].mean(1) - V.mean(0))).sum() < 0 else T
    if keep < 1:
        try: import fast_simplification as F; V, T = F.simplify(V.astype(np.float32), T.astype(np.int32), 1 - keep); V = V.astype(float)
        except ImportError: print('fast_simplification is not here: the skin stays as fine as it was cut')
    fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, i], fn) for i in range(3)]; N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]
    # each point wears the colour of the part it lies nearest to (the later one where two are as near)
    C = np.zeros((len(V), 3)); best = np.full(len(V), 1e9)
    for f, c, k in parts:
        if c is None: continue
        d = f(V) + (0 if k >= 0 else 1e3); w = d < best + 1e-4; C[w] = c(V[w]) if callable(c) else lin(c); best = np.where(w, d, best)
    return V, N, T, C
def several(groups, step, keep=1.):
    """[(colour, parts without colours, step's share)]: each skinned by itself, so that where one cloth ends and the skin begins is a clean line"""
    A = [skin([(f, c, k) for f, k in ps], step * q, keep) for c, ps, q in groups]; n = 0; o = [[], [], [], []]
    for V, N, T, C in A: o[0].append(V); o[1].append(N); o[2].append(T + n); o[3].append(C); n += len(V)
    return tuple(np.concatenate(q) for q in o)
def lin(h): c = np.array([int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def put(g, S, mat):
    """lays a skin down with the kit, its colours as tints"""
    V, N, T, C = S; g.add(V, N, V[:, [0, 1]], T, mat); g.K[-1] = C.copy()
