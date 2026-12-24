"""The schoolyard: its paving, the court, the stage, the trees and what stands under them (trunks placed from the all-round picture of 2021 and the pictures from the air; the pair by the old classrooms, those along the row, from photographs)"""
from sk import *; import plants; from things_out import moto, pot, ell, wheel; from nhaa import pic, frame, ctr, X0, BAY, N as N_, slope, flags3, FLAGC, pane, gleaf
GY = 0.
def ground(k, new=False):
    """cement slabs laid by hand, the ball court one worn skin among them at the same height, bare earth and stones round the trees"""
    CX0, CX1, CZ0, CZ1 = 8.6, 24.8, 14.2, 50.4; X1_, Z1_ = 73.6, 55.4
    def P(x0, z0, x1, z1, mat, lm=8, y=0.): k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, lm=lm, uv0=(x0, -z1))
    P(-.4, 0, X1_, CZ0, 'slabs', 10); P(CX1, CZ0, X1_, Z1_, 'slabs', 10); P(-.4, CZ0, CX0, Z1_, 'slabs', 9); P(CX0, CZ1, CX1, Z1_, 'slabs', 9); P(CX0, CZ0, CX1, CZ1, 'court', 9)
    P(-7.4, -14.6, -.4, 43.4, 'drive', 5); P(-7.4, 43.4, -.4, 58, 'drive', 7)
    P(-.4, -14.6, 95, 0, 'drive', 3, y=-.02); P(X1_, 0, 95, 60, 'drive', 2, y=-.02)
    # the lines of the court
    w = .045; y = .006; cx = (CX0 + CX1) / 2; a, b, c, d = cx - 7.2, 16.4, cx + 7.2, 48.2
    def line(p, q, t=w): p, q = np.array(p, float), np.array(q, float); e = nrm(q - p); n = np.array([-e[1], e[0]]) * t / 2; V = [p + n, p - n, q - n, q + n]; k.quad(*[(v[0], y, v[1]) for v in V], 'courtl', lm=8) if np.cross(np.r_[V[1] - V[0], 0], np.r_[V[3] - V[0], 0])[2] < 0 else k.quad(*[(v[0], y, v[1]) for v in V[::-1]], 'courtl', lm=8)
    for p, q in (((a, b), (c, b)), ((a, d), (c, d)), ((a, b), (a, d)), ((c, b), (c, d)), ((a, (b + d) / 2), (c, (b + d) / 2))): line(p, q)
    def ring(x, z, r, t0=0, t1=360, n=28):
        t = np.radians(np.linspace(t0, t1, n + 1)); [line((x + r * math.cos(u), z + r * math.sin(u)), (x + r * math.cos(v), z + r * math.sin(v))) for u, v in zip(t[:-1], t[1:])]
    ring(cx, (b + d) / 2, 1.8); 
    for z, s in ((b, 1), (d, -1)): line((cx - 1.8, z), (cx - 1.8, z + s * 5.8)); line((cx + 1.8, z), (cx + 1.8, z + s * 5.8)); line((cx - 1.8, z + s * 5.8), (cx + 1.8, z + s * 5.8)); ring(cx, z + s * 5.8, 1.8, 0 if s > 0 else 180, 180 if s > 0 else 360, 14); ring(cx, z + s * 1.4, 6.2, 0 if s > 0 else 180, 180 if s > 0 else 360, 26)
    for i, t in enumerate(TREES):
        if .3 < t[0] < 72 and 1 < t[1] < 54 and t[7] == 'k': pit(k, t[0], t[1], t[3], i)
    fallen(k); return cx, b, d
def hoop(k, x, z, s):
    """a board on bent pipes, once white and gone to rust, its ring and what is left of its net (s: which way it faces, +1 south)"""
    with k.at(x, 0, z, ry=0 if s > 0 else 180):
        P = 'mt#a3917a'; Q = 'mt#8a6a50'; [k.tube([(q, 0, -1.72), (q, 2.0, -1.66), (q, 2.75, -1.46), (q * .96, 3.35, -1.02), (q * .92, 3.62, -.50), (q * .9, 3.66, -.07)], .038, P, n=8) for q in (-.66, .66)]; [k.tube([(q, 2.30, -1.61), (q, 2.62, -.9), (q * .9, 3.0, -.07)], .030, Q, n=7) for q in (-.66, .66)]; [k.cyl((-.66, yy, zz), (.66, yy, zz), .028, m, n=7) for yy, zz, m in ((.32, -1.71), (1.35, -1.68), (2.30, -1.61), (3.35, -1.02)) for m in (Q,)] if False else [k.cyl((-.66, yy, zz), (.66, yy, zz), .028, Q, n=7) for yy, zz in ((.32, -1.71), (1.35, -1.68), (2.30, -1.61), (3.35, -1.02))]
        [k.tube([(q, 0, -2.75), (q, 2.28, -1.62)], .030, Q, n=7) for q in (-.66, .66)]; [k.box(q - .10, 0, zz - .10, q + .10, .05, zz + .10, 'mt#8f8a80', lm=0) for q in (-.66, .66) for zz in (-1.72, -2.75)]
        k.box(-.9, 2.92, -.055, .9, 3.98, -.01, 'mt#4a4c4c', skip='Z', lm=0); pic(k, -.9, 2.92, .9, 3.98, 'hoop', -.009, 20); t = np.linspace(0, 2 * np.pi, 21)[:-1]; k.tube([(.23 * np.cos(q), 3.05, .26 + .23 * np.sin(q)) for q in t], .011, 'mt#9a4a2c', n=5, closed=True, caps=False); k.box(-.06, 2.98, -.01, .06, 3.07, .05, 'mt#9a4a2c', lm=0)
        n = 12; T = np.linspace(0, 2 * np.pi, n + 1); R = [(.225, 3.04), (.18, 2.86), (.145, 2.68)]; G = np.array([[(r * np.cos(q), yy, .26 + r * np.sin(q)) for q in T] for r, yy in R]); k.net(G, 'net', two=True, lm=0, uv=np.array([[(q * .2, -yy) for q in T] for r, yy in R]))
        k.solid((-.7, 0, -1.8), (.7, 2.2, -1.5))
def stage(k, posters='07'):
    """the platform before the entrance, three broad steps round it; the blue book over the arch, the two great posters"""
    xc = ctr(9); W, D = 5.7, 4.5; R = 1.1; h = .13
    for i in range(3):
        g = .36 * i; a, b, z = W + g, W + g, D + g; r = R + g * .6; th = np.radians(np.linspace(0, 90, 9)); O = [(xc - a, .0), (xc + a, .0)] + [(xc + a - r + r * math.cos(t), z - r + r * math.sin(t)) for t in th] + [(xc - a + r - r * math.sin(t), z - r + r * math.cos(t)) for t in th]
        y1 = .39 - i * h; k.extrude(O, y1 - h, y1, 'stagefl' if i == 0 else 'terrapink#d8b8ae', lm=10, top=True, side='stept'); E = np.array(O[2:]); k.tube([(p[0], y1 - .012, p[1]) for p in np.r_[[O[1]], E, [O[0]]]], .014, 'mt#8a4f42', n=5, caps=False)
    with k.at(xc, 0, 0): k.box(-1.57, 0, -.5, 1.57, .39, .02, 'stagefl', skip='yz', lm=8); pic(k, -.62, 3.40, .62, 4.33, 'crest', .17, 40); k.box(-.44, 3.52, .09, .44, 4.16, .16, 'mt#20317f', lm=0); poly(k, [(-1.57, 3.44), (1.57, 3.44)] + arcpts(-1.57, 1.57, 3.60, 4.20, 14)[::-1], [], 'yel#b98a4c', -.10, lm=8)
    for s, m in ((-1, 'posterA'), (1, 'posterB')):
        with k.at(xc + s * BAY, 0, 0): pic(k, -1.54, 1.05, 1.54, 3.63, m, .055, 26); k.box(-1.56, 1.03, .0, 1.56, 3.65, .053, 'mt#b8b4a8', skip='Z', lm=0)
def garden(k):
    """west of the stage: a bed in a low kerb, periwinkles white and pink in it, the bust on its granite plinth, the flagstaffs, a tall palm"""
    x0, x1, z0, z1 = 23.6, 35.0, .5, 3.6; [k.box(*q, 'terrazzo', r=.015, lm=8) for q in ((x0, 0, z1 - .18, x1, .34, z1), (x0, 0, z0, x0 + .18, .34, z1), (x1 - .18, 0, z0, x1, .34, z1))]; k.box(x0 + .16, .0, z0, x1 - .16, .26, z1 - .16, 'earth', skip='y', lm=6); k.solid((x0, 0, z0 - .5), (x1, 1.2, z1))
    plants.bush(k, x0 + .3, z0 + .2, 32.9, z1 - .3, .2, .60, 760, 'fine', .27, 3); plants.bush(k, 32.6, 2.05, x1 - .2, z1 - .25, .2, .50, 260, 'fine', .24, 5); g = np.random.default_rng(8)
    for i in range(260):                                                # the flowers: five petals, a darker eye
        a = i % 3 == 0; x = g.uniform(32.5, x1 - .25) if a else g.uniform(x0 + .5, 32.8); z = g.uniform(2.2, z1 - .2) if a else g.uniform(z0 + .6, z1 - .25); q = .72 if not a else .58; y = .22 + q * math.sin(math.pi * min(1, max(0, (z - z0) / (z1 - z0)))) ** .5 * g.uniform(.82, 1.0); c = ('f3eef0', 'e59ac4', 'f0c4da')[int(g.integers(3))]
        with k.at(x, y, z, ry=g.uniform(0, 360), rx=g.uniform(15, 70)): t = np.linspace(0, 2 * np.pi, 11)[:-1]; P = np.array([(0, .004, 0)] + [((.028 if j % 2 == 0 else .013) * math.cos(b), 0, (.028 if j % 2 == 0 else .013) * math.sin(b)) for j, b in enumerate(t)]); k.add(P, np.tile([0, 1., 0], (11, 1)), np.zeros((11, 2)), [[0, 1 + (j + 1) % 10, 1 + j] for j in range(10)], 'flower#' + c)
    with k.at(33.9, 0, 1.55): bust(k)
    for x, h in ((29.6, 7.4), (28.5, 6.2), (30.7, 6.2)): k.cyl((x, .2, 2.6), (x, h, 2.6), .034, 'me#b9babb', n=9, caps=False); k.ball(x, h + .04, 2.6, .055, 'me#c9cacb', 8, 6)
    x, y = 29.6, 7.3; F = lambda u, v: np.array([x + .04 + u * .66 + .05 * np.sin(v * 5 + u * 3), y - v * 1.15 - u * (.70 + .30 * v), 2.6 + .11 * np.sin(u * 7 + v * 2)]); k.sheet(F, 9, 9, 'redflag', lm=0, two=False)
    a = np.radians(np.arange(10) * 36 + 90); S = [(.50 + (.20 if j % 2 == 0 else .08) * math.cos(b) * 1.0, .50 - (.27 if j % 2 == 0 else .108) * math.sin(b)) for j, b in enumerate(a)]
    for o, fl in ((.006, 0), (-.006, 1)): P = np.array([F(.5, .5)] + [F(*q) for q in S]) + [0, 0, o]; n = [0, 0, 1. if o > 0 else -1.]; T = [[0, 1 + j, 1 + (j + 1) % 10] for j in range(10)]; T = np.array(T); T = T[:, ::-1] if (np.cross(P[T[0][1]] - P[T[0][0]], P[T[0][2]] - P[T[0][0]])[2] > 0) != (o > 0) else T; k.add(P, np.tile(n, (11, 1)), np.zeros((11, 2)), T, 'cl#f2c81e')
    palm_(k, 25.75, 2.6, 0, 12.2, 9)
def palm_(k, x, z, y, h, seed):
    rng = np.random.default_rng(seed); k.tube([(x, y, z), (x + .03, y + h * .3, z), (x + .02, y + h * .7, z + .04), (x + .05, y + h, z + .06)], [.17, .13, .125, .10], 'limebark#c9bfa6', n=9); plants.palm(k, x + .05, z + .06, y + h - .6, .6, 13, 2.5, seed, (0, 0), .09)
def bench(k, x, z, ry=0):
    """a cement bench, polished once: a seat with rounded ends, a back leaning a little, its shoulders cut round, two slab legs"""
    with k.at(x, 0, z, ry=ry):
        c = 'benchc'; W = .74; O = lambda w, h, r: [(-w, 0), (w, 0)] + [(w - r + r * math.cos(t), h - r + r * math.sin(t)) for t in np.linspace(0, np.pi / 2, 5)] + [(-w + r - r * math.sin(t), h - r + r * math.cos(t)) for t in np.linspace(0, np.pi / 2, 5)]
        k.box(-W, .39, -.17, W, .455, .23, c, r=.022, lm=16)
        with k.at(0, .50, -.205, rx=-11):
            q = O(W, .37, .10); poly(k, q, [], c, .028, lm=16); poly(k, q, [], c, -.028, True, lm=12); P = np.array(q + [q[0]]); d = np.diff(P, axis=0); s = np.r_[0, np.cumsum(np.hypot(*d.T))]; m = len(P); fn = nrm(np.c_[d[:, 1], -d[:, 0]]); vn = nrm(np.r_[fn[:1], (fn[1:] + fn[:-1]) / 2, fn[-1:]]); A, B = np.c_[P, np.full(m, .028)], np.c_[P, np.full(m, -.028)]; T = np.array([t for j in range(m - 1) for t in ([j, m + j, m + j + 1], [j, m + j + 1, j + 1])]); k.add(np.r_[A, B], np.r_[np.c_[vn, np.zeros(m)], np.c_[vn, np.zeros(m)]], np.r_[np.c_[s, np.zeros(m)], np.c_[s, np.full(m, .05)]], T, c)
        for s in (-.50, .50): prism(k, [(-.20, 0), (.21, 0), (.17, .39), (-.15, .39)], s - .035, s + .035, c, lm=10); prism(k, [(-.17, .39), (-.235, .39), (-.29, .80), (-.255, .80)], s - .035, s + .035, c)
        k.solid((-W, 0, -.30), (W, .85, .24))
def bonsai(k, x, z, r=.34, h=.9, seed=1, tint='#ffffff'):
    """a pot of cement with a small trained tree: a bent trunk, its leaves in flat clouds"""
    g = np.random.default_rng(seed)
    with k.at(x, 0, z): k.lathe([(1e-3, 0), (r * .72, 0), (r * .86, .10), (r * 1.08, .30), (r * 1.18, .33), (r * 1.18, .38), (r * 1.02, .38), (r * .96, .32), (1e-3, .32)], 'benchc', 16, sharp=(4, 5, 6)); k.disc(r * .97, .325, 'earth', 14)
    s = g.choice((-1, 1)); q = [(0, .30, 0), (.10 * s, .30 + h * .25, .03), (-.06 * s, .30 + h * .52, -.02), (.05 * s, .30 + h * .82, .02)]; k.tube([(x + a, b, z + c) for a, b, c in q], [.045, .036, .028, .018], 'bark', n=7)
    for i, (a, b, c) in enumerate(((.30 * s, .46, .04), (-.30 * s, .64, -.06), (.05 * s, .98, .02))):
        c0 = np.array([x + a * r * 2.6, .30 + h * b, z + c]); t = min(1, b); w = (x + np.interp(t, (0, .25, .52, .82), [v[0] for v in q]), .30 + h * t * .92, z); k.tube([w, tuple(c0)], .014, 'bark', n=5); p, d = plants.blob(g, 26, tuple(c0), (r * .86, h * .10, r * .74)); plants.cards(k, p, d, .24, 'fine', g, tint)
# x, z, height, trunk's radius, crown's radius, lean (x, z), how high it forks, kind, tint, seed
TREES = [
 (46.4, 34.0, 23., .62, 8.8, (1.6, -1.2), 4.2, 'k'), (45.6, 39.6, 20., .42, 6.0, (.4, .6), 7.0, 'k'), (56.6, 40.2, 22., .56, 7.4, (.6, .4), 6.6, 'k'), (57.8, 33.8, 19., .38, 5.4, (-.5, .3), 6.2, 'k'), (46.2, 23.8, 20., .40, 6.4, (-.6, -.4), 5.6, 'k'), (57.4, 24.2, 21., .44, 6.2, (.5, -.5), 6.6, 'k'), (57.6, 16.4, 19., .40, 6.0, (-1.0, -.6), 5.4, 'k'), (65.6, 27.0, 20., .46, 5.6, (.4, .8), 7.0, 'k'), (66.4, 9.0, 18., .40, 5.4, (-.6, .4), 6.0, 'k'),
 (37.0, 39.8, 20., .40, 6.2, (-1.2, .4), 5.4, 'k'), (35.4, 34.6, 21., .44, 6.4, (.7, -.3), 4.8, 'k'), (34.4, 28.4, 18., .34, 5.4, (-.4, -.6), 6.0, 'k'), (33.8, 48.6, 21., .46, 6.6, (1.8, .3), 7.4, 'k'), (31.2, 46.6, 22., .48, 6.6, (-1.4, .6), 7.6, 'k'), (27.0, 11.2, 17., .36, 6.0, (-.4, .4), 5.4, 'k'), (36.6, 13.4, 18., .34, 5.8, (.5, .4), 5.8, 'k'),
 (3.4, 30.4, 19., .44, 6.6, (-1.6, -.8), 5.2, 'k'), (4.6, 16.6, 18., .46, 6.0, (1.0, .6), 5.6, 'k'), (-2.6, 41.8, 17., .40, 6.4, (.8, 1.4), 4.2, 'k'), (12.8, 52.4, 15., .24, 4.4, (.2, -.2), 5.4, 'k'), (24.6, 53.0, 16., .28, 4.8, (.3, .2), 5.8, 'k'), (6.4, 6.6, 8.6, .22, 3.7, (.2, .3), 2.4, 'm'), (17.2, 4.6, 5.0, .10, 1.9, (.1, .1), 1.4, 'm'), (52.1, 1.75, 7.2, .10, 2.9, (.3, .5), 2.2, 'p'), (5.6, 41.0, 17., .36, 5.6, (.6, .8), 5.4, 'k')]
SOUTH = [(27.0, 71.0, 21., .42, 7.2, (.2, .3), 5.6, 'k'), (43.0, 76.8, 20., .40, 6.8, (.4, .3), 5.4, 'k'), (33.0, 84.6, 20., .38, 7.0, (.2, .3), 5.4, 'k'), (49.6, 82.4, 14., .26, 5.2, (.2, .2), 3.8, 'm'), (62.6, 71.4, 15., .30, 5.2, (.2, .1), 4.6, 'm'), (20.8, 66.0, 21., .42, 6.4, (.4, .2), 6.0, 'k'), (22.4, 80.0, 21., .40, 6.8, (.2, .2), 5.6, 'k'), (22.0, 104.0, 20., .42, 6.8, (.2, .4), 5.4, 'k'), (38.0, 107.6, 21., .44, 7.0, (.2, .4), 6.0, 'k'), (8.0, 101., 20., .42, 6.6, (.2, .4), 5.4, 'k'), (66., 106.6, 20., .42, 6.6, (.2, .4), 6., 'k'), (-3., 108., 19., .4, 6.4, (.2, .4), 6., 'k')]
STREET = [(-10.4, 8, 15., .30, 4.6, (-.4, .2), 5.0, 'k'), (-10.6, 21., 13., .26, 4.0, (-.5, .2), 4.6, 's'), (-10.5, 33.6, 16., .34, 5.0, (-.6, .3), 5.0, 'k'), (-10.8, 52.6, 16., .36, 5.0, (.3, -.6), 4.6, 'k'), (-10.9, 66.0, 14., .30, 4.4, (-.4, .2), 5.0, 's'), (-11.6, 82., 16., .34, 5.0, (-.4, .2), 5.2, 'k'), (-10.6, -8., 15., .3, 4.6, (-.4, .2), 5.0, 'k'), (-17., 14.6, 12., .22, 3.6, (.4, .2), 4.2, 's'), (-17.2, 39., 13., .24, 3.8, (.4, .2), 4.4, 's'), (-17.6, 60., 13., .24, 3.8, (.4, .2), 4.4, 's')]
TINT = dict(k='#ffffff', m='#8fae7a', p='#d2ef9a', s='#e9f0c0')
def tree(k, t, i, dens=1., lime=False):
    """an old khaya: a grey stem that forks high, limbs that fork again, its leaves in many small sprays with sky between them, the outer ones hanging"""
    x, z, h, rt, rc, lean, hf, kind = t; r = np.random.default_rng(100 + i)
    if kind == 'p': return feather(k, x, z, h, rc, r, dens)
    top = np.array([x + lean[0], hf, z + lean[1]]); mid = np.array([x + lean[0] * .35 + r.normal(0, .08), hf * .5, z + lean[1] * .35 + r.normal(0, .08)]); base = np.array([x, 0., z]); curve = lambda s: (1 - s) ** 2 * base + 2 * s * (1 - s) * mid + s * s * top; big = rt > .3 and dens > .5
    trunk(k, curve, hf, rt * 1.08, r, 16 if big else 8); n = 5 if rc > 5.5 else 4; P, N = [], []; m0 = .82 * rt; lim = lambda u: top + (u - top) * [min(1, rc * .98 / max(1e-6, math.hypot(u[0] - top[0], u[2] - top[2])))] * np.array([1, 0, 1]) + (u - top) * [0, 1, 0]
    for j in range(n):
        a = j / n * 2 * np.pi + r.uniform(-.4, .4); o = rc * (r.uniform(.42, .66) if j else .16); e = np.array([top[0] + math.cos(a) * o, hf + (h - hf) * (r.uniform(.30, .52) if j else .66), top[2] + math.sin(a) * o]); c = top + (e - top) * [.42, .62, .42] + r.normal(0, .25, 3); B = lambda s: (1 - s) ** 2 * (top - [0, .30, 0]) + 2 * s * (1 - s) * c + s * s * e; q = np.linspace(0, 1, 6 if big else 4); k.tube([tuple(B(s)) for s in q], [m0 * (.80 - .48 * s) for s in q], 'bark', n=8 if big else 5, caps=False)
        for g in range(4):
            p0 = B((.52, .72, .88, 1.)[g]); b = a + (g - 1.5) * .85 + r.uniform(-.4, .4); u = p0 + np.array([math.cos(b) * rc * r.uniform(.22, .46), (h - p0[1]) * r.uniform(.18, .74), math.sin(b) * rc * r.uniform(.22, .46)]); u = lim(u); m2 = (p0 + u) / 2 + r.normal(0, .18, 3) + [0, .25, 0]; k.tube([tuple(p0), tuple(m2), tuple(u)], [m0 * .30, m0 * .20, m0 * .09], 'bark', n=5 if big else 3, caps=False)
            for w in range(3):
                v = lim(u + r.normal(0, 1, 3) * [rc * .17, (h - hf) * .085, rc * .17] - [0, r.uniform(0, .7) if g else 0, 0]); v[1] = min(v[1], h - .5); big and k.tube([tuple(u), tuple(v)], [m0 * .09, .014], 'bark', n=3, caps=False); rr = rc * r.uniform(.17, .27); p, d = plants.blob(r, max(3, int(12 * dens)), v, (rr, rr * .60, rr), .35); P.append(p); N.append(d)
    P, N = np.concatenate(P), np.concatenate(N); z_ = 1.55 if dens > .5 else min(2.4, rc * .34); f = r.random(len(P)) < .30; q = dict(k='broad', m='broad', s='long')[kind]; plants.cards(k, P[~f], N[~f], z_, q, r, TINT[kind]); plants.cards(k, P[f], N[f], z_ * .86, 'fine' if kind != 's' else 'long', r, TINT[kind])
    if rt > .12: k.solid((x - rt, 0, z - rt), (x + rt, 3, z + rt))
def trees(k, L, dens=1.): [tree(k, t, i, dens) for i, t in enumerate(L)]
def things(k, stage_='cu'):
    """what was always there: the ring of brick round the young tree, the rules on their board, loudspeakers, lamp posts"""
    with k.at(52.1, 0, 1.75): k.lathe([(1.08, 0), (1.10, .06), (1.10, .27), (1.13, .28), (1.13, .34), (.93, .34), (.93, .28)], 'mt#94503c', 30, sharp=(2, 3, 4, 5)); k.disc(.94, .29, 'earth', 24, lm=6); k.solid((-.95, 0, -.95), (.95, .6, .95))
    with k.at(29.8, 0, 33.4, ry=18): [k.cyl((q, 0, 0), (q, 2.75, 0), .03, 'mt#6d7276', n=6) for q in (-.72, .72)]; k.box(-.76, .72, -.03, .76, 2.88, .02, 'mt#4d5a66', skip='Z', lm=0); pic(k, -.74, .74, .74, 2.86, 'notice', .021, 26); k.solid((-.8, 0, -.1), (.8, 2, .1))
    for x, y, z, ry in ((X0 + 8 * BAY, 4.32, .10, 0), (X0 + 11 * BAY, 4.32, .10, 0), (67.9, 5.1, 30.4, -90)):
        with k.at(x, y, z, ry=ry): k.tube([(0, .10, 0), (0, .12, .12), (0, 0, .22)], .018, 'mt#5a5f60', n=5); k.at_ = None; horn(k)
    lampost(k, 7.2, 53.6); [armlamp(k, X0 + i * BAY, 5.66) for i in (6, 16)]
def armlamp(k, x, y):
    """a street lamp on a bent pipe off the front, over the course of the arcade (409)"""
    k.tube([(x, y - .5, .06), (x, y + .15, .10), (x, y + .62, .42), (x, y + .84, 1.05)], .028, 'mt#8a8f8c', n=7); k.box(x - .10, y + .76, 1.00, x + .10, y + .88, 1.52, 'mt#a3a7a4', r=.02, lm=0); k.box(x - .07, y + .735, 1.06, x + .07, y + .76, 1.46, 'streetl', lm=0); k.lamp('street', 0, (x, y + .62, 1.26), r=.09)
def horn(k):
    with k.at(0, 0, .14, rx=90): k.lathe([(.05, 0), (.07, .05), (.09, .14), (.15, .24), (.225, .30), (.235, .31), (.215, .30), (.14, .23), (.075, .13), (.05, .05)], 'mt#57544c', 20); k.ball(0, .16, 0, .05, 'mt#3f3d38', 10, 6)
def lampost(k, x, z, h=6.6):
    k.tube([(x, 0, z), (x, h - .8, z), (x + .15, h - .1, z), (x + .9, h + .15, z)], [.07, .055, .04, .035], 'mt#8a8f8c', n=7); k.box(x + .75, h + .06, z - .10, x + 1.25, h + .16, z + .10, 'mt#a3a7a4', lm=0); k.box(x + .80, h + .035, z - .07, x + 1.2, h + .06, z + .07, 'streetl', lm=0); k.lamp('street', 0, (x + 1.0, h - .08, z), r=.09); k.solid((x - .08, 0, z - .08), (x + .08, 3, z + .08))
def bunting(k):
    """strings of small cloth flags left up from a feast day"""
    r = np.random.default_rng(6); C = ('c8302a', 'e3c23a', '2f4fa0', 'ece9e0', '3fa6b4', 'd88ab0', '3f9a5a')
    for a, b in (((41.6, 7.0, .5), (46.2, 6.2, 23.4)), ((41.6, 7.0, .5), (36.4, 6.2, 13.2)), ((46.2, 6.2, 23.4), (57.2, 6.4, 16.6)), ((57.4, 6.4, 24.0), (73.2, 7.6, 14.0)), ((27.2, 6.0, 11.4), (36.4, 6.2, 13.2)), ((57.2, 6.4, 16.6), (66.2, 6.4, 9.2))):
        a, b = np.array(a), np.array(b); n = int(np.linalg.norm(b - a) / .46); sag = np.linalg.norm(b - a) * .055; f = lambda t: a + (b - a) * t - [0, sag * 4 * t * (1 - t), 0]; k.tube([tuple(f(t)) for t in np.linspace(0, 1, max(5, n // 3))], .005, 'mt#d9d5ca', n=3, caps=False); e = nrm((b - a) * [1, 0, 1]); m = np.cross(e, [0, 1., 0])
        for i in range(n):
            p, q = f((i + .20) / n), f((i + .76) / n); w = r.normal(0, .05, 2); h = r.uniform(.30, .36); mid = (p + q) / 2 + m * r.normal(0, .03); G = np.array([[p, mid, q], [p - [0, h * .5, 0] + m * w[0] * .5, mid - [0, h * .5, 0] + m * w.mean(), q - [0, h * .5, 0] + m * w[1] * .5], [p - [0, h, 0] + m * w[0], mid - [0, h, 0] + m * w.mean() * 1.6, q - [0, h, 0] + m * w[1]]]); k.net(G, 'cl#' + C[int(r.integers(7))], two=True, lm=0)
def pit(k, x, z, r, seed):
    """round a trunk the slabs stop: a low mound of trodden earth with an uneven rim, stones and broken brick pushed in along it"""
    g = np.random.default_rng(300 + seed); n = 22; a = np.linspace(0, 2 * np.pi, n, endpoint=False); R = r * 1.5 + .50 + .16 * np.sin(a * 3 + seed) + .10 * np.sin(a * 5 + seed * 2) + g.normal(0, .06, n); rows = [(1.0, .004), (.93, .035), (.72, .055), (.45, .075), (.2, .10)]; P = np.array([[(x + R[i] * q * math.cos(a[i]), h + (g.normal(0, .008) if q < 1 else 0), z - R[i] * q * math.sin(a[i])) for i in range(n)] for q, h in rows]); N = np.tile([0, 1., 0], (len(rows), n, 1)); U = P[:, list(range(n)) + [0]][:, :, [0, 2]]
    k.ring(P, N, 'earth', U=U, lm=0)
    for i in range(int(R.mean() * 17)):
        t = g.uniform(0, 6.283); q = np.interp(t % 6.283, a, R) * g.uniform(.80, 1.04); s = g.uniform(.035, .10); m = ('mt#8f887a', 'mt#a39b8b', 'mt#77705f', 'mt#94654f', 'mt#b0a896')[int(g.integers(5))]
        with k.at(x + q * math.cos(t), .02 + s * .2, z - q * math.sin(t), ry=g.uniform(0, 360), rx=g.uniform(-12, 12)): k.ball(0, 0, 0, s, m, 6, 3, sy=.66) if g.random() < .7 else k.box(-s * 1.2, -s * .4, -s * .6, s * 1.2, s * .5, s * .6, m, lm=0)
def fallen(k, n=2100):
    """leaves lying about, thickest under the trees and along whatever stops the wind"""
    g = np.random.default_rng(77); T = [t for t in TREES if t[7] == 'k' and -1 < t[0] < 72 and t[1] > 0]; Q = []
    while len(Q) < n:
        if g.random() < .72: t = T[int(g.integers(len(T)))]; r = t[4] * 1.1 * math.sqrt(g.random()); a = g.uniform(0, 6.283); x, z = t[0] + r * math.cos(a), t[1] + r * math.sin(a)
        elif g.random() < .4: x, z = g.uniform(.4, 66), g.choice([g.uniform(.2, 1.4), 54.2 - abs(g.normal(0, .9))])
        else: x, z = g.uniform(0, 67), g.uniform(.4, 54)
        if not (.2 < x < 67.4 and .25 < z < 54.3) or (35 < x < 48.4 and z < 5.4) or (23.4 < x < 35.2 and z < 3.7): continue
        Q.append((x, z))
    for x, z in Q:
        s = g.uniform(.055, .115); i, j = int(g.integers(4)), int(g.integers(4)); u0, v0 = i / 4 + .004, j / 4 + .004; q = .242; c = g.uniform(0, 6.283); e, f = np.array([math.cos(c), math.sin(c)]) * s, np.array([-math.sin(c), math.cos(c)]) * s; h = [.004 + g.random() * .02 for _ in range(4)]
        p = [(x + (-e - f)[0], h[0], z + (-e - f)[1]), (x + (e - f)[0], h[1], z + (e - f)[1]), (x + (e + f)[0], h[2], z + (e + f)[1]), (x + (-e + f)[0], h[3], z + (-e + f)[1])]; k.add(p[::-1], np.tile([0, 1., 0], (4, 1)), [(u0, v0 + q), (u0 + q, v0 + q), (u0 + q, v0), (u0, v0)], [[0, 1, 2], [0, 2, 3]], 'dry', None, 0)
def bust(k):
    """a plain bronze head and shoulders on a tall shaft of black granite with a small brown plate"""
    G = 'granite#5a5c60'; k.box(-.43, .2, -.37, .43, .34, .37, G, r=.012, lm=10); k.box(-.34, .34, -.29, .34, 1.74, .29, G, r=.014, lm=14); k.box(-.37, 1.74, -.32, .37, 1.79, .32, G, r=.01, lm=8); k.box(-.16, 1.38, .291, .16, 1.58, .305, 'mt#9a5a34', lm=0); b = 'mt#5b4a3a'
    k.lathe_at = None
    with k.at(0, 1.79, 0): k.box(-.17, 0, -.13, .17, .06, .13, b, r=.01, lm=0)
    n = 30; H = [(.05, .255, .125, .005), (.12, .285, .150, .012), (.20, .318, .163, .016), (.28, .345, .164, .014), (.345, .352, .152, .008), (.395, .325, .135, .002), (.435, .262, .122, 0), (.465, .185, .112, 0), (.495, .125, .102, .002), (.53, .100, .098, .008), (.60, .092, .095, .018)]; a = np.linspace(0, 2 * np.pi, n, endpoint=False); sq = lambda v, p: np.sign(v) * np.abs(v) ** p; P = np.array([[(w * float(sq(np.cos(t), .72 if y < .44 else .95)), 1.79 + y, zc - d * float(sq(np.sin(t), .80 if y < .44 else .95))) for t in a] for y, w, d, zc in H]); N = nrm(np.cross(np.roll(P, -1, 1) - np.roll(P, 1, 1), np.gradient(P, axis=0))); N = N * np.sign(((P - P.mean(1, keepdims=True)) * N).sum(-1).mean()); k.ring(P, N, b, lm=0); k.add(P[0], np.tile([0, -1., 0], (n, 1)), np.zeros((n, 2)), [[0, i + 1, i] for i in range(1, n - 1)], b)
    ell(k, (0, 2.52, .035), (.108, .165, .128), b, 18, 12); ell(k, (0, 2.50, .155), (.018, .036, .026), b, 8, 6); ell(k, (0, 2.425, .125), (.045, .018, .03), b, 8, 5); [ell(k, (s * .108, 2.51, .03), (.014, .036, .024), b, 7, 5) for s in (-1, 1)]; k.lathe([(.118, 2.565), (.140, 2.59), (.138, 2.64), (.105, 2.69), (1e-3, 2.71)], b, 20); k.tube([(-.13, 2.22, .10), (-.07, 2.14, .150), (0, 2.03, .182), (.07, 2.14, .150), (.13, 2.22, .10)], .012, b, n=6); k.tube([(0, 2.03, .183), (0, 1.88, .150)], .008, b, n=4); [k.ball(0, 1.79 + q, .160 + .02 * (q > .12), .010, b, 6, 4) for q in (.10, .17)]
def dracaena(k, x, z, h=2.1, seed=4):
    """a slim stem in a wide bowl, a tuft of narrow leaves on it"""
    g = np.random.default_rng(seed); r = .42
    with k.at(x, 0, z): k.lathe([(1e-3, 0), (r * .55, 0), (r * .8, .12), (r * 1.02, .34), (r * 1.1, .36), (r * 1.1, .42), (r * .96, .42), (r * .9, .34), (1e-3, .34)], 'benchc', 18, sharp=(4, 5, 6)); k.disc(r * .9, .35, 'earth', 14)
    top = np.array([x + .10, h, z + .06]); k.tube([(x, .33, z), (x + .03, h * .6, z + .02), tuple(top)], [.036, .030, .026], 'bark', n=7)
    for i in range(44):
        a = i * 2.4; u = g.uniform(-.15, .95); d = np.array([math.cos(a), 0, math.sin(a)]); L = g.uniform(.52, .78); s = np.cross(d, [0, 1., 0]) * .022; C = [top + [0, .02 * (i % 5), 0] + d * L * t + np.array([0, u * L * t - .95 * L * t * t, 0]) for t in np.linspace(0, 1, 5)]; w = [.5, 1., .95, .6, .05]; P = []; [P.extend([c - s * v, c + s * v]) for c, v in zip(C, w)]; T = [t for j in range(4) for t in ([2 * j, 2 * j + 1, 2 * j + 3], [2 * j, 2 * j + 3, 2 * j + 2])]; k.add(P, np.tile(nrm(np.array([0, 1., 0]) + d * .4), (10, 1)), np.zeros((10, 2)), T, 'blade')
    k.solid((x - r, 0, z - r), (x + r, .8, z + r))
def trunk(k, curve, H, rt, g, n=16, y0=-.04):
    """a khaya's stem: roots spreading at its foot, never quite round, its bark laid round it without a seam"""
    hs = [h for h in ((0, .07, .16, .28, .46, .72, 1.1, 1.6, 2.2, 3., 3.9, 4.8, 5.8, 6.8) if n > 12 else (0, .2, .6, 1.6, 3.2, 5.)) if h < H - .35] + [H]; a = np.linspace(0, 2 * np.pi, n, endpoint=False); lob = int(g.integers(4, 7)); f0, f1, f2 = g.uniform(0, 6.28, 3); P, N, U = [], [], []; w = max(1, round(2 * math.pi * rt / 1.2)) * 1.2
    for h in hs:
        s = h / H; c = curve(s); t = 1.06 - .24 * s; fl = .62 * math.exp(-h / .24) * (1 + .55 * np.cos(lob * a + f0)) + .16 * math.exp(-h / 1.0) * (1 + .35 * np.cos(lob * a + f0)); R = rt * (t + fl + .035 * np.sin(3 * a + h * 1.1 + f1) + .025 * np.sin(5 * a - h * 1.7 + f2)); P.append(np.stack([c[0] + R * np.cos(a), np.full(n, c[1] if h else y0), c[2] - R * np.sin(a)], 1)); U.append(np.stack([np.linspace(0, w, n + 1), np.full(n + 1, h)], 1))
    e = nrm(curve(1.) - curve(.96)); c1 = curve(1.); R1 = P[-1] - P[-1].mean(0)                                # its head, rounded over among the limbs
    for o, q in ((.16, .90), (.30, .66), (.40, .34), (.43, .02)) if n > 12 else ((.30, .60), (.42, .02)): P.append(c1 + e * o * rt * 2 + R1 * q); U.append(np.stack([np.linspace(0, w, n + 1), np.full(n + 1, H + o)], 1))
    P = np.array(P); d = np.roll(P, -1, 1) - np.roll(P, 1, 1); v = np.gradient(P, axis=0); N = nrm(np.cross(d, v)); c = P.mean(1, keepdims=True); N = N * np.sign(((P - c) * N).sum(-1).mean()); k.ring(P, N, 'bark', U=np.array(U), lm=0)
def feather(k, x, z, h, rc, r, dens=1.):
    """the young flame tree by the front: a few thin stems out of one ring, light sprays of fine leaves"""
    P, N = [], []
    for a, o, hh in ((.4, .55, 1.), (2.4, .75, .86), (4.3, .65, .74)):
        t = np.array([x + math.cos(a) * o, h * .52 * hh, z + math.sin(a) * o * .6]); k.tube([(x + math.cos(a) * .10, .18, z + math.sin(a) * .10), tuple((np.array([x, 0, z]) + t) / 2 + [math.cos(a) * .08, h * .02, 0]), tuple(t)], [.085, .07, .055], 'bark', n=8)
        for j in range(5): b = a + (j - 2) * .75 + r.uniform(-.3, .3); e = t + np.array([math.cos(b) * rc * r.uniform(.35, .85), h * hh * r.uniform(.05, .44), math.sin(b) * rc * .72 * r.uniform(.35, .85)]); k.tube([tuple(t), tuple((t + e) / 2 + [0, .2, 0]), tuple(e)], [.040, .026, .012], 'bark', n=5); p, d = plants.blob(r, max(4, int(13 * dens)), e, (rc * .36, rc * .13, rc * .34), .4); P.append(p); N.append(d); p, d = plants.blob(r, max(2, int(4 * dens)), (t + e) / 2 + [0, .15, 0], (rc * .24, rc * .10, rc * .22), .4); P.append(p); N.append(d)
    plants.cards(k, np.concatenate(P), np.concatenate(N), .90, 'fine', r, '#e4ffa8'); k.solid((x - .3, 0, z - .3), (x + .3, 3, z + .3))
def xuathings(k, late=False):
    """what stood about the yard in the years of 2005 to 2008: cement benches in rows, pots, the glazed notice boards and the red pick-up by the east house, the teachers' motorbikes, flags. late: after 2009, of which no picture tells: the benches, the pots and the motorbikes only"""
    for x, z, a in ((54.9, 1.5, 0), (58.4, 1.5, 0), (60.0, 1.5, 0), (62.6, 1.5, 0), (64.2, 1.5, 0), (62.4, 11.6, 268), (62.4, 13.3, 272), (63.2, 19.8, 255), (54.2, 14.4, 95), (54.3, 12.8, 90), (59.7, 27.0, 300), (60.6, 28.5, 300), (43.9, 35.6, 108), (44.5, 37.2, 112), (49.3, 31.0, 214), (50.7, 31.9, 212), (54.0, 38.6, 30), (52.6, 37.8, 30), (43.4, 25.6, 82), (43.6, 23.9, 84), (38.9, 27.4, 60), (59.9, 42.8, 195), (61.6, 42.4, 193), (31.6, 40.2, 100)): bench(k, x, z, a)
    dracaena(k, 56.7, 1.5, 2.2, 4); bonsai(k, 50.3, 1.5, .30, .62, 21); bonsai(k, 61.3, 1.35, .40, .55, 22); bonsai(k, 65.6, 1.35, .38, .8, 23); dracaena(k, 68.6, 1.5, 2.6, 6); dracaena(k, 37.0, .95, 1.9, 8) if False else None
    for i, z in enumerate((29.0, 32.2, 35.6, 44.8, 48.0, 51.2)): bonsai(k, 67.35, z, .40, 1.0, i + 3)
    for i, z in enumerate((13.4, 17.0, 23.4)): bonsai(k, 72.4, z, .40, 1.05, i + 13)
    cols = ('#7a1418', '#20242a', '#8d9298', '#1f3560', '#5a1c1c', '#c7c4bc', '#26402e', '#30343a')
    for i in range(7):
        with k.at(65.9, 0, 29.6 + i * .74, ry=14 + (i * 37 % 9)): moto(k, cols[i % 8], 'wave' if i % 3 else 'scooter')
        k.solid((65.0, 0, 29.3 + i * .74), (66.8, 1, 29.9 + i * .74))
    for i in range(6):
        with k.at(71.2, 0, 20.9 + i * .82, ry=8 - (i * 29 % 13)): moto(k, cols[(i * 3 + 1) % 8], 'scooter' if i % 3 == 1 else 'wave')
    k.solid((70.2, 0, 20.5), (72.2, 1, 25.4))
    if late: return
    for x, z, r, c in ((.6, 3.6, 176, '#20242a'), (-1.5, 3.7, 184, '#7a1418')):   # two by the north end of the row, seen from the foot of the stairs (645)
        with k.at(x, 0, z, ry=r): moto(k, c, 'wave')
        k.solid((x - .9, 0, z - .35), (x + .9, 1, z + .35))
    with k.at(70.6, 0, 16.6, ry=3): pickup(k)
    for z in (5.6, 9.2): noticeboard(k, 70.4, z)
    for i in range(0, N_ + 1):                                          # flags on the piers of the arcade
        if i in (0, 9, 10): continue
        flags3(k, X0 + i * BAY + (.0 if i % 2 else .02), 2.24, FLAGC[i % 6], 1 if i % 2 else -1)
def noticeboard(k, x, z, L=3.0, ry=-90):
    """a long glazed case for notices on iron legs, a little roof of sheet over it"""
    with k.at(x, 0, z, ry=ry):
        g = 'mt#2f5f4a'; h = L / 2; [k.box(q - .025, 0, zz - .025, q + .025, 2.06, zz + .025, g, lm=0) for q in (-h + .04, 0, h - .04) for zz in (-.12,)]; k.box(-h, .82, -.10, h, 2.0, -.02, g, r=.01, lm=8); pic(k, -h + .06, .88, h - .06, 1.94, 'noticeg', -.018, 24); [k.box(a, .82, -.02, b, 2.0, .05, g, lm=0) for a, b in ((-h, -h + .05), (-.03, .03), (h - .05, h))]; [k.box(-h, a, -.02, h, b, .05, g, lm=0) for a, b in ((.82, .87), (1.95, 2.0))]; k.quad((-h, .86, .035), (h, .86, .035), (h, 1.96, .035), (-h, 1.96, .035), 'glass', [(0, 0), (1, 0), (1, 1), (0, 1)], 0)
        k.quad((-h - .12, 2.03, .34), (h + .12, 2.03, .34), (h + .12, 2.24, -.36), (-h - .12, 2.24, -.36), 'tin#8fa39a', lm=6, two=True); [k.tube([(q, 2.0, -.10), (q, 2.06, .26)], .012, g, n=5) for q in (-h + .04, 0, h - .04)]; k.solid((-h, 0, -.2), (h, 2.0, .1))
def pickup(k, col='#5a1218'):
    """a four-door pick-up of the nineties, dark red; its front along +z"""
    m = 'gl' + col; blk = 'pl#17181a'; gl = 'gl#12171a'; W = .82
    prism(k, [(-2.40, .50), (-1.95, .42), (1.95, .42), (2.36, .50), (2.42, .66), (2.36, .90), (1.18, 1.00), (-2.42, 1.00), (-2.44, .70)], -W, W, m, lm=0); prism(k, [(1.20, .98), (.62, 1.52), (.42, 1.58), (-.66, 1.60), (-.86, 1.56), (-1.10, .98)], -.70, .70, m, lm=0)
    for s in (-1, 1):
        with k.at(s * .703, 0, 0, ry=90 * s):
            f = -s
            for P in ([(1.02, 1.03), (.20, 1.03), (.20, 1.50), (.58, 1.49)], [(.12, 1.03), (-.66, 1.03), (-.60, 1.51), (.12, 1.51)]): q = [(f * a, b) for a, b in P]; poly(k, q if s < 0 else q[::-1], [], gl, .004, lm=0)
        for zz in (-1.42, 1.42):
            with k.at(s * (W - .10), 0, zz, ry=90): wheel(k, 0, .35, 0, r=.35, w=.22, spokes=False); k.cyl((0, .35, -.12), (0, .35, .12), .19, 'me#9da1a6', n=14)
        [k.tube([(s * (W + .005), .35 + .43 * math.sin(a), zz + .43 * math.cos(a)) for a in np.linspace(0, math.pi, 10)], .035, blk, n=5) for zz in (-1.42, 1.42)]; k.box(s * .60 - .16, .66, 2.36, s * .60 + .16, .84, 2.425, 'gl#d9dde0', r=.01, lm=0); k.box(s * .74 - .06, .62, -2.46, s * .74 + .06, .92, -2.42, 'gl#a81c14', lm=0); k.box(s * .92 - .08, 1.02, .92, s * .92 + .08, 1.16, .98, blk, r=.01, lm=0)
    with k.at(0, 0, 0, rx=0): k.quad((-.62, 1.03, 1.166), (.62, 1.03, 1.166), (.58, 1.50, .660), (-.58, 1.50, .660), gl, lm=0)
    k.box(-.70, .90, -2.36, .70, 1.004, -1.16, blk, skip='yxXzZ', lm=0); k.box(-W, .42, 2.36, W, .58, 2.50, 'me#a9adb1', r=.02, lm=0); k.box(-W, .42, -2.54, W, .56, -2.42, 'me#a9adb1', r=.02, lm=0); k.box(-.46, .68, 2.38, .46, .84, 2.43, blk, lm=0); k.solid((-W, 0, -2.5), (W, 1.6, 2.5))
def wallthings(k):
    """along the yellow wall in 2006 and 2007: a few bicycles and motorbikes, a parasol, a tall board leaning (76, 80, 81)"""
    from xedap import bicycle
    g = np.random.default_rng(31)
    for x, z, a, c in ((24.6, 54.35, 8, 'gl#1f6f7c'), (22.9, 54.3, -6, 'gl#17181b'), (21.4, 54.45, 174, 'gl#7a1f24')):
        with k.at(x, 0, z, ry=a): bicycle(k, c, True, g)
    k.solid((20.4, 0, 54.0), (25.5, 1, 54.7))
    for x, a, c in ((12.4, 78, '#20242a'), (11.5, 84, '#8d9298'), (10.7, 92, '#5a1c1c')):
        with k.at(x, 0, 54.0, ry=a): moto(k, c, 'wave')
    k.solid((10.3, 0, 53.1), (12.9, 1, 54.9))
    with k.at(8.6, 0, 53.4):                                             # the parasol: eight panels of faded cloth on a pole in a foot of cement
        k.lathe([(1e-3, 0), (.26, 0), (.26, .10), (.05, .16), (1e-3, .16)], 'benchc', 14); k.cyl((0, .1, 0), (0, 2.42, 0), .022, 'me#a9acae', n=8, caps=False); n = 8; R = 1.28; t = [2 * math.pi * i / n for i in range(n + 1)]
        for i in range(n): a, b = t[i], t[i + 1]; k.net(np.array([[(R * q * math.cos(u), 2.42 - .46 * q ** 1.25 - (.03 if e else 0) * q, R * q * math.sin(u)) for e, u in enumerate((a, (a + b) / 2, b))] for q in (.02, .5, 1.)]), 'cl#' + ('6f8a94', 'c4c2b6')[i % 2], two=True, lm=0); k.tube([(0, 2.36, 0), (R * .98 * math.cos(a), 1.955, R * .98 * math.sin(a))], .006, 'me#a9acae', n=3, caps=False)
        k.solid((-.26, 0, -.26), (.26, 2, .26))
    with k.at(9.7, 0, 54.75, rz=-4, rx=-5): k.box(-.27, 0, -.02, .27, 3.1, .02, 'mt#5f7078', lm=8); k.box(-.24, .1, .02, .24, 3.05, .026, 'mt#7d929a', skip='z', lm=8)
def southtrees(k):
    """the college's garden, before the sports hall took its place"""
    [tree(k, t, 70 + i, .75) for i, t in enumerate(((12.4, 82.6, 23., .50, 8.4, (.4, .3), 6.4, 'k'), (2.6, 86.4, 21., .46, 7.6, (-.4, .2), 6.0, 'k'), (-3.6, 80.8, 17., .36, 5.6, (.2, .2), 5.0, 'm')))]
