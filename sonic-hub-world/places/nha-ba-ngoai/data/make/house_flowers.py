"""Flowers that photographs show from near by, every bloom put where the picture has it: across and up from the picture itself, how far toward the camera or from it by its size or, where that says nothing, by guess.
24/2/2008: tulips before the mirror. 16 and 23/2/2013: at the back of the long room red roses, lilies and a globe of small roses."""
from house_things import *
M.update({n: dict(map=n, color='#ffffff', tile=[1, 1], clamp=True, rough=.62, two=True, shade=True, thin=.35) for n in ('tulippetal', 'lilypetal', 'lilyyellow')})
M.update(leafvase=dict(map='leafvase', color='#ffffff', tile=[.484, .204], rough=.14), redleafvase=dict(map='redleafvase', color='#ffffff', tile=[.40, .28], rough=.16))
def painted(k, prof, mat, rep, n=40):
    """turned round the y axis with a picture laid round it, rep times; its foot at the first point of prof"""
    p = np.array(prof, float); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; t = np.linspace(0, 6.28319, n + 1); k.net(np.array([[(math.cos(a) * r, y, -math.sin(a) * r) for a in t] for r, y in p]), mat, lm=0, two=True, uv=np.stack(np.meshgrid(np.linspace(0, rep, n + 1), l / l[-1]), 2))
def strap(k, P, w, mat, face=(0, 0, 1.), m=4):
    """a long leaf along the points P, w its half breadth, a little hollow along its middle"""
    C = cr(P, m); t = nrm(np.gradient(C, axis=0)); s = nrm(np.cross(t, np.asarray(face, float))); n = np.cross(s, t); u = np.linspace(0, 1, len(C)); q = w * np.sin(np.pi * np.clip(.10 + .90 * u, 0, 1)) ** .75; k.net(np.stack([C + s * (z * q)[:, None] + n * (abs(z) * q * .30)[:, None] for z in (-1, 0, 1)], 1), mat, two=True)
def tulipbud(k, o, d, L=.052, r=.0175, open_=0., mat='tulippetal'):
    """a tulip still shut: three petals over three, their tips drawn together (open_: how far they part)"""
    d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float); V = np.linspace(0, 1, 8); U = np.linspace(-1, 1, 5)
    for q in (1, 0):
        for i in range(3):
            a0 = (i + .5 * q) * 2.0944; R_ = r * (.95 if q else 1.) * np.sin(np.pi * np.clip(.13 + V * .80, 0, 1)) ** .62 * (1 - .34 * V ** 5) + open_ * r * V ** 2; hw = 1.16 * np.sin(np.pi * np.clip(.28 + V * .70, 0, 1)) ** .55; y = L * V * (1. if q else .97)
            P = np.array([[o + d * (y[j] - .004 * abs(z) * V[j]) + (u * math.cos(a0 + z * hw[j]) + v * math.sin(a0 + z * hw[j])) * R_[j] * (1 + .05 * z * z) for z in U] for j in range(8)]); k.net(P, mat, two=True, uv='unit' if 0 else np.stack(np.meshgrid(np.linspace(0, 1, 5), V), 2))
def stem(k, P, r, c): k.tube([tuple(p) for p in cr(P, 4)], r, 'mt#' + c, n=6)
# ── 24/2/2008 ──
RT8, IN8 = np.array([-.60, 0, .80]), np.array([.80, 0, .60])                                 # in that picture to the right, and away from the camera
def tulips08(k):
    """the vase of that February on its paper lace: a cone of pale peach on a round belly painted with leaves; nine pink tulips seamed with cream that have begun to bend, long leaves, some fallen over the lip"""
    k.lathe([(.040, 0), (.046, .003), (.061, .016), (.0735, .040), (.0775, .066), (.071, .092), (.054, .113), (.0365, .124)], 'leafvase', 34); k.lathe([(.0345, .124), (.0350, .127), (.0632, .206), (.0645, .212), (.0628, .2125), (.0560, .196), (.036, .135)], 'gl#e9bf86', 34)
    for r, y in ((.0350, .1262), (.0628, .2050)): k.lathe([(r - .0002, y - .001), (r + .0009, y), (r + .0006, y + .0012)], 'gl#c4525a', 34)
    k.lathe([(.0632, .2062), (.0650, .2122), (.0626, .2130)], 'gl#f3ece0', 34); k.disc(.048, .185, 'mt#4a5a34', 20); Y = .205; at = lambda x, y, z: RT8 * x + IN8 * z + np.array([0, Y + y, 0])
    for (x, y, z), lean, L in (((-.232, .226, .03), (-.95, .55, .1), .050), ((-.151, .205, -.05), (-.80, .62, -.1), .058), ((-.122, .240, .05), (.18, 1, .1), .050), ((-.090, .240, -.02), (-.08, 1, 0), .050), ((-.066, .278, .06), (.42, .90, .1), .050), ((.055, .272, -.03), (.45, .90, -.1), .058), ((.026, .212, .07), (.40, .9, .2), .050), ((.118, .200, .0), (.22, 1, 0), .050), ((.027, .120, -.07), (.02, 1, -.15), .052)):
        e = at(x, y, z); d = nrm(RT8 * lean[0] + [0, lean[1], 0] + IN8 * lean[2]); f = at(np.sign(x) * min(.030, abs(x) * .3), -.02, z * .2); stem(k, [f, f * .45 + e * .55 + [0, .030, 0] - d * [.03, 0, .03], e - d * .012, e], .0036, '86a05c'); tulipbud(k, e, d, L)
    # the leaves, as they stand and hang (across, up, inward), their half breadth
    for P, w in (([(-.03, -.02, 0), (-.08, .10, .01), (-.15, .185, .02), (-.205, .200, .03)], .0095), ([(-.02, -.02, .01), (-.09, .09, .03), (-.16, .16, .05), (-.23, .195, .06)], .010), ([(.0, -.02, .01), (.004, .12, .02), (.012, .22, .02), (.017, .30, .02)], .0085), ([(.01, -.02, 0), (.035, .06, -.01), (.055, .14, -.01), (.075, .195, 0)], .017), ([(.02, -.02, 0), (.075, .06, .01), (.125, .14, .02), (.165, .195, .03)], .0095), ([(.0, -.02, -.02), (.020, .05, -.03), (.024, .10, -.03), (.018, .135, -.03)], .021), ([(-.01, -.02, -.01), (-.03, .06, -.02), (-.055, .11, -.02), (-.09, .13, -.01)], .013),
                 ([(-.045, .0, -.01), (-.085, .055, -.02), (-.118, .045, -.03), (-.130, -.03, -.03), (-.132, -.075, -.03)], .0095), ([(-.045, .0, -.03), (-.090, .000, -.05), (-.130, -.030, -.06), (-.165, -.050, -.06)], .012), ([(-.040, .005, .03), (-.070, .02, .04), (-.082, -.03, .05), (-.086, -.10, .05)], .013), ([(.045, .0, .02), (.072, .022, .03), (.085, -.02, .03), (.070, -.085, .03)], .014), ([(.0, .0, -.05), (.012, .045, -.066), (.034, .01, -.084), (.052, -.055, -.080)], .012)): strap(k, [at(*p) for p in P], w, 'leafy#5d8f4e', -IN8)
def newyearcard(k):
    """a salmon-coloured card that leans against it: no word of it is written out, no seal"""
    k.box(-.080, 0, 0, .080, .105, .0012, 'pa#e8737c', lm=0); k.disc(.001, 0, 'pa#e8737c', 6); [k.box(-.030 + i * .001, .058, .0013, .030, .0592, .0016, 'pa#c8303a', lm=0) for i in (0,)]; k.box(.018, .022, .0013, .058, .0232, .0016, 'pa#a8404a', lm=0); k.box(.024, .016, .0013, .052, .0172, .0016, 'pa#a8404a', lm=0)
# ── February 2013 ──
def rosebloom(k, o, d, r, c, open_=.5, seed=0):
    """a red rose of the shop: a round cup as deep as it is wide, petals laid one over the next, the lips of the outer ones rolled back, the heart shut in a twist"""
    g = rng(seed, 5); o, d = np.asarray(o, float), nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.3, .2, 1.])); v = np.cross(d, u); U = np.linspace(-1, 1, 5); P0 = o - d * r * 1.05
    for q, (n, R_, H, hw, roll) in enumerate(((3, 1.0, 1.62, 1.22, .30), (3, .86, 1.92, 1.18, .14))):
        V = ((0, .20), (.30, .86), (.64, 1.03), (.90, .96), (1.0, .98 + roll * open_))
        for i in range(n):
            a0 = (i + .5 * q) / n * 6.2832 + g.normal(0, .12); f = g.uniform(.93, 1.05); P = np.array([[P0 + d * r * H * f * (t - .10 * abs(z) ** 2.5 * (t > .5)) + (u * math.cos(a0 + z * hw) + v * math.sin(a0 + z * hw)) * r * R_ * w * (1 + .045 * z) for z in U] for t, w in V]); k.net(P, 'leafy#' + c, two=True)
    A = np.linspace(0, 2 * np.pi, 9); dark = '%02x%02x%02x' % tuple(int(int(c[j:j + 2], 16) * .78) for j in (0, 2, 4))
    k.net(np.array([[P0 + d * r * (y + .05 * math.sin(a * 2 + y)) + (u * math.cos(a) + v * math.sin(a)) * r * w for a in A] for y, w in ((.9, .70), (1.72, .66), (1.98, .50), (1.90, .36))]), 'leafy#' + c, two=True); k.net(np.array([[P0 + d * r * y + (u * math.cos(a) + v * math.sin(a)) * r * w for a in A] for y, w in ((1.55, .40), (1.96, .30), (2.02, .14), (1.86, .02))]), 'leafy#' + dark, two=True)
    [k.net(np.array([[P0 + (u * math.cos(a + z * .28) + v * math.sin(a + z * .28)) * r * (.30 + .62 * t) - d * r * .55 * t * t * f + d * r * .08 for z in (-1 + t, 1 - t)] for t in (0, .5, .96)]), 'leafy#4a7038', two=True) for a, f in ((.4, 1.), (1.9, .5), (3.3, 1.2), (4.9, .8))]
def leaflet(k, p, d, L, w, c, up=(0, 1., .1), plain=False):
    """one broad pointed leaf, folded a little along its middle and drooping to its tip (plain: one of hundreds, with a corner less on either side)"""
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); s = nrm(np.cross(d, np.asarray(up, float))); n = np.cross(s, d); k.net(np.array([[p + d * L * t + s * z * w * q + n * (.18 * abs(z) * w * q - .16 * L * t * t) for z in (-1, 0, 1)] for t, q in (((0, .10), (.42, 1.), (1., .03)) if plain else ((0, .10), (.28, .92), (.60, .86), (1., .03)))]), 'leafy#' + c, two=True)
def sprigs(k, n, c, sp, L, cs, seed, down=.2):
    """rose leaves by threes about the middle c, within sp of it, looking outward"""
    g = rng(seed); c, sp = np.asarray(c, float), np.asarray(sp, float)
    for i in range(n):
        q = nrm(g.normal(0, 1, 3)); p = c + q * sp * g.uniform(.45, 1.) ** .7; d = nrm(q * [1, .4, 1] + [0, -down, 0] + g.normal(0, .35, 3)); s = nrm(np.cross(d, [0, 1, .05])); l = L * g.uniform(.8, 1.15); m = cs[i % len(cs)]; up = nrm(np.array([0, 1., 0]) + q * .8)
        leaflet(k, p + d * l * .5, d, l, l * .33, m, up, True); [leaflet(k, p + d * l * .28, nrm(d * .55 + s * z), l * .82, l * .28, m, up, True) for z in (-1, 1)]
ROSES13 = [(.023, 1.441, 7.647, .026), (-.100, 1.443, 7.639, .031), (-.031, 1.427, 7.775, .026), (-.105, 1.490, 7.719, .030), (-.168, 1.453, 7.726, .031), (-.101, 1.467, 7.870, .026), (-.241, 1.487, 7.790, .032), (-.264, 1.441, 7.779, .034), (-.257, 1.427, 7.896, .029), (-.235, 1.409, 8.000, .027), (-.317, 1.368, 7.863, .032), (-.243, 1.388, 7.678, .037), (.026, 1.367, 7.565, .028), (-.049, 1.375, 7.595, .030), (-.135, 1.372, 7.572, .035), (-.164, 1.361, 7.606, .035), (-.007, 1.311, 7.530, .030), (-.118, 1.283, 7.566, .034), (-.322, 1.324, 7.763, .036), (-.376, 1.324, 7.895, .034), (-.344, 1.380, 8.000, .028), (-.431, 1.336, 7.934, .035),
          (-.170, 1.500, 7.930, .030), (-.050, 1.390, 7.930, .030), (-.330, 1.300, 7.640, .032)]      # the last three stand behind the others and are guessed
def roseleaves(k, n, c, sp, L, seed, down=.2):
    """a rose's leaves, five leaflets each, from the picture of leaves (herbs17), about the middle c, within sp of it, looking outward and a little down"""
    g = rng(seed); c, sp = np.asarray(c, float), np.asarray(sp, float); V = (0, .34, .70, 1.)
    for i in range(n):
        q = nrm(g.normal(0, 1, 3)); p = c + q * sp * g.uniform(.45, 1.) ** .7; d = nrm(q * [1, .4, 1] + [0, -down, 0] + g.normal(0, .35, 3)); up = nrm(np.array([0, 1., 0]) + q * .8 + g.normal(0, .15, 3)); s = nrm(np.cross(d, up)); m = np.cross(s, d); l = L * g.uniform(.82, 1.16); w = l * .36
        k.net(np.array([[p + d * l * (t - .12 * t * t) + s * z * w + m * (.16 * abs(z) * w - .20 * l * t * t) for z in (-1, 0, 1)] for t in V]), 'herbs17', lm=0, two=True, uv=np.array([[((3.5 + .49 * z) / 4, .01 + .98 * t) for z in (-1, 0, 1)] for t in V]))
def roses13(k, o):
    """the red roses of 23/2/2013 in the white jug, o: where its foot stands"""
    o = np.array(o, float); g = rng(231); foot = np.array([0, .235, 0]); m = np.array([-.17, 1.02, 7.78]) - o
    for i, (x, y, z, r) in enumerate(ROSES13):
        e = np.array([x, y, z]) - o; d = nrm((e - m) * [1.15, 1, 1.15] + g.normal(0, .05, 3)); rosebloom(k, e, d, r * 1.02, ('a81226', '960e20', 'b81a30')[i % 3], g.uniform(.2, .9), i); s = e - d * r; k.tube([tuple(p) for p in cr([foot + [g.normal(0, .015), 0, g.normal(0, .015)], foot * .45 + s * .55 + g.normal(0, .012, 3), s], 3)], .0028, 'mt#46603a', n=4)
    TO.ell(k, (.0, .45, -.02), (.052, .13, .048), 'mt#1c2b20', 10, 8); roseleaves(k, 84, (.02, .44, -.02), (.21, .17, .18), .118, 232); roseleaves(k, 88, (-.02, .585, -.01), (.235, .10, .20), .108, 234, .1); roseleaves(k, 36, (.02, .33, .0), (.17, .08, .14), .110, 233, .5)
def lilybloom(k, o, d, L, mat, seed=0, wide=.0265):
    """an oriental lily wide open: three broad petals over three narrow ones, bent back at their ends, six dark anthers"""
    g = rng(seed, 9); d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float); V = np.linspace(0, 1, 7); a00 = g.uniform(0, 2)
    for i in range(6):
        b = i % 2; a = a00 + i * 1.0472 + g.normal(0, .06); ra = u * math.cos(a) + v * math.sin(a); ta = np.cross(d, ra); l = L * (1.0 if b else .94) * g.uniform(.93, 1.05); w = wide * (1.25 if b else .78); el = np.radians(62) - np.radians(88 if b else 80) * V ** 1.2; step = np.stack([np.cos(el), np.sin(el)], 1) * l / 6; q = np.r_[[[0, 0]], np.cumsum(step[:-1], 0)]; hw = w * np.sin(np.pi * np.clip(.16 + .82 * V, 0, .985)) ** .7
        k.net(np.array([[o + ra * (q[j, 0] + .004) + d * (q[j, 1] + (.10 * abs(z) + .05 * b) * hw[j]) + ta * hw[j] * z for z in (-1, 0, 1)] for j in range(7)]), mat, two=True, uv=np.stack(np.meshgrid([0, .5, 1], V), 2))
    for i in range(6): a = i * 1.0472 + .5; ra = u * math.cos(a) + v * math.sin(a); e = o + d * L * .62 + ra * L * .20; k.tube([tuple(o + d * .01), tuple(o + d * L * .4 + ra * L * .07), tuple(e)], .0010, 'mt#c9d49a', n=3, caps=False); k.box(*(e - [.0045, .0016, .0016]), *(e + [.0045, .0016, .0016]), 'mt#5a2418', lm=0)
def lilybud(k, a, b, r, c): a, b = np.array(a, float), np.array(b, float); k.tube([tuple(a + (b - a) * t) for t in (0, .18, .45, .75, .93, 1)], [r * .35, r * .78, r, r * .82, r * .42, r * .1], 'leafy#' + c, n=8)
def lilies13(k):
    """the lilies of that week: a fat black vase with a stem of red leaves run round it, on white paper lace; pink ones white at the edge, two yellow, long buds"""
    k.lathe([(.001, 0), (.040, 0), (.043, .006), (.054, .070), (.062, .140), (.0635, .185), (.056, .240), (.043, .278), (.040, .290), (.042, .298), (.037, .298), (.034, .280)], 'redleafvase', 30); g = rng(313); f = np.array([0, .28, 0]); o = np.array([1.28, .76, 7.66]); V = np.array([-.774, .121, -.622])      # (V: toward the camera)
    for i, ((x, y, z), lean, m, L) in enumerate((((1.440, 1.419, 7.470), (.30, .25, -.35), 'lilypetal', .098), ((1.330, 1.400, 7.600), (0, .35, 0), 'lilyyellow', .095), ((1.200, 1.385, 7.700), (-.10, .20, .05), 'lilypetal', .118), ((1.130, 1.405, 7.850), (-.10, .25, .45), 'lilypetal', .100), ((1.310, 1.255, 7.550), (.05, .12, -.05), 'lilypetal', .108), ((1.390, 1.165, 7.460), (.12, -.05, -.25), 'lilypetal', .112), ((1.255, 1.500, 7.780), (.0, 1.05, .1), 'lilypetal', .098), ((1.350, 1.470, 7.660), (.05, 1.15, 0), 'lilyyellow', .088), ((1.400, 1.300, 7.560), (.25, .10, .30), 'lilypetal', .098), ((1.215, 1.300, 7.640), (-.25, -.10, .15), 'lilypetal', .092))):
        e = np.array([x, y, z]) - o; d = nrm(V + lean); lilybloom(k, e - d * .035, d, L, m, i); s = e - d * .040; stem(k, [f, f * .4 + s * .6 - d * .04, s], .0036, '5a7a44')
    for a, b, c in (((1.185, 1.488, 7.883), (1.178, 1.583, 7.888), 'e6e3b8'), ((1.400, 1.478, 7.594), (1.448, 1.548, 7.560), 'b4c088'), ((1.322, 1.520, 7.725), (1.338, 1.612, 7.722), 'e0b8b0'), ((1.440, 1.225, 7.469), (1.500, 1.288, 7.440), 'c2b488')): a, b = np.array(a) - o, np.array(b) - o; lilybud(k, a, b, .0145, c); stem(k, [f, f * .35 + a * .65 + [0, .02, 0], a], .0028, '5a7a44')
    for i in range(46): a = g.uniform(0, 6.28); t = g.uniform(.0, .85); y0 = .29 + .30 * t; q = .05 + .03 * t; L = g.uniform(.09, .15); strap(k, [(math.cos(a) * q * .4, y0, math.sin(a) * q * .4), (math.cos(a) * (q + L * .5), y0 + .030, math.sin(a) * (q + L * .5)), (math.cos(a) * (q + L), y0 - .010 - .05 * g.random(), math.sin(a) * (q + L))], .0125, 'leafy#36563a', (0, 1, .01), 3)
def globe13(k):
    """the globe of violet glass on the television and its bunch: small roses, cream, peach and rust, white specks of gypsophila between them, a few lilac flowers and a big dull leaf at one side"""
    k.lathe([(.034, 0), (.040, .003), (.066, .026), (.082, .060), (.0835, .082), (.074, .112), (.050, .138), (.040, .146), (.042, .152), (.036, .150), (.001, .140)], 'gl#3a1488', 34); g = rng(213); c0 = np.array([0, .175, 0])
    TO.ell(k, (0, .230, 0), (.118, .115, .108), 'mt#2c4226', 12, 8); sprigs(k, 34, (0, .215, 0), (.160, .080, .140), .050, ('34502e', '3f5f38', '4a6a3c'), 214, .35); n = 84; f = lambda d: d * [1 - .24 * max(0, d[1]), 1, 1 - .24 * max(0, d[1])]
    for i in range(n): t = (i + .5) / n; y = 1 - t * 1.20; q = math.sqrt(max(0, 1 - y * y)) ** .85; a = i * 2.39996; d = np.array([math.cos(a) * q, y, math.sin(a) * q]); rosehead(k, c0 + f(d) * [.182, .200, .164] * (1 + .07 * math.sin(i * 7.3)) + [0, .030 if i == 0 else 0, 0], d + [0, .15, 0], .0205, ('ecc8b4', 'e8bfa6', 'c2512a', 'f0dcc8', 'e4b0a0', 'eccdb4', 'c8603a', 'f0d4c4')[i % 8], 7)
    for i in range(230): d = nrm(g.normal(0, 1, 3) * [1, .8, 1] + [0, .55, 0]); (k.ball(*(c0 + f(d) * [.186, .206, .168] * g.uniform(.92, 1.05)), .0036, 'mt#efeee6', 4, 2) if d[1] > -.12 else None)
    for i in range(12): d = nrm(np.array([-.74, .02 + g.normal(0, .22), .62]) + g.normal(0, .15, 3)); k.ball(*(c0 + d * [.205, .19, .185]), .0105, 'leafy#' + ('8a86b0', '9a94bc', '5a3a78')[i % 3], 6, 4, .7)
    strap(k, [(-.050, .150, .050), (-.095, .200, .084), (-.130, .195, .112), (-.150, .160, .126)], .050, 'leafy#6f8a5a', (.3, .5, -.8), 4)
# ── Tết 2014 ──
def kumquat14(k):
    """2/2/2014: a small round kumquat against the pilaster, dark green, the fruit hanging at its rim, a string of tinsel over it. The pot and what it stood on are hidden in the picture and guessed"""
    k.lathe([(.001, 0), (.085, 0), (.092, .008), (.120, .120), (.132, .205), (.142, .212), (.142, .228), (.126, .230), (.120, .205), (.001, .200)], 'gl#7a4a2c', 30); g = rng(214); c = np.array([0, .64, 0]); T = [(0, .19, 0), (.006, .30, .004), (-.004, .40, 0), (.004, .50, .004)]; k.tube([tuple(p) for p in cr(T, 3)], [.013, .012, .012, .011, .011, .010, .010, .009, .009, .008], 'mt#6a5a40', n=7)
    for i in range(11): a = i * 2.4; e = c + np.array([math.cos(a) * .17, (i % 5 - 2.2) * .055, math.sin(a) * .15]); k.tube([tuple(p) for p in cr([(0, .38 + .012 * i, 0), tuple(e * [.5, .6, .5] + [0, .40 * .52, 0]), tuple(e)], 3)], .0035, 'mt#6a6a40', n=4)
    k.lathe([(.119, .2062), (.060, .2085), (.001, .2090)], 'mt#3d2f24', 20); TO.ell(k, tuple(c), (.070, .072, .064), 'mt#1c3519', 10, 7); sprigs(k, 150, c, (.128, .122, .112), .046, ('2c5a24', '34682a', '27501f'), 219, -.1); sprigs(k, 230, c, (.205, .195, .180), .044, ('3f7a30', '4f8f3a', '35682a', '5f9f44'), 215, -.1)
    for i in range(20): a = i * 2.4 + .4; y = -.75 + 1.25 * ((i * .618) % 1.) - (.15 if i % 3 == 0 else 0); q = math.sqrt(max(.1, 1 - min(1, y * y))); p = c + np.array([math.cos(a) * q * .222, y * .205, math.sin(a) * q * .196]); k.ball(*p, .0165, 'gl#' + ('e8861e', 'f09a2a', 'd9741a')[i % 3], 10, 7, .94); k.tube([(p[0], p[1] + .015, p[2]), (p[0] * .93, p[1] + .045, p[2] * .93)], .0014, 'mt#5a7a34', n=3, caps=False)
    garland(k, cr([(-.20, .72, .04), (-.12, .83, .12), (-.02, .80, .18), (.06, .70, .20), (.05, .60, .205), (.07, .50, .19)], 6), ('b8c4e0', 'e8a8d0', '6fc0d8', 'e8ecf2'), .022, 216, 90)
