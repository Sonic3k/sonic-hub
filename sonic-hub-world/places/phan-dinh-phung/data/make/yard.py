"""The schoolyard: its paving, the court, the stage, the trees and what stands under them (trunks placed from the all-round picture of 2021 and the pictures from the air; the pair by the old classrooms, those along the row, from photographs)"""
from sk import *; import plants; from things_out import moto, pot, ell; from nhaa import pic, frame, ctr, X0, BAY, slope
GY = 0.
def ground(k, new=False):
    """slabs under the trees, a smoother field for the court, bare earth along the edges"""
    CX0, CX1, CZ0, CZ1 = 8.6, 24.8, 14.2, 50.4; X1_, Z1_ = 73.6, 55.4
    # round trees the slabs leave a square of earth
    H = [(x - .8, z - .8, x + .8, z + .8) for x, z, *_ in TREES if .3 < x < 72 and 1 < z < 54 and not (CX0 - 1 < x < CX1 + 1 and CZ0 - 1 < z < CZ1 + 1)]
    def P(x0, z0, x1, z1, mat, lm=8, holes=(), y=0.): k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, [(a - x0, z1 - d, c - x0, z1 - b) for a, b, c, d in holes if a >= x0 and c <= x1 and b >= z0 and d <= z1], lm=lm)
    P(-.4, 0, X1_, CZ0, 'slabs', 8, H); P(CX1, CZ0, X1_, Z1_, 'slabs', 8, H); P(-.4, CZ0, CX0, Z1_, 'slabs', 8, H); P(CX0, CZ1, CX1, Z1_, 'slabs', 8, H); P(CX0, CZ0, CX1, CZ1, 'court', 8)
    for a, b, c, d in H: k.panel((a - .05, -.05, d + .05), (1, 0, 0), (0, 0, -1), c - a + .1, d - b + .1, 'earth', lm=8); [k.quad((a, -.05, b), (c, -.05, b), (c, 0, b), (a, 0, b), 'kerb', lm=0), k.quad((c, -.05, d), (a, -.05, d), (a, 0, d), (c, 0, d), 'kerb', lm=0)]
    P(-7.4, -14.6, -.4, 43.4, 'drive', 5); P(-7.4, 43.4, -.4, 58, 'drive', 6)
    P(-.4, -14.6, 95, 0, 'drive', 3, y=-.02); P(X1_, 0, 95, 60, 'drive', 2, y=-.02)
    # the lines of the court
    w = .05; y = .006; cx = (CX0 + CX1) / 2; a, b, c, d = cx - 7.2, 16.4, cx + 7.2, 48.2
    def line(p, q, t=w): p, q = np.array(p, float), np.array(q, float); e = nrm(q - p); n = np.array([-e[1], e[0]]) * t / 2; V = [p + n, p - n, q - n, q + n]; k.quad(*[(v[0], y, v[1]) for v in V], 'white', lm=8) if np.cross(np.r_[V[1] - V[0], 0], np.r_[V[3] - V[0], 0])[2] < 0 else k.quad(*[(v[0], y, v[1]) for v in V[::-1]], 'white', lm=8)
    for p, q in (((a, b), (c, b)), ((a, d), (c, d)), ((a, b), (a, d)), ((c, b), (c, d)), ((a, (b + d) / 2), (c, (b + d) / 2))): line(p, q)
    def ring(x, z, r, t0=0, t1=360, n=28):
        t = np.radians(np.linspace(t0, t1, n + 1)); [line((x + r * math.cos(u), z + r * math.sin(u)), (x + r * math.cos(v), z + r * math.sin(v))) for u, v in zip(t[:-1], t[1:])]
    ring(cx, (b + d) / 2, 1.8); 
    for z, s in ((b, 1), (d, -1)): line((cx - 1.8, z), (cx - 1.8, z + s * 5.8)); line((cx + 1.8, z), (cx + 1.8, z + s * 5.8)); line((cx - 1.8, z + s * 5.8), (cx + 1.8, z + s * 5.8)); ring(cx, z + s * 5.8, 1.8, 0 if s > 0 else 180, 180 if s > 0 else 360, 14); ring(cx, z + s * 1.4, 6.2, 0 if s > 0 else 180, 180 if s > 0 else 360, 26)
    return cx, b, d
def hoop(k, x, z, s):
    """a board on rusted pipes, its ring and red net (s: which way it faces, +1 south)"""
    with k.at(x, 0, z, ry=0 if s > 0 else 180):
        P = 'mt#7a5138'; [k.tube([(q, 0, -1.55), (q, 2.2, -1.45), (q, 3.0, -1.0), (q * .8, 3.35, -.12)], .045, P, n=7) for q in (-.62, .62)]; k.tube([(0, 0, -1.6), (0, 2.6, -1.35), (0, 3.0, -.7), (0, 3.1, -.1)], .05, P, n=7); [k.cyl((-.62, yy, zz), (.62, yy, zz), .03, P, n=6) for yy, zz in ((.35, -1.54), (2.2, -1.45), (3.02, -.98))]; k.tube([(-.62, 0, -2.3), (-.62, 2.0, -1.46)], .035, P, n=6); k.tube([(.62, 0, -2.3), (.62, 2.0, -1.46)], .035, P, n=6)
        k.box(-.9, 2.92, -.05, .9, 3.98, -.01, 'mt#2c3440', skip='Z', lm=0); pic(k, -.9, 2.92, .9, 3.98, 'hoop', -.009, 20); t = np.linspace(0, 2 * np.pi, 21)[:-1]; k.tube([(.23 * np.cos(q), 3.05, .26 + .23 * np.sin(q)) for q in t], .012, 'mt#b8481f', n=5, closed=True, caps=False); k.box(-.06, 2.98, -.01, .06, 3.07, .05, 'mt#b8481f', lm=0)
        n = 12; T = np.linspace(0, 2 * np.pi, n + 1); R = [(.225, 3.04), (.18, 2.86), (.145, 2.66), (.15, 2.56)]; G = np.array([[(r * np.cos(q), yy, .26 + r * np.sin(q)) for q in T] for r, yy in R]); k.net(G, 'net', two=True, lm=0, uv=np.array([[(q * .2, -yy) for q in T] for r, yy in R]))
        k.solid((-.7, 0, -1.7), (.7, 2.2, -1.3))
def stage(k, posters='07'):
    """the platform before the entrance, three broad steps round it; the blue book over the arch, the two great posters"""
    xc = ctr(9); W, D = 5.7, 4.5; R = 1.1; h = .13
    for i in range(3):
        g = .36 * i; a, b, z = W + g, W + g, D + g; r = R + g * .6; th = np.radians(np.linspace(0, 90, 7)); O = [(xc - a, .0), (xc + a, .0)] + [(xc + a - r + r * math.cos(t), z - r + r * math.sin(t)) for t in th] + [(xc - a + r - r * math.sin(t), z - r + r * math.cos(t)) for t in th]
        y1 = .39 - i * h; k.extrude(O, y1 - h, y1, 'terrazzo', lm=9, top=True, side='stept')
    with k.at(xc, 0, 0): k.box(-1.55, 0, -.5, 1.55, .39, .02, 'terrazzo', skip='yz', lm=8); pic(k, -.60, 3.52, .60, 4.46, 'crest', .16, 40); k.box(-.40, 3.7, .09, .40, 4.3, .15, 'mt#20317f', lm=0); poly(k, [(-1.55, 3.34)] + [(-1.55, 3.05), (1.55, 3.05)] + arcpts(-1.55, 1.55, 3.34, 3.98, 12)[::-1][:-1], [], 'yel#c98f3c', -.10, lm=8); k.box(-1.55, 2.98, -.14, 1.55, 3.06, -.04, 'mt#8a8270', lm=0)
    for s, m in ((-1, 'posterA'), (1, 'posterB')):
        with k.at(xc + s * BAY, 0, 0): pic(k, -1.42, 1.06, 1.42, 3.66, m, .10, 26); k.box(-1.45, 1.03, .04, 1.45, 3.69, .098, 'mt#b8b4a8', skip='Z', lm=0)
def garden(k):
    """west of the stage: a bed in a low kerb, the bust on its granite plinth, the flagstaffs, a tall palm"""
    x0, x1, z0, z1 = 23.6, 35.0, .5, 3.6; k.box(x0, 0, z1 - .16, x1, .34, z1, 'granite', lm=6); k.box(x0, 0, z0, x0 + .16, .34, z1, 'granite', lm=6); k.box(x1 - .16, 0, z0, x1, .34, z1, 'granite', lm=6); k.box(x0 + .16, .0, z0, x1 - .16, .26, z1 - .16, 'earth', skip='y', lm=6); k.solid((x0, 0, z0 - .5), (x1, 1.2, z1))
    plants.bush(k, x0 + .3, z0 + .2, 32.6, z1 - .3, .2, .72, 190, 'fine', .42, 3); plants.bush(k, 32.4, 1.9, x1 - .2, z1 - .25, .2, .45, 70, 'fine', .34, 5, '#e8d2dc')
    with k.at(33.9, 0, 1.55):
        k.box(-.34, .2, -.3, .34, 1.62, .3, 'granite', r=.02, lm=12); k.box(-.42, .2, -.38, .42, .42, .38, 'granite', r=.02, lm=8); k.box(-.17, 1.05, .30, .17, 1.27, .315, 'mt#a8683f', lm=0); bz = 'mt#55534f'
        k.at_ = None; ell(k, (0, 1.80, 0), (.30, .22, .19), bz, 16, 8); ell(k, (0, 2.02, .01), (.095, .16, .10), bz, 12, 8); ell(k, (0, 2.22, .03), (.128, .175, .145), bz, 16, 11); ell(k, (0, 2.20, .16), (.024, .045, .03), bz, 8, 6); k.lathe([(.150, 2.30), (.165, 2.33), (.150, 2.40), (.09, 2.43), (1e-3, 2.44)], bz, 18)
    for x, h in ((29.6, 7.2), (27.9, 5.4), (31.3, 5.4)):
        k.cyl((x, .2, 2.6), (x, h, 2.6), .035, 'me#b9babb', n=8, caps=False); k.ball(x, h + .04, 2.6, .06, 'me#c9cacb', 8, 6)
    x, y = 29.6, 7.1; k.sheet(lambda u, v: np.array([x + .04 + u * .62 + .05 * np.sin(v * 5 + u * 3), y - v * 1.15 - u * (.75 + .35 * v), 2.6 + .11 * np.sin(u * 7 + v * 2)]), 8, 8, 'redflag', lm=0, two=False)
    palm_(k, 25.75, 2.6, 0, 12.2, 9)
def palm_(k, x, z, y, h, seed):
    rng = np.random.default_rng(seed); k.tube([(x, y, z), (x + .03, y + h * .3, z), (x + .02, y + h * .7, z + .04), (x + .05, y + h, z + .06)], [.17, .13, .125, .10], 'limebark#c9bfa6', n=9); plants.palm(k, x + .05, z + .06, y + h - .6, .6, 13, 2.5, seed, (0, 0), .09)
def bench(k, x, z, ry=0):
    """a cement bench with a back"""
    with k.at(x, 0, z, ry=ry): c = 'mt#d3cfc4'; k.box(-.62, .38, -.18, .62, .45, .22, c, r=.01, lm=0); k.box(-.62, .52, -.27, .62, .86, -.21, c, r=.01, lm=0); [k.box(q, 0, -.24, q + .07, .86 if j else .38, -.18 if j else .16, c, lm=0) for q in (-.5, .43) for j in (0, 1)]; k.solid((-.62, 0, -.28), (.62, .8, .22))
def bonsai(k, x, z, r=.34, h=.9, seed=1, tint='#ffffff'):
    with k.at(x, 0, z): k.lathe([(1e-3, 0), (r * .8, 0), (r * .95, .1), (r * 1.1, .30), (r * 1.15, .34), (r * .95, .34), (r * .9, .28), (1e-3, .28)], 'mt#c7c2b6', 12); k.tube([(0, .28, 0), (.05, .28 + h * .3, .02), (-.03, .28 + h * .55, 0)], .03, 'bark', n=5)
    rng = np.random.default_rng(seed); p, d = plants.blob(rng, 26, (x - .03, .28 + h * .78, z), (r * 1.05, h * .34, r * 1.05)); plants.cards(k, p, d, .30, 'fine', rng, tint)
# x, z, height, trunk's radius, crown's radius, lean (x, z), how high it forks, kind, tint, seed
TREES = [
 (46.4, 34.0, 23., .62, 8.8, (1.6, -1.2), 4.2, 'k'), (45.6, 39.6, 20., .42, 6.0, (.4, .6), 7.0, 'k'), (56.6, 40.2, 22., .56, 7.4, (.6, .4), 6.6, 'k'), (57.8, 33.8, 19., .38, 5.4, (-.5, .3), 6.2, 'k'), (46.2, 23.8, 20., .40, 6.4, (-.6, -.4), 5.6, 'k'), (57.4, 24.2, 21., .44, 6.2, (.5, -.5), 6.6, 'k'), (57.6, 16.4, 19., .40, 6.0, (-1.0, -.6), 5.4, 'k'), (65.6, 27.0, 20., .46, 5.6, (.4, .8), 7.0, 'k'), (66.4, 9.0, 18., .40, 5.4, (-.6, .4), 6.0, 'k'),
 (37.0, 39.8, 20., .40, 6.2, (-1.2, .4), 5.4, 'k'), (35.4, 34.6, 21., .44, 6.4, (.7, -.3), 4.8, 'k'), (34.4, 28.4, 18., .34, 5.4, (-.4, -.6), 6.0, 'k'), (33.8, 48.6, 21., .46, 6.6, (1.8, .3), 7.4, 'k'), (31.2, 46.6, 22., .48, 6.6, (-1.4, .6), 7.6, 'k'), (27.0, 11.2, 17., .36, 6.0, (-.4, .4), 5.4, 'k'), (36.6, 13.4, 18., .34, 5.8, (.5, .4), 5.8, 'k'),
 (3.4, 30.4, 19., .44, 6.6, (-1.6, -.8), 5.2, 'k'), (4.6, 16.6, 18., .46, 6.0, (1.0, .6), 5.6, 'k'), (-2.6, 41.8, 17., .40, 6.4, (.8, 1.4), 4.2, 'k'), (12.8, 52.4, 15., .24, 4.4, (.2, -.2), 5.4, 'k'), (24.6, 53.0, 16., .28, 4.8, (.3, .2), 5.8, 'k'), (6.4, 6.6, 8.6, .22, 3.7, (.2, .3), 2.4, 'm'), (17.2, 4.6, 5.0, .10, 1.9, (.1, .1), 1.4, 'm'), (52.1, 1.75, 6.2, .10, 2.2, (.3, .5), 2.2, 'p'), (5.6, 41.0, 17., .36, 5.6, (.6, .8), 5.4, 'k')]
SOUTH = [(27.0, 71.0, 16., .34, 5.6, (.2, .3), 5.2, 'k'), (44.6, 74.0, 17., .36, 5.8, (.4, .3), 5.0, 'k'), (33.0, 84.6, 15., .30, 5.2, (.2, .3), 4.6, 'k'), (49.6, 82.4, 11., .22, 4.2, (.2, .2), 3.4, 'm'), (62.6, 71.4, 14., .30, 5.2, (.2, .1), 4.6, 'm'), (20.8, 66.0, 17., .36, 5.0, (.4, .2), 5.6, 'k'), (22.4, 80.0, 15., .32, 4.6, (.2, .2), 5.0, 'k'), (22.0, 104.0, 18., .40, 6.2, (.2, .4), 5.4, 'k'), (38.0, 107.6, 19., .42, 6.4, (.2, .4), 6.0, 'k'), (8.0, 101., 18., .40, 6.0, (.2, .4), 5.4, 'k'), (66., 106.6, 18., .4, 6., (.2, .4), 6., 'k'), (-3., 108., 18., .4, 6., (.2, .4), 6., 'k')]
STREET = [(-10.4, 8, 15., .30, 4.6, (-.4, .2), 5.0, 'k'), (-10.6, 21., 13., .26, 4.0, (-.5, .2), 4.6, 's'), (-10.5, 33.6, 16., .34, 5.0, (-.6, .3), 5.0, 'k'), (-10.8, 52.6, 16., .36, 5.0, (.3, -.6), 4.6, 'k'), (-10.9, 66.0, 14., .30, 4.4, (-.4, .2), 5.0, 's'), (-11.6, 82., 16., .34, 5.0, (-.4, .2), 5.2, 'k'), (-10.6, -8., 15., .3, 4.6, (-.4, .2), 5.0, 'k'), (-17., 14.6, 12., .22, 3.6, (.4, .2), 4.2, 's'), (-17.2, 39., 13., .24, 3.8, (.4, .2), 4.4, 's'), (-17.6, 60., 13., .24, 3.8, (.4, .2), 4.4, 's')]
TINT = dict(k='#ffffff', m='#8fae7a', p='#d2ef9a', s='#e9f0c0')
def tree(k, t, i, dens=1., lime=True):
    """a khaya of the school's age: a trunk whitewashed at the foot, four or five great limbs, leaves in clouds at their ends"""
    x, z, h, rt, rc, lean, hf, kind = t; r = np.random.default_rng(100 + i); top = np.array([x + lean[0], hf, z + lean[1]]); mid = np.array([x + lean[0] * .35 + r.normal(0, .08), hf * .5, z + lean[1] * .35 + r.normal(0, .08)]); base = np.array([x, -.04, z])
    curve = lambda s: (1 - s) ** 2 * base + 2 * s * (1 - s) * mid + s * s * top; hl = 1.15 if lime and rt > .15 else 0; q = np.linspace(0, 1, 7); S = [curve(s) for s in q]; R = [rt * (1.55 if s == 0 else 1.12 if s < .2 else 1 - .22 * s) for s in q]
    if hl: s1 = hl / hf; a = np.array([0, .10 / hf, .3 / hf, s1]); k.tube([tuple(curve(s)) for s in a], [rt * 1.6, rt * 1.32, rt * 1.16, rt * 1.09], 'limebark', n=10, caps=False); b = np.linspace(s1, 1, 7); k.tube([tuple(curve(s)) for s in b], [rt * (1.09 - .27 * (s - s1) / (1 - s1)) for s in b], 'bark', n=10, caps=False)
    else: k.tube([tuple(p) for p in S], R, 'bark', n=8, caps=False)
    n = 5 if rc > 5.5 else 4; P, N = [], []; m0 = .82 * rt
    for j in range(n):
        a = j / n * 2 * np.pi + r.uniform(-.35, .35); f = r.uniform(.50, .78) * (.35 if j == 0 else 1); ym = hf + (h - hf) * r.uniform(.40, .58) * (1.25 if j == 0 else 1); e = np.array([top[0] + math.cos(a) * rc * f, ym, top[2] + math.sin(a) * rc * f]); c = top + (e - top) * [.42, .55, .42] + r.normal(0, .25, 3); L = [(1 - s) ** 2 * (top - [0, .25, 0]) + 2 * s * (1 - s) * c + s * s * e for s in np.linspace(0, 1, 6)]; k.tube([tuple(p) for p in L], [m0 * (.72 - .42 * s) for s in np.linspace(0, 1, 6)], 'bark', n=7, caps=False)
        for g in range(3):
            b = a + (g - 1) * .75 + r.uniform(-.25, .25); u = e + np.array([math.cos(b) * rc * r.uniform(.20, .38), (h - ym) * r.uniform(.25, .72), math.sin(b) * rc * r.uniform(.20, .38)]); k.tube([tuple(e), tuple((e + u) / 2 + r.normal(0, .15, 3)), tuple(u)], [m0 * .30, m0 * .2, m0 * .10], 'bark', n=5, caps=False); rr = rc * r.uniform(.36, .50); p, d = plants.blob(r, int(40 * dens), u, (rr, rr * .66, rr), .3); P.append(p); N.append(d)
        p, d = plants.blob(r, int(26 * dens), e + [0, .3, 0], (rc * .30, rc * .20, rc * .30), .3); P.append(p); N.append(d)
    plants.cards(k, np.concatenate(P), np.concatenate(N), min(2.2, rc * .31) if kind != 'p' else .9, dict(k='broad', m='broad', p='fine', s='long')[kind], r, TINT[kind])
    if rt > .12: k.solid((x - rt, 0, z - rt), (x + rt, 3, z + rt))
def trees(k, L, dens=1.): [tree(k, t, i, dens) for i, t in enumerate(L)]
def things(k, stage_='cu'):
    """benches, pots, the teachers' motorbikes along the east house, the notice board, loudspeakers"""
    for x, z, a in ((48.2, 27.0, 200), (43.4, 30.2, 80), (60.4, 22.0, 270), (54.8, 36.8, 20), (60.8, 31.6, 250), (49.6, 42.2, 150), (54.8, 1.6, 0), (58.6, 1.6, 0), (62.6, 1.6, 0), (66.8, 1.6, 0), (39.6, 25.4, 60)): bench(k, x, z, a)
    for i, z in enumerate((29.0, 32.4, 36.0, 44.6, 48.0, 51.2) if stage_ == 'cu' else (29.0, 32.4, 36.0, 44.6)): bonsai(k, 67.4, z, .36, 1.0, i + 3)
    for i, x in enumerate((56.8, 60.6, 64.6, 69.4)): bonsai(k, x, .85, .3, .8, i + 20)
    k.lathe_ = None
    with k.at(52.1, 0, 1.75): k.lathe([(1.02, 0), (1.05, .06), (1.05, .30), (.98, .34), (.90, .34), (.88, .24)], 'mt#8f4a36', 26); k.disc(.9, .26, 'earth', 22, lm=6); k.solid((-.9, 0, -.9), (.9, .6, .9))
    cols = ('#7a1418', '#20242a', '#8d9298', '#1f3560', '#5a1c1c', '#c7c4bc', '#26402e', '#30343a')
    for i in range(7):
        with k.at(65.9, 0, 29.6 + i * .74, ry=14 + (i * 37 % 9), rz=0): moto(k, cols[i % 8], 'wave' if i % 3 else 'scooter')
        k.solid((65.0, 0, 29.3 + i * .74), (66.8, 1, 29.9 + i * .74))
    with k.at(29.8, 0, 33.4, ry=18): [k.cyl((q, 0, 0), (q, 2.75, 0), .03, 'mt#6d7276', n=6) for q in (-.72, .72)]; k.box(-.76, .72, -.03, .76, 2.88, .02, 'mt#4d5a66', skip='Z', lm=0); pic(k, -.74, .74, .74, 2.86, 'notice', .021, 26); k.solid((-.8, 0, -.1), (.8, 2, .1))
    for x, y, z, ry in ((ctr(8) - BAY / 2, 4.55, .12, 0), (ctr(11) - BAY / 2, 4.55, .12, 0), (67.9, 5.1, 30.4, -90)):
        with k.at(x, y, z, ry=ry): k.tube([(0, 0, 0), (0, 0, .22)], .02, 'mt#5a5f60', n=5); k.at_ = None; horn(k)
    lampost(k, 27.6, 42.4); lampost(k, 41.0, 17.6)
def horn(k):
    with k.at(0, 0, .2, rx=90): k.lathe([(.03, 0), (.05, .06), (.09, .16), (.19, .30), (.20, .31), (.18, .30), (.08, .16), (.02, .04)], 'mt#8b9090', 14)
def lampost(k, x, z, h=6.6):
    k.tube([(x, 0, z), (x, h - .8, z), (x + .15, h - .1, z), (x + .9, h + .15, z)], [.07, .055, .04, .035], 'mt#8a8f8c', n=7); k.box(x + .75, h + .06, z - .10, x + 1.25, h + .16, z + .10, 'mt#a3a7a4', lm=0); k.box(x + .80, h + .035, z - .07, x + 1.2, h + .06, z + .07, 'streetl', lm=0); k.lamp('street', 0, (x + 1.0, h - .08, z), r=.09); k.solid((x - .08, 0, z - .08), (x + .08, 3, z + .08))
def bunting(k):
    """strings of paper flags left from a feast day"""
    r = np.random.default_rng(6); C = ('c8302a', 'e3b52a', '2f6fb0', '3f8a4f', 'd9d5ca')
    for a, b in (((41.6, 7.0, 1.2), (46.0, 6.4, 23.4)), ((41.6, 7.0, 1.2), (36.4, 6.4, 13.2)), ((46.0, 6.4, 23.4), (57.2, 6.6, 16.6))):
        a, b = np.array(a), np.array(b); n = int(np.linalg.norm(b - a) / .42); q = [a + (b - a) * t - [0, 1.0 * 4 * t * (1 - t), 0] for t in np.linspace(0, 1, n + 1)]; k.tube([tuple(p) for p in q[::3] + [q[-1]]], .006, 'mt#d9d5ca', n=3, caps=False); e = nrm((b - a) * [1, 0, 1])
        for i in range(n): p = (q[i] + q[i + 1]) / 2; k.add([p - e * .14, p + e * .14, p - [0, .30, 0] + r.normal(0, .03, 3)], np.tile(np.cross(e, [0, 1, 0]), (3, 1)), np.zeros((3, 2)), [[0, 2, 1]], 'cl#' + C[i % 5]); k.add([p - e * .14, p + e * .14, p - [0, .30, 0]], np.tile(-np.cross(e, [0, 1, 0]), (3, 1)), np.zeros((3, 2)), [[0, 1, 2]], 'cl#' + C[i % 5])
