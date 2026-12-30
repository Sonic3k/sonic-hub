"""What stands in the long room, phase by phase, where the photographs have it. For every place a camera was found first (its lens, where it stood, which way it looked: from the walls, the doors, the joints of the floor), then the things were read off through it;
a thing's place is good to about 10 cm, its size to 2 or 3. The frame is that of house_make.py. What no photograph shows is left out or said to be a guess."""
from house_nineties import *; from house_tet import wildpeach; from house_dining import plasticbag
M.update(matred=pic('matred', .97), matgreen=pic('matgreen', .97), damask=pic('damask', .8), cranes=pic('cranes', .3), stains=dict(map='stains', color='#ffffff', tile=[1, 1], clamp=True, rough=.95, alpha='blend'))
def furnish(k, p, L, H, BE):
    at = k.at
    mirrorat(k, XE)                                                                         # it hung there all the years
    for z, on in ((1.75, 'tube'), (6.15, 'tubeb')):
        with west(k, XW, z + 1.23, 2.755): tubelamp(k, 1.23, on=on)
    with west(k, XW, .285 if p < 'c' else .20, 1.31): intercom(k)
    if p >= 'c':
        for x, z, n in ((.02, 1.85, 'quat1'), (.12, 6.25, 'quat2')):
            with at(x, H, z): fan(k, n)
    {'a1995': f1995, 'b1999': f1999, 'c2004': f2004, 'd2008': f2008, 'e2010': f2010, 'f2013': f2013, 'g2018': f2018}[p](k, L)
def whitetable(k, w, d, legs='me#a9adb0'):
    k.box(-w / 2, .700, -d / 2, w / 2, .735, d / 2, 'pl#f0eee8', r=.006); k.box(-w / 2 + .04, .62, -d / 2 + .04, w / 2 - .04, .70, d / 2 - .04, 'pl#d8d5cc'); [k.box(x - .02, 0, z - .02, x + .02, .62, z + .02, legs, r=.003) for x in (-w / 2 + .06, w / 2 - .06) for z in (-d / 2 + .06, d / 2 - .06)]; k.solid((-w / 2, 0, -d / 2), (w / 2, .735, d / 2))
def stitches(k):
    """four small pictures in cross stitch, black frames, red mounts, a gold line: 35 cm wide, 41 from one to the next (measured in two photographs of 2009)"""
    for i in range(4): x = (i - 1.5) * .413; k.box(x - .175, 0, 0, x + .175, .455, .024, 'gl#1c1212', r=.005, skip='z'); k.box(x - .150, .025, .023, x + .150, .430, .0245, 'gl#b01c1c', lm=0); k.box(x - .112, .058, .0244, x + .112, .397, .0252, 'mt#c9a24a', lm=0); pq(k, x - .108, .062, x + .108, .393, .0256, 'stitch_%d' % i, 40)
def wingset(k, z, along='W', mats_='matred', cush=(), side=0):
    """the bench along a wall, its middle at z"""
    with (west(k, XW + RAIL, z) if along == 'W' else east(k, XE - RAIL, z)): bench(k, 3, mats_, cush)
def onechair(k, z, along='W', mats_='matred', cush=()):
    with (west(k, XW + RAIL, z) if along == 'W' else east(k, XE - RAIL, z)): armchair(k, mats_, cush)
def shelfpapers(k): papers(k, .30, .40, .02, 4, 8); k.box(.22, 0, -.09, .40, .08, .05, 'pa#d9dce0', r=.01)
def lowtable(k, x, z, ry=90, on=None, papers_=True):
    with k.at(x, 0, z, ry=ry): teatable(k)
    if papers_:
        with k.at(x, .1725, z, ry=ry): shelfpapers(k)
    if on:
        with k.at(x, .526, z, ry=ry): on(k)
# ── 2004-2009: the carved set by the western wall ──
def setofthewest(k, mats_, cush, chaircush=()):
    wingset(k, 1.87, 'W', mats_, cush); onechair(k, .625, 'W', mats_)
    with k.at(-.41, 0, 3.12, ry=180): armchair(k, mats_, chaircush)
    lowtable(k, -.13, 1.47, 90, lambda k: teaset(k, 'tet'))
def f2004(k, L):
    """19/10/2004: at the back a white table with odds and ends, a machine in a black steel case by the wall with the telephone on it, chairs of steel tube; a bank's calendar. The set by the doors: from a print of the next winter"""
    at = k.at; setofthewest(k, 'matred', ())
    with at(1.12, 0, 1.70): roundstand(k, .70, .205)
    with at(1.12, .70, 1.70): k.lathe([(.15, 0), (.15, .003), (.001, .0032)], 'pa#e8e4d6', 24); bigvase(k, 'glad')
    with south(k, .466, L - .004, 1.275): hungsheet(k, .368, .49, 'bankcal', .46)
    with at(-.45, 0, 4.54): whitetable(k, 1.235, .62)
    with at(-.45, .735, 4.54): ontable04(k)
    with at(-1.16, 0, 6.28): steelcase(k)
    with at(-.72, 0, 6.42, ry=8): k.box(-.045, 0, -.20, .045, .44, .20, 'pl#d8d5c8', r=.006); keyb(k)
    for x, z, a in ((-.02, 6.88, 176), (.50, 6.90, 186), (1.06, 6.96, 200)):
        with at(x, 0, z, ry=a): foldchair(k, '4a1a20')
    with at(.90, 0, 6.02, ry=8): panelstool(k)
    with east(k, XE - .02, 3.86, .0): broom(k)
def keyb(k): k.box(.055, 0, -.21, .085, .45, .21, 'pl#2c2d30', r=.004); [k.box(.085, .03 + i * .05, -.18 + j * .062, .088, .065 + i * .05, -.135 + j * .062, 'pl#46484c', lm=0) for i in range(8) for j in range(6)]
def ontable04(k):
    """on the white table, at its western end: an orange box, a crocheted bag, tins of tea, a sheaf of papers"""
    with k.at(-.36, 0, .02, ry=6): k.box(-.055, 0, -.05, .055, .15, .05, 'pa#dd6a1e', r=.003); k.box(-.050, .15, -.045, .050, .21, .045, 'pa#eceae2', r=.002)
    with k.at(-.54, 0, .05): k.box(-.05, 0, -.10, .05, .055, .10, 'pl#2f7a3e', r=.012)
    with k.at(-.17, 0, .06): u, v = np.meshgrid(np.linspace(0, 1, 19), np.linspace(0, 1, 8)); a = u * 6.2832; r = .075 * np.sqrt(np.clip(1 - (v - .35) ** 2 * 1.9, 0, 1)) * (1 + .05 * np.sin(a * 5 + v * 9)); k.net(np.stack([np.cos(a) * r * 1.2, .002 + v * .15, -np.sin(a) * r], 2), 'weave#d9c4a8', two=True)
    with k.at(.12, 0, -.02, ry=-8): papers(k, .21, .29, .03, 6, 11)
    with k.at(.40, 0, .06): k.lathe([(.001, 0), (.042, 0), (.042, .10), (.036, .11), (.001, .112)], 'gl#4a7a2e', 20)
def steelcase(k):
    """the machine in its black steel case, its bright front to the east: on it a screen turned away, two gilt animals, a white telephone"""
    k.box(-.31, .02, -.23, .29, .705, .23, 'pl#17181b', r=.004); k.box(.29, .015, -.235, .325, .715, .235, 'me#c4c7c8', r=.010); k.box(-.315, .705, -.235, .300, .722, .235, 'pl#1f2024', r=.004); [k.box(-.17 + i * .010, .56, -.2312, -.166 + i * .010, .585, -.2302, 'pl#0b0c0e', lm=0) for i in range(34)]
    with k.at(-.02, .722, .03, ry=104): monitor(k, 'dfe0da', 'screenoff')
    with k.at(.20, .722, -.05): k.ball(0, .030, 0, .026, 'mt#c9a23a', 9, 6, 1.2); k.ball(0, .068, 0, .014, 'mt#c9a23a', 8, 6)
    with k.at(.06, .722, -.13): [k.ball(x, .030, z, r, 'mt#c9a23a', 9, 6, .8) for x, z, r in ((0, 0, .035), (.040, .01, .018), (-.02, .03, .012), (-.02, -.03, .012))]; k.ball(.055, .052, .012, .014, 'mt#c9a23a', 8, 6)
    with k.at(-.17, .722, -.12, ry=8): k.box(-.09, 0, -.085, .09, .045, .085, 'pl#e6e9ea', r=.012); k.box(-.08, .045, -.075, -.03, .075, .075, 'pl#eff0f0', r=.012); [k.box(.0 + i * .025, .045, -.04 + j * .026, .018 + i * .025, .049, -.022 + j * .026, 'pl#8a9298', lm=0) for i in range(3) for j in range(4)]
    k.solid((-.32, 0, -.24), (.33, .9, .24))
def f2008(k, L):
    """24/2/2008, 15/4/2008, 14/2/2009"""
    at = k.at; setofthewest(k, 'matred', ((-.58, 'damask', 8), (.60, 'damask', -10)), ((.0, 'damask', 4),))
    with south(k, -.807, 3.36): counter08(k)
    with south(k, -.807, 3.36, .95): oncounter(k)
    with west(k, XW, 1.445, 1.615): stitches(k)
    with at(1.10, 0, 1.74): roundstand(k, .70, .205)
    with at(1.10, .70, 1.74): k.lathe([(.16, 0), (.16, .003), (.001, .0032)], 'pa#e9e7dc', 24); bigvase(k, 'tulips')
    with at(1.00, .702, 1.60, ry=-62, rx=-10): k.box(-.105, 0, 0, .105, .15, .003, 'pa#e2606a', lm=0); pq(k, -.105, 0, .105, .15, .0035, 'tetcard', 40)
    with at(1.28, 0, 2.38, ry=8): panelstool(k)                                                 # (before the table in 2009, where one could not have got past the leather stool of 2008)
    with at(.75, 0, 2.50): pouffe(k, .42, .40)
    with at(1.18, 0, .84, ry=-70): bistro(k)
    with at(-1.26, 0, .17): bambooshelf(k)
    with south(k, .466, L - .004, 1.42): hungsheet(k, .36, .50, 'bankcal', .16)
    with at(1.10, 0, 5.98, ry=-90): motorbike(k, '#1c5c8c', 'wave')
    with at(-1.38, 2.78, 3.98): balloons(k, [(-.02, 0, 0, 'c4202a'), (.14, .05, .06, 'e88ab0'), (.05, -.16, .08, 'd9621c')])
    with east(k, XE - .02, 3.86, .0): broom(k)
    with at(1.32, 0, 4.60, ry=86): rolledmats(k)
# ── since the works of 2009: the set moved to the eastern wall, the television stands under the steps of the cut-down wall ──
def television(k, x, L, board=.025, yellow=None):
    with south(k, x, L - .002): tvcabinet(k)
    with south(k, x + board, L - .26, .672): tvboard(k)
    with k.at(x + board - .005, .790, L - .42, ry=180): tubetv(k)
    with k.at(x + board - .03, 1.315, L - .26, ry=180): settop(k)
def f2010(k, L):
    """1/1/2010 and 11/4/2010, the old floor still in"""
    at = k.at; wingset(k, 6.31, 'E', 'matred', ((.52, 'damask', 8),)); onechair(k, 5.07, 'E')
    with at(.30, 0, 4.70): armchair(k)
    lowtable(k, .305, 6.31, 90, sweets2010); television(k, .472, L)
    for x, z, c, e in ((1.10, .24, '15241a', 'e6e2cc'), (1.17, .15, '2a0f14', 'c9b48a'), (1.03, .14, '1a1a1c', 'd8d0b0')):
        with at(x, .672, L - z): winebottle(k, c, e)
    with at(.98, .672, L - .34): k.lathe([(.022, 0), (.026, .008), (.042, .045), (.045, .055), (.041, .055), (.02, .012)], 'bluewhite', 18)
    with at(1.34, 0, 7.40): tallstand(k)
    with at(1.34, .76, 7.40): bigvase(k); yellowspray(k)
    with west(k, XW, 1.445, 1.615): stitches(k)
    with at(-1.26, 0, .17): bambooshelf(k)
    with at(-1.02, 0, 1.92, ry=90): motorbike(k, '#c9ccc6', 'wave')
    with at(1.14, 0, .78, ry=-60): bistro(k)
    plasticbag(k, 1.28, .26, .21, .52, 'c9ccc6', 'bag')
    with west(k, XW, L - .17, 1.62): tealbox(k)
def yellowspray(k):
    g = rng(77); out = []; grown(k, (0, .27, 0), (.02, 1, .02), .20, .008, 3, g, out, 'mt#7a8a3a', .7, .1); P = [q for q in out if q[2] < .006]
    for i in range(170): p, d, _ = P[int(g.integers(len(P)))]; k.ball(*(p - d * g.uniform(0, .07) + g.normal(0, .010, 3)), .0085, 'leafy#' + ('d9c83a', 'c9b82e', 'e6d85a')[i % 3], 5, 4)
def sweets2010(k):
    """1/1/2010: a red poster rolled out over the glass, a tumbler, a bag of sweets"""
    k.box(-.50, .001, -.16, .02, .003, .26, 'pa#c22420', lm=0); k.box(-.52, .0008, -.18, .04, .0022, .27, 'pa#eceae4', lm=0); k.box(-.42, .003, -.10, -.18, .0036, .10, 'pa#7ab0c8', lm=0); glasscup(k, .22, .02, 'c9d8dc'); glasscup(k, .40, -.16, 'c98a2a'); g = rng(3); [k.ball(.12 + g.normal(0, .05), .010, -.04 + g.normal(0, .05), .011, ['gl#d9a83a', 'gl#4a8a3a', 'gl#c8262e'][i % 3], 6, 4, .7) for i in range(16)]
def setoftheeast(k, mats_, cush, chaircush, on):
    wingset(k, 5.736, 'E', mats_, cush); onechair(k, 4.50, 'E', mats_)
    with k.at(.03, 0, 4.36): armchair(k, mats_, chaircush)
    lowtable(k, .022, 5.838, 91.2, on, False)
    with k.at(.18, 0, 6.97): roundstand(k, .512, .207)
    with k.at(.18, .512, 6.97): doilyon(k)
def f2013(k, L):
    """the new floor: Tết 2012 by the doors (the wild peach before the mirror), 16 and 23/2/2013 at the back (the flowers), 14/11/2010 the two black stools"""
    at = k.at; setoftheeast(k, 'matgreen', ((-.58, 'cl#c9ae6a', 7),), ((.0, 'cl#6a1c40', 5),), lambda k: teaset(k, 'tet')); television(k, .37, L, .125)
    with at(1.28, 0, 7.66): tallstand(k)
    with at(1.28, .76, 7.66): k.lathe([(.045, 0), (.050, .01), (.062, .10), (.055, .20), (.040, .25), (.048, .27), (.040, .26), (.001, .25)], 'gl#3a1020', 26)
    with at(1.28, 1.0, 7.66, s=1.25): lilies(k, 15, .42, 0)
    with at(.53, 1.345, L - .28): k.lathe([(.040, 0), (.048, .006), (.066, .035), (.070, .066), (.062, .098), (.040, .122), (.036, .128), (.001, .120)], 'gl#4a1a9a', 28); rosetuft(k)
    with at(-.24, .672, L - .30): flutedjug(k); roses(k, 30, .60, .27, .25, ('b01424', '9a0f1c', 'c02030'), 8, '#7ba072', .034)
    for z in (5.52, 6.04):
        with at(-.60, 0, z, ry=3): pouffe(k, .42, .42)
    wildpeach(k)
    with at(1.34, 2.42, 3.46): balloons(k, [(-.05, 0, 0, 'd9782a'), (.02, .08, .16, 'c4c8d0'), (-.14, .04, .05, 'd48ab8'), (.02, -.17, .06, 'd9782a'), (-.06, .20, -.04, 'c4c8d0'), (-.12, .19, .13, 'd98ac0')])
    with at(-1.08, 0, 1.90, ry=90): motorbike(k, '#1c5c8c', 'wave')
    with at(1.34, 0, 3.96): steelstool(k)
    with west(k, XW, L - .17, 1.62): tealbox(k)
def rosetuft(k):
    """the little bunch of February 2013 in the violet globe: some sixty small roses, cream, peach and rust, close together in a dome, white specks between them, leaves only at its rim"""
    g = rng(213); P, N = plants.blob(g, 60, (0, .165, 0), (.125, .09, .125), .5); plants.cards(k, P, N, .07, 'fine', g, '#7ba072')
    for i in range(62): t = (i + .5) / 62; y = 1 - t * 1.15; q = math.sqrt(max(0, 1 - y * y)); a = i * 2.4; d = np.array([math.cos(a) * q, y, math.sin(a) * q]); rosehead(k, d * [.150, .170, .150] + [0, .172, 0], d, .022, ('ecc8b0', 'e6b49a', 'c8522e', 'f0dcc4', 'd98a6a')[i % 5])
    for i in range(70): d = nrm(g.normal(0, 1, 3) + [0, .5, 0]); k.ball(*(d * [.163, .183, .163] + [0, .172, 0]), .0050, 'mt#f0eee6', 4, 3)
def steelstool(k):
    """a little folding stool of steel tube"""
    k.lathe([(.001, .455), (.135, .455), (.140, .462), (.135, .474), (.001, .478)], 'gl#6a1a20', 22)
    for s in (-1, 1): k.tube([(s * .10, .455, -.10), (s * .115, .02, .15)], .008, 'steelm', n=7); k.tube([(s * .088, .455, .10), (s * .100, .02, -.15)], .008, 'steelm', n=7); [k.ball(s * x, .012, z, .013, 'black', 7, 5) for x, z in ((.115, .152), (.100, -.152))]
    k.tube([(-.112, .10, .108), (.112, .10, .108)], .006, 'steelm', n=6); k.solid((-.14, 0, -.16), (.14, .48, .16))
def f2018(k, L):
    """the last photographs of the room: 11/8/2013 and 28/9/2013; nothing later is known, so the last years look so too"""
    at = k.at; setoftheeast(k, 'matred', (), (), lambda k: teaset(k, '')); television(k, .37, L, .125)
    with at(.24, .515, 6.93, ry=20): redbox(k)
    with at(1.22, 0, 6.90): panelstool(k)
    with at(-.22, .672, L - .32): bigvase(k)
    with at(1.28, 0, 7.66): tallstand(k)
    with at(-.62, 0, 3.38, ry=4): pouffe(k, .42, .40)
    for x, z, a in ((1.02, 1.21, 12), (.86, 1.73, -20), (-.48, 2.42, 28)):
        with at(x, 0, z, ry=a): plasticstool(k, '2f62c4', top='e4e0d0')
    with at(-1.08, 0, 1.70, ry=90): motorbike(k, '#1c5c8c', 'wave')
    with west(k, XW, L - .17, 1.62): tealbox(k)
