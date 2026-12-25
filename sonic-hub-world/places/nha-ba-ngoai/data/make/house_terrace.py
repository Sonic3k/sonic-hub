"""The terrace on the roof of the kitchen, at the head of the stair, and what lies round it, after one photograph of about 2000: worn red tiles, a parapet of cement gone black with rain, a pillar with a pot on it,
a dark red post, a crowd of plants among bamboo canes; beyond the rail a steel water tank and a long cream building with brown louvred shutters. Where in the house it lies, and everything the picture does not show, is guessed."""
from house_things import *
M.update(redtile=dict(map='roofred', color='#ffffff', tile=[1., 1.], rough=.86), stained=dict(map='parapet', nmap='concrete_n', color='#ffffff', tile=[2., 1.], rough=.95, nk=.6), shutc=pic('shutters', .7), shuto=pic('shutters_open', .7), ngoi=dict(map='m_ngoi', color='#ffffff', tile=[1.3, 1.3], rough=.9), tinroof=dict(map='tin', nmap='tin_n', color='#a8a49a', tile=[.9, .9], rough=.7, nk=.8), steel=dict(color='#c9cdd0', rough=.24, metal=.9), shell=dict(color='#2a2a2a', rough=1., hidden=True), pvc=dict(color='#9aa3a6', rough=.5))
def leaf6(P, N, T, o, d, n, l, w, fold=.12, droop=.2):
    """one leaf with a fold down its middle: from o along d, facing n"""
    d, n = nrm(np.asarray(d, float)), nrm(np.asarray(n, float)); s = nrm(np.cross(d, n)); n = np.cross(s, d); m = len(P)
    for t, q in ((0, 0), (.30, .82), (.62, 1.), (1., 0)):
        c = o + d * l * t - np.array([0, droop * l * t * t, 0])
        if q == 0: P.append(c); N.append(n)
        else: P += [c - s * w * q + n * fold * w, c, c + s * w * q + n * fold * w]; N += [nrm(n + s * fold * 2), n, nrm(n - s * fold * 2)]
    T += [[m, m + 2, m + 1], [m, m + 3, m + 2], [m + 1, m + 2, m + 5], [m + 1, m + 5, m + 4], [m + 2, m + 3, m + 6], [m + 2, m + 6, m + 5], [m + 4, m + 5, m + 7], [m + 5, m + 6, m + 7]]
def leaves_(k, L, cols):
    """L: [(o, d, n, length, half width, which colour)] all at once, a mesh a colour"""
    for i, c in enumerate(cols):
        P, N, T = [], [], []; [leaf6(P, N, T, *l[:5]) for l in L if l[5] % len(cols) == i]
        if P: k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#' + c, lm=0)
def bush(k, h, r, seed, limbs=6, each=9, l=.11, w=.034, cols=('5f8f3a', '74a34a', '4f7f32', '8ab45a'), bark='mt#6a5a48', foot=.30, stem=.016):
    """a shrub: limbs that fork from low down, twigs, a leaf at every joint turned to the light"""
    g = rng(seed); L = []
    for i in range(limbs):
        a = i * 2.4 + g.normal(0, .3); e = np.array([math.cos(a) * r * g.uniform(.5, 1.), h * g.uniform(.62, 1.05), math.sin(a) * r * g.uniform(.5, 1.)]); b = np.array([math.cos(a) * .02, foot * .5, math.sin(a) * .02]); Q = cr([(0, 0, 0), b, (b + e) / 2 * [.8, 1.05, .8], e], 4); k.tube([tuple(q) for q in Q], list(np.linspace(stem, stem * .30, len(Q))), bark, n=6)
        for j in range(4, len(Q)):
            for _ in range(2): d = nrm(g.normal(0, 1, 3) + [math.cos(a), .5, math.sin(a)]); q1 = Q[j] + d * g.uniform(.10, .24) * r * 1.2; k.tube([tuple(Q[j]), tuple(q1)], [stem * .30, stem * .16], bark, n=3, caps=False); [L.append((Q[j] + (q1 - Q[j]) * g.uniform(.3, 1.), nrm(d + g.normal(0, .7, 3) + [0, -.1, 0]), nrm(np.array([0, 1., 0]) + g.normal(0, .35, 3)), l * g.uniform(.7, 1.2), w * g.uniform(.8, 1.15), int(g.integers(8)))) for _ in range(each)]
    leaves_(k, L, cols)
def fernery(k, h, r, n, seed, c=('a9b84a', '8fa83e', 'bcc45e')):
    """the feathery asparagus: long wires bent over by their own green"""
    g = rng(seed); P, N, T = [[] for _ in c], [[] for _ in c], [[] for _ in c]
    for i in range(n):
        a = i * 2.4; q = r * g.uniform(.35, 1.); hh = h * g.uniform(.6, 1.05); S = cr([(0, 0, 0), (math.cos(a) * q * .25, hh * .7, math.sin(a) * q * .25), (math.cos(a) * q * .7, hh, math.sin(a) * q * .7), (math.cos(a) * q * 1.15, hh * .72, math.sin(a) * q * 1.15)], 5); k.tube([tuple(p) for p in S], .0018, 'mt#8a9a4a', n=3, caps=False); z = i % len(c)
        for j in range(4, len(S)):
            for _ in range(5): d = nrm(g.normal(0, 1, 3) * [1, .45, 1]); o = S[j] + g.normal(0, .012, 3); s = nrm(np.cross(d, [0, 1., .1])) * .010; L = g.uniform(.05, .11); m = len(P[z]); P[z] += [o - s, o + s, o + d * L + s * .4 - [0, L * .2, 0], o + d * L - s * .4 - [0, L * .2, 0]]; N[z] += [(0, 1, 0)] * 4; T[z] += [[m, m + 1, m + 2], [m, m + 2, m + 3]]
    [k.add(P[z], N[z], np.zeros((len(P[z]), 2)), T[z], 'leafy#' + c[z], lm=0) for z in range(len(c)) if P[z]]
def umbrellas(k, h, r, n, seed):
    """schefflera: whorls of seven shining leaves, one above another"""
    g = rng(seed); L = []
    for i in range(n):
        a = i * 2.4; q = r * math.sqrt((i + .5) / n); o = np.array([math.cos(a) * q, h * g.uniform(.42, 1.), math.sin(a) * q]); k.tube([(0, 0, 0), tuple(o * [.45, .6, .45]), tuple(o)], [.010, .008, .004], 'mt#5f7a3a', n=5, caps=False)
        for j in range(7): b = j / 7 * 6.283 + i; d = np.array([math.cos(b), g.uniform(-.25, .05), math.sin(b)]); L.append((o + d * .02, d, (0, 1., 0), g.uniform(.12, .16), .030, i))
    leaves_(k, L, ('3f7a34', '4f8a3e', '35692e'))
def canes(k, P):
    """bamboo canes stuck in for the plants to climb"""
    for x, z, h, dx, dz in P: k.tube([(x, 0, z), (x + dx * .5, h * .5, z + dz * .5), (x + dx, h, z + dz)], [.013, .012, .010], 'mt#8f7f5c', n=7); [k.ball(x + dx * t, h * t, z + dz * t, .0150, 'mt#7a6a48', 7, 4, .5) for t in np.arange(.14, .98, .17)]
def desertrose(k):
    """a bowl of brown clay, two bare stems out of a swollen foot, a few leaves at their tips"""
    k.lathe([(.001, 0), (.11, 0), (.12, .012), (.165, .06), (.175, .115), (.190, .122), (.190, .142), (.172, .142), (.165, .115)], 'mt#7a5644', 24); k.disc(.166, .118, 'mt#4a3b2c', 20); TO.ell(k, (0, .15, 0), (.045, .055, .045), 'mt#b8b09a', 12, 8); L = []; g = rng(4)
    for e in ((-.06, .72, .10), (-.38, .40, -.12)): e = np.array(e); Q = cr([(0, .16, 0), e * [.35, .45, .35] + [0, .08, 0], e], 4); k.tube([tuple(q) for q in Q], list(np.linspace(.022, .009, len(Q))), 'mt#b0a890', n=8); [L.append((e, nrm(np.array([math.cos(i * 1.05), .55, math.sin(i * 1.05)])), (0, 1., 0), .085 * g.uniform(.7, 1.1), .020, i)) for i in range(8)]
    leaves_(k, L, ('5f8f4a', '78a55a'))
def tank(k):
    """the water tank of ribbed steel on a block, a domed lid, a plain blue band; before it a grey pipe with its mouth to the east"""
    k.box(-.50, 0, -.50, .50, 1.05, .50, 'cast#c9bfa8', lm=12); pr = [(.001, 1.05), (.575, 1.05)]
    for i in range(12): y = 1.09 + i * .105; pr += [(.575, y), (.588, y + .018), (.575, y + .036)]
    k.lathe(pr + [(.575, 2.40), (.590, 2.41), (.588, 2.43), (.40, 2.555), (.20, 2.60), (.19, 2.66), (.17, 2.68), (.001, 2.69)], 'steel', 34); k.lathe([(.5905, 1.74), (.5925, 1.745), (.5925, 2.02), (.5905, 2.025)], 'gl#2a4690', 34)
    with k.at(-.36, 0, -.92): k.tube([(0, 0, 0), (0, 2.02, 0), (.03, 2.12, 0), (.10, 2.16, 0), (.26, 2.16, 0)], .056, 'pvc', n=14, caps=False); k.tube([(.245, 2.16, 0), (.265, 2.16, 0)], .064, 'pvc', n=14); k.cyl((.262, 2.16, 0), (.264, 2.16, 0), .050, 'mt#15181a', n=14)
def longhouse(k, z, y0, y1, x0=-9., x1=9.):
    """the cream building across the way: flat pillars, a ledge under and over each row of windows, brown shutters, some open on white bars"""
    c = 'pt#e2cd9c'; face(k, 'N', z, x0, x1, c, y0=y0, y1=y1, lm=10); g = rng(8)
    for i in range(7): x = x0 + i * 3.; k.box(x - .21, y0, z - .16, x + .21, y1, z, 'pt#ead9b0', lm=8)
    for r, y in enumerate((1.32, 4.90, 8.48)):
        k.box(x0, y - .30, z - .24, x1, y - .10, z, 'pt#d9c79c', lm=8); k.box(x0, y + 1.72, z - .20, x1, y + 1.92, z, 'pt#e0cfa4', lm=8)
        for i in range(6):
            a = x0 + i * 3. + .28; b = a + 2.44
            if y + 1.6 < y1: k.quad((b, y, z - .05), (a, y, z - .05), (a, y + 1.60, z - .05), (b, y + 1.60, z - .05), 'shuto' if (i + r) % 3 == 0 else 'shutc', [[0, 0], [1, 0], [1, 1], [0, 1]], 24); k.box(a - .05, y - .05, z - .09, b + .05, y, z, 'mt#6a4026', lm=0)
def terrace(k, p):
    import house_make as D
    W, UP, UH, T = D.W, D.UP, D.UH, D.T; x0, z0, x1, z1 = -W, D.HALL[3] + T, W, 14.2; dT = D.DT; u = UP; at = k.at; ow = 'cast#d9cba6' if p < 'e' else 'cast#e6dcc0'
    k.box(x0 - .14, 2.955, z0 - T + .02, x1 + .14, u - .004, z1 + .14, 'dull', lm=2); floor(k, (x0, z0, x1, z1), 'redtile', u, lm=52)
    # the wall of the stair, seen from here, its door laid back against it, a bulb over it
    face(k, 'S', z0, x0 - .14, x1 + .14, ow, [dT], y0=u, y1=UH + .42); k.box(x0 - .20, UH + .42, z0 - .30, x1 + .20, UH + .50, z0 + .06, 'stained', lm=14); k.box(dT[0] - .10, dT[3] + .10, z0, dT[1] + .34, dT[3] + .17, z0 + .55, 'stained', lm=20); k.box(dT[0], u - .10, z0 - T, dT[1], u + .012, z0 + .03, 'yardcement', lm=20)
    with at(dT[1] + .01, u + .02, z0 + .045, ry=0): m = 'mt#5a4030'; k.box(0, 0, -.018, .80, 2.03, .018, m, r=.004); [k.box(a, b, .018, c, d, .026, m, r=.003, lm=0) for a, b, c, d in ((.02, .02, .78, .14), (.02, .92, .78, 1.02), (.02, 1.91, .78, 2.01), (.02, .02, .10, 2.01), (.70, .02, .78, 2.01), (.37, .14, .43, 1.91))]; k.box(.70, 1.00, .026, .74, 1.12, .040, 'steelm', r=.004, lm=0)
    with at(-.55, u + 2.42, z0): k.box(-.05, -.04, 0, .05, .04, .05, 'pl#d9d6c8', r=.006, lm=0); k.tube([(0, 0, .05), (0, .03, .12), (0, -.01, .17)], .008, 'black', n=6); k.ball(0, -.055, .17, .036, 'bulb', 14, 10); k.lamp('bulbt', 0, (0, -.055, .17), r=.036)
    # the parapets
    for a, b in ((x1, x1 + .14), (x0 - .14, x0)): k.box(a, u - .02, z0, b, u + .98, z1 + .14, 'stained', lm=26, r=.012)
    k.box(x0, u - .02, z1, x1, u + .52, z1 + .14, 'stained#e2e2dc', lm=26, r=.012); k.box(x0, u + .94, z1 - .02, x1, u + 1.07, z1 + .16, 'yardcement#f2eee4', r=.012, lm=24)
    for i in range(29): x = x0 + .06 + i * .116; k.cyl((x, u + .52, z1 + .07), (x, u + .94, z1 + .07), .0065, 'pl#e4e1d6', n=6)
    k.cyl((x0, u + .60, z1 + .07), (x1, u + .60, z1 + .07), .007, 'pl#e4e1d6', n=6); k.cyl((x0, u + .86, z1 + .07), (x1, u + .86, z1 + .07), .007, 'pl#e4e1d6', n=6); [k.tube([(x0 + .29 + i * .464 + .085 * math.cos(t), u + .73 + .085 * math.sin(t), z1 + .07) for t in np.linspace(0, 6.283, 15)], .005, 'pl#e4e1d6', n=5) for i in range(7)]
    # the pillar and its pot, the post, wires
    k.box(1.22, u, 12.56, 1.67, u + 1.03, 13.02, 'yardcement#e6e4de', r=.012, lm=26)
    with at(1.44, u + 1.03, 12.79): k.lathe([(.001, 0), (.095, 0), (.105, .02), (.085, .05), (.10, .07), (.165, .16), (.185, .205), (.215, .215), (.215, .240), (.185, .240), (.170, .20)], 'mt#c4c2b8', 8); k.disc(.17, .205, 'mt#4a3b2c', 14); D.plantin(k, 'spider', .215, rng(5))
    k.box(1.50, u, 14.02, 1.565, u + 3.2, 14.085, 'mt#5a2024', r=.006, lm=0); k.cyl((1.28, u + 1.07, 14.14), (1.28, u + 3.0, 14.14), .020, 'pvc', n=8); [k.cyl(a, b, .0024, 'black', n=4) for a, b in (((1.53, u + 3.05, 14.05), (-1.60, u + 2.7, z0)), ((1.53, u + 2.6, 14.05), (1.60, u + 2.55, z0)), ((x0 - .1, u + 2.3, z1), (1.53, u + 2.9, 14.05)))]
    with at(1.20, u, 11.92, ry=40): desertrose(k)
    # the green: at the back and the west side, as thick as the picture has it
    pots = lambda x, z, r, h, c: bigpot_(k, x, u, z, r, h, c)
    pots(.32, 13.52, .19, .30, '7a5644'); pots(-.12, 13.92, .15, .26, '8a5a40'); pots(-.72, 13.62, .24, .36, 'a8a49a'); pots(-1.22, 12.92, .20, .28, '7a4a38'); pots(-.40, 12.92, .16, .24, '8f8a7c'); pots(.10, 12.98, .14, .22, 'a0644a'); pots(-1.36, 13.70, .20, .32, '6a6a64'); pots(.72, 13.88, .15, .24, '9a6a50'); pots(-1.40, 12.20, .15, .24, 'a0644a'); pots(1.46, 11.20, .14, .22, '8a5a40')
    with at(.32, u + .28, 13.52): fernery(k, .86, .46, 30, 11)
    with at(-1.36, u + .30, 13.70): fernery(k, .72, .36, 20, 12, ('8fa83e', '7f9a38'))
    with at(-.12, u + .24, 13.92): g = rng(31); [k.tube([(0, 0, 0), (math.cos(a) * .03, .55 * q, math.sin(a) * .03), (math.cos(a) * .10 * q, 1.25 * q, math.sin(a) * .10 * q)], .0065, 'mt#4f7a3e', n=5) for a, q in zip(g.uniform(0, 6.28, 9), g.uniform(.7, 1.15, 9))]; [k.tube([(math.cos(a) * .06, y, math.sin(a) * .06), (math.cos(a) * .13, y + .12, math.sin(a) * .13), (math.cos(a) * .15, y + .30, math.sin(a) * .15)], .0045, 'mt#5a8646', n=4) for a, y in zip(g.uniform(0, 6.28, 34), g.uniform(.45, 1.15, 34))]
    with at(-.72, u + .32, 13.62): bush(k, 1.42, .62, 41, 7, 7, .125, .042, foot=.5, stem=.020)
    with at(-1.22, u + .26, 12.92): umbrellas(k, .62, .30, 15, 6)
    with at(-.40, u + .22, 12.92): bush(k, .52, .30, 42, 5, 4, .055, .020, ('6f8f5a', '7fa066', '5f7f4a'), 'mt#6a7a4a', .1, .007)
    with at(.10, u + .20, 12.98): bush(k, .46, .26, 43, 5, 4, .055, .020, ('6f8f5a', '8a9a5a', '5f7f4a'), 'mt#7a5a4a', .1, .007); petals(k, (.10, .50, .02), (.2, 1, .1), .030, .035, 6, 'leafy#d9587a', .6, .6, 3)
    with at(.72, u + .22, 13.88): D.plantin(k, 'spider', .02, rng(9))
    pots(-.42, 13.36, .13, .22, '8f5a44')
    with at(-.42, u + .20, 13.36): bush(k, .92, .34, 47, 5, 4, .085, .026, ('84a84e', '6f9a40', '9ab85e'), 'mt#7a6a4a', .3, .010)
    with at(-1.40, u + .22, 12.20): D.plantin(k, 'croton', .02, rng(10))
    with at(1.46, u + .20, 11.20): D.plantin(k, 'mandarin', .02, rng(12))
    with at(0, u, 0): canes(k, ((.28, 13.40, 2.10, .05, .02), (-.30, 13.52, 2.45, .16, -.05), (-1.02, 13.30, 2.30, -.10, .04), (-1.30, 13.42, 2.55, -.06, .02), (-1.18, 13.95, 2.20, .05, .0), (-.55, 13.98, 1.9, -.04, .02)))
    for q in ((x0 - .14, u - .1, z0, x0, u + 1.0, z1 + .2), (x1, u - .1, z0, x1 + .14, u + 1.0, z1 + .2), (x0, u - .1, z1, x1, u + 1.1, z1 + .2), (1.22, u, 12.56, 1.68, u + 1.3, 13.02), (-1.68, u, 12.62, .56, u + 1.2, 14.2), (.50, u, 13.62, 1.68, u + 1.0, 14.2)): k.solid(q[:3], q[3:])
def bigpot_(k, x, y, z, r, h, c):
    with k.at(x, y, z): k.lathe([(.001, 0), (r * .66, 0), (r * .70, .008), (r * .90, h * .55), (r * 1.00, h * .86), (r * 1.08, h * .90), (r * 1.10, h * .98), (r * 1.04, h), (r * .93, h), (r * .90, h * .88)], 'mt#' + c, 17); k.disc(r * .91, h * .88, 'mt#4a3b2c', 14)
def roofs(k, p):
    """what lies round the terrace, and shells of nothing round the house, so that the day comes in by its openings and not through its walls"""
    import house_make as D
    W, UP, UH, T, KZ, u = D.W, D.UP, D.UH, D.T, D.KIT[3], D.UP; g0, g1 = KZ + T, KZ + 1.25; R = 9.
    # behind the gap: a tiled roof on the one side, a flat one with the tank on the other; the long house beyond
    S = lambda a, b, c, d, m, lm=10: k.quad(a, b, c, d, m, None, lm)
    S((-.62, 3.12, g1 - .10), (-R, 3.12, g1 - .10), (-R, 4.20, 17.6), (-.62, 4.20, 17.6), 'ngoi')
    k.box(-.62, 3.0, g1 - .12, -.46, 4.10, 17.6, 'stained', lm=8); floor(k, (-.46, g1, R, 19.8), 'yardcement', 3.42, lm=10); k.box(-.46, 3.30, g1 - .04, R, 3.62, g1 + .10, 'stained', lm=10); face(k, 'N', 17.6, -R, -.62, 'cast#d9c9a4', y0=3.4, y1=4.9, lm=6)
    with k.at(.62, 3.42, 16.75): tank(k)
    longhouse(k, 19.8, 2., u + 7.6)
    # to the sides: sheet iron to the west, tiles to the east, walls that close the view, lower on the east where the morning comes over
    xw = -W - .14; S((xw, u - .42, g1), (xw, u - .42, 1.), (-5.4, u - .05, 1.), (-5.4, u - .05, g1), 'tinroof'); k.box(-5.6, u - .4, 1., -5.4, u + .9, g1, 'stained', lm=6); S((-5.6, u + .6, g1), (-5.6, u + .6, 1.), (-R, u + 1.5, 1.), (-R, u + 1.5, g1), 'ngoi'); face(k, 'E', -R, 1., 19.8, 'cast#cfbf98', y0=2., y1=u + 5.6, lm=6)
    xe = W + .14; S((xe, u - .55, 1.), (xe, u - .55, g1), (4.7, u + .75, g1), (4.7, u + .75, 1.), 'ngoi'); S((7.7, u - .5, g1), (7.7, u - .5, 1.), (4.7, u + .75, 1.), (4.7, u + .75, g1), 'ngoi'); face(k, 'W', R, 1., 19.8, 'cast#d9cdb4', y0=2., y1=u + 2.5, lm=6)
    for z, y in ((5.2, 2.3), (9.0, 2.3), (12.8, 2.3)): k.quad((-R + .03, u + y, z + 1.2), (-R + .03, u + y, z - .0), (-R + .03, u + y + 1.5, z), (-R + .03, u + y + 1.5, z + 1.2), 'shutc', [[0, 0], [.5, 0], [.5, 1], [0, 1]], 16)
    face(k, 'S', 1., -R, -W - .3, 'cast#d9cba6', y0=2., y1=u + 3.4, lm=6); face(k, 'S', 1., W + .3, R, 'cast#cfc4a8', y0=2., y1=u + 2.9, lm=6)
    # the outer faces of the rooms above, and what lies on them
    for s, f in ((-1, 'W'), (1, 'E')): face(k, f, s * (W + .14), 1., D.HALL[3] + T, 'cast#cdbf9c', y0=u - .6, y1=UH + .42, lm=8)
    r_ = D.ROOFLIGHT; top = UH + .125; E = 1.97; sh = lambda *q: k.box(*q, 'shell', lm=0); [sh(*q) for q in ((-E, top, -.16, r_[0], top + .03, 10.52), (r_[2], top, -.16, E, top + .03, 10.52), (r_[0], top, -.16, r_[2], top + .03, r_[1]), (r_[0], top, r_[3], r_[2], top + .03, 10.52))]
    for s in (-1, 1): a, b = sorted((s * (E - .02), s * E)); sh(a, -.4, -9.9, b, D.SKY + .1, -.16); sh(a, -.4, -.16, b, u - .62, 14.42); sh(a, u - .62, -.16, b, UH + .15, 1.0); c, d = sorted((s * (W + .10), s * (W + .12))); sh(c, u - .62, 1.0, d, UH + .15, 10.5)
    sh(-E, u - .62, .98, -W - .12, UH, 1.); sh(W + .12, u - .62, .98, E, UH, 1.)
