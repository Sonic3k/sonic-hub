"""Tết Nhâm Thìn, 23 January 2012: the wild peach before the mirror. Its great limbs were traced in a photograph taken from the room's western side and set at their depth by the bows, the tag and the lanterns that hang on them, seen again from the back of the room; the small twigs are grown."""
from house_set import *
from house_flowers import painted
M.update(bowl12=dict(map='bowl12', color='#ffffff', tile=[1, 1], rough=.14))
LIMBS = dict(                                                                                # in the room, metres; how thick at either end
    trunk=([(1.21, .70, 1.68), (1.21, .89, 1.69), (1.21, 1.01, 1.70), (1.21, 1.16, 1.74), (1.215, 1.28, 1.77)], .029, .026),
    west=([(1.215, 1.27, 1.77), (1.12, 1.38, 1.73), (1.03, 1.45, 1.69), (.94, 1.51, 1.65), (.85, 1.57, 1.61), (.76, 1.61, 1.57), (.66, 1.65, 1.53), (.59, 1.66, 1.49), (.50, 1.64, 1.45), (.40, 1.63, 1.41), (.31, 1.63, 1.37), (.22, 1.60, 1.33), (.12, 1.58, 1.29), (.03, 1.56, 1.25), (-.04, 1.53, 1.22), (-.10, 1.53, 1.19)], .019, .004),
    low=([(1.20, 1.03, 1.69), (1.16, 1.15, 1.66), (1.11, 1.22, 1.60), (1.06, 1.32, 1.57), (1.03, 1.41, 1.53), (.99, 1.46, 1.50), (.90, 1.53, 1.42), (.84, 1.59, 1.36), (.78, 1.63, 1.31), (.66, 1.70, 1.24)], .013, .005),
    south=([(1.215, 1.27, 1.77), (1.24, 1.37, 1.82), (1.25, 1.46, 1.89), (1.26, 1.56, 1.94), (1.26, 1.65, 2.00), (1.27, 1.71, 2.08), (1.27, 1.74, 2.24), (1.26, 1.75, 2.48), (1.25, 1.76, 2.72)], .021, .009),
    over=([(1.26, 1.55, 1.93), (1.28, 1.63, 1.88), (1.27, 1.72, 1.84), (1.20, 1.80, 1.80), (1.11, 1.83, 1.78), (.98, 1.83, 1.76), (.87, 1.80, 1.75), (.74, 1.79, 1.74), (.61, 1.82, 1.72), (.49, 1.85, 1.71), (.38, 1.87, 1.70), (.31, 1.91, 1.69), (.26, 1.97, 1.68)], .013, .003),
    high=([(.98, 1.83, 1.76), (.84, 1.82, 1.86), (.72, 1.90, 1.91), (.58, 1.95, 1.94), (.46, 1.98, 1.96), (.30, 2.03, 1.98)], .008, .003),
    north=([(.99, 1.46, 1.50), (1.04, 1.62, 1.28), (1.08, 1.82, 1.02), (1.10, 2.04, .86), (1.11, 2.14, .80)], .008, .003),
    tall=([(1.27, 1.72, 2.12), (1.29, 1.92, 2.20), (1.30, 2.10, 2.32), (1.30, 2.30, 2.58), (1.30, 2.46, 2.81)], .011, .003),
    end=([(1.25, 1.76, 2.70), (1.23, 1.79, 2.88), (1.20, 1.87, 3.04), (1.16, 1.89, 3.24)], .009, .003), end2=([(1.25, 1.75, 2.60), (1.21, 1.62, 2.86), (1.17, 1.56, 3.08), (1.15, 1.59, 3.34)], .008, .003))
TIN = ('6aa0e4', '8a5ad0', 'dfe4ee', 'e2b43c', '3aa2c4', 'd8506a', '4aa864', 'b8c4e4')
def twig(k, p, d, L, w, n, g, out, mat):
    """as house_things.grown, but three-sided: there are more than a thousand of them"""
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); m = p + d * L * .5 + g.normal(0, L * .05, 3); e = p + d * L + [0, L * .05, 0]; k.tube([tuple(p), tuple(m), tuple(e)] if n else [tuple(p), tuple(e)], [w, w * .8, w * .55] if n else [w, w * .55], mat, n=3, caps=False); out += [(m, d, w), (e, d, w)]
    if n: [twig(k, p + (e - p) * g.uniform(.45, 1.), d + g.normal(0, .6, 3) + [0, .22, 0], L * g.uniform(.52, .80), w * .58, n - 1, g, out, mat) for _ in range(2 + (g.random() < .55))]
def wildpeach(k):
    """a great wild peach, grey with lichen and still bare but for a few buds, tinsel wound on it, bows, a tag, small lanterns; its bowl of blue and white under a red cloth, on a stool under golden satin"""
    g = rng(11); m = 'lichen'; out = []; at = lambda x, z: k.at(x, 0, z)
    with k.at(1.21, 0, 1.70), k.at(s=1.):
        for x in (-1, 1):
            for z in (-1, 1): k.tube([(x * .125, .43, z * .125), (x * .165, 0, z * .165)], .017, 'woodred' if 'woodred' in M else 'blackw', n=6)
            k.box(x * .147 - .009, .17, -.147, x * .147 + .009, .20, .147, 'blackw', lm=0); k.box(-.147, .17, x * .147 - .009, .147, .20, x * .147 + .009, 'blackw', lm=0)
        A = np.linspace(0, 2 * np.pi, 73); sq = lambda a, r: .88 * r / max(abs(math.cos(a)), abs(math.sin(a))); far = lambda a: .13 + .25 * abs(math.sin(2 * a)) ** 2.2                       # a square of satin laid over a square seat: long at its corners
        rows = [[(math.cos(a) * sq(a, .175) * f, .452, math.sin(a) * sq(a, .175) * f) for a in A] for f in (0.02, .55, 1.)] + [[(math.cos(a) * (min(sq(a, .185), .235) + .040 * t * (1 + .9 * math.sin(a * 11 + 1.3))), .448 - far(a) * t, math.sin(a) * (min(sq(a, .185), .235) + .040 * t * (1 + .9 * math.sin(a * 11 + 1.3)))) for a in A] for t in (.12, .4, .7, 1.)]
        k.net(np.array(rows)[::-1], 'silk#b9963c', two=True)
        with k.at(0, .455, 0): k.disc(.126, .001, 'gl#dfe4ea', 28, up=False); painted(k, [(.126, 0), (.133, .010), (.172, .060), (.208, .125), (.220, .180), (.217, .225), (.202, .262), (.198, .268)], 'bowl12', 2, 40)
        rows = [[(math.cos(a) * r, .738 - d, math.sin(a) * r) for a in A] for r, d in ((.02, 0), (.11, .001), (.197, .004), (.220, .016))] + [[(math.cos(a) * (.225 + (.026 + .026 * math.sin(a * 8 + .8)) * t), .722 - (.105 + .022 * math.cos(a * 8 + 2.2)) * t, math.sin(a) * (.225 + (.026 + .026 * math.sin(a * 8 + .8)) * t)) for a in A] for t in (.35, .7, 1.)]
        k.net(np.array(rows)[::-1], 'silk#c2181e', two=True); k.solid((-.2, 0, -.2), (.2, .9, .2))
    C = {}
    for n, (P, w0, w1) in LIMBS.items():
        P = cr(P, 3); C[n] = np.array(P); k.tube([tuple(p) for p in P], list(np.linspace(w0, w1, len(P))), m, n=9 if w0 > .015 else 6)
        if n == 'trunk': continue
        for i in range(4 if n == 'west' else 2, len(P), 2 if w0 > .010 else 3):
            d = nrm(P[i] - P[i - 1]); w = w0 + (w1 - w0) * i / len(P); [twig(k, P[i], d * .5 + g.normal(0, .75, 3) + [0, .50, 0], g.uniform(.13, .30), max(w * .42, .0026), 2 if w > .006 else 1, g, out, 'mt#75675c') for _ in range(2 if n in ('west', 'over', 'south') else 1)]
    tips_ = [q for q in out if q[2] < .006]
    for i in range(90): p, d, _ = tips_[int(g.integers(len(tips_)))]; k.ball(*(p + g.normal(0, .008, 3)), .0045, 'mt#a84a62', 4, 3, 1.2)
    W_ = C['west']; garland(k, W_[8:-3] + [0, -.012, .012], TIN, .038, 3, 85); garland(k, [(.93, 1.52, 1.66), (.925, 1.40, 1.67), (.935, 1.28, 1.67), (.925, 1.14, 1.68)], TIN, .040, 5, 110); garland(k, np.concatenate([C['trunk'][5:], C['south']]) + [-.012, 0, .02], TIN, .040, 4, 85)
    def lantern(x, y, z, s=1.): wire(k, [(x, y + .03 * s, z), (x, y - .03 * s, z)], 'c81c1c', .001); TO.ell(k, (x, y - .062 * s, z), (.029 * s, .025 * s, .029 * s), 'gl#c81c1c', 12, 8); [k.cyl((x, y - a * s, z), (x, y - b * s, z), .013 * s, 'gl#d9b04a', n=8) for a, b in ((.040, .030), (.094, .084))]; [k.tube([(x + q * .004 * s, y - .094 * s, z), (x + q * .006 * s, y - .16 * s, z)], .0018, 'mt#c81c1c', n=3) for q in (-1, 0, 1)]
    lantern(.576, 1.99, 1.94, 1.15); lantern(.588, 1.80, 1.72, .8); lantern(.31, 1.90, 1.69, .8)
    def bow(x, y, z, L): [k.net(np.array([[(x + s * (.004 + .013 * q) + o, y - L * q, z + .008 * math.sin(q * 7 + s)) for o in (-.011, .011)] for q in np.linspace(0, 1, 7)]), 'silk#d01c20', two=True) for s in (-1, 1)]; [petals(k, (x, y, z), (s, .3, .3), .024, .038, 2, 'silk#d01c20', .6, .5, 1, seg=2) for s in (-1, 1)]
    bow(1.095, 2.02, .865, .17); bow(.343, 1.545, 1.977, .13); bow(1.12, 1.99, 1.78, .24); bow(1.30, 1.94, 2.22, .20)
    with k.at(-.062, 1.526, 1.205, ry=-25): wire(k, [(0, .05, 0), (0, 0, 0)], 'c81c1c', .001); k.box(-.023, -.105, -.002, .023, 0, .002, 'pa#cf1c1a', r=.002); k.box(-.013, -.090, .0021, .013, -.035, .0026, 'pa#e0b03a', lm=0); k.cyl((0, -.130, -.003), (0, -.130, .003), .015, 'gl#e8dcae', n=14); k.tube([(0, -.145, 0), (0, -.20, 0)], .0035, 'mt#c81c1c', n=4)
    with k.at(.475, 1.66, 1.31, ry=-40): k.lathe([(.001, -.105), (.040, -.105), (.046, -.09), (.040, -.045), (.034, -.040), (.001, -.040)], 'gl#c8262a', 16); k.lathe([(.043, -.092), (.047, -.088), (.043, -.082)], 'gl#e0b84a', 16); [k.ball(math.cos(i * 1.1) * .030, -.025 + .012 * (i % 3), math.sin(i * 1.1) * .018, .013, 'gl#' + ('e0b84a', 'd8342a', 'f0d47a')[i % 3], 7, 5) for i in range(9)]
    for x, y, z, r, c in ((1.30, 1.56, .16, .080, 'c8262e'), (1.42, 1.57, .30, .080, 'd8822a'), (1.33, 1.70, .28, .075, 'd9d02e'), (1.43, 1.70, .15, .075, 'c8262e'), (1.36, 1.56, .34, .060, '2f5ac8')): TO.ell(k, (x, y, z), (r, r * 1.14, r), 'gl#' + c, 18, 14)       # a bunch of balloons in the corner by the doors
