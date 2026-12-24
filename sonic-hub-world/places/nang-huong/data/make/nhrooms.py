"""the bedrooms, the parents' room with its closet, the bathroom (4/7/2014, 19/7/2014, 27/6/2015, 31/12/2015; 12/2/2023)"""
from nhhall import *
def blind(k, w, out, z):
    """the striped blind of a window, drawn up: w = (x0, x1, y0, y1); the wall's face at z, the room to the side of out"""
    x0, x1, y0, y1 = w; L = x1 - x0 + .10; n = 4; top = y1 + .05; s = out
    f = (lambda u: x0 - .05 + L * u) if s > 0 else (lambda u: x1 + .05 - L * u)
    k.sheet(lambda u, v: np.array([f(u), top - (.24 + .05 * np.abs(np.sin(u * n * math.pi)) ** .6) * (1 - v), z + s * (.055 + .01 * np.sin(u * 30) * (1 - v))]), 44, 4, 'stripes', lm=50, two=True, uv=np.stack(np.meshgrid(np.linspace(0, L, 45), np.linspace(0, .3, 5)), 2)); k.box(x0 - .05, top, z, x1 + .05, top + .018, z + s * .06, 'joind', lm=0)
    P = [(.032, -.26), (.018, -.31), (.036, -.29), (.016, -.35), (.032, -.33)]; q = np.linspace(0, 1, 5)
    k.sheet(lambda u, v: np.array([f(u), top + np.interp(v, q, [p[1] for p in P][::-1]) + .010 * np.sin(u * 22) * (1 - v), z + s * (np.interp(v, q, [p[0] for p in P][::-1]) + .003 * np.sin(u * 19))]), 40, 10, 'stripesv', lm=30, two=True, uv=np.stack(np.meshgrid(np.linspace(0, L, 41), np.linspace(0, .4, 11)), 2))
def bed(k, L, W, h, sheet, head=1.0, m='bedw', uv=None):
    """a dark wooden bed: its head at x 0, its length along +x, its width about z 0"""
    k.box(.0, .10, -W / 2 - .02, .06, head - .05, W / 2 + .02, m, r=.006, grain='z', lm=50); k.box(-.01, head - .05, -W / 2 - .05, .09, head, W / 2 + .05, m, r=.012, grain='z', lm=40); [k.box(.055, .42, s * (W / 2 - .06) - .05, .085, head - .06, s * (W / 2 - .06) + .05, m, r=.006, grain='y', lm=30) for s in (-1, 1)]
    with k.at(.06, 0, 0, ry=90): field(k, rect(-W / 2 + .16, .50, W / 2 - .16, head - .10), [(0, 0), (0, .014), (.014, .018), (.024, .004), (.03, .004)], m, lm=0); [field(k, rect(x - .03, head - .125, x + .03, head - .065), [(0, 0), (.0, .02), (.029, .036)], m, lm=0) for x in (-W / 2 + .06, 0, W / 2 - .06)]
    for s in (-1, 1): k.box(.05, .13, s * W / 2 - .022, L, h, s * W / 2 + .022, m, r=.01, grain='x', lm=40)
    k.box(L - .035, .13, -W / 2 - .02, L + .012, h, W / 2 + .02, m, r=.012, grain='z', lm=40)
    for x in (.10, L - .10):
        for s in (-1, 1): k.lathe([(1e-3, 0)], m) if 0 else put(k, lambda: k.lathe([(.030, 0), (.042, .03), (.035, .07), (.055, .13)], m, 14), x, 0, s * (W / 2 - .07))
    u = uv or [[0, 0], [1, 0], [1, 1], [0, 1]]; a, b = .07, L - .045; w = W / 2 - .03; n = 26
    def S(p, q): x = a + (b - a) * p; z = w - 2 * w * q; e = np.minimum(np.minimum(p, 1 - p) * (b - a), np.minimum(q, 1 - q) * 2 * w); return np.array([x, h - .02 + .035 * (1 - np.exp(-e / .03)) + .004 * np.sin(x * 9 + z * 4) * np.sin(z * 11), z])
    g = np.stack(np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)), 2); U = np.stack([g[..., 0] * (b - a), g[..., 1] * 1.6 if sheet == 'purple' else g[..., 1] * 2 * w], 2); k.sheet(S, n, n, sheet, lm=60, uv=U); k.solid((0, 0, -W / 2), (L, .5, W / 2))
def bookcase(k, W, H, m='bookw', D_=.36, seed=3, books=True):
    """glazed above, doors below; its back at z 0, looks to +z"""
    w = W / 2; k.box(-w, .06, 0, -w + .022, H, D_, m, grain='y', lm=40); k.box(w - .022, .06, 0, w, H, D_, m, grain='y', lm=40); k.box(-w - .02, H, 0, w + .02, H + .05, D_ + .03, m, r=.012, grain='x', lm=40); k.box(-w + .01, 0, .02, w - .01, .06, D_ - .02, 'joind', lm=0); k.box(-w, .06, 0, w, H, .012, m, grain='y', lm=40); k.box(-w - .008, .72, 0, w + .008, .75, D_ + .025, m, r=.006, grain='x', lm=30)
    with k.at(0, 0, D_): kdoor(k, -w + .004, 0, .08, .715, 0, 'solid', 1, m); kdoor(k, 0, w - .004, .08, .715, 0, 'solid', -1, m); kdoor(k, -w + .004, 0, .76, H - .005, 0, 'glass', 1, m, low=1.25); kdoor(k, 0, w - .004, .76, H - .005, 0, 'glass', -1, m, low=1.25); [k.box(x - .009, .80, .004, x + .009, H - .05, .016, m, lm=0) for x in (-w / 2, w / 2)]; [k.box(s * w / 2 - w / 2 + .05, y - .008, .004, s * w / 2 + w / 2 - .05, y + .008, .016, m, lm=0) for s in (-1, 1) for y in (1.12, 1.50)]
    for i, y in enumerate((.76, 1.12, 1.48)):
        k.box(-w + .02, y - .012, .01, w - .02, y, D_ - .03, m, lm=20)
        if books: put(k, lambda: bookrow(k, W * (.62, .8, .5)[i], .25, .18, seed + i, .08), -w + .05, y, D_ - .08)
    k.solid((-w, 0, 0), (w, H, D_))
def wardrobe(k, W, H, n=2, m='bookw', D_=.60):
    w = W / 2; k.box(-w, .10, 0, w, H - .06, D_ - .02, m, grain='y', lm=40, skip='z'); k.box(-w - .02, H - .06, 0, w + .02, H, D_ + .03, m, r=.014, grain='x', lm=40); k.box(-w, 0, 0, w, .10, D_ - .03, 'joind', lm=20); q = W / n
    with k.at(0, 0, D_ - .02):
        for i in range(n): a = -w + i * q; kdoor(k, a + .003, a + q - .003, .36, H - .07, 0, 'solid', 1 if i % 2 == 0 else -1, m, low=1.10); kdoor(k, a + .003, a + q - .003, .11, .35, 0, 'solid', 0, m)
    k.solid((-w, 0, 0), (w, H, D_))
def laptop(k, screen='screen'):
    """his black laptop with its silver rim"""
    w, d = .335, .24; k.box(-w / 2, .004, -d / 2, w / 2, .03, d / 2, 'gl#121216', r=.007); [k.box(-w / 2 + .018 + i * (w - .036) / 15 + .001, .0302, -d / 2 + .035 + j * .019, -w / 2 + .018 + (i + 1) * (w - .036) / 15 - .001, .0335, -d / 2 + .052 + j * .019, 'pl#0c0c0f', lm=0, skip='y') for j in range(6) for i in range(15)]; k.box(-.045, .0302, d / 2 - .075, .045, .0308, d / 2 - .028, 'steelm', lm=0, skip='y')
    with k.at(0, .024, -d / 2 + .004, rx=-16): k.box(-w / 2, 0, -.012, w / 2, .235, 0, 'gl#101014', r=.004, lm=0); a = w / 2 - .015; k.quad((-a, .02, .0015), (a, .02, .0015), (a, .22, .0015), (-a, .22, .0015), screen, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('screen', 1, (-a, .03, .004), (2 * a, 0, 0), (0, .187, 0))
def officechair(k):
    b = 'mt#1b1c20'; [beam(k, (0, .07, 0), (.29 * math.cos(a), .055, .29 * math.sin(a)), .045, .03, 'pl#151517', lm=0) for a in np.arange(5) * 1.2566]; [k.ball(.29 * math.cos(a), .028, .29 * math.sin(a), .028, 'pl#101012', 10, 6) for a in np.arange(5) * 1.2566]; k.cyl((0, .07, 0), (0, .42, 0), .025, 'pl#1a1a1c', n=12); puff(k, -.25, .42, -.24, .25, .50, .25, 'cl#1f2024', .035, .012)
    with k.at(0, .52, -.24, rx=82): puff(k, -.22, -.05, -.66, .22, .03, .0, 'cl#1f2024', .035, .012)
    [k.tube([(s * .26, .46, .05), (s * .30, .50, .06), (s * .31, .68, .10), (s * .30, .70, -.12), (s * .22, .66, -.24)], .015, 'pl#151517', n=8) for s in (-1, 1)]; k.solid((-.28, 0, -.3), (.28, 1.1, .28))
def tubefix(k, L=1.25):
    k.box(-L / 2, 0, 0, L / 2, .045, .045, 'white', r=.004, lm=0); k.cyl((-L / 2 + .05, .022, .065), (L / 2 - .05, .022, .065), .014, 'tubew', n=10); k.lamp('bulb', 2, (-L / 2 + .05, .022, .065), (L - .10, 0, 0), r=.014)
def cornerroom(k, ph):
    """the room with the panelled wall: the seller's altar stood there; later a bed, a desk, a bookcase"""
    x0, z0, x1, z1 = D.CR; m = 'bedp'; H = 2.66
    # the panelling between two posts, a beam and a hanging fret
    k.box(x0, 0, z0, .38, H, -3.32, m, r=.005, grain='y', lm=50); k.box(x0, 0, -.62, .38, H, z1, m, r=.005, grain='y', lm=50) if ph in ('trong', 'n23') else None
    e = z1 if ph not in ('trong', 'n23') else -.62; n = 6; w = (e + 3.32) / n
    for i in range(n): k.box(x0, .0, -3.32 + i * w + .002, -.01, 2.30, -3.32 + (i + 1) * w - .002, m, r=.003, grain='y', lm=50)
    k.box(x0, 2.30, -3.32, .20, H, e, m, r=.005, grain='z', lm=40); y = 2.30
    def fret(z, s):
        for a, b, c, d in ((0, 0, .34, 0), (.34, 0, .34, -.07), (.10, 0, .10, -.42), (.10, -.42, .02, -.42), (.02, -.10, .24, -.10), (.24, -.10, .24, -.20), (.24, -.20, .10, -.20), (.02, -.28, .18, -.28), (.18, -.28, .18, -.36), (.18, -.36, .10, -.36), (.02, -.10, .02, -.50), (.02, -.50, .10, -.50), (.10, -.50, .10, -.42)):
            p, q = (.12, y + b, z + s * a), (.12, y + d, z + s * c); k.box(.105, min(p[1], q[1]) - .008, min(p[2], q[2]) - .008, .13, max(p[1], q[1]) + .008, max(p[2], q[2]) + .008, 'darkw', lm=0)
    fret(-3.32, 1); fret(e, -1); [k.box(.105, y - .075, z - .008, .13, y, z + .008, 'darkw', lm=0) for z in np.arange(-2.85, e - .5, .22)]; k.box(.105, y - .083, -2.95, .13, y - .067, e - .36, 'darkw', lm=0)
    blind(k, D.WCR, 1, z0) if ph != 'trong' else None
    with k.at((x0 + x1) / 2 + .3, H, -2.0): k.lathe([(.20, 0), (.205, -.03), (.18, -.07), (.10, -.09), (1e-4, -.095)][::-1], 'shadew', 30); k.lamp('bulb', 0, (0, -.05, 0), r=.045)
    k.box(.38, 1.42, -3.60, .392, 1.55, -3.54, 'pl#eeeadc', r=.003, lm=0)
    if ph == 'trong': return
    if ph == 'n23': put(k, lambda: heap(k, .6, .5, .16, 'cl#c8c2b4', 4), 1.6, 0, -1.2); put(k, lambda: k.box(-.2, 0, -.15, .2, .28, .15, 'pa#b08a5a', r=.004, lm=30), 2.4, 0, -.7, ry=14); return
    with k.at(.0, 0, -2.48): bed(k, 1.94, 1.52, .42, 'purple', 1.0)
    with k.at(.36, .45, -2.86, ry=6): heap(k, .62, .5, .15, 'quilt' if ph != 'n16' else 'checkq', 2)
    with k.at(.34, .45, -2.05, ry=-12): heap(k, .30, .34, .11, 'cl#2a7ab8', 5); 
    with k.at(.62, .45, -1.98, ry=14): heap(k, .34, .28, .08, 'cl#3a4454', 7)
    with k.at(1.72, .45, -3.02, ry=8): heap(k, .30, .26, .07, 'cl#17181b', 9)
    # the desk on the hall's side, the laptop left open
    a, b, c, d, h = .74, 2.02, -1.05, -.30, .765; w_ = 'deskw'; k.box(a, h - .035, c, b, h, d, w_, r=.012, grain='x', lm=60); k.box(b - .04, 0, c + .04, b - .015, h - .035, d, w_, grain='y', lm=40); k.box(a + .015, 0, c + .04, a + .42, h - .035, d, w_, grain='y', lm=40); k.box(a + .42, h - .35, d - .03, b - .04, h - .035, d - .01, w_, grain='x', lm=30)
    with k.at(0, 0, c + .04, ry=180): [kdoor(k, -a - .415, -a - .02, .06 + i * .22, .27 + i * .22, 0, 'solid', 0, w_) for i in range(3)]
    k.solid((a, 0, c), (b, h, d))
    with k.at(1.36, h, -.62, ry=174): laptop(k)
    with k.at(1.72, h, -.78, ry=150): k.box(-.09, 0, -.12, .09, .010, .12, 'pa#7aa4d8', r=.002, lm=0); k.box(-.07, .010, -.08, .07, .0106, -.01, 'pa#e8eef4', lm=0)
    with k.at(1.10, h, -.74): k.ball(0, .016, 0, .030, 'pl#1a1a1e', 14, 8, sy=.55)
    for x in (.94, 1.86):
        if ph != 'moi': k.box(x - .045, h, -.42, x + .045, h + .20, -.32, 'gl#141417', r=.006, lm=0); put(k, lambda: k.lathe([(.032, 0), (.034, .002), (.012, .004), (1e-4, .006)], 'mt#2a2a2e', 18), x, h + .07, -.421, rx=-90)
    with k.at(1.48, 0, -1.34): dchair(k)
    if ph == 'n16': put(k, lambda: heap(k, .40, .10, .34, 'cl#17181b', 8), 1.48, .66, -1.58)
    with k.at(.30, 0, z1, ry=180): bookcase(k, .82, 1.95, seed=5)
    with k.at(2.62, 0, -2.12, ry=-70): k.extrude([(-.13, -.10), (.13, -.10), (.14, .06), (.10, .13), (-.10, .13), (-.14, .06)], 0, .86, 'pl#d9d3bd', lm=30); k.box(-.10, .86, -.08, .10, .90, .10, 'pl#16171a', r=.006, lm=0); [k.box(-.09, .12 + i * .026, .128, .09, .128 + i * .026, .134, 'pl#a8a28c', lm=0) for i in range(26)]; k.solid((-.14, 0, -.12), (.14, .9, .14))
    with k.at(2.75, 0, -2.62): k.cyl((0, 0, 0), (0, 1.62, 0), .014, 'chrome', n=12); [k.tube([(.0, .10, 0), (.12 * math.cos(q), .06, .12 * math.sin(q)), (.22 * math.cos(q), .0, .22 * math.sin(q))], .010, 'chrome', n=8) for q in np.arange(4) * 1.571]; [(k.tube([(0, y, 0), (.10 * math.cos(q), y + .03, .10 * math.sin(q)), (.15 * math.cos(q), y + .10, .15 * math.sin(q))], .007, 'chrome', n=6), k.ball(.15 * math.cos(q), y + .115, .15 * math.sin(q), .018, 'chrome', 10, 7)) for y in (1.30, 1.50) for q in np.arange(4) * 1.571 + y]; k.ball(0, 1.64, 0, .028, 'chrome', 14, 9); put(k, lambda: folds(k, .30, .72, 'cl#c84a8a', n=4, d=.05, seed=3), .10, .62, .08, ry=30)
    with k.at(x1, 0, -3.12, ry=-90): wardrobe(k, 1.16, 1.98, 2, 'altarw', .56)
def pianoroom(k, ph):
    """the second room: the piano under its fringed cover, a bed, a wardrobe"""
    x0, z0, x1, z1 = D.SR; H = 2.66
    with k.at((x0 + x1) / 2, H, -2.0): k.lathe([(.20, 0), (.205, -.03), (.18, -.07), (.10, -.09), (1e-4, -.095)][::-1], 'shadew', 30); k.lamp('bulb', 0, (0, -.05, 0), r=.045)
    if ph == 'trong': return
    blind(k, D.WSR, 1, z0)
    if ph == 'n23': return
    with k.at(x0 + .06, 0, -2.06, ry=90): piano(k)                                  # its own x runs toward the window, its front to the room
    with k.at(4.62, 0, -2.80, ry=90): pianostool(k)
    with k.at(x0, 0, -1.50, ry=90): wardrobe(k, 1.06, 2.05, 2, 'bookw', .58)
    with k.at(5.66, 0, -1.42, ry=90): bed(k, 2.02, 1.56, .40, 'purple', .98)
    with k.at(5.30, .43, -1.80): pillow(k, .55, .36, .12, 'cl#cdb6d6'); 
    with k.at(6.02, .43, -1.80): pillow(k, .55, .36, .12, 'cl#e8e4ec')
    with k.at(6.0, .43, -2.95, ry=8): heap(k, .55, .5, .12, 'quilt', 3)
    # the music stand by the window
    with k.at(4.50, 0, -3.35, ry=-30):
        [k.tube([(0, .30, 0), (.20 * math.cos(q), 0, .20 * math.sin(q))], .006, 'mt#1a1a1c', n=6) for q in np.arange(3) * 2.094 + .4]; k.cyl((0, .22, 0), (0, 1.02, 0), .008, 'mt#1a1a1c', n=8); Q = [(-.21, 1.0, .02), (.21, 1.0, .02), (.19, 1.22, -.05), (-.19, 1.22, -.05)]; k.tube(Q, .004, 'mt#1a1a1c', n=5, closed=True); [k.tube([(0, 1.22, -.05), q_], .0035, 'mt#1a1a1c', n=5) for q_ in Q[:2]]; k.box(-.21, .99, .02, .21, 1.0, .055, 'mt#1a1a1c', lm=0)
def piano(k):
    """the black upright that came along from the older home, under a red cover with a gold fringe (19/7/2014)"""
    b = 'gl#0a0a0c'; w = 1.50
    k.box(0, .12, .0, w, .62, .34, b, r=.004); k.box(.03, .05, .04, w - .03, .13, .32, b, lm=0); k.box(-.004, 0, .0, .05, .07, .58, b, r=.006); k.box(w - .05, 0, .0, w + .004, .07, .58, b, r=.006); k.box(0, .62, .0, w, 1.19, .32, b, r=.004); k.box(-.012, 1.19, -.01, w + .012, 1.215, .345, b, r=.008)
    for x in (0, w - .05): k.box(x, .6, .28, x + .05, .78, .58, b, r=.012); k.box(x + .004, .07, .50, x + .046, .6, .545, b, r=.006)
    k.box(.05, .6, .30, w - .05, .66, .58, b, r=.004); n = 52; q = (w - .12) / n
    for i in range(n): k.box(.06 + i * q + .0006, .665, .40, .06 + (i + 1) * q - .0006, .683, .565, 'gl#f0eee4', skip='yz', lm=0)
    for i in range(n - 1):
        if (i + 5) % 7 in (0, 1, 3, 4, 5): k.box(.06 + (i + .68) * q, .683, .40, .06 + (i + 1.32) * q, .695, .505, 'gl#0c0c0e', skip='yz', lm=0)
    k.box(.05, .67, .30, w - .05, .70, .39, b, r=.004, lm=0); beam(k, (.05, .725, .375), (w - .05, .725, .375), .016, .008, 'brass', lm=0); k.quad((.05, .72, .38), (w - .05, .72, .38), (w - .05, .97, .335), (.05, .97, .335), b, lm=40); k.box(.42, .78, .372, w - .42, .80, .40, b, r=.003, lm=0)
    [k.box(w / 2 + x - .02, .04, .34, w / 2 + x + .02, .055, .45, 'brass', r=.006, lm=0) for x in (-.13, 0, .13)]
    top = 1.218; n = 80; sc = lambda u: .20 + .085 * np.abs(np.sin(np.clip(u, 0, 1) * 5 * math.pi)) ** .75
    k.sheet(lambda u, v: np.array([-.015 + u * (w + .03), 0 * u + top, .36 - v * .37]), 20, 6, 'pianoc', lm=60); k.sheet(lambda u, v: np.array([-.015 + u * (w + .03), top - (1 - v) * sc(u), .364 + .012 * np.sin(u * 50) * (1 - v) + .006]), n, 7, 'pianoc', lm=60)
    for u in np.linspace(0, 1, 250): s = sc(u); x = -.015 + u * (w + .03); k.box(x, top - s - .055, .368, x + .0042, top - s + .008, .374, 'cl#c9b27a', lm=0, skip='xXzy')
    for X, d in ((-.018, 1), (w + .018, -1)):
        k.sheet(lambda u, v: np.array([X + 0 * u, top - (1 - v) * .28, (.0 + u * .37) if d > 0 else (.37 - u * .37)]), 12, 6, 'pianoc', lm=40, two=True); [k.box(X - .003, top - .335, .005 + i * .0105, X + .003, top - .28, .009 + i * .0105, 'cl#c9b27a', lm=0) for i in range(35)]
    with k.at(.36, top + .002, .17): basin(k, .34, .2, .09, 'a8cc3a', slot=1)
    with k.at(.72, top + .002, .17): k.lathe([(.03, 0), (.055, .03), (.05, .07), (.035, .10), (.04, .105)], 'cup', 20); flowers(k, ['b8203a', 'd84a7a', 'c82a4a'], n=9, h=.16, sp=.08, y=.06, seed=6, r=.034, leaf='3f6a30')
    with k.at(1.02, top + .002, .17): heap(k, .28, .2, .12, 'cl#b81e28', 6); 
    with k.at(1.27, top + .002, .13, rx=-12): frame(k, .24, .28, 'calend', 'pl#d8e8dc', .03, .012) if 0 else k.box(-.12, 0, -.006, .12, .28, .006, 'pl#d5e6da', r=.003, lm=0); k.box(-.085, .07, .006, .085, .24, .007, 'pa#8a9a8c', lm=0)
    k.solid((0, 0, 0), (w, 1.25, .58))
def pianostool(k):
    b = 'gl#0c0c0e'; W, Dp, H = .56, .34, .5
    for x in (-1, 1):
        for z in (-1, 1): beam(k, (x * (W / 2 - .04), H - .12, z * (Dp / 2 - .04)), (x * (W / 2 - .03), 0, z * (Dp / 2 - .03)), .036, .036, b, up=(0, 0, 1), r=.004)
    k.box(-W / 2 + .01, H - .13, -Dp / 2 + .01, W / 2 - .01, H - .07, Dp / 2 - .01, b, r=.004); puff(k, -W / 2, H - .075, -Dp / 2, W / 2, H - .02, Dp / 2, 'leather', .025, .012, [-.14, .14], [0], .012, .02, lm=0); k.solid((-W / 2, 0, -Dp / 2), (W / 2, H, Dp / 2))
def parents(k, ph):
    x0, z0, x1, z1 = D.PR; m = 'bookw'
    # cove light at the raised ceiling's edge
    k.lamp('covep', 2, (D.PLOW - .06, D.H2 - .06, z0 + .1), (0, 0, z1 - z0 - .2), r=.012); k.box(D.PLOW, D.H, z0, D.PLOW + .02, D.H + .07, z1, 'ceilw', lm=30); [put(k, lambda: (k.cyl((0, 0, 0), (0, -.006, 0), .05, 'white', n=18), k.disc(.036, -.0065, 'lgrey', 16, up=False)), x, D.H2, z) for x in (.9, 2.1, 3.2) for z in (9.4, 11.3)]
    with k.at(2.15, 2.44, z1, ry=180): tubefix(k)
    k.box(x0, 0, 11.86, .30, D.H2, z1, 'bedp', r=.005, grain='y', lm=40); k.box(x0, 0, z0, .02, 2.2, 11.86, 'bedp', r=.004, grain='y', lm=40); k.box(x0, 2.2, z0, .22, 2.42, 11.86, 'bedp', r=.005, grain='z', lm=40)
    if ph == 'trong': return
    blind(k, D.WPR, -1, z1)
    if ph == 'n23': put(k, lambda: heap(k, .7, .5, .18, 'pl#1b1c1f', 6), 2.6, 0, 11.6); return
    with k.at(.04, 0, 10.62): bed(k, 2.06, 1.74, .42, 'grids', 1.02)
    with k.at(1.10, .45, 9.98, ry=4): roll(k, -.62, .62, .085, 'grids')
    [put(k, lambda: pillow(k, .42, .62, .13, 'cl#b9c2c4'), .36, .44, z) for z in (10.2, 11.02)]
    # the wardrobe and its rounded end shelves
    with k.at(1.94, 0, z0, ry=0): wardrobe(k, 1.90, 2.12, 3, m, .68)
    for y in (.02, .42, .82, 1.22, 1.62, 2.06): k.extrude([(2.89, z0)] + [(2.89 + .24 * math.sin(a), z0 + .66 * (1 - (1 - math.cos(a)) * 1.0) if 0 else z0 + .66 * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)], y, y + .025, m, lm=0, bottom=True)
    k.box(2.89, .02, z0, 3.10, 2.08, z0 + .015, m, grain='y', lm=30)
    # the long low cabinet and the desk along the closet's wall
    X = 4.56; h = .71
    with k.at(X, 0, 0, ry=-90):                                                       # its x runs along z
        a, b = 10.06, 12.22; k.box(a, h - .03, -(x1 - X), b, h, .02, m, r=.008, grain='x', lm=60); k.box(a + .02, .06, -(x1 - X), 11.62, h - .03, -.02, m, lm=40, skip='z'); k.box(a + .04, 0, -.45, 11.60, .06, -.04, 'joind', lm=0); k.box(b - .03, 0, -(x1 - X), b, h - .03, 0, m, grain='y', lm=30)
        kdoor(k, a + .02, 10.44, .08, h - .035, -.02, 'solid', 1, m); [kdoor(k, 10.44, 11.18, .08 + i * .20, .275 + i * .20, -.02, 'solid', 0, m) for i in range(2)]; k.box(10.46, .49, -.018, 11.16, h - .035, -.012, 'dark', lm=0); kdoor(k, 11.18, 11.62, .08, h - .035, -.02, 'solid', -1, m)
        k.solid((a, 0, -(x1 - X)), (b, h, .02))
        put(k, lambda: bottle(k, .20, .03, 'b8d0dc', '3a6ab8', mat='cup'), 10.22, h, -.25); put(k, lambda: (k.lathe([(.05, 0), (.06, .02), (.05, .03)], 'gl#1a1a1c', 18), k.ball(0, .075, 0, .05, 'gl#1a1a1c', 16, 10)), 10.86, h, -.28); put(k, lambda: (k.box(-.09, 0, -.005, .09, .15, .005, 'pa#e8eaec', lm=0), k.ball(0, .05, .03, .04, 'mt#8a5a2a', 10, 7)), 11.14, h, -.30, rx=-8); put(k, lambda: k.box(-.09, 0, -.02, .09, .02, .02, 'pl#e6e6e0', r=.004, lm=0), 11.24, h, -.12, ry=8)
        with k.at(11.92, h, -.26, ry=-14): laptop(k)
    with k.at(4.18, 0, 11.70, ry=60): officechair(k)
    with k.at(3.48, 0, 11.86, ry=-90): dchair(k, 'chairdk')
    with k.at(4.35, 0, 9.86, ry=-70): standfan(k, 1.02, 'e8d2dc', 'dcc8d0', 'c8c4dc', .20)
    with k.at(1.0, 0, z1, ry=180): bookcase(k, .94, 1.95, m, .40, 9)
    # the white steel rack with bags, by the window
    with k.at(2.33, 0, 11.98):
        for sx in (-.22, .22):
            for sz in (-.16, .16): k.cyl((sx, 0, sz), (sx, .82, sz), .009, 'pl#d8dadc', n=8)
        for y in (.10, .46, .80): [k.tube([(-.22, y, -.16), (.22, y, -.16), (.22, y, .16), (-.22, y, .16)], .006, 'pl#d8dadc', n=6, closed=True)]; k.box(-.21, y + .004, -.15, .21, y + .010, .15, 'mesh', lm=0)
        put(k, lambda: heap(k, .34, .26, .30, 'pl#cfd6d2', 5), .02, .81, 0); put(k, lambda: heap(k, .36, .26, .20, 'pl#8a9098', 6), 0, .11, 0); k.box(-.16, .47, -.1, .18, .53, .08, 'cl#b03a4a', r=.02, lm=0); k.solid((-.24, 0, -.18), (.24, 1., .18))
    with k.at(1.92, 0, 11.70, ry=20): heap(k, .46, .36, .30, 'pl#17181b', 11)
    w, h_ = .34, .50; z = 10.34; k.quad((x1 - .004, 1.46, z - w / 2), (x1 - .004, 1.46, z + w / 2), (x1 - .004, 1.46 + h_, z + w / 2), (x1 - .004, 1.46 + h_, z - w / 2), 'calend', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    # the closet beyond the passage
    c = D.CL
    with k.at(c[2], 0, 9.22, ry=-90): wardrobe(k, 1.40, 2.05, 3, 'joind', .58)
    k.cyl((c[0] + .35, 1.75, c[1] + .02), (c[0] + .35, 1.75, c[1] + .5), .010, 'chrome', n=8); [put(k, lambda: folds(k, .40, .80, 'cl#' + q, n=4, d=.03, seed=i), c[0] + .35, .92, c[1] + .12 + i * .10) for i, q in enumerate(('d8a8b4', '6a7a8a', 'c8c4bc', '3a4658'))]; put(k, lambda: basin(k, .34, .3, .32, 'dfe2e4', slot=1), c[0] + .28, 0, c[1] + .75); k.box(c[0] + .5, .002, 9.35, c[0] + 1.0, .012, 9.75, 'cl#a8a898', lm=0)
def bath(k, ph):
    x0, z0, x1, z1 = D.WC; H = 2.4
    with k.at((x0 + x1) / 2, H, .8): k.lathe([(.13, 0), (.135, -.03), (.10, -.06), (1e-4, -.07)][::-1], 'shadew', 24); k.lamp('wc', 0, (0, -.04, 0), r=.04)
    with k.at(x1 - .02, 0, .52, ry=-90):                                              # the toilet
        c = 'gl#f1f0ec'; k.box(-.19, .38, 0, .19, .74, .17, c, r=.03, lm=30); k.box(-.20, .74, 0, .20, .775, .18, c, r=.012, lm=0); E = lambda rx, rz, y, cz: [(rx * math.cos(a), y, cz + rz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)[:-1]]; rows = [E(.11, .20, 0, .30), E(.10, .19, .10, .30), E(.13, .22, .24, .34), E(.18, .245, .38, .39), E(.185, .25, .40, .39)]; k.ring(np.array(rows)[:, ::-1], nrm(np.array(rows)[:, ::-1] - np.array([0, .2, .35])), c, lm=0); k.extrude([(p[0], p[2]) for p in E(.185, .25, 0, .39)], .40, .425, c, lm=0); k.solid((-.2, 0, 0), (.2, .75, .65))
    with k.at(5.30, 0, z0, ry=0):                                                     # basin, mirror, the glass shelf
        c = 'gl#f1f0ec'; k.lathe([(.05, .64), (.16, .70), (.235, .80), (.245, .82), (.22, .82), (.15, .73), (1e-4, .70)], c, 28); k.box(-.24, .76, 0, .24, .83, .12, c, r=.02, lm=0); k.lathe([(.08, 0), (.07, .3), (.09, .66)], c, 20); k.tube([(0, .83, .06), (0, .93, .06), (0, .95, .14)], .012, 'chrome', n=8); k.box(-.24, 1.18, 0, .24, 1.78, .012, 'mirror', r=.003, lm=0); k.box(-.26, 1.10, 0, .26, 1.11, .12, 'greenedge', lm=0)
    with k.at(6.20, 0, z0): k.box(-.10, .98, 0, .10, 1.04, .05, 'chrome', r=.01, lm=0); k.tube([(0, 1.0, .05), (.02, .8, .10), (.05, 1.3, .08), (.05, 1.80, .06)], .008, 'chrome', n=6); k.cyl((.05, 1.80, .06), (.05, 1.83, .14), .035, 'chrome', n=14)
    with k.at(6.85, 1.86, z1, ry=180): k.box(-.30, 0, 0, .30, .36, .30, 'pl#eeeeea', r=.05, lm=30); [k.tube([(s * .06, 0, .12), (s * .06, -.10, .12), (s * .09, -.14, .06), (s * .06, -.18, .02)], .008, 'chrome', n=6) for s in (-1, 1)]
    with k.at(6.42, 1.16, z1, ry=180): k.box(-.24, 0, 0, .24, .60, .012, 'steelm', lm=0); [k.box(-.24, y, .012, .24, y + .008, .16, 'greenedge', lm=0) for y in (.0, .29, .59)]
    if ph not in ('trong',): put(k, lambda: sandal(k, '1c1c20'), 5.05, .016, 1.16, ry=70); put(k, lambda: sandal(k, '1c1c20'), 5.07, .016, 1.02, ry=78); k.box(4.02, .003, .95, 4.42, .014, 1.52, 'cl#d8d4c8', r=.003, lm=0)
    elif ph == 'trong': k.box(4.0, .003, .90, 4.45, .008, 1.40, 'pa#dcdcd6', lm=0)
def rooms_(k, ph): cornerroom(k, ph); pianoroom(k, ph); parents(k, ph); bath(k, ph)
