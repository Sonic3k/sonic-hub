"""Number 34, the white villa with dark green windows at the lane's corner, and what stands behind it down the street. Its corner, balconies, windows, gate and palms were placed by two street pictures of April 2017 taken 6 m apart (geo/sv34.py);
its terrace to the lane, with the two parasols, by the film of June 2013 from our loggia (3109: 173-184 s); from the parents' balcony (3109: 260 s) the same corner stands at 154.5 degrees in both."""
import quarter as Q; from quarter import *
WALL, TRIM, GREEN, RED = 'stucco#ccd3d2', 'stucco#e4e6e2', 'pl#24453c', 'gl#7d2f2b'
g = G0; F1, F2, F3 = g + 3.15, g + 6.6, g + 9.97                                        # floors: raised ground, second, third
B0 = np.array([14.40, 12.80]); E = np.array([.262, .965]); N = np.array([-.986, .165])    # the wall's corner; its fronts run along E (to the street's south) and N (down the lane)
OE, ON = np.array([.965, -.262]), np.array([-.165, -.986])                               # outward from each
def at_(p, y): return (float(p[0]), float(y), float(p[1]))
def face(k, p, q, y0, y1, mat, out, lm=6): skin(k, [at_(p, y0), at_(q, y0), at_(q, y1), at_(p, y1)], None, at_((p + q) / 2 + np.array(out) * 9, (y0 + y1) / 2), mat, lm)
def slab(k, c, y0, y1, mat, lm=6, top=None):
    """a flat plate on any corners"""
    m = sum(c) / len(c); skin(k, [at_(p, y1) for p in c], None, at_(m, y1 + 30), top or mat, lm); skin(k, [at_(p, y0) for p in c], None, at_(m, y0 - 30), mat, lm)
    for i in range(len(c)): p, q = c[i], c[(i + 1) % len(c)]; face(k, p, q, y0, y1, mat, ((p + q) / 2 - m) / np.linalg.norm((p + q) / 2 - m), lm)
def frame(k, o, d, out):
    """a drawing board on a wall: x along d from o, z outward"""
    m = np.eye(4); m[:3, 0] = d[0], 0, d[1]; m[:3, 2] = out[0], 0, out[1]; m[:3, 3] = o[0], 0, o[1]; return k.at(m=m)
def window(k, x, y, w, h, cols=4, rows=3, trim=GREEN, shut=False, glass='gl#2b3335', deep=.10):
    k.box(x, y, -.0, x + w, y + h, .012, glass, lm=5)
    for i in range(cols + 1): a = x + i * (w - .05) / cols; k.box(a, y, .0, a + .05, y + h, .05, trim, lm=0)
    for j in range(rows + 1): b = y + j * (h - .05) / rows; k.box(x, b, .0, x + w, b + .05, .045, trim, lm=0)
    k.box(x - .12, y + h + .04, 0, x + w + .12, y + h + .12, .16, TRIM, lm=0); k.box(x - .08, y - .1, 0, x + w + .08, y - .02, .12, TRIM, lm=0)
    if shut:
        for a, s in ((x - .02, -1), (x + w + .02, 1)):
            b = a + s * w * .48; k.box(min(a, b), y, .03, max(a, b), y + h, .07, 'pl#5f9a86', lm=6); [k.box(min(a, b) + .04, y + q, .07, max(a, b) - .04, y + q + .018, .078, 'pl#3f7264', lm=0) for q in np.arange(.08, h - .05, .075)]
def balcony(k, pts, y0, y1, plants_, seed):
    """a white plate with a rounded lip round the house, a green rail, pots along it: pts, its outer edge from south to west"""
    inner = [B0 + E * 5.0, B0, B0 + N * 11.0]; c = list(pts) + inner[::-1]; m = B0 + E * 2 + N * 3
    # as a ring of quadrangles: along the east front, along the lane
    q1, q2 = [pts[0], pts[1], inner[1], inner[0]], [pts[1], pts[2], inner[2], inner[1]]
    for q in (q1, q2): t = [at_(p, y1) for p in q]; skin(k, t, None, at_(sum(q) / 4, y1 + 30), 'pave#cfcac0', 6); skin(k, [at_(p, y0) for p in q], None, at_(sum(q) / 4, y0 - 30), TRIM, 6)
    for (p, q, o) in ((pts[0], pts[1], OE), (pts[1], pts[2], ON)):
        face(k, p, q, y0 + .16, y1 + .05, TRIM, o, 10); a, b = p - o * .12, q - o * .12; skin(k, [at_(a, y0 - .02), at_(b, y0 - .02), at_(q, y0 + .16), at_(p, y0 + .16)], None, at_((p + q) / 2 + o * 4, y0 - 6), TRIM, 10); face(k, a, b, y0 - .14, y0 - .02, TRIM, o, 8)
        a, b = p - o * .10, q - o * .10; rail(k, tuple(a), tuple(b), y1, .78, None, GREEN, 2, .016); L = np.linalg.norm(b - a); d = (b - a) / L; [k.cyl(at_(a + d * t, y1 + .02), at_(a + d * t, y1 + .76), .007, GREEN, n=4) for t in np.arange(.1, L, .13)]
    face(k, pts[0], inner[0], y0, y1, TRIM, E, 6); g_ = np.random.default_rng(seed)
    for (p, q, o, n) in ((pts[0], pts[1], OE, 7), (pts[1], pts[2], ON, plants_)):
        a, b = p - o * .28, q - o * .28
        for i in range(n):
            t = (i + .5 + g_.uniform(-.3, .3)) / n; c_ = a + (b - a) * t; h = g_.uniform(.35, .8)
            with k.at(c_[0], y1, c_[1]): k.lathe([(.10, 0), (.14, .20), (.15, .21), (.12, .19), (1e-3, .18)], ('mt#a5694a', 'mt#b9b2a4', 'mt#7f5a44')[i % 3], 9)
            plants.bush(k, c_[0] - .3, c_[1] - .3, c_[0] + .3, c_[1] + .3, y1 + .15, h, int(20 + 26 * h), ('broad', 'fine', 'long')[i % 3], .5, seed * 20 + i + int(p[0]))
def corner(k):
    """the villa, its front garden and gate, the next houses down the street"""
    S0 = B0 + E * 5.0; S1 = B0 + E * 8.0; W0 = B0 + N * 11.2; bay = OE * 2.1
    with k.light(6):
        # walls: from the ground to the terrace, along the street and the lane; the bay to the south stands forward
        for p, q, o in ((B0, S0, OE), (W0, B0, ON)): face(k, p, q, g, F2 - .5, WALL, o); face(k, p, q, F2, F3 - .32, WALL, o)
        face(k, S0 + bay, S1 + bay, g, F3 - .3, WALL, OE); face(k, S0, S0 + bay, g, F3 - .3, WALL, -E); face(k, S1 + bay, S1 - OE * 8, g, F3 + 2.9, WALL, E); face(k, W0 + E * 9, W0, g, F3 - .32, WALL, N, 3)
        slab(k, [B0, S1, W0 + E * 8.4, W0], F3 - .34, F3 - .02, TRIM, 5, 'pave#c4beb2'); slab(k, [S0 + bay * 1.12, S1 + bay * 1.12, S1, S0], F3 - .42, F3 - .02, TRIM, 6)
    a = B0 + OE * 1.12 + ON * 1.05
    balcony(k, (S0 + OE * 1.12, a, W0 + ON * 1.05), F2 - .48, F2, 5, 3); balcony(k, (S0 + OE * 1.12, a, W0 + ON * 1.05), F3 - .32, F3, 9, 4)
    k.cyl(at_(S0 + bay * .95 + E * .2, F2 - .5), at_(S0 + bay * .95 + E * .2, F3 - .3), .09, TRIM, n=12); rail(k, tuple(S0 + bay), tuple(S1 + bay), F3, .78, None, GREEN, 4, .016); plants.bush(k, *(S0 + bay - [.5, .2]), *(S1 + bay + [.1, .2]), F3, .9, 70, 'long', .6, 311); rail(k, tuple(S0 + bay), tuple(S1 + bay), F2, .78, None, GREEN, 4, .016); face(k, S0 + bay * 1.02, S1 + bay * 1.02, F2 - .45, F2, TRIM, OE, 6)
    # windows to the street
    with frame(k, B0, E, OE):
        window(k, 2.35, F2 + .55, 2.15, 2.1, 5, 4); window(k, 2.2, F1 + .75, 1.0, 1.62, 2, 2, 'pl#1f3a33', True); window(k, 4.0 - .15, F1 + .75, .95, 1.62, 3, 5, 'pl#24302e')
        with k.at(1.45, F2 + 2.0, .06): acbox(k)
        k.box(.35, g + .4, 0, 2.3, g + 2.5, .02, 'gl#5fa3a8', lm=5); [k.box(q, g + .4, .02, q + .06, g + 2.5, .05, 'pl#2f6a70', lm=0) for q in np.linspace(.35, 2.24, 5)]; k.box(2.7, g + .1, 0, 3.7, g + 2.4, .03, 'pl#2f6a70', lm=5)
    with frame(k, S0 + bay, E, OE): window(k, .5, F1 + .75, 1.9, 1.7, 4, 3, GREEN); window(k, .4, F2 + .5, 1.6, 1.9, 3, 3, GREEN)
    # windows to the lane
    with frame(k, W0, -N, ON): [window(k, x, F2 + .75, 1.15, 1.85, 3, 4) for x in (8.2, 5.3)]; window(k, 2.0, F2 + .75, 1.2, 1.7, 3, 3); window(k, 8.0, F1 + .7, 1.0, 1.5, 3, 4, 'pl#24302e'); window(k, 4.6, F1 + .7, 1.0, 1.5, 3, 4, 'pl#24302e')
    for x in (3.9, 7.2): p = B0 + N * x + ON * .05; k.cyl(at_(p, g), at_(p, F3 - .4), .05, 'pl#b9bdb8', n=8)
    # the terrace: a room set back, white glazed doors, the two parasols of the film; over it the wide roof of dark red sheets
    r0, r1, r2, r3 = B0 + E * 1.7 - OE * 1.0, B0 + E * 8 - OE * 1.0, W0 + E * 8.0, W0 + E * 1.7
    for p, q, o in ((r0, r1, OE), (r3, r0, ON)): face(k, p, q, F3, F3 + 2.75, 'stucco#c3c7c4', o, 5)
    with frame(k, r3, -N, ON): [window(k, x, F3 + .1, 1.5, 2.1, 3, 1, 'pl#e6e8e4', glass='gl#4a5652') for x in (1.2, 5.2)]
    with frame(k, r0, E, OE): [window(k, x, F3 + .9, 1.5, .85, 3, 1, 'pl#e6e8e4', glass='gl#4a5652') for x in (.6, 3.3)]
    e = [B0 + OE * 1.75 + ON * 1.5, S1 + OE * 1.9 + E * .6, W0 + E * 9.2, W0 + ON * 1.5 + N * .5]; ey = g + 13.62; m0, m1 = (e[0] + e[1]) / 2 * .5 + (e[2] + e[3]) / 2 * .5 - N * 2.6, (e[0] + e[1]) / 2 * .5 + (e[2] + e[3]) / 2 * .5 + N * 2.6
    hip(k, [tuple(p) for p in (e[1], e[2], e[3], e[0])], ey + .14, 1.25, tuple(m0), tuple(m1), 'tin#7d3431', None, 'stucco#d3d6d2')      # the first edge runs with the ridge
    for t_, d_, s_ in ((.62, .25, 1.), (.18, .9, .8)):                                    # two turning vents and the mast with its rakes (his picture of 29 June 2010 from the loggia)
        p = m0 * t_ + m1 * (1 - t_) + E * d_; y_ = ey + 1.02 - d_ * .18
        with k.at(p[0], y_, p[1], s=s_): k.lathe([(.36, -.1), (.30, .12), (.2, .26), (.2, .36)], 'tin#b9bdbc', 14); k.ball(0, .52, 0, .24, 'steelm', 18, 9); [k.tube([(.243 * np.cos(a), .52 + .02, .243 * np.sin(a)), (.17 * np.cos(a + .25), .70, .17 * np.sin(a + .25))], .008, 'mt#6f7473', n=3) for a in np.linspace(0, 2 * np.pi, 17)[:-1]]
    p = m1 + N * 1.6 + E * 3.4
    with k.at(p[0], ey - 1.2, p[1], ry=24):
        k.cyl((0, 0, 0), (0, 3.9, 0), .022, 'mt#4a4742', n=6)
        for y_, w_, n_ in ((3.85, .4, 7), (3.55, .62, 11), (3.35, .6, 11), (2.7, .42, 7), (2.45, .4, 7)): k.cyl((-w_, y_, 0), (w_, y_, 0), .009, 'mt#4a4742', n=4); [k.cyl((q, y_, -.34 + .1 * abs(q)), (q, y_, .34 - .1 * abs(q)), .005, 'mt#4a4742', n=3) for q in np.linspace(-w_, w_, n_)]
    for i in range(4): p, q = e[i], e[(i + 1) % 4]; o = (p + q) / 2 - sum(e) / 4; face(k, p, q, ey - .06, ey + .18, RED, o / np.linalg.norm(o), 8)
    for t in (2.2, 4.6): p = B0 + E * t; k.box(p[0] - .5, ey - .35, p[1] - .06, p[0] + 1.2, ey - .02, p[1] + .06, TRIM, lm=0)
    for t_, d_, r_, C in ((8.7, .9, 1.5, ('#ece6da', '#5a382c')), (6.6, .8, 1.35, ('#ebe2cc', '#d6c7a8'))):
        p = B0 + N * t_ + ON * (1.05 - d_); c_ = np.array(at_(p, F3 + 1.75)); a = np.linspace(0, 2 * np.pi, 17); n_ = 8
        for i in range(n_): q0, q1 = i / n_, (i + 1) / n_; h_ = lambda q: .52 * (1 - q ** 1.5); [skin(k, [c_ + [r_ * q0 * np.cos(a[j]), h_(q0), r_ * q0 * np.sin(a[j])], c_ + [r_ * q1 * np.cos(a[j]), h_(q1), r_ * q1 * np.sin(a[j])], c_ + [r_ * q1 * np.cos(a[j + 1]), h_(q1), r_ * q1 * np.sin(a[j + 1])], c_ + [r_ * q0 * np.cos(a[j + 1]), h_(q0), r_ * q0 * np.sin(a[j + 1])]][(1 if i == 0 else 0):], None, c_ + [0, 30, 0], 'cl' + C[i % 2], lm=0) for j in range(16)]
        k.cyl(tuple(c_ - [0, 1.75, 0]), tuple(c_ + [0, .5, 0]), .025, 'pl#c9c9c4', n=6)
    # the wall to the street with its red iron gate under a small sloping roof, the plants that hang over it, two palms behind
    p0, p1, p2 = np.array([19.22, 9.95]), np.array([19.42, 12.95]), np.array([20.30, 22.35]); d = (p2 - p1) / np.linalg.norm(p2 - p1); o = np.array([d[1], -d[0]]); GW = 'stucco#93a2a4'
    with k.light(12):
        face(k, p1, p2, g, g + 2.15, GW, o, 12); face(k, p1 - o * .2, p2 - o * .2, g, g + 2.15, GW, -o, 6); slab(k, [p1 + o * .05, p2 + o * .05, p2 - o * .25, p1 - o * .25], g + 2.15, g + 2.23, 'stucco#a9b2b0', 6)
        for p in (p0, p1): k.box(p[0] - .2, g, p[1] - .2, p[0] + .2, g + 2.35, p[1] + .2, 'stucco#aab6b6', r=.01, lm=14)
        # the side wall down the lane: dark plaster, damp at the foot
        L = [np.array([18.95, 9.75]), np.array([15.0, 9.55]), np.array([11.4, 9.95]), np.array([4.0, 10.75])]
        for a_, b_ in zip(L[:-1], L[1:]): t = (b_ - a_) / np.linalg.norm(b_ - a_); n_ = np.array([t[1], -t[0]]); n_ = n_ if n_[1] < 0 else -n_; face(k, a_, b_, g, g + 2.2, 'greywash#8b8a86', n_, 12); face(k, a_ - n_ * .2, b_ - n_ * .2, g, g + 2.2, 'greywash#8b8a86', -n_, 3); slab(k, [a_, b_, b_ - n_ * .2, a_ - n_ * .2], g + 2.2, g + 2.24, 'greywash#a09d96', 6)
    m = np.eye(4); t = (p1 - p0) / np.linalg.norm(p1 - p0); w = np.linalg.norm(p1 - p0) - .4; n_ = np.array([t[1], -t[0]]); m[:3, 0] = t[0], 0, t[1]; m[:3, 2] = n_[0], 0, n_[1]; m[:3, 3] = p0[0] + t[0] * .2, g, p0[1] + t[1] * .2
    with k.at(m=m):
        for i in range(2):
            a_, b_ = i * w / 2 + .01, (i + 1) * w / 2 - .01; k.quad((a_, 1.0, -1.1), (b_, 1.0, -1.1), (b_, 2.3, -1.1), (a_, 2.3, -1.1), 'pl#3f7f86', lm=8); [k.box(*q, 'pl#6d2a26', lm=0) for q in ((a_, .06, -.03, a_ + .06, 2.2, .03), (b_ - .06, .06, -.03, b_, 2.2, .03), (a_, 2.14, -.03, b_, 2.2, .03), (a_, .06, -.03, b_, .12, .03), (a_, 1.28, -.03, b_, 1.36, .03))]; k.box(a_ + .06, .12, -.008, b_ - .06, 1.28, .008, 'pl#7a322c', lm=16); [k.box(x, .12, .008, x + .018, 1.28, .02, 'pl#5f2521', lm=0) for x in np.arange(a_ + .1, b_ - .07, .062)]; [k.box(x, 1.36, -.012, x + .02, 2.14, .012, 'pl#6d2a26', lm=0) for x in np.linspace(a_ + .06, b_ - .08, 7)]; [k.box(a_ + .06, y, -.012, b_ - .06, y + .02, .012, 'pl#6d2a26', lm=0) for y in (1.61, 1.87)]
        for s, z1 in ((1, .85), (-1, -.75)): skin(k, [(-.35, 2.72, .05), (w + .35, 2.72, .05), (w + .35, 2.36, z1), (-.35, 2.36, z1)], None, (w / 2, 30, z1), 'stucco#b9beba', 10); skin(k, [(-.35, 2.70, .05), (w + .35, 2.70, .05), (w + .35, 2.34, z1), (-.35, 2.34, z1)], None, (w / 2, -30, z1), 'stucco#c3c8c6', 6)
        k.cyl((w + .2, 1.93, .21), (w + .2, 2.21, .21), .075, 'gl#1b1c1e', n=12); [k.cyl((w + .2, y, .21), (w + .2, y + .012, .21), .092, 'gl#1b1c1e', n=12) for y in np.linspace(1.93, 2.2, 7)]; k.box(w + .13, 1.70, .2, w + .27, 1.78, .215, 'pl#cfc8a4', lm=0); k.box(w + .13, 1.38, .2, w + .28, 1.55, .27, 'gl#17181a', r=.01, lm=0); k.tube([(w + .62, .02, .26), (w + .5, .12, .3), (w + .44, .34, .2)], .035, 'pl#c8592f', n=7)
        for x in (-.35, w + .35): skin(k, [(x, 2.36, -.75), (x, 2.36, .85), (x, 2.72, .05)], None, (x * 9 - w, 2.4, 0), 'stucco#c3c8c6', 8)
    hang(k, tuple(p1 + o * .05 + d * .4), tuple(p2 + o * .05), g + 1.45, g + 2.8, 620, tuple(o), 'broad', .42, 312); hang(k, tuple(p1 + o * .12 + d * .1), tuple(p1 + o * .16 + d * 2.4), g + 1.7, g + 3.5, 240, tuple(o), 'broad', .40, 318, tint='#d6dfb8'); bush(k, 18.1, 13.4, 19.8, 22.0, g + 1.7, 1.25, 460, 'fine', .62, 313, tint='#dfe8d2'); bush(k, 14.6, 10.6, 18.2, 11.6, g + .4, 3.4, 420, 'broad', .6, 314, tint='#dde6cc'); bush(k, 5.0, 11.3, 14.0, 12.4, g, 2.4, 420, 'fine', .75, 315, tint='#d6e0c6')
    palm(k, 18.2, 16.8, g, 6.2, 15, 2.1, 316); palm(k, 17.8, 14.65, g, 6.25, 15, 2.1, 317)
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); corner(k); m = k.done(); print(len(m['T']), 'triangles')
