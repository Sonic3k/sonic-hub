"""phố Cầu Gỗ, the house behind the shop: a passage beside the shop, a yard open to the sky, the long room, the stair, a corridor past it, the dining room, the rooms upstairs.
Metres; x east, y up, z away from the street; 0, 0, 0: the middle of the long room's front wall, inside, on the floor (its -z is 5° east of north).
What the photographs give (the places the cameras stood in, the lenses and the rooms solved together from the edges they show; the measure is that of a floor tile, 40 cm, and of a wall tile, 25 x 40 cm):
the long room is 3.01 m wide and 8.1 m deep (give or take a tile), 2.9 m to its cornice, the opening at its back 0.84 m, the front doors 2.47 m wide, their leaves 2.18 m high under a row of lights; the stair climbs
seven steps to a post, winds and comes back; the dining room (house_dining.py) is 3.14 m wide at its tiled wall, 3.53 m at its window, 4.9 m deep. How long the corridor between them is, is known to half a metre.
The passage and the yard are drawn from pictures that show pieces of them, their sizes guessed.
A phase: a1995 b1999 c2004 d2008 e2010 f2013 g2018. What stands in the rooms, piece by piece: house_things.py; the pictures they wear: pics.py, pics_more.py, garden_wall.py."""
import sys, os; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from types import SimpleNamespace as NS
from house_things import *; from house_terrace import terrace, roofs; from house_upstairs import upstairs, balcony; from house_dining import the_dining
_floor = floor
def floor(k, r, mat, y=0, holes=(), lm=64, **o): _floor(k, r, mat, y, holes, lm, **o)          # (what stands on it throws its shade there: written down finer than the walls)
W, L, H, BE = 1.505, 8.14, 3.12, 2.92; T = .24; PH = ['a1995', 'b1999', 'c2004', 'd2008', 'e2010', 'f2013', 'g2018']
UP, UH, TP, TH = 3.25, 6.08, 6.25, 8.88                                                      # the first floor and its ceiling, the top floor and its ceiling
HALL = (-W, L + T, W, 11.58); BATH = (-.32, 9.80, W, 11.46); DX, DZ = .175, 1.33; DEND = 16.747        # the stair and the corridor; the small room behind the stair; the dining room's own measures (house_dining.py) stand so much east and south; its window wall
KD = (-1.435, -.405, 0, 2.37)                                                               # the door to the dining room
DR = (-1.21, 1.26, 0, 2.745); LEAF = 2.18; OPEN = (-1.345, -.505, 0, BE); VENT = (.11, .85, 2.46, 2.90); PIL = (3.57, 3.80, .15); GARDEN = (3.86, 7.94, .47, 2.73); VENT2 = (-.11, .63, 1.94, 2.22)
# The two bedrooms toward the street were solved against a width of 3.36 m, before the joints of the floor said 3.01: they keep those numbers, everything in them drawn that much smaller; the yard and the passage too.
Q = W / 1.68; q_ = lambda r: (r[0] * Q, r[1] * Q, UP + r[2] * Q, UP + r[3] * Q)
_DB, _WB, _DL = (-1.43, -.37, .06, 2.42), (.12, 1.21, 1.03, 2.50), (-1.060, -.167, 0, 2.50); DB, WB, DL = q_(_DB), q_(_WB), q_(_DL)      # the door to the balcony, the window beside it, the door to the stair
_up = lambda r, y: (r[0], r[1], y + r[2], y + r[3])
LONG = NS(UP=3.45, UH=3.45 + (UH - UP) / Q, DB=_up(_DB, 3.45), WB=_up(_WB, 3.45), DL=_up(_DL, 3.45), L=L / Q, HALL=(0, (L + T) / Q, 0, 0)); in_long = lambda k: k.at(0, UP - 3.45 * Q, 0, s=Q)
_WN, _DN = (-.62, .62, .95, 2.12), (-1.145, -.345, 0, 2.28); _zl = L - 8.2 * Q; LITTLE = (-W, 5.05 * Q + _zl, W, L); DN = (_DN[0] * Q, _DN[1] * Q, TP, TP + _DN[3] * Q); WN = (_WN[0] * Q, _WN[1] * Q, TP + _WN[2] * Q, TP + _WN[3] * Q)
SMALL = NS(TP=6.47, TH=6.47 + (TH - TP) / Q, LITTLE=(-1.68, 5.05, 1.68, 8.2), WN=_up(_WN, 6.47), DN=_up(_DN, 6.47), HALL=(0, 8.2 + T / Q, 0, 0)); in_small = lambda k: k.at(0, TP - 6.47 * Q, _zl, s=Q)
# The grandmother's room was solved against its own floor (rings of 40 cm): as large as the dining room under it, moved to where that lies; so the garden over it.
_WG, _DG = (-.85, .35, 1.05, 2.45), (-1.12, -.32, 0, 2.28); GRAN = (-1.68 + DX, 10.5 + DZ, 1.68 + DX, 15.5 + DZ); WG = (_WG[0] + DX, _WG[1] + DX, UP + _WG[2], UP + _WG[3]); DG = (_DG[0] + DX, _DG[1] + DX, UP, UP + _DG[3])
GRANS = NS(UP=3.45, UH=3.45 + UH - UP, GRAN=(-1.68, 10.5, 1.68, 15.5), DG=_up(_DG, 3.45), WG=_up(_WG, 3.45), HALL=(0, 0, 0, HALL[3] - DZ)); in_grans = lambda k: k.at(DX, UP - 3.45, DZ)
DT = (-.98, -.18, TP, TP + 2.05); ty = TP - 6.47
ROOF = NS(W=1.68, UP=UP - ty, UH=UH - ty, T=.2, TH=TH - ty, TP=6.47, GRAN=(-1.68, 10.5, 1.68, 15.5), DT=(DT[0] - DX, DT[1] - DX, 6.47, 8.52), WG=(_WG[0], _WG[1], WG[2] - ty, WG[3] - ty), KEND=DEND - DZ, SLAB=3.07 - ty); on_roof = lambda k: k.at(DX, ty, DZ)
_YARD, _PASS = (-1.9, -3.1, 1.9, -.2), (-1.9, -9.6, -.82, -3.1); _zy = -.2 + .2 * Q; YARD = tuple(v * Q + (_zy if i % 2 else 0) for i, v in enumerate(_YARD)); PASS = tuple(v * Q + (_zy if i % 2 else 0) for i, v in enumerate(_PASS))
FRONT, SKY = 6.98 * Q, 8.6 * Q; _by = lambda r: tuple(v / Q for v in r)
FRONTAL = NS(YARD=_YARD, PASS=_PASS, FRONT=6.98, SKY=8.6, DR=_by(DR), DB=_by(DB), WB=_by(WB), UP=UP / Q, UH=UH / Q); in_front = lambda k: k.at(0, 0, _zy, s=Q)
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
ROOFLIGHT = (.20, 8.62, 1.30, 9.58)                                                          # the light over the stair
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
        k.box(-.465, 0, L - .010, W, h, L, g, skip='y', lm=30)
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
    with west(k, -W, L - .12): conduit(k, 1.62, BE); 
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
    e = -.465; X = [e, .20, .84, W]; Y = [1.35, 1.75, 2.15]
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
# ── behind it: the stair, the corridor, the way to the dining room ──
RISE, RUN = UP / 18, .19; LX = .96; S0 = LX - 7 * RUN; TOP = LX - 6 * RUN; ZM = HALL[1] + .71; RISE2 = (TP - UP) / 17; UPX = .05           # a flight is seven steps, four that wind round the post, six; the next storey the same with lower ones. UPX: how far the landings reach to the east past the stair
def reveal2(k, r, y0, y1, mat): x0, z0, x1, z1 = r; face(k, 'S', z0, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'N', z1, x0, x1, mat, y0=y0, y1=y1, lm=30); face(k, 'E', x0, z0, z1, mat, y0=y0, y1=y1, lm=30); face(k, 'W', x1, z0, z1, mat, y0=y0, y1=y1, lm=30)
def the_stairs(k, p):
    """the well of the stair from the ground to the top floor, the corridor beside and behind it. The first flight, its rail, the post and the underside of the second are in the picture of 1/1/2010, the wall with the small
    iron vent behind them too; that the steps wind at the turn follows from the head of the stair, where a wardrobe stood beside the way from door to door (2003); what lies behind the vent is guessed: a washing room"""
    wall = PAINT[p] if stair(p) else 'pt#d9d6c6'; above = 'pt#ede6d2'; x0, z0, x1, z1 = HALL; fl = 'cream40' if new(p) else 'figb'; m = 'speckled#ece6d8'; under = 'pt#dfe0d6' if not new(p) else 'pt#e9ebe6'; bx, bz = BATH[:2]; cl = UP - .13
    floor(k, (x0, L, x1, bz), fl); floor(k, (x0, bz, bx, z1), fl); dz = KD; vt = VENT2
    face(k, 'E', x0, L, z1, wall, y0=0, y1=UP); face(k, 'E', x0, z0, z1, above, y0=UP, y1=TH); face(k, 'W', x1, L, bz, wall, y0=0, y1=UP); face(k, 'W', x1, z0, bz, above, y0=UP, y1=TH)
    face(k, 'N', bz, bx, x1, wall, [vt] if stair(p) else [], y0=0, y1=UP); face(k, 'N', bz, UPX, x1, above, y0=UP, y1=TH); face(k, 'W', bx, bz, z1, wall, [(10.42, 11.12, 0, 1.98)], y0=0, y1=UP); face(k, 'W', UPX, bz, z1, above, y0=UP, y1=TH)
    floor(k, (dz[0], z1, dz[1], GRAN[1]), 'cream40' if new(p) else 'figb', .001, lm=40); k.box(x0 - .1, -.06, z1 - .02, x1, -.01, GRAN[1] + .02, 'dull', lm=0)
    face(k, 'N', z1, x0, bx, wall, [dz], y0=0, y1=UP); face(k, 'N', z1, x0, UPX, above, [DG, DT], y0=UP, y1=TH)
    reveal(k, 'x', z1, GRAN[1], dz, wall); ceil(k, (x0, z0, x1, bz), 'pt#efece2', TH, [ROOFLIGHT]); ceil(k, (x0, bz, UPX, z1), 'pt#efece2', TH); r_ = ROOFLIGHT; k.quad((r_[0], TH + .12, r_[1]), (r_[2], TH + .12, r_[1]), (r_[2], TH + .12, r_[3]), (r_[0], TH + .12, r_[3]), 'glass', lm=0); reveal2(k, r_, TH, TH + .12, 'pt#efece2')
    if stair(p): reveal(k, 'x', bz, bz + .12, vt, wall); pq(k, vt[1], vt[2], vt[0], vt[3], bz + .05, 'ventiron', lm=0); k.quad((vt[1], vt[2], bz + .119), (vt[0], vt[2], bz + .119), (vt[0], vt[3], bz + .119), (vt[1], vt[3], bz + .119), 'mt#0d0e0d', lm=0); face(k, 'S', z0, x0, x1, wall, y0=H, y1=UP)
    else: face(k, 'S', z0, x0, x1, wall, [OPEN, VENT], y1=UP)
    face(k, 'S', z0, x0, x1, above, [DL, DN], y0=UP, y1=TH)
    # over the way in: a beam on a pilaster, as the pictures of 2004 have it; the door of the washing room is guessed
    face(k, 'N', bz, x0 + .15, bx, wall, y0=2.93, y1=cl, lm=30); face(k, 'S', bz + .15, x0, bx, wall, y0=2.93, y1=cl, lm=30); k.box(x0, 2.928, bz, bx, 2.93, bz + .15, wall, skip='xXY', lm=30); face(k, 'E', x0 + .15, bz, bz + .15, wall, y0=0, y1=cl, lm=34); face(k, 'N', bz, x0, x0 + .15, wall, y0=0, y1=cl, lm=34); face(k, 'S', bz + .15, x0, x0 + .15, wall, y0=0, y1=2.93, lm=34); k.solid((x0, 0, bz), (x0 + .15, cl, bz + .15))
    with k.at(bx + .045, 0, 11.12, ry=90): k.box(0, 0, -.06, .035, 1.98, .045, 'pl#d9dcd8', r=.003); k.box(.665, 0, -.06, .70, 1.98, .045, 'pl#d9dcd8', r=.003); k.box(0, 1.945, -.06, .70, 1.98, .045, 'pl#d9dcd8', r=.003); k.box(.035, .02, -.02, .665, 1.945, .01, 'pl#c9d2d0', r=.004); [k.box(.10, a, .01, .60, b, .016, 'pl#dfe4e2', r=.004, lm=0) for a, b in ((.12, .82), (.94, 1.84))]; k.ball(.62, .98, .035, .024, 'steelm', 12, 8)
    k.solid((bx, 0, bz), (x1, cl, z1))
    zf0, zf1 = z0 - .003, z0 + .67; zb0, zb1 = z0 + .75, bz + .003                              # the two flights
    def flight(xa, ya, n, d, z0_, z1_, r=RISE):
        """n steps up from (xa, ya) toward d (+1 east, -1 west): treads of speckled stone with a round nose, a smooth slab under them"""
        P = [(xa, ya)]
        for i in range(n): P += [(xa + d * i * RUN, ya + (i + 1) * r), (xa + d * (i + 1) * RUN, ya + (i + 1) * r)]
        P += [(xa + d * n * RUN, ya + n * r - .20)] + ([(xa + d * RUN * .9, 0)] if ya == 0 else [(xa, ya - .20)])
        with k.at(0, 0, z1_, rx=-90): k.extrude(P, 0, z1_ - z0_, under, lm=30, bottom=True)
        for i in range(n): x_ = xa + d * i * RUN; k.box(x_ - d * .022, ya + (i + 1) * r - .032, z0_ - .001, x_ + d * RUN, ya + (i + 1) * r + .002, z1_ + .012, m, r=.010, lm=30); k.box(min(x_, x_ + d * .004), ya + i * r + .002, z0_, max(x_, x_ + d * .004), ya + (i + 1) * r - .032, z1_, 'speckled#d8d0be', skip='yYzZ', lm=30)
    def winding(ya, r):
        """four steps round the post, from the one flight into the other"""
        w = x1 - LX; Q_ = [[(LX, ZM), (LX, zf0), (x1, zf0), (x1, ZM - w)], [(LX, ZM), (x1, ZM - w), (x1, ZM)], [(LX, ZM), (x1, ZM), (x1, ZM + w)], [(LX, ZM), (x1, ZM + w), (x1, zb1), (LX, zb1)]]
        for i, q in enumerate(Q_): y = ya + (i + 1) * r; k.extrude(q, y - r - .17 if i else y - r - .02, y - .032, 'speckled#d8d0be', lm=30, top=False, side='speckled#d8d0be'); k.extrude(q, y - .032, y, m, lm=30); k.extrude(q, y - r - .172, y - r - .17, under, lm=24, top=False, bottom=True)
    flight(S0, 0, 7, 1, zf0, zf1); winding(7 * RISE, RISE); flight(LX, 11 * RISE, 6, -1, zb0, zb1)
    flight(TOP, UP, 6, 1, zf0, zf1, RISE2); winding(UP + 6 * RISE2, RISE2); flight(LX, UP + 10 * RISE2, 6, -1, zb0, zb1, RISE2)
    # the two landings at the head of the flights, and what lies past them before the grandmother's door and the garden's
    for y, t in ((UP, 'figg'), (TP, 'figb')):
        k.box(x0, y - .13, z0 - T, TOP + .001, y - .004, bz, under, skip='xzZY'); k.box(x0, y - .13, bz, bx if y == UP else UPX, y - .004, z1, under, skip='xzZY'); k.box(TOP - .02, y - .205, z0, TOP + .010, y, bz, m, r=.006, lm=30); floor(k, (x0, z0 - T, TOP, bz), t, y, lm=50); floor(k, (x0, bz, UPX, GRAN[1]), t, y, lm=50)
        k.box(TOP, y - .205, bz - .010, UPX, y, bz + .02, m, r=.006, lm=30)
    def rail(a, b, zz):
        """a rail of dark wood on cream iron: two level bars that climb with it, an upright on every tread, lozenge and curls by turns"""
        (xa, ya), (xb, yb) = a, b; n = max(1, int(round(abs(xb - xa) / RUN))); c = 'mt#e6dcc0'
        for i in range(n): u = (i + .5) / n; xc, yc = xa + (xb - xa) * u, ya + (yb - ya) * u; pq(k, xc - .090, yc + .10, xc + .090, yc + .715, zz, 'baluster_b' if i % 2 else 'baluster_a', lm=0)
        for y in (.10, .715): beam(k, (xa, ya + y, zz), (xb, yb + y, zz), .007, .024, c, lm=0)
        q = nrm(np.array([xb - xa, yb - ya, 0])); beam(k, (xa - q[0] * .03, ya + .875 - q[1] * .03, zz), (xb + q[0] * .03, yb + .875 + q[1] * .03, zz), .062, .074, 'doorw', r=.022, lm=0)
    za, zb = zf1 + .022, zb0 - .022; rail((S0 + .05, RISE * .8), (LX, 8 * RISE), zf1 + .035); rail((LX, 11.6 * RISE), (TOP + .02, UP), zb); rail((TOP + .05, UP + RISE2 * .8), (LX, UP + 7 * RISE2), za); rail((LX, UP + 10.6 * RISE2), (TOP + .02, TP), zb)
    post = lambda x, y0, y1: (k.box(x - .036, y0, zf1, x + .036, y1, zf1 + .07, 'doorw', r=.012, grain='y'), k.ball(x, y1 + .02, zf1 + .035, .044, 'doorw', 14, 9, .8))
    post(S0 + .02, 0, 1.12); post(LX + .035, 7 * RISE, 12 * RISE + .98); post(TOP + .02, UP - .1, UP + 1.0); post(LX + .035, UP + 6 * RISE2, UP + 11 * RISE2 + .98); post(TOP + .02, TP - .1, TP + 1.0)
    # rails that guard the landings: on the top floor where the last flight but one goes by under it; on both the short piece beside the last flight
    c = 'mt#e6dcc0'
    def guard(n, w):
        [pq(k, .010 + i * w, .10, .010 + (i + .94) * w, .715, 0, 'baluster_b' if i % 2 else 'baluster_a', lm=0) for i in range(n)]; [k.box(0, y - .004, -.011, n * w, y + .004, .011, c, lm=0) for y in (.10, .715)]; k.box(-.02, .84, -.034, n * w + .02, .91, .034, 'doorw', r=.022, lm=0, grain='x')
    with k.at(TOP - .010, TP, zf0, ry=-90): guard(3, .220)
    for y in (UP, TP):
        with k.at(TOP + .02, y, bz + .02): guard(2, .195)
        k.solid((TOP, y, bz - .02), (UPX, y + 1., bz + .05))
    k.solid((S0, 0, zf0), (x1, .02, zf0 + .001)); k.solid((S0 + RUN * 3, 0, zf1), (LX + .07, 3.0, zb0)); k.solid((TOP + .02, 2.5, zf1), (LX + .07, TP + .9, zb0)); k.solid((.25, 0, zb0), (x1, 1.0, bz)); k.solid((TOP - .03, TP, z0), (TOP + .02, TP + 1., zf1 + .06)); [k.solid((UPX, y, bz), (x1, y + 2.4, z1)) for y in (UP, TP)]
    with k.at(-.95, cl, 9.02): k.lathe([(.001, -.055), (.05, -.050), (.085, -.030), (.095, -.012), (.10, -.010), (.10, 0)], 'gl#b89a5a' if not new(p) else 'gl#e6e8e6', 24)
    k.tube([(-.95, cl - .006, 8.9), (-.95, cl - .006, 8.46), (x0 + .02, cl - .006, 8.46)], .008, 'pl#d2d2c6', n=5)
    with west(k, x0, 9.22): conduit(k, 1.46, cl)
    k.tube([(x0 + .10, 0, 11.60), (x0 + .075, .9, 11.24), (x0 + .050, 1.75, 10.92), (x0 + .040, 2.10, 10.79), (x0 + .040, 2.32, 10.71), (x0 + .040, 2.44, 10.66)], [.015, .016, .017, .022, .034, .026], 'mt#3a2a22', n=9)       # a pole stood against the wall, its thick end up (2010, 2013)
    if new(p):
        with k.at(x0 + .060, .555, 10.42, ry=90, rx=-7): roundtop(k)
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
# ── the yard and the way in ──
def the_front(k, p):
    """(k stands in the old measure: in_front; what grows in the yard is as large as it is: greens)"""
    F = FRONTAL; YARD, PASS, FRONT, SKY, DR, DB, WB = F.YARD, F.PASS, F.FRONT, F.SKY, F.DR, F.DB, F.WB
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
def shoerack(k):
    """a rack of iron and boards along the passage, shoes in rows"""
    [k.box(x - .010, 0, z - .010, x + .010, 1.02, z + .010, 'mt#3a3c3e', lm=0) for x in (-.42, .42) for z in (.02, .24)]; cs = ('2a2422', '4a2f24', 'b8b4a8', '1f2a3a', '6a2a2e', '3a3a38', '8a7a5a')
    for j, y in enumerate((.10, .38, .66, .96)): k.box(-.43, y, .01, .43, y + .014, .25, 'mt#6a5a48', lm=0); [sandals(k, -.29 + i * .29, y + .014, .13, cs[(i + j * 3) % 7], 180) for i in range(3) if (i + j) % 4 != 3]
    k.solid((-.43, 0, 0), (.43, 1.0, .25))
def greens(k, p):
    """what grew in the yard. From the photographs of February 2019: the corner opposite the doors full of pots, a rockery in a stone trough, creepers in hanging pots; in the ones through the glass of 2012 the tall clump stands there already; before that a few pots are guessed"""
    g = rng(7); at = lambda x, y, z, **o: k.at(x * Q, y * Q, z * Q + _zy, **o)          # (places by the yard's old measure, things by their own)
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
    k = Kit(lm=46)
    def dining(k, p):
        with k.at(DX, 0, DZ): the_dining(k, p, sys.modules[__name__], PAINT[p] if p >= 'e' else 'pt#dfe0b4')
    def front(k, p):
        with in_front(k): the_front(k, p); balcony(k, p, FRONTAL)
    [f_(k, p) for f_ in (parts or (the_shell, furnish, the_stairs, dining, upstairs, front, greens, terrace, roofs))]
    wall = lambda x0, z0, x1, z1, y0, y1, *gaps: [k.solids.append([*a, *b]) for a, b in ([((x0, y0, z0), (x1, y1, z1))] if not gaps else [((u, y0, z0), (v, y1, z1)) for u, v in zip([x0] + [g[1] for g in gaps], [g[0] for g in gaps] + [x1]) if v > u + .01])]
    wall(-W - .3, 0, -W, DEND + .3, 0, H); wall(W, 0, W + .3, GRAN[1], 0, H); wall(-W, -.2, W, 0, 0, H, DR); wall(YARD[2], -3.0, YARD[2] + .3, 0, 0, 3); wall(YARD[0] - .3, PASS[1], YARD[0], 0, 0, 3); wall(PASS[2], PASS[1], 2.2, YARD[1], 0, 3)
    # above: the sides of the house, the walls across it with their doors
    for s_ in (-1, 1):
        a, b = sorted((s_ * W, s_ * (W + .3))); wall(a, -.2, b, HALL[3], UP, UH); wall(a, LITTLE[1] - .2, b, HALL[3], TP, TP + 1.6)
    wall(GRAN[0] - .3, HALL[3], GRAN[0], GRAN[3], UP, TP + 1.6); wall(GRAN[2], HALL[3], GRAN[2] + .3, GRAN[3], UP, TP + 1.6)
    wall(-W, -.2, W, 0, UP, UH); wall(-W, L, W, L + T, UP, UH, DL); wall(-W, HALL[3], GRAN[2], GRAN[1], UP, UH, DG); wall(GRAN[0], GRAN[3], GRAN[2], GRAN[3] + .2, UP, UH); wall(-W, LITTLE[1] - .2, W, LITTLE[1], TP, TH); wall(-W, L, W, L + T, TP, TH, DN); wall(-W, HALL[3], GRAN[2], GRAN[1], TP, TH, DT)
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
    return [y, y, y, [x0, FRONT + .10, z1, x1 - x0, 0, 0, 0, SKY - FRONT - .10, 0], [-2.4 + DX, TP - .30, DEND + .24, 5.0, 0, 0, 0, 0, 1.09], [ROOFLIGHT[0], TH + .13, ROOFLIGHT[1], ROOFLIGHT[2] - ROOFLIGHT[0], 0, 0, 0, 0, ROOFLIGHT[3] - ROOFLIGHT[1]], [-9, TP + 7.6, 1., 18, 0, 0, 0, 0, 20.1], [9, TP + 2.5, 1., 0, 0, 20.1, 0, 5.1, 0], q(WG, GRAN[3] + .21), q(WN, LITTLE[1] - .19)]
