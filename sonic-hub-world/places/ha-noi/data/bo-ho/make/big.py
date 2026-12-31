"""The large houses round the lake: the post office and its clock, Tràng Tiền Plaza (before 2000 the old department store), the opera at the end of Tràng Tiền, the garden with the statue, the city hall,
Thuỷ Tạ, the monument on the square before Hàng Dầu, đền Bà Kiệu, the water puppets, the clock of flowers. Outlines from the map, storeys and their order from pictures, measures by eye: EVIDENCE.md"""
from arch import *; from square import times
Y = G + .13
def post():
    """bưu điện: five storeys of concrete from 1976-78, a pierced screen in the middle, the clock over all; and the low house with the rounded corner beside it"""
    g = Kit(lm=0); R = [(3749.9, -1004.6), (3767.4, -1010.8), (3794.7, -933.0), (3777.3, -927.3)]; p, q = R[0], R[3]
    with on(g, p, q):
        L = float(np.hypot(q[0] - p[0], q[1] - p[1])); m = 18.; w = (L - m) / 2; D = 18.4
        wing = [fl(4.8, 'flat', 3.0, 3.3, .1, 1, 's_shopw'), fl(3.7, 'flat', 2.7, 2.2, .8), fl(3.7, 'flat', 2.7, 2.2, .8), fl(3.7, 'flat', 2.7, 2.2, .8), fl(3.5, 'flat', 2.7, 1.9, .8)]
        for x0 in (0, w + m):
            with g.at(x0, 0, 0): top = front(g, w, wing, 8, 'm_conc', t=.7, pil=.0, bands=.25); [g.box(max(x - .28, 0), 4.8, 0, min(x + .28, w), top, .75, 'm_conc', skip='zy') for x in np.linspace(0, w, 9)]; g.box(-.2, top, -D, w + .2, top + .45, 1.3, 'm_conc'); g.box(-.2, 4.5, 0, w + .2, 4.85, 1.5, 'm_conc')
        with g.at(w, 0, .9):
            g.quad((0, 5.6, 0), (m, 5.6, 0), (m, top - .1, 0), (0, top - .1, 0), 'm_latt'); g.box(0, top - .1, -1, m, top + .6, .3, 'm_conc'); g.box(0, 5.0, -1, m, 5.6, 2.8, 'm_conc'); [g.box(x - .3, 0, 1.9, x + .3, 5.0, 2.5, 'm_conc') for x in np.linspace(.4, m - .4, 5)]; [shop(g, 1 + i * 4, .1, 4.8 + i * 4, 3.9, k, -.7) for i, k in enumerate(('book', 'bank', 'bank', 'photo'))]; g.box(0, 0, -1, m, .5, 2.9, 'm_stone'); [g.box(x - .35, 5.6, 0, x + .35, top, .35, 'm_conc', skip='z') for x in (.35, 6.0, 12.0, m - .35)]
        g.box(0, 0, -D, L, top, -.75, 'm_conc', skip='y')
        board(g, L / 2 - 14, top + 1.1, L / 2 + 14, top + 3.7, 'l_big', row(0, 10, .02, .98), .5); g.box(L / 2 - 14.4, top + .9, .1, L / 2 + 14.4, top + 4.0, .42, 'm_white'); [g.box(x - .1, top, -.8, x + .1, top + 3.8, -.6, 'm_iron') for x in np.linspace(L / 2 - 13, L / 2 + 13, 6)]
        with g.at(L / 2, top, -6.5, ry=0):                                                            # the clock, on its shaft
            g.box(-1.6, 0, -1.6, 1.6, 6.2, 1.6, 'm_conc'); [g.box(x - .3, 0, z - .3, x + .3, 6.4, z + .3, 'm_conc') for x in (-1.7, 1.7) for z in (-1.7, 1.7)]; g.box(-2.3, 6.2, -2.3, 2.3, 6.6, 2.3, 'm_conc'); g.box(-2.1, 6.6, -2.1, 2.1, 10.9, 2.1, 'm_conc'); g.box(-2.5, 10.9, -2.5, 2.5, 11.3, 2.5, 'm_conc'); g.lathe([(2.6, 11.3), (.4, 12.3), (.05, 12.4)], 'm_conc', 4); g.cyl((0, 12.2, 0), (0, 17.5, 0), .07, 'm_iron', n=5)
            for i in range(4):
                with g.at(0, 8.75, 0, ry=90 * i):
                    g.picture((-1.85, -1.85, 2.12), (1.85, -1.85, 2.12), (1.85, 1.85, 2.12), (-1.85, 1.85, 2.12), 'm_clock')
                    for nm, l_, w_, d_ in (('hour', .95, .1, .05), ('minute', 1.42, .07, .08)):
                        ax = g.X[-1][:3, :3] @ np.array([0, 0, 1.])
                        with g.moving(f'post {nm} {i}', 0, 0, 2.12 + d_, kind=nm, axis=[round(float(v), 4) for v in ax]): g.box(-w_, -.25, 2.12 + d_, w_, l_, 2.15 + d_, 'm_dark')
    # the low white house at the corner of Đinh Lễ: slim round columns before a glazed bow
    P = [(3777.3, -927.3), (3783.8, -913.4), (3786.4, -911.2), (3790.4, -910.6), (3824.8, -915.3), (3823.7, -924.0), (3798.6, -920.8), (3792.1, -925.6), (3790.0, -931.4)]
    for a, b, l in edges(P):
        if l < 6 or max(a[1], b[1]) < -923: 
            with on(g, a, b): g.quad((0, 0, 0), (l, 0, 0), (l, 10.4, 0), (0, 10.4, 0), 'm_conc'); continue
        with on(g, a, b): n = max(1, round(l / 4.2)); front(g, l, [fl(4.6, 'flat', 2.8, 3.3, .1, 1, 's_shopw'), fl(5.4, 'flat', 1.9, 3.6, .7, 1, 'm_sash')], n, 'm_conc'); g.box(-.1, 10.0, -.4, l + .1, 10.5, .5, 'm_conc')
    g.extrude(P, Y + 10.2, Y + 10.4, 'm_flat')
    c = np.array([3789.6, -917.6])
    with g.at(c[0], Y, c[1]):
        a = np.radians(np.linspace(100, 205, 9)); pts = [(7.6 * math.cos(t), 7.6 * math.sin(t)) for t in a]; [column(g, x, z, .6, 10.6, .3, 'm_white', 10) for x, z in pts]; g.lathe([(8.2, 10.6), (8.3, 11.5), (7.6, 11.5)], 'm_conc', 30, sharp=(1,)); strip(g, np.array([(6.9 * math.cos(t), 6.9 * math.sin(t)) for t in a][::-1]), .6, 10.6, 'm_latt'); g.lathe([(9.4, 0), (9.3, .2), (8.9, .2), (8.8, .4), (8.4, .4), (8.3, .6), (.05, .6)], 'm_stone', 30)
    return g
PZ = [(3818.5, -825.1), (3836.9, -829.5), (3849.5, -780.1), (3854.4, -772.0), (3867.6, -717.4), (3844.6, -712.6), (3833.0, -719.4), (3821.5, -759.4), (3808.5, -808.4)]
def plaza():
    g = Kit(lm=0)
    def body(wall_, stone, open_=True, hoard=False, lights=False):
        for a, b, l in edges(PZ):
            mid = (a + b) / 2; street = mid[0] < 3840 or mid[1] < -826 or mid[1] > -720
            with on(g, a, b):
                if not street: g.quad((0, 0, 0), (l, 0, 0), (l, 19, 0), (0, 19, 0), wall_); continue
                corner = 18 < l < 21 and mid[0] < 3816; n = max(2, round(l / 4.1))
                if corner:                                                                       # the corner before the crossing: wide green panes between tall pilasters, an arch on top
                    front(g, l, [fl(5.3, 'flat', 3.4, 4.2, .1, 1, 's_shopw'), fl(4.1, 'flat', 3.9, 2.9, .7, 1, 'm_paneg'), fl(3.9, 'flat', 3.9, 2.8, .6, 1, 'm_paneg'), fl(4.4, 'flat', 3.9, 2.9, .6, 1, 'm_paneg')], 4, wall_, pil=.4); [g.box(x - .45, 5.6, 0, x + .45, 17.7, .75, wall_, skip='z') for x in (.5, l - .5)]
                    g.box(-.4, 17.6, -.5, l + .4, 18.5, 1.0, wall_)
                    with g.at(l / 2 - 5.6, 18.5, -1.6): wall(g, 11.2, 6.2, [hole(5.6, .8, 6.6, 2.6, 'flat')], .5, wall_, fill='m_paneg', deep=.3, outline=[(0, 0), (11.2, 0), (11.2, 4.4)] + [(5.6 + 5.6 * math.cos(t), 4.4 + 1.8 * math.sin(t)) for t in np.linspace(0, math.pi, 13)][1:-1] + [(0, 4.4)]); g.box(0, 0, -5, 11.2, 4.4, -.5, wall_, skip='Z'); board(g, 1.6, 4.0, 9.6, 5.3, 'l_big', row(2, 10), .05)
                else:
                    W_ = lambda h: fl(h, 'flat', 1.55, 2.0, .95, 1, 'm_paneg'); front(g, l, [fl(5.3, 'round', 2.5, 4.2, .1, 1, 's_shopw'), W_(3.9), W_(3.9), W_(4.6)], n, wall_, t=.4); g.box(-.3, 17.6, -.5, l + .3, 18.3, .9, wall_); g.box(-.1, 18.3, -.3, l + .1, 19.2, .1, wall_); [g.box(x - .3, 18.3, -.4, x + .3, 19.5, .2, wall_) for x in np.linspace(.3, l - .3, n // 3 + 1)]
                g.quad((0, 0, .06), (l, 0, .06), (l, .9, .06), (0, .9, .06), stone); [g.box(l * j / n - .5 if j else 0, .0, .02, l * j / n + .5, 5.2, .1, stone, skip='z') for j in range(n + 1)]
                g.box(-2.2, 5.35, 0, l + 2.2, 6.1, 3.7, wall_, skip='z'); g.box(-2.3, 6.1, 0, l + 2.3, 6.3, 3.9, wall_, skip='z'); [board(g, x - 1.2, 4.3, x + 1.2, 5.1, 'm_boardd', (0, 0, 1, 1), 3.4) for x in np.linspace(3, l - 3, max(2, int(l / 9)))]
                if lights: g.quad((0, 6.32, 3.2), (l, 6.32, 3.2), (l, 6.5, 3.2), (0, 6.5, 3.2), 'm_glow'); g.quad((0, 5.33, 3.4), (0, 5.33, .4), (l, 5.33, .4), (l, 5.33, 3.4), 'm_glows')
                if hoard: g.quad((-1, 0, 3.8), (l + 1, 0, 3.8), (l + 1, 5.2, 3.8), (-1, 5.2, 3.8), 'm_red')
        g.extrude(PZ, Y + 18.2, Y + 18.4, 'm_flat')
        P = np.array(PZ); c = P.mean(0); mansard(g, [tuple(c + (p - c) * .82) for p in P], Y + 18.4, 3.0, 2.6)
    with times(g, '2002-01-01', '2011-04-15', 'plaza'): body('m_newwhite', 'm_ashlar')
    with times(g, '2011-04-16', '2013-04-05', 'plaza'): body('m_beige', 'm_ashlar', hoard=True)
    with times(g, '2013-04-06', None, 'plaza'): body('m_beige', 'm_ashlar', lights=True)
    with times(g, None, '2001-12-31', 'store'):                                                  # the old department store, as far as pictures show it: four plain storeys, long bands of window
        for a, b, l in edges(PZ):
            with on(g, a, b): n = max(1, round(l / 4.6)); front(g, l, [fl(4.6, 'flat', 3.6, 3.5, .1, 1, 's_shopw'), *[fl(3.5, 'flat', 3.7, 1.7, .9, 1, 'm_sash')] * 3], n, 'm_ochre', bands=.3); g.box(-.2, 15.0, -.4, l + .2, 15.5, .6, 'm_ochre'); g.box(-.4, 4.5, 0, l + .4, 4.75, 1.8, 'm_ochre', skip='z'); 18 < l < 21 and (a[0] + b[0]) / 2 < 3816 and board(g, 2.2, 15.5, l - 2.2, 17.2, 'l_big', row(1, 10), .2)
        g.extrude(PZ, Y + 15.0, Y + 15.2, 'm_flat')
    return g
def opera():
    """nhà hát Lớn, looking down Tràng Tiền: a loggia of seven bays over the steps, two side pavilions under slate domes, the great roof behind"""
    g = Kit(lm=0); p, q = (4239.0, -934.0), (4245.8, -900.5); L = float(np.hypot(q[0] - p[0], q[1] - p[1]))
    with on(g, p, q, G + .0):
        s = 5.6; m = L - 2 * s; W = 'm_beige'; Yl = 'm_ochre'
        for k in range(12): g.box(2.6, 0, 0, L - 2.6, 2.2 - k * .183, 1.2 + k * .42, 'm_stone', skip='yz')
        with g.at(s, 2.2, 0): wall(g, m, 5.0, [hole(m * (j + .5) / 7, 0, 1.9, 3.7, 'round') for j in range(7)], .8, Yl, fill='m_sash', deep=.6); g.box(-.1, 4.5, 0, m + .1, 5.1, .5, W, skip='z')
        with g.at(s, 7.3, -3.2): wall(g, m, 8.2, [hole(m * (j + .5) / 7, .2, 1.8, 5.2, 'round') for j in range(7)], .5, Yl, fill='m_sash', deep=.3, back=False)
        g.box(s, 7.2, -3.2, L - s, 7.35, .5, W); [g.box(x, 7.3, -3.2, x + .3, 15.5, 0, W) for x in (s, L - s - .3)]; [column(g, s + m * j / 7, .15, 7.35, 14.6, .42, W) for j in range(8)]; strip(g, np.array([(s, .3), (L - s, .3)]), 7.35, 8.4, 'm_balw'); g.box(s - .1, 14.6, -3.2, L - s + .1, 16.2, .6, W); board(g, L / 2 - 3.6, 14.9, L / 2 + 3.6, 15.8, 'l_big', row(3, 10), .64)
        for x0 in (0, L - s):
            with g.at(x0, 0, .7): front(g, s, [fl(7.2, 'flat', 1.5, 2.6, 2.9, 1, 'm_sash', trim=.12), fl(8.9, 'flat', 1.5, 3.8, 1.2, 1, 'm_sash', trim=.16)], 1, Yl, t=.5); [g.box(x - .35, 2.2, 0, x + .35, 14.6, .3, W, skip='z') for x in (.4, s - .4)]; g.box(-.3, 6.9, 0, s + .3, 7.4, .5, W, skip='z'); g.box(-.4, 14.6, -4, s + .4, 16.2, .7, W)
            dx, turn = (0, -90) if x0 == 0 else (s, 90)
            with g.at(x0 + dx, 0, .7 if turn > 0 else -5.3, ry=turn): front(g, 6.0, [fl(7.2, 'flat', 1.4, 2.6, 2.9), fl(8.9, 'flat', 1.4, 3.8, 1.2)], 2, Yl, t=.4)
            g.box(x0 - .1, 16.2, -5.6, x0 + s + .1, 18.6, .9, W); g.box(x0 - .35, 18.6, -5.9, x0 + s + .35, 19.0, 1.2, W); dome(g, x0 + s / 2, 19.0, -2.4, 3.1, 4.6, 'm_slate', 8); [g.quad((x0 + s / 2 - .5, 19.3, .75), (x0 + s / 2 + .5, 19.3, .75), (x0 + s / 2 + .5, 20.9, .6), (x0 + s / 2 - .5, 20.9, .6), 'm_sash')]
        g.box(s, 16.2, -4, L - s, 17.6, .2, W); strip(g, np.array([(s, .25), (L - s, .25)]), 17.6, 18.6, 'm_balw'); D = 76
        for z0, z1, x0, x1, h in ((-46, -5.2, 1.5, L - 1.5, 17.6), (-D, -46, 4, L - 4, 21.0)):
            g.box(x0, 0, z0, x1, h, z1, Yl, skip='y'); [g.quad((x, 8.2, z + .75), (x, 8.2, z - .75), (x, 12.4, z - .75), (x, 12.4, z + .75), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for x, z in ((x1 + .04, z) for z in np.arange(z0 + 3, z1 - 2, 4.6))]; [g.quad((x, 8.2, z - .75), (x, 8.2, z + .75), (x, 12.4, z + .75), (x, 12.4, z - .75), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for x, z in ((x0 - .04, z) for z in np.arange(z0 + 3, z1 - 2, 4.6))]; g.box(x0 - .4, h - .6, z0 - .4, x1 + .4, h, z1 + .2, W)
        with g.at(L / 2, 17.6, -17): w = m / 2 + .6; hip(g, 2 * w, 24, 0, 8.2, rw=6, up=0, mat='m_slate', sof='m_slate', rib='m_iron', curl=0, bend=.8, nu=6, nv=5, rr=.1)
        with g.at(L / 2, 21.0, -61): hip(g, L - 7, 30, 0, 6.5, rw=14, up=0, mat='m_slate', sof='m_slate', rib='m_iron', curl=0, bend=1., nu=6, nv=3, rr=.1)
        g.cyl((L / 2, 17.6, -.8), (L / 2, 25.5, -.8), .06, 'm_white', n=6); g.quad((L / 2 + .06, 23.6, -.8), (L / 2 + 2.6, 23.7, -.6), (L / 2 + 2.6, 25.4, -.6), (L / 2 + .06, 25.3, -.8), 'm_flag', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], two=True)
    with g.at(4207.8, G, -904.5):                                                                # the round bed before its steps: eleven metres across, where the picture from the air of 13/6/2013 has it
        g.lathe([(5.6, 0), (5.6, .5), (5.2, .5), (5.1, .35)], 'm_white', 40, sharp=(1, 2)); g.disc(5.2, .42, 'g_bed', 40); stop(g, [(5.4 * math.cos(t), 5.4 * math.sin(t)) for t in np.arange(30) * math.pi / 15], .6, closed=True, y1=1.2)
    return g
def statue():
    """the garden's square before the statue of Lý Thái Tổ, since 7/10/2004: two flights of low steps, a parapet with lions, the king in bronze on his stone; the eight-sided bandstand stands much longer"""
    g = Kit(lm=0); c = np.array([3804.6, -1091.8]); TH = math.degrees(math.atan2(-.962, .273))                 # local +z: towards the lake
    with times(g, '2004-10-07', None, 'statue'):
        with g.at(c[0], G + .045, c[1], ry=TH):                                                       # (its paving a finger over the city's own walk)
            g.box(-22, 0, 24, 22, .1, 74, 'g_flag2'); [g.box(-17, 0, 24.0, 17, .16 * (k + 1), 25.2 - k * .4, 'm_stone') for k in range(3)]; g.box(-17, 0, 14.0, 17, .5, 24.05, 'g_flag2'); [g.box(-13, .5, 13.0, 13, .5 + .16 * (k + 1), 15.6 - k * .4, 'm_stone') for k in range(5)]; g.box(-17, 0, -9, 17, 1.3, 13.1, 'g_flag2')
            for s in (-1, 1): rail(g, [(s * 13.2, 12.6), (s * 17, 12.6), (s * 17, -9)], h=.9, mat='m_stone', every=1.9, y=1.3); g.box(s * 13.1 - .5, .5, 13.4, s * 13.1 + .5, 1.5, 15.6, 'm_stone'); g.ball(s * 13.1, 1.9, 14.9, .42, 'm_stone', 8, 6); g.box(s * 13.1 - .3, 1.4, 13.6, s * 13.1 + .3, 2.0, 14.9, 'm_stone', r=.1); turned(g, s * 9.5, 10.5, [(.5, 1.3), (.3, 1.6), (.35, 1.9), (.9, 2.3), (.95, 2.4), (.02, 2.35)], 'm_white', 14); [g.ball(s * 6.8 + dx, 2.4 + dy, 6.5, r_, 'm_leaf', 10, 6, sy=.55) for dx, dy, r_ in ((0, 0, .9), (0, .75, .65), (0, 1.35, .42))]; g.box(s * 6.8 - .9, 1.3, 5.6, s * 6.8 + .9, 1.75, 7.4, 'm_stone')
            for s in (-1, 1):                                                                     # carved screens on either side
                with g.at(s * 11.5, 1.3, -4.5, ry=-14 * s): g.box(-3.6, 0, -.2, 3.6, 2.0, .2, 'm_stone'); g.box(-3.0, .35, .2, 3.0, 1.7, .26, 'm_rock')
            g.box(-3.4, 1.3, -3.4, 3.4, 1.75, 3.4, 'm_granite'); g.box(-2.3, 1.75, -2.3, 2.3, 2.3, 2.3, 'm_granite'); g.box(-1.75, 2.3, -1.6, 1.75, 5.2, 1.6, 'm_granite'); g.box(-1.9, 5.2, -1.75, 1.9, 5.45, 1.75, 'm_granite'); board(g, -1.6, 3.2, 1.6, 3.75, 'l_big', row(4, 10), 1.63); [turned(g, x, 3.1, [(.5, 1.75), (.62, 2.2), (.02, 2.2)], 'm_rock', 12) for x in (-1.6, 1.6)]; g.box(-2.6, 1.75, 2.5, 2.6, 2.4, 3.2, 'g_bed')
            king(g, 5.45); stop(g, [(-2.8, -2.8), (2.8, -2.8), (2.8, 3.1), (-2.8, 3.1)], .6, closed=True, y1=4.); [stop(g, [(k * 13.2, 12.6), (k * 17, 12.6), (k * 17, -9)], .4, y1=3.4) for k in (-1, 1)]; stop(g, [(-17, -9), (17, -9)], .4, y1=3.4); [stop(g, [(k * 6.8 - .6, 6.5), (k * 6.8 + .6, 6.5)], 1.4, y1=3.4) for k in (-1, 1)]
    with g.at(3841.2, G + .1, -1104.2, ry=18):                                                   # nhà bát giác, the bandstand
        a = np.arange(24) * math.pi / 12; stop(g, [(6.2 * math.cos(t), 6.2 * math.sin(t)) for t in a], .5, closed=True, y1=4)
        g.lathe([(6.6, 0), (6.6, .95), (6.2, .95)], 'm_stone', 8, sharp=(1,)); g.disc(6.3, .95, 'm_brick', 8); [column(g, 5.5 * math.cos(a), 5.5 * math.sin(a), .95, 4.3, .17, 'm_white', 8) for a in np.arange(8) * math.pi / 4]; g.lathe([(6.4, 4.2), (6.5, 4.6), (3.4, 6.1), (.6, 7.0), (.3, 7.6), (.02, 8.0)], 'm_slate', 8, sharp=(1,)); g.lathe([(.02, 4.25), (6.4, 4.2)], 'm_white', 8); a = np.arange(9) * math.pi / 4; strip(g, np.stack([6.1 * np.cos(-a), 6.1 * np.sin(-a)], 1)[::-1][:9], .95, 1.85, 'm_bars'); [g.box(-1.2, 0, 6.0 + k * .32, 1.2, .8 - k * .19, 6.4 + k * .32, 'm_stone') for k in range(4)]
    return g
def king(g, y0):
    """a robed king, a scroll in his raised right hand, the other hand held out; about 4.9 m of bronze, simplified"""
    B = 'm_bronze'
    with g.at(0, y0, 0):
        g.lathe([(1.12, 0), (1.05, .25), (.92, 1.2), (.78, 2.2), (.74, 2.8), (.88, 3.3), (.80, 3.7), (.42, 3.95), (.2, 4.05)], B, 18); [g.tube([(x, .1, .85 * (1 - abs(x) * .4)), (x * .85, 1.4, .82), (x * .7, 2.6, .72)], [.09, .07, .04], B, n=5) for x in (-.75, -.45, -.15, .15, .45, .75)]; g.box(-.8, 2.55, -.72, .8, 2.75, .78, B, r=.06)
        g.ball(0, 4.32, .04, .29, B, 14, 10, sy=1.2); g.tube([(0, 4.15, .24), (0, 3.95, .34), (0, 3.62, .38)], [.13, .12, .03], B, n=7); g.lathe([(.31, 4.5), (.29, 4.75), (.3, 4.85)], B, 12); g.box(-.42, 4.85, -.48, .42, 4.91, .52, B)
        g.tube([(-.7, 3.55, 0), (-1.12, 3.05, .25), (-1.0, 3.35, .75), (-.95, 3.75, .9)], [.3, .34, .22, .1], B, n=9); g.cyl((-.95, 3.4, .92), (-.92, 4.35, .9), .075, B, n=8); g.net(np.array([[(-.9, 3.3, .1), (-1.3, 2.9, .2)], [(-.95, 2.0, .15), (-1.55, 1.7, .1)], [(-.9, 1.2, .1), (-1.4, 1.0, 0)]]), B, two=True, thick=.12)
        g.tube([(.7, 3.55, 0), (1.15, 3.0, .15), (1.5, 2.85, .65), (1.7, 2.95, .95)], [.3, .34, .2, .09], B, n=9); g.net(np.array([[(.95, 3.1, .1), (1.45, 2.85, .5)], [(1.0, 2.0, 0), (1.62, 1.75, .3)], [(.9, 1.2, 0), (1.35, 1.0, .1)]]), B, two=True, thick=.12)
def hall():
    """the city hall's grounds behind their railing: the villa with green shutters at Lê Lai, the white main house set back, the hall with its fins"""
    g = Kit(lm=0)
    V = [(3716.6, -1105.8), (3761.6, -1121.4), (3756.3, -1136.7), (3711.5, -1120.7)]
    for a, b, l in edges(V):
        with on(g, a, b): n = 5 if l < 20 else 10; front(g, l, [fl(5.0, 'low', 2.1 if n == 5 else 2.6, 2.6, 1.1, 1, 'm_sash', trim=.08), fl(5.0, 'low', 1.7 if n == 5 else 2.4, 2.9, .9, 1, 'm_sash', trim=.08, sh='m_shutg' if n == 5 else None)], n, 'm_beige', t=.4, pil=.14); g.box(-.3, 10.0, -.4, l + .3, 10.6, .45, 'm_beige'); g.box(0, 10.6, -.3, l, 11.3, 0, 'm_beige')
    g.extrude(V, Y + 10.2, Y + 10.4, 'm_flat'); mansard(g, V, Y + 10.6, 1.6, 5.5, 'm_roofred')
    MN = [(3741.8, -1131.6), (3776.2, -1156.4), (3767.2, -1182.6), (3727.6, -1169.0)]
    for a, b, l in edges(MN):
        with on(g, a, b):
            west = (a[0] + b[0]) / 2 < 3742; n = max(3, round(l / 4.0)); front(g, l, [fl(4.4, 'flat', 3.0, 3.0, .1), *[fl(3.6, 'flat', 2.9, 1.9, .9)] * 4], n, 'm_newwhite', t=.5, pil=.35); g.box(-.3, 18.8, -.5, l + .3, 19.6, .8, 'm_newwhite')
            if west: m = l / 2; g.box(m - 6, 0, 0, m + 6, 22.4, 3.2, 'm_newwhite', skip='z'); g.box(m - 2.2, 8, 3.2, m + 2.2, 16.6, 3.32, 'm_red'); [g.box(m + s * 4.2 - .5, 0, 3.2, m + s * 4.2 + .5, 21.6, 3.9, 'm_newwhite') for s in (-1, 1)]; g.box(m - 7, 4.6, 0, m + 7, 5.1, 6.4, 'm_newwhite'); [g.box(m + x - .3, 0, 5.6, m + x + .3, 4.6, 6.2, 'm_newwhite') for x in (-6, -2.4, 2.4, 6)]; g.cyl((m, 18.9, 3.45), (m, 18.9, 3.6), 1.25, 'm_gold', n=20)
    g.extrude(MN, Y + 19.0, Y + 19.2, 'm_flat')
    H = [(3694.9, -1186.3), (3753.2, -1206.5), (3762.0, -1180.8), (3700.5, -1170.0)]; H = [(3694.9, -1186.3), (3753.2, -1206.5), (3759.0, -1189.6), (3700.5, -1170.0)]
    for a, b, l in edges(H):
        with on(g, a, b): n = max(3, round(l / 4.4)); front(g, l, [fl(6.0, 'round', 1.3, 2.6, 2.0, 2), fl(5.2, 'flat', 3.2, 1.6, 1.0, 1, 'm_pane2')], n, 'm_conc', t=.4); [g.box(max(0, x - .3), 0, 0, min(l, x + .3), 12.0, 1.0, 'm_conc', skip='zy') for x in np.linspace(0, l, n + 1)]; g.box(-1.2, 11.2, -.5, l + 1.2, 13.2, 1.6, 'm_conc')
    g.extrude(H, Y + 11.9, Y + 12.1, 'm_flat')
    # the railing along the street, two gatehouses, a hedge
    A, B_ = np.array([3712.8, -1108.0]), np.array([3699.6, -1160.0]); d = (B_ - A) / np.hypot(*(B_ - A)); T_ = float(np.hypot(*(B_ - A)))
    for s0, s1 in ((0, 15), (21, 37), (43, T_)): a, b = A + d * s0, A + d * s1; g.X.append(np.eye(4)); g.X[-1][1, 3] = Y; g.box(0, 0, 0, .01, .01, .01, 'm_grey'); g.X.pop(); [on_box(g, a, b, .0, .55, .2, 'm_grey'), on_bars(g, a, b, .55, 1.75)]
    for s0 in (17.5, 40):
        c = A + d * s0
        with g.at(c[0] + 1.5, Y, c[1], ry=19): g.box(-1.3, 0, -1.3, 1.3, 2.5, 1.3, 'm_newwhite'); four(g, 2.62, 2.62, lambda g, w, i: g.quad((.3, 1.0, .01), (w - .3, 1.0, .01), (w - .3, 2.1, .01), (.3, 2.1, .01), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])); hip(g, 3.6, 3.6, 2.5, 3.6, rw=0, up=.0, mat='m_roofred', rib=None, nu=2, nv=2, bend=1)
    return g
def on_box(g, a, b, y0, y1, w, mat): L = float(np.hypot(*(np.subtract(b, a)))); f = on(g, a, b); f.__enter__(); g.box(0, y0, -w / 2, L, y1, w / 2, mat); f.__exit__(None, None, None)
def on_bars(g, a, b, y0, y1): L = float(np.hypot(*(np.subtract(b, a)))); f = on(g, a, b); f.__enter__(); g.quad((0, y0, 0), (L, y0, 0), (L, y1, 0), (0, y1, 0), 'm_bars'); [g.box(x - .07, 0, -.07, x + .07, y1 + .15, .07, 'm_iron') for x in np.linspace(0, L, max(2, int(L / 2.6)))]; f.__exit__(None, None, None)
TT = [(3314.2, -1284.2), (3318.4, -1276.1), (3310.2, -1271.9), (3306.0, -1280.7), (3302.5, -1290.8), (3300.8, -1301.8), (3300.6, -1311.0), (3309.7, -1311.0), (3309.7, -1303.3), (3311.4, -1292.2)]
def thuyta():
    """Thuỷ Tạ, the white house on the water: two low storeys of glass between slim columns, flat roofs like decks, a terrace over the lake"""
    g = Kit(lm=0)
    for a, b, l in edges(TT):
        with on(g, a, b): n = max(1, round(l / 3.1)); front(g, l, [fl(3.7, 'flat', 2.3, 2.7, .4, 1, 's_terr1'), fl(3.3, 'flat', 2.3, 2.3, .5, 1, 's_terr1')], n, 'm_newwhite', t=.3, bands=0); g.box(-.7, 3.45, -.2, l + .7, 3.8, 1.3, 'm_newwhite', skip='z'); g.box(-.7, 6.95, -.4, l + .7, 7.3, 1.2, 'm_newwhite'); g.quad((-.6, 3.8, 1.22), (l + .6, 3.8, 1.22), (l + .6, 4.75, 1.22), (-.6, 4.75, 1.22), 'm_railw'); g.quad((-.5, 7.3, .9), (l + .5, 7.3, .9), (l + .5, 8.2, .9), (-.5, 8.2, .9), 'm_railw')
    g.extrude(TT, Y + 6.9, Y + 7.0, 'm_flat')
    with g.at(3307, Y + 7.2, -1294, ry=0): g.lathe([(2.6, 0), (2.6, 2.5), (3.1, 2.6), (3.1, 2.85), (.05, 3.3)], 'm_newwhite', 20, sharp=(1, 2, 3))
    p, q = np.array((3302.5, -1290.8)), np.array((3300.8, -1301.8))                                # its name over the street
    with on(g, *((p, q) if (p - q)[1] < 0 else (q, p))): L = float(np.hypot(*(q - p))); board(g, L / 2 - 3.2, 7.45, L / 2 + 3.2, 8.7, 'l_big', row(6, 10), 1.05)
    T2 = [(3309.7, -1311.0), (3309.7, -1303.3), (3311.4, -1292.2), (3314.2, -1284.2), (3318.4, -1276.1), (3324.5, -1279.0), (3320.0, -1287.0), (3317.0, -1295.5), (3315.5, -1303.8), (3315.4, -1311.0)]; g.extrude(T2, G - .8, G + .3, 'm_stone'); rail(g, T2[4:], h=.9, mat='m_white', every=2.2, y=G + .3)
    for x, z in ((3313.4, -1306.5), (3314.0, -1299.0), (3315.4, -1292.5), (3318.2, -1285.0)): g.cyl((x, G + .3, z), (x, G + 2.6, z), .03, 'm_steel', n=5); g.X.append(g.X[-1] @ np.array([[1, 0, 0, x], [0, 1, 0, G], [0, 0, 1, z], [0, 0, 0, 1.]])); g.lathe([(1.35, 2.3), (.05, 2.85)], 'm_para', 8); g.lathe([(.4, .98), (.4, 1.02), (.02, 1.02)], 'm_white', 12); g.X.pop()
    return g
def soldier(g, x, z, ry, h=1., lunge=.5, col='m_white'):
    """a fighter cut in white stone, broad and simple"""
    with g.at(x, 0, z, ry=ry, s=h):
        g.tube([(-.2, 0, -lunge), (-.18, .9, -lunge * .35), (-.12, 1.75, 0)], [.2, .24, .3], col, n=8); g.tube([(.2, 0, lunge * .9), (.2, .95, lunge * .75), (.12, 1.75, 0)], [.2, .24, .3], col, n=8); g.tube([(0, 1.7, 0), (0, 2.4, .1), (0, 3.0, .18)], [.42, .5, .36], col, n=10); g.ball(0, 3.42, .26, .26, col, 10, 8, sy=1.15); turned(g, 0, .26, [(.38, 3.5), (.3, 3.72), (.04, 3.84)], col, 10)
        g.tube([(-.4, 2.85, .1), (-.75, 2.35, .3), (-.45, 2.3, .8)], [.17, .15, .1], col, n=7); g.tube([(.4, 2.85, .1), (.72, 2.4, .45), (.3, 2.5, .95)], [.17, .15, .1], col, n=7)
def camtu():
    """the monument to those who held the old quarter in the winter of 1946, on the small square where Hàng Dầu begins, and its flower beds"""
    g = Kit(lm=0)
    with g.at(3554, Y, -1407.5, ry=-138):
        stop(g, [(-2.8, -2.2), (2.8, -2.2), (2.8, 2.2), (-2.8, 2.2)], .8, closed=True); g.box(-3.2, 0, -2.6, 3.2, .5, 2.6, 'm_white'); g.extrude([(-2.6, -2.0), (2.6, -2.0), (2.2, 1.9), (-2.2, 1.9)], .5, 2.6, 'm_white'); board(g, -2.1, 1.1, 2.1, 1.9, 'l_big', row(9, 10), 1.98)
        with g.at(0, 2.6, 0): soldier(g, -.7, .5, 10, 1.25, .75); soldier(g, .9, -.2, -14, 1.2, .5); soldier(g, 0, -1.1, 0, 1.3, .3); g.cyl((-1.1, 2.9, 1.6), (.4, 3.6, -1.2), .05, 'm_white', n=6); g.cyl((1.4, 0, -1.2), (1.5, 6.4, -1.4), .07, 'm_white', n=6); g.net(np.array([[(1.5, 6.3, -1.4), (2.3, 6.1, -1.2), (3.0, 6.4, -1.5)], [(1.48, 5.0, -1.36), (2.3, 4.8, -1.1), (3.0, 5.1, -1.4)]]), 'm_white', two=True, thick=.06)
    return g
def bakieu():
    """đền Bà Kiệu: a small temple with its door on Đinh Tiên Hoàng, cut off by the street from its own gate at the water's edge"""
    g = Kit(lm=0)
    with g.at(3535.4, Y, -1410.2, ry=-139.6):
        W, D = 10.4, 17.0
        for z0, d, e, r in ((D / 2 - 3.2, 6.2, 3.3, 5.6), (D / 2 - 9.0, 5.4, 3.5, 6.0), (D / 2 - 14.0, 4.6, 3.2, 5.2)):
            with g.at(0, 0, z0):
                g.box(-W / 2, 0, -d / 2, W / 2, .35, d / 2, 'm_stone'); gable(g, W, d, e, r, over=.7 if z0 > 0 else .3, curl=.45)
                for s in (-1, 1): g.box(s * W / 2 - .14, 0, -d / 2, s * W / 2 + .14, e + .2, d / 2, 'm_lime')
        z = D / 2 - .9; [g.cyl((x, .35, z + .1), (x, 3.4, z + .1), .15, 'm_lacq', n=8, caps=False) for x in np.linspace(-4.6, 4.6, 4)]; g.quad((-5, .35, z - 1.2), (5, .35, z - 1.2), (5, 3.4, z - 1.2), (-5, 3.4, z - 1.2), 'c_doorr', uv=[[0, 0], [3, 0], [3, 1], [0, 1]]); g.box(-5, 3.1, z - .1, 5, 3.45, z + .25, 'm_lacq')
        for s in (-1, 1): g.box(s * 5.2 - .2, 0, D / 2 - .4, s * 5.2 + .2, 3.9, D / 2 + .5, 'm_lime'); stele(g, s * 5.2, D / 2 + .5, 0, .3, 2.4, 'c_doi3' if s < 0 else 'c_doi4', y=.8, d=.02)
    with g.at(3516.2, Y, -1387.2, ry=148):                                                       # its three-door gate by the lake
        W = 7.4; [stop(g, [(k * .95, 0), (k * 1.95, 0)], .5) or stop(g, [(k * 3.1, 0), (k * 3.7, 0)], .5) for k in (-1, 1)]; g.X.append(g.X[-1] @ np.array([[1, 0, 0, -W / 2], [0, 1, 0, 0], [0, 0, 1, .3], [0, 0, 0, 1.]])); wall(g, W, 3.1, [hole(W / 2, 0, 1.6, 2.5, 'round'), hole(1.15, 0, 1.0, 2.0, 'round'), hole(W - 1.15, 0, 1.0, 2.0, 'round')], .6, 'm_lime'); g.X.pop(); [g.box(s * W / 2 - .02, 0, -.3, s * W / 2 + .02, 3.1, .3, 'm_lime') for s in (-1, 1)]; hip(g, W + .9, 1.9, 3.1, 4.1, rw=W - 1.4, up=.3, curl=.35, nu=8, nv=3); g.box(-1.3, 4.0, -.3, 1.3, 4.7, .3, 'm_lime'); hip(g, 3.4, 1.5, 4.7, 5.5, rw=1.6, up=.3, curl=.35, nu=6, nv=3)
    return g
def puppets():
    """the water puppets' theatre: a curved front of glass with its name over it, a ribbed tower under a zigzag roof"""
    g = Kit(lm=0); R = [(3496.8, -1471.9), (3508.6, -1462.1), (3490.6, -1440.6), (3486.8, -1440.7), (3483.7, -1443.0), (3481.9, -1445.8), (3481.2, -1448.4), (3482.0, -1451.4), (3477.7, -1454.9), (3488.3, -1467.6), (3491.2, -1465.2)]
    for a, b, l in edges(R):
        with on(g, a, b): n = max(1, round(l / 3.6)); front(g, l, [fl(4.2, 'flat', min(2.9, l * .8), 3.2, .1, 1, 's_shopw'), fl(3.6, 'flat', min(3.0, l * .85), 2.5, .5, 1, 'm_pane2'), fl(3.6, 'flat', min(3.0, l * .85), 2.5, .5, 1, 'm_pane2')], n, 'm_conc', t=.25); g.box(0, 11.2, -.3, l, 12.0, .2, 'm_conc')
    g.extrude(R, Y + 11.4, Y + 11.6, 'm_flat')
    P = np.array([(3481.6, -1444.0), (3483.4, -1441.6), (3486.7, -1440.1), (3490.7, -1440.0), (3493.6, -1443.2)]); strip(g, P, Y + 12.0, Y + 13.5, 'l_big', row(7, 10))
    with g.at(3480.4, Y, -1448.4, ry=-52):                                                       # the ribbed tower beside it
        [g.box(x - .16, 0, 2.4, x + .16, 14.4, 3.0, 'm_newwhite') for x in np.linspace(-3.6, 3.6, 8)]; g.box(-3.8, 0, -3, 3.8, 14.2, 2.4, 'm_glassd'); [g.quad((-4.0 + k * 1.6, 14.4, 3.6), (-2.4 + k * 1.6, 15.4, 3.6), (-2.4 + k * 1.6, 15.4, -3.2), (-4.0 + k * 1.6, 14.4, -3.2), 'm_newwhite', two=True) for k in range(5)]
    return g
def clockbed():
    """the clock among flowers at the corner of Hàng Khay, a gift, since 2012 here"""
    g = Kit(lm=0)
    with g.at(3754.1, G + .16, -853.2):
        a = np.arange(30) * math.pi / 15; stop(g, [(5.2 * math.cos(t), 5.2 * math.sin(t)) for t in a], .6, closed=True, y1=1.2); g.lathe([(5.5, 0), (5.5, .45), (5.1, .45), (5.05, .3)], 'm_stone', 40, sharp=(1, 2)); g.lathe([(5.1, .32), (.02, .8)], 'g_bed', 32); [g.box(4.0 * math.cos(a) - .16, .4, 4.0 * math.sin(a) - .16, 4.0 * math.cos(a) + .16, .62, 4.0 * math.sin(a) + .16, 'm_white') for a in np.arange(12) * math.pi / 6]; g.cyl((0, .7, 0), (0, 1.05, 0), .22, 'm_steel', n=12)
        for nm, l_, w_, y in (('hour', 2.3, .16, .92), ('minute', 3.5, .11, .98)):
            with g.moving(f'bed {nm}', 0, y, 0, kind=nm, axis=[0, 1, 0]): g.box(-w_, y, -l_, w_, y + .04, .4, 'm_white')
    return g
M['m_bronze'].update(emi=(.34, .23, .14), flood=True); M['m_granite'].update(emi=(.46, .30, .22), flood=True)                       # (lamps at the statue's foot)
M.update(s_shopw=dict(map='s_shopw', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, emi=(1.0, .88, .66), flood=True), m_paneg=dict(map='m_pane', color='#8fd0b8', tile=[3.3, 3.3], rough=.1, emi=(.5, .5, .4), flood=True), m_pane2=dict(map='m_pane', color='#ffffff', tile=[3.3, 3.3], rough=.1, emi=(.5, .45, .35), flood=True), m_boardd=dict(color='#24282c', rough=.6, emi=(.4, .36, .3)), m_glow=dict(color='#f0d8a0', emi=(1.4, 1.0, .55)), m_glows=dict(color='#e8dcc4', emi=(.7, .52, .3)), m_balw=dict(map='m_pierce', color='#fff4dc', tile=[1.1, 1.05], alpha='cut', two=True, rough=.9), m_railw=dict(map='m_bars', color='#e8e8e4', tile=[1.05, 1.05], alpha='cut', two=True, rough=.6), s_terr1=dict(map='s_terr1', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, emi=(1., .74, .42), flood=True), c_doorr=dict(map='c_doors', color='#ffffff', tile=[1, 1], rough=.6), g_flag2=dict(map='g_flag', color='#ffffff', tile=[2.4, 2.4], rough=.7),
         m_flag=dict(map='m_flag', color='#ffffff', tile=[1, 1], clamp=True, two=True, rough=.8), m_para=dict(color='#e8a02a', rough=.8, two=True), m_slate=dict(map='m_slates', color='#ffffff', tile=[1.0, 1.0], rough=.7), m_shard=dict(map='m_old', color='#a8bcc4', tile=[1.1, 1.1], rough=.6), g_lawn=dict(map='g_lawn', color='#ffffff', tile=[3.4, 3.4], rough=1.), g_kerb=dict(map='g_kerb', color='#ffffff', tile=[1.2, 1.2], rough=.9), **{n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.85) for n in ('c_doi1', 'c_doi2', 'c_doi3', 'c_doi4')})
ALL = dict(buu_dien=(post, 5.5), trang_tien_plaza=(plaza, 6.5), nha_hat_lon=(opera, 5.), ly_thai_to=(statue, 3.4), uy_ban=(hall, 7.), thuy_ta=(thuyta, 2.4), cam_tu=(camtu, 1.6), ba_kieu=(bakieu, 1.6), mua_roi=(puppets, 2.6), dong_ho_hoa=(clockbed, 1.6))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
