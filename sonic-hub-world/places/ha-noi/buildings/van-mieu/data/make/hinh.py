"""The carved figures of the temple: who sits in the halls, what stands before them, what carries the steles, what guards the gates. Each is { part: (points, triangles, normals) }, its feet on y = 0,
looking along +z. Read off photographs: the painted wooden ones of the rear hall (2007, 2008, 2018), the bronzes of the academy (2018), the bronze cranes (2008, 2010), the tortoises (2008-2013)."""
from khac import *
import khac, inspect
khac.CORE = inspect.getsource(khac.carve) + inspect.getsource(khac.smin) + inspect.getsource(khac.thin)
R = lambda *r: A(r, float)
def two(f):
    return mirrored(f)
# ── the head, a hand high (.25 m) about its middle ──
def dau(p, old=0.):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]
    d = smin(egg(p, (0, .03, -.012), (.084, .108, .102)), egg(p, (0, -.022, .02), (.073, .1, .08)), .03); d = smin(d, egg(p, (0, -.07, .027), (.056, .05, .058)), .03); d = smin(d, egg(q, (.036, -.036, .058), (.03, .034, .026)), .02)
    d = smin(d, rod(q, [(.0, .021, .093), (.022, .031, .092), (.046, .030, .079), (.066, .016, .05)], [.007, .009, .008, .005], .006), .013)
    d = smax(d, -egg(q, (.033, .005, .101), (.021, .0105, .02)), .012); d = smin(d, egg(q, (.033, .0035, .0785), (.0175, .0118, .0135)), .0025)
    d = smin(d, rod(q, [(.014, .004, .089), (.024, .0135, .0915), (.036, .0145, .0885), (.051, .005, .076)], .0026), .004); d = smin(d, rod(q, [(.016, .001, .088), (.032, -.0075, .0895), (.049, .001, .078)], .002), .004)
    d = smin(d, cone(p, (0, .02, .09), (0, -.026, .108), .0075, .0115), .012); d = smin(d, ball(p, (0, -.031, .108), .0125), .008); d = smin(d, ball(q, (.0125, -.035, .097), .0085), .006); d = smax(d, -ball(q, (.0065, -.0445, .104), .0045), .003)
    d = smin(d, rod(q, [(0, -.0615, .0945), (.007, -.0595, .0945), (.016, -.0625, .09), (.025, -.066, .081)], [.0045, .005, .004, .0025]), .004); d = smin(d, rod(q, [(0, -.0725, .0935), (.011, -.0715, .0905), (.021, -.0675, .084)], [.006, .0055, .003]), .004); d = smax(d, -rod(q, [(0, -.0668, .0995), (.012, -.0665, .096), (.024, -.067, .086)], .0018), .002)
    d = smin(d, ball(p, (0, -.099, .071), .021), .02)
    d = smin(d, egg(q, (.085, -.004, -.004), (.0085, .037, .02), turned('y', 12)), .008); d = smin(d, ball(q, (.0855, -.046, .003), .011), .008); d = smax(d, -egg(q, (.0935, -.002, .001), (.006, .02, .010)), .005)
    d = smin(d, cone(p, (0, -.1, -.006), (0, -.21, -.014), .044, .054), .025)
    if old: d = smin(d, rod(q, [(.03, -.02, .083), (.041, -.045, .072), (.04, -.065, .064)], .0022), .006); d = smin(d, rod(q, [(.0, .062, .087), (.03, .06, .08), (.055, .052, .06)], .0018), .005)
    return d
def rau(p, l=.13):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; w = .0025 * np.sin(p[:, 0] * 900 + 60 * p[:, 1])
    return np.minimum(np.minimum(cone(p, (0, -.103, .087), (0, -.115 - l, .108), .0155, .003) + w, cone(q, (.012, -.106, .081), (.008, -.115 - l * .8, .1), .0105, .0025) + w), rod(q, [(.004, -.0515, .1055), (.018, -.056, .099), (.031, -.069, .086), (.036, -.098, .081)], [.003, .0042, .0036, .0014], .003))
def mu(p, kind):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]
    if kind == 'chuon':                                            # the official's: a band with a carved front, a rounded crown behind it, two round wings
        d = drum(p * [1, 1, .94], (0, .086, -.010), .098, .032, .008); d = smin(d, box(p, (0, .150, -.032), (.074, .07, .062), .045), .012); d = smin(d, box(p, (0, .12, .070), (.040, .03, .012), .01), .02); d = np.minimum(d, rod(p, [(0, .20, .02), (0, .222, -.03), (0, .20, -.085)], .006))
        return np.minimum(d, np.minimum(cone(q, (.07, .08, -.09), (.16, .092, -.092), .006, .006), egg(q, (.205, .096, -.09), (.062, .037, .009))))
    if kind == 'khong':                                            # the master's: tall, wider above, a gilt front
        w = .9 + .9 * np.clip(p[:, 1] - .06, 0, .2); d = box(p / np.stack([w, np.ones(len(p)), w], 1), (0, .125, -.008), (.090, .068, .092), .035) * .9; d = smin(d, drum(p * [1, 1, .93], (0, .066, -.010), .1, .016, .006), .006); d = np.minimum(d, box(p, (0, .135, .088), (.045, .05, .010), .008))
        return np.minimum(d, box(q, (.055, .20, .05), (.012, .022, .02), .008))
    if kind == 'vuong':                                            # a king's: a round cap under a board
        d = drum(p * [1, 1, .94], (0, .098, -.010), .096, .045, .012); d = np.minimum(d, box(p @ turned('x', -5), (0, .165, 0), (.092, .008, .145), .004)); d = np.minimum(d, box(p, (0, .115, .085), (.03, .035, .012), .008))
        for x in (0, .02, .04, .06, .08): d = np.minimum(d, np.minimum(cone(q, (x, .150, .137), (x, .088, .137), .0035, .0035), cone(q, (x, .158, -.137), (x, .10, -.137), .0035, .0035)))
        return d
    d = drum(p * [1, 1, .94], (0, .080, -.010), .096, .026, .006); d = smin(d, box(p, (0, .14, -.014), (.078, .055, .078), .02), .012)          # the scholar's: a square cap, a flap down its back
    return np.minimum(d, box(p @ turned('x', 10), (0, .03, -.115), (.06, .10, .006), .004))
def tay(p, pose):
    """the hands"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]
    if pose == 'goi':
        d = egg(q, (.215, .688, .40), (.042, .024, .058), turned('x', 16));
        for i in range(4): x = .185 + .020 * i; d = smin(d, rod(q, [(x, .69, .43), (x + .001, .682, .47), (x, .655, .492)], [.0125, .0115, .009]), .008)
        return smin(d, rod(q, [(.178, .69, .39), (.163, .684, .425), (.166, .672, .45)], [.013, .012, .009]), .01)
    y, z = (.815, .335) if pose == 'hot' else (.90, .30); d = egg(q, (.036, y, z), (.046, .036, .050))
    for i in range(4): a = y + .028 - .019 * i; d = smin(d, rod(q, [(.052, a, z + .030), (.028, a - .001, z + .054), (.002, a - .004, z + .058)], [.0125, .0115, .010]), .007)
    return smin(d, rod(q, [(.05, y + .03, z + .01), (.03, y + .054, z + .022), (.012, y + .06, z + .03)], [.014, .0125, .0105]), .01)
def ao(p, pose='hot', fold=1.):
    """the robe of one who sits: wide sleeves, a skirt that hangs over the knees"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; x, y, z = p.T; X = q[:, 0]
    d = smin(cone(p, (0, .56, -.04), (0, .98, -.05), .235, .19), egg(p, (0, .88, .01), (.225, .23, .165)), .08); d = smin(d, egg(p, (0, .66, .05), (.255, .2, .20)), .08); d = smin(d, cone(q, (.0, 1.035, -.045), (.225, 1.0, -.045), .10, .098), .07); d = smin(d, cone(p, (0, 1.0, -.03), (0, 1.115, -.02), .10, .078), .05)
    if pose == 'goi': E, W = (.375, .74, .02), (.235, .72, .30)
    elif pose == 'nguc': E, W = (.35, .77, .06), (.085, .895, .285)
    else: E, W = (.35, .74, .06), (.075, .80, .315)
    d = smin(d, cone(q, (.25, .985, -.04), E, .098, .105), .05); d = smin(d, cone(q, E, W, .108, .078), .05)
    # the sleeve: it hangs from the forearm
    m = (A(E) + A(W)) / 2; d = smin(d, egg(q, (m[0] + .025, m[1] - .13, m[2] - .01), (.085, .19, .155), turned('y', -28)), .06); d = smin(d, egg(q, (W[0] + .05, W[1] - .13, W[2] - .035), (.062, .165, .075), turned('y', -30)), .05); d = smax(d, -egg(q, (W[0] - .01, W[1] - .012, W[2] + .045), (.05, .046, .06)), .02)
    # the lap, the shins, the skirt
    k = smin(cone(q, (.12, .56, .0), (.205, .575, .385), .175, .148), cone(q, (.205, .57, .39), (.205, .10, .43), .142, .15), .08); k = smin(k, box(p, (0, .29, .375), (.20, .27, .105), .07), .11); k = smin(k, box(p, (0, .27, .06), (.315, .27, .28), .14), .08); k = smin(k, drum(p * [.95, 1, 1.0], (0, .035, .17), .40, .035, .03), .10); k = smin(k, box(p, (0, .545, .20), (.15, .10, .22), .08), .07); d = smin(d, k, .06)
    if fold:
        s = np.clip((.50 - y) / .14, 0, 1); a = np.arctan2(x, z - .02); d = d - fold * .013 * s * (np.sin(a * 19 + 1.1 * np.sin(y * 7)) * .8 + np.sin(a * 31 + 1.7 + 3 * y) * .3)      # the skirt falls in pleats
        for j, (t, b, k_) in enumerate(((.60, .50, .0), (.52, .36, .03), (.41, .19, -.02))):      # it sags between the knees
            c = curve([(-.20, t, .50), (-.115, (t + b) / 2 - .015, .50), (k_, b, .475), (.115, (t + b) / 2 - .02 + k_, .50), (.20, t + k_, .50)], 5); n = len(c); d = smin(d, rod(p, c, fold * (.003 + .012 * np.sin(np.linspace(0, math.pi, n)))), .05)
        for a_, b_, c_, r in (((.16, 1.06, .055), (.255, .93, .085), (.30, .80, .105), .010), ((.10, 1.04, .10), (.18, .90, .13), (.215, .76, .17), .010), ((.33, 1.0, -.03), (.385, .87, .02), (.42, .76, .03), .010), ((.31, .97, -.12), (.40, .84, -.06), (.44, .70, .0), .011)): d = smin(d, rod(q, curve([a_, b_, c_], 5), r * fold), .026)
        for t in (.12, .34, .56, .78):                              # and the sleeve creases towards the wrist
            a_ = A(E) * (1 - t) + A(W) * t; d = smin(d, rod(q, curve([a_ + A([.075, .055, .035]), a_ + A([.095, -.05, .055]), a_ + A([.06, -.19, .055]), a_ + A([.02, -.28, .03])], 5), [.006 * fold] + [.0115 * fold] * 14 + [.005 * fold]), .028)
        d = smin(d, rod(p, curve([(-.055, 1.12, .045), (-.03, 1.03, .115), (.04, .93, .155), (.125, .82, .17), (.20, .72, .165)], 6), .0085 * fold), .018)                    # the lap of the robe, closed on the right
    return smax(d, -(y - .001), .004)
def quat(p):
    """a folded-out fan in the right hand, upright before the chest's right side"""
    c = R(-.165, .66, .44); q = (p - c) @ turned('x', -20) @ turned('z', 14); a = np.arctan2(q[:, 0], q[:, 1]); r = np.hypot(q[:, 0], q[:, 1]); f = np.maximum(np.maximum(r - .30, .05 - r), (np.abs(a) - .62) * .2); w = .004 * np.cos(a * 46); return smax(np.abs(q[:, 2] + w) - .0055, f, .004)
def dai(p):
    """the belt that stands off the robe, plates along it"""
    a = np.arctan2(p[:, 0], p[:, 2]); r = 1 / np.sqrt((np.sin(a) / .345) ** 2 + (np.cos(a) / .285) ** 2); q = np.hypot(p[:, 0], p[:, 2] + .01) - r; y = p[:, 1] - .705 + .07 * np.cos(a); w = .022 + .006 * (np.cos(a * 14) > .1); return smax(np.abs(q) - .010, np.abs(y) - w, .006)
def hot(p): return box((p - R(0, .955, .375)) @ turned('x', 9), (0, 0, 0), (.030, .175, .007), .006)
def tuongngoi(hat, pose, beard=.13, old=0., belt=True, h=.0085, robe=3900):
    """one who sits: the robe, the head, the hands, the beard, the hat; and what he holds"""
    H = R(0, 1.335, .015); s = 1.14; o = dict(ao=carve(lambda p: ao(p, pose), (-.5, 0, -.36), (.5, 1.16, .60), h, robe), mat=carve(lambda p: dau((p - H) / s, old) * s, (-.12, 1.10, -.14), (.12, 1.50, .16), .0035, 2100), mu=carve(lambda p: mu((p - H) / s, hat) * s, (-.33, 1.24, -.2), (.33, 1.62, .19), .0045, 1000),
             tay=carve(lambda p: tay(p, pose), (-.28, .6, .2), (.28, 1.0, .52), .004, 600 if pose != 'goi' else 720))
    if beard: o['rau'] = carve(lambda p: rau((p - H) / s, beard) * s, (-.06, .98, .06), (.06, 1.32, .17), .0028, 340)
    if belt: o['dai'] = carve(dai, (-.38, .58, -.33), (.38, .84, .33), .006, 460)
    if hat == 'khan': o['quat'] = carve(quat, (-.40, .60, .25), (.10, 1.02, .60), .0055, 420)
    if pose == 'hot': o['hot'] = carve(hot, (-.05, .75, .3), (.05, 1.15, .45), .005, 60)
    o['giay'] = carve(lambda p: smax(two(lambda q: smin(smin(egg(q, (.185, .040, .555), (.066, .052, .105)), egg(q, (.185, .075, .64), (.045, .04, .045)), .04), box(q, (.185, .012, .56), (.058, .012, .11), .01), .015))(p), -p[:, 1], .003), (-.27, 0, .40), (.27, .13, .71), .0065, 340)
    return o
TUONG = ao, dau, mu, tay, rau, dai, hot, quat, tuongngoi
def nguoi(kind):
    """the ones who sit in the halls: khong (the master), hien (his four), chu (the teacher Chu Văn An), vua1…3 (the three kings)"""
    if kind == 'khong': return kept('t_khong', lambda: tuongngoi('khong', 'nguc', .20, .6, False, robe=4600), *TUONG)
    if kind == 'hien': return kept('t_hien', lambda: tuongngoi('chuon', 'hot', .16, 0., False), *TUONG)
    if kind == 'chu': return kept('t_chu', lambda: tuongngoi('khan', 'goi', .17, .8, False), *TUONG)
    return kept('t_vua', lambda: tuongngoi('vuong', 'goi', .13, 0., True), *TUONG)
# ── the crane that stands on a tortoise ──
def mairua(p, L, W, H, rim=.035):
    """a tortoise's shell, L long, W wide, H high, its rim turned out; its plates are cut in"""
    x, y, z = p.T; e = egg(p, (0, H * .18, 0), (W / 2, H * .82, L / 2)); d = smin(e, drum(p * [L / W, 1, 1], (0, H * .24, 0), L / 2 * 1.03, rim * .5, rim * .45) * W / L, .02)
    return smax(d, -(y - .015), .01)
def tam(x, z, k):
    """how deep the seams between six-sided plates k wide lie here, 0…1"""
    a = np.stack([x / k, (x * .5 + z * .8660254) / k, (-x * .5 + z * .8660254) / k], -1); s = 1.7320508; q = np.stack([z / k * 2 / s, x / k], -1); r = np.round(q * [1, 1]); best = np.full(len(x), 9.); sec = np.full(len(x), 9.)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            c0 = np.floor(z / (k * s / 2) + .5) + i; c1 = np.floor(x / k - .5 * (c0 % 2) + .5) + j; d = np.hypot(x - (c1 + .5 * (c0 % 2)) * k, z - c0 * k * s / 2); m = d < best; sec = np.where(m, best, np.minimum(sec, d)); best = np.minimum(best, d)
    return np.clip(1 - (sec - best) / (k * .11), 0, 1)
def rua_hac(p):
    """the tortoise under a crane: awake, its head raised"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; d = mairua(p - R(0, .05, 0), .62, .50, .23); d = d + .007 * tam(p[:, 0], p[:, 2], .15) * (p[:, 1] > .10)
    n = rod(p, curve([(0, .12, .24), (0, .14, .35), (0, .20, .43)], 6), [.062] * 6 + [.055] * 6 + [.05], .02); n = smin(n, egg(p, (0, .225, .475), (.05, .043, .072)), .03); n = smax(n, -box(p @ turned('x', 0), (0, .209, .53), (.06, .0035, .03)), .003); n = smin(n, ball(q, (.034, .243, .49), .012), .004); d = smin(d, n, .02)
    for a, b, c in (((.17, .08, .17), (.27, .05, .25), (.32, .025, .32)), ((.17, .08, -.17), (.27, .05, -.24), (.31, .025, -.31))): d = smin(d, rod(q, [a, b, c], [.055, .045, .04], .02), .02); [None for _ in ()]; d = np.minimum(d, np.minimum(cone(q, A(c) + [0, .0, .0], A(c) + [.035, -.012, .02 * np.sign(c[2])], .014, .006), cone(q, c, A(c) + [.012, -.012, .042 * np.sign(c[2])], .014, .006)))
    d = smin(d, rod(p, [(0, .08, -.27), (.02, .06, -.36), (.06, .045, -.41)], [.03, .018, .006]), .02); return smax(d, -p[:, 1], .004)
def hac_than(p):
    """the bird itself: an egg of a body, the wings laid on it, the tail"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; m = turned('x', -34); d = egg(p, (0, 1.62, -.06), (.175, .20, .33), m); d = smin(d, egg(p, (0, 1.72, .11), (.115, .16, .15)), .10)
    w = egg(q, (.145, 1.60, -.13), (.055, .165, .33), m @ turned('y', -7)); r = (q - R(.145, 1.60, -.13)) @ m; w = w + .006 * np.cos(r[:, 2] * 62 + 26 * np.abs(r[:, 1])) * (r[:, 2] < .16) * np.clip(1.2 - np.abs(r[:, 2]) * 2, .3, 1); d = smin(d, w, .012)
    for i, a in enumerate((-.10, -.05, 0, .05, .10)): d = smin(d, box((p - R(a * .9, 1.36, -.40)) @ turned('x', -38) @ turned('y', -a * 160), (0, 0, 0), (.030, .008, .17), .007), .012)
    return d
CO = [(0, 1.74, .13), (0, 1.90, .235), (0, 2.08, .225), (0, 2.26, .155), (0, 2.44, .11), (0, 2.58, .125), (0, 2.665, .17)]
def hac_co(p, mo=True):
    """the neck in its bow, the head, the long bill with something in it"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; c = curve(CO, 5); r = np.interp(np.linspace(0, 1, len(c)), [0, .15, .4, .75, 1], [.125, .098, .064, .046, .043]); d = rod(p, c, r, .01)
    d = smin(d, egg(p, (0, 2.685, .215), (.044, .047, .078), turned('x', 10)), .03); d = smin(d, ball(q, (.034, 2.70, .235), .013), .005); d = smin(d, rod(p, [(0, 2.692, .27), (0, 2.695, .37), (0, 2.672, .50)], [.026, .017, .005], .01), .012); d = np.minimum(d, rod(p, [(0, 2.672, .27), (0, 2.655, .36), (0, 2.628, .49)], [.020, .013, .004], .01))
    if mo: d = np.minimum(d, ball(p, (0, 2.655, .462), .020))
    return d
def buom(p):
    """the tufts that stream off the nape, five of them, and the crest"""
    d = None
    for (y, z, L, r) in ((2.70, .15, .17, .016), (2.56, .085, .15, .017), (2.42, .065, .17, .019), (2.27, .10, .19, .021), (2.12, .155, .20, .023)):
        c = curve([(0, y, z), (0, y - .012, z - L * .35), (0, y + .018, z - L * .7), (0, y + .012, z - L)], 5); w = np.interp(np.linspace(0, 1, len(c)), [0, .3, .62, 1], [r * .8, r, r * .7, .002]); e = rod(p * [2.1, 1, 1], c * [2.1, 1, 1], w, .004); t = A([0, y + .03, z - L * .62]); e = np.minimum(e, rod(p * [2.1, 1, 1], [(0, y + .0, z - L * .3), t, t + A([0, .012, -.03])], [r * .55, r * .3, .001])); d = e if d is None else np.minimum(d, e)
    return d
def hac_chan(p):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; d = rod(q, [(.075, 1.52, -.10), (.082, 1.33, -.06), (.085, 1.18, -.045)], [.075, .048, .034], .03); d = smin(d, rod(q, [(.085, 1.18, -.045), (.088, .92, -.05), (.09, .33, -.02)], [.034, .030, .026], .01), .02)
    for y in (1.05, .94, .83, .72, .61, .50, .39): d = smin(d, ring(q, (.0885, y, -.045 + (1.0 - y) * .035), .0275, .006), .006)
    d = smin(d, ball(q, (.09, .33, -.02), .035), .02)
    for a in (-32, 0, 32): d = smin(d, rod(q, [(.09, .335, -.02), (.09 + .10 * math.sin(math.radians(a)), .315, -.02 + .10 * math.cos(math.radians(a))), (.09 + .15 * math.sin(math.radians(a)), .285, -.02 + .15 * math.cos(math.radians(a)))], [.017, .014, .006]), .012)
    return smin(d, rod(q, [(.09, .335, -.02), (.09, .312, -.10)], [.016, .007]), .012)
def hac(): return kept('hac', lambda: dict(than=carve(hac_than, (-.24, 1.2, -.62), (.24, 1.92, .30), .0075, 1900), co=carve(hac_co, (-.14, 1.6, -.06), (.14, 2.78, .54), .007, 1300), buom=carve(buom, (-.03, 2.05, -.12), (.03, 2.76, .17), .004, 460), chan=carve(hac_chan, (-.24, .26, -.26), (.24, 1.62, .16), .0075, 1000), rua=carve(rua_hac, (-.4, 0, -.45), (.4, .32, .58), .008, 1000)), hac_than, hac_co, buom, hac_chan, rua_hac, mairua, tam)
# ── what carries a stele: broad, flat, asleep under its stone ──
def rua_bia(p, k=0):
    """1.36 m wide, 1.8 long: a block of stone with the shell on it, its edge bent up over the neck; a head like a ball that hands have worn smooth, the legs in relief at the corners; k: one of three hands that cut them"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; x, y, z = p.T; X = q[:, 0]; H = (.40, .36, .44)[k]; e = (np.abs(x / .70) ** 3.2 + np.abs((z + .06) / .92) ** 3.2) ** (1 / 3.2); top = .215 + (H - .215) * np.sqrt(np.clip(1 - e * e, 0, 1))
    lift = .15 * np.exp(-(x / .21) ** 2 * 1.2) * np.clip((z - .42) / .40, 0, 1); d = np.maximum((e - 1) * .62, y - top - lift) * .86; d = np.maximum(d, .175 + lift * .92 - y); d = smin(d, np.maximum(np.hypot((e - 1) * .62, y - .20 - lift) - .034, -y), .02)
    b = box(p, (0, .10, -.06), (.62, .115, .82), .10); d = smin(d, b, .02)
    n = smin(cone(p, (0, .19, .60), (0, .195, .98), .20, .185), egg(p, (0, (.20, .19, .215)[k], (1.04, 1.02, 1.06)[k]), ((.19, .20, .185)[k], (.185, .18, .195)[k], (.215, .20, .22)[k])), .05); n = smax(n, -rod(q, [(0, .150, 1.268), (.07, .150, 1.245), (.135, .158, 1.18), (.165, .172, 1.10)], .0085), .010); n = smin(n, ball(q, (.092, .285, 1.150), .021), .012); d = smin(d, n, .02)
    for zz, s_ in ((.60, 1), (-.70, -1)):
        d = smin(d, egg(q, (.54, .11, zz), (.15, .15, .22), turned('y', 34 * s_)), .05); d = smin(d, egg(q, (.60, .055, zz + .16 * s_), (.115, .06, .12)), .03)
        for i in range(4): d = smin(d, egg(q, (.525 + .052 * i, .032, zz + (.27 - .022 * i) * s_), (.024, .034, .055)), .008)
    return smax(d, -y, .003)
def ruabia(k): return kept(f't_ruabia{k}', lambda: dict(rua=carve(lambda p: rua_bia(p, k), (-.80, 0, -1.12), (.80, .56, 1.32), .014, 1050)), rua_bia)
# ── stucco and stone: on the ridges, on the pillars, by the steps ──
def rongnoc(p, w=1):
    """a dragon on a ridge, its head at x = 0 turned to −x (the moon), its body in w waves, its tail curled up; 1.95 + .86 (w − 1) long, 1.12 high"""
    x, y, z = p.T; W = .86; D = A([W * (w - 1), 0, 0]); hump = [(.86, .34, 0), (1.02, .54, 0), (1.22, .52, 0), (1.36, .30, 0), (1.52, .17, 0)]; c = curve([(.16, .80, 0), (.30, .74, 0), (.38, .52, 0), (.46, .28, 0), (.66, .20, 0)] + [tuple(A(q) + [W * k, 0, 0]) for k in range(w) for q in hump] + [tuple(A(q) + D) for q in ((1.74, .22, 0), (1.90, .44, 0), (1.94, .70, 0), (1.82, .86, 0), (1.70, .80, 0), (1.72, .70, 0))], 4); n = len(c); r = np.interp(np.linspace(0, 1, n), [0, .08, .3, .6, .85, 1], [.085, .095, .105, .09, .055, .025]); d = rod(p, c, r, .015)
    t = np.gradient(c, axis=0); t /= ln(t)[:, None]; N = np.stack([-t[:, 1], t[:, 0], 0 * t[:, 0]], 1); N *= np.where(N[:, 1:2] < -.2, -1, 1) * -1; N = np.where((np.cross(t, [0, 0, 1]) * [1, 1, 0])[:, 1:2] > 0, np.cross(t, [0, 0, 1]), -np.cross(t, [0, 0, 1]))
    for i in range(3, n - 6, 3): a = c[i] + N[i] * r[i] * .7; d = np.minimum(d, cone(p, a, a + N[i] * r[i] * 1.15 + t[i] * r[i] * .7, r[i] * .42, .008))
    H = A([.10, .83, 0.]); d = smin(d, egg(p, H, (.15, .11, .105)), .04); d = smin(d, cone(p, H + [-.08, .0, 0], H + [-.27, .045, 0], .075, .045), .03); d = smin(d, ball(p, H + [-.28, .085, 0], .038), .015); d = smin(d, cone(p, H + [-.05, -.075, 0], H + [-.21, -.105, 0], .05, .028), .02); q = np.abs(p) * [0, 0, 1] + p * [1, 1, 0]; d = smin(d, ball(q, H + [-.07, .07, .075], .032), .006)
    d = np.minimum(d, rod(q, curve([H + [.02, .08, .05], H + [.14, .18, .075], H + [.27, .20, .10], H + [.36, .28, .11]], 5), [.028] * 5 + [.022] * 5 + [.014] * 5 + [.006]))
    for k, (a, b, e) in enumerate(((.16, .02, .10), (.17, -.07, .11), (.14, -.16, .09))): d = np.minimum(d, rod(q, curve([H + [.05, b * .6, .07], H + [a, b, e], H + [a + .10, b + .05, e + .03], H + [a + .20, b + .01, e + .02]], 4), np.linspace(.034, .006, 13)))
    d = np.minimum(d, rod(q, curve([H + [-.24, .02, .04], H + [-.30, -.06, .10], H + [-.24, -.15, .13], H + [-.30, -.22, .12]], 4), np.linspace(.016, .005, 13)))
    for X, Y, s in [(.52, .26, -1), (.78, .28, 1)] + [(1.36 + W * k, .30, -1) for k in range(w)] + [(1.62 + W * (w - 1), .20, 1)]:
        a, b, e = A([X, Y, .06]), A([X + .10 * s, Y - .05, .15]), A([X + .02 * s, .035, .13]); d = smin(d, rod(q, [a, b, e], [.055, .042, .032], .02), .02)
        for g in (-.06, 0, .06): d = np.minimum(d, cone(q, e, e + [-.07, -.015, g], .02, .006))
    for k in range(5): a = 1.4 + .55 * k; e = c[-1]; d = np.minimum(d, cone(p, e, e + A([math.cos(a), math.sin(a), 0]) * .16, .03, .006))
    return smax(d, -y, .003)
def nghe(p):
    """a lion-dog that sits and looks down to one side, on a gate's pillar; .95 high"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; d = egg(p, (0, .36, -.08), (.19, .27, .24), turned('x', -24)); d = smin(d, egg(p, (0, .46, .08), (.17, .20, .16)), .06); d = smin(d, egg(q, (.16, .16, -.10), (.10, .15, .17)), .04); d = smin(d, rod(q, [(.12, .42, .13), (.125, .20, .20), (.125, .05, .20)], [.075, .055, .055], .02), .03); d = smin(d, egg(q, (.13, .045, .26), (.065, .045, .09)), .02); d = smin(d, egg(q, (.18, .045, .06), (.07, .045, .12)), .02)
    m = turned('y', 12); H = R(0, .74, .14); h = (p - H) @ m; hq = np.abs(h) * [1, 0, 0] + h * [0, 1, 1]; e = egg(h, (0, 0, 0), (.165, .15, .16)); e = smin(e, box(h, (0, -.045, .15), (.10, .065, .07), .04), .04); e = smax(e, -box(h, (0, -.07, .20), (.085, .011, .07), .005), .008); e = smin(e, ball(h, (0, .005, .225), .036), .012); e = smin(e, ball(hq, (.068, .045, .135), .038), .006); e = smin(e, rod(hq, [(.02, .095, .14), (.07, .115, .13), (.13, .08, .09)], [.02, .028, .015]), .012); e = smin(e, cone(hq, (.13, .08, 0), (.20, .13, -.03), .045, .012), .02); d = smin(d, e, .03)
    for a, b, c_ in ((.14, -.02, -.02), (.12, -.10, -.06), (.06, .13, -.05), (.0, .15, -.02), (.08, .06, -.14), (.0, .02, -.17)): d = smin(d, ball(hq @ np.eye(3) , (a, b, c_), .058), .012) if 1 else d
    for k in range(5): a = (k - 2) * .42; d = smin(d, rod(p, curve([(0, .22, -.30), (.05 * math.sin(a) * 2, .42, -.36), (.16 * math.sin(a) * 1.3, .62 + .12 * math.cos(a), -.32), (.20 * math.sin(a) * 1.5, .72 + .14 * math.cos(a), -.24)], 4), np.linspace(.045, .012, 13)), .02)
    return smax(d, -p[:, 1], .003)
def phuongbon(p):
    """four phoenixes back to back, their tails wound up into a bud, their heads turned down and out; 1.2 high"""
    a = np.arctan2(p[:, 0], p[:, 2]); k = np.round(a / (math.pi / 2)); a = a - k * math.pi / 2; r = np.hypot(p[:, 0], p[:, 2]); q = np.stack([r * np.sin(a), p[:, 1], r * np.cos(a)], 1); s = np.abs(q) * [1, 0, 0] + q * [0, 1, 1]
    d = lathe(p, [(.20, 0), (.24, .10), (.20, .30), (.23, .55), (.19, .82), (.10, 1.02), (.03, 1.16)]); d = d + .014 * np.cos(4 * np.arctan2(p[:, 0], p[:, 2]) * 2 + p[:, 1] * 9) * np.clip((p[:, 1] - .35) * 4, 0, 1)
    d = smin(d, egg(q, (0, .34, .24), (.12, .17, .14)), .05); d = smin(d, rod(q, curve([(0, .44, .30), (0, .56, .40), (0, .50, .52), (0, .36, .54)], 5), np.r_[np.linspace(.075, .05, 10), np.linspace(.05, .045, 6)]), .03); d = smin(d, egg(q, (0, .31, .55), (.055, .07, .06)), .02); d = smin(d, cone(q, (0, .27, .57), (0, .16, .60), .03, .008), .015); d = np.minimum(d, rod(s, curve([(.02, .38, .55), (.05, .47, .60), (.04, .55, .57)], 4), np.linspace(.022, .006, 9))); d = smin(d, egg(s, (.14, .36, .22), (.05, .17, .13), turned('x', 30)), .02)
    for t in (-.10, 0, .10): d = np.minimum(d, rod(q, curve([(t, .45, .16), (t * 1.8, .70, .22), (t * 1.5, .92, .17), (t * .4, 1.08, .06)], 4), np.linspace(.035, .012, 13)))
    return smax(d, -p[:, 1], .003)
def thu(kind):
    if kind[:4] == 'rong': w = int(kind[4:] or 1); return kept(f'rongnoc{w}', lambda: dict(a=carve(lambda p: rongnoc(p, w), (-.36, 0, -.30), (2.10 + .86 * (w - 1), 1.18, .30), .0135, 2100 + 500 * w)), rongnoc)
    return {'nghe': lambda: kept('nghe', lambda: dict(a=carve(nghe, (-.36, 0, -.48), (.36, 1.06, .52), .0115, 1700)), nghe), 'phuong': lambda: kept('phuongbon', lambda: dict(a=carve(phuongbon, (-.68, 0, -.68), (.68, 1.2, .68), .0125, 2200)), phuongbon)}[kind]()
def cuonvan(p):
    """a volute of stucco with flames on its back: how a ridge ends, how a roof's corner turns up; it grows from the origin along +x and rolls back over itself, one unit across"""
    c = curve([(-.10, -.06, 0), (.20, -.02, 0), (.56, .06, 0), (.86, .28, 0), (.97, .62, 0), (.80, .94, 0), (.47, .99, 0), (.27, .75, 0), (.38, .50, 0), (.58, .52, 0), (.60, .68, 0)], 5); n = len(c); r = np.interp(np.linspace(0, 1, n), [0, .3, .6, .85, 1], [.150, .150, .115, .075, .05]); q = p * [1, 1, 1.25]; d = rod(q, c, r, .02); t = np.gradient(c, axis=0); t /= ln(t)[:, None]; N = np.stack([t[:, 1], -t[:, 0], 0 * t[:, 0]], 1)
    for u, l in ((.24, .20), (.38, .26), (.52, .26), (.65, .20)):
        i = int(u * (n - 1)); a = c[i] + N[i] * r[i] * .5; b = a + N[i] * l * .7 - t[i] * l * .15; e = b + N[i] * l * .45 + t[i] * l * .75; d = smin(d, rod(q, curve([a, b, e], 4), [r[i] * .62, r[i] * .58, r[i] * .50, r[i] * .42, r[i] * .34, r[i] * .26, r[i] * .17, r[i] * .09, r[i] * .03], .01), .03)
    return smax(d, -(np.hypot(p[:, 0] - .50, p[:, 1] - .60) * 0 + .0 - 1.), .01) if 0 else d
def cuon1(): return kept('cuonvan', lambda: dict(a=carve(cuonvan, (-.28, -.26, -.18), (1.34, 1.24, .18), .018, 560)), cuonvan)
# ── those in gowns ──
def aocn(p, up=0):
    """a graduate's gown, open sleeves; up: the right arm holds something over the head"""
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; x, y, z = p.T; a = np.arctan2(x, z); d = cone(p, (0, .26, 0), (0, 1.02, -.01), .245, .150); d = smin(d, egg(p, (0, 1.17, -.01), (.165, .19, .112)), .06); d = smin(d, cone(q, (0, 1.33, -.02), (.135, 1.30, -.02), .062, .060), .04); d = d + .009 * np.sin(a * 13 + 1.5 * np.sin(y * 5)) * np.clip((1.0 - y) * 2, 0, 1)
    def arm(r, hi):
        if hi: return smin(cone(r, (.15, 1.29, -.02), (.27, 1.47, .06), .062, .072), smin(cone(r, (.27, 1.47, .06), (.20, 1.68, .13), .070, .062), egg(r, (.265, 1.50, .05), (.055, .13, .06)), .03), .03)
        return smin(cone(r, (.15, 1.28, -.02), (.225, 1.04, .03), .062, .075), smin(cone(r, (.225, 1.04, .03), (.112, .98, .185), .072, .062), egg(r, (.170, .90, .110), (.060, .135, .080), turned('y', -35)), .035), .04)
    if not up: d = smin(d, arm(q, False), .025)
    else: d = smin(d, arm(p * [1, 1, 1], False), .025); d = smin(d, arm(p * [-1, 1, 1], True), .025)
    return np.maximum(d, -(y - .27))
def daucn(p):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; d = smin(egg(p, (0, 1.500, .002), (.068, .088, .080)), egg(p, (0, 1.455, .018), (.052, .060, .058)), .03); d = smin(d, cone(p, (0, 1.40, -.01), (0, 1.33, -.02), .036, .044), .02); d = smin(d, cone(p, (0, 1.49, .078), (0, 1.468, .090), .006, .010), .010); return smin(d, egg(q, (.069, 1.482, -.005), (.008, .020, .012)), .005)
def toccn(p, dai=1):
    q = np.abs(p) * [1, 0, 0] + p * [0, 1, 1]; d = egg(p, (0, 1.515, -.014), (.080, .092, .094)); d = smax(d, -egg(p, (0, 1.468, .092), (.060, .072, .070)), .012)
    if dai: d = smin(d, egg(p, (0, 1.33, -.082), (.088, .20, .042)), .04); d = smin(d, rod(q, curve([(.066, 1.52, .018), (.078, 1.42, .036), (.074, 1.30, .080), (.070, 1.16, .108)], 4), np.linspace(.024, .013, 13)), .015)
    return d
def mucn(p): m = turned('y', 9); q = (p - R(0, 1.592, -.008)) @ m; return np.minimum(smax(drum(p, (0, 1.560, -.010), .086, .034, .01), -(p[:, 1] - 1.51), .005), box(q, (0, .012, 0), (.128, .0055, .128), .003))
def cunhan(k):
    """k: a (she holds the red folder before her), b (she holds it up), c (his hair is short)"""
    up = k == 'b'; return kept('t_cn' + k, lambda: dict(ao=carve(lambda p: aocn(p, up), (-.36, .24, -.27), (.36, 1.80, .30), .012, 900), dau=carve(daucn, (-.10, 1.30, -.11), (.10, 1.61, .11), .0065, 300), toc=carve(lambda p: toccn(p, k != 'c'), (-.12, 1.08, -.14), (.12, 1.63, .14), .0075, 360 if k != 'c' else 200), mu=carve(mucn, (-.20, 1.49, -.20), (.20, 1.62, .20), .006, 160),
        tay=carve(lambda p: egg(p, (-.19, 1.755, .145), (.030, .045, .034)) if up else two(lambda q: egg(q, (.098, .955, .262), (.024, .040, .040)))(p), (-.24, .90, .1), (.14, 1.82, .32), .007, 160), quan=carve(two(lambda q: cone(q, (.072, .045, 0), (.066, .50, 0), .072, .075)), (-.16, .03, -.09), (.16, .52, .09), .012, 160), giay=carve(two(lambda q: smax(egg(q, (.075, .03, .045), (.036, .034, .10)), -q[:, 1], .003)), (-.13, 0, -.08), (.13, .07, .16), .008, 120)), aocn, daucn, toccn, mucn)
