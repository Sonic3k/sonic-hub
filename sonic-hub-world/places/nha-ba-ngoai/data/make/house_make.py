"""phố Cầu Gỗ, the house behind the shop: a passage beside the shop, a yard open to the sky, the long room, the stair, a corridor past it, the dining room, the rooms upstairs.
Metres; x east, y up, z away from the street; 0, 0, 0: the middle of the long room's front wall, inside, on the floor (its -z is 5° east of north).
What the photographs give (the places the cameras stood in, the lenses and the rooms solved together from the edges they show; the measure is that of a floor tile, 40 cm, and of a wall tile, 25 x 40 cm):
the long room is 3.01 m wide and 8.07 m deep, 3.05 m to the foot of its cornice, the opening at its back 0.84 m, the front doors 2.44 m wide with their frame, their leaves 2.36 m high under a row of lights; the stair
climbs eight steps to a post, winds and comes back; the dining room (house_dining.py) is 3.14 m wide at its tiled wall, 3.53 m at its window, 4.9 m deep. How long the corridor between them is, is known to half a metre.
The passage and the yard are drawn from pictures that show pieces of them, their sizes guessed.
A phase: a1995 b1999 c2004 d2008 e2010 f2013 g2018. What stands in the long room, phase by phase: house_long.py; the pieces themselves: house_set.py, house_things.py; the pictures they wear: pics.py, pics_more.py, pics_set.py, garden_wall.py."""
import sys, os; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from types import SimpleNamespace as NS
from house_things import *; from house_terrace import terrace, roofs; from house_upstairs import upstairs, balcony; from house_dining import the_dining; from house_long import furnish as the_furniture; from house_yard19 import *
_floor = floor
def floor(k, r, mat, y=0, holes=(), lm=64, **o): _floor(k, r, mat, y, holes, lm, **o)          # (what stands on it throws its shade there: written down finer than the walls)
W, L, H, BE = 1.505, 8.07, 3.25, 3.05; T = .24; PH = ['a1995', 'b1999', 'c2004', 'd2008', 'e2010', 'f2013', 'g2018']
UP, UH, TP, TH = 3.40, 6.23, 6.40, 9.03                                                      # the first floor and its ceiling, the top floor and its ceiling
HALL = (-W, L + T, W, 11.92); BATH = (-.29, 9.73, W, 11.80); DX, DZ = .20, 1.67; DEND = 17.087        # the stair and the corridor; the small room behind the stair; the dining room's own measures (house_dining.py) stand so much east and south; its window wall
KD = (-1.410, -.380, 0, 2.39)                                                               # the door to the dining room
DR = (-1.14, 1.234, 0, 2.92); LEAF = 2.37; OPEN = (-1.345, -.500, 0, BE); VENT = (.103, .840, 2.575, 3.045); PIL = (3.55, 3.78, .154); GARDEN = (4.67, 7.86, .49, 2.86); VENT2 = (-.07, .66, 1.92, 2.20)
# The two bedrooms toward the street were solved against a width of 3.36 m, before the joints of the floor said 3.01: they keep those numbers, everything in them drawn that much smaller; the yard and the passage too.
Q = W / 1.68; q_ = lambda r: (r[0] * Q, r[1] * Q, UP + r[2] * Q, UP + r[3] * Q)
_DB, _WB, _DL = (-1.43, -.37, .06, 2.42), (.12, 1.21, 1.03, 2.50), (-1.060, -.167, 0, 2.50); DB, WB, DL = q_(_DB), q_(_WB), q_(_DL)      # the door to the balcony, the window beside it, the door to the stair
_up = lambda r, y: (r[0], r[1], y + r[2], y + r[3])
LONG = NS(UP=3.45, UH=3.45 + (UH - UP) / Q, DB=_up(_DB, 3.45), WB=_up(_WB, 3.45), DL=_up(_DL, 3.45), L=L / Q, HALL=(0, (L + T) / Q, 0, 0)); in_long = lambda k: k.at(0, UP - 3.45 * Q, 0, s=Q)
_WN, _DN = (-.62, .62, .95, 2.12), (-1.145, -.345, 0, 2.28); _zl = L - 8.2 * Q; LITTLE = (-W, 5.05 * Q + _zl, W, L); DN = (_DN[0] * Q, _DN[1] * Q, TP, TP + _DN[3] * Q); WN = (_WN[0] * Q, _WN[1] * Q, TP + _WN[2] * Q, TP + _WN[3] * Q)
SMALL = NS(TP=6.47, TH=6.47 + (TH - TP) / Q, LITTLE=(-1.68, 5.05, 1.68, 8.2), WN=_up(_WN, 6.47), DN=_up(_DN, 6.47), HALL=(0, 8.2 + T / Q, 0, 0)); in_small = lambda k: k.at(0, TP - 6.47 * Q, _zl, s=Q)
# The grandmother's room was solved against its own floor (rings of 40 cm): as large as the dining room under it, moved to where that lies; so the garden over it.
_WG, _DG = (-.94, .35, .92, 2.45), (-1.12, -.32, 0, 2.28); GRAN = (-1.68 + DX, 10.5 + DZ, 1.68 + DX, 15.5 + DZ); WG = (_WG[0] + DX, _WG[1] + DX, UP + _WG[2], UP + _WG[3]); DG = (_DG[0] + DX, _DG[1] + DX, UP, UP + _DG[3])
GRANS = NS(UP=3.45, UH=3.45 + UH - UP, GRAN=(-1.68, 10.5, 1.68, 15.5), DG=_up(_DG, 3.45), WG=_up(_WG, 3.45), HALL=(0, 0, 0, HALL[3] - DZ)); in_grans = lambda k: k.at(DX, UP - 3.45, DZ)
DT = (-.98, -.18, TP, TP + 2.05); ty = TP - 6.47
ROOF = NS(W=1.68, UP=UP - ty, UH=UH - ty, T=.2, TH=TH - ty, TP=6.47, GRAN=(-1.68, 10.5, 1.68, 15.5), DT=(DT[0] - DX, DT[1] - DX, 6.47, 8.52), WG=(_WG[0], _WG[1], WG[2] - ty, WG[3] - ty), KEND=DEND - DZ, SLAB=3.24 - ty); on_roof = lambda k: k.at(DX, ty, DZ)
# The yard: its north wall 2.07 m from the passage to the corner, 2.6 m from the doors; solved from three photographs of February 2019 by the joints of its floor (tiles of 20 cm). It is as wide as the long room.
_YARD, _PASS = (-1.68, -3.1, 1.724, -.2), (-1.68, -9.6, -.59, -3.1); _zy = -.2 + .2 * Q; YARD = tuple(v * Q + (_zy if i % 2 else 0) for i, v in enumerate(_YARD)); PASS = tuple(v * Q + (_zy if i % 2 else 0) for i, v in enumerate(_PASS))
FRONT, SKY = 6.90, 8.50; _by = lambda r: tuple(v / Q for v in r)
FRONTAL = NS(YARD=_YARD, PASS=_PASS, FRONT=FRONT / Q, SKY=SKY / Q, DR=_by(DR), DB=_by(DB), WB=_by(WB), UP=UP / Q, UH=UH / Q); in_front = lambda k: k.at(0, 0, _zy, s=Q)
wood = lambda m, c, r=.24: dict(map=m, color=c, tile=[1.2, .6], rough=r)
M.update(plants.MATS)
M.update({'pt': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), 'lime': dict(map='limewash', nmap='paint_n', color='#ffffff', tile=[2.6, 2.6], rough=.9, nk=.3), 'cast': dict(map='roughcast', nmap='roughcast_n', color='#ffffff', tile=[1.7, 1.7], rough=.95, nk=1.), 'stonefl': dict(map='stonefloor', color='#ffffff', tile=[1.2, 1.2], rough=.30), 'cream40': dict(map='creamtile40', color='#ffffff', tile=[1.2, 1.2], rough=.15),
 'figg': dict(map='fig_green', color='#ffffff', tile=[.4, .4], rough=.30), 'figb': dict(map='fig_brown', color='#ffffff', tile=[.4, .4], rough=.30), 'garden': pic('garden', .34), 'mould': pic('mould', .95), 'lace': pic('lace', .7), 'laceplain': pic('laceplain', .7), 'doily': cut('doily', r=.9), 'bedcloth': dict(map='bedcloth', color='#ffffff', tile=[1.3, 1.3], rough=.95), 'greenfl': dict(M['greenfl'], tile=[.9, .9]) if 'greenfl' in M else dict(color='#8fa08a', rough=.95), 'pearl': dict(map='pearl', color='#ffffff', tile=[.50, .50], rough=.07),
 'doorscroll': cut('doorscroll'), 'transom': cut('transom'), 'baluster_a': cut('baluster_a'), 'baluster_b': cut('baluster_b'), 'grille': cut('grille'), 'grilledark': cut('grille', '#2f2a28'), 'ventiron': cut('ventiron', '#4a4440'), 'fret': cut('fret', '#6a4a42', .3), 'altarfret': cut('altarfret', '#4a322e', .26), 'keyfrieze': cut('keyfrieze', '#4a322e', .26), 'bracket': cut('bracket', '#4a322e', .26), 'flaking': dict(cut('flaking', r=.95), two=False), 'collage': pic('collage', .2), 'pairframe': pic('pairframe', .2), 'rockart': pic('rockart', .3), 'sketch': pic('sketch', .3), 'yardcement': dict(map='yardcement', color='#ffffff', nmap='concrete_n', tile=[2., 2.], rough=.88, nk=.4), 'yardtile': dict(map='yardtile', color='#ffffff', tile=[1., 1.], rough=.42), 
 **{n: pic(n, .4) for n in ('lotus', 'bonsai', 'bankcal', 'officecal', 'tetcard')}, **{f'stitch_{i}': pic(f'stitch_{i}', .35) for i in range(4)},
 'win98': dict(map='win98', color='#000000', emap='win98', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.15), 'dvd': dict(map='dvd', color='#000000', emap='dvd', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.12),
 'doorw': wood('redwood', '#719ec8', .30), 'sofaw': wood('sofa', '#66a0ff', .22), 'blackw': wood('sofa', '#4f93f4', .20), 'darkw': wood('sofa', '#507cd2', .28), 'brownw': wood('mahogany', '#ffffff', .30), 'redbox': wood('redwood', '#d8b0a0', .28), 'pinew': wood('pine', '#ffc886', .34), 
 'navy': dict(map='sofacloth', color='#ffffff', nmap='weave_n', tile=[.6, .6], rough=.95, nk=.5), 'sofaback': dict(map='sofaback', color='#ffffff', nmap='weave_n', tile=[1, 1], clamp=True, rough=.95), 'terry': dict(map='terry', color='#ffffff', tile=[.12, .12], rough=1.), 'silk': dict(color='#ffffff', rough=.42, two=True), 'tinsel': dict(color='#ffffff', rough=.16, metal=.8, two=True), 'cello': dict(color='#f2f4f6', rough=.06, opacity=.16, two=True, gflag=2, shine=1), 'cellolit': dict(color='#f8fafc', rough=.10, opacity=.55, two=True, shade=True, thin=.5), 'bag': dict(color='#e6e9ea', rough=.35, opacity=.62, two=True, shade=True, thin=.6),
 'lichen': dict(map='lichen', color='#ffffff', tile=[.24, .24], rough=.95), 'crackle': dict(map='crackle', color='#ffffff', tile=[.46, .23], rough=.18), 'bluewhite': dict(map='bluewhite', color='#ffffff', tile=[.62, .31], rough=.12), 'speckled': dict(map='speckled', color='#ffffff', tile=[.5, .5], rough=.16), 'pumice': dict(map='pumice', color='#ffffff', tile=[.30, .30], rough=.98), 'pond': dict(color='#20281f', rough=.05),
 'frost': dict(color='#dfe8e6', rough=.35, opacity=.72, two=True, shade=True, thin=.62), 'dull': dict(map='concrete', nmap='concrete_n', color='#c9c4ba', tile=[1.6, 1.6], rough=.95, nk=.7), 'weave': dict(map='cloth', color='#ffffff', tile=[.12, .12], rough=.95), 'glassjar': dict(color='#dfe8ea', rough=.05, opacity=.22, two=True, gflag=2, shine=1)})
ROOFLIGHT = (.20, 8.62, 1.30, 9.58)                                                          # the light over the stair
PAINT = dict(a1995='pt#f2e8c8', b1999='pt#f2e8c8', c2004='pt#efe5c0', d2008='pt#e9e3c6', e2010='pt#e7eec6', f2013='pt#f1f1ec', g2018='pt#edede6')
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
        k.box(-.47, 0, L - .010, W, h, L, g, skip='y', lm=30)
        k.quad((W - .004, .115, 1.95), (W - .004, .115, 3.35), (W - .004, .72, 3.35), (W - .004, .72, 1.95), 'flaking', [[0, .06], [.62, .06], [.62, .85], [0, .85]], 30)      # where the damp lifted the paint again, under the mirror
        k.quad((DR[1] + .04, .115, .004), (W, .115, .004), (W, .62, .004), (DR[1] + .04, .62, .004), 'flaking', [[.2, .06], [.32, .06], [.32, .9], [.2, .9]], 30)
    if 'b' <= p < 'e':                                                                    # the garden, from the pilaster to the corner, until the works of 2009
        a, b, y0, y1 = GARDEN; x = W - .012; k.quad((x, y0, a), (x, y0, b), (x, y1, b), (x, y1, a), 'garden', [[0, 0], [1, 0], [1, 1], [0, 1]], 40); fr = 'mt#6a6458' if gone else 'mt#7f8588'
        for q in ((y0 - .016, y0 + .002, a - .012, b + .012), (y1 - .002, y1 + .016, a - .012, b + .012), (y0, y1, a - .014, a + .002), (y0, y1, b - .002, b + .014)): k.box(W - .020, q[0], q[2], W, q[1], q[3], fr, lm=0)
        if not gone: k.quad((W - .004, 0, 6.75), (W - .004, 0, L), (W - .004, y0 - .01, L), (W - .004, y0 - .01, 6.75), 'mould', [[.70, 0], [1, 0], [1, 1], [.70, 1]], 40)
        if gone:
            k.quad((W - .004, 0, z1), (W - .004, 0, L), (W - .004, y0 - .01, L), (W - .004, y0 - .01, z1), 'mould', [[0, 0], [1, 0], [1, 1], [0, 1]], 40)
            k.quad((W - .002, .55, L - .004), (W - .62, .55, L - .004), (W - .62, 3.0, L - .004), (W - .002, 3.0, L - .004), 'stains', [[0, 0], [1, 0], [1, 1], [0, 1]], 30)
            k.quad((W - .0025, 2.868, 6.10), (W - .0025, 2.868, L - .002), (W - .0025, BE, L - .002), (W - .0025, BE, 6.10), 'stains', [[.0, .30], [1, .30], [1, .42], [.0, .42]], 30); k.tube([(W - .03, 3.040, L - .012), (.84, 3.018, L - .012), (.1, 2.985, L - .012), (OPEN[1] - .02, 2.965, L - .012)], .0018, 'black', n=4)      # (damp over the garden; a wire along the wall)
            k.cyl((W - .025, 0, L - .025), (W - .025, BE, L - .025), .012, 'pl#dcdccc', n=8); k.box(W - .05, 1.92, L - .055, W - .004, 1.96, L - .004, 'rust', lm=0)
    frontdoors(k, DR, LEAF, west=stair(p))                                                # (since the sofa set stands by the eastern wall one comes in by the western pair: 14/11/2010)
    # what is electric on the walls
    with west(k, -W, L - .12): conduit(k, 1.62 if not stair(p) else 1.90, BE, sock=not stair(p))
    with west(k, -W, 1.05): conduit(k, 1.92, BE - .02, sock=False)
    if stair(p):
        with east(k, W, 7.74): conduit(k, 1.16, BE)
        k.tube([tuple(q) for q in cr([(W - .02, 1.12, 7.74), (W - .07, 1.02, 7.82), (W - .16, .82, 7.94), (W - .28, .70, 7.98)], 4)], .003, 'black', n=5)
    else:
        with east(k, W, .62): conduit(k, 1.50, BE)
def vent(k):
    """the opening over the passage's head: rods 12 cm apart, one across the middle, scrolls at its western end"""
    a0, a1, y0, y1 = VENT; z = L + .056; [k.cyl((x, y0, z), (x, y1, z), .0065, 'rust', n=6, caps=False) for x in np.arange(6) * .119 + .226 if x < a1]; k.box(a0, 2.814, z - .009, a1, 2.828, z - .003, 'rust', lm=0); k.box(a0, y1 - .020, z - .009, a1, y1 - .008, z - .003, 'rust', lm=0)
    curl = lambda x, y, r, sx, sy: [(x + sx * r * (1 - t / 9.5) * math.cos(t), y + sy * r * (1 - t / 9.5) * math.sin(t), z) for t in np.linspace(0, 6.6, 15)]
    for sx in (-1, 1):
        for sy, h in ((1, 2.8), (-1, 2.8)): k.tube([(.226 + sx * .010, 2.821 + sy * .012, z)] + curl(.226 + sx * .036, 2.821 + sy * .058, .030, -sx, sy), .0042, 'rust', n=4, caps=False); k.tube([(.226 + sx * .008, 2.821 + sy * .100, z)] + curl(.226 + sx * .030, 2.821 + sy * .132, .023, -sx, -sy), .0038, 'rust', n=4, caps=False)
def stepped(k, wall):
    """since the end of 2009: the wall under the stair cut down to three steps"""
    e = -.47; X = [e, .19, .83, W]; Y = [1.34, 1.74, 2.14]
    for i in range(3):
        x0, x1, y = X[i], X[i + 1], Y[i]; face(k, 'N', L, x0, x1, wall, y1=y); face(k, 'S', L + .12, x0, x1, wall, y1=y); k.box(x0, y - .001, L, x1, y, L + .12, wall, skip='y'); face(k, 'W', x0, L, L + .12, wall, y0=0 if not i else Y[i - 1], y1=y)
    k.solid((e, 0, L), (W, 2.1, L + .12))
# ── behind it: the stair, the corridor, the way to the dining room ──
RISE, RUN = UP / 18, .20; LX = .96; S0 = LX - 8 * RUN; TOP, TOP2 = LX - 5 * RUN, LX - 6 * RUN; ZM = HALL[1] + .71; RISE2 = (TP - UP) / 16; UPX = .05           # eight steps, four that wind round the post, five; to the next storey five, four, six. TOP, TOP2: where the two landings end; UPX: how far they reach to the east past the stair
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
    zf0, zf1 = z0 - .003, z0 + .65; zb0, zb1 = z0 + .77, bz + .003                              # the two flights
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
    flight(S0, 0, 8, 1, zf0, zf1); winding(8 * RISE, RISE); flight(LX, 12 * RISE, 5, -1, zb0, zb1)
    flight(TOP, UP, 5, 1, zf0, zf1, RISE2); winding(UP + 5 * RISE2, RISE2); flight(LX, UP + 9 * RISE2, 6, -1, zb0, zb1, RISE2)
    # the two landings at the head of the flights, and what lies past them before the grandmother's door and the garden's
    for y, t, e in ((UP, 'figg', TOP), (TP, 'figb', TOP2)):
        k.box(x0, y - .13, z0 - T, e + .001, y - .004, bz, under, skip='xzZY'); k.box(x0, y - .13, bz, bx if y == UP else UPX, y - .004, z1, under, skip='xzZY'); k.box(e - .02, y - .205, z0, e + .010, y, bz, m, r=.006, lm=30); floor(k, (x0, z0 - T, e, bz), t, y, lm=50); floor(k, (x0, bz, UPX, GRAN[1]), t, y, lm=50)
        k.box(e, y - .205, bz - .010, UPX, y, bz + .02, m, r=.006, lm=30)
    def rail(a, b, zz):
        """a rail of dark wood on cream iron: two level bars that climb with it, an upright on every tread, lozenge and curls by turns"""
        (xa, ya), (xb, yb) = a, b; n = max(1, int(round(abs(xb - xa) / .235))); c = 'mt#e6dcc0'
        for i in range(n): u = (i + .5) / n; xc, yc = xa + (xb - xa) * u, ya + (yb - ya) * u; pq(k, xc - .090, yc + .10, xc + .090, yc + .715, zz, 'baluster_b' if i % 2 else 'baluster_a', lm=0)
        for y in (.10, .715): beam(k, (xa, ya + y, zz), (xb, yb + y, zz), .007, .024, c, lm=0)
        q = nrm(np.array([xb - xa, yb - ya, 0])); beam(k, (xa - q[0] * .03, ya + .875 - q[1] * .03, zz), (xb + q[0] * .03, yb + .875 + q[1] * .03, zz), .062, .074, 'doorw', r=.022, lm=0)
    za, zb = zf1 + .022, zb0 - .022; rail((S0 + .05, .102), (LX, 1.565), zf1 + .030); rail((LX, 12.6 * RISE), (TOP + .02, UP), zb); rail((TOP + .05, UP + RISE2 * .8), (LX, UP + 6 * RISE2), za); rail((LX, UP + 9.6 * RISE2), (TOP2 + .02, TP), zb)
    post = lambda x, y0, y1: (k.box(x - .036, y0, zf1, x + .036, y1, zf1 + .07, 'doorw', r=.012, grain='y'), k.ball(x, y1 + .02, zf1 + .035, .044, 'doorw', 14, 9, .8))
    post(S0 + .02, 0, 1.12); post(LX + .035, 8 * RISE, 13 * RISE + .98); post(TOP + .02, UP - .1, UP + 1.0); post(LX + .035, UP + 5 * RISE2, UP + 10 * RISE2 + .98); post(TOP2 + .02, TP - .1, TP + 1.0)
    # rails that guard the landings: on the top floor where the last flight but one goes by under it; on both the short piece beside the last flight
    c = 'mt#e6dcc0'
    def guard(n, w):
        [pq(k, .010 + i * w, .10, .010 + (i + .94) * w, .715, 0, 'baluster_b' if i % 2 else 'baluster_a', lm=0) for i in range(n)]; [k.box(0, y - .004, -.011, n * w, y + .004, .011, c, lm=0) for y in (.10, .715)]; k.box(-.02, .84, -.034, n * w + .02, .91, .034, 'doorw', r=.022, lm=0, grain='x')
    with k.at(TOP2 - .010, TP, zf0, ry=-90): guard(3, .220)
    for y, e in ((UP, TOP), (TP, TOP2)):
        with k.at(e + .02, y, bz + .02): guard(1 if y == UP else 2, .135)
        k.solid((e, y, bz - .02), (UPX, y + 1., bz + .05))
    k.solid((S0, 0, zf0), (x1, .02, zf0 + .001)); k.solid((S0 + RUN * 3, 0, zf1), (LX + .07, 3.0, zb0)); k.solid((TOP + .02, 2.5, zf1), (LX + .07, TP + .9, zb0)); k.solid((.25, 0, zb0), (x1, 1.0, bz)); k.solid((TOP2 - .03, TP, z0), (TOP2 + .02, TP + 1., zf1 + .06)); [k.solid((UPX, y, bz), (x1, y + 2.4, z1)) for y in (UP, TP)]
    with k.at(-.95, cl, 9.02): k.lathe([(.001, -.055), (.05, -.050), (.085, -.030), (.095, -.012), (.10, -.010), (.10, 0)], 'gl#b89a5a' if not new(p) else 'gl#e6e8e6', 24)
    k.tube([(-.95, cl - .006, 8.9), (-.95, cl - .006, 8.46), (x0 + .02, cl - .006, 8.46)], .008, 'pl#d2d2c6', n=5)
    with west(k, x0, 9.22): conduit(k, 1.46, cl)
    if p[0] == 'e': k.tube([(-1.425, 0, 11.86), (-1.405, 1.02, 11.85), (-1.385, 1.90, 11.84), (-1.372, 2.42, 11.83), (-1.360, 2.54, 11.82), (-1.352, 2.68, 11.82), (-1.348, 2.80, 11.82)], [.013, .014, .015, .018, .034, .040, .020], 'mt#3a2a22', n=9)       # a pole stood by the dining room's door, its thick end up (1/1/2010)
    if p[0] > 'e': k.tube([(x0 + .10, 0, 11.60), (x0 + .075, .9, 11.24), (x0 + .050, 1.75, 10.92), (x0 + .040, 2.10, 10.79), (x0 + .040, 2.32, 10.71), (x0 + .040, 2.44, 10.66)], [.015, .016, .017, .022, .034, .026], 'mt#3a2a22', n=9)       # … and later leaned along the wall (2012, 2013)
    if new(p):
        with k.at(x0 + .060, .555, 10.42, ry=90, rx=-7): roundtop(k)
def roundtop(k):
    """the top of the round table, stood away against the wall: its stone inward, its wooden back seen"""
    with k.at(rx=90): k.lathe([(.001, -.018), (.52, -.018), (.545, -.010), (.545, .010), (.52, .016), (.001, .016)], 'brownw', 40); [k.box(-.42, .016, z - .025, .42, .040, z + .025, 'brownw', r=.004, lm=0) for z in (-.16, .16)]
def sandals(k, x, y, z, c, a=0):
    with k.at(x, y, z, ry=a):
        for s in (-1, 1): u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 4)); w_ = .036 + .008 * np.sin(u * 5.2 + .4); k.net(np.stack([s * .047 + v * w_ * np.clip(np.sin(np.pi * np.clip(u * .94 + .03, 0, 1)) ** .35, .2, 1), .016 + .004 * np.sin(u * 3), .115 - u * .23], 2), 'mt#' + c, lm=0, two=True); k.box(s * .047 - .034, 0, -.10, s * .047 + .034, .014, .10, 'mt#' + c, r=.006, lm=0); k.tube([(s * .047 - .040, .016, .015), (s * .047 - .020, .048, .030), (s * .047 + .020, .048, .030), (s * .047 + .040, .016, .015)], .010, 'mt#' + c, n=6)
# ── the yard and the way in ──
def the_front(k, p):
    """(k stands in the old measure: in_front; what grows in the yard is as large as it is: greens)"""
    F = FRONTAL; YARD, PASS, FRONT, SKY, DR, DB, WB = F.YARD, F.PASS, F.FRONT, F.SKY, F.DR, F.DB, F.WB
    x0, z0, x1, z1 = YARD; wl = 'cast#e2d8c0' if p < 'f' else 'cast#fbeed0'; fl = 'yardtile' if new(p) else 'yardcement'; q0, qz, q1, qe = PASS
    floor(k, (x0, z0, x1, z1), fl, -.06); face(k, 'E', x0, z0, z1, wl, y0=-.06, y1=SKY); face(k, 'W', x1, z0, z1, 'lime#ece4d0' if p < 'f' else 'lime#f3eee0', y0=-.06, y1=SKY); face(k, 'N', z1, x0, x1, wl, [DR, DB, WB], y0=-.06, y1=FRONT); k.box(x0, FRONT, z1 - .06, x1, FRONT + .09, z1 + .20, 'stained', lm=16); nw = (.35, 1.45, 3.9, 5.2); face(k, 'S', z0, x0, x1, wl, [(q0, q1, -.06, 2.55), nw], y0=-.06, y1=SKY)
    pq(k, nw[0], nw[2], nw[1], nw[3], z0 - .04, 'grille', lm=0); k.quad((nw[0], nw[2], z0 - .14), (nw[1], nw[2], z0 - .14), (nw[1], nw[3], z0 - .14), (nw[0], nw[3], z0 - .14), 'glassdark', lm=0); [k.box(*q, 'doorw', r=.004, lm=0) for q in ((nw[0], nw[2], z0 - .13, nw[0] + .05, nw[3], z0 - .07), (nw[1] - .05, nw[2], z0 - .13, nw[1], nw[3], z0 - .07), (.875, nw[2], z0 - .13, .925, nw[3], z0 - .07), (nw[0], nw[3] - .05, z0 - .13, nw[1], nw[3], z0 - .07), (nw[0], nw[2], z0 - .13, nw[1], nw[2] + .05, z0 - .07))]
    k.box(nw[0] - .12, nw[3] + .06, z0, nw[1] + .12, nw[3] + .13, z0 + .40, 'dull#cfc8ba', r=.006)              # a slab over that window
    # rain pipe and drain, a water pipe with its tap and hose, wires and two rusty rods across, a lamp by the doors
    c = 'pl#b8bdb8'; k.cyl((x0 + .09, -.06, z1 - .10), (x0 + .09, SKY, z1 - .10), .055, c, n=14); [k.cyl((x0 + .09, y_, z1 - .10), (x0 + .09, y_ + .07, z1 - .10), .062, c, n=14) for y_ in (.6, 3.2, 6.0)]; k.box(x0 + .02, -.062, z1 - .24, x0 + .24, -.056, z1 - .02, 'mt#4a4c4a', lm=0)
    with k.at(0, -.21, -.77):                                                                # (the pipe comes down by the corner; the tap knee-high, 2019)
        k.tube([(x1 - .035, 3.6, -1.48), (x1 - .035, .66, -1.48), (x1 - .10, .60, -1.48)], .013, 'pl#c9ccc8', n=8); k.tube([(x1 - .10, .61, -1.48), (x1 - .14, .60, -1.48), (x1 - .15, .54, -1.48)], [.014, .013, .012], 'mt#a88a4a', n=8); k.box(x1 - .105, .625, -1.505, x1 - .085, .650, -1.455, 'pl#2f5f9a', r=.004, lm=0)
        if p >= 'c': g_ = 'gl#b9bd8a'; k.tube([tuple(q) for q in cr([(x1 - .15, .54, -1.48), (x1 - .16, .40, -1.44), (x1 - .13, .24, -1.36), (x1 - .16, .36, -1.24), (x1 - .15, .58, -1.30), (x1 - .16, .66, -1.40), (x1 - .15, .44, -1.52), (x1 - .13, .20, -1.46), (x1 - .22, .165, -1.34), (x1 - .44, .165, -1.18), (x1 - .52, .165, -1.40)], 5)], .011, g_, n=7)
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
    """what grew in the yard. In February 2019 the corner opposite the doors is full of pots, a rockery in a stone trough, creepers in hanging pots: each where three photographs of that morning have it; in the ones through the glass of 2012 the tall clump stands there already; before that a few pots are guessed"""
    g = rng(7); at = lambda x, y, z, **o: k.at(x * Q, y * Q, z * Q + _zy, **o)          # (places by the yard's old measure, things by their own)
    if p == 'g2018':
        at = lambda x, y, z, **o: k.at(x - .033, y - .054, z - 2.385, **o)              # metres from a joint of the floor: the corner of the walls is at 1.578, -.415
        with at(1.24, 0, -.13): bluepot19(k); dracaena(k)
        with at(-.29, 0, -.24): k.box(-.13, 0, -.12, .13, .20, .12, 'dull#a8a296', r=.004)
        with at(-.29, .20, -.24, s=.80): bigpot(k, 'mt#a85a3c', .135, .22)
        with at(-.29, .20, -.24): azalea19(k, .162)
        with at(.16, .02, -.215, s=.74): trough19(k)
        with at(.60, 0, -.18, s=.86): bigpot(k, 'gl#d9d2bc', .13, .22); [k.lathe([(.1290 + .010 * i, .10 + .045 * i), (.1300 + .010 * i, .108 + .045 * i)], 'gl#5a5148', 24) for i in (0, 1)]
        with at(.60, 0, -.18): kumquat19(k, .175)
        with at(.97, 0, .10, ry=28): k.box(-.105, 0, -.085, .105, .085, .085, 'pl#1f3a30', r=.006); k.lathe([(.05, .085), (.082, .10), (.094, .16), (.090, .172), (.080, .165)], 'gl#e4e2d8', 20); k.disc(.082, .160, 'mt#3f3326', 14); spider(k, .150, 72, .215, 62, .17, .40)
        with at(1.04, .02, -.10): k.lathe([(.001, 0), (.075, 0), (.098, .13), (.100, .16), (.088, .158)], 'pl#1b1e1f', 18); k.disc(.09, .150, 'mt#3f3326', 14); shrub19(k, h=.33)
        with at(.86, 0, -.20): k.lathe([(.001, 0), (.070, 0), (.092, .13), (.094, .16), (.084, .158)], 'pl#23282a', 18); k.disc(.085, .150, 'mt#3f3326', 14); [palmleaf(k, (0, .16, 0), (math.cos(a), .75, math.sin(a) * .8 + .15), .30, 15, ('2f6a36', '3f7c42', '275a2e'), .0036, .75) for a in np.arange(8) * .785 + .2]
        with at(.70, 0, .06, ry=8): k.box(-.15, .05, -.06, .15, .075, .06, 'redbox', r=.004); [k.box(s * .125 - .015, 0, -.05, s * .125 + .015, .05, .05, 'redbox', lm=0) for s in (-1, 1)]; TO.ell(k, (-.08, .105, 0), (.030, .030, .026), 'gl#b8a25a', 10, 7); TO.ell(k, (-.02, .098, .01), (.026, .022, .022), 'gl#8a8578', 10, 7)
        with at(.93, .075, .03): figure(k, 'c9a24a', True)
        with at(1.156, 0, .262, ry=-28): redstand19(k)
        with at(1.147, .173, .269, ry=-28): octpot(k)
        with at(1.147, .173, .269): bleeding19(k, .125); k.tube([(-.10, .135, .0), (-.085, .38, .0), (-.02, .56, 0), (0, .61, 0), (.015, .56, 0), (.05, .36, 0), (.10, .135, 0)], .0040, 'pl#f0efe8', n=6); k.tube([tuple(q) for q in cr([(0, .60, 0), (0, .635, 0), (.022, .660, 0), (.046, .640, 0), (.040, .610, 0)], 3)], .0055, 'pl#f0efe8', n=6)
        with at(1.40, 0, .20): k.lathe([(.001, 0), (.065, 0), (.085, .12), (.087, .15), (.078, .148)], 'pl#8a5a3a', 18); k.disc(.079, .140, 'mt#3f3326', 14); arrowleaves19(k, (((.06, .40, .12), .12, (.6, -.1, .5)), ((-.02, .33, .16), .13, (.1, -.3, .8)), ((.10, .28, .10), .12, (.8, -.4, .3)), ((-.10, .30, .10), .11, (-.7, -.2, .5)), ((.02, .22, .18), .12, (.2, -.6, .7)), ((.0, .44, .02), .10, (.1, .3, .6))))
        with at(-.04, 1.066, -.27): vinepot(k, '1b1e1f', 71, 8, .20, .040, ('8fbe4a', 'a6cc5e', 'c9d86a', '7aa83e'), ((.03, .34), (-.05, .26)), 7)
        with at(.24, 1.535, -.20): vinepot(k, '1a5a96', 72, 20, .44, .027, ('8fc04c', '7aae3e', 'a4cc62', '6a9c36'), ((.04, .50), (-.04, .40), (.02, .28)), 8); vine(k, [(-.10, .15, 0), (-.22, .10, -.10), (-.36, .22, -.13), (-.50, .30, -.13)], .042, ('a4cc62', '8fc04c'), rng(73), 3, wall=-.135); k.tube([tuple(q) for q in cr([(-.49, .30, -.13), (-.44, .12, -.13), (-.40, -.08, -.13), (-.36, -.24, -.12)], 4)], .0024, 'mt#7a6650', n=4)
        with at(.58, 1.42, -.413): wallivy(k)
        with at(1.0, 1.605, -.11): spiderpot(k)
        with at(1.23, 1.295, .40): goldenpothos(k)
        with at(-.41, 1.01, -.415): k.cyl((0, 0, 0), (0, 0, .035), .012, 'mt#c9c6bc', n=9)
        with at(1.40, 0, 1.64, ry=-90): plasticstool(k, '4a9a3a', .26)
        with at(1.36, 0, 1.24): k.box(-.10, 0, -.16, .10, .045, .16, 'dull#2f4a3a', r=.004); k.lathe([(.001, .045), (.05, .045), (.085, .095), (.075, .16), (.060, .17), (.054, .165), (.001, .16)], 'bluewhite', 22)
        return
    corner = p >= 'e'
    with at(1.36, -.06, -2.74): (bigpot(k, 'bluewhite', .19, .36), ladypalm(k, 2.95 if p == 'f2013' else 2.6, 10, 21)) if corner else (bigpot(k, 'mt#9a5a3c', .19, .27), ladypalm(k, 1.7, 6, 21))
    if p < 'e':
        for x, z, rr, h, c, kind in ((.76, -2.80, .15, .24, 'b0644a', 'spider'), (1.48, -2.04, .14, .22, '8a4a34', 'croton'), (.24, -2.86, .13, .20, '6a6f6a', 'fern')):
            with at(x, -.06, z): bigpot(k, 'mt#' + c, rr, h); plantin(k, kind, h, g)
    else:
        with at(-.30, -.06, -2.78): bigpot(k, 'mt#a8603e', .20, .30); ladypalm(k, 2.35, 9, 33)
        for x, z, rr, h, c, kind in ((.90, -2.78, .15, .24, 'b0644a', 'spider'), (1.50, -2.04, .14, .22, '8a4a34', 'croton'), (.50, -2.84, .13, .20, 'd8d6cc', 'fern'), (.14, -2.86, .14, .22, 'a85a3a', 'azalea')):
            with at(x, -.06, z): bigpot(k, 'mt#' + c, rr, h); plantin(k, kind, h, g)
        with at(.50, 1.66, -2.92): hangpot(k, '20508a', g, 'pothos', .55)
def bigpot(k, m, r, h, hung=False):
    k.lathe([(.001, 0), (r * .66, 0), (r * .70, .008), (r * .90, h * .55), (r * 1.00, h * .86), (r * 1.08, h * .90), (r * 1.10, h * .98), (r * 1.04, h), (r * .93, h), (r * .90, h * .88)], m, 28); k.disc(r * .91, h * .88, 'mt#4a3b2c', 22)
    if not hung: k.solid((-r, 0, -r), (r, h, r))
def ladypalm(k, h, n, seed):
    """a clump of thin canes tied together, fans of long narrow leaves up their whole height"""
    g = rng(seed); P, N = [], []
    for i in range(n):
        a = i * 2.4; b = np.array([math.cos(a) * .07, .32, math.sin(a) * .07]); H_ = h * g.uniform(.52, 1.02); e = np.array([math.cos(a) * g.uniform(.10, .30), H_, math.sin(a) * g.uniform(.10, .30)]); pts = cr([b, b * [1.2, 1, 1.2] + [0, H_ * .35, 0], e * [.55, .72, .55], e], 3); k.tube([tuple(q) for q in pts], [.0085, .0085, .008, .0075, .007, .0065, .006, .0055, .005, .004], 'mt#5a5236', n=6)
        for j in range(3, len(pts)): o = pts[j]; [frond(k, o, g.uniform(0, 6.283), g.uniform(.22, .36), g, ('4f7a34', '5f8a3c', '44702e', '6f9a4a')[int(g.integers(4))]) for _ in range(2 if j < len(pts) - 1 else 3)]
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
M['daylight'] = dict(color='#ffffff', rough=1., emi=(1., .97, .9), lamp='day'); M['portrait'] = pic('portrait', .3)
def furnish(k, p): the_furniture(k, p, L, H, BE)
class Once(Kit):
    """small things of a stuff that is drawn from both sides (leaves, ribbons, foil) need no second copy, back to back with the first"""
    def net(k, P, mat, lm=None, two=False, uv=None, thick=0): super().net(P, mat, lm, two and not (not lm and M.get(mat.split('#')[0], {}).get('two')), uv, thick)
def house(p, parts=None):
    k = Once(lm=46)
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
