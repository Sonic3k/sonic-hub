"""The school's rooms: the cream one of 22 April 2009, the green one as it was on 4 February 2010 and on 28 August 2012, the floor above with 225, its corridor and the
canteen (February and April 2009; 28 February 2012). Each is drawn to its pictures; the canteen and the stair's head also lie where they were (plan.py says what is measured)."""
from parts import *; import seats as S, green as G
from ground import fits, outer, hull, veil, tiles_ as tiles, CR
from plan import R1, R2, U, T, H, UP, X0, X1, Z1
DZ = .15
LIME = lambda h=H: [(0, .9, 'dado'), (.9, 1.08, 'greyband'), (1.08, h, 'lime')]
WAIN = lambda h=H: [(0, 1.1, 'darkboard'), (1.1, 1.14, 'mahd'), (1.14, h, 'creamw')]
CANT = lambda h=H: [(0, .92, 'orange'), (.92, 1.08, 'greyband'), (1.08, h, 'white2')]
def pier(k, x0, z0, x1, z1, rows, skip=''):
    for y0, y1, m in rows: block(k, x0, z0, x1, z1, m, y0, y1, skip, solid=False)
    k.solid((x0, 0, z0), (x1, rows[-1][1], z1))
def lid(k, x0, z0, x1, z1, y0=-.25, y1=3.5, holes={}, m='shell', t=.02):
    """the building round a room, for the light alone; holes: by the wall they are in (N: the one on the north)"""
    for w, f, c, a0, a1 in (('N', 'S', z0 - t, x0 - t, x1 + t), ('S', 'N', z1 + t, x0 - t, x1 + t), ('W', 'E', x0 - t, z0 - t, z1 + t), ('E', 'W', x1 + t, z0 - t, z1 + t)): face(k, f, c, a0, a1, m, holes.get(w, ()), y0, y1, lm=0, step=1.6)
    veil(k, x0 - t, z0 - t, x1 + t, z1 + t, m, y1, up=False); veil(k, x0 - t, z0 - t, x1 + t, z1 + t, m, y0)
def sheets(k, side, c, wins, y0, y1, mat, seed=1, z=.07):
    """upright blinds, one after another before a window: (a0, a1, share drawn aside) each"""
    f = 1 if side in 'SW' else -1
    with along(k, side, 0, c):
        for i, (a0, a1, o) in enumerate(wins):
            with k.at(min(f * a0, f * a1), 0, z): blinds(k, a1 - a0, y1, y0, o, seed + i, mat, 7)
def on(k, side, a, c, y, tilt=0): return k.at(*((a, y, c) if side in 'NS' else (c, y, a)), ry={'S': 0, 'N': 180, 'E': 90, 'W': -90}[side], rx=tilt)
def projector(k, top):
    """on its pole under the ceiling, y 0 its foot, looking to +z"""
    k.box(-.16, 0, -.13, .16, .10, .13, 'acwhite', r=.02, lm=0); k.cyl((.06, .05, .13), (.06, .05, .15), .034, 'blacksteel', n=14); k.cyl((0, .1, 0), (0, top, 0), .022, 'acwhite', n=10); k.box(-.07, top - .01, -.07, .07, top, .07, 'acwhite', lm=0); k.tube([(.1, .06, -.13), (.12, .02, -.2), (.03, .3, -.1), (.02, top, -.03)], .004, 'blacksteel', n=5)
def foam(k, n=15, w=1.5, d=.95, t=.030, seed=3):
    """mats of blue foam thrown one on another"""
    g = R(seed)
    for i in range(n):
        a, sx, sz, sag = math.radians(g.normal(0, 3.5)), g.normal(0, .05), g.normal(0, .025), g.uniform(.01, .03) * min(1, i / 6); y = i * (t + .002); c, s = math.cos(a), math.sin(a); f = lambda e: (lambda u, v: ((lambda x, z: np.stack([x * c + z * s + sx, y + e * t - sag * (2 * u - 1) ** 2 * (2 * u - 1 > 0) + .002 * np.sin(u * 40 + i), -x * s + z * c + sz]))((u - .5) * w, (.5 - v) * d)))
        k.sheet(f(1), 14, 3, 'matblue#%s' % ['ffffff', 'dff2f7', 'c9e6f0'][i % 3], lm=0); P = [np.asarray(f(e)(np.linspace(0, 1, 15), np.full(15, 0.))).T for e in (0, 1)]; k.net(np.array(P), 'matblue#9fd6e6', lm=0); k.net(np.array([[f(e)(np.array([q]), np.array([v]))[:, 0] for v in (0., 1.)] for e in (0, 1) for q in (1.,)]), 'matblue#8fc9dc', lm=0); k.net(np.array([[f(e)(np.array([0.]), np.array([v]))[:, 0] for v in (1., 0.)] for e in (0, 1)]), 'matblue#8fc9dc', lm=0)
def cap(k): k.lathe([(.088, 0), (.09, .03), (.08, .075), (.05, .105), (.004, .118)], 'pa#e8641c', 18); k.sheet(lambda u, v: np.stack([(u - .5) * .17, .008 - .02 * (2 * u - 1) ** 2, .07 + v * .085 * (1 - .6 * (2 * u - 1) ** 2)]), 8, 3, 'pa#d65614', lm=0, two=True)
def chairs(k, spots, mat='teal', seed=1, f=S.tealchair, solid=.24):
    """spots: (x, z, looking)"""
    g = R(seed)
    for x, z, a in spots:
        with k.at(x + g.normal(0, .015), 0, z + g.normal(0, .015), ry=a + g.normal(0, 3.5)): f(k, mat) if f is S.tealchair else f(k); solid and k.solid((-solid, 0, -solid), (solid, .85, solid))
def phong():
    """a room without desks: chairs along its walls, what was cleared away piled under the window"""
    k = Kit(lm=32, small=.05); x0, x1 = R1.X; z0, z1 = R1.Z; xd = R1.DOOR; w = 1.3; win = (x0 + .95, x0 + 3.55); lid(k, x0 - .35, z0 - .35, x1 + .1, z1 + DZ, holes={'N': [(win[0] - .1, win[1] + .1, .9, 3.0)]})
    face(k, 'N', z1 + .8, xd - 1.4, xd + 1.4, 'litcream', y0=0, y1=H, lm=0, step=1.2)
    plane(k, x0, z0, x1, z1, 'greytile', o=(x1, z1)); la = [(x, z) for x in (x0 + 1.2, x1 - 1.1) for z in (z0 + 1.6, z0 + 4.2, z0 + 6.8)]; fits(k, x0, z0, x1, z1, la, w=1.2, l=.6, o=(x0, z0))
    outer(k, 'S', z0, x0, x1, [(*win, 1.0, 2.9)], CR, blinds_=False, cols=3, trans=1.55); sheets(k, 'S', z0, [(win[0] - .05, sum(win) / 2 - .02, 0), (sum(win) / 2 + .02, win[1] - .28, 0), (win[1] - .12, win[1] + .05, 0)], .95, 2.95, 'blindt', 3)
    k.quad((x1 - .3, 0, z0), (x1, 0, z0 + .3), (x1, H, z0 + .3), (x1 - .3, H, z0), CR, lm=24)
    face(k, 'E', x0, z0, z1, CR); face(k, 'W', x1, z0, z1, CR); face(k, 'N', z1, x0, x1, CR, [(xd - w / 2, xd + w / 2, 0, 2.17)]); block(k, x1 - .26, z0 + 3.35, x1, z0 + 3.85, CR); block(k, x1 - .5, z1 - .34, x1, z1, CR)
    for s, c, a, b, g_ in (('E', x0, z0, z1, ()), ('W', x1, z0 + .3, z1 - .34, [(z0 + 3.33, z0 + 3.87)]), ('N', z1, x0, x1 - .5, [(xd - w / 2 - .02, xd + w / 2 + .02)]), ('W', x1 - .26, z0 + 3.35, z0 + 3.85, ()), ('N', z0 + 3.35, x1 - .26, x1, ()), ('S', z0 + 3.85, x1 - .26, x1, ())): skirt(k, s, c, a, b, g_)
    k.solid((x0 - .2, 0, z0), (x0, H, z1)); k.solid((x1, 0, z0), (x1 + .2, H, z1)); k.solid((x0, 0, z1), (xd - w / 2, H, z1 + DZ)); k.solid((xd + w / 2, 0, z1), (x1, H, z1 + DZ))
    with on(k, 'N', xd - 2.1, z1, 1.0): S.whiteboard(k, 2.0, 1.2)
    for s, a, c in (('W', z0 + 2.95, x1), ('E', z0 + 4.4, x0)):
        with on(k, s, a, c, 2.72, 14): speaker(k)
    with k.at((x0 + x1) / 2 + .1, H, z0 + 3.5): wallfan(k, 25)
    with k.at((x0 + x1) / 2, 2.62, z0 + 5.4, ry=0): projector(k, H - 2.62)
    # desks one on another, the mats on them; a table with its legs in the air; the bags of the day
    zr = z0 + .42
    for x in (x0 + .68, x0 + 1.9):
        for y in (0, .755):
            with k.at(x, y, zr, ry=0): S.desk(k)
    with k.at(x0 + 1.05, 1.51, zr): foam(k)
    for x in (x0 + 3.1,):
        with k.at(x, 0, zr): S.desk(k, 1.2)
        with k.at(x + .05, .755 + .74, zr + .02, rz=180): S.table(k, 1.5, .5, .74)
    for x, z, a, c in ((x0 + 2.75, zr + .04, 10, '1b1c20'), (x0 + 3.2, zr - .02, -20, 'e2622a'), (x0 + 3.55, zr + .05, 30, '202226')):
        with k.at(x, .76, z, ry=a): S.backpack(k, c, '1d1f24', int(x * 10) % 7)
    with k.at(x0 + 3.68, 1.49, zr + .24, rz=12): cap(k)
    k.solid((x0, 0, z0), (x0 + 3.9, 1.6, z0 + .72))
    chairs(k, [(x0 + .55 + i * .53, z0 + 1.12, 0) for i in range(7)] + [(x1 - .42, z0 + 1.35 + i * .55, -90) for i in range(4)] + [(x1 - .42, z0 + 4.25 + i * .55, -90) for i in range(6)] + [(x0 + .42, z0 + 1.9 + i * .56, 90) for i in range(10)] + [(xd - 1.55, z1 - .5, 180), (xd - 2.15, z1 - .52, 186)], seed=4)
    for x, z, a, c in ((x1 - .95, z0 + 3.0, 40, '26282c'), (x0 + 1.0, z0 + 5.1, -70, '4a4a3a'), (x1 - .9, z0 + 6.1, 15, 'e2622a')):
        with k.at(x, 0, z, ry=a): S.backpack(k, c, '1d1f24', int(z * -7) % 9)
    for i, (x, z, a, c) in enumerate(((x1 - .42, z0 + 1.9, 12, 'efe08a'), (x1 - .4, z0 + 4.8, -20, '9fd0e8'), (x0 + 1.6, z0 + 1.1, 25, 'efe08a'), (x0 + .44, z0 + 4.15, 80, '9fd0e8'))):
        with k.at(x, .478, z, ry=a): k.quad((-.105, 0, .07), (.105, 0, .07), (.105, 0, -.07), (-.105, 0, -.07), 'pa#' + c, lm=0)
    return k
def cloth(k, w, d, h, mat='tablecloth', drop=.62, seed=1):
    """a table under a cloth that hangs almost to the floor"""
    plane(k, -w / 2, -d / 2, w / 2, d / 2, mat, h, lm=30)
    for a, b, L in ((0, d / 2, w), (180, d / 2, w), (90, w / 2, d), (-90, w / 2, d)):
        with k.at(ry=a):
            n = max(3, int(L * 5)); m = n * 6; u = np.linspace(0, 1, m + 1); rows = [np.stack([(u - .5) * L, np.full(m + 1, h - drop * (1 - v)), b + .004 + .022 * (1 - v) ** .7 * (1 + np.sin(u * n * 2 * np.pi + seed)) * .5], 1) for v in np.linspace(0, 1, 5)]; k.net(np.array(rows), mat, two=True, lm=0)
def bouquet(k, seed=1, c=('f0c81e', 'f6dc4a', 'e9b312')):
    """yellow orchids and sword leaves in orange paper, lying"""
    g = R(seed); k.sheet(lambda u, v: np.stack([(.02 + .15 * v) * np.cos(u * 2 * np.pi) * (1 + .10 * np.sin(u * 14 * np.pi) * v), .02 + .36 * v, (.02 + .15 * v) * np.sin(u * 2 * np.pi) * (1 + .10 * np.sin(u * 14 * np.pi) * v)]), 28, 4, 'pa#e8641c', two=True, lm=0); it = []
    for i in range(46): a = i * 2.4; r = .15 * math.sqrt((i + .5) / 46); k.ball(math.cos(a) * r, .38 + .10 * (1 - (r / .15) ** 2) + g.normal(0, .015), math.sin(a) * r, g.uniform(.014, .024), 'pl#' + c[i % len(c)], 7, 5)
    for i in range(11): a = i * 2.4 + 1; d = nrm(np.array([math.cos(a) * .35, 1, math.sin(a) * .35])); it.append((np.array([math.cos(a) * .05, .34, math.sin(a) * .05]), d, np.array([math.cos(a), .2, math.sin(a)]), g.uniform(.28, .40), .022, .25))
    G.leaves(k, it, 'dracaena', 4, 'strap', .2)
def bottle(k): k.lathe([(.03, 0), (.032, .01), (.032, .13), (.014, .165), (.013, .185)], 'wpane', 12); k.lathe([(.0322, .05), (.0322, .10)], 'pa#3f8fd0', 12); k.cyl((0, .183, 0), (0, .2, 0), .0145, 'pl#2f7fd0', n=10)
def lop(defence=False):
    """the green room: lime above, a band of grey, dark green below; the board to the west, windows to the north, the door by the board"""
    k = Kit(lm=30, small=.05); x0, x1 = R2.X; z0, z1 = R2.Z; xd = R2.DOOR; w = 1.3; W_ = [(x0 + 1.35, x0 + 4.85, 1.1, 2.95), (x0 + 5.3, x0 + 7.55, 1.1, 2.95)]; rows = LIME(); lid(k, x0 - .1, z0 - .35, x1 + .1, z1 + DZ, holes={'N': [(a - .1, b + .1, 1., 3.05) for a, b, *_ in W_]}); face(k, 'N', z1 + .8, xd - 1.4, xd + 1.4, 'litcream', y0=0, y1=H, lm=0, step=1.2)
    plane(k, x0, z0, x1, z1, 'greytile', o=(x0, z1)); fits(k, x0, z0, x1, z1, [(x, z) for x in (x0 + 2.0, x0 + 4.8, x0 + 7.6) for z in (z1 - 1.7, z0 + 1.7)], w=1.2, l=.6, o=(x0, z0))
    outer(k, 'S', z0, x0, x1, W_, 'lime', rows=rows, blinds_=False, sk='greyskirt', cols=4, trans=2.35); m = (W_[0][0] + W_[0][1]) / 2; sheets(k, 'S', z0, [(W_[0][0] - .05, m - .1, .0), (m + .05, W_[0][1] + .05, .0), (W_[1][0] - .05, W_[1][1] + .05, .06)], 1.06, 3.0, 'blindp', 8)
    bands(k, 'E', x0, z0, z1, rows); bands(k, 'W', x1, z0, z1, rows); bands(k, 'N', z1, x0, x1, rows, [(xd - w / 2, xd + w / 2, 0, 2.17)]); pier(k, x1 - .3, z1 - 3.3, x1, z1 - 2.8, rows, 'E'); pier(k, x0 + 7.65, z0, x0 + 8.05, z0 + .22, rows, 'N')
    for s, c, a, b, g_ in (('E', x0, z0, z1, ()), ('W', x1, z0, z1, ((z1 - 3.32, z1 - 2.78),)), ('N', z1, x0, x1, [(xd - w / 2 - .02, xd + w / 2 + .02)])): skirt(k, s, c, a, b, g_, mat='greyskirt')
    k.solid((x0 - .2, 0, z0), (x0, H, z1)); k.solid((x1, 0, z0), (x1 + .1, H, z1)); k.solid((x0, 0, z1), (xd - w / 2, H, z1 + DZ)); k.solid((xd + w / 2, 0, z1), (x1, H, z1 + DZ))
    with on(k, 'E', z1 - 2.4, x0, 2.79 if defence else 2.66): clock(k, .15, (10, 25) if defence else (11, 58))
    with on(k, 'E', z1 - 4.4, x0, 3.0): 
        with k.at(0, 0, .06): S.slidescreen(k, 1.8, 1.35)
    if not defence:
        with on(k, 'E', z1 - 2.65, x0, 1.22): S.whiteboard(k, 3.6, 1.2)
    with on(k, 'S', x0 + .55, z0, 2.62, 14): speaker(k)
    with on(k, 'W', z0 + .35, x1, 2.62, 14): speaker(k)
    with on(k, 'S', x0 + 8.55, z0, 2.62): S.screenbox(k, .95)
    for x in (x0 + 3.4, x0 + 6.4):
        with k.at(x, H, (z0 + z1) / 2): wallfan(k, 40 + x * 30)
    with k.at(x0 + 3.9, 2.62, (z0 + z1) / 2 - .6, ry=-90): projector(k, H - 2.62)
    with on(k, 'W', z1 - 1.4, x1, 0): picture(k, .42, .30, 'house2', 2.12, .02, 'brass')
    with on(k, 'W', z1 - 3.05, x1 - .3, 0): picture(k, .20, .30, 'nosmoking', 1.72, .008, 'mahd')
    with on(k, 'N', xd - .0 + 1.05, z1, 1.18): k.box(-.045, 0, 0, .045, .075, .012, 'white', r=.004, lm=0)
    with on(k, 'E', z0 + .75, x0, .97): k.box(-.06, 0, 0, .06, .075, .012, 'white', r=.004, lm=0)
    if not defence:
        with k.at(x0 + 1.05, 0, z0 + .95, ry=90): S.desk(k, 1.2, .55); k.solid((-.6, 0, -.3), (.6, 1., .3))
        with k.at(x0 + 1.0, .755, z0 + .9, ry=-95): S.pcset(k)
        chairs(k, [(x0 + .5, z0 + 1.0, 80)], seed=2); g = R(6); tb = [(x, z) for x in (x0 + 3.55, x0 + 5.0, x0 + 6.45, x0 + 7.85) for z in (z1 - .95, z1 - 2.15, z0 + 2.15, z0 + .95)]
        for x, z in tb:
            with k.at(x, 0, z, ry=-90): S.desk(k)
        for x in sorted({q[0] for q in tb}): k.solid((x - .25, 0, z1 - 2.75), (x + .25, .8, z1 - .35)); k.solid((x - .25, 0, z0 + .35), (x + .25, .8, z0 + 2.75))
        chairs(k, [(x + .55 + g.uniform(0, .14), z + s * .3, -90 + g.normal(0, 7)) for x, z in tb for s in (1, -1)], seed=9, solid=.2)
        for x, z, a, c in ((x0 + 5.0, z0 + 2.2, 20, 'e2622a'), (x0 + 6.45, z0 + .9, -30, '1f2126'), (x0 + 7.9, z1 - .9, 60, '1f2126')):
            with k.at(x, .757, z, ry=a): S.backpack(k, c, '1b1d22', int(z * 7) % 5)
        for x, z, a, c in ((x0 + 6.4, z1 - 2.3, 10, 'c8322c'), (x0 + 6.5, z1 - 2.05, -14, '3a7fb8'), (x0 + 5.0, z1 - .8, 80, 'c8322c'), (x0 + 3.5, z0 + 2.0, -75, 'c8322c')):
            with k.at(x, .757, z, ry=a): S.book(k, .21, .28, .012, c)
        for x, z, a in ((x0 + 6.45, z1 - .75, 88), (x0 + 5.0, z1 - 2.2, 95), (x0 + 3.55, z1 - 1.0, 84), (x0 + 7.85, z0 + 2.2, 92)):
            with k.at(x, .757, z, ry=a): S.openbook(k)
        return k
    # 28 August 2012: a step of board along the wall, the banner, the council's table under orange cloth
    s0, s1 = z1 - 4.55, z1 - .95; k.box(x0, 0, s0, x0 + 1.35, .4, s1, 'stagewood', lm=34, skip='yx', grain='z'); k.box(x0, .4, s0 - .01, x0 + 1.365, .415, s1 + .01, 'stagewood', lm=34, skip='yx', grain='z'); k.solid((x0, 0, s0), (x0 + 1.36, .41, s1))
    with on(k, 'E', z1 - 2.36, x0 + .10, .78): picture(k, 3.24, 1.835, 'banner', 0, .03, 'white')
    with k.at(x0 + 1.05, 0, z0 + .85, ry=80): S.lectern(k); k.solid((-.42, 0, -.3), (.42, 1.2, .3))
    with k.at(x0 + .45, 0, z1 - .4): k.lathe([(.12, 0), (.15, .34), (.155, .36), (.13, .42), (.02, .45)], 'pl#2f9d94', 18); k.solid((-.16, 0, -.16), (.16, .5, .16))
    xt = x0 + 3.9
    for i, z in enumerate((z1 - 1.55, z1 - 3.0, z1 - 4.45)):
        with k.at(xt, 0, z, ry=-90): cloth(k, 1.42, .6, .76, seed=i)
        with k.at(xt - .05, .762, z + .3): bottle(k)
        with k.at(xt - .08, .762, z + .42): k.lathe([(.026, 0), (.03, .10), (.029, .10), (.024, .005)], 'wpane', 14)
        for d, c in ((-.25, 'f4f4ee'), (.05, 'f0f0ea')):
            with k.at(xt + .06, .762, z + d, ry=88 + d * 30): S.book(k, .21, .297, .008, c)
    k.solid((xt - .3, 0, z1 - 5.2), (xt + .3, .8, z1 - .8)); chairs(k, [(xt + .62, z1 - .95 - i * .72, -90) for i in range(6)], seed=3, solid=.2)
    with k.at(xt - .08, .79, z1 - 3.62, rz=88, ry=35): bouquet(k, 2)
    chairs(k, [(x0 + 5.95 + j * .92, z1 - .6 - i * .56 - (.55 if i > 3 else 0), -90) for j in range(4) for i in range(8)], seed=11, solid=.2)
    for x, z, c in ((x0 + 6.0, z1 - 1.72, 'c03a70'), (x0 + 6.9, z1 - 4.0, '1f2126')):
        with k.at(x, .475, z, ry=70): S.backpack(k, c, '2a2a30', 4)
    return k
# ── the floor above: 4 m over the ground floor ──
LAMPS_ = (-16.45, -14.23, -10.48, -8.08, -5.68, -3.28, -.88, 1.52, 3.92, 6.32, 8.72, 11.12); OFF_ = {(8.14, -.88), (8.14, -5.68)}      # the canteen's rows of lamps, 2.40 m apart; two were out on 28 February 2012
def hat(k, x, z, h=U.H): k.lamp('panel', 1, (x - .55, h - .02, z - .28), (1.1, 0, 0), (0, 0, .56))      # (a lamp of the next room, for the light alone)
def vent(k):
    """a black louvre high on a wall"""
    k.box(-.10, 0, 0, .10, .34, .03, 'speaker', r=.004, lm=0); [k.box(-.09, .03 + i * .06, .028, .09, .06 + i * .06, .045, 'pl#2b2d31', lm=0) for i in range(5)]
def jambs(k, side, c0, c1, a0, a1, h, mat):
    """the sides and the head of an opening in a wall that runs from c0 to c1 in depth"""
    if side in 'NS': face(k, 'E', a0, c0, c1, mat, y1=h); face(k, 'W', a1, c0, c1, mat, y1=h); plane(k, a0, c0, a1, c1, mat, h, up=False)
    else: face(k, 'S', a0, c0, c1, mat, y1=h); face(k, 'N', a1, c0, c1, mat, y1=h); plane(k, c0, a0, c1, a1, mat, h, up=False)
def head(k):
    """where the stair comes up, behind the canteen's glass door: its well, the next flight (shut), a passage north to a bright window with a palm, a recess with a door under a second sign to the way out (13 February 2009)"""
    x0, z0, x1, z1 = U.LOB; h = U.H; xa, xb, xc = T.XS; za, zb, zc, zd = T.ZS; n0, nz, n1 = U.NC; e0, ez, e1 = U.EX; org = (8.074, -21.293); d0, a_, b_, d1 = U.DOOR2; hd = 2.12
    for r in ((x0, z0, x1, z1), (xc, zc, x0, z1), (xc, za, x0, zb)): plane(k, *r, 'diag', o=org)
    for r in ((n0, nz, n1, z0), (e0, ez, e1, z0)): plane(k, *r, 'greytile', o=(n0, z0))
    plane(k, x0, z0, x1, z1, 'plaster', h, up=False); [spot(k, x, z, h) for x in (3.0, 4.9, 6.8) for z in (-22.6, -20.8, -19.0)]; [plane(k, xc, a, x0, b, 'plaster', UP - .3, up=False) for a, b in ((za, zb), (zc, z1))]; [face(k, 'W', x0, a, b, 'plaster', y0=h, y1=UP - .3) for a, b in ((za, zb), (zc, z1))]; [face(k, 'W', xc, za, zb, 'plaster', y0=y - .3, y1=y - .2, lm=13) for y in (0, UP)]
    fits(k, n0, nz, n1, z0, [((n0 + n1) / 2, z) for z in (-25.4, -28.2, -31.0, -33.8)], h, .6, 1.2, (n0, z0)); fits(k, e0, ez, e1, z0, [((e0 + e1) / 2, -24.8)], h, 1.2, .6, (e0, z0))
    face(k, 'S', z0, x0, x1, CR, [(n0, n1, 0, h), (e0, e1, 0, 2.45)], y1=h); face(k, 'W', x1, z0, z1, CR, y1=h); face(k, 'E', x0, zb, zc, CR, y1=h); k.solid((x0, 0, z0 - .2), (n0, h, z0)); k.solid((e1, 0, z0 - .2), (x1 + .1, h, z0)); k.solid((x1, 0, z0), (x1 + .1, h, z1)); k.solid((n1, 0, nz), (e0, h, z0))
    face(k, 'N', z1, x0, x1, CR, [(d0, d1, 0, hd)], y1=h); jambs(k, 'N', z1, U.END, d0, d1, hd, CR); k.solid((x0 - .7, 0, z1), (d0, h, U.END)); k.solid((d1, 0, z1), (x1, h, U.END)); plane(k, d0, z1, d1, U.END, 'greytile', .001, o=(n0, z0))
    glass(k, 'N', z1 + .06, d0, d1, joints=[a_, b_], doors=[(a_, b_, 0, 82)], y1=hd - .05, H=hd - .08, up=.0)
    for s, c, a, b, g_ in (('S', z0, x0, x1, [(n0, n1), (e0, e1)]), ('W', x1, z0, z1, ()), ('E', x0, zb, zc, ()), ('N', z1, x0, x1, [(d0, d1)])): skirt(k, s, c, a, b, g_, mat='mahd')
    # the passage along the wing's outer wall: windows on the yard to the west, rooms to the east, a tall palm where it begins and one before its far window
    dn = [(-28.4, 'no203'), (-32.6, 'no205')]; w = 1.3; face(k, 'W', n1, nz, z0, CR, [(z - w / 2, z + w / 2, 0, 2.17) for z, _ in dn], y1=h); [door2(k, 'W', z, n1, .15, w, kind='u', number=n) for z, n in dn]; skirt(k, 'W', n1, nz, z0, [(z - w / 2 - .02, z + w / 2 + .02) for z, _ in dn], mat='mahd')
    outer(k, 'E', n0, nz, z0, [(a, b, .9, 2.7) for a, b in U.WP], CR, h, blinds_=False, sk='mahd', cols=3, trans=2.05); outer(k, 'S', nz, n0, n1, [(n0 + .2, n1 - .2, .9, 2.7)], CR, h, blinds_=False, sk='mahd', cols=2, trans=2.05)
    for x, z, s_, sd in ((n1 - .34, nz + .42, 1.35, 5), (n0 + .34, z0 - .55, 1.55, 11)):
        with k.at(x, 0, z): y = G.pot(k, .2, .36, 'potw', 'tall'); G.marginata(k, s_, sd, y, 3); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
    # the recess in its rose paint, its flush door, a paper on it; the small white table
    P = 'rose'; face(k, 'E', e0, ez, z0, P, y1=h); face(k, 'W', e1, ez, z0, P, y1=h); face(k, 'S', ez, e0, e1, P, [(6.15, 7.05, 0, 2.12)], y1=h); face(k, 'N', z0, e0, e1, P, y0=2.45, y1=h); k.solid((e0, 0, ez - .15), (e1, h, ez)); k.solid((e1, 0, ez), (e1 + .1, h, z0)); skirt(k, 'E', e0, ez, z0, mat='mahd'); skirt(k, 'W', e1, ez, z0, mat='mahd')
    with on(k, 'S', 6.6, ez, 0): k.box(-.45, 0, -.09, .45, 2.10, -.05, 'rosedoor', lm=24); [k.box(*q, 'rosedoor', lm=0) for q in ((-.50, 0, -.10, -.44, 2.16, .012), (.44, 0, -.10, .50, 2.16, .012), (-.44, 2.10, -.10, .44, 2.16, .012))]; k.ball(.37, 1.0, -.01, .028, 'chrome', 12, 8); k.quad((-.13, 1.36, -.049), (.13, 1.36, -.049), (.13, 1.56, -.049), (-.13, 1.56, -.049), 'house2', uv=[[0, .3], [1, .3], [1, .75], [0, .75]], lm=0); k.box(-.10, 2.24, 0, .12, 2.36, .012, 'pl#1f5a3c', lm=0)
    with k.at(7.55, 0, ez + .42): k.box(-.26, .70, -.24, .26, .73, .24, 'white', r=.004, lm=20); [k.box(x - .015, 0, z - .015, x + .015, .70, z + .015, 'tin2', lm=0) for x in (-.23, .23) for z in (-.21, .21)]; k.box(-.18, .73, -.12, .10, .86, .10, 'pl#3a3d42', r=.01, lm=0); k.solid((-.28, 0, -.26), (.28, .75, .26))
    with on(k, 'S', 6.8, z0, 2.52): k.box(-.20, -.02, 0, .20, .15, .012, 'white', lm=0); k.quad((-.18, 0, .013), (.18, 0, .013), (.18, .13, .013), (-.18, .13, .013), 'exit2', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
    with on(k, 'E', (zb + zc) / 2, x0, 0): k.quad((-.34, 1.19, .02), (.34, 1.19, .02), (.34, 2.10, .02), (-.34, 2.10, .02), 'floors', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); k.quad((-.35, 1.17, .024), (.35, 1.17, .024), (.35, 2.15, .024), (-.35, 2.15, .024), 'wpane', lm=0)
    with on(k, 'W', -20.6, x1, 0): noticeboard(k, 2.0, 1.0, 1.15, 'board2')
    for x, z in ((2.1, z0 + .14), (7.98, z1 - .16)):
        with k.at(x, 0, z): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
def corr(k):
    """the corridor of the classrooms on the west: red-brown boards to the height of a chair's back, brown doors with two strips of glass, a bright window far off at its end; the great hall lies on its other side"""
    x0, x1, z0, z1 = U.COR; h = U.H; rows = WAIN(h); w = 1.3; dn = [(U.DOOR, 'no225', (97, 92)), (-14.0, 'no223', (0, 0)), (-23.4, 'no221', (0, 0)), (-30.8, 'no219', (0, 0))]; ds = [(-1.4, 'no226', (0, 0)), (-9.6, 'no204', (0, 0)), (-18.8, 'no202', (0, 0)), (-28.0, 'no208', (0, 0))]
    plane(k, x0, z0, x1, z1, 'darktile', o=(x0, z0)); m = (z0 + z1) / 2; fits(k, x0, z0, x1, z1, [(x, m) for x in np.arange(-30.6, 3, 6.0)], h, 1.2, .6, (x0, z0), off=[(x, m) for x in np.arange(-27.6, 3, 6.0)])
    bands(k, 'N', z1, x0, U.CS, rows, [(c - w / 2, c + w / 2, 0, 2.17) for c, *_ in dn]); bands(k, 'S', z0, x0, x1, rows, [(c - w / 2, c + w / 2, 0, 2.17) for c, *_ in ds]); [door2(k, 'N', c, z1, .15, w, kind='u', open_=o, number=n) for c, n, o in dn]; [door2(k, 'S', c, z0, .15, w, kind='u', open_=o, number=n) for c, n, o in ds]
    outer(k, 'E', x0, z0, z1, [(z0 + .3, z1 - .3, .85, 2.7)], 'creamw', h, rows=rows, blinds_=False, sk=None, cols=3, trans=2.1); k.solid((x0, 0, z0 - .15), (x1, h, z0)); k.solid((x0, 0, z1), (U.DOOR - w / 2, h, z1 + .15)); k.solid((U.DOOR + w / 2, 0, z1), (U.CS, h, z1 + .15))
    for x, p, ww, hh, s, c in ((2.2, 'board3', 1.5, .75, 'N', z1), (-1.0, 'board1', 1.8, .9, 'N', z1), (-6.0, 'board2', 1.8, .9, 'S', z0), (-9.4, 'board1', 1.8, .9, 'N', z1), (-14.4, 'board3', 1.5, .75, 'S', z0), (-18.6, 'board2', 1.8, .9, 'N', z1), (-23.6, 'board1', 1.8, .9, 'S', z0)):
        with on(k, s, x, c, 0): noticeboard(k, ww, hh, 1.38, p)
    for x, p, s, c in ((-6.6, 'poster2', 'N', z1), (-3.6, 'poster4', 'S', z0), (-16.4, 'poster0', 'N', z1), (-12.0, 'poster3', 'S', z0)):
        with on(k, s, x, c, 0): picture(k, .5, .7, p, 1.45)
    for x, s, c in ((.8, 'S', z0), (-7.8, 'S', z0), (-12.4, 'N', z1), (-21.0, 'N', z1)):
        with on(k, s, x, c, 2.42): vent(k)
    with k.at(1.6, 0, (z0 + z1) / 2, ry=90): hung(k, .36, .15, 2.62, 'exit', top=h)
    for x, z in ((-7.2, z1 - .12), (-20.6, z0 + .12)):
        with k.at(x, 0, z): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
def ecorr(k):
    """the corridor to the rooms on the east (28 February 2012): red-brown boards, then pale tiles, narrow brown doors, black louvres high on the wall, a small blue board by each door, a bright window far off"""
    x0, x1, z0, z1 = U.CE, X1, *U.E1; h = U.H; w = 1.3; xt = x0 + 2.6; PALE = [(0, 1.06, 'paletile'), (1.06, 1.12, 'white2'), (1.12, h, 'creamw')]; dn = [(15.0, 'no210'), (20.6, 'no212'), (26.2, 'no206'), (32.0, 'no208')]; ds = [(11.6, 'no217'), (18.0, 'no215'), (24.0, 'no217'), (30.0, 'no215')]; q = lambda L, a, b: [(c - w / 2, c + w / 2, 0, 2.17) for c, _ in L if a < c < b]
    plane(k, x0, z0, x1, z1, 'darktile', o=(x0, z0)); m = (z0 + z1) / 2; fits(k, x0, z0, x1, z1, [(x, m) for x in np.arange(12.4, 38, 7.2)], h, 1.2, .6, (x0, z0), off=[(x, m) for x in np.arange(16.0, 38, 7.2)])
    for s, c, L in (('S', z0, dn), ('N', z1, ds)): bands(k, s, c, x0, xt, WAIN(h), q(L, x0, xt)); bands(k, s, c, xt, x1, PALE, q(L, xt, x1)); [door2(k, s, a, c, .15, w, kind='u', number=n) for a, n in L]
    outer(k, 'W', x1, z0, z1, [(z0 + .3, z1 - .3, .85, 2.7)], 'creamw', h, rows=PALE, blinds_=False, sk=None, cols=3, trans=2.1); k.solid((x0, 0, z0 - .15), (x1, h, z0)); k.solid((x0, 0, z1), (x1, h, z1 + .15))
    for x, s, c in [(x, 'S', z0) for x in (11.2, 13.4, 17.4, 19.0, 22.8, 28.4)] + [(x, 'N', z1) for x in (14.2, 20.6, 27.0)]:
        with on(k, s, x, c, 2.34): vent(k)
    for a, s, c in ((13.6, 'S', z0), (19.2, 'S', z0), (24.8, 'S', z0), (16.4, 'N', z1), (22.4, 'N', z1)):
        with on(k, s, a, c, 0): k.box(-.24, 1.32, 0, .24, 1.92, .025, 'tin2', lm=0, skip='z'); k.quad((-.22, 1.34, .026), (.22, 1.34, .026), (.22, 1.90, .026), (-.22, 1.90, .026), 'board3', uv=[[0, 0], [.24, 0], [.24, 1], [0, 1]], lm=0)
    with k.at(12.6, 0, z0 + .26): bench_(k)
    with k.at(17.0, 0, z1 - .12): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
def bench_(k):
    from ground import bench; bench(k)
def r225(k):
    """225: its windows on the street, the board on the west, the door by the board; folding chairs"""
    x0, z0, x1, z1 = U.A; h = U.H; rows = LIME(h); w = 1.3; a = U.DOOR; W_ = [(p, q, 1.1, 2.85) for p, q in U.WA]
    plane(k, x0, z0, x1, z1, 'darktile', o=(x0, z0)); fits(k, x0, z0, x1, z1, [(x, z) for x in (x0 + 2.0, x0 + 4.8, x0 + 7.6) for z in (z0 + 1.6, z1 - 1.7)], h, 1.2, .6, (x0, z0))
    outer(k, 'N', z1, x0, x1, W_, 'lime', h, rows=rows, blinds_=False, sk='greyskirt', cols=4, trans=2.3); sheets(k, 'N', z1, [(W_[0][0] - .05, W_[0][1] + .05, .12), (W_[1][0] - .05, W_[1][1] + .05, .0)], 1.05, 2.9, 'blindw', 21)
    bands(k, 'E', x0, z0, z1, rows); bands(k, 'W', x1, z0, z1, rows); bands(k, 'S', z0, x0, x1, rows, [(a - w / 2, a + w / 2, 0, 2.17)])
    for s, c, p, q, g_ in (('E', x0, z0, z1, ()), ('W', x1, z0, z1, ()), ('S', z0, x0, x1, [(a - w / 2 - .02, a + w / 2 + .02)])): skirt(k, s, c, p, q, g_, mat='greyskirt')
    k.solid((x0 - .1, 0, z0), (x0, h, z1)); k.solid((x1, 0, z0), (x1 + .1, h, z1))
    pier(k, x0, z0, x0 + .34, z0 + .42, rows, 'NW'); pier(k, x0, z1 - .20, x0 + .26, z1, rows, 'SW')
    with on(k, 'E', z1 - 3.42, x0, 1.22): S.whiteboard(k, 3.6, 1.2)
    with on(k, 'E', z1 - 1.28, x0, 2.82):
        with k.at(0, 0, .06): S.slidescreen(k, 1.7, 1.36)
    with on(k, 'E', z1 - 3.25, x0, 2.60): clock(k, .16, (3, 48))
    with k.at(x0 + 1.25, 0, z1 - .75, ry=90): S.lectern(k); k.solid((-.42, 0, -.3), (.42, 1.2, .3))
    with on(k, 'E', z0 + .21, x0 + .34, 2.50, 14): speaker(k)
    with on(k, 'W', z1 - .35, x1, 2.55, 14): speaker(k)
    for x in (x0 + 3.6, x0 + 6.8):
        with on(k, 'S', x, z0, 2.62): boxfan(k)
    with k.at(x0 + 4.1, 2.58, z1 - 2.6, ry=-90): projector(k, h - 2.58)
    with on(k, 'S', a + .95, z0, 0): picture(k, .21, .30, 'house2', 1.62, .006, 'white')
    g = R(16); tb = [(x, z) for x in (x0 + 3.35, x0 + 4.85, x0 + 6.35, x0 + 7.85) for z in (z1 - .95, z1 - 2.17, z0 + 2.12, z0 + .9)]
    for i, (x, z) in enumerate(tb):
        with k.at(x, 0, z, ry=-90): S.table(k, 1.2, .5, .74)
    for x in sorted({q[0] for q in tb}): k.solid((x - .25, 0, z1 - 2.77), (x + .25, .8, z1 - .35)); k.solid((x - .25, 0, z0 + .3), (x + .25, .8, z0 + 2.72))
    chairs(k, [(x + .52 + g.uniform(0, .18), z + s * .3, -90 + g.normal(0, 9)) for x, z in tb for s in (1, -1)], seed=19, f=S.foldchair, solid=.2)
    for x, z, a_ in ((x0 + 4.85, z0 + 2.1, 90), (x0 + 6.35, z1 - 1.0, 84), (x0 + 3.35, z1 - 2.1, 97)):
        with k.at(x + .03, .742, z, ry=a_): S.laptop(k)
    for x, z, a_, c in ((x0 + 4.9, z1 - .9, 80, '2f7f4a'), (x0 + 6.35, z0 + .8, 100, 'e8e4d2'), (x0 + 7.85, z1 - 2.2, 95, '3a6fb0')):
        with k.at(x, .742, z, ry=a_): S.book(k, .2, .28, .014, c)
    for x, z, a_ in ((x0 + 3.35, z0 + 2.2, 88), (x0 + 7.85, z0 + 1.0, 93), (x0 + 6.35, z1 - 2.25, 90)):
        with k.at(x, .742, z, ry=a_): S.openbook(k)
    for x, z, a_, c in ((x0 + 5.5, z0 + 3.05, 20, 'e2622a'), (x0 + 3.9, z1 - 2.95, -40, '202226')):
        with k.at(x, 0, z, ry=a_): S.backpack(k, c, '1b1d22', 5)
def tren():
    """what is upstairs in every year: the stair's head, both corridors, 225"""
    k = Kit(lm=26, small=.05); xa, xb, xc = T.XS; za, zb, zc, zd = T.ZS; lob, cor, e1 = U.LOB, U.COR, U.E1; n0, nz, n1 = U.NC; e0, ez, e_ = U.EX; h = U.H; f = T.FAR; w = lambda y: ('N', za, -.6, 1.35, y + 1.2, y + 3.45)
    with k.at(0, UP, 0):
        # the building round them, for the light alone; the stair (drawn with the ground floor) and the canteen as plain rooms with their lamps
        B = (xa, za, f, zd); hull(k, [B, (lob[0], lob[1], lob[2], -15.6), (n0, nz, n1, za), (e0, ez, e_, za)], -.25, 3.5, [w(0), ('N', nz, n0 + .1, n1 - .1, .8, 2.8), *[('W', n0, a - .1, b + .1, .8, 2.8) for a, b in U.WP]], m='shellin', top=(1, 2, 3), foot=(1, 2, 3)); hull(k, [B], -4.3, -.25, [w(-UP)], m='shellin', top=()); hull(k, [B], 3.5, 5.6, m='shellin', foot=False); block(k, xb, zb, f - .01, zc, 'shellin', -4, 5.2, skip='E', solid=False, lm=0); [hat(k, x, -16.45) for x in (4.53, 8.14)]
        veil(k, xa, zc, xc, zd, 'shellin', -.7, step=1.2); veil(k, xa, za, xc, zb, 'shellin', .7, step=1.2); veil(k, xa, za, xc, zb, 'shellin', .5, up=False, step=1.2)
        hull(k, [(cor[0], cor[2], cor[1], cor[3]), U.A, (4.0, -7.0, U.CE, 12.6), (U.CE, e1[0], X1, e1[1])], -.25, 3.5, [('W', X0, cor[2] + .2, cor[3] - .2, .75, 2.8), ('E', X1, e1[0] + .2, e1[1] - .2, .75, 2.8), *[('S', U.A[3], a - .1, b + .1, 1.0, 2.95) for a, b in U.WA]], m='shellin'); [hat(k, x, z) for x in (4.75, 8.14) for z in LAMPS_ if z > -7 and (x, z) not in OFF_]
        head(k); corr(k); ecorr(k); r225(k)
    return k
def fridge(k, seed=1):
    """a glass-fronted case of cold drinks"""
    g = R(seed); k.box(-.33, 0, -.3, .33, 1.95, .28, 'acwhite', r=.02, lm=24, skip='z'); k.box(-.29, .28, .20, .29, 1.62, .285, 'pl#20262b', lm=0); k.box(-.33, 1.66, .28, .33, 1.93, .30, 'pl#c02a24', r=.01, lm=0); cs = ['c62a22', 'e2a021', '2f8f3a', '1f4fa0', 'e8e6de', '7a3f1c']
    for y in (.32, .64, .96, 1.28):
        k.box(-.28, y - .012, .285, .28, y, .30, 'tin2', lm=0)
        for i in range(8): x = -.245 + i * .07; k.cyl((x, y, .292), (x, y + .17, .292), .026, 'pl#' + cs[g.integers(6)], n=8); k.cyl((x, y + .17, .292), (x, y + .22, .292), .011, 'pl#e8e8e4', n=6)
    k.quad((-.29, .28, .33), (.29, .28, .33), (.29, 1.62, .33), (-.29, 1.62, .33), 'wpane', lm=0); [k.box(x - .02, .26, .30, x + .02, 1.64, .335, 'tin2', lm=0) for x in (-.29, .29)]; k.solid((-.34, 0, -.3), (.34, 2, .34))
def loops(c, r, n, h=.02, seed=1, m=22):
    """a lead thrown down: its points"""
    g = R(seed); t = np.linspace(0, n * 2 * np.pi, int(n * m)); a = 1 + .20 * np.sin(t * .37 + g.uniform(0, 6)) + .12 * np.sin(t * 1.7 + g.uniform(0, 6)); return np.stack([c[0] + r * a * np.cos(t) + .15 * r * np.sin(t * .21), c[1] + h * (.5 + .5 * np.sin(t * .9 + 1)) * np.linspace(.3, 1, len(t)), c[2] + r * .72 * a * np.sin(t)], 1)
def soft_(p, n=26):
    """a hanging line through these points"""
    from scipy.interpolate import PchipInterpolator; P = np.array(p, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return PchipInterpolator(s, P)(np.linspace(0, s[-1], n))
def blower(k):
    """the yellow blower: a round case with rings of slots, the motor's hump, a handle over it, its dark nozzle to one side"""
    c = 'pl#ef9d18'; dk = 'pl#3c3d42'; O = lambda r, z, n=30: [(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    with k.at(0, .082, 0):
        with k.at(rx=90): k.lathe([(0, -.046), (.056, -.046), (.074, -.036), (.082, -.014), (.082, .014), (.074, .034), (.058, .044), (.056, .066), (.050, .078), (.0, .080)], c, 32)
        [k.tube(O(q, .0805), .0021, 'pl#7c4708', n=6, closed=True) for q in (.012, .022, .032, .042)]; [k.tube(O(q, .0815 - .55 * (q - .05) if q > .05 else .0815), .0014, 'pl#b8720e', n=5, closed=True) for q in (.047,)]
        k.tube(soft_([(-.062, .040, 0), (-.092, .072, 0), (-.090, .122, 0), (-.050, .150, 0), (.030, .150, 0), (.076, .124, 0), (.088, .086, 0), (.074, .040, 0)], 22), .0165, c, n=12); k.box(-.066, .140, -.020, -.028, .172, .020, c, r=.008, lm=0); k.box(-.012, .160, -.007, .016, .171, .007, 'pl#c23a22', r=.002, lm=0)
        k.tube([(.040, .058, 0), (.090, .064, 0), (.120, .066, 0)], [.036, .034, .030], c, n=16); k.tube([(.112, .066, 0), (.150, .068, 0), (.240, .070, -.004), (.350, .064, -.010)], [.0275, .0265, .0235, .0215], dk, n=16); k.tube([(.344, .064, -.0096), (.354, .0638, -.010)], .0235, dk, n=16); k.quad((-.030, .046, .0562), (.022, .046, .0562), (.022, .056, .0545), (-.030, .056, .0545), 'pl#25261f', lm=0)
def booth(k):
    """the desk where laptops were cleaned on 28 February 2012, as two pictures of that morning have it: oak, a shelf along its far side; the yellow blower, the can of air, two bottles, the blue cloth, a laptop;
    below, the white tray with what is still wrapped, adapters, leads, the strip of sockets"""
    x0, x1 = -.72, .72; [k.box(a, 0, -.35, a + .025, .95, .0, 'oak', lm=20) or k.box(a, 0, .0, a + .025, .725, .34, 'oak', lm=20) for a in (x0, x1 - .025)]; k.box(x0, .725, -.35, x1, .75, .36, 'oak', r=.003, lm=34); k.box(x0 - .01, .95, -.37, x1 + .01, .975, .0, 'oak', r=.003, lm=34); k.box(x0 + .025, .20, -.33, x1 - .025, .95, -.312, 'oak', lm=20); k.solid((-.72, 0, -.36), (.72, 1.0, .36)); t, b = .9755, .7505
    with k.at(-.52, t, -.20, ry=14): blower(k)
    k.tube(soft_([(-.60, t + .165, -.185), (-.70, t + .13, -.14), (-.735, t + .02, -.02), (-.735, b + .10, .10), (-.70, b + .006, .20), (-.62, b + .005, .29), (-.66, b + .004, .345), (-.70, b - .10, .385), (-.70, .30, .39), (-.66, .012, .42)], 40), .0042, 'pl#17181b', n=7)
    k.sheet(lambda u, v: np.stack([-.335 + (u - .5) * .15 + .012 * np.sin(v * 7), t + .004 + .020 * np.abs(np.sin(u * 8 + v * 3)) * np.abs(np.sin(v * 6 + 1)) + .012 * np.exp(-((u - .5) ** 2 + (v - .5) ** 2) * 9), -.075 + (v - .5) * .13 + .012 * np.sin(u * 6)]), 18, 16, 'cl#4c94cf', two=True, lm=0)
    # the can of air, the two bottles and what is printed on them
    with k.at(-.44, b, .115, ry=-150):
        k.lathe([(.030, 0), (.0332, .003), (.0332, .200), (.0315, .208), (.0250, .220), (.0150, .230), (.0118, .233), (.0118, .240)], 'pl#e6e9ea', 26, sharp=(1,)); k.sheet(lambda u, v: np.stack([.0336 * np.sin(2 * np.pi * u), .010 + .186 * v, .0336 * np.cos(2 * np.pi * u)]), 28, 1, 'canlabel', uv='unit', lm=0); k.box(-.0135, .238, -.013, .0135, .272, .020, 'pl#2b52ba', r=.005, lm=0); k.box(-.004, .255, .018, .004, .270, .030, 'pl#d23a26', r=.002, lm=0); k.box(-.006, .270, -.010, .006, .277, .010, 'pl#2b52ba', r=.002, lm=0)
    for x, z, u0 in ((-.232, -.050, 0), (-.186, -.030, .5)):
        with k.at(x, t, z, ry=-8): k.lathe([(.0165, 0), (.0182, .003), (.0182, .076), (.0150, .086), (.0095, .092)], 'pl#2f9ccb', 18, sharp=(1,)); uv = np.stack(np.meshgrid(np.linspace(u0, u0 + .5, 15), np.linspace(0, 1, 2)), 2); k.sheet(lambda u, v: np.stack([.0185 * np.sin((u - .5) * 4.4), .010 + .058 * v, .0185 * np.cos((u - .5) * 4.4)]), 14, 1, 'lcdlabel', uv=uv, lm=0); k.lathe([(.0098, .092), (.0098, .104), (.0070, .107), (.0070, .117), (0, .118)], 'pl#eef0f0', 14); k.box(-.0035, .110, 0, .0035, .1165, .014, 'pl#eef0f0', r=.001, lm=0)
    with k.at(.045, t, -.165, ry=-7): S.laptop(k, pic='deskpic')
    # to its right: a mouse, the black box on its foot, two empty bottles, a charger in its white lead, a telephone
    k.ball(.262, t + .004, -.085, .029, 'pl#1d1f23', 14, 8, sy=.62); k.tube(soft_([(.262, t + .008, -.112), (.268, t + .003, -.18), (.232, t + .003, -.27), (.19, t + .003, -.30)], 14), .0014, 'pl#17181b', n=5)
    with k.at(.345, t, -.225, ry=-24): k.box(-.036, 0, -.052, .036, .012, .052, 'pl#1a1b1e', r=.005, lm=0); k.box(-.013, .010, -.046, .013, .165, .046, 'pl#232428', r=.006, lm=0); [k.box(-.0135, .035 + i * .008, -.034, .0135, .038 + i * .008, .034, 'pl#0f1012', lm=0) for i in range(12)]
    for x, z in ((.445, -.265), (.515, -.250)):
        with k.at(x, t, z): k.lathe([(.022, 0), (.029, .005), (.0305, .03), (.0285, .055), (.0305, .078), (.0305, .125), (.027, .142), (.015, .178), (.0115, .186), (.0115, .194)], 'wrap', 18); k.lathe([(.0309, .084), (.0309, .122)], 'pl#c9212b', 18); k.lathe([(.0309, .098), (.03095, .100), (.0309, .106)], 'pl#f2efe9', 18); k.lathe([(.0135, .188), (.0138, .191), (.0138, .203), (.012, .205), (0, .205)], 'pl#c9212b', 16)
    with k.at(.47, t, -.115, ry=20): k.box(-.024, 0, -.022, .024, .046, .022, 'pl#eff0f0', r=.005, lm=0)
    k.tube(np.concatenate([loops((.455, t + .006, -.085), .058, 3.6, .045, 4), soft_([(.500, t + .010, -.050), (.470, t + .004, -.004), (.462, t - .030, .012), (.452, t - .115, .014)], 10)]), .0019, 'pl#eceded', n=6); k.cyl((.452, t - .115, .014), (.451, t - .142, .015), .0032, 'pl#eceded', n=8)
    with k.at(.60, t, -.13, ry=12): k.box(-.029, 0, -.056, .029, .010, .056, 'pl#17181b', r=.004, lm=0); k.quad((-.024, .0104, .044), (.024, .0104, .044), (.024, .0104, -.044), (-.024, .0104, -.044), 'monitor', lm=0)
    # on the lower top: the tray, still half wrapped; the strip of sockets under the shelf; two adapters and their leads; the blue bulb
    with k.at(-.17, b, .165, ry=-15):
        w, e, h = .125, .088, .040; k.box(-w, 0, -e, w, .004, e, 'pl#eef0f1', lm=0); [k.box(*q, 'pl#eef0f1', r=.0015, lm=0) for q in ((-w, 0, -e, w, h, -e + .005), (-w, 0, e - .005, w, h, e), (-w, 0, -e, -w + .005, h, e), (w - .005, 0, -e, w, h, e), (.020, 0, -e, .024, h * .8, e))]; k.box(-.10, .006, -.05, -.045, .026, -.01, 'pl#e07a2c', r=.006, lm=0); k.ball(.072, .030, .010, .026, 'pl#2f7fe0', 16, 10, sy=.85); k.tube([(.055, .030, .018), (.020, .044, .034)], [.008, .003], 'pl#2f7fe0', n=8)
        g = R(8); H_ = g.uniform(0, 1, (9, 10)); H2 = g.uniform(0, 1, (9, 10)); [k.net(np.stack([(np.linspace(-.5, .5, 10)[None] * W_ + cx + (Q - .5) * .020), .022 + .055 * Q * np.sin(np.linspace(0, np.pi, 10))[None] ** .6 * np.sin(np.linspace(0, np.pi, 9))[:, None] ** .6 + .012, (np.linspace(-.5, .5, 9)[:, None] * .17 + (Q.T[:9, :9].mean() - .5) * .02 + (Q[::-1] - .5) * .016) * np.ones((9, 10))], 2), 'wrap', two=True, lm=0) for Q, W_, cx in ((H_, .15, -.045), (H2, .12, .07))]
    with k.at(.215, b, -.075): k.box(-.19, 0, -.028, .19, .040, .028, 'pl#18191c', r=.005, lm=0); [k.box(-.165 + i * .066, .0395, -.017, -.123 + i * .066, .0412, .017, 'pl#2d2f34', lm=0) or [k.box(-.150 + i * .066 + d, .0408, -.004, -.146 + i * .066 + d, .0416, .004, 'pl#060708', lm=0) for d in (0, .010)] for i in range(5)]; k.cyl((-.144, .041, 0), (-.144, .070, 0), .015, 'pl#17181b', n=14); k.cyl((.054, .041, 0), (.054, .066, 0), .015, 'pl#17181b', n=14); k.box(.170, .040, -.010, .182, .046, .010, 'pl#c23a22', lm=0)
    with k.at(.40, b, .165, ry=9): k.box(-.068, 0, -.030, .068, .031, .030, 'pl#17181b', r=.004, lm=0); k.quad((-.050, .0314, .021), (.044, .0314, .021), (.044, .0314, -.021), (-.050, .0314, -.021), 'pl#c7d3e4', lm=0); [k.quad((-.045, .0317, z + .0016), (x, .0317, z + .0016), (x, .0317, z), (-.045, .0317, z), 'pl#3a4250', lm=0) for z, x in ((-.014, .02), (-.008, .034), (-.002, .012), (.006, .030), (.012, -.006))]
    k.tube(np.concatenate([soft_([(.269, b + .066, -.075), (.300, b + .050, -.02), (.330, b + .012, .040)], 10), loops((.375, b + .005, .075), .062, 2.6, .030, 6), soft_([(.47, b + .010, .10), (.50, b + .006, .15), (.468, b + .014, .175)], 8)]), .0034, 'pl#141518', n=7)
    with k.at(.075, b, .055, ry=-20): k.box(-.036, 0, -.022, .036, .028, .022, 'pl#1b1c20', r=.004, lm=0)
    k.tube(soft_([(.071, b + .070, -.075), (.060, b + .060, -.03), (.020, b + .008, .01), (-.010, b + .005, .055), (.030, b + .010, .062)], 20), .0032, 'pl#141518', n=7); k.tube(soft_([(.105, b + .012, .065), (.18, b + .004, .11), (.24, b + .004, .22), (.21, b + .003, .31), (.24, b + .002, .358), (.25, b - .08, .372), (.25, .45, .37)], 26), .0026, 'pl#141518', n=6)
    # by its side: the little pouch with its strap on the desk, a bag on the floor
    with k.at(-.585, b, .16, ry=25): k.box(-.048, 0, -.036, .048, .052, .036, 'cl#1a1b1f', r=.016, lm=0); k.sheet(lambda u, v: np.stack([.02 + (u - .5) * .13, .004 + .012 * np.sin(u * 3) * (1 - v), .035 + v * .055]), 8, 4, 'cl#c42a36', two=True, lm=0); q = soft_([(-.045, .040, .02), (-.085, .020, .06), (-.050, .006, .115), (.030, .006, .135), (.085, .010, .10), (.070, .030, .045), (.040, .050, .01)], 30); k.net(np.stack([q, q + [0, .016, .012]]), 'cl#17181b', two=True, lm=0)
    with k.at(-.90, 0, .12, ry=70): S.backpack(k, '1b1d22', '15161a', 9)
def exfan(k):
    """a fan let into the head of a narrow window: its grey case, five black blades"""
    k.box(-.25, -.25, -.05, .25, .25, .05, 'pl#8f9698', r=.01, lm=0, skip='')
    for s in (1, -1):
        with k.at(0, 0, s * .052, rx=90 * s): k.disc(.21, 0, 'pl#c9d0d2', 24)
        with k.at(0, 0, s * .056): [k.quad((.03 * math.cos(a), .03 * math.sin(a), 0), (.19 * math.cos(a), .19 * math.sin(a), 0), (.19 * math.cos(a + .85), .19 * math.sin(a + .85), .0), (.03 * math.cos(a + 1.1), .03 * math.sin(a + 1.1), 0), 'pl#1c1d20', lm=0, two=True) for a in np.arange(5) * 2 * math.pi / 5]; k.cyl((0, 0, -.004), (0, 0, .012), .045, 'pl#1c1d20', n=12); [k.tube([(r * math.cos(a), r * math.sin(a), .02 * s) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], .0025, 'tin2', n=4, closed=True) for r in (.09, .15, .205)]
def cooler(k):
    """a stand for water with its blue bottle upside down on it"""
    k.box(-.16, 0, -.16, .16, .95, .16, 'acwhite', r=.02, lm=20); k.box(-.10, .62, .15, .10, .80, .165, 'pl#c9d2d6', lm=0); [k.box(x - .015, .74, .16, x + .015, .77, .20, 'pl#' + c, lm=0) for x, c in ((-.05, 'c8322c'), (.05, '2f6fc0'))]; carboy(k, .93, True); k.solid((-.2, 0, -.2), (.2, 1.4, .2))
def carboy(k, y=0, down=False, cap='c8322c'):
    """nineteen litres of water in blue plastic"""
    p = [(.128, 0), (.135, .02), (.135, .13), (.127, .145), (.135, .16), (.135, .27), (.12, .31), (.05, .345), (.028, .36), (.028, .40)]; k.lathe([(r, y + (.40 - q if down else q)) for r, q in (p[::-1] if down else p)], 'waterblue', 20); down or k.cyl((0, y + .385, 0), (0, y + .415, 0), .031, 'pl#' + cap, n=12)
def trolley(k, seed=1):
    """a wire trolley of glasses"""
    G_ = 'tin2'; g = R(seed); [k.cyl((x, .06, z), (x, .84, z), .009, G_, n=6) for x in (-.36, .36) for z in (-.22, .22)]; [k.tube([(-.36, y, -.22), (.36, y, -.22), (.36, y, .22), (-.36, y, .22)], .006, G_, n=5, closed=True) for y in (.20, .34, .52, .66, .84)]; [k.cyl((x, y, -.22), (x, y, .22), .003, G_, n=4, caps=False) for y in (.20, .52) for x in np.linspace(-.33, .33, 12)]
    for y in (.205, .525):
        for x in np.linspace(-.29, .29, 7):
            for z in (-.14, .0, .14): g.uniform() < .82 and k.cyl((x, y, z), (x, y + .11, z), .030, 'glassware', n=10)
    k.solid((-.38, 0, -.24), (.38, .86, .24))
def cangtin(late=False):
    """the canteen, one long hall from the street's windows to the glass door by the stair, 31 m: white above, a band of grey, orange below; tables on green tube square to its walls in 2009, in rows along them by 2012,
    red-brown boards on the benches by the windows; its open corner in the north-east with the wooden counter"""
    k = Kit(lm=18, small=.05); h = U.H; W, WS, WN, E, Z_ = U.CW, U.CS, U.CN, U.CE, U.END; rows = CANT(h); cream = [(0, h, 'creamw')]; r0, r1 = U.W2; q0, q1 = U.E2; m0, m1 = U.E1; c0, c1 = U.COR[2], U.COR[3]; nx, nz, nx1, nz1 = U.NE; w = 1.3; o = (W, Z_)
    with k.at(0, UP, 0):
        win = [(a, b, .95, 2.72) for a, b in U.WC]; hull(k, [(-1.4, r0, W, r1), (W, Z_, E, Z1), (2.2, .65, W, 3.0), (.4, c0, W, c1), (E, q0, 12.0, q1), (E, Z_, nx1, nz1), (nx, nz, nx1, Z_), (E, m0, 13.0, m1), (3.9, -20.4, 7.3, Z_)], -.25, 3.5, [*[('S', Z1, a - .08, b + .08, .87, 2.80) for a, b, *_ in win]]); hat(k, 12.4, 4.75); [k.lamp('spot', 1, (x - .05, h - .02, z - .05), (.1, 0, 0), (0, 0, .1)) for x in (4.6, 6.6) for z in (-19.0, -20.1)]; [veil(k, *r, 'litcream', 0, step=1.2) for r in ((.4, c0, 4.0, c1), (E, m0, 13.0, m1), (3.9, -20.4, 7.3, -18.0))]; [face(k, s, c, a, b, 'litcream', y1=h, lm=0, step=1.2) for s, c, a, b in (('S', c0, .4, 4.0), ('N', c1, .4, 4.6), ('E', .41, c0, c1), ('S', m0, E, 13), ('N', m1, E, 13), ('W', 12.99, m0, m1), ('S', -20.39, 3.9, 7.3), ('E', 3.91, -20.4, -17.95), ('W', 7.29, -20.4, -17.95))]
        # floor and ceiling: the hall, and the north-east beyond it
        A = (1.2, Z_, 12.0, Z1); out = [(1.2, Z_, WN, r0), (1.2, r1, W, .65), (1.2, .65, 2.2, 3.0), (1.2, 3.0, 4.0, c1), (1.2, c1, WS, Z1), (E, nz1, 12.0, q0), (E, q1, 12.0, Z1)]
        L = [(x, z) for x in (4.53, 8.14) for z in LAMPS_] + [(10.9, -16.0), (10.9, -13.0)]; L2 = [(9.9, -25.2), (12.7, -25.2), (9.9, -22.8), (12.7, -22.8), (12.7, -20.2), (9.9, -19.2)]; hole = lambda p: (p[0] - .6, p[1] - .3, p[0] + .6, p[1] + .3)
        plane(k, *A, 'greytile', o=o, holes=out); tiles(k, *A, h, [*out, *map(hole, L)], o); [fitting(k, x, z, h, 1.2, .6) if (x, z) not in OFF_ else fitting(k, x, z, h, 1.2, .6, None, 'paneloff') for x, z in L]
        for r, Q in (((12.0, Z_, nx1, nz1), [(13.2, -14.4)]), ((nx, nz, nx1, Z_), L2)): plane(k, *r, 'greytile', o=o); tiles(k, *r, h, [hole(p) for p in Q], o); [fitting(k, x, z, h, 1.2, .6) for x, z in Q]
        # the walls, one after another: from the window round by the west
        def wl(s, c, a, b, R_=rows, holes=(), sk='greyskirt', gaps=()): bands(k, s, c, a, b, R_, holes); sk and skirt(k, s, c, a, b, gaps, mat=sk)
        outer(k, 'N', Z1, WS, E, win, 'white2', h, rows=rows, blinds_=False, sk='greyskirt', cols=3, trans=2.12); wl('E', WS, c1, Z1); wl('N', 3.0, 2.2, 4.0); face(k, 'E', 4.0, 3.0, c0, 'white2', y1=h); wl('E', 2.2, .65, 3.0); wl('S', .65, 2.2, 3.68); wl('E', 3.68, .2, .65); wl('N', .2, W, 3.68); wl('E', W, -7.7, .2); wl('S', -7.7, W, 3.43); wl('E', 3.43, r1, -7.7); wl('N', r1, 1.2, 3.43); wl('S', r0, 1.2, WN); wl('E', WN, Z_, r0)
        d0, _, _, d1 = U.DOOR2; wl('S', Z_, WN, nx, rows, [(d0, d1, 0, 2.12)], gaps=[(d0, d1)]); wl('W', E, m1, Z1); face(k, 'S', m1, E, E + .001, 'white2', y1=h, lm=0); wl('W', E, q1, m0); wl('W', E, nz1, q0)
        wl('S', q0, E, 12.0, cream, [(10.25, 11.55, 0, 2.17)], 'mahd', [(10.2, 11.6)]); wl('N', q1, E, 12.0, WAIN(h), (), None); wl('W', 12.0, q0, q1, WAIN(h), (), None); door2(k, 'S', 10.9, q0, .15, w, kind='u', number='no210'); k.quad((10.27, .02, q0 - .13), (11.53, .02, q0 - .13), (11.53, 2.1, q0 - .13), (10.27, 2.1, q0 - .13), 'limelit', lm=0)
        wl('N', nz1, E, nx1); wl('E', nx, nz, Z_); wl('S', nz, nx, nx1, cream, [(10.4, 11.7, 0, 2.17)], 'mahd', [(10.38, 11.72)]); door2(k, 'S', 11.05, nz, .15, w, kind='u', number='no212'); wl('W', nx1, nz, nz1, rows, [(-22.15, -20.85, 0, 2.17)], gaps=[(-22.17, -20.83)]); door2(k, 'W', -21.5, nx1, .15, w, kind='u', number='no214'); k.solid((nx1, 0, nz), (nx1 + .2, h, nz1))
        for r in ((1.2, Z_, WN, r0), (-.2, r0, 1.2, r1), (1.2, r1, W, .65), (W, r1, 3.43, -7.7), (W, .2, 3.68, .65), (1.8, .65, 2.2, 3.0), (1.8, 3.0, 4.0, c0), (3.6, c1, WS, Z1), (E, m1, 11, Z1), (E, q1, 12, m0), (12.0, q0, 12.2, q1), (E, nz1, nx1, q0), (nx - .1, nz, nx, Z_), (nx, nz - .15, nx1, nz)): k.solid((r[0], 0, r[1]), (r[2], h, r[3]))
        pier(k, E + .10, -13.65, E + .88, -13.15, rows); pier(k, E, -17.05, E + .54, -16.55, rows)
        # the hatch and the kitchen behind it; the counter before it
        y0, y1, a, b = 1.05, 2.35, r0 + .5, r1 - .5; bands(k, 'E', 1.2, r0, r1, rows, [(a, b, y0, y1)]); skirt(k, 'E', 1.2, r0, r1, mat='greyskirt'); [face(k, f, c, 1.0, 1.2, 'white2', y0=y0, y1=y1) for f, c in (('S', a), ('N', b))]; plane(k, 1.0, a, 1.2, b, 'white2', y1, up=False); k.box(.80, y0 - .05, a - .05, 1.5, y0, b + .05, 'marblew', r=.006, lm=24)
        plane(k, -1.3, r0, 1.0, r1, 'greytile', o=o); plane(k, -1.3, r0, 1.0, r1, 'plaster', h, up=False); face(k, 'E', -1.3, r0, r1, 'kitchen', y1=h); face(k, 'W', 1.0, r0, r1, 'white2', [(a, b, y0, y1)], y1=h, lm=0); face(k, 'S', r0, -1.3, 1.0, 'white2', y1=h); face(k, 'N', r1, -1.3, 1.0, 'white2', y1=h); [fitting(k, -.1, z, h - .002, 1.2, .6) for z in (r0 + 1.2, r1 - 1.2)]
        for y in (1.5, 1.9): k.box(-1.3, y, r0 + .3, -.96, y + .03, r1 - .3, 'tin2', lm=0)
        for i in range(20):
            y = (1.53, 1.93)[i // 10]; z = r0 + .55 + (i % 10) * .39; r = (.10, .085, .12, .075, .11)[i % 5]
            with k.at(-1.13, y, z): k.lathe([(r * .85, 0), (r, .015), (r, r * 1.5), (r * 1.04, r * 1.52), (r * .9, r * 1.62), (.02, r * 1.75)], 'tin2' if i % 3 else 'pl#e8e6dc', 16)
        with on(k, 'E', (a + b) / 2 - .95, 1.2, 0): picture(k, 1.7, .32, 'menu', 2.44, .04, 'alu')
        with on(k, 'E', (a + b) / 2 + .95, 1.2, 0): picture(k, 1.7, .32, 'menu2', 2.44, .04, 'alu')
        for z in (r0 + .42,):
            with k.at(2.2, 0, z, ry=0): fridge(k, 7)
        if late:                                                                       # a counter in orange, white on top, across the recess (2012: its end shows beside those who sit before it)
            q = (3.95, -12.4, 4.72, -8.35); [face(k, s, c, p0, p1, 'orange', y1=.80, lm=24) for s, c, p0, p1 in (('E', q[2], q[1], q[3]), ('W', q[0], q[1], q[3]), ('N', q[1], q[0], q[2]), ('S', q[3], q[0], q[2]))]; k.box(q[0] - .04, .80, q[1] - .04, q[2] + .04, .84, q[3] + .04, 'marblew', r=.006, lm=24); k.solid((q[0], 0, q[1]), (q[2], .86, q[3]))
            for i, z in enumerate(np.arange(-12.0, -9.4, .47)):
                with k.at(4.28, .84, z): k.lathe([(.17, .0), (.19, .02), (.20, .09), (.205, .095), (.19, .09), (.18, .05)], 'tin2', 18); k.disc(.18, .06, 'pl#%s' % ['8f5a2a', 'c9a24a', '4f7f35', 'b8431f', 'e4d9b8', '7a3f1c', 'd98a2c'][i % 7], 18)
            for i in range(2):
                with k.at(4.3, .84, -9.1 + i * .36, ry=90): [k.box(-.15, j * .016, -.2, .15, j * .016 + .009, .2, 'pl#%s' % ('d9dcdc', 'c8743a')[i], r=.004, lm=0) for j in range(9 + 4 * i)]
        # what hangs on the walls: the same places in both years
        for s, a_, c, p, ww, hh, y in (('E', -6.28, W, 'print13', 1.05, .5, 1.40), ('E', -4.33, W, 'print12', .27, .95, 1.17), ('E', -2.65, W, 'print11', .6, .55, 1.39), ('W', -1.6, E, 'print5', .40, .56, 1.40), ('W', -.65, E, 'print6', .19, .82, 1.31), ('W', .05, E, 'print7', .29, .82, 1.35), ('W', 1.4, E, 'print3', 1.0, .52, 1.50), ('W', -5.6, E, 'print10', .55, .5, 1.39), ('W', -6.85, E, 'print8', .5, .5, 1.39), ('W', -8.3, E, 'print9', .36, .52, 1.38),
                ('W', 9.07, E, 'print0', .52, .74, 1.64), ('W', 10.33, E, 'print2', .75, .5, 1.76), ('W', 11.5, E, 'print1', .28, .74, 1.62), ('E', 7.7, WS, 'print14', .8, .55, 1.50), ('E', 10.0, WS, 'print15', 1.25, .5, 1.52)):
            with on(k, s, a_, c, 0): picture(k, ww, hh, p, y, .03, 'blacksteel')
        with on(k, 'E', -15.4, WN, 0): k.quad((-.62, .40, .012), (.62, .40, .012), (.62, 2.80, .012), (-.62, 2.80, .012), 'tree', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        with on(k, 'E', .425, 3.68, 0): k.box(-.10, 1.72, 0, .10, 2.02, .008, 'pl#5a7f92', lm=0); k.quad((-.09, 1.73, .009), (.09, 1.73, .009), (.09, 2.01, .009), (-.09, 2.01, .009), 'nosmoking', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        for a_, p in ((-16.2, 'board1'), (-24.6, 'board2')):
            with on(k, 'W', a_, nx1, 0): noticeboard(k, 2.2, 1.0, 1.30, p)
        for s, a_, c in (('E', -7.3, W), ('E', -.3, W), ('W', 3.2, E), ('W', -9.9, E), ('W', 6.4, E)):
            with on(k, s, a_, c, 2.40): vent(k)
        with on(k, 'S', 3.72, Z_, 0): k.box(-.14, 1.0, 0, .14, 1.55, .05, 'white', r=.006, lm=0); [k.cyl((0, y, .05), (0, y, .075), r, 'pl#c0231f', n=18) for y, r in ((1.40, .07), (1.20, .05))]; k.box(-.05, 1.06, .05, .05, 1.10, .056, 'pl#c0231f', lm=0)
        with on(k, 'S', 7.49, Z_, 2.52): clock(k, .15, (10, 5) if late else (15, 20))
        with on(k, 'S', 5.70, Z_, 2.27): k.box(-.20, -.02, 0, .20, .17, .014, 'white', lm=0); k.quad((-.18, 0, .015), (.18, 0, .015), (.18, .15, .015), (-.18, .15, .015), 'exit2', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
        with k.at(6.30, 0, -1.8): hung(k, .74, .40, 2.27, 'sign_way', top=h)
        with k.at(8.90, 0, -17.6): hung(k, .74, .40, 2.42, 'sign_way', top=h)
        with k.at(8.90, 0, -17.55): hung(k, .44, .12, 2.24, 'sign_it', top=2.42)
        for i, (x, z) in enumerate(((3.95, -2.6), (3.95, -5.8), (3.95, -9.2), (3.95, -13.0), (8.7, .1), (8.7, -3.3), (8.7, -6.6), (8.7, -10.0), (5.2, 7.6), (5.2, 11.0), (9.1, 7.6), (9.1, 11.0), (12.0, -14.6))):
            with k.at(x, h, z): wallfan(k, (i * 83) % 360)
        # the wooden counter in the far corner, balusters on it
        c_ = (9.3, -22.3, 11.4, -20.2); k.box(c_[0], 0, c_[3] - .5, c_[2], 1.06, c_[3], 'oak', lm=20, grain='x', r=.004); k.box(c_[0], 0, c_[1], c_[0] + .5, 1.06, c_[3] - .5, 'oak', lm=20, grain='x', r=.004); k.solid((c_[0], 0, c_[3] - .5), (c_[2], 1.3, c_[3])); k.solid((c_[0], 0, c_[1]), (c_[0] + .5, 1.3, c_[3]))
        k.box(c_[0], 1.28, c_[3] - .06, c_[2], 1.32, c_[3], 'oak', lm=0, grain='x'); k.box(c_[0], 1.28, c_[1], c_[0] + .06, 1.32, c_[3] - .06, 'oak', lm=0); [k.box(x - .014, 1.06, c_[3] - .045, x + .014, 1.28, c_[3] - .015, 'oak', lm=0) for x in np.linspace(c_[0] + .03, c_[2] - .03, 17)]; [k.box(c_[0] + .015, 1.06, z - .014, c_[0] + .045, 1.28, z + .014, 'oak', lm=0) for z in np.linspace(c_[1] + .05, c_[3] - .2, 15)]
        with k.at(10.2, .74, -21.5, ry=0): S.pcset(k)
        with k.at(10.4, 0, -22.0, ry=0): S.tealchair(k, 'blueseat')
        k.box(9.9, .70, c_[3] - 1.35, 11.3, .74, c_[3] - .5, 'oak', lm=20); k.solid((9.9, 0, c_[3] - 1.35), (11.3, .75, c_[3] - .5))
        # by the pier: water, glasses on a trolley; the plants by the windows
        for z in (1.05, 1.55):
            with k.at(2.42, 0, z, ry=90): cooler(k)
        with k.at(2.62, 0, 2.45, ry=90): trolley(k, 3)
        with k.at(7.2, 0, Z1 - .62): y = G.pot(k, .19, .52, 'potw', 'tall'); G.zamia(k, 8, 22, 1.05, y); k.solid((-.24, 0, -.24), (.24, 1., .24))
        if late:
            for x, z, s, sd in ((5.05, Z1 - .42, 1.75, 3), (9.42, Z1 - .42, 1.95, 4), (5.75, Z1 - .36, 1.15, 9), (8.55, Z1 - .36, 1.2, 12)):
                with k.at(x, 0, z): y = G.pot(k, .19, .34, 'potw', 'clay'); G.dracaena(k, s, 3, sd, .95, .13, .85); k.solid((-.25, 0, -.25), (.25, 1.5, .25))
        else:
            for x in (5.97, 8.43):                                                     # the green curtains drawn together on the piers between the windows
                with k.at(x, 0, Z1 - .10, ry=180): u = np.linspace(0, 1, 25); k.net(np.array([np.stack([(u - .5) * (.30 + .05 * v), np.full(25, .72 + 2.06 * v), .03 + .028 * np.sin(u * 6 * 2 * np.pi)], 1) for v in np.linspace(0, 1, 5)]), 'curtaing', two=True, lm=0)
            k.cyl((WS + .2, 2.79, Z1 - .10), (E - .2, 2.79, Z1 - .10), .014, 'alu', n=8)
            with k.at(3.86, 0, -8.38): y = G.pot(k, .24, .40, 'pl#8a4638', 'clay'); G.taro(k, y, 4); k.solid((-.28, 0, -.28), (.28, 1.1, .28))
            for x, z, sd in ((7.55, -8.72, 4), (7.55, -3.7, 6), (4.95, Z1 - .5, 2), (9.45, Z1 - .5, 5)):
                with k.at(x, 0, z): y = G.pot(k, .19, .52, 'potw', 'tall'); G.zamia(k, sd, 20, 1.0, y); k.solid((-.24, 0, -.24), (.24, 1., .24))
        [fan_at(k, x) for x in (5.57, 8.83)]
        # tables and benches
        def unit(x, z, a, sides=(1, -1), wood=False, top=None):
            with k.at(x, 0, z, ry=a):
                S.greentable(k, 1.8, top or 'pl#e6e9e7'); k.solid((-.92, 0, -.36), (.92, .78, .36))
                for s in sides:
                    with k.at(0, 0, -s * .62, ry=0 if s > 0 else 180): S.boardbench(k) if wood else S.greenbench(k)
                    k.solid(*[tuple(q) for q in np.sort([(-.92, 0, -s * .62 - s * .22), (.92, .86, -s * .62 + s * .22)], 0)])
        if late:
            for z in (.18, -1.72, -3.62, -5.52): unit(4.16, z, 90, (-1,) if z > 0 else (1, -1))
            for z in (-9.9, -7.95, -6.0, -4.05): unit(8.32, z, 90)
            for z in (-.45, 1.5): unit(8.05, z, 90, (-1,))
            for z in (7.35, 9.3, 11.25): unit(8.75, z, 0, wood=True, top='tabletop'); unit(5.75, z, 0, wood=True, top='tabletop') if z > 8 else None
            for x, z in ((12.4, -13.0), (12.4, -15.6)): unit(x, z, 0)
            with k.at(5.5, 0, 4.98, ry=6): booth(k)
            chairs(k, [(5.6, 5.72, 176)], 'blueseat', 4)
            for i, x in enumerate((2.3, 2.75, 3.1, 3.42)):
                with k.at(x, 0, c0 + .19): carboy(k, 0, cap='c8322c' if i else '2f6fc0')
            with k.at(2.56, 0, c0 + .10, rx=8, rz=5): k.cyl((0, .35, 0), (0, 1.12, 0), .012, 'pl#c49a4a', n=8); k.sheet(lambda u, v: np.stack([(u - .5) * (.34 - .22 * v), .36 * v, .03 * np.sin(u * 9)]), 10, 3, 'pl#b8924a', two=True, lm=0)
            with k.at(2.02, 0, c0 + .22, ry=20): k.sheet(lambda u, v: np.stack([(u - .5) * .30, .01 + .05 * v ** 2, (v - .5) * .24]), 4, 4, 'pl#2f6fc0', two=True, lm=0); k.cyl((0, .05, -.12), (0, .62, -.16), .010, 'pl#2f9d94', n=8)
        else:
            for z in (-1.0, -2.95, -4.9, -6.85): unit(3.95, z, 0)
            for z in (-9.9, -11.85, -14.2): unit(4.75, z, 0)
            for z in (2.35, .4, -1.55, -5.8, -7.75, -9.7): unit(8.88, z, 0)
            for z in (7.35, 9.3, 11.25): unit(8.75, z, 0); unit(5.72, z, 0)
            for x, z in ((12.3, -12.7), (12.3, -14.9), (12.3, -17.1)): unit(x, z, 0)
        T_ = [(4.1, -1.6, 90, .3), (4.1, -3.2, 90, .3), (4.1, -4.0, 90, .3), (8.4, .2, -90, 0), (8.4, -7.7, -90, 0), (8.6, 7.35, 0, .1), (5.6, 9.3, 180, 0)] if late else [(3.6, -1.0, 180, 0), (4.3, -4.9, 0, 0), (8.6, 7.35, 180, 0), (9.0, 9.3, 0, 0), (5.4, 11.25, 180, 0), (8.7, .4, 0, 0), (4.6, -9.9, 0, 0)]
        for x, z, a, d in T_:
            with k.at(x, .752, z, ry=a): S.laptop(k)
        B_ = [(4.8, -2.2, 100, 'e2622a'), (7.75, -5.6, -80, '202226'), (9.3, 8.0, 10, '7a1f2a'), (5.3, 8.66, 200, '202226')] if late else [(3.3, -.38, 20, 'e2622a'), (9.35, 7.98, 15, 'e2622a'), (8.3, 9.94, -10, '202226'), (5.2, 10.62, 200, '7a1f2a'), (9.3, -1.0, 10, '202226')]
        for x, z, a, c in B_:
            with k.at(x, .46, z, ry=a): S.backpack(k, c, '1b1d22', 6)
        for x, z in (((4.3, -1.1), (8.3, -4.4), (8.9, 9.3)) if late else ((3.9, -2.95), (8.9, -7.75), (6.0, 7.35))):
            with k.at(x, .752, z): k.lathe([(.055, 0), (.075, .055), (.07, .055), (.05, .008)], 'pl#f0ede2', 16); k.cyl((.11, .004, -.08), (.12, .004, .1), .003, 'pl#8a5a2f', n=5)
        for x, z in (((4.35, -2.4), (8.2, 2.0)) if late else ((4.5, -1.1), (8.3, 9.2), (9.1, 2.3))):
            with k.at(x, .752, z): bottle(k)
    return k
def fan_at(k, x):
    with k.at(x, 2.44, Z1 + .24): exfan(k)
SETS = {'phong': phong, 'lop-2010': lop, 'bao-ve-2012': lambda: lop(True), 'tren': tren, 'cangtin-2009': cangtin, 'cangtin-2012': lambda: cangtin(True)}
if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SETS: m = SETS[n]().done(); print(n, len(m['T']), 'triangles', len(m['lamps']), 'lamps', len(m['solids']), 'solids')
