"""The block itself: the open galleries and the stair on its west side, floor by floor (video 3110), and its outside. Metres as in the flat; storey n lies 3.2 m under n + 1, the fifth at 0, the ground at -13.4 (the film's own points put the landing at -1.65, two street pictures the windows of two storeys 3.16-3.26 apart: geo/svfit.py)."""
from quarter import *; from flat import D
XW, XO, XI = 1.66, -.30, -.05; XS, XS0 = -3.35, -3.55; Z0, C1, C2, C3, C4 = -.25, -3.1, -6.1, -9.25, -13.4; ZL, ZS = -3.05, -4.4; XL = -3.88; TR = .383; XM = (-1.92, -1.85, -1.78); ST = 3.2; LAND = 1.62; CE = 2.82
YF = {5: 0., 4: -3.2, 3: -6.4, 2: -9.6, 1: -12.8}; ceil_ = lambda n: CE if n == 5 else ST - .18
_w = lambda m, t=2.02, n='lime_n', nk=.55, **k: dict(map=m, nmap=n, color='#ffffff', tile=t if isinstance(t, list) else [t, t], rough=.9, nk=nk, **k)
M.update(roomdark=dict(color='#1c1a18', rough=.9, emi=(.10, .07, .04), lamp='panes'), louv=dict(map='louvre', nmap='louvre_n', color='#ffffff', tile=[.5, .5], rough=.5, nk=.9)); M.update(bulbg=dict(color='#ffffff', rough=.4, emi=(.92, .97, 1.), lamp='bulbg'), ochre=_w('ochre'), ochrewall=_w('ochrewall', [2.02, 2.9]), yellowold=_w('yellowold', 1.31, 'yellow_n', .8), yellowchip=_w('yellowchip', 2.02, 'yellow_n', .5), limewhite=_w('limewhite'), olive=_w('olive', [2.02, 2.9], nk=.3), mint=_w('mint', nk=.4), greywash=_w('greywash', nk=.7), skyblue=_w('limewhite') | dict(color='#c3d9ea'), bal=dict(map='bal', color='#ffffff', tile=[5.6, 1.5], clamp=True, rough=.92),
 gt5=dict(map='gtile5', color='#ffffff', tile=[.42, .42], rough=.42), gt3=dict(map='gtile3', color='#ffffff', tile=[.42, .42], rough=.42), gtc=dict(map='gtileC', color='#ffffff', tile=[.42, .42], rough=.42), oldcement=dict(map='oldcement', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.88, nk=.5), stepcement=dict(map='stepcement', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.9, nk=.5), plate=dict(map='plates', color='#ffffff', tile=[1, 1], clamp=True, rough=.35), plate2=dict(map='plate506', color='#ffffff', tile=[1, 1], clamp=True, rough=.4), notes=dict(map='notes', color='#ffffff', tile=[1, 1], clamp=True, rough=.8))
FL = {5: dict(e1='limewhite', e2='ochrewall', par='limewhite', stair='ochre', hall='limewhite', rec='olive', tile='gt5', col=('limewhite', 'limewhite', 'yellowchip', 'yellowold')), 4: dict(e1='limewhite', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt5', col=('greywash', 'greywash', 'limewhite', 'limewhite')),
      3: dict(e1='limewhite', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt3', col=('greywash',) * 2 + ('limewhite',) * 2), 2: dict(e1='mint', e2='mint', par='greywash', stair='greywash', hall='skyblue', rec='limewhite', tile='gt3', col=('greywash', 'mint', 'mint', 'limewhite')), 1: dict(e1='yellowold', e2='limewhite', par='greywash', stair='greywash', hall='limewhite', rec='limewhite', tile='gt3', col=('greywash',) * 4)}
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
def slope(k, x0, x1, za, zb, ya, yb, h, mat, copew=.2):
    """a solid parapet beside a flight: its foot follows the steps from (za, ya) to (zb, yb), h high"""
    for x, o in ((x0, -9), (x1, 9)): skin(k, [(x, ya - .3, za), (x, yb - .3, zb), (x, yb + h, zb), (x, ya + h, za)], None, (x + o, (ya + yb) / 2, (za + zb) / 2), mat, lm=26)
    for z, y, o in ((za, ya, 9 * np.sign(za - zb)), (zb, yb, 9 * np.sign(zb - za))): skin(k, [(x0, y - .3, z), (x1, y - .3, z), (x1, y + h, z), (x0, y + h, z)], None, ((x0 + x1) / 2, y, z + o), 'limewhite', lm=26)
    cap(k, ((x0 + x1) / 2, ya + h, za + .02 * np.sign(za - zb)), ((x0 + x1) / 2, yb + h, zb), copew, .07)
def fins(k, x0, x1, za, zb, y0, y1, n, mat, t=.07, ytop=None):
    """a row of thin concrete uprights between two depths; y0 may differ at the two ends (they stand on a slope)"""
    ya, yb = y0 if isinstance(y0, tuple) else (y0, y0)
    for i in range(n): z = za + (zb - za) * (i + .5) / n; y = ya + (yb - ya) * (i + .5) / n; k.box(x0, y - .05, z - t / 2, x1, y1, z + t / 2, mat, skip='yY', lm=18)
def flight(k, x0, x1, za, ya, n, rise, tread, sgn, mat='stepcement', ramp=True):
    """steps from (za, ya) up to ya + n·rise, going by sgn along z; a concrete strip for bicycles up their middle"""
    m = (x0 + x1) / 2
    for i in range(n):
        z, y = za + sgn * i * tread, ya + i * rise; skin(k, [(x0, y, z), (x1, y, z), (x1, y + rise, z), (x0, y + rise, z)], None, (m, y, z - sgn * 9), mat + '#d9cfc4', lm=22)
        if i < n - 1:
            for q0, q1, tt in ((0, .035, '#fff4e6'), (.035, tread - .06, ''), (tread - .06, tread, '#cfc4b8')): skin(k, [(x0, y + rise, z + sgn * q0), (x1, y + rise, z + sgn * q0), (x1, y + rise, z + sgn * q1), (x0, y + rise, z + sgn * q1)], None, (m, y + 9, z), mat + tt, lm=22)
    zb, yb = za + sgn * (n - 1) * tread, ya + n * rise
    if ramp:
        a, b = .11, .02; P = [(m - a, ya + b, za - sgn * .32), (m + a, ya + b, za - sgn * .32), (m + a, yb + b, zb), (m - a, yb + b, zb)]; skin(k, P, None, (m, yb + 20, za), mat, lm=24)
        for s in (-a, a): skin(k, [(m + s, ya + b, za - sgn * .32), (m + s, yb + b, zb), (m + s, yb - rise - .12, zb), (m + s, ya - .02, za - sgn * .05)], None, (m + s * 90, (ya + yb) / 2, (za + zb) / 2), mat, lm=16)
    skin(k, [(x0, ya - .2, za), (x1, ya - .2, za), (x1, yb - .28, zb), (x0, yb - .28, zb)], None, (m, ya - 30, zb), 'greywash', lm=16)
def cheeks(k, x0, x1, za, ya, n, rise, tread, sgn):
    """the two sides of a flight, from its underside up to its steps"""
    zb, yb = za + sgn * (n - 1) * tread, ya + n * rise
    for x, o in ((x0, -9), (x1, 9)): skin(k, [(x, ya - .2, za), (x, yb - .28, zb), (x, yb + .02, zb), (x, ya + rise, za)], None, (x + o, (ya + yb) / 2, (za + zb) / 2), 'greywash', lm=16)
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
    """the sliding gate of thin uprights on its rail, the number, the bagua over it (3110:32)"""
    g = 'pl#aeb0a6'; w, h = 1.12, 2.06; x0 = .10
    with k.at(x0 + w, 0, Z0 - .045, ry=180):
        for q in ((0, .03, .05, h), (w - .05, .03, w, h), (.05, h - .05, w - .05, h), (.05, .03, w - .05, .08)): k.box(q[0], q[1], -.02, q[2], q[3], .02, g, lm=0)
        for i in range(27): x = .06 + i * (w - .12) / 26; k.box(x - .0085, .08, -.012, x + .0085, h - .05, .012, g, lm=0)
        for y in (.98, 1.03): k.box(.05, y, .0, w - .05, y + .022, .018, g, lm=0)
        k.box(-.85, h + .03, -.03, w + .04, h + .10, .03, g, lm=0); k.box(.0, 1.56, .022, .20, 1.70, .028, 'pl#1f3566', lm=0); k.picture((.004, 1.564, .0285), (.196, 1.564, .0285), (.196, 1.696, .0285), (.004, 1.696, .0285), 'plate', lm=0)
    with k.at(.66, 2.32, Z0 - .008, ry=180): k.cyl((0, 0, 0), (0, 0, .012), .085, 'mt#cdb98c', n=8); k.cyl((0, 0, .012), (0, 0, .016), .035, 'chrome', n=12)
    with k.at(1.5, 2.36, Z0 - .02, ry=180): [k.tube([(.15 * np.cos(a) + .01 * i, .15 * np.sin(a), .02 + .012 * i) for a in np.linspace(0, 2 * np.pi, 16)], .006, 'mt#2a2624', n=4, caps=False) for i in range(4)]
    k.box(1.42, 1.18, Z0 - .02, 1.5, 1.3, Z0, 'pl#e6e2d6', r=.004, lm=0)
def bicycle(k, c='#9aa0a4', c2='#2a2a2c', r=.33, s=1.):
    """leaning on its stand along x, 1.75 m"""
    with k.at(0, 0, 0, s=s, rx=-6):
        for x in (-.52, .52): wheel(k, x, r, 0, r, .035)
        t = lambda a, b, q=.014, m=None: k.tube([a, b], q, m or 'gl' + c, n=6); A, B, C_, D_ = (-.12, .82, 0), (-.05, .29, 0), (.38, .80, 0), (-.52, r, 0); t(A, B); t(A, C_); t(B, (.40, .68, 0)); t((.36, .92, 0), (.42, .62, 0), .017); [t((.42, .62, z), (.52, r, z), .010) for z in (-.04, .04)]; [t(B, (D_[0], D_[1], z), .009) for z in (-.04, .04)]; [t(A, (D_[0], D_[1], z), .008) for z in (-.04, .04)]; t(A, (-.15, .95, 0), .012, 'me#b0b2b6'); ell(k, (-.17, .97, 0), (.13, .035, .075), 'pl' + c2, 10, 5); k.tube([(.33, .98, -.27), (.36, 1.0, -.1), (.36, .98, 0), (.36, 1.0, .1), (.33, .98, .27)], .011, 'me#b0b2b6', n=6); k.cyl((-.05, .29, -.05), (-.05, .29, .05), .085, 'me#77797d', n=14); [k.tube([(-.05, .29, z * 5), (-.05 + dx, .29 + dy, z * 5), (-.05 + dx, .29 + dy, z * 8.5)], .009, 'me#8f9196', n=5) for z, dx, dy in ((.014, .12, -.11), (-.014, -.12, .11))]
        k.box(-.72, .70, -.06, -.34, .715, .06, 'me#9a9ca0', lm=0); [k.tube([(x * r * 1.09 + cx, r + y * r * 1.09, 0) for x, y in ((np.cos(a), np.sin(a)) for a in np.linspace(.35 if cx < 0 else .7, 2.6 if cx < 0 else 2.5, 9))], .012, 'gl' + c, n=5) for cx in (-.52, .52)]; k.tube([(-.3, .3, .05), (-.34, .02, .17)], .008, 'me#8f9196', n=5)
def broom(k, c='#c9803a'):
    k.tube([(0, .45, 0), (0, 1.32, 0)], .013, 'pl#c99a5a', n=6); g = np.random.default_rng(3)
    for i in range(46): a, q = g.uniform(0, 6.283), g.uniform(0, 1) ** .5 * .15; k.tube([(.02 * np.cos(a), .5, .012 * np.sin(a)), (q * np.cos(a) * .6, .22, q * .35 * np.sin(a)), (q * np.cos(a), .0 + g.uniform(0, .05), q * .5 * np.sin(a))], .0035, 'mt' + c, n=3, caps=False)
def desk(k):
    """the yellow study desk with its shelves that had been put out on the landing (3110:95)"""
    m = 'pine#ecc472'; w, d = .95, .5; b = lambda *q: k.box(*q, m, r=.004, lm=26); b(0, 0, 0, .03, .74, d); b(w - .03, 0, 0, w, .74, d); b(0, .74, 0, w, .77, d + .03); b(.56, .5, .04, w - .03, .73, d - .02); b(.03, .1, .02, w - .03, .7, .035)
    b(0, .77, 0, .025, 1.86, .26); b(w - .025, .77, 0, w, 1.86, .26); b(-.03, 1.86, 0, w + .03, 1.89, .29); b(.025, .77, 0, w - .025, 1.86, .012); [b(.025, y, .01, w - .025, y + .02, .25) for y in (1.14, 1.22, 1.52)]; b(.52, 1.24, .02, .54, 1.52, .24); k.box(.2, .772, .12, .74, .78, .46, 'pa#e8dcc8', lm=0); k.box(.24, .782, .16, .78, .786, .5, 'pa#c84a4a', lm=0)
def pillar(k, z, y, h, mat, x0=XO, x1=-.06, w=.24): k.box(x0, y, z - w / 2, x1, y + h, z + w / 2, mat, r=.008, skip='yY', lm=40)
PIL = ((-3.245, .33), (-6.23, .38), (-9.35, .30), (-13.4, .28))                                            # the uprights: middle, breadth
SLOTS = [(-5.819, -5.736), (-5.619, -5.529), (-5.400, -5.288), (-5.162, -5.036), (-4.910, -4.810), (-4.683, -4.588), (-4.464, -4.343), (-4.224, -4.110), (-3.995, -3.879), (-3.760, -3.664)]
def slotted(k, x0, x1, za, zb, ya, yb, rows, mat, west=None, lm=30, top=False):
    """a concrete screen between za and zb with narrow upright slots (rows of heights), its west face with a dress of its own"""
    H_ = [(a, y0, b, y1) for a, b in SLOTS if a > za and b < zb for y0, y1 in rows]
    if west: k.panel((x0, ya, za), (0, 0, 1.), (0, 1., 0), zb - za, yb - ya, west, [(a - za, c - ya, b - za, d - ya) for a, c, b, d in H_], lm, uv0=(za + 8.6, ya + .44 - west_y(ya)))
    else: wall(k, 'x', x0, za, zb, ya, yb, -1, mat, H_, lm)
    wall(k, 'x', x1, za, zb, ya, yb, 1, mat, H_, lm)
    for a, c, b, d in H_: wall(k, 'z', a, x0, x1, c, d, 1, mat, (), 16); wall(k, 'z', b, x0, x1, c, d, -1, mat, (), 16); up(k, x0, a, x1, b, c, mat, 16); dn(k, x0, a, x1, b, d, mat, 16)
west_y = lambda y: 0.
def gallery(k, n):
    """one storey of the gallery with the stair hall beside it"""
    f, y = FL[n], YF[n]; top = y + ceil_(n); e1, e2 = f['e1'], f['e2']; W5 = n == 5
    # floors
    up(k, XI + .03, C4, XW, Z0, y, f['tile']); up(k, XO, C4, XI + .03, Z0, y - .004, 'oldcement'); up(k, XI + .02, -1.78, XW, -1.52, y + .002, 'oldcement'); up(k, XS0, C4, XO, -9.42, y - .003, 'oldcement'); wall(k, 'x', XS0, C4 - .12, -9.25, y - .18, y, -1, 'greywash', (), 14); dn(k, XS0, C4, XS, -9.25, y - .18, 'greywash', 14); up(k, XS, -9.42, XM[0], -9.0, y - .003, 'oldcement'); up(k, -1.5, -15.0, 9, C4, y - .001, 'gtc' if W5 else f['tile'])
    for a, b, c, d in ((XO, C4, XW, Z0), (XS, C4, XO, -9.42), (-1.5, -15., 9, C4)): dn(k, a, b, c, d, y - .18, 'limewhite', 20)
    skin(k, [(XO, y - .18, -9.4), (XO, y - .18, Z0), (XO, y, Z0), (XO, y, -9.4)], None, (-9, y, -4), 'greywash', lm=14); skin(k, [(XS, y - .18, -9.42), (XO, y - .18, -9.42), (XO, y, -9.42), (XS, y, -9.42)], None, (-2, y, 9), 'greywash', lm=14)
    # the ceiling over it when nothing else gives one, beams at the uprights
    if W5:
        for a, b, c, d in ((XO - .3, C4, XW, Z0), (XS0, C4, XO - .3, ZL - .3), (-1.5, -15., 9, C4)): dn(k, a, b, c, d, top, 'limewhite', 20)
    for i, z in enumerate((C1, C2, C3, C4)): k.box(XO, top - .28, PIL[i][0] - .1, XW, top, PIL[i][0] + .1, 'limewhite' if n > 1 else 'greywash', skip='Y', lm=20); pillar(k, PIL[i][0], y, ceil_(n) - .28, f['col'][i], w=PIL[i][1])
    k.box(XO, top - .22, C4, XO + .16, top, Z0, 'limewhite', skip='Y', lm=16)
    # the row of uprights under its coping
    slotted(k, XO, XI, -6.05, -3.41, y - .21, y + .97, [(y - .12, y + .92)], f['par'], 'bal' if W5 else None); cap(k, ((XO + XI) / 2, y + .96, -6.05), ((XO + XI) / 2, y + .96, -3.41), .29, .055, f['par']); k.solid((XO, y, -6.05), (XI, y + 1., -3.08))
    # first bay: a fat round rail on thin bars (the fifth), a wall or the like lower down
    if n >= 3 or n == 1:
        g = 'pl#a9aaa4' if n == 5 else 'pl#8f9aa0'; k.cyl((-.17, y + .97, -3.09), (-.17, y + .97, Z0 - .14), .046, g, n=12, lm=0); k.cyl((-.17, y + .12, -3.09), (-.17, y + .12, Z0 - .14), .014, g, n=6); [k.cyl((-.17, y + .0, z), (-.17, y + .95, z), .009, g, n=5) for z in np.arange(-2.94, Z0 - .2, .145)]
    else: k.box(XO + .02, y, -3.1, XI, y + .95, Z0 - .1, f['par'], lm=20); cap(k, (-.17, y + .94, -3.1), (-.17, y + .94, Z0 - .1), .3, .06, f['par'])
    k.solid((XO, y, C1), (XI, y + 1., Z0)); k.box(XO, y, Z0 - .16, XI, top, Z0, e1, skip='yY', lm=30)
    # third bay: a solid parapet over the flight below; at the head of the stair one across
    if W5:
        k.panel((XO, y - .42, -8.6), (0, 0, 1.), (0, 1., 0), 2.18, 1.34, 'bal', (), 30, uv0=(0., .02)); wall(k, 'x', XO, -9.2, -8.6, y - .42, y + .92, -1, 'greywash', (), 30); wall(k, 'x', XI, -9.2, -6.42, y, y + .92, 1, f['stair'], (), 30); dn(k, XO, -9.2, XI, -6.42, y - .42, 'greywash', 16)
        k.panel((XO, y - .42, -6.42), (0, 0, 1.), (0, 1., 0), .37, .42, 'bal', (), 30, uv0=(2.18, .02))
    else: k.box(XO, y - .42, -9.2, XI, y + .92, -6.42, f['stair'], lm=30)
    cap(k, ((XO + XI) / 2, y + .92, -9.2), ((XO + XI) / 2, y + .92, -6.42), .3, .07); k.solid((XO, y, C3), (XI, y + 1., C2))
    if W5: k.box(XM[0], y, -9.42, XO, y + .92, -9.28, f['stair'], skip='y', lm=30); cap(k, (XM[0], y + .92, -9.35), (XO, y + .92, -9.35), .2, .07); k.solid((XM[0] - .02, y, -9.42), (XO, y + 1., -9.28))
    else:                                                                              # lower down the flight from above comes out here: the floor goes on to its last step
        up(k, XM[0], -9.42, XO, -9.0, y - .003, 'oldcement'); n > 1 and dn(k, XS0, -9.42, XO, -9.0, y - .18, 'limewhite', 20); n > 1 and wall(k, 'z', -9.0, XM[0], XO, y - .18, y - .004, 1, 'greywash', (), 14)
    # the east side: doors and windows of the flats
    zs = -6.3; H1 = [(-4.3, y, -3.42, y + 2.06)]; J = [(-5.28, y + 1.86, -4.78, y + 2.12), (-5.92, y + 1.86, -5.42, y + 2.12)]; H2 = [(-10.64, y, -9.82, y + 2.06), (-12.1, y + .88, -11.15, y + 2.22)]; DW = (-7.6, y + .95, -6.75, y + 2.2) if n in (4, 2) else (-7.2, y + 1.55, -6.78, y + 2.25)
    wall(k, 'x', XW, zs, Z0, y, top, -1, e1, H1 + (J if n >= 3 else [(-5.75, y + .88, -4.8, y + 2.2)])); wall(k, 'x', XW, C4, zs, y, top, -1, e2, H2 + [DW]); wall(k, 'z', C4, XW - .002, XW + .22, y, top, -1, e2, (), 20); k.cyl((XW - .03, y, zs + .02), (XW - .03, top, zs + .02), .03, 'pl#d9d6cc', n=8)
    c506 = {5: '#e6e4da', 4: '#d9cfae', 3: '#c2c4b4', 2: '#d9b06a', 1: '#b9b4a4'}[n]
    with k.at(XW - .012, y, -4.3, ry=-90): irondoor(k, .88, 2.02, c506, 'cl#b9ad62' if n == 5 else 'gl#2a1f1c')
    if n >= 3:
        for a, b, c, d in J:
            with k.at(XW, b, a, ry=-90):
                w = c - a; hh = d - b; [k.box(*q, 'pl#e2dfd2', lm=0) for q in ((-.035, -.035, -.02, 0, hh + .035, .02), (w, -.035, -.02, w + .035, hh + .035, .02), (0, hh, -.02, w, hh + .035, .02), (0, -.035, -.02, w, 0, .02))]; k.quad((0, 0, -.06), (w, 0, -.06), (w, hh, -.06), (0, hh, -.06), 'gl#3a392e', lm=10); [k.quad((0, .005 + i * hh / 3, .012), (w, .005 + i * hh / 3, .012), (w, (i + .95) * hh / 3, -.02), (0, (i + .95) * hh / 3, -.02), 'gl#6d6c58', lm=0) for i in range(3)]
    else:
        with k.at(XW, y + .88, -5.75, ry=-90): louvre(k, .95, 1.32, 'pl#d2a25a', 2, 'pl#d2a25a')
    with k.at(XW - .012, y, -10.64, ry=-90): irondoor(k, .82, 2.02, {5: '#e0d3a2', 4: '#cfc5a6', 3: '#a9b0a6', 2: '#d9b06a', 1: '#c9c4b4'}[n], 'cl#c9b26a' if n == 5 else 'gl#2a1f1c')
    lc = {5: '#dcc684', 4: '#43201d', 3: '#4a2a28', 2: '#d2a25a', 1: '#7a8a7a'}[n]
    with k.at(XW, y + .88, -12.1, ry=-90): louvre(k, .95, 1.34, 'pl' + lc, 2, 'pl' + lc)
    a, b, c, d = DW
    with k.at(XW, b, a, ry=-90): louvre(k, c - a, d - b, 'pl#26241f' if n == 5 else 'pl' + lc, 1 if n != 4 else 2, 'pl#26241f' if n == 5 else 'pl' + lc)
    for z, dark in ((-4.62, 1), (-10.72, 1)):
        with k.at(XW - .006, y + 2.0, z - .09, ry=-90): k.box(0, 0, 0, .17, .10, .004, 'pl#1b1a1c', lm=0); k.picture((.006, .006, .0045), (.164, .006, .0045), (.164, .094, .0045), (.006, .094, .0045), 'plate2', lm=0) if n == 5 and z > -5 else None
    for x, z in ((.8, -7.7), (-1.65, -11.3)) if n in (5, 3, 1) else ((.8, -7.7),):
        with k.at(x, top, z): k.cyl((0, 0, 0), (0, -.10, 0), .028, 'pl#e6e2d6', n=8); k.lathe([(1e-3, -.27), (.03, -.262), (.047, -.23), (.05, -.19), (.036, -.13), (.026, -.1)], 'bulbg', 12); k.lamp('bulbg', 0, (0, -.2, 0), r=.05)
    wall(k, 'z', Z0, XI, XW, y, top, -1, e1, [(.14, y, 1.16, y + 2.06)]); up(k, .14, Z0, 1.16, Z0 + .12, y + .001, 'oldcement'); [wall(k, 'x', x_, Z0, Z0 + .12, y, y + 2.06, sg, e1) for x_, sg in ((.14, 1), (1.16, -1))]; dn(k, .14, Z0, 1.16, Z0 + .12, y + 2.06, e1)
    if n < 5:
        with k.at(1.16, y, Z0 + .05, ry=180): folding(k, 1.02, 2.03, {4: '#cfc8b4', 3: '#a9b0a6', 2: '#c9c4b4', 1: '#8f9aa0'}[n], 'mahd')
    # the far end: a parapet, behind it the gallery of the north wing going east into the dark
    k.box(-.06, y, C4 - .12, XW, y + .98, C4, 'ochre' if W5 else f['par'], skip='y', lm=30); cap(k, (-.06, y + .98, C4 - .06), (XW, y + .98, C4 - .06), .22, .05); k.solid((-.06, y, C4 - .12), (XW, y + 1., C4))
    wall(k, 'z', -15., -1.5, 9, y, top, 1, f['rec'], [*([(-1.22, y, -.36, y + 2.06)] if n != 4 else []), (1.9, y + .85, 3.0, y + 2.2), (4.6, y + .85, 5.6, y + 2.2)]); wall(k, 'x', -1.5, -15., C4, y, top, 1, f['rec']); wall(k, 'x', 9, -15., C4, y, top, -1, 'greywash'); wall(k, 'z', C4 - .12, XW, 9, y, y + .98, -1, 'limewhite'); k.box(XW, y + .98, C4 - .14, 9, y + 1.02, C4 + .02, 'oldcement', lm=10)
    if n != 4:
        with k.at(-1.22, y, -15. + .012): irondoor(k, .86, 2.02, '#d6d2b4')
    for x, c, w in ((1.9, '#d6d0a4' if W5 else lc, 1.1), (4.6, '#1f2a24', 1.0)):
        with k.at(x, y + .85, -15.): louvre(k, w, 1.35, 'pl' + c, 2, 'pl' + c)
    # a shaft of light beyond its parapet
    for q, o in (((XW + .02, C4, 9, -11.2), 0),): wall(k, 'z', q[3], q[0], q[2], y - .18, y + ST - .18, -1, 'limewhite', lm=6); wall(k, 'x', q[0] + .01, q[1], q[3], y - .18, y + ST - .18, 1, 'limewhite', lm=6); wall(k, 'x', q[2], q[1], q[3], y - .18, y + ST - .18, -1, 'limewhite', lm=6)
    # the hall at the head of the stair: 501's white door, the opening to the west
    wall(k, 'z', C4, XS, -1.5, y, top, 1, f['hall'], [(-2.72, y, -1.87, y + 2.06)] if n != 4 else [(-2.78, y + .82, -1.72, y + 2.2)]); [(k.box(XS0, y, q0, XS, y + .95, q1, f['hall'] if n < 5 else 'greywash', skip='y', lm=26), cap(k, ((XS0 + XS) / 2, y + .95, q0), ((XS0 + XS) / 2, y + .95, q1), .26, .05, 'limewhite')) for q0, q1 in (((C4, -9.25),) if n > 1 else ((C4, -12.6), (-10.1, -9.25)))]; k.box(XS0, y + 2.38, C4, XS, top, -9.25, f['hall'], lm=20); k.box(XS0, y + .95, C4, XS, y + 2.4, -12.7, f['hall'], skip='yY', lm=26); k.box(XS0, y + .95, -9.7, XS, y + 2.4, -9.25, f['hall'] if n < 5 else 'ochre', skip='yY', lm=26); [k.solid((XS0, y, q0), (XS, y + 1.2, q1)) for q0, q1 in (((C4, -9.0),) if n > 1 else ((C4, -12.6), (-10.1, -9.0)))]
    if n == 4:
        with k.at(-2.78, y + .82, C4): louvre(k, 1.06, 1.38, 'pl#2b1d1b', 2, 'pl#2b1d1b')
    else:
      with k.at(-2.72, y, C4 + .01): panelled(k, .85, 2.04, {5: 'pl#d3dbe2', 4: 'pl#2a2420', 3: 'pl#1f1c1a', 2: 'pl#c9d6e0', 1: 'pl#8f8a80'}[n])
    for a, b in (((-1.5, C4 - .2), (-.3, C4)),): k.solid((XS, y, C4 - .3), (-1.5, y + 2, C4)); k.solid((-1.6, y, -15.), (-1.5, y + 2, C4)); k.solid((-1.5, y, -15.2), (9, y + 2, -15.)); k.solid((XW, y, C4 - .15), (9, y + 1, C4)); k.solid((XW, y, C4), (XW + .3, y + 2, Z0)); k.solid((XO, y, Z0), (XW, y + 2, Z0 + .3))
    for i, z in enumerate((C1, C2, C3, C4)): k.solid((XO, y, z - .13), (-.05, y + 2.4, z + .13))
    k.solid((8.4, y, -15.), (9, y + 1.2, C4))
def stair(k, n, under=True):
    """from storey n down to n - 1: a flight on the west side to a landing at the south end, another back north to the floor below; low steps, deep treads, a strip for bicycles (video 3110: 72–108 s)"""
    f, y = FL[n], YF[n]; yl = y - LAND; s = f['stair']; b = FL[n - 1]['stair']; n1 = 13; r1 = LAND / n1; h2 = ST - LAND; n2 = 14; r2 = h2 / n2; t2 = .354; zt = ZS - (n1 - 1) * TR; W5 = n == 5
    F1, F2 = (XS, XM[0], ZS, yl, n1, r1, TR, -1), (XM[2], XO, ZS - (n2 - 1) * t2, y - ST, n2, r2, t2, 1)
    if under: cheeks(k, *F1); cheeks(k, *F2); k.box(XS, y - .30, -9.12, XM[0] if W5 else XO, y - .17, -8.99, 'greywash', skip='Y', lm=14)                     # what is seen of it from the storey below, the slab's edge beam
    if under:
        k.box(XS0, yl - .32, ZS - .02, XO, yl - .15, ZS + .12, 'greywash', skip='Y', lm=14)                                                                      # the landing's beam
        for a, c, z1, q0, q1 in ((XS0, XS, -9.25, yl, y + .10), (XM[0], XM[1], -9.0, yl, y + .03), (XM[1], XM[2], -9.05, yl, y - ST + .08)): skin(k, [(a, q0 - .3, ZS), (c, q0 - .3, ZS), (c, q1 - .3, z1), (a, q1 - .3, z1)], None, ((a + c) / 2, q0 - 40, ZS), 'greywash', lm=14)     # the parapets from below
    if under == 'only': return
    flight(k, *F1); up(k, XS, zt - .02, XM[0], -9.0, y - .003, 'oldcement') if zt > -9.0 else None; flight(k, *F2)
    # the landing, a low rail of a concrete beam on thin bars round it, the stout post at its corner
    up(k, XL, ZS, XO, ZL + .02, yl, 'oldcement'); dn(k, XL, ZS, XO, ZL, yl - .16, 'greywash', 20); wall(k, 'z', ZS, XL, XS0, yl - .16, yl, -1, 'greywash')
    for q, o in (([(XL, ZL), (XO, ZL)], (0, 0, 9)), ([(XL, ZS), (XL, ZL)], (-9, 0, 0))): a, c = q; skin(k, [(a[0], yl - .16, a[1]), (c[0], yl - .16, c[1]), (c[0], yl, c[1]), (a[0], yl, a[1])], None, ((a[0] + c[0]) / 2 + o[0], yl, (a[1] + c[1]) / 2 + o[2]), 'greywash', lm=14)
    k.box(XS0 - .43, yl - ST + LAND if n > 2 else G0, ZL - .60, XS0 - .06, yl + LAND + CE if W5 else yl + ST, ZL - .24, 'greywash#a59787', r=.012, skip='yY', lm=30)
    k.box(XL + .2, yl + .58, ZL - .1, XO, yl + .71, ZL + .02, 'oldcement', r=.01, lm=26); k.box(XL, yl + .58, ZS - .1, XL + .12, yl + .71, ZL - .5, 'oldcement', r=.01, lm=26); [k.cyl((x, yl, ZL - .04), (x, yl + .58, ZL - .04), .006, 'mt#4a3a30', n=4) for x in np.arange(XS0 + .3, XO, .19)]; [k.cyl((XL + .06, yl, z), (XL + .06, yl + .58, z), .006, 'mt#4a3a30', n=4) for z in np.arange(ZS + .05, ZL - .6, .19)]
    for h in (.16, .38): k.box(XS0 + .17, yl + h, ZL - .046, XO, yl + h + .008, ZL - .038, 'mt#4a3a30', lm=0); k.box(XL + .056, yl + h, ZS, XL + .064, yl + h + .008, ZL - .6, 'mt#4a3a30', lm=0)
    k.solid((XL - .1, yl, ZL - .06), (XO, yl + .9, ZL + .1)); k.solid((XL - .1, yl, ZS), (XL + .14, yl + .9, ZL)); k.solid((XL, yl, ZS - .2), (XS0, yl + .9, ZS)); k.solid((XS0 - .43, yl, ZL - .60), (XS0 - .06, yl + 2, ZL - .24))
    # the west wall: a parapet going down beside the steps to a rounded end at the landing, uprights on its upper part only, the broad one before them
    slope(k, XS0, XS, ZS, -9.25, yl, y + .10, .92, s, .24); yw = lambda z: yl + (y + .10 - yl) * (z - ZS) / (-9.25 - ZS); fins(k, XS0 + .02, XS - .02, -6.42, -9.1, (yw(-6.42) + 1.0, yw(-9.1) + 1.0), y + 2.4, 10, 'greywash#e0c4a2'); k.box(XS0, y + 2.38, -9.25, XS, y + ceil_(n), ZL if W5 else -6.05, 'greywash' if n < 5 else 'ochre', skip='yY' if n < 5 else 'Y', lm=16); k.box(XS0, yw(-6.05) + .9, -6.42, XS, y + 2.4, -6.05, 'greywash#dcbf9c', skip='yY', lm=30); k.box(XS0 + .03, y + 1.5, -9.2, XS - .03, y + 1.6, -6.4, 'greywash#e0c4a2', lm=16)
    # the two parapets in the middle, back to back
    slope(k, XM[0], XM[1], ZS, -9.0, yl, y + .03, .92, 'yellowchip' if W5 else s, .16); slope(k, XM[1], XM[2], ZS, -9.05, yl, y - ST + .08, .92, 'limewhite#efd9b8' if n > 3 else b, .16); k.box(XM[0] - .03, yl, ZS - .02, XM[2] + .03, yl + .97, ZS + .1, 'limewhite', r=.02, lm=30)
    k.solid((XS0, yl, -9.25), (XS + .02, y + 1, ZS)); k.solid((XM[0] - .02, y - ST, -9.2), (XM[2] + .02, y + .9, ZS + .1))
    # the screen between landing and gallery, its slots under those of the balustrade above
    slotted(k, XO, XI, -6.05, -3.41, yl - .22, y - .21, [(yl - .02, y - .30)], FL[n]['par'], lm=20); pillar(k, PIL[0][0], yl - .22, y - yl + .22, FL[n]['par'], w=.33); pillar(k, PIL[1][0], yl - .22, y - yl + .22, FL[n]['par'], w=.38); k.solid((XO, yl, C2 + .1), (XI, y - .1, ZL))
def dress5(k):
    """what stood about on the fifth that afternoon"""
    gate507(k)
    with k.at(m=np.array([[0, 0, -.98, -.325], [0, .89, 0, -LAND], [.76, 0, 0, -3.89], [0, 0, 0, 1.]])): desk(k)
    k.solid((-.9, -LAND, -3.95), (-.3, .3, -3.1))
    with k.at(-.13, 0, C1 + .20): k.lathe([(1e-3, .005), (.10, .005), (.135, .2), (.143, .205), (.125, .195), (.10, .15), (1e-3, .16)], 'pl#d98f8c', 16); k.cyl((.02, 0, C2 + .2), (.02, 2.8, C2 + .2), .055, 'pl#c9c9c6', n=14, lm=20)
    for i in range(7): k.tube([(-.05 + .012 * (i % 3), 2.7, C1 + .13 + .014 * i), (-.045 + .012 * (i % 3), 1.6, C1 + .135 + .013 * i), (-.05 + .01 * (i % 3), .9 + .05 * i, C1 + .13 + .014 * i)], .0055, ('mt#1f1f21', 'mt#c9c9c4', 'mt#2a2a2c')[i % 3], n=4, caps=False)
    for x, z, a in ((.06, C1 + .28, 8), (.13, C1 + .42, -6)):
        with k.at(x - .1, 0, z, ry=70, rz=a, s=.68): broom(k)
    with k.at(1.38, 0, -10.6, ry=90): bicycle(k, '#a9adb0')
    with k.at(1.08, 0, -11.6, ry=94): bicycle(k, '#c9582a', '#1c1c1e', .27, .92)
    k.box(XW - .16, 2.25, -13.2, XW, 2.62, -12.5, 'me#8f9298', r=.006, lm=0); [k.box(XW - .19, 2.3, z, XW - .16, 2.5, z + .16, 'gl#3a3d40', lm=0) for z in (-13.15, -12.94, -12.73)]
    for i in range(6): wire(k, (XW - .06, 2.6 - .02 * i, -12.6), (-.18, 2.5 - .015 * i, C3), .10 + .02 * i, .006); wire(k, (XW - .05 - .01 * i, 2.66, -12.5), (XW - .05 - .01 * i, 2.62, -.6), .05, .005)
    with k.at(-.18, 0, -.62): k.lathe([(.1, 0), (.11, .02), (.1, .16), (.085, .2), (.13, .22), (.02, .34), (.015, .37), (1e-3, .38)], 'mt#b0683f', 8)
    pass
def dress_low(k):
    y = YF[4]
    with k.at(1.44, y, -4.7, ry=90): bicycle(k, '#3a3d42')
    with k.at(1.2, y, -12.2, ry=88): bicycle(k, '#5f6f8a')
    for z, c in ((-9.75, '#a85a3a'), (-13.0, '#7a5a42')):
        with k.at(-.2 if z > -10 else -2.9, y if z > -10 else y, z): pot(k, .16, .3, 'pl' + c); plants.bush(k, -.28, -.28, .28, .28, .3, .7, 22, 'broad', .32, 7)
    y = YF[3]; k.box(XW - .5, y, -5.2, XW - .02, y + .72, -3.0, 'mt#a5684c', lm=26); [k.box(XW - .46, y + .72, z, XW - .06, y + 1.02, z + .5, 'cl#cfcabd', r=.05, lm=0) for z in (-5.1, -4.4, -3.6)]
    with k.at(-2.6, y, -13.0): k.lathe([(.16, 0), (.17, .03), (.15, .1), (.2, .3), (.12, .46), (.06, .5), (.1, .56), (1e-3, .6)], 'mt#6a6660', 10)
    y = YF[2]
    for z, c, s in ((-3.2, '#7a2a34', 1.), (-4.5, '#2f4a6a', 1.), (-6.4, '#2a2a2e', .95)):
        with k.at(.32, y, z, ry=90): bicycle(k, c, '#1c1c1e', .33, s)
    for i, (z, c) in enumerate(((-1.0, '#b06a3a'), (-1.0, '#c9b49a'), (-1.5, '#d9c9a4'))): k.box(-.0, y + (.42 * (i == 1)), z - .3, .42, y + .42 * (1 + (i == 1)) - .02, z + .2, 'pa' + c, lm=0)
    y = YF[1]
    for x, z, c in ((.2, -4., '#1c2230'), (.25, -7.4, '#7a1c1c')):
        with k.at(x, y, z, ry=92): moto(k, c, 'wave')
def ground(k):
    """the first floor's own level and the steps down to the yard"""
    f, y = FL[1], YF[1]; yl = y - .6
    with k.light(20):
        for i in range(4): pass
        # the plinth under the first floor: along the gallery, round the hall
        for sg, ax, c, a0, a1 in ((-1, 'x', XO, -9.42, Z0), (1, 'z', -9.42, XS0, XO), (-1, 'x', XS0, C4 - .12, -12.6), (-1, 'x', XS0, -10.1, -9.42)): wall(k, ax, c, a0, a1, G0, y - .17, sg, 'greywash#b5aea2')
    n = 4; r = .6 / n
    for i in range(n): z0 = -12.4; x = XS0 - .3 * (n - 1 - i) - .3; k.box(XS0 - .3 * (n - i), G0, -12.6, XS0 - .3 * (n - 1 - i), G0 + r * (i + 1), -10.1, 'oldcement', skip='y', lm=22)
def exterior(k):
    """walls, cages, blinds and roofs as they are seen from the yard, the lane and the street"""
    H = 3.0; T0, T1 = 11.62, 6.32
    with k.light(7):
        P_, WX, RX = 'stucco#c9bd9c', -.22, D.BE[0]                                  # the fifth's own outer faces belong to the flat (outside.py): left out here
        HS = [h for n in (4, 3, 2, 1) for h in ((5.55, YF[n] + .92, 7.65, YF[n] + 2.24), (10.05, YF[n] + .92, 11.10, YF[n] + 2.24), (2.0, YF[n], 4.7, YF[n] + 2.4))] + [(8.95, YF[1], 9.75, YF[1] + 2.05)]
        for y0, y1 in ((G0, -.3), (2.6, 3.1)): wall(k, 'z', T1, WX, T0, y0, y1, 1, P_, HS if y0 < -1 else ()); (wall(k, 'x', T0, 2.78, T1, y0, y1, 1, P_), wall(k, 'z', 2.78, RX, T0, y0, y1, -1, P_)) if y0 > 0 else None; wall(k, 'x', RX, -.22, T1, y0, y1, 1, P_)
        for y0, y1, z0, z1 in ((G0, -.2, -.25, 2.86), (2.6, 3.1, -.25, 2.86), (-.2, 2.6, -.25, .1)): wall(k, 'x', WX, z0, z1, y0, y1, -1, 'limewhite#dfcda6')
        wall(k, 'x', -.45, 2.86, T1, G0, 3.1, -1, 'greywash#d3c4aa', lm=8); wall(k, 'z', 2.86, -.45, WX, G0, 3.1, -1, 'greywash#d3c4aa', lm=8); wall(k, 'z', T1, -.45, WX, G0, 3.1, 1, P_)
        for ya, yb in ((2.8, -.42), (-.9, -3.7)): lay(k, 'W_wall', [(-.45, ya, 5.14), (-.45, ya, 6.24), (-.45, yb, 6.24), (-.45, yb, 5.14)], 10, .008)
        wall(k, 'x', RX, -13.05, -.22, G0, 3.1, 1, P_); wall(k, 'z', -13.05, RX, 14.95, G0, 3.75, 1, col('N_low', .05, .29, .5, .38)); wall(k, 'x', 14.95, -24.5, -13.05, G0, 3.75, 1, col('N_low', .05, .29, .5, .38)); wall(k, 'x', 10.6, -24.5, -13.05, 3.0, 3.75, -1, 'stucco#b9ad94'); wall(k, 'z', -24.5, -7.1, 14.95, G0, 3.1, -1, 'stucco#c4b48f'); wall(k, 'x', -7.1, -24.5, -13.7, G0, 3.1, -1, 'stucco#b9ad94'); wall(k, 'z', -13.7, -7.1, XS0, G0, 3.1, 1, 'stucco#b9ad94')
        for q in ((-.6, -.4, T0 + .3, T1 + .4), (XS0 - .4, -13.6, T0 + .3, -.4), (-7.4, -24.8, 15.0, -13.1)): up(k, *q, 3.12, 'concrete#8f8a80', 2); dn(k, *q, 2.95, 'greywash', 2); a, b, c, d = q; [skin(k, [(p[0], 2.95, p[1]), (r[0], 2.95, r[1]), (r[0], 3.12, r[1]), (p[0], 3.12, p[1])], None, ((p[0] + r[0]) / 2 + o[0], 3, (p[1] + r[1]) / 2 + o[1]), 'greywash', lm=2) for p, r, o in (((a, b), (c, b), (0, -9)), ((c, b), (c, d), (9, 0)), ((c, d), (a, d), (0, 9)), ((a, d), (a, b), (-9, 0)))]
    # sheets of old roofing sloping down to the west over balcony and stair, on steel brackets
    skin(k, [(-2.35, 2.72, -.35), (-2.35, 2.72, 6.6), (.9, 3.45, 6.6), (.9, 3.45, -.35)], None, (-3, 40, 3), 'tin#a59a86', lm=6); skin(k, [(-2.35, 2.70, -.35), (-2.35, 2.70, 6.6), (.9, 3.43, 6.6), (.9, 3.43, -.35)], None, (-1, -40, 3), 'limewhite', lm=8)
    [k.tube([(-2.3, 2.66, z), (-.32, 3.0, z), (-.32, 2.2, z), (-2.0, 2.68, z)], .02, 'mt#4a4038', n=5) for z in (.0, 1.5, 3.0, 4.6, 6.2)]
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
    k.box(-.92, -.42, -.28, -.22, -.19, 2.93, 'limewhite', r=.01, lm=16)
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
def home():
    """507's own balconies as they are seen from outside, with the dark of the rooms behind their openings"""
    import outside, shell; k = Kit(lm=30, seed=19, small=.12); shell.maindoor(k); outside.westbalcony(k, '2013'); outside.loggia(k, '2013'); outside.eastcage(k, '2013'); b = 'roomdark'; k.box(.10, .02, .5, .14, 2.3, 2.6, b, lm=0); k.box(2.0, .02, 6.0, 3.6, 2.2, 6.04, b, lm=0); k.box(5.3, .8, 5.95, 7.7, 2.3, 5.99, b, lm=0); k.box(10.5, .8, 5.95, 11.4, 2.3, 5.99, b, lm=0); k.box(.4, 1.3, 5.95, 1.4, 2.3, 5.99, b, lm=0); k.box(10.1, .0, .0, 10.14, 2.3, 2.5, b, lm=0); k.box(11.15, .7, 3.6, 11.19, 2.3, 5.8, b, lm=0); k.solids = []; return k
def fifth():
    k = Kit(lm=30, seed=15, small=.12)
    with k.tagged('gallery5'): gallery(k, 5)
    with k.tagged('stair5'): stair(k, 5, under=None)
    with k.tagged('things5'): dress5(k)
    return k
def lower():
    k = Kit(lm=20, seed=17, small=.15)
    y = YF[5]; dn(k, XS0, -9.42, XM[0], -9.0, y - .18, 'limewhite', 20); dn(k, XM[0], -9.42, XO, -9.28, y - .002, 'greywash', 14); wall(k, 'x', XM[0], -9.42, -9.0, y - .18, y, 1, 'greywash', (), 14)      # the fifth floor's edge at the head of the stair, seen from below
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
