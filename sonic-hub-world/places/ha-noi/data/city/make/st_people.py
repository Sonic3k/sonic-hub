"""The people on the pavements: how they stand, sit on the low stools, walk; nobody in particular. Built like the riders of the estate's street (vb/make/xe.py), looking along +x with their right hand at +z, 1.64 m tall (she 1.55).
What each wears takes its colour in the page: the paints 'top', 'legs', 'skin', 'hair', 'acc' are places left open for it. Those who walk are drawn standing straight, every limb under a tag of its own, and the page moves them (street.js).
Each is a function of (k, q): q 1 as one sees it from a few steps, 0 from across the street."""
import numpy as np; from kit import *; from xe import limb, trunk, curve; from things_out import ell
SHOE, SOLE = 'mt#2a2320', 'mt#8a6a4a'
def cap(k, x, y, q, c='hair', peak=True):
    with k.at(x - .004, y + .035, 0): t = np.linspace(0, 1, 4 if q else 3); a = np.linspace(0, 2 * np.pi, 11 if q else 7, endpoint=False); P = np.array([[(.099 * np.cos(v) * np.cos(b * 1.5) ** .7, .095 * np.sin(b * 1.5), -.086 * np.sin(v) * np.cos(b * 1.5) ** .7) for v in a] for b in t]); k.ring(P, nrm(np.cross(np.roll(P, -1, 1) - np.roll(P, 1, 1), np.gradient(P, axis=0))), c, lm=0); peak and k.box(.07, -.002, -.06, .165, .012, .06, c, r=.004 if q else 0, lm=0)
def leafhat(k, x, y, q, tilt=-6):
    with k.at(x, y + .055, 0, rz=tilt):
        n = 16 if q else 8; k.lathe([(.215, 0), (.10, .092), (.012, .165), (1e-3, .168)], 'mt#dccb9a', n); k.lathe([(1e-3, .15), (.10, .082), (.208, .003)], 'mt#b9a26e', n)
        if q: [limb(k, [(.05, .05, s * .085), (.04, -.06, s * .072), (.03, -.14, .0)], (.005, .005, .005), 'acc', 4, 2) for s in (-1, 1)]
def head(k, x, y, q, style='short', turn=0, nod=0, mask=False):
    """its middle at (x, y): a skull, a jaw, hair; what there is of a face is only what one sees in passing"""
    with k.at(x, y, 0, ry=turn, rz=-nod):
        n, m = (10, 6) if q else (6, 4); ell(k, (.0, .0, 0), (.090, .116, .075), 'skin', n, m); ell(k, (.022, -.060, 0), (.062, .058, .054), 'skin', n - 2, m - 2) if q else None
        if q:
            ell(k, (.088, -.012, 0), (.014, .023, .012), 'skin', 5, 3); [ell(k, (-.004, -.006, s * .074), (.017, .029, .009), 'skin', 5, 3) for s in (-1, 1)]
            if mask: ell(k, (.040, -.050, 0), (.056, .048, .060), 'acc', 9, 6)
            else: ell(k, (.0765, -.058, 0), (.008, .005, .021), 'mt#8a5448', 5, 3)
            [(ell(k, (.0750, .014, s * .030), (.0075, .0055, .012), 'mt#1d1613', 5, 3), ell(k, (.0720, .033, s * .031), (.0065, .0035, .015), 'mt#2a201b', 5, 3)) for s in (-1, 1)]
        if style == 'short': ell(k, (-.016, .024, 0), (.090, .104, .082), 'hair', n, m); q and ell(k, (-.040, -.030, 0), (.060, .060, .070), 'hair', 8, 5)
        elif style == 'grey': ell(k, (-.024, .012, 0), (.082, .098, .080), 'mt#b9b5ac', n, m)
        elif style == 'tail': ell(k, (-.016, .024, 0), (.092, .108, .083), 'hair', n, m); limb(k, [(-.085, .02, 0), (-.135, -.03, 0), (-.125, -.16, 0), (-.10, -.25, 0)], (.030, .034, .026, .008), 'hair', 7 if q else 4, 2 if q else 1)
        elif style == 'long': ell(k, (-.016, .024, 0), (.093, .108, .085), 'hair', n, m); trunk(k, [(-.24, -.045, .030, .070), (-.12, -.052, .044, .078), (.0, -.040, .055, .080), (.05, -.03, .05, .07)], 'hair', 9 if q else 6, 2 if q else 1)
        elif style == 'cap': ell(k, (-.030, -.004, 0), (.070, .076, .078), 'hair', n, m); cap(k, 0, 0, q, 'acc')
        elif style == 'hat': ell(k, (-.018, .010, 0), (.088, .100, .082), 'hair', n, m); leafhat(k, -.012, .02, q)
MAN = [(.79, .0, .05, .08), (.80, .0, .108, .166), (.90, .0, .112, .165), (1.02, .0, .103, .154), (1.14, .004, .107, .162), (1.25, .0, .108, .176), (1.32, -.008, .092, .168), (1.37, -.012, .066, .116), (1.405, -.006, .050, .060)]
SHE = [(.77, .0, .05, .08), (.78, .0, .112, .168), (.88, -.004, .112, .166), (.98, .0, .090, .134), (1.08, .008, .096, .138), (1.17, .014, .110, .150), (1.25, .0, .094, .154), (1.295, -.008, .066, .108), (1.325, -.004, .046, .054)]
class Fig:
    """joints and the flesh between them"""
    def __init__(f, k, q, she=False): f.k, f.q, f.she = k, q, she; f.n, f.m = (7, 2) if q else (5, 1); f.s = .945 if she else 1.
    def leg(f, hip, knee, ankle, s, turn=0, shoe=SHOE, bare=False, wide=1., mat='legs'):
        k, n, m = f.k, f.n, f.m; hip, knee, ankle = (np.array(p, float) for p in (hip, knee, ankle)); r = np.array([.086, .078, .060, .050, .047]) * wide * (.96 if f.she else 1)
        if bare: limb(k, [hip, (hip + knee) / 2, knee + (hip - knee) * .06], (.088, .084, .078), mat, n, m); limb(k, [knee + (hip - knee) * .15, knee, (knee * .55 + ankle * .45) + [-.012, 0, 0], ankle], (.056, .050, .052, .031), 'skin', n, m)
        else: limb(k, [hip, (hip + knee) / 2, knee, (knee + ankle) / 2 + [-.008, 0, 0], ankle + (knee - ankle) * .04], r, mat, n, m)
        with k.at(*ankle, ry=turn * s): ell(k, (.052, -.044, 0), (.125, .036, .046), shoe, 8 if f.q else 5, 4 if f.q else 3); f.q and shoe == SOLE and ell(k, (.03, -.030, 0), (.085, .032, .036), 'skin', 8, 5)
    def arm(f, sh, el, wr, s, sleeve=.55, mat='top', fist=False, slim=1.):
        k, n, m = f.k, f.n, f.m; sh, el, wr = (np.array(p, float) for p in (sh, el, wr)); w = slim * (.90 if f.she else 1)
        if sleeve >= 1: limb(k, [sh + [0, .004, -s * .035], sh + [0, -.014, s * .010], (sh + el) / 2, el, wr + (el - wr) * .05], np.array([.040, .053, .050, .043, .032]) * w, mat, n, m)
        else: e = sh + (el - sh) * sleeve; limb(k, [sh + [0, .004, -s * .035], sh + [0, -.014, s * .010], e], np.array([.040, .054, .057]) * w, mat, n, m); limb(k, [e - (el - sh) * .12, el, wr], np.array([.040, .037, .025]) * w, 'skin', n, m)
        d = (wr - el) / max(1e-6, np.linalg.norm(wr - el)); h = wr + d * (.052 if not fist else .038); limb(k, [wr - d * .01, h, h + d * (.055 if not fist else .02)], (.024, .034 if not fist else .040, .016 if not fist else .03), 'skin', n if f.q else 4, 1); return h
    def body(f, S, mat='top', lean=lambda y: 0.): trunk(f.k, [(y, x + lean(y), d, w) for y, x, d, w in S], mat, 11 if f.q else 7, 2 if f.q else 1)
    def neck(f, a, b): limb(f.k, [a, b], (.050, .046) if not f.she else (.044, .040), 'skin', f.n, 1)
def upright(k, q, she=False, style='short', sleeve=.55, shoe=SHOE, bare=False, arms=None, stance=.0, wide=1., nod=0, turn=0, mask=False, shift=0., mat='top', lmat='legs'):
    """standing; arms: {side: (elbow, wrist)} for those that do not hang; stance: how far apart the feet, shift: the weight on one leg"""
    f = Fig(k, q, she); s_ = f.s; S = SHE if she else MAN; top = S[-1][0]; sh = (-.004, top - .062, (.146 if she else .172)); hy = .87 * s_
    with k.tagged('body'): f.body(S, mat); f.neck((-.006, top - .02, 0), (.012, top + .065, 0)); head(k, .022, top + (.127 if not she else .122), q, style, turn, nod, mask)
    for s in (-1, 1):
        with k.tagged('legR' if s > 0 else 'legL'): z = s * (.088 + stance * .25); f.leg((0, hy, s * .085), (.012 + (.02 if s * shift > 0 else 0), .465 * s_, z + s * stance * .5), (-.018 + (.05 if s * shift > 0 else 0), .085, s * (.082 + stance)), s, 9, shoe, bare, wide, lmat)
        with k.tagged('armR' if s > 0 else 'armL'):
            S_ = np.array(sh) * [1, 1, s]
            if arms and s in arms: f.arm(S_, np.array(arms[s][0]) * [1, 1, s], np.array(arms[s][1]) * [1, 1, s], s, sleeve, mat, True)
            else: f.arm(S_, S_ + np.array([-.032, -.272 * s_, s * .036]), S_ + np.array([.040, -.500 * s_, s * .030]), s, sleeve, mat)
    return f
STOOL = .27
def seated(k, q, she=False, style='short', sleeve=.55, arms=None, bow=.0, nod=8, shoe=SHOE, bare=False, knees=.14, feet=.0, seat=STOOL, mat='top', lmat='legs', turn=0, mask=False, crossed=False):
    """on a low stool, the knees as high as the lap, the back round; bow: how far bent forward"""
    f = Fig(k, q, she); s_ = f.s; b = bow; o = seat - STOOL; P = [(.245, -.03, .05, .09), (.265, -.035, .130, .172), (.36, -.035, .126, .170), (.47, -.02 + b * .12, .112, .156), (.59, .010 + b * .34, .112, .160), (.70, .050 + b * .62, .112, .172), (.775, .078 + b * .84, .092, .166), (.825, .096 + b * .98, .064, .112), (.855, .108 + b * 1.08, .048, .058)]
    P = [(y * (1 if y < .3 else (.3 + (y - .3) * s_) / y) + o, x, d, w * (.93 if she else 1)) for y, x, d, w in P]; T = P[-1]; top = T[0]; hx, hy = T[1] + .046 + b * .10, top + .108
    trunk(k, [(y, x - .004, d + .004, w + .004) for y, x, d, w in P[:3]] + [(P[3][0] - .02, P[3][1], P[3][2] - .01, P[3][3] - .01)], lmat, 11 if q else 7, 2 if q else 1); f.body([(P[2][0] - .035, P[2][1], .05, .09)] + [(P[2][0] - .03, P[2][1], P[2][2] + .006, P[2][3] + .006)] + P[3:], mat); f.neck((T[1] - .012, top - .02, 0), (hx - .010, hy - .055, 0)); head(k, hx + .004, hy + .012, q, style, turn, nod + b * 40, mask)
    for s in (-1, 1):
        K = np.array([.372 * s_, .468 * s_ + o * .6, s * knees]); A = np.array([.345 * s_ - .03 + feet * (s > 0), .085, s * (knees + .012)])
        if crossed and s > 0: K = np.array([.36, .560 + o * .6, .04]); A = np.array([.545, .300 + o * .6, -.05])
        f.leg((-.01, .345 + o, s * .085), K, A, s, 8, shoe, bare, 1.04, lmat); S_ = np.array([T[1] - .030, top - .060, s * (.140 if she else .164)]); e, w = (arms or {}).get(s, ((.215 + b * .25, .570 + o * .8, .185), (.375, .540 + o * .6, .100))); f.arm(S_, np.array(e) * [1, 1, s], np.array(w) * [1, 1, s], s, sleeve, mat, True)
    return f
def glass(k, x, y, z, c='gl#c9a45a'):
    with k.at(x, y, z): k.lathe([(.026, 0), (.033, .10)], c, 8)
# ─── who there is ───
def s_tea(k, q):
    """a man with a glass of tea before him, his arms on his knees"""
    seated(k, q, style='short', bow=.10, nod=2, arms={1: ((.235, .565, .190), (.415, .520, .060)), -1: ((.235, .565, .190), (.400, .505, .085))}); q and glass(k, .462, .505, .005)
def s_back(k, q):
    """leaning back, one leg over the other, in shorts"""
    seated(k, q, style='cap', bow=-.05, nod=-2, bare=True, shoe=SOLE, crossed=True, knees=.13, arms={1: ((.13, .585, .235), (.315, .600, .115)), -1: ((.10, .560, .245), (.285, .515, .160))})
def s_phone(k, q):
    """bent over a telephone"""
    seated(k, q, style='short', bow=.16, nod=20, arms={1: ((.245, .560, .175), (.420, .625, .045)), -1: ((.245, .560, .175), (.415, .615, .050))}); q and k.box(.452, .628, -.032, .462, .738, .030, 'gl#16181c', lm=0)
def s_seller(k, q):
    """the tea seller in her leaf hat, her hands in her lap"""
    seated(k, q, True, style='hat', sleeve=1., bow=.04, nod=4, shoe=SOLE, arms={1: ((.20, .545, .195), (.360, .500, .090)), -1: ((.20, .545, .195), (.350, .485, .070))})
def s_eat(k, q):
    """at a low table, a bowl before her"""
    seated(k, q, True, style='tail', bow=.16, nod=12, arms={1: ((.265, .610, .205), (.415, .735, .070)), -1: ((.255, .560, .190), (.440, .560, .095))}); q and [k.cyl((.445, .745, .062 + d), (.395, .790, .012 + d), .004, 'mt#c9a878', n=4, caps=False) for d in (0, .012)]
def s_old(k, q):
    """an old man in a white undershirt"""
    seated(k, q, style='grey', bow=.02, nod=0, sleeve=.8, bare=True, shoe=SOLE, mat='mt#dcdad2', arms={1: ((.12, .570, .235), (.330, .515, .155)), -1: ((.215, .560, .200), (.375, .500, .110))})
def t_arms(k, q):
    """arms folded"""
    upright(k, q, style='short', stance=.05, shift=1, nod=2, arms={1: ((.100, 1.085, .200), (.165, 1.120, -.060)), -1: ((.095, 1.075, .205), (.150, 1.155, -.080))})
def t_hip(k, q):
    """a hand on his hip"""
    upright(k, q, style='cap', stance=.07, shift=-1, turn=18, arms={1: ((-.040, 1.105, .335), (.055, .935, .195))})
def t_call(k, q):
    """a telephone at her ear, a bag at her side"""
    upright(k, q, True, style='long', stance=.02, shift=1, turn=-12, arms={1: ((.075, 1.010, .205), (.070, 1.255, .120)), -1: ((.050, 1.000, .170), (.160, .960, .020))}); k.box(-.03, .70, -.225, .09, .92, -.150, 'acc', r=.01 if q else 0, lm=0); q and limb(k, [(.03, .92, -.185), (.0, 1.10, -.170), (-.01, 1.25, -.125)], (.008,) * 3, 'acc', 4, 2)
def t_wait(k, q):
    """a bag held before her"""
    upright(k, q, True, style='tail', stance=.02, shift=-1, mask=True, sleeve=1., arms={1: ((.060, 1.010, .180), (.165, .900, .050)), -1: ((.060, 1.010, .180), (.165, .905, .040))}); k.box(.10, .66, -.13, .185, .88, .13, 'acc', r=.012 if q else 0, lm=0)
def w_man(k, q): upright(k, q, style='short')
def w_she(k, q): upright(k, q, True, style='tail', wide=.92)
def w_suit(k, q):
    """a house suit, jacket and trousers of one flowered stuff"""
    upright(k, q, True, style='long', sleeve=.75, shoe=SOLE, wide=1.12, lmat='top')
def w_old(k, q): upright(k, q, style='grey', bare=True, shoe=SOLE, mat='mt#dcdad2', nod=4)
def basket(k, q, fruit, seed):
    """a flat basket, heaped: litchis in June, greens"""
    n = 13 if q else 7; k.lathe([(1e-3, 0), (.17, 0), (.25, .075), (.255, .08), (.235, .078), (1e-3, .05)], 'mt#b98f55', n, sharp=(1, 3)); g = np.random.default_rng(seed); k.lathe([(.235, .07), (.19, .13), (.10, .165), (1e-3, .175)], fruit, n)
    for i in range(11 if q else 0): a = g.uniform(0, 6.28); r = .21 * g.random() ** .5; ell(k, (np.cos(a) * r, .075 + .10 * np.cos(r / .235 * 1.5) + .012, np.sin(a) * r), (.032, .028, .032), fruit, 5, 3)
def w_vendor(k, q):
    """she carries her shop: a pole over the shoulder, a basket at either end"""
    f = Fig(k, q, True); top = SHE[-1][0]; sh = np.array((-.004, top - .062, .146))
    with k.tagged('body'):
        f.body(SHE); f.neck((-.006, top - .02, 0), (.012, top + .065, 0)); head(k, .024, top + .122, q, 'hat', 0, 3); limb(k, [(.90, 1.225, .125), (.45, 1.315, .125), (0, 1.335, .125), (-.45, 1.315, .125), (-.90, 1.225, .125)], (.014, .017, .019, .017, .014), 'mt#a07c46', 6 if q else 4, 3 if q else 1)
        f.arm(sh, (.120, 1.060, .235), (.260, 1.265, .150), 1, 1., 'top', True)
    with k.tagged('load'):
        for x, fr, sd in ((.88, 'mt#9a2f33', 1), (-.88, 'mt#6f8f3a', 2)):
            with k.at(x, .30, .125): basket(k, q, fr, sd); [k.tube([(np.cos(a) * .25, .08, np.sin(a) * .25), (0, .925, 0)], .0035, 'mt#7a6a4a', n=3, caps=False) for a in np.arange(4 if q else 2) * (1.571 if q else 3.142) + .5]
    with k.tagged('armL'): S_ = sh * [1, 1, -1]; f.arm(S_, S_ + np.array([-.032, -.257, -.036]), S_ + np.array([.040, -.472, -.030]), -1, 1.)
    for s in (-1, 1):
        with k.tagged('legR' if s > 0 else 'legL'): f.leg((0, .87 * f.s, s * .085), (.012, .465 * f.s, s * .088), (-.018, .085, s * .082), s, 9, SOLE, False, 1.08)
SIT = dict(s_tea=s_tea, s_back=s_back, s_phone=s_phone, s_seller=s_seller, s_eat=s_eat, s_old=s_old); STAND = dict(t_arms=t_arms, t_hip=t_hip, t_call=t_call, t_wait=t_wait); WALK = dict(w_man=w_man, w_she=w_she, w_suit=w_suit, w_old=w_old, w_vendor=w_vendor)
