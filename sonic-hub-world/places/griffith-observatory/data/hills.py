"""The hills round about, to a kilometre and a half: a net laid over the laser survey of 2016 as closely as each place asks from where a man walks here (hills.npz: only what is seen from there), in the colours of `doi` (the survey from straight above, a metre a dot); and beyond them two rings of picture: the town to the south, and all that lies further off. Their light is not followed ray by ray: hills.npz says how much of each hour's sun and of the sky falls on every corner"""
import os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = 1536.
FAR = dict(gan=(1500., -21.0, 2.0, 108., 252.), xa=(4600., -14.0, 7.0, 0., 360.))              # a ring: how far off it stands, from and to what height it reaches (degrees), from and to what bearing
EYE = (-1., 30., 9.3)                                                                          # where the rings' pictures were made from
def load(): return np.load(os.path.join(HERE, 'hills.npz'))
def town(q):
    """which points lie where the near ring's picture begins: to the south, from 560 m, the houses stand there with their fronts; the net and the sheet under it have only their roofs"""
    _, _, _, b0, b1 = FAR['gan']; be = np.degrees(np.arctan2(q[:, 0] - EYE[0], EYE[1] - q[:, 2])) % 360; return (np.hypot(q[:, 0] - EYE[0], q[:, 2] - EYE[1]) > 585) & (be > b0 + 1) & (be < b1 - 1)
def net(g):
    Z = load(); P, T = Z['P'] / 100., Z['T'].astype(int); T = T[~town(P[T].mean(1))]; a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; n = np.cross(b - a, c - a); T[n[:, 1] < 0] = T[n[:, 1] < 0][:, ::-1]; n[n[:, 1] < 0] *= -1; N = np.zeros_like(P); [np.add.at(N, T[:, k], n) for k in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None]
    with g.tagged('hills'): g.add(P, N, np.stack([(P[:, 0] + R) / (2 * R), 1 - (P[:, 2] + R) / (2 * R)], 1), T, 'hill')
def under(g):
    """a coarse sheet some metres under the net: what shows between leaves where the net was left out, being hidden from the walks"""
    Z = load(); B = Z['base'] / 10.; o, k = Z['baseat']; n = len(B); x = o + np.arange(n) * k; P = np.stack([np.tile(x, (n, 1)), B, np.tile(x[:, None], (1, n))], 2); i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1)); a = (j * n + i).ravel(); T = np.concatenate([np.stack([a, a + n, a + n + 1], 1), np.stack([a, a + n + 1, a + 1], 1)]); gz, gx = np.gradient(B, k); N = np.stack([-gx, np.ones_like(B), -gz], 2); N /= np.linalg.norm(N, axis=2)[..., None]; Q = P.reshape(-1, 3); T = T[~town(Q[T].mean(1))]; g.add(Q, N.reshape(-1, 3), np.stack([(Q[:, 0] + R) / (2 * R), 1 - (Q[:, 2] + R) / (2 * R)], 1), T, 'hill')
def rings(g):
    if True:
        for name, (r, e0, e1, b0, b1) in FAR.items():
            k = 3 if name == 'xa' else 2; m = 36 if name == 'xa' else 18
            for i in range(k):
                b = np.radians(np.linspace(b0 + (b1 - b0) * i / k, b0 + (b1 - b0) * (i + 1) / k, m + 1)); q = []; u = []
                for v, e in ((0, e0), (.5, (e0 + e1) / 2), (1, e1)): q.append(np.stack([EYE[0] + r * np.sin(b), np.full(m + 1, EYE[2] + r * math.tan(math.radians(e))), EYE[1] - r * np.cos(b)], 1)); u.append(np.stack([np.linspace(0, 1, m + 1), np.full(m + 1, v)], 1))
                q, u = np.concatenate(q), np.concatenate(u); t = [w for j in range(2) for l in range(m) for w in ([j * (m + 1) + l, j * (m + 1) + l + 1, (j + 1) * (m + 1) + l + 1], [j * (m + 1) + l, (j + 1) * (m + 1) + l + 1, (j + 1) * (m + 1) + l])]; nn = np.array([EYE[0], 0, EYE[1]]) - q * [1, 0, 1]; nn /= np.linalg.norm(nn, axis=1)[:, None]; g.add(q, nn, u, t, '%s-%d' % (name, i + 1))
MAST = (-1861., -1801., 168.2, 270.0)                                                          # the mast on the top: where, its foot and its tip
LETTERS = dict(ends=((-2023.5, -1727.0), (-1923.0, -1740.5)), y=(134.9, 148.6), at=((0, .091), (.091, .165), (.214, .309), (.317, .414), (.393, .500), (.540, .665), (.685, .784), (.820, .907), (.907, 1.)))   # from the survey (their line, their tops), their places along it by 1633
def sign(g):
    """the white letters on the hill, 13.7 m high, over a hundred metres of slope, on their posts; and the mast on the top behind them (1602, 1632-1636)"""
    import mapbox_earcut as E
    H = lambda w: [[(0, 0), (.34, 0), (.34, .40), (.66, .40), (.66, 0), (1, 0), (1, 1), (.66, 1), (.66, .62), (.34, .62), (.34, 1), (0, 1)]]
    O = [[(.27, 0), (.73, 0), (1, .13), (1, .87), (.73, 1), (.27, 1), (0, .87), (0, .13)], [(.40, .20), (.33, .26), (.33, .74), (.40, .80), (.60, .80), (.67, .74), (.67, .26), (.60, .20)]]; D = [[(0, 0), (.72, 0), (1, .13), (1, .87), (.72, 1), (0, 1)], [(.33, .20), (.33, .80), (.58, .80), (.66, .74), (.66, .26), (.58, .20)]]; L = [[(0, 0), (1, 0), (1, .20), (.38, .20), (.38, 1), (0, 1)]]
    W_ = [[(.14, 0), (.36, 0), (.5, .36), (.64, 0), (.82, 0), (1, 1), (.76, 1), (.69, .56), (.57, 1), (.42, 1), (.31, .56), (.24, 1), (0, 1)]]; Y_ = [[(.30, 0), (.67, 0), (.67, .16), (1, 1), (.70, 1), (.50, .58), (.32, 1), (0, 1), (.30, .30)]]
    (ax, az), (bx, bz) = LETTERS['ends']; u = np.array([bx - ax, 0, bz - az]); n = np.array([-u[2], 0, u[0]]); n /= np.linalg.norm(n); y0, y1 = LETTERS['y']; n = n if n[2] > 0 else -n
    for shape, (a, b) in zip((H(1), O, L, L, Y_, W_, O, O, D), LETTERS['at']):
        R = [np.array(r, float) for r in shape]; q = np.concatenate(R); T = E.triangulate_float64(q, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); P = np.array([ax, 0, az]) + u * (a + (b - a) * q[:, :1]) + np.array([0, 1, 0]) * (y0 + (y1 - y0) * q[:, 1:]); m = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]) @ n; T[m < 0] = T[m < 0][:, ::-1]; g.add(P, [n] * len(P), q, T, 'letter')
        for f in (.12, .5, .88): p = np.array([ax, 0, az]) + u * (a + (b - a) * f) - n * .5; g.cyl((p[0], y0 - 5, p[2]), (p[0], y1 - .5, p[2]), .16, 'mastm', n=4, caps=False)
    x, z, m0, m1 = MAST; k = 15; w = lambda t: 4.6 * (1 - t) ** 1.25 + .5
    for i in range(k):
        ta, tb = i / k, (i + 1) / k; ya, yb = m0 + (m1 - m0) * ta, m0 + (m1 - m0) * tb; A, B = [[np.array([x + s * w(t), y, z + e * w(t)]) for s, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for t, y in ((ta, ya), (tb, yb))]; c = 'mastm' if i % 4 else 'mastr'
        for j in range(4): g.cyl(A[j], B[j], .24, c, n=4, caps=False); g.cyl(A[j], B[(j + 1) % 4], .12, c, n=3, caps=False); g.cyl(A[(j + 1) % 4], B[j], .12, c, n=3, caps=False); g.cyl(B[j], B[(j + 1) % 4], .12, c, n=3, caps=False)
    g.cyl((x, m1, z), (x, m1 + 9, z), .2, 'mastr', n=4)
