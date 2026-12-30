"""The flowers of 3 March 1996, kind by kind as four prints of that afternoon show them near by: callas with green throats, larkspur, coral and dark red roses, a dome of crimson carnations with a bow of white ribbon, tulips among long fronds, marguerites as broad as a palm. Where each bloom stands was solved from two prints or more (house_nineties.py); behind the front ones the bunch is filled by guess."""
from house_flowers import *
M.update({n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.60, two=True, shade=True, thin=.35) for n in ('callaskin', 'tulipfire', 'tulipred', 'tulipblush')})
def calla96(k, p, tip, face=(0, .25, -1.), L=.140, r=.031):
    """a calla: a sheath rolled into a horn, green where it leaves its thick stem, white at the mouth, one lip drawn out to a point and turned back; the yellow finger in it"""
    p, tip = np.array(p, float), np.array(tip, float); d = nrm(tip - p); o = tip - d * L; mid = (p + o) / 2 + np.array([.010, 0, .006]); k.tube([tuple(q) for q in cr([p, mid, o], 4)], .0062, 'mt#6f9a40', n=7); f = nrm(np.asarray(face, float) - d * float(np.dot(face, d))); s = np.cross(d, f); A = np.linspace(.10, 2 * np.pi + .55, 22); V = np.linspace(0, 1, 9)
    def pt(a, v): lip = .5 + .5 * math.cos(a - np.pi); R_ = .0072 + (r - .0072) * v ** 1.7 + .010 * v ** 7 * (.4 + lip) - .0022 * (a - .10) / 6.7; y = L * v * (.80 + .20 * lip * v ** 2) + .020 * lip ** 6 * v ** 9 - .010 * v ** 8 * (1 - lip); return o + d * y - (f * math.cos(a) + s * math.sin(a)) * R_
    k.net(np.array([[pt(a, v) for a in A] for v in V]), 'callaskin', two=True, uv=np.array([[(a / 7, v) for a in A] for v in V])); k.tube([tuple(o + d * .03), tuple(o + d * .098)], [.0052, .0034], 'mt#e2b834', n=6)
def larkspur96(k, g, p, q, cs, n=26, frm=.45):
    """a spike of larkspur: open flowers of five petals on short stalks, wide apart below, close toward the tip, buds at the end, a few split leaves under them"""
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); S = np.array(cr([p, (p + q) / 2 + g.normal(0, .012, 3), q], 8)); k.tube([tuple(v) for v in S[::2]], .0019, 'mt#5f7f46', n=4); at = lambda t: np.array([np.interp(t, np.linspace(0, 1, len(S)), S[:, c]) for c in range(3)]); B = {}
    for i in range(n):
        t = frm + (.985 - frm) * (i / n) ** .85; a = i * 2.4 + g.normal(0, .3); c0 = at(t); d = nrm(np.array([math.cos(a), g.uniform(.0, .5), math.sin(a)])); stalk = .024 * (1.15 - t) + .006; o = c0 + d * stalk; r = .0120 * (1.45 - .75 * t) * g.uniform(.85, 1.15); u = nrm(np.cross(d, [0, 1., .1])); v = np.cross(d, u); P, N, T = B.setdefault(cs[int(g.integers(len(cs)))], ([], [], [])); f = g.uniform(0, 1.2)
        k.tube([tuple(c0), tuple(o)], .0008, 'mt#6a8a50', n=3, caps=False)
        for j in range(5):
            e = f + j * 1.2566; ra = u * math.cos(e) + v * math.sin(e); ta = np.cross(d, ra); b = len(P); P += [o, o + ra * r * .75 - ta * r * .42 + d * r * .25, o + ra * r * 1.25 + d * r * .35, o + ra * r * .75 + ta * r * .42 + d * r * .25]; N += [nrm(d + ra * .3)] * 4; T += [[b, b + 1, b + 2], [b, b + 2, b + 3]]
    for m, (P, N, T) in B.items(): k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#' + m, lm=0)
    [k.ball(*(at(.985) + (q - p) / L * .009 * j + g.normal(0, .002, 3)), .0046 - j * .0008, 'mt#' + ('7a78a8', '8f9a80')[j % 2], 5, 3) for j in range(4)]
    for i in range(7): t = frm * (.45 + .5 * i / 7); a = i * 2.4; d = np.array([math.cos(a), .45, math.sin(a)]); [leaflet(k, at(t), d + np.array([-math.sin(a), 0, math.cos(a)]) * z, .040, .0032, '4f7440') for z in (-.5, 0, .5)]
def carnation(k, o, d, r, c, seed=0):
    """a carnation: petals with saw-toothed ends crowded into a dome, a green cup under them"""
    g = rng(961, seed); d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float); P, N, T = [], [], []
    for el, l, n in ((4, 1., 9), (30, .92, 8), (54, .78, 7), (76, .62, 5)):
        for i in range(n):
            a0 = (i + g.uniform(-.2, .2)) / n * 6.283 + el; e0 = math.radians(el + g.normal(0, 6)); w = 3.6 / n; b = len(P); P.append(o + d * r * .10); N.append(d)
            for j in range(7): a = a0 + (j / 6 - .5) * w; q = r * l * (1.0 if j % 2 else .84) * g.uniform(.94, 1.06); e = e0 + .16 * math.sin(j * 2.1 + i); ra = u * math.cos(a) + v * math.sin(a); P.append(o + ra * q * math.cos(e) + d * q * math.sin(e) * .86); N.append(nrm(d * .75 + ra * .55))
            T += [[b, b + 1 + j, b + 2 + j] for j in range(6)]
    k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#' + c, lm=0); k.tube([tuple(o - d * r * .85), tuple(o - d * r * .10)], [.0045, .0070], 'mt#6f8f6a', n=6)
def marguerite(k, o, d, r, seed=0):
    """a marguerite: a score of white straps laid nearly flat, a second row under them, a broad golden heart"""
    g = rng(962, seed); d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float); P, N, T = [], [], []
    for n, l, lift, off in ((21, 1., .10, 0), (17, .95, -.04, .5)):
        for i in range(n):
            a = (i + off + g.uniform(-.18, .18)) / n * 6.283; ra = u * math.cos(a) + v * math.sin(a); ta = np.cross(d, ra); q = r * l * g.uniform(.90, 1.06); b = len(P); z = lift + g.normal(0, .05)
            for t, w in ((.22, .055), (.60, .088), (.90, .074), (1.0, .030)): c = o + ra * q * t + d * (r * z * math.sin(t * 2.4) - r * .10 * t * t); P += [c - ta * w * r, c + ta * w * r]; N += [nrm(d + ra * .12)] * 2
            T += [t_ for j in range(3) for t_ in ([b + 2 * j, b + 2 * j + 1, b + 2 * j + 3], [b + 2 * j, b + 2 * j + 3, b + 2 * j + 2])]
    k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#f6f4ec', lm=0); w = np.linspace(0, 6.283, 15); R_ = r * .30; k.net(np.array([[o + (u * math.cos(a) + v * math.sin(a)) * R_ * math.cos(e) + d * (R_ * .42 * math.sin(e) + r * .03) for a in w] for e in (0, .5, 1.0, 1.4)]), 'mt#d8991e', lm=0); k.ball(*(o + d * R_ * .43), R_ * .34, 'mt#c27f14', 8, 5, .5)
def marguerites96(k, y):
    """six in the jar: three toward the sofa's corner, the others round them, their heads leaning out over the lip"""
    for i, (x, h, z, d, r) in enumerate(((-.018, .072, -.046, (-.10, .30, -1.), .046), (.045, .083, -.018, (.75, .42, -.62), .046), (-.056, .056, -.004, (-1., .30, -.35), .043), (-.012, .108, .010, (-.15, 1., .05), .044), (.022, .070, .044, (.35, .45, .9), .045), (-.040, .080, .040, (-.6, .6, .7), .042))): e = np.array([x, y + h, z]); k.tube([tuple(q) for q in cr([(0, y - .06, 0), (x * .3, y + h * .55, z * .3), e - nrm(np.array(d, float)) * .010], 4)], .0024, 'mt#6a8a4a', n=5); marguerite(k, e, d, r, i)
def foxtail(k, P, w=.016, c='6f8f4a', n=34, seed=0):
    """a long arching frond, bottle-brushed with short needles"""
    g = rng(963, seed); S = np.array(cr(P, 6)); k.tube([tuple(q) for q in S[::2]], .0016, 'mt#8a9a5a', n=4, caps=False); u = np.linspace(0, 1, len(S)); V, N, T = [], [], []
    for i in range(n * 5): t = .10 + .90 * i / (n * 5); o = np.array([np.interp(t, u, S[:, c_]) for c_ in range(3)]); e = nrm(np.array([np.interp(min(1, t + .03), u, S[:, c_]) for c_ in range(3)]) - o + 1e-9); q = nrm(np.cross(e, g.normal(0, 1, 3))); l = w * (1.05 - .7 * t ** 3) * g.uniform(.75, 1.15); tip = o + q * l + e * l * .7; s = nrm(np.cross(q, e)) * .0013; b = len(V); V += [o - s, o + s, tip]; N += [nrm(np.cross(s, q) + [0, .6, 0])] * 3; T.append([b, b + 1, b + 2])
    k.add(V, N, np.zeros((len(V), 2)), T, 'leafy#' + c, lm=0)
def bow96(k, y, n=20, L=.048):
    """a bow of white ribbon, loop beside loop, that hides the glass"""
    g = rng(965)
    for i in range(n):
        a = i * 2.4; e = g.uniform(-.55, .75); d = nrm(np.array([math.cos(a), e, math.sin(a)])); s = nrm(np.cross(d, [0, 1., .1])); up = np.cross(s, d); l = L * g.uniform(.8, 1.2); o = np.array([math.cos(a) * .030, y + .018 * e, math.sin(a) * .030]); C = [o + d * l * math.sin(t) + up * .013 * math.sin(2 * t) for t in np.linspace(0, 3.1416, 8)]; k.net(np.array([[c - s * .0055, c + s * .0055] for c in C]), 'silk#f1eee6', lm=0, two=True)
def carnations96(k):
    """a glass of crimson carnations, two dozen and more in a dome above grey-green blades, three hanging out at one side; round the glass a bow of white ribbon"""
    k.lathe([(.040, 0), (.046, .01), (.042, .09), (.052, .15), (.047, .15), (.001, .13)], 'gl#e6e8e6', 20); bow96(k, .105, 24, .056); bow96(k, .145, 16, .048); g = rng(33); n = 27
    for i in range(n + 3):
        a = i * 2.4; q = .142 * math.sqrt((i + .4) / n); e = np.array([math.cos(a) * q, .43 - .125 * (q / .142) ** 2.2 + g.uniform(-.016, .016), math.sin(a) * q]) if i < n else np.array([-.155 - .018 * (i - n), .290 - .055 * (i - n), -.05 + .03 * (i - n)]); d = np.array([e[0] * 4.5, .62, e[2] * 4.5]); k.tube([(0, .11, 0), tuple(e * [.45, .70, .45]), tuple(e - nrm(d) * .026)], .0018, 'mt#7f9a86', n=4, caps=False); carnation(k, e, d, .0375, ('cf2a42', 'c22038', 'd83e52')[i % 3], i)
    for i in range(46): a = i * 2.4; q = g.uniform(.02, .115); y = g.uniform(.15, .29); L = g.uniform(.05, .10); p = np.array([math.cos(a) * q * .6, y, math.sin(a) * q * .6]); leaflet(k, p, (math.cos(a) * .55 + g.normal(0, .2), 1., math.sin(a) * .55 + g.normal(0, .2)), L, .0028, ('86a08c', '7a957f', '93a896')[i % 3])
def tulips96(k, o):
    """a dark vase with a pale blue lip: a tulip of dark red, two of orange flame, one white flushed with pink, broad leaves between; long fronds arching out on either side"""
    k.lathe([(.034, 0), (.040, .01), (.046, .08), (.034, .150), (.036, .170)], 'gl#232a34', 22); k.net(np.array([[(math.cos(a) * (.036 + .016 * v ** 1.6 + .003 * v * math.sin(a * 8)), .168 + .046 * v, math.sin(a) * (.036 + .016 * v ** 1.6 + .003 * v * math.sin(a * 8))) for a in np.linspace(0, 6.283, 33)] for v in np.linspace(0, 1, 5)])[::-1], 'gl#a9cbd8', two=True); k.disc(.034, .172, 'mt#3a4a3a', 14); o = np.array(o, float)
    for i, (p, m_, op, L) in enumerate((((-.142, 1.228, 3.764), 'tulipblush', .04, .050), ((-.061, 1.164, 3.709), 'tulipfire', .62, .056), ((.027, 1.202, 3.651), 'tulipred', .22, .058), ((-.030, 1.130, 3.760), 'tulipfire', .75, .052))): e = np.array(p) - o; d = nrm(e - [0, .1, 0]); k.tube([tuple(q) for q in cr([(0, .16, 0), tuple(e * [.42, .72, .42]), tuple(e)], 4)], .0040, 'mt#9ab86a', n=6); tulipbud(k, e, d, L, .021, op, m_)
    for P, w in (([(.004, .16, .004), (.020, .27, .012), (.045, .37, .030)], .024), ([(-.006, .16, .004), (-.030, .28, .010), (-.062, .42, .012)], .022), ([(0, .16, -.006), (.012, .26, -.030), (.052, .36, -.070)], .023), ([(.004, .16, .008), (-.008, .25, .040), (-.020, .32, .085)], .022), ([(-.004, .16, -.004), (-.045, .24, -.030), (-.105, .31, -.052)], .019)): strap(k, P, w, 'leafy#7fa068', (0, .3, 1.))
    for i, P in enumerate((((.0, .18, 0), (.10, .26, -.01), (.22, .235, -.02), (.32, .13, -.02)), ((0, .18, 0), (-.09, .27, .02), (-.20, .25, .04), (-.30, .16, .05)), ((0, .18, 0), (.03, .25, .08), (.05, .22, .18), (.06, .10, .25)))): foxtail(k, P, .015, ('7a9450', '6f8a48', '86985a')[i], 36, i)
    [k.net(np.array([[(-.030 - .06 * t + s * .004, .19 + .05 * math.sin(t * 9 + j) + .03 * j, .035 + .010 * math.cos(t * 9 + j)) for s in (-1, 1)] for t in np.linspace(0, 1, 10)]), 'silk#8fb8d8', lm=0, two=True) for j in (0, 1)]
def bunch96(k, o):
    """the great bunch, every bloom that shows where the prints have it (o: the vase's foot)"""
    o = np.array(o, float); foot = np.array([0, .24, 0]); g = rng(96); at = lambda *p: np.array(p, float) - o; import plants
    for x, y, z, n in ((-.318, 1.73, 3.60, 30), (-.466, 1.80, 3.62, 26), (-.554, 1.78, 3.58, 20), (-.598, 1.60, 3.55, 16), (-.250, 1.58, 3.72, 20), (-.400, 1.66, 3.74, 26), (-.355, 1.84, 3.55, 30)): larkspur96(k, g, foot, at(x, y, z), ('5a3fae', '6a4fc0', '4a3596', '7a62c8'), n)
    for p, f in (((-.462, 1.425, 3.452), (.1, .3, -1.)), ((-.440, 1.615, 3.470), (-.3, .3, -1.)), ((-.262, 1.600, 3.565), (.5, .3, -.8)), ((-.360, 1.52, 3.66), (.6, .3, .6))): calla96(k, foot, at(*p), f)
    for i, (p, c, r) in enumerate((((-.446, 1.288, 3.512), 'e0626a', .037), ((-.234, 1.192, 3.513), 'e46e74', .036), ((-.589, 1.411, 3.484), 'e2686c', .035), ((-.405, 1.331, 3.534), '8a1424', .033), ((-.194, 1.350, 3.594), '7c1020', .035), ((-.500, 1.36, 3.70), '8a1424', .034))): q = at(*p); d = nrm(q - foot + [0, .02, -.16]); k.tube([tuple(v) for v in cr([foot, (foot + q) / 2 + [.006, 0, -.006], q - d * .012], 4)], .0028, 'mt#5a7a44', n=5); rosebloom(k, q, d, r, c, .5, 20 + i); [leaflet(k, q - d * .02, d * .5 + np.array([math.cos(a), 0, math.sin(a)]), .026, .005, '5f8048') for a in np.arange(5) * 1.2566]
    for i in range(7): a = i * .9 + 2.2; L = g.uniform(.20, .30); strap(k, [foot, foot + [math.cos(a) * L * .45, .13, math.sin(a) * L * .45], foot + [math.cos(a) * L, g.uniform(.04, .16), math.sin(a) * L]], .015, 'leafy#' + ('4f7440', '5a8048')[i % 2], (0, 1., .2))
    [foxtail(k, P, .017, '5f7f4a', 34, 10 + i) for i, P in enumerate((((0, .25, 0), (.14, .33, -.06), (.27, .30, -.10), (.36, .20, -.12)), ((0, .25, 0), (-.12, .34, -.05), (-.24, .36, -.08), (-.34, .31, -.10)), ((0, .25, 0), (.05, .40, .10), (.12, .48, .20), (.20, .46, .28))))]
    for i in range(26):                                                                          # asparagus fern through the whole of it, a few sprays of something gone golden at one side
        a = i * 2.4; q = g.uniform(.05, .20); h = g.uniform(.10, .46); b = np.array([math.cos(a) * q * .35, .26 + h * .45, math.sin(a) * q * .35]); e = np.array([math.cos(a) * q, .28 + h, math.sin(a) * q]); foxtail(k, [b, (b + e) / 2 + [0, .03, 0], e], .026, ('5f8650', '4f7644', '6f955c')[i % 3], 13, 40 + i)
    for i, (x, y, z) in enumerate(((-.21, .47, .01), (-.25, .40, -.04), (-.17, .52, .05), (-.23, .34, .03), (.17, .40, .05))): foxtail(k, [(x * .35, .30, z * .35), (x * .7, (y + .33) / 2, z * .7), (x, y, z)], .022, ('b39a58', 'a08c50')[i % 2], 14, 80 + i)
    P, N = plants.blob(g, 14, (0, .32, 0), (.09, .06, .09), .5); plants.cards(k, P, N, .10, 'broad', g, '#7f9f6c')
