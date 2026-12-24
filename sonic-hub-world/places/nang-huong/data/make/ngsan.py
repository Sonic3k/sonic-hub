"""The compound's ground and what stands on it: roads, pavements, islands with their royal palms, trees, lamps, parked cars and motorbikes, the walls and house-backs round the car park, the villas to the south-east.
Kerbs, islands, steps, crossings, palms: off the ground laid flat out of ten pictures of 2/2017. How cars stood is any day's."""
from ngpart import *; from ngplan import *
def arc(c, r, a0, a1, n=7): return [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
def raised(k, P, mat, y=.15, lm=8, kerb=.16, inner=None):
    """a pavement inside its kerb"""
    P = np.array(P, float); A = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); P = P if A > 0 else P[::-1]; n = len(P); d = np.roll(P, -1, 0) - P; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); m = np.stack([-d[:, 1], d[:, 0]], 1); mm = m + np.roll(m, 1, 0); mm /= np.maximum((mm * m).sum(1, keepdims=True), .3); Q = P + mm * kerb
    poly(k, Q, mat, y, True, lm); q = [(P, 0.), (P, y - .02), (P + mm * .02, y + .005), (Q, y + .005)]
    for (a, ya), (b, yb) in zip(q[:-1], q[1:]):
        for i in range(n): j = (i + 1) % n; k.quad((a[j][0], ya, a[j][1]), (a[i][0], ya, a[i][1]), (b[i][0], yb, b[i][1]), (b[j][0], yb, b[j][1]), 'kerbst', lm=0 if ya != yb else 6)
def stripes_(k, a0, a1, o0, o1, y=.045, n=6, w='white_'):
    """a zebra crossing: bars across the way walked"""
    [k.quad((a0, y, o0 + (i + .75) * (o1 - o0) / n), (a1, y, o0 + (i + .75) * (o1 - o0) / n), (a1, y, o0 + (i + .25) * (o1 - o0) / n), (a0, y, o0 + (i + .25) * (o1 - o0) / n), w, lm=5) for i in range(n)]
def ground_(k):
    poly(k, [(-39.2, 6.3), (-39.2, -.4), (-38.4, -25.5), (40.6, -25.5), (40.6, 60), (-15.5, 60), (-15.5, 47), (-27, 43), (-38, 27.4), (-43.6, 16.4)], 'asphalt', .03, True, 6)
    raised(k, [(-19.4, -3.3), (-26.2, -3.3), (-26.2, -20.3), (-27.6, -20.3), (-27.6, 1.4), *arc((-22.6, 1.75), 5., 180, 90, 7), (-21., KE), (26.6, KE), *arc((26.6, 2.05), 4.7, 90, 0, 8), (31.3, -21.4), (-26.2, -21.4), (-26.2, -20.3), (26.1, -20.3), (26.1, -3.3), (18.8, -3.3), (18.8, .0), (-18.8, .0), (-18.8, -3.3)], 'yardpave_' if 0 else 'yard')
    raised(k, [(-9.2, 30), (-9.2, 26.2), *arc((-4.2, KW + 5.), 5., 180, 270, 7), (26.2, KW), *arc((26.2, KW + 5.), 5., 270, 360, 7), (31.2, 58), (23.9, 58), (23.9, 28.3), (-2.7, 28.3), (-2.7, 58), (-9.2, 58)], 'yard')
    raised(k, [(38.0, -25), (38.0, 60), (40.6, 60), (40.6, -25)], 'yard', lm=5)
    # red strips of paving along the kerbs
    [k.quad((a, .157, o1), (b, .157, o1), (b, .157, o0), (a, .157, o0), 'pinkpave', lm=6) for a, b, o0, o1 in ((-21, 26.6, KE - .75, KE - .30), (-4.2, 26.2, KW + .30, KW + .75))]
    poly(k, [(-15.0, 47.0), (-26.9, 42.8), (-37.8, 27.2), (-42.6, 17.6), (-31., 20.0), (-19.6, 20.3), *arc((-19.4, 25.2), 4.9, 270, 360, 6), (-14.5, 46.)], 'pinkpave#c8b8b0', .045, True, 6)
    for a0, a1, o0, o1, s in ((*ISL_B, 1), (*ISL_C, 2)): r = (o1 - o0) / 2; m = (o0 + o1) / 2; P = [*arc((a1 - r, m), r, -90, 90, 9), *arc((a0 + r, m), r, 90, 270, 9)]; raised(k, P, 'soil', .20, 6); green(k, a0 + .3, a1 - .3, m, r - .32, s)
    P = [(-16.6, 13.95), (-17.3, 12.6), (-18.6, 11.95), (-28.0, 9.6), (-30.4, 9.7), (-31.6, 11.4), (-31.4, 14.6), (-29.6, 17.4), (-28.2, 17.7), (-18.4, 15.8), (-17.0, 15.3)]; raised(k, P[::-1], 'soil', .20, 6); q = np.array(P); d = np.roll(q, -1, 0) - np.roll(q, 1, 0); d /= np.linalg.norm(d, axis=1, keepdims=True); hedge(k, q + np.stack([d[:, 1], -d[:, 0]], 1) * -.42 if ((q + np.stack([d[:, 1], -d[:, 0]], 1) - q.mean(0)) ** 2).sum() > ((q - q.mean(0)) ** 2).sum() else q + np.stack([d[:, 1], -d[:, 0]], 1) * .42); g = R(3); n = 90; u = g.uniform(-30.2, -18.6, n); f = (u + 30.2) / 11.6; cards(k, np.stack([u, .34 + g.uniform(-.06, .1, n), (10.9 + 2.2 * f) * (1 - (v := g.random(n))) + (16.6 - 1.9 * f) * v], 1), np.tile([0, 1., 0], (n, 1)), .46, 'long', g, '#a8c878'); fans(k, [(-20.5, 13.2), (-21.9, 14.4), (-23.0, 11.9), (-25.4, 13.6), (-26.6, 15.0), (-28.8, 13.2), (-29.6, 11.6), (-22.4, 13.1)], 4); reds(k, [(-19.0 - .8 * i, 12.6 - .16 * i + .5) for i in range(12)] + [(-19. - .8 * i, 15.0 + .10 * i) for i in range(10)], 5)
    stripes_(k, 5.8, 7.5, 15.7, 20.6); stripes_(k, 5.8, 7.5, 6.9, 11.8, n=5)
    for a, o, s in ((-12.6, 18.4, 1), (17.0, 9.2, -1), (22., 17.9, 1)): [k.quad((a + s * x0, .044, o + z1), (a + s * x1, .044, o + z1), (a + s * x1, .044, o + z0), (a + s * x0, .044, o + z0), 'white_', lm=0, two=True) for x0, x1, z0, z1 in ((0, 1.6, -.07, .07),)]; T = np.array([(a + s * 1.6, .044, o - .32), (a + s * 2.3, .044, o), (a + s * 1.6, .044, o + .32)]); k.add(T, np.tile([0, 1., 0], (3, 1)), T[:, [0, 2]], [[0, 1, 2]] if s < 0 else [[0, 2, 1]], 'white_')
    for a, o in ((-14.2, 6.35), (9.9, 6.35), (-14.4, 21.1), (3., 21.1)): k.box(a, .031, o, a + .75, .05, o + .32, 'mt#3a3c3e', lm=0)
def hedge(k, P, w=.34, h=.30, y=.19):
    """a clipped hedge along a closed line: its dark body, leaves over it"""
    P = np.array(P, float); n = len(P); d = np.roll(P, -1, 0) - np.roll(P, 1, 0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); m = np.stack([-d[:, 1], d[:, 0]], 1) * w / 2; A, B_ = P + m, P - m
    for i in range(n):
        j = (i + 1) % n
        for a, b, c, e in (((*A[i], y), (*A[j], y), (*A[j], y + h), (*A[i], y + h)), ((*B_[j], y), (*B_[i], y), (*B_[i], y + h), (*B_[j], y + h)), ((*A[i], y + h), (*A[j], y + h), (*B_[j], y + h), (*B_[i], y + h))): k.quad(*[(q[0], q[2], q[1]) for q in (a, b, c, e)], 'mt#46602a', lm=0, two=True)
    g = R(len(P)); L = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); q = int(L.sum() * 11); i = g.choice(n, q, p=L / L.sum()); f = g.random(q); E = P[i] * (1 - f)[:, None] + P[(i + 1) % n] * f[:, None]; o = g.uniform(-1, 1, q); E = E + m[i] * o[:, None]; cards(k, np.stack([E[:, 0], y + h * (1 - .5 * np.abs(o) ** 3) + g.uniform(-.02, .05, q), E[:, 1]], 1), np.stack([m[i][:, 0] * o * 3, np.full(q, 1.), m[i][:, 1] * o * 3], 1), .27, 'fine', g, '#c4e07a')
def green(k, a0, a1, m, r, s):
    g = R(s); n = int((a1 - a0) * 13); u = g.uniform(a0 + .1, a1 - .1, n); q = r * .86; hedge(k, [*arc((a1 - r, m), q, -90, 90, 8), *arc((a0 + r, m), q, 90, 270, 8)]); cards(k, np.stack([u, .34 + g.uniform(-.06, .10, n), m + r * g.uniform(-.7, .7, n)], 1), np.tile([0, 1., 0], (n, 1)), .42, ('broad', 'long')[s % 2], g, '#a8c878'); reds(k, [(x, m + (-1) ** i * r * .45) for i, x in enumerate(np.arange(a0 + .5, a1 - .4, .55))], s + 10); fans(k, [(x, m + g.uniform(-.3, .3)) for x in np.linspace(a0 + 1.3, a1 - 1.3, 5)], s + 20, .8)
def reds(k, P, seed):
    """poinsettias and other red leaves in clumps"""
    g = R(seed); Q = np.concatenate([np.array([x, .42, z]) + g.normal(0, 1, (7, 3)) * [.20, .07, .20] for x, z in P]); cards(k, Q, np.tile([0, 1., .1], (len(Q), 1)), .38, 'fine', g, '#ff4a48')
def fans(k, P, seed, s=1.):
    """low fan palms"""
    g = R(seed)
    for x, z in P:
        for i in range(8):
            a = i * 2.4 + g.uniform(-.2, .2); L = g.uniform(.7, 1.1) * s; d = np.array([math.cos(a), 0, math.sin(a)]); side = np.cross(d, [0, 1., 0]); h = g.uniform(.55, 1.2) * s; c = np.array([x, .2, z]) + d * L * .45 + [0, h, 0]; W = .52 * s; k.add(np.array([c - side * W * .15, c + side * W * .15, c + d * L * .8 + side * W - [0, .18 * s, 0], c + d * L * .8 - side * W - [0, .18 * s, 0]]), np.tile(nrm(np.array([0, 1., 0]) + d * .3), (4, 1)), np.array([(0, .35), (0, .65), (.9, 1), (.9, 0)]), [[0, 1, 2], [0, 2, 3]], 'frond'); k.tube([(x, .2, z), tuple(c)], .012, 'mt#6a8a3a', n=3, caps=False)
CARS = [  # a, o, turn, colour, kind
 (-7.6, 5.75, 180, '#23272d', 'hatch'), (8.6, 5.75, 0, '#3d566a', 'suv'), (13.4, 5.8, 0, '#eceeec', 'hatch'), (24.2, 5.7, 180, '#1d1f22', 'sedan'), (-22.8, 4.9, 196, '#eef0ee', 'hatch'), (21.4, 22.0, 180, '#17191b', 'suv'), (-11.0, 31.0, 90, '#16181a', 'sedan'),
 (32.4, 13.0, 90, '#8d9296', 'van'), (36.7, 27.0, -90, '#e9ebe9', 'suv'), (36.7, 34.0, -90, '#a9a08e', 'van'), (32.6, 41.0, 90, '#2a2d31', 'sedan'), (-32.6, -8.0, 90, '#1b1d20', 'sedan'), (-36.6, -9.4, -92, '#d9dbd9', 'suv'), (-36.6, -15.2, -88, '#eceeec', 'sedan'), (-36.7, -20.6, -90, '#7d2a26', 'hatch'),
 (-18.4, 23.6, 108, '#c3c6c9', 'sedan'), (-21.2, 23.2, 108, '#ebeceb', 'sedan'), (-24.0, 23.0, 106, '#f0f0ee', 'sedan'), (-26.8, 22.8, 107, '#5a2025', 'hatch'), (-29.6, 22.8, 108, '#1c1e21', 'sedan'), (-32.6, 22.6, 110, '#e6e7e5', 'suv'),
 (-34.0, 29.6, -62, '#cfd1d0', 'suv'), (-31.6, 32.6, -60, '#24272b', 'sedan'), (-29.4, 35.8, -58, '#e9e9e6', 'suv'), (-27.0, 39.0, -58, '#8f9498', 'hatch'), (-19.6, 34.4, 100, '#ecedeb', 'van'), (-22.6, 34.6, 98, '#3a4a5c', 'sedan')]
def walls(k):
    # the wall behind the tower and the one toward the lane's back yards, dark with damp
    w = 'stucco#8f897c'; [(k.box(*q, w, lm=4), k.solid((q[0], 0, q[2]), (q[3], 2.6, q[5]))) for q in ((-38.8, 0, -25.9, 41.0, 2.7, -25.5), (-38.9, 0, -25.6, -38.6, 2.9, -4.4), (40.6, 0, -25.6, 40.9, 2.2, -8.0))]
    P = [(-44.0, 16.6), (-38.4, 27.8), (-27.3, 43.4), (-15.4, 47.6)]
    for i, ((a, b), h, c) in enumerate(zip(zip(P[:-1], P[1:]), (3.4, 1.5, 1.5), ('#dfe0dc', '#a8a296', '#a8a296'))):
        with on(k, b, a): L = np.hypot(b[0] - a[0], b[1] - a[1]); k.box(0, 0, -.22, L, h, 0, 'stucco' + c, lm=6); k.box(-.05, h, -.27, L + .05, h + .08, .05, 'concst', lm=0); [k.solid((L * j / 6, 0, -.3), (L * (j + 1) / 6, h + 1, .1)) for j in range(6)]
    # the white hut with its stair, then the backs of houses: grey, cream with cages, white (from the left as one looks out from the court)
    def house(p, q, dep, h, c, rows, roof='flat', cage=(), seed=1):
        with on(k, p, q):
            w = float(np.hypot(q[0] - p[0], q[1] - p[1])); H = []; g = R(seed); n = max(1, int(w / 2.8))
            for f in range(rows):
                for i in range(n): x = (i + .5) * w / n; H.append((x - .5, 1.1 + f * 3.3, x + .5, 2.5 + f * 3.3))
            wall(k, 0, w, 0, h, 'stucco' + c, H, lm=4); [win(k, *r, (4, 9, 1, 5, 2)[g.integers(5)], .12, hood=.35, lit=g.random() < .3, rev='stucco' + c) for r in H]; [balcony(k, x0, x1, y, 1.0, 'cage', 'pl#b9b4a4', 2, 4, seed + 7) for x0, x1, y in cage]
            s = 'stucco' + c; k.quad((0, 0, -dep), (0, 0, 0), (0, h, 0), (0, h, -dep), s, lm=3); k.quad((w, 0, 0), (w, 0, -dep), (w, h, -dep), (w, h, 0), s, lm=3); k.quad((w, 0, -dep), (0, 0, -dep), (0, h, -dep), (w, h, -dep), s, lm=2); k.quad((0, h, 0), (w, h, 0), (w, h, -dep), (0, h, -dep), 'concst', lm=2)
            if roof[0] == '#': k.quad((-.4, h + 2.4, .6), (w + .4, h + 2.4, .6), (w + .4, h + 3.4, -dep), (-.4, h + 3.4, -dep), 'tin' + roof, lm=3); k.quad((w + .4, h + 2.37, .6), (-.4, h + 2.37, .6), (-.4, h + 3.37, -dep), (w + .4, h + 3.37, -dep), 'mt#5a5048', lm=2); [k.cyl((x, h, z), (x, h + 2.7, z), .04, 'pl#8a8e90', n=5) for x in (.1, w - .1) for z in (-.1, -dep * .6)]; railing(k, (.05, -.05), (w - .05, -.05), h, 1.0, 'pl#8a8e8c')
            else: put(k, lambda: tankup(k, .5, 1.3, .5), w * .7, h, -dep * .4); k.box(0, h, -.15, w, h + .7, 0, s, lm=0)
    house((-31.2, 41.8), (-39.6, 29.6), 6, 7.0, '#c9c6bd', 2, 'flat', (), 3); house((-23.0, 46.4), (-30.2, 43.0), 8, 13.2, '#d8cda8', 4, '#3f7a58', ((.5, 3.4, 3.4), (.5, 3.4, 6.7), (.5, 3.4, 10.0)), 5); house((-14.6, 49.6), (-22.6, 47.0), 9, 10.2, '#d9d9d3', 3, '#a24a3a', (), 7); house((-40.4, 28.4), (-46.2, 17.4), 5, 5.6, '#b9ab94', 1, '#8a3a30', (), 9)
    with k.at(-37.0, 0, 26.2, ry=57): k.box(-2., 1.1, -1.6, 2., 5.0, 1.6, 'stucco#e2e2de', lm=6); k.box(-2.35, 5.0, -1.95, 2.35, 5.2, 1.95, 'stucco#d5d5d0', lm=4); win(k, -1.3, 2.6, -.3, 4.0, 0, .02, None, z=1.62); win(k, .5, 1.12, 1.3, 3.2, 13, .02, None, z=1.62); [k.box(1.9 + i * .28, 0, .7, 2.18 + i * .28, 1.1 - i * .17, 1.6, 'stepst#c08a6a', lm=0) for i in range(6)]; railing(k, (2.0, 1.6), (3.6, 1.6), .35, .9, 'pl#9a9ea0'); k.box(-2., 0, -1.6, 2., 1.1, 1.6, 'stucco#b9b6ae', lm=4)
    # the villas beyond the south-east road
    for i, (o, w, c, r) in enumerate(((-20., 11., '#e6dfcc', '#ffb494'), (-6.4, 12., '#d9cfae', '#ffa384'), (7.6, 11.5, '#ece6d8', '#ffb494'), (21., 12., '#c9d6d0', '#d8a08a'), (35., 12., '#e2d3b4', '#ffb494'))):
        with on(k, (43.4, o + w), (43.4, o)):
            H = [(1.0, 1.0, 2.6, 2.7), (w / 2 - .9, .2, w / 2 + .9, 2.8), (w - 2.6, 1.0, w - 1.0, 2.7)] + [(x, y, x + 1.3, y + 1.7) for y in (4.5, 7.9) for x in (1.2, w / 2 - .65, w - 2.5)]; m = 'stucco' + c; wall(k, 0, w, 0, 10.2, m, H, lm=3); [win(k, *q, (6, 11, 6, 8, 13, 8, 8, 2, 8)[j], .14, hood=.4 if j > 2 else 0, lit=(i + j) % 3 == 0, rev=m) for j, q in enumerate(H)]; balcony(k, w / 2 - 2.2, w / 2 + 2.2, 3.7, 1.4, 'balus', 'mt#e6e0d0', 3); balcony(k, .6, 3.6, 7.1, 1.1, 'balus', 'mt#e6e0d0', 2)
            [k.quad(*q, m, lm=2) for q in (((0, 0, -10), (0, 0, 0), (0, 10.2, 0), (0, 10.2, -10)), ((w, 0, 0), (w, 0, -10), (w, 10.2, -10), (w, 10.2, 0)))]; a, b = (-.6, .6), (w + .6, -10.6); y = 10.2; R0, R1 = (3.6, y + 2.6, -5.), (w - 3.6, y + 2.6, -5.); C_ = [(a[0], y, a[1]), (b[0], y, a[1]), (b[0], y, b[1]), (a[0], y, b[1])]; cl = 'clay' + r
            k.quad(C_[0], C_[1], R1, R0, cl, lm=3); k.quad(C_[2], C_[3], R0, R1, cl, lm=2); [k.add(np.array(t), np.tile(nrm(np.cross(np.array(t[1]) - t[0], np.array(t[2]) - t[0])), (3, 1)), np.array(t)[:, [2, 0]], [[0, 1, 2]], cl) for t in ((C_[1], C_[2], R1), (C_[3], C_[0], R0))]; k.quad(C_[1], C_[0], C_[3], C_[2], 'mt#8a7a6a', lm=0)
            k.box(-.4, 0, 2.6, w / 2 - 1.6, 2.1, 2.8, m, lm=5); k.box(w / 2 + 1.6, 0, 2.6, w + .4, 2.1, 2.8, m, lm=5); [k.box(x - .25, 0, 2.5, x + .25, 2.7, 2.9, m, lm=0) for x in (w / 2 - 1.6, w / 2 + 1.6)]; k.quad((w / 2 - 1.35, .05, 2.7), (w / 2 + 1.35, .05, 2.7), (w / 2 + 1.35, 2.3, 2.7), (w / 2 - 1.35, 2.3, 2.7), 'mt#5a3428', lm=4); bush(k, .2, 1.2, w - .2, 2.5, 1.2, 1.6, 50, 'broad', .9, 70 + i); k.solid((-.4, 0, -10), (w + .4, 6, 2.9))
def ngsan():
    k = Kit(lm=6, small=.05)
    with k.at(FC[0], G0, FC[1], ry=RY):
        ground_(k); walls(k)
        for i, (a, o) in enumerate(PALMS): royal(k, a, o, (9.4, 8.6, 9.8, 9.0, 9.6, 8.8, 9.5, 9.9, 9.0)[i], 40 + i)
        for a, o in LAMPS: lamppost(k, a, o, ((0, -1), (0, 1)))
        for i, (a, o) in enumerate(TREES): h = (6.4, 6.0, 6.6, 6.2, 6.8, 7.6, 7.2, 7.0, 6.6, 7.4)[i]; tree(k, a, o, .12, h, (2.1, 1.9, 2.2, 2.0, 2.3, 2.7, 2.5, 2.4, 2.4, 2.9)[i], 330, 'broad', 1.05, 20 + i, .11, (.1, .1), 7, '#e8f0dc', .36); k.tube([(a, 0, o), (a, 1.1, o)], .118, 'mt#e6e2d6', n=9); k.solid((a - .15, 0, o - .15), (a + .15, 2, o + .15)); k.box(a - .55, .15, o - .55, a + .55, .165, o + .55, 'soil', lm=4)
        for a, o in ((1.2, 26.0), (18.0, 26.0), (-1.4, 26.2)): stem(k, [(a, .1, o), (a, 1., o)], .05); P, N = blob(R(int(a * 9)), 90, (a, 1.9, o), (.62, 1.75, .62)); P = P[P[:, 1] > .5]; f = 1 - np.clip((P[:, 1] - .8) / 3.1, 0, .92); P[:, 0] = a + (P[:, 0] - a) * f * 1.5; P[:, 2] = o + (P[:, 2] - o) * f * 1.5; cards(k, P, N[:len(P)], .55, 'fine', R(3), '#7a9a6a'); k.lathe([(.0, 0)], 'mt#6a4a3a', 4) if 0 else None
        for a, o, r, c, kd in CARS: put(k, lambda: car(k, c, kd), a, .045, o, ry=-r)
        for i, (a, c, kd) in enumerate(((14.6, '#22262c', 'wave'), (15.3, '#8a1c1c', 'wave'), (16.1, '#1f2a3a', 'scooter'))): put(k, lambda: moto(k, c, kd), a + 2.2, .155, 3.6, ry=76 + 6 * i); k.solid((a + 1.85, 0, 2.7), (a + 2.55, 1.1, 4.5))
        for a in (-13.4, -10.2, -7.4, 5.2, 9.6): k.lathe([(.12, .155), (.12, .19), (.05, .21), (.045, .95), (1e-3, .98)], 'pl#c8302a', 9) if 0 else put(k, lambda: k.lathe([(.12, 0), (.12, .035), (.05, .06), (.045, .85), (1e-3, .88)], 'pl#c8302a', 9), a, .155, 3.2)
        [wire(k, (a, .92, 3.2), (b, .92, 3.2), .10, .012, 6, 'pl#e8d8d4') for a, b in ((-13.4, -10.2), (-10.2, -7.4), (5.2, 9.6))]
        for a, o in ((-27.0, 22.2), (-25.2, 24.6), (-23.4, 27.)): k.cyl((-13.2 - (a + 27) * .0, 0, o + 2), (-13.2 - (a + 27) * .0, 9.5, o + 2), .045, 'me#c8ccce', n=7); k.sheet(lambda u, v: np.array([-13.2 + 1.5 * u, 9.3 - 1.0 * v - .5 * u, o + 2 + .12 * np.sin(u * 5 + v * 2)]), 7, 4, 'cl' + ('#c81e1a' if a > -26 else '#1f4fa0'), two=True, lm=0)
        with k.at(26.4, .15, 25.6, ry=200): k.box(-.02, 0, -.02, .02, 2.6, .02, 'me#b8bcbe', lm=0); sign(k, 'park', -.75, 2.0, .75, 2.35, .02, lm=24)
    return k
if __name__ == '__main__': m = ngsan().done(); print(len(m['T']), 'triangles', len(m['solids']), 'solids'); from ngmats import M; print({n for n in m['mats'] if n not in M and n.split('#')[0] not in M})
