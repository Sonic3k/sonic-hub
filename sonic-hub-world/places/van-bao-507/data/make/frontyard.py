"""The estate's yard on the street's side, between the block's ground floor and the old wall along Vạn Bảo: one wide floor of cement, a good forty centimetres over the lane, six metres and a half deep and nineteen long. Measured on the
street pictures of April 2017 (solved with the block: geo/svfit.py), September 2018, June 2019, October 2021, April 2022 and January 2026, through its two gates and over the wall: the ledge at the main gate with its steps and the ramp beside
them, the sheet roofs along the front, the folding gates, the window with green shutters, the kitchen at the corner. What stood in it in June 2013 (the shelter by the wall, the open middle) after the pictures from the air of 2009 to 2013.
Drawn from: geo/yard (pick.py, plan.py); what is known and what is a guess: EVIDENCE.md, "The yard before the block"."""
from quarter import *; from things_out import *; from plants import bush, hang, stem, blob, cards; import plants, san
from eastside import XB, XF, YF, garment, CL, awn; from streetside import WF
g = -13.4; WI = lambda z: WF(z) - .25; GATE = -5.565                        # the wall's inner face, the middle of the small gate
S1, S2, SX0, SX1, RX1, RZ0, RZ1 = 5.74, 5.10, 15.02, 16.12, 18.12, 5.55, 3.35      # the ledge's two edges towards the lane, the steps and the ramp beside them
def level(x, z):
    """how high the yard lies over the lane: against the block a little higher, at the small gate down to the pavement"""
    x, z = np.asarray(x, float), np.asarray(z, float); b = .42 + .13 * np.clip((15. - x) / 3.4, 0, 1) - .05 * np.clip((x - 15.) / 3.3, 0, 1); a = np.clip(1 - (abs(z - GATE) - .62) / 1.5, 0, 1); a = a * a * (3 - 2 * a); c = np.clip((x - 15.9) / 2.3, 0, 1); return b - a * c * (b - .135)
ramp = lambda z: .02 + (.375 - .02) * np.clip((RZ0 - z) / (RZ0 - RZ1), 0, 1)
CEM = 'yardcon#e4dfd2'
def floor(k):
    r = np.random.default_rng(71); wav = lambda x, z: .008 * np.sin(x * 1.7 + z * .9) + .006 * np.sin(z * 2.3 - x)
    def net(x0, x1, z0, z1, lm=7):
        z = np.linspace(z0, z1, max(2, round((z1 - z0) / .5)) + 1); e = np.array([x1(v) for v in z]) if callable(x1) else np.full(len(z), x1); u = np.linspace(0, 1, max(2, round((e.max() - x0) / .45)) + 1); X = x0 + (e[:, None] - x0) * u[None]; Z = np.repeat(z[:, None], len(u), 1); P = np.stack([X, g + level(X, Z) + wav(X, Z) * (Z < 5) * (X < 17.9), Z], 2); k.net(P[::-1], CEM, lm=lm)
    net(XF, lambda z: WI(z) + .04, -13.6, RZ1); net(XF, SX1, RZ1, S2); net(XF, SX0, S2, S1); skin(k, [(XB, g + .60, -.11), (XF + .02, g + .60, -.11), (XF + .02, g + .60, 6.32), (XB, g + .60, 6.32)], None, (12, 40, 3), 'pave#b9ae9c', 8); k.box(XF - .02, g + .3, -.11, XF + .05, g + .602, S1, 'concrete#a59f92', r=.006, lm=8)
    L = lambda x, z: g + float(level(x, z))
    # the ledge towards the lane, its broken edge; two steps let into it; the ramp the motorbikes take, its cheek
    def face(p, q, see):
        a, b = (np.array(v, float) for v in (p, q)); skin(k, [(a[0], g, a[1]), (b[0], g, b[1]), (b[0], L(*b), b[1]), (a[0], L(*a), a[1])], None, see, 'concrete#a7a195', 12)
    face((XF, S1), (SX0, S1), (13, g, 40)); face((SX0, S1), (SX0, S2), (40, g, 5)); face((SX0, S2), (SX1, S2), (15, g, 40)); k.box(XF, L(13, S1) - .012, S1 - .30, SX0, L(13, S1) + .006, S1 + .015, 'concrete#b3ad9f', r=.008, lm=8, skip='y')
    k.box(SX0, g, S2, SX1, g + .28, S2 + .31, 'concrete#a59f92', r=.012, lm=14, skip='yz'); k.box(SX0, g, S2 + .31, SX1, g + .14, S2 + .62, 'concrete#9f998c', r=.012, lm=14, skip='yz')
    skin(k, [(SX1, g + ramp(RZ1), RZ1), (RX1, g + ramp(RZ1), RZ1), (RX1, g + ramp(RZ0), RZ0), (SX1, g + ramp(RZ0), RZ0)], None, (17, 40, 4.5), 'concrete#aaa497', 10); skin(k, [(SX1, g + ramp(RZ1), RZ1), (SX1, L(SX1, S2), S2), (SX1, g + ramp(S2), S2)], None, (40, g, 4.5), 'concrete#a7a195', 10)
    [k.box(SX1 + .12, g + ramp(z) + .003, z - .012, RX1 - .1, g + ramp(z) + .007, z + .012, 'mt#7d776b', lm=0) for z in np.arange(3.6, 5.45, .17)]; skin(k, [(RX1, g + .02, RZ0), (RX1, g + .375, RZ1), (WI(RZ1), g + .375, RZ1), (WI(RZ0), g + .02, RZ0)], None, (17, 40, 4.5), 'mt#6f695c', 5)
    # the joints of its sheets, cracks, places mended, the lid of a drain inside the small gate, a gutter along the wall
    def line(a, b, w=.012, c='mt#77715f'):
        """a thin mark on the cement from a to b"""
        a, b = np.array(a, float), np.array(b, float); d = b - a; n = np.array([-d[1], d[0]]) / max(1e-6, np.hypot(*d)) * w / 2; skin(k, [(p[0], L(*q) + .012, p[1]) for p, q in ((a + n, a), (b + n, b), (b - n, b), (a - n, a))], None, (15, 40, 0), c, 0)
    for z in (-10.9, -7.7, -4.5, -1.3, 1.9):
        X = np.linspace(XF + .05, WI(z) - .35, 9); [line((a, z + .01 * np.sin(a * 3)), (b, z + .01 * np.sin(b * 3))) for a, b in zip(X[:-1], X[1:])]
    Z = np.linspace(-13.4, 3.2, 19); [line((14.9, a), (14.9, b)) for a, b in zip(Z[:-1], Z[1:])]
    for i in range(9):
        p = np.array([r.uniform(12.2, 17.4), r.uniform(-12.6, 2.6)]); a = r.uniform(0, 6.28)
        for _ in range(r.integers(4, 10)): q = p + np.array([np.cos(a), np.sin(a)]) * r.uniform(.15, .4); a += r.normal(0, .55); q = np.clip(q, (XF + .1, -13.3), (17.3, 3.1)); line(tuple(p), tuple(q), r.uniform(.004, .010), 'mt#5f594c') if np.hypot(*(q - p)) > .05 else None; p = q
    for x, z, w, d, c in ((12.9, -9.3, 1.3, .8, 'b9b4a6'), (16.1, -2.6, .7, 1.6, 'a29c8d'), (13.6, .9, 1.1, .7, 'bdb7a8'), (15.4, -11.6, .9, .9, 'aaa495')): y = [L(x, z), L(x + w, z), L(x + w, z + d), L(x, z + d)]; skin(k, [(x, y[0] + .009, z), (x + w, y[1] + .009, z + .06), (x + w - .08, y[2] + .009, z + d), (x + .05, y[3] + .009, z + d - .05)], None, (15, 40, 0), 'concrete#' + c, 6)
    y = L(16.7, -5.7); k.box(16.4, y - .02, -6.0, 17.0, y + .014, -5.4, 'concrete#c6c2b6', r=.006, lm=10, skip='y'); [k.box(x, y + .014, -5.74, x + .1, y + .017, -5.68, 'mt#4a463d', lm=0) for x in (16.47, 16.83)]
    for a, b in zip(np.arange(-13.2, -7.6, .8), np.arange(-12.4, -6.8, .8)): line((WI(a) - .2, a), (WI(b) - .2, b), .10, 'mt#5e5a4c')
    for a, b in zip(np.arange(-4.0, 2.4, .8), np.arange(-3.2, 3.2, .8)): line((WI(a) - .2, a), (WI(b) - .2, b), .10, 'mt#5e5a4c')
# ─────────────────────────────────────────────── the block's ground floor
def fold(k, z0, z1, y0, y1, c, x, open_=0., d=1.6, room='stucco#a59a84'):
    """a folding gate of steel uprights with crossed laths between them, two leaves drawn from the sides (open_: how much of its width stands open in the middle), a room behind"""
    H = y1 - y0; m = (z0 + z1) / 2; w = (z1 - z0) / 2 * (1 - open_)
    for a, b in ((z0, z0 + w), (z1 - w, z1)):
        n = max(3, round((b - a) / (.105 * (1 - open_ * .6)))); Z = np.linspace(a, b, n + 1); [k.box(x - .010, y0 + .03, z - .009, x + .010, y1 - .03, z + .009, c, lm=0, skip='yY') for z in Z]
        for y in (y0 + .16, y0 + H * .52, y1 - .34):
            for p, q in zip(Z[:-1], Z[1:]): [k.tube([(x + s * .004, y + (0 if s > 0 else .2), p), (x + s * .004, y + (.2 if s > 0 else 0), q)], .0055, c, n=4, caps=False) for s in (-1, 1)]
    [k.box(x - .03, y, z0, x + .03, y + .035, z1, c, lm=0) for y in (y0, y1 - .035)]; R = x - d
    k.box(R - .04, y0, z0 - .1, R, y1 + .1, z1 + .1, room, lm=4); k.quad((R, y0 + .004, z1), (x, y0 + .004, z1), (x, y0 + .004, z0), (R, y0 + .004, z0), 'pave#8f8878', lm=4); k.quad((R, y1, z0), (x, y1, z0), (x, y1, z1), (R, y1, z1), 'stucco#8a8272', lm=4); [skin(k, [(R, y0, z), (x, y0, z), (x, y1, z), (R, y1, z)], None, (x - .8, y0 + 1, m), room, 4) for z in (z0, z1)]
    k.box(R + .02, y0, m - .55, R + .02 + min(.4, d * .4), y0 + 1.35, m + .5, 'pl#5a4a3a', lm=4); k.box(R + .3, y0, z0 + .12, min(x - .3, R + .85), y0 + .75, z0 + .62, 'pl#77828a', lm=4)
def ground(k):
    """the ground floor's front. The southern dwelling kept its porch under the first gallery: its wall, with the window of green shutters and the dark red door, stands a metre back (two street pictures of April 2017 and one of January 2026 agree on it to a hand's breadth); the two north of
    it have walled theirs in as far as the slab's edge, folding gates before them. The kitchen at the corner opens on the porch"""
    F, T = g + .60, YF[2] - .2; v0 = .30; B_ = g + .30; E = -.11
    def wall_(x, z0, z1, H, m='stucco#cdb88f'):
        """a wall's face at x from z1 (its left, seen from the yard) north to z0, holes given as (z left, z right, height from the floor, height to)"""
        h = [(z1 - a, v0 + c, z1 - b, v0 + d) for a, b, c, d in H]; k.panel(np.array([x, B_, z1]), (0, 0, -1), (0, 1, 0), z1 - z0, T - B_, m, holes=h, lm=9)
        for a, b, c, d in h: [k.quad(*q, 'stucco#b8a67f', lm=5) for q in (((x - .16, B_ + b, z1 - a), (x, B_ + b, z1 - a), (x, B_ + d, z1 - a), (x - .16, B_ + d, z1 - a)), ((x, B_ + b, z1 - c), (x - .16, B_ + b, z1 - c), (x - .16, B_ + d, z1 - c), (x, B_ + d, z1 - c)), ((x, B_ + d, z1 - c), (x - .16, B_ + d, z1 - c), (x - .16, B_ + d, z1 - a), (x, B_ + d, z1 - a)))]
        a = z1; free = []
        for q in sorted(H, key=lambda q: -q[0]):
            if q[2] < .1: free += [(a, q[0])]; a = q[1]
        for a, b in free + [(a, z0)]:                    # damp along the foot, higher here, lower there
            Z = np.linspace(a, b, max(2, int(abs(b - a) / .35)) + 1); Y = [F + .22 + .12 * np.sin(z * 2.9) + .08 * np.sin(z * 7.1) for z in Z]; [skin(k, [(x + .006, F - .15, p), (x + .006, F - .15, q), (x + .006, d, q), (x + .006, c, p)], None, (40, F, 0), 'greywash#978e78', 9) for p, q, c, d in zip(Z[:-1], Z[1:], Y[:-1], Y[1:])]
    door = lambda x, z0, z1, c, wire_: ([k.box(x - .12, F, z0, x - .085, F + 2.08, z1, 'mt' + c, lm=8)], [k.box(x - .09, F + y, z0, x - .06, F + y + .06, z1, 'mt' + c, lm=0) for y in (.02, .95, 1.98)], [k.box(x - .09, F, z, x - .06, F + 2.08, z + .05, 'mt' + c, lm=0) for z in (z0, z1 - .05)], (k.box(x - .088, F + 1.02, z0 + .06, x - .082, F + 1.96, z1 - .06, 'gl#23262a', lm=0), [k.box(x - .082, F + 1.02, z, x - .074, F + 1.96, z + .008, 'mt#5a5650', lm=0) for z in np.arange(z0 + .1, z1 - .06, .075)]) if wire_ else None, k.box(x - .06, F + .98, z0 + .07, x - .02, F + 1.05, z0 + .11, 'me#a9acb0', lm=0))
    # the southern dwelling
    x = XB + .04; wall_(x, E, 6.32, [(6.08, 3.50, 0, 2.42), (2.79, 1.88, 0, 2.08), (.86, .20, .82, 2.12)]); door(x, 1.88, 2.79, '#6b2824', 1)
    k.box(x - .15, F + .82, .20, x - .13, F + 2.12, .86, 'gl#1d2422', lm=6); [k.box(x - .05, F + .84, z, x - .032, F + 2.10, z + .018, 'mt#6a4a3a', lm=0) for z in np.linspace(.24, .80, 6)]; [k.box(x - .055, F + y, .20, x - .035, F + y + .022, .86, 'mt#6a4a3a', lm=0) for y in (1.1, 1.5, 1.86)]
    for a, b in ((-.105, .20), (.86, 1.17)): k.box(x + .012, F + .82, a, x + .045, F + 2.12, b, 'pl#1f6a48', lm=8); [k.box(x + .045, F + .88 + i * .085, a + .04, x + .058, F + .92 + i * .085, b - .04, 'pl#2a7a55', lm=0) for i in range(14)]
    skin(k, [(XB, F - .02, E), (XF, F - .02, E), (XF, T, E), (XB, T, E)], None, (11, F, 9), 'stucco#d6c6a2', 9); k.box(XF - .22, F, 5.98, XF, T, 6.30, 'stucco#bba57c', lm=9, skip='yY'); k.box(XF - .22, F, 2.95, XF, T, 3.17, 'stucco#c4b08a', lm=9, skip='yY')      # (what carries the gallery over the porch)
    skin(k, [(XB, T - .005, E), (XF, T - .005, E), (XF, T - .005, 6.32), (XB, T - .005, 6.32)], None, (11, -60, 3), 'stucco#b9b09a', 6)
    # its kitchen: a dark room open to the porch, shelves, a counter with a glass case, sheets of ply that close the corner
    a, b, y1 = 3.50, 6.08, F + 2.42; R = x - 2.8; k.quad((R, F + .004, b), (x, F + .004, b), (x, F + .004, a), (R, F + .004, a), 'pave#8d8272', lm=5); k.quad((R, y1, a), (x, y1, a), (x, y1, b), (R, y1, b), 'stucco#7d7462', lm=4); skin(k, [(R, F, a), (R, F, b), (R, y1, b), (R, y1, a)], None, (40, F, 4), 'stucco#a99f86', 5); [skin(k, [(R, F, z), (x, F, z), (x, y1, z), (R, y1, z)], None, (x - 1, F, 4.6), 'stucco#a99f86', 5) for z in (a, b)]
    [k.box(R + .02, F + y, 3.6, R + .34, F + y + .03, 5.6, 'greywash#6e5638', lm=6) for y in (.75, 1.2, 1.65)]; r = np.random.default_rng(9)
    for y in (.78, 1.23, 1.68):
        for z in np.arange(3.7, 5.55, .16):
            if r.random() < .75: h = r.uniform(.10, .30); k.box(R + .08, F + y, z, R + .24, F + y + h, z + r.uniform(.07, .13), 'pl#' + ('b9b5a4', '7f3a2c', '3f5a7a', 'c9a24a', '6a7a5a', 'd8d4c8')[r.integers(6)], lm=0)
    q = x + .10; k.box(q, F, 3.62, q + .5, F + .82, 5.0, 'whitetile#d8d6cc', lm=8); k.box(q - .03, F + .82, 3.58, q + .53, F + .86, 5.04, 'steelm', r=.004, lm=6); [k.box(q + .05 + i * .22, F + .86, 3.8 + (i % 2) * .4, q + .23 + i * .22, F + 1.12, 4.1 + (i % 2) * .4, 'steelm', r=.01, lm=0) for i in range(2)]; k.solid((q, g, 3.62), (q + .5, F + 1.2, 5.0))
    k.box(XF, F - .05, 6.16, 12.42, F + 1.75, 6.20, 'ply', lm=8); k.box(12.40, F - .15, 6.14, 12.45, F + 2.1, 6.22, 'mt#7a6a50', lm=0); k.solid((XF, g, 6.12), (12.45, F + 1.9, 6.24))
    # the two others, out to the slab's edge
    x = XF; wall_(x, -13.05, E, [(-.55, -3.05, 0, 2.42), (-3.55, -4.45, 0, 2.08), (-4.95, -6.15, .85, 2.05), (-7.30, -9.66, 0, 2.42), (-10.35, -11.2, 0, 2.08), (-11.7, -12.65, .85, 2.05)]); fold(k, -3.05, -.55, F, F + 2.42, 'mt#8a6450', x - .02, .30, .9); fold(k, -9.66, -7.30, F, F + 2.42, 'mt#d9d8cf', x - .02, .34, 2.4, 'stucco#d3bd84'); door(x, -4.45, -3.55, '#7f8688', 0); door(x, -11.2, -10.35, '#3f6a5c', 1)
    for a, b, c in ((-6.15, -4.95, '#c9c5b6'), (-12.65, -11.7, '#7f8a80')):
        k.box(x - .15, F + .85, a, x - .13, F + 2.05, b, 'gl#4a565a', lm=6); [k.box(x - .13, F + .85, z, x - .10, F + 2.05, z + .045, 'pl#b9b3a2', lm=0) for z in np.linspace(a, b - .045, 3)]; [k.box(x + .06, F + .80, z, x + .075, F + 2.10, z + .012, 'mt' + c, lm=0) for z in np.arange(a - .02, b + .03, .115)]; [k.box(x + .055, F + y, a - .03, x + .08, F + y + .02, b + .03, 'mt' + c, lm=0) for y in (.80, 1.22, 1.65, 2.08)]; [k.box(x, F + y, z, x + .06, F + y + .015, z + .015, 'mt' + c, lm=0) for y in (.80, 2.08) for z in (a, b)]
    k.box(XF, g + .30, -9.9, XF + .30, g + .585, -7.1, 'concrete#aca698', r=.006, lm=9, skip='y'); k.box(XF, g + .30, -3.3, XF + .30, g + .585, -.4, 'concrete#a69f91', r=.006, lm=9, skip='y')
def stripes(k, P, n, m, cols, flap=.3, seed=1, sag=.05):
    """a sheet of striped plastic: P = its corners (up left, up right, low right, low left), stripes running down it, each a strip of its own; it sags between its edges and hangs over the lower one"""
    A, B, C, D = (np.array(p, float) for p in P); r = np.random.default_rng(seed); ph = r.uniform(0, 6, 4); V = np.linspace(0, 1, m + 1)
    def at(u, v): p = (A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v; return p - [0, sag * 4 * u * (1 - u) * (.4 + .6 * v) + sag * 2.2 * v * (1 - v) + .018 * np.sin(u * 17 + ph[0]) * v, 0]
    e = np.cumsum([0] + [cols[i % len(cols)][1] for i in range(n)]); e = e / e[-1]
    for i in range(n):
        u0, u1 = e[i], e[i + 1]; G = np.array([[at(u, v) for u in (u0, u1)] for v in V]); k.net(G if np.cross(G[0, 1] - G[0, 0], G[1, 0] - G[0, 0])[1] > 0 else G[:, ::-1], 'rag' + cols[i % len(cols)][0], lm=0)
        if flap: h = [flap * (.75 + .35 * np.sin(u * 9 + ph[1]) + .12 * np.sin(u * 23 + ph[2])) for u in (u0, u1)]; o = (D - A) * [1, 0, 1]; o = o / np.hypot(*o[[0, 2]]); lo = [at(u, 1.) + o * .03 - [0, q, 0] for u, q in zip((u0, u1), h)]; k.quad(at(u0, 1.), at(u1, 1.), lo[1], lo[0], 'rag' + cols[i % len(cols)][0], lm=0)
def roofs(k):
    """what keeps the rain off the doors: old cement sheets on brackets under the first gallery's edge, newer green ones pushed out from under them; before the southern dwelling a yellow sheet with a striped one at its end; over the kitchen's chairs a white canvas"""
    Y = lambda x, z: g + float(level(x, z))
    for z0, z1, ya, yb, x, c0, c1 in ((-13.0, -10.05, 3.40, 2.80, 13.15, '#8f8c84', '#7d8d84'), (-10.15, -6.75, 3.36, 2.76, 13.35, '#989389', '#6c877a'), (-6.85, -3.35, 3.41, 2.80, 13.2, '#8a877e', '#5f7d70'), (-3.45, -.15, 3.36, 2.74, 13.4, '#938f85', '#6a8679')):
        m = XF + 1.0; ym = ya + (yb - ya) * .5; awn(k, z0, z1, XF, g + ya, m, g + ym, 'tin' + c0, ribs=5); awn(k, z0 + .05, z1 - .04, m - .16, g + ym + .02, x, g + yb, 'tin' + c1, ribs=5); [k.tube([(XF, g + yb - .30, z), (x - .12, g + yb - .02, z)], .013, 'mt#5a4a3e', n=4) for z in np.linspace(z0 + .3, z1 - .3, 3)]
    r = np.random.default_rng(5)
    for i in range(18): z = r.uniform(-12.8, -.5); x = r.uniform(11.7, 12.9); s = (x - XF) / 1.8; y = g + 3.39 - .62 * s + .02; k.box(x, y, z, x + r.uniform(.05, .3), y + r.uniform(.03, .09), z + r.uniform(.05, .35), ('mt#8a5a44', 'concrete#a8a294', 'mt#4a4438', 'greywash#7a6a50')[i % 4], lm=0)      # bricks and boards that hold them down
    stripes(k, [(XF, g + 3.30, -.12), (XF, g + 3.30, 3.0), (13.55, g + 2.92, 3.0), (13.6, g + 2.92, -.3)], 6, 4, (('#bfa443', 1.),), .16, 3); stripes(k, [(12.7, g + 3.12, -.42), (12.7, g + 3.12, 1.32), (14.42, g + 2.74, 1.26), (14.46, g + 2.70, -.40)], 24, 4, (('#dfe2e2', .055), ('#a8404a', .075), ('#dfe2e2', .05), ('#3c5688', .07)), .34, 4, .07)
    [k.cyl((x, Y(x, z), z), (x, g + 2.76, z), .022, 'mt#8b8a58', n=6) for x, z in ((14.36, 1.18), (14.40, -.32))]
    # the canvas over the chairs, tied to two poles, black with old leaves along its fold
    awn(k, 3.05, 6.30, XF, g + 3.16, 13.1, g + 2.98, 'tin#918c80', ribs=5); s_ = lambda u, v, dy=0.: np.array([12.85 + 2.35 * v + .04 * np.sin(u * 7) * v, dy + g + 3.04 - .84 * v - (.13 * 4 * u * (1 - u)) * (.35 + .65 * v) - .06 * 4 * v * (1 - v) + .02 * np.sin(u * 19 + v * 5) * v, 2.95 + 3.4 * u])
    k.sheet(s_, 12, 9, 'rag#d5d1c6', two=True, lm=0); k.sheet(lambda u, v: s_(u, .02 + .30 * v, .012), 12, 3, 'rag#7d776a', two=True, lm=0); q = [s_(u, 1.) for u in np.linspace(0, 1, 13)]; [k.quad(a, b, b - [0, .13, 0], a - [0, .13, 0], 'rag#cfcbbf', lm=0) for a, b in zip(q[:-1], q[1:])]
    for z in (3.12, 4.88): p = s_((z - 2.95) / 3.4, 1.); k.cyl((15.12, Y(15.0, z), z), (15.16, p[1] + .12, z), .024, 'mt#8b8a58', n=7); k.solid((15.05, g, z - .06), (15.22, g + 2.3, z + .06))
# ─────────────────────────────────────────────── what stands in it
def shelter(k):
    """the roof for the motorbikes along the wall, as June 2013 had it: long pale sheets on iron posts (the light strip in the pictures from the air of September 2012 and November 2013), a wide white canvas where they end above the ramp, and between them and the trees on the pavement a sheet of orange plastic
    slung over the wall: the film from the balcony looks down on it through the leaves (3109: 257 s). In 2017 a blue and white striped one hung in its place"""
    r = np.random.default_rng(33); xa, xb = 16.05, 17.72; Y = lambda x, z: g + float(level(x, z))
    for z0, z1, c, d in ((-4.65, -2.6, 'c3c5bd', 0.), (-2.7, -.65, 'b2b6af', .03), (-.75, 1.32, 'cbccc4', -.02)):
        q = [(xa, g + 2.86 + d, z0), (xb, g + 2.46 + d, z0), (xb, g + 2.46 + d, z1), (xa, g + 2.86 + d, z1)]; skin(k, q, None, (17, 40, 0), 'tin#' + c, 10); skin(k, [np.array(p) - [0, .014, 0] for p in q], None, (17, -40, 0), 'tin#8d918c', 6)
    for z in (-4.5, -2.6, -.7, 1.2):
        for x, y in ((xa + .06, 2.82), (xb - .06, 2.42)): k.cyl((x, Y(x, z) - .02, z), (x, g + y, z), .024, 'mt#6f7a80', n=7); k.solid((x - .06, g, z - .06), (x + .06, g + 2.9, z + .06))
        k.tube([(xa + .06, g + 2.80, z), (xb - .06, g + 2.42, z)], .018, 'mt#6f7a80', n=5)
    [k.tube([(x, g + y, -4.6), (x, g + y, 1.28)], .016, 'mt#6f7a80', n=5) for x, y in ((xa + .06, 2.80), (xb - .06, 2.42))]
    # the white canvas above the ramp's head, tied to the last posts and to two poles
    stripes(k, [(15.35, g + 3.02, 1.15), (15.35, g + 2.98, 3.45), (18.15, g + 2.66, 3.40), (18.1, g + 2.70, 1.15)], 6, 6, (('#e3e1d8', 1.), ('#dddacf', 1.)), .14, 8, .10); [k.cyl((x, Y(x, z), z), (x, g + y, z), .024, 'mt#8b8a58', n=7) for x, z, y in ((15.4, 3.36, 3.02), (15.4, 1.22, 3.05))]; [k.solid((x - .06, g, z - .06), (x + .06, g + 3, z + .06)) for x, z in ((15.4, 3.36), (15.4, 1.22))]
    # the orange sheet over the wall
    stripes(k, [(17.62, g + 2.44, -3.75), (17.62, g + 2.44, 2.45), (18.98, g + 2.24, 2.40), (18.95, g + 2.20, -3.65)], 12, 5, (('#c5492b', 1.), ('#cb5030', 1.), ('#bf4428', 1.)), .16, 9, .10)
    C = ('#23262c', '#8a1c1c', '#1b2a44', '#9aa0a6', '#30343a', '#5a1a1c', '#c9ccd0', '#16181c', '#26303a', '#7a1c22'); i = 0
    for z in np.arange(-4.15, 1.2, .66):
        if i in (3,): i += 1; continue
        san.bike(k, 16.95 + .036 * z + r.uniform(-.06, .06), z + r.uniform(-.05, .05), r.uniform(-7, 7), C[i % 10], 'vespa' if i in (4,) else 'wave', y=Y(17., z), cv=('#8f9598' if i == 6 else None)); i += 1
def things(k):
    Y = lambda x, z: g + float(level(x, z)); from block32 import bicycle
    # the kitchen's guests sit out here: chairs of blue plastic round two low tables
    for x, z, a in ((14.35, 5.05, 200), (13.72, 5.25, 150), (14.45, 4.30, -60), (13.30, 4.05, 20), (12.75, 4.55, 95), (13.45, 3.55, 5)):
        with k.at(x, Y(x, z), z, ry=a): san.chairblue(k)
    for x, z in ((14.0, 4.68), (13.1, 4.05 + .02)): y = Y(x, z); k.box(x - .26, y + .50, z - .26, x + .26, y + .525, z + .26, 'steelm', r=.006, lm=6); [k.box(x + a - .012, y, z + b - .012, x + a + .012, y + .50, z + b + .012, 'mt#7f8688', lm=0) for a in (-.22, .22) for b in (-.22, .22)]; k.cyl((x + .10, y + .525, z - .08), (x + .10, y + .64, z - .08), .035, 'pl#c23a30', n=9)
    # motorbikes and bicycles by the doors, as one leaves them
    for x, z, ry, c, kd in ((12.6, -10.35, 84, '#30343a', 'wave'), (13.2, -10.45, 78, '#8a1c1c', 'wave'), (12.7, -4.05, 95, '#9aa0a6', 'vespa'), (14.6, -12.4, 12, '#1b2a44', 'wave')): san.bike(k, x, z, ry, c, kd, y=Y(x, z))
    with k.at(12.12, Y(12.1, -5.6), -5.65, ry=88): bicycle(k, '#6f7a80')
    with k.at(14.85, Y(14.8, 1.95), 1.95, ry=70): bicycle(k, '#3f5a7a', '#2a2a2c')
    # washing on a line between two posts, by the small gate
    a, b = np.array([15.75, g + 2.35, -6.55]), np.array([14.7, g + 2.38, -9.55]); [k.cyl((p[0], Y(p[0], p[2]), p[2]), tuple(p + [0, .04, 0]), .02, 'mt#8a8f92', n=6) for p in (a, b)]; wire(k, tuple(a), tuple(b), .10, .004, mat='mt#c9c4b4'); r = np.random.default_rng(17); s = .3; i = 0; n = np.hypot(*(b - a)[[0, 2]]); [k.solid((p[0] - .05, g, p[2] - .05), (p[0] + .05, g + 2.4, p[2] + .05)) for p in (a, b)]
    while s < n - .75:
        kind = ('shirt', 'trousers', 'shirt', 'towel', 'cloth', 'shirt')[i % 6]; w = dict(shirt=.42, towel=.40, trousers=.38, cloth=.74)[kind]; u = (s + w / 2) / n; q = a + (b - a) * u
        with k.at(q[0], q[1] - .4 * u * (1 - u) - .01, q[2], ry=109 + r.uniform(-9, 9)): garment(k, kind, CL[r.integers(len(CL))], 900 + i)
        s += w + r.uniform(.03, .16); i += 1
    # plants in pots, basins, foam boxes along the front and by the ledge
    for x, z, r_, h, c, p, s, ph in ((11.95, -.42, .15, .28, 'pl#a85a3a', 'broad', 1, .5), (12.0, -3.35, .14, .26, 'concrete#a8a294', 'fine', 2, .45), (11.95, -6.75, .19, .34, 'pl#a85a3a', 'broad', 3, .7), (12.0, -10.0, .16, .28, 'pl#7a4a38', 'fine', 4, .5), (11.98, -11.5, .20, .30, 'concrete#a8a294', 'broad', 5, .8), (14.72, 5.50, .18, .30, 'pl#a85a3a', 'broad', 6, .6), (12.35, 5.45, .15, .26, 'pl#8a8f92', 'fine', 7, .4), (17.35, -8.3, .22, .36, 'concrete#a8a294', 'broad', 8, .9), (17.4, -9.1, .18, .30, 'pl#a85a3a', 'fine', 9, .6), (17.35, -10.2, .2, .32, 'pl#7a4a38', 'broad', 10, .85), (17.6, 2.1, .2, .34, 'concrete#a8a294', 'broad', 11, .8)): san.pot(k, x, z, r_, h, c, y=Y(x, z), plant=p, seed=300 + s, ph=ph)
    for x, z in ((17.25, -11.2), (12.05, 1.5)): y = Y(x, z); k.box(x - .28, y, z - .2, x + .28, y + .27, z + .2, 'pl#d9d8d0', r=.01, lm=8); bush(k, x - .28, z - .2, x + .28, z + .2, y + .24, .42, 60, 'fine', .24, 77)
    # odds and ends by the kitchen: a gas bottle, two buckets
    with k.at(11.75, Y(12., 3.05), 3.02): k.lathe([(1e-3, 0), (.15, .01), (.16, .05), (.16, .42), (.10, .52), (.05, .53), (.05, .58), (.07, .60), (1e-3, .61)], 'gl#c9ccd0', 16)
    for x, z, c in ((12.15, 5.75, 'pl#c23a30'), (12.0, 5.45, 'pl#2f6fb5')):
        with k.at(x, Y(x, z), z): k.lathe([(1e-3, .004), (.10, .004), (.135, .24), (.145, .245), (.13, .235), (.098, .014), (1e-3, .014)], c, 14)
def wire_fence(k):
    """iron stakes on the wall's top with barbed wire from one to the next"""
    r = np.random.default_rng(8); H = g + 1.77; X = lambda z: WF(z) - .11
    for a, b in ((-4.5, 4.9), (-13.3, -6.7)):
        Z = np.arange(a, b + .01, (b - a) / max(1, round((b - a) / 1.55))); [k.box(X(z) - .0125, H - .04, z - .012, X(z) + .0125, H + .52, z + .012, 'mt#4f4338', lm=0) for z in Z]
        for h in (.14, .30, .46):
            for p, q in zip(Z[:-1], Z[1:]): m = (p + q) / 2; k.tube([(X(p), H + h, p), (X(m) + r.uniform(-.02, .02), H + h - r.uniform(.0, .05), m), (X(q), H + h, q)], .004, 'mt#4f4338', n=3, caps=False); [k.box(X(z) - .018, H + h - .02, z, X(z) + .018, H + h + .012, z + .006, 'mt#4f4338', lm=0) for z in np.linspace(p, q, 9)[1:-1]]
def trees(k):
    """the old tree on the pavement that leans along the wall, one limb of it lying over the coping; the great dark one at the north end, its foot whitewashed; what the film sees from above: the creepers that had grown over wires and crowns along the street, not over the yard"""
    T1 = '#c6d2cc'; r = np.random.default_rng(95); S = lambda p, rad, m=9: stem(k, p, list(np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(rad)), rad)), m=m)
    S([(18.62, g + .10, -.26), (18.72, g + .75, -.50), (18.87, g + 1.4, -.86), (18.80, g + 2.2, -1.38), (18.62, g + 3.2, -2.35), (18.35, g + 4.3, -3.6), (18.2, g + 5.3, -4.6)], [.20, .175, .165, .15, .12, .09, .06]); S([(18.84, g + 1.75, -1.05), (18.70, g + 2.05, -.2), (18.45, g + 2.12, 1.1), (18.32, g + 2.25, 2.5), (18.15, g + 2.7, 3.5), (17.9, g + 3.6, 4.0)], [.11, .11, .10, .085, .07, .045]); S([(18.80, g + 2.1, -1.3), (19.05, g + 3.4, -1.3), (19.5, g + 4.8, -.6), (19.9, g + 5.8, .2)], [.12, .10, .08, .05]); S([(18.62, g + 3.2, -2.35), (18.0, g + 4.2, -2.6), (17.3, g + 5.0, -2.4)], [.08, .065, .04])
    P, N = [], []
    for c, a in (((17.3, g + 5.4, -2.2), (1.1, .8, 1.3)), ((18.7, g + 6.0, -4.9), (1.6, 1.0, 1.8)), ((20.0, g + 6.2, .2), (1.7, 1.1, 2.0)), ((18.2, g + 5.9, -3.2), (1.2, .8, 1.3)), ((19.2, g + 6.4, 2.6), (1.6, .9, 1.7)), ((17.8, g + 4.1, 4.0), (.8, .5, .8))): p, d = blob(r, 250, c, a); P.append(p); N.append(d)
    cards(k, np.concatenate(P), np.concatenate(N), .74, 'fine', r, T1); k.solid((18.4, g, -.95), (18.95, g + 2.4, -.05))
    # the great dark one: its trunk by the wall's end, limbs spreading at three metres
    x, z = 18.32, -12.46; S([(x, g + .1, z), (x + .05, g + 1.4, z + .05), (x - .05, g + 2.9, z + .1)], [.22, .20, .19, .185, .18, .17]); k.solid((x - .25, g, z - .25), (x + .25, g + 2.4, z + .25)); P, N = [], []
    for e, w in (((16.3, g + 5.4, -10.4), .12), ((20.4, g + 5.7, -10.2), .12), ((16.8, g + 5.8, -14.4), .10), ((20.2, g + 6.2, -14.2), .10), ((18.4, g + 7.4, -12.2), .11), ((17.8, g + 5.2, -9.0), .09), ((19.4, g + 4.6, -11.0), .08)):
        e = np.array(e); a = np.array([x - .05, g + 2.75, z + .1]); m = a + (e - a) * .5 + [0, .35, 0]; S([tuple(a), tuple(m), tuple(e)], [w, w * .9, w * .8, w * .65, w * .5, w * .35]); p, d = blob(r, 330, e + [0, .35, 0], (1.9, 1.15, 1.9)); P.append(p); N.append(d)
    cards(k, np.concatenate(P), np.concatenate(N), .80, 'broad', r, '#a9bba0')
    # a limb of the lane's tree reaches over the yard, its lowest sprays at the height of the roofs
    S([(14.10, g + 1.55, 6.36), (14.22, g + 2.5, 6.52), (14.55, g + 3.4, 6.2), (15.0, g + 4.2, 4.9), (15.35, g + 4.7, 3.0), (15.6, g + 4.8, 1.3)], [.105, .10, .09, .075, .06, .035]); P, N = [], []
    for c, a, n in (((15.2, g + 5.0, 3.0), (1.35, .75, 1.4), 300), ((15.9, g + 4.4, 1.0), (.9, .5, .9), 150), ((14.7, g + 4.9, 4.7), (1.0, .7, 1.0), 170)): p, d = blob(r, n, c, a); P.append(p); N.append(d)
    cards(k, np.concatenate(P), np.concatenate(N), .62, 'fine', r, '#cdd9b8')
    # the creepers, over the wires from pole to pole and the crowns under them, eight metres up; curtains of them hang by the poles and over the wall
    bush(k, 16.4, -12.2, 21.3, 4.4, g + 5.2, 2.2, 2900, 'fine', .74, 91, tint=T1); bush(k, 17.2, -7., 21., 4.9, g + 5.5, 1.9, 1300, 'vine', .5, 103, tint='#ccd6ba')
    hang(k, (18.32, -4.5), (18.46, 2.4), g + 1.1, g + 2.35, 260, (1, 0), 'vine', .40, 94); [hang(k, (x_, z_ - .4), (x_, z_ + .4), g + 2.6, g + 6.6, 150, (1, 0), 'vine', .4, 104 + i) for i, (x_, z_) in enumerate(((18.86, 3.6), (19.34, 1.8), (19.0, -1.3)))]
def frontyard(k):
    with k.light(8):
        for f in (floor, ground, roofs, shelter, things, wire_fence, trees):
            with k.tagged('front ' + f.__name__): f(k)
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); frontyard(k); m = k.done(); print(len(m['T']), 'triangles'); t = {}; [t.__setitem__(a, t.get(a, 0) + n) for a, n in k.tags]; print(t)
