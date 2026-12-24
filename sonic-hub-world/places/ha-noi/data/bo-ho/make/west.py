"""python3 west.py out [name…] : the west side of the lake, along Phố Lê Thái Tổ, where a house or a garden is known by itself: number 2 (a bare lot behind tin from 2010, the house of information since July 2015), the insurance
company's palace, the newspaper's villa in its garden with the white bank beside it, the memorial of King Lê with the café and the white villa next to it, the other newspaper's house. Outlines from the map; where a pillar, a
gate or a fence stands was reckoned from two or three pictures of the street each (to some decimetres), storeys and bays counted off them, what no picture shows made up: EVIDENCE.md"""
from furniture import *; import cv2
import flower_street, big, temple, fronts                                                               # (what they wear: M)
M.update(**{n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', two=True, rough=.5, emi=(1.0, .95, .85), flood=True) for n in ('l_west', 'l_row', 'l_tt')}, w_cream=dict(map='limewash', color='#f6e3ac', tile=[3., 3.], rough=.9), w_fence=dict(map='limewash', color='#efcf8e', tile=[3., 3.], rough=.9), w_sand=dict(map='limewash', color='#f2d088', tile=[3., 3.], rough=.9), w_villa=dict(map='oldpaint', color='#e2d2a4', tile=[3., 3.], rough=.9), w_quoin=dict(map='oldpaint', color='#cdbf98', tile=[2.4, 2.4], rough=.9), w_white=dict(map='limewash', color='#fbfaf4', tile=[3.4, 3.4], rough=.9), w_glass=dict(map='m_pane', color='#b4c8d4', tile=[4.8, 4.8], rough=.1, emi=(5., 3.6, 1.9), flood=True),
         w_tin=dict(map='tin', color='#b9c2bc', tile=[1., 1.], rough=.6, two=True), w_slate=dict(map='g_flag', color='#8b9198', tile=[2.4, 2.4], rough=.5), w_pave=dict(map='g_flag', color='#a9a49a', tile=[2.4, 2.4], rough=.9), w_pavers=dict(map='g_flag', color='#c8968a', tile=[1.2, 1.2], rough=.95), w_earth=dict(map='g_bed', color='#a89a84', tile=[2.6, 2.6], rough=1.), w_sod=dict(map='g_lawn', color='#d8e0c4', tile=[3.4, 3.4], rough=1.),
         w_blue=dict(color='#1c5aa6', rough=.5, emi=(.10, .22, .45), flood=True), w_blueframe=dict(color='#2a5f9a', rough=.5), w_base=dict(color='#16694a', rough=.8), w_inside=dict(map='s_terrace', color='#ffffff', tile=[1, 1], rough=.5, emi=(1.0, .74, .42), flood=True))
def facing(p, q, o):
    """p, q in the order that turns the front between them towards o"""
    p, q, o = np.array(p, float), np.array(q, float), np.array(o, float); d = q - p; return (p, q) if (np.array([-d[1], d[0]]) @ (o - p)) > 0 else (q, p)
length = lambda p, q: float(np.hypot(*(np.asarray(q, float) - np.asarray(p, float))))
def lay(g, poly, mat, y=.15): g.extrude([tuple(p) for p in poly], G + y - .05, G + y, mat)
def grown(g, x, z, h, r, n=3):
    """a clipped shrub"""
    [g.ball(x, G + .13 + h * (.35 + .3 * i), z, r * (1 - .22 * i), 'm_leaf', 9, 6, .8) for i in range(n)]
def paling(g, p, q, step, posts, wall_, rail_, y1, w=.30, top=2.6, pierce=False):
    """a fence from p to q: square posts, a low wall, iron bars on it"""
    L = length(p, q); n = max(1, round(L / step))
    with on(g, p, q):
        g.box(0, 0, -w / 2, L, wall_[1], w / 2, wall_[0]); g.box(0, wall_[1] - .1, -w / 2 - .04, L, wall_[1], w / 2 + .04, wall_[0]); g.quad((0, wall_[1], 0), (L, wall_[1], 0), (L, y1, 0), (0, y1, 0), rail_)
        if pierce: [g.quad((x, .28, w / 2 + .01), (x + .7, .28, w / 2 + .01), (x + .7, .55, w / 2 + .01), (x, .55, w / 2 + .01), 'm_pierce', uv=[[0, 0], [3, 0], [3, 1], [0, 1]]) for x in np.arange(.5, L - .8, 1.4)]
        for i in range(n + 1): x = L * i / n; a = posts[1] / 2; g.box(x - a, 0, -a, x + a, top, a, posts[0]); g.box(x - a - .06, top - .22, -a - .06, x + a + .06, top - .08, a + .06, posts[0]); g.box(x - a * .7, top, -a * .7, x + a * .7, top + .16, a * .7, posts[0]); g.box(x - a - .05, 0, -a - .05, x + a + .05, .35, a + .05, posts[0])
        stop(g, [(0, 0), (L, 0)], .5, y1=2.4)
def _spans(name):
    """how much of its row each of a sheet's twelve lines of letters takes: (from, to), and how much of its height"""
    im = cv2.imread(os.path.join(TEX, name + '.webp'), cv2.IMREAD_UNCHANGED)[:, :, 3] > 90; H = im.shape[0] / 12; o = []
    for i in range(12): q = im[int(i * H):int((i + 1) * H)]; c = np.flatnonzero(q.any(0)); w = np.flatnonzero(q.any(1)); o.append((c[0] / im.shape[1], (c[-1] + 1) / im.shape[1], w[0] / H, (w[-1] + 1) / H, (c[-1] - c[0]) / (w[-1] - w[0])))
    return o
TEX = '/home/claude/vb/make/tex'; SPAN = {n: _spans(n) for n in ('l_west', 'l_row', 'l_tt')}
def letters(g, x0, x1, y0, h, i, z, sheet='l_west'):
    """line i of a sheet in the box x0..x1, h high over y0: as large as fits, in the middle"""
    a, b, t, f, k = SPAN[sheet][i]; w = min(x1 - x0, h * k); e = w / k; c = (x0 + x1) / 2; m = y0 + h / 2; g.quad((c - w / 2, m - e / 2, z), (c + w / 2, m - e / 2, z), (c + w / 2, m + e / 2, z), (c - w / 2, m + e / 2, z), sheet, uv=[[a, 1 - (i + f) / 12], [b, 1 - (i + f) / 12], [b, 1 - (i + t) / 12], [a, 1 - (i + t) / 12]])
# ── number 2 ──
N2 = ((3264.41, -1341.79), (3281.74, -1349.97))
def number_two():
    """the lot at the head of the street: closed off with tin in the spring of 2010, five years bare; the house of information, three storeys and a stair head, opened on 20 July 2015"""
    g = Kit(lm=0); L = length(*N2); D = 8.2; W_ = 'w_white'; C_ = 'w_cream'
    with times(g, None, '2015-07-19', 'lot'):
        P = [(3262.4, -1340.4), (3264.2, -1336.9), (3267.2, -1335.4), (3275.2, -1339.2), (3283.2, -1343.8), (3285.0, -1347.4), (3286.6, -1355.8), (3283.4, -1361.8)]; lay(g, P, 'w_earth', .16)
        for a, b in zip(P, P[1:]):
            l = length(a, b)
            with on(g, a, b):
                g.quad((0, 0, 0), (l, 0, 0), (l, 3.0, 0), (0, 3.0, 0), 'w_tin'); g.quad((l, 0, -.02), (0, 0, -.02), (0, 3.0, -.02), (l, 3.0, -.02), 'w_tin'); [g.box(x - .04, 0, -.12, x + .04, 3.1, -.04, 'm_iron') for x in np.arange(.1, l, 2.4)]; g.box(0, 2.9, -.1, l, 2.96, -.03, 'm_iron'); stop(g, [(0, 0), (l, 0)], .3)
        with on(g, P[3], P[4]): g.box(2.6, 1.2, .02, 5.6, 2.8, .06, 'm_white'); g.picture((2.7, 1.3, .07), (5.5, 1.3, .07), (5.5, 2.7, .07), (2.7, 2.7, .07), 't_panel')
        r = np.random.default_rng(5); [grown(g, r.uniform(3268, 3281), r.uniform(-1352, -1344), .5, r.uniform(.4, .9), 2) for _ in range(9)]
    with times(g, '2015-07-20', None, 'house'), on(g, *N2):
        X = np.linspace(0, L, 6); g.box(-.2, 0, -D, L + .3, .32, .6, 'm_stone'); g.box(.6, 0, .6, L + .9, .42, 1.9, 'm_stone'); g.box(.75, .42, .7, L + .75, .75, 1.75, 'm_leaf', r=.15); g.box(X[2] + .3, 0, .55, X[3] - .3, .2, 2.4, 'm_stone'); g.box(X[2] + .3, 0, .55, X[3] - .3, .42, 1.95, 'm_stone')
        def post(x, z): g.box(x - .36, .32, z - .36, x + .36, 1.2, z + .36, 'm_granite'); g.box(x - .29, 1.2, z - .29, x + .29, 3.75, z + .29, W_); g.box(x - .36, 3.45, z - .36, x + .36, 3.6, z + .36, W_)
        [post(x, -.05) for x in X]; [post(L, -z) for z in (4.1, 8.1)]; [(g.box(x - .03, 2.9, .3, x + .03, 3.0, .62, 'm_iron'), g.ball(x, 2.74, .56, .12, 'm_globe', 8, 6)) for x in X]
        g.box(-.32, 3.75, -D, L + .32, 4.25, .32, W_); g.box(-.4, 4.15, -D, L + .4, 4.27, .42, W_); g.box(0, .3, -D, L, 3.75, -D + .2, C_)                # the beam over the arcade
        for x0, x1 in zip(X[1:-1], X[2:]): g.quad((x0, .35, -2.7), (x1, .35, -2.7), (x1, 3.75, -2.7), (x0, 3.75, -2.7), 'w_glass'); g.box(x0 - .05, .35, -2.74, x0 + .05, 3.75, -2.62, W_); g.box(x0, 2.9, -2.74, x1, 2.98, -2.62, W_)
        g.box(X[1] - .06, .35, -D, X[1] + .06, 3.75, -2.6, C_); g.quad((L - 2.6, .35, -D), (L - 2.6, .35, -2.7), (L - 2.6, 3.75, -2.7), (L - 2.6, 3.75, -D), 'w_glass'); [g.box(x, .35, -2.0, x + 1.0, 1.9, -1.9, 't_photos') for x in (5.0, 6.4, 12.6, 14.0, 16.2)]
        with g.at(0, 4.25, 0):
            wall(g, L, 5.6, [hole((X[i] + X[i + 1]) / 2, .5, 1.45, 4.35, 'round', 9) for i in range(5)], .4, C_, fill='m_sash', deep=.28, back=False); [g.box(max(x - .3, 0), 0, 0, min(x + .3, L), 5.6, .16, W_, skip='zyY') for x in X]; g.box(-.45, 5.5, -.3, L + .45, 5.9, .5, W_); g.box(-.2, 5.15, 0, L + .2, 5.3, .22, W_)
            for i in (1, 2, 3): a, b = X[i] + .35, X[i + 1] - .35; g.box(a, 0, 0, b, .18, .85, W_); g.quad((a, .18, .8), (b, .18, .8), (b, 1.1, .8), (a, 1.1, .8), 'm_bars'); [g.quad((x, .18, 0), (x, .18, .8), (x, 1.1, .8), (x, 1.1, 0), 'm_bars') for x in (a, b)]
            with g.at(L, 0, 0, ry=90): wall(g, D, 5.6, [hole(x, .7, 1.5, 3.9, 'flat') for x in (D * .27, D * .75)], .4, C_, fill='m_sash', deep=.28, back=False); [g.box(max(x - .3, 0), 0, 0, min(x + .3, D), 5.6, .16, W_, skip='zyY') for x in (0, D / 2, D)]; g.box(-.45, 5.5, -.3, D + .1, 5.9, .5, W_)
            g.quad((0, 0, -D), (0, 0, 0), (0, 5.6, 0), (0, 5.6, -D), C_); g.quad((L, 0, -D), (0, 0, -D), (0, 5.6, -D), (L, 5.6, -D), C_); g.box(0, 5.5, -D, L, 5.62, 0, 'm_flat')
            for x in X: g.box(x - .28, 5.9, -.28, x + .28, 7.25, .28, W_); g.box(x - .34, 7.1, -.34, x + .34, 7.25, .34, W_)
            g.quad((0, 5.9, 0), (L, 5.9, 0), (L, 7.0, 0), (0, 7.0, 0), 'm_bars'); g.quad((L, 5.9, 0), (L, 5.9, -D), (L, 7.0, -D), (L, 7.0, 0), 'm_bars'); [g.box(x - .06, 5.7, z - .06, x + .06, 8.5, z + .06, 'm_iron') for x in (6, 10, 14, 18.6) for z in (-.6, -3.6)]; [g.box(5.2, 8.4 + .1 * (k % 2), z - .05, L + .3, 8.52 + .1 * (k % 2), z + .05, 'm_iron') for k, z in enumerate(np.linspace(-3.9, .2, 7))]
            g.box(1.0, 5.6, -D + .3, 5.0, 8.9, -D + 4.3, C_); g.box(.7, 8.9, -D, 5.3, 9.15, -D + 4.6, W_); g.box(5.0, 5.7, -D + 1.2, 5.06, 7.8, -D + 2.2, 'm_boardd')
        letters(g, L / 2 - 3.6, L / 2 + 3.6, 3.78, .42, 0, .34); stop(g, [(.6, 1.9), (L + .9, 1.9), (L + .5, -D)], .4); stop(g, [(.6, 1.9), (-.2, -D)], .4)
    return g
ROW = ((3274.7, -1309.85), (3256.9, -1329.45))                                                       # (the line of their fronts, 2.6 m from the kerb)
def across():
    """who stands across the mouth of Lương Văn Can, before whoever looks from the lake: number 4 with a terrace behind an awning, an old house with blinds of split bamboo, a blue one of five storeys behind sheets of green glass,
    a pale pink one with white shutters"""
    g = Kit(lm=0)
    def back(w, y0, y1, m, d=4.6): g.box(0, y0, -d, w, y1, -.27, m, skip='z')
    def foot(w, col, i, y=3.05, h=.9, m='m_old'): g.quad((.1, .02, -1.0), (w - .1, .02, -1.0), (w - .1, 3.05, -1.0), (.1, 3.05, -1.0), 's_shopw', uv=[[0, 0], [w / 5, 0], [w / 5, 1], [0, 1]]); [g.box(x, 0, -1.1, x + .16, 3.1, .02, m) for x in (0, w - .16)]; g.box(0, 3.05, -1.1, w, y + h, .02, m); g.box(.08, y, .02, w - .08, y + h, .3, 'p' + col); i is None or letters(g, .3, w - .3, y + .12, h - .24, i, .32)
    with on(g, *ROW):
        for x0, x1, col, i in ((0, 3.2, '#e9eef4', None), (3.2, 10.5, '#e8931c', 7)):
            with g.at(x0, 0, 0): foot(x1 - x0, col, i)
        with g.at(0, 0, 0):                                                                          # the old one
            w = 10.5; g.box(0, 3.95, -4.6, w, 4.4, .1, 'm_old'); g.quad((0, 4.4, -1.1), (w, 4.4, -1.1), (w, 6.6, -1.1), (0, 6.6, -1.1), 'm_old'); [g.quad((x, 4.5, .05), (x + 2.2, 4.5, .05), (x + 2.2, 6.5, .05), (x, 6.5, .05), 'w_blind') for x in (3.3, 5.6, 7.9)]; g.quad((.1, 4.4, .08), (3.1, 4.4, .08), (3.1, 5.3, .08), (.1, 5.3, .08), 'm_railw'); g.box(.6, 4.45, -1.0, 1.6, 6.2, -.95, 'w_blueframe')
            g.quad((-.2, 6.55, .9), (w + .2, 6.55, .9), (w + .2, 7.0, -.3), (-.2, 7.0, -.3), 'w_tin'); [g.box(x - .05, 4.4, .0, x + .05, 6.7, .1, 'm_iron') for x in (0.1, 3.2, 5.5, 7.8, 10.4)]
            with g.at(0, 6.7, -.3): wall(g, w, 3.4, [hole(x, .9, 1.1, 1.5, 'flat') for x in (1.9, 5.0, 8.4)], .25, 'm_old', fill='m_sash', deep=.12, back=False); [g.box(x - .8, .7, 0, x + .8, .8, .5, 'm_old') for x in (1.9, 5.0, 8.4)]; [g.ball(x, 1.0, .3, .22, 'm_leaf', 6, 4) for x in (1.4, 2.3, 7.9)]; g.box(3.1, 1.2, .05, 3.9, 1.8, .45, 'm_white'); g.quad((-.2, 3.4, .5), (w + .2, 3.4, .5), (w + .2, 3.75, -1.6), (-.2, 3.75, -1.6), 'w_tin'); g.box(-.1, 3.25, -.1, w + .1, 3.42, .1, 'm_old')
            back(w, 4.4, 10.1, 'm_old')
        with g.at(10.5, 0, 0):                                                                       # the blue one
            w = 8.9
            with times(g, None, '2013-06-30', 'boards'): foot(w, '#2a5a9a', 5, 3.2, .75)
            with times(g, '2013-07-01', None, 'boards'): foot(w, '#c8283c', 6, 3.35, .85); g.box(.05, 4.25, .02, w - .05, 4.85, .34, 'p#f0eee8')
            with g.at(0, 4.2, 0):
                for f in range(4):
                    with g.at(0, 2.6 * f, 0): wall(g, w, 2.6, [hole(1.2, .8, .8, 1.1), hole(3.7, .35, 2.3, 1.95), hole(6.9, .35, 2.8, 1.95)] if f < 3 else [hole(w / 2, .5, w - 1.2, 1.7)], .2, 'w_bluewall', fill='m_paneg', deep=.08, back=False)
                [g.box(0, y, .03, w, y + .05, .55, 'm_iron') for y in (.75, 1.35, 1.95)]; [g.box(x, .1, .5, x + .05, 2.6, .55, 'm_iron') for x in np.linspace(0, w - .05, 7)]; g.box(4.6, 3.3, .02, 5.4, 3.9, .5, 'm_white'); g.box(5.9, 5.3, .02, 7.1, 5.7, .5, 'm_grey'); [g.ball(6.1 + .4 * k, 5.85, .28, .22, 'm_leaf', 6, 4) for k in range(3)]; g.box(-.3, 10.4, -5, w + .3, 10.56, .9, 'm_shutgreen')
            back(w, 3.9, 14.55, 'w_bluewall')
        with g.at(19.4, 0, 0):                                                                       # the pink one
            w = 6.2; foot(w, '#1f3f8a', 5)
            with g.at(0, 3.95, 0): front(g, w, [fl(3.9, 'flat', 1.15, 2.4, .6, 1, 'm_shutw', trim=.05), fl(2.9, 'flat', 1.7, 2.1, .2, 1, 'm_sash'), fl(1.6, None)], 2, 'w_pink', t=.25, bands=.1); [(g.box(-.05, y, 0, w + .05, y + .16, .95, 'w_pink'), g.quad((0, y + .16, .9), (w, y + .16, .9), (w, y + 1.05, .9), (0, y + 1.05, .9), 'm_railw')) for y in (0, 3.9, 6.8)]
            back(w, 3.95, 12.35, 'w_pink')
        stop(g, [(0, .1), (25.6, .1)], .4)
    # number 4: shop windows between white piers, a terrace under an awning, a floor with balustrades
    K = [(3274.7, -1309.85), (3279.6, -1306.2), (3278.5, -1295.0)]
    for (p, q), n in zip(zip(K, K[1:]), (2, 3)):
        a, b = facing(p, q, (3290, -1310)); w = length(a, b)
        with on(g, a, b):
            g.quad((0, .1, -.7), (w, .1, -.7), (w, 3.5, -.7), (0, 3.5, -.7), 's_shopw', uv=[[0, 0], [w / 5, 0], [w / 5, 1], [0, 1]]); [g.box(x - .28, 0, -.4, x + .28, 3.6, .16, 'w_white') for x in np.linspace(.28, w - .28, n + 1)]; g.box(-.1, 3.5, -.8, w + .1, 4.4, .25, 'm_dark'); letters(g, .6, w - .6, 3.65, .55, 8, .27) if n == 3 else None
            g.box(-.1, 4.4, -4, w + .1, 4.6, .35, 'w_white'); g.quad((0, 4.6, .3), (w, 4.6, .3), (w, 5.5, .3), (0, 5.5, .3), 'm_bars'); g.quad((0, 4.6, -2.6), (w, 4.6, -2.6), (w, 7.0, -2.6), (0, 7.0, -2.6), 'w_inside', uv=[[0, 0], [w / 9, 0], [w / 9, 1], [0, 1]]); g.quad((-.2, 6.75, 1.5), (w + .2, 6.75, 1.5), (w + .2, 7.45, .0), (-.2, 7.45, .0), 'm_awning'); g.box(-.2, 6.5, 1.46, w + .2, 6.78, 1.5, 'm_awning')
            with g.at(0, 7.3, 0): front(g, w, [fl(3.4, 'flat', 1.9, 2.0, .55, 1, 'm_sash')], n, 'w_villa', t=.3, bands=.18); rail(g, [(.2, .55), (w - .2, .55)], h=.85, mat='w_white', every=1.8); g.box(0, -.1, 0, w, .08, .7, 'w_white'); g.box(-.1, 3.4, -.4, w + .1, 4.0, .2, 'w_villa')
            g.box(0, 7.3, -4, w, 10.7, -.32, 'w_villa', skip='z'); stop(g, [(0, .1), (w, .1)], .4)
    return g
# ── number 8 ──
def insurance():
    """the insurance company's house: a base two storeys high with great arches round a forecourt, a glazed vault over its door, five storeys set back behind; the wing at the corner of Báo Khánh hung with a painted front from the end of 2016"""
    g = Kit(lm=0); m = 'w_sand'; A, B = facing((3277.0, -1264.9), (3299.9, -1237.1), (3310, -1262)); L = length(A, B); H = 9.6
    lay(g, [(3277, -1264.9), (3299.9, -1237.1), (3309, -1237.4), (3319.4, -1223.6), (3326.0, -1229.4), (3312.6, -1244.6), (3301.6, -1256.6), (3291.4, -1267.4), (3285.2, -1263.6)], 'w_pave', .155)
    with on(g, A, B):
        g.box(0, 0, 0, L, .45, 2.0, 'm_granite'); g.box(0, 0, 2.0, L, .22, 2.5, 'm_granite'); c = L / 2
        def bay(x, w=4.4):
            wall(g, 7.6, H, [hole(3.8, .45, w, 7.0, 'round', 13)], .7, m, fill='w_glass', deep=.5, back=False); g.box(3.8 - w / 2 - .3, 4.0, .02, 3.8 + w / 2 + .3, 5.1, .4, 'w_blue'); letters(g, 3.8 - w / 2, 3.8 + w / 2, 4.12, .86, x, .42); [g.box(a, .45, 0, a + .9, H - 1.2, .22, m, skip='z') for a in (.15, 6.55)]; [g.box(a, y, .2, a + .9, y + .05, .27, 'w_quoin') for a in (.15, 6.55) for y in np.arange(1.3, H - 1.4, .8)]
            for t in np.linspace(.35, math.pi - .35, 7): g.box(3.8 + (w / 2 + .1) * math.cos(t) - .06, 5.2 + (w / 2 + .1) * math.sin(t) - .06, 0, 3.8 + (w / 2 + .75) * math.cos(t) + .06, 5.2 + (w / 2 + .75) * math.sin(t) + .06, .1, m)
        for x0, i in ((0, 1), (L - 7.6, 2)):
            with g.at(x0, 0, 0): bay(i)
        for x0 in (7.6, L - 11.2):                                                               # the narrow bays: a long banner over a cash machine
            with g.at(x0, 0, 0): wall(g, 3.6, H, [hole(1.8, .45, 2.0, 2.8, 'flat')], .5, m, fill='w_blueframe', deep=.3, back=False); g.box(.7, 4.2, .02, 2.9, 8.4, .1, 'p#1e4f9c'); g.box(.7, 3.4, .02, 2.9, 4.05, .16, 'w_blue')
        with g.at(11.2, 0, 1.3):
            w = L - 22.4; wall(g, w, H + .5, [hole(w / 2, .45, 5.2, 8.0, 'round', 15)], .8, m, fill='w_glass', deep=.6, back=False); g.box(-.05, 0, -1.3, 0, H, 0, m); g.box(w, 0, -1.3, w + .05, H, 0, m); g.box(-.3, H - .3, -1.4, w + .3, H + .6, .5, m)
            fan = [(w / 2 + 5.0 * math.cos(t), .2 + 3.1 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; g.extrude(fan, 4.5, 4.75, 'm_teal'); strip(g, np.array(fan), 4.1, 4.75, 'm_iron'); [g.tube([(w / 2 + x, 4.8, 2.4), (w / 2 + x * .8, 6.4, .1)], .03, 'm_iron', n=4) for x in (-3, 3)]
            g.box(w / 2 - 4.6, H - 1.5, .5, w / 2 + 4.6, H - .5, .58, 'p#b8202a'); [g.box(x - .2, 0, .0, x + .2, .9, .5, 'm_granite') for x in (w / 2 - 3.2, w / 2 + 3.2)]
        g.box(-.2, H - .4, -.2, 11.2, H + .25, .55, m); g.box(L - 11.2, H - .4, -.2, L + .2, H + .25, .55, m); g.box(0, H - .1, -4.2, L, H + .1, .3, 'm_flat'); [g.ball(x, H + .5, -.9, .55, 'm_leaf', 8, 5, .7) for x in (1.5, 3.6, 5.8, L - 1.8, L - 4.2, L - 6.2)]
        with g.at(0, H, -4.0):
            n = 5; k = (L - 7) / 2
            for x0 in (0, k + 7):
                with g.at(x0, 0, 0): front(g, k, [fl(3.2, 'flat', 1.35, 1.7, .9, 2, 'm_sash', gap=1.6)] * n, 3, m, t=.35, pil=.22, bands=.1); g.box(-.3, 3.2 * n - .1, -1, k + .3, 3.2 * n + .7, .9, m); g.box(0, 3.2 * n + .7, -1, k, 3.2 * n + 1.5, .1, m)
            with g.at(k, 0, 0): wall(g, 7, 19.4, [hole(3.5, .2, 4.4, 16.8, 'round', 13)], .5, m, fill='w_glass', deep=.2, back=False, outline=[(0, 0), (7, 0), (7, 17.4)] + [(3.5 + 3.5 * math.cos(t), 17.4 + 2.0 * math.sin(t)) for t in np.linspace(0, math.pi, 11)][1:-1] + [(0, 17.4)]); [g.box(3.5 - 2.2, y, -.2, 3.5 + 2.2, y + .08, -.1, 'm_steel') for y in np.arange(2.2, 15, 1.6)]; [g.box(x - .04, .2, -.2, x + .04, 15, -.1, 'm_steel') for x in (2.4, 4.6)]; g.box(-.35, 0, -.5, .35, 17.4, .35, m, skip='z'); g.box(6.65, 0, -.5, 7.35, 17.4, .35, m, skip='z')
        [(g.cyl((c + x, .2, 6.2), (c + x, 9.0, 6.2), .05, 'm_steel', n=6)) for x in (-1.6, 0, 1.6)]
        stop(g, [(0, 2.4), (L, 2.4)], .5)
    # the island before the door: a hedge, a board, a ball of stone
    I = [(3290.6, -1262.8), (3300.4, -1251.4), (3303.2, -1253.8), (3293.4, -1265.2)]; g.extrude(I, G + .12, G + .38, 'm_stone'); q = np.mean(I, 0); g.extrude([tuple(q + (np.array(p) - q) * .93) for p in I], G + .38, G + .6, 'm_leaf'); a, b = facing(I[0], I[1], (3310, -1262))
    with on(g, a, b): l = length(a, b); g.box(l / 2 - 3.2, .4, 1.0, l / 2 + 3.2, 2.1, 1.3, 'm_granite'); g.box(l / 2 - 3.0, .55, 1.3, l / 2 + 3.0, 1.95, 1.34, 'w_blue'); letters(g, l / 2 - 2.6, l / 2 + 2.6, .8, .9, 3, 1.36); g.ball(l / 2 + 5.4, 1.25, 1.4, .85, 'm_ochre', 16, 10); g.box(l / 2 + 4.9, .4, .9, l / 2 + 5.9, .7, 1.9, 'm_granite'); [g.ball(x, .9, 1.6, .62, 'm_leaf', 9, 6, .85) for x in (1.2, l - .8)]; stop(g, [(0, 0), (l, 0), (l, 3.6), (0, 3.6)], .5, closed=True, y1=2.)
    # the wing at the corner
    for wing in ('own', 'hung'):
        with times(g, *((None, '2016-10-31') if wing == 'own' else ('2016-11-01', None)), 'wing'):
            for p, q in (((3299.9, -1237.1), (3309.0, -1237.4)), ((3309.0, -1237.4), (3319.4, -1223.6)), ((3319.4, -1223.6), (3308.0, -1214.2))):
                a, b = facing(p, q, (3330, -1240) if p[0] < 3315 else (3330, -1205)); l = length(a, b); n = max(1, round(l / 5.6)); T = 17.2
                with on(g, a, b):
                    if wing == 'own': g.box(0, 0, 0, l, .5, .5, 'm_granite'); front(g, l, [fl(9.2, 'round', 3.2, 6.8, .6, 1, 'w_glass'), fl(4.0, 'flat', 1.3, 1.8, 1.0, 2, 'm_sash', gap=1.7), fl(4.0, 'flat', .8, 1.8, 1.0, 3, 'm_sash', gap=1.1)], n, m, t=.5, pil=.25); g.box(-.3, T - .1, -.5, l + .3, T + .6, .7, m)
                    else:
                        g.quad((-.5, 0, .9), (l + .5, 0, .9), (l + .5, T + 1, .9), (-.5, T + 1, .9), 'p#dfe5ea'); g.quad((-.5, 0, .91), (l + .5, 0, .91), (l + .5, 1.6, .91), (-.5, 1.6, .91), 'p#8fa6c4')
                        for i in range(n): x = l * (i + .5) / n; fit(g, hole(x, 2.0, 3.0, 4.2, 'flat'), 'p#4a5a72', .915); fit(g, hole(x, 6.6, 3.0, 2.2, 'round'), 'p#a9bccb', .915); [g.box(x + s * 2.2 - .5, 1.6, .9, x + s * 2.2 + .5, 9.0, .92, 'p#cfd6dc') for s in (-1, 1)]; [fit(g, hole(x + s, y, 1.0, 1.7, 'flat'), 'p#8fa9bd', .915) for s in (-1.5, 0, 1.5) for y in (10.4, 14.0)]
                        g.box(-.5, 9.2, .9, l + .5, 9.7, .96, 'p#f0f2f4'); stop(g, [(0, .9), (l, .9)], .3)
                    stop(g, [(0, 0), (l, 0)], .5)
    R = [(3277.0, -1264.9), (3299.9, -1237.1), (3309.0, -1237.4), (3319.4, -1223.6), (3308.0, -1214.2), (3283.2, -1218.3), (3258.8, -1230.0), (3254.5, -1256.9), (3268.0, -1265.0)]
    P = np.array(R); q = np.array([3284., -1240.]); inn = [tuple(q + (p - q) * .88) for p in P]; g.extrude(inn, G + .2, G + 9.4, m, top=False); g.extrude([tuple(q + (p - q) * .80 + (-3, 3)) for p in P[[0, 1, 5, 6, 7, 8]]], G + 9.0, G + 25.2, m, top=False); g.extrude([tuple(q + (p - q) * .80 + (-3, 3)) for p in P[[0, 1, 5, 6, 7, 8]]], G + 25.2, G + 25.4, 'm_flat'); g.extrude([tuple(q + (p - q) * .9) for p in P[[1, 2, 3, 4]]], G + 9.2, G + 17.6, m)
    return g
# ── the newspaper's garden, the white bank ──
ND = [(3344.1, -1192.0), (3367.9, -1161.3), (3357.8, -1152.3), (3344.4, -1168.1), (3334.1, -1169.5), (3322.1, -1175.3), (3332.9, -1197.1)]
FENCE = [(3323.8, -1180.6), (3334.6, -1202.6), (3337.4, -1205.6), (3340.7, -1205.4), (3393.2, -1141.8)]
def newspaper():
    """báo Nhân Dân's house from the lake's side: rusticated ground floor, tall columns before two storeys, a door in the corner cut off between its two wings; a lawn under old trees behind a cream fence. Next to it the white bank at
    number 14: one long storey under a balustrade, two under tiles in the middle, a porch on blue posts, a hut for the cash machines, another at the gate"""
    g = Kit(lm=0); m = 'w_villa'; lay(g, FENCE + [(3388.0, -1137.0), (3376.0, -1122.8), (3357.0, -1137.0), (3342.0, -1119.0), (3327.0, -1130.0), (3339.0, -1147.6), (3321.0, -1166.0)], 'w_sod', .17); lay(g, [(3370.2, -1159.4), (3384.0, -1143.0), (3372.0, -1128.0), (3351.0, -1149.0), (3360.0, -1153.0)], 'w_pave', .19)
    def side(p, q, n, loggias=True, windows=True):
        a, b = facing(p, q, (3390, -1190)); l = length(a, b); k = l / n
        with on(g, a, b):
            g.box(0, 0, 0, l, 1.5, .3, 'w_quoin'); wall(g, l, 5.6, [hole(k * (i + .5), 2.35, 1.45, 2.2, 'low', 7) for i in range(n)], .5, m, fill='m_shutb' if not windows else 'w_dark', deep=.35, back=False)
            for i in range(n): x = k * (i + .5); g.quad((x - .7, 1.75, .06), (x + .7, 1.75, .06), (x + .7, 2.25, .06), (x - .7, 2.25, .06), 'm_pierce', uv=[[0, 0], [3, 0], [3, 1], [0, 1]]); g.box(x - .95, 2.25, 0, x + .95, 2.36, .22, m); g.box(x - .22, 4.45, 0, x + .22, 5.0, .2, m)
            for i in range(n + 1): x = min(max(k * i, .55), l - .55); [g.box(x - .55, y, 0, x + .55, y + .42, .2, 'w_quoin') for y in np.arange(1.55, 5.1, .52)]
            g.box(-.25, 5.3, -1.6, l + .25, 5.62, .75, m); deep = 1.3
            wall(g, l, 11.3, [hole(k * (i + .5), y, 1.15, 1.75, 'flat') for i in range(n) for y in (6.1, 8.75)], .3, m, y0=5.6, fill='w_dark', deep=.2, back=False) if not loggias else None
            if loggias:
                with g.at(0, 0, -deep): wall(g, l, 11.3, [hole(k * (i + .5), y, 1.15, 1.75, 'flat') for i in range(n) for y in (6.1, 8.75)], .3, m, y0=5.6, fill='w_dark', deep=.2, back=False)
                for i in range(n):
                    x = k * i
                    if i % 3 == 2: wall_x = x; g.box(x + .15, 5.6, -deep, x + k - .15, 11.3, .12, m, skip='zyY'); [(g.quad((x + k / 2 - .58, y, .13), (x + k / 2 + .58, y, .13), (x + k / 2 + .58, y + 1.75, .13), (x + k / 2 - .58, y + 1.75, .13), 'w_dark'), g.box(x + k / 2 - .75, y - .14, .12, x + k / 2 + .75, y, .3, m)) for y in (6.1, 8.75)]
                    else: g.box(x + .1, 8.25, -deep, x + k - .1, 8.5, -.35, m); g.quad((x + .2, 5.65, .35), (x + k - .2, 5.65, .35), (x + k - .2, 6.25, .35), (x + .2, 6.25, .35), 'm_bars'); [g.ball(x + .5 + .55 * j, 5.85, .15, .2, 'm_leaf', 6, 4) for j in range(int((k - .6) / .55))]
                    if i % 3 != 0 or i == 0: column(g, max(x, .5), -.05, 5.62, 11.3, .32, m, 10)
                column(g, l - .5, -.05, 5.62, 11.3, .32, m, 10)
            g.box(-.3, 11.3, -1.6, l + .3, 12.1, .35, m); g.box(-.7, 12.1, -1.6, l + .7, 12.35, .95, m); g.box(-.9, 12.35, -1.6, l + .9, 12.55, 1.15, m); g.box(0, 12.55, -1.2, l, 13.1, -.6, m); [g.box(x, 11.85, .35, x + .16, 12.1, .8, m) for x in np.arange(.1, l, .62)]
            stop(g, [(0, .3), (l, .3)], .5)
    side(ND[0], ND[1], 11); side(ND[5], ND[6], 6)
    a, b = facing(ND[6], ND[0], (3345, -1210)); l = length(a, b); c = l / 2
    with on(g, a, b):                                                                               # the corner with the door
        g.box(0, 0, 0, l, 1.5, .3, 'w_quoin'); wall(g, l, 11.3, [hole(c, 1.5, 1.7, 3.3, 'flat'), hole(c, 7.1, 3.4, 2.6, 'round', 13), *[hole(c + s * 4.0, y, 1.2, h_, k_) for s in (-1, 1) for y, h_, k_ in ((2.35, 2.2, 'low'), (6.1, 1.75, 'flat'), (8.75, 1.75, 'flat'))]], .5, m, fill=['w_dark', 'w_glass'] + ['w_dark'] * 6, deep=.35, back=False)
        letters(g, c - 1.9, c + 1.9, 5.85, .85, 4, .12); g.box(c - 1.3, 4.85, 0, c + 1.3, 5.2, .3, m); g.box(-.3, 11.3, -1.6, l + .3, 12.1, .35, m); g.box(-.7, 12.1, -1.6, l + .7, 12.35, .95, m); g.box(-.9, 12.35, -1.6, l + .9, 12.55, 1.15, m); [g.box(x - .5, y, 0, x + .5, y + .42, .2, 'w_quoin') for x in (.55, l - .55) for y in np.arange(1.55, 11, .52)]
        g.box(c - 1.6, 0, .3, c + 1.6, 1.5, 2.2, m); [[g.box(c + s * (1.6 + .33 * i) - (.33 if s < 0 else 0), 0, .4, c + s * (1.6 + .33 * i) + (.33 if s > 0 else 0), 1.5 - .165 * (i + 1), 2.2, 'm_stone') for i in range(8)] for s in (-1, 1)]; g.quad((c - 1.6, 1.5, 2.2), (c + 1.6, 1.5, 2.2), (c + 1.6, 2.4, 2.2), (c - 1.6, 2.4, 2.2), 'm_pierce', uv=[[0, 0], [4, 0], [4, 1], [0, 1]]); g.box(c - 1.65, 2.4, 2.1, c + 1.65, 2.52, 2.3, m); stop(g, [(0, 2.3), (l, 2.3)], .5)
    g.extrude(ND, G + 12.4, G + 12.6, 'm_flat'); q = np.mean(ND, 0); g.extrude([tuple(q + (np.array(p) - q) * .84) for p in ND], G + .2, G + 12.4, m, top=False)
    for a, b in zip(FENCE, FENCE[1:]): p, q = facing(a, b, (3390, -1190) if a[0] > 3336 else (3310, -1205)); paling(g, p, q, 3.4, ('w_fence', .46), ('w_fence', 1.12), 'm_bars', 2.55, top=2.95)
    r = np.random.default_rng(8); [grown(g, 3340.7 + .64 * s - .77 * d, -1205.4 + .77 * s + .64 * d, .8, .45, 2) for s, d in zip(r.uniform(4, 60, 14), r.uniform(4, 8, 14))]
    a, b = facing((3354.9, -1136.3), (3339.2, -1147.3), (3375, -1150)); l = length(a, b)                     # the wing at the back of the garden, under the banyan
    with on(g, a, b): front(g, l, [fl(4.4, 'low', 1.4, 2.4, 1.0, 1, 'w_dark'), fl(3.9, 'flat', 1.2, 2.0, .9, 1, 'm_shutg')], 5, m, t=.4, pil=.12); g.box(0, .2, -11, l, 8.3, -.42, m, skip='z'); g.box(-.4, 8.2, -11.4, l + .4, 8.5, .6, m); stop(g, [(0, .1), (l, .1)], .5)
    with on(g, a, b), g.at(l / 2, 0, -5.4): hip(g, l + 1.4, 12.6, 8.5, 11.4, rw=8, up=.04, curl=0, mat='m_ngoi', nu=6, nv=3)
    # the bank
    lay(g, [(3393.4, -1140.6), (3390.2, -1134.5), (3399.2, -1123.5), (3400.9, -1124.8), (3414.8, -1108.0), (3421.6, -1110.6), (3414.6, -1120.0), (3399.8, -1137.4)], 'w_pavers', .16); wm = 'w_white'
    A, B = facing((3414.7, -1108.0), (3400.9, -1124.8), (3425, -1125)); L = length(A, B)
    with on(g, A, B):
        flip = A[1] < B[1]                                                                          # (x runs from the south end or from the north one)
        X = lambda a, b: (L - b, L - a) if flip else (a, b)
        def low(x0, x1, hut=False): w = x1 - x0; n = max(1, round(w / 2.6)); H = 5.0; fr = g.at(x0, 0, 0); fr.__enter__(); g.box(0, 0, 0, w, 1.2, .22, wm); front(g, w, [fl(H, 'flat', 1.75, 1.95, 1.75, 1, 'w_glass')], n, wm, t=.4, pil=.12, bands=.14); [(g.box(w * (i + .5) / n + s * 1.02 - .13, 1.75, .02, w * (i + .5) / n + s * 1.02 + .13, 3.7, .3, 'w_blueframe')) for i in range(n) for s in (-1, 1)]; g.box(-.1, H - .1, -.3, w + .1, H + .12, .35, wm); rail(g, [(0, -.1), (w, -.1)], h=.85, mat=wm, every=2.6, y=H + .1); g.box(0, .2, -7, w, H, -.42, wm, skip='z'); fr.__exit__(None, None, None)
        x0, x1 = X(7.3, 18.3)
        with g.at(x0, 0, 0):
            w = x1 - x0; g.box(0, 0, 0, w, 1.2, .22, wm); front(g, w, [fl(4.9, 'flat', 1.75, 1.95, 1.75, 1, 'w_glass'), fl(2.9, 'low', 1.5, 1.65, .35, 1, 'w_glass')], 4, wm, t=.4, pil=.12); [g.box(w * (i + .5) / 4 + s * 1.0 - .13, 1.75, .02, w * (i + .5) / 4 + s * 1.0 + .13, 3.7, .3, 'w_blueframe') for i in (0, 3) for s in (-1, 1)]; g.box(0, .2, -7.5, w, 7.8, -.42, wm, skip='z'); c = w / 2
            with g.at(c, 0, -3.8): hip(g, w + 1.8, 9.4, 7.7, 10.0, rw=5.0, up=.05, curl=0, mat='m_ngoi', nu=6, nv=3)
            g.quad((c - .9, 1.0, .06), (c + .9, 1.0, .06), (c + .9, 3.5, .06), (c - .9, 3.5, .06), 'w_dark'); g.box(c - 1.3, 3.55, .05, c + 1.3, 4.1, .16, 'w_blue'); letters(g, c - 1.1, c + 1.1, 3.6, .44, 2, .18); [g.box(c - 1.0, 0, .3, c + 1.0, 1.0 - .166 * i, .6 + .32 * (i + 1), 'm_boardd') for i in range(6)]
            for s in (-1, 1): g.box(c + s * 1.6 - .24, 0, 2.6, c + s * 1.6 + .24, 1.3, 3.08, wm); g.box(c + s * 1.6 - .1, 1.3, 2.74, c + s * 1.6 + .1, 4.2, 2.94, 'w_blueframe'); g.box(c + s * 1.6 - .1, 1.0, .3, c + s * 1.6 + .1, 4.2, .5, 'w_blueframe')
            g.box(c - 2.4, 4.15, .1, c + 2.4, 4.4, 3.5, 'm_dark')
            with g.at(c, 0, 1.75): hip(g, 5.4, 4.4, 4.4, 5.6, rw=1.6, up=.05, curl=0, mat='m_ngoi', nu=5, nv=2)
        low(*X(18.3, L)); x0, x1 = X(0, 7.0)
        with g.at((x0 + x1) / 2, 0, -.6):                                                           # the cash machines' hut
            g.box(-3.3, .1, -2.2, 3.3, 3.3, -1.4, wm); [g.box(x - .3, .1, .9, x + .3, 3.3, 1.5, wm) for x in (-3.0, 0, 3.0)]; [g.box(x - .3, .1, -1.4, x + .3, 3.3, .9, wm) for x in (-3.0, 3.0)]; g.box(-3.35, 2.75, -2.2, 3.35, 3.45, 1.6, 'w_blue'); [(g.box(x - .45, .2, -1.4, x + .45, 2.0, -1.0, 'w_blueframe'), g.box(x - .3, 1.2, -1.0, x + .3, 1.6, -.98, 'w_blue')) for x in (-2.1, -1.0, 1.0, 2.1)]; hip(g, 7.8, 5.2, 3.45, 5.0, rw=2.6, up=.05, curl=0, mat='m_ngoi', nu=6, nv=2)
        stop(g, [(0, .3), (L, .3)], .5); c = sum(X(7.3, 18.3)) / 2; [stop(g, [(c + s * 1.6 - .1, 2.84), (c + s * 1.6 + .1, 2.84)], .5) for s in (-1, 1)]
    A, B = facing((3399.2, -1123.5), (3390.2, -1134.5), (3425, -1125)); L = length(A, B)
    with on(g, A, B): low(0, L); stop(g, [(0, .3), (L, .3)], .5)
    with g.at(3393.4, G + .13, -1136.8, ry=math.degrees(math.atan2(.77, -.64))): g.box(-1.0, 0, -1.0, 1.0, 2.7, 1.0, wm); g.quad((-.6, 1.0, 1.02), (.6, 1.0, 1.02), (.6, 2.2, 1.02), (-.6, 2.2, 1.02), 'w_glass'); hip(g, 2.9, 2.9, 2.7, 3.7, rw=.05, up=.04, curl=0, mat='m_ngoi', nu=4, nv=2); stop(g, [(-1, -1), (1, -1), (1, 1), (-1, 1)], .4, closed=True)
    with g.at(3394.6, G + .13, -1141.4, ry=math.degrees(math.atan2(.77, -.64))): g.tube([(-1.3, 0, 0), (-1.3, 4.6, 0), (1.0, 4.6, 0)], .06, 'w_blueframe', n=6); g.box(-1.0, 2.4, -.06, .8, 4.4, .06, 'w_blue'); letters(g, -.9, .7, 2.9, .6, 2, .08); g.box(-1.0, 0, -.5, -.2, 2.6, .5, 'w_fence')
    return g
M.update(w_pink=dict(map='limewash', color='#ecd8c8', tile=[3., 3.], rough=.9), w_blind=dict(map='bamboow', color='#8a6a4c', tile=[1.2, 1.2], rough=.9, two=True), w_dark=dict(map='m_sash', color='#5a5a56', tile=[1, 1], rough=.4, emi=(.42, .33, .2), flood=True), w_bluewall=dict(map='oldpaint', color='#9db4bf', tile=[2.6, 2.6], rough=.9))
# ── the memorial of King Lê, the café beside it, the white villa ──
U = np.array([.623, .782]); V_ = np.array([.782, -.623])                                            # (southward along the fence; out to the street)
def festival(g, x, z, a, h=6.4, s=1.5):
    """a festival flag on its pole: squares one in the other, a fringe of tongues"""
    with g.at(x, G + .1, z, ry=a):
        g.tube([(0, 0, 0), (0, h, 0)], .03, 'm_wood', n=5); C = ('#5a2a86', '#1f56a8', '#2a8a4a', '#f0c42a', '#c8181e')
        for i, c in enumerate(C): k = s * (1 - .17 * i) / 2; o = .012 + .004 * i; y = h - s / 2 - .1; x_ = s / 2 + .06; w = lambda u: .10 * math.sin(u * 3.); P = [(x_ - k, y - k), (x_ + k, y - k), (x_ + k, y + k), (x_ - k, y + k)]; [g.quad(*[(p, q, w(p) + e * o) for p, q in (P if e > 0 else P[::-1])], 'p' + c) for e in (1, -1)]
        for i in range(7): t = (i + .5) / 7 * s; g.quad((.06 + t - .1, h - .1 - s, .1 * math.sin(3 * t)), (.06 + t, h - .1 - s - .22, .1 * math.sin(3 * t)), (.06 + t + .1, h - .1 - s, .1 * math.sin(3 * t)), (.06 + t, h - .1 - s + .02, .1 * math.sin(3 * t)), 'p#c8181e', two=True); g.quad((.06 + s, h - .1 - t - .1, .1 * math.sin(3 * s)), (.06 + s, h - .1 - t + .1, .1 * math.sin(3 * s)), (.06 + s + .22, h - .1 - t, .14), (.06 + s, h - .1 - t, .1), 'p#c8181e', two=True)
def seat_out(g, x, z, a, r, who=0):
    """a round table of green iron with four chairs, who sits there"""
    with g.at(x, G + .16, z, ry=a):
        g.disc(.42, .74, 'w_base', 12); g.lathe([(.42, .70), (.42, .74)], 'w_base', 12); g.tube([(0, 0, 0), (0, .72, 0)], .03, 'm_dark', n=5); [g.tube([(0, .12, 0), (.26 * math.cos(t), .01, .26 * math.sin(t))], .018, 'm_dark', n=4) for t in (0, 2.1, 4.2)]
        for i in range(4):
            t = i * 90 + 45
            with g.at(.74 * math.sin(math.radians(t)), 0, .74 * math.cos(math.radians(t)), ry=t):
                g.box(-.22, .43, -.22, .22, .49, .22, 'w_base', r=.03); [g.tube([(q * .2, 0, w * .2), (q * .2, .44 if w < 0 else .92, w * .2 + (.05 if w > 0 else 0))], .014, 'm_dark', n=4) for q in (-1, 1) for w in (-1, 1)]; g.quad((-.2, .55, .235), (.2, .55, .235), (.2, .9, .25), (-.2, .9, .25), 'm_bars'); g.quad((.2, .55, .23), (-.2, .55, .23), (-.2, .9, .245), (.2, .9, .245), 'm_bars')
                if i < who: folk(g, 0, .04, 180, r, sit=True, arm=(.32, .98, .02) if r.random() < .5 else None)
def king_le(g):
    """the king in bronze on a pillar: a robe, a flat crown, the sword held down towards the lake"""
    g.lathe([(.34, 0), (.30, .25), (.24, .7), (.27, 1.05), (.20, 1.28), (.07, 1.36)], 'm_bronze', 12); g.ball(0, 1.50, 0, .13, 'm_bronze', 10, 7, 1.15); g.box(-.15, 1.62, -.20, .15, 1.66, .22, 'm_bronze'); g.lathe([(.12, 1.58), (.11, 1.68)], 'm_bronze', 8); g.tube([(.24, 1.2, 0), (.42, 1.02, .16), (.44, .95, .42)], [.075, .06, .04], 'm_bronze', n=6); g.tube([(.44, .95, .42), (.47, .45, .78)], .018, 'm_bronze', n=4); g.tube([(-.24, 1.2, 0), (-.34, .95, .10), (-.18, .85, .24)], [.075, .06, .04], 'm_bronze', n=6)
def memorial():
    g = Kit(lm=0); F0 = np.array([3422.35, -1101.5]); at = lambda u, v: tuple(F0 + U * u + V_ * v)     # u: southward from the gate's south pillar, v: out to the street
    out = math.degrees(math.atan2(V_[0], V_[1])); lay(g, [at(11.4, -.2), at(11.4, -21), at(-9.5, -21), at(-9.5, -.2)], 'w_pave', .17); [lay(g, [at(a, -.4), at(b, -.4), at(b, -5.6), at(a, -5.6)], 'w_sod', .24) for a, b in ((.6, 11.0),)]; r = np.random.default_rng(12)
    # the fence, the gate with its two pillars, a wicket beside it
    paling(g, at(.35, 0), at(11.2, 0), 2.75, ('m_white', .42), ('m_white', .72), 'm_bars', 1.72, top=2.0, pierce=True) if (np.array([-(U[1]), U[0]]) @ V_) > 0 else paling(g, at(11.2, 0), at(.35, 0), 2.75, ('m_white', .42), ('m_white', .72), 'm_bars', 1.72, top=2.0, pierce=True)
    for u, h in ((0, 4.1), (-4.2, 4.1), (-6.8, 3.3), (-9.2, 3.3)):
        x, z = at(u, 0)
        with g.at(x, G + .13, z, ry=out): [g.box(-q, y0, -q, q, y1, q, 'm_white') for q, y0, y1 in ((.44, 0, .28), (.36, .28, .72), (.42, .72, .84), (.33, .84, .95))]; g.box(-.27, .9, -.27, .27, h - .9, .27, 'm_white'); g.box(-.19, 1.1, .27, .19, h - 1.1, .30, 'w_quoin'); g.box(-.42, h - .9, -.42, .42, h - .72, .42, 'm_white'); g.box(-.28, h - .72, -.28, .28, h - .1, .28, 'm_white'); g.box(-.4, h - .1, -.4, .4, h + .04, .4, 'm_white'); g.lathe([(.12, h), (.34, h + .18), (.38, h + .4), (.2, h + .55), (.05, h + .85)], 'm_white', 8); stop(g, [(-.2, 0), (.2, 0)], .6)
    for u, a in ((-.35, 62), (-3.85, -62)):                                                         # its leaves stand open
        x, z = at(u, -.05)
        with g.at(x, G + .16, z, ry=out + 180 + (a if u > -1 else a)): s = 1 if u > -1 else -1; g.box(min(0, s * 1.7), .05, -.03, max(0, s * 1.7), 1.0, .03, 'p#4a5456'); [g.quad((x0, 1.0, e * .02), (x1, 1.0, e * .02), (x1, 2.9, e * .02), (x0, 2.9, e * .02), 'm_bars') for e in (1, -1) for x0, x1 in (((0, s * 1.7),) if e * s > 0 else ((s * 1.7, 0),))]
    a, b = facing(at(-4.5, 0), at(-6.5, 0), at(-5, 9))
    with on(g, a, b): l = length(a, b); g.quad((0, .1, 0), (l, .1, 0), (l, 2.6, 0), (0, 2.6, 0), 'm_bars'); stop(g, [(0, 0), (l, 0)], .3)
    a, b = facing(at(-7.1, 0), at(-9.0, 0), at(-8, 9)); 
    with on(g, a, b): l = length(a, b); g.box(0, 0, -.15, l, 1.0, .15, 'm_white'); g.quad((0, 1.0, 0), (l, 1.0, 0), (l, 2.5, 0), (0, 2.5, 0), 'm_bars'); stop(g, [(0, 0), (l, 0)], .3)
    # the pavilion on its terrace
    with g.at(3417.0, G + .13, -1094.4, ry=math.degrees(math.atan2(.75, -.66))):
        g.box(-3.7, 0, -3.7, 3.7, 1.05, 3.7, 'm_stone'); [g.box(-1.2, 0, 3.7 + .32 * i, 1.2, 1.05 - .175 * (i + 1), 4.02 + .32 * i, 'm_stone') for i in range(5)]; [rail(g, [(s * 1.3, 3.55), (s * 3.55, 3.55), (s * 3.55, -3.55)], h=.72, mat='m_white', every=2.2, post=.2, y=1.05) for s in (-1, 1)]; g.box(-2.45, 1.05, -2.45, 2.45, 1.32, 2.45, 'm_stone')
        def pav(g, w, i): wall(g, w, 2.75, [hole(w / 2, 0, 1.55, 2.25, 'round', 11)], .35, 'm_grey', inner='m_grey'); [g.box(a, 0, 0, a + .55, 2.75, .12, 'm_white') for a in (0, w - .55)]; g.box(-.05, 2.55, -.1, w + .05, 2.8, .2, 'm_white'); [column(g, w / 2 + s * .98, .18, 0, 1.75, .13, 'm_white', 10) for s in (-1, 1)]; [g.box(w / 2 + s * .98 - .2, 1.75, 0, w / 2 + s * .98 + .2, 2.0, .38, 'm_white') for s in (-1, 1)]; g.box(w / 2 - .3, 2.2, .02, w / 2 + .3, 2.45, .16, 'm_white', r=.05)
        with g.at(0, 1.32, 0): four(g, 4.3, 4.3, pav); hip(g, 5.3, 5.3, 2.8, 3.65, rw=1.6, up=.22, curl=.42, mat='m_roofred', sof='m_white', rib='m_white', nu=6, nv=3); four(g, 2.5, 2.5, lambda g, w, i: (g.quad((0, 3.3, 0), (w, 3.3, 0), (w, 4.35, 0), (0, 4.35, 0), 'm_grey'), g.box(.25, 3.75, 0, w - .25, 4.2, .03, 'm_white'))); hip(g, 3.3, 3.3, 4.3, 5.0, rw=.3, up=.2, curl=.36, mat='m_roofred', sof='m_white', rib='m_white', nu=6, nv=3); g.lathe([(.18, 5.0), (.08, 5.12), (.2, 5.25), (.02, 5.5)], 'm_gold', 8)
        g.box(-.45, 1.32, -1.0, .45, 2.2, -.5, 'm_rock'); stop(g, [(-3.7, 3.7), (-3.7, -3.7), (3.7, -3.7), (3.7, 3.7)], .4, y1=3.); stop(g, [(-3.7, 3.7), (3.7, 3.7)], .4, y1=3.)
    # the pillar behind it
    with g.at(3411.6, G + .13, -1090.5, ry=math.degrees(math.atan2(.75, -.66))):
        [g.box(-w, y0, -w, w, y1, w, m) for w, y0, y1, m in ((2.7, 0, .5, 'm_stone'), (2.2, .5, 1.0, 'm_stone'), (1.7, 1.0, 2.4, 'm_brick'), (1.85, 2.4, 2.6, 'm_stone'), (1.15, 2.6, 3.7, 'm_brick'), (1.3, 3.7, 3.9, 'm_stone'))]; g.lathe([(.62, 3.9), (.62, 4.1), (.46, 4.25), (.42, 6.3), (.6, 6.5), (.6, 6.65), (.02, 6.65)], 'm_stone', 14)
        with g.at(0, 6.65, 0): king_le(g)
        stop(g, [(-2.7, -2.7), (2.7, -2.7), (2.7, 2.7), (-2.7, 2.7)], .4, closed=True, y1=3.)
    # the side house, red wood under tiles
    A, B = facing((3413.0, -1103.0), (3403.9, -1095.2), (3425, -1080)); L = length(A, B)
    with on(g, A, B):
        g.box(0, 0, -5.6, L, .4, .6, 'm_stone'); g.box(0, .4, -5.6, L, 3.1, -5.3, 'm_old'); [g.box(x, .4, -5.6, x + .25, 3.3, 0, 'm_old') for x in (0, L - .25)]; n = 5
        [(g.box(L * i / n - .12, .4, -.2, L * i / n + .12, 3.0, .04, 'm_lacq')) for i in range(n + 1)]; [g.box(L * (i + .5) / n - L / n / 2 + .14, .45, -.12, L * (i + .5) / n + L / n / 2 - .14, 2.75, -.06, 'c_doors') for i in range(n)]; g.box(0, 2.75, -.2, L, 3.05, .05, 'm_lacq')
        with g.at(L / 2, 0, -2.5): gable(g, L + .2, 6.0, 3.0, 5.6, mat='m_roofred', over=.5)
        stop(g, [(0, 0), (L, 0), (L, -5.6), (0, -5.6)], .4, closed=True)
    [festival(g, *at(u, v), out + 14, 6.6, 1.6) for u, v in ((5.6, -1.2), (-10.0, -1.4))]; [grown(g, *at(u, v), .7, .5, 2) for u, v in zip(r.uniform(1, 10.5, 12), r.uniform(-5, -1, 12))]; [grown(g, *at(u, v), 1.1, .38, 3) for u, v in ((-1.2, -5.2), (-3.4, -5.2))]
    with g.at(*(lambda p: (p[0], G + .13, p[1]))(at(5.0, -2.6))): g.tube([(0, 0, 0), (0, 3.3, 0)], .05, 'm_green', n=6); [(g.tube([(0, 3.0, 0), (s * .35, 3.25, 0)], .025, 'm_green', n=4), g.ball(s * .4, 3.45, 0, .17, 'm_globe', 10, 7, 1.2)) for s in (-1, 1)]
    return g
def cafe():
    """the open café beside the memorial: a dark floor, white square piers, a flat white canopy with fretwork under its edge, green iron tables; behind it, glazed, the room. And the white villa at number 16, panels and fretted windows in white plaster over a dark green foot"""
    g = Kit(lm=0); r = np.random.default_rng(16); O = np.array([3427.5, -1085.3]); e = np.array([.629, .777]); n_ = np.array([.777, -.629]); at = lambda u, v: tuple(O + e * u + n_ * v); wm = 'w_white'
    lay(g, [at(-2.4, 4.2), at(17.2, 5.0), at(17.2, -10.6), at(-2.4, -10.6)], 'w_slate', .165)
    A, B = facing(at(-2.4, 0), at(17.2, 0), at(8, 20)); flip = A[0] > B[0]; ux = lambda u: (17.2 - u) if flip else (u + 2.4)
    with on(g, A, B):
        def block(u0, u1, v0, v1, y, piers):
            a, b = sorted((ux(u0), ux(u1))); g.box(a, y, v0, b, y + .1, v1, 'm_paneg'); g.box(a - .1, y - .12, v1 - .1, b + .1, y + .22, v1 + .1, wm); g.box(a - .1, y - .12, v0, a + .1, y + .22, v1, wm); g.box(b - .1, y - .12, v0, b + .1, y + .22, v1, wm); [g.box(x - .05, y + .1, v0, x + .05, y + .3, v1 + .5, wm) for x in np.arange(a + .3, b, 1.0)]
            for u, v in piers: x = ux(u); g.box(x - .3, 0, v - .3, x + .3, .3, v + .3, wm); g.box(x - .2, .3, v - .2, x + .2, y - .5, v + .2, wm); g.box(x - .27, y - .5, v - .27, x + .27, y - .12, v + .27, wm); g.box(x - .26, .9, v - .26, x + .26, 1.0, v + .26, wm); stop(g, [(x - .1, v), (x + .1, v)], .5)
            for (u, v), (s, w) in zip(piers, piers[1:]):
                if abs(v - w) < .1: a_, b_ = sorted((ux(u), ux(s))); g.quad((a_ + .2, y - .72, v), (b_ - .2, y - .72, v), (b_ - .2, y - .16, v), (a_ + .2, y - .16, v), 'm_pierce', uv=[[0, 0], [(b_ - a_) * 1.4, 0], [(b_ - a_) * 1.4, 1], [0, 1]]); g.box(a_ + .2, y - .8, v - .05, b_ - .2, y - .72, v + .05, wm)
        block(-2.2, 5.2, -9.6, 1.2, 4.05, ((-1.6, .6), (4.4, .6))); block(5.2, 16.8, -9.6, -2.2, 3.9, ((7.2, -2.8), (11.2, -2.8), (15.2, -2.8))); [g.box(ux(u) - .2, 0, v - .2, ux(u) + .2, 3.9, v + .2, wm) for u in (-1.6, 4.4, 9.8, 15.2) for v in (-6.4,)]
        a, b = sorted((ux(-2.2), ux(16.8))); g.quad((a, .1, -9.6), (b, .1, -9.6), (b, 3.9, -9.6), (a, 3.9, -9.6), 'w_inside', uv=[[0, 0], [2.2, 0], [2.2, 1], [0, 1]]); [g.box(x - .06, .1, -9.62, x + .06, 3.9, -9.5, wm) for x in np.linspace(a, b, 12)]; g.box(a, 0, -9.62, b, .7, -9.5, wm); g.box(a - .1, 3.9, -14.0, b + .1, 4.3, -9.4, wm); stop(g, [(a, -9.5), (b, -9.5)], .4); g.box(a, .1, -14.0, b, 3.9, -9.7, wm, skip='zy')
        a, b = sorted((ux(6.6), ux(12.4))); g.box(a, 4.15, -2.35, b, 5.15, -2.25, wm); g.quad((a + .1, 4.2, -2.24), (b - .1, 4.2, -2.24), (b - .1, 5.1, -2.24), (a + .1, 5.1, -2.24), 'm_pierce', uv=[[0, 0], [9, 0], [9, 1], [0, 1]]); letters(g, a + .2, b - .2, 4.28, .75, 9, -2.2)
    [seat_out(g, *at(u, v), r.uniform(0, 90), r, w) for u, v, w in ((.4, -1.6, 0), (2.9, -2.0, 2), (.3, 2.4, 3), (3.2, 2.6, 2), (.6, -4.6, 0), (3.0, -5.2, 0), (9.2, -4.6, 2), (12.8, -4.8, 0), (13.6, -.6, 1), (15.8, 1.6, 2), (10.6, 1.4, 0), (15.9, -1.6, 0))]
    for u, v in ((5.9, .2), (12.6, 1.8)):                                                            # peach and kumquat in tubs, flowers in white pots
        x, z = at(u, v)
        with g.at(x, G + .16, z): g.lathe([(.36, 0), (.52, .18), (.58, .52), (.62, .56), (.56, .6)], 'p#a8432c', 14); g.tube([(0, .5, 0), (.1, 1.2, .05), (-.1, 1.9, 0)], [.07, .05, .03], 'm_wood', n=5); [g.ball(.42 * math.cos(t), 1.75 + .3 * math.sin(2.3 * t), .42 * math.sin(t), .32, 'm_leaf', 7, 5, .8) for t in np.arange(6) * 1.05]; stop(g, [(-.2, 0), (.2, 0)], .7, y1=1.6)
    for u, v in ((6.6, 4.6), (7.4, 4.6), (12.2, 4.8), (13.0, 4.8), (.8, 4.4), (-1.9, 3.6)): x, z = at(u, v); g.box(x - .17, G + .16, z - .17, x + .17, G + .52, z + .17, wm); g.ball(x, G + .66, z, .24, 't_mumy' if 't_mumy' in M else 'm_yel', 8, 6, .8)
    # the wall towards the memorial, the board of the street's rules
    p, q = facing(at(-2.5, -.5), at(-2.5, 3.0), at(8, 1)); 
    with on(g, p, q): l = length(p, q); g.box(0, 0, -.12, l, .8, .12, 'w_base'); g.quad((0, .8, 0), (l, .8, 0), (l, 1.9, 0), (0, 1.9, 0), 'm_railw'); [g.box(x - .13, 0, -.13, x + .13, 2.1, .13, wm) for x in (0, l)]; stop(g, [(0, 0), (l, 0)], .3)
    # the villa
    V = [(3442.9, -1063.8), (3451.0, -1039.5), (3453.3, -1031.1), (3439.4, -1019.4), (3411.2, -1042.2), (3416.1, -1048.5), (3414.7, -1054.0), (3418.8, -1057.4), (3416.7, -1062.8), (3424.8, -1068.2), (3428.0, -1065.2), (3433.5, -1060.5)]
    for a, b, l in edges(V):
        mid = (a + b) / 2; seen = mid[0] > 3437 or mid[1] > -1031.5 or (mid[1] < -1055 and mid[0] > 3421)
        with on(g, a, b):
            if not seen: g.quad((0, 0, 0), (l, 0, 0), (l, 9.7, 0), (0, 9.7, 0), wm); g.box(-.6, 9.6, -.3, l + .6, 9.8, .9, wm); continue
            n = max(2 if l > 8 else 1, round(l / 3.5)); k = l / n; door = n // 2 if l > 15 else -1
            for foot_, days in (('m_stone', (None, '2015-12-31')), ('w_base', ('2016-01-01', None))):
                with times(g, *days, 'foot'): g.box(0, 0, 0, l, 1.35, .1, foot_)
            g.box(0, 1.3, 0, l, 1.55, .2, wm)
            front(g, l, [fl(5.75, 'flat', 1.5, 2.6, 2.0, 1, 'm_sash', trim=.07), fl(3.9, 'flat', 1.35, 2.3, .75, 1, 'm_sash', trim=.07)], n, wm, t=.35, pil=.16, bands=.2)
            for i in range(n):
                x = k * (i + .5); g.quad((x - .74, 4.05, .02), (x + .74, 4.05, .02), (x + .74, 4.6, .02), (x - .74, 4.6, .02), 'm_pierce', uv=[[0, 0], [4, 0], [4, 1], [0, 1]]); g.quad((x - .66, 8.2, .02), (x + .66, 8.2, .02), (x + .66, 8.8, .02), (x - .66, 8.8, .02), 'm_pierce', uv=[[0, 0], [4, 0], [4, 1], [0, 1]]); g.box(x - 1.0, 5.95, 0, x + 1.0, 6.15, .12, wm); [g.quad((x + s * 1.02 - .3, 6.5, .06), (x + s * 1.02 + .3, 6.5, .06), (x + s * 1.02 + .3, 8.8, .06), (x + s * 1.02 - .3, 8.8, .06), 'm_shutwhite') for s in (-1, 1)]; [g.box(k * i + d - .08, 1.7, .16, k * i + d + .08, 5.3, .2, wm) for d in (.42, k - .42)]
                if i == door: g.box(x - 1.15, 1.35, .02, x + 1.15, 5.0, .3, wm); g.quad((x - .8, 1.35, .32), (x + .8, 1.35, .32), (x + .8, 4.1, .32), (x - .8, 4.1, .32), 'w_dark'); g.box(x - .85, 4.15, .3, x + .85, 4.75, .38, 'm_wood'); [g.box(x - 1.2, 0, .1, x + 1.2, 1.35 - .19 * j, .4 + .3 * (j + 1), 'm_stone') for j in range(6)]
            g.box(-.9, 9.6, -.5, l + .9, 9.8, 1.15, wm); [g.box(x - .06, 9.1, 0, x + .06, 9.6, .8, wm) for x in np.linspace(.2, l - .2, n + 1)]; stop(g, [(0, .1), (l, .1)], .5)
    q = np.mean(V, 0); g.extrude(V, G + 9.7, G + 9.9, 'm_flat'); mansard(g, [tuple(q + (np.array(p) - q) * 1.05) for p in V[:6] + [V[8], V[9]]], G + 9.9, 2.4, 5.0, 'm_ngoi')
    return g
M.update(m_shutwhite=dict(map='m_shut', color='#e8e8e4', tile=[1, 1], clamp=True, rough=.7))
# ── number 44 ──
HNM = [(3563.6, -855.4), (3546.9, -874.6), (3540.3, -869.0), (3557.1, -849.8)]
def city_paper():
    """báo Hànộimới's house: five bays of ochre plaster from the twenties, green shutters, oval balconies on brackets at its ends, a door under an iron canopy, slates above; beside it one low bay with the paper's name in red and the day's pages
    behind glass"""
    g = Kit(lm=0); m = 'w_sand'; A, B = facing(HNM[0], HNM[1], (3575, -880)); L = length(A, B); n = 5; k = L / n; sh = 'm_shutg'
    with on(g, A, B):
        g.box(0, 0, 0, L, 1.05, .16, m)
        kinds = [('arch', 1), ('wide', 3), ('door', 1), ('wide', 3), ('arch', 1)]; hs = []
        for i, (kd, _) in enumerate(kinds): c = k * (i + .5); hs.append(hole(c, 1.0 if kd != 'door' else .3, 1.75 if kd == 'arch' else 2.7 if kd == 'wide' else 1.7, 3.0 if kd == 'arch' else 2.6 if kd == 'wide' else 3.3, 'low' if kd == 'arch' else 'flat', 9))
        wall(g, L, 4.9, hs, .45, m, fill=['m_shutg', 'm_shutg', 'w_dark', 'm_shutg', 'm_shutg'], deep=.2, back=False); g.box(-.05, 4.6, -.1, L + .05, 4.95, .3, m)
        for f, (y, h) in enumerate(((4.9, 3.7), (8.6, 3.5))):
            hs = []
            for i, (kd, q) in enumerate(kinds): c = k * (i + .5); hs += [hole(c + (j - (q - 1) / 2) * 1.02, .55 if q > 1 else .12, .72 if q > 1 else 1.45, 2.0 if q > 1 else 2.5, 'flat') for j in range(q)]
            with g.at(0, y, 0):
                wall(g, L, h, hs, .35, m, fill=sh, deep=.16, back=False)
                for i, (kd, q) in enumerate(kinds):
                    c = k * (i + .5)
                    if q == 1:                                                                       # oval balconies of iron on two brackets
                        P = [(c + 1.45 * math.cos(t), .85 * math.sin(t)) for t in np.linspace(0, math.pi, 11)]; g.extrude(P, -.12, .08, m); strip(g, np.array(P), .08, 1.0, 'm_railg'); f == 0 and [g.box(c + s * .95 - .13, -1.3, 0, c + s * .95 + .13, -.12, .4, m, r=.04) for s in (-1, 1)]; [g.quad((c + s * 1.1 - .34, .12, .05), (c + s * 1.1 + .34, .12, .05), (c + s * 1.1 + .34, 2.6, .05), (c + s * 1.1 - .34, 2.6, .05), sh, uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for s in (-1, 1)]
                    else: g.box(c - 1.75, .35, 0, c + 1.75, .52, .2, m); g.box(c - 1.75, 2.7, 0, c + 1.75, 2.85, .16, m)
            g.box(-.05, y + h - .22, 0, L + .05, y + h, .16, m)
        [g.box(max(x - .42, 0), 4.9, 0, min(x + .42, L), 12.1, .2, m, skip='zyY') for x in (0, k, 4 * k, L)]; [g.box(x0, 4.9, .01, x1, 12.1, .12, m, skip='zyY') for x0, x1 in ((k * 2 - .3, k * 2 + .3), (k * 3 - .3, k * 3 + .3))]
        g.box(-.4, 11.95, -.6, L + .4, 12.2, .6, m); g.box(-.55, 12.2, -.6, L + .55, 12.38, .8, m); g.box(-.1, 12.38, -.5, L + .1, 12.9, .1, m)
        c = L / 2; fan = [(c + 2.4 * math.cos(t), .1 + 1.9 * math.sin(t)) for t in np.linspace(0, math.pi, 9)]; g.extrude(fan, 3.95, 4.08, 'm_dark'); strip(g, np.array(fan), 3.7, 4.08, 'm_green'); [g.tube([(c + s * 1.7, 4.1, 1.3), (c + s * 1.7, 5.0, .05)], .02, 'm_iron', n=4) for s in (-1, 1)]; g.box(c - 1.3, 3.05, .1, c + 1.3, 3.62, .18, 'p#b81c22'); letters(g, c - 1.2, c + 1.2, 3.1, .48, 11, .19); g.box(c - 1.1, 0, .1, c + 1.1, .3, .9, 'm_stone')
        [(g.tube([(c + d, 5.0, .7), (c + d * 1.25, 7.0, 1.5)], .02, 'm_white', n=4), g.quad((c + d * 1.25, 7.0, 1.5), (c + d * 1.25 + .1, 6.2, 1.25), (c + d * 1.25 + .75, 6.1, 1.35), (c + d * 1.25 + .7, 6.85, 1.6), 'p#c8181e', two=True)) for d in (-.9, .9)]
        # the low bay to the south, the red name on its roof, the pages behind glass
        s = -1 if A[1] > B[1] else 1; x0, x1 = (-6.6, 0) if s < 0 else (L, L + 6.6)
        with g.at(x0, 0, -.35): g.box(0, 0, 0, 6.6, 1.05, .16, m); wall(g, 6.6, 4.9, [hole(3.3, 1.35, 3.3, 2.5, 'flat')], .45, m, fill='m_shutg', deep=.2, back=False); g.box(-.05, 4.6, -.1, 6.65, 4.95, .3, m); rail(g, [(0, 0), (6.6, 0)], h=.8, mat=m, every=2.2, y=4.95); g.box(0, .2, -7, 6.6, 4.9, -.46, m, skip='z'); [g.box(x - .04, 4.9, -.8, x + .04, 7.6, -.72, 'm_iron') for x in (.4, 2.3, 4.3, 6.2)]; [g.box(.2, y, -.8, 6.4, y + .05, -.74, 'm_iron') for y in (6.0, 7.5)]; letters(g, .1, 6.5, 5.95, 1.55, 10, -.68)
        with g.at(x0, 0, 0): [(g.box(a, .75, .2, a + 2.7, 2.05, .32, 'm_boardd'), g.picture((a + .08, .82, .33), (a + 2.62, .82, .33), (a + 2.62, 1.98, .33), (a + .08, 1.98, .33), 'w_pages'), [g.box(a + d, 0, .2, a + d + .08, .75, .3, 'm_boardd') for d in (.15, 2.45)]) for a in (.35, 3.4)]
        stop(g, [(min(0, x0), .2), (max(L, x1), .2)], .5)
    for a, b, l in edges(HNM):
        if np.hypot(*((a + b) / 2 - (np.array(A) + B) / 2)) < 3: continue
        with on(g, a, b): g.quad((0, 0, -.02), (l, 0, -.02), (l, 12.4, -.02), (0, 12.4, -.02), m); [fit(g, hole(x, y, 1.1, 1.9, 'flat'), sh, .0) for x in np.arange(2.2, l - 1, 3.4) for y in (1.6, 5.6, 9.2)]
    mansard(g, HNM, G + 12.5, 2.7, 1.5); C_ = (np.array(A) + B) / 2
    with on(g, A, B): [(g.box(c - .75, 12.9, -1.6, c + .75, 14.6, -.35, m), g.quad((c - .5, 13.2, -.34), (c + .5, 13.2, -.34), (c + .5, 14.4, -.34), (c - .5, 14.4, -.34), sh, uv=[[0, 0], [1, 0], [1, 1], [0, 1]]), g.box(c - .9, 14.6, -1.7, c + .9, 14.75, -.2, m)) for c in (k * .5, k * 1.5, k * 2.5, k * 3.5, k * 4.5)]
    return g
M.update(w_pages=dict(map='w_pages', color='#ffffff', tile=[1, 1], clamp=True, rough=.6, emi=(.25, .24, .2), flood=True))
ALL = dict(so_2=(number_two, 2.4), dau_luong_van_can=(across, 2.4), bao_viet=(insurance, 5.), bao_nhan_dan=(newspaper, 6.), vua_le=(memorial, 2.2), van_hoa_viet=(cafe, 5.), ha_noi_moi=(city_paper, 2.6))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
