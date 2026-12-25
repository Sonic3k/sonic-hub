"""what the school, the lane and the two streets are put together from: materials, walls with openings, doors, railings, roofs, wires"""
import json, sys, os, math, numpy as np
from kit import *; from things_out import *; import plants, mats; from plants import tree, bush, hang, palm, cards, stem
G0 = -13.4; M = mats.M; M.update(plants.MATS)
M.update(stucco=dict(map='stucco', nmap='oldpaint_n', color='#ffffff', tile=[4.2, 4.2], rough=.92, nk=.2), asphalt=dict(map='asphalt', color='#dcd9d4', tile=[3., 3.], rough=.95), pave=dict(map='concrete', nmap='concrete_n', color='#c9c4b8', tile=[1.9, 1.9], rough=.93, nk=.6), clay=dict(map='clay', nmap='clay_n', color='#ffc9ac', tile=[1.2, 1.2], rough=.85, nk=.9), scales=dict(map='scales', nmap='scales_n', color='#ffffff', tile=[1., 1.], rough=.8, nk=.9), tin=dict(map='tin', nmap='tin_n', color='#ffffff', tile=[.76, .76], rough=.5, nk=.8),
 hexpave=dict(map='hexpave', color='#e8e2d6', tile=[1.2, 1.2], rough=.9), oldcement=dict(map='oldcement', nmap='oldcement_n', color='#ffffff', tile=[2.4, 2.4], rough=.93, nk=.5), greywash=dict(map='greywash', color='#ffffff', tile=[3., 3.], rough=.92), ochrewall=dict(map='ochrewall', color='#ffffff', tile=[3.4, 4.9], rough=.92), yardcon=dict(map='yardcon', color='#b8ad9c', tile=[5.12, 5.12], rough=.88), limewhite=dict(map='limewhite', color='#ffffff', tile=[3., 3.], rough=.92),
 rtile=dict(map='rtile', nmap='rtile_n', color='#ffffff', tile=[1.6, 1.6], rough=.72, nk=.5), startile=dict(map='startile', color='#ffffff', tile=[.6, .6], rough=.85), redbrick=dict(map='redbrick', color='#ffffff', tile=[1., 1.], rough=.85), smallsq=dict(map='smallsq', nmap='smallsq_n', color='#ffffff', tile=[1., 1.], rough=.88, nk=.5), gflower=dict(map='gflower', color='#ffffff', tile=[.4, .4], rough=.35), medal=dict(map='medal', color='#ffffff', tile=[.2, .2], rough=.3), fret=dict(map='fret', color='#ffffff', tile=[.16, .16], rough=.3), travert=dict(map='travert', color='#ffffff', tile=[1.6, .8], rough=.35),
 carved=dict(map='carved', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, two=True, alpha='cut'), xep=dict(map='xep', color='#ffffff', tile=[1., 1.], rough=.5), roller=dict(map='roller', nmap='roller_n', color='#ffffff', tile=[1., 1.], rough=.5, nk=.6), chain=dict(map='chain', color='#ffffff', tile=[.24, .24], rough=.6, two=True, alpha='cut'), grass=dict(map='grass', color='#ffffff', tile=[2., 2.], rough=.95), hedge=dict(map='hedge', color='#ffffff', tile=[1., 1.], rough=.9),
 streetl=dict(color='#fff4e0', rough=.4, emi=(1., .86, .62), lamp='street'), lit=dict(color='#ffffff', rough=.6, emi=(1., .93, .78), lamp='shop'), litb=dict(color='#fff0d8', rough=.4, emi=(1., .80, .50), lamp='bulb'), litr=dict(color='#c8301f', rough=.7, emi=(1., .15, .06), lamp='lantern'), awn=dict(map='stripes', color='#ffffff', tile=[1, 1], rough=.8, two=True, thin=.4), cloth2=dict(color='#ffffff', rough=.9, two=True, thin=.35), whitetile=dict(map='whitetile', nmap='whitetile_n', color='#ffffff', tile=[.5, .5], rough=.2, nk=.5), frond=dict(M['frond']))
M.update(shelf=dict(map='shelf', color='#ffffff', tile=[2., 2.], rough=.5), packs=dict(map='packs', color='#ffffff', tile=[1.2, 1.2], rough=.35), clothes=dict(map='clothes', color='#ffffff', tile=[2., 1.], rough=.9), books=dict(map='books', color='#ffffff', tile=[1., 1.], rough=.7), parts=dict(map='parts', color='#ffffff', tile=[2., 2.], rough=.8))
_F = dict(acad=(6 * 3.2, 6 * 3.35), teal=(12.5, 6 * 3.35), darkgl=(13., 21.), fins=(8 * 1.7, 17.5), junior=(11.2, 13.6), redwhite=(11.2, 13.6), ktt=(28., 5 * 3.05), whiteb=(18., 16.5), brownst=(13., 17.), conc3=(21.6, 10.5))
M.update({n: dict(map=n, emap=n + '_e', emi=(1., 1., 1.), lamp='panes', color='#ffffff', tile=list(t), rough=.25 if n in ('teal', 'darkgl', 'junior') else .6) for n, t in _F.items()})
M.update(brick=dict(map='brick', color='#ffffff', tile=[.62, .62], rough=.9), slot=dict(map='slot', color='#ffffff', tile=[4.8, 3.2], rough=.9), bed=dict(map='bed', color='#ffffff', tile=[8., 6.], rough=.95), hoard=dict(map='hoard', color='#ffffff', tile=[1., 2.4], rough=.55))
M['bark'] = dict(M['bark']); M['barkw'] = dict(color='#e9e6de', rough=.95)
def skin(k, P, uv=None, see=None, mat='stucco', lm=None, L=None):
    """a flat polygon seen from `see`"""
    P = np.array(P, float); n = np.zeros(3)
    for i in range(1, len(P) - 1): n += np.cross(P[i] - P[0], P[i + 1] - P[0])
    n = nrm(n); T = [[0, i, i + 1] for i in range(1, len(P) - 1)]
    if see is not None and (np.array(see) - P[0]) @ n < 0: n = -n; T = [t[::-1] for t in T]
    e = nrm(P[1] - P[0]); f = np.cross(n, e); L = np.stack([(P - P[0]) @ e, (P - P[0]) @ f], 1); k.add(P, np.tile(n, (len(P), 1)), np.array(uv, float) if uv is not None else L + k.rng.random(2) * 3, T, mat, L, lm)
def flat(k, ring, y, mat, lm=6, holes=(), uvturn=0, off=(0, 0)):
    """a floor over any outline (x, z), with holes; its picture lies in the frame's own metres (turned by uvturn degrees)"""
    import mapbox_earcut as E
    R = [np.asarray(ring, float), *[np.asarray(h, float) for h in holes]]; p = np.concatenate(R); T = E.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int); P = np.stack([p[:, 0], np.full(len(p), y), p[:, 1]], 1); a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; s = np.cross(b - a, c - a)[:, 1]; T[s < 0] = T[s < 0][:, ::-1]; t = math.radians(uvturn); U = np.stack([p[:, 0] * math.cos(t) - p[:, 1] * math.sin(t), -(p[:, 0] * math.sin(t) + p[:, 1] * math.cos(t))], 1) + off; k.add(P, np.tile([0, 1., 0], (len(P), 1)), U, T, mat, p, lm)
def gable(k, x0, z0, x1, z1, y, h, mat='clay', along='x', over=.35, wall=None, th=.08, lm=8, under='mt#6a5a50', ulm=0):
    """a pitched roof over a rectangle; along: the way its ridge runs"""
    o = over
    if along == 'x': m = (z0 + z1) / 2; e = h * (1 + 2 * o / (z1 - z0)) - h; A = [(x0 - o, y - e, z0 - o), (x1 + o, y - e, z0 - o), (x1 + o, y + h, m), (x0 - o, y + h, m)]; B = [(x1 + o, y - e, z1 + o), (x0 - o, y - e, z1 + o), (x0 - o, y + h, m), (x1 + o, y + h, m)]; ends = [((x0, y, z0), (x0, y, z1), (x0, y + h, m), (-9, 0, 0)), ((x1, y, z0), (x1, y, z1), (x1, y + h, m), (9, 0, 0))]
    else: m = (x0 + x1) / 2; e = h * (1 + 2 * o / (x1 - x0)) - h; A = [(x0 - o, y - e, z1 + o), (x0 - o, y - e, z0 - o), (m, y + h, z0 - o), (m, y + h, z1 + o)]; B = [(x1 + o, y - e, z0 - o), (x1 + o, y - e, z1 + o), (m, y + h, z1 + o), (m, y + h, z0 - o)]; ends = [((x0, y, z0), (x1, y, z0), (m, y + h, z0), (0, 0, -9)), ((x0, y, z1), (x1, y, z1), (m, y + h, z1), (0, 0, 9))]
    up = np.array([(x0 + x1) / 2, y + h + 30, (z0 + z1) / 2])
    for q in (A, B): skin(k, q, None, up, mat, lm); skin(k, [np.array(p) - [0, th, 0] for p in q], None, up - [0, 80, 0], under, ulm)
    if wall:
        for a, b, c, s in ends: skin(k, [a, b, c], None, np.array(c) + s, wall, lm)
def block(k, x0, z0, x1, z1, y0, y1, wall='stucco#d9d3c4', roof='concrete', lm=3, faces='NSEW', par=0., rlm=2):
    """a plain house: walls and a flat roof with its low wall"""
    for f in faces:
        a = dict(N=((x1, z0), (x0, z0)), S=((x0, z1), (x1, z1)), E=((x1, z1), (x1, z0)), W=((x0, z0), (x0, z1)))[f]; (ax, az), (bx, bz) = a; L = math.hypot(bx - ax, bz - az); k.panel((ax, y0, az), ((bx - ax) / L, 0, (bz - az) / L), (0, 1, 0), L, y1 + par - y0, wall, lm=lm)
    if roof: k.quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), roof, lm=rlm)
    if par:
        t = .12
        for q in ((x0, z0, x1, z0 + t), (x0, z1 - t, x1, z1), (x0, z0 + t, x0 + t, z1 - t), (x1 - t, z0 + t, x1, z1 - t)): k.box(q[0], y1, q[1], q[2], y1 + par, q[3], wall, skip='y', lm=0)
def rail(k, a, b, y, h=1., n=None, mat='pl#d8d8d2', bars=4, r=.018, y0=None):
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); n = n or max(1, int(round(L / 1.4)))
    for i in range(n + 1): p = a + (b - a) * i / n; k.cyl(tuple(p), tuple(p + [0, h, 0]), r * 1.15, mat, n=6)
    for j in range(bars): y_ = h * (j + 1) / bars; k.cyl(tuple(a + [0, y_, 0]), tuple(b + [0, y_, 0]), r, mat, n=6)
def bars(k, a, b, y0, y1, step=.12, mat='mt#2f4a3c', r=.008, tops=True):
    """an iron railing: a rail below and above, thin uprights between"""
    a, b = np.array([a[0], 0, a[1]], float), np.array([b[0], 0, b[1]], float); L = np.linalg.norm(b - a); n = max(2, int(round(L / step)))
    for y in (y0 + .03, y1): k.cyl(tuple(a + [0, y, 0]), tuple(b + [0, y, 0]), r * 1.8, mat, n=5)
    for i in range(n + 1): p = a + (b - a) * i / n; k.cyl(tuple(p + [0, y0, 0]), tuple(p + [0, y1, 0]), r, mat, n=4, caps=False)
def balus(k, a, b, y, h=.75, mat='mt#d9d2c2', step=.24, th=.16, n_=7):
    """a row of turned stone balusters under a rail"""
    a, b = np.array([a[0], y, a[1]], float), np.array([b[0], y, b[1]], float); L = np.linalg.norm(b - a); d = (b - a) / L; ry = -np.degrees(np.arctan2(d[2], d[0]))
    with k.at(*a, ry=ry):
        k.box(0, 0, -th / 2, L, .08, th / 2, mat, lm=0); k.box(0, h - .1, -th / 2 - .02, L, h, th / 2 + .02, mat, lm=0)
        for i in range(int(L / step)):
            with k.at((i + .5) * L / int(L / step), .08, 0): k.lathe([(.05, 0), (.05, .04), (.028, .1), (.06, (h - .18) * .45), (.03, (h - .18) * .85), (.05, h - .18)], mat, n_)
# ── on a wall's own plane: x along it, y up, z out of it ──
def wall(k, L, H, mat, holes=(), lm=8, depth=.12, reveal=None, y0=0, back=None):
    """a wall from (0, y0) to (L, H), with holes (x0, y0, x1, y1) as deep as `depth`"""
    k.panel((0, y0, 0), (1, 0, 0), (0, 1, 0), L, H - y0, mat, [(h[0], h[1] - y0, h[2], h[3] - y0) for h in holes], lm=lm); r = reveal or mat
    for x0, a, x1, b in holes:
        k.quad((x0, a, 0), (x0, a, -depth), (x0, b, -depth), (x0, b, 0), r, lm=4) if 0 else skin(k, [(x0, a, 0), (x0, a, -depth), (x0, b, -depth), (x0, b, 0)], None, (x0 + 9, a, 0), r, 8); skin(k, [(x1, a, 0), (x1, a, -depth), (x1, b, -depth), (x1, b, 0)], None, (x1 - 9, a, 0), r, 8); skin(k, [(x0, b, 0), (x1, b, 0), (x1, b, -depth), (x0, b, -depth)], None, (x0, b - 9, 0), r, 8)
        if a > y0 + .02: skin(k, [(x0, a, 0), (x1, a, 0), (x1, a, -depth), (x0, a, -depth)], None, (x0, a + 9, 0), r, 8)
def frame(k, x0, y0, x1, y1, z, w, mat, d=.05, sill=True):
    k.box(x0, y0, z - d, x0 + w, y1, z, mat, lm=0); k.box(x1 - w, y0, z - d, x1, y1, z, mat, lm=0); k.box(x0 + w, y1 - w, z - d, x1 - w, y1, z, mat, lm=0)
    if sill: k.box(x0 + w, y0, z - d, x1 - w, y0 + w, z, mat, lm=0)
GL = 'gl#2a3236'
def window(k, x0, y0, x1, y1, z=-.09, n=2, rows=1, mat='pl#d9dcd8', glass=GL, w=.05, grille=None, sill=None):
    """a window in its hole: panes behind a frame; grille: iron before it"""
    k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), glass, lm=6); frame(k, x0, y0, x1, y1, z + .03, w, mat)
    for i in range(1, n): x = x0 + (x1 - x0) * i / n; k.box(x - w * .5, y0 + w, z, x + w * .5, y1 - w, z + .028, mat, lm=0)
    for j in range(1, rows): y = y0 + (y1 - y0) * j / rows; k.box(x0 + w, y - w * .4, z, x1 - w, y + w * .4, z + .025, mat, lm=0)
    if grille:
        for i in range(int((x1 - x0) / .13) + 1): x = x0 + (x1 - x0) * (i + .5) / (int((x1 - x0) / .13) + 1); k.cyl((x, y0, z + .07), (x, y1, z + .07), .007, grille, n=4, caps=False)
        for y in (y0 + (y1 - y0) * .25, y0 + (y1 - y0) * .75): k.box(x0, y - .01, z + .06, x1, y + .01, z + .08, grille, lm=0)
    if sill: k.box(x0 - .08, y0 - .07, -.02, x1 + .08, y0, .07, sill, lm=6)
def leaf(k, w, h, mat, panels=3, glass=0, t=.035, gmat=GL, lm=10, deep=None, lean=False):
    """a door's or shutter's leaf from its hinge (0, 0), out along x, seen from both sides; the upper `glass` panels are panes; lean: its beads without the faces nobody sees"""
    k.box(0, 0, -t / 2, w, h, t / 2, mat, lm=lm); m = .07 * min(1, w / .5); hs = (h - m) / panels
    for j in range(panels):
        a, b = m + j * hs, (j + 1) * hs; pm = gmat if j >= panels - glass else deep or mat
        for s in (1, -1):
            z = s * (t / 2 + .002)
            P = [(m, a, z), (w - m, a, z), (w - m, b, z), (m, b, z)]; k.quad(*(P if s > 0 else [P[1], P[0], P[3], P[2]]), pm, lm=8 if j >= panels - glass else 0)
            for q, e in (((m, a, w - m, a + .012), 'xXy'), ((m, b - .012, w - m, b), 'xXY'), ((m, a, m + .012, b), 'yYx'), ((w - m - .012, a, w - m, b), 'yYX')): k.box(q[0], q[1], min(z, z + s * .008), q[2], q[3], max(z, z + s * .008), mat, lm=0, skip=e + ('z' if s > 0 else 'Z') if lean else '')
def roll(k, x0, y0, x1, y1, z=-.05, col='#c9ccca', box=.22, lm=10):
    """a roller shutter drawn down to y0, its housing over it"""
    k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'roller' + col, lm=lm)
    if box: k.box(x0 - .04, y1, z - .02, x1 + .04, y1 + box, z + .22, 'pl#b9bcba', r=.02, lm=8)
def xepgate(k, x0, y0, x1, y1, z=-.05, open_=0., lm=10, col=''):
    """a folding iron gate; open_: how much of it is pushed together at either side"""
    if open_ <= 0: k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), 'xep' + col, lm=lm)
    else:
        w = (x1 - x0) * .10
        for a in (x0, x1 - w): [k.box(a + w * i / 5, y0, z - .05, a + w * (i + .55) / 5, y1, z + .03, 'pl' + (col or '#8f9294'), lm=0) for i in range(5)]
def awning(k, x0, x1, y, out, drop, mat='awn', post=None, hem=.18, z=0., wave=.0, n=6, tile=None):
    """a cloth on two arms: from the wall at height y, `out` metres before it and `drop` lower"""
    f = lambda u, v: np.array([x0 + (x1 - x0) * u, y - drop * v - wave * np.sin(np.pi * v) * np.sin(np.pi * np.clip(u, 0, 1) * n) ** 2, z + out * v]); u_ = None
    k.sheet(f, max(2, int((x1 - x0) / .6)), 3, mat, two=False, uv=None, lm=8)
    if hem: k.sheet(lambda u, v: np.array([x0 + (x1 - x0) * u, y - drop - hem * v + .015 * np.sin(u * (x1 - x0) * 9), z + out + .01 + 0 * u]), max(4, int((x1 - x0) / .2)), 1, mat, lm=6)
    for x in (x0 + .05, x1 - .05): k.cyl((x, y - .02, z), (x, y - drop - .02, z + out), .016, 'me#8f9294', n=6); k.cyl((x, y - drop - .55, z), (x, y - drop * .7 - .04, z + out * .7), .012, 'me#8f9294', n=5)
    k.cyl((x0, y - drop, z + out), (x1, y - drop, z + out), .018, 'me#8f9294', n=6)
def wires(k, a, b, n=9, sag=.7, r=.012, spread=.16, seed=1, mat='mt#17181a'):
    """a bundle of cables between two points"""
    g = np.random.default_rng(seed); a, b = np.array(a, float), np.array(b, float)
    for i in range(n): o = g.normal(0, spread / 2, 3) * [.6, 1, .6]; wire(k, a + o * .3, b + g.normal(0, spread / 2, 3) * .3, sag * g.uniform(.75, 1.35), r * g.uniform(.6, 1.5), 9, mat)
def slope(k, P, mat, lm=8, th=.03, under='mt#8a8a86', see=(0, 99, 0)):
    """a sheet of tin over four corners"""
    P = [np.array(p, float) for p in P]; c = sum(P) / 4; skin(k, P, None, c + np.array(see), mat, lm); skin(k, [p - [0, th, 0] for p in P], None, c - np.array(see), under, max(2, lm * .7))
    if abs(see[1]) > 9: [skin(k, [p, q, q - [0, th, 0], p - [0, th, 0]], None, (p + q) / 2 + ((p + q) / 2 - c) * 9, under, 0) for p, q in zip(P, P[1:] + P[:1])]                 # (its edge: without it one looks in between the two)
def meters(k, n=2, mat='pl#d8d4c4'):
    """electricity meters in their boxes, on a wall behind"""
    for i in range(n): k.box(i * .34, 0, 0, i * .34 + .3, .42, .16, mat, r=.01, lm=8); k.box(i * .34 + .06, .16, .161, i * .34 + .24, .34, .165, 'gl#4a5558', lm=0)
def stool(k, col='#b8322a', h=.26): k.box(-.14, h - .03, -.14, .14, h, .14, 'pl' + col, r=.01, lm=0); [k.box(x - .02, 0, z - .02, x + .02, h - .03, z + .02, 'pl' + col, lm=0) for x in (-.11, .11) for z in (-.11, .11)]
def table(k, w=.6, d=.5, h=.5, top='pl#b5502e', leg='mt#6a5a4a'): k.box(-w / 2, h - .03, -d / 2, w / 2, h, d / 2, top, r=.006, lm=10); [k.cyl((x, 0, z), (x * .8, h - .03, z * .8), .014, leg, n=5) for x in (-w * .42, w * .42) for z in (-d * .42, d * .42)]
def local(x, z, head):
    """a frame at (x, z) whose +z looks toward a heading of the frame (0: north = -z, 90: east = +x)"""
    return dict(x=x, y=G0, z=z, ry=180 - head)

def slamp(k, x, y, z, dx, dz, r=1.2, col='gl#35a554', old=False):
    """a street lamp's arm and head, from a post at (x, z), its light named 'street'"""
    n = math.hypot(dx, dz); dx, dz = dx / n, dz / n; k.tube([(x, y - .5, z), (x + dx * r * .4, y - .08, z + dz * r * .4), (x + dx * r, y, z + dz * r)], .024, 'me#8a8c90', n=5); hx_, hz = x + dx * (r + .28), z + dz * (r + .28)
    if old: k.lathe if 0 else None; ell(k, (hx_ - dx * .1, y - .02, hz - dz * .1), (.17, .07, .17), 'mt#6a7a74', 10, 4); ell(k, (hx_ - dx * .1, y - .10, hz - dz * .1), (.055, .07, .055), 'streetl', 8, 6); k.lamp('street', 0, (hx_ - dx * .1, y - .12, hz - dz * .1), r=.085); return
    k.tube([(x + dx * (r - .1), y, z + dz * (r - .1)), (x + dx * (r + .28), y + .03, z + dz * (r + .28)), (x + dx * (r + .62), y + .02, z + dz * (r + .62))], (.05, .10, .06), col, n=7); ell(k, (hx_, y - .07, hz), (.13, .05, .13), 'streetl', 9, 5); k.lamp('street', 0, (hx_, y - .13, hz), r=.12)
