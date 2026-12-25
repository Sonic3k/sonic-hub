"""the bedrooms, the parents' room with its closet, the bathroom (4/7/2014, 19/7/2014, 27/6/2015, 31/12/2015; 12/2/2023)"""
from nhhall import *
from nhcloth import *
from nhjoin import sweep, sawn, slatchair
from nhsoft import cushion, bolster, oval, tuft
def blind(k, w, out, z, low=.47, u0=.08, inside=False):
    """the striped blind of a window: a scalloped head and, as far down as low says, the cloth behind it; w = (x0, x1, y0, y1); the wall's face at z, the room to the side of out"""
    x0, x1, y0, y1 = w; q = 0 if inside else .05; L = x1 - x0 + 2 * q; top = y1 + (-.022 if inside else .05); to = (lambda s, y, d: np.stack(np.broadcast_arrays(x0 - q + np.asarray(s), y, z + np.asarray(d)), -1)) if out > 0 else (lambda s, y, d: np.stack(np.broadcast_arrays(x1 + q - np.asarray(s), y, z - np.asarray(d)), -1)); pelmet(k, to, L, top, L / 2, L / 2, u0, **(dict(lo=.235, hi=.195) if inside else {}))
    if low < .28: return
    if low > .4: letdown(k, to, L, top - .03, top - low + .20, u0=u0, d=.032, rod=''); fold = .245 if low > .6 else .21; drawnup(k, to, L, top - low + fold, fold, u0, mat='stripesl', lift=.012)
    else: drawnup(k, to, L, top, low, u0)
def bed(k, L, W, h, sheet, head=1.0, m='bedw', uv=None, style='fluted', foot=.17):
    """a dark wooden bed: its head at x 0, its length along +x, its width about z 0. Its headboard: a moulded cap, under it a frieze with three grooves at either side of a small pyramid, a beaded line, a plain panel in a thin frame, at the ends pilasters with a pyramid above and below, fluted on his (4/7/2014; the parents': film of 12/2/2023)"""
    his = style == 'fluted'; e = W / 2 + (.02 if his else .045); pw = .125 if his else .078; i0 = e - pw; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004, lm=0), **o}); yf = head - .125; py = lambda x, y, z, q=.030: put(k, lambda: field(k, rect(-z - q, y - q, -z + q, y + q), [(0, 0), (0, .005), (q - .002, .005 + q * .75)], m, lm=0), x, 0, 0, ry=90)
    b(.0, .10, -e, .045, head - .045, e, grain='z', lm=100); b(-.01, head - .050, -e - .010, .074, head - .026, e + .010, r=.008, grain='z'); b(-.01, head - .027, -e - .028, .100, head, e + .028, r=.011, grain='z', lm=70)
    for s in (-1, 1):
        a, c = sorted((s * e, s * i0)); b(.045, .36, a, .074, head - .050, c, grain='y', lm=100, skip='x'); n = 3 if his else 2; [k.box(.0735, .60, (a + c) / 2 + (q - (n - 1) / 2) * pw / 4 - .0035, .0748, head - .155, (a + c) / 2 + (q - (n - 1) / 2) * pw / 4 + .0035, 'pl#43200f', lm=0) for q in range(n)]; [py(.074, y, (a + c) / 2, .030 if his else .022) for y in (head - .083, .505 if his else .465)]
        g0, g1 = sorted((s * .16, s * (i0 - .11)) if his else (s * .235, s * .66)); [(k.box(.0555, head - .077 - q * .023 - .0035, g0, .0566, head - .077 - q * .023 + .0035, g1, 'pl#43200f', lm=0), k.box(.0555, head - .077 - q * .023 - .0065, g0, .0580, head - .077 - q * .023 - .0040, g1, m, lm=0)) for q in range(3)]
    b(.045, yf + .004, -i0, .056, head - .050, i0, grain='z', lm=60); py(.056, head - .083, 0); [k.box(.056, y - .0035, z - .0038, .0625, y + .0035, z + .0038, m, lm=0, skip='xzZ') for y in (yf, .493) for z in np.arange(-i0 + .012, i0 - .01, .0125)]
    with k.at(.045, 0, 0, ry=90): field(k, rect(-i0 + .012, .505, i0 - .012, yf - .012), [(0, 0), (0, .011), (.008, .013), (.015, .004), (.020, .003)], m, lm=40)
    for s in (-1, 1): k.box(.05, foot, s * W / 2 - .022, L - .03, h, s * W / 2 + .022, m, r=.008, grain='x', lm=40)
    w_ = W / 2 + .02; r_ = .045; X = L + .012; k.extrude([(L - .035, -w_), (X - r_, -w_)] + [(X - r_ + r_ * math.sin(t), -w_ + r_ - r_ * math.cos(t)) for t in np.linspace(.26, 1.31, 5)] + [(X, -w_ + r_), (X, w_ - r_)] + [(X - r_ + r_ * math.cos(t), w_ - r_ + r_ * math.sin(t)) for t in np.linspace(.26, 1.31, 5)] + [(X - r_, w_), (L - .035, w_)], foot, h - .006, m, lm=40, bottom=True, smooth=True); k.box(L - .030, h - .012, -w_ + r_ * .8, X - .004, h, w_ - r_ * .8, m, r=.005, grain='z', lm=0)
    for s in (-1, 1):
        put(k, lambda: k.lathe([(.030, 0), (.042, .03), (.035, .07), (.055, foot)], m, 14), .10, 0, s * (W / 2 - .07)); z = s * (W / 2 - .045); sweep(k, [(L - .040, foot + .06, z), (L - .040, foot - .01, z), (L - .026, .115, z + s * .012), (L - .020, .075, z + s * .016), (L - .034, .045, z)], [.092, .092, .088, .064, .046], [.092, .092, .088, .064, .046], m, c=.010, lm=0); k.cyl((L - .034, .022, z - .012), (L - .034, .022, z + .012), .022, 'steel', n=14); k.cyl((L - .034, .02, z), (L - .034, .05, z), .008, 'steel', n=8)
    if sheet == 'mattr':                                                              # three leaves of a folding mattress, brown on top, its sides white
        F = (.12, .56, 1.24, 1.92 if L > 2.3 else L - .30, L - .015); F = (.12, 1.22, 1.88, L - .012); w = W / 2 - .025
        for a, b in zip(F, F[1:]): k.box(a, h - .03, -w, b - .004, h + .115, w, 'cl#cfcbc4', r=.022, lm=30); k.quad((a + .012, h + .1162, w - .016), (b - .016, h + .1162, w - .016), (b - .016, h + .1162, -w + .016), (a + .012, h + .1162, -w + .016), sheet, lm=60)
        k.solid((0, 0, -W / 2), (L, .55, W / 2)); return
    u = uv or [[0, 0], [1, 0], [1, 1], [0, 1]]; over = sheet == 'grids'; a, b = .07, L - (.004 if over else .045); w = W / 2 + (.014 if over else -.03); n = 26      # (the parents' hung over the frame's edge, 4/7/2014)
    def S(p, q): x = a + (b - a) * p; z = w - 2 * w * q; e = np.minimum(np.minimum(p, 1 - p) * (b - a), np.minimum(q, 1 - q) * 2 * w); return np.array([x, h - (-.002 if over else .02) + (.018 if over else .035) * (1 - np.exp(-e / .03)) + .004 * np.sin(x * 9 + z * 4) * np.sin(z * 11), z])
    g = np.stack(np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)), 2); U = np.stack([g[..., 0] * (b - a), g[..., 1] * 1.6 if sheet in ('purple', 'lilacs') else g[..., 1] * 2 * w], 2); k.sheet(S, n, n, sheet, lm=60, uv=U); k.solid((0, 0, -W / 2), (L, .5, W / 2))
def bookcase(k, W, H, m='bookw', D_=.36, fill=0):
    """glazed above, each door in two by three panes, doors below; its back at z 0, looks to +z; fill: what lay in the parents' on 4/7/2014 ('july': a big printed bag, papers, two blue books, clothes), or rows of books by this seed"""
    w = W / 2; k.box(-w, .06, 0, -w + .022, H, D_, m, grain='y', lm=40); k.box(w - .022, .06, 0, w, H, D_, m, grain='y', lm=40); k.box(-w - .02, H, 0, w + .02, H + .05, D_ + .03, m, r=.012, grain='x', lm=40); k.box(-w + .01, 0, .02, w - .01, .06, D_ - .02, 'joind', lm=0); k.box(-w, .06, 0, w, H, .012, m, grain='y', lm=40); k.box(-w - .008, .72, 0, w + .008, .75, D_ + .025, m, r=.006, grain='x', lm=30)
    with k.at(0, 0, D_): kdoor(k, -w + .004, 0, .08, .715, 0, 'solid', 1, m); kdoor(k, 0, w - .004, .08, .715, 0, 'solid', -1, m); kdoor(k, -w + .004, 0, .76, H - .005, 0, 'glass', 1, m, low=1.25); kdoor(k, 0, w - .004, .76, H - .005, 0, 'glass', -1, m, low=1.25); [k.box(x - .009, .80, .004, x + .009, H - .05, .016, m, lm=0) for x in (-w / 2, w / 2)]; [k.box(s * w / 2 - w / 2 + .05, y - .008, .004, s * w / 2 + w / 2 - .05, y + .008, .016, m, lm=0) for s in (-1, 1) for y in (1.1225, 1.657)]
    [k.box(-w + .02, y - .014, .01, w - .02, y, D_ - .03, m, lm=20) for y in (.765, 1.170, 1.587)]; k.quad((-w + .022, .765, .0125), (w - .022, .765, .0125), (w - .022, H - .01, .0125), (-w + .022, H - .01, .0125), 'pl#c4c4bc', lm=20)
    if fill and fill != 'july': [put(k, lambda: bookrow(k, W * (.62, .8, .5)[i], .25, .18, fill + i, .08), -w + .05, y, D_ - .08) for i, y in enumerate((.765, 1.170, 1.587))]
    if fill == 'july':
        k.box(-.185, 1.587, .16, .215, 1.835, .27, 'pa#e3e2dc', r=.018, lm=0); [k.box(x, y, .2702, x + a, y + b, .2708, 'pa#' + c, lm=0) for x, y, a, b, c in ((-.150, 1.70, .10, .055, 'b98a70'), (-.02, 1.725, .13, .012, '5a5e66'), (.02, 1.70, .10, .010, '5a5e66'), (-.02, 1.655, .16, .022, '3a3d44'), (-.150, 1.635, .06, .030, '8d9aa6'))]
        [k.box(-.395 + .004 * (i % 2), 1.170 + i * .012, .14, -.245 - .006 * (i % 3), 1.181 + i * .012, .34, 'pa#' + ('e6e6e0', 'd4d8dc')[i % 2], lm=0) for i in range(7)]
        for x, rz, h, c in ((.070, -9, .235, '1f55a8'), (.118, -13, .230, '2a66b8'), (.150, -15, .215, 'd8d4c4')):
            with k.at(x, 1.170, .24, rz=rz): k.box(0, .004, -.085, .034 if c != 'd8d4c4' else .014, h, .085, 'pa#' + c, r=.002, lm=0)
        put(k, lambda: cloth(k, .42, .20, .17, 'pl#20262a', 51), -.17, .765, .20); put(k, lambda: cloth(k, .22, .16, .15, 'cl#33473a', 52), -.06, .765, .25); put(k, lambda: cloth(k, .16, .12, .05, 'cl#d9dbd8', 53), -.26, .765, .30)
    k.solid((-w, 0, 0), (w, H, D_))
def wardrobe(k, W, H, n=2, m='bookw', D_=.60):
    w = W / 2; k.box(-w, .10, 0, w, H - .06, D_ - .02, m, grain='y', lm=40, skip='z'); k.box(-w - .02, H - .06, 0, w + .02, H, D_ + .03, m, r=.014, grain='x', lm=40); k.box(-w, 0, 0, w, .10, D_ - .03, 'joind', lm=20); q = W / n
    with k.at(0, 0, D_ - .02):
        for i in range(n): a = -w + i * q; kdoor(k, a + .003, a + q - .003, .36, H - .07, 0, 'solid', 1 if i % 2 == 0 and i < n - 1 else -1, m, low=1.10); kdoor(k, a + .003, a + q - .003, .11, .35, 0, 'solid', 0, m)
    k.solid((-w, 0, 0), (w, H, D_))
def laptop(k, screen='screen'):
    """his black laptop with its silver rim"""
    w, d = .335, .24; k.box(-w / 2, .004, -d / 2, w / 2, .03, d / 2, 'gl#121216', r=.007); [k.box(-w / 2 + .018 + i * (w - .036) / 15 + .001, .0302, -d / 2 + .035 + j * .019, -w / 2 + .018 + (i + 1) * (w - .036) / 15 - .001, .0335, -d / 2 + .052 + j * .019, 'pl#0c0c0f', lm=0, skip='y') for j in range(6) for i in range(15)]; k.box(-.045, .0302, d / 2 - .078, .045, .0307, d / 2 - .036, 'pl#4a4c52', lm=0, skip='y'); k.box(-.045, .0302, d / 2 - .034, .045, .0316, d / 2 - .024, 'silver', r=.0006, lm=0); k.box(-w / 2 + .004, .008, d / 2 - .002, w / 2 - .004, .017, d / 2 + .0012, 'silverd', lm=0); k.box(w / 2 - .002, .008, -d / 2 + .02, w / 2 + .0012, .017, d / 2 - .02, 'silverd', lm=0)
    with k.at(0, .024, -d / 2 + .004, rx=-16): k.box(-w / 2, 0, -.012, w / 2, .235, 0, 'gl#101014', r=.004, lm=0); a = w / 2 - .015; k.quad((-a, .02, .0015), (a, .02, .0015), (a, .22, .0015), (-a, .22, .0015), screen, uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.lamp('lapt', 1, (-a, .03, .004), (2 * a, 0, 0), (0, .187, 0))
def officechair(k, lift=0., top=1.24, arm=.705):
    """a high-backed swivel chair of black cloth with looped arms (31/12/2015; the parents': 4/7/2014)"""
    C, P_ = 'cl#1f2024', 'pl#151517'; [sweep(k, [(.03 * math.cos(a), .085, .03 * math.sin(a)), (.18 * math.cos(a), .075, .18 * math.sin(a)), (.30 * math.cos(a), .058, .30 * math.sin(a))], [.05, .042, .032], [.036, .030, .024], P_, side=(-math.sin(a), 0, math.cos(a)), c=.004) for a in np.arange(5) * 1.2566]; [k.cyl((.30 * math.cos(a) - .012 * math.sin(a), .026, .30 * math.sin(a) + .012 * math.cos(a)), (.30 * math.cos(a) + .012 * math.sin(a), .026, .30 * math.sin(a) - .012 * math.cos(a)), .026, 'pl#101012', n=14) for a in np.arange(5) * 1.2566]; k.cyl((0, .08, 0), (0, .30, 0), .030, P_, n=14); k.cyl((0, .28, 0), (0, .43 + lift, 0), .018, 'steel', n=12); k.box(-.11, .425 + lift, -.12, .11, .450 + lift, .12, P_, r=.006, lm=0)
    puff(k, -.25, .45 + lift, -.23, .25, .535 + lift, .26, C, .045, .014); y0, y1 = .55 + lift, top; rows, nn = [], []; t = np.linspace(0, 2 * math.pi, 29)[:-1]
    for v in (*np.linspace(0, .76, 10), .82, .87, .91, .945, .97, .988, .997, 1.): y = y0 + (y1 - y0) * v; e = np.clip(min(v, 1 - v) / .09, 0, 1); q = math.sqrt(1 - (1 - e) ** 2); w = (.215 + .022 * math.sin(math.pi * min(v * 1.25, 1))) * (.80 + .20 * math.sqrt(1 - (1 - min(v / .09, 1)) ** 2)) * math.sqrt(max(.0009, 1 - .985 * max(0, (v - .70) / .30) ** 3.0)); d = .045 * (.25 + .75 * q); z = -.265 - .05 * math.sin((v - .12) * 2.6) * v - .055 * v ** 2; c_, s_ = np.cos(t), np.sin(t); rows.append(np.c_[w * np.sign(c_) * np.abs(c_) ** .55, np.full(28, y), z + d * np.sign(s_) * np.abs(s_) ** .8 + .035 * (np.abs(c_) ** 2.5)]); nn.append(np.c_[c_ * .5, np.full(28, (v - .5) * 2 * (1 - q)), s_])
    k.ring(np.array(rows), nrm(np.array(nn)), C, lm=0); sweep(k, [(0, .44 + lift, -.08), (0, .445 + lift, -.20), (0, .52 + lift, -.305), (0, .70 + lift, -.320)], [.07, .07, .06, .06], [.016, .016, .014, .012], P_, side=(1, 0, 0), c=.003)
    for s in (-1, 1): k.tube([(s * .20, .44 + lift, .08), (s * .275, .45 + lift, .09), (s * .292, .52 + lift, .115), (s * .292, arm - .06, .165), (s * .288, arm - .012, .135), (s * .285, arm, .06), (s * .275, arm + .012, -.12), (s * .235, arm + .018, -.235)], .016, P_, n=8); k.tube([(s * .275, arm + .005, -.02), (s * .275, arm + .012, -.12), (s * .270, arm - .05, -.185), (s * .262, .52 + lift, -.165), (s * .23, .445 + lift, -.10)], .014, P_, n=8)
    k.solid((-.28, 0, -.35), (.28, 1.25, .30))
def tubefix(k, L=1.25, lit=True):
    k.box(-L / 2, 0, 0, L / 2, .045, .045, 'white', r=.004, lm=0); k.cyl((-L / 2 + .05, .022, .065), (L / 2 - .05, .022, .065), .014, 'tubew' if lit else 'white', n=10); lit and k.lamp('bulb', 2, (-L / 2 + .05, .022, .065), (L - .10, 0, 0), r=.014)
def closetwall(k, W, H, D_, m='wardw'):
    """the wardrobe that fills the closet passage's end: two broad doors with brass pulls over two drawers, cupboards over them up to the ceiling; its back at z 0, looks to +z"""
    w = W / 2; k.box(-w, 0, 0, w, H, D_ - .022, m, grain='y', lm=40, skip='z'); f = .045; F = D_ - .022
    for q, g in (((-w, 0, F, -w + f, H, D_ + .004), 'y'), ((w - f, 0, F, w, H, D_ + .004), 'y'), ((-w + f, 0, F, w - f, .060, D_ + .004), 'x'), ((-w + f, .300, F, w - f, .335, D_ + .004), 'x'), ((-w + f, 1.905, F, w - f, 1.980, D_ + .004), 'x'), ((-w + f, H - .040, F, w - f, H, D_ + .004), 'x')): k.box(*q, 'cabw', r=.003, grain=g, lm=30)
    with k.at(0, 0, F):
        for s in (-1, 1):
            a, b = sorted((s * .002, s * (w - f - .002))); kdoor(k, a, b, .063, .297, 0, 'plain', 0, m); kdoor(k, a, b, 1.983, H - .043, 0, 'solid', -s, 'cabw', low=2.10); e = .085
            [k.box(*q, 'cabw', r=.004, lm=0, grain=g) for q, g in (((a, .338, 0, a + e, 1.902, .020), 'y'), ((b - e, .338, 0, b, 1.902, .020), 'y'), ((a + e, .338, 0, b - e, .338 + e, .020), 'x'), ((a + e, 1.902 - e, 0, b - e, 1.902, .020), 'x'))]; field(k, rect(a + e, .338 + e, b - e, 1.902 - e), [(0, .014), (.004, .022), (.016, .024), (.024, .006), (.034, .006)], m, lm=40)
            x = s * .066; k.tube([(x, 1.05, .020), (x, 1.06, .044), (x + s * .004, 1.13, .052), (x, 1.20, .044), (x, 1.21, .020)], [.005, .006, .009, .006, .005], 'brass', n=8); k.cyl((x, 1.005, .020), (x, 1.005, .030), .010, 'steel', n=12); k.box(x - .004, .965, .030, x + .004, 1.005, .033, 'steel', lm=0)
    k.solid((-w, 0, 0), (w, 2.4, D_))
def coatstand(k):
    """a steel clothes stand on three castors"""
    for a in np.arange(3) * 2.094 + .5: sweep(k, [(.02 * math.cos(a), .115, .02 * math.sin(a)), (.30 * math.cos(a), .070, .30 * math.sin(a))], [.050, .038], [.030, .022], 'silver', side=(-math.sin(a), 0, math.cos(a)), c=.004); k.cyl((.30 * math.cos(a) - .011, .028, .30 * math.sin(a)), (.30 * math.cos(a) + .011, .028, .30 * math.sin(a)), .028, 'pl#17181a', n=14); k.cyl((.30 * math.cos(a), .03, .30 * math.sin(a)), (.30 * math.cos(a), .07, .30 * math.sin(a)), .008, 'steel', n=8)
    k.cyl((0, .10, 0), (0, 1.55, 0), .013, 'silver', n=12); k.tube([(-.20, 1.50, 0), (-.16, 1.56, 0), (0, 1.585, 0), (.16, 1.56, 0), (.20, 1.50, 0)], .008, 'silver', n=8); k.solid((-.15, 0, -.15), (.15, 1.6, .15))
def duct(k, P, w=.055, d=.028, mat='pl#e6e1dc'):
    """a flat plastic channel along a wall"""
    for a, b in zip(P, P[1:]): beam(k, a, b, w, d, mat, up=(0, 1, 0) if abs(a[1] - b[1]) < .2 else (1, 0, 0), lm=0)
def cornerroom(k, ph):
    """the room with the panelled wall: the seller's altar stood there; later a bed, a desk, a bookcase"""
    x0, z0, x1, z1 = D.CR; m = 'postw'; H = 2.45; C = D.BH
    # the veneered wall between two posts, a beam and a hanging fret; over it the wall goes on
    k.box(x0, 0, z0, .36, H, -3.32, m, r=.005, grain='y', lm=50); [k.box(.357, y, z0 + .002, .364, y + .006, -3.318, 'dark', lm=0) for y in (1.965, 2.070, 2.172)]; k.box(x0, 0, -.62, .36, H, z1, m, r=.005, grain='y', lm=50) if ph == 'trong' else None
    e = -.49 if ph != 'trong' else -.62
    def sheet(za, zb, X, u=(0, 1), v1=1.): k.quad((X, 0, za), (X, 0, zb), (X, 2.24 * v1, zb), (X, 2.24 * v1, za), 'veneer', uv=[[u[0], 0], [u[1], 0], [u[1], v1], [u[0], v1]], lm=60)
    S = [e, -1.135, -1.845, -2.555, -3.32]; [sheet(S[i], S[i + 1], x0 + .015, ((1, .1), (0, 1), (1, 0), (0, 1))[i]) for i in range(4)]; [k.box(x0, 0, z - .0015, x0 + .0165, 2.22, z + .0015, 'dark', lm=0) for z in S[1:4]]
    if ph != 'trong':                                                                # by the door the wall steps forward a hand's breadth, in the same veneer, three grooves round its head
        k.box(x0, 0, e, x0 + .066, H, z1, 'cabw', lm=30, grain='y'); k.quad((x0 + .0665, 0, z1), (x0 + .0665, 0, e), (x0 + .0665, 2.24, e), (x0 + .0665, 2.24, z1), 'veneer', uv=[[.93, 0], [.62, 0], [.62, 1], [.93, 1]], lm=60); k.box(x0 + .060, 2.24, e, x0 + .068, H, z1, m, lm=30, grain='z'); [k.box(x0 + .066, y, e, x0 + .0675, y + .006, z1, 'dark', lm=0) for y in (2.05, 2.13, 2.21)]
    k.box(x0, 2.22, -3.32, .20, H, e, m, r=.005, grain='z', lm=40); y = 2.22
    def fret(z, s):
        for a, b, c, d in ((0, 0, .34, 0), (.34, 0, .34, -.07), (.10, 0, .10, -.42), (.10, -.42, .02, -.42), (.02, -.10, .24, -.10), (.24, -.10, .24, -.20), (.24, -.20, .10, -.20), (.02, -.28, .18, -.28), (.18, -.28, .18, -.36), (.18, -.36, .10, -.36), (.02, -.10, .02, -.50), (.02, -.50, .10, -.50), (.10, -.50, .10, -.42)):
            p, q = (.12, y + b * .88, z + s * a * 1.2), (.12, y + d * .88, z + s * c * 1.2); k.box(.105, min(p[1], q[1]) - .008, min(p[2], q[2]) - .008, .13, max(p[1], q[1]) + .008, max(p[2], q[2]) + .008, 'darkw', lm=0)
    fret(-3.32, 1); fret(e, -1); [k.box(.105, y - .075, z - .008, .13, y, z + .008, 'darkw', lm=0) for z in np.arange(-2.85, e - .5, .22)]; k.box(.105, y - .083, -2.95, .13, y - .067, e - .36, 'darkw', lm=0)
    blind(k, D.WCR, 1, z0, .55 if ph == 'n23' else .29, u0=.045, inside=True) if ph != 'trong' else None
    with k.at((x0 + x1) / 2 + .3, C, -2.0): k.lathe([(.20, 0), (.205, -.03), (.18, -.07), (.10, -.09), (1e-4, -.095)][::-1], 'shadew', 30); k.lamp('bulb', 0, (0, -.16, 0), r=.05)
    k.box(.36, 1.50, -3.615, .372, 1.595, -3.555, 'pl#eeeadc', r=.003, lm=0); k.box(.372, 1.545, -3.600, .3755, 1.580, -3.570, 'pl#dcd8cc', r=.002, lm=0)
    if ph == 'trong': return
    # the air conditioner over the window, its channel along the wall and over the post
    with k.at(1.835, 2.475, z0): aircon(k, .79, 'ece6d6', '7a6340', .32)
    duct(k, [(1.44, 2.572, z0 + .016), (.40, 2.562, z0 + .016), (.33, 2.56, z0 + .06)], .062); duct(k, [(x1 - .01, 2.505, z0 + .016), (.40, 2.492, z0 + .016), (.33, 2.49, z0 + .03)], .066); duct(k, [(.33, 2.49, z0 + .03), (.33, 2.49, -3.30)]); k.tube([(x1 - .02, 2.388, z0 + .005), (.38, 2.384, z0 + .005)], .005, 'pl#d9d0cc', n=5)      # two channels one over the other, a thin pipe under them
    k.box(1.682, 2.227, z0, 1.797, 2.303, z0 + .012, 'pl#eeeadc', r=.003, lm=0); k.box(1.731, 2.255, z0 + .011, 1.747, 2.272, z0 + .016, 'dark', lm=0); k.tube([(1.739, 2.265, z0 + .014), (1.735, 2.38, z0 + .012), (1.728, 2.47, z0 + .014)], .004, 'pl#cfc6c0', n=5); [k.box(.693, y, z0, .813, y + .070, z0 + .010, 'pl#eeeadc', r=.003, lm=0) for y in (.270, .363)]
    if ph == 'n23': k.tube([(.40, 2.395, z0 + .010), (.62, 2.372, z0 + .014), (.86, 2.366, z0 + .014), (1.05, 2.40, z0 + .014), (1.22, 2.445, z0 + .018), (1.50, 2.468, z0 + .036), (1.62, 2.470, z0 + .036)], .0035, 'pl#b58a2c', n=5)
    if ph == 'n23':                                                                  # cleared but for a wardrobe, its end to the door, and a low cupboard of light wood by the dining room's wall
        with k.at(3.265, 0, -2.977, ry=-90): wardrobe(k, 1.22, 2.0, 2, 'wardr', .66)       # a hand's breadth from the wall
        with k.at(-.195, 0, -2.367):
            field(k, rect(x1 - .60, .22, x1 - .06, 1.83), [(0, 0), (0, .010), (.010, .012), (.018, .002), (.03, .002)], 'wardr', lm=50); k.box(x1 - .70, 1.915, -.01, x1, 1.965, .035, 'wardr', r=.014, grain='x', lm=0); k.box(x1 - .72, 1.960, -.01, x1, 2.015, .055, 'wardr', r=.014, grain='x', lm=0); k.box(x1 - .69, 0, -.01, x1, .11, .030, 'wardr', r=.010, grain='x', lm=0)
        k.box(.95, .03, z1 - .225, 2.36, .70, z1 - .012, 'oakl', r=.003, grain='x', lm=40); k.box(.94, .70, z1 - .235, 2.37, .722, z1 - .010, 'oakl', r=.003, grain='x', lm=60); [k.box(p, .06, z1 - .258, q, .712, z1 - .240, 'oakl', r=.002, grain='y', lm=30) for p, q in ((1.655, 2.005), (2.009, 2.365))]; k.solid((.94, 0, z1 - .26), (2.37, .72, z1)); return
    with k.at(.0, 0, -2.52): bed(k, 1.94, 1.54, .42, 'purple', 1.03)
    if ph == 'n16': put(k, lambda: heap(k, .62, .5, .15, 'checkq', 2), .36, .45, -2.86, ry=6)
    else:                                                                             # a thin quilt folded twice, thrown over two pillows against the bed's head, clothes, a black shirt on folded things at the foot
        put(k, lambda: cushion(k, .40, .62, .075, 'bedpr', seed=3), .245, .420, -3.05, rz=-20); put(k, lambda: cushion(k, .36, .58, .032, 'cl#b9b4c2', seed=6), .31, .420, -3.06, rz=-8); put(k, lambda: cushion(k, .42, .44, .020, 'pl#a9d2de', seed=9, flat=.7), .285, .428, -2.95, ry=-5)
        for i, q in enumerate((5, 8)): put(k, lambda: cushion(k, .39 - i * .012, .98 - i * .02, .046, 'yellowq', seed=q, flat=.6, full=8, soft=1.6), .172 - i * .004, .541 + i * .040, -2.79 - i * .012, ry=2 - i * 3, rz=-27.5 - i, rx=-2)
    put(k, lambda: cloth(k, .33, .32, .165, 'cl#2484cc', 5), .125, .430, -2.01, ry=-12); put(k, lambda: cloth(k, .27, .25, .085, 'cl#1c3b2c', 6), .215, .430, -1.92, ry=30); put(k, lambda: cloth(k, .27, .40, .095, 'cl#454d5e', 7), .275, .430, -2.15, ry=14); put(k, lambda: cushion(k, .40, .32, .05, 'cl#7c8482', seed=4), 1.77, .428, -3.15, ry=8); put(k, lambda: cloth(k, .36, .28, .085, 'cl#17181b', 9), 1.76, .468, -3.16, ry=12); k.box(.45, 0, -3.786, .83, .365, -3.63, 'oakl', r=.004, grain='x', lm=30)
    if ph == 'he14': put(k, lambda: cloth(k, .64, .15, .060, 'cl#c6cabf', 34), 2.335, D.WCR[2] + .004, z0 - .045, ry=-2)      # something thin and pale crumpled on the window's sill (4/7/2014)
    # the desk on the hall's side, the laptop left open
    a, b, c, d, h = .74, 2.02, -1.05, -.30, .765; w_ = 'deskw'; k.box(a, h - .035, c, b, h, d, w_, r=.012, grain='x', lm=60); k.box(b - .04, 0, c + .04, b - .015, h - .035, d, w_, grain='y', lm=40); k.box(a + .015, 0, c + .04, a + .42, h - .035, d, w_, grain='y', lm=40); k.box(a + .42, h - .35, d - .03, b - .04, h - .035, d - .01, w_, grain='x', lm=30)
    with k.at(0, 0, c + .04, ry=180): [kdoor(k, -a - .415, -a - .02, .06 + i * .22, .27 + i * .22, 0, 'solid', 0, w_) for i in range(3)]
    k.solid((a, 0, c), (b, h, d))
    with k.at(1.685, h, -.805, ry=178, s=.92): laptop(k)
    with k.at(1.93, h, -.862, ry=15):                                                 # a school notebook: pale blue, darker along its back, a white label, a handful of stars
        k.box(-.0775, 0, -.11, .0775, .007, .11, 'pa#93b4e2', r=.0015, lm=0); k.box(.060, .0071, -.11, .0778, .0076, .11, 'pa#2f58ac', lm=0); k.box(-.0775, .0071, -.110, .060, .0074, -.078, 'pa#2f58ac', lm=0); k.box(-.060, .0075, -.104, -.004, .0079, -.086, 'pa#eef2f6', lm=0); [k.box(-.0775 + i * .0137, .0071, .072 + .010 * math.sin(i * .35), -.0775 + (i + 1) * .0137, .0074, .083 + .010 * math.sin(i * .35), 'pa#3c66b8', lm=0) for i in range(10)]
        [put(k, lambda: k.disc(.0085 + .003 * (i % 3), .0, 'pa#dfe9f6', 5, lm=0), -.034 + .017 * (i % 5) + .006 * (i // 5 % 2), .0076 + i * .00004, -.048 + .021 * (i // 5), ry=i * 40) for i in range(20)]
    put(k, lambda: mouse(k), 1.42, h, -.92, ry=-20); put(k, lambda: (k.box(-.030, 0, -.058, .030, .010, .058, 'gl#17181a', r=.004, lm=0), k.box(-.0305, .003, -.0585, .0305, .007, .0585, 'silver', r=.003, lm=0)), 1.375, h, -1.0, ry=52)
    for x in (.94, 1.86):
        if ph != 'moi': k.box(x - .045, h, -.42, x + .045, h + .20, -.32, 'gl#141417', r=.006, lm=0); put(k, lambda: k.lathe([(.032, 0), (.034, .002), (.012, .004), (1e-4, .006)], 'mt#2a2a2e', 18), x, h + .07, -.421, rx=-90)
    with k.at(1.564, 0, -1.206, ry=-4.4, s=.915): slatchair(k)
    if ph == 'n16': put(k, lambda: heap(k, .40, .10, .34, 'cl#17181b', 8), 1.48, .66, -1.58)
    with k.at(.30, 0, z1, ry=180): bookcase(k, .82, 1.95, fill=5)
    with k.at(2.745, 0, -2.11, ry=80):                                                # a tall air cooler: a cream body, its white top with the buttons, on the bed's side a ribbed tank of water with a black cap
        k.extrude([(-.13, -.11), (.13, -.11), (.14, .06), (.10, .13), (-.10, .13), (-.14, .06)], .03, .825, 'pl#dcd2a8', lm=30, bottom=True); k.extrude([(-.125, -.10), (.125, -.10), (.13, .05), (.09, .12), (-.09, .12), (-.13, .05)], 0, .03, 'pl#8e8a7c', lm=0); k.extrude([(-.13, -.11), (.13, -.11), (.14, .06), (.10, .13), (-.10, .13), (-.14, .06)], .825, .860, 'pl#efefec', lm=0); [put(k, lambda: k.disc(.008, 0, 'pl#3b3f46', 10, lm=0), x, .8606, z) for x in (-.05, 0, .05) for z in (-.02, .04)]
        [k.box(-.09, .12 + i * .026, .128, .09, .128 + i * .026, .134, 'pl#b3a983', lm=0) for i in range(24)]; [k.cyl((-.03, .06 + i * .024, -.150), (-.03, .076 + i * .024, -.150), .037, 'pl#dfd7b2', n=14) for i in range(30)]; k.cyl((-.03, .04, -.150), (-.03, .79, -.150), .032, 'pl#cdc39a', n=12); k.cyl((-.03, .785, -.150), (-.03, .855, -.150), .036, 'gl#141416', n=18); k.solid((-.14, 0, -.19), (.14, .9, .14))
    # a low clothes rail of chrome tubes with balls at its ends, something pink on it
    for x in (2.53, 2.86): k.cyl((x, .02, -2.72), (x, .80, -2.72), .013, 'chrome', n=12); k.ball(x, .822, -2.72, .024, 'chrome', 14, 9); k.tube([(x, .03, -2.90), (x, .05, -2.80), (x, .05, -2.64), (x, .03, -2.56)], .010, 'chrome', n=8)
    k.tube([(2.53, .76, -2.72), (2.62, .775, -2.72), (2.77, .775, -2.72), (2.86, .76, -2.72)], .010, 'chrome', n=8); k.cyl((2.53, .30, -2.72), (2.86, .30, -2.72), .009, 'chrome', n=8); put(k, lambda: folds(k, .22, .50, 'cl#c84a8a', n=4, d=.05, seed=3), 2.71, .275, -2.705)
    with k.at(x1, 0, -3.12, ry=-90): wardrobe(k, 1.16, 1.98, 2, 'altarw', .56)
def pianoroom(k, ph):
    """the second room: the piano under its fringed cover, a bed, a wardrobe"""
    x0, z0, x1, z1 = D.SR; H = D.BH
    with k.at((x0 + x1) / 2, H, -2.0): k.lathe([(.20, 0), (.205, -.03), (.18, -.07), (.10, -.09), (1e-4, -.095)][::-1], 'shadew', 30); k.lamp('bulb', 0, (0, -.16, 0), r=.05)
    if ph == 'trong': return
    blind(k, D.WSR, 1, z0, .34, u0=.045, inside=True)
    with k.at(5.39, 2.720, z0): aircon(k, .80, 'ece6d6', '7a6340', .31)
    duct(k, [(x0 + .01, 2.655, z0 + .016), (5.0, 2.800, z0 + .016)], .070); k.tube([(5.700, 2.735, z0 + .05), (5.722, 2.67, z0 + .03), (5.700, 2.61, z0 + .018), (5.648, 2.566, z0 + .010)], .005, 'pl#2f2c2b', n=6); k.box(5.530, 2.508, z0, 5.646, 2.575, z0 + .010, 'pl#dcd2ce', r=.003, lm=0); k.box(4.087, .335, z0, 4.203, .405, z0 + .010, 'pl#eeeadc', r=.003, lm=0)
    if ph == 'n23':                                                                  # empty but for a bundle of bedding in plastic under a folded mat
        for x, z, w, d, h, c, q in ((6.80, -3.28, .60, .62, .66, 'pl#c3bcb2', 27), (6.74, -2.72, .66, .66, .70, 'pl#cfcac2', 28), (6.62, -3.06, .40, .36, .30, 'pl#c9c3ba', 33), (6.58, -2.50, .34, .30, .20, 'pl#d2cdc6', 34)): put(k, lambda: heap(k, w, d, h, c, q), x, 0, z)
        for x, y, z, w, d, h, c, q, r in ((6.60, .20, -3.40, .30, .46, .40, 'cl#a8683a', 31, 0), (6.66, .34, -3.12, .28, .34, .34, 'cl#cfa75a', 32, 20), (6.60, .22, -2.70, .26, .40, .40, 'cl#d3b7a0', 35, 10), (6.88, .10, -2.46, .30, .34, .62, 'cl#8a1a28', 36, 0), (6.76, .46, -3.50, .34, .24, .24, 'cl#8a1a28', 37, 30)): put(k, lambda: heap(k, w, d, h, c, q), x, y, z, ry=r)
        def mat(e, d0):                                                              # the mat folded in two over them, its back edge against the wall
            def S(u, v): s = 1 - u; return np.array([6.60 + .50 * s + e * .03 + .03 * np.sin(v * 7 + e), .665 + .235 * s ** .8 + d0 + .055 * (1 - v) * (1 - s) + .018 * np.sin(v * 11 + e * 2) * u, -3.40 + .03 * e + v * (.93 - .05 * e) + .06 * u * (v - .5)])
            k.sheet(S, 16, 22, 'cl#b7b17f', lm=30, two=True)
        mat(0, 0); mat(1, .028); k.tube([(6.60 + .012, .70 + .03 * math.sin(q * 5), -3.40 + q * .92) for q in np.linspace(0, 1, 9)], .014, 'cl#aca674', n=6)
        k.solid((6.45, 0, -3.70), (7.13, .90, -2.30))
        return
    with k.at(x0 + .06, 0, -2.295, ry=90): piano(k)                                  # its own x runs toward the window, its front to the room
    with k.at(4.515, 0, -2.965, ry=83): pianostool(k)
    with k.at(x0, 0, -1.79, ry=90): bookcase(k, .895, 2.03, 'bookw', .40, 7)
    with k.at(5.72, 0, -1.69, ry=90): bed(k, 2.02, 1.54, .45, 'lilacs', .98)
    [put(k, lambda: cushion(k, .56, .38, .13, c, seed=q), x, .46, -2.07, ry=r) for q, (x, c, r) in enumerate(((5.36, 'cl#b79cc4', 4), (6.08, 'cl#dfe4e6', -5)))]
    with k.at(6.06, .48, -3.12, ry=8): heap(k, .55, .5, .12, 'quilt', 3)
    # the music stand by the window
    with k.at(4.61, 0, -3.46, ry=6):
        P_ = 'mt#1a1a1c'; [k.tube([(0, .30, 0), (.20 * math.cos(q), 0, .20 * math.sin(q))], .006, P_, n=6) for q in np.arange(3) * 2.094 + .4]; k.cyl((0, .22, 0), (0, .60, 0), .009, P_, n=8); k.cyl((0, .58, 0), (0, .88, 0), .0065, P_, n=8); k.ball(0, .60, 0, .013, P_, 8, 6); Q = [(-.20, .865, .03), (.20, .865, .03), (.18, 1.06, -.035), (-.18, 1.06, -.035)]; k.tube(Q, .0042, P_, n=5, closed=True); [k.tube([(0, 1.075, -.04), q_], .0035, P_, n=5) for q_ in Q[:2]]; k.box(-.20, .855, .03, .20, .868, .062, P_, r=.002, lm=0); k.box(-.012, .84, -.03, .012, 1.075, .006, P_, r=.004, lm=0); k.ball(0, 1.082, -.02, .012, P_, 8, 6)
    # a soft black case leaning in the corner behind the stool
    with k.at(4.33, 0, -3.66, rx=-6): k.extrude([(-.12, -.05), (.12, -.05), (.13, .0), (.12, .05), (-.12, .05), (-.13, .0)], 0, .55, 'cl#15161a', lm=0); put(k, lambda: k.lathe([(.125, 0), (.118, .09), (.085, .17), (.050, .22), (1e-4, .24)], 'cl#15161a', 16), 0, .55, 0, s=(1, 1, .42)); k.tube([(-.05, .60, .052), (-.02, .45, .062), (-.05, .25, .056)], .004, 'pl#2a2b30', n=5)
def piano(k):
    """the black upright that came along from the older home, under a red cover with a gold fringe (19/7/2014)"""
    b = 'gl#0a0a0c'; w = 1.485; K = 1.225; e = (w - K) / 2; T = 1.295; yk = .735
    k.box(0, .12, .0, w, .66, .34, b, r=.004, lm=30); k.box(.03, .05, .04, w - .03, .13, .32, b, lm=0); k.box(-.004, 0, .0, .05, .07, .58, b, r=.006); k.box(w - .05, 0, .0, w + .004, .07, .58, b, r=.006); k.box(0, .66, .0, w, T - .028, .32, b, r=.004, lm=30); k.box(-.012, T - .028, -.01, w + .012, T, .345, b, r=.008)
    for s in (0, 1):                                                                  # the cheeks at the keys' ends, curved down to the front, each on its leg
        x = s * (w - .05); o = [(.28, yk - .115), (.58, yk - .115), (.585, yk - .020), (.560, yk + .012), (.500, yk + .040), (.430, yk + .085), (.370, yk + .150), (.330, yk + .215), (.28, yk + .235)]
        with k.at(x + .05, 0, 0, ry=-90): sawn(k, [[(z, y) for z, y in o]], 0, .05, b)
        k.box(x + .004, .07, .50, x + .046, yk - .115, .545, b, r=.006, lm=0); a, c = sorted((x + (.05 if s == 0 else 0), e if s == 0 else w - e)); k.box(a, yk - .04, .40, c, yk + .012, .575, b, r=.005, lm=0)
    k.box(.05, yk - .090, .30, w - .05, yk - .022, .585, b, r=.006, lm=20); q = K / 52
    for i in range(52): k.box(e + i * q + .0006, yk - .020, .42, e + (i + 1) * q - .0006, yk, .572, 'gl#f0eee4', skip='yz', lm=0)
    for i in range(51):
        if (i + 5) % 7 in (0, 1, 3, 4, 5): k.box(e + (i + .70) * q, yk, .42, e + (i + 1.30) * q, yk + .012, .518, 'gl#0c0c0e', skip='yz', lm=0)
    k.box(.05, yk - .02, .32, w - .05, yk + .018, .415, b, r=.004, lm=0); beam(k, (.05, yk + .034, .398), (w - .05, yk + .034, .398), .020, .008, 'brass', lm=0)          # the lid thrown open: a brass strip along its foot, a narrow lip on it
    k.quad((.05, yk + .030, .400), (w - .05, yk + .030, .400), (w - .05, yk + .215, .338), (.05, yk + .215, .338), b, lm=40); k.box(.40, yk + .105, .366, w - .40, yk + .160, .388, b, r=.006, lm=0); k.box(.05, yk + .215, .315, w - .05, yk + .230, .352, b, r=.004, lm=0)
    [k.box(w / 2 + x - .055, .045, .28, w / 2 + x - .020, .060, .395, 'brass', r=.006, lm=0) for x in (-.115, 0, .115)]
    # the cover: its edge hangs in swags between points .28 apart, braid along it, a fringe of twisted cords; its ends hang over the piano's sides
    top = T + .003; W_ = w + .034; cu = .11; un = .284; dr = lambda q: .106 + .062 * np.sqrt(np.clip(1 - (2 * (((q - cu) / un) % 1) - 1) ** 2, 0, 1)); S = np.array(sorted({*np.linspace(0, W_, 90), *(cu + un * i + e_ for i in range(-1, 6) for e_ in (-.012, -.003, 0, .003, .012) if 0 <= cu + un * i + e_ <= W_)})); X = lambda q: -.017 + q
    k.sheet(lambda u, v: np.array([-.017 + u * W_, top + .003 * np.sin(u * 14) * np.sin(v * 7), .362 - v * .372]), 24, 7, 'pianoc', lm=60); q, v = np.meshgrid(S, np.linspace(0, 1, 8)); wav = lambda q, v: .366 + .010 * np.sin(q * 33 + 1) * (1 - v) + .004 * (1 - v); k.net(np.stack([X(q), top - (1 - v) * dr(q), wav(q, v)], 2), 'pianoc', lm=70, uv=np.stack([q, .37 + (1 - v) * dr(q)], 2)); v = np.linspace(0, 1, 3); q, v = np.meshgrid(S, v); k.net(np.stack([X(q), top - dr(q) + .016 * v - .004, wav(q, 0) + .003], 2), 'cl#cbb67c', lm=0)
    r_ = R(3); [k.box(X(q) - .0022, top - dr(q) - .062 - f, .369 + .010 * math.sin(q * 33 + 1) + g, X(q) + .0022, top - dr(q), .374 + .010 * math.sin(q * 33 + 1) + g, 'cl#' + ('cdb888', 'c2aa74', 'd8c698')[i % 3], lm=0, skip='xXzY') for i, (q, f, g) in enumerate(zip(np.linspace(.002, W_ - .002, 250), r_.uniform(0, .010, 250), r_.uniform(-.003, .003, 250)))]
    for X_, d in ((-.020, 1), (w + .020, -1)):
        k.sheet(lambda u, v: np.array([X_ - d * .006 * np.sin(u * 9) * (1 - v), top - (1 - v) * (.165 + .03 * np.sin(u * 5 + 1)), (.0 + u * .372) if d > 0 else (.372 - u * .372)]), 14, 6, 'pianoc', lm=50, two=True); [k.box(X_ - .003, top - (.165 + .03 * math.sin((i / 60 if d > 0 else 1 - i / 60) * 5 + 1)) - .062, .003 + i * .0061, X_ + .003, top - .160, .0072 + i * .0061, 'cl#' + ('cdb888', 'c2aa74', 'd8c698')[i % 3], lm=0, skip='yY') for i in range(60)]
    # on it: a basket of pierced plastic full of odds and ends, a violin's bow laid over it, roses in a glass bowl, a plush bear, a red cloth, a little figure in a knitted hat, a photograph's frame with two ducks
    with k.at(.285, top + .003, .17, ry=3): crate(k, .35, .21, .085, 'b4cc3a'); put(k, lambda: cloth(k, .16, .12, .05, 'pl#1c2024', 12), -.09, .008, .0); k.tube([(-.10, .07, .04), (-.02, .095, .02), (.05, .075, -.03), (.10, .02, -.02)], .004, 'pl#1a1a1c', n=6); k.box(-.15, .070, -.08, .02, .088, .03, 'pl#c9c0a4', r=.003, lm=0); k.tube([(-.16, .100, .06), (.10, .092, .035), (.40, .088, .0), (.56, .084, -.02)], .0042, 'mt#4a2418', n=6)
    put(k, lambda: cloth(k, .20, .22, .055, 'cl#27364c', 14), .03, top + .001, .16)
    with k.at(.545, top + .002, .17): k.lathe([(.03, 0), (.062, .02), (.068, .055), (.058, .09), (.046, .105), (.049, .11)], 'cup', 24); flowers(k, ['a81a4a', 'b01c50', 'e87a98'], n=3, h=.060, sp=.080, y=.085, seed=6, r=.029, leaf='3f6a30')
    with k.at(.665, top, .13, ry=12): m = 'cl#a9916c'; k.ball(0, .052, 0, .057, m, 16, 11, sy=.95); k.ball(0, .124, .006, .042, m, 14, 10); [k.ball(s_ * .030, .156, .002, .014, m, 8, 6) for s_ in (-1, 1)]; k.ball(0, .114, .042, .017, 'cl#c9b48e', 10, 7); [k.ball(s_ * .045, .030, .038, .022, m, 9, 6) for s_ in (-1, 1)]
    put(k, lambda: cloth(k, .40, .21, .105, 'cl#a3141f', 6), .90, top + .001, .19, ry=6)
    with k.at(.985, top + .085, .20): k.lathe([(.024, -.02), (.030, .0), (.026, .024), (.012, .034)], 'cl#b02028', 16); k.ball(0, .054, 0, .026, 'cl#e2b49a', 16, 10); k.lathe([(.029, .060), (.028, .078), (.017, .094), (1e-4, .100)], 'cl#6a3a30', 16); k.ball(0, .106, 0, .010, 'cl#c8902e', 10, 6)
    with k.at(1.235, top + .002, .13, rx=-12): k.box(-.135, 0, -.006, .135, .205, .006, 'pl#d5e6da', r=.003, lm=0); k.box(-.080, .080, .006, .070, .185, .007, 'pa#8a7f86', lm=0); k.box(-.080, .015, .006, .080, .070, .0065, 'pa#6fa0b8', lm=0); [(k.ball(x, .030, .024, .022, 'pl#e0c23a', 10, 7), k.ball(x, .058, .024, .014, 'pl#e0c23a', 10, 7)) for x in (-.060, .100)]; [k.ball(.115, .08 + i * .026, .004, .011, 'pl#5fae55', 7, 5) for i in range(5)]
    k.box(1.395, top, .03, 1.415, top + .16, .12, 'gl#141416', r=.008, lm=0); k.solid((0, 0, 0), (w, 1.3, .58))
def crate(k, w, d, h, c):
    """an oblong basket of pierced plastic, a little wider above"""
    m = 'pl#' + c; q = .90; k.box(-w / 2 * q, 0, -d / 2 * q, w / 2 * q, .004, d / 2 * q, m, lm=0)
    for a, b, r_ in ((w, d, 0), (w, d, 180), (d, w, 90), (d, w, 270)):
        with k.at(0, 0, 0, ry=r_):
            n = max(6, int(a / .0135)); P = lambda t, y: (t * a / 2 * (q + (1 - q) * y / h), y, b / 2 * (q + (1 - q) * y / h)); [beam(k, P(t, .002), P(t, h - .012), .0052, .0024, m, up=(0, 0, 1), lm=0) for t in np.linspace(-1, 1, n)[(0 if a == w else 1):(None if a == w else -1)]]; [beam(k, P(-1, y), P(1, y), .0024, .0052, m, lm=0) for y in np.linspace(.012, h - .026, 4)]; beam(k, P(-1, h - .009), P(1, h - .009), .004, .020, m, lm=0); beam(k, P(-1, h), P(1, h), .012, .005, m, lm=0)
def pianostool(k):
    b = 'gl#0c0c0e'; W, Dp, H = .57, .34, .54
    for x in (-1, 1):
        for z in (-1, 1): beam(k, (x * (W / 2 - .04), H - .12, z * (Dp / 2 - .04)), (x * (W / 2 - .03), 0, z * (Dp / 2 - .03)), .036, .036, b, up=(0, 0, 1), r=.004)
    k.box(-W / 2 + .01, H - .13, -Dp / 2 + .01, W / 2 - .01, H - .07, Dp / 2 - .01, b, r=.004); tuft(k, -W / 2, -Dp / 2, W / 2, Dp / 2, H - .072, H - .020, 'leather#454547', [-.14, 0, .14], [0], r=.022, puff=.002, deep=.0010, seed=41, lm=50); k.solid((-W / 2, 0, -Dp / 2), (W / 2, H, Dp / 2))
def pull(k, x, y, z, up=False, L=.105):
    """a flat silver bow handle, standing or lying"""
    P = [(-L / 2, 0, 0), (-L / 2 + .008, 0, .020), (-L / 2 + .024, 0, .026), (L / 2 - .024, 0, .026), (L / 2 - .008, 0, .020), (L / 2, 0, 0)]; sweep(k, [(x, y + p[0], z + p[2]) if up else (x + p[0], y, z + p[2]) for p in P], .015, .005, 'silver', side=(1, 0, 0) if up else (0, 1, 0), c=.0015, lm=0)
def deskfront(k, x0, x1, y0, y1, z, hand, m='deskr', p='deskp'):
    """a front of the parents' desk at z: a cupboard's door (hand -1, 1: the side its handle stands on), a plain field in a frame, or a drawer (0): a raised lighter panel under a rail that carries the handle (4/7/2014, 12/2/2023)"""
    g = .0025; x0 += g; x1 -= g; t = .018; b = lambda *q, **o: k.box(*q, m, r=.003, lm=20, **o)
    if hand == 0:
        f, u = .030, .050; b(x0, y0, z, x1, y1, z + t * .55, grain='x'); b(x0, y1 - u + .012, z, x1, y1, z + t, grain='x'); field(k, rect(x0 + f, y0 + .012, x1 - f, y1 - u), [(0, z + t * .55), (.002, z + t * .9), (.016, z + t * 1.25), (.020, z + t * 1.25)], p, lm=0); pull(k, (x0 + x1) / 2, y1 - .022, z + t)
    else:
        f = .052; b(x0, y0, z, x0 + f, y1, z + t, grain='y'); b(x1 - f, y0, z, x1, y1, z + t, grain='y'); b(x0 + f, y0, z, x1 - f, y0 + f, z + t, grain='x'); b(x0 + f, y1 - f, z, x1 - f, y1, z + t, grain='x'); k.box(x0 + f, y0 + f, z, x1 - f, y1 - f, z + .008, m, skip='z', lm=30, grain='y')
        for a, c, y_, w in ((x0 + f, x1 - f, y0 + f, .010), (x0 + f, x1 - f, y1 - f - .010, .010)): k.box(a, y_, z + .008, c, y_ + w, z + .016, m, lm=0, r=.003)
        pull(k, x1 - f * .5 if hand > 0 else x0 + f * .5, y1 - .085, z + t, up=True)
def deskclock(k):
    """a small round clock, white strokes on a dark face"""
    c = .066
    with k.at(0, c, 0, rx=90 - 8): k.lathe([(1e-4, -.016), (.050, -.016), (.060, -.006), (.062, .008), (.056, .012), (.054, .009), (1e-4, .009)], 'gl#1b1d20', 30); [put(k, lambda: k.box(-.0016, .0092, .040, .0016, .0098, .050, 'white', lm=0), 0, 0, 0, ry=a) for a in range(0, 360, 30)]; [put(k, lambda: k.box(-.0014, .0098, -.004, .0014, .0104, l, 'white', lm=0), 0, 0, 0, ry=a) for a, l in ((200, .026), (318, .038))]
    [k.box(s * .034 - .006, 0, -.012, s * .034 + .006, .014, .014, 'gl#1b1d20', r=.003, lm=0) for s in (-1, 1)]
def standcal(k):
    """a desk calendar standing like a tent: a flower picture on a white sheet"""
    w, h = .125, .20
    for s in (1, -1):
        with k.at(0, .004, s * .045, rx=-14 * s): k.box(-w, 0, -.0012, w, h, .0012, 'pa#eceeec', lm=0); s > 0 and (k.box(-w, .0, .0012, w, .022, .0018, 'pl#9b3a2c', lm=0), [put(k, lambda: k.ball(0, 0, 0, r_, c_, 10, 6), x, y, .0008, s=(1, 1, .04)) for x, y, r_, c_ in ((.0, .075, .034, 'pl#8a5a22'), (-.012, .100, .022, 'pl#c99a34'), (.014, .098, .020, 'pl#d8b04a'), (.004, .050, .018, 'pl#5e4020'))], k.box(-.095, .150, .0012, -.045, .168, .0016, 'pl#4a5a6c', lm=0), k.box(-.01, .172, .0012, .10, .176, .0016, 'pl#8c9298', lm=0))
    k.cyl((-w + .02, h * .985, 0), (w - .02, h * .985, 0), .004, 'steel', n=6)
def spectacles(k):
    """a pair of glasses lying open"""
    for s in (-1, 1): a = np.linspace(0, 2 * math.pi, 15)[:-1]; k.tube([(s * .032 + .024 * math.cos(t), .016 + .014 * math.sin(t), .004 * math.cos(t) * s) for t in a], .0014, 'gl#1c1c1e', n=5, closed=True); k.tube([(s * .056, .020, 0), (s * .060, .014, -.05), (s * .052, .003, -.120)], .0013, 'gl#1c1c1e', n=5)
    k.tube([(-.008, .020, .002), (0, .023, .004), (.008, .020, .002)], .0013, 'gl#1c1c1e', n=5)
def mouse(k):
    put(k, lambda: k.ball(0, 0, 0, 1, 'gl#16171a', 16, 10), 0, .010, 0, s=(.030, .024, .052)); k.box(-.0035, .030, -.040, .0035, .0365, -.022, 'pl#3a3c40', r=.002, lm=0)
def alcove(k, ph):
    """the built-in surround of the parents' bed (film of 12/2/2023; 4/7/2014): a deep crown on which light is hidden, a column at each side with a corner niche of glass shelves over a cupboard, between them planks with a bar, a rail and the bed's head"""
    m = 'alcove'; x0, z0, z1 = D.PR[0], D.PR[1], D.PR[3]; X = .565; T = 2.50; a, b = 9.74, 11.86; N = .16; y0, y1 = 1.175, 2.205; o = lambda *q, **p: k.box(*q, m, **{**dict(r=.002, lm=0), **p})
    o(x0, 0, a, x0 + .03, 2.62, b, grain='y', lm=50, skip='xyY'); [k.box(x0 + .0295, y, z - .0013, x0 + .0306, v, z + .0013, 'dark', lm=0) for z in np.arange(a + .285, b - .1, .285) for y, v in ((1.16, 2.255), (2.30, 2.60))]
    o(x0 + .03, 2.255, a, x0 + .054, 2.300, b, r=.007, grain='z'); o(x0 + .03, 1.055, a, x0 + .056, 1.155, b, r=.006, grain='z', lm=30)
    for zi, zo, s in ((b, z1, 1), (a, 9.195, -1)):
        w = lambda x, y, z, X_, Y, Z, **p: o(x, y, min(z, Z), X_, Y, max(z, Z), **p); n = zi + s * N; e = .018
        w(X - e, 0, n, X, T, zo, grain='y', lm=40); w(X - e, 0, zi, X, y0, n, grain='y', lm=40); w(X - e, y1, zi, X, T, n, grain='y', lm=40)                                   # the front
        w(x0 + .03, 0, zi, .20, T, zi + s * e, grain='y', lm=40); w(.20, 0, zi, X - e, y0, zi + s * e, grain='y', lm=40); w(.20, y1, zi, X - e, T, zi + s * e, grain='y', lm=40)   # the side towards the bed
        w(.182, y0, zi + s * e, .20, y1, n, grain='y', lm=30); w(.20, y0, n, X - e, y1, n + s * e, grain='y', lm=30); w(.182, y0 - e, zi, X, y0, n, grain='x', lm=30); w(.182, y1, zi + s * e, X - e, y1 + e, n, lm=20)          # the niche
        for y in (1.515, 1.852):
            w_ = sorted((zi + s * .004, n)); k.box(.202, y, w_[0], X - .006, y + .006, w_[1], 'greenedge', lm=0, r=.001); [k.cyl((x, y - .006, z), (x, y + .001, z), .006, 'steel', n=8) for x, z in ((X - .02, n - s * .008), (.25, n - s * .008), (.208, zi + s * .03))]
    k.cyl((.072, 1.975, b), (.072, 1.975, b - .010), .014, 'white', n=14)
    # the crown: a board with a moulded top standing on the columns, closed behind; the tube on it lights the ceiling
    o(.485, T, 9.195, .510, 2.600, z1, grain='z', lm=40); o(.470, 2.590, 9.195, .532, 2.622, z1, r=.008, grain='z'); o(x0, 2.602, 9.195, .485, 2.618, z1, grain='z', lm=40); [o(x0, T - .01, q, .50, 2.602, q + .02) for q in (9.195,)]
    k.lamp('covep', 2, (.12, 2.632, 9.5), (0, 0, z1 - 9.7), r=.012)                         # (far enough back that no wall sees it: on 4/7/2014 the wall over the desk is lit evenly)
    k.solid((x0, 0, b), (X, 2.4, z1)); k.solid((x0, 0, z0), (X, 2.4, a))
def parents(k, ph):
    x0, z0, x1, z1 = D.PR; m = 'bookw'; w_ = 'deskr'; bare = ph == 'n23'
    # the hidden light along the raised ceiling's edge, spots, the tube over the window (it no longer burnt in 2023)
    k.lamp('covep', 2, (D.PLOW + .085, D.H + .045, 9.0), (0, 0, z1 - 9.05), r=.012)
    k.box(D.PLOW, D.H + .001, z0, D.PLOW + .015, D.H + .062, z1, 'ceilw', lm=30); [put(k, lambda: (k.cyl((0, 0, 0), (0, -.006, 0), .05, 'white', n=18), k.disc(.036, -.0065, 'lgrey', 16, up=False)), x, y, z) for x, y, z in [(x, D.H2, z) for x in (.94, 2.0, 3.05) for z in (9.11, 11.77)] + [(4.90, D.H, z) for z in (9.86, 10.72, 11.58)]]
    with k.at(2.19, 2.447, z1, ry=180): tubefix(k, 1.22, False)
    alcove(k, ph)
    if bare: duct(k, [(x0 + .036, 2.435, 11.03), (x0 + .036, 2.552, 11.035), (x0 + .036, 2.550, 10.2)], .016, .012, 'pl#e6e4e0')
    if ph == 'trong': return
    blind(k, D.WPR, -1, z1, .64 if ph == 'he14' else .47, u0=.06, inside=True) if not bare else None
    with (k.at(-.09, 0, 10.855, ry=1.9) if bare else k.at(-.09, 0, 10.69)): bed(k, 2.22, 1.79, .445, 'mattr' if bare else 'grids', 1.03, style='lines')
    if not bare:
        with k.at(1.42, .588, 10.62, ry=20): bolster(k, -.40, .40, oval(-.112, .112, -.100, .100, 20, 2.2), 'grids', r=.05, seed=5, wob=.004, crease=.006)
        [put(k, lambda: pillow(k, .42, .62, .13, 'cl#b9c2c4'), .34, .47, z) for z in (10.27, 11.09)]
    # the wardrobe, from the bed's surround to its rounded end shelves
    with k.at(1.808, 0, z0, ry=0): wardrobe(k, 2.484, 1.97, 5, m, .68)
    qr = lambda r0, r1, n=11: [(3.05, z0)] + [(3.05 + r0 * math.sin(a), z0 + r1 * math.cos(a)) for a in np.linspace(0, math.pi / 2, n)]; k.extrude(qr(.255, .71), 1.91, 1.97, m, lm=30, bottom=True, smooth=False); k.extrude(qr(.27, .70), 0, .10, m, lm=30)
    for y in (.44, .81, 1.18, 1.55): k.extrude(qr(.235, .655), y, y + .022, m, lm=0, bottom=True)
    k.box(3.05, .02, z0, 3.28, 1.93, z0 + .015, m, grain='y', lm=30)
    # the desk along the closet's wall: a cupboard, an open shelf over two drawers, another cupboard, then room for the knees
    X = 4.735; h = .757; q = 5.315 - X
    with k.at(X, 0, 0, ry=-90):                                                       # its x runs along z
        a, c1, c2, c3, b = 10.01, 10.455, 11.215, 11.64, 12.385; k.box(a, h - .030, -q, b, h, .022, w_, r=.007, grain='x', lm=60); k.box(a + .012, .0, -q, a + .034, h - .03, 0, w_, r=.003, grain='y', lm=50); k.box(a + .034, .07, -q, c3, .09, -.02, w_, lm=0); [k.box(x, .07, -q, x + .02, h - .03, -.004, w_, lm=20, grain='y') for x in (c1 - .02, c2, c3 - .02)]; k.box(a + .034, .0, -q + .05, c3 - .02, .075, -.004, w_, lm=20, grain='x'); k.box(a + .034, .07, -q, c3, h - .03, -q + .012, w_, lm=20); k.box(c1, .505, -q, c2, .523, -.01, w_, lm=30, grain='x'); k.box(b - .028, 0, -q, b, h - .03, 0, w_, grain='y', lm=30); k.box(c3, h - .11, -q, b - .028, h - .03, -q + .02, w_, lm=0)
        deskfront(k, a + .034, c1 - .004, .080, h - .035, -.018, 1); [deskfront(k, c1, c2, .085 + i * .210, .290 + i * .210, -.018 + (.022 if bare and i == 0 else 0), 0) for i in range(2)]; deskfront(k, c2 + .004, c3, .080, h - .035, -.018, -1); [k.box(a + .0112, .02, -q + q * i / 4 - .0010, a + .0122, h - .035, -q + q * i / 4 + .0010, 'dark', lm=0) for i in range(1, 4)]
        k.solid((a, 0, -q), (b, h, .02))
        if not bare:                                                                  # (each thing where its rays from the two pictures meet the board)
            top = lambda x, z: (z, h, -(x - X)); g = lambda f, x, z, **o: put(k, f, *top(x, z), **o)
            g(lambda: bottle(k, .165, .028, 'b8d0dc', 'c9d6de', mat='cup'), 5.14, 10.19); g(lambda: k.lathe([(.030, 0), (.032, .004), (.036, .095), (.034, .095), (.029, .006), (1e-4, .006)], 'cup', 18), 5.18, 10.28); g(lambda: k.lathe([(.013, 0), (.014, .004), (.014, .075), (.011, .080), (1e-4, .080)], 'gl#121214', 14), 5.21, 10.36); g(lambda: k.box(-.075, 0, -.02, .075, .012, .02, 'pl#e8e6e0', r=.004, lm=0), 4.93, 10.27, ry=-14); g(lambda: spectacles(k), 5.06, 10.43, ry=15)
            g(lambda: deskclock(k), 5.27, 10.93, ry=8); g(lambda: standcal(k), 5.27, 11.17, ry=18); g(lambda: k.lathe([(.028, 0), (.030, .004), (.032, .10), (.030, .10), (.027, .006), (1e-4, .006)], 'cup', 18), 5.14, 11.16); [g(lambda: k.box(-.072, 0, -.018, .072, .020, .018, 'pl#eeece6', r=.006, lm=0), x, z, ry=r) for x, z, r in ((4.98, 11.30, 14), (4.885, 11.42, 24))]; g(lambda: spectacles(k), 5.12, 11.46, ry=-20)
            with k.at(*top(4.976, 12.06), ry=3): k.box(-.178, 0, -.125, .178, .022, .135, 'pl#8f9496', r=.006, lm=0); put(k, lambda: laptop(k), 0, .020, .0)
            g(lambda: mouse(k), 4.83, 12.31, ry=30); k.tube([(12.29, h + .012, -.13), (12.33, h + .006, -.24), (12.27, h + .006, -.34), (12.12, h + .006, -.40)], .0025, 'gl#141416', n=5)
            # in the open shelf: two camera bags, a blue-and-white folder, a brown box; a red bag hangs under the board by the knees
            g2 = lambda f, x, z, y=.524, **o: put(k, f, z, y, -(x - X), **o); g2(lambda: cloth(k, .13, .20, .11, 'pl#1b1c1f', 41), 4.93, 10.56); g2(lambda: cloth(k, .10, .18, .09, 'pl#26272b', 42), 4.97, 10.68, ry=20); g2(lambda: (k.box(-.115, 0, -.15, .115, .028, .15, 'pl#dfe6ec', r=.003, lm=0), k.box(-.114, .0285, -.149, .114, .032, -.03, 'pl#5f86ac', lm=0)), 4.97, 10.83, ry=6); g2(lambda: k.box(-.095, 0, -.13, .095, .095, .13, 'pl#7a5637', r=.003, lm=0), 4.97, 11.11); g2(lambda: cloth(k, .20, .14, .24, 'cl#8e2f35', 43), 4.92, 11.76, .28)
        k.box(9.875, .27, -(x1 - X) + .0005, 9.99, .34, -(x1 - X) + .010, 'pl#eeeadc', r=.003, lm=0); k.box(9.875, .355, -(x1 - X) + .0005, 9.99, .425, -(x1 - X) + .010, 'pl#eeeadc', r=.003, lm=0)
    with k.at(1.018, 0, z1, ry=180): bookcase(k, .895, 2.03, m, .40, '' if bare else 'july')
    # the closet beyond the passage: a wardrobe that fills its end
    c = D.CL
    with k.at(c[2], 0, (c[1] + c[3]) / 2, ry=-90): closetwall(k, c[3] - c[1], D.H - .002, .60)
    if bare:                                                                          # the two chairs left at the desk, a clothes stand, the blind let down askew
        with k.at(4.39, 0, 10.80, ry=86): slatchair(k)
        with k.at(4.58, 0, 11.95, ry=92): slatchair(k)
        with k.at(5.66, 0, 8.67, ry=-48): coatstand(k)
        w = D.WPR; t = w[3] - .02; L = w[1] - w[0]; to = lambda s, y, d: np.stack(np.broadcast_arrays(w[1] - np.asarray(s), y, z1 - np.asarray(d)), -1); letdown(k, to, L, t, t - 1.13, t - 1.31, u0=.06, d=.030, slack=.010); pelmet(k, to, L, t, L / 2, L / 2, .06, lo=.235, hi=.195); return
    with k.at(4.30, 0, 12.06, ry=121): officechair(k, .03, 1.155, .775)
    with k.at(3.385, 0, 12.235, ry=90, s=.915): slatchair(k, 'chairdk'); put(k, lambda: cloth(k, .30, .24, .13, 'pl#17181b', 13), -.02, .457, .02); put(k, lambda: cloth(k, .26, .20, .10, 'pl#b9c4bc', 23), .06, .457, .06); put(k, lambda: cushion(k, .24, .36, .10, 'cl#17181b', seed=14), .08, .80, -.31, rx=-80)
    with k.at(4.405, 0, 10.10, ry=6): standfan(k, .865, 'e6ccd8', 'd9c0cc', 'b9b8d0', .176, base=.15)
    # a rack of grey steel rods with white joints, by the window: a thin bag full of things, a rolled mat, a cloth bag; a black sack beside it
    with k.at(2.11, 0, 12.19):
        for sx in (-.21, .21):
            for sz in (-.18, .18): k.cyl((sx, 0, sz), (sx, .835, sz), .009, 'mt#7f8588', n=8); [k.box(sx - .015, y - .018, sz - .015, sx + .015, y + .014, sz + .015, 'pl#e2e4e2', r=.004, lm=0) for y in (.075, .447, .822)]
        for y in (.075, .447, .822): k.tube([(-.21, y, -.18), (.21, y, -.18), (.21, y, .18), (-.21, y, .18)], .007, 'mt#8a9092', n=6, closed=True); k.box(-.20, y + .004, -.17, .20, y + .008, .17, 'pl#8d9496', lm=0)
        put(k, lambda: cloth(k, .29, .25, .27, 'pl#9fb7a6', 5), -.03, .831, .0); put(k, lambda: cloth(k, .20, .20, .13, 'pl#2f6fb4', 15), .13, .831, -.05); put(k, lambda: cloth(k, .13, .12, .20, 'pl#58945e', 16), -.09, .831, -.03)
        with k.at(.02, .492, -.03, ry=22): bolster(k, -.21, .21, oval(-.040, .040, -.040, .040, 14, 2.1), 'cl#5a3038', r=.006, lm=0); k.cyl((-.212, 0, 0), (.212, 0, 0), .030, 'cl#c9a59a', n=14)
        put(k, lambda: cloth(k, .22, .16, .07, 'cl#c4552a', 17), -.06, .457, .08); put(k, lambda: cloth(k, .36, .28, .25, 'cl#6f7673', 6), -.02, .085, 0); k.solid((-.23, 0, -.20), (.23, 1., .20))
    put(k, lambda: cloth(k, .44, .32, .31, 'gl#141517', 11), 2.520, 0, 12.10, ry=20)
    put(k, lambda: cloth(k, .56, .15, .055, 'cl#8e9ab0', 33), 2.655, D.WPR[2] + .004, z1 + .055)
    zc = 10.095; w, h_ = .385, .585; k.quad((x1 - .004, 1.47, zc - w / 2), (x1 - .004, 1.47, zc + w / 2), (x1 - .004, 1.47 + h_, zc + w / 2), (x1 - .004, 1.47 + h_, zc - w / 2), 'bloomcal', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    # a garment steamer behind the rack, its hose in a long loop; washing on a rail in the passage, a white pierced basket under it
    k.cyl((1.80, 0, 12.12), (1.80, 1.30, 12.12), .011, 'mt#8a8f92', n=10); k.box(1.785, 1.255, 12.09, 1.83, 1.33, 12.13, 'pl#eceae6', r=.008, lm=0); k.box(1.62, 0, 12.02, 1.87, .16, 12.24, 'pl#e6dcdc', r=.03, lm=0); k.tube([(1.86, 1.20, 12.08), (1.875, 1.31, 12.08), (1.87, 1.38, 12.085)], .013, 'pl#a48fc4', n=8); k.tube([(1.86, 1.22, 12.08), (1.85, 1.02, 12.06), (1.76, .84, 12.04), (1.60, .70, 12.00), (1.44, .56, 11.97), (1.40, .44, 11.96), (1.46, .33, 11.97), (1.62, .29, 12.0), (1.74, .22, 12.05), (1.76, .14, 12.10)], .014, 'pl#efece8', n=8)
    with k.at(5.86, 0, 8.74): k.lathe([(.125, 0), (.13, .01), (.155, .30), (.168, .305), (.168, .325), (.152, .325), (.124, .012), (1e-4, .012)], 'pl#dfe2e2', 26); [put(k, lambda: k.box(-.009, y, .131 + (y / .30) * .024, .009, y + .017, .135 + (y / .30) * .024, 'pl#7d8486', lm=0), 0, 0, 0, ry=a) for y in (.06, .11, .16, .21) for a in np.arange(24) * 15]; k.solid((-.17, 0, -.17), (.17, .4, .17))
    k.cyl((5.92, 1.78, c[1] + .02), (5.92, 1.78, c[1] + .62), .010, 'chrome', n=8)
    for i, (z, y, hh, q_) in enumerate(((8.80, .98, .74, 'd9a3b4'), (8.70, .96, .76, 'e2c3cc'), (8.61, .70, 1.02, '1e1f23'))): put(k, lambda: folds(k, .40, hh, 'cl#' + q_, n=4, d=.03, seed=i), 5.92, y, z); k.tube([(5.74, y + hh - .02, z), (5.92, y + hh + .05, z), (6.10, y + hh - .02, z)], .005, 'pl#eeeeea', n=6); k.tube([(5.92, y + hh + .05, z), (5.92, 1.80, z)], .003, 'steel', n=5)
    k.box(5.55, .001, 9.12, 6.20, .010, 9.58, 'cl#c9c2ae', r=.004, lm=20)
def bath(k, ph):
    """toilet against the pier, water heater and a mirrored rack in the recess beside it, shower, basin, mirror and a tube lamp along the bedrooms' wall"""
    x0, z0, x1, z1 = D.WC; px, pz = D.WP; H = 2.4; c = 'gl#f1f0ec'
    with k.at(5.75, H, .8): k.lathe([(.13, 0), (.135, -.03), (.10, -.06), (1e-4, -.07)][::-1], 'shadew', 24); k.lamp('wc', 0, (0, -.04, 0), r=.04)
    with k.at(px - .012, 0, .98, ry=-90):
        E = lambda rx, rz, y, cz, n=29: [(rx * math.cos(a), y, cz + rz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n)[:-1]]
        rows = np.array([E(.112, .235, 0, .345), E(.105, .225, .03, .345), E(.095, .205, .12, .345), E(.112, .215, .22, .355), E(.165, .240, .33, .385), E(.183, .255, .385, .395), E(.187, .258, .400, .395)]); k.ring(rows[:, ::-1], nrm((rows - np.array([0, .24, .35]))[:, ::-1] * np.array([1, .35, 1])), c, lm=0)
        r2 = np.array([E(.187, .258, .400, .395), E(.183, .254, .418, .395), E(.128, .190, .420, .410), E(.120, .180, .404, .410), E(.070, .110, .30, .40), E(.030, .040, .26, .40)]); k.ring(r2[:, ::-1], np.array([[[0, 1., 0]] * 28] * 3 + [[[-math.cos(a) * .7, .7, -math.sin(a) * .7] for a in np.linspace(0, 2 * math.pi, 29)[:-1]][::-1]] * 3), c, lm=0)
        k.box(-.165, .36, .0, .165, .42, .22, c, r=.02, lm=0); k.box(-.195, .42, .008, .195, .74, .175, c, r=.035, lm=40); k.box(-.205, .74, .0, .205, .775, .190, c, r=.012, lm=0); k.cyl((0, .775, .09), (0, .782, .09), .022, 'chrome', n=14)
        with k.at(0, .425, .185, rx=8):                                               # seat and lid stand open against the cistern
            o = [(.178 * math.cos(a), .225 + .225 * math.sin(a) * (1 if math.sin(a) > 0 else .92)) for a in np.linspace(0, 2 * math.pi, 33)[:-1]]; inn = [(.112 * math.cos(a), .235 + .160 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)[:-1]]; sawn(k, [o], -.006, .010, c, lm=0); sawn(k, [[(x * .98, y * .98 + .004) for x, y in o], inn], .012, .026, c, lm=0)
        k.solid((-.2, 0, 0), (.2, .75, .65)); k.tube([(.30, .74, .02), (.30, .73, .05), (.31, .50, .06), (.30, .22, .05), (.22, .13, .05), (.16, .22, .04)], .007, 'pl#b9b6b2', n=6); k.box(.285, .72, .0, .315, .79, .04, 'pl#e9e8e4', r=.004, lm=0)
        if ph == 'n23': put(k, lambda: bottle(k, .20, .034, '22309a', 'c8242a'), .04, .776, .09); put(k, lambda: k.lathe([(.03, 0), (.045, .02), (.03, .05), (.03, .09), (.04, .10), (1e-4, .10)], 'cup', 16), .13, .776, .08)
    # the recess: a square heater of thirty litres, its two taps and pipes; under it a steel cabinet flush with the pier, two glass doors before it
    with k.at(x1 - .004, 1.945, .247, ry=-90):
        a, e = .2235, .41; n = 26; q = np.linspace(0, 2 * math.pi, 4 * n + 1)[:-1]; so = lambda w, r: np.c_[w * np.sign(np.cos(q)) * np.abs(np.cos(q)) ** r, w * np.sign(np.sin(q)) * np.abs(np.sin(q)) ** r]; rows, nn = [], []
        for z, w, r_, nz in ((.0, .975, .30, -.2), (.03, 1., .28, 0), (.30, 1., .28, 0), (.36, .985, .29, .25), (.395, .945, .32, .6), (.41, .86, .36, .9), (.418, .45, .5, 1), (.42, .01, .6, 1)): p = so(a * w, r_); rows.append(np.c_[p[:, 0], p[:, 1] + a, np.full(len(p), z)]); d = np.c_[np.cos(q), np.sin(q), np.zeros(len(q))]; nn.append(d * math.sqrt(max(0, 1 - nz * nz)) + np.array([0, 0, nz]))
        k.ring(np.array(rows), nrm(np.array(nn)), 'pl#eeedea', lm=0); g = [(.050 * math.cos(v) * (1 if math.cos(v) > 0 else .75), .150 * math.sin(v)) for v in np.linspace(0, 2 * math.pi, 33)[:-1]]; put(k, lambda: sawn(k, [g], 0, .004, 'gl#0d0e10', lm=0), .112, a, .4155, ry=6); k.cyl((.06, .045, .400), (.06, .045, .412), .007, 'gl#1a1a1c', n=10)
        for s in (-1, 1): k.tube([(s * .05 - .06, .01, .17), (s * .05 - .06, -.05, .17), (s * .05 - .06, -.085, .14), (s * .04 - .08, -.10, .02)], .010, 'chrome', n=7); k.cyl((s * .05 - .06, -.035, .17), (s * .05 - .06, -.035, .215), .008, 'chrome', n=8); k.box(s * .05 - .066, -.043, .212, s * .05 - .054, -.027, .245, 'chrome', r=.003, lm=0)
        k.tube([(-.02, -.045, .20), (.03, -.10, .22), (.08, -.07, .20), (.12, -.03, .16), (.20, .10, .10), (.235, .30, .06), (.20, .42, .03)], .005, 'pl#d8d4c8', n=6); k.solid((-a, -.05, 0), (a, .45, e))
    xf = px + .004; za, zb, ya, yt = .055, pz - .004, .872, 1.642; dp = .24; st = 'steelm'
    k.box(xf + dp, ya, za, xf + dp + .006, yt, zb, st, lm=0); k.box(xf, ya, za, xf + dp, ya + .006, zb, st, lm=0); k.box(xf, yt - .006, za, xf + dp, yt, zb, st, lm=0); k.box(xf, ya, za, xf + dp, yt, za + .006, st, lm=0); k.box(xf, ya, zb - .006, xf + dp, yt, zb, st, lm=0); k.box(xf + .02, 1.262, za + .006, xf + dp, 1.268, zb - .006, 'greenedge', lm=0)
    [k.box(xf - .004, y, za - .004, xf + .010, y + .016, zb + .002, 'silverd', r=.002, lm=0) for y in (ya - .004, yt - .012)]; k.box(xf - .003, ya, (za + zb) / 2 - .006, xf + .006, yt, (za + zb) / 2 + .006, 'silverd', r=.002, lm=0)
    w = (zb - za) / 2 - .008                                                          # one door stands ajar, the other is folded back against the wall
    with k.at(xf - .004, ya + .012, zb - .004, ry=90 + 18): k.box(0, 0, 0, w, yt - ya - .024, .005, 'glassd', r=.001, lm=0); [k.box(w - .022, y, -.004, w, y + .018, .009, 'pl#1b1b1d', r=.002, lm=0) for y in (.0, yt - ya - .042)]
    with k.at(xf - .004, ya + .012, za + .004, ry=180 - 4): k.box(0, 0, 0, w, yt - ya - .024, .005, 'glassd', r=.001, lm=0); [k.box(w - .022, y, -.004, w, y + .018, .009, 'pl#1b1b1d', r=.002, lm=0) for y in (.0, yt - ya - .042)]
    if ph != 'trong':
        with k.at(xf + .13, 0, 0, ry=-90):
            put(k, lambda: bottle(k, .20, .030, 'd8d6d0', '2a4a9a'), .14, 1.268, 0); put(k, lambda: k.box(-.045, 0, -.03, .045, .17, .03, 'pl#1d1a1a', r=.004, lm=0), .24, 1.268, 0); put(k, lambda: bottle(k, .13, .026, 'e8c8c0', 'f4f4f0'), .36, 1.268, .01); put(k, lambda: heap(k, .18, .10, .10, 'cl#d8dce4', 41), .46, ya + .006, 0); put(k, lambda: bottle(k, .17, .03, '3a8a5a', 'f0f0ec'), .20, ya + .006, 0); put(k, lambda: heap(k, .26, .14, .035, 'cl#2f8f78', 17), .22, yt, .02)
    k.box(px - .115, 1.20, 1.018, px, 1.585, 1.332, 'pl#e8e6e0', r=.004, lm=0); k.box(px - .120, 1.20, 1.018, px - .115, 1.585, 1.332, 'mirror', lm=0); [k.box(px - .124, *q, 'silver', r=.002, lm=0) for q in ((1.193, 1.011, px - .112, 1.211, 1.339), (1.575, 1.011, px - .112, 1.593, 1.339), (1.211, 1.011, px - .112, 1.575, 1.025), (1.211, 1.325, px - .112, 1.575, 1.339))]
    k.box(px - .32, 2.392, 1.20, px - .06, 2.398, 1.46, 'pl#5a5854', lm=0); [k.box(px - .32, 2.386, 1.205 + i * .032, px - .06, 2.393, 1.217 + i * .032, 'pl#8e8b84', lm=0) for i in range(8)]
    # the hand spray beside the toilet, its hose hanging in a loop
    with k.at(px - .003, 0, .735, ry=-90): k.box(-.020, .74, 0, .020, .79, .03, 'chrome', r=.004, lm=0); k.tube([(0, .72, .045), (.005, .775, .050), (.018, .795, .075), (.030, .795, .105)], .011, 'chrome', n=8); k.cyl((.028, .793, .098), (.036, .782, .118), .017, 'chrome', n=12); k.tube([(0, .72, .045), (-.012, .50, .060), (-.045, .25, .065), (-.020, .115, .060), (.060, .095, .050), (.12, .19, .030), (.13, .24, .010)], .006, 'chrome', n=6)
    k.cyl((6.530, .0130, .100), (6.530, .0185, .100), .050, 'pl#17181b', n=22); k.box(6.562, .0130, .197, 6.668, .0180, .303, 'steel', r=.002, lm=0); k.cyl((6.615, .0178, .250), (6.615, .0195, .250), .043, 'pl#17181b', n=22)
    # along the bedrooms' wall: the shower, the basin with its mirror, shelf and lamp
    with k.at(5.985, 0, z0): k.box(-.085, .775, .02, .085, .825, .065, 'chrome', r=.012, lm=0); [k.cyl((s * .075, .80, 0), (s * .075, .80, .03), .024, 'chrome', n=14) for s in (-1, 1)]; k.tube([(0, .80, .065), (0, .80, .13), (0, .775, .15)], .013, 'chrome', n=8); k.tube([(.045, .79, .06), (.07, .60, .09), (.02, .52, .09), (-.02, .66, .07), (-.012, 1.10, .035), (-.006, 1.80, .035)], .007, 'chrome', n=7); k.box(-.018, 1.80, 0, .018, 1.85, .055, 'chrome', r=.005, lm=0); k.tube([(-.004, 1.83, .05), (.03, 1.93, .10), (.07, 1.99, .16)], .011, 'pl#d9d2c4', n=8); k.cyl((.066, 1.995, .155), (.082, 1.965, .185), .038, 'pl#d9d2c4', n=16)
    with k.at(5.27, 0, z0):
        rows = np.array([[(rx * math.cos(a), y, .215 + rz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)[:-1]] for rx, rz, y in ((.09, .07, .60), (.18, .13, .645), (.255, .185, .73), (.275, .205, .775), (.268, .198, .785), (.235, .160, .775), (.160, .105, .700), (.03, .02, .665))]); N = np.concatenate([nrm((rows[:4] - np.array([0, .82, .215]))), nrm(np.array([0, 1.0, .215]) - rows[4:])]); k.ring(rows[:, ::-1], N[:, ::-1], c, lm=0); k.box(-.20, .68, 0, .20, .785, .06, c, r=.015, lm=0); k.tube([(0, .785, .05), (0, .87, .05), (0, .895, .10), (0, .875, .145)], .013, 'chrome', n=8); k.box(-.030, .895, .035, .030, .905, .075, 'chrome', r=.004, lm=0); k.tube([(0, .67, .20), (0, .47, .20), (.012, .435, .20), (.040, .420, .20), (.068, .435, .20), (.080, .47, .20), (.080, .53, .195), (.080, .555, .17), (.080, .56, .12), (.080, .56, 0)], .0165, 'steel', n=10); [k.cyl((x, y0, .20), (x, y1, .20), .022, 'steel', n=12) for x, y0, y1 in ((0, .58, .62), (0, .47, .50), (.080, .47, .50))]
        k.box(-.24, 1.27, 0, .14, 1.89, .008, 'mirror', r=.002, lm=0); k.box(-.24, 1.098, .02, .18, 1.105, .13, 'greenedge', lm=0); [k.cyl((-.24, 1.125, z), (.18, 1.125, z), .003, 'chrome', n=5) for z in (.125,)]; [k.box(s - .01, 1.085, 0, s + .01, 1.12, .03, 'chrome', lm=0) for s in (-.18, .12)]; k.cyl((-.30, 1.955, .055), (.17, 1.955, .055), .034, 'pl#a79a8e', n=16); k.box(-.29, 1.93, 0, .16, 1.98, .03, 'pl#d8d4cc', lm=0)
    if ph != 'trong': [put(k, lambda: sandal(k, '1c1c20'), x, y, z, ry=r) for x, y, z, r in ((4.765, .012, 1.105, 35), (4.875, .026, 1.150, 197), (4.845, .012, .665, 78), (4.865, .012, .535, 62))]
    if ph not in ('trong', 'n23'): k.box(4.02, .003, .76, 4.42, .014, 1.34, 'cl#d8d4c8', r=.003, lm=0)
    elif ph == 'trong': k.box(4.0, .003, .72, 4.45, .008, 1.28, 'pa#dcdcd6', lm=0)
    if ph == 'n23':                                                                  # the cream paint has flaked off the door's frame in places, down to the dark wood
        g = np.random.default_rng(12); f = D.WCX - .0182
        with k.at(f, 0, 0, ry=-90):
            for z, y, w, h in ((.700, 1.585, .010, .085), (.704, 1.255, .017, .135), (.699, 1.10, .007, .030), (1.396, 1.455, .017, .090), (1.391, 1.375, .008, .050), (1.394, 1.22, .008, .055), (1.392, 1.92, .006, .040), (.702, .62, .006, .025), (1.40, .30, .007, .030)):
                n = 14; t = np.linspace(0, 2 * math.pi, n + 1)[:-1]; e = 1 + g.normal(0, .22, n); o = [(z + .5 * w * math.copysign(abs(math.cos(q)) ** .7, math.cos(q)) * v, y + .5 * h * math.copysign(abs(math.sin(q)) ** .8, math.sin(q)) * v) for q, v in zip(t, e)]; sawn(k, [o], 0, .0007, 'pa#4b3022', lm=0); sawn(k, [[(z + (a - z) * .5 + .001, y + (b - y) * .55) for a, b in o]], .0007, .0011, 'pa#8a6046', lm=0)
    # the switches beside the door and the kitchen's corner
    x = D.WCX; k.box(x - .028, 1.315, .214, x, 1.44, .284, 'pl#efece2', r=.006, lm=0); k.box(x - .031, 1.350, .236, x - .027, 1.405, .256, 'pl#2a2624', lm=0); k.box(x - .044, 1.372, .240, x - .030, 1.386, .253, 'pl#2a2624', r=.003, lm=0)      # the water heater's own, its rocker black
    k.box(x - .012, 1.315, .318, x, 1.44, .388, 'pl#efece2', r=.004, lm=0); [k.box(x - .016, y, .343, x - .011, y + .020, .362, 'pl#ddd8cc', lm=0) for y in (1.350, 1.385)]
    k.box(D.WCX - .012, 1.335, 1.53, D.WCX, 1.405, 1.65, 'pl#efece2', r=.004, lm=0); k.box(D.WCX - .015, 1.355, 1.575, D.WCX - .011, 1.385, 1.605, 'pl#e2ded2', lm=0)
def rooms_(k, ph): cornerroom(k, ph); pianoroom(k, ph); parents(k, ph); bath(k, ph)
