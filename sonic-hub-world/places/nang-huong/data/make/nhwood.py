"""the woodwork the seller left: the slatted screen with its television bench, the sofa's wall, the dining side's wall, the stepped
shelf by the front door; and what replaced the screen in 2017"""
from nhshell import *
def slat_y(k, xs, w, z0, z1, mat, y0=0, y1=None): [k.box(x, y0, z0, x + w, D.H if y1 is None else y1, z1, mat, r=.003, grain='y', lm=40) for x in xs]
SL = [.944 + i * .1537 for i in range(12)]
def glassshelf(k, x0, x1, z0, z1, y, front=1):
    """a glass shelf with a bowed front"""
    n = 10; t = np.linspace(0, 1, n + 1); d = z1 - z0; pts = [(x0, z0), (x1, z0)] + [(x1 - (x1 - x0) * u, z1 - d * .32 * (abs(u * 2 - 1) ** 2.2)) for u in t] if front > 0 else [(x1, z1), (x0, z1)] + [(x0 + (x1 - x0) * u, z0 + d * .32 * (abs(u * 2 - 1) ** 2.2)) for u in t]; k.extrude(pts, y, y + .008, 'greenedge', lm=0, bottom=True)
def screen(k, ph):
    """slats from floor to ceiling, a plank across them, three glass shelves by the pier, the long bench with four drawers (20/8/2013); boarded behind its first slats once an altar stood at its back (4/7/2014, 8/8/2014)"""
    P = D.PIER; m = 'join'; slat_y(k, SL, .062, 3.994, 4.082, m)
    k.box(P[2], 2.20, 4.085, 2.93, 2.262, 4.356, m, r=.004, grain='x'); k.box(P[2], .624, 4.085, P[2] + .045, 2.20, 4.352, m, r=.004, grain='y'); [glassshelf(k, P[2] + .045, .95, 4.10, 4.34, y) for y in (1.035, 1.425, 1.815)]
    k.box(P[2], .562, 4.085, 2.847, .624, 4.525, m, r=.005, grain='x'); k.box(2.785, .068, 4.10, 2.847, .562, 4.52, m, r=.004, grain='y'); k.box(P[2], .068, 4.10, P[2] + .04, .562, 4.50, m, r=.004, grain='y'); k.box(P[2], 0, 4.09, 2.945, .068, 4.566, 'joind', r=.005, grain='x')
    x0, x1, y0, y1, zf = 1.025, 2.215, .068, .392, 4.512; k.box(x0, y0, 4.13, x1, y1, zf - .02, m, r=.003, grain='x', skip='y')
    for i in range(2):
        for j in range(2): a = x0 + i * (x1 - x0) / 2; b = y0 + .012 + j * .152; k.box(a + .003, b, zf - .02, a + (x1 - x0) / 2 - .003, b + .147, zf, 'cabw' if (i, j) == (1, 1) else m, r=.003, grain='x', lm=60); c = a + (x1 - x0) / 4; k.box(c - .06, b + .066, zf, c + .06, b + .082, zf + .022, 'steel', r=.004, lm=0)
    k.box(P[2] + .001, .1, 4.49, P[2] + .002, .12, 4.5, m, lm=0)
    if ph != 'trong':
        k.box(P[2], .624, 3.965, 1.96, D.H, 3.985, 'yboard', r=.002, grain='y'); k.box(P[2], 0, 3.965, 1.96, .624, 3.985, 'yboard', r=.002, grain='y')
    k.solid((P[2], 0, 3.96), (2.95, 2.5, 4.57))
def boxframe(k, x0, y0, x1, y1, z0, z1, t, mat, skip=''):
    'r' in skip or k.box(x0, y0, z0, x0 + t, y1, z1, mat, r=.003, grain='y', lm=40); 'l' in skip or k.box(x1 - t, y0, z0, x1, y1, z1, mat, r=.003, grain='y', lm=40); k.box(x0 + (0 if 'r' in skip else t), y1 - t, z0, x1 - (0 if 'l' in skip else t), y1, z1, mat, r=.003, grain='x', lm=40); k.box(x0 + (0 if 'r' in skip else t), y0, z0, x1 - (0 if 'l' in skip else t), y0 + t, z1, mat, r=.003, grain='x', lm=40)
def sofawall(k, ph):
    """the broad frame round a bare field of wall: a beam on top, a post with two glass shelves, box shelves by the window, a ledge over a slatted dado (22/5/2013, 20/8/2013)"""
    Z = D.HALL[3]; m = 'join'; F = .30, 3.04; f = Z - .13
    k.box(.03, 2.25, f, 3.63, D.H, Z, m, r=.004, grain='x', skip='Y'); k.box(3.385, 0, f, 3.63, 2.25, Z, m, r=.005, grain='y'); k.box(3.05, .92, Z - .035, 3.385, 2.25, Z, 'joind', r=.003, grain='y', skip='z' if 0 else ''); k.box(.03, 0, f, .16, 2.25, Z, m, r=.005, grain='y'); k.box(.16, .92, f + .03, F[0], 2.25, Z, 'joind', r=.003, grain='y')
    for y in (2.05, 2.13, 2.20): k.box(3.383, y, f - .002, 3.632, y + .006, f + .002, 'dark', lm=0); k.box(.028, y, f - .002, .162, y + .006, f + .002, 'dark', lm=0)
    for y in (1.365, 1.795): glassshelf(k, 3.05, 3.40, f - .02, Z - .035, y, front=-1)
    # the two box shelves by the window
    boxframe(k, F[0] - .02, 1.82, 1.25, 2.25, Z - .19, Z, .042, m); boxframe(k, F[0] - .02, 1.41, .75, 1.862, Z - .19, Z, .042, m)
    # the ledge and what is under it: a niche left open at the door's end, slats over the rest
    k.box(.03, .888, f - .015, 3.40, .926, Z, m, r=.005, grain='x'); k.box(2.935, 0, f + .01, 3.0, .888, Z, m, r=.003, grain='y'); k.box(3.0, .44, f + .01, 3.385, .47, Z, m, r=.003, grain='x'); k.box(3.0, 0, f + .01, 3.385, .44, f + .03, m, grain='x'); k.box(.16, 0, Z - .02, 2.935, .888, Z, 'joind', grain='x')
    for i in range(11): y = .03 + i * .078; k.box(.16, y, f + .045, 2.935, y + .058, Z - .02, m, r=.006, grain='x', lm=30)
    if ph == 'n19' or ph == 'n23':                                                  # small spots let into the beam's foot
        for x in (.75, 1.7, 2.65): k.cyl((x, 2.249, Z - .065), (x, 2.244, Z - .065), .032, 'steel', n=16); k.disc(0, 0, 'white') if 0 else None; k.cyl((x, 2.2445, Z - .065), (x, 2.243, Z - .065), .022, 'down', n=14); k.lamp('down', 0, (x, 2.22, Z - .065), r=.02)
    k.box(3.45, 1.41, f - .022, 3.50, 1.56, f, 'pl#f0f0ec', r=.006, lm=0); k.box(3.458, 1.52, f - .024, 3.492, 1.55, f - .022, 'pl#9fb0a8', lm=0)              # the air conditioner's remote in its holder, the switches
    k.box(3.42, 1.26, f - .012, 3.54, 1.33, f, 'pl#eeeeea', r=.004, lm=0); [k.box(3.43 + i * .026, 1.275, f - .015, 3.45 + i * .026, 1.315, f - .012, 'pl#e2e2de', lm=0) for i in range(4)]; k.box(3.434, 1.305, f - .0155, 3.446, 1.311, f - .015, 'led', lm=0)
    k.box(3.44, .30, f - .01, 3.56, .37, f, 'pl#eeeeea', r=.004, lm=0)
def diningwall(k, ph):
    """the like on the dining side, smaller: a two-stepped beam, a post with glass shelves, a ledge over a slatted dado"""
    m = 'join'; k.box(.0, 2.28, 0, 2.22, D.H, .12, m, r=.004, grain='x', skip='Yz'); k.box(0, 2.20, 0, 2.38, 2.28, .20, m, r=.005, grain='x', skip='z'); k.box(0, 0, 0, .24, 2.2, .10, m, r=.004, grain='y', skip='z'); k.box(.24, .95, 0, .78, 2.2, .035, 'joind', r=.003, grain='y', skip='z'); k.box(.70, 0, 0, .78, 2.2, .06, m, r=.003, grain='y', skip='z')
    [glassshelf(k, .24, .74, .035, .20, y) for y in (1.37, 1.80)]; k.box(.0, .915, 0, 2.40, .95, .25, m, r=.005, grain='x', skip='z'); k.box(.78, 0, 0, 2.09, .915, .02, 'joind', grain='x', skip='z')
    for i in range(11): y = .03 + i * .080; k.box(.78, y, .02, 2.09, y + .06, .06, m, r=.006, grain='x', lm=30)
    k.box(.24, 0, 0, .70, .915, .03, m, grain='y', skip='z')
    for x, y, w in ((1.30, 1.33, .12), (2.12, 1.33, .12)): k.box(x, y, 0, x + w, y + .075, .01, 'pl#eeeeea', r=.004, lm=0)
    k.box(.05, 1.60, .10, .085, 1.70, .125, 'pl#eceae0', r=.004, lm=0); k.box(.03, 1.32, .10, .11, 1.40, .11, 'pl#eeeeea', r=.004, lm=0)
def stepshelf(k):
    """the stepped shelf of boxes in the corner by the front door, gone once they moved in (22/5/2013)"""
    Z = D.HALL[3]; z0, z1 = Z - .25, Z; m = 'join'; t = .022; v = lambda x, y0, y1: k.box(x, y0, z0, x + t, y1, z1, m, r=.002, grain='y', lm=40); h = lambda x0, x1, y: k.box(x0, y, z0, x1, y + t, z1, m, r=.002, grain='x', lm=40)
    X = D.HALL[2]; a, b, c, d, e, f, g = X - .02, 6.79, 6.33, 5.90, 5.50, 5.10, 4.70; v(a - t, .06, 1.97); v(b, .06, 1.19); v(c, .06, 1.97); h(c, a, 1.95); h(e, a, 1.60) ; h(c - .02, a, .78); h(d, b + t, 1.17); v(d, 1.17, 1.97); h(e, d + t, 1.95); v(e, 1.15, 1.97); v(d, .42, .80); h(d, c, .78); h(e, d, .42); v(e, .06, .44); h(e, a, .04); h(g, e + t, 1.15); v(f, 1.15, 1.97); h(g, f, 1.95); v(g, 1.15, 1.97); h(g, e, 1.60); k.box(e, 0, z0 + .02, a, .04, z1, 'joind', grain='x'); k.solid((e, 0, z0), (a, 1.97, z1))
def openwork(k, x, z0, z1, H, foot=.78):
    """a post-and-rail frame from floor to ceiling, boards below, the openwork board above; its faces look along x"""
    m = 'join'; w = .07; t = .035; [k.box(x - t, 0, z, x + t, H, z + w, m, r=.004, grain='y', lm=40) for z in (z0, z1 - w)]; [k.box(x - t, a, z0 + w, x + t, b, z1 - w, m, r=.004, grain='z', lm=40) for a, b in ((0, .08), (foot - .06, foot + .02), (H - .08, H))]; k.box(x - t + .008, .08, z0 + w, x + t - .008, foot - .06, z1 - w, m, lm=40, grain='y')
    a, b, y0, y1 = z0 + w, z1 - w, foot + .02, H - .08; k.quad((x + .009, y0, b), (x + .009, y0, a), (x + .009, y1, a), (x + .009, y1, b), 'lotuscut', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60); k.quad((x - .009, y0, a), (x - .009, y0, b), (x - .009, y1, b), (x - .009, y1, a), 'lotuscut', uv=[[1, 0], [0, 0], [0, 1], [1, 1]], lm=60); k.solid((x - .05, 0, z0), (x + .05, 2.5, z1))
def tvunit(k, ph):
    """what took the slatted screen's place in 1/2017: a niche in the corner by the pier, a boarded back with one long shelf, a low cupboard, the openwork at its end"""
    m = 'join'; P = D.PIER[2]; zb = 3.98; X1 = 2.60
    if ph == 'n23':
        with k.at(1.82, 0, 3.84, ry=10): k.box(-.45, 0, -.16, .45, 2.0, .16, 'redw', r=.004, grain='y', lm=60); k.solid((-.45, 0, -.16), (.45, 2., .16))
        return
    k.box(P, 0, zb - .02, X1, 2.12, zb, m, r=.003, grain='y', lm=60)
    # the corner niche: its front runs aslant
    o = [(P, zb), (1.12, zb), (1.12, 4.42), (P, 4.72)]; [k.extrude(o, y, y + .025, m, lm=40, bottom=True) for y in (.70, 2.095)]; k.extrude([(P + .02, zb), (1.10, zb), (1.10, 4.38), (P + .02, 4.67)], .06, .70, m, lm=40, top=False); k.extrude(o, 0, .06, 'joind', lm=0); k.box(P, .725, zb, P + .02, 2.095, 4.70, 'joind', lm=40, grain='y'); k.box(1.10, .725, zb, 1.12, 2.095, 4.42, m, lm=40, grain='y'); k.quad((P + .02, .725, zb + .003), (1.10, .725, zb + .003), (1.10, 2.095, zb + .003), (P + .02, 2.095, zb + .003), 'joind', lm=30)
    a, b = np.array([P + .02, 4.67]), np.array([1.10, 4.38]); d = b - a; L = np.linalg.norm(d); 
    from nhkitchen import kdoor
    with k.at(a[0], 0, a[1], ry=math.degrees(math.atan2(-d[1], d[0]))): kdoor(k, .01, L - .01, .08, .69, 0, 'solid', 1, m)
    # the low cupboard and the shelf
    k.box(1.12, 0, zb, X1, .06, 4.44, 'joind', lm=0); k.box(1.12, .42, zb, X1, .455, 4.50, m, r=.005, grain='x', lm=60); k.box(1.12, .06, zb, 1.14, .42, 4.46, m, lm=30); [k.box(x, .06, zb, x + .02, .42, 4.46, m, lm=30) for x in (1.58, 2.10, 2.58)]; k.box(1.60, .23, zb, 2.10, .245, 4.42, m, lm=30); k.box(1.60, .06, zb, 2.10, .075, 4.44, m, lm=30); k.box(1.12, 1.84, zb, X1, 1.865, 4.20, m, r=.003, grain='x', lm=40); k.box(1.12, 2.095, zb - .02, X1, 2.12, 4.24, m, r=.004, grain='x', lm=40)
    with k.at(0, 0, 4.45): kdoor(k, 1.14, 1.58, .07, .415, 0, 'solid', 1, m); kdoor(k, 2.12, 2.58, .07, .415, 0, 'solid', -1, m)
    openwork(k, 2.655, 3.955, 4.60, D.H); k.solid((P, 0, 3.95), (X1, 2.2, 4.7))
def nook(k, ph):
    """by 11/2017: a wall beside the front door, behind it the altar, closed towards the sofa by a second openwork board"""
    X, Z = D.HALL[2], D.HALL[3]; z0, z1 = 6.60, 6.70; x0 = 5.98; w = 'green'
    with k.light(60): face(k, 'N', z0, x0, X, w); face(k, 'S', z1, x0, X, w); face(k, 'W', x0, z0, z1, w)
    skirt(k, 'N', z0, x0, X); skirt(k, 'S', z1, x0, X); skirt(k, 'W', x0, z0, z1); k.solid((x0, 0, z0), (X, 2.6, z1))
    if ph == 'n19': openwork(k, 6.02, 7.56, Z, D.H, .70)
