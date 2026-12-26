"""the woodwork the seller left: the slatted screen with its television bench, the sofa's wall, the dining side's wall, the stepped
shelf by the front door; and what replaced the screen in 2017"""
from nhshell import *
def slat_y(k, xs, w, z0, z1, mat, y0=0, y1=None): [k.box(x, y0, z0, x + w, D.H if y1 is None else y1, z1, mat, r=.003, grain='y', lm=40) for x in xs]
SL = [.944 + i * .1537 for i in range(12)]
def glassshelf(k, x0, x1, z0, z1, y, front=1):
    """a glass shelf with a bowed front"""
    n = 10; t = np.linspace(0, 1, n + 1); d = z1 - z0; pts = [(x0, z0), (x1, z0)] + [(x1 - (x1 - x0) * u, z1 - d * .32 * (abs(u * 2 - 1) ** 2.2)) for u in t] if front > 0 else [(x1, z1), (x0, z1)] + [(x0 + (x1 - x0) * u, z0 + d * .32 * (abs(u * 2 - 1) ** 2.2)) for u in t]; k.extrude(pts, y, y + .008, 'greenedge', lm=0, bottom=True); e = pts[1:] if front > 0 else [pts[1]] + pts[2:]; k.tube([(a, y + .004, b) for a, b in (pts[2:])], .0042, 'gl#48655a', n=5, caps=False)
def screen(k, ph):
    """slats from floor to ceiling, a plank across them, three glass shelves by the pier, the long bench with four drawers (20/8/2013); boarded behind its first slats once an altar stood at its back (4/7/2014, 8/8/2014)"""
    P = D.PIER; m = 'join'; slat_y(k, SL, .062, 3.994, 4.082, m)
    k.box(P[2], 2.20, 4.085, 2.93, 2.262, 4.356, m, r=.004, grain='x'); k.box(P[2], .624, 4.085, P[2] + .045, 2.20, 4.352, m, r=.004, grain='y'); [glassshelf(k, P[2] + .045, .95, 4.10, 4.34, y) for y in (1.035, 1.425, 1.815)]
    k.box(P[2], .562, 4.085, 2.847, .624, 4.525, m, r=.005, grain='x'); k.box(2.785, .068, 4.10, 2.847, .562, 4.52, m, r=.004, grain='y'); k.box(P[2], .068, 4.10, P[2] + .04, .562, 4.50, m, r=.004, grain='y'); k.box(P[2], 0, 4.09, 2.945, .068, 4.566, 'joind', r=.005, grain='x')
    x0, x1, y0, y1, zf = 1.025, 2.215, .068, .392, 4.512; k.box(x0, y0, 4.13, x1, y1, zf - .02, m, r=.003, grain='x', skip='y')
    for i in range(2):
        for j in range(2): a = x0 + i * (x1 - x0) / 2; b = y0 + .012 + j * .152; k.box(a + .003, b, zf - .02, a + (x1 - x0) / 2 - .003, b + .147, zf, 'drawerr' if (i, j) == (1, 0) else 'drawerw', r=.003, grain='x', lm=60); c = a + (x1 - x0) / 4; k.box(c - .062, b + .070, zf, c + .062, b + .090, zf + .003, 'silver', r=.001, lm=0); k.box(c - .062, b + .087, zf, c + .062, b + .090, zf + .022, 'silver', r=.001, lm=0); k.box(c - .062, b + .070, zf + .019, c + .062, b + .090, zf + .022, 'silver', r=.001, lm=0)
    k.box(P[2] + .001, .1, 4.49, P[2] + .002, .12, 4.5, m, lm=0)
    k.box(.165, 1.245, P[3], .245, 1.320, P[3] + .010, 'pl#f1f0ea', r=.003, lm=0); [k.box(.513, y, 4.345, .521, y + .070, 4.460, 'pl#efeee8', r=.003, lm=0) for y in (.215, .325)]
    if ph in ('moi', 'he14'):                                                         # a little piece of blue and white porcelain on the middle shelf (4/7/2014)
        with k.at(.585, 1.431, 4.21, ry=15): k.lathe([(.034, 0), (.036, .008), (.028, .016), (.044, .050), (.050, .085), (.040, .112), (.024, .128), (.030, .140), (.012, .158), (1e-4, .164)], 'bluewhite', 18); [k.ball(s * .036, .108, 0, .013, 'bluewhite', 10, 7) for s in (-1, 1)]
    if ph != 'trong':
        k.box(.30, .624, 3.965, 1.05, D.H, 3.985, 'yboard', r=.002, grain='y'); k.box(.30, 0, 3.965, 1.05, .624, 3.985, 'yboard', r=.002, grain='y'); k.box(1.05, 0, 3.965, 1.96, D.H, 3.985, 'joind', r=.002, grain='y')
    k.solid((P[2], 0, 3.96), (2.95, 2.5, 4.57))
def boxframe(k, x0, y0, x1, y1, z0, z1, t, mat, th=None):
    th = th or t; [k.box(a, y0, z0, a + t, y1, z1, mat, r=.003, grain='y', lm=40) for a in (x0, x1 - t)]; [k.box(x0 + t, a, z0, x1 - t, a + th, z1, mat, r=.003, grain='x', lm=40) for a in (y0, y1 - th)]
def sofawall(k, ph):
    """the broad frame round a bare field of wall: a beam on top, a post with two glass shelves, box shelves by the window, a ledge over a slatted dado (22/5/2013, 20/8/2013)"""
    Z = D.HALL[3]; m = 'join'; F = .30, 3.04; f = Z - .13
    k.box(.03, 2.25, f, 3.63, D.H, Z, m, r=.004, grain='x', skip='Y'); k.box(3.385, 0, f, 3.63, 2.25, Z, m, r=.005, grain='y'); k.box(3.05, .92, Z - .035, 3.385, 2.25, Z, 'joind', r=.003, grain='y', skip=''); k.box(.0, 0, f, .215, 2.25, Z, m, r=.005, grain='y'); k.box(.215, .92, f + .03, .335, 2.25, Z, 'joind', r=.003, grain='y')
    for y in (2.037, 2.146, 2.243): k.box(3.383, y, f - .002, 3.632, y + .006, f + .002, 'dark', lm=0); k.box(.0, y, f - .002, .217, y + .006, f + .002, 'dark', lm=0)
    for y in (1.365, 1.795): glassshelf(k, 3.05, 3.40, f - .02, Z - .035, y, front=-1)
    # the two box shelves by the window
    t = .062 if ph in ('n19', 'n23') else .045; [boxframe(k, .215, y0, x, y1, Z - .20, Z, t, m, .042) for y0, y1, x in ((1.82, 2.25, 1.165), (1.41, 1.862, .635))]      # (the boards thicker since the woodwork was done over)
    # the ledge and what is under it: a niche left open at the door's end, slats over the rest
    k.box(.03, .888, f - .015, 3.40, .926, Z, m, r=.005, grain='x'); k.box(2.935, 0, f + .01, 3.0, .888, Z, m, r=.003, grain='y'); k.box(3.0, .44, f + .01, 3.385, .47, Z, m, r=.003, grain='x'); k.box(3.0, 0, f + .01, 3.385, .44, f + .03, m, grain='x'); k.box(.16, 0, Z - .02, 2.935, .888, Z, 'joind', grain='x')
    k.box(.16, 0, f + .05, 2.935, .888, f + .058, 'dark', lm=0, skip='Z'); [k.box(.16, .004 + i * .1105, f + .040, 2.935, .1105 * (i + 1) + .001, Z - .02, 'plank', r=.0035, grain='x', lm=40) for i in range(8)]
    if ph == 'n19' or ph == 'n23':                                                  # small spots let into the beam's foot
        for x in (.75, 1.7, 2.65): k.cyl((x, 2.249, Z - .065), (x, 2.244, Z - .065), .032, 'steel', n=16); k.cyl((x, 2.2445, Z - .065), (x, 2.243, Z - .065), .022, 'down', n=14); k.lamp('down', 0, (x, 2.22, Z - .065), r=.02)
    k.box(3.475, 1.41, f - .022, 3.525, 1.555, f, 'pl#f0f0ec', r=.006, lm=0); k.box(3.483, 1.515, f - .024, 3.517, 1.545, f - .022, 'pl#9fb0a8', lm=0)              # the air conditioner's remote in its holder, the switches
    k.box(3.445, 1.265, f - .012, 3.565, 1.335, f, 'pl#eeeeea', r=.004, lm=0); [k.box(3.453 + i * .0172, 1.277, f - .015, 3.4685 + i * .0172, 1.323, f - .012, 'pl#e2e2de', lm=0) for i in range(6)]; k.box(3.5565, 1.311, f - .0155, 3.5625, 1.316, f - .015, 'led', lm=0)
    k.box(3.42, .27, f - .01, 3.54, .34, f, 'pl#eeeeea', r=.004, lm=0)
    if ph in ('moi', 'he14'): k.tube([(1.99, 2.08, Z - .01), (1.965, 1.93, Z - .012), (1.96, 1.79, Z - .012), (1.99, 1.70, Z - .02), (2.045, 1.665, Z - .03), (2.070, 1.64, Z - .03), (2.045, 1.615, Z - .025), (1.985, 1.612, Z - .02), (1.94, 1.62, Z - .012)], .0022, 'gl#1d1d20', n=5)          # a wire's bare end out of the wall
def diningwall(k, ph):
    """the like on the dining side, smaller: a two-stepped beam, a post with glass shelves, a ledge over a slatted dado"""
    m = 'join'; k.box(.0, 2.28, 0, 2.13, D.H, .12, m, r=.004, grain='x', skip='Yz'); k.extrude([(0, 0), (0, .20), (2.38, .20), (2.27, 0)], 2.20, 2.28, m, lm=40, bottom=True); k.box(0, 0, 0, .24, 2.2, .10, m, r=.004, grain='y', skip='z'); k.box(.24, .95, 0, .78, 2.2, .035, 'joind', r=.003, grain='y', skip='z'); k.box(.70, 0, 0, .78, 2.2, .06, m, r=.003, grain='y', skip='z')
    [glassshelf(k, .24, .74, .035, .20, y) for y in (1.37, 1.80)]; k.extrude([(0, 0), (0, .25), (2.40, .25), (2.27, 0)], .900, .945, m, lm=40, bottom=True); k.box(.0, .878, 0, 2.14, .900, .10, m, r=.004, grain='x', skip='z'); k.box(.78, 0, 0, 2.12, .915, .05, 'dark', lm=0, skip='z')
    [k.box(.78, .004 + i * .114, .02, 2.12, .114 * (i + 1) + .001, .060, 'plank', r=.0035, grain='x', lm=40) for i in range(8)]
    k.box(.24, 0, 0, .70, .915, .03, m, grain='y', skip='z')
    for x, y, w in ((1.395, 1.30, .115), (2.14, 1.30, .12)): k.box(x, y, 0, x + w, y + .072, .01, 'pl#eeeeea', r=.004, lm=0)
    k.tube([(1.22, 2.17, .004), (1.245, 2.125, .010), (1.28, 2.10, .012), (1.29, 2.07, .006)], .0025, 'gl#1d1d20', n=5); k.box(.0, 2.39, .125, .035, 2.44, .26, 'pl#efeee8', r=.004, lm=0)
    k.box(.05, 1.60, .10, .085, 1.70, .125, 'pl#eceae0', r=.004, lm=0); k.box(.03, 1.32, .10, .11, 1.40, .11, 'pl#eeeeea', r=.004, lm=0)
def stepshelf(k):
    """the stepped shelf of boxes in the corner by the front door, gone once they moved in (22/5/2013)"""
    Z = D.HALL[3]; z0, z1 = Z - .25, Z; m = 'join'; t = .022; v = lambda x, y0, y1: k.box(x, y0, z0, x + t, y1, z1, m, r=.002, grain='y', lm=40); h = lambda x0, x1, y: k.box(x0, y, z0, x1, y + t, z1, m, r=.002, grain='x', lm=40)
    X = D.HALL[2]; a, b, c, d, e, f, g = X - .02, 6.79, 6.33, 5.90, 5.50, 5.10, 4.70; v(a - t, .06, 1.97); v(b, .06, 1.19); v(c, .06, 1.97); h(c, a, 1.95); h(e, a, 1.60) ; h(c - .02, a, .78); h(d, b + t, 1.17); v(d, 1.17, 1.97); h(e, d + t, 1.95); v(e, 1.15, 1.97); v(d, .42, .80); h(d, c, .78); h(e, d, .42); v(e, .06, .44); h(e, a, .04); h(g, e + t, 1.15); v(f, 1.15, 1.97); h(g, f, 1.95); v(g, 1.15, 1.97); h(g, e, 1.60); k.box(e, 0, z0 + .02, a, .04, z1, 'joind', grain='x'); k.solid((e, 0, z0), (a, 1.97, z1))
def cutframe(k, x0, x1, z0, z1, H, rings, u0, foot=0., m='leafw', w=.05, t=.022, mats=None, sash=0.):
    """a frame from floor to ceiling whose faces look along x, a sawn board in its middle. rings: the board's openings, x from the end z0 (or z1 when u0 is 1), y from the frame's foot rail"""
    from nhjoin import sawn
    from nhcut import apart
    f = mats or m; [k.box(x0, 0, a, x1, H, a + w, f, r=.005, grain='y', lm=40) for a in (z0, z1 - w)]; k.box(x0, H - w, z0 + w, x1, H, z1 - w, f, r=.004, grain='z', lm=30); k.box(x0, foot, z0 + w, x1, foot + w, z1 - w, f, r=.004, grain='z', lm=30)
    W, h = z1 - z0 - 2 * w, H - foot - 2 * w; c = (x0 + x1) / 2; M = np.eye(4); s = 1 if u0 == 0 else -1; M[:3, 0] = 0, 0, s; M[:3, 2] = s * -1, 0, 0; M[:3, 3] = c, foot + w, (z0 + w if u0 == 0 else z1 - w); b = .006; e = [(0, 0), (W, 0), (W, h), (0, h)]
    with k.at(m=M): sawn(k, [e] + list(apart([[(min(max(x, b), W - b), min(max(y, b), h - b)) for x, y in r] for r in rings])), -t / 2, t / 2, m, lm=44)
    if sash: [k.box(x0 + .012, foot + w, a, x1 - .012, H - w, a + sash, f, r=.004, grain='y', lm=0) for a in (z0 + w, z1 - w - sash)]
def openwork(k, x, z0, z1, H, foot=.78):
    """a post-and-rail frame from floor to ceiling, boards below, the openwork board above; its faces look along x"""
    m = 'join'; w = .07; t = .035; [k.box(x - t, 0, z, x + t, H, z + w, m, r=.004, grain='y', lm=40) for z in (z0, z1 - w)]; [k.box(x - t, a, z0 + w, x + t, b, z1 - w, m, r=.004, grain='z', lm=40) for a, b in ((0, .08), (foot - .06, foot + .02), (H - .08, H))]; k.box(x - t + .008, .08, z0 + w, x + t - .008, foot - .06, z1 - w, m, lm=40, grain='y')
    a, b, y0, y1 = z0 + w, z1 - w, foot + .02, H - .08; k.quad((x + .009, y0, b), (x + .009, y0, a), (x + .009, y1, a), (x + .009, y1, b), 'lotuscut', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60); k.quad((x - .009, y0, a), (x - .009, y0, b), (x - .009, y1, b), (x - .009, y1, a), 'lotuscut', uv=[[1, 0], [0, 0], [0, 1], [1, 1]], lm=60); k.solid((x - .05, 0, z0), (x + .05, 2.5, z1))
def tvunit(k, ph):
    """what took the slatted screen's place in 1/2017: a cupboard set aslant in the corner by the pier, glazed above and panelled below; a boarded back with one long shelf; a low chest with a door at each end, a drawer and an open slot between; over the back a white board sawn into lotus flowers; at the end a board of leaf veins from floor to ceiling"""
    from nhkitchen import kdoor
    from nhcut import leaf, lotusboard, apart
    from nhjoin import sawn
    P = D.PIER[2]; T = D.TV; X1, zb, zf, top, by = T['x1'], T['zb'], T['zf'], T['top'], T['base']; m = 'cabw'; H = D.H; bk = 'redback'
    # the back: plain boards towards the dining side, dark red towards the sofa
    n = 5; w = (X1 - P) / n; [k.box(P + i * w + (.001 if i else 0), 0, zb, P + (i + 1) * w - .001, top - .035, zb + .022, 'cabw', r=.002, grain='y', lm=50) for i in range(n)]; [k.box(P + i * w - .022, 0, zb - .008, P + i * w + .022, top - .035, zb, 'cabw', r=.003, grain='y', lm=0) for i in range(1, n)]; k.quad((P, 0, zb + .0225), (X1, 0, zb + .0225), (X1, top - .035, zb + .0225), (P, top - .035, zb + .0225), bk, lm=50, turn=1); k.box(P, top - .035, zb - .014, X1, top, 4.22, m, r=.005, grain='x', lm=40)
    k.box(1.02, 1.572, zb + .022, X1, 1.600, 4.225, m, r=.003, grain='x', lm=40)
    # the corner cupboard: its front runs from the pier towards the chest
    a, b = np.array([P, 4.795]), np.array([1.00, 4.445]); d = b - a; L = float(np.linalg.norm(d)); foot = lambda g: [(P, zb + .02), (1.02, zb + .02), (1.02, b[1] - g), (b[0] - g * .4, b[1] - g), (P, a[1] - g * 1.2)]; [k.extrude(foot(-.012 if e else .0), y, y + .026, m, lm=40, bottom=True) for y, e in ((.700, 1), (top - .035, 1), (.066, 0))]; k.extrude(foot(.035), 0, .066, 'joind', lm=0); k.box(1.00, .09, zb + .022, 1.02, top - .035, b[1], 'redback', r=.002, grain='y', lm=40); k.quad((P + .001, .726, zb + .023), (1.0, .726, zb + .023), (1.0, top - .035, zb + .023), (P + .001, top - .035, zb + .023), bk, lm=30, turn=1); [k.extrude(foot(.03), y, y + .008, 'greenedge', lm=0, bottom=True) for y in (1.08, 1.44)]
    with k.at(a[0], 0, a[1], ry=math.degrees(math.atan2(-d[1], d[0]))):
        kdoor(k, .004, L - .004, .094, .698, -.018, 'solid', 1, 'cabo', low=.58, pm='cabw'); f = .042; [k.box(*q, m, r=.003, lm=0, grain=g) for q, g in (((.004, .73, -.018, f, top - .037, 0), 'y'), ((L - f, .73, -.018, L - .004, top - .037, 0), 'y'), ((f, .73, -.018, L - f, .73 + f, 0), 'x'), ((f, top - .037 - f, -.018, L - f, top - .037, 0), 'x'))]; k.quad((f, .73 + f, -.009), (L - f, .73 + f, -.009), (L - f, top - .037 - f, -.009), (f, top - .037 - f, -.009), 'greenedge', lm=0, two=True)
    # the chest
    c0, c1, c2 = 1.03, 1.44, 2.30; k.box(c0, 0, zb + .02, X1, .055, zf - .04, 'joind', lm=0); k.box(c0 - .005, by - .034, zb + .022, X1, by, zf + .022, 'redback', r=.006, grain='x', lm=60); k.box(c0 - .005, by - .033, zf + .018, X1, by - .004, zf + .0235, 'cabo', r=.002, grain='x', lm=0); [k.box(x, .055, zb + .022, x + .018, by - .034, zf - .02, m, lm=20) for x in (c0, c1, c2, X1 - .018)]; k.box(c1, .335, zb + .022, c2, .353, zf - .004, m, r=.002, grain='x', lm=30); k.box(c1, .055, zb + .022, c2, .07, zf - .02, m, lm=0)
    with k.at(0, 0, zf - .018): kdoor(k, c0, c1, .062, by - .038, 0, 'solid', 1, 'cabo', low=.40, pm='cabw'); kdoor(k, c2, X1 - .002, .062, by - .038, 0, 'solid', -1, 'cabo', low=.40, pm='cabw'); k.box(c1 + .003, .062, 0, c2 - .003, .333, .018, 'cabo', r=.003, grain='x', lm=60); k.box(c0, .004, -.012, X1, .058, .006, 'cabo', r=.003, grain='x', lm=30); x = (c1 + c2) / 2; k.box(x - .052, .185, .018, x + .052, .222, .021, 'steel', r=.003, lm=0); k.box(x - .040, .191, .0205, x + .040, .216, .0215, 'black', lm=0)
    # on the dining side the chest goes on behind the back, as deep as the leaf board: a dark top, plain doors (the film of 12/2/2023 shows its top alone)
    z0 = D.LV[2] + .01; k.box(P, by - .034, z0 - .012, X1, by, zb - .001, 'redback', r=.004, grain='x', lm=60); k.box(P, 0, z0 + .030, X1, .06, zb - .002, 'joind', lm=0); k.box(P, .06, z0 + .016, X1, by - .034, zb - .002, 'redback', lm=30, skip='zY')
    with k.at(0, 0, z0 + .018, ry=180): n = 5; w = (X1 - P) / n; [kdoor(k, -X1 + i * w, -X1 + (i + 1) * w, .064, by - .038, 0, 'flat', None, 'redback') for i in range(n)]
    k.solid((P, 0, z0 - .01), (X1, by, zb))
    # the white lotus board, up to the ceiling
    W, h = X1 - P, H - top; e = [(0, 0), (W, 0), (W, h), (0, h)]
    with k.at(P, top, 4.10): sawn(k, [e] + list(apart(lotusboard(W, h))), -.009, .009, 'whitecut', lm=44); [k.box(0, y, -.014, W, y + .030, .014, 'whitecut', r=.004, lm=0) for y in (0, h - .030)]
    # the leaf board
    x0, x1, z0, z1 = D.LV; cutframe(k, x0, x1, z0, z1, H, [[(x - .05, y - .05) for x, y in r] for r in leaf(.82, 2.5)], 1, 0., 'leafw', .05, .024, 'leaff')
    k.solid((x0 - .02, 0, z0), (x1 + .02, 2.5, z1)); k.solid((P, 0, zb - .02), (X1, 2.2, zf + .02)); k.solid((P, 0, zf), (.80, 2.2, 4.80))
def nook(k, ph):
    """by 11/2017: a wall beside the front door, behind it the altar, closed towards the sofa by a board of lotus stems"""
    from nhcut import stems
    X, Z = D.HALL[2], D.HALL[3]; x0, z0, z1 = D.NK; w = 'green'
    with k.light(60): face(k, 'N', z0, x0, X, w); face(k, 'S', z1, x0, X, w); face(k, 'W', x0, z0, z1, w)
    skirt(k, 'N', z0, x0, X); skirt(k, 'S', z1, x0, X); skirt(k, 'W', x0, z0 - .01, z1 + .01); k.solid((x0, 0, z0), (X, 2.6, z1))
    a, b, z = D.NP; m = 'nookw'; q = .072; y0 = .30; W = Z - z - 2 * q - .02
    [k.box(a, 0, c, b, D.H, c + q, m, r=.006, grain='y', lm=50) for c in (z, Z - q)]; k.box(a, D.H - .07, z + q, b, D.H, Z - q, m, r=.004, grain='z', lm=30)
    for h0, h1, e in ((0, .075, 0.), (.075, .215, .022), (.215, .255, .006), (.255, y0, .016)): k.box(a + e, h0, z + q, b - e, h1, Z - q, m, r=.004, grain='z', lm=30)
    [k.box(a + .016, y0, c, b - .016, D.H - .07, c + .010, m, r=.003, grain='y', lm=0) for c in (z + q, Z - q - .010)]
    from nhjoin import sawn; from nhcut import apart; M = np.eye(4); M[:3, 0] = 0, 0, 1; M[:3, 2] = -1, 0, 0; M[:3, 3] = (a + b) / 2, y0, z + q + .010; h = D.H - .07 - y0
    with k.at(m=M): sawn(k, [[(0, 0), (W, 0), (W, h), (0, h)]] + list(apart(stems(W, h))), -.010, .010, 'nookb', lm=50)
    k.solid((a - .02, 0, z), (b + .02, 2.6, Z))
