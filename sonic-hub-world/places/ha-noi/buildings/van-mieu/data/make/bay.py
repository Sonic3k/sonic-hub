"""What was set out in the courts, and grew in pots: it came and went with the years.
  bay-a 2000–2006  a stone block with clay figures in the middle of the great court (2005), white tubs, a plain lawn by the well, nothing before the steles
  bay-b 2007–2010  three great jars with clipped cranes (8/2007, 10/2007)            bay-c 2011–2014  the bronze urn between two green cranes, red ropes and red carpet at the steles, flower beds by the well
  bay-d 2015–2018  the meander rail before the steles, boards on wheels, dark signposts          tet11: New Year while the calligraphers sat on Văn Miếu (after 3/2/2011)   tet13: what 2013's had besides (15/2/2013)          hoc: the calligraphers by the lake (from 2014)"""
from temple import *
from tk import quadr
def la(g, c, r, n, s=.55, tint=None, seed=0, mat='leaves', up=.35):
    """sprays of leaves round a point"""
    q = np.random.default_rng(seed)
    for k in range(n):
        d = nrm(q.normal(0, 1, 3) + [0, up, 0]); p = np.array(c) + d * r * q.uniform(.55, 1.05) * [1, .8, 1]; a = nrm(np.cross(d, [0, 1, .01])); b = np.cross(a, d) * -1; t = q.uniform(0, 6.28); a, b = a * math.cos(t) + b * math.sin(t), b * math.cos(t) - a * math.sin(t); h = s * q.uniform(.75, 1.2) / 2; g.add([p - a * h - b * h, p + a * h - b * h, p + a * h + b * h, p - a * h + b * h], [d] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], mat, lm=0)
def bon(g, w=1.0, d=.62, h=.36, mat='da'):
    """a stone basin on two carved feet"""
    [g.box(sx * w * .30 - .09, 0, -d * .42, sx * w * .30 + .09, .11, d * .42, mat, r=.02, skip='yY', lm=0) for sx in (-1, 1)]; g.box(-w / 2 + .03, .11, -d / 2 + .03, w / 2 - .03, h - .06, d / 2 - .03, mat, r=.02, lm=0); g.box(-w / 2, h - .08, -d / 2, w / 2, h, d / 2, mat, r=.015, skip='Y', lm=0); g.box(-w / 2 + .05, h - .03, -d / 2 + .05, w / 2 - .05, h - .012, d / 2 - .05, 'datchau', skip='yxXzZ', lm=0); [g.box(-w * .36, .17, sz * (d / 2 - .03) - .008, w * .36, h - .12, sz * (d / 2 - .03) + .008, 'dabia', lm=0) for sz in (-1, 1)]; return h - .02
def caythe(g, seed, s=1., cao=1.05, may=6, nghieng=0.):
    """a little old tree trained in clouds: a bent trunk on spread roots, a pad of leaves at every limb's end"""
    q = np.random.default_rng(seed); n = 6; a0 = q.uniform(0, 6.28); L = np.array([nghieng, 0, 0]); P = np.array([[.11 * cao * math.sin(i * 1.9 + a0) * (i > 0), cao * i / (n - 1) * .86, .09 * cao * math.cos(i * 2.3 + a0) * (i > 0)] for i in range(n)]) + L * np.linspace(0, 1, n)[:, None]; P[0] = 0; R = np.linspace(.085, .026, n) * (.8 + .3 * cao); g.tube(P, R, 'bark', 7)
    for k in range(4): a = a0 + k * 1.6; g.tube([(0, .10, 0), (.10 * math.cos(a), .035, .10 * math.sin(a)), (.19 * math.cos(a), -.02, .19 * math.sin(a))], [.05, .035, .012], 'bark', 5)
    for k in range(may):
        t = .34 + .62 * k / max(1, may - 1); b = P[min(n - 1, int(t * (n - 1)))] * (1 - (t * (n - 1)) % 1) + P[min(n - 1, int(t * (n - 1)) + 1)] * ((t * (n - 1)) % 1); a = a0 + k * 2.4 + q.uniform(-.3, .3); l = (.46 - .30 * t) * cao * q.uniform(.85, 1.15); e = b + [math.cos(a) * l, .07, math.sin(a) * l] if k < may - 1 else P[-1] + [0, .05, 0]
        if k < may - 1: g.tube([b, (b + e) / 2 + [0, .03, 0], e], [.032, .022, .013], 'bark', 5)
        g.tan(e + [0, .04, 0], (.27 - .10 * t) * cao * q.uniform(.9, 1.12), .46, 20, .155 * cao ** .5, seed * 7 + k, a=8, b=5)
def suda(g, x, z, y, s=1., seed=1, la_=0):
    """a frangipani in a round carved basin of stone, its limbs bare in the cold months"""
    q = np.random.default_rng(seed)
    with g.at(x, y, z, s=s):
        g.lathe([(.30, 0), (.36, .04), (.34, .10), (.50, .26), (.56, .44), (.53, .56), (.60, .60), (.60, .65), (.50, .65), (.48, .58)], 'da', 18); g.disc(.50, .58, 'datchau', 16); [g.ball(.545 * math.cos(a), .40, .545 * math.sin(a), .05, 'da', 5, 4) for a in np.linspace(0, 2 * math.pi, 11)[:-1]]
        def limb(p, d, L, r, k):
            e = p + d * L; g.tube([p, p + d * L * .5 + q.normal(0, .02, 3), e], [r, r * .86, r * .74], 'mt#8d8478', 6, caps=k == 0)
            if k == 0:
                if la_: la(g, e + d * .08, .16, la_, .34, seed=int(q.integers(1e6)))
                return
            for j in range(2 + (k > 1)): a = q.uniform(0, 6.28) + j * 2.2; limb(e, nrm(d * .62 + np.array([math.cos(a) * .85, .30, math.sin(a) * .85])), L * .74, r * .72, k - 1)
        limb(np.array([0, .56, 0.]), np.array([.05, 1, .03]), .34, .085, 3)
def chaucay(g, x, z, y, s=1., kind='tron', seed=1, pot='da', r=.42):
    """a small tree in a pot or a basin, clipped in clouds"""
    q = np.random.default_rng(seed); vuong = kind == 'tron' and pot == 'da' and seed % 3 != 1
    if vuong:
        with g.at(x, y, z, ry=90 * (seed % 2), s=s): y0 = y + bon(g, 1.02, .64, .40, pot) * s
    else: g.chau(x, z, y, r * s, .46 * s, mat=pot); y0 = y + .42 * s
    with g.at(x, y0, z, ry=q.uniform(0, 360), s=s):
        if kind == 'tron': caythe(g, seed, s, 1.0 + .22 * (seed % 3 == 0), 5 + seed % 3, (0, .16, -.12, .05)[seed % 4])
        elif kind == 'hac': hacxanh(g, .52)
        elif kind == 'hoa': la(g, (0, .34, 0), .34, 26, .34, seed=seed); [g.ball(math.cos(k * 2.4) * .26, .46 + .07 * (k % 4), math.sin(k * 2.4) * .26, .07, 'mt#c92a24', 5, 3) for k in range(9)]
        elif kind == 'dai': P = [(0, 0, 0), (.1, .5, .0), (0, .9, .1)]; g.tube(P, [.08, .06, .045], 'bark', 6); [g.tube([(0, .8, .08), (math.cos(a) * .4, 1.2 + .1 * math.sin(a * 2), math.sin(a) * .4)], [.04, .025], 'bark', 5) or la(g, (math.cos(a) * .45, 1.3, math.sin(a) * .45), .16, 5, .42, seed=int(a * 10) + seed) for a in np.linspace(0, 6.28, 6)[:-1]]
def hacxanh(g, s=.6):
    """a crane clipped out of leaves on its stem"""
    import hinh; o = hinh.hac(); g.tube([(0, 0, 0), (0, .34, 0)], .035, 'bark', 5)
    with g.at(0, .34 - 1.36 * s, 0, s=s):
        for k in ('than', 'co'): P, T, N = o[k]; Q = P + N * (.03 if k == 'than' else .022); g.add(Q, N, np.c_[Q[:, 0] + Q[:, 2], Q[:, 1]], T, 'hangrao', lm=0); m = 70 if k == 'than' else 46; i = np.random.default_rng(3).choice(len(P), m, False); i = i[~((P[i, 1] > 2.60) & (P[i, 2] > .27))]; g.rai(Q[i], N[i], .19 if k == 'than' else .13, 'lanho', 5, .5)
def cautia(g, u, v, r=1.15, h=1.35):
    """a round clipped tree, as they stand inside the great gate"""
    with g.uv(u, v):
        g.tube([(0, -.05, 0), (.03, h * .5, .02), (.0, h * 1.05, 0)], [.12, .09, .07], 'bark', 7); n, m = 14, 9; t = np.radians(np.linspace(-90, 90, m + 1)); k = lambda b, a: 1 + .05 * math.sin(5 * b + 3 * a); S = lambda a, b: ((r * math.cos(a) + .001) * math.cos(b) * k(b, a), h + r * .92 + r * .92 * math.sin(a), -(r * math.cos(a) + .001) * math.sin(b) * k(b, a)); P = [[np.array(S(a, b)) * [.93, 1, .93] - [0, .02, 0] for b in np.linspace(0, 2 * math.pi, n + 1)] for a in t]; g.net(P, 'hangrao', 5)
        q = np.random.default_rng(int(abs(u * 10) + v)); c = int(255 * r ** 1.55 + 40); a = np.arcsin(q.uniform(-.85, 1, c)); b = q.uniform(0, 2 * math.pi, c); X = np.array([S(i, j) for i, j in zip(a, b)]); D = nrm(X - [0, h + r * .92, 0]); g.rai(X + D * .02, D, .33 if r > .7 else .22, 'lanho', 7, .55)
def tung(g, u, v, h=13, seed=3):
    """a Norfolk pine: whorls of flat branches"""
    with g.uv(u, v):
        q = np.random.default_rng(seed); g.cyl((0, 0, 0), (0, h * .97, 0), .19, 'bark', .03, 8, False); n = int(h / .82)
        for k in range(n):
            y = 1.9 + (h - 2.2) * k / n; R = (h - y) * .21 + .25; m = 6; a0 = q.uniform(0, 6.28)
            for j in range(m): a = a0 + j * 2 * math.pi / m; d = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)]) * R * .30; e = d * R + [0, R * .10, 0]; c = np.array([0, y, 0]); N = nrm(np.array([0, 1, 0]) - d * .1); g.add([c - s, c + e - s, c + e + s, c + s], [N] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'lathong', lm=0)
def dai(g, u, v, h=4.2, seed=5):
    """a frangipani: bare forked limbs, leaves at their ends"""
    q = np.random.default_rng(seed)
    with g.uv(u, v):
        def limb(p, d, L, r, k):
            e = p + d * L; g.tube([p, p + d * L * .5 + q.normal(0, .06, 3), e], [r, r * .85, r * .7], 'bark', 6, caps=False)
            if k == 0: la(g, e + d * .15, .30, 6, .62, seed=int(q.integers(1e6))); return
            for j in range(2 if k < 3 else 3): a = q.uniform(0, 6.28) + j * 2.2; limb(e, nrm(d * .75 + np.array([math.cos(a) * .75, .38, math.sin(a) * .75])), L * .72, r * .68, k - 1)
        limb(np.zeros(3), np.array([.05, 1, .02]), h * .32, .15, 4)
def cotco(g, u, v, h=8.6, mat='coto', w=2.0, ry=20, fall=.35, star=False, hang=None):
    """a flag on its pole; hang: a square feast flag from a bamboo pole"""
    with g.uv(u, v, ry=ry):
        g.cyl((0, 0, 0), (0, h, 0), .045, 'mt#c9ccc8' if hang is None else 'mt#b99b5c', .025, 7); W, H = (w, w * .67) if hang is None else (w, w); a = np.linspace(0, 1, 7); b = np.linspace(0, 1, 5); A, B = np.meshgrid(a, b); X = A * W * .92; Y = h - .15 - H + B * H - A * W * fall * .35; Z = .16 * np.sin(A * 7 + B * 1.4) * A * W * .5; P = np.stack([X, Y, Z], -1); U = np.stack([A, B], -1); g.net(P, mat, 0, uv=U)
        if star: c = P[2, 3]; pts = [c + [math.cos(math.radians(90 + 36 * k)) * (.30 if k % 2 == 0 else .125) * W * .67, math.sin(math.radians(90 + 36 * k)) * (.30 if k % 2 == 0 else .125) * W * .67, .02] for k in range(10)]; [g.add([c + [0, 0, .02 * s], pts[k] * [1, 1, 1] + [0, 0, .02 * (s - 1)], pts[(k + 1) % 10] + [0, 0, .02 * (s - 1)]], [[0, 0, s]] * 3, np.zeros((3, 2)), [[0, 1, 2]] if s > 0 else [[0, 2, 1]], 'sao', lm=0) for k in range(10) for s in (-1, 1)]
def cotden(g, u, v, h=3.6):
    """a cast-iron post with two lanterns"""
    with g.uv(u, v): g.box(-.22, 0, -.22, .22, .16, .22, 'da', skip='y', lm=0); g.lathe([(.15, .16), (.17, .30), (.10, .42), (.13, .62), (.07, .80), (.06, 1.6), (.075, 1.7), (.05, 1.8), (.045, h)], 'sat', 8); [(g.tube([(0, h - .25, 0), (s * .28, h - .12, 0), (s * .40, h - .30, 0)], .022, 'sat', 5), g.lathe if 0 else None) for s in (-1, 1)]; [g.at(s * .40, h - .62, 0).__enter__() and None for s in ()]
    for s in (-1, 1):
        with g.uv(u, v):
            with g.at(s * .40, h - .66, 0): g.lathe([(.07, 0), (.12, .26)], 'cotkinh', 6); g.lathe([(.14, .26), (.03, .36)], 'sat', 6)
    with g.uv(u, v): g.lamp('cot', 0, (0, h - .3, 0), r=.45)
def trong(g):
    """what grows and stands there all the years: clipped balls, pines, frangipani, the pots along the well, lamps, the two flagpoles"""
    [cautia(g, u, v, r) for u, v, r in ((-4.6, 9.5, 1.25), (4.8, 9.7, 1.25), (-4.5, 16.5, .9), (5.0, 16.6, .9))]; [cautia(g, u, v, .55, .30) for u, v in ((-3.2, 22), (3.8, 22), (-3.1, 34), (4.2, 34), (-2.4, 57), (5.2, 57), (-1.4, 80), (3.6, 80), (-1.6, 94), (3.4, 94))]
    tung(g, -7.6, 151.6, 13.5, 3); tung(g, 6.4, 151.2, 14.2, 4); dai(g, -14.6, 151.8, 4.4, 5); dai(g, 13.2, 152.4, 4.6, 6); dai(g, -21.8, 256.8, 3.8, 7); dai(g, 6.6, 165.2, 0.1, 8) if 0 else None
    for s, x in ((-1, -12.75), (1, 15.05)): [chaucay(g, x + s * 3.05 + .0, -v, G0, 1.12, 'tron', int(v), 'chausu' if int(v) % 2 else 'da') for v in (118.6, 122.4, 126.2, 129.6, 133.6, 137.4, 141.2, 145.0)]
    for u, v in ((-13.6, 162.4), (13.0, 162.4), (-14.4, 187.0), (13.8, 187.0), (-9.4, 187.4), (9.2, 187.4)): chaucay(g, u, -v, G0, 1.35, 'tron', int(abs(u) * 3 + v), 'da', .5)
    [cotden(g, u, v) for u, v in ((-7.6, -14), (7.0, -14.4), (-7.4, -4.6), (7.2, -5.0), (-3.0, 47.6), (4.6, 47.6), (-2.8, 20), (3.4, 20), (-2.4, 72), (4.4, 72), (-2.2, 98.6), (4.0, 98.6), (-20.6, 116.4), (18.9, 116.4), (-20.6, 148.6), (19.8, 148.0), (-15.6, 222.8), (15.4, 222.8), (-27.0, 200), (25.6, 200))]
    cotco(g, -4.7, 145.9, 9.2, 'ngu', 1.9, 10); cotco(g, 3.9, 146.0, 9.2, 'coto', 2.4, 14, star=True)
def daydo(g, a, b, h=.72, n=None, mat='daydo', post='vangtron', two=True):
    """a rope between posts"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = n or max(1, int(round(L / 2.1)))
    for k in range(n + 1): p = a + (b - a) * k / n; g.cyl((p[0], G0, -p[1]), (p[0], G0 + h + .06, -p[1]), .022, post, n=6)
    for y in ((h, h * .5) if two else (h,)):
        for k in range(n): p, q = a + (b - a) * k / n, a + (b - a) * (k + 1) / n; g.tube([[p[0] + (q[0] - p[0]) * t, G0 + y - .10 * 4 * t * (1 - t), -(p[1] + (q[1] - p[1]) * t)] for t in (0, .25, .5, .75, 1)], .016, mat, 5, caps=False)
BIA = [(20.75, 113.4, 129.6), (21.1, 137.8, 154.0), (-22.55, 114.5, 130.7), (-22.15, 137.1, 153.3)]                # the well-side edges of the rows of steles
def dinh(g, u, v):
    """the bronze urn on its foot: three legs, a lid of clouds, two dragons for handles"""
    import noi
    with g.uv(u, v): g.lathe([(.66, 0), (.68, .10), (.56, .16)], 'da', 20); g.disc(.56, .16, 'da', 20); noi.luhuongto(g, 0, 0, .16, 1.08)
def giabien(g, x, z, y, ry, w=1.15, mat='bien1', foot='sonmoi'):
    """a slanting board on a stand"""
    with g.at(x, y, z, ry=ry): g.box(-.32, 0, -.28, .32, .05, .28, foot, lm=0); g.box(-.20, .05, -.03, .20, .92, .03, foot, lm=0, skip='yY'); a = math.radians(48); h = .74; q = [(-w / 2, .86, .24), (w / 2, .86, .24), (w / 2, .86 + h * math.sin(a), .24 - h * math.cos(a)), (-w / 2, .86 + h * math.sin(a), .24 - h * math.cos(a))]; g.quad(*q, mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); g.quad(q[1], q[0], q[3], q[2], 'den', lm=0)
def hoagieng(g, red=True):
    """the beds by the well, flowers set in rows"""
    q = np.random.default_rng(8)
    for (u0, v0, u1, v1), c in zip(((-15.4, 117.3, -13.2, 129.6), (-15.4, 133.2, -13.2, 146.0), (15.6, 117.3, 17.7, 129.6), (15.6, 133.2, 17.7, 146.0)), ((0, 1), (1, 0), (0, 2), (1, 3))):
        for k, u in enumerate(np.linspace(u0 + .18, u1 - .18, 6)):
            for v in np.arange(v0 + .2, v1, .36):
                i = c[(k // 2) % 2]; w = .23 * q.uniform(.85, 1.15); H = .44 * q.uniform(.85, 1.15); x, z, a = u + q.normal(0, .035), -(v + q.normal(0, .05)), q.uniform(0, 3.14)
                for e in (0, 1.57): d = np.array([math.cos(a + e), 0, math.sin(a + e)]) * w; p = np.array([x, G0 + .03, z]); n = nrm([d[2] * .4, 1, -d[0] * .4]); g.add([p - d, p + d, p + d + [0, H, 0], p - d + [0, H, 0]], [n] * 4, [[i / 4, 0], [i / 4 + .25, 0], [i / 4 + .25, 1], [i / 4, 1]], [[0, 1, 2], [0, 2, 3]], 'hoabui', lm=0)
def bay_a(g):
    with g.uv(0, 174.6):                                           # the block of stone with figures of clay on it, April 2005
        g.box(-.72, 0, -.72, .72, .30, .72, 'dacu', r=.02, skip='y'); g.box(-.52, .30, -.52, .52, 1.08, .52, 'xam', r=.02, skip='y'); g.box(-.66, 1.08, -.66, .66, 1.24, .66, 'xam', r=.02); [g.ball(dx, 1.24 + h * .5, dz, h * .36, 'chaudat', 8, 6, 1.35) or g.ball(dx * .9, 1.24 + h * 1.08, dz * .9, h * .20, 'chaudat', 7, 5) for dx, dz, h in ((-.18, .05, .62), (.20, .10, .56), (.02, -.20, .74))]
    for u, v, s in ((-11.0, 181.6, 1.5), (10.6, 181.6, 1.5), (-12.2, 172, 1.35), (12.2, 172, 1.35), (-12.0, 166.4, 1.3), (11.8, 166.6, 1.3)): chaucay(g, u, -v, G0, s, 'tron', int(v + abs(u)), 'chausu', .52)
    with g.uv(-26.6, 101.2): pass
def bay_b(g):
    for x, s in ((-2.6, 1.0), (0, 1.35), (2.6, 1.0)):
        with g.uv(x, 175.0): g.lathe([(.42 * s, 0), (.44 * s, .10), (.36 * s, .16)], 'dong', 14); 
        with g.uv(x, 175.0): g.lathe([(.30 * s, .16), (.36 * s, .20), (.56 * s, .62 * s), (.60 * s, .82 * s), (.63 * s, .90 * s), (.55 * s, .90 * s), (.52 * s, .80 * s)], 'den', 18); g.disc(.52 * s, .80 * s, 'datchau', 16); g.lathe([(.575 * s, .60 * s), (.585 * s, .64 * s), (.575 * s, .68 * s)], 'vangtron', 18)
        with g.uv(x, 175.0, .80 * s, ry=20 * x): hacxanh(g, .56 * s)
    for u, v, s in ((-11.0, 183, 1.4), (10.6, 183, 1.4), (-12.2, 170, 1.35), (12.2, 170, 1.35)): chaucay(g, u, -v, G0, s, 'tron', int(v + abs(u)), 'da', .52)
def bay_c(g):
    [suda(g, 23.2 + e * 3.9, -(273.4 - 5.4), G0, 1.15, 5 + e, 4) for e in (-1, 1)]; [suda(g, -27.1 + e * 3.9, -(273.1 - 5.4), G0, 1.1, 8 + e, 4) for e in (-1, 1)]
    dinh(g, 0, 175.4); [chaucay(g, u, -175.4, G0, 1.25, 'hac', 4, 'da', .42) for u in (-2.7, 2.7)]; hoagieng(g)
    for u, a, b in BIA: s = 1 if u > 0 else -1; daydo(g, (u - .35 * s, a + .3), (u - .35 * s, b - .3)); g.box(u + s * .32, G0 + .365, -(b - .4), u + s * 1.9, G0 + .378, -(a + .4), 'thamdo', lm=5)
    for u, v, ry in ((20.9, 128, -90), (21.2, 139.6, -90), (-22.7, 116, 90), (-22.3, 138.6, 90)): giabien(g, u + (.75 if u > 0 else -.75), -v, G0 + .36, ry, .7, 'bienkem', 'satnau')
    for u, v, s in ((-11.0, 183, 1.4), (10.6, 183, 1.4), (-12.2, 170, 1.35), (12.2, 170, 1.35)): chaucay(g, u, -v, G0, s, 'tron', int(v + abs(u)), 'da', .52)
def bay_d(g):
    hoagieng(g)
    for u, a, b in BIA:
        s = 1 if u > 0 else -1; x = u - .55 * s; g.ribbon([(x, v) for v in np.linspace(a + .1, b - .1, 9)], G0 + .02, G0 + .82, 'trien'); [g.ribbon([(x, v), (u + s * .25, v)], G0 + .02, G0 + .82, 'trien') for v in (a + .1, b - .1)]
    for u, a, b in ((20.8, 130.5, 137.1), (-22.6, 131.2, 137.8)): s = 1 if u > 0 else -1; g.ribbon([(u - .55 * s, v) for v in (a, a + 1.6)], G0 + .02, G0 + .82, 'trien'); g.ribbon([(u - .55 * s, v) for v in (b - 1.6, b)], G0 + .02, G0 + .82, 'trien')
    for k in range(7): giabien(g, -12.6 + .25 * k, -(165.4 + 2.0 * k), G0, 72); giabien(g, 12.4 - .25 * k, -(165.4 + 2.0 * k), G0, -72)
    for u, v in ((-25.0, 160.6), (24.0, 160.4), (-14.2, 224.4), (8.8, -20.6), (30.2, 225.2)):
        with g.uv(u, v): g.box(-.24, 0, -.07, .24, 1.5, .07, 'bien', skip='y', lm=0); g.quad((-.23, .05, .072), (.23, .05, .072), (.23, 1.48, .072), (-.23, 1.48, .072), 'loira', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    for u, v, s in ((-12.6, 183, 1.4), (12.2, 183, 1.4)): chaucay(g, u, -v, G0, s, 'tron', int(v + abs(u)), 'da', .52)
def tuongchu(g, pts, y=G0, h=1.25, seed=1):
    """red letters hung on a line along a wall"""
    P = np.array(pts, float); q = np.random.default_rng(seed)
    for a, b in zip(P[:-1], P[1:]):
        L = np.linalg.norm(b - a); n = int(L / .72); d = (b - a) / L
        for k in range(n):
            if q.random() < .16: continue
            p = a + d * (.72 * k + .1); r = p + d * .52; c, w = int(q.integers(4)), int(q.integers(2)); z = y + .55 + q.uniform(-.05, .08); uv = [[c / 4, w / 2], [c / 4 + .25, w / 2], [c / 4 + .25, w / 2 + .5], [c / 4, w / 2 + .5]]; g.quad((p[0], z, -p[1]), (r[0], z, -r[1]), (r[0], z + .72, -r[1]), (p[0], z + .72, -p[1]), 'chu', uv, lm=0)
def ongdo(g, u, v, ry, seed=0):
    """an ông đồ on his mat: a man in black with a turban, a low table with ink and red paper"""
    q = np.random.default_rng(seed)
    with g.uv(u, v, ry=ry):
        g.box(-.9, 0, -.7, .9, .015, .8, 'mt#c2a45e', lm=0); g.box(-.55, 0, .10, .55, .30, .58, 'sonmoi', r=.01, lm=0); g.box(-.35, .30, .18, .25, .306, .52, 'mt#c4261d', lm=0); g.box(.34, .30, .22, .46, .33, .34, 'den', lm=0)
        c = 'mt#17181c' if q.random() < .7 else 'mt#2a3a6a'; g.lathe([(.30, .02), (.34, .12), (.24, .34), (.20, .62), (.08, .74)], c, 9); [g.tube([(s * .17, .60, 0), (s * .24, .42, .16), (s * .10, .36, .34)], [.06, .055, .035], c, 6) for s in (-1, 1)]; g.ball(0, .87, .02, .105, 'mt#c59a78', 8, 6, 1.12); g.lathe([(.115, .93), (.125, .98), (.09, 1.01)], 'den', 9)
def tet11(g):
    """New Year at the temple as long as the calligraphers sat along its wall on Văn Miếu (up to 2013), with feast flags and lanterns: after the first day of the year of the Cat, 3/2/2011 (his pictures of 12:33–12:34)"""
    W = [(37.5, 150), (36.5, 112), (34.5, 62), (33.6, 40), (33.0, 24), (32.6, 12), (32.2, 0)]; tuongchu(g, [(u + .62, v) for u, v in W], seed=3); q = np.random.default_rng(6)
    for k in range(44):                                            # (one beside the other from the corner up past the wall's middle, a gap now and then)
        v = 2.6 + 3.2 * k + q.uniform(-.4, .4)
        if q.random() < .88: ongdo(g, 31.7 + v * .038 + 1.75 + q.uniform(-.1, .5), v, 90 + q.uniform(-14, 14), k)
    [cotco(g, u, v, 5.2, 'ngu', 1.35, q.uniform(0, 90), hang=1) for u, v in ((-8.6, -8.6), (8.0, -9), (-5.0, 5.6), (5.0, 5.6), (-3.4, 58), (6, 58), (-3.6, 70), (5.6, 70), (-4.8, 103.4), (5.4, 103.4), (-9, 160.8), (8, 160.8), (-14.6, -27.6), (13.0, -28.2), (-22, -27.2), (20, -28.4))]
    [longden(g, u, -v, G0 + h, .30) for u, v, h in ((-1.15, 62.0 - 2.2, 2.5), (3.9, 59.8, 2.5), (-2.4, 107.0, 4.0), (3.0, 107.0, 4.0), (-1.4, 156.0, 2.4), (-.2, 156.0, 2.4))]
def tet13(g):
    """the sixth day of the year of the Snake, 15/2/2013, in the rain: a book of flowers, a panel of leaves, the arch NĂM 2013 at the well, red carpet (his pictures of 9:30–10:55)"""
    with g.uv(-10.6, 113.9, ry=180): pass
    with g.uv(-13.8, 153.4, ry=0):                                 # an open book as tall as a man
        for s in (-1, 1): P = [[(s * x, .35 + (y * 2.1) * math.cos(.35) - .10 * math.sin(x * 1.6), -(y * 2.1) * math.sin(.35) + .10 * math.sin(x * 1.5)) for x in np.linspace(0, 1.55, 6)[::s]] for y in (0, .5, 1)]; g.net(P, 'hoaphang#f0d878', 7)
        for k, (t, x, y) in enumerate((('Tinh', -.78, 1.75), ('Hoa', -.78, 1.05), ('Hội', .78, 1.75), ('Tụ', .78, 1.05))): g.box(x - .42, y - .16, .02 - y * .32, x + .42, y + .16, .10 - y * .32, 'mt#a01a2c', r=.03, lm=0)
        [g.ribbon([(-2.2 + .02 * j, .35 + .22 * j), (2.2 - .02 * j, .35 + .22 * j)], .02, .34, 'hoavang', tilt=.05) for j in range(0)]
        for j in range(6): g.add([[-2.1, .02, .45 + .22 * j], [2.1, .02, .45 + .22 * j], [2.1, .36, .40 + .22 * j], [-2.1, .36, .40 + .22 * j]], [[0, .3, 1]] * 4, [[0, 0], [4.2, 0], [4.2, .33], [0, .33]], [[0, 1, 2], [0, 2, 3]], 'hoavang', lm=0)
    with g.uv(11.0, 153.6): g.quad((-1.7, .3, .4), (1.7, .3, .4), (1.7, 2.3, -.35), (-1.7, 2.3, -.35), 'hangrao', lm=7); g.quad((-.9, .85, .22), (.9, .85, .22), (.9, 1.75, -.10), (-.9, 1.75, -.10), 'mt#b01c2a', lm=5); [g.add([[-1.8, .02, .5 + .22 * j], [1.8, .02, .5 + .22 * j], [1.8, .36, .45 + .22 * j], [-1.8, .36, .45 + .22 * j]], [[0, .3, 1]] * 4, [[0, 0], [3.6, 0], [3.6, .33], [0, .33]], [[0, 1, 2], [0, 2, 3]], 'hoavang', lm=0) for j in range(5)]
    with g.uv(1.1, 117.6, ry=180):
        for z, s in ((.26, 1), (-.26, -1)): g.quad((-3.4 * s, 0, z), (3.4 * s, 0, z), (3.4 * s, 3.7, z), (-3.4 * s, 3.7, z), 'nam2013', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    for u, v in ((-24.4, 131.2), (-24.4, 137.4), (22.6, 130.8), (22.6, 136.8), (-3, 5.4), (3, 5.4)): chaucay(g, u, -v, G0, 1.1, 'hoa', int(v), 'chaudat', .36)
def den11(g):
    """October 2011: red lanterns strung over the way to the middle gate and along the eaves of the academy (his pictures of 14–16/10/2011)"""
    for k in range(9): v = 8 + 5.6 * k; [longden(g, .2 + v * .02 + s * 2.6, -v, G0 + 3.6 + .25 * math.sin(k), .30) for s in (-1, 1)]; g.tube([(.2 + v * .02 - 5, G0 + 4.7, -v), (.2 + v * .02, G0 + 4.35, -v), (.2 + v * .02 + 5, G0 + 4.7, -v)], .012, 'den', 4, caps=False)
    [longden(g, -1.5 + x, -257.0, G0 + 3.3, .30) for x in (-13, -9.6, -6.6, -3.4, 3.4, 6.6, 9.6, 13)]; [longden(g, u, -v, G0 + 2.9, .26) for u in (13.9, -16.8) for v in (232, 238, 244, 250)]; [longden(g, .3 + x, -106.6, G0 + 5.6, .42) for x in (-3.1, 3.7)]; [longden(g, .3 + x, -107.4, G0 + 4.3, .24) for x in (-1.7, -.6, .6, 1.7)]
def hoichu(g):
    """the calligraphers' fair by the lake, every New Year from 2014 on: rows of thatched booths, red letters, flags"""
    q = np.random.default_rng(12); (u0, v0), (u1, v1) = (-13.5, -79.4), (29.5, -47.2)
    def leu(u, v, ry, k):
        with g.uv(u, v, ry=ry):
            for sx in (-1, 1): [g.cyl((sx * 1.25, 0, z), (sx * 1.25, h, z), .04, 'mt#a5844c', n=6, caps=False) for z, h in ((1.0, 2.05), (-1.0, 2.05))]
            g.panel((-1.5, 1.95, 1.45), (1, 0, 0), nrm(np.array([0, .75, -1.45])), 3.0, 1.64, 'ra', lm=5); g.panel((1.5, 1.95, -1.45), (-1, 0, 0), nrm(np.array([0, .75, 1.45])), 3.0, 1.64, 'ra', lm=5); g.panel((-1.5, 2.68, 0), (1, 0, 0), nrm(np.array([0, -.75, 1.45])), 3.0, 1.64, 'ra', lm=0) if 0 else None; g.box(-1.25, 0, -1.02, 1.25, 1.9, -.98, 'mt#b08a4e', lm=5); g.box(-.95, 0, .15, .95, .62, .7, 'sonmoi', r=.01, lm=0); g.box(-.6, .62, .24, .5, .626, .62, 'mt#c4261d', lm=0)
            for j in range(4): c, w = int(q.integers(4)), int(q.integers(2)); x = -1.05 + .54 * j; g.quad((x, .95, -.95), (x + .5, .95, -.95), (x + .5, 1.68, -.95), (x, 1.68, -.95), 'chu', [[c / 4, w / 2], [c / 4 + .25, w / 2], [c / 4 + .25, w / 2 + .5], [c / 4, w / 2 + .5]], lm=0)
            with g.at(0, 0, -.42): c = 'mt#17181c' if q.random() < .6 else 'mt#7a1c1c'; g.lathe([(.20, .40), (.24, .55), (.20, .92), (.09, 1.08)], c, 9); g.ball(0, 1.22, .02, .105, 'mt#c59a78', 8, 6, 1.12); g.lathe([(.115, 1.28), (.125, 1.33), (.09, 1.36)], 'den', 9)
    k = 0
    for u in np.arange(u0 + 2.2, u1 - 1.5, 3.6): leu(u, v1 - 3.4, 0, k); k += 1
    for v in np.arange(v0 + 10, v1 - 6, 3.6): leu(u0 + 2.0, v, 90, k); leu(u1 - 2.0, v, -90, k + 1); k += 2
    for t in range(9): f = t / 9; u, v = -21 + (-46 + 21) * f, -82 + (-110 + 82) * f; leu(u - 3.2, v + 2.2, 130 - 90 - 0, k); k += 1
    [cotco(g, u, v, 6.0, 'ngu', 1.5, q.uniform(0, 90), hang=1) for u, v in ((-12, -46.6), (0, -46.8), (14, -47), (28, -47.4), (-15, -70), (31, -70), (-26, -86), (-40, -102))]
def cunhan(g):
    """16 November 2013: a class in gowns has its picture taken before the drum, others stand about by the well and in the great court. Nobody in particular"""
    import hinh, noi
    noi.MAT['vm_nguoi'] = 'nguoi'; q = np.random.default_rng(16)
    def nguoi(u, v, y, h, k, mu=True, quan=None, hoa=False):
        o = hinh.cunhan(k); s = q.uniform(.955, 1.03) * (1.05 if k == 'c' else 1); P1 = lambda n: (lambda P, c=noi.cel(n, .15, .15, .85, .85): np.stack([c[0] + (c[2] - c[0]) * ((P[:, 0] * 4) % 1), c[1] + (c[3] - c[1]) * ((P[:, 1] * 4) % 1)], 1)); quan = quan or ('#ffffff', '#ffffff', '#f0b8cc', '#3a3a44', '#7ab4d8', '#ffffff')[int(q.integers(0, 6))]
        with g.uv(u, v, y, ry=h + q.uniform(-7, 7)):
            with g.at(s=s):
                noi.dat(g, o['ao'], 'nguoi', noi.phang('cnao', -.37, .37, .24, 1.82)); noi.dat(g, o['dau'], 'nguoi', lambda P: np.where((P[:, 2] > -.02)[:, None], noi.phang('cnmat2' if k == 'c' else 'cnmat', -.10, .10, 1.385, 1.585)(P), P1('cnda')(P)))
                noi.dat(g, o['toc'], 'nguoi', P1('cntoc')); noi.dat(g, o['tay'], 'nguoi', P1('cnda')); noi.dat(g, o['quan'], 'nguoi' + (quan if k != 'c' else ''), P1('cntrang' if k != 'c' else 'cnden')); noi.dat(g, o['giay'], 'nguoi', P1('cnden'))
                if mu: noi.dat(g, o['mu'], 'nguoi#8a94c0', P1('cnden')); g.tube([(0, 1.612, 0), (.09, 1.612, .05), (.125, 1.60, .07), (.128, 1.50, .075), (.127, 1.42, .075)], [.003, .003, .003, .004, .010], 'daydo', 4)
                if k == 'b': 
                    with g.at(-.19, 1.90, .16, rx=-6): g.box(-.10, -.10, -.006, .10, .18, .006, 'daydo', lm=0); noi.mattruoc(g, 'cnbang', -.10, -.10, .10, .18, .0075)
                elif hoa: 
                    with g.at(.02, .80, .30, rx=-10): g.lathe([(.012, 0), (.075, .20), (.095, .26)], 'mt#eadfce', 9); g.lathe([(.090, .26), (.012, .02)], 'mt#d8c8b4', 9); noi.hoa(g, 0, 0, .14, 'hong' if u % 1 < .5 else 'cuc', .52, 2)
                else:
                    with g.at(0, .85, .305, rx=-8): g.box(-.105, 0, -.006, .105, .295, .006, 'daydo', lm=0); noi.mattruoc(g, 'cnbang', -.105, 0, .105, .295, .0075)
    U, V = 23.2, 273.4                                             # three rows before the drum
    for r, (n, dv, y, w) in enumerate(((11, 6.55, G0, .60), (10, 5.75, G0, .60), (8, 4.75, G0 + .22, .56))):
        for i in range(n): k = 'b' if r == 1 and i % 3 == 1 else 'c' if r == 2 and i % 2 == 0 else 'a'; nguoi(U + (i - (n - 1) / 2) * w, V - dv, y, 0, k, not (r == 0 and i % 4 == 2), None, r == 0 and i in (3, 7))
    for u, v, h, k, m, f in ((-10.6, 147.6, 160, 'a', True, False), (-9.9, 147.9, 200, 'a', False, True), (-9.2, 147.5, 185, 'b', True, False), (5.6, 180.6, -10, 'a', True, False), (6.3, 180.9, 14, 'a', False, True), (4.9, 180.8, -24, 'c', True, False), (3.0, 104.2, 8, 'a', True, False), (3.7, 104.4, -16, 'a', True, True)): nguoi(u, v, G0, h, k, m, None, f)
SETS = {'cunhan': cunhan, 'bay-a': bay_a, 'bay-b': bay_b, 'bay-c': bay_c, 'bay-d': bay_d, 'tet11': tet11, 'tet13': tet13, 'den11': den11, 'hc': hoichu}
import xe; SETS['xe'] = xe.xe                                        # the cars along the wall (their own file)
