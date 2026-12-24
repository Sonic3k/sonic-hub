"""The ice-cream hall at 35 Tràng Tiền: under the arcade and through the old house into a long covered yard one rides into, the counter at its far end, cones sold at the side.
Metres; x runs left as one walks in (east), y up, z into the hall; 0, 0, 0: the middle of the front, on the floor (its -z is 16.7° east of north). Every size is judged from pictures (EVIDENCE.md).
A phase: k2008 k2010 k2013 k2017"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'nha-ba-ngoai', 'data', 'make')); sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make'))
from flat import *; import plants, things_out as TO, mats; from xe import limb, trunk, ell; from things_out import moto; M = mats.M
PH = ['k2008', 'k2010', 'k2013', 'k2017']
X0, X1, F, B, EAVE, RIDGE = -5.4, 5.0, 8.0, 34.0, 4.3, 6.1; SIDE = 3.2; FX = 4.4; CNT = 28.6; XM = (X0 + X1) / 2           # the hall's sides, the end of the house one passes under, the back wall; the roof; half the front; the counter's front
pic = lambda m, r=.5, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=r, **k)
lit = lambda m, n='sign': dict(map=m, color='#ffffff', emap=m, emi=(.5, .5, .5), lamp=n, tile=[1, 1], clamp=True, rough=.3)
M.update(plants.MATS)
M.update({'kfloor': dict(map='k_brickfloor', color='#bfb2ac', tile=[1.44, 1.44], rough=.40), 'corr': dict(color='#ffffff', map='k_ribs', tile=[1.0, 1.0], rough=.45), 'pt': dict(color='#ffffff', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), 'lattice': dict(map='k_lattice', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, two=True, alpha='cut'), 'stripes': dict(map='k_stripes', color='#ffffff', tile=[4, 1.5], rough=.5),
 'skylite': dict(color='#e6efe8', rough=.5, opacity=.8, two=True, shade=True, thin=.62), 'walk': dict(map='k_brickfloor', color='#b4aaa4', tile=[1.44, 1.44], rough=.6), 'road': dict(map='concrete', nmap='concrete_n', color='#6f7073', tile=[3, 3], rough=.9, nk=.6), 'blackt': dict(color='#23262a', rough=.12), 'steelt': dict(color='#c4c8ca', rough=.22, metal=1.), **{n: lit(n) for n in ('k_sign08', 'k_inner08', 'k_letters08', 'k_sign13', 'k_cones10')}, **{n: pic(n) for n in ('k_front13', 'k_fascia13', 'k_red17', 'k_fascia17', 'k_poster', 'k_lake', 'k_price08', 'k_price13', 'k_panel13', 'k_panel17', 'k_boxes08', 'k_boxes13', 'k_opp1', 'k_opp2', 'k_opp3', 'k_up08', 'k_up13')}})
def pq(k, x0, y0, x1, y1, z, mat, lm=30): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
"""facing the one who walks in (towards -z): as pq, turned"""
def pqs(k, x0, y0, x1, y1, z, mat, lm=30): k.quad((x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)
def sideE(k, z0, y0, z1, y1, x, mat, lm=30): k.quad((x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)       # on the east side, facing west
def sideW(k, z0, y0, z1, y1, x, mat, lm=30): k.quad((x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1), mat, [[0, 0], [1, 0], [1, 1], [0, 1]], lm)       # on the west side, facing east
def signbox(k, x0, y0, x1, y1, z, d, mat, body='pl#d8d6cc'): k.box(x0, y0, z, x1, y1, z + d, body, r=.01, skip='z'); pqs(k, x0 + .03, y0 + .03, x1 - .03, y1 - .03, z - .004, mat, 26); k.lamp('sign', 1, (x1 - .05, y0 + .05, z - .02), (-(x1 - x0 - .1), 0, 0), (0, y1 - y0 - .1, 0)) if M[mat].get('lamp') else None
def tube2(k, x, y, z, L=1.2, on='tube', ry=0):
    with k.at(x, y, z, ry=ry): k.box(-L / 2, 0, -.03, L / 2, .05, .03, 'pl#e8e8e2', lm=0); k.tube([(-L / 2 + .03, -.02, 0), (L / 2 - .03, -.02, 0)], .014, on, n=8); k.lamp(on, 2, (-L / 2 + .03, -.02, 0), (L - .06, 0, 0), r=.014)
def lantern(k, x, y, z, s=1.):
    with k.at(x, y, z): k.lathe([(.001, -.17 * s), (.08 * s, -.165 * s), (.17 * s, -.09 * s), (.20 * s, 0), (.17 * s, .09 * s), (.08 * s, .165 * s), (.001, .17 * s)], 'lantern', 18); k.cyl((0, .16 * s, 0), (0, .6, 0), .004, 'black', n=4); k.cyl((0, -.34 * s, 0), (0, -.17 * s, 0), .018 * s, 'cl#c8281e', n=6)
M['lantern'] = dict(color='#b81a16', rough=.6, emi=(.62, .07, .04), lamp='lantern')
def chair(k, c='b02a24'):
    k.box(-.20, .42, -.20, .20, .45, .20, 'pl#' + c, r=.012); k.box(-.20, .45, -.21, .20, .82, -.18, 'pl#' + c, r=.012); [k.cyl((s * .18, 0, t * .18), (s * .17, .42, t * .17), .012, 'steelt', n=6) for s in (-1, 1) for t in (-1, 1)]
def person(k, h=1.66, top='cl#dfe3e6', legs='cl#2a3038', skirt=None, long=False, cone_=True, step=0., reach=1, bag=None, coat=False, helmet_=None, q_=(0,)):
    """somebody who eats ice cream, seen from wherever: hair, clothes, no features. Faces +x"""
    s = h / 1.66; v0 = k.nv
    with k.at(0, 0, 0, s=s):
        lean = q_[0]; trunk(k, [(.89, 0, .02, .05), (.91, 0, .102, .150), (1.02, -.006, .092, .130), (1.14, .0, .098, .137), (1.26, .012, .110, .158), (1.335, .008, .100, .172), (1.385, 0, .080, .150), (1.425, -.004, .060, .092), (1.455, -.004, .048, .054)], top, 14, 3)
        if coat: trunk(k, [(.70, 0, .125, .185), (.90, 0, .12, .172), (1.03, 0, .108, .150)], top, 12, 2)
        limb(k, [(0, 1.42, 0), (.012, 1.50, 0)], (.045, .043), 'mt#b98a66', 8, 2); ell(k, (.022, 1.575, 0), (.078, .105, .070), 'mt#b98a66', 10, 7); ell(k, (-.014, 1.600, 0), (.094, .100, .082), 'mt#17120f', 12, 9) if not helmet_ else None; ell(k, (-.03, 1.555, 0), (.072, .085, .076), 'mt#17120f', 10, 7)
        if helmet_:
            with k.at(-.008, 1.60, 0): helmet(k, helmet_, .98)
        if long: trunk(k, [(1.28, -.075, .025, .055), (1.42, -.075, .038, .07), (1.56, -.065, .04, .072), (1.62, -.05, .03, .06)], 'mt#17120f', 9, 2)
        for q in (-1, 1):
            f = step * q; A, K_, F_ = np.array([.0, .92, q * .075]), np.array([.02 + f * .5, .48, q * .085]), np.array([-.01 + f, .06, q * .09])
            limb(k, [A, (A + K_) / 2, K_, (K_ + F_) / 2 - [.012, 0, 0], F_], (.082, .075, .056, .052, .038), legs if not skirt else 'mt#b98a66', 8, 2); ell(k, (F_[0] + .05, .04, F_[2]), (.115, .038, .044), 'mt#2a2320', 8, 5)
        if skirt: trunk(k, [(.52, 0, .165, .20), (.72, 0, .14, .185), (.93, 0, .108, .158)], skirt, 12, 2)
        for q in (-1, 1):
            S = np.array([0, 1.345, q * .160])
            if q == reach and cone_: E, H = np.array([.10, 1.13, q * .20]), np.array([.24, 1.34, q * .09])
            else: E, H = np.array([-.02, 1.10, q * .215]), np.array([.05, .86, q * .20])
            limb(k, [S, S + (E - S) * .5, E, H], (.050, .046, .036, .026), top, 9, 3); ell(k, (0, 1.348, q * .150), (.056, .056, .060), top, 9, 7); ell(k, tuple(H), (.035, .04, .03), 'mt#b98a66', 7, 5)
            if q == reach and cone_: c = H + [.03, .02, 0]; k.cyl(c, c + [.0, .10, 0], .006, 'mt#c98a3c', r1=.028, n=9, caps=False); ell(k, tuple(c + [0, .115, 0]), (.034, .034, .034), 'mt#f2ead2', 9, 6)
        if bag: ell(k, (-.10, 1.02, .19), (.11, .13, .05), bag, 9, 6)
    k.__dict__.setdefault('people', []).append((v0, k.nv))
def moto2(k, x, z, a, col, kind, helmet_=None):
    with k.at(x, 0, z, ry=a):
        moto(k, col, kind)
        if helmet_:
            with k.at(.42, 1.10, .20): helmet(k, helmet_, .95)
    k.solid((x - (.95 if abs(math.sin(math.radians(a))) < .6 else .42), 0, z - (.36 if abs(math.sin(math.radians(a))) < .6 else .9)), (x + (.95 if abs(math.sin(math.radians(a))) < .6 else .42), 1.05, z + (.36 if abs(math.sin(math.radians(a))) < .6 else .9)))
# ── the front: arcade, boards, the passage under the old house ──
def front(k, p):
    late = p >= 'k2013'; zc = -4.2; col = 'k_panel13' if p == 'k2013' else 'k_panel17'; stone = 'blackt' if p == 'k2008' else 'pt#d9d6c8'
    floor(k, (-14, -4.6, 14, 0), 'walk', 0); floor(k, (-FX, 0, FX, F), 'kfloor', 0); k.box(-14, -.16, -4.75, 14, .0, -4.6, 'stone', skip='xXZy'); floor(k, (-30, -15.2, 30, -4.75), 'road', -.16)
    ceil(k, (-14, zc, 14, 0), 'pt#e2ded2', 3.55); k.box(-14, 3.30, zc - .08, 14, 4.25, zc + .10, 'pt#cfccc2' if p != 'k2010' else 'pt#d8d4c4', skip='xX'); [tube2(k, x, 3.50, -2.2, on='tubef') for x in (-9, -5.4, -1.8, 1.8, 5.4, 9)]
    for x in (-12.6, -8.6, 8.6, 12.6): k.box(x - .2, 0, zc + .05, x + .2, 3.4, zc + .45, 'pt#c9c0ac', r=.01); k.solid((x - .2, 0, zc), (x + .2, 3, zc + .45))
    # the house over the arcade, its bow windows, as the light from the street finds it
    pqs(k, -14, 4.25, 14, 10.25, -.4, 'k_up08' if p < 'k2010' else 'k_up13', 9); k.quad((14, 10.25, -.4), (-14, 10.25, -.4), (-14, 11.2, 1.6), (14, 11.2, 1.6), 'mt#7a4a3c', lm=4)
    # what stands either side of the way in
    for a, b in ((-14, -FX), (FX, 14)): face(k, 'N', 0, a, b, 'pt#cfc6b0', y1=3.55, lm=16); w = (b - a) / 3; [(k.box(a + i * w + .3, .05, -.05, a + (i + 1) * w - .3, 2.7, .0, 'shut#%s' % ('8f969a', '7a8288', 'a09a8a')[i], lm=16, skip='z'), k.box(a + i * w + .2, 2.75, -.16, a + (i + 1) * w - .2, 3.3, 0, 'pl#%s' % ('8a2a24', '2f5a7a', 'd9d2b8')[(i + (a > 0)) % 3], r=.01)) for i in range(3)]; k.solid((a, 0, -.1), (b, 3.5, .1))
    k.solid((-FX - .3, 0, 0), (-FX, 3.6, F)); k.solid((FX, 0, 0), (FX + .3, 3.6, F))
    face(k, 'E', -FX, 0, F, 'pt#dcd8ca', y1=3.6); face(k, 'W', FX, 0, F, 'pt#dcd8ca', y1=3.6); ceil(k, (-FX, 0, FX, F), 'pt#d2cec0', 3.6); [k.box(-FX, 3.3, z, FX, 3.6, z + .28, 'pt#d2cec0', skip='xXY') for z in (2.4, 5.2)]
    # its two sides and the post in the middle
    for x, w in ((-FX + .45, .45), (0, .34), (FX - .45, .45)):
        k.box(x - w, 0, -.12, x + w, 3.55, .55, stone if not late else 'pt#a8d05a', r=.01, lm=24); k.solid((x - w, 0, -.12), (x + w, 3.4, .55))
        if late: pqs(k, x - w + .04, .15, x + w - .04, 2.75, -.13, col)
        elif p == 'k2010': k.quad((x + w, .1, -.13), (x - w, .1, -.13), (x - w, 2.9, -.13), (x + w, 2.9, -.13), 'stripes', [[0, 0], [2 * w, 0], [2 * w, 2.8], [0, 2.8]], 24)
    y0, y1 = 2.72, 3.52
    if p == 'k2008': signbox(k, -FX + .1, y0, FX - .1, y1, -.42, .25, 'k_letters08')
    elif p == 'k2010': k.box(-FX, y0, -.35, FX, y1, -.1, 'pl#3a4a2a', skip='z'); k.quad((FX, y0, -.36), (-FX, y0, -.36), (-FX, y1, -.36), (FX, y1, -.36), 'stripes', [[0, 0], [2 * FX, 0], [2 * FX, .8], [0, .8]], 20); signbox(k, -2.4, y0 + .04, 2.4, y1 - .04, -.46, .1, 'k_cones10')
    elif p == 'k2013': signbox(k, -FX + .1, y0, FX - .1, y1, -.42, .25, 'k_fascia13', 'pl#4f8a2a')
    else: signbox(k, -FX + .1, y0, FX - .1, y1, -.42, .25, 'k_fascia17', 'pl#3a6a2a')
    if p == 'k2013':                                                                         # the great board over the arcade
        k.box(-4.3, 4.3, zc - .5, 4.3, 7.6, zc - .2, 'pl#6a8a4a', r=.01); pqs(k, -4.25, 4.35, 4.25, 7.55, zc - .505, 'k_front13', 24)
    if p == 'k2017': signbox(k, -6.5, 3.42, 6.5, 4.18, zc - .22, .12, 'k_red17', 'pl#8a1424')
    for x in (-3.2, 3.2) if late else ():                                                    # round lamps on their arms, a scoop on each side
        with k.at(x, 2.95, -2.1, ry=90): k.cyl((0, 0, -.06), (0, 0, .06), .30, 'round', n=28); k.cyl((0, .28, 0), (0, .6, 0), .015, 'black', n=6)
    # lamp posts of the pavement, green, two lanterns each
    for x in (-7.2, 7.4):
        with k.at(x, 0, -4.15):
            g = 'gl#2f5a4a'; k.lathe([(.14, 0), (.13, .25), (.08, .4), (.055, .7), (.05, 3.4), (.06, 3.5), (.02, 3.9)], g, 12); [k.tube([(0, 3.3, 0), (s * .3, 3.75, 0), (s * .62, 3.7, 0), (s * .62, 3.55, 0)], .02, g, n=6) for s in (-1, 1)]; [k.lathe([(.05, 0), (.13, .32), (.15, .34), (.05, .46), (.01, .5)], 'gl#dfe6da', 6) if False else None]
            for s in (-1, 1):
                with k.at(s * .62, 3.02, 0): k.lathe([(.06, 0), (.13, .36)], 'lampglass', 6, sharp=(0, 1)); k.lamp('post', 0, (0, .2, 0), r=.10); k.lathe([(.16, .36), (.10, .47), (.02, .55)], g, 6); k.lathe([(.001, -.03), (.07, 0)], g, 6)
        k.solid((x - .15, 0, -4.3), (x + .15, 3, -4.0))
    # across the street
    for i, (x0, x1, m, h) in enumerate(((-30, -16, 'k_opp2', 11.5), (-16, -3, 'k_opp1', 10.5), (-3, 12, 'k_opp3', 11.), (12, 30, 'k_opp2', 12.5))): pq(k, x0, -.02, x1, h, -20., m, 7); k.quad((x0, h, -20.), (x1, h, -20.), (x1, h + 1.2, -21.5), (x0, h + 1.2, -21.5), 'mt#8a5a48', lm=4)
    floor(k, (-30, -20, 30, -15.2), 'walk', 0, lm=6); [(k.cyl((x, 0, -16.2), (x + .1, 5.2, -16.3), .17, 'bark', n=9), ) for x in (-21, -11, 1.5, 13, 24)]; r = np.random.default_rng(4)
    for x in (-21, -11, 1.5, 13, 24): P, N = plants.blob(r, 46, (x, 7.4, -16.3), (3.0, 2.3, 2.6), .5); plants.cards(k, P, N, 1.5, 'broad', r, '#9ab87a')
M.update({'brickw': dict(map='k_brickwall', color='#ffffff', tile=[1.0, 1.0], rough=.85), 'round': dict(color='#f2f0e4', rough=.4, emi=(1, .97, .88), lamp='sign'), 'lampglass': dict(color='#e8e2cc', rough=.4, emi=(1., .86, .6), lamp='post'), 'shut': dict(color='#ffffff', nmap='tin_n', tile=[.6, .6], rough=.5, nk=.8)})
for _n in ('tubef', 'tubeh', 'tubec'): M[_n] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp=_n)
# ── the hall ──
STRIPS = [(12.0, 13.0), (18.2, 19.2), (24.4, 25.4)]
def hall(k, p):
    late = p >= 'k2013'; early = p == 'k2008'; post = 'pl#1f4a9a' if p <= 'k2010' else 'pl#4a5054'; wl = 'corr#f2f4ee' if p <= 'k2010' else 'corr#c9ccc6'
    floor(k, (X0, F, X1, B), 'kfloor'); face(k, 'W', X1, F, B, wl, y1=EAVE); face(k, 'N', B, X0, X1, wl, y1=EAVE)
    for a, b in ((X0, -FX), (FX, X1)): face(k, 'S', F, a, b, 'pt#cfcabb', y1=EAVE)
    k.quad((X0, 3.6, F + .002), (X1, 3.6, F + .002), (X1, EAVE + 1.9, F + .002), (X0, EAVE + 1.9, F + .002), 'pt#c6c0b0', lm=12)
    # the roof: white sheets on steel, in each side three clear strips
    zz = [F] + [v for s in STRIPS for v in s] + [B]; top = lambda x: EAVE + (RIDGE - EAVE) * (1 - abs(x - XM) / (X1 - XM))
    for i in range(len(zz) - 1):
        a, b = zz[i], zz[i + 1]; m = 'skylite' if i % 2 else 'corr#eef0ea'
        for x0, x1 in ((X0, XM), (XM, X1)): k.quad((x0, top(x0), a), (x1, top(x1), a), (x1, top(x1), b), (x0, top(x0), b), m, lm=14)
    for x0, x1, xm, y0, y1, ym in ((X0, X1, XM, EAVE, EAVE, RIDGE),): k.add([(x0, y0, B), (x1, y1, B), (xm, ym, B)], [[0, 0, -1]] * 3, [(x0, y0), (x1, y1), (xm, ym)], [[0, 2, 1]], 'skylite' if early else wl, lm=0)
    st = 'pl#dfe2de' if p <= 'k2010' else 'pl#b9bcb8'
    for z in np.arange(10.4, B, 3.9):
        k.tube([(X0, EAVE, z), (X1, EAVE, z)], .035, st, n=6); k.tube([(X0, EAVE, z), (XM, RIDGE - .05, z), (X1, EAVE, z)], .035, st, n=6); [k.tube([(XM + s * d, EAVE, z), (XM + s * d, top(XM + d), z)], .018, st, n=5) for d in (1.7, 3.4) for s in (-1, 1)]; [k.tube([(XM + s * a, EAVE if j % 2 else top(XM + a), z), (XM + s * b, top(XM + b) if j % 2 else EAVE, z)], .016, st, n=5) for s in (-1, 1) for j, (a, b) in enumerate(((0, 1.7), (1.7, 3.4)))]
        k.box(X1 - .10, 0, z - .06, X1 - .001, EAVE, z + .06, post, skip='X'); k.box(X0, 0, z - .06, X0 + .12, EAVE, z + .06, post); k.solid((X0, 0, z - .08), (X0 + .14, 3, z + .08))
    for x in (XM - 2.6, XM + 2.6): k.box(x - .03, top(x) - .10, F, x + .03, top(x) - .03, B, st, skip='zZ', lm=6)
    k.solid((X1, 0, F), (X1 + .3, 4, B)); k.solid((X0, 0, B), (X1, 4, B + .3))
    for z in (14.3, 20.0, 26.2): tube2(k, XM, EAVE - .02, z, 1.2, 'tubeh', 0); tube2(k, XM + 3.0, EAVE - .02, z + 1, 1.2, 'tubeh', 0)
    # the east wall: posters, pictures under glass
    if p == 'k2010': sideE(k, 10.7, 1.75, 13.5, 3.5, X1 - .02, 'k_poster')
    if p <= 'k2010': [(k.box(X1 - .05, 1.72, z - .03, X1 - .001, 2.62, z + 1.23, 'sofawood', lm=0), sideE(k, z, 1.75, z + 1.2, 2.59, X1 - .053, 'k_lake')) for z in ((14.6, 18.6) if early else (14.8, 18.6, 22.4))]
    else: [sideE(k, z, 1.3, z + .9, 3.5, X1 - .02, 'k_panel13' if p == 'k2013' else 'k_panel17') for z in (11.2, 15.1, 19.0, 22.9)]
    # the west side: a room with little tables behind iron lattice (2008); since then cones are sold there, and vines hang from the beam
    if early:
        for z in np.arange(F + .3, 21.5, 2.6): k.box(X0 - .18, 0, z - .18, X0 + .18, 3.0, z + .18, 'blackt', r=.01); z1 = z + 2.42; k.box(X0 - .12, 0, z + .18, X0 + .12, .62, z1, 'brickw', lm=26) if int(z * 10) % 3 else None; pw = (z + .2, z1 - .02); k.quad((X0, .62, pw[0]), (X0, .62, pw[1]), (X0, 2.95, pw[1]), (X0, 2.95, pw[0]), 'lattice', [[0, 0], [1, 0], [1, 1], [0, 1]], 0, two=True); k.box(X0 - .1, 2.95, z, X0 + .1, 3.1, z1 + .2, 'pt#e6e2d6', lm=20)
        zc0, zc1, xw = F, 21.6, X0 - 3.4; floor(k, (xw, zc0, X0, zc1), 'creamtile'); face(k, 'E', xw, zc0, zc1, 'pt#e8e2c8', y1=3.1); ceil(k, (xw, zc0, X0, zc1), 'pt#e8e4d8', 3.1); face(k, 'S', zc0, xw, X0, 'pt#e8e2c8', y1=3.1); face(k, 'N', zc1, xw, X0, 'pt#e8e2c8', y1=3.1); [tube2(k, X0 - 1.8, 3.02, z, on='tubec', ry=90) for z in (11, 15, 19)]
        for z in (10.2, 12.9, 15.6, 18.3):
            with k.at(X0 - 1.7, 0, z): k.lathe([(.22, 0), (.03, .03), (.03, .70), (.36, .71), (.36, .735), (.001, .735)], 'pl#e8e6dc', 20)
            for a in (40, 160, 280):
                with k.at(X0 - 1.7 + .62 * math.cos(math.radians(a)), 0, z + .62 * math.sin(math.radians(a)), ry=-a - 90): chair(k)
        for z in (9.6, 14.8, 20.0): P, N = plants.blob(np.random.default_rng(int(z * 10)), 26, (X0 + .15, 2.9, z), (.2, .35, .7), .5); plants.cards(k, P, N, .36, 'vine', np.random.default_rng(3), '#b4cf8a')
        face(k, 'E', X0, 21.6, B, wl, y1=EAVE); k.quad((X0, 3.1, 21.6), (X0, 3.1, F), (X0, EAVE, F), (X0, EAVE, 21.6), wl, lm=14); k.solid((X0 - .3, 0, F), (X0, 4, B))
    else:
        # the side stands open on its posts: a bay under a low roof, the cone counter in a painted wall at its near end, then a white room behind stone-faced columns; vines hang from the beam
        z0, z1, zb, xw, R_ = 9.6, 15.6, 27.4, X0 - SIDE, 3.62; W_ = lambda a, b, y0, y1, m, uv=None, lm=20: k.quad((xw, y0, b), (xw, y0, a), (xw, y1, a), (xw, y1, b), m, uv, lm); pl = 'pt#e6e2d6'
        floor(k, (xw, F, X0, zb), 'kfloor'); ceil(k, (xw, F, X0, zb), 'corr#e4e6e0', R_, lm=16); face(k, 'S', F, xw, X0, 'pt#cfcabb', y1=R_, lm=18); face(k, 'N', zb, xw, X0, pl, y1=R_, lm=18); face(k, 'E', X0, zb, B, wl, y1=EAVE); k.quad((X0, R_, zb), (X0, R_, F), (X0, EAVE, F), (X0, EAVE, zb), wl, lm=14); k.box(X0 - .07, R_ - .16, F, X0 + .05, R_ + .02, zb, post, skip='zZ', lm=6)
        W_(F, z0, 0, R_, pl); st_ = lambda a, b, y0, y1: W_(a, b, y0, y1, 'pt#a8d05a', None, 24) if late else W_(a, b, y0, y1, 'stripes', [[b, y0], [a, y0], [a, y1], [b, y1]], 24)
        for a, b, y0, y1 in ((z0, z0 + 1.0, 0, 2.5), (z1 - 1.0, z1, 0, 2.5), (z0 + 1.0, z1 - 1.0, 0, 1.02), (z0, z1, 2.5, R_)): st_(a, b, y0, y1)
        with k.at(xw + .02, 0, 0): sideW(k, z0 + .1, 2.62, z1 - .1, 3.52, .22, 'k_cones10' if not late else 'k_sign13'); k.box(0, 2.60, z0 + .08, .20, 3.54, z1 - .08, 'pl#d8dcc8', skip='x'); k.lamp('sign', 1, (.24, 2.67, z1 - .15), (0, 0, -(z1 - z0 - .3)), (0, .80, 0))
        [sideW(k, a, 1.12, a + .8, 2.42, xw + .012, 'k_price13') for a in (z0 + .1, z1 - .9)]; xb = xw - 2.9
        floor(k, (xb, z0 + .6, xw, z1 - .6), 'whitetile'); face(k, 'E', xb, z0 + .6, z1 - .6, 'whitetile', y1=2.9); face(k, 'S', z0 + .6, xb, xw, 'whitetile', y1=2.9); face(k, 'N', z1 - .6, xb, xw, 'whitetile', y1=2.9); ceil(k, (xb, z0 + .6, xw, z1 - .6), 'pt#f2f2ec', 2.9); tube2(k, xw - 1.4, 2.82, (z0 + z1) / 2, on='tubec', ry=90)
        k.box(xw - .55, 1.0, z0 + 1.0, xw + .28, 1.06, z1 - 1.0, 'steelt', r=.006); k.box(xw - .5, 0, z0 + 1.0, xw - .02, 1.0, z1 - 1.0, 'pl#e8e8e2', skip='X'); k.box(xw - .02, 1.02, z0 + .94, xw + .05, 2.5, z0 + 1.0, 'pl#dfe3dc', lm=0); k.box(xw - .02, 1.02, z1 - 1.0, xw + .05, 2.5, z1 - .94, 'pl#dfe3dc', lm=0)
        for i in range(12):
            with k.at(xw - .22 + .12 * (i % 2), 1.06, z0 + 1.5 + i * .16): k.cyl((0, 0, 0), (0, .11, 0), .006, 'mt#c98a3c', r1=.027, n=9, caps=False)
        for z in (z0 + 1.6, z0 + 2.9, z0 + 4.0): k.box(xb + .05, 0, z - .5, xb + .75, .88, z + .45, 'pl#eef0ee', r=.02); k.box(xb + .08, .88, z - .46, xb + .72, .90, z + .41, 'glassdark', lm=0)
        # the white room beyond: columns faced with dark stone, a lintel, freezers and posters along its back
        zc = np.linspace(z1 + .25, zb - .25, 5); xr = xw - 2.8; [k.box(xw - .24, 0, z - .24, xw + .20, 3.1, z + .24, 'blackt', r=.01) for z in zc]; W_(z1, zb, 3.1, R_, pl); floor(k, (xr, z1, xw, zb), 'whitetile'); ceil(k, (xr, z1, xw, zb), 'pt#f2f2ec', 3.1); face(k, 'E', xr, z1, zb, 'pt#f0eee6', y1=3.1); face(k, 'S', z1, xr, xw, 'pt#f0eee6', y1=3.1); face(k, 'N', zb, xr, xw, 'pt#f0eee6', y1=3.1)
        for i in range(4): z = (zc[i] + zc[i + 1]) / 2; tube2(k, xw - 1.4, 3.02, z, on='tubec', ry=90); sideW(k, z - .5, 1.15, z + .4, 2.95, xr + .012, 'k_poster' if not late else 'k_panel13' if p == 'k2013' else 'k_panel17') if i % 2 == 0 else [k.box(xr + .02, y, z - .95, xr + .34, y + .03, z + .95, 'steelt', lm=0) for y in (.9, 1.35, 1.8, 2.25)]; k.box(xr + .04, 0, z - .9, xr + .74, .88, z + .9, 'pl#eef0ee', r=.02) if i % 2 == 0 else [k.box(xr + .06, y + .03, z - .9 + j * .2, xr + .28, y + .20, z - .74 + j * .2, 'pt#' + ('9ccf4a', 'e8e2a0', '7ab83a', 'f0ece0')[(j + int(y * 7)) % 4], lm=0) for y in (.9, 1.35, 1.8, 2.25) for j in range(9)]
        [tube2(k, xw + 1.6, R_ - .07, z, on='tubeh') for z in (17.8, 23.6)]
        for z in np.arange(12.4, 27.2, .82): r = np.random.default_rng(int(z * 100)); P, N = plants.blob(r, 26, (X0 + .06, 3.18, z), (.24, .62, .52), .5); plants.cards(k, P, N, .40, 'vine', r, '#a9c47a')
        k.solid((xw - .3, 0, F), (xw, 4, zb)); k.solid((X0 - .3, 0, zb), (X0, 4, B)); k.solid((xw, 0, z0 + .9), (xw + .30, 1.1, z1 - .9)); k.solid((xw, 0, z1), (xw + .24, 3, zb))
    # red lanterns down the middle
    for z in ((12.2, 16.1, 20.0, 23.9) if p <= 'k2010' else (12.2, 20.0)): lantern(k, XM, EAVE - .32, z, 1.25)
def counter(k, p):
    """the far end: boards over a long steel counter, shelves of boxes behind it, rails for the queue"""
    late = p >= 'k2013'; early = p == 'k2008'; a, b = X0 + 1.0, X1 - .7; z = CNT; post = 'pl#1f4a9a' if p <= 'k2010' else 'pl#8a9094'
    for x in (a, b): k.box(x - .07, 0, z - .07, x + .07, 3.9, z + .07, post, r=.008); k.solid((x - .1, 0, z - .1), (x + .1, 3, z + .1))
    signbox(k, a - .15, 2.86, b + .15, 4.16, z - .16, .22, 'k_sign13' if late else 'k_sign08', 'pl#9aa08a'); [tube2(k, x, 2.80, z - .1, 1.2, 'tubek') for x in (a + 1.2, XM, b - 1.2)]
    signbox(k, a + .9, 2.10, b - .9, 2.75, z + 1.9, .1, 'k_sign13' if late else 'k_inner08', 'pl#9aa08a'); ceil(k, (a - .3, z - .1, b + .3, B), 'pt#e6e6de', 3.55, lm=14); [tube2(k, x, 3.46, z + 1.3, 1.2, 'tubek') for x in (XM - 1.8, XM + 1.8)]
    k.box(a, 0, z, b, 1.02, z + .06, 'steelt' if late else 'pl#c9ccc8', lm=24); k.box(a - .06, 1.02, z - .12, b + .06, 1.06, z + .62, 'steelt', r=.008); k.solid((a, 0, z - .1), (b, 1.1, z + .6)); k.solid((X0, 0, z), (a, 3, z + .1)); k.solid((b, 0, z), (X1, 3, z + .1))
    for x0, x1 in ((X0, a), (b, X1)): k.box(x0, 0, z - .02, x1, 2.86, z + .02, 'corr#d8dad4', lm=16)
    # the shelves
    bx = 'k_boxes13' if late else 'k_boxes08'; zb = B - .35; w = (b - a - 1.8) / 3
    for i in range(3): x0 = a + .3 + i * w; k.box(x0, .9, zb - .32, x0 + w - .06, 2.62, zb, 'blue%d' % 0 if False else ('pl#2f5fa8' if not late else 'pl#d8dcd4'), skip='z', lm=16); pqs(k, x0 + .04, .94, x0 + w - .10, 2.58, zb - .30, bx, 34); [k.box(x0 + j * (w - .06) / 3 - .012, .92, zb - .345, x0 + j * (w - .06) / 3 + .012, 2.6, zb - .32, 'aluw', lm=0) for j in range(4)]
    pqs(k, b - 1.35, 1.0, b - .25, 2.55, zb - .1, 'k_price13' if late else 'k_price08', 40); k.box(b - 1.38, .97, zb - .098, b - .22, 2.58, zb - .06, 'aluw', lm=0)
    # chests of ice, a fan, a clock
    for i in range(3): x = a + 1.1 + i * 2.2; k.box(x - .75, 0, z + 1.35, x + .75, .86, z + 2.0, 'pl#f0f2f0', r=.03); k.box(x - .70, .86, z + 1.38, x + .70, .885, z + 1.97, 'glassdark' if i % 2 else 'pl#e2e6e4', r=.004); k.box(x - .3, .4, z + 1.335, x + .3, .55, z + 1.35, 'pl#%s' % ('3f8a3a' if late else '2f6aa8'), lm=0)
    with k.at(a + .55, 0, z + 1.6, ry=160): standfan(k, 1.35)
    with k.at(X1 - .02, 2.9, z + 1.6, ry=-90): wallclock(k, .17)
    r = np.random.default_rng(7)
    for i in range(9): x = a + .8 + i * (b - a - 1.6) / 8; k.box(x - .10, 1.06, z + .20, x + .10, 1.06 + .05 * (1 + i % 3), z + .42, 'pa#' + (['86c03a', '9ad04a', 'b8dc6a'] if late else ['f0e8d0', 'c9dca0', 'e8c8a0'])[i % 3], r=.004)
    if early:                                                                                # flowers hung over the counter, tinsel
        for x in (XM - 1.6, XM + .2, XM + 1.9): P, N = plants.blob(r, 20, (x, 2.55, z + .3), (.22, .20, .2), .4); plants.cards(k, P, N, .24, 'fine', r, '#a9c08a'); [k.ball(*q, .025, 'pl#d8486a', 6, 5) for q in plants.blob(r, 12, (x, 2.5, z + .3), (.22, .16, .2), 0)[0]]
        for x in (XM - 1.0, XM + 1.4): lantern(k, x, 2.42, z + .25, .75)
    # the rails
    s = 'steelt'; zr = z - 1.05
    def railing(x0, z0, x1, z1):
        L = math.hypot(x1 - x0, z1 - z0); n = max(1, int(round(L / 1.1))); P = [(x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n) for i in range(n + 1)]
        [k.cyl((x, 0, q), (x, .95, q), .021, s, n=8) for x, q in P]; [k.tube([(x0, y, z0), (x1, y, z1)], .019 if y > .9 else .012, s, n=7) for y in (.95, .52, .14)]; m = int(L / .14); [k.cyl((x0 + (x1 - x0) * i / m, .14, z0 + (z1 - z0) * i / m), (x0 + (x1 - x0) * i / m, .52, z0 + (z1 - z0) * i / m), .007, s, n=4) for i in range(1, m)]; k.solid((min(x0, x1) - .03, 0, min(z0, z1) - .03), (max(x0, x1) + .03, 1., max(z0, z1) + .03))
    railing(a + 1.1, zr, b - 1.1, zr); [railing(x, zr - 1.6, x, zr) for x in (a + 1.1, XM, b - 1.1)] if p != 'k2010' else None
COLS = ['#8a1c1c', '#1a1c22', '#e9e6df', '#1f4a8a', '#22262c', '#7a8a94', '#a8141c', '#141a2a', '#c9b27a', '#1f5a3a', '#b8bcc0', '#5a1a22']
def crowd(k, p):
    """bikes ridden in and left along the walls, and those who came"""
    r = np.random.default_rng({'k2008': 3, 'k2010': 5, 'k2013': 9, 'k2017': 14}[p]); i = 0
    for z in np.arange(10.6, 25.4, .98): moto2(k, X1 - 1.12 + r.normal(0, .05), z, 180 + 22 + r.normal(0, 5), COLS[r.integers(12)], 'wave' if r.random() < (.78 if p <= 'k2010' else .4) else 'scooter', ['c8324a', 'e8e4dc', '24406a', None, '17181a'][r.integers(5)]) if r.random() < .86 else None
    for z in np.arange(17.4, 25.2, 1.02): moto2(k, X0 + 1.25 + r.normal(0, .05), z, 22 + r.normal(0, 5), COLS[r.integers(12)], 'wave' if r.random() < .6 else 'scooter', ['e8c23a', None, '3f7a54'][r.integers(3)]) if r.random() < .72 else None
    for x, z, a, c, kd_ in ((-5.6, -2.0, 88, '#22262c', 'wave'), (-6.6, -2.1, 92, '#a8141c', 'scooter'), (-7.9, -1.9, 90, '#1f4a8a', 'wave'), (5.7, -2.0, 90, '#e9e6df', 'scooter'), (6.7, -2.1, 86, '#1a1c22', 'wave')): moto2(k, x, z, a, c, kd_)
    tops = ['cl#dfe3e6', 'cl#c9485a', 'cl#3f6a94', 'cl#e8c86a', 'cl#6a8a5a', 'cl#2a3038', 'cl#d8a0b0', 'cl#8a5a3a', 'cl#f0ece0', 'cl#4a5a8a']; legs = ['cl#2a3038', 'cl#3a4a68', 'cl#23222a', 'cl#6a6458', 'cl#30343c']
    S = [(XM - 1.6, CNT - .55, -90, 0), (XM - .6, CNT - .6, -84, 0), (XM + .7, CNT - .55, -95, 0), (XM + 2.0, CNT - .6, -90, 0), (XM - .9, CNT - 2.2, -96, 0), (XM + 1.0, CNT - 3.1, -80, 0), (-.5, 22.6, 200, 1), (-1.1, 22.3, 20, 1), (.9, 19.4, 160, 1), (1.45, 18.9, -30, 1), (-1.9, 14.6, 170, 1), (-3.3, 13.2, 178, 0), (-3.4, 12.1, 184, 0), (-3.2, 11.0, 172, 0), (-1.2, 10.8, -60, 1), (1.3, 5.4, -92, 1), (-2.4, 3.2, -85, 1), (2.6, -1.3, 40, 1), (3.3, -1.0, 200, 1), (-1.9, -2.2, -60, 1)]
    if p != 'k2008': S = [(x - 2.55 if -3.6 < x < -3.1 and 10 < z < 14 else x, z, a, e) for x, z, a, e in S] + [(-6.4, 17.6, 150, 1), (-6.9, 18.3, -20, 1)]; [moto2(k, X0 - SIDE + 1.32, z, 200 + r.normal(0, 5), COLS[r.integers(12)], 'wave' if r.random() < .5 else 'scooter', ['c8324a', None, 'e8e4dc'][r.integers(3)]) for z in (19.6, 20.65, 22.8, 23.8, 24.9)]
    if p == 'k2017': S += [(-3.6, -2.8, 20, 1), (.4, -2.9, 120, 1), (1.0, -2.6, -80, 1), (4.4, -3.2, 160, 1)]
    for j, (x, z, a, eat) in enumerate(S):
        f = r.random() < .5
        with k.at(x, 0, z, ry=a): person(k, r.uniform(1.54, 1.64) if f else r.uniform(1.64, 1.74), tops[r.integers(10)], legs[r.integers(5)], skirt=['cl#8a2a3a', 'cl#2a3a5a', 'cl#d9c8a0'][r.integers(3)] if f and r.random() < .4 else None, long=f, cone_=bool(eat), step=r.uniform(-.06, .08), reach=1 if r.random() < .6 else -1, bag='cl#6a3a2a' if f and r.random() < .5 else None, coat=r.random() < .25, helmet_=['c8324a', 'e8e4dc', '24406a', '17181a', 'd9a03a'][r.integers(5)] if r.random() < (.12 if p == 'k2017' else .3) else None)
        k.solid((x - .2, 0, z - .2), (x + .2, 1.6, z + .2))
def kem(p, parts=None):
    k = Kit(lm=30); [f(k, p) for f in (parts or (front, hall, counter, crowd))]; k.solid((-14, 0, -5.2), (14, 1.5, -4.75)); k.solid((-14.4, 0, -4.8), (-14, 3, 0)); k.solid((14, 0, -4.8), (14.4, 3, 0)); return k
def made(p):
    k = kem(p); m = k.done(); m['people'] = k.__dict__.get('people', []); P, N, T = m['P'], m['N'], m['T']; g = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); b = (g * N[T].mean(1)).sum(1) < -1e-9; T[b] = T[b][:, ::-1]; return m
def portals():
    """where the sky comes in: over the street and at its two ends, by the clear strips of the roof"""
    o = [[-30, 13.5, -21.4, 60, 0, 0, 0, 0, 16.9], [-30, 0, -20, 0, 13.5, 0, 0, 0, 15.4], [30, 0, -20, 0, 13.5, 0, 0, 0, 15.4]]
    for a, b in STRIPS: o += [[X0, EAVE + .02, a, XM - X0, RIDGE - EAVE, 0, 0, 0, b - a], [X1, EAVE + .02, a, XM - X1, RIDGE - EAVE, 0, 0, 0, b - a]]
    return o
