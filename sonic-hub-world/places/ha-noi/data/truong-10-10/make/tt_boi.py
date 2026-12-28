"""People at the school, nobody in particular: the pupils of a swimming class (in the water, on its rim, on the deck, warming up on the open floor under the pool) with their teachers, and those who play on the days of a tournament. Small plain figures: a cap, a shirt, shorts; no face, no name.
Their bodies are the street people's (places/ha-noi/data/city/make/st_people.py), made smaller. SWIM is also what tttex.py (under) draws under the water.
  lop    an evening's lesson in the class-room of the chess players: that they sit two by two over the boards, after pictures of a lesson some years later; how many, and who sits where, is guessed
  boi    a lesson in a summer of 2002 or 2003: where each group stands and what it does is guessed after pictures of lessons and tests of 2014 to 2023"""
import sys, math, contextlib, numpy as np
sys.path[:0] = ['/home/claude/tt/make', '/home/claude/tt/make/people', '/home/claude/sch/make']
import tt, st_people as SP; from kit import *; from xe import limb, trunk; from things_out import ell
DK, CT, WAT, POOL, CX, CZ, WX, WZ, WB, XE = tt.DK, tt.CT, tt.WAT, tt.POOL, tt.CX, tt.CZ, tt.WX, tt.WZ, tt.WB, tt.XE
# what sways with the water: the same plain paint, lifted and let down with it
tt.M['mts'] = dict(color='#ffffff', rough=.55, sway=[.022, .055, .022, .35])
SKINS = ('#b98a66', '#c49872', '#a97a58', '#bd9070', '#b08260'); HAIR = '#1b1512'
CAPS = ('#c8302e', '#2a5fb4', '#e6e6e0', '#e0b52c', '#2f8f6a', '#1f2a44', '#d86a9a', '#e07a2c'); TOPS = ('#24324e', '#2f6fb0', '#b8343a', '#e8e6de', '#2f7f78', '#d8a838', '#5a4a8a', '#d56a94', '#39424c'); LEGS = ('#1c2230', '#27406e', '#30343a', '#7a2630', '#1f4a46', '#40352c')
@contextlib.contextmanager
def dressed(k, wet=False, **D):
    """the places left open for a colour ('top', 'legs', 'skin', 'hair', 'acc', 'cap') filled in; wet: all of it on the paint that sways"""
    was = k.add; m = 'mts' if wet else 'mt'
    def add(P, N, U, T, mat, *a, **q):
        b = mat.split('#')[0]; mat = m + D[mat] if mat in D else m + mat[2:] if wet and b == 'mt' else mat; return was(P, N, U, T, mat, *a, **q)
    k.add = add
    try: yield k
    finally: del k.add
def swimcap(k, x, y, q, turn=0, nod=0, goggles=True):
    """a head in a rubber cap, goggles pushed up or on"""
    with k.at(x, y, 0, ry=turn, rz=-nod):
        n, m = (10, 6) if q else (6, 4); ell(k, (.0, .0, 0), (.088, .112, .075), 'skin', n, m); ell(k, (.022, -.060, 0), (.060, .056, .053), 'skin', n - 2, m - 2); ell(k, (-.012, .026, 0), (.094, .098, .081), 'cap', n, m)
        if goggles: [ell(k, (.080, .012, s * .031), (.016, .017, .022), 'mt#15202c', 5, 3) for s in (-1, 1)]; k.tube([(.070, .016, s * .055) if i == 0 else (-.02, .03, s * .083) for s in (-1,) for i in (0, 1)] , .005, 'mt#15202c', n=3, caps=False)
_head = SP.head
def head(k, x, y, q, style='short', turn=0, nod=0, mask=False): swimcap(k, x, y, q, turn, nod) if style == 'boi' else _head(k, x, y, q, style, turn, nod, mask)
SP.head = head
def colours(g, cap=True): return dict(skin=SKINS[g.integers(5)], hair=HAIR, cap=CAPS[g.integers(8)], top=TOPS[g.integers(9)], legs=LEGS[g.integers(6)], acc=TOPS[g.integers(9)])
def stand(k, x, z, y, h, g, pose, s=.86, q=1, **D):
    """one who stands; h: the way he looks (degrees, 0 away from the lane, 90 toward the field)"""
    she = pose.endswith('_'); p = pose.rstrip('_'); st = D.pop('style', 'boi'); bare = D.pop('bare', True); c = {**colours(g), **D}; U = lambda y_, z_, x_=.0: (x_, y_, z_)
    A = dict(hang=None, up={1: (U(1.56, .215), U(1.80, .150, .02)), -1: (U(1.56, .215), U(1.80, .150, .02))}, side={1: (U(1.50, .24), U(1.74, .02, .03)), -1: ((-.03, 1.12, .33), (.045, .95, .20))}, front={1: ((.21, 1.27, .17), (.44, 1.30, .13)), -1: ((.21, 1.27, .17), (.44, 1.30, .13))}, hips={1: ((-.040, 1.105, .335), (.055, .935, .195)), -1: ((-.040, 1.105, .335), (.055, .935, .195))}, fold={1: ((.100, 1.085, .200), (.165, 1.120, -.060)), -1: ((.095, 1.075, .205), (.150, 1.155, -.080))}, cap={1: (U(1.50, .30, .05), U(1.56, .10, .06)), -1: (U(1.50, .30, .05), U(1.56, .10, .06))}, hold={1: ((.10, 1.05, .20), (.21, 1.03, .06)), -1: ((.10, 1.05, .20), (.21, 1.03, .06))}, pole={1: ((.10, 1.05, .20), (.25, 1.10, .10)), -1: ((.13, 1.02, .20), (.32, 1.02, .05))}, whistle={1: ((.13, 1.12, .24), (.14, 1.34, .05)), -1: None}, chi={-1: ((.02, 1.30, .40), (-.02, 1.47, .62)), 1: ((-.040, 1.105, .335), (.055, .935, .195))})[p]
    if A: A = {i: v for i, v in A.items() if v}
    with k.at(x, y, z, ry=90 - h, s=s):
        with dressed(k, **{i: v for i, v in c.items()}): SP.upright(k, q, she, style=st, sleeve=.55, shoe='mt' + (D.get('shoe') or c['skin']), bare=bare, arms=A, stance=.05 if p in ('up', 'side', 'front', 'hips') else .02, nod=2, turn=float(g.normal(0, 9)))
        if p == 'hold': k.box(.20, .92, -.15, .235, 1.32, .15, FO(g), r=.01, lm=0)
        if p == 'chi': k.cyl((.0, 1.45, -.58), (-.34, 1.63, -1.12), .006, 'mt#c9a86a', r1=.004, n=5)      # (a thin stick, its end at the board behind him)
        if p == 'pole': k.cyl((.10, .75, .16), (1.62, 2.05, -.75), .013, 'mt#b89a58', r1=.009, n=6)
def FO(g): return tt.FOAM[int(g.integers(6))]
def rim(k, x, z, y, h, g, q=1, s=.86):
    """one who sits on the pool's rim, his feet in the water"""
    c = colours(g); b = float(g.uniform(-.03, .06)); L = float(g.uniform(.10, .16))
    with k.at(x, y, z, ry=90 - h, s=s), dressed(k, **c):
        trunk(k, [(.0, -.05, .10, .15), (.02, -.05, .13, .170), (.10, -.05, .125, .168), (.20, -.045, .110, .152)], 'legs', 11, 2); trunk(k, [(.17, -.045, .108, .150), (.24, -.040, .108, .152), (.36, -.02 + b, .108, .160), (.47, .0 + b * 1.6, .108, .172), (.545, .015 + b * 2, .090, .164), (.595, .025 + b * 2.2, .056, .096)], 'top', 11, 2)
        hx = .045 + b * 2.4; limb(k, [(hx - .03, .58, 0), (hx, .665, 0)], (.048, .044), 'skin', 7, 1); swimcap(k, hx + .015, .735, q, float(g.normal(0, 22)), 6)
        for w in (-1, 1):
            K = np.array([.40, .055, w * L]); limb(k, [(-.02, .075, w * .085), (.20, .075, w * (.085 + L) / 2), K - [.02, 0, 0]], (.088, .084, .074), 'legs', 7, 2); limb(k, [K - [.05, 0, 0], K + [.01, -.02, 0], K + [.03, -.22, 0], K + [.0, -.42, 0]], (.056, .052, .050, .032), 'skin', 7, 2)
            S_ = np.array([.0 + b * 1.7, .50, w * .165]); E = np.array([-.06 + b, .29, w * .235]); H_ = np.array([.02, .045, w * .245]); limb(k, [S_ + [0, 0, -w * .03], S_ + [0, -.012, w * .01], (S_ + E) / 2], (.040, .053, .054), 'top', 7, 2); limb(k, [(S_ + E) / 2, E, H_], (.040, .037, .026), 'skin', 7, 2); ell(k, tuple(H_ + [.03, -.02, 0]), (.045, .020, .032), 'skin', 6, 4)
def swimmer(k, x, z, h, how, cap, top, leg, g):
    """what shows of one in the water: a head in a cap, shoulders, arms; what is under it is on the picture tt_nuoi"""
    c = dict(skin=SKINS[g.integers(5)], hair=HAIR, cap=cap, top=top, legs=leg, acc=top)
    with k.at(x, WAT, z, ry=90 - h, s=.88), dressed(k, wet=True, **c):
        if how == 'dung':                                      # standing, the water up to the chest
            b = float(g.normal(0, .02)); trunk(k, [(-.25, -.02, .105, .150), (-.10, -.015, .108, .158), (.05, -.01 + b, .108, .170), (.13, -.005 + b, .092, .166), (.185, .0 + b, .056, .100)], 'top', 11, 2); limb(k, [(b, .17, 0), (.012 + b, .255, 0)], (.046, .043), 'skin', 7, 1); swimcap(k, .025 + b, .325, 1, float(g.normal(0, 30)), float(g.uniform(-4, 10)))
            up = g.random() < .35
            for w in (-1, 1): S_ = np.array([b, .085, w * .165]); E = np.array([.06, .22 if up else -.10, w * (.30 if up else .24)]); H_ = np.array([.085, .36, w * .10]) if up else np.array([.24, -.02, w * .20]); limb(k, [S_ + [0, 0, -w * .03], S_, (S_ + E) / 2], (.040, .052, .052), 'top', 7, 2); limb(k, [(S_ + E) / 2, E, H_], (.040, .036, .026), 'skin', 7, 2)
        elif how in ('bam', 'van'):                            # held by the rim, or by a board: legs out behind, beating
            r = .09 if how == 'bam' else .05; e = .13 if how == 'bam' else .03; trunk_ = [(-.62, -.045, .06, .13), (-.40, .0, .07, .15), (-.18, .025, .08, .165), (-.05, .03, .06, .15)]
            P = np.array([[(px, py + d * np.sin(a_), -w_ * np.cos(a_)) for a_ in np.linspace(0, np.pi, 8)] for px, py, d, w_ in trunk_]); k.net(P, 'top', two=True, lm=0)
            limb(k, [(-.04, .05, 0), (.05, r + .02, 0)], (.050, .046), 'skin', 7, 1); swimcap(k, .085, r + .07, 1, float(g.normal(0, 10)), -14 if how == 'bam' else 4)
            for w in (-1, 1): limb(k, [(-.08, .035, w * .13), (.10, .02, w * .17), (.26, .03, w * .15)], (.048, .044, .038), 'top' if how == 'van' else 'skin', 7, 2); limb(k, [(.24, .03, w * .15), (.36, e * .6 + .02, w * .14), (.45, e, w * .13)], (.038, .032, .026), 'skin', 7, 2)
        else:                                                  # swimming: the head half under, one arm over the water
            P = np.array([[(px, py + d * np.sin(a_), -w_ * np.cos(a_)) for a_ in np.linspace(0, np.pi, 8)] for px, py, d, w_ in [(-.70, -.05, .05, .11), (-.45, -.01, .06, .14), (-.18, .02, .07, .16), (-.04, .02, .05, .13)]]); k.net(P, 'top', two=True, lm=0); swimcap(k, .11, .03, 1, 24, 30); w = 1 if g.random() < .5 else -1
            limb(k, [(-.05, .05, w * .15), (.02, .24, w * .27), (.26, .27, w * .22), (.48, .10, w * .16)], (.046, .040, .034, .026), 'skin', 7, 3)
    if how in ('bam', 'van', 'boi'):
        t = math.radians(h); fx, fz = math.sin(t), -math.cos(t); L = 1.12 if how != 'boi' else 1.05; o = (x - fx * L, z - fz * L); r = .22 if how == 'bam' else .17
        for q in (20, 110):
            with k.at(o[0] + float(g.normal(0, .04)), WAT - .02, o[1] + float(g.normal(0, .04)), ry=q + float(g.normal(0, 12))): k.quad((-r, 0, 0), (r, 0, 0), (r, r * 1.7, 0), (-r, r * 1.7, 0), 'toe', [(0, 0), (1, 0), (1, 1), (0, 1)] if g.random() < .5 else [(1, 0), (0, 0), (0, 1), (1, 1)], 0)
def swimmers():
    """(x, z, the way the head points, what he does, cap, shirt, shorts)"""
    g = np.random.default_rng(2002); o = []; x0, z0, x1, z1 = POOL; c = lambda: (CAPS[g.integers(8)], TOPS[g.integers(9)], LEGS[g.integers(6)])
    for i in range(8): o.append((-26.2 + i * 1.18 + g.normal(0, .06), z0 + .62, g.normal(0, 4), 'bam', *c()))                              # eight along the far rim, hands on it, legs beating
    for x, z, h in ((-23.6, -26.3, 268), (-20.9, -26.9, 272), (-18.4, -26.1, 266), (-16.0, -26.8, 270)): o.append((x, z, h + g.normal(0, 4), 'van', *c()))   # four behind boards, toward the shallow end
    for i, a in enumerate(np.linspace(150, 330, 6)): t = math.radians(a); o.append((-24.7 + 1.75 * math.cos(t), -23.4 + 1.05 * math.sin(t) - .1, 0, 'dung', *c()))      # six in a ring round the teacher in the water
    o = [(x, z, math.degrees(math.atan2(-24.7 - x, -(-23.4 - z))), *r) if r[0] == 'dung' else (x, z, h, *r) for x, z, h, *r in o]
    for x, z, h in ((-9.2, -23.3, 90), (-13.0, -23.0, 90), (-7.4, -28.4, 270), (-12.4, -28.7, 270)): o.append((x, z, h + g.normal(0, 2), 'boi', *c()))      # four who can, up and down their lanes
    for x, z, h in ((-5.4, -31.4, 250), (-5.3, -30.3, 285), (-6.3, -31.9, 210)): o.append((x, z, h, 'dung', *c()))
    return o
SWIM = swimmers()
def bag(k, x, z, y, a, col, g):
    with k.at(x, y, z, ry=a): ell(k, (0, .115, 0), (.17, .13, .10), col, 9, 5); limb(k, [(-.10, .20, 0), (-.04, .30, .01), (.05, .30, -.01), (.11, .20, 0)], (.010,) * 4, col, 4, 2)
def slippers(k, x, z, y, a, col):
    with k.at(x, y, z, ry=a):
        for s in (-1, 1): k.box(-.11, 0, s * .055 - .042, .11, .018, s * .055 + .042, col, r=.006, lm=0); k.box(.01, .018, s * .055 - .040, .055, .040, s * .055 + .040, col, lm=0)
def boi(k):
    """the lesson"""
    g = np.random.default_rng(31); x0, z0, x1, z1 = POOL
    for q in SWIM: swimmer(k, *q, g)
    with k.at(-24.7, WAT - .02, -23.4, ry=90 - 200), dressed(k, wet=True, skin='#a97a58', hair=HAIR, top='#1f4f9a', legs='#20242c', acc='#1f4f9a'):    # their teacher, in the water with them, pointing
        trunk(k, [(-.25, -.02, .12, .17), (.0, -.01, .125, .18), (.22, .0, .122, .195), (.32, .004, .102, .188), (.38, .008, .062, .115)], 'top', 12, 2); limb(k, [(.0, .36, 0), (.014, .46, 0)], (.052, .048), 'skin', 8, 1); _head(k, .03, .545, 1, 'short', 0, 4)
        for w, E, H_ in ((1, (.20, .30, .30), (.46, .42, .22)), (-1, (.05, .02, -.27), (.24, .04, -.20))): S_ = np.array([.0, .255, w * .185]); E, H_ = np.array(E), np.array(H_); limb(k, [S_ - [0, 0, w * .03], S_, (S_ + E) / 2], (.045, .060, .058), 'top', 8, 2); limb(k, [(S_ + E) / 2, E, H_, H_ + (H_ - E) * .25], (.044, .040, .028, .024), 'skin', 8, 2)
    for i, z in enumerate((-30.6, -29.75, -28.0, -27.1, -23.6)): rim(k, x0 - .16, z + g.normal(0, .05), CT, 90 + g.normal(0, 8), g)           # on the rim at the shallow end, feet in the water
    for x in (-13.1, -10.2): rim(k, x + g.normal(0, .1), z1 + .16, CT, 0 + g.normal(0, 8), g)
    for x, z, h, p in ((-3.35, -31.9, 262, 'fold'), (-3.05, -31.2, 255, 'cap'), (-3.5, -30.5, 275, 'hang_'), (-2.95, -29.75, 268, 'hips'), (-3.25, -26.9, 280, 'hold'), (-2.9, -26.1, 262, 'fold_'), (-17.6, -34.1, 172, 'hold_'), (-16.8, -34.5, 184, 'hang'), (-21.6, -20.55, 8, 'fold')): stand(k, x, z, DK, h, g, p, s=.84 + g.normal(0, .02))
    TE = dict(style='cap', s=1., shoe='#2c4c9c', skin='#a97a58', legs='#20242c')
    stand(k, -19.4, -33.62, DK, 165, g, 'pole', top='#2f6fb0', acc='#e8e6de', **TE); stand(k, -3.5, -25.0, DK, 285, g, 'whistle', top='#c23a34', acc='#c23a34', **TE); stand(k, -28.35, -22.3, DK, 100, g, 'hips', top='#e8e6de', acc='#24324e', **TE)
    for i, x in enumerate(np.arange(-14.6, -4.9, .62)): tt.foamboard(k, x + g.normal(0, .06), CT + .002, z0 - .24 + g.normal(0, .04), g.normal(0, 14), tt.FOAM[(i * 5 + i // 3) % 6]) if g.random() < .8 and min(abs(x - c) for c in CX) > .42 else None      # boards of foam along the rim, as they lie on a picture of 2014
    for x, z, y, h, w in ((-23.6, -26.3, WAT + .012, 268, 1), (-20.9, -26.9, WAT + .012, 272, 3), (-18.4, -26.1, WAT + .012, 266, 0), (-16.0, -26.8, WAT + .012, 270, 4)):
        t = math.radians(h); f = 'mts' + tt.FOAM[w][2:]; tt.foamboard(k, x + .52 * math.sin(t), y, z - .52 * math.cos(t), 90 - h, f)
    r = np.random.default_rng(9); X0, X1 = XE - .43, XE - .03                                                                                    # what they took off, in the baskets
    for i, j, z in tt.shelfspots():
        if r.random() < .62: ell(k, ((X0 + X1) / 2 - .02, DK + tt.SHELF[j] + .115, z), (.105, .055, .150), 'mt' + (TOPS + LEGS)[r.integers(15)], 7, 4)
    k.box(-3.0, DK, -35.3, -1.9, DK + .035, -33.5, 'mt#3f6a9c', lm=10, skip='y')                                                                   # a mat to sit on
    # on the open floor under the pool: a class warming up in rows, its teacher before it; bags and slippers beside them
    F = .44; P = ('up', 'up_', 'up', 'side', 'up', 'side_')
    for a in range(5):
        for b in range(3):
            if (a, b) in ((2, 2),): continue
            x, z = -26.55 + a * 1.72 + g.normal(0, .07), -30.75 + b * 1.95 + g.normal(0, .07); stand(k, x, z, F, 180 + g.normal(0, 7), g, ('hips', 'side', 'front', 'side', 'hips', 'up')[int(g.integers(6))], s=.80 + g.normal(0, .03), style=('short', 'tail', 'short', 'boi')[int(g.integers(4))]); (bag(k, x + .48, z - .30, F, g.uniform(0, 180), 'mt' + TOPS[g.integers(9)], g) if g.random() < .5 else slippers(k, x + .45, z - .2, F, g.uniform(60, 120), 'mt' + CAPS[g.integers(8)]))
    stand(k, -23.0, -23.9, F, 0, g, 'side', top='#2f6fb0', acc='#2f6fb0', **TE)
    for x, z, h, p in ((-18.0, -23.4, 200, 'fold'), (-17.5, -24.1, 215, 'hang'), (-13.6, -20.4, 150, 'hang')): stand(k, x, z, F, h, g, p, s=.80, style='short')
    for x, z, a, c in ((-16.2, -26.4, 20, '#24324e'), (-16.3, -27.1, 70, '#b8343a'), (-16.2, -30.2, 120, '#2f7f78'), (-16.35, -23.3, 10, '#1c2230')): bag(k, x, z, F, a, 'mt' + c, g)
def player(k, g, s=.86, q=1):
    """one who sits at a board, bent over it; his chair looks along x, its seat .44 high"""
    c = dict(skin=SKINS[g.integers(5)], hair=HAIR, top=('#e6e6e2', '#24324e', '#b8343a', '#2f6fb0', '#e6e6e2', '#d8a838', '#3a4a42', '#5a4a8a')[g.integers(8)], legs=LEGS[g.integers(6)], acc='#e6e6e2'); w = g.random(); she = g.random() < .28; b = float(g.uniform(.10, .22))
    A = {1: ((.235, .600, .200), (.420, .640, .030)), -1: ((.235, .600, .200), (.400, .640, .060))} if w < .5 else {1: ((.255, .620, .175), (.250, .800, .060)), -1: ((.235, .600, .200), (.420, .640, .030))} if w < .8 else {1: ((.25, .60, .19), (.55, .68, .06)), -1: ((.21, .56, .19), (.34, .53, .08))}
    with dressed(k, **c): SP.seated(k, q, she, style='tail' if she else 'short', sleeve=1., bow=b, nod=14 + 40 * b, seat=.46, arms={i: (np.array(e) + [0, .19, 0], np.array(h) + [0, .19, 0]) for i, (e, h) in A.items()}, knees=.12, turn=float(g.normal(0, 8)))
def ban(k):
    """the day of play with those who play: at three boards of four two sit bent over their game; the seat before his own board is left free"""
    tt.ban(k); g = np.random.default_rng(2004); S = tt.SEATS; hx, hz = next((x, z) for x, z, up, b in S if b == tt.HIS); B = {}
    for x, z, up, b in S: B.setdefault(b, []).append((x, z, up))
    for b, two in B.items():
        if b != tt.HIS and g.random() > .76: continue
        for x, z, up in two:
            if b == tt.HIS and up: continue
            with k.at(x, tt.F0 - .012, z + (-.03 if up else .03), ry=90 if up else -90, s=.88 + float(g.normal(0, .03))): player(k, g, q=int(math.hypot(x - hx, z - hz) < 4.2))
    for x, z, h, p, D in ((8.35, -5.4, 100, 'fold', dict(top='#24324e')), (17.0, -20.4, 200, 'hold', dict(top='#e8e6de')), (22.9, -14.2, 262, 'hips', dict(top='#2f5f8f'))): stand(k, x, z, tt.F0, h, g, p, s=1., style='short', shoe='#241c18', legs='#23262c', bare=False, **D)
def lop(k):
    """an evening's lesson: on both benches of three tables two by two over their games, at the others one or two who write a game down, and the teacher in the corner beside the board on the wall (so one may still go along before it, and up the aisle); the place by the door, on the near bench of the first table, is left free: his"""
    x0, z0, x1, z1 = tt.CR; g = np.random.default_rng(77); y = tt.F1 + .035; n = 0
    for i, z in enumerate((z0 + 2.12, z0 + 3.42, z0 + 4.72)):
        for j, x in enumerate((x0 + 1.32, x0 + 3.45)):
            for a, up in [(a, up) for a in (-.30, .30) for up in (True, False)] if (i + j) % 2 == 0 else ((.06, True), (-.12, False)):      # (a board that lies the other way: they look at it from its side)
                if (i, j, a, up) == (0, 0, -.30, False) or (i and g.random() > .82): continue
                with k.at(x + a + float(g.normal(0, .02)), y, z + (.505 if up else -.505), ry=90 if up else -90, s=.86 + float(g.normal(0, .03))): player(k, g, q=int(z < z0 + 4)); n += 1
            if (i + j) % 2: k.quad((x + .02, y + .725, z + .235), (x + .27, y + .725, z + .235), (x + .27, y + .725, z + .07), (x + .02, y + .725, z + .07), 'pl#ecebe4', lm=60); k.quad((x + .142, y + .7256, z + .235), (x + .148, y + .7256, z + .235), (x + .148, y + .7256, z + .07), (x + .142, y + .7256, z + .07), 'mt#9aa0a8', lm=0)      # (the notebook he writes in)
    stand(k, x1 - .86, z1 - .40, tt.F1, 356, g, 'chi', s=.98, style='short', shoe='#241c18', legs='#2b2e33', top='#e4e2da', bare=False); print('in the class-room', n, 'pupils and their teacher')
