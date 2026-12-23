"""The neighbours of 32 Vạn Bảo in June 2013, in the flat's metres (x east, y up from the fifth floor, z south; the ground lies 13.4 m below): the row across the street, the lane and villas to the south, the yard, the
estate's other blocks. Where the video shows a wall it wears its own picture (tex/quarter.webp, taken straight on by sfm/patches.py and fronts.py); positions out of the same frames, checked on the aerial view and the map."""
import json, sys; from kit import *; from things_out import *; import plants; from plants import tree, bush, hang, palm, cards
import mats; M = mats.M; G0 = -13.4; GS = -12.6; Q = json.load(open('/home/claude/vb/make/pic/quarter.json')); QW, QH = Q['size']
M.update(plants.MATS); M.update(yardcon=dict(map='yardcon', color='#b8ad9c', tile=[5.12, 5.12], rough=.88)); M.update(quarter=dict(map='quarter', emap='quarter_e', emi=(1, 1, 1), lamp='panes', color='#ffffff', tile=[1, 1], clamp=True, rough=.8), streetl=dict(color='#fff4e0', rough=.4, emi=(1., .86, .62), lamp='street'), stucco=dict(map='stucco', nmap='oldpaint_n', color='#ffffff', tile=[4.2, 4.2], rough=.92, nk=.2), asphalt=dict(map='asphalt', color='#dcd9d4', tile=[3., 3.], rough=.95), pave=dict(map='concrete', nmap='concrete_n', color='#c9c4b8', tile=[1.9, 1.9], rough=.93, nk=.6),
 clay=dict(map='clay', nmap='clay_n', color='#ffc9ac', tile=[1.2, 1.2], rough=.85, nk=.9), scales=dict(map='scales', nmap='scales_n', color='#ffffff', tile=[1., 1.], rough=.8, nk=.9), tin=dict(map='tin', nmap='tin_n', color='#ffffff', tile=[.76, .76], rough=.5, nk=.8), stripes=dict(map='stripes', color='#ffffff', tile=[1, 1], rough=.8, two=True, thin=.4), railnet=dict(map='railnet', color='#ffffff', tile=[1, 1], rough=.6, two=True, alpha='cut'), winfar=dict(map='winfar', color='#ffffff', tile=[4, 4], rough=.35))
C_STR, C_LAN, C_GAL, C_LOG = np.array([11.03, .8, 1.9]), np.array([-2.9, .1, -3.7]), np.array([.2, 1.4, -1.35]), np.array([3.0, 1.55, 7.05])
# Three frames things were first measured in, and how each sits in the block's own axes (geo/svfit.py: the film from the balcony, two street pictures of 2017 and 507's own width, solved together):
# the row across the street, as the film from the parents' balcony gave it (GS its ground); the yard, as the film over the landing's rail gave it; the villas to the south, seen from the landing
ME = np.array([[1.12, 0, .0504, -.806], [0, 1.113, 0, .624], [0, 0, 1.12, -1.48], [0, 0, 0, 1.]])
def about(c, s): m = np.eye(4) * s; m[3, 3] = 1; m[:3, 3] = np.array(c, float) * (1 - s); return m
MY, MV = about((-2.9, -.46, -2.63), 1.0661), about((-3.3, -.14, -3.4), 1.06)
def uvq(n, u, v): x, y, w, h = Q['at'][n]; return (x + u * w) / QW, 1 - (y + v * h) / QH        # u across, v down, 0…1 of the picture
import cv2 as _cv
_A = _cv.imread('/home/claude/vb/make/tex/quarter.webp')[..., ::-1]; _S = _cv.imread('/home/claude/vb/make/tex/stucco.webp')[..., ::-1]; _lin = lambda a: np.where(a <= 10.3, a / 255 / 12.92, ((a / 255 + .055) / 1.055) ** 2.4)
def col(n, u0, v0, u1, v1, mat='stucco', k=1.):
    """plain plaster of the colour a wall's picture has there (across, down)"""
    x, y, w, h = Q['at'][n]; a = _lin(_A[int(y + v0 * h):int(y + v1 * h) + 1, int(x + u0 * w):int(x + u1 * w) + 1].reshape(-1, 3).astype(float)); c = np.median(a, 0) * k / (_lin(_S.reshape(-1, 3).astype(float)).mean(0) if mat == 'stucco' else 1); c = np.clip(c, 0, 1); c = np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055) * 255; return mat + '#%02x%02x%02x' % tuple(int(round(q)) for q in c.clip(0, 255))
def skin(k, P, uv, see=None, mat='quarter', lm=None, L=None):
    """a flat polygon seen from `see`"""
    P = np.array(P, float); n = np.zeros(3)
    for i in range(1, len(P) - 1): n += np.cross(P[i] - P[0], P[i + 1] - P[0])
    n = nrm(n); T = [[0, i, i + 1] for i in range(1, len(P) - 1)]
    if see is not None and (np.array(see) - P[0]) @ n < 0: n = -n; T = [t[::-1] for t in T]
    e = nrm(P[1] - P[0]); f = np.cross(n, e); L = np.stack([(P - P[0]) @ e, (P - P[0]) @ f], 1); k.add(P, np.tile(n, (len(P), 1)), np.array(uv, float) if uv is not None else L + k.rng.random(2) * 3, T, mat, L, lm)
X0 = lambda z, d=0: 25.25 + .04 * z + d
EXT = dict(b1=(-27.2, -21.2, -8.2, 1.6), b2=(-21.4, -15.2, -9.4, -.6), b3=(-38.5, -27.2, -1.2, 6.6), a37=(-15.2, -11.2, -12.6, 3.5), a39u=(-11.4, -5.8, -7.2, 3.), a39l=(-11.4, -5.8, -12.6, -6.8), a41u=(-5.9, -1.9, -4.6, 8.), a41l=(-5.9, -1.9, -12.6, -3.), a43u=(-2.0, 2.2, -4.2, 3.), a43l=(-2.0, 2.2, -12.6, -3.), a45u=(2.0, 6.1, -5., 2.), a45l=(2.0, 6.1, -12.6, -3.), a47=(5.9, 9.8, -12.6, -2.), a49l=(9.6, 15.2, -12.6, -4.4), a49u=(9.6, 15.2, -8., 1.5))
R10 = json.load(open('/home/claude/vb/make/pic/row10.json')); M.update(row10=dict(map='row10', emap='row10_e', emi=(1, 1, 1), lamp='panes', color='#ffffff', tile=[1, 1], clamp=True, rough=.8))
def fq(k, n, z0, y0, z1, y1, d=0., side=None, poly=None, lm=9):
    """the same out of his own pictures of July 2010 (row10.py): 41 to 49"""
    a, b, c, e = R10['ext'][n]; x, y, w, h = R10['at'][n]; W, H = R10['size']; piece(k, lambda z, v: ((x + (z - a) / (c - a) * w) / W, 1 - (y + (e - v) / (e - b) * h) / H), z0, y0, z1, y1, d, side, poly, lm, 'row10')
def shift(z, y, d):
    """a spot of the row's front plane (z, y), carried along the sight line from the balcony to a plane d behind it"""
    p = np.array([X0(z), y, z]); s = (X0(z, d) - C_STR[0]) / (p[0] - C_STR[0]); return C_STR + (p - C_STR) * s
def fp(k, n, z0, y0, z1, y1, d=0., side=None, poly=None, lm=6, mat='quarter'):
    """a piece of house n's front; side: what closes the gap to the plane (d < 0: it stands out, d > 0: it lies back)"""
    a, b, c, e = EXT[n]; piece(k, lambda z, y: uvq(n, (z - a) / (b - a), (e - y) / (e - c)), z0, y0, z1, y1, d, side, poly, lm, mat)
def piece(k, uv, z0, y0, z1, y1, d, side, poly, lm, mat):
    q = poly or [(z0, y0), (z1, y0), (z1, y1), (z0, y1)]; P = [shift(z, y, d) for z, y in q]; skin(k, P, [uv(z, y) for z, y in q], C_STR, mat, lm=lm)
    if side:
        B = [np.array([X0(p[2]), p[1], p[2]]) for p in P]
        for i in range(len(P)): j = (i + 1) % len(P); c_ = (P[i] + P[j]) / 2; m = sum(P) / len(P); o = c_ + (c_ - m) * np.sign(-d) * 9 + [-.01, 0, 0]; skin(k, [P[i], P[j], B[j], B[i]], None, o, side, lm=3)
def block(k, x0, z0, x1, z1, y0, y1, wall='stucco#d9d3c4', roof='concrete', lm=1.5, faces='NSEW', par=.0, ry=0, at=None):
    """a plain house: walls and a flat roof with its low wall"""
    c = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    for f, (a, b) in dict(N=(1, 0), E=(2, 1), S=(3, 2), W=(0, 3)).items():
        if f not in faces: continue
        (ax, az), (bx, bz) = c[a], c[b]; n = dict(N=(0, 0, -1), S=(0, 0, 1), E=(1, 0, 0), W=(-1, 0, 0))[f]; m = np.array([(ax + bx) / 2, y0, (az + bz) / 2]); skin(k, [(ax, y0, az), (bx, y0, bz), (bx, y1 + par, bz), (ax, y1 + par, az)], None, m + np.array(n) * 9 + [0, 3, 0], wall, lm=lm)
    skin(k, [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], None, ((x0 + x1) / 2, y1 + 9, (z0 + z1) / 2), roof, lm=lm)
    if par:
        t = .12
        for q in ((x0, z0, x1, z0 + t), (x0, z1 - t, x1, z1), (x0, z0, x0 + t, z1), (x1 - t, z0, x1, z1)): k.box(q[0], y1, q[1], q[2], y1 + par, q[3], wall, skip='y', lm=0)
def gable(k, x0, z0, x1, z1, y, h, mat='clay', along='x', over=.35, wall=None, th=.08):
    """a pitched roof over a rectangle; along: the way its ridge runs"""
    o = over
    if along == 'x': m = (z0 + z1) / 2; e = h * (1 + 2 * o / (z1 - z0)) - h; A = [(x0 - o, y - e, z0 - o), (x1 + o, y - e, z0 - o), (x1 + o, y + h, m), (x0 - o, y + h, m)]; B = [(x1 + o, y - e, z1 + o), (x0 - o, y - e, z1 + o), (x0 - o, y + h, m), (x1 + o, y + h, m)]; ends = [((x0, y, z0), (x0, y, z1), (x0, y + h, m), (-9, 0, 0)), ((x1, y, z0), (x1, y, z1), (x1, y + h, m), (9, 0, 0))]
    else: m = (x0 + x1) / 2; e = h * (1 + 2 * o / (x1 - x0)) - h; A = [(x0 - o, y - e, z1 + o), (x0 - o, y - e, z0 - o), (m, y + h, z0 - o), (m, y + h, z1 + o)]; B = [(x1 + o, y - e, z0 - o), (x1 + o, y - e, z1 + o), (m, y + h, z1 + o), (m, y + h, z0 - o)]; ends = [((x0, y, z0), (x1, y, z0), (m, y + h, z0), (0, 0, -9)), ((x0, y, z1), (x1, y, z1), (m, y + h, z1), (0, 0, 9))]
    up = np.array([(x0 + x1) / 2, y + h + 30, (z0 + z1) / 2])
    for q in (A, B): skin(k, q, None, up, mat); skin(k, [np.array(p) - [0, th, 0] for p in q], None, up - [0, 80, 0], 'mt#6a5a50', lm=0)
    if wall:
        for a, b, c, s in ends: skin(k, [a, b, c], None, np.array(c) + s, wall)
def hip(k, c, y, h, r0, r1, mat='tin#964036', fin=None, under='mt#5a4a44'):
    """a hipped roof on any four corners (x, z), its ridge from r0 to r1"""
    c = [np.array([a, y, b]) for a, b in c]; a, b = np.array([r0[0], y + h, r0[1]]), np.array([r1[0], y + h, r1[1]]); up = (a + b) / 2 + [0, 40, 0]
    for q in ([c[0], c[1], b, a], [c[1], c[2], b], [c[2], c[3], a, b], [c[3], c[0], a]): skin(k, q, None, up, mat)
    skin(k, c, None, up - [0, 90, 0], under, lm=0)
    if fin:
        for p in (a, b):
            with k.at(*p): k.lathe([(.07, -.05), (.05, .05), (.11, .16), (.05, .27), (.035, .3), (.06, .36), (1e-3, .62)], 'mt#6a2a24', 8)
def rail(k, a, b, y, h=1., n=None, mat='pl#d8d8d2', bars=4, r=.018):
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); n = n or max(1, int(round(L / 1.4)))
    for i in range(n + 1): p = a + (b - a) * i / n; k.cyl(tuple(p), tuple(p + [0, h, 0]), r * 1.15, mat, n=6)
    for j in range(bars): y_ = h * (j + 1) / bars; k.cyl(tuple(a + [0, y_, 0]), tuple(b + [0, y_, 0]), r, mat, n=6)
def balus(k, a, b, y, h=.75, mat='mt#d9d2c2', step=.24, th=.16):
    """a row of turned stone balusters under a rail"""
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); d = (b - a) / L; ry = -np.degrees(np.arctan2(d[2], d[0]))
    with k.at(*a, ry=ry):
        k.box(0, 0, -th / 2, L, .08, th / 2, mat, lm=0); k.box(0, h - .1, -th / 2 - .02, L, h, th / 2 + .02, mat, lm=0)
        for i in range(int(L / step)):
            with k.at((i + .5) * L / int(L / step), .08, 0): k.lathe([(.05, 0), (.05, .04), (.028, .1), (.06, (h - .18) * .45), (.03, (h - .18) * .85), (.05, h - .18)], mat, 7)
# ───────────────────────────────────────────────────────────── the street
def house41(k):
    """cream tiles, five panes a floor; behind a steel rail two floors set back, the upper one all glass under a sheet roof"""
    W_ = 'stucco#e8c795'; za, zb = -5.87, -1.98; x = lambda d, z=-2.: X0(z, d)
    fq(k, 't41', za, -8.75, zb, 1.35); fp(k, 'a41l', za, -12.6, zb, -8.7); k.box(x(-.16, -4), -9.55, za + .1, x(.02, -4), -8.68, zb - .06, 'mt#c4cce0', r=.02, lm=10); k.box(x(-.165, -4), -9.5, za + .14, x(-.15, -4), -8.73, za + .9, 'mt#c4482e', lm=0)
    [k.box(x(-.17, -4), -9.28 + (i % 2) * .05, za + 1.15 + i * .42, x(-.155, -4), -8.95 + (i % 2) * .05, za + 1.45 + i * .42, 'mt#' + c, lm=0) for i, c in enumerate(('c9b06a', 'c97a5a', 'b84a4a', 'a84a7a', '4a7ac0', '6aa84a'))]
    block(k, x(.02, -4), za, x(15, -4), zb, G0, 1.35, W_, faces='NSE', lm=3)
    for z, y in ((-2.44, -.74), (-2.42, -3.62)):                                         # the machines on its front stand out with their own picture
        p = shift(z, y, 0); skin(k, [(x(-.36, z), p[1] - .30, z - .38), (x(-.36, z), p[1] - .30, z + .38), (x(-.36, z), p[1] + .29, z + .38), (x(-.36, z), p[1] + .29, z - .38)], [((R10['at']['t41'][0] + (q + 5.9) / 4 * R10['at']['t41'][2]) / R10['size'][0], 1 - (R10['at']['t41'][1] + (1.35 - v) * 125) / R10['size'][1]) for q, v in ((-2.82, -1.05), (-2.06, -1.05), (-2.06, -.46), (-2.82, -.46))], (0, y, z), 'row10', lm=6); k.box(x(-.36, z), p[1] - .30, z - .38, x(0, z), p[1] + .29, z + .38, 'pl#c9c8c0', skip='x', lm=4)
    fq(k, 't41u', -5.2, 1.31, -1.72, 2.42, .10, lm=8); k.box(x(.08, -4), 2.36, -5.25, x(.14, -4), 2.42, -1.95, 'chrome', lm=0)
    fq(k, 't41u', -5.2, 2.34, -1.72, 4.5, 1.1, lm=8); fq(k, 't41u', -4.86, 4.45, -1.86, 5.42, 1.1, lm=8); z1 = shift(-1.72, 3, 1.1)[2]; z0 = shift(-5.2, 3, 1.1)[2]
    block(k, x(1.13, -4), z0, x(15, -4), z1, 1.35, 4.62, W_, faces='NSE', lm=3); g = lambda d0, d1, y0, y1, z, m: k.box(x(d0, z), y0, z - .03, x(d1, z), y1, z + .03, m, lm=6)
    g(1.13, 3.1, 4.62, 5.5, z1 - .05, 'gl#4d5c62'); [g(d - .03, d + .04, 4.62, 5.52, z1 - .02, 'pl#d9dbd9') for d in (1.16, 2.1, 3.1)]; g(1.13, 3.1, 5.03, 5.09, z1 - .02, 'pl#d9dbd9'); g(3.1, 15, 4.62, 4.95, z1 - .06, W_)
    for d0, d1 in ((3.1, 3.75), (6.1, 6.5), (8.6, 15)): g(d0, d1, 4.95, 5.75, z1 - .06, W_)
    for d0, d1 in ((3.75, 6.1), (6.5, 8.6)): [g(d0, d1, y, y + .035, z1 - .06, 'mt#1d2022') for y in (5.08, 5.25, 5.42, 5.6)]; [g(d, d + .03, 4.95, 5.66, z1 - .06, 'mt#1d2022') for d in np.linspace(d0, d1 - .03, 5)]
    k.box(x(3.1, -4), 4.62, z0 + .1, x(3.2, -4), 5.6, z1 - .1, W_, lm=3); k.box(x(-.25, -4), 5.62, z0 - .55, x(3.4, -4), 5.70, z1 + .28, 'tin#8d9492', lm=5); k.box(x(-.27, -4), 5.56, z0 - .57, x(-.23, -4), 5.76, z1 + .30, 'pl#d5d9da', lm=4); k.box(x(-.25, -4), 5.56, z1 + .26, x(3.4, -4), 5.76, z1 + .30, 'pl#d5d9da', lm=4)
    k.tube([(x(-.2, za), 5.6, z0 - .45), (x(.3, za), 4.2, z0 - .1), (x(.35, za), 1.4, z0 - .05)], .035, 'mt#5a5f60', n=5)
def house43(k):
    """cream and yellow, a wide window behind curled bars; on its roof a porch of round columns under a green gable, plants and washing behind the balusters"""
    W_ = 'stucco#d8ccaa'; x = lambda d, z=0.: X0(z, d); S = lambda z, y, d: shift(z, y, d)
    fq(k, 't43', -1.95, -9.9, 2.06, -3.42); fq(k, 't43', -1.5, -8.95, 1.82, -6.42, -.10); k.box(x(-.1), -8.98, S(-1.5, -8.9, -.1)[2], x(.0), -8.95, S(1.82, -8.9, -.1)[2], 'mt#b8ab8a', lm=0)
    p = [S(z, y, d) for z, y, d in ((-1.66, -4.42, -.55), (1.90, -4.42, -.55), (1.82, -3.9, .0), (-1.54, -3.9, .0))]; e_, a_, z_ = R10['ext']['t43'], R10['at']['t43'], R10['size']; skin(k, p, [((a_[0] + (z - e_[0]) / 4.2 * a_[2]) / z_[0], 1 - (a_[1] + (e_[3] - y) / (e_[3] - e_[1]) * a_[3]) / z_[1]) for z, y in ((-1.58, -4.39), (1.82, -4.42), (1.80, -3.93), (-1.50, -3.93))], C_STR, 'row10', lm=8); skin(k, [np.array(q) - [0, .02, 0] for q in p], None, (20, -40, 0), 'mt#5a3a34', lm=0)
    fq(k, 't43r', -1.97, -3.44, 2.06, -2.46, -.03); k.box(x(-.09), -2.47, -2.0, x(.17), -2.37, 2.1, 'mt#a8987a', lm=6); block(k, x(.03), -1.95, x(15), 2.08, G0, -3.45, W_, roof='concrete#a8a49a', faces='NSE', lm=3); k.box(x(.0), -3.45, -1.97, x(.16), -2.46, 2.08, W_, skip='xy', lm=3)
    # the porch: its gable, columns, the back wall with two doors
    fq(k, 't43p', 0, 0, 0, 0, .3, poly=[(-1.76, -.80), (1.76, -.80), (1.76, -.55), (.02, .42), (-1.76, -.55)], lm=12); yl = S(0, -.80, .3)[1]; k.box(x(.3), yl - .05, S(-1.76, 0, .3)[2], x(.55), yl + .02, S(1.76, 0, .3)[2], 'mt#c4b896', lm=6); ze = S(-1.76, 0, .3)[2], S(1.76, 0, .3)[2]
    for z in (-.89, 1.09):
        q = S(z, -1.5, .42)[2]
        with k.at(x(.44, q), -3.45, q): k.lathe([(.14, 0), (.14, .09), (.115, .12), (.115, .5), (.105, 2.44), (.13, 2.48), (.15, 2.53), (.17, 2.56), (.17, yl + 3.4)], 'mt#cfc5ab', 14, lm=20)
    for z in (-1.52, 1.72): q = S(z, -1.5, .42)[2]; k.box(x(.34), -3.45, q - .08, x(.52), yl - .04, q + .08, 'mt#cfc5ab', lm=14)
    bw = 'stucco#a99f88'; block(k, x(3.0), -1.85, x(15), 2.05, -3.45, -.15, bw, faces='NSEW', lm=5); D3 = 2.98
    for z0, z1, y1, c in ((-.16, .46, -1.07, '2b2a28'), (.72, 1.456, -1.05, '3a2420')): a, b = S(z0, y1, D3), S(z1, y1, D3); k.box(x(2.94, a[2]), -3.45, a[2], x(3.02, a[2]), a[1], b[2], 'gl#' + c, lm=6); k.box(x(2.92, a[2]), -3.45, a[2] - .07, x(2.99, a[2]), a[1] + .07, a[2], 'mt#5a4a3c', lm=0); k.box(x(2.92, a[2]), a[1], a[2] - .07, x(2.99, a[2]), a[1] + .07, b[2] + .07, 'mt#5a4a3c', lm=0)
    a, b = S(-.76, -1.156, D3), S(-.48, -.93, D3); k.box(x(2.95, 0), a[1], a[2], x(3.02, 0), b[1], b[2], 'gl#24272a', lm=0)
    # the roof, its green edge, finials, the turning vent
    r0, r1, ry, ey = -.06, 7.4, S(0, .62, .1)[1], S(0, -.57, .1)[1]; zl, zr, zm = S(-1.9, 0, .1)[2], S(1.86, 0, .1)[2], S(.02, 0, .1)[2]
    for ze_ in (zl, zr): skin(k, [(x(r0, ze_), ey, ze_), (x(r1, ze_), ey, ze_), (x(r1, zm), ry, zm), (x(r0, zm), ry, zm)], None, (30, 40, 0), 'tin#5f8468', lm=6); skin(k, [(x(r0, ze_), ey - .04, ze_), (x(r1, ze_), ey - .04, ze_), (x(r1, zm), ry - .04, zm), (x(r0, zm), ry - .04, zm)], None, (30, -60, 0), 'mt#6a6458', lm=2); skin(k, [(x(r0 - .02, ze_), ey - .13, ze_), (x(r0 - .02, zm), ry - .13, zm), (x(r0 - .02, zm), ry + .02, zm), (x(r0 - .02, ze_), ey + .02, ze_)], None, C_STR, 'mt#4a7a55', lm=8); skin(k, [(x(r0 + .02, ze_), ey - .28, ze_), (x(r0 + .02, zm), ry - .28, zm), (x(r0 + .02, zm), ry - .12, zm), (x(r0 + .02, ze_), ey - .12, ze_)], None, C_STR, 'mt#8a8272', lm=8)
    skin(k, [(x(7.38, zl), ey, zl), (x(7.38, zr), ey, zr), (x(7.38, zm), ry, zm)], None, (60, 0, 0), bw); k.tube([(x(0, zm), ry + .02, zm), (x(r1, zm), ry + .02, zm)], .05, 'mt#3f7a58', n=6)
    for d in (.05, 3.6):
        with k.at(x(d, zm), ry, zm): k.lathe([(.05, 0), (.09, .06), (.05, .14), (.075, .2), (.03, .3), (.05, .36), (.012, .45), (1e-3, .72)], 'mt#2a3a30', 8)
    v = S(1.07, .13, 3.4)
    with k.at(x(3.4, v[2]), v[1] - .3, v[2]): k.lathe([(.36, 0), (.36, .35), (.2, .62), (.2, .74)], 'tin#c9cdcc', 14); k.ball(0, .98, 0, .27, 'steelm', 16, 9)
    # what lives there: a tree in a tub, a dracaena, shirts on a line, a white machine
    q = S(-.05, -1.9, .55)[2]; bush(k, x(.35), q - .62, x(.95), q + .62, -2.95, 1.25, 230, 'broad', .62, 31); q = S(1.22, -1.8, .7)[2]; k.cyl((x(.6), -3.45, q), (x(.6), -1.95, q), .025, 'mt#6a5a40', n=5); bush(k, x(.42), q - .2, x(.78), q + .2, -2.25, .95, 70, 'broad', .55, 32)
    k.cyl((x(1.3), -1.52, -1.4), (x(1.3), -1.52, 1.5), .012, 'mt#4a4a48', n=4)
    for i, (z, c, w, h) in enumerate(((-.62, 'd9b8c8', .3, .62), (-.38, '8a9ab0', .24, .5), (.42, 'e8e6e0', .3, .55), (.66, 'e0c4c8', .28, .66), (.86, 'cfd6dc', .22, .5))): k.sheet(lambda u, t: np.array([x(1.3) + .03 * np.sin(u * 9 + i), -1.55 - h * (1 - t), z + (u - .5) * w * (1 + .2 * (1 - t))]), 5, 3, 'cl#' + c, two=True, lm=0)
    q = S(1.5, -2.4, .5)[2]; k.box(x(.4), -3.45, q - .14, x(.7), -2.62, q + .14, 'pl#dcdcd6', r=.01, lm=4)
def house45(k):
    """white, brown doors, plants on every balcony; over its terrace a red hipped roof on thin posts"""
    W_ = 'stucco#dcdcd8'; x = lambda d, z=4.: X0(z, d); S = lambda z, y, d: shift(z, y, d); za, zb = 2.12, 6.03
    fp(k, 'a45l', 2.12, -9.73, 6.03, -8.6, .1); fq(k, 't45v', 2.12, -8.85, 6.03, -7.0, .9); fq(k, 't45w', 2.12, -6.02, 6.03, -4.05, .9)
    fq(k, 't45b', 2.12, -6.95, 6.0, -5.98, -.1, lm=12); y0, y1 = S(4, -6.95, -.1)[1], S(4, -5.98, -.1)[1]; a, b = S(2.12, -6.5, -.1)[2], S(6.0, -6.5, -.1)[2]; k.box(x(-.1), y1 - .06, a, x(.04), y1 + .0, b, 'mt#d8d8d4', lm=4); k.box(x(-.1), y0, a, x(1.), y0 + .14, b, W_, skip='x', lm=4); k.box(x(-.1), y0, b - .1, x(.95), y1, b, W_, skip='xy', lm=4)
    block(k, x(.95), 2.1, x(14), 6.05, G0, -3.55, W_, roof='concrete#8a8a86', faces='NSE', lm=3); k.box(x(1.02), G0, 2.1, x(1.05), -3.5, 6.05, W_, lm=5)
    fq(k, 't45r', 2.42, -3.9, 6.12, -3.36, -.35, lm=12); a, b, yf = S(2.42, -3.6, -.35)[2], S(6.12, -3.6, -.35)[2], S(4, -3.9, -.35)[1]; k.box(x(-.35), yf, a, x(1.), yf + .1, b, W_, skip='x', lm=4); k.box(x(-.35), yf, b - .06, x(.4), -3.4, b, W_, skip='xy', lm=2)
    # the terrace: a kerb, white balusters, the grey wall along its south side, a room at the back
    ta, tb = S(2.42, -3, .0)[2], S(5.82, -3, .0)[2]; k.box(x(.0), -3.55, ta, x(.14), -3.22, tb, 'concrete#a5a29c', lm=8); k.box(x(-.02), -2.79, ta, x(.16), -2.70, tb, 'mt#d6d6d2', lm=8); k.box(x(-.02), -3.5, tb - .12, x(.16), -2.70, tb, 'mt#d6d6d2', lm=6); k.box(x(-.02), -3.5, ta, x(.16), -2.70, ta + .08, 'mt#d6d6d2', lm=6)
    for z in np.linspace(ta + .2, tb - .24, 20):
        with k.at(x(.07, z), -3.22, z): k.lathe([(.05, 0), (.035, .05), (.05, .2), (.028, .34), (.045, .43)], 'mt#cfcfca', 6)
    zs = tb + .02; skin(k, [(x(.1, zs), -3.55, zs), (x(8.4, zs), -3.55, zs), (x(8.4, zs), -2.3, zs), (x(.1, zs), -2.72, zs)], None, (30, 0, -20), 'concrete#77746e', lm=8); k.box(x(.1), -2.74, zs - .02, x(8.4), -2.68, zs + .12, 'concrete#9a978f', lm=2); skin(k, [(x(.1, zs), G0, zs + .1), (x(8.4, zs), G0, zs + .1), (x(8.4, zs), -2.3, zs + .1), (x(.1, zs), -2.72, zs + .1)], None, (30, 0, 60), W_, lm=3)
    r = S(2.5, -2, 1.6)[2], S(3.29, -2, 1.6)[2]; block(k, x(1.6), 2.14, x(5.6), r[1], -3.55, -1.15, 'stucco#b8b6b0', faces='SEW', lm=6); w0, w1 = S(2.6, -1.78, 1.58), S(2.98, -1.52, 1.58); k.box(x(1.56), w0[1], w0[2], x(1.62), w1[1], w1[2], 'gl#1d1f21', lm=0)
    block(k, x(6.6), 2.14, x(8.4), zs, -3.55, -1.2, 'stucco#9c988f', faces='SEW', lm=5); [k.box(x(5.7 + i * .25), -3.55, r[1] + .4 + i * .5, x(6.4), -2.6 + .2 * (i % 2), r[1] + .8 + i * .5, 'cl#' + c, r=.05, lm=0) for i, c in enumerate(('3a5a8a', '4a4a48', '2f6a5a'))]
    e = -.25, 9.4; ye = S(4, -1.15, -.25)[1]; z0, z1 = S(2.40, -1.1, -.25)[2], S(6.08, -1.1, -.25)[2]; f, g = S(4.07, -.32, 2.4), S(3.32, -.08, 7.0); yr = (f[1] + g[1]) / 2; zm = (f[2] + g[2]) / 2
    hip(k, [(x(e[0]), z0), (x(e[1]), z0), (x(e[1]), z1), (x(e[0]), z1)], ye, yr - ye, (x(2.4), zm), (x(7.0), zm), 'tin#a83a34'); k.box(x(e[0] - .03), ye - .07, z0, x(e[0] + .02), ye + .03, z1, 'mt#8a2a26', lm=6); k.box(x(e[0]), ye - .07, z1 - .03, x(e[1]), ye + .03, z1 + .03, 'mt#8a2a26', lm=2)
    [k.cyl((x(d, z), -3.55, z), (x(d, z), ye, z), .035, 'mt#5a2420', n=6) for d, z in ((.07, ta + .1), (.07, tb - .06), (2.6, zs - .06), (5., zs - .06), (7.6, zs - .06), (7.6, ta + .1))]
    hang(k, (X0(2.4, -.4), 2.4), (X0(6, -.4), 5.9), -11.3, -8.7, 150, (-1, 0), 'broad', .75, 5); bush(k, X0(4, -.02), 2.3, X0(4, .5), 5.9, -6.05, .55, 46, 'broad', .5, 7); bush(k, X0(4, -.6), 2.4, X0(4, .6), 6., -9.3, 1.1, 90, 'broad', .8, 8)
def street(k):
    G0 = GS
    zz = (-42, 40); a = lambda z, d: (X0(z, d), G0, z)
    with k.light(4):
        for z0 in np.arange(-60, 72, 12.): z1 = z0 + 12; skin(k, [(X0(z0, -.95), G0 + .12, z0), (X0(z1, -.95), G0 + .12, z1), (X0(z1, .6), G0 + .12, z1), (X0(z0, .6), G0 + .12, z0)], None, (0, 50, 0), 'pave'); skin(k, [(X0(z0, -.95), G0, z0), (X0(z1, -.95), G0, z1), (X0(z1, -.95), G0 + .12, z1), (X0(z0, -.95), G0 + .12, z0)], None, (0, G0, 0), 'concrete', lm=2)
    # 37: light blue, creepers from its roof terrace
    fp(k, 'a37', -15.15, -9.0, -11.35, 2.1)
    k.box(X0(-13, -.5), 1.95, -15.3, X0(-13, 4), 2.12, -11.3, 'mt#9a4a3c', lm=2); hang(k, (X0(-15, -.1), -15.0), (X0(-12, -.1), -11.8), -5.2, .8, 170, (-1, 0), 'fine', .7, 3)
    block(k, X0(-13, .02), -15.2, X0(-13, 14), -11.3, G0, -.4, col('a37', .02, .40, .10, .55), faces='NSE'); block(k, X0(-13, 3.5), -15.2, X0(-13, 14), -11.3, -.4, 2.0, col('a37', .02, .40, .10, .55), faces='NSEW')
    # 39: yellow
    fp(k, 'a39u', -11.2, -7.15, -5.93, 2.45); fp(k, 'a39l', -11.2, -9.75, -5.93, -7.15)
    block(k, X0(-8.5, .02), -11.25, X0(-8.5, 16), -5.9, G0, 2.45, col('a39u', .42, .60, .85, .72), faces='NSE', par=0); 
    with k.at(X0(-9, 2.2), 2.45, -9.2, ry=80): tank(k)
    with k.at(X0(-7, 3.2), 2.45, -7.4): k.box(-1.6, 0, -1.4, 1.6, 1.5, 1.2, 'stucco#a5543c', lm=2)
    house41(k); house43(k); house45(k)
    # 47: the old low one: a stained parapet, a blue awning; on its flat roof a hut of boards under grey sheets, weeds
    TY = -6.45; W7 = 'stucco#a39d93'; fq(k, 't47', 6.12, -9.15, 9.72, -5.95, 1.1); k.box(X0(8, 1.16), GS, 6.05, X0(8, 1.3), TY + .02, 9.74, W7, lm=4); block(k, X0(8, 1.2), 6.05, X0(8, 15), 9.74, G0, TY - .12, W7, roof='concrete#6d6860', faces='NSE', lm=3)
    skin(k, [shift(z, y, 1.15) for z, y in ((6.05, -12.6), (9.7, -12.6), (9.7, -9.0), (6.05, -9.0))], None, C_STR, 'stucco#cfccc2', lm=4); p = [(X0(6, 1.1), -9.35, 6.1), (X0(9.6, 1.1), -9.35, 9.6), (X0(9.6, -1.1), -10.75, 9.6), (X0(6, -1.1), -10.75, 6.1)]; skin(k, p, None, (11, 5, 8), 'tin#5a8fd2', lm=8); skin(k, [np.array(q) - [0, .02, 0] for q in p], None, (20, -30, 8), 'tin#5a8fd2', lm=0); k.quad((X0(6, -1.1), -10.95, 6.1), (X0(9.6, -1.1), -10.95, 9.6), (X0(9.6, -1.1), -10.75, 9.6), (X0(6, -1.1), -10.75, 6.1), 'stripes#5a8fd2', lm=4, two=True)
    e_, a_, z_ = R10['ext']['t47h'], R10['at']['t47h'], R10['size']; skin(k, [(X0(z, 3.6), y, z) for z, y in ((6.9, TY - .1), (9.7, TY - .1), (9.7, -4.2), (6.9, -4.2))], [((a_[0] + u * a_[2]) / z_[0], 1 - (a_[1] + v * a_[3]) / z_[1]) for u, v in ((.03, .97), (.97, .97), (.97, .05), (.03, .05))], C_STR, 'row10', lm=8); block(k, X0(8, 3.63), 6.9, X0(8, 15), 9.7, TY - .1, -3.9, 'stucco#a48f62', faces='NSE', lm=3)
    skin(k, [(X0(8, 3.2), -4.22, 6.35), (X0(8, 3.2), -4.22, 9.72), (X0(8, 9), -3.2, 9.72), (X0(8, 9), -3.2, 6.35)], None, (11, 40, 8), 'tin#8f867e', lm=6); skin(k, [(X0(8, 3.2), -4.25, 6.35), (X0(8, 3.2), -4.25, 9.72), (X0(8, 9), -3.23, 9.72), (X0(8, 9), -3.23, 6.35)], None, (11, -60, 8), 'mt#4a443e', lm=2)
    tree(k, X0(9.6, 2.0), 9.25, TY - .1, 3.6, 1.7, 230, 'broad', .85, 21, .07, bare=.3); bush(k, X0(8, 1.5), 7.6, X0(8, 2.3), 8.6, TY - .1, .28, 26, 'broad', .3, 33); k.cyl((X0(9.7, .9), -12.4, 9.72), (X0(9.7, 1.0), TY + .1, 9.72), .05, 'pl#b9bdbd', n=7)
    k.box(X0(9.7, .05), GS, 9.68, X0(9.7, 1.1), -3.4, 9.8, 'stucco#dcb468', lm=4)
    # 49: the yellow corner house, a caged top storey under a red roof
    Y9 = 'stucco#dcb468'; fp(k, 'a49l', 9.75, -9.7, 14.25, -7.9, mat='quarter#f2d49a'); fq(k, 't49', 9.75, -7.95, 14.05, -3.45); fq(k, 't49', 11.35, -6.95, 14.95, -5.45, -.85, Y9); fp(k, 'a49l', 10.9, -9.3, 12.7, -8.2, -.5, Y9, mat='quarter#f2d49a'); fq(k, 't49', 9.78, -3.98, 14.85, -2.95, -.6, Y9); fq(k, 't49', 9.78, -3.0, 14.75, -1.3, -.55); 
    block(k, X0(12, .03), 9.72, X0(12, 14), 14.3, G0, -3.4, Y9, faces='NSE', lm=3); block(k, X0(12, 3.2), 9.75, X0(12, 14), 14.4, -3.4, -1.42, 'stucco#8f8a80', faces='NSEW', lm=3); k.box(X0(12, 3.7), -2.35, 9.70, X0(12, 5.6), -1.6, 9.75, 'mt#7a6a4e', lm=0); [k.box(X0(12, 3.7), y, 9.68, X0(12, 5.6), y + .03, 9.70, 'mt#a5936a', lm=0) for y in np.arange(-2.3, -1.6, .13)]; gable(k, X0(12, -.6), 9.7, X0(12, 12), 15.0, -1.3, 1.25, 'tin#a94038', 'x', .35); [k.tube([(X0(12, -.62), a, b), (X0(12, -.62), c, d_)], .05, 'mt#b5492e', n=6) for a, b, c, d_ in ((-1.32, 9.75, -1.32, 14.95), (-1.32, 12.35, -.12, 12.35), (-1.32, 9.75, -.1, 12.35), (-1.32, 14.95, -.1, 12.35), (-1.32, 12.35, -.72, 11.05), (-1.32, 12.35, -.72, 13.65))]; skin(k, [(X0(12, -.5), -3.4, 9.95), (X0(12, 3.2), -3.4, 9.95), (X0(12, 3.2), -1.3, 9.95), (X0(12, -.5), -1.3, 9.95)], None, (28, 0, 0), 'railnet', lm=4); skin(k, [(X0(12, -.5), -3.4, 14.8), (X0(12, 3.2), -3.4, 14.8), (X0(12, 3.2), -1.3, 14.8), (X0(12, -.5), -1.3, 14.8)], None, (28, 0, 30), 'railnet', lm=4); tree(k, X0(13, -.8), 13.4, G0 + .1, 4.4, 1.2, 130, 'broad', .8, 23, .06, bare=.55)
def louvre(k, x, z0, y0, z1, y1, m='pl#dfe3e6'):
    """a white window of shutters on a wall that looks west"""
    k.box(x - .04, y0, z0, x + .02, y1, z1, m, lm=6); n = max(2, int(round((z1 - z0) / .38)))
    for i in range(n): a = z0 + (z1 - z0) * i / n + .04; b = z0 + (z1 - z0) * (i + 1) / n - .04; k.box(x - .05, y0 + .06, a, x - .035, y1 - .06, b, 'pl#c6ccd0', lm=2)
def tall(k):
    """what rises behind the row, and up and down the street"""
    G0 = GS
    W8 = 'stucco#a59a8a'; block(k, 36.2, 8.9, 53, 13.6, G0, 8.6, W8, faces='NSW', lm=2.5); k.box(37.2, 8.6, 9.7, 41.4, 10.9, 12.3, 'stucco#b3a387', lm=2.5); k.box(36.9, 10.9, 9.5, 42, 11.05, 12.9, 'concrete#8d877c', lm=0)
    for x, z, h in ((36.3, 9.0, 1.3), (36.3, 13.3, 2.3), (36.3, 12.6, 1.4), (44, 9.0, 1.5), (47, 9.0, 1.9), (52.6, 9.0, 1.7), (44, 13.3, 1.5)): k.box(x, 8.6, z, x + .26, 8.6 + h, z + .26, 'mt#8f8779', lm=0); [k.cyl((x + a, 8.6 + h, z + b), (x + a, 9.3 + h, z + b), .012, 'mt#5a4a40', n=3) for a, b in ((.05, .05), (.21, .05), (.05, .21), (.21, .21))]
    block(k, 41, 1.6, 52, 6.4, G0, 2.2, 'stucco#aaa79e', faces='NSW', lm=3); gable(k, 41.3, 1.75, 45.4, 6.15, 3.75, 1.45, 'tin#a83a34', 'x', .12, wall='tin#94342f'); [k.box(x, 2.2, z, x + .07, 3.8, z + .07, 'mt#7a2f28', lm=0) for x in (41.35, 45.2) for z in (1.85, 5.95)]; louvre(k, 40.98, 3.25, -.5, 4.75, 1.05); k.box(40.86, 1.14, 3.05, 41, 1.26, 4.95, 'stucco#8f8c84', lm=0)
    with k.at(42.6, 2.2, 3.2, ry=20): tank(k)
    with k.at(43.0, 2.75, 5.0, rz=90): k.lathe([(1e-3, -.55), (.42, -.5), (.46, -.4), (.46, .4), (.42, .5), (1e-3, .55)], 'pl#1b1c1e', 16)
    # further off: a pale house with a green sheet roof on posts, two masts, an ochre tower of six floors
    block(k, 44.6, 11.6, 54, 21, G0, 2.0, 'stucco#d3c7a6', faces='NSW', lm=2); hip(k, [(43.6, 11.0), (55, 11.0), (55, 21.6), (43.6, 21.6)][1:] + [(43.6, 11.0)], 3.05, .8, (49.3, 14.5), (49.3, 18.2), 'tin#3f6a58'); [k.box(x, 2.0, z, x + .08, 3.06, z + .08, 'mt#5a5f58', lm=0) for x in (44.8, 49, 53.8) for z in (11.8, 14.8, 17.8, 20.7)]
    for q in ((44.55, 12.6, -.2), (44.55, 16.4, -.2)): louvre(k, q[0], q[1], q[2], q[1] + 1.3, q[2] + 1.4, 'pl#d5dbe0')
    rng = np.random.default_rng(5); T_ = (59.5, 37.6, 65, 43.2); dress(k, *T_, G0, 3.4, rng, 1.5, 'NW'); block(k, 60.2, 38.4, 64.3, 42.5, 3.4, 5.6, 'stucco#dcb96e', faces='NSW', lm=1.5); [k.box(60.12, 3.9, z, 60.2, 5.0, z + .6, 'gl#4a4438', lm=0) for z in (38.9, 40.2, 41.5)]; block(k, 59.4, 37.5, 59.45, 43.3, G0, 3.4, 'stucco#dcb96e', faces='W', lm=1.5); [k.box(59.3, y, z, 59.4, y + 1.2, z + .8, 'gl#4a4a44', lm=0) for y in (-5.6, -3.2, -.8, 1.6) for z in (38.2, 40.1, 42.0)]
    for x, z, y0, y1, c in ((61.5, 40.4, 5.6, 9.6, '6f7378'), (62.6, 41.6, 5.6, 8.6, '6f7378'), (64, 29.6, 1.5, 9.8, '7a7d80')):
        for a, b in ((-.12, 0), (.12, 0), (0, .2)): k.cyl((x + a, y0, z + b), (x + a * .6, y1, z + b * .6), .022, 'mt#' + c, n=3)
        [k.box(x - .12, y, z - .02, x + .12, y + .02, z + .18, 'mt#' + c, lm=0) for y in np.arange(y0 + .4, y1, .55)]; [k.box(x + .16 * np.cos(q) - .05, y1 - 1.3, z + .16 * np.sin(q) - .05, x + .16 * np.cos(q) + .05, y1 - .2, z + .16 * np.sin(q) + .05, 'pl#d5d8da', lm=0) for q in (0, 2.1, 4.2)]
    block(k, 58.5, 26.5, 70, 33.5, G0, 1.5, 'stucco#cfc4ae', faces='NW', lm=1.5)
    # north of 37
    N = [(-21.2, -15.35, -1.6, '#d9c8b0'), (-27., -21.3, 1.5, '#efebe0'), (-33.5, -27.2, -.9, '#d9cfc0'), (-41, -33.7, 6.6, '#eef1f2'), (-48.5, -41.2, 1.2, '#c9a76a'), (-57, -48.7, 3.8, '#cfcac0')]
    for z0, z1, h, c in N: block(k, X0(z1, .06), z0, X0(0, 13), z1, G0, h, 'stucco' + c, faces='NSW')
    for z1, y, x0, n, w, c in ((-21.3, -.9, 29.5, 3, 1.1, '#39444a'), (-21.3, .4, 27.2, 1, 1.5, '#4a5a60'), (-33.7, 3.9, 27.2, 2, 1.5, '#6fa3b8'), (-33.7, 1.4, 27.2, 2, 1.5, '#6fa3b8'), (-33.7, -1.3, 27.2, 2, 1.5, '#6fa3b8'), (-41.2, -.6, 27.6, 3, 1.2, '#39444a'), (-27.2, -2.6, 28.5, 2, 1.2, '#39444a')):
        for i in range(n): x = x0 + i * (w + 1.3); k.box(x, y, z1, x + w, y + 1.25, z1 + .03, 'gl' + c, lm=0); [k.box(q, y - .04, z1, q + .05, y + 1.29, z1 + .06, 'pl#e2e4e3', lm=0) for q in (x - .03, x + w / 2, x + w)]; k.box(x - .15, y + 1.35, z1, x + w + .15, y + 1.42, z1 + .4, 'stucco#d5d0c4', lm=0)
    k.box(26.5, 3.2, -27.2, 34, 3.32, -21, 'tin#6f8a78', lm=2); [k.box(x, 1.5, z, x + .07, 3.2, z + .07, 'pl#d5d8d6', lm=0) for x in (26.8, 30, 33.6) for z in (-26.9, -21.4)]; k.box(26.6, 1.5, -27, 26.7, 2.3, -21.3, 'pl#dfe2e0', lm=0)
    k.box(26.2, 8.0, -41, 33, 8.15, -33.6, 'tin#5f8a7a', lm=2); hip(k, [(26.8, -40), (32, -40), (32, -34.6), (26.8, -34.6)], 9.4, 1.5, (28.6, -37.3), (30.2, -37.3), 'tin#2f5fae'); [k.box(x, 6.6, z, x + .1, 9.4, z + .1, 'pl#d5d8d6', lm=0) for x in (26.9, 31.8) for z in (-39.8, -34.8)]
    fp(k, 'b1', -26.95, -6.9, -21.35, 1.45, -.02); fp(k, 'b2', -21.2, -8.0, -15.4, -.95, -.02); fp(k, 'b3', -37.2, 1.0, -27.4, 6.5, -.02); fp(k, 'b3', -33.4, 1.0, -27.4, 6.5, -.03)
    block(k, 31, -27, 41, -17.5, 1.5, 6.0, 'stucco#a59684', faces='NSW'); block(k, 30.4, -20.8, 44, -15.4, G0, 2.2, 'stucco#d9d9d6', faces='NSW')
    for z0, z1, y in ((-20.9, -15.7, -1.6),): skin(k, [(X0(-18, -.6), y - .1, z0), (X0(-18, -.6), y - .1, z1), (X0(-18, 3), y + .7, z1), (X0(-18, 3), y + .7, z0)], None, (0, 30, -18), 'tin#943b3c', lm=3)
    for z0, n, y0, st in ((-39.6, 4, -10.6, 2.8), (-47, 4, -11, 3.), (-32.6, 3, -11, 2.9)):
        for i in range(n):
            w = 3.4 if z0 != -39.6 else 3.6; zc = z0 + .5; x = X0(zc) - .03; y = y0 + i * st; skin(k, [(x, y, zc), (x + .04 * w, y, zc + w), (x + .04 * w, y + 1.35, zc + w), (x, y + 1.35, zc)], None, (0, y, zc), 'gl#39444a' if z0 != -39.6 else 'gl#4a86a8', lm=2)
            for j in range(5): k.box(x - .05, y - .03, zc + j * (w - .06) / 4, x + .02, y + 1.38, zc + j * (w - .06) / 4 + .06, 'pl#d9dad8', lm=0)
    with k.at(28.2, 6.0, -23, ry=30): tank(k)
# ───────────────────────────────────────────────────────────── the south
def patch(k, n, uv=None, lm=6, off=.0, see=None, mat='quarter'):
    """a wall's picture laid where it was read; uv: only this polygon of it (across, down)"""
    p = Q['poly'][n]; X, U, N = np.array(p['X']), np.array(p['uv']) * [1, -1] + [0, 1], np.array(p['n']); A = np.c_[U, np.ones(len(U))]; W = np.linalg.lstsq(A, X, rcond=None)[0]; uv = uv or [tuple(u) for u in U]
    # U keeps v from the top (0) down (1)
    skin(k, [np.array([u, v, 1]) @ W + N * off for u, v in uv], [uvq(n, u, v) for u, v in uv], np.array([.5, .5, 1]) @ W + N * 9, mat, lm)
def lay(k, n, pts, lm=6, off=.0, mat='quarter'):
    """a piece of a picture where it was taken, bounded by these real points (x, y, z)"""
    p = Q['poly'][n]; X, U = np.array(p['X']), np.array(p['uv']) * [1, -1] + [0, 1]; B = np.linalg.lstsq(np.c_[X, np.ones(len(X))], U, rcond=None)[0]; patch(k, n, [tuple(np.r_[q, 1.] @ B) for q in np.array(pts, float)], lm, off, mat=mat)
SWING = 2.3                                                     # the far neighbours were set by the tower on the map; the block's own lines stand 2.3 degrees off that (sfm/yar2.py)
def south(k):
    with k.at(m=MV), k.at(-3.3, 0, -3.4, ry=SWING), k.at(3.3, 0, 3.4), k.tinted('#f4e0d1'): villas(k)
    from lane34 import corner; corner(k)
def villas(k):
    # the villa: a red tile skirt, a terrace with white rails, a low ridged roof of tile-shaped sheets on thin posts over it, a room on the terrace (loggia 173–184 s, stair 84–88 s)
    e, w = np.array([.9945, -.1045]), np.array([.1045, .9945]); nw, ne = np.array([-2.95, 13.2]), np.array([2.04, 12.7]); sw, se = nw + w * 8.6, ne + w * 8.6; top = [ne, nw, sw, se]; mid = sum(top) / 4; yt, yb = -1.05, -2.15; o = .95
    out = [ne + e * o - w * o, nw - e * o - w * o, sw - e * o + w * o, se + e * o + w * o]; tp, bt = [np.array([p[0], yt, p[1]]) for p in top], [np.array([p[0], yb, p[1]]) for p in out]
    for i in range(4): j = (i + 1) % 4; skin(k, [bt[i], bt[j], tp[j], tp[i]], None, (mid[0], 40, mid[1]), 'scales', lm=8); skin(k, [bt[i] - [0, .05, 0], bt[j] - [0, .05, 0], tp[j] - [0, .3, 0], tp[i] - [0, .3, 0]], None, (mid[0], -40, mid[1]), 'stucco#cfc6b8', lm=0); k.tube([tuple(bt[i]), tuple(tp[i])], .07, 'mt#c9bfae', n=6); c = [np.array([p[0], G0, p[1]]) for p in top]; skin(k, [c[i], c[j], c[j] + [0, 11.4, 0], c[i] + [0, 11.4, 0]], None, (c[i] + c[j]) / 2 + ((c[i] + c[j]) / 2 - [mid[0], G0, mid[1]]) * 4, col('V_north', .35, .62, .75, .68), lm=5)
    skin(k, [np.array([p[0], -1.42, p[1]]) for p in top], None, (0, 30, 16), 'pave#8a5f50', lm=6)
    for i in range(4):
        j = (i + 1) % 4; d = nrm(np.append(top[j] - top[i], 0))[:2]; ry = -np.degrees(np.arctan2(d[1], d[0])); L = np.linalg.norm(top[j] - top[i])
        with k.at(top[i][0], 0, top[i][1], ry=ry): k.box(0, -1.45, -.02, L, -1.05, .14, 'stucco#e0d6c4', lm=4)
        if i < 2: rail(k, tuple(top[i] + (mid - top[i]) * .02), tuple(top[j] + (mid - top[j]) * .02), -1.05, .72, 5, 'pl#dedcd4', 4, .02)
    rail(k, tuple(se), tuple(ne), -1.05, .72, 6, 'pl#dedcd4', 4, .02); R0 = nw - e * .6 - w * .55; W, D_ = 6.15, 9.3; cc = [R0, R0 + w * D_, R0 + w * D_ + e * W, R0 + e * W]; r0, r1 = R0 + e * W / 2 + w * .85, R0 + e * W / 2 + w * (D_ - .85)
    hip(k, [tuple(p) for p in cc], 1.15, .87, tuple(r0), tuple(r1), 'tin#8f3d38', True)
    for i in range(4): p0, p1 = cc[i], cc[(i + 1) % 4]; skin(k, [(p0[0], 1.0, p0[1]), (p1[0], 1.0, p1[1]), (p1[0], 1.17, p1[1]), (p0[0], 1.17, p0[1])], None, (np.append((p0 + p1) / 2, 0)[[0, 2, 1]] + [0, 1, 0]) + (np.append((p0 + p1) / 2 - mid, 0)[[0, 2, 1]]) * 3, 'gl#7f3430', lm=4)
    [k.cyl((p[0], -1.45, p[1]), (p[0], 1.12, p[1]), .05, 'pl#d8d6cf', n=8) for p in (ne + w * .1 - e * .1, nw + w * .1 + e * .1, ne + w * 3.0 - e * .1, nw + w * 4.2 + e * .1, ne + w * 6 - e * .1)]
    block(k, -2.35, 16.5, .15, 20.6, -1.45, 1.0, col('V_north', .35, .62, .75, .68, k=1.05), faces='NSEW', lm=4); k.box(.14, -.35, 18.2, .19, .85, 18.9, 'mt#4a3a34', lm=0); k.box(.14, -1.3, 16.95, .19, .7, 17.65, 'mt#3f342f', lm=0); k.box(-3.0, -1.45, 21.2, 2.9, -.35, 21.35, 'stucco#cdbfa6', lm=3)
    lay(k, 'V_north', [(.52, -2.32, 12.85), (-3.0, -2.32, 13.2), (-3.0, -8.7, 13.2), (.52, -8.7, 12.85)], 8, .03); hang(k, (-1.0, 13.05), (-3.0, 13.25), -6.6, -1.6, 540, (0, -1), 'vine', 0.33, 41); hang(k, (-3.1, 13.2), (-2.6, 17.), -4.4, .9, 342, (-1, 0), 'vine', 0.33, 42); bush(k, -3.9, 12.6, -1.6, 14.6, -1.5, 1.2, 270, 'vine', 0.33, 43); hang(k, (-2.3, 16.45), (-.6, 16.45), -1.2, .95, 162, (0, -1), 'vine', 0.26, 44)
    # further: the long white house with its green gable, the cream ones, the pale blue one with green shutters
    p0, p1 = np.array([-5.8, 22.7]), np.array([-1.0, 21.95]); u = (p1 - p0) / np.linalg.norm(p1 - p0); w = np.array([-u[1], u[0]]); W_ = np.linalg.norm(p1 - p0); f = lambda t, d, y: (p0[0] + u[0] * t + w[0] * d, y, p0[1] + u[1] * t + w[1] * d)
    for A, B, o in ((f(0, 0, 0), f(W_, 0, 0), (0, 0, 0)), (f(0, 0, 0), f(0, 17, 0), (-40, 0, 30)), (f(W_, 0, 0), f(W_, 17, 0), (40, 0, 30))): skin(k, [(A[0], G0, A[2]), (B[0], G0, B[2]), (B[0], 3.55, B[2]), (A[0], 3.55, A[2])], None, o, col('W_north', .75, .3, .9, .6), lm=3)
    patch(k, 'W_north', [(.62, .03), (.985, .03), (.985, .98), (.62, .98)], 6, .03); patch(k, 'W_north', [(.40, .14), (.62, .14), (.62, .40), (.40, .40)], 6, .03)
    m = W_ / 2; r = 1.0; skin(k, [f(0, 0, 3.55), f(W_, 0, 3.55), f(m, 0, 3.55 + r)], None, (0, 5, 0), 'tin#4f7462', lm=3); skin(k, [f(-.3, -.3, 3.45), f(-.3, 17.5, 3.45), f(m, 17.5, 3.6 + r), f(m, -.3, 3.6 + r)], None, (-20, 60, 30), 'tin#4a7060', lm=3); skin(k, [f(W_ + .3, -.3, 3.45), f(W_ + .3, 17.5, 3.45), f(m, 17.5, 3.6 + r), f(m, -.3, 3.6 + r)], None, (20, 60, 30), 'tin#4a7060', lm=3)
    skin(k, [f(W_ + .05, .1, 2.0), f(W_ + .05, 17, 2.0), f(W_ + .05, 17, 3.5), f(W_ + .05, .1, 3.5)], None, (40, 0, 30), 'tin#c4cbc6', lm=5); [skin(k, [f(W_ + .07, a, 2.0), f(W_ + .07, a + b, 2.0), f(W_ + .07, a + b, 3.5), f(W_ + .07, a, 3.5)], None, (40, 0, 30), 'tin#' + c, lm=4) for a, b, c in ((.1, 1.1, '9fb3a8'), (3.4, 1.0, 'a8b9b0'), (6.6, 1.0, '94a89e'), (9.8, 2.0, 'b5c0ba'), (14.2, 1.0, '9fb3a8'))]      # the sheets along its long side
    block(k, -.6, 22.2, 2.6, 25.4, G0, 1.0, 'stucco#d3d6d6', faces='NEW')
    with k.at(1.0, 1.0, 22.9, ry=10): tank(k, .6, 1.5, .5)
    # the cream one behind the mango, red tiles sloping toward us
    block(k, -8.85, 20.75, -4.2, 28, G0, .15, col('C_front', .02, .5, .3, .9), faces='NEW'); patch(k, 'C_front', [(.0, .12), (.99, .12), (.99, .86), (.0, .86)], 6, .04); gable(k, -8.85, 20.75, -4.2, 26.6, .2, 1.75, 'clay', 'x', .3, 'stucco#cfc8b8')
    # the blue one: its gable looks north-east, a long wall to the north
    d0, d1, d2 = np.array([-10.74, 20.18]), np.array([-13.07, 17.9]), np.array([-20.9, 20.4]); d3 = d0 + d2 - d1
    for A, B, o in ((d0, d1, (0, 0, 0)), (d1, d2, (-18, 0, -20)), (d3, d0, (0, 0, 50))): skin(k, [(A[0], G0, A[1]), (B[0], G0, B[1]), (B[0], .55, B[1]), (A[0], .55, A[1])], None, o, col('D_front', .15, .3, .45, .55), lm=3)
    m0, m1 = (d0 + d1) / 2, (d2 + d3) / 2; skin(k, [(d0[0], .55, d0[1]), (d1[0], .55, d1[1]), (m0[0], 1.86, m0[1])], None, (0, 1, 0), col('D_front', .15, .3, .45, .55), lm=3); patch(k, 'D_front', [(.02, .16), (.95, .17), (.97, .86), (.62, .80), (.36, .52), (.02, .34)], 6, .03)
    out = nrm(np.append(m0 - m1, 0))[:2] * .4; dd = nrm(np.append(d1 - d0, 0))[:2] * .3
    for A, B, s in ((d1 + dd, d2 + dd, 1), (d0 - dd, d3 - dd, -1)): skin(k, [(A[0] + out[0], .38, A[1] + out[1]), (B[0], .38, B[1]), (m1[0], 1.92, m1[1]), (m0[0] + out[0], 1.92, m0[1] + out[1])], None, (A[0], 60, A[1]), 'clay', lm=3)
    patch(k, 'D_side2', [(.02, .04), (.98, .04), (.98, .30), (.60, .42), (.5, .7), (.02, .7)], 5, .03)
# ───────────────────────────────────────────────────────────── the west: the yard side
def west(k):
    # the block of panels, and the one of white and blue
    F = [(-77, 17.), (-28.5, 5.4), (-23.9, 2.6), (-27.3, -10.7), (-80, 3.)]
    for i, o in ((1, (-24, 0, 30)), (2, (0, 0, -3)), (3, (-50, 0, -40)), (0, (-50, 0, 60))): a, b = F[i], F[i + 1]; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], 2.6, b[1]), (a[0], 2.6, a[1])], None, o, col('F_east', .55, .05, .85, .6), lm=2)
    skin(k, [(x, 2.55, z) for x, z in F], None, (-50, 40, 0), 'concrete#8a8880', lm=1); patch(k, 'F_east', [(.0, .04), (.87, .02), (.87, .97), (.70, .99), (.0, .80)], 6, .04); patch(k, 'F_east2', [(.02, .02), (.96, .02), (.96, .55), (.62, .40), (.02, .30)], 5, .04)
    for x, z in ((-33, -2), (-41, 1), (-48, 2), (-55, 5), (-63, 6)):
        with k.at(x, 2.55, z): (tankup if x % 2 else tank)(k)
    k.box(-32, 2.55, -9.8, -27.8, 3.55, -3.6, 'stucco#9f9a90', lm=2); k.box(-29, 2.55, -3., -25.6, 3.35, 1., 'stucco#a8a49a', lm=2); k.box(-34, 2.55, .4, -29.5, 4.6, 5.8, 'stucco#a39d92', lm=2)
    H = [(-18.3, -20.2), (-38., -20.6), (-38.5, -36.4), (-16.2, -36.)]
    for i, o in ((0, (-25, 0, 0)), (1, (-80, 0, -28)), (2, (-28, 0, -80)), (3, (20, 0, -28))): a, b = H[i], H[(i + 1) % 4]; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], 5.2, b[1]), (a[0], 5.2, a[1])], None, o, col('H_south', .02, .08, .13, .42), lm=2)
    skin(k, [(x, 5.1, z) for x, z in H], None, (-28, 40, -28), 'concrete#8a8880', lm=1); patch(k, 'H_south', [(.0, .03), (.93, .02), (.93, .50), (.80, .62), (.55, .80), (.40, .93), (.17, .95), (.16, .52), (.0, .46)], 3, .04); P_ = Q['poly']['H_south']; U_ = np.array(P_['uv']) * [1, -1] + [0, 1]; Wm = np.linalg.lstsq(np.c_[U_, np.ones(len(U_))], np.array(P_['X']), rcond=None)[0]; N_ = np.array(P_['n'])
    for (u0, v0, u1, v1), (du, dv) in (((.0, .04, .44, .45), (.0, .44)), ((.50, .04, .92, .46), (.0, .50)), ((.0, .04, .36, .45), (.0, .86)), ((.50, .30, .90, .46), (.0, .70))): c = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; skin(k, [np.array([u + du, v + dv, 1]) @ Wm + N_ * .02 for u, v in c], [uvq('H_south', u, v) for u, v in c], np.array([.5, .5, 1]) @ Wm + N_ * 9, 'quarter', 3)
    # behind the villas: the grey wall with a tiled roof over it, the cream house, the annexe with things on its shelf
    r0, r1 = np.array([-23.1, 17.75]), np.array([-22.8, 6.14]); w = np.array([-1., -.03]); c = [r0, r1, r1 + w * 9, r0 + w * 9]
    for i, o in ((0, (0, 0, 12)), (1, (-30, 0, -30)), (3, (-30, 0, 60))): a, b = c[i], c[(i + 1) % 4]; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], 1.05, b[1]), (a[0], 1.05, a[1])], None, o, col('R_wall', .2, .2, .8, .6), lm=3)
    patch(k, 'R_wall', [(.02, .03), (.90, .03), (.90, .58), (.78, .78), (.10, .78), (.04, .55)], 6, .03); m0, m1 = (c[0] + c[3]) / 2, (c[1] + c[2]) / 2; skin(k, [(r0[0] + .2, .95, r0[1]), (r1[0] + .2, .95, r1[1]), (m1[0], 3.5, m1[1]), (m0[0], 3.5, m0[1])], None, (0, 40, 12), 'clay', lm=4); skin(k, [(c[2][0], .95, c[2][1]), (c[3][0], .95, c[3][1]), (m0[0], 3.5, m0[1]), (m1[0], 3.5, m1[1])], None, (-60, 40, 12), 'clay', lm=2)
    with k.at(-24.6, 1.0, 7.0): k.box(-.6, 0, -.6, .6, 2.1, .6, 'stucco#8a5a48', lm=3)
    patch(k, 'K_east', [(.03, .02), (.98, .02), (.98, .44), (.03, .52)], 6, .0); a, b = (-23.9, 2.7), (-23.2, 6.1); skin(k, [(a[0] - .06, G0, a[1]), (b[0] - .06, G0, b[1]), (b[0] - .06, -.75, b[1]), (a[0] - .06, -.75, a[1])], None, (0, 0, 4), 'stucco#8f918f', lm=3); skin(k, [(a[0], 2.05, a[1]), (b[0], 2.05, b[1]), (b[0] - 7, 2.3, b[1]), (a[0] - 7, 2.3, a[1])], None, (-25, 40, 3), 'tin#9a8f86', lm=2)
    e0, e1 = np.array([-31.1, 31.3]), np.array([-33.5, 18.7]); w = np.array([-.982, .187]); c = [e0, e1, e1 + w * 9, e0 + w * 9]
    for i, o in ((0, (0, 0, 20)), (1, (-40, 0, 0)), (3, (-20, 0, 70))): a, b = c[i], c[(i + 1) % 4]; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], 6.9, b[1]), (a[0], 6.9, a[1])], None, o, col('E_east', .4, .1, .6, .3), lm=2)
    skin(k, [(a[0], 7.0, a[1]) for a in [p + (p - sum(c) / 4) * .06 for p in c]], None, (-36, 60, 25), 'stucco#cfc6b0', lm=1); patch(k, 'E_east', [(.0, .03), (.99, .03), (.99, .50), (.38, .50), (.38, .72), (.0, .95)], 5, .03)
    with k.at(1.0, 0, -.4): blinds_house(k)
    with k.at(m=MY): yard(k)
    palm(k, -19.4, 4.5, G0, 9.6, 14, 2.1, 71); palm(k, -18.8, 3.0, G0, 7.0, 13, 1.9, 72); tree(k, -22.4, 3.6, G0, 10.4, 2.9, 1500, 'fine', .62, 74, .15, (0, 0), 12, tint='#d8e6cc', bare=.28); tree(k, -21.0, 17.3, G0, 10.2, 2.1, 330, 'fine', .9, 78, .15, bare=.55)
    with k.at(m=MY): growth(k)
    # what closes the yard behind the mango: a wall nobody filmed
    for (x0, z0), (x1, z1) in (((-2.4, 14.3), (-8.4, 12.9)), ((-8.4, 12.9), (-11.4, 9.6))):
        d = np.array([x1 - x0, z1 - z0]) / np.hypot(x1 - x0, z1 - z0); n = np.array([-d[1], d[0]]); n = n if n[1] < 0 else -n; skin(k, [(x0, G0, z0), (x1, G0, z1), (x1, G0 + 2.3, z1), (x0, G0 + 2.3, z0)], None, ((x0 + x1) / 2 + n[0] * 9, G0, (z0 + z1) / 2 + n[1] * 9), 'stucco#c9bca6', 10); L = np.hypot(x1 - x0, z1 - z0)
        with k.at(x0, G0 + 2.3, z0, ry=-np.degrees(np.arctan2(d[1], d[0]))): k.box(0, 0, -.12, L, .08, .12, 'concrete#a59f92', lm=8)
    hang(k, (-3.0, 14.1), (-8.2, 12.85), G0 + .7, G0 + 2.6, 260, (0, -1), 'vine', .4, 120)
def growth(k):
    """trees and sheets over the yard, in the frame of the film over the landing's rail"""
    G0 = GS
    # the mango over the lane (3110: 88 s: its trunk at the bend, its top two metres under the fifth floor), the light green one at the villa's corner, what grows behind the old fence
    tree(k, -5.75, 10.1, G0, 10.5, 4.3, 3000, 'long', .80, 81, .2, (-.5, -.6), 16, tint=LEAF, bare=.38); fr = np.random.default_rng(83); [k.ball(-6.15 + 4.0 * d[0], GS + 7.35 + 2.75 * d[1], 9.6 + 4.0 * d[2], .055, 'cl' + ('#b9bd6a', '#a8b35c', '#c9c27c')[j % 3], 5, 4) for j, d in enumerate(nrm(fr.normal(0, 1, (170, 3)) + [-.25, .1, -.55]))]; tree(k, -3.3, 12.0, G0, 8.8, 1.5, 620, 'broad', .62, 83, .09, (.1, .1), 7, tint='#e6eec0', bare=.42); tree(k, -9.6, 10.2, G0, 7.6, 2.6, 620, 'long', .9, 82, .13, (.2, -.4), 7, tint=LEAF, bare=.36)
    bush(k, -11.6, 3.0, -8.2, 8.8, G0, 3.3, 620, 'broad', .85, 86, tint='#cfe0a4'); bush(k, -9.9, -1.6, -8.9, 3.0, G0, 1.3, 120, 'broad', .7, 87, tint='#cfe0a4'); tree(k, -7.4, -10.2, G0, 4.2, 1.8, 460, 'fine', .75, 84, .07, bare=.3); bush(k, -8.4, -14.4, -6.0, -11.2, G0 + 1.4, 2.4, 468, 'vine', 0.40, 85)
    # lean-to roofs of green sheets toward the north wing
    for x0, x1, z0, z1, y in ((-12.7, -7.2, -15.6, -12.65, 3.5), (-7.1, -4.4, -13.72, -12.75, 3.1)): skin(k, [(x0, G0 + y - .5, z1), (x1, G0 + y - .5, z1), (x1, G0 + y, z0), (x0, G0 + y, z0)], None, (-8, 40, -15), 'tin#4f8078', lm=5); skin(k, [(x0, G0 + y - .52, z1), (x1, G0 + y - .52, z1), (x1, G0 + y - .02, z0), (x0, G0 + y - .02, z0)], None, (-8, -40, -15), 'mt#3f5a55', lm=3); block(k, x0 + .2, z0, x1 - .2, z1 - .9, G0, G0 + y - .55, 'stucco#c9b276', faces='SEW', lm=4) if z1 - z0 > 2 else [k.cyl((x, G0, z1 + .1), (x, G0 + y - .5, z1 + .1), .03, 'mt#8a8c90', n=5) for x in (x0 + .2, x1 - .2)]
def blinds_house(k):
    # the white villa with two dark red roofs and a blue striped blind
    g0, g1 = np.array([-11.75, 7.75]), np.array([-12.55, 4.5]); u = np.array([-.973, .230]); g2, g3 = g1 + u * 10, g0 + u * 10; wl = col('G_side', .35, .3, .6, .4)
    for A, B, o, m, lm in ((g0, g1, (0, 0, 6), 'stucco#cfcfca', 5), (g1, g2, (-14, 0, -20), wl, 4), (g3, g0, (-18, 0, 30), wl, 3), (g2, g3, (-60, 0, 8), wl, 2)): skin(k, [(A[0], G0, A[1]), (B[0], G0, B[1]), (B[0], -4.3, B[1]), (A[0], -4.3, A[1])], None, o, m, lm=lm)
    patch(k, 'G_front2', [(.13, .255), (.93, .255), (.96, .95), (.13, .95)], 9, .05); patch(k, 'G_side', [(.06, .04), (.98, .04), (.98, .60), (.74, .95), (.25, .95), (.06, .72)], 7, .03)
    v = np.array([.239, .971]); o = .35; r_ = [g1 - v * o - u * o, g2 - v * o + u * .2, g3 + v * o + u * .2, g0 + v * o - u * o]; a, b = (g0 + g1) / 2 + u * 1.1, (g2 + g3) / 2 - u * .2
    hip(k, [tuple(p) for p in r_], -3.98, 1.1, tuple(a), tuple(b), 'tin#96423f'); A, B = r_[0], r_[3]; skin(k, [(A[0] + .02, -4.42, A[1]), (B[0] + .02, -4.42, B[1]), (B[0] + .02, -3.95, B[1]), (A[0] + .02, -3.95, A[1])], None, (0, 0, 6), 'tin#86383c', lm=4)
    skin(k, [(-13.8, -3.25, 14.7), (-14.3, -4.1, 9.6), (-18.4, -3.6, 10.1), (-19.7, -3.4, 16.4)], None, (-15, 40, 8), 'tin#96423f', lm=5); c = [(-13.9, 14.3), (-14.4, 9.9), (-18.3, 10.4), (-19.4, 16.)]
    for i in range(4): a, b = c[i], c[(i + 1) % 4]; m = (np.array(a) + b) / 2; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], -3.9, b[1]), (a[0], -3.9, a[1])], None, (m[0] + (m[0] + 16.5) * 5, 0, m[1] + (m[1] - 12.6) * 5), 'stucco#c9c6bd', lm=3)
    skin(k, [(-11.2, G0, 14.2), (-12.2, G0, 9.0), (-12.2, -4.9, 9.0), (-11.2, -3.16, 14.2)], None, (0, 0, 10), 'stucco#c2bfb4', lm=5); skin(k, [(-11.2, G0, 14.2), (-13.9, G0, 14.4), (-13.9, -3.3, 14.4), (-11.2, -3.16, 14.2)], None, (-12, 0, 40), 'stucco#c2bfb4', lm=3); skin(k, [(-11.2, -5.4, 14.2), (-12.2, -5.4, 9.0), (-14.3, -5.4, 9.8), (-13.8, -5.4, 14.3)], None, (-12, 40, 11), 'concrete#7f8a94', lm=4)
def yard(k):
    """the yard behind the block out of the frames laid flat (3110: 88-93 s; sfm/yardpics.py): its concrete, the estate's water tank with its hatches, the old fence, the shed, the tarpaulin over the motorbikes at the bend"""
    G0 = GS
    with k.light(8):
        for z0, z1 in ((-15.5, -8.0), (-8.0, -.5), (-.5, 7.0), (7.0, 14.4)): skin(k, [(-9.6, G0, z0), (-.30, G0, z0), (-.30, G0, z1), (-9.6, G0, z1)], None, (-4, 40, 0), 'yardcon')
        skin(k, [(-.30, G0, 5.6), (9.8, G0, 5.6), (9.8, G0, 13.0), (-.30, G0, 13.6)], None, (5, 40, 5), 'yardcon'); skin(k, [(9.8, G0, 5.0), (18.7, G0, 5.0), (18.7, G0, 11.0), (9.8, G0, 13.0)], None, (15, 40, 5), 'yardcon')
        S = [(-5.08, -.36), (-2.50, -.36), (-2.44, 8.42), (-4.05, 8.40), (-5.12, 6.75)]; c = np.mean(S, 0); lay(k, 'Tank', [(x, -12.25, z) for x, z in S], 14, mat='quarter#d2c8b8')
        for i in range(5): a, b = S[i], S[(i + 1) % 5]; m = (np.array(a) + b) / 2; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], G0 + .35, b[1]), (a[0], G0 + .35, a[1])], None, (m[0] + (m[0] - c[0]) * 9, G0, m[1] + (m[1] - c[1]) * 9), 'concrete#b9b4a6')
        for x, z, w, d, q in ((-4.55, 2.62, .72, .62, '#9aa3ab'), (-4.72, 5.55, .52, .66, '#7d8890'), (-2.92, 2.15, .46, .48, '#6a5140')): k.box(x - w / 2, G0 + .35, z - d / 2, x + w / 2, G0 + .385, z + d / 2, 'mt' + q, lm=0)
    # the old fence: posts, two rows of weathered boards, a pole or two leaning
    F = [(-8.62, -7.0), (-8.62, -.9), (-8.45, 1.0), (-8.15, 2.75), (-7.7, 5.0), (-7.05, 7.7), (-6.5, 9.2)]
    for (x0, z0), (x1, z1) in zip(F[:-1], F[1:]):
        L = np.hypot(x1 - x0, z1 - z0); ry = -np.degrees(np.arctan2(z1 - z0, x1 - x0)); g = np.random.default_rng(int(L * 100))
        with k.at(x0, G0, z0, ry=ry):
            k.box(0, 0, -.16, L, .34, .16, 'greywash#7a6a58', lm=8)
            for y0 in (.36, .74, 1.12): k.box(0, y0, -.03 + g.uniform(-.03, .03), L, y0 + .3, .02, 'bark', lm=8)
            for x in np.arange(0, L, 1.7): k.box(x - .05, 0, -.08, x + .05, 1.55 + g.uniform(-.1, .15), .02, 'bark', lm=0)
    for a, b in (((-7.9, G0, 3.2), (-9.3, G0 + 1.9, 2.2)), ((-7.95, G0 + .1, 2.4), (-9.0, G0 + 1.5, 3.9))): k.cyl(a, b, .05, 'bark', n=6, lm=0)
    skin(k, [(-9.6, G0 + .01, -13), (-14.2, G0 + .01, -13), (-14.2, G0 + .01, 13), (-9.6, G0 + .01, 13)], None, (-12, 40, 0), 'concrete#77736c', lm=3); skin(k, [(-9.7, G0 + .03, -8), (-8.6, G0 + .03, -8), (-6.6, G0 + .03, 9.4), (-9.7, G0 + .03, 13)], None, (-9, 40, 0), 'mt#4a4034', lm=4)
    # the flat-roofed sheds behind it, laid out from the frame taken through the hall's opening (3110: 66 s), their roofs as they are in it
    Y_ = -10.
    def shed(P, w, top='Sheds', y=Y_):
        c = np.mean(P, 0); n = len(P)
        for i in range(n): a, b = P[i], P[(i + 1) % n]; m = (np.array(a) + b) / 2; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], y, b[1]), (a[0], y, a[1])], None, (m[0] + (m[0] - c[0]) * 9, G0 + 1, m[1] + (m[1] - c[1]) * 9), w[i % len(w)], lm=5)
        lay(k, top, [(x, Y_, z) for x, z in P], 12, mat='quarter#c2bcae'); return P
    shed([(-14.75, -9.05), (-11.15, -9.95), (-9.95, -4.35), (-14.65, -3.05)], ('stucco#7d7a74',)); shed([(-17.8, -12.8), (-12.75, -12.75), (-12.3, -10.55), (-17.35, -9.3)], ('stucco#a59d8c',)); shed([(-14.7, -2.95), (-11.7, -3.4), (-11.3, -2.3), (-10.95, -.05), (-14.3, .4)], ('stucco#8b867c',))
    P = [(-11.45, -2.25), (-8.95, -3.15), (-8.72, 1.4), (-10.9, 1.7)]; c = np.mean(P, 0)
    for i, w in enumerate(('stucco#c9a24a', 'stucco#b5aa94', 'stucco#8f897c', 'stucco#a39c8c')): a, b = P[i], P[(i + 1) % 4]; m = (np.array(a) + b) / 2; skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], -10.05, b[1]), (a[0], -10.05, a[1])], None, (m[0] + (m[0] - c[0]) * 9, G0 + 1, m[1] + (m[1] - c[1]) * 9), w, lm=5)
    skin(k, [(x, -10.05, z) for x, z in P], None, (-10, 40, 0), 'concrete#d2cdc2', lm=10); k.box(-10.6, G0, -2.68, -9.9, G0 + 1.95, -2.55, 'mt#5a2e24', lm=0); k.box(-12.42, G0 + .9, -12.0, -12.36, G0 + 1.9, -11.0, 'mt#3c3f3e', lm=0)
    k.cyl((-11.0, -10., -6.9), (-11.05, -8.2, -6.9), .025, 'mt#4a4a48', n=5); wire(k, (-11.05, -8.3, -6.9), (-14.6, -8.9, -7.4), .3); [skin(k, [(x, y, z), (x - .5, y - .12, z - .15), (x - .45, y - .95, z - .1), (x + .02, y - .85, z + .05)], None, (-4, 0, -12), c_, lm=0) for x, y, z, c_ in ((-11.6, -8.5, -7.0, 'cl#e6e3da'), (-13.1, -8.75, -7.2, 'cl#d9b254'))]
    # the old wall beyond them, what grows on both sides of it, the long low house with its dark red and its green sheets
    k.box(-16.75, G0, -4.0, -16.5, G0 + 1.7, 3.0, 'stucco#b39a6e', lm=8); k.box(-16.8, G0, -13.4, -16.55, G0 + 1.2, -4.0, 'stucco#7d786e', lm=6); skin(k, [(-24.6, G0 + .02, -14), (-14.0, G0 + .02, -14), (-14.0, G0 + .02, 4), (-24.6, G0 + .02, 4)], None, (-18, 40, -4), 'mt#4f4a38', lm=2)
    lay(k, 'Back', [(-24.4, -9.4, -12.9), (-20.4, -9.4, -12.9), (-20.4, -9.4, 2.2), (-24.4, -9.4, 2.2)], 5); skin(k, [(-20.4, -9.4, -13), (-20.4, -9.4, 2.2), (-20.2, -10.1, 2.2), (-20.2, -10.1, -13)], None, (0, -9, -5), 'tin#6a3f42', lm=5); skin(k, [(-20.9, G0, -13), (-20.9, G0, 2.2), (-20.9, -9.4, 2.2), (-20.9, -9.4, -13)], None, (0, -9, -5), 'stucco#8a8f86', lm=4)
    tree(k, -16.9, -7.6, G0, 7.4, 2.9, 1100, 'fine', .66, 75, .14, (.4, -.2), 10, tint='#e2eed2', bare=.3); bush(k, -17.8, -3.6, -16.6, 2.6, G0 + .4, 1.9, 260, 'broad', .6, 77, tint='#dfeccf'); bush(k, -16.3, -2.6, -14.9, 1.6, G0, 1.5, 170, 'broad', .6, 78, tint='#dfeccf'); bush(k, -20.4, -12.5, -17.4, -9.5, G0, 1.6, 180, 'fine', .7, 79, tint='#dfeccf'); bush(k, -9.7, -9.6, -8.8, -5.2, G0 + .8, 1.9, 240, 'broad', .55, 80, tint='#e6f0c4'); bush(k, -9.9, -12.5, -8.8, -9.6, G0 + .4, 1.2, 160, 'broad', .5, 88, tint='#e6f0c4')
    # the blue tarpaulin at the bend, tied to the villa's wall, motorbikes under it
    f0, f1, b0, b1, ap = np.array([-2.55, -10.72, 11.35]), np.array([.55, -10.75, 11.2]), np.array([-2.15, -10.0, 12.95]), np.array([.7, -10.1, 12.8]), np.array([-.6, -9.55, 12.4]); m = np.array([-1.0, -10.55, 11.25]); u = (0, 40, 12)
    for q in ((f0, m, ap), (m, f1, ap), (f1, b1, ap), (b1, b0, ap), (b0, f0, ap)): skin(k, list(q), None, u, 'cl#2f74c9', lm=14); skin(k, [p - np.array([0, .012, 0]) for p in q], None, (0, -40, 12), 'cl#2a63a8', lm=6)
    k.cyl(tuple(f0), tuple(m), .018, 'mt#b5502f', n=5); k.cyl(tuple(m), tuple(f1), .018, 'mt#b5502f', n=5); [k.cyl((p[0], G0, p[2]), tuple(p), .02, 'mt#8a8c90', n=5) for p in (f0, f1)]
    for x, z, ry, c in ((-1.95, 12.0, 95, '#23262c'), (-1.25, 12.0, 88, '#8e2430'), (-.5, 12.0, 92, '#1c2230'), (.2, 11.9, 86, '#c9ccd0')):
        with k.at(x, G0, z, ry=ry): moto(k, c, 'wave' if c != '#c9ccd0' else 'vespa')
LEAF = '#ccd3c2'
from streetside import garden
def bikes(k):
    G0 = GS
    with k.at(m=MY):
        for x, z, ry, c, kd, cv in ((-7.45, -.35, 262, '#e4e4e0', 'vespa', None), (-5.6, -1.35, 84, '#d9d6d0', 'vespa', None), (-1.92, 4.9, 96, '#a02020', 'wave', '#dcdad6'), (-1.85, 3.0, 62, '#9c1f1f', 'wave', '#d3d2ce'), (-1.2, 4.7, 84, '#141518', 'wave', None), (-1.12, 8.3, 100, '#16181c', 'wave', None), (-7.6, -8.6, 82, '#23262c', 'vespa', None), (-5.6, -6.8, 60, '#20242a', 'wave', None), (-5.7, -9.0, 64, '#c9ccd0', 'wave', None)):
            with k.at(x, G0, z, ry=ry): moto(k, c, kd, cv)
    for x, z, ry, c, kd in ((26.05, -9.4, 95, '#23262c', 'wave'), (19.55, -2.9, 100, '#30343a', 'wave'), (26.6, 11.0, 60, '#30343a', 'wave'), (20.45, 16.4, 84, '#9aa0a6', 'vespa')):
        with k.at(x, -13.28, z, ry=ry): moto(k, c, kd)
# ───────────────────────────────────────────────────────────── further off
LOW = lambda x, z: 146 < np.degrees(np.arctan2(x - 4, -(z - 7))) % 360 < 182      # as seen from the loggia
GEN = [(-75, 17, -62, 26, 1.5, 'clay'), (-61, 14, -50, 24, -1.5, 'tin#6f8f7a'), (-50, 12.5, -38, 25, .8, 'clay'), (-60, 26, -50, 36, 2.0, 'clay'), (-48, 27, -40, 36, 3.2, 'concrete'), (-39.5, 24, -33.5, 38, 2.4, 'concrete'), (-26, 33, -15, 41, .8, 'clay'), (-38, 40, -27, 49, 3.0, 'clay'), (-26, 42, -14, 50, -1.5, 'clay'), (-13, 40, -6, 49, -3.4, 'concrete'), (-59, 38, -48, 47, .6, 'clay'), (-47, 38, -39, 48, 1.8, 'clay'), (-75, 28, -62, 38, -.6, 'tin#6f8f7a'), (-75, 40, -60, 50, 1.4, 'clay'),
 (4.6, 24, 12, 31, -3.4, 'concrete'), (5.5, 33, 14, 41, -1.6, 'concrete'), (-.5, 33, 5, 41, -3.2, 'clay'), (-10, 54, 9, 72, -5.2, 'tin#5f8a7c'), (-75, 52, -14, 62, 1.0, 'concrete'), (47, 40, 60, 50, 1.6, 'clay'), (48, -14, 60, -4, 1.2, 'concrete'), (42, -15, 50, -7, -1.2, 'concrete'), (42, -28, 58, -17, 2.4, 'clay'), (44, -45, 60, -31, .4, 'tin#6f8f7a'), (56, 2, 70, 12, 2.8, 'concrete'), (62, 16, 75, 30, 3.4, 'clay'), (61, -12, 75, 0, 3.0, 'tin#bc6150'),
 (-60, -52, -44, -41, 1.8, 'clay'), (-40, -52, -22, -40, 2.2, 'clay'), (-75, -52, -62, -41, .6, 'tin#6f8f7a'), (-75, -30, -46, -16, -1.0, 'clay'), (-75, -72, -50, -56, 2.4, 'clay'), (-46, -72, -20, -56, 1.2, 'clay'), (-16, -72, 9, -60, 2.0, 'concrete'), (14, -78, 34, -63, 2.6, 'clay'), (35, -72, 50, -58, 1.4, 'clay'), (53, -60, 75, -46, 2.2, 'clay')]
FACE = ('a39u', 'a41l', 'a43l', 'a45l', 'a49u', 'a37', 'a41u'); CROP = dict(a39u=(.08, .10, .95, .97), a41l=(.02, .0, .97, .56), a43l=(.03, .10, .97, .75), a45l=(.05, .05, .92, .50), a49u=(.05, .40, .75, .99), a37=(.05, .06, .97, .62), a41u=(.05, .52, .97, .99)); TINT = ('#ffffff', '#f2ead8', '#e6ebee', '#f0dfc0', '#dfe6dc', '#f4e6e0')
def dress(k, x0, z0, x1, z1, y0, y1, rng, lm=1.2, faces='NSEW'):
    """a house further off: every side wears pieces of the row's fronts, as many as fit it"""
    for f, (a, b, o) in dict(N=((x1, z0), (x0, z0), (0, -9)), S=((x0, z1), (x1, z1), (0, 9)), E=((x1, z1), (x1, z0), (9, 0)), W=((x0, z0), (x0, z1), (-9, 0))).items():
        if f not in faces: continue
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); nx = max(1, int(round(L / 4.6))); ny = max(1, int(round((y1 - y0) / 7.5)))
        for i in range(nx):
            n = FACE[rng.integers(len(FACE))]; t = TINT[rng.integers(len(TINT))]; u0, v0, u1, v1 = CROP[n]; p, q = a + (b - a) * i / nx, a + (b - a) * (i + 1) / nx
            for j in range(ny): h0, h1 = y0 + (y1 - y0) * j / ny, y0 + (y1 - y0) * (j + 1) / ny; skin(k, [(p[0], h0, p[1]), (q[0], h0, q[1]), (q[0], h1, q[1]), (p[0], h1, p[1])], [uvq(n, u0, v1), uvq(n, u1, v1), uvq(n, u1, v0), uvq(n, u0, v0)], (p[0] + o[0], h0, p[1] + o[1]), 'quarter' + t, lm)
def houses(k):
    rng = np.random.default_rng(12)
    for x0, z0, x1, z1, y, r in GEN:
        if LOW((x0 + x1) / 2, (z0 + z1) / 2): y = min(y, -1.2 - .9 * rng.random())
        dress(k, x0, z0, x1, z1, G0, y, rng)
        if r[:4] in ('clay', 'tin#'): gable(k, x0, z0, x1, z1, y, min(x1 - x0, z1 - z0) * .24, r, 'x' if x1 - x0 > z1 - z0 else 'z', .4, 'stucco#cfc6b4')
        else:
            skin(k, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], None, ((x0 + x1) / 2, y + 9, (z0 + z1) / 2), 'concrete#9a978e', lm=1.2); k.box(x0 + 1, y, z0 + 1, x0 + 4.2, y + 2.4, z0 + 4, 'stucco#c9bfaa', lm=1.2)
            with k.at(x1 - 2, y, z1 - 2, ry=rng.integers(4) * 90): (tank if rng.random() < .6 else tankup)(k)
        if rng.random() < .4:
            with k.at((x0 + x1) / 2, y + 1.6, (z0 + z1) / 2, ry=rng.integers(360)): aerial(k, 3)
    # the ground under it all
    skin(k, [(-170, G0 - .05, -170), (170, G0 - .05, -170), (170, G0 - .05, 170), (-170, G0 - .05, 170)], None, (0, 100, 0), 'asphalt#8f8a80', lm=.4)
    N3 = [(-13.6, -33.2), (11.6, -33.2), (11.6, -56.3), (-13.6, -52.6)]
    dress(k, -13.6, -54, 11.6, -33.2, G0, 2.6, rng, 2); skin(k, [(-13.6, 2.6, -54), (11.6, 2.6, -54), (11.6, 2.6, -33.2), (-13.6, 2.6, -33.2)], None, (0, 60, -40), 'concrete#8f8c84', lm=1)
def skyline(k):
    """out to a kilometre: roofs and slabs, then the towers of Liễu Giai and Kim Mã"""
    rng = np.random.default_rng(31)
    for i in range(210):
        a = rng.uniform(0, 2 * np.pi); d = 88 * (420 / 88) ** rng.random(); x, z = d * np.sin(a), -d * np.cos(a); w, l = rng.uniform(7, 15), rng.uniform(8, 20); h = rng.choice([-2, 1, 3, 5, 8], p=[.2, .3, .28, .14, .08]) + rng.uniform(-1, 1.5); h = min(h, rng.uniform(-3, .9)) if LOW(x, z) else h; dress(k, x - w / 2, z - l / 2, x + w / 2, z + l / 2, G0, h, rng, .5, ''.join(f for f, s in zip('NSEW', (z > 0, z < 0, x < 0, x > 0)) if s))
        r = rng.choice(['clay', 'concrete#9a978e', 'tin#7f8f86', 'tin#9a3b30'], p=[.4, .35, .12, .13])
        if r[:4] in ('clay', 'tin#'): gable(k, x - w / 2, z - l / 2, x + w / 2, z + l / 2, h, 2.2, r, 'z', .3, 'stucco#cfc6b4')
        else: skin(k, [(x - w / 2, h, z - l / 2), (x + w / 2, h, z - l / 2), (x + w / 2, h, z + l / 2), (x - w / 2, h, z + l / 2)], None, (x, 90, z), r, lm=.4)
    T = [(286, 150, 24, 16, 14, '#8f9aa8'), (300.5, 170, 24, 16, 17, '#d9c9ae'), (308, 185, 22, 16, 22, '#c9c3b4'), (223, 260, 30, 22, 30, '#c9b9a4'), (229, 300, 26, 22, 26, '#cfd3d6'), (212, 330, 34, 22, 34, '#bfc6cc'), (350, 330, 40, 25, 40, '#c9ccd0'), (20, 260, 30, 20, 24, '#d3cbb9'), (75, 420, 40, 26, 34, '#b9c0c8'), (100, 520, 50, 30, 46, '#c3b9a6'), (140, 480, 40, 26, 30, '#c9cfd4'), (165, 560, 50, 30, 60, '#b4bcc6')]
    T = [t for t in T if not LOW(t[1] * np.sin(np.radians(t[0])), -t[1] * np.cos(np.radians(t[0])))] + [(147.8, 380, 14, 14, 33, '#a9aaa8'), (151.6, 760, 22, 18, 27, '#b7b4ac'), (155.0, 640, 13, 13, 20, '#8f8d88'), (158.6, 900, 30, 20, 17, '#c3bdb0'), (159.9, 980, 22, 20, 21, '#c9c6bc'), (161.6, 940, 20, 18, 19, '#b9b8b2'), (163.2, 960, 18, 18, 20, '#c6c3ba'), (166.3, 820, 34, 22, 15, '#c0bdb4'), (167.4, 700, 20, 16, 13, '#b4b3ad'), (172.4, 170, 26, 14, -.6, '#cfcfc8'), (179.4, 520, 26, 20, 11, '#8fa6b4')]      # the towers of Giảng Võ, by their directions in the same picture
    for b, d, w, l, h, c in T: a = np.radians(b); tower(k, d * np.sin(a), -d * np.cos(a), w, l, h, c)
def tower(k, x, z, w, l, h, c, mat='winfar'):
    n = int((h - G0) / 3.4)
    for f, (a, b, o) in dict(N=((x + w / 2, z - l / 2), (x - w / 2, z - l / 2), (0, -9)), S=((x - w / 2, z + l / 2), (x + w / 2, z + l / 2), (0, 9)), E=((x + w / 2, z + l / 2), (x + w / 2, z - l / 2), (9, 0)), W=((x - w / 2, z - l / 2), (x - w / 2, z + l / 2), (-9, 0))).items():
        L = abs(a[0] - b[0]) + abs(a[1] - b[1]); m = int(L / 3.2); skin(k, [(a[0], G0, a[1]), (b[0], G0, b[1]), (b[0], h, b[1]), (a[0], h, a[1])], [(0, 0), (m, 0), (m, n), (0, n)], (a[0] + o[0], 0, a[1] + o[1]), mat + c, .4)
    k.box(x - w / 2, h, z - l / 2, x + w / 2, h + .5, z + l / 2, 'stucco' + c, lm=0); k.box(x - w / 5, h, z - l / 5, x + w / 5, h + 4, z + l / 5, 'stucco' + c, lm=0)
def lotte(k, year=2013):
    """65 storeys of blue glass; topping out in the summer of 2013, its top still bare concrete under two cranes"""
    b = np.radians(211.7); d = 543; x, z = d * np.sin(b), -d * np.cos(b); H = {2013: 262, 2012: 150, 2011: 40, 2010: 6}.get(year, 0) if year < 2014 else 267
    if H <= 0: return
    glass = min(H - 34, 234) if year < 2014 else H
    with k.at(x, 0, z, ry=20), k.moving('lotte', 0, G0, 0):
        for (a, c, nn) in (((-22, -17), (22, -17), (0, -1)), ((22, -17), (22, 17), (1, 0)), ((22, 17), (-22, 17), (0, 1)), ((-22, 17), (-22, -17), (-1, 0))):
            L = abs(a[0] - c[0]) + abs(a[1] - c[1]); m = L / 3.2; t = 1 - .16; q = lambda p, y: (p[0] * (1 - .14 * (y - G0) / 280), y, p[1] * (1 - .14 * (y - G0) / 280)); n = np.array([nn[0], 0, nn[1]])
            for y0, y1, mt in ((G0, glass, 'glasswall'), (glass, H, 'winfar#8a8078')):
                if y1 > y0: P = [q(a, y0), q(c, y0), q(c, y1), q(a, y1)]; X = k.X[-1]; k.add(P, np.tile(n, (4, 1)), [(0, 0), (m, 0), (m, (y1 - y0) / 3.6), (0, (y1 - y0) / 3.6)], [[0, 2, 1], [0, 3, 2]], mt, [(0, 0), (L, 0), (L, y1 - y0), (0, y1 - y0)], .3)
        k.box(-18, H, -14, 18, H + 1, 14, 'stucco#8a8078', lm=0); k.box(-6, H, -6, 6, H + 9, 6, 'stucco#9a8f84', lm=0)
        if year < 2014:
            for s in (-1, 1): k.box(s * 7 - .7, H, -.7, s * 7 + .7, H + 34, .7, 'mt#a5492c', lm=0); k.tube([(s * 7, H + 30, 0), (s * 7 + s * 9, H + 52, 4)], .55, 'mt#a5492c', n=4)
M.update(glasswall=dict(map='glasswall', color='#ffffff', tile=[4, 4], rough=.18))
def quarter(year=2013, far=True):
    k = Kit(lm=1.5, seed=9, small=.3)
    from shops import shops; from vanbao import vanbao; from streetside import FX
    for f in (street, tall, south, west, garden, bikes, shops, vanbao) + ((houses, skyline) if far else ()):
        with k.tagged(f.__name__), k.at(m=ME if f in (street, tall) else np.eye(4)): f(k)
    # north of 39 the row stands further from us than the film alone had it (geo/svc.py: the street picture taken before 37)
    for i, (t, *_) in enumerate(k.tags):
        if t in ('street', 'tall'):
            P = k.P[i]; w = (P[:, 2] < -11.5) & (P[:, 0] > 24)
            if w.any(): P[w, 0] += np.array([FX(max(z, -62)) - (27.6 + .085 * max(z, -62)) for z in P[w, 2]])
    lotte(k, year); return k
if __name__ == '__main__':
    k = quarter(); m = k.done(); print(len(m['T']), 'triangles', len(m['P'])); c = np.bincount(m['M']); print([(n, int(c[i])) for i, n in enumerate(m['mats'])])
