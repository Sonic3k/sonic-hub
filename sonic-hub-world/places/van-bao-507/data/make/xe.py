"""What goes by on Vạn Bảo: motorbikes with their riders, a bicycle with flowers behind. Each a part that moves (kind 'ride'), drawn standing still in the middle of the street; the page sends it along (places/ha-noi/round.js). Nobody in particular: helmets, masks and sun jackets, as on any day in June."""
from kit import *; from things_out import *; G0 = -13.4
def curve(P, n=4):
    """a smooth way through points"""
    P = np.asarray(P, float); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); o = []
    for i in range(1, len(Q) - 2):
        for t in np.arange(n) / n: o.append(.5 * (2 * Q[i] + (Q[i + 1] - Q[i - 1]) * t + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * t * t + (3 * Q[i] - Q[i - 1] - 3 * Q[i + 1] + Q[i + 2]) * t ** 3))
    return np.array(o + [Q[-2]])
def limb(k, P, r, mat, n=8, m=3):
    """an arm, a leg, a sleeve: points (x, y, z), a radius at each"""
    q = curve([[*p, s] for p, s in zip(P, r)], m); k.tube(q[:, :3], np.maximum(q[:, 3], .004), mat, n=n)
def trunk(k, S, mat, n=14, m=3, p=2.4):
    """a body: (height, middle x, half depth, half width) from below up, a little squarer than an ellipse"""
    S = curve(S, m); a = np.linspace(0, 2 * np.pi, n, endpoint=False); sq = lambda v: np.sign(v) * np.abs(v) ** (2 / p); P = np.array([[(x + h * sq(np.cos(q)), y, -w * sq(np.sin(q))) for q in a] for y, x, h, w in S]); e = np.roll(P, -1, 1) - np.roll(P, 1, 1); d = np.gradient(P, axis=0); k.ring(P, nrm(np.cross(e, d)), mat, lm=0)
SKIN = 'mt#b98a66'
def head(k, x, y, helmet, mask='cl#8fb0c8', hood=None, hat=False, hair='mt#15110f'):
    ell(k, (x, y, 0), (.088, .112, .074), SKIN, 12, 9); ell(k, (x + .045, y - .045, 0), (.052, .052, .062), mask, 10, 7); ell(k, (x + .066, y + .022, 0), (.026, .02, .062), 'gl#0e0e10', 10, 6)
    if hood: trunk(k, [(y - .20, x - .035, .13, .16), (y - .12, x - .03, .10, .11), (y, x - .035, .105, .098), (y + .09, x - .03, .09, .085), (y + .125, x - .025, .02, .02)], hood, 12, 2)
    else: ell(k, (x - .045, y + .0, 0), (.068, .10, .076), hair, 10, 7)
    if hat:                                                                            # the leaf cone
        with k.at(x - .01, y + .055, 0, rz=-7): k.lathe([(.215, 0), (.2, .012), (.10, .092), (.012, .165), (1e-3, .168)], 'mt#dccb9a', 22); k.lathe([(1e-3, .15), (.10, .082), (.205, .004)], 'mt#bfa875', 22); [limb(k, [(.06, .05, s * .085), (.05, -.08, s * .075), (.04, -.17, .0)], (.006, .006, .006), 'cl#c86a8a', 4, 2) for s in (-1, 1)]
    else:                                                                              # the half helmet everybody has, its little peak
        with k.at(x - .018, y + .028, 0, rz=6):
            with k.at(s=1): t = np.linspace(0, 1, 7); a = np.linspace(0, 2 * np.pi, 18, endpoint=False); P = np.array([[(.128 * np.cos(q) * np.cos(b * 1.5) ** .8 , -.02 * (np.cos(q) < -.2) * (1 - b) + .118 * np.sin(b * 1.5), -.107 * np.sin(q) * np.cos(b * 1.5) ** .8) for q in a] for b in t]); e = np.roll(P, -1, 1) - np.roll(P, 1, 1); d = np.gradient(P, axis=0); k.ring(P, nrm(np.cross(e, d)), helmet, lm=0)
            k.box(.095, .0, -.066, .172, .012, .066, 'gl#17181a', r=.005, lm=0); k.tube([(-.10, .0, 0), (.10, .0, 0)], .004, 'gl#17181a', n=4)
        [limb(k, [(x + .01, y + .03, s * .083), (x + .015, y - .06, s * .078), (x + .03, y - .125, .0)], (.005, .005, .005), 'mt#17181a', 4, 2) for s in (-1, 1)]
def rider(k, x=-.30, seat=.80, top='cl#dfe3e6', legs='cl#2a3038', helmet='gl#3a4658', floor=False, sleeves=False, jacket=False, reach=(.37, 1.05, .30), slim=1., mask='cl#8fb0c8', feet=None, hat=False, behind=False, bend=0.):
    """on a saddle at (x, seat), looking along +x: back, arms to the grips, legs to the pegs (floor: to a scooter's board)"""
    w = slim; b = bend; trunk(k, [(seat - .03, x - .02, .02, .05), (seat, x - .02, .135, .165 * w), (seat + .10, x, .13, .160 * w), (seat + .25, x + .03 + b * .3, .108, .142 * w), (seat + .40, x + .065 + b * .6, .118, .168 * w), (seat + .51, x + .09 + b * .85, .092, .168 * w), (seat + .565, x + .105 + b, .058, .082), (seat + .60, x + .115 + b, .046, .05)], top)
    hx, hy = x + .15 + b * 1.15, seat + .725; limb(k, [(x + .11 + b, seat + .55, 0), (hx - .012, hy - .08, 0)], (.047, .044), SKIN, 8, 2); head(k, hx, hy, helmet, mask, top if jacket else None, hat)
    for s in (-1, 1):
        S, H = np.array([x + .095 + b * .8, seat + .485, s * .165 * w]), np.array([reach[0], reach[1], s * reach[2]]); E = (S + H) / 2 + [-.05, -.10, s * .055]
        if jacket or sleeves: limb(k, [S - [0, .01, s * .06], S + [0, .004, -s * .012], S + [.02, -.03, s * .025], E, H - (H - E) * .12], (.02, .052, .062, .05, .036), top, 9)
        else: limb(k, [S - [0, .01, s * .06], S + [0, .004, -s * .012], S + [.02, -.03, s * .025], S + (E - S) * .72], (.02, .052, .062, .057), top, 9); limb(k, [S + (E - S) * .62, E, H - (H - E) * .1], (.043, .039, .027), SKIN, 8)
        ell(k, tuple(H), (.045, .032, .042), 'cl#d9d4c8' if jacket else SKIN, 8, 6)
        if feet: F, K = feet(s)
        elif floor: F, K = np.array([.15, .40, s * .085]), np.array([.17, .74, s * .115])
        else: F, K = np.array([.0, .33, s * .165]), np.array([.13, .72, s * .150])
        if behind: K = np.array([x + .40, seat - .07, s * .20]); F = np.array([x + .22, .34, s * .21])
        limb(k, [(x - .03, seat + .035, s * .075), (x + .06, seat + .03, s * .095), K, K + (F - K) * .5 + [-.015, 0, 0], F], (.085, .092, .066, .057, .046), legs, 9); ell(k, (F[0] + .055, F[1] - .035, F[2]), (.125, .032, .046), 'mt#2a2320', 9, 5)
def scooterboard(k, m): k.box(-.02, .30, -.15, .34, .345, .15, 'pl#1b1c1f', r=.01, lm=0)
def lamps(k):
    """its lights, lit at night"""
    ell(k, (.572, .98, 0), (.012, .034, .056), 'headlamp', 8, 5); ell(k, (-.884, .72, 0), (.01, .022, .045), 'taillamp', 8, 5)
def cycle(k, col='me#5a6a74'):
    for x in (-.53, .55):
        a = np.linspace(0, 2 * np.pi, 30, endpoint=False); r, w = .318, .014; P = [(x + r * np.cos(q), .335 + r * np.sin(q), 0) for q in a]; k.tube(P, w, 'mt#1a1a1c', n=6, closed=True, caps=False); k.tube([(x + (r - .02) * np.cos(q), .335 + (r - .02) * np.sin(q), 0) for q in a], .007, 'me#b8babd', n=4, closed=True, caps=False)
        for q in a[::2]: k.tube([(x, .335, 0), (x + r * np.cos(q), .335 + r * np.sin(q), 0)], .0016, 'me#c8cacd', n=3, caps=False)
        k.cyl((x, .335, -.05), (x, .335, .05), .02, 'me#8f9196', n=8); g = [(x + (r + .035) * np.cos(q), .335 + (r + .035) * np.sin(q), 0) for q in np.radians(np.linspace(20, 175, 12))]; k.tube(g, .02, col, n=6)
    A, S, T, H, R = (-.06, .29, 0), (-.20, .86, 0), (.36, .80, 0), (.41, .66, 0), (-.53, .335, 0); [k.tube(p, .016, col, n=7) for p in ([A, S], [S, T], [A, H], [T, H], [(-.17, .74, 0), (-.05, .30, 0)])]; [k.tube([(-.18, .80, s * .02), (-.53, .335, s * .05)], .009, col, n=5) for s in (-1, 1)]; [k.tube([(-.06, .29, s * .02), (-.53, .335, s * .05)], .009, col, n=5) for s in (-1, 1)]; [k.tube([H, (.45, .56, s * .045), (.55, .335, s * .05)], .010, col, n=5) for s in (-1, 1)]
    k.tube([(.36, .80, 0), (.33, .98, 0)], .013, 'me#b8babd', n=6); k.tube([(.18, .97, -.27), (.30, .99, -.2), (.35, .98, 0), (.30, .99, .2), (.18, .97, .27)], .011, 'me#b8babd', n=6); [k.tube([(.12, .968, s * .275), (.22, .975, s * .262)], .017, 'mt#1a1a1c', n=6) for s in (-1, 1)]
    ell(k, (-.25, .90, 0), (.14, .035, .075), 'mt#2a1c16', 10, 6); k.disc(.09, 0, col, 14) if 0 else k.cyl((-.06, .29, .045), (-.06, .29, .052), .09, 'me#8f9196', n=14); [k.tube([(-.06, .29, s * .06), (-.06 + s * .13, .29 + s * .09, s * .10)], .009, 'me#8f9196', n=5) for s in (-1, 1)]; [k.box(-.10 + s * .13, .28 + s * .09, s * .13 - .045, -.02 + s * .13, .30 + s * .09, s * .13 + .045, 'mt#1a1a1c', lm=0) for s in (-1, 1)]
def flowers(k, seed=3):
    """a shallow bamboo tray on the carrier, heaped with bunches: lotus, roses, daisies in their paper"""
    g = np.random.default_rng(seed); k.box(-.86, .70, -.13, -.36, .72, .13, 'me#8f9196', lm=0); [k.tube([(-.55, .335, s * .06), (-.60, .71, s * .12)], .007, 'me#8f9196', n=4) for s in (-1, 1)]
    with k.at(-.66, .72, 0): k.lathe([(1e-3, 0), (.30, 0), (.40, .10), (.41, .105), (.385, .10), (.29, .015), (1e-3, .015)], 'mt#b7925a', 26, sharp=(1, 3))
    for i in range(15):
        a = g.uniform(0, 6.283); r = .29 * g.random() ** .5; c = g.choice(['d9688a', 'f0b8c8', 'f3f0e6', 'e8c23a', 'c8324a', 'f0d8e0']); d = nrm(np.array([np.cos(a) * r * 2.2, 1, np.sin(a) * r * 2.2])); b = np.array([-.66 + np.cos(a) * r * .6, .76, np.sin(a) * r * .6]); L = g.uniform(.24, .36)
        k.cyl(b, b + d * L * .8, .018, 'mt#4f7a3a', r1=.055, n=7, caps=False)
        for j in range(7): q = b + d * L * g.uniform(.82, 1.05) + g.normal(0, .032, 3); ell(k, tuple(q), (.026, .022, .026), 'mt#' + c, 6, 4)
        for j in range(3): q = b + d * L * .72 + g.normal(0, .04, 3); ell(k, tuple(q), (.035, .008, .02), 'mt#5f8f42', 5, 3)
def bag(k, x, y, z, c='mt#2a2c30', r=(.10, .15, .07)): ell(k, (x, y, z), r, c, 10, 7)
# name, who, the way it goes (1: south, −1: north), metres a second, how far across the road (0 the block's kerb, 1 the fronts), its turn in the round
def one(k): moto(k, '#a8141c', 'wave', stand=False); lamps(k); rider(k, top='cl#e6e8ea', legs='cl#23262c', helmet='gl#24406a', mask='cl#c9d3d8')
def two(k): moto(k, '#e9e6df', 'scooter', stand=False); scooterboard(k, 0); lamps(k); rider(k, x=-.28, seat=.84, top='cl#c98a9a', legs='cl#b77a8a', helmet='gl#e8e4dc', floor=True, jacket=True, slim=.93, mask='cl#e3dcd0', reach=(.38, 1.05, .28)); [limb(k, [(-.25, .90, s * .1), (.05, .84, s * .12), (.20, .72, s * .12), (.18, .50, s * .10)], (.10, .12, .11, .12), 'cl#a86f80', 9) for s in (-1, 1)]
def three(k): moto(k, '#22262c', 'wave', stand=False); lamps(k); rider(k, x=-.17, top='cl#3f6a94', legs='cl#4a4438', helmet='gl#8a1c1c', sleeves=True, mask='cl#50555c'); rider(k, x=-.60, seat=.85, top='cl#efe6d2', legs='cl#3a4a68', helmet='gl#f0c8d0', reach=(-.30, 1.02, .17), slim=.9, behind=True, mask='cl#e8b8c4')
def four(k): moto(k, '#7a8a94', 'scooter', stand=False); scooterboard(k, 0); lamps(k); rider(k, x=-.28, seat=.84, top='cl#f0efe9', legs='cl#30343c', helmet='gl#17181a', floor=True, mask='cl#2c3238'); bag(k, -.52, 1.13, 0, 'cl#3a3226', (.085, .19, .15)); 
def five(k): moto(k, '#1f5a3a', 'wave', stand=False); lamps(k); rider(k, top='cl#5f7f54', legs='cl#3a3a34', helmet='gl#5a6a4a', sleeves=True, mask='cl#8a9a88'); k.box(-.92, .84, -.24, -.52, 1.16, .24, 'pa#b08a5a', r=.01, lm=40); k.box(-.925, .98, -.245, -.515, 1.0, .245, 'pl#c9b27a', lm=0)
def six(k):
    cycle(k); flowers(k); rider(k, x=-.25, seat=.92, top='cl#6a4a7a', legs='cl#23222a', reach=(.17, 1.0, .27), sleeves=True, slim=.88, hat=True, mask='cl#e6d8c4', bend=.02, feet=lambda s: (np.array([-.08 + s * .12, .345 + s * .09, s * .12]), np.array([.12 + s * .05, .74 + s * .07, s * .10])))
RIDES = [('xe1', one, 1, 7.2, .31, .00, 6.), ('xe2', two, -1, 6.4, .55, .10, 12.), ('xe3', three, -1, 6.4, .54, .58, 1.), ('xe4', four, 1, 7.2, .33, .52, -6.), ('xe5', five, 1, 7.2, .30, .78, 22.), ('xe6', six, -1, 2.7, .74, .30, 17.)]
def X(z, t):
    """across the road at z: t 0 the kerb on the block's side, 1 the foot of the fronts' pavement"""
    a = np.interp(z, [-62, -14, 14, 27, 43, 98], [19.2, 20.8, 20.8, 21.7, 22.6, 28.2]); b = np.interp(z, [-62, -40.8, -28.5, -14.1, 14.6, 30, 43, 98], [24.6, 25.6, 26.25, 26.75, 28.84, 28.1, 28.8, 35.4]) - 1.0; return a + (b - a) * t
def rides():
    k = Kit()
    for n, f, way, v, t, turn, z in RIDES:
        x = float(X(z, t))
        with k.moving(n, x, G0, z, kind='ride', way=way, v=v, lane=t, turn=turn), k.at(x, G0, z, ry=-90 * way): f(k)
    m = k.done(); same = dict(cl='mt', pl='mt', pa='mt'); names = [same.get(n, n) for n in m['mats']]; one_ = sorted(set(names)); m['M'] = np.array([one_.index(n) for n in names])[m['M']]; m['mats'] = one_                 # cloth, plastic and paper as one dull stuff: fewer things to draw
    return m
