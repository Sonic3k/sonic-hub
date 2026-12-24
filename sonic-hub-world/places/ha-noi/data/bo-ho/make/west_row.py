"""python3 west_row.py out [name…] : the other half of the lake's west side, from the mouth of Phố Hàng Trống to Phố Tràng Thi: the long two-storey rows of numbers 18 to 32 (shops till 2014, then behind tin, then behind a screen printed
with a front, then a bare lot), the white hotel over them, numbers 34 to 42, the police house at the corner. Outlines from the map; bays, storeys and heights from pictures of the street of 2014, 2017 and 2018, whose lines that run level gave
which way each was turned; the fronts' feet before 2014, the hotel before the present one: made up (EVIDENCE.md)"""
from west import *
M.update(w_screen=dict(map='w_screen', color='#cfdade', tile=[1, 1], rough=.8, two=True), w_shutd=dict(map='m_shut', color='#1f6a48', tile=[1, 1], clamp=True, rough=.7), w_shutt=dict(map='m_shut', color='#2fa88e', tile=[1, 1], clamp=True, rough=.7), w_shutp=dict(map='m_shut', color='#b9c8b4', tile=[1, 1], clamp=True, rough=.7),
         w_ivory=dict(map='limewash', color='#f1e8cf', tile=[3., 3.], rough=.9), w_butter=dict(map='limewash', color='#f2d98e', tile=[3., 3.], rough=.9), w_pale=dict(map='limewash', color='#f4e6b4', tile=[3., 3.], rough=.9), w_tan=dict(map='oldpaint', color='#b59a74', tile=[2., 2.], rough=.9), w_awn=dict(map='tin', color='#2f5a48', tile=[1., 1.], rough=.6, two=True), w_awnred=dict(map='tin', color='#b8302a', tile=[1., 1.], rough=.6, two=True), w_tinc=dict(map='tin', color='#e6dfc4', tile=[1., 1.], rough=.6, two=True), w_netg=dict(map='cloth', color='#5c9a6a', tile=[.5, .5], two=True, rough=1.))
E0, E1 = np.array([3512.9, -915.4]), np.array([3453.5, -980.2]); LE = length(E0, E1)                    # the row's line; x runs along it northward from its south end
BIG = lambda g, x0, x1, y0, y1, z, m='s_shopw', every=5.: g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), m, uv=[[0, 0], [max(1, round((x1 - x0) / every)), 0], [max(1, round((x1 - x0) / every)), 1], [0, 1]]) if m != 's_shopw' else [g.quad((a, y0, z), (b, y0, z), (b, y1, z), (a, y1, z), m, uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for a, b in (lambda X: zip(X, X[1:]))(np.linspace(x0, x1, max(1, round((x1 - x0) / every)) + 1))]
def balus(g, x0, x1, y, h, z, m, foot=.12):
    """a balustrade lying against a front, or before a balcony"""
    g.box(x0, y, z - .12, x1, y + foot, z + .1, m, skip='z'); g.box(x0, y + h - .1, z - .12, x1, y + h, z + .1, m, skip='z'); g.quad((x0, y + foot, z), (x1, y + foot, z), (x1, y + h - .1, z), (x0, y + h - .1, z), 'm_pierce', uv=[[0, 0], [(x1 - x0) / 1.1, 0], [(x1 - x0) / 1.1, 1], [0, 1]]); [g.box(x - .09, y, z - .12, x + .09, y + h + .04, z + .12, m) for x in (x0 + .09, x1 - .09)]
def leaves(g, h, mat, z, open_=0.):
    """a pair of shutters in an opening: closed, or thrown back beside it"""
    X = np.array(h); x0, x1, y0, y1 = X[:, 0].min(), X[:, 0].max(), X[:, 1].min(), X[:, 1].max(); w = (x1 - x0) / 2
    if open_: [g.quad((a, y0, .05), (a + w, y0, .05), (a + w, y1 - w * .4, .05), (a, y1 - w * .4, .05), mat, uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for a in (x0 - w - .03, x1 + .03)]
    else: fit(g, h, mat, z); g.box(x0 + w - .03, y0, z, x0 + w + .03, y1 - .2, z + .05, mat)
def dentils(g, x0, x1, y, m, step=.55, z=.0, s=.2): [g.box(x, y, z, x + s, y + .16, z + .3, m, skip='z') for x in np.arange(x0 + .1, x1 - .1, step)]
def shut_row(g, x0, x1, y1, z=-.3): g.quad((x0, 0, z), (x1, 0, z), (x1, y1, z), (x0, y1, z), 'm_boardd')
T14, S16, B18 = '2014-06-30', '2016-06-30', '2018-06-30'                                               # shops until, tin until, the screen until
def rows():
    g = Kit(lm=0); r = np.random.default_rng(2232)
    ground = lambda b0, b1, m, y: lay(g, [tuple(E0 + (E1 - E0) / LE * a - np.array([.737, -.676]) * b) for a, b in ((-1, b0), (80.5, b0), (80.5, b1), (-1, b1))], m, y); ground(-1.3, 6, 'w_pave', .14)      # the foot of the houses, the way in between them
    with times(g, '1990-01-01', B18, 'row'), on(g, E0, E1):                                      # (a day it began on: its shade is that of the years before the tin and the screen)
        def body(x0, x1, h, m, d=13., z=-.46):
            w = x1 - x0; g.box(x0, 0, -d, x1, h, z, m, skip='z')
            with g.at((x0 + x1) / 2, 0, -d / 2 - .2): hip(g, w, d - .8, h, h + 2.6, rw=max(w - d, 1.), up=.03, curl=0, mat='m_ngoi', nu=8, nv=3, rib=None)
        # the cream row: four wide low arches, each a light between two narrow ones, over the shops; a bay with a small balcony over a passage at its south end
        m = 'w_ivory'; X0, n, k = 4.9, 4, 5.575
        with g.at(X0, 0, 0):
            W = n * k; cs = [k * (i + .5) for i in range(n)]; wall(g, W, 5.9, [hole(c, .1, 4.5, 4.55, 'flat') for c in cs], .5, m, back=False); g.box(-.05, 5.7, 0, W, 6.0, .3, m)
            with g.at(0, 5.9, 0):
                hs = [hole(c, .8, 2.7, 2.85, 'low', 9) for c in cs]; wall(g, W, 5.2, hs, .4, m, fill='w_shutp', deep=.22, back=False)
                for c in cs: [g.box(c + s * .66 - .1, .8, -.2, c + s * .66 + .1, 3.45, .04, 'w_tan') for s in (-1, 1)]; [g.box(c + s * 1.47 - .12, .8, 0, c + s * 1.47 + .12, 3.2, .12, 'w_tan', skip='z') for s in (-1, 1)]; balus(g, c - 1.6, c + 1.6, .02, .74, .2, m); [g.box(c + s * 1.3 - .14, -.55, 0, c + s * 1.3 + .14, 0, .28, m, r=.04) for s in (-1, 1)]
                g.box(-.05, 4.35, -.2, W, 4.55, .5, m); g.box(-.05, 4.55, -.3, W, 4.7, .62, m); dentils(g, 0, W, 4.18, m); g.box(0, 4.7, -.35, W, 5.35, -.05, m); g.box(-.05, 5.3, -.42, W, 5.42, .02, m); [g.box(x - .3, 4.7, -.4, x + .3, 5.6, .03, m) for x in np.arange(0.3, W, k)]
            [g.box(max(x - .5, 0), 0, 0, min(x + .5, W), 5.7, .14, m, skip='zy') for x in [k * i for i in range(n + 1)]]
            for i, c in enumerate(cs):                                                              # what was sold there: glass and boards, green pipes with awnings
                with g.at(c - 2.25, 0, 0): BIG(g, 0, 4.5, .1, 3.3, -.42); g.box(0, 3.3, -.45, 4.5, 4.65, -.34, ('p#1f5a48', 'm_boardd', 'p#23605a', 'm_boardd')[i]); i == 1 and letters(g, .2, 4.3, 3.6, .7, 4, -.32, 'l_row'); i == 3 and letters(g, .3, 4.2, 3.65, .6, 11, -.32, 'l_row')
                with times(g, None, T14, 'cloth'): g.quad((c - 2.3, 3.35, 1.3), (c + 2.3, 3.35, 1.3), (c + 2.3, 4.0, .05), (c - 2.3, 4.0, .05), 'w_awn' if i % 2 == 0 else 'w_awnred'); g.quad((c + 2.3, 3.33, 1.3), (c - 2.3, 3.33, 1.3), (c - 2.3, 3.98, .05), (c + 2.3, 3.98, .05), 'w_awn' if i % 2 == 0 else 'w_awnred')
            body(0, W, 10.4, m)
        with g.at(1.5, 0, 0):                                                                        # the passage at its south end
            w = 3.4; wall(g, w, 10.6, [hole(w / 2, 0, 2.3, 3.5, 'flat'), hole(w / 2, 6.6, 1.3, 2.9, 'round', 9)], .4, m, fill=[None, 'w_shutd'], deep=.2, back=False); g.box(.3, 6.2, 0, w - .3, 6.4, .9, m); g.quad((.35, 6.4, .85), (w - .35, 6.4, .85), (w - .35, 7.2, .85), (.35, 7.2, .85), 'm_bars'); g.box(-.05, 10.3, -.3, w, 10.6, .55, m); g.box(.5, 0, -9, w - .5, 3.6, -8.8, 'm_dark'); g.box(.5, 3.5, -9, w - .5, 3.6, -.3, 'm_dark'); g.box(.45, 0, -9, .55, 3.6, -.3, 'm_grey'); g.box(w - .55, 0, -9, w - .45, 3.6, -.3, 'm_grey'); g.quad((-.2, 3.7, 1.8), (w + .2, 3.7, 1.8), (w + .2, 4.3, .05), (-.2, 4.3, .05), 'w_awn'); body(0, w, 10.2, m)
        # the bay with a gable and a green door between the two
        m = 'w_pale'
        with g.at(27.2, 0, 0):
            w = 6.0; wall(g, w, 10.6, [hole(w / 2, 0, 2.6, 4.2, 'round', 11), hole(w / 2, 6.6, 1.6, 3.1, 'round', 11)], .45, m, fill=['w_shutd', 'w_shutd'], deep=.3, back=False); g.box(w / 2 - 1.6, 6.15, 0, w / 2 + 1.6, 6.35, .95, m); balus(g, w / 2 - 1.55, w / 2 + 1.55, 6.35, .8, .85, m); [g.box(w / 2 + s * 1.2 - .14, 5.5, 0, w / 2 + s * 1.2 + .14, 6.15, .7, m, r=.05) for s in (-1, 1)]
            g.box(-.05, 5.8, 0, w + .05, 6.05, .16, m); g.box(-.05, 10.3, -.3, w + .05, 10.62, .5, m); face(g, [(w / 2 - 2.1, 10.6), (w / 2 + 2.1, 10.6), (w / 2, 11.7)], [], m, .12); g.box(w / 2 - 2.2, 10.55, 0, w / 2 + 2.2, 10.7, .4, m); [g.box(x - .3, 0, 0, x + .3, 10.3, .18, m, skip='zy') for x in (.32, w - .32)]; body(0, w, 10.2, m)
        # the ochre house: five bays about a balcony, three round windows at either end, letters of wood along its eave, a glazed terrace over it
        m = 'w_butter'; t_ = 'w_pale'
        with g.at(33.2, 0, 0):
            B = (0, 9.2, 17.4, 23.2, 31.4, 39.3); W = B[-1]; cs = [(a + b) / 2 for a, b in zip(B, B[1:])]; fan = [hole(c, .1, 4.3 if i != 2 else 3.8, 4.1, 'low', 11) for i, c in enumerate(cs)]; wall(g, W, 5.3, fan, .6, m, back=False); up_ = []
            for i, c in enumerate(cs): up_ += [(hole(c + d, 1.2, .92, 2.65, 'round', 9), 'm_paneg') for d in (-2.05, 0, 2.05)] if i in (0, 4) else [(hole(c + d, 1.2, 1.35, 2.6, 'flat'), 'w_shutp') for d in (-1.22, 1.22)]
            with g.at(0, 5.3, 0):
                wall(g, W, 5.1, [h for h, _ in up_], .4, m, fill=[f for _, f in up_], deep=.24, back=False)
                for i, c in enumerate(cs):
                    if i == 2: g.box(c - 2.7, -.1, 0, c + 2.7, .1, 1.15, t_); balus(g, c - 2.6, c + 2.6, .1, .85, 1.05, t_); [g.quad((x, .1, .0), (x, .1, 1.05), (x, .95, 1.05), (x, .95, .0), 'm_pierce', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for x in (c - 2.6, c + 2.6)]; [g.box(c + s * 2.1 - .2, -.95, 0, c + s * 2.1 + .2, -.1, .95, t_, r=.08) for s in (-1, 1)]
                    else: w2 = 3.0 if i in (0, 4) else 2.2; balus(g, c - w2, c + w2, .28, .78, .22, t_); [g.box(c + s * (w2 - .3) - .16, -.35, 0, c + s * (w2 - .3) + .16, .28, .3, t_, r=.05) for s in (-1, 1)]
                    if i in (0, 4): [g.box(c + d - .13, 1.2, 0, c + d + .13, 3.35, .12, t_, skip='z') for d in (-2.72, -1.03, 1.03, 2.72)]; [g.box(c + d - .6, 3.9, 0, c + d + .6, 4.02, .14, t_) for d in (-2.05, 0, 2.05)]; dentils(g, B[i] + .4, B[i + 1] - .4, 4.32, t_, .45, .0, .18)
                    else: [g.box(c + d - .86, 3.85, 0, c + d + .86, 4.0, .16, t_) for d in (-1.22, 1.22)]
                g.box(-.05, 4.55, -.2, W + .05, 4.8, .45, t_); g.box(-.05, 4.8, -.3, W + .05, 4.95, .6, t_); g.box(0, 4.95, -.35, W, 5.75, -.08, m)
                for a, b in ((0, B[1]), (B[4], W)): c = (a + b) / 2; g.box(a, 5.7, -.42, b, 5.85, .0, t_); [g.cyl((x, 5.85, -.2), (x, 6.25, -.2), .3, t_, n=10) for x in (a + .5, b - .5)]
            [[g.box(max(x - .42, 0), y, 0, min(x + .42, W), y + .44, .16, m, skip='z') for y in np.arange(.1, 10.1, .52)] for x in B]
            g.box(B[1] + .6, 10.0, .45, B[4] - .6, 10.75, .56, 'm_wood'); letters(g, B[1] + 1.4, B[4] - 1.4, 10.06, .62, 0, .62, 'l_row')
            g.quad((B[1], 10.9, -2.2), (B[4] - 1, 10.9, -2.2), (B[4] - 1, 12.9, -2.2), (B[1], 12.9, -2.2), 'w_inside', uv=[[0, 0], [3, 0], [3, 1], [0, 1]]); g.box(B[1] - .5, 12.9, -7, B[4] - .5, 13.1, -.9, 'm_dark'); [g.box(x - .06, 10.9, -1.2, x + .06, 12.95, -1.08, 'm_dark') for x in np.linspace(B[1], B[4] - 1, 7)]; [g.ball(x, 11.3, -1.0, .32, 'm_leaf', 7, 5) for x in np.arange(B[1] + 1, B[4] - 1, 1.7)]
            for i, c in enumerate(cs):
                fit(g, hole(c, .1, 4.3 if i != 2 else 3.8, 4.1, 'low', 11), 'm_paneg', -.52); BIG(g, c - 1.8, c + 1.8, .1, 2.7, -.45); g.box(c - 2.1, 2.7, -.5, c + 2.1, 2.9, -.3, 'm_wood'); [g.box(c + d - .05, 2.9, -.5, c + d + .05, 3.9 - abs(d) * .25, -.42, 'm_wood') for d in (-1.2, -.4, .4, 1.2)]
            body(0, W, 10.0, m, z=-.62)
            with g.at(W, 0, -.45, ry=90): wall(g, 12.5, 10.0, [hole(x, y, 1.2, 1.9, 'flat') for x in (2.4, 6.0, 9.8) for y in (1.2, 6.4)], .3, m, fill='m_sash', deep=.18, back=False)
        # tin before it all: from the summer of 2014 …
        for d0, d1, nm in (('2014-07-01', S16, 'tin'),):
            with times(g, d0, d1, nm): g.quad((4.7, 0, 1.75), (72.8, 0, 1.75), (72.8, 3.1, 1.75), (4.7, 3.1, 1.75), 'w_tinc'); g.quad((4.7, 0, 1.75), (4.7, 0, .1), (4.7, 3.1, .1), (4.7, 3.1, 1.75), 'w_tinc'); g.box(4.7, 3.05, 1.68, 72.8, 3.12, 1.76, 'm_iron'); [g.box(x, .2, 1.76, x + 1.0, 1.9, 1.8, 'w_tinc') for x in (20.5, 52.0)]; stop(g, [(4.7, 1.75), (72.8, 1.75)], .3)
        # … and a printed front on a frame, as high as the houses
        with times(g, '2016-07-01', B18, 'print'):
            q = 15; w = 74.0 / q; [g.quad((-1.0 + w * i, .1, 1.75), (-1.0 + w * (i + 1), .1, 1.75), (-1.0 + w * (i + 1), 11.9, 1.75), (-1.0 + w * i, 11.9, 1.75), 'w_screen', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for i in range(q)]; g.quad((-1.0, .1, 1.75), (-1.0, .1, .9), (-1.0, 11.9, .9), (-1.0, 11.9, 1.75), 'w_white'); g.box(-1.05, 11.85, 1.68, 73.05, 11.95, 1.78, 'm_white'); [g.tube([(x, 11.8, 1.7), (x, 8.6, .1)], .05, 'm_iron', n=4) for x in np.arange(-.9, 73, 7.4)]; stop(g, [(-1, 1.75), (73, 1.75)], .3)
        stop(g, [(1.5, .1), (72.5, .1)], .4)
        # the way in to the supermarket behind
        with times(g, None, S16, 'market'), g.at(72.9, 0, 0):
            w = 7.2; g.box(0, 0, -.3, .35, 9.4, .1, 'm_white'); g.box(w - .35, 0, -.3, w, 9.4, .1, 'm_white'); g.box(0, 4.4, -.25, w, 9.4, -.05, 'm_white'); g.quad((.3, 6.9, -.03), (w - .3, 6.9, -.03), (w - .3, 9.2, -.03), (.3, 9.2, -.03), 'p#7fb4e0'); [g.ball(x, y, -.03, q, 'p#eef4f8', 8, 5, .5) for x, y, q in ((1.6, 8.1, .6), (2.4, 8.3, .7), (4.9, 7.8, .55), (5.6, 8.0, .7))]; letters(g, .4, w - .4, 5.0, 1.5, 1, 0., 'l_row')
            fan = [(.25, 3.3)] + [(w / 2 + (w / 2 - .25) * math.cos(t), 3.3 + .75 * math.sin(t)) for t in np.linspace(math.pi, 0, 11)] + [(w - .25, 3.3)]; g.sheet(lambda u, v: np.array([.25 + (w - .5) * u, 3.3 + .8 * np.sin(np.pi * u) + .35 * (1 - v), 1.6 * v]), 12, 2, 'p#c8302c'); g.sheet(lambda u, v: np.array([w - .25 - (w - .5) * u, 3.27 + .8 * np.sin(np.pi * u) + .35 * (1 - v), 1.6 * v]), 12, 2, 'p#c8302c'); [g.tube([(x, 0, 1.4), (x, 2.6, 1.45), (x + (.5 if x < 2 else -.5), 3.5, 1.5)], .09, 'p#c8302c', n=6) for x in (.4, w - .4)]
            BIG(g, .4, w - .4, .1, 3.3, -3.0); g.box(.3, 3.3, -3.1, w - .3, 4.4, -.2, 'm_white'); stop(g, [(.4, -2.9), (w - .4, -2.9)], .4)
        with times(g, '2016-07-01', B18, 'market shut'), g.at(72.9, 0, 0): g.quad((0, 0, 0), (7.6, 0, 0), (7.6, 3.1, 0), (0, 3.1, 0), 'w_tinc'); stop(g, [(0, 0), (7.6, 0)], .3)
    with times(g, '2018-07-01', None, 'lot'): ground(-.9, 25, 'w_earth', .15)
    with times(g, '2018-07-01', None, 'lot'), on(g, E0, E1):                                         # the lot lies bare: grey boards with pictures of what will come, a steel gate
        g.quad((-1, 0, 1.2), (61, 0, 1.2), (61, 3.2, 1.2), (-1, 3.2, 1.2), 'p#d5d8d6'); [g.box(x - .03, 0, 1.2, x + .03, 3.2, 1.24, 'p#b2b6b4') for x in np.arange(-1, 61.1, 2.4)]; g.box(-1, 3.18, 1.1, 61, 3.26, 1.28, 'm_steel')
        for i, x in enumerate(np.arange(2, 58, 9.4)):                                                 # leaves blown over the boards, a front to be
            [g.quad(*(lambda c, a, l: [(c[0] + l * math.cos(a) * p - l * .32 * math.sin(a) * q, c[1] + l * math.sin(a) * p + l * .32 * math.cos(a) * q, 1.26) for p, q in ((-1, 0), (0, -1), (1, 0), (0, 1))])((x + r.uniform(-1.2, 1.2), r.uniform(.5, 2.8)), r.uniform(.6, 1.5), r.uniform(.22, .4)), 'p' + ('#c8482a', '#e0a02a', '#3a6a5a', '#2a4a6a')[k % 4]) for k in range(12)]
            i % 2 == 0 and g.quad((x + 2.6, .5, 1.25), (x + 6.4, .5, 1.25), (x + 6.4, 2.8, 1.25), (x + 2.6, 2.8, 1.25), 'w_screen', uv=[[0, .02], [3, .02], [3, .98], [0, .98]])
        [g.box(x, 0, .9, x + .5, 5.4, 1.4, 'm_grey') for x in (61, 68.5)]; g.box(61, 5.0, .9, 69, 5.5, 1.4, 'm_grey'); g.quad((61.5, .1, 1.1), (68.5, .1, 1.1), (68.5, 3.0, 1.1), (61.5, 3.0, 1.1), 'w_tin'); g.quad((69, 0, 1.2), (80.5, 0, 1.2), (80.5, 3.0, 1.2), (69, 3.0, 1.2), 'w_tinc'); stop(g, [(-1, 1.2), (80.5, 1.2)], .3)
    # numbers 18 and 20: ten arched windows over a bank and what was a supermarket's hall
    S, N = np.array([3458.5, -974.7]), np.array([3432.8, -999.6]); L = length(S, N); m = 'w_ivory'; k = L / 12
    with on(g, S, N):
        ground = [hole(k * (i + .5), .28, 2.2, 3.0, 'flat') for i in range(12)]; wall(g, L, 4.6, ground, .45, m, back=False); g.box(-.05, 4.3, 0, L + .05, 4.6, .3, m); g.box(-.05, 4.6, 0, L + .05, 4.85, .16, m)
        with g.at(0, 4.6, 0):
            hs = [hole(k * (i + .5), .75, .98, 2.45, 'round', 11) for i in range(12) if i not in (5, 6)]; wall(g, L, 5.0, hs, .4, m, fill='m_sash', deep=.26, back=False)
            for h in hs: c = np.mean([q[0] for q in h[:2]]); g.box(c - .66, .55, 0, c + .66, .72, .26, m); g.quad((c - .6, .72, .24), (c + .6, .72, .24), (c + .6, 1.3, .24), (c - .6, 1.3, .24), 'm_bars'); [g.box(c + s * .6 - .1, .72, 0, c + s * .6 + .1, 2.72, .08, m, skip='z') for s in (-1, 1)]; g.box(c - .72, 3.3, 0, c + .72, 3.42, .14, m)
            g.box(k * 5 + .1, .5, 0, k * 7 - .1, 4.0, .22, 'm_dark'); g.quad((k * 5 + .3, .7, .24), (k * 7 - .3, .7, .24), (k * 7 - .3, 3.8, .24), (k * 5 + .3, 3.8, .24), 'p#cfe2ee'); g.quad((k * 5 + 1.6, 1.0, .25), (k * 7 - 1.6, 1.0, .25), (k * 7 - 1.6, 2.9, .25), (k * 5 + 1.6, 2.9, .25), 'p#7fb4d8')
            g.box(-.1, 4.55, -.2, L + .1, 4.8, .5, m); g.box(-.15, 4.8, -.3, L + .15, 4.98, .66, m); dentils(g, 0, L, 4.36, m, .5); g.box(0, 4.98, -.35, L, 5.6, -.05, m)
        [g.box(max(x - .26, 0), .28, 0, min(x + .26, L), 9.1, .1, m, skip='zy') for x in (0, k * 5, k * 7, L)]; g.box(-.1, 0, 0, L + .1, .28, .7, 'm_granite')
        with times(g, None, '2008-12-31', 'before the bank'): [BIG(g, k * i + .2, k * (i + 1) - .2, .28, 3.28, -.35) for i in range(6)]; g.quad((.2, 3.1, 1.6), (k * 6, 3.1, 1.6), (k * 6, 3.9, .1), (.2, 3.9, .1), 'w_awnred'); g.quad((k * 6, 3.08, 1.6), (.2, 3.08, 1.6), (.2, 3.88, .1), (k * 6, 3.88, .1), 'w_awnred')
        with times(g, '2009-01-01', None, 'bank'):
            [(fit(g, ground[i], 'w_glass', -.3), g.box(k * (i + .5) - 1.15, .28, -.28, k * (i + .5) - 1.0, 3.28, .06, 'p#b8281e'), g.box(k * (i + .5) + 1.0, .28, -.28, k * (i + .5) + 1.15, 3.28, .06, 'p#b8281e'), g.box(k * (i + .5) - 1.15, 1.1, -.28, k * (i + .5) + 1.15, 1.2, -.2, 'p#b8281e')) for i in range(6)]; g.box(.1, 3.35, 0, k * 6, 3.95, .5, 'p#f2efe6'); g.box(.1, 3.3, 0, k * 6, 3.4, .56, 'p#b8281e'); [letters(g, k * i + .2, k * (i + 1) - .2, 3.44, .44, 2, .52, 'l_row') for i in (0, 2, 4)]
            [g.box(x - .05, 9.9, -.5, x + .05, 12.7, -.42, 'm_iron') for x in np.linspace(2.5, 15.5, 7)]; [g.box(2.2, y, -.5, 15.8, y + .06, -.44, 'm_iron') for y in (10.6, 12.5)]; letters(g, 2.4, 15.6, 10.5, 2.3, 2, -.36, 'l_row')
        with times(g, None, '2012-05-31', 'hall'): [BIG(g, k * i + .2, k * (i + 1) - .2, .28, 3.28, -.35) for i in range(6, 12)]; g.box(k * 7, 3.35, 0, k * 11, 4.2, .4, 'p#f4f4f2'); letters(g, k * 7 + .3, k * 11 - .3, 3.45, .65, 1, .42, 'l_row')
        with times(g, '2012-06-01', None, 'hall shut'): g.quad((k * 6, .1, .5), (L, .1, .5), (L, 3.3, .5), (k * 6, 3.3, .5), 'w_tinc'); g.box(k * 6, 3.28, .4, L, 3.36, .54, 'm_iron')
        with times(g, None, S16, 'its name'): [g.box(x - .05, 9.9, -.5, x + .05, 12.4, -.42, 'm_iron') for x in np.linspace(23, 32.5, 5)]; g.box(22.6, 10.4, -.5, 32.9, 10.46, -.44, 'm_iron'); letters(g, 22.8, 32.7, 10.3, 2.1, 3, -.36, 'l_row')
        g.box(0, .2, -10.5, L, 9.6, -.45, m, skip='z'); g.box(-.05, 9.55, -10.6, L + .05, 9.65, -.3, 'm_flat'); stop(g, [(0, .6), (L, .6)], .5)
        with times(g, '2018-07-01', None, 'a side laid bare'): g.quad((-.03, .2, -10.4), (-.03, .2, 0), (-.03, 9.5, 0), (-.03, 9.5, -10.4), 'm_brick')
    return g
def hotel():
    """the white hotel behind and beside them, on Phố Hàng Trống: nine storeys with iron balconies, arched windows under its cornice, a terrace with a pergola; up since about 2013. Before it a lower one of which no picture was found, its place filled by guess"""
    g = Kit(lm=0); m = 'w_white'; T = [(3445.8, -973.2), (3425.1, -953.4), (3407.0, -970.4), (3425.6, -992.0)]; W_ = [(3430.3, -1004.2), (3418.1, -1014.9), (3405.1, -1000.2), (3417.3, -989.5)]
    def around(R, k, fn, see):
        c = np.mean(R, 0)
        for i, (p, q) in enumerate(zip(R, R[1:] + R[:1])):
            mid = (np.array(p) + q) / 2; a, b = facing(p, q, mid + (mid - c) * 3)
            with on(g, a, b): fn(length(a, b), i in see)
    with times(g, '2013-01-01', None, 'new'):
        def tall(l, seen):
            if not seen: g.quad((0, 0, 0), (l, 0, 0), (l, 24.6, 0), (0, 24.6, 0), m); g.box(-.3, 24.4, -.3, l + .3, 24.7, .5, m); return
            n = max(3, round(l / 4.6)); y = front(g, l, [fl(8.2, None), fl(3.2, 'flat', .95, 1.0, 1.4, 2, 'm_sash', gap=1.6), fl(4.4, 'flat', 1.5, 3.2, .5, 1, 'm_sash', bal=.42, trim=.05), fl(4.4, 'flat', 1.5, 3.2, .5, 1, 'm_sash', bal=.42, trim=.05), fl(2.8, 'round', 1.15, 1.6, .7, 1, 'm_sash', trim=.05)], n, m, t=.3, bands=.16)
            g.box(-.5, y - .1, -.5, l + .5, y + .25, .8, m); rail(g, [(.1, .35), (l - .1, .35)], h=.9, mat=m, every=2.4, y=y + .25)
        around(T, 0, tall, (0, 3)); q = np.mean(T, 0); R = [tuple(q + (np.array(p) - q) * .86) for p in T]
        def top(l, seen):
            with g.at(0, 23.0, 0): front(g, l, [fl(3.6, 'flat', 1.9, 1.9, .9, 1, 'm_sash', trim=.05)], max(2, round(l / 3.6)), m, t=.3, bands=.12); g.box(-.3, 3.5, -.4, l + .3, 3.75, .5, m)
        around(R, 0, top, (0, 1, 2, 3)); g.extrude(T, G + 22.9, G + 23.0, 'm_flat'); g.extrude(R, G + 26.7, G + 26.85, 'm_flat'); q = np.mean(T, 0); R2 = [tuple(q + (np.array(p) - q) * .6) for p in T]
        def last(l, seen):
            with g.at(0, 26.85, 0): front(g, l, [fl(3.4, 'round', 2.4, 2.7, .3, 1, 'm_sash')], max(1, round(l / 6)), m, t=.3, bands=.12)
        around(R2, 0, last, (0,)); g.extrude(R2, G + 30.2, G + 30.4, 'm_flat')
        P = [tuple(q + (np.array(p) - q) * .84) for p in T]; [g.box(p[0] - .1, G + 26.9, p[1] - .1, p[0] + .1, G + 29.6, p[1] + .1, m) for p in [tuple(np.array(a) * (1 - t) + np.array(b) * t) for a, b in zip(P, P[1:] + P[:1]) for t in (0, .25, .5, .75)]]
        for s in np.linspace(0, 1, 22): a, b = np.array(P[0]) * (1 - s) + np.array(P[1]) * s, np.array(P[3]) * (1 - s) + np.array(P[2]) * s; g.tube([(a[0], G + 29.7, a[1]), (b[0], G + 29.7, b[1])], .05, m, n=4)
        def wing(l, i):
            if i: front(g, l, [fl(4.6, 'flat', 3.6, 3.7, .2, 1, None), *[fl(3.35, 'flat', 1.1, 2.2, .5, 3, 'm_sash', gap=1.45, bal=.5)] * 4], 3, m, t=.35, bands=.16); g.box(-.4, 17.9, -.4, l + .4, 18.3, .8, m); [g.box(l * (j + .5) / 3 - 2.4, 4.7, 0, l * (j + .5) / 3 - 2.2, 17.9, .55, m) for j in range(3)]; [g.box(l * (j + .5) / 3 + 2.2, 4.7, 0, l * (j + .5) / 3 + 2.4, 17.9, .55, m) for j in range(3)]
            else: g.quad((0, 0, 0), (l, 0, 0), (l, 18.1, 0), (0, 18.1, 0), m)
            if i:                                                                                    # its ground floor: glass in dark frames, armchairs and the desk behind it, shrubs in tubs beside the doors
                for j in range(3):
                    x0, x1 = l * (j + .5) / 3 - 1.8, l * (j + .5) / 3 + 1.8; g.quad((x0, .2, -.3), (x1, .2, -.3), (x1, 3.9, -.3), (x0, 3.9, -.3), 'h_lobby', uv=[[j / 3, 0], [(j + 1) / 3, 0], [(j + 1) / 3, 1], [j / 3, 1]])
                    for q in np.linspace(x0, x1, 5 if j == 1 else 4): g.box(q - .035, .2, -.29, q + .035, 3.9, -.2, 'w_frame')
                    [g.box(x0, y, -.29, x1, y + .07, -.2, 'w_frame') for y in ((.2, 2.75, 3.83) if j == 1 else (.2, .62, 3.0, 3.83))]
                    if j == 1: [g.box(l / 2 + s * .12 - .02, 1.0, -.2, l / 2 + s * .12 + .02, 1.5, -.15, 'p#c9b27a') for s in (-1, 1)]; [(g.box(l / 2 + s * 2.25 - .28, 0, .2, l / 2 + s * 2.25 + .28, .55, .76, 'p#3a3a3c'), g.ball(l / 2 + s * 2.25, .95, .48, .4, 'm_leaf', 8, 6, 1.25)) for s in (-1, 1)]
        around(W_, 0, wing, (0,)); g.extrude(W_, G + 18.0, G + 18.15, 'm_flat'); c = np.mean(W_, 0); [g.ball(c[0] + dx, G + 18.7, c[1] + dz, .8, 'm_leaf', 8, 6, .8) for dx, dz in ((4, -3), (6, -1.5), (7.5, 0), (3, 1))]
        a, b = facing(W_[0], W_[1], (3440, -1020))
        with on(g, a, b):                                                                            # the porch of iron and glass over its door
            l = length(a, b); fan = [(l / 2 + 3.4 * math.cos(t), 3.0 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; g.extrude(fan, 3.9, 3.98, 'm_paneg'); strip(g, np.array(fan), 3.55, 4.05, 'm_iron'); [g.tube([(l / 2 + x, 0, 2.6), (l / 2 + x, 3.6, 2.6)], .05, 'm_iron', n=6) for x in (-2.4, 2.4)]; [g.tube([(l / 2, 4.0, 0), (l / 2 + 3.3 * math.cos(t), 3.98, 2.95 * math.sin(t))], .03, 'm_iron', n=4) for t in np.linspace(.3, 2.84, 6)]; stop(g, [(0, .1), (l, .1)], .4)
    with times(g, None, '2010-12-31', 'before'):
        old = 'm_cream'
        def low(l, i):
            if i: front(g, l, [fl(4.2, 'flat', 2.8, 3.1, .2, 1, 's_shopw'), *[fl(3.4, 'flat', 1.3, 2.1, .7, 1, 'm_sash', trim=.06, bal=.5)] * 3], 4, old, t=.3, bands=.14); g.box(-.3, 14.3, -.4, l + .3, 14.6, .6, old); g.box(l / 2 - 2.6, 4.3, .1, l / 2 + 2.6, 5.0, .3, 'p#efe9da'); letters(g, l / 2 - 2.4, l / 2 + 2.4, 4.38, .55, 10, .32, 'l_row')
            else: g.quad((0, 0, 0), (l, 0, 0), (l, 14.4, 0), (0, 14.4, 0), old)
        around(W_, 0, low, (0,)); g.extrude(W_, G + 14.3, G + 14.45, 'm_flat')
        def back(l, seen): front(g, l, [fl(3.8, None), fl(3.4, 'flat', 1.4, 1.7, .9, 1, 'm_sash'), fl(3.4, 'flat', 1.4, 1.7, .9, 1, 'm_sash')], max(2, round(l / 3.8)), 'm_conc', t=.25, bands=.1)
        around(T, 0, back, (0, 1, 2, 3)); g.extrude(T, G + 10.5, G + 10.7, 'm_flat')
    with times(g, '2011-01-01', '2012-12-31', 'site'):                                               # going up behind green nets
        for R, h in ((T, 21.0), (W_, 15.0)):
            def net(l, seen): g.quad((0, 3.0, .6), (l, 3.0, .6), (l, h, .6), (0, h, .6), 'w_netg'); g.quad((0, 0, .7), (l, 0, .7), (l, 3.0, .7), (0, 3.0, .7), 'w_tin'); [g.box(0, y, .55, l, y + .05, .66, 'm_iron') for y in np.arange(3, h, 1.9)]; [g.box(-.2, y, -2.5, l + .2, y + .2, -.2, 'm_conc') for y in np.arange(3.4, h, 3.4)]
            around(R, 0, net, (0, 1, 2, 3))
    return g
# ── numbers 34 to 42 ──
K0 = np.array([3515.43, -915.94]); kk = np.array([3544.55 - 3515.43, -884.48 + 915.94]); kk /= np.hypot(*kk); nn = np.array([-kk[1], kk[0]]); FU = lambda u, v=5.05: K0 + kk * u + nn * v     # u southward along the kerb, v back from it
def houses():
    """number 34, cream, its windows under small gables, shops of the day at its foot; the passage beside it with a wooden loggia; number 40, pale ochre between white pilasters behind a green awning; two narrow ones"""
    g = Kit(lm=0); top = 43.8; A, B = FU(top), FU(-2.9); x = lambda u: top - u
    with on(g, A, B):
        def body(w, h, m, d=12.): g.box(0, 0, -d, w, h, -.42, m, skip='z'); g.box(-.02, h - .1, -d, w + .02, h, -.2, 'm_flat')
        with g.at(x(1.04), 0, 0):                                                                    # the narrow one before the row
            w = 3.94; m = 'w_villa'; wall(g, w, 4.2, [hole(w / 2, .05, w - .5, 3.2, 'flat')], .3, m, back=False); shop(g, .25, .05, w / 2, 3.25, 'gift', -.25); shop(g, w / 2, .05, w - .25, 3.25, 'photo', -.25); g.quad((-.1, 3.3, 1.9), (w + .1, 3.3, 1.9), (w + .1, 4.0, .05), (-.1, 4.0, .05), 'w_awn'); g.quad((w + .1, 3.28, 1.9), (-.1, 3.28, 1.9), (-.1, 3.98, .05), (w + .1, 3.98, .05), 'w_awn'); h = hole(w / 2, 1.5, 1.25, 1.9, 'flat')
            with g.at(0, 4.2, 0): wall(g, w, 5.6, [h], .3, m, back=False); leaves(g, h, 'w_shutd', -.12); g.box(w / 2 - .85, 1.3, 0, w / 2 + .85, 1.45, .3, m); [[g.box(a, y, 0, a + .5, y + .36, .1, m, skip='z') for y in np.arange(.2, 4.4, .46)] for a in (0, w - .5)]; g.box(-.05, 4.55, -.2, w + .05, 4.8, .45, m); balus(g, 0, w, 4.8, .8, -.1, m); g.lathe([(.1, 5.6), (.24, 5.75), (.26, 5.95), (.12, 6.1), (.04, 6.3)], m, 8)
            body(w, 8.9, m)
        with g.at(x(15.0), 0, 0):                                                                    # 34
            w = 13.96; m = 'w_ivory'; C = (1.84, 4.25, 8.2, 11.46); ws = (1.95, 1.95, 1.75, 1.15); H = [hole(c, 1.15 if i != 2 else .55, q, 2.55 if i != 2 else 3.15, 'low', 9) for i, (c, q) in enumerate(zip(C, ws))]
            wall(g, w, 4.45, [hole(4.35, .15, 8.1, 3.1, 'flat'), hole(11.0, .1, 3.9, 3.3, 'flat')], .35, m, back=False)
            with g.at(0, 4.45, 0):
                wall(g, w, 5.45, H, .4, m, fill='m_sash', deep=.3, back=False); [leaves(g, h, 'w_shutd', 0, 1.) for h in (H[3],)]
                for i, (c, q) in enumerate(zip(C, ws)):
                    [g.box(c + s * q * .36 - q * .13, 1.2 if i != 2 else .6, -.26, c + s * q * .36 + q * .13, 3.45, -.2, 'w_shutd') for s in (-1, 1)]; face(g, [(c - q / 2 - .5, 4.12), (c + q / 2 + .5, 4.12), (c, 4.62)], [], m, .16); g.box(c - q / 2 - .55, 4.0, 0, c + q / 2 + .55, 4.13, .3, m); [g.box(c + s * (q / 2 + .28) - .13, 3.35, 0, c + s * (q / 2 + .28) + .13, 4.0, .22, m, r=.05) for s in (-1, 1)]; g.box(c - .16, 3.62, 0, c + .16, 4.0, .2, m)
                    if i == 2: g.box(c - 1.35, .3, 0, c + 1.35, .5, .85, m); balus(g, c - 1.3, c + 1.3, .5, .8, .75, m)
                    else: g.box(c - q / 2 - .15, 1.0, 0, c + q / 2 + .15, 1.14, .3, m)
                    if i < 3: [g.ball(c + d, 1.38 if i != 2 else 1.42, .28 if i != 2 else .6, .2, 'm_leaf', 7, 5, 1.1) for d in (-.7, -.1, .55)]
                g.box(-.05, 4.95, -.2, w + .05, 5.15, .5, m); g.box(-.1, 5.15, -.3, w + .1, 5.4, .78, m); [g.box(q, 4.75, 0, q + .16, 4.95, .42, m) for q in np.arange(.2, w, .7)]; g.box(0, 5.4, -.6, w, 5.75, -.3, m)
            [g.box(a, 0, 0, a + .34, 4.45, .1, m) for a in (0, 8.6, w - .34)]
            with times(g, None, '2012-12-31', 'travel'): [shop(g, .35 + 2.03 * i, .15, 2.38 + 2.03 * i, 3.25, q, -.28) for i, q in enumerate(('tour', 'tour', 'silk', 'clock'))]; shop(g, 9.05, .1, 11.0, 3.4, 'gift', -.28); shop(g, 11.0, .1, 12.95, 3.4, 'photo', -.28); g.box(.3, 3.4, .02, 8.4, 4.2, .24, 'p#f2f2ee'); letters(g, .5, 8.2, 3.5, .6, 7, .26, 'l_row')
            with times(g, '2013-01-01', None, 'fashion'):
                BIG(g, .4, 8.35, .15, 2.9, -.3); [g.box(q - .06, .15, -.3, q + .06, 3.2, .06, 'p#5b5d60') for q in (.36, 3.05, 5.7, 8.38)]; g.box(.3, 2.9, -.05, 8.45, 3.3, .3, 'p#6a6c70'); g.box(.3, 3.3, 0, 8.45, 3.95, .16, 'p#54565a'); letters(g, 1.2, 7.6, 3.4, .46, 5, .18, 'l_row'); g.box(8.9, .1, -.2, 9.3, 3.9, .3, 'w_white'); g.box(12.7, .1, -.2, 13.1, 3.9, .3, 'w_white'); g.box(8.9, 3.3, -.2, 13.1, 4.35, .4, 'w_white'); g.box(9.3, 3.42, .38, 12.7, 4.22, .44, 'p#17161a'); letters(g, 9.5, 12.5, 3.55, .52, 6, .46, 'l_row'); BIG(g, 9.3, 12.7, .1, 3.3, -.25, every=3.5); g.box(1.9, 4.2, .02, 6.6, 5.0, .5, 'w_white'); letters(g, 2.1, 6.4, 4.32, .52, 7, .52, 'l_row')
                [(g.box(q, y, .02, q + .95, y + .75, .5, 'p#dddbd4'), g.quad((q + .12, y + .08, .51), (q + .75, y + .08, .51), (q + .75, y + .67, .51), (q + .12, y + .67, .51), 'm_dark')) for q, y in ((.4, 4.15), (.4, 4.95), (7.4, 4.2), (7.4, 5.0))]
            body(w, 9.6, m); stop(g, [(0, .1), (w, .1)], .4)
        with g.at(x(17.8), 0, 0):                                                                    # the passage, a loggia of wood over it
            w = 2.8; m = 'w_villa'; wall(g, w, 4.2, [hole(w / 2, 0, 2.2, 3.5, 'low', 9)], .35, m, back=False); g.box(.3, 0, -11, .34, 3.6, -.3, m); g.box(w - .34, 0, -11, w - .3, 3.6, -.3, m); g.box(.3, 3.55, -11, w - .3, 3.6, -.3, 'm_grey'); g.quad((.3, 0, -11), (w - .3, 0, -11), (w - .3, 3.6, -11), (.3, 3.6, -11), 'm_dark')
            g.box(0, 4.2, -2.2, w, 4.45, .55, 'm_wood'); g.quad((0, 4.45, -2.1), (w, 4.45, -2.1), (w, 7.4, -2.1), (0, 7.4, -2.1), 'm_plank'); [g.box(q - .06, 4.45, .4, q + .06, 7.3, .52, 'm_wood') for q in (.08, w - .08)]; [g.box(q, 4.5, .42, q + .05, 5.4, .5, 'm_wood') for q in np.arange(.2, w - .1, .17)]; g.box(0, 5.38, .38, w, 5.48, .56, 'm_wood'); g.quad((-.1, 7.2, .9), (w + .1, 7.2, .9), (w + .1, 7.9, -1.6), (-.1, 7.9, -1.6), 'm_ngoi'); [g.ball(q, 5.6, .5, .26, 'm_leaf', 7, 5) for q in (.5, 1.2, 1.9, 2.4)]
            with g.at(0, 7.6, -2.0): wall(g, w, 2.6, [hole(w / 2, .5, 1.5, 1.6, 'flat')], .2, 'w_white', fill='m_sash', deep=.1, back=False)
            g.box(0, 3.6, -11, w, 10.1, -2.25, 'w_white', skip='z')
        with g.at(x(35.25), 0, 0):                                                                   # 40
            w = 17.45; m = 'w_butter'; wt = 'w_white'; C = [w - (u - 17.8) for u in (33.4, 28.95, 24.7, 20.1)]; H = [hole(c, 1.35, 1.75, 2.5, 'low', 9) for c in C]; wall(g, w, 4.2, [hole(w * (i + .5) / 5, .12, 2.75, 3.1, 'flat') for i in range(5)], .4, wt, back=False)
            with g.at(0, 4.2, 0):
                wall(g, w, 5.0, H, .4, m, back=False); [leaves(g, h, 'w_shutd', -.18) for h in H]
                for c in C: balus(g, c - .95, c + .95, .72, .62, .14, wt); g.box(c - 1.12, 3.9, 0, c + 1.12, 4.02, .14, m); g.box(c - .16, 3.75, 0, c + .16, 4.1, .16, m); [g.box(c + s * 1.02 - .13, 1.35, 0, c + s * 1.02 + .13, 3.6, .07, m, skip='z') for s in (-1, 1)]
                for q in [0.35] + [(a + b) / 2 for a, b in zip(C, C[1:])] + [w - .35]: [(g.box(q + s * .3 - .15, .3, 0, q + s * .3 + .15, 4.2, .12, wt, skip='zy'), g.box(q + s * .3 - .2, 4.02, 0, q + s * .3 + .2, 4.22, .18, wt)) for s in ((-1, 1) if .5 < q < w - .5 else (0,))]
                g.box(-.05, 4.3, -.2, w + .05, 4.5, .4, m); g.box(-.05, 4.5, -.3, w + .05, 4.7, .62, m); dentils(g, 0, w, 4.14, m, .5); g.box(0, 4.7, -.4, w, 5.2, -.1, m)
            g.quad((-.2, 3.45, 2.1), (w + 2.6, 3.45, 2.1), (w + 2.6, 4.25, .05), (-.2, 4.25, .05), 'w_awn'); g.quad((w + 2.6, 3.43, 2.1), (-.2, 3.43, 2.1), (-.2, 4.23, .05), (w + 2.6, 4.23, .05), 'w_awn'); g.quad((-.2, 3.2, 2.11), (w + 2.6, 3.2, 2.11), (w + 2.6, 3.47, 2.11), (-.2, 3.47, 2.11), 'w_awn'); [g.tube([(q, 2.6, .05), (q, 3.3, 1.2), (q, 3.5, 2.0)], .03, 'm_iron', n=4) for q in np.linspace(0, w, 6)]
            with times(g, None, '2010-12-31', 'shops'): [shop(g, w * (i + .5) / 5 - 1.37, .12, w * (i + .5) / 5 + 1.37, 3.22, q, -.3) for i, q in enumerate(('gift', 'silk', 'photo', 'suit', 'clock'))]
            with times(g, '2011-01-01', None, 'coffee'): [BIG(g, w * (i + .5) / 5 - 1.37, w * (i + .5) / 5 + 1.37, .12, 2.75, -.3, 'w_inside', 9.) for i in range(5)]; g.box(0, 2.72, .02, w, 3.28, .2, 'm_dark'); letters(g, 2.0, 6.4, 2.78, .44, 4, .22, 'l_row'); letters(g, 11.0, 15.4, 2.78, .44, 4, .22, 'l_row'); [(g.box(q - .2, 0, .5, q + .2, .5, .9, 'p#3a3a3c'), g.ball(q, .85, .7, .34, 'm_leaf', 7, 5, 1.2)) for q in np.linspace(.4, w - .4, 6)]
            [g.box(q - .04, 9.4, -.7, q + .04, 11.2, -.62, 'm_iron') for q in np.linspace(8.6, 14.6, 5)]; letters(g, 8.4, 14.8, 9.7, 1.1, 8, -.58, 'l_row'); [(g.tube([(q, 9.3, -.6), (q, 12.0, -.6)], .025, 'm_white', n=4), g.quad((q, 11.2, -.6), (q + .9, 11.1, -.5), (q + .9, 11.7, -.5), (q, 11.8, -.6), 'p#c8181e', two=True)) for q in (8.0, 15.4)]; body(w, 9.0, m); stop(g, [(0, .1), (w, .1)], .4)
        with g.at(x(38.24), 0, 0):                                                                   # 42
            w = 2.99; m = 'w_white'; shop(g, .15, .05, w - .15, 3.3, 'shoe', -.2); [g.box(a, 0, -.3, a + .15, 3.4, .05, m) for a in (0, w - .15)]
            for f, y in enumerate((3.4, 6.6, 9.6)):
                with g.at(0, y, 0 if f < 2 else -1.0): wall(g, w, 3.1 if f < 2 else 2.5, [hole(w / 2, .15 if f < 2 else .5, 1.9, 2.3 if f < 2 else 1.7, 'flat')], .3, m if f < 2 else 'p#7fc4b4', fill='w_shutt', deep=.18, back=False); f < 2 and (g.box(-.02, -.12, 0, w + .02, .06, .95, m), balus(g, .02, w - .02, .06, .82, .85, m))
            g.box(-.05, 9.4, -.6, w + .05, 9.6, .5, m); body(w, 9.5, m); g.box(0, 9.5, -8, w, 12.1, -1.3, m, skip='z')
        with g.at(x(43.8), 0, 0):                                                                    # the last before the newspaper's
            w = 5.56; m = 'w_ivory'; wall(g, w, 4.0, [hole(w / 2, .05, w - .7, 3.0, 'flat')], .35, m, back=False); shop(g, .35, .05, w / 2, 3.05, 'suit', -.28); shop(g, w / 2, .05, w - .35, 3.05, 'silk', -.28); g.quad((.1, 3.0, 1.5), (w - .1, 3.0, 1.5), (w - .1, 3.75, .05), (.1, 3.75, .05), 'w_awnred'); g.quad((w - .1, 2.98, 1.5), (.1, 2.98, 1.5), (.1, 3.73, .05), (w - .1, 3.73, .05), 'w_awnred')
            with g.at(0, 4.0, 0): H = [hole(w / 2 + d, 1.0, .95, 2.0, 'flat') for d in (-1.1, 0, 1.1)]; wall(g, w, 4.6, H, .35, m, back=False); [leaves(g, h, 'w_shutt', -.16) for h in H]; g.box(w / 2 - 1.8, .82, 0, w / 2 + 1.8, .96, .24, m); g.box(-.05, 4.3, -.2, w + .05, 4.6, .5, m); g.box(0, 4.6, -.3, w, 5.2, 0, m)
            with g.at(0, 9.1, -3.4): wall(g, w, 2.8, [hole(w * (i + .5) / 3, .6, 1.0, 1.6, 'flat') for i in range(3)], .25, m, fill='m_sash', deep=.12, back=False)
            body(w, 8.6, m); g.box(0, 8.6, -11, w, 11.8, -3.7, m, skip='z'); stop(g, [(0, .1), (w, .1)], .4)
        stop(g, [(x(1.04), .1), (x(-2.9), .1)], .4)
    return g
# ── the corner of Phố Tràng Thi ──
PR = [(3583.3, -834.9), (3597.8, -818.1), (3594.4, -807.3), (3570.9, -803.2), (3569.6, -811.2), (3587.1, -814.3), (3588.1, -817.4), (3577.3, -829.8)]
def police():
    """the police house at the corner, built by the French: two square towers under slate, each with an oval window, a gate with an iron porch between them, a round lantern with a red cone behind; two wings of two storeys, rough stone set in their walls"""
    g = Kit(lm=0); m = 'w_butter'; t_ = 'w_pale'; C1, C0 = np.array(PR[2]), np.array(PR[1]); L = length(C1, C0); tw = 3.6; sh = 'w_shutt'
    def tower_face(g, w, big=True):
        """one side of a tower"""
        g.box(0, 0, 0, w, .32, .12, 'p#7a3226'); lo = hole(w / 2, 1.55, 1.75, 1.95, 'low', 9); hi = hole(w / 2, .75, 1.6, 2.05, 'flat')
        wall(g, w, 4.2, [lo], .35, m, back=False); leaves(g, lo, sh, -.16); [g.box(w / 2 + d - .05, 1.55, -.16, w / 2 + d + .05, 3.3, -.06, 'p#e9efe6') for d in (-.42, .42)]; balus(g, w / 2 - 1.0, w / 2 + 1.0, 1.05, .5, .1, t_); g.box(w / 2 - 1.05, 3.62, 0, w / 2 + 1.05, 3.74, .16, t_)
        with g.at(0, 4.2, 0): wall(g, w, 4.2, [hi], .35, m, back=False); leaves(g, hi, sh, -.16); [g.box(w / 2 + d - .05, .75, -.16, w / 2 + d + .05, 2.8, -.06, 'p#e9efe6') for d in (-.4, .4)]; g.box(w / 2 - 1.15, -.12, 0, w / 2 + 1.15, .06, .5, t_); balus(g, w / 2 - 1.1, w / 2 + 1.1, .06, .66, .42, t_); [g.box(w / 2 + s * .95 - .13, -.62, 0, w / 2 + s * .95 + .13, -.12, .42, t_, r=.05) for s in (-1, 1)]; g.box(w / 2 - .95, 2.86, 0, w / 2 + .95, 2.98, .12, t_); g.box(.35, 3.15, 0, w - .35, 3.7, .06, t_); [g.ball(q, 3.42, .06, .13, 'p#c9d6c4', 6, 4, .8) for q in np.arange(.6, w - .4, .34)]
        [[g.box(a, y, 0, a + .42, y + .36, .09, t_, skip='z') for y in np.arange(.5, 8., .46)] for a in (0, w - .42)]; g.box(-.12, 8.05, -.2, w + .12, 8.25, .3, t_); g.box(-.25, 8.25, -.3, w + .25, 8.45, .46, t_); balus(g, 0, w, 8.45, .62, -.02, t_)
    def tower(ring):
        for a, b, l in edges(ring):
            with on(g, a, b): tower_face(g, l)
        g.extrude(ring, G + 8.3, G + 8.5, 'm_flat'); q = np.mean(ring, 0); mansard(g, [tuple(q + (np.array(p) - q) * .82) for p in ring], G + 8.6, 2.2, .62); R = [tuple(q + (np.array(p) - q) * .82) for p in ring]
        for a, b, l in edges(R):
            with on(g, a, b, G): g.tube([(l / 2 + .34 * math.cos(t), 9.75 + .34 * math.sin(t), -.12) for t in np.linspace(0, 2 * math.pi, 13)], .07, t_, n=5); g.quad((l / 2 - .28, 9.47, -.1), (l / 2 + .28, 9.47, -.1), (l / 2 + .28, 10.03, -.1), (l / 2 - .28, 10.03, -.1), 'm_dark'); g.box(l / 2 - .4, 9.2, -.7, l / 2 + .4, 10.2, -.14, 'm_slate')
    d = (C0 - C1) / L; back = -np.array([-d[1], d[0]]); sg = 1 if back @ (np.array([3580., -815]) - C1) > 0 else -1; back = back * sg; P = lambda x, z: tuple(C1 + d * x - back * z)      # x along the corner's front from the south, z out of it
    tower([P(0, .25), P(tw, .25), P(tw, -tw), P(0, -tw)]); tower([P(L - tw, .25), P(L, .25), P(L, -tw), P(L - tw, -tw)])
    with on(g, C1, C0):
        w = L - 2 * tw
        with g.at(tw, 0, 0):
            wall(g, w, 6.2, [hole(w / 2, 0, 3.0, 3.45, 'flat')], .5, m, back=False, outline=[(0, 0), (w, 0), (w, 6.2), (w / 2, 6.95), (0, 6.2)]); g.tube([(-.05, 6.22, .12), (w / 2, 6.98, .12), (w + .05, 6.22, .12)], .13, t_, n=4); g.cyl((w / 2, 6.35, .02), (w / 2, 6.35, .12), .34, 'p#8a2a20', n=16); fit(g, [(w / 2 + r_ * math.sin(a), 6.35 + r_ * math.cos(a)) for i in range(10) for a, r_ in [(i * math.pi / 5, .24 if i % 2 == 0 else .1)]][::-1], 'p#f0cf30', .13)
            g.quad((-.3, 3.75, 2.0), (w + .3, 3.75, 2.0), (w + .3, 4.25, .05), (-.3, 4.25, .05), 'w_awn'); g.quad((w + .3, 3.72, 2.0), (-.3, 3.72, 2.0), (-.3, 4.22, .05), (w + .3, 4.22, .05), 'w_awn'); g.quad((-.3, 3.45, 2.01), (w + .3, 3.45, 2.01), (w + .3, 3.78, 2.01), (-.3, 3.78, 2.01), 'm_railg'); [g.box(q - .12, 0, .35, q + .12, 3.5, .6, 'm_green') for q in (.18, w - .18)]; [g.quad((a, .05, .3), (b, .05, .3), (b, 2.6, .3), (a, 2.6, .3), 'm_railg') for a, b in ((-.5, .5), (w - .5, w + .5))]
            g.box(.5, 0, -8, .55, 3.5, -.5, m); g.box(w - .55, 0, -8, w - .5, 3.5, -.5, m); g.box(.5, 3.45, -8, w - .5, 3.55, -.4, m); g.quad((.5, 0, -8), (w - .5, 0, -8), (w - .5, 3.5, -8), (.5, 3.5, -8), 'w_dark'); g.box(-.6, 1.6, .28, -.1, 2.1, .34, 'p#b8201c')
            with times(g, '2014-09-20', '2014-10-15', 'banner'): g.box(-.1, 4.75, .06, w + .1, 5.45, .12, 'p#c81e1c'); letters(g, .05, w - .05, 4.85, .5, 9, .14, 'l_row')
        with g.at(L / 2, 0, -3.2):                                                                  # the lantern
            g.lathe([(1.5, 5.8), (1.5, 7.05), (1.62, 7.12), (1.42, 7.25), (1.42, 8.75), (1.6, 8.85), (1.66, 9.0)], m, 16); [fit_round(g, 1.44, a) for a in np.arange(8) * math.pi / 4]; g.lathe([(1.72, 8.98), (1.2, 9.7), (.5, 10.6), (.06, 11.0)], 'p#a8342c', 16); g.tube([(0, 10.9, 0), (0, 13.0, 0)], .035, 'm_white', n=5); g.quad((0, 11.8, 0), (1.25, 11.65, .12), (1.25, 12.5, .12), (0, 12.65, 0), 'm_flag'); g.quad((1.25, 11.65, .11), (0, 11.8, -.01), (0, 12.65, -.01), (1.25, 12.5, .11), 'm_flag')
        stop(g, [(0, .3), (tw + .3, .3)], .5); stop(g, [(L - tw - .3, .3), (L, .3)], .5); stop(g, [(tw, -.6), (L - tw, -.6)], .5)
    for p, q, o in ((PR[1], PR[0], (3610, -835)), (PR[2], PR[3], (3585, -790))):                     # the wings along the two streets
        a, b = facing(p, q, o); l = length(a, b); flip = np.hypot(*(a - np.array(p))) > 1; X = (lambda u, v: (l - v, l - u)) if flip else (lambda u, v: (u, v)); x0, x1 = X(tw + .1, l)
        with on(g, a, b), g.at(x0, 0, 0):
            w = x1 - x0; n = round(w / 3.1); k = w / n; lo = [hole(k * (i + .5), 1.45, 1.25, 2.1, 'low', 9) for i in range(n)]; hi = [hole(k * (i + .5), .8, 1.15, 2.0, 'flat') for i in range(n)]; g.box(0, 0, 0, w, .32, .1, 'p#7a3226'); wall(g, w, 4.2, lo, .35, m, back=False); [leaves(g, h, sh, -.16) for h in lo]
            for i in range(n):                                                                        # rough stones set in the plaster between the windows
                [g.quad((k * i + e + .02, .55, .02), (k * i + f_ - .02, .55, .02), (k * i + f_ - .02, 3.9, .02), (k * i + e + .02, 3.9, .02), 'w_rubble') for e, f_ in ((.0, k / 2 - .85), (k / 2 + .85, k))]; c = k * (i + .5); [g.box(c + s * .74 - .1, 1.4, 0, c + s * .74 + .1, 3.5, .08, t_, skip='z') for s in (-1, 1)]; g.box(c - .9, 1.28, 0, c + .9, 1.42, .18, t_); g.box(c - .9, 3.62, 0, c + .9, 3.74, .14, t_)
            g.box(0, 4.05, 0, w, 4.25, .16, t_)
            with g.at(0, 4.2, 0): wall(g, w, 3.7, hi, .35, m, back=False); [leaves(g, h, sh, -.16) for h in hi]; [(g.box(k * (i + .5) - .8, .62, 0, k * (i + .5) + .8, .76, .2, t_), g.box(k * (i + .5) - .8, 2.86, 0, k * (i + .5) + .8, 2.98, .14, t_)) for i in range(n)]; g.box(0, 3.4, -.2, w, 3.62, .34, t_); g.box(0, 3.62, -.3, w, 3.75, .46, t_); g.box(0, 3.75, -.35, w, 4.15, -.08, m)
            g.box(0, 0, -7.4, w, 7.9, -.42, m, skip='z'); g.box(0, 7.85, -7.4, w, 7.95, -.2, 'm_flat'); stop(g, [(0, .1), (w, .1)], .5)
    return g
def fit_round(g, r, a):
    """an arched light in a round wall"""
    X = [(r + .02) * math.cos(a + s * .22) for s in (-1, 1)]; Z = [(r + .02) * math.sin(a + s * .22) for s in (-1, 1)]; g.quad((X[1], 7.35, Z[1]), (X[0], 7.35, Z[0]), (X[0], 8.6, Z[0]), (X[1], 8.6, Z[1]), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
M.update(h_lobby=dict(map='h_lobby', color='#ffffff', tile=[1, 1], clamp=True, rough=.3, emi=(1.0, .82, .56), flood=True), w_frame=dict(color='#2e2a26', rough=.5))
M.update(w_rubble=dict(map='stoneset', color='#ffffff', tile=[1.6, 1.6], rough=.95))
ALL = dict(day_18_32=(rows, 5.), khach_san_hang_trong=(hotel, 9.), day_34_42=(houses, 2.4), so_2_trang_thi=(police, 4.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
