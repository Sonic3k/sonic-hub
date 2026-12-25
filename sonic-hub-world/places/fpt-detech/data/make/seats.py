"""The school's furniture, each after his pictures: what stands in the hall (28/4/2009), the classrooms (2/2009, 4/2009, 10/2009, 2/2010), the canteen (4/2009, 2/2012),
the room of the defence (28/8/2012). Each stands on y 0 about x 0, z 0, its front to +z."""
from parts import *
CH = 'chrome'
def bar(k, pts, r=.011, mat=CH, n=7, **o): k.tube(pts, r, mat, n=n, **o)
def soft(pts, m=4):
    """a path with its corners rounded"""
    P_ = np.array(pts, float); o = [P_[0]]
    for a, b, c in zip(P_, P_[1:], P_[2:]):
        r = min(np.linalg.norm(b - a), np.linalg.norm(c - b)) * .45; r = min(r, .06); p, q = b + nrm(a - b) * r, b + nrm(c - b) * r; o += [(1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q for t in np.linspace(0, 1, m)]
    return np.array(o + [P_[-1]])
def pad(k, w, d, t, mat, y=0, round_=.28, dome=.012, n=8):
    """a cushion of rounded outline lying in x, z, its underside at y"""
    a = np.linspace(0, 2 * np.pi, 4 * n + 1)[:-1]; e = 1.2 / round_ - 1; X = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / (e + 2)) * w / 2; Z = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / (e + 2)) * d / 2; rows, N = [], []
    for s, yy, ny in ((.95, 0, -.6), (1, t * .35, 0), (.99, t * .7, .35), (.94, t, .8), (.6, t + dome * .8, 1), (.001, t + dome, 1)): rows.append(np.stack([X * s, np.full_like(X, y + yy), -Z * s], 1)); q = np.stack([np.cos(a) * math.sqrt(max(0, 1 - ny * ny)), np.full_like(X, ny), -np.sin(a) * math.sqrt(max(0, 1 - ny * ny))], 1); N.append(nrm(q))
    k.ring(rows, N, mat, lm=0)
def backrest(k, w, h, mat, y, z, lean=12, curve=.03, t=.03, n=8, shape=0., back=None):
    """a curved back: its foot at y, z; shape: how much narrower its foot is; back: what its rear wears"""
    u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(0, 1, 6)); c = 1 - .12 * np.abs(2 * v - 1) ** 6; wd = w / 2 * c * (1 - shape * (1 - v)); vv = v * h * (1 - .06 * np.abs(u) ** 5 * np.sign(v - .5)); la = math.tan(math.radians(lean)); zz = curve * u * u - la * vv; b = np.clip((1 - np.abs(u) ** 6) * (1 - np.abs(2 * v - 1) ** 6), 0, 1) ** .5
    k.net(np.stack([u * wd, y + vv, z + zz + b * t * .5], 2), mat, lm=0); k.net(np.stack([-u * wd, y + vv, z + (curve * u * u - la * vv) - b * t * .5], 2), back or mat, lm=0)
def foldchair(k, open_=True):
    """chrome tube, a green seat, the back's rear of pale board: the classrooms of spring 2009"""
    for s in (1, -1): bar(k, soft([(s * .2, .02, .24), (s * .205, .46, .02), (s * .2, .84, -.20)]), .0105); bar(k, soft([(s * .19, .02, -.24), (s * .19, .42, .15)]), .0105); k.cyl((s * .2, 0, .247), (s * .2, .03, .235), .013, 'rubber', n=7); k.cyl((s * .19, 0, -.247), (s * .19, .03, -.235), .013, 'rubber', n=7)
    bar(k, [(-.2, .10, .20), (.2, .10, .20)], .008); bar(k, [(-.19, .12, -.19), (.19, .12, -.19)], .008); bar(k, soft([(-.2, .84, -.20), (-.17, .885, -.215), (.17, .885, -.215), (.2, .84, -.20)]), .0105)
    with k.at(0, 0, .0, rx=-2): pad(k, .39, .37, .03, 'vinylgreen', .435)
    backrest(k, .385, .20, 'vinylgreen', .66, -.115, 26, .016, .022, back='pl#d9cfae')
def tealchair(k, mat='teal'):
    """a black tube bent into a sled, a teal seat and back: the ground floor's rooms"""
    for s in (1, -1): bar(k, soft([(s * .225, .43, -.17), (s * .225, .435, .21), (s * .225, .016, .20), (s * .225, .016, -.24)]), .0125, 'blacksteel')
    bar(k, [(-.225, .016, -.24), (.225, .016, -.24)], .0125, 'blacksteel'); bar(k, soft([(-.13, .425, -.10), (-.13, .43, -.20), (-.12, .78, -.27)]), .011, 'blacksteel'); bar(k, soft([(.13, .425, -.10), (.13, .43, -.20), (.12, .78, -.27)]), .011, 'blacksteel'); bar(k, [(-.225, .43, -.13), (.225, .43, -.13)], .011, 'blacksteel')
    pad(k, .47, .45, .055, mat, .435, .34, .018); backrest(k, .43, .38, mat, .53, -.195, 9, .045, .05, shape=.10)
def sledchair(k):
    """chrome sled, green seat and back: the meeting of October 2009"""
    for s in (1, -1): bar(k, soft([(s * .225, .82, -.27), (s * .23, .45, -.19), (s * .235, .435, .20), (s * .235, .014, .24), (s * .235, .014, -.25), (s * .225, .43, -.12)]), .0095)
    pad(k, .44, .42, .03, 'vinylgreen', .43, .2, .008); backrest(k, .44, .33, 'vinylgreen', .50, -.20, 10, .03, .022)
def plychair(k, mat='oak'):
    """a shell of pale plywood with a waist, on four chrome legs: the tables behind the glass"""
    n, m = 8, 14; v = np.linspace(0, 1, m + 1); prof = []
    for t in v:
        if t < .45: q = t / .45; prof.append((.45 - .008 * math.sin(math.pi * q), .21 - .36 * q, .215 * (1 - .05 * (2 * q - 1) ** 4) * (1 - .10 * max(0, q - .6))))
        else: q = (t - .45) / .55; prof.append((.45 + .39 * q ** 1.05, -.15 - .10 * q - .02 * math.sin(math.pi * q), .10 + .13 * math.sin(math.pi * min(1, .12 + .80 * q)) ** .8 if q < .97 else .10))
    prof = np.array(prof); u = np.linspace(-1, 1, n + 1); G = np.zeros((m + 1, n + 1, 3))
    for j, (y, z, w) in enumerate(prof): q = max(0, v[j] - .45) / .55; G[j] = np.stack([u * w, y + .012 * u * u * (1 - q), z + .035 * u * u * q], 1)
    k.net(G[:, ::-1], mat, lm=0); nn = nrm(np.cross(np.gradient(G[:, ::-1], axis=1), np.gradient(G[:, ::-1], axis=0))); k.net((G[:, ::-1] - nn * .011)[:, ::-1], mat, lm=0)
    for sx in (1, -1):
        for sz in (1, -1): bar(k, soft([(sx * .05, .432, sz * .06 + .02), (sx * .13, .43, sz * .10 + .02), (sx * .215, .0, sz * .205 + .01)]), .0085)
def slatseat(k, L=2.1, D_=.45, y=.435, out_=0., n=4):
    """boards on black brackets that lean against a planter behind them (its face at z 0): the hall's benches"""
    w = L / n
    for i in range(n): k.box(-L / 2 + i * w + .004, y - .025, .02, -L / 2 + (i + 1) * w - .004, y, .02 + D_, 'benchwood', r=.004, lm=30)
    k.box(-L / 2 + .03, y - .06, .05, L / 2 - .03, y - .026, .08, 'blacksteel', lm=0); k.box(-L / 2 + .03, y - .06, D_ - .08, L / 2 - .03, y - .026, D_ - .05, 'blacksteel', lm=0)
    for x in np.linspace(-L / 2 + .18, L / 2 - .18, 3): beam(k, (x, y - .05, D_ - .04), (x, .02, .07), .05, .03, 'blacksteel', lm=0); k.box(x - .06, 0, .0, x + .06, .012, .15, 'blacksteel', lm=0); k.box(x - .02, y - .17, .0, x + .02, y - .03, .02, 'blacksteel', lm=0)
def table(k, w=1.2, d=.5, h=.74, top='oak', edge='pl#8a3f22', leg='greysteel', plain=False):
    """a board with an edge of red brown on two legs of grey steel, each a post and a foot"""
    k.box(-w / 2, h - .028, -d / 2, w / 2, h, d / 2, top, r=.006, lm=34, mats={'x': edge, 'X': edge, 'z': edge, 'Z': edge}, grain='x')
    for s in (1, -1): x = s * (w / 2 - .09); [k.box(x - .018, .02, z - .018, x + .018, h - .03, z + .018, leg, lm=0, skip='yY') for z in (-d * .34, d * .34)]; k.box(x - .018, .0, -d * .46, x + .018, .035, d * .46, leg, lm=0); k.box(x - .016, h - .07, -d * .44, x + .016, h - .03, d * .44, leg, lm=0)
    k.box(-w / 2 + .1, h - .10, -.014, w / 2 - .1, h - .06, .014, leg, lm=0); k.box(-w / 2 + .1, .18, -d * .34 - .012, w / 2 - .1, .205, -d * .34 + .012, leg, lm=0)
def desk(k, w=1.2, d=.5, h=.75):
    """a desk of red-brown board with a shelf, its front a sheet of grey steel punched with holes, its sides brackets with three holes; one sits on its -z side"""
    k.box(-w / 2, h - .025, -d / 2, w / 2, h, d / 2, 'deskwood2', r=.005, lm=34, grain='x'); k.box(-w / 2 + .05, h - .22, -d / 2 + .06, w / 2 - .05, h - .205, d / 2 - .09, 'deskwood2', lm=24, grain='x')
    k.box(-w / 2 + .05, .22, d / 2 - .07, w / 2 - .05, h - .03, d / 2 - .06, 'greysteel', lm=30); g = R(int(w * 100)); q = [(x, y) for y in np.arange(.30, h - .1, .085) for x in np.arange(-w / 2 + .14, w / 2 - .1, .115)]
    for x, y in q: k.add([[x + .009 * math.cos(a), y + .009 * math.sin(a), d / 2 - .0592] for a in np.linspace(0, 2 * math.pi, 8)[:-1]], [[0, 0, 1]] * 7, np.zeros((7, 2)), [[0, i, i + 1] for i in range(1, 6)], 'dark', lm=0)
    for s in (1, -1):
        x = s * (w / 2 - .05); k.box(x - .02, .0, d / 2 - .1, x + .02, h - .03, d / 2 - .05, 'greysteel', lm=0); k.box(x - .02, 0, -d / 2 + .02, x + .02, .035, d / 2 - .02, 'greysteel', lm=0)
        for f in (1, -1): xx = x + f * .004; k.add([[xx, h - .03, -d / 2 + .05], [xx, h - .03, d / 2 - .06], [xx, h - .24, d / 2 - .06], [xx, h - .12, -d / 2 + .05]], [[f, 0, 0]] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]] if f > 0 else [[0, 2, 1], [0, 3, 2]], 'greysteel', lm=0)
        for z, r in ((-.10, .018), (.0, .022), (.10, .026)): [k.add([[x + f * .0055, h - .09 + r * math.cos(a), z + r * math.sin(a)] for a in np.linspace(0, 2 * math.pi, 11)[:-1]], [[f, 0, 0]] * 10, np.zeros((10, 2)), [[0, i, i + 1] if f > 0 else [0, i + 1, i] for i in range(1, 9)], 'dark', lm=0) for f in (1, -1)]
def roundtable(k, r=.55, h=.74):
    """a round top on crossed boards, a small flag of blue on it"""
    k.lathe([(r - .01, h - .026), (r, h - .022), (r, h - .004), (r - .004, h)], 'tabletop', 40); k.disc(r - .004, h, 'tabletop', 40, lm=30); k.disc(r - .01, h - .026, 'tabletop', 40, up=False)
    for a in (0, 90):
        with k.at(ry=a): k.box(-.32, 0, -.012, .32, h - .026, .012, 'wainscot', lm=20)
    k.cyl((0, h, 0), (0, h + .012, 0), .035, 'pl#1c3f9c', n=14); k.cyl((0, h, 0), (0, h + .15, 0), .004, 'chrome', n=6)
def lectern(k, monitor=True, mic=True):
    """a box of pale and red veneer with a screen on it"""
    k.box(-.4, 0, -.28, .4, 1.02, .28, 'benchwood#ffdca0', r=.006, lm=26, grain='x'); k.box(-.42, 1.02, -.30, .42, 1.05, .30, 'deskwood2', r=.005, lm=30); [k.box(-.4, y, .2805, .4, y + .006, .282, 'dark', lm=0) for y in (.34, .68)]
    if monitor:
        with k.at(-.06, 1.05, -.05): k.box(-.11, 0, -.09, .11, .015, .09, 'blacksteel', r=.004, lm=0); k.box(-.02, .01, -.03, .02, .16, .0, 'blacksteel', lm=0); k.box(-.21, .10, .0, .21, .43, .04, 'blacksteel', r=.008, lm=0); k.quad((.19, .125, -.0005), (-.19, .125, -.0005), (-.19, .405, -.0005), (.19, .405, -.0005), 'monitor', lm=0)
    if mic: k.cyl((.28, 1.05, .1), (.28, 1.06, .1), .05, 'blacksteel', n=12); bar(k, soft([(.28, 1.05, .1), (.28, 1.2, .1), (.24, 1.33, -.05)]), .005, 'blacksteel'); k.ball(.24, 1.335, -.055, .016, 'blacksteel', 8, 6)
def slidescreen(k, w=2.0, h=1.5, on=True):
    """a pull-down screen: its case at y 0, hanging below"""
    k.box(-w / 2 - .08, -.09, 0, w / 2 + .08, 0, .10, 'acwhite', r=.01, lm=0); y = -.12 - h; k.box(-w / 2 - .05, y - .05, .045, w / 2 + .05, -.09, .05, 'blacksteel', lm=0); k.quad((-w / 2, y, .052), (w / 2, y, .052), (w / 2, y + h, .052), (-w / 2, y + h, .052), 'slide' if on else 'screenw', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=16); k.cyl((-w / 2 - .06, y - .055, .048), (w / 2 + .06, y - .055, .048), .012, 'acwhite', n=8); k.box(-.002, y - .4, .048, .002, y - .06, .05, 'acwhite', lm=0)
def whiteboard(k, w=3.6, h=1.2, tray=True): k.quad((-w / 2, 0, .012), (w / 2, 0, .012), (w / 2, h, .012), (-w / 2, h, .012), 'whiteb', uv=[[0, 0], [1.5, 0], [1.5, 1], [0, 1]], lm=16); k.box(-w / 2, 0, 0, w / 2, h, .011, 'alu', lm=0, skip='zZ'); tray and k.box(-w / 2, -.14, 0, w / 2, 0, .03, 'wainscot', lm=20, r=.004)
def screenbox(k, w=1.05, h=.27, d=.2):
    """an air conditioner on a wall, its back to z 0, its foot at y 0"""
    k.box(-w / 2, 0, 0, w / 2, h, d, 'acwhite', r=.03, skip='z', lm=30); k.box(-w / 2 + .05, .012, d - .05, w / 2 - .05, .05, d + .002, 'pl#c9cdcc', lm=0); k.box(-w / 2 + .06, -.001, .05, w / 2 - .06, .001, d - .05, 'dark', lm=0)
def counter(k, L=3.2, h=1.12, d=.62, stripe=True):
    """the students' desk: squares of veneer below, a band of pale blue board, the three stripes, a sheet of glass on top"""
    k.box(-L / 2, 0, -d, L / 2, .62, 0, 'counter', lm=26, skip='y', mats={'Y': 'white', 'z': 'oak'}); k.box(-L / 2, .74, -.03, L / 2, 1.02, 0, 'pl#b8cdd6', lm=26, skip='')
    for m, y in (('sgreen', .625), ('sorange', .665), ('sblue', .705)): k.box(-L / 2, y, -.03, L / 2, y + .037, .001, m, lm=0, skip='yY')
    k.box(-L / 2 - .01, 1.02, -.32, L / 2 + .01, 1.05, .03, 'white', r=.005, lm=26); k.box(-L / 2, .72, -d, L / 2, .745, -.03, 'white', lm=26); [k.box(x - .035, 0, -.04, x + .035, 1.02, .012, 'wainscot', lm=0) for x in np.linspace(-L / 2 + .035, L / 2 - .035, max(2, round(L / 1.35) + 1))]; k.box(-L / 2, 1.14, -.30, L / 2, 1.148, .06, 'greenpane', lm=0); [k.cyl((x, 1.05, -.1), (x, 1.14, -.1), .012, 'chrome', n=8) for x in np.linspace(-L / 2 + .3, L / 2 - .3, max(2, round(L / 1.35)))]
def pcset(k, on=False): k.box(-.11, 0, -.09, .11, .012, .09, 'blacksteel', lm=0); k.box(-.02, .01, -.02, .02, .12, .0, 'blacksteel', lm=0); k.box(-.2, .08, .0, .2, .39, .035, 'blacksteel', r=.006, lm=0); k.quad((-.18, .1, .0355), (.18, .1, .0355), (.18, .365, .0355), (-.18, .365, .0355), 'monitor', lm=0); k.box(-.21, 0, .14, .21, .018, .28, 'blacksteel', r=.004, lm=0)
def cabinet(k, w=1.2, h=1.9, d=.42, glass=True, mat='wainscot', seed=1):
    """a bookcase of red veneer with panes in its upper doors, files behind them"""
    k.box(-w / 2, 0, -d, w / 2, h, 0, mat, lm=24, r=.005, grain='y', skip='zZ' if glass else 'z'); n = 2; dw = w / n; y1 = h - .06; y0 = .78 if glass else .06; g = R(seed)
    if glass:
        k.box(-w / 2, 0, -.02, w / 2, y0 - .04, 0, mat, lm=24, grain='y', skip='z'); k.quad((-w / 2 + .02, y0, -d + .02), (w / 2 - .02, y0, -d + .02), (w / 2 - .02, y1, -d + .02), (-w / 2 + .02, y1, -d + .02), mat, lm=16)
        for j in range(3):
            y = y0 + j * (y1 - y0) / 3; k.box(-w / 2 + .02, y - .012, -d + .02, w / 2 - .02, y + .006, -.03, mat, lm=0); x = -w / 2 + .05
            while x < w / 2 - .1:
                t = g.uniform(.03, .07); hh = g.uniform(.22, .30)
                if g.random() < .8: k.box(x, y + .006, -.28, x + t - .003, y + .006 + hh, -.05, 'pa#' + ['2f4f7a', '7a3030', '3a6a4a', 'd8d2c0', '444a54', 'b8b4a8', '9a6a3a'][g.integers(7)], lm=0)
                x += t
        for i in range(n):
            x0, x1 = -w / 2 + i * dw + .004, -w / 2 + (i + 1) * dw - .004; q = .05; [k.box(a, b, -.018, c, d_, 0, mat, lm=0, grain='y') for a, b, c, d_ in ((x0, y0 - .03, x0 + q, h - .02), (x1 - q, y0 - .03, x1, h - .02), (x0 + q, y0 - .03, x1 - q, y0 + .03), (x0 + q, h - .08, x1 - q, h - .02))]; k.quad((x0 + q, y0 + .03, -.008), (x1 - q, y0 + .03, -.008), (x1 - q, h - .08, -.008), (x0 + q, h - .08, -.008), 'wpane', lm=0)
    else: [k.box(-w / 2 + i * dw + .004, .05, 0, -w / 2 + (i + 1) * dw - .004, h - .02, .018, mat, lm=24, grain='y', r=.003, skip='z') for i in range(n)]
    for i in range(n): x = -.04 if i == 0 else .04; k.box(x - .006, h * .48, .018 if not glass else 0, x + .006, h * .48 + .12, .035, 'tin2', lm=0)
def sofa(k, L=1.9, mat='creamsofa'):
    k.box(-L / 2, .06, -.42, L / 2, .30, .36, mat, r=.03, lm=20); n = max(1, round(L / .65)); w = (L - .34) / n
    for i in range(n): x = -L / 2 + .17 + (i + .5) * w; k.box(x - w / 2 + .004, .30, -.24, x + w / 2 - .004, .45, .38, mat, r=.045, lm=20); k.box(x - w / 2 + .004, .42, -.44, x + w / 2 - .004, .84, -.20, mat, r=.06, lm=20)
    for s in (1, -1): k.box(*sorted((s * L / 2, s * (L / 2 - .17)))[:1], .06, -.44, sorted((s * L / 2, s * (L / 2 - .17)))[1], .60, .38, mat, r=.05, lm=20)
def glasstable(k, w=1.1, d=.6): k.box(-w / 2, .42, -d / 2, w / 2, .432, d / 2, 'greenpane', lm=0); k.box(-w / 2 + .05, .16, -d / 2 + .05, w / 2 - .05, .175, d / 2 - .05, 'wainscot', lm=20); [k.cyl((sx * (w / 2 - .06), 0, sz * (d / 2 - .06)), (sx * (w / 2 - .06), .42, sz * (d / 2 - .06)), .02, 'tin2', n=8) for sx in (1, -1) for sz in (1, -1)]
# ── the canteen ──
def greenbench(k, L=1.8, slats=True, back=True):
    """a long seat of green tube: three long white boards to sit on, a back of short ones, four across and three up, under a rail bent round at its ends (22 April 2009)"""
    r = .0165; G = 'greensteel'; w = 'pl#e4e7e6'; e = L / 2 - .05
    for s in (1, -1): x = s * (L / 2 - .06); k.box(x - r, 0, .19 - r, x + r, .44, .19 + r, G, lm=0); k.box(x - r, 0, -.2 - r, x + r, .44, -.2 + r, G, lm=0); k.box(x - r, .40, -.181, x + r, .43, .171, G, lm=0); k.box(x - r, .10, -.181, x + r, .13, .171, G, lm=0)
    k.tube(soft([(-e, .42, -.2), (-e, .93, -.2), (e, .93, -.2), (e, .42, -.2)], 4), .019, G, n=6); [k.box(-e, y - .008, -.212, e, y + .008, -.196, G, lm=0) for y in (.60, .755)]; k.box(-L / 2 + .079, .40, .175, L / 2 - .079, .43, .205, G, lm=0); k.box(-L / 2 + .079, .10, -.2 - r, L / 2 - .079, .13, -.2 + r, G, lm=0)
    [k.box(-L / 2, .435, z - .055, L / 2, .455, z + .055, w, r=.004, lm=20) for z in (-.13, .0, .13)]; p = (2 * e - .08) / 4; [k.box(-e + .04 + i * p + .018, y - .063, -.196, -e + .04 + (i + 1) * p - .018, y + .063, -.180, w, r=.004, lm=16) for i in range(4) for y in (.555, .70, .845)]
def greentable(k, L=1.8, top='pl#e6e9e7', d=.7):
    """a white board on green tube, tied across at the knee and at the foot"""
    r = .0165; G = 'greensteel'; k.box(-L / 2, .725, -d / 2, L / 2, .75, d / 2, top, r=.004, lm=30, grain='x')
    for sx in (1, -1):
        for sz in (1, -1): k.box(sx * (L / 2 - .08) - r, 0, sz * (d / 2 - .08) - r, sx * (L / 2 - .08) + r, .725, sz * (d / 2 - .08) + r, G, lm=0)
        [k.box(sx * (L / 2 - .08) - r, y, -d / 2 + .099, sx * (L / 2 - .08) + r, y + .033, d / 2 - .099, G, lm=0) for y in (.09, .52, .69)]
    [k.box(-L / 2 + .099, y, z - r, L / 2 - .099, y + .033, z + r, G, lm=0) for z in (-d / 2 + .08, d / 2 - .08) for y in (.09, .69)]
def boardbench(k, L=1.8):
    """the same frame with a back and a seat of red-brown board (2012)"""
    r = .0165; G = 'greensteel'
    for s in (1, -1): x = s * (L / 2 - .06); k.box(x - r, 0, .19 - r, x + r, .44, .19 + r, G, lm=0); k.box(x - r, 0, -.2 - r, x + r, .90, -.2 + r, G, lm=0); k.box(x - r, .40, -.181, x + r, .43, .171, G, lm=0)
    k.box(-L / 2, .435, -.19, L / 2, .46, .22, 'deskwood2', r=.004, lm=26, grain='x'); n = 3; [k.box(-L / 2 + i * L / n + .004, .52, -.182, -L / 2 + (i + 1) * L / n - .004, .93, -.16, 'deskwood2', r=.004, lm=26, grain='x') for i in range(n)]; k.box(-L / 2 + .05, .90, -.2 - r, L / 2 - .05, .935, -.2 + r, G, lm=0)
def backpack(k, c='e2622a', d='26282c', seed=1):
    """a school bag set down"""
    g = R(seed); n, m = 12, 7; a = np.linspace(0, 2 * np.pi, n + 1)[:-1]; rows = []
    for j, t in enumerate(np.linspace(0, 1, m)): w = .15 * (1 - .25 * t ** 3); dd = .10 * (1 - .4 * t ** 2); rows.append(np.stack([np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .6 * w + g.normal(0, .003, n), np.full(n, .44 * t ** .92), -np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .6 * dd + g.normal(0, .003, n)], 1))
    rows.append(np.stack([np.cos(a) * .03, np.full(n, .465), -np.sin(a) * .02], 1)); P_ = np.array(rows); N = nrm(np.cross(np.roll(P_, -1, 1) - np.roll(P_, 1, 1), np.gradient(P_, axis=0))); k.ring(P_, N, 'cl#' + d, lm=0)
    with k.at(0, .03, .085): pad_ = lambda w, h, t, mat: k.box(-w / 2, 0, 0, w / 2, h, t, mat, r=t * .42, lm=0); pad_(.22, .22, .055, 'cl#' + c); 
    with k.at(0, .27, .07): k.box(-.1, 0, 0, .1, .1, .04, 'cl#' + c, r=.017, lm=0)
    [bar(k, soft([(s * .06, .42, -.09), (s * .08, .36, -.13), (s * .10, .08, -.12), (s * .11, .03, -.08)]), .012, 'cl#' + d, n=5) for s in (1, -1)]
def laptop(k, on=True, c='1c1e22', pic='lap'):
    k.box(-.17, 0, -.12, .17, .022, .12, 'pl#' + c, r=.004, lm=0); k.box(-.15, .0225, -.10, .15, .0235, .02, 'pl#2c2f34', lm=0)
    with k.at(0, .02, -.12, rx=-18): k.box(-.17, 0, -.008, .17, .23, 0, 'pl#' + c, r=.003, lm=0); k.quad((-.155, .012, .0005), (.155, .012, .0005), (.155, .215, .0005), (-.155, .215, .0005), pic if on else 'monitor', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0)
def book(k, w=.19, h=.26, t=.012, c='c8402c'): k.box(-w / 2, 0, -h / 2, w / 2, t, h / 2, 'pa#' + c, r=.001, lm=0)
def openbook(k): [k.net(np.array([[[s * (.005 + .17 * u), .012 + .012 * math.sin(math.pi * min(1, u * 1.3)) * (1 - u * .6), z] for u in (np.linspace(0, 1, 6) if s > 0 else np.linspace(1, 0, 6))] for z in (.125, -.125)]), 'pa#f2f0e6', lm=0) for s in (1, -1)]
