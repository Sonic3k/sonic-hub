"""The school's rooms: the cream one of 22 April 2009, the green one as it was on 4 February 2010 and on 28 August 2012, the floor above with 225, its corridor and the
canteen (February and April 2009; 28 February 2012). Each is drawn to its pictures; where it lies in the building is guessed (plan.py)."""
from parts import *; import seats as S, green as G
from ground import fits, outer, CR
from plan import R1, R2, U, H, UP, Z1
DZ = .15
LIME = lambda h=H: [(0, .9, 'dado'), (.9, 1.08, 'greyband'), (1.08, h, 'lime')]
WAIN = lambda h=H: [(0, 1.1, 'wainscot'), (1.1, 1.14, 'mahd'), (1.14, h, 'creamw')]
CANT = lambda h=H: [(0, .92, 'orange'), (.92, 1.08, 'greyband'), (1.08, h, 'white2')]
def pier(k, x0, z0, x1, z1, rows, skip=''):
    for y0, y1, m in rows: block(k, x0, z0, x1, z1, m, y0, y1, skip, solid=False)
    k.solid((x0, 0, z0), (x1, rows[-1][1], z1))
def lid(k, x0, z0, x1, z1, y0=-.25, y1=3.5, holes={}, m='shell', t=.02):
    """the building round a room, for the light alone"""
    for f, c, a0, a1 in (('N', z0 - t, x0 - t, x1 + t), ('S', z1 + t, x0 - t, x1 + t), ('W', x0 - t, z0 - t, z1 + t), ('E', x1 + t, z0 - t, z1 + t)): face(k, f, c, a0, a1, m, holes.get(f, ()), y0, y1, lm=0)
    plane(k, x0 - t, z0 - t, x1 + t, z1 + t, m, y1, lm=0); plane(k, x0 - t, z0 - t, x1 + t, z1 + t, m, y0, up=False, lm=0)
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
    face(k, 'N', z1 + .8, xd - 1.4, xd + 1.4, 'litcream', y0=0, y1=H, lm=0)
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
    k = Kit(lm=30, small=.05); x0, x1 = R2.X; z0, z1 = R2.Z; xd = R2.DOOR; w = 1.3; W_ = [(x0 + 1.35, x0 + 4.85, 1.1, 2.95), (x0 + 5.3, x0 + 7.55, 1.1, 2.95)]; rows = LIME(); lid(k, x0 - .1, z0 - .35, x1 + .1, z1 + DZ, holes={'N': [(a - .1, b + .1, 1., 3.05) for a, b, *_ in W_]}); face(k, 'N', z1 + .8, xd - 1.4, xd + 1.4, 'litcream', y0=0, y1=H, lm=0)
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
def rail(k, pts, h=.95):
    p = [np.array([x, h, z]) for x, z in pts]; k.tube(p, .025, 'mahd', n=10)
    for a, b in zip(p, p[1:]): n = max(1, round(np.linalg.norm(b - a) / .13)); [k.cyl((q[0], 0, q[2]), (q[0], h, q[2]), .008, 'tin2', n=6, caps=False) for q in (a + (b - a) * i / n for i in range(n + 1))]
def head(k):
    """where the stair comes up: the landing round its well"""
    x0, z0, x1, z1 = U.HEAD; h = U.H; a0, b0, c0, d0, zs = 29.4, 11.0, 32.3, 6.95, 12.5; rows = WAIN(h); o = (z0 + .5, z0 + 2.5)
    for r in ((x0, z0, a0, z1), (a0, z0, c0, b0), (c0, z0, x1, d0)): plane(k, *r, 'darktile', o=(x0, z0))
    fits(k, x0, z0, a0, z1, [(x, z) for x in (24.2, 26.2, 28.2) for z in (5.9, 8.6, 11.3)], h, 1.2, .6, (x0, z0)); fits(k, a0, z0, c0, b0, [(30.8, 5.6), (30.8, 7.6), (30.8, 9.6)], h, 1.2, .6, (x0, z0)); fits(k, c0, z0, x1, d0, [(33.1, 5.7)], h, .6, 1.2, (x0, z0))
    bands(k, 'S', z0, x0, x1, rows, [(25.35, 26.65, 0, 2.17), (30.15, 31.45, 0, 2.17)]); [door2(k, 'S', a, z0, .12, 1.3, kind='b') for a in (26.0, 30.8)]; bands(k, 'E', x0, z0, z1, rows, [(*o, 0, 2.5)]); outer(k, 'N', z1, x0, a0, [(23.05, 27.25, 1.0, 2.75)], 'creamw', h, rows=rows, blinds_=False, sk=None, cols=3, trans=2.1); face(k, 'W', a0, zs, z1, 'creamw', y1=h)
    bands(k, 'W', x1, z0, d0, rows); k.solid((x0, 0, z0 - .2), (x1, h, z0)); k.solid((x1, 0, z0), (x1 + .2, h, d0)); k.solid((x0 - .15, 0, z0), (x0, h, o[0])); k.solid((x0 - .15, 0, o[1]), (x0, h, z1))
    rail(k, [(a0 - .06, zs + .02), (a0 - .06, b0 - .06), (c0 - .06, b0 - .06), (c0 - .06, d0 + .02)]); k.solid((a0 - .1, 0, b0 - .1), (a0, 1., zs)); k.solid((a0, 0, b0 - .1), (c0, 1., b0)); k.solid((c0 - .1, 0, d0), (c0, 1., b0))
    with on(k, 'S', 28.4, z0, 0): noticeboard(k, 2.0, 1.0, 1.32, 'board2')
    for i, (x, p) in enumerate(((24.0, 'poster3'),)):
        with on(k, 'S', x, z0, 0): picture(k, .5, .7, p, 1.45)
    with k.at(28.75, 0, 12.3): y = G.pot(k, .2, .34, 'pl#a85a3a', 'clay'); G.dracaena(k, 1.5, 3, 31, .9, .12, .8); k.solid((-.25, 0, -.25), (.25, 1.4, .25))
    with k.at(23.2, 0, z0 + .2): extinguisher(k); k.solid((-.09, 0, -.09), (.09, .5, .09))
    with k.at(24.3, 0, 12.55, ry=180): bench_(k)
def bench_(k):
    from ground import bench; bench(k)
def corr(k):
    """the corridor of the classrooms: red-brown boards to the height of a chair's back, brown doors, a bright window at its end"""
    x0, z0, x1, z1 = U.COR; h = U.H; rows = WAIN(h); w = 1.3; o = (z0 + .2, z1 - .2); a = U.DOOR; ds = [(5.4, z1, None), (-4.6, z1, 'no226')]; dn = [(4.2, 'no226'), (-1.8, None), (-6.6, None)]
    plane(k, x0, z0, x1 + .15, z1, 'darktile', o=(x0, z0)); fits(k, x0, z0, x1 + .15, z1, [(x, (z0 + z1) / 2) for x in (-7.2, -4.2, -1.2, 1.8, 4.8, 7.4)], h, 1.2, .6, (x0, z0))
    bands(k, 'N', z1, x0, x1, rows, [(c - w / 2, c + w / 2, 0, 2.17) for c in (a, ds[1][0])]); bands(k, 'S', z0, x0, x1, rows, [(c - w / 2, c + w / 2, 0, 2.17) for c, _ in dn]); door2(k, 'N', a, z1, .15, w, kind='b', open_=(97, 92), number='no225'); door2(k, 'N', ds[1][0], z1, .15, w, kind='b', number='no226'); [door2(k, 'S', c, z0, .15, w, kind='b') for c, _ in dn]
    outer(k, 'E', x0, z0, z1, [(z0 + .3, z1 - .3, .85, 2.7)], 'creamw', h, rows=rows, blinds_=False, sk=None, cols=3); face(k, 'W', x1, z0, z1, 'creamw', [(*o, 0, 2.5)], 0, h)
    k.solid((x0, 0, z0 - .15), (x1, h, z0)); k.solid((x0, 0, z1), (a - w / 2, h, z1 + .15)); k.solid((a + w / 2, 0, z1), (x1, h, z1 + .15)); k.solid((x1, 0, z0), (x1 + .15, h, o[0])); k.solid((x1, 0, o[1]), (x1 + .15, h, z1))
    for x, p, ww, hh, s, c in ((2.4, 'board3', 1.5, .75, 'N', z1), (6.6, 'board1', 1.8, .9, 'N', z1), (1.2, 'board2', 1.8, .9, 'S', z0)):
        with on(k, s, x, c, 0): noticeboard(k, ww, hh, 1.38, p)
    for x, p, s, c in ((-2.3, 'poster2', 'N', z1), (-6.9, 'poster0', 'N', z1), (-4.2, 'poster4', 'S', z0)):
        with on(k, s, x, c, 0): picture(k, .5, .7, p, 1.45)
    with k.at(3.2, 0, (z0 + z1) / 2, ry=90): hung(k, .36, .15, 2.62, 'exit', top=h)
def r225(k):
    """225: its windows on the street, the board on the west, the door by the board; folding chairs"""
    x0, z0, x1, z1 = U.A; h = U.H; rows = LIME(h); w = 1.3; a = U.DOOR; W_ = [(x0 + 1.0, x0 + 4.4, 1.1, 2.85), (x0 + 5.0, x0 + 8.4, 1.1, 2.85)]
    plane(k, x0, z0, x1, z1, 'darktile', o=(x0, z0)); fits(k, x0, z0, x1, z1, [(x, z) for x in (x0 + 2.0, x0 + 4.8, x0 + 7.6) for z in (z0 + 1.6, z1 - 1.7)], h, 1.2, .6, (x0, z0))
    outer(k, 'N', z1, x0, x1, W_, 'lime', h, rows=rows, blinds_=False, sk='greyskirt', cols=4, trans=2.3); sheets(k, 'N', z1, [(W_[0][0] - .05, W_[0][1] + .05, .12), (W_[1][0] - .05, W_[1][1] + .05, .0)], 1.05, 2.9, 'blindw', 21)
    bands(k, 'E', x0, z0, z1, rows); bands(k, 'W', x1, z0, z1, rows); bands(k, 'S', z0, x0, x1, rows, [(a - w / 2, a + w / 2, 0, 2.17)])
    for s, c, p, q, g_ in (('E', x0, z0, z1, ()), ('W', x1, z0, z1, ()), ('S', z0, x0, x1, [(a - w / 2 - .02, a + w / 2 + .02)])): skirt(k, s, c, p, q, g_, mat='greyskirt')
    k.solid((x0 - .1, 0, z0), (x0, h, z1)); k.solid((x1, 0, z0), (x1 + .1, h, z1))
    with on(k, 'E', z1 - 2.85, x0, 1.22): S.whiteboard(k, 3.6, 1.2)
    with on(k, 'E', z1 - 1.95, x0, 2.98):
        with k.at(0, 0, .06): S.slidescreen(k, 1.9, 1.42)
    with on(k, 'E', z1 - 3.75, x0, 2.66): clock(k, .15, (9, 50))
    with k.at(x0 + 1.25, 0, z1 - .75, ry=90): S.lectern(k); k.solid((-.42, 0, -.3), (.42, 1.2, .3))
    with on(k, 'S', x0 + .28, z0, 2.55, 14): speaker(k)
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
    """the stair's head, the corridor and 225"""
    k = Kit(lm=26, small=.05); ch, cc, ca = U.HEAD, U.COR, U.A
    with k.at(0, UP, 0):
        lid(k, ch[0], ch[1] - .1, ch[2] + .1, ch[3] + .36, holes={'S': [(22.9, 27.4, .9, 2.85)]}); lid(k, cc[0] - .36, cc[1] - .1, cc[2] + .15, ca[3] + .36, holes={'S': [(a - .1, b + .1, 1.0, 2.95) for a, b in ((ca[0] + 1.0, ca[0] + 4.4), (ca[0] + 5.0, ca[0] + 8.4))], 'W': [(cc[1] + .2, cc[3] - .2, .75, 2.8)]})
        # what is seen from here and lit with the ground floor or the canteen: a plain stand-in for the light
        for f, c, a, b in (('S', 11.02, 29.4, 32.3), ('E', 32.28, 6.95, 11.0), ('W', 33.9, 6.95, 12.5), ('N', 12.48, 29.4, 33.95)): face(k, f, c, a, b, 'shellin', y0=-4, y1=0 if f in 'SE' else U.H, lm=0)
        plane(k, 29.4, 6.95, 33.95, 12.5, 'shellin', -2.4, lm=0); plane(k, 29.35, 11.0, 33.95, 12.5, 'shellin', U.H, up=False, lm=0); plane(k, 32.3, 6.95, 33.95, 11.0, 'shellin', U.H, up=False, lm=0)
        head(k); corr(k); r225(k)
    return k
def fridge(k, seed=1):
    """a glass-fronted case of cold drinks"""
    g = R(seed); k.box(-.33, 0, -.3, .33, 1.95, .28, 'acwhite', r=.02, lm=24, skip='z'); k.box(-.29, .28, .20, .29, 1.62, .285, 'pl#20262b', lm=0); k.box(-.33, 1.66, .28, .33, 1.93, .30, 'pl#c02a24', r=.01, lm=0); cs = ['c62a22', 'e2a021', '2f8f3a', '1f4fa0', 'e8e6de', '7a3f1c']
    for y in (.32, .64, .96, 1.28):
        k.box(-.28, y - .012, .285, .28, y, .30, 'tin2', lm=0)
        for i in range(8): x = -.245 + i * .07; k.cyl((x, y, .292), (x, y + .17, .292), .026, 'pl#' + cs[g.integers(6)], n=8); k.cyl((x, y + .17, .292), (x, y + .22, .292), .011, 'pl#e8e8e4', n=6)
    k.quad((-.29, .28, .33), (.29, .28, .33), (.29, 1.62, .33), (-.29, 1.62, .33), 'wpane', lm=0); [k.box(x - .02, .26, .30, x + .02, 1.64, .335, 'tin2', lm=0) for x in (-.29, .29)]; k.solid((-.34, 0, -.3), (.34, 2, .34))
def booth(k):
    """a table where laptops were cleaned: the blower, the sprays, the machine on its stand (28 February 2012)"""
    k.box(-.7, 0, -.33, -.67, .72, .33, 'oak', lm=20); k.box(.67, 0, -.33, .7, .72, .33, 'oak', lm=20); k.box(-.7, .72, -.35, .7, .75, .35, 'oak', r=.004, lm=30); k.box(-.7, .75, -.35, -.67, .95, .0, 'oak', lm=0); k.box(.67, .75, -.35, .7, .95, .0, 'oak', lm=0); k.box(-.7, .95, -.35, .7, .975, .0, 'oak', r=.003, lm=30); k.box(-.67, .25, -.3, .67, .7, -.28, 'oak', lm=20)
    with k.at(.12, .977, -.17): S.laptop(k)
    with k.at(-.42, .985, -.17, ry=20): k.ball(0, .08, 0, .085, 'pl#e8901e', 14, 9); k.tube([(0, .08, .05), (.12, .07, .10), (.22, .05, .12)], [.035, .03, .022], 'pl#e8901e', n=10); k.box(-.03, .15, -.05, .03, .19, .07, 'pl#1d1f22', r=.01, lm=0)
    for x, c, hh in ((-.30, 'e6e9ea', .24), (-.17, '3f8fd0', .17), (-.08, 'e2c23a', .16)):
        with k.at(x, .752, .18): k.lathe([(.028, 0), (.03, .01), (.03, hh * .8), (.012, hh * .88), (.012, hh)], 'pl#' + c, 12)
    k.box(.12, .752, .05, .44, .80, .28, 'pl#eceeee', r=.008, lm=0); k.solid((-.72, 0, -.36), (.72, 1.0, .36))
def cangtin(late=False):
    """the canteen: white above, grey, orange below; benches of green tube, with white slats in 2009, with boards by 2012"""
    k = Kit(lm=20, small=.05); x0, z0, x1, z1 = U.CAN; h = U.H; rows = CANT(h); oe = (U.HEAD[1] + .5, U.HEAD[1] + 2.5); ow = (U.COR[1] + .2, U.COR[3] - .2); W_ = [(x0 + .9, x0 + 6.3, .95, 2.8), (x0 + 7.5, x0 + 13.3, .95, 2.8)]; K = (x0 + 2.2, x0 + 10.4, 1.08, 2.42)
    with k.at(0, UP, 0):
        lid(k, x0 - .16, z0 - 2.3, x1 + .16, z1 + .36, holes={'S': [(a - .1, b + .1, .85, 2.9) for a, b, *_ in W_]}); [face(k, f, c, *q, 'litcream', y0=0, y1=2.5, lm=0) for f, c, q in (('E', x0 - .155, ow), ('W', x1 + .155, oe))]
        plane(k, x0, z0, x1, z1, 'greytile', o=(x0, z0)); fits(k, x0, z0, x1, z1, [(x, z) for x in (x0 + 2.2, x0 + 5.6, x0 + 9.0, x0 + 12.4) for z in (z0 + 1.6, z0 + 4.9, z0 + 8.2, z0 + 11.5)], h, 1.2, .6, (x0, z0))
        outer(k, 'N', z1, x0, x1, W_, 'white2', h, rows=rows, blinds_=False, sk=None, cols=4, trans=1.95); bands(k, 'E', x0, z0, z1, rows, [(*ow, 0, 2.5), (z0 + 1.75, z0 + 3.05, 0, 2.17)]); bands(k, 'W', x1, z0, z1, rows, [(*oe, 0, 2.5)]); bands(k, 'S', z0, x0, x1, rows, [K])
        for s, c, cc, q in (('E', x0, x0 - .15, ow), ('W', x1, x1 + .15, oe)): p0, p1 = sorted((c, cc)); face(k, 'S', q[0], p0, p1, 'white2', y1=2.5); face(k, 'N', q[1], p0, p1, 'white2', y1=2.5); plane(k, p0, q[0], p1, q[1], 'white2', 2.5, up=False); plane(k, p0, q[0], p1, q[1], 'greytile', 0, o=(x0, z0)); k.solid((p0, 0, z0), (p1, h, q[0])); k.solid((p0, 0, q[1]), (p1, h, z1))
        for s, c, a, b, g_ in (('E', x0, z0, z1, [ow, (z0 + 1.73, z0 + 3.07)]), ('W', x1, z0, z1, [oe]), ('S', z0, x0, x1, ()), ('N', z1, x0, x1, ())): skirt(k, s, c, a, b, g_, mat='greyskirt')
        door2(k, 'E', z0 + 2.4, x0, .15, 1.3, kind='g'); [pier(k, x - .25, z - .25, x + .25, z + .25, rows) for x in (x0 + 5.0, x0 + 9.9) for z in (z0 + 4.2, z0 + 9.0)]
        # the hatch and the kitchen behind it
        kx0, kx1, ky0, ky1 = K; [face(k, f, c, z0 - .2, z0, 'white2', y0=ky0, y1=ky1) for f, c in (('E', kx0), ('W', kx1))]; plane(k, kx0, z0 - .2, kx1, z0, 'white2', ky1, up=False); k.box(kx0 - .1, ky0 - .05, z0 - .45, kx1 + .1, ky0, z0 + .42, 'marblew', r=.006, lm=24); k.box(kx0, 0, z0, kx1, ky0 - .05, z0 + .34, 'counter', lm=24, skip='zyY'); k.solid((x0, 0, z0 - .3), (x1, h, z0)); k.solid((kx0, 0, z0), (kx1, 1.1, z0 + .42))
        q = z0 - 2.2; plane(k, x0, q, x1, z0 - .2, 'greytile', o=(x0, z0)); plane(k, x0, q, x1, z0 - .2, 'plaster', h, up=False); face(k, 'S', q, x0, x1, 'kitchen', y1=h); face(k, 'N', z0 - .2, x0, x1, 'white2', [K], y1=h, lm=0); [fitting(k, x, z0 - 1.2, h - .002, 1.2, .6) for x in (x0 + 3.6, x0 + 6.6, x0 + 9.4)]; [face(k, f, c, q, z0 - .2, 'white2', y1=h) for f, c in (('E', x0), ('W', x1))]
        for i in range(3): k.box(kx0 + .3 + i * 2.7, 1.5, q, kx0 + 2.5 + i * 2.7, 1.53, q + .34, 'tin2', lm=0); k.box(kx0 + .3 + i * 2.7, 1.9, q, kx0 + 2.5 + i * 2.7, 1.93, q + .34, 'tin2', lm=0)
        for i in range(24):
            j, y = i % 12, (1.53, 1.93)[i // 12]; x = kx0 + .5 + (j // 4) * 2.7 + (j % 4) * .52; r = (.10, .085, .12, .075, .11)[i % 5]
            with k.at(x, y, q + .17): k.lathe([(r * .85, 0), (r, .015), (r, r * 1.5), (r * 1.04, r * 1.52), (r * .9, r * 1.62), (.02, r * 1.75)], 'tin2' if i % 3 else 'pl#e8e6dc', 16)
        for i, x in enumerate(np.arange(kx0 + .5, kx1 - 1.9, .47)):
            with k.at(x, ky0, z0 - .12): k.lathe([(.17, .0), (.19, .02), (.20, .09), (.205, .095), (.19, .09), (.18, .05)], 'tin2', 18); k.disc(.18, .06, 'pl#%s' % ['8f5a2a', 'c9a24a', '4f7f35', 'b8431f', 'e4d9b8', '7a3f1c', 'd98a2c', '5f8f3a'][i % 8], 18)
        k.quad((kx0 + .2, ky0 + .02, z0 + .30), (kx1 - 1.6, ky0 + .02, z0 + .30), (kx1 - 1.6, ky0 + .36, z0 + .14), (kx0 + .2, ky0 + .36, z0 + .14), 'wpane', lm=0); [k.cyl((x, ky0, z0 + .14), (x, ky0 + .36, z0 + .14), .01, 'tin2', n=8) for x in np.linspace(kx0 + .2, kx1 - 1.6, 5)]; k.box(kx0 + .15, ky0 + .355, z0 - .05, kx1 - 1.55, ky0 + .37, z0 + .18, 'tin2', lm=0)
        for i in range(3):
            with k.at(kx1 - .42 - i * .36, ky0, z0 + .05): [k.box(-.15, j * .016, -.2, .15, j * .016 + .009, .2, 'pl#%s' % ('d9dcdc' if i != 1 else 'c8743a'), r=.004, lm=0) for j in range(9 + 4 * i)]
        for i, (x, p) in enumerate(((x0 + 3.9, 'menu'), (x0 + 6.3, 'menu2'), (x0 + 8.7, 'menu'))):
            with on(k, 'S', x, z0, 0): picture(k, 1.7, .46, p, 2.52, .05, 'alu')
        for x in (x0 + 11.4, x0 + 12.2):
            with k.at(x, 0, z0 + .36): fridge(k, int(x * 10))
        with k.at(x0 + 13.0, 0, z0 + .3): k.box(-.16, 0, -.16, .16, .95, .16, 'acwhite', r=.02, lm=20); k.lathe([(.13, .95), (.135, 1.0), (.135, 1.28), (.12, 1.34), (.02, 1.36)], 'pl#8fc3dc', 18); k.solid((-.2, 0, -.2), (.2, 1.4, .2))
        # what hangs on the walls and from the ceiling
        for a, p, ww, hh, y in ((z1 - .75, 'print1', .42, .95, 1.42), (z1 - 1.75, 'print2', .75, .5, 1.62), (z1 - 2.85, 'print0', .52, .72, 1.50), (z1 - 4.2, 'print3', .85, .55, 1.6), (z1 - 5.3, 'print4', .3, .9, 1.42)):
            with on(k, 'W', a, x1, 0): picture(k, ww, hh, p, y, .03, 'blacksteel')
        for a, p, ww, hh, y in ((z1 - 1.2, 'print3', .85, .55, 1.6), (z1 - 3.4, 'print0', .52, .72, 1.5), (z0 + 4.0, 'print2', .75, .5, 1.6)):
            with on(k, 'E', a, x0, 0): picture(k, ww, hh, p, y, .03, 'blacksteel')
        for x, z in ((x0 + 3.6, z0 + 3.4), (x0 + 7.4, z0 + 3.4), (x0 + 11.4, z0 + 3.4), (x0 + 3.6, z0 + 9.8), (x0 + 7.4, z0 + 9.8), (x0 + 11.4, z0 + 9.8)):
            with k.at(x, h, z): wallfan(k, (x * 70 + z * 30) % 360)
        with k.at(x0 + 7.4, 0, z0 + 6.9, ry=90): hung(k, 1.1, .36, 2.36, 'sign_can', top=h)
        with k.at(x0 + 11.6, 0, z0 + 6.3, ry=90): hung(k, .7, .4, 2.3, 'sign_up', top=h)
        for x, z, s, sd in ((x1 - .45, z1 - .45, 1.55, 3), (x0 + .45, z1 - .45, 1.35, 4)):
            with k.at(x, 0, z): y = G.pot(k, .22, .36, 'pl#a85a3a', 'clay'); G.dracaena(k, s, 3, sd, .95, .13, .85); k.solid((-.28, 0, -.28), (.28, 1.5, .28))
        with k.at(x0 + 5.0, 0, z0 + 9.62): y = G.pot(k, .2, .32, 'potw', 'tall'); G.zamia(k, 8, 24, 1.1, y); k.solid((-.24, 0, -.24), (.24, 1., .24))
        # tables and benches
        ben = (lambda kk: S.boardbench(kk)) if late else (lambda kk: S.greenbench(kk))
        def unit(x, z, a, both=True):
            with k.at(x, 0, z, ry=a):
                S.greentable(k, 1.8, 'tabletop' if late else 'pl#e6e9e7')
                for s in ((1, -1) if both else (-1,)):
                    with k.at(0, 0, -s * .62, ry=0 if s > 0 else 180): ben(k)
                k.solid((-.92, 0, -.36), (.92, .78, .36)); [k.solid((-.92, 0, -s * .62 - .28), (.92, .86, -s * .62 + .24)) for s in ((1, -1) if both else (-1,))]
        ux = (x1 - 1.05, x1 - 3.35) ; uz = [z1 - 1.35 - i * 1.95 for i in range(3)]
        for x in ux:
            for z in uz: unit(x, z, 0)
        for x in (x0 + 1.3,):
            for z in uz: unit(x, z, 0)
        if not late:
            for x in (x0 + 7.45,):
                for z in (z1 - 1.35, z1 - 3.3, z0 + 5.4): unit(x, z, 0)
            unit(x1 - 1.05, z0 + 2.2, 0); unit(x1 - 3.35, z0 + 2.2, 0)
        else:
            unit(x1 - 1.05, z0 + 2.2, 0)
            with k.at(x0 + 7.4, 0, z0 + 8.6, ry=15): booth(k)
            chairs(k, [(x0 + 7.15, z0 + 7.75, 20)], 'blueseat', 4)
        for x, z, a in ((x1 - 1.3, uz[0], 180), (x1 - 3.0, uz[1], 0), (x0 + 1.5, uz[1], 180)):
            with k.at(x, .752, z, ry=a): S.laptop(k)
        for x, z, a, c in ((x1 - 3.7, uz[0] + .62, 20, 'e2622a'), (x0 + .9, uz[2] - .62, 200, '202226'), (x1 - .7, uz[2] + .6, 10, '7a1f2a')):
            with k.at(x, .46, z, ry=a): S.backpack(k, c, '1b1d22', 6)
        for x, z in ((x1 - .8, uz[1]), (x1 - 3.6, uz[2]), (x0 + 1.0, uz[0])):
            with k.at(x, .752, z): k.lathe([(.055, 0), (.075, .055), (.07, .055), (.05, .008)], 'pl#f0ede2', 16); k.cyl((.11, .004, -.08), (.12, .004, .1), .003, 'pl#8a5a2f', n=5)
    return k
SETS = {'phong': phong, 'lop-2010': lop, 'bao-ve-2012': lambda: lop(True), 'tren': tren, 'cangtin-2009': cangtin, 'cangtin-2012': lambda: cangtin(True)}
if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SETS: m = SETS[n]().done(); print(n, len(m['T']), 'triangles', len(m['lamps']), 'lamps', len(m['solids']), 'solids')
