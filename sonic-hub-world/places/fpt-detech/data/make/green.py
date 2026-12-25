"""What grows in the school's pots and beds: each leaf a small bent sheet of its own."""
from parts import *
def leaves(k, items, mat, nu=6, shape='oval', fold=.18):
    """items: (base, along, up, length, width, droop) each a leaf: it leaves its base along `along`, its face to `up`, and hangs by droop"""
    t = np.linspace(0, 1, nu + 1); prof = {'oval': np.sin(np.pi * np.clip(t, .015, .985) ** .8) ** .75, 'strap': np.minimum(1, np.minimum(t * 5 + .25, (1 - t) * 2.2 + .02)), 'drop': np.sin(np.pi * np.clip(t, .02, .98) ** 1.0) ** .6, 'lance': np.sin(np.pi * np.clip(t, .012, .996) ** .70) ** .95}[shape]; P_, N_, U_, T_ = [], [], [], []; q = 0
    tri = np.array([t_ for j in range(nu) for i in range(2) for t_ in ([3 * j + i, 3 * j + i + 3, 3 * j + i + 4], [3 * j + i, 3 * j + i + 4, 3 * j + i + 1])])
    for b, a, u, L, W, dr in items:
        a = nrm(a); s = nrm(np.cross(a, u)); n = np.cross(s, a); c = np.asarray(b, float) + a * (L * t)[:, None] * np.cos(np.minimum(dr * t, 1.3))[:, None] - n * 0 + np.array([0, -1, 0]) * (L * t * np.sin(np.minimum(dr * t, 1.4)))[:, None]; tg = nrm(np.gradient(c, axis=0)); nn = nrm(np.cross(np.tile(s, (nu + 1, 1)), tg)); w = (W / 2 * prof)[:, None]
        G = np.stack([c - s * w + nn * w * fold, c, c + s * w + nn * w * fold], 1); Nl = nrm(nn + s * fold * .8), nn, nrm(nn - s * fold * .8); P_.append(G.reshape(-1, 3)); N_.append(np.stack(Nl, 1).reshape(-1, 3)); U_.append(np.stack([np.repeat(t, 3) * .98 + .01, np.tile([.02, .5, .98], nu + 1)], 1)); T_.append(tri + q); q += 3 * (nu + 1)
    k.add(np.concatenate(P_), np.concatenate(N_), np.concatenate(U_), np.concatenate(T_), mat, lm=0)
def pot(k, r=.17, h=.30, mat='potw', style='urn', soil=True):
    """a white pot turned with a foot, its middle on x, z 0; gives back where the soil lies"""
    pr = dict(urn=[(r * .62, 0), (r * .66, h * .05), (r * .42, h * .16), (r * .44, h * .26), (r * .78, h * .42), (r * .98, h * .66), (r * .86, h * .82), (r * .92, h * .92), (r * 1.04, h * .96), (r * 1.02, h), (r * .88, h), (r * .82, h * .9)], tall=[(r * .72, 0), (r * .74, h * .02), (r * .92, h * .9), (r, h * .92), (r, h), (r * .88, h), (r * .84, h * .93)], bowl=[(r * .5, 0), (r * .55, h * .04), (r * .4, h * .2), (r * .36, h * .45), (r * .5, h * .55), (r * .95, h * .78), (r * 1.05, h * .94), (r * 1.08, h), (r * .95, h), (r * .88, h * .9)], clay=[(r * .7, 0), (r * .96, h * .84), (r * 1.06, h * .85), (r * 1.06, h), (r * .92, h), (r * .88, h * .9)])[style]
    k.lathe(pr, mat, 26); y = pr[-1][1]; soil and k.disc(pr[-1][0] + .004, y, 'soil', 18); return y
def dieffenbachia(k, y=.27, seed=1, s=1., n=20):
    """leaves of yellow and green, big and broad, from a few canes: the old ones low, dark and hanging, the young ones up and pale, long points on them all"""
    g = R(seed); it = [[], []]
    for c in range(4):
        a0 = c * 1.6 + g.uniform(0, 1); top = np.array([math.cos(a0) * .07, y + s * g.uniform(.20, .30), math.sin(a0) * .07]); b = np.array([math.cos(a0) * .035, y - .02, math.sin(a0) * .035]); k.tube([b, (b + top) / 2 + g.normal(0, .008, 3), top], .010 * s, 'mt#4f7a35', n=6, caps=False); m = max(3, round(n / 4))
        for i in range(m):
            t = (i + .5) / m; a = a0 + i * 2.4 + g.normal(0, .25); el = -.05 + 1.42 * t ** .85 + g.normal(0, .07); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); p = b + (top - b) * (.25 + .75 * t); st = s * g.uniform(.09, .15); up = nrm(np.array([-math.cos(a) * math.sin(el), math.cos(el), -math.sin(a) * math.sin(el)]) + [0, .15, 0])
            q = p + nrm(d + [0, .55, 0]) * st; k.tube([p, (p + q) / 2 + np.array([0, .012, 0]), q], .0042 * s, 'mt#6f9a48', n=4, caps=False); L = s * g.uniform(.22, .31) * (1 if t < .8 else .95); it[t < .5].append((q, d, up, L, L * g.uniform(.40, .47), g.uniform(.5, 1.1) * (1.15 - .95 * t)))
    leaves(k, it[0], 'dieff', 7, 'lance', .20); leaves(k, it[1], 'dieffb', 7, 'lance', .16)
def dracaena(k, H=1.75, heads=3, seed=1, s=1., lean=.12, droop=1.):
    """a corn plant grown to a small tree: grey stems, tufts of long arching leaves"""
    g = R(seed); it = []
    for c in range(heads):
        a = c * 2 * np.pi / heads + g.uniform(-.3, .3); h = H * (1.0, .84, .68, .9)[c % 4] * g.uniform(.97, 1.03); top = np.array([math.cos(a) * lean * (1 + c * .5), h, math.sin(a) * lean * (1 + c * .4)]); r = .038 * s; pts = [np.array([math.cos(a) * .06, 0, math.sin(a) * .06])]; [pts.append(pts[0] + (top - pts[0]) * t + g.normal(0, .012, 3)) for t in (.3, .6, .85)]; pts.append(top); k.tube(pts, [r * 1.15, r, r * .95, r * .9, r * .8], 'trunk', n=9, caps=False); n = 60
        for i in range(n): t = i / n; b = i * 2.4 + g.normal(0, .15); el = -.35 + 1.75 * t ** 1.1 + g.normal(0, .08); d = np.array([math.cos(b) * math.cos(el), math.sin(el), math.sin(b) * math.cos(el)]); p = top + np.array([0, -.30 + .42 * t, 0]) * s; up = nrm(np.array([-math.cos(b) * math.sin(el), math.cos(el), -math.sin(b) * math.sin(el)])); it.append((p, d, up, s * g.uniform(.44, .62) * (1 - .25 * t), s * g.uniform(.062, .082), droop * g.uniform(.9, 1.7) * (1.15 - .6 * t)))
    leaves(k, it, 'dracaena', 7, 'strap', .22)
def stump(k, h=1.2, r=.075, seed=1, s=1., up=.62):
    """an old thick stem, sawn once and grown on: heads close together one above another, leaves standing out like a brush, more than a metre of them (28 April 2009)"""
    g = R(seed); it = []; pts = [np.array([.05, 0, .0])] + [np.array([.05 * (1 - t) + g.normal(0, .016), h * t, g.normal(0, .016)]) for t in (.22, .45, .7, .9, 1)]; k.tube(pts, [r * 1.22, r * .96, r * 1.05, r * .92, r * 1.10, r * .75], 'trunk', n=14, caps=False)
    with k.at(*(pts[-2] + [r * .9, -.02, 0])): k.tube([(-.03, -.05, 0), (.03, .02, .01), (.05, .10, .01)], [.034, .030, .026], 'trunk', n=9)
    for c, (o, hh) in enumerate(((.17, .06), (.18, .20), (.14, .36), (.12, .50), (.04, .62))):
        a = c * 2.3 + .5; b0 = pts[-1] - [0, .06, 0]; top = b0 + np.array([math.cos(a) * o, up * hh * 1.15 + .10, math.sin(a) * o]); k.tube([b0, (b0 + top) / 2 + np.array([math.cos(a) * .03, 0, math.sin(a) * .03]), top], [.036, .03, .024], 'trunk', n=8, caps=False); n = 54
        for i in range(n): t = i / n; b = i * 2.4 + g.normal(0, .15); el = -.42 + (1.55 if c < 4 else 1.85) * t + g.normal(0, .08); d = np.array([math.cos(b) * math.cos(el), math.sin(el), math.sin(b) * math.cos(el)]); p = top + np.array([0, -.16 + .28 * t, 0]) * s; u = nrm(np.array([-math.cos(b) * math.sin(el), math.cos(el), -math.sin(b) * math.sin(el)])); it.append((p, d, u, s * g.uniform(.42, .58) * (1 - .15 * t), s * g.uniform(.042, .056), g.uniform(.12, .62) * (1.15 - .5 * t)))
    leaves(k, it, 'dracaena', 6, 'strap', .24)
def marginata(k, H=1.1, seed=1, y=.3, tufts=2):
    """narrow leaves in a fountain on thin stems"""
    g = R(seed); it = []
    for c in range(tufts):
        h = H * (1 - .38 * c); top = np.array([g.normal(0, .03), y + h, g.normal(0, .03)]); k.tube([(g.normal(0, .02), y, g.normal(0, .02)), tuple(top * [.6, .55, .6] + [0, y * .45, 0]), tuple(top)], .013, 'trunk', n=7, caps=False)
        for i in range(44): t = i / 44; b = i * 2.4; el = -.1 + 1.45 * t; d = np.array([math.cos(b) * math.cos(el), math.sin(el), math.sin(b) * math.cos(el)]); up = nrm(np.array([-math.cos(b) * math.sin(el), math.cos(el), -math.sin(b) * math.sin(el)])); it.append((top + [0, .1 * t - .05, 0], d, up, g.uniform(.34, .50), .018, g.uniform(.9, 1.8)))
    leaves(k, it, 'dracaena#c4dcae', 6, 'strap', .25)
def taro(k, y=.4, seed=1):
    """leaves like shields, waved at their edges, on tall stalks; one or two dry and brown (13 February 2009)"""
    g = R(seed); it = {'zzleaf#dff0b0': [], 'dieffb': [], 'zzleaf#e08a4c': []}; ks = list(it)
    for i in range(11):
        a = i * 2.4 + g.normal(0, .2); el = g.uniform(.65, 1.35); h = g.uniform(.34, .62); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); b = np.array([math.cos(a) * .04, y - .02, math.sin(a) * .04]); q = b + d * h; k.tube([b, b + d * h * .5 + np.array([0, .03, 0]), q], .008, 'mt#6f9a48', n=6, caps=False); e = el - g.uniform(.2, .9); d2 = np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)]); up = nrm(np.array([-math.cos(a) * math.sin(e), math.cos(e), -math.sin(a) * math.sin(e)])); it[ks[2] if i in (2, 7) else ks[i % 2]].append((q - d2 * .05, d2, up, g.uniform(.30, .42), g.uniform(.20, .27), g.uniform(.2, .8)))
    [leaves(k, v, m, 9, 'lance', .22) for m, v in it.items() if v]
def zamia(k, seed=1, n=13, s=1., y=0):
    """arching stems with shining round leaflets in pairs, a few hanging over"""
    g = R(seed); it = []
    for i in range(n):
        a = i * 2.4 + g.normal(0, .4); L = s * g.uniform(.38, .74); out = g.uniform(.35, 1.25); P0 = np.array([math.cos(a) * g.uniform(.02, .11), y, math.sin(a) * g.uniform(.02, .11)]); d = np.array([math.cos(a), 0, math.sin(a)]); T = np.linspace(0, 1, 8); side = np.array([-d[2], 0, d[0]]) * g.normal(0, .06)
        pts = np.array([P0 + d * L * out * t ** 1.5 * .8 + side * t * t + np.array([0, L * (t - .34 * out * t ** 2.4), 0]) for t in T]); k.tube(pts, np.linspace(.012, .004, 8) * s, 'mt#3f6f3a', n=5, caps=False); m = g.integers(7, 10)
        for j in range(m):
            t = .20 + .78 * j / (m - 1); at = lambda q: np.array([np.interp(q, T, pts[:, x]) for x in range(3)]); q = at(t); tg = nrm(at(min(1, t + .05)) - at(t - .05)); sd = nrm(np.cross(tg, [0, 1, 0.01])); up = nrm(np.cross(sd, tg))
            for e in (1, -1):
                if g.random() < .07: continue
                it.append((q, nrm(sd * e * g.uniform(.65, 1.) + tg * g.uniform(.35, .75) + g.normal(0, .12, 3)), nrm(up + g.normal(0, .28, 3)), s * g.uniform(.085, .125) * (1 - .3 * abs(t - .5)), s * g.uniform(.046, .060), g.uniform(.2, .7)))
        it.append((pts[-1], nrm(pts[-1] - pts[-2]), np.array([0, 1., 0]), s * .085, s * .045, .3))
    leaves(k, it, 'zzleaf', 3, 'drop', .16)
def lowplants(k, x0, z0, x1, z1, y, seed=1, n=8, mats=('dieff', 'zzleaf', 'dieffb')):
    """small variegated things among the stones"""
    g = R(seed); it = {m: [] for m in mats}
    for i in range(n):
        x, z = g.uniform(x0, x1), g.uniform(z0, z1); m = mats[g.integers(len(mats))]
        for j in range(g.integers(6, 11)): a = j * 2.4 + g.uniform(0, 1); el = g.uniform(.3, 1.2); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); up = nrm(np.array([-math.cos(a) * math.sin(el), math.cos(el), -math.sin(a) * math.sin(el)])); L = g.uniform(.11, .20); it[m].append((np.array([x, y, z]) + d * .04, d, up, L, L * .5, g.uniform(.4, 1.1)))
    [leaves(k, v, m, 4, 'oval', .16) for m, v in it.items() if v]
def stones(k, x0, z0, x1, z1, y, n=10, seed=1, r=(.06, .13)):
    g = R(seed)
    for i in range(n):
        q = g.uniform(*r)
        with k.at(g.uniform(x0, x1), y + q * .22, g.uniform(z0, z1), ry=g.uniform(0, 180), rz=g.uniform(-15, 15), m=np.diag([1.35, .62, .95, 1.])): k.ball(0, 0, 0, q, 'boulder#%s' % ['fff4e0', 'e8dcc8', 'fbeed2', 'd8cdbd'][g.integers(4)], 12, 7)
def boulders(k, x, z, y, seed=1, n=7, r0=.26):
    """great smooth stones from a river leaning on one another round a stem"""
    g = R(seed); a0 = g.uniform(0, 6.28)
    for i in range(n):
        a = a0 + i * 2 * math.pi / n + g.normal(0, .12); q = g.uniform(.12, .19); rr = r0 + q * .5 + g.uniform(0, .05); st = i % 3 == 0
        with k.at(x + math.cos(a) * rr, y + q * (.62 if st else .42), z + math.sin(a) * rr, ry=-math.degrees(a) + g.uniform(-20, 20)):
            with k.at(rz=g.uniform(62, 80) if st else g.uniform(8, 34), m=np.diag([1.30, .74, .98, 1.])): k.ball(0, 0, 0, q, 'riverstone#%s' % ['ffffff', 'f0e2cc', 'fff4de', 'e4d4bc', 'f6e6cc'][g.integers(5)], 16, 10)
def lilies(k, y=0, seed=1, n=27, R_=.40, H_=.52):
    """a great bunch of white trumpets on leafy stems, spreading from the neck of the vase in the hall like a bowl (28 April 2009)"""
    g = R(seed); petals, lv = [], []
    for i in range(n + 7):
        bud = i >= n; t = (i + .5) / n if not bud else g.uniform(.72, 1.02); a = i * 2.4 + g.normal(0, .12); rr = R_ * math.sqrt(t) * (.86 if not bud else .98); hd = np.array([math.cos(a) * rr, y + H_ * (.93 - .30 * t * t) + g.normal(0, .028), math.sin(a) * rr]); foot = np.array([math.cos(a) * .035, y - .10, math.sin(a) * .035]); mid = np.array([hd[0] * .50, y + (hd[1] - y) * .52, hd[2] * .50])
        el = 1.05 - .95 * math.sqrt(min(t, 1)) + g.normal(0, .12); b_ = a + g.normal(0, .45); ax = nrm(np.array([math.cos(b_) * math.cos(el), math.sin(el), math.sin(b_) * math.cos(el)])); L = g.uniform(.135, .165); base_ = hd - ax * L * .45; k.tube([foot, mid, base_ - np.array([0, .02, 0]), base_], [.0055, .005, .0042, .005], 'mt#55803c', n=5, caps=False)
        for q in range(12): u = .18 + .72 * q / 11; p = foot + (mid - foot) * u * 2 if u < .5 else mid + (base_ - mid) * (u - .5) * 2; c = q * 2.4 + a; e = g.uniform(.1, .9); d = np.array([math.cos(c) * math.cos(e), math.sin(e), math.sin(c) * math.cos(e)]); lv.append((p, d, nrm(np.array([-math.cos(c) * math.sin(e), math.cos(e), -math.sin(c) * math.sin(e)])), g.uniform(.085, .145), g.uniform(.019, .026), g.uniform(.3, 1.3)))
        if bud: k.tube([tuple(base_), tuple(base_ + ax * L * .35), tuple(base_ + ax * L * .72), tuple(base_ + ax * L * 1.02)], [.007, .012, .0165, .004], 'mt#dce5b4', n=8, caps=False); continue
        e1 = nrm(np.cross(ax, [.3, 1, .2])); e2 = np.cross(ax, e1); wide = g.uniform(.80, 1.08)
        for j in range(6):                                                       # six petals: first a tube, then turned out, three over three
            b = j * math.pi / 3 + g.normal(0, .05); rd = e1 * math.cos(b) + e2 * math.sin(b); sd = np.cross(ax, rd); m = 7; G = np.zeros((m + 1, 3, 3))
            for q in range(m + 1): u = q / m; r0 = .006 + .017 * u + .062 * wide * max(0, u - .52) ** 1.55 * 2.9 + (.002 if j % 2 else 0); z = L * (u - .52 * max(0, u - .72) ** 1.5 * 2.2); w = (.006 + .019 * math.sin(math.pi * min(1, u * .82 + .10)) ** 1.1) * (1 if u < .8 else max(.05, 1 - ((u - .8) / .2) ** 2)); c = base_ + ax * z + rd * r0; G[q] = np.stack([c - sd * w - rd * w * .18, c, c + sd * w - rd * w * .18])
            petals.append(G)
        [k.tube([tuple(base_ + ax * L * .4), tuple(base_ + ax * L * .86 + (e1 * math.cos(v) + e2 * math.sin(v)) * .016)], .0012, 'mt#cfe0a0', n=3, caps=False) for v in np.arange(5) * 1.257]; [k.ball(*(base_ + ax * L * .86 + (e1 * math.cos(v) + e2 * math.sin(v)) * .016), .0038, 'pl#d9a83a', 5, 4) for v in np.arange(5) * 1.257]
    G = np.array(petals); m1 = G.shape[1]; n_ = len(G); du = np.gradient(G, axis=2); dv = np.gradient(G, axis=1); N = nrm(np.cross(du, dv)); tri = np.array([t_ for j in range(m1 - 1) for i in range(2) for t_ in ([3 * j + i, 3 * j + i + 1, 3 * j + i + 4], [3 * j + i, 3 * j + i + 4, 3 * j + i + 3])]); uv = np.stack([np.repeat(np.linspace(.01, .99, m1), 3), np.tile([.05, .5, .95], m1)], 1); k.add(G.reshape(-1, 3), N.reshape(-1, 3), np.tile(uv, (n_, 1)), (tri[None] + (np.arange(n_) * 3 * m1)[:, None, None]).reshape(-1, 3), 'petal', lm=0)
    leaves(k, lv, 'lilyleaf', 4, 'lance', .22)
def pedestal(k, h=.44):
    """a white column of glazed clay: scrolls and leaves round its head and its foot, a fluted shaft"""
    k.lathe([(.142, 0), (.142, .024), (.126, .034), (.118, .05), (.108, .10), (.090, .125), (.086, h - .135), (.092, h - .115), (.108, h - .06), (.118, h - .038), (.142, h - .028), (.142, h)], 'marblew', 32, sharp=(1, 10)); k.disc(.142, h, 'marblew', 32)
    [k.cyl((math.cos(a) * .087, .12, math.sin(a) * .087), (math.cos(a) * .085, h - .13, math.sin(a) * .085), .0055, 'marblew', n=6, caps=False) for a in np.arange(20) * 2 * math.pi / 20]
    for y, sg in ((h - .072, 1), (.066, -1)):
        for i in range(8):
            with k.at(0, y, 0, ry=i * 45):
                th = np.linspace(0, 4.4 * math.pi, 26); q = .030 * (1 - th / th[-1] * .80); m = 1 if i % 2 else -1; k.tube([(m * (float(r) * math.cos(t) - .006), sg * float(r) * math.sin(t), .129 + .004 * math.sin(t)) for t, r in zip(th, q)], .0062, 'marblew', n=6)
            with k.at(0, y - sg * .030, 0, ry=i * 45 + 22.5): k.sheet(lambda u, v: np.stack([(u - .5) * .052 * np.sin(math.pi * np.clip(v, .05, .97) ** .7), sg * (v - .3) * .075, .104 + .018 * np.sin(v * math.pi * .7) - .020 * (2 * u - 1) ** 2]), 4, 5, 'marblew', two=True, lm=0)
def bigvase(k, h=.36, s=.78):
    """a jar of pale celadon with blue flowers low round it"""
    pr = np.array([(.105, 0), (.108, .01), (.120, h * .06), (.150, h * .22), (.178, h * .45), (.186, h * .63), (.176, h * .78), (.148, h * .89), (.126, h * .94), (.124, h * .97), (.138, h), (.126, h), (.112, h * .95), (.02, h * .92)]) * [s, 1]; n = 36; a = np.linspace(0, 2 * np.pi, n + 1)[:-1]; d = np.gradient(pr, axis=0); fn = nrm(np.stack([d[:, 1], -d[:, 0]], 1)); P_ = np.stack([pr[:, :1] * np.cos(a), np.tile(pr[:, 1:], (1, n)), -pr[:, :1] * np.sin(a)], 2); N = np.stack([fn[:, :1] * np.cos(a), np.tile(fn[:, 1:], (1, n)), -fn[:, :1] * np.sin(a)], 2); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]; s = s / s[8]; U = np.stack([np.tile(np.linspace(0, 1, n + 1), (len(pr), 1)), np.tile(np.clip(s, 0, 1.2)[:, None], (1, n + 1))], 2); k.ring(P_, N, 'vasepaint', U=U, lm=0)
def flowers(k, y=0, seed=1, r=.24, h=.42, c=('e8c21e', 'd8322c', 'f2efe6', 'e2622a', 'f0d850', 'e58aa8', 'f6f2e8')):
    """a basket of mixed flowers, as one is given at an opening"""
    g = R(seed); k.lathe([(.10, y), (.14, y + .10), (.145, y + .11), (.12, y + .105)], 'pl#b98a4a', 18); it = []
    for i in range(70): t = (i + .5) / 70; a = i * 2.4; e = math.pi / 2 - t * 1.35; q = np.array([math.cos(a) * math.cos(e) * r, y + .10 + math.sin(e) * h * g.uniform(.86, 1.05), math.sin(a) * math.cos(e) * r]); k.ball(*q, g.uniform(.020, .038), 'pl#' + c[g.integers(len(c))], 7, 5)
    for i in range(60): a = g.uniform(0, 6.28); e = g.uniform(.1, 1.4); d = np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)]); it.append((np.array([0, y + .12, 0]) + d * [r * .7, h * .72, r * .7], d, nrm(np.array([-math.cos(a) * math.sin(e), math.cos(e), -math.sin(a) * math.sin(e)])), g.uniform(.10, .19), .034, .4))
    leaves(k, it, 'zzleaf', 3, 'oval', .15)
