"""House fronts drawn square on: the pieces a Hà Nội street front is made of (walls with openings, windows, cages, gates, awnings, boards, a shop's goods), and the drawing boards to lay them on.
A stretch of street is measured on a sheet that lays its pictures out squarely along a line (ways/vbsides.py, ways/elev.py): metres along it, metres above the ground. What stands before or behind that line is drawn at the numbers read off the sheet
and then moved toward or away from the eye that took the picture (Strip.at): such a move changes nothing of what that eye sees, and where the wall meets the ground tells how far."""
from kit import *; from things_out import *; import json, os, plants, mats
from plants import tree, bush, hang
from quarter import skin, balus, hip, gable
from shops import shutter, lattice
M = mats.M; G = -13.4; HERE = os.path.dirname(os.path.abspath(__file__))
BO = json.load(open(HERE + '/boards2.json')) if os.path.exists(HERE + '/boards2.json') else {}
M.update(boards2=dict(map='boards2', color='#ffffff', tile=[1, 1], clamp=True, rough=.5))
class Strip:
    """a stretch of street front from P0 to P1 (x, z), its fronts looking to the right hand of that way; eyes: (T along it, D before it) of the pictures; h: the camera's height over the road"""
    def __init__(s, P0, P1, eyes, h=2.5):
        s.P0, P1 = np.array(P0, float), np.array(P1, float); s.L = np.linalg.norm(P1 - s.P0); s.e = (P1 - s.P0) / s.L; s.eyes, s.h = eyes, h; m = np.eye(4); m[:3, 0] = s.e[0], 0, s.e[1]; m[:3, 2] = -s.e[1], 0, s.e[0]; m[:3, 3] = s.P0[0], G, s.P0[1]; s.m = m
    def at(s, k, x, foot=.0, f=None, rise=.12):
        """x: about where on the sheet (which picture it is from); foot: how high its foot on the pavement appears there; f: how many times larger than true it appears, if known"""
        T, D = min(s.eyes, key=lambda q: abs(q[0] - x)); f = f or (s.h - foot) / (s.h - rise); c = np.array([T, s.h, D]); m = np.diag([1 / f] * 3 + [1.]); m[:3, 3] = c * (1 - 1 / f); return k.at(m=s.m @ m)
    def world(s, x, y=0., foot=.0, f=None, z=0., rise=.12):
        T, D = min(s.eyes, key=lambda q: abs(q[0] - x)); f = f or (s.h - foot) / (s.h - rise); c = np.array([T, s.h, D]); p = c + (np.array([x, y, z]) - c) / f; return (s.m @ np.array([*p, 1.]))[:3]
# ───────────────────────────────────────── walls
def wal(k, x0, x1, y0, y1, c, holes=(), z=0., d=.3, lm=8, ends=True, top=True, rev=.14, rc=None, under=False):
    """a wall's face with openings (x, y, w, h) and their reveals; its ends and top d deep"""
    k.panel((x0, y0, z), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, c, [(a - x0, b - y0, a + w - x0, b + h - y0) for a, b, w, h in holes], lm); r = z - rev; rc = rc or c
    if ends: k.quad((x0, y0, z - d), (x0, y0, z), (x0, y1, z), (x0, y1, z - d), c, lm=lm * .5); k.quad((x1, y0, z), (x1, y0, z - d), (x1, y1, z - d), (x1, y1, z), c, lm=lm * .5)
    if top: k.quad((x0, y1, z), (x1, y1, z), (x1, y1, z - d), (x0, y1, z - d), c, lm=0)
    if under: k.quad((x0, y0, z - d), (x1, y0, z - d), (x1, y0, z), (x0, y0, z), c, lm=lm * .5)
    for a, b, w, h in holes:
        if not rev: continue
        A, B = a + w, b + h; k.quad((a, b, z), (a, b, r), (a, B, r), (a, B, z), rc, lm=0); k.quad((A, b, r), (A, b, z), (A, B, z), (A, B, r), rc, lm=0); k.quad((a, b, z), (A, b, z), (A, b, r), (a, b, r), rc, lm=0); k.quad((a, B, r), (A, B, r), (A, B, z), (a, B, z), rc, lm=0)
def deep(k, x0, x1, y0, y1, z0, z1, c, side='LRT', lm=2.):
    """a house's flanks and roof behind its front: from z0 back to z1"""
    if 'L' in side: k.quad((x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1), c, lm=lm)
    if 'R' in side: k.quad((x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0), c, lm=lm)
    if 'T' in side: k.quad((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), 'concrete#a39d92', lm=lm)
    if 'B' in side: k.quad((x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), c, lm=lm * .6)
def bx(k, x0, y0, z0, x1, y1, z1, c, skip='z'): k.box(x0, y0, z0, x1, y1, z1, c, lm=0, skip=skip)
def barsv(k, x0, x1, y0, y1, z, c, dx=.12, t=.014, rows=(), rim=.035):
    """upright bars between two rails"""
    n = max(1, int(round((x1 - x0) / dx))); [bx(k, q - t / 2, y0, z - t, q + t / 2, y1, z, c, 'yYz') for q in np.linspace(x0 + t / 2, x1 - t / 2, n + 1)]; [bx(k, x0, y, z - t * 1.3, x1, y + rim * .8, z + .003, c, 'xXz') for y in (y0, y1 - rim * .8, *rows)]
def basket(k, x0, x1, y0, y1, z, c, dx=.17, dy=.44, t=.012):
    """the commonest of the city's grilles: upright bars, short cross bars set by turns"""
    n = max(1, int(round((x1 - x0) / dx))); xs = np.linspace(x0, x1, n + 1); [bx(k, q - t / 2, y0, z - t, q + t / 2, y1, z, c, 'yYz') for q in xs]; [bx(k, x0, y, z - t * 1.2, x1, y + .028, z + .003, c, 'xXz') for y in (y0, y1 - .028)]
    for i in range(n):
        for y in np.arange(y0 + (dy if i % 2 else dy / 2), y1 - .06, dy): bx(k, xs[i], y, z - t, xs[i + 1], y + t, z, c, 'xXz')
def win(k, x, y, w, h, kind='alu', c='pl#d9dcd9', z=-.12, n=2, m=1, glass='gl#39444a', bar=None, cur=None, sill=None, hood=None, dx=.12):
    """what stands in an opening. alu: a light frame, n lights by m; wood: panes in wooden leaves; louv: shut louvred leaves; board: shut plain leaves; dark: a black opening; bar: a colour for upright bars before it; cur: a drawn curtain; sill, hood: a slab under it, over it"""
    X, Y = x + w, y + h
    if kind in ('alu', 'wood', 'dark'): k.quad((x, y, z), (X, y, z), (X, Y, z), (x, Y, z), 'gl#17191a' if kind == 'dark' else glass, lm=5)
    if cur and kind != 'louv': a, b = (x + w * .06, x + w * .56) if hash((round(x, 1), round(y, 1))) % 2 else (x + w * .42, X - w * .06); k.quad((a, y + .05, z + .004), (b, y + .05, z + .004), (b, Y - .05, z + .004), (a, Y - .05, z + .004), 'cl' + cur, lm=0)
    if kind == 'alu':
        t = .045; [bx(k, q, y, z, q + t, Y, z + .05, c) for q in np.linspace(x, X - t, n + 1)]; [bx(k, x, q, z, X, q + t, z + .042, c) for q in np.linspace(y, Y - t, m + 1)]
    elif kind == 'wood':
        t = .06; [bx(k, q, y, z, q + t, Y, z + .05, c) for q in np.linspace(x, X - t, n + 1)]; [bx(k, x, q, z, X, q + (.09 if q == y else .05), z + .042, c) for q in np.linspace(y, Y - .05, m + 1)]
        for q in np.linspace(x, X - t, n + 1)[1:-1]: bx(k, q - .035, y, z + .05, q + .095, Y, z + .056, c)
    elif kind == 'louv':
        v = w / n
        for i in range(n):
            a, b = x + i * v + .008, x + (i + 1) * v - .008; bx(k, a, y, z, b, Y, z + .02, 'pl#' + shade(c, .55)); t = .055; [bx(k, q, y, z + .02, q + t, Y, z + .05, c) for q in (a, b - t)]; [bx(k, a, q, z + .02, b, q + .08, z + .05, c) for q in np.linspace(y, Y - .08, m + 1)]; [bx(k, a + t, q, z + .02, b - t, q + .042, z + .042, c, 'xXz') for q in np.arange(y + .1, Y - .1, .078)]
    elif kind == 'board':
        v = w / n
        for i in range(n): a, b = x + i * v + .006, x + (i + 1) * v - .006; bx(k, a, y, z, b, Y, z + .035, c); [(bx(k, a + .07, p, z + .035, b - .07, q, z + .05, c)) for p, q in ((y + .12, y + h * .42), (y + h * .48, Y - .12))]
    if bar: barsv(k, x, X, y + .02, Y - .02, z + .09, bar, dx, .014, (y + h * .5,))
    if sill: k.box(x - .06, y - .09, z, X + .06, y, .10, sill, lm=0)
    if hood: k.box(x - .14, Y + .03, z, X + .14, Y + .11, .34, hood, lm=0)
def shade(c, f): h = c.split('#')[-1]; return ''.join(f'{int(np.clip(int(h[i:i + 2], 16) * f, 0, 255)):02x}' for i in (0, 2, 4))
# ───────────────────────────────────────── what stands out of a wall
def sheetroof(k, x0, x1, za, ya, zb, yb, c='tin#7d7268', under=None, edge=.05, lm=6):
    """one slope of corrugated sheets, from its high side (za, ya) to its low one (zb, yb)"""
    up = (0, 60, 0) if abs(zb - za) > .3 else (0, 60, 30); q = [(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)]; skin_(k, q, up, c, lm); skin_(k, [np.array(p) - [0, .018, 0] for p in q], (0, -60, 0), under or 'mt#' + shade(c, .55), lm * .5); bx(k, x0, yb - edge, zb - .012, x1, yb + .006, zb, 'mt#' + shade(c, .8))
def skin_(k, P, see, mat, lm): skin(k, P, None, np.mean(np.array(P, float), 0) + np.array(see, float), mat, lm)
def awn(k, x0, x1, y, z0, z1, drop, c='cl#7a2f2c', hem=.22, struts=2, lm=8):
    """a cloth or sheet awning: from the wall at (z0, y) out to (z1, y − drop), a hem before it"""
    q = [(x0, y, z0), (x1, y, z0), (x1, y - drop, z1), (x0, y - drop, z1)]; skin_(k, q, (0, 40, 9), c, lm); skin_(k, [np.array(p) - [0, .012, 0] for p in q], (0, -40, 0), c.split('#')[0] + '#' + shade(c, .6), lm * .6)
    if hem: k.quad((x0, y - drop - hem, z1), (x1, y - drop - hem, z1), (x1, y - drop, z1), (x0, y - drop, z1), c, lm=lm, two=True)
    [k.tube([(q, y - drop - .9, z0), (q, y - drop, z1 - .03)], .012, 'mt#8a8c8a', n=4, caps=False) for q in np.linspace(x0 + .06, x1 - .06, struts)]
def balc(k, x0, x1, y, d, kind='bars', c='pl#d8d8d2', slab='stucco#cfc9bb', h=.95, t=.16, z=0., dx=.12, sides=True, under=None):
    """a balcony: its plate and what guards it. kind: bars, solid (a wall), balus (turned stone), basket, None"""
    Z = z + d; k.box(x0, y - t, z, x1, y, Z, slab, lm=8, skip='z', mats=dict(y=under or slab))
    if kind == 'solid':
        k.box(x0, y, Z - .1, x1, y + h, Z, c, lm=8, skip='y'); [k.box(a, y, z, a + .1, y + h, Z - .1, c, lm=6, skip='yzZ') for a in (x0, x1 - .1)] if sides else None
    elif kind == 'balus': q = h / .95; balus(k, (x0, Z - .1 * q), (x1, Z - .1 * q), y, h, c, .24 * q, .16 * q); [balus(k, (a, z + .05), (a, Z - .2 * q), y, h, c, .24 * q, .16 * q) for a in (x0 + .08 * q, x1 - .08 * q)] if sides else None
    elif kind in ('bars', 'basket'):
        (barsv(k, x0, x1, y, y + h, Z - .02, c, dx, .014, (y + .12,)) if kind == 'bars' else basket(k, x0, x1, y, y + h, Z - .02, c))
        if sides:
            for a in (x0, x1 - .014): [bx(k, a, y, q, a + .014, y + h, q + .014, c, 'yY') for q in np.arange(z + dx, Z - .04, dx)]; [bx(k, a - .002, q, z, a + .018, q + .03, Z, c, 'zZ') for q in (y, y + h - .03)]
def cage(k, x0, x1, y0, y1, d, c='pl#d8d8d2', pat='basket', z=0., dx=.17, lid=None, floor='tin#8f8a82', sides=True, rows=()):
    """a caged balcony ("tiger cage"): grilles before and at both ends, a floor, a lid of sheets"""
    Z = z + d; (basket(k, x0, x1, y0, y1, Z, c, dx) if pat == 'basket' else barsv(k, x0, x1, y0, y1, Z, c, dx, .014, rows or tuple(np.arange(y0 + .5, y1 - .2, .5))))
    if sides:
        for a in (x0, x1 - .014): [bx(k, a, y0, q, a + .014, y1, q + .014, c, 'yY') for q in np.arange(z + dx, Z - .05, dx)]; [bx(k, a - .002, q, z, a + .018, q + .028, Z, c, 'zZ') for q in (y0, *np.arange(y0 + .55, y1 - .3, .55), y1 - .028)]
    if floor: k.box(x0 - .02, y0 - .05, z, x1 + .02, y0, Z + .02, floor, lm=6, skip='z')
    if lid: sheetroof(k, x0 - .12, x1 + .12, z, y1 + .34, Z + .28, y1 + .06, lid)
def potted(k, x0, x1, y, z, n, seed, kinds=('broad', 'fine', 'long'), hmax=.7, tint='#d3dcc4'):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + (i + .5 + r.uniform(-.25, .25)) * (x1 - x0) / n; h = r.uniform(.3, hmax)
        with k.at(x, y, z): k.lathe([(.09, 0), (.13, .18), (.14, .19), (.11, .17), (1e-3, .16)], ('mt#a5694a', 'mt#b9b2a4', 'mt#7f5a44', 'pl#d9d6cc')[r.integers(4)], 8)
        bush(k, x - .2, z - .2, x + .2, z + .2, y + .12, h, int(14 + 18 * h), kinds[i % len(kinds)], .42, seed * 31 + i, tint=tint)
def boxac(k, x, y, z=0., bracket=True):
    """an air conditioner's outer unit on two brackets: its back to the wall"""
    k.box(x, y, z + .07, x + .78, y + .54, z + .36, 'pl#d9dad5', lm=0, r=.012)
    with k.at(x + .30, y + .27, z + .361): k.tube([(.205 * np.cos(a), .205 * np.sin(a), .004) for a in np.linspace(0, 6.283, 17)], .012, 'pl#a9aba6', n=4, caps=False); k.quad((-.19, -.19, .002), (.19, -.19, .002), (.19, .19, .002), (-.19, .19, .002), 'gl#4a4e4e', lm=0); [k.box(-.19, q, .003, .19, q + .008, .009, 'pl#b9bbb6', lm=0, skip='z') for q in np.linspace(-.17, .17, 8)]
    if bracket: [(k.box(q, y - .03, z, q + .035, y, z + .40, 'mt#7f8280', lm=0), k.tube([(q + .017, y - .26, z + .01), (q + .017, y - .02, z + .34)], .012, 'mt#7f8280', n=4, caps=False)) for q in (x + .1, x + .62)]
def bd(k, n, x0, x1, y0, y1, z=.03, back='mt#8a8c8a', t=.05, lm=10, mat=None):
    """a painted board (boards2.py) with its thickness"""
    u0, v0, u1, v1 = BO[n]; k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat or 'boards2', [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], lm=lm); k.box(x0, y0, z - t, x1, y1, z - .001, back, lm=0, skip='Z')
def flagpole(k, x, y, z, L=1.3, seed=1, w=.62):
    """the red flag with its yellow star on a slanted staff"""
    a, b = np.array([x, y, z]), np.array([x + .05, y + L * .62, z + L * .78]); k.tube([tuple(a), tuple(b)], .012, 'pl#c9c4b4', n=5); r = np.random.default_rng(seed)
    k.sheet(lambda u, v: np.stack([b[0] - .01 + .05 * np.sin(u * 5 + v * 2) * u, b[1] - .04 - (1 - v) * w - u * .16 - .06 * np.sin(u * 7) * u, b[2] - (1 - v) * .32 + u * .30], 0), 8, 6, 'flag', lm=0, two=True, uv='unit')
# ───────────────────────────────────────── on the ground
def post(k, x, w, h, c='stucco#c9c1ae', z=0., d=None, cap=.07, ball=None, lm=8):
    d = d or w; k.box(x, 0, z - d, x + w, h, z, c, lm=lm, skip='y')
    if cap: k.box(x - .05, h, z - d - .05, x + w + .05, h + cap, z + .05, c, lm=0); k.box(x - .02, h + cap, z - d - .02, x + w + .02, h + cap + .05, z + .02, c, lm=0)
    if ball: k.ball(x + w / 2, h + cap + .05 + ball * .9, z - d / 2, ball, ball_c(c), 12, 8)
def ball_c(c): return c
def leaves(k, x0, x1, h, c='mt#4c5a50', n=2, kind='sheet', z=-.05, foot=.05, dx=.09, top=0.):
    """a gate of n leaves. sheet: plates with ribs; bars: open bars; half: a plate below, bars above; slat: level slats; frame: bars with a band of plates in the middle; top: how much higher its middle is"""
    v = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * v + .008, x0 + (i + 1) * v - .008; t = .045; [bx(k, q, foot, z - .03, q + t, h, z + .012, c, '') for q in (a, b - t)]; [bx(k, a, q, z - .03, b, q + t, z + .012, c, '') for q in (foot, h - t)]
        if kind == 'sheet': k.box(a + t, foot + t, z - .015, b - t, h - t, z - .005, c, lm=9, skip='xXyY'); [bx(k, q, foot + t, z - .005, q + .018, h - t, z + .004, c, 'yYz') for q in np.arange(a + .12, b - .08, dx * 1.6)]
        elif kind == 'plate': k.box(a + t, foot + t, z - .015, b - t, h - t, z - .005, c, lm=9, skip='xXyY'); [k.box(a + .14, p, z - .005, b - .14, q, z + .006, c, lm=0, skip='z') for p, q in ((foot + .16, h * .46), (h * .52, h - .16))]
        elif kind == 'bars': barsv(k, a + t, b - t, foot + t, h - t, z, c, dx, .014, (foot + .45, h - .4), .03)
        elif kind == 'half': H = h * .5; k.box(a + t, foot + t, z - .015, b - t, H, z - .005, c, lm=9, skip='xXyY'); bx(k, a, H, z - .03, b, H + t, z + .012, c, ''); [bx(k, q, foot + t, z - .005, q + .015, H, z + .004, c, 'yYz') for q in np.arange(a + .12, b - .08, dx * 2)]; barsv(k, a + t, b - t, H + t, h - t, z, c, dx, .014, (), .02)
        elif kind == 'slat': [bx(k, a + t, q, z - .012, b - t, q + .052, z, c, 'xX') for q in np.arange(foot + .07, h - .08, .075)]
        elif kind == 'frame':
            H = foot + (h - foot) * .42; barsv(k, a + t, b - t, foot + t, H, z, c, dx * .75, .02, (), .02); barsv(k, a + t, b - t, H + .30, h - t, z, c, dx * .75, .02, (), .02); k.box(a + t, H, z - .02, b - t, H + .30, z, c, lm=0, skip='xX'); [bx(k, a + t, q, z, b - t, q + .02, z + .012, c, 'xXz') for q in (H + .06, H + .14, H + .22)]
    if top: k.tube([(x0 + (x1 - x0) * u, h + top * np.sin(np.pi * u), z) for u in np.linspace(0, 1, 13)], .022, c, n=5); [k.tube([(x0 + (x1 - x0) * u, h, z), (x0 + (x1 - x0) * u, h + top * np.sin(np.pi * u), z)], .008, c, n=3, caps=False) for u in np.linspace(.06, .94, int((x1 - x0) / .16))]
def copetile(k, x0, x1, y, z=0., d=.32, c='clay#b06a52', h=.16):
    """a small ridge of tiles along a wall's top"""
    m = z - .1; skin_(k, [(x0, y + h, m), (x1, y + h, m), (x1, y, m + d), (x0, y, m + d)], (0, 40, 30), c, 8); skin_(k, [(x0, y + h, m), (x1, y + h, m), (x1, y, m - d), (x0, y, m - d)], (0, 40, -30), c, 6); k.quad((x0, y - .01, m - d), (x1, y - .01, m - d), (x1, y - .01, m + d), (x0, y - .01, m + d), 'mt#6a5a50', lm=0); [skin_(k, [(a, y, m - d), (a, y, m + d), (a, y + h, m)], (s * 9, 0, 0), 'mt#8a6a5a', 0) for a, s in ((x0, -1), (x1, 1))]
def inside(k, x0, x1, h, depth, wall='stucco#cfc9ba', floor='pave#b9ada0', ceil='stucco#d9d6cc', lit=None, z=0.):
    """what is seen through an open front; lit: the lamp's kind"""
    Z = z - depth; k.quad((x0, 0, Z), (x1, 0, Z), (x1, h, Z), (x0, h, Z), wall, lm=8); k.quad((x0, 0, z), (x0, 0, Z), (x0, h, Z), (x0, h, z), wall, lm=6); k.quad((x1, 0, Z), (x1, 0, z), (x1, h, z), (x1, h, Z), wall, lm=6); k.quad((x0, .01, z), (x1, .01, z), (x1, .01, Z), (x0, .01, Z), floor, lm=6); k.quad((x0, h, Z), (x1, h, Z), (x1, h, z), (x0, h, z), ceil, lm=4)
    if lit: x = (x0 + x1) / 2; k.box(x - .6, h - .06, z - depth * .5, x + .6, h - .03, z - depth * .5 + .12, 'shoplit', lm=0); k.lamp('bulbg', 0, (x, h - .3, z - depth * .5), r=.12)
WARE = ('#c9402f', '#e0b23a', '#3f7fb5', '#e6e2d8', '#4f8f55', '#d98a3a', '#8a4a7a', '#d9d4c0', '#2f5a8a', '#b5362f')
def ware(k, x0, x1, y0, y1, z, rows=4, seed=1, c='pl#b9b5ab', d=.3, cols=WARE, ax='x'):
    """shelves of packets and tins"""
    r = np.random.default_rng(seed); H = (y1 - y0) / rows
    for j in range(rows):
        y = y0 + j * H; bx(k, x0, y - .03, z, x1, y, z + d, c, 'z'); x = x0 + .03
        while x < x1 - .08: w = r.uniform(.09, .24); h = r.uniform(.45, .85) * H; n = r.integers(1, 4); q = cols[r.integers(len(cols))]; [bx(k, x + i * w, y, z + .02, min(x + (i + 1) * w - .008, x1), y + h, z + d * r.uniform(.6, .95), 'pa' + q, 'yz') for i in range(n) if x + i * w < x1 - .05]; x += n * w + r.uniform(.005, .05)
def heap(k, x0, x1, z0, z1, y0, y1, col, seed, n=26, r_=.055, tray='pl#3f9a3a'):
    """a tilted tray of fruit or greens: low behind the seller, its front edge at (z1, y0)"""
    r = np.random.default_rng(seed); skin_(k, [(x0, y1, z0), (x1, y1, z0), (x1, y0, z1), (x0, y0, z1)], (0, 40, 40), tray, 0); skin_(k, [(x0, y1 - .03, z0), (x1, y1 - .03, z0), (x1, y0 - .03, z1), (x0, y0 - .03, z1)], (0, -40, -9), tray, 0)
    for a, b in (((x0, y0, z1), (x1, y0, z1)), ((x0, y1, z0), (x0, y0, z1)), ((x1, y1, z0), (x1, y0, z1))): k.tube([a, b], .016, tray, n=4, caps=False)
    nx = max(1, int((x1 - x0) / (2 * r_))); nz = max(1, int(np.hypot(z1 - z0, y1 - y0) / (2 * r_)))
    for i in range(nx):
        for j in range(nz):
            if r.random() < .12: continue
            u, v = (i + .5) / nx, (j + .5) / nz; k.ball(x0 + (x1 - x0) * u + r.uniform(-.01, .01), y1 + (y0 - y1) * v + r_ * .7, z0 + (z1 - z0) * v, r_ * r.uniform(.85, 1.1), 'pl' + col[(i * 7 + j * 3 + r.integers(2)) % len(col)], 6, 4)
def stool(k, x, z, c='pl#2f6fb5', y=0.): k.box(x - .14, y + .24, z - .14, x + .14, y + .27, z + .14, c, lm=0); [bx(k, x + a - .015, y, z + b - .015, x + a + .015, y + .24, z + b + .015, c, 'yY') for a in (-.12, .12) for b in (-.12, .12)]
def mast(k, x, z, h=8.6, y0=G, w=.26, lamp=None, meters=0, creeper=0, seed=3, arm=6.7):
    """a concrete pole; lamp: (dx, dz) the way its street lamp leans; arm: where its arm sets out; meters: boxes of electricity meters; creeper: leaves up it"""
    k.box(x - w / 2, y0, z - w / 2, x + w / 2, y0 + h, z + w / 2, 'concrete#a8a499', r=.02, skip='y', lm=8); r = np.random.default_rng(seed)
    if lamp:
        d = np.array(lamp, float); a = [(x + d[0] * u, y0 + arm + 2.3 * u ** .8, z + d[1] * u) for u in np.linspace(.06, 1, 7)]; k.tube(a, .035, 'mt#8f9490', n=6); p = np.array(a[-1]); q = p + np.array([d[0], 0, d[1]]) / np.linalg.norm(d) * .62 + [0, .12, 0]; k.tube([tuple(p), tuple((p + q) / 2), tuple(q)], [.05, .12, .07], 'pl#7f8a80', n=8); m = (p + q) / 2; k.ball(m[0], m[1] - .06, m[2], .10, 'headlamp', 10, 6, .5); k.lamp('street', 0, (m[0], m[1] - .25, m[2]), r=.14)
    for i in range(meters): a = r.uniform(0, 6.28) if i > 3 else i * 1.57 + .3; b = y0 + 2.6 + r.uniform(0, 1.8); u, v = np.cos(a) * (w / 2 + .1), np.sin(a) * (w / 2 + .1); k.box(x + u - .11, b, z + v - .11, x + u + .11, b + .42, z + v + .11, 'pl#c9cac6', r=.01, lm=0)
    if creeper: [bush(k, x - .28, z - .28, x + .28, z + .28, y0 + q, 1.1, int(creeper), 'fine', .42, seed * 9 + i) for i, q in enumerate(np.arange(.4, h - 1.4, .9))]
def tub(k, x, z, y=0., s=1., c='pl#3f7f6a'):
    """a green rubbish cart, as the ward's sweepers push it"""
    with k.at(x, y, z, s=s): k.box(-.5, .25, -.35, .5, .95, .35, c, r=.03, lm=0); k.box(-.52, .93, -.37, .52, .98, .37, 'pl#2f5f50', lm=0); [k.cyl((a, .14, b - .03), (a, .14, b + .03), .14, 'rubber', n=10) for a in (-.36, .36) for b in (-.32, .32)]
