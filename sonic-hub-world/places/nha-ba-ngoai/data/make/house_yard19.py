"""The corner of the yard opposite the doors as three photographs of the morning of 5 February 2019 have it: what stood and hung there, each in its place (house_make.greens says where), leaf by leaf of its own kind."""
from house_flowers import *
M.update(spiderleaf=dict(map='spiderleaf', color='#ffffff', tile=[1, 1], clamp=True, rough=.55, two=True, shade=True, thin=.4), pothosleaf=dict(map='pothosleaf', color='#ffffff', tile=[1, 1], clamp=True, rough=.42, two=True, shade=True, thin=.4), craggy=dict(map='craggy', color='#ddcdb8', tile=[.22, .22], rough=.97), wetrock=dict(map='craggy', color='#5a5550', tile=[.22, .22], rough=.35),
         troughside=dict(map='troughside', color='#d8c4ae', tile=[1, 1], rough=.92), redcarved=dict(map='pine', color='#b8643e', tile=[1.2, .6], rough=.32), cobalt=dict(map='cobalt', color='#ffffff', tile=[1, 1], rough=.18), cobaltrim=dict(map='cobaltrim', color='#ffffff', tile=[1, 1], rough=.18))
def heart(k, p, d, s, mat, face=(0, .3, 1.), uv=False):
    """a heart-shaped leaf from its stalk at p, pointing along d, folded a little on its midrib"""
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); w = nrm(np.cross(d, np.asarray(face, float))); n = np.cross(w, d); L = [(0, 0, 0), (-.13, .22, .02), (.05, .40, .05), (.32, .45, .06), (.62, .30, .04), (1.0, 0, -.10)]
    V = [p + s * (a * d) for a in (0, .32, .66)] + [p + s * (a * d + z * b * w + c * n) for z in (1, -1) for a, b, c in L[1:]]; U = [(.5, 0), (.5, .32), (.5, .66)] + [(.5 + z * b, max(a, 0)) for z in (1, -1) for a, b, c in L[1:]]
    T = [t for i0 in (3, 8) for t in ([0, i0, i0 + 1], [0, i0 + 1, 1], [1, i0 + 1, i0 + 2], [1, i0 + 2, i0 + 3], [1, i0 + 3, 2], [2, i0 + 3, i0 + 4])]; k.add(V, [n] * len(V), U if uv else np.zeros((len(V), 2)), T, mat, lm=0)
def vine(k, P, s, cs, g, every=2, r=.0016, stalk='6f8a40', wall=None):
    """a trailing stem along P with small hearts turned to the light"""
    S = cr(P, 5); S = np.array(S); 
    if wall is not None: S[:, 2] = np.maximum(S[:, 2], wall)
    k.tube([tuple(q) for q in S], r, 'mt#' + stalk, n=3, caps=False)
    for j in range(1, len(S), every): z = 1 if (j // every) % 2 else -1; heart(k, S[j], (z * g.uniform(.3, 1.), g.uniform(-.9, .35), g.uniform(.25, .9)), s * g.uniform(.72, 1.2), 'leafy#' + cs[int(g.integers(len(cs)))])
def wires(k, y0, r, top): [k.tube([(math.cos(a) * r, y0, math.sin(a) * r), (0, top, 0)], .0011, 'mt#77766e', n=3) for a in (.5, 2.6, 4.7)]
def plainpot(k, c, r=.105, h=.150): k.lathe([(.001, 0), (r * .66, 0), (r * .70, .006), (r * .93, h * .84), (r * 1.02, h * .86), (r * 1.04, h * .98), (r * 1.0, h), (r * .93, h), (r * .90, h * .88)], 'pl#' + c, 24); k.disc(r * .91, h * .88, 'mt#3f3326', 18)
def vinepot(k, c, seed, n, L_, s, cs, up=(), roots=6):
    """a plastic pot on wires, small-leaved vines falling from it in loops; up: those that climb its wires; bare roots hang far below"""
    g = rng(seed); plainpot(k, c); wires(k, .147, .105, .62)
    for i in range(n):
        a = (i + g.uniform(-.3, .3)) / n * 6.283; q = np.array([math.cos(a), 0, math.sin(a)]); l = L_ * g.uniform(.45, 1.); b = a + g.choice([-1, 1]) * g.uniform(.4, 1.1); e = np.array([math.cos(b), 0, math.sin(b)]); vine(k, [q * .03 + [0, .13, 0], q * .105 + [0, .165, 0], q * .150 + [0, .07 - l * .2, 0], (q + e) * .085 + [0, .02 - l * .75, 0], e * .150 + [0, .04 - l * (1. if i % 3 else .60), 0], e * .140 + [0, .10 - l * (.80 if i % 3 else .20), 0]][:6 if i % 2 else 5], s, cs, g, 2, wall=-.14)
    for x, y in up: vine(k, [(0, .14, 0), (x * .5, .14 + y * .45, .02), (x * .15, .14 + y * .8, .01), (x, .14 + y, .02)], s, cs, g, 3)
    for i in range(16): a = i * 2.4; q = g.uniform(.02, .10); heart(k, (math.cos(a) * q, .15 + .05 * g.random(), math.sin(a) * q), (math.cos(a), g.uniform(.1, .9), math.sin(a) + .3), s * g.uniform(.9, 1.3), 'leafy#' + cs[i % len(cs)])
    for i in range(roots): a = i * 2.4 + .7; x, z = math.cos(a) * .10, max(-.13, math.sin(a) * .10); l = g.uniform(.25, .62); k.tube([tuple(p) for p in cr([(x, -.05, z), (x * 1.1 + g.normal(0, .02), -.05 - l * .5, z), (x + g.normal(0, .05), -.05 - l, z)], 3)], .0011, 'mt#7a6a50', n=3, caps=False)
def spider(k, y, n, R_, seed, rise=.20, fall=.34):
    """a spider plant: long narrow leaves, green with cream margins, that rise, bend over and hang"""
    g = rng(seed); V = np.array([0, .16, .34, .54, .76, 1.])
    for i in range(n):
        a = i * 2.39996 + g.normal(0, .15); f = .30 + .70 * math.sqrt((i + .5) / n); r = R_ * f * g.uniform(.80, 1.12); h = rise * (1.45 - .55 * f) * g.uniform(.8, 1.2); dr = fall * f ** 1.6 * g.uniform(.6, 1.15); q = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)])
        tw = g.normal(0, .10); C = np.array([q * (.012 + r * (v ** 1.25 if f < .7 else v)) + s * tw * r * v ** 2 + [0, y + h * math.sin(min(1., v * 1.45) * 1.57) - dr * max(0, v - .42) ** 1.25 * 1.9, 0] for v in V]); w = .0118 * np.array([.55, .95, 1.0, .95, .68, .06]) * g.uniform(.85, 1.15); t = nrm(np.gradient(C, axis=0)); up = nrm(np.cross(s, t)); k.net(np.stack([C + s * (z * w)[:, None] + up * (abs(z) * w * .45)[:, None] for z in (-1, 0, 1)], 1), 'spiderleaf', two=True, uv=np.stack(np.meshgrid([0, .5, 1], V), 2))
def spiderpot(k): plainpot(k, 'e2dfd4', .118, .150); wires(k, .147, .115, .62); spider(k, .135, 74, .40, 61, .24, .42)
def goldenpothos(k):
    """the golden pothos in its white pot: broad leaves as long as a hand, streaked with yellow, close together in a dome that hides the rim, one or two hanging"""
    g = rng(63); plainpot(k, 'dedbd2', .112, .150); wires(k, .147, .110, .60)
    for i in range(64):
        t = (i + .5) / 64; y = 1 - t * 1.22; q = math.sqrt(max(0, 1 - y * y)); a = i * 2.39996; d = np.array([math.cos(a) * q, y, math.sin(a) * q]); p = np.array([0, .135, 0]) + d * [.150, .120, .150] * g.uniform(.72, 1.02); l = g.uniform(.076, .110); heart(k, p, d + [0, -.35 - .5 * t, 0] + g.normal(0, .18, 3), l, 'pothosleaf', d * .6 + [0, .9, .25], True); (k.tube([(0, .12, 0), tuple(p * [.5, 1, .5] + [0, .01, 0]), tuple(p)], .0022, 'mt#9ab85a', n=3, caps=False) if i % 2 else None)
    for a, l in ((1.9, .20), (.6, .13), (2.9, .10)): x, z = math.cos(a) * .135, math.sin(a) * .135; k.tube([tuple(p) for p in cr([(x * .6, .14, z * .6), (x, .10, z), (x * 1.05, .10 - l, z * 1.05)], 3)], .0024, 'mt#9ab85a', n=4); [heart(k, (x * 1.03, .06 - l * u, z * 1.03), (math.cos(a) * .4 + v, -1., math.sin(a) * .4 + .1), .070, 'pothosleaf', (x, .1, z + .05), True) for u, v in ((.35, .5), (.7, -.5), (1., 0))]
def wallivy(k):
    """a narrow strip of small creeper on the wall itself, close at its head, thinning downward"""
    g = rng(64); cs = ('7fae44', '5f9434', '94c057', '6fa23c')
    for x in (-.045, -.015, .012, .040): vine(k, [(x, -.34, .010), (x + g.normal(0, .012), -.12, .012), (x + g.normal(0, .010), .08, .014), (x * 1.2, .24, .020)], .030, cs, g, 1, wall=.008)
    for i in range(34): x, y = g.normal(0, .034), .20 + g.normal(0, .045); heart(k, (x, y, .022 + .03 * g.random()), (g.normal(0, .8), g.uniform(-.6, .6), .5), g.uniform(.030, .046), 'leafy#' + cs[i % 4])
def dracaena(k, h=3.2, n=13, seed=65):
    """the tall clump in the corner: thin dark canes tied together with red string, at every joint a whorl of glossy pointed leaves"""
    g = rng(seed); G = ('3a6a36', '4a7c40', '5a8e4a', '335f30', '6a9c54')
    def whorl(p, axis, m, L):
        axis = nrm(np.asarray(axis, float)); u = nrm(np.cross(axis, [.3, .1, 1.])); v = np.cross(axis, u); a0 = g.uniform(0, 6.28)
        for j in range(m): a = a0 + j / m * 6.283 + g.normal(0, .25); d = nrm(u * math.cos(a) + v * math.sin(a) + axis * g.uniform(.05, .45) + [0, -.42, 0]); l = L * g.uniform(.8, 1.18); leaflet(k, p, d, l, l * .150, G[int(g.integers(5))], axis, True)
    for i in range(n):
        a = i * 2.4; q = (.026 + .050 * math.sqrt(i / n)) * g.uniform(.7, 1.15); b = np.array([math.cos(a) * q, .34, math.sin(a) * q]); H_ = h * (.42 + .58 * ((i * .618) % 1.)); lean = g.uniform(.10, .34); e = np.array([math.cos(a) * lean, H_, math.sin(a) * lean]); S = np.array(cr([b, b * [1.1, 0, 1.1] + [0, min(1.0, H_ * .5), 0], (b + e) / 2 * [.9, 0, .9] + [0, H_ * .74, 0], e], 5)); k.tube([tuple(p) for p in S], np.linspace(.0070, .0032, len(S)), 'mt#2e2620', n=5)
        L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=0), axis=1))]; at = lambda s_: np.array([np.interp(s_, L_, S[:, c]) for c in range(3)]); s_ = .28 + .40 * g.random()
        while s_ < L_[-1] - .08:
            p = at(s_); t = nrm(at(min(s_ + .05, L_[-1])) - p); o = nrm(np.array([math.cos(a + g.normal(0, 1.1)), .55, math.sin(a + g.normal(0, 1.1))])); l = g.uniform(.05, .20); e_ = p + o * l; k.tube([tuple(p), tuple((p + e_) / 2 + [0, .01, 0]), tuple(e_)], .0022, 'mt#4a4030', n=3, caps=False); whorl(e_, o, int(g.integers(4, 7)), g.uniform(.095, .150)); s_ += g.uniform(.12, .21)
        whorl(at(L_[-1]), (0, 1, 0), 6, .12)
    for y in (.62, .84, 1.06, 1.12): k.tube([(math.cos(t) * .082, y + .012 * math.sin(t * 2 + y * 9), math.sin(t) * .082) for t in np.linspace(0, 6.283, 15)], .0020, 'mt#c0382e', n=3)
    k.tube([(.07, 1.10, .07), (.09, 1.02, .10), (.075, .95, .09)], .0018, 'mt#c0382e', n=3)
def azalea19(k, h):
    """the azalea: a low dome of crimson no wider than its pot, so thick with bloom that its leaves show only underneath; pebbles on the earth of its pot"""
    g = rng(66); k.tube([(0, h - .02, 0), (.006, h + .05, .004), (-.004, h + .09, 0)], [.009, .008, .006], 'mt#5a4634', n=6); [k.tube([(0, h + .06, 0), (math.cos(a) * .06, h + .10, math.sin(a) * .06)], .004, 'mt#5a4634', n=4) for a in (.3, 1.7, 3.1, 4.6)]
    sprigs(k, 40, (0, h + .085, 0), (.125, .040, .125), .026, ('2f4a2a', '3a5a32', '274224'), 67, .1); n = 58
    for i in range(n):
        t = (i + .5) / n; y = 1 - t * .86; q = math.sqrt(max(0, 1 - y * y)); a = i * 2.39996; d = np.array([math.cos(a) * q, y, math.sin(a) * q]); p = np.array([0, h + .105, 0]) + d * [.122, .082, .122] * (1 + .07 * math.sin(i * 5.1)); d = nrm(d + g.normal(0, .22, 3)); c = ('dc1836', 'e8304a', 'c81030', 'ee4258')[int(g.integers(4))]; u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); r = g.uniform(.0185, .0225); a0 = g.uniform(0, 1.2)
        for j in range(5): b = a0 + j * 1.2566; ra = u * math.cos(b) + v * math.sin(b); ta = np.cross(d, ra); k.net(np.array([[p + ra * r * s_ + d * r * (.60 * math.sin(s_ * 1.9) - .06 * abs(z)) + ta * r * w * z for z in (-1, 0, 1)] for s_, w in ((.08, .10), (.52, .50), (.88, .50), (1.05, .18))]), 'leafy#' + c, two=True)
        k.tube([tuple(p), tuple(p + d * r * .9)], .0007, 'mt#f0b8c0', n=3, caps=False)
    [TO.ell(k, (math.cos(i * 2.4) * .078 * math.sqrt((i + .5) / 15), h + .004, math.sin(i * 2.4) * .078 * math.sqrt((i + .5) / 15)), (.015, .009, .012), 'gl#' + ('8a7f74', 'b8aea0', '6a5f58', '9a7a62')[i % 4], 7, 5) for i in range(15)]
def kumquat19(k, h):
    """a loose little kumquat, four thin branches, nine fruit"""
    g = rng(68); c = 'mt#5f5434'; k.tube([(0, h - .02, 0), (.004, h + .10, .002)], .0075, c, n=6); F = []
    for i, (x, y, z) in enumerate(((-.13, .27, .05), (.02, .40, -.02), (.13, .30, .04), (-.05, .33, -.07), (.09, .20, .09))):
        S = cr([(0, h + .06, 0), (x * .45, h + .06 + y * .5, z * .45), (x, h + y, z)], 5); k.tube([tuple(p) for p in S], np.linspace(.0048, .0018, len(S)), c, n=4)
        for j in range(3, len(S)): z_ = 1 if j % 2 else -1; [leaflet(k, S[j], (z_ * q * g.uniform(.4, 1.), g.uniform(-.1, .7), q * g.uniform(-.6, .9)), g.uniform(.045, .064), .0125, ('3f7434', '4f8a3c', '2f5f2a', '62994a')[int(g.integers(4))]) for q in (1, -1)]
        F += [S[-1], S[-3], S[-5]]
    for i in (0, 1, 3, 4, 6, 7, 9, 12, 13): p = np.array(F[i]) + [g.normal(0, .012), -.034, .012]; k.ball(*p, .0175, 'gl#' + ('e8791a', 'ee8a28', 'dd6a12')[i % 3], 11, 8, .93); k.tube([(p[0], p[1] + .016, p[2]), tuple(F[i])], .0012, 'mt#6a8a3a', n=3, caps=False)
def bleeding19(k, h):
    """the glory-bower in the white pot: broad bright leaves on wandering stems, clusters of white buds like drops under red calyxes, on red threads, hanging at both sides; some open"""
    g = rng(69); cs = ('6fa83c', '86bc4c', '5a9434', '9cca5e', '4f8a32')
    for i in range(13):
        a = i * 2.4 + .4; R_ = g.uniform(.12, .24) * (1.25 if math.cos(a - .4) > .3 else 1.); y1 = g.uniform(.08, .34) if i % 4 else g.uniform(-.02, .06); S = np.array(cr([(0, h - .02, 0), (math.cos(a) * R_ * .40, h + .10 + max(y1, 0) * .6, math.sin(a) * R_ * .40), (math.cos(a) * R_, h + y1, math.sin(a) * R_)], 5)); k.tube([tuple(p) for p in S], .0024, 'mt#6a6a3a', n=4, caps=False)
        for j in range(3, len(S)): q = nrm(np.cross(S[min(j + 1, len(S) - 1)] - S[j - 1], [0, 1, .1])); [leaflet(k, S[j], q * z * g.uniform(.6, 1.) + (S[j] - S[j - 1]) * 5 + [g.normal(0, .2), g.uniform(-.45, .35), g.normal(0, .2)], g.uniform(.070, .108), .0225, cs[int(g.integers(5))]) for z in ((-1, 1) if j % 2 else (1 if (i + j) % 3 else -1,))]
    def cluster(p, d, n):
        p = np.asarray(p, float)
        for i in range(n):
            e = p + np.asarray(d) * .10 * g.uniform(.3, 1.2) + g.normal(0, .028, 3) + [0, -.020 * i / 2, 0]; k.tube([tuple(p), tuple((p + e) / 2 + [0, .012, 0]), tuple(e)], .0007, 'mt#9a4038', n=3, caps=False); k.ball(*e, .0040, 'mt#b03038', 6, 4)
            if i % 4 == 1: q = nrm(np.array([g.normal(0, .5), -.4, .9])); u = nrm(np.cross(q, [0, 1., .2])); v = np.cross(q, u); [leaflet(k, e, u * math.cos(b) + v * math.sin(b) + q * .5, .019, .0052, 'f4f2ea', q) for b in np.arange(5) * 1.2566]; [k.tube([tuple(e), tuple(e + q * .024 + u * .006 * z)], .0004, 'mt#e8e4d8', n=3, caps=False) for z in (-1, 1)]
            else: TO.ell(k, tuple(e + [0, -.0095, 0]), (.0052, .0078, .0052), 'gl#f3f1e8', 7, 6)
    for p, d, n in (((.03, h + .42, .03), (.1, .2, .5), 7), ((-.02, h + .36, .05), (-.3, -.1, .6), 7), ((-.12, h + .24, .08), (-.6, -.2, .4), 9), ((-.16, h + .18, .08), (-.4, -.6, .3), 6), ((.15, h + .14, .10), (.4, -.5, .4), 10), ((.20, h + .06, .08), (.5, -.6, .3), 9), ((.13, h + .02, .12), (.2, -.9, .3), 8), ((.10, h - .02, .13), (.1, -1.1, .1), 6)): cluster(p, d, n)
def thinned(V, F, N, share=.45):
    """a mesh with fewer triangles, taken away where it is flattest (pip install fast-simplification; without it the mesh stays as it is)"""
    try: import fast_simplification
    except ImportError: return V, F, N
    from scipy.spatial import cKDTree; v, f = fast_simplification.simplify(V.astype(np.float32), F.astype(np.int32), 1 - share); return v.astype(float), f.astype(np.int64), N[cKDTree(V).query(v)[1]]
def rock19(k, blobs, seed, mat='craggy', cell=.0112, pits=230, pr=(.005, .017)):
    """a rock out of the water: lumps grown together, pitted all over. blobs: (x, y, z, rx, ry, rz)"""
    from skimage.measure import marching_cubes; from scipy.spatial import cKDTree
    g = rng(seed); B = np.array(blobs, float); lo = (B[:, :3] - B[:, 3:]).min(0) - .02; hi = (B[:, :3] + B[:, 3:]).max(0) + .02; ax = [np.arange(l, h_ + cell, cell) for l, h_ in zip(lo, hi)]; X = np.stack(np.meshgrid(*ax, indexing='ij'), 3); f = np.zeros(X.shape[:3])
    for b in B: r = np.linalg.norm((X - b[:3]) / b[3:], axis=3); f += np.exp(-9 * (r - 1) * min(b[3:]) / .07)                         # a soft union
    d = -np.log(f + 1e-9) / 9 * .07
    for wl, am in ((.095, .010), (.052, .0065), (.030, .004)):
        for _ in range(4): q = nrm(g.normal(0, 1, 3)) * 6.283 / wl; d = d + am * .5 * np.sin(X @ q + g.uniform(0, 6.28))
    V, F, N, _ = marching_cubes(d, 0., spacing=(cell,) * 3); C = V[g.integers(0, len(V), pits)] + lo; R_ = g.uniform(*pr, pits) * g.uniform(.5, 1., pits); t = cKDTree(C); D, I = t.query(X.reshape(-1, 3), k=4); pit = (R_[I] - D).max(1).reshape(d.shape); d = np.maximum(d, pit * .9)
    V, F, N, _ = marching_cubes(d, 0., spacing=(cell,) * 3); V = V + lo; keep = V[F].mean(1)[:, 1] > .285; F = F[keep][:, ::-1]; V, F, N = thinned(V, F, N); N = -N; fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); out = (fn * N[F].mean(1)).sum(1) < 0; F[out] = F[out][:, ::-1]; fn[out] *= -1; A_ = np.abs(fn).argmax(1)
    for a_, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))):                                                                                # its skin laid on from the side each face looks to
        T = F[A_ == a_]
        if len(T): u, inv = np.unique(T, return_inverse=True); k.add(V[u], N[u] if (N[F].mean(1) * fn).sum() > 0 else -N[u], V[u][:, [i, j]], inv.reshape(-1, 3), mat, lm=0)
def palmleaf(k, p, d, L, n, c, w=.0042, droop=.35):
    """a feather of a leaf: a bent rib, narrow leaflets in pairs"""
    d = nrm(np.asarray(d, float)); t = np.linspace(0, 1, n + 1); S = np.array([np.asarray(p, float) + d * L * u + [0, -droop * L * u * u, 0] for u in t]); k.tube([tuple(q) for q in S], .0011, 'mt#5a7a44', n=3, caps=False); s_ = nrm(np.cross(d, [0, 1., .12]))
    for j in range(2, n + 1):
        l = L * .42 * math.sin(.5 + 2.3 * j / n) * (.8 if j < n else .6); e = nrm(S[j] - S[j - 1])
        for z in (-1, 1): leaflet(k, S[j], s_ * z + e * .75 + [0, -.22, 0], l, w, c[(j + z) % len(c)], (0, 1, .2))
def trough19(k):
    """the little mountain: a trough of grey-brown stone, its rim drawn in lobes, clouds carved into its sides, feet like scrolls; dark pitted rock standing in the water, a white lady on its shoulder, below her a gilt pagoda, a bridge, sages at chess, an old man; ferns in its cracks"""
    def rim(w, d, n=96):
        t = np.linspace(0, 2 * np.pi, n + 1); e = 4.6; c, s = np.cos(t), np.sin(t); r = (np.abs(c) ** e + np.abs(s) ** e) ** (-1 / e); f = 1 - .075 * np.exp(-((np.abs(np.abs(c) * r - .74)) / .055) ** 2) * (np.abs(s) * r > .5) + .035 * np.exp(-((np.abs(s) * r) / .30) ** 2) * (np.abs(c) * r > .8); return np.stack([w / 2 * c * r * f, d / 2 * s * r * f], 1)
    A, B = 1.02, .52; pr = [(.78, .74, .030), (.84, .80, .045), (.93, .90, .11), (.955, .925, .18), (.93, .90, .235), (.97, .955, .268), (1.03, 1.03, .285), (1.045, 1.045, .305), (1.03, 1.03, .328), (.985, .975, .333), (.955, .935, .322), (.93, .90, .27)]; G = np.array([[(x, y, -z) for x, z in rim(A * a, B * b)] for a, b, y in pr]); m = G.shape[1]; per = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G[3][:, [0, 2]], axis=0), axis=1))]; u = per / per[-1] * 4
    k.net(G[:6], 'troughside', lm=26, two=True, uv=np.stack([np.tile(u, (6, 1)), np.tile(np.array([0, .06, .32, .60, .86, 1.])[:, None], (1, m))], 2)); k.net(G[5:], 'dull#8f8274', lm=26, two=True); w_ = rim(A * .935, B * .905, 48); k.add([(0, .300, 0)] + [(x, .300, -z) for x, z in w_], [[0, 1, 0]] * (len(w_) + 1), np.zeros((len(w_) + 1, 2)), [[0, i + 1, i + 2] for i in range(len(w_) - 1)], 'pond', lm=0)
    for sx in (-1, 1):
        for sz in (-1, 1): k.tube([tuple(p) for p in cr([(sx * .385, .10, sz * .205), (sx * .425, .075, sz * .232), (sx * .440, .035, sz * .240), (sx * .418, .016, sz * .232), (sx * .400, .034, sz * .224)], 4)], [.040] * 6 + [.036] * 5 + [.030] * 6, 'dull#94887a', n=9)
    for z, dy in ((.262, 0), (-.262, 0)): k.net(np.array([[(x, .060 - .030 * math.exp(-(x / .055) ** 2) - .012 * math.exp(-((abs(x) - .20) / .07) ** 2), z * .84) for x in np.linspace(-.40, .40, 33)], [(x, .112, z * .90) for x in np.linspace(-.40, .40, 33)]]), 'dull#8f857a', lm=0, two=True)      # the skirt between its feet, a drop at the middle
    k.solid((-.55, 0, -.28), (.55, .6, .28)); dark = 'wetrock'
    rock19(k, [(-.045, .668, -.060, .094, .112, .086), (.012, .606, -.060, .088, .090, .078), (.135, .552, -.045, .094, .088, .086), (.060, .540, -.060, .096, .076, .078), (.088, .420, -.060, .076, .130, .066), (.080, .300, -.050, .130, .040, .100)], 3)
    rock19(k, [(-.212, .425, .0, .070, .084, .064), (-.200, .330, .0, .074, .060, .064), (-.125, .508, -.050, .050, .056, .046), (-.122, .400, -.045, .044, .110, .040), (-.120, .300, -.03, .10, .035, .08)], 6)
    rock19(k, [(-.165, .322, .105, .058, .046, .046), (-.105, .340, .100, .052, .046, .044), (-.040, .325, .125, .056, .040, .042), (.030, .310, .115, .050, .032, .040), (.108, .330, .075, .054, .046, .044)], 7, dark, .0110, 90)
    rock19(k, [(.205, .322, .065, .056, .046, .056), (.262, .330, .060, .066, .044, .060), (.318, .310, .055, .044, .030, .044)], 8, dark, .0110, 70); ye = 'gl#d9a43a'
    with k.at(-.118, .380, .100, s=.52): k.box(-.036, 0, -.036, .036, .012, .036, ye, lm=0); [k.lathe([(.027 - i * .0024, .012 + i * .031), (.026 - i * .0024, .030 + i * .031), (.040 - i * .0032, .032 + i * .031), (.024 - i * .0024, .043 + i * .031)], ye, 8) for i in range(7)]; k.lathe([(.009, .229), (.011, .237), (.004, .246), (.005, .256), (.001, .270)], ye, 8); k.box(-.006, .014, .0270, .006, .028, .0290, 'mt#5a3a14', lm=0)
    with k.at(-.040, .366, .125, s=.86): fig19(k, 'd9b04a', True)
    with k.at(.056, .352, .088): S = cr([(-.042, .0), (-.026, .030), (0, .042), (.026, .030), (.042, .0)], 3); [k.tube([(x, y_, z) for x, y_ in S], .0055, 'gl#a8622a', n=6) for z in (-.012, .012)]; [k.box(x - .004, y_ - .002, -.012, x + .004, y_ + .005, .012, 'gl#8a4e22', lm=0) for x, y_ in S[::2]]; [k.ball(x * 1.12, y_ * 1.12 + .004, z, .0042, 'gl#c98a3a', 6, 4) for x, y_ in S[1:-1:2] for z in (-.013, .013)]
    with k.at(.232, .370, .075, ry=8): TO.ell(k, (.004, .014, 0), (.040, .015, .017), ye, 12, 7); TO.ell(k, (-.012, .024, .004), (.016, .015, .015), 'gl#e2b04a', 10, 7); k.ball(.030, .032, 0, .0115, 'gl#e0ac48', 10, 7); TO.ell(k, (-.040, .010, .004), (.016, .007, .009), ye, 8, 5); TO.ell(k, (.010, .030, .014), (.018, .005, .005), ye, 7, 5); k.ball(.004, .040, .006, .0062, 'gl#f0eee6', 7, 5)
    TO.ell(k, (.178, .372, .070), (.015, .006, .009), 'gl#2a2c2e', 8, 5)
    with k.at(.118, .634, -.018, s=1.12): k.lathe([(.001, 0), (.0135, 0), (.0145, .006), (.011, .011), (.001, .012)], 'gl#a83a2c', 10); k.tube([(0, .010, 0), (0, .011, 0)], .001, 'gl#eef0ee', n=3); fig19(k, 'eef0ee', False)
    G_ = ('3f7a4a', '4f8a56', '35683f')
    for p, d, L, n in (((-.045, .560, .030), (-1., .55, .25), .130, 10), ((-.040, .455, .040), (1., .35, .35), .110, 9), ((-.052, .47, .035), (-.9, .30, .5), .090, 8), ((-.02, .44, .035), (.2, -.5, .9), .060, 6)): palmleaf(k, p, d, L, n, G_)
    k.tube([(-.052, .36, .045), (-.050, .46, .040), (-.045, .56, .030)], .0018, 'mt#4a6a3a', n=4, caps=False); g = rng(5)
    for i in range(15): a = i * 2.4; leaflet(k, (.165 + .02 * math.cos(a), .640 + .02 * (i % 3), -.03 + .02 * math.sin(a)), (math.cos(a) + .5, g.uniform(-.1, .8), math.sin(a) + .5), g.uniform(.045, .070), .0062, ('4f8a4a', '6aa85c', '3f7040')[i % 3])
    for i in range(12): a = i * 2.4; leaflet(k, (.225, .395 + .014 * (i % 5), .055), (math.cos(a), g.uniform(-.1, .7), math.sin(a)), g.uniform(.030, .046), .0055, G_[i % 3])
    k.tube([(.225, .36, .055), (.224, .46, .052)], .0014, 'mt#5a7a44', n=3, caps=False); k.disc(.018, .3012, 'mt#c9b83a', 9)
    with k.at(-.40, .3015, .08): k.disc(.026, 0, 'mt#d9c03a', 11)
def fig19(k, c, seated):
    m = 'gl#' + c
    if seated: TO.ell(k, (0, .012, .004), (.028, .013, .021), m, 10, 6); TO.ell(k, (0, .036, 0), (.017, .024, .014), m, 10, 7); k.ball(0, .066, .002, .0110, 'gl#e8c890', 9, 7); TO.ell(k, (0, .056, .011), (.004, .012, .003), 'gl#eceae0', 6, 5); TO.ell(k, (.018, .034, .008), (.006, .014, .006), m, 6, 5)
    else: k.lathe([(.017, 0), (.014, .018), (.012, .040), (.013, .056), (.007, .066)], m, 11); k.ball(0, .074, 0, .0095, m, 9, 7); k.lathe([(.011, .076), (.012, .066), (.0135, .050)], m, 9); TO.ell(k, (.008, .050, .010), (.004, .010, .005), m, 6, 5)
def redstand19(k):
    """the low stand of orange-red wood, 24 cm wide and 17 high: a top with a stepped edge, a narrow waist with a bat cut through it, a sloping step, four feet that curl inward under an apron cut in curves"""
    m = 'redcarved'; F = lambda a, y0, b, y1: [k.net(np.array([[(-a, y0, a), (a, y0, a)], [(-b, y1, b), (b, y1, b)]]), m, lm=0, two=True) for _ in (0,)]
    k.box(-.123, .158, -.123, .123, .173, .123, m, r=.004); k.box(-.095, .100, -.095, .095, .137, .095, m, lm=0)
    for ry in (0, 90, 180, 270):
        with k.at(ry=ry):
            F(.095, .137, .110, .150); F(.110, .150, .110, .158); F(.1185, .069, .097, .098); F(.097, .098, .095, .100)
            u = np.linspace(-1, 1, 61); q = np.abs(u); lo = np.where(q > .84, 0., np.where(q > .40, .020 + .024 * np.sqrt(np.clip(1 - ((q - .62) / .225) ** 2, 0, 1)), .044 - .010 * np.cos(q / .40 * 1.57) + .004 * (q > .34))); k.net(np.array([[(x * .1215, l, .1215) for x, l in zip(u, lo)], [(x * .1215, .060, .1215) for x in u], [(x * .1185, .069, .1185) for x in u]]), m, lm=0, two=True)
            k.net(np.array([[(x * .1215, l, .1215) for x, l in zip(u, lo)], [(x * .1215, l, .106) for x, l in zip(u, lo)]]), 'mt#5a2a1c', lm=0, two=True)
            [TO.ell(k, (sx * .019, .1195, .0950), (.018, .0055, .0012), 'mt#33150e', 10, 4) for sx in (-1, 1)]; TO.ell(k, (0, .1195, .0950), (.005, .0085, .0012), 'mt#33150e', 8, 4)
    k.solid((-.122, 0, -.122), (.122, .173, .122))
def octpot(k):
    """a white pot with eight sides, narrow at its foot, stained there"""
    k.lathe([(.001, 0), (.055, 0), (.059, .006), (.064, .020), (.100, .085), (.113, .122), (.117, .130), (.117, .140), (.110, .140), (.106, .122)], 'gl#e9e6da', 8); k.lathe([(.0562, .0005), (.0602, .0065), (.0652, .0205), (.078, .044)], 'mt#c9bca4', 8); k.disc(.107, .121, 'mt#3f3326', 16)
def bluepot19(k):
    """the great pot of the clump: cobalt glaze with pale flowers, a flat rim with a painted border; bark on its earth"""
    painted(k, [(.118, 0), (.122, .010), (.150, .10), (.176, .22), (.188, .33), (.190, .362)], 'cobalt', 2); painted(k, [(.190, .362), (.206, .372), (.206, .390), (.198, .397), (.172, .398)], 'cobaltrim', 7); k.lathe([(.172, .398), (.168, .390), (.166, .350)][::-1], 'gl#24387a', 40); k.disc(.167, .356, 'mt#3f3024', 24); g = rng(75)
    for i in range(34): a, q = i * 2.4, .155 * math.sqrt((i + .5) / 34); TO.ell(k, (math.cos(a) * q, .360, math.sin(a) * q), (g.uniform(.010, .020), .005, g.uniform(.007, .012)), 'mt#' + ('6a4632', '7d5640', '573828')[i % 3], 6, 4)
    k.solid((-.19, 0, -.19), (.19, .40, .19))
def shrub19(k, seed=76, n=15, r=.17, h=.30, L=(.055, .085)):
    """a low shrub with broad glossy leaves in rosettes"""
    g = rng(seed); G = ('2f6a30', '3f7c38', '4f8f42', '28592a')
    for i in range(n):
        a = i * 2.4; q = r * math.sqrt((i + .5) / n); t = np.array([math.cos(a) * q, h * g.uniform(.72, 1.05) - .25 * q, math.sin(a) * q]); k.tube([(0, .02, 0), tuple(t * [.6, .6, .6]), tuple(t)], .0024, 'mt#4a4a30', n=3, caps=False)
        for j in range(6): b = j * 1.047 + g.normal(0, .15); l = g.uniform(*L); leaflet(k, t, (math.cos(b), g.uniform(.05, .5), math.sin(b)), l, l * .25, G[int(g.integers(4))])
def arrowleaves19(k, P, seed=77):
    """a few broad arrow-shaped leaves on long stalks. P: (tip of the stalk, size, where the leaf points)"""
    for (p, l, d) in P: k.tube([tuple(q) for q in cr([(0, .02, 0), (p[0] * .45, p[1] * .62, p[2] * .45), tuple(p)], 4)], .0020, 'mt#7a9a4a', n=3, caps=False); heart(k, p, d, l, 'leafy#6fa23c', (0, 1., .45)); heart(k, np.asarray(p, float) + [0, .0012, 0], d, l * .90, 'leafy#8ab84e', (0, 1., .45))
