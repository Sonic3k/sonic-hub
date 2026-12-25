"""Đội Cấn, from the mouth of ngõ 294 to where it opens on Liễu Giai (x -560…-388 of the frame). 14: out of the street pictures of October 2014 and April 2017, house by house; 98: the same plots, lower (from the satellite pictures of 2000 and 2002: roofs only, so the fronts are guessed)"""
from houses import *; from gr import *; import rings
EXT = rings.EXT
# (the last points follow the mouth of the lane, whose own set begins there: rings.NBN)
def ring(): return P_(EXT).difference(P_(rings.NBN).buffer(.05))
def S(k, xe, z): return k.at(xe, 0, z, ry=180)                                # the south side's fronts look north: x from their east end to the west
def N(k, xw, z): return k.at(xw, 0, z)                                        # the north side's look south: x from their west end to the east
def zs(x): return np.interp(x, [-530, -512, -480, -437, -388], [-150.4, -155.2, -156.4, -155.8, -152.2])          # the line the fronts stand on
def zn(x): return np.interp(x, [-556, -530, -500, -470, -436, -390], [-174.6, -172.6, -172.4, -171.2, -169.8, -168.8])
def xacu(k, x, z, h, r, seed, n=620, th=.42, white=True, lean=(0, 0), kind='broad', size=1.25, tint='#c8d2b0', bare=.42):
    """a street tree with its foot whitewashed"""
    tree(k, x, z, 0, h, r, n, kind, size, seed=seed, trunk=th, bare=bare, lean=lean, tint=tint, lumps=8)
    if white: k.lathe if 0 else None; k.cyl((x, .13, z), (x + lean[0] * .08, 1.25, z + lean[1] * .08), th * 1.10, 'barkw', n=12, caps=False)
def postc(k, x, z, h=8.4, box_=True, ry=0, y=.13):
    """a square concrete post with meters, loops of wire and a cabinet"""
    k.box(x - .14, y, z - .14, x + .14, h, z + .14, 'concrete#a59c8e', lm=8)
    if box_:
        with k.at(x, 0, z, ry=ry):
            for i, (a, b) in enumerate(((-.42, 2.4), (.06, 2.4), (-.42, 2.95), (.06, 2.95))): k.box(a, b, .14, a + .36, b + .46, .36, 'pl#d2cbb6', lm=6); k.box(a + .08, b + .14, .361, a + .28, b + .36, .365, 'gl#39434a', lm=0)
    g = np.random.default_rng(int(abs(x * 7 + z * 3)))
    for i in range(3): r = g.uniform(.25, .42); y0 = h - 1.6 - i * .25; k.tube([(x + r * np.cos(a), y0 - r + r * np.sin(a), z + .22 + .02 * i) for a in np.linspace(0, 6.283, 13)], .020, 'mt#17171a', n=4, caps=False)
def cables(k, P, n=9, seed=1, sag=.45, spread=.32):
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])): wires(k, a, b, n, sag, .013, spread, seed + i)
def parked(k, P, seed=1):
    g = np.random.default_rng(seed)
    for x, z, a in P:
        with k.at(x, .13, z, ry=a + g.uniform(-8, 8)): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#e4e2da', '#3a3f44', '#5a1a24', '#2a4a3a', '#c9c6be']), g.choice(['wave', 'wave', 'scooter']))
def crates(k, W, seed, cols=('e8862a', 'd23a2a', 'e8c23a', '7ab23a', 'c8d86a', 'a83a4a')):
    """fruit in crates on a sloping stand"""
    g = np.random.default_rng(seed); n = max(1, int(W / .5))
    for r in range(3):
        y, z = .25 + r * .24, .9 - r * .42
        for i in range(n): c = g.choice(cols); a = i * W / n; k.box(a + .02, y - .12, z - .4, a + W / n - .02, y, z, 'mt#b08a58', lm=0); k.sheet(lambda u, v, a=a, y=y, z=z: np.array([a + .05 + (W / n - .1) * u, y + .02 + .05 * np.sin(u * 14 + v * 3) ** 2 + .04 * np.sin(v * 13) ** 2, z - .02 - .36 * v]), 8, 4, 'gl#' + c, lm=0)
def gate_arch(k, W, h, r, mat, SG=None, sign=None, D=5.):
    """a market's gate: two posts, a half barrel of sheet iron going in behind"""
    for x in (0, W): k.box(x - .16, 0, -.2, x + .16, h, .2, 'stucco#b9b2a2', lm=8)
    a = np.linspace(0, np.pi, 11); k.net(np.array([[(W / 2 - (W / 2 + .1) * np.cos(q), h + r * np.sin(q), z) for q in a] for z in (.3, -D)]), mat, lm=6); k.net(np.array([[(W / 2 - (W / 2 + .1) * np.cos(q), h + r * np.sin(q), z) for q in a[::-1]] for z in (.3, -D)]), mat, lm=5); [k.tube([(W / 2 - (W / 2 + .1) * np.cos(q), h + r * np.sin(q), z) for q in a], .035, 'mt#2c5a48', n=4) for z in (.3, -D / 2, -D)]; [k.cyl((x, h * (.2 if 0 else 1), .28), (x, h + r * np.sqrt(max(0, 1 - ((x - W / 2) / (W / 2 + .1)) ** 2)), .28), .012, 'mt#2c5a48', n=4) for x in np.linspace(.3, W - .3, 7)]
    if SG: SG.put(k, sign, .1, h - .1, .34, w=W - .2, lm=12, thick=.05)
def ground(k, SG, era):
    R = ring(); road = city(0).intersection(R); wk = R.difference(city(0)); m = 'hexpave' if era == '14' else 'pave#b9b0a0'
    lay(k, road, 0, 'asphalt#c4c1ba' if era == '14' else 'asphalt#b5b0a6', 6); walk(k, wk, city(0), m, kerb='concrete#b4ada0', lm=8)
    if era == '14':
        for x0, x1 in ((-516, -470), (-462, -400)):
            c = [(x, (np.interp(x, [-512, -500, -476, -452, -428, -404], [-162.8, -164.8, -165.1, -162.8, -160.9, -159.8]))) for x in np.arange(x0, x1, 8.)]
            for a, b in zip(c[:-1], c[1:]): dashes(k, a, b, .11, 1.6, 9)
    for x in np.arange(-520, -392, 26.): z = np.interp(x, [-512, -500, -476, -452, -428, -404], [-159.3, -161.3, -161.6, -159.4, -157.5, -156.4]); k.box(x - .45, .001, z - .55, x + .45, .008, z - .15, 'mt#3c3a36', lm=0); 
    for x, z in ((-498, -166.), (-455, -163.4), (-420, -161.2)): k.disc if 0 else flat(k, [(x + .36 * np.cos(a), z + .36 * np.sin(a)) for a in np.linspace(0, 6.283, 17)[:-1]], .006, 'mt#4a4844', 0)
def south14(k, SG):
    g = np.random.default_rng(4); T = lambda xe, W, *a, **q: _t(k, S, zs, xe, W, SG, *a, **q)
    # the wide lane at -436…-446: a guard's box, a low shop under a blue sheet
    with S(k, -443.2, -152.2):
        a = [(1.5 + 1.35 * np.cos(q), -1.4 + 1.35 * np.sin(q)) for q in np.linspace(np.pi / 8, 2 * np.pi + np.pi / 8, 9)[:-1]]
        for p, q in zip(a, a[1:] + a[:1]): d = np.array(q) - p; L_ = np.hypot(*d); 
        for p, q in zip(a, a[1:] + a[:1]): skin(k, [(p[0], .13, p[1]), (q[0], .13, q[1]), (q[0], 2.5, q[1]), (p[0], 2.5, p[1])], None, (p[0] * 2 - 1.5, 1, p[1] * 2 + 1.4), 'stucco#e2e2dc', 8); m_ = (np.array(p) + q) / 2; o = nrm(m_ - np.array([1.5, -1.4])) * .012; e = (np.array(q) - p) * .36; skin(k, [(m_[0] - e[0] + o[0], 1.1, m_[1] - e[1] + o[1]), (m_[0] + e[0] + o[0], 1.1, m_[1] + e[1] + o[1]), (m_[0] + e[0] + o[0], 2.1, m_[1] + e[1] + o[1]), (m_[0] - e[0] + o[0], 2.1, m_[1] - e[1] + o[1])], None, (p[0] * 2 - 1.5, 1, p[1] * 2 + 1.4), 'gl#5a6a70', 0)
        k.lathe if 0 else None; [skin(k, [(p[0] * 1.15 - .22, 2.5, p[1] * 1.15 + .2), (q[0] * 1.15 - .22, 2.5, q[1] * 1.15 + .2), (1.5, 3.3, -1.4)], None, (p[0] * 2 - 1.5, 9, p[1] * 2 + 1.4), 'tin#6a8a80', 5) for p, q in zip(a, a[1:] + a[:1])]
    with S(k, -446.4, -152.0): tube(k, 3.4, 8, 1, '#d8d4c4', '#e8e4d8', 'goods', 3.2, 3.2, top='flat', seed=61, SG=SG, sign='xemay', awn=dict(y=2.75, out=1.6, drop=.5, mat='cloth2#4a8ab8'))
    T(-449.8, 7.3, 5, '#a86a4c', '#c08a6a', 'glass', [dict(k='wide', fr='mt#cfd0cc'), dict(k='wide', fr='mt#cfd0cc')], sign='nganhang', wall='granite', top='flat', gq=dict(fr='me#c0c4c6'), sy=3.05, h0=4.2)
    T(-457.1, 5.6, 5, '#c4ccd0', '#dfe4e4', 'roll', [dict(k='win', n=2, w=1.5, gr='mt#6a6e70'), dict(k='win', n=2, w=1.35)], sign='thoitrang', sy=2.95)
    T(-462.8, 5.4, 4, '#b8553c', '#e6e2d8', 'goods', [dict(k='balc', rail='bars', out=.9), dict(k='balc', rail='balus', out=.9)], sign='thuviet', sy=2.75, wall='brick', gq=dict(in_='stucco#e8e4da'))
    T(-468.3, 3.8, 2, '#c9c2b2', '#d8d2c2', 'goods', [dict(k='cage', out=.8, rm='mt#6a6e6c')], sign='quatang', sy=2.7, top='flat')
    T(-472.2, 4.3, 3, '#b0a898', '#c8c2b4', 'goods', [dict(k='wide', fr='pl#c9cbc6', gr='mt#5a5c58'), dict(k='balc', rail='bars', out=.8, wash=1)], sign='banhmi', sy=2.75, wall='greywash')
    T(-476.6, 4.6, 4, '#d6dcd8', '#e8ece8', 'roll', [dict(k='win', n=1, w=2.2), dict(k='balc', rail='bars', out=.8)], sign='dienthoai', sy=2.7, gq=dict(c='#4a9a62'))
    T(-481.3, 4.4, 3, '#e6d2a4', '#a86a44', 'roll', [dict(k='shut', n=1, w=1.5, dc='mt#6a3a26'), dict(k='balc', rail='balus', out=.35, dc='mt#6a3a26')], sign=None, awn=dict(y=2.8, out=1.4, drop=.42, mat='cloth2#e2b23a'), top='pitch', gq=dict(c='#b9aa84')); _hem(k, SG, -481.3, 4.4, 'buncha')
    T(-485.8, 7.4, 4, '#9fbfd2', '#dfe8ec', 'roll', [dict(k='loggia', rail='balus', dc='mt#7a5a44'), dict(k='loggia', rail='balus', dc='mt#7a5a44', wash=1, ac=1)], awn=dict(y=2.8, out=1.5, drop=.45, mat='cloth2#e2b23a'), top='flat', gq=dict(c='#a89a80')); _hem(k, SG, -487.3, 4.4, 'pho280')
    T(-493.4, 5.7, 2, '#d8a83c', '#c8b890', 'eat', [dict(k='win', n=2, fr='mt#6a3a26', gr='mt#4a4640', w=1.)], awn=dict(y=2.7, out=1.5, drop=.55, mat='awn#8a5a34'), wall='ochrewall', top='pitch', h0=3.2); _hem(k, SG, -494.2, 3.6, 'comrang')
    with S(k, -499.2, zs(-504)):                                              # the garage: open from side to side, a gable of iron behind, tyres and motorbikes
        W = 10.6; k.box(0, 0, -.2, .25, 3.4, 0, 'stucco#b9b2a0', lm=8); k.box(W - .25, 0, -.2, W, 3.4, 0, 'stucco#b9b2a0', lm=8); k.quad((0, .14, 0), (W, .14, 0), (W, .14, -8), (0, .14, -8), 'oldcement#8a847a', lm=8); k.panel((0, 0, -8), (1, 0, 0), (0, 1, 0), W, 4.2, 'greywash#b8b0a0', lm=6); k.panel((0, 0, 0), (0, 0, -1), (0, 1, 0), 8, 4.2, 'greywash#a8a294', lm=6); k.panel((W, 0, -8), (0, 0, 1), (0, 1, 0), 8, 4.2, 'greywash#a8a294', lm=6); gable(k, 0, -8, W, 0, 4.0, 1.7, 'tin#a08a7a', along='z', over=.2, wall='tin#8a8e8c', lm=5); k.quad((0, 4., -8), (W, 4., -8), (W, 4., 0), (0, 4., 0), 'mt#4a443c', lm=4); goods(k, .3, .3, 5., 2.3, -7.9, g, mat='parts'); goods(k, 5.4, .3, W - .3, 2.3, -7.9, g, mat='parts')
        with k.at(.02, 0, -1., ry=90): goods(k, 0, .3, 5.5, 2.3, 0, g, mat='parts')
        for x, z, a in ((2.0, -2.2, 80), (4.3, -2.6, 96), (6.6, -2.2, 84), (8.6, -3.4, 60)):
            with k.at(x, .14, z, ry=a): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#d8d6ce']), g.choice(['wave', 'scooter']))
        k.box(4.2, 3.9, -3.2, 5.8, 3.95, -3.1, 'lit', lm=0); k.lamp('shop', 2, (5., 3.86, -3.15), (.7, 0, 0), (0, 0, 0), .02, 0); SG.put(k, 'suaxe', .4, 3.35, .25, w=9.6, lm=16, thick=.12, side='mt#7a7c7a'); SG.put(k, 'suaxe2', 2.2, 2.72, .27, w=6., lm=12, thick=.05)
        for x in (.3, 9.4): SG.put(k, 'bangdoc', x, .5, .1, lm=12, thick=.05)
        awning(k, .2, W - .2, 3.3, 1.2, .3, 'cloth2#8a8e88', z=.05)
    with S(k, -509.9, zs(-513)):                                               # an old grey house, a cloth hung before its upper floor, small boards beside the door
        W = 8.2; tube(k, W, 9, 3, '#c8bea6', '#b8ae98', 'door', 3.6, 3.2, [dict(k='wide', fr='mt#5a5248', gr='mt#4a4640'), dict(k='win', n=2, fr='mt#6a5a48')], wall='greywash', top='flat', seed=71, gq=dict(x0=1.6, x1=5.6, dc='mt#4a4440', n=4), par=.3); [SG.put(k, 'thuoc', x, .55, .03, lm=12, thick=.03) for x in (.55, 6.2)]; k.sheet(lambda u, v: np.array([.5 + 7.2 * u, 4.1 + 1.5 * v, .22 + .05 * np.sin(u * 30)]), 24, 1, 'cloth2#9aa39a', lm=8)
    # the last one before the open ground at the lane's mouth: low, under iron sheets, its goods in the doorway
    with k.at(-518.3, 0, -151.6, ry=180 + 9):
        tube(k, 6.8, 6.6, 1, '#d8ceb4', '#e4dcc8', 'goods', 3.2, 3.0, seed=72, top='flat', SG=SG, sign='taphoa', sy=3.52, awn=dict(y=2.95, out=1.7, drop=.45, mat='tin#8a9298'), wall='greywash', par=.25); k.box(.2, 3.45, -.2, 6.6, 4.3, -.1, 'tin#7a8488', lm=5); slope(k, [(-.2, 4.35, .3), (7.0, 4.35, .3), (7.0, 3.9, -6.6), (-.2, 3.9, -6.6)], 'tin#6a7478', 5)
        k.box(5.1, .13, 1.0, 6.3, 1.0, 1.5, 'gl#b8c4c6', lm=6); k.box(5.05, 1.0, .95, 6.35, 1.05, 1.55, 'pl#d8d4c8', lm=0); [stool(k) for _ in ()]
    tree(k, -528.6, -150.4, .13, 8.2, 3.3, 620, 'broad', 1.0, seed=77, trunk=.13, bare=.5); k.cyl((-528.6, .13, -150.4), (-528.6, 1.25, -150.4), .155, 'mt#e6e4dc', n=9)
    for x, z, a, c in ((-525.9, -147.6, 14, '#3a4048'), (-531.6, -146.6, 20, '#c4c8ca')):
        with k.at(x, .13, z, ry=a): car(k, c)
def _t(k, side, zf, x, W, SG, fl, col, trim, gk, ups, sign=None, **q):
    xm = x - W / 2 if side is S else x + W / 2; 
    with side(k, x, zf(xm)): return tube(k, W, q.pop('D', 10), fl, col, trim, gk, q.pop('h0', 3.7), q.pop('h', 3.3), ups, seed=int(abs(x * 13)) % 997, SG=SG, sign=sign, **q)
def _hem(k, SG, xe, W, s, side=S, zf=zs, y=2.12, out=1.52):
    with side(k, xe, zf(xe - W / 2)): SG.put(k, s, .0, y, out, w=W, lm=12, thick=0)
def north14(k, SG):
    g = np.random.default_rng(9); T = lambda xw, W, *a, **q: _t(k, N, zn, xw, W, SG, *a, **q)
    T(-556.2, 5.8, 2, '#c9a88a', '#d8c8b0', 'goods', [dict(k='win', n=2)], sign='sunghiep', sy=3.1, sw=6.4, top='flat', awn=dict(y=2.9, out=1.4, drop=.5, mat='cloth2#3a8ab8'))
    T(-550.3, 4.7, 4, '#a9c2cc', '#d8e2e4', 'goods', [dict(k='wide', fr='pl#dfe6e8'), dict(k='wide', fr='pl#dfe6e8', ac=1)], sign='photoA', sy=2.9, top='tin'); T(-545.5, 5.6, 1, '#c8b896', '#d8ccb0', 'goods', [dict()], sign='dochoi', sy=2.75, top='pitch', awn=dict(y=2.7, out=1.4, drop=.5, mat='awn#e0b83a'), h0=3.4)
    with N(k, -539.2, zn(-536) + .3):                                         # the little bank by the gate: cream walls, a hipped roof of tin
        W = 7.8; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 3.2, 'stucco#e2dcc0', [(1.6, 1., 2.9, 2.3), (3.6, 1., 4.9, 2.3)], lm=12); [window(k, a, 1., a + 1.3, 2.3, z=-.08, n=2, mat='pl#e8e8e2', glass='gl#3f7a6a') for a in (1.6, 3.6)]; block(k, 0, -4.2, W, 0, 0, 3.2, 'stucco#ddd6bc', None, faces='NEW', lm=5); slope(k, [(-.4, 3.1, .5), (W + .4, 3.1, .5), (W - 1.4, 4.2, -2.1), (1.4, 4.2, -2.1)], 'tin#6a6a66', 8); slope(k, [(W + .4, 3.1, .5), (W + .4, 3.1, -4.7), (W - 1.4, 4.2, -2.1)], 'tin#6a6a66', 5); slope(k, [(-.4, 3.1, -4.7), (-.4, 3.1, .5), (1.4, 4.2, -2.1)], 'tin#6a6a66', 5); SG.put(k, 'nganhang2', .4, 2.45, .3, w=6.4, lm=14, thick=.12)
        with k.at(6.4, 0, 0): k.box(0, 0, -.05, 1.1, 2.3, .06, 'pl#e6e6e2', lm=10); k.box(.15, .1, .06, .95, 2.1, .08, 'gl#5a7a86', lm=0)
    # the building company's front: granite posts, fences, two gates, flags, a stone with its name
    def post(x, h=2.5, w=.55, m='granite#a85a48'):
        with N(k, x, zn(x) + .2): k.box(0, 0, -w, w, h, 0, m, lm=12, skip='y'); k.box(-.05, h, -w - .05, w + .05, h + .12, .05, 'stucco#d8d0bc', lm=6); ell(k, (w / 2, h + .28, -w / 2), (.17, .17, .17), 'mt#e8e6de', 12, 8)
    def fence(a, b, col='mt#c9ccc6'):
        with N(k, a, zn((a + b) / 2) + .05): W = b - a; k.box(0, 0, -.2, W, .75, 0, 'stucco#b9b2a0', lm=8, skip=''); n = int(W / 2.4) + 1; [k.box(i * W / n - .12, .75, -.22, i * W / n + .12, 2.0, .02, 'stucco#c2bba8', lm=6) for i in range(1, n)]; bars(k, (0, -.1), (W, -.1), .78, 1.95, .13, col, .011)
    for x in (-531.2, -523.9, -517.0, -512.1, -505.6): post(x)
    fence(-530.6, -523.9); fence(-505.0, -496.6, 'mt#d8a83a')
    with N(k, -516.4, zn(-514.5) + .25): k.box(0, 0, -.5, 4.2, 1.9, 0, 'granite#9a5444', lm=12); SG.put(k, 'congtyda', .5, .4, .012, lm=0, thick=0); [k.cyl((x, 0, -.8), (x, 9.5, -.8), .05, 'me#b8bcc0', n=8) for x in (.6, 2.0, 3.4)]; k.net(np.array([[(2.0 + 1.5 * u, 9.3 - .95 * v - .15 * u + .06 * np.sin(u * 5), -.8 + .14 * np.sin(u * 5)) for u in np.linspace(0, 1, 7)] for v in (1, .5, 0)]), 'flag', lm=8, uv=np.array([[(u, v) for u in np.linspace(0, 1, 7)] for v in (0, .5, 1)]))
    with N(k, -512, zn(-509)): SG.put(k, 'baotang', .2, 3.2, .1, w=6.4, h=.95, lm=14, thick=.08); SG.put(k, 'chaomung', .6, 2.5, .1, w=5.4, h=.62, lm=12, thick=.02); [k.box(x, 2.5, 0, x + .08, 4.1, .08, 'mt#6a6c6a', lm=0) for x in (.1, 6.5)]
    with N(k, -523.2, zn(-520)): k.box(.1, .4, -.05, 6.1, 1.3, 0, 'chain', lm=0) if 0 else [k.box(i * .5 + .2, .1, -.05, i * .5 + .25, 1.35, 0, 'me#b8bcc0', lm=0) for i in range(12)]; [k.box(.1, y, -.06, 6.1, y + .04, .01, 'me#b8bcc0', lm=0) for y in (.3, .8, 1.3)]
    # behind the fence: a yard with cars under trees, a long yellow house under tiles
    flat(k, [(-530.5, -190), (-496.8, -190), (-496.8, -172.8), (-530.5, -172.8)], .14, 'asphalt#b0aca2', 5)
    with k.at(-506.5, .13, -188.0): block(k, 0, 0, 10, 8, 0, 3.6, 'stucco#dcbc6a', None, lm=6); gable(k, 0, 0, 10, 8, 3.6, 2.2, 'clay', over=.5, wall='stucco#dcbc6a', lm=6); [window(k, a, 1., a + 1.2, 2.4, z=8.01, n=2, mat='mt#6a4a34') for a in (1., 3.6, 6.2, 8.2)]
    for x, z, a, c in ((-527.5, -178., 88, '#c8cace'), (-524.9, -178.2, 92, '#3a3e46'), (-522.2, -184., 90, '#e8e8e4'), (-515., -183., 85, '#7a1c22')): 
        with k.at(x, .14, z, ry=a): car(k, c)
    for x, z, h, r, s, n in ((-533.0, -176.6, 11.5, 4.6, 3, 900), (-526.5, -174.6, 9.2, 3.6, 4, 620), (-521.8, -170.8, 8.6, 3.2, 5, 520), (-500.5, -177.5, 11., 5.2, 6, 950)): xacu(k, x, z, h, r, s, n, .34, white=x > -524 and x < -520, kind='broad', tint='#a8b890', size=1.1)
    # the row of small shops under the great xà cừ
    z = zn(-490); gx = np.random.default_rng(33)
    T(-496.4, 2.6, 1, '#d8c89a', '#e0d8c0', 'goods', [dict()], sign='giocha', sy=2.6, top='pitch', h0=3.3); T(-493.7, 3.0, 2, '#b9c8c4', '#d8dcd4', 'goods', [dict(k='win', n=1)], sign='haisan', sy=2.6, top='tin', h0=3.4, h=2.9); T(-490.6, 3.4, 4, '#dccfae', '#ece4cc', 'eat', [dict(k='wide', fr='pl#e8e8e2', gr='mt#d8d8d2'), dict(k='wide', fr='pl#e8e8e2')], sign='banhcuon', sy=2.6, top='flat', h0=3.5)
    T(-487.1, 3.6, 2, '#c9c0a8', '#d8d0ba', 'cloth', [dict(k='win', n=1)], sign='giay', sy=2.65, h0=3.4, top='pitch'); T(-483.4, 3.8, 3, '#d2cdbf', '#e2ded2', 'goods', [dict(k='balc', rail='bars'), dict(k='win', n=1)], sign='hoaqua', sy=2.7, awn=dict(y=2.7, out=1.7, drop=.5, mat='cloth2#3a78b0'))
    with N(k, -492.6, zn(-489) + 1.3): SG.put(k, 'banhkeo', .8, 3.35, .3, w=5.6, lm=12, thick=.05); k.sheet(lambda u, v: np.array([-.6 + 8.4 * u, 2.95 - .35 * v - .16 * np.sin(np.pi * u * 3) ** 2, .1 + 1.6 * v]), 18, 4, 'cloth2#3f7ab8', lm=8)
    with N(k, -483.2, zn(-481.6)): 
        with k.at(.3, .13, .4): crates(k, 3., 5)
    xacu(k, -489.0, -169.6, 13.5, 5.6, 21, 1050, .50, kind='broad', lean=(.7, .5), tint='#a9b792')
    # past the lane at -478…-473
    T(-472.9, 5.0, 3, '#c8b8a4', '#d6cab6', 'xep', [dict(k='balc', rail='solid', wash=1), dict(k='balc', rail='bars')], top='flat', gq=dict()); T(-467.8, 4.6, 3, '#d9dad4', '#e6e6e0', 'goods', [dict(k='cage', out=.95, rm='mt#c8ccc8'), dict(k='cage', out=.95, rm='mt#c8ccc8')], top='tin')
    with N(k, -470.2, zn(-468)): snackwall(k, .2, 6.6, .35, 2.45, .45, gx, 6); k.sheet(lambda u, v: np.array([-2.4 + 9. * u, 2.9 - .3 * v - .12 * np.sin(np.pi * u * 4) ** 2, .1 + 1.5 * v]), 18, 4, 'cloth2#3a5a9a', lm=8)
    T(-463.1, 4.0, 5, '#e2d8bc', '#efe8d4', 'cloth', [dict(k='balc', rail='bars', out=.9), dict(k='balc', rail='balus', out=.9)], sign='bactrang', sy=2.9, top='flat', awn=dict(y=2.85, out=1.3, drop=.4, mat='cloth2#5a8a6a')); T(-459., 1.5, 3, '#cfd2cc', '#dfe0da', 'goods', [dict(k='win', n=1, w=.8)], top='flat'); T(-457.4, 2.3, 3, '#8a2a2c', '#a83a3a', 'goods', [dict(k='blank')], top='flat')
    with N(k, -457.3, zn(-456)): SG.put(k, 'sonnuoc', .1, 4.0, .16, w=2.0, lm=12, thick=.12)
    T(-455., 3.2, 1, '#b8b0a0', '#c8c0b0', 'goods', [dict()], top='pitch', h0=3.1); T(-451.7, 3.2, 1, '#c0b8a4', '#cfc8b6', 'empty', [dict()], top='pitch', h0=3.2); T(-448.4, 2.5, 1, '#c9c2ac', '#d8d2be', 'goods', [dict()], sign='giochadn', sy=2.8, top='pitch', h0=3.3); T(-445.8, 3.0, 1, '#d2ccba', '#dcd8c8', 'goods', [dict()], sign='thanhtam', sy=2.7, sw=3.4, top='pitch', h0=3.3); T(-442.7, 3.4, 1, '#c8bca0', '#d8ceb4', 'glass', [dict()], sign='vang', sy=2.7, top='flat', h0=3.4); T(-439.2, 2.8, 1, '#c8c0ac', '#d8d2c0', 'goods', [dict()], sign='anhvien', sy=2.7, top='flat', h0=3.4)
    with N(k, -452.4, zn(-451)): SG.put(k, 'hqnhapkhau', .2, 2.7, .5, w=3.8, lm=12, thick=.08)
    with N(k, -451.4, zn(-450)), k.at(0, .13, .3): crates(k, 2.7, 8)
    T(-436.2, 3.4, 3, '#b8ac98', '#a89c88', 'goods', [dict(k='cage', out=1.05, rm='mt#6a5a4a', wash=1), dict(k='cage', out=1.05, rm='mt#5a6a5a')], sign='bactrang', sy=2.6, wall='greywash'); T(-432.7, 3.3, 3, '#b0a690', '#a89c88', 'xep', [dict(k='cage', out=1.05, rm='mt#5a6a5a'), dict(k='cage', out=1.05, rm='mt#6a5a4a', pots=1)], sign='giay', sy=2.6, wall='greywash')
    T(-429.3, 4.7, 3, '#dfe2dc', '#eceee8', 'goods', [dict(k='blank'), dict(k='balc', rail='bars', wash=1)], sign='nhathuoc', sy=2.75, sw=4.6)
    with N(k, -429.3, zn(-427)): SG.put(k, 'thuocxanh', .05, 4.45, .16, w=4.6, lm=12, thick=.12); goods(k, .3, .5, 1.9, 2.4, -.02 + .1, g, mat='shelf') if 0 else None
    T(-424.5, 3.4, 4, '#4a6aa8', '#dfe4ea', 'goods', [dict(k='blank'), dict(k='win', n=1)], top='flat'); T(-421.0, 6.6, 2, '#d8c8c0', '#e8dcd4', 'goods', [dict(k='blank')], sign='meb', sy=3.0, sw=6.2, top='tin', gq=dict(in_='stucco#f0ecea')); T(-414.3, 4.2, 4, '#8a8478', '#a09888', 'cloth', [dict(k='balc', rail='bars', ac=1), dict(k='cage', out=.9)], sign='fashion', sy=2.7, wall='greywash'); T(-410.0, 4.4, 4, '#7a7064', '#94887a', 'goods', [dict(k='win', n=2, ac=1), dict(k='win', n=2)], sign='banhngot', sy=2.6, wall='greywash'); T(-405.5, 4.2, 4, '#8a8274', '#a09888', 'cloth', [dict(k='balc', rail='bars', ac=1), dict(k='win', n=2)], sign='vnxk', sy=2.6, wall='greywash')
    T(-401.2, 2.1, 2, '#d8c04a', '#c8b86a', 'roll', [dict(k='win', n=1)], top='flat'); T(-399.0, 6.4, 5, '#d8dad8', '#e4e6e4', 'none', [dict(k='blank')], top='flat', gq=None) if 0 else None
    with N(k, -399.0, zn(-396)): block(k, 0, -14, 6.2, 0, 0, 17.5, 'stucco#dcdedc', 'concrete', lm=6, par=.6); [window(k, a, 4.3 + i * 3.2, a + .9, 5.6 + i * 3.2, z=.012, n=1, mat='pl#e8e8e6') for i in range(4) for a in (1.2, 4.1)]; roll(k, .4, 0, 5.8, 2.7, .03, '#9aa09c'); SG.put(k, 'hoagia', 1.4, 3.0, .06, lm=12, thick=.06)
    xacu(k, -416.4, -166.6, 10.5, 4.6, 41, 760, .30, tint='#b8c890'); xacu(k, -405.2, -166.3, 10.8, 4.4, 42, 700, .32, tint='#a8b88a')
def market14(k, SG):
    """Cống Vị market: a black arch, stalls under one long tin roof, a green arch"""
    zf = lambda x: zs(x) - .2
    with S(k, -390.0, zf(-392)): gate_arch(k, 4.2, 2.9, 1.5, 'tin#3a3c3e', SG, 'chocv2', 7.)
    with S(k, -414.0, zf(-416.5)): gate_arch(k, 5.4, 3.0, 1.9, 'tin#4a8a6a', SG, 'chocv', 9.)
    g = np.random.default_rng(12)
    for xe, W, sg, aw, s in ((-394.8, 3.4, None, 'cloth2#b8433a', 1), (-398.4, 3.6, None, 'cloth2#3a78b0', 2), (-402.2, 3.6, None, 'cloth2#3a78b0', 3), (-406.0, 7.6, 'hoancomba', 'cloth2#3a68a8', 4), (-420.2, 5.0, 'phocobac', 'cloth2#3a88c8', 5), (-425.4, 3.4, None, 'awn#6a8ab0', 6), (-429.0, 4.4, 'hoatuoi', 'cloth2#5a8a78', 7)):
        with S(k, xe, zf(xe - W / 2)):
            ground(k, W, 3.0, 'goods' if s not in (4, 5) else 'eat', g, 'greywash#c8c0ae', 'stucco#d0c8b4') if 0 else None; import houses as H_; H_.ground(k, W, 3.0, 'eat' if s in (4, 5) else 'goods', g, 'greywash#c8c0ae', 'stucco#d0c8b4'); awning(k, 0, W, 2.85, 1.8, .45, aw, z=.03); block(k, 0, -6, W, 0, 0, 3.0, 'greywash#c0b8a8', 'tin#8a9a98', faces='NEW', lm=4); 
            if sg: SG.put(k, sg, .3, 2.95, .1, w=min(W - .4, SG.size(sg)[0]), lm=12, thick=.06)
            if s not in (4, 5):
                with k.at(.3, .13, .7): crates(k, W - .6, 20 + s, ('5a8a3a', 'e8862a', 'd23a2a', 'd8d8c0', '7ab23a', '8a5a3a') if s != 7 else ('d23a5a', 'e8c23a', 'f0e8e0', 'd85a8a'))
    # an old lodge at the lane's corner
    with S(k, -433.6, zf(-435)): block(k, 0, -4, 2.6, 0, 0, 3.4, 'greywash#b8b0a0', 'tin#8a5a4a', lm=6); k.box(.6, 1.0, 0, 1.9, 2.2, .05, 'mt#4a4a46', lm=0)
    for x, z, h, r, s, n in ((-382.6 if 0 else -391.2, -155.0, 14., 5.4, 51, 1000), (-399.5, -155.4, 14.5, 5.8, 52, 1050)): xacu(k, x, z, h, r, s, n, .52, tint='#a6b48c', lean=(.3, -.7))
    xacu(k, -408.6, -155.4, 6.5, 2.3, 53, 260, .12, kind='long', size=.9, tint='#c8b870')
def street14(k, SG):
    g = np.random.default_rng(3)
    for x, z in ((-470.6, -158.6), (-437.6, -156.6), (-412.4, -155.2), (-505.8, -158.2)): postc(k, x, z, 8.6, x != -505.8, 180)
    for x, z in ((-541.6, -171.6), (-502.6, -171.4), (-480.4, -170.2), (-453.6, -168.6), (-421.2, -167.4), (-401.6, -166.6), (-392.2, -166.0)): postc(k, x, z, 9.0, x in (-541.6, -421.2, -453.6), 0)
    q = [(-541.6, 8.3, -171.4), (-502.6, 8.3, -171.2), (-480.4, 8.3, -170.), (-453.6, 8.3, -168.4), (-421.2, 8.3, -167.2), (-401.6, 8.3, -166.4), (-392.2, 8.3, -165.8)]; cables(k, q, 12, 5, .55, .55); cables(k, [(a, b - 1.3, c) for a, b, c in q], 12, 25, .75, .45)
    cables(k, [(-505.8, 7.8, -158.2), (-470.6, 7.8, -158.6), (-437.6, 7.8, -156.6), (-412.4, 7.8, -155.2), (-389, 7.6, -153.6)], 9, 45, .7, .45)
    for a, b in (((-480.4, 7.4, -170.), (-483, 5.0, -157.)), ((-453.6, 7.4, -168.4), (-460, 5.2, -156.5)), ((-421.2, 7.4, -167.2), (-416, 3.6, -153.6)), ((-502.6, 7.4, -171.2), (-500, 4.6, -156.)), ((-541.6, 7.6, -171.4), (-536, 6.2, -152.))): wires(k, a, b, 4, .5, .009, .18, int(-a[0]))
    for x, z in ((-512.6, -170.6), (-484.6, -169.8), (-458., -168.2), (-429.6, -166.8), (-398.6, -165.4)):                                        # the street lamps: a tall bent post
        k.cyl((x, .13, z), (x, 7.2, z), .075, 'me#a8aaac', n=9); k.tube([(x, 7.2, z), (x + .1, 8.3, z + .3), (x + .25, 8.75, z + 1.6), (x + .3, 8.8, z + 2.4)], .045, 'me#a8aaac', n=6); k.box(x + .16, 8.74, z + 2.2, x + .46, 8.88, z + 3.0, 'pl#c9ccce', r=.03, lm=0); k.box(x + .20, 8.72, z + 2.3, x + .42, 8.745, z + 2.9, 'streetl', lm=0); k.lamp('street', 0, (x + .31, 8.6, z + 2.6), r=.17)
    parked(k, [(-486.6 - i * .78, zs(-487) - 1.5, 262) for i in range(5)] + [(-451.2 - i * .8, zs(-453) - 1.4, 264) for i in range(6)] + [(-464 - i * .8, zs(-465) - 1.3, 270) for i in range(3)] + [(-528.5 + i * .85, -152.6 - .32 * i, 250) for i in range(3)] + [(-396.6 - i * .85, zs(-398) - 2.6, 265) for i in range(5)] + [(-419.4 - i * .85, zs(-421) - 2.4, 262) for i in range(4)], 3)
    parked(k, [(-548.8 + i * .8, zn(-547) + 2.1, 92) for i in range(4)] + [(-470.6 + i * .8, zn(-469) + 1.9, 88) for i in range(4)] + [(-461.9 + i * .8, zn(-460) + 1.8, 92) for i in range(3)] + [(-444.8 + i * .82, zn(-442) + 1.7, 86) for i in range(6)] + [(-431.2 + i * .85, zn(-429) + 1.6, 90) for i in range(3)] + [(-419.6 + i * .85, zn(-417) + 1.6, 94) for i in range(5)] + [(-412.6 + i * .85, zn(-411) + 1.6, 88) for i in range(3)], 7)
    with k.at(-526.8, 0, -158.2): k.cyl((0, .13, 0), (0, 2.9, 0), .03, 'mt#d8d8d4', n=7); k.box(-.36, 2.3, -.02, .36, 2.75, .02, 'pl#2a4a9a', lm=0)
    with k.at(-446.8, 0, -158.0): k.cyl((0, .13, 0), (0, 2.7, 0), .03, 'mt#c84a3a', n=7); k.disc if 0 else ell(k, (0, 2.6, 0), (.28, .28, .02), 'pl#2a4a9a', 14, 6)
    for x, z in ((-511.2, -170.2), (-440.6, -167.6), (-505.0, -157.6)): bin_(k, x, z)
    k.sheet(lambda u, v: np.array([-524.5 + 5.2 * u, 4.2 + .72 * v, -154.6 - 1.2 * u]), 8, 1, 'cloth2#c22028', lm=6) if 0 else None
def bin_(k, x, z):
    with k.at(x, .13, z): k.box(-.3, .1, -.28, .3, .95, .28, 'pl#2f7a4a', r=.04, lm=6); k.box(-.33, .95, -.31, .33, 1.05, .31, 'pl#2a6a40', r=.02, lm=0)
def car(k, col='#c8cace', L=4.3):
    """a car seen from the street: body, cabin, wheels"""
    b = 'gl' + col; k.box(-L / 2, .28, -.85, L / 2, .78, .85, b, r=.12, lm=6)
    S_ = [(-L * .40, .76, .80), (-L * .27, 1.38, .66), (L * .13, 1.40, .66), (L * .30, .80, .80)]; G_ = 'gl#1c2226'
    for s in (-1, 1): skin(k, [(x, y, s * z) for x, y, z in S_], None, (0, 1, s * 9), G_, 0)
    for (a, b_), n in (((0, 1), (-9, 9, 0)), ((2, 3), (9, 9, 0))): p, q = S_[a], S_[b_]; skin(k, [(p[0], p[1], -p[2]), (p[0], p[1], p[2]), (q[0], q[1], q[2]), (q[0], q[1], -q[2])], None, n, G_, 0)
    k.box(-L * .27, 1.37, -.66, L * .13, 1.42, .66, b, r=.02, lm=4)
    for s in (-1, 1):
        for x in (-L * .31, L * .31): k.cyl((x, .31, s * .70), (x, .31, s * .87), .31, 'mt#17181a', n=16); k.cyl((x, .31, s * .87), (x, .31, s * .885), .18, 'me#a8acb0', n=12)
        k.box(L / 2 - .12, .55, s * .62 - .16, L / 2 + .01, .70, s * .62 + .16, 'gl#dfe4e6', lm=0); k.box(-L / 2 - .01, .55, s * .64 - .14, -L / 2 + .1, .72, s * .64 + .14, 'gl#a01c1c', lm=0)
def shapes14(k, SG): 
    with k.at(0, G0, 0): ground(k, SG, '14'); south14(k, SG); north14(k, SG); market14(k, SG); street14(k, SG)
def shapes98(k, SG):
    with k.at(0, G0, 0):
        ground(k, SG, '98'); g = np.random.default_rng(98); COL = ['#e4cf96', '#d8dcd2', '#dfc48c', '#d2cdbc', '#e2c4a0', '#cfd8d0', '#dccaa4', '#e6e0cc']; B_ = ['b98a', 'b98b', 'b98c', 'b98d', 'b98e', 'b98f', 'b98g', 'b98h']
        def row(side, zf, x0, x1, sg, seed, low=.55, setb=0.):
            r = np.random.default_rng(seed); x = x0
            while abs(x - x0) < abs(x1 - x0) - 2.6:
                W = min(r.uniform(3.4, 6.2), abs(x1 - x)); W = abs(x1 - x) if abs(x1 - x) - W < 2.6 else W; fl = 1 + (r.random() > low) + (r.random() > .9); xm = x + sg * W / 2; gk = r.choice(['door', 'goods', 'door', 'eat', 'door', 'cloth', 'goods']); dc = r.choice(['mt#3f6a54', 'mt#7a4a30', 'mt#4a6a7a', 'mt#5a4a3a']); up = [dict(k='balc', rail='solid', dc=dc) if r.random() < .5 else dict(k='shut', dc=dc), dict(k='win', fr='mt#8a7a5a')]; a = np.degrees(np.arctan2(zf(x + sg * W) - zf(x), W)) * (1 if side is S else -1)
                with k.at(x, 0, zf(x) - sg * 0 + (setb if side is S else -setb), ry=(180 + a) if side is S else a):
                    tube(k, W + .02, 9, fl, r.choice(COL), '#e8e0cc', gk, 3.3, 3.1, up, seed=int(seed * 31 + abs(x) * 7) % 9973, wall=r.choice(['limewhite', 'stucco', 'greywash', 'stucco']), top='pitch' if r.random() < .72 or fl == 1 else 'flat', tank_=False, gq=dict(dc=dc, x0=max(.3, W * .5 - 1.35), x1=min(W - .3, W * .5 + 1.35)) if gk != 'eat' else dict(), par=0 if fl == 1 else .5, SG=SG, sign=r.choice(B_) if gk != 'door' or r.random() < .2 else None, sw=min(W - .5, 3.1), awn=dict(y=2.55, out=1.2, drop=.5, mat=r.choice(['cloth2#7a7a64', 'cloth2#5a6a78', 'awn#a89a7a'])) if gk in ('goods', 'eat') and r.random() < .55 else None)
                x += sg * W
        row(S, zs, -443.0, -518.2, -1, 5); row(S, lambda x: zs(x) - .3, -389.4, -433.6, -1, 6, .8)
        row(N, zn, -556.2, -539.6, 1, 7); row(N, zn, -496.4, -479.4, 1, 8, .7); row(N, zn, -472.9, -389.8, 1, 9)
        with k.at(-518.9, 0, -151.4, ry=180 + 9): tube(k, 5.4, 6., 1, '#c9b48a', '#d8d0b8', 'goods', 3.0, 3.0, seed=74, top='pitch', wall='limewhite', tank_=False, par=0, SG=SG, sign='b98c')
        tree(k, -528.6, -150.4, .13, 7.4, 3.0, 560, 'broad', 1.0, seed=77, trunk=.12, bare=.5)
        # the company's long wall in place of its granite gates
        for a, b in ((-539.4, -524.0), (-517.2, -496.6)):
            with N(k, a, zn((a + b) / 2)): k.box(0, 0, -.22, b - a, 2.3, 0, 'stucco#dfc27e', lm=9, skip=''); k.box(-.04, 2.3, -.27, b - a + .04, 2.42, .05, 'stucco#d8d0b8', lm=5)
        for x in (-524.0, -517.8):
            with N(k, x, zn(x) + .1): k.box(0, 0, -.6, .6, 2.8, 0, 'stucco#e0c884', lm=10); k.box(-.05, 2.8, -.65, .65, 2.92, .05, 'stucco#d8d0b8', lm=5)
        flat(k, [(-539, -190), (-496.8, -190), (-496.8, -172.8), (-539, -172.8)], .02, 'yardcon#c8c0b0', 4)
        with k.at(-536, .02, -188.0): block(k, 0, 0, 30, 8, 0, 3.6, 'stucco#dcc27a', None, lm=5); gable(k, 0, 0, 30, 8, 3.6, 2.4, 'clay', over=.5, wall='stucco#dcc27a', lm=5); [k.quad((a, 1., 8.02), (a + 1.3, 1., 8.02), (a + 1.3, 2.4, 8.02), (a, 2.4, 8.02), 'mt#3f6a54', lm=0) for a in np.arange(1.5, 28, 3.6)]
        for x, z, h, r, s, n in ((-533.0, -176.6, 11., 4.4, 3, 850), (-521.8, -170.6, 9.6, 3.6, 5, 560), (-500.5, -177.5, 11., 5., 6, 850), (-489.0, -169.4, 13., 5.2, 21, 950), (-467., -168.8, 11., 4.4, 22, 720), (-446., -167.4, 10.5, 4.2, 23, 680), (-416.4, -166.6, 11., 4.6, 41, 760), (-403.2, -166.3, 11.4, 4.5, 42, 740), (-399.5, -155.4, 13.5, 5.4, 52, 900), (-421., -156., 11., 4.4, 54, 720), (-459., -159.2, 10.5, 4.2, 55, 680), (-486., -159.6, 11., 4.3, 56, 700)): xacu(k, x, z, h, r, s, n, .40, tint='#a9b792')
        for x, z in ((-541.6, -171.4), (-505.6, -171.2), (-472.4, -170.), (-437.6, -167.4), (-404.6, -166.)):                              # round posts of concrete, a tin shade with a bulb
            k.cyl((x, .0, z), (x, 8.2, z), .13, 'concrete#a39b8d', n=10); slamp(k, x, 7.4, z, .05, 1, 1.5, old=True)
        cables(k, [(-541.6, 7.8, -171.4), (-505.6, 7.8, -171.2), (-472.4, 7.8, -170.), (-437.6, 7.8, -167.4), (-404.6, 7.8, -166.), (-389., 7.6, -165.)], 5, 5, .7, .5)
        for x, z, a in ((-481., zs(-481) - 1.2, 200), (-462., zs(-462) - 1.1, 20), (-426., zs(-426) - 1.3, 185), (-448., zn(-448) + 1.2, 10), (-430., zn(-430) + 1.2, 170), (-548., zn(-548) + 1.6, 95), (-493., zn(-493) + 1.7, 20), (-411., zn(-411) + 1.2, 5)):
            with k.at(x, .13, z, ry=a): xe_cyc(k, g.choice(['me#3a4a5a', 'me#5a2a2a', 'me#2a4a3a', 'me#4a4a50']))
        parked(k, [(-506., zs(-506) - 1.4, 265), (-505.1, zs(-505) - 1.4, 262), (-467.8, zn(-467) + 1.5, 92), (-398., zs(-398) - 1.6, 260), (-397.1, zs(-397) - 1.6, 265)], 5)
from xe import cycle as xe_cyc
