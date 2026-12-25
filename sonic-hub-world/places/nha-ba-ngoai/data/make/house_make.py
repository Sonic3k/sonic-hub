"""phố Cầu Gỗ, the house behind the shop: a passage beside the shop, a yard open to the sky, the long room, the stair hall, the kitchen, the rooms upstairs.
Metres; x east, y up, z away from the street; 0, 0, 0: the middle of the long room's front wall, inside, on the floor (its -z is 5° east of north).
What the photographs give: the long room is 3.36 m wide and 8.2 m deep, 3.12 m to its beams, the opening at its back 0.92 m, the front doors 2.53 m wide and 2.1 m high under a row of lights
(solved from two of them with their lenses); the passage, the yard, the kitchen and the upper floor are drawn from pictures that show pieces of them, their sizes guessed.
A phase: a1995 b1999 c2004 d2008 e2010 f2013 g2018. What stands in the rooms, piece by piece: house_things.py; the pictures they wear: pics.py, pics_more.py, garden_wall.py."""
import sys, os; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from house_things import *; from house_terrace import terrace, roofs; from house_upstairs import upstairs, balcony
_floor = floor
def floor(k, r, mat, y=0, holes=(), lm=64, **o): _floor(k, r, mat, y, holes, lm, **o)          # (what stands on it throws its shade there: written down finer than the walls)
W, L, H, BE = 1.68, 8.2, 3.32, 3.12; T = .2; PH = ['a1995', 'b1999', 'c2004', 'd2008', 'e2010', 'f2013', 'g2018']
YARD = (-1.9, -3.1, 1.9, -.2); PASS = (-1.9, -9.6, -.82, -3.1); HALL = (-1.68, 8.4, 1.68, 10.3); KIT = (-1.68, 10.5, 1.68, 14.2); UP = 3.45; UH = 6.3; SKY = 8.6
TP, TH = 6.47, 9.12; GRAN = (-1.68, 10.5, 1.68, 15.5); LITTLE = (-1.68, 5.05, 1.68, 8.2)          # the top floor and its ceiling; the grandmother's room (longer than the kitchen it lies on); the small bedroom of the top floor
DB, WB = (-1.43, -.37, UP + .06, UP + 2.42), (.12, 1.21, UP + 1.03, UP + 2.50); WG = (-.85, .35, UP + 1.05, UP + 2.45); WN = (-.62, .62, TP + .95, TP + 2.12)         # the door to the balcony and the window beside it; the grandmother's window; the small bedroom's
DG, DL = (-1.12, -.32, UP, UP + 2.28), (-1.04, -.26, UP, UP + 2.10); DN = (-1.04, -.26, TP, TP + 2.05)                                                              # from the stair: to the grandmother's room, to the long bedroom, to the small one
DR = (-1.10, 1.43, 0, 2.63); LEAF = 2.10; OPEN = (-1.49, -.57, 0, 3.12); VENT = (.12, .95, 2.53, 3.10); PIL = (3.65, 4.05, .16); GARDEN = (4.23, 7.90, .50, 2.94)
wood = lambda m, c, r=.24: dict(map=m, color=c, tile=[1.2, .6], rough=r)
M.update(plants.MATS)
M.update({'pt': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), 'lime': dict(map='limewash', nmap='paint_n', color='#ffffff', tile=[2.6, 2.6], rough=.9, nk=.3), 'cast': dict(map='roughcast', nmap='roughcast_n', color='#ffffff', tile=[1.7, 1.7], rough=.95, nk=1.), 'stonefl': dict(map='stonefloor', color='#ffffff', tile=[1.2, 1.2], rough=.30), 'cream40': dict(map='creamtile40', color='#ffffff', tile=[1.2, 1.2], rough=.15),
 'whitew': dict(map='whitewall', color='#ffffff', tile=[1.2, 1.2], rough=.14), 'bigtile': dict(map='bigtile', color='#ffffff', tile=[1.2, .9], rough=.12), 'figg': dict(map='fig_green', color='#ffffff', tile=[.4, .4], rough=.30), 'figb': dict(map='fig_brown', color='#ffffff', tile=[.4, .4], rough=.30), 'garden': pic('garden', .34), 'mould': pic('mould', .95), 'lace': pic('lace', .7), 'doily': cut('doily', r=.9), 'seatrun': pic('seatrun', .97), 'patch': pic('patch', .95), 'bedcloth': dict(map='bedcloth', color='#ffffff', tile=[1.3, 1.3], rough=.95), 'greenfl': dict(M['greenfl'], tile=[.9, .9]) if 'greenfl' in M else dict(color='#8fa08a', rough=.95), 'pearl': dict(map='pearl', color='#ffffff', tile=[.50, .50], rough=.07),
 'doorscroll': cut('doorscroll'), 'transom': cut('transom'), 'baluster_a': cut('baluster_a'), 'baluster_b': cut('baluster_b'), 'grille': cut('grille'), 'grilledark': cut('grille', '#2f2a28'), 'heartdark': cut('doorscroll', '#2a2624'), 'ventiron': cut('ventiron', '#4a4440'), 'fret': cut('fret', '#6a4a42', .3), 'altarfret': cut('altarfret', '#4a322e', .26), 'keyfrieze': cut('keyfrieze', '#4a322e', .26), 'bracket': cut('bracket', '#4a322e', .26), 'flaking': dict(cut('flaking', r=.95), two=False), 'collage': pic('collage', .2), 'pairframe': pic('pairframe', .2), 'rockart': pic('rockart', .3), 'sketch': pic('sketch', .3), 'yardcement': dict(map='yardcement', color='#ffffff', nmap='concrete_n', tile=[2., 2.], rough=.88, nk=.4), 'yardtile': dict(map='yardtile', color='#ffffff', tile=[1., 1.], rough=.42), 'river': pic('river', .25),
 **{n: pic(n, .4) for n in ('lotus', 'bonsai', 'bankcal', 'officecal', 'tetcard')}, **{f'stitch_{i}': pic(f'stitch_{i}', .35) for i in range(4)},
 'win98': dict(map='win98', color='#000000', emap='win98', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.15), 'dvd': dict(map='dvd', color='#000000', emap='dvd', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.12),
 'doorw': wood('redwood', '#8a736a', .30), 'sofaw': wood('sofa', '#6f5f5c', .22), 'blackw': wood('sofa', '#433937', .20), 'darkw': wood('sofa', '#4c3f3c', .28), 'brownw': wood('mahogany', '#ffffff', .30), 'redbox': wood('redwood', '#d8b0a0', .28), 'pinew': wood('pine', '#ffc886', .34), 'birch': wood('pine', '#e4d2c2', .35),
 'navy': dict(map='sofacloth', color='#ffffff', nmap='weave_n', tile=[.6, .6], rough=.95, nk=.5), 'sofaback': dict(map='sofaback', color='#ffffff', nmap='weave_n', tile=[1, 1], clamp=True, rough=.95), 'terry': dict(map='terry', color='#ffffff', tile=[.12, .12], rough=1.), 'silk': dict(color='#ffffff', rough=.42, two=True), 'tinsel': dict(color='#ffffff', rough=.16, metal=.8, two=True), 'cello': dict(color='#f2f4f6', rough=.06, opacity=.16, two=True, gflag=2, shine=1), 'bag': dict(color='#e6e9ea', rough=.35, opacity=.62, two=True, shade=True, thin=.6),
 'lichen': dict(map='lichen', color='#ffffff', tile=[.24, .24], rough=.95), 'crackle': dict(map='crackle', color='#ffffff', tile=[.46, .23], rough=.18), 'bluewhite': dict(map='bluewhite', color='#ffffff', tile=[.62, .31], rough=.12), 'onyx': dict(map='onyx', color='#ffffff', tile=[1., 1.], rough=.08), 'speckled': dict(map='speckled', color='#ffffff', tile=[.5, .5], rough=.16), 'pumice': dict(map='pumice', color='#ffffff', tile=[.30, .30], rough=.98), 'pond': dict(color='#20281f', rough=.05),
 'frost': dict(color='#dfe8e6', rough=.35, opacity=.72, two=True, shade=True, thin=.62), 'dull': dict(map='concrete', nmap='concrete_n', color='#c9c4ba', tile=[1.6, 1.6], rough=.95, nk=.7), 'weave': dict(map='cloth', color='#ffffff', tile=[.12, .12], rough=.95), 'glassjar': dict(color='#dfe8ea', rough=.05, opacity=.22, two=True, gflag=2, shine=1)})
FRONT = 6.98; ROOFLIGHT = (.25, 8.75, 1.45, 9.95); DT = (-1.15, -.35, TP, TP + 2.05)                       # the light over the stair; the door from its top to the garden
PAINT = dict(a1995='pt#efe4c8', b1999='pt#efe4c8', c2004='pt#eae2c8', d2008='pt#e4dfca', e2010='pt#e6ecbe', f2013='pt#f1f1ec', g2018='pt#edede6')
new = lambda p: p >= 'f'; stair = lambda p: p >= 'e'
PLASTER = 'pt#f1efe6'
# ── the long room ──
def the_shell(k, p):
    wall = PAINT[p]; fl = 'cream40' if new(p) else 'stonefl'; z0, z1, d = PIL; gone = p in ('c2004', 'd2008')
    floor(k, (-W, 0, W, L), fl); [ceil(k, (-W + .215, a + .215, W - .215, b - .215), 'pt#f1efe6', H, lm=24) for a, b in ((0, z0 + .04), (z1 - .04, L - .22))]      # (as far as it shows between the cornices)
    top = H - .19; face(k, 'S', 0, -W, W, wall, [DR], y1=top); reveal(k, 'x', -.2, 0, DR, wall)
    for s, x, side in ((-1, -W, 'E'), (1, W, 'W')):
        face(k, side, x, 0, z0, wall, y1=top); face(k, side, x, z1, L, wall, y1=top); face(k, side, x - s * d, z0, z1, wall, y1=top, lm=30); face(k, 'N', z0, *sorted((x - s * d, x)), wall, y1=top, lm=30); face(k, 'S', z1, *sorted((x - s * d, x)), wall, y1=top, lm=30); k.solid(*[tuple(q) for q in ((min(x, x - s * d), 0, z0), (max(x, x - s * d), H, z1))])
    for a, b in ((z0 + .04, z1 - .04), (L - .22, L)): k.box(-W, BE, a, W, H, b, PLASTER, skip='xXY')
    k.box(-W - .2, H + .004, -.16, W + .2, UP - .004, L + T - .04, 'dull', lm=2)                    # the slab itself (nothing shines through it)
    cornice(k, -W, 0, W, z0 + .04, H); cornice(k, -W, z1 - .04, W, L - .22, H)
    if stair(p): stepped(k, wall); face(k, 'N', L, -W, OPEN[0], wall, y1=BE); face(k, 'S', L + T, -W, OPEN[0], wall, y1=BE); face(k, 'E', OPEN[0], L, L + T, wall, y1=BE); k.box(-W, BE, L, W, H + .002, L + T, wall, skip='xXzY', lm=30)
    else: face(k, 'N', L, -W, W, wall, [OPEN, VENT], y1=BE); reveal(k, 'x', L, L + T, OPEN, wall); reveal(k, 'x', L, L + T, VENT, wall); vent(k); k.solid((OPEN[1], 0, L), (W, H, L + T))
    k.solid((-W, 0, L), (OPEN[0], H, L + T))
    if new(p):                                                                            # the skirting of 2010: grey-brown tile
        g = 'gl#8f8778'; h = .115
        for q in ((-W, 0, DR[0] - .04, .010), (DR[1] + .04, 0, W, .010)): k.box(q[0], 0, q[1], q[2], h, q[3], g, skip='yz', lm=30)
        for s in (-1, 1): x = s * W; [k.box(x, 0, a, x - s * .010, h, b, g, skip='y', lm=30) for a, b in ((0, z0), (z1, L))]; k.box(x - s * d, 0, z0 - .010, x - s * (d + .010), h, z1 + .010, g, skip='y', lm=30); k.box(x, 0, z0 - .010, x - s * d, h, z0, g, skip='y', lm=0); k.box(x, 0, z1, x - s * d, h, z1 + .010, g, skip='y', lm=0)
        k.box(OPEN[1], 0, L - .010, W, h, L, g, skip='y', lm=30)
        k.quad((W - .004, .115, .62), (W - .004, .115, 2.7), (W - .004, .90, 2.7), (W - .004, .90, .62), 'flaking', [[0, .06], [.9, .06], [.9, .85], [0, .85]], 30)      # where the damp lifted the paint again, under the mirror
        k.quad((DR[1] + .04, .115, .004), (W, .115, .004), (W, 1.3, .004), (DR[1] + .04, 1.3, .004), 'flaking', [[.2, .06], [.32, .06], [.32, .9], [.2, .9]], 30)
    if 'b' <= p < 'e':                                                                    # the garden, from the pilaster to the corner, until the works of 2009
        a, b, y0, y1 = GARDEN; x = W - .012; k.quad((x, y0, a), (x, y0, b), (x, y1, b), (x, y1, a), 'garden', [[0, 0], [1, 0], [1, 1], [0, 1]], 40); fr = 'mt#6a6458' if gone else 'mt#cfcab8'
        for q in ((y0 - .016, y0 + .002, a - .012, b + .012), (y1 - .002, y1 + .016, a - .012, b + .012), (y0, y1, a - .014, a + .002), (y0, y1, b - .002, b + .014)): k.box(W - .020, q[0], q[2], W, q[1], q[3], fr, lm=0)
        if gone:
            k.quad((W - .004, 0, z1), (W - .004, 0, L), (W - .004, y0 - .01, L), (W - .004, y0 - .01, z1), 'mould', [[0, 0], [1, 0], [1, 1], [0, 1]], 40)
            k.quad((W - .002, .5, L - .004), (W - .62, .5, L - .004), (W - .62, 2.9, L - .004), (W - .002, 2.9, L - .004), 'flaking', [[.40, .30], [.66, .30], [.66, .92], [.40, .92]], 30)
            k.cyl((W - .025, 0, L - .025), (W - .025, BE, L - .025), .012, 'pl#dcdccc', n=8); k.box(W - .05, 1.92, L - .055, W - .004, 1.96, L - .004, 'rust', lm=0)
    frontdoors(k, DR, LEAF)
    # what is electric on the walls
    with west(k, -W, 7.92): conduit(k, 1.62, BE); 
    with west(k, -W, 1.05): conduit(k, 1.92, BE - .02, sock=False)
    if stair(p):
        with east(k, W, 7.30): conduit(k, .96, BE)
        k.tube([tuple(q) for q in cr([(W - .02, .93, 7.30), (W - .10, .84, 7.50), (W - .22, .62, 7.72), (W - .34, .56, 7.80)], 4)], .003, 'black', n=5)
    else:
        with east(k, W, .62): conduit(k, 1.50, BE)
def vent(k):
    a0, a1, y0, y1 = VENT; [k.box(x - .008, y0, L + .055, x + .008, y1, L + .061, 'rust', lm=0) for x in np.linspace(a0 + .065, a1 - .065, 7)]; [k.box(a0, y, L + .050, a1, y + .016, L + .056, 'rust', lm=0) for y in (y0 + .27, y1 - .03)]
def stepped(k, wall):
    """since the end of 2009: the wall under the stair cut down to three steps"""
    e = OPEN[1]; X = [e, e + .73, e + 1.46, W]; Y = [1.23, 1.65, 2.07]
    for i in range(3):
        x0, x1, y = X[i], X[i + 1], Y[i]; face(k, 'N', L, x0, x1, wall, y1=y); face(k, 'S', L + .12, x0, x1, wall, y1=y); k.box(x0, y - .001, L, x1, y, L + .12, wall, skip='y'); face(k, 'W', x0, L, L + .12, wall, y0=0 if not i else Y[i - 1], y1=y)
    k.solid((e, 0, L), (W, 2.1, L + .12))
def furnish(k, p):
    """the long room as the photographs of the time have it"""
    XW, XE = -W, W; at = k.at
    with east(k, XE, 1.82, .90): mirror(k)                                                 # it hung there all the years
    if p not in ('f2013', 'g2018'):
        with at(1.36, 0, 2.62): roundstand(k)
    with at(1.36, .74, 2.62):
        if p == 'a1995': narcissus(k)
        elif p == 'b1999': bigvase(k, 'mums', 'white')
        elif p == 'c2004': k.lathe([(.15, 0), (.15, .003), (.001, .0032)], 'pa#e8e4d6', 24); bigvase(k, 'glad')
        elif p == 'd2008': k.lathe([(.16, 0), (.16, .003), (.001, .0032)], 'pa#e9e7dc', 24); bigvase(k, 'tulips')
        elif p == 'e2010': bigvase(k)
    if p == 'd2008':
        with at(1.24, .742, 2.44, ry=-62, rx=-10): k.box(-.105, 0, 0, .105, .15, .003, 'pa#e2606a', lm=0); pq(k, -.105, 0, .105, .15, .0035, 'tetcard', 40)
    for z, on in ((2.55, 'tube'), (6.55, 'tubeb')):
        with west(k, XW, z, BE - .27): tubelamp(k, 1.23, on=on)
    if p < 'e':
        with west(k, XW, .46, 1.60): intercom(k)
    else:
        with west(k, XW, 4.42, 1.66): tealbox(k)
        with west(k, XW, .46, 1.60): intercom(k)
    if p >= 'c':
        for z, n in ((1.88, 'quat1'), (5.62, 'quat2')):
            with at(0, H, z): fan(k, n)
    if p in ('a1995', 'b1999'):
        # the big sofa runs round the corner by the doors; the low table, a stool, a stand with a plant behind it
        with west(k, XW + .47, 1.86): clothsofa(k, 3, (1, 0))
        with at(XW + .47, 0, .52): sofacorner(k)
        with north(k, -.17, .52): clothsofa(k, 2, (0, 1))
        with at(-.30, 0, 1.98, ry=90): (blacktable(k) if p == 'a1995' else pearltable(k))
        with at(-.30, .47 if p == 'a1995' else .46, 1.98, ry=90): teaset(k, '1995' if p == 'a1995' else '1998')
        with at(.40, 0, 1.70): pouffe(k, .44, .40)
        with west(k, XW, 3.06, 1.62): (hungsheet(k, .34, .62, 'bonsai') if p == 'a1995' else framed(k, .86, .56, 'river', 'gl#8a6a34', .045))
        x_, z_ = (.35, 5.75) if p == 'a1995' else (.15, 6.42)                              # (in 1999 further back: one has to get past the computer's chair)
        with at(x_, 0, z_, ry=90): foldtable(k, 1.80)
        with at(x_, .745, z_, ry=90): feast(k, 1.8, .72, [(-.58, .02, 'nem'), (-.20, -.05, 'gio'), (.18, .06, 'mix'), (.55, -.03, 'chicken'), (-.38, .16, 'greens', .08), (.36, -.18, 'cha', .09), (0, .20, 'bun', .10)], [(-.62, .26, 0), (-.10, .28, 0), (.42, .27, 0), (-.58, -.26, 180), (-.06, -.28, 180), (.50, -.27, 180)], [(.75, .10, '5a3a14', 'c9a23a', 'e6dcc0')] if p == 'a1995' else [(.75, .10), (.73, -.02, 'c9661a', 'e0761c', 'e8a03a')], [(-.30, .30, 'c98a2a'), (.18, .30, 'c98a2a'), (.22, -.30, 'c98a2a'), (-.32, -.30, 'c98a2a')])
        for x, z, a in ((-.40, 5.3, 90), (-.40, 6.1, 90), (.94, 5.3, -90), (.94, 6.1, -90), (.35, 4.62, 0), (.35, 6.92, 180)) if p == 'a1995' else ((-.60, 6.12, 90), (-.60, 6.80, 90), (.78, 6.05, -90), (.78, 6.75, -90), (.30, 5.30, 0)):
            with at(x, 0, z, ry=a + 4 * math.sin(z * 9)): foldchair(k, '4a1a20' if p == 'a1995' else '1c1c1e')
    if p == 'a1995':
        with south(k, 1.04, L - .01): oldcabinet(k)
        with at(.30, 2.78, L - .16): balloons(k, [(-.07, 0, 0, 'c9a23a'), (.12, .03, .02, 'c4303a')])
        with at(-1.34, 0, 3.32): kumquat(k, tinsel=True)
    if p == 'b1999':
        with south(k, .60, L - .01): blackcabinet(k)
        with south(k, .60, L - .01, 1.42):                                                   # as they had it for the feasts: presents, the five fruits, larkspur, two bottles
            with at(-.72, 0, .22): giftbasket(k)
            with at(-.14, 0, .24): fiveplate(k)
            with at(.30, 0, .22): vase(k, .21, .062, 'e4d2b0'); larkspurs(k)
            with at(.76, 0, .22): winestand(k)
        with at(1.26, 0, 4.98, ry=-87): motorbike(k, '#15172a', 'wave', basket=True)
        with at(-1.36, 0, 3.30): peachbranch(k, 1.6, 2, 300)
        with west(k, XW, 4.92): k.box(-.52, .70, .02, .52, .735, .58, 'pl#e6e3d8', r=.006); [k.box(x, 0, .04, x + .03, .70, .56, 'pl#dedbd0', r=.004) for x in (-.51, .48)]; k.box(-.48, .3, .05, .48, .66, .07, 'pl#dedbd0'); k.box(-.44, .600, .16, .30, .618, .56, 'pl#d2cfc4', r=.003, lm=0); k.solid((-.52, 0, 0), (.52, .74, .58))
        with west(k, XW + .34, 4.92, .735): monitor(k)
        with west(k, XW + .36, 4.84, .618): keyboard(k)
        with west(k, XW + .47, 4.56, .735): mouse(k)
        with west(k, XW + .30, 5.24, .0): tower(k)
        with west(k, XW + .22, 4.54, .735): k.box(-.05, 0, -.05, .05, .17, .05, 'pl#d8d2bf', r=.008); k.cyl((0, .10, .05), (0, .10, .052), .030, 'pl#8a8678', n=14)
        with west(k, XW + .20, 5.32, .735): k.box(-.05, 0, -.05, .05, .17, .05, 'pl#d8d2bf', r=.008); k.cyl((0, .10, .05), (0, .10, .052), .030, 'pl#8a8678', n=14)
        with west(k, XW + .44, 5.30, .735): [k.box(-.065 + .004 * i, .011 * i, -.06, .065 + .004 * i, .011 * i + .010, .06, 'pl#' + c, lm=0) for i, c in enumerate(('d8dce0', '3a4a6a', 'c9ccd0', 'e0dcc8'))]
        with at(-.70, 0, 4.92, ry=-90): foldchair(k, '5a1a22')
    if p == 'c2004':
        # the front half an office: a white table by the way in, a machine at the wall with a black steel case beside it
        with south(k, .30, L - .004, 1.62): hungsheet(k, .36, .50, 'bankcal', .16)
        with at(-1.16, 0, 1.42, ry=90): desk(k, 1.30, .62)
        with at(-1.24, .74, 1.42, ry=90): monitor(k, '1f2124', 'screenoff')
        with at(-1.00, .74, 1.38, ry=90): keyboard(k, '26272a', '3a3b3e')
        with at(-.98, .74, 1.02, ry=90): mouse(k, '26272a')
        with at(-1.24, .74, .93, ry=80): papers(k, .21, .29, .06, 6, 3)
        with at(-1.24, .74, 1.90, ry=95): k.box(-.17, 0, -.15, .17, .13, .15, 'pl#dfe0dc', r=.012); k.box(-.14, .13, -.02, .14, .16, .12, 'pl#cfd0cc', r=.008); papers(k, .20, .02, .15, 2, 6)
        with at(-.38, 0, 1.44, ry=-90): officechair(k)
        with at(-.42, 0, 2.70, ry=2): whitetable(k, 1.24, .62)
        with at(-.42, .735, 2.70): ontable04(k)
        with at(-1.30, 0, 3.32, ry=90): steelcase(k)
        with at(-1.28, 0, 4.42, ry=62): tower(k, 'b4b6b4', True)
        with at(-.86, 0, 3.42, ry=-70): tower(k, 'c8c4b4', True)
        for x, z, a in ((.42, 5.7, 172), (-.32, 5.72, 186), (-.9, 6.6, 95)):
            with at(x, 0, z, ry=a): foldchair(k, '1c1c1e')
        with east(k, XE - .16, 3.52, .0): broom(k)
        with at(1.30, 0, 6.3, ry=88): rolledmats(k)
    if p == 'd2008':
        with south(k, .30, L - .004, 1.60): hungsheet(k, .36, .50, 'bankcal', .16)
        with west(k, XW + .42, 2.28): bench(k, 1.95, 3, cush=((-.66, 'patch', 8), (.70, 'patch', -10)))
        with at(-.74, 0, 3.32, ry=180): armchair(k, cush=((.0, 'patch', 4),))
        with at(-.70, 0, .74, ry=0): armchair(k, cush=((.02, 'cl#3a1216', -6),))
        with at(-.62, 0, 2.02, ry=90): teatable(k)
        with at(-.62, .512, 2.02, ry=90): teaset(k, 'tet')
        with at(-.62, .175, 2.02, ry=90): papers(k, .30, .40, .02, 4, 8); k.box(.20, 0, -.10, .42, .06, .12, 'pa#c9b48a', r=.004)
        with at(.30, 0, 2.02): pouffe(k, .42, .40)
        with west(k, XW + .22, 3.90): counter(k); ontop(k)
        with west(k, XW, 2.28, 1.98): stitches(k)
        with at(1.24, 0, 6.05, ry=93): motorbike(k, '#1c5c8c', 'wave')
        with at(-1.46, 2.72, 4.35): balloons(k, [(-.06, 0, 0, 'c4202a'), (.10, .05, .06, 'e88ab0'), (.03, -.16, .08, 'd9621c')])
        with east(k, XE - .16, 3.52, .0): broom(k)
        with at(1.36, 0, 4.72, ry=86): rolledmats(k)
        with at(1.30, 0, 1.66, ry=-84): bistro(k)
    if p >= 'e':
        # since the works: at New Year 2010 and in 2013 the bench ran along the other wall past the pilaster; at New Year 2012 and 2014 it stood across the room, its back to the doors
        across = p == 'f2013'
        with (at(.62, 0, 4.16) if across else east(k, XE - .40, 5.30)): bench(k, 1.95, 3, cush=((-.70, 'patch', 8),) if p == 'e2010' else ((-.72, 'cl#c9ae6a', 7),) if across else ((-.70, 'patch', 8), (.72, 'cl#7a1f3a', -8)))
        tx, tz, ta = (.34, 5.20, 0) if across else (.42, 5.30, 90)
        if across:
            with east(k, XE - .40, 5.52): armchair(k, cush=((.0, 'cl#6a1c40', 5),))
            with east(k, XE - .40, 6.40): armchair(k)
        else:
            with at(.52, 0, 3.98, ry=0): armchair(k, cush=() if p == 'e2010' else ((.0, 'cl#6a1c40', 5),))
            if p == 'e2010':
                with at(-.46, 0, 5.35, ry=90): armchair(k)
        with at(tx, 0, tz, ry=ta): teatable(k)
        with at(tx, .512, tz, ry=ta): (sweets2010(k) if p == 'e2010' else teaset(k, 'tet' if across else ''))
        with at(tx, .175, tz, ry=ta): papers(k, .30, .40, .02, 4, 8); k.box(.22, 0, -.09, .40, .08, .05, 'pa#d9dce0', r=.01)
        if p == 'g2018':
            with at(.40, 0, 6.72): roundtable(k)
        deep = p != 'g2018'                                                                 # (the old set needs half a metre behind its glass)
        with south(k, .52, L - (.06 if deep else .02)): tvcabinet(k)
        with south(k, .52, L - (.30 if deep else .26), .52): tvshelf(k)
        with at(.52, .618, L - (.46 if deep else .25), ry=180): (tubetv(k) if deep else tvset(k, .92, .54))
        if p == 'e2010':
            with at(-.13, .52, L - .24): bigvase(k)
            with at(1.18, .52, L - .20): winebottle(k, '15241a', 'e6e2cc')
            with at(1.27, .52, L - .28): winebottle(k, '2a0f14', 'c9b48a', '2a2a2c')
            with at(1.02, .52, L - .30): k.lathe([(.022, 0), (.026, .008), (.042, .045), (.045, .055), (.041, .055), (.02, .012)], 'bluewhite', 18)
        if p == 'f2013':                                                                    # the flowers of 16/2/2013: lilies on the stand, silk roses in a violet globe, a sheaf of red ones
            with at(1.36, 0, 7.40): roundstand(k, .66, .19)
            with at(1.36, .66, 7.40): k.lathe([(.045, 0), (.050, .01), (.062, .10), (.055, .20), (.040, .25), (.048, .27), (.040, .26), (.001, .25)], 'gl#3a1020', 26); lilies(k, 15, .42, .24)
            with at(.58, 1.178, L - .47): k.lathe([(.040, 0), (.052, .006), (.095, .045), (.108, .090), (.098, .135), (.062, .165), (.055, .172), (.050, .165), (.001, .16)], 'gl#4a1a9a', 28); roses(k, 17, .24, .17, .16, ('e6b49a', 'd98a6a', 'ecc8b0', 'c8522e'), 9, r=.024)
            with at(-.13, .52, L - .24): k.lathe([(.055, 0), (.075, .02), (.085, .10), (.070, .19), (.085, .22), (.075, .21), (.001, .20)], 'gl#eef0ee', 26); roses(k, 26, .46, .27, .20, ('b01424', '9a0f1c', 'c02030'), 8, '#4f7a4a', .036)
        if p == 'g2018':
            with at(-.13, .52, L - .24): bigvase(k, 'none', 'white'); roses(k, 9, .24, .13, .34, ('e8a0b0', 'f0d0c8', 'd9607a'), 6, r=.028)
        with at(-1.20, 0, 1.18, ry=90): motorbike(k, '#1c5c8c', 'wave')
        with at(-1.40, 0, 2.62): pouffe(k, .44, .40)
        if p == 'f2013':
            with at(1.30, 0, .92): wildpeach(k)
            with at(1.20, 2.90, 3.36): balloons(k, [(-.05, 0, 0, 'd9782a'), (.13, .05, .02, 'c4c8d0'), (-.20, .04, .05, 'd48ab8'), (.02, -.17, .06, 'd9782a'), (.10, .20, -.04, 'c4c8d0'), (-.12, .19, .03, 'd98ac0')])
            for x, z, a in ((.10, 2.36, 10), (-.34, 2.08, 28), (.12, 1.86, -8)):
                with at(x, 0, z, ry=a): plasticstool(k, '2f62c4', top='e4e0d0')
        if p == 'g2018':
            with at(1.28, 0, 2.86): kumquat(k)
            with at(-1.42, 0, 6.72): plasticstool(k, 'b8242a')
def larkspurs(k):
    g = rng(15)
    for i in range(13):
        a = i * 2.4; b = g.uniform(.05, .20); h = g.uniform(.26, .52); f = lambda t: np.array([math.cos(a) * b * t ** 1.4, .16 + h * t, math.sin(a) * b * t ** 1.4]); k.tube([tuple(f(t)) for t in (0, .5, 1.)], .0026, 'mt#4f7a44', n=4)
        for j in range(12): t = .34 + j * .058; q = f(t) + g.uniform(-.011, .011, 3); k.ball(*q, .0125 * (1.25 - t * .7), 'mt#' + ('4a4a9a', '5f58ae', '6a4a9a', '3f3f86')[int(g.integers(4))], 6, 4)
    P, N = plants.blob(g, 34, (0, .30, 0), (.12, .10, .12), .5); plants.cards(k, P, N, .15, 'fine', g, '#6f9a6a')
def stitches(k):
    """four small pictures in cross stitch, black frames, red mounts, in a row over the bench (2009)"""
    for i in range(4): x = (i - 1.5) * .40; k.box(x - .150, 0, 0, x + .150, .405, .022, 'gl#1c1212', r=.005, skip='z'); k.box(x - .130, .020, .021, x + .130, .385, .0225, 'gl#b01c1c', lm=0); k.box(x - .100, .046, .0224, x + .100, .359, .0232, 'mt#c9a24a', lm=0); pq(k, x - .096, .050, x + .096, .355, .0236, 'stitch_%d' % i, 40)
def desk(k, w, d):
    k.box(-w / 2, .71, -d / 2, w / 2, .74, d / 2, 'pl#eceae2', r=.005); [k.box(u, 0, -d / 2 + .02, u + .022, .71, d / 2 - .02, 'pl#e2dfd6', r=.003) for u in (-w / 2 + .01, w / 2 - .032)]; k.box(-w / 2 + .03, .28, -d / 2 + .03, w / 2 - .03, .66, -d / 2 + .045, 'pl#e2dfd6'); k.box(w / 2 - .42, .1, -d / 2 + .05, w / 2 - .034, .69, d / 2 - .04, 'pl#e2dfd6', r=.004); [(k.box(w / 2 - .41, .115 + j * .19, d / 2 - .04, w / 2 - .044, .295 + j * .19, d / 2 - .030, 'pl#efece4', r=.003, lm=0), k.box(w / 2 - .27, .245 + j * .19, d / 2 - .030, w / 2 - .18, .257 + j * .19, d / 2 - .018, 'steelm', r=.002, lm=0)) for j in range(3)]; k.solid((-w / 2, 0, -d / 2), (w / 2, .74, d / 2))
def whitetable(k, w, d):
    k.box(-w / 2, .700, -d / 2, w / 2, .735, d / 2, 'pl#f0eee8', r=.006); k.box(-w / 2 + .04, .62, -d / 2 + .04, w / 2 - .04, .70, d / 2 - .04, 'pl#d8d5cc'); [k.box(x - .02, 0, z - .02, x + .02, .62, z + .02, 'me#a9adb0', r=.003) for x in (-w / 2 + .06, w / 2 - .06) for z in (-d / 2 + .06, d / 2 - .06)]; k.solid((-w / 2, 0, -d / 2), (w / 2, .735, d / 2))
def ontable04(k):
    """on the white table: two tins of tea, an orange box, a ball of cord, a sheaf of papers"""
    with k.at(-.44, 0, .02): k.lathe([(.001, 0), (.058, 0), (.060, .005), (.060, .115), (.056, .122), (.001, .124)], 'gl#4a7a2e', 26); k.lathe([(.0604, .030), (.0608, .034), (.0608, .085), (.0604, .088)], 'gl#c9b45a', 26)
    with k.at(-.28, 0, .06, ry=24): k.box(-.06, 0, -.05, .06, .16, .05, 'pa#dd6a1e', r=.003); k.box(-.045, .16, -.04, .045, .20, .03, 'pa#eceae2', r=.002)
    g = rng(4); [k.tube([(-.12 + .06 * math.cos(a), .03 + .02 * i % .05, .05 + .05 * math.sin(a)), (-.12 + .06 * math.cos(a + 1.6), .045, .05 + .05 * math.sin(a + 1.6)), (-.12 + .05 * math.cos(a + 3), .02, .05 + .05 * math.sin(a + 3))], .009, 'mt#d9c4a8', n=5) for i, a in enumerate(g.uniform(0, 6, 9))]
    with k.at(.26, 0, .02, ry=-8): papers(k, .21, .29, .03, 6, 11)
    with k.at(.06, 0, -.14, ry=12): k.box(-.10, 0, -.07, .10, .03, .07, 'pl#2a2c30', r=.006); [k.box(-.08 + i * .027, .03, -.04 + j * .025, -.062 + i * .027, .034, -.024 + j * .025, 'pl#d9d6cc', lm=0) for i in range(6) for j in range(4)]
def steelcase(k):
    """the black steel case with bright edges, a tube screen on it, gilt animals, a white telephone"""
    k.box(-.40, .02, -.24, .40, .72, .24, 'pl#17181b', r=.004); [k.box(x - .012, .0, .236, x + .012, .735, .252, 'me#b4b8ba', r=.004) for x in (-.40, .40)]; k.box(-.41, .72, -.25, .41, .745, .26, 'pl#1f2024', r=.005); [k.box(-.30, .62 - i * .016, .2405, .30, .626 - i * .016, .2415, 'pl#0c0d0f', lm=0) for i in range(6)]
    with k.at(.10, .745, -.03, ry=-18): monitor(k, 'd4d4cc', 'screenoff')
    with k.at(-.25, .745, .10): [k.ball(x, .030, z, r, 'mt#c9a23a', 9, 6, .8) for x, z, r in ((0, 0, .035), (.040, .01, .018), (-.02, .03, .012), (-.02, -.03, .012))]; k.ball(.055, .052, .012, .014, 'mt#c9a23a', 8, 6)
    with k.at(-.31, .745, -.06): k.ball(0, .026, 0, .026, 'mt#c9a23a', 9, 6, 1.1); k.ball(.02, .060, 0, .014, 'mt#c9a23a', 8, 6)
    with k.at(.33, .745, .13, ry=-16): k.box(-.09, 0, -.10, .09, .045, .10, 'pl#dfe3e4', r=.012); k.box(-.08, .045, -.09, -.03, .075, .09, 'pl#eceeee', r=.012); [k.box(.0 + i * .025, .045, -.04 + j * .026, .018 + i * .025, .049, -.022 + j * .026, 'pl#8a9298', lm=0) for i in range(3) for j in range(4)]
    k.solid((-.42, 0, -.25), (.42, .9, .26))
def officechair(k, c='2a3a5a'):
    k.box(-.23, .43, -.21, .23, .49, .22, 'cl#' + c, r=.03); k.box(-.20, .60, -.25, .20, .96, -.20, 'cl#' + c, r=.025); k.cyl((0, .08, 0), (0, .43, 0), .024, 'black', n=10); k.lathe([(.026, .10), (.034, .12), (.034, .26), (.026, .28)], 'black', 12)
    for q in np.arange(5) * 1.257: k.tube([(0, .105, 0), (math.cos(q) * .15, .085, math.sin(q) * .15), (math.cos(q) * .27, .060, math.sin(q) * .27)], [.018, .016, .012], 'black', n=6); k.ball(math.cos(q) * .27, .026, math.sin(q) * .27, .026, 'black', 8, 6)
    k.box(-.02, .44, -.24, .02, .68, -.215, 'black', lm=0); k.solid((-.24, 0, -.24), (.24, .9, .24))
def sweets2010(k):
    """1/1/2010: a red poster rolled out, a tumbler, sweets"""
    k.box(-.30, .001, -.18, .30, .003, .20, 'pa#c22420', lm=0); k.box(-.05, .003, -.13, .22, .0036, .10, 'pa#7ab0c8', lm=0); k.box(-.27, .003, -.10, -.09, .0036, .06, 'pa#d8c49a', lm=0); glasscup(k, .40, .10, 'c9d8dc'); glasscup(k, -.42, -.12, 'c98a2a'); g = rng(3); [k.ball(.38 + g.normal(0, .04), .010, -.12 + g.normal(0, .035), .011, ['gl#d9a83a', 'gl#4a8a3a', 'gl#c8262e'][i % 3], 6, 4, .7) for i in range(12)]
# ── behind it: the stair, the hall, the way to the kitchen ──
RISE, RUN = UP / 18, .235; S0 = -.52; LX = S0 + 7 * RUN; TOP = LX - 6 * RUN; ZM = L + T + .935; RISE2 = (TP - UP) / 17           # a flight is seven steps, four that wind round the post, six; the next storey: six, four, six
def reveal2(k, r, y0, y1, mat): x0, z0, x1, z1 = r; face(k, 'S', z0, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'N', z1, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'E', x0, z0, z1, mat, y0=y0, y1=y1, lm=30); face(k, 'W', x1, z0, z1, mat, y0=y0, y1=y1, lm=30)
KD = (-1.2, -.38, 0, 2.3)                                                                    # the door to the kitchen
def the_stairs(k, p):
    """the well of the stair from the ground to the top floor. The first flight and where the second begins are in the pictures of 2010 and 2013; that the steps wind at the turn follows from the head of the stair, where
    a wardrobe stood beside the way from door to door (2003)"""
    wall = PAINT[p] if stair(p) else 'lime#c9ccc4'; above = 'pt#ede6d2'; x0, z0, x1, z1 = HALL; fl = 'cream40' if new(p) else 'figb'; m = 'speckled#ece6d8'; under = 'pt#dfe0d6' if not new(p) else 'pt#e9ebe6'
    floor(k, (x0, L, x1, z1), fl); dz = KD; vt = (-.14, .74, 2.01, 2.34); hs = [dz, vt] if stair(p) else [dz]
    for c, a, b in ((wall, 0, UP), (above, UP, TH)): face(k, 'E', x0, L if a == 0 else z0, z1, c, y0=a, y1=b); face(k, 'W', x1, L if a == 0 else z0, z1, c, y0=a, y1=b); face(k, 'N', z1, x0, x1, c, hs if a == 0 else [DG, DT], y0=a, y1=b)
    reveal(k, 'x', z1, z1 + T, dz, wall); ceil(k, (x0, z0, x1, z1), 'pt#efece2', TH, [ROOFLIGHT]); r_ = ROOFLIGHT; k.quad((r_[0], TH + .12, r_[1]), (r_[2], TH + .12, r_[1]), (r_[2], TH + .12, r_[3]), (r_[0], TH + .12, r_[3]), 'glass', lm=0); reveal2(k, r_, TH, TH + .12, 'pt#efece2')
    if stair(p): reveal(k, 'x', z1, z1 + T, vt, wall); pq(k, vt[1], vt[2], vt[0], vt[3], z1 + .05, 'ventiron', lm=0); face(k, 'S', z0, x0, x1, wall, y0=H, y1=UP)
    else: face(k, 'S', z0, x0, x1, wall, [OPEN, VENT], y1=UP)
    face(k, 'S', z0, x0, x1, above, [DL, DN], y0=UP, y1=TH)
    zf0, zf1 = z0 - .003, z0 + .90; zb0, zb1 = z0 + .97, z1 + .003                              # the two flights
    def flight(xa, ya, n, d, z0_, z1_, r=RISE):
        """n steps up from (xa, ya) toward d (+1 east, -1 west): treads of speckled stone with a round nose, a smooth slab under them"""
        P = [(xa, ya)]
        for i in range(n): P += [(xa + d * i * RUN, ya + (i + 1) * r), (xa + d * (i + 1) * RUN, ya + (i + 1) * r)]
        P += [(xa + d * n * RUN, ya + n * r - .20)] + ([(xa + d * RUN * .9, 0)] if ya == 0 else [(xa, ya - .20)])
        with k.at(0, 0, z1_, rx=-90): k.extrude(P, 0, z1_ - z0_, under, lm=30, bottom=True)
        for i in range(n): x_ = xa + d * i * RUN; k.box(x_ - d * .022, ya + (i + 1) * r - .032, z0_ - .001, x_ + d * RUN, ya + (i + 1) * r + .002, z1_ + .012, m, r=.010, lm=30); k.box(min(x_, x_ + d * .004), ya + i * r + .002, z0_, max(x_, x_ + d * .004), ya + (i + 1) * r - .032, z1_, 'speckled#d8d0be', skip='yYzZ', lm=30)
    def winding(ya, r):
        """four steps round the post, from the one flight into the other"""
        w = x1 - LX; Q = [[(LX, ZM), (LX, zf0), (x1, zf0), (x1, ZM - w)], [(LX, ZM), (x1, ZM - w), (x1, ZM)], [(LX, ZM), (x1, ZM), (x1, ZM + w)], [(LX, ZM), (x1, ZM + w), (x1, zb1), (LX, zb1)]]
        for i, q in enumerate(Q): y = ya + (i + 1) * r; k.extrude(q, y - r - .17 if i else y - r - .02, y - .032, 'speckled#d8d0be', lm=30, top=False, side='speckled#d8d0be'); k.extrude(q, y - .032, y, m, lm=30); k.extrude(q, y - r - .172, y - r - .17, under, lm=24, top=False, bottom=True)
    flight(S0, 0, 7, 1, zf0, zf1); winding(7 * RISE, RISE); flight(LX, 11 * RISE, 6, -1, zb0, zb1)
    flight(TOP, UP, 6, 1, zf0, zf1, RISE2); winding(UP + 6 * RISE2, RISE2); flight(LX, UP + 10 * RISE2, 6, -1, zb0, zb1, RISE2)
    # the two landings at the head of the flights
    for y, t in ((UP, 'figg'), (TP, 'figb')):
        k.box(x0, y - .13, z0 - T, TOP + .001, y - .004, z1, under, skip='xzZY'); k.box(TOP - .02, y - .205, z0, TOP + .010, y, z1, m, r=.006, lm=30); floor(k, (x0, z0 - T, TOP, z1 + T), t, y, lm=50)
    def rail(a, b, zz):
        """a rail of dark wood on cream iron: two level bars that climb with it, an upright on every tread, lozenge and curls by turns"""
        (xa, ya), (xb, yb) = a, b; n = max(1, int(round(abs(xb - xa) / RUN))); c = 'mt#e6dcc0'
        for i in range(n): u = (i + .5) / n; xc, yc = xa + (xb - xa) * u, ya + (yb - ya) * u; pq(k, xc - .098, yc + .10, xc + .098, yc + .715, zz, 'baluster_b' if i % 2 else 'baluster_a', lm=0)
        for y in (.10, .715): beam(k, (xa, ya + y, zz), (xb, yb + y, zz), .007, .024, c, lm=0)
        q = nrm(np.array([xb - xa, yb - ya, 0])); beam(k, (xa - q[0] * .03, ya + .835 - q[1] * .03, zz), (xb + q[0] * .03, yb + .835 + q[1] * .03, zz), .062, .074, 'doorw', r=.022, lm=0)
    za, zb = zf1 + .022, zb0 - .022; rail((S0 + .05, RISE * .8), (LX, 8 * RISE), zf1 + .035); rail((LX, 11.6 * RISE), (TOP + .02, UP), zb); rail((TOP + .05, UP + RISE2 * .8), (LX, UP + 7 * RISE2), za); rail((LX, UP + 10.6 * RISE2), (TOP + .02, TP), zb)
    post = lambda x, y0, y1: (k.box(x - .036, y0, zf1, x + .036, y1, zf1 + .07, 'doorw', r=.012, grain='y'), k.ball(x, y1 + .02, zf1 + .035, .044, 'doorw', 14, 9, .8))
    post(S0 + .02, 0, 1.12); post(LX + .035, 7 * RISE, 12 * RISE + .98); post(TOP + .02, UP - .1, UP + 1.0); post(LX + .035, UP + 6 * RISE2, UP + 11 * RISE2 + .98); post(TOP + .02, TP - .1, TP + 1.0)
    # on the top floor a rail guards the landing where the last flight but one goes by under it
    x = TOP - .010; c = 'mt#e6dcc0'
    with k.at(x, TP, zf0, ry=-90):
        for i in range(4): pq(k, .015 + i * .222, .10, .225 + i * .222, .715, 0, 'baluster_b' if i % 2 else 'baluster_a', lm=0)
        for y in (.10, .715): k.box(0, y - .004, -.011, .90, y + .004, .011, c, lm=0)
        k.box(-.02, .80, -.034, .92, .87, .034, 'doorw', r=.022, lm=0, grain='x')
    k.solid((S0, 0, zf0), (x1, .02, zf0 + .001)); k.solid((S0 + RUN * 3, 0, zf1), (LX + .07, 3.2, zb0)); k.solid((TOP + .02, 2.6, zf1), (LX + .07, TP + .9, zb0)); k.solid((-.05, 0, zb0), (x1, 1.0, z1)); k.solid((TOP - .03, TP, z0), (TOP + .02, TP + 1., zf1 + .06))
    casing(k, 'x', z1, z1 + T, dz, 'doorw'); floor(k, (dz[0], z1, dz[1], z1 + T), fl)
    # the door to the kitchen opens into the hall, flat along its wall: glass under white bars, a calendar hung on it since the new kitchen
    with k.at(dz[0] + .035, .006, z1 - .012, ry=94): bardoor(k, .74, 2.22, 'lotus' if new(p) else None)
    k.solid((dz[0] - .02, 0, z1 - .76), (dz[0] + .09, 2.2, z1))
    with k.at(-1.32, UP - .13, 9.0): k.lathe([(.001, -.055), (.05, -.050), (.085, -.030), (.095, -.012), (.10, -.010), (.10, 0)], 'gl#b89a5a' if not new(p) else 'gl#e6e8e6', 24); 
    k.tube([(-1.32, UP - .136, 8.9), (-1.32, UP - .136, 8.5), (-1.60, UP - .136, 8.5)], .008, 'pl#d2d2c6', n=5)
    if p >= 'd':
        with west(k, x0 + .01, 8.98): shoes(k)
    with west(k, x0 + .03, 9.86, .0): k.tube([(0, 0, .02), (.005, .75, .012), (.012, 1.32, .02), (.006, 1.42, .05), (-.03, 1.45, .055)], [.011, .012, .013, .013, .010], 'mt#3a2a22', n=8)            # a walking stick by the door
    if new(p):
        with k.at(x0 + .045, .56, 9.92, ry=90, rx=-7): roundtop(k)
def roundtop(k):
    """the top of the round table, stood away against the wall: its stone inward, its wooden back seen"""
    with k.at(rx=90): k.lathe([(.001, -.018), (.52, -.018), (.545, -.010), (.545, .010), (.52, .016), (.001, .016)], 'brownw', 40); [k.box(-.42, .016, z - .025, .42, .040, z + .025, 'brownw', r=.004, lm=0) for z in (-.16, .16)]
def bardoor(k, w, h, cal=None):
    """a dark leaf glazed from the lock rail up, level and upright bars painted white behind the glass"""
    m = 'doorw'; t = .040; z = t / 2; s = .085; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); g0, g1 = .98, h - .10
    b(0, 0, -z, s, h, z, grain='y'); b(w - s, 0, -z, w, h, z, grain='y'); b(s, 0, -z, w - s, .18, z, grain='x'); b(s, g0 - .13, -z, w - s, g0, z, grain='x'); b(s, g1, -z, w - s, h, z, grain='x'); k.box(s - .012, .17, -.007, w - s + .012, g0 - .12, .007, m, lm=0)
    for q in (1, -1):
        with k.at(0, 0, 0) if q > 0 else k.at(w, 0, 0, ry=180): field(k, rect(s, .18, w - s, g0 - .13), [(0, z), (.006, z - .012), (.034, z - .012), (.060, z - .002)], m, lm=0)
    k.quad((s, g0, .004), (w - s, g0, .004), (w - s, g1, .004), (s, g1, .004), 'glass', lm=0); c = 'pl#e9e8e0'; [k.box(x - .005, g0, -.012, x + .005, g1, -.004, c, lm=0) for x in np.linspace(s + .06, w - s - .06, 7)]; [k.box(s, y - .005, -.014, w - s, y + .005, -.006, c, lm=0) for y in np.linspace(g0 + .10, g1 - .10, 6)]
    for q in (1, -1): k.box(w - .056, .93, q * z, w - .022, 1.17, q * (z + .004), 'mt#8a7a5a', r=.002, lm=0); k.tube([(w - .039, 1.08, q * z), (w - .039, 1.08, q * (z + .045)), (w - .07, 1.082, q * (z + .050)), (w - .15, 1.076, q * (z + .048))], [.008, .009, .009, .007], 'steelm', n=8)
    if cal:
        with k.at(w * .50, 1.10, z + .006): hungsheet(k, .36, .86, cal, .06)
def shoes(k):
    """a low cupboard for shoes, slippers on it and before it"""
    k.box(-.36, 0, 0, .36, .72, .24, 'pinew#c9a884', r=.004, grain='x'); [k.box(s * .175 - .165, .05, .24, s * .175 + .165, .68, .252, 'pinew#d8b894', r=.004, grain='y') for s in (-1, 1)]; [k.ball(s * .035, .40, .262, .011, 'chrome', 8, 6) for s in (-1, 1)]; k.solid((-.36, 0, 0), (.36, .78, .26))
    [sandals(k, -.22 + i * .22, .722, .12, c) for i, c in enumerate(('3a2f2a', '6a2f34', '2f3a4a'))]; [sandals(k, -.20 + i * .24, 0, .38, c, 12 * i - 10) for i, c in enumerate(('2a4a8a', 'b8b4a8'))]
def sandals(k, x, y, z, c, a=0):
    with k.at(x, y, z, ry=a):
        for s in (-1, 1): u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 4)); w_ = .036 + .008 * np.sin(u * 5.2 + .4); k.net(np.stack([s * .047 + v * w_ * np.clip(np.sin(np.pi * np.clip(u * .94 + .03, 0, 1)) ** .35, .2, 1), .016 + .004 * np.sin(u * 3), .115 - u * .23], 2), 'mt#' + c, lm=0, two=True); k.box(s * .047 - .034, 0, -.10, s * .047 + .034, .014, .10, 'mt#' + c, r=.006, lm=0); k.tube([(s * .047 - .040, .016, .015), (s * .047 - .020, .048, .030), (s * .047 + .020, .048, .030), (s * .047 + .040, .016, .015)], .010, 'mt#' + c, n=6)
# ── the kitchen at the back ──
def the_kitchen(k, p):
    x0, z0, x1, z1 = KIT; n = stair(p); wall = PAINT[p] if n else 'lime#e4dfb8'; Hk = 2.95; dn = KD; dS = (.62, 1.42, 0, 2.15); wn = (-1.10, .38, .98, 2.30)
    floor(k, KIT, 'cream40' if n else 'stonefl'); ceil(k, KIT, 'pt#efece2', Hk); face(k, 'S', z0, x0, x1, wall, [dn, (-.14, .74, 2.01, 2.34)] if n else [dn], y1=Hk); face(k, 'N', z1, x0, x1, wall, [dS, wn], y1=Hk); face(k, 'E', x0, z0, z1, wall, y1=Hk); face(k, 'W', x1, z0, z1, wall, y1=Hk); reveal(k, 'x', z1, z1 + T, dS, wall); reveal(k, 'x', z1, z1 + T, wn, wall)
    # outside its window: a strip that the grandmother's room covers for the most part, past it a narrow well open to the sky, the neighbour's rose wall
    g0, g1 = z1 + T, GRAN[3] + 1.25; ro = 'cast#d8b0b4' if n else 'cast#cfc0ae'; cr_ = 'cast#cfc6b0'
    face(k, 'N', g1, -2.4, -.54, ro, y0=-.1, y1=3.12); face(k, 'N', g1, -.54, 2.4, ro, y0=-.1, y1=TP - .05); floor(k, (-2.4, g0, 2.4, g1), 'dull', -.02); face(k, 'E', -2.4, g0, g1, cr_, y1=3.9); face(k, 'W', 2.4, g0, g1, cr_, y1=TP - .4); face(k, 'S', g0, -2.4, 2.4, 'cast#d6cdb8', [dS, wn], y1=UP - .5)
    for s_, f in ((-1, 'W'), (1, 'E')): face(k, 'S', g0, *sorted((s_ * 2.4, s_ * (W + .14))), cr_, y0=UP - .5, y1=TP - .3)
    window4(k, wn, z1); casing(k, 'x', z1, z1 + T, dS, 'doorw'); k.box(dS[0], -.03, z1, dS[1], .012, z1 + T, 'doorw', lm=20)
    with k.at(dS[0] + .045, .012, z1 + .06): paneddoor(k, dS[1] - dS[0] - .09, 2.085)
    k.solid((x0, 0, z1), (x1, 2.9, z1 + .1)); k.solid((x0, 0, z0 - T), (dn[0], 2.9, z0)); k.solid((dn[1], 0, z0 - T), (x1, 2.9, z0))
    with k.at(-.1, Hk, 12.3): k.box(-.62, -.05, -.035, .62, 0, .035, 'white', r=.006, skip='Y'); k.cyl((-.6, -.065, 0), (.6, -.065, 0), .0135, 'tubek', n=12, caps=False); k.lamp('tubek', 2, (-.6, -.065, 0), (1.2, 0, 0), r=.0135)
    if n: kitchen2010(k, p)
    else: kitchenold(k, p)
def window4(k, wn, z1):
    """a wide window of four lights under two, the iron before it, a fine mesh behind"""
    a, b_, y0, y1 = wn; pq(k, b_, y0, a, y1, z1 + .035, 'grille', lm=0); m = 'doorw'; b = lambda *q, **o: k.box(*q, m, r=.004, lm=0, **o); X = np.linspace(a, b_, 5); yt = y0 + (y1 - y0) * .74
    for i, x in enumerate(X): x_ = min(max(x - .022, a), b_ - .044); b(x_, y0, z1 + .09, x_ + .044, y1, z1 + .145, grain='y')
    for y in (y0, yt, y1 - .045): b(a, y, z1 + .088, b_, y + .045, z1 + .147, grain='x')
    for i in range(4):
        u0, u1 = X[i] + .022, X[i + 1] - .022
        for v0, v1 in ((y0 + .045, yt), (yt + .045, y1 - .045)): [b(*q) for q in ((u0, v0, z1 + .100, u0 + .028, v1, z1 + .135), (u1 - .028, v0, z1 + .100, u1, v1, z1 + .135), (u0, v0, z1 + .100, u1, v0 + .028, z1 + .135), (u0, v1 - .028, z1 + .100, u1, v1, z1 + .135))]; k.quad((u1 - .028, v0 + .028, z1 + .117), (u0 + .028, v0 + .028, z1 + .117), (u0 + .028, v1 - .028, z1 + .117), (u1 - .028, v1 - .028, z1 + .117), 'glass', lm=0)
def paneddoor(k, w, h):
    """the dark back door: three panes one over another, the upper under a bow, dark iron hearts behind them"""
    m = 'doorw'; t = .040; z = t / 2; s = .080; b = lambda *q, **o: k.box(*q, m, **{**dict(r=.004), **o}); Y = [.62, 1.06, 1.50, h - .09]
    b(0, 0, -z, s, h, z, grain='y'); b(w - s, 0, -z, w, h, z, grain='y'); b(s, 0, -z, w - s, .18, z, grain='x'); b(s, h - .09, -z, w - s, h, z, grain='x'); [b(s, y - .05, -z, w - s, y, z, grain='x') for y in Y[:3]]
    for q in (1, -1):
        with k.at(0, 0, 0) if q > 0 else k.at(w, 0, 0, ry=180): field(k, rect(s, .18, w - s, Y[0] - .05), [(0, z), (.006, z - .012), (.034, z - .012), (.056, z - .002)], m, lm=0)
    for i in range(3): y0, y1 = Y[i], (Y[i + 1] - .05 if i < 2 else Y[3]); k.quad((s, y0, 0), (w - s, y0, 0), (w - s, y1, 0), (s, y1, 0), 'glass', lm=0, two=True); pq(k, s, y0, w - s, y1, .012, 'transomdark', lm=0)
    c, a = w / 2, (w - 2 * s) / 2; P = [(c + a * math.cos(u), h - .09 - .07 + .07 * math.sin(u)) for u in np.linspace(0, math.pi, 11)]; g1 = h - .09
    for q in (z - .003, -z + .003):
        for (xa, ya), (xb, yb) in zip(P[:-1], P[1:]): k.add([[xb, yb, q], [xa, ya, q], [xa, g1, q], [xb, g1, q]], [[0, 0, 1 if q > 0 else -1]] * 4, [[yb, xb], [ya, xa], [g1, xa], [g1, xb]], [[0, 1, 2], [0, 2, 3]] if q > 0 else [[0, 2, 1], [0, 3, 2]], m, lm=0)
    k.tube([(w - .04, 1.02, -z), (w - .04, 1.02, -z - .045), (w - .08, 1.022, -z - .050), (w - .15, 1.016, -z - .048)], [.008, .009, .009, .007], 'steelm', n=8)
def pinedoor(k, x, y, w, h, z, arch_=False, pull=1):
    """a cupboard door of yellow pine, its panel raised, under a bow where it hangs high; a dark drop handle"""
    s = .055; m = 'pinew'; k.box(x + .002, y + .002, z, x + w - .002, y + h - .002, z + .018, m, r=.003, grain='y')
    P = arch(x + s, y + s, x + w - s, y + h - s, .045, 10, .035) if arch_ else rect(x + s, y + s, x + w - s, y + h - s)
    with k.at(0, 0, z + .018): field(k, P, [(0, .0006), (.006, .0036), (.012, .0036), (.014, .0010), (.034, .0070), (.038, .0074)], m, lm=0)
    if pull: xk = x + (w - .030 if pull > 0 else .030); yk = y + (h * .5 if h < .3 else (.09 if arch_ else h - .10)); k.tube([(xk, yk - .035, z + .018), (xk, yk - .034, z + .040), (xk, yk, z + .044), (xk, yk + .034, z + .040), (xk, yk + .035, z + .018)], .0042, 'iron', n=6)
def kitchen2010(k, p):
    x0, z0, x1, z1 = KIT; f = .56; top = .86
    k.panel((-.36, top, z0 + .006), (1, 0, 0), (0, 1, 0), x1 + .36, 1.13, 'bigtile'); k.panel((x1 - .006, top, z0), (0, 0, 1), (0, 1, 0), 2.35, 1.13, 'bigtile')
    k.box(-.36, 0, z0, x1, .09, z0 + f - .05, 'gl#d9d6cc'); k.box(-.36, .09, z0, x1, .82, z0 + f - .02, 'pinew', r=.003, grain='y'); k.box(x1 - f + .05, 0, z0 + f, x1, .09, z0 + 1.80, 'gl#d9d6cc'); k.box(x1 - f + .02, .09, z0 + f, x1, .82, z0 + 1.80, 'pinew', r=.003, grain='y')
    k.box(-.385, .82, z0, x1, top, z0 + f + .03, 'speckled', r=.008); k.box(x1 - f - .03, .82, z0 + f + .03, x1, top, z0 + 1.82, 'speckled', r=.008)
    [pinedoor(k, -.355 + i * .465, .11, .46, .52, z0 + f - .02, pull=1 if i % 2 == 0 else -1) for i in range(3)]; [pinedoor(k, -.355 + i * .465, .645, .46, .165, z0 + f - .02, pull=0) for i in range(3)]; [k.tube([(-.355 + i * .465 + .19, .728, z0 + f), (-.355 + i * .465 + .19, .728, z0 + f + .022), (-.355 + i * .465 + .27, .728, z0 + f + .022), (-.355 + i * .465 + .27, .728, z0 + f)], .0042, 'iron', n=6) for i in range(3)]
    with k.at(x1 - f + .02, 0, z0 + f + .04, ry=-90): [pinedoor(k, .02 + i * .40, .11, .395, .70, 0, pull=1 if i % 2 == 0 else -1) for i in range(3)]
    # cupboards on the east wall over the counter
    with k.at(x1 - .33, 0, z0 + .62, ry=-90): k.box(-.02, 1.50, -.33, 1.18, 2.26, 0, 'pinew', r=.003, grain='y'); [pinedoor(k, i * .39 - .012, 1.51, .385, .74, 0, True, 1 if i % 2 == 0 else -1) for i in range(3)]; k.box(-.05, 2.26, -.33, 1.21, 2.30, .035, 'pinew', r=.010, grain='x'); k.box(-.03, 1.485, -.33, 1.19, 1.50, .018, 'pinew', r=.004, grain='x')
    with k.at(.12, top, z0 + .30): hob(k)
    with k.at(-.05, top + .058, z0 + .30): stockpot(k)
    with k.at(.90, top, z0 + .28): k.lathe([(.001, 0), (.10, 0), (.155, .045), (.165, .052), (.150, .050), (.09, .012), (.001, .010)], 'steelm', 26); [k.ball(*q, .040, 'mt#7f9a4a', 9, 6) for q in ((-.03, .05, 0), (.05, .05, .03), (.01, .06, -.04))]
    with k.at(x1 - .30, top, z0 + .98, ry=-90): microwave(k)
    with k.at(x1 - .30, top + .272, z0 + .94, ry=-90): plasticbag(k, .0, .0, .16, .17, 'e8a0a8'); plasticbag(k, .17, .03, .11, .13, 'f0f0f0')
    for i, (z, q) in enumerate(((1.36, 'sauce'), (1.44, 'fish'), (1.52, 'oil'), (1.60, 'jar'), (1.40, 'tin'))):
        with k.at(x1 - (.16 if i < 4 else .34), top, z0 + z): condiment(k, q)
    with k.at(x1 - .42, top, z0 + 1.62): k.lathe([(.001, 0), (.075, 0), (.105, .05), (.115, .10), (.108, .10), (.07, .015)], 'gl#e6e2d0', 26); k.disc(.095, .075, 'mt#c9b48a', 20)
    with k.at(x1 - .34, 0, z0 + 2.20, ry=-90): the_fridge(k)
    k.solid((-.36, 0, z0), (x1, 1.0, z0 + .6)); k.solid((x1 - .6, 0, z0), (x1, 1.0, z0 + 1.82)); k.solid((x1 - .7, 0, z0 + 1.88), (x1, 1.7, z0 + 2.54))
    with k.at(-.38, 1.24, z0 + .006): k.box(.10, 0, 0, .225, .075, .012, 'pl#f4f4f0', r=.004, lm=0); [k.box(.13 + i * .055, .024, .012, .150 + i * .055, .050, .0126, 'pl#3a3a3a', lm=0) for i in range(2)]
    # the long table along the west wall under its glass, a high-backed bench of brown leather behind it, chairs on the other side
    with k.at(-.58, 0, 12.62, ry=90): dinner(k)
    with k.at(-.58, .772, 12.62, ry=90): feast(k, 1.9, .84, [(-.62, -.02, 'salad'), (-.62, .24, 'curry'), (-.32, .16, 'bun', .13), (-.30, -.12, 'gio', .12), (-.02, .02, 'soup'), (.04, .27, 'cha', .10), (.30, -.10, 'mix', .125), (.32, .16, 'chicken', .125), (.62, .02, 'salad'), (.62, .26, 'curry'), (.60, -.22, 'nem', .12), (.02, -.24, 'greens', .10)], [(-.78, .33, 0), (-.34, .345, 0), (.16, .35, 0), (.76, .34, 0), (-.72, -.33, 180), (-.20, -.35, 180), (.30, -.35, 180), (.80, -.32, 180)], [(-.86, .02), (.86, .10, 'b01c1c'), (-.12, -.16, 'c9661a', 'e0761c', 'e8a03a')], [(-.56, .36), (.40, .37), (-.46, -.36, '2a0f14'), (.54, -.36, '2a0f14'), (.90, -.10)])
    with west(k, x0 + .01, 12.62): leatherbench(k)
    for x, z, a in ((.24, 11.95, -92), (.24, 12.62, -88), (.24, 13.28, -94), (-.58, 13.92, 180)):
        with k.at(x, 0, z, ry=a): slatchair(k)
    with south(k, -.62, z1 + .030, 1.52): hungsheet(k, .46, .44, 'officecal', .05)
    for x, r, c in ((-.98, .070, 'd9822a'), (-.84, .062, 'dd8f34'), (-.70, .066, 'd9772a'), (.02, .058, 'c4342a'), (.14, .060, 'd98a34')): k.ball(x, .98 + r * .8, z1 + .012 + r * .15, r * .92, 'gl#' + c, 14, 9, .84)
    for x, c, l in ((-.36, '15241a', 'e6e2cc'), (-.26, '2a0f14', 'd9c89a')):
        with k.at(x, .982, z1 + .02): winebottle(k, c, l, '2a2a2c')
    with k.at(1.52, 0, z1 - .30): plasticbag(k, 0, 0, .15, .34, 'eceef0'); plasticbag(k, -.10, -.12, .12, .24, '8fd0b8')
def hob(k):
    """a gas hob let into the counter: black glass, two burners, iron grids"""
    k.box(-.36, 0, -.20, .36, .016, .20, 'gl#0c0d0f', r=.004); k.box(-.365, 0, -.205, .365, .006, .205, 'steelm', lm=0)
    for s in (-1, 1):
        with k.at(s * .17, .016, -.02):
            k.lathe([(.060, 0), (.062, .004), (.052, .006), (.050, .014), (.036, .020), (.034, .026), (.001, .028)], 'mt#2c2d30', 22); k.lathe([(.105, .002), (.110, .006), (.105, .010)], 'steelm', 26)
            for a in range(4): 
                with k.at(ry=45 + a * 90): k.box(.045, .034, -.005, .115, .042, .005, 'iron', lm=0); k.box(.108, .0, -.005, .117, .042, .005, 'iron', lm=0)
        k.cyl((s * .10, .016, .155), (s * .10, .034, .155), .018, 'steelm', n=14)
def stockpot(k):
    k.lathe([(.001, 0), (.128, 0), (.134, .006), (.134, .135), (.138, .140), (.130, .142)], 'steelm', 32); k.lathe([(.136, .140), (.128, .150), (.090, .168), (.030, .178), (.001, .180)], 'steelm', 32); k.lathe([(.008, .178), (.008, .192), (.018, .200), (.016, .212), (.001, .216)], 'black', 14); [k.tube([(s * .130, .105, -.035), (s * .165, .110, -.030), (s * .172, .110, 0), (s * .165, .110, .030), (s * .130, .105, .035)], .006, 'steelm', n=7) for s in (-1, 1)]
def microwave(k):
    k.box(-.24, .010, -.18, .24, .275, .17, 'me#a8acb0', r=.008); k.box(-.225, .035, .170, .105, .255, .182, 'gl#17181b', r=.006, lm=0); k.box(-.19, .065, .182, .070, .225, .1832, 'gl#2a2d30', lm=0); k.box(.120, .035, .170, .228, .255, .178, 'pl#b8bcc0', r=.004, lm=0); k.box(.135, .205, .178, .212, .235, .180, 'gl#101510', lm=0); [k.cyl((.174, y, .178), (.174, y, .192), .022, 'pl#8f9498', n=16) for y in (.150, .085)]; k.box(.092, .050, .182, .102, .240, .198, 'pl#c9ccd0', r=.004, lm=0)
def plasticbag(k, x, z, r, h, c, mat='silk'):
    """a carrier bag of thin plastic with something in it, stood up: creased, pulled in at the neck, its two handles knotted like ears"""
    g = rng(int(r * 1000), int(h * 999)); n = 31; A = np.linspace(0, 2 * np.pi, n); ph = g.uniform(0, 6.28, 8); lean = g.uniform(-.10, .10, 2); G = []
    for t, q in ((0, .78), (.05, .95), (.16, 1.03), (.30, 1.0), (.44, .93), (.57, .76), (.67, .50), (.745, .24), (.78, .15), (.82, .19), (.90, .34), (1.0, .26)):
        cx, cz = np.abs(np.cos(A)) ** .72 * np.sign(np.cos(A)), np.abs(np.sin(A)) ** .72 * np.sign(np.sin(A)); u = (1 - min(t / .74, 1)); fold = .030 * np.sin(A * 5 + ph[0] + t * 7) + .045 * np.abs(np.sin(A * 3.5 + ph[1] - t * 5)) * min(t * 3, 1) + (.10 + .16 * (t > .6)) * (1 - u) * np.abs(np.sin(A * 5.5 + ph[2])); ear = (1 + 1.5 * np.abs(np.cos(A)) ** 2) if t > .78 else 1
        G.append(np.stack([x + r * (q * cx * (1 + fold) * ear + lean[0] * t), h * (t + (.10 * np.cos(2 * A) if t > .8 else .014 * np.sin(A * 4 + ph[3]) * (t > .03))), z + r * (q * cz * (1 + fold) * .80 * (1 if t <= .78 else .45) + lean[1] * t)], 1))
    k.net(np.array(G), mat + '#' + c, lm=0, two=True)
def condiment(k, q):
    if q == 'oil': k.lathe([(.001, 0), (.040, 0), (.043, .01), (.043, .17), (.030, .21), (.016, .235), (.016, .25)], 'gl#d9b43a', 18); k.lathe([(.018, .245), (.018, .275), (.001, .277)], 'pl#c8201e', 14); k.lathe([(.0434, .06), (.0437, .062), (.0437, .14), (.0434, .142)], 'pa#e6e0c0', 18)
    elif q == 'fish': k.lathe([(.001, 0), (.032, 0), (.035, .01), (.035, .15), (.022, .20), (.014, .225), (.014, .245), (.001, .247)], 'gl#8a3a12', 18); k.lathe([(.016, .222), (.016, .250), (.001, .252)], 'pl#2a6a3a', 14); k.lathe([(.0354, .05), (.0357, .052), (.0357, .12), (.0354, .122)], 'pa#d9c89a', 18)
    elif q == 'sauce': k.lathe([(.001, 0), (.028, 0), (.030, .008), (.030, .13), (.018, .17), (.013, .19), (.001, .192)], 'gl#c4281a', 16); k.lathe([(.015, .17), (.015, .20), (.001, .202)], 'pl#3a8a3a', 12)
    elif q == 'jar': jar(k, .13, .042, 'e6e0cc', '3a5a9a')
    else: k.lathe([(.001, 0), (.038, 0), (.038, .09), (.001, .092)], 'gl#c9a83a', 18)
def the_fridge(k):
    """the grey refrigerator of two doors, a steel basket on its head, a paper magnet"""
    m = 'me#8f9498'; k.box(-.30, .04, -.30, .30, 1.60, .24, 'pl#7f8488', r=.012); k.box(-.298, .06, .245, .298, 1.06, .305, m, r=.018); k.box(-.298, 1.075, .245, .298, 1.598, .305, m, r=.018); [k.box(-.285, a, .300, -.262, b, .328, 'pl#a9adb0', r=.006, lm=0) for a, b in ((.70, 1.02), (1.10, 1.36))]; k.box(-.26, 0, -.24, .26, .05, .22, 'black', lm=0)
    k.box(.10, 1.42, .306, .20, 1.55, .309, 'pa#b8322a', r=.002, lm=0); k.box(.115, 1.435, .309, .185, 1.535, .3095, 'pa#e8dcc0', lm=0); k.box(-.05, .82, .306, .08, .95, .3075, 'pa#3a8a4a', lm=0); k.box(-.20, .78, .306, -.08, .94, .3075, 'pa#d8e0ea', lm=0); k.box(.12, .80, .306, .24, .92, .3075, 'pa#e6e2d6', lm=0)
    with k.at(.02, 1.60, -.02): k.lathe([(.12, 0), (.13, .004), (.20, .070), (.215, .082), (.208, .082), (.125, .010), (.001, .008)], 'steelm', 30)
    k.solid((-.3, 0, -.3), (.3, 1.65, .32))
def dinner(k, w=1.92, d=.86, h=.76):
    """the long dark table under a sheet of glass"""
    m = 'brownw'; k.box(-w / 2, h - .040, -d / 2, w / 2, h, d / 2, m, r=.012, grain='x'); k.box(-w / 2 + .06, h - .125, -d / 2 + .06, w / 2 - .06, h - .040, d / 2 - .06, m, r=.004, grain='x'); [k.box(a * (w / 2 - .07) - .036, 0, b_ * (d / 2 - .07) - .036, a * (w / 2 - .07) + .036, h - .04, b_ * (d / 2 - .07) + .036, m, r=.008, grain='y') for a in (-1, 1) for b_ in (-1, 1)]; k.box(-w / 2 + .010, h + .002, -d / 2 + .010, w / 2 - .010, h + .010, d / 2 - .010, 'glasstop', lm=0); pq2(k, -.72, -.17, .72, .17, h + .0112, 'lace', 40); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def leatherbench(k, w=1.90):
    """a bench with a back as high as one's shoulders, padded in dark brown leather, five buttons' width of seams"""
    c = 'gl#3a1c18'; k.box(-w / 2, .02, .02, w / 2, .30, .46, 'darkw', r=.004, grain='x'); k.box(-w / 2, .30, .06, w / 2, .46, .48, c, r=.045); k.box(-w / 2, .42, .0, w / 2, 1.04, .10, c, r=.035); n = 4
    for i in range(1, n): x = -w / 2 + i * w / n; k.box(x - .004, .48, .099, x + .004, 1.00, .1025, 'gl#1f0e0c', lm=0); k.box(x - .004, .455, .11, x + .004, .4615, .46, 'gl#1f0e0c', lm=0)
    k.solid((-w / 2, 0, 0), (w / 2, 1.0, .48))
def slatchair(k):
    """a dark dining chair: a tall back of slats bowed a little, a wine-red seat"""
    m = 'darkw'; [k.tube([tuple(q) for q in cr([(s * .185, 0, -.215), (s * .185, .44, -.200), (s * .180, .72, -.225), (s * .172, 1.00, -.275)], 3)], [.020] * 10, m, n=8) for s in (-1, 1)]; [k.box(s * .185 - .020, 0, .165, s * .185 + .020, .43, .205, m, r=.004, grain='y') for s in (-1, 1)]; k.box(-.21, .405, -.215, .21, .445, .215, m, r=.006, grain='x'); k.box(-.200, .445, -.195, .200, .480, .210, 'gl#4a1420', r=.018)
    for y, z in ((.965, -.268), (.545, -.206)): k.box(-.175, y - .030, z - .012, .175, y + .030, z + .012, m, r=.006, grain='x')
    for x in np.linspace(-.12, .12, 5): k.net(np.array([[(x - .014, y, z), (x + .014, y, z)] for y, z in cr([(.555, -.200), (.75, -.224), (.95, -.262)], 3)]), m, lm=0, two=True)
    [k.box(-.17, y, z - .010, .17, y + .025, z + .010, m, lm=0) for y, z in ((.18, .185), (.18, -.205))]; k.solid((-.21, 0, -.23), (.21, .9, .22))
def kitchenold(k, p):
    x0, z0, x1, z1 = KIT
    # before: a tiled bench with a gas ring, pots on a rail, a wooden food cupboard, the pale refrigerator the picture has through the opening
    k.box(.3, 0, z0, x1, .78, z0 + .58, 'dull#c9c2b2', r=.01); k.box(.28, .78, z0, x1, .82, z0 + .60, 'whitew', r=.004); k.panel((.28, .82, z0 + .006), (1, 0, 0), (0, 1, 0), x1 - .28, .75, 'whitew'); k.solid((.28, 0, z0), (x1, .82, z0 + .6)); [k.box(x, .06, z0 + .575, x + .60, .72, z0 + .584, 'mt#4a3a30', lm=0) for x in (.38, 1.02)]
    with k.at(.70, .82, z0 + .30): k.box(-.33, .02, -.17, .33, .085, .17, 'me#b4b8ba', r=.012); [k.cyl((s * .16, .055, .17), (s * .16, .055, .19), .020, 'black', n=14) for s in (-1, 1)]; [burner(k, s * .165) for s in (-1, 1)]
    with k.at(.535, .955, z0 + .30): k.lathe([(.001, 0), (.10, 0), (.115, .02), (.118, .10), (.122, .104)], 'me#c9cccd', 26); k.lathe([(.120, .102), (.09, .125), (.02, .135), (.001, .136)], 'me#c9cccd', 26); k.ball(0, .145, 0, .012, 'black', 8, 6); [k.box(s * .115, .07, -.02, s * .150, .085, .02, 'black', r=.004, lm=0) for s in (-1, 1)]
    with k.at(1.30, .82, z0 + .28): ricecooker(k)
    k.cyl((.45, 1.42, z0 + .05), (1.55, 1.42, z0 + .05), .007, 'steelm', n=8)
    for x, r, c in ((.60, .10, 'steelm'), (.86, .12, 'mt#2c2c2e'), (1.14, .085, 'steelm'), (1.36, .07, 'me#c9cccd')):
        with k.at(x, 1.20, z0 + .055, rx=90): k.lathe([(.001, 0), (r * .75, 0), (r, .045), (r * 1.03, .050), (r * .72, .008), (.001, .006)], c, 24)
        k.tube([(x, 1.20 + r, z0 + .065), (x, 1.40, z0 + .065), (x, 1.43, z0 + .045)], .005, c, n=5)
    with k.at(x1 - .33, 0, z0 + 1.55, ry=-90): c, e = ('b9c9b4', 'c2d0bc') if p > 'b' else ('d9dcd2', 'e2e4da'); k.box(-.29, .04, -.28, .29, 1.36, .24, 'gl#' + c, r=.02); k.box(-.285, .06, .24, .285, .92, .29, 'gl#' + e, r=.018); k.box(-.285, .94, .24, .285, 1.35, .29, 'gl#' + e, r=.018); [k.box(-.262, a, .29, -.238, b, .315, 'chrome', r=.004, lm=0) for a, b in ((.70, .88), (.98, 1.12))]; k.box(.08, 1.24, .291, .20, 1.27, .294, 'steelm', lm=0); k.solid((-.29, 0, -.28), (.29, 1.36, .3))
    with k.at(x1 - .33, 1.36, z0 + 1.55, ry=-90): k.box(-.24, 0, -.20, .24, .006, .20, 'cl#c9d4c0', lm=0); thermos(k, -.12); thermos(k, .08, 'b8303a')
    with k.at(x1 - .24, 0, z0 + 2.55, ry=-90):
        b = lambda *q, **o: k.box(*q, 'honey', **{**dict(r=.004), **o}); b(-.42, 0, -.20, .42, .82, .18, grain='y'); b(-.44, .82, -.22, .44, .85, .22, r=.005, grain='x'); b(-.40, .85, -.18, .40, 1.62, .13, grain='y'); b(-.43, 1.62, -.20, .43, 1.66, .18, grain='x')
        for s in (-1, 1): [b(s * .20 - .19, y0, z, s * .20 + .19, y1, z + .018, lm=0) for y0, y1, z in ((.06, .78, .18),)]; k.box(s * .20 - .150, .92, .131, s * .20 + .150, 1.56, .135, 'weave#c9b98e', lm=0); [b(*q, lm=0) for q in ((s * .20 - .185, .87, .13, s * .20 - .150, 1.61, .150), (s * .20 + .150, .87, .13, s * .20 + .185, 1.61, .150), (s * .20 - .150, .87, .13, s * .20 + .150, .92, .150), (s * .20 - .150, 1.56, .13, s * .20 + .150, 1.61, .150))]; k.ball(s * .035, 1.22, .158, .010, 'mt#3a2a20', 7, 5); k.ball(s * .035, .46, .206, .010, 'mt#3a2a20', 7, 5)
        k.solid((-.44, 0, -.22), (.44, 1.6, .22))
    with k.at(-.75, 0, 12.7, ry=0): k.box(-.42, .60, -.42, .42, .63, .42, 'honey', r=.006); k.box(-.38, .52, -.38, .38, .60, .38, 'honey', r=.004); [k.box(a * .36 - .02, 0, b_ * .36 - .02, a * .36 + .02, .60, b_ * .36 + .02, 'honey', r=.004) for a in (-1, 1) for b_ in (-1, 1)]; k.solid((-.42, 0, -.42), (.42, .63, .42))
    with k.at(-.75, .63, 12.7): ricebowl(k, .18, .10); ricebowl(k, -.20, -.12); chopsticks(k, .18, .22, 8); foodcover_(k); softbottle(k, .28, -.24, '5a3a14', 'c9a23a', 'e6dcc0')
    for x, z, a in ((-1.32, 12.35, 8), (-.2, 13.05, 30), (-.95, 13.50, -12)):
        with k.at(x, 0, z, ry=a): plasticstool(k, 'b8242a', .42)
    with k.at(.60, 0, z1 - .35): k.lathe([(.001, 0), (.14, 0), (.19, .30), (.20, .31), (.185, .31), (.135, .01)], 'gl#3a6a9a', 24); k.disc(.17, .22, 'pond', 20)
def burner(k, x):
    with k.at(x, .085, 0): k.lathe([(.055, 0), (.058, .010), (.040, .018), (.001, .020)], 'black', 18); [k.box(*q, 'iron', lm=0) for q in ((-.11, .030, -.005, .11, .040, .005), (-.005, .030, -.11, .005, .040, .11))]; [k.box(math.cos(a) * .105 - .005, 0, math.sin(a) * .105 - .005, math.cos(a) * .105 + .005, .040, math.sin(a) * .105 + .005, 'iron', lm=0) for a in (0, 1.571, 3.142, 4.712)]
def ricecooker(k): k.lathe([(.001, .01), (.11, .01), (.13, .03), (.135, .17), (.130, .185)], 'gl#e9e8e0', 26); k.lathe([(.134, .185), (.125, .200), (.05, .215), (.001, .216)], 'steelm', 26); k.ball(0, .226, 0, .014, 'black', 8, 6); k.box(-.03, .05, .128, .03, .085, .142, 'pl#b8b4a8', r=.004, lm=0); [k.box(s * .13, .12, -.025, s * .165, .14, .025, 'black', r=.005, lm=0) for s in (-1, 1)]
def thermos(k, x, c='3a6a9a'):
    with k.at(x, .006, 0): k.lathe([(.001, 0), (.060, 0), (.062, .008), (.062, .24), (.050, .275), (.036, .29)], 'gl#' + c, 22); k.lathe([(.038, .285), (.040, .33), (.034, .345), (.001, .347)], 'gl#e6e4da', 18); k.tube([(.062, .24, 0), (.105, .22, 0), (.108, .12, 0), (.062, .10, 0)], .007, 'steelm', n=7)
def foodcover_(k):
    """a dome of woven bamboo over what was left"""
    with k.at(-.02, 0, .02): t = np.linspace(0, 1, 7); A = np.linspace(0, 2 * np.pi, 25); k.net(np.array([[(math.cos(a) * .20 * math.cos(u * 1.5), .012 + .135 * math.sin(u * 1.5), math.sin(a) * .20 * math.cos(u * 1.5)) for a in A] for u in t]), 'weave#c4a05a', two=True); k.lathe([(.200, .004), (.206, .010), (.200, .018)], 'mt#8a6a34', 26); k.ball(0, .155, 0, .014, 'mt#8a6a34', 8, 6)
# ── the yard and the way in ──
def the_front(k, p):
    x0, z0, x1, z1 = YARD; wl = 'cast#e2dac6' if p < 'f' else 'cast#efeadb'; fl = 'yardtile' if new(p) else 'yardcement'; q0, qz, q1, qe = PASS
    floor(k, (x0, z0, x1, z1), fl, -.06); face(k, 'E', x0, z0, z1, wl, y0=-.06, y1=SKY); face(k, 'W', x1, z0, z1, wl, y0=-.06, y1=SKY); face(k, 'N', z1, x0, x1, wl, [DR, DB, WB], y0=-.06, y1=FRONT); k.box(x0, FRONT, z1 - .06, x1, FRONT + .09, z1 + .20, 'stained', lm=16); nw = (.35, 1.45, 3.9, 5.2); face(k, 'S', z0, x0, x1, wl, [(q0, q1, -.06, 2.55), nw], y0=-.06, y1=SKY)
    pq(k, nw[0], nw[2], nw[1], nw[3], z0 - .04, 'grille', lm=0); k.quad((nw[0], nw[2], z0 - .14), (nw[1], nw[2], z0 - .14), (nw[1], nw[3], z0 - .14), (nw[0], nw[3], z0 - .14), 'glassdark', lm=0); [k.box(*q, 'doorw', r=.004, lm=0) for q in ((nw[0], nw[2], z0 - .13, nw[0] + .05, nw[3], z0 - .07), (nw[1] - .05, nw[2], z0 - .13, nw[1], nw[3], z0 - .07), (.875, nw[2], z0 - .13, .925, nw[3], z0 - .07), (nw[0], nw[3] - .05, z0 - .13, nw[1], nw[3], z0 - .07), (nw[0], nw[2], z0 - .13, nw[1], nw[2] + .05, z0 - .07))]
    k.box(nw[0] - .12, nw[3] + .06, z0, nw[1] + .12, nw[3] + .13, z0 + .40, 'dull#cfc8ba', r=.006)              # a slab over that window
    # rain pipe and drain, a water pipe with its tap and hose, wires and two rusty rods across, a lamp by the doors
    c = 'pl#b8bdb8'; k.cyl((x0 + .09, -.06, z1 - .10), (x0 + .09, SKY, z1 - .10), .055, c, n=14); [k.cyl((x0 + .09, y_, z1 - .10), (x0 + .09, y_ + .07, z1 - .10), .062, c, n=14) for y_ in (.6, 3.2, 6.0)]; k.box(x0 + .02, -.062, z1 - .24, x0 + .24, -.056, z1 - .02, 'mt#4a4c4a', lm=0)
    k.tube([(x1 - .035, 3.4, -1.48), (x1 - .035, .66, -1.48), (x1 - .10, .60, -1.48)], .013, 'pl#c9ccc8', n=8); k.tube([(x1 - .10, .61, -1.48), (x1 - .14, .60, -1.48), (x1 - .15, .54, -1.48)], [.014, .013, .012], 'mt#a88a4a', n=8); k.box(x1 - .105, .625, -1.505, x1 - .085, .650, -1.455, 'pl#2f5f9a', r=.004, lm=0)
    if p >= 'c': g_ = 'gl#b9bd8a'; k.tube([tuple(q) for q in cr([(x1 - .15, .54, -1.48), (x1 - .16, .34, -1.44), (x1 - .13, .12, -1.36), (x1 - .16, .30, -1.24), (x1 - .15, .56, -1.30), (x1 - .16, .62, -1.40), (x1 - .15, .40, -1.52), (x1 - .13, .08, -1.46), (x1 - .22, -.045, -1.34), (x1 - .44, -.045, -1.18), (x1 - .52, -.045, -1.40)], 5)], .011, g_, n=7)
    for (a, b, r_, m_) in (((x0, 3.02, -2.72), (x1, 3.06, -2.55), .008, 'rust'), ((1.02, 3.10, z0), (1.10, 3.06, z1), .008, 'rust'), ((x0, 2.92, -1.9), (x1, 2.95, -1.75), .0025, 'black'), ((x0, 3.24, -1.34), (x1, 3.18, -1.45), .003, 'black')): k.cyl(a, b, r_, m_, n=6)
    with k.at(-1.36, 2.38, z1 - .001, ry=180): k.box(-.05, 0, 0, .05, .10, .03, 'pl#dcdcd2', r=.006); k.tube([(0, .05, .03), (0, .08, .12), (0, .02, .17)], .008, 'black', n=6); k.ball(0, -.02, .17, .042, 'frost', 14, 9)
    # the passage beside the shop
    ph = 2.62; k.box(q0, -.08, qe - .10, q1, -.028, qe + .01, 'stone', skip='xXy'); ws = 'lime#d6ccb0' if p < 'f' else 'lime#dcd8cc'; floor(k, (q0, qz, q1, qe + .001), 'yardcement#e6e0d4' if not new(p) else 'yardtile#e2ded2', -.03); face(k, 'E', q0, qz, qe, ws, y0=-.06, y1=ph); face(k, 'W', q1, qz, qe, ws, y0=-.06, y1=ph); ceil(k, (q0, qz, q1, qe), 'pt#ddd8cb', ph)
    for z in np.arange(qz + .6, qe, 1.05): k.box(q0, ph - .11, z, q1, ph, z + .09, 'doorw' if p < 'e' else 'pt#d6d0c2', skip='xXY', lm=20)
    [k.box(x, -.03, qz, x + s * .006, .92, qe, 'mt#8a8f86' if p < 'f' else 'mt#b9b6ac', lm=16) for x, s in ((q0, 1), (q1, -1))]
    for i, z in enumerate((-8.4, -5.6)):
        with k.at((q0 + q1) / 2, ph - .11, z): wire(k, [(0, .1, 0), (.01, -.16, 0)], '2a2a28', .004); k.lathe([(.018, -.16), (.018, -.21)], 'black', 10); k.lathe([(.012, -.21), (.03, -.25), (.032, -.275), (.02, -.305), (.001, -.31)], 'bulb', 14); k.lamp('bulb', 0, (0, -.27, 0), r=.03); k.lathe([(.020, -.205), (.095, -.245), (.100, -.250), (.018, -.200)][::-1], 'mt#c9ccc4', 18)
    with k.at(q0, 1.55, -8.9, ry=90): k.box(-.40, -.06, 0, .40, .36, .018, 'mt#6a5a44', lm=0); [k.box(-.34 + i * .24, 0, .018, -.14 + i * .24, .27, .12, 'pl#d2d0c6', r=.008) for i in range(3)]; [(k.box(-.31 + i * .24, .13, .12, -.17 + i * .24, .22, .124, 'glassdark', lm=0), k.box(-.29 + i * .24, .165, .1242, -.19 + i * .24, .190, .1246, 'pl#e8e8e0', lm=0), k.tube([(-.24 + i * .24, 0, .07), (-.24 + i * .24, -.10, .05), (-.20 + i * .20, -.40, .02)], .006, 'black', n=5)) for i in range(3)]
    [wire(k, [(q0 + .012, 2.35 - .05 * i, qz + .1), (q0 + .012, 2.30 - .05 * i, -6.5), (q0 + .012, 2.36 - .05 * i, qe - .1)], c_, .006) for i, c_ in enumerate(('2a2a28', '3a3a38', 'd8d4c8'))]; k.cyl((q1 - .035, 2.42, qz + .1), (q1 - .035, 2.42, qe), .024, 'pl#c4c8c4', n=10); [k.box(q1 - .065, 2.385, z, q1, 2.455, z + .03, 'steelm', lm=0) for z in (-8.6, -6.6, -4.6)]
    with k.at(q0, 1.05, -8.05, ry=90): k.box(-.12, 0, 0, .12, .30, .10, 'mt#3f6a8a' if p < 'e' else 'mt#8a3a34', r=.004); k.box(-.08, .24, .10, .08, .250, .102, 'black', lm=0); k.box(-.09, .12, .10, .09, .20, .1015, 'pa#e6e2d2', lm=0)
    if p >= 'd':
        with west(k, q0, -4.02, -.03): shoerack(k)
    # the gate to the street: two sheet leaves under bars
    k.box(q0, -.03, qz - .05, q0 + .05, 2.3, qz, 'iron', lm=0); k.box(q1 - .05, -.03, qz - .05, q1, 2.3, qz, 'iron', lm=0); k.box(q0, 2.24, qz - .08, q1, ph, qz, ws, skip='xXY'); face(k, 'N', qe, q0, q1, ws, y0=2.55, y1=ph)
    gw = (q1 - q0 - .1) / 2; gc = 'pl#3f6a5a' if p < 'e' else 'pl#5a6a72'
    for s in (0, 1): x = q0 + .05 + s * gw; k.box(x + .004, .02, qz - .03, x + gw - .004, 1.55, qz - .012, gc, r=.003); [k.box(x + .01, y, qz - .012, x + gw - .01, y + .03, qz + .006, gc, lm=0) for y in (.06, .78, 1.5)]; [k.box(u, .06, qz - .012, u + .025, 1.53, qz + .004, gc, lm=0) for u in (x + .01, x + gw - .035)]; [k.cyl((x + .04 + i * (gw - .08) / 4, 1.55, qz - .02), (x + .04 + i * (gw - .08) / 4, 2.2, qz - .02), .007, gc, n=6) for i in range(5)]; k.box(x + .01, 2.17, qz - .03, x + gw - .01, 2.2, qz - .01, gc, lm=0)
    k.box(q0 + .04, .0, qz - .050, q1 - .04, 1.555, qz - .034, 'mt#1f2422', lm=0)                     # (the bar and sheet behind the joint of the two)
    k.box(q0 + .05 + gw - .10, 1.02, qz - .010, q0 + .05 + gw + .10, 1.045, qz + .014, 'steelm', r=.003, lm=0); k.box(q0 + .05 + gw + .02, .95, qz - .006, q0 + .05 + gw + .07, 1.02, qz + .020, 'mt#8a7a3a', r=.006, lm=0)
    k.quad((q0 - .3, 1.4, qz - .9), (q1 + .3, 1.4, qz - .9), (q1 + .3, 2.6, qz - .9), (q0 - .3, 2.6, qz - .9), 'daylight', lm=0); k.lamp('day', 1, (q0 + .05, 1.55, qz - .06), (q1 - q0 - .1, 0, 0), (0, .62, 0)); k.solid((q0, 0, qz - .1), (q1, 2.3, qz + .02))
    greens(k, p)
def shoerack(k):
    """a rack of iron and boards along the passage, shoes in rows"""
    [k.box(x - .010, 0, z - .010, x + .010, 1.02, z + .010, 'mt#3a3c3e', lm=0) for x in (-.42, .42) for z in (.02, .24)]; cs = ('2a2422', '4a2f24', 'b8b4a8', '1f2a3a', '6a2a2e', '3a3a38', '8a7a5a')
    for j, y in enumerate((.10, .38, .66, .96)): k.box(-.43, y, .01, .43, y + .014, .25, 'mt#6a5a48', lm=0); [sandals(k, -.29 + i * .29, y + .014, .13, cs[(i + j * 3) % 7], 180) for i in range(3) if (i + j) % 4 != 3]
    k.solid((-.43, 0, 0), (.43, 1.0, .25))
def greens(k, p):
    """what grew in the yard. From the photographs of February 2019: the corner opposite the doors full of pots, a rockery in a stone trough, creepers in hanging pots; in the ones through the glass of 2012 the tall clump stands there already; before that a few pots are guessed"""
    g = rng(7); at = k.at
    corner = p >= 'e'
    with at(1.52, -.06, -2.70): (bigpot(k, 'bluewhite', .235, .36), ladypalm(k, 3.25 if p == 'g2018' else 2.95 if p == 'f2013' else 2.6, 13 if p == 'g2018' else 10, 21)) if corner else (bigpot(k, 'mt#9a5a3c', .19, .27), ladypalm(k, 1.7, 6, 21))
    if p < 'e':
        for x, z, rr, h, c, kind in ((.82, -2.80, .15, .24, 'b0644a', 'spider'), (1.62, -2.02, .14, .22, '8a4a34', 'croton'), (.28, -2.86, .13, .20, '6a6f6a', 'fern')):
            with at(x, -.06, z): bigpot(k, 'mt#' + c, rr, h); plantin(k, kind, h, g)
    elif p != 'g2018':
        with at(-.42, -.06, -2.74): bigpot(k, 'mt#a8603e', .21, .30); ladypalm(k, 2.35, 9, 33)
        for x, z, rr, h, c, kind in ((.98, -2.78, .15, .24, 'b0644a', 'spider'), (1.66, -2.04, .14, .22, '8a4a34', 'croton'), (.52, -2.84, .13, .20, 'd8d6cc', 'fern'), (.12, -2.86, .14, .22, 'a85a3a', 'azalea')):
            with at(x, -.06, z): bigpot(k, 'mt#' + c, rr, h); plantin(k, kind, h, g)
        with at(.55, 1.66, -2.92): hangpot(k, '20508a', g, 'pothos', .55)
    else:
        with at(-.56, -.06, -2.86): bigpot(k, 'mt#a85a3c', .155, .22); plantin(k, 'azalea', .22, g)
        with at(.14, -.06, -2.78): trough(k)
        with at(.86, -.06, -2.84): bigpot(k, 'gl#e6e4da', .14, .23); plantin(k, 'mandarin', .23, g)
        with at(1.02, -.06, -2.44): bigpot(k, 'mt#7a4a38', .13, .20); plantin(k, 'spider', .20, g)
        with at(1.18, -.06, -2.80): bigpot(k, 'mt#8a4a34', .12, .20); plantin(k, 'ixora', .20, g)
        with at(1.52, -.06, -2.06, ry=-28): carvedstool(k)
        with at(1.52, .245, -2.06): bigpot(k, 'gl#eceae4', .15, .19, True); plantin(k, 'bleeding', .19, g); k.tube([tuple(q) for q in cr([(.13, .20, .02), (.10, .42, .02), (.03, .62, .01), (.02, .70, .0), (.05, .73, 0), (.06, .69, 0)], 4)], .005, 'pl#eceae4', n=6)
        for x, y, z, c, kind, L_ in ((-.42, 1.16, -2.95, '1f2224', 'pothos', .42), (-.02, 1.60, -2.93, '1f5f9a', 'vines', .80), (.44, 1.44, -2.96, '4a5a3a', 'tuft', .30), (.84, 1.72, -2.92, 'dcdad0', 'spider', .30), (1.64, 1.46, -2.28, 'e6e4dc', 'lime', .30)):
            with at(x, y, z): hangpot(k, c, g, kind, L_)
        with at(1.62, -.06, -.62, ry=-90): plasticstool(k, '4a9a3a', .26)
        with at(1.30, -.06, -.46): k.lathe([(.001, 0), (.05, 0), (.085, .05), (.075, .115), (.060, .125), (.054, .12), (.001, .115)], 'bluewhite', 22)
def bigpot(k, m, r, h, hung=False):
    k.lathe([(.001, 0), (r * .66, 0), (r * .70, .008), (r * .90, h * .55), (r * 1.00, h * .86), (r * 1.08, h * .90), (r * 1.10, h * .98), (r * 1.04, h), (r * .93, h), (r * .90, h * .88)], m, 28); k.disc(r * .91, h * .88, 'mt#4a3b2c', 22)
    if not hung: k.solid((-r, 0, -r), (r, h, r))
def ladypalm(k, h, n, seed):
    """a clump of thin canes tied together, fans of long narrow leaves up their whole height"""
    g = rng(seed); P, N = [], []
    for i in range(n):
        a = i * 2.4; b = np.array([math.cos(a) * .07, .32, math.sin(a) * .07]); H_ = h * g.uniform(.52, 1.02); e = np.array([math.cos(a) * g.uniform(.10, .30), H_, math.sin(a) * g.uniform(.10, .30)]); pts = cr([b, b * [1.2, 1, 1.2] + [0, H_ * .35, 0], e * [.55, .72, .55], e], 3); k.tube([tuple(q) for q in pts], [.010, .010, .0095, .009, .0085, .008, .0075, .007, .006, .005], 'mt#5f6a3a', n=6)
        for j in range(4, len(pts)): o = pts[j]; [frond(k, o, g.uniform(0, 6.283), g.uniform(.22, .36), g, ('4f7a34', '5f8a3c', '44702e', '6f9a4a')[int(g.integers(4))]) for _ in range(2 if j < len(pts) - 1 else 3)]
    [k.tube([(math.cos(t) * .10, y, math.sin(t) * .10) for t in np.linspace(0, 6.283, 13)], .0022, 'mt#b8302a', n=3) for y in (.62, .86, 1.12)]
def frond(k, o, a, L_, g, c, n=6):
    """a spray: a bent stalk with long leaves in pairs"""
    d = np.array([math.cos(a), g.uniform(.10, .7), math.sin(a)]); d = d / np.linalg.norm(d); t = np.linspace(0, 1, 5); S = np.array([o + d * L_ * u + [0, -.32 * L_ * u * u, 0] for u in t]); k.tube([tuple(q) for q in S], .0018, 'mt#6a8a44', n=3, caps=False); side = nrm(np.cross(d, [0, 1., 0])); P, N, T = [], [], []
    for i in range(n):
        u = .30 + .70 * i / (n - 1); c0 = np.array([np.interp(u, t, S[:, q]) for q in range(3)])
        for s in ((-1, 1) if i < n - 1 else (0,)):
            q = nrm(side * s * 1.0 + d * (.55 if s else 1.) + [0, g.uniform(-.25, .12), 0]); l = L_ * (.62 if s else .55) * g.uniform(.8, 1.1); w = nrm(np.cross(q, [0, 1., .1])) * .0118; m = len(P); up = nrm(np.array([0, 1., 0]) + q * .2); P += [c0, c0 + q * l * .24 + w * .80 + [0, .008, 0], c0 + q * l * .24 - w * .80 + [0, .008, 0], c0 + q * l * .58 + w + [0, -.030 * l, 0], c0 + q * l * .58 - w + [0, -.030 * l, 0], c0 + q * l + [0, -.20 * l, 0]]; N += [up, nrm(up + w * 26), nrm(up - w * 26), nrm(up + w * 26), nrm(up - w * 26), up]; T += [[m, m + 1, m + 2], [m + 1, m + 3, m + 4], [m + 1, m + 4, m + 2], [m + 3, m + 5, m + 4]]
    k.add(P, N, np.zeros((len(P), 2)), T, 'leafy#' + c, lm=0)
def plantin(k, kind, h, g):
    """a plant in its pot, the earth at h"""
    if kind == 'spider':
        for i in range(46): a = g.uniform(0, 6.283); L_ = g.uniform(.20, .38); up = g.uniform(.10, .30); o = np.array([math.cos(a) * .03, h - .02, math.sin(a) * .03]); e = o + [math.cos(a) * L_, up - .16 * L_ / .3, math.sin(a) * L_]; m = (o + e) / 2 + [0, .10 + .10 * g.random(), 0]; S = cr([o, m, e], 3); s = np.array([-math.sin(a), 0, math.cos(a)]) * .0075; k.net(np.array([[q - s * f, q + s * f] for q, f in zip(S, (.7, 1, 1, .95, .8, .5, .1))]), 'leafy#' + ('7fae4a', '8fbc5a', 'a9cc7a', '6f9e3e')[i % 4], two=True)
    elif kind in ('croton', 'fern'):
        for i in range(12 if kind == 'croton' else 16): frond(k, np.array([0, h + (.10 if kind == 'croton' else -.02) * g.random(), 0]), i * 2.4, g.uniform(.24, .36), g, (('5f8a34', '8a9a3a', '7a5a2e', '4f7a34') if kind == 'croton' else ('6f9e46', '5f8e3c', '7fae54', '4f7e34'))[i % 4], 7)
        if kind == 'croton': k.tube([(0, h - .02, 0), (0, h + .14, 0)], .008, 'mt#6a5a3a', n=6)
    elif kind == 'azalea':
        P, N = plants.blob(g, 40, (0, h + .10, 0), (.20, .10, .20), .3); plants.cards(k, P, N, .13, 'fine', g, '#7f9a5a'); P, N = plants.blob(g, 72, (0, h + .13, 0), (.21, .125, .21), 0); [petals(k, q, n_, .021, .012, 5, 'leafy#' + ('d8183e', 'e02c50', 'c81236')[i % 3], .25, .62, 1, seg=2) for i, (q, n_) in enumerate(zip(P, N))]
    elif kind == 'mandarin':
        k.tube([(0, h - .02, 0), (.01, h + .12, 0), (0, h + .30, .01)], .010, 'bark', n=6); P, N = plants.blob(g, 52, (0, h + .34, 0), (.19, .20, .19), .4); plants.cards(k, P, N, .15, 'broad', g, '#9ac06a'); P, N = plants.blob(g, 17, (0, h + .32, 0), (.20, .19, .20), 0); [k.ball(*q, .021, 'gl#e8821c', 10, 7, .9) for q in P]
    elif kind == 'ixora':
        P, N = plants.blob(g, 44, (0, h + .20, 0), (.18, .16, .18), .4); plants.cards(k, P, N, .15, 'broad', g, '#7fa058'); P, N = plants.blob(g, 7, (0, h + .27, 0), (.16, .12, .16), 0); [k.ball(*(q + g.normal(0, .017, 3)), .0085, 'leafy#d23a22', 5, 4) for q in P for _ in range(12)]
    elif kind == 'bleeding':
        P, N = plants.blob(g, 64, (0, h + .14, 0), (.25, .16, .25), .3); plants.cards(k, P, N, .17, 'broad', g, '#a4c86a')
        for i in range(16): a = i * 2.4; r_ = g.uniform(.14, .27); o = np.array([math.cos(a) * r_, h + .16 - .9 * max(0, r_ - .16), math.sin(a) * r_]); [petals(k, o + [g.normal(0, .02), -.025 * j, g.normal(0, .02)], (math.cos(a) * .5, -1, math.sin(a) * .5), .012, .014, 5, 'leafy#f0eee4', .7, .7, 1, seg=2) for j in range(4)]; k.ball(o[0], o[1] - .11, o[2], .005, 'mt#c8242c', 5, 4)
def hangpot(k, c, g, kind, L_):
    """a pot on three wires from a nail, and what spills from it"""
    k.lathe([(.001, -.02), (.070, -.02), (.076, -.012), (.108, .12), (.118, .125), (.120, .145), (.110, .145), (.104, .12)], 'gl#' + c, 22); k.disc(.104, .120, 'mt#4a3b2c', 18); [k.tube([(math.cos(a) * .112, .13, math.sin(a) * .112), (0, .56, 0)], .0016, 'mt#6a6a64', n=3) for a in (.4, 2.5, 4.6)]; k.tube([(0, .56, 0), (0, .62, -.02)], .003, 'iron', n=4)
    def heart(o, d, s, col):
        """a heart-shaped leaf"""
        d = nrm(np.asarray(d, float)); w = nrm(np.cross(d, [.1, 1., .2])); n_ = np.cross(w, d); P = [o, o + d * s * .35 + w * s * .42, o + d * s * .35 - w * s * .42, o + d * s * 1.05, o - d * s * .10 + w * s * .28, o - d * s * .10 - w * s * .28]; k.add(P, [n_ * np.sign(n_[1] + 1e-6)] * 6, np.zeros((6, 2)), [[0, 1, 3], [0, 3, 2], [0, 4, 1], [0, 2, 5]], 'leafy#' + col, lm=0)
    cs = dict(lime=('b4dc4a', 'a0cc3e', 'c8e86a', '8fbc34')).get(kind, ('7fae44', '6a9a38', '94c057', '5a8a30'))
    if kind == 'spider': plantin(k, 'spider', .13, g); return
    for i in range(dict(vines=9, tuft=5).get(kind, 13)):
        a = g.uniform(0, 6.283); L1 = L_ * g.uniform(.45, 1.15); p0 = np.array([math.cos(a) * .10, .15, math.sin(a) * .10]); S = cr([(0, .12, 0), p0 + [0, .03, 0], p0 * [1.7, 0, 1.4] + [0, .10 - L1 * .30, 0], p0 * [1.9, 0, 1.3] + [g.normal(0, .06), .10 - L1, 0]], 5); S[:, 2] = np.maximum(S[:, 2], -.14); k.tube([tuple(q) for q in S], .0022, 'mt#7a9a4a', n=3, caps=False)
        for j in range(3, len(S), 1 if kind != 'vines' else 2): d = np.array([math.cos(a) + g.normal(0, .8), g.uniform(-.8, .5), abs(math.sin(a)) * .5 + g.uniform(.1, .9)]); heart(S[j], d, g.uniform(.045, .075) * (1.15 if kind == 'lime' else 1.), cs[int(g.integers(4))])
    for i in range(22 if kind != 'tuft' else 10): a = g.uniform(0, 6.283); q = g.uniform(.02, .13); heart(np.array([math.cos(a) * q, .15 + .10 * g.random(), math.sin(a) * q]), (math.cos(a), g.uniform(.0, .9), math.sin(a) + .3), g.uniform(.05, .085) * (1.2 if kind == 'lime' else 1.), cs[int(g.integers(4))])
def carvedstool(k):
    m = 'redbox'; k.box(-.16, .225, -.16, .16, .250, .16, m, r=.006); k.box(-.145, .16, -.145, .145, .225, .145, m, r=.004); k.box(-.170, .135, -.170, .170, .160, .170, m, r=.006); k.box(-.150, .05, -.150, .150, .135, .150, m, r=.004); [k.box(sx * .135 - .030, 0, sz * .135 - .030, sx * .135 + .030, .06, sz * .135 + .030, m, r=.010) for sx in (-1, 1) for sz in (-1, 1)]
    for ry in (0, 90, 180, 270):
        with k.at(ry=ry): k.box(-.09, .075, .150, .09, .112, .153, 'mt#4a2418', lm=0); k.box(-.07, .180, .145, .07, .205, .148, 'mt#4a2418', lm=0)
    k.solid((-.17, 0, -.17), (.17, .25, .17))
def trough(k):
    """the little mountain in its trough of grey stone: hollow stones, a yellow pagoda, a bridge, an old man, two at chess, an angler; ferns in its cracks"""
    # the trough: sides that swell and draw in, lobes at its corners, feet
    def ring_(w, d, n=64): t = np.linspace(0, 2 * np.pi, n + 1); e = 5.; c, s = np.cos(t), np.sin(t); r = (np.abs(c) ** e + np.abs(s) ** e) ** (-1 / e); f = 1 - .055 * np.cos(t * 4) ** 8 + .03 * np.sin(t * 2) ** 12; return np.stack([w / 2 * c * r * f, d / 2 * s * r * f], 1)
    prof = [(.80, .74, .035), (.86, .80, .05), (.96, .92, .13), (.93, .88, .20), (1.00, .98, .285), (1.03, 1.02, .30), (1.03, 1.02, .335), (.97, .94, .340), (.93, .88, .300)]; G = np.array([[(x, y, -z) for x, z in ring_(1.02 * a, .50 * b)] for a, b, y in prof]); k.net(G, 'dull#8f8c88', lm=26, two=True); w_ = ring_(1.02 * .93, .50 * .88, 32); k.add([(0, .300, 0)] + [(x, .300, -z) for x, z in w_], [[0, 1, 0]] * 34, np.zeros((34, 2)), [[0, i + 1, i + 2] for i in range(32)], 'pond', lm=0); [k.box(sx * .36 - .06, 0, sz * .17 - .05, sx * .36 + .06, .06, sz * .17 + .05, 'dull#7f7c78', r=.012, lm=0) for sx in (-1, 1) for sz in (-1, 1)]; k.solid((-.54, 0, -.27), (.54, .6, .27)); g = rng(5)
    def stone(cx, cz, y0, h, w, seed, lean=(0, 0), top=.35, bulge=.0):
        q = rng(seed); ph = q.uniform(0, 6.28, 9); u, v = np.meshgrid(np.linspace(0, 1, 31), np.linspace(0, 1, 17)); a = u * 2 * np.pi; r = w * ((1 - v) * 1.0 + v * top + bulge * np.sin(v * np.pi) ** 2) * np.sqrt(np.clip(1 - np.clip((v - .86) / .14, 0, 1) ** 2, 0, 1)); r = r * (1 + .20 * np.sin(a * 2 + ph[0] + v * 3) + .14 * np.sin(a * 3 + ph[1] - v * 7) + .10 * np.sin(a * 5 + ph[2] + v * 13) + .06 * np.sin(a * 9 + ph[3] + v * 23) + .04 * np.sin(a * 14 + ph[4] - v * 31)) + .003; yy = y0 + v * h + .018 * np.sin(a * 3 + ph[5]) * v; P = np.stack([cx + lean[0] * v ** 1.3 + np.cos(a) * r, yy, cz + lean[1] * v - np.sin(a) * r], 2); k.net(P, 'pumice', lm=0, uv=np.stack([u * w * 6.3, v * h], 2))
    stone(.06, -.05, .28, .52, .150, 3, (.02, 0), .95, .10); stone(.15, -.04, .56, .26, .105, 4, (.05, .02), .70, .25); stone(-.04, -.07, .62, .24, .085, 5, (-.03, 0), .6, .2); stone(-.31, -.06, .27, .30, .115, 6, (-.05, 0), .75, .15); stone(-.26, .06, .27, .12, .10, 7, (0, 0), .8); stone(.33, .02, .27, .15, .135, 8, (.02, 0), .8); stone(.02, .10, .27, .10, .16, 9, (0, 0), .85); stone(-.12, .13, .27, .07, .09, 10); stone(.22, .13, .27, .07, .10, 11)
    ye = 'gl#d9a43a'
    with k.at(-.175, .385, .075): k.box(-.034, 0, -.034, .034, .012, .034, ye, lm=0); [k.lathe([(.027 - i * .0026, .012 + i * .036), (.026 - i * .0026, .034 + i * .036), (.040 - i * .0036, .036 + i * .036), (.024 - i * .0026, .048 + i * .036)], ye, 8) for i in range(6)]; k.lathe([(.010, .228), (.012, .236), (.004, .245), (.005, .255), (.001, .268)], ye, 8); k.box(-.006, .014, .0265, .006, .030, .0285, 'mt#5a3a14', lm=0)
    with k.at(-.075, .378, .115): figure(k, 'd8c48a', True)
    with k.at(.075, .365, .125): S = cr([(-.055, .0), (-.03, .030), (0, .040), (.03, .030), (.055, .0)], 3); [k.tube([(x, y_, z) for x, y_ in S], .006, 'gl#c9822a', n=6) for z in (-.014, .014)]; [k.box(x - .004, y_ - .002, -.014, x + .004, y_ + .004, .014, 'gl#b87020', lm=0) for x, y_ in S[::2]]; [k.tube([(x, y_ + .016, z) for x, y_ in S], .0022, 'gl#d9943a', n=4) for z in (-.016, .016)]
    with k.at(.285, .405, .075): figure(k, 'cfb46a', True)
    with k.at(.355, .405, .085, ry=180): figure(k, 'd9c48a', True)
    with k.at(.320, .405, .085): k.box(-.013, 0, -.013, .013, .018, .013, 'mt#8a6a3a', lm=0)
    with k.at(.06, .345, .175): figure(k, 'b8862e', False)
    for x, y_, z, n in ((.02, .60, .06, 7), (-.10, .46, .02, 6), (.24, .66, .02, 6), (-.36, .52, .0, 5), (.38, .42, -.06, 5)): [frond(k, np.array([x, y_, z]), i * 2.4 + x * 9, g.uniform(.08, .15), g, ('7fae44', '94c057', '6a9a38')[i % 3], 6) for i in range(n)]
def figure(k, c, seated):
    m = 'gl#' + c
    if seated: TO.ell(k, (0, .012, .004), (.026, .013, .020), m, 10, 6); TO.ell(k, (0, .034, 0), (.016, .022, .013), m, 10, 7); k.ball(0, .063, .002, .0105, 'gl#e0c49a', 9, 7); TO.ell(k, (0, .054, .011), (.004, .012, .003), 'gl#eceae0', 6, 5)
    else: TO.ell(k, (0, .030, 0), (.013, .032, .011), m, 9, 7); k.ball(0, .070, 0, .010, 'gl#e0c49a', 9, 7); k.lathe([(.022, .072), (.001, .086)], 'mt#8a6a34', 12); k.tube([(.010, .045, .010), (.030, .070, .040), (.050, .085, .075)], .0012, 'mt#6a5a3a', n=3)
for _n in ('tubeu', 'tubev'): M[_n] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp=_n)
M['daylight'] = dict(color='#ffffff', rough=1., emi=(1., .97, .9), lamp='day'); M['transomdark'] = cut('transom', '#2a2624'); M['portrait'] = pic('portrait', .3)
def house(p, parts=None):
    k = Kit(lm=46); [f(k, p) for f in (parts or (the_shell, furnish, the_stairs, the_kitchen, upstairs, the_front, balcony, terrace, roofs))]
    wall = lambda x0, z0, x1, z1, y0, y1, *gaps: [k.solids.append([*a, *b]) for a, b in ([((x0, y0, z0), (x1, y1, z1))] if not gaps else [((u, y0, z0), (v, y1, z1)) for u, v in zip([x0] + [g[1] for g in gaps], [g[0] for g in gaps] + [x1]) if v > u + .01])]
    wall(-W - .3, 0, -W, L + 2.2, 0, H); wall(W, 0, W + .3, L + 2.2, 0, H); wall(-W, -.2, W, 0, 0, H, DR); wall(YARD[2], -3.3, YARD[2] + .3, 0, 0, 3); wall(YARD[0] - .3, -9.6, YARD[0], 0, 0, 3); wall(PASS[2], -9.6, 2.2, -3.1, 0, 3); wall(-W - .3, 10.3, -W, 14.4, 0, 3); wall(W, 10.3, W + .3, 14.4, 0, 3)
    # above: the sides of the house, the walls across it with their doors
    for s_ in (-1, 1): a, b = sorted((s_ * W, s_ * (W + .3))); wall(a, -.2, b, GRAN[3], UP, UH); wall(a, LITTLE[1] - .2, b, GRAN[3], TP, TP + 1.6)
    wall(-W, -.2, W, 0, UP, UH); wall(-W, L, W, L + T, UP, UH, DL); wall(-W, HALL[3], W, GRAN[1], UP, UH, DG); wall(-W, GRAN[3], W, GRAN[3] + .2, UP, UH); wall(-W, LITTLE[1] - .2, W, LITTLE[1], TP, TH); wall(-W, L, W, L + T, TP, TH, DN); wall(-W, HALL[3], W, GRAN[1], TP, TH, DT)
    return k
def made(p):
    """the shapes of a phase, every triangle turned the way its corners face; sheets drawn twice, back to back, are seen from one side each (else the page would show now one light, now the other)"""
    m = house(p).done(); P, N, T = m['P'], m['N'], m['T']; g = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); b = (g * N[T].mean(1)).sum(1) < -1e-9; T[b] = T[b][:, ::-1]
    names = list(m['mats']); two = [i for i, n in enumerate(names) if M[n].get('two') and M[n].get('alpha') != 'cut']; q = np.flatnonzero(np.isin(m['M'], two)); h = np.sort(np.round(P[T[q]] * 2e4).astype(np.int64) @ np.array([1, 1000003, 1009000297]), 1); _, inv, n = np.unique(h, axis=0, return_inverse=True, return_counts=True); twin = q[n[inv.reshape(-1)] > 1]; Mi = m['M'].copy()
    for i in two:
        t = twin[m['M'][twin] == i]
        if len(t): M[names[i] + '1'] = {k_: v for k_, v in M[names[i]].items() if k_ != 'two'}; Mi[t] = len(names); names.append(names[i] + '1')
    m['M'] = Mi; m['mats'] = names; return m
def portals():
    """where the sky comes in from: over the yard (three times, for the long room lives by it) and over its front, the well behind the kitchen, the light over the stair, the open air over the garden and, for the morning sun, its east; the windows of the grandmother's room and of the small one"""
    x0, z0, x1, z1 = YARD; y = [x0, SKY, z0, x1 - x0, 0, 0, 0, 0, z1 - z0]; q = lambda h, z: [h[0], h[2], z, h[1] - h[0], 0, 0, 0, h[3] - h[2], 0]
    return [y, y, y, [x0, FRONT + .10, z1, x1 - x0, 0, 0, 0, SKY - FRONT - .10, 0], [-2.4, TP - .30, GRAN[3] + T, 4.8, 0, 0, 0, 0, 1.05], [ROOFLIGHT[0], TH + .13, ROOFLIGHT[1], ROOFLIGHT[2] - ROOFLIGHT[0], 0, 0, 0, 0, ROOFLIGHT[3] - ROOFLIGHT[1]], [-9, TP + 7.6, 1., 18, 0, 0, 0, 0, 20.1], [9, TP + 2.5, 1., 0, 0, 20.1, 0, 5.1, 0], q(WG, GRAN[3] + T + .01), q(WN, LITTLE[1] - T - .01)]
