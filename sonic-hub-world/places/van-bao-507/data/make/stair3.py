"""The home at the third staircase of block 222C, as it stood on the evening of 12 September 2010: the hall, the living room with its wall unit, the room behind it, the loggia. Metres: x east from the living room's
west wall, z south from its north wall (the one the unit stands on), y up from its floor. Sizes out of his own pictures (2008, 2009, 12/9 and 2/10/2010), each camera's place solved together with the room, the
floor's 30 cm tiles for a ruler (ways/room.py: the north side; m3e.py: the south side); EVIDENCE.md says what is a guess. What hung on the walls with a face or a name on it is drawn anew or left out."""
import sys; from house import *; from bedrooms import guitar; import mats, plants; M = mats.M; M.update(plants.MATS)
W, D, H, ST = 3.50, 4.66, 2.79, .08; P1, B1 = 4.77, 7.90; L0, L1 = 8.02, 9.12                     # the living room; the step up into the back room; the partition's south face, the back wall; the loggia
D0, D1, HD = 2.44, 3.27, 2.12; HW, HN = 2.30, -1.10                                              # the doorway in the north wall (its frame's outer edges); the hall's west wall and far wall
U0, U1, U2, U3 = .02, .65, 1.58, 2.19; ZU, ZL, UT = .48, .555, 1.94                               # the unit: wardrobe, the television's bay, the books' bay; how deep above and below; its top
_p = lambda m, **o: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=.5) | o
M.update(h3tile=dict(map='h3tile', nmap='h3tile_n', color='#ffffff', tile=[1.2, 1.2], rough=.2, nk=.5), h3wall=dict(color='#e3e9dc', nmap='paint_n', tile=[.6, .6], rough=.85, nk=.35), h3burr=dict(map='h3burr', color='#ffffff', tile=[1.2, 1.2], rough=.22), h3door=dict(map='h3door', color='#ffffff', tile=[1., 1.], rough=.24),
 h3rim=dict(map='honey', color='#ffe2c0', tile=[1.2, .6], rough=.22), h3set=dict(map='mahogany', color='#ffe6dc', tile=[1.2, .6], rough=.2), h3mat=dict(map='h3mat', nmap='h3mat_n', color='#ffffff', tile=[.96, .96], rough=.6, nk=.6), h3news=_p('h3news', rough=.9), h3plaid=dict(map='h3plaid', color='#ffffff', tile=[.62, .62], rough=.92),
 h3redfl=dict(map='h3redfl', color='#ffffff', tile=[.5, .5], rough=.9), h3pillow=dict(map='h3pillow', color='#ffffff', tile=[.42, .42], rough=.9), h3paint=_p('h3paint'), h3paint2=_p('h3paint2'), h3cert=_p('h3cert'), h3cal=_p('h3cal'), h3cake=_p('h3cake', rough=.35), h3toy=_p('h3toy', rough=.3), h3frost=_p('h3frost', rough=.3), h3snack1=_p('h3snack1', rough=.22), h3snack2=_p('h3snack2', rough=.22), h3snack3=_p('h3snack3', rough=.22),
 h3frame=dict(map='redwood', color='#c98a70', tile=[1.2, .6], rough=.3), bag=dict(color='#ffffff', rough=.25, two=True), mint=dict(color='#ffffff', rough=.3))
def wall(k, ax, c, a0, a1, y0, y1, sg, mat, holes=(), lm=None):
    if ax == 'x': o, u = ((c, y0, a1), (0, 0, -1.)) if sg > 0 else ((c, y0, a0), (0, 0, 1.)); f = (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0)) if sg > 0 else (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0))
    else: o, u = ((a0, y0, c), (1., 0, 0)) if sg > 0 else ((a1, y0, c), (-1., 0, 0)); f = (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0)) if sg > 0 else (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0))
    k.panel(o, u, (0, 1., 0), a1 - a0, y1 - y0, mat, [f(h) for h in holes], lm)
def floor(k, x0, z0, x1, z1, y, mat='h3tile', lm=None): k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, lm=lm, uv0=((x0 - .204) % 1.2, (.162 - z1) % 1.2))
def ceiling(k, x0, z0, x1, z1, y, mat='ceil'): k.panel((x0, y, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, mat)
def prof(k, poly, x0, x1, mat, **o):
    """an outline [(z, y), …] pulled along x"""
    with k.at(rz=90): k.extrude([(y, z) for z, y in poly], -x1, -x0, mat, top=True, bottom=True, lm=0, **o)
def drape(k, pts, mat, seed=1, amp=.02):
    """cloth thrown over things: a grid of heights [(x, z, y)…] rows"""
    k.net(np.array(pts, float), mat, two=True)
def heap(k, w, d, h, mat, seed=1, n=28, rough=.35):
    """something soft lying in a heap, its middle at the origin: a full round back, sunk here and there, with folds running out to its rim"""
    g = R(seed); u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, n + 1)); X, Z = u * np.sqrt(1 - .5 * v ** 2), v * np.sqrt(1 - .5 * u ** 2); r = np.hypot(X, Z); t = np.arctan2(Z, X); y = np.clip(1 - r ** 2.4, 0, 1) ** .62
    for _ in range(4): cx, cz, s, q = g.uniform(-.7, .7), g.uniform(-.7, .7), g.uniform(.18, .42), g.uniform(-.34, .16); y = y * (1 + q * np.exp(-((X - cx) ** 2 + (Z - cz) ** 2) / (s * s)))
    for _ in range(5): a, b, q = g.uniform(0, np.pi), g.uniform(-.7, .7), g.uniform(.05, .13) * rough / .35; e = X * np.cos(a) + Z * np.sin(a) - b + .12 * np.sin(4 * (Z * np.cos(a) - X * np.sin(a)) + g.uniform(0, 6)); y = y * (1 - q * np.exp(-(e / .055) ** 2)) + q * .5 * np.exp(-((e - .10) / .07) ** 2) * np.clip(1 - r ** 3, 0, 1)
    s = 1 + .06 * np.sin(t * 3 + g.uniform(0, 6)) + .04 * np.sin(t * 7 + g.uniform(0, 6)); k.net(np.stack([X * w / 2 * s, np.maximum(y * h, .0015), -Z * d / 2 * s], 2), mat)
# ─────────────────────────────────────────────── the shell
WIN = (.33, .79, 1.56, 2.12)                                                                    # the shelf-window in the partition: x, y, x, y
SW = (.35, ST + .73, 2.55, 2.18); SD = (2.72, ST, 3.40, 2.18)                                       # the back wall's sliding window and the door to the loggia
HWIN = (2.77, 1.405, 3.32, 2.065); ENT = (-1.0, 0, -.18, 2.03)                                    # the hall's barred window; the steel door to the stair, in the hall's east wall (z, y, z, y)
def shell(k):
    w = 'h3wall'
    floor(k, 0, 0, W, D, 0); ceiling(k, 0, 0, W, D, H); floor(k, HW, HN, W, .0, 0); ceiling(k, HW, HN, W, -.11, H); floor(k, 0, D, W, B1, ST); ceiling(k, 0, D, W, B1, H)
    k.panel((W, 0, D), (-1, 0, 0), (0, 1, 0), W - 2.16, ST, 'h3tile#e8d2c8', uv0=(.1, .1)); k.box(2.16, ST - .012, D - .012, W, ST + .001, D + .004, 'h3tile#d9c6ba', lm=0)
    wall(k, 'z', 0, 0, W, 0, H, 1, w, [(D0 + .02, 0, D1 - .02, HD - .02)]); wall(k, 'z', -.11, HW, W, 0, H, -1, w, [(D0 + .02, 0, D1 - .02, HD - .02)]); wall(k, 'x', 0, 0, D, 0, H, 1, w); wall(k, 'x', W, 0, P1, 0, H, -1, w)
    wall(k, 'x', HW, HN, -.11, 0, H, 1, w); wall(k, 'x', W, HN, -.11, 0, H, -1, w, [ENT]); wall(k, 'z', HN, HW, W, 0, H, 1, w, [HWIN])
    # the partition, its two faces, its end, the lintel over the way through
    q = (WIN[0], WIN[1], WIN[2], WIN[3]); wall(k, 'z', D, 0, 2.16, 0, H, -1, w, [q]); wall(k, 'z', P1, 0, 2.16, ST, H, 1, w, [q]); wall(k, 'x', 2.16, D, P1, 0, 2.32, 1, w); wall(k, 'z', D, 2.16, W, 2.32, H, -1, w); wall(k, 'z', P1, 2.16, W, 2.32, H, 1, w); k.quad((2.16, 2.32, D), (W, 2.32, D), (W, 2.32, P1), (2.16, 2.32, P1), w)
    wall(k, 'x', 0, P1, B1, ST, H, 1, w); wall(k, 'x', W, P1, B1, ST, H, -1, w); wall(k, 'z', B1, 0, W, ST, H, -1, w, [SW, SD])
    # the reveals of the back wall's openings
    for x0, y0, x1, y1 in (SW, SD): k.quad((x0, y0, L0), (x0, y0, B1), (x0, y1, B1), (x0, y1, L0), w); k.quad((x1, y0, B1), (x1, y0, L0), (x1, y1, L0), (x1, y1, B1), w); k.quad((x0, y1, B1), (x1, y1, B1), (x1, y1, L0), (x0, y1, L0), w); k.quad((x0, y0, L0), (x1, y0, L0), (x1, y0, B1), (x0, y0, B1), w)
    x0, y0, x1, y1 = HWIN; k.quad((x0, y0, HN), (x1, y0, HN), (x1, y0, HN - .12), (x0, y0, HN - .12), w); k.quad((x0, y0, HN - .12), (x0, y0, HN), (x0, y1, HN), (x0, y1, HN - .12), w); k.quad((x1, y0, HN), (x1, y0, HN - .12), (x1, y1, HN - .12), (x1, y1, HN), w)
    # a rounded edge of plaster where wall meets ceiling (his picture of 30/4/2009)
    for a, b in (((0, D - .03), (W, D - .03)), ((.03, 0), (.03, D))): pass
def solids(k):
    for b in ((-.2, 0, -.2, 0, H, D + 3.5), (W, 0, -1.3, W + .2, H, D + 3.6), (0, 0, -.12, D0 + .03, H, 0), (D1 - .03, 0, -.12, W, H, 0), (HW - .2, 0, -1.2, HW, H, -.1), (HW, 0, -1.3, W, H, HN), (0, 0, D, 2.16, H, P1), (0, 0, B1, SD[0] + .03, H, L0), (SD[2] - .03, 0, B1, W, H, L0), (0, 0, L1 - .1, W, H, L1 + .2)): k.solid(b[:3], b[3:])
# ─────────────────────────────────────────────── the doors
def doors(k):
    f = 'h3frame'
    for x0, x1 in ((D0, D0 + .055), (D1 - .055, D1)): k.box(x0, 0, -.125, x1, HD - .055, .016, f, r=.006, grain='y', lm=0); k.box(x0 + .012, 0, .016, x1 - .012, HD - .06, .021, f, r=.003, lm=0)
    k.box(D0, HD - .055, -.125, D1, HD, .016, f, r=.006, grain='x', lm=0); k.box(D0 + .05, 0, -.11, D1 - .05, .012, 0, 'h3tile#b9a498', lm=0)
    # the leaf stands open against the room's east side: two panels, over them the frosted pane with its scroll
    with k.at(D1 - .075, .008, .03, ry=-90): leaf(k, .74, 2.05, f, [rect(.10, .12, .64, .86)], handle=(.69, 1.0)); [k.box(.10, .98, s * .0195 - (.004 if s < 0 else 0), .64, 1.93, s * .0195 + (.004 if s > 0 else 0), f, lm=0) for s in (1, -1)]; k.picture((.13, 1.01, .025), (.61, 1.01, .025), (.61, 1.90, .025), (.13, 1.90, .025), 'h3frost', lm=40); k.quad((.61, 1.01, -.025), (.13, 1.01, -.025), (.13, 1.90, -.025), (.61, 1.90, -.025), 'h3frost', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=40); k.solid((0, 0, -.03), (.74, 2, .03))
    # the steel door to the stair: a pressed lower panel, bars with curls over mint glass above
    z0, _, z1, y1 = ENT; X = W + .03; c = 'pl#dcdfd6'
    k.quad((X + .05, 0, z0), (X + .05, 0, z1), (X + .05, y1, z1), (X + .05, y1, z0), 'gl#7fae9c', lm=24); [k.box(X - .03, 0, z, X + .05, y1, z + .045, c, r=.004, lm=0) for z in (z0, (z0 + z1) / 2 - .022, z1 - .045)]; [k.box(X - .03, y, z0, X + .05, y + .05, z1, c, r=.004, lm=0) for y in (0, .82, y1 - .05)]; k.box(X, .05, z0 + .04, X + .03, .82, z1 - .04, c, lm=20)
    for a, b in ((z0 + .045, (z0 + z1) / 2 - .022), ((z0 + z1) / 2 + .023, z1 - .045)):
        k.box(X - .008, .12, a + .05, X, .75, b - .05, 'pl#cfd2c8', r=.01, lm=0); [k.box(X - .005, .87, z, X + .009, y1 - .05, z + .012, c, lm=0) for z in np.linspace(a + .04, b - .052, 4)]; [k.box(X - .008, y, a, X + .006, y + .012, b, c, lm=0) for y in (1.18, 1.62)]
        for y in (1.30, 1.50):
            for s in (-1, 1): m = (a + b) / 2; k.tube([(X - .002, y + .06 * math.sin(t), m + s * (.045 + .045 * math.cos(t))) for t in np.linspace(0, 5.2, 11)], .005, c, n=4, caps=False)
    k.cyl((X - .05, 1.02, z1 - .08), (X - .05, 1.02, z1 - .02), .012, 'steel', n=8); k.box(X - .06, .96, z1 - .09, X - .03, 1.1, z1 - .05, 'steel', r=.004, lm=0)
    # the hall's window
    x0, y0, x1, y1 = HWIN; k.quad((x0, y0, HN - .10), (x1, y0, HN - .10), (x1, y1, HN - .10), (x0, y1, HN - .10), 'mint#9fc8b8', lm=30); g = 'pl#c9cdbf'; z = HN - .03
    [k.box(x, y0, z, x + .012, y1, z + .012, g, lm=0) for x in np.linspace(x0, x1 - .012, 5)]; [k.box(x0, y, z - .004, x1, y + .012, z + .008, g, lm=0) for y in np.linspace(y0, y1 - .012, 6)]; [k.tube([(x0 + (x1 - x0) * .625 + sx * (.035 + .035 * math.cos(t)), y0 + (y1 - y0) * f_ + .045 * math.sin(t), z + .012) for t in np.linspace(0, 5.2, 11)], .005, g, n=4, caps=False) for sx in (-1, 1) for f_ in (.36, .54)]
def hall(k):
    k.box(2.62, .001, -.52, 3.22, .012, -.14, 'cl#8a1a22', lm=20)
    for x, z, ry, c in ((2.56, -.86, 20, '2a2a2e'), (2.78, -.93, -12, '4a3a30'), (3.02, -.90, 6, '7a7a82'), (3.24, -.80, 30, 'b0406a'), (2.95, -.70, -30, 'c9a23a'), (2.62, -.66, 80, '3a3a3e')):
        with k.at(x, .002, z, ry=ry): sandal(k, c, 1)
    with k.at(2.55, .012, -.36): heap(k, .34, .2, .05, 'cl#b9bcb6', 5)
    with k.at(HW + .02, 1.5, -.6, ry=90): switch(k, .12, .075, 2)
    with k.at((HW + W) / 2, H - .10, -.6): k.lathe([(1e-3, 0), (.045, .012), (.05, .04), (.035, .07), (.03, .1)], 'gl#e6e6dc', 14)
# ─────────────────────────────────────────────── the wall unit
def knob(k, x, y, z):
    with k.at(x, y, z, rx=90): k.lathe([(.008, 0), (.008, .008), (.017, .014), (.015, .022), (1e-4, .025)], 'gl#5a1f10', 12)
def pull(k, x, y0, y1, z): k.tube([(x, y0, z), (x, y0 + .008, z + .02), (x, (y0 + y1) / 2, z + .024), (x, y1 - .008, z + .02), (x, y1, z)], .0045, 'brass', n=6); [k.box(x - .009, y - .009, z, x + .009, y + .009, z + .003, 'brass', lm=0) for y in (y0, y1)]
def unit(k):
    rim, burr, door = 'h3rim', 'h3burr', 'h3door'; r, m = .495, .69; s1, s2, t1, t2 = 1.254, 1.543, 1.015, 1.40; pw = .032
    # the wardrobe: one tall door over two rows of drawers
    zw = .585; k.box(U0, .07, .01, U1 - .012, UT, zw - .02, door, r=.004, grain='y', skip='z'); [k.box(x, 0, zw - .035, x + .03, UT, zw, rim, r=.007, grain='y') for x in (U0, U1 - .042)]; k.box(U0 + .03, UT - .05, zw - .03, U1 - .04, UT, zw - .002, rim, r=.006, grain='x'); k.box(U0 + .03, .07, zw - .03, U1 - .04, .10, zw - .004, rim, r=.006, grain='x'); k.box(U0 + .03, .585, zw - .03, U1 - .04, .61, zw - .002, rim, r=.006, grain='x'); k.box(U0 + .033, .615, zw - .022, U1 - .045, UT - .054, zw - .005, door, r=.003, grain='y'); pull(k, U1 - .075, 1.13, 1.25, zw - .005)
    for y0, y1 in ((.105, .335), (.345, .58)): k.box(U0 + .033, y0, zw - .022, U1 - .045, y1, zw - .006, door, r=.003, grain='x'); [knob(k, x, (y0 + y1) / 2, zw - .006) for x in (U0 + .13, U1 - .16)]
    for x0, x1, bays in ((U1, U2, 2), (U2, U3, 1)):
        a, b = x0 + pw, x1 - pw
        # sides, bottom, the posts: straight below, then a bend back to the shallower part above
        k.box(x0, .07, .012, x0 + .018, r, ZL - .03, door, lm=30); k.box(x1 - .018, .07, .012, x1, r, ZL - .03, door, lm=30); k.box(x0, r, .012, x0 + .018, UT, ZU - .03, door, lm=30); k.box(x1 - .018, r, .012, x1, UT, ZU - .03, door, lm=30); k.box(a, .075, .02, b, .10, ZL - .02, door, lm=30)
        for q in (x0 + .001, x1 - pw + .001): k.box(q, 0, ZL - .035, q + pw - .002, r + .01, ZL, rim, r=.008, grain='y'); prof(k, [(ZL - .035, r + .01), (ZL, r + .01), (ZL - .006, r + .045), (ZU + .03, r + .085), (ZU + .004, r + .125), (ZU, m + .02), (ZU - .035, m + .02)], q, q + pw - .002, rim); k.box(q, m + .02, ZU - .035, q + pw - .002, UT, ZU, rim, r=.008, grain='y')
        k.box(a, .072, ZL - .03, b, .10, ZL + .004, rim, r=.01, grain='x'); k.box(x0, r - .014, .02, x1, r + .008, ZL - .012, door, lm=20); k.box(a, r - .014, ZL - .03, b, r + .012, ZL + .006, rim, r=.01, grain='x')
        w = (b - a) / bays
        for i in range(bays): k.box(a + i * w + .002, .104, ZL - .024, a + (i + 1) * w - .002, r - .018, ZL - .006, burr if bays == 2 else door, r=.003, grain='y', lm=60); pull(k, a + w - .035 if (bays == 2 and i == 0) else a + i * w + .035, .27, .365, ZL - .006)
        k.box(a, m - .025, .02, b, m, ZU - .004, door, lm=30); k.box(a, m - .024, ZU - .03, b, m + .004, ZU + .012, rim, r=.01, grain='x')
        # what lies between: a drawer, and in the television's bay the slot for the player
        zf = ZU - .004
        if bays == 2:
            xm = a + .53; k.box(xm, r + .012, zf - .02, xm + .022, m - .026, zf + .003, rim, r=.004, grain='y', lm=0); k.box(xm + .024, r + .014, zf - .018, b - .001, m - .028, zf, burr, r=.003, grain='x'); knob(k, (xm + b) / 2 + .01, (r + m) / 2, zf)
            P_ = (a + .03, r + .066, xm - .04, r + .126); k.panel((a, r + .012, zf - .004), (1, 0, 0), (0, 1, 0), xm - a, m - .026 - r - .012, burr, [(P_[0] - a, P_[1] - r - .012, P_[2] - a, P_[3] - r - .012)], turn=1); k.box(P_[0] - .02, P_[1] - .02, .1, P_[2] + .02, P_[3] + .02, .12, 'dark', lm=0); k.box(P_[0] + .02, P_[1] + .002, .16, P_[2] - .03, P_[3] - .008, zf - .02, 'gl#1c1d20', r=.003, lm=0); k.box(P_[0] + .03, P_[1] + .016, zf - .02, P_[2] - .06, P_[1] + .024, zf - .018, 'pl#5a5e64', lm=0)
        else: k.box(a, r + .014, zf - .018, b, m - .028, zf, door, r=.003, grain='x'); [knob(k, x, (r + m) / 2, zf) for x in (a + .10, b - .13)]
        for y in ((s1, s2) if bays == 2 else (t1, t2)): k.box(x0 + .018, y - .022, .02, x1 - .018, y, ZU - .02, door, lm=34); k.box(a, y - .024, ZU - .045, b, y + .003, ZU - .008, rim, r=.01, grain='x')
        k.box(x0, UT - .022, .012, x1, UT, ZU - .01, door, lm=30); k.box(a, UT - .03, ZU - .035, b, UT + .003, ZU + .004, rim, r=.008, grain='x')
        g0 = s2 if bays == 2 else t2; k.box(x0 + .018, (s1 if bays == 2 else m), .012, x1 - .018, UT, .02, door, skip='z', lm=30)
        for i, z in ((0, ZU - .022), (1, ZU - .032)): c = (a + b) / 2; k.quad((a if i else c - .02, g0 + .004, z), (c + .02 if i else b, g0 + .004, z), (c + .02 if i else b, UT - .03, z), (a if i else c - .02, UT - .03, z), 'glass', lm=0)
    k.solid((0, 0, 0), (U3, UT, ZL)); ontheshelves(k, s1, s2, t1, t2, m)
def tvtube(k):
    """a grey tube television, 21 inches, switched off"""
    a = 'pl#4b4e54'; k.box(-.25, 0, -.02, .25, .415, .05, a, r=.014); k.box(-.21, .03, -.36, .21, .37, -.01, 'pl#2e3034', r=.05); k.box(-.215, .085, .05, .215, .39, .056, 'gl#17181a', r=.004, lm=0); k.sheet(lambda u, v: np.array([(u - .5) * .40, .098 + v * .28, .0575 + .012 * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)]), 10, 8, 'tvglass', uv='unit', lm=0); k.box(-.24, .012, .05, .24, .07, .054, 'pl#33353a', r=.003, lm=0); [k.box(.06 + i * .03, .03, .054, .075 + i * .03, .04, .058, 'pl#5a5d63', lm=0) for i in range(5)]; k.box(-.03, .035, .054, .03, .05, .0555, 'pl#8a8d92', lm=0)
def ontheshelves(k, s1, s2, t1, t2, m):
    with k.at(.955, m, .36): tvtube(k)
    with k.at(.90, m + .416, .24): k.box(-.08, 0, -.05, .06, .05, .05, 'pl#1a1a1c', r=.004); [k.cyl((.03 + s * .01, .05, 0), (.03 + s * .10, .24, -.05), .004, 'pl#1c1c1e', n=6) for s in (-1, 1.3)]
    wire(k, [(.98, m + .43, .2), (1.02, 1.17, .12), (1.06, 1.22, .06)]); wire(k, [(.94, m + .43, .16), (.97, 1.18, .08), (.95, 1.23, .05)])
    # the silver loudspeaker with its round eye, a black amplifier over it, the green toy
    with k.at(1.335, m, .33): k.box(-.10, 0, -.2, .10, .31, .07, 'pl#b9bdc2', r=.006); k.box(-.098, .165, .07, .098, .308, .076, 'me#c9ccd0', r=.004, lm=0); o = np.linspace(0, 2 * math.pi, 28, endpoint=False); k.cyl((-.012, .235, .076), (-.012, .235, .080), .055, 'pl#7d8288', n=26); k.cyl((-.012, .235, .08), (-.012, .235, .0805), .046, 'dark', n=24); [k.box(-.012 - .002, .235, .081, -.012 + .002, .235 + .044, .083, 'pl#8a8e94', lm=0) for _ in (0,)]; [k.cyl((.078, .19 + i * .032, .076), (.078, .19 + i * .032, .084), .008, 'pl#8f949a', n=10) for i in range(4)]; k.tube([(-.08, .15, .073), (-.07, .07, .082), (0, .02, .084), (.07, .07, .082), (.08, .15, .073)], .006, 'gl#1a1b1d', n=6); k.sheet(lambda u, v: np.array([(u - .5) * .15 * (1 - .75 * (1 - v)), .03 + v * .12, .074 + .014 * np.sin(np.pi * u) * v]), 8, 6, 'pl#d9dcdf', lm=0)
    k.box(1.19, m + .312, .08, 1.545, m + .372, .37, 'gl#18191b', r=.004); k.box(1.30, m + .335, .37, 1.44, m + .355, .372, 'gl#2e3338', lm=0); [k.cyl((x, m + .345, .37), (x, m + .345, .378), .009, 'pl#4a4d52', n=10) for x in (1.215, 1.24, 1.265)]; k.box(1.25, m + .372, .2, 1.42, m + .392, .34, 'pl#6d7076', r=.006)
    with k.at(1.487, m, .42): k.lathe([(.024, 0), (.026, .01), (.02, .05), (.023, .055), (.014, .085), (.016, .09), (1e-4, .118)], 'mt#1f7a3a', 12); [k.ball(a, b, c, .0045, 'mt#' + q, 5, 4) for a, b, c, q in ((.02, .03, .012, 'd8322c'), (-.012, .06, .018, 'e8c23a'), (.004, .09, .014, 'e8e6e0'))]
    # the stereo, its little speakers, a red box, a yellow duck
    for x in (.745, 1.475): k.box(x - .055, s1, .30, x + .055, s1 + .17, .43, 'pl#c3c7ca', r=.01); k.box(x - .042, s1 + .02, .43, x + .042, s1 + .15, .432, 'pl#8f9498', lm=0)
    k.box(.84, s1, .12, 1.25, s1 + .075, .40, 'me#bfc3c6', r=.003); k.box(.98, s1 + .02, .40, 1.10, s1 + .055, .402, 'gl#16181a', lm=0); [k.cyl((x, s1 + .037, .40), (x, s1 + .037, .412), r_, 'me#aab0b4', n=14) for x, r_ in ((.88, .016), (1.20, .02), (1.155, .009))]; k.box(.86, s1 + .077, .14, 1.23, s1 + .117, .39, 'me#cdd0d2', r=.003); k.box(.90, s1 + .09, .39, 1.05, s1 + .10, .3915, 'gl#1b1d20', lm=0); k.box(.82, s1 + .119, .2, 1.02, s1 + .172, .36, 'pa#b8161c', r=.002)
    with k.at(1.365, s1, .38): k.ball(0, .035, 0, .034, 'gl#e8c21c', 12, 8, sy=.95); k.ball(0, .083, .008, .023, 'gl#e8c21c', 10, 7); k.box(-.008, .076, .028, .008, .084, .042, 'pl#e0702a', r=.003, lm=0)
    # behind the glass: the tea things, glasses upside down, a vase, a shell
    with k.at(.76, s2, .30): vase(k, .15, .03, 'e9eef4')
    for i, x in enumerate((.86, .925, .99, 1.055)):
        with k.at(x, s2, .22 + .03 * (i % 2), rx=0): k.lathe([(.03, 0), (.031, .002), (.027, .085), (1e-4, .088)], 'cup', 14)
    for x, z in ((.86, .37), (.94, .39), (1.02, .37), (1.10, .38)):
        with k.at(x, s2, z): cup(k, .027, .035, 'eef1f2'); plate(k, .045, 'f0f2f2')
    with k.at(1.20, s2, .33): k.lathe([(.03, 0), (.05, .02), (.052, .05), (.035, .078), (.012, .085), (.012, .095), (1e-4, .10)], 'gl#eceeec', 18); k.tube([(.045, .03, 0), (.075, .045, 0), (.09, .075, 0)], .007, 'gl#eceeec', n=6); k.tube([(-.045, .065, 0), (-.075, .06, 0), (-.07, .03, 0), (-.045, .025, 0)], .005, 'gl#eceeec', n=6)
    k.box(1.30, s2, .22, 1.40, s2 + .13, .30, 'cl#a81c22', r=.006)
    with k.at(1.475, s2, .32): k.lathe([(.03, 0), (.05, .03), (.045, .07), (.02, .12), (1e-4, .16)], 'gl#e6dccb', 10); [k.cyl((.04 * math.cos(a), .05, .04 * math.sin(a)), (.085 * math.cos(a), .08, .085 * math.sin(a)), .007, 'gl#dccbb4', r1=.002, n=5) for a in (0, 1.2, 2.4, 3.8, 5.)]
    # the books' bay: comics in a row, more lying on them, old ones standing on those; a black torch
    a = U2 + .036
    with k.at(a, m, .44): bookrow(k, .52, .176, .115, 3, .02, ['2f8a4a', 'd8d23a', 'e8e6e0', 'f0f0ee', '3a5aa8', 'e06a8a', 'f4f2ea', '30303a', '34343e', 'e8e8e6', 'c8322c', 'f2e6a0', 'dfe8f0'], (.011, .0135))
    for x0, x1, n, s in ((a + .005, a + .20, 9, 1), (a + .215, a + .40, 8, 2)):
        g = R(s + 60); y = m + .182
        for i in range(n): h = g.uniform(.009, .015); c = ['2f5fa8', '7a4a8a', 'e8e2d0', '3a6ab8', 'c8923a', 'efe9d8', 'b83a30', '4a7ac0', 'e0b84a'][int(g.integers(9))]; k.box(x0 + g.uniform(0, .008), y, .30, x1 - g.uniform(0, .02), y + h, .44 - g.uniform(0, .008), 'pa#' + c, lm=0); k.box(x0 + .05, y + h * .3, .4401 - .0, x1 - .06, y + h * .7, .4405, 'pa#e8dfc6', lm=0) if i % 2 else None; y += h + .0006
    with k.at(a + .41, m + .18, .43): bookrow(k, .115, .125, .10, 8, 0, ['a89878', 'b8a88a', '8f8468', 'c4b89a'], (.014, .02))
    with k.at(a + .44, m, .45): k.lathe([(.017, 0), (.017, .05), (.013, .055), (.013, .11), (.019, .125), (.021, .165), (.018, .168)], 'gl#141416', 14)
    # discs, the clock in its wooden case, a black box, a bottle, the picture in a gilt frame, a green box
    for i in range(15): c = ['1f2a3a', 'c9ccd0', '3a7aa8', '4a6a3a', '2a2a2e', 'b8c23a'][i % 6]; k.box(a + .01 + .004 * (i % 3), t1 + i * .0105, .24, a + .15 + .003 * (i % 2), t1 + i * .0105 + .0098, .38, 'gl#' + c, lm=0)
    with k.at(a + .245, t1 + .085, .36): o = arch(-.055, 0, .055, .13, .05, 10); field(k, o, [(0, -.03), (0, .02), (.008, .028)], 'gl#8a4a1c'); k.cyl((0, .072, .027), (0, .072, .031), .042, 'brass', n=24); k.cyl((0, .072, .031), (0, .072, .0315), .037, 'pl#e4e2cf', n=24); k.box(-.0015, .072, .0317, .0015, .10, .0322, 'dark', lm=0); k.box(0, .0705, .0317, .02, .0735, .0322, 'dark', lm=0)
    k.box(a + .17, t1, .20, a + .42, t1 + .084, .40, 'gl#17181a', r=.004); k.box(a + .42, t1, .33, a + .45, t1 + .09, .36, 'pl#1b1b1d', r=.004, lm=0)
    with k.at(a + .50, t1, .34): bottle(k, .20, .033, 'cfd8c8', 'e9ece8', .4, '6fae3a')
    with k.at(a + .485, t1, .42): cup(k, .032, .055, 'eceae4')
    with k.at(a + .20, t2 + .125, .28, rx=-9): frame(k, .19, .24, 'h3paint', mat='brass', t=.026, d=.016)
    k.box(a + .40, t2, .28, a + .475, t2 + .20, .345, 'gl#143a2a', r=.002); k.box(a + .402, t2 + .09, .345, a + .473, t2 + .13, .3455, 'pl#c9b04a', lm=0)
    with k.at(a + .035, t2, .38): bottle(k, .10, .02, 'f0f0ec', 'd8dce0', .5)
    with k.at(a + .33, t2, .40): k.lathe([(.022, 0), (.03, .012), (.02, .03), (.006, .04), (.006, .055), (1e-4, .06)], 'brass', 12)
    k.box(a + .30, t2, .43, a + .52, t2 + .035, .455, 'gl#2a2c30', r=.003, lm=0); [k.box(a + .06 + i * .045, t2, .42, a + .09 + i * .045, t2 + .02, .44, 'pl#' + c, r=.003, lm=0) for i, c in enumerate(('c84a6a', '3a5a8a', 'e8e2d0'))]
    # on its top: a plate on a stand, a box, a cap
    with k.at(1.26, UT, .22, rx=-14):
        with k.at(0, .125, 0, rx=90): k.lathe([(1e-4, 0), (.09, .0), (.122, .014), (.12, .018), (.088, .006), (1e-4, .005)], 'gl#f2f3f0', 36); k.disc(.047, .0068, 'gl#e8e2c0', 24); k.disc(.036, .0074, 'gl#b8322a', 5)
        [k.cyl((s * .05, 0, -.02), (s * .045, .10, -.03), .005, 'gl#1a1a1c', n=5) for s in (-1, 1)]; k.box(-.06, 0, -.03, .06, .02, .035, 'gl#1a1a1c', r=.004, lm=0)
    k.box(1.76, UT, .12, 1.98, UT + .03, .34, 'pa#3f4a5c', r=.003); k.box(1.86, UT + .03, .2, 1.95, UT + .10, .29, 'pl#6a7078', r=.006); k.box(.72, UT, .2, .96, UT + .10, .40, 'pa#a8322c', r=.004)
def northwall(k):
    with k.at(.83, 2.575, 0): tubelamp(k, 1.24, 0, 'tube'); k.box(-.08, -.004, 0, -.01, .05, .045, 'white', r=.004)
    # the board of switches on the pier, the wires along the ceiling and their box
    k.box(U3 + .07, 1.06, 0, U3 + .175, 1.32, .012, 'pl#e6e6da', r=.002); [k.box(U3 + .085, y, .012, U3 + .125, y + .05, .02, 'pl#d8d2b4', r=.003, lm=0) for y in (1.08, 1.25)]; k.box(U3 + .09, 1.16, .012, U3 + .15, 1.215, .017, 'pl#f0f0e8', r=.003, lm=0); k.box(3.30, 2.52, 0, 3.41, 2.60, .05, 'pl#e4e6e0', r=.004)
    wire(k, [(2.08, 2.6, .006), (2.7, 2.655, .006), (3.33, 2.60, .006)], '3a3c3e', .003); wire(k, [(1.95, UT + .02, .02), (1.98, 2.3, .006), (2.0, 2.58, .006)], '2c2c2e', .0025); wire(k, [(.02, 2.62, .02), (.4, 2.66, .006), (.8, 2.61, .006)], '3a3c3e', .003)
# ─────────────────────────────────────────────── the settees of dark red wood: lattice backs, arms on two balls
def settee(k, L, backs=2, heapable=True, D_=.66):
    m = 'h3set'; s = .41; pw = .07
    for sx in (-1, 1):
        x = sx * (L / 2 - pw / 2)
        for z in (.05, D_ - .04): k.box(x - pw / 2, 0, z - pw / 2, x + pw / 2, .50, z + pw / 2, m, r=.006, grain='y')
        k.box(x - .028, .455, .05, x + .028, .50, D_ - .05, m, r=.005, grain='z'); k.box(x - .02, .10, .05, x + .02, .17, D_ - .05, m, r=.004, grain='z'); k.box(x - .02, s - .11, .05, x + .02, s - .02, D_ - .05, m, r=.004, grain='z')
        for z in np.linspace(.15, D_ - .15, 4): k.box(x - .009, .17, z - .022, x + .009, .46, z + .022, m, grain='y', lm=0)
        for z in (.13, D_ - .09): k.ball(x, .528, z, .032, m, 14, 9, sy=.9)
        k.box(x - .046, .555, .02, x + .046, .59, D_ - .01, m, r=.014, grain='z')
        with k.at(x, .555, D_ - .012): k.lathe([(.040, 0), (.046, .010), (.046, .025), (.040, .035), (1e-4, .035)], m, 18, a0=180, a1=360)
    n = max(2, int(round((L - 2 * pw) / .13)))
    for i in range(3): z0 = .07 + i * (D_ - .10) / 3; k.box(-L / 2 + pw, s - .024, z0, L / 2 - pw, s, z0 + (D_ - .10) / 3 - .003, m, r=.004, grain='x')
    k.box(-L / 2 + pw, s - .115, D_ - .062, L / 2 - pw, s - .024, D_ - .035, m, r=.004, grain='x'); k.box(-L / 2 + pw, .11, D_ / 2 - .02, L / 2 - pw, .16, D_ / 2 + .02, m, r=.004, grain='x', lm=0)
    with k.at(0, 0, .06, rx=-7):
        k.box(-L / 2 + .03, .42, -.018, L / 2 - .03, .48, .018, m, r=.004, grain='x'); w = min(.52, (L - .12) / backs - .06); step = (L - .10) / backs
        for i in range(backs):
            c = -L / 2 + .05 + (i + .5) * step; a, b = c - w / 2, c + w / 2; [k.box(q - .02, .46, -.016, q + .02, .87, .016, m, r=.004, grain='y') for q in (a + .02, b - .02)]; k.box(a - .015, .845, -.022, b + .015, .905, .022, m, r=.008, grain='x'); k.box(a, .56, -.014, b, .60, .014, m, r=.003, grain='x', lm=0); y0, y1 = .60, .85; f = .01
            ribbon(k, [(a + .04, y0), (c, y1)], .026, -f, f, m); ribbon(k, [(b - .04, y0), (c, y1)], .026, -f, f - .001, m); ribbon(k, [(a + .04, y1), (c, y0)], .026, -f, f + .0005, m); ribbon(k, [(b - .04, y1), (c, y0)], .026, -f, f - .0005, m)
    k.solid((-L / 2, 0, 0), (L / 2, .8, D_))
def keyboard(k, L=.94):
    """an electric keyboard, 61 keys, black"""
    b = 'pl#1b1c1f'; k.box(-L / 2, 0, -.19, L / 2, .055, .19, b, r=.012); prof(k, [(-.19, .05), (.045, .05), (.04, .072), (-.17, .118), (-.19, .11)], -L / 2 + .004, L / 2 - .004, 'pl#202226')
    with k.at(0, .072, .04, rx=11.5):
        k.box(-.07, .001, -.12, .07, .003, -.075, 'gl#c8892a', lm=0); [k.box(-L / 2 + .02 + s * (L - .20), .0, -.20, -L / 2 + .18 + s * (L - .20), .004, -.05, 'pl#17181a', lm=0) for s in (0, 1)]; [k.box(-.24 + (i % 9) * .02 + (.33 if i % 18 > 8 else 0) * 1., .001, -.12 + (i // 18) * .03, -.228 + (i % 9) * .02 + (.33 if i % 18 > 8 else 0), .0055, -.108 + (i // 18) * .03, 'pl#' + ('6a6e74' if i % 5 else 'a83a2a'), lm=0) for i in range(54)]
    x0, x1 = -L / 2 + .035, L / 2 - .035; n = 36; w = (x1 - x0) / n
    for i in range(n): k.box(x0 + i * w + .0007, .05, .048, x0 + (i + 1) * w - .0007, .068, .178, 'gl#f1f0ea', skip='yz', lm=0)
    for i in range(n - 1):
        if i % 7 in (0, 1, 3, 4, 5): k.box(x0 + (i + .7) * w, .068, .048, x0 + (i + 1.3) * w, .079, .130, 'gl#101012', skip='yz', lm=0)
def westside(k):
    # by the wardrobe the settee with the blue bag and the toys; then the armchair, the keyboard laid across its arms
    with k.at(0, 0, 1.24, ry=90): settee(k, 1.12, 2)
    with k.at(.33, .41, .97): heap(k, .36, .32, .22, 'bag#2f7fc4', 3)
    with k.at(.30, .41, 1.30): heap(k, .28, .24, .07, 'cl#c84a5a', 8); 
    with k.at(.46, .41, 1.52, ry=30): box(k, .20, .08, .13, 'd8c23a'); k.ball(.02, .11, .0, .035, 'pl#3a9a4a', 10, 7); k.cyl((-.10, .09, .02), (.12, .10, -.03), .008, 'pl#e07a2a', n=6)
    with k.at(0, 0, 2.22, ry=90): settee(k, .80, 1)
    with k.at(.33, .592, 2.24, ry=90): keyboard(k, .94)
    with k.at(.20, .592 + .115, 2.46, rx=0): k.lathe([(.122, 0), (.125, .004), (.125, .05), (.129, .052), (.129, .072), (.12, .078), (1e-4, .08)], 'gl#b3161c', 40, sharp=(3,)); k.disc(.088, .0802, 'gl#e8d9b4', 30); k.disc(.074, .0806, 'gl#a8443a', 30); k.lathe([(.1255, .008), (.1255, .042)], 'gl#e6cf9a', 40)
    with k.at(.34, .41, 2.11): pillow(k, .42, .36, .13, 'h3pillow')
    with k.at(.32, .45, 2.36): heap(k, .34, .36, .10, 'cl#5a5f3c', 21)
    with k.at(.42, .53, 2.12): heap(k, .26, .20, .08, 'cl#e8e8e4', 22)
    with k.at(.36, 0, 2.22): basin(k, .30, .42, .17, '3a7ab4'); [k.box(-.155, .03 + i * .035, -.21 + j * .06, .155, .045 + i * .035, -.19 + j * .06, 'pl#4a8ac4', lm=0) for i in range(3) for j in range(8)]
    # the other keyboard on its black stand, a low dark stool under it
    with k.at(.19, .70, 3.30, ry=90): keyboard(k, .92)
    [k.box(.02, .665, z, .36, .70, z + .04, 'pl#161618', r=.004, lm=0) for z in (3.0, 3.56)]; [beam(k, (.19, .02, 3.02 + a), (.19, .67, 3.58 - a), .03, .035, 'pl#161618') for a in (0, .56)]; [k.box(.0 + .02, 0, z, .42, .03, z + .04, 'pl#161618', r=.004, lm=0) for z in (3.0, 3.56)]; k.solid((0, 0, 2.84), (.38, .78, 3.74))
    # the wall over it: the socket and its cables, the painting, the fan on its bracket; the certificate, the calendar
    with k.at(.0, 1.36, 3.34, ry=90): socket(k); k.box(-.03, .02, .009, .02, .05, .045, 'pl#1a1a1c', r=.004, lm=0)
    wire(k, [(.03, 1.36, 3.33), (.05, 1.12, 3.42), (.06, .84, 3.50)]); wire(k, [(.03, 1.38, 3.36), (.05, 1.05, 3.24), (.08, .84, 3.10)]); wire(k, [(.012, 2.25, 3.02), (.012, 1.7, 3.05), (.02, 1.2, 3.02), (.03, .85, 3.0)])
    with k.at(.004, 1.80, 3.04, ry=90): frame(k, .43, .43, 'h3paint', mat='gl#1c1614', t=.035, d=.022)
    with k.at(.004, 1.87, 4.02, ry=90): frame(k, .34, .27, 'h3cert', mat='h3frame', t=.02, d=.014)
    with k.at(.006, 1.18, 4.02, ry=90): k.picture((-.19, 0, .003), (.19, 0, .003), (.19, .60, .003), (-.19, .60, .003), 'h3cal', lm=50); [k.cyl((-.20, y, .006), (.20, y, .006), .008, 'gl#5a2a18', n=8) for y in (0, .60)]; wire(k, [(-.12, .60, .004), (0, .66, .002), (.12, .60, .004)], '3a3a3c', .0015)
    with k.at(.0, 2.27, 3.04, ry=90): k.box(-.05, -.09, 0, .05, .05, .06, 'pl#24262b', r=.008); k.cyl((0, -.02, .05), (0, .0, .19), .018, 'pl#24262b', n=10)
    with k.at(.27, 2.27, 3.04, ry=90, rx=12): fanhead(k, .20, '2a2d33', '33506a', '24262b', wires=36, move=None, back='24262b')
def corner(k):
    """the south-west corner: a rack with the telephone and the box fan, the carved stand with its red shade, the violin and the purple flowers"""
    g = 'me#3a3d42'; x0, x1, z0, z1 = .02, .36, 3.80, 4.26
    for y in (.06, .38, .72): k.box(x0, y, z0, x1, y + .018, z1, 'pl#2a2c30', r=.003, lm=20)
    [k.cyl((x, 0, z), (x, .74, z), .011, g, n=8) for x in (x0 + .015, x1 - .015) for z in (z0 + .015, z1 - .015)]
    with k.at(.19, .078, 4.03): papers(k, .27, .36, .13, 6, 4, ('d8d2c0', 'c8322c', 'e6e2d6', '3a5a7a', 'efe9da'))
    with k.at(.19, .398, 4.03): papers(k, .26, .38, .20, 9, 5, ('b9a88a', '4a5a6a', 'e6e2d6', '9a4238', 'd6cfbc'))
    with k.at(.20, .738, 3.99, ry=78): k.box(-.19, 0, -.07, .19, .47, .05, 'pl#c6cbc6', r=.03); k.cyl((0, .235, .05), (0, .235, .06), .165, 'pl#8f9794', n=36); [k.box(-.155 * math.sqrt(1 - (q / .155) ** 2), .235 + q - .002, .06, .155 * math.sqrt(1 - (q / .155) ** 2), .235 + q + .002, .064, 'pl#dfe3de', lm=0) for q in np.linspace(-.145, .145, 17)]; k.cyl((0, .235, .06), (0, .235, .068), .036, 'pl#c6cbc6', n=20); k.box(-.06, .465, -.03, .06, .50, .0, 'pl#b4bab5', r=.01); [k.box(-.02 + i * .018, .468, -.028, -.008 + i * .018, .478, -.01, 'pl#' + c, lm=0) for i, c in enumerate(('c8322c', 'e8e8e4', 'e8e8e4'))]
    with k.at(.26, .738, 4.20, ry=70): k.box(-.10, 0, -.08, .10, .035, .08, 'pl#e6e8e4', r=.012); k.box(-.105, .035, .02, .105, .06, .06, 'pl#eceeea', r=.012); [k.box(-.03 + (i % 3) * .022, .035, -.06 + (i // 3) * .018, -.014 + (i % 3) * .022, .039, -.047 + (i // 3) * .018, 'pl#8a8e8c', lm=0) for i in range(12)]
    k.solid((0, 0, z0), (.38, 1.2, z1))
    with k.at(.155, 0, 4.46):
        k.lathe([(.085, 0), (.10, .02), (.128, .14), (.10, .27), (.088, .29), (.088, .30), (1e-4, .30)], 'gl#d6dde2', 26); [k.lathe([(r_, y), (r_, y + .012)], 'gl#33507f', 26) for r_, y in ((.106, .03), (.1015, .255))]; [k.quad(*[((.1295) * math.cos(a + da), .14 + dy, .1295 * math.sin(a + da)) for da, dy in ((.16, -.035), (-.16, -.035), (-.10, .045), (.10, .045))], 'gl#4a6a98', lm=0) for a in np.linspace(0, 6.283, 7)[:-1]]
        w = 'gl#2c140b'; k.lathe([(.075, .30), (.085, .33), (.05, .37), (.045, .52), (.07, .56), (.085, .60), (.08, .63), (1e-4, .63)], w, 16)
        # the carved figure that carries the lamp
        k.lathe([(.06, .63), (.068, .68), (.055, .78), (.062, .88), (.05, .97), (.03, 1.02), (1e-4, 1.03)], w, 14); k.ball(.0, 1.075, .01, .042, w, 12, 8); k.tube([(-.05, .95, .02), (-.095, .88, .05), (-.04, .82, .08)], .017, w, n=7); k.tube([(.05, .95, .02), (.10, 1.02, .03), (.05, 1.10, .02)], .016, w, n=7); k.cyl((0, 1.10, 0), (0, 1.27, 0), .012, 'brass', n=8)
        k.lathe([(.135, 1.25), (.072, 1.45)], 'cl#b83428', 30); k.lathe([(.133, 1.25), (.070, 1.45)][::-1], 'cl#e0907c', 30); k.solid((-.12, 0, -.12), (.12, 1.4, .12))
    with k.at(.165, 1.80, D - .012, ry=180):
        v = 'gl#7a2c12'; t = np.linspace(0, 2 * np.pi, 41)[:-1]; o = [((.075 + .024 * np.cos(2 * a - .0) + .008 * np.cos(a)) * np.cos(a) * 1.0 + 0, (.155 + .02 * np.cos(a * 2)) * np.sin(a)) for a in t]; o = [(x * (1 - .28 * math.exp(-(y / .045) ** 2)), y) for x, y in o]
        with k.at(0, -.10, 0): field(k, o, [(0, .0), (.0, .035), (.006, .045)], v); k.box(-.012, .10, .04, .012, .30, .056, 'gl#1c100c', r=.004, lm=0); k.box(-.014, .29, .03, .014, .37, .05, v, r=.006, lm=0); [k.box(x - .0006, -.09, .058, x + .0006, .29, .0592, 'steel', lm=0) for x in (-.006, -.002, .002, .006)]; [k.cyl((s * .014, .315 + i * .025, .04), (s * .034, .315 + i * .025, .04), .004, 'gl#1c100c', n=6) for i in range(2) for s in (-1, 1)]
    with k.at(.165, 2.34, D - .03): beam(k, (-.09, 0, 0), (0, .16, 0), .02, .014, 'h3rim'); beam(k, (.09, 0, 0), (0, .16, 0), .02, .014, 'h3rim'); beam(k, (-.09, 0, 0), (.09, 0, 0), .05, .014, 'h3rim')
    g = R(12)
    for i in range(170): x, z, y = .165 + g.normal(0, .045), D - .05 - abs(g.normal(0, .035)), 2.34 - g.uniform(0, .36) ** 1.0; c = ('7a5aa8', '9a7ac8', '6a4a98', 'b8a0d8', '4f8a4a', '3f7a3f')[int(g.integers(6))]; k.ball(x, y, z, g.uniform(.006, .012), 'mt#' + c, 5, 4)
def southside(k):
    """the partition: the brown frame open to the room behind, half window, half shelves; the bed along it"""
    f = 'h3frame'; x0, y0, x1, y1 = WIN; za, zb = D - .015, P1 + .015; t = .045
    for a, b in ((x0 - .01, x0 + t), (x1 - t, x1 + .01)): k.box(a, y0, za, b, y1, zb, f, r=.004, grain='y')
    for a, b in ((y0 - .01, y0 + t * .8), (y1 - t, y1 + .01)): k.box(x0 - .01, a, za, x1 + .01, b, zb, f, r=.004, grain='x')
    xm = .785; k.box(xm, y0, za + .004, xm + .028, 1.74, zb - .004, f, r=.003, grain='y')
    for a, b, y in ((x0 + t, x1 - t, 1.74), (xm + .028, x1 - t, 1.39), (xm + .028, x1 - t, 1.07), (x0 + t, xm, 1.07)): k.box(a, y - .022, za + .004, b, y, zb - .004, f, r=.003, grain='x', lm=34)
    k.box(1.17, 1.74, za + .01, 1.19, y1 - t, zb - .01, f, r=.003, grain='y', lm=0); z = (za + zb) / 2; k.solid((x0, y0, za), (x1, y1, zb))
    # what stands in it: the golden laughing Buddha, two old radio-cassettes, books, trinkets
    with k.at(1.32, 1.39, z - .005):
        au = 'brass'; k.lathe([(.075, 0), (.08, .02), (.074, .035), (1e-4, .035)], au, 16)
        with k.at(-.01, .035, 0, s=1): k.ball(0, .045, 0, .055, au, 16, 10, sy=.9); k.ball(-.055, .05, .012, .034, au, 12, 8); k.ball(-.082, .098, .006, .027, au, 12, 8); k.ball(.055, .025, .012, .034, au, 12, 8, sy=.7); k.tube([(-.05, .08, .02), (-.02, .085, .045), (.02, .06, .05)], .012, au, n=7); k.net(np.array([[[.06 + .055 * r_ * math.cos(a), .075 + .06 * r_ * math.sin(a), .01] for a in np.linspace(.5, 2.6, 7)] for r_ in (.1, 1.)]), au, two=True)
    for x, w, h in ((1.02, .30, .17), (1.34, .28, .20)): k.box(x - w / 2, 1.07, za + .01, x + w / 2, 1.07 + h, zb - .015, 'gl#17181b', r=.006); [k.cyl((x + s * w * .32, 1.07 + h * .42, za + .01), (x + s * w * .32, 1.07 + h * .42, za + .004), h * .28, 'pl#2a2c31', n=20) for s in (-1, 1)]; k.box(x - w * .12, 1.07 + h * .55, za + .006, x + w * .12, 1.07 + h * .85, za + .010, 'pl#4a4e55', lm=0)
    with k.at(1.30, y0 + .036, za + .004, ry=180):
        for i, c in enumerate(('d8c23a', '2f4a8a', 'b83a30', 'e6e0d0', '7ab0c8', '3a6a4a')): k.box(-.02, i * .021, -.11, .20, i * .021 + .019, 0, 'pa#' + c, lm=0)
    with k.at(1.03, y0 + .036, za + .02): box(k, .16, .07, .08, 'd6a83a'); box(k, .14, .05, .08, '7fc4c8', y=.071)
    for x, y, q in ((1.47, 1.74, ('3f9a4a', .03, .05)), (1.38, 1.74, ('c8322c', .018, .13)), (1.33, 1.74, ('e8c23a', .03, .10)), (1.27, 1.74, ('4a8a5a', .022, .08)), (1.09, 1.74, ('8a6a50', .02, .07)), (1.0, 1.74, ('6a9a8a', .022, .09)), (.90, 1.74, ('b08a5a', .02, .08)), (.70, 1.74, ('2a2c30', .035, .06)), (.52, 1.74, ('9a6a3a', .04, .11)), (.60, 1.07, ('d8648a', .03, .05))):
        with k.at(x, y, z): k.lathe([(q[1] * .7, 0), (q[1], q[2] * .3), (q[1] * .8, q[2] * .7), (q[1] * .45, q[2] * .85), (q[1] * .55, q[2]), (1e-4, q[2])], 'gl#' + q[0], 12)
    # the board of the switch, its wire up the wall; the other tube over the frame
    with k.at(1.80, 1.48, D, ry=180): k.box(-.055, -.07, 0, .055, .07, .013, 'pl#ebe9e0', r=.002); k.box(-.03, .012, .013, .03, .048, .018, 'pl#f6f5ee', r=.002, lm=0); [k.cyl((s * .009, -.025, .013), (s * .009, -.025, .0135), .004, 'dark', n=8) for s in (-1, 1)]; k.box(-.009, .07, 0, .009, H - 1.48, .010, 'pl#e6e7e0', lm=0)
    with k.at(1.42, 2.50, D, ry=180): tubelamp(k, 1.24, 0, 'tubeb')
    # the bed: low, on turned feet, a rail of yellow wood along its back, the bamboo mat
    a, b, z0, z1 = .42, 2.36, 3.05, D - .03; w = 'h3door'; y = .40
    for x in (a + .06, b - .06):
        for q in (z0 + .06, z1 - .08):
            with k.at(x, 0, q): k.box(-.045, 0, -.045, .045, .06, .045, w, r=.006); k.lathe([(.034, .06), (.045, .075), (.034, .09), (.05, .14), (.052, .17), (.034, .23), (.03, .25), (.045, .27), (.045, .31)], w, 16)
    k.box(a, .31, z0, b, y - .012, z0 + .045, w, r=.006, grain='x'); k.box(a, .31, z0 + .045, a + .045, y - .012, z1, w, r=.006, grain='z'); k.box(b - .045, .31, z0 + .045, b, y - .012, z1, w, r=.006, grain='z'); k.box(a + .03, .33, z0 + .03, b - .03, y - .02, z1, 'pine', lm=8)
    k.box(a + .035, y - .02, z0 + .035, b - .035, y, z1 - .02, 'h3mat', r=.004, mats={}, lm=60); p = 'pine#c9964e'; [k.box(x - .03, y - .03, z1 - .045, x + .03, .80, z1, p, r=.005, grain='y') for x in (a + .03, a + .66, a + 1.30, b - .03)]; k.box(a, .775, z1 - .05, b, .835, z1 + .004, p, r=.012, grain='x'); k.box(a, y + .02, z1 - .04, b, y + .075, z1 - .006, p, r=.004, grain='x'); k.box(a + .02, y + .07, z1 - .03, b - .02, .78, z1 - .014, 'pl#e4e4da', lm=24)
    with k.at(.74, y, 4.40, ry=4): pillow(k, .50, .32, .15, 'h3redfl')
    with k.at(1.98, y, 4.35, ry=-6): heap(k, .52, .36, .13, 'cl#5d6340', 31); 
    with k.at(1.62, y, 4.28, ry=20): heap(k, .30, .22, .05, 'cl#9fc49a', 33)
    k.solid((a, 0, z0), (b, .6, D))
def eastside(k):
    # behind the open leaf: boards in their plastic, rolled mats, the helmets on their hook
    with k.at(W - .02, 0, .34, ry=-90): beam(k, (0, .01, .14), (0, 1.62, .03), .46, .02, 'pine#d8b887'); [k.box(x - .003, .2, .10, x + .003, 1.5, .104, 'pl#e8eceb', lm=0) for x in (-.2, -.06, .1, .21)]
    with k.at(W - .16, 0, .70): k.cyl((0, 0, 0), (.03, 1.22, .04), .055, 'h3mat', n=16); k.cyl((-.10, 0, .10), (-.03, 1.05, .10), .045, 'cl#8a9ab0', n=14)
    for z, y, c in ((.98, 1.70, '1a1a1d'), (1.02, 1.50, 'a8222a'), (.80, 1.62, '2a3a5a')):
        with k.at(W - .17, y, z, ry=-90, rx=-18): helmet(k, c, .95)
    k.box(W - .02, 1.76, .72, W, 1.80, 1.10, 'h3rim', r=.004, lm=0)
    with k.at(W - .06, 1.32, .92): k.tube([(0, .2, 0), (0, .05, .01), (.0, 0, 0)], .006, 'cl#c8202a', n=6); k.lathe([(.05, -.24), (.045, -.06), (.02, 0), (1e-4, .01)], 'cl#d8242e', 14)
    # a long low table of the same red wood, the tube monitor at its north end, the carousel further on; behind it the third settee, a board laid over its arms and heaped with things
    m = 'h3set'; x0, x1, z0, z1, h = W - 1.06, W - .67, 1.24, 2.48, .25
    for x in (x0 + .05, x1 - .05):
        for z in (z0 + .06, z1 - .06): k.box(x - .032, 0, z - .032, x + .032, h - .035, z + .032, m, r=.006, grain='y')
    k.box(x0 + .03, h - .10, z0 + .03, x1 - .03, h - .034, z1 - .03, m, r=.004, grain='z', lm=20); k.box(x0, h - .035, z0, x1, h, z1, m, r=.009, grain='z', lm=48); k.solid((x0, 0, z0), (x1 + .28, h, 1.84)); k.solid((x0, 0, 1.84), (x1, h, z1))
    k.box(x1 + .001, h - .035, z0, x1 + .29, h, 1.84, m, r=.009, grain='z', lm=48); k.box(x1, h - .10, z0 + .03, x1 + .26, h - .034, 1.81, m, r=.004, grain='z', lm=20); [k.box(x1 + .21, 0, z - .032, x1 + .274, h - .035, z + .032, m, r=.006, grain='y') for z in (z0 + .06, 1.78)]
    with k.at(W - .70, h, 1.50, ry=-66): crt17(k)
    with k.at(W - .84, h, 2.26, s=.76): carousel(k)
    with k.at(W - .84, h, 1.86, ry=12): k.box(-.10, 0, -.14, .10, .012, .14, 'pa#e9e6da', r=.001, lm=0); k.box(-.07, .012, -.10, .09, .018, .12, 'pa#d8c23a', r=.001, lm=0)
    with k.at(W, 0, 2.50, ry=-90): settee(k, 1.26, 2)
    k.box(W - .44, .592, 1.92, W - .06, .612, 3.08, m, r=.005, grain='z', lm=40); y = .612
    with k.at(W - .24, y, 2.84, ry=-84): k.box(-.17, 0, -.12, .17, .19, .12, 'pa#1f4f9c', r=.002); k.picture((-.169, .001, .1206), (.169, .001, .1206), (.169, .189, .1206), (-.169, .189, .1206), 'h3toy', lm=60)
    with k.at(W - .28, y, 2.05, ry=-60): k.box(-.17, 0, -.10, .17, .10, .12, 'cl#1b1c20', r=.035); [k.ball(*q) for q in ((0, .175, 0, .055, 'gl#e84a8a', 16, 11), (.06, .23, 0, .036, 'gl#e84a8a', 14, 9), (-.055, .19, 0, .03, 'gl#1a1a1c', 12, 8))]; [k.cyl((a, .10, b), (a * .8, .15, b * .8), .014, 'gl#e84a8a', n=9) for a in (-.03, .035) for b in (-.025, .025)]
    with k.at(W - .22, y, 2.34): k.lathe([(.05, 0), (.085, .03), (.09, .08), (.06, .12), (.045, .13), (.055, .145), (.05, .147), (.03, .12)], 'gl#141416', 22)
    with k.at(W - .26, y, 2.58): heap(k, .26, .26, .15, 'bag#c0406a', 41)
    with k.at(W - .36, .41, 2.20): heap(k, .36, .38, .15, 'bag#2f7fc4', 42)
    with k.at(W - .33, .41, 2.86): papers(k, .24, .32, .15, 8, 43, ('d8b46a', 'e6e2d6', '3a5a7a', 'c8923a', 'efe9da', '8a3a32'))
    with k.at(W - .46, .41, 2.55): heap(k, .22, .24, .12, 'bag#d8648a', 44)
    # the wall: a landscape, certificates, the guitar's black bag, his guitar
    with k.at(W - .004, 1.935, 3.20, ry=-90): frame(k, .48, .42, 'h3paint2', mat='h3rim', t=.026, d=.018)
    for z, y_, w, h in ((3.22, 1.555, .32, .30), (3.86, 1.95, .42, .31), (3.86, 1.635, .42, .29)):
        with k.at(W - .004, y_, z, ry=-90): frame(k, w, h, 'h3cert', mat='pine#d8a45a', t=.018, d=.014)
    with k.at(W - .022, 1.25, 3.70, ry=-90, rz=2):
        o = [(-.17, .06), (-.10, .0), (.10, .0), (.17, .06), (.20, .20), (.165, .33), (.15, .42), (.075, .55), (.055, .98), (.062, 1.10), (-.062, 1.10), (-.055, .98), (-.075, .55), (-.15, .42), (-.165, .33), (-.20, .20)]; field(k, o, [(0, .0), (.004, .09), (.03, .125)], 'cl#3a3d43', lm=40); P_ = inset(o, .012); k.tube([(x, y, .112) for x, y in P_], .0045, 'pl#15161a', n=5, closed=True); k.box(-.115, .05, .12, .105, .30, .150, 'cl#42454c', r=.02); k.box(-.11, .235, .148, .10, .30, .158, 'cl#33363c', r=.006); k.box(-.055, .99, .10, .055, 1.02, .13, 'cl#22242a', r=.004, lm=0)
    with k.at(W - .012, 1.46, 4.26, ry=-90), k.at(rz=90), k.at(rx=90): guitar(k)
    with k.at(W - .38, 0, 4.02): standfan(k, 1.15, 'e6e8e4', 'd0d6d6', '9fc8c8', .20, None, yaw=-70)
    with k.at(W - .22, 0, 4.42, ry=-90): dispenser(k)
def crt17(k):
    c = 'pl#ddd6bf'; k.lathe([(.12, 0), (.125, .012), (.05, .03), (.045, .055)], c, 22); k.box(-.19, .055, -.02, .19, .385, .05, c, r=.016); k.box(-.155, .08, -.34, .155, .36, 0, 'pl#d2cab2', r=.05); k.box(-.152, .10, .05, .152, .345, .053, 'pl#8a8674', lm=0); k.sheet(lambda u, v: np.array([(u - .5) * .285, .11 + v * .225, .054 + .010 * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)]), 10, 8, 'gl#20262a', uv='unit', lm=0); k.box(.12, .068, .05, .145, .08, .054, 'pl#b8b09a', lm=0)
def carousel(k):
    k.lathe([(.075, 0), (.08, .01), (.078, .04), (.07, .046), (1e-4, .046)], 'pl#e6c21c', 24); k.lathe([(.0805, .012), (.0805, .03)], 'pl#e06aa0', 24); k.lathe([(.062, .046), (.062, .15)], 'cup', 22); k.cyl((0, .046, 0), (0, .15, 0), .016, 'pl#3a7ac0', n=10); [k.ball(.04 * math.cos(a), .085, .04 * math.sin(a), .014, 'pl#' + c, 8, 6) for a, c in ((0, 'e8322c'), (2.1, 'f0f0ec'), (4.2, '3a9a4a'))]; k.lathe([(.085, .148), (.082, .162), (.02, .20), (.012, .21), (1e-4, .222)], 'pl#b8d23a', 24); [k.ball(.083 * math.cos(a), .150, .083 * math.sin(a), .011, 'pl#e07a2a', 7, 5) for a in np.linspace(0, 6.283, 13)[:-1]]
def dispenser(k):
    """the water filter of clear drums on its wire stand, glasses upside down on the shelf below, caps on its lid"""
    ch = 'chrome'
    for x in (-.17, .17): k.tube([(x, .0, .15), (x * .86, .22, .13), (x * 1.06, .42, .14), (x * .95, .62, .14), (x * .95, .70, .14)], .008, ch, n=7)
    k.tube([(0, 0, -.14), (0, .30, -.13), (0, .66, -.14)], .008, ch, n=7); [k.ball(x, .018, z, .02, 'pl#141416', 10, 7) for x, z in ((-.17, .15), (.17, .15), (0, -.14))]
    for y, r in ((.24, .165), (.62, .17), (.68, .175)): k.tube([(r * math.cos(a), y, r * .85 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], .005, ch, n=5, closed=True)
    k.box(-.13, .245, -.09, .13, .26, .09, 'pl#eceae2', r=.006); [k.cyl((x, .26, z), (x, .37, z), .028, 'cup', n=12) for x in (-.08, 0, .08) for z in (-.045, .045)]; k.tube([(-.05, .26, 0), (-.05, .40, 0), (.05, .40, 0), (.05, .26, 0)], .006, 'pl#e8c8b8', n=6)
    k.lathe([(.15, .625), (.165, .64), (.168, .82), (.16, .83)], 'pl#e6efe4', 30); k.lathe([(.155, .83), (.158, 1.12)], 'gl#8f979c', 30); k.lathe([(.16, .93), (.165, .94), (.165, .96), (.16, .97)], 'gl#2a2e33', 30); k.lathe([(.162, 1.12), (.165, 1.135), (.14, 1.17), (.08, 1.19), (1e-4, 1.195)], 'pl#dfe8dc', 30); k.cyl((0, .90, .15), (0, .90, .185), .016, 'pl#cfd4d6', n=10); k.cyl((0, .90, .175), (0, .865, .18), .009, 'pl#cfd4d6', n=8)
    for x, y, c in ((-.02, 1.19, '6a1c22'), (.03, 1.25, '23262c')):
        with k.at(x, y, 0): k.lathe([(.10, 0), (.105, .02), (.125, .055), (.10, .075), (1e-4, .08)], 'cl#' + c, 24); k.sheet(lambda u, v: np.array([(.10 + .055 * v) * np.sin((u - .5) * 1.9), .012 - .018 * v, (.10 + .055 * v) * np.cos((u - .5) * 1.9)]), 10, 2, 'gl#17181b', two=True, lm=0)
    k.solid((-.18, 0, -.16), (.18, 1.2, .18))
def ceilfan(k):
    c = 'mint#a4dcc2'; k.lathe([(.05, H), (.055, H - .05), (.02, H - .07)][::-1], c, 16); k.cyl((0, H - .27, 0), (0, H - .05, 0), .012, c, n=8, caps=False); k.lathe([(1e-4, H - .40), (.06, H - .395), (.105, H - .36), (.105, H - .30), (.06, H - .265), (.015, H - .255)], c, 24)
    for i in range(3):
        a = i * 2 * math.pi / 3 + .5; ca, sa = math.cos(a), math.sin(a); f = lambda r, w, y: (r * ca - w * sa, y, r * sa + w * ca); k.net(np.array([[f(r, w * (.055 + .02 * min(1, (r - .12) / .3)), H - .335 + w * .012) for w in (-1, 0, 1)] for r in np.linspace(.12, .62, 6)]), c, two=True, thick=.004)
def party(k):
    """the floor on that evening: newspapers, the cake, sweets and fruit, balloons, the yellow deer"""
    g = R(77)
    for i, (x, z, ry, s) in enumerate(((1.42, 1.52, 4, 0), (2.18, 1.46, -7, 1), (1.55, 2.08, 86, 1), (2.28, 2.10, -3, 0), (1.95, 2.52, 10, 1), (1.18, 2.02, 95, 0))):
        with k.at(x, .002 + i * .0011, z, ry=ry): w, d = .80, .57; n = 7; u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n)); h = np.clip(g.normal(0, .0035, (n, n)), 0, .012) + .0008; k.net(np.stack([(u - .5) * w, h, (.5 - v) * d], 2), 'h3news', uv=np.stack([u, (v + s) / 2], 2), lm=40)
    y = .012
    with k.at(1.90, y, 1.86, ry=-20): k.box(-.17, 0, -.17, .17, .006, .17, 'pa#efeee8', lm=20); k.lathe([(.135, .006), (.138, .02), (.138, .085), (.13, .092)], 'gl#38190f', 40, a0=25, a1=325); k.lathe([(.139, .008), (.146, .02), (.139, .032)], 'gl#8f5a40', 40, a0=25, a1=325); t = np.radians(np.linspace(25, 325, 41)); o = np.stack([.135 * np.cos(t), np.full(41, .092), -.135 * np.sin(t)], 1); P = np.r_[[[0, .092, 0]], o]; k.add(P, np.tile([0, 1, 0], (42, 1)), np.c_[.5 + P[:, 0] / .29, .5 - P[:, 2] / .29], [[0, i, i + 1] for i in range(1, 41)], 'h3cake', P[:, [0, 2]], 120); [k.quad((0, .006, 0), (.135 * math.cos(a), .006, -.135 * math.sin(a)), (.135 * math.cos(a), .092, -.135 * math.sin(a)), (0, .092, 0), 'mt#9a6a48', lm=0, two=True) for a in (math.radians(25), math.radians(325))]
    flowerheads = ((-.04, -.05, 'f2efd8'), (.0, -.075, 'e6eda0'), (.05, -.05, 'f4f0f0'), (-.015, -.025, 'dfe88a'), (.035, -.015, 'f0dfe6'))
    with k.at(1.90, y + .092, 1.86, ry=-20): [(k.ball(x, .008, z, .02, 'gl#' + c, 9, 6, sy=.75), k.ball(x, .018, z, .011, 'gl#' + c, 8, 5)) for x, z, c in flowerheads]; [k.ball(x, .01, z, .009, 'gl#b8141c', 8, 6) for x, z in ((-.075, 0), (.08, .0), (.03, -.10))]
    def bag(x, z, ry, m, w=.19, h=.26):
        with k.at(x, y, z, ry=ry): u, v = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(-1, 1, 27)); q = np.clip(1 - np.abs(u) ** 3, 0, 1) ** .62 * np.clip(1 - np.abs(v) ** 5, 0, 1) ** .75; a_ = R(int(x * 100)).uniform(0, 6.28, 4); c = (.0035 * np.sin(u * 7 + v * 3 + a_[0]) + .003 * np.sin(v * 9 - u * 4 + a_[1])) * q + .0025 * np.sin(u * 16 + a_[2]) * np.clip((np.abs(v) - .8) * 5, 0, 1); k.net(np.stack([u * w / 2 * (.90 + .10 * np.abs(v) ** 3), .004 + q * .055 + c, -v * h / 2 * (1 - .02 * np.abs(u))], 2), m, uv='unit')
    bag(1.48, 1.40, 25, 'h3snack1'); bag(1.36, 1.92, 70, 'h3snack1'); bag(1.62, 2.28, -30, 'h3snack1'); bag(2.30, 1.62, -50, 'h3snack2', .16, .22); bag(1.25, 2.30, 15, 'h3snack2', .16, .22); bag(1.72, 2.50, 80, 'h3snack3', .20, .27); bag(2.02, 1.42, 10, 'h3snack3', .15, .2)
    with k.at(2.42, y, 1.92): plate(k, .12, 'eef0ee'); [k.ball(.05 * math.cos(a) * r, .035 + .045 * (r < .5), .05 * math.sin(a) * r, .034, 'gl#6d8a22', 14, 9) for a, r in ((0, 1.2), (1.05, 1.2), (2.1, 1.2), (3.14, 1.2), (4.2, 1.2), (5.2, 1.2), (.5, .4), (3.4, .4))]
    with k.at(2.10, y, 2.22): plate(k, .125, 'f2f2ee'); g2 = R(5); [k.extrude([(math.cos(q + a) * .045 + .035 * math.cos(b) * c, math.sin(q + a) * .045 + .035 * math.sin(b) * c) for a in (0, 2.09, 4.19)], .018 + .016 * (i % 3), .032 + .016 * (i % 3), 'gl#d8322c', lm=0) for i, (q, b, c) in enumerate(zip(g2.uniform(0, 6, 9), g2.uniform(0, 6.28, 9), g2.uniform(.2, 1.6, 9)))]
    with k.at(1.66, y, 1.72): g3 = R(6); [k.ball(g3.normal(0, .045), .012 + g3.uniform(0, .02), g3.normal(0, .035), .0125, 'gl#' + ('4a2f5a', '6a4a7a', '8a6a9a')[i % 3], 8, 6) for i in range(34)]
    with k.at(2.30, y, 2.42): g3 = R(7); [k.ball(g3.normal(0, .04), .012 + g3.uniform(0, .02), g3.normal(0, .04), .0125, 'gl#' + ('4a2f5a', '6a4a7a', '5a3f6a')[i % 3], 8, 6) for i in range(26)]
    with k.at(1.18, y, 1.62, ry=16): k.box(-.19, 0, -.13, .19, .11, .13, 'pa#1f4f9c', r=.002); k.quad((-.19, .1105, .13), (.19, .1105, .13), (.19, .1105, -.13), (-.19, .1105, -.13), 'h3toy', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=60)
    for x, z in ((2.55, 1.55), (1.45, 2.42), (2.12, 1.72)):
        with k.at(x, y, z): plate(k, .085, 'f4f4f0', 'pa')
    with k.at(2.02, .0, .80): heap(k, .34, .26, .17, 'bag#d88aa4', 51)
    # balloons
    for x, z, c, r in ((.98, .86, 'e0508a', .125), (.80, .72, 'b9bd3a', .13)):
        with k.at(x, r * 1.02, z, rz=20): k.lathe([(1e-4, -r * 1.16), (.012, -r * 1.14)] + [(r * math.sin(q) * (1 - .06 * max(0, -math.cos(math.pi - q))), -r * math.cos(q) * (1.10 if q < 1.57 else 1.0)) for q in np.linspace(.12, math.pi - 1e-3, 17)], 'gl#' + c, 32)
    # the bouncing deer: yellow rubber, two horns, red spots
    with k.at(1.04, 0, 2.86, ry=212):
        q = 'gl#e3b81a'
        def tube(P, r, n=22, m=9):                                                       # a bent, tapering tube through few points, drawn smooth
            P, r = np.array(P, float), np.array(r, float); t = np.linspace(0, len(P) - 1, m * (len(P) - 1) + 1); i = np.clip(t.astype(int), 0, len(P) - 2); f = (t - i)[:, None]; g = lambda A, j: A[np.clip(j, 0, len(A) - 1)]; c = lambda A: .5 * (2 * g(A, i) + (g(A, i + 1) - g(A, i - 1)) * f + (2 * g(A, i - 1) - 5 * g(A, i) + 4 * g(A, i + 1) - g(A, i + 2)) * f ** 2 + (3 * g(A, i) - g(A, i - 1) - 3 * g(A, i + 1) + g(A, i + 2)) * f ** 3); k.tube(c(P), c(r[:, None])[:, 0], q, n=n)
        with k.at(0, .27, 0): k.sheet(lambda u, v: np.array([.140 * np.sin(u * 2 * np.pi) * np.sin(v * np.pi) ** .75, .145 * np.cos(u * 2 * np.pi) * np.sin(v * np.pi) ** .75 + .012 * np.cos(v * 2 * np.pi), -.25 * np.cos(v * np.pi)]), 40, 30, q, lm=0)
        for sx in (-1, 1):
            for sz in (-.165, .165): tube([(sx * .078, .0, sz), (sx * .076, .02, sz), (sx * .068, .10, sz * .97), (sx * .055, .22, sz * .85)], [.020, .036, .044, .066], 18, 5)
        tube([(0, .30, .13), (0, .40, .205), (0, .49, .245), (0, .555, .275), (0, .545, .335), (0, .525, .385), (0, .520, .408)], [.092, .072, .060, .068, .055, .040, .012])
        for s in (-1, 1): tube([(s * .026, .60, .262), (s * .046, .655, .250), (s * .054, .70, .250), (s * .046, .742, .258)], [.017, .016, .014, .006], 12, 5); tube([(s * .050, .668, .252), (s * .072, .690, .262), (s * .088, .712, .272)], [.011, .010, .005], 10, 4); k.ball(s * .054, .572, .318, .0145, 'gl#f2f2ee', 12, 8); k.ball(s * .0605, .573, .327, .0085, 'gl#101012', 10, 7); tube([(s * .055, .59, .262), (s * .085, .592, .250), (s * .108, .582, .240)], [.014, .020, .006], 12, 5)
        for sx in (-1, 1):
            for zz, yy in ((-.12, .02), (-.04, -.045), (.05, .045), (.0, .03), (.10, -.02)): X = .140 * max(0, 1 - (yy / .145) ** 2) ** .5 * max(0, 1 - (zz / .25) ** 2) ** .375; k.ball(sx * X * .97, .27 + yy, zz, .0125, 'gl#d8322c', 10, 7)
        k.solid((-.13, 0, -.24), (.13, .6, .36))
def backroom(k):
    y = ST; w = 'h3door'
    # the refrigerator by the way through, a globe on it
    with k.at(2.94, y, 5.82):
        c = 'me#6f757a'; k.box(0, .03, .03, .55, 1.50, .60, 'pl#565b60', r=.01); k.box(.003, 1.10, -.01, .547, 1.495, .03, c, r=.012, skip='z'); k.box(.003, .16, -.01, .547, 1.085, .03, c, r=.012, skip='z'); k.box(.01, .03, .0, .54, .15, .03, 'pl#4a4e52', r=.004); k.solid((0, 0, 0), (.55, 1.5, .6))
        q = [(.50, .30), (.50, .98), (.06, .98), (.09, .72), (.20, .50), (.36, .35)]; k.add([[a, b, -.0106] for a, b in q], np.tile([0, 0, -1], (6, 1)), [[a, b] for a, b in q], [[0, i, i + 1] for i in range(1, 5)], 'gl#c9d6b0', lm=0); [k.cyl((a, b, -.0106), (a, b, -.0115), r_, 'gl#' + h, n=18) for a, b, r_, h in ((.17, .86, .055, 'c8402c'), (.29, .84, .065, 'b8322a'), (.41, .88, .06, 'd8663a'), (.22, .70, .05, 'e0922a'), (.40, .72, .055, '5a8a3a'), (.36, .56, .05, '3f7a34'), (.45, .44, .04, 'd8642a'), (.33, .67, .03, 'e8e0c0'))]
        q = [(.50, 1.14), (.50, 1.46), (.22, 1.46), (.14, 1.30), (.10, 1.14)]; k.add([[a, b, -.0106] for a, b in q], np.tile([0, 0, -1], (5, 1)), [[a, b] for a, b in q], [[0, i, i + 1] for i in range(1, 4)], 'gl#8fc0dc', lm=0)
        with k.at(.27, 1.50, .28): globe(k, .125)
    # her bed along the partition: a dark board on its side, the mat; the folding mattress on the floor
    a, b, z0, z1 = .03, 2.0, P1 + .02, 6.22; k.box(a, y, z1 - .03, b, y + .42, z1, 'h3set', r=.006, grain='x', solid=False); k.box(b - .03, y, z0, b, y + .42, z1 - .03, 'h3set', r=.006, grain='z'); k.box(a, y + .33, z0, b - .03, y + .38, z1 - .03, 'pine', lm=10); k.box(a + .01, y + .38, z0 + .01, b - .035, y + .395, z1 - .035, 'h3mat', lm=50); k.solid((a, 0, z0), (b, .6, z1))
    with k.at(.42, y + .395, 5.15): pillow(k, .42, .60, .13, 'h3pillow')
    with k.at(1.45, y + .395, 5.55, ry=12): heap(k, .50, .55, .10, 'cl#c9d6dc', 61)
    with k.at(1.82, y + .02, 6.95):
        for i in range(3): x = -.92 + i * .615; k.box(x, 0, -.60, x + .605, .085, .60, 'h3plaid', r=.03, lm=50)
    with k.at(1.35, y + .105, 6.80): heap(k, .30, .22, .05, 'cl#7acb3a', 62)
    with k.at(1.62, y + .105, 7.10): heap(k, .40, .30, .06, 'cl#e0487a', 63)
    # against the west wall: the school books on their rack, the blue school chair before them, a bag, a fan
    k.box(.03, y, 6.50, .33, y + .02, 7.25, 'pl#d9dcdc', lm=20); [k.box(.03, y + h, 6.50, .33, y + h + .018, 7.25, 'pl#d9dcdc', lm=20) for h in (.40, .78)]; [k.box(q, y, z, q + .02, y + .80, z + .02, 'pl#e6e8e8', lm=0) for q in (.03, .31) for z in (6.50, 7.23)]
    for h, s in ((.02, 1), (.418, 2)):
        for i in range(4):
            with k.at(.18, y + h, 6.60 + i * .175, ry=90): papers(k, .16, .23, .18 + .03 * ((i + s) % 3), 11, 70 + i + s * 10, ('f0f0ec', '3a7a4a', 'd8322c', '3a5a9a', 'e8c23a', 'c8ccd2', '8a4a8a'))
    with k.at(.17, y + .80, 6.85, ry=90): bookrow(k, .34, .2, .15, 77, .1)
    with k.at(.72, y, 6.92, ry=90): schoolchair(k)
    with k.at(.52, y, 6.40, ry=60): k.box(-.15, 0, -.09, .15, .40, .09, 'cl#1a1b1f', r=.06); k.box(-.11, .05, .085, .11, .34, .12, 'cl#a81c24', r=.03); k.tube([(-.07, .06, .122), (-.09, .2, .126), (-.03, .33, .122)], .008, 'cl#dfe2e2', n=5); k.tube([(-.04, .40, 0), (0, .44, 0), (.04, .40, 0)], .01, 'cl#1a1b1f', n=6)
    with k.at(.24, y, 7.58): k.box(-.14, .04, -.24, .14, .68, .24, 'cl#1f2024', r=.03); [k.cyl((s * .1, .02, z), (s * .1 + .001, .02, z + .03), .02, 'pl#141416', n=8) for s in (-1, 1) for z in (-.2, .17)]; k.solid((-.14, 0, -.24), (.14, .7, .24))
    with k.at(1.05, y, 6.42): standfan(k, 1.0, '7a8086', '9aa0a4', '8fa8b8', .19, None, yaw=150, base=.15)
    with k.at(1.30, 2.42, B1 - .0, ry=180): tubelamp(k, 1.24, 0, 'tubep')
    with k.at(2.0, 2.42, B1, ry=180): pass
    # the sliding window of white aluminium, the door to the loggia
    x0, y0, x1, y1 = SW; al = 'aluw'; z = B1 + .05
    for a, b, c, d in ((x0, y0, x1, y0 + .035), (x0, y1 - .035, x1, y1), (x0, y0, x0 + .035, y1), (x1 - .035, y0, x1, y1)): k.box(a, b, z - .035, c, d, z + .035, al, r=.003, lm=0)
    n = 4; pw = (x1 - x0 - .07) / n
    for i in range(n): a = x0 + .035 + i * pw; zz = z - .012 if i % 2 else z + .012; [k.box(*q, al, r=.002, lm=0) for q in ((a - .004, y0 + .035, zz - .011, a + .038, y1 - .035, zz + .011), (a + pw - .034, y0 + .035, zz - .011, a + pw + .004, y1 - .035, zz + .011), (a + .038, y0 + .035, zz - .011, a + pw - .034, y0 + .085, zz + .011), (a + .038, y1 - .075, zz - .011, a + pw - .034, y1 - .035, zz + .011))]; k.quad((a + .038, y0 + .085, zz), (a + pw - .034, y0 + .085, zz), (a + pw - .034, y1 - .075, zz), (a + .038, y1 - .075, zz), 'glass', lm=0)
    folds_x = x0 - .02
    with k.at(.24, y1 - 1.55, B1 - .05): folds(k, .26, 1.60, 'cl#b9cdb0', 4, .03, 9)
    x0, y0, x1, y1 = SD                                          # (the door stands open against the loggia's east wall: a guess, so that he can go out)
    with k.at(x1 - .04, y0, L0 + .01 + x1 - x0, ry=88): w_, h_ = x1 - x0, y1 - y0; [k.box(*q, al, r=.003, lm=0) for q in ((0, 0, -.03, .075, h_, .03), (w_ - .075, 0, -.03, w_, h_, .03), (.075, 0, -.02, w_ - .075, .10, .02), (.075, h_ - .08, -.03, w_ - .075, h_, .03), (.075, .92, -.02, w_ - .075, .97, .02))]; k.box(.075, .10, -.006, w_ - .075, .92, .006, al, lm=14); k.box(.075, .97, -.004, w_ - .075, h_ - .08, .004, 'frost#c9d6d2', lm=14); k.box(.03, .98, -.06, .055, 1.10, -.03, 'steel', r=.004, lm=0); k.solid((0, 0, -.03), (w_, 2, .03))
def schoolchair(k):
    """a school chair of white steel tube with a blue seat and a blue back"""
    t = 'pl#c9cfd3'; b = 'pl#2450a8'
    for s in (-1, 1): k.box(s * .19 - .014, .02, -.20, s * .19 + .014, .045, .20, t, r=.005, lm=0); k.box(s * .19 - .016, .04, -.03, s * .19 + .016, .44, .03, t, r=.004, lm=0); [k.box(s * .19 - .02, 0, z - .03, s * .19 + .02, .024, z + .03, 'pl#17181a', r=.004, lm=0) for z in (-.19, .19)]; k.tube([(s * .17, .43, .14), (s * .17, .44, -.16), (s * .165, .50, -.20), (s * .16, .82, -.23)], .011, t, n=8)
    k.box(-.18, .12, -.012, .18, .145, .012, t, lm=0); k.box(-.19, .44, -.17, .19, .46, .19, b, r=.01)
    with k.at(0, .74, -.215, rx=-6): k.box(-.18, -.10, -.008, .18, .10, .008, b, r=.007)
    k.tube([(-.16, .82, -.23), (-.12, .865, -.236), (.12, .865, -.236), (.16, .82, -.23)], .011, t, n=8); k.solid((-.21, 0, -.24), (.21, .8, .21))
def loggia(k):
    y = ST; w = 'h3wall#d2d4c4'; floor(k, 0, L0, W, L1, y, 'terracotta#c9a898', 24); ceiling(k, 0, L0, W, L1, H, 'ceil#d9d6cc'); wall(k, 'x', 0, L0, L1, y, H, 1, w); wall(k, 'x', W, L0, L1, y, H, -1, w); wall(k, 'z', L0, 0, W, y, H, 1, w, [SW, SD]); wall(k, 'z', L1, 0, W, y, y + .92, -1, w); k.box(0, y + .92, L1 - .05, W, y + .98, L1 + .14, 'concrete#b9b4a8', lm=12)
    g = 'mt#5d5a52'; [k.box(x, y + .98, L1 + .06, x + .014, H, L1 + .074, g, lm=0) for x in np.arange(.06, W, .13)]; [k.box(0, q, L1 + .055, W, q + .025, L1 + .08, g, lm=0) for q in (1.5, 2.05, H - .05)]
    with k.at(.95, y, 8.62): k.box(-.27, 0, -.27, .27, .72, .27, 'pl#d9dcda', r=.015); k.box(-.25, .72, -.25, .25, .77, .25, 'pl#c3c8c6', r=.02); k.solid((-.27, 0, -.27), (.27, .8, .27))
    with k.at(.95, y + .77, 8.62): basin(k, .62, .46, .17, '4fb0b8')
    [k.box(x, y, 8.32, x + .02, y + 1.75, 8.34, 'pl#e6e8e6', lm=0) for x in (1.52, 1.86)]; [k.box(1.52, y + h, 8.32, 1.88, y + h + .018, 8.56, 'pl#e6e8e6', lm=0) for h in (.35, .8, 1.25, 1.7)]
    k.cyl((.05, 2.35, 8.55), (W - .05, 2.35, 8.55), .006, 'steel', n=6)
    for i, (x, w_, h, c) in enumerate(((.55, .42, .62, 'e4e4de'), (1.05, .40, .58, 'c9ccd2'), (1.55, .30, .45, 'f0e0d0'), (2.05, .42, .66, 'b9c8d8'), (2.5, .28, .5, 'e8c8c8'))):
        with k.at(x, 2.33 - h, 8.55, ry=(i * 7) % 11 - 5): folds(k, w_, h, 'cl#' + c, 3, .02, 80 + i, gather=.8); k.tube([(-.16, h, 0), (0, h + .05, 0), (.16, h, 0)], .004, 'pl#3a6ab0', n=5)
    from plants import bush
    for x, s in ((2.3, 1), (2.75, 2), (3.15, 3)):
        with k.at(x, y, 8.86): k.lathe([(1e-3, 0), (.10, 0), (.13, .2), (.145, .205), (.145, .23), (.12, .23), (1e-3, .21)], 'mt#a8603c', 14)
        bush(k, x - .16, 8.72, x + .16, 9.02, y + .25, .5, 40, 'broad', .3, 90 + s)
def outside(k):
    """what shows past the bars: the backs of the houses toward alley 34 and some leaves, as a plain far scene (a guess: which floor is not known)"""
    y0 = -7.
    for x0, x1, z, h, c in ((-16, -6.5, 17, 1.0, 'c9b48a'), (-6, 1.5, 15.5, -.9, 'd6cfbe'), (2, 9, 18, 1.9, 'b9b4a4'), (9.5, 18, 16, .2, 'cfae86'), (-26, -16.5, 21, 2.6, 'a9a89c')):
        k.box(x0, y0, z, x1, h, z + 7, 'pa#' + c, lm=1.5, skip='y'); [k.box(a, b, z - .04, a + 1.1, b + 1.2, z, 'gl#39413f', lm=0) for a in np.arange(x0 + .8, x1 - 1.2, 2.3) for b in np.arange(y0 + 1.0, h - 1.4, 3.1)]
    k.quad((-40, y0, 40), (40, y0, 40), (40, y0, 9.5), (-40, y0, 9.5), 'concrete#6a675e', lm=1)
    from plants import bush
    bush(k, -4.5, 12.2, -1.5, 14.6, -3.2, 3.6, 420, 'broad', .8, 97); bush(k, 4.2, 12.6, 7., 15., -4.0, 3.4, 380, 'broad', .8, 98)
def home3():
    k = Kit(lm=48, seed=12)
    for f in (solids, shell, doors, hall, unit, northwall, westside, corner, southside, eastside, ceil_, party, backroom, loggia, outside):
        with k.tagged(f.__name__): f(k)
    return k
def ceil_(k):
    with k.at(1.80, 0, 2.45): ceilfan(k)
T_ = np.array([.93, 1.0, 1.03]); LAMPS = dict(toi=dict(tube=T_ * .60, tubeb=T_ * .50, tubep=T_ * .30), chieu=dict(tube=T_ * .60, tubeb=T_ * .50, tubep=T_ * .30), sang={})
def portals(): q = lambda c, u, v: [*c, *u, *v]; return [q((0, ST + .98, L1 + .12), (W, 0, 0), (0, H - ST - .98, 0)), q((HWIN[2], HWIN[1], HN - .09), (HWIN[0] - HWIN[2], 0, 0), (0, HWIN[3] - HWIN[1], 0))]
if __name__ == '__main__':
    k = home3(); m = k.done(); print(len(m['T']), 'triangles', len(m['P']), 'points', len(m['charts']), 'charts'); c = np.bincount(m['M']); print(sorted([(int(c[i]), n) for i, n in enumerate(m['mats'])])[-14:]); t = {}; [t.__setitem__(a, t.get(a, 0) + n) for a, n in k.tags]; print(t)
