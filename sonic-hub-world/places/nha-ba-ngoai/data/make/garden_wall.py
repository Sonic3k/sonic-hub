"""python3 garden_wall.py [out.webp] [width] [spp] : the great picture on the long room's wall, a park of tulips in spring. It was a printed photograph, so it is not
painted here but photographed: a garden is laid out (lawn, beds, a wood against the light, a thatched hut, two walkers), lit by a sun and looked at through a lens; then
printed: a little soft, its greens deep, in eight sheets whose joints show. Nothing of it is cut from a photograph.
Its places are told as they lie in the picture: u from the left, d how far off (metres). What lies where was read off three prints of 1998 and three pictures of 2004 that show the wall, laid flat and matched on
one another by some hundreds of points: 3.19 m long and 2.37 m high, from 0.89 m past the pilaster to the corner."""
import sys, os, math, time; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
import numpy as np, cv2, plants, view; from kit import *; from glowpack import sky
ASP = 3.19 / 2.37; WF = 1.1465; HC = 1.95; R = np.random.default_rng(17)
X = lambda u, d: (u - .5) * WF * d
st = lambda a, b, t: (lambda q: q * q * (3 - 2 * q))(np.clip((np.asarray(t, float) - a) / (b - a), 0, 1))
ground = lambda x, d: .72 * st(5.5, 13., d) + .30 * st(24, 60, d) + .05 * np.sin(np.asarray(x) * .5 + 1) * st(4, 9, d)
lum = lambda *h: np.array([hexlin(q) for q in h])
SUN = nrm(np.array([.62, .60, -.34]))
def put(k, P, N, T, mat, K=None, U=None): k.add(P, N, np.zeros((len(P), 2)) if U is None else U, T, mat); (k.K.__setitem__(-1, np.clip(k.K[-1] * K, 0, 1.6)) if K is not None else None)
# ── tulips ──
def tulips(k, x, d, cols, size=1., simple=False, tall=.42):
    """one at every (x, d): a cup of petals on a stem between broad leaves; cols: for each its colour at the foot and at the rim"""
    n = len(x); y0 = ground(x, d); h = tall * R.uniform(.86, 1.12, n) * size; tilt = R.normal(0, .035, (n, 2)); tip = np.stack([x + tilt[:, 0], y0 + h, -d + tilt[:, 1]], 1)
    m = 6; ang = np.arange(m) / m * 2 * np.pi; prof = [(.010, 0.), (.026, .016), (.031, .036), (.024, .060)] if not simple else [(.016, 0.), (.032, .028), (.020, .058)]; r0 = R.uniform(0, 6.3, n); s = size * R.uniform(.85, 1.2, n) * 1.0; P, N, K = [], [], []
    for j, (r, y) in enumerate(prof):
        a = ang[None] + r0[:, None]; w = 1 + (.16 * np.cos(3 * ang) * (j / (len(prof) - 1)))[None]; yy = y + (.010 * np.cos(3 * ang + .6) if j == len(prof) - 1 else 0 * ang)[None]; P.append(tip[:, None] + np.stack([np.cos(a) * r * w * s[:, None], yy * s[:, None] * np.ones((n, 1)), np.sin(a) * r * w * s[:, None]], 2)); N.append(np.stack([np.cos(a), np.full((n, m), .35), np.sin(a)], 2)); t = j / (len(prof) - 1); K.append(np.repeat((cols[:, 0] * (1 - t) + cols[:, 1] * t)[:, None], m, 1))
    P, N, K = (np.concatenate(q, 1).reshape(-1, 3) for q in (P, N, K)); e = m * len(prof); T = [[j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m] for j in range(len(prof) - 1) for i in range(m)] + [[j * m + i, (j + 1) * m + (i + 1) % m, (j + 1) * m + i] for j in range(len(prof) - 1) for i in range(m)]
    put(k, P, nrm(N), (np.array(T)[None] + (np.arange(n) * e)[:, None, None]).reshape(-1, 3), 'petal', K)
    # stems and leaves: thin blades
    def blades(base, top, w, col, bend):
        c = len(base); side = nrm(np.cross(top - base, R.normal(0, 1, (c, 3)))) * w[:, None]; mid = (base + top) / 2 + bend; P = np.stack([base - side * .6, base + side * .6, mid - side, mid + side, top], 1); nn = nrm(np.cross(side, top - base)); nn = nn * np.sign(nn[:, 1:2] + 1e-6); put(k, P.reshape(-1, 3), np.repeat(nrm(nn + [0, .5, 0]), 5, 0), (np.array([[0, 1, 3], [0, 3, 2], [2, 3, 4]])[None] + (np.arange(c) * 5)[:, None, None]).reshape(-1, 3), 'blade', np.repeat(col, 5, 0))
    foot = np.stack([x, y0, -d], 1); g = lum('5f8a3c', '4c7a34', '7da052', '3f6a30')
    blades(foot, tip, np.full(n, .006), g[R.integers(0, 4, n)], np.zeros(3))
    for q in range(1 if simple else 3): a = R.uniform(0, 6.3, n); L = R.uniform(.55, .85, n) * h; blades(foot, foot + np.stack([np.cos(a) * L * .55, L, np.sin(a) * L * .55], 1), np.full(n, .024) * size, g[R.integers(0, 4, n)] * .9, np.stack([np.cos(a) * -.03, np.full(n, .05), np.sin(a) * -.03], 1))
def bed(k, u, d, ru, rd, cols, dens, size=1., simple=False, tall=.42, turn=0., soil=True):
    """an oval bed, its middle at (u, d): half as wide as `ru` of the picture, half as deep as rd metres. cols: (foot, rim) pairs"""
    cx = X(u, d); rx = ru * WF * d; n = int(dens * math.pi * rx * rd); q = np.sqrt(R.random(n)); a = R.uniform(0, 6.3, n); e = 1 + .07 * np.sin(a * 5 + u * 9) + .05 * np.sin(a * 9 + d); px, pd = np.cos(a) * q * rx * e, np.sin(a) * q * rd * e; c, s = math.cos(turn), math.sin(turn); x, dd = cx + px * c - pd * s, d + px * s + pd * c
    pal = np.array([lum(*p) for p in cols]); col = pal[R.integers(0, len(pal), n)] * R.uniform(.82, 1.14, (n, 1, 1)); tulips(k, x, dd, col, size, simple, tall)
    if soil:
        t = np.linspace(0, 2 * np.pi, 40, endpoint=False); f = 1.02 + .07 * np.sin(t * 5 + u * 9); ex, ed = np.cos(t) * rx * f, np.sin(t) * rd * f; ex, ed = cx + ex * c - ed * s, d + ex * s + ed * c; Q = [[(cx + (x_ - cx) * g_, float(ground(cx + (x_ - cx) * g_, d + (d_ - d) * g_)) + .02, -(d + (d_ - d) * g_)) for x_, d_ in zip(ex, ed)] for g_ in (.02, .5, 1.)]; k.net(np.array([q_ + q_[:1] for q_ in Q]), 'soil', lm=0, two=True)
# ── the wood ──
def trunk(k, u, d, r, h, lean=0., col='bark', limbs=3, leaf=('#c6d860', 26), seed=1, flare=1.5):
    q = np.random.default_rng(seed); x = X(u, d); y = float(ground(x, d)) - .1; P = [(x, y, -d), (x + lean * .1, y + .5, -d), (x + lean * .35, y + h * .3, -d), (x + lean * .7 + q.normal(0, .1), y + h * .65, -d + q.normal(0, .1)), (x + lean, y + h, -d)]; k.tube(P, [r * flare, r * 1.05, r * .92, r * .8, r * .62], col, n=14); C = []
    for i in range(limbs):
        t = q.uniform(.38, .95); a = q.uniform(0, 6.3); b = np.array([x + lean * t, y + h * t, -d]); L = q.uniform(1.6, 3.4); e = b + [math.cos(a) * L, q.uniform(.5, 2.2), math.sin(a) * L * .6]; k.tube([tuple(b), tuple((b + e) / 2 + [0, .25, 0]), tuple(e)], [r * .30, r * .18, r * .07], col, n=6); C += [(b + e) / 2, e]
    if leaf and C:
        n = leaf[1]; C = np.array(C); P = C[q.integers(0, len(C), n)] + q.normal(0, 1, (n, 3)) * [.75, .5, .6]; plants.cards(k, P, q.normal(0, 1, (n, 3)) + [0, .6, 0], leaf[2] if len(leaf) > 2 else 1.15, 'broad' if q.random() < .5 else 'fine', q, leaf[0])
def great(k, P, d, r, col, limbs, seed):
    """a trunk drawn where the picture has it: P (u, v) up its middle, r its half thickness at the middle; limbs: (where it leaves the trunk: v, [(u, v) …])"""
    g = np.random.default_rng(seed); at = lambda u, v, d_: np.array([X(u, d_), HC - (v - .515) * WF / ASP * d_, -d_]); C = np.array([at(u, v, d) for u, v in P]); C[0, 1] = float(ground(C[0, 0], d)) - .12; n = len(C); w = np.interp(np.linspace(0, 1, n), [0, .10, .35, 1], [1.55, 1.12, 1., .62]); t = np.linspace(0, n - 1, 5 * n); S = np.stack([np.interp(t, np.arange(n), C[:, i]) for i in range(3)], 1); S = (S + np.roll(S, 1, 0) + np.roll(S, -1, 0)) / 3; S[0], S[-1] = C[0], C[-1]; k.tube([tuple(p) for p in S], np.interp(t, np.arange(n), w) * r, col, n=16); E = []
    V = np.array([v for _, v in P])
    for v0, L in limbs:
        i = np.interp(-v0, -V, np.arange(n)); b = np.array([np.interp(i, np.arange(n), C[:, j]) for j in range(3)]); Q = [b] + [at(u, v, d + z) for (u, v), z in zip(L, np.linspace(-.2, -.9, len(L)))]; k.tube([tuple(q) for q in Q], np.linspace(.46, .14, len(Q)) * r, col, n=8); E += Q[1:]
        for _ in range(3): q0 = Q[-1]; e = q0 + g.normal(0, .5, 3) + [0, .35, 0]; k.tube([tuple(q0), tuple((q0 + e) / 2 + [0, .08, 0]), tuple(e)], [.13 * r, .09 * r, .04 * r], col, n=5); E.append(e)
def wood(k):
    q = np.random.default_rng(6); n = 300                                                # the far stems, thin, against the light
    for i in range(n):
        d = 22 + 46 * q.random() ** .8; u = q.uniform(-.06, 1.06); r = q.uniform(.016, .062) * (1 + d / 90) * (1.5 if q.random() < .10 else 1); x = X(u, d); y = float(ground(x, d)); h = q.uniform(15, 24); l = q.normal(0, .8); k.tube([(x, y, -d), (x + l * .4 + q.normal(0, .16), y + h * .45, -d), (x + l, y + h, -d)], [r, r * .75, r * .45], 'stem' if q.random() < .7 else 'bark', n=5, caps=False)
        for _ in range(int(q.integers(0, 4))): a = q.uniform(-1, 1); b = y + h * q.uniform(.15, .6); k.tube([(x + l * .4, b, -d), (x + l * .4 + a * 1.0, b + .9, -d), (x + l * .4 + a * 1.6, b + 2.4, -d)], [r * .42, r * .25, r * .10], 'stem', n=4, caps=False)
    hut = lambda u, d: (abs(u - .410) < .056) & (d < 21)
    for m, y0, y1, d0, d1, tint, sz, kind in ((5200, 3.0, 8.0, 24, 60, '#dde49a', .26, 'fine'), (9000, 6.8, 18, 20, 58, '#ccd684', .30, 'fine'), (6000, 4.4, 12, 17, 28, '#c4d07a', .24, 'fine'), (11000, .1, 2.2, 21.5, 44, '#b9cc7c', .36, 'broad'), (7000, .0, 1.3, 20.5, 46, '#8aa660', .36, 'fine')):
        c = 90 if y1 > 5 else 400; cd, cu, cy = q.uniform(d0, d1, c), q.uniform(-.05, 1.05, c), q.uniform(y0, y1, c); j = q.integers(0, c, m); d = cd[j] + q.normal(0, .5, m); u = cu[j] + q.normal(0, .022 if y1 > 5 else .012, m); keep = ~hut(u, d) & (d > 19); d, u, j = d[keep], u[keep], j[keep]; m = len(d); x = X(u, d); P = np.stack([x, ground(x, d) + np.maximum(cy[j] + q.normal(0, .75 if y1 > 5 else .22, m), .02), -d], 1); plants.cards(k, P, q.normal(0, 1, (m, 3)) + [0, .4, .5], sz, kind, q, tint)
    # the dark side: great trees hung with green over the picture's right third, the light lost under them
    c = 620; cu = .625 + .45 * q.random(c) ** .62; cd = q.uniform(13.5, 22, c); low = 1.45 + 2.6 * np.exp(-((cu - .64) / .05) ** 2); cy = low + (13 - low) * q.random(c) ** .95; j = q.integers(0, c, 36000); m = len(j); d = cd[j] + q.normal(0, .35, m); u = cu[j] + q.normal(0, .016, m); x = X(u, d); P = np.stack([x, ground(x, d) + cy[j] + q.normal(0, .30, m) - .35 * np.abs(q.normal(0, 1, m)), -d], 1); w = q.random(m) < .5; [plants.cards(k, P[z], q.normal(0, 1, (int(z.sum()), 3)) + [0, -.3, .6], .22, 'fine', q, t) for z, t in ((w, '#4c6640'), (~w, '#5f7c4c'))]
    c = 120; cu = .575 + .165 * q.random(c); cd = q.uniform(15.5, 19, c); cy = .35 + 2.6 * q.random(c) ** 1.4 * np.clip((cu - .555) / .10, .25, 1); j = q.integers(0, c, 9000); m = len(j); d = cd[j] + q.normal(0, .3, m); u = cu[j] + q.normal(0, .010, m); x = X(u, d); P = np.stack([x, ground(x, d) + np.maximum(cy[j] + q.normal(0, .20, m), .05), -d], 1); plants.cards(k, P, q.normal(0, 1, (m, 3)) + [0, .2, .5], .19, 'broad', q, '#a4bc6a')
def sprays(k):
    """the crowns of the great trees: fine young leaves in hanging tufts"""
    q = np.random.default_rng(23)
    for u0, su, n, v0, v1, d0, d1, tint in ((.05, .06, 2600, -.02, .42, 14, 19, '#c6d07e'), (.15, .055, 3000, -.02, .36, 11.5, 15, '#bccb74'), (.255, .045, 2300, -.02, .33, 11.5, 15, '#c4d07a'), (.345, .045, 2500, -.02, .42, 11, 15, '#c0cf70'), (.435, .035, 1700, -.02, .38, 14, 20, '#d2dc8c'), (.535, .050, 2400, -.02, .30, 11, 15, '#b9c86e'), (.62, .035, 1300, -.02, .34, 13, 17, '#a3b866')):
        n = int(n * 2.2); C = np.stack([q.normal(u0, su, 64), q.uniform(v0, v1, 64) * q.random(64) ** .30, q.uniform(d0, d1, 64)], 1); c = C[(64 * q.random(n) ** 1.3).astype(int)]; d = c[:, 2] + q.normal(0, .22, n); x = X(c[:, 0], c[:, 2]) + q.normal(0, .19, n); y = HC - (c[:, 1] - .515) * WF / ASP * c[:, 2] + q.normal(0, .12, n) - .30 * np.abs(q.normal(0, 1, n)); P = np.stack([x, y, -d], 1); w = q.random(n) < .45; [plants.cards(k, P[z], q.normal(0, 1, (int(z.sum()), 3)) + [0, -.2, .4], .135, 'fine', q, t) for z, t in ((w, '#8a9a58'), (~w, tint))]
def shade(k, sun):
    """trees that stand outside the picture throw their shadow into it: over the lawn in bars, not over the beds nor over the strip in front"""
    q = np.random.default_rng(11); n = 5200; u = q.uniform(-.1, 1.15, n); d = q.uniform(5.7, 24, n); bed_ = (((u - .35) / .38) ** 2 + ((d - 8.0) / 2.0) ** 2 < 1) | ((u > .58) & (u < .78) & (d > 9.2) & (d < 11.4)); bar = np.sin(d * 2.1 + u * 4.5 + .8 * np.sin(u * 9)) > -.25; keep = ~bed_ & bar & (d > 6.1 + .5 * np.sin(u * 7)); u, d = u[keep], d[keep]; x = X(u, d); G = np.stack([x, ground(x, d), -d], 1); L = q.uniform(19, 25, len(u)); P = G + np.array(sun)[None] * L[:, None]; top = HC + .47 * -P[:, 2]; P = P[P[:, 1] > top + .8]; plants.cards(k, P, np.tile(sun, (len(P), 1)), 1.15, 'broad', q)
def person(k, u, d, c1, c2, hair='2a1f1a', turn=0):
    x = X(u, d); y = float(ground(x, d))
    with k.at(x, y, -d, ry=turn, s=.30):
        for s in (-1, 1): k.tube([(s * .08, .04, s * .10), (s * .09, .48, s * .03), (s * .085, .90, 0)], [.055, .065, .085], 'mt#' + c2, n=8)
        k.lathe([(.001, .86), (.16, .88), (.17, 1.05), (.19, 1.32), (.15, 1.45), (.05, 1.50), (.001, 1.5)], 'mt#' + c1, 12); k.tube([(-.20, 1.38, 0), (-.26, 1.10, .02), (-.20, .86, .10)], [.055, .05, .04], 'mt#' + c1, n=7); k.tube([(.20, 1.38, 0), (.27, 1.12, .0), (.12, 1.02, .16)], [.055, .05, .04], 'mt#' + c1, n=7)
        k.ball(0, 1.62, 0, .10, 'mt#c79f86', 12, 9, 1.2); k.ball(0, 1.65, -.025, .115, 'mt#' + hair, 12, 9, 1.15); k.ball(.24, .92, .02, .10, 'mt#d8cdb4', 9, 7, 1.2)
def scene():
    k = Kit(lm=0)
    # the lawn, its mown stripes and its tufts
    U = np.linspace(-.25, 1.25, 130); D = 3.2 * (75 / 3.2) ** np.linspace(0, 1, 120); G = np.array([[(X(u, d), float(ground(X(u, d), d)), -d) for u in U] for d in D]); k.net(G, 'lawn', lm=0, uv=np.stack([G[..., 0], -G[..., 2]], 2))
    n = 95000; d = 4.0 + 9.5 * R.random(n) ** 1.5; u = R.uniform(-.03, 1.03, n); x = X(u, d); b = np.stack([x, ground(x, d) - .004, -d], 1); h = R.uniform(.035, .085, n); lean = R.normal(0, .028, (n, 2)); t = b + np.stack([lean[:, 0], h, lean[:, 1]], 1); w = np.stack([np.full(n, .0045), np.zeros(n), np.zeros(n)], 1) * (1 + d / 8)[:, None]; dry = (st(6.6, 5.2, d) if False else 1 - st(5.0, 6.6, d))[:, None]; K = (lum('6d8f34', '587f2e', '7f963a', '8f9a44', '4b7029')[R.integers(0, 5, n)] * (1 - dry) + lum('b4b04a', '9aa03e', 'c4b85a', '87953a', 'a8a848')[R.integers(0, 5, n)] * dry) * R.uniform(.8, 1.2, (n, 1)); put(k, np.stack([b - w, b + w, t], 1).reshape(-1, 3), np.tile([0, .8, .6], (3 * n, 1)), np.arange(3 * n).reshape(-1, 3), 'blade', np.repeat(K, 3, 0))
    # the great bed in the middle: five petals of it, a ribbon of grape hyacinths behind and beside
    PINK = [('f6e3da', 'ee9db4'), ('f4dcd4', 'e88aa8'), ('f8ece2', 'f3b6c4'), ('f1d2cc', 'dd7697')]; PALE = [('f8e6dc', 'f0a4b4'), ('f4d6ce', 'e8889f'), ('faeee4', 'f4bcc6'), ('f2ccc6', 'df7894')]; DEEP = [('f0c4c8', 'd8668c'), ('eeb6c0', 'cf5a86'), ('f3d0d0', 'e283a2')]; LIL = [('ecc0d4', 'c9689c'), ('f0cfdc', 'd884ae'), ('e8b4cc', 'b95890')]; YEL = [('f2d650', 'f0c21c'), ('f5df6a', 'f3cc30'), ('ecc93c', 'e2ad14')]; BLUE = [('5a62b8', '4450a8'), ('6a74c8', '5560b8'), ('4a4fa0', '3a4290')]
    ORA = [('f0a030', 'e2561e'), ('eeb04a', 'ea6a28'), ('e88a2a', 'd2421a')]; RED = [('d84a26', 'c22a1c'), ('e0582e', 'cf3420'), ('c83a24', 'aa1f1a')]; CRE = [('f8f2d8', 'f4ecc8'), ('f4ecd0', 'efe0b0')]
    for u, d, ru, rd, c, n in ((.185, 6.95, .168, 1.05, PALE + PALE[1:2] + PINK[:2], 400), (.545, 7.05, .137, 1.0, PALE + PINK[:1], 400), (.155, 9.10, .112, .70, DEEP, 380), (.327, 9.70, .056, .36, LIL, 380), (.560, 8.80, .088, .52, LIL + PINK[:1], 380), (.363, 8.75, .123, .70, YEL, 400)): bed(k, u, d, ru, rd, c, n, .68)
    for u, d in ((-.02, 8.45), (.02, 8.45), (.06, 8.42), (.10, 8.45), (.14, 8.50), (.18, 8.55), (.22, 8.60)): bed(k, u, d, .032, .26, BLUE, 620, .50, True, .22)
    for u, d in ((.365, 10.2), (.40, 10.25), (.44, 10.25), (.48, 10.1), (.52, 9.95), (.56, 9.85), (.590, 9.8)): bed(k, u, d, .034, .30, BLUE, 560, .55, True, .24)
    bed(k, .672, 9.95, .085, .42, ORA + ORA + RED[:1], 420, .66, True); bed(k, .800, 9.75, .090, .36, YEL + ORA, 420, .66, True); bed(k, .820, 9.05, .092, .46, ORA + RED[1:2], 420, .66, True); bed(k, .955, 9.4, .060, .40, RED + ORA[:1], 380, .66, True)
    # farther off
    for u, d, ru, rd, c, z in ((.03, 20.5, .055, .8, RED, .72), (.10, 20, .060, .8, RED + RED + CRE[:1], .72), (.155, 20.5, .035, .6, RED, .72), (.215, 18.4, .035, .7, CRE + YEL + RED[:1], .70), (.285, 15.4, .020, .4, ORA + RED, .64), (.40, 15.0, .045, .50, YEL + ORA, .68), (.475, 14.6, .050, .50, ORA + RED[:1] + CRE, .68), (.545, 15.0, .020, .5, CRE, .68), (.505, 12.0, .046, .34, RED + LIL[1:2], .66), (.515, 11.45, .050, .26, CRE, .60), (.600, 11.15, .046, .34, ORA + YEL[:1], .66), (.655, 11.35, .034, .34, RED + ORA, .66), (.615, 12.8, .048, .40, RED + CRE[:1], .66), (.665, 13.5, .055, .45, CRE + RED, .66), (.725, 12.4, .035, .40, CRE + YEL, .66), (.80, 11.5, .020, .30, YEL, .66), (.90, 11.8, .040, .35, ORA + RED, .66)): bed(k, u, d, ru, rd, c, 210, z, True, .40)
    for i in range(80): u, d = (.225 + .125 * R.random(), 10.8 + 1.5 * R.random()); x = X(u, d); plants.cards(k, np.array([[x + R.normal(0, .18), float(ground(x, d)) + .07 + .11 * R.random(), -d + R.normal(0, .12)] for _ in range(9)]), np.tile([0, 1., .3], (9, 1)), .22, 'long', R, '#54764a')
    # the sandy path, a stepped way up to the wood
    t = np.linspace(0, 1, 40); pu, pd = .335 + .345 * t, 11.75 - 1.15 * t; k.net(np.array([[(X(u, d + s_), float(ground(X(u, d + s_), d + s_)) + .015, -(d + s_)) for u, d in zip(pu, pd)] for s_ in (.20, 0, -.20)]), 'mt#e6d8bc', lm=0, two=True)
    for i in range(6): u, d = .712 + .003 * i, 10.8 + .42 * i; x = X(u, d); y = float(ground(x, d)) + .05 * i; k.box(x - .30, y, -d - .4, x + .30, y + .05, -d, 'mt#8a7658', lm=0); k.cyl((x - .32, y + .03, -d + .03), (x + .32, y + .03, -d + .03), .03, 'mt#5a4430', n=6)
    person(k, .676, 12.0, '2f3a52', '262a34', turn=25); person(k, .702, 10.95, '4a3c34', '2c3448', '3a2618', turn=170)
    x, d = X(.410, 19.6), 19.6; y = float(ground(x, d))                                                            # the hut under its dark thatch, one white window
    with k.at(x, y - .06, -d, s=.36, ry=-16): k.box(-2.2, 0, -1.4, 2.2, 1.5, 1.4, 'mt#4a3c2e', lm=0); k.box(1.0, .45, 1.4, 1.7, 1.15, 1.44, 'mt#f0ede4', lm=0); k.add([(-2.9, 1.2, 1.9), (2.9, 1.2, 1.9), (2.2, 2.9, 0), (-2.4, 2.9, 0), (-2.9, 1.2, -1.9), (2.9, 1.2, -1.9)], [(0, .7, .7)] * 4 + [(0, .7, -.7)] * 2, np.zeros((6, 2)), [[0, 1, 2], [0, 2, 3], [5, 4, 3], [5, 3, 2], [4, 0, 3], [1, 5, 2]], 'mt#54452f', lm=0); k.add([(.6, 1.2, 1.95), (2.3, 1.2, 1.95), (1.45, 2.7, 1.6)], [(0, 0, 1)] * 3, np.zeros((3, 2)), [[0, 1, 2]], 'mt#3c3024', lm=0)
    # the great trunks
    LF = '#bccb74'
    great(k, [(.172, .625), (.176, .50), (.184, .34), (.194, .16), (.186, -.02)], 13.0, .235, 'bark', [(.17, [(.215, .09), (.235, .02)]), (.24, [(.150, .19), (.120, .16), (.09, .20)])], 41)
    great(k, [(.268, .628), (.265, .50), (.262, .34), (.256, .16), (.262, -.04)], 12.7, .165, 'bark', [(.30, [(.285, .22), (.315, .15)]), (.20, [(.235, .13), (.21, .07)])], 42)
    great(k, [(.350, .638), (.353, .50), (.354, .40), (.350, .26), (.357, .10), (.35, -.02)], 12.1, .125, 'bark', [(.40, [(.325, .335), (.300, .27)]), (.42, [(.385, .36), (.40, .30)]), (.30, [(.38, .22), (.40, .15)])], 43)
    great(k, [(.430, .585), (.431, .47), (.434, .33), (.428, .18), (.436, .02)], 19.5, .085, 'bark', [(.485, [(.452, .475), (.470, .43), (.478, .37)]), (.36, [(.410, .30), (.395, .22)])], 44)
    great(k, [(.567, .640), (.561, .52), (.553, .42), (.545, .345), (.530, .26), (.534, .10), (.52, -.02)], 12.0, .118, 'pale', [(.46, [(.535, .405), (.505, .385), (.49, .35)]), (.345, [(.525, .335), (.495, .355), (.455, .335), (.44, .29)]), (.36, [(.565, .29), (.585, .20), (.60, .11)])], 45)
    great(k, [(.948, .600), (.930, .545), (.900, .40), (.880, .28), (.866, .12), (.860, -.02)], 11.2, .115, 'pale', [], 46)
    for i, (u, d, r, l) in enumerate(((.085, 21, .10, .3), (.115, 24, .09, -.2), (.055, 23, .08, .1), (.205, 22, .10, .2), (.235, 25, .08, .2), (.305, 24, .08, -.3), (.482, 23, .09, .2), (.515, 26, .08, -.1), (.62, 21, .10, .3), (.665, 20, .13, -.1), (.735, 17, .17, .1), (.775, 16, .20, -.1), (.985, 15, .15, .1), (.835, 18, .12, 0))): trunk(k, u, d, r, 17, l, seed=60 + i, leaf=(LF if u < .64 else '#5f7a3c', 220, .30), limbs=4, flare=1.25)
    wood(k); sprays(k); shade(k, SUN); k.quad((0, -5, 5), (1, -5, 5), (1, -4, 5), (0, -4, 5), 'soil', lm=8); return k.done()                         # (one face with a light map of its own: the reckoner asks for it)
MATS = dict(petal=dict(color='#ffffff', rough=.6, two=True, thin=.42), blade=dict(color='#ffffff', rough=.6, two=True, thin=.35), lawn=dict(map='g_turf', color='#8f9a5c', tile=[3.4, 3.4], rough=.95), soil=dict(color='#2c3a1c', rough=1., two=True), mt=dict(color='#ffffff', rough=.9), bark=dict(map='g_bark', color='#8a765c', tile=[1.6, 1.1], rough=.95), pale=dict(map='g_bark', color='#d8bf9a', tile=[1.6, 1.1], rough=.95), stem=dict(color='#5f5a48', rough=.95), **{k: v for k, v in plants.MATS.items() if k != 'bark'})
def bark_():
    r = np.random.default_rng(8); S = 512; g = lambda a, sx, sy: cv2.GaussianBlur(np.pad(a, 64, mode='wrap').astype(np.float32), (0, 0), sigmaX=sx, sigmaY=sy)[64:-64, 64:-64]; n = lambda sx, sy: (lambda q: q / q.std())(g(r.normal(0, 1, (S, S)), sx, sy)); f = np.abs(n(4, 26) * .8 + n(2, 10) * .5 + n(9, 40) * .5); v = np.clip(.30 + .42 * np.clip(f, 0, 1.6) + .07 * n(1, 2), .05, 1.4); a = np.clip(v[..., None] * [104, 122, 138], 0, 255).astype(np.uint8); cv2.imwrite('/tmp/g_bark.png', a.transpose(1, 0, 2))                                                       # (a tube wears its picture lying down)
    b = np.clip(.72 + .16 * n(26, 26) + .10 * n(5, 5) + .10 * n(1, 1), .2, 1.3); w = np.clip(n(40, 40) * .35 + .5, 0, 1); a = b[..., None] * ([70, 138, 118] * (1 - w[..., None]) + [84, 160, 168] * w[..., None]); cv2.imwrite('/tmp/g_turf.png', np.clip(a, 0, 255).astype(np.uint8))
def printed(a, W, H):
    """as a wall-sized print has it: a little soft, deep in its greens, eight sheets, a gloss that has dulled"""
    a = a.astype(np.float32); s = W / 2048; a = cv2.addWeighted(cv2.GaussianBlur(a, (0, 0), .75 * s + .2), .86, cv2.GaussianBlur(a, (0, 0), 16 * s), .14, 0); g = a.mean(2, keepdims=True); a = g + (a - g) * 1.16; a = 255 * np.clip(a / 255, 0, 1) ** 1.04; a = a @ np.array([[.93, .02, 0.], [.03, .93, .06], [0., .05, .97]], np.float32) + [5, 6, 4]
    r = np.random.default_rng(3).normal(0, 1, (H, W, 1)).astype(np.float32); a = a + cv2.GaussianBlur(r, (0, 0), .8 * s + .3)[..., None] * 5; f = np.zeros((H, W), np.float32); w = max(1, int(round(s)))
    for i in (1, 2, 3): f[:, W * i // 4 - w:W * i // 4 + w] = .20; a[:, W * i // 4:W * i // 4 + 6 * w] += 5
    f[H // 2 - w:H // 2 + w] = .16; return (a * (1 - f[..., None]) + 46 * f[..., None]).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'garden.webp'); W = int(sys.argv[2]) if len(sys.argv) > 2 else 1856; spp = int(sys.argv[3]) if len(sys.argv) > 3 else 96; H = int(round(W / ASP)); t = time.time()
    bark_(); tex = '/tmp/garden_tex'; os.makedirs(tex, exist_ok=True); [cv2.imwrite(f'{tex}/{a}.webp', cv2.imread(b, -1), [cv2.IMWRITE_WEBP_QUALITY, 95]) for a, b in (('g_bark', '/tmp/g_bark.png'), ('g_turf', '/tmp/g_turf.png'), ('leaves', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'leaves.webp')), ('frond', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'frond.webp')), ('concrete', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'concrete.webp')))]
    lv = cv2.imread(f'{tex}/leaves.webp', -1).astype(np.float32); lv[..., :3] = np.clip(lv[..., :3] * [1.25, 1.62, 1.6] + [4, 16, 14], 0, 252); cv2.imwrite(f'{tex}/leaves.webp', lv.astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 95])      # (young leaves: spring)
    m = scene(); print(len(m['T']), 'triangles', round(time.time() - t), 's', flush=True); sun = SUN; look_ = view.Look(m, MATS, (sun, np.array([1., .92, .68]) * 8.5, .01), sky('#b9cbd4', '#eef0dc', '#fdf8da', '#5a6a3a', sun, '#fff0c4') * 1.55, W=64, pics=tex); look_.auto = False
    fw = nrm(np.array([0, -.002, -1.])); N = np.array([[1., 0, 0], np.cross(fw, [1., 0, 0]) * -1, fw]); N[1] = np.cross(fw, N[0]); K = dict(R=N, f=W / WF, W=W, H=H, c=(W / 2, H * .515)); o = look_.pic([0, HC, 0], spp=spp, depth=5, ex=float(os.environ.get('EX', .62)), **K).astype(np.float32); g = W / 2048
    if os.environ.get('MIST', '1') == '1':                                                 # the haze of a morning between the far stems
        A = 4; z = np.zeros((H, W), np.float32)
        for i in range(A): _, _, _, z_ = look_.pl.sc.image(np.array([0, HC, 0.]), N, W / WF, W, H, (W / 2 + (i % 2 - .5) * .5, H * .515 + (i // 2 - .5) * .5), 1, 1); z += (1 - np.exp(-np.maximum(np.minimum(np.nan_to_num(z_, nan=90., posinf=90.), 90.) - 13, 0) / 30)) / A
        m_ = (z * .74)[..., None]; o = o * (1 - m_) + np.array([208, 222, 222], np.float32) * m_
    o = o.clip(0, 255).astype(np.uint8); cv2.imwrite('/tmp/garden_raw.png', o); cv2.imwrite(out, printed(o, W, H), [cv2.IMWRITE_WEBP_QUALITY, 82] if out.endswith('webp') else [1, 92]); print(out, os.path.getsize(out) // 1000, 'kB', round(time.time() - t), 's')
