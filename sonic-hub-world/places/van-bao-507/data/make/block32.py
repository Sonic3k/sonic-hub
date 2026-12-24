"""The block itself: the open galleries and the stair on its west side, floor by floor (video 3110), and its outside. Metres as in the flat; storey n lies 3.2 m under n + 1, the fifth at 0, the ground at -13.4 (two street pictures put the windows of two storeys 3.16-3.26 apart, geo/svfit.py; the steps counted in the film, twelve of 15 and thirteen of 10.6 cm, come to the same)."""
from quarter import *; from flat import D; import halls; from halls import tiles, squeeze
XW, XO, XI = 1.66, -.30, -.04                                                    # the flats' wall; the balustrade's outer and inner face
P1, P2, P3, P4 = (-3.06, -3.50), (-6.48, -6.90), (-9.72, -10.12), (-13.02, -13.40); Z0, C4 = .07, -13.4   # the uprights along the gallery: south face, north face
WE, SE, DX, RL, RQ = .045, -.36, .34, -2.65, .308                                # 507's end of it, measured in the film where the camera turns round by the iron rail (3110: 27-34 s; make/endfit2.py): the end wall's west edge, the slab's edge, how far the door stands from its place in the flat's own plan, the rail's first long bar and the way to the next (nine of them). Till then the bay was 32 cm too short
# the stair, out of twenty-one frames of film 3110 solved together with its sizes, the gallery's cement tiles for a ruler (sfm/smodel.py, sclick.py, sfit.py: ± 3 cm)
WX, FX, FO = -3.71, -3.83, -4.09                                                 # the west parapet's inner face; the pierced wall over it, inner and outer face
M0, MM, M2, E1, E2 = -2.26, -2.10, -1.91, -.48, -.10                             # the two parapets back to back in the middle; the one under the gallery
ZL, WS, MS, ES = -3.10, -5.71, -5.82, -6.24                                      # the landing's south edge; where the parapets begin on it, the one under the gallery a step further down
WN, XN, XS, LN = -9.88, -10.16, -9.96, -9.78                                     # where they end; the wall across the well's head, north and south face
ZU, TU, NU = -6.08, .353, 13; ZD, TD, ND = -5.84, .356, 12                       # the flight up from the landing, the flight on down: first riser, tread, risers
POST = (-4.02, -3.80, -3.54, -3.08); FS, HS = -6.42, -10.35                      # the post at the landing's corner; the pierced wall's south end, the hall's opening
ST = 3.2; LAND = 1.38; CE = 2.79; R1 = LAND / NU; R2 = (ST - LAND) / ND; HN = {5: -13.66}
YF = {5: 0., 4: -3.2, 3: -6.4, 2: -9.6, 1: -12.8}; ceil_ = lambda n: CE if n == 5 else ST - .18
_w = lambda m, t=2.02, n='lime_n', nk=.55, **k: dict(map=m, nmap=n, color='#ffffff', tile=t if isinstance(t, list) else [t, t], rough=.9, nk=nk, **k)
M.update(roomdark=dict(color='#1c1a18', rough=.9, emi=(.10, .07, .04), lamp='panes'), louv=dict(map='louvre', nmap='louvre_n', color='#ffffff', tile=[.5, .5], rough=.5, nk=.9)); M.update(bulbg=dict(color='#ffffff', rough=.4, emi=(.92, .97, 1.), lamp='bulbg'), ochre=_w('ochre'), ochrewall=_w('ochrewall', [2.02, 2.9]), yellowold=_w('yellowold', 1.31, 'yellow_n', .8), yellowchip=_w('yellowchip', 2.02, 'yellow_n', .5), limewhite=_w('limewhite'), olive=_w('olive', [2.02, 2.9], nk=.3), mint=_w('mint', nk=.4), greywash=_w('greywash', nk=.7), skyblue=_w('limewhite') | dict(color='#c3d9ea'), bal=dict(map='bal', color='#ffffff', tile=[5.6, 1.5], clamp=True, rough=.92),
 gt5=dict(map='gtile5', color='#ffffff', tile=[.42, .42], rough=.42), gt3=dict(map='gtile3', color='#ffffff', tile=[.42, .42], rough=.42), gtc=dict(map='gtileC', color='#ffffff', tile=[.42, .42], rough=.42), oldcement=dict(map='oldcement', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.88, nk=.5), stepcement=dict(map='stepcement', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.9, nk=.5), plate=dict(map='plates', color='#ffffff', tile=[1, 1], clamp=True, rough=.35), plate2=dict(map='plate506', color='#ffffff', tile=[1, 1], clamp=True, rough=.4), chores=dict(map='chores', color='#ffffff', tile=[1, 1], clamp=True, rough=.85), notes=dict(map='notes', color='#ffffff', tile=[1, 1], clamp=True, rough=.8))
FL = {5: dict(e1='limewhite', e2='ochrewall', par='limewhite', stair='ochre', hall='limewhite', rec='olive', tile='gt5', col=('limewhite', 'limewhite', 'yellowchip', 'yellowold')), 4: dict(e1='limewhite', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt5', string='limewhite', col=('greywash', 'greywash', 'limewhite', 'limewhite')),
      3: dict(e1='limewhite', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt3', string='limewhite', col=('greywash', 'greywash', ('limewhite#ebdfcd', 'skyblue', 'limewhite', 'limewhite'), ('limewhite#f3eccb', 'limewhite#dbe5ef', 'limewhite', 'limewhite'))),
      2: dict(e1='limewhite#f0ddd7', e2='mint', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt3', string='mint', col=('greywash', 'limewhite#efe6dc', ('greywash#c9b8a8', 'limewhite#86bfca', 'mint', 'mint'), 'limewhite#dfe3cf')),
      1: dict(e1='yellowold', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt3', string='limewhite', col=('greywash',) * 4)}
def up(k, x0, z0, x1, z1, y, mat, lm=None): skin(k, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], None, ((x0 + x1) / 2, y + 9, (z0 + z1) / 2), mat, lm)
def dn(k, x0, z0, x1, z1, y, mat, lm=None): skin(k, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], None, ((x0 + x1) / 2, y - 9, (z0 + z1) / 2), mat, lm)
def wall(k, ax, c, a0, a1, y0, y1, sg, mat, holes=(), lm=None):
    """an upright plane at x or z = c from a0 to a1, seen from the side sg (+1 / -1) of it; holes (a, y, b, y)"""
    if ax == 'x': o, u = ((c, y0, a1), (0, 0, -1.)) if sg > 0 else ((c, y0, a0), (0, 0, 1.)); f = (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0)) if sg > 0 else (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0))
    else: o, u = ((a0, y0, c), (1., 0, 0)) if sg > 0 else ((a1, y0, c), (-1., 0, 0)); f = (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0)) if sg > 0 else (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0))
    k.panel(o, u, (0, 1., 0), a1 - a0, y1 - y0, mat, [f(h) for h in holes], lm, uv0=(float(k.rng.random() * 2), 0.) if mat.split('#')[0] in ('ochrewall', 'olive') else None)
def cap(k, a, b, w, h, mat='oldcement', drop=0.):
    """a rounded coping along a sloping or level top, from a to b (its middle, at the top of the wall)"""
    a, b = np.array(a, float), np.array(b, float); d = nrm(b - a); s = nrm(np.cross(d, [0, 1., 0])); u = np.cross(s, d); O = [(-w / 2, -.01), (-w / 2, h * .55), (-w / 2 + .035, h * .92), (0, h), (w / 2 - .035, h * .92), (w / 2, h * .55), (w / 2, -.01)]; P = np.array([[e + s * x + u * y for x, y in O] for e in (a, b)]); N = []
    for i in range(len(O)): p, q = np.array(O[max(0, i - 1)]), np.array(O[min(len(O) - 1, i + 1)]); t = q - p; n = np.array([-t[1], t[0]]); N.append(nrm(s * n[0] + u * n[1]))
    k.ring(P, np.array([N, N]), mat, closed=False, lm=24); 
    for e, sg in ((a, -1), (b, 1)): skin(k, [e + s * x + u * y for x, y in O], None, e + d * sg * 5, mat, lm=0)
def plate(k, ax, c, polys, sg, mat, lm=None, uv=None):
    """flat shapes in one plane: upright at x = c (corners (z, y)) or z = c (corners (x, y)), or level at y = c (corners (x, z)), seen from the side sg of it. One chart for all of them, so that no seam of light shows where they join. uv: (a, b) → metres on the picture"""
    P, T = [], []
    for q in polys: n0 = len(P); P += [tuple(p) for p in q]; T += [(n0, n0 + i, n0 + i + 1) for i in range(1, len(q) - 1)]
    A = np.array(P, float); C_ = np.full(len(A), float(c)); X = np.stack({'x': (C_, A[:, 1], A[:, 0]), 'z': (A[:, 0], A[:, 1], C_), 'y': (A[:, 0], C_, A[:, 1])}[ax], 1); n = np.zeros(3); n['xyz'.index(ax)] = sg
    T = [t if np.cross(X[t[1]] - X[t[0]], X[t[2]] - X[t[0]]) @ n > 0 else t[::-1] for t in T]; U = A + k.rng.random(2) * 3 if uv is None else np.array([uv(*p) for p in P], float); k.add(X, np.tile(n, (len(X), 1)), U, T, mat, A, lm)
def rect_(a0, b0, a1, b1): return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]
nose = lambda z: -LAND + R1 * (1 + (ZU - z) / TU)                                 # the line over the edges of the flight up from the landing, and of the flight on down
nose2 = lambda z: -LAND - R2 * ((ZD - z) / TD)
line = lambda a, b: (lambda z: a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]))
def cope(k, x0, x1, za, zb, ya, yb, h, mat='copecem', lm=26, seed=1, ax='z', ends=(1, 1), rough=1.):
    """a coping cast by hand along a sloping or level top, between x0 and x1, from (za, ya) to (zb, yb), h high over those: upright sides, the top rounded over, nowhere quite straight. ax: the axis it runs along"""
    n = max(2, int(np.ceil(abs(zb - za) / .2))); t = np.linspace(0, 1, n + 1); g = np.random.default_rng(seed * 97 + 5); w = x1 - x0; e = min(.045, w * .3); sm = lambda a: np.convolve(g.normal(0, 1, n + 5), np.ones(3) / 3, 'valid')[:n + 1] * a * rough
    O = np.array([(-.004, 0), (-.007, .5 * h), (.010, .78 * h), (e, .95 * h), (w / 2, h), (w - e, .95 * h), (w - .010, .78 * h), (w + .007, .5 * h), (w + .004, 0)]); d = np.gradient(O, axis=0); N0 = nrm(np.stack([-d[:, 1], d[:, 0]], 1)); s = np.sign(zb - za); k_ = (yb - ya) / (zb - za)
    dy, dl, dr = sm(.007), sm(.005), sm(.005); T_ = list(t); rows, ns = [], []
    def row(q, i, f=1., out=0.):
        z = za + (zb - za) * q + out; y = ya + (yb - ya) * q + out * k_; a = O.copy(); a[:, 1] = np.where(a[:, 1] > .5 * h, .5 * h + (a[:, 1] - .5 * h) * f, a[:, 1]) + dy[i] * (a[:, 1] > 0); a[:, 0] += np.where(a[:, 0] < w / 2, dl[i], dr[i]); X = np.stack([x0 + a[:, 0], y + a[:, 1], np.full(len(a), z)], 1); m = nrm(np.stack([N0[:, 0], N0[:, 1], -N0[:, 1] * k_], 1)); return X, m
    if ends[0]: X, m = row(0, 0, .35); rows.append(X); ns.append(nrm(m * [.6, .6, 1] - np.array([0, 0, s * .8]))); X, m = row(0, 0, .8, s * .018); rows.append(X); ns.append(nrm(m - np.array([0, 0, s * .3])))
    for i, q in enumerate(t): X, m = row(q, i, 1., s * .05 if (i == 0 and ends[0]) else -s * .05 if (i == n and ends[1]) else 0.); rows.append(X); ns.append(m)
    if ends[1]: X, m = row(1, n, .8, -s * .018); rows.append(X); ns.append(nrm(m + np.array([0, 0, s * .3]))); X, m = row(1, n, .35); rows.append(X); ns.append(nrm(m * [.6, .6, 1] + np.array([0, 0, s * .8])))
    P, N = np.array(rows), np.array(ns)
    if ax == 'x': P, N = P[..., [2, 1, 0]], N[..., [2, 1, 0]]
    q = np.cross(P[1, 4] - P[0, 4], P[0, 5] - P[0, 4]) @ N[0, 4]; k.ring(P, N, mat, closed=False, lm=lm, flip=q > 0)
    for i, (r, o) in enumerate(((P[0], -s), (P[-1], s))):
        if ends[i]: skin(k, list(r), None, r.mean(0) + (np.array([o * 9, 0, 0]) if ax == 'x' else np.array([0, 0, o * 9])), mat, lm=lm if w > .1 else 0)
def dips(za, zb, seed, rough=1.):
    """the ups and downs cope() gave a coping's top"""
    n = max(2, int(np.ceil(abs(zb - za) / .2))); return np.convolve(np.random.default_rng(seed * 97 + 5).normal(0, 1, n + 5), np.ones(3) / 3, 'valid')[:n + 1] * .007 * rough
def head(k, z0, s, A, B, h, mat, front=None, lm=30):
    """where two copings that lie side by side begin on one pillar they are one: mortar laid from crown to crown, one round face before both. A, B: (x0, x1, foot(z), the top's dips from here on); s: the way they run from z0"""
    D_, F_ = np.array([0, .018, .05, .09, .13, .17, .21]), np.array([.35, .8, 1, 1, 1, 1, 1]); c = [(q[0] + q[1]) / 2 for q in (A, B)]; T = np.linspace(0, 1, 9); z = z0 + s * D_
    top = [np.array([q[2](z_) + .5 * h + .5 * h * f + np.interp(d, (.05, .25), q[3][:2]) for z_, f, d in zip(z, F_, D_)]) + .0015 for q in (A, B)]; sink = .05 * (np.clip((D_ - .09) / .12, 0, 1) ** 2)[:, None] * np.sin(np.pi * T)[None] ** .5
    Y = top[0][:, None] * (1 - T) + top[1][:, None] * T - sink; X = np.broadcast_to(c[0] + (c[1] - c[0]) * T, Y.shape); P = np.stack([X, Y, np.broadcast_to(z[:, None], Y.shape)], -1); N = nrm(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); N = np.where(N[..., 1:2] < 0, -N, N)
    N[0] = nrm(N[0] - np.array([0, 0, s * .9])); q = np.cross(P[2, 4] - P[1, 4], P[1, 5] - P[1, 4]) @ N[1, 4]; k.ring(P, N, mat, closed=False, lm=lm, flip=q > 0)
    o = lambda w: [(-.007, .5 * h), (.010, .5 * h + .28 * h * .35), (min(.045, w * .3), .5 * h + .45 * h * .35)]; wa, wb = A[1] - A[0], B[1] - B[0]; ya, yb = A[2](z0), B[2](z0); R = [(A[0] - .004, ya)] + [(A[0] + a, ya + b) for a, b in o(wa)] + [(c[0], top[0][0]), (c[1], top[1][0])] + [(B[1] - a, yb + b) for a, b in o(wb)[::-1]] + [(B[1] + .004, yb)]
    skin(k, [(a, b, z0 - s * .002) for a, b in R], None, (c[0], ya, z0 - s * 9), front or mat, lm=lm)
def steps(k, xa, xb, z0, y0, n, rise, tread, sgn, mat='stepcement', lm=30, seed=3):
    """steps from their foot (z0, y0) going by sgn along z, as they are after thirty years: the edges rounded off, the middle of each side trodden a little hollow. One chart for the whole run"""
    X = np.linspace(xa, xb, 5); dip = np.array([0, .7, 1, .7, 0]) * .007; g = np.random.default_rng(seed); rows, ns, cs = [], [], []; up_, out = np.array([0, 1., 0]), np.array([0, 0, -sgn * 1.])
    def row(z, y, nn, f, c): rows.append(np.stack([X, y - dip * f, np.full(5, z)], 1)); ns.append(np.tile(nrm(nn), (5, 1))); cs.append(np.tile(hexlin(c), (5, 1)))
    for i in range(n):
        z, y = z0 + sgn * i * tread, y0 + i * rise; j = g.normal(0, .004); y1 = y + rise + (g.normal(0, .003) if i < n - 1 else 0)
        row(z, y, out, 0, '#b9b0a6'); row(z + sgn * .002 + j, y1 - .024, out, 0, '#ded6cc'); row(z + sgn * .008 + j, y1 - .008, out * .7 + up_ * .7, .6, '#efe8de'); row(z + sgn * .026 + j, y1, up_, 1, '#f3ece2')
        if i < n - 1: row(z + sgn * tread * .55, y1, up_, 1, '#ddd4ca'); row(z + sgn * tread, y1 + .001, up_, 0, '#c2b8ad')
    P, N = np.array(rows), np.array(ns); q = np.cross(P[1, 1] - P[0, 1], P[0, 2] - P[0, 1]) @ out; k.ring(P, N, mat, closed=False, lm=lm, flip=q > 0); k.K[-1] = k.K[-1] * np.array(cs).reshape(-1, 3)
def strip(k, x0, x1, za, ya, zb, yb, mat='stepcement#c9c3bc', th=.05):
    """the bicycles' strip up the middle: a plank of cement lying over the edges, its foot run out on the floor"""
    skin(k, [(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], None, ((x0 + x1) / 2, 40, (za + zb) / 2), mat, lm=26); s = np.sign(zb - za)
    for x, o in ((x0, -9), (x1, 9)): skin(k, [(x, ya, za), (x, yb, zb), (x, yb - R1 - .06, zb), (x, ya - .15, za + s * .1), (x, ya - .15, za)], None, (x + o, ya, (za + zb) / 2), mat, lm=14)
    skin(k, [(x0, ya - .15, za), (x1, ya - .15, za), (x1, ya, za), (x0, ya, za)], None, ((x0 + x1) / 2, ya, za - s * 9), mat, lm=14)
def pierced(k, y, lo, hi, top, rail, min_, mout, mjamb, n0=FS, n1=HS, slots=(), lm=30, foot=0., uv=None, bar=None):
    """the wall over the west parapet with its nine upright slots, a bar of concrete across them: lo, hi: its slots' foot and head as lines over z (from this floor), top: where the wall itself ends above"""
    Q, prev = [], n0; H = lambda f, z: y + f(z)
    for a, b in slots: Q += [[(prev, H(lo, prev) - .12), (prev, H(top, prev)), (a, H(top, a)), (a, H(lo, a) - .12)], [(a, H(hi, a)), (a, H(top, a)), (b, H(top, b)), (b, H(hi, b))]]; prev = b
    Q.append([(prev, H(lo, prev) - .12), (prev, H(top, prev)), (n1, H(top, n1)), (n1, H(lo, n1) - .12)]); Q.append([(WN + .02, y - .15), (WN + .02, H(lo, WN + .02) - .11), (n1, H(lo, n1) - .11), (n1, y - .15)]); plate(k, 'x', FX, Q, 1, min_, lm, uv)
    Q2 = [[(a, min(b, y + foot) if i in (0, 3) and len(q) == 4 and q[0][1] < H(hi, q[0][0]) - .1 else b) for i, (a, b) in enumerate(q)] for q in Q[:-1]]; plate(k, 'x', FO, Q2, -1, mout, 16)
    skin(k, [(FO, y + foot, n0), (FX, y + foot, n0), (FX, H(top, n0), n0), (FO, H(top, n0), n0)], None, (FX, y, n0 + 9), 'limepier', lm=24)
    for a, b in slots:
        for z, z_, o in ((a, a, -9), (b, b, 9)): skin(k, [(FO, H(lo, z) - .1, z), (FX, H(lo, z) - .1, z), (FX, H(hi, z), z), (FO, H(hi, z), z)], None, (FX, y, z + o), mjamb, lm=20)
        skin(k, [(FO, H(lo, a) + .02, a), (FX, H(lo, a) + .02, a), (FX, H(lo, b) + .02, b), (FO, H(lo, b) + .02, b)], None, (FX, y + 40, a), mjamb + '#a39a8e', lm=10); skin(k, [(FO, H(hi, a), a), (FX, H(hi, a), a), (FX, H(hi, b), b), (FO, H(hi, b), b)], None, (FX, y - 40, a), mjamb + '#a39a8e', lm=10)
        if rail: k.box(FO + .05, y + rail[0], b, FX - .035, y + rail[1], a, bar or mjamb, skip='zZ', lm=14)
def louvre(k, w, h, mat='pl#d9c184', leaves=2, frame='pl#d9c184', back='dark'):
    """closed shutters in the plane z 0, from x 0"""
    k.box(-.05, -.05, -.02, w + .05, h + .05, .012, frame, lm=0); lw = w / leaves
    for i in range(leaves):
        a = i * lw + .008; b = a + lw - .016
        for q in ((a, 0, a + .06, h), (b - .06, 0, b, h), (a + .06, 0, b - .06, .07), (a + .06, h - .07, b - .06, h), (a + .06, h * .5 - .035, b - .06, h * .5 + .035)): k.box(q[0], q[1], .012, q[2], q[3], .045, mat, r=.003, lm=0)
        for y0, y1 in ((.07, h * .5 - .035), (h * .5 + .035, h - .07)): k.quad((a + .06, y0, .026), (b - .06, y0, .026), (b - .06, y1, .026), (a + .06, y1, .026), mat.replace('pl#', 'louv#'), lm=40)
def panelled(k, w=.85, h=2.05, mat='pl#d9dcdf', frame=None):
    """an old panelled door in the plane z 0"""
    f = frame or mat; k.box(-.07, 0, -.03, 0, h + .07, .03, f, lm=0); k.box(w, 0, -.03, w + .07, h + .07, .03, f, lm=0); k.box(0, h, -.03, w, h + .07, .03, f, lm=0); k.box(0, .02, -.02, w, h, .0, mat, lm=30)
    for a, b, c, d in ((.09, .12, .40, .72), (.45, .12, .76, .72), (.09, .80, .76, .92), (.09, 1.02, .40, 1.95), (.45, 1.02, .76, 1.95)):
        k.box(a * w / .85, b, 0, c * w / .85, d, .004, 'mt#a9aeb2', lm=0); k.box((a + .03) * w / .85, b + .03, 0, (c - .03) * w / .85, d - .03, .014, mat, r=.006, lm=0)
    k.ball(w * .07, 1.0, .035, .022, 'me#b9b19a', 8, 6); k.box(w * .04, .9, 0, w * .1, 1.1, .006, 'me#8f897a', lm=0)
def irondoor(k, w=.86, h=2.05, c='#d6cfae', back='gl#2a1f1c'):
    """sheet iron below, a grille with something dark behind it above"""
    k.box(-.05, 0, -.02, 0, h + .05, .03, 'pl' + c, lm=0); k.box(w, 0, -.02, w + .05, h + .05, .03, 'pl' + c, lm=0); k.box(0, h, -.02, w, h + .05, .03, 'pl' + c, lm=0); k.box(0, .04, -.01, w, 1.05, .01, 'pl' + c, lm=20); k.box(.08, .12, .01, w - .08, .98, .018, 'pl' + c, r=.004, lm=0); k.quad((0, 1.05, -.03), (w, 1.05, -.03), (w, h, -.03), (0, h, -.03), back, lm=10)
    for x in np.linspace(.05, w - .05, 7): k.box(x - .005, 1.05, -.005, x + .005, h, .008, 'pl' + c, lm=0)
    for y in (1.05, 1.22, 1.46, 1.7, 1.94): k.box(0, y, -.004, w, y + .012, .009, 'pl' + c, lm=0)
def folding(k, w=1.0, h=2.05, c='#cfc8b4', back='gl#5a2a22'):
    """a lattice gate drawn shut before a door"""
    k.quad((0, 0, -.08), (w, 0, -.08), (w, h, -.08), (0, h, -.08), back, lm=12); n = 9
    for i in range(n): x = .02 + i * (w - .04) / (n - 1); k.box(x - .009, 0, -.006, x + .009, h, .006, 'pl' + c, lm=0)
    for y0 in (.2, .95, 1.6):
        for i in range(n - 1):
            x = .02 + i * (w - .04) / (n - 1); d = (w - .04) / (n - 1)
            for a, b in ((0, 1), (1, 0)): k.tube([(x, y0 + a * .22, .008), (x + d, y0 + b * .22, .008)], .005, 'pl' + c, n=4, caps=False)
    k.box(-.03, h, -.03, w + .03, h + .05, .03, 'pl' + c, lm=0)
def gate507(k):
    """507's sliding gate of thin uprights with a slotted band across its middle, on an angle iron that runs on over the cage; the number at its west edge, the bagua on the beam over it, wire, coil and switches in the corner (3110: 30-34 s, each place read there)"""
    g = 'pl#a9aba0'; z = Z0 - .045; b = lambda x0, y0, x1, y1, d=.018, m=g: k.box(x0, y0, z - d, x1, y1, z + d, m, lm=0)
    for x0, x1 in ((.485, .535), (1.459, 1.506)): b(x0, .035, x1, 2.19)
    for y0, y1 in ((.035, .089), (.957, 1.011), (1.105, 1.152), (2.142, 2.19)): b(.535, y0, 1.459, y1)
    for y0, y1 in ((.089, .957), (1.152, 2.142)):
        for i in range(35): x = .535 + (i + 1) * .924 / 36; b(x - .0068, y0, x + .0068, y1, .010)
    for i in range(3): v = 1.011 + (i + 1) * .094 / 4; b(.535, v - .005, 1.40, v + .005, .008)
    b(1.40, 1.011, 1.415, 1.105); b(1.415, 1.011, 1.459, 1.105, .006, 'pl#14120f')
    for v in (.40, .455, 1.618, 1.674): b(.535, v - .004, 1.459, v + .004, .013)
    k.box(-1.06, 2.200, Z0 - .05, 1.571, 2.250, Z0 - .044, g, lm=0); k.box(-1.06, 2.244, Z0 - .05, 1.571, 2.250, Z0 - .002, g, lm=0); k.box(1.535, 2.185, Z0 - .06, 1.575, 2.225, Z0 - .01, 'mt#b8b09c', r=.004, lm=0); k.box(1.508, .0, Z0 - .035, 1.561, 2.185, Z0, 'pl#cfc3a8', r=.003, lm=0, skip='yZ')
    k.box(.486, 1.826, z - .026, .635, 1.912, z - .019, 'pl#1f3566', lm=0); k.picture((.632, 1.829, z - .0265), (.489, 1.829, z - .0265), (.489, 1.909, z - .0265), (.632, 1.909, z - .0265), 'plate', lm=0)
    with k.at(1.028, 2.55, Z0 - .056, ry=180): k.cyl((0, 0, 0), (0, 0, .010), .062, 'mt#cdb98c', n=8); k.cyl((0, 0, .010), (0, 0, .013), .022, 'chrome', n=12)
    with k.at(1.585, 2.44, Z0 - .06, ry=180):
        for i in range(7): k.tube([((.075 + .010 * (i % 3)) * np.cos(a) + .008 * (i % 2), (.075 + .009 * (i % 4)) * np.sin(a) - .13 * (i > 4), .015 + .009 * i) for a in np.linspace(0, 2 * np.pi, 15)], .0045, ('mt#2a2624', 'mt#6d6657', 'mt#b9a26a')[i % 3], n=4, caps=False)
    for i in range(4): k.tube([(XW - .02 - .010 * i, 2.74 - .008 * i, P1[0]), (XW - .02 - .010 * i, 2.72 - .012 * i, Z0 - .35), (XW - .03 - .012 * i, 2.66, Z0 - .075), (1.60 + .010 * i, 2.48, Z0 - .07)], .005, 'mt#2c2826', n=4, caps=False)
    for y0 in (1.505, 1.56): k.box(1.515, y0, Z0 - .05, 1.553, y0 + .048, Z0 - .035, 'pl#e6e2d6', r=.003, lm=0)
def burner(k, C=('#5f3f2c', '#74503a', '#8f7762')):
    """the little tin house for burning votive paper, by the post at the rail's end (3110: 29.7 s from above, 83 s from the landing): four painted walls, a round mouth, a hipped roof, a lantern under a round hat"""
    c, r_ = 'mt' + C[0], 'mt' + C[1]; k.box(-.21, .0, -.19, .21, .018, .19, 'pine#a8784a', lm=0) if C[0] == '#5f3f2c' else None; k.box(-.15, .05, -.13, .15, .30, .13, 'mt' + C[2], r=.004, lm=0); [k.box(sx * .15 - .02, .0, sz * .13 - .02, sx * .15 + .02, .06, sz * .13 + .02, c, lm=0) for sx in (-1, 1) for sz in (-1, 1)]; k.box(-.17, .045, -.15, .17, .075, .15, c, lm=0)
    for x0, x1 in ((-.158, -.12), (.12, .158)): k.box(x0, .07, -.143, x1, .30, -.139, c, lm=0); k.box(x0, .07, .139, x1, .30, .143, c, lm=0)
    k.cyl((0, .17, -.139), (0, .17, -.146), .075, 'mt#1b1512', n=16); k.cyl((-.159, .17, 0), (-.166, .17, 0), .075, 'mt#1b1512', n=16)
    R0, R1 = [(-.185, -.165), (.185, -.165), (.185, .165), (-.185, .165)], [(-.075, -.07), (.075, -.07), (.075, .07), (-.075, .07)]
    for i in range(4): a, b_, c_, d = R0[i], R0[(i + 1) % 4], R1[(i + 1) % 4], R1[i]; skin(k, [(a[0], .30, a[1]), (b_[0], .30, b_[1]), (c_[0], .41, c_[1]), (d[0], .41, d[1])], None, ((a[0] + b_[0]) * 9, 3, (a[1] + b_[1]) * 9), r_, lm=0)
    dn(k, -.185, -.165, .185, .165, .299, c, lm=0); k.box(-.07, .41, -.065, .07, .50, .065, 'mt' + C[2], lm=0); [k.box(-.045, .425, q * .066 - .002, .045, .49, q * .066 + .002, 'mt#15100d', lm=0) for q in (-1, 1)]; [k.box(q * .071 - .002, .425, -.042, q * .071 + .002, .49, .042, 'mt#15100d', lm=0) for q in (-1, 1)]
    k.lathe([(.115, .50), (.112, .505), (1e-3, .575)], 'mt#a87a4e' if C[0] == '#5f3f2c' else r_, 14); k.lathe([(1e-3, .499), (.115, .50)], c, 14)
def bicycle(k, c='#9aa0a4', c2='#2a2a2c', r=.33, s=1.):
    """leaning on its stand along x, 1.75 m"""
    with k.at(0, 0, 0, s=s, rx=-6):
        for x in (-.52, .52): wheel(k, x, r, 0, r, .035)
        t = lambda a, b, q=.014, m=None: k.tube([a, b], q, m or 'gl' + c, n=6); A, B, C_, D_ = (-.12, .82, 0), (-.05, .29, 0), (.38, .80, 0), (-.52, r, 0); t(A, B); t(A, C_); t(B, (.40, .68, 0)); t((.36, .92, 0), (.42, .62, 0), .017); [t((.42, .62, z), (.52, r, z), .010) for z in (-.04, .04)]; [t(B, (D_[0], D_[1], z), .009) for z in (-.04, .04)]; [t(A, (D_[0], D_[1], z), .008) for z in (-.04, .04)]; t(A, (-.15, .95, 0), .012, 'me#b0b2b6'); ell(k, (-.17, .97, 0), (.13, .035, .075), 'pl' + c2, 10, 5); k.tube([(.33, .98, -.27), (.36, 1.0, -.1), (.36, .98, 0), (.36, 1.0, .1), (.33, .98, .27)], .011, 'me#b0b2b6', n=6); k.cyl((-.05, .29, -.05), (-.05, .29, .05), .085, 'me#77797d', n=14); [k.tube([(-.05, .29, z * 5), (-.05 + dx, .29 + dy, z * 5), (-.05 + dx, .29 + dy, z * 8.5)], .009, 'me#8f9196', n=5) for z, dx, dy in ((.014, .12, -.11), (-.014, -.12, .11))]
        [k.box(-.74, .702, z - .005, -.32, .712, z + .005, 'me#9a9ca0', lm=0) for z in (-.055, 0, .055)]; [k.box(x - .004, .703, -.055, x + .004, .711, .055, 'me#9a9ca0', lm=0) for x in (-.73, -.60, -.47, -.34)]; [k.tube([(x * r * 1.09 + cx, r + y * r * 1.09, 0) for x, y in ((np.cos(a), np.sin(a)) for a in np.linspace(.35 if cx < 0 else .7, 2.6 if cx < 0 else 2.5, 9))], .012, 'gl' + c, n=5) for cx in (-.52, .52)]; k.tube([(-.3, .3, .05), (-.34, .02, .17)], .008, 'me#8f9196', n=5)
def broom(k, c='#c9803a'):
    k.tube([(0, .45, 0), (0, 1.32, 0)], .013, 'pl#c99a5a', n=6); g = np.random.default_rng(3)
    for i in range(46): a, q = g.uniform(0, 6.283), g.uniform(0, 1) ** .5 * .15; k.tube([(.02 * np.cos(a), .5, .012 * np.sin(a)), (q * np.cos(a) * .6, .22, q * .35 * np.sin(a)), (q * np.cos(a), .0 + g.uniform(0, .05), q * .5 * np.sin(a))], .0035, 'mt' + c, n=3, caps=False)
def desk(k):
    """the yellow study desk with its shelves that had been put out on the landing (3110:95)"""
    m = 'pine#ecc472'; w, d = .95, .5; b = lambda *q: k.box(*q, m, r=.004, lm=26); b(0, 0, 0, .03, .74, d); b(w - .03, 0, 0, w, .74, d); b(0, .74, 0, w, .77, d + .03); b(.56, .5, .04, w - .03, .73, d - .02); b(.03, .1, .02, w - .03, .7, .035)
    b(0, .77, 0, .025, 1.86, .26); b(w - .025, .77, 0, w, 1.86, .26); b(-.03, 1.86, 0, w + .03, 1.89, .29); b(.025, .77, 0, w - .025, 1.86, .012); [b(.025, y, .01, w - .025, y + .02, .25) for y in (1.14, 1.22, 1.52)]; b(.52, 1.24, .02, .54, 1.52, .24); k.box(.2, .772, .12, .74, .78, .46, 'pa#e8dcc8', lm=0); k.box(.24, .782, .16, .78, .786, .5, 'pa#c84a4a', lm=0)
PIL = (P1, P2, P3, P4)                                                                                    # the uprights along the gallery
SLOTS = [(-6.269, -6.163), (-6.038, -5.930), (-5.756, -5.669), (-5.516, -5.384), (-5.230, -5.114), (-4.976, -4.872), (-4.736, -4.596), (-4.447, -4.325), (-4.180, -4.051), (-3.901, -3.776)]
WSLOT = [(-7.13, -7.32), (-7.42, -7.60), (-7.69, -7.90), (-8.00, -8.19), (-8.27, -8.45), (-8.52, -8.71), (-8.80, -9.01), (-9.10, -9.33), (-9.43, -9.69)]
# pictures laid straight out of the film (stpics.py): where each lies on its plane. name: (left edge, way along, foot, breadth, height)
PIC = dict(bal=(-9.8, 1, -1.5, 6.8, 2.5), stw=(-5.6, -1, -1.5, 4.4, 2.4), stm=(-10.25, 1, -1.5, 4.5, 2.6), stu=(-5.75, -1, -1.5, 4.3, 2.4), stl=(-5.75, -1, -3.3, 4.05, 2.9), ste=(-9.8, 1, -3.3, 3.6, 2.8), stp=(-6.3, -1, 0., 7.5, 2.8), stw4=(-5.6, -1, -1.5, 4.4, 2.4), stm4=(-10.25, 1, -1.5, 4.5, 2.6), stf=(-4.1, 1, 3.05, 3.85, 3.1), stc=(-.41, 1, 0., .37, 2.8), stq=(-3.06, -1, -1.4, .5, 4.2), bali=(-3.0, -1, 0., 3.6, 1.0), stme=(-2.26, 1, -1.42, .37, 1.12), stwe=(-3.91, 1, -1.42, .20, 1.26),
           stl4=(-5.75, -1, -3.3, 4.45, 3.0), ste4=(-10.2, 1, -3.3, 4.45, 3.0), stl3=(-5.75, -1, -3.3, 4.45, 3.0), ste3=(-10.2, 1, -3.3, 4.55, 3.0))
def pu(n, y=0.): a, s, b, w, h = PIC[n]; return lambda p, q: ((p - a) * s, q - y - b)
M.update({n: dict(map=n, color='#ffffff', tile=[v[3], v[4]], clamp=True, rough=.92) for n, v in PIC.items()})
M.update(slabedge=dict(map='slabedge', color='#ffffff', tile=[1, 1], clamp=True, rough=.93)); M.update(soffit=_w('soffit'), brownwash=_w('brownwash'), crosswall=_w('crosswall'), stairpink=_w('stairpink'), hallcream=_w('hallcream', [2.02, 2.9], nk=.3), limejamb=_w('limejamb')); M.update(postcem=dict(map='postcem', nmap='oldcement_n', color='#ffffff', tile=[1.6, 1.6], rough=.9, nk=.4)); M.update(copecem=dict(map='copecem', nmap='oldcement_n', color='#ffffff', tile=[1.2, .6], rough=.88, nk=.45), limepier=_w('limepier', 1.0), limefresh=_w('limefresh'), landcem=dict(map='landcem', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.9, nk=.4))
def slotted(k, za, zb, ya, yb, y0, y1, mat, west=None, wy=0., lm=30, slots=SLOTS, east=None, sill=None):
    """the concrete screen along the gallery between za and zb, its narrow upright slots from y0 to y1, its west face with a picture of its own"""
    H_ = [(a, y0, b, y1) for a, b in slots if a > za - .01 and b < zb]; u = pu('bal', wy)
    k.panel((XO, ya, za), (0, 0, 1.), (0, 1., 0), zb - za, yb - ya, west or mat, [(a - za, c - ya, b - za, d - ya) for a, c, b, d in H_], lm, uv0=u(za, ya) if west else None)
    k.panel((XI, ya, zb), (0, 0, -1.), (0, 1., 0), zb - za, yb - ya, east or mat, [(zb - b, (c if sill is None else sill) - ya, zb - a, d - ya) for a, c, b, d in H_], lm, uv0=pu('bali', wy)(zb, ya) if east else None)
    for a, c, b, d in H_: wall(k, 'z', a, XO, XI, c, d, 1, mat, (), 20); wall(k, 'z', b, XO, XI, c, d, -1, mat, (), 20); up(k, XO, a, XI, b, c, mat, 60 if sill is not None else 16); dn(k, XO, a, XI, b, d, mat, 16); sill is not None and skin(k, [(XI - .004, c, a), (XI - .004, c, b), (XI - .004, sill, b), (XI - .004, sill, a)], None, (-9, c, a), 'greywash#b9ada0', lm=60)
def pillar(k, p, y, h, mats, x0=XO, x1=XI):
    """an upright between its south and its north face; mats: west, south, east, north"""
    zs, zn = p; w, s, e, n = (mats,) * 4 if isinstance(mats, str) else mats
    for f, m in ((lambda: k.panel((x0, y, zn), (0, 0, 1.), (0, 1., 0), zs - zn, h, w if w != 'bal' else 'limewhite', (), 36), w), (lambda: k.panel((x0, y, zs), (1., 0, 0), (0, 1., 0), x1 - x0, h, s, (), 36, uv0=(.02, 0.) if s == 'stc' else None), s), (lambda: k.panel((x1, y, zs), (0, 0, -1.), (0, 1., 0), zs - zn, h, e, (), 36), e), (lambda: k.panel((x1, y, zn), (-1., 0, 0), (0, 1., 0), x1 - x0, h, n, (), 36), n)): f() if m else None
def gallery(k, n):
    """one storey of the gallery with the stair hall beside it"""
    f, y = FL[n], YF[n]; top = y + ceil_(n); e1, e2 = f['e1'], f['e2']; W5 = n == 5; low = 'greywash'; zq = ZD - (ND - 1) * TD; zn = ZU - (NU - 1) * TU if n > 1 else zq; hn = HN.get(n, -13.66); H_ = n in (3, 2); nw = -15.4 if n == 4 or H_ else C4 - .26; hn = {3: -12.95, 2: -12.86}.get(n, hn)      # (three: the bay behind the pier; two: the wide gate)
    # floors: the tiles between their margins of cement, the hall, the gallery of the north wing
    xt = {3: -.13, 2: -.15}.get(n, XI + .10); st = {3: (.026, -12.605), 2: (.032, -12.73)}.get(n, (.168, -4.004)); tiles(k, xt, C4, XW, -3.445, y, f['tile'], st); tiles(k, xt, -3.445, XW, Z0, y, f['tile'], (.168, -3.16));  up(k, SE, P1[0], XO, Z0, y - .003, 'oldcement'); up(k, XI + .06, -3.445, XW, -3.27, y + .002, 'oldcement')
    fm = {5: 'oldcement', 3: 'hall3cem', 2: 'hall2cem#e4e2e0'}.get(n, 'hall3cem'); fu = {3: (-2.80, -13.55), 2: (-2.48, -13.52)}.get(n, (-1.9, -12.4)); fu_ = None if W5 else (lambda a, c, o=fu: (a - o[0], o[1] - c))
    plate(k, 'y', y - .003, [rect_(FO, nw, M0, zn), rect_(M0, nw, M2 if W5 else ends(n + 1)[3], XN if W5 else ends(n + 1)[0]), rect_(M2 if W5 else ends(n + 1)[3], nw, XO, XN if W5 else zq)] if n > 1 else [rect_(FO, nw, XO, zq)], 1, fm, 24, fu_)
    up(k, XO, C4, xt, Z0, y - .003, 'oldcement') if n != 2 else plate(k, 'y', y - .003, [rect_(XO, C4, xt, Z0)], 1, fm, 20, fu_)
    if n == 4: tiles(k, FX, nw, -1.5, -13.66, y + .001, f['tile'])
    if W5: k.picture((SE, y - .27, P1[0]), (SE, y - .27, Z0), (SE, y - .003, Z0), (SE, y - .003, P1[0]), 'slabedge', 30); k.quad((SE, y - .27, Z0), (SE, y - .27, 2.7), (SE, y - .07, 2.7), (SE, y - .07, Z0), 'slabedge', [[1, 0], [0, 0], [0, .75], [1, .75]], 20); dn(k, SE, P1[0], XO, 2.7, y - .27, 'greywash', 10)
    else: wall(k, 'x', SE, P1[0], Z0, y - .30, y - .003, -1, f['par'], (), 14); dn(k, SE, P1[0], XO, Z0, y - .30, low, 8)
    H_ or (up(k, -1.5, -15.4, 9, C4, y - .001, 'gtc') if W5 else tiles(k, -1.5, -15.4, 9, C4, y - .001, f['tile']))
    for a, b, c, d in ((XO, C4, XW, Z0), (FO, nw, XO, zn), (-1.5, -15.4, 9, C4)): dn(k, a, b, c, d, y - .18, 'limewhite', 20)
    skin(k, [(FO, y - .18, zn), (M0, y - .18, zn), (M0, y - R1, zn), (FO, y - R1, zn)], None, (-2, y, 9), low, lm=14); wall(k, 'x', FO, nw, zn, y - .18, y, -1, low, (), 14)
    # the ceiling over it when nothing else gives one; beams at the uprights
    if W5: plate(k, 'y', top, [rect_(XO, C4, XW, P1[0] - .06), rect_(.145, P1[0] - .06, XW, Z0), rect_(-1.5, -15.4, 9, C4 - .26), rect_(XO, C4 - .26, 9, C4)], -1, 'limewhite', 20); plate(k, 'y', top, [rect_(FO, nw, XO, ZL + .02)], -1, 'stairpink', 20)
    for i, p in enumerate(PIL):
        zs, z1 = p; k.box(XO + .004, top - .26, z1 + .06, XW, top, zs - .06, 'limewhite' if n > 1 else low, skip='Y', lm=20)
        c_ = f['col'][i]; c_ = (c_,) * 4 if isinstance(c_, str) else c_; pillar(k, p, y, ceil_(n) - .26, ('bal', None, 'limewhite', 'limewhite') if W5 and i == 0 else (c_[0], None, *c_[2:]) if i == 0 else c_, x0=XO + .004)
        if i == 0: k.panel((-.41, y, zs), (1., 0, 0), (0, 1., 0), .37, ceil_(n) - .26, 'stc' if W5 else 'postcem', (), 40, uv0=(0., 0.) if W5 else None); k.panel((-.41, y - LAND, zs - .26), (0, 0, 1.), (0, 1., 0), .26, ceil_(n) - .26 + LAND, 'limewhite', (), 30); k.panel((XO, y - LAND, zs - .26), (-1., 0, 0), (0, 1., 0), .11, ceil_(n) - .26 + LAND, 'limewhite', (), 24); k.panel((-.41, y - LAND, zs), (1., 0, 0), (0, 1., 0), .37, LAND, 'postcem', (), 24)
    k.box(XO + .003, top - .22, C4, XO + .16, top, P1[0] - .06 if W5 else Z0, 'limewhite', skip='Y', lm=16)
    # the row of slots under its coping
    b = 'bal' if W5 else None; slotted(k, P2[0], P1[1], y - .30, y + .912, y - .172, y + .855, f['par'], b, y, east='bali' if W5 else None, sill=y); cope(k, XO, XI, P2[0], P1[1], y + .90, y + .90, .07, f['par'], 30, 11, ends=(0, 0)); k.solid((XO, y, P2[0]), (XI, y + 1., P1[0]))
    # first bay: a fat round rail, a thin one under it, bars by turns to the one and to the other (the fifth), a wall or the like lower down
    if n >= 3 or n == 1:
        g = 'pl#c8c0ac' if W5 else 'pl#8f9aa0'; X_ = lambda z: -.245 + .04 * (z - P1[0]) / (Z0 - P1[0]); bar = lambda y0, z0, y1, z1, r, m=6: k.cyl((X_(z0), y + y0, z0), (X_(z1), y + y1, z1), r, g, n=m, lm=0)
        bar(.885, P1[0] + .01, .878, Z0 - .15, .037, 14); bar(.66, P1[0], .66, RL + 8 * RQ, .010); bar(.095, P1[0], .095, RL + 8 * RQ, .010); [bar(.0, RL + i * RQ, .86, RL + i * RQ, .0095) for i in range(9)]; [bar(.02, RL + (i - .5) * RQ, .66, RL + (i - .5) * RQ, .0075) for i in range(9)]
        k.box(-.25, y, Z0 - .155, .075, y + .93, Z0, e1, r=.012, skip='yZ', lm=30)
    else: k.box(XO + .02, y, P1[0] - .04, XI, y + .95, Z0 - .1, f['par'], lm=20); cap(k, (-.17, y + .94, P1[0] - .04), (-.17, y + .94, Z0 - .1), .3, .06, f['par'])
    k.solid((XO, y, P1[0]), (XI, y + 1., Z0))
    # third bay: a solid parapet over the flight below; at the head of the stair one across
    u = pu('bal', y); GB, GE, PT = -.58, -6.95, .83
    west = [[(P3[1], y + GB), (P3[0], y + GB), (P3[0], y + .002), (P3[1], y + .002)], [(P3[0], y + GB), (GE, y + GB), (GE, y + PT), (P3[0], y + PT)], [(GE, y - 1.10), (-6.27, y - 1.80), (-6.27, y - .30), (P2[0], y - .30), (P2[0], y + PT), (GE, y + PT)]] + ([] if W5 else [[(-7.75, y + PT), (P2[0], y + PT), (P2[0], y + 1.42)]])
    plate(k, 'x', XO, west, -1, 'bal' if W5 else f['par'], 30, u if W5 else None); wall(k, 'x', XI, P3[0], P2[1], y, y + PT, 1, f['stair'], (), 30) if W5 else None; wall(k, 'x', XI, P3[0], GE, y + GB, y - .18, 1, low, (), 14); dn(k, XO, P3[0], XI, GE, y + GB, low, 16); skin(k, [(XO, y - 1.05, GE), (XI, y - 1.05, GE), (XI, y + GB, GE), (XO, y + GB, GE)], None, (0, y, -20), low, lm=14)
    cope(k, XO, XI, P3[0], P2[1], y + PT, y + PT, .13, CC5, 26, 12, ends=(0, 0)) if W5 else None; k.solid((XO, y, P3[1]), (XI, y + 1., P2[0]))
    if W5: 
        cw = 'yellowold#e6c480'; plate(k, 'z', XN, [[(M0, y), (XO, y), (XO, y + PT), (M0, y + PT)]], -1, cw, 30); plate(k, 'z', XS, [[(M0, y - .37), (XO, y - .37), (XO, y + PT), (M0, y + PT)]], 1, 'crosswall' if W5 else low, 30); dn(k, M0, XN, XO, XS, y - .37, low, 14); skin(k, [(M0, y - .37, XN), (XO, y - .37, XN), (XO, y, XN), (M0, y, XN)], None, (-1, y, -40), low, lm=10); cope(k, XN + .004, XS, MM - .11, XO, y + PT + .005, y + PT, .14, 'copecem#c0ac93', 26, 13, 'x', ends=(1, 0)); k.solid((M0 - .02, y, XN), (XO, y + 1., XS))
    # the east side: doors and windows of the flats, the white pier where one paint gives way to the other
    zs = -6.66; H1 = [(-4.58, y, -3.86, y + 2.2)]; J = [(-5.58, y + 1.88, -5.06, y + 2.16), (-6.29, y + 1.88, -5.77, y + 2.16)]; H2 = [(-11.02, y, -10.34, y + 2.16), (-12.47, y + .88, -11.64, y + 2.22)]; DW = (-8.1, y + .95, -7.14, y + 2.2) if n in (4, 2) else (-7.6, y + 1.2, -7.14, y + 2.2)
    if W5: J = J + [(Z0 - 1.429, y + 1.79, Z0 - .926, y + 2.055), (Z0 - 2.105, y + 1.79, Z0 - 1.613, y + 2.055)]
    if n == 4: H2, DW = [(-9.20, y, -8.10, y + 2.12)], (-12.16, y + .80, -11.44, y + 2.2)
    if n == 3: H2 = [(-11.22, y, -10.42, y + 2.12), (-12.78, y + 1.02, -11.80, y + 2.26)]
    if n == 2: H2, DW = [(-11.16, y, -10.36, y + 2.12), (-12.78, y + .76, -11.58, y + 2.22)], (-9.65, y + 1.2, -9.09, y + 2.14)
    wall(k, 'x', XW, zs, Z0, y, top, -1, e1, H1 + (J if n >= 3 else [] if n == 2 else [(-6.2, y + .88, -5.25, y + 2.2)])); wall(k, 'x', XW, C4, zs, y, top, -1, e2, H2 + [DW]); wall(k, 'z', C4, XW - .002, XW + .22, y, top, -1, e2, (), 20); k.box(XW - .07, y, -6.95, XW, top, zs, e1, r=.006, skip='XyY', lm=26); k.cyl((XW - .03, y, -3.6), (XW - .03, top, -3.6), .02, 'pl#d9d6cc', n=8)
    c506 = {5: '#e6e4da', 4: '#d9cfae', 3: '#c2c4b4', 2: '#8a8a84', 1: '#b9b4a4'}[n]
    with k.at(XW - .012, y, -4.58, ry=-90): irondoor(k, .72, 2.16, c506, 'cl#b9ad62' if W5 else 'gl#2a1f1c')
    if n >= 3:
        for a, b, c, d in J:
            with k.at(XW, b, a, ry=-90):
                w = c - a; hh = d - b; [k.box(*q, 'pl#e2dfd2', lm=0) for q in ((-.035, -.035, -.02, 0, hh + .035, .02), (w, -.035, -.02, w + .035, hh + .035, .02), (0, hh, -.02, w, hh + .035, .02), (0, -.035, -.02, w, 0, .02))]; k.quad((0, 0, -.06), (w, 0, -.06), (w, hh, -.06), (0, hh, -.06), 'gl#3a392e', lm=10); shut = W5 and a > -4; [k.quad((0, i * hh / 3 + (.0 if shut else .005), .004 if shut else .012), (w, i * hh / 3 + (.0 if shut else .005), .004 if shut else .012), (w, (i + (1 if shut else .95)) * hh / 3, -.004 if shut else -.02), (0, (i + (1 if shut else .95)) * hh / 3, -.004 if shut else -.02), 'gl#6d6c58' if not shut else 'gl#77745c', lm=0) for i in range(3)]
                if shut: [k.box(0, i * hh / 3 - .002, .003, w, i * hh / 3 + .002, .006, 'gl#3f5a48', lm=0) for i in (1, 2)]; [k.box(x_, .004, -.004, x_ + .012, hh - .004, .010, 'me#c9c9c4', lm=0) for x_ in (.004, w - .016)]
    elif n != 2:
        with k.at(XW, y + .88, -6.2, ry=-90): louvre(k, .95, 1.32, 'pl#d2a25a', 2, 'pl#d2a25a')
    if n in (5, 1):
      with k.at(XW - .012, y, -11.02, ry=-90): irondoor(k, .68, 2.12, {5: '#e0d3a2', 4: '#cfc5a6', 3: '#a9b0a6', 2: '#d9b06a', 1: '#c9c4b4'}[n], 'cl#c9b26a' if W5 else 'gl#2a1f1c')
    lc = {5: '#dcc684', 4: '#2b1d1b', 3: '#4a2a28', 2: '#d2a25a', 1: '#7a8a7a'}[n]
    if H_:
        with k.at(XW - .012, y, H2[0][0], ry=-90): halls.ochredoor(k, .80, 2.10) if n == 2 else irondoor(k, .80, 2.10, '#241513', 'gl#0b0908')
        a, b, c, d = H2[1]
        with k.at(XW, b, a, ry=-90): louvre(k, c - a, d - b, 'pl' + ('#cf9f5a' if n == 2 else '#4a1f1d'), 2, 'pl' + ('#cf9f5a' if n == 2 else '#3a1a18'))
        a, b, c, d = DW
        with k.at(XW, b, a, ry=-90): louvre(k, c - a, d - b, 'pl#55524d' if n == 2 else 'pl' + lc, 1, 'pl#55524d' if n == 2 else 'pl' + lc)
    elif n != 4:
        with k.at(XW, y + .88, -12.47, ry=-90): louvre(k, .83, 1.34, 'pl' + lc, 2, 'pl' + lc)
        a, b, c, d = DW
        with k.at(XW, b, a, ry=-90): louvre(k, c - a, d - b, 'pl#26241f' if W5 else 'pl' + lc, 1, 'pl#26241f' if W5 else 'pl' + lc)
    else: fourth(k, y)
    for z in (-4.92, -11.30):
        with k.at(XW - .006, y + 1.97, z, ry=-90): k.box(0, 0, 0, .15, .10, .004, 'pl#1b1a1c', lm=0); k.picture((.005, .006, .0045), (.145, .006, .0045), (.145, .094, .0045), (.005, .094, .0045), 'plate2', lm=0) if W5 and z > -5 else None
    for x, z in ((.8, -8.2), (-1.65, -11.6)) if n in (5, 3, 1) else ((.8, -8.2),):
        with k.at(x, top, z): k.cyl((0, 0, 0), (0, -.10, 0), .028, 'pl#e6e2d6', n=8); k.lathe([(1e-3, -.27), (.03, -.262), (.047, -.23), (.05, -.19), (.036, -.13), (.026, -.1)], 'bulbg', 12); k.lamp('bulbg', 0, (0, -.2, 0), r=.05)
    a_, b_, we = (.14 + DX, 1.16 + DX, WE if W5 else -.22) if n != 2 else (.20, 1.58, -.22); wall(k, 'z', Z0, we, XW, y, top, -1, e1, [(a_, y, b_, y + 2.06)]); up(k, a_, Z0, b_, Z0 + .12, y + .001, 'oldcement'); [wall(k, 'x', x_, Z0, Z0 + .12, y, y + 2.06, sg, e1) for x_, sg in ((a_, 1), (b_, -1))]; dn(k, a_, Z0, b_, Z0 + .12, y + 2.06, e1)
    if W5: k.box(.008, y + 2.417, Z0 - .055, XW, top, Z0, 'limewhite#dfd5c2', r=.006, skip='XYZ', lm=30)
    if n == 2:
        with k.at(b_ - .01, y, Z0 + .05, ry=180): halls.sheetgate(k, b_ - a_ - .02, 2.05)
        k.box(.80, y + 2.16, Z0 - .012, .95, y + 2.26, Z0 - .002, 'pl#2a3040', lm=0)
    elif n < 5:
        with k.at(1.16 + DX, y, Z0 + .05, ry=180): folding(k, 1.02, 2.03, {4: '#cfc8b4', 3: '#a9b0a6', 2: '#c9c4b4', 1: '#8f9aa0'}[n], 'mahd')
    # the far end: a parapet, behind it the gallery of the north wing going east into the dark
    if not H_: k.box(XI, y, C4 - .12, XW, y + .98, C4, 'ochre' if W5 else f['par'], skip='y', lm=30); cap(k, (XI, y + .98, C4 - .06), (XW, y + .98, C4 - .06), .22, .05); k.solid((XI, y, C4 - .12), (XW, y + 1., C4))
    if not H_: wall(k, 'z', -15.4, -1.5, 9, y, top, 1, f['rec'], [*([(-1.22, y, -.36, y + 2.06)] if n != 4 else []), (1.9, y + .85, 3.0, y + 2.2), (4.6, y + .85, 5.6, y + 2.2)]); n != 4 and wall(k, 'x', -1.5, -15.4, nw, y, top, 1, f['rec'])
    wall(k, 'x', 9, -15.55, C4, y, top, -1, low); wall(k, 'z', C4 - .12, XW, 9, y, y + .98, -1, 'limewhite'); k.box(XW, y + .98, C4 - .14, 9, y + 1.02, C4 + .02, 'oldcement', lm=10)
    if n in (5, 1):
        with k.at(-1.22, y, -15.4 + .012): irondoor(k, .86, 2.02, '#d6d2b4')
    for x, c, w in ((1.9, '#d6d0a4' if W5 else lc, 1.1), (4.6, '#1f2a24', 1.0)) if not H_ else ():
        with k.at(x, y + .85, -15.4): louvre(k, w, 1.35, 'pl' + c, 2, 'pl' + c)
    # a shaft of light beyond its parapet
    q = (XW + .02, C4, 9, -11.2); wall(k, 'z', q[3], q[0], q[2], y - .18, y + ST - .18, -1, 'limewhite', lm=6); wall(k, 'x', q[0] + .01, q[1], q[3], y - .18, y + ST - .18, 1, 'limewhite', lm=6); wall(k, 'x', q[2], q[1], q[3], y - .18, y + ST - .18, -1, 'limewhite', lm=6)
    # the hall at the head of the stair: its north wall (501's white door; on the fourth a window, farther back), the wide opening to the west over a parapet
    hall = f['hall']; hw = 'hallcream' if W5 else hall
    if n == 4: halls.leaflet(k, XO - .0015, y + .125, -6.955, -6.72, .185, 1); halls.leaflet(k, XO - .0015, y - .095, -6.955, -6.72, .17, 2)      # (3110: 166.5 s)
    if H_: (halls.hall3 if n == 3 else halls.hall2)(k, y, top, sys.modules[__name__]); n == 2 and halls.south2(k, y, top, sys.modules[__name__])
    else: wall(k, 'z', nw, FX, -1.5, y, top, 1, hw, [(-2.86, y, -2.01, y + 2.06)] if n != 4 else [(-3.38, y + .68, -2.22, y + 2.2)])
    if n == 4:
        with k.at(-3.38, y + .68, nw): louvre(k, 1.16, 1.52, 'pl#2b1d1b', 2, 'pl#2b1d1b')
        k.box(-1.94, y, nw, -1.62, top, nw + .12, hall, skip='yYz', lm=20)
    elif not H_:
        with k.at(-2.86, y, nw + .01): panelled(k, .85, 2.04, {5: 'pl#d3dbe2', 3: 'pl#1f1c1a', 2: 'pl#c9d6e0', 1: 'pl#8f8a80'}[n])
    par = 'stp' if W5 else {3: 'limefresh#e2d58a'}.get(n, f['stair']); pv = pu('stp', y) if W5 else None; o0, o1 = (HS, hn) if n > 1 else (-10.62, hn)
    for a, b in (((hn, HS),) if n > 1 else ((hn, -13.0), (-10.62, HS))): plate(k, 'x', FX, [rect_(b, y, a, y + .86)], 1, par, 30, pv); plate(k, 'x', FO, [rect_(b, y, a, y + .86)], -1, low, 16); cope(k, FO - .02, FX + .012, b, a, y + .86, y + .86, .06, 'limepier#fffaf0', 24, 14, ends=(0, 0), rough=1.6); k.solid((FO, y, a), (FX, y + 1.2, b))
    plate(k, 'x', FX, [rect_(HS, y + 2.50, hn, top)], 1, par, 24, pv); plate(k, 'x', FO, [rect_(HS, y + 2.50, hn, top)], -1, low, 16); dn(k, FO, hn, FX, HS, y + 2.50, hall, 16)
    for z, o in ((HS, -9), (hn, 9)): skin(k, [(FO, y + .86, z), (FX, y + .86, z), (FX, y + 2.5, z), (FO, y + 2.5, z)], None, (FX, y, z + o), 'limepier', lm=24)
    if not H_: wall(k, 'x', FX, nw, hn, y, top, 1, 'yellowold#e8d6a0' if W5 else hall, (), 26)
    wall(k, 'x', FO, nw if n != 3 else -13.65, hn, y, top, -1, low, (), 14)
    k.solid((FX - .2, y, nw - .3), (-1.5, y + 2, nw)); k.solid((-1.6, y, -15.4), (-1.5, y + 2, nw)) if n != 4 else None; k.solid((-1.5, y, -15.6), (9, y + 2, -15.4)); k.solid((XW, y, C4 - .15), (9, y + 1, C4)); k.solid((XW, y, C4), (XW + .3, y + 2, Z0)); k.solid((XO, y, Z0), (XW, y + 2, Z0 + .3)); k.solid((FO, y, nw if n != 3 else -13.72), (FX, y + 2, hn)); n == 3 and k.solid((-5.1, y, nw), (-4.95, y + 2, -13.6))
    for p in PIL: k.solid((XO, y, p[1]), (XI, y + 2.4, p[0]))
    k.solid((8.4, y, -15.4), (9, y + 1.2, C4))
CH = .165; CC5 = 'copecem#f3e3ca'                                                    # (the fifth's copings, darker and browner than those below)
def ends(n):
    """of the flight from the landing under storey n down to the next: where its parapets end in the hall below; where the one under the gallery begins on the landing; the middle one's seam and its east face (the lower two: make/lipfit.py: there one narrow pillar stands before both flights)"""
    return {5: (LN, ES, MM, M2), 4: (-10.05, -5.90, -2.15, -2.02)}.get(n, (-10.05, -5.78, -2.13, -2.01))
def lips(n):
    """the lips of the copings, heights from floor n over z: the west parapet's, the middle one's two halves, the one's under the gallery. No two storeys have them alike: every one was cast where it stands"""
    (LN, ES, *_), zu = ends(n), ends(n + 1)[0]
    if n == 5: return line((WS, -.216), (WN, .782)), line((MS, -.49), (XN, .83)), line((MS, -.52), (LN, -ST + .965)), line((ES, -.635), (LN, -ST + .957))
    if n == 4: return line((WS, -.56), (WN, .715)), line((MS, -LAND + 1.0), (zu, .93)), line((MS, -LAND + 1.0), (LN, -ST + 1.13)), line((ES, -LAND + 1.05), (LN, -ST + 1.13))
    return line((WS, -.45), (WN, .70)), line((MS, -LAND + .905), (zu, .98)), line((MS, -LAND + .905), (LN, -ST + 1.)), line((ES, -LAND + .95), (LN, -ST + .99))
def stair(k, n, under=True):
    """from storey n down to n - 1: a flight on the west side to a landing at the south end, another back north beside the gallery; low worn steps, a strip for bicycles up their middle, parapets under hand-cast copings, a pierced wall in the west (film 3110: 22-28 s from the gallery, 72-108 s down it, 133-146 s the storey below)"""
    f, y = FL[n], YF[n]; W5 = n == 5; yl = y - LAND; s, b, low = f['stair'], FL[n - 1]['stair'], 'greywash'; zt, zb = ZU - (NU - 1) * TU, ZD - (ND - 1) * TD
    (LN, ES, MM, M2), zu = ends(n), ends(n + 1)[0]; yw, ym, yo, ye = lips(n); sof = lambda z: nose(z) - .19
    if under:                                                                           # what is seen of it from the storey below: undersides, beams
        skin(k, [(FX - .02, y + sof(ZU), ZU), (MM, y + sof(ZU), ZU), (MM, y + sof(zt), zt), (FX - .02, y + sof(zt), zt)], None, (-3, y - 90, -8), 'soffit', lm=20); skin(k, [(MM, y + nose2(ZD) - .02 - .17, ZD), (E2, y + nose2(ZD) - .19, ZD), (E2, -ST + y - .19, zb), (MM, -ST + y - .19, zb)], None, (-1, y - 90, -8), 'soffit', lm=16) if n > 2 else None
        k.box(FX, yl - .34, ZU - .06, MM - .004, yl - .06, ZU + .16, 'soffit', skip='Y', lm=16); dn(k, FO, WS - .30, XO, ZL, yl - .16, low, 20); k.box(FX, y - .36, zt - .04, XO, y - .17, zt + .16, low, skip='Y', lm=14)
        for q in (FX, ): skin(k, [(q + .10, y + sof(ZU) - .22, ZU), (q + .10, y + sof(ZU), ZU), (q + .10, y + sof(zt), zt), (q + .10, y + sof(zt) - .30, zt)], None, (9, y, -8), low, lm=16); skin(k, [(q, y + sof(ZU) - .22, ZU), (q + .10, y + sof(ZU) - .22, ZU), (q + .10, y + sof(zt) - .30, zt), (q, y + sof(zt) - .30, zt)], None, (-3, y - 90, -8), low, lm=10)
    if under == 'only': return
    ql, qe = {5: ('stl', 'ste'), 4: ('stl4', 'ste4')}.get(n, ('stl3', 'ste3'))            # the lower flight's two walls, out of the film each for its storey
    # the two flights, the strip up each
    steps(k, WX, M0, ZU, yl, NU, R1, TU, -1, seed=n); steps(k, M2, XO, zb, y - ST, ND, R2, TD, 1, seed=n + 9)
    k.box(FX - .01, y - .6, zt, WX + .004, y - R1, WN + .03, 'stepcement', skip='y', lm=20); k.box(FX - .01, y - .3, zt - .04, WX + .004, y - .0025, zt + .001, 'stepcement', skip='y', lm=20); wall(k, 'x', M0, zt, XN if W5 else LN, y - .5, y - .003, -1, b if n > 1 else low, (), 20)
    strip(k, -3.085, -2.845, ZU + .22, yl + .035, zt - .03, y + .012); strip(k, -1.34, -1.10, zb - .30, y - ST + .035, ZD + .03, yl + .012)
    # the landing: its floor, its edge, a rail of concrete beams on bars and wires, the stout post at its corner
    plate(k, 'y', yl, [rect_(FO, FS, WX - .2, ZL), rect_(WX - .2, WS, WX, ZL), rect_(WX, ZU, M0, ZL), rect_(M0, MS, M2, ZL), rect_(M2, ZD, XO, ZL)], 1, 'stf' if W5 else 'landcem#e2e2e2', 30, (lambda a, c: (a + 4.1, -c - 3.05)) if W5 else None)
    skin(k, [(FO, yl - .16, ZL), (XO, yl - .16, ZL), (XO, yl, ZL), (FO, yl, ZL)], None, (-2, yl, 9), low, lm=14); skin(k, [(FO, yl - .16, FS), (FO, yl - .16, ZL), (FO, yl, ZL), (FO, yl, FS)], None, (-20, yl, -4), low, lm=14)
    px0, px1, pz0, pz1 = POST; pt = y + CE if W5 else yl + ST - .16; h = pt - yl
    for q, m in ((lambda m: k.panel((px1, yl, pz1), (0, 0, -1.), (0, 1., 0), pz1 - pz0, h, m, (), 34, uv0=(.02, .02)), 'stq' if W5 else 'postcem'), (lambda m: k.panel((px0, yl, pz1), (1., 0, 0), (0, 1., 0), px1 - px0, h, m, (), 30), 'postcem'), (lambda m: k.panel((px0, yl, pz0), (0, 0, 1.), (0, 1., 0), pz1 - pz0, h, m, (), 20), 'postcem'), (lambda m: k.panel((px1, yl, pz0), (-1., 0, 0), (0, 1., 0), px1 - px0, h, m, (), 30), 'postcem')): q(m)
    n < 5 and k.box(px1 - .02, yl, pz1 - .26, px1 + .16, yl + .20, pz1 - .06, 'postcem', r=.012, skip='y', lm=20)
    rt = 'postcem#d1b39c'; g = np.random.default_rng(n * 5 + 1); k.box(px1, yl + .665, ZL - .13, XO, yl + .835, ZL - .01, rt, r=.012, lm=30); skin_ = [(-4.01, yl + .705, pz0), (-3.88, yl + .705, pz0), (-3.88, yl + .925, pz0), (-4.01, yl + .925, pz0)]
    a, c = pz0, WS + .02
    for q, o in (((( -3.88, .705), (-3.88, .925)), (9, 0, 0)), (((-3.88, .925), (-4.01, .925)), (0, 60, 0)), (((-4.01, .925), (-4.01, .705)), (-9, 0, 0)), (((-4.01, .705), (-3.88, .705)), (0, -60, 0))): p0, p1 = q; skin(k, [(p0[0], yl + p0[1], a), (p1[0], yl + p1[1], a), (p1[0], yl + p1[1] - .055, c), (p0[0], yl + p0[1] - .055, c)], None, (-3.94 + o[0], yl + .8 + o[1], -4.6), rt, lm=30)
    wire_ = 'mt#4a3a30'
    for i, x in enumerate(np.arange(px1 + .16, XO - .04, .195)): k.cyl((x, yl, ZL - .07), (x, yl + (.67 if i % 3 else .69), ZL - .07), .0055, wire_, n=4)
    for i, z in enumerate(np.arange(pz0 - .10, WS + .1, -.195)): k.cyl((-3.945, yl, z), (-3.945, yl + .68, z), .0055, wire_, n=4)
    for h_ in (.14, .30, .47): k.box(px1, yl + h_, ZL - .076, XO, yl + h_ + .009, ZL - .066, wire_, lm=0); k.box(-3.95, yl + h_, WS, -3.94, yl + h_ + .009, pz0, wire_, lm=0)
    W5 and k.box(-3.93, yl + .02, WS + .015, -3.90, yl + 1.02, WS + .115, 'pine#e2a83c', r=.003, lm=26)                       # the yellow plank leaning at the rail's end
    if n == 4: k.box(-3.925, yl + .03, WS + .02, -3.905, yl + .72, pz0 - .02, 'tin#7a3f3c', lm=20); [k.box(-3.904, yl + .10, z, -3.900, yl + .13, z + .11, 'pl#c9c2b8', lm=0) for z in np.arange(WS + .12, pz0 - .2, .17)]; k.box(-1.02, yl, -3.62, -.80, yl + .14, -3.40, 'mt#4a3a34', lm=0); k.box(-1.0, yl + .16, -3.60, -.82, yl + .40, -3.42, 'mt#5a4038', r=.01, lm=16); k.box(-1.04, yl + .40, -3.64, -.78, yl + .43, -3.38, 'mt#4a3a34', lm=0)
    if n == 3:                                                                          # (3110: 181-184 s)
        g_ = np.random.default_rng(31); k.tube([(px1 + .03, yl + .56, ZL - .07), (-2.1, yl + .53, ZL - .075), (XO - .03, yl + .55, ZL - .07)], .003, wire_, n=4)
        for i in range(74):
            x = px1 + .10 + (XO - px1 - .2) * (i + g_.random()) / 74; l, w = .05 + .07 * g_.random(), .014 + .014 * g_.random(); c_ = ('#b9732c', '#a8612a', '#c98a44', '#8f5426')[i % 4]; q = g_.uniform(-.018, .018, 3); y_ = yl + .54; k.quad((x, y_, ZL - .068), (x + w, y_ + .004, ZL - .066), (x + w + q[0], y_ - l * .55, ZL - .056 + q[1]), (x + q[0], y_ - l * .5, ZL - .060 + q[1]), 'cl' + c_, lm=0, two=True); k.quad((x + q[0], y_ - l * .5, ZL - .060 + q[1]), (x + w + q[0], y_ - l * .55, ZL - .056 + q[1]), (x + w * .7 + q[2], y_ - l, ZL - .07), (x + .2 * w + q[2], y_ - l * .96, ZL - .074), 'cl' + c_, lm=0, two=True)
        for i in range(9): z = pz0 - .10 - .02 * i * g_.random() * 3; k.quad((-3.94, yl + .56, z), (-3.93, yl + .56, z - .03), (-3.925, yl + .46 - .05 * g_.random(), z - .035), (-3.935, yl + .47, z + .01), 'cl' + ('#b9732c', '#a8612a')[i % 2], lm=0, two=True)
        k.box(-3.915, yl + .02, WS + .02, -3.885, yl + .66, WS + .52, 'pine#33261f', lm=14)
    k.solid((FO, yl, ZL - .14), (XO, yl + .9, ZL + .1)); k.solid((FO, yl, FS), (-3.86, yl + .95, ZL)); k.solid((px0, yl, pz0), (px1, yl + 2, pz1))
    # the west parapet, its coping; its south end on the landing, its dark north end in the hall
    wm, um = ('stw', pu('stw', y)) if W5 else ('stw4', pu('stw4', y)); y0 = lambda z: max(nose(z), -LAND + .01) - .16
    plate(k, 'x', WX, [[(WS, yl - .02), (WS, y + yw(WS)), (ZU + .02, y + yw(ZU + .02)), (ZU + .02, yl - .02)], [(ZU + .02, yl - .02), (ZU + .02, y + yw(ZU + .02)), (WN, y + yw(WN)), (WN, y + y0(WN))]], 1, wm, 34, um); plate(k, 'x', WX - .2, [[(WS, yl), (WS, y + yw(WS)), (FS, y + yw(FS)), (FS, yl)]], -1, low, 20)
    plate(k, 'z', WS, [rect_(WX - .2, yl, WX, y + yw(WS))], 1, 'stwe' if W5 else 'limepier', 34, (lambda p, q: (.068 + (p - WX + .2) * .40, q - y + 1.42)) if W5 else None); skin(k, [(FX, y - .14, WN), (WX, y - .14, WN), (WX, y + yw(WN), WN), (FX, y + yw(WN), WN)], None, (-3.8, y, -40), 'limepier#b3998a' if W5 else 'greywash#ab9c92', lm=26)
    cope(k, WX - .205, WX, WS, WN, y + yw(WS), y + yw(WN), CH, CC5 if W5 else 'copecem#d9d3cd', 30, 21 + n); k.solid((FO, yl, WN), (WX + .02, y + 1.2, WS))
    # the pierced wall over it. The fifth's reaches the ceiling, those below the flight above
    lo = lambda z: yw(z) + CH - .01
    if W5: pierced(k, y, lo, lambda z: 2.50, lambda z: CE, (1.12, 1.27), 'stp', low, 'limejamb', slots=WSLOT, uv=pu('stp', y), foot=yl - y, bar='stairpink'); k.box(FO, y + 2.51, FS, FX, y + CE, POST[3] - .004, 'stairpink', skip='Yz', lm=20)
    else: hi = lambda z: ST + sof(z) - .26; pierced(k, y, lo, hi, lambda z: ST + sof(z) + .05, (.74, .87), 'brownwash', low, 'limejamb', slots=WSLOT, foot=yl - y, bar='brownwash')
    if W5: hb = 'stairpink'; k.box(FX, y + 2.60, P2[1] + .10, XO, y + CE, P2[0] - .08, hb, skip='Y', lm=20); k.box(FX, y + 2.56, P3[1], XO, y + CE, P3[0] - .06, hb, skip='Y', lm=20)
    # the two parapets in the middle, each under its own coping, on one end post
    ze = XN if W5 else zu; mm, u = ('stm', pu('stm', y)) if W5 else ('stm4', pu('stm4', y)); plate(k, 'x', M0, [[(MS, yl - .02), (MS, y + ym(MS)), (ZU + .02, y + ym(ZU + .02)), (ZU + .02, yl - .02)], [(ZU + .02, yl - .02), (ZU + .02, y + ym(ZU + .02)), (ze, y + ym(ze)), (ze, y + y0(ze))]], -1, mm, 34, u)
    plate(k, 'x', MM, [[(MS, yl - .30), (MS, y + ym(MS)), (XS if W5 else zu, y + ym(XS if W5 else zu)), (XS if W5 else zu, y + sof(XS if W5 else zu))]], 1, 'stu' if W5 else s, 30, pu('stu', y) if W5 else None)
    plate(k, 'x', M2, [[(MS, yl - .62), (MS, y + yo(MS)), (LN, y + yo(LN)), (LN, y - ST - .02)]], 1, ql, 30, pu(ql, y)); plate(k, 'x', M0 + .004 if n < 5 else MM, [[(ZU - .3, y + nose2(ZU - .3) - .19), (ZU - .3, y + yo(ZU - .3)), (LN, y + yo(LN)), (LN, y - ST - .02)]], -1, b, 20)
    plate(k, 'z', MS, [rect_(M0, yl, MM, y + ym(MS)), rect_(MM, yl, M2, y + yo(MS))], 1, 'stme' if W5 else 'limepier', 40, (lambda p, q: ((p - M0) * .78, q - y + 1.42)) if W5 else None); skin(k, [(M0, y - ST, LN), (M2, y - ST, LN), (M2, y + yo(LN), LN), (M0, y + yo(LN), LN)], None, (-2.1, yl, -60), 'greywash', lm=26)
    if not W5: plate(k, 'x', MM, [[(MS, y + ym(MS) - .02), (MS, y + yo(MS)), (MS - .24, y + yo(MS - .24)), (MS - .24, y + ym(MS - .24) - .02)]], -1, b, 24)
    cc = CC5 if W5 else 'copecem#d9d3cd'; o_ = 0. if W5 else .03; cope(k, M0, MM + o_, MS, ze, y + ym(MS), y + ym(ze), CH, cc, 30, 31 + n, rough=1. if W5 else 1.5); cope(k, MM + .003 - o_, M2, MS, LN, y + yo(MS), y + yo(LN), CH, cc, 30, 41 + n, rough=1. if W5 else 1.5)
    rg = 1. if W5 else 1.5; head(k, MS, -1, (M0, MM + o_, lambda z: y + ym(z), dips(MS, ze, 31 + n, rg)), (MM + .003 - o_, M2, lambda z: y + yo(z), dips(MS, LN, 41 + n, rg)), CH, cc, 'limepier' if n == 3 else None)
    if n > 2: (_, _, m_, _), d_, r_ = ends(n - 1), YF[n - 1], 1.5; ym_ = lips(n - 1)[1]; head(k, LN, 1, (M0, m_ + .03, lambda z: d_ + ym_(z), dips(MS, LN, 30 + n, r_)[::-1]), (MM + .003 - o_, M2, lambda z: y + yo(z), dips(MS, LN, 41 + n, rg)[::-1]), CH, 'copecem#d9d3cd')
    if W5: c_, s_ = np.array([-2.10, y + yo(LN) + .082]), np.array([[.034, .006], [-.004, .021]]); skin(k, [(*(c_ + a * s_[0] + b * s_[1]), LN - .004) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], None, (-2.1, y, LN - 9), 'pa#e4e2dd', lm=0)       # (the white sticker on the pillar's brow in the hall below: 139-141 s)
    if n == 3:                                                                          # (where the stone shows through the lime, on the landing: 189 s)
        for x_, y_, a, b, c_ in ((-2.178, .075, .021, .016, '#a79d90'), (-2.031, -.02, .012, .05, '#a39c92')): skin(k, [(x_ + a * np.cos(q) * (1 + .22 * np.sin(3 * q + 1)), y + ym(MS) + y_ + b * np.sin(q) * (1 + .2 * np.cos(2 * q)), MS + .0045) for q in np.linspace(0, 2 * np.pi, 11)[:-1]], None, (x_, y, MS + 9), 'postcem' + c_, lm=0)
    k.solid((M0 - .02, yl, ze), (M2 + .02, y + 1., MS)); k.solid((M0 - .02, y - ST, LN), (M2 + .02, yl + 1., MS))
    # the parapet under the gallery, from the last slot of the screen to the upright
    em, u = qe, pu(qe, y); plate(k, 'x', E1, [[(ES, y + nose2(ES) - .30), (ES, y + ye(ES)), (LN, y + ye(LN)), (LN, y - ST - .02)]], -1, em, 30, u); plate(k, 'x', E2, [[(P2[1], y - ST), (P2[1], y + ye(P2[1])), (LN, y + ye(LN)), (LN, y - ST)]], 1, FL[n - 1]['string'], 24)
    skin(k, [(E1, yl - .32, ES), (XO, yl - .32, ES), (XO, y + ye(ES) + .1, ES), (E1, y + ye(ES), ES)], None, (-.4, yl, 9), 'limepier#f6e6d4', lm=30); skin(k, [(E1, y - ST, LN), (E2, y - ST, LN), (E2, y + ye(LN), LN), (E1, y + ye(LN), LN)], None, (-.3, yl, -60), 'limepier', lm=20)
    cope(k, E1, E2, ES, LN, y + ye(ES), y + ye(LN), CH, cc, 30, 51 + n); k.solid((E1, y - ST, LN), (XO, yl + .8, ES))
    # the screen between landing and gallery, its slots under those of the balustrade above
    par, w5 = FL[n]['par'], 'bal' if W5 else None; slotted(k, -6.27, P1[1], yl - .02, y - .30, yl + .02, y - .35, par, w5, y, 24, SLOTS); u = pu('bal', y); plate(k, 'x', XO, [[(P1[1], yl - .02), (P1[1], y - .30), (P1[0], y - .30), (P1[0], yl - .02)]], -1, w5 or par, 30, u if W5 else None); plate(k, 'x', XO, [[(ZD + .02, yl - .02), (-6.27, yl - .02), (-6.27, y - 1.80), (ZD + .02, yl - .30)]], -1, w5 or par, 24, u if W5 else None)
    k.panel((XO, yl - .02, P1[0] - .004), (1., 0, 0), (0, 1., 0), XI - XO, y - yl + .02, par, (), 20); wall(k, 'x', XI, ES, P1[0], yl - .02, y - .21, 1, par, (), 14) if 0 else None; k.solid((XO, yl - .5, -6.27), (XI, y - .1, ZL))
def dress5(k):
    """what stood about on the fifth that afternoon"""
    gate507(k)
    with k.at(m=np.array([[0, 0, -1.05, -.325], [0, .86, 0, -LAND], [1.0, 0, 0, -4.20], [0, 0, 0, 1.]])): desk(k)
    k.solid((-.95, -LAND, -4.20), (-.3, .3, -3.2))
    # by the first upright: two pipes and a bundle of wires up its face, two brooms with bound handles; the grey sewer pipe before the second
    for x, r, c in ((-.415, .017, '#8b8c86'), (-.232, .013, '#9a9a8e'), (-.206, .011, '#8f8d80')): k.cyl((x, -LAND if x < -.4 else 0, P1[0] + .022), (x, CE, P1[0] + .022), r, 'pl' + c, n=10, lm=14)
    k.cyl((XI + .062, 0, P2[0] + .02), (XI + .062, CE, P2[0] + .02), .056, 'pl#c4c4c0', n=18, lm=26); [k.cyl((XI + .062, y_, P2[0] + .02), (XI + .062, y_ + .07, P2[0] + .02), .062, 'pl#bdbdb8', n=18, lm=20) for y_ in (.0, 1.95)]
    for i in range(5): k.tube([(-.245 + .010 * i, 2.52, P1[0] + .03 + .004 * i), (-.24 + .010 * i, 1.6, P1[0] + .032 + .005 * i), (-.246 + .008 * i, 1.0 + .04 * i, P1[0] + .03 + .004 * i)], .0045, ('mt#8b8468', 'mt#c9c4ae', 'mt#4a463c')[i % 3], n=4, caps=False)
    k.tube([(-.40, 2.02, P1[0] + .04), (-.32, 1.86, P1[0] + .03), (-.25, 1.80, P1[0] + .04), (-.24, 1.2, P1[0] + .045), (-.30, .95, P1[0] + .03)], .004, 'mt#2a2826', n=4, caps=False)
    for x, z, h, a, q in ((.02, -2.45, 1.0, 7, ('#c4401c', '#e09a4a', .34, .74)), (.16, -2.47, .96, 11, ('#a8433a', '#d9cfc0', .34, .54))):
        with k.at(x, .02, z, ry=0, rx=-35, rz=a): boundbroom(k, h, *q)
    with k.at(1.38, 0, -11.2, ry=90): bicycle(k, '#a9adb0')
    with k.at(1.08, 0, -12.2, ry=94): bicycle(k, '#c9582a', '#1c1c1e', .27, .92)
    g = np.random.default_rng(8)                                                                           # bamboo poles laid along the foot of the third bay's parapet
    for i, (x, y, r) in enumerate(((.03, .035, .034), (.10, .032, .030), (.05, .098, .031), (.16, .028, .026), (.02, .16, .028))): z0, z1 = -6.92 - .1 * g.random(), -9.55 + .3 * g.random(); k.cyl((x + XI + .01, y, z0), (x + XI + .02 + .02 * g.random(), y + .01, z1), r, 'mt#6d4a30', r1=r * .88, n=8); [k.cyl((x + XI + .012, y + .001, z), (x + XI + .012, y + .001, z - .012), r * 1.09, 'mt#4f3421', n=8) for z in np.arange(z0 - .3 * g.random(), z1, -.42)]
    k.box(XW - .16, 2.25, -13.2, XW, 2.62, -12.6, 'me#8f9298', r=.006, lm=0); [k.box(XW - .19, 2.3, z, XW - .16, 2.5, z + .16, 'gl#3a3d40', lm=0) for z in (-13.15, -12.98, -12.81)]
    for i in range(6): wire(k, (XW - .06, 2.6 - .02 * i, -12.7), (-.18, 2.5 - .015 * i, P3[1]), .10 + .02 * i, .006); wire(k, (XW - .05 - .01 * i, 2.62, -12.6), (XW - .03 - .01 * i, 2.70, P1[0]), .05, .005)
    for i in range(3): wire(k, (FX + .04, 2.50 - .02 * i, HN[5] + .1), (XO - .02, 2.44 - .02 * i, P3[1] + .1), .16 + .03 * i, .0065)
    with k.at(FX + .02, .97, HS - .32): coilwire(k)
    with k.at(-.02, 0, Z0 - .36, ry=-8, s=.78): burner(k)
def boundbroom(k, h=1., c='#c4401c', r='#e09a4a', b0=.36, b1=.62):
    """a broom of rice straw: the handle its own stalks, bound with cord from b0 to b1; the head spread on the floor"""
    k.tube([(0, .30, 0), (0, h * .62, 0), (0, h, 0)], [.026, .021, .017], 'mt#c39a55', n=9); n = int((b1 - b0) / .0085); g = np.random.default_rng(int(h * 100))
    for i in range(7): a = i * .9; k.tube([(.019 * np.cos(a), b1 - .02, .019 * np.sin(a)), (.014 * np.cos(a), h + .012 * g.random(), .014 * np.sin(a))], .0045, ('mt#a87f3e', 'mt#d6b06a')[i % 2], n=4, caps=False)
    for i in range(n): v = b0 + i * .0085; q = .0275 - .005 * i / n; k.lathe([(q, v), (q + .0022, v + .0042), (q, v + .0084)], 'mt' + (r if i % 2 else c), 10)
    with k.light(60): k.lathe([(.026, .34), (.05, .25), (.090, .12), (.125, .03), (.122, .0)], 'mt#8f6a34', 12)
    for i in range(210): a, q = g.uniform(0, 6.283), .75 + .3 * g.random(); k.tube([(.024 * np.cos(a), .34, .022 * np.sin(a)), (.085 * q * np.cos(a), .17, .070 * q * np.sin(a)), (.16 * q * np.cos(a), g.uniform(-.005, .03), .12 * q * np.sin(a))], .0028, 'mt' + ('#cf9f55', '#a97a3a', '#dcb36c', '#8f6530')[i % 4], n=3, caps=False)
def coilwire(k):
    """a loose coil of old wire left on the parapet of the hall"""
    g = np.random.default_rng(4)
    for i in range(9): a0 = g.uniform(0, 6.28); r = .10 + .05 * g.random(); k.tube([(-.10 + r * .55 * np.cos(a0 + t), .012 * i * .4 + .02 * np.sin(2 * t + i), r * np.sin(a0 + t)) for t in np.linspace(0, 6.1, 15)], .003, ('mt#5a6a4c', 'mt#7c8266', 'mt#474c40')[i % 3], n=4, caps=False)
    k.tube([(.0, 0, .05), (.03, -.06, .06), (.035, -.18, .03), (.03, -.24, .06), (.04, -.30, .02)], .003, 'mt#5a6a4c', n=4, caps=False)
def fourth(k, y):
    """the fourth floor by the stair (3110: 104-108 s from above, 115-134 s on it): 405's sliding door, the window with its red shutters open over a yellow grille, a broom in a green dustpan; on the last upright the board with the days on which each flat washes the stair"""
    red, yel, cr = 'pl#6a1a20', 'pl#c9b35c', 'pl#d6cda6'
    with k.at(XW, y + .80, -12.16, ry=-90):                                         # x runs south along the wall, z out of it
        w, h = .72, 1.40; k.quad((0, 0, -.027), (w, 0, -.027), (w, h, -.027), (0, h, -.027), 'gl#1c2320', lm=10)
        for q in ((-.05, -.05, 0, h + .05), (w, -.05, w + .05, h + .05), (0, -.05, w, 0), (0, h, w, h + .05)): k.box(q[0], q[1], -.026, q[2], q[3], .045, red, r=.004, lm=0)
        for x in np.linspace(.03, w - .03, 7): k.box(x - .007, 0, -.004, x + .007, h, .008, yel, lm=0)
        for v in (.02, .42, .86, 1.22): k.box(0, v, -.008, w, v + .016, .012, yel, lm=0)
        for x0, r in ((.19, .13), (.53, .13), (.19, .07), (.53, .07)): k.tube([(x0 + r * np.cos(a), .22 - r * np.sin(a) + .02, .016) for a in np.linspace(0, np.pi, 11)], .008, yel, n=5, caps=False); [k.tube([(x0 + sg * r, .24, .016), (x0 + sg * r, .42, .016)], .008, yel, n=5, caps=False) for sg in (-1, 1)]
        k.tube([(.02, .98, .016), (.20, .90, .016), (.36, .98, .016), (.52, .90, .016), (.70, .98, .016)], .008, yel, n=5, caps=False); k.lathe([(1e-3, 0), (.05, .01), (.06, .13), (.05, .18), (1e-3, .2)], 'cl#c9c23a', 10) if 0 else None
        for a, b in ((-.70, -.06), (w + .06, w + .55)):
            k.box(a, -.08, .012, b, h + .02, .022, red, lm=0); n_ = 2
            for c, d in ((a, a + .05), (b - .05, b)): k.box(c, -.08, .02, d, h + .02, .050, red, r=.003, lm=0)
            for v0, v1 in ((-.08, -.01), (h * .5 - .07, h * .5), (h - .05, h + .02)): k.box(a + .05, v0, .02, b - .05, v1, .050, red, r=.003, lm=0)
            for v0, v1 in ((-.01, h * .5 - .07), (h * .5, h - .05)): k.quad((a + .05, v0, .036), (b - .05, v0, .036), (b - .05, v1, .036), (a + .05, v1, .036), 'louv#6a1a20', lm=40)
    with k.at(XW, y, -9.20, ry=-90):                                                # 405: cream sheet iron, striped cloth behind the glass, the rail it slides on
        w, h = 1.10, 2.12; k.box(0, .03, -.03, w, .98, .012, cr, r=.004, lm=26); [k.box(*q, cr, r=.003, lm=0) for q in ((0, .98, -.03, .07, h, .012), (w - .07, .98, -.03, w, h, .012), (.07, h - .07, -.03, w - .07, h, .012), (.07, .98, -.03, w - .07, 1.03, .012))]
        k.quad((.07, 1.03, -.02), (w - .07, 1.03, -.02), (w - .07, h - .07, -.02), (.07, h - .07, -.02), 'cl#8d8a76', lm=16); [k.box(x, 1.03, -.019, x + .012, h - .07, -.016, 'cl#bdb79c', lm=0) for x in np.arange(.085, w - .08, .03)]; k.box(.42, 1.30, -.0155, .78, 1.98, -.014, 'cl#aab59a', lm=0); k.box(.05, 1.04, .012, .15, 1.14, .02, 'gl#1b1a18', lm=0)
        k.box(-.08, h + .02, 0, w + 1.0, h + .09, .05, cr, lm=0); k.box(-.06, 0, 0, 0, h + .02, .03, cr, lm=0); k.box(w + .02, .03, .004, w + .92, h - .01, .016, 'pl#d9dbd8', r=.004, lm=20)
        k.box(-.46, 1.62, .0, -.26, 1.74, .008, 'pl#1f3566', lm=0); k.box(-.40, 1.44, .0, -.31, 1.53, .012, 'pl#cfc9b0', lm=0)
    with k.at(1.46, y, -11.30, ry=64, rx=-7): broom(k, '#c98a3c')
    g_ = 'pl#2f9a5c'; k.box(1.18, y + .004, -11.36, 1.50, y + .014, -11.02, g_, lm=0); [k.box(*q, g_, lm=0) for q in ((1.18, y + .01, -11.375, 1.50, y + .07, -11.36), (1.18, y + .01, -11.02, 1.50, y + .07, -11.005), (1.50, y + .01, -11.375, 1.515, y + .07, -11.005))]
    k.box(XO - .018, y + 1.14, -13.395, XO - .002, y + 1.99, -13.03, 'mah#5a3226', lm=0); k.picture((XO - .019, y + 1.14, -13.395), (XO - .019, y + 1.14, -13.03), (XO - .019, y + 1.99, -13.03), (XO - .019, y + 1.99, -13.395), 'chores', lm=40)
    # beside that upright: an old board leaning, a rack of poles with pots of cactus on it, a sheet-iron stove
    k.quad((-.04, y + .005, -12.52), (.32, y + .005, -12.50), (.32, y + .70, -12.80), (-.04, y + .70, -12.82), 'pine#8a6a3a', lm=30); k.quad((.32, y + .005, -12.515), (-.04, y + .005, -12.535), (-.04, y + .70, -12.835), (.32, y + .70, -12.815), 'pine#8a6a3a', lm=10); k.tube([(-.05, y + .72, -12.80), (.12, y + .74, -12.80), (.33, y + .72, -12.80)], .02, 'cl#c9b42a', n=6)
    for x in (.40, .95): [k.cyl((x, y, z), (x, y + .62, z), .012, 'mt#6a6a66', n=6) for z in (-13.22, -12.86)]
    for v in (.20, .60): [k.cyl((.30, y + v, z), (1.40, y + v + .02, z), .016, 'mt#8a8c8a', n=7) for z in (-13.22, -12.86)]
    for x, v, r, h_, i in ((.55, .62, .10, .19, 1), (.85, .62, .09, .17, 2), (.62, .22, .11, .2, 3), (.92, .22, .10, .18, 4)):
        with k.at(x, y + v, -13.04): k.lathe([(r * .7, 0), (r, h_ * .9), (r * 1.08, h_), (r * .86, h_), (1e-3, h_ * .85)], 'mt#a8776a', 12)
        plants.bush(k, x - .14, -13.18, x + .14, -12.90, y + v + h_ * .9, .26, 9, 'long', .24, 710 + i)
    with k.at(-.56, y, -13.10): k.box(-.12, .0, -.12, .12, .16, .12, 'mt#4a3f3a', r=.008, lm=0); k.box(-.10, .18, -.10, .10, .42, .10, 'mt#5a4a42', r=.01, lm=20); k.box(-.13, .42, -.13, .13, .45, .13, 'mt#4a3f3a', lm=0); k.lathe([(.05, .45), (.07, .52), (.055, .56), (1e-3, .56)], 'mt#4a3f3a', 10); k.box(-.05, .27, .10, .05, .31, .108, 'mt#cfc8bc', lm=0)
    # the urn of blue and white in the corner of the parapet, a young fig in it; the lattice gate of 403 in the west
    with k.at(-3.53, y, -12.64): k.lathe([(.085, 0), (.10, .02), (.075, .10), (.085, .20), (.10, .24), (.13, .27), (.20, .36), (.215, .42), (.19, .42), (.17, .38), (1e-3, .37)], 'pl#dfe3e6', 20); [k.cyl((0, v, 0), (0, v + .012, 0), r, 'pl#7f93b0', n=20, caps=False) for v, r in ((.05, .092), (.13, .080), (.33, .178))]
    k.tube([(-3.53, y + .37, -12.64), (-3.50, y + .75, -12.62), (-3.42, y + 1.05, -12.66)], .012, 'mt#7a6a50', n=6); plants.bush(k, -3.78, -12.95, -3.18, -12.33, y + .62, .82, 60, 'broad', .30, 720, '#e8f2d8')
    with k.at(FX + .06, y, -14.18, ry=90): folding(k, 1.10, 2.02, '#b9b19c', 'gl#4a4038'); 
def dress_low(k):
    y = YF[4]
    with k.at(1.44, y, -4.7, ry=90): bicycle(k, '#3a3d42')
    y = YF[1]
    for x, z, c in ((.2, -4., '#1c2230'), (.25, -7.4, '#7a1c1c')):
        with k.at(x, y, z, ry=92): moto(k, c, 'wave')
def ground(k):
    """the first floor's own level and the steps down to the yard"""
    f, y = FL[1], YF[1]; yl = y - .6
    with k.light(20):
        for i in range(4): pass
        # the plinth under the first floor: along the gallery, round the hall
        zq = ZD - (ND - 1) * TD
        for sg, ax, c, a0, a1 in ((-1, 'x', XO, zq, Z0), (1, 'z', zq, FO, XO), (-1, 'x', FO, C4 - .26, -13.0), (-1, 'x', FO, -10.62, zq)): wall(k, ax, c, a0, a1, G0, y - .17, sg, 'greywash#b5aea2')
    n = 4; r = .6 / n
    for i in range(n): k.box(FO - .3 * (n - i), G0, -13.0, FO - .3 * (n - 1 - i), G0 + r * (i + 1), -10.62, 'oldcement', skip='y', lm=22)
def exterior(k):
    """walls, cages, blinds and roofs as they are seen from the yard, the lane and the street"""
    H = 3.0; T0, T1 = 11.62, 6.32
    with k.light(7):
        P_, WX, RX = 'stucco#c9bd9c', -.22, D.BE[0]                                  # the fifth's own outer faces belong to the flat (outside.py): left out here
        HS = [h for n in (4, 3, 2, 1) for h in ((5.55, YF[n] + .92, 7.65, YF[n] + 2.24), (10.05, YF[n] + .92, 11.10, YF[n] + 2.24), (2.0, YF[n], 4.7, YF[n] + 2.4))] + [(8.95, YF[1], 9.75, YF[1] + 2.05)]
        for y0, y1 in ((G0, -.3), (2.6, 3.1)): wall(k, 'z', T1, WX, T0, y0, y1, 1, P_, HS if y0 < -1 else ()); (wall(k, 'x', T0, 2.78, T1, y0, y1, 1, P_), wall(k, 'z', 2.78, RX, T0, y0, y1, -1, P_)) if y0 > 0 else None; wall(k, 'x', RX, -.22, T1, y0, y1, 1, P_)
        for y0, y1, z0, z1 in ((G0, -.2, Z0, 2.86), (2.6, 3.1, Z0, 2.86)): wall(k, 'x', WX, z0, z1, y0, y1, -1, 'limewhite#dfcda6')
        wall(k, 'x', -.45, 2.86, T1, G0, 3.1, -1, 'greywash#d3c4aa', lm=8); wall(k, 'z', 2.86, -.45, WX, G0, 3.1, -1, 'greywash#d3c4aa', lm=8); wall(k, 'z', T1, -.45, WX, G0, 3.1, 1, P_)
        for ya, yb in ((2.8, -.42), (-.9, -3.7)): lay(k, 'W_wall', [(-.45, ya, 5.14), (-.45, ya, 6.24), (-.45, yb, 6.24), (-.45, yb, 5.14)], 10, .008)
        wall(k, 'x', RX, -13.05, -.22, G0, 3.1, 1, P_); wall(k, 'z', -13.05, RX, 14.95, G0, 3.75, 1, col('N_low', .05, .29, .5, .38)); wall(k, 'x', 14.95, -24.5, -13.05, G0, 3.75, 1, col('N_low', .05, .29, .5, .38)); wall(k, 'x', 10.6, -24.5, -13.05, 3.0, 3.75, -1, 'stucco#b9ad94'); wall(k, 'z', -24.5, -7.1, 14.95, G0, 3.1, -1, 'stucco#c4b48f'); wall(k, 'x', -7.1, -24.5, -13.7, G0, 3.1, -1, 'stucco#b9ad94'); wall(k, 'z', -13.7, -7.1, FO - .01, G0, 3.1, 1, 'stucco#b9ad94')
        for q in ((-.6, -.4, T0 + .3, T1 + .4), (-.6, -13.6, T0 + .3, -.4), (-7.4, -24.8, 15.0, -13.1)): up(k, *q, 3.12, 'concrete#8f8a80', 2); dn(k, *q, 2.95, 'greywash', 2); a, b, c, d = q; [skin(k, [(p[0], 2.95, p[1]), (r[0], 2.95, r[1]), (r[0], 3.12, r[1]), (p[0], 3.12, p[1])], None, ((p[0] + r[0]) / 2 + o[0], 3, (p[1] + r[1]) / 2 + o[1]), 'greywash', lm=2) for p, r, o in (((a, b), (c, b), (0, -9)), ((c, b), (c, d), (9, 0)), ((c, d), (a, d), (0, 9)), ((a, d), (a, b), (-9, 0)))]
    for x, z in ((3, 3), (7.5, -2), (8.6, -8.5), (3.2, -19), (11.5, -18), (-3.4, -20)):
        with k.at(x, 3.12, z, ry=(x * 40) % 90): (tank if int(z) % 2 else tankup)(k)
    for x, z in ((1, 5), (9, 1), (5.5, -16)):
        with k.at(x, 3.12, z, ry=x * 30): aerial(k, 2.8)
    k.box(4.6, 3.12, -7.2, 8.2, 5.2, -4.4, 'stucco#b5a98f', lm=3)
    cage = lambda w, h, step, mat, posts=4: None
    westside(k)
    # the south loggias, the east cages, storey by storey
    for n in (4, 3, 2, 1):
        y = YF[n]; g = np.random.default_rng(n * 7); c = ('#8a8378', '#7a6a5c', '#a39c8c', '#6d7a80')[n % 4]; bar = 'mt' + c
        # south: cages of bars over the loggia, washing
        a, b = 1.6, 5.1; k.box(a, y - .16, T1, b, y, T1 + 1.15, 'stucco#c9bd9c', lm=8); [k.box(a, yy, T1 + 1.13, b, yy + .02, T1 + 1.15, bar, lm=0) for yy in np.arange(y + .05, y + 2.55, .17)]; [k.box(x, y, T1 + 1.12, x + .03, y + 2.6, T1 + 1.15, bar, lm=0) for x in np.linspace(a, b - .03, 5)]; [k.box(x, yy, T1, x + .02, yy + .02, T1 + 1.15, bar, lm=0) for x in (a, b - .02) for yy in np.arange(y + .05, y + 2.55, .17)]
        k.quad((2.0, y, T1 - .9), (4.7, y, T1 - .9), (4.7, y + 2.4, T1 - .9), (2.0, y + 2.4, T1 - .9), ('gl#4a5a5c', 'gl#6a5a44', 'gl#3c4a44', 'gl#54483c')[n % 4], lm=6); [k.box(x, y, T1 - .88, x + .07, y + 2.35, T1 - .82, 'pl#8a7a66', lm=0) for x in (2.6, 3.3, 4.0)]; k.box(2.0, y + .85, T1 - .86, 4.7, y + .92, T1 - .82, 'pl#8a7a66', lm=0); [wall(k, 'x', x, T1 - .9, T1, y, y + 2.4, s, 'stucco#b9ad90', (), 5) for x, s in ((2.0, 1), (4.7, -1))]; up(k, 2.0, T1 - .9, 4.7, T1, y, 'terracotta#b98a70', 6); dn(k, 2.0, T1 - .9, 4.7, T1, y + 2.4, 'stucco#b9ad90', 5); k.box(a, y + 2.6, T1, b, y + 2.72, T1 + 1.25, 'tin#9aa39a', lm=5)
        import eastside; eastside.wash(k, a + .15, b - .2, y + 2.2, T1 + .82, 7, 660 + n, 'x'); [plants.bush(k, x_, T1 + .75, x_ + .6, T1 + 1.1, y + .15, .55, 40, ('broad', 'long')[n % 2], .36, 670 + n * 5 + int(x_)) for x_ in (1.8, 3.9)]
    # the long front to the street, the wing across its north end; then the windows of the other sides
    from eastside import eastfront, northwing, southface; was, k.step = k.step, 1.4; eastfront(k); northwing(k); southface(k); k.step = was
    for n in (5, 4, 3, 2, 1):
        y = YF[n]; g = np.random.default_rng(n * 11 + 3)
        for x, z, ax, sg, w in [*([(12.9, -13.05, 'z', 1, 1.5)] if n == 1 else []), *([(14.95, -17, 'x', 1, 1.6), (14.95, -21.4, 'x', 1, 1.6)] if n == 1 else []), (-7.1, -21, 'x', -1, 1.5), (-7.1, -16.6, 'x', -1, 1.5), (-5.2, -13.7, 'z', 1, 1.5), (-4, -24.5, 'z', -1, 1.6), (1, -24.5, 'z', -1, 1.6), (6, -24.5, 'z', -1, 1.6), (11, -24.5, 'z', -1, 1.6)]:
            m = ('gl#3e4648', 'gl#5a4a3c', 'gl#46525a', 'gl#2f2a28')[g.integers(4)]; fr = ('pl#d3d6d4', 'pl#8a6a52', 'pl#7a8f8a')[g.integers(3)]; d = .05 * sg
            if ax == 'z': k.box(x - w / 2, y + .85, z, x + w / 2, y + 2.1, z + d, m, lm=3); [k.box(q, y + .8, z, q + .05, y + 2.15, z + d * 2, fr, lm=0) for q in np.linspace(x - w / 2, x + w / 2 - .05, 4)]; [k.box(x - w / 2 - .1, yy, z + d * 7, x + w / 2 + .1, yy + .02, z + d * 7.4, 'mt#8a8378', lm=0) for yy in np.arange(y + .75, y + 2.25, .16)] if g.random() < .6 else None; k.box(x - w / 2 - .2, y + 2.25, z, x + w / 2 + .2, y + 2.31, z + .55 * sg, 'greywash', lm=0)
            else: k.box(x, y + .85, z - w / 2, x + d, y + 2.1, z + w / 2, m, lm=3); [k.box(x, y + .8, q, x + d * 2, y + 2.15, q + .05, fr, lm=0) for q in np.linspace(z - w / 2, z + w / 2 - .05, 4)]; [k.box(x + d * 7, yy, z - w / 2 - .1, x + d * 7.4, yy + .02, z + w / 2 + .1, 'mt#8a8378', lm=0) for yy in np.arange(y + .75, y + 2.25, .16)] if g.random() < .6 else None; k.box(x, y + 2.25, z - w / 2 - .2, x + .55 * sg, y + 2.31, z + w / 2 + .2, 'greywash', lm=0)
    # the north wing's balconies over the yard: sheets of red over white cages (3110: 66-69 s)
    for x0, x1, y, c in ((-7.05, -5.75, -1.28, '#a0504c'), (-5.6, -3.75, -1.1, '#8f4442'), (-7.05, -5.2, -4.3, '#8f4442'), (-7.05, -4.2, -7.3, '#a0504c')):
        P = [(x0 - .1, y, -12.8), (x1 + .1, y, -12.8), (x1 + .1, y + .5, -13.72), (x0 - .1, y + .5, -13.72)]; skin(k, P, None, (-6, 40, -10), 'tin' + c, lm=8); skin(k, [np.array(q) - [0, .012, 0] for q in P], None, (-6, -40, -10), 'mt#4a3330', lm=4)
        grid_(k, -12.95, x0, x1, y - 1.75, y - .02, .13, .30, 'pl#dcdcd6', .02, 'x'); [grid_(k, x, -13.7, -12.95, y - 1.75, y - .02, .13, .30, 'pl#dcdcd6', .02) for x in (x0, x1)]; k.box(x0 - .03, y - 1.95, -13.72, x1 + .03, y - 1.75, -12.9, 'stucco#c9b276', lm=6); k.quad((x0, y - 1.7, -13.69), (x1, y - 1.7, -13.69), (x1, y + .1, -13.69), (x0, y + .1, -13.69), 'gl#2a2622', lm=4)
    # kiosks before the north wing, the ground floor's fronts to the street
def grid_(k, x, z0, z1, y0, y1, dz, dy, mat, t=.018, across='z'):
    """a cage's face of flat bars, upright and level: in a plane x (across z) or a plane z (across x)"""
    if across == 'z': [k.box(x - .006, y0, z, x + .006, y1, z + t, mat, lm=0) for z in np.arange(z0, z1 + 1e-6, dz)]; [k.box(x - .012, y, z0, x - .004, y + t, z1, mat, lm=0) for y in np.arange(y0, y1 + 1e-6, dy)]
    else: [k.box(q, y0, x - .006, q + t, y1, x + .006, mat, lm=0) for q in np.arange(z0, z1 + 1e-6, dz)]; [k.box(z0, y, x - .012, z1, y + t, x - .004, mat, lm=0) for y in np.arange(y0, y1 + 1e-6, dy)]
def hem(k, x, y, z0, z1, drop, mat, seed=1, amp=.03):
    """a strip of striped cloth hung along a roof's edge, moving a little in and out"""
    g = np.random.default_rng(seed); n = int((z1 - z0) / .09); zz = np.linspace(z0, z1, n + 1); w = np.convolve(g.normal(0, 1, n + 5), np.ones(5) / 5, 'valid')[:n + 1] * amp * 2; lo = drop * (1 + .14 * np.convolve(g.normal(0, 1, n + 7), np.ones(7) / 7, 'valid')[:n + 1])
    for i in range(n): skin(k, [(x, y, zz[i]), (x, y, zz[i + 1]), (x - .05 + w[i + 1], y - lo[i + 1], zz[i + 1]), (x - .05 + w[i], y - lo[i], zz[i])], [(0, i % 2 * .5), (0, i % 2 * .5 + .5), (1, i % 2 * .5 + .5), (1, i % 2 * .5)], (x - 9, y, (z0 + z1) / 2), mat, lm=0); skin(k, [(x + .004, y, zz[i]), (x + .004, y, zz[i + 1]), (x - .046 + w[i + 1], y - lo[i + 1], zz[i + 1]), (x - .046 + w[i], y - lo[i], zz[i])], None, (x + 9, y, (z0 + z1) / 2), mat, lm=0)
def westside(k):
    """the wing's west face under our balcony, storey under storey, as one sees it leaning over the landing's rail (3110: 82-94 s; measured in the block's own axes, sfm/yar2.py): 407's cage under a dark red awning, 307's under a flat painted roof with a striped hem, 207's, the lean-to on the ground, the terrace with its pots"""
    CR, GY, RU = 'mt#cdbb93', 'mt#8d9398', 'mt#6d5a4a'; dark = 'gl#241f1b'; g = np.random.default_rng(77)
    # under our balcony: the slab's peeling edge, the awning along the whole end of the gallery
    A = lambda x: -.232 + .222 * (x + .3); q = [(-1.62, A(-1.62), -3.08), (-1.62, A(-1.62), 2.95), (-.30, A(-.30), 2.95), (-.30, A(-.30), -3.08)]; skin(k, q, None, (-3, 40, 0), 'tin#7d3a38', lm=10); skin(k, [np.array(p) - [0, .015, 0] for p in q], None, (-1, -40, 0), 'mt#4a3330', lm=6); [k.box(-1.60, A(-1.5) - .06, z, -.3, A(-1.5) - .035, z + .025, RU, lm=0) for z in (-2.6, -1.2, .4, 2.0)]; k.box(-1.64, A(-1.64) - .02, -3.08, -1.60, A(-1.64) + .005, 2.95, 'mt#6a2f2d', lm=0)
    with k.at(m=MY): below(k)
def below(k):
    """what hangs under our balcony and stands under it, in the frame of the film over the landing's rail"""
    G0 = GS; CR, GY, RU = 'mt#cdbb93', 'mt#8d9398', 'mt#6d5a4a'; dark = 'gl#241f1b'; g = np.random.default_rng(77)
    # 407: a cage of cream bars on the slab's edge, plants behind it, blue blinds with cream stripes at its far end
    x = -.92; z0, z1 = -3.05, 3.32; k.box(x - .06, -3.02, z0, -.28, -2.90, z1, 'limewhite', r=.008, lm=16); grid_(k, x, z0, z1, -2.88, -.46, .165, .158, CR); grid_(k, z1, x, -.45, -2.88, -.46, .165, .158, CR, across='x')
    k.quad((-.33, -2.9, -3.0), (-.33, -2.9, -1.25), (-.33, -.3, -1.25), (-.33, -.3, -3.0), 'limewhite#efe2c4', lm=16, two=True); k.quad((-.30, -2.9, -1.25), (-.30, -2.9, 2.84), (-.30, -.3, 2.84), (-.30, -.3, -1.25), dark, lm=6); k.box(-.34, -2.9, -1.27, -.28, -.3, -1.2, 'mt#5a3a2c', lm=0); k.box(-.34, -2.9, -.62, -.29, -.3, -.55, 'mt#5a3a2c', lm=0); k.quad((-.325, -2.9, -1.2), (-.325, -2.9, -.62), (-.325, -.9, -.62), (-.325, -.9, -1.2), 'pl#7a6350', lm=8)
    for z, w, h in ((-2.5, .13, .2), (-1.95, .16, .24), (-.6, .12, .18), (.1, .15, .22), (.9, .13, .2)):
        with k.at(-.62, -2.9, z): k.lathe([(w * .75, 0), (w, h * .9), (w * 1.06, h), (w * .85, h), (1e-3, h * .85)], 'pl#a9c3a4' if z < -2.2 else 'mt#a5694a', 12)
    plants.bush(k, -.86, -2.8, -.38, -.7, -2.72, .95, 60, 'long', .42, 401); plants.bush(k, -.86, -.8, -.38, 2.6, -2.75, .8, 70, 'broad', .36, 402)
    for a, b, lo, off in ((.46, 1.72, -2.42, .03), (2.28, 3.42, -2.06, .035)):
        q = [(x - off, -.55, a), (x - off, -.55, b), (x - off - .01, lo, b), (x - off - .01, lo, a)]; skin(k, q, [(.02, .02), (.98, .02), (.98, .98 * 1), (.02, .98)] and [uvq('W_blind', u, v) for u, v in ((.02, .02), (.98, .02), (.98, .98), (.02, .98))], (-9, -1, 1), 'quarter', lm=16); skin(k, [np.array(p) + [.006, 0, 0] for p in q], None, (9, -1, 1), 'cl#5d86a8', lm=10)
    # over 307: the older awning, flecked, its scalloped white edge; the flat roof beside it
    q = [(-1.70, -3.30, -3.10), (-1.70, -3.30, -.62), (-.95, -2.98, -.62), (-.95, -2.98, -3.10)]; skin(k, q, None, (-3, 40, -2), 'tin#8f4744', lm=14); skin(k, [np.array(p) - [0, .012, 0] for p in q], None, (-1, -40, -2), 'mt#4a3330', lm=6); [k.box(-1.715, -3.33, z, -1.69, -3.295, z + .042, 'pl#dcd8cc', lm=0) for z in np.arange(-3.08, -.64, .075)]
    for i in range(46): z, u = g.uniform(-3.0, -.7), g.uniform(.05, .95); k.quad(*[(-.95 - .75 * (u + du), -2.98 - .32 * (u + du) + .006, z + dz) for du, dz in ((-.03, -.012), (.03, .012), (.034, -.006), (-.02, -.03))], 'pl#e3ddd0', lm=0) if g.random() < .7 else None
    k.box(-2.16, -3.06, -.58, -.92, -2.985, 1.92, 'stucco#c9bcae', r=.006, lm=14, skip='Y'); lay(k, 'R307b', [(-2.16, -2.97, -.58), (-.94, -2.97, -.58), (-.94, -2.97, 1.92), (-2.16, -2.97, 1.92)], 20, -.012, mat='quarter#dcc2b0'); hem(k, -2.17, -3.0, -.58, 1.92, .30, 'stripes#7cc3e6', 5)
    x = -2.03; grid_(k, x, -.48, 1.82, -4.88, -3.06, .575, .105, GY, .022); grid_(k, -.48, x, -.35, -4.88, -3.06, .42, .105, GY, .022, 'x'); grid_(k, 1.82, x, -.35, -4.88, -3.06, .42, .105, GY, .022, 'x'); [k.box(x - .03, -4.96, z, x + .03, -3.04, z + .06, 'mt#8f969b', lm=0) for z in (-.5, 1.79)]; k.box(x, -4.98, -.48, -.30, -4.90, 1.84, 'decking#8a8378', lm=10); k.box(x - .02, -4.98, -.52, -.30, -4.88, -.46, 'mt#8f969b', lm=0)
    k.quad((-.31, -4.9, -.4), (-.31, -4.9, 1.8), (-.31, -3.1, 1.8), (-.31, -3.1, -.4), dark, lm=6); plants.hang(k, (x - .02, -.3), (x - .02, 1.7), -5.25, -3.5, 120, (-1, 0), 'broad', .26, 403); plants.bush(k, -1.9, -.4, -.6, 1.6, -4.85, .8, 60, 'broad', .32, 404); [k.ball(x - .1 - .06 * g.random(), g.uniform(-5.0, -3.9), g.uniform(-.2, 1.6), .032, 'cl#d8447e', 6, 4) for _ in range(22)]
    for i in range(5): z = .1 + i * .32; w = .24 + .1 * g.random(); k.quad((-1.55, -3.75 - .1 * (i % 3), z), (-1.55, -3.75 - .1 * (i % 3), z + w), (-1.55, -3.2, z + w), (-1.55, -3.2, z), 'cl' + ('#e8e4da', '#5f86b8', '#d9d2c4', '#a85a5e', '#7a9a7c')[i], lm=0, two=True)
    # the rack of plants before 307's end of the gallery
    for x_ in (-1.46, -1.12, -.78): k.box(x_, -5.08, -3.05, x_ + .025, -5.055, -.62, RU, lm=0)
    [k.box(-1.46, -5.10, z, -.3, -5.08, z + .025, RU, lm=0) for z in np.arange(-3.0, -.6, .8)]; [k.box(-1.47, y, -3.05, -1.455, y + .016, -.62, RU, lm=0) for y in (-4.9, -4.7, -4.5)]; plants.bush(k, -1.62, -3.0, -.55, -.7, -5.05, .95, 230, 'broad', .42, 405); plants.bush(k, -1.7, -2.6, -.9, -1.0, -4.9, 1.0, 90, 'long', .5, 406)
    # 207: a painted flat roof the length of it, a cage full of leaves, the striped hem at its south end
    k.box(-1.50, -6.09, -3.05, -.30, -6.015, 1.9, 'stucco#c4b6a6', r=.006, lm=14); lay(k, 'R207', [(-1.44, -6., -2.52), (-1.03, -6., -2.52), (-1.03, -6., -.12), (-1.44, -6., -.12)], 24, -.012); hem(k, -1.51, -6.05, -.95, 1.9, .34, 'stripes#7cc3e6', 9)
    x = -1.42; grid_(k, x, -3.0, 1.86, -7.45, -6.1, .6, .13, RU, .018); k.box(x, -7.52, -3.0, -.3, -7.45, 1.88, 'decking#7a7166', lm=8); plants.hang(k, (x - .04, -2.9), (x - .04, .9), -7.7, -6.25, 210, (-1, 0), 'broad', .30, 407); k.quad((-.31, -7.4, -.2), (-.31, -7.4, 1.8), (-.31, -6.1, 1.8), (-.31, -6.1, -.2), dark, lm=6)
    k.box(-1.0, -9.05, .0, -.22, -8.95, 2.8, 'greywash', lm=8); grid_(k, -.98, .0, 2.8, -8.92, -7.6, .16, .2, 'mt#8a8378')
    # the lean-to on the ground, a strip of brown grating along its eave, the terrace of the first floor
    k.box(-1.44, -10.42, .66, -.30, -10.30, 5.1, 'concrete#b5afa3', r=.006, lm=14); lay(k, 'ShedS', [(-1.36, -10.3, 1.2), (-.86, -10.3, 1.2), (-.86, -10.3, 3.1), (-1.36, -10.3, 3.1)], 24, -.012); k.box(-1.40, G0, .72, -.45, -10.42, 5.05, 'greywash#c2b8a4', skip='yY', lm=8); [k.box(-1.45, -10.9, z, -1.41, -10.45, z + .02, 'mt#6a4f3c', lm=0) for z in np.arange(.75, 5.0, .09)]; k.box(-1.43, G0 + .02, 1.5, -1.39, G0 + 1.7, 2.3, 'pl#5d6a5e', lm=6); k.box(-1.43, G0 + .8, 3.2, -1.39, G0 + 1.6, 4.3, dark, lm=4)
    k.box(-2.42, G0, -2.62, -.30, -12.02, .72, 'greywash#a59d8e', skip='yY', lm=8); up(k, -2.42, -2.62, -.30, .72, -12.02, 'concrete#8f8b84', 10); lay(k, 'T1', [(-2.10, -12., -2.4), (-.72, -12., -2.4), (-.72, -12., .38), (-2.10, -12., .38)], 24, -.012)
    for q in ((-2.42, -2.62, -2.10, .72), (-2.10, .42, -1.02, .72), (-2.10, -2.62, -.9, -2.42)): k.box(q[0], -12.02, q[1], q[2], -11.56, q[3], 'greywash#cfc8ba', r=.012, skip='y', lm=16)
    k.box(-2.02, G0, .80, -1.05, G0 + .42, 1.12, 'concrete#d8d0bf', r=.01, lm=10); k.box(-2.25, G0, 1.25, -1.75, G0 + .75, 1.95, 'cl#33466f', r=.08, lm=0)
    for x_, z, r_, h_, c in ((-.60, -.93, .22, .30, '#a9a396'), (-.52, -.42, .25, .24, '#aebdd0'), (-.48, -.04, .11, .17, '#b5ada0'), (-.46, .16, .11, .17, '#b0aa9e'), (-.46, .33, .10, .16, '#b8b2a6')):
        with k.at(x_, -12.0, z): k.lathe([(r_ * .72, 0), (r_ * .95, h_ * .85), (r_, h_), (r_ * .84, h_), (r_ * .8, h_ * .86), (1e-3, h_ * .84)], 'mt' + c, 16)
        plants.bush(k, x_ - r_ * .7, z - r_ * .7, x_ + r_ * .7, z + r_ * .7, -12.0 + h_ * .8, .22, 9, 'long', .22, int(500 + z * 100))
    plants.bush(k, -.95, -2.5, -.36, -1.15, -12.0, .85, 130, 'long', .36, 408)
def plates():
    from tex import cv2, np as _n
    import os
    a = _n.zeros((132, 192, 3), _n.uint8); a[:] = (102, 53, 31); cv2.rectangle(a, (5, 5), (186, 126), (235, 235, 235), 2, cv2.LINE_AA); cv2.putText(a, '507', (24, 92), cv2.FONT_HERSHEY_TRIPLEX, 2.1, (245, 245, 245), 4, cv2.LINE_AA); cv2.imwrite('/home/claude/vb/make/tex/plates.webp', a, [cv2.IMWRITE_WEBP_QUALITY, 88]); a[:] = (28, 27, 26); cv2.putText(a, '506', (24, 92), cv2.FONT_HERSHEY_TRIPLEX, 2.1, (225, 228, 228), 4, cv2.LINE_AA); cv2.imwrite('/home/claude/vb/make/tex/plate506.webp', a, [cv2.IMWRITE_WEBP_QUALITY, 88])
def board(k):
    """the sheet over the last bay of the gallery and over 507's cage: from the ceiling's edge out to the west, a little down, pale underneath on dark beams, rusty tin on top; its north end by the first upright, over the landing's rail (3110: 33.4 s from below, 77-80 s from the stair; make/awnfit.py)"""
    Y = lambda x, z: (lambda t: (2.80 - .005 * (z + 3)) * (1 - t) + (2.545 - .045 * (z - .5)) * t)((.145 - x) / 1.485); z0, z1, xa, xb = -2.95, 3.0, .145, -1.34; Z = np.linspace(z0, z1, 9); D_ = 'mt#3a322a'
    for a, b in zip(Z[:-1], Z[1:]):
        skin(k, [(xa, Y(xa, a), a), (xb, Y(xb, a), a), (xb, Y(xb, b), b), (xa, Y(xa, b), b)], None, (-.6, -9, 0), 'limewhite#d3c3a8', lm=18); skin(k, [(xa, Y(xa, a) + .035, a), (xb, Y(xb, a) + .035, a), (xb, Y(xb, b) + .035, b), (xa, Y(xa, b) + .035, b)], None, (-.6, 40, 0), 'tin#8a4a38', lm=8)
    for i in range(int((z1 - z0) / .076)): z = z0 + i * .076; k.box(xb - .012, Y(xb, z) + .006, z, xb + .06, Y(xb, z) + .046, z + .040, 'mt#6d3527', lm=0)
    for z, d in ((z0, -9), (z1, 9)): skin(k, [(xb, Y(xb, z), z), (xa, Y(xa, z), z), (xa, Y(xa, z) + .04, z), (xb, Y(xb, z) + .04, z)], None, (-.6, 2.8, d), 'mt#5d3a2c', lm=0)
    def beam(p, q, w=.045, t=.055):
        p, q = np.array(p, float), np.array(q, float); e = nrm(q - p); s_ = nrm(np.cross(e, [0, 1., 0])); u = np.cross(s_, e)
        for m, r in ((s_, u), (-s_, u), (-u, s_)): o = m * (w if abs(m @ s_) > .5 else t) / 2; v = r * (t if abs(m @ s_) > .5 else w) / 2; skin(k, [p + o - v, q + o - v, q + o + v, p + o + v], None, (p + q) / 2 + m * 9, D_, lm=0)
    for x in (-.20, -.90): beam((x, Y(x, z0) - .030, z0 + .02), (x, Y(x, z1) - .030, z1 - .02))
    for z in (-2.90, -1.36, Z0 + .03, 1.45, 2.90): beam((.12, Y(.12, z) - .018, z), (-.90, Y(-.90, z) - .018, z), .034, .034)
    beam((-.37, 2.60, P1[0] + .03), (-.90, Y(-.90, -2.92) - .03, -2.92), .034, .034)
    # what stands on the roof behind its edge: a concrete tank, two aerials
    k.box(-.36, 3.12, 2.15, 1.30, 4.15, 5.10, 'concrete#a89f8c', skip='y', lm=10)
    for x, z, h in ((-.15, 1.5, 1.45), (.35, 5.6, 1.7)): k.cyl((x, 3.12, z), (x, 3.12 + h, z), .014, 'mt#8c8a84', n=6); k.cyl((x - .30, 3.10 + h, z), (x + .30, 3.10 + h, z), .007, 'mt#a5a39b', n=5); [k.cyl((x - .27 + i * .09, 3.10 + h, z - .16 + .012 * i), (x - .27 + i * .09, 3.10 + h, z + .16 - .012 * i), .004, 'mt#a5a39b', n=4) for i in range(7)]
def home(k=None):
    """507's own balconies as they are seen from outside, with the dark of the rooms behind their openings"""
    import outside, shell; k = k or Kit(lm=30, seed=19, small=.12)
    with k.at(DX, 0, Z0 + .25): shell.maindoor(k)
    outside.westbalcony(k, '2013', (-1.03, Z0, WE, 2.75), .48, 2.49, 'mt#3f332b', 2.49); outside.loggia(k, '2013'); outside.eastcage(k, '2013'); b = 'roomdark'; k.box(.10, .02, .5, .14, 2.3, 2.6, b, lm=0); k.box(2.0, .02, 6.0, 3.6, 2.2, 6.04, b, lm=0); k.box(5.3, .8, 5.95, 7.7, 2.3, 5.99, b, lm=0); k.box(10.5, .8, 5.95, 11.4, 2.3, 5.99, b, lm=0); k.box(.4, 1.3, 5.95, 1.4, 2.3, 5.99, b, lm=0); k.box(10.1, .0, .0, 10.14, 2.3, 2.5, b, lm=0); k.box(11.15, .7, 3.6, 11.19, 2.3, 5.8, b, lm=0); k.solids = []; return k
def fifth(k=None):
    k = k or Kit(lm=30, seed=15, small=.12)
    with k.tagged('gallery5'): gallery(k, 5)
    with k.tagged('stair5'): stair(k, 5, under=None)
    with k.tagged('things5'): dress5(k)
    with k.tagged('board5'): board(k)
    with k.tagged('roof5'): x0, x1, z0, z1, nz_ = FO, -.55, -13.6, POST[3], C4 - .26; up(k, x0, z0, x1, z1, 3.12, 'concrete#8f8a80', 3); g_ = 'greywash#a39c8e'; plate(k, 'x', FO, [rect_(z0, CE, z1, 3.12)], -1, g_, 6); plate(k, 'z', z1, [rect_(FO, CE, x1, 3.12)], 1, g_, 6); wall(k, 'x', x1, -3.2, z1, CE, 3.12, 1, g_, (), 4)      # the roof's edge over the stair, straight up from the post without any eaves (3110: 25.2 s); the block's own roof (far) begins at -.6
    return k
def lower(k=None):
    k = k or Kit(lm=20, seed=17, small=.15)
    for n in (4, 3, 2, 1): gallery(k, n)
    for n in (4, 3, 2): stair(k, n)
    stair(k, 5, under='only')
    dress_low(k); ground(k); return k
def yardlamps(k):
    """two bulbs under enamel shades, one over the lean-to by the water tank and one where the lane bends: a guess, there is no picture of the yard by night"""
    for (x, y, z), (dx, dz) in (((-1.36, -10.55, 3.25), (-1, 0)), ((.9, -10.35, 6.42), (0, 1))):
        k.tube([(x, y - .25, z), (x + dx * .12, y, z + dz * .12), (x + dx * .42, y + .1, z + dz * .42), (x + dx * .62, y + .02, z + dz * .62)], .013, 'mt#4a5654', n=6)
        with k.at(x + dx * .62, y, z + dz * .62): k.lathe([(.03, .05), (.05, .02), (.16, -.06), (.165, -.075), (.15, -.06), (.03, .0)], 'mt#3f6a5c', 14); k.ball(0, -.10, 0, .045, 'bulbg', 10, 7); k.lamp('bulbg', 0, (0, -.13, 0), r=.05)
def outside_all(year=2013):
    k = quarter(year); exterior(k); yardlamps(k); return k
if __name__ == '__main__':
    plates()
    for f in (fifth, lower, outside_all): t = f(); m = t.done(); print(f.__name__, len(m['T']), 'triangles', len(m['P']), 'solids', len(m['solids']))
