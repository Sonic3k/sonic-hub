"""The dark bronzes of the garden: casts of statues of the first century BC and AD, here in a plain hand of their own. Each faces +z, stands or lies on y = 0, in metres; one colour, skinned by itself."""
import numpy as np, math
from sdf import ell, bone, path, box, ring, rot, half, fat, skin, smin
U = lambda v: np.asarray(v, float) / max(np.linalg.norm(v), 1e-9)
def frame(up, right): u = U(up); f = U(np.cross(np.asarray(right, float), u)); return np.stack([np.cross(u, f), u, f], 1)      # columns: to his left… x, up, the way he looks
def deer(turn=1, step=.0085, keep=.22):
    """one of the two deer: thin legs, the head up and turned aside"""
    P = [(ell((0, .600, .02), (.102, .122, .285)), .0), (ell((0, .615, .185), (.096, .135, .135)), .05), (ell((0, .605, -.205), (.108, .132, .140)), .05), (path([(0, .660, .265), (0, .760, .325), (0, .885, .345)], (.078, .056, .046)), .05)]
    h = rot('y', 28 * turn); c = np.array([0, .935, .350]); at = lambda x, y, z: c + h @ np.array([x, y, z])
    P += [(ell(at(0, .012, .010), (.046, .046, .066), h), .02), (path([at(0, .004, .045), at(0, -.022, .125)], (.034, .019)), .018), (ell(at(0, -.022, .134), (.017, .014, .014)), .006)]
    for s in (-1, 1):
        P += [(path([at(s * .030, .040, -.022), at(s * .080, .054, -.034), at(s * .132, .060, -.040)], (.013, .017, .003)), .008), (ell(at(s * .036, .022, .030), (.011, .009, .012)), .004)]
        P += [(path([(s * .062, .560, .205), (s * .058, .400, .205), (s * .053, .310, .198)], (.052, .029, .021)), .035), (path([(s * .053, .310, .198), (s * .051, .150, .205), (s * .050, .055, .206), (s * .050, .016, .222)], (.021, .0145, .016, .021)), .008)]
        P += [(path([(s * .066, .580, -.215), (s * .070, .430, -.165), (s * .063, .285, -.262)], (.078, .046, .021)), .035), (path([(s * .063, .285, -.262), (s * .058, .140, -.235), (s * .056, .055, -.228), (s * .056, .016, -.212)], (.021, .0145, .016, .021)), .008)]
    P += [(ell((0, .640, -.340), (.022, .045, .022)), .02)]
    return skin([(f, '#ffffff', k) for f, k in P], step, keep)
def curls(p):
    """the bronze's worked hair: small lumps"""
    q = p * 88; return .0052 * (np.sin(q[..., 0] + 1.3 * np.sin(q[..., 1])) * np.sin(q[..., 1] + 1.1 * np.sin(q[..., 2])) * np.sin(q[..., 2] + 1.2 * np.sin(q[..., 0])))
def man(J, hair=True, beard=False):
    """a body from where its joints are: P hips, C chest, H head, S E W shoulders elbows wrists, K A T knees ankles toes (left, right), look: the way the face turns"""
    v = {k: [np.array(q, float) for q in x] if isinstance(x[0], (tuple, list, np.ndarray)) else np.array(x, float) for k, x in J.items()}; P, C, H = v['P'], v['C'], v['H']; S, E, W, K, A, T = (v[k] for k in 'SEWKAT'); up = U(C - P); R = frame(up, S[0] - S[1]); m = lambda a, b, t: a + (b - a) * t; Q = []
    hipv = U(v['V'][0] - v['V'][1]) if 'V' in v else R[:, 0]; Rh = frame(up, hipv); hips = [P + hipv * .088 - up * .02, P - hipv * .088 - up * .02]
    Q += [(ell(P, (.158, .108, .112), Rh), .0), (ell(m(P, C, .48), (.132, .125, .094), R), .07), (ell(m(P, C, .95), (.158, .150, .108), R), .07), (bone(S[0] - R[:, 0] * .02, S[1] + R[:, 0] * .02, .052), .06), (bone(S[0] - R[:, 0] * .045 - R[:, 1] * .050, S[1] + R[:, 0] * .045 - R[:, 1] * .050, .062), .06)]
    Q += [(ell(m(P, C, 1.10) + R[:, 2] * .064 + R[:, 0] * .070 * s, (.078, .056, .030), R), .040) for s in (-1, 1)]; Q += [(ell(P - Rh[:, 2] * .040 - Rh[:, 1] * .03 + Rh[:, 0] * .066 * s, (.078, .080, .070), Rh), .040) for s in (-1, 1)]
    neck = (S[0] + S[1]) / 2; look = U(v['look']); ru = U(H - neck); side = U(np.cross(ru, look)); lk = U(np.cross(side, ru)); RH = np.stack([side, ru, lk], 1); h = lambda x, y, z: H + RH @ np.array([x, y, z])
    Q += [(bone(neck - ru * .01, h(0, -.055, -.012), .056, .050), .030), (ell(h(0, .018, -.012), (.074, .092, .092), RH), .018), (ell(h(0, -.045, .028), (.050, .056, .054), RH), .028), (path([h(0, .020, .080), h(0, -.014, .099), h(0, -.022, .090)], (.009, .012, .010)), .010), (ell(h(0, -.052, .080), (.022, .008, .010), RH), .008), (ell(h(0, -.082, .066), (.022, .018, .018), RH), .014)]
    Q += [(ell(h(.030 * s, .018, .076), (.018, .010, .012), RH), -.008) for s in (-1, 1)]; Q += [(ell(h(.030 * s, .012, .070), (.013, .009, .012), RH), .004) for s in (-1, 1)]; Q += [(ell(h(.076 * s, -.004, -.010), (.010, .027, .017), RH), .006) for s in (-1, 1)]
    if hair: Q += [(ell(h(0, .050, -.022), (.082, .074, .096), RH), .008), (ell(h(0, .000, -.056), (.076, .072, .058), RH), .010)]
    if beard: Q += [(ell(h(0, -.092, .050), (.046, .050, .044), RH), .016)]
    for s in (0, 1):
        Q += [(ell(S[s] - R[:, 0] * (.012 if s == 0 else -.012), (.056, .056, .056)), .045), (path([S[s], m(S[s], E[s], .18), m(S[s], E[s], .50), E[s]], (.048, .053, .047, .036)), .035), (path([E[s], m(E[s], W[s], .3), W[s]], (.038, .039, .026)), .014)]; d = U(v['hand'][s]) if 'hand' in v else U(W[s] - E[s]); a = U(np.cross(d, [0, 1, 0]) + 1e-3); b = np.cross(a, d); RW = np.stack([a, b, d], 1); w = lambda x, y, z: W[s] + RW @ np.array([x, y, z])
        Q += [(ell(w(0, 0, .050), (.038, .016, .045), RW), .012)] + [(path([w(.024 - .016 * i, 0, .080), w(.026 - .017 * i, -.006, .118 - .006 * abs(i - 1)), w(.025 - .0165 * i, -.022, .150 - .009 * abs(i - 1))], (.0100, .0092, .0075)), .006) for i in range(4)] + [(path([w(.030, 0, .030), w(.050, -.012, .070)], (.012, .009)), .008)]
        kn, an, to = K[s], A[s], T[s]; bk = U(np.cross(np.cross(kn - hips[s], an - kn) + 1e-6, an - kn)); bk = bk if bk @ (hips[s] - kn) > 0 else -bk
        Q += [(path([hips[s], m(hips[s], kn, .35), m(hips[s], kn, .75), kn], (.092, .086, .064, .053)), .045), (ell(kn, (.052, .055, .052)), .02), (path([kn, m(kn, an, .28) + bk * .020, m(kn, an, .68) + bk * .006, an], (.049, .057, .037, .031)), .022)]
        fd = U(to - an); Q += [(path([an - U(kn - an) * -.0 - fd * .032 + U(an - kn) * .045, an + fd * .055 + U(an - kn) * .022, to], (.030, .035, .022)), .020)]; sd = U(np.cross(fd, kn - an)); Q += [(path([to + sd * (.034 - .017 * i) - fd * .012, to + sd * (.035 - .0175 * i) + fd * (.026 - .005 * abs(i - (.6 if i else 0)))], .0105), .006) for i in range(5)]
    return Q
def dress(Q, step=.0105, keep=.17, hairy=None):
    b = None if hairy is None else (lambda p: np.where(np.linalg.norm(p - np.array(hairy[0]), axis=-1) < hairy[1], curls(p), 0.)); return skin([(f, '#ffffff', k) for f, k in Q], step, keep, b)
def sleeper():
    """the young satyr asleep on his rock at the north end of the pool, his feet to the water: he lies back in a hollow of the stone, his right arm thrown over his head, the left hanging, that side's knee up. Its foot (the plinth's top) is y = 0; 0578, 0595, 0608, 0610, 0617"""
    J = dict(P=(.06, .47, .10), C=(-.02, .615, -.245), H=(-.09, .735, -.42), S=[(.155, .60, -.27), (-.19, .625, -.225)], E=[(.375, .475, -.13), (-.262, .845, -.385)], W=[(.405, .37, .09), (-.01, .855, -.49)], hand=[(.0, -.35, .94), (.88, -.35, .10)], K=[(.235, .665, .405), (-.135, .585, .425)], A=[(.215, .285, .545), (-.175, .385, .775)], T=[(.225, .235, .70), (-.19, .425, .93)], look=(.18, .42, .88)); return dress(man(J), hairy=((-.09, .75, -.435), .135))
def reveller():
    """the old satyr at the south end: he lies back on his rock, his right arm up, snapping his fingers, the legs apart"""
    J = dict(P=(0, .10, .06), C=(-.02, .38, -.20), H=(-.03, .635, -.27), S=[(.165, .49, -.25), (-.200, .505, -.215)], E=[(.36, .29, -.36), (-.30, .74, -.10)], W=[(.38, .06, -.22), (-.22, .97, .00)], hand=[(.10, -.40, .90), (.15, .95, .20)], K=[(.24, .34, .47), (-.17, .14, .55)], A=[(.27, -.08, .52), (-.20, -.20, .78)], T=[(.31, -.12, .68), (-.24, -.21, .93)], look=(-.05, .25, .95)); return dress(man(J, beard=True), hairy=((-.03, .64, -.28), .14))
def seated():
    """the seated youth by the south walk: he sits on a rock, bent forward, one hand on the stone, the other over his thigh, a leg stretched out"""
    J = dict(P=(0, .10, .0), C=(.0, .435, .125), H=(.01, .705, .235), S=[(.185, .555, .150), (-.185, .535, .165)], E=[(.265, .290, .055), (-.200, .265, .290)], W=[(.255, .040, .075), (-.110, .150, .490)], hand=[(.10, -.25, .95), (.35, -.55, .75)], K=[(.150, .125, .475), (-.120, .215, .455)], A=[(.170, -.270, .690), (-.110, -.230, .420)], T=[(.180, -.315, .860), (-.120, -.290, .570)], look=(0, -.38, .92)); return dress(man(J), hairy=((.01, .72, .225), .135))
def runner(side=1):
    """one of the two young runners: bent forward at the start of the race, arms out"""
    J = dict(P=(0, .80, -.04), C=(.0, 1.10, .13), H=(.0, 1.36, .27), S=[(.18, 1.215, .15), (-.18, 1.215, .15)], E=[(.27, .985, .28), (-.27, .985, .20)], W=[(.22, .915, .50), (-.26, .855, .42)], K=[(.10 * side, .47, .12), (-.10 * side, .45, -.02)], A=[(.09 * side, .07, .16), (-.10 * side, .10, -.36)], T=[(.09 * side, .02, .33), (-.10 * side, .03, -.24)], look=(0, -.05, 1)); J['K'] = sorted(J['K'], key=lambda q: -q[0]); J['A'] = sorted(J['A'], key=lambda q: -q[0]); J['T'] = sorted(J['T'], key=lambda q: -q[0]); return dress(man(J), hairy=((0, 1.38, .25), .135))
def draped(arm=1, n=72, m=44):
    """one of the women in heavy cloth: the skirt falls in straight folds, a deep fold over the belt, a forearm held out. Her cloth is a net round her, her head and arms are skinned"""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False); y = np.linspace(0, 1.235, m); P = np.zeros((m, n, 3)); K = np.array([(0, .205, .175), (.06, .195, .165), (.45, .168, .140), (.74, .165, .135), (.80, .195, .160), (.86, .190, .155), (.98, .170, .130), (1.10, .196, .122), (1.175, .184, .098), (1.215, .125, .080), (1.235, .072, .064)])
    a, b = np.interp(y, K[:, 0], K[:, 1]), np.interp(y, K[:, 0], K[:, 2]); f = np.interp(y, [0, .1, .70, .79, .80, .95, 1.05, 1.235], [.019, .017, .010, .006, .011, .007, .005, .0]); g = np.cos(t * 15 + .8 * np.sin(t * 2)) + .45 * np.cos(t * 7 + 1.1); hem = .012 * np.cos(t * 5)
    for j in range(m):
        q = 1 + f[j] * g / a[j]; P[j] = np.stack([a[j] * q * np.sin(t), y[j] + hem * math.exp(-((y[j] - .80) / .02) ** 2), b[j] * q * np.cos(t) + .012 * math.sin(y[j] * 3)], 1)
    P = np.concatenate([P, P[:, :1]], 1); s = arm; H = np.array([0, 1.385, .015]); Q = [(bone((0, 1.20, .0), (0, 1.33, .008), .058, .050), .0), (ell(H + (0, .018, -.004), (.072, .094, .088)), .02), (ell(H + (0, -.045, .030), (.048, .054, .050)), .025), (path([H + (0, .018, .084), H + (0, -.016, .100)], (.009, .011)), .010), (ell(H + (0, .050, -.016), (.084, .070, .098)), .008), (ell(H + (0, .004, -.066), (.072, .070, .052)), .012), (ell(H + (0, -.052, .080), (.020, .008, .010)), .008)]
    for z in (-1, 1):
        S = np.array([z * .165, 1.150, .0]); E = np.array([z * .215, .915, .02]); W = np.array([z * .175, .930, .270]) if z == s else np.array([z * .190, .690, .085]); d = U(W - E); a_ = U(np.cross(d, [0, 1, 0]) + 1e-3)
        Q += [(ell(S, (.050, .056, .052)), .03), (path([S, E], (.046, .037)), .03), (path([E, (E + W) / 2, W], (.037, .035, .024)), .012), (ell(W + d * .045, (.034, .034, .040)) if False else bone(W, W + d * .075, .026, .022), .010)] + [(path([W + d * .070 + a_ * (.022 - .015 * i), W + d * (.140 - .008 * abs(i - 1)) + a_ * (.024 - .016 * i)], (.0095, .0075)), .005) for i in range(4)]
    return P, dress(Q, .0095, .22, ((0, 1.41, -.03), .13))
def head(kind=0):
    """a bust for a white post: 0 a bald old man, 1 a youth with short curls, 2 a bearded one with long hair, 3 a man with short hair; cut off below the collar bones"""
    H = np.array([0, .305, .015]); f = lambda x, y, z: H + (x, y, z); Q = [(box((0, .010, -.004), (.158, .090, .088), .055), .0), (ell((0, .070, .030), (.120, .060, .070)), .03), (ell((.105, .085, -.01), (.055, .040, .060)), .03), (ell((-.105, .085, -.01), (.055, .040, .060)), .03), (bone((0, .08, -.015), (0, .235, .000), .066, .056), .035), (ell(f(0, .024, -.010), (.076, .096, .094)), .02), (ell(f(0, -.046, .030), (.052, .058, .054)), .028), (path([f(0, .024, .082), f(0, -.014, .103), f(0, -.022, .092)], (.010, .0125, .010)), .010), (ell(f(0, -.054, .082), (.023, .009, .010)), .008), (ell(f(0, -.086, .068), (.024, .018, .018)), .014)]
    Q += [(ell(f(.031 * s, .018, .080), (.018, .010, .012)), -.008) for s in (-1, 1)] + [(ell(f(.031 * s, .012, .072), (.013, .009, .012)), .004) for s in (-1, 1)] + [(ell(f(.079 * s, -.004, -.006), (.011, .029, .018)), .006) for s in (-1, 1)] + [(path([f(-.045, .038, .080), f(0, .034, .092), f(.045, .038, .080)], .008), .010)]
    if kind: Q += [(ell(f(0, .052, -.022), (.084, .074, .098)), .008), (ell(f(0, .000, -.058), (.078, .074, .058)), .010)]
    if kind == 2: Q += [(ell(f(0, -.100, .046), (.052, .062, .046)), .014), (path([f(-.085, .02, -.02), f(-.092, -.08, -.015), f(-.082, -.16, .01)], (.022, .026, .018)), .012), (path([f(.085, .02, -.02), f(.092, -.08, -.015), f(.082, -.16, .01)], (.022, .026, .018)), .012)]
    Q += [(half((0, 1, 0), .0), -.002)]
    S = dress(Q, .0085, .24, ((0, .33, -.02), .15) if kind else None); return S
def rock(size, seed=1, step=.028, keep=.5, cut=()):
    """a block of travertine: a rounded box eaten into layers; cut: what is taken off it, the hollow somebody lies in"""
    r = np.random.default_rng(seed); a = np.array(size, float) / 2; G = [r.normal(0, 1, (40, 40, 40)) for _ in range(1)]; f = box((0, a[1], 0), a * .95, .05)
    from scipy.ndimage import map_coordinates, gaussian_filter
    N = [gaussian_filter(r.normal(0, 1, (48, 48, 48)), (q, q * .45, q), mode='wrap') for q in (4.0, 1.7, .8)]; N = [n / n.std() for n in N]
    def at(n, p, s): return map_coordinates(n, [((p[..., i] * s + 7) % 48) for i in range(3)], order=1, mode='grid-wrap')
    def bump(p): h = .030 * at(N[0], p, 16) + .013 * at(N[1], p, 24) + .006 * at(N[2], p, 26); return h - .024 * np.clip(at(N[1], p * np.array([.55, 1.7, .55]), 24) - .9, 0, 1)
    return skin([(f, '#ffffff', 0)] + [(q, '#ffffff', -.09) for q in cut], step, keep, bump)
HOLLOW = (ell((0, .86, .30), (.36, .43, .52)), ell((-.03, .86, -.10), (.29, .34, .34)), box((0, .74, .52), (.8, .20, .30), .06, rot('x', 14)))      # (where the sleeper lies: 0595)
LEG = [(112, 215), (150, 250), (190, 262), (250, 272), (310, 278), (355, 298), (383, 340), (393, 385), (372, 378), (345, 360), (300, 350), (250, 348), (210, 340), (150, 330), (138, 350), (165, 390), (215, 415), (250, 445), (268, 480), (270, 520), (255, 560), (225, 585), (198, 605), (195, 640), (212, 680), (245, 715), (280, 765), (310, 820),
       (330, 870), (325, 915), (345, 945), (400, 942), (470, 942), (520, 934), (560, 918), (585, 890), (575, 850), (545, 815), (500, 800), (455, 800), (425, 775), (405, 730), (412, 695), (418, 668), (430, 645), (480, 615), (525, 580), (560, 535), (585, 480), (600, 425), (618, 380), (630, 330), (625, 285), (600, 235), (560, 190), (510, 162), (450, 145), (390, 143), (330, 155), (280, 180), (240, 205), (205, 232), (150, 225)]
CUTS = [[(250, 226), (300, 205), (380, 190), (445, 200), (497, 238), (522, 292), (520, 330)], [(455, 262), (485, 300), (490, 345), (470, 380), (432, 392)], [(528, 378), (553, 365), (571, 388), (566, 420), (540, 440)], [(236, 694), (290, 655), (350, 664), (414, 660)], [(280, 600), (330, 560), (345, 505), (330, 450)], [(338, 690), (362, 770), (415, 845), (430, 905)], [(300, 690), (322, 770), (352, 850)], [(470, 850), (500, 882), (504, 926)], [(520, 832), (547, 862), (548, 912)], [(430, 590), (480, 560), (515, 505)]]
def off(P, L):
    """how far each point lies from a line of corners"""
    P, L = np.asarray(P, float), np.asarray(L, float); a, d = L[:-1], L[1:] - L[:-1]; t = np.clip(((P[:, None] - a) * d).sum(2) / np.maximum((d * d).sum(1), 1e-12), 0, 1); return np.linalg.norm(P[:, None] - a - d * t[..., None], axis=2).min(1)
def within(P, R):
    """is each point inside the ring?"""
    P, A = np.asarray(P, float), np.asarray(R, float); B = np.roll(A, -1, 0); x, y = P[:, :1], P[:, 1:]; c = (A[:, 1] > y) != (B[:, 1] > y); return ((c & (x < (B[:, 0] - A[:, 0]) * (y - A[:, 1]) / np.where(B[:, 1] == A[:, 1], 1e-12, B[:, 1] - A[:, 1]) + A[:, 0])).sum(1) % 2) == 1
def along(L, sp):
    """points every so far along a line"""
    L = np.asarray(L, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; t = np.linspace(0, s[-1], max(3, int(s[-1] / sp) + 1)); return np.stack([np.interp(t, s, L[:, 0]), np.interp(t, s, L[:, 1])], 1)
def carve(poly, cuts, sp, edge, high, soft, deep=.012, wide=.011):
    """a relief: what a face of stone is where a drawing was carved on it, from its edge (that far out) up to `high`; the grooves; its sides go back into the stone. → points, normals, triangles"""
    from scipy.spatial import Delaunay; A = np.asarray(poly, float); A = A if (A[:, 0] * np.roll(A[:, 1], -1) - np.roll(A[:, 0], -1) * A[:, 1]).sum() > 0 else A[::-1]; C = np.vstack([A, A[:1]]); R = along(C, sp)[:-1]; n = len(R); edge_ = np.vstack([R, R[:1]]); Q = []
    for c in cuts:
        q = along(c, sp); d = np.gradient(q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; o = np.stack([-d[:, 1], d[:, 0]], 1); Q += [q, q + o * wide, q - o * wide]
    (x0, y0), (x1, y1) = A.min(0), A.max(0); X, Y = np.meshgrid(np.arange(x0, x1, sp * 1.5), np.arange(y0, y1, sp * 1.5)); X = X + (np.arange(len(X)) % 2)[:, None] * sp * .75; F = np.stack([X.ravel(), Y.ravel()], 1); F = F[within(F, R)]; F = F[off(F, edge_) > sp * .8]
    if Q: Q = np.vstack(Q); Q = Q[within(Q, R)]; Q = Q[off(Q, edge_) > sp * .5]; F = F[np.linalg.norm(F[:, None] - Q, axis=2).min(1) > sp * .7]
    P = np.vstack([R, Q, F]) if len(Q) else np.vstack([R, F]); T = Delaunay(P).simplices; T = T[within(P[T].mean(1), R)]; a, b_, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; T = np.where(((b_ - a)[:, 0] * (c - a)[:, 1] - (b_ - a)[:, 1] * (c - a)[:, 0] < 0)[:, None], T[:, ::-1], T)
    d = np.minimum(off(P, edge_) / soft, 1); h = edge + (high - edge) * np.sqrt(1 - (1 - d) ** 2); h[:n] = edge
    for q in cuts: h -= deep * np.clip(1 - off(P, q) / wide, 0, 1) * np.minimum(d * 3, 1)
    V = np.column_stack([P, h]); N = np.zeros_like(V); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); [np.add.at(N, T[:, k], f) for k in range(3)]; N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]
    e = np.roll(R, -1, 0) - np.roll(R, 1, 0); o = np.stack([e[:, 1], -e[:, 0]], 1); o /= np.linalg.norm(o, axis=1)[:, None]; m = len(V); I = np.arange(n); J = np.roll(I, -1)
    V = np.vstack([V, np.column_stack([R, np.full(n, edge)]), np.column_stack([R, np.zeros(n)])]); N = np.vstack([N, np.column_stack([np.vstack([o, o]), np.zeros(2 * n)])]); return V, N, np.vstack([T, np.stack([m + n + I, m + n + J, m + J], 1), np.stack([m + n + I, m + J, m + I], 1)])
def paw(s=1):
    """the lion's leg carved on each end of the round benches, drawn off 0581: seen from its side, its toes towards the paving (x, times s), .97 m high, two curls behind its haunch; its back is in the stone"""
    at = lambda q: [((x - 110) / 950., (985 - y) / 868.) for x, y in q]; from math import cos, sin, pi; M = [carve(at(LEG), [at(c) for c in CUTS], .0125, .055, .160, .085)]
    for (x, y), r, h, turns in (((180, 165), .079, .150, 1.9), ((200, 318), .053, .135, 1.6), ((310, 320), .031, .105, 1.1)):
        c = at([(x, y)])[0]; k = np.linspace(0, 1, 26); a = -pi * .5 - k * turns * 2 * pi; q = r * .80 * (1 - .86 * k); M.append(carve([(c[0] + r * cos(t), c[1] + r * sin(t)) for t in np.linspace(0, 2 * pi, 26)[:-1]], [[(c[0] + b * cos(t), c[1] + b * sin(t)) for t, b in zip(a, q)]], .009, h - .012, h, .014, .014, .007))
    n = 0; T = []
    for m in M: T.append(m[2] + n); n += len(m[0])
    V, N, T = np.vstack([m[0] for m in M]), np.vstack([m[1] for m in M]), np.vstack(T)
    if s < 0: V, N, T = V * [-1, 1, 1], N * [-1, 1, 1], T[:, ::-1]
    return V, N, T, np.ones((len(V), 3))
