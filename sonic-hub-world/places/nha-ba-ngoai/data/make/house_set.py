"""The set of dark wood of the long room and what stood by it, by the measures the photographs give: the backs from one taken straight at the bench (14/2/2009), the arms, seats and heights from five of 11/8/2013 solved together, the great mirror from
three of Tết 2012, the television and its cupboard from 1/1/2010. Metres; a thing stands on y 0 about x 0 with its rear at z 0, its front to +z."""
from house_things import *
FO, PO, GA, MID, EG, EE = .1225, .042, .102, .043, .093, .056                                 # a back, from the middle of a bay outward: half the carved field, a post, a gap, the bar two bays share; at an end a gap and the end post
BAY = 2 * (FO + PO + GA) + MID; SEAT, DEEP = .402, .70; half = lambda bays: (bays - 1) / 2 * BAY + FO + PO + EG + EE
SETW = 'sofaw'
SIDE = np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1.]])                      # turns a thing drawn on (away from the wall, up) into place: what extrude() pulls upward then goes across
def bow(k, P, w, z0, z1, mat):
    """a bent bar cut from a board, along P (x, y), w wide at each of its points, from z0 to z1"""
    P, w = np.asarray(P, float), np.asarray(w, float); t = np.gradient(P, axis=0); n = nrm(np.stack([-t[:, 1], t[:, 0]], 1)); q = np.r_[P + n * w[:, None] / 2, (P - n * w[:, None] / 2)[::-1]]
    with k.at(rx=90): k.extrude(np.c_[q[:, 0], -q[:, 1]], z0, z1, mat, lm=0, bottom=True)
ARM = [(.030, .662), (.300, .660), (.560, .656), (.600, .639), (.648, .611), (.660, .602), (.668, .590), (.672, .568), (.671, .550), (.666, .545), (.642, .545), (.637, .549), (.636, .560), (.628, .574), (.546, .621), (.300, .625), (.030, .626)]
def _arm(k, x):
    """an arm: a board that breaks down at its end over a shoulder on to the front post; under it an upright slat between two bows that turn their backs to it, thick in the middle, their ends drawn out thin, held by two rods"""
    m = SETW; c = .35; u = np.linspace(-1, 1, 9)
    with k.at(x, 0, 0, m=SIDE): k.extrude(ARM, -.032, .032, m, lm=0, bottom=True)
    k.box(x - .027, SEAT - .002, .638, x + .027, .552, .670, m, r=.005, grain='y')
    with k.at(x, 0, 0, ry=-90):
        k.box(c - .0175, SEAT, -.007, c + .0175, .626, .007, m, r=.003, grain='y', lm=0)
        for q in (-1, 1): bow(k, [(c + q * (.040 + .072 * abs(t) ** 1.9), .515 + .108 * t) for t in u], .005 + .023 * (1 - np.abs(u) ** 1.8), -.009, .009, m)
        for y in (.572, .468): k.cyl((c - .050, y, 0), (c + .050, y, 0), .0045, m, n=6)
def seatmat(k, x, w, d, z, mat, t=.027):
    """a plush mat: thick, its field a little hollow, its shaggy rim falling over the edge of the seat, a tuft standing out here and there"""
    n, m = 31, 15; U, V = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m)); g = rng(int(x * 1000) % 97, 7); e = np.maximum(np.abs(U), np.abs(V)); f = np.clip((1 - e) / .10, 0, 1) ** .45; j = g.normal(0, 1, U.shape); rim = (e > .80) * f
    X = x + U * w / 2 * (1 + .012 * np.sin(V * 17) + .008 * j * (e > .98)); Z = z - V * d / 2 * (1 + .012 * np.sin(U * 21) + .008 * j * (e > .98)); k.net(np.stack([X, SEAT + .002 + t * f * (.86 + .14 * np.clip((e - .55) / .25, 0, 1)) + .0022 * j * rim, Z], 2), mat, uv=np.stack([(U + 1) / 2, (V + 1) / 2], 2), lm=36)
def bench(k, bays=3, mats_='matred', cush=(), seat=True):
    """the carved bench: three bays, each with the long-life sign between two bars, narrow gaps between the posts; an armchair is a bay of it"""
    m = SETW; h = half(bays); b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); C = [(i - (bays - 1) / 2) * BAY for i in range(bays)]
    # the back leans a little; its own height counts from the seat
    with k.at(0, SEAT, .050, rx=-2.6):
        y = lambda v: v - SEAT; k.box(-h - .010, y(.920), -.036, h + .010, y(.993), .010, m, r=.017, grain='x'); b(-h, y(.385), -.026, h, y(.421), .001, grain='x')
        for s in (-1, 1): a0, a1 = sorted((s * h, s * (h - EE))); b(a0, y(.40), -.030, a1, y(.93), .003, grain='y')
        for i, c in enumerate(C):
            for s in (-1, 1): a0, a1 = sorted((c + s * FO, c + s * (FO + PO))); b(a0, y(.41), -.024, a1, y(.93), 0, grain='y')
            if i: b(c - BAY / 2 - MID / 2, y(.41), -.024, c - BAY / 2 + MID / 2, y(.93), 0, grain='y')
            b(c - FO, y(.811), -.022, c + FO, y(.849), -.002, lm=0, grain='x'); b(c - FO, y(.507), -.022, c + FO, y(.548), -.002, lm=0, grain='x')
            pq(k, c - FO, y(.548), c + FO, y(.811), -.007, 'fret', lm=0); pq(k, c - FO, y(.548), c + FO, y(.811), -.017, 'fret', lm=0, back=True)
    for s in (-1, 1): _arm(k, s * (h - .032)); b(s * (h - EE / 2) - EE / 2, 0, .016, s * (h - EE / 2) + EE / 2, SEAT - .01, .064, grain='y'); b(s * (h - .038) - .034, 0, .612, s * (h - .038) + .034, SEAT - .026, .680, r=.005, grain='y')
    k.box(-h - .008, SEAT - .026, .030, h + .008, SEAT, DEEP, m, r=.008, grain='x'); b(-h + .06, .285, .646, h - .06, SEAT - .026, .670, grain='x'); b(-h + .06, .285, .030, h - .06, SEAT - .026, .050, lm=0, grain='x'); [b(s * (h - .038) - .012, .285, .06, s * (h - .038) + .012, SEAT - .026, .62, lm=0, grain='z') for s in (-1, 1)]
    for s in (-1, 1): k.box(s * (h - .082) - .0015, .292, .6702, s * (h - .082) + .0015, SEAT - .032, .6712, 'mt#a59a8e', lm=0)                # the line cut beside each leg, rubbed pale
    k.box(-h + .075, SEAT - .034, .6702, h - .075, SEAT - .0325, .6710, 'mt#8a7d72', lm=0)
    if mats_: [seatmat(k, c, BAY - (.030 if bays > 1 else .070), .50, .37, mats_) for c in C]
    for x, c, a in cush:
        with k.at(x, SEAT + .045, .205, rx=68, rz=a): pillow(k, .40, .40, .12, c, uv=np.stack(np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 15)), 2) if c in ('patch', 'damask') else None)
    if seat: k.solid((-h, 0, 0), (h, .95, DEEP))
def armchair(k, mats_='matred', cush=()): bench(k, 1, mats_, cush)
def teatable(k, w=1.08, d=.55, h=.525, cloth='lace'):
    """the low table of the set: thick glass over a cloth, under its edge a moulding in steps, an apron no deeper than a hand is wide, square legs; low down two long rails and slats laid across them. It stands about its middle"""
    m = SETW; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); X, Z = w / 2, d / 2
    for e, y0, y1, r in ((.004, h - .036, h - .010, .009), (.013, h - .046, h - .034, .004)): b(-X + e, y0, -Z + e, X - e, y1, Z - e, r=r, grain='x', lm=(30 if e < .01 else 0))
    for s in (-1, 1): b(-X + .034, h - .110, s * (Z - .044) - .010, X - .034, h - .046, s * (Z - .044) + .010, grain='x'); b(s * (X - .044) - .010, h - .110, -Z + .034, s * (X - .044) + .010, h - .046, Z - .034, grain='z')
    for x in (-X + .064, X - .064):
        for z in (-Z + .064, Z - .064):
            b(x - .035, 0, z - .035, x + .035, h - .046, z + .035, r=.005, grain='y'); sx, sz = np.sign(x), np.sign(z)
            k.box(x - sx * .0385 - .0012, h - .108, sz * (Z - .034), x - sx * .0385 + .0012, h - .048, sz * (Z - .034) + sz * .0009, 'mt#a59a8e', lm=0); k.box(sx * (X - .034), h - .108, z - sz * .0385 - .0012, sx * (X - .034) + sx * .0009, h - .048, z - sz * .0385 + .0012, 'mt#a59a8e', lm=0)      # the joint beside each leg, rubbed pale
    for s in (-1, 1): b(-X + .060, .158, s * (Z - .064) - .013, X - .060, .200, s * (Z - .064) + .013, grain='x', lm=0)
    for x in np.linspace(-X + .135, X - .135, 10): b(x - .017, .166, -Z + .074, x + .017, .183, Z - .074, r=.003, grain='z', lm=0)
    if cloth: pq2(k, -X + .060, -Z + .058, X - .060, Z - .058, h - .0088, cloth, 64)
    k.box(-X, h - .0075, -Z, X, h, Z, 'glasstop', lm=0); e = 'gl#7fae9c'; [k.box(*q, e, lm=0) for q in ((-X, h - .0068, Z - .0005, X, h - .0008, Z + .0004), (-X, h - .0068, -Z - .0004, X, h - .0008, -Z + .0005), (-X - .0004, h - .0068, -Z, -X + .0005, h - .0008, Z), (X - .0005, h - .0068, -Z, X + .0004, h - .0008, Z))]; k.solid((-X, 0, -Z), (X, h, Z))
M.update(apron13=dict(cut('apron13', '#6f9bf4', .24), two=True, shine=.7))
def carvedstand(k, h=.512, r=.207, n=5):
    """the round carved stand with paper lace on it (2008 before the mirror, 2013 by the bench): a wide top with a round lip and a step under it, between the legs an apron pierced with a coin between two leaves, its lower edge hung in a bow; the legs begin in a knob beyond the top, swell out, draw in and
    run into a disc near the floor, a curl on their inner side, their feet turned up"""
    m = 'blackw'; lat = lambda P, q=44, lm=0: k.lathe([(a * r, h + b) for a, b in P], m, q, lm)
    lat([(.005, -.030), (.86, -.030), (.90, -.0265), (.955, -.0245), (.985, -.018), (1., -.0105), (.992, -.0045), (.975, -.0008), (.962, 0)]); k.disc(r * .962, h, m, 44, lm=34); k.lathe([(r * .9985, h - .0128), (r * 1.0012, h - .0105), (r * .996, h - .0062)], 'mt#6e5f56', 44)
    R_ = r * .845; u = np.linspace(0, 1, 8)
    for i in range(n):
        a0, a1 = (math.radians((i + q) * 360 / n + 12) for q in (.06, .94)); A = a0 + (a1 - a0) * u; k.net(np.array([[(math.cos(a) * (R_ - .006 * (1 - v)), h - .030 - .098 * (1 - v), -math.sin(a) * (R_ - .006 * (1 - v))) for a in A] for v in (0, .5, 1)]), 'apron13', two=True, uv=np.array([[(q, v) for q in u] for v in (0, .5, 1)]), lm=0, thick=.004)
    f = max(h - .36, .17); S = cr([(r * .84, h - .036), (r * .90, h - .064), (r * 1.06, h - .104), (r * 1.20, h - .155), (r * 1.19, h - .215), (r * 1.02, h - .285), (r * .87, f), (r * .84, (f + .06) / 2 + .02), (r * .90, .065), (r * 1.04, .030), (r * 1.18, .017), (r * 1.25, .034), (r * 1.20, .054)], 3); w = np.interp(np.linspace(0, 1, len(S)), [0, .10, .25, .42, .6, .85, 1], [.0175, .0195, .0265, .0245, .0185, .0160, .0100])
    for i in range(n):
        with k.at(ry=i * 360 / n + 12), k.at(m=np.diag([1., 1., .86, 1.])):
            k.tube([(x, y, 0) for x, y in S], list(w), m, n=10); k.ball(r * 1.010, h - .049, 0, .0175, m, 12, 8); k.tube([(r * .88, h - .066, 0), (r * .955, h - .058, 0), (r * 1.0, h - .049, 0)], [.018, .0125, .0135], m, n=8); k.ball(r * 1.19, .053, 0, .012, m, 8, 5)
            k.tube([(x, y, 0) for x, y in cr([(r * 1.10, h - .125), (r * 1.03, h - .150), (r * .93, h - .152), (r * .87, h - .178), (r * .89, h - .205), (r * .95, h - .204), (r * .955, h - .186)], 3)], list(np.interp(np.linspace(0, 1, 19), [0, .3, 1], [.016, .0135, .0085])), m, n=8); k.ball(r * .925, h - .190, 0, .0115, m, 9, 6)
            k.box(r * .74, h - .128, -.021, r * .870, h - .030, .021, m, r=.005, grain='y')
    k.lathe([(.001, .058), (r * .80, .058), (r * .85, .068), (r * .82, .080)], m, 28); k.disc(r * .82, .080, m, 28); k.solid((-r * 1.15, 0, -r * 1.15), (r * 1.15, h, r * 1.15))
def moulded(k, x0, y0, x1, y1, prof, mat):
    """a moulding round a frame, mitred: prof (how far in from the outer edge, how far out from the wall)"""
    for (a, za), (b_, zb) in zip(prof[:-1], prof[1:]):
        A = [(x0 + a, y0 + a), (x1 - a, y0 + a), (x1 - a, y1 - a), (x0 + a, y1 - a)]; B = [(x0 + b_, y0 + b_), (x1 - b_, y0 + b_), (x1 - b_, y1 - b_), (x0 + b_, y1 - b_)]
        for i in range(4):
            j = (i + 1) % 4; P = np.array([(*A[i], za), (*A[j], za), (*B[j], zb), (*B[i], zb)]); n = nrm(np.cross(P[1] - P[0], P[2] - P[0])); u = P[:, :2] if i % 2 == 0 else P[:, 1::-1]; k.add(P, [n] * 4, u, [[0, 1, 2], [0, 2, 3]], mat, lm=0)
M.update(crest12=dict(cut('crest12', '#6f9bf4', .22), two=False, shine=.8))
def carved(k, h):
    """the carving on the mirror's head (crest.py), a net bent after its heights"""
    import crest; H, on = crest.heights(420); w = cv2.GaussianBlur(on, (0, 0), 4.) + 1e-3; Z = cv2.GaussianBlur((H * on).astype(np.float32), (0, 0), 4.) / w; n, m = 43, 12; U, V = np.linspace(0, 1, n), np.linspace(0, 1, m); at = lambda u, v: float(Z[min(int((1 - v) * H.shape[0]), H.shape[0] - 1), min(int(u * H.shape[1]), H.shape[1] - 1)])
    k.net(np.array([[(crest.X0 + u * (crest.X1 - crest.X0), h + crest.Y0 + v * (crest.Y1 - crest.Y0), .030 + 1.15 * at(u, v)) for u in U] for v in V]), 'crest12', uv=np.array([[(u, v) for u in U] for v in V]), lm=0)
def mirror(k, lean=7.9):
    """the great mirror on its nails, its foot at y 0 and 6 cm from the wall, its head leaning out: 78 cm wide between its corners, which stand 3 cm further out and curl below; 1.37 m high, carved roses along its head. A row of beads runs round the glass"""
    m = 'blackw'; w, h, e = .775, 1.377, .034; f = .092; X = w / 2; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.010, lm=0), **o}); g = rng(5); y0, y1 = .036, h
    with k.at(0, 0, .040, rx=lean):
        k.box(-X + .01, y0 + .01, -.022, X - .01, y1 - .01, .0, m); k.quad((-X + f, y0 + f, .010), (X - f, y0 + f, .010), (X - f, y1 - f, .010), (-X + f, y1 - f, .010), 'mirror', lm=20)
        moulded(k, -X, y0, X, y1, [(0, -.022), (0, .016), (.006, .024), (.018, .031), (.034, .035), (.050, .032), (.064, .024), (.070, .016), (.084, .016), (.0925, .010)], m)
        n1, n2 = 34, 66; [k.ball(x, y, .018, .0062, m, 4, 3) for y in (y0 + .078, y1 - .078) for x in np.linspace(-X + .080, X - .080, n1)]; [k.ball(s * (X - .078), y, .018, .0062, m, 4, 3) for s in (-1, 1) for y in np.linspace(y0 + .095, y1 - .095, n2)]
        for s in (-1, 1):
            for a, c in ((.012, .235), (h - .238, h + .002)): b(min(s * (X - .030), s * (X + e)), a, -.022, max(s * (X - .030), s * (X + e)), c, .030, grain='y')
            ribbon(k, cr([(s * (X + e - .012), .040), (s * (X + e - .014), .012), (s * (X - .010), .004), (s * (X - .055), .012), (s * (X - .100), .010), (s * (X - .128), -.004), (s * (X - .118), -.020), (s * (X - .100), -.012)])[::s], .026, -.016, .030, m); k.ball(s * (X - .016), .014, .012, .020, m, 9, 6)
        k.box(-X - .004, h - .004, -.022, X + .004, h + .010, .036, m, r=.004, lm=0)
        carved(k, h)
def mirrorat(k, XE, z=1.815, y=.764): 
    with east(k, XE, z, y): mirror(k)
def tallstand(k, h=.76, r=.158):
    """the high stand for flowers: a round top, a pierced apron, four slender legs that bow out and in and are tied by a cross low down"""
    m = 'blackw'; k.lathe([(.001, h - .026), (r * .90, h - .026), (r * .97, h - .020), (r, h - .012), (r * .985, h - .003), (r * .95, h)], m, 30); k.disc(r * .95, h, m, 30, lm=30); k.lathe([(r * .74, h - .100), (r * .80, h - .092), (r * .76, h - .080), (r * .74, h - .026)], m, 26)
    for i in range(4):
        with k.at(ry=90 * i + 45): ribbon(k, cr([(r * .70, h - .030), (r * 1.02, h - .070), (r * 1.10, h - .150), (r * .92, h - .270), (r * .80, h - .42), (r * .82, h - .60), (r * 1.02, .055), (r * 1.10, .012)], 4), .026, -.015, .015, m); k.box(0, .165, -.010, r * .84, .185, .010, m, r=.002, lm=0)
    k.solid((-r, 0, -r), (r, h, r))
def tvcabinet(k):
    """the low dark cupboard along the wall, 1.54 m: a thick top with three grooves, at each side a drawer over a door with a pale knob, an open slot in the middle for the player and a flap under it. Its back to the wall, about its middle"""
    m = 'darkw'; w, h, d = 1.475, .672, .515; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); X = w / 2; C = .235
    b(-X - .034, h - .046, 0, X + .034, h, d + .036, r=.007, grain='x'); [k.box(-X - .034, y, d + .0355, X + .034, y + .0022, d + .0368, 'mt#8f8378', lm=0) for y in (h - .030, h - .019)]
    [b(s * (X - .036) - .036, 0, .01, s * (X - .036) + .036, h - .046, d, grain='y') for s in (-1, 1)]; [b(s * (C + .014) - .014, .06, .01, s * (C + .014) + .014, h - .046, d - .004, grain='y') for s in (-1, 1)]; b(-X + .05, 0, d - .040, X - .05, .070, d - .012, grain='x'); b(-X + .05, h - .062, d - .030, X - .05, h - .046, d - .004, lm=0, grain='x'); b(-X + .02, .06, .012, X - .02, h - .05, .024, lm=0)
    for s in (-1, 1):
        a0, a1 = sorted((s * (C + .030), s * (X - .074)))
        for y0, y1 in ((.075, .440), (.448, h - .064)): b(a0, y0, d - .022, a1, y1, d - .006, grain='x'); field(k, rect(a0 + .026, y0 + .026, a1 - .026, y1 - .026), [(0, d - .0058), (.008, d - .001), (.020, d + .002)], m, lm=0)
        k.ball(s * (C + .062), .380, d + .010, .013, 'pl#cfc8b8', 10, 7); b(a0, .440, d - .030, a1, .448, d - .008, lm=0)
    b(-C, .512, d - .024, C, h - .050, d - .008, grain='x'); b(-C, .436, .03, C, .450, d - .010, grain='x', lm=20); b(-C, .075, d - .022, C, .434, d - .007, grain='x'); k.box(-.19, .452, .12, .13, .496, d - .030, 'pl#1b1c1f', r=.004); k.box(-.17, .468, d - .031, .03, .474, d - .029, 'gl#3a4a7a', lm=0); k.box(.150, .452, .15, .215, .480, d - .06, 'pa#d8d4c8', r=.002)
    k.solid((-X - .03, 0, 0), (X + .03, h, d + .035))
def tvboard(k):
    """the board under the television, its front edge cut in waves, on four short legs of steel"""
    x = np.linspace(-.435, .435, 58); y = .088 + .009 * np.cos(x * 43.3); k.net(np.array([[(a, b, .200) for a, b in zip(x, y)], [(a, .118, .200) for a in x]]), 'darkw', lm=0); k.net(np.array([[(a, .118, .200) for a in x], [(a, .118, -.20) for a in x]]), 'darkw', lm=24); k.box(-.435, .098, -.20, .435, .116, .196, 'darkw', lm=0)
    for sx in (-1, 1):
        for z in (-.14, .13):
            with k.at(sx * .308, 0, z): k.lathe([(.034, 0), (.036, .005), (.026, .014), (.021, .024), (.021, .070), (.027, .092), (.027, .099)], 'steelm', 16)
def tubetv(k, show='tvglass', w=.725, h=.525):
    """the tube television of 2010: a flat silver face, its sides turned back at a slant with a black loudspeaker let into each, a deep ribbed back. Its face at z 0"""
    s, d = 'me#a7adb2', 'pl#24272a'; X = w / 2; F_ = X - .068; Z = -.082; y0, y1 = 0., h
    k.box(-F_, y0, Z, F_, y1, 0, s, r=.006); k.box(-X + .01, y0 + .012, -.150, X - .01, y1 - .012, Z + .002, d, r=.02); k.add(*frustum((-.33, .02, .33, h - .03), (-.20, .08, .20, h - .14), -.150, -.40), d, lm=0)
    for q in (-1, 1):
        L = math.hypot(X - F_, -Z); a = math.degrees(math.atan2(-Z, X - F_))
        with k.at(q * F_, 0, 0, ry=a if q > 0 else 180 - a):                                 # along the slant: x from the face back to the side
            u = 1 if q > 0 else -1; bx = lambda x0, y, z, x1, y_, z_, m: k.box(x0, y, min(z * u, z_ * u), x1, y_, max(z * u, z_ * u), m, lm=0); bx(0, y0, -.02, L, y1, .001, s); bx(.010, y0 + .020, 0, L - .012, y1 - .020, .0020, 'mt#2b3038')
        k.add([(q * F_, y1, 0), (q * X, y1, Z), (q * F_, y1, Z)], [(0, 1, 0)] * 3, np.zeros((3, 2)), [[0, 1, 2]] if q > 0 else [[0, 2, 1]], s, lm=0)
    [k.box(q * (X - .0095) - .0012, .05 + i * .020, -.146, q * (X - .0095) + .0012, .058 + i * .020, -.088, 'pl#3a3e42', lm=0) for q in (-1, 1) for i in range(20)]
    a, b, c, e = -.246, .246, .108, h - .050; k.box(a - .010, c - .010, -.002, b + .010, e + .010, .0022, 'gl#14171a', lm=0); k.quad((a, c, .0030), (b, c, .0030), (b, e, .0030), (a, e, .0030), show, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=30); k.box(-.095, .022, -.001, .085, .050, .0035, 'pl#8d9398', r=.002, lm=0); k.box(.032, .033, .0035, .040, .039, .0050, 'gl#c8261e', lm=0); k.box(-.055, .072, -.001, .055, .086, .0014, 'pl#5a6066', lm=0)
def monitor04(k):
    """a tube screen of about 2000 in grey-white, seen from beside: a frame, a body that falls away behind in a curve, slots in its flank; a window open on it"""
    m = 'pl#dcdbd0'; k.box(-.178, .02, -.030, .178, .345, .020, m, r=.010); k.box(-.152, .058, .018, .152, .322, .0225, 'pl#2a2c2e', lm=0); pq(k, -.142, .068, .142, .312, .0240, 'win98', 40)
    Z = np.array([-.030, -.09, -.16, -.23, -.29, -.33]); f = np.array([1., .98, .90, .74, .55, .40]); A = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(4): (ax, ay), (bx, by) = A[i], A[(i + 1) % 4]; k.net(np.array([[(p[0] * .166 * q, .180 + p[1] * .150 * (q if p[1] > 0 else .55 + .45 * q), z) for p in ((ax, ay), ((ax + bx) / 2, (ay + by) / 2), (bx, by))] for z, q in zip(Z, f)]), m, lm=12, two=True)
    k.box(-.066, .110, -.331, .066, .240, -.328, m, lm=0); [k.box(s * .1635 - .0012, .10 + j * .012, -.150, s * .1635 + .0012, .105 + j * .012, -.085, 'pl#a9a89e', lm=0) for s in (-1, 1) for j in range(12)]
def settop(k):
    """the flat grey box on the television, its lid bowed a little"""
    x = np.linspace(-.205, .205, 13); lid = lambda v: .022 + .012 * (1 - (v / .205) ** 4); c = 'pl#6d737b'; k.net(np.array([[(v, lid(v), z) for v in x] for z in (.105, -.15)]), c, lm=16); k.box(-.205, 0, -.15, .205, .006, .105, 'pl#33363a', lm=0)
    for z, n in ((.105, 1), (-.15, -1)): k.net(np.array([[(v, .004, z) for v in x][::n], [(v, lid(v), z) for v in x][::n]]), c, lm=0)
    for q in (-1, 1): k.box(q * .205 - .001, .004, -.15, q * .205 + .001, .023, .105, c, lm=0)
    k.box(-.16, .010, .1052, -.05, .019, .1062, 'gl#1c1f24', lm=0)
def flutedjug(k, h=.27):
    """the white jug with two scrolled handles and roses in relief"""
    k.lathe([(.046, 0), (.050, .006), (.042, .018), (.036, .034), (.058, .066), (.078, .110), (.078, .150), (.056, .190), (.048, .214), (.058, .244), (.072, h), (.066, h), (.052, .244), (.001, .240)], 'gl#eef0ee', 26); g = rng(3)
    for s in (-1, 1): k.tube([tuple(q) for q in cr([(s * .052, .222, 0), (s * .088, .250, 0), (s * .118, .226, 0), (s * .108, .176, 0), (s * .084, .142, 0), (s * .100, .118, 0), (s * .092, .104, 0)], 4)], .0070, 'gl#eef0ee', n=6)
    [k.ball(.079 * math.sin(a), .128 + dy, .079 * math.cos(a), .0085, 'gl#eef0ee' if i % 3 else 'gl#e6b8be', 6, 4, .8) for i, (a, dy) in enumerate(((0, 0), (.16, .014), (-.16, .010), (.08, -.016), (-.09, -.018), (.24, -.006), (-.25, -.004)))]
def bambooshelf(k, p=''):
    """the little shelf of cane in the corner by the doors: four canes, four boards of split cane, on them the telephone, a jar, odds and ends"""
    c = 'mt#b98d50'; W_, D_ = .22, .15
    for sx in (-1, 1):
        for sz in (-1, 1): k.tube([(sx * W_, 0, sz * D_), (sx * W_ * .98, .72, sz * D_), (sx * W_, 1.42, sz * D_)], .013, c, n=7); [k.ball(sx * W_ * .99, y, sz * D_, .0165, c, 7, 4, .5) for y in (.28, .56, .85, 1.12)]
    for y in (.16, .52, .90, 1.30): k.box(-W_ - .01, y, -D_ - .01, W_ + .01, y + .014, D_ + .01, 'mt#c79f62', r=.004, lm=16)
    with k.at(.02, .914, .01, ry=12): k.box(-.10, 0, -.09, .10, .050, .09, 'pl#2a2c30', r=.012); k.box(-.105, .050, -.085, -.045, .085, .085, 'pl#232529', r=.014); [k.box(-.012 + i * .030, .050, -.04 + j * .028, .008 + i * .030, .054, -.022 + j * .028, 'pl#c9c9c4', lm=0) for i in range(3) for j in range(4)]
    with k.at(-.10, .534, 0): k.lathe([(.045, 0), (.052, .01), (.052, .12), (.030, .16), (.030, .18), (.001, .18)], 'gl#d8ccb0', 18)
    with k.at(.08, .534, .02): k.lathe([(.040, 0), (.055, .04), (.050, .11), (.028, .15), (.034, .17), (.001, .165)], 'bluewhite', 18)
    with k.at(.0, 1.314, 0): k.lathe([(.050, 0), (.075, .05), (.060, .12), (.040, .15), (.046, .16), (.001, .155)], 'crackle', 20)
    k.solid((-W_, 0, -D_), (W_, 1.4, D_))
def panelstool(k, w=.34, h=.44):
    """a square stool of the same wood, a raised panel let into its seat"""
    m = SETW; X = w / 2; k.box(-X, h - .045, -X, X, h - .008, X, m, r=.006, grain='x');
    k.box(-X + .035, h - .010, -X + .035, X - .035, h, X - .035, m, r=.006, lm=20, grain='x'); [k.box(sx * (X - .03) - .021, 0, sz * (X - .03) - .021, sx * (X - .03) + .021, h - .04, sz * (X - .03) + .021, m, r=.004, grain='y') for sx in (-1, 1) for sz in (-1, 1)]
    for a in (0, 90): 
        with k.at(ry=a): [k.box(-X + .03, h - .115, s * (X - .032) - .009, X - .03, h - .045, s * (X - .032) + .009, m, r=.003, lm=0, grain='x') for s in (-1, 1)]
    k.solid((-X, 0, -X), (X, h, X))
def counter08(k):
    """what parted the front from the back in 2008-2009: a sheet of pale board to the floor under a thin white top, 1.40 m from the wall. Its face to +z, its wall end at x .70"""
    k.box(-.697, 0, -.150, .697, .930, .160, 'pl#cdb68e', r=.003, lm=40); k.box(-.700, .930, -.180, .700, .950, .180, 'pl#e4e2da', r=.004); k.solid((-.7, 0, -.18), (.7, .95, .18))
def oncounter(k):
    """on it, from its free end to the wall: folded clothes, four helmets, two bottles, two tall boxes left from Tết"""
    with k.at(-.50, 0, .02): cloths_(k, ('d8702a', 'e6e2d4', '5a4636', 'cfc8b4'))
    with k.at(-.30, 0, .07, ry=25): helmet(k, '6a1018')
    with k.at(-.06, 0, .05, ry=-30): helmet(k, 'b9bec2')
    with k.at(.17, 0, .06, ry=60): helmet(k, '1f4f9a', True)
    with k.at(.335, 0, -.05): helmet(k, 'b4b8ba')
    with k.at(.335, .150, -.03, ry=20): cloths_(k, ('4a4a50',), .30, .20)
    with k.at(.465, 0, -.02): winebottle(k, '15241a', 'e9e2c8')
    with k.at(.545, 0, -.05): winebottle(k, '2a0f14', 'e4d9b8', 'c9a23a')
    for x, c, d in ((.590, '7a1c20', 'c9a24a'), (.655, 'dcc9a2', 'c0506a')):
        with k.at(x, 0, .06): k.box(-.030, 0, -.045, .030, .355, .045, 'pa#' + c, r=.003); [k.ball(-.016 + .032 * (i % 2), .06 + i * .055, .0452, .009, 'pa#' + d, 6, 4) for i in range(5)]
def intercom(k, aged=True):
    """by the doors, a board of switches 15 by 29 cm, 2 cm deep: a white frame round a speckled grey face; at its head a black block with red leads and a small box, in the middle the bell, its upper half standing out under a bronze grille, a round eye between two screws; below a round switch and a square one, white in 1995 and gone yellow by 2009; a wire up to the ceiling (a print of 1995, a photograph of 2009)"""
    c, o, e = ('d9d3b4', 'b9924a', '3b2d26') if aged else ('efe9dc', 'eae3d2', 'c98a4e'); fr = 'pl#dad8cc' if aged else 'pl#efebe0'
    [k.box(x0, y0, 0, x1, y1, .024, fr, r=.002, skip='z', lm=0) for x0, y0, x1, y1 in ((-.075, 0, -.070, .295), (.070, 0, .075, .295), (-.070, 0, .070, .005), (-.070, .290, .070, .295))]; k.box(-.070, .005, .0, .070, .290, .021, 'mt#a9aaa6', skip='z', lm=0)
    g = rng(29); P = np.stack([g.uniform(-.068, .068, 300), g.uniform(.007, .288, 300)], 1); k.add([(x + dx, y + dy, .0213) for x, y in P for dx, dy in ((-.0022, 0), (0, -.0018), (.0022, 0), (0, .0018))], [(0, 0, 1)] * 1200, np.zeros((1200, 2)), [[i * 4 + a, i * 4 + b, i * 4 + d] for i in range(300) for a, b, d in ((0, 1, 2), (0, 2, 3))], 'mt#c4c5c0' if aged else 'mt#d2d1cb', lm=0)
    [k.ball(x, y, .0220, .0032, 'mt#6a5a4a', 6, 4, .5) for x in (-.062, .062) for y in (.014, .281)]
    k.box(-.040, .243, .021, .012, .272, .040, 'pl#1b1c1f', r=.002, lm=0); [k.tube([tuple(p) for p in cr([(s_, .258, .034), (s_ * 1.25 - .004, .262 + .006 * i, .030), (s_ * 1.4 - .006, .252, .023)], 3)], .0016, 'pl#a8402c', n=4) for i, s_ in enumerate((-.041, -.040))]; k.box(.022, .246, .021, .058, .272, .038, 'pl#' + c, r=.003, lm=0)
    k.box(-.034, .097, .021, .056, .232, .027, 'pl#27304e', r=.004, lm=0); k.box(-.031, .100, .026, .053, .230, .060, 'pl#eeede4', r=.010, lm=0); k.box(-.027, .172, .050, .049, .226, .076, 'pl#eeede4', r=.007, lm=0); [k.box(-.024, .186 + i * .0085, .0745, .046, .191 + i * .0085, .0772, 'mt#8a7350', lm=0) for i in range(4)]; k.box(-.024, .177, .0745, .046, .182, .0770, 'mt#3a332c', lm=0)
    k.cyl((.011, .136, .058), (.011, .136, .0625), .023, 'gl#' + e, n=20); [k.ball(.011 + s * .032, .136, .0605, .0030, 'steelm', 6, 4, .5) for s in (-1, 1)]
    with k.at(-.032, .050, .021, rx=90): k.lathe([(.033, 0), (.033, .012), (.029, .040), (.024, .046), (.001, .047)], 'pl#' + (o if aged else c), 22); k.lathe([(.0165, .0465), (.0165, .0485), (.001, .049)], 'pl#dcd3b8', 16, lm=0)
    k.box(.010, .024, .021, .066, .080, .046, 'pl#' + (o if aged else c), r=.005, lm=0); k.box(.022, .034, .045, .054, .070, .0485, 'pl#' + ('c9a55e' if aged else 'f4efe2'), r=.002, lm=0)
    k.box(-.007, .295, 0, .007, 1.74, .008, 'pl#e4e0d2', skip='z', lm=0)
def redbox(k):
    """the box that stood half on the lace: sides of dark red lacquer 5 cm high, a lid of grey-green cloth, a little domed"""
    k.box(-.105, 0, -.078, .105, .050, .078, 'gl#7a1a18', r=.004); u = np.linspace(-1, 1, 7); k.net(np.array([[(x * .106, .050 + .015 * (1 - x ** 4) * (1 - z ** 4) + (.0005 if abs(x) < 1 and abs(z) < 1 else 0), z * .079) for x in u] for z in u[::-1]]), 'cl#5c6a66', lm=0)
def doilyon(k, r=.150, y=.0015, off=None):
    """paper lace laid on a stand; off (x, z, R): how far its middle lies from that of a top R wide: what stands over the edge hangs down"""
    q = np.linspace(0, 2 * np.pi, 49); F = (0, .35, .62, .80, .90, 1.)
    def p(f, a):
        x, z = r * f * math.cos(a), r * f * math.sin(a)
        if not off: return x, y, -z
        X, Z = x + off[0], -z + off[1]; d = math.hypot(X, Z); o = max(0., d - off[2]); e = min(o, .010); return X * (off[2] + e * .7) / d - off[0] if o else x, y - e * .35 - max(0, o - .010) * .97, Z * (off[2] + e * .7) / d - off[1] if o else -z
    P = [p(f, a) for f in F for a in q]; m = len(q); k.net(np.array(P).reshape(len(F), m, 3)[::-1], 'doily', uv=np.array([[(.5 + .497 * f * math.cos(a), .5 + .497 * f * math.sin(a)) for a in q] for f in F[::-1]]), lm=0)
