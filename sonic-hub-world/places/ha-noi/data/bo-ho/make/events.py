"""python3 events.py out [name…] : what was put up on the streets round the lake for a few days only: the street of flowers at the New Year of 2010, the thousand years of the city in October 2010, the streets given to those on foot
at the week's end since September 2016. The first is flower_street.py's; what there was on the others: the papers' pictures and his own; where each piece stood, its size and who stood by are guesses (EVIDENCE.md). They stand on the days
bo-ho/days.js says"""
from furniture import *
import flower_street, json
M.update(t_co=one('t_co', two=True), t_edict=one('t_edict', emi=(.62, .56, .46), flood=True))
S1 = float(SAX[-1])
def on_street(g, s, off=0., turn=0.): x, z, a = along(s, off); return g.at(x, G, z, ry=a + turn)          # its frame: +z on along the street to the north, +x towards the lake
def ringed(g, W, L, h=1.4): stop(g, [(-W / 2, -L / 2), (W / 2, -L / 2), (W / 2, L / 2), (-W / 2, L / 2)], w=.3, y1=h, closed=True)
def people(g, L, r, coat=True):
    """who stands about: (x, z, looks towards, what he does); 'photo': holds up a camera"""
    for x, z, a, k in L:
        with g.at(x, G, z): folk(g, 0, 0, a, r, coat=coat, child=k == 'child', arm=(.30, 1.42, .04) if k == 'photo' else (.25, 1.15, .22) if k == 'point' else None)
        if k == 'photo': q = math.radians(a); g.box(x + .36 * math.sin(q) - .05, G + 1.34, z + .36 * math.cos(q) - .05, x + .36 * math.sin(q) + .05, G + 1.42, z + .36 * math.cos(q) + .05, 'p#17181a')
def half(s): x, z = along(s)[:2]; return float(np.interp(s, [0, 300, 380, 520, S1], [8.8, 8.8, 7.1, 7.1, 5.4]))
def lake_turtle(g):
    """a turtle of glazed tiles, large as a car, on the bank"""
    ell(g, (0, .95, 0), (1.5, .85, 2.0), 'p#4a7aa8', 16, 8); [g.lathe([(1.52 * k + .02, .95 + .85 * math.sqrt(max(0, 1 - k * k))), (1.52 * k - .04, .98 + .85 * math.sqrt(max(0, 1 - (k - .03) ** 2)))], 'p#e6ecec', 16) for k in (.35, .65)]; g.box(-1.35, .42, -1.85, 1.35, .72, 1.85, 'p#e6ecec', r=.14)
    limb(g, [(0, .8, 1.7), (0, 1.25, 2.4), (0, 1.55, 2.75)], (.34, .30, .30), 'p#7aa8c8', 9, 3); ell(g, (0, 1.66, 2.95), (.30, .27, .42), 'p#7aa8c8', 10, 7); [ell(g, (q * 1.35, .28, z), (.42, .28, .52), 'p#5a8ab4', 8, 5) for q in (-1, 1) for z in (-1.2, 1.2)]; g.box(-2.2, 0, -2.6, 2.2, .14, 3.4, 't_poin', r=.05); ringed(g, 4.4, 6.0)
def dais(g, x, z, ry, W=8., shift=6.2, y=.13):
    """a low red stage 2 W wide, its face to local +z: a screen on either side and the edict's scroll between them (one screen in the middle when shift is 0), loudspeakers, poinsettias along its edge"""
    with g.at(x, G + y, z, ry=ry):
        g.box(-W, 0, -3.2, W, .95, 3.2, 'p#a81c22', r=.03); g.box(-3, 0, 3.2, 3, .32, 4.4, 'p#a81c22'); g.box(-2.6, .32, 3.2, 2.6, .64, 3.9, 'p#a81c22'); stop(g, [(-W, 3.0), (-W, -3), (W, -3), (W, 3.0), (-W, 3.0)], y1=1.2); g.box(-W, .86, 3.2, W, .95, 3.24, 'p#e8b830')
        for q in ((-1, 1) if shift else (0,)):
            g.box(q * shift - 2.9, .95, -2.9, q * shift + 2.9, 3.9, -2.7, 'p#5a1016'); g.picture((q * shift - 2.8, 1.25, -2.69), (q * shift + 2.8, 1.25, -2.69), (q * shift + 2.8, 3.5, -2.69), (q * shift - 2.8, 3.5, -2.69), 't_stage')
        if shift: g.box(-3.0, .95, -3.1, 3.0, 3.5, -2.98, 'p#a81c22'); g.picture((-2.9, 1.08, -2.97), (2.9, 1.08, -2.97), (2.9, 3.44, -2.97), (-2.9, 3.44, -2.97), 't_edict')
        for q in (-1, 1): [g.box(q * (W + .4) - .35, .95 + .75 * k, .6, q * (W + .4) + .35, 1.65 + .75 * k, 1.3, 'p#17181a', r=.03) for k in range(4)]
        n = round(2 * W / 1.35)
        for i in range(n): ell(g, (-W + .6 + i * (2 * W - 1.2) / (n - 1), 1.08, 2.8), (.3, .26, .24), 't_poin', 7, 5)
def dragon_tram(g, s, o):
    """the sightseers' tram of those days, a golden dragon on its roof"""
    flower_street.tram(g, s - 6.4, s + 6.4, o); x, z, a = along(s, o); gold, red = 'p_neon#f0b428', 'p#c8161e'
    with g.at(x, G + 3.62, z, ry=a):
        P = [(.16 * math.sin(t * 1.7), .20 + .16 * math.sin(t * 2.1), -5.4 + 1.02 * t) for t in np.linspace(0, 10.4, 30)]; g.tube(P, [.05 + .13 * min(1, (i + 1) / 8) for i in range(30)], gold, n=6)
        for i in range(2, 29, 2): (x0, y0, z0) = P[i]; g.quad((x0, y0 + .14, z0 - .16), (x0, y0 + .14, z0 + .16), (x0, y0 + .40, z0 - .10), (x0, y0 + .38, z0 - .14), red); g.quad((x0, y0 + .14, z0 + .16), (x0, y0 + .14, z0 - .16), (x0, y0 + .38, z0 - .14), (x0, y0 + .40, z0 - .10), red)
        hx_, hy_, hz_ = P[-1]; ell(g, (hx_, hy_ + .16, hz_ + .28), (.21, .20, .36), gold, 9, 6); ell(g, (hx_, hy_ + .06, hz_ + .58), (.15, .10, .20), gold, 7, 5); [g.tube([(hx_ + q * .10, hy_ + .30, hz_ + .16), (hx_ + q * .22, hy_ + .56, hz_ - .10), (hx_ + q * .20, hy_ + .70, hz_ - .24)], [.03, .02, .01], 'p#f6e8c0', n=4) for q in (-1, 1)]; [g.ball(hx_ + q * .13, hy_ + .27, hz_ + .44, .045, 'p#17181a', 6, 4) for q in (-1, 1)]; [g.tube([(hx_ + q * .12, hy_ + .05, hz_ + .70), (hx_ + q * .34, hy_ + .16, hz_ + .92), (hx_ + q * .30, hy_ + .38, hz_ + .98)], [.018, .012, .006], red, n=3) for q in (-1, 1)]
def audience(g, r, x, z, ry, W, near, far, n, y):
    """n people before a stage, thicker near it, all looking at it"""
    t = math.radians(ry); f = np.array([math.sin(t), math.cos(t)]); e = np.array([f[1], -f[0]]); had = []
    for _ in range(40 * n):
        if len(had) >= n: break
        d = near + (far - near) * r.random() ** 1.5; u = (W * (.75 + .5 * (d - near) / (far - near))) * r.uniform(-1, 1); p = np.array([x, z]) + f * d + e * u
        if any((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 < .36 for q in had) or (len(TREES) and np.hypot(*(TREES - p).T).min() < .8): continue
        had.append(p); v = np.array([x, z]) + e * u * .3 - p; flower_street.person(g, r, float(p[0]), float(p[1]), math.degrees(math.atan2(v[0], v[1])) + r.uniform(-16, 16), y, False, r.random() < .12, r.random() < .3, r.random() < .16)
def millennium():
    """October 2010: ten days for the thousand years"""
    g = Kit(lm=0); r = np.random.default_rng(33)
    # lights hung across Đinh Tiên Hoàng, a lotus in the middle of each
    for i, s in enumerate(np.arange(28, S1 - 30, 23)):
        W = half(s) + 1.1
        with on_street(g, s):
            for q in (-1, 1): g.tube([(q * W, 0, 0), (q * W, 6.6, 0)], .05, 'p#8f969a', n=5, caps=False)
            c = lambda t: (W * t, 6.5 - .9 * (1 - t * t), 0); g.tube([c(t) for t in np.linspace(-1, 1, 9)], .012, 'p#3a3a3a', n=3, caps=False); [g.ball(*c(t), .10, 'p_lit', 5, 3) for t in np.linspace(-.95, .95, 21)]
            for q in range(7): t = (q - 3) * .42; e = np.array([math.sin(t), math.cos(t)]) * 1.5; f = np.array([e[1], -e[0]]); a = np.array([0, 4.6]); P = [a, a + e * .42 + f * .17, a + e * .85, a + e * .42 - f * .17]; g.quad(*[(x, y, .02) for x, y in P], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc'); g.quad(*[(x, y, -.02) for x, y in P[::-1]], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc')
        for q in (-1, 1):
            with on_street(g, s + 11.5, q * (half(s) + 1.0)): g.tube([(0, 0, 0), (0, 5.2, 0)], .04, 'p#8f969a', n=5, caps=False); fl = lambda u, v, q=q: np.array([-q * (.1 + 1.25 * u), 5.0 - 1.0 * (1 - v) + .10 * np.sin(u * 4), .16 * np.sin(u * 5 + i)]); g.sheet(fl, 4, 1, 'p#d0181e'); g.sheet(lambda u, v, f=fl: f(1 - u, v), 4, 1, 'p#d0181e')
    # the stage before the statue: low, so that the king looks over it; a smaller one in the garden of Bà Kiệu; who came to hear, some with a red band round the head, some with a flag
    # (vnexpress, 1 October 2010: five stages, in the garden of Lý Thái Tổ after the edict that moved the capital, red and gold, before Bà Kiệu, on Đông Kinh Nghĩa Thục, where Hàng Trống meets Lê Thái Tổ, on the crossing with Tràng Tiền)
    way_ = lambda x, z: math.degrees(math.atan2(x, z)); face = way_(-.962, .273); dais(g, 3781.5, -1086.5, face); audience(g, r, 3781.5, -1086.5, face, 11, 6.5, 24, 190, .2)
    bx, bz, ba = along(592.5, 13.2); dais(g, bx, bz, ba - 90, 5.6, 0); audience(g, r, bx, bz, ba - 90, 6, 5.6, 9.5, 26, .13)
    for x, z, a, far, n in ((3318., -1384., way_(-.35, -.94), 13, 44), (3475.5, -983.5, way_(-.97, -.20), 12, 34), (3787., -846., way_(-.345, -.94), 15, 48)): dais(g, x, z, a, 4.0, 0, 0.); audience(g, r, x, z, a, 6, 5.8, far, n, 0.)
    dragon_tram(g, 545, 0)
    # what closed the streets round the lake
    for x, z, a, w in json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../on-foot.json'))['gates']:
        with g.at(x, G, z, ry=a): barrier(g, w, False)
    with g.at(3577.0, Y, -1290.0, ry=70, s=.86): lake_turtle(g)
    # balloons over the water
    for i in range(26): x, z, h = 3648 + 9 * math.cos(i * 2.4) * math.sqrt(i / 26), -1118 + 9 * math.sin(i * 2.4) * math.sqrt(i / 26), 17 + 5 * math.sin(i * 1.7); g.ball(x, G + h, z, .55, 'p' + ('#d8181e', '#f0c83a', '#d8181e', '#e8605a')[i % 4], 8, 6)
    L = []
    for i in range(26): s = r.uniform(30, S1 - 40); q = r.choice([-1, 1]); x, z, a = along(s, q * (half(s) + r.uniform(1.6, 3.2))); L.append((x, z, a + r.uniform(0, 360), ('', 'photo', '', 'child')[i % 4]))
    people(g, [(x, z, a, k) for x, z, a, k in L if np.hypot(*(TREES - (x, z)).T).min() > .9 and not LAKE.buffer(.6).contains(Point(x, z))], r, coat=False); return g
def sitter(g, r, x, z, a, y, top=None, legs=None):
    """somebody who sits on the ground, his legs crossed before him"""
    c = 'p' + (top or TOPS[int(r.integers(12))]); l = 'p' + (legs or LEGS[int(r.integers(6))]); h = r.uniform(.92, 1.04)
    with g.at(x, y - .62 * h, z, ry=a, s=h):
        g.add(*flower_street._coat, c, lm=0); g.add(*flower_street._head, 'p#c69a76', lm=0); g.add(*flower_street._hair2[int(r.random() < .45)], 'p#17120f', lm=0); [g.tube([(q * .09, .74, .0), (q * .34, .76, .26), (-q * .06, .69, .36)], [.09, .07, .045], l, n=5) for q in (-1, 1)]; [g.tube([(q * .205, 1.355, 0), (q * .27, 1.08, .10), (q * r.uniform(.05, .22), r.uniform(.86, 1.02), .26)], [.052, .042, .034], c, n=3, caps=False) for q in (-1, 1)]
def circle(g, r, x, z, n, R=.95, y=G):
    """friends who sit on the road in a ring, something to eat and drink between them"""
    for i in range(n): t = 2 * math.pi * (i + r.uniform(-.15, .15)) / n; sitter(g, r, x + R * math.sin(t), z + R * math.cos(t), math.degrees(t) + 180 + r.uniform(-12, 12), y)
    for k in range(5): t, d = r.uniform(0, 6.3), r.uniform(.05, .42); g.cyl((x + d * math.sin(t), y, z + d * math.cos(t)), (x + d * math.sin(t), y + .13, z + d * math.cos(t)), .035, 'p' + ('#f2f2ee', '#e8a03a', '#7ab05a', '#c84a3a')[k % 4], n=6)
    g.box(x - .16, y, z - .10, x + .14, y + .04, z + .12, 'p#e8dcc0'); g.solids.append([x - R - .5, G - .1, z - R - .5, x + R + .5, G + .01, z + R + .5])
def tug(g, r, s, o):
    """a rope pulled by two sides"""
    x, z, a = along(s, o); d = np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
    for q in (-1, 1):
        for i in range(6):
            p = np.array([x, z]) + d * q * (1.6 + .85 * i) + np.array([d[1], -d[0]]) * (.16 if i % 2 else -.16)
            with g.at(p[0], G, p[1], ry=a + (180 if q > 0 else 0), rx=-14): folk(g, 0, 0, 0, r, top=('#d8283a', '#2a6ab8')[q > 0], arm=(.42, 1.02, -.08), child=i > 3)
    g.tube([(x + k * d[0], G + (.92 if k else .96), z + k * d[1]) for k in (-6.6, 0, 6.6)], .022, 'p#c8a060', n=5); g.box(x - .03, G + .72, z - .03, x + .03, G + .96, z + .03, 'p#e81e2a'); w = np.abs(d) * 7.2 + .9; g.solids.append([float(x - w[0]), G - .1, float(z - w[1]), float(x + w[0]), G + .01, float(z + w[1])])
def poles(g, r, s, o):
    """bamboo poles clapped together to a beat, girls and boys who step between them"""
    x, z, a = along(s, o)
    with g.at(x, G, z, ry=a):
        for i in range(5): [g.tube([(-1.9, .10, -2.0 + i * 1.0 + q * .11), (1.9, .10, -2.0 + i * 1.0 + q * .11)], .035, 'p#c8b060', n=6) for q in (-1, 1)]
        for q in (-1, 1): [sitter(g, r, q * 2.35, -2.0 + i * 1.0, -90 * q, 0) for i in range(5)]
        [folk(g, u, w, 0 if i % 2 else 180, r, top=('#f2f2ee', '#2a2a50')[i % 2], arm=(.20, 1.35, .30)) for i, (u, w) in enumerate(((-.6, -1.5), (.5, -.5), (-.4, .5), (.6, 1.5)))]
    g.solids.append([x - 3.4, G - .1, z - 3.4, x + 3.4, G + .01, z + 3.4])
def tables(g, r, s, o):
    """children who paint little plaster figures at low tables"""
    for i in range(3):
        x, z, a = along(s + i * 2.3, o)
        with g.at(x, G, z, ry=a):
            g.box(-.45, .36, -.30, .45, .40, .30, 'p' + ('#e8483a', '#3a8ad8', '#e8c03a')[i], r=.02); [g.box(q * .38 - .02, 0, w - .02, q * .38 + .02, .36, w + .02, 'p#e8e8e4') for q in (-1, 1) for w in (-.24, .24)]; [g.ball(-.25 + .25 * k, .46, .02 * k, .05, 'p' + ('#f6f6f2', '#f0a0b0', '#a0d0f0')[k], 6, 5, 1.4) for k in range(3)]
            for q in (-1, 1): folk(g, .2 * q, q * .62, 90 + 90 * q, r, child=True, sit=True, y=-.02, arm=(.30, .80, .02)); g.box(.2 * q - .13, 0, q * .62 - .13, .2 * q + .13, .30, q * .62 + .13, 'p#3a6ab0', r=.02)
        g.solids.append([x - 1.1, G - .1, z - 1.1, x + 1.1, G + .01, z + 1.1])
def toycar(g, x, z, a, col, r):
    """a small electric car with a child in it"""
    with g.at(x, G, z, ry=a): g.box(-.34, .12, -.60, .34, .42, .62, 'p' + col, r=.08); g.box(-.28, .42, -.52, .28, .60, -.34, 'p' + col, r=.05); g.box(-.27, .42, .20, .27, .52, .56, 'p' + col, r=.05); [ring_(g, (q * .34, .15, w), .11, .05, 'p#1c1d1f', 8) for q in (-1, 1) for w in (-.40, .40)]
    with g.at(x, G - .18, z): folk(g, -.10 * math.sin(math.radians(a)), -.10 * math.cos(math.radians(a)), a, r, child=True, sit=True, arm=(.30, 1.05, .10))
def barrier(g, W, signs=True):
    """what closed the street: a row of low railings, a board on the first"""
    n = max(2, round(2 * W / 2.1)); w = 2 * W / n
    for i in range(n):
        if i == n // 2 and n > 2: continue                                                            # a gap to walk through
        x = -W + i * w + .08; g.tube([(x, 0, 0), (x, 1.05, 0), (x + w - .16, 1.05, 0), (x + w - .16, 0, 0)], .022, 'p#c8ccd0', n=4); g.tube([(x, .2, 0), (x + w - .16, .2, 0)], .015, 'p#c8ccd0', n=4); [g.tube([(x + k * (w - .16) / 6, .2, 0), (x + k * (w - .16) / 6, 1.05, 0)], .009, 'p#c8ccd0', n=3, caps=False) for k in range(1, 6)]; [g.box(x + q * (w - .16) - .03, 0, -.25, x + q * (w - .16) + .03, .04, .25, 'p#9a9ea2') for q in (0, 1)]; signs and i in (0, n - 1) and both(g, x + .06, .50, x + w - .22, .84, 3, .03); stop(g, [(x, 0), (x + w - .16, 0)], w=.2, y1=1.1)
def bunch(g, x, z, r):
    """somebody who sells balloons"""
    with g.at(x, G, z): folk(g, 0, 0, r.uniform(0, 360), r, arm=(.20, 1.5, .1))
    for i in range(16): a, h = i * 2.4, 2.4 + .9 * (i / 16) + .2 * (i % 3); q = .16 * math.sqrt(i + .5); c = (x + .2 + q * math.cos(a), G + h, z + q * math.sin(a)); g.ball(*c, .15, 'p' + ('#e83a4a', '#f0c83a', '#3a8ad8', '#f6f0f0', '#e86aa8', '#4ab05a')[i % 6], 7, 5, 1.15); g.tube([c, (x + .2, G + 1.5, z)], .004, 'p#d8dade', n=3, caps=False)
def stroll(k):
    """the week's end on foot, two halves: railings at every way in, what people did there"""
    g = Kit(lm=0); r = np.random.default_rng(50 + k); W = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../on-foot.json'))
    for x, z, a, w in W['gates']:
        if (z < -1190) == (k == 0):
            with g.at(x, G, z, ry=a): barrier(g, w)
    if k == 1:
        for i in range(7): t = i * .9; x, z, a = along(222 + 13 * math.sin(t), 5.2 * math.cos(t)); toycar(g, x, z, r.uniform(0, 360), ('#d8283a', '#f0c83a', '#3a7ad8', '#e86aa8', '#4ab05a', '#f2f2ee', '#e8802a')[i], r)
        # a rope that is turned, who jumps it, who looks on
        x0, z0, a0 = along(168, 1.5); L = [(x0 + 3.4 * math.sin(math.radians(a0)), z0 + 3.4 * math.cos(math.radians(a0)), a0 + 180, 'point'), (x0 - 3.4 * math.sin(math.radians(a0)), z0 - 3.4 * math.cos(math.radians(a0)), a0, 'point')] + [(x0 + d * math.sin(math.radians(a0)), z0 + d * math.cos(math.radians(a0)), a0 + 90, q) for d, q in ((-1.0, 'child'), (.1, ''), (1.1, 'child'))] + [(*along(168 + d, 1.5 + o)[:2], along(168)[2] + (90 if o < 0 else 270), '') for d, o in ((-2.4, -4.2), (.4, -4.6), (2.2, -4.0), (-1.4, 4.2), (1.6, 4.5))]
        people(g, L, r, False); q = [np.array([x0 + 3.1 * t * math.sin(math.radians(a0)), G + 1.05 + 1.15 * (1 - t * t), z0 + 3.1 * t * math.cos(math.radians(a0))]) for t in np.linspace(-1, 1, 11)]; g.tube(q, .012, 'p#e8c23a', n=4)
        # a band on the road by the post office
        bx, bz, ba = along(96, -5.6); d = np.array([math.sin(math.radians(ba + 90)), math.cos(math.radians(ba + 90))]); e = np.array([d[1], -d[0]])
        for i in range(4):
            c = np.array([bx, bz]) + e * (i - 1.5) * 1.15
            with g.at(c[0], G, c[1]): folk(g, 0, 0, ba + 90, r, top='#24262a', arm=(.24, 1.02, -.10))
            if i < 3:
                with g.at(c[0] + d[0] * .20, G + 1.02, c[1] + d[1] * .20, ry=ba + 90, rz=62): g.lathe([(.02, -.5), (.02, .0), (.12, .06), (.09, .18), (.15, .30), (.10, .42), (.001, .43)], 'p' + ('#b8763a', '#7a3a1e', '#1a1a1c')[i], 9)
            else:
                with g.at(c[0] + d[0] * .32, G, c[1] + d[1] * .32): g.box(-.18, 0, -.18, .18, .5, .18, 'p#c89a5a', r=.02)
        for q in (-1, 1): c = np.array([bx, bz]) + e * q * 3.0; g.box(c[0] - .22, G, c[1] - .2, c[0] + .22, G + 1.15, c[1] + .2, 'p#17181a', r=.03)
        L = []
        for i in range(15): t = -1.15 + 2.3 * i / 14 + r.uniform(-.05, .05); R_ = 4.6 + r.uniform(0, 1.5); v = d * math.cos(t) + e * math.sin(t); c = np.array([bx, bz]) + v * R_; L.append((c[0], c[1], math.degrees(math.atan2(-v[0], -v[1])), ('', '', 'photo', 'child', '')[i % 5]))
        people(g, L, r, False); bunch(g, *along(196, -4.5)[:2], r)
        for s, o, n in ((60, 3.4, 6), (131, 2.8, 5), (142, -3.6, 7), (205, 3.6, 6), (286, -3.4, 6), (296, 3.2, 5)): circle(g, r, *along(s, o)[:2], n)       # who sits on the road
        tug(g, r, 320, -1.6); tables(g, r, 268, 5.6)
        # a dance before the statue
        cx, cz, ca = along(248, -1.0)
        for i in range(12): x, z = cx + (i % 4 - 1.5) * 1.5 * math.cos(math.radians(ca)) + (i // 4 - 1) * 1.6 * math.sin(math.radians(ca)), cz - (i % 4 - 1.5) * 1.5 * math.sin(math.radians(ca)) + (i // 4 - 1) * 1.6 * math.cos(math.radians(ca)); q = g.at(x, G, z); q.__enter__(); folk(g, 0, 0, ca + 90, r, top='#d8283a' if i % 2 else '#f2f2ee', legs='#17181a', arm=(.32, 1.62, .30)); q.__exit__(None, None, None)
    else:
        # who draws faces by the water, their samples on a stand
        for i, (x, z, a) in enumerate((q for q in paved(bank(3.4, 120, 60)) if q[1] < -1200 and q[0] > 3530)):
            if i > 2: break
            with g.at(x, Y, z, ry=a + 180):
                g.box(-.5, .5, -.02, .5, 1.5, .02, 'p#f4f1e6'); WORD(g, -.5, 1.52, .5, 1.74, 7, .02); [g.box(q * .24 - .18, 1.0 - .44 * w, .021, q * .24 + .18, 1.44 - .44 * w, .026, 'p#c8c2b4') for q in (-1, 1) for w in (0, 1)]; [ell(g, (q * .24, 1.25 - .44 * w, .03), (.09, .12, .01), 'p#6a6258', 8, 5) for q in (-1, 1) for w in (0, 1)]; [g.tube([(q * .42, 0, .22), (q * .42, 1.74, -.02), (q * .42, 0, -.3)], .015, 'p#6a5a44', n=4) for q in (-1, 1)]
                folk(g, 1.0, .3, 60, r, sit=True, arm=(.40, 1.12, .0)); folk(g, 1.75, .95, 240, r, sit=True); g.box(.82, 0, .15, 1.18, .42, .48, 'p#3a6ab0', r=.02); g.box(1.58, 0, .8, 1.92, .42, 1.12, 'p#c83a3a', r=.02)
        for s in (470, 545): bunch(g, *along(s, 2.5)[:2], r)
        for s, o, n in ((392, 3.0, 6), (404, -2.6, 7), (452, 3.0, 5), (486, -2.8, 6), (528, 2.6, 6)): circle(g, r, *along(s, o)[:2], n)
        poles(g, r, 364, -1.0); tables(g, r, 415, 4.8)
        for i in range(4): x, z, a = along(505 + 4.5 * math.sin(i * 1.7), 3.4 * math.cos(i * 1.7)); toycar(g, x, z, r.uniform(0, 360), ('#e86aa8', '#3a7ad8', '#f0c83a', '#d8283a')[i], r)
        # shuttlecocks kicked in a ring
        c = np.array(along(430, 0)[:2]); people(g, [(c[0] + 2.3 * math.cos(t), c[1] + 2.3 * math.sin(t), math.degrees(math.atan2(-math.cos(t), -math.sin(t))), ('', '', 'point', '', '')[i]) for i, t in enumerate(np.arange(5) * 1.257)], r, False); g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
        with g.at(c[0], 0, c[1]): g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
    return g
from functools import lru_cache; blooms = lru_cache(None)(flower_street.flowers)                               # (what is solid, the plants; its southern half, its northern)
ALL = dict(pho_hoa_1=(lambda: blooms(0)[0], 3.), pho_hoa_2=(lambda: blooms(1)[0], 3.), pho_hoa_3=(lambda: blooms(0)[1], 6., 0), pho_hoa_4=(lambda: blooms(1)[1], 6., 0), **{f'nguoi_xem_{k + 1}': (lambda k=k: flower_street.watching(k), 3.) for k in range(5)}, dai_le=(millennium, 3.), di_bo_1=(lambda: stroll(0), 3.), di_bo_2=(lambda: stroll(1), 3.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut, *k = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut, spp=80 if not k else 2, power=1. if not k else k[0])   # (plants shade one another by their pictures alone)
