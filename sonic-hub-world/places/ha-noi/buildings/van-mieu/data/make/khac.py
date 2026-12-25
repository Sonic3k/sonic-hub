"""Carving: statues, cranes, tortoises, dragons out of fields of distance (what is added is added softly, what is cut is cut), turned into shapes by marching cubes and thinned to
as many triangles as they may cost. Lengths in metres; x to the right of who looks at it, y up, z towards him."""
import numpy as np, math, os, pickle, hashlib, inspect
from skimage.measure import marching_cubes
import fast_simplification
A = np.array
def ln(v): return np.sqrt((v * v).sum(-1))
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def ball(p, c, r): return ln(p - A(c, float)) - r
def egg(p, c, r, m=None):
    """an ellipsoid; m: a matrix that turns the point into its own axes"""
    q = p - A(c, float); q = q if m is None else q @ m; r = A(r, float); k0 = ln(q / r); k1 = ln(q / (r * r)); return np.where(k1 < 1e-9, -r.min(), k0 * (k0 - 1) / np.maximum(k1, 1e-9))
def cone(p, a, b, ra, rb):
    """a rod from a to b, ra thick at one end, rb at the other"""
    a, b = A(a, float), A(b, float); ab = b - a; t = np.clip(((p - a) @ ab) / max(ab @ ab, 1e-12), 0, 1); return ln(p - a - t[:, None] * ab) - (ra + (rb - ra) * t)
def rod(p, pts, r, k=0.):
    """a bent rod through points, its thickness along them"""
    pts = A(pts, float); r = np.broadcast_to(A(r, float), (len(pts),)); d = None
    for i in range(len(pts) - 1): e = cone(p, pts[i], pts[i + 1], r[i], r[i + 1]); d = e if d is None else smin(d, e, k)
    return d
def curve(ctrl, n=16):
    """a smooth line through points (Catmull-Rom)"""
    c = A(ctrl, float); c = np.vstack([2 * c[0] - c[1], c, 2 * c[-1] - c[-2]]); o = []
    for i in range(1, len(c) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, d, e = c[i - 1], c[i], c[i + 1], c[i + 2]; o.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
    return np.array(o + [c[-2]])
def box(p, c, h, r=0., m=None):
    q = p - A(c, float); q = q if m is None else q @ m; q = np.abs(q) - A(h, float) + r; return ln(np.maximum(q, 0)) + np.minimum(q.max(-1), 0) - r
def drum(p, c, r, h, e=0., ax=1):
    """an upright drum: r wide, h half as high, its edge rounded by e"""
    q = p - A(c, float); o = [i for i in range(3) if i != ax]; d = np.stack([np.hypot(q[:, o[0]], q[:, o[1]]) - r + e, np.abs(q[:, ax]) - h + e], -1); return ln(np.maximum(d, 0)) + np.minimum(d.max(-1), 0) - e
def ring(p, c, R, r, ax=1):
    q = p - A(c, float); o = [i for i in range(3) if i != ax]; return np.hypot(np.hypot(q[:, o[0]], q[:, o[1]]) - R, q[:, ax]) - r
def turned(ax, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return A({'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
def lathe(p, prof, c=(0, 0, 0)):
    """turned on the wheel: prof [(radius, height), …] from the top or the bottom, closed at the axis"""
    q = p - A(c, float); x = np.stack([np.hypot(q[:, 0], q[:, 2]), q[:, 1]], -1); P = A(prof, float); P = np.vstack([[0, P[0, 1]], P, [0, P[-1, 1]]]); d = np.full(len(x), 1e9); s = np.zeros(len(x), bool)
    for a, b in zip(P, np.roll(P, -1, 0)):
        e = b - a; w = x - a; t = np.clip((w @ e) / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, ln(w - t[:, None] * e)); k = (a[1] > x[:, 1]) != (b[1] > x[:, 1]); s ^= k & (x[:, 0] < a[0] + (x[:, 1] - a[1]) / ((b[1] - a[1]) or 1e-12) * (b[0] - a[0]))
    return np.where(s, -d, d)
def mirrored(f):
    """what is on one side is on the other"""
    return lambda p: f(np.abs(p) * [1, 0, 0] + p * [0, 1, 1])
def thin(V, T, n):
    """fewer triangles, those that matter least first: gently, as often as it takes"""
    for a in (2, 2, 3, 3, 4, 4, 5, 5, 6, 7):
        if len(T) <= n * 1.03: break
        v, t = fast_simplification.simplify(V.astype(np.float32), T.astype(np.int32), target_count=max(int(n), int(len(T) * .35)), agg=a); q = ln(np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])) > 1e-11; V, T = v.astype(float), t[q]
    u, i = np.unique(T, return_inverse=True); return V[u], i.reshape(-1, 3).astype(np.int32)
def carve(f, lo, hi, h, tris, block=12, slack=1.7):
    """the skin of f (negative inside) in the box lo…hi, seen in steps of h, thinned to so many triangles: points, triangles, normals"""
    lo, hi = A(lo, float) - 2 * h, A(hi, float) + 2 * h; n = np.ceil((hi - lo) / h).astype(int) + 1; n = ((n + block - 1) // block) * block + 1; g = np.full(n, 1., np.float32); B = (n - 1) // block
    c = np.stack(np.meshgrid(*[np.arange(b) for b in B], indexing='ij'), -1).reshape(-1, 3); mid = lo + (c * block + block / 2) * h; d = f(mid); R = block * h * math.sqrt(3) / 2 * slack; near = np.abs(d) < R
    for (i, j, k), v in zip(c[~near] * block, d[~near]): g[i:i + block + 1, j:j + block + 1, k:k + block + 1] = np.sign(v) * R * .5
    o = np.stack(np.meshgrid(*[np.arange(block + 1)] * 3, indexing='ij'), -1).reshape(-1, 3)
    for s in range(0, near.sum(), 400):
        q = c[near][s:s + 400] * block; P = (q[:, None] + o[None]).reshape(-1, 3); v = f(lo + P * h); g[P[:, 0], P[:, 1], P[:, 2]] = v
    V, T, _, _ = marching_cubes(g, 0., spacing=(h, h, h), gradient_direction='ascent'); V = V + lo; T = T.astype(np.int32)
    V, T = thin(V, T, tris)
    a, b, d_ = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ok = ln(np.cross(b - a, d_ - a)) > 1e-10; T = T[ok]; e = h * .6; N = np.stack([f(V + A(q) * e) - f(V - A(q) * e) for q in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], -1); N /= np.maximum(ln(N), 1e-9)[:, None]
    F = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); w = (F * N[T].mean(1)).sum(-1) < 0; T[w] = T[w][:, ::-1]; return V, T, N
STORE = '/home/claude/vm/make/khac'; os.makedirs(STORE, exist_ok=True)
def kept(name, make, *uses):
    """made once: until its own words, or those of what it uses, change"""
    key = hashlib.md5((inspect.getsource(make) + ''.join(inspect.getsource(u) for u in uses) + CORE).encode()).hexdigest()[:10]; f = f'{STORE}/{name}-{key}.pkl'
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    import time; t = time.time(); o = make(); pickle.dump(o, open(f, 'wb')); print(f'  carved {name}: ' + ', '.join(f'{k} {len(v[1])}' for k, v in o.items()), f'{time.time() - t:.0f} s', flush=True); return o
CORE = ''
