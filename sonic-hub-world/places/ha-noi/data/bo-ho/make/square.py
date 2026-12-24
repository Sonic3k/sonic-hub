"""quảng trường Đông Kinh Nghĩa Thục: the round house everybody calls the shark's jaws (1993-2025), the long house on Lê Thái Tổ, the fountain on its island, the hatching on the asphalt.
The plots from the map as it was before the round house came down; storeys, bands and what hung on them year by year from pictures: EVIDENCE.md"""
from arch import *; import contextlib
@contextlib.contextmanager
def times(g, a=None, b=None, name='t'):
    """what stood there only from the day a to the day b (either may be left out); what it stops counts on those days only"""
    n = len(g.solids)
    with g.moving(f'{name} {a or ""} {b or ""}', kind='only', **({'since': a} if a else {}), **({'until': b} if b else {})): yield
    g.solids[n:] = [q if len(q) > 6 else [*q, a or 0, b or 0] for q in g.solids[n:]]
JX, JZ, JRY = 3309.3, -1413.5, math.degrees(math.atan2(-.878, .479))
def nose(out, R=6.4, bow=1.1, back=-19.2, nc=9, nf=9):
    """the line of a floor `out` metres before the house's own, seen from above: along the left side to the front, round it, and back along the right"""
    xl, xr = -8.7 - out, 8.7 + out; R = R + out; z0 = out; L = [(-9.2 - out, back), (xl, -R + z0)]; a = np.radians(np.linspace(180, 90, nc)); A = [(xl + R + R * math.cos(t), z0 - R + R * math.sin(t)) for t in a]; b = np.radians(np.linspace(90, 0, nc)); B = [(xr - R + R * math.cos(t), z0 - R + R * math.sin(t)) for t in b]; F = [(x, z0 + bow * (1 - (x / (xr - R)) ** 2)) for x in np.linspace(xl + R, xr - R, nf)]
    A = [(x, z) for x, z in A]; return np.array([L[0], ((L[0][0] + xl) / 2, (back + z0 - R) / 2)] + A + F[1:-1] + B + [((11.8 + out + xr) / 2, (back + z0 - R) / 2), (11.8 + out, back)])
def jaws():
    g = Kit(lm=0)
    with g.at(JX, G + .13, JZ, ry=JRY):
        base = nose(-.35); n = len(base); s = np.r_[0, np.cumsum(np.hypot(*np.diff(base, axis=0).T))]; T = s[-1]; k = 11; at = lambda t: np.array([np.interp(t, s, base[:, 0]), np.interp(t, s, base[:, 1])])
        for i in range(k):                                                                           # the arcade on the ground: flat arches from pier to pier, round the nose
            p, q = at(T * (k - i) / k), at(T * (k - i - 1) / k); L = float(np.hypot(*(q - p)))
            with g.at(q[0], 0, q[1], ry=math.degrees(math.atan2(-(p - q)[1], (p - q)[0]))): wall(g, L, 4.1, [hole(L / 2, 0, L - .9, 3.35, 'low', 11)], .5, 'm_cream', back=True)
        inn = nose(-3.0)
        si = np.r_[0, np.cumsum(np.hypot(*np.diff(inn, axis=0).T))]; ai = lambda t: np.array([np.interp(t, si, inn[:, 0]), np.interp(t, si, inn[:, 1])])
        def fronts(kinds):
            m = len(kinds)
            for i, kd in enumerate(kinds):
                p, q = ai(si[-1] * (m - i) / m), ai(si[-1] * (m - i - 1) / m); L = float(np.hypot(*(q - p)))
                with g.at(q[0], 0, q[1], ry=math.degrees(math.atan2(-(p - q)[1], (p - q)[0]))): under(g, 0, .12, L, 3.7, kd)
        with times(g, None, '2010-08-31', 'jaws'): fronts(['gift', 'photo', 'eat', 'suit', 'suit', 'suit', 'suit', 'gift', 'roll'])
        with times(g, '2010-09-01', None, 'jaws'): fronts(['clock', 'clock', 'eat', 'shoe', 'shoe', 'shoe', 'shoe', 'clock', 'cafe'])
        shelf(g, nose(-3.0), nose(1.7), .1, 'm_stone'); shelf(g, nose(-3.1), nose(.3), 3.72, 'm_cream', up=False)
        Y = [4.05, 7.55, 10.95, 14.3, 17.6]; O = [1.5, 1.0, .55, .15, -.3]; h = 1.12
        for f, (y, o) in enumerate(zip(Y, O)):
            lo, hi, inr = nose(o - .5), nose(o), nose(o - .22); shelf(g, nose(o - 2.6), lo, y, 'm_cream', up=False); strip(g, lo, y, y + .34, 'm_cream', P1=nose(o - .06)); strip(g, nose(o - .06), y + .34, y + h, 'm_cream', P1=hi); shelf(g, inr, hi, y + h, 'm_cream'); strip(g, inr[::-1], y + .32, y + h, 'm_cream'); shelf(g, nose(o - 3.4), inr, y + .32, 'm_grey')
            rl = nose(o - .12); strip(g, rl[1:-1], y + h, y + h + .62, 'm_bars'); top = Y[f + 1] if f < 4 else 20.7; wl = nose(o - 3.0); strip(g, wl, y + .32, top, 's_terrace', (0, 0, 4, 1))
            [g.cyl((*(c := nose(o - 1.1))[j, :1], y + .3, c[j, 1]), (c[j, 0], top, c[j, 1]), .24, 'm_cream', n=10, caps=False) for j in (1, 4, 8, 11, 14, 17, 21, 24, 27) if j < n]
        r = nose(-1.5); shelf(g, nose(-8.0, R=6.4), r, 20.7, 'm_cream', up=False); g.extrude([tuple(p) for p in nose(-1.5)], 20.7, 21.05, 'm_cream'); strip(g, nose(-1.55)[1:-1], 21.05, 21.7, 'm_bars')
        g.box(-8, 4, -19.3, 8, 20.7, -6.5, 'm_cream', skip='yY')                                          # the core behind the floors
        with g.at(11.0, 0, -12.6, ry=84):                                                            # the glazed stair on the lake's side
            g.box(-6.4, 4.0, -.9, 6.4, 20.7, .2, 'm_glassd'); [g.box(x - .06, 4.0, .2, x + .06, 20.7, .26, 'm_iron') for x in np.linspace(-6.4, 6.4, 9)]; [g.box(-6.4, y - .05, .2, 6.4, y + .05, .26, 'm_iron') for y in np.arange(5.7, 20.6, 1.65)]; g.box(-6.8, 20.3, -1.2, 6.8, 21.2, .5, 'm_cream')
        q = np.random.default_rng(6)
        for x, z in ((-6, -3.5), (-3.4, -1.6), (3.0, -1.6), (5.8, -3.4), (7.2, -7), (-7, -7.5)):                # trees in pots on the roof
            turned(g, x, z, [(.3, 21.05), (.42, 21.6), (.02, 21.55)], 'm_rock'); g.cyl((x, 21.5, z), (x + .1, 23.2, z), .05, 'm_wood', n=5, caps=False); [g.ball(x + q.uniform(-.5, .5), 23.0 + q.uniform(-.4, .7), z + q.uniform(-.5, .5), q.uniform(.35, .6), 'm_leaf', 7, 5) for _ in range(5)]
        g.cyl((0, 21, -2.4), (0, 25.2, -2.4), .035, 'm_white', n=6, caps=False); g.quad((.05, 24.1, -2.4), (1.55, 24.2, -2.3), (1.55, 25.2, -2.3), (.05, 25.1, -2.4), 'm_flag', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], two=True)
        for f, j, d in ((2, 5, .8), (2, 20, .8), (3, 3, .7), (3, 23, .7), (4, 7, .9), (4, 18, .9)):               # yellow parasols at the edge of the terraces
            c = nose(O[f] - d); x, z = c[min(j, len(c) - 1)]; yb = Y[f] + .32; g.cyl((x, yb, z), (x, yb + 2.2, z), .025, 'm_steel', n=5, caps=False)
            with g.at(x, 0, z): g.lathe([(1.05, yb + 1.85), (.5, yb + 2.12), (.02, yb + 2.25)], 'm_para', 8)
        # what hung on the bands
        def sign(f, i, w=8.6, m=.18, lift=.1, mat='l_jaws', hh=None, front=None):
            o = O[f] + .05; P = nose(o); ss = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; mid = ss[-1] / 2 + (front or 0); t = np.linspace(mid - w / 2, mid + w / 2, 15); L_ = np.stack([np.interp(t, ss, P[:, 0]), np.interp(t, ss, P[:, 1])], 1); y = Y[f] + (.34 if hh is None else .3) + lift; strip(g, L_, y, y + (hh or .68), mat, row(i, 10))
        with times(g, None, '2005-12-31', 'signs'): sign(0, 9, 13, hh=.8); sign(4, 0, 6.6); sign(2, 2, 5)
        with times(g, '2006-01-01', '2010-08-31', 'signs'): sign(0, 4, 15.5, hh=.8); sign(1, 3, 5.2, hh=1.05, lift=0); sign(2, 2, 6.4); sign(3, 1, 7.4); sign(4, 0, 7.4)
        with times(g, '2010-09-01', '2014-12-31', 'signs'): sign(0, 7, 8.6, hh=.82); sign(1, 6, 7.4); sign(2, 2, 6.4); sign(3, 5, 6.4, hh=.8); sign(4, 0, 7.4); [strip(g, nose(O[0] + .06)[a:b], Y[0] + .1, Y[0] + 1.12, 'm_fringe') for a, b in ((2, 9), (n - 9, n - 2))]
        with times(g, '2015-01-01', None, 'signs'): sign(0, 7, 8.6, hh=.82); sign(1, 6, 7.4); sign(2, 8, 5.0); sign(3, 5, 6.4, hh=.8); sign(4, 8, 5.6); [g.ball(p[0], Y[3] + 1.5 + q.uniform(-.2, .3), p[1], q.uniform(.4, .7), 'm_leaf', 7, 5) for p in nose(O[3] - .5)[4:-4:2]]
    return g
PS, PN = (3286.8, -1358.4), (3266.0, -1400.4)
def longhouse():
    """the long house between Hàng Gai and Lê Thái Tổ: two storeys of cream plaster with a tiled terrace to 2009; then white, with floors that step back; from 2013 a mansard over all"""
    g = Kit(lm=0); x, z, ry, L = at_plan(PS, PN); n = 11; b = L / n; D = 14.6
    with g.at(x, G + .13, z, ry=ry):
        def block(x0, x1, y0, y1, z0, z1, mat): g.box(x0, y0, z0, x1, y1, z1, mat, skip='y')
        block(.4, L, 0, 9.6, -D, -.62, 'm_cream')
        def storeys(wallm, kinds, trimm):
            for i in range(n):
                x0 = i * b
                with g.at(x0, 0, 0):
                    wall(g, b, 4.55, [hole(b / 2, 0, b - .7, 3.9, 'flat')], .45, wallm, back=False); shop(g, .35, .06, b - .35, 3.9, kinds[i % len(kinds)], -.4)
                    with g.at(0, 4.55, 0): h = hole(b / 2, .55, 1.75, 3.0, 'round', 11); wall(g, b, 4.5, [h], .35, wallm, back=False, fill='m_sash', deep=.3); g.box(b / 2 - 1.15, .42, 0, b / 2 + 1.15, .55, .16, trimm)
                    g.box(-.24, 4.55, 0, .24, 9.05, .14, trimm); g.box(-.3, 8.6, 0, .3, 8.85, .2, trimm); g.box(-.24, 0, 0, .24, 4.1, .1, trimm)
            g.box(L - .24, 0, 0, L, 9.05, .14, trimm); g.box(-.1, 4.3, 0, L + .1, 4.6, .24, trimm); g.box(-.15, 9.05, -.5, L + .15, 9.3, .42, trimm); g.box(-.1, 9.3, -.45, L + .1, 9.55, .25, trimm)
            with g.at(L, 0, 0, ry=90): wall(g, D, 9.55, [hole(D * f, 5.1, 1.5, 2.8, 'round') for f in (.2, .5, .8)], .3, wallm, back=False, fill='m_sash', deep=.25); [shop(g, D * k / 2 + .3, .06, D * (k + 1) / 2 - .3, 3.9, kd, .03) for k, kd in enumerate(('gift', 'cafe'))]
            with g.at(0, 0, -D, ry=-90):                                                             # its end beside number 2: a door, a cabinet of the electricity, a fridge of drinks and a shelf by the door, the boxes of the air conditioning
                wall(g, D, 9.55, [hole(D - 2.6, 5.3, 1.3, 2.1, 'flat'), hole(D - 7.4, .1, 1.7, 2.9, 'flat'), hole(D - 7.4, 5.3, .9, 2.4, 'round')], .3, 'm_endw', back=False, fill=['m_sash', 'm_dark', 'm_sash'], deep=.2); g.box(D - 3.4, 5.1, 0, D - 1.8, 5.25, .35, 'm_endw'); [g.quad((a, .1, .05 + .5 * k), (a + .8, .1, .05), (a + .8, 2.9, .05), (a, 2.9, .05 + .5 * k), 'm_bars') for a, k in ((D - 9.2, 1), (D - 6.45, 0))]
                g.box(D - 4.0, 0, .02, D - 1.5, 1.55, .62, 'mt#3a2c26'); g.box(D - 3.1, .85, .62, D - 2.5, 1.2, .64, 'mt#ece6dc'); g.box(D - 6.0, 0, .05, D - 5.3, 1.9, .7, 'mt#c0201c'); g.box(D - 5.93, .35, .7, D - 5.37, 1.6, .72, 'mt#b8d4dc'); g.box(D - 5.0, 0, .05, D - 4.3, 1.7, .4, 'm_wood'); [g.box(D - 4.95 + .16 * i, .25 + .42 * j, .4, D - 4.84 + .16 * i, .52 + .42 * j, .44, 'mt' + ('#d8a03a', '#4a8ab8', '#d8d2c0', '#a83a2a', '#5a8a4a')[(3 * i + j) % 5]) for i in range(4) for j in range(4)]
                [(g.box(a, y, .04, a + .85, y + .62, .42, 'mt#d8d6ce'), g.quad((a + .1, y + .08, .43), (a + .6, y + .08, .43), (a + .6, y + .56, .43), (a + .1, y + .56, .43), 'm_dark')) for a, y in ((D - 4.6, 3.5), (D - 1.7, 3.3), (D - 5.6, 6.9))]; [g.tube([(D - 9.5, y, .06), (D - 5, y - .25, .08), (D - .1, y + .1, .06)], .02, 'm_dark', n=4) for y in (4.6, 4.75, 5.0)]
        with times(g, None, '2009-05-31', 'long'):
            storeys('m_yellow', ['photo', 'photo', 'clock', 'photo', 'gift', 'eat', 'eat', 'eat', 'ice', 'gift', 'silk'], 'm_cream'); rail(g, [(0, 0), (L, 0)], h=.95, mat='m_cream', every=b / 2, y=9.55); g.box(-.1, 12.4, -7.2, L + .1, 12.5, .9, 'm_eave')
            with g.at(L / 2, 12.5, -3.1): g.quad((-L / 2 - .2, 0, 4.0), (L / 2 + .2, 0, 4.0), (L / 2 + .2, 1.9, .2), (-L / 2 - .2, 1.9, .2), 'm_roofred', uv=[[0, 0], [L, 0], [L, 4.2], [0, 4.2]]); g.quad((L / 2 + .2, 0, -4.2), (-L / 2 - .2, 0, -4.2), (-L / 2 - .2, 1.9, .2), (L / 2 + .2, 1.9, .2), 'm_roofred', uv=[[0, 0], [L, 0], [L, 4.2], [0, 4.2]])
            [g.cyl((x_, 9.5, .3), (x_, 12.45, .3), .07, 'm_iron', n=6, caps=False) for x_ in np.linspace(.2, L - .2, 12)]; g.quad((0, 9.6, -4.4), (L, 9.6, -4.4), (L, 12.4, -4.4), (0, 12.4, -4.4), 's_terrace', uv=[[0, 0], [4, 0], [4, 1], [0, 1]]); board(g, b * .2, 4.0, b * 4.8, 4.62, 'l_long', row(0, 8), .27); board(g, b * 5.1, 4.0, b * 8.9, 4.62, 'l_long', row(1, 8), .27); board(g, L * .28, 12.5, L * .78, 13.5, 'l_long', row(6, 8), 1.0)
        K2 = ['photo', 'photo', 'photo', 'bank', 'fast', 'fast', 'eat', 'cafe', 'eat', 'cafe', 'ice']
        with times(g, '2009-06-01', None, 'long'):
            storeys('m_newwhite', K2, 'm_newwhite'); strip(g, np.array([(0, .1), (L, .1)]), 9.55, 10.5, 'm_bars'); g.quad((0, 9.6, -3.0), (L, 9.6, -3.0), (L, 12.9, -3.0), (0, 12.9, -3.0), 's_terrace', uv=[[0, 0], [4, 0], [4, 1], [0, 1]]); g.box(0, 12.85, -D, L, 13.1, -2.6, 'm_newwhite'); g.box(b * 4.15, 4.7, .15, b * 5.0, 8.3, .32, 'm_red')
            [g.box(x_, 12.35, -2.9, x_ + .1, 12.55, .5, 'm_wood') for x_ in np.linspace(0, L - .1, 48)]; g.box(0, 12.2, .2, L, 12.35, .35, 'm_wood'); [g.cyl((x_, 9.5, .28), (x_, 12.3, .28), .06, 'm_wood', n=6, caps=False) for x_ in np.linspace(.2, L - .2, 12)]
            for i in range(n):                                                                            # the third floor, set back
                with g.at(i * b, 13.1, -3.4): wall(g, b, 3.1, [hole(b * f, .5, 1.3, 1.9, 'flat') for f in (.27, .73)], .3, 'm_newwhite', back=False, fill='m_sash', deep=.25); g.box(-.16, 0, 0, .16, 3.1, .1, 'm_newwhite')
            g.box(-.1, 16.2, -D, L + .1, 16.45, -3.1, 'm_newwhite'); block(0, L, 13.1, 16.2, -D, -3.7, 'm_newwhite'); board(g, b * .3, 4.05, b * 3.4, 4.6, 'l_long', row(0, 8), .27); board(g, b * 7.2, 4.05, b * 9.4, 4.6, 'l_long', row(3, 8), .27)
        with times(g, '2009-06-01', '2013-05-31', 'long'): g.box(b * 3, 16.45, -D, b * 8, 19.2, -4.8, 'm_newwhite', skip='y'); [g.quad((b * 3 + b * k + .4, 16.9, -4.76), (b * 4 + b * k - .4, 16.9, -4.76), (b * 4 + b * k - .4, 18.6, -4.76), (b * 3 + b * k + .4, 18.6, -4.76), 'm_sash', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for k in range(5)]
        with times(g, '2010-01-01', '2010-12-31', 'long'): board(g, b * 1.2, 9.7, b * 9.8, 10.55, 'l_long', row(5, 8), .22)
        with times(g, '2013-06-01', None, 'long'):
            for i in range(n):
                with g.at(i * b, 16.45, -3.6): wall(g, b, 3.1, [hole(b * f, .45, 1.3, 1.95, 'flat') for f in (.27, .73)], .3, 'm_newwhite', back=False, fill='m_sash', deep=.25); g.box(-.16, 0, 0, .16, 3.1, .1, 'm_newwhite')
            block(0, L, 16.45, 19.55, -D, -3.9, 'm_newwhite'); g.box(-.1, 19.5, -D, L + .1, 19.75, -3.2, 'm_newwhite'); g.X.append(g.X[-1] @ np.array([[1, 0, 0, 0], [0, 1, 0, 3.3], [0, 0, 1, 0], [0, 0, 0, 1.]]))
            z0 = -3.6; [g.quad((i * b, 16.45, z0), ((i + 1) * b, 16.45, z0), ((i + 1) * b, 19.3, z0 - 1.1), (i * b, 19.3, z0 - 1.1), 'm_slate', uv=[[0, 0], [b, 0], [b, 3], [0, 3]]) for i in range(n)]; g.box(0, 19.25, -D, L, 19.5, z0 - .9, 'm_newwhite'); g.quad((L, 16.45, z0), (L, 16.45, -D), (L, 19.3, -D), (L, 19.3, z0 - 1.1), 'm_slate'); g.quad((0, 16.45, -D), (0, 16.45, z0), (0, 19.3, z0 - 1.1), (0, 19.3, -D), 'm_slate')
            for i in range(n):
                with g.at(i * b + b / 2 - .85, 16.6, z0 + .1): wall(g, 1.7, 2.3, [hole(.85, .25, 1.15, 1.75, 'round')], .2, 'm_newwhite', back=False, fill='m_sash', deep=.15, outline=[(0, 0), (1.7, 0)] + [(.85 + .85 * math.cos(a), 1.45 + .85 * math.sin(a)) for a in np.linspace(0, math.pi, 11)]); g.box(0, 0, -1.0, .05, 1.5, 0, 'm_newwhite'); g.box(1.65, 0, -1.0, 1.7, 1.5, 0, 'm_newwhite')
            g.X.pop(); board(g, b * 5.6, 12.75, b * 8.2, 13.6, 'l_long', row(4, 8), -2.2)
            for i in range(n): g.quad((i * b + .2, 3.75, 1.35), ((i + 1) * b - .2, 3.75, 1.35), ((i + 1) * b - .2, 4.3, .2), (i * b + .2, 4.3, .2), 'm_awning', uv=[[0, 0], [b, 0], [b, 1.2], [0, 1.2]], two=True) if i > 4 else None
    return g
FX, FZ = 3299.3, -1385.4
def fountain():
    g = Kit(lm=0)
    with g.at(FX, G, FZ):
        R = 7.4; a = np.arange(40) * math.pi / 20; stop(g, [(4.7 * math.cos(t), 4.7 * math.sin(t)) for t in a], .8, closed=True); g.lathe([(R, 0), (R, .17), (R - .3, .17)], 'g_kerb', 40, sharp=(1,)); g.disc(R - .28, .165, 'g_hex', 40)
        g.lathe([(4.15, .16), (4.15, .62), (3.75, .62), (3.75, .3)], 'm_stone', 36, sharp=(1, 2)); g.disc(3.8, .42, 'm_pool', 36); g.lathe([(2.55, .3), (2.5, 1.0), (2.28, 1.0), (2.28, .8)], 'm_grey', 30, sharp=(1, 2)); g.disc(2.3, .9, 'm_pool', 30)
        g.lathe([(.5, .8), (.34, 1.05), (.3, 1.5), (.5, 1.62), (1.2, 1.86), (1.24, 1.96), (1.1, 1.93), (.3, 1.86), (.22, 2.3), (.36, 2.42), (.82, 2.58), (.86, 2.67), (.74, 2.64), (.18, 2.6), (.14, 2.95), (.24, 3.03), (.5, 3.13), (.52, 3.2), (.4, 3.18), (.1, 3.2), (.02, 3.45)], 'm_grey', 20)
        q = np.random.default_rng(1)
        for r0, r1, y0, y1, h, m in ((.05, .8, 3.4, 2.6, .5, 8), (.75, 1.9, 2.65, .9, .55, 14), (3.4, 2.4, .45, .95, 1.5, 18)):      # the jets
            for a in np.arange(m) / m * 2 * math.pi: t = np.linspace(0, 1, 7); g.tube([(math.cos(a) * (r0 + (r1 - r0) * s), y0 + (y1 - y0) * s + 4 * h * s * (1 - s), math.sin(a) * (r0 + (r1 - r0) * s)) for s in t], .022, 'm_jet', n=4, caps=False)
        with times(g, None, '2013-12-31', 'pool'):
            a = np.linspace(0, 2 * math.pi, 49); strip(g, np.stack([4.95 * np.cos(a), -4.95 * np.sin(a)], 1), .17, 1.22, 'm_railg'); [g.cyl((4.95 * math.cos(t), .16, 4.95 * math.sin(t)), (4.95 * math.cos(t), 1.34, 4.95 * math.sin(t)), .045, 'm_teal', n=6) for t in np.arange(16) * math.pi / 8]
            for t in np.arange(5) / 5 * 2 * math.pi + .3: lamp(g, 6.5 * math.cos(t), 6.5 * math.sin(t), 3.3, y=.16)
        with times(g, '2014-01-01', None, 'pool'):
            g.lathe([(5.35, .16), (5.32, .55), (4.3, .6), (4.25, .3)], 'g_bed', 40, sharp=(1, 2)); g.lathe([(5.5, .16), (5.5, .3), (5.33, .3)], 'm_white', 40, sharp=(1,))
            for t in np.arange(6) / 6 * 2 * math.pi + .3: lamp(g, 6.5 * math.cos(t), 6.5 * math.sin(t), 3.5, 'm_iron', y=.16, globe=.14)
        # white hatching round the island
        for k in range(16):
            t = 2.2 + k * .115; c, s = math.cos(t), math.sin(t); r0, r1 = 8.6, 8.6 + 3.2 + 1.9 * math.sin(k * .2); w = .11; d = np.array([-s, c]); p = np.array([c, s]); e = p * .5 + d * .85; e /= np.hypot(*e); a_, b_ = p * r0, p * r0 + e * (r1 - r0) * 1.6; f = np.array([-e[1], e[0]]) * w; P = [a_ - f, a_ + f, b_ + f, b_ - f]; P = [(float(u), .014, float(v)) for u, v in P]; n_ = np.cross(np.subtract(P[1], P[0]), np.subtract(P[3], P[0]))[1]; g.quad(*(P if n_ > 0 else P[::-1]), 'm_mark')
    return g
M.update(m_endw=dict(map='limewash', color='#f8ecc4', tile=[3., 3.], rough=.9), m_flag=dict(map='m_flag', color='#ffffff', tile=[1, 1], clamp=True, two=True, rough=.8), m_para=dict(color='#e8a02a', rough=.8, two=True), m_fringe=dict(map='m_fringe', color='#ffffff', tile=[1, 1], alpha='cut', two=True, rough=.4), m_slate=dict(map='m_ngoi', color='#8a96a4', tile=[1.0, 1.0], rough=.7), m_awning=dict(color='#8a4030', rough=.9, two=True), m_pool=dict(color='#4a6660', rough=.1), m_jet=dict(color='#eef4f6', rough=.3, opacity=.5, emi=(.55, .35, .75)), m_mark=dict(color='#d8d6cc', rough=.9), g_kerb=dict(map='g_kerb', color='#ffffff', tile=[1.2, 1.2], rough=.9))
ALL = dict(ca_map=(jaws, 2.2), long_van=(longhouse, 4.5), dai_phun_nuoc=(fountain, 2.5))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut)
