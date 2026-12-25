"""python3 garden_wall.py [out.webp] [width] [spp] : the great picture on the long room's wall, a park of tulips in spring. It was a printed photograph, so it is not
painted here but photographed: a garden is laid out (lawn, beds, a wood against the light, a thatched hut, two walkers), lit by a sun and looked at through a lens; then
printed: a little soft, its greens deep, in eight sheets whose joints show. Nothing of it is cut from a photograph.
Its places are told as they lie in the picture: u from the left, d how far off (metres)."""
import sys, os, math, time; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
import numpy as np, cv2, plants, view; from kit import *; from glowpack import sky
ASP = 3.62 / 2.42; WF = 2048 / 1607.; HC = 1.95; R = np.random.default_rng(17)
X = lambda u, d: (u - .5) * WF * d
st = lambda a, b, t: (lambda q: q * q * (3 - 2 * q))(np.clip((np.asarray(t, float) - a) / (b - a), 0, 1))
ground = lambda x, d: 1.0 * st(5.5, 15.5, d) + .30 * st(15, 55, d) + .05 * np.sin(np.asarray(x) * .5 + 1) * st(4, 9, d)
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
        n = leaf[1]; C = np.array(C); P = C[q.integers(0, len(C), n)] + q.normal(0, 1, (n, 3)) * [.75, .5, .6]; plants.cards(k, P, q.normal(0, 1, (n, 3)) + [0, .6, 0], 1.15, 'broad' if q.random() < .5 else 'fine', q, leaf[0])
def wood(k):
    q = np.random.default_rng(6); n = 420                                                # the far stems, thin, against the light
    for i in range(n):
        d = 26 + 50 * q.random() ** .8; u = q.uniform(-.06, 1.06); r = q.uniform(.025, .095) * (1 + d / 90) * (1.6 if q.random() < .12 else 1); x = X(u, d); y = float(ground(x, d)); h = q.uniform(15, 24); l = q.normal(0, .8); k.tube([(x, y, -d), (x + l * .4 + q.normal(0, .16), y + h * .45, -d), (x + l, y + h, -d)], [r, r * .75, r * .45], 'stem' if q.random() < .6 else 'bark', n=5, caps=False)
        for _ in range(int(q.integers(0, 3))): a = q.uniform(-1, 1); b = y + h * q.uniform(.2, .6); k.tube([(x + l * .4, b, -d), (x + l * .4 + a * 1.1, b + .9, -d), (x + l * .4 + a * 1.7, b + 2.4, -d)], [r * .42, r * .25, r * .10], 'stem', n=4, caps=False)
    hut = lambda u, d: (abs(u - .44) < .052) & (d < 41)
    for m, y0, y1, d0, d1, tint, sz, kind in ((5200, 2.4, 8.0, 25, 62, '#e3ec86', .62, 'fine'), (6200, 6.0, 18, 22, 62, '#cfe070', .80, 'fine'), (2600, 5.0, 12, 17, 30, '#d8e678', .60, 'fine'), (2600, .3, 3.4, 27, 46, '#a4c25a', .85, 'broad'), (2600, .0, 2.0, 25, 50, '#6d9444', .95, 'fine')):
        d = q.uniform(d0, d1, m); u = q.uniform(-.05, 1.05, m); keep = ((y1 < 5) | (q.random(m) < .16 + .84 * np.abs(np.sin(u * 13 + 1.7) * np.sin(u * 31 + d * .2)))) & ~hut(u, d); d, u = d[keep], u[keep]; m = len(d); x = X(u, d); P = np.stack([x, ground(x, d) + q.uniform(y0, y1, m), -d], 1); plants.cards(k, P, q.normal(0, 1, (m, 3)) + [0, .4, .5], sz, kind, q, tint)
    # the dark side: firs hung with green at the picture's right
    m = 3600; u = 1.03 - .20 * np.abs(q.normal(0, 1, m)) * .62; d = q.uniform(17, 27, m); x = X(u, d); P = np.stack([x, ground(x, d) + 1.2 + 10 * q.random(m) ** .9, -d], 1); plants.cards(k, P, q.normal(0, 1, (m, 3)) + [0, -.3, .6], .72, 'long', q, '#6f8f52')
def sprays(k):
    q = np.random.default_rng(23)
    for u0, su, n, y0, y1, d0, d1, tint, sz in ((.03, .10, 900, 4.2, 9.5, 11, 17, '#f0f58a', .46), (.17, .09, 620, 5.2, 9.5, 12, 18, '#e4ee78', .46), (.30, .07, 420, 5.6, 9.5, 13, 18, '#dcea70', .46), (.43, .07, 380, 5.4, 10, 14, 20, '#e9f082', .46), (.585, .06, 460, 4.8, 10, 15, 20, '#d8e66c', .46), (.70, .05, 300, 5.4, 10, 14, 20, '#b9cf58', .46), (.88, .09, 700, 4.6, 9.5, 11, 15, '#9dbb4e', .50)):
        C = np.stack([q.normal(u0, su, 26), q.uniform(y0, y1, 26) + 1.2 * q.random(26), q.uniform(d0, d1, 26)], 1); c = C[q.integers(0, 26, n)]; d = c[:, 2] + q.normal(0, .3, n); x = X(c[:, 0], c[:, 2]) + q.normal(0, .55, n); P = np.stack([x, ground(x, d) + c[:, 1] + q.normal(0, .34, n) - .35 * np.abs(q.normal(0, 1, n)), -d], 1); plants.cards(k, P, q.normal(0, 1, (n, 3)) + [0, -.2, .4], sz, 'fine' if u0 < .8 else 'broad', q, tint)
def shade(k, sun):
    """trees that stand outside the picture throw their shadow into it: over the lawn in bars, not over the beds nor over the strip in front"""
    q = np.random.default_rng(11); n = 5200; u = q.uniform(-.1, 1.15, n); d = q.uniform(5.7, 24, n); bed_ = (((u - .30) / .36) ** 2 + ((d - 8.6) / 2.45) ** 2 < 1) | ((u > .60) & (d > 8.8) & (d < 12.9)); bar = np.sin(d * 2.1 + u * 4.5 + .8 * np.sin(u * 9)) > -.25; keep = ~bed_ & bar & (d > 6.1 + .5 * np.sin(u * 7)); u, d = u[keep], d[keep]; x = X(u, d); G = np.stack([x, ground(x, d), -d], 1); L = q.uniform(19, 25, len(u)); P = G + np.array(sun)[None] * L[:, None]; top = HC + .47 * -P[:, 2]; P = P[P[:, 1] > top + .8]; plants.cards(k, P, np.tile(sun, (len(P), 1)), 1.15, 'broad', q)
def person(k, u, d, c1, c2, hair='2a1f1a', turn=0):
    x = X(u, d); y = float(ground(x, d))
    with k.at(x, y, -d, ry=turn):
        for s in (-1, 1): k.tube([(s * .08, .04, s * .10), (s * .09, .48, s * .03), (s * .085, .90, 0)], [.055, .065, .085], 'mt#' + c2, n=8)
        k.lathe([(.001, .86), (.16, .88), (.17, 1.05), (.19, 1.32), (.15, 1.45), (.05, 1.50), (.001, 1.5)], 'mt#' + c1, 12); k.tube([(-.20, 1.38, 0), (-.26, 1.10, .02), (-.20, .86, .10)], [.055, .05, .04], 'mt#' + c1, n=7); k.tube([(.20, 1.38, 0), (.27, 1.12, .0), (.12, 1.02, .16)], [.055, .05, .04], 'mt#' + c1, n=7)
        k.ball(0, 1.62, 0, .10, 'mt#c79f86', 12, 9, 1.2); k.ball(0, 1.65, -.025, .115, 'mt#' + hair, 12, 9, 1.15); k.ball(.24, .92, .02, .10, 'mt#d8cdb4', 9, 7, 1.2)
def scene():
    k = Kit(lm=0)
    # the lawn, its mown stripes and its tufts
    U = np.linspace(-.25, 1.25, 130); D = 3.2 * (75 / 3.2) ** np.linspace(0, 1, 120); G = np.array([[(X(u, d), float(ground(X(u, d), d)), -d) for u in U] for d in D]); k.net(G, 'lawn', lm=0, uv=np.stack([G[..., 0], -G[..., 2]], 2))
    n = 95000; d = 4.0 + 9.5 * R.random(n) ** 1.5; u = R.uniform(-.03, 1.03, n); x = X(u, d); b = np.stack([x, ground(x, d) - .004, -d], 1); h = R.uniform(.035, .085, n); lean = R.normal(0, .028, (n, 2)); t = b + np.stack([lean[:, 0], h, lean[:, 1]], 1); w = np.stack([np.full(n, .0045), np.zeros(n), np.zeros(n)], 1) * (1 + d / 8)[:, None]; dry = (st(6.6, 5.2, d) if False else 1 - st(5.0, 6.6, d))[:, None]; K = (lum('6d8f34', '587f2e', '7f963a', '8f9a44', '4b7029')[R.integers(0, 5, n)] * (1 - dry) + lum('b4b04a', '9aa03e', 'c4b85a', '87953a', 'a8a848')[R.integers(0, 5, n)] * dry) * R.uniform(.8, 1.2, (n, 1)); put(k, np.stack([b - w, b + w, t], 1).reshape(-1, 3), np.tile([0, .8, .6], (3 * n, 1)), np.arange(3 * n).reshape(-1, 3), 'blade', np.repeat(K, 3, 0))
    # the great bed in the middle: five petals of it, a ribbon of grape hyacinths behind and beside
    PINK = [('f6e3da', 'ee9db4'), ('f4dcd4', 'e88aa8'), ('f8ece2', 'f3b6c4'), ('f1d2cc', 'dd7697')]; PALE = [('fbf2e6', 'f4b9c2'), ('f7e6dc', 'ee9fb2'), ('fdf6ec', 'f7cdd2'), ('f6ddd4', 'e98ba4')]; DEEP = [('f0c4c8', 'd8668c'), ('eeb6c0', 'cf5a86'), ('f3d0d0', 'e283a2')]; LIL = [('ecc0d4', 'c9689c'), ('f0cfdc', 'd884ae'), ('e8b4cc', 'b95890')]; YEL = [('f2d650', 'f0c21c'), ('f5df6a', 'f3cc30'), ('ecc93c', 'e2ad14')]; BLUE = [('5a62b8', '4450a8'), ('6a74c8', '5560b8'), ('4a4fa0', '3a4290')]
    ORA = [('f0a030', 'e2561e'), ('eeb04a', 'ea6a28'), ('e88a2a', 'd2421a')]; RED = [('d84a26', 'c22a1c'), ('e0582e', 'cf3420'), ('c83a24', 'aa1f1a')]; CRE = [('f8f2d8', 'f4ecc8'), ('f4ecd0', 'efe0b0')]
    for a in ((.150, 7.5, .150, 1.25, PALE + PALE[1:2] + PINK[:2], 175), (.455, 7.7, .165, 1.30, PALE + PINK[:1], 175), (.115, 9.9, .125, .80, DEEP, 165), (.50, 10.1, .115, .78, LIL, 165), (.305, 9.4, .088, .92, YEL, 180)): bed(k, *a)
    for u, d in ((-.03, 8.55), (.01, 8.7), (.05, 8.8), (.09, 8.75)): bed(k, u, d, .040, .34, BLUE, 460, .55, True, .22)
    for u, d in ((.30, 11.0), (.36, 11.35), (.42, 11.65), (.48, 11.85), (.54, 11.95), (.60, 12.0), (.645, 12.0)): bed(k, u, d, .046, .40, BLUE, 420, .60, True, .24)
    bed(k, .745, 11.7, .125, .60, ORA + ORA + RED[:1], 170, 1., True); bed(k, .90, 12.1, .13, .55, YEL + ORA[:1], 170, 1., True); bed(k, .91, 9.9, .165, .95, ORA + RED[1:2], 175)
    # farther off
    for u, d, ru, rd, c, z in ((.02, 25, .07, .8, RED, 1.4), (.12, 27, .07, .8, RED + CRE[:1], 1.4), (.21, 28, .05, .8, RED, 1.4), (.33, 31, .05, .8, ORA + YEL, 1.5), (.50, 25, .055, .9, RED + CRE, 1.4), (.60, 22, .05, .8, ORA + RED, 1.3), (.555, 18.6, .055, .55, RED, 1.2), (.63, 18.0, .060, .60, ORA + YEL[:1], 1.2), (.70, 28, .05, .9, YEL + CRE, 1.5), (.79, 31, .06, .9, RED, 1.5), (.90, 21, .05, .7, ORA, 1.3), (1.0, 24, .06, .8, CRE + RED[:1], 1.4)): bed(k, u, d, ru, rd, c, 62, z, True, .40)
    for i in range(26): u, d = (.27 + .012 * i % .16, 14.6 + (i * .37) % 1.7); x = X(u, d); plants.cards(k, np.array([[x + R.normal(0, .3), float(ground(x, d)) + .10 + .12 * R.random(), -d + R.normal(0, .2)] for _ in range(9)]), np.tile([0, 1., .3], (9, 1)), .42, 'long', R, '#5f7f45')
    # the sandy path, a stepped way up to the wood
    t = np.linspace(0, 1, 40); pu, pd = .22 + .50 * t, 20.5 - 3.6 * np.sin(t * 1.5) ** 2; k.net(np.array([[(X(u, d + s), float(ground(X(u, d + s), d + s)) + .015, -(d + s)) for u, d in zip(pu, pd)] for s in (.55, 0, -.55)]), 'mt#cdb893', lm=0, two=True)
    for i in range(6): u, d = .690 + .006 * i, 17.4 + 1.0 * i; x = X(u, d); y = float(ground(x, d)) + .05 * i; k.box(x - .95, y, -d - .8, x + .95, y + .10, -d, 'mt#a88a62', lm=0); k.cyl((x - 1., y + .05, -d + .03), (x + 1., y + .05, -d + .03), .07, 'mt#6a4c34', n=7)
    person(k, .660, 19.6, '2f3a52', '262a34', turn=25); person(k, .694, 18.6, '7a5a44', '3a4a70', '3a2618', turn=170)
    x, d = X(.44, 40), 40; y = float(ground(x, d))                                                                # the hut under its thatch
    with k.at(x, y - .35, -d, s=.86, ry=12): k.box(-2.0, 0, -1.4, 2.0, 1.5, 1.4, 'mt#6f5a44', lm=0); k.box(-.4, .5, 1.4, .4, 1.25, 1.44, 'mt#e4e0d4', lm=0); k.add([(-2.7, 1.3, 1.9), (2.7, 1.3, 1.9), (2.0, 3.3, 0), (-2.0, 3.3, 0), (-2.7, 1.3, -1.9), (2.7, 1.3, -1.9)], [(0, .7, .7)] * 4 + [(0, .7, -.7)] * 2, np.zeros((6, 2)), [[0, 1, 2], [0, 2, 3], [5, 4, 3], [5, 3, 2], [4, 0, 3], [1, 5, 2]], 'mt#7f5a36', lm=0)
    # the great trunks
    for i, (u, d, r, h, l, lf) in enumerate(((.075, 25, .24, 15, .4, ('#cfe06a', 60)), (.215, 15.2, .33, 13, -.5, ('#d2df62', 80)), (.318, 16.6, .25, 14, -.3, ('#c2d656', 70)), (.402, 19.5, .22, 15, .5, ('#cbdc66', 60)), (.150, 30, .20, 17, .2, ('#c6d860', 40)), (.50, 27, .17, 17, .6, ('#cfe06a', 50)), (.585, 18.5, .20, 14, -1.3, ('#c8da5e', 70)), (.785, 13.6, .33, 13, .3, ('#8faa4a', 60)), (.835, 12.9, .42, 13, -.4, ('#8faa4a', 70)), (.955, 17.5, .20, 14, .2, ('#6f8f45', 50)), (.988, 16.5, .15, 14, -.1, None), (.70, 33, .18, 18, -.4, ('#b9cf5c', 40)))): trunk(k, u, d, r, h, l, seed=40 + i, leaf=lf, limbs=4)
    wood(k); sprays(k); shade(k, SUN); k.quad((0, -5, 5), (1, -5, 5), (1, -4, 5), (0, -4, 5), 'soil', lm=8); return k.done()                         # (one face with a light map of its own: the reckoner asks for it)
MATS = dict(petal=dict(color='#ffffff', rough=.6, two=True, thin=.42), blade=dict(color='#ffffff', rough=.6, two=True, thin=.35), lawn=dict(map='g_turf', color='#8f9a5c', tile=[3.4, 3.4], rough=.95), soil=dict(color='#2c3a1c', rough=1., two=True), mt=dict(color='#ffffff', rough=.9), bark=dict(map='g_bark', color='#b49a78', tile=[1.6, 1.1], rough=.95), stem=dict(color='#5f5a48', rough=.95), **{k: v for k, v in plants.MATS.items() if k != 'bark'})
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
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'garden.webp'); W = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; spp = int(sys.argv[3]) if len(sys.argv) > 3 else 96; H = int(round(W / ASP)); t = time.time()
    bark_(); tex = '/tmp/garden_tex'; os.makedirs(tex, exist_ok=True); [cv2.imwrite(f'{tex}/{a}.webp', cv2.imread(b, -1), [cv2.IMWRITE_WEBP_QUALITY, 95]) for a, b in (('g_bark', '/tmp/g_bark.png'), ('g_turf', '/tmp/g_turf.png'), ('leaves', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'leaves.webp')), ('frond', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'frond.webp')), ('concrete', os.path.join(os.environ.get('TEX', '/home/claude/vb/make/tex'), 'concrete.webp')))]
    lv = cv2.imread(f'{tex}/leaves.webp', -1).astype(np.float32); lv[..., :3] = np.clip(lv[..., :3] * [1.25, 1.62, 1.6] + [4, 16, 14], 0, 252); cv2.imwrite(f'{tex}/leaves.webp', lv.astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 95])      # (young leaves: spring)
    m = scene(); print(len(m['T']), 'triangles', round(time.time() - t), 's', flush=True); sun = SUN; look_ = view.Look(m, MATS, (sun, np.array([1., .92, .68]) * 8.5, .01), sky('#b9cbd4', '#eef0dc', '#fdf8da', '#5a6a3a', sun, '#fff0c4') * 1.55, W=64, pics=tex); look_.auto = False
    o = look_.pic([0, HC, 0], [0, HC - .02, -10], f=W / WF, W=W, H=H, spp=spp, depth=5, ex=float(os.environ.get('EX', .62)), c=(W / 2, H * .515)); cv2.imwrite('/tmp/garden_raw.png', o); cv2.imwrite(out, printed(o, W, H), [cv2.IMWRITE_WEBP_QUALITY, 82] if out.endswith('webp') else [1, 92]); print(out, os.path.getsize(out) // 1000, 'kB', round(time.time() - t), 's')
