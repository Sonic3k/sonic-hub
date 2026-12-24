"""Liễu Giai in its own frame (u across, east +; v along, south +, from the crossing with Đội Cấn): fronts and walks (f), the middle with its two roadways (m), stretch by stretch; 98, 10 (2003-2012), 14"""
from lgkit import *
V = {1: (36.5, 157.), 2: (157., 368.), 3: (368., 545.), 4: (545., 640.)}; UW, UE = -27.6, 27.0
# the ground each has for its own, in this frame
RG = {'1W': [(-18.45, 36.5), (-18.45, 157), (-39.4, 157), (-39.4, 36.5)], '1E': [(18.45, 36.5), (105, 36.5), (105, 150), (74, 150), (74, 171), (36.9, 171), (36.9, 157), (18.45, 157)],
      '2W': [(-18.45, 157), (-18.45, 368), (-37, 368), (-37, 310), (-47, 310), (-47, 291.5), (-43, 291.5), (-43, 264.8), (-66.5, 264.8), (-66.5, 250), (-46, 231), (-39.6, 231), (-39.6, 186.6), (-47.8, 186.6), (-47.8, 172.4), (-39, 170), (-39, 157)],
      '2E': [(18.45, 157), (36.9, 157), (36.9, 171), (42.6, 171), (42.6, 220), (52.5, 220), (52.5, 237), (40.2, 237), (40.2, 263), (44.2, 267.5), (44.2, 313.5), (58.4, 313.5), (58.4, 329), (98, 329), (98, 345.4), (44, 345.4), (36, 354), (36, 368), (18.45, 368)],
      '3W': [(-18.45, 368), (-18.45, 540), (-36, 540), (-36, 532), (-66, 532), (-66, 446.4), (-49.4, 446.4), (-49.4, 392), (-36, 388), (-36, 368)], '3E': [(18.45, 368), (18.45, 616), (60, 616), (60, 487), (100, 487), (100, 398), (62, 384), (62, 368)],
      '1M': [(-18.45, 36.5), (18.45, 36.5), (18.45, 175.5), (-18.45, 175.5)], '2M': [(-18.45, 175.5), (18.45, 175.5), (18.45, 368), (-18.45, 368)], '3M': [(-18.45, 368), (18.45, 368), (18.45, 655), (-18.45, 655)], '3M14': [(-18.45, 368), (18.45, 368), (18.45, 545), (-18.45, 545)], 'FLY': [(-9.4, 545), (10.2, 545), (10.2, 972), (-9.4, 972)], 'HOARD': [(-9., 655), (10.4, 655), (10.4, 972), (-9., 972)]}
def rg(*n): return unary_union([P_(RG[i]) for i in n])
def strip_(a, b, u0=-60, u1=60): return box(u0, a, u1, b)
def _g(k, a, b, era, u0, u1, extra=None, wm=None):
    """walks out to the plots' edge, on both sides, cut by the city's own roadways"""
    n = {V[1][0]: '1', V[2][0]: '2'}[a]; road = LGF.to(city(0)); mid = box(-18.45, a - 1, 18.45, b + 1); R0 = rg(n + 'W', n + 'E'); full = unary_union([road, mid]); walk(k, R0.difference(full), full, wm or sq_walk(era)['mat'], kerb='concrete#aaa59b', lm=7); lay(k, road.intersection(R0).difference(mid), 0, 'asphalt#b9b6b0', 5)
def _w(k, SG, v0, v1, *a, **q):
    """a house of the west side between v0 and v1"""
    u = q.pop('u', -UW); W = v1 - v0
    with Wd(k, u, v1): return tube(k, W, q.pop('D', 11), *a[:4], q.pop('h0', 3.8), q.pop('h', 3.4), a[4], seed=int(v0 * 17) % 9973, SG=SG, **q)
def _e(k, SG, v0, v1, *a, **q):
    u = q.pop('u', UE); W = v1 - v0
    with E(k, u, v0): return tube(k, W, q.pop('D', 11), *a[:4], q.pop('h0', 3.8), q.pop('h', 3.4), a[4], seed=int(v0 * 13) % 9973, SG=SG, **q)
# ── the middle ──
def corners(k, g, a, b, era):
    """the roadway goes on round the strip's rounded ends"""
    lay(k, box(-7.6, a, 7.6, b).difference(g), -.008, 'asphalt#c4c1bb' if era != '98' else 'asphalt#b3ada3', 5)
def median(k, SG, a, b, era, w=7.55, tipN=False):
    """the raised strip between the roadways from v a to b, rounded at its ends"""
    if tipN: O = [(-w, b - 2), (-w * .8, b - .6), (0, b), (w * .8, b - .6), (w, b - 2), (w, a + 70), (w * .62, a + 45), (-w + 4.2, a + 12), (-w + 2.6, a), (-w + 1.2, a), (-w, a + 8)]
    else: O = [(w * np.cos(t), (a + 2.6 if np.sin(t) < 0 else b - 2.6) + 2.6 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]]
    g = P_(O); road = box(-30, a - 20, 30, b + 20).difference(g); red = era == '14'; corners(k, g, a, b, era)
    if era == '98': walk(k, g, road, 'grass', y=.17, kerb='concrete#b9b2a4', kw=.22, lm=4)
    else:
        i1, i2 = g.buffer(-.3), g.buffer(-1.22); walk(k, g.difference(i1), road, 'concrete#b9b2a4', y=.17, kw=0, lm=5, kerb='concrete#b4ada0', two=('mt#c23a32', 'mt#e6e2d8') if red else None); lay(k, i1.difference(i2), .165, 'startile', 6); lay(k, i2, .18, 'grass', 4)
        c = np.array(i2.buffer(-.12).exterior.coords)
        for p, q in zip(c[:-1], c[1:]):
            if np.linalg.norm(q - p) > .4 or 1: hedge(k, p, q, .26, .17, .18)
def road_(k, a, b, era):
    c = 'asphalt#c4c1bb' if era != '98' else 'asphalt#b3ada3'; lay(k, unary_union([box(-18.45, a, -7.3, b), box(7.3, a, 18.45, b)]), 0, c, 5)
    if era != '98':
        for u in (-14.6, -10.9, 14.6, 10.9): dashes(k, (u, a + .5), (u, b - .5), .12, 2., 6.)
        [k.box(s * 18.0 - .05, .001, a, s * 18.0 + .05, .006, b, 'pl#cfcdc4', lm=0) for s in (-1, 1)] if era == '14' else None
    for v in np.arange(a + 9, b - 3, 28.):
        for s in (-1, 1): k.box(s * 18.2 - .22, .001, v, s * 18.2 + .22, .008, v + .8, 'mt#3c3a36', lm=0)
def m1(k, SG, era):
    a, b = V[1]; road_(k, a, b + 18.5, era)
    lay(k, box(-7.3, 150.6, 7.3, 175.5), 0, 'asphalt#c4c1bb', 5)
    if era != '14': lay(k, box(-7.6, a, 7.6, 40), 0, 'asphalt#c4c1bb', 5) if era == '98' else None
    if era == '98': 
        median(k, SG, 38, 157, era); g = np.random.default_rng(1)
        for v in np.arange(46, 152, 7.2): [clump(k, s, v + g.uniform(-1, 1), g.uniform(.7, 1.2), g.uniform(.6, 1.1), .17, int(v * 3 + s), g.choice(['#8aa05a', '#9ab068', '#b8a058'])) for s in (-3.6, 3.6)]
        for v in (62, 96, 130): bed_(k, -2.4, v - 5, 2.4, v + 5)
        return
    lay(k, box(-7.3, a, 7.3, 104), -.012, 'asphalt#c4c1bb', 4) if era == '14' else None
    if era == '10':
        _m1cut(k, SG, era); [clump(k, 0, v, 3.0, 1.5, .18, int(v), '#6f8a4a') for v in (68, 115)]; [(hedge(k, (-3.9 * np.cos(t), v + 3.9 * np.sin(t)), (-3.9 * np.cos(t + .4), v + 3.9 * np.sin(t + .4)), .3, .34, .18)) for v in (68, 115) for t in np.arange(0, 6.28, .4)]; bed_(k, -3.4, 86, 3.4, 98); bed_(k, -2.6, 131, 2.6, 142); [hedge(k, *q, .34, .30, .18) for v0, v1, w in ((86, 98, 3.8), (131, 142, 3.0)) for q in (((-w, v0 - .5), (w, v0 - .5)), ((w, v0 - .5), (w, v1 + .5)), ((w, v1 + .5), (-w, v1 + .5)), ((-w, v1 + .5), (-w, v0 - .5)))]
        for v in (48, 80, 106, 146): globes(k, 0, v, .18)
        return
    _m1cut(k, SG, era)                                                        # 30/11/2013: hedges clipped in steps, winding; a dark basin farther on
    for v0, u0, f in ((62, -3.2, .52), (77, -2.0, .72), (94, -.2, 1.)):
        for w, h in ((4.6, .32), (3.3, .55), (2.1, .80)): t = np.linspace(0, 2 * np.pi, 15); c = [(u0 + w * f * np.cos(q), v0 + (w + 2.6) * f * np.sin(q)) for q in t]; [hedge(k, p, q, .42, h, .18) for p, q in zip(c[:-1], c[1:])]
    for v in np.arange(39, 54, 2.2): clump(k, -5.0 + (v - 39) * .06, v, .7, .7, .18, int(v * 2), '#86a058')
    k.box(-2.6, .18, 122, 2.6, .34, 145, 'stucco#b9b2a4', lm=5); k.quad((-2.3, .345, 144.7), (2.3, .345, 144.7), (2.3, .345, 122.3), (-2.3, .345, 122.3), 'gl#1c2420', lm=4)
    for v in (50, 85, 108, 148): globes(k, 0 if v > 90 else -4.4 if v < 60 else -1.2, v, .18)
    for v, s in ((103, 3), (112, 4), (117, 5)): cofan(k, (-1) ** s * 2.2, v, 2.6, s, .18)
def _m1cut(k, SG, era):
    """the middle's first length reaches into the crossing's own set: here from v 36.5 on"""
    w = 7.55; b = 150.5; a = V[1][0]
    if era == '10': O = [(w * np.cos(t), (32.6 if np.sin(t) < 0 else b - 2.6) + 2.6 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]]
    else: O = [(-w, b - 2), (-w * .8, b - .6), (0, b), (w * .8, b - .6), (w, b - 2), (w, 100), (w - .8, 82), (w - 4.2, 58), (w - 7.8, 30), (-w + 4.4, 14), (-w + 2.4, 9.4), (-w + 1.4, 9.6), (-w + .2, 13)]
    med_(k, P_(O), box(-40, a, 40, 200), era); corners(k, P_(O), a, b + .1, era)
def med_(k, g0, clip, era):
    full = box(-40, -60, 40, 700); road = full.difference(g0); red = era == '14'; i1, i2 = g0.buffer(-.3), g0.buffer(-1.22); q = lambda s: s.intersection(clip)
    walk(k, q(g0.difference(i1)), road, 'concrete#b9b2a4', y=.17, kw=0, lm=5, kerb='concrete#b4ada0', two=('mt#c23a32', 'mt#e6e2d8') if red else None); lay(k, q(i1.difference(i2)), .165, 'startile', 6); lay(k, q(i2), .18, 'grass', 4); c = np.array(i2.buffer(-.12).simplify(.05).exterior.coords)
    for p, r in zip(c[:-1], c[1:]):
        l = LineString([p, r]).intersection(clip)
        if l.length > .1: z = np.array(l.coords); hedge(k, z[0], z[-1], .26, .17, .18)
def bed_(k, u0, v0, u1, v1, h=.24): k.box(u0, .18, v0, u1, .18 + h, v1, 'bed', lm=5)
def m2(k, SG, era):
    a, b = 175.5, 368.; road_(k, a, b, era); lay(k, box(-7.3, 343.5, 7.3, 368), 0, 'asphalt#c4c1bb', 5); median(k, SG, 175.5, 343.5, era); g = np.random.default_rng(2)
    if era == '98':
        for v in np.arange(184, 338, 6.4): [clump(k, s, v + g.uniform(-1, 1), g.uniform(.7, 1.3), g.uniform(.6, 1.2), .17, int(v * 3 + s), g.choice(['#8aa05a', '#9ab068', '#b8a058'])) for s in (-3.4, 3.4)]
        [clump(k, 0, v, 2.2, 1.6, .17, int(v), '#7a9450') for v in (208, 216, 224, 306, 314, 322)]; return
    for v in (206, 214.5, 223, 231, 306, 314.5, 323): clump(k, 0, v, 2.9, 1.7, .18, int(v), '#93b06a')
    for i, v in enumerate(np.arange(181, 200, 3.1)): cofan(k, 2.4 * (-1) ** i, v, 2.6 + g.uniform(-.4, .7), i + 1, .18)
    for i, v in enumerate((239, 244, 249, 262, 268, 274, 280, 286, 292)): cofan(k, 2.2 * (-1) ** i, v, 2.8 + g.uniform(-.4, .7), i + 21, .18)
    for v in np.arange(236, 300, 4.6): clump(k, 0, v, .8, .8, .18, int(v * 2), '#7f9a55')
    lay(k, box(-7.2, 254.6, 7.2, 256.0), .19, 'redbrick#f0dcd0', 6)
    for v in (178.6, 203, 228, 253, 278, 303, 330): globes(k, 0 if v != 178.6 else 4.6, v, .18)
    for v0, v1 in ((328.5, 340.5),): bed_(k, -3.4, v0, 3.4, v1); [hedge(k, *q, .34, .30, .18) for w in (3.8,) for q in (((-w, v0 - .5), (w, v0 - .5)), ((w, v0 - .5), (w, v1 + .5)), ((w, v1 + .5), (-w, v1 + .5)), ((-w, v1 + .5), (-w, v0 - .5)))]
# ── stretch 1: from the glass house to the first side street (v 36.5 … 157) ──
def f1(k, SG, era):
    a, b = V[1]; _g(k, a, b, '10', -42, 105); g = np.random.default_rng(11); bl = lambda **q: dict(k='balc', **q)
    _w(k, SG, 38.4, 47.0, 4, '#dfe0d8', '#eceae2', 'goods', [bl(rail='balus', out=.9), dict(k='win', n=2)], sign='minhduong', sy=2.95, top='pitch', awn=dict(y=2.8, out=1.5, drop=.45, mat='cloth2#d8c24a'), gq=dict(x0=.5, x1=7.9))
    for v0, v1 in ((47.4, 53.0), (53.1, 58.7)): _w(k, SG, v0, v1, 4, '#dfb84c', '#ece0b0', 'glass', [bl(rail='balus', out=.9, dc='mt#a85a30'), bl(rail='balus', out=.7, dc='mt#a85a30')], sign='photoAo', sy=2.9, top='pitch')
    _w(k, SG, 59.0, 63.0, 4, '#ddd6c4', '#e8e4d8', 'roll', [dict(k='win', n=1, w=1.7), dict(k='win', n=1, w=1.7)], top='flat')
    _w(k, SG, 63.2, 76.6, 5, '#cfcfca', '#b9bab6', 'glass', [dict(k='win', n=3, w=2.1, fr='pl#4a4e52'), dict(k='win', n=3, w=2.1, fr='pl#4a4e52')], sign='ruou', sy=3.0, sw=7.6, sx=-.5, top='flat', gq=dict(x0=1.2, x1=12.2, fr='mt#5a3a2a')); [k.box(-UW - 55.34 if 0 else -27.58, 7.4 + i * .42, 64.0, -27.5, 7.46 + i * .42, 75.8, 'mt#9a9c98', lm=0) for i in range(0, 20) if i % 8 not in (3, 4, 5)]
    _w(k, SG, 77.0, 91.0, 6, '#dcd6c8', '#cfc8b8', 'glass', [dict(k='wide', fr='mt#5a3a2c'), dict(k='wide', fr='mt#5a3a2c')], top='flat', gq=dict(x0=.8, x1=13.2, fr='mt#5a2a26'), h0=4.4)
    with Wd(k, -UW, 91.0): SG.put(k, 'sakura', 1.2, 3.9, .22, w=11.6, lm=12, thick=.2, side='mt#6a2a20'); [SG.put(k, 'sakura2', x, 2.6, .12, lm=12, thick=.08) for x in (.5, 5.4, 10.2)]; k.box(0, 0, 0, .8, 4.2, .12, 'granite#8a3a34', lm=8); k.box(13.2, 0, 0, 14, 4.2, .12, 'granite#8a3a34', lm=8)
    _w(k, SG, 91.4, 99.6, 5, '#e2bd4e', '#eee2b8', 'glass', [bl(rail='balus', out=1.0, dc='mt#8a3a24'), dict(k='win', n=3, w=1.2)], sign='baba', sy=3.0, sw=7.4, top='pitch', gq=dict(fr='mt#a8242a'))
    with Wd(k, -UW, 99.6): k.net(np.array([[(6.4 + .9 * u, 6.2 - .6 * w_ - .1 * u, 1.1 + .1 * np.sin(u * 5)) for u in np.linspace(0, 1, 5)] for w_ in (1, .5, 0)]), 'flag', lm=8, uv=np.array([[(u, w_) for u in np.linspace(0, 1, 5)] for w_ in (0, .5, 1)]))
    _w(k, SG, 99.8, 105.6, 4, '#c4ced2', '#dfe4e4', 'door', [dict(k='win', n=2, fr='mt#2f6a54'), bl(rail='bars')], gq=dict(dc='mt#2f6a54'), sign='capheg', sy=2.95, top='tin')
    _w(k, SG, 108.0, 117.0, 3, '#a9cda0', '#d8e4cc', 'glass', [bl(rail='balus', dc='mt#c87a34', out=1.0, pots=1), dict(k='win', n=3, fr='mt#c87a34')], top='pitch', u=29.5); _w(k, SG, 117.3, 123.0, 5, '#d8d8d2', '#e6e6e0', 'glass', [bl(rail='bars'), dict(k='win', n=2)], sign='wine', sy=3.0, top='flat')
    _w(k, SG, 123.3, 130.4, 3, '#dfd6be', '#ece6d4', 'eat', [dict(k='win', n=2, w=1.8), bl(rail='balus')], sign='biahoi', sy=2.95, top='pitch', awn=dict(y=2.8, out=1.6, drop=.5, mat='cloth2#b83a34')); _w(k, SG, 130.5, 137.6, 3, '#dfd6be', '#ece6d4', 'goods', [dict(k='win', n=2, w=1.8), bl(rail='balus')], sign='tranh', sy=2.95, top='pitch')
    for v0, v1, fl, c, gk, s in ((138, 142.8, 2, '#c8b890', 'goods', 'traida'), (142.9, 147.4, 1, '#d2c8b0', 'eat', None), (147.5, 152.2, 2, '#b9c0b4', 'goods', None), (152.3, 156.6, 2, '#d8c09a', 'cloth', None)): _w(k, SG, v0, v1, fl, c, '#e4dcc8', gk, [dict(k='win', n=2)], sign=s, sy=2.7, top='pitch', h0=3.4, h=3.1, wall='greywash', awn=dict(y=2.65, out=1.5, drop=.5, mat='cloth2#5a7a8a'))
    # the west walk
    for v, h, r, s, n, t in ((45.5, 7.2, 2.4, 1, 300, .13), (54.6, 7.8, 2.8, 2, 360, .15), (104., 8.2, 3.2, 3, 460, .17), (112.6, 8.6, 3.4, 4, 520, .18), (124., 8.0, 3.0, 5, 420, .16), (141., 12., 4.6, 6, 860, .36), (147.4, 12.6, 4.8, 7, 900, .40), (154., 12.2, 4.6, 8, 860, .38)): street_tree(k, -20.3, v, h, r, s, n, t, white=v < 130 or v > 150)
    with k.at(-20.6, .13, 136.4, ry=90): shelter(k, SG, 8.6)
    for v in (62., 95., 120., 151.): tall(k, -19.3, v, 1, 0)
    for v, n in ((40., 5), (48.4, 6), (80., 5), (93.5, 4), (110., 4), (119., 3), (126., 5), (149., 4)):
        for i in range(n):
            with k.at(-24.6 + g.uniform(-.3, .3), .13, v + i * .82, ry=g.uniform(-8, 8)): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#e4e2da', '#5a1a24']), g.choice(['wave', 'scooter']))
    for v in (72., 131.): bin_(k, -19.6, v)
    # the east side: the Academy behind its garden wall
    gardenwall(k, [(27., 36.4), (27., 84.4)], .95, 1.0, step=4); hedge(k, (27.9, 37), (27.9, 70), .9, .9, .4); hedge(k, (27.9, 79), (27.9, 84), .9, .9, .4); grass(k, [(27.2, 36.5), (44, 36.5), (44, 84), (27.2, 84)], .2, 3); lay(k, box(44, 36.5, 105, 157).difference(P_([(41.4, 100.2), (41.3, 75.1), (58.2, 74.4), (64.2, 68.6), (64.1, 51.9), (90.8, 52.2), (90.4, 77.5), (98.8, 78.9), (98.9, 94.7), (89.2, 104.2), (67.3, 104.0), (66.9, 99.3)])), .14, 'pave#c4bcb0', 3); lay(k, box(27.2, 84.5, 44, 157), .14, 'pave#c4bcb0', 4)
    for v in (72.2, 76.6 if 0 else 79.6):
        with E(k, 26.7, v - 1.6): k.box(0, 0, -.35, 3.0, 1.95, 0, 'granite#8a5040', lm=10); SG.put(k, 'vienkhxh', .2, .12, .012, lm=0, thick=0)
    for v in (84.8, 94.2): k.box(26.6, 0, v - .45, 27.5, 3.0, v + .45, 'stucco#e2c894', lm=9); k.box(26.5, 3.0, v - .55, 27.6, 3.16, v + .55, 'stucco#eadcb8', lm=5)
    with E(k, 26.9, 85.6): SG.put(k, 'bangdo', .4, 2.55, .05, w=7.4, lm=12, thick=.03); [k.box(i * .55 + .3, .1, -.3, i * .55 + .34, 1.5, -.26, 'me#b8bcc0', lm=0) for i in range(14)]; [k.box(.3, y, -.31, 7.8, y + .04, -.25, 'me#b8bcc0', lm=0) for y in (.4, .9, 1.45)]
    gardenwall(k, [(27., 95.0), (27., 149.6)], .9, 2.1, step=3.4)
    k.box(29.5, 0, 97.5, 34.5, 3.0, 100.5, 'stucco#dcc48e', lm=6); k.box(29.2, 3.0, 97.2, 34.8, 3.15, 100.8, 'concrete', lm=4); k.quad((29.49, 1., 98.), (29.49, 1., 100.), (29.49, 2.3, 100.), (29.49, 2.3, 98.), 'gl#39464c', lm=0)
    A = [(41.4, 100.2), (41.3, 75.1), (58.2, 74.4), (64.2, 68.6), (64.1, 51.9), (90.8, 52.2), (90.4, 77.5), (98.8, 78.9), (98.9, 94.7), (89.2, 104.2), (67.3, 104.0), (66.9, 99.3)]
    tower(k, A, 48.5, 'acad', 0, only=None, lm=1.4); A_ = np.array(A); c = A_.mean(0); tower(k, [tuple(p) for p in A_ + (c - A_) * .10], 4.2, 'acad', 49.7, lm=1.2); teal = [((58.0, 74.35), (64.25, 68.4))]
    for (p, q) in teal: p, q = np.array(p), np.array(q); d = (q - p) / np.linalg.norm(q - p); o = np.array([-d[1], d[0]]) * -.35; o = o if (np.array([50, 60]) - p) @ o > 0 else -o; L = np.linalg.norm(q - p); skin(k, [(p[0] + o[0], 5, p[1] + o[1]), (q[0] + o[0], 5, q[1] + o[1]), (q[0] + o[0], 50, q[1] + o[1]), (p[0] + o[0], 50, p[1] + o[1])], [(0, 0), (L, 0), (L, 45), (0, 45)], (50, 10, 55), 'teal', 1.4)
    k.box(40.4, 0, 78, 41.4, 5.2, 97, 'stucco#d8c8a0', lm=4); k.box(37.0, 4.6, 84, 41.4, 5.2, 92, 'stucco#d8c8a0', lm=5); [k.box(37.2, 0, v, 37.7, 4.6, v + .5, 'stucco#d8c8a0', lm=4) for v in (84.2, 87.8, 91.3)]
    tower(k, [(85.1, 147.4), (42.6, 147.7), (42.4, 115.7), (84.2, 115.3)], 44.8, 'acad', 0, lm=1.3)
    for i in range(3): v0 = 116.4 + i * 10.6; q = [(41.9 - 1.5 * np.sin(t * np.pi), v0 + 9.8 * t) for t in np.linspace(0, 1, 6)]; [skin(k, [(a[0], 4.6, a[1]), (b[0], 4.6, b[1]), (b[0], 43.6, b[1]), (a[0], 43.6, a[1])], [(j * 1.95, 0), (j * 1.95 + 1.95, 0), (j * 1.95 + 1.95, 39), (j * 1.95, 39)], (0, 9, a[1]), 'teal', 1.6) for j, (a, b) in enumerate(zip(q[:-1], q[1:]))]; [k.box(a[0] - .22, 4.4, a[1] - .07, a[0] + .05, 44.6, a[1] + .07, 'pl#dfe4e4', lm=0) for a in q]
    k.box(40.6, 0, 116, 42.4, 4.4, 147, 'gl#3a4a50', lm=3); k.box(39.2, 4.2, 126, 42.4, 4.6, 138, 'stucco#d8dcd8', lm=4); tower(k, [(37.2, 152.6), (73., 151.9), (73.3, 169.6), (37.5, 170.4)], 30.6, 'brownst', 0, lm=1.4, pc='granite#a8705c')
    # palms and trees before it, then along the walk
    for i, (u, v) in enumerate(((31.5, 44.), (33.6, 48.), (31.2, 52.), (33.4, 56.), (31.4, 60.))): royal(k, u, v, 5.9 + (i * 37 % 10) * .14, i + 1, .2, L=3.3)
    for u, v, h, r, s, n in ((38., 41., 8.5, 3.6, 21, 480), (30.8, 66.5, 6.8, 2.7, 22, 340), (37.6, 63., 9., 3.8, 23, 560), (33., 101.5, 9.5, 4.0, 24, 620), (30.5, 106., 8., 3.2, 25, 420), (40., 110., 7., 2.6, 26, 300)): xacu(k, u, v, h, r, s, n, .22, white=False, tint='#a4b488')
    for v, h, r, s, n, le in ((40.6, 7.4, 2.6, 31, 340, (0, 0)), (62.5, 7.6, 2.4, 32, 300, (0, 2.2)), (74.4, 8.0, 2.8, 33, 380, (.3, .4)), (98., 7.4, 2.7, 34, 360, (0, 0)), (114.8, 9.4, 3.6, 35, 560, (.2, .3)), (127.4, 7.8, 2.6, 36, 340, (0, 0)), (135.6, 8.2, 2.8, 37, 380, (.4, 0)), (150.4, 9.2, 3.4, 38, 520, (0, .3))): street_tree(k, 20.6, v, h, r, s, n, .16, lean=le)
    with k.at(20.8, .13, 46.4, ry=-90): shelter(k, SG, 7.6)
    for v in (57., 88., 120., 146.): tall(k, 19.3, v, -1, 0)
def f1_98(k, SG, era):
    a, b = V[1]; _g(k, a, b, '98', -42, 105); g = np.random.default_rng(5); low(k, SG, 'W', 38.2, 156.6, 3, skip=((57.4, 59.), (107., 109.)))
    for v in np.arange(41, 156, 7.6): street_tree(k, -20.4, v, g.uniform(4.2, 6.2), g.uniform(1.5, 2.2), int(v), 170, .08, tint='#b4c088', white=True); street_tree(k, 20.5, v + 2, g.uniform(4., 6.), g.uniform(1.5, 2.2), int(v) + 300, 170, .08, tint='#b4c088', white=True)
    for v in np.arange(44, 156, 7.6): street_tree(k, 24.6, v, g.uniform(3.8, 5.6), g.uniform(1.3, 2.0), int(v) + 700, 140, .07, tint='#a8b880', white=True)
    # the Academy, new, alone in a field: its fence, its first name
    gardenwall(k, [(27., 36.4), (27., 84.4)], .6, 1.9, 'stucco#d8d2c0', 'stucco#e2ddcc', 'mt#7a8a84', step=3.6); gardenwall(k, [(27., 95.), (27., 156.8)], .6, 1.9, 'stucco#d8d2c0', 'stucco#e2ddcc', 'mt#7a8a84', step=3.6); grass(k, [(27.2, 36.5), (44, 36.5), (44, 84), (27.2, 84)], .14, 3); lay(k, box(27.2, 84.5, 44, 96), .13, 'pave#c4bcb0', 4); grass(k, [(44, 36.5), (105, 36.5), (105, 51), (44, 51)], .14, 2); lay(k, box(44, 51, 105, 110).difference(P_([(41.4, 100.2), (41.3, 75.1), (58.2, 74.4), (64.2, 68.6), (64.1, 51.9), (90.8, 52.2), (90.4, 77.5), (98.8, 78.9), (98.9, 94.7), (89.2, 104.2), (67.3, 104.0), (66.9, 99.3)])), .13, 'pave#c4bcb0', 2); lay(k, box(44, 110, 105, 157), .10, 'yardcon#c9bca4', 2); lay(k, box(27.2, 96, 44, 157), .12, 'grass', 3)
    A = [(41.4, 100.2), (41.3, 75.1), (58.2, 74.4), (64.2, 68.6), (64.1, 51.9), (90.8, 52.2), (90.4, 77.5), (98.8, 78.9), (98.9, 94.7), (89.2, 104.2), (67.3, 104.0), (66.9, 99.3)]; tower(k, A, 48.5, 'acad', 0, lm=1.4); A_ = np.array(A); c = A_.mean(0); tower(k, [tuple(p) for p in A_ + (c - A_) * .10], 4.2, 'acad', 49.7, lm=1.2)
    k.box(37.0, 4.6, 84, 41.4, 5.2, 92, 'stucco#d8c8a0', lm=5); [k.box(37.2, 0, v, 37.7, 4.6, v + .5, 'stucco#d8c8a0', lm=4) for v in (84.2, 87.8, 91.3)]
    with E(k, 26.7, 78.): k.box(0, 0, -.35, 3.0, 1.95, 0, 'stucco#9a968c', lm=10); SG.put(k, 'vienkhxh98', .2, .12, .012, lm=0, thick=0)
    for v in (84.8, 94.2): k.box(26.6, 0, v - .4, 27.4, 2.6, v + .4, 'stucco#d8d2c0', lm=9)
    for i in range(14): u, v = g.uniform(29, 42), g.uniform(38, 82); xacu(k, u, v, g.uniform(3.5, 6), g.uniform(1.3, 2.2), 900 + i, 130, .07, white=False, tint='#a4b488')
    for v in np.arange(50, 156, 34.): lamp98(k, -19.5, v, 1); lamp98(k, 19.5, v + 8, -1)
def lamp98(k, x, z, s):
    k.cyl((x, .13, z), (x, 8.2, z), .09, 'concrete#a8a196', n=9); k.tube([(x, 8., z), (x + s * .5, 8.7, z), (x + s * 1.9, 8.9, z)], .04, 'me#8a8c8a', n=5); ell(k, (x + s * 2.1, 8.86, z), (.36, .08, .15), 'me#9a9c98', 10, 5); ell(k, (x + s * 2.1, 8.78, z), (.24, .05, .10), 'streetl', 9, 4); k.lamp('street', 0, (x + s * 2.1, 8.62, z), r=.15)
def low(k, SG, side, a, b, seed, skip=(), lowp=.5, u=None):
    """a row of the late nineties: tube houses of one to three floors, tiled gables, shutters"""
    r = np.random.default_rng(seed); v = a; COL = ['#e4cf96', '#d8dcd2', '#dfc48c', '#d2cdbc', '#e2c4a0', '#cfd8d0', '#dccaa4', '#e6e0cc', '#e0b8a0']; B_ = ['b98a', 'b98b', 'b98c', 'b98d', 'b98e', 'b98f', 'b98g', 'b98h']
    while v < b - 2.4:
        for s0, s1 in skip:
            if s0 - .3 <= v < s1: v = s1
        W = min(r.uniform(3.6, 6.4), b - v); 
        for s0, s1 in skip:
            if v < s0 < v + W + 1.5: W = s0 - v
        if W < 2.2: v += max(W, .4); continue
        fl = 1 + (r.random() > lowp) + (r.random() > .85); gk = r.choice(['door', 'goods', 'door', 'eat', 'door', 'cloth', 'goods', 'bikes']); dc = r.choice(['mt#3f6a54', 'mt#7a4a30', 'mt#4a6a7a', 'mt#5a4a3a']); up = [dict(k='balc', rail='solid', dc=dc) if r.random() < .5 else dict(k='shut', dc=dc), dict(k='win', fr='mt#8a7a5a')]
        (_w if side == 'W' else _e)(k, SG, v, v + W, fl, r.choice(COL), '#e8e0cc', gk, up, u=(u or (-UW if side == 'W' else UE)) + r.uniform(0, 1.2), D=9, h0=3.4, h=3.1, wall=r.choice(['limewhite', 'stucco', 'greywash', 'stucco']), top='pitch' if r.random() < .7 or fl == 1 else 'flat', tank_=False, par=0 if fl == 1 else .5, gq=dict(dc=dc, x0=max(.3, W * .5 - 1.35), x1=min(W - .3, W * .5 + 1.35)) if gk != 'eat' else dict(), sign=r.choice(B_) if gk != 'door' else None, sw=min(W - .5, 3.1), awn=dict(y=2.55, out=1.2, drop=.5, mat=r.choice(['cloth2#7a7a64', 'cloth2#5a6a78', 'awn#a89a7a'])) if gk in ('goods', 'eat') and r.random() < .5 else None); v += W + .04

# ── stretch 2: from Kim Mã Thượng to Phan Kế Bính and Vạn Phúc ──
CONC = [(-43.5, 234.4), (-30.6, 232.1), (-28.7, 242.5), (-36.7, 244.), (-43.9, 259.9), (-64.3, 263.6), (-65.6, 256.1), (-61.9, 255.4), (-62.4, 253.1), (-51.1, 251.)]; UBND = [(35.8, 314.9), (56.8, 314.9), (57.3, 329.6), (97.3, 330.3), (97.1, 344.2), (41.1, 343.9), (33.1, 335.6), (33.1, 319.2), (36., 319.5)]
def villa(k, u, v, W=7., fl=4, s=1):
    """a yellow town villa with brown arched windows and a turret; its front to the west"""
    with E(k, u, v):
        c, t = 'stucco#dcb558', 'stucco#eadfb8'
        for i in range(fl):
            y = i * 3.5; H_ = [(a, .5 if i else .0, a + 1.3, 2.6) for a in (1.0, W - 2.3)]; k.panel((0, y, 0), (1, 0, 0), (0, 1, 0), W, 3.5, c, H_, lm=7)
            for a, b, c_, d in H_: k.quad((a, y + b, -.14), (c_, y + b, -.14), (c_, y + d, -.14), (a, y + d, -.14), 'gl#3a2a20', lm=0); frame(k, a, y + b, c_, y + d, -.1, .08, 'mt#6a3a22'); k.box((a + c_) / 2 - .03, y + b, -.1, (a + c_) / 2 + .03, y + d, -.05, 'mt#6a3a22', lm=0); q = [(a + .65 + .82 * np.cos(z), y + d - .05 + .55 * np.sin(z), .05) for z in np.linspace(0, np.pi, 9)]; k.tube(q, .07, t, n=4)
            k.box(-.05, y + 3.32, 0, W + .05, y + 3.5, .16, t, lm=5); i and (k.box(.6, y - .1, 0, W - .6, y + .02, .9, t, lm=5), balus(k, (.65, .85), (W - .65, .85), y + .02, .8, t, n_=5))
        block(k, 0, -11, W, 0, 0, fl * 3.5, 'stucco#d8c288', None, faces='NEW', lm=3); [slope(k, q, 'clay#d8a090', 5) for q in ([(-.3, fl * 3.5, .4), (W + .3, fl * 3.5, .4), (W - 2, fl * 3.5 + 2.2, -5), (2, fl * 3.5 + 2.2, -5)], [(W + .3, fl * 3.5, -11.3), (-.3, fl * 3.5, -11.3), (2, fl * 3.5 + 2.2, -6), (W - 2, fl * 3.5 + 2.2, -6)])]
        with k.at(W * .5, fl * 3.5, -1.3): k.lathe([(1.25, 0), (1.25, 2.4)], c, 8, sharp=(0, 1)); k.lathe([(1.6, 2.35), (.9, 3.2), (.05, 4.6)], 'clay#c88a78', 8, sharp=(0,)); [k.quad((1.0 * np.cos(a) - .3 * np.sin(a) + .16 * np.cos(a), .6, 1.0 * np.sin(a) + .3 * np.cos(a) + .16 * np.sin(a)), (1.16 * np.cos(a) + .3 * np.sin(a), .6, 1.16 * np.sin(a) - .3 * np.cos(a)), (1.16 * np.cos(a) + .3 * np.sin(a), 1.9, 1.16 * np.sin(a) - .3 * np.cos(a)), (1.16 * np.cos(a) - .3 * np.sin(a), 1.9, 1.16 * np.sin(a) + .3 * np.cos(a)), 'gl#3a2a20', lm=0) for a in (1.57, 2.36, .78)]
def raw_(k, u, v1, W, fl=5, D=10):
    """a house left at its frame: columns, slabs, no walls above the first floor"""
    with Wd(k, u, v1):
        for i in range(fl + 1): k.box(0, i * 3.4 - .18, -D, W, i * 3.4, 0, 'concrete#a8a294', lm=4)
        for x in (0, W / 2 - .15, W - .3): [k.box(x, 0, z, x + .3, fl * 3.4 + (.9 if z == 0 - .3 else 1.4), z + .3, 'concrete#a29c8e', lm=4) for z in (-.3, -D / 2, -D)]
        k.panel((0, 0, -.05), (1, 0, 0), (0, 1, 0), W, 3.2, 'greywash#b8b2a4', [(W * .55, 0, W * .55 + 2.4, 2.5)], lm=6); k.quad((W * .55, 0, -.2), (W * .55 + 2.4, 0, -.2), (W * .55 + 2.4, 2.5, -.2), (W * .55, 2.5, -.2), 'roller#7a7f7c', lm=5)
        for i in range(1, fl): [k.box(x + .25, i * 3.4, -.22, x + W / 2 - .3, i * 3.4 + (1.0 if (i + j) % 3 else 3.0), -.08, 'brick#c8a898', lm=5) for j, x in enumerate((0, W / 2))]
def banyan(k, x, z, h=12., r=7., s=3):
    """an old banyan: a trunk of many stems, roots hanging from its boughs"""
    g = np.random.default_rng(s); tree(k, x, z, .1, h, r, 1500, 'broad', 1.25, seed=s, trunk=.62, bare=.36, tint='#8fa078', lumps=11)
    for i in range(11): a = g.uniform(0, 6.28); q = g.uniform(.35, .7); k.tube([(x + q * np.cos(a), .1, z + q * np.sin(a)), (x + q * .8 * np.cos(a + .3), 1.6, z + q * .8 * np.sin(a + .3)), (x + .4 * np.cos(a + .6), 3.6, z + .4 * np.sin(a + .6))], g.uniform(.10, .2), 'bark', n=6)
    for i in range(26): a, q = g.uniform(0, 6.28), g.uniform(.9, r * .55); y = g.uniform(4.2, 5.6); k.tube([(x + q * np.cos(a), y, z + q * np.sin(a)), (x + q * np.cos(a) + g.uniform(-.1, .1), y - g.uniform(1.2, 3.6), z + q * np.sin(a) + g.uniform(-.1, .1))], .018, 'bark', n=3, caps=False)
def f2(k, SG, era):
    a, b = V[2]; _g(k, a, b, '10', -66, 60); g = np.random.default_rng(12); bl = lambda **q: dict(k='balc', **q)
    # west: a white wall with a villa behind, shops, the long concrete house among trees
    k.box(-27.9, 0, 172.6, -27.6, 1.5, 186.0, 'limewhite#dcd8cc', lm=8, skip=''); k.box(-28., 1.5, 172.5, -27.5, 1.6, 186.1, 'stucco#d8d4c8', lm=5); block(k, -46, 173.5, -35, 184.5, 0, 6.4, 'stucco#dcdcd4', None, lm=5); gable(k, -46, 173.5, -35, 184.5, 6.4, 2.6, 'clay#d89a8a', along='z', over=.7, wall='stucco#dcdcd4', lm=5); [k.quad((-34.98, y, v + 1.5), (-34.98, y, v), (-34.98, y + 1.4, v), (-34.98, y + 1.4, v + 1.5), 'gl#38464c', lm=0) for v in (175., 178.4, 181.8) for y in (1.1, 4.2)]; xacu(k, -31.5, 176, 7.5, 3., 61, 420, .2, white=False, tint='#a4b488')
    for v0, v1, fl, c, gk, sg, up in ((186.4, 192.6, 2, '#c9b9a0', 'glass', 'capheg', dict(k='win', n=2)), (192.7, 199.2, 2, '#d0c6b0', 'goods', 'tranh', bl(rail='bars')), (199.4, 203.6, 4, '#c8beb0', 'goods', None, dict(k='cage', out=.9)), (203.7, 207.9, 3, '#d8c8c0', 'glass', 'spa', bl(rail='balus')), (208., 212.2, 4, '#cfc4ae', 'cloth', None, dict(k='win', n=2))): _w(k, SG, v0, v1, fl, c, '#e4dcca', gk, [up, dict(k='win', n=2)], sign=sg, sy=2.9, sw=min(5., v1 - v0 - .3), top='pitch' if fl < 3 else 'tin', awn=dict(y=2.75, out=1.4, drop=.45, mat='cloth2#3a3a3e') if sg == 'capheg' else None)
    with Wd(k, -UW, 221.6): SG.put(k, 'khachsan', .8, 3.5, .2, w=6.4, lm=12, thick=.08); [k.box(x, 0, 0, x + .1, 4.4, .1, 'me#8a8c8e', lm=0) for x in (.7, 7.1)]
    k.box(-27.2, 0, 214.4, -25.2, 2.6, 216.4, 'stucco#dcc8a0', lm=8); k.box(-27.4, 2.6, 214.2, -25., 2.75, 216.6, 'concrete', lm=4); k.quad((-25.19, 1., 216.1), (-25.19, 1., 214.7), (-25.19, 2.2, 214.7), (-25.19, 2.2, 216.1), 'gl#39464c', lm=0)
    tower(k, CONC, 10.8, 'conc3', 0, lm=3, roof='clay#c88a7a', par=.6, pc='concrete#9a9c98'); gardenwall(k, [(-27.4, 223.), (-27.4, 246.)], .5, 1.5, 'stucco#b8b2a2', 'stucco#c2bcac', 'mt#4a5a54', step=3.8, pil=.3); grass(k, [(-30.4, 224), (-27.6, 224), (-27.6, 246), (-30.4, 246)], .16, 4); 
    for v in (225.6, 228.4, 231.2): 
        with k.at(-33.2, .13, v, ry=4): car(k, ('#e4e4e0', '#23262c', '#8a8e94')[int(v) % 3])
    for i, v in enumerate(np.arange(247., 258.6, 2.3)): k.box(-27.8, 0, v - .16, -27.4, 2.4, v + .16, 'stucco#e8e4da', lm=6)
    k.box(-27.9, 2.4, 246.7, -27.3, 2.75, 258.6, 'stucco#e8e4da', lm=6); k.sheet(lambda q, w: np.array([-27.2 + .5 * w, 2.95 - .35 * w, 246.8 + 11.7 * q]), 24, 1, 'cloth2#b04a6a', lm=5); _w(k, SG, 247., 258.4, 1, '#e2d2a0', '#ece2c4', 'eat', [dict()], sign='cogai', sy=2.7, top='pitch', u=30.2, h0=3.3, D=7)
    k.box(-27.9, 0, 258.8, -27.6, 2.1, 264.6, 'greywash#c8b4a8', lm=8, skip='')
    _w(k, SG, 266.2, 276.2, 3, '#dcd8cc', '#e8e4da', 'goods', [dict(k='win', n=3), bl(rail='bars')], sign='nhahang', sy=2.95, sw=7, top='flat'); _w(k, SG, 276.4, 282.0, 4, '#c8ccd0', '#dcdfe0', 'cloth', [dict(k='blank'), dict(k='win', n=2)], sign='thoitr', sy=3.1, sw=5.3, top='flat')
    with Wd(k, -UW, 287.0): W = 4.8; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 4., 'granite#7a7a78', [(.4, 0, W - .4, 3.2)], lm=8); k.quad((.4, 0, -.12), (W - .4, 0, -.12), (W - .4, 3.2, -.12), (.4, 3.2, -.12), 'gl#24343a', lm=6)
    tower(k, [(-27.6, 282.2), (-27.6, 287.), (-42, 287.), (-42, 282.2)], 27., 'teal', 4., lm=2.2, only=(0, 1, 2, 3)); block(k, -42, 282.2, -27.6, 287., 0, 4., 'granite#7a7a78', None, faces='NSW', lm=2)
    _w(k, SG, 287.3, 292.8, 4, '#5a4238', '#6e5246', 'glass', [bl(rail='bars', dc='mt#3a241c'), dict(k='win', n=2, fr='mt#3a241c')], sign='bakery', sy=3.0, sw=5.2, top='pitch', gq=dict(fr='mt#3a241c'))
    with Wd(k, -UW, 292.8): slope(k, [(-.3, 7.0, 1.5), (5.8, 7.0, 1.5), (5.8, 7.9, 0), (-.3, 7.9, 0)], 'scales#8a6a5a', 8)
    _w(k, SG, 293.0, 300.0, 2, '#e4e8e2', '#eef0ec', 'glass', [dict(k='wide')], sign='nh3', sy=3.0, sw=6.2, top='flat', gq=dict(fr='mt#2f7a4a')); block(k, -46, 293, -39, 300, 0, 10.4, 'stucco#dccfae', None, faces='NEW', lm=3); gable(k, -46, 293, -39, 308, 10.4, 2.6, 'clay#d89a8a', along='z', wall='stucco#dccfae', lm=4)
    _w(k, SG, 300.2, 308.8, 2, '#e0d6bc', '#ebe4d0', 'goods', [dict(k='blank')], sign='anhquan', sy=3.0, sw=4.6, sx=1.4, top='pitch', D=8)
    raw_(k, -UW, 322.6, 9.2)
    with Wd(k, -UW, 322.6): k.box(-1.2, 0, .2, -1.05, 4.6, .3, 'me#8a8c8e', lm=0); SG.put(k, 'quangcao', -2.5, 4.4, .3, lm=12, thick=.1)
    for v0, v1, c, sg, m in ((323.2, 329.4, '#c8b8a0', 'nhahang', 'cloth2#8a2a24'), (329.5, 336., '#b8a890', 'phoga', 'cloth2#6a2420'), (336.1, 342.6, '#c0a88c', 'biahoi', 'awn#a85a48'), (342.7, 349.4, '#c9bda4', 'traida', 'cloth2#3a5a8a'), (349.5, 356.6, '#d8c8a4', 'capheg', 'cloth2#a83a5a')): _w(k, SG, v0, v1, 1, c, '#d8ccb4', 'eat', [dict()], sign=sg, sy=2.7, sw=min(5.6, v1 - v0 - .4), top='tin', h0=3.4, D=8, awn=dict(y=2.75, out=1.8, drop=.5, mat=m), par=0)
    for v, h, r, s, n, t in ((176, 8., 3., 1, 420, .16), (190.4, 7.6, 2.6, 2, 320, .14), (206., 8.4, 3.2, 3, 460, .18), (218.4, 6.8, 2.2, 4, 240, .11), (232., 9., 3.6, 5, 560, .2), (241.4, 8.6, 3.2, 6, 480, .18), (252.6, 11., 4.2, 7, 760, .3), (268.6, 8., 2.8, 8, 360, .15), (280.4, 9.2, 3.4, 9, 540, .2), (297., 7.6, 2.8, 10, 340, .14), (317., 8.8, 3.4, 11, 520, .2), (330.4, 9.6, 3.8, 12, 640, .24), (338.6, 10., 4., 13, 700, .28), (347.4, 9.4, 3.6, 14, 600, .24)): street_tree(k, -20.3, v, h, r, s + 60, n, t)
    for v in (182., 212., 246., 274., 304., 335.): tall(k, -19.3, v, 1, 0)
    for v, n in ((187., 6), (200., 5), (205., 4), (267., 7), (277., 5), (288., 5), (301., 6), (324., 5), (331., 6), (337.5, 6), (351., 5)):
        for i in range(n):
            with k.at(-24.8 + g.uniform(-.3, .3), .13, v + i * .82, ry=g.uniform(-8, 8)): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#e4e2da', '#5a1a24']), g.choice(['wave', 'scooter']))
    # east: the forecourt, the banyan, the schools of English, a fenced lot with yellow villas behind, the old flats, the district's office
    lay(k, box(27., 157, 37., 172), .14, 'pave#c4bcb0', 4); k.box(36.6, 0, 158, 37.4, 6.2, 166.5, 'granite#b07a68', lm=5); [k.box(35.2, 0, v, 35.7, 5., v + .5, 'granite#c89888', lm=5) for v in (158.4, 162.2, 166.)]; k.box(34.8, 5., 158, 37.2, 5.6, 166.8, 'granite#c89888', lm=5)
    for u, v, a_, c in ((30.4, 159.4, 92, '#e4e4e0'), (30.6, 162.2, 88, '#23262c'), (30.3, 165., 91, '#8a8e94'), (30.5, 168., 90, '#6a1a20')):
        with k.at(u, .14, v, ry=a_ - 90): car(k, c)
    banyan(k, 25.8, 176.8); k.box(27.2, 0, 173.2, 27.5, 1.9, 186., 'limewhite#dcd8cc', lm=8, skip='')
    with E(k, 27., 178.6): SG.put(k, 'xemay', .3, 1.6, .1, w=6.4, h=1.4, lm=12, thick=.08)
    P = [(27.4, 186.6), (41.4, 186.6), (41.4, 197.0), (27.4, 197.0)]; tower(k, P, 17., 'junior', 3.6, lm=2.4, pc='pl#d8ecf4'); block(k, 27.4, 186.6, 41.4, 197., 0, 3.6, 'stucco#4f93bc', None, faces='NSE', lm=4)
    with E(k, 27.4, 186.6): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 10.4, 3.6, 'stucco#3f86b8', [(1., 0, 4.4, 2.8), (5.4, 0, 9.4, 2.8)], lm=9); [k.quad((x0, 0, -.12), (x1, 0, -.12), (x1, 2.8, -.12), (x0, 2.8, -.12), 'gl#24343a', lm=6) for x0, x1 in ((1., 4.4), (5.4, 9.4))]; SG.put(k, 'junior', 2.4, 3.7, .2, lm=12, thick=.12); [star(k, x, y, .02, r_, c) for x, y, r_, c in ((1.2, 6.8, .55, 'e8862a'), (2.6, 8.6, .4, 'd23a3a'), (1.6, 10.6, .5, '3a4a9a'), (3.8, 11.8, .36, 'e8862a'), (8.8, 7.6, .5, 'd23a8a'), (7.6, 9.8, .38, 'e8c23a'))]
    gardenwall(k, [(25.6, 186.8), (25.6, 196.6)], .8, 1.5, 'stucco#2f5a9a', 'stucco#4a78b8', 'mt#d8e4f0', step=3.2, pil=.3)
    P = [(27.4, 200.8), (41.4, 200.8), (41.4, 208.4), (27.4, 208.4)]; tower(k, P, 24.5, 'redwhite', 3.6, lm=2.4, pc='stucco#c23a34'); block(k, 27.4, 200.8, 41.4, 208.4, 0, 3.6, 'stucco#8a2a26', None, faces='NSE', lm=4)
    with E(k, 27.4, 200.8): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 7.6, 3.6, 'stucco#8a2a26', [(.8, 0, 6.8, 2.8)], lm=9); k.quad((.8, 0, -.12), (6.8, 0, -.12), (6.8, 2.8, -.12), (.8, 2.8, -.12), 'gl#24343a', lm=6); SG.put(k, 'truonghoc', 1.1, 2.85, .1, w=5.4, lm=12, thick=.08)
    _e(k, SG, 208.8, 214.6, 7, '#d4ceba', '#e2ddcc', 'roll', [dict(k='win', n=2, w=1.2)], top='flat', D=13)
    with k.at(33.6, 0, 214.75): SG.put(k, 'bbdung', -6.2, 12.6, .06, w=11.5, h=9.4, lm=8, thick=.05)
    # the lot
    for i in range(12): v0 = 218.6 + i * 1.42; k.box(26.9, 0, v0, 27., 2.3 + .12 * (i % 3), v0 + 1.38, ('hoard#5a8a72', 'hoard#8a949a', 'hoard#5a8a72', 'hoard#7a868e')[i % 4], lm=6)
    lay(k, box(27.2, 218.4, 39.4, 236.), .10, 'yardcon#b0a48e', 3); villa(k, 40.2, 221.4, 7.2, 4, 1); villa(k, 40.2, 229.2, 7.2, 4, 2)
    _e(k, SG, 236.6, 243.8, 5, '#c9c4c8', '#dcd8da', 'glass', [bl(rail='bars'), dict(k='win', n=2)], sign='spa', sy=3.0, top='flat'); _e(k, SG, 244.0, 250.6, 5, '#e6e4da', '#f0eee6', 'goods', [dict(k='loggia', rail='balus'), dict(k='loggia', rail='balus')], sign='nganhang2', sy=2.9, sw=5.8, top='pitch'); _e(k, SG, 250.8, 256.2, 4, '#d8ccb0', '#e6dcc6', 'goods', [bl(rail='bars'), dict(k='cage')], top='tin'); _e(k, SG, 256.4, 262.4, 4, '#c8b890', '#dccfae', 'eat', [dict(k='win', n=2), bl(rail='bars')], sign='phoga', sy=2.9, sw=5.4, top='tin')
    tower(k, [(31., 268.6), (43., 268.6), (43., 304.8), (31., 304.8)], 15.3, 'ktt', 0, lm=3, roof='concrete#a8a294', par=.8, pc='stucco#c0a468')
    for i, (v0, v1, sg, m) in enumerate(((268.8, 274.6, 'nhahang', 'cloth2#3a68a8'), (274.8, 280.6, 'b98b', 'cloth2#b8433a'), (280.8, 286.8, 'biahoi', 'cloth2#d8a83a'), (287., 293., 'taphoa', 'cloth2#3a78b0'), (293.2, 299., 'b98h', 'cloth2#5a8a6a'), (299.2, 304.6, 'photoA', 'awn#8a9ab0'))): _e(k, SG, v0, v1, 1, '#d2c4a0', '#dcd2b8', ('eat', 'goods', 'eat', 'goods', 'goods', 'cloth')[i], [dict()], sign=sg, sy=2.7, sw=min(5., v1 - v0 - .4), h0=3.3, D=4, top='tin', par=0, awn=dict(y=2.7, out=1.6, drop=.5, mat=m), tank_=False)
    _e(k, SG, 306.4, 312.6, 1, '#d8d4c4', '#e2ded0', 'goods', [dict()], sign='traida', sy=2.6, h0=3.2, D=5, top='tin', par=0, awn=dict(y=2.65, out=1.5, drop=.45, mat='cloth2#3a78c0'), tank_=False)
    with E(k, 27., 314.4): W = 6.4; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 3.4, 'stucco#dcc9a0', [(.8, 0, 2.2, 2.4), (3.2, .9, 4.4, 2.3), (4.9, .9, 5.7, 2.3)], lm=9); [k.quad((a, b_, -.1), (c, b_, -.1), (c, d, -.1), (a, d, -.1), 'gl#39464c', lm=0) for a, b_, c, d in ((.8, 0, 2.2, 2.4), (3.2, .9, 4.4, 2.3), (4.9, .9, 5.7, 2.3))]; block(k, 0, -4, W, 0, 0, 3.4, 'stucco#d4c096', None, faces='NEW', lm=4); k.box(-.4, 3.4, -4.3, W + .4, 3.6, .5, 'stucco#e8dcbc', lm=5)
    tower(k, UBND, 25.5, 'fins', 0, lm=1.8, pc='stucco#e2e4e2', other='fins'); office(k, SG)
    gardenwall(k, [(26.8, 321.6), (26.8, 327.4)], .5, 1.6, 'stucco#c8ccca', 'stucco#d8dcda', 'mt#3a4640', step=3.); gardenwall(k, [(26.8, 334.6), (26.8, 344.), (31., 352.)], .5, 1.6, 'stucco#c8ccca', 'stucco#d8dcda', 'mt#3a4640', step=3.)
    for v, h, r, s, n, t, le in ((186.4, 6.6, 2.1, 1, 230, .10, (0, 0)), (204.4, 7.4, 2.6, 2, 340, .13, (0, 0)), (241.4, 8.4, 3.0, 3, 420, .17, (0, 0)), (248., 10.2, 3.8, 4, 640, .26, (0, .3)), (254.4, 10.4, 3.8, 5, 640, .26, (.3, 0)), (260.6, 10., 3.6, 6, 600, .24, (0, 0)), (271., 11., 4.2, 7, 760, .30, (0, 0)), (277.6, 11.2, 4.2, 8, 760, .30, (-.3, 0)), (284.6, 11.4, 4.4, 9, 800, .32, (0, 0)), (292., 11., 4.2, 10, 760, .30, (0, .4)), (299., 10.6, 4., 11, 700, .28, (0, 0)), (306., 9., 3.4, 12, 520, .2, (0, 0)), (318.6, 8.6, 3.2, 13, 460, .18, (0, 0)), (336.4, 9., 3.6, 14, 560, .22, (.4, .3))): street_tree(k, 20.6, v, h, r, s + 80, n, t, lean=le, tint='#c2cc8a' if v == 204.4 else '#aab88c')
    for v in (193., 224., 256., 288., 312., 342.): tall(k, 19.3, v, -1, 0)
    for v, n in ((201.6, 5), (237., 5), (245., 4), (269.6, 6), (281.6, 6), (293.6, 5), (307., 4)):
        for i in range(n):
            with k.at(24.6 + g.uniform(-.3, .3), .13, v + i * .82, ry=180 + g.uniform(-8, 8)): moto(k, g.choice(['#8a1c1c', '#23252a', '#1c2c5a', '#e4e2da', '#5a1a24']), g.choice(['wave', 'scooter']))
def star(k, x, y, z, r, c): P = [(x + (r if i % 2 == 0 else r * .42) * np.sin(i * np.pi / 5), y + (r if i % 2 == 0 else r * .42) * np.cos(i * np.pi / 5), z) for i in range(10)]; [skin(k, [(x, y, z), P[i], P[(i + 1) % 10]], None, (x, y, z + 9), 'pl#' + c, 0) for i in range(10)]
def office(k, SG):
    """the district's office: steps, white posts carrying a slab, a red board, flags"""
    with E(k, 33.1, 322.): 
        for i in range(5): k.box(1. - 0 * i, i * .17, 0, 10., (i + 1) * .17, 4.4 - i * .5, 'granite#b0685c', lm=5)
        for x in (.6, 3.8, 7., 10.2): k.box(x - .22, 0, 4.4, x + .22, 5.0, 4.84, 'stucco#eceeec', lm=6)
        k.box(.1, 5.0, -.2, 10.7, 5.9, 5.1, 'stucco#eceeec', lm=6); SG.put(k, 'ubnd', 1.4, 5.0, 5.14, w=8., lm=12, thick=.03); k.quad((1.2, .85, .02), (9.8, .85, .02), (9.8, 4.6, .02), (1.2, 4.6, .02), 'gl#24343a', lm=4)
        for x in (4.2, 6.6): k.cyl((x, 0, 6.4), (x, 10.5, 6.4), .05, 'me#b8bcc0', n=8); k.net(np.array([[(x + 1.8 * u, 10.3 - 1.1 * w - .15 * u, 6.4 + .16 * np.sin(u * 5)) for u in np.linspace(0, 1, 7)] for w in (1, .5, 0)]), 'flag', lm=8, uv=np.array([[(u, w) for u in np.linspace(0, 1, 7)] for w in (0, .5, 1)]))
    with E(k, 26.7, 328.): SG.put(k, 'ubnd2', .0, .5, .1, lm=12, thick=.2, side='granite#8a4a40')
    for u, v in ((29.5, 319.6), (29.6, 337.), (31.4, 340.)): palm(k, u, v, .13, 3.2, n=12, L=1.9, seed=int(v), r=.09)
def f2_98(k, SG, era):
    a, b = V[2]; _g(k, a, b, '98', -66, 60); g = np.random.default_rng(6)
    low(k, SG, 'W', 173., 232., 21, skip=((186.2, 188.2),)); low(k, SG, 'W', 245., 356., 22, skip=((263.4, 265.6), (312., 315.4))); tower(k, CONC, 10.8, 'conc3', 0, lm=3, roof='clay#d8a090', par=.6, pc='concrete#9a9c98'); gardenwall(k, [(-27.4, 232.4), (-27.4, 244.6)], 1.2, 1.3, 'stucco#c8c2b0', 'stucco#d2ccba', step=4)
    low(k, SG, 'E', 176., 262., 23, skip=((198., 201.4), (221.6, 225.))); low(k, SG, 'E', 306.4, 313., 24)
    tower(k, [(31., 268.6), (43., 268.6), (43., 304.8), (31., 304.8)], 15.3, 'ktt', 0, lm=3, roof='concrete#a8a294', par=.8, pc='stucco#c0a468'); low(k, SG, 'E', 268.8, 304.6, 25, lowp=2.)
    tower(k, UBND, 22., 'whiteb', 0, lm=1.8, pc='stucco#d8c8b8', roof='clay#d8a090'); gardenwall(k, [(26.8, 314.), (26.8, 344.), (31., 352.)], .9, 1.8, 'stucco#d2c8b0', 'stucco#dcd4c0', 'mt#4a5a50', step=3.4); lay(k, box(27.2, 157, 37., 175.6), .13, 'grass', 3)
    for v in np.arange(176, 356, 7.4): street_tree(k, -20.4, v, g.uniform(4.4, 6.6), g.uniform(1.6, 2.4), int(v), 190, .09, tint='#b4c088'); street_tree(k, 20.5, v + 3, g.uniform(4.4, 6.6), g.uniform(1.6, 2.4), int(v) + 300, 190, .09, tint='#b4c088')
    for v in np.arange(184, 350, 34.): lamp98(k, -19.5, v, 1); lamp98(k, 19.5, v + 8, -1)
    for v, u, a_ in ((190., -23.4, 80), (214., 23.6, 100), (252., -23.2, 95), (290., 23.2, 85), (330., -23.6, 90)):
        with k.at(u, .13, v, ry=a_): xe_cyc(k, 'me#3a4a5a')
# ── stretch 3: the embassy, the schools, the great garden ──
def m3(k, SG, era):
    if era == '14':                                                          # the middle gone: six lanes, a low wall between them, then the ramp of the flyover
        a, b = V[3]; lay(k, box(-18.45, a, 18.45, b), 0, 'asphalt#c4c1bb', 5)
        for u in (-14.6, -10.9, -7.2, -3.6, 14.6, 10.9, 7.2, 3.6): dashes(k, (u, 382 if abs(u) < 8 else a + .5), (u, 470 if abs(u) < 8 else b - .5), .12, 2., 6.)
        [k.box(s * 18.0 - .05, .001, a, s * 18.0 + .05, .006, b, 'pl#cfcdc4', lm=0) for s in (-1, 1)]; zebra(k, (-18., 372.5), (18., 372.5), 3.2)
        n = 0
        for v in np.arange(379., 468., 1.): k.box(-.16, 0, v, .16, .32, v + .985, 'mt#c23a32' if n % 2 else 'mt#e6e2d8', lm=0); n += 1
        flyover(k, 462., 545.); return
    a, b = V[3][0], 655.; lay(k, unary_union([box(-18.45, a, -7.3, b), box(7.3, a, 18.45, b)]), 0, 'asphalt#c4c1bb' if era != '98' else 'asphalt#b3ada3', 5)
    if era != '98':
        for u in (-14.6, -10.9, 14.6, 10.9): dashes(k, (u, a + .5), (u, b - .5), .12, 2., 6.)
    for v0, v1 in ((a, 395.), (559.5, 572.), (645., b)): lay(k, box(-7.6, v0, 7.6, v1), 0, 'asphalt#c4c1bb' if era != '98' else 'asphalt#b3ada3', 5)
    median(k, SG, 394.5, 560., era); median(k, SG, 571.5, 645.5, era); g = np.random.default_rng(3)
    if era == '98':
        for v in (400, 408, 416, 510, 518, 526, 600, 608, 616): clump(k, 0, v, 2.4, 1.7, .17, int(v), '#7a9450')
        for v0, v1 in ((424, 440), (456, 474), (486, 502), (534, 552), (576, 592), (624, 640)): bed_(k, -2.8, v0, 2.8, v1, .3)
        return
    for v in np.arange(437., 558., 12.): [royal(k, s * 4.7, v, 4.6 + g.uniform(-.5, .5), int(v * 2 + s), .18) for s in (-1, 1)]
    for v in (578., 590., 602., 614., 626., 638.): [royal(k, s * 4.7, v, 4.6 + g.uniform(-.5, .5), int(v * 2 + s), .18) for s in (-1, 1)]
    for v0, v1 in ((400, 422), (442, 470), (477, 503), (530, 553), (576, 596), (622, 641)):
        w = 2.5; bed_(k, -w, v0, w, v1); [hedge(k, *q, .32, .34, .18) for q in (((-w - .4, v0 - .5), (w + .4, v0 - .5)), ((w + .4, v0 - .5), (w + .4, v1 + .5)), ((w + .4, v1 + .5), (-w - .4, v1 + .5)), ((-w - .4, v1 + .5), (-w - .4, v0 - .5)))]
    for v in (427, 434, 510, 518, 526, 602, 609, 616): clump(k, 0, v, 2.3, 1.4, .18, int(v), '#93b06a')
    for v in (398.5, 438.5 if 0 else 424.5, 473.5, 506.5, 556, 599, 643): globes(k, 0, v, .18)
def deck(v): return float(np.interp(v, [462, 480, 520, 560, 600, 640, 680, 720, 760, 800, 840, 880, 920, 956, 972], [0, .35, 1.75, 3.35, 4.9, 6.0, 6.6, 6.7, 6.7, 6.5, 5.7, 4.2, 2.2, .45, 0]))
def flyover(k, v0, v1):
    """the bridge over the crossings of Đào Tấn and Kim Mã, opened in October 2013 (his pictures of 30/11/2013, the street's of 10/2014): a ramp between smooth walls, then a deck on a pale steel
    girder, deeper over its piers; red and white kerbs, a rail of three pipes on leaning posts, a yellow double line, tall white lamps on both edges"""
    w0, w1 = -7.9, 8.6; axis = lambda v: float(np.interp(v, [462, 760, 800, 860, 972], [0, -.8, -.9, -1.2, 4.6])); V_ = np.arange(v0, v1 + .1, (v1 - v0) / max(2, round((v1 - v0) / 6))); m, st, dark = 'mt#bfc9c7', 'pl#a9b5b4', 'mt#8f9593'
    pier = lambda v: min(abs(v - p) for p in range(540, 900, 30)); deep = lambda v: 1.35 + .95 * np.exp(-(pier(v) / 7.) ** 2)
    for a, b in zip(V_[:-1], V_[1:]):
        ya, yb = deck(a), deck(b); xa, xb = axis(a), axis(b); q = lambda u, y, v, x: (x + u, y, v); mid = (a + b) / 2
        skin(k, [q(w0, ya, a, xa), q(w1, ya, a, xa), q(w1, yb, b, xb), q(w0, yb, b, xb)], None, (0, 99, mid), 'asphalt#bdbab4', 4)
        solid = yb < 3.4 if mid < 700 else ya < 3.4
        for s, u in ((-1, w0), (1, w1)):
            lo = (0, 0) if solid else (ya - .55, yb - .55); top_ = .30
            skin(k, [q(u, lo[0], a, xa), q(u, lo[1], b, xb), q(u, yb + top_, b, xb), q(u, ya + top_, a, xa)], None, (s * 99, 3, mid), m, 5); skin(k, [q(u - s * .34, ya, a, xa), q(u - s * .34, yb, b, xb), q(u - s * .34, yb + top_, b, xb), q(u - s * .34, ya + top_, a, xa)], None, (-s * 99, ya + 1, mid), m, 0); skin(k, [q(u, ya + top_, a, xa), q(u - s * .34, ya + top_, a, xa), q(u - s * .34, yb + top_, b, xb), q(u, yb + top_, b, xb)], None, (u, 99, a), m, 0)
            for h, o in ((.55, .10), (.82, .04), (1.10, -.03)): k.cyl(q(u - s * o, ya + h, a, xa), q(u - s * o, yb + h, b, xb), .048 if h > 1 else .036, 'me#c3cacb', n=6)
            for t in np.arange(0, 1, 1 / 3.): v = a + (b - a) * t; y = ya + (yb - ya) * t; x = xa + (xb - xa) * t; k.tube([(x + u - s * .17, y + top_, v), (x + u - s * .12, y + .75, v), (x + u + s * .03, y + 1.13, v)], .045, 'me#aab2b3', n=4)
            if solid: k.box(xa + u + (0 if s > 0 else -.012), 0, a - .02, xa + u + (.012 if s > 0 else 0), max(ya + top_, .3), a + .02, dark, lm=0)
        if not solid:                                                            # the girder: a slab's underside on either hand, two slanting webs, a floor that dips over the piers
            da, db = deep(a), deep(b); i0, i1, j0, j1 = w0 + 2.7, w1 - 2.7, w0 + 4.0, w1 - 4.0
            for u, u2, s in ((w0, i0, -1), (w1, i1, 1)): skin(k, [q(u, ya - .55, a, xa), q(u, yb - .55, b, xb), q(u2, yb - .72, b, xb), q(u2, ya - .72, a, xa)], None, (0, -99, mid), dark, 4)
            for u, u2, s in ((i0, j0, -1), (i1, j1, 1)): skin(k, [q(u, ya - .72, a, xa), q(u, yb - .72, b, xb), q(u2, yb - .72 - db, b, xb), q(u2, ya - .72 - da, a, xa)], None, (s * 60, -40, mid), st, 5)
            skin(k, [q(j0, ya - .72 - da, a, xa), q(j0, yb - .72 - db, b, xb), q(j1, yb - .72 - db, b, xb), q(j1, ya - .72 - da, a, xa)], None, (0, -99, mid), st, 5)
            for u, u2, s in ((w0 + .15, i0 + .1, -1), (w1 - .15, i1 - .1, 1)): skin(k, [q(u, ya - .56, a, xa), q(u2, ya - .72, a, xa), q(i0 + .55 if s < 0 else i1 - .55, ya - 1.35, a, xa)], None, (0, 3, a - 50), dark, 0); skin(k, [q(u, ya - .56, a + .02, xa), q(u2, ya - .72, a + .02, xa), q(i0 + .55 if s < 0 else i1 - .55, ya - 1.35, a + .02, xa)], None, (0, 3, a + 50), dark, 0)
    for v in range(int(np.ceil(v0 / 10) * 10), int(v1), 10):
        y = deck(v); x = axis(v)
        if v % 30 == 0 and y - .72 - deep(v) > 1.2:
            h = y - .72 - deep(v); k.box(x - 1.7, 0, v - .75, x + 1.7, h, v + .75, 'mt#a9aca8', lm=5, r=.0); [skin(k, [(x - 1.7, h - 1.3, v + s * .75), (x + 1.7, h - 1.3, v + s * .75), (x + 3.4, h, v + s * .75), (x - 3.4, h, v + s * .75)], None, (x, h, v + s * 50), 'mt#a9aca8', 5) for s in (-1, 1)]; [skin(k, [(x + s * 1.7, h - 1.3, v - .75), (x + s * 1.7, h - 1.3, v + .75), (x + s * 3.4, h, v + .75), (x + s * 3.4, h, v - .75)], None, (x + s * 40, h - 30, v), 'mt#9da09c', 4) for s in (-1, 1)]
        if v % 40 in (0, 20):                                                    # the lamps: one edge, then the other
            s = -1 if v % 40 == 0 else 1; e = x + (w0 - .16 if s < 0 else w1 + .16); w = 'pl#e4e8e8'; k.box(e - .16, y - .35, v - .16, e + .16, y + .28, v + .16, 'mt#bfc9c7', lm=0); k.cyl((e, y + .2, v), (e, y + 9.3, v), .085, w, n=10); k.tube([(e, y + 7.6, v), (e - s * .5, y + 8.6, v), (e - s * 1.5, y + 9.35, v), (e - s * 2.7, y + 9.65, v)], .045, w, n=6); k.tube([(e, y + 7.6, v), (e + s * .35, y + 8.4, v), (e + s * .95, y + 8.95, v)], .035, w, n=5); k.tube([(e, y + 9.2, v), (e - s * 1.4, y + 9.33, v)], .02, w, n=4)
            k.box(e - s * 2.95 - .42, y + 9.60, v - .15, e - s * 2.95 + .42, y + 9.74, v + .15, 'mt#4a4e50', lm=0); k.box(e - s * 2.95 - .32, y + 9.585, v - .11, e - s * 2.95 + .32, y + 9.60, v + .11, 'streetl', lm=0); k.lamp('street', 0, (e - s * 2.95, y + 9.42, v), r=.19)
    n = 0
    for v in np.arange(v0, v1 - .5, 1.):
        c = 'mt#c23a32' if n % 2 else 'mt#e6e2d8'; y = deck(v); y2 = deck(v + .985)
        if y < 5.2 and v < 700 or v > 900: [k.box(axis(v) + u - .14, 0, v, axis(v) + u + .14, .26, v + .985, c, lm=0) for u in (w0 - 1.0, w1 + 1.0)]
        [skin(k, [(axis(v) + u, y + .001, v), (axis(v) + u, y2 + .001, v + .985), (axis(v) + u, y2 + .26, v + .985), (axis(v) + u, y + .26, v)], None, (axis(v), y + 2, v), c, 0) for u in (w0 + .56, w1 - .56)]; [skin(k, [(axis(v) + u, y + .26, v), (axis(v) + u, y2 + .26, v + .985), (axis(v) + u2, y2 + .26, v + .985), (axis(v) + u2, y + .26, v)], None, (axis(v), 99, v), c, 0) for u, u2 in ((w0 + .56, w0 + .34), (w1 - .56, w1 - .34))]
        n += 1
    for a, b in zip(V_[:-1], V_[1:]): [skin(k, [(axis(a) + .35 + o - .05, deck(a) + .012, a), (axis(a) + .35 + o + .05, deck(a) + .012, a), (axis(b) + .35 + o + .05, deck(b) + .012, b), (axis(b) + .35 + o - .05, deck(b) + .012, b)], None, (0, 99, a), 'pl#d8b64a', 0) for o in (-.11, .11)]
    for v in np.arange(v0 + 1, v1 - 3, 7.): [skin(k, [(axis(v) + u - .06, deck(v) + .012, v), (axis(v) + u + .06, deck(v) + .012, v), (axis(v) + u + .06, deck(v + 2.) + .012, v + 2.), (axis(v) + u - .06, deck(v + 2.) + .012, v + 2.)], None, (0, 99, v), 'pl#d8d6cc', 0) for u in (-3.6, 4.3)]
def fly(k, SG, era):
    lay(k, box(-9.4, 545., 10.2, 972.), 0, 'asphalt#bdbab4', 3); flyover(k, 545., 972.)
def f3(k, SG, era):
    a, b = V[3]; road = LGF.to(city(0)); old = era == '98'; g = np.random.default_rng(13)
    W_ = rg('3W', '3E').difference(road); full = unary_union([road, box(-18.45, a - 1, 18.45, 640)]); walk(k, W_, full, sq_walk(era)['mat'], kerb='concrete#aaa59b', lm=6); lay(k, road.intersection(rg('3W', '3E')), 0, 'asphalt#b9b6b0', 5)
    # east: the embassy's wall of pale slabs, its lodge and gates, white houses behind; then the garden's long wall
    c = [(60., 372.8), (45., 373.2), (36., 376.), (30., 381.5), (26.8, 389.)]; c2 = [(26.8, 389.), (26.8, 440.)]; c3 = [(26.8, 468.), (26.8, 486.)]
    def slotwall(P, h=3.1):
        s = 0
        for p, q in zip(P[:-1], P[1:]):
            p, q = np.array(p), np.array(q); L = np.linalg.norm(q - p); m = (p + q) / 2; o = np.array([-(q - p)[1], (q - p)[0]]) / L; o = o if o[0] < 0 or (abs(o[0]) < .2 and o[1] < 0) else -o; sg = 1 if (np.array([o[1], -o[0]]) @ (q - p)) > 0 else -1
            A, B = (p, q) if sg > 0 else (q, p); skin(k, [(A[0], .1, A[1]), (B[0], .1, B[1]), (B[0], h, B[1]), (A[0], h, A[1])], [(s, .03), (s + L, .03), (s + L, 3.17), (s, 3.17)], (m[0] + o[0] * 99, 1, m[1] + o[1] * 99), 'slot', 6); A2, B2 = A - o * .3, B - o * .3; skin(k, [(A2[0], .1, A2[1]), (B2[0], .1, B2[1]), (B2[0], h, B2[1]), (A2[0], h, A2[1])], None, (m[0] - o[0] * 99, 1, m[1] - o[1] * 99), 'stucco#c0bcb2', 2); skin(k, [(A[0], h, A[1]), (B[0], h, B[1]), (B2[0], h, B2[1]), (A2[0], h, A2[1])], None, (m[0], 99, m[1]), 'stucco#cfcbc2', 3); s += L
    for P in (c, c2, c3): slotwall(P)
    block(k, 26.6, 447.5, 32.5, 457.5, 0, 3.5, 'stucco#c4c0b8', 'concrete#b8b4aa', lm=6); k.box(26., 3.5, 446.8, 33., 3.85, 458.2, 'stucco#d2cec6', lm=5); k.quad((26.59, 1., 456.), (26.59, 1., 449.), (26.59, 2.5, 449.), (26.59, 2.5, 456.), 'gl#2c383c', lm=0)
    for v0, v1 in ((440.4, 447.), (458., 467.6)): [k.box(27.0, .15, v, 27.06, 2.7, v + .05, 'mt#e2e2de', lm=0) for v in np.arange(v0, v1, .16)]; [k.box(26.96, y, v0, 27.1, y + .08, v1, 'mt#e2e2de', lm=0) for y in (.3, 1.4, 2.6)]
    EM = [(55.1, 400.1), (86.1, 400.2), (86., 416.3), (92., 416.2), (91.8, 454.7), (88.9, 454.7), (98.3, 459.7), (98.3, 472.1), (49.2, 471.8), (49.6, 465.), (54.5, 457.), (82., 457.2), (78.2, 414.4), (55.1, 414.3)]; tower(k, EM, 9.5, 'whiteb', 0, lm=2, pc='stucco#d8d6cc', par=.8); grass(k, [(27.4, 378), (60, 376), (60, 486), (27.4, 486)], .15, 2)
    for i, (u, v) in enumerate(((31., 393.), (32.4, 402.), (30.8, 411.), (33., 420.), (31.4, 430.), (36., 437.), (40., 397.), (42., 412.), (30.6, 474.), (33.5, 481.))): xacu(k, u, v, 5.5 + (i % 4) * .8, 2.2 + (i % 3) * .5, 200 + i, 260 if not old else 120, .12, white=False, tint='#9cae80', kind='fine' if i % 3 == 0 else 'broad')
    gw = 'stucco#dedcd2' if not old else 'stucco#d2ccba'; k.box(26.7, 0, 486.4, 27., 2.5, 614., gw, lm=6, skip=''); k.box(26.6, 2.5, 486.3, 27.1, 2.62, 614.1, 'stucco#cfcbbe', lm=4); [k.box(26.62, 0, v - .2, 27.08, 2.7, v + .2, gw, lm=4) for v in np.arange(490, 614, 4.2)]; lay(k, box(27., 486.4, 60, 614.), .12, 'grass', 2)
    for i in range(30): u, v = 30.5 + (i % 3) * 8.6 + g.uniform(-1.6, 1.6), 490 + i * 4.1 + g.uniform(-1, 1); xacu(k, u, v, g.uniform(7.5, 11.5) * (.7 if old else 1), g.uniform(3., 4.6) * (.75 if old else 1), 400 + i, 480 if not old else 240, .22, white=False, tint=g.choice(['#8fa074', '#9cae80', '#a8b88a']))
    # west: a garden, the international school (from 1997), the Experimental School behind its railings
    k.box(-27.8, 0, 372.4, -27.5, 1.2, 386., 'stucco#b8b2a2', lm=6, skip=''); [clump(k, -29.4, v, 1.4, 2.0, .13, int(v), '#8aa060') for v in (374., 377.6, 381.2, 384.6)]
    his = [(-32.6, 400.7), (-32.7, 415.4), (-33.6, 415.3), (-33.7, 422.5), (-32.6, 422.5), (-32.8, 437.1), (-47., 437.), (-46.8, 394.8), (-38.1, 394.9), (-38.1, 400.7)]; tower(k, his, 20.5, 'whiteb', 0, lm=2, pc='stucco#dcc98e')
    def panels(v0, v1, y='stucco#dcc768'):
        with Wd(k, -UW, v1): L = v1 - v0; k.box(0, 0, -.22, L, .55, 0, 'stucco#6ea8c0' if not old else 'stucco#d8ceb0', lm=8, skip=''); k.box(0, .55, -.2, L, 1.75, -.02, y if not old else 'stucco#d8ceb0', lm=8, skip=''); n = max(1, int(L / 3.1)); [k.box(i * L / n - .18, 0, -.28, i * L / n + .18, 2.0, .06, y if not old else 'stucco#cfc6a8', lm=6) for i in range(n + 1)]; not old and [k.quad((i * L / n + .35, .72, .0), ((i + 1) * L / n - .35, .72, .0), ((i + 1) * L / n - .35, 1.6, .0), (i * L / n + .35, 1.6, .0), 'pl#e8e6da', lm=0) for i in range(n)]
    panels(386.4, 413.); panels(424.2, 446.6)
    with Wd(k, -UW, 423.8):
        W = 10.4; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 3.9, 'stucco#dcc768' if not old else 'stucco#d8ceb0', [(3.2, 0, 7.2, 2.9)], lm=9); block(k, 0, -4, W, 0, 0, 3.9, 'stucco#d8c264', None, faces='NEW', lm=4); gable(k, 0, -4, W, 0, 3.9, 2.0, 'tin#5a9ab0' if not old else 'clay', along='z', over=.5, wall='stucco#dcc768' if not old else 'stucco#d8ceb0', lm=5); [k.box(3.25 + i * .25, .1, -.1, 3.29 + i * .25, 2.85, -.06, 'mt#2f6a9a', lm=0) for i in range(16)]; SG.put(k, 'his', 1.4, 3.1, .06, w=7.6, h=.62, lm=12, thick=.03)
    not old and slope(k, [(-28.4, 4.6, 439.), (-28.4, 4.6, 402.), (-32.6, 6.4, 402.), (-32.6, 6.4, 439.)], 'pl#a8c8d0', 3)
    for v in (450.4, 464.8): k.box(-28., 0, v - .45, -27.1, 4.0, v + .45, 'stucco#4a88b8' if not old else 'stucco#d8ceb0', lm=8)
    with Wd(k, 27.2, 455.): SG.put(k, 'thucnghiem', .2, 1.2, .1, w=3.6, h=2.0, lm=12, thick=.12)
    k.box(-28., 0, 446.8, -27.5, 2., 449.8, 'stucco#c8c0ac', lm=6)
    L0, L1 = 465.4, 530.; m = 'stucco#c9b0a4' if not old else 'stucco#cfc8b4'; k.box(-27.85, 0, L0, -27.5, .5, L1, m, lm=7, skip=''); [k.box(-27.9, .5, v - .16, -27.45, 2.2, v + .16, 'stucco#b8b4aa', lm=5) for v in np.arange(L0, L1 + 1, 3.23)]; bars(k, (-27.68, L0), (-27.68, L1), .55, 2.0, .17, 'mt#c8ccc8' if not old else 'mt#5a7a6a', .011); k.box(-27.85, 2.0, L0, -27.5, 2.12, L1, 'stucco#b8b4aa', lm=4)
    lay(k, box(-60, 446, -28, 536.), .13, 'yardcon#c4b8a4', 2); tower(k, [(-64.2, 517.2), (-64.2, 495.7), (-38.4, 495.8), (-38.4, 501.6), (-35., 508.7), (-35.1, 517.3)], 14.1, 'acad', 0, lm=2, pc='stucco#d8caa4'); block(k, -30.4 if 0 else -58., 470, -44, 484, 0, 7.2, 'stucco#dcd0ac', 'clay#d89a8a', lm=2)
    for i, v in enumerate(np.arange(467.6, 530, 7.3)): royal(k, -31.4, v, (4.9 if not old else 1.6) + (i * 31 % 10) * .1, 60 + i, .13)
    for i, v in enumerate((456.6, 459.2, 461.8, 470.4, 474.4)): conifer(k, -35.5 - (i % 2) * 1.6, v, 11.5 if not old else 6., 1.5, i)
    if not old:
        for u, v, a_, c_ in ((-32.6, 480., 2, '#e4e4e0'), (-32.8, 483.4, -3, '#23262c'), (-32.5, 487., 1, '#8a8e94'), (-32.7, 491., 0, '#6a1a20')):
            with k.at(u, .13, v, ry=a_): car(k, c_)
    T_ = ((376., 9.4), (386.5, 9.8), (398., 9.6), (409.6, 10.), (421.4, 9.6), (431.6, 9.8), (443., 9.2), (471.6, 9.4), (480.4, 9.8), (488.6, 9.4), (499., 10.), (508.4, 9.6), (518.4, 8.8), (529., 9.6)); T2 = ((391., 8.6), (399., 9.4), (408., 9.), (421., 9.6), (433., 10.6), (440.6, 10.6), (451.6, 8.6), (463., 11.), (474., 9.), (482., 8.4), (490.4, 8.8), (503., 8.2), (511., 8.8), (520.4, 9.), (532., 7.6), (545.6, 8.2), (553., 9.), (566., 8.4), (577., 9.), (588., 8.4), (600., 9.2))
    for S_, u in ((T_, -20.3), (T2, 20.6)):
        for i, (v, h) in enumerate(S_): r = h * .39; street_tree(k, u, v, h if not old else h * .62, r if not old else r * .62, int(v) + 500, int(r * r * 42) if not old else 190, .2 if not old else .09, tint='#a6b48a', white=old)
    for v in np.arange(388, 612, 32.): lamp98(k, 19.5, v, -1) if old else tall(k, 19.3, v, -1, 0)
    for v in np.arange(380, 536, 32.): lamp98(k, -19.5, v, 1) if old else tall(k, -19.3, v, 1, 0)
    if not old:
        with k.at(20.8, .13, 520., ry=-90): shelter(k, SG, 7.6, 'busstop', 'busq')
def conifer(k, x, z, h, r, s):
    g = np.random.default_rng(s + 70); k.cyl((x, .1, z), (x, h * .95, z), .11, 'bark', n=7); n = 260; y = h * (.12 + .88 * g.random(n) ** .9); q = r * (1.08 - y / h) * np.sqrt(g.random(n)); a = g.uniform(0, 6.283, n); P = np.stack([x + q * np.cos(a), y, z + q * np.sin(a)], 1); cards(k, P, np.stack([np.cos(a), np.full(n, .4), np.sin(a)], 1), .85, 'fine', g, '#7a8f6a')
