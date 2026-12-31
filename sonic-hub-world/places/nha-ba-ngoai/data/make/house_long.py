"""What stands in the long room, phase by phase, where the photographs have it. For every place a camera was found first (its lens, where it stood, which way it looked: from the walls, the doors, the joints of the floor), then the things were read off through it;
a thing's place is good to about 10 cm, its size to 2 or 3. The frame is that of house_make.py. What no photograph shows is left out or said to be a guess."""
from house_nineties import *; from house_flowers import *; from house_tables import *; from house_tet import wildpeach; import house_gran18 as E18
M.update(crochet=dict(map='crochet', color='#ffffff', tile=[.14, .14], rough=.95), giltlit=dict(color='#e6b830', rough=.20, metal=.25)); M.update({n: pic(n, .30) for n in ('tall14_0', 'tall14_1', 'board14')}); M.update(tvshow=dict(map='tvshow', color='#000000', emap='tvshow', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.12), matred=pic('matred', .97), matgreen=pic('matgreen', .97), damask=pic('damask', .8), cranes=pic('cranes', .3), stains=dict(map='stains', color='#ffffff', tile=[1, 1], clamp=True, rough=.95, alpha='blend'))
def furnish(k, p, L, H, BE, HS):
    at = k.at
    mirrorat(k, XE, *((1.815, .764) if p >= 'e' else (1.738, .779)))                          # it hung there all the years; a hand further to the south since the works of 2009
    for z, on in ((1.75, 'tube'), (6.15, 'tubeb')):
        with onwest(k, z + 1.23, 2.755): tubelamp(k, 1.23, on=on)
    with onwest(k, .565, 1.31): intercom(k, p >= 'c')
    if p >= 'c':
        for x, z, n in ((.02, 1.85, 'quat1'), (.12, 6.25, 'quat2')):
            with at(x, HS if z > 4 else H, z): fan(k, n, d=.075 + (HS - H if z > 4 else 0))                 # (HS: the ceiling of the half next to the stair, higher since 2009; the blades stayed where they were)
    {'a1995': f1995, 'b1999': f1999, 'c2004': f2004, 'd2008': f2008, 'e2010': f2010, 'f2013': f2013, 'g2018': f2018}[p](k, L)
def whitetable(k, w, d, legs='me#a9adb0'):
    k.box(-w / 2, .700, -d / 2, w / 2, .735, d / 2, 'pl#f0eee8', r=.006); k.box(-w / 2 + .04, .62, -d / 2 + .04, w / 2 - .04, .70, d / 2 - .04, 'pl#d8d5cc'); [k.box(x - .02, 0, z - .02, x + .02, .62, z + .02, legs, r=.003) for x in (-w / 2 + .06, w / 2 - .06) for z in (-d / 2 + .06, d / 2 - .06)]; k.solid((-w / 2, 0, -d / 2), (w / 2, .735, d / 2))
def stitches(k):
    """four small pictures in cross stitch, black frames, red mounts, a gold line: 32 cm wide, 37 from one to the next (measured in two photographs, of 2008 and 2009)"""
    for i in range(4): x = (i - 1.5) * .3745; k.box(x - .1595, 0, 0, x + .1595, .415, .024, 'gl#1c1212', r=.005, skip='z'); k.box(x - .137, .023, .023, x + .137, .392, .0245, 'gl#b01c1c', lm=0); k.box(x - .102, .053, .0244, x + .102, .362, .0252, 'mt#c9a24a', lm=0); pq(k, x - .098, .057, x + .098, .358, .0256, 'stitch_%d' % i, 40)
def wingset(k, z, along='W', mats_='matred', cush=(), side=0):
    """the bench along a wall, its middle at z"""
    with (onwest(k, z, 0, RAIL) if along == 'W' else east(k, XE - RAIL, z)): bench(k, 3, mats_, cush)
def onechair(k, z, along='W', mats_='matred', cush=()):
    with (onwest(k, z, 0, RAIL) if along == 'W' else east(k, XE - RAIL, z)): armchair(k, mats_, cush)
def turned_(k, f):
    """told in the table's own directions, its length along x"""
    with k.at(ry=90): f(k)
def shelfpapers(k): papers(k, .30, .40, .02, 4, 8); k.box(.22, 0, -.09, .40, .08, .05, 'pa#d9dce0', r=.01)
def lowtable(k, x, z, ry=90, on=None, shelf=None, cloth='lace', turned=0):
    """the low table along the room; on: what stands on its glass, shelf: what lies under it. Both are told in the room's own directions, or (turned) in the table's"""
    with k.at(x, 0, z, ry=ry): teatable(k, cloth=cloth)
    if shelf:
        with k.at(x, .1835, z, ry=ry - 90 + turned): shelf(k)
    if on:
        with k.at(x, .526, z, ry=ry - 90 + turned): on(k)
# ── 2004-2009: the carved set by the western wall ──
def setofthewest(k, mats_, cush, chaircush=(), on=(), table=(-.08, 1.91, 90.2), z=2.17):
    wingset(k, z, 'W', mats_, cush); onechair(k, z - 1.255, 'W', mats_)
    with k.at(-.25, 0, 3.42, ry=180): armchair(k, mats_, chaircush)
    lowtable(k, *table, *on)
def f2004(k, L):
    """19/10/2004: at the back a white table with odds and ends, a machine in a black steel case by the wall with the telephone on it, chairs of steel tube; a bank's calendar. The set by the doors: from a print of the next winter"""
    at = k.at; T_ = lambda f: (lambda k: turned_(k, f)); setofthewest(k, 'matred', (), (), (T_(lambda k: teaset(k, 'tet')), T_(shelfpapers)))
    with at(1.12, 0, 1.70): roundstand(k, .70, .205)
    with at(1.12, .70, 1.70): k.lathe([(.15, 0), (.15, .003), (.001, .0032)], 'pa#e8e4d6', 24); bigvase(k, 'glad')
    with south(k, .518, L - .004, 1.285): hungsheet(k, .386, .537, 'bankcal', .078, .18, 'a83a3a'); k.tube([(-.010, .615, .006), (-.013, 1.30, .012)], .0010, 'mt#8a4a44', n=3, caps=False)
    with at(-.505, 0, 4.435, s=1.03): whitetable(k, 1.42, .62)
    with at(-.505, .757, 4.435, s=1.03): ontable04(k)
    with at(-1.100, 0, 6.22, s=1.03): steelcase(k)
    with at(.050, 0, -.180, s=1.03): besidecase(k)
    for x, z, a in ((-.056, 6.735, 177), (.345, 6.76, 183), (.760, 6.79, 178), (1.185, 6.80, 190)):                       # the first where three pictures have it (one more stood beside it to the west, where one now walks); the others are hidden by those who sat on them
        with at(x, 0, z, ry=a): bowchair(k)
    with at(.95, 0, 6.03, ry=8): panelstool(k)
    with east(k, XE - .02, 3.97, .0): broom(k)
def besidecase(k):
    """beside the case, as far as people leave it to be seen: a white box with a crumpled bag on it, a keyboard stood on its end, the grey side of another case, a roll of paper; on the other side, flat against the wall, something tall and dark red"""
    k.box(-.865, 0, 6.25, -.722, .470, 6.66, 'pl#e6e4dc', r=.006); k.box(-.870, .440, 6.245, -.717, .472, 6.665, 'pl#eeece6', r=.005, lm=0); E18.puffed(k, (-.775, .515, 6.34), (.050, .050, .065), 'thickbag#dcdcda', 41)
    with k.at(-.676, .012, 6.155, ry=4, rx=4): k.box(-.066, 0, 0, .066, .430, .022, 'pl#1f2023', r=.004); [k.box(-.056 + i * .0190, .020 + j * .0195, -.004, -.0405 + i * .0190, .0365 + j * .0195, .001, 'pl#36383c', lm=0) for i in range(6) for j in range(20) if (i, j % 7) != (5, 3)]
    k.box(-.594, 0, 6.10, -.570, .455, 6.42, 'gl#8d949a', r=.004); k.cyl((-.700, .030, 6.37), (-.612, .030, 6.36), .028, 'pa#d8cfb8', n=12); k.box(-.830, .010, 6.355, -.712, .040, 6.395, 'pl#26306a', r=.008, lm=0); k.box(-1.386, 0, 5.52, -1.350, .790, 5.74, 'gl#6a1c20', r=.004)
def ontable04(k):
    """on the white table, along its far edge toward the western wall: a bag of cream crochet with a black cord, an orange box with a white one on it, a green parcel. The papers nearer to us are guessed"""
    with k.at(-.350, 0, .195): u, v = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 10)); a = u * 6.2832; r = .064 * np.sqrt(np.clip(1 - (v - .38) ** 2 * 2.1, 0, 1)) * (1 + .07 * np.sin(a * 3 + 1) * v + .04 * np.sin(a * 7 + v * 9)); k.net(np.stack([np.cos(a) * r * 1.15, .002 + v * .150, -np.sin(a) * r * .8], 2), 'crochet', two=True); [k.tube([tuple(p) for p in cr([(-.05 + i * .05, .150, -.02), (-.065 + i * .045, .11, -.062), (-.02 + i * .02, .045, -.078), (-.07 + i * .07, .006, -.095)], 4)], .0032, 'mt#141416', n=4) for i in range(3)]; TO.ell(k, (.082, .030, -.045), (.034, .030, .030), 'crochet', 12, 7)
    with k.at(-.478, 0, .205, ry=5): k.box(-.049, 0, -.045, .049, .130, .045, 'pa#dd6a1e', r=.003); k.box(-.038, .115, -.020, .040, .196, -.012, 'pa#f0eee8', r=.002)
    with k.at(-.600, 0, .205, ry=-4): k.box(-.066, 0, -.075, .066, .145, .075, 'pl#2f7a34', r=.022); k.box(-.040, .055, -.0762, .034, .118, -.0752, 'pa#8fb84a', lm=0); k.box(-.064, .150, -.075, .060, .166, -.045, 'mt#8a6a44', r=.004)
    with k.at(.12, 0, .05, ry=-8): papers(k, .21, .29, .03, 6, 11)
def goldbeast(k, turtle):
    """gilt animals of the kind one is given: a duck sitting, two tortoises one on the other's back"""
    g = 'giltlit'
    if turtle: [(TO.ell(k, (x, y, z), (.034 * q, .021 * q, .028 * q), g, 11, 7), k.tube([(x - .028 * q, y, z), (x - .046 * q, y + .012 * q, z), (x - .058 * q, y + .022 * q, z)], [.010 * q, .008 * q, .009 * q], g, n=7), [TO.ell(k, (x + sx * .022 * q, y - .016 * q, z + sz * .024 * q), (.010 * q, .008 * q, .008 * q), g, 6, 4) for sx in (-1, 1) for sz in (-1, 1)]) for x, y, z, q in ((.010, .024, 0, 1.), (-.026, .040, -.012, .72))]
    else: TO.ell(k, (0, .024, 0), (.026, .023, .020), g, 11, 7); k.tube([(-.010, .036, 0), (-.006, .056, 0), (-.002, .068, 0)], [.012, .008, .008], g, n=8); k.ball(.001, .074, 0, .0115, g, 9, 6); k.tube([(.010, .073, 0), (.021, .070, 0)], [.005, .002], g, n=6); k.tube([(-.022, .028, 0), (-.036, .040, 0)], [.010, .002], g, n=6)
def pad04(k):
    """a flat white box with a ribbed lid on a green foot (a telephone's, or a modem's: it is seen from behind)"""
    k.box(-.100, 0, -.083, .100, .014, .083, 'pl#3f8f8a', r=.004); k.box(-.104, .014, -.087, .104, .032, .087, 'pl#eeefec', r=.008); [k.box(-.098 + i * .0098, .016, .0868, -.093 + i * .0098, .030, .0880, 'pl#c4c8c6', lm=0) for i in range(20)]; k.box(.055, .0315, -.060, .090, .0330, -.015, 'pl#dadcd8', r=.001, lm=0)
def steelcase(k):
    """the machine in its case of black steel, its silver front to the east, two rows of slots down its side; on it the gilt animals and the flat white box; behind it on a low table the screen, leaning back, its light toward the room"""
    d = .148; k.box(-.29, .02, -d, .27, .705, d, 'pl#141518', r=.004); k.box(.27, .012, -d - .004, .302, .718, d + .004, 'gl#c4c8cb', r=.012); k.box(-.295, .705, -d - .003, .280, .722, d + .003, 'pl#1b1c1f', r=.004)
    for y in (.565, .605): [k.box(-.20 + i * .0112, y, -d - .0012, -.1945 + i * .0112, y + .026, -d - .0002, 'pl#3c3f44', lm=0) for i in range(38)]
    with k.at(.247, .722, -.095, ry=160): goldbeast(k, False)
    with k.at(.085, .722, -.085, ry=-12): goldbeast(k, True)
    with k.at(-.140, .722, .050, ry=184): pad04(k)
    k.tube([tuple(p) for p in cr([(-.24, .735, .06), (-.30, .765, .03), (-.335, .80, -.02), (-.325, .72, -.06), (-.315, .60, -.05)], 4)], .0045, 'mt#1a1a1c', n=5)
    k.box(-.32, .425, .20, .30, .445, .82, 'pl#cfcabb', r=.004); [k.box(x - .02, 0, z - .02, x + .02, .425, z + .02, 'mt#6a5a4a', lm=0) for x in (-.29, .27) for z in (.23, .79)]
    with k.at(.045, .445, .505, ry=101): k.lathe([(.105, 0), (.108, .010), (.060, .022), (.050, .034)], 'pl#d9d8cd', 18)
    with k.at(.045, .455, .505, ry=101, rx=-13): monitor04(k)
    k.solid((-.32, 0, -.16), (.31, .9, .82))
def f2008(k, L):
    """24/2/2008, 15/4/2008, 14/2/2009"""
    at = k.at; setofthewest(k, 'matred', ((-.58, 'damask', 8), (.60, 'damask', -10)), ((.0, 'damask', 4),), (table08, shelf08), (-.107, 1.857, 92.6), 2.22)                                # (the table as on 24 February 2008, by its two far corners; a year later it stood 8 cm farther from the doors. The bench was pushed about: its middle 2.10 m from the doors that day, 2.30 on 15 April, 2.34 a year later; here it stands between)
    with onwest(k, 2.12, .36): k.quad((-1.02, 0, .0006), (1.02, 0, .0006), (1.02, .54, .0006), (-1.02, .54, .0006), 'damp09', [[0, 0], [1, 0], [1, 1], [0, 1]], 0)      # the damp behind the bench, 14/2/2009
    with south(k, -.430, 3.63): counter08(k)
    with south(k, -.425, 3.62, .95): oncounter(k)
    with onwest(k, 1.807, 1.590): stitches(k)
    with at(1.265, 0, 1.768): carvedstand(k, .63, .176)
    with at(1.265, .63, 1.768): doilyon(k, .135); tulips08(k)
    with at(1.158, .631, 1.733, ry=-122, rx=-11): newyearcard(k)
    with at(1.27, 0, 3.02, ry=8): panelstool(k)                                                 # (before the table in 2009, where one could not have got past the leather stool)
    with at(.90, 0, 2.52): pouffe(k, .42, .40)
    with at(1.18, 0, .84, ry=-70): bistro(k)
    with at(-1.165, 0, .17): bambooshelf(k)
    with south(k, .466, L - .004, 1.42): hungsheet(k, .345, .50, 'bankcal08', .16)
    with at(1.10, 0, 5.98, ry=-90): motorbike(k, '#1c5c8c', 'wave')
    with at(-1.20, 2.76, 4.30): balloons(k, [(-.02, 0, 0, 'c4202a'), (.14, .05, .06, 'e88ab0'), (.05, -.16, .08, 'd9621c')])
    with east(k, XE - .02, 3.97, .0): broom(k)
    with at(1.32, 0, 4.62, ry=86): rolledmats(k)
# ── since the works of 2009: the set moved to the eastern wall, the television stands under the steps of the cut-down wall ──
def television(k, x, L, board=.025, show='tvglass'):
    with south(k, x, L - .002): tvcabinet(k)
    with south(k, x + board, L - .26, .672): tvboard(k)
    with k.at(x + board - .005, .790, L - .42, ry=180): tubetv(k, show)
    with k.at(x + board - .03, 1.315, L - .26, ry=180): settop(k)
def f2010(k, L):
    """1/1/2010 and 11/4/2010, the old floor still in"""
    at = k.at; wingset(k, 6.10, 'E', 'matred', ((.52, 'damask', 8),)); onechair(k, 4.89, 'E')
    with at(.24, 0, 4.60): armchair(k)
    lowtable(k, .218, 6.10, 93.5, sweets2010, under2010, turned=90); television(k, .472, L)
    for x, z, c, e in ((1.10, .24, '15241a', 'e6e2cc'), (1.17, .15, '2a0f14', 'c9b48a'), (1.03, .14, '1a1a1c', 'd8d0b0')):
        with at(x, .672, L - z): winebottle(k, c, e)
    with at(.98, .672, L - .34): k.lathe([(.022, 0), (.026, .008), (.042, .045), (.045, .055), (.041, .055), (.02, .012)], 'bluewhite', 18)
    with at(1.34, 0, 7.40): tallstand(k)
    with at(1.34, .76, 7.40): bigvase(k); yellowspray(k)
    with onwest(k, 1.807, 1.590): stitches(k)
    with at(-1.165, 0, .17): bambooshelf(k)
    with at(-.965, 0, 1.98, ry=90): motorbike(k, '#c9ccc6', 'wave')
    with at(1.14, 0, .78, ry=-60): bistro(k)
    clearbag(k, 1.24, .27)
    with onwest(k, L - .17, 1.62): tealbox(k)
def clearbag(k, x, z):
    """in the corner by the doors on 11/4/2010: a great bag of clear plastic stuffed with other bags, a yellow one among them, glinting in its folds"""
    E18.puffed(k, (x - .02, .10, z + .02), (.16, .23, .15), 'cl#565c58', 51); E18.puffed(k, (x - .07, .10, z + .085), (.12, .10, .08), 'thickbag#c2b545', 52); E18.puffed(k, (x + .02, .24, z + .05), (.13, .13, .12), 'thickbag#8f9692', 53); E18.puffed(k, (x, .135, z), (.225, .300, .205), 'clearbag', 54); g = rng(55)
    for i in range(46):                                                                        # where a fold catches the light
        a, b = g.uniform(1.6, 5.6), g.uniform(.05, 1.25); n = np.array([math.cos(b) * math.sin(a), math.sin(b), -math.cos(b) * math.cos(a)]); p = np.array([x, .135, z]) + n * [.226, .298, .206] * g.uniform(.95, 1.01); t = nrm(np.cross(n, g.normal(0, 1, 3))); s = np.cross(n, t); L, w = g.uniform(.008, .024), g.uniform(.0012, .0030)
        k.add([p - t * L, p + s * w, p + t * L, p - s * w], [n] * 4, np.zeros((4, 2)), [[0, 3, 2], [0, 2, 1]], 'gl#f2f6f4', lm=0)
def yellowspray(k):
    g = rng(77); out = []; grown(k, (0, .27, 0), (.02, 1, .02), .20, .008, 3, g, out, 'mt#7a8a3a', .7, .1); P = [q for q in out if q[2] < .006]
    for i in range(170): p, d, _ = P[int(g.integers(len(P)))]; k.ball(*(p - d * g.uniform(0, .07) + g.normal(0, .010, 3)), .0085, 'leafy#' + ('d9c83a', 'c9b82e', 'e6d85a')[i % 3], 5, 4)
def sweets2010(k):
    """the morning of 1/1/2010, where the photograph has it: over the far half of the glass a red poster of the new year with a white edge, its picture blue; a white bag of sweets half open, a tumbler, a wafer, a yellow wrapper pulled open, a clear packet"""
    k.box(-.541, .0010, -.262, -.048, .0024, .222, 'pa#eceae4', lm=0); k.box(-.512, .0024, -.262, -.050, .0031, .178, 'pa#b8242c', lm=0); k.box(-.392, .0031, -.262, -.172, .0037, .046, 'pa#8fbccc', lm=0); [k.box(-.392 + a, .0037, -.262 + c, -.392 + a + .010, .0040, .046 - d_, 'pa#' + q, lm=0) for a, c, d_, q in ((.060, 0, .02, 'a9cfdb'), (.100, .05, .05, 'dfe9ea'), (.150, 0, .01, '6f9fb4'), (.182, .03, .09, 'b9d8e0'))]; k.box(-.470, .0031, -.200, -.466, .0036, .160, 'pa#e6cfca', lm=0)
    with k.at(-.005, .003, .046, ry=24): lump(k, 0, .024, 0, .098, .026, .070, 'pa#f1f0ee', 21, (17, 9), .20); lump(k, .012, .045, .016, .050, .012, .034, 'gl#e58a96', 22, (13, 6), .18); lump(k, -.070, .030, -.050, .055, .022, .040, 'pa#f4f3f1', 23, (13, 7), .26)
    glasscup(k, .188, .028, 'd8c4c4', .098, .034); [k.ball(.188 + math.cos(a) * .0335, .045 + .016 * (i % 2), .028 + math.sin(a) * .0335, .0085, 'gl#c8323a', 7, 5, .8) for i, a in enumerate(np.arange(7) * .8976)]
    with k.at(.035, .001, .156, ry=-32): k.box(-.035, 0, -.0095, .035, .008, .0095, 'mt#c79a55', r=.002, lm=0)
    with k.at(.170, .002, .180, ry=28): lump(k, 0, .010, 0, .078, .012, .046, 'gl#e6cf3c', 24, (15, 7), .24); lump(k, .012, .019, .004, .024, .008, .012, 'mt#3a2a22', 25, (9, 5), .2)
    with k.at(.338, .001, .140, ry=2): k.box(-.030, 0, -.074, .030, .022, .074, 'gl#c9cfce', r=.006, lm=0); k.box(-.029, .0205, -.068, .029, .0228, .070, 'gl#aab4b4', r=.002, lm=0)
def under2010(k):
    """on the slats under it, 11/4/2010: a packet of paper napkins in clear film, two white plates"""
    with k.at(.330, 0, -.105, ry=8):
        for i in range(2): k.box(-.066, .004 + i * .062, -.100, .066, .064 + i * .062, .100, 'pa#f1f2f0', r=.012, lm=0); k.box(-.0665, .022 + i * .062, -.060, .0668, .046 + i * .062, .020, 'pa#c9d3dc', r=.004, lm=0)
    with k.at(.130, 0, .040):
        for i in range(2): k.lathe([(.060, .004 + i * .010), (.066, .006 + i * .010), (.104, .020 + i * .010), (.112, .026 + i * .010), (.110, .028 + i * .010), (.066, .010 + i * .010), (.001, .009 + i * .010)], 'gl#eef0ec', 28)
def setoftheeast(k, mats_, cush, chaircush, on):
    wingset(k, 5.755, 'E', mats_, cush); onechair(k, 4.555, 'E', mats_)
    with k.at(.114, 0, 4.41): armchair(k, mats_, chaircush)
    lowtable(k, .127, 5.873, 90.4, on, None, 'laceplain')
    with k.at(.282, 0, 6.965): carvedstand(k, .512, .207)
    with k.at(.362, .512, 6.910): doilyon(k, .152, .0015, (.08, -.055, .203))
def f2013(k, L):
    """the new floor: Tết 2012 by the doors (the wild peach before the mirror), 16 and 23/2/2013 at the back (the flowers), 14/11/2010 the two black stools"""
    at = k.at; setoftheeast(k, 'matgreen', ((-.58, 'cl#c9ae6a', 7),), ((.0, 'cl#6a1c40', 5),), table13); television(k, .37, L, .28, 'tvshow')
    with at(1.28, 0, 7.66): tallstand(k)
    with at(1.28, .76, 7.66): doilyon(k, .110); lilies13(k)
    with at(.53, 1.340, 7.795): globe13(k)
    with at(1.055, .672, 7.65): foildish(k)
    for x, z in ((-.145, 7.555), (-.200, 7.625)):
        with at(x, .672, z): waterbottle(k, 'c4202a')
    with at(-.24, .672, 7.77): flutedjug(k); roses13(k, (-.24, .672, 7.77))
    for z in (5.60, 6.04):
        with at(-.465, 0, z, ry=3): pouffe(k, .42, .42)
    with at(.052, 0, -.010): wildpeach(k)                                                       # (traced before the western wall was found to stand askew: its four cameras stand 5 cm further east since)
    with at(1.34, 2.38, 3.54): balloons(k, [(-.05, 0, 0, 'd9782a'), (.02, .08, .16, 'c4c8d0'), (-.14, .04, .05, 'd48ab8'), (.02, -.17, .06, 'd9782a'), (-.06, .20, -.04, 'c4c8d0'), (-.12, .19, .13, 'd98ac0')])
    with at(-.965, 0, 2.08, ry=90): motorbike(k, '#1c5c8c', 'wave')
    with at(1.327, 0, 4.080): wirestand(k)
    with at(.998, 0, 2.948, ry=90), at(rx=4): bicycle(k, turn=10)                                       # its front wheel, mudguard and basket are in two pictures of 23/1/2012, the rest is any bicycle
    for a, b in (((1.290, .985, 1.712), (1.474, .806, 2.040)), ((1.286, .946, 1.712), (1.474, .802, 2.046))): wire(k, [a, tuple((np.array(a) + b) / 2 - [0, .004, 0]), b], '3f8a4c', .0014)
    with onwest(k, L - .17, 1.62): tealbox(k)
def wirestand(k):
    """a low stand of steel wire on four balls, as umbrellas are put in: a ring where its legs bend outward, a wider one over it, a grate near the floor (23/1/2012; its left side is behind a man's legs)"""
    q = lambda a, y: [(-a, y, -a), (a, y, -a), (a, y, a), (-a, y, a)]
    for (x, y, z), (u, v, w), (e, f, g_) in zip(q(.118, .012), q(.104, .490), q(.128, .545)): k.tube([(x, y + .010, z), (u, v, w), (e, f, g_)], .0062, 'steelm', n=6); k.ball(x, y, z, .0125, 'black', 8, 6)
    [k.tube(q(a, y), r, 'steelm', n=5, closed=True) for a, y, r in ((.104, .488, .0030), (.128, .545, .0036), (.115, .175, .0030), (.116, .150, .0030))]; [k.tube([(-.115, .150, z), (.115, .150, z)], .0020, 'steelm', n=4) for z in np.linspace(-.092, .092, 7)]; k.solid((-.13, 0, -.13), (.13, .55, .13))
def f2018(k, L):
    """the last photographs of the room: 11/8/2013 and 28/9/2013 (the set, the stools), 2/2/2014 (the kumquat, the pictures by the doors), 21/2/2015 (the table)"""
    at = k.at; setoftheeast(k, 'matred', (), ((.0, 'damask', 5),), table15); television(k, .37, L, .28)
    with at(.352, .5145, 7.080, ry=-7): redbox(k)
    with at(1.22, 0, 6.90): panelstool(k)
    with at(-.22, .672, L - .32): bigvase(k)
    with at(1.28, 0, 7.66): tallstand(k)
    with at(-.545, 0, 3.435, ry=4): pouffe(k, .42, .40)
    for x, z, a in ((1.035, 1.25, 12), (.885, 1.77, -20), (-.42, 2.467, 28)):
        with at(x, 0, z, ry=a): plasticstool(k, '3a6ed0', top='e4e0d0')
    with at(1.15, 0, 3.36, ry=3): panelstool(k)
    with at(1.15, .44, 3.36): kumquat14(k)
    for i, z in enumerate((1.025, 1.500)):
        with onwest(k, z, 1.655): k.box(-.200, 0, 0, .200, .770, .022, 'gl#1d1413', r=.004, skip='z'); pq(k, -.170, .030, .170, .740, .0225, 'tall14_%d' % i, 40)
    with at(.048, 2.43, .14, rx=6): k.box(-.405, 0, -.012, .405, .405, .010, 'gl#23282a', r=.004); pq(k, -.385, .020, .385, .385, .0105, 'board14', 40); [wire(k, [(x, .40, 0), (x * .9, .50, -.04)], '6a6a6a', .0014) for x in (-.30, .30)]
    with at(-.965, 0, 1.90, ry=90): motorbike(k, '#1c5c8c', 'wave')
    with onwest(k, L - .17, 1.62): tealbox(k)
