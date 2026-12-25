"""What grows along the paths and walls, plant by plant: the thick bands of mạch môn that hem every path (over the two dark strips tk.edge lays, which stay as their inside), and the big strap-leaved clumps at the
foot of the brick walls, as the panoramas of 3/2018 show both. tham(g, which): 'san' the courts, 'vuon' the garden since 2007, 'ho' the lake since 2007"""
import math, numpy as np; from tk import TK, G0; from vuon import core, hoc, vuongiam, hovan
def hems(*fs):
    """the borders other sets lay: [points, how high, closed]"""
    E = []
    class Rec(TK):
        def edge(g, pts, h=.24, mat='toc', closed=False, off=.10): E.append((np.array(pts, float), h, closed))
    for f, a, s in fs: f(Rec(seed=s), *a)
    return E
def clumps(g, P, S, Y, rng, mat, lean=.22, sides=3):
    """at each P (u, v) a tuft S times .78 m wide: three cards that lean out, one on top as it looks from above; Y: the ground there"""
    n = len(P); yaw = rng.uniform(0, 2 * math.pi, n); X, N, U, T = [], [], [], []; b = 0; c = np.stack([P[:, 0], Y, -P[:, 1]], 1); w = .78 * S
    for k in range(sides):
        a = yaw + k * math.pi / sides + rng.normal(0, .12, n); d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); o = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1); t = rng.normal(0, lean, n)[:, None]; f = (rng.random(n) < .5).astype(float); u0 = (1 + (rng.random(n) < .5)) / 3; h = w * .46 * rng.uniform(.9, 1.12, n); bot, top = c - d * w[:, None] / 2, c - d * w[:, None] / 2 + (o * t + [0, 1, 0]) * h[:, None]
        q = np.stack([bot, bot + d * w[:, None], top + d * w[:, None], top], 1); uu = np.stack([np.where(f > 0, 1, 0), np.where(f > 0, 0, 1), np.where(f > 0, 0, 1), np.where(f > 0, 1, 0)], 1); vv = np.tile([0, 0, .46, .46], (n, 1)); X.append(q); U.append(np.stack([u0[:, None] + (uu * .99 + .005) / 3, vv], -1)); e = np.stack([-d, d, d, -d], 1) * .55 + np.array([[0, .9, 0], [0, .9, 0], [0, 1, 0], [0, 1, 0]])[None]; N.append(e)
    a = yaw + .4; d = np.stack([np.cos(a), rng.normal(0, .14, n), np.sin(a)], 1) * w[:, None] * .46; o = np.stack([-np.sin(a), rng.normal(0, .14, n), np.cos(a)], 1) * w[:, None] * .46; m = c + np.array([0, 1, 0]) * (w * .235)[:, None]; X.append(np.stack([m - d - o, m + d - o, m + d + o, m - d + o], 1)); U.append(np.tile(np.array([[.004, .004], [.329, .004], [.329, .996], [.004, .996]])[None], (n, 1, 1))); N.append(np.tile([0, 1., 0], (n, 4, 1)))
    X, N, U = np.concatenate(X), np.concatenate(N), np.concatenate(U); k = len(X); i = np.arange(k)[:, None] * 4; N = N / np.linalg.norm(N, axis=-1, keepdims=True); g.add(X.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), np.concatenate([i + [0, 1, 2], i + [0, 2, 3]], 1).reshape(-1, 3), mat, U.reshape(-1, 2), 0)
TINT = ('mach', 'mach#e6ecd8', 'mach#d3dcc8')
def along(P, step, closed, rng, side=.0, jit=.05):
    P = np.vstack([P, P[:1]]) if closed else P; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(s[-1] / step)); t = (np.arange(n) + .5) / n * s[-1] + rng.normal(0, step * .18, n); q = np.stack([np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])], 1); e = np.stack([np.interp(t + .05, s, P[:, 0]), np.interp(t + .05, s, P[:, 1])], 1) - np.stack([np.interp(t - .05, s, P[:, 0]), np.interp(t - .05, s, P[:, 1])], 1); e /= np.maximum(np.linalg.norm(e, axis=1, keepdims=True), 1e-6); o = np.stack([-e[:, 1], e[:, 0]], 1); return q + o * (side * np.where(np.arange(n) % 2, 1, -1) + rng.normal(0, jit, n))[:, None]
WALLS = [[(-30.4, 5), (-29.8, 60)], [(31.2, 5), (32.8, 58.5)], [(-30.0, 67), (-30.3, 108)], [(34.0, 67), (35.0, 108)], [(-38.2, 162), (-39.0, 218)]]       # (the feet of the outer walls)
def thong(g, u, v, h, seed):
    """the smaller boughs of a Norfolk pine between those bay.tung lays: without them one looked through it"""
    with g.uv(u, v):
        q = np.random.default_rng(seed + 40); n = int(h / .46); up = np.array([0, 1, 0])
        for k in range(n):
            y = 2.0 + (h - 2.2) * (k / (n - 1)) ** .97; t = y / h; R0 = (2.45 * (1 - t ** 2.6) + .20) * .80; a0 = q.uniform(0, 6.28)
            for j in range(4 if t < .85 else 3):
                a = a0 + (j + q.uniform(-.2, .2)) * math.pi / 2; R = R0 * q.uniform(.60, 1.08); d = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)]); x = np.linspace(0, 1, 3); C = np.array([0, y, 0]) + d * (R * x)[:, None] + up * (R * (-.14 * np.sin(math.pi * x * .8) + .24 * x ** 2.2 + .03))[:, None]; w = min(.52, .27 * R + .07); T = [q_ for i in range(2) for q_ in ([i, i + 1, i + 4], [i, i + 4, i + 3])]
                for o0, o1, f0, f1, nn in ((-s * w, s * w, 0, 1, up), (0 * s, (s * .5 - up * .72) * w, .5, 1, up * .7 + s * .5), (0 * s, (-s * .5 - up * .72) * w, .5, 1, up * .7 - s * .5)): N = nn + d * .25; g.add(np.concatenate([C + o0, C + o1]), np.tile(N / np.linalg.norm(N), (6, 1)), np.concatenate([np.stack([x, np.full(3, f0)], 1), np.stack([x, np.full(3, f1)], 1)]), T, 'lathong', lm=0)
def tham(g, which):
    rng = np.random.default_rng({'san': 4, 'vuon': 5, 'ho': 6}[which]); E = hems(*{'san': [(core, (), 5), (hoc, (), 5)], 'vuon': [(vuongiam, ('d',), 8)], 'ho': [(hovan, ('c',), 9)]}[which]); step = .27 if which == 'san' else .34
    for P, h, closed in E:
        q = along(P, step, closed, rng, .085); n = len(q); S = rng.uniform(.78, 1.05, n) * (h / .24) ** .5 * (1 if which == 'san' else 1.12); k = rng.integers(0, 3, n)
        for i, mat in enumerate(TINT): j = k == i; j.any() and clumps(g, q[j], S[j], np.full(j.sum(), G0 - .015), rng, mat)
    if which == 'san':
        thong(g, -7.6, 151.6, 13.5, 3); thong(g, 6.4, 151.2, 14.2, 4)
        for W in WALLS:
            q = along(np.array(W, float), .95, False, rng, .25, .22); q = q[rng.random(len(q)) < .78]; S = rng.uniform(1.5, 2.5, len(q)); clumps(g, q, S, np.full(len(q), G0 - .03), rng, 'mach#e9efb4', .16)
