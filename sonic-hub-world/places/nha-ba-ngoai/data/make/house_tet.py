"""Tết Nhâm Thìn, 23 January 2012: the wild peach before the mirror. Its limbs were traced in two photographs, one from the room's western side and one from its back, and set at their depth by the lanterns, bows and balloons that all three cameras saw (they agree to a centimetre or two); one limb, the highest, only the camera at the back
has. The shoots are grown, not traced: short-spurred, most of them upright, as many as one counts there."""
from house_set import *
from house_flowers import painted
M.update(bowl12=dict(map='bowl12', color='#ffffff', tile=[1, 1], rough=.14), tinsel12=dict(cut('tinsel12', r=.24), clamp=False, metal=.25, shine=1.3), tetcard12=dict(cut('tetcard12', r=.35)))
LIMBS = dict(                                                                                # in the room, metres; how thick at the start, a third and two thirds along, at the end (radius)
    trunk=([(1.197, .600, 1.671), (1.209, .89, 1.69), (1.21, 1.01, 1.70), (1.21, 1.16, 1.74), (1.211, 1.275, 1.764)], (.0295, .0295, .028, .028)),
    west=([(1.211, 1.275, 1.764), (1.127, 1.359, 1.722), (1.050, 1.423, 1.681), (.997, 1.470, 1.652), (.947, 1.515, 1.621), (.883, 1.557, 1.586), (.827, 1.593, 1.563), (.768, 1.621, 1.539), (.706, 1.635, 1.512), (.648, 1.645, 1.490), (.583, 1.639, 1.463), (.504, 1.628, 1.434), (.428, 1.621, 1.405), (.355, 1.614, 1.376), (.291, 1.603, 1.349), (.220, 1.583, 1.321), (.142, 1.561, 1.292), (.064, 1.542, 1.246)], (.024, .0165, .0085, .004)),
    south=([(1.211, 1.275, 1.764), (1.241, 1.341, 1.797), (1.266, 1.414, 1.835), (1.255, 1.492, 1.900), (1.245, 1.566, 1.956), (1.237, 1.620, 2.008), (1.231, 1.664, 2.046), (1.226, 1.701, 2.114), (1.222, 1.730, 2.260), (1.240, 1.750, 2.480), (1.245, 1.760, 2.720)], (.0255, .0215, .014, .008)),
    low=([(1.186, 1.015, 1.711), (1.166, 1.081, 1.652), (1.128, 1.153, 1.607), (1.091, 1.235, 1.568), (1.069, 1.318, 1.554), (1.038, 1.391, 1.534), (.993, 1.450, 1.495), (.940, 1.505, 1.452), (.881, 1.547, 1.399), (.812, 1.573, 1.341), (.732, 1.587, 1.264), (.665, 1.579, 1.201), (.599, 1.564, 1.143)], (.021, .0125, .0065, .003)),
    over=([(1.241, 1.598, 1.965), (1.231, 1.666, 1.936), (1.223, 1.725, 1.884), (1.217, 1.769, 1.828), (1.176, 1.807, 1.783), (1.088, 1.823, 1.754), (.992, 1.823, 1.729), (.893, 1.802, 1.716), (.791, 1.795, 1.706), (.682, 1.806, 1.700), (.578, 1.824, 1.701), (.472, 1.831, 1.687), (.398, 1.858, 1.684), (.346, 1.882, 1.680), (.281, 1.930, 1.674)], (.014, .011, .0065, .003)),
    arch=([(1.231, 1.669, 2.046), (1.221, 1.742, 2.032), (1.214, 1.789, 1.992), (1.205, 1.827, 1.932), (1.143, 1.843, 1.897), (1.085, 1.848, 1.848), (1.007, 1.836, 1.805), (.943, 1.811, 1.763), (.886, 1.778, 1.715), (.835, 1.739, 1.662), (.781, 1.700, 1.610), (.738, 1.675, 1.562), (.701, 1.663, 1.520)], (.015, .012, .0065, .0028)),
    high=([(.987, 1.839, 1.746), (.897, 1.891, 1.770), (.815, 1.925, 1.785), (.736, 1.949, 1.801), (.670, 1.966, 1.815), (.582, 1.987, 1.842), (.522, 2.003, 1.866), (.451, 2.019, 1.896)], (.0085, .006, .0045, .003)),
    long=([(1.226, 1.730, 2.250), (1.140, 1.716, 2.168), (1.047, 1.779, 2.135), (1.000, 1.880, 2.115), (.950, 1.964, 2.093), (.871, 2.040, 2.059), (.768, 2.088, 2.015), (.651, 2.124, 1.965), (.535, 2.144, 1.915), (.405, 2.145, 1.859), (.275, 2.154, 1.803), (.145, 2.168, 1.747), (.016, 2.187, 1.692), (-.114, 2.206, 1.636)], (.011, .0095, .006, .003)),
    riser=([(1.070, 1.354, 1.555), (1.114, 1.426, 1.531), (1.171, 1.521, 1.528), (1.212, 1.619, 1.513), (1.225, 1.711, 1.478), (1.217, 1.769, 1.445)], (.007, .006, .005, .0045)),
    north=([(1.217, 1.769, 1.445), (1.235, 1.820, 1.283), (1.212, 1.834, 1.113), (1.167, 1.831, .961), (1.126, 1.823, .872), (1.098, 1.869, .846), (1.077, 1.965, .854), (1.057, 2.045, .876), (1.024, 2.131, .906)], (.0055, .005, .0042, .003)),
    thin=([(.617, 1.650, 1.479), (.573, 1.685, 1.464), (.500, 1.752, 1.451), (.435, 1.774, 1.424), (.386, 1.779, 1.406), (.323, 1.778, 1.380), (.273, 1.771, 1.349), (.193, 1.751, 1.304), (.134, 1.734, 1.273), (.109, 1.688, 1.253)], (.006, .0045, .0038, .003)),
    under=([(.372, 1.605, 1.379), (.318, 1.589, 1.351), (.254, 1.550, 1.323), (.187, 1.519, 1.286), (.130, 1.484, 1.246), (.072, 1.468, 1.211)], (.0055, .005, .0042, .0035)),
    tall=([(1.235, 1.700, 2.100), (1.205, 1.838, 2.296), (1.190, 1.947, 2.380), (1.200, 2.046, 2.470), (1.235, 2.101, 2.534), (1.270, 2.180, 2.609), (1.300, 2.274, 2.695), (1.310, 2.370, 2.775), (1.320, 2.460, 2.834)], (.0115, .0085, .006, .003)),
    end=([(1.245, 1.76, 2.70), (1.23, 1.79, 2.88), (1.20, 1.87, 3.04), (1.16, 1.89, 3.24)], (.008, .006, .0045, .003)), end2=([(1.244, 1.75, 2.60), (1.21, 1.62, 2.86), (1.17, 1.56, 3.08), (1.15, 1.59, 3.34)], (.007, .0055, .0042, .003)))
def shoot(k, p, d, L, w, g, out, mat, more=1):
    """a year's shoot: nearly straight, turning up a little, a spur or a bud's knot every four centimetres, now this side, now that; from some of them another shoot"""
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); b = g.normal(0, .035, 3) + [0, .05, 0]; P = [p + d * L * q + b * L * q * q for q in (0, .35, .70, 1.)]; k.tube([tuple(q) for q in P], [w, w * .82, w * .62, w * .42], mat, n=3, caps=False); at = lambda q: p + d * L * q + b * L * q * q
    s = nrm(np.cross(d, g.normal(0, 1, 3))); n = max(2, int(L / .042)); out.append(P[-1])
    for j in range(n):
        q = (j + .6 + g.uniform(-.2, .2)) / n; o = at(min(q, .97)); z = nrm(d * .75 + s * (1 if j % 2 else -1) * .8 + g.normal(0, .25, 3) + [0, .18, 0]); long_ = more and g.random() < .20
        if long_: shoot(k, o, z, L * g.uniform(.32, .55), w * .62, g, out, mat, 0)
        else: e = o + z * g.uniform(.010, .026); k.tube([tuple(o), tuple(e)], [w * .50, w * .34], mat, n=3, caps=False); out.append(e)
def tinsel(k, P, r, seed, u0=0.):
    """tinsel along a path: its picture on three bands that cross in the middle; small flowers of foil hang from it"""
    g = rng(seed); P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(4, int(s[-1] / .035)); t = np.linspace(0, s[-1], n); Q = np.stack([np.interp(t, s, P[:, i]) for i in range(3)], -1) + g.normal(0, .003, (n, 3)); d = nrm(np.gradient(Q, axis=0)); a = nrm(np.cross(d, [.13, .2, .97])); b = np.cross(d, a); w = r * g.uniform(.85, 1.12, n)
    for i in range(3):
        o = a * math.cos(i * 1.047 + .2) + b * math.sin(i * 1.047 + .2); k.net(np.stack([Q - o * w[:, None], Q + o * w[:, None]]), 'tinsel12', lm=0, two=True, uv=np.array([[(u0 + q / .64, v) for q in t] for v in ((.02, .98) if i % 2 else (.98, .02))]))
    for j in range(int(s[-1] / .055)): i = int(g.integers(n)); e = nrm(g.normal(0, 1, 3) + [0, -.4, 0]); petals(k, Q[i] + e * r * .85, e, .0115, .003, 5, 'foil#' + ('2a86d0', 'e0b430', '8a3cc4', '2a9c50', 'd83a3a')[int(g.integers(5))], .1, .62, 1, seg=1)
def ribbon12(k, x, y, z, L, w, seed, waves=1., n=12):
    """a tail of red satin, crumpled, hanging from (x, y, z): w how wide, one number or one at either end"""
    g = rng(seed); ph = g.uniform(0, 6.28, 5); q = np.linspace(0, 1, n); W_ = np.interp(q, np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(n, w); c = np.stack([x + waves * .010 * np.sin(q * 9 + ph[0]) * np.minimum(q * 5, 1), y - L * q, z + waves * .010 * np.sin(q * 7.4 + ph[1]) * np.minimum(q * 5, 1)], 1); a = ph[2] + waves * 1.25 * np.sin(q * 8 + ph[3]); h = W_ * (.72 + .28 * np.sin(q * 13 + ph[4])) / 2
    o = np.stack([np.cos(a) * h, h * .25 * np.sin(q * 11 + ph[0]), np.sin(a) * h], 1); k.net(np.stack([c - o, c + o * .15 + np.stack([-np.sin(a), 0 * a, np.cos(a)], 1) * .22 * h[:, None], c + o]), 'silk#d01c20', two=True, lm=0)
def wildpeach(k):
    """a great wild peach, grey with lichen and still bare but for a few buds, tinsel wound on it, bows, a tag, small lanterns; its bowl of blue and white under a red cloth, on a stool under golden satin"""
    g = rng(11); m = 'lichen'; out = []; at = lambda x, z: k.at(x, 0, z)
    with k.at(1.21, 0, 1.70), k.at(s=1.):
        for x in (-1, 1):
            for z in (-1, 1): k.tube([(x * .128, .330, z * .128), (x * .160, 0, z * .160)], .017, 'woodred' if 'woodred' in M else 'blackw', n=6)
            k.box(x * .146 - .009, .125, -.146, x * .146 + .009, .155, .146, 'blackw', lm=0); k.box(-.146, .125, x * .146 - .009, .146, .155, x * .146 + .009, 'blackw', lm=0)
        A = np.linspace(0, 2 * np.pi, 73); sq = lambda a, r: .88 * r / max(abs(math.cos(a)), abs(math.sin(a))); far = lambda a: .13 + .25 * abs(math.sin(2 * a)) ** 2.2                       # a square of satin laid over a square seat: long at its corners
        rows = [[(math.cos(a) * sq(a, .175) * f, .352, math.sin(a) * sq(a, .175) * f) for a in A] for f in (0.02, .55, 1.)] + [[(math.cos(a) * (min(sq(a, .185), .235) + .040 * t * (1 + .9 * math.sin(a * 11 + 1.3))), .348 - far(a) * t * .92, math.sin(a) * (min(sq(a, .185), .235) + .040 * t * (1 + .9 * math.sin(a * 11 + 1.3)))) for a in A] for t in (.12, .4, .7, 1.)]
        k.net(np.array(rows)[::-1], 'silk#b9963c', two=True)
        with k.at(0, .355, 0): k.disc(.126, .001, 'gl#dfe4ea', 28, up=False); painted(k, [(.126, 0), (.133, .010), (.172, .060), (.208, .125), (.220, .180), (.217, .225), (.202, .262), (.198, .268)], 'bowl12', 2, 40)
        rows = [[(math.cos(a) * r, .652 - d, math.sin(a) * r) for a in A] for r, d in ((.02, 0), (.11, .001), (.197, .004), (.220, .016))] + [[(math.cos(a) * (.225 + (.026 + .026 * math.sin(a * 8 + .8)) * t), .636 - (.105 + .022 * math.cos(a * 8 + 2.2)) * t, math.sin(a) * (.225 + (.026 + .026 * math.sin(a * 8 + .8)) * t)) for a in A] for t in (.35, .7, 1.)]
        k.net(np.array(rows)[::-1], 'silk#c2181e', two=True); k.solid((-.2, 0, -.2), (.2, .9, .2))
    C = {}; face_ = lambda p: p[0] + .1386 * p[1]                                           # (how near the leaning mirror: nothing grows through it)
    for n, (P, w) in LIMBS.items():
        P = np.array(cr(P, 2)); C[n] = P; W_ = np.interp(np.linspace(0, 1, len(P)), (0, .33, .67, 1), w); k.tube([tuple(p) for p in P], list(W_), m, n=9 if w[0] > .015 else 6)
        if n == 'trunk': continue
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = (.26 if n in ('west', 'south', 'low') else .05) * s[-1] + .03
        while t < s[-1] - .02:
            i = int(np.searchsorted(s, t)); p = P[i - 1] + (P[i] - P[i - 1]) * ((t - s[i - 1]) / max(s[i] - s[i - 1], 1e-6)); d = nrm(P[i] - P[i - 1]) * .45 + g.normal(0, .55, 3) * [1, .5, 1] + [0, .85 if n != 'low' else .45, 0]; L = g.uniform(.09, .30) * (1. if W_[i] < .012 else .75)
            if 1.33 < p[2] < 2.32 and face_(p + nrm(d) * L) > 1.45: d[0] = -abs(d[0]) - .2
            if p[0] + nrm(d)[0] * L < 1.44: shoot(k, p, d, L, float(np.clip(W_[i] * .42, .0019, .0034)), g, out, 'mt#6f6055')
            t += g.uniform(.046, .100)
    for i in range(30): k.ball(*(out[int(g.integers(len(out)))] + g.normal(0, .001, 3)), .0036, 'mt#8a5058', 4, 3, 1.3)
    W_ = C['west']; tinsel(k, W_[8:-2] + [0, -.010, .010], .029, 3); tinsel(k, [(.947, 1.505, 1.640), (.935, 1.42, 1.665), (.930, 1.30, 1.672), (.938, 1.20, 1.670), (.926, 1.12, 1.675)], .031, 5, .4); tinsel(k, np.concatenate([C['trunk'][4:] + [-.030, 0, .016], C['south'][1:7] + [-.024, .004, .018], C['south'][7:-2] + [-.006, .014, .010]]), .030, 4, .7)
    def lantern(x, y, z, top, s=1., tail=True):
        """a paper lantern as big as a walnut, gilt at both ends, its middle at (x, y, z), hung from (x, top, z)"""
        r = .0225 * s; wire(k, [(x, top, z), (x, y + r, z)], 'c8a24a', .0007); A = np.linspace(0, 2 * np.pi, 17); k.net(np.array([[(x + math.cos(a) * r * q * (1 + .035 * math.cos(a * 8)), y + h * r * .84, z - math.sin(a) * r * q * (1 + .035 * math.cos(a * 8))) for a in A] for h, q in ((-1., .42), (-.72, .80), (-.3, .985), (.15, 1.), (.6, .86), (1., .42))]), 'gl#cc1a1a', lm=0)
        [k.cyl((x, y + z0 * r, z), (x, y + z1 * r, z), r * .46, 'gl#d9b04a', n=10) for z0, z1 in ((.80, 1.06), (-1.10, -.80))]
        if tail: k.cyl((x, y - r * 1.55, z), (x, y - r * 1.1, z), r * .20, 'gl#d9b04a', n=6); [k.tube([(x + q * .0025 * s, y - r * 1.5, z), (x + q * .0045 * s, y - r * 3.6, z + q * .001)], .0013, 'mt#c81c1c', n=3) for q in (-1, 0, 1)]
    lantern(.580, 1.959, 1.927, 2.140); lantern(.345, 2.094, 1.833, 2.142, .95); lantern(.591, 1.797, 1.704, 1.822, .80, False)
    # the bows, each where two cameras or three had it; the great one hangs from a shoot of the highest limb
    k.tube([(.862, 2.045, 2.056), (.846, 2.200, 2.050), (.832, 2.355, 2.043)], [.0040, .0032, .0022], 'mt#6f6055', n=5)
    ribbon12(k, .832, 2.330, 2.043, .260, (.050, .046, .020, .026), 21, .8, 14); ribbon12(k, 1.087, 2.030, .869, .175, .024, 22); ribbon12(k, 1.080, 2.028, .876, .150, .020, 23); ribbon12(k, 1.000, 1.950, 1.856, .235, (.030, .036, .032), 24, .9, 13); ribbon12(k, 1.012, 1.945, 1.850, .165, .022, 25)
    ribbon12(k, .905, 1.545, 1.428, .100, .012, 26, 1.25, 12); ribbon12(k, .935, 1.530, 1.440, .150, .013, 27, 1.25, 14); [TO.ell(k, p, (.012, .010, .012), 'silk#d01c20', 7, 5) for p in ((1.084, 2.030, .872), (1.005, 1.950, 1.853), (.832, 2.335, 2.043))]
    with k.at(.878, 2.088, 2.062, ry=-30): wire(k, [(0, 0, 0), (0, -.05, 0)], 'c81c1c', .0009); [TO.ell(k, (0, -.052 - .021 * i, 0), (.0085, .010, .006), 'gl#' + ('e0b03a', 'c8261c')[i % 2], 8, 5) for i in range(4)]; k.box(-.016, -.178, -.006, .016, -.134, .006, 'gl#c8301c', r=.004); k.box(-.010, -.168, -.0066, .010, -.144, .0066, 'gl#e6bc48', r=.002, lm=0)
    with k.at(-.062, 1.526, 1.205, ry=-25): wire(k, [(0, .05, 0), (0, 0, 0)], 'c81c1c', .001); k.box(-.023, -.105, -.002, .023, 0, .002, 'pa#cf1c1a', r=.002); k.box(-.013, -.090, .0021, .013, -.035, .0026, 'pa#e0b03a', lm=0); k.cyl((0, -.130, -.003), (0, -.130, .003), .015, 'gl#e8dcae', n=14); k.tube([(0, -.145, 0), (0, -.20, 0)], .0035, 'mt#c81c1c', n=4)
    with k.at(.357, 1.757, 1.441, ry=-32): k.quad((-.0365, -.204, 0), (.0365, -.204, 0), (.0365, -.010, 0), (-.0365, -.010, 0), 'tetcard12', [[0, 0], [1, 0], [1, 1], [0, 1]], 0, two=True); wire(k, [(0, .012, 0), (0, -.012, 0)], 'c81c1c', .0009)
    ribbon12(k, .355, 1.555, 1.441, .125, .021, 28, .8); ribbon12(k, .361, 1.555, 1.443, .095, .017, 29, .9)
    for x, y, z, r, c in ((.815, 1.505, .985, .068, 'cc2a34'), (.950, 1.500, .905, .064, 'e08a2a'), (.848, 1.574, 1.143, .061, 'd6cc2e'), (.985, 1.560, 1.080, .062, 'd8364a'), (.928, 1.470, 1.035, .054, '2f5ac8')): TO.ell(k, (x, y, z), (r, r * 1.08, r), 'gl#' + c, 20, 14)                    # a bunch of balloons under the limbs, on the way to the doors
