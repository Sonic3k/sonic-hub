"""The observatory: two wings with a dome at each end, the hall in the middle with its eight-sided copper roof, the great dome and the promenade round it, the stairs that wind up to the roof. Every measure from plan.py."""
import math, numpy as np
from kit import Kit, nrm, rot
import plan as P
from plan import *
from shapely.geometry import Polygon, box as Box
MIR = np.diag([-1., 1, 1, 1]); MIR[0, 3] = 2 * AX                              # the west half: the east half in a glass
MIRD = MIR.copy(); MIRD[0, 3] = 2 * GD[0]                                      # (and round the great dome's own middle)
def q(g, x0, y0, x1, y1, z, mat, v0=None, u0=None, lm=None):
    """an upright piece of the front, its picture held to heights: v0 the height where the picture begins"""
    g.panel((x0, y0, z), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, mat, lm=lm, uv0=(x0 if u0 is None else x0 - u0, y0 if v0 is None else y0 - v0), step=None)
def front(g, L, wins, y0, sill, head=HEAD, first=.0, strips=True, ends=(True, True), sunk=.28, till=None):
    """a wing's front, seen from outside: x 0…L, its face z 0. wins: the middles of its windows; first: where the first of the ribbed strips stands"""
    wins = sorted(wins); W, S = WIN, .36; edge = [0.] + [e for w in wins for e in (w - W - S, w + W + S)] + [L]; yt = SHADE[1]
    for a, b in zip(edge[::2], edge[1::2]):                                        # the coursed pieces between the windows
        if b - a > .05:
            q(g, a, y0, b, yt, 0, 'wall54', v0=6.07 - 2.16 * 3)
            for x, w_, m in ((a, .030, 'slotl'), (b - .038, .038, 'slot')):                # (each block of stone stops a finger short of the pilaster: 1583, 1585)
                if .02 < x < L - .06: g.quad((x, y0 + .34, .003), (x + w_, y0 + .34, .003), (x + w_, yt - .02, .003), (x, yt - .02, .003), m, lm=0)
    g.box(0, y0 - .3, -.05, L, y0 + .34, .055, 'white', skip='zy', lm=8)
    for w in wins:
        x0, x1 = w - W, w + W; zg = -sunk - .10
        for s in (-1, 1):                                                          # the flat pilasters and their caps
            a, b = sorted((w + s * W, w + s * (W + S))); g.box(a, y0, -.02, b, SHADE[0] - .02, .035, 'white', skip='z', lm=10)
            for k, (h0, h1, out) in enumerate(((5.95, 6.00, .05), (6.00, 6.12, .04), (6.12, 6.17, .06), (6.17, 6.29, .05), (6.29, 6.35, .075))): g.box(a - (out - .035), h0, -.02, b + (out - .035), h1, out, 'white', skip='z', lm=0)
            e = w + s * W; f = (lambda *p: g.quad(*p, 'white', lm=10)); z0, z1 = (0., zg) if s < 0 else (zg, 0.)
            f((e, sill, z0), (e, sill, z1), (e, yt, z1), (e, yt, z0))                # the side of the recess
        q(g, x0, head, x1, SHADE[0] + .02, -sunk, 'wall', lm=12); q(g, x0, SHADE[0] + .02, x1, yt, -sunk, 'wall', lm=14); g.quad((x0, yt, -sunk), (x1, yt, -sunk), (x1, yt, 0), (x0, yt, 0), 'white', lm=10)
        g.picture((x0, SHADE[0] + .05, -sunk + .004), (x1, SHADE[0] + .05, -sunk + .004), (x1, yt, -sunk + .004), (x0, yt, -sunk + .004), 'flutes', lm=14)
        g.box(x0, SHADE[0], -sunk, x1, SHADE[0] + .05, -sunk + .045, 'white', skip='z', lm=0)
        g.quad((x0, head, zg), (x1, head, zg), (x1, head, -sunk), (x0, head, -sunk), 'white', lm=10); g.picture((x0, sill, zg), (x1, sill, zg), (x1, head, zg), (x0, head, zg), 'window', lm=12)
        g.box(x0, y0, zg, x1, sill, .02, 'white', skip='zyxX', lm=10)
    belt(g, L, first, strips, till=till)
def belt(g, L, first=0., strips=True, x0=0., z=0., top=True, key=True, till=None):
    """from the windows' heads up: the running key, a string course, the ribbed strips, the teeth, the cornice and the coping"""
    E_ = L if till is None else till                                                 # (till: where something stands before the wall from there on: its light ends there too, or the dark behind it would creep out)
    q(g, x0, SHADE[1], E_, 7.05, z, 'wall')
    if key: q(g, x0 + .06, KEY[0], E_ - (.06 if till is None else 0), KEY[1], z + .004, 'key', v0=KEY[0], lm=8)
    g.box(x0, 7.05, z - .02, L, 7.15, z + .030, 'white', skip='z', lm=8); q(g, x0, 7.15, E_, 8.15, z, 'wall'); q(g, x0, 8.15, E_, 8.30, z + .012, 'teeth', v0=8.15, lm=8)
    if strips:
        for k in range(200):
            c = first + k * STRIP
            if c > L - .1: break
            if c < x0 + .1: continue
            for i in (-1, 0, 1): g.box(c + i * .062 - .025, 7.15, z - .01, c + i * .062 + .025, 8.14, z + .030, 'white', skip='zyY', lm=0); g.box(c + i * .062 - .025, 6.94, z, c + i * .062 + .025, 7.05, z + .050, 'white', skip='zY', lm=0)
    g.box(x0, 8.30, z - .02, L, 8.55, z + .095, 'white', skip='z', lm=10); g.quad((x0, 8.542, z + .102), (L, 8.542, z + .102), (L, 8.560, z + .102), (x0, 8.560, z + .102), 'slotl', lm=0)          # (a joint under the cope, dark, along the whole front)
    if top: g.box(x0, 8.55, z - PT, L, COPE, z + .10, 'white', r=.02, lm=10, mats=TOP); g.box(x0, ROOF, z - PT + .05 - .17, L, ROOF + .16, z - PT + .03, 'white', skip='yz' if 0 else 'yZ', lm=9); g.box(x0, 8.485, z - PT + .004, L, 8.56, z - .3, 'white', skip='yY', lm=8); g.quad((x0, 8.485, z - PT + .004), (L, 8.485, z - PT + .004), (L, 8.485, z - PT + .02), (x0, 8.485, z - PT + .02), 'slot', lm=0); g.quad((L, 8.468, z - PT + .012), (x0, 8.468, z - PT + .012), (x0, 8.486, z - PT + .012), (L, 8.486, z - PT + .012), 'slotl', lm=0); q_in(g, x0, L, z - PT + .016)      # (1596, 1607, 1616: a cope a hand high on the roof's side, over a wall that stands back a little, a low step at its foot)
TOP = {'Y': 'cope', 'z': 'cope'}                                                # a parapet's cope: beige cement on top and toward the roof (1616, 1617), white toward the lawns
def q_in(g, x0, x1, z): g.panel((x1, ROOF, z), (-1, 0, 0), (0, 1, 0), x1 - x0, 8.55 - ROOF, 'walli', lm=10)          # the parapet's inner side
def cylwall(g, c, r, b0, b1, y0, y1, mat, n=None, inside=False, lm=10, uv=None, v0=0.):
    """an upright wall on a circle about c from bearing b0 to b1 (degrees, clockwise), seen from outside (or from inside)"""
    n = n or max(2, int(abs(b1 - b0) / 5)); b = np.radians(np.linspace(b0, b1, n + 1)); X = np.stack([c[0] + r * np.sin(b), c[1] - r * np.cos(b)], 1); N = np.stack([np.sin(b), np.zeros(n + 1), -np.cos(b)], 1) * (-1 if inside else 1); s = r * (b - b[0]); Y0, Y1 = (np.broadcast_to(np.asarray(v, float), (n + 1,)) for v in (y0, y1))
    Pt = np.concatenate([np.stack([X[:, 0], Y0, X[:, 1]], 1), np.stack([X[:, 0], Y1, X[:, 1]], 1)]); L = np.concatenate([np.stack([s, Y0], 1), np.stack([s, Y1], 1)]); T = [t for i in range(n) for t in ([i, n + 2 + i, i + 1], [i, n + 1 + i, n + 2 + i])]; T = np.array(T); U = L - [0, v0]; k = int(np.argmax(Y1 - Y0)) if np.ndim(y1) or np.ndim(y0) else 0; k = min(k, n - 1); t = T[2 * k]; T = T if np.cross(Pt[t[1]] - Pt[t[0]], Pt[t[2]] - Pt[t[0]]) @ N[k] > 0 else T[:, ::-1]
    g.add(Pt, np.concatenate([N, N]), U, T, mat, L, lm)
def ringtop(g, c, r0, r1, b0, b1, y, mat, n=None, up=True, lm=8, uv=True):
    n = n or max(2, int(abs(b1 - b0) / 5)); b = np.radians(np.linspace(b0, b1, n + 1)); Y = np.broadcast_to(np.asarray(y, float), (n + 1,)); A, B = (np.stack([c[0] + r * np.sin(b), Y, c[1] - r * np.cos(b)], 1) for r in (r0, r1)); Pt = np.concatenate([A, B]); T = np.array([t for i in range(n) for t in ([i, i + 1, n + 2 + i], [i, n + 2 + i, n + 1 + i])]); nn = np.cross(Pt[T[0, 1]] - Pt[T[0, 0]], Pt[T[0, 2]] - Pt[T[0, 0]])[1] > 0; T = T if nn == up else T[:, ::-1]
    s = (b - b[0]) * (r0 + r1) / 2; L = np.concatenate([np.stack([s, np.zeros(n + 1)], 1), np.stack([s, np.full(n + 1, abs(r1 - r0))], 1)]); g.add(Pt, np.tile([0, 1. if up else -1., 0], (2 * n + 2, 1)), Pt[:, [0, 2]], T, mat, L, lm)
def ringwall(g, c, r0, r1, b0, b1, y0, y1, mat, lm=10, n=None, ends=True, bottom=False, cap=None):
    """a wall that bends: its two faces, its top, its ends"""
    cylwall(g, c, r1, b0, b1, y0, y1, mat, n, False, lm); cylwall(g, c, r0, b0, b1, y0, y1, mat, n, True, lm); ringtop(g, c, r0, r1, b0, b1, y1, cap or mat, n, True, lm)
    if ends:
        for b, s in ((b0, -1), (b1, 1)):
            a, d = polar(b, r0, c), polar(b, r1, c); lo, hi = (y0, y1) if np.ndim(y1) == 0 and np.ndim(y0) == 0 else ((np.ravel(y0)[0 if s < 0 else -1]), (np.ravel(y1)[0 if s < 0 else -1])); k = [(a[0], lo, a[1]), (d[0], lo, d[1]), (d[0], hi, d[1]), (a[0], hi, a[1])]; k = k if s > 0 else [k[1], k[0], k[3], k[2]]; g.quad(*k, mat, lm=lm)
# ── the pieces ──
def door(g, w):
    """the door under the grille of the wing's third window: two dark leaves of two panes each, a strip of grille left beside them (1583)"""
    x0, x1, z = w - WIN + .27, w + WIN, -.38; y0, y1 = TERR, 3.76; g.box(w - WIN, y0, z - .06, w + WIN, y0 + .02, .05, 'step', lm=0); g.box(x0 - .05, y0, z, x0, y1, z + .10, 'bronze', skip='z', lm=0); g.box(w - WIN, y1, z, x1, y1 + .07, z + .10, 'bronze', skip='z', lm=0); g.quad((x0, y0, z + .035), (x1, y0, z + .035), (x1, y1, z + .035), (x0, y1, z + .035), 'glass', lm=0); m = (x0 + x1) / 2
    for a, b in ((x0, m - .005), (m + .005, x1)):
        g.box(a, y0, z + .02, a + .085, y1, z + .075, 'leaf', skip='z', lm=0); g.box(b - .085, y0, z + .02, b, y1, z + .075, 'leaf', skip='z', lm=0)
        for h0, h1 in ((y0, y0 + .20), (y0 + .82, y0 + .95), (y1 - .11, y1)): g.box(a, h0, z + .02, b, h1, z + .073, 'leaf', skip='z', lm=0)
    g.picture((w - WIN, y0 + .02, z + .01), (x0 - .05, y0 + .02, z + .01), (x0 - .05, y1, z + .01), (w - WIN, y1, z + .01), 'grille1', lm=0)
def wing(g):
    """the east wing; the west one is this in a glass"""
    # south: over the terrace
    L = XE - XM
    with g.at(XM, 0, ZS): front(g, L, [w - XM for w in SOUTH], TERR, TERR + .38, first=16.0 - XM, till=25.84 - XM); door(g, SOUTH[2] - XM)
    e0, e1 = SOUTH[1] + WIN + .36, SOUTH[2] - WIN - .36; k = lambda t: e0 + (e1 - e0) * t
    g.box(k(.41), 2.79, ZS, k(.76), 3.30, ZS + .022, 'plate', skip='z', lm=0); g.box(k(.63), TERR, ZS + .07, k(.92), TERR + .13, ZS + .30, 'louvre', r=.02, lm=0)          # (left blank)
    a = 8.75; z = ZS; g.box(a, 6.3, z - PT + .016, XM + .02, 8.56, z - .02, 'wall', skip='yYX', lm=10); g.box(a, 8.55, z - PT, XM, COPE, z + .10, 'white', r=.02, lm=10, mats=TOP); g.box(a, ROOF, z - PT - .12, XM, ROOF + .16, z - PT + .06, 'white', skip='yZ', lm=9); g.box(a, 8.485, z - PT + .004, XM, 8.56, z - .3, 'white', skip='yY', lm=8)          # the same parapet runs on over the metal roofs of the middle block (1615, 1616)
    # the balcony of the parapet, over its last stretch and round to the stairs
    a, b = 25.84, 31.0; z = ZB
    with g.at(0, 0, z):
        q(g, a, 6.33, b, 7.05, 0, 'wall'); q(g, a + .3, KEY[0], b - .3, KEY[1], .004, 'key', v0=KEY[0], lm=8); g.box(a, 7.05, -.02, b, 7.15, .055, 'white', skip='z', lm=8); q(g, a, 7.15, b, 8.15, 0, 'wall'); q(g, a, 8.15, b, 8.30, .012, 'teeth', v0=8.15, lm=8); g.box(a, 8.30, -.02, b, 8.55, .095, 'white', skip='z', lm=10); g.box(a - .1, 8.55, -.62, b + .1, COPE, .11, 'white', r=.02, lm=10, mats=TOP); g.panel((b, ROOF, -.60), (-1, 0, 0), (0, 1, 0), b - a, 8.55 - ROOF, 'wall', lm=10)
        for c in (25.96, 27.62, 29.30, 30.88):
            for i in (-1, 0, 1): g.box(c + i * .062 - .025, 7.15, -.01, c + i * .062 + .025, 8.14, .030, 'white', skip='zyY', lm=0); g.box(c + i * .062 - .025, 6.94, 0, c + i * .062 + .025, 7.05, .050, 'white', skip='zY', lm=0)
        g.quad((a, 6.33, -.5), (b, 6.33, -.5), (b, 6.33, 0), (a, 6.33, 0), 'white', lm=8); g.panel((a, 6.33, -.5), (0, 0, 1), (0, 1, 0), .5, 8.55 - 6.33, 'wall', lm=10); g.panel((b, 6.33, 0), (0, 0, -1), (0, 1, 0), .62, 8.55 - 6.33, 'wall', lm=10)
    # north: over the lawn. It runs from the front pavilion's side to the round end
    x0 = PAV[1][1]; L = XE - x0
    with g.at(XE, 0, ZN, ry=180): front(g, L, [XE - w for w in NORTH], .30, 2.32, head=5.16, first=.62)
    zr = DOMES['e'][1] - math.sqrt(DW ** 2 - (XE - DOMES['e'][0]) ** 2) + .02; g.panel((XE, -.6, zr), (0, 0, -1), (0, 1, 0), zr - ZN, ROOF + .6, 'wall54', lm=10, uv0=(0, -.6 - (6.07 - 2.16 * 4))); g.panel((XE, ROOF, ZN + PT), (0, 0, -1), (0, 1, 0), PT, 8.55 - ROOF, 'wall', lm=10)          # (it goes round the corner to the dome's wall, and its parapet with it)
    g.box(XE - PT, ROOF, ZN + PT - .02, XE, 8.55, zr, 'wall', skip='yYz', lm=10); g.box(XE - PT - .02, 8.55, ZN + .3, XE + .10, COPE, zr, 'white', r=.02, lm=10, mats=TOP)
    zs = DOMES['e'][1] + math.sqrt(DW ** 2 - (XE - DOMES['e'][0]) ** 2) - .02; g.panel((XE, TERR - .2, ZS), (0, 0, -1), (0, 1, 0), ZS - zs, 6.35 - TERR + .2, 'wall54', lm=10, uv0=(0, TERR - .2 - (6.07 - 2.16 * 4)))
    g.box(8.70, ROOF, ZN + .02, x0 + .05, 8.55, ZN + PT - .016, 'walli', skip='yY', lm=8); g.box(8.70, 8.55, ZN - .02, x0 + .02, COPE, ZN + PT, 'white', lm=8, mats={'Y': 'cope', 'Z': 'cope'})          # (its parapet meets the pavilion's)
    # the wall's flat end strip beside the round, and the wing's roof
    g.box(XE - .26, TERR, ZS - .3, XE, 6.33, ZS + .05, 'white', skip='zYy', lm=10); roof = [(x0, ZN + .8), (XE, ZN + .8), (XE, ZS - .8), (HALL[2] + .2, ZS - .8), (HALL[2] + .2, ZP + .8), (x0, ZP + .8)]
    g.panel((HALL[2], ROOF, ZS - .56), (1, 0, 0), (0, 0, -1), 24.6 - HALL[2], ZS - ZN - 1.12, 'roofing', lm=8, uv0=(0, 0))
def endround(g, side='e'):
    """a side dome, the wall it stands on, the stairs that wind up round it (built as the east one)"""
    c = DOMES['e']; r0, r1, r2 = STAIR; b0, b1 = 14., 166.
    # the wall under the dome: from the ground where it is seen, white, coursed; over the roof a plain band
    cylwall(g, c, DW, -34, 176, -.6, 6.35, 'wall54', 42, v0=6.07 - 2.16 * 4); cylwall(g, c, DW + .02, 0, 360, 6.35, 9.30, 'wall', 72); ringtop(g, c, DW - .4, DW + .12, 0, 360, 9.50, 'white', 72); cylwall(g, c, DW + .12, 0, 360, 9.30, 9.50, 'white', 72, lm=0); ringtop(g, c, DW, DW + .12, 0, 360, 9.30, 'white', 72, up=False, lm=0)
    from shapely.geometry import Point, Polygon, box as Box                         # the roof round it, as far as the wing's walls reach and no further (it stood out before the south front, and threw a shade on the frieze)
    F = Point(c).buffer(7.4, 48).difference(Point(c).buffer(DW - .02, 48)).intersection(Box(20., ZN + .25, 31., ZS - .05)).difference(Polygon([c] + [polar(b_, 14., c) for b_ in np.linspace(14, 166, 20)])).difference(Box(XE, -9., 40., c[1]))
    for o in (F.geoms if hasattr(F, 'geoms') else [F]):
        if o.area > .05: g.extrude(list(o.exterior.coords)[:-1], ROOF - .02, ROOF, 'roofing', lm=8)
    F = F.intersection(Box(XE - .3, c[1], 31., ZS - .01))                           # (under it, beside the stairs' head, the balcony's floor: 1583)
    for o in (F.geoms if hasattr(F, 'geoms') else [F]):
        if o.area > .05: g.extrude(list(o.exterior.coords)[:-1], 6.33, ROOF - .02, 'white', top=False, bottom=True, lm=8)
    # the dome: a belt with its brackets, laps of copper, the shutter's two ribs
    with g.at(c[0], DY, c[1]):
        g.lathe([(4.98, -2.62), (4.98, -2.0)], 'skin', 72); g.lathe([(4.98, -2.0), (5.10, -1.95), (5.10, -1.72), (5.02, -1.68), (5.02, -.98), (5.12, -.94), (5.12, -.80), (4.93, -.76)], 'belt', 72, sharp=(1, 2, 3, 4, 5, 6)); rows = [(4.93, -.76), (4.84, -.35)] + [(max(1e-4, DR * math.cos(math.radians(t))), DR * math.sin(math.radians(t))) for t in np.linspace(0, 90, 31)]
        was = g.rng
        for i, j, c_ in ((0, 2, (.86, .72, .76)), (2, 10, (.90, .76, .78)), (10, 18, (.95, .94, .92)), (18, 26, (.82, 1.14, 1.08)), (26, 32, (.74, 1.24, 1.14))):          # (each zone a whole number of laps: they go on over its edges)
            g.rng = np.random.default_rng(5)
            with g.tinted(*c_): g.lathe(rows[i:j + 1], 'skin', 72)
        g.rng = was
        for k in range(16):
            with g.at(ry=k * 22.5): g.box(4.98, -1.78, -.21, 5.22, -.84, .21, 'belt', lm=0); g.box(5.0, -1.98, -.15, 5.18, -1.78, .15, 'belt', lm=0)
        for k in range(16):
            with g.at(ry=k * 22.5 + 11.25): g.box(4.98, -1.60, -.62, 5.08, -1.06, .62, 'belt', lm=0)
        with g.at(ry=140 if side == 'e' else 40):                                    # the slit: two ribs from the belt over the crown, the leaves between them
            for s in (-1, 1): t = np.radians(np.linspace(4, 104, 22)); W = .93 * s; R0, R1 = DR - .05, DR + .20; A = [np.stack([r * np.cos(t), r * np.sin(t), np.full(22, z)], 1) for r, z in ((R0, W - .07), (R1, W - .07), (R1, W + .07), (R0, W + .07))]; [g.net(np.stack([A[i], A[i + 1]]), 'belt', lm=0, two=True) for i in range(3)]
            t = np.radians(np.linspace(4, 104, 22)); g.net(np.stack([np.stack([(DR + .10) * np.cos(t), (DR + .10) * np.sin(t), np.full(22, z)], 1) for z in (-.86, .86)]), 'skin', lm=0, two=True)
        if side == 'e':                                                             # (what stands off the crown towards the terrace, a slanting beam on a dark wedge: the shutter's end, 1583; the west dome's: in no picture)
            with g.at(.98, 4.34, 2.86, rz=20.5): g.box(-.82, -.14, -.34, .82, .14, .34, 'belt', r=.02, lm=0); g.box(.52, -.34, -.30, .98, -.20, .30, 'belt', lm=0)
            with g.at(1.08, 3.34, 2.70): g.box(-.55, 0, -.42, .72, .66, .42, 'belt', lm=0); g.box(-.10, .60, -.36, .52, .98, .36, 'belt', lm=0)
    # the stairs: 42 steps between the drum and their own wall
    n = 40; y = np.linspace(1.0, ROOF, n + 1)
    for k in range(n):
        a0, a1 = b0 + (b1 - b0) * k / n, b0 + (b1 - b0) * (k + 1) / n; ringtop(g, c, DW, r1, a0, a1, y[k + 1], 'step', 1, lm=6); p, s = polar(a0, DW, c), polar(a0, r1, c); g.quad((s[0], y[k], s[1]), (p[0], y[k], p[1]), (p[0], y[k + 1], p[1]), (s[0], y[k + 1], s[1]), 'step', lm=6)
    m = 30; b = np.linspace(b0, b1, m + 1); yy = 1.0 + (ROOF - 1.0) * (b - b0) / (b1 - b0); lo = np.maximum(.2, yy - .62); ringwall(g, c, r1, r2 + .10, b0, b1, lo, yy + 1.06, 'wall', n=m); a = np.radians(b); g.net(np.stack([np.stack([c[0] + r * np.sin(a), lo + .02, c[1] - r * np.cos(a)], 1) for r in (r2 + .10, DW)]), 'wall', lm=8); ringtop(g, c, r1, r2 + .10, b0, b1, lo, 'white', m, up=False, lm=0); ringtop(g, c, r1 - .05, r2 + .16, b0, b1, yy + 1.07, 'white', m); cylwall(g, c, r2 + .16, b0, b1, yy + .93, yy + 1.07, 'white', m, lm=0); cylwall(g, c, r1 - .05, b0, b1, yy + .93, yy + 1.07, 'white', m, True, lm=0)
    for b, y0, y1 in ((112., 3.1, 5.0), (150., 2.3, 4.4), (20., 3.4, 4.95)):               # small windows in the round (1583, 1537)
        with g.at(c[0], 0, c[1], ry=-b): g.box(-.42, y0 - .12, -DW - .03, .42, y1 + .12, -DW + .1, 'white', skip='Z', lm=0); g.quad((.30, y0, -DW - .035), (-.30, y0, -DW - .035), (-.30, y1, -DW - .035), (.30, y1, -DW - .035), 'window', [[0, .2], [.5, .2], [.5, .75], [0, .75]], 10)
def middle(g):
    """the hall, its copper roof, the two pavilions beside the way in, the way in"""
    x0, z0, x1, z1 = HALL; W = 'wall'; yr, yp = 9.50, 10.32
    for a, b, u, L in (((x1, z1), None, (-1, 0, 0), x1 - x0), ((x0, z1), None, (0, 0, -1), z1 - z0), ((x1, z0), None, (0, 0, 1), z1 - z0), ((x0, z0), None, (1, 0, 0), x1 - x0)):
        with g.at(a[0], 0, a[1], m=np.array([[u[0], 0, -u[2] * 0 + (u[2] if False else 0), 0], [0, 1, 0, 0], [u[2], 0, 0, 0], [0, 0, 0, 1.]]) if False else None): pass
    def side(px, pz, ry, L, y0):
        with g.at(px, 0, pz, ry=ry): g.panel((0, y0, 0), (1, 0, 0), (0, 1, 0), L, yp - .14 - y0, W, lm=10, uv0=(0, y0)); g.box(0, yp - .52, -.02, L, yp - .42, .05, 'white', skip='z', lm=0); g.box(-.06, yp - .14, -.5, L + .06, yp, .08, 'white', r=.015, lm=8); g.panel((L, yr, -.46), (-1, 0, 0), (0, 1, 0), L, yp - .14 - yr, W, lm=8)
    side(x0, z1, 0, x1 - x0, ROOF - .1); side(x1, z1, 90, z1 - z0, ROOF - .1); side(x1, z0, 180, x1 - x0, 7.4); side(x0, z0, 270, z1 - z0, ROOF - .1)
    g.panel((x0, yr, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, 'roofing', lm=6, uv0=(0, 0)); g.box(-8.0, ROOF, 11.3, -4.6, 11.7, 13.6, W, lm=8, r=.02); g.box(-8.1, 11.7, 11.2, -4.5, 11.85, 13.7, 'white', lm=6)
    # the copper roof: a dark band with its small teeth, a green gutter with palm leaves standing on it, eight slopes, a lantern
    ox, oz, R = OCT
    with g.at(ox, 0, oz):
        k8 = lambda r, y, t=22.5: np.array([[r * math.cos(math.radians(a + t)), y, -r * math.sin(math.radians(a + t))] for a in range(0, 360, 45)])
        def skirt(r0, y0, r1, y1, mat, lm=6):
            A, B = k8(r0 / math.cos(math.pi / 8), y0), k8(r1 / math.cos(math.pi / 8), y1)
            for i in range(8): j = (i + 1) % 8; g.quad(A[i], A[j], B[j], B[i], mat, lm=lm)
        skirt(R - .42, yr, R - .42, 10.95, 'patinad'); skirt(R - .42, 10.95, R - .02, 11.12, 'patinad'); skirt(R - .02, 11.12, R - .02, 11.30, 'patina'); skirt(R - .02, 11.30, R + .10, 11.42, 'patina'); skirt(R + .10, 11.42, R + .10, 11.52, 'patina', 0); skirt(R + .10, 11.52, R - .10, 11.54, 'patina', 0); skirt(R - .10, 11.54, 1.45, 13.18, 'patina')
        skirt(1.45, 13.10, 1.45, 14.0, 'patinad'); skirt(1.45, 14.0, 1.70, 14.05, 'patina', 0); skirt(1.70, 14.05, 1.70, 14.20, 'patina', 0); skirt(1.70, 14.20, .02, 14.42, 'patina', 0)
        side8 = 2 * (R + .02) * math.tan(math.pi / 8)
        for i in range(8):
            with g.at(ry=i * 45 + 90):
                for k in range(8): palm(g, (k + .5 - 4) * side8 / 8, 11.52, R + .03)
                for k in range(9): g.box((k - 4) * side8 / 8.4 - .11, 10.98, R - .36, (k - 4) * side8 / 8.4 + .11, 11.08, R - .20, 'patinad', lm=0)
    # the pavilions: plain, as high as the wings, one slit of a window each
    for a, b in PAV:
        for ry, px, pz, L in ((180, b, ZP, b - a), (90, b, ZN if b > 0 else z0, (ZN if b > 0 else z0) - ZP), (270, a, ZP, (z0 if b > 0 else ZN) - ZP)):
            with g.at(px, 0, pz, ry=ry): q(g, 0, .3, L, SHADE[1], 0, 'wall54', v0=6.07 - 2.16 * 3); g.box(0, .1, -.05, L, 1.35, .055, 'white', skip='zy', lm=8); belt(g, L, first=L / 2 - STRIP if L > 4 else L / 2)
        w = (a + b) / 2
        with g.at(w, 0, ZP, ry=180): g.box(-.36, 2.35, -.05, .36, 4.95, .045, 'white', skip='z', lm=0); g.picture((-.24, 2.5, .05), (.24, 2.5, .05), (.24, 4.8, .05), (-.24, 4.8, .05), 'window', lm=10)
        g.panel((a, ROOF, z0 if b < 0 else ZN + .56), (1, 0, 0), (0, 0, -1), b - a, (z0 if b < 0 else ZN + .56) - ZP - .8, 'roofing', lm=8, uv0=(0, 0))
    g.panel((-11.4, ROOF, 12.05), (1, 0, 0), (0, 0, -1), -8.3 + 11.4, 12.05 + 1.3, 'roofing', lm=8, uv0=(0, 0))
    # the way in: a tall opening between them, three pairs of bronze doors under a bronze lattice
    a, b = PAV[0][1], PAV[1][0]; w = (a + b) / 2
    with g.at(b, 0, z0, ry=180):
        L = b - a; m = L / 2; q(g, 0, LAND, m - 2.55, 9.4, 0, 'wall54', v0=6.07 - 2.16 * 3); q(g, m + 2.55, LAND, L, 9.4, 0, 'wall54', v0=6.07 - 2.16 * 3); q(g, m - 2.55, 7.05, m + 2.55, 9.4, 0, 'wall'); q(g, .1, 7.45, L - .1, 7.82, .004, 'key', v0=7.45, lm=8)
        for s in (-1, 1): e = m + s * 2.55; z = (0., -.55) if s < 0 else (-.55, 0.); g.quad((e, LAND, z[0]), (e, LAND, z[1]), (e, 7.05, z[1]), (e, 7.05, z[0]), 'white', lm=10); g.box(e - .22 if s < 0 else e, LAND, -.02, e if s < 0 else e + .22, 7.27, .05, 'white', skip='z', lm=8)
        g.quad((m - 2.55, 7.05, -.55), (m + 2.55, 7.05, -.55), (m + 2.55, 7.05, 0), (m - 2.55, 7.05, 0), 'white', lm=8); g.box(m - 2.77, 7.05, -.02, m + 2.77, 7.27, .06, 'white', skip='z', lm=8)
        for k in range(3):
            x = m + (k - 1) * 1.72; g.picture((x - .78, 4.35, -.5), (x + .78, 4.35, -.5), (x + .78, 7.0, -.5), (x - .78, 7.0, -.5), 'window', lm=12); g.box(x - .78, LAND, -.60, x + .78, 4.05, -.46, 'bronzed', skip='z', lm=10)
            for s in (-1, 1): g.box(x + s * .39 - .30, LAND + .25, -.47, x + s * .39 + .30, 3.85, -.445, 'glass', skip='z', lm=10); g.box(x + s * .06 - .02, LAND + .9, -.45, x + s * .06 + .02, LAND + 1.5, -.40, 'bronze', lm=0)
        for x in (m - 2.5, m - .86, m + .86, m + 2.5): g.box(x - .08, LAND, -.62, x + .08, 7.05, -.42, 'bronzed', lm=8)
        g.box(m - 2.5, 4.05, -.60, m + 2.5, 4.35, -.40, 'bronzed', lm=8)
def palm(g, x, y, z):
    """a palm leaf of cast copper, .5 m high, seven fingers, and two small scrolls beside it"""
    with g.at(x, y, z):
        g.box(-.16, 0, -.10, .16, .16, .03, 'patina', lm=0)
        for k in range(7):
            a = (k - 3) * 19; L = .40 - .018 * abs(k - 3)
            with g.at(0, .12, .0, rz=-a): g.add([[-.028, 0, .0], [.028, 0, .0], [.040, L * .72, .035], [0, L, -.035], [-.040, L * .72, .035], [0, L * .5, -.05]], [[-.4, 0, .9], [.4, 0, .9], [.5, .3, .8], [0, .9, .4], [-.5, .3, .8], [0, 0, -1]], [[0, 0]] * 6, [[0, 1, 2], [0, 2, 4], [4, 2, 3], [1, 0, 5], [2, 1, 5], [3, 2, 5], [4, 3, 5], [0, 4, 5]], 'patina')
        for s in (-1, 1): g.ball(s * .27, .09, 0, .055, 'patina', 6, 4)
def block(g):
    """the lower piece between the wing and the great dome (east): its coursed side, the metal roof that slopes over it with a skylight in it, the white parapet of the roof walk"""
    x, z0, z1 = XM, ZS, 26.15
    with g.at(x, 0, z1, ry=90):                                                     # (seen from the terrace: x runs north)
        L = z1 - z0; d0, d1 = z1 - 14.60, z1 - 13.50; v = 6.32 - .225 - 1.8 * 3; q(g, 0, TERR - .2, d0, SHADE[1] + .1, 0, 'wall45', v0=v); q(g, d1, TERR - .2, L, SHADE[1] + .1, 0, 'wall45', v0=v); q(g, d0, 4.74, d1, SHADE[1] + .1, 0, 'wall45', v0=v); q(g, 0, SHADE[1] + .1, L, 6.94, 0, 'wall'); q(g, .06, KEY[0], L - .06, KEY[1], .004, 'key', v0=KEY[0], lm=8); g.box(0, 6.94, -.56, L, 7.06, .07, 'white', r=.015, lm=10)
        g.box(d0, 2.2, -.16, d1, 4.74, -.10, 'door', skip='z', lm=10); [g.quad(*p, 'white', lm=0) for p in (((d0, 2.2, 0), (d0, 2.2, -.16), (d0, 4.74, -.16), (d0, 4.74, 0)), ((d1, 2.2, -.16), (d1, 2.2, 0), (d1, 4.74, 0), (d1, 4.74, -.16)))]; g.quad((d0, 4.74, -.16), (d1, 4.74, -.16), (d1, 4.74, 0), (d0, 4.74, 0), 'white', lm=0); [g.box(d0 + .09 + i * .33, 2.35, -.10, d0 + .11 + i * .33, 4.65, -.092, 'black', lm=0) for i in range(4)]
        g.box(z1 - 18.95, 5.18, 0, z1 - 18.30, 5.50, .24, 'louvre', r=.02, lm=0); g.box(z1 - 25.30, 3.30, 0, z1 - 24.82, 3.80, .02, 'lampg', lm=0)
    with g.at(0, 0, z1): xd = GD[0] + math.sqrt(GW ** 2 - (z1 - GD[1]) ** 2) - .05; g.panel((xd, 1.2, 0), (1, 0, 0), (0, 1, 0), x - xd, 5.74, 'wall45', lm=10, uv0=(0, 1.2 - (6.32 - .225 - 1.8 * 3))); g.box(xd - .3, 6.94, -.56, x + .07, 7.06, .07, 'white', r=.015, lm=10)
    # the roof: from 8.47 beside the walk to 6.55 at the parapet (the survey), its ribs ending a foot before that; a dark strip up the walk's wall over it (1615, 1617)
    a, b, y0, y1 = 9.62, 14.62, 8.47, 6.47; f = lambda X: y0 + (y1 - y0) * (X - a) / (b - a); g.quad((a, f(a), z1 - .5), (b, f(b), z1 - .5), (b, f(b), z0 + .1), (a, f(a), z0 + .1), 'lead', lm=10)
    for k in range(30):
        z = z0 + .3 + k * .46
        if z > z1 - .6: break
        g.add(*bar((a, f(a) + .030, z), (14.27, f(14.27) + .030, z), .021, .030), 'leadd')
    g.quad((9.52, y0 - .03, z1 - .5), (a + .02, y0 - .03, z1 - .5), (a + .02, y0 - .03, z0 + .1), (9.52, y0 - .03, z0 + .1), 'leadd', lm=0); g.panel((9.515, y0 - .05, z1 - .5), (0, 0, -1), (0, 1, 0), z1 - z0 - .6, .36, 'flash', lm=6); g.add(*bar((a + .02, f(a) + .035, z0 + .1), (a + .02, f(a) + .035, z1 - .5), .045, .035), 'leadd')
    A, B, Z0, Z1, up = 11.25, 13.75, 15.95, 19.35, .32; t = lambda X, k=1: f(X) + up * k          # (the skylight: a low box of glass, four panes along and two up the slope: 1615, 1617 and the survey)
    g.quad((A, t(A), Z1), (B, t(B), Z1), (B, t(B), Z0), (A, t(A), Z0), 'skylight', lm=10)
    g.quad((B, f(B), Z1), (B, f(B), Z0), (B, t(B), Z0), (B, t(B), Z1), 'leadd', lm=0); g.quad((A, f(A), Z0), (A, f(A), Z1), (A, t(A), Z1), (A, t(A), Z0), 'leadd', lm=0); g.quad((A, f(A), Z1), (B, f(B), Z1), (B, t(B), Z1), (A, t(A), Z1), 'leadd', lm=0); g.quad((B, f(B), Z0), (A, f(A), Z0), (A, t(A), Z0), (B, t(B), Z0), 'leadd', lm=0)
    for k in range(5): z = Z0 + (Z1 - Z0) * k / 4; g.add(*bar((A, t(A) + .012, z), (B, t(B) + .012, z), .018, .016), 'lead')
    for X in (A + .02, (A + B) / 2, B - .02): g.add(*bar((X, t(X) + .008, Z0), (X, t(X) + .008, Z1), .018, .012), 'lead')
    g.panel((14.60, 6.4, ZS), (0, 0, 1), (0, 1, 0), z1 - ZS, .56, 'wall', lm=8) if 0 else None; g.quad((14.60, 6.5, z1), (14.60, 6.5, z0), (14.60, 6.95, z0), (14.60, 6.95, z1), 'white', lm=8)
    # the parapet of the roof walk
    zc = GD[1] - math.sqrt(GW ** 2 - (9.0 - GD[0]) ** 2) + .3; g.box(8.30, ROOF, ZS - .1, 9.50, 9.03, zc, 'wall', skip='y', r=.02, lm=10)
def bar(p, r, hw, hh):
    """a squared rib from p to r → the kit's add: three faces"""
    p, r = np.array(p, float), np.array(r, float); d = nrm(r - p); s = nrm(np.cross(d, [0, 1, 0])); u = np.cross(s, d); C = [s * a * hw + u * b * hh for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; V, N, T = [], [], []
    for i, n in ((0, -s), (1, u), (2, s)): k = len(V); V += [p + C[i], p + C[i + 1], r + C[i + 1], r + C[i]]; N += [n] * 4; f = np.cross(V[k + 1] - V[k], V[k + 2] - V[k]) @ n; T += [[k, k + 1, k + 2], [k, k + 2, k + 3]] if f > 0 else [[k, k + 2, k + 1], [k, k + 3, k + 2]]
    return np.array(V), np.array(N), np.zeros((len(V), 2)), T
def great(g):
    """the great dome over its drum: sixteen pillars with gabled caps, six hollow flutes between two of them, copper sheets in rings"""
    c = GD
    cylwall(g, c, GW, 0, 360, 1.2, 8.18, 'wall', 144); cylwall(g, c, GW + .005, 58, 302, KEY[0], KEY[1], 'key', 90, lm=8, v0=KEY[0]); ringwall(g, c, GW - .05, GW + .10, 0, 360, 8.18, 8.62, 'white', n=96, ends=False, lm=8); cylwall(g, c, GW + .115, 0, 360, 8.26, 8.40, 'teeth', 96, lm=0, v0=8.26)
    # the fluted wall: each flute hollows .11 m into it and ends in a round head
    m = 16 * 6 * 8; b = np.linspace(0, 360, m + 1); t = np.abs(np.sin(np.radians((b - 11.25) / 22.5 * 6 * 180))); ys = [8.62, 9.4, 10.2, 10.9, 11.10, 11.22, 11.32, 11.38, 11.42, 12.0]; R = []
    for y in ys:
        k = 1. if y <= 11.0 else np.sqrt(np.clip(1 - ((y - 11.0) / .42) ** 2, 0, 1)); d = np.maximum(0, t - (1 - k)) if y > 11.0 else t; R.append(GW + .02 - .065 * (d if y < 11.42 else 0 * t))
    R = np.array(R); a = np.radians(b); Pt = np.stack([c[0] + R * np.sin(a), np.tile(np.array(ys)[:, None], (1, m + 1)), c[1] - R * np.cos(a)], 2); dr = np.gradient(R, a, axis=1); N = nrm(np.stack([np.sin(a) * R - dr * np.cos(a), np.zeros_like(R), -np.cos(a) * R - dr * np.sin(a)], 2)); g.ring(Pt, N, 'white', closed=False, chart=False, flip=True)
    cylwall(g, c, GW + .06, 0, 360, 12.0, GCOPE, 'white', 144, lm=8); ringtop(g, c, 12.3, GW + .06, 0, 360, GCOPE, 'white', 144); ringtop(g, c, GW, GW + .06, 0, 360, 12.0, 'white', 96, up=False, lm=0); cylwall(g, c, 12.62, 0, 360, GCOPE, 12.42, 'leadd', 96, lm=0)
    for p in PILLARS:
        with g.at(c[0], 0, c[1], ry=-p):                                            # (its front looks along −z)
            w = .62; g.box(-.46, 8.62, -GW - .16, .46, 10.92, -GW + .2, 'white', skip='zy' if 0 else 'Zy', lm=8); g.box(-w, 10.92, -GW - .22, w, 12.12, -GW + .3, 'white', skip='Z', lm=8)
            for h in (11.05, 11.28, 11.75, 11.98): [g.box(s * w - .05, h, -GW - .27, s * w + .05, h + .09, -GW + .1, 'white', lm=0) for s in (-1, 1)]
            g.box(-w - .04, 12.12, -GW - .30, w + .04, 12.52, -12.28, 'white', lm=8); yb, yt = 12.52, 12.98; t = .24; F, B = -GW - .30, -12.28          # (the cap slopes to a flat ridge half a metre wide: 1615, 1617)
            for s in (-1, 1): k = [(s * (w + .04), yb, F), (s * (w + .04), yb, B), (s * t, yt, B), (s * t, yt, F)]; g.quad(*([k[1], k[0], k[3], k[2]] if s > 0 else k), 'white', lm=8)
            g.quad((-t, yt, B), (t, yt, B), (t, yt, F), (-t, yt, F), 'white', lm=8)
            for z, s in ((F, -1), (B, 1)): g.add([(-w - .04, yb, z), (w + .04, yb, z), (t, yt, z), (-t, yt, z)], [(0, 0, s)] * 4, [(0, 0), (1, 0), (.7, .5), (.3, .5)], [[0, 1, 2], [0, 2, 3]] if s > 0 else [[0, 2, 1], [0, 3, 2]], 'white')
    for k in range(96):                                                              # (between two flutes a cusp, dark in its slit, the edge of the hollow falling away to both sides: 1584, 1617)
        if k % 6 == 0: continue                                                       # (there a pillar stands)
        with g.at(c[0], 0, c[1], ry=-(11.25 + 3.75 * k)):
            r_ = GW + .034; g.add([(-.026, 11.10, -r_), (.026, 11.10, -r_), (.006, 11.41, -r_), (-.006, 11.41, -r_)], [(0, 0, -1)] * 4, [(0, 0)] * 4, [[0, 2, 1], [0, 3, 2]], 'cusp')
            for s_ in (-1, 1): q_ = [(s_ * (.02 + .30 * t ** 1.5), 11.30 - .24 * math.sin(t * math.pi / 2)) for t in np.linspace(0, 1, 6)]; V = [(x, y + h, -r_ + .10 * abs(x) / .43) for x, y in q_ for h in (0, .022)]; g.add(V, [(0, 0, -1)] * 12, [(0, 0)] * 12, [t for i in range(5) for t in (([2 * i, 2 * i + 1, 2 * i + 3], [2 * i, 2 * i + 3, 2 * i + 2]) if s_ > 0 else ([2 * i, 2 * i + 3, 2 * i + 1], [2 * i, 2 * i + 2, 2 * i + 3]))], 'cuspl')
    with g.at(c[0], 0, c[1], ry=-45.2): g.box(-.19, 9.50, -GW - .045, .19, 9.93, -GW + .05, 'louvre', skip='Z', lm=0); [g.box(-.17, 9.54 + i * .062, -GW - .06, .17, 9.565 + i * .062, -GW - .03, 'louvred', lm=0) for i in range(6)]          # (1615, 1617)
    # the copper: rings of sheets .86 m wide, each ring 10.9 degrees of the ball
    e = [7.3, 18.2, 29.1, 40.0, 50.9, 61.8, 72.7, 83.6]; rng = np.random.default_rng(12)
    for i, (e0, e1) in enumerate(zip(e, e[1:])):
        n = int(round(2 * math.pi * GR * math.cos(math.radians((e0 + e1) / 2)) / .86)); r = GR; el = np.radians([e0, (e0 + e1) / 2, e1]); az = np.radians(np.arange(n + 1) * 360 / n)
        for k in range(n):
            A, V = np.meshgrid(az[k:k + 2], el); D = np.stack([np.cos(V) * np.sin(A), np.sin(V), -np.cos(V) * np.cos(A)], 2); X = (D * r + [c[0], GY, c[1]]).reshape(-1, 3); tn = .97 + .06 * rng.random(); hue = np.array([1 + .03 * rng.random(), 1., .97 + .04 * rng.random()]) * tn
            me = (el[0] + el[2]) / 2; ma = (az[k] + az[k + 1]) / 2; F = np.array([math.cos(me) * math.sin(ma), math.sin(me), -math.cos(me) * math.cos(ma)]); M = D.reshape(-1, 3) * .45 + F * .55; M /= np.linalg.norm(M, axis=1)[:, None]           # (each sheet nearly flat: the rings and the sheets take the light one by one, 1615)
            with g.tinted(*hue): g.add(X, M, [[0, 0], [1, 0], [0, .5], [1, .5], [0, 1], [1, 1]], [[0, 3, 1], [0, 2, 3], [2, 5, 3], [2, 4, 5]], 'sheet')
        for a_ in az[:-1]:                                                          # (the standing seams between them, dark lines up to the very top: 1584, 1615, 1617)
            rib = lambda o, h_: np.stack([np.cos(el) * np.sin(a_ + o / np.cos(el)), np.sin(el), -np.cos(el) * np.cos(a_ + o / np.cos(el))], 1) * (r + h_) + [c[0], GY, c[1]]; A_, M_, B_ = rib(-.022 / r, -.05), rib(0., .034), rib(.022 / r, -.05); sd = np.array([math.cos(a_), 0, math.sin(a_)]); up = (M_ - [c[0], GY, c[1]]) / (r + .034)
            for P_, Q_, s in ((A_, M_, -1), (M_, B_, 1)): nn = up * .55 + sd * s * .83; g.add(np.concatenate([P_, Q_]), np.concatenate([nn, nn]), np.zeros((6, 2)), [[0, 3, 4], [0, 4, 1], [1, 4, 5], [1, 5, 2]], 'seam')
    with g.at(c[0], GY, c[1]): g.lathe([(GR * math.cos(math.radians(t)), GR * math.sin(math.radians(t))) for t in (83.6, 87)] + [(.55, GR + .02), (.5, GR + .16), (1e-4, GR + .22)], 'leadd', 24)
def promenade(g):
    """the walk round the drum: its floor, its parapet, ten piers a man walks through, the two doors with their broad landings"""
    c = GD; A, B = 66., 294.; ringtop(g, c, PR0, PR1, A, B, PROM, 'paving', 90, uv=False)
    for m_ in (False, True):                                                         # (at either end it runs on to the wall of the middle block, its parapet with it)
        with g.at(m=MIRD) if m_ else g.at(): v = Polygon(arc(GD, PR0 - .05, 48, A, 8) + arc(GD, PR1, A, 48, 8)).intersection(Box(5., 26.13, 20., 32.)); v = max(v.geoms, key=lambda q_: q_.area) if hasattr(v, 'geoms') else v; g.extrude(list(v.exterior.coords)[:-1], PROM - .05, PROM, 'paving', lm=8); e_ = math.degrees(math.acos((GD[1] - 26.13) / ((PR1 + PR2) / 2))); ringwall(g, c, PR1, PR2, e_, A, PROM - .8, 3.18, 'wall', n=5, ends=False); ringwall(g, c, PR1 - .05, PR2 + .06, e_, A, 3.18, 3.31, 'white', n=5, lm=8, ends=False, cap='cope')
    doors = ((82.5, 97.5), (262.5, 277.5)); gaps = [A] + [v for d in doors for v in d] + [B]
    for a, b in zip(gaps[::2], gaps[1::2]): ringwall(g, c, PR1, PR2, a, b, PROM - .1, 3.18, 'wall'); ringwall(g, c, PR1 - .05, PR2 + .06, a, b, 3.18, 3.31, 'white', lm=8, cap='cope')
    for a, b in doors:
        ringtop(g, c, PR1, 17.6, a, b, PROM, 'paving', 8, uv=False); ringwall(g, c, 17.6, 18.15, a, b, PROM - .1, 3.18, 'wall', n=8); ringwall(g, c, 17.55, 18.2, a, b, 3.18, 3.31, 'white', n=8, lm=8, cap='cope')
        for s in (a, b):
            with g.at(c[0], 0, c[1], ry=-s): g.box(-.27, PROM - .1, -18.15, .27, 3.18, -PR1, 'wall', skip='y', lm=10); g.box(-.32, 3.18, -18.2, .32, 3.31, -PR1 + .05, 'white', lm=8, mats={'Y': 'cope'})
        m = (a + b) / 2
        with g.at(c[0], 0, c[1], ry=-m):                                            # the door in the drum, the tub of agaves before it
            g.box(-1.02, PROM, -GW - .10, 1.02, 5.95, -GW + .3, 'white', skip='Zy', lm=10); g.quad((.78, PROM, -GW - .105), (-.78, PROM, -GW - .105), (-.78, 5.60, -GW - .105), (.78, 5.60, -GW - .105), 'window', [[0, 0], [1, 0], [1, 1], [0, 1]], 12); g.box(-1.6, PROM, -16.9, 1.6, 2.95, -15.6, 'wall', skip='y', lm=10); g.box(-1.42, 2.95, -16.72, 1.42, 2.96, -15.78, 'soil', lm=0)
            for x in (-.9, 0., .9): agave(g, x, 2.95, -16.25)
    cylwall(g, c, PR2, A, B, -8.2, PROM - .1, 'wall', 60, lm=4)
    for p in (PILLARS[2], PILLARS[13]):                                              # (these two rise out of the metal roofs: 1615, 1617)
        with g.at(c[0], 0, c[1], ry=-p): w, z0, z1, h = .58, -GW + .1, -15.55, 7.30; g.box(-w, PROM - .4, z1, w, h, z0, 'wall', skip='yY', lm=10); [g.add([(s * w, h, z1), (s * w, h, z0), (s * w, 7.78, z0)], [(s, 0, 0)] * 3, [(0, 0), (1, 0), (1, .3)], [[0, 1, 2]] if s < 0 else [[0, 2, 1]], 'wall') for s in (-1, 1)]; roofq(g, [(-w - .05, h, z1 - .05), (w + .05, h, z1 - .05), (w + .05, 7.80, z0), (-w - .05, 7.80, z0)])
    for p in (*PILLARS[2:14],):                                                      # (a floodlight on each, by the drum: 1584, 1615, 1617)
        with g.at(c[0], 7.83, c[1], ry=-p): g.box(.16, .0, -GW - .62, .42, .05, -GW - .40, 'louvred', lm=0); g.cyl((.29, .05, -GW - .50), (.29, .17, -GW - .46), .035, 'louvre', n=8); g.cyl((.29, .20, -GW - .60), (.29, .29, -GW - .36), .075, 'louvre', n=10)
    for p in PIERS:
        with g.at(c[0], 0, c[1], ry=-p):
            w, z0, z1 = .66, -GW + .1, -15.65; h = 7.36; a0, a1 = -14.72, -13.62; ya, yt = 4.55, 5.10; r = (a1 - a0) / 2; m = (a0 + a1) / 2; t = np.radians(np.linspace(180, 0, 13)); arch = [(m - r * math.cos(k) * -1 * -1 if 0 else m + r * math.cos(k), ya + r * math.sin(k)) for k in t]
            for s in (-1, 1):                                                       # its two faces, pierced
                out = [(z1, PROM - .4), (a0, PROM - .4)] + arch + [(a1, PROM - .4), (z0, PROM - .4), (z0, 7.78), (z1, h)]; face(g, out, s * w, s, 'wall')
            for (za, ya_), (zb, yb) in zip([(a0, PROM)] + arch, arch + [(a1, PROM)]): g.quad((-w, ya_, za), (w, ya_, za), (w, yb, zb), (-w, yb, zb), 'white', lm=8)          # (their inner side looks into the passage)
            g.quad((w, PROM - .4, z1), (-w, PROM - .4, z1), (-w, h, z1), (w, h, z1), 'wall', lm=10); k = [(-w - .06, h, z1 - .06), (w + .06, h, z1 - .06), (w + .06, 7.80, z0), (-w - .06, 7.80, z0)]; g.quad(k[1], k[0], k[3], k[2], 'white', lm=10) if 0 else roofq(g, k)
            [g.box(-w - .05, y, z1 - .05, w + .05, y + .10, z1 + .35, 'white', lm=0) for y in (6.2, 6.5, 6.8)]
def roofq(g, k):
    """a sloping cap .12 m thick over four corners (left, right, right back, left back)"""
    k = np.array(k, float); d = np.array([0, .12, 0]); a, b, c_, e = k; g.quad(b + d, a + d, e + d, c_ + d, 'white', lm=10)
    for p, r in ((a, b), (b, c_), (e, a)):
        g.quad(r, p, p + d, r + d, 'white', lm=0)
def face(g, out, x, s, mat):
    """an outline (z, y) as an upright face at x that looks along s x"""
    import mapbox_earcut as E
    p = np.array(out, float); T = E.triangulate_float64(p, np.array([len(p)], np.uint32)).reshape(-1, 3).astype(int); V = np.stack([np.full(len(p), x), p[:, 1], p[:, 0]], 1); n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])[:, 0]; T[n * s < 0] = T[n * s < 0][:, ::-1]; g.add(V, np.tile([s, 0, 0], (len(V), 1)), p, T, mat, p, 10)
def agave(g, x, y, z, k=1.):
    r = np.random.default_rng(int(abs(x * 97 + z * 31)) + 3)
    for i in range(22):
        a, e = i * 137.5, 18 + 62 * (i / 22) ** .8; L = k * (.62 - .16 * i / 22) * (.9 + .2 * r.random())
        with g.at(x, y, z, ry=a):
            with g.at(rz=e): g.add([[.02, 0, -.045 * k], [.02, 0, .045 * k], [L * .55, .03, .055 * k], [L * .55, .03, -.055 * k], [L, .10, 0]], [[0, 1, 0]] * 5, [[0, 0]] * 5, [[0, 1, 2], [0, 2, 3], [3, 2, 4]], 'agave'); g.add([[.02, 0, -.045 * k], [.02, 0, .045 * k], [L * .55, .03, .055 * k], [L * .55, .03, -.055 * k], [L, .10, 0]], [[0, -1, 0]] * 5, [[0, 0]] * 5, [[0, 2, 1], [0, 3, 2], [3, 4, 2]], 'agave')
def stand(g):
    """the stand of pale green iron on the roof's walk by the great dome (1615, 1617): a long box on legs with braces; what it is for he could not say"""
    a, b = np.array([7.5, 23.76]), np.array([7.5, 21.35]); d = (b - a) / np.linalg.norm(b - a); L = float(np.linalg.norm(b - a))
    with g.at(7.5, 0, 23.76, ry=90):
        g.box(0, 9.47, -.16, L, 9.76, .16, 'iron', r=.01, lm=0)
        for x in (.30, L / 2 + .1, L - .06):
            for z in (-.14, .14): g.box(x - .025, ROOF, z - .025, x + .025, 9.47, z + .025, 'iron', lm=0)
        for x in (.30, L / 2 + .1, L - .06): g.cyl((x - .75, ROOF + .9, .14), (x, 9.45, .14), .018, 'iron', n=6)
def roofdeck(g):
    """the roof between the hall and the great dome"""
    c = GD; x0, x1 = 2 * AX - 8.45, 8.45; n = 40; xs = np.linspace(x0, x1, n + 1); zb = np.array([c[1] - math.sqrt(GW ** 2 - (x - c[0]) ** 2) for x in xs]); V = np.concatenate([np.stack([xs, np.full(n + 1, ROOF), np.full(n + 1, 11.2)], 1), np.stack([xs, np.full(n + 1, ROOF), zb], 1)]); T = np.array([t for i in range(n) for t in ([i, n + 1 + i, n + 2 + i], [i, n + 2 + i, i + 1])]); L = V[:, [0, 2]]; g.add(V, np.tile([0, 1., 0], (len(V), 1)), L, T, 'roofing', L, 8)
def build(g):
    middle(g); great(g); promenade(g); roofdeck(g); stand(g)
    for side in ('e', 'w'):
        if side == 'e': wing(g); endround(g, 'e'); block(g)
        else:
            with g.at(m=MIR): wing(g); endround(g, 'w'); block(g)
