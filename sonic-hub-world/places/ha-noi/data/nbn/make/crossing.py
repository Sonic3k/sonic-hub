"""the crossing of Liễu Giai and Đội Cấn, in Liễu Giai's own frame: 98, a T before Văn Cao was cut through; 10, Văn Cao open, lawns; 14, new kerbs, crossings for walkers, a hoarding round the unfinished house"""
from lieugiai import *
XR = [(-388.5, -190.), (-388.5, -134.)]                                          # its edge toward Đội Cấn's set (the region's metres)
def ringx():
    a = [LGF.to(__import__('shapely').geometry.Point(*p)) for p in XR]; return P_([(a[0].x, a[0].y), (a[1].x, a[1].y), (-37.5, 18.), (-37.5, 36.5), (45., 36.5), (62., 25.), (62., -14.), (45., -21.), (40., -36.), (36., -50.)])
def isle(k, g, road, era, seed=1):
    red = era == '14'; i1 = g.buffer(-.35); walk(k, g.difference(i1), road, 'concrete#b9b2a4', y=.17, kw=0, lm=5, kerb='concrete#b4ada0', two=('mt#c23a32', 'mt#e6e2d8') if red else None); lay(k, i1, .175, 'grass', 5); i2 = g.buffer(-2.2)
    for q in parts(i2):
        c = np.array(q.simplify(.2).exterior.coords); lay(k, q, .36, 'bed', 5); [skin(k, [(p[0], .17, p[1]), (r[0], .17, r[1]), (r[0], .36, r[1]), (p[0], .36, p[1])], None, ((p[0] + r[0]) - q.centroid.x, 1, (p[1] + r[1]) - q.centroid.y), 'bed', 0) for p, r in zip(c[:-1], c[1:])]
def emblem(k, x, z):
    """a mast with a wheel of lamps (a festive sign that stood on Văn Cao's lawn in 2014)"""
    k.cyl((x, .15, z), (x, 11.5, z), .12, 'me#b0b4b6', n=10); a = np.linspace(0, 6.283, 25); [k.tube([(x + r * np.cos(t), 13. + r * np.sin(t), z) for t in a], w, m, n=5, caps=False) for r, w, m in ((1.55, .10, 'gl#d8b23a'), (1.05, .05, 'gl#d23a3a'))]; [k.cyl((x + .35 * np.cos(t), 13. + .35 * np.sin(t), z), (x + 1.5 * np.cos(t), 13. + 1.5 * np.sin(t), z), .03, 'gl#d8b23a', n=4) for t in a[::3]]; ell(k, (x, 13., z), (.32, .32, .12), 'gl#d23a3a', 10, 6)
def signal(k, u, v, face, arm=0., h=3.2):
    """traffic lights on a post; face: the way the lights look (degrees of the frame's own ry)"""
    with k.at(u, .13, v, ry=face):
        k.cyl((0, 0, 0), (0, h + (2.4 if arm else 0), 0), .06 + .03 * bool(arm), 'mt#d8b83a' if 0 else 'me#8f9496', n=9)
        for x, y in ((0, h - .9),) + (((arm, h + 1.6),) if arm else ()):
            k.box(x - .15, y, .06, x + .15, y + .95, .22, 'pl#1c1e20', lm=0); [ell(k, (x, y + .16 + i * .31, .23), (.10, .10, .03), 'gl#' + c, 9, 5) for i, c in enumerate(('2a7a3a', '8a6a1a', 'c22a22'))]
        arm and k.cyl((0, h + 2.2, 0), (arm, h + 2.2, 0), .04, 'me#8f9496', n=7)
def fence_garden(k, era):
    P = [(27., 36.4), (25.6, 25.), (25.8, 13.), (30., 8.8), (45., 12.4)]; g = np.random.default_rng(31); old = era == '98'
    gardenwall(k, P, .95 if not old else .6, 1.0 if not old else 1.9, 'stucco#e2c894' if not old else 'stucco#d8d2c0', 'stucco#eadcb8', step=3.4, iron='mt#7a8a84'); flat(k, [(27.2, 36.5), (25.8, 25.), (26., 13.2), (30.2, 9.), (45., 12.6), (45., 36.5)], .2, 'grass', 4)
    not old and [hedge(k, a, b, .8, .8, .3) for a, b in (((27.4, 25.5), (28.4, 36.)), ((27.2, 13.6), (27.2, 25.)))]
    for i, (u, v) in enumerate(((31., 14.5), (36.5, 16.), (42., 18.), (29.6, 20.5), (35., 23.), (41., 25.5), (30.4, 28.), (36.6, 30.5), (42.5, 32.5), (31.5, 34.5))): xacu(k, u, v, (8.8 + (i * 7 % 5) * .5) * (.55 if old else 1), (3.6 + (i % 3) * .4) * (.55 if old else 1), 700 + i, 520 if not old else 170, .24 if not old else .08, white=False, tint=('#98aa7c', '#a4b488', '#8fa074')[i % 3])
def x(k, SG, era):
    R = ringx(); g = np.random.default_rng(8)
    if era == '98': x98(k, SG, R); return
    road = LGF.to(city(0)).buffer(.02); mid = box(-9.5, -4., 9.5, 60); road = unary_union([road, mid, box(-18.4, -6, 18.4, 60)]); inside = R.intersection(road); non = R.difference(road); lay(k, inside, 0, 'asphalt#c4c1bb', 5); med = []; isl = []; wk = []
    for q in parts(non):
        c = q.centroid
        if abs(c.x) < 9.5 and c.y < -15: med.append(q)
        elif q.area < 520 and q.distance(R.exterior) > .3: isl.append(q)
        else: wk.append(q)
    W_ = unary_union(wk); walk(k, W_, road, sq_walk(era)['mat'], kerb='concrete#aaa59b', lm=7); [isle(k, q, road, era, i) for i, q in enumerate(isl)]
    for q in med:                                                            # Văn Cao's lawn ends here
        i1, i2 = q.buffer(-.3), q.buffer(-1.5); walk(k, q.difference(i1), road, 'concrete#b9b2a4', y=.17, kw=0, lm=5, kerb='concrete#b4ada0', two=('mt#c23a32', 'mt#e6e2d8') if era == '14' else None); lay(k, i1, .175, 'grass', 5); v1 = q.bounds[3]; bed_(k, -2.4, v1 - 12, 2.4, v1 - 5); [hedge(k, *s_, .32, .32, .18) for s_ in (((-2.9, v1 - 12.5), (2.9, v1 - 12.5)), ((2.9, v1 - 12.5), (2.9, v1 - 4.5)), ((2.9, v1 - 4.5), (-2.9, v1 - 4.5)), ((-2.9, v1 - 4.5), (-2.9, v1 - 12.5)))]; globes(k, 0, v1 - 15, .18); era == '14' and emblem(k, 0, v1 - 3.4)
    # the head of Liễu Giai's own lawn
    if era == '10': O = [(7.55 * np.cos(t), (32.6 if np.sin(t) < 0 else 147.9) + 2.6 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]]
    else: w, b = 7.55, 150.5; O = [(-w, b - 2), (-w * .8, b - .6), (0, b), (w * .8, b - .6), (w, b - 2), (w, 100), (w - .8, 82), (w - 4.2, 58), (w - 7.8, 30), (-w + 4.4, 14), (-w + 2.4, 9.4), (-w + 1.4, 9.6), (-w + .2, 13)]
    med_(k, P_(O), box(-40, -60, 40, 36.5), era)
    if era == '14':
        [clump(k, -4.6 + (v - 18) * .03, v, .6, .7, .18, int(v * 3), '#86a058') for v in np.arange(18, 36, 2.4)]; zebra(k, (-18., 5.2), (18., 5.2), 3.2); zebra(k, (-20., -29.6), (-9., -29.6), 3.); zebra(k, (9., -29.6), (19.5, -29.6), 3.); zebra(k, (-31.5, -20.8), (-29., -12.), 3.); zebra(k, (24.6, -4.4), (22.4, 4.4), 3.)
        for u in (-14.6, -10.9, 14.6, 10.9): dashes(k, (u, 9.), (u, 36.5), .12, 2., 6.)
    for u, v, s, f in ((-20.2, 12.4, 'tenphoLG', 0), (-31.6, -8.6, 'tenphoDC', 90), (20.6, -22.4, 'tenphoVC', 180)):
        with k.at(u, .13, v, ry=f): k.cyl((0, 0, 0), (0, 2.7, 0), .035, 'mt#d8d8d4', n=7); SG.put(k, s, -.02, 2.2, .04, lm=0, thick=.03)
    fence_garden(k, era)
    # the south-west corner
    if era == '14':
        for (a, b) in (((-27.4, 36.4), (-27.4, 9.)), ((-27.4, 9.), (-37.4, 2.6))):
            a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); n = int(L / 1.3)
            for i in range(n): p, q = a + (b - a) * i / n, a + (b - a) * (i + .97) / n; [skin(k, [(p[0], .1, p[1]), (q[0], .1, q[1]), (q[0], 2.35, q[1]), (p[0], 2.35, p[1])], None, (p[0] + s * 40, 1, p[1] - s * 9), 'hoard#4f8f6e', 6) for s in (1, -1)]
        with Wd(k, 27.35, 30.): SG.put(k, 'hopthu', 1., .4, .05, lm=12, thick=.03)
        lay(k, box(-37.4, 9., -27.6, 36.4), .12, 'yardcon#b4a890', 3)
        for u, v, h, r, s, n in ((-22.6, 30., 8.4, 3., 1, 420), (-23.0, 21.6, 8.8, 3.4, 2, 480), (-23.4, 13., 9.4, 3.8, 3, 560), (-33.5, 0.5, 11., 4.6, 4, 820), (-41., -3., 11.5, 4.6, 5, 820)): xacu(k, u, v, h, r, s + 720, n, .26, tint='#96a87a')
    else:
        lay(k, box(-37.4, 6., -27.6, 36.4), .12, 'yardcon#b8ac96', 3); gardenwall(k, [(-27.4, 36.4), (-27.4, 24.)], 1.6, 1.7, 'greywash#c8c0ae', 'stucco#d0c8b4', step=5); gardenwall(k, [(-27.4, 17.), (-27.4, 6.)], 1.6, 1.7, 'greywash#c8c0ae', 'stucco#d0c8b4', step=5)
        with k.at(-36.5, .12, -3.4, ry=-3): block(k, 0, 0, 9., 6., 0, 3.2, 'greywash#c8bea6', None, lm=5); gable(k, 0, 0, 9., 6., 3.2, 1.6, 'tin#a84a3c', over=.4, wall='greywash#c8bea6', lm=5)
        for i, (u, v, c) in enumerate(((-34., 11., '#e4e4e0'), (-31., 11.2, '#23262c'), (-34.2, 20., '#8a8e94'), (-31.4, 20.4, '#6a1a20'), (-34., 29., '#d8dadc'))):
            with k.at(u, .13, v, ry=90 + i): car(k, c)
        for u, v, h, r, s, n in ((-22.8, 30., 7.6, 2.8, 1, 380), (-23.0, 14., 8.4, 3.4, 3, 480), (-40.5, -7., 10.5, 4.4, 4, 760)): xacu(k, u, v, h, r, s + 720, n, .24, tint='#96a87a')
    # the north side: a green corner, trees along Văn Cao
    for u, v, h, r, s, n in ((-23.6, -34., 8., 3.2, 11, 440), (-24., -44., 8.6, 3.4, 12, 480), (23.6, -33., 8.2, 3.2, 13, 440), (24.4, -43., 8., 3., 14, 420), (31., -20., 8.4, 3.4, 15, 480)): xacu(k, u, v, h, r, s + 740, n, .2, tint='#a4b488')
    for u, v, dx, dz in ((-20., 25., 1, 0), (20.2, 22., -1, 0), (-29., -24., 1, .3), (27., -13., -1, .2), (20.6, -38., -1, 0)): tall(k, u, v, dx, dz)
    if era == '14':
        for v, n in ((14., 4), (26., 5)):
            for i in range(n):
                with k.at(-25.6 + g.uniform(-.2, .2), .13, v + i * .82, ry=g.uniform(-8, 8)): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#e4e2da']), g.choice(['wave', 'scooter']))
def x98(k, SG, R):
    g = np.random.default_rng(9); DC = LineString([(-60., -22.6), (-54.7, -21.3), (-13., -12.), (12., -5.), (64., 9.)]).buffer(4.2); fun = P_([(-18.45, 60), (-18.45, 14.), (-23., 2.), (-32., -14.), (16., -4.), (30., 1.), (20.5, 12.), (18.45, 20.), (18.45, 60)]); road = unary_union([DC, fun]); inside = road.intersection(R); lay(k, inside, 0, 'asphalt#b3ada3', 5)
    walk(k, R.difference(road), road, 'pave#b4aca0', kerb='concrete#aaa59b', lm=6)
    # houses along Đội Cấn's north side, where the avenue came later
    N_ = [(-52., -28.4), (-13., -19.6), (12., -12.4), (44., -3.8)]; COL = ['#e4cf96', '#d8dcd2', '#dfc48c', '#d2cdbc', '#e2c4a0', '#cfd8d0', '#dccaa4']; B_ = ['b98a', 'b98b', 'b98c', 'b98d', 'b98e', 'b98f', 'b98g', 'b98h']
    for a, b in zip(N_[:-1], N_[1:]):
        a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); d = (b - a) / L; t = 0; ry = -np.degrees(np.arctan2(d[1], d[0]))
        while t < L - 2.4:
            W = min(g.uniform(3.8, 6.2), L - t); fl = 1 + (g.random() > .5) + (g.random() > .9); p = a + d * t; gk = g.choice(['door', 'goods', 'eat', 'door', 'cloth', 'goods']); dc = g.choice(['mt#3f6a54', 'mt#7a4a30', 'mt#4a6a7a'])
            with k.at(p[0], 0, p[1], ry=ry): tube(k, W + .02, 9, fl, g.choice(COL), '#e8e0cc', gk, 3.4, 3.1, [dict(k='balc', rail='solid', dc=dc) if g.random() < .5 else dict(k='shut', dc=dc), dict(k='win', fr='mt#8a7a5a')], seed=int(t * 91 + a[0] * 7) % 9973, wall=g.choice(['limewhite', 'stucco', 'greywash']), top='pitch' if g.random() < .7 or fl == 1 else 'flat', tank_=False, par=0 if fl == 1 else .5, gq=dict(dc=dc, x0=max(.3, W * .5 - 1.35), x1=min(W - .3, W * .5 + 1.35)) if gk != 'eat' else dict(), SG=SG, sign=g.choice(B_) if gk != 'door' else None, sw=min(W - .5, 3.1), awn=dict(y=2.55, out=1.2, drop=.5, mat=g.choice(['cloth2#7a7a64', 'cloth2#5a6a78'])) if gk in ('goods', 'eat') and g.random() < .5 else None)
            t += W
    fence_garden(k, '98')
    # the field at the south-west corner: a brick wall, young trees, a stall for tea
    k.box(-28.2, 0, 6., -28., 1.6, 36.4, 'brick#c8a898', lm=6, skip=''); lay(k, box(-37.4, 4., -28.3, 36.4), .11, 'yardcon#b0a48a', 3)
    for u, v, h, r, s, n in ((-32.5, 10., 7.5, 3., 1, 380), (-34., 20., 8.4, 3.4, 2, 460), (-31.8, 30., 7.2, 2.8, 3, 360), (-42., -6., 9.6, 4., 4, 640), (-33., -1.5, 8.6, 3.4, 5, 480), (-23.6, 24., 5.6, 1.9, 6, 190), (-23.6, 32., 5.4, 1.8, 7, 180), (23.4, 30., 5.4, 1.8, 8, 180), (-6., -22.6 if 0 else -17.6, 6.5, 2.4, 9, 260)): xacu(k, u, v, h, r, s + 760, n, .2 if h > 7 else .09, tint='#a4b488')
    with k.at(-25.4, .13, 12., ry=80): table(k, .9, .5, .5, 'mt#6a4a34', 'mt#5a3e2c'); [stool_at(k, a, b, '#8a5a34') for a, b in ((-.7, 0), (.7, .1), (0, .6))]; k.sheet(lambda u, v: np.array([-1.2 + 2.4 * u, 2.1 - .25 * v, -.9 + 1.9 * v]), 6, 3, 'cloth2#7a8a6a', lm=8); [k.cyl((a, 0, b), (a, 2.1, b), .02, 'mt#8a7a5a', n=5) for a in (-1.2, 1.2) for b in (-.9, 1.)]
    for u, v, s in ((-19.6, 26., 1), (19.6, 22., -1)): lamp98(k, u, v, s)
    lamp98(k, -36., -24.6, 1); lamp98(k, 30., -4.4, -1)
    for u, v, a_ in ((-24.6, 15.4, 70), (-24.8, 16.4, 74), (24.4, 26., 100), (-20., -21.6, 200)):
        with k.at(u, .13, v, ry=a_): xe_cyc(k, 'me#3a4a5a')
