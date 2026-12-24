"""python3 evenings.py out [name…] : what was played round the lake on the evenings of the week's end from the end of May 2017 on, at seven places at once: a paper of 27 May 2017 names the places and what was given at each (EVIDENCE.md);
how it looked, who played what, how many looked on are made up. In two halves: di-bo-3 the northern one (jugglers and acrobats, light music, chèo), di-bo-4 the southern one (hát xẩm, flamenco, brass, a scene of a play)"""
from events import *
M.update(p_spot=dict(map='limewash', color='#ffffff', tile=[1., 1.], rough=.8, emi=(.40, .36, .30), flood=True))
def lit(g, fn):
    """what fn draws in plain colours stands in the light of a lamp"""
    n = len(g.M); fn(); i = g.mat('p')
    for q in g.M[n:]: q[q == i] = g.mat('p_spot')
def round_(g, r, c, near, far, n, face, arc=360., y=0.):
    """n people round a middle, looking at it, thicker near it: over `arc` degrees about the way `face`; and none who strolls comes through them"""
    had = []; c = np.array(c, float)
    for _ in range(60 * n):
        if len(had) >= n: break
        t = math.radians(face + arc * r.uniform(-.5, .5)); d = near + (far - near) * r.random() ** 1.6; p = c + np.array([math.sin(t), math.cos(t)]) * d
        if any((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 < .30 for q in had) or np.hypot(*(TREES - p).T).min() < .8: continue
        had.append(p); v = c - p; kid = d < near + .8 and r.random() < .35; flower_street.person(g, r, float(p[0]), float(p[1]), math.degrees(math.atan2(v[0], v[1])) + r.uniform(-14, 14), y, False, kid, fine=True)
    P = np.array(had + [c]); lo, hi = P.min(0) - .3, P.max(0) + .3; g.solids.append([float(lo[0]), G - .1, float(lo[1]), float(hi[0]), G + .01, float(hi[1])])       # (flat: it keeps the lines of the strollers off, not him)
def box_(g, x, z, a, h=1.15):
    """a loudspeaker on its stand"""
    with g.at(x, G, z, ry=a): [g.tube([(0, .9, 0), (.38 * math.cos(t), 0, .38 * math.sin(t))], .014, 'p#1a1b1d', n=4) for t in (0, 2.1, 4.2)]; g.tube([(0, .8, 0), (0, h + .3, 0)], .02, 'p#1a1b1d', n=5); g.box(-.19, h + .2, -.17, .19, h + .85, .17, 'p#17181a', r=.03); g.box(-.15, h + .26, .171, .15, h + .79, .176, 'p#33363a')
def lamp_(g, x, z, a, h=2.7):
    """two lamps on a stand"""
    with g.at(x, G, z, ry=a): [g.tube([(0, .8, 0), (.45 * math.cos(t), 0, .45 * math.sin(t))], .014, 'p#1a1b1d', n=4) for t in (0, 2.1, 4.2)]; g.tube([(0, .7, 0), (0, h, 0)], .016, 'p#1a1b1d', n=5); g.tube([(-.32, h, 0), (.32, h, 0)], .016, 'p#1a1b1d', n=4); [(g.box(q * .28 - .10, h - .02, -.10, q * .28 + .10, h + .20, .08, 'p#202225', r=.02), g.quad((q * .28 - .085, h, .085), (q * .28 + .085, h, .085), (q * .28 + .085, h + .18, .085), (q * .28 - .085, h + .18, .085), 'p_lit')) for q in (-1, 1)]
def mat_(g, c, R, col, n=18): g.extrude([(c[0] + R * math.cos(t), c[1] + R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)], G + .01, G + .035, 'p' + col)
def gown(g, x, z, a, r, top, skirt, y=0., arm=None, wide=.40, hair=True, fan=None):
    """a woman in a long dress"""
    folk(g, x, z, a, r, h=1.60, top=top, legs=skirt, y=y, arm=arm)
    with g.at(x, y, z): g.lathe([(wide, .03), (wide * .92, .22), (wide * .62, .55), (.17, .95), (.135, 1.02)], 'p' + skirt, 12); hair and g.ball(-.10 * math.sin(math.radians(a)), 1.60, -.10 * math.cos(math.radians(a)), .075, 'p#17120f', 7, 5)
    if fan:
        with g.at(x, y, z, ry=a): P = [(.42 + .20 * math.cos(t), 1.30 + .20 * math.sin(t)) for t in np.linspace(.2, 2.7, 8)]; [g.quad((.42, 1.24, .30), (*p, .30), (*q, .30), (.42, 1.24, .30), 'p' + fan, two=True) for p, q in zip(P, P[1:])]
def off(c, face, u, v): t = math.radians(face); return c[0] + u * math.cos(t) + v * math.sin(t), c[1] - u * math.sin(t) + v * math.cos(t)      # u to his left as he faces the crowd … v towards it
def jugglers(g, r):
    c = np.array([3318., -1384.]); face = 200.; mat_(g, c, 3.0, '#b8242c'); mat_(g, c, 2.2, '#e8b83a')
    def act():
        x, z = off(c, face, -1.3, .3); folk(g, x, z, face, r, h=1.7, top='#f2d23a', legs='#2a5ab0', y=G + .03, arm=(.34, 1.30, .10)); [g.ball(x + (.55 * math.cos(t)) * math.cos(math.radians(face)), G + 1.35 + 1.15 * math.sin(t), z - (.55 * math.cos(t)) * math.sin(math.radians(face)), .055, 'p' + q, 7, 5) for t, q in zip(np.linspace(.2, 2.95, 5), ('#e83a3a', '#3a8ad8', '#f2f2ee', '#4ab05a', '#e8a02a'))]
        x, z = off(c, face, 1.2, -.2); folk(g, x, z, face, r, h=1.74, top='#d8283a', legs='#17181a', y=G + .03, arm=(.10, 1.72, .22)); folk(g, x, z, face, r, h=1.55, top='#f2f2ee', legs='#d8283a', y=G + 1.45, arm=(.30, 1.60, .45))
        x, z = off(c, face, .1, -1.5)
        with g.at(x, G + .03, z, ry=face + 90): ring_(g, (0, .33, 0), .31, .022, 'p#1c1d1f'); g.tube([(0, .33, 0), (0, .78, 0)], .02, 'p#c8ccd0', n=5); g.box(-.05, .76, -.12, .05, .82, .12, 'p#1c1d1f', r=.02)
        folk(g, x, z, face, r, h=1.62, top='#3a9a5a', legs='#24262a', y=G + .10, arm=(.10, 1.35, .60))
    lit(g, act); [box_(g, *off(c, face, q * 3.4, -2.6), face) for q in (-1, 1)]; [lamp_(g, *off(c, face, q * 4.2, -1.6), face - q * 35) for q in (-1, 1)]; round_(g, r, c, 3.7, 7.6, 78, face, 285); stop(g, [tuple(c + 2.9 * np.array([math.cos(t), math.sin(t)])) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)], .3, G - .1, G + 2, closed=True)
def band(g, r):
    """before number 2: two who sing, a guitar, a keyboard, a wooden box that is drummed on"""
    n = np.array([.427, .904]); c = np.array([3273.1, -1345.9]) + n * 4.7; face = math.degrees(math.atan2(*n))
    def act():
        for u, top in ((-.5, '#f2f0ea'), (.5, '#c8283a')): x, z = off(c, face, u, .5); folk(g, x, z, face, r, top=top, y=G + .13, arm=(.20, 1.36, .02))
        x, z = off(c, face, -1.8, -.2); folk(g, x, z, face, r, top='#2a3a5a', y=G + .13, sit=True, arm=(.22, 1.02, .02)); g.box(x - .2, G + .13, z - .2, x + .2, G + .58, z + .2, 'p#8a5a3a')
        with g.at(*off(c, face, -1.72, .08)[:1], G + .92, off(c, face, -1.72, .08)[1], ry=face, rz=64): g.lathe([(.02, -.50), (.02, 0), (.13, .06), (.09, .18), (.16, .30), (.10, .43), (.001, .44)], 'p#b8763a', 9)
        x, z = off(c, face, 1.7, -.3); folk(g, x, z, face, r, top='#e8e4da', y=G + .13, arm=(.34, 1.00, .10))
        with g.at(off(c, face, 1.7, .12)[0], G + .13, off(c, face, 1.7, .12)[1], ry=face): g.box(-.62, .86, -.16, .62, .96, .16, 'p#1a1b1e'); g.box(-.58, .955, -.02, .58, .965, .14, 'p#f0f0ec'); [g.tube([(q * .35, 0, -.2), (-q * .35, .86, .1)], .016, 'p#1a1b1d', n=4) for q in (-1, 1)]
        x, z = off(c, face, 0, -1.0); folk(g, x, z, face, r, top='#24262a', y=G + .13, sit=True, arm=(.24, .82, .06)); g.box(x - .17, G + .13, z - .17, x + .17, G + .6, z + .17, 'p#c89a5a', r=.01)
    lit(g, act); [g.tube([(off(c, face, u, .95)[0], G + .13, off(c, face, u, .95)[1]), (off(c, face, u, .85)[0], G + 1.5, off(c, face, u, .85)[1])], .011, 'p#1a1b1d', n=4) for u in (-.5, .5)]; [box_(g, *off(c, face, q * 3.0, .3), face) for q in (-1, 1)]; [lamp_(g, *off(c, face, q * 3.6, -.2), face - q * 30) for q in (-1, 1)]; round_(g, r, c, 2.9, 7.4, 46, face, 170, .10); stop(g, [off(c, face, -2.2, .6), off(c, face, 2.2, .6)], .4, G - .1, G + 2)
def cheo(g, r):
    """across from Bà Kiệu: three in dresses of many colours with fans, a scholar in a black gown, who plays for them on a mat, a red cloth behind"""
    x0, z0, a = along(590, -5.0); c = np.array([x0, z0]); face = a - 90
    def act():
        for u, t, s_, f in ((-1.2, '#e86aa0', '#3a8a5a', '#f2d23a'), (0, '#f0c83a', '#c8283a', '#f2f2ee'), (1.2, '#7ac0d8', '#e8803a', '#e83a4a')): gown(g, *off(c, face, u, .5 + .25 * (u == 0)), face + r.uniform(-20, 20), r, t, s_, G, arm=(.30, 1.30, .20), wide=.36, fan=f)
        x, z = off(c, face, 2.3, .2); folk(g, x, z, face - 40, r, h=1.68, top='#1c1d22', legs='#e8e6de', y=G, arm=(.34, 1.25, .12)); 
        with g.at(x, G, z): g.lathe([(.27, .45), (.23, .9), (.17, 1.2)], 'p#1c1d22', 10); g.lathe([(.115, 1.66), (.115, 1.72), (.02, 1.76)], 'p#17181a', 9)
        for u, t in ((-1.6, '#c8a23a'), (-.6, '#3a6a9a'), (.5, '#8a2a3a'), (1.5, '#c8a23a')): x, z = off(c, face, u, -1.4); folk(g, x, z, face, r, top=t, y=G + .02, sit=True, arm=(.26, .96, .04)); g.box(x - .18, G, z - .18, x + .18, G + .42, z + .18, 'p#6a4a2e')
        for u, w in ((-1.6, 1), (.5, 1)): 
            with g.at(off(c, face, u, -1.08)[0], G + .92, off(c, face, u, -1.08)[1], ry=face, rz=58): g.lathe([(.015, -.62), (.015, -.05), (.17, -.04), (.17, .04), (.001, .04)], 'p#7a4a2a', 12)
        with g.at(off(c, face, -.6, -.95)[0], G, off(c, face, -.6, -.95)[1]): g.lathe([(.17, .28), (.21, .42), (.17, .56)], 'p#a8281e', 12); g.disc(.168, .562, 'p#e8dcc0', 12); g.lathe([(.16, 0), (.05, .28)], 'p#6a4a2e', 6)
    lit(g, act); P = [off(c, face, u, -2.1) for u in (-2.9, 2.9)]; [g.tube([(p[0], G, p[1]), (p[0], G + 2.7, p[1])], .03, 'p#8f969a', n=5) for p in P]; p, q = facing_(P[0], P[1], off(c, face, 0, 5))
    with on(g, p, q, G): l = 5.8; g.quad((0, .35, 0), (l, .35, 0), (l, 2.65, 0), (0, 2.65, 0), 'p#a81c22'); g.quad((l, .35, -.01), (0, .35, -.01), (0, 2.65, -.01), (l, 2.65, -.01), 'p#8a161c'); [g.box(k * l / 14, .35, .0, k * l / 14 + .05, 2.65, .05, 'p#8a161c') for k in range(15)]; g.box(0, 2.45, .0, l, 2.7, .07, 'p#e8b830')
    [box_(g, *off(c, face, k * 3.4, -.8), face) for k in (-1, 1)]; [lamp_(g, *off(c, face, k * 3.8, .4), face - k * 40) for k in (-1, 1)]; round_(g, r, c, 2.7, 6.4, 44, face, 165); stop(g, [off(c, face, -2.6, .8), off(c, face, 2.8, .8)], .4, G - .1, G + 2); stop(g, P, .3, G - .1, G + 2.4)
def facing_(p, q, o):
    p, q, o = (np.array(v, float) for v in (p, q, o)); d = q - p; return (p, q) if (np.array([-d[1], d[0]]) @ (o - p)) > 0 else (q, p)
def xam(g, r):
    """before the gate of King Lê: blind men's songs, on a mat: a fiddle of two strings, a small drum, clappers, a coin tray"""
    V = np.array([.782, -.623]); c = np.array([3422.35, -1101.5]) - np.array([.623, .782]) * 2. + V * 3.4; face = math.degrees(math.atan2(*V)); y = G + .13
    with on(g, *facing_(off(c, face, -1.7, -.9), off(c, face, 1.7, -.9), off(c, face, 0, 9)), y): g.box(0, 0, 0, 3.4, .02, 2.1, 'p#b8945a'); g.box(0, .02, .15, 3.4, .025, .22, 'p#a8382a'); g.box(0, .02, 1.9, 3.4, .025, 1.97, 'p#a8382a')
    def act():
        for u, top, w in ((-1.2, '#5a3a26', 'nhi'), (-.4, '#2a2420', 'trong'), (.45, '#6a4a2e', 'phach'), (1.25, '#3a2c22', 'nhi')):
            x, z = off(c, face, u, -.2); sitter(g, r, x, z, face + r.uniform(-10, 10), y + .02, top, '#2a2420')
            if w == 'nhi':
                with g.at(*(lambda p: (p[0], y + .02, p[1]))(off(c, face, u - .1, .12)), ry=face): g.tube([(0, .12, 0), (.03, .98, -.05)], .012, 'p#3a2416', n=4); g.lathe([(.05, .08), (.06, .22), (.05, .24)], 'p#6a3a1e', 8); g.tube([(-.34, .36, .06), (.30, .30, .06)], .008, 'p#d8c8a0', n=3)
            elif w == 'trong':
                with g.at(*(lambda p: (p[0], y + .02, p[1]))(off(c, face, u, .34))): g.lathe([(.13, .10), (.15, .19), (.13, .28)], 'p#a8281e', 10); g.disc(.128, .282, 'p#e8dcc0', 10)
        g.box(*(lambda p: (p[0] - .16, y + .02, p[1] - .11, p[0] + .16, y + .07, p[1] + .11))(off(c, face, .1, .95)), 'p#b8902a')
    lit(g, act); [box_(g, *off(c, face, k * 2.4, -.8), face) for k in (-1, 1)]; lamp_(g, *off(c, face, 2.9, -.2), face - 40); round_(g, r, c, 2.2, 5.6, 36, face, 175, .13); stop(g, [off(c, face, -1.6, .5), off(c, face, 1.6, .5)], .4, G - .1, G + 2)
def flamenco(g, r):
    """on the crossing by the flower clock"""
    c = np.array([3786., -846.]); face = 250.; mat_(g, c, 3.3, '#2a2422')
    def act():
        for i, (u, v, a) in enumerate(((-1.5, .7, 30), (0, 1.2, -10), (1.5, .6, -40), (.1, -.4, 200))):
            x, z = off(c, face, u, v); gown(g, x, z, face + a, r, ('#c8182a', '#1c1a1e', '#c8182a', '#e8e2da')[i], ('#c8182a', '#c8182a', '#1c1a1e', '#c8182a')[i], G + .03, arm=((.10, 1.86, .10), (.24, 1.70, .20), (.02, 1.84, .16), (.30, 1.30, .24))[i], wide=.56); hem = 'p' + ('#1c1a1e', '#f0e8e0', '#c8182a', '#1c1a1e')[i]
            with g.at(x, G + .03, z): g.lathe([(.58, .02), (.50, .14)], hem, 12); g.lathe([(.50, .20), (.42, .32)], hem, 12)
        for u, w in ((-1.0, 1), (.9, 0)):
            x, z = off(c, face, u, -2.1); folk(g, x, z, face, r, top='#17181a', legs='#17181a', y=G + .03, sit=True, arm=(.24, 1.02, -.04)); g.box(x - .18, G + .03, z - .18, x + .18, G + .48, z + .18, 'p#7a5a3a')
            if w:
                with g.at(off(c, face, u + .06, -1.82)[0], G + .82, off(c, face, u + .06, -1.82)[1], ry=face, rz=64): g.lathe([(.02, -.50), (.02, 0), (.13, .06), (.09, .18), (.16, .30), (.10, .43), (.001, .44)], 'p#c8843a', 9)
    lit(g, act); [box_(g, *off(c, face, k * 3.6, -2.4), face) for k in (-1, 1)]; [lamp_(g, *off(c, face, k * 4.4, -1.2), face - k * 35) for k in (-1, 1)]; round_(g, r, c, 4.0, 8.2, 92, face, 290); stop(g, [tuple(c + 3.1 * np.array([math.cos(t), math.sin(t)])) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)], .3, G - .1, G + 2, closed=True)
def brass(g, r):
    """under the roof of the bandstand: a band in white with horns, who leads them; chairs before it"""
    c = np.array([3841.2, -1104.2]); face = math.degrees(math.atan2(-.962, .273)); y = G + 1.12
    def act():
        for i, t in enumerate(np.linspace(-78, 78, 9)):
            a = math.radians(face + 180 + t); x, z = c[0] + 3.3 * math.sin(a), c[1] + 3.3 * math.cos(a); f = face + t * .55; folk(g, x, z, f, r, h=1.68, top='#f2f2ee', legs='#1f2a44', y=y, arm=(.30, 1.40, .06))
            with g.at(x, y, z): g.lathe([(.105, 1.70), (.125, 1.74), (.12, 1.80), (.02, 1.82)], 'p#f2f2ee', 9)
            with g.at(x, y + 1.46, z, ry=f, rx=90 - (12 if i % 3 else -10)): g.lathe([(.012, .10), (.014, .42), (.03, .52), (.105 if i % 3 else .16, .66), (.10 if i % 3 else .155, .66)], 'p#d8a83a', 10)
            if i % 3 == 0:
                with g.at(x, y + 1.1, z, ry=f): g.tube([(.16, .30, .16), (.18, -.20, .20), (.10, -.26, .22), (.04, .10, .22)], .035, 'p#d8a83a', n=6)
        x, z = off(c, face, 0, 1.6); folk(g, x, z, face + 180, r, h=1.7, top='#f2f2ee', legs='#1f2a44', y=y, arm=(.36, 1.62, .10))
    lit(g, act); [g.ball(c[0] + 4.6 * math.cos(t), G + 4.0, c[1] + 4.6 * math.sin(t), .10, 'p_lit', 6, 4) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)]; round_(g, r, c, 8.4, 13.4, 58, face, 130, .12)
def play(g, r):
    """before the theatre on Phố Tràng Tiền: three out of a comedy, a table, two chairs"""
    n = np.array([.172, .985]); c = np.array([3940.3, -864.6]); face = math.degrees(math.atan2(*n)); y = G + .13
    def act():
        for u, v, a, top, legs, arm in ((-.9, .5, 40, '#7a3a8a', '#1c1a1e', (.36, 1.40, .10)), (.5, .7, -50, '#d8a83a', '#4a3a2e', (.30, 1.20, .20)), (1.5, .1, -80, '#c8d8e0', '#2a3a5a', (.20, 1.60, .10))): x, z = off(c, face, u, v); folk(g, x, z, face + a, r, top=top, legs=legs, y=y, arm=arm)
        with g.at(c[0], y, c[1], ry=face): g.box(-.45, .68, -.95, .45, .73, -.35, 'p#6a3a22'); [g.box(q * .38 - .03, 0, w - .03, q * .38 + .03, .68, w + .03, 'p#6a3a22') for q in (-1, 1) for w in (-.88, -.42)]; g.lathe([(.07, .73), (.08, .82), (.05, .88)], 'p#e8e6de', 8)
    lit(g, act); [box_(g, *off(c, face, k * 2.7, -.6), face) for k in (-1, 1)]; lamp_(g, *off(c, face, -3.1, .2), face + 35); round_(g, r, c, 2.6, 5.6, 32, face, 150); stop(g, [off(c, face, -1.4, .9), off(c, face, 2.0, .9)], .4, G - .1, G + 2)
def evening(k):
    g = Kit(lm=0); r = np.random.default_rng(1705 + k); [f(g, r) for f in ((jugglers, band, cheo), (xam, flamenco, brass, play))[k]]; return g
ALL = dict(di_bo_3=(lambda: evening(0), 3.), di_bo_4=(lambda: evening(1), 3.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut, spp=48)
