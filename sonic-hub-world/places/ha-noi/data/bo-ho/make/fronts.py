"""The outsides of the three places he can go into: Cung Thiếu nhi with its yard, the front of the ice-cream hall on Tràng Tiền through the years, the house before the passage of phố Cầu Gỗ.
Outlines from the map, the rest from pictures: EVIDENCE.md, and the EVIDENCE.md of places/cung-thieu-nhi, places/kem-trang-tien, places/nha-ba-ngoai"""
from arch import *; from big import on_bars, on_box; from square import times; import temple
Y = G + .13
B0, A0 = (3843.7, -1211.4), (3796.0, -1195.0); LC = float(np.hypot(A0[0] - B0[0], A0[1] - B0[1])); DC = 15.8; F2, F3 = 3.7, 7.3            # the main block's yard side, from its east end; its second and third floor
STAIRS = ((-7.6, 10.2, -5.0, 2.6), (30.0, 5.2, 40.0, 2.7))                                         # east: up along -z; middle: up along +x
def palace():
    """Cung Thiếu nhi as built in 1974-76, in the colours pictures of 2005 and 2006 show"""
    g = Kit(lm=0)
    with on(g, B0, A0):
        L, D = LC, DC
        # the ground floor and the open second floor behind it
        with g.at(5.0, 0, -4.6): front(g, L - 5, [fl(3.35, 'flat', 3.4, 2.5, .3, 1, 'm_sash')], 10, 'm_creamc', t=.25, bands=0)
        with g.at(7.0, F2, -4.6): front(g, L - 7, [fl(3.3, 'flat', 3.8, 2.7, .25, 1, 'm_sash')], 10, 'm_creamc', t=.25, bands=0)
        g.box(0, F2, -D, 7.0, F3 - .3, -14.0, 'm_creamc', skip='yY'); g.box(7.0, F2, -D, 7.25, F3 - .3, -4.6, 'm_creamc'); g.box(5.0, 0, -D, 5.25, 3.35, -4.6, 'm_creamc'); g.box(0, 0, -D, L, F3 - .2, -D + .25, 'm_creamc', skip='yY'); g.box(L - .25, 0, -D, L, F3 - .2, -4.6, 'm_creamc')
        g.box(-9.6, F2 - .35, -D, 0, F2, 2.6, 'm_creamc'); g.box(0, F2 - .35, -D, L + .3, F2, 2.6, 'm_creamc'); g.quad((-9.6, F2 + .012, 2.6), (L + .3, F2 + .012, 2.6), (L + .3, F2 + .012, -D), (-9.6, F2 + .012, -D), 'm_tilec')
        for x in np.linspace(.3, L - .3, 12): g.box(x - .3, 0, -.3, x + .3, F3 - .1, .3, 'm_pinkt'); g.box(x - .3, 0, -4.9, x + .3, F2 - .3, -4.4, 'm_pinkt'); stop(g, [(x - .1, 0), (x + .1, 0)], .6, 0, 8)
        for x in (-8.6, -4.6): [g.box(x - .28, 0, z - .28, x + .28, F2 - .3, z + .28, 'm_pinkt') or stop(g, [(x, z - .05), (x, z + .05)], .56) for z in (-14, -7.5, -1.0)]
        [g.box(x - .28, F2, z - .28, x + .28, F3 - .1, z + .28, 'm_pinkt') or stop(g, [(x, z - .05), (x, z + .05)], .56, F2 - .2, 8) for x, z in ((1.0, -9.0), (1.0, -13.5))]
        stop(g, [(L - .1, -4.6), (5, -4.6), (5, -D)], .4, 0, 3.3); stop(g, [(L - .1, -4.6), (7, -4.6), (7, -D)], .4, F2, F3); stop(g, [(-9.6, -D), (L, -D)], .4, -.2, F3)
        def para(P, y=F2): rs = [(np.array(a, float), np.array(b, float)) for a, b in zip(P[:-1], P[1:])]; [(on_box_l(g, a, b, y - .3, y + .92, .16, 'm_creamc'), stop(g, [a, b], .25, y - .4, y + 2)) for a, b in rs]
        para([(-9.6, -D), (-9.6, 2.6), (-7.75, 2.6)]); para([(-4.85, 2.6), (38.6, 2.6)]); para([(-9.6, -D), (0, -D)]); para([(41.0, 2.6), (L + .3, 2.6), (L + .3, -4.6)])
        # the stairs to it
        def flight(x0, z0, x1, z1, along):
            n = 22
            for k in range(n):
                f = k / n; h = F2 * (k + 1) / n
                if along == 'z': g.box(x0, h - .5, z0 + (z1 - z0) * f, x1, h, z0 + (z1 - z0) * (k + 1) / n, 'm_stepc')
                else: g.box(x0 + (x1 - x0) * f, h - .5, z1, x0 + (x1 - x0) * (k + 1) / n, h, z0, 'm_stepc')
            for s in (0, 1):
                a, b = ((x0 if s else x1, z0), (x0 if s else x1, z1)) if along == 'z' else ((x0, z0 if s else z1), (x1, z0 if s else z1)); a, b = np.array(a, float), np.array(b, float); d = b - a; u = d / np.hypot(*d); w = np.array([-u[1], u[0]]) * .09
                for e in (-1, 1): p, q = a + w * e, b + w * e; pts = [(p[0], -.1, p[1]), (q[0], F2 - .6, q[1]), (q[0], F2 + .92, q[1]), (p[0], .95, p[1])]; g.quad(*pts, 'm_creamc', two=True)
                p, q = a, b; g.quad((*(a - w)[:1], .95, (a - w)[1]), (*(b - w)[:1], F2 + .92, (b - w)[1]), (*(b + w)[:1], F2 + .92, (b + w)[1]), (*(a + w)[:1], .95, (a + w)[1]), 'm_creamc', two=True); stop(g, [a, b], .22, 0, F2 + 2)
        flight(*STAIRS[0], 'z'); flight(*STAIRS[1], 'x')
        # a canopy over the way in, on two thick posts of mosaic
        g.box(16.5, 3.0, 2.6, 26.0, 3.3, 9.5, 'm_creamc'); [g.box(x - .45, 0, 8.2, x + .45, 3.6, 8.9, 'm_mosaic') or stop(g, [(x - .2, 8.55), (x + .2, 8.55)], .8) for x in (17.6, 25.0)]
        # three floors behind the screen
        g.box(0, F3 - .35, -D, L, F3 + .2, .4, 'm_creamc'); T = 19.0; g.box(0, F3 + .2, -D, L, T, .15, 'm_creamc', skip='yYxX'); s0, s1 = 7.0, L - 3.2
        for k in range(3): y = F3 + .75 + k * 3.72; g.box(s0 - .3, y - .45, 0, s1 + .3, y, .95, 'm_creamc', skip='z'); g.quad((s0, y, .85), (s1, y, .85), (s1, y + 3.3, .85), (s0, y + 3.3, .85), 'm_screen')
        g.box(s0 - .3, F3 + 11.4, 0, s1 + .3, T, .95, 'm_creamc', skip='z'); [g.box(x, F3 + .3, 0, x + .3, T, .95, 'm_creamc', skip='z') for x in (s0 - .3, s1)]
        for k in range(3): y = F3 + 1.6 + k * 3.72; [g.quad((x, y, .16), (x + w, y, .16), (x + w, y + 1.5, .16), (x, y + 1.5, .16), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for x, w in ((1.0, 2.3), (3.7, 2.3), (s1 + .6, 2.0))]
        with g.at(L, F3, 0, ry=90): front(g, D, [fl(3.72, 'flat', 1.8, 1.7, 1.0, 1, 'm_sash')] * 3, 4, 'm_creamc', t=.2, bands=0)
        with g.at(0, F3, -D, ry=-90): wall(g, D, T - F3, [], .2, 'm_creamc', back=False)
        with g.at(L, F3, -D, ry=180): front(g, L, [fl(3.72, 'flat', 2.6, 1.9, .9, 1, 'm_sash')] * 3, 12, 'm_creamc', t=.25, bands=.1)
        [g.box(x - .14, T, -.2, x + .14, T + .95, 1.0, 'm_creamc') for x in np.linspace(.4, L - .4, 26)]; g.box(-.4, T + .95, -D - .6, L + .4, T + 1.25, 1.6, 'm_creamc'); g.quad((-.3, T + 1.27, 1.5), (L + .3, T + 1.27, 1.5), (L + .3, T + 1.27, -D - .5), (-.3, T + 1.27, -D - .5), 'm_flat')
        # its east end on the terrace: the way in, two leaves of glass; a round bench of stone, plants in troughs; the lessons on a board, children's pictures, lamps under the ceiling
        g.quad((6.94, F2 + .95, -12.6), (6.94, F2 + .95, -10.2), (6.94, F2 + 2.35, -10.2), (6.94, F2 + 2.35, -12.6), 't_lich', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]); g.quad((-.2, F2 + 1.0, -D + .02 + .25), (6.9, F2 + 1.0, -D + .02 + .25), (6.9, F2 + 2.2, -D + .02 + .25), (-.2, F2 + 2.2, -D + .02 + .25), 't_be', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
        [g.box(x - .6, F3 - .41, z - .08, x + .6, F3 - .36, z + .08, 'm_lampc') for x in (-6.4, -1.6, 3.6) for z in (-11.5, -5.5)]; [(g.box(x - .8, F2 + .42, -4.05, x + .8, F2 + .50, -3.65, 'm_stone'), [g.box(x + e - .08, F2, -4.02, x + e + .08, F2 + .42, -3.68, 'm_stone') for e in (-.55, .55)]) for x in (9.6, 13.4)]
        g.box(6.95, F2, -7.9, 7.0, F2 + 2.5, -6.3, 'm_glassd'); board(g, 10, F3 - .28, 24, F3 + .15, 'l_big', row(8, 10), .42)
        a = np.radians(np.linspace(200, 330, 14)); c0 = (-3.2, -7.6)
        P = [(c0[0] + 3.4 * math.cos(t), c0[1] - 3.4 * math.sin(t)) for t in a]; Q = [(c0[0] + 2.85 * math.cos(t), c0[1] - 2.85 * math.sin(t)) for t in a]; shelf(g, P, Q, F2 + .46, 'm_stone'); strip(g, P, F2, F2 + .46, 'm_stone'); strip(g, P[::-1], F2, F2 + .46, 'm_stone'); strip(g, Q, F2, F2 + .46, 'm_stone'); strip(g, Q[::-1], F2, F2 + .46, 'm_stone'); stop(g, P, .5, F2, F2 + .9)
        q = np.random.default_rng(7)
        for x0, x1, z0, z1 in ((-9.4, -8.9, -15, 1.8), (-8.5, -.6, -15.6, -15.0)): g.box(x0, F2, z0, x1, F2 + .5, z1, 'm_grey'); [g.ball(q.uniform(x0, x1), F2 + .62, q.uniform(z0, z1), q.uniform(.16, .34), 'm_leaf', 6, 4) for _ in range(26)]
    # the theatre along the yard's west side: brown posts, glass, panels of stone; the house behind it
    S_, N_ = (3791.5, -1203.5), (3780.3, -1236.4)
    with on(g, S_, N_):
        l = 34.75; front(g, l, [fl(4.2, 'flat', 3.2, 3.0, .1, 1, 'm_sash'), fl(4.0, 'flat', 3.4, 2.2, .7, 1, 'm_sash')], 8, 'm_creamc', t=.35, bands=.25); g.box(l * .36, .2, 0, l * .62, 8.0, .3, 'm_ashlar', skip='z'); [g.box(x - .3, 0, 0, x + .3, 8.2, .55, 'm_pinkt', skip='zy') for x in np.linspace(.3, l - .3, 9)]; g.box(-.4, 8.2, -.6, l + .4, 9.5, 1.3, 'm_creamc'); g.box(0, 0, -9.5, l, 8.4, -.4, 'm_creamc', skip='yZ'); g.quad((0, 8.6, .5), (l, 8.6, .5), (l, 8.6, -9.5), (0, 8.6, -9.5), 'm_flat')
    TH = [(3786.0, -1195.6), (3793.9, -1181.7), (3775.2, -1175.9), (3763.0, -1215.1), (3778.4, -1219.9)]
    for a, b, l in edges(TH):
        with on(g, a, b): front(g, l, [fl(13.0, None)], 1, 'm_creamc', bands=0); g.box(-.2, 13.0, -.4, l + .2, 13.7, .4, 'm_creamc'); [g.box(x - .25, 0, 0, x + .25, 13, .35, 'm_creamc', skip='zy') for x in np.linspace(.3, l - .3, max(2, int(l / 5)))]
    g.extrude(TH, Y + 12.9, Y + 13.1, 'm_flat')
    # the old villa at 38 Lý Thái Tổ: a rusticated foot, tall windows, slate over it, a round terrace under a glass roof
    V = [(3863.3, -1197.6), (3878.0, -1183.6), (3864.6, -1169.6), (3850.4, -1184.3)]
    for a, b, l in edges(V):
        with on(g, a, b): front(g, l, [fl(3.4, 'low', 1.1, 1.9, .6, 1, 'm_bargl'), fl(5.4, 'flat', 1.25, 2.9, .9, 1, 'm_sash', trim=.14)], 5, 'm_villa', t=.35, bands=.2, pil=.0); [g.box(0, .5 + k * .8, 0, l, .72 + k * .8, .05, 'm_brown', skip='z') for k in range(4)]; g.box(-.3, 8.7, -.4, l + .3, 9.2, .5, 'm_villa'); [g.quad((l * f - .55, 9.6, .02 - .6), (l * f + .55, 9.6, .02 - .6), (l * f + .55, 10.8, .02 - .95), (l * f - .55, 10.8, .02 - .95), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for f in (.25, .5, .75)]
    mansard(g, V, Y + 9.2, 2.5, 1.5)
    c = np.array([3870.4, -1170.2])
    with g.at(c[0], Y, c[1]):
        a = np.radians(np.linspace(-150, 60, 22)); W_ = lambda r: np.array([(r * math.cos(t), -r * math.sin(t)) for t in a]); strip(g, W_(6.9), 0, 3.5, 'm_villa'); [strip(g, W_(6.94), .5 + k * .8, .72 + k * .8, 'm_brown') for k in range(4)]; g.lathe([(6.95, 3.4), (7.2, 3.5), (7.2, 3.7), (.05, 3.7)], 'm_villa', 30); strip(g, W_(7.0), 3.7, 4.65, 'm_balw'); [column(g, 6.7 * math.cos(t), -6.7 * math.sin(t), 3.7, 7.2, .06, 'm_shutgreen', 6) for t in a[::3]]; g.lathe([(7.6, 7.1), (7.5, 7.5), (5.4, 8.3), (.05, 8.8)], 'm_shutgreen', 24)
        for t in np.radians([-70, -45, -20]):
            with g.at(6.92 * math.cos(t), 0, -6.92 * math.sin(t), ry=math.degrees(math.atan2(math.cos(t), -math.sin(t)))): g.quad((-.7, 0, .03), (.7, 0, .03), (.7, 2.5, .03), (-.7, 2.5, .03), 'm_bargl', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
    # the fence, the gate at the corner
    R = [(3754.9, -1228.2), (3809.8, -1265.5), (3819.9, -1264.9), (3910.8, -1172.0), (3910.5, -1166.7), (3879.0, -1155.2)]
    for i, (a, b) in enumerate(zip(R[:-1], R[1:])):
        a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a))
        if i == 1:
            for s in (0, 1): e = a + d * .5 if not s else b - d * .5; g.X.append(np.eye(4)); g.X[-1][:3, 3] = [e[0], Y, e[1]]; g.box(-.45, 0, -.45, .45, 3.0, .45, 'm_brick'); g.box(-.55, 3.0, -.55, .55, 3.2, .55, 'm_creamc'); stop(g, [(-.1, 0), (.1, 0)], .9); g.X.pop()
            m = (a + b) / 2; w = np.array([-d[1], d[0]])
            for s in (-1, 1):                                                                     # two leaves of grey iron, standing open into the yard
                h = m + d * s * 4.1; e = h - w * -4.0 if (h - w * -4.0)[1] > h[1] else h - w * 4.0; on_bars(g, h, e, .1, 2.1); g.X.append(np.eye(4)); g.X[-1][1, 3] = Y; stop(g, [h, e], .2); g.X.pop()
            with on(g, b, a): lf = float(np.hypot(*(b - a))); g.box(.5, 3.25, -.1, lf - .5, 3.4, .1, 'm_iron'); board(g, 1.2, 3.42, lf - 1.2, 4.1, 'l_big', row(8, 10), .06)
            continue
        on_box(g, a, b, 0, .5, .24, 'm_creamc'); on_bars(g, a, b, .5, 1.9); g.X.append(np.eye(4)); g.X[-1][1, 3] = Y; stop(g, [a, b], .3); g.X.pop()
    # what stands in the yard: a roundabout of boats, hoops, swings, a slide, benches
    with g.at(3829, Y, -1231):
        a = np.arange(28) * math.pi / 14; strip(g, np.array([(5.4 * math.cos(-t), 5.4 * math.sin(-t)) for t in [*a, 0]]), 0, 1.0, 'm_railg'); stop(g, [(5.4 * math.cos(t), 5.4 * math.sin(t)) for t in a], .3, 0, 1.2, closed=True); g.lathe([(1.2, 0), (.5, .9), (.62, .95), (.62, 2.2), (1.25, 2.3), (.35, 3.0), (.4, 3.1), (.5, 3.5), (.02, 4.3)], 'm_gay', 16, sharp=(2, 3, 4))
        for i in range(6):
            t = i * math.pi / 3
            with g.at(0, 0, 0, ry=math.degrees(t)): g.cyl((.5, .95, 0), (3.2, .75, 0), .05, 'm_steel', n=6); g.cyl((.6, 2.2, 0), (3.3, .9, 0), .015, 'm_teal', n=4)
            with g.at(3.7 * math.cos(t), .45, -3.7 * math.sin(t), ry=math.degrees(t)):
                col = ('m_blue', 'm_pinkp', 'm_yel')[i % 3]; g.sheet(lambda u, v: np.array([.55 * np.sin(v * math.pi / 2 * 1.2) * np.cos(2 * math.pi * u), .62 * (1 - np.cos(v * math.pi / 2 * 1.2)) / .69 * 1.0, 1.05 * np.sin(v * math.pi / 2 * 1.2) * np.sin(2 * math.pi * u) * -1]), 14, 5, col, two=True); g.box(-.4, .2, -.35, .4, .3, .35, 'm_white'); [g.box(x - .05, .5, .6, x + .05, .95, .85, 'm_yel') for x in (-.25, .25)]
    for x, z, ry in ((3806, -1247, 60), (3817, -1254, 60), (3800, -1229, -120), (3811, -1217, -120)):
        with g.at(x, Y, z, ry=ry): g.box(-.6, 0, -1.4, .6, .25, -.2, 'm_teal'); g.cyl((0, .2, -.8), (0, 2.9, -.5), .07, 'm_teal', n=6); g.cyl((0, 2.6, -.6), (0, 3.2, .35), .05, 'm_teal', n=6); g.box(-.9, 2.75, .38, .9, 3.85, .42, 'm_white'); g.tube([(.23 * math.cos(t), 3.0, .68 + .23 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], .012, 'm_red', n=4, caps=False); stop(g, [(-.3, -.8), (.3, -.8)], 1.)
    with g.at(3843, Y, -1226, ry=45):
        for s in (-1, 1): g.tube([(s * 1.8, 0, -.7), (s * 1.8, 2.2, 0), (s * 1.8, 0, .7)], .035, 'm_blue', n=6)
        g.cyl((-1.8, 2.2, 0), (1.8, 2.2, 0), .035, 'm_blue', n=6)
        for x in (-.8, .8): [g.cyl((x + d, 2.2, 0), (x + d, .5, 0), .008, 'm_steel', n=3, caps=False) for d in (-.22, .22)]; g.box(x - .25, .46, -.12, x + .25, .5, .12, 'm_yel')
        stop(g, [(-1.8, 0), (1.8, 0)], .3)
    with g.at(3850, Y, -1219.5, ry=140): g.box(-.45, 1.5, -.5, .45, 1.58, .5, 'm_yel'); [g.cyl((x, 0, z), (x, 2.3, z), .03, 'm_blue', n=5) for x in (-.42, .42) for z in (-.45, .45)]; g.quad((-.4, 1.56, .5), (.4, 1.56, .5), (.4, .25, 2.9), (-.4, .25, 2.9), 'm_red', two=True) ; [g.box(-.4, .3 * k, -1.2 + k * .14, .4, .3 * k + .05, -1.0 + k * .14, 'm_steel') for k in range(1, 5)]; stop(g, [(0, -1), (0, 2.6)], .8)
    for x, z, ry in ((3822, -1219, 19), (3835, -1223, 19), (3808, -1238, -71), (3826, -1246, 135)):
        with g.at(x, Y, z, ry=ry): g.box(-.7, .38, -.2, .7, .45, .2, 'm_stone'); g.box(-.7, .45, -.24, .7, .85, -.17, 'm_stone'); [g.box(s * .5 - .06, 0, -.2, s * .5 + .06, .4, .2, 'm_stone') for s in (-1, 1)]; stop(g, [(-.6, 0), (.6, 0)], .4, 0, 1)
    return g
def on_box_l(g, a, b, y0, y1, w, mat):
    d = np.subtract(b, a); L = float(np.hypot(*d))
    with g.at(a[0], 0, a[1], ry=math.degrees(math.atan2(-d[1], d[0]))): g.box(-w / 2, y0, -w / 2, L + w / 2, y1, w / 2, mat)
KE, KW = (3951.1, -851.0), (3933.5, -847.2)
def kem():
    """35 Tràng Tiền and the long house it is in: two storeys, arched windows over a concrete roof along the street; pink to 2009, then yellow; the boards of each time in plain letters"""
    g = Kit(lm=0); L = float(np.hypot(KW[0] - KE[0], KW[1] - KE[1])); n = 5; b = L / n; H1, H2 = 4.9, 4.3
    with on(g, KE, KW):
        def body(wallm, trimm, sash, late):
            wall(g, L, H1, [hole(4.55, 0, 8.4, 3.75, 'flat'), hole(11.4, 0, 3.9, 3.4, 'flat'), hole(15.7, 0, 3.4, 3.4, 'flat')], .5, wallm, back=False)
            with g.at(0, H1, 0): hs = [hole(b * (i + .5), .35, 1.9, 3.0, 'round', 13) for i in range(n)]; wall(g, L, H2, hs, .35, wallm, back=False, fill='m_sash', deep=.28); [g.box(b * i - .2 if i else 0, 0, 0, min(b * i + .2, L), H2, .12, trimm, skip='z') for i in range(n + 1)]
            for i in range(n): c = b * (i + .5); g.box(c - 1.5, H1 + .05, 0, c + 1.5, H1 + .22, .8, trimm); strip(g, np.array([(c - 1.45, .72), (c + 1.45, .72)]), H1 + .22, H1 + 1.1, 'm_balw'); [strip(g, np.array([(x, 0), (x, .72)]), H1 + .22, H1 + 1.1, 'm_balw') for x in (c - 1.45, c + 1.45)]
            y = H1 + H2; g.box(-.1, y - .05, -.5, L + .1, y + .25, .35, trimm)
            t = np.linspace(0, 1, 15)
            for i in range(3):                                                                    # the row of bell-shaped gables along the roof's edge
                x0, w = L * i / 3 + .15, L / 3 - .3; o = [(x0, y + .2), (x0 + w, y + .2)] + [(x0 + w * (1 - s), y + .55 + 1.45 * math.sin(math.pi * s) ** 1.6 + .12 * math.sin(6 * math.pi * s)) for s in t]; face(g, o, [], wallm, .1); face(g, o, [], wallm, -.15, True); reveal(g, o[::-1], .1, -.15, trimm); g.cyl((x0 + w / 2, y + 1.15, .1), (x0 + w / 2, y + 1.15, .16), .42, trimm, n=18)
            g.quad((0, y + .1, -.2), (L, y + .1, -.2), (L, y + 2.4, -6.5), (0, y + 2.4, -6.5), 'm_tinr', uv=[[0, 0], [L, 0], [L, 7], [0, 7]]); g.quad((L, y + .1, -13.4), (0, y + .1, -13.4), (0, y + 2.4, -6.5), (L, y + 2.4, -6.5), 'm_tinr', uv=[[0, 0], [L, 0], [L, 7], [0, 7]]); [g.quad((x, 0, z0), (x, 0, z1), (x, y + .1, z1), (x, y + .1, z0), wallm) for x, z0, z1 in ((L, 0, -13.4), (0, -13.4, 0))]
            shop(g, 9.5, .05, 13.3, 3.4, 'bank' if late else 'gift', -.4); shop(g, 14.05, .05, 17.35, 3.4, 'cafe' if late else 'photo', -.4)
        g.box(-.05, 3.75, 0, L + .05, 3.95, 2.5, 'm_conc'); g.box(-.05, 3.95, 2.3, L + .05, 4.75, 2.5, 'm_conc')                                # the roof along the street, its upstand
        with times(g, None, '2009-12-31', 'kem'):
            body('m_pinkw', 'm_newwhite', 'm_sash', False); board(g, .2, 3.96, 9.0, 4.74, 'k_letters08', (0, 0, 1, 1), 2.53)
        with times(g, '2010-01-01', '2012-02-29', 'kem'):
            body('m_yellow', 'm_newwhite', 'm_sash', True); g.quad((.2, 3.96, 2.53), (9.0, 3.96, 2.53), (9.0, 4.74, 2.53), (.2, 4.74, 2.53), 'k_stripes', uv=[[0, 0], [2.2, 0], [2.2, .5], [0, .5]]); board(g, .8, 4.0, 8.4, 4.7, 'k_letters', (0, 0, 1, 1), 2.56)
        with times(g, '2012-03-01', '2015-12-31', 'kem'):
            body('m_yellow', 'm_newwhite', 'm_sash', True); board(g, .8, 4.0, 8.4, 4.74, 'k_letters', (0, 0, 1, 1), 2.56); board(g, .6, H1 + 1.0, 4.6, H1 + 3.1, 'k_front13', (0, 0, 1, 1), 1.0)
        with times(g, '2016-01-01', None, 'kem'):
            body('m_yellow', 'm_newwhite', 'm_sash', True); board(g, .1, 3.97, 9.05, 4.76, 'k_red17', (0, 0, 1, 1), 2.56); board(g, 1.2, 4.8, 8.2, 5.9, 'k_letters', (0, 0, 1, 1), 2.4); g.box(9.2, 3.97, 2.5, L, 4.76, 2.56, 'm_red')
        for ph, a_, b_ in (('k2008', None, '2009-12-31'), ('k2010', '2010-01-01', '2012-02-29'), ('k2013', '2012-03-01', '2015-12-31'), ('k2017', '2016-01-01', None)):       # its own front and the hall behind it, as one sees them from the street: a picture out of the place's own page
            with times(g, a_, b_, 'hall'): g.quad((.35, 0, -.04), (8.75, 0, -.04), (8.75, 3.75, -.04), (.35, 3.75, -.04), f'v_{ph}', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
        for x in (-1.5, L + 1.5):                                                                # the street's old lamp posts, two lanterns each
            with g.at(x, 0, 3.4): g.lathe([(.16, 0), (.14, .5), (.07, .7), (.055, 3.0), (.07, 3.1), (.045, 3.9)], 'm_green', 8); [(g.tube([(0, 3.7, 0), (s * .3, 3.95, 0), (s * .52, 3.75, 0), (s * .52, 3.55, 0)], .02, 'm_green', n=5), turned(g, s * .52, 0, [(.08, 3.0), (.15, 3.4), (.17, 3.42), (.02, 3.58)], 'm_globe', 6)) for s in (-1, 1)]
    return g
def house_make():
    """phố Cầu Gỗ from the street: a narrow house with a shop, and beside it the passage to the yard behind, where the grandmother's rooms are. As pictures of 2017 and 2018 have it; how the front looked before about 2005 is a guess"""
    g = Kit(lm=0); p, q = (3467.9, -1498.3), (3464.2, -1496.8); L = float(np.hypot(q[0] - p[0], q[1] - p[1])); D = 11.4
    with on(g, p, q):
        s = L - 1.02                                                                               # the shop's width; the rest is the passage
        def ground(kind, awn):
            wall(g, L, 3.4, [hole(s / 2 + .06, 0, s - .3, 2.75, 'flat'), hole(s + .5, 0, .84, 2.5, 'flat')], .3, 'm_grey', back=False); shop(g, .2, .02, s - .1, 2.75, kind, -.25); [g.quad((x, 0, z0), (x, 0, z1), (x, 2.5, z1), (x, 2.5, z0), 'm_grey') for x, z0, z1 in ((s + .08, 0, -7), (s + .92, -7, 0))]; g.quad((s + .08, 2.5, 0), (s + .92, 2.5, 0), (s + .92, 2.5, -7), (s + .08, 2.5, -7), 'm_dark', two=True); g.quad((s + .08, .012, 0), (s + .92, .012, 0), (s + .92, .012, -7), (s + .08, .012, -7), 'm_conc'); g.quad((s + .08, 0, -7), (s + .92, 0, -7), (s + .92, 2.5, -7), (s + .08, 2.5, -7), 'm_daylight')
            awn and g.quad((0, 2.72, 1.1), (s, 2.72, 1.1), (s, 3.1, .02), (0, 3.1, .02), awn, two=True)
        with times(g, None, '2004-12-31', 'house'):
            ground('gift', 'm_awnb'); g.quad((0, 3.4, 0), (L, 3.4, 0), (L, 6.5, 0), (0, 6.5, 0), 'm_yellow'); [g.quad((x, 4.0, .03), (x + 1.15, 4.0, .03), (x + 1.15, 6.0, .03), (x, 6.0, .03), 'm_planks', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for x in (.5, 2.25)]; g.box(0, 3.35, 0, L, 3.5, .7, 'm_grey'); strip(g, np.array([(0, .66), (L, .66)]), 3.5, 4.4, 'm_bars'); g.box(0, 0, -D, L, 6.4, -.2, 'm_yellow', skip='yZ'); g.quad((-.05, 6.5, .5), (L + .05, 6.5, .5), (L + .05, 8.3, -5.7), (-.05, 8.3, -5.7), 'm_ngoi', uv=[[0, 0], [L, 0], [L, 6.5], [0, 6.5]]); g.quad((L + .05, 6.5, -D), (-.05, 6.5, -D), (-.05, 8.3, -5.7), (L + .05, 8.3, -5.7), 'm_ngoi', uv=[[0, 0], [L, 0], [L, 6.5], [0, 6.5]])
        def cages():
            for k in range(3): y = 3.4 + k * 3.3; g.quad((.05, y + .1, .75), (L - .05, y + .1, .75), (L - .05, y + 3.2, .75), (.05, y + 3.2, .75), 'm_cage', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]); g.box(0, y - .02, 0, L, y + .12, .8, 'm_grey'); [g.quad((x, y + .1, z0), (x, y + .1, z1), (x, y + 3.2, z1), (x, y + 3.2, z0), 'm_cage', uv=[[0, 0], [.2, 0], [.2, 1], [0, 1]]) for x, z0, z1 in ((.05, 0, .75), (L - .05, .75, 0))]; k < 2 and g.box(.5, y + .15, .76, 1.25, y + .75, 1.1, 'm_white')
            g.box(0, 13.2, -D, L, 13.6, .85, 'm_grey'); g.box(0, 3.4, -D, L, 13.2, -.02, 'm_grey', skip='yZ'); g.quad((0, 13.65, .8), (L, 13.65, .8), (L, 15.6, -3.5), (0, 15.6, -3.5), 'm_tinr', two=True)
        with times(g, '2005-01-01', '2014-12-31', 'house'): ground('gift', 'm_awnb'); cages()
        with times(g, '2015-01-01', None, 'house'): ground('tour', None); cages()
    return g
def _pic(n, **k): return dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.6, **k)
LIT = dict(emi=(.95, .9, .8), flood=True)
M.update(m_creamc=dict(map='oldpaint', color='#d8ceac', tile=[2.8, 2.8], rough=.9), m_pinkt=dict(map='m_ashlar', color='#b07a78', tile=[1.2, .8], rough=.6), m_tilec=dict(map='g_flag', color='#d8cdb8', tile=[2.4, 2.4], rough=.7), m_stepc=dict(map='g_kerb', color='#9a978e', tile=[1.4, 1.4], rough=.9), m_mosaic=dict(map='m_brick', color='#c8b48a', tile=[.5, .5], rough=.8), m_screen=dict(map='m_screen', color='#ffffff', tile=[1.6, 1.6], rough=.9), m_villa=dict(map='oldpaint', color='#e6d6b4', tile=[2.6, 2.6], rough=.9), m_brown=dict(color='#9a5a44', rough=.9), m_bargl=dict(map='m_sash', color='#6a8a80', tile=[1, 1], clamp=True, rough=.4), m_shutgreen=dict(color='#3a5a50', rough=.6), m_blue=dict(color='#3a7ab8', rough=.5), m_pinkp=dict(color='#e08aa8', rough=.5), m_yel=dict(color='#e8c030', rough=.5), m_gay=dict(map='m_gay', color='#ffffff', tile=[3.9, 1], rough=.5), m_pinkw=dict(map='oldpaint', color='#e8b8b0', tile=[2.6, 2.6], rough=.9), m_tinr=dict(map='tin', color='#b0584a', tile=[.76, .76], rough=.6), m_awnb=dict(color='#3f7a5a', rough=.9, two=True), m_cage=dict(map='m_cage', color='#ffffff', tile=[1, 1], clamp=True, two=True, rough=.6, emi=(.35, .3, .2), flood=True), m_planks=dict(map='m_planks', color='#ffffff', tile=[1, 1], clamp=True, rough=.7), m_daylight=dict(color='#8f948c', rough=1., emi=(.12, .1, .06)), m_balw=dict(map='m_pierce', color='#f6f0e4', tile=[1.1, .9], alpha='cut', two=True, rough=.9),
         t_lich=_pic('t_lich'), t_be=_pic('t_be'), m_lampc=dict(color='#f4f1e6', rough=.4, emi=(1.3, 1.2, 1.0)), k_stripes=dict(map='k_stripes', color='#ffffff', tile=[1, 1], rough=.5, **LIT), k_letters=dict(map='k_letters', color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', two=True, rough=.4, **LIT), **{n: _pic(n, **LIT) for n in ('k_letters08', 'k_front13', 'k_red17')}, **{f'v_{p}': _pic(f'v_{p}', **LIT) for p in ('k2008', 'k2010', 'k2013', 'k2017')})
ALL = dict(cung_thieu_nhi=(palace, 4.2, .55), kem_trang_tien=(kem, 2.4, 1.), nha_ba_ngoai=(house_make, 2.4, 1.))          # (the last: how much light falls off under a floor)
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut, power = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut, power=power)
