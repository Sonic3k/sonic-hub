"""The lane from the street to the gate: the shops at its mouth, the houses on both hands, the sign across it, the last pale green house, the gate and the guard's box"""
from ngpart import *; from ngplan import *
E_ = np.array([.307, .9516]); E_ /= np.hypot(*E_)                                    # along the street, in the lane's axes (to the north-east)
ROOF = ('tin#a24a3a', 'tin#3f7a58', 'tin#8a8f92', 'tin#a5563e', 'tin#4f86a8')
def up(k, w, y, h, kind, c, tr, seed, lit):
    """an upper storey's front: its wall with its holes, what fills them, what stands out"""
    g = R(seed); wn = [0, 1, 2, 3, 7, 9, 10]; W = lambda: wn[g.integers(len(wn))]; L = lambda: bool(lit and g.random() < .38); m = 'stucco' + c; rv = 'stucco' + c
    if kind[:4] == 'balc':
        dw = min(.95, w * .3); x0 = .45; x1 = x0 + dw; a, b = x1 + .35, w - .42; H = [(x0, y + .02, x1, y + 2.25), (a, y + .85, b, y + 2.25)]
        if g.random() < .5: H = [(w - q[2], q[1], w - q[0], q[3]) for q in H]
        wall(k, 0, w, y, y + h, m, H); win(k, *H[0], (13, 11, 5, 4)[g.integers(4)], .12, None, lit=False, rev=rv); win(k, *H[1], W(), .12, 'stucco#d9d5c9', lit=L(), rev=rv); q = kind.split('-')[1]; dep = {'balus': .95, 'solid': .9, 'cage': 1.0}.get(q, 1.0)
        col = dict(balus='mt' + tr, solid='stucco' + tr, cage='pl' + ('#8e979a', '#5f6f66', '#7a4a3a')[g.integers(3)], bars=('pl#3a3a3c', 'pl#7a5236', 'pl#dcdcd6', 'pl#3f6a58')[g.integers(4)], x='pl#4a3a34')[q]
        balcony(k, .08, w - .08, y, dep, q, col, int(g.integers(1, 5)), int(g.integers(0, 6)) if g.random() < .7 else 0, seed + 3); g.random() < .55 and put(k, lambda: acbox(k), (.62, w - .62)[g.integers(2)], y + 2.35, .02)
    elif kind == 'win2':
        a = min(1.15, w * .28); s = (w - 2 * a) / 3; H = [(s, y + .9, s + a, y + 2.2), (2 * s + a, y + .9, 2 * s + 2 * a, y + 2.2)]; wall(k, 0, w, y, y + h, m, H); [win(k, *q, W(), .13, hood=.34, bars=('pl#b9bdbd', None)[g.integers(2)], lit=L(), rev=rv) for q in H]; g.random() < .6 and put(k, lambda: acbox(k), w / 2, y + .3, .02)
    elif kind == 'win1':
        a = min(2.0, w * .5); H = [(w / 2 - a / 2, y + .85, w / 2 + a / 2, y + 2.25)]; wall(k, 0, w, y, y + h, m, H); win(k, *H[0], (2, 10, 6, 8, 14)[g.integers(5)], .13, hood=.36, lit=L(), rev=rv); put(k, lambda: acbox(k), .55, y + .25, .02)
    elif kind == 'proj':                                                              # a room pushed out over the lane, its windows all along
        H = [(.15, y + .8, w - .15, y + 2.4)]; d = .85; k.box(0, y - .1, 0, w, y, d, 'stucco' + tr, lm=6, skip='z'); 
        with k.at(0, 0, d): wall(k, 0, w, y, y + h, m, H); win(k, *H[0], (2, 14, 15)[g.integers(3)], .10, lit=L(), rev=rv)
        [k.quad((q, y, a), (q, y, b), (q, y + h, b), (q, y + h, a), m, lm=6) for q, a, b in ((0, 0, d), (w, d, 0))]; k.quad((0, y + h, d), (w, y + h, d), (w, y + h, 0), (0, y + h, 0), 'concst', lm=5)
    else: wall(k, 0, w, y, y + h, m)
    k.box(0, y + h - .12, -.01, w, y + h, .06, 'stucco' + tr, lm=0, skip='z')
def ground(k, w, h, kind, sg, c, tr, seed, z=0., e=.22, deep=3.2, what=0):
    g = R(seed); m = 'stucco' + c; e1 = .22; T = min(h - .55, 2.75)
    if kind in ('shop', 'roller', 'lattice', 'glass'):
        H = [(e, 0, w - e1, T)]; wall(k, 0, w, 0, h, m, H, lm=14); [k.quad(*q, m, lm=0) for q in (((e, 0, -.16), (e, 0, 0), (e, T, 0), (e, T, -.16))[::-1], ((w - e1, 0, 0), (w - e1, 0, -.16), (w - e1, T, -.16), (w - e1, T, 0))[::-1])]; k.quad((e, T, 0), (w - e1, T, 0), (w - e1, T, -.16), (e, T, -.16), m, lm=0)
        if kind == 'roller': shutter(k, e, w - e1, T, ('pl#8f969a', 'pl#6f8a9a', 'pl#a39a86', 'pl#7d8f7d')[g.integers(4)])
        elif kind == 'lattice': lattice(k, e, e + (w - e - e1) * (.45 if g.random() < .6 else 1.), T); room(k, e, w - e1, T, 3.4, 'stucco' + ('#cfdccf', '#d8d2c0', '#c6d3dc')[g.integers(3)], goods=None); put(k, lambda: moto(k, ('#8a1c1c', '#22262c', '#c9ccd0', '#1f3f70')[g.integers(4)], ('wave', 'scooter')[g.integers(2)]), w * .60, 0.01, -1.6, ry=84)
        else:
            gd = {'shop': int(g.integers(0, 3)), 'glass': 3}[kind]; gd = (what if what != 5 else 0) if what != 0 else {'cloth': 0, 'glasses': 3, 'fix': 2, 'film': 2, 'elec': 1, 'pho': None, 'hair': None}.get(sg, 1 if kind == 'shop' else gd); room(k, e, w - e1, T, deep, goods=gd)
            if kind == 'glass': [k.box(q, 0, -.12, q + .05, T, -.07, 'pl#c3c8ca', lm=0) for q in np.linspace(e, w - e1 - .05, 4)]; k.box(e, .0, -.13, w - e1, .22, -.06, 'pl#c3c8ca', lm=0); k.quad((e, .22, -.095), (w - e1, .22, -.095), (w - e1, T, -.095), (e, T, -.095), 'seethru', lm=0)
            else: q = e + .2; [k.box(e + .1 + i * .62, .0, .12, e + .62 + i * .62, .42 + .1 * (i % 2), .62, ('pl#c8302a', 'pl#2a5a9a', 'pa#b08a5a', 'pl#3a7a4a')[(i + seed) % 4], r=.01, lm=0) for i in range(min(3, int((w - .8) / .62)))]
            if sg == 'pho': put(k, lambda: (k.box(-.9, 0, -.32, .9, .82, .32, 'steelm', lm=0), k.lathe([(.22, .82), (.24, 1.2), (.24, 1.24), (.2, 1.24), (1e-3, 1.2)], 'steelm', 16)), w * .35, 0, -.6); [put(k, lambda: (k.box(-.5, .48, -.3, .5, .52, .3, 'pl#2a5a9a', lm=0), k.box(-.42, 0, -.22, .42, .48, .22, 'pl#24508a', lm=0)), w * .5, 0, -1.6 - i * .9) for i in range(2)]
    else:                                                                             # a house's own door and window
        dw = min(1.5, w * .42); x0 = .4; H = [(x0, 0, x0 + dw, 2.45), (x0 + dw + .4, .9, w - .4, 2.3)] if w - dw > 2.0 else [(w / 2 - dw / 2, 0, w / 2 + dw / 2, 2.45)]
        if g.random() < .5: H = [(w - q[2], q[1], w - q[0], q[3]) for q in H]
        wall(k, 0, w, 0, h, m, H, lm=14); win(k, *H[0], 12 if kind == 'gate' else 11, .14, None, hood=.5, rev=m); len(H) > 1 and win(k, *H[1], 9, .13, bars='pl#8e9698', hood=0, rev=m); k.box(H[0][0] - .1, 0, 0, H[0][2] + .1, .14, .42, 'stepst#c0a090', lm=10)
    if kind in ('shop', 'glass', 'roller') and sg: y0 = T + .06; hh = min(1.15, h - T - .12) if h - T > .75 else .62; sign(k, sg, .12, y0, w - .12, y0 + hh, .02, 'signlit' if g.random() < .5 else 'signs')
    if kind in ('shop', 'lattice') and g.random() < .75: awning(k, .1, w - .1, T + .08, .1, T - .28, 1.25, ('tin#3f7a58', 'cl#2a5a9a', 'tin#a24a3a', 'cl#b8433a')[g.integers(4)], val=.18)
    k.quad((0, 0, .004), (w, 0, .004), (w, .42, .004), (0, .42, .004), 'concst', lm=8) if kind in ('door', 'gate') and 0 else None
def top(k, w, d, y, kind, c, tr, seed):
    """the roof: x across, z back from the front (negative)"""
    g = R(seed); k.quad((0, y, 0), (w, y, 0), (w, y, -d), (0, y, -d), 'concst', lm=3)
    if kind == 'tin':                                                                 # a terrace under tin
        h = 2.5; dd = min(d * .62, 6.); [k.cyl((x, y, z), (x, y + h, z), .035, 'pl#7a7e80', n=6) for x in (.1, w - .1) for z in (-.1, -dd)]; r = ROOF[g.integers(5)]; k.quad((-.25, y + h, .55), (w + .25, y + h, .55), (w + .25, y + h + .45, -dd - .2), (-.25, y + h + .45, -dd - .2), r, lm=4); k.quad((w + .25, y + h - .03, .55), (-.25, y + h - .03, .55), (-.25, y + h + .42, -dd - .2), (w + .25, y + h + .42, -dd - .2), 'mt#5a5048', lm=3); railing(k, (.05, -.06), (w - .05, -.06), y, .95, ('pl#d8d8d2', 'pl#3a3a3c')[g.integers(2)]); [potted(k, x, y, -.35, 1.3, seed + i) for i, x in enumerate(np.linspace(.5, w - .5, 3))]; wash(k, .2, w - .2, y + 2.1, -.7, 5, seed + 50); [k.quad((q, y, a), (q, y, b), (q, y + 1.0, b), (q, y + 1.0, a), 'stucco' + c, lm=3, two=True) for q, a, b in ((.02, 0, -dd), (w - .02, -dd, 0))]
    elif kind == 'gable': [k.add(np.array([(0, y, z), (w, y, z), (w, y + .35, z), (w / 2, y + 1.25, z), (0, y + .35, z)]), np.tile([0, 0, 1. if z > -.1 else -1.], (5, 1)), np.array([(0, 0), (w, 0), (w, .35), (w / 2, 1.25), (0, .35)]), [[0, 1, 2], [0, 2, 3], [0, 3, 4]] if z > -.1 else [[0, 2, 1], [0, 3, 2], [0, 4, 3]], 'stucco' + c) for z in (0., -.2)]; [k.quad(a, b, (b[0], b[1], -.2), (a[0], a[1], -.2), 'stucco' + tr, lm=0) for a, b in (((0, y + .35, 0), (w / 2, y + 1.25, 0)), ((w / 2, y + 1.25, 0), (w, y + .35, 0)))]
    else: [k.box(*q, 'stucco' + c, lm=4, skip='y') for q in ((0, y, -.12, w, y + .8, 0), (0, y, -d, .12, y + .8, -.12), (w - .12, y, -d, w, y + .8, -.12))]
    if kind != 'tin' or g.random() < .5: put(k, lambda: tankup(k, .48, 1.25, .5), w * .3, y + (0 if kind != 'tin' else 0), -d * .78); put(k, lambda: aerial(k, 2.6), w * .75, y, -d * .8)
def rowhouse(k, side, x0, x1, dep, g, ups, c, tr, roof, seed, back=0., side_='#b9b2a4', ends='ab', lit=True):
    """one narrow house on the lane: side E or W; g: (height, kind, board); ups: ((height, kind) …)"""
    z = HW + back; p, q = ((x0, -z), (x1, -z)) if side == 'W' else ((x1, z), (x0, z)); w = x1 - x0; y = g[0]
    with on(k, p, q):
        ground(k, w, g[0], g[1], g[2], c, tr, seed)
        for i, (h, kd) in enumerate(ups): up(k, w, y, h, kd, c, tr, seed * 13 + i, lit); y += h
        s = 'stucco' + side_; k.quad((0, 0, -dep), (0, 0, 0), (0, y, 0), (0, y, -dep), s, lm=4); k.quad((w, 0, 0), (w, 0, -dep), (w, y, -dep), (w, y, 0), s, lm=4); k.quad((w, 0, -dep), (0, 0, -dep), (0, y, -dep), (w, y, -dep), s, lm=3); top(k, w, dep, y, roof, c, tr, seed + 5)
        k.solid((0, 0, -dep), (w, 6, 0)); gg = R(seed + 9); gg.random() < .5 and sign(k, 'n%d' % (seed % 12 + 1), .06, 2.5, .28, 2.67, .0, back=None, th=.02, lm=0)
        if gg.random() < .45: put(k, lambda: (k.tube([(0, 0, 0), (0, .55, .95)], .014, 'pl#c8b070', n=5), k.sheet(lambda u, v: np.array([.02 * np.sin(v * 5) + (u - .0) * .02, .55 + .02 - v * .62 - u * .30, .95 - u * .72 + .04 * np.sin(v * 6 + u * 4)]), 6, 5, 'cl#c81e1a', two=True, lm=0)), w * .12, g[0] + .35, .05)
    return y
W_ = [   # x0, x1, depth, ground, storeys, wall, trim, roof (the west hand of one walking out: on the right as one comes in)
 (13.2, 17.4, 10, (3.5, 'door', None), ((3.3, 'balc-bars'), (3.3, 'balc-cage'), (3.2, 'win2')), '#c9d2c4', '#e2ded0', 'tin', 31), (17.4, 21.4, 11, (3.6, 'shop', 'grocer'), ((3.4, 'balc-balus'), (3.3, 'balc-balus'), (3.3, 'balc-bars')), '#e3cfa0', '#c98f4e', 'gable', 32),
 (21.4, 25.2, 10, (3.4, 'roller', None), ((3.2, 'win2'), (3.2, 'balc-cage')), '#cfcac0', '#bdb6a8', 'tin', 33), (25.2, 29.6, 12, (3.6, 'lattice', None), ((3.4, 'balc-solid'), (3.3, 'balc-solid'), (3.3, 'balc-bars'), (3.0, 'win1')), '#e6dcc6', '#b98a5a', 'flat', 34),
 (29.6, 33.2, 10, (3.5, 'shop', 'laundry'), ((3.3, 'balc-cage'), (3.3, 'balc-bars')), '#a9c0c4', '#dfe3e0', 'tin', 35), (33.2, 37.0, 10, (3.6, 'glass', 'hair'), ((3.4, 'balc-balus'), (3.4, 'balc-balus'), (3.2, 'balc-bars'), (3.0, 'win2')), '#efe3c4', '#d8b06a', 'gable', 36)]
E_R = [  # the east hand
 (3.62, 8.2, 11, (3.5, 'gate', None), ((3.3, 'balc-cage'), (3.3, 'balc-cage'), (3.3, 'balc-bars'), (3.2, 'balc-bars')), '#d9ccb2', '#c7b48e', 'tin', 51), (8.2, 12.4, 11, (3.4, 'lattice', None), ((3.3, 'proj'), (3.2, 'balc-bars'), (3.2, 'win2')), '#c9c4b8', '#a8a294', 'flat', 52),
 (12.4, 16.2, 10, (3.6, 'shop', 'cafe'), ((3.4, 'balc-balus'), (3.3, 'balc-bars'), (3.3, 'balc-bars')), '#e8c9ae', '#c99a78', 'tin', 53), (16.2, 20.4, 12, (3.5, 'door', None), ((3.3, 'balc-solid'), (3.3, 'balc-solid'), (3.3, 'balc-solid'), (3.0, 'win1')), '#cdd6dc', '#aebcc6', 'gable', 54),
 (20.4, 24.0, 10, (3.4, 'shop', 'photo'), ((3.2, 'win2'), (3.2, 'balc-cage')), '#dcd2ba', '#b7a884', 'tin', 55), (24.0, 28.2, 11, (3.6, 'roller', 'room'), ((3.4, 'balc-bars'), (3.3, 'balc-cage'), (3.3, 'balc-bars'), (3.2, 'balc-x')), '#e5b98a', '#f0e2c4', 'flat', 56),
 (28.2, 31.6, 10, (3.5, 'shop', 'pho'), ((3.3, 'proj'), (3.3, 'win2')), '#b9c9b0', '#d9dfd0', 'tin', 57)]
def props(k):
    """what stands about in the lane"""
    Y = .035; bikes = ((5.6, 1, '#22262c', 'wave'), (6.6, 1, '#8a1c1c', 'wave'), (10.2, 1, '#c9ccd0', 'scooter'), (14.8, 1, '#1f3f70', 'wave'), (15.9, 1, '#d8d4cc', 'scooter'), (19.0, -1, '#22262c', 'wave'), (20.0, -1, '#8a1c1c', 'scooter'), (22.6, 1, '#4a5058', 'wave'), (27.0, -1, '#8f2a1c', 'wave'), (30.6, -1, '#e4e0d6', 'scooter'), (31.6, -1, '#24282e', 'wave'), (33.9, 1, '#22262c', 'wave'), (35.6, -1, '#1f5a3a', 'wave'), (39.8, 1, '#a02a20', 'wave'), (41.0, 1, '#2a2e34', 'scooter'))
    for i, (x, s, c, kd) in enumerate(bikes):
        z = s * (HW - .72); put(k, lambda: moto(k, c, kd), x, Y, z, ry=(74 + (i * 37) % 22) * -s); k.solid((x - .35, 0, z - .9 if s < 0 else z - .7), (x + .35, 1.1, z + .7 if s < 0 else z + .9))
    # the tea seller at the corner, her stools, crates and glass jars (the picture of 10/2014), a blue parasol further in
    with k.at(front(2.6) - .4, Y, 2.55, ry=20): k.box(-.45, .0, -.28, .45, .46, .28, 'pl#2a5a9a', r=.01, lm=0); [put(k, lambda: k.lathe([(.05, 0), (.06, .02), (.06, .16), (.045, .19), (1e-3, .2)], 'gl' + c, 10), x, .46, z) for x, z, c in ((-.3, -.1, '#8a5a2a'), (-.12, .08, '#c8a84a'), (.1, -.08, '#6a3a24'), (.3, .1, '#d8d4c4'))]; [put(k, lambda: stool(k, c), x, 0, z) for x, z, c in ((-.7, .5, 'pl#2a5a9a'), (.1, .62, 'pl#c8302a'), (.75, .3, 'pl#2a5a9a'), (-.9, -.1, 'pl#c8302a'))]
    put(k, lambda: parasol(k, 2.25, 1.3), 40.6, Y, 2.0); put(k, lambda: (k.box(-.6, 0, -.3, .6, .62, .3, 'pl#8a9296', lm=0), k.box(-.62, .62, -.32, .62, .66, .32, 'pl#c8302a', lm=0), [put(k, lambda: k.ball(0, 0, 0, .05, 'mt#d88a2a', 8, 5), -.5 + i * .11, .71, (-1) ** i * .1) for i in range(9)]), 40.5, Y, 2.25, ry=6); [put(k, lambda: stool(k, 'pl#2a5a9a'), x, Y, z) for x, z in ((39.5, 1.6), (41.5, 1.5), (40.6, 1.2))]
    put(k, lambda: (k.box(-.32, .12, -.28, .32, .95, .28, 'pl#2f7a4c', r=.03, lm=0), k.box(-.35, .95, -.31, .35, 1.02, .31, 'pl#2a6a42', r=.02, lm=0)), 12.9, Y, -2.55); [potted(k, x, Y, z, s, i + 60, kd) for i, (x, z, s, kd) in enumerate(((16.5, 2.6, 2.0, 'broad'), (17.1, 2.65, 1.5, 'fine'), (13.4, -2.65, 1.8, 'vine'), (25.4, -2.65, 1.7, 'fine'), (8.5, 2.7, 1.9, 'long'), (28.6, 2.65, 1.5, 'broad'), (37.2, -2.7, 1.6, 'fine')))]
    for x, z in ((9., -.4), (24., .5), (38., -.3)): k.disc(.36, .0, 'me#5a5c5e', 20) if 0 else put(k, lambda: k.disc(.36, 0, 'mt#55585a', 20), x, .040, z)
    sign(k, 'v2', 0, 0, .001, .001, 0) if 0 else None
def wires(k):
    """the lane's cables, slung from the post along the fronts and across"""
    g = R(77); c = 'mt#1a1a1c'; xs = [front(3.3) + .7, 37.5, 31.8, 24.2, 16.4, 8.4, 1.2]
    for a, b in zip(xs[:-1], xs[1:]):
        for i in range(6): h = 5.6 + i * .16 + g.uniform(-.1, .1); wire(k, (a, h + (1.0 if a > 40 else 0), HW - .12 - .03 * i + (.35 if a > 40 else 0)), (b, h, HW - .15 - .03 * i), g.uniform(.15, .5), .012 + .008 * (i % 3 == 0), 7, c)
    for x in (12.6, 21.2, 29.4, 36.8): [wire(k, (x + g.uniform(-.4, .4), 6.0 + i * .14, HW - .2), (x + g.uniform(-1.2, 1.2), 5.2 + g.uniform(-.4, 1.6), -HW + .05), .35, .008, 7, c) for i in range(3)]
    for i in range(9): z = (-14, 22)[i % 2]; wire(k, (front(3.3) + .75, 8.3 - (i // 2) * .16, 3.4), (front(z) + .9, 8.4 - (i // 2) * .15, z), .8, .012, 9, c)
def corner(k):
    """the shops at the mouth (street pictures of 27/10/2014)"""
    F = lambda z: np.array([front(z), z]); A = F(HW); U = lambda s, q=A: q + E_ * s
    # — the east corner: the optician's low shop, the film shop, the old door, the green awning; the tall houses behind them
    sh = [(0., 3.1, 'glass', 'glasses'), (3.1, 2.7, 'shop', 'film'), (5.8, 2.8, 'door', None), (8.6, 2.9, 'shop', 'drug')]; D = 4.6; cs = ('#d9d6cc', '#c9c2b2', '#c8a070', '#b9c4bc')
    for i, (a, w, kd, sg) in enumerate(sh):
        with on(k, U(a + w), U(a)):
            h = (5.5, 5.4, 4.7, 4.9)[i]; c = cs[i]; ground(k, w, h, kd, None, c, c, 90 + i, what=(3, 2, None, 1)[i]); T = 2.62; k.quad((0, h, 0), (w, h, 0), (w, h + .4, -D), (0, h + .4, -D), ('tin#8a8f92', 'tin#8a8f92', 'clay', 'tin#3f7a58')[i], lm=4)
            if sg: sign(k, sg, .08, T, w - .08, T + (1.55 if i < 2 else .95), .06, 'signlit')
            if i < 2: k.sheet(lambda u, v: np.array([w * u, 4.25 + 1.15 * v, .10 + .05 * np.sin(u * 9 + v * 4) * (1 - v)]), 12, 4, 'cl#2f7ab0', two=True, lm=0)
            if i == 2: awning(k, 0, w, 3.6, .02, 3.0, 1.3, 'clay')
            if i == 3: awning(k, -.05, w + .05, 3.0, .02, 2.55, 1.7, 'cl#3a6a5a', val=.2)
            k.quad((0, 0, -D), (0, 0, 0), (0, h, 0), (0, h + .4, -D), 'stucco' + c, lm=5); k.quad((w, 0, 0), (w, 0, -D), (w, h + .4, -D), (w, h, 0), 'stucco' + c, lm=5) if i else None; k.solid((0, 0, -D), (w, 5, 0)); i < 3 and sign(k, ('v1', 'v2', 'v3')[i], -.02 if i else w - .42, .3, .40 if i else w - .02, 1.75, .0, th=.05, lm=20)
    with on(k, A, A - [4.7, 0]):                                                       # the optician's side, along the lane, under its long board
        T = 2.62; wall(k, 0, 4.7, 0, 5.5, 'stucco#d9d6cc', [(.25, 0, 3.4, T)], lm=14); room(k, .25, 3.4, T, 2.4, goods=3); [k.box(q, 0, -.12, q + .05, T, -.07, 'pl#c3c8ca', lm=0) for q in np.linspace(.25, 3.35, 4)]; k.quad((.25, .1, -.095), (3.4, .1, -.095), (3.4, T, -.095), (.25, T, -.095), 'seethru', lm=0); sign(k, 'glasses', .02, T + .03, 4.6, T + 1.62, .08, 'signlit', th=.10); k.sheet(lambda u, v: np.array([4.4 * u, 4.3 + 1.1 * v, .08 + .05 * np.sin(u * 11 + v * 3) * (1 - v)]), 14, 4, 'cl#2f7ab0', two=True, lm=0); sign(k, 'no', 3.62, 2.05, 4.25, 2.52, .0, th=.03, lm=30)
    B = A - np.array([.9516, -.307]) * D                                              # (behind the low shops, D metres in from the street)
    def tall(a, w, c, tr, n, rows, roof, seed, dep=9., h0=4.4):
        with on(k, U(a + w, B), U(a, B)):
            y = h0; wall(k, 0, w, 0, y, 'stucco' + c)
            for i, kd in enumerate(rows): up(k, w, y, 3.3, kd, c, tr, seed + i, True); y += 3.3
            k.quad((0, 0, -dep), (0, 0, 0), (0, y, 0), (0, y, -dep), 'stucco#c4bca8', lm=3); k.quad((w, 0, 0), (w, 0, -dep), (w, y, -dep), (w, y, 0), 'stucco#c4bca8', lm=3); k.quad((w, 0, -dep), (0, 0, -dep), (0, y, -dep), (w, y, -dep), 'stucco#c4bca8', lm=2); top(k, w, dep, y, roof, c, tr, seed + 9)
    tall(4.3, 3.0, '#dda58c', '#e6c08a', 3, ('balc-balus', 'balc-balus'), 'flat', 720); tall(7.35, 3.2, '#e4d8b4', '#d8d0b4', 3, ('balc-bars', 'balc-solid'), 'tin', 730); tall(10.6, 3.0, '#a9b8ae', '#c4cec6', 3, ('win2', 'balc-bars', 'win2'), 'gable', 740)
    # the old cream house over the optician's roof: its bare wall to the street, a red cloth board on its edge, a terrace under tiles
    x1 = A[0] - 4.7; x0 = 34.8; w = x1 - x0; z0 = HW + .15
    with on(k, (x1 + 1.35, z0 + 4.3), (x1, z0)): wall(k, 0, 4.5, 0, 9.9, 'stucco#e2dcc4', [(.75, 6.2, 1.5, 7.6), (2.9, 6.2, 3.6, 7.6)]); [win(k, a, 6.2, b, 7.6, 1, .1, hood=.3, lit=q) for a, b, q in ((.75, 1.5, False), (2.9, 3.6, True))]; k.sheet(lambda u, v: np.array([.5 + 3.6 * u, 9.05 + .62 * v + .10 * u, .10 + .02 * np.sin(u * 20)]), 14, 3, 'cl#b8281e', two=True, lm=0)
    with on(k, (x1, z0), (x0, z0)):
        y = 0
        ground(k, w, 3.5, 'door', None, '#d8d0b8', '#cfc6ac', 77); y = 3.5
        for i, kd in enumerate(('balc-bars', 'win2')): up(k, w, y, 3.2, kd, '#e2dcc4', '#cfc6ac', 770 + i, True); y += 3.2
        dep = 4.4; k.quad((w, 0, 0), (w, 0, -dep), (w, y, -dep), (w, y, 0), 'stucco#c4bca8', lm=4); k.quad((w, 0, -dep), (0, 0, -dep), (0, y, -dep), (w, y, -dep), 'stucco#c4bca8', lm=3); k.quad((-.9, y, 0), (w, y, 0), (w, y, -dep), (-.9, y, -dep), 'concst', lm=3); k.solid((0, 0, -dep), (w, 6, 0)); [k.box(*q, 'stucco#d5cfba', lm=0) for q in ((-.9, y, -.12, w, y + .25, 0),)]; balus(k, (-.8, -.08), (w, -.08), y + .25, .7, 'mt#cfd0cc', .26); [k.box(x, y, -.2, x + .18, y + 2.7, -.02, 'stucco#cfc8b4', lm=0) for x in (-.8, w * .5, w - .2)]; k.quad((0, y, -dep * .5), (w * .62, y, -dep * .5), (w * .62, y + 3.0, -dep * .5), (0, y + 3.0, -dep * .5), 'stucco#cdc8b8', lm=5); win(k, .8, y + 1.0, 2.0, y + 2.2, 3, .02, rev='stucco#cdc8b8'); [k.quad(*q, 'stucco#cdc8b8', lm=4) for q in (((w * .62, y, -dep * .5), (w * .62, y, -dep), (w * .62, y + 3., -dep), (w * .62, y + 3., -dep * .5)), ((0, y, -dep), (0, y, -dep * .5), (0, y + 3., -dep * .5), (0, y + 3., -dep)), ((0, y + 3., -dep * .5), (w * .62, y + 3., -dep * .5), (w * .62, y + 3., -dep), (0, y + 3., -dep)))]; balus(k, (-.9, -dep), (-.9, -.1), y + .25, .7, 'mt#cfd0cc', .26); k.quad((-1.2, y + 2.7, .5), (w + .3, y + 2.7, .5), (w + .3, y + 3.3, -dep * .5), (-1.2, y + 3.3, -dep * .5), 'clay', lm=4); k.quad((w + .3, y + 2.66, .5), (-1.2, y + 2.66, .5), (-1.2, y + 3.26, -dep * .5), (w + .3, y + 3.26, -dep * .5), 'mt#7a6a58', lm=3); put(k, lambda: bush(k, 0, -.5, 3., -.1, y + .2, .7, 40, 'fine', .5, 71), 0, 0, 0); put(k, lambda: tankup(k, .5, 1.3, .4), w * .8, y, -dep * .75)
    # — the west corner: the yellow house with its round balcony, red tin and white lattice; the clothes shop; the shop of lamps and wires
    A2 = F(-HW); V = lambda s, q=A2: q - E_ * s; yl, og = '#e3bb74', '#c98a48'; Lw = 3.4; Ld = 8.4; H1, H2 = 4.2, 3.9
    P = [A2 - [Ld, 0], A2, V(Lw)]
    with on(k, P[1], P[2]):                                                             # its front on the street
        ground(k, Lw, 3.35, 'shop', None, yl, og, 95, e=.85, deep=2.1, what=2); wall(k, 0, Lw, 3.35, 8.0, 'stucco' + yl, [(.9, 6.25, 2.3, 7.45)]); win(k, .9, 6.25, 2.3, 7.45, 8, .1, rev='stucco' + yl); sign(k, 'fix', .05, 3.45, Lw - .05, 6.0, .10, 'signlit', lm=20); awning(k, -.05, Lw + .05, 3.4, .05, 2.95, 1.35, 'cl#d8cfc0', val=.3); sign(k, 'v2', Lw - .5, .5, Lw - .05, 1.9, .0, th=.05, lm=20)
    with on(k, P[0], P[1]):                                                             # and on the lane
        ground(k, Ld, 3.35, 'door', None, yl, og, 96); wall(k, 0, Ld, 3.35, 8.0, 'stucco' + yl, [(1.2, 4.6, 2.5, 6.0), (4.8, 4.6, 6.1, 6.0)]); [win(k, a, 4.6, a + 1.3, 6.0, 8, .12, hood=.35, lit=a > 3, rev='stucco' + yl) for a in (1.2, 4.8)]
    ring = [P[0] + [0, .95], A2 + np.array([-1.0, .95]), A2 + np.array([-.1, .85]), A2 + np.array([.62, .45]), A2 + np.array([1.0, -.25]), A2 + np.array([1.0, -1.0]) , V(Lw) + np.array([1.0, 0.])]
    poly(k, [*ring, V(Lw), A2 - np.array([.1, .1]), P[0]], 'stucco' + og, 8.12, True, 7); poly(k, [*ring, V(Lw), A2 - np.array([.1, .1]), P[0]], 'stucco' + yl, 7.92, False, 7); [k.quad((b[0], 7.92, b[1]), (a[0], 7.92, a[1]), (a[0], 8.12, a[1]), (b[0], 8.12, b[1]), 'stucco' + yl, lm=0, two=True) for a, b in zip(ring[:-1], ring[1:])]; [balus(k, a, b, 8.12, .86, 'mt#d29a58', .2) for a, b in zip(ring[:-1], ring[1:])]; g = R(61); [potted(k, a[0] * (1 - t) + b[0] * t, 8.9, (a[1] * (1 - t) + b[1] * t), g.uniform(1.4, 2.2), 610 + i * 5 + j, ('vine', 'fine', 'broad')[j % 3]) for i, (a, b) in enumerate(zip(ring[:-1], ring[1:])) for j, t in enumerate((.2, .55, .85)) if np.hypot(*(b - a)) > .6]
    inner = [P[0], A2, V(Lw), V(Lw) - [Ld, 0]]
    for a, b in ((P[0], A2), (A2, V(Lw))):                                              # the third floor's wall, white lattice sheets above the rail, red tin round the top
        with on(k, a, b): L = np.hypot(*(np.array(b) - a)); wall(k, 0, L, 8.12, 11.6, 'stucco' + yl, [(.5, 8.2, L - .5, 10.6)]); win(k, .5, 8.2, L - .5, 10.6, 15, .1, None, rev='stucco' + yl)
    q = [r + (r - np.array([A2[0] - 3, -HW - 2.5])) * .02 for r in ring]; [(k.quad((a[0], 10.15, a[1]), (b[0], 10.15, b[1]), (b[0], 11.35, b[1]), (a[0], 11.35, a[1]), 'pl#dfe3e2', lm=5), k.quad((b[0], 10.15, b[1]), (a[0], 10.15, a[1]), (a[0], 11.35, a[1]), (b[0], 11.35, b[1]), 'pl#dfe3e2', lm=0), k.quad((a[0], 11.35, a[1]), (b[0], 11.35, b[1]), (b[0], 12.05, b[1]), (a[0], 12.05, a[1]), 'tin#9a3a30', lm=5), k.quad((b[0], 11.35, b[1]), (a[0], 11.35, a[1]), (a[0], 12.05, a[1]), (b[0], 12.05, b[1]), 'mt#6a3a30', lm=0)) for a, b in zip(q[:-1], q[1:])]
    poly(k, [*q, V(Lw) - [Ld, 0], P[0]][:0] or [*q, V(Lw) - np.array([Ld, 0])], 'tin#9a4a3c', 12.1, True, 3); poly(k, [*q, V(Lw) - np.array([Ld, 0])], 'mt#6a5a50', 12.04, False, 3)
    C1, C2 = V(Lw), V(Lw) - np.array([Ld, 0]); k.quad((C1[0], 0, C1[1]), (C2[0], 0, C2[1]), (C2[0], 12, C2[1]), (C1[0], 12, C1[1]), 'stucco#c9b98e', lm=3); k.quad((C2[0], 0, C2[1]), (P[0][0], 0, P[0][1]), (P[0][0], 12, P[0][1]), (C2[0], 12, C2[1]), 'stucco#c9b98e', lm=3); k.solid((P[0][0], 0, -HW - 3.0), (A2[0] - .1, 6, -HW)); k.solid((A2[0] - 2, 0, -HW - 3.2), (A2[0] - .9, 6, -HW - .3))
    rowhouse(k, 'W', 37.0, P[0][0], 9, (3.6, 'door', None), ((3.4, 'win2'), (3.4, 'balc-balus'), (3.4, 'balc-bars'), (2.6, 'proj')), '#e6c68c', '#c98a48', 'tin', 97)
    for a, w, c, sg, h, dep in ((Lw + .05, 3.7, '#8f887a', 'cloth', 6.2, 8.), (Lw + 3.8, 3.4, '#b9b6ac', 'elec', 6.4, 8.), (Lw + 7.25, 3.6, '#c4ccc8', 'phone', 5.6, 8.)):
        with on(k, V(a), V(a + w)):
            ground(k, w, 3.2, 'shop', None, c, c, int(a * 10) + 5, what=dict(cloth=5, elec=1, phone=1)[sg]); wall(k, 0, w, 3.2, h, 'stucco' + c); sign(k, sg, .05, 3.0, w - .05, 3.0 + (2.3 if sg != 'phone' else 1.2), .10, 'signlit', lm=20); k.quad((0, h, 0), (w, h, 0), (w, h, -dep), (0, h, -dep), 'concst', lm=3); k.quad((0, 0, -dep), (0, 0, 0), (0, h, 0), (0, h, -dep), 'stucco#b7ae9c', lm=3); k.quad((w, 0, 0), (w, 0, -dep), (w, h, -dep), (w, h, 0), 'stucco#b7ae9c', lm=3); k.quad((w, 0, -dep), (0, 0, -dep), (0, h, -dep), (w, h, -dep), 'stucco#b7ae9c', lm=2); railing(k, (.05, -.05), (w - .05, -.05), h, 1.3, 'pl#5a6266'); wash(k, .2, w - .2, h + 1.25, -.2, 6, int(a * 7)); k.solid((0, 0, -dep), (w, 5, 0))
            if sg != 'cloth':
                with k.at(0, 0, -2.6): y = h; [(up(k, w, h + i * 3.3, 3.3, kd, c, '#d5d5cc', int(a * 9) + i, True)) for i, kd in enumerate(('balc-balus', 'balc-solid') if sg == 'elec' else ('win2', 'balc-bars'))]; yy = h + 6.6; k.quad((0, h, -5.4), (0, h, 0), (0, yy, 0), (0, yy, -5.4), 'stucco#b7ae9c', lm=3); k.quad((w, h, 0), (w, h, -5.4), (w, yy, -5.4), (w, yy, 0), 'stucco#b7ae9c', lm=3); k.quad((w, h, -5.4), (0, h, -5.4), (0, yy, -5.4), (w, yy, -5.4), 'stucco#b7ae9c', lm=2); top(k, w, 5.4, yy, 'tin', c, c, int(a * 5))
    # the sign across the lane on its two posts, the post of concrete with its nest of wires
    x = front(0) + 1.1; [k.cyl((x + SK * z, 0, z), (x + SK * z, 5.75, z), .055, 'me#8f959a', n=8) for z in (HW - .35, -HW + .1)]; a, b = np.array([x + SK * (HW - .35), HW - .35]), np.array([x + SK * (-HW + .1), -HW + .1])
    with on(k, a, b): L = np.hypot(*(b - a)); sign(k, 'mouth', -.12, 4.25, L + .12, 5.70, .06, 'signs', 'me#a3a8aa', .10, 20)
    with on(k, b, a): k.box(-.12, 4.24, -.02, L + .12, 5.71, .02, 'pl#a9adad', lm=8)
    pole(k, front(3.3) + .75, 3.45, 8.8, -18); k.solid((x + SK * (HW - .35) - .1, 0, HW - .45), (x + SK * (HW - .35) + .1, 3, HW - .25))
    # trees on the pavement before the shops
    for z, h, s in ((9.6, 6.4, 5), (14.6, 7.0, 6), (-8.4, 7.2, 7), (-13.4, 7.4, 8)): x = front(z) + 2.6; tree(k, x, z, .1, h, 2.6, 300, 'broad', 1.0, s, .10, (.2, .1), 6, '#ffffff', .5); k.tube([(x, 0, z), (x, 1.0, z)], .108, 'mt#e6e2d6', n=9); k.solid((x - .15, 0, z - .15), (x + .15, 2, z + .15))
def lastgreen(k):
    """the pale green house whose side looks on the court (pictures of 2/2017 and 6/2019): 4.5 by 15.6 m"""
    a = np.array(tolane(-42.6, 5.23)); b = np.array(tolane(-43.0, 9.7)); c = '#c6d2c0'; m = 'stucco' + c; W = np.hypot(*(b - a)); dep = 10.2; H = 11.3
    with on(k, b, a):                                                                   # toward the court
        hs = [(W * .27 - .42, 2.55, W * .27 + .42, 3.25), (W * .73 - .42, 2.55, W * .73 + .42, 3.25), *[(W * q - .45, y - .42, W * q + .45, y + .42) for y in (6.8, 10.1) for q in (.27, .73)]]; wall(k, 0, W, 0, H, m, hs, lm=12); [win(k, *q, 7, .12, 'stucco#8a4a34', hood=.18, rev=m, lit=i in (3, 4)) for i, q in enumerate(hs)]
        balcony(k, 0, W, H, .06, 'none'); railing(k, (.1, -.05), (W - .1, -.05), H, .9, 'pl#4a3a34', 'x'); [k.box(x, H, -.28, x + .26, H + 2.8, 0, m, lm=0) for x in (0, W - .26)]; k.box(-.12, H + 2.8, -.4, W + .12, H + 3.0, .12, m, lm=6); P = np.array([(-.1, H + 3.0, .06), (W + .1, H + 3.0, .06), (W / 2, H + 4.55, .06)]); k.add(P, np.tile([0, 0, 1.], (3, 1)), P[:, :2], [[0, 1, 2]], m); k.quad((-.3, H + 2.95, .12), (W / 2, H + 4.6, .12), (W / 2, H + 4.6, -dep), (-.3, H + 2.95, -dep), 'clay', lm=3); k.quad((W / 2, H + 4.6, .12), (W + .3, H + 2.95, .12), (W + .3, H + 2.95, -dep), (W / 2, H + 4.6, -dep), 'clay', lm=3); wall(k, .3, W - .3, H, H + 2.8, m, [(W / 2 - .4, H + .02, W / 2 + .4, H + 2.1)], z=-2.2); win(k, W / 2 - .4, H + .02, W / 2 + .4, H + 2.1, 11, .1, None, z=-2.2, rev=m); wash(k, .3, W - .3, H + 2.3, -.8, 7, 88); k.quad((0, H, 0), (W, H, 0), (W, H, -2.2), (0, H, -2.2), 'concst', lm=4)
        k.box(-.04, 3.62, -.02, W + .04, 3.80, .07, 'stucco#dfe4d8', lm=0); [k.cyl((x, 0, .05), (x, H, .05), .035, 'pl#c8d0c4', n=6) for x in (.12,)]
        k.quad((W, 0, -dep), (0, 0, -dep), (0, H + 3, -dep), (W, H + 3, -dep), m, lm=3); k.quad((0, 0, -dep), (0, 0, 0), (0, H, 0), (0, H, -dep), 'stucco#b5bba8', lm=4); k.quad((0, H, -dep), (0, H, -2.2), (0, H + 3, -2.2), (0, H + 3, -dep), 'stucco#b5bba8', lm=3); k.solid((0, 0, -dep), (W, 6, 0))
    p = a; q = a + np.array([dep, 0.]) @ np.array([[1, 0], [0, 1]])
    d = (b - a) / W; n = np.array([d[1], -d[0]]); n = n if n[0] > 0 else -n; q = a + n * dep                                                                # along the lane: its real front
    with on(k, a, q):
        ground(k, dep, 3.7, 'door', None, c, '#e6eadf', 79); y = 3.7
        for i, kd in enumerate(('balc-x', 'balc-x', 'balc-bars')): h = (3.6, 4.0, 3.0)[i]; [None]; up(k, dep, y, h, kd, c, '#e6eadf', 790 + i, True); y += h
def gate(k):
    """the gate: two posts of dark red stone with lamps on them, the guard's box on its own kerb, the parasol of those who wait there"""
    for z in (-3.35, 3.35): k.box(-.36, 0, z - .36, .36, 3.0, z + .36, 'dgranite#c87868', r=.01, lm=18); k.box(-.46, 3.0, z - .46, .46, 3.18, z + .46, 'dgranite#c87868', r=.02, lm=10); k.box(-.40, 0, z - .40, .40, .35, z + .40, 'dgranite#8a5a50', lm=10); k.box(-.17, 3.18, z - .17, .17, 3.62, z + .17, 'street_', lm=0); k.box(-.22, 3.62, z - .22, .22, 3.70, z + .22, 'mt#2a2a2a', lm=0); k.lamp('street', 0, (0, 3.9, z), r=.1); k.solid((-.4, 0, z - .4), (.4, 3, z + .4))
    k.box(-1.9, 0, -7.0, .3, .16, -3.8, 'kerbst', r=.02, lm=10)
    with k.at(-.8, .16, -5.0, ry=-15):
        w = .82; m = 'steelm'; [k.box(x, 0, z, x + .07, 2.3, z + .07, m, lm=0) for x in (-w, w - .07) for z in (-w, w - .07)]; k.box(-w, .06, -w, w, .10, w, 'pl#8a8a86', lm=8)
        for i in range(4):
            with k.at(0, 0, 0, ry=90 * i): k.box(-w + .07, .08, w - .05, w - .07, 1.0, w - .02, m, lm=8); k.box(-w + .07, 1.0, w - .06, w - .07, 1.05, w, m, lm=0); k.box(-w + .07, 1.98, w - .06, w - .07, 2.3, w - .01, m, lm=0); k.quad((-w + .07, 1.05, w - .03), (w - .07, 1.05, w - .03), (w - .07, 1.98, w - .03), (-w + .07, 1.98, w - .03), 'seethru', lm=0)
        k.box(-w - .25, 2.3, -w - .25, w + .25, 2.42, w + .25, 'pl#dfe2e0', r=.02, lm=8); k.lathe([(1.2, 2.42), (.6, 2.62), (1e-3, 2.70)], 'pl#dfe2e0', 4, a0=45, a1=405); k.box(-.55, .62, -.6, .55, .66, -.2, 'mt#8a6a4a', lm=0); k.box(-.4, 2.24, -.05, .4, 2.28, .05, 'shoplit', lm=0); sign(k, 'guard', -.5, 1.99, .5, 2.28, w, back=None, th=.005, lm=30); k.solid((-w, 0, -w), (w, 2.4, w))
    put(k, lambda: parasol(k, 2.35, 1.35, 'cl#4a6ab0'), -.2, .16, -6.9); [put(k, lambda: stool(k, c), x, .17, z) for x, z, c in ((-.9, -6.6, 'pl#c8302a'), (.1, -6.3, 'pl#2a5a9a'), (-.3, -7.5, 'pl#2a5a9a'))]
    with k.at(-1.2, 0, -3.95): k.cyl((0, 0, 0), (0, 2.5, 0), .03, 'pl#d8d4c8', n=8); [k.cyl((0, y, 0), (0, y + .25, 0), .032, 'pl#c8302a', n=8) for y in np.arange(.2, 2.3, .5)]; put(k, lambda: (sign(k, 'stop', -.3, 0, .3, .6, .02, back=None, th=.02, lm=24), k.box(-.3, 0, .0, .3, .6, .03, 'me#9a9ea0', lm=0)), 0, 2.2, 0, ry=-100)
    k.box(-.15, .0, 3.8, .15, 2.1, 9.4, 'stucco#c2bcae', lm=8); k.solid((-.2, 0, 3.7), (.2, 2.5, 9.4)); [bush(k, -.8, z, -.15, z + 2.2, .05, 1.3, 60, 'broad', .8, 90 + int(z)) for z in (4.2, 6.6)]
def eastend(k):
    """the side of the last house on the east hand, that looks on the court: small windows, air conditioners, pipes, cages"""
    with on(k, (3.56, HW), (3.56, HW + 11.)):
        m = 'stucco#cfc6b2'; H = [(x, y, x + 1.0, y + 1.25) for y in (4.6, 7.9, 11.2, 14.2) for x in (1.4, 7.6)]; wall(k, 0, 11., 0, 16.4, m, H, lm=7); g = R(66)
        for i, q in enumerate(H): win(k, *q, (1, 9, 10, 3)[i % 4], .12, hood=.35, lit=i in (1, 4, 5), rev=m); i % 3 == 0 and balcony(k, q[0] - .15, q[2] + .15, q[1] - .1, .5, 'cage', 'pl#a8a294', 2, 0, 660 + i)
        [put(k, lambda: acbox(k), x, y, .02) for x, y in ((3.2, 4.4), (6.4, 7.8), (3.2, 11.0), (9.6, 8.2))]; [k.cyl((x, 0, .07), (x, 16.2, .07), .05, 'pl#b9b4a6', n=6) for x in (.4, 5.4)]; k.box(4.9, 6.6, .02, 5.15, 9.9, .04, 'mt#8a8474', lm=0)
def lamps_(k):
    for x, z in ((11.8, HW), (25.6, HW), (38.4, HW)): k.tube([(x, 5.3, z - .05), (x, 5.75, z - .5), (x, 5.8, z - 1.05)], .022, 'me#8a8e90', n=6); k.box(x - .10, 5.72, z - 1.35, x + .10, 5.83, z - .90, 'pl#d8dcda', lm=0); k.box(x - .07, 5.70, z - 1.32, x + .07, 5.722, z - .95, 'street_', lm=0); k.lamp('street', 0, (x, 5.55, z - 1.13), r=.08)
def lane(k):
    G = .037; A = front(HW + .2) + 2.2; B = front(-HW - .2) + 2.2
    poly(k, [(-.4, -HW - .05), (-.4, HW + .05), (front(HW), HW + .05), (front(9) + .05, 9.), (front(9) + 2.4, 9.), (front(-9) + 2.4, -9.), (front(-9) + .05, -9.), (front(-HW), -HW - .05)], 'lanecon', G, True, 7)
    for z in (HW - .22, -HW + .22): k.box(1.0, G, z - .15, front(z) - .2, G + .012, z + .15, 'concst#a8a49a', lm=6, skip='y')
    for z0, z1 in ((HW + 1.2, 16.5), (-17.5, -HW - 1.2)): poly(k, [(front(z0), z0), (front(z1), z1), (front(z1) + 3.4, z1), (front(z0) + 3.4, z0)], 'yardpave' if 0 else 'paving', .14, True, 8); a, b = np.array([front(z0) + 3.4, z0]), np.array([front(z1) + 3.4, z1]); m = (a + b) / 2; L = np.hypot(*(b - a)); k.quad((a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], .14, b[1]), (a[0], .14, a[1]), 'kerbst', lm=0, two=True)
    corner(k); eastend(k); [rowhouse(k, 'W', *r) for r in W_]; [rowhouse(k, 'E', *r) for r in E_R]; rowhouse(k, 'E', 31.6, 34.7, 10, (3.5, 'roller', 'keys'), ((3.3, 'balc-cage'), (3.3, 'win1')), '#d8c8a4', '#b89a6a', 'flat', 58); lastgreen(k); gate(k); props(k); wires(k); lamps_(k)
def ngo():
    k = Kit(lm=10, small=.05)
    with k.at(FC[0], G0, FC[1], ry=RY):
        with k.at(GATE[0], 0, GATE[1], ry=LRY): lane(k)
    return k
if __name__ == '__main__': m = ngo().done(); print(len(m['T']), 'triangles', len(m['solids']), 'solids'); from ngmats import M; print({n for n in m['mats'] if n not in M and n.split('#')[0] not in M})
