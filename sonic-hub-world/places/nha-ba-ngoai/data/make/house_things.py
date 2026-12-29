"""What stands in the house on phố Cầu Gỗ, one function a thing, each made after the family's photographs of it. Metres; a thing stands on y 0 about x 0, its front to +z.
Sizes: from the photographs, by things of known size beside them (a door of 2.1 m, a tile of 30 or 50 cm, a grown man)."""
import sys, os; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
import cv2
from flat import *; import plants, things_out as TO, mats; from things import ribbon; from living import tvset; M = mats.M
cut = lambda m, c='#ffffff', r=.5, **k: dict(map=m, color=c, tile=[1, 1], clamp=True, rough=r, two=True, alpha='cut', **k)
pic = lambda m, r=.5, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=r, **k)
def pq(k, x0, y0, x1, y1, z, mat, lm=None, back=False): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm) if not back else k.quad((x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z), mat, [[1, 0], [0, 0], [0, 1], [1, 1]], lm)
def pq2(k, x0, z0, x1, z1, y, mat, lm=None): k.quad((x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
rng = lambda *a: np.random.default_rng(a)
def cr(P, m=6):
    """a smooth line through points (Catmull and Rom)"""
    P = np.asarray(P, float); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); t = np.linspace(0, 1, m, endpoint=False)[:, None]; o = [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(Q[:-3], Q[1:-2], Q[2:-1], Q[3:])]; return np.concatenate(o + [P[-1:]])
def mirrored(P): P = np.asarray(P, float).copy(); P[:, 0] *= -1; return P
# ── the front doors: four leaves that fold in pairs, a row of lights over them ──
def leaf_(k, w, h, mat='doorw', t=.042, scroll='doorscroll', g=None, lever=0, brass=True):
    """a leaf, hinge at x 0 in the plane z 0: a fielded panel below, above it clear glass under a bow, the white iron behind the glass (at -z: the side of the yard)"""
    s = .078; g0, g1 = g or (.93, h - .10); z = t / 2; b = lambda *q, **o: k.box(*q, mat, r=.004, **o)
    b(0, 0, -z, s, h, z, grain='y'); b(w - s, 0, -z, w, h, z, grain='y'); b(s, 0, -z, w - s, .16, z, grain='x'); b(s, g0 - .13, -z, w - s, g0, z, grain='x'); b(s, g1, -z, w - s, h, z, grain='x')
    for q in (1, -1):
        with k.at(0, 0, 0) if q > 0 else k.at(w, 0, 0, ry=180): field(k, rect(s, .16, w - s, g0 - .13), [(0, z), (.005, z - .006), (.010, z - .016), (.034, z - .016), (.060, z - .003), (.066, z - .003)], mat, lm=0)
    k.box(s - .012, .15, -.006, w - s + .012, g0 - .12, .006, mat, lm=0)                                      # (nothing shines round the panel's edge)
    c, a = w / 2, (w - 2 * s) / 2; rise = .075; t_ = np.linspace(0, math.pi, 13); P = [(c + a * math.cos(u), g1 - rise + rise * math.sin(u)) for u in t_]
    for q in (z - .003, -z + .003):
        for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]): k.add([[x1, y1, q], [x0, y0, q], [x0, g1, q], [x1, g1, q]], [[0, 0, 1 if q > 0 else -1]] * 4, [[y1, x1], [y0, x0], [g1, x0], [g1, x1]], [[0, 1, 2], [0, 2, 3]] if q > 0 else [[0, 2, 1], [0, 3, 2]], mat, lm=0)
    for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]): k.add([[x0, y0, z - .003], [x1, y1, z - .003], [x1, y1, -z + .003], [x0, y0, -z + .003]], [[0, -1, 0]] * 4, [[x0, 0], [x1, 0], [x1, t], [x0, t]], [[0, 1, 2], [0, 2, 3]], mat, lm=0)
    for x in (s, w - s): k.box(x - .006, g0, z - .004, x + .006, g1 - rise, z + .004, mat, lm=0)
    k.box(s, g0 - .002, z - .004, w - s, g0 + .010, z + .004, mat, lm=0)
    k.quad((s, g0, 0), (w - s, g0, 0), (w - s, g1, 0), (s, g1, 0), 'glass', lm=0); scroll and pq(k, s + .004, g0 + .004, w - s - .004, g1 - .004, -.012, scroll, lm=0)
    if brass:
        B = 'mt#7a6238'
        for q in (z, -z - .0016):
            for x, sx in ((.008, 1), (w - .008, -1)):
                for y, sy in ((.010, 1), (h - .010, -1)): k.box(min(x, x + sx * .100), min(y, y + sy * .017), q, max(x, x + sx * .100), max(y, y + sy * .017), q + .0016, B, lm=0); k.box(min(x, x + sx * .017), min(y, y + sy * .100), q, max(x, x + sx * .017), max(y, y + sy * .100), q + .0016, B, lm=0)
    if lever:
        x = w - .040 if lever > 0 else .040; d = -1 if lever > 0 else 1
        for q in (1, -1): k.box(x - .017, .93, q * z, x + .017, 1.17, q * (z + .004), 'mt#8a7a5a', r=.002, lm=0); k.cyl((x, 1.09, q * z), (x, 1.09, q * (z + .045)), .008, 'steelm', n=8, caps=False); k.tube([(x, 1.09, q * (z + .045)), (x + d * .03, 1.092, q * (z + .050)), (x + d * .115, 1.086, q * (z + .048))], [.009, .009, .007], 'steelm', n=8)
def astragal(k, h, mat='blackw'):
    """the turned black slip that covers the joint of a pair: half a column with a knop at its middle"""
    y = [0, .05, .06, .10, .11, h * .44, h * .455, h * .47, h * .49, h * .51, h * .53, h * .545, h * .56, h - .11, h - .10, h - .06, h - .05, h]; r = [.016, .016, .020, .020, .012, .012, .019, .013, .021, .021, .013, .019, .012, .012, .020, .020, .016, .016]; k.lathe([(.001, 0)] + list(zip(r, y)) + [(.001, h)], mat, 10)
def frontdoors(k, DR, LEAF):
    a0, a1, y0, y1 = DR; f = .05; m = 'doorw'; b = lambda *q, **o: k.box(*q, m, r=.004, **o); zf = (-.13, -.02)
    b(a0, 0, zf[0], a0 + f, y1, zf[1], grain='y'); b(a1 - f, 0, zf[0], a1, y1, zf[1], grain='y'); b(a0 + f, y1 - f, zf[0], a1 - f, y1, zf[1], grain='x'); b(a0 + f, LEAF, zf[0], a1 - f, LEAF + .07, zf[1] + .012, grain='x'); w = (a1 - a0 - 2 * f) / 4
    k.box(a0 - .035, 0, -.021, a0 + .012, y1 + .035, .012, m, r=.006, grain='y'); k.box(a1 - .012, 0, -.021, a1 + .035, y1 + .035, .012, m, r=.006, grain='y'); k.box(a0 + .012, y1 - .012, -.021, a1 - .012, y1 + .035, .012, m, r=.006, grain='x')          # its architrave in the room
    for i in range(4):
        x = a0 + f + i * w; b(x + .004, LEAF + .074, -.105, x + .044, y1 - f - .003, -.062, grain='y'); b(x + w - .044, LEAF + .074, -.105, x + w - .004, y1 - f - .003, -.062, grain='y'); b(x + .044, LEAF + .074, -.105, x + w - .044, LEAF + .108, -.062, grain='x'); b(x + .044, y1 - f - .037, -.105, x + w - .044, y1 - f - .003, -.062, grain='x')
        k.quad((x + .044, LEAF + .108, -.083), (x + w - .044, LEAF + .108, -.083), (x + w - .044, y1 - f - .037, -.083), (x + .044, y1 - f - .037, -.083), 'glass', lm=0); pq(k, x + .046, LEAF + .110, x + w - .046, y1 - f - .039, -.095, 'transom', lm=0)
    for i in (0, 1):
        with k.at(a0 + f + i * w + .002, .006, -.06): leaf_(k, w - .004, LEAF - .01)
    # what the leaves and the lights close against, so that no day comes in round them
    [b(x - .013, LEAF + .06, -.122, x + .013, y1 - f, -.100, grain='y') for x in (a0 + f + w, a0 + f + 2 * w, a0 + f + 3 * w)]; b(a0 + f - .002, LEAF + .060, -.122, a1 - f + .002, LEAF + .088, -.100, grain='x'); b(a0 + f - .002, y1 - f - .018, -.122, a1 - f + .002, y1 - f + .002, -.100, grain='x'); [b(x, LEAF + .06, -.122, x + .018, y1 - f, -.100, grain='y') for x in (a0 + f - .002, a1 - f - .016)]
    b(a0 + f - .002, LEAF - .022, -.122, a1 - f + .002, LEAF + .004, -.092, grain='x'); b(a0 + f - .002, 0, -.122, a0 + f + .016, LEAF, -.092, grain='y')
    with k.at(a0 + f + w, .006, -.032): astragal(k, LEAF - .012)
    # the pair to the east is folded away: the fourth leaf stands on its jamb, the third lies back upon it
    with k.at(a1 - f - .030, .006, -.045, ry=-90): leaf_(k, w - .004, LEAF - .01)
    with k.at(a1 - f - .082, .006, -.045 + w, ry=90): leaf_(k, w - .004, LEAF - .01, lever=1)
    for y in (.32, 1.05, 1.80): k.cyl((a1 - f - .056, y, w - .045), (a1 - f - .056, y + .09, w - .045), .007, 'mt#8a7a5a', n=8, lm=0)
    k.solid((a0, 0, -.14), (a0 + f + 2 * w, LEAF, .02)); k.solid((a1 - f - .11, 0, -.06), (a1, LEAF, w)); k.box(a0, -.001, -.2, a1, .012, .0, 'stone', skip='y')
def cornice(k, x0, z0, x1, z1, y, P=None, mat='pt#f1efe6', sides='NESW'):
    """plaster run round the head of a room in steps, mitred: P: (how far out from the wall, how far down from the ceiling), from the wall outwards"""
    P = P or [(0, .196), (.016, .196), (.016, .180), (.040, .160), (.052, .134), (.052, .120), (.085, .112), (.085, .098), (.118, .082), (.145, .050), (.150, .036), (.190, .036), (.190, .018), (.225, .018), (.225, 0)]
    for s in sides:
        L = (x1 - x0) if s in 'NS' else (z1 - z0); fr = dict(N=k.at(x0, 0, z0), S=k.at(x1, 0, z1, ry=180), W=k.at(x0, 0, z1, ry=90), E=k.at(x1, 0, z0, ry=-90))[s]
        with fr:
            for (d0, h0), (d1, h1) in zip(P[:-1], P[1:]): t = np.linspace(0, 1, max(2, int(round(L / .30)))); k.net(np.array([[(d0 + (L - 2 * d0) * q, y - h0, d0) for q in t], [(d1 + (L - 2 * d1) * q, y - h1, d1) for q in t]]), mat, lm=0)      # (a step is narrower than a point of the light's picture: it takes its light at its corners)
def tubelamp(k, L=1.23, y=0, on='tube'):
    """a tube on its batten, against a wall: from x 0 to L (its edges sharp: an eased one along the wall came out as a thin dark line)"""
    k.box(0, y, 0, L, y + .045, .038, 'white', skip='z'); [k.box(x, y - .012, .008, x + .02, y + .03, .062, 'white', r=.004) for x in (0, L - .02)]; k.cyl((.02, y + .008, .052), (L - .02, y + .008, .052), .0135, on, n=12, caps=False); k.lamp(on, 2, (.02, y + .008, .052), (L - .04, 0, 0), r=.0135)
# ── the mirror and its stand ──
def spray(k, x, y, z, r, mat, g, n=9):
    """a carved posy: lumps of leaves about a rose"""
    k.ball(x, y, z + .012, r * .46, mat, 9, 7, .9)
    for i in range(n):
        a = i / n * 6.283 + g.uniform(-.2, .2); q = r * g.uniform(.55, .8); c, s = math.cos(a), math.sin(a); TO.ell(k, (x + c * q, y + s * q * .8, z + g.uniform(.0, .012)), (r * .30 * abs(c) + r * .20, r * .26 * abs(s) + r * .16, .014), mat, 8, 5)
def mirror(k, w=.90, h=1.66, lean=8):
    """the great carved mirror, hung leaning into the room: its foot at y 0, back to z 0. The frame juts out at its four corners, a row of beads runs round the glass, roses on its head"""
    m = 'blackw'; f = .095; e = .040; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.012), **o}); g = rng(5)
    with k.at(0, 0, .03, rx=lean):
        k.box(-w / 2 + .01, .01, -.02, w / 2 - .01, h - .01, .0, m); k.quad((-w / 2 + f, f, .014), (w / 2 - f, f, .014), (w / 2 - f, h - f, .014), (-w / 2 + f, h - f, .014), 'mirror', lm=20)
        b(-w / 2, 0, -.02, w / 2, f, .034, grain='x'); b(-w / 2, h - f, -.02, w / 2, h, .034, grain='x'); b(-w / 2, f, -.02, -w / 2 + f, h - f, .034, grain='y'); b(w / 2 - f, f, -.02, w / 2, h - f, .034, grain='y')
        b(-w / 2 + .022, .022, .034, w / 2 - .022, .058, .046, r=.006, lm=0, grain='x'); b(-w / 2 + .022, h - .058, .034, w / 2 - .022, h - .022, .046, r=.006, lm=0, grain='x'); [b(s * (w / 2 - .040) - .018, .058, .034, s * (w / 2 - .040) + .018, h - .058, .046, r=.006, lm=0, grain='y') for s in (-1, 1)]
        for s in (-1, 1): b(min(s * (w / 2 - .01), s * (w / 2 + e)), h - .40, -.02, max(s * (w / 2 - .01), s * (w / 2 + e)), h + .028, .040, grain='y'); b(min(s * (w / 2 - .01), s * (w / 2 + e)), -.028, -.02, max(s * (w / 2 - .01), s * (w / 2 + e)), .30, .040, grain='y'); k.box(min(s * w / 2, s * (w / 2 + e + .012)), h + .020, -.02, max(s * w / 2, s * (w / 2 + e + .012)), h + .040, .048, m, r=.005, lm=0); ribbon(k, cr([(s * (w / 2 + e), .0), (s * (w / 2 + e + .006), -.05), (s * (w / 2 - .02), -.085), (s * (w / 2 - .085), -.062), (s * (w / 2 - .12), -.022)]), .034, -.018, .040, m); k.ball(s * (w / 2 - .02), -.062, .02, .026, m, 9, 7)
        b(-w / 2 - .01, h - .004, -.02, w / 2 + .01, h + .022, .046, r=.006, grain='x')
        n = 60; [k.ball(x, y, .030, .0085, m, 6, 4) for y in (f - .008, h - f + .008) for x in np.linspace(-w / 2 + f, w / 2 - f, 28)]; [k.ball(s * (w / 2 - f + .008), y, .030, .0085, m, 6, 4) for s in (-1, 1) for y in np.linspace(f, h - f, 54)]
        for x, y, r in ((0, .085, .085), (-.085, .055, .06), (.09, .06, .062), (-.17, .030, .045), (.17, .034, .045), (0, .15, .05)): spray(k, x, h + y, .012, r, m, g)
        for s in (-1, 1): spray(k, s * (w / 2 - .02), h + .055, .012, .036, m, g, 6)
def roundstand(k, h=.74, r=.215, n=5):
    """the round carved stand: a moulded top, an apron pierced with coins, S legs that end in a curl, a small shelf between them"""
    m = 'blackw'; k.lathe([(.001, h - .032), (r * .90, h - .032), (r * .97, h - .026), (r, h - .016), (r, h - .008), (r * .965, h)], m, 32); k.disc(r * .965, h, m, 32, lm=30); k.lathe([(r * .80, h - .105), (r * .86, h - .098), (r * .80, h - .088), (r * .80, h - .032)], m, 28); k.lathe([(r * .74, h - .032), (r * .74, h - .105), (r * .80, h - .105)], m, 28)
    k.lathe([(.001, .165), (r * .66, .165), (r * .71, .176), (r * .66, .190)], m, 24); k.disc(r * .66, .190, m, 24)
    S = cr([(r * .72, h - .045), (r * 1.10, h - .10), (r * 1.20, h - .20), (r * 1.02, h - .33), (r * .80, h - .45), (r * .74, .20), (r * .88, .10), (r * 1.10, .040), (r * 1.26, .022), (r * 1.34, .045), (r * 1.28, .070)], 5); W_ = np.interp(np.linspace(0, 1, len(S)), [0, .12, .3, .5, .75, 1], [.045, .064, .066, .044, .036, .024])
    for i in range(n):
        with k.at(ry=i * 360 / n + 14):
            t = np.gradient(S, axis=0); q = nrm(np.stack([-t[:, 1], t[:, 0]], 1)); a, b = S + q * W_[:, None] / 2, S - q * W_[:, None] / 2; T = .034
            for z, sg in ((T / 2, 1), (-T / 2, -1)): P = np.r_[np.c_[b, np.full(len(S), z)], np.c_[a, np.full(len(S), z)]]; mm = len(S); k.add(P, [[0, 0, sg]] * (2 * mm), P[:, 1::-1], [t_ for j in range(mm - 1) for t_ in ([j, j + 1, mm + j + 1], [j, mm + j + 1, mm + j])], m, lm=0)
            for c, sg in ((a, 1), (b, -1)): mm = len(S); P = np.r_[np.c_[c, np.full(mm, T / 2)], np.c_[c, np.full(mm, -T / 2)]]; N = np.r_[np.c_[q * sg, 0 * q[:, 0]], np.c_[q * sg, 0 * q[:, 0]]]; k.add(P, N, P[:, 1::-1], [t_ for j in range(mm - 1) for t_ in ([j, j + 1, mm + j + 1], [j, mm + j + 1, mm + j])], m, lm=0)
            ribbon(k, cr([(r * 1.04, h - .135), (r * 1.10, h - .20), (r * .98, h - .235), (r * .92, h - .19), (r * .985, h - .175)]), .012, -.019, .019, m); k.ball(r * .73, .178, 0, .020, m, 8, 6)
        with k.at(ry=(i + .5) * 360 / n + 14): k.box(r * .80, h - .098, -.045, r * .835, h - .040, .045, m, r=.004, lm=0)
    k.solid((-r * 1.1, 0, -r * 1.1), (r * 1.1, h, r * 1.1))
def bigvase(k, kind='none', body='crackle'):
    """the pale vase with brown lines run over it that stood by the mirror for years; what was in it: gladioli (Tết 2002), tulips (2/2008); a white one with two ears and chrysanthemums (summer 1998)"""
    if body == 'crackle':
        k.lathe([(.055, 0), (.060, .006), (.082, .03), (.104, .065), (.112, .10), (.108, .135), (.090, .165), (.066, .185), (.055, .20)], 'crackle', 32); k.lathe([(.055, .20), (.053, .215), (.056, .25), (.068, .30), (.076, .325), (.074, .33), (.062, .30), (.050, .25), (.046, .21)], 'gl#e2c78a', 32)
    else:
        k.lathe([(.070, 0), (.072, .02), (.050, .045), (.062, .08), (.092, .15), (.094, .22), (.066, .285), (.060, .31), (.082, .36), (.080, .365), (.054, .31), (.05, .26)], 'gl#eef0ec', 30); [k.tube(cr([(s * .070, .325, 0), (s * .115, .30, 0), (s * .125, .24, 0), (s * .090, .20, 0)]), .008, 'gl#eef0ec', n=8) for s in (-1, 1)]; k.lathe([(.068, .280), (.0705, .286), (.068, .292)], 'cl#c8202c', 24); [k.net(np.array([[(x + dx, .286 - .16 * t + .02 * math.sin(t * 7 + x * 60), .070 + .012 * math.sin(t * 5)) for dx in (-.008, .008)] for t in np.linspace(0, 1, 7)]), 'cl#c8202c', two=True) for x in (-.018, .02)]
    if kind == 'glad': gladioli(k, 9, .66, .32, ('f0d83a', 'e8cf2e', 'f4e26a'), 3)
    elif kind == 'tulips': tulips(k, 8, .30, .31)
    elif kind == 'mums': mums(k, 17, .34, .36)
    elif kind == 'tulips5': tulips(k, 5, .26, .31)
def petals(k, o, d, r, L, n, mat, cup=.6, w=.55, layers=1, lean=.0, seg=3):
    """a ring (or several) of petals about the direction d: r how wide it opens, cup: how far they close"""
    d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); v = np.cross(d, u); o = np.asarray(o, float); P, N, T, i0 = [], [], [], 0
    for q in range(layers):
        for i in range(n):
            a = (i + .5 * (q % 2)) / n * 6.283; ra = u * math.cos(a) + v * math.sin(a); ta = np.cross(d, ra); f = 1 - .26 * q
            for j in range(seg + 1):
                t = j / seg; rr = r * f * (math.sin(min(1, t * 1.05) * math.pi * (.5 + .42 * cup))) if cup > .3 else r * f * t; y = L * (t if cup > .3 else .35 * math.sin(t * 2.2)) * (1 - .1 * q); c = o + ra * (rr + .10 * r) + d * y; ww = w * r * f * math.sin(math.pi * min(.97, .16 + t * .82)); P += [c - ta * ww, c + ta * ww]; N += [nrm(ra * .6 + d * .8)] * 2
            for j in range(seg): b = i0 + 2 * j; T += [[b, b + 1, b + 3], [b, b + 3, b + 2]]
            i0 += 2 * (seg + 1)
    k.add(P, N, np.zeros((len(P), 2)), T, mat)
def blade(k, a, b, bend, w, mat, seg=4, face=None):
    """a long leaf from a to b, sagging by `bend`"""
    a, b, bend = (np.asarray(q, float) for q in (a, b, bend)); d = nrm(b - a); s = nrm(np.cross(d, face if face is not None else [d[2] + .01, .3, -d[0]])); k.net(np.array([[a + (b - a) * t + bend * math.sin(math.pi * t) + s * w * z * math.sin(math.pi * min(.96, .12 + .84 * t)) for z in (-1, 0, 1)] for t in np.linspace(0, 1, seg + 1)]), mat, two=True)
def tulips(k, n, h, y):
    g = rng(4, n)
    for i in range(n):
        a = i * 2.4 + g.uniform(-.3, .3); q = g.uniform(.25, 1.) * .17; e = np.array([math.cos(a) * q, y + h * g.uniform(.72, 1.05), math.sin(a) * q]); m = np.array([math.cos(a) * q * .35, y + h * .5, math.sin(a) * q * .35]); k.tube([tuple(p) for p in cr([(0, y - .12, 0), m, e], 3)], .0042, 'mt#7fa05a', n=6); d = nrm(e - m); c = ('e07aa2', 'd95f90', 'eb9ab8')[i % 3]; petals(k, e, d, .021, .062, 3, 'leafy#' + c, .95, .86, 2)
    for i in range(n): a = i * 2.4 + .9; L = h * g.uniform(.65, .95); blade(k, (math.cos(a) * .02, y - .03, math.sin(a) * .02), (math.cos(a) * .16, y + L, math.sin(a) * .16), (math.cos(a) * -.03, .05, math.sin(a) * -.03), .020, 'leafy#6f9a5a')
def gladioli(k, n, h, y, cs, seed):
    g = rng(seed, n)
    for i in range(n):
        a = i * 2.4 + g.uniform(-.3, .3); b = g.uniform(.10, .30); f = lambda t: np.array([math.cos(a) * b * t ** 1.4, y - .1 + (h + .1) * t * (1 if i % 3 else .86), math.sin(a) * b * t ** 1.4]); k.tube([tuple(f(t)) for t in (0, .35, .7, 1.)], [.0055, .005, .004, .002], 'mt#7a9f4a', n=5); s = np.array([-math.sin(a), 0, math.cos(a)])
        for j in range(8):
            t = .46 + j * .066; p = f(t); sd = 1 if j % 2 else -1; d = nrm(np.array([math.cos(a) * .5, .55, math.sin(a) * .5]) + s * sd * .9)
            if j < 5: petals(k, p, d, .030 * (1.1 - j * .1), .050 * (1.1 - j * .1), 5, 'leafy#' + cs[(i + j) % len(cs)], .55, .62)
            else: k.ball(*(p + d * .012), .0075, 'mt#a9c25a', 6, 4, 1.7)
        if i % 2 == 0: blade(k, (0, y - .05, 0), f(.8) + s * .05, (0, .02, 0), .012, 'leafy#6a9348')
def pompon(k, o, d, r, c, seed=0):
    """a chrysanthemum's head: narrow petals in rings, the outer ones lying flat, each ring in standing steeper, a dome of them"""
    g = rng(77, seed); v = np.array([int(c[j:j + 2], 16) for j in (0, 2, 4)]); d = nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.31, .2, .93])); w = np.cross(d, u); o = np.asarray(o, float)
    for q, (el, L, n) in enumerate(((-6, 1., 18), (14, .98, 18), (32, .92, 16), (50, .82, 13), (68, .70, 9), (84, .60, 4))):
        P, N, T = [], [], []
        for i in range(n):
            a = (i + .5 * (q % 2)) / n * 6.2832 + g.normal(0, .06); ra = u * math.cos(a) + w * math.sin(a); ta = np.cross(d, ra); e = math.radians(el + g.normal(0, 4)); l = r * L * g.uniform(.88, 1.06); b = len(P)
            for t, ww in ((.10, .05), (.55, .105), (.90, .090), (1.03, .025)): x = e + (t - .5) * .55; c_ = o + ra * l * t * math.cos(x) + d * l * t * math.sin(x); m = nrm(d * math.cos(e) - ra * math.sin(e)); P += [c_ - ta * ww * r, c_ + ta * ww * r]; N += [nrm(m + ra * .35)] * 2
            T += [[b + z, b + z + 1, b + z + 3] for z in (0, 2, 4)] + [[b + z, b + z + 3, b + z + 2] for z in (0, 2, 4)]
        k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#%02x%02x%02x' % tuple((v * (1.06 - .055 * q)).clip(0, 255).astype(int)), lm=0)
def mums(k, n, h, y):
    """yellow chrysanthemums, a whole armful in leaf"""
    g = rng(6, n)
    for i in range(n):
        a = i * 2.4; q = .24 * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * (1.02 - .35 * (q / .24) ** 2) + g.uniform(-.02, .02), math.sin(a) * q]); k.tube([(0, y - .1, 0), tuple(e * [.5, 1, .5] * [1, .62, 1]), tuple(e)], .003, 'mt#5f8248', n=5); d = nrm(np.array([math.cos(a) * q * 3.5, 1., math.sin(a) * q * 3.5])); pompon(k, e, d, .060, ('eeb030', 'f2c044', 'e8a426')[i % 3], i)
    P, N = plants.blob(g, 46, (0, y + h * .42, 0), (.17, h * .42, .17), .5); plants.cards(k, P, N, .15, 'broad', g, '#8fae6a')
def roses(k, n, h, sp, y, cs, seed=8, leaf='#5f8a52', r=.034):
    g = rng(seed, n)
    for i in range(n):
        a = i * 2.4; q = sp * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * (1.0 - .45 * (q / sp) ** 2) * g.uniform(.92, 1.06), math.sin(a) * q]); k.tube([(0, y - .1, 0), tuple(e * [.45, 1, .45] * [1, .6, 1] + [0, y * .3, 0]), tuple(e)], .003, 'mt#4f7a40', n=5); d = nrm(np.array([math.cos(a) * q * 2.6, 1., math.sin(a) * q * 2.6]) + g.normal(0, .12, 3)); c = 'leafy#' + cs[i % len(cs)]; petals(k, e, d, r * .82, r * 1.45, 5, c, .92, .80, 3); k.ball(*(e + d * r * .8), r * .42, c, 7, 5, 1.2)
        petals(k, e - d * .004, d, r * .5, r * .5, 5, 'leafy#4f7a3a', .5, .3)
    P, N = plants.blob(g, 60, (0, y + h * .38, 0), (sp * .8, h * .40, sp * .8), .5); plants.cards(k, P, N, .17, 'broad', g, leaf)
def lilies(k, n, h, y, cs=('d98aac', 'e6a4bc', 'f0dc8a', 'cf7098'), seed=12):
    g = rng(seed, n)
    for i in range(n):
        a = i * 2.4; q = .19 * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * g.uniform(.62, 1.02), math.sin(a) * q]); k.tube([(0, y - .1, 0), tuple(e * [.4, 1, .4] * [1, .6, 1] + [0, y * .3, 0]), tuple(e)], .0032, 'mt#5a8a44', n=5); d = nrm(np.array([math.cos(a) * 1.1, .55, math.sin(a) * 1.1]) + g.normal(0, .15, 3))
        if i % 5 == 4: k.tube([tuple(e), tuple(e + d * .045), tuple(e + d * .085)], [.007, .013, .004], 'leafy#d9c49a', n=7)
        else: c = cs[i % len(cs)]; petals(k, e, d, .078, .060, 6, 'leafy#' + c, .25, .30, 1, seg=4); [k.tube([tuple(e), tuple(e + d * .055 + g.normal(0, .010, 3))], .0012, 'mt#8a4a2a', n=3) for _ in range(5)]
    for i in range(16): a = g.uniform(0, 6.28); t = g.uniform(.1, .8); blade(k, (math.cos(a) * .05 * t, y + h * t * .7, math.sin(a) * .05 * t), (math.cos(a) * .17, y + h * (t * .7 + .12), math.sin(a) * .17), (0, .03, 0), .012, 'leafy#4f8040', 3)
# ── the carved set of dark wood ──
def armrest(k, x, D, s, m):
    """an arm: a flat rail that rounds down into the front post, between rail and seat two bows back to back"""
    f, b = D / 2 - .045, -D / 2 + .05; P = cr([(-b - .0, .655), (-(b + (f - b) * .5), .660), (-(f - .055), .650), (-(f - .012), .622), (-(f), .560), (-(f), .42)], 5)
    with k.at(x, 0, 0, ry=90): ribbon(k, P, .040, -.030, .030, m); k.box(-f - .024, 0, -.027, -f + .024, .43, .027, m, r=.006, grain='y'); k.box(-b - .024, 0, -.027, -b + .024, .66, .027, m, r=.006, grain='y'); c = -(f + b) / 2 - .02; [ribbon(k, cr([(c + q * .072, .640), (c + q * .026, .590), (c + q * .012, .535), (c + q * .026, .480), (c + q * .072, .432)], 4), .017, -.012, .012, m) for q in (-1, 1)]; k.box(c - .016, .515, -.015, c + .016, .555, .015, m, r=.004, lm=0)
    k.box(x - .026, s - .055, b, x + .026, s + .005, f, m, r=.004, grain='z')
def bench(k, w=1.95, bays=3, D=.66, mats_=2, cush=(), top=1.00):
    """the carved bench: rails and posts of dark wood, in every bay a board with the long-life sign hung between two bars, plush mats on the seat"""
    m = 'sofaw'; s = .415; pw = .055
    for sx in (-1, 1): armrest(k, sx * (w / 2 - pw / 2), D, s, m)
    k.box(-w / 2 + pw, s - .028, -D / 2 + .05, w / 2 - pw, s, D / 2 - .02, m, r=.006, grain='x'); k.box(-w / 2 + pw, s - .125, D / 2 - .060, w / 2 - pw, s - .022, D / 2 - .036, m, r=.005, grain='x'); k.box(-w / 2 + pw, .27, -D / 2 + .040, w / 2 - pw, .33, -D / 2 + .062, m, lm=0); k.box(-w / 2 + pw, .15, -D / 2 + .045, w / 2 - pw, .19, -D / 2 + .065, m, lm=0)
    if w > 1.2: [k.box(x - .024, 0, z - .024, x + .024, s - .03, z + .024, m, r=.005, grain='y') for x in (-w / 6, w / 6) for z in (D / 2 - .05, -D / 2 + .055)]
    with k.at(0, s, -D / 2 + .062, rx=-6):
        Y = top - s; y = lambda v: v * Y; b = lambda x0, y0, x1, y1, z=.016, **o: k.box(x0, y0, -z, x1, y1, z, m, **{**dict(r=.004), **o})
        ribbon(k, cr([(-w / 2 - .012, y(.90)), (-w / 2 + .010, y(.965)), (-w / 2 + .07, y(.985)), (0, y(1.0)), (w / 2 - .07, y(.985)), (w / 2 - .010, y(.965)), (w / 2 + .012, y(.90))], 6), .056, -.024, .024, m); [b(sx * (w / 2 - .028) - .026, 0, sx * (w / 2 - .028) + .026, y(.94), .020, grain='y') for sx in (-1, 1)]; b(-w / 2 + .05, y(.055), w / 2 - .05, y(.125), .014, grain='x'); bw = (w - .11) / bays; q = .160
        for i in range(bays):
            c = -w / 2 + .055 + (i + .5) * bw
            for sx in (-1, 1): b(c + sx * q - .013, y(.12), c + sx * q + .013, y(.96), .013, lm=0, grain='y')
            if i: b(c - bw / 2 - .020, y(.12), c - bw / 2 + .020, y(.96), .016, grain='y')
            b(c - q + .013, y(.83), c + q - .013, y(.865), .010, lm=0, grain='x'); b0, b1 = y(.255), y(.775); b(c - q + .013, b1 - .034, c + q - .013, b1, .013, lm=0, grain='x'); b(c - q + .013, b0, c + q - .013, b0 + .034, .013, lm=0, grain='x'); a = q - .013
            pq(k, c - a, b0 + .030, c + a, b1 - .030, .007, 'fret', lm=0); pq(k, c - a, b0 + .030, c + a, b1 - .030, -.007, 'fret', lm=0, back=True)
    for i in range(mats_): u = (w - 2 * pw - .02) / mats_; x = -w / 2 + pw + .01 + (i + .5) * u; mat_(k, x, u - .03, D - .15, s, .012)
    for x, c, a in cush:
        with k.at(x, s + .055, -D / 2 + .205, rx=68, rz=a): pillow(k, .40, .40, .12, c, uv=np.stack(np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 15)), 2) if c == 'patch' else None)
    k.solid((-w / 2, 0, -D / 2), (w / 2, .95, D / 2))
def mat_(k, x, w, d, y, z=0, t=.022):
    """a plush mat, its edge shaggy"""
    n = 30; u = np.linspace(-1, 1, n); e = lambda a, f: .006 * np.sin(np.arange(n) * f + a); X = np.meshgrid(u, np.linspace(-1, 1, 9)); g = 1 - np.maximum(np.abs(X[0]) ** 14, np.abs(X[1]) ** 10); P = np.stack([x + X[0] * w / 2 * (1 + .006 * np.sin(X[1] * 19)), y + .003 + t * g, z - X[1] * d / 2 * (1 + .012 * np.sin(X[0] * 37))], 2); k.net(P, 'seatrun', uv=np.stack([(X[0] + 1) / 2, (X[1] + 1) / 2], 2), lm=40)
def armchair(k, mat=True, cush=()): bench(k, .72, 1, .66, 1 if mat else 0, cush)
def teatable(k, w=1.18, d=.66, h=.50, cloth=True):
    """the low table of the set: a deep apron, slats below, thick glass over the lace"""
    m = 'sofaw'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o})
    for x in (-w / 2 + .045, w / 2 - .045):
        for z in (-d / 2 + .045, d / 2 - .045): b(x - .036, 0, z - .036, x + .036, h - .03, z + .036, grain='y')
    for s in (-1, 1): b(-w / 2 + .078, h - .135, s * (d / 2 - .04) - .013, w / 2 - .078, h - .03, s * (d / 2 - .04) + .013, grain='x'); b(s * (w / 2 - .04) - .013, h - .135, -d / 2 + .078, s * (w / 2 - .04) + .013, h - .03, d / 2 - .078, grain='z'); b(s * (w / 2 - .045) - .013, .125, -d / 2 + .078, s * (w / 2 - .045) + .013, .170, d / 2 - .078, lm=0); b(-w / 2 + .078, .125, s * (d / 2 - .045) - .013, w / 2 - .078, .170, s * (d / 2 - .045) + .013, lm=0)
    for z in np.linspace(-d / 2 + .115, d / 2 - .115, 6): b(-w / 2 + .05, .155, z - .019, w / 2 - .05, .172, z + .019, lm=0, r=0)
    b(-w / 2, h - .032, -d / 2, w / 2, h - .008, d / 2, r=.006, grain='x'); b(-w / 2 + .012, h - .008, -d / 2 + .012, w / 2 - .012, h, d / 2 - .012, r=.002, grain='x')
    if cloth: pq2(k, -w / 2 + .075, -d / 2 + .055, w / 2 - .075, d / 2 - .055, h + .0015, 'lace', 60)
    k.box(-w / 2 + .012, h + .003, -d / 2 + .012, w / 2 - .012, h + .012, d / 2 - .012, 'glasstop', lm=0); [k.box(*q, 'gl#8fb8a8', lm=0) for q in ((-w / 2 + .012, h + .004, d / 2 - .0125, w / 2 - .012, h + .011, d / 2 - .0110), (-w / 2 + .012, h + .004, -d / 2 + .0110, w / 2 - .012, h + .011, -d / 2 + .0125), (-w / 2 + .0110, h + .004, -d / 2 + .012, -w / 2 + .0125, h + .011, d / 2 - .012), (w / 2 - .0125, h + .004, -d / 2 + .012, w / 2 - .0110, h + .011, d / 2 - .012))]; k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
# ── the nineties ──
def clothsofa(k, seats, arm=(1, 1), W_=.60, D=.88):
    """the big sofa of dark blue-green cloth: high backs with a double seam run down them, fat cushions, arms rolled over"""
    w = seats * W_; c = 'navy'
    k.box(-w / 2, .05, -D / 2 + .06, w / 2, .24, D / 2 - .05, c, r=.03, lm=26); [k.box(x - .03, 0, z - .03, x + .03, .06, z + .03, 'black', lm=0) for x in (-w / 2 + .08, w / 2 - .08) for z in (-D / 2 + .12, D / 2 - .12)]
    prof = cr([(-.44, .22), (-.455, .50), (-.445, .72), (-.400, .835), (-.325, .865), (-.250, .835), (-.205, .74), (-.180, .60), (-.165, .45), (-.160, .36)], 3); v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]
    for i in range(seats):
        x0 = -w / 2 + i * W_; U = np.linspace(0, 1, 9); e = 1 - np.abs(2 * U - 1) ** 7; rows = []; uv = []
        for u, q in zip(U, e): rows.append([(x0 + W_ * u, y * (1 - .018 * (1 - q)), z - .020 * (1 - q) * (1 if z > -.32 else -1)) for z, y in prof]); fr = np.clip((v - v[12]) / (v[-1] - v[12]), 0, 1); uv.append([(u, 1 - f_ if j >= 12 else .985) for j, f_ in enumerate(fr)])
        k.net(np.array(rows)[:, 12:], 'sofaback', lm=30, uv=np.array(uv)[:, 12:]); k.net(np.array(rows)[:, :13], c, lm=30)
        P = cr([(-.17, .40), (-.10, .452), (.10, .462), (.28, .452), (.375, .415), (.405, .345), (.395, .27), (.36, .235)], 3); rows = [[(x0 + W_ * u, y * (1 - .03 * (1 - q)) , z * (1 - .02 * (1 - q))) for z, y in P] for u, q in zip(U, e)]; k.net(np.array(rows), c, lm=30)
    for s, on in zip((-1, 1), arm):
        x = s * w / 2
        if on:
            with k.at(x + s * .115, 0, 0):
                A = cr([(-.115, .05), (-.115, .35), (-.125, .50), (-.105, .585), (-.045, .625), (.045, .625), (.105, .585), (.125, .50), (.115, .35), (.115, .05)], 4); Z = [(-.40, 1.), (.28, 1.), (.355, .985), (.400, .94), (.425, .86)]; G = np.array([[(p[0] * q, p[1] * (1 - (1 - q) * .35), z) for p in A] for z, q in Z]); k.net(G if s > 0 else G, c, lm=26, two=True); e_ = G[-1]; ce = e_.mean(0) * [1, 1, 1]; k.add(np.r_[[ce], e_], [[0, 0, 1]] * (len(e_) + 1), np.r_[[ce], e_][:, :2], [[0, i + 1, i + 2] for i in range(len(e_) - 1)] + [[0, len(e_), 1]], c, lm=0)
        else: Q_ = np.r_[P * [.98, .97], [(-.17, .235)]]; k.add([(x, y, z) for z, y in Q_], [[s, 0, 0]] * len(Q_), [(z, y) for z, y in Q_], [[0, i, i + 1] for i in range(1, len(Q_) - 1)], c, lm=0)
        E_ = [(z - (.020 if z > -.32 else -.020), y * .982) for z, y in prof]; k.add([(x, y, z) for z, y in E_], [[s, 0, 0]] * len(E_), E_, [[0, i, i + 1] for i in range(1, len(E_) - 1)], c, lm=0)
    k.solid((-w / 2 - (.23 if arm[0] else 0), 0, -D / 2), (w / 2 + (.23 if arm[1] else 0), .8, D / 2))
def sofacorner(k, D=.88):
    """the corner piece between two stretches: its back runs round behind"""
    c = 'navy'; k.box(-D / 2 + .02, .05, -D / 2 + .02, D / 2, .24, D / 2, c, r=.03); k.box(-D / 2 + .24, .24, -D / 2 + .24, D / 2, .458, D / 2, c, r=.05, lm=30)
    prof = cr([(-.44, .22), (-.455, .50), (-.445, .72), (-.400, .835), (-.325, .865), (-.250, .835), (-.205, .74), (-.180, .60), (-.165, .36)], 3); R_ = []; e = lambda q: [(z - .020 * (1 - q) * (1 if z > -.32 else -1), y * (1 - .018 * (1 - q))) for z, y in prof]
    R_ = [[(x, y, z) for z, y in e(q)] for x, q in ((D / 2, 0), (D / 2 - .03, .60), (D / 2 - .075, .867), (D / 2 - .15, .99))]      # its ends are drawn in as those of the stretches are
    for a in np.linspace(0, 90, 7): t = math.radians(a); f = 1.0 + .16 * math.sin(2 * t); R_.append([(math.sin(t) * z * f, y, math.cos(t) * z * f) for z, y in prof])
    R_ += [[(z, y, x) for x, y, z in r] for r in R_[3::-1]]; k.net(np.array(R_)[::-1], c, lm=30); k.solid((-D / 2, 0, -D / 2), (D / 2, .8, D / 2))
    for E, n_ in ((R_[0], (1, 0, 0)), (R_[-1], (0, 0, 1))): E = np.array(E) - np.array(n_) * .002; k.add(E, [n_] * len(E), np.zeros((len(E), 2)), [[0, i, i + 1] for i in range(1, len(E) - 1)], c, lm=0)      # what one sees in the joint with the next stretch
def pouffe(k, w=.46, h=.42, c='gl#1c2024'):
    """the square stool of black leatherette, its lid a hand high"""
    k.box(-w / 2 + .012, .02, -w / 2 + .012, w / 2 - .012, h - .13, w / 2 - .012, c, r=.02); k.box(-w / 2, h - .125, -w / 2, w / 2, h, w / 2, c, r=.035); k.box(-w / 2 + .004, h - .128, -w / 2 + .004, w / 2 - .004, h - .118, w / 2 - .004, 'gl#0e1012', lm=0); k.solid((-w / 2, 0, -w / 2), (w / 2, h, w / 2))
def blacktable(k, w=1.22, d=.64, h=.47):
    """1995: a plain table of black lacquer, its edge bevelled, on square legs in pairs"""
    c = 'gl#0c0d10'; k.box(-w / 2, h - .030, -d / 2, w / 2, h, d / 2, c, r=.010); k.box(-w / 2 + .03, h - .058, -d / 2 + .03, w / 2 - .03, h - .030, d / 2 - .03, c, r=.004); [k.box(x - .024, 0, z - .024, x + .024, h - .055, z + .024, c, r=.004) for x in (-w / 2 + .10, -w / 2 + .26, w / 2 - .26, w / 2 - .10) for z in (-d / 2 + .09, d / 2 - .09)]; [k.box(-w / 2 + .10, .10, z - .012, w / 2 - .10, .125, z + .012, c, lm=0) for z in (-d / 2 + .09, d / 2 - .09)]; k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def pearltable(k, w=1.22, d=.66, h=.46):
    """1998: the black table with shell let into its top in a lattice of dots, a bowed apron run into thick clawed legs, a slatted shelf with the cups on it"""
    c = 'gl#0e0d0f'; k.box(-w / 2, h - .028, -d / 2, w / 2, h - .001, d / 2, c, r=.010); pq2(k, -w / 2 + .012, -d / 2 + .012, w / 2 - .012, d / 2 - .012, h, 'pearl', 40); k.box(-w / 2 + .02, h - .050, -d / 2 + .02, w / 2 - .02, h - .028, d / 2 - .02, c, r=.004)
    for (L, z, ry) in ((w, d / 2 - .035, 0), (w, d / 2 - .035, 180), (d, w / 2 - .035, 90), (d, w / 2 - .035, -90)):
        with k.at(ry=ry): u = np.linspace(-1, 1, 15); lo = h - .10 - .055 * np.abs(u) ** 5; P = np.stack([np.stack([u * (L / 2 - .05), np.full(15, h - .05), np.full(15, z)], 1), np.stack([u * (L / 2 - .05), lo, np.full(15, z + .006)], 1)]); k.net(P[::-1], c, lm=0, two=True)
    for x in (-1, 1):
        for z in (-1, 1):
            a, b = x * (w / 2 - .05), z * (d / 2 - .05); k.tube([tuple(p) for p in cr([(a, h - .055, b), (a + x * .018, h - .13, b + z * .018), (a + x * .004, h * .42, b + z * .004), (a - x * .012, h * .22, b - z * .012), (a + x * .014, .06, b + z * .014), (a + x * .024, .018, b + z * .024)], 2)], [.046, .047, .046, .043, .038, .034, .031, .031, .034, .036, .030], c, n=10)
    for q in np.linspace(-d / 2 + .10, d / 2 - .10, 7): k.box(-w / 2 + .07, .125, q - .018, w / 2 - .07, .140, q + .018, c, lm=0)
    g = rng(3)
    with k.at(.02, .140, 0): k.lathe([(.001, .004), (.17, .004), (.185, .018), (.18, .020)], 'gl#d8dcd8', 22); [cupdown(k, math.cos(a) * r_, .008, math.sin(a) * r_) for r_, m_ in ((.05, 3), (.125, 7)) for a in np.arange(m_) / m_ * 6.283]
    with k.at(-.36, .140, .05): jar(k, .13, .045, 'd8d6cc', 'b8342a')
    with k.at(.36, .140, .02): k.box(-.055, 0, -.035, .055, .055, .035, 'pa#b83038', r=.002); 
    with k.at(.30, .140, -.14): bowl(k, .06, .05, 'eef0ec')
    k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def cupdown(k, x, y, z):
    with k.at(x, y, z): k.lathe([(.031, 0), (.030, .022), (.020, .046), (.018, .050), (.001, .050)], 'gl#f0f1ec', 12)
def foldchair(k, c='5a1a22', high=False):
    """the folding chair of the nineties: a bow of steel tube that is back and front legs in one, a second pair crossing it, seat and back padded and round at the corners"""
    q = 'chrome'; H = .84 if not high else .92
    for s in (-1, 1):
        k.tube([tuple(p) for p in cr([(s * .195, H - .05, -.235), (s * .205, .62, -.185), (s * .212, .50, -.130), (s * .218, .40, -.040), (s * .222, .20, .120), (s * .226, .015, .235)], 3)], .0115, q, n=8); k.tube([tuple(p) for p in cr([(s * .188, .425, .195), (s * .192, .36, .120), (s * .198, .18, -.080), (s * .204, .015, -.245)], 3)], .0105, q, n=8); [k.cyl((s * x, 0, z), (s * x, .028, z), .015, 'black', n=8) for x, z in ((.226, .238), (.204, -.248))]; k.cyl((s * .200, .40, -.040), (s * .222, .40, -.040), .010, 'black', n=8)
    k.tube([tuple(p) for p in cr([(-.195, H - .05, -.235), (-.165, H - .005, -.246), (-.10, H + .012, -.250), (.10, H + .012, -.250), (.165, H - .005, -.246), (.195, H - .05, -.235)], 4)], .0115, q, n=8)
    pad = lambda w, d, t, m: field(k, arch(-w / 2, -d / 2, w / 2, d / 2, .055, 8, .0), [(0, 0), (.004, t * .55), (.014, t * .9), (.030, t)], m)
    with k.at(0, .438, .010, rx=-90): pad(.385, .400, .036, 'gl#' + c); k.box(-.185, -.195, -.016, .185, .195, .002, 'gl#' + c, r=.008)
    with k.at(0, H - .115, -.226, rx=-8): pad(.375, .225, .024, 'gl#' + c)
    with k.at(0, H - .115, -.226, rx=8, ry=180): pad(.375, .225, .012, 'gl#' + c)
    k.tube([(-.224, .11, .172), (.224, .11, .172)], .008, q, n=6); k.tube([(-.201, .11, -.150), (.201, .11, -.150)], .008, q, n=6); k.solid((-.22, 0, -.24), (.22, .8, .22))
def foldtable(k, w=1.85, d=.72, h=.745, end=True):
    """the long table of white formica: at each end two bows of steel tube that lean together under the top and part toward the floor"""
    k.box(-w / 2, h - .030, -d / 2, w / 2, h, d / 2, 'pl#dfe3dc', r=.009); k.box(-w / 2 + .002, h - .022, -d / 2 - .0012, w / 2 - .002, h - .008, d / 2 + .0012, 'mt#b9beb6', lm=0)
    for x in (-w / 2 + .28, w / 2 - .28):
        for s in (-1, 1): k.tube([(x, y, s * z) for z, y in cr([(.095, h - .032), (.088, h - .16), (.080, h - .30), (.098, .30), (.170, .13), (.285, .030)], 4)], .0125, 'chrome', n=8); k.cyl((x, 0, s * .288), (x, .040, s * .288), .016, 'black', n=8); k.tube([(x, y, s * z) for z, y in cr([(.088, h - .17), (.055, h - .24), (.012, h - .30)], 4)], .007, 'chrome', n=6)
        k.tube([(x, y, z) for z, y in cr([(-.085, h - .20), (-.05, h - .13), (0, h - .11), (.05, h - .13), (.085, h - .20)], 3)], .007, 'chrome', n=6)
    k.box(-w / 2 + .30, h - .33, -.055, w / 2 - .30, h - .10, .055, 'pl#e6e8e0', r=.004); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def oldcabinet(k):
    """1995: the tall cupboard of red-brown wood in the corner: a moulded head, a plain door, a glass side with a cloth drawn behind it; on it a small red stand, flowers, paper sleeves of incense, fruit"""
    w, h, d = 1.12, 1.36, .52; m = 'mahd'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o})
    b(-w / 2, .07, .01, w / 2, h - .11, d, grain='y'); b(-w / 2 - .012, 0, .01, w / 2 + .012, .08, d + .012, grain='x'); [b(-w / 2 - e, y0, 0, w / 2 + e, y1, d + e, grain='x') for e, y0, y1 in ((.012, h - .11, h - .085), (.030, h - .085, h - .055), (.050, h - .055, h - .030), (.062, h - .030, h))]
    for x0, x1 in ((-w / 2 + .05, -.012), (.012, w / 2 - .05)):
        with k.at(0, 0, d): field(k, rect(x0, .14, x1, h - .17), [(0, 0), (.004, .010), (.050, .010), (.058, .003), (.066, .003)], m, lm=0)
    [k.ball(s * .035, .74, d + .020, .010, 'mt#b08a3a', 8, 6) for s in (-1, 1)]; [k.box(s * .012 - .006, .55, d + .008, s * .012 + .006, .95, d + .014, m, lm=0) for s in (-1, 1)]
    with k.at(-w / 2, 0, d / 2 + .01, ry=-90): b(-d / 2 + .04, .20, 0, d / 2 - .04, h - .18, .006, lm=0); k.box(-d / 2 + .08, .24, .005, d / 2 - .08, h - .22, .009, 'glassdark', lm=0)
    with k.at(0, h, d / 2 - .02):
        # the small red stand, two tiers of it
        with k.at(.30, 0, -.02): R_ = 'gl#7a1c1a'; [k.box(x - .014, 0, z - .014, x + .014, .26, z + .014, R_, r=.003) for x in (-.17, .17) for z in (-.12, .12)]; k.box(-.19, .245, -.14, .19, .27, .14, R_, r=.004); k.box(-.21, .27, -.155, .21, .285, .155, R_, r=.004); k.box(-.18, .115, -.12, .18, .13, .12, R_, r=.003); k.box(-.16, .03, -.11, .16, .115, .10, 'pa#dfe3e6', r=.004); k.box(-.15, .135, -.11, .14, .20, .08, 'pa#8a94a4', r=.004)
        with k.at(.30, .285, -.02): bowl(k, .062, .075, 'dfe3e4'); k.disc(.055, .066, 'mt#8a7a62', 16); [k.cyl((x, .06, z), (x + .008, .30, z), .0016, 'mt#a8342a', n=4) for x, z in ((-.018, 0), (.004, .012), (.02, -.01))]
        [k.box(x - .045, 0, -.05, x + .045, y, .04, 'pa#d23a1c', r=.004) for x, y in ((.02, .34), (.115, .30))]
        with k.at(-.10, 0, .03): vase(k, .17, .042, '4a6a9a'); roses(k, 7, .20, .11, .17, ('d94a7a', 'e87a9c', 'c8324e'), 4, r=.030)
        with k.at(.10, .30, -.03): mumsmall(k, ('e0548a', 'e87aa4', 'd93a72'), 7)
        with k.at(-.32, 0, .02): fruitbowl(k, .15)
        k.box(-.20, 0, .10, .04, .030, .20, 'pa#d98ab4', r=.003)
        with k.at(-.46, 0, .10): vase(k, .20, .035, 'e6e8ea'); [k.net(np.array([[(math.cos(a) * .16 * t - math.sin(a) * s_ * .035 * math.sin(math.pi * min(.95, t + .05)), .18 + .34 * t, math.sin(a) * .16 * t + math.cos(a) * s_ * .035 * math.sin(math.pi * min(.95, t + .05))) for s_ in (-1, 0, 1)] for t in (0, .3, .6, .85, 1.)]), 'leafy#3f5f34', two=True) for a in (.6, 2.2, 4.4)]; petals(k, (.02, .40, .02), (.2, 1, .3), .045, .03, 12, 'leafy#d94a8a', .2, .3, 2)
    k.solid((-w / 2, 0, 0), (w / 2, h, d))
def mumsmall(k, cs, n):
    g = rng(9, n)
    for i in range(n): a = i * 2.4; q = .09 * math.sqrt((i + .5) / n); e = (math.cos(a) * q, .10 + .10 * (1 - q * 6) + .02 * g.random(), math.sin(a) * q); k.tube([(0, 0, 0), e], .002, 'mt#4f7a40', n=4); petals(k, e, (math.cos(a) * q * 6, 1, math.sin(a) * q * 6), .040, .022, 14, 'leafy#' + cs[i % len(cs)], .2, .28, 2); k.ball(e[0], e[1] + .010, e[2], .010, 'mt#d9a83a', 7, 5, .7)
def fruitbowl(k, r=.15):
    """oranges and persimmons on a stand, a hand of green bananas behind"""
    k.lathe([(.06, 0), (.055, .01), (.018, .03), (.018, .055), (r * .8, .070), (r, .095), (r * .97, .097), (r * .7, .078)], 'gl#d9dcd6', 24); [k.ball(math.cos(a) * r * .52, .13, math.sin(a) * r * .52, .036, 'gl#' + c, 12, 8, .92) for a, c in ((0, 'e08a2e'), (1.05, 'd96a22'), (2.1, 'e6a23a'), (3.15, 'dd7a28'), (4.2, 'c9c24a'), (5.25, 'e08a2e'))]; [k.ball(math.cos(a) * r * .22, .185, math.sin(a) * r * .22, .035, 'gl#' + c, 12, 8, .92) for a, c in ((.5, 'e6922e'), (2.6, 'd96a22'), (4.7, 'dca034'))]
    for i in range(6): a = -.9 + i * .36; k.tube([tuple(p) for p in cr([(math.sin(a) * .03, .12, -r * .55), (math.sin(a) * .11, .16, -r * .85), (math.sin(a) * .15, .24, -r * .80), (math.sin(a) * .15, .30, -r * .62)], 2)], [.010, .014, .016, .016, .015, .012, .007], 'gl#7d9a3a', n=7)
def fiveplate(k):
    """the plate of five fruits for Tết: a pomelo, a papaya, red chillies among green bananas"""
    plate(k, .19, 'e4e6e0'); k.ball(-.03, .125, 0, .085, 'gl#e0a52a', 18, 12, .95); k.tube([(-.03, .20, 0), (-.028, .235, .006)], .004, 'mt#5a4a2a', n=5); k.tube([tuple(p) for p in cr([(.055, .04, -.02), (.075, .13, -.03), (.055, .22, -.03), (.05, .25, -.03)], 3)], [.034, .046, .052, .050, .046, .040, .030, .018, .006, .004], 'gl#8a7a34', n=12)
    for i in range(13): a = i / 13 * 6.283; k.tube([tuple(p) for p in cr([(math.cos(a) * .05, .02, math.sin(a) * .05), (math.cos(a) * .13, .035, math.sin(a) * .13), (math.cos(a) * .175, .075, math.sin(a) * .175), (math.cos(a) * .180, .11, math.sin(a) * .180)], 2)], [.010, .014, .016, .016, .015, .011, .005], 'gl#5f8a34', n=7)
    for i in range(9): a = i * .72 + .3; k.tube([(math.cos(a) * .13, .06, math.sin(a) * .13), (math.cos(a) * .20, .075, math.sin(a) * .20), (math.cos(a) * .235, .062, math.sin(a) * .235)], [.007, .008, .001], 'gl#c4231c', n=6)
def giftbasket(k):
    """a basket of New Year presents in clear wrap, gathered at the top with a violet ribbon"""
    k.lathe([(.11, 0), (.15, .06), (.165, .12), (.158, .12), (.13, .02)], 'mt#8a6034', 24); [k.lathe([(.112 + .036 * t + .003, .02 + .07 * t), (.118 + .036 * t + .003, .028 + .07 * t)], 'mt#a87a44', 24) for t in np.linspace(0, 1.3, 7)]
    for x, z, y, c, r in ((-.06, .03, .12, 'c8261e', .035), (.05, .04, .11, 'd9a12a', .034), (.0, -.05, .16, '7a1a1c', .032)): 
        with k.at(x, .05, z): k.lathe([(r, 0), (r, y), (r * .5, y + .03), (r * .35, y + .06), (r * .35, y + .08), (.001, y + .08)], 'gl#' + c, 14)
    k.box(-.10, .10, .06, -.01, .22, .10, 'pa#e8c23a', r=.003); k.box(.03, .10, .05, .12, .20, .10, 'pa#d8402e', r=.003); k.ball(.09, .15, -.03, .038, 'gl#e2862c', 12, 8); g = rng(3); A = np.linspace(0, 2 * np.pi, 25)
    W_ = [(.02, .150), (.10, .185), (.20, .178), (.28, .120), (.325, .040), (.345, .022), (.38, .060), (.43, .135)]; k.net(np.array([[(math.cos(a) * r * (1 + .07 * math.sin(a * 6 + y * 30)), y + (.02 * math.sin(a * 5) if y > .36 else 0), math.sin(a) * r * (1 + .07 * math.sin(a * 6 + y * 30))) for a in A] for y, r in W_]), 'cello', two=True); k.lathe([(.022, .333), (.030, .340), (.022, .350)], 'gl#8a4ab0', 14); [k.tube([tuple(p) for p in cr([(0, .342, .02), (s * .05, .39, .05), (s * .10, .36, .07), (s * .04, .335, .05)], 3)], .006, 'gl#a86ac8', n=5) for s in (-1, 1)]
def winebottle(k, c='1a2a18', label='e6e0cc', cap='7a1a1e', h=.30, wine=None):
    k.lathe([(.001, 0), (.034, 0), (.037, .006), (.037, h * .60), (.031, h * .69), (.0145, h * .78), (.0135, h * .97), (.0155, h * .975), (.0155, h), (.001, h)], 'gl#' + c, 18); k.lathe([(.0148, h * .84), (.0162, h * .85), (.0162, h * 1.001), (.001, h * 1.004)], 'gl#' + cap, 14); k.lathe([(.0374, h * .20), (.0377, h * .205), (.0377, h * .47), (.0374, h * .475)], 'pa#' + label, 18)
def winestand(k):
    """two bottles in a hoop of cane tied with white ribbon"""
    for s in (-1, 1): k.tube([(x, y, s * .045) for x, y in cr([(-.13, .01), (-.145, .12), (-.115, .27), (0, .335), (.115, .27), (.145, .12), (.13, .01)], 4)], .006, 'mt#b98a4a', n=6)
    [k.box(-.14, y, z, .14, y + .009, z + .009, 'mt#b98a4a', lm=0) for y in (.012, .13) for z in (-.052, .043)]; k.box(-.14, .004, -.05, .14, .012, .05, 'mt#a87a3c', lm=0)
    with k.at(-.062, .012, 0): winebottle(k, '2a0f14', 'e9e4d4')
    with k.at(.062, .012, 0): winebottle(k, 'b87a22', 'e4d49a', 'c9a23a')
    k.tube([tuple(p) for p in cr([(.12, .27, .05), (.17, .22, .07), (.15, .14, .09), (.19, .08, .08)], 4)], .007, 'pa#eceef0', n=4)
def blackcabinet(k):
    """the great black cabinet on the back wall, 1998–2002 (tủ chè): a head in steps, openwork hung under it, a deep niche in the middle, shelves of china either side, carved doors below"""
    w, h, d = 2.10, 1.42, .46; m = 'blackw'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); f = d - .03; n = .33
    [b(-w / 2 - e, y0, 0, w / 2 + e, y1, d + e, grain='x') for e, y0, y1 in ((.0, h - .115, h - .085), (.018, h - .085, h - .060), (.036, h - .060, h - .035), (.055, h - .035, h))]; b(-w / 2, .02, .0, w / 2, h - .115, .02, grain='x'); b(-w / 2, .06, .02, w / 2, .10, f, grain='x'); b(-w / 2, .50, .02, w / 2, .53, f + .012, grain='x')
    for x in (-w / 2 + .022, -n, n, w / 2 - .022): b(x - .022, 0, f - .044, x + .022, h - .11, f, grain='y'); b(x - .012, .10, .02, x + .012, h - .11, f - .04, grain='y')
    b(-w / 2 + .044, h - .150, f - .03, w / 2 - .044, h - .112, f - .008, grain='x')
    for x0, x1 in ((-w / 2 + .044, -n - .022), (-n + .022, n - .022), (n + .022, w / 2 - .044)): pq(k, x0, h - .265, x1, h - .145, f - .014, 'keyfrieze', lm=0); pq(k, x0, h - .52, x1, h - .26, f - .020, 'bracket', lm=0)
    for s in (-1, 1):
        x0, x1 = sorted((s * (n + .022), s * (w / 2 - .044))); b(x0, .84, .02, x1, .858, f - .03, grain='x'); pq(k, x0, .72, x1, .842, f - .035, 'keyfrieze', lm=0)
        for j in range(2):                                                                    # the doors: a fret in each
            u0 = x0 + j * (x1 - x0) / 2 + .006; u1 = x0 + (j + 1) * (x1 - x0) / 2 - .006; b(u0, .11, f - .025, u1, .495, f - .012, grain='y'); b(u0 + .02, .13, f - .014, u1 - .02, .475, f - .004, lm=0); pq(k, u0 + .035, .145, u1 - .035, .460, f - .002, 'altarfret', lm=0)
    for j in range(2): u0 = -n + .026 + j * (n - .024); u1 = u0 + n - .030; b(u0, .11, f - .025, u1, .495, f - .012, grain='y'); pq(k, u0 + .02, .13, u1 - .02, .475, f - .009, 'altarfret', lm=0)
    # china in the open bays
    with k.at(0, .53, d / 2 - .02): k.box(-.10, 0, -.06, .10, .30, .02, 'gl#b81e1a', r=.01); k.box(-.07, .06, .021, .07, .24, .024, 'gl#e0b23a', lm=0); vase_at(k, -.20, 0, 0, .24, .05, 'bw'); vase_at(k, .20, 0, 0, .24, .05, 'bw')
    for s in (-1, 1):
        for x, y, kind in ((.46, .53, 'teapot'), (.66, .53, 'bw'), (.86, .53, 'cups'), (.48, .858, 'bw'), (.68, .858, 'cups'), (.86, .858, 'white')):
            with k.at(s * x, y, d / 2 - .02):
                if kind == 'teapot': teapot(k)
                elif kind == 'cups': [(cup_at(k, -.05 + i * .05, 0, .03 * (i % 2))) for i in range(3)]
                else: vase_at(k, 0, 0, 0, .19, .045, kind)
    k.solid((-w / 2, 0, 0), (w / 2, h, d))
def vase_at(k, x, y, z, h, r, kind):
    with k.at(x, y, z): k.lathe([(r * .55, 0), (r * .62, .006), (r, h * .42), (r * .82, h * .72), (r * .5, h * .88), (r * .62, h), (r * .54, h), (r * .42, h * .9)], 'bluewhite' if kind == 'bw' else 'gl#e6e8e2', 18)
def cup_at(k, x, y, z):
    with k.at(x, y, z): cup(k, .028, .045)
def teapot(k, c='eef0ec', s=1.):
    with k.at(s=s): k.lathe([(.001, 0), (.040, 0), (.045, .004), (.070, .040), (.074, .062), (.060, .092), (.034, .102)], 'gl#' + c, 24); k.lathe([(.036, .100), (.034, .110), (.012, .120), (.008, .128), (.013, .136), (.001, .142)], 'gl#' + c, 18); k.tube([tuple(p) for p in cr([(.062, .045, 0), (.095, .060, 0), (.110, .090, 0), (.125, .108, 0)], 3)], [.014, .013, .012, .011, .010, .009, .008, .008, .0075, .007], 'gl#' + c, n=9); k.tube([tuple(p) for p in cr([(-.060, .078, 0), (-.100, .088, 0), (-.112, .060, 0), (-.090, .034, 0), (-.066, .034, 0)], 3)], .0055, 'gl#' + c, n=7)
def saucercup(k, x, z, full=True, a=0.):
    with k.at(x, 0, z, ry=a): plate(k, .058); k.lathe([(.022, .008), (.030, .016), (.036, .048), (.0375, .054), (.035, .054), (.029, .020), (.001, .014)], 'gl#f3f3ee', 18); k.tube([tuple(p) for p in cr([(.035, .046, 0), (.052, .044, 0), (.050, .024, 0), (.032, .020, 0)], 3)], .0028, 'gl#f3f3ee', n=6); (k.disc(.0335, .044, 'gl#9a6a2a', 16) if full else None)
def teaset(k, extra=''):
    """the tea things as they stand on the low table; extra: what else lies there (tet, 1995, 1998, plain)"""
    teapot(k); g = rng(2)
    for i, (x, z) in enumerate(((.21, .11), (.23, -.09), (-.17, .14), (-.21, -.08), (.05, .19), (.02, -.18))): saucercup(k, x, z, i % 2 == 0, g.uniform(0, 360))
    if extra == 'tet':
        with k.at(-.42, 0, .04): tetbox(k)
        with k.at(.43, 0, -.03): plate(k, .13, 'f0ece0'); [mandarin(k, math.cos(a) * .055, .048, math.sin(a) * .055, i) for i, a in enumerate((.4, 2.4, 4.5))]; mandarin(k, 0, .105, 0, 5)
        with k.at(.36, 0, .19): plate(k, .085, 'e8d9b0'); [k.ball(math.cos(i * 2.4) * .034, .022, math.sin(i * 2.4) * .034, .016, ['gl#c8202a', 'gl#d9a83a', 'gl#2f7a4a', 'gl#e8dcc0'][i % 4], 7, 5, .7) for i in range(11)]
    if extra == '1995':
        with k.at(-.30, 0, .0): k.lathe([(.048, 0), (.052, .01), (.052, .075), (.050, .078)], 'gl#ece4cc', 22); k.lathe([(.053, .076), (.053, .088), (.030, .104), (.010, .108), (.012, .124), (.001, .128)], 'gl#ece4cc', 22); k.lathe([(.0525, .055), (.0532, .058), (.0532, .068), (.0525, .070)], 'gl#c98a9a', 22)
        with k.at(-.08, 0, -.22): k.lathe([(.040, 0), (.052, .05), (.045, .11), (.048, .125)], 'glassblue', 20) if 'glassblue' in M else vase(k, .13, .05, 'd9e4e6'); daisies(k, 9, .16, .12)
        with k.at(.42, 0, .12): k.box(-.09, 0, -.03, .09, .022, .03, 'pa#e0c42a', r=.003)
        with k.at(.40, 0, -.14): plate(k, .075); [k.ball(math.cos(i * 2.4) * .03, .020, math.sin(i * 2.4) * .03, .013, ['gl#b8302a', 'gl#e6dcc4'][i % 2], 7, 5, .7) for i in range(8)]
    if extra == '1998':
        with k.at(-.40, 0, .06): plate(k, .13, 'e6e2d8'); [melon(k, math.cos(i * 1.05) * .055 * (i > 0), .02 + .028 * (i % 3), math.sin(i * 1.05) * .055 * (i > 0), i * 47) for i in range(9)]
        with k.at(.40, 0, .02): k.lathe([(.05, 0), (.09, .05), (.115, .10), (.108, .10), (.08, .045), (.001, .012)], 'glassjar' if 'glassjar' in M else 'gl#cfd8d8', 24); dragonfruit(k, -.03, .10, 0); mandarin(k, .045, .11, .02, 3, .042)
        with k.at(.40, 0, -.22): champagne(k)
        with k.at(-.44, 0, -.20): k.lathe([(.040, 0), (.052, .06), (.050, .18), (.040, .25), (.044, .27), (.039, .268), (.036, .24), (.001, .22)], 'gl#c8501c', 20); carnations(k, 7, .30, .26)
def tetbox(k):
    k.lathe([(.001, 0), (.115, 0), (.120, .008), (.120, .050)], 'gl#c2242a', 28); k.lathe([(.122, .048), (.123, .075), (.112, .084), (.001, .086)], 'gl#d8352c', 28); k.disc(.092, .0868, 'gl#e8b83a', 28); k.disc(.070, .0874, 'gl#c2242a', 28); k.disc(.030, .0880, 'gl#e8b83a', 20)
def mandarin(k, x, y, z, i=0, r=.040): k.ball(x, y, z, r, 'gl#' + ('e07a26', 'e58a30', 'd96c1e')[i % 3], 14, 9, .86); k.ball(x, y + r * .84, z, .006, 'mt#5f7a34', 6, 4, .5); (blade(k, (x, y + r * .84, z), (x + .035, y + r * 1.1, z + .01), (0, .008, 0), .010, 'leafy#4f7a34', 3) if i % 2 else None)
def melon(k, x, y, z, a):
    with k.at(x, y, z, ry=a, rx=12): k.add([(-.045, 0, 0), (.045, 0, 0), (0, .058, -.006), (-.045, 0, .018), (.045, 0, .018), (0, .058, .012)], [(0, 0, -1)] * 3 + [(0, 0, 1)] * 3, np.zeros((6, 2)), [[0, 2, 1], [3, 4, 5]], 'gl#d8343a', lm=0); k.add([(-.045, 0, 0), (0, .058, -.006), (0, .058, .012), (-.045, 0, .018), (.045, 0, 0), (.045, 0, .018), (0, .058, .012), (0, .058, -.006)], [(-.8, .6, 0)] * 4 + [(.8, .6, 0)] * 4, np.zeros((8, 2)), [[0, 3, 2], [0, 2, 1], [4, 7, 6], [4, 6, 5]], 'gl#d8343a', lm=0); k.box(-.045, -.008, 0, .045, .001, .018, 'gl#7fa04a', lm=0)
def dragonfruit(k, x, y, z):
    k.ball(x, y, z, .050, 'gl#d23a72', 14, 10, 1.18)
    for i in range(10): a = i * 2.4; t = i / 10; o = np.array([x + math.cos(a) * .046, y - .035 + t * .08, z + math.sin(a) * .046]); blade(k, o, o + [math.cos(a) * .028, .030, math.sin(a) * .028], (0, .004, 0), .009, 'leafy#8aa04a', 3)
def champagne(k): k.lathe([(.001, 0), (.040, 0), (.044, .008), (.044, .16), (.036, .20), (.017, .245), (.015, .285), (.018, .29), (.018, .30)], 'gl#12241a', 20); k.lathe([(.0165, .235), (.0185, .24), (.019, .30), (.017, .325), (.001, .33)], 'gl#d9b85a', 16); k.lathe([(.0445, .045), (.0448, .05), (.0448, .12), (.0445, .125)], 'pa#e9e6da', 20); k.lathe([(.0449, .05), (.0451, .055), (.0451, .065)], 'pa#b8242a', 20)
def daisies(k, n, h, y):
    for i in range(n): a = i * 2.4; q = .11 * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * (1 - .4 * (q / .11) ** 2), math.sin(a) * q]); k.tube([(0, y - .08, 0), tuple(e)], .002, 'mt#5a8a44', n=4); d = (math.cos(a) * q * 5, 1, math.sin(a) * q * 5); petals(k, e, d, .038, .014, 13, 'leafy#f4f2ea', .1, .24, 1, seg=2); k.ball(*(e + nrm(np.array(d)) * .006), .012, 'mt#d9a42a', 8, 5, .6)
def carnations(k, n, h, y):
    for i in range(n): a = i * 2.4; q = .13 * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * (1 - .3 * (q / .13) ** 2), math.sin(a) * q]); k.tube([(0, y - .1, 0), tuple(e * [.4, .7, .4] + [0, y * .3, 0]), tuple(e)], .0025, 'mt#7a9a7a', n=4); pompon(k, e, (math.cos(a) * q * 3, 1, math.sin(a) * q * 3), .034, ('d94a6a', 'f0ece0')[i % 2], i + 50)
def narcissus(k):
    """Tết 1995: narcissus in a brown bowl on the carved stand"""
    k.lathe([(.05, 0), (.085, .02), (.115, .07), (.118, .10), (.110, .10), (.09, .05), (.001, .03)], 'gl#8a6a34', 28); k.disc(.108, .085, 'mt#6a5f4a', 24); g = rng(6)
    for i in range(7): a = i * .9; k.ball(math.cos(a) * .055, .09, math.sin(a) * .055, .026, 'mt#c9b48a', 9, 7, 1.1)
    for i in range(34): a = g.uniform(0, 6.28); q = g.uniform(.02, .07); L = g.uniform(.16, .30); blade(k, (math.cos(a) * q, .10, math.sin(a) * q), (math.cos(a) * (q + .05), .10 + L, math.sin(a) * (q + .05)), (0, 0, 0), .006, 'leafy#6f9f4a', 3)
    for i in range(9): a = g.uniform(0, 6.28); q = g.uniform(.02, .10); e = np.array([math.cos(a) * q, .10 + g.uniform(.24, .33), math.sin(a) * q]); k.tube([(math.cos(a) * q * .5, .1, math.sin(a) * q * .5), tuple(e)], .0022, 'mt#7aa04a', n=4); [petals(k, e + g.normal(0, .012, 3), g.normal(0, .6, 3) + [0, .7, 0], .017, .006, 6, 'leafy#f6f4e6', .1, .42, 1, seg=2) for _ in range(3)]
# ── what is electric ──
def tubetv(k, on=True):
    """the silver tube set of 2010: flat of face, its loudspeakers black strips at the sides, a deep back"""
    s, d = 'me#aeb4b8', 'pl#24272a'; w, h = .74, .56; k.box(-w / 2 + .075, 0, .0, w / 2 - .075, h, .075, s, r=.014); [k.box(q * (w / 2) - (.078 if q > 0 else 0), .012, .004, q * (w / 2) + (.078 if q < 0 else 0), h - .012, .070, d, r=.012) for q in (-1, 1)]; k.box(-w / 2 + .02, .02, -.09, w / 2 - .02, h - .02, .002, d, r=.02); k.add(*frustum((-.31, .04, .31, h - .04), (-.19, .10, .19, h - .14), -.09, -.44), d, lm=0)
    a, b, c, e = -.262, .262, .092, h - .040; k.box(a - .012, c - .010, .072, b + .012, e + .010, .0775, 'gl#14171a', lm=0); k.quad((a, c, .0785), (b, c, .0785), (b, e, .0785), (a, e, .0785), 'tvglass', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=30); k.box(-.05, .030, .075, .05, .048, .079, 'pl#8d9398', r=.002, lm=0); k.box(.028, .034, .079, .036, .042, .081, 'gl#c8261e', lm=0); [k.box(.11 + i * .028, .032, .075, .128 + i * .028, .044, .079, 'pl#8d9398', r=.002, lm=0) for i in range(4)]
def frustum(A, B, z0, z1):
    """four slanting sides and a back from the rectangle A at z0 to B at z1 (what add() wants)"""
    P = lambda r, z: [(r[0], r[1], z), (r[2], r[1], z), (r[2], r[3], z), (r[0], r[3], z)]; a, b = np.array(P(A, z0)), np.array(P(B, z1)); V, N, T = [], [], []
    for i in range(4):
        j = (i + 1) % 4; q = [a[i], a[j], b[j], b[i]]; n = nrm(np.cross(q[1] - q[0], q[3] - q[0])); c = (a.mean(0) + b.mean(0)) / 2; n = n if n @ (np.mean(q, 0) - c) > 0 else -n; m = len(V); V += q; N += [n] * 4; T += [[m, m + 1, m + 2], [m, m + 2, m + 3]]
    m = len(V); V += list(b); N += [np.array([0, 0, np.sign(z1 - z0)])] * 4; T += [[m, m + 1, m + 2], [m, m + 2, m + 3]]; return V, N, np.zeros((len(V), 2)), T
def monitor(k, c='d8d2bf', pict='win98', dark=False):
    """a tube monitor on its foot"""
    m = 'pl#' + c; k.lathe([(.115, 0), (.118, .010), (.060, .028), (.045, .040)], m, 20); k.box(-.185, .045, -.02, .185, .375, .06, m, r=.018); k.box(-.170, .055, -.12, .170, .360, -.018, m, r=.02); k.add(*frustum((-.165, .06, .165, .355), (-.10, .10, .10, .29), -.100, -.33), m, lm=0); k.box(-.158, .078, .058, .158, .350, .0625, 'pl#2a2c2e', lm=0); pq(k, -.145, .090, .145, .338, .0640, pict, 40); k.box(.12, .055, .060, .145, .066, .063, 'pl#6a8a5a', lm=0)
def tower(k, c='d8d2bf', bays=False):
    m = 'pl#' + c; k.box(-.09, 0, -.21, .09, .40, .20, m, r=.008); k.box(-.092, .0, .20, .092, .405, .215, m, r=.008); [k.box(-.074, y, .215, .074, y + .038, .2185, 'pl#e8e4d6' if not bays else 'pl#5a5c5e', r=.002, lm=0) for y in (.345, .298, .251)]; k.box(-.052, .205, .215, .052, .222, .2175, 'pl#3a3a38', lm=0); k.cyl((.0, .12, .215), (.0, .12, .220), .012, 'pl#c9c4b4', n=12); k.box(.04, .115, .215, .05, .122, .2175, 'gl#3aa04a', lm=0); [k.box(-.06, .03 + i * .012, .215, .06, .034 + i * .012, .2165, 'pl#8a8678', lm=0) for i in range(4)]
def keyboard(k, c='d8d2bf', d='efece2'): k.box(-.22, 0, -.078, .22, .018, .078, 'pl#' + c, r=.006); [k.box(-.208 + i * .0272, .018, -.062 + j * .0245, -.186 + i * .0272, .026, -.042 + j * .0245, 'pl#' + (d if (i + j) % 7 else c), lm=0) for i in range(15) for j in range(5)]
def mouse(k, c='d8d2bf'): TO.ell(k, (0, .012, 0), (.028, .020, .048), 'pl#' + c, 12, 7); wire(k, [(0, .012, -.048), (.02, .004, -.12), (-.03, .004, -.22)], c, .002)
def fan(k, name='quat', c='7fae97'):
    """the green ceiling fan: three long blades bowed a little"""
    m = 'gl#' + c; k.lathe([(.02, -.015), (.075, -.060), (.080, -.072), (.030, -.075)], m, 20); k.cyl((0, -.40, 0), (0, -.06, 0), .011, m, n=8); k.lathe([(.001, -.590), (.045, -.586), (.095, -.565), (.125, -.525), (.128, -.490), (.100, -.452), (.055, -.430), (.028, -.415), (.016, -.385)], m, 28); k.lathe([(.126, -.512), (.130, -.507), (.126, -.500)], 'mt#d8dcd4', 28)
    with k.moving(name, 0, -.47, 0, kind='spin'):
        for i in range(3):
            with k.at(0, -.47, 0, ry=i * 120): k.box(.09, -.005, -.018, .22, .003, .018, m, lm=0); P = np.array([[(.18 + .56 * u, .006 - .030 * u * u + .034 * (v - .5), (v - .5) * (.110 + .030 * math.sin(u * 2.6)) - .012 * u) for u in np.linspace(0, 1, 8)] for v in (1, .5, 0)]); k.net(P, m, lm=0, two=True)
def intercom(k):
    """by the doors: a meter's box over a bell push, a wire up to the ceiling"""
    k.box(-.052, .055, 0, .052, .230, .032, 'pl#e6e3d8', r=.006, skip='z'); k.box(-.040, .130, .032, .040, .215, .036, 'pl#4a5058', r=.004, lm=0); k.box(-.040, .070, .032, .040, .120, .042, 'pl#f0eee6', r=.004, lm=0); k.box(-.048, 0, 0, .048, .050, .026, 'pl#efede4', r=.006, skip='z'); k.cyl((0, .025, .026), (0, .025, .031), .011, 'pl#c9c6ba', n=12)
def conduit(k, y0, y1, c='pl#eceae2', sock=True):
    k.box(-.009, y0, 0, .009, y1, .012, c, skip='z', lm=0)
    if sock: k.box(-.058, y0 - .080, 0, .058, y0, .016, 'pl#f2f1ec', r=.005, skip='z', lm=0); [k.box(s * .026 + q * .006 - .0015, y0 - .046, .016, s * .026 + q * .006 + .0015, y0 - .034, .0165, 'pl#2a2a2a', lm=0) for s in (-1, 1) for q in (-1, 1)]
def tealbox(k): k.box(-.045, 0, 0, .045, .205, .034, 'pl#2f9a8c', r=.010, skip='z'); k.box(-.030, .110, .034, .030, .175, .037, 'pl#1f5f5a', r=.004, lm=0); k.cyl((0, .060, .034), (0, .060, .037), .016, 'pl#8fd0c4', n=14); k.box(-.014, -.030, .004, .014, .0, .022, 'pl#e6e6e0', lm=0)
def tvcabinet(k):
    """the low dark cupboard under the television: a top that juts out, two doors with knobs, an open shelf between"""
    m = 'darkw'; w, h, d = 1.62, .52, .44; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-w / 2 - .035, h - .038, -.0, w / 2 + .035, h, d + .035, r=.010, grain='x'); b(-w / 2, .0, .01, w / 2, h - .038, .03, grain='x'); [b(x - .016, 0, .01, x + .016, h - .038, d, grain='y') for x in (-w / 2 + .016, -.27, .27, w / 2 - .016)]; b(-w / 2, .045, .01, w / 2, .075, d, grain='x'); b(-w / 2, 0, d - .05, w / 2, .05, d - .02, grain='x'); b(-w / 2, h - .100, d - .03, w / 2, h - .038, d - .004, grain='x'); b(-.27, .245, .03, .27, .265, d - .01, grain='x')
    for s in (-1, 1): x0, x1 = sorted((s * .288, s * (w / 2 - .034))); b(x0, .080, d - .024, x1, h - .104, d - .004, grain='x'); b(x0 + .030, .110, d - .004, x1 - .030, h - .134, d + .003, lm=0, grain='x'); k.ball(s * .325, .25, d + .012, .013, 'chrome', 10, 7)
    k.box(-.20, .268, .10, .12, .310, d - .03, 'pl#1b1c1f', r=.004); k.box(-.18, .284, d - .031, .05, .292, d - .029, 'gl#3a4a7a', lm=0); k.box(-.24, .078, .08, .22, .105, d - .05, 'pa#d8d4c8', r=.002); k.solid((-w / 2 - .03, 0, 0), (w / 2 + .03, h, d + .03))
def tvshelf(k): k.box(-.44, .075, -.20, .44, .098, .20, 'gl#101113', r=.004); [(k.cyl((s * .33, 0, z), (s * .33, .075, z), .019, 'steelm', n=14), k.cyl((s * .33, 0, z), (s * .33, .008, z), .028, 'steelm', n=14)) for s in (-1, 1) for z in (-.13, .13)]
# ── on the walls and the counter ──
def framed(k, w, h, mat, frame_='gl#b08a3a', t=.05, mount=0): k.box(-w / 2 - t, -t, 0, w / 2 + t, h + t, .025, frame_, r=.008, skip='z'); k.box(-w / 2 - .004, -.004, .024, w / 2 + .004, h + .004, .0262, 'pa#ece8dc', lm=0); pq(k, -w / 2 + mount, mount, w / 2 - mount, h - mount, .0268, mat, 40)
def hungsheet(k, w, h, mat, nail=.10):
    """a sheet calendar on its string"""
    k.box(-w / 2 - .004, h - .010, .002, w / 2 + .004, h + .004, .010, 'pl#8a2a20', lm=0); q = [[(-w / 2 + w * u, h * v, .006 + .010 * (1 - v) * math.sin(u * 3.1) + .003 * math.sin(u * 9)) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 6)]; k.net(np.array(q), mat, uv=np.stack(np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 1, 6)), 2), lm=40, two=True); wire(k, [(-w * .30, h, .006), (0, h + nail, .004), (w * .30, h, .006)], 'b8a88a', .0014); k.ball(0, h + nail, .006, .005, 'iron', 6, 4)
def prints(k):
    """four small pictures in red frames in a row over the bench (2009)"""
    for i in range(4): x = (i - 1.5) * .39; k.box(x - .135, 0, 0, x + .135, .36, .018, 'gl#9a1c1c', r=.004, skip='z'); k.box(x - .118, .017, .017, x + .118, .343, .0195, 'pa#efeadb', lm=0); pq(k, x - .095, .050, x + .095, .318, .0205, 'print_%s' % 'abca'[i], 40)
def helmet(k, c, visor=False, y=0):
    k.lathe([(.122, 0), (.133, .012), (.137, .055), (.128, .100), (.104, .140), (.064, .166), (.001, .176)], 'gl#' + c, 24); k.lathe([(.118, .001), (.122, 0)], 'black', 20); k.net(np.array([[(math.cos(a) * (.136 + .055 * t), .030 - .012 * t, math.sin(a) * (.136 + .055 * t)) for a in np.linspace(.35, 2.79, 13)] for t in (0, 1)]), 'gl#' + ('1a1a1c' if visor else c), two=True); k.tube([tuple(p) for p in cr([(-.12, .01, .02), (-.10, -.0, .10), (.02, .004, .16), (.11, .0, .10), (.12, .01, .02)], 3)], .005, 'black', n=4)
def counter(k):
    """the light board counter that parted the front from the back: its face a plain sheet in a frame"""
    k.box(-.70, 0, -.20, .70, 1.02, .20, 'mt#d9c4a0', r=.004); [k.box(*q, 'pine#e0c49a', r=.003, lm=0, grain='x') for q in ((-.70, .0, .200, .70, .07, .208), (-.70, .95, .200, .70, 1.02, .208))]; [k.box(x - .03, .07, .200, x + .03, .95, .208, 'pine#e0c49a', r=.003, lm=0, grain='y') for x in (-.67, .67)]; k.box(-.73, 1.02, -.22, .73, 1.052, .225, 'pl#d8d4c6', r=.006); k.solid((-.7, 0, -.2), (.7, 1.05, .2))
def ontop(k, y=1.052):
    """what the counter of 2008 carried: helmets, folded clothes, bottles, boxes left from Tết"""
    with k.at(-.50, y, .02, ry=20): helmet(k, '7a1420')
    with k.at(-.16, y, .03, ry=-30): helmet(k, 'b9bec2')
    with k.at(.10, y, -.02): cloths_(k, ('d8702a', 'e6e2d4', '6a4a34', 'c9603a'))
    with k.at(.34, y, .04, ry=60): helmet(k, '1f4f9a', True)
    with k.at(.56, y, -.06): winebottle(k, '15241a', 'e9e2c8')
    with k.at(.47, y, -.12): winebottle(k, '2a0f14', 'e4d9b8', 'c9a23a')
    with k.at(.64, y, .02): k.box(-.045, 0, -.04, .045, .30, .04, 'pa#8a1c22', r=.003); k.box(-.030, .08, .040, .030, .22, .0412, 'pa#d9b24a', lm=0)
    with k.at(-.32, y, -.13): k.lathe([(.055, 0), (.055, .24), (.057, .245), (.057, .27), (.001, .272)], 'gl#1f3f8a', 22)
def cloths_(k, cs, w=.30, d=.22):
    g = rng(5)
    for i, c in enumerate(cs):
        u, v = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(-1, 1, 9)); b = np.clip(1 - np.maximum(np.abs(u) ** 6, np.abs(v) ** 6), 0, 1) ** .5; P = np.stack([u * w / 2 + g.normal(0, .003, u.shape), i * .030 + .004 + b * .032 + g.normal(0, .0025, u.shape), -v * d / 2 + g.normal(0, .003, u.shape)], 2); k.net(P, 'cl#' + c, lm=0)
def balloons(k, L):
    """balloons in a bunch on their strings: (x, y, z, colour)"""
    for x, y, z, c in L: TO.ell(k, (x, y, z), (.110, .132, .110), 'gl#' + c, 18, 12); wire(k, [(x, y - .130, z), (x * .4, y - .30, z * .4), (0, -.42, 0)], 'c9c4b4', .0012); TO.ell(k, (x, y - .134, z), (.010, .008, .010), 'gl#' + c, 6, 4)
def broom(k):
    """a long broom of brown fibre, head down, hung on its cord"""
    k.cyl((0, .62, .03), (0, 1.42, .03), .011, 'mt#c9a24a', n=8); g = rng(3); A = np.linspace(0, 2 * np.pi, 17); k.net(np.array([[(math.cos(a) * w * (1 + .10 * math.sin(a * 7 + y * 40)), y, .05 + math.sin(a) * t_ * (1 + .12 * math.sin(a * 5 + y * 30))) for a in A] for y, w, t_ in ((.02, .13, .035), (.10, .14, .045), (.30, .12, .045), (.48, .07, .035), (.62, .02, .018), (.68, .014, .014))]), 'mt#6a4024', two=True)
def rolledmats(k):
    """mats rolled up and a folded carton, put by at the foot of the wall"""
    for x0, x1, y, z, r, c in ((-.62, .58, .062, -.05, .060, '8a6a42'), (-.50, .66, .052, .072, .050, 'a89a78'), (-.46, .40, .150, .010, .044, '6f7a5a')):
        t = np.linspace(0, 5.2 * 2 * np.pi, 84); q = r * (.16 + .84 * t / t[-1]); u = np.stack([np.cos(t) * q, np.sin(t) * q], 1); k.net(np.array([[(x, y + b, z + a) for a, b in u[-18:]] for x in (x0, x1)]), 'weave#' + c, lm=0, two=True); [k.net(np.array([[(x, y + b, z + a) for a, b in u], [(x - s * .012, y + b, z + a) for a, b in u]]), 'weave#' + c, lm=0, two=True) for x, s in ((x0, -1), (x1, 1))]; [k.cyl((x - s * .010, y, z), (x - s * .012, y, z), r * .97, 'mt#5a4a34', n=18) for x, s in ((x0, -1), (x1, 1))]
    with k.at(.02, .0, -.150, rx=-9): k.box(-.48, 0, -.012, .44, .46, .012, 'pa#a8845a', r=.003); k.box(-.05, .02, .012, .02, .46, .0135, 'pa#b8976c', lm=0)
    k.solid((-.62, 0, -.18), (.66, .3, .14))
def plasticstool(k, c, h=.45, top=None, low=False):
    """a stool of coloured plastic: a square top with round corners, four spread legs joined by a rail, holes in its seat"""
    s = .140; b = .182; m = 'pl#' + c
    for x in (-1, 1):
        for z in (-1, 1):
            P = np.array([[(x * (s * .98 + (b - s) * t) + ox, h - .045 - (h - .045) * t, z * (s * .98 + (b - s) * t) + oz) for t in (0, .35, .7, 1.)] for ox, oz in ((0, -z * .066 * 1), (0, 0), (-x * .066, 0))]); w = np.array([1., .82, .72, .70]); P[0, :, 2] = P[1, :, 2] - z * .066 * w; P[2, :, 0] = P[1, :, 0] - x * .066 * w; k.net(P, m, lm=0, two=True)
    for ry in (0, 90, 180, 270):
        with k.at(ry=ry): yb = h * .36; q = s + (b - s) * (1 - yb / h); k.box(-q + .03, yb, q - .010, q - .03, yb + .030, q - .004, m, lm=0); u = np.linspace(-1, 1, 9); k.net(np.array([[(t * s, h - .045, s) for t in u], [(t * (s + .004), h - .085 - .030 * abs(t) ** 4, s + .004) for t in u]])[::-1], m, lm=0, two=True)
    k.box(-s - .010, h - .046, -s - .010, s + .010, h, s + .010, m, r=.024); 
    if top: k.box(-s * .80, h - .001, -s * .80, s * .80, h + .0014, s * .80, 'pl#' + top, r=.0, lm=20); [k.box(-s * .55 + i * s * .275, h + .0014, -s * .55 + j * s * .275, -s * .55 + i * s * .275 + .016, h + .0019, -s * .55 + j * s * .275 + .007, 'pl#4a5058', lm=0) for i in range(5) for j in range(5) if (i + j) % 2 == 0]
    k.solid((-b, 0, -b), (b, h, b))
def bistro(k, c='5a1a1e'):
    """a chair of bent tube, brown, with a round padded seat and a bow for a back"""
    q = 'mt#5f3a28'; k.lathe([(.001, .430), (.180, .430), (.195, .445), (.190, .465), (.150, .478), (.001, .482)], 'gl#' + c, 28); k.lathe([(.196, .425), (.206, .434), (.196, .443)], q, 28)
    for s in (-1, 1): k.tube([tuple(p) for p in cr([(s * .150, .43, .120), (s * .165, .22, .150), (s * .185, .01, .180)], 3)], .0115, q, n=8); k.tube([tuple(p) for p in cr([(s * .060, .975, -.215), (s * .150, .900, -.215), (s * .180, .74, -.205), (s * .160, .55, -.180), (s * .150, .43, -.160), (s * .170, .20, -.195), (s * .190, .01, -.225)], 3)], .0115, q, n=8)
    k.tube([(-.060, .975, -.215), (0, .985, -.215), (.060, .975, -.215)], .0115, q, n=8); TO.ell(k, (0, .80, -.200), (.105, .130, .014), 'gl#' + c, 18, 10); k.tube([(-.172, .16, .160), (.172, .16, .160), (.178, .16, -.200), (-.178, .16, -.200), (-.172, .16, .160)], .007, q, n=6); k.solid((-.2, 0, -.22), (.2, .9, .2))
def superloft(k, S, mat, n=20, e=2.5, m=3, cut=None):
    """a skin through rounded-off sections across x: (x, y, half height, half width), fuller than ellipses; cut: only that stretch of its round (degrees, 0 at the +z side, 90 on top)"""
    S = cr(S, m); a = np.linspace(0, 2 * np.pi, n, endpoint=False) if cut is None else np.radians(np.linspace(cut[0], cut[1], n)); sp = lambda v: np.sign(v) * np.abs(v) ** (2 / e)
    P = np.array([[(x, y + max(h, .002) * sp(np.sin(q)), max(w, .002) * sp(np.cos(q))) for q in a] for x, y, h, w in S]); d = np.gradient(P, axis=0); f = np.roll(P, -1, 1) - np.roll(P, 1, 1) if cut is None else np.gradient(P, axis=1); N = nrm(np.cross(f, d)); c = np.array([[(x, y, 0)] for x, y, h, w in S]); s = np.sign(((P - c) * N).sum(-1).mean())
    if cut is None:
        k.ring(P, N * s, mat, lm=0)
        for i in (0, -1): c0 = P[i].mean(0); k.add(np.r_[[c0], P[i]], [[-1. if (S[0, 0] < S[-1, 0]) == (i == 0) else 1., 0, 0]] * (n + 1), np.zeros((n + 1, 2)), [[0, j + 1, (j + 1) % n + 1] for j in range(n)], mat, lm=0)
    else: k.net(P if s > 0 else P[:, ::-1], mat, lm=0, two=True)
def tyre(k, x, y, r, w, spokes=16):
    """a wheel: tread, wall, bright rim, hub, crossed spokes"""
    A = np.linspace(0, 2 * np.pi, 41); B = np.linspace(0, 2 * np.pi, 10, endpoint=False); q = r - w * .52; sec = [(q + w * .52 * np.cos(b), w * .50 * np.sin(b)) for b in B]; P = np.array([[(x + u * np.cos(a), y + u * np.sin(a), v) for u, v in sec] for a in A]); N = np.array([[(np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)) for b in B] for a in A]); k.ring(P, N, 'mt#1b1b1d', lm=0)
    with k.at(x, y, 0, rx=90): u = q - w * .40; k.lathe([(u - .012, -w * .30), (u + .004, -w * .34), (u + .006, -w * .20), (u - .006, 0), (u + .006, w * .20), (u + .004, w * .34), (u - .012, w * .30), (u - .014, 0), (u - .012, -w * .30)], 'chrome', 40); k.lathe([(.001, -.050), (.030, -.050), (.050, -.040), (.052, .020), (.034, .046), (.001, .050)], 'me#9a9ca0', 18)
    for i in range(spokes): a = i / spokes * 2 * np.pi; s = 1 if i % 2 else -1; b = a + (.42 if i % 4 < 2 else -.42); k.tube([(x + .040 * np.cos(b), y + .040 * np.sin(b), s * .030), (x + (q - w * .42) * np.cos(a), y + (q - w * .42) * np.sin(a), s * .008)], .0020, 'me#c4c6ca', n=3, caps=False)
def arcskin(k, x, y, r, a0, a1, w, mat, drop=.030, n=22, taper=(.7, .55)):
    """a mudguard: a trough bent round a wheel from a0 to a1 (degrees, from the front up)"""
    u = np.linspace(-1, 1, 9); A = np.radians(np.linspace(a0, a1, n)); P = []
    for i, a in enumerate(A): t = i / (n - 1); f = min(1, taper[0] + (1 - taper[0]) * t * 6) * min(1, taper[1] + (1 - taper[1]) * (1 - t) * 6); P.append([(x + (r - drop * abs(v) ** 3) * np.cos(a), y + (r - drop * abs(v) ** 3) * np.sin(a), v * w * f) for v in u])
    k.net(np.array(P)[:, ::-1] if a1 > a0 else np.array(P), mat, lm=0, two=True)
def sheeted(k, w, d, h, c, seed, mat='silk'):
    """bundles under a sheet of thin plastic: a lumpy heap w by d, h high, its hem hanging a little"""
    g = rng(seed); B = [(g.uniform(-.38, .38) * w, g.uniform(-.30, .30) * d, g.uniform(.13, .24) * w, g.uniform(.55, 1.) * h) for _ in range(7)]; u, v = np.meshgrid(np.linspace(-1, 1, 31), np.linspace(-1, 1, 19)); x, z = u * w / 2, v * d / 2; y = np.zeros_like(x)
    for bx, bz, r, bh in B: q = np.clip(1 - ((x - bx) / r) ** 2 - ((z - bz) / (r * .9)) ** 2, 0, 1); y = np.maximum(y, bh * q ** .42)
    y = cv2.GaussianBlur(y.astype(np.float32), (5, 5), 1.0); e = np.clip((1 - np.maximum(np.abs(u), np.abs(v))) * 7, 0, 1); y = (y + .012 * np.sin(x * 38 + z * 21 + seed) * np.sin(z * 44 - x * 17) + .02) * e ** .6; k.net(np.stack([x, y, z], 2)[::-1], mat + '#' + c, lm=0, two=True)
def motorbike(k, col='#1d5a86', kind='wave', front='', basket=False, stand=True):
    """the underbone everybody had, along x, its front to the east: a nosed shield that wraps round the shins, a low waist, a long seat, a lamp in the cowl of the handlebar"""
    ell = TO.ell; m = 'gl' + col; f = 'gl' + (front or col); blk, gr, st = 'pl#191a1d', 'me#8f9298', 'me#a9abae'; tint = 'gl#e08a2e'
    tyre(k, .640, .285, .285, .062); tyre(k, -.600, .285, .285, .072)
    for s in (-1, 1):
        k.tube([(.640, .285, s * .052), (.612, .40, s * .052), (.590, .49, s * .052)], [.017, .021, .021], gr, n=10); k.tube([(.590, .47, s * .052), (.520, .76, s * .050)], .014, 'chrome', n=8)
        k.tube([(-.600, .285, s * .085), (-.45, .292, s * .088), (-.16, .315, s * .078)], [.017, .018, .020], 'me#5f6266', n=8)
        a, b = np.array([-.585, .315, s * .112]), np.array([-.485, .600, s * .108]); k.tube([tuple(a), tuple(a + (b - a) * .42)], .017, blk, n=8); k.tube([tuple(a + (b - a) * .38), tuple(b)], .009, 'chrome', n=7); d = nrm(b - a); e1 = nrm(np.cross(d, [0, 0, 1.])); e2 = np.cross(d, e1); T = np.linspace(0, 1, 49); k.tube([tuple(a + (b - a) * (.14 + .80 * t) + (e1 * np.cos(t * 44) + e2 * np.sin(t * 44)) * .021) for t in T], .0042, 'me#b9bcc0', n=4)
    arcskin(k, .640, .285, .325, 28, 172, .052, f); [k.tube([(.640, .30, s * .045), (.640, .56, s * .048)], .004, st, n=4) for s in (-1, 1)]
    # the shield: at each height a nose in the middle and its two sides drawn back; below the knees only the sides go on
    H_ = np.array([.955, .90, .82, .73, .645, .56, .46, .36, .285]); nose = np.interp(H_[::-1], [.285, .645, .73, .82, .90, .955], [.46, .535, .556, .560, .548, .515])[::-1]; X = np.array([.415, .385, .350, .322, .300, .280, .262, .250, .262]); Zz = np.array([.095, .128, .168, .194, .208, .214, .208, .186, .140]); t0 = np.array([0, 0, 0, 0, .03, .62, .80, .92, 1.05])
    for s in (-1, 1):
        P = np.array([[(x_ + (n_ - x_) * np.cos(t) ** .85, h - .035 * (1 - np.cos(t)) * 0, s * z_ * np.sin(t) ** .92) for t in np.linspace(a, np.pi / 2, 12)] for h, n_, x_, z_, a in zip(H_, nose, X, Zz, t0)]); P = np.stack([cr(P[:, j], 2) for j in range(P.shape[1])], 1); k.net(P[:, ::s], f, lm=0, two=True); R = P[:, -1]; k.tube([tuple(q) for q in R], .0055, f, n=6); lo = P[-1]; k.tube([tuple(q) for q in lo], .0055, f, n=6)
        for j, (w0, w1, c) in enumerate(((.30, .40, tint), (.46, .50, 'gl#dfe6ea'))):                                    # two stripes down the side of it
            r0 = P[3:12]; q = lambda v: np.array([row[int(round((P.shape[1] - 1) * (.40 + .5 * (v + i * .035))))] if False else row[0] * 0 + np.array([np.interp(.38 + v + i * .030, np.linspace(0, 1, len(row)), row[:, d]) for d in range(3)]) for i, row in enumerate(r0)]); g_ = np.stack([q(w0), q(w1)], 1); o = np.array([.0025, 0, s * .0025]); k.net((g_ + o)[:, ::s], c, lm=0, two=True)
        ell(k, (.520, .735, s * .098), (.030, .020, .040), 'gl#e6e2d4', 10, 6)
    k.net(np.array([[(.300 + .05 * (1 - abs(u)) ** .5, y, u * z) for u in np.linspace(-1, 1, 7)] for y, z in ((.94, .085), (.80, .140), (.66, .165), (.52, .150), (.44, .110))]), blk, lm=0, two=True)
    superloft(k, [(.335, .60, .030, .040), (.270, .565, .062, .056), (.140, .505, .078, .064), (.000, .492, .098, .078), (-.130, .545, .128, .100), (-.300, .612, .130, .116), (-.480, .664, .104, .116), (-.660, .716, .076, .098), (-.800, .756, .044, .072), (-.890, .782, .016, .036)], m, 22, 2.7)
    S = cr([(-.02, .520, .106, .084), (-.130, .545, .1285, .1015), (-.300, .612, .1305, .1175), (-.480, .664, .1045, .1175), (-.660, .716, .0765, .0995), (-.780, .750, .050, .078)], 4); sp = lambda v: np.sign(v) * abs(v) ** (2 / 2.7)
    for s in (-1, 1):
        for q0, q1, c in ((4, 15, tint), (20, 24, 'gl#dfe6ea')): k.net(np.array([[(x, y + h * 1.012 * sp(math.sin(math.radians(q + 10 * i / len(S)))), s * w * 1.012 * sp(math.cos(math.radians(q + 10 * i / len(S))))) for q in (q0, (q0 + q1) / 2, q1)] for i, (x, y, h, w) in enumerate(S)])[:, ::s], c, lm=0, two=True)
    superloft(k, [(.120, .700, .012, .045), (.050, .728, .028, .085), (-.100, .757, .036, .116), (-.300, .790, .038, .130), (-.390, .806, .040, .128), (-.470, .826, .040, .124), (-.620, .852, .034, .104), (-.730, .862, .020, .062)], blk, 22, 3.2); k.tube([tuple(q) for q in cr([(.110, .690, .046), (.040, .702, .088), (-.10, .726, .119), (-.30, .760, .133), (-.47, .795, .127), (-.62, .826, .107), (-.735, .846, .060), (-.745, .846, 0), (-.735, .846, -.060), (-.62, .826, -.107), (-.47, .795, -.127), (-.30, .760, -.133), (-.10, .726, -.119), (.040, .702, -.088), (.110, .690, -.046)], 2)], .004, 'pl#2b2c30', n=5)
    k.tube([tuple(q) for q in cr([(-.56, .800, .118), (-.74, .852, .112), (-.880, .876, .060), (-.895, .878, 0), (-.880, .876, -.060), (-.74, .852, -.112), (-.56, .800, -.118)], 3)], .0105, 'chrome', n=8)
    # the engine, its case and pipe
    k.box(-.13, .235, -.085, .10, .395, .085, 'me#7f8286', r=.030, lm=0); k.cyl((.08, .345, 0), (.235, .372, 0), .062, 'me#74777b', n=16); [k.cyl((.10 + i * .022, .348 + i * .004, 0), (.108 + i * .022, .350 + i * .004, 0), .073, 'me#8c8f93', n=16) for i in range(6)]
    k.cyl((-.02, .312, .085), (-.02, .312, .122), .074, 'me#a4a7ab', n=22); k.cyl((-.02, .312, .122), (-.02, .312, .128), .056, 'me#8c8f93', n=20); k.cyl((-.03, .312, -.085), (-.03, .312, -.125), .078, 'me#a4a7ab', n=22); superloft(k, [(-.08, .322, .034, .012), (-.12, .322, .048, .017), (-.35, .306, .046, .017), (-.56, .290, .050, .017), (-.66, .286, .044, .014), (-.69, .286, .020, .008)], blk, 14, 3) if False else None
    with k.at(0, 0, -.112): superloft(k, [(-.08, .322, .034, .012), (-.12, .322, .048, .017), (-.35, .306, .046, .017), (-.56, .290, .050, .017), (-.66, .286, .044, .014), (-.69, .286, .020, .008)], blk, 14, 3)
    k.tube([tuple(q) for q in cr([(.225, .335, .02), (.245, .265, .070), (.150, .212, .112), (-.05, .200, .135), (-.28, .226, .142)], 4)], .0125, 'chrome', n=10)
    with k.at(0, 0, .145): superloft(k, [(-.25, .222, .013, .013), (-.32, .234, .026, .026), (-.40, .250, .036, .034), (-.62, .296, .039, .037), (-.84, .342, .040, .038), (-.870, .348, .026, .026)], 'chrome', 18, 2); k.net(np.array([[(x, .036 * math.sin(a) + y, .037 * math.cos(a)) for a in np.linspace(-.9, 1.3, 7)] for x, y in ((-.44, .259), (-.60, .292), (-.74, .322))]) * [1, 1, 1.12], blk, lm=0, two=True)
    k.tube([(.150, .232, -.185), (.150, .224, 0), (.150, .232, .185)], .0105, blk, n=7); [k.cyl((.150, .232, s * .125), (.150, .232, s * .205), .018, 'mt#1b1b1d', n=12) for s in (-1, 1)]; [k.tube([(-.30, .318, s * .10), (-.30, .305, s * .185)], .012, blk, n=8) for s in (-1, 1)]; k.tube([(.07, .262, -.13), (.16, .275, -.142), (.24, .268, -.142)], .006, 'chrome', n=6); k.cyl((.24, .268, -.115), (.24, .268, -.165), .009, 'mt#1b1b1d', n=8); k.tube([(-.02, .20, .10), (-.13, .40, .125), (-.15, .415, .165)], .006, 'chrome', n=6)
    if stand: [k.tube([(-.10, .235, s * .075), (-.155, .012, s * .135), (-.205, .010, s * .150)], .0105, blk, n=6) for s in (-1, 1)]; k.tube([(-.155, .055, -.125), (-.155, .055, .125)], .008, blk, n=6)
    # behind: guard, number plate without a number, lamps
    arcskin(k, -.600, .285, .330, 62, 196, .060, blk); ell(k, (-.905, .742, 0), (.022, .034, .070), 'gl#b8161a', 14, 8); [(k.tube([(-.86, .70, s * .06), (-.875, .69, s * .115)], .006, blk, n=5), ell(k, (-.880, .690, s * .135), (.020, .022, .030), 'gl#d8761c', 10, 6)) for s in (-1, 1)]; k.tube([(-.86, .74, 0), (-.90, .62, 0)], .012, blk, n=6)
    with k.at(-.935, .485, 0, rz=-9): k.box(-.005, 0, -.080, .003, .140, .080, 'pl#eceee8', r=.002, lm=0)
    # the cowl of the handlebar
    superloft(k, [(.345, 1.000, .010, .040), (.385, 1.012, .046, .098), (.450, 1.016, .060, .118), (.520, 1.000, .058, .108), (.570, .982, .044, .080), (.592, .974, .014, .036)], f, 24, 2.5); ell(k, (.548, .985, 0), (.046, .043, .080), 'gl#cfd8dd', 18, 10); [ell(k, (.518, .985, s * .098), (.030, .026, .028), 'gl#d8761c', 12, 7) for s in (-1, 1)]
    k.net(np.array([[(.356 + .03 * v, 1.030 + .030 * v, u * .072) for u in (-1, -.5, 0, .5, 1)] for v in (0, 1)]), blk, lm=0, two=True); 
    with k.at(.366, 1.050, 0, rz=58): k.cyl((0, 0, 0), (0, .008, 0), .038, 'gl#e6e6de', n=20); k.cyl((0, .008, 0), (0, .010, 0), .034, 'pl#1a1a1c', n=20)
    for s in (-1, 1):
        k.tube([tuple(q) for q in cr([(.430, 1.010, s * .10), (.405, 1.028, s * .19), (.365, 1.026, s * .275), (.335, 1.018, s * .335)], 3)], .0115, 'chrome', n=9); k.cyl((.362, 1.0255, s * .280), (.330, 1.0165, s * .350), .0165, 'mt#1b1b1d', n=12); k.box(.355, 1.005, s * .205, .400, 1.045, s * .255, blk, r=.010, lm=0); k.tube([(.402, 1.026, s * .225), (.418, 1.018, s * .285), (.382, 1.012, s * .355)], .0045, 'chrome', n=6)
        k.tube([tuple(q) for q in cr([(.380, 1.040, s * .232), (.408, 1.085, s * .252), (.402, 1.150, s * .272), (.396, 1.180, s * .285)], 3)], .0045, blk, n=6); ell(k, (.398, 1.205, s * .300), (.015, .040, .060), blk, 18, 10)
        with k.at(.3815, 1.205, s * .300, ry=-90): k.add([(0, 0, .0018)] + [(.050 * math.cos(a), .032 * math.sin(a), .0018) for a in np.linspace(0, 2 * np.pi, 21)], [[0, 0, 1]] * 22, np.zeros((22, 2)), [[0, i + 1, i + 2] for i in range(20)], 'steelm', lm=0)
    if basket:
        for y in (.70, .76, .82, .88, .94): t = (y - .70) / .24; a, b_ = .60 - .02 * t, .80 + .06 * t; z = .115 + .035 * t; k.tube([(a, y, -z), (b_, y, -z), (b_, y, z), (a, y, z), (a, y, -z)], .003, 'mt#2a2b2e', n=4)
        for u in np.linspace(-1, 1, 6): k.tube([(.80, .70, u * .115), (.86, .94, u * .150)], .003, 'mt#2a2b2e', n=4); k.tube([(.60, .70, u * .115), (.80, .70, u * .115)], .003, 'mt#2a2b2e', n=4)
        for u in np.linspace(.62, .80, 4): [k.tube([(u, .70, s * .115), (u + (u - .60) * .3 - .01, .94, s * .150)], .003, 'mt#2a2b2e', n=4) for s in (-1, 1)]
    k.solid((-.95, 0, -.34), (.95, 1.05, .34))
def loft_(k, S, mat, n=14):
    """a skin through ellipses across x: (x, y, half height, half width), smooth from one to the next"""
    superloft(k, S, mat, n, 2)
def dresser(k):
    """a low cabinet by the wall with an oval glass standing on it in a frame of carved black wood; two pictures over its left end"""
    m = 'blackw'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o}); b(-.46, .06, .0, .46, .70, .40, grain='x'); b(-.49, .70, -.0, .49, .735, .43, r=.010, grain='x'); b(-.44, 0, .02, .44, .06, .36, grain='x')
    for i in (-1, 0, 1): b(i * .30 - .142, .42, .40, i * .30 + .142, .67, .414, grain='x', lm=0); k.ball(i * .30, .545, .424, .011, 'mt#a8884a', 8, 6); b(i * .30 - .142, .09, .40, i * .30 + .142, .395, .414, grain='y', lm=0)
    for x, c in ((-.36, 'e6dcd0'), (-.27, 'c9a0a8'), (.33, 'd8d2c0')): k.lathe([(.001, .735), (.022, .735), (.024, .745), (.024, .82), (.012, .85), (.012, .875), (.001, .877)], 'gl#' + c, 14) if x < 0 else [k.box(x - .06, .735, .16, x + .06, .775, .26, 'gl#' + c, r=.006)]
    with k.at(.02, .735, .16, rx=-6):
        T_ = np.linspace(0, 2 * np.pi, 49); a, h = .215, .365; cy = .47; O = np.array([[(np.cos(t) * a, cy + np.sin(t) * h, .012)] for t in T_]); k.add([(0, cy, .012)] + [tuple(o[0]) for o in O[:-1]], [[0, 0, 1]] * 49, np.zeros((49, 2)), [[0, i + 1, (i + 1) % 48 + 1] for i in range(48)], 'mirror', lm=0)
        sec = [(.0, .012), (.012, .030), (.028, .034), (.044, .024), (.052, .004), (.050, -.012), (.0, -.012)]; k.net(np.array([[(np.cos(t) * (a + d), cy + np.sin(t) * (h + d), z) for d, z in sec] for t in T_])[:, ::-1], m, lm=0, two=True); g = rng(6)
        for i in range(26): x = g.normal(0, .055); k.ball(x, cy + h + .065 + (.085 - abs(x)) * g.uniform(.1, 1.), g.uniform(.0, .022), g.uniform(.014, .026), m, 8, 5, .9)
        for s in (-1, 1): k.tube([tuple(q) for q in cr([(s * .20, 0, 0), (s * .245, .10, .005), (s * .215, .22, .005), (s * .250, .34, .0)], 4)], .018, m, n=8); k.box(s * .245 - .05, 0, -.05, s * .245 + .05, .035, .07, m, r=.008); [k.ball(s * (.262 - .012 * i), cy - .16 + i * .11, .012, .020, m, 8, 5) for i in range(5)]
        k.box(-.25, .0, -.03, .25, .045, .03, m, r=.006)
    k.solid((-.48, 0, 0), (.48, .75, .43))
def roundtable(k, r=.44, h=.52):
    """a round low table of dark wood, its apron carved, on five bowed legs; a lace cloth and a red box on it"""
    m = 'blackw'; k.lathe([(.001, h - .030), (r - .05, h - .030), (r - .012, h - .026), (r, h - .016), (r, h - .008), (r - .010, h), (.001, h)], m, 44, lm=26); k.lathe([(r - .075, h - .115), (r - .055, h - .105), (r - .050, h - .032)], m, 40)
    for i in range(5):
        with k.at(ry=72 * i + 10): k.tube([tuple(q) for q in cr([(0, h - .05, r - .075), (0, h - .13, r - .045), (0, h - .26, r - .085), (0, .10, r - .120), (0, .035, r - .070), (0, .015, r - .045)], 3)], [.030, .032, .033, .031, .028, .025, .023, .021, .020, .020, .020, .021, .022, .022, .021, .018], m, n=8); k.box(-.10, h - .150, r - .072, .10, h - .105, r - .056, m, r=.006, lm=0)
    k.add(*(lambda t: ([(0, h + .0015, 0)] + [(.31 * math.cos(a), h + .0015, -.31 * math.sin(a)) for a in t], [[0, 1, 0]] * (len(t) + 1), [(.5, .5)] + [(.5 + .49 * math.cos(a), .5 + .49 * math.sin(a)) for a in t], [[0, i + 1, i + 2] for i in range(len(t) - 1)]))(np.linspace(0, 2 * np.pi, 41)), 'doily', lm=0); k.box(.08, h, .02, .34, h + .055, .20, 'gl#7a1a1c', r=.006); k.box(.075, h + .055, .015, .345, h + .068, .205, 'gl#8a2022', r=.005); k.solid((-r, 0, -r), (r, h, r))
# ── food ──
def chopsticks(k, x, z, a, y=.006):
    with k.at(x, y, z, ry=a): [k.box(-.115, 0, s * .0052 - .0032, .115, .0062, s * .0052 + .0032, 'mt#8a5a34', lm=0) for s in (-1, 1)]
def ricebowl(k, x, z, i=0):
    with k.at(x, 0, z): k.lathe([(.026, 0), (.028, .008), (.040, .016), (.056, .040), (.060, .055), (.058, .055), (.052, .040), (.034, .018), (.001, .014)], 'gl#eef1ef', 22); k.lathe([(.0585, .046), (.0597, .0485), (.0597, .0505)], 'gl#6a86a8', 22)
def heap(k, r, h, n, cs, sz, seed, shape='ball', y=.014, sq=.7):
    """a heap of small things on a plate"""
    g = rng(seed)
    for i in range(n):
        a = g.uniform(0, 6.283); q = r * math.sqrt(g.random()) * .92; hh = y + h * (1 - (q / r) ** 1.6) * g.uniform(.55, 1.); x, z = math.cos(a) * q, math.sin(a) * q; c = cs[int(g.integers(len(cs)))]; s = sz * g.uniform(.7, 1.25)
        if shape == 'ball': k.ball(x, hh, z, s, c, 7, 5, sq)
        elif shape == 'roll':
            b = g.uniform(0, 3.14); d = np.array([math.cos(b), g.uniform(-.12, .12), math.sin(b)]) * s * 1.9; k.tube([tuple(np.array([x, hh, z]) - d), tuple(np.array([x, hh, z])), tuple(np.array([x, hh, z]) + d)], [s * .62, s * .75, s * .62], c, n=8)
        elif shape == 'slice':
            with k.at(x, hh, z, ry=math.degrees(a), rx=g.uniform(-28, 10), rz=g.uniform(-14, 14)): k.lathe([(.001, 0), (s, 0), (s, s * .22), (.001, s * .22)], c, 12)
        else:
            with k.at(x, hh, z, ry=g.uniform(0, 180), rx=g.uniform(-24, 24), rz=g.uniform(-24, 24)): k.box(-s, -s * .45, -s * .7, s, s * .45, s * .7, c, r=s * .16, lm=0)
def lump(k, x, y, z, a, h, d, c, seed, n=(11, 6), rough=.16, ry=0):
    """a piece of something cooked: no two alike"""
    g = rng(seed); ph = g.uniform(0, 6.28, 6); u, v = np.meshgrid(np.linspace(0, 1, n[0]), np.linspace(0, 1, n[1])); t = u * 2 * np.pi; f = (v - .5) * np.pi; r = np.cos(f) ** .7 * (1 + rough * np.sin(t * 2 + ph[0] + v * 3) + rough * .8 * np.sin(t * 3 + ph[1] - v * 5) + rough * .5 * np.sin(t * 5 + ph[2] + v * 7)); P = np.stack([a * r * np.cos(t), h * np.sin(f) * (1 + rough * np.sin(t * 2 + ph[3])), -d * r * np.sin(t)], 2); P[-1] = P[-1].mean(0); P[0] = P[0].mean(0)
    with k.at(x, y, z, ry=ry): k.net(P, c, lm=0)
def mound(k, r, h, c, seed, y=.012, n=(29, 9), bump=.20, fine=1.):
    """a heap on a plate as one skin, bumpy"""
    g = rng(seed); u, v = np.meshgrid(np.linspace(0, 1, n[0]), np.linspace(0, 1, n[1])); t = u * 2 * np.pi; ph = g.uniform(0, 6.28, 20); q = (1 - v ** 1.15) * r * (1 + .10 * np.sin(t * 2 + ph[0]) + .07 * np.sin(t * 3 + ph[1])); X, Z = q * np.cos(t), -q * np.sin(t); b = 0
    for i in range(7): a = g.uniform(0, 3.14); w = fine * (70 + 32 * i); b = b + np.sin((X * math.cos(a) + Z * math.sin(a)) * w + ph[2 + i]) * np.sin((Z * math.cos(a) - X * math.sin(a)) * w * .8 + ph[10 + i]) * .8 ** i
    H = y + h * np.sin(np.clip(v * 1.7, 0, 1) * np.pi / 2) * (1 + bump * b * np.minimum(v * 4, 1)); P = np.stack([X, H, Z], 2); P[-1] = P[-1].mean(0); k.net(P, c, lm=0)
def lettuce(k, r, n, seed, y=.03, cs=('9fcf52', '8abf42', 'c6e68e', 'b2da68')):
    """leaves of lettuce thrown together: pale at the rib, green and ruffled at the edge"""
    g = rng(seed); u = np.linspace(-1, 1, 9); v = np.linspace(0, 1, 5); mound(k, r * .78, r * .42, 'leafy#6f9f36', seed, y, (17, 5), .3)
    for i in range(n):
        a = i * 2.4 + g.uniform(-.5, .5); q = r * .80 * math.sqrt((i + .5) / n); L = r * g.uniform(.46, .70); w = r * g.uniform(.26, .38); ph = g.uniform(0, 6.28, 3); G = []; up = g.uniform(15, 75) - 34 * i / n
        for t in v: ww = w * (.35 + .85 * math.sin(min(t * 1.2, 1) * 1.57)) * (1 - .30 * max(0, t - .8) / .2); G.append([(x * ww, t * L * (1 - .12 * x * x) + .05 * w * math.sin(x * 11 + ph[1]) * t, (.28 * L * t * t - .30 * w * (1 - x * x)) + .24 * w * t * math.sin(x * 9 + ph[0] + t * 5) * abs(x) ** .5) for x in u])
        with k.at(math.cos(a) * q, y + r * .46 * (1 - (q / r) ** 2) - .004, -math.sin(a) * q, ry=math.degrees(a) + 90 + g.uniform(-60, 60)):
            with k.at(rx=90 - up): k.net(np.array(G), 'leafy#' + cs[int(g.integers(4))], lm=0, two=True)
def dish(k, x, z, kind, r=.115):
    with k.at(x, 0, z):
        g = rng(int(abs(x * 1000)) + 7, int(abs(z * 1000))); sd = int(abs(x * 1000) + abs(z * 377))
        if kind in ('soup', 'broth'):
            k.lathe([(.05, 0), (.055, .012), (.095, .035), (.125, .075), (.128, .090), (.124, .090), (.115, .070), (.08, .035), (.001, .022)], 'gl#eaf0f0', 30); k.lathe([(.1262, .070), (.1284, .0755), (.1290, .082)], 'gl#6f93b8', 30); k.disc(.118, .074, 'gl#b88a4a' if kind == 'soup' else 'gl#c9bd94', 28); [k.ball(math.cos(a) * q, .074, math.sin(a) * q, .012, 'mt#' + c, 7, 5, .4) for a, q, c in zip(g.uniform(0, 6.28, 12), g.uniform(.02, .10, 12), ['6f9a3a', 'd9cfae', 'c9682a', '7fa84a'] * 3)]; k.tube([(.05, .080, 0), (.11, .105, .02), (.17, .135, .035)], [.007, .006, .007], 'steelm', n=6); return
        at_ = lambda q: (lambda a, b: (math.cos(a) * b, math.sin(a) * b))(g.uniform(0, 6.283), r * q * math.sqrt(g.random()))
        if kind in ('salad', 'curry'): k.lathe([(.04, 0), (.045, .010), (.080, .030), (.105, .060), (.107, .068), (.103, .068), (.07, .030), (.001, .02)], 'gl#eef0ec', 28); k.lathe([(.0945, .0405), (.1035, .0535)], 'gl#c98a96', 28)
        else: k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .016), (r, .021), (r * .985, .023), (r * .62, .007), (.001, .006)], 'gl#f1f1ec', 28); k.lathe([(r * .90, .0162), (r * .965, .0206)], 'gl#c98a8a', 28)
        if kind == 'salad': lettuce(k, .115, 24, sd, .045)
        elif kind == 'curry':                                                                   # dried bamboo shoots stewed with pork
            mound(k, .098, .040, 'mt#8a6526', sd, .044, bump=.22)
            for i in range(26): u, w = at_(.80); hh = .072 + .024 * (1 - (u * u + w * w) / .0074); lump(k, u, hh, w, g.uniform(.016, .030), .006, .008, 'mt#' + ('b48a34', '9a7228', 'c49c48', '6a4a1e', '7f7a34')[i % 5], sd + i, (7, 4), .2, g.uniform(0, 180))
        elif kind == 'bun': mound(k, r * .80, .050, 'mt#f4f5f0', sd, .010, (41, 12), .055, 2.1); [k.tube([tuple(q) for q in cr([(u, .050, w), (u + g.normal(0, .02), .062, w + g.normal(0, .02)), (u + g.normal(0, .035), .045, w + g.normal(0, .035))], 3)], .0022, 'mt#fafaf6', n=3, caps=False) for u, w in (at_(.5) for _ in range(9))]
        elif kind == 'gio':                                                                     # a pressed sausage cut into wedges, the cold slices laid round
            [k.net(np.array([[(math.cos(b) * q, .016 + .010 * (i % 2) + .004 * math.sin(b * 3 + i), math.sin(b) * q) for b in np.linspace(i * .785, i * .785 + 1.0, 5)] for q in (r * .30, r * .86)]), 'mt#' + ('e0a99c', 'd99a8e')[i % 2], lm=0, two=True) for i in range(8)]
            for i in range(7):
                u, w = at_(.42)
                with k.at(u, .030 + .012 * (i % 3), w, ry=g.uniform(0, 360), rx=g.uniform(-16, 16)): k.extrude([(0, 0), (.040, 0), (.031, .026)], 0, .020, 'mt#' + ('dcb0a6', 'e4beb2')[i % 2], lm=0, bottom=True)
        elif kind == 'cha': [lump(k, *(lambda q: (q[0], .022 + .022 * (1 - (q[0] ** 2 + q[1] ** 2) / (r * r)), q[1]))(at_(.72)), g.uniform(.016, .024), .010, .015, 'mt#' + ('c9a08a', 'b98a72', 'd8b49a')[i % 3], sd + i, (9, 5), .14, g.uniform(0, 180)) for i in range(13)]
        elif kind == 'nem': heap(k, r * .74, .040, 15, ['mt#a8662a', 'mt#8f4f1e', 'mt#b87a34'], .018, 7, 'roll', .020)
        elif kind == 'chicken': [lump(k, *(lambda q: (q[0], .022 + .030 * (1 - (q[0] ** 2 + q[1] ** 2) / (r * r)), q[1]))(at_(.72)), g.uniform(.020, .032), .012, g.uniform(.013, .019), 'mt#' + ('dcb866', 'e6cd94', 'cfa04a', 'ecdcb4')[i % 4], sd + i, (11, 6), .20, g.uniform(0, 180)) for i in range(16)]
        elif kind == 'mix':                                                                     # vegetables fried together: cauliflower, carrots, black fungus, a little green
            mound(k, r * .78, .022, 'mt#c9bb8c', sd, .010, bump=.2)
            for i in range(15): u, w = at_(.72); hh = .032 + .020 * (1 - (u * u + w * w) / (r * r)); c = 'mt#' + ('ece4cc', 'e4d8b8', 'f2ecda')[i % 3]; lump(k, u, hh, w, .017, .012, .016, c, sd + i, (13, 6), .30, i * 50)
            for i in range(8): u, w = at_(.80); lump(k, u, .044 - .012 * (u * u + w * w) / (r * r), w, .015, .0032, .011, 'mt#dd6f22', sd + 40 + i, (9, 4), .10, i * 70)
            for i in range(9): u, w = at_(.82); lump(k, u, .042 - .010 * (u * u + w * w) / (r * r), w, .017, .006, .012, 'mt#' + ('3a2a22', '4a3428')[i % 2], sd + 60 + i, (9, 4), .34, i * 40)
            for i in range(6): u, w = at_(.80); lump(k, u, .044, w, .012, .009, .010, 'mt#5f8a34', sd + 80 + i, (9, 5), .34, i * 40)
        elif kind == 'greens': [k.tube([(u - math.cos(b) * .026, .020 + .010 * (i % 3), w - math.sin(b) * .026), (u, .026 + .010 * (i % 3), w), (u + math.cos(b) * .026, .020 + .010 * (i % 3), w + math.sin(b) * .026)], .0048, 'mt#' + ('6f9a3a', '86b04c', '557f2c')[i % 3], n=6) for i, ((u, w), b) in enumerate((at_(.62), g.uniform(0, 3.14)) for _ in range(26))]
        elif kind == 'meat': [lump(k, *(lambda q: (q[0], .022 + .028 * (1 - (q[0] ** 2 + q[1] ** 2) / (r * r)), q[1]))(at_(.70)), g.uniform(.018, .026), .012, g.uniform(.013, .018), 'mt#' + ('5a2a18', '7a3f20', '48200f')[i % 3], sd + i, (9, 5), .22, g.uniform(0, 180)) for i in range(16)]
def glasscup(k, x, z, c='c98a2a', h=.095, r=.034):
    with k.at(x, 0, z): k.lathe([(.001, .008), (r * .84, .008), (r * .96, h * .62)], 'tea#' + c, 18); k.disc(r * .95, h * .62, 'tea#' + c, 18); k.lathe([(r * .80, 0), (r * .86, .003), (r, h), (r * .965, h), (r * .86, .010)], 'glassjar' if 'glassjar' in M else 'glass', 20)
def softbottle(k, x, z, c='2a0f0c', cap='c8202a', label='c22026', h=.23):
    with k.at(x, 0, z): k.lathe([(.001, 0), (.028, 0), (.033, .012), (.033, h * .42), (.030, h * .48), (.033, h * .56), (.033, h * .66), (.020, h * .82), (.0135, h * .90), (.0135, h * .94)], 'gl#' + c, 18); k.lathe([(.0155, h * .92), (.0155, h), (.001, h)], 'pl#' + cap, 14); k.lathe([(.0334, h * .30), (.0337, h * .31), (.0337, h * .58), (.0334, h * .59)], 'pa#' + label, 18)
def feast(k, w, d, L, seats, bottles=(), glasses=(), seed=1):
    """a table laid: L: (x, z, dish), seats: (x, z, which way the sticks lie)"""
    [dish(k, *q) for q in L]; g = rng(seed)
    for i, (x, z, a) in enumerate(seats): ricebowl(k, x, z, i); q = math.radians(a); chopsticks(k, x + math.cos(q) * .10, z - math.sin(q) * .10, a + 90 + g.uniform(-12, 12))
    [softbottle(k, *q) for q in bottles]; [glasscup(k, *q) for q in glasses]
# ── Tết ──
def kumquat(k, h=1.15, seed=4, tinsel=False):
    g = rng(seed); k.lathe([(.13, 0), (.15, .015), (.205, .20), (.225, .275), (.232, .29), (.212, .29), (.20, .26)], 'bluewhite', 32); k.disc(.205, .265, 'mt#4a3a2a', 24); k.tube([tuple(p) for p in cr([(0, .25, 0), (.03, .42, .012), (-.012, .58, -.01), (.0, .80, 0)], 3)], [.024, .023, .021, .019, .018, .017, .016, .014, .012, .010], 'bark', n=8); C = [(0, .26 + h * .55, 0)]
    for i in range(8): a = i * 2.4; y = .50 + i * .055; e = np.array([math.cos(a) * .24, y + .16, math.sin(a) * .24]); k.tube([(0, y, 0), tuple(e * [.5, 1, .5] + [0, .02 - .06, 0]), tuple(e)], [.010, .007, .004], 'bark', n=5)
    P, N = plants.blob(g, 170, (0, .27 + h * .50, 0), (.33, h * .42, .33), .35); P[:, [0, 2]] *= (1.12 - .55 * np.clip((P[:, 1:2] - .5) / h, 0, 1)); plants.cards(k, P, N, .20, 'fine', g, '#8fb06a'); P, N = plants.blob(g, 74, (0, .26 + h * .47, 0), (.36, h * .42, .36), .0); P[:, [0, 2]] *= (1.12 - .55 * np.clip((P[:, 1:2] - .5) / h, 0, 1)); [(k.ball(*q, .0205, 'gl#' + ('e8871f', 'ee9a2c', 'dd7618')[i % 3], 9, 6, 1.05)) for i, q in enumerate(P)]
    if tinsel: garland(k, [(math.cos(t * 9) * (.36 - .22 * t), .50 + t * .86, math.sin(t * 9) * (.36 - .22 * t)) for t in np.linspace(0, 1, 40)], ('d8dce2', 'c94a6a'), .016, 5)
    k.solid((-.23, 0, -.23), (.23, 1.0, .23))
def garland(k, path, cs, r, seed, dens=55):
    """tinsel: short bright strips standing off a string in all directions"""
    P = np.asarray(path, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = int(s[-1] * dens * 3); t = np.linspace(0, s[-1], n); Q = np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1); g = rng(seed); d = nrm(g.normal(0, 1, (n, 3))); e = nrm(np.cross(d, g.normal(0, 1, (n, 3)))) * .0022; o = d * (r * g.uniform(.6, 1.25, (n, 1)))
    for j, c in enumerate(cs): i = np.arange(j, n, len(cs)); V = np.stack([Q[i] - e[i], Q[i] + e[i], Q[i] + o[i] + e[i], Q[i] + o[i] - e[i]], 1).reshape(-1, 3); k.add(V, np.repeat(nrm(np.cross(e[i], o[i])), 4, 0), np.zeros((len(V), 2)), (np.array([[0, 1, 2], [0, 2, 3]])[None] + (np.arange(len(i)) * 4)[:, None, None]).reshape(-1, 3), 'tinsel#' + c, lm=0)
def grown(k, p, d, L, w, n, g, out, mat, spread=.55, up=.12):
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); m = p + d * L * .5 + g.normal(0, L * .05, 3); e = p + d * L + [0, L * .05, 0]; k.tube([tuple(q) for q in cr([p, m, e], 2)], [w, w * .90, w * .80, w * .72, w * .62], mat, n=7 if w > .008 else 4); out += [(m, d, w), (e, d, w)]
    if n:
        for _ in range(2 + (g.random() < .55)): grown(k, p + (e - p) * g.uniform(.45, 1.), d + g.normal(0, spread, 3) + [0, up, 0], L * g.uniform(.52, .80), w * .58, n - 1, g, out, mat, spread, up)
def peachbranch(k, h=1.5, seed=2, flowers_=260, mat='mt#4a3428', lean=(.05, 1, .08), w=.022, n=4, y=.34, jar=True):
    """a branch in blossom in a jar"""
    g = rng(seed); out = []
    if jar: k.lathe([(.12, 0), (.135, .01), (.175, .10), (.185, .20), (.150, .30), (.105, .355), (.118, .40), (.108, .40), (.09, .35), (.001, .345)], 'bluewhite', 32); k.solid((-.18, 0, -.18), (.18, .5, .18))
    grown(k, (0, y, 0), lean, h * .34, w, n, g, out, mat); tips_ = [q for q in out if q[2] < w * .5]
    for i in range(flowers_): p, d, _ = tips_[int(g.integers(len(tips_)))]; p = p - d * g.uniform(0, .10) + g.normal(0, .010, 3); c = ('e889a6', 'f0a8bc', 'dc6a90', 'f4c4d0')[int(g.integers(4))]; (petals(k, p, g.normal(0, 1, 3), .015, .006, 5, 'leafy#' + c, .1, .55, 1, seg=2) if g.random() < .62 else k.ball(*p, .0062, 'mt#d9547e', 5, 4, 1.2))
    return out
def wildpeach(k):
    """Tết 2012: a great limb of wild peach, grey with lichen and still nearly bare, bent across the corner over the doors; tinsel wound on it, red bows, small lanterns; its jar of blue and white under a red cloth, on a stand hung with gold"""
    g = rng(11); m = 'lichen'; k.box(-.17, 0, -.17, .17, .34, .17, 'blackw', r=.02); u, v = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 1, 7)); a = u * 2 * np.pi; k.disc(.205, .350, 'blackw', 32); k.lathe([(.18, .325), (.200, .328), (.205, .338), (.205, .350)], 'blackw', 32)
    k.lathe([(.12, .36), (.135, .37), (.185, .46), (.195, .54), (.165, .62), (.150, .645)], 'bluewhite', 32); r = .215 + .0 * v; r = .160 + .085 * np.sqrt(v) + .020 * np.sin(a * 9 + 1) * v; k.net(np.stack([np.cos(a) * r, .665 - .16 * v ** 1.6 - .015 * np.sin(a * 9 + 1) * v, -np.sin(a) * r], 2)[::-1], 'silk#c2181e', two=True); k.disc(.162, .666, 'silk#c2181e', 32)
    out = []; T = cr([(0, .60, 0), (-.01, .90, .01), (.05, 1.15, .03), (.02, 1.42, .05)], 3); k.tube([tuple(p) for p in T], [.040, .038, .036, .034, .033, .032, .031, .030, .029, .028], m, n=10); MAIN = [cr([(.05, 1.15, .03), (-.16, 1.45, .0), (-.42, 1.72, -.05), (-.80, 1.86, -.10), (-1.22, 1.84, -.12), (-1.60, 1.70, -.10)], 4), cr([(.02, 1.42, .05), (.10, 1.70, .12), (.18, 1.98, .20), (.20, 2.30, .26)], 4), cr([(.03, 1.30, .04), (-.10, 1.72, .10), (-.30, 2.10, .16), (-.62, 2.38, .18)], 4), cr([(.05, 1.18, .03), (.22, 1.42, .26), (.30, 1.70, .52), (.26, 1.96, .80)], 4)]
    for P, w in zip(MAIN, (.030, .024, .022, .022)):
        k.tube([tuple(p) for p in P], list(np.linspace(w, w * .34, len(P))), m, n=8)
        for i in range(2, len(P), 2): d = nrm(P[i] - P[i - 1]); [grown(k, P[i], d * .6 + g.normal(0, .8, 3) + [0, .45, 0], g.uniform(.16, .34), w * .40, 2, g, out, m, .6, .22) for _ in range(2)]
    tips_ = [q for q in out if q[2] < .008]
    for i in range(110): p, d, _ = tips_[int(g.integers(len(tips_)))]; p = p + g.normal(0, .008, 3); (petals(k, p, g.normal(0, 1, 3), .013, .006, 5, 'leafy#' + ('f0b4c4', 'e898b0', 'f6d4dc')[i % 3], .1, .55, 1, seg=2) if i % 3 == 0 else k.ball(*p, .0055, 'mt#b8486a', 5, 4, 1.2))
    garland(k, MAIN[0] + [0, -.03, .01], ('4a7ac8', 'd4dbe6', '8a4ab8', '3aa0a8'), .036, 3, 70); garland(k, np.concatenate([T[4:], MAIN[1][2:8]]) + [.01, 0, .03], ('4a7ac8', 'd4dbe6', 'c8a23a', '3a9a5a'), .034, 4, 60); garland(k, [(-.62, 1.79, -.06), (-.66, 1.62, -.04), (-.65, 1.44, -.03), (-.68, 1.30, -.02)], ('4a7ac8', 'd4dbe6', '8a4ab8'), .038, 5, 80)
    for i, (P, t) in enumerate(((MAIN[0], 10), (MAIN[0], 16), (MAIN[2], 7), (MAIN[2], 11), (MAIN[1], 9), (MAIN[3], 8), (MAIN[0], 19), (MAIN[2], 12))):
        x, y, z = P[min(t, len(P) - 1)]; y -= .04
        if i % 3 == 0: TO.ell(k, (x, y - .07, z), (.028, .024, .028), 'gl#c81c1c', 12, 8); k.cyl((x, y - .048, z), (x, y - .040, z), .012, 'gl#d9b04a', n=8); k.cyl((x, y - .100, z), (x, y - .092, z), .012, 'gl#d9b04a', n=8); wire(k, [(x, y + .02, z), (x, y - .045, z)], 'c81c1c', .001); [k.tube([(x + s * .004, y - .10, z), (x + s * .006, y - .16, z)], .0018, 'mt#c81c1c', n=3) for s in (-1, 0, 1)]
        elif i % 3 == 1: [k.net(np.array([[(x + s * (.004 + .012 * q) + o, y - .15 * q, z + .006 * math.sin(q * 6 + i)) for o in (-.007, .007)] for q in np.linspace(0, 1, 6)]), 'silk#d01c20', two=True) for s in (-1, 1)]; [petals(k, (x, y, z), (s, .3, .3), .020, .030, 2, 'silk#d01c20', .6, .5, 1, seg=2) for s in (-1, 1)]
        else: k.box(x - .022, y - .16, z - .003, x + .022, y - .04, z + .003, 'pa#cf1c1a', r=.002); k.box(x - .014, y - .145, z + .0031, x + .014, y - .055, z + .0036, 'pa#e0b03a', lm=0); wire(k, [(x, y + .02, z), (x, y - .04, z)], 'c81c1c', .001); k.tube([(x, y - .16, z), (x, y - .23, z)], .003, 'mt#c81c1c', n=4)
    k.solid((-.2, 0, -.2), (.2, .9, .2))
def apricot(k, h=.9):
    """a small dry tree in a white pot, buds only (Tết 1999)"""
    k.lathe([(.09, 0), (.12, .06), (.15, .15), (.142, .15), (.11, .07)], 'bluewhite', 26); k.disc(.135, .13, 'mt#5a4a38', 22); g = rng(21); out = []; k.tube([tuple(p) for p in cr([(0, .12, 0), (.03, .22, 0), (-.02, .32, .01), (.01, .44, 0)], 3)], [.022, .020, .019, .018, .017, .016, .015, .014, .013, .012], 'mt#6a543c', n=7); [grown(k, (.0, .36 + .02 * i, 0), (math.cos(i * 1.3), 1.4, math.sin(i * 1.3)), h * .28, .008, 3, g, out, 'mt#7a6246', .42, .30) for i in range(6)]; [k.ball(*(p + g.normal(0, .006, 3)), .0055, 'mt#d9c89a', 5, 4, 1.2) for p, d, w in out if w < .004]
