"""The living room as it stood on 9 June 2013 (video 1:47–2:05, 3:16–3:36, 4:50–4:57), and what was different in other years."""
from flat import *
XE, ZS = D.LIV[2], D.LIV[3]
def tvset(k, w=.755, h=.455, y0=.045):
    """the flat television: a black pane over a silver bar, on a foot"""
    k.lathe([(.001, 0), (.17, 0), (.175, .006), (.16, .014), (.04, .018), (.03, .03)], 'gl#0d0d10', 26); k.box(-.05, .02, -.012, .05, .09, .012, 'gl#101013', r=.004, lm=0)
    k.box(-w / 2, y0, -.025, w / 2, y0 + h + .05, .018, 'gl#0b0b0d', r=.008, lm=0); k.box(-w / 2, y0, .018, w / 2, y0 + .042, .028, 'me#8d95a2', r=.006, lm=0); k.box(-w / 2 + .035, y0 + .07, -.05, w / 2 - .035, y0 + h - .02, -.025, 'pl#17171a', r=.01, lm=0); a, b, c, d = -w / 2 + .024, w / 2 - .024, y0 + .058, y0 + h + .03; k.quad((a, c, .0186), (b, c, .0186), (b, d, .0186), (a, d, .0186), 'tvglass', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=40)
def crt(k):
    """the silver tube television, flat of face, of the reportage filmed here on 23 April 2008"""
    a, b, w, h = 'pl#b7bcc1', 'pl#8d9399', .78, .61; k.box(-w / 2, .0, -.09, w / 2, h, .11, a, r=.018); k.box(-.30, .06, -.40, .30, .50, -.07, b, r=.06); k.box(-.2, .1, -.44, .2, .4, -.38, b, r=.03, lm=0)
    k.box(-w / 2 - .004, .0, .10, w / 2 + .004, .085, .145, 'pl#c6cace', r=.018); k.box(-w / 2 + .02, .09, .108, w / 2 - .02, .104, .114, 'pl#6a7076', lm=0); [k.box(.18 + i * .035, .036, .145, .20 + i * .035, .046, .15, 'pl#8a9096', r=.002, lm=0) for i in range(5)]; k.box(-.04, .035, .145, .04, .052, .147, 'pl#7f868c', lm=0)
    for x in (-w / 2 + .016, w / 2 - .046): k.box(x, .13, .11, x + .03, h - .06, .1125, 'pl#9aa0a6', lm=0)
    p, q, c, d = -.325, .325, .118, h - .03; k.box(p - .008, c - .006, .10, q + .008, d + .006, .1115, 'gl#17191b', lm=0); k.quad((p, c, .1125), (q, c, .1125), (q, d, .1125), (p, d, .1125), 'tvglass', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=30)
def lilies(k, n=19, h=.32, sp=.22, cs=('d98aa0', 'f0c8c8', 'c85a78', 'f4e2d8', 'd8708c'), seed=12, y=.17):
    """lilies of silk, open and in bud, on long bent stems"""
    g = R(seed)
    for i in range(n):
        a = g.uniform(0, 6.28); r = sp * g.uniform(.25, 1.) ** .8; hh = y + h * g.uniform(.45, 1.15); x, z = r * math.cos(a), r * math.sin(a); k.tube([(x * .1, y * .6, z * .1), (x * .45, y + (hh - y) * .6, z * .45), (x, hh, z)], .0022, 'mt#5f8a3f', n=4); c = cs[g.integers(len(cs))]
        for j in range(5): t = j * 1.2566 + a; u = np.array([math.cos(t) * .050, .016, math.sin(t) * .050]); v = np.array([-math.sin(t) * .015, 0, math.cos(t) * .015]); o = np.array([x, hh, z]); k.net(np.array([[o + u * q + v * s_ * math.sin(math.pi * min(.15 + q * .85, 1.)) + [0, .012 * math.sin(q * 3.), 0] for s_ in (-1, 0, 1)] for q in (0, .35, .7, 1.)]), 'leafy#' + c, two=True)
    for i in range(7): a = g.uniform(0, 6.28); L = g.uniform(.6, 1.) * h; k.net(np.array([[[math.cos(a) * t * sp * .9 - math.sin(a) * s_ * .008 * (1 - t), y * .8 + L * (t - .45 * t * t), math.sin(a) * t * sp * .9 + math.cos(a) * s_ * .008 * (1 - t)] for s_ in (-1, 0, 1)] for t in (0, .3, .6, 1.)]), 'leafy#5f8f45', two=True)
def gladioli(k, n=5, h=.78):
    """tall green spikes still in bud, white pinks at their foot"""
    g = R(4)
    for i in range(n):
        a = g.uniform(0, 6.28); b = g.uniform(.08, .2); H = h * g.uniform(.78, 1.); f = lambda t: np.array([math.cos(a) * b * t * t, .12 + H * t, math.sin(a) * b * t * t]); k.tube([tuple(f(t)) for t in (0, .35, .7, 1.)], .004, 'mt#7aa04a', n=5)
        for j in range(13): t = .42 + j * .045; p = f(t); k.ball(p[0] + (.010 if j % 2 else -.010) * math.sin(a), p[1], p[2] + (.010 if j % 2 else -.010) * math.cos(a), .013 * (1.25 - t * .7), 'mt#a9c86a', 7, 5, sy=1.7)
    for i in range(3): a = i * 2.1 + .4; k.net(np.array([[[math.cos(a) * (.02 + .09 * t) - math.sin(a) * s_ * .012 * (1.1 - t), .1 + .52 * t, math.sin(a) * (.02 + .09 * t) + math.cos(a) * s_ * .012 * (1.1 - t)] for s_ in (-1, 0, 1)] for t in (0, .4, .8, 1.)]), 'leafy#6a9a48', two=True)
    flowers(k, ['f4efe8', 'f0d8dc', 'f6f2ea', 'e8c0c8'], n=13, h=.24, sp=.13, y=.14, seed=8, r=.020)
def larkspur(k):
    """a white jar painted blue with silk larkspur, violet and pink, and striped leaves that hang (27/1/2009)"""
    vase(k, .2, .058, 'e9edf0'); k.lathe([(.0588, .07), (.0592, .10)], 'gl#7f9cc4', 18); g = R(15)
    for i in range(9):
        a = g.uniform(0, 6.28); b = g.uniform(.05, .2); H = g.uniform(.26, .5); f = lambda t: np.array([math.cos(a) * b * t ** 1.5, .17 + H * t, math.sin(a) * b * t ** 1.5]); k.tube([tuple(f(t)) for t in (0, .5, 1.)], .0025, 'mt#4f7a3a', n=4); c = ('8f7ccc', 'b49ade', 'c98ab6', 'd9a6c6', '7a6abf')[g.integers(5)]
        for j in range(11): t = .35 + j * .064; p = f(t) + g.uniform(-.012, .012, 3); k.ball(*p, .012 * (1.3 - t * .6), 'mt#' + c, 7, 5)
    for i in range(9):
        a = g.uniform(0, 6.28); L = g.uniform(.12, .24); k.net(np.array([[[math.cos(a) * (.05 + .13 * t) - math.sin(a) * s_ * .016 * math.sin(math.pi * min(.2 + t, 1.)), .2 + .05 * math.sin(3 * t) - L * t * t, math.sin(a) * (.05 + .13 * t) + math.cos(a) * s_ * .016 * math.sin(math.pi * min(.2 + t, 1.))] for s_ in (-1, 0, 1)] for t in (0, .35, .7, 1.)]), 'leafy#' + ('5a5a4a', '6a4a5e', '5f7a50')[i % 3], two=True)
def horn(k):
    """the reddish carving that stood by the television in September 2012: a horn on a foot"""
    k.lathe([(.075, 0), (.085, .012), (.07, .03), (.05, .045)], 'mahd', 20); t = np.linspace(0, 1, 11); P = [(.05 - .17 * q ** 1.6, .04 + .36 * q, .0) for q in t]; k.tube(P, list(.056 - .022 * t + .006 * np.sin(t * 9)), 'gl#6e3324', n=14)
    [k.tube([(p[0] - .055, p[1] - .012, .0), (p[0], p[1], .056 - .022 * q), (p[0] + .055, p[1] + .012, 0)], .0025, 'gl#c9a45a', n=4) for q, p in list(zip(t, P))[2:9:3]]; k.ball(-.125, .405, 0, .036, 'gl#7d4a30', 12, 8, sy=.6)
def tvwall(k, y):
    """along the east wall from the north corner: the glass case, the low cabinet with its bowed front, the statue at its south end"""
    m = 'cab'
    with east(k, XE):
        # the glass case, .46 wide: a cupboard below, glass on two sides above
        a, b, d, H = .03, .5, .5, 1.457; k.box(a, .05, .01, b, .64, d, m, r=.004, grain='y'); k.box(a - .008, .635, .0, b + .008, .663, d + .012, m, r=.006, grain='x'); k.box(a + .01, 0, .03, b - .01, .05, d - .03, 'trim', lm=20)
        field(k, rect(a + .03, .09, b - .03, .6), [(0, d), (.01, d + .012), (.05, d + .012), (.06, d + .006), (.09, d + .013)], m)
        for x, z in ((a, .01), (b - .035, .01), (a, d - .035), (b - .035, d - .035)): k.box(x, .663, z, x + .035, H - .06, z + .035, m, r=.004, grain='y', lm=30)
        for z in (.01, d - .035): k.box(a + .035, H - .1, z, b - .035, H - .06, z + .035, m, r=.003, grain='x', lm=0)
        for x in (a, b - .035): k.box(x, H - .1, .045, x + .035, H - .06, d - .035, m, r=.003, grain='z', lm=0)
        k.box(a - .012, H - .06, 0, b + .012, H - .035, d + .012, m, r=.006, grain='x'); k.box(a - .028, H - .035, 0, b + .028, H, d + .028, m, r=.012, grain='x'); k.box(a + .035, .665, .012, b - .035, H - .06, .018, 'pl#d9d3c4', lm=40)
        for yy in (.92, 1.16): k.box(a + .02, yy, .03, b - .02, yy + .006, d - .03, 'glasstop', lm=0)
        k.quad((a + .035, .663, d - .01), (b - .035, .663, d - .01), (b - .035, H - .1, d - .01), (a + .035, H - .1, d - .01), 'glass', lm=0); k.quad((b - .01, .663, d - .035), (b - .01, .663, .045), (b - .01, H - .1, .045), (b - .01, H - .1, d - .035), 'glass', lm=0)
        if y in ('2008', '2009'):                                                      # April 2008: cups on the top shelf, red horses among bottles, cut glass and a bottle of wine below
            from bedrooms import beast
            for i in range(7):
                with k.at(a + .07 + (i % 4) * .095, 1.167, .16 + (i // 4) * .16, ry=i * 50): cup(k, .034, .052, 'f4f3ee'); k.tube([(.034, .04, 0), (.052, .036, 0), (.050, .018, 0), (.033, .014, 0)], .0035, 'gl#f4f3ee', n=5)
            with k.at(a + .38, 1.167, .33): k.lathe([(.02, 0), (.026, .004), (.03, .07), (.028, .07), (.023, .006)], 'gl#c98a3a', 14)
            for i, (x, z, h_, c) in enumerate(((.07, .14, .17, '3a2a24'), (.15, .2, .14, '5a3a2a'), (.10, .32, .11, 'c9a45a'), (.33, .14, .16, '2a2a2c'), (.40, .24, .12, '8a5a3a'))):
                with k.at(a + x, .927, z): bottle(k, h_, .022, c, 'c9a23a' if i % 2 else '2a2a2c', label='e8dcc0')
            for x, z, r_, s_ in ((.25, .30, 24, 1.35), (.33, .34, -30, 1.1)):
                with k.at(a + x, .927, z, ry=r_): beast(k, 'c2322a', '8a1f1c', s_)
            with k.at(a + .12, .665, .26): k.lathe([(.035, 0), (.04, .01), (.032, .03), (.06, .13), (.062, .17), (.056, .17), (.05, .12), (.026, .04)], 'glass', 14)
            with k.at(a + .25, .665, .16): bottle(k, .23, .036, '2f4a34', 'c9a23a', label='e8dcb0')
            for x, z in ((.33, .30), (.40, .22), (.38, .36)):
                with k.at(a + x, .665, z): k.lathe([(.024, 0), (.032, .02), (.03, .055), (.022, .07), (1e-3, .074)], 'gl#f0ede4', 14)
        g = R(9)                                                                       # keepsakes: small bottles above, dolls and soft toys below
        for yy, kind in ((.926, 'glass'), (1.166, 'glass'), (.667, 'toy')) if y in ('2012', '2013') else ():
            for i in range(9 if kind == 'glass' else 8):
                x = a + .06 + (i % 5) * .078 + g.uniform(-.012, .012); z = .12 + (i // 5) * .16 + g.uniform(-.03, .03)
                with k.at(x, yy, z, ry=g.uniform(0, 360)):
                    if kind == 'glass':
                        h = g.uniform(.06, .13); q = g.random(); c = ('e6d9a0', 'c9e2dc', 'e8b0a0', 'f2efe6', 'b8923a')[g.integers(5)]
                        if q < .6: k.lathe([(.014, 0), (.018, .004), (.018, h * .55), (.007, h * .75), (.007, h * .92), (.01, h * .93), (.01, h)], 'gl#' + c, 10)
                        else: k.ball(0, h * .32, 0, h * .32, 'gl#' + ('c8322c', 'e8c23a', '3f8f5a', 'f2efe6')[g.integers(4)], 10, 7); k.ball(0, h * .74, 0, h * .18, 'gl#f0d9c0', 8, 6)
                    else: r = g.uniform(.03, .045); c = ('f2efe6', 'f1b6c6', 'b7dba0', 'f0d76a', 'e6e2da', '9fc8e0')[g.integers(6)]; k.ball(0, r, 0, r, 'mt#' + c, 12, 8); k.ball(0, r * 2.35, 0, r * .7, 'mt#' + c, 12, 8); [k.ball(s * r * .5, r * 2.9, 0, r * .24, 'mt#' + c, 7, 5) for s in (-1, 1)]
        for x, c, h in ((a + .1, 'e8442c', .03), (a + .3, 'c8322a', .035)):
            with k.at(x, H, .3): bowl(k, .055, h, c)
        with k.at(a + .2, H, .32): bottle(k, .1, .016, 'f2efe6', 'c83a2c')
        k.solid((a, 0, 0), (b, H, d))
        # the low cabinet: its top bows forward and back; on the left two open shelves, then three drawers, a rounded end with shelves
        x0, x1, h = .52, 1.79, .655; xs = np.linspace(x0, x1, 41); fr = .47 + .055 * np.sin((xs - x0) / (x1 - x0) * math.pi * 1.55 + .25) - np.where(xs > x1 - .17, .10 * (1 - np.sqrt(np.clip(1 - ((xs - (x1 - .17)) / .17) ** 2, 0, 1))) * 2.4, 0)
        top = [(x0, .0)] + [(x, z) for x, z in zip(xs, fr)] + [(x1, 0.)]; k.extrude(top, h - .028, h, m, lm=60); k.extrude([(x0, 0.)] + [(x, z - .012) for x, z in zip(xs, fr)] + [(x1 - .004, 0.)], h - .04, h - .028, m, lm=0); f = lambda x: float(np.interp(x, xs, fr)) - .035
        dv, de = x0 + .69, x1 - .2; k.box(x0, .05, 0, x0 + .02, h - .04, f(x0), m, grain='y'); k.box(dv, .05, 0, dv + .02, h - .04, f(dv) - .005, m, grain='y'); k.box(de - .02, .05, 0, de, h - .04, f(de), m, grain='y'); k.box(x0, .05, 0, x1 - .02, h - .04, .012, m, grain='x')
        for yy in (.06, .3, .47): k.extrude([(x0 + .02, .012)] + [(x, f(x) - .01) for x in np.linspace(x0 + .02, dv, 9)] + [(dv, .012)], yy, yy + .02, m, lm=50)
        k.box(x0 + .02, .0, .03, de, .06, .4, 'trim', lm=30)
        for i in range(3):
            y0 = .075 + i * .178; q = [(x, f(x) + .012) for x in np.linspace(dv + .012, de - .006, 7)]; k.extrude([(q[0][0], q[0][1] - .02)] + q + [(q[-1][0], q[-1][1] - .02)], y0, y0 + .168, m, lm=60, bottom=True); cx = (dv + de) / 2
            for s in (-.06, .06): k.cyl((cx + s, y0 + .1, f(cx) + .01), (cx + s, y0 + .1, f(cx) + .034), .005, 'steel', n=8, caps=False)
            k.box(cx - .085, y0 + .09, f(cx) + .03, cx + .085, y0 + .11, f(cx) + .04, 'steel', r=.003, lm=0)
        q = [(de + (x1 - .02 - de) * math.sin(a), .36 * math.cos(a) + .02) for a in np.linspace(0, math.pi / 2, 9)]
        for yy in (.05, .3): k.extrude([(de, .012)] + q + [(x1 - .02, .012)], yy, yy + .02, m, lm=50, bottom=True)
        k.solid((x0, 0, 0), (x1, h, .5))
        # what is in it and on it
        k.box(x0 + .1, .49, .1, x0 + .53, .545, .38, 'pl#cfc6ae', r=.004); k.box(x0 + .13, .505, .38, x0 + .34, .53, .383, 'gl#1a1a1c', lm=0); k.box(x0 + .06, .325, .08, x0 + .3, .39, .3, 'pl#26262a', r=.004)
        with k.at(x0 + .47, .32, .2): [k.lathe([(.028, 0), (.03, .003), (.032, .07), (.03, .07), (.027, .006)], 'glass', 12) for _ in (0,)]
        for i in range(8):
            with k.at(x0 + .36 + (i % 4) * .075, .32, .14 + (i // 4) * .1): k.lathe([(.024, 0), (.025, .003), (.03, .075), (.028, .075), (.022, .006)], 'cup', 12)
        with k.at(de + .09, .32, .2): vase(k, .13, .05, 'c9cfd0'); 
        with k.at(de + .12, .32, .12): [k.tube([(.0, .0, .0), (.03 * math.cos(a), .1, .03 * math.sin(a)), (.02 * math.cos(a + .8), .23, .02 * math.sin(a + .8))], .005, 'mt#c9a86a', n=5) for a in np.linspace(0, 6, 8)]
        with k.at(de + .08, .07, .22): k.lathe([(.03, 0), (.05, .03), (.055, .07), (.03, .12), (.012, .17), (.008, .2)], 'gl#eceae4', 16)
        with k.at(1.0, h, .2): tvset(k) if y in ('2012', '2013') else crt(k)
        # at its south end: silk lilies in a cobalt vase in 2008, a carved horn in 2012, and from 2013 the laughing Buddha, who had stood on the corner table till then
        with k.at(1.59, h, .16, ry=4):
            if y == '2013': dilac(k, .665)
            elif y == '2012': horn(k)
            else: vase(k, .2, .078, '1f3a8f'); lilies(k)
        if y == '2012':
            for x, z, h_, r_, c, cap in ((.57, .40, .10, .021, 'f2f1ec', '4a9a5a'), (.70, .42, .095, .036, 'f1efe8', 'f4f3ee')):
                with k.at(x, h, z): jar(k, h_, r_, c, cap, label='e0893a' if r_ > .03 else 'dfe6dc')
            with k.at(.84, h, .43): bottle(k, .2, .028, 'cfe4ee', '2f6fc0', label='dfeaf4', mat='water')
            with k.at(1.62, h, .40, ry=10): k.box(-.14, 0, -.1, .14, .006, .1, 'pa#e8b8c0', lm=0); k.box(-.12, .006, -.09, .13, .011, .1, 'pa#f0ece4', lm=0)
        with k.at(.6, h, .33) if y == '2013' else k.at(.6, h, .24): k.lathe([(.03, 0), (.04, .02), (.045, .06), (.035, .1), (.02, .125), (.022, .135)], 'gl#f1efe8', 16); k.ball(0, .145, 0, .02, 'gl#f1efe8', 10, 6); k.tube([(.04, .05, 0), (.07, .07, 0), (.075, .1, 0)], .007, 'gl#f1efe8', n=6); k.tube([(-.038, .1, 0), (-.07, .09, 0), (-.06, .04, 0)], .005, 'gl#f1efe8', n=6)
        with k.at(.555, h, .42): jar(k, .07, .018, 'f2efe8', 'c83a4a', label='e8c8d0')
        for x, z, a, c in ((1.42, .34, 12, 'f4f3ee'), (1.52, .37, -9, 'dfe9f2'), (1.34, .38, 24, 'f4f3ee'), (1.62, .33, 8, 'cfe0ee')):
            with k.at(x, h, z, ry=a): k.box(-.1, 0, -.07, .1, .0025, .07, 'pa#' + c, lm=0); k.box(-.06, .0025, -.04, .05, .0032, .03, 'pa#7fa6c8', lm=0)
        with k.at(1.38, h, .24): jar(k, .055, .035, '5a9a8a', '8a5a7a'); 
        with k.at(1.47, h, .27, rz=90): k.cyl((0.02, -.05, 0), (.02, .05, 0), .018, 'mt#f29aa8', n=10)
        # the leaves that hang by the lobby
        for i in range(26): t = i / 25; g2 = R(i); yy = 1.92 - t * .52; k.net(np.array([[[1.845 + g2.uniform(-.02, .03) + u * .018, yy + v * .03, .015 + .02 * g2.random() + abs(u) * .006] for u in (-1, 0, 1)] for v in (-1, 0, 1)]), 'leafy#' + ('4a6a3a', '6a8a4a', '3a5a30')[i % 3], two=True)
    # the shelf for the altar, high in the corner: .8 along the north wall
    with north(k, XE - .8, 0, 1.725):
        o = [(0, 0), (.8, 0), (.8, .37), (.75, .385), (.05, .385), (0, .37)]; k.extrude(o, .008, .036, 'mahd', lm=60, bottom=True); wv = [(x, -.03 - .014 * math.cos(x * 40)) for x in np.linspace(0, .8, 33)]; ribbon(k, wv, .05, .355, .372, 'mahd')
        for x in (.06, .7): beam(k, (x, -.42, .012), (x, .0, .012), .03, .012, 'lgrey', up=(0, 0, 1), lm=0); beam(k, (x, -.35, .015), (x, -.02, .26), .02, .012, 'lgrey', up=(0, 0, 1), lm=0); beam(k, (x, -.004, .01), (x, -.004, .3), .025, .01, 'lgrey', lm=0)
        with k.at(.4, .036, .2): k.lathe([(.035, 0), (.04, .006), (.03, .015), (.055, .05), (.06, .075), (.052, .075), (.045, .05)], 'brass', 18); [k.cyl((x, .05, z), (x * 1.6, .05 + h_, z * 1.6), .0016, 'mt#8a2a1a', n=5) for x, z, h_ in ((0, 0, .2), (.012, .006, .16), (-.01, .01, .13))]
        for x in (.27, .53):
            with k.at(x, .036, .16): k.lathe([(.022, 0), (.024, .005), (.01, .014), (.01, .09), (.016, .095)], 'gl#b8322a', 12); k.lathe([(.009, .095), (.01, .11), (.0005, .13)], 'candle', 10)
        with k.at(.12, .036, .14): vase(k, .13, .038, 'c9a23a'); flowers(k, ['8a3a7a', 'b04a8a', '6a2a5a'], n=9, h=.13, sp=.07, y=.11, seed=3)
        with k.at(.66, .036, .17): k.box(-.05, 0, -.03, .05, .14, .03, 'pa#e8a63a', r=.003); 
        with k.at(.6, .036, .29): cup(k, .02, .03)
def seats(k, y):
    m = 'sofawood'; T = .45
    with north(k, 2.98, .33): sofa(k, 1.56, 3, m, D=.6)
    with k.at(1.64, 0, 1.08, ry=90): sofa(k, 1.04, 2, m, D=.66)
    with k.at(1.83, 0, .3): cornertable(k, .5, .47, m)
    with k.at(2.89, 0, .93): coffee(k, 1.2, .56, T, m)
    with k.at(4.0, 0, .24): stool(k, .34, .42, m)
    c = 'cushion' if y in ('2012', '2013') else 'cl#c4bd68'
    if y == '2008':                                                                    # flowered pads on the seats
        for x, z, w in ((2.55, .36, .50), (3.09, .36, .50), (3.62, .36, .48)): k.box(x - w / 2, .405, z - .25, x + w / 2, .435, z + .25, 'yellowfl', r=.012, lm=40)
        for z in (.86, 1.34): k.box(1.40, .405, z - .23, 1.88, .435, z + .23, 'yellowfl', r=.012, lm=40)
        with k.at(1.50, .60, 1.52, ry=96, rz=66): pillow(k, .42, .42, .13, c)
    with k.at(2.5, .41, .33, ry=6): pillow(k, .46, .4, .13, c)
    with k.at(3.6, .6, .33, ry=8, rz=68): pillow(k, .42, .42, .13, c)
    # on the corner table: the box, the telephone, a calendar, tulips and roses; before that the Buddha beside the larkspur (2009), gladioli (2008)
    if y != '2013':
        if y == '2008':
            with k.at(1.74, .47, .22): vase(k, .2, .06, 'cfdcd2', 'gl'); gladioli(k)
        else:
            with k.at(1.69, .47, .27, ry=38): dilac(k, .665)
            with k.at(1.99, .47, .2): larkspur(k)
    if y == '2013':
      with k.at(1.7, .47, .38, ry=-4): k.box(-.14, 0, -.1, .14, .1, .1, 'mt#e9e4da', r=.004); k.box(-.145, .1, -.105, .145, .125, .105, 'mah', r=.006, grain='x')
    with k.at(1.88, .47, .42, ry=-18): k.box(-.09, 0, -.1, .09, .035, .1, 'pl#e6e0a8', r=.012); k.box(-.085, .035, -.1, -.035, .06, .1, 'pl#ece6b4', r=.015); [k.box(-.01 + i * .026, .035, -.05 + j * .028, .01 + i * .026, .041, -.032 + j * .028, 'pl#f6f3e0', r=.002, lm=0) for i in range(3) for j in range(4)]
    if y == '2013':
      with k.at(1.99, .47, .2, s=1.05): vase(k, .2, .055, 'd6dcde'); flowers(k, ['c8283a', 'c8283a', 'f0c23c', 'd84a6a', 'c8283a', 'e8842e'], n=16, h=.2, sp=.13, y=.17, seed=4, r=.024)
    with k.at(2.06, .47, .35, ry=-25): k.box(-.05, 0, -.03, .05, .004, .05, 'pa#c8322c', lm=0); beam(k, (0, 0, .03), (0, .19, -.005), .1, .004, 'pa#f4f3ee', up=(0, 0, 1), lm=0); beam(k, (0, 0, -.045), (0, .19, -.008), .1, .004, 'pa#f4f3ee', up=(0, 0, 1), lm=0)
    # on the tea table
    if y != '2013':
        with k.at(2.89, T, .93):
            if y == '2008':
                k.box(-.56, .001, -.24, .56, .009, .24, 'glasstop', r=.002, lm=0)
                with k.at(.30, .009, .02): vase(k, .19, .05, 'e4e0d4'); lilies(k, 21, .30, .24, ('c8325a', 'f2e8da', 'e89a5a', 'd84a70', 'f4ece0'), 21)
            else:
                with k.at(.18, 0, -.04, ry=-14): basin(k, .27, .16, .05, 'b2d83a' if y == '2012' else 'e8e4d8'); [cup(k, .026, .034, 'f2f1ec') for _ in (0,)]
                with k.at(-.08, 0, .02): k.lathe([(.05, 0), (.062, .03), (.06, .07), (.035, .095), (.02, .10), (1e-3, .108)], 'gl#8a4a34', 20); k.tube([(.055, .05, 0), (.085, .06, 0), (.10, .085, 0)], [.009, .008, .006], 'gl#8a4a34', n=7)
            with k.at(-.36, 0, .1, ry=20): k.box(-.09, 0, -.022, .09, .018, .022, 'pl#141416', r=.007)
    if y == '2013':
        with k.at(2.89, T, .93):
            with k.at(-.22, 0, -.02): k.lathe([(.026, 0), (.028, .004), (.036, .09), (.034, .09), (.026, .008), (1e-4, .008)], 'greenglass', 18)
            with k.at(.03, 0, -.05): jar(k, .15, .042, 'e07a2a', 'f0c23a', label='f1ece0')
            with k.at(.32, 0, -.12): k.lathe([(.055, 0), (.056, .12)], 'gl#1f3f6a', 24); k.lathe([(.058, .118), (.058, .132), (.05, .136), (1e-4, .136)], 'pl#eef0f0', 24)
            with k.at(.22, 0, .08, ry=-24): basin(k, .27, .16, .05, 'b2d83a'); [jar(k, .06, .028, 'e8ecec', 'eef0f0') if i == 0 else jar(k, .055, .018, 'c8d0d0', 'd8dcdc') for i in (0,)]; k.box(-.09, .01, -.03, .0, .035, .0, 'pl#1a1a1c', r=.004)
            with k.at(-.12, 0, .14, ry=-22): k.box(-.09, 0, -.022, .09, .018, .022, 'pl#141416', r=.007); [k.box(-.075 + i * .02, .018, -.012 + j * .012, -.065 + i * .02, .02, -.005 + j * .012, 'pl#4a4c50', lm=0) for i in range(7) for j in range(3)]
            k.box(-.4, -T + .178, -.08, -.18, -T + .24, .06, 'mt#8fc23a', r=.004); 
            with k.at(.06, -T + .178, .04, ry=8): papers(k, .32, .2, .05, 6, 3, ('dfe8f0', 'f0d8d0', 'f3f1ea', '6f9ad0'))
        with k.at(4.0, .42, .22, ry=5): k.box(-.13, 0, -.09, .13, .2, .03, 'mt#b8242c', r=.003); k.box(-.1, .14, .03, .1, .185, .031, 'pa#f2ead8', lm=0); k.box(-.12, .2, -.07, .12, .23, .05, 'pa#f0d23a', r=.003); 
        with k.at(4.1, .42, .32): bottle(k, .19, .027, 'e8443a', 'f2efe6')
        with k.at(3.92, .42, .33): jar(k, .05, .03, 'e9ecec', 'dfe3e3')
def corner(k, y):
    """round the front door and the balcony: the rack with helmets, water, shoes"""
    with west(k, 0, .56): pass
    with k.at(.17, 0, .36):                                                            # the steel rack behind the door's corner
        for x in (-.15, .15):
            for z in (-.2, .2): k.cyl((x, 0, z), (x, .74, z), .007, 'chrome', n=8, caps=False)
        for yy in (.12, .42, .72):
            for z in (-.2, .2): k.cyl((-.15, yy, z), (.15, yy, z), .005, 'chrome', n=6, caps=False)
            for x in np.linspace(-.15, .15, 7): k.cyl((x, yy, -.2), (x, yy, .2), .003, 'chrome', n=5, caps=False)
        with k.at(0, .73, .05, ry=70): helmet(k, '2a93c9')
        with k.at(-.02, .43, .06, ry=40): helmet(k, '2f7fc6')
        with k.at(.0, .13, -.02): k.sheet(lambda u, v: np.array([(u - .5) * .26, .1 * np.sin(u * math.pi) * np.sin(v * math.pi) + .01 * np.sin(u * 17 + v * 9), (v - .5) * .34]), 14, 14, 'cl#b0243a', lm=0)
        k.solid((-.16, 0, -.21), (.16, .8, .21))
    k.box(.0, 1.6, .28, .012, 1.63, .56, 'iron', r=.003, lm=0); [k.tube([(.012, 1.61, z), (.05, 1.6, z), (.055, 1.62, z)], .004, 'iron', n=5) for z in (.32, .42, .52)]
    with k.at(.1, 1.3, .42, rx=0, rz=-80): helmet(k, '1f6fb0')
    with k.at(.14, 0, .66): bottle20(k) if y != '1990' else None
    with k.at(.13, .74 * 0 + .0, .92): pass
    with k.at(.3, .0, .2): pass
    # shoes and sandals before the balcony door
    for x, z, a, c in ((.42, 2.32, 70, '2b2623'), (.62, 2.02, 95, '3a2a20'), (.38, 1.98, 60, '1e1e20'), (.3, 1.32, 80, '4a3024')):
        with k.at(x, 0, z, ry=a): sandal(k, c)
    with k.at(.75, 0, 1.45, ry=88): k.box(-.45, 0, -.28, .45, .008, .28, 'cl#4b3f3a', lm=40)
    # brooms against the south end of the door
    with k.at(.08, 0, 2.6): k.cyl((0, .28, 0), (-.03, 1.1, .1), .011, 'mt#b98a4a', n=8); k.sheet(lambda u, v: np.array([(u - .5) * (.12 + .16 * (1 - v)), .3 * v, .02 * np.sin(u * 30)]), 14, 4, 'mt#b0803a', two=True, lm=0)
def water(k, y):
    with k.at(D.STUB[2] + .2, 0, D.STUB[1] + .2): cooler(k)
    with k.at(D.STUB[2] + .52, 0, ZS - .16): bottle(k, .33, .075, 'bfe0f0', '3a7fd0', label='dfe9f2', mat='water')
def tank(k, y):
    """the wall aquarium in its moulded frame, on stacked stone; the low cabinet under it (photograph of 27/1/2009, video 3:25)"""
    with south(k, D.STUB[0] - .02, ZS):                                                # its own x runs west
        w0, w1 = 0, 1.28; f = 'mah'; k.quad((w0, 0, .012), (w1, 0, .012), (w1, D.H - .06, .012), (w0, D.H - .06, .012), 'stone', lm=80); k.box(w1, 0, 0, w1 + .012, D.H - .06, .014, 'stone', lm=0)
        a, b, c, d = .05, 1.23, .86, 1.72; t = .15; z1 = .12
        for q in ((a, c, b, c + t), (a, d - t, b, d), (a, c + t, a + t, d - t), (b - t, c + t, b, d - t)): k.box(q[0], q[1], .012, q[2], q[3], z1 - .025, f, r=.008, grain='x' if q[2] - q[0] > q[3] - q[1] else 'y')
        for q in ((a + t + .02, c + .03, b - t - .02, c + t - .035), (a + t + .02, d - t + .035, b - t - .02, d - .03), (a + .03, c + t + .02, a + t - .035, d - t - .02), (b - t + .035, c + t + .02, b - .03, d - t - .02)): field(k, rect(*q), [(0, z1 - .025), (.006, z1 - .012), (.018, z1 - .012), (.03, z1 - .02)], f, lm=0)
        for x in (a + t / 2, b - t / 2):
            for yy in (c + t / 2, d - t / 2): field(k, rect(x - .045, yy - .045, x + .045, yy + .045), [(0, z1 - .025), (.006, z1 - .006), (.045 * .98, z1 + .006)], f, lm=0)
        k.box(a - .03, d, .012, b + .03, d + .03, z1 + .01, f, r=.01, grain='x'); k.box(a + t - .012, c + t - .012, z1 - .03, b - t + .012, c + t, z1 - .005, f, r=.004, lm=0); k.box(a + t - .012, d - t, z1 - .03, b - t + .012, d - t + .012, z1 - .005, f, r=.004, lm=0)
        g0, g1, h0, h1 = a + t, b - t, c + t, d - t; k.quad((g0, h0, .02), (g1, h0, .02), (g1, h1, .02), (g0, h1, .02), 'tankback', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=70); s = lambda u, v: np.array([g0 + u * (g1 - g0), h0 + .05 + .018 * np.sin(u * 7) - v * .03, .022 + v * .07]); k.sheet(s, 16, 3, 'mt#a08a62', lm=40)
        g = R(21)
        for i in range(34):
            x = g0 + .03 + g.random() * (g1 - g0 - .06); z = .03 + g.random() * .05; hh = g.uniform(.1, .4) * (1.1 if x < g0 + .3 or x > g1 - .3 else .55); lean = g.uniform(-.06, .06); wd = g.uniform(.008, .018); P = np.array([[[x + lean * t * t + s_ * wd * math.sin(math.pi * min(.12 + t * .9, 1)), h0 + .05 + hh * t, z + .008 * math.sin(3 * t + i)] for s_ in (-1, 0, 1)] for t in np.linspace(0, 1, 7)]); k.net(P, 'weed#' + ('5f9a3a', '3f7a34', '7fae4a', '9ab85a')[i % 4], two=True)
        k.tube([(g0 + .2, h0 + .05, .05), (g0 + .34, h0 + .2, .055), (g0 + .5, h0 + .28, .05), (g0 + .62, h0 + .42, .055)], [.03, .024, .017, .009], 'mt#4a3a2c', n=8)
        for i in range(5 if y != '2013' else 0):
            with k.moving(f'fish{i}', g0 + .15 + i * .12, h0 + .2 + (i % 3) * .07, .06, kind='fish', box=[g0 + .07, h0 + .12, .05, g1 - .07, h1 - .08, .075]):
                x, yy, z = g0 + .15 + i * .12, h0 + .2 + (i % 3) * .07, .06; c = ('e8772a', 'd8a23a', 'e8572a', 'c8c4b4', 'e08a3a')[i]; L = .075; u = np.linspace(0, 1, 9); a_ = np.linspace(0, 2 * math.pi, 9)[:-1]; P = np.array([[[x + (.5 - s_) * L, yy + .034 * math.sin(math.pi * s_ ** .8) * math.sin(q), z + .011 * math.sin(math.pi * s_ ** .8) * math.cos(q)] for q in a_] for s_ in np.clip(u, .02, .98)]); d1 = np.roll(P, -1, 1) - np.roll(P, 1, 1); d0 = np.gradient(P, axis=0); k.ring(P, nrm(np.cross(d0, d1)), 'gl#' + c, lm=0, flip=True); k.net(np.array([[[x - L * .45 - t * .025, yy + s_ * (.006 + .022 * t), z] for s_ in (-1, 0, 1)] for t in (0, .5, 1)]), 'leafy#' + c, two=True)
        k.quad((g0, h0, .098), (g1, h0, .098), (g1, h1, .098), (g0, h1, .098), 'tankglass', lm=0)
        # the low cabinet, louvred, and what has been dropped on it
        A, B = .02, 1.2; k.box(A, .06, .02, B, .53, .36, 'cab', r=.004, grain='x'); k.box(A - .01, .53, .015, B + .02, .56, .385, 'cab', r=.007, grain='x'); k.box(A + .02, 0, .05, B - .02, .06, .33, 'trim', lm=20)
        for i in range(3):
            x0 = A + .02 + i * (B - A - .04) / 3; x1 = x0 + (B - A - .04) / 3 - .01; [k.box(*q, 'cab', r=.003, lm=0) for q in ((x0, .08, .36, x0 + .045, .51, .378), (x1 - .045, .08, .36, x1, .51, .378), (x0 + .045, .08, .36, x1 - .045, .125, .378), (x0 + .045, .465, .36, x1 - .045, .51, .378))]
            for yy in np.arange(.135, .455, .026): beam(k, (x0 + .045, yy, .366), (x1 - .045, yy, .366), .022, .006, 'cab', up=(0, .75, -.66), lm=0)
        for x, w, d_, hh, c, sd in ((.32, .42, .3, .19, '8a1f46', 3), (.78, .3, .26, .1, '4a7f86', 5), (1.0, .26, .24, .08, '7f8a3a', 8)): 
            with k.at(x, .558, .2): k.sheet(lambda u, v: np.array([(u - .5) * w, hh * (np.sin(u * math.pi) * np.sin(v * math.pi)) ** .6 * (1 + .18 * np.sin(u * 11 + sd) * np.cos(v * 9 + sd)), (v - .5) * d_ + .015 * np.sin(u * 13)]), 18, 16, 'cl#' + c, lm=0)
        k.solid((A, 0, 0), (B, .9, .38)); k.solid((a, .8, 0), (b, 1.8, .14))
def walls(k, y):
    with north(k, 2.19, 0, 1.96): pendulum(k)
    with north(k, 1.82, 0, 1.3): switch(k, .1, .075, 1)
    with north(k, 2.92, 0, 2.3): tubelamp(k, 1.23)
    with south(k, 2.36, ZS, 1.74): frame(k, .2, .34, 'print1')
    with south(k, 4.05, ZS, 1.3): switch(k, .12, .075, 2)
    with south(k, 5.28, ZS, 1.3): switch(k, .12, .075, 2)
    with south(k, 5.1, ZS, 1.3): switch(k, .085, .075, 1)
    # the lamp of crossed boards on the ceiling, the downlights
    H = D.H; fx, fz = 3.5, 1.44
    with k.at(fx, H, fz):
        for a in (0, 45):
            with k.at(ry=a):
                for s in (-1, 1): k.box(-.24, -.1, s * .1 - .02, .24, -.035, s * .1 + .02, 'mahd', r=.004, grain='x', lm=0); k.box(s * .1 - .02, -.075, -.24, s * .1 + .02, -.01, .24, 'mahd', r=.004, grain='z', lm=0)
        k.box(-.14, -.16, -.14, .14, -.05, .14, 'shade', r=.01, lm=0); k.lamp('ceiling', 1, (-.14, -.165, -.14), (.28, 0, 0), (0, 0, .28)); k.box(-.16, -.012, -.16, .16, 0, .16, 'mahd', lm=0)
    for x, z in ((5.15, .43), (5.15, 2.41), (2.2, .6), (2.2, 2.3), (.7, .7), (.7, 2.3)):
        with k.at(x, 0, z): downlight(k, H)
    with k.at((D.LOB[0] + D.LOB[2]) / 2, 0, (D.LOB[1] + D.LOB[3]) / 2): downlight(k, D.SOF)
def living(k, y='2013'):
    assert y in ('2008', '2009', '2012', '2013'), y
    tvwall(k, y); seats(k, y); corner(k, y); water(k, y); tank(k, y); walls(k, y)
    with k.at(4.36, 0, .36, ry=-66): mistfan(k, 'fan1') if y == '2013' else standfan(k, 1.0, '2a2a2e', '55585c', '8a8f96', move='fan1')
    with k.at(4.72, 0, 1.05, ry=8): stool(k, .3, .3, 'sofawood')
