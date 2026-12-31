"""The lake's old monuments: the tower on Turtle island, the gates and the pen tower on Đinh Tiên Hoàng, the red bridge, the temple of the Jade Mountain with its pavilion, the tower of Hoà Phong.
Outlines and places from the map (© OpenStreetMap contributors); measures of the tower on the island as published (6.28 x 4.54 m at the foot, 4.8 x 3.64, 2.97 x 1.9, a top 2 m square, 8.8 m in all);
heights of gates and halls, the bridge's rise and what the reliefs show in detail are read off pictures by eye: EVIDENCE.md"""
from arch import *
WATER = G - .75
def tower():
    """Tháp Rùa: three storeys that draw in, pointed arches, a small top with lifted corners, plaster gone black by the rain"""
    g = Kit(lm=0)
    with g.at(3579.2, G - .42, -1023.6, ry=-20):
        g.box(-3.9, -.3, -3.0, 3.9, .62, 3.0, 'm_rock'); g.box(-3.42, .6, -2.55, 3.42, .92, 2.55, 'm_old')
        def storey(W, D, y0, H, n, m, w, h, foot, t=.42):
            def side(g, L, i):
                k = n if i % 2 == 0 else m; hs = [hole(L * (j + .5) / k + (0 if k == 1 else (j - (k - 1) / 2) * -.05 * L / k), foot, w, h, 'point') for j in range(k)]
                with g.at(0, y0, 0): wall(g, L, H, hs, t, 'm_flood', inner='m_old', back=True); [(g.box(x - .16, 0, 0, x + .16, H, .09, 'm_flood', skip='z')) for x in [.16, L - .16] + [L * j / k for j in range(1, k)]]
            four(g, W, D, side); g.box(-W / 2 + .1, y0 + .02, -D / 2 + .1, W / 2 - .1, y0 + .1, D / 2 - .1, 'm_old', skip='y'); band(g, W, D, y0 + H - .02, y0 + H + .12, .2, 'm_old'); band(g, W, D, y0 + H + .12, y0 + H + .24, .34, 'm_old'); band(g, W, D, y0 + H * .84, y0 + H * .84 + .1, .1, 'm_old')
        storey(6.28, 4.54, .92, 2.62, 3, 2, .92, 1.62, .1); g.box(-2.62, 3.78, -2.04, 2.62, 4.0, 2.04, 'm_old'); storey(4.8, 3.64, 4.0, 2.0, 3, 2, .72, 1.26, .12); g.box(-1.75, 6.22, -1.2, 1.75, 6.4, 1.2, 'm_old')
        def third(g, L, i):
            hs = [hole(L / 2, .3, .68, .68, 'full')] if i == 0 else ([hole(L / 2, .3, .55, .55, 'full')] if i == 2 else [])
            with g.at(0, 6.4, 0): wall(g, L, 1.36, hs, .3, 'm_flood', inner='m_old'); [g.box(x - .11, 0, 0, x + .11, 1.36, .06, 'm_flood') for x in (.11, L - .11)]
        four(g, 2.97, 1.9, third); band(g, 2.97, 1.9, 7.74, 7.84, .14, 'm_old'); band(g, 2.97, 1.9, 7.84, 7.94, .26, 'm_old')
        def top(g, L, i):
            with g.at(0, 7.94, 0): wall(g, L, .92, [hole(L / 2, .1, .62, .7, 'round')], .24, 'm_flood', inner='m_old')
        four(g, 1.72, 1.5, top); hip(g, 2.5, 2.2, 8.82, 9.45, rw=1.0, up=.32, mat='m_old', sof='m_old', rib='m_old', nu=8, nv=4, curl=.42, rr=.07)
        for s in (-1, 1): g.tube([(s * .35, 9.62, 0), (s * .55, 9.86, 0), (s * .42, 10.05, 0), (s * .5, 10.2, 0)], [.06, .06, .05, .02], 'm_old', n=6)
        for x, z, ry in ((-3.1, 2.9, 0), (3.1, 2.9, 0), (3.1, -2.9, 0), (-3.1, -2.9, 0)): g.box(x - .16, .3, z - .12, x + .16, .46, z + .12, 'm_dark')
    return g
P0, P1 = np.array([3505.6, -1343.2]), np.array([3458.2, -1323.3]); LB = float(np.hypot(*(P1 - P0))); BRY = math.degrees(math.atan2(-(P1 - P0)[1], (P1 - P0)[0]))
def deck(s): return .24 + 1.42 * math.sin(math.pi * np.clip(s / LB, 0, 1)) ** .92                      # how high the bridge's boards lie over the street, s metres from the shore
def bridge():
    """cầu Thê Húc: sixteen pairs of raked piles, a humped deck of boards, a red railing with crosses"""
    g = Kit(lm=0); n = 16; W = 1.48
    with g.at(P0[0], G, P0[1], ry=BRY):
        S = np.linspace(0, LB, n)
        for i, s in enumerate(S):
            y = deck(s)
            for d in (-1, 1): foot = (s, WATER - G - 1.0, d * (W + .62)); mid = (s, -.28, d * (W + .34)); g.cyl(foot, mid, .145, 'm_white', n=8, caps=False); g.cyl(mid, (s, y - .3, d * (W - .12)), .14, 'm_red', n=8, caps=False)
            g.box(s - .12, y - .42, -W - .28, s + .12, y - .18, W + .28, 'm_red'); y > .9 and g.box(s - .07, y - 1.0, -W - .12, s + .07, y - .88, W + .12, 'm_red')
            for d in (-1, 1): g.box(s - .085, y - .16, d * W - .085, s + .085, y + 1.02, d * W + .085, 'm_red'); g.cyl((s, y + 1.02, d * W), (s, y + 1.2, d * W), .1, 'm_red', r1=.085, n=8); g.box(s - .11, y + .99, d * W - .11, s + .11, y + 1.05, d * W + .11, 'm_red')
        Q = np.linspace(0, LB, 46); top = np.array([[s, deck(s), 0] for s in Q]); L = np.cumsum(np.r_[0, np.hypot(np.diff(top[:, 0]), np.diff(top[:, 1]))])
        g.net(np.stack([top + [0, 0, W], top - [0, 0, W]]), 'm_plank', uv=np.stack([np.tile(np.array([0, 2 * W]).reshape(-1, 1), (1, len(Q))), np.tile(L * 1.12, (2, 1))], 2)); g.net(np.stack([top + [0, -.08, -W], top + [0, -.08, W]]), 'm_lacq')
        for d in (-1, 1): stop(g, [(0, d * W), (LB, d * W)], .16, -1., 3.6)
        for d in (-1, 1):
            for a, b in ((-.16, -.02), (.1, .2), (.82, .94)): e = top + [0, 0, d * W]; w = .055 if a > 0 else .07; [g.net(np.stack([e + [0, y0, z0], e + [0, y1, z1]]), 'm_red') for y0, z0, y1, z1 in ((a, w, b, w), (b, w, b, -w), (b, -w, a, -w), (a, -w, a, w))]
            for i in range(n - 1):
                s0, s1 = S[i] + .1, S[i + 1] - .1; m = (s0 + s1) / 2; y0, y1, ym = deck(s0), deck(s1), deck(m)
                if i == n // 2 - 1:                                       # the middle: a red board with the bridge's name
                    g.quad((s0, y0 + .18, d * W + .02), (s1, y1 + .18, d * W + .02), (s1, y1 + .84, d * W + .02), (s0, y0 + .84, d * W + .02), 'c_thehuc', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]); g.quad((s1, y1 + .18, d * W - .02), (s0, y0 + .18, d * W - .02), (s0, y0 + .84, d * W - .02), (s1, y1 + .84, d * W - .02), 'c_thehuc', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]); continue
                [g.cyl((a, ya, d * W), (b, yb, d * W), .034, 'm_red', n=5, caps=False) for a, ya, b, yb in ((s0, y0 + .2, m, ym + .82), (m, ym + .2, s0, y0 + .82), (m, ym + .82, s1, y1 + .2), (m, ym + .2, s1, y1 + .82))]; g.box(m - .035, ym + .15, d * W - .035, m + .035, ym + .86, d * W + .035, 'm_red')
    return g
O = np.array([3505.6, -1343.4]); TOW = math.degrees(math.atan2(.910, -.415))                          # the way from the bridge to the street: local +z
def pillar(g, x, z, w, h, name=None, face_=0, urn=True, mat='m_grey'):
    """a square pillar of a gate: foot, shaft with its verse, a box of shards, a cap and what stands on it"""
    with g.at(x, 0, z):
        g.box(-w * .62, 0, -w * .62, w * .62, .5, w * .62, mat); g.box(-w / 2, .5, -w / 2, w / 2, h, w / 2, mat); [g.box(-w * k, y0, -w * k, w * k, y1, w * k, mat) for k, y0, y1 in ((.6, h * .985, h * 1.01), (.68, h * 1.01, h * 1.035))]
        if name: [stele(g, 0, s * w / 2, 0 if s > 0 else 180, w * .74, h * .62, name, y=h * .2, d=.02) for s in (1, -1)]
        if urn:
            u = w * .92; y = h * 1.035; g.box(-u / 2, y, -u / 2, u / 2, y + u, u / 2, 'm_shard'); [stele(g, *q, u * .8, u * .8, 'c_dragon' if x < 0 else 'c_tiger', y=y + u * .1, d=.012) for q in ((0, u / 2, 0), (0, -u / 2, 180), (u / 2, 0, 90), (-u / 2, 0, 270))]; [g.box(-u * k, y + a, -u * k, u * k, y + b, u * k, mat) for k, a, b in ((.62, u, u + .1), (.72, u + .1, u + .18))]
            y += u + .18; g.lathe([(u * .3, y), (u * .5, y + .22), (u * .52, y + .4), (u * .22, y + .72), (u * .3, y + .86), (u * .1, y + 1.2), (.01, y + 1.5)], 'm_shard', 8); [g.tube([(math.cos(a) * u * .45, y + .1, math.sin(a) * u * .45), (math.cos(a) * u * .75, y + .5, math.sin(a) * u * .75), (math.cos(a) * u * .5, y + .95, math.sin(a) * u * .5)], [.09, .07, .02], 'm_shard', n=5) for a in np.arange(4) * math.pi / 2 + math.pi / 4]
def gates():
    """from the street: the gate of Fortune and Prosperity, the tiger and dragon gate, the walled way, the gate of the ink slab; the pen tower on its hill of stones"""
    g = Kit(lm=0)
    with g.at(O[0], G + .155, O[1], ry=TOW):
        # the outer gate, on the street
        with g.at(0, 0, 44.6):
            for x, v in ((-2.05, 'c_doi1'), (2.05, 'c_doi2')): pillar(g, x, 0, .92, 6.0, v)
            for x, v in ((-5.5, 'c_doi3'), (5.5, 'c_doi4')): pillar(g, x, 0, .66, 4.0, v, urn=False); turned(g, x, 0, [(.3, 4.14), (.42, 4.4), (.2, 4.8), (.26, 5.0), (.02, 5.35)], 'm_grey')
            for x, n in ((-3.86, 'c_loc'), (3.86, 'c_phuc')):
                g.box(x - 1.32, 0, -.22, x + 1.32, 3.05, .22, 'm_grey'); g.box(x - 1.42, 3.05, -.34, x + 1.42, 3.2, .34, 'm_grey'); g.box(x - 1.32, 3.2, -.2, x + 1.32, 3.5, .2, 'm_grey'); g.box(x - 1.44, 3.5, -.32, x + 1.44, 3.62, .32, 'm_grey')
                [stele(g, x, s * .22, 0 if s > 0 else 180, 1.9, 2.1, n, y=.42, d=.015) for s in (1, -1)]
            for s in (-1, 1): g.box(s * 5.9, 0, -.25, s * 9.6, 1.5, .25, 'm_rock'); g.box(s * 9.4, 0, -4.0, s * 9.8, 1.35, .25, 'm_rock')
            for s in (-1, 1): stop(g, [(s * 1.75, 0), (s * 9.6, 0), (s * 9.6, -4.0)], .5)
        # the second: tiger and dragon
        with g.at(0, 0, 28.6):
            for x, n in ((-3.0, 'c_dragon'), (3.0, 'c_tiger')):
                g.box(x - 1.15, 0, -.24, x + 1.15, 2.9, .24, 'm_grey'); [stele(g, x, s * .24, 0 if s > 0 else 180, 1.6, 1.6, n, y=.55, d=.015) for s in (1, -1)]; g.box(x - 1.3, 2.9, -.36, x + 1.3, 3.06, .36, 'm_grey'); g.box(x - 1.0, 3.06, -.18, x + 1.0, 3.42, .18, 'm_grey'); g.box(x - 1.12, 3.42, -.3, x + 1.12, 3.54, .3, 'm_grey')
                for d in (-1.3, 1.3): pillar(g, x + d, 0, .46, 3.7, 'c_doi3' if d < 0 else 'c_doi4', urn=False); turned(g, x + d, 0, [(.2, 3.82), (.32, 4.02), (.14, 4.3), (.02, 4.7)], 'm_shard')
            for s in (-1, 1): stop(g, [(s * 1.75, 0), (s * 4.4, 0)], .5)
        # the way between its walls
        for s in (-1, 1): stop(g, [(s * 1.95, 26.2), (s * 1.95, 5.2), (s * 3.9, 4.4)], .3); stop(g, [(s * 1.0, 3.2), (s * 8.2, 3.2)], .7)
        for s in (-1, 1): rail(g, [(s * 1.95, 26.2), (s * 1.95, 5.2), (s * 3.9, 4.4)], h=.82, mat='m_grey', every=2.1)
        g.box(-1.85, .0, 4.0, 1.85, .03, 44.0, 'g_flag', skip='y')
        # the ink slab's gate
        with g.at(0, 0, 3.2):
            h = hole(1.7, 0, 1.55, 2.62, 'round', 13); [g.X.append(g.X[-1] @ np.array([[1, 0, 0, -1.7], [0, 1, 0, 0], [0, 0, 1, .55], [0, 0, 0, 1.]]))]; wall(g, 3.4, 3.7, [h], 1.1, 'm_grey', outline=[(0, 0), (3.4, 0), (3.4, 3.7), (0, 3.7)]); g.X.pop()
            for x in (-1.7, 1.7): g.box(x - .22, 0, -.62, x + .22, 3.75, .62, 'm_grey'); [stele(g, x, s * .62, 0 if s > 0 else 180, .3, 2.4, 'c_doi1' if x < 0 else 'c_doi2', y=.7, d=.015) for s in (1, -1)]
            g.box(-1.72, 0, -.55, -1.68, 3.7, .55, 'm_grey'); g.box(-2.05, 3.7, -.75, 2.05, 3.86, .75, 'm_grey'); [stele(g, 0, s * .56, 0 if s > 0 else 180, 1.7, .62, 'c_nghien', y=2.86, d=.03) for s in (1, -1)]
            g.box(-1.35, 3.86, -.5, 1.35, 4.32, .5, 'm_grey'); g.box(-.95, 4.32, -.42, .95, 4.62, .42, 'm_grey')
            with g.at(0, 4.62, 0): g.lathe([(.5, 0), (.62, .06), (.6, .3), (.52, .34), (.02, .3)], 'm_rock', 14); [g.ball(math.cos(a) * .42, -.02, math.sin(a) * .42, .13, 'm_rock', 6, 4) for a in (0, 2.1, 4.2)]       # the slab, hollowed like a peach, on its three frogs
            for s in (-1, 1):
                x0 = s * 1.92; x1 = s * 3.9; a, b = min(x0, x1), max(x0, x1); [g.X.append(g.X[-1] @ np.array([[1, 0, 0, a], [0, 1, 0, 0], [0, 0, 1, .3], [0, 0, 0, 1.]]))]; wall(g, b - a, 2.35, [hole((b - a) / 2, .25, .8, 1.6, 'flat')], .6, 'm_grey', fill='m_lacq', deep=.3); g.X.pop(); g.box(a - .1, 2.35, -.42, b + .1, 2.48, .42, 'm_grey'); g.box(a + .2, 2.48, -.2, b - .2, 2.8, .2, 'm_grey')
        for s in (-1, 1): rail(g, [(s * 4.0, 3.2), (s * 8.2, 3.2)], h=.9, mat='m_grey', every=2.1)
    # the pen tower
    with g.at(3543.0, G + .1, -1347.5, ry=20):
        q = np.random.default_rng(4); a = np.arange(24) * math.pi / 12; stop(g, [(4.9 * math.cos(t), 4.9 * math.sin(t)) for t in a], .8, closed=True)
        for i in range(120):
            a, r = q.uniform(0, 6.283), 5.3 * math.sqrt(q.random()); y = 3.5 * (1 - (r / 5.6) ** 1.35); s = q.uniform(.45, .95); 
            with g.at(math.cos(a) * r, y - s * .35, math.sin(a) * r, ry=q.uniform(0, 360), rx=q.uniform(-25, 25), rz=q.uniform(-25, 25)):
                with g.tinted(*(np.ones(3) * q.uniform(.7, 1.05))): g.box(-s * .6, -s * .45, -s * .5, s * .6, s * .45, s * .5, 'm_rock', r=s * .16)
        g.lathe([(5.5, 0), (4.6, 1.35), (3.0, 2.7), (1.7, 3.45), (.02, 3.6)], 'm_rock', 18); y = 3.5; w = 2.0
        for k, h in enumerate((2.5, 2.1, 1.8, 1.55, 1.3)):
            def side(g, L, i, y=y, h=h):
                with g.at(0, y, 0): wall(g, L, h, [hole(L / 2, .35, L * .3, min(h * .5, .95), 'round')] if k < 4 and i % 2 == 0 else [], .2, 'm_rock', inner='m_dark', back=False, fill='m_dark', deep=.18); i % 2 == 0 and k == 2 and stele(g, L / 2, 0, 0, .46, 1.2, 'c_ta', y=.45, d=.02)
            four(g, w, w, side); band(g, w, w, y + h, y + h + .12, .1, 'm_rock'); band(g, w, w, y + h + .12, y + h + .26, .24, 'm_rock'); band(g, w, w, y + h + .26, y + h + .36, .06, 'm_rock'); y += h + .36; w *= .83
        g.lathe([(w * .55, y), (w * .62, y + .12), (w * .3, y + .26), (w * .36, y + .5), (w * .42, y + .85), (w * .3, y + 1.25), (.02, y + 1.9)], 'm_rock', 12)
    return g
TRY = 37.4
def temple():
    """đền Ngọc Sơn: the gate where one takes the moon, the halls, the pavilion against the waves, the quay round them"""
    g = Kit(lm=0)
    with g.at(3455.6, G + .2, -1322.2, ry=TOW):                                                     # Đắc Nguyệt Lâu, at the bridge's end; its face to the bridge
        g.X.append(g.X[-1] @ np.array([[1, 0, 0, -1.75], [0, 1, 0, 0], [0, 0, 1, 1.0], [0, 0, 0, 1.]])); wall(g, 3.5, 3.3, [hole(1.75, 0, 1.6, 2.6, 'low', 9)], 2.0, 'm_lime'); g.X.pop(); g.box(-1.78, 0, -1.0, -1.74, 3.3, 1.0, 'm_lime'); g.box(1.74, 0, -1.0, 1.78, 3.3, 1.0, 'm_lime')
        for x in (-1.75, 1.75): g.box(x - .2, 0, -1.08, x + .2, 3.35, 1.08, 'm_lime'); [stele(g, x, s * 1.08, 0 if s > 0 else 180, .3, 2.3, 'c_doi4' if x < 0 else 'c_doi3', y=.75, d=.015) for s in (1, -1)]
        g.box(-2.05, 3.3, -1.25, 2.05, 3.46, 1.25, 'm_lime')
        def up(g, L, i):
            with g.at(0, 3.46, 0): wall(g, L, 1.62, [hole(L / 2, .4, .8, .8, 'full')] if i % 2 == 0 else [], .2, 'm_lime', inner='m_dark', fill='m_dark', deep=.19); i % 2 == 0 and [stele(g, x, 0, 0, .62, .8, 'c_dragon' if x < L / 2 else 'c_tiger', y=.4, d=.012) for x in (.45, L - .45)]
        four(g, 2.9, 1.7, up); hip(g, 3.9, 2.7, 5.05, 5.95, rw=1.9, up=.36, curl=.45, nu=8, nv=4); stele(g, 0, 1.36, 0, 1.3, .38, 'c_dacnguyet', y=4.62, d=-.42)
        for s in (-1, 1): stop(g, [(s * 1.15, 0), (s * 1.9, 0), (s * 3.9, 1.8)], .5)
        for s in (-1, 1):                                                                       # its wings, slanting forward, with the tortoise and the dragon horse
            with g.at(s * 1.95, 0, .9, ry=-24 * s): a, b = (0, 2.0) if s > 0 else (-2.0, 0); g.box(a, 0, -.2, b, 2.5, .2, 'm_lime'); stele(g, (a + b) / 2, .2, 0, 1.25, 1.25, 'c_tiger' if s > 0 else 'c_dragon', y=.7, d=.015); g.box(a - .1, 2.5, -.34, b + .1, 2.64, .34, 'm_lime'); [pillar(g, x, 0, .4, 3.0, 'c_doi4', urn=False) for x in ((2.1,) if s > 0 else (-2.1,))]; turned(g, s * 2.1, 0, [(.18, 3.1), (.3, 3.3), (.12, 3.6), (.02, 4.0)], 'm_shard')
    with g.at(3444.6, G + .16, -1308.9, ry=TRY):                                                    # the halls: a porch on pillars, the middle hall, the sanctuary
        def hall(x, z, W, D, eave, ridge, doors, **k):
            with g.at(x, 0, z):
                g.box(-W / 2, 0, -D / 2, W / 2, .32, D / 2, 'm_stone'); n = doors
                def side(g, L, i):
                    if i == 0 and n:
                        w = (L - .6) / n
                        with g.at(0, .32, -.9): wall(g, L, eave - .3, [hole(.3 + w * (j + .5), 0, w * .78, eave - 1.0, 'flat') for j in range(n)], .2, 'm_lacq', fill='c_doors', deep=.08, back=False)
                        [g.cyl((.3 + w * j, .32, -.25), (.3 + w * j, eave, -.25), .13, 'm_lacq', n=8, caps=False) for j in range(n + 1)]
                    else:
                        with g.at(0, .32, 0): wall(g, L, eave - .3, [hole(L * f, 1.2, .95, .95, 'full') for f in ((.25, .75) if L > 9 else (.5,))] if i != 2 else [], .3, 'm_lime', fill='m_dark', deep=.25, back=False)
                four(g, W, D, side); gable(g, W, D, eave, ridge, **k); f = D / 2 - (1.1 if n else .1); stop(g, [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, f), (-W / 2, f)], .3, closed=True)
        hall(0, 5.4, 14.5, 5.6, 3.2, 5.6, 5); hall(0, -.6, 15.5, 6.4, 3.8, 6.8, 0); hall(0, -6.9, 9.0, 6.0, 3.6, 6.2, 0); hall(-10.2, .8, 4.4, 9.0, 2.9, 4.4, 0); hall(10.2, .8, 4.4, 9.0, 2.9, 4.4, 0)
        g.box(-7, 0, 8.2, 7, .16, 10.4, 'm_stone'); [turned(g, x, 11.0, [(.42, 0), (.3, .3), (.55, .75), (.62, .85), (.02, .8)], 'm_rock', 12) for x in (-3.4, 3.4)]
    with g.at(3461.2, G + .16, -1287.7, ry=35.5):                                                 # đình Trấn Ba
        w = 4.1; [stop(g, [(x * r, z * r - .1), (x * r, z * r + .1)], k) for r, k in ((3.4, .5), (1.9, .4)) for x in (-1, 1) for z in (-1, 1)]; g.box(-w - .5, 0, -w - .5, w + .5, .42, w + .5, 'm_stone'); g.box(-w - .4, .42, -w - .4, w + .4, .46, w + .4, 'm_brick', skip='y'); g.box(-w - 1.0, 0, -1.4, w + 1.0, .2, 1.4, 'm_stone')
        for x in (-1, 1):
            for z in (-1, 1): g.box(x * 3.4 - .19, .46, z * 3.4 - .19, x * 3.4 + .19, 3.3, z * 3.4 + .19, 'm_stone'); g.box(x * 3.4 - .28, .46, z * 3.4 - .28, x * 3.4 + .28, .86, z * 3.4 + .28, 'm_stone'); g.cyl((x * 1.9, .46, z * 1.9), (x * 1.9, 4.9, z * 1.9), .17, 'm_lacq', n=10, caps=False); turned(g, x * 1.9, z * 1.9, [(.32, .46), (.3, .62), (.2, .7)], 'm_stone', 10); stele(g, x * 3.4, z * 3.4 + .19, 0, .22, 1.9, 'c_doi1' if x < 0 else 'c_doi2', y=1.1, d=.012)
        for a, y in ((3.4, 3.1), (1.9, 4.7)): [g.box(-a, y, s * a - .09, a, y + .24, s * a + .09, 'm_lacq') for s in (-1, 1)]; [g.box(s * a - .09, y, -a, s * a + .09, y + .24, a, 'm_lacq') for s in (-1, 1)]
        # the lower roof is cut off where the upper one rises out of it
        for i in range(4):
            with g.at(0, 0, 0, ry=90 * i):
                A, B = 4.95, 2.05; fn = lambda u, v: np.array([(2 * u - 1) * (A * (1 - v) + B * v), 3.28 + 1.15 * v ** 1.22 + .52 * np.abs(2 * u - 1) ** 5 * (1 - v) ** 2.2, A * (1 - v) + B * v]); g.sheet(fn, 12, 4, 'm_ngoi'); g.sheet(lambda u, v: fn(1 - u, v) - np.array([0, .1, 0])[:, None, None], 12, 2, 'm_eave'); v = np.linspace(0, 1, 8)[:, None]; p = np.moveaxis(fn(np.zeros_like(v), v), 0, -1)[:, 0]; d = nrm(p[0] - p[1]); q = np.concatenate([[p[0] + d * .5 + [0, .42, 0], p[0] + d * .34 + [0, .14, 0]], p]); g.tube(q + [0, .05, 0], [.04, .06] + [.08] * len(p), 'm_lime', n=6); e = np.moveaxis(fn(np.linspace(0, 1, 13)[None], np.zeros((1, 13))), 0, -1)[0]; g.net(np.stack([e - [0, .1, 0], e]), 'm_eave'); g.box(-2.05, 4.4, 1.98, 2.05, 4.96, 2.06, 'm_lacq')
        hip(g, 6.0, 6.0, 4.94, 6.7, rw=1.5, up=.5, curl=.55, nu=12, nv=5)
    # the quay: a stone parapet round the pavilion's end of the island, two flagstaffs before it
    q = [(3466.2, -1300.0), (3470.6, -1294.6), (3472.6, -1287.8), (3465.4, -1282.6)]; r = [(3464.2, -1281.4), (3458.4, -1277.0), (3452.6, -1284.4), (3446.0, -1284.8), (3438.6, -1286.4)]; rail(g, q, h=.82, mat='m_grey', y=G + .16); rail(g, r, h=.82, mat='m_grey', y=G + .16); [stop(g, u, .3, G - .2, G + 2) for u in (q, r)]
    for x, z in ((3466.8, -1284.6), (3462.4, -1281.2)): g.cyl((x, G + .16, z), (x, G + 11.5, z), .06, 'm_white', r1=.03, n=8)
    return g
def hoaphong():
    """tháp Hoà Phong: all that is left of a pagoda pulled down in 1886: brick, two square storeys and an eight-sided top"""
    g = Kit(lm=0)
    with g.at(3751.94, G + .16, -920.83, ry=17):      # (2.2 m nearer the lake than the map has it: there its steps stood in the roadway, as wide as that is taken to be)
        g.box(-2.6, 0, -2.6, 2.6, .3, 2.6, 'm_stone'); [stop(g, [(x * 1.95, z * .75), (x * 1.95, z * 1.95), (x * .75, z * 1.95)], .7) for x in (-1, 1) for z in (-1, 1)]
        def low(g, L, i):
            with g.at(0, .3, 0): wall(g, L, 3.5, [hole(L / 2, 0, 1.4, 2.5, 'round')], .75, 'm_brick'); [g.box(x - .22, 0, 0, x + .22, 3.5, .1, 'm_brick') for x in (.22, L - .22)]; g.box(L / 2 - .7, 2.75, 0, L / 2 + .7, 3.2, .05, 'm_grey')
        four(g, 3.9, 3.9, low); band(g, 3.9, 3.9, 3.8, 3.95, .18, 'm_brick'); band(g, 3.9, 3.9, 3.95, 4.12, .34, 'm_brick'); [g.box(x * 1.9 - .16, 4.12, z * 1.9 - .16, x * 1.9 + .16, 4.6, z * 1.9 + .16, 'm_brick') for x in (-1, 1) for z in (-1, 1)]
        def mid(g, L, i):
            with g.at(0, 4.12, 0): wall(g, L, 2.3, [hole(L / 2, .35, .8, 1.35, 'round')], .5, 'm_brick'); [g.box(x - .16, 0, 0, x + .16, 2.3, .08, 'm_brick') for x in (.16, L - .16)]
        four(g, 2.9, 2.9, mid); band(g, 2.9, 2.9, 6.42, 6.56, .16, 'm_brick'); band(g, 2.9, 2.9, 6.56, 6.72, .3, 'm_brick'); g.lathe([(1.0, 6.72), (1.0, 7.7), (1.2, 7.78), (1.2, 7.9), (.75, 8.05), (.5, 8.5), (.2, 8.8), (.24, 9.0), (.02, 9.5)], 'm_brick', 8, sharp=(1, 2, 3, 4))
    return g
M.update(m_flood=dict(map='m_old', color='#ffffff', tile=[3.2, 3.2], rough=.95, emi=(1.0, .72, .42), flood=True), m_shard=dict(map='m_old', color='#a8bcc4', tile=[1.1, 1.1], rough=.6), c_doors=dict(map='c_doors', color='#ffffff', tile=[1, 1], clamp=True, rough=.6), **{n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.85) for n in ('c_phuc', 'c_loc', 'c_doi1', 'c_doi2', 'c_doi3', 'c_doi4', 'c_ta', 'c_nghien', 'c_dacnguyet', 'c_tiger', 'c_dragon', 'c_thehuc')})
M.update({k: dict(map=k, color='#ffffff', tile=t, rough=1.) for k, t in dict(g_lawn=[3.4, 3.4], g_flag=[2.4, 2.4]).items()})
ALL = dict(thap_rua=(tower, 1.2), the_huc=(bridge, 3.2), cong_ngoc_son=(gates, 1.6), den_ngoc_son=(temple, 1.8), hoa_phong=(hoaphong, 1.4))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
