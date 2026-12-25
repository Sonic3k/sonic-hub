"""a street's houses, each a line of numbers: how wide, how many floors, what is on each. On the front's own plane: x to the right for who looks at it, y up, z out to the street"""
from common import *
WOOD = 'mt#6a3a26'
def goods(k, x0, y0, x1, y1, z, g, pal=None, rows=4, d=.22, mat='shelf'):
    """shelves with things for sale on them, against a back wall at z: a picture on their front, a few real things before it"""
    w, h = x1 - x0, y1 - y0; u, v = g.integers(0, 5) * .4 / 2., 0; T = dict(shelf=(2., 2.), books=(1., 1.), parts=(2., 2.), clothes=(2., 1.), packs=(1.2, 1.2))[mat]
    n = max(1, round(h / .4)); s = h / (n * .4) if mat == 'shelf' else 1; o = g.random()
    k.quad((x0, y0, z + d), (x1, y0, z + d), (x1, y1, z + d), (x0, y1, z + d), mat, [[o, 0], [o + w / T[0], 0], [o + w / T[0], h / T[1] / s], [o, h / T[1] / s]], lm=7); k.box(x0 - .02, y0 - .03, z, x1 + .02, y1 + .03, z + d - .01, 'mt#8a7e6c', skip='zy', lm=0)
def snackwall(k, x0, x1, y0, y1, z, g, n=2):
    """packets hung in strings before a door, a few sheets one before another"""
    w = (x1 - x0) / n
    for i in range(n): a = x0 + i * w + g.uniform(0, .05); b = a + w * g.uniform(.86, 1.05); z_ = z + .05 * (i % 2); o, q = g.random(2); k.quad((a, y0 + g.uniform(0, .15), z_), (b, y0 + g.uniform(0, .15), z_), (b, y1, z_), (a, y1, z_), 'packs', [[o, q], [o + w / 1.2, q], [o + w / 1.2, q + (y1 - y0) / 1.2], [o, q + (y1 - y0) / 1.2]], lm=8)
def inside(k, x0, x1, y1, d, g, col='stucco#cfe0c8', floor='whitetile#d8d2c4', what='goods', lampn='shop'):
    """a shop's room behind an opening, open to the street"""
    y0 = .16; k.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, -d), (x0, y0, -d), floor, lm=6); k.quad((x0, y1, -d), (x1, y1, -d), (x1, y1, 0), (x0, y1, 0), 'stucco#e8e8e2', lm=3); k.panel((x0, y0, -d), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, col, lm=5); k.panel((x0, y0, 0), (0, 0, -1), (0, 1, 0), d, y1 - y0, col, lm=5); k.panel((x1, y0, -d), (0, 0, 1), (0, 1, 0), d, y1 - y0, col, lm=5); k.quad((x0, 0, .0), (x1, 0, .0), (x1, y0, .0), (x0, y0, .0), 'concrete#a8a49a', lm=4); w = x1 - x0
    k.box(x0 + w * .3, y1 - .10, -d * .45 - .03, x0 + w * .7, y1 - .05, -d * .45 + .03, 'lit', lm=0); k.lamp(lampn, 2, (x0 + w * .5, y1 - .12, -d * .45), (w * .2, 0, 0), (0, 0, 0), .02, 0)
    if what == 'goods':
        goods(k, x0 + .1, y0 + .3, x1 - .1, min(y1 - .3, 2.3), -d + .02, g)
        with k.at(x0 + .02, 0, -.25, ry=90): goods(k, .1, y0 + .3, min(d - .7, 1.8), 1.9, .0, g, rows=3)
        k.box(x0 + w * .35, y0, -.95, x1 - .15, y0 + .85, -.47, 'gl#a8b8ba', lm=6); goods(k, x0 + w * .37, y0 + .06, x1 - .17, y0 + .80, -.67, g); k.box(x0 + w * .33, y0 + .85, -.98, x1 - .13, y0 + .89, -.42, 'pl#d8d4c8', lm=0)
    elif what == 'cloth':
        goods(k, x0 + .1, .9, x1 - .1, 1.9, -d + .3, g, mat='clothes'); goods(k, x0 + .1, 2., x1 - .1, min(y1 - .15, 3.), -d + .02, g, mat='clothes') if y1 > 2.5 else None
        with k.at(x0 + .02, 0, -.25, ry=90): goods(k, .1, .9, d - .7, 1.9, .1, g, mat='clothes')
        k.cyl((x0 + .3, 1.62, -.7), (x1 - .3, 1.62, -.7), .015, 'me#a0a2a4', n=5); [k.box(x, 1.62 - g.uniform(.6, 1.0), -.9, x + .05, 1.60, -.5, 'cl#' + g.choice(['3a3a48', '8a2a3a', 'c8c0b0', '2a4a6a', 'b07a3a', '5a6a4a', 'd8a0a8']), lm=0) for x in np.arange(x0 + .35, x0 + w * .55, .09)]
    elif what == 'books':
        goods(k, x0 + .05, y0 + .3, x1 - .05, 2.3, -d + .02, g, mat='books')
        with k.at(x0 + .02, 0, -.2, ry=90): goods(k, .1, y0 + .3, d - .5, 2.3, .0, g, mat='books')
    elif what == 'eat':
        for i in range(max(1, int(w / 1.2))):
            with k.at(x0 + .6 + i * 1.15, y0, -1.1 - .5 * (i % 2)): table(k, .7, .55, .55, 'pl#c8c4ba'); [stool_at(k, a, b) for a, b in ((-.5, 0), (.5, .1), (0, .5))]
    elif what == 'bikes':
        with k.at(x0 + w * .5, y0, -1.5, ry=80): moto(k, '#7a1c22', 'wave')
        goods(k, x0 + .1, y0 + .1, x1 - .1, 2.1, -d + .02, g, mat='parts')
def stool_at(k, x, z, col='#2a5fb0'):
    with k.at(x, 0, z): stool(k, col)
def ground(k, W, h, kind, g, col, trim, SG=None, sign=None, x0=None, x1=None, y1=None, **q):
    """the ground floor's front; an opening from x0 to x1 up to y1"""
    x0 = .22 if x0 is None else x0; x1 = W - .22 if x1 is None else x1; y1 = min(h - .55, 2.75) if y1 is None else y1; d = .18
    k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, h, q.get('wallmat') or col, [(x0, 0, x1, y1)], lm=10); [skin(k, [(x, 0, 0), (x, 0, -d), (x, y1, -d), (x, y1, 0)], None, (x + s * 9, 1, 0), trim, 4) for x, s in ((x0, 1), (x1, -1))]; skin(k, [(x0, y1, 0), (x1, y1, 0), (x1, y1, -d), (x0, y1, -d)], None, (x0, -9, 0), trim, 4)
    if kind == 'roll': roll(k, x0, 0, x1, y1 - .24, -.10, q.get('c', '#c4c8c6')); 
    elif kind == 'xep': xepgate(k, x0, 0, x1, y1, -.10)
    elif kind in ('goods', 'cloth', 'eat', 'bikes', 'empty', 'books'):
        with k.at(0, 0, -d): inside(k, x0, x1, y1, q.get('deep', 3.6), g, q.get('in_', 'stucco#dfe4d2'), what=kind)
        roll(k, x0, y1 - .16, x1, y1 - .02, -.08, '#b8bcba', box=0); 
    elif kind == 'glass':
        k.quad((x0, .12, -.10), (x1, .12, -.10), (x1, y1, -.10), (x0, y1, -.10), 'gl#2c3a40', lm=8); frame(k, x0, .02, x1, y1, -.06, .06, q.get('fr', 'pl#c8cacb')); n = max(2, int(round((x1 - x0) / .95))); [k.box(x0 + (x1 - x0) * i / n - .025, .05, -.10, x0 + (x1 - x0) * i / n + .025, y1, -.06, q.get('fr', 'pl#c8cacb'), lm=0) for i in range(1, n)]; k.box(x0, 2.15, -.10, x1, 2.2, -.06, q.get('fr', 'pl#c8cacb'), lm=0)
    elif kind == 'door':
        n = q.get('n', 4 if x1 - x0 > 1.7 else 2); dc = q.get('dc', WOOD); th = y1 - 2.35; w = (x1 - x0) / n; k.quad((x0, 0, -.14), (x1, 0, -.14), (x1, y1, -.14), (x0, y1, -.14), 'mt#141210', lm=0)
        for i in range(n):
            with k.at(x0 + i * w + .01, .03, -.09): leaf(k, w - .02, min(2.3, y1 - .06), dc, panels=3, glass=q.get('glass', 0), lm=8)
        if th > .25: [k.cyl((x, 2.4, -.08), (x, y1, -.08), .008, 'mt#2a3a34', n=4, caps=False) for x in np.arange(x0 + .1, x1, .13)]; k.box(x0, 2.33, -.12, x1, 2.39, -.05, dc, lm=0)
def lintels(k, x0, x1, y0, y1, c, t=.07, out=.04): k.box(x0 - t, y1, 0, x1 + t, y1 + t, out, c, lm=6); k.box(x0 - t, y0 - t, 0, x1 + t, y0, out + .03, c, lm=6); k.box(x0 - t, y0, 0, x0, y1, out, c, lm=0); k.box(x1, y0, 0, x1 + t, y1, out, c, lm=0)
def floor_(k, W, y, h, sp, g, col, trim):
    """one upper floor. sp: k = what is on it: win, shut (closed shutters), wide (one glazed band), balc (a balcony before a door and a window), loggia, cage (a balcony behind iron bars), net (one behind a green screen), blank"""
    kd = sp.get('k', 'win'); out = sp.get('out', .95 if kd in ('balc', 'cage', 'net') else 0); dc = sp.get('dc', WOOD); gr = sp.get('gr'); H = []; op = []
    if kd in ('win', 'shut'):
        n = sp.get('n') or max(1, int(round(W / 2.4))); w = sp.get('w', min(1.3, W / n * .62)); a, b = y + sp.get('sill', .9), y + sp.get('top', 2.45); H = [((i + .5) * W / n - w / 2, a, (i + .5) * W / n + w / 2, b) for i in range(n)]; op = ['shut' if kd == 'shut' or g.random() < sp.get('close', .25) else 'win' for _ in H]
    elif kd == 'wide': H = [(.25, y + .85, W - .25, y + 2.5)]; op = ['wide']
    elif kd in ('balc', 'cage', 'net', 'loggia'):
        dw = min(1.3, W * .34); H = [(W * .30 - dw / 2, y, W * .30 + dw / 2, y + 2.35)] + ([(W * .74 - .5, y + .9, W * .74 + .5, y + 2.35)] if W > 2.7 else []); op = ['door', 'win'][:len(H)]
    zb = -1.15 if kd == 'loggia' else 0
    if zb: k.quad((0, y, 0), (W, y, 0), (W, y, zb), (0, y, zb), 'whitetile#c9b8a8', lm=5); [skin(k, [(x, y, 0), (x, y, zb), (x, y + h, zb), (x, y + h, 0)], None, (x + s * 9, y, 0), col, 5) for x, s in ((.0, 1), (W, -1))]; k.quad((0, y + h - .01, zb), (W, y + h - .01, zb), (W, y + h - .01, 0), (0, y + h - .01, 0), 'stucco#e6e2d8', lm=4); k.box(0, y + h - .32, -.14, W, y + h, .0, trim, lm=6, skip='Y')
    k.panel((0, y, zb), (1, 0, 0), (0, 1, 0), W, h, col, [(a, b - y, c, d - y) for a, b, c, d in H], lm=9)
    with k.at(0, 0, zb):
        for (a, b, c, d), o in zip(H, op):
            for x, s in ((a, 1), (c, -1)): skin(k, [(x, b, 0), (x, b, -.14), (x, d, -.14), (x, d, 0)], None, (x + 9 * s, b, 0), col, 3)
            skin(k, [(a, d, 0), (c, d, 0), (c, d, -.14), (a, d, -.14)], None, (a, b - 9, 0), col, 3); 
            if o in ('win', 'wide'):
                k.quad((a, b, 0), (c, b, 0), (c, b, -.14), (a, b, -.14), trim, lm=3); window(k, a, b, c, d, z=-.11, n=2 if o == 'win' else max(3, int((c - a) / .8)), rows=1 if o == 'win' else 2, mat=sp.get('fr', 'pl#dcdeda'), glass=g.choice(['gl#2a3236', 'gl#39464c', 'gl#22282a']), grille=gr); 
            elif o == 'shut': 
                for i in range(2):
                    with k.at(a + .01 + i * (c - a) / 2, b + .01, -.05): leaf(k, (c - a) / 2 - .02, d - b - .02, dc, panels=3, lm=8)
                k.quad((a, b, -.10), (c, b, -.10), (c, d, -.10), (a, d, -.10), 'mt#141210', lm=0)
            else:
                for i in range(2):
                    with k.at(a + .01 + i * (c - a) / 2, b + .02, -.07): leaf(k, (c - a) / 2 - .02, d - b - .03, dc, panels=3, glass=2 if sp.get('gd') else 0, lm=8)
                k.quad((a, b, -.12), (c, b, -.12), (c, d, -.12), (a, d, -.12), 'mt#141210', lm=0)
            if sp.get('fr2', trim != col) and o != 'door' and o != 'wide': lintels(k, a, c, b, d, trim)
    if out:
        t = .14; r = sp.get('rail', 'bars'); m = sp.get('rm', 'mt#3a4440'); X0, X1 = sp.get('x0', .06), sp.get('x1', W - .06); k.box(X0, y - t, 0, X1, y, out, sp.get('slab', trim), lm=8, skip='z'); k.box(X0 - .03, y - .05, 0, X1 + .03, y + .02, out + .04, trim, lm=0, skip='z') if sp.get('lip', True) else None; q = out - .05
        if r == 'solid': [k.box(*b_, sp.get('sc', col), lm=9, skip='y') for b_ in ((X0, y, q - .10, X1, y + .92, q), (X0, y, .0, X0 + .10, y + .92, q - .1), (X1 - .10, y, .0, X1, y + .92, q - .1))]
        elif r == 'balus': balus(k, (X0, q), (X1, q), y, .85, trim, n_=6); [balus(k, (x, 0), (x, q), y, .85, trim, n_=6) for x in (X0 + .08, X1 - .08)] if out > .7 else None
        else: bars(k, (X0 + .03, q), (X1 - .03, q), y + .02, y + .95, .12, m); [bars(k, (x, .02), (x, q), y + .02, y + .95, .14, m) for x in (X0 + .03, X1 - .03)]
        if kd == 'cage': [k.cyl((x, y + .95, q), (x, y + h - .25, q), .008, m, n=4, caps=False) for x in np.arange(X0 + .05, X1, .14)]; [k.box(X0, y_ - .012, q - .012, X1, y_ + .012, q + .012, m, lm=0) for y_ in np.linspace(y + 1.25, y + h - .25, 5)]; [[k.cyl((x, y_, 0), (x, y_, q), .008, m, n=4, caps=False) for y_ in np.linspace(y + 1.25, y + h - .25, 5)] for x in (X0, X1)]; slope(k, [(X0 - .05, y + h - .25, out + .12), (X1 + .05, y + h - .25, out + .12), (X1 + .05, y + h - .02, 0), (X0 - .05, y + h - .02, 0)], 'tin#5a8a78')
        if kd == 'net': c = sp.get('nc', '#3f7a5e'); k.quad((X0, y + .3, out + .02), (X1, y + .3, out + .02), (X1, y + h - .1, out + .02), (X0, y + h - .1, out + .02), 'bamboo' + c, lm=8); k.quad((X1, y + .3, out + .01), (X0, y + .3, out + .01), (X0, y + h - .1, out + .01), (X1, y + h - .1, out + .01), 'bamboo' + c, lm=6)
        if sp.get('pots'): [k.at(0) for _ in ()]; [pot_plant(k, x, y + .02, q - .16, g) for x in np.arange(X0 + .3, X1 - .2, .55)]
        if sp.get('wash'): k.cyl((X0, y + 2.1, out * .6), (X1, y + 2.1, out * .6), .008, 'mt#4a4a48', n=4); [k.box(x, y + 2.1 - g.uniform(.5, .85), out * .6 - .01, x + g.uniform(.25, .45), y + 2.08, out * .6 + .01, 'cl#' + g.choice(['c9403a', 'e8e6e0', '3a5a8a', 'd8b8c8', '6a7a5a', 'e0c23a']), lm=0) for x in np.arange(X0 + .2, X1 - .4, .48)]
    if sp.get('ac'):
        with k.at(W * sp.get('acx', .82), y + sp.get('acy', .15), zb): acbox(k)
def pot_plant(k, x, y, z, g):
    with k.at(x, y, z): pot(k, .13, .2, g.choice(['pl#a85a3a', 'pl#d8d4cc', 'pl#3a5a7a']))
    P = np.array([[x, y + .2, z]]) + g.normal(0, 1, (12, 3)) * [.13, .12, .10] + [0, .16, 0]; cards(k, P, np.tile([0, .7, .5], (12, 1)), .28, 'broad', g, '#a8c08a')
def tube(k, W, D, fl, col='#e6d9b8', trim='#f0ece0', gk='roll', h0=3.6, h=3.3, ups=None, par=.9, top='tin', seed=1, sides=True, SG=None, sign=None, sy=None, sh=None, sw=None, awn=None, wall=None, gq=None, tcol=None, tank_=True, base=None, sout=.12, sx=0):
    """a tube house, x 0…W, its front at z 0, D deep behind it. fl floors in all; ups: what each upper floor is (the last again for the rest)"""
    g = np.random.default_rng(seed * 7919 + 13); c = (wall or 'stucco') + col; t = 'stucco' + trim; ups = ups or [dict(k='win')]; gq = gq or {}; H = h0 + (fl - 1) * h
    ground(k, W, h0, gk, g, c, t, **gq)
    if base: k.box(0, 0, 0, W, .5, .03, base, lm=8, skip='yz') if gk == 'none' else None
    for i in range(fl - 1): floor_(k, W, h0 + i * h, h, ups[min(i, len(ups) - 1)], g, c, t)
    sc = tcol or g.choice(['concrete#b8b2a6', 'greywash#d8d0c0', 'oldcement#c9c2b4', 'stucco#cfc8ba'])
    if sides: [skin(k, [(x, 0, 0), (x, 0, -D), (x, H + par, -D), (x, H + par, 0)], None, (x + s * 9, 3, -3), sc, 5) for x, s in ((0, -1), (W, 1))]
    skin(k, [(0, 0, -D), (W, 0, -D), (W, H, -D), (0, H, -D)], None, (0, 3, -D - 9), sc, 3)
    if par: k.box(0, H, -.12, W, H + par, 0, c, lm=8, skip='y'); k.box(-.03, H + par - .08, -.14, W + .03, H + par, .05, t, lm=0); k.box(-.02, H - .10, 0, W + .02, H + .04, .10, t, lm=6, skip='z')
    if top == 'tin' or top == 'both':                                         # a sheet on posts over the roof terrace
        rc = g.choice(['tin#a84a3c', 'tin#a84a3c', 'tin#b0584a', 'tin#5a8a78', 'tin#7a96a8']); a = .4 if g.random() < .5 else D * .35; k.quad((0, H, 0), (W, H, 0), (W, H, -D), (0, H, -D), 'concrete#a8a49a', lm=3); slope(k, [(-.1, H + 2.3, -a + .3), (W + .1, H + 2.3, -a + .3), (W + .1, H + 2.9, -D + .2), (-.1, H + 2.9, -D + .2)], rc, 5); [k.box(x, H, z - .04, x + .08, H + 2.4, z + .04, 'me#8a8c8e', lm=0) for x in (.05, W - .13) for z in (-a, -D + .5)]
        if g.random() < .55: k.box(.0, H, -D, W, H + 2.4, -D * .55, 'stucco#d8d2c4', lm=4, skip='y')
    elif top == 'pitch': gable(k, 0, -D, W, 0, H, W * .33, 'scales', along='z', over=.25, wall=c, lm=5)
    else: k.quad((0, H, 0), (W, H, 0), (W, H, -D), (0, H, -D), 'concrete#a8a49a', lm=3)
    if tank_ and top != 'pitch' and g.random() < .7:
        with k.at(W * .5, H + (0 if top == 'flat' else 2.9), -D * .7, ry=90 * (g.random() < .5)): tank(k, .45, 1.3, .3)
    if sign and SG:
        for j, s in enumerate(sign if isinstance(sign, (list, tuple)) else [sign]):
            w, hh = SG.size(s); w_ = sw or min(w, W - .1); y = (sy if sy is not None else h0 - .52 - hh * .5) + (0 if j == 0 else SG.size(sign[0])[1] + .05); SG.put(k, s, (W - w_) / 2 + sx, y, sout, w=w_, h=sh, lm=14, thick=sout - .01, side='mt#6a6c6a')
    if awn: a = dict(y=2.85, out=1.3, drop=.45, mat='awn'); a.update(awn); awning(k, .1, W - .1, a['y'], a['out'], a['drop'], a['mat'], z=.03)
    return H
