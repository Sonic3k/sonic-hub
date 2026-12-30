"""The table at noon on New Year's Day 2017. Two pictures taken four seconds apart from its southern end; the telephone that took them wrote down which way was down, so only its place had to be found: by the table's edges, the pier in
the west wall and what stands in both. Where each dish stands and how wide it is was read off its rim in one or both (they agree to a centimetre). x along the table toward the street, z across it toward the counter, metres, the glass is y 0.
What lies outside both pictures (the eastern edge beside the potatoes) is left empty."""
from house_things import *; from house_feast13 import bowl13
from house_flowers import leaflet
M.update(ny17=dict(map='ny17', color='#ffffff', tile=[1, 1], clamp=True, rough=.34), ny17d=dict(map='ny17', color='#ffffff', tile=[1, 1], clamp=True, rough=.16), foil17=dict(color='#d3d6d9', rough=.30, metal=.72, two=True))
def cell17(i, j, u, v, w=1, h=1): return (i + .012 + (w - .024) * u) / 4, 1 - (j + .012 + (h - .024) * (1 - v)) / 3                     # a place on the sheet (pics_ny17.py); v upward
def round17(k, rows, cell, n=36, wh=(1, 1), under='gl#f1f1ec', a=1., b=1., mat='ny17d'):
    """a dish seen from above with its picture laid flat on it: rows (radius, height) from the middle to the rim; a, b: how far it is drawn out along x and z"""
    t = np.linspace(0, 2 * np.pi, n + 1); r1 = rows[-1][0]; f = lambda r, q: cell17(*cell, .5 + .5 * r / r1 * math.cos(q), .5 + .5 * r / r1 * math.sin(q), *wh)
    k.net(np.array([[(r * a * math.cos(q), y, -r * b * math.sin(q)) for q in t] for r, y in rows]), mat, lm=0, uv=np.array([[f(r, q) for q in t] for r, y in rows]))
    r, y = rows[-1]; und = [(r * .56, 0), (r * .60, .002), (r * .95, y * .70), (r * 1.004, y - .0012), (r, y)]; k.net(np.array([[(p * a * math.cos(q), h, -p * b * math.sin(q)) for q in t] for p, h in und][::-1]), under, lm=0)
def white17(k, r=.100): k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .016), (r, .021), (r * .985, .023), (r * .62, .007), (.001, .006)], 'gl#f3f3ef', 30)
def piece(k, p, L, w, h, seed, ry=0., rz=0., cell=None, mat='ny17', n=(8, 7), taper=.35, blunt=.55, rough=.10):
    """a piece of something cooked, longer than wide, thicker at one end: a wing, a stick; it wears a window of its cell"""
    g = rng(17, seed); t, q = np.meshgrid(np.linspace(0, 1, n[0]), np.linspace(0, 2 * np.pi, n[1])); ph = g.uniform(0, 6.28, 4); r = np.sin(np.pi * np.clip(t, .02, .98)) ** blunt * (1 - taper * t) * (1 + rough * np.sin(q * 2 + ph[0] + t * 4) + rough * np.sin(t * 9 + ph[1]) + rough * .7 * np.sin(q * 3 + ph[2] - t * 6))
    P = np.stack([(t - .5) * L, h * r * np.sin(q), w * r * np.cos(q)], 2); u0, v0 = g.uniform(0, .45, 2)
    with k.at(*p, ry=ry), k.at(rz=rz): k.net(P[::-1], mat if cell else 'mt#' + mat, lm=0, uv=np.array([[cell17(*cell, u0 + .5 * t[j, i], v0 + .5 * q[j, i] / 6.2832) for i in range(n[0])] for j in range(n[1])])[::-1] if cell else None)
def pile17(k, n, r, L, w, h, cell, seed, bones=0, top=.036):
    """so many of them heaped on a plate, highest in the middle"""
    g = rng(170, seed)
    for i in range(n):
        q = math.sqrt((n - i - .5) / n) * .74; a = i * 2.39996 + g.normal(0, .2); x, z = math.cos(a) * r * q, -math.sin(a) * r * q; ry = math.degrees(a) + g.choice([10, 40, 75, 110, 150]) + g.normal(0, 14); e = g.uniform(.86, 1.16); y = .014 + h * .8 + top * (1 - (q / .74) ** 1.6); rz = g.normal(0, 8); piece(k, (x, y, z), L * e, w * g.uniform(.86, 1.14), h, seed * 50 + i, ry, rz, cell, taper=.42, blunt=.50, rough=.13)
        if i < bones: d = np.array([math.cos(math.radians(ry)), 0, -math.sin(math.radians(ry))]); o = np.array([x, y, z]) + d * L * .42 * e; k.tube([tuple(o), tuple(o + d * .013 + [0, .002, 0])], [.0046, .0058], 'mt#d6c294', n=6)
def sticks17(k, x, z, a, y, c='8a5a34', dip=0., L=.235):
    with k.at(x, y, z, ry=a), k.at(rz=dip): [k.box(-L / 2, 0, s * .0056 - .0032, L / 2, .0060, s * .0056 + .0032, 'mt#' + c, lm=0) for s in (-1, 1)]
def spoon17(k, a, b, m='steelm'):
    """from the end of its handle to the middle of its bowl"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; ry = -math.degrees(math.atan2(d[2], d[0])); k.tube([tuple(a), tuple(a + d * .5 + [0, .004, 0]), tuple(b - d / np.linalg.norm(d) * .018)], [.0048, .0036, .0022], m, n=5)
    with k.at(*b, ry=ry): TO.ell(k, (0, 0, 0), (.026, .0035, .017), m, 9, 4)
def cup17(k, x, z, a=0., tea=True):
    """a small straight cup, a black line and a dark blue one under its rim"""
    with k.at(x, 0, z, ry=a):
        k.lathe([(.023, 0), (.026, .004), (.0300, .036), (.0308, .060), (.0290, .060), (.0265, .020), (.001, .010)], 'gl#eef0f0', 20); [k.lathe([(r + .0004, y), (r + .0005, y + t)], 'gl#' + c, 20) for r, y, t, c in ((.03035, .046, .0045, '1d1f24'), (.0302, .036, .0060, '27356f'))]
        if tea: k.disc(.0284, .041, 'tea#a85a24', 18)
        k.tube([tuple(p) for p in cr([(.0295, .050, 0), (.044, .046, 0), (.042, .022, 0), (.028, .016, 0)], 3)], .0026, 'gl#eef0f0', n=6)
def greens17(k, n, r, top, seed, L=(.060, .092), dark=12, cori=18, c='6f9a3c'):
    """lettuce, red perilla and coriander in a heap, no dish"""
    g = rng(171, seed); mound(k, r * .80, top * .62, 'leafy#%s' % c, seed, .006, (19, 5), .25); u = np.linspace(-1, 1, 6); v = np.linspace(0, 1, 5)
    for i in range(n):
        a = i * 2.39996 + g.uniform(-.3, .3); t_ = (i + .5) / n; q = r * .92 * math.sqrt(t_); y = top * .30 + top * .62 * math.sqrt(max(0., 1 - t_)); l = g.uniform(*L); w = l * g.uniform(.42, .56); ph = g.uniform(0, 6.28)
        G = np.array([[(x * w * (.22 + .92 * math.sin(min(t * 1.12, 1) * 1.57)), t * l * (1 - .16 * x * x), .30 * l * t * t - .34 * w * (1 - x * x) + (.10 + .40 * t) * w * math.sin(x * 9 + ph + t * 5) * abs(x) ** .7) for x in u] for t in v])
        with k.at(math.cos(a) * q * .82, y - .012, -math.sin(a) * q * .82, ry=math.degrees(a) + 90 + g.uniform(-50, 50)), k.at(rx=g.uniform(-8, 40) + 46 * t_): k.net(G, 'lettuce', lm=0, two=True, uv=np.array([[food(0, 2, (x + 1) / 2, t) for x in u] for t in v]))
    for j, (m, l, w, cs, lift) in enumerate(((dark, .060, .023, ('4a2a3e', '5a3448', '3a2032'), .030), (cori, .030, .015, ('4a8a38', '5c9c42', '3c7430'), .036))):
        for i in range(m): a = i * 2.39996 + j + g.uniform(-.4, .4); q = r * .86 * math.sqrt((i + .5) / m); y = top * .32 + top * .62 * math.sqrt(max(0., 1 - (q / r) ** 2)) + lift; d = nrm(np.array([math.cos(a + g.normal(0, .8)), g.uniform(-.1, .5), -math.sin(a + g.normal(0, .8))])); leaflet(k, (math.cos(a) * q, y - .012, -math.sin(a) * q), d, l * g.uniform(.8, 1.2), w * g.uniform(.85, 1.15), cs[i % 3], (g.normal(0, .3), 1., g.normal(0, .3)))
def foil17(k, edge, c, lift, seed, bed, rings=(.28, .50, .68, .82, .92, 1.)):
    """a crumpled sheet of foil: edge its outline seen from above, c its middle; its rim stands up; bed: the middle and the half axes of the dish it lies in"""
    g = rng(172, seed); E = np.array(cr(np.array([[x, 0, z] for x, z in [*edge, edge[0]]]), 5))[:-1][:, [0, 2]]; m = len(E); E = np.r_[E, E[:1]]; R = [np.tile([[c[0], .012, c[1]]], (m + 1, 1))]; deep = lambda x, z: .010 + .024 * np.clip((np.hypot((x - bed[0]) / bed[2], (z - bed[1]) / bed[3]) - .55) / .42, 0, 1) ** 1.4
    for f in rings: w = g.normal(0, .0042, m); w = np.r_[w, w[:1]]; s = g.normal(0, .0032, (m, 2)); s = np.r_[s, s[:1]]; X, Z = c[0] + (E[:, 0] - c[0]) * f + s[:, 0], c[1] + (E[:, 1] - c[1]) * f + s[:, 1]; R.append(np.stack([X, deep(X, Z) + lift * f ** 6 + np.maximum(w, -.002) * (.5 + f), Z], 1))
    P = np.array(R); T0 = [];                                                                                                          # every small face catches the light by itself
    for j in range(len(P) - 1):
        for i in range(m): T0 += [[P[j, i], P[j + 1, i], P[j + 1, i + 1]], [P[j, i], P[j + 1, i + 1], P[j, i + 1]]]
    V = np.array(T0); N = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); ln = np.linalg.norm(N, axis=1); V, N = V[ln > 1e-9], N[ln > 1e-9] / ln[ln > 1e-9][:, None]; s = np.where(N[:, 1] < 0, -1, 1)[:, None]; N = N * s
    k.add(V.reshape(-1, 3), np.repeat(N, 3, 0), np.zeros((len(V) * 3, 2)), np.array([[3 * i, 3 * i + 1, 3 * i + 2] if s[i, 0] > 0 else [3 * i, 3 * i + 2, 3 * i + 1] for i in range(len(V))]), 'foil17', lm=0)
def fish17(k, a, b, w, y, seed, bits=16):
    """a fish baked in foil and opened: a its head, b its tail; its flesh in two long halves, the bone between them, what it was stuffed with"""
    g = rng(173, seed); a, b = np.array(a, float), np.array(b, float); d = b - a; L = float(np.linalg.norm(d)); ry = -math.degrees(math.atan2(d[1], d[0]))
    with k.at(a[0], y, a[1], ry=ry):
        for side, dz, turn, w1, sk in ((1, .50, -3.5, .62, .62), (-1, -.46, 4.5, .56, .10)):                      # the half that lies nearer, the half that was folded back
            t = np.linspace(.13, 1, 14); q = np.linspace(-1, 1, 8); W_ = w * w1 * np.interp(t, (.13, .28, .55, .85, 1), (.86, 1., .88, .46, .12)); P = np.array([[(L * tt * (1. if side > 0 else .94), .004 + .019 * (1 - v * v) ** .7 * (1.1 - .6 * tt) + .0030 * math.sin(v * 9 + tt * 15 + side) + g.normal(0, .0008), v * ww) for v in q] for tt, ww in zip(t, W_)])
            with k.at(0, 0, dz * w, ry=turn): k.net(P, 'ny17', lm=0, uv=np.array([[cell17(2, 2, tt, np.clip(sk + .30 * v, .02, .98)) for v in q] for tt in t]))
        k.tube([(L * .16, .017, -.004), (L * .55, .015, 0), (L * .96, .008, .002)], [.0036, .0030, .0014], 'mt#a08a6c', n=5)
        k.net(np.array([[(L * (.075 + .085 * math.cos(p) * math.cos(f)), .012 + .015 * math.sin(f) + .0012 * math.sin(p * 5 + f * 6), w * .74 * math.sin(p) * math.cos(f)) for p in np.linspace(0, -6.2832, 14)] for f in np.linspace(-1.2, 1.57, 7)]), 'ny17', lm=0, uv=np.array([[cell17(2, 2, .1 + .5 * i / 13, .055 + .02 * jj / 6) for i in range(14)] for jj in range(7)]))
        for i in range(bits):
            x, z = L * g.uniform(.05, .60), w * g.uniform(-1.05, 1.05); c, s = (('dcd094', (.017, .0030, .012)), ('cdbf80', (.012, .0028, .010)), ('46622a', (.010, .0016, .0026)), ('e2d8aa', (.020, .0034, .009)), ('5c7a34', (.008, .0014, .0022)), ('d6c68a', (.015, .0030, .006)), ('b8361e', (.004, .0016, .003)))[i % 7]
            with k.at(x, .021 + .006 * (1 - (z / w) ** 2) + g.uniform(0, .004), z, ry=g.uniform(0, 360), rx=g.uniform(-18, 18)): TO.ell(k, (0, 0, 0), s, 'mt#' + c, 9, 4)
def bottle17(k):
    """a green bottle nearly 30 cm high under a white cup for a lid; dark drink half way up it, slips of paper to left and right"""
    k.lathe([(.001, .002), (.038, 0), (.0425, .005), (.043, .145)], 'gl#14281a', 24); k.lathe([(.043, .145), (.043, .205), (.040, .224), (.034, .236)], 'gl#2a7a3c', 24); k.lathe([(.0402, .225), (.0418, .227), (.0418, .287), (.0390, .2945), (.001, .2946)], 'pl#eceeed', 26)
    t = np.linspace(0, 2 * np.pi, 25); k.net(np.array([[(r * math.cos(q), .2950, -r * math.sin(q)) for q in t] for r in (.0365, .001)]), 'ny17', lm=0, uv=np.array([[((3 + .25 + .23 * r / .0365 * math.cos(q)) / 4, 1 - (2.75 - .23 * r / .0365 * math.sin(q)) / 3) for q in t] for r in (.0365, .001)]))
    for a0, a1, y0, y1, u0, u1 in ((82, 148, .110, .216, 3.505, 3.70), (224, 262, .118, .216, 3.70, 3.99)):
        q = np.radians(np.linspace(a0, a1, 7)); k.net(np.array([[(.0434 * math.cos(p), y, -.0434 * math.sin(p)) for p in q] for y in (y0, y1)]), 'ny17', lm=0, uv=np.array([[((u0 + (u1 - u0) * i / 6) / 4, 1 - v / 3) for i in range(7)] for v in (2.985, 2.515)]))
def newyear(k):
    P = lambda x, z, y=0., **o: k.at(x, y, z, **o); g = rng(174); big = [(.001, .006), (.112, .006), (.140, .010), (.166, .019), (.182, .025), (.188, .027)]
    # the great dish with a fish in its foil, and the oval white one beyond it with another
    with P(-.168, .022):
        round17(k, big, (0, 0), 44, (2, 2), 'gl#b0503a', a=.143 / .188, b=1.)
    foil17(k, [(-.140, -.157), (-.092, -.156), (-.056, -.115), (.030, -.030), (.066, .030), (.055, .084), (-.036, .169), (-.059, .200), (-.157, .200), (-.201, .175), (-.262, .062), (-.260, -.017), (-.245, -.076), (-.202, -.126)], (-.140, .015), .022, 1, (-.168, .022, .143, .188)); fish17(k, (-.158, -.150), (-.166, .180), .044, .012, 1, 34)
    with P(.340, .005, m=np.diag([.150 / .190, 1, 1, 1])): k.lathe([(.108, 0), (.116, .003), (.172, .017), (.190, .023), (.187, .025), (.120, .008), (.001, .007)], 'gl#f2f3f2', 36); [k.lathe([(r, y), (r + .0022, y + .0008)], 'gl#6f93b8', 36) for r, y in ((.1700, .0202), (.1770, .0222))]
    foil17(k, [(.277, -.155), (.313, -.135), (.402, -.088), (.470, .020), (.480, .100), (.330, .150), (.234, .068), (.180, .040), (.165, -.043), (.185, -.118)], (.320, .000), .022, 2, (.340, .005, .150, .190)); fish17(k, (.255, -.120), (.330, .130), .038, .012, 2, 26)
    for i in range(5): piece(k, (.415 + .012 * i, .030, -.030 + .036 * i), .070, .010, .010, 90 + i, 60 + 14 * i, 0, (1, 2), taper=.2, rough=.03)
    # meat in caramel, twice; wings from the grill, twice
    for x, z, s in ((-.464, -.004, 1), (.627, -.086, 2)):
        with P(x, z): white17(k, .101); pile17(k, 19 if s == 1 else 13, .098, .070, .0165, .0150, (3, 1), s, 7 if s == 1 else 3)
    for x, z, s in ((-.388, -.190, 3), (.371, .263, 4)):
        with P(x, z): white17(k, .099 if s == 3 else .090); pile17(k, 11 if s == 3 else 8, .092, .084, .0245, .0210, (0, 2), s, 4, .030)
    spoon17(k, (-.607, .016, -.034), (-.505, .030, .083))
    # potatoes in wedges on the smaller dish of the same pattern
    with P(-.490, .186): round17(k, [(r * .13 / .188, y * .92) for r, y in big], (0, 0), 36, (2, 2), 'gl#b0503a', a=1., b=.090 / .130)
    for i in range(34): a, q = i * 2.39996, math.sqrt((i + .5) / 34); lay = 1 - q; piece(k, (-.490 + math.cos(a) * q * .100, .020 + .042 * lay + .006 * (i % 3), .186 - math.sin(a) * q * .064), g.uniform(.066, .090), .0135, .0110, 200 + i, g.normal(128, 26), g.normal(0, 7), (1, 2), n=(7, 5), taper=.10, blunt=.36, rough=.03)
    sticks17(k, -.590, .222, 195, .046, '5a3222', 3.)
    # pineapple and green banana on the plate with blue flowers
    with P(-.588, -.156): round17(k, [(.001, .006), (.060, .006), (.076, .010), (.096, .021), (.107, .025), (.110, .026)], (2, 0))
    for i in range(27): lay = i % 3; j = i // 3; piece(k, (-.548 - .0125 * j + g.normal(0, .003), .014 + .0088 * lay, -.170 - .004 * (j % 2) + g.normal(0, .008)), g.uniform(.066, .094), .0072, .0058, 300 + i, 90 + g.normal(0, 10), g.normal(0, 4), None, ('ecd75c', 'e2c748', 'f1e38a', 'e8d168')[i % 4], (4, 5), .15, .35, .03)
    for x0, z0, x1, z1, y in ((-.558, -.112, -.583, -.064, .022), (-.567, -.131, -.603, -.068, .024), (-.577, -.123, -.621, -.072, .015), (-.581, -.138, -.629, -.104, .023), (-.571, -.121, -.606, -.082, .013), (-.590, -.128, -.640, -.092, .013), (-.632, -.113, -.648, -.092, .012)):
        l = math.hypot(x1 - x0, z1 - z0)
        with P((x0 + x1) / 2, (z0 + z1) / 2, y, ry=-math.degrees(math.atan2(z1 - z0, x1 - x0))): k.extrude([(-l / 2, 0), (l / 2, 0), (l / 2 - .004, .0105), (-l / 2 + .004, .0105)], -.0080, .0080, 'mt#' + ('d4c69c', 'cab98a', 'ddd0aa')[int(l * 1e4) % 3], lm=0, bottom=True); k.box(-l / 2 + .001, .0006, .0076, l / 2 - .001, .0098, .0094, 'mt#' + ('6c7a3c', '7d8a48')[int(l * 1e4) % 2], lm=0)
    sticks17(k, -.705, -.118, 164, .036, '6a3c24', 6.)
    # beans
    with P(.054, -.071): white17(k, .097)
    for i in range(62): a, q = i * 2.39996, math.sqrt((i + .5) / 62); r = q * .076; x, z = .054 + math.cos(a) * r, -.071 - math.sin(a) * r; b = g.uniform(0, 3.14); l = g.uniform(.020, .032); y = .017 + .040 * (1 - q ** 1.7) + .004 * (i % 3); dx, dz = math.cos(b) * l, math.sin(b) * l; e = g.normal(0, .004); k.tube([(x - dx, y - e, z - dz), (x, y + .002, z), (x + dx, y + e, z + dz)], .0052, 'mt#' + ('5f9636', '6fa640', '4f8230', '7cb04c')[i % 4], n=5)
    # the great bowl of soup, its ladle
    with P(.074, .156):
        k.lathe([(.044, 0), (.047, .009), (.074, .030), (.099, .062), (.110, .085)][:2], 'gl#e8edf2', 36); pr = [(.047, .009), (.074, .030), (.099, .062), (.110, .0845)]
        for j in range(3): t = np.linspace(j / 3 * 6.28319, (j + 1) / 3 * 6.28319, 13); k.net(np.array([[(r * math.cos(q), y, -r * math.sin(q)) for q in t] for r, y in pr]), 'ny17d', lm=0, uv=np.array([[((3.012 + .976 * i / 12) / 4, 1 - (2.488 - .476 * v) / 3) for i in range(13)] for v in (0, .30, .70, 1.)]))
        k.lathe([(.110, .0845), (.1085, .0865), (.1060, .084), (.0975, .064), (.090, .052)], 'gl#edf1f4', 36); k.lathe([(.1072, .0795), (.1066, .0782)][::-1], 'gl#56789e', 36)
        t = np.linspace(0, 6.28319, 33); k.net(np.array([[(r * math.cos(q), .0655, -r * math.sin(q)) for q in t] for r in (.0985, .055, .001)]), 'ny17d', lm=0, uv=np.array([[cell17(3, 0, .5 + .49 * r / .0985 * math.cos(q), .5 + .49 * r / .0985 * math.sin(q)) for q in t] for r in (.0985, .055, .001)]))
        for i in range(16): a, r = g.uniform(0, 6.28), g.uniform(.01, .084); lump(k, math.cos(a) * r, .0660, math.sin(a) * r, *((.011, .006, .009) if i % 4 == 0 else (.012, .0035, .004)), 'gl#' + ('cdbd7c', '4c4a1e', '3a3c18', 'b04826', '6a5a24')[i % 5], 500 + i, (7, 4), .2, i * 40)
    spoon17(k, (.206, .150, .002), (.020, .066, .106))
    # what one eats from
    for x, z, r, s in ((-.126, -.300, .061, 1), (.097, .353, .063, 2), (.730, .027, .062, 3), (.580, .325, .060, 4)):
        with P(x, z, ry=s * 50): bowl13(k, r, .056)
    with P(-.345, .098): bowl13(k, .0595, .056); k.disc(.0520, .038, 'tea#b5702a', 24)
    spoon17(k, (-.313, .070, -.003), (-.362, .040, .078)); sticks17(k, -.125, -.300, -75, .060, 'c9974c'); sticks17(k, .106, .345, -114, .068, '4a2820', -5.); sticks17(k, -.482, -.318, -106, .002, 'b98240')
    k.tube([(.716, .012, .040), (.752, .120, -.010)], .0036, 'mt#d8a850', n=5); k.tube([(.722, .012, .046), (.764, .118, .000)], .0036, 'mt#d8a850', n=5)
    with P(.177, -.323): round17(k, [(.001, .010), (.048, .010), (.063, .014), (.073, .022), (.086, .034), (.095, .040)], (2, 1), under='gl#e6ddce')
    with P(.336, -.223): k.lathe([(.036, 0), (.040, .008), (.060, .022), (.072, .040)], 'gl#b9cd92', 26); k.lathe([(.072, .040), (.080, .065), (.0775, .066), (.069, .040), (.050, .020), (.001, .012)], 'gl#eff1ec', 26); k.disc(.054, .0235, 'gl#d9d3c0', 22)
    spoon17(k, (.418, .108, -.246), (.330, .030, -.216))
    for x, z, a, t in ((-.013, -.280, 200, 1), (.061, -.296, 210, 1), (.108, -.180, 20, 1), (.468, -.243, 170, 0), (.430, -.165, 40, 1)): cup17(k, x, z, a, t)
    with P(.505, -.300): white17(k, .048)
    with P(.555, .030): k.lathe([(.030, 0), (.034, .004), (.050, .020), (.054, .026), (.052, .027), (.034, .008), (.001, .006)], 'gl#3a9088', 24); [piece(k, (g.normal(0, .015), .016 + .005 * (i % 3), g.normal(0, .015)), .036, .007, .006, 400 + i, g.uniform(0, 180), 0, None, ('ecd75c', 'f1e38a')[i % 2], (4, 5), .15, .35, .03) for i in range(8)]
    with P(-.060, -.190, ry=8): bottle17(k)
    # greens: a great heap at the southern end, a bowl of them at the other
    with P(-.700, .150): k.lathe([(.080, 0), (.086, .003), (.132, .022), (.145, .034), (.142, .036), (.090, .010), (.001, .008)], 'gl#eef0ee', 30)
    with P(-.700, .150, .012): greens17(k, 58, .150, .100, 1, (.050, .080), 34, 70)
    with P(.455, .187): white17(k, .092)
    with P(.455, .187, .008): greens17(k, 20, .092, .060, 2, (.034, .054), 3, 40, '5f8f3a')
    # paper napkins in their sleeves, half a lime
    for x, z, a, l, w_, lab in ((.695, -.262, 4, .135, .165, 1), (-.255, -.280, 41, .150, .135, 0), (-.400, .335, 12, .135, .130, 0)):
        with P(x, z, ry=a): k.box(-l / 2, .0006, -w_ / 2, l / 2, .010, w_ / 2, 'pa#f3f4f4', r=.003, lm=0); k.box(-l / 2 - .012, .0004, -w_ / 2 - .006, l / 2 + .010, .0108, w_ / 2 + .006, 'glass', lm=0); (k.box(-l * .36, .0110, w_ * .12, -l * .06, .0114, w_ * .46, 'pa#3a5fb4', lm=0), k.box(-l * .33, .0114, w_ * .17, -l * .09, .0117, w_ * .27, 'pa#e8ecf4', lm=0)) if lab else None
    lump(k, -.256, .012, -.149, .023, .011, .018, 'gl#a3a862', 77, (11, 6), .08, 30)
