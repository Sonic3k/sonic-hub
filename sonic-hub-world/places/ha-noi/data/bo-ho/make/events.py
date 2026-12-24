"""python3 events.py out [name…] : what was put up on the streets round the lake for a few days only: the street of flowers at the New Year of 2010, the thousand years of the city in October 2010, the streets given to those on foot
at the week's end since September 2016. The first is flower_street.py's; what there was on the others: the papers' pictures and his own; where each piece stood, its size and who stood by are guesses (EVIDENCE.md). They stand on the days
bo-ho/days.js says"""
from furniture import *
import flower_street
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
def millennium():
    """October 2010: ten days for the thousand years"""
    g = Kit(lm=0); r = np.random.default_rng(33)
    # lights hung across Đinh Tiên Hoàng, a lotus in the middle of each
    for i, s in enumerate(np.arange(40, S1 - 40, 33)):
        W = half(s) + 1.1
        with on_street(g, s):
            for q in (-1, 1): g.tube([(q * W, 0, 0), (q * W, 6.6, 0)], .05, 'p#8f969a', n=5, caps=False)
            c = lambda t: (W * t, 6.5 - .9 * (1 - t * t), 0); g.tube([c(t) for t in np.linspace(-1, 1, 9)], .012, 'p#3a3a3a', n=3, caps=False); [g.ball(*c(t), .07, 'p_lit', 5, 3) for t in np.linspace(-.94, .94, 17)]
            for q in range(7): t = (q - 3) * .42; e = np.array([math.sin(t), math.cos(t)]); f = np.array([e[1], -e[0]]); a = np.array([0, 5.05]); P = [a, a + e * .42 + f * .17, a + e * .85, a + e * .42 - f * .17]; g.quad(*[(x, y, .02) for x, y in P], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc'); g.quad(*[(x, y, -.02) for x, y in P[::-1]], 'p_neon#ff9ab4' if q % 2 else 'p_neon#ffd0dc')
        for q in (-1, 1):
            with on_street(g, s + 16, q * (half(s) + 1.0)): g.tube([(0, 0, 0), (0, 5.2, 0)], .04, 'p#8f969a', n=5, caps=False); fl = lambda u, v, q=q: np.array([-q * (.1 + 1.25 * u), 5.0 - 1.0 * (1 - v) + .10 * np.sin(u * 4), .16 * np.sin(u * 5 + i)]); g.sheet(fl, 4, 1, 'p#d0181e'); g.sheet(lambda u, v, f=fl: f(1 - u, v), 4, 1, 'p#d0181e')
    # the stage before the statue: low, so that the king looks over it
    with g.at(3781.5, G + .13, -1086.5, ry=math.degrees(math.atan2(-.962, -.273))):
        g.box(-8, 0, -3.2, 8, .95, 3.2, 'p#a81c22', r=.03); g.box(-3, 0, 3.2, 3, .32, 4.4, 'p#a81c22'); g.box(-2.6, .32, 3.2, 2.6, .64, 3.9, 'p#a81c22'); stop(g, [(-8, 3.0), (-8, -3), (8, -3), (8, 3.0), (-8, 3.0)], y1=1.2)
        for q in (-1, 1):
            g.box(q * 6.2 - 2.9, .95, -2.9, q * 6.2 + 2.9, 3.9, -2.7, 'p#5a1016'); g.picture((q * 6.2 - 2.8, 1.25, -2.69), (q * 6.2 + 2.8, 1.25, -2.69), (q * 6.2 + 2.8, 3.5, -2.69), (q * 6.2 - 2.8, 3.5, -2.69), 't_stage'); [g.box(q * 8.4 - .35, .95 + .75 * k, .6, q * 8.4 + .35, 1.65 + .75 * k, 1.3, 'p#17181a', r=.03) for k in range(4)]
        for i in range(12): fx = -7.4 + i * 1.35; ell(g, (fx, 1.08, 2.8), (.3, .26, .24), 't_poin', 7, 5)
    with g.at(3577.0, Y, -1290.0, ry=70, s=.86): lake_turtle(g)
    # balloons over the water
    for i in range(26): x, z, h = 3648 + 9 * math.cos(i * 2.4) * math.sqrt(i / 26), -1118 + 9 * math.sin(i * 2.4) * math.sqrt(i / 26), 17 + 5 * math.sin(i * 1.7); g.ball(x, G + h, z, .55, 'p' + ('#d8181e', '#f0c83a', '#d8181e', '#e8605a')[i % 4], 8, 6)
    L = []
    for i in range(26): s = r.uniform(30, S1 - 40); q = r.choice([-1, 1]); x, z, a = along(s, q * (half(s) + r.uniform(1.6, 3.2))); L.append((x, z, a + r.uniform(0, 360), ('', 'photo', '', 'child')[i % 4]))
    people(g, [(x, z, a, k) for x, z, a, k in L if np.hypot(*(TREES - (x, z)).T).min() > .9 and not LAKE.buffer(.6).contains(Point(x, z))], r, coat=False); return g
def toycar(g, x, z, a, col, r):
    """a small electric car with a child in it"""
    with g.at(x, G, z, ry=a): g.box(-.34, .12, -.60, .34, .42, .62, 'p' + col, r=.08); g.box(-.28, .42, -.52, .28, .60, -.34, 'p' + col, r=.05); g.box(-.27, .42, .20, .27, .52, .56, 'p' + col, r=.05); [ring_(g, (q * .34, .15, w), .11, .05, 'p#1c1d1f', 8) for q in (-1, 1) for w in (-.40, .40)]
    with g.at(x, G - .18, z): folk(g, -.10 * math.sin(math.radians(a)), -.10 * math.cos(math.radians(a)), a, r, child=True, sit=True, arm=(.30, 1.05, .10))
def barrier(g, W, signs=1):
    """what closed the street: a row of low railings, a board on the first"""
    n = max(2, round(2 * W / 2.1)); w = 2 * W / n
    for i in range(n):
        if i == n // 2 and n > 2: continue                                                            # a gap to walk through
        x = -W + i * w + .08; g.tube([(x, 0, 0), (x, 1.05, 0), (x + w - .16, 1.05, 0), (x + w - .16, 0, 0)], .022, 'p#c8ccd0', n=4); g.tube([(x, .2, 0), (x + w - .16, .2, 0)], .015, 'p#c8ccd0', n=4); [g.tube([(x + k * (w - .16) / 6, .2, 0), (x + k * (w - .16) / 6, 1.05, 0)], .009, 'p#c8ccd0', n=3, caps=False) for k in range(1, 6)]; [g.box(x + q * (w - .16) - .03, 0, -.25, x + q * (w - .16) + .03, .04, .25, 'p#9a9ea2') for q in (0, 1)]; i in (0, n - 1) and both(g, x + .06, .50, x + w - .22, .84, 3, .03); stop(g, [(x, 0), (x + w - .16, 0)], w=.2, y1=1.1)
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
        for i in range(4): x, z, a = along(505 + 4.5 * math.sin(i * 1.7), 3.4 * math.cos(i * 1.7)); toycar(g, x, z, r.uniform(0, 360), ('#e86aa8', '#3a7ad8', '#f0c83a', '#d8283a')[i], r)
        # shuttlecocks kicked in a ring
        c = np.array(along(430, 0)[:2]); people(g, [(c[0] + 2.3 * math.cos(t), c[1] + 2.3 * math.sin(t), math.degrees(math.atan2(-math.cos(t), -math.sin(t))), ('', '', 'point', '', '')[i]) for i, t in enumerate(np.arange(5) * 1.257)], r, False); g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
        with g.at(c[0], 0, c[1]): g.lathe([(.02, G + 1.9), (.05, G + 2.06)], 'p#f2f2ee', 6)
    return g
from functools import lru_cache; blooms = lru_cache(None)(flower_street.flowers)                               # (what is solid, the plants; its southern half, its northern)
ALL = dict(pho_hoa_1=(lambda: blooms(0)[0], 3.), pho_hoa_2=(lambda: blooms(1)[0], 3.), pho_hoa_3=(lambda: blooms(0)[1], 6., 0), pho_hoa_4=(lambda: blooms(1)[1], 6., 0), **{f'nguoi_xem_{k + 1}': (lambda k=k: flower_street.watching(k), 3.) for k in range(5)}, dai_le=(millennium, 3.), di_bo_1=(lambda: stroll(0), 3.), di_bo_2=(lambda: stroll(1), 3.))
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): f, cut, *k = ALL[n]; saved(f(), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', cut, spp=80 if not k else 2, power=1. if not k else k[0])   # (plants shade one another by their pictures alone)
