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
# ── the front doors: four leaves that fold in pairs, a row of lights over them ──
def leaf_(k, w, h, mat='doorw', t=.042, scroll='doorscroll', g=None, lever=0, brass=True, pane=True):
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
    pane and k.quad((s, g0, 0), (w - s, g0, 0), (w - s, g1, 0), (s, g1, 0), 'glass', lm=0); scroll and pq(k, s + .004, g0 + .004, w - s - .004, g1 - .004, -.012, scroll, lm=0)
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
def frontdoors(k, DR, LEAF, west=False, ajar=False):
    """four leaves in pairs that meet in the middle, a row of lights over them. One pair is folded away against its jamb: the eastern one, or (west) the western. ajar: the glazed light of the easternmost leaf, a small casement of its own, stands open into the room (Tết 2012)"""
    a0, a1, y0, y1 = DR; f = .05; m = 'doorw'; b = lambda *q, **o: k.box(*q, m, r=.004, **o); zf = (-.13, -.02)
    b(a0, 0, zf[0], a0 + f, y1, zf[1], grain='y'); b(a1 - f, 0, zf[0], a1, y1, zf[1], grain='y'); b(a0 + f, y1 - f, zf[0], a1 - f, y1, zf[1], grain='x'); b(a0 + f, LEAF, zf[0], a1 - f, LEAF + .07, zf[1] + .012, grain='x'); w = (a1 - a0 - 2 * f) / 4
    k.box(a0 - .035, 0, -.021, a0 + .012, y1 + .035, .012, m, r=.006, grain='y'); k.box(a1 - .012, 0, -.021, a1 + .035, y1 + .035, .012, m, r=.006, grain='y'); k.box(a0 + .012, y1 - .012, -.021, a1 - .012, y1 + .035, .012, m, r=.006, grain='x')          # its architrave in the room
    for i in range(4):
        x = a0 + f + i * w; b(x + .004, LEAF + .074, -.105, x + .044, y1 - f - .003, -.062, grain='y'); b(x + w - .044, LEAF + .074, -.105, x + w - .004, y1 - f - .003, -.062, grain='y'); b(x + .044, LEAF + .074, -.105, x + w - .044, LEAF + .108, -.062, grain='x'); b(x + .044, y1 - f - .037, -.105, x + w - .044, y1 - f - .003, -.062, grain='x')
        k.quad((x + .044, LEAF + .108, -.083), (x + w - .044, LEAF + .108, -.083), (x + w - .044, y1 - f - .037, -.083), (x + .044, y1 - f - .037, -.083), 'glass', lm=0); pq(k, x + .046, LEAF + .110, x + w - .046, y1 - f - .039, -.095, 'transom', lm=0)
    for i in ((2, 3) if west else (0, 1)):
        with k.at(a0 + f + i * w + .002, .006, -.06): leaf_(k, w - .004, LEAF - .01, pane=not (ajar and i == 3))
    if ajar:
        with k.at(a1 - f - .060, .955, -.030, ry=-76): q, h, t = w - .148, 1.265, .044; [k.box(x, 0, -.014, x + t, h, .014, m, r=.003, lm=0, grain='y') for x in (0, q - t)]; [k.box(t, y, -.014, q - t, y + t, .014, m, r=.003, lm=0, grain='x') for y in (0, h - t)]; k.quad((t, t, 0), (q - t, t, 0), (q - t, h - t, 0), (t, h - t, 0), 'glass', lm=0)
    # what the leaves and the lights close against, so that no day comes in round them
    [b(x - .013, LEAF + .06, -.122, x + .013, y1 - f, -.100, grain='y') for x in (a0 + f + w, a0 + f + 2 * w, a0 + f + 3 * w)]; b(a0 + f - .002, LEAF + .060, -.122, a1 - f + .002, LEAF + .088, -.100, grain='x'); b(a0 + f - .002, y1 - f - .018, -.122, a1 - f + .002, y1 - f + .002, -.100, grain='x'); [b(x, LEAF + .06, -.122, x + .018, y1 - f, -.100, grain='y') for x in (a0 + f - .002, a1 - f - .016)]
    b(a0 + f - .002, LEAF - .022, -.122, a1 - f + .002, LEAF + .004, -.092, grain='x'); b(a0 + f - .002, 0, -.122, a0 + f + .016, LEAF, -.092, grain='y')
    with k.at(a0 + f + (3 if west else 1) * w, .006, -.032): astragal(k, LEAF - .012)
    # the pair folded away: the outer leaf stands on its jamb, the inner one lies back upon it
    j, d = (a0 + f, 1) if west else (a1 - f, -1)
    with k.at(j + d * .030, .006, -.045, ry=-90): leaf_(k, w - .004, LEAF - .01)
    with k.at(j + d * .082, .006, -.045 + w, ry=90): leaf_(k, w - .004, LEAF - .01, lever=1)
    for y in (.32, 1.05, 1.80): k.cyl((j + d * .056, y, w - .045), (j + d * .056, y + .09, w - .045), .007, 'mt#8a7a5a', n=8, lm=0)
    c0 = (a0 + f + 2 * w, a1) if west else (a0, a0 + f + 2 * w); k.solid((c0[0], 0, -.14), (c0[1], LEAF, .02)); k.solid((min(j, j + d * .11), 0, -.06), (max(j, j + d * .11), LEAF, w)); k.box(a0, -.001, -.2, a1, .012, .0, 'stone', skip='y')
# The long room is no true rectangle. Its eastern wall is straight; the western one stands 2.90 m from it at the front doors, comes in to 2.79 m at the pilaster half way and goes out again behind it to 3.0 m at the back
# (thirty-five photographs of 1995-2014 solved together: the corner by the doors in three of them, the pilaster's edge in two, the joints of the floor beside the wall in two).
PIL = (3.67, 3.89, .151); FACE = -1.160; WESTWALL = ((0., -1.395), (PIL[0], -1.284)), ((PIL[1], -1.298), (8.07, -1.500))      # the pilasters: from, to, how far the eastern one stands out; where the western one's face is; the wall before and behind it
def wx(z): (z0, a), (z1, b) = WESTWALL[int(z > 3.78)]; return a + (b - a) * (z - z0) / (z1 - z0)
def onwest(k, z, y=0., off=0.):
    """with its back to the western wall of the long room as that runs: x north along the wall, z out into the room"""
    (z0, a), (z1, b) = WESTWALL[int(z > 3.78)]; return k.at(wx(z) + off, y, z, ry=90 + math.degrees(math.atan((b - a) / (z1 - z0))))
def flatpoly(k, C, y, mat, lm, up=True, uv=None):
    """a level sheet on the corners C (x, z; clockwise as one looks down on it, each seen from the first), one piece of light; uv: what lies where (x, z → its own metres)"""
    C = np.asarray(C, float); n = len(C); U = np.array([uv(*c) for c in C]) if uv else np.stack([C[:, 0], -C[:, 1]], 1); T = [[0, i + 1, i] for i in range(1, n - 1)]
    if not up: T = [t[::-1] for t in T]
    k.add(np.stack([C[:, 0], np.full(n, y), C[:, 1]], 1), [(0, 1. if up else -1., 0)] * n, U, T, mat, np.stack([C[:, 0], -C[:, 1]], 1) if up else C, lm)
def inset(C, d):
    """the corners C (north-west, north-east, south-east, south-west) moved in by d from every side"""
    C = np.asarray(C, float); E = np.roll(C, -1, 0) - C; E /= np.linalg.norm(E, axis=1)[:, None]; N = np.stack([-E[:, 1], E[:, 0]], 1); O = []
    for i in range(4): p, e, q, f = C[i - 1] + N[i - 1] * d, E[i - 1], C[i] + N[i] * d, E[i]; t = np.linalg.solve(np.array([e, -f]).T, q - p)[0]; O.append(p + e * t)
    return np.array(O)
def cornice4(k, C, y, P=None, mat='pt#f1efe6'):
    """plaster run round the head of a room of any four corners (north-west, north-east, south-east, south-west) in steps, mitred"""
    P = P or CORNICE; I = {d: inset(C, d) for d, _ in P}
    for i in range(4):
        n = max(2, int(round(np.linalg.norm(np.roll(np.asarray(C, float), -1, 0)[i] - C[i]) / .30))); t = np.linspace(0, 1, n)[:, None]; row = lambda d, h: np.insert(I[d][i] * (1 - t) + I[d][(i + 1) % 4] * t, 1, y - h, 1)
        for (d0, h0), (d1, h1) in zip(P[:-1], P[1:]): k.net(np.array([row(d0, h0), row(d1, h1)]), mat, lm=0)
CORNICE = [(0, .196), (.016, .196), (.016, .180), (.040, .160), (.052, .134), (.052, .120), (.085, .112), (.085, .098), (.118, .082), (.145, .050), (.150, .036), (.190, .036), (.190, .018), (.225, .018), (.225, 0)]
def tubelamp(k, L=1.23, y=0, on='tube'):
    """a tube on its batten, against a wall: from x 0 to L (its edges sharp: an eased one along the wall came out as a thin dark line)"""
    k.box(0, y, 0, L, y + .045, .038, 'white', skip='z'); [k.box(x, y - .012, .008, x + .02, y + .03, .062, 'white', r=.004) for x in (0, L - .02)]; k.cyl((.02, y + .008, .052), (L - .02, y + .008, .052), .0135, on, n=12, caps=False); k.lamp(on, 2, (.02, y + .008, .052), (L - .04, 0, 0), r=.0135)
# ── the mirror and its stand ──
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
    """the pale vase with brown lines run over it that stood by the mirror for years; what was in it: gladioli (Tết 2002); a white one with two ears and chrysanthemums (summer 1998)"""
    if body == 'crackle':
        k.lathe([(.055, 0), (.060, .006), (.082, .03), (.104, .065), (.112, .10), (.108, .135), (.090, .165), (.066, .185), (.055, .20)], 'crackle', 32); k.lathe([(.055, .20), (.053, .215), (.056, .25), (.068, .30), (.076, .325), (.074, .33), (.062, .30), (.050, .25), (.046, .21), (.001, .205)], 'gl#e2c78a', 32)
    else:
        k.lathe([(.070, 0), (.072, .02), (.050, .045), (.062, .08), (.092, .15), (.094, .22), (.066, .285), (.060, .31), (.082, .36), (.080, .365), (.054, .31), (.05, .26)], 'gl#eef0ec', 30); [k.tube(cr([(s * .070, .325, 0), (s * .115, .30, 0), (s * .125, .24, 0), (s * .090, .20, 0)]), .008, 'gl#eef0ec', n=8) for s in (-1, 1)]; k.lathe([(.068, .280), (.0705, .286), (.068, .292)], 'cl#c8202c', 24); [k.net(np.array([[(x + dx, .286 - .16 * t + .02 * math.sin(t * 7 + x * 60), .070 + .012 * math.sin(t * 5)) for dx in (-.008, .008)] for t in np.linspace(0, 1, 7)]), 'cl#c8202c', two=True) for x in (-.018, .02)]
    if kind == 'glad': gladioli(k, 9, .66, .32, ('f0d83a', 'e8cf2e', 'f4e26a'), 3)
def earedvase(k):
    """the white vase with two ears of the corner by the doors, 25 cm high, a painted spray on its belly (1995 and again 2002)"""
    k.lathe([(.001, .002), (.044, 0), (.046, .010), (.034, .026), (.040, .048), (.066, .090), (.073, .128), (.066, .162), (.047, .192), (.041, .208), (.053, .232), (.061, .248), (.058, .250), (.046, .226), (.036, .206), (.001, .150)], 'gl#eceee9', 28)
    for s in (-1, 1): k.tube([tuple(q) for q in cr([(s * .052, .226, 0), (s * .086, .222, 0), (s * .094, .186, 0), (s * .078, .164, 0), (s * .090, .140, 0), (s * .080, .122, 0), (s * .066, .132, 0)], 3)], .0062, 'gl#eceee9', n=7)
    [petals(k, (math.sin(a) * .0715, y, math.cos(a) * .0715), (math.sin(a), .1, math.cos(a)), .012, .002, 5, 'gl#c88a86', .1, .6, 1, seg=1) for a, y in ((.25, .118), (-.20, .140), (.02, .096))]
def cornertable(k, tel=True):
    """a small table of blond wood beside the doors, its back to their wall: 37 cm wide, 40 deep, its front round, 1 m high, two boards more below on turned legs (1995, 2002). From the middle of its back, z into the room"""
    m = 'blondw'; Q = [(-.185, 0), (.185, 0), (.185, .165), (.172, .245), (.135, .318), (.075, .375), (0, .397), (-.075, .375), (-.135, .318), (-.172, .245), (-.185, .165)]
    for y in (.16, .455, .755, .978): k.extrude(Q, y, y + .022, m, lm=20, bottom=True)
    for x, z in ((-.160, .024), (.160, .024), (-.150, .205), (.150, .205), (-.015, .368)):
        with k.at(x, 0, z): k.lathe([(.001, 0), (.012, 0), (.016, .02), (.013, .06), (.013, .16), (.0165, .19), (.012, .22), (.0125, .30), (.0165, .32), (.0125, .34), (.013, .455), (.0165, .49), (.012, .52), (.0125, .60), (.0165, .62), (.0125, .64), (.013, .755), (.0165, .79), (.0125, .82), (.0165, .87), (.0125, .90), (.013, .978)], m, 9)
    if tel:
        with k.at(.02, .777, .17, ry=-14): k.box(-.085, 0, -.10, .085, .040, .10, 'pl#e6e4dc', r=.012); k.box(-.088, .040, -.095, -.040, .072, .095, 'pl#dedcd3', r=.013); [k.box(-.012 + i * .026, .040, -.04 + j * .024, .006 + i * .026, .044, -.024 + j * .024, 'pl#8a8c90', lm=0) for i in range(3) for j in range(4)]
    k.solid((-.185, 0, 0), (.185, 1.0, .397))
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
def rosehead(k, o, d, r, c, m=8):
    """a rose half open: three cups one in another, their lips waved, the innermost shut (m under 8: one of many in a bunch, drawn without its underside)"""
    o, d = np.asarray(o, float), nrm(np.asarray(d, float)); u = nrm(np.cross(d, [.3, .2, 1.])); v = np.cross(d, u); A = np.linspace(0, 2 * np.pi, m)
    for h, q, t in ((-.55, 1., 0.), (-.25, .74, .5), (.05, .48, 1.1)): k.net(np.array([[tuple(o + d * r * (y + (.07 * math.sin(a * 3 + t * 5) if w > q * .9 else 0)) + (u * math.cos(a + t) + v * math.sin(a + t)) * r * w * (1 + .10 * math.sin(a * 3))) for a in A] for y, w in ((h - .3, q * .30), (h + .20, q * .92), (h + .62, q), (h + .84, q * 1.10 if q == 1. else q * .84))[m < 8:]]), 'leafy#' + c, two=True)
    k.ball(*(o + d * r * .42), r * .30, 'leafy#' + c, *((6, 4) if m > 7 else (5, 3)), 1.25)
def roses(k, n, h, sp, y, cs, seed=8, leaf='#5f8a52', r=.034):
    g = rng(seed, n)
    for i in range(n):
        a = i * 2.4; q = sp * math.sqrt((i + .5) / n); e = np.array([math.cos(a) * q, y + h * (1.0 - .45 * (q / sp) ** 2) * g.uniform(.92, 1.06), math.sin(a) * q]); k.tube([(0, y - .1, 0), tuple(e * [.45, 1, .45] * [1, .6, 1] + [0, y * .3, 0]), tuple(e)], .003, 'mt#4f7a40', n=5); d = nrm(np.array([math.cos(a) * q * 2.6, 1., math.sin(a) * q * 2.6]) + g.normal(0, .12, 3)); rosehead(k, e + d * r * .3, d, r, cs[i % len(cs)], 9)
        petals(k, e - d * .004, d, r * .5, r * .5, 5, 'leafy#4f7a3a', .5, .3)
    P, N = plants.blob(g, 60, (0, y + h * .38, 0), (sp * .8, h * .40, sp * .8), .5); plants.cards(k, P, N, .17, 'broad', g, leaf)
# ── the carved set of dark wood ──
def lowered(prof, top): return np.array([(z, y if y <= .36 else .36 + (y - .36) * (top - .36) / .505) for z, y in prof])                 # a back drawn 86.5 cm high, brought to another height
def clothsofa(k, seats, arm=(1, 1), W_=.60, D=.88, top=.838):
    """the big sofa of dark blue-green cloth: high backs with a double seam run down them, fat cushions, arms rolled over"""
    w = seats * W_; c = 'navy'
    k.box(-w / 2, .05, -D / 2 + .06, w / 2, .24, D / 2 - .05, c, r=.03, lm=26); [k.box(x - .03, 0, z - .03, x + .03, .06, z + .03, 'black', lm=0) for x in (-w / 2 + .08, w / 2 - .08) for z in (-D / 2 + .12, D / 2 - .12)]
    prof = cr([(-.44, .22), (-.455, .50), (-.445, .72), (-.400, .835), (-.325, .865), (-.250, .835), (-.205, .74), (-.180, .60), (-.165, .45), (-.160, .36)], 3); prof = lowered(prof, top); v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]
    for i in range(seats):
        x0 = -w / 2 + i * W_; U = np.linspace(0, 1, 9); e = 1 - .45 * np.abs(2 * U - 1) ** 7; rows = []; uv = []
        for u, q in zip(U, e): rows.append([(x0 + W_ * u, y * (1 - .018 * (1 - q)), z - .020 * (1 - q) * (1 if z > -.32 else -1)) for z, y in prof]); uv.append([(u, 1 - f_) for f_ in np.clip((v - v[9]) / (v[-1] - v[9]), 0, 1)])
        k.net(np.array(rows)[:, 9:], 'sofaback', lm=30, uv=np.array(uv)[:, 9:]); k.net(np.array(rows)[:, :10], c, lm=30)      # (the seams run on over the crest: the picture's first 13 %)
        P = cr([(-.17, .375), (-.10, .420), (.10, .432), (.28, .424), (.375, .390), (.405, .330), (.395, .26), (.36, .235)], 3); rows = [[(x0 + W_ * u, y * (1 - .03 * (1 - q)) , z * (1 - .02 * (1 - q))) for z, y in P] for u, q in zip(U, e)]; k.net(np.array(rows), c, lm=30)
    for s, on in zip((-1, 1), arm):
        x = s * w / 2
        if on:
            with k.at(x + s * .115, 0, 0):
                A = cr([(-.115, .05), (-.115, .30), (-.125, .40), (-.108, .465), (-.050, .500), (.050, .500), (.108, .465), (.125, .40), (.115, .30), (.115, .05)], 4); Z = [(-.40, 1.), (.28, 1.), (.355, .985), (.400, .94), (.425, .86)]; G = np.array([[(p[0] * q, p[1] * (1 - (1 - q) * .35), z) for p in A] for z, q in Z]); k.net(G if s > 0 else G, c, lm=26, two=True); b_ = np.r_[[G[0].mean(0)], G[0]]; k.add(b_, [[0, 0, -1]] * len(b_), b_[:, :2], [[0, i + 2, i + 1] for i in range(len(b_) - 2)] + [[0, 1, len(b_) - 1]], c, lm=0); e_ = G[-1]; ce = e_.mean(0) * [1, 1, 1]; k.add(np.r_[[ce], e_], [[0, 0, 1]] * (len(e_) + 1), np.r_[[ce], e_][:, :2], [[0, i + 1, i + 2] for i in range(len(e_) - 1)] + [[0, len(e_), 1]], c, lm=0)
                q_ = np.linspace(0, 2 * np.pi, 25); O_ = lambda f, z: [(ce[0] + math.sin(a) * .066 * f, ce[1] + .035 + math.cos(a) * .118 * f, z) for a in q_]; k.net(np.array([O_(1.10, .4265), O_(1.0, .4315), O_(.90, .4275)]), c, lm=0, two=True); k.net(np.array([O_(.90, .4275), O_(.45, .4330), O_(.02, .4345)]), 'navy', lm=0, two=True)
        else: Q_ = np.r_[P * [.991, .9865], [(-.17, .235)]]; k.add([(x, y, z) for z, y in Q_], [[s, 0, 0]] * len(Q_), [(z, y) for z, y in Q_], [[0, i, i + 1][::s] for i in range(1, len(Q_) - 1)], c, lm=0)
        E_ = [(z - .009 * (1 if z > -.32 else -1), y * (1 - .018 * .45)) for z, y in prof]; k.add([(x, y, z) for z, y in E_], [[s, 0, 0]] * len(E_), E_, [[0, i, i + 1][::s] for i in range(1, len(E_) - 1)], c, lm=0)
    k.solid((-w / 2 - (.23 if arm[0] else 0), 0, -D / 2), (w / 2 + (.23 if arm[1] else 0), .8, D / 2))
def cornerseat(k, c, D, ez):
    """the cushion of the corner: as high as its neighbours where it meets them, sinking toward the two backs, its open sides going down in the joints"""
    S = lambda t: np.interp(t, [-.200, -.170, -.135, -.100, -.040, .040], [.350, .375, .402, .420, .4275, .432]); X = np.r_[-.200, -.170, -.135, -.100, -.040, np.linspace(.06, D / 2 - .065, 4), D / 2 - .030, D / 2 - .012, D / 2 - .003]; Z = np.r_[[z for z in (-.200, -.170, -.135, -.100, -.070, .06, .18, .30) if z < ez - .055], ez - .050, ez - .026, ez - .010, ez - .002]
    low = lambda d: float(np.interp(d, [.002, .010, .026, .050], [.011, .0060, .0022, 0])); G = np.array([[(x, min(S(x), S(z)) - max(low(D / 2 - x), low(ez - z)), z) for z in Z] for x in X])
    k.net(G, c, lm=30); [k.net(np.array([E, E * [1, 0, 1] + [0, .235, 0]]), c, lm=0) for E in (G[-1], G[::-1, -1])]; k.box(D / 2 - .010, .05, ez - .010, D / 2 + .010, .405, ez + .010, c, lm=0)      # (where three cushions meet)
    # past the corner one stretch runs on along the side of the other: there its seat has no rounded front, it goes flat up to the joint, and its rounding begins where it comes out beside its neighbour
    F = [(-.178, .4259), (-.150, .4244), (-.120, .4240), (-.090, .4243), (-.060, .4247), (-.035, .4238), (-.016, .4205), (-.0025, .413)][::-1]; own = lambda x: float(np.interp(x, [.262, .28, .33, .375, .405, .407], [.4259, .424, .411, .390, .330, .235])) - .0012      # (own: the rounded front it has further on)
    Q = np.array(cr([(-.17, .375), (-.10, .420), (.10, .432), (.28, .424), (.375, .390), (.405, .330), (.395, .26), (.36, .235)], 3)) * [.991, .9865]; Q = Q[:Q[:, 0].argmax() + 1]; its = lambda z: float(np.interp(z, Q[:, 0], Q[:, 1], right=.235))      # (its: that of its neighbour)
    if ez < .16:
        G = np.array([[(D / 2 + x, max(own(D / 2 + x), min(y - .5 * low(z), its(z))), ez + z) for x, y in F] for z in (.003, .010, .026, .050, .12, .20, .27, .31, .345, .370, .385, .394, .399, .4015)]); k.net(G, c, lm=0); E = G[:, 0]; k.net(np.stack([E * [1, 0, 1] + [.0005, .20, 0], E + [.0005, 0, 0]], 1), c, lm=0, two=True)
def sofacorner(k, D=.88, ez=.44, top=.838):
    """the corner piece between two stretches: its back runs round behind; ez: how far its second side reaches"""
    c = 'navy'; k.box(-D / 2 + .02, .05, -D / 2 + .02, D / 2, .24, ez, c, r=.03); cornerseat(k, c, D, ez)
    prof = cr([(-.44, .22), (-.455, .50), (-.445, .72), (-.400, .835), (-.325, .865), (-.250, .835), (-.205, .74), (-.180, .60), (-.165, .36)], 3); prof = lowered(prof, top); R_ = []; e = lambda q: [(z - .020 * (1 - q) * (1 if z > -.32 else -1), y * (1 - .018 * (1 - q))) for z, y in prof]
    R_ = [[(x, y, z) for z, y in e(q)] for x, q in ((D / 2 + .004, .55), (D / 2 - .03, .82), (D / 2 - .075, .94), (D / 2 - .15, .995))]      # its ends are drawn in as those of the stretches are
    short = ez < .16      # (where the second stretch begins at once, the round itself is drawn in at its end)
    for a, q in ((0, 1), (15, 1), (30, 1), (45, 1), (60, 1), (75, .97 if short else 1), *(((83, .84),) if short else ()), (90, .55 if short else 1)): t = math.radians(a); f = 1.0 + .16 * math.sin(2 * t); R_.append([(math.sin(t) * z * f, y, math.cos(t) * z * f) for z, y in e(q)])
    R_ += [[(z, y, ez + .004) for z, y in e(.55)]] if short else [[(z, y, x - D / 2 + ez) for x, y, z in r] for r in R_[3::-1]]; k.net(np.array(R_)[::-1], c, lm=30); k.solid((-D / 2, 0, -D / 2), (D / 2, .8, ez))
    for E, n_ in ((R_[0], (1, 0, 0)), (R_[-1], (0, 0, 1))): E = np.array(E) - np.array(n_) * .002; k.add(E, [n_] * len(E), np.zeros((len(E), 2)), [[0, i, i + 1] for i in range(1, len(E) - 1)], c, lm=0)      # what one sees in the joint with the next stretch
def pouffe(k, w=.46, h=.42, c='pl#22252a'):
    """the square stool of soft black leatherette, dull, its corners round, its lid swelling a little"""
    A = np.linspace(0, 2 * np.pi, 41); S = lambda q, y, e=5.: [(np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / e) * q, y, -np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / e) * q) for a in A]; W_ = w / 2
    k.net(np.array([S(W_ - .020, .012), S(W_ - .010, .030), S(W_ - .008, h - .150), S(W_ - .012, h - .134)]), c, lm=0); k.net(np.array([S(W_ - .014, h - .132), S(W_ - .002, h - .126), S(W_, h - .110), S(W_, h - .045), S(W_ - .008, h - .024), S(W_ - .028, h - .010), S(W_ * .62, h - .001), S(W_ * .30, h), S(.002, h)]), c, lm=24)
    k.net(np.array([S(W_ - .016, h - .136), S(W_ - .013, h - .130)]), 'mt#0b0c0e', lm=0); k.solid((-W_, 0, -W_), (W_, h, W_))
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
def padded(k, poly, rows, c, mid=.004):
    """a pad with its edge rolled smoothly: rows = [(inset, height), …] from the rim inwards, its middle swelling by mid (and shaded as if flat: an outline drawn in to a point would shine like a hipped roof); poly anticlockwise as seen from +z"""
    import things; R_ = [np.c_[things.inset(poly, d) if d else np.asarray(poly, float), np.full(len(poly), z)] for d, z in rows]; k.net(np.array([np.r_[r, r[:1]] for r in R_]), c, lm=0); a = R_[-1]; o = a.mean(0) + [0, 0, mid]; b = o + (a - o) * [.6, .6, 0] - [0, 0, mid * .36]; n = len(a); i = np.arange(n); j = (i + 1) % n
    k.add(np.r_[a, b, [o]], [(0, 0, 1)] * (2 * n + 1), np.r_[a, b, [o]][:, :2], np.r_[np.stack([i, j, j + n], 1), np.stack([i, j + n, i + n], 1), np.stack([i + n, j + n, np.full(n, 2 * n)], 1)], c, lm=0)
ROLL = lambda h: [(0, 0), (0, h * .35), (.0015, h * .58), (.0055, h * .78), (.0125, h * .91), (.0230, h * .98), (.0380, h)]                    # the section of such an edge
def dee(w, d, r=.022, rise=.055):
    """the outline of a seat: straight in front, its two front corners round, bowed behind"""
    A = np.radians(np.linspace(180, 270, 5)); return [(-w / 2 + r + r * math.cos(a), -d / 2 + r + r * math.sin(a)) for a in A] + [(w / 2 - r - r * math.cos(a), -d / 2 + r + r * math.sin(a)) for a in A[::-1]] + [(w / 2 * math.cos(t), d / 2 - rise + rise * math.sin(t)) for t in np.linspace(0, math.pi, 13)]
def foldchair(k, c='5a1a22', H=.79):
    """the folding chair: a bow of steel tube that is back and front legs in one, a second pair crossing it; the padded back no higher than a hand, hollowed in a wave below, a dark plate riveted behind it (seen from behind at the feast of 2002)"""
    q = 'chrome'
    for s in (-1, 1):
        k.tube([tuple(p) for p in cr([(s * .172, H - .055, -.236), (s * .186, .62, -.190), (s * .200, .50, -.130), (s * .212, .40, -.040), (s * .218, .20, .120), (s * .222, .015, .235)], 3)], .0110, q, n=8); k.tube([tuple(p) for p in cr([(s * .188, .425, .195), (s * .190, .36, .120), (s * .196, .18, -.080), (s * .202, .015, -.245)], 3)], .0100, q, n=8); [k.cyl((s * x, 0, z), (s * x, .028, z), .015, 'black', n=8) for x, z in ((.222, .238), (.202, -.248))]; k.cyl((s * .198, .40, -.040), (s * .218, .40, -.040), .010, 'black', n=8)
    k.tube([tuple(p) for p in cr([(-.172, H - .055, -.236), (-.150, H - .022, -.243), (-.112, H - .011, -.246), (.112, H - .011, -.246), (.150, H - .022, -.243), (.172, H - .055, -.236)], 4)], .0110, q, n=8)
    with k.at(0, .438, .010, rx=-90): padded(k, dee(.385, .400), ROLL(.036), 'gl#' + c); k.box(-.185, -.195, -.016, .185, .140, .002, 'gl#' + c, r=.008)
    B = [(x, -.048 - .011 * math.cos(math.pi * x / .105)) for x in np.linspace(-.150, .150, 13)] + [(.158, -.034)] + [(.111 + .048 * math.cos(t), .007 + .048 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 5)]; B += [(-x, y) for x, y in B[:12:-1]]
    with k.at(0, H - .078, -.234, rx=-8): padded(k, B, [(0, 0), (.0005, .007), (.003, .0125), (.008, .0170), (.015, .0200), (.024, .0215)], 'gl#' + c, .001)
    with k.at(0, H - .078, -.234, rx=8, ry=180): field(k, B, [(0, 0), (.003, .004), (.016, .007)], 'gl#2f322a'); [k.ball(s * .121, .014, .008, .0065, q, 8, 5, .6) for s in (-1, 1)]
    k.tube([(-.220, .11, .172), (.220, .11, .172)], .008, q, n=6); k.tube([(-.199, .11, -.150), (.199, .11, -.150)], .008, q, n=6); k.solid((-.22, 0, -.24), (.22, .8, .22))
def bowchair(k, c='4a1d1a'):
    """the folding chair of 2004: the back a hoop of steel tube, drawn in to a waist and run on under the round seat into front legs that part toward the floor; an egg-shaped pad in the hoop (three pictures of 19/10/2004: the hoop 37 cm wide and 96 high, the front feet 36 apart, the seat 37 across)"""
    q = 'chrome'
    side = [(.0, .950, -.243), (.075, .940, -.242), (.140, .902, -.238), (.172, .840, -.231), (.170, .765, -.222), (.138, .665, -.211), (.103, .570, -.198), (.090, .490, -.180), (.096, .425, -.130), (.090, .398, -.020), (.078, .372, .090), (.106, .250, .128), (.150, .110, .155), (.182, .014, .172)]
    k.tube([tuple(p) for p in cr([(-x, y, z) for x, y, z in side[::-1]] + side[1:], 4)], .0100, q, n=8)
    for s in (-1, 1):
        k.tube([tuple(p) for p in cr([(s * .080, .410, .100), (s * .092, .330, .010), (s * .128, .160, -.120), (s * .168, .014, -.205)], 3)], .0095, q, n=8); [k.cyl((s * x, 0, z), (s * x, .030, z), .0140, 'black', n=8) for x, z in ((.182, .172), (.168, -.205))]; k.cyl((s * .070, .345, .030), (s * .100, .345, .030), .0085, 'black', n=8)
    k.tube([(-.150, .092, .157), (.150, .092, .157)], .0075, q, n=6); k.tube([(-.146, .092, -.158), (.146, .092, -.158)], .0075, q, n=6)
    k.lathe([(.001, .412), (.176, .412), (.184, .416), (.186, .432), (.183, .437)], q, 32); k.lathe([(.183, .436), (.186, .444), (.180, .455), (.155, .463), (.09, .467), (.001, .468)], 'gl#' + c, 32)
    E = [(math.cos(t) * .093 * (1 - .16 * (1 - math.sin(t))), .125 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 28, endpoint=False)]
    with k.at(0, .800, -.226, rx=-7): field(k, E, [(0, 0), (.004, .010), (.013, .018), (.028, .022)], 'gl#' + c)
    with k.at(0, .800, -.230, rx=7, ry=180): field(k, E, [(0, 0), (.004, .006), (.016, .010)], 'gl#' + c)
    k.solid((-.19, 0, -.24), (.19, .95, .20))
def board_(w, d, r=.035, n=5): return [(sx * (w / 2 - r) + r * math.cos(a), sz * (d / 2 - r) + r * math.sin(a)) for sx, sz, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)) for a in np.radians(np.linspace(a0, a0 + 90, n))]
def foldtable(k, w=1.25, d=.70, h=.745):
    """the folding table: a top of light laminate in a round grey edge; at each end two bowed steel legs that lean together to a bar and part again toward the floor, two thin bows between them; a board of brown ply lies on the bars (the feast of 2002: the top 70 cm wide, the board 30)"""
    k.extrude(board_(w, d), h - .027, h - .002, 'mt#858c85', smooth=True, bottom=True); C = board_(w - .012, d - .012, .030); k.add([(x, h, z) for x, z in C], [(0, 1, 0)] * len(C), [(x, z) for x, z in C], [[0, i + 1, i] for i in range(1, len(C) - 1)], 'pl#dde1da', lm=30)
    for x in (-w / 2 + .19, w / 2 - .19):
        for s in (-1, 1):
            k.tube([(x, y, s * z) for z, y in cr([(.150, h - .028), (.128, .64), (.101, .56), (.085, .475), (.084, .42), (.100, .31), (.152, .165), (.232, .030)], 4)], .0120, 'chrome', n=8); k.cyl((x, 0, s * .236), (x, .036, s * .236), .0155, 'black', n=8); k.tube([(x, y, s * z) for z, y in cr([(.100, .560), (.066, .536), (.040, .486), (.029, .420)], 4)], .0065, 'chrome', n=6)
        k.tube([(x, .42, -.085), (x, .42, .085)], .0085, 'chrome', n=7)
    k.box(-w / 2 + .17, .429, -.15, w / 2 - .17, .440, .15, 'mt#8f7c5e', lm=10); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def oldcabinet(k):
    """1995: the tall cupboard of red-brown wood in the corner: a moulded head, a plain door, a glass side with a cloth drawn behind it; on it a small red stand, flowers, paper sleeves of incense, fruit"""
    w, h, d = .72, 1.575, .54; m = 'mahd'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.005), **o})
    b(-w / 2, .07, .01, w / 2, h - .11, d, grain='y'); b(-w / 2 - .012, 0, .01, w / 2 + .012, .08, d + .012, grain='x'); [b(-w / 2 - e, y0, 0, w / 2 + e, y1, d + e, grain='x') for e, y0, y1 in ((.012, h - .11, h - .085), (.030, h - .085, h - .055), (.050, h - .055, h - .030), (.062, h - .030, h))]
    for x0, x1 in ((-w / 2 + .05, -.012), (.012, w / 2 - .05)):
        with k.at(0, 0, d): field(k, rect(x0, .14, x1, h - .17), [(0, 0), (.004, .010), (.050, .010), (.058, .003), (.066, .003)], m, lm=0)
    [k.ball(s * .035, .74, d + .020, .010, 'mt#b08a3a', 8, 6) for s in (-1, 1)]; [k.box(s * .012 - .006, .55, d + .008, s * .012 + .006, .95, d + .014, m, lm=0) for s in (-1, 1)]
    with k.at(-w / 2, 0, d / 2 + .01, ry=-90): b(-d / 2 + .04, .20, 0, d / 2 - .04, h - .18, .006, lm=0); k.box(-d / 2 + .08, .24, .005, d / 2 - .08, h - .22, .009, 'glassdark', lm=0)
    with k.at(0, h, d / 2 - .02):
        # the small red stand, two tiers of it
        with k.at(.17, 0, -.02): R_ = 'gl#7a1c1a'; [k.box(x - .014, 0, z - .014, x + .014, .26, z + .014, R_, r=.003) for x in (-.17, .17) for z in (-.12, .12)]; k.box(-.19, .245, -.14, .19, .27, .14, R_, r=.004); k.box(-.21, .27, -.155, .21, .285, .155, R_, r=.004); k.box(-.18, .115, -.12, .18, .13, .12, R_, r=.003); k.box(-.16, .03, -.11, .16, .115, .10, 'pa#dfe3e6', r=.004); k.box(-.15, .135, -.11, .14, .20, .08, 'pa#8a94a4', r=.004)
        with k.at(.17, .285, -.02): bowl(k, .062, .075, 'dfe3e4'); k.disc(.055, .066, 'mt#8a7a62', 16); [k.cyl((x, .06, z), (x + .008, .30, z), .0016, 'mt#a8342a', n=4) for x, z in ((-.018, 0), (.004, .012), (.02, -.01))]
        [k.box(x - .045, 0, -.05, x + .045, y, .04, 'pa#d23a1c', r=.004) for x, y in ((-.075, .30),)]
        with k.at(-.02, 0, .10): vase(k, .17, .042, '4a6a9a'); roses(k, 7, .20, .11, .17, ('d94a7a', 'e87a9c', 'c8324e'), 4, r=.030)
        with k.at(.10, .285, .03): mumsmall(k, ('e0548a', 'e87aa4', 'd93a72'), 7)
        with k.at(-.20, 0, .06): fruitbowl(k, .12)
        k.box(-.16, 0, .17, .04, .030, .24, 'pa#d98ab4', r=.003)
        with k.at(-.30, 0, -.14): vase(k, .20, .035, 'e6e8ea'); [k.net(np.array([[(math.cos(a) * .16 * t - math.sin(a) * s_ * .035 * math.sin(math.pi * min(.95, t + .05)), .18 + .34 * t, math.sin(a) * .16 * t + math.cos(a) * s_ * .035 * math.sin(math.pi * min(.95, t + .05))) for s_ in (-1, 0, 1)] for t in (0, .3, .6, .85, 1.)]), 'leafy#3f5f34', two=True) for a in (.6, 2.2, 4.4)]; petals(k, (.02, .40, .02), (.2, 1, .3), .045, .03, 12, 'leafy#d94a8a', .2, .3, 2)
    k.solid((-w / 2, 0, 0), (w / 2, h, d))
def mumsmall(k, cs, n):
    g = rng(9, n)
    for i in range(n): a = i * 2.4; q = .09 * math.sqrt((i + .5) / n); e = (math.cos(a) * q, .10 + .10 * (1 - q * 6) + .02 * g.random(), math.sin(a) * q); k.tube([(0, 0, 0), e], .002, 'mt#4f7a40', n=4); petals(k, e, (math.cos(a) * q * 6, 1, math.sin(a) * q * 6), .040, .022, 14, 'leafy#' + cs[i % len(cs)], .2, .28, 2); k.ball(e[0], e[1] + .010, e[2], .010, 'mt#d9a83a', 7, 5, .7)
def fruitbowl(k, r=.15):
    """oranges and persimmons on a stand, a hand of green bananas behind"""
    k.lathe([(.06, 0), (.055, .01), (.018, .03), (.018, .055), (r * .8, .070), (r, .095), (r * .97, .097), (r * .7, .078), (.02, .0725), (.001, .0725)], 'gl#d9dcd6', 24); [k.ball(math.cos(a) * r * .52, .13, math.sin(a) * r * .52, .036, 'gl#' + c, 12, 8, .92) for a, c in ((0, 'e08a2e'), (1.05, 'd96a22'), (2.1, 'e6a23a'), (3.15, 'dd7a28'), (4.2, 'c9c24a'), (5.25, 'e08a2e'))]; [k.ball(math.cos(a) * r * .22, .185, math.sin(a) * r * .22, .035, 'gl#' + c, 12, 8, .92) for a, c in ((.5, 'e6922e'), (2.6, 'd96a22'), (4.7, 'dca034'))]
    for i in range(6): a = -.9 + i * .36; k.tube([tuple(p) for p in cr([(math.sin(a) * .03, .12, -r * .55), (math.sin(a) * .11, .16, -r * .85), (math.sin(a) * .15, .24, -r * .80), (math.sin(a) * .15, .30, -r * .62)], 2)], [.010, .014, .016, .016, .015, .012, .007], 'gl#7d9a3a', n=7)
def fiveplate(k):
    """the plate of five fruits for Tết: a pomelo, a papaya, red chillies among green bananas"""
    plate(k, .19, 'e4e6e0'); k.ball(-.03, .125, 0, .085, 'gl#e0a52a', 18, 12, .95); k.tube([(-.03, .20, 0), (-.028, .235, .006)], .004, 'mt#5a4a2a', n=5); k.tube([tuple(p) for p in cr([(.055, .04, -.02), (.075, .13, -.03), (.055, .22, -.03), (.05, .25, -.03)], 3)], [.034, .046, .052, .050, .046, .040, .030, .018, .006, .004], 'gl#8a7a34', n=12)
    for i in range(13): a = i / 13 * 6.283; k.tube([tuple(p) for p in cr([(math.cos(a) * .05, .02, math.sin(a) * .05), (math.cos(a) * .13, .035, math.sin(a) * .13), (math.cos(a) * .175, .075, math.sin(a) * .175), (math.cos(a) * .180, .11, math.sin(a) * .180)], 2)], [.010, .014, .016, .016, .015, .011, .005], 'gl#5f8a34', n=7)
    for i in range(9): a = i * .72 + .3; k.tube([(math.cos(a) * .13, .06, math.sin(a) * .13), (math.cos(a) * .20, .075, math.sin(a) * .20), (math.cos(a) * .235, .062, math.sin(a) * .235)], [.007, .008, .001], 'gl#c4231c', n=6)
def giftbasket(k):
    """a basket of New Year presents (the feast of 2002): a wide round basket heaped with boxes, tins and fruit under clear wrap that stands off it in stiff folds, gathered with a violet ribbon and spread out above"""
    k.lathe([(.120, 0), (.150, .030), (.172, .085), (.178, .112), (.168, .112), (.140, .020), (.001, .016)], 'mt#7a5530', 28); [k.lathe([(.124 + .052 * t + .003, .008 + .090 * t), (.129 + .052 * t + .004, .016 + .090 * t)], 'mt#a87a44', 28) for t in np.linspace(0, 1.05, 8)]
    for x, z, y, w, h, d, a, c in ((-.075, .060, .085, .085, .150, .035, 14, 'e2b52e'), (.035, .080, .080, .100, .110, .040, -12, 'c8281e'), (.105, .020, .085, .060, .130, .060, 34, 'd8d0c0'), (-.030, -.030, .090, .090, .215, .070, 6, 'b0202a'), (.055, -.050, .090, .070, .190, .060, -20, 'dc7a22'), (-.110, -.020, .085, .055, .120, .080, 70, '7a4a9a')):
        with k.at(x, y, z, ry=a): k.box(-w / 2, 0, -d / 2, w / 2, h, d / 2, 'gl#' + c, r=.003); k.box(-w * .34, h * .30, d / 2, w * .34, h * .72, d / 2 + .0008, 'pa#f0e2b0', lm=0)
    [k.ball(x, y, z, r, 'gl#' + c, 12, 8, .94) for x, y, z, r, c in ((-.015, .135, .115, .034, 'e8862a'), (.060, .130, .120, .032, 'd9a22e'), (-.085, .130, .110, .030, 'c9342a'), (.118, .135, .070, .032, 'e8962e'), (-.128, .135, .052, .030, 'e07a26'), (.020, .215, .060, .030, 'e8b23a'), (-.055, .245, .030, .026, 'd8402e'))]
    g = rng(3); A = np.linspace(0, 2 * np.pi, 41); W_ = [(.015, .160), (.10, .204), (.19, .212), (.26, .184), (.310, .120), (.336, .048), (.350, .026), (.385, .070), (.450, .150), (.540, .205)]; f = lambda a, y, r: (math.cos(a) * r * (1 + .075 * math.sin(a * 9 + y * 22)) - max(0, y - .35) * .45, y + ((.040 * math.sin(a * 3 + .6) + .022 * math.sin(a * 7)) * (y - .350) / .1 if y > .351 else 0), math.sin(a) * r * (.60 if y > .365 else 1.) * (1 + .075 * math.sin(a * 9 + y * 22)))
    k.net(np.array([[f(a, y, r) for a in A] for y, r in W_]), 'clearbag', two=True)
    for i in range(13):                                                                     # where its folds catch the light
        a = i * .4833 + .1; up = i % 3 == 0; R_ = W_[6:] if up else W_[1:6]; k.net(np.array([[f(a + s_, y, r * 1.004) for s_ in (-.022, .022)] for y, r in R_]), 'cellolit', two=True)
    k.lathe([(.028, .336), (.036, .346), (.028, .358)], 'gl#8a4ab0', 14); [k.tube([tuple(p) for p in cr([(0, .348, .028), (s * .06, .403, .06), (s * .12, .373, .08), (s * .05, .344, .06)], 3)], .0065, 'gl#a86ac8', n=5) for s in (-1, 1)]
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
    """the great black cabinet on the back wall, 1998–2002, carved all over (cabinet.py; behind the feast of 2002): a head in steps over a hollow band, a dark niche in the middle with scrolls hanging into it, an oval in leaves on each side, flowers beyond; under a ledge a row of drawers, under them the doors, half a wreath on each leaf"""
    import cabinet as C; w, h, d = 1.86, 1.590, .46; m = 'blackw'; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.003), **o}); f = d - .012; X = w / 2
    def carved(n, x0, y0, x1, y1, z=0., flip=False):
        U = (1, 0) if flip else (0, 1); k.add([(x0, y0, f + z), (x1, y0, f + z), (x1, y1, f + z), (x0, y1, f + z)], [(0, 0, 1)] * 4, [C.uv(n, U[0], 0), C.uv(n, U[1], 0), C.uv(n, U[1], 1), C.uv(n, U[0], 1)], [[0, 1, 2], [0, 2, 3]], 'cabinet02', lm=60)
    [b(-X - e, y0, 0, X + e, y1, d + e, grain='x') for e, y0, y1 in ((.030, 1.547, 1.560), (.044, 1.560, 1.574), (.055, 1.574, h), (.004, 1.462, 1.470))]
    A = np.linspace(0, math.pi / 2, 7); k.net(np.array([[(x, 1.470 + .077 * math.sin(a), d - .004 + .032 * (1 - math.cos(a))) for x in np.linspace(-X - .02, X + .02, 9)] for a in A]), m, lm=20); [k.net(np.array([[(s * (X + .02), 1.470 + .077 * math.sin(a), z) for z in (d - .06, d - .004 + .032 * (1 - math.cos(a)))] for a in A]), m, lm=0, two=True) for s in (-1, 1)]                                  # the hollow band under the head
    b(-X, .0, 0, X, 1.547, f - .150, grain='y'); b(-X, .03, f - .150, X, 1.262, f, grain='x'); b(-X, 1.432, f - .150, X, 1.547, f, grain='x'); [b(*sorted((s * .200, s * X))[:1], 1.262, f - .150, sorted((s * .200, s * X))[1], 1.432, f, grain='x') for s in (-1, 1)]
    b(-X - .012, 0, 0, X + .012, .095, d + .006, grain='x'); b(-X - .014, 1.120, 0, X + .014, 1.144, d + .020, grain='x')
    for y0, y1 in ((1.254, 1.272), (1.420, 1.434)): b(-.212, y0, f - .02, .212, y1, f + .010, grain='x')
    for s in (-1, 1):
        q = lambda n, x0, y0, x1, y1, z=.0012, flip=False: carved(n, *((x0, y0, x1, y1) if s > 0 else (-x1, y0, -x0, y1)), z, flip)
        b(*sorted((s * .187, s * .212))[:1], 1.254, f - .02, sorted((s * .187, s * .212))[1], 1.434, f + .010, grain='y')
        for x, y0, y1 in ((.366, 1.144, 1.462), (.895, 1.144, 1.462), (.236, .095, 1.012), (.432, .095, 1.012), (.895, .095, 1.120)): b(s * x - .013, y0, f - .01, s * x + .013, y1, f + .010, grain='y')
        q('side', .220, 1.152, .350, 1.452); q('wide', .384, 1.152, .878, 1.455, flip=s < 0); q('drawer', .056, 1.022, .420, 1.108); q('drawer', .446, 1.022, .878, 1.108); q('door', .003, .108, .220, 1.004, flip=s > 0); q('vine', .250, .108, .418, 1.004); q('door', .446, .108, .660, 1.004, flip=s > 0); q('door', .664, .108, .878, 1.004, flip=s < 0)
    carved('knob', -.044, 1.022, .044, 1.108, .0012); carved('strip', -.200, 1.152, .200, 1.252, .0012); b(-X, 1.008, f - .01, X, 1.020, f + .007, grain='x'); carved('swag', -.187, 1.366, .187, 1.421, -.004); k.solid((-X, 0, 0), (X, h, d))
def vase_at(k, x, y, z, h, r, kind):
    with k.at(x, y, z): k.lathe([(r * .55, 0), (r * .62, .006), (r, h * .42), (r * .82, h * .72), (r * .5, h * .88), (r * .62, h), (r * .54, h), (r * .42, h * .9)], 'bluewhite' if kind == 'bw' else 'gl#d9b48a' if kind == 'cream' else 'gl#e6e8e2', 18)
def cup_at(k, x, y, z):
    with k.at(x, y, z): cup(k, .028, .045)
def teapot(k, c='eef0ec', s=1.):
    with k.at(s=s): k.lathe([(.001, 0), (.040, 0), (.045, .004), (.070, .040), (.074, .062), (.060, .092), (.034, .102)], 'gl#' + c, 24); k.lathe([(.036, .100), (.034, .110), (.012, .120), (.008, .128), (.013, .136), (.001, .142)], 'gl#' + c, 18); k.tube([tuple(p) for p in cr([(.062, .045, 0), (.095, .060, 0), (.110, .090, 0), (.125, .108, 0)], 3)], [.014, .013, .012, .011, .010, .009, .008, .008, .0075, .007], 'gl#' + c, n=9); k.tube([tuple(p) for p in cr([(-.060, .078, 0), (-.100, .088, 0), (-.112, .060, 0), (-.090, .034, 0), (-.066, .034, 0)], 3)], .0055, 'gl#' + c, n=7)
def saucercup(k, x, z, full=True, a=0.):
    with k.at(x, 0, z, ry=a): plate(k, .058); k.lathe([(.022, .008), (.030, .016), (.036, .048), (.0375, .054), (.035, .054), (.029, .020), (.001, .014)], 'gl#f3f3ee', 18); k.tube([tuple(p) for p in cr([(.035, .046, 0), (.052, .044, 0), (.050, .024, 0), (.032, .020, 0)], 3)], .0028, 'gl#f3f3ee', n=6); (k.disc(.0335, .044, 'gl#9a6a2a', 16) if full else None)
def teaset(k, extra=''):
    """the tea things as they stand on the low table; extra: what else lies there (tet: sweets and fruit of the New Year)"""
    teapot(k); g = rng(2)
    for i, (x, z) in enumerate(((.21, .11), (.23, -.09), (-.17, .14), (-.21, -.08), (.05, .19), (.02, -.18))): saucercup(k, x, z, i % 2 == 0, g.uniform(0, 360))
    if extra == 'tet':
        with k.at(-.42, 0, .04): tetbox(k)
        with k.at(.43, 0, -.03): plate(k, .13, 'f0ece0'); [mandarin(k, math.cos(a) * .055, .048, math.sin(a) * .055, i) for i, a in enumerate((.4, 2.4, 4.5))]; mandarin(k, 0, .105, 0, 5)
        with k.at(.36, 0, .19): plate(k, .085, 'e8d9b0'); [k.ball(math.cos(i * 2.4) * .034, .022, math.sin(i * 2.4) * .034, .016, ['gl#c8202a', 'gl#d9a83a', 'gl#2f7a4a', 'gl#e8dcc0'][i % 4], 7, 5, .7) for i in range(11)]
def tetbox(k):
    k.lathe([(.001, 0), (.115, 0), (.120, .008), (.120, .050)], 'gl#c2242a', 28); k.lathe([(.122, .048), (.123, .075), (.112, .084), (.001, .086)], 'gl#d8352c', 28); k.disc(.092, .0868, 'gl#e8b83a', 28); k.disc(.070, .0874, 'gl#c2242a', 28); k.disc(.030, .0880, 'gl#e8b83a', 20)
def mandarin(k, x, y, z, i=0, r=.040): k.ball(x, y, z, r, 'gl#' + ('e07a26', 'e58a30', 'd96c1e')[i % 3], 14, 9, .86); k.ball(x, y + r * .84, z, .006, 'mt#5f7a34', 6, 4, .5); (blade(k, (x, y + r * .84, z), (x + .035, y + r * 1.1, z + .01), (0, .008, 0), .010, 'leafy#4f7a34', 3) if i % 2 else None)
def narcissus(k):
    """Tết 1995: narcissus in a brown bowl on the carved stand"""
    k.lathe([(.05, 0), (.085, .02), (.115, .07), (.118, .10), (.110, .10), (.09, .05), (.001, .03)], 'gl#8a6a34', 28); k.disc(.108, .085, 'mt#6a5f4a', 24); g = rng(6)
    for i in range(7): a = i * .9; k.ball(math.cos(a) * .055, .09, math.sin(a) * .055, .026, 'mt#c9b48a', 9, 7, 1.1)
    for i in range(34): a = g.uniform(0, 6.28); q = g.uniform(.02, .07); L = g.uniform(.16, .30); blade(k, (math.cos(a) * q, .10, math.sin(a) * q), (math.cos(a) * (q + .05), .10 + L, math.sin(a) * (q + .05)), (0, 0, 0), .006, 'leafy#6f9f4a', 3)
    for i in range(9): a = g.uniform(0, 6.28); q = g.uniform(.02, .10); e = np.array([math.cos(a) * q, .10 + g.uniform(.24, .33), math.sin(a) * q]); k.tube([(math.cos(a) * q * .5, .1, math.sin(a) * q * .5), tuple(e)], .0022, 'mt#7aa04a', n=4); [petals(k, e + g.normal(0, .012, 3), g.normal(0, .6, 3) + [0, .7, 0], .017, .006, 6, 'leafy#f6f4e6', .1, .42, 1, seg=2) for _ in range(3)]
# ── what is electric ──
def frustum(A, B, z0, z1):
    """four slanting sides and a back from the rectangle A at z0 to B at z1 (what add() wants)"""
    P = lambda r, z: [(r[0], r[1], z), (r[2], r[1], z), (r[2], r[3], z), (r[0], r[3], z)]; a, b = np.array(P(A, z0)), np.array(P(B, z1)); V, N, T = [], [], []
    for i in range(4):
        j = (i + 1) % 4; q = [a[i], a[j], b[j], b[i]]; n = nrm(np.cross(q[1] - q[0], q[3] - q[0])); c = (a.mean(0) + b.mean(0)) / 2; n = n if n @ (np.mean(q, 0) - c) > 0 else -n; m = len(V); V += q; N += [n] * 4; T += [[m, m + 1, m + 2], [m, m + 2, m + 3]]
    m = len(V); V += list(b); N += [np.array([0, 0, np.sign(z1 - z0)])] * 4; T += [[m, m + 1, m + 2], [m, m + 2, m + 3]]; return V, N, np.zeros((len(V), 2)), T
def keyboard(k, c='d8d2bf', d='efece2'): k.box(-.22, 0, -.078, .22, .018, .078, 'pl#' + c, r=.006); [k.box(-.208 + i * .0272, .018, -.062 + j * .0245, -.186 + i * .0272, .026, -.042 + j * .0245, 'pl#' + (d if (i + j) % 7 else c), lm=0) for i in range(15) for j in range(5)]
def mouse(k, c='d8d2bf'): TO.ell(k, (0, .012, 0), (.028, .020, .048), 'pl#' + c, 12, 7); wire(k, [(0, .012, -.048), (.02, .004, -.12), (-.03, .004, -.22)], c, .002)
def fan(k, name='quat', c='8fbaa2', d=.075):
    """the green ceiling fan: a long rod, three long blades bowed a little, 66 cm from the middle to their tips"""
    m = 'gl#' + c; k.lathe([(.02, -.015), (.075, -.060), (.080, -.072), (.030, -.075)], m, 20); k.cyl((0, -.40 - d, 0), (0, -.06, 0), .011, m, n=8)
    with k.at(0, -d, 0):
        k.lathe([(.001, -.590), (.045, -.586), (.095, -.565), (.125, -.525), (.128, -.490), (.100, -.452), (.055, -.430), (.034, -.405), (.022, -.340), (.013, -.325)], m, 28); k.lathe([(.126, -.512), (.130, -.507), (.126, -.500)], 'mt#d8dcd4', 28)
        with k.moving(name, 0, -.47, 0, kind='spin'):
            for i in range(3):
                with k.at(0, -.47, 0, ry=i * 120): k.box(.09, -.005, -.018, .22, .003, .018, m, lm=0); P = np.array([[(.18 + .48 * u, .006 - .030 * u * u + .034 * (v - .5), (v - .5) * (.110 + .030 * math.sin(u * 2.6)) - .012 * u) for u in np.linspace(0, 1, 8)] for v in (1, .5, 0)]); k.net(P, m, lm=0, two=True)
def conduit(k, y0, y1, c='pl#eceae2', sock=True):
    k.box(-.009, y0, 0, .009, y1, .012, c, skip='z', lm=0)
    if sock: k.box(-.058, y0 - .080, 0, .058, y0, .016, 'pl#f2f1ec', r=.005, skip='z', lm=0); [k.box(s * .026 + q * .006 - .0015, y0 - .046, .016, s * .026 + q * .006 + .0015, y0 - .034, .0165, 'pl#2a2a2a', lm=0) for s in (-1, 1) for q in (-1, 1)]
def tealbox(k): k.box(-.045, 0, 0, .045, .205, .034, 'pl#2f9a8c', r=.010, skip='z'); k.box(-.030, .110, .034, .030, .175, .037, 'pl#1f5f5a', r=.004, lm=0); k.cyl((0, .060, .034), (0, .060, .037), .016, 'pl#8fd0c4', n=14); k.box(-.014, -.030, .004, .014, .0, .022, 'pl#e6e6e0', lm=0)
# ── on the walls and the counter ──
def framed(k, w, h, mat, frame_='gl#b08a3a', t=.05, mount=0): k.box(-w / 2 - t, -t, 0, w / 2 + t, h + t, .025, frame_, r=.008, skip='z'); k.box(-w / 2 - .004, -.004, .024, w / 2 + .004, h + .004, .0262, 'pa#ece8dc', lm=0); pq(k, -w / 2 + mount, mount, w / 2 - mount, h - mount, .0268, mat, 40)
def hungsheet(k, w, h, mat, nail=.10, holes=.30, string='b8a88a'):
    """a sheet calendar on its string"""
    k.box(-w / 2 - .004, h - .010, .002, w / 2 + .004, h + .004, .010, 'pl#8a2a20', lm=0); q = [[(-w / 2 + w * u, h * v, .006 + .010 * (1 - v) * math.sin(u * 3.1) + .003 * math.sin(u * 9)) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 6)]; k.net(np.array(q), mat, uv=np.stack(np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 1, 6)), 2), lm=40, two=True); wire(k, [(-w * holes, h - .012, .008), (0, h + nail, .004), (w * holes, h - .012, .008)], string, .0014); k.ball(0, h + nail, .006, .005, 'iron', 6, 4)
def helmet(k, c, visor=False, y=0):
    k.lathe([(.122, 0), (.133, .012), (.137, .055), (.128, .100), (.104, .140), (.064, .166), (.001, .176)], 'gl#' + c, 24); k.lathe([(.118, .001), (.122, 0)], 'black', 20); k.net(np.array([[(math.cos(a) * (.136 + .055 * t), .030 - .012 * t, math.sin(a) * (.136 + .055 * t)) for a in np.linspace(.35, 2.79, 13)] for t in (0, 1)]), 'gl#' + ('1a1a1c' if visor else c), two=True); k.tube([tuple(p) for p in cr([(-.12, .01, .02), (-.10, -.0, .10), (.02, .004, .16), (.11, .0, .10), (.12, .01, .02)], 3)], .005, 'black', n=4)
def cloths_(k, cs, w=.30, d=.22):
    g = rng(5)
    for i, c in enumerate(cs):
        u, v = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(-1, 1, 9)); b = np.clip(1 - np.maximum(np.abs(u) ** 6, np.abs(v) ** 6), 0, 1) ** .5; P = np.stack([u * w / 2 + g.normal(0, .003, u.shape), i * .030 + .004 + b * .032 + g.normal(0, .0025, u.shape), -v * d / 2 + g.normal(0, .003, u.shape)], 2); k.net(P, 'cl#' + c, lm=0)
def officechair(k, c='2a3a5a', top=.96, X=.20):
    k.box(-.23, .43, -.21, .23, .49, .22, 'cl#' + c, r=.03); k.box(-X, .60, -.25, X, top, -.20, 'cl#' + c, r=.025); k.cyl((0, .08, 0), (0, .43, 0), .024, 'black', n=10); k.lathe([(.026, .10), (.034, .12), (.034, .26), (.026, .28)], 'black', 12)
    for q in np.arange(5) * 1.257: k.tube([(0, .105, 0), (math.cos(q) * .15, .085, math.sin(q) * .15), (math.cos(q) * .27, .060, math.sin(q) * .27)], [.018, .016, .012], 'black', n=6); k.ball(math.cos(q) * .27, .026, math.sin(q) * .27, .026, 'black', 8, 6)
    k.box(-.02, .44, -.24, .02, .68, -.215, 'black', lm=0); k.solid((-.24, 0, -.24), (.24, .9, .24))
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
def plasticstool(k, c, h=.45, top=None):
    """a stool of cast plastic (28/9/2013 from near by): a rounded oblong top with a soft edge, four corner legs like angle irons that spread and end in a thicker band, between them an apron and, lower down, a rail, every opening with
    round corners. top: its seat is a plate of another colour, cast as if plaited; a small oval label on the apron"""
    m = 'pl#' + c; X = lambda y: .186 - .080 * y; Z = lambda y: .164 - .078 * y; R = lambda y: .034 + .045 * y; A0, B1, B0 = .362, .196, .152
    def leg(y):                                                                                # how broad a leg is, with the fillets beside apron and rail
        o = .056; f = lambda r, d: r - math.sqrt(max(0., r * r - (r - d) ** 2)) if d < r else 0.
        return o + (f(.034, A0 - y) if B1 <= y <= A0 else 0) + (f(.018, y - B1) if B1 <= y <= A0 else 0) + (f(.018, B0 - y) if y <= B0 else 0)
    with k.at(s=h / .45):
        for ys in ((.0, .10, .134, .146, .152), (.196, .202, .214, .328, .348, .358, .362)):
            for sx in (-1, 1):
                for sz in (-1, 1):
                    rows = []
                    for y in ys: x, z, r, e = X(y), Z(y), R(y), leg(y); rows.append([(sx * (x - e), y, sz * z), (sx * (x - r), y, sz * z)] + [(sx * (x - r + r * math.sin(a)), y, sz * (z - r + r * math.cos(a))) for a in (.3927, .7854, 1.1781)] + [(sx * x, y, sz * (z - r)), (sx * x, y, sz * (z - e * .92))])
                    k.net(np.array(rows)[:, ::(1 if sx * sz > 0 else -1)], m, lm=0, two=True)
        ring = lambda y, d, n=5, ro=0: [p for q in range(4) for i in range(n) for a in ((q + i / (n - 1)) * 1.5708,) for x, z, r in ((X(y) - d, Z(y) - d, ro or max(R(y) - d, .012)),) for cx, cz in ((((1, 1, -1, -1)[q]) * (x - r), ((1, -1, -1, 1)[q]) * (z - r)),) for p in ((cx + r * math.sin(a), y, cz + r * math.cos(a)),)]
        loop = lambda q: q + q[:1]; k.net(np.array([loop(ring(y, 0)) for y in (B0, B1)]), m, lm=0, two=True); k.net(np.array([loop(ring(y, 0)) for y in (A0, .405, .432)]), m, lm=0, two=True)
        up = lambda y, d, yy, ro=0: [(x, yy, z) for x, _, z in ring(y, d, 5, ro)]; k.net(np.array([loop(up(.432, d, yy, ro)) for d, yy, ro in ((0, .432, 0), (.0035, .4415, 0), (.0100, .4475, 0), (.0185, .4500, .040), (.0225, .4500, .044))]), m, lm=0)
        t = up(.432, .0225, .4497 if top else .4500, .044); k.add([(0, t[0][1], 0)] + t, [[0, 1, 0]] * (len(t) + 1), [(.5, .5)] + [(.5 + p[0] / .260, .5 - p[2] / .222) for p in t], [[0, i + 1, (i + 1) % len(t) + 1] for i in range(len(t))], 'stoolweave' if top else m, lm=0)
        if not top: k.lathe([(.013, .4504), (.016, .4512), (.019, .4502)], m, 12); k.disc(.0125, .4504, 'mt#1b1b1d', 12)
        for sx in (-1, 1):
            for sz in (-1, 1): k.net(np.array([[(sx * (X(0) - .058), y, sz * (Z(0) + d)), (sx * (X(0) - R(0)), y, sz * (Z(0) + d)), (sx * (X(0) - .010 + d), y, sz * (Z(0) - .010 + d)), (sx * (X(0) + d), y, sz * (Z(0) - R(0))), (sx * (X(0) + d), y, sz * (Z(0) - .053))] for d, y in ((.0045, .0), (.0045, .030), (-.003, .036))])[:, ::(1 if sx * sz > 0 else -1)], m, lm=0)
        if top: TO.ell(k, (0, .400, Z(.400) + .0006), (.031, .0088, .0012), 'pl#c2a24a', 14, 4); TO.ell(k, (0, .400, Z(.400) + .0012), (.024, .0052, .0012), 'pl#5a4a2a', 12, 4)
        k.solid((-X(0), 0, -Z(0)), (X(0), .45, Z(0)))
def bistro(k, tube_='oldchrome'):
    """a chair of bent tube (15/4/2008 and 11/4/2010 from near by): a hoop, wide above and drawn in toward the seat, round a tall pad that is broader below than above; a round seat in a steel band; dark red leatherette veined with hair-fine red.
    In 2018 one like it stood in the grandmother's room, its tube brown"""
    q, c, r = tube_, 'vinylred', .0095; k.lathe([(.001, .432), (.172, .432), (.184, .440), (.186, .456), (.176, .470), (.130, .477), (.001, .480)], c, 28); k.lathe([(.184, .432), (.194, .434), (.194, .450), (.185, .452)], q, 28)
    back = [(.112, .010, -.230), (.108, .22, -.196), (.104, .43, -.166), (.099, .555, -.172), (.117, .640, -.182), (.147, .735, -.193), (.154, .785, -.198), (.141, .832, -.203), (.095, .865, -.206)]
    k.tube([tuple(p) for p in cr([(-x, y, z) for x, y, z in back] + [(0, .876, -.207)] + back[::-1], 3)], r, q, n=8)
    for s in (-1, 1): k.tube([tuple(p) for p in cr([(s * .140, .43, .105), (s * .152, .22, .140), (s * .168, .010, .175)], 3)], r, q, n=8)
    k.tube([(-.156, .16, .150), (.156, .16, .150), (.110, .16, -.206), (-.110, .16, -.206), (-.156, .16, .150)], .006, q, n=6)
    # the pad: rings of one outline drawn in toward its middle, which stands out a little
    A = np.linspace(0, 2 * np.pi, 33); S = lambda f, z, d=0.: [(np.sign(math.cos(a)) * abs(math.cos(a)) ** .72 * ((.083 - .013 * math.sin(a)) * f + d), .686 + np.sign(math.sin(a)) * abs(math.sin(a)) ** .80 * (.172 * f + d), z - .190 - .012 * math.sin(a) * f) for a in A]
    k.net(np.array([S(1., -.004), S(1., .010), S(.94, .018), S(.70, .025), S(.35, .028), S(.0, .029)]), c, lm=0); k.net(np.array([S(.0, -.006), S(1., -.004)]), 'mt#2a2422', lm=0); k.net(np.array([S(1., -.005, .0006), S(1., .001, .0022), S(1., .004, .0006)]), 'pl#6b5238', lm=0)
    k.solid((-.2, 0, -.22), (.2, .9, .2))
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
def bicycle(k, c='2b2f33', turn=-13., basket=True):
    """a town bicycle along x, its front toward +x, 1.70 m: low frame, black mudguards, the handlebar turned a little; before it a basket of black wire with a rounded rim"""
    r = .325; m = 'gl#' + c; blk = 'pl#17181a'; st = 'me#a9acb0'; tyre(k, -.52, r, r, .042, 20); T = lambda P, q, a=m, n=6: k.tube([tuple(p) for p in P], q, a, n=n)
    T(cr([(.375, .62, 0), (.10, .42, 0), (-.05, .285, 0)], 4), .0165); T([(-.05, .285, 0), (-.165, .76, 0)], .0145); T(cr([(.385, .70, 0), (.16, .56, 0), (-.105, .53, 0)], 4), .0125); [(T([(-.05, .285, z * .5), (-.52, r, z)], .0085), T([(-.135, .64, z * .4), (-.52, r, z)], .0070)) for z in (-.055, .055)]
    T([(-.160, .74, 0), (-.180, .845, 0)], .012, st); k.net(np.array([[(-.20 + .125 * u - .030 * (1 - abs(v)) * (u > .2), .880 - .030 * v * v + .012 * u * u - .010 * (u > .5), v * .078 * (1.05 - .55 * max(0., u + .1))) for u in np.linspace(-1, 1.15, 9)] for v in np.linspace(-1, 1, 7)]), blk, two=True, lm=0)
    arcskin(k, -.52, r, r + .020, 18, 196, .055, blk); k.cyl((-.05, .285, -.045), (-.05, .285, .045), .078, 'me#77797d', n=16); [k.tube([(-.05, .285, z * 4.6), (-.05 + dx, .285 + dy, z * 5.2), (-.05 + dx, .285 + dy, z * 9)], .0075, st, n=5) for z, dx, dy in ((.014, .115, -.115), (-.014, -.115, .115))]
    [k.box(-.80, .690, z - .004, -.30, .698, z + .004, blk, lm=0) for z in (-.055, 0, .055)]; [k.box(x - .004, .691, -.055, x + .004, .697, .055, blk, lm=0) for x in (-.79, -.62, -.45, -.31)]; [T([(-.72, .690, z), (-.52, r + .02, z)], .0045, blk, 4) for z in (-.055, .055)]
    T([(-.30, .29, .055), (-.34, .020, .175)], .008, st, 5)
    with k.at(.385, 0, 0, ry=turn):                                                             # what turns with the handlebar
        tyre(k, .135, r, r, .042, 20); T([(-.018, .60, 0), (-.045, .905, 0)], .0165); [T(cr([(-.012, .625, z * .5), (.030, .52, z), (.135, r, z)], 3), .0095) for z in (-.050, .050)]; arcskin(k, .135, r, r + .020, 40, 168, .055, blk)
        T(cr([(-.140, .985, -.285), (-.060, 1.000, -.215), (-.030, .955, -.060), (-.045, .940, 0), (-.030, .955, .060), (-.060, 1.000, .215), (-.140, .985, .285)], 4), .0105, st); [k.cyl((-.150, .984, s * .292), (-.052, 1.001, s * .208), .0155, blk, n=8) for s in (-1, 1)]; [T([(-.050, .985, s * .20), (-.010, .965, s * .235), (-.070, .955, s * .285)], .0045, st, 4) for s in (-1, 1)]
        if basket:                                                                              # wider above than below, its corners round, its rim highest at the back
            o = lambda x0, x1, w, y, y2: [((x0 + x1) / 2 + (x1 - x0) / 2 * np.sign(math.cos(t)) * abs(math.cos(t)) ** .55, y + (y2 - y) * (.5 + .5 * math.cos(t)), w * np.sign(math.sin(t)) * abs(math.sin(t)) ** .55) for t in np.linspace(0, 2 * np.pi, 33)]
            a, b = np.array(o(.030, .235, .115, .690, .690)), np.array(o(.005, .300, .170, .945, .915)); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(b, axis=0), axis=1))] / .30; k.net(np.stack([a, (a + b) / 2, b]), 'basketwire', lm=0, two=True, uv=np.stack([np.stack([L_, np.full(33, v)], 1) for v in (.0, .42, .84)])); k.net(np.stack([a, a * [0, 1, 0] + a.mean(0) * [1, 0, 1]]), 'basketwire', lm=0, two=True, uv=np.stack([a[:, [0, 2]] / .30, np.tile(a.mean(0)[[0, 2]] / .30, (33, 1))]))
            k.tube([tuple(p) for p in b[:-1]], .0050, blk, n=5, closed=True); k.tube([tuple(p) for p in a[:-1]], .0036, blk, n=4, closed=True); T([(-.030, .80, 0), (.012, .80, 0)], .008, st, 5)
    k.solid((-.82, 0, -.22), (.84, 1.0, .22))
M.update(basketwire=dict(map='basketwire', color='#ffffff', tile=[1, 1], rough=.45, two=True, alpha='cut'))
def arcskin(k, x, y, r, a0, a1, w, mat, drop=.030, n=22, taper=(.7, .55)):
    """a mudguard: a trough bent round a wheel from a0 to a1 (degrees, from the front up)"""
    u = np.linspace(-1, 1, 9); A = np.radians(np.linspace(a0, a1, n)); P = []
    for i, a in enumerate(A): t = i / (n - 1); f = min(1, taper[0] + (1 - taper[0]) * t * 6) * min(1, taper[1] + (1 - taper[1]) * (1 - t) * 6); P.append([(x + (r - drop * abs(v) ** 3) * np.cos(a), y + (r - drop * abs(v) ** 3) * np.sin(a), v * w * f) for v in u])
    k.net(np.array(P)[:, ::-1] if a1 > a0 else np.array(P), mat, lm=0, two=True)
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
        ell(k, (.516, .735, s * .098), (.024, .015, .038), 'gl#e6e2d4', 14, 8)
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
    superloft(k, [(.345, 1.000, .010, .040), (.385, 1.012, .046, .098), (.450, 1.016, .060, .118), (.520, 1.000, .058, .108), (.570, .982, .044, .080), (.592, .974, .014, .036)], f, 24, 2.5); ell(k, (.566, .982, 0), (.034, .0425, .0790), 'gl#dbe2e6', 26, 14); k.tube([(.5665, .982 + .0440 * math.sin(a), .0805 * math.cos(a)) for a in np.linspace(0, 2 * np.pi, 33)], .0030, 'chrome', n=5, caps=False); [ell(k, (.518, .985, s * .098), (.030, .026, .028), 'gl#d8761c', 12, 7) for s in (-1, 1)]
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
def chopsticks(k, x, z, a, y=.006):
    with k.at(x, y, z, ry=a): [k.box(-.115, 0, s * .0052 - .0032, .115, .0062, s * .0052 + .0032, 'mt#8a5a34', lm=0) for s in (-1, 1)]
def ricebowl(k, x, z, i=0):
    with k.at(x, 0, z): k.lathe([(.026, 0), (.028, .008), (.040, .016), (.056, .040), (.060, .055), (.058, .055), (.052, .040), (.034, .018), (.001, .014)], 'gl#eef1ef', 18); k.lathe([(.0585, .046), (.0597, .0485), (.0597, .0505)], 'gl#6a86a8', 18)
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
M.update(cabinet02=dict(map='cabinet02', color='#ffffff', tile=[1, 1], clamp=True, rough=.22, shine=.9))
M.update(feast=dict(map='feast', color='#ffffff', tile=[1, 1], clamp=True, rough=.44), lettuce=dict(map='feast', color='#ffffff', tile=[1, 1], clamp=True, rough=.55, two=True, shade=True, thin=.35))
def food(i, j, u=0., v=0.): return (i + .012 + .976 * u) / 4, 1 - (j + 1 - .012 - .976 * v) / 3                   # a place on the sheet of twelve foods (pics_feast.py)
def heaped(k, r, h, cell_, seed, y=.012, n=(31, 10), bump=.20, fine=1.):
    """a heap in a dish as one skin, bumpy, wearing the picture of what it is made of: laid on from the top outward, as far as the skin is long, so that it is not drawn out on the slopes"""
    g = rng(seed); u, v = np.meshgrid(np.linspace(0, 1, n[0]), np.linspace(0, 1, n[1])); t = u * 2 * np.pi; ph = g.uniform(0, 6.28, 20); q = (1 - v ** 1.15) * r * (1 + (.10 * np.sin(t * 2 + ph[0]) + .07 * np.sin(t * 3 + ph[1])) * np.minimum(v * 3, 1)); X, Z = q * np.cos(t), -q * np.sin(t); b = 0
    for i in range(7): a = g.uniform(0, 3.14); w = fine * (70 + 32 * i); b = b + np.sin((X * math.cos(a) + Z * math.sin(a)) * w + ph[2 + i]) * np.sin((Z * math.cos(a) - X * math.sin(a)) * w * .8 + ph[10 + i]) * .8 ** i
    H = y + h * np.sin(np.clip(v * 1.5, 0, 1) * np.pi / 2) ** .9 * (1 + bump * b * np.minimum(v * 4, 1)); P = np.stack([X, H, Z], 2); P[-1] = P[-1].mean(0); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[::-1], axis=0), axis=2).mean(1))][::-1]; f = (.49 * s_ / s_[0])[:, None]; a0 = g.uniform(0, 6.28)
    k.net(P, 'feast', lm=0, uv=np.array([[food(*cell_, .5 + f[j, 0] * math.cos(t[j, i] + a0), .5 + f[j, 0] * math.sin(t[j, i] + a0)) for i in range(n[0])] for j in range(n[1])]))
def china(k, prof, n=22, turns=3, up=False):
    """a band of small roses round a bowl, or (up) on the border of a plate: prof its rings (radius, height), the outer last"""
    A = np.linspace(0, 2 * np.pi, n + 1); R = [(r, y, v) for (r, y), v in zip(prof, np.linspace(0, 1, len(prof)))][::-1 if up else 1]; k.net(np.array([[(math.cos(a) * r, y, -math.sin(a) * r) for a in A] for r, y, v in R]), 'feast', lm=0, uv=np.array([[food(3, 2, (i / n * turns) % 1.0001, .12 + .82 * v) for i in range(n + 1)] for r, y, v in R]))
def dish(k, x, z, kind, r=.115):
    with k.at(x, 0, z):
        g = rng(int(abs(x * 1000)) + 7, int(abs(z * 1000))); sd = int(abs(x * 1000) + abs(z * 377))
        if kind in ('soup', 'broth'):
            k.lathe([(.05, 0), (.055, .012), (.095, .035), (.125, .075), (.128, .090), (.124, .090), (.115, .070), (.08, .035), (.001, .022)], 'gl#eaf0f0', 30); k.lathe([(.1262, .070), (.1284, .0755), (.1290, .082)], 'gl#6f93b8', 30); k.disc(.118, .074, 'gl#b88a4a' if kind == 'soup' else 'gl#c9bd94', 28); [k.ball(math.cos(a) * q, .074, math.sin(a) * q, .012, 'mt#' + c, 7, 5, .4) for a, q, c in zip(g.uniform(0, 6.28, 12), g.uniform(.02, .10, 12), ['6f9a3a', 'd9cfae', 'c9682a', '7fa84a'] * 3)]; k.tube([(.05, .080, 0), (.11, .105, .02), (.17, .135, .035)], [.007, .006, .007], 'steelm', n=6); return
        at_ = lambda q: (lambda a, b: (math.cos(a) * b, math.sin(a) * b))(g.uniform(0, 6.283), r * q * math.sqrt(g.random()))
        if kind == 'curry': k.lathe([(.04, 0), (.045, .010), (.080, .030), (.105, .060), (.107, .068), (.103, .068), (.07, .030), (.001, .02)], 'gl#eef0ec', 28); china(k, [(.0800, .0302), (.0955, .0420), (.1048, .0560)], 28, 4)
        else: k.lathe([(r * .55, 0), (r * .6, .003), (r * .93, .016), (r, .021), (r * .985, .023), (r * .62, .007), (.001, .006)], 'gl#f1f1ec', 28); china(k, [(r * .72, .0112), (r * .93, .0172), (r * .985, .0236)], 28, 4, True)
        if kind == 'curry':                                                                   # dried bamboo shoots stewed with pork
            heaped(k, .099, .060, (0, 0), sd, .046, bump=.15, fine=1.1)
            for i in range(12): u, w = at_(.70); q = 1 - (u * u + w * w) / .0098; lump(k, u, .058 + .056 * max(q, 0) ** .6, w, g.uniform(.014, .024), g.uniform(.004, .007), g.uniform(.005, .008), 'mt#' + ('b48c34', 'a08430', 'c8a44c', '86642a')[i % 4], sd + i, (7, 4), .22, g.uniform(0, 180))
        elif kind == 'bun': heaped(k, r * .86, .058, (1, 0), sd, .010, (37, 11), .07, 1.3); [k.tube([tuple(q) for q in cr([(u, .058, w), (u * 1.25 + g.normal(0, .014), .060, w * 1.25 + g.normal(0, .014)), (u * 1.6 + g.normal(0, .02), .036, w * 1.6 + g.normal(0, .02))], 3)], .0020, 'mt#fafaf6', n=3, caps=False) for u, w in (at_(.5) for _ in range(9))]
        elif kind == 'gio':                                                                     # a pressed sausage cut into wedges, the cold slices laid round
            [k.net(np.array([[(math.cos(b) * q, .016 + .010 * (i % 2) + .004 * math.sin(b * 3 + i), math.sin(b) * q) for b in np.linspace(i * .785, i * .785 + 1.0, 5)] for q in (r * .30, r * .86)]), 'mt#' + ('e0a99c', 'd99a8e')[i % 2], lm=0, two=True) for i in range(8)]
            for i in range(7):
                u, w = at_(.42)
                with k.at(u, .030 + .012 * (i % 3), w, ry=g.uniform(0, 360), rx=g.uniform(-16, 16)): k.extrude([(0, 0), (.040, 0), (.031, .026)], 0, .020, 'mt#' + ('dcb0a6', 'e4beb2')[i % 2], lm=0, bottom=True)
        elif kind == 'cha': heaped(k, r * .78, .032, (1, 2), sd, .010, bump=.13)
        elif kind == 'nem': heap(k, r * .74, .040, 15, ['mt#a8662a', 'mt#8f4f1e', 'mt#b87a34'], .018, 7, 'roll', .020)
        elif kind == 'chicken': heaped(k, r * .82, .042, (0, 1), sd, .010, bump=.17, fine=.8); [lump(k, *(lambda q: (q[0], .030 + .026 * (1 - (q[0] ** 2 + q[1] ** 2) / (r * r)), q[1]))(at_(.66)), g.uniform(.020, .030), .010, g.uniform(.013, .018), 'mt#' + ('ecd9ac', 'dfb85a', 'f0e2c0')[i % 3], sd + i, (8, 5), .18, g.uniform(0, 180)) for i in range(7)]
        elif kind == 'mix':                                                                     # vegetables fried together: cauliflower, carrots, black fungus, a little green
            heaped(k, r * .84, .044, (2, 0), sd, .010, bump=.15)
            for n_, sz, cs, r_ in ((8, (.015, .012, .014), ('f1e8cc', 'e9dcb4'), .30), (3, (.013, .0034, .010), ('e2742a',), .10), (3, (.015, .006, .011), ('33241b', '46342a'), .32), (3, (.017, .005, .008), ('6f9a3a', '8ab44c'), .24)):
                for i in range(n_): u, w = at_(.62); lump(k, u, .026 + .036 * (1 - (u * u + w * w) / (r * r)), w, *sz, 'mt#' + cs[i % len(cs)], sd + i + n_ * 7, (8, 5) if n_ > 5 else (7, 4), r_, i * 50)
        elif kind == 'greens': [k.tube([(u - math.cos(b) * .026, .020 + .010 * (i % 3), w - math.sin(b) * .026), (u, .026 + .010 * (i % 3), w), (u + math.cos(b) * .026, .020 + .010 * (i % 3), w + math.sin(b) * .026)], .0048, 'mt#' + ('6f9a3a', '86b04c', '557f2c')[i % 3], n=6) for i, ((u, w), b) in enumerate((at_(.62), g.uniform(0, 3.14)) for _ in range(26))]
        elif kind == 'meat': heaped(k, r * .78, .040, (2, 1), sd, .010, bump=.17)
def glasscup(k, x, z, c='c98a2a', h=.095, r=.034):
    with k.at(x, 0, z): k.lathe([(.001, .008), (r * .84, .008), (r * .96, h * .62)], 'tea#' + c, 18); k.disc(r * .95, h * .62, 'tea#' + c, 18); k.lathe([(r * .80, 0), (r * .86, .003), (r, h), (r * .965, h), (r * .86, .010)], 'glassjar' if 'glassjar' in M else 'glass', 20)
def feast(k, L, seats, glasses=(), seed=1):
    """a table laid: L: (x, z, dish), seats: (x, z, which way the sticks lie)"""
    [dish(k, *q) for q in L]; g = rng(seed)
    for i, (x, z, a) in enumerate(seats): ricebowl(k, x, z, i); q = math.radians(a); chopsticks(k, x + math.cos(q) * .10, z - math.sin(q) * .10, a + 90 + g.uniform(-12, 12))
    [glasscup(k, *q) for q in glasses]
# ── Tết ──
def garland(k, path, cs, r, seed, dens=55):
    """tinsel: fine bright needles standing off a string in all directions, its colour changing every hand's breadth; small flowers punched from foil along it"""
    P = np.asarray(path, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = int(s[-1] * dens * 10); g = rng(seed); t = np.sort(g.uniform(0, s[-1], n)); at = lambda t: np.stack([np.interp(t, s, P[:, i]) for i in range(3)], -1); Q = at(t); d = nrm(g.normal(0, 1, (n, 3))); e = nrm(np.cross(d, g.normal(0, 1, (n, 3)))) * .0022; o = d * (r * g.uniform(.80, 1.35, (n, 1))); c_ = (np.floor(t / .085).astype(int) + (g.random(n) < .22) * g.integers(1, len(cs), n)) % len(cs)
    for j, c in enumerate(cs): i = np.flatnonzero(c_ == j); V = np.stack([Q[i] - e[i], Q[i] + e[i], Q[i] + o[i]], 1).reshape(-1, 3); (k.add(V, np.repeat(nrm(np.cross(e[i], o[i]) + [0, 1e-6, 0]), 3, 0), np.zeros((len(V), 2)), np.arange(len(V)).reshape(-1, 3), 'foil#' + c, lm=0) if len(i) else None)
    for j in range(int(s[-1] / .045)): p = at(np.array([(j + .5) * .045]))[0]; d_ = nrm(g.normal(0, 1, 3) + [0, -.3, 0]); petals(k, p + d_ * r * .75, d_, .0125, .003, 5, 'foil#' + ('2a86d0', 'e0b430', '8a3cc4', '2a9c50', 'd83a3a')[int(g.integers(5))], .1, .62, 1, seg=1)
def grown(k, p, d, L, w, n, g, out, mat, spread=.55, up=.12):
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); m = p + d * L * .5 + g.normal(0, L * .05, 3); e = p + d * L + [0, L * .05, 0]; k.tube([tuple(q) for q in cr([p, m, e], 2)], [w, w * .90, w * .80, w * .72, w * .62], mat, n=7 if w > .008 else 4); out += [(m, d, w), (e, d, w)]
    if n:
        for _ in range(2 + (g.random() < .55)): grown(k, p + (e - p) * g.uniform(.45, 1.), d + g.normal(0, spread, 3) + [0, up, 0], L * g.uniform(.52, .80), w * .58, n - 1, g, out, mat, spread, up)
M.update(herbs17=dict(map='herbs17', color='#ffffff', tile=[1, 1], clamp=True, rough=.46, alpha='cut'))      # (drawn once for either side: leaf17)
