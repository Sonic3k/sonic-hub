"""The home at the third staircase of block 222C, as it stood on the evening of 12 September 2010: the hall, the living room with its wall unit, the room behind it, the loggia. Metres: x east from the living room's
west wall, z south from its north wall (the one the unit stands on), y up from its floor. Sizes out of his own pictures (2008, 2009, 12/9 and 2/10/2010): each camera's place solved together with the room, the
floor's 30 cm tiles for a ruler; 29 pictures of the evening as one model (ways/rays.py) say where each thing stood. What stands in it: stair3things.py. EVIDENCE.md says what is a guess. What hung on the walls with a face or
a name on it is drawn anew or left out."""
import sys; from stair3things import *; import mats, plants; M = mats.M; M.update(plants.MATS)
W, D, H, ST = 3.57, 4.66, 2.79, .08; P1, B1 = 4.77, 7.90; L0, L1 = 8.02, 9.12                     # the living room; the step up into the back room; the partition's south face, the back wall; the loggia
D0, D1, HD = 2.44, 3.27, 2.12; HW, HN, HY = 2.30, -1.10, .022                                    # the doorway in the north wall (its frame's outer edges); the hall's west wall and far wall, its floor a finger higher
_p = lambda m, **o: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=.5) | o
M.update(h3tile=dict(map='h3tile', nmap='h3tile_n', color='#ffffff', tile=[1.2, 1.2], rough=.17, nk=.5), h3wall=dict(color='#e2e7db', nmap='paint_n', tile=[.6, .6], rough=.85, nk=.35), h3burr=dict(map='h3burr', color='#ffffff', tile=[.9, .9], rough=.20), h3door=dict(map='h3door', color='#ffffff', tile=[1., .75], rough=.22),
 h3rim=dict(map='h3rim', color='#ffffff', tile=[1.2, .3], rough=.20), h3set=dict(map='h3set', color='#ffffff', tile=[1.2, .6], rough=.15), h3mat=dict(map='h3mat', nmap='h3mat_n', color='#ffffff', tile=[.96, .96], rough=.55, nk=.6), h3sedge=dict(map='h3sedge', color='#ffffff', tile=[.5, .5], rough=.8),
 h3news=_p('h3news', rough=.9), h3print=_p('h3print', rough=.42), h3gloss=_p('h3print', rough=.16), h3bags=_p('h3bags', rough=.20), h3cake=_p('h3cake', rough=.16), h3plaid=dict(map='h3plaid', color='#ffffff', tile=[.62, .62], rough=.92),
 h3redfl=dict(map='h3redfl', color='#ffffff', tile=[.5, .5], rough=.9), h3pillow=dict(map='h3pillow', color='#ffffff', tile=[.55, .55], rough=.9), h3paint=_p('h3paint'), h3paint2=_p('h3paint2'), h3cert=_p('h3cert'), h3cert2=_p('h3cert2'), h3cal=_p('h3cal'), h3pane=_p('h3pane', rough=.07), h3soot=_p('h3soot', rough=.95, alpha='blend'), h3damp=_p('h3damp', rough=.95, alpha='blend'),
 h3bask=dict(map='h3bask', color='#ffffff', tile=[1, 1], rough=.35, alpha='cut', two=True), h3dots=dict(map='h3dots', color='#ffffff', tile=[.032, .032], rough=.6), h3frame=dict(map='h3rim', color='#d2b18e', tile=[1.2, .3], rough=.28), h3gilt=dict(color='#b9942f', rough=.34, metal=.35), h3leaf=dict(map='h3set', color='#c89a86', tile=[1.2, .6], rough=.24),
 h3brass=dict(color='#c69a42', rough=.24, metal=.75), h3gold=dict(color='#8a6a34', rough=.36, metal=.45), h3silver=dict(color='#c3c5c7', rough=.30, metal=.35), h3screen=dict(color='#262a28', rough=.10), h3soft=dict(color='#dfe8e8', rough=.22, opacity=.62), h3film=dict(color='#ffffff', rough=.16, opacity=.70, two=True), h3wrap=dict(color='#f4f6f2', rough=.10, opacity=.22, two=True),
 h3plate=dict(color='#a9cfc2', rough=.04, opacity=.16, shine=1), h3cream=dict(color='#ffffff', rough=.38, two=True), h3jelly=dict(color='#ffffff', rough=.09), h3rubber=dict(color='#ffffff', rough=.34), h3bag=dict(color='#ffffff', rough=.20, two=True), mint=dict(color='#ffffff', rough=.3))
def wall(k, ax, c, a0, a1, y0, y1, sg, mat, holes=(), lm=None):
    if ax == 'x': o, u = ((c, y0, a1), (0, 0, -1.)) if sg > 0 else ((c, y0, a0), (0, 0, 1.)); f = (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0)) if sg > 0 else (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0))
    else: o, u = ((a0, y0, c), (1., 0, 0)) if sg > 0 else ((a1, y0, c), (-1., 0, 0)); f = (lambda h: (h[0] - a0, h[1] - y0, h[2] - a0, h[3] - y0)) if sg > 0 else (lambda h: (a1 - h[2], h[1] - y0, a1 - h[0], h[3] - y0))
    q = [f(h) for h in holes]; k.panel(o, u, (0, 1., 0), a1 - a0, y1 - y0, mat, q, lm); blind(k, o, u, (0, 1., 0), a1 - a0, y1 - y0, q)
def blind(k, o, u, v, w, h, holes=()):
    """3 mm behind a wall, a floor, a ceiling its unseen back: where a leg stands on the tiles or a frame lies on the plaster, the light looked for there slipped through and found the day outside, and the feet of things glowed"""
    u, n = np.array(u, float), np.cross(u, v); k.panel(tuple(np.array(o, float) + u * w - n * .003), tuple(-u), v, w, h, 'blind', [(w - q[2], q[1], w - q[0], q[3]) for q in holes], 0)
M['blind'] = dict(color='#000000', rough=1., hidden=True)
def floor(k, x0, z0, x1, z1, y, mat='h3tile', lm=None): k.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, mat, lm=lm, uv0=((x0 - .204) % 1.2, (.162 - z1) % 1.2)); blind(k, (x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0)
def ceiling(k, x0, z0, x1, z1, y, mat='ceil'): k.panel((x0, y, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, mat); blind(k, (x0, y, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0)
# ─────────────────────────────────────────────── the shell
WIN = (.33, .79, 1.56, 2.12)                                                                    # the shelf-window in the partition: x, y, x, y
SW = (.35, ST + .73, 2.55, 2.18); SD = (2.72, ST, 3.40, 2.18)                                       # the back wall's sliding window and the door to the loggia
HWIN = (2.77, 1.405, 3.32, 2.065); ENT = (-1.0, 0, -.18, 2.03)                                    # the hall's barred window; the steel door to the stair, in the hall's east wall (z, y, z, y)
def shell(k):
    w = 'h3wall'
    floor(k, 0, 0, W, D, 0, lm=64); ceiling(k, 0, 0, W, D, H); floor(k, HW, HN, W, -.11, HY); floor(k, D0 + .05, -.11, D1 - .05, -.0, HY); ceiling(k, HW, HN, W, -.11, H); floor(k, 0, D, W, B1, ST); ceiling(k, 0, D, W, B1, H)
    k.panel((D0 + .05, 0, 0), (1, 0, 0), (0, 1, 0), D1 - D0 - .10, HY, 'h3tile#d8d0c4'); k.box(D0 + .05, HY - .003, -.022, D1 - .05, HY + .0012, .0015, 'pl#cfc7b8', lm=0)      # the hall lies a finger higher, a pale strip along its edge (028)
    k.panel((W, 0, D), (-1, 0, 0), (0, 1, 0), W - 2.16, ST, 'h3tile#e8d2c8', uv0=(.1, .1)); k.box(2.16, ST - .012, D - .012, W, ST + .001, D + .004, 'h3tile#d9c6ba', lm=0)
    wall(k, 'z', 0, 0, W, 0, H, 1, w, [(D0 + .02, 0, D1 - .02, HD - .02)]); wall(k, 'z', -.11, HW, W, 0, H, -1, w, [(D0 + .02, 0, D1 - .02, HD - .02)]); wall(k, 'x', 0, 0, D, 0, H, 1, w); wall(k, 'x', W, 0, P1, 0, H, -1, w)
    wall(k, 'x', HW, HN, -.11, 0, H, 1, w); wall(k, 'x', W, HN, -.11, 0, H, -1, w, [ENT]); wall(k, 'z', HN, HW, W, 0, H, 1, w, [HWIN])
    # the partition, its two faces, its end, the lintel over the way through
    q = (WIN[0], WIN[1], WIN[2], WIN[3]); wall(k, 'z', D, 0, 2.16, 0, H, -1, w, [q]); wall(k, 'z', P1, 0, 2.16, ST, H, 1, w, [q]); wall(k, 'x', 2.16, D, P1, 0, 2.32, 1, w); wall(k, 'z', D, 2.16, W, 2.32, H, -1, w); wall(k, 'z', P1, 2.16, W, 2.32, H, 1, w); k.quad((2.16, 2.32, D), (W, 2.32, D), (W, 2.32, P1), (2.16, 2.32, P1), w)
    wall(k, 'x', 0, P1, B1, ST, H, 1, w); wall(k, 'x', W, P1, B1, ST, H, -1, w); wall(k, 'z', B1, 0, W, ST, H, -1, w, [SW, SD])
    # the reveals of the back wall's openings
    for x0, y0, x1, y1 in (SW, SD): k.quad((x0, y0, L0), (x0, y0, B1), (x0, y1, B1), (x0, y1, L0), w); k.quad((x1, y0, B1), (x1, y0, L0), (x1, y1, L0), (x1, y1, B1), w); k.quad((x0, y1, B1), (x1, y1, B1), (x1, y1, L0), (x0, y1, L0), w); k.quad((x0, y0, L0), (x1, y0, L0), (x1, y0, B1), (x0, y0, B1), w)
    x0, y0, x1, y1 = HWIN; k.quad((x0, y0, HN), (x1, y0, HN), (x1, y0, HN - .12), (x0, y0, HN - .12), w); k.quad((x0, y0, HN), (x0, y0, HN - .12), (x0, y1, HN - .12), (x0, y1, HN), w); k.quad((x1, y0, HN - .12), (x1, y0, HN), (x1, y1, HN), (x1, y1, HN - .12), w); k.quad((x0, y1, HN - .12), (x1, y1, HN - .12), (x1, y1, HN), (x0, y1, HN), w)
    # the beam along the west wall under the ceiling, the white duct of the wires: along it from the corner, then down to the socket (016)
    k.box(0, H - .118, .0, .022, H - .001, D, w, skip='xz', lm=30); d = 'pl#e4e6dd'; k.box(0, H - .134, 3.345, .010, H - .118, D, d, lm=0); k.box(0, 1.405, 3.330, .010, H - .118, 3.346, d, lm=0)
    # soot over the shelf where incense burns, damp under the beam (016)
    k.quad((.02, H - .003, 1.86), (.02, H - .003, 1.02), (.80, H - .003, 1.02), (.80, H - .003, 1.86), 'h3soot', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=24); k.picture((.004, 1.98, 3.00), (.004, 1.98, 2.02), (.004, H - .13, 2.02), (.004, H - .13, 3.00), 'h3damp', lm=24)
def solids(k):
    for b in ((-.2, 0, -.2, 0, H, D + 3.5), (W, 0, -1.3, W + .2, H, D + 3.6), (0, 0, -.12, D0 + .03, H, 0), (D1 - .03, 0, -.12, W, H, 0), (HW - .2, 0, -1.2, HW, H, -.1), (HW, 0, -1.3, W, H, HN), (0, 0, D, 2.16, H, P1), (0, 0, B1, SD[0] + .03, H, L0), (SD[2] - .03, 0, B1, W, H, L0), (0, 0, L1 - .1, W, H, L1 + .2)): k.solid(b[:3], b[3:])
# ─────────────────────────────────────────────── the doors
def flat(k, pts, w, z, mat, t=.0045):
    """a strip of flat iron lying in the pane's plane, w wide"""
    ribbon(k, curve([(x, y) for x, y in pts], 5) if len(pts) > 2 else pts, w, z - t, z + t, mat)
def doorleaf(k):
    """the wooden leaf: two raised panels, over them a brown pane behind cream-coloured iron, lever and lock (028, 031, 038, 043, 045)"""
    m = 'h3leaf'; w, h, t = .74, 2.05, .040; low, mid = (.105, .13, .635, .80), (.105, .925, .635, 1.315); pane = (.105, 1.42, .635, 1.935)
    for s in (1, -1):
        with k.at(m=np.eye(4) if s > 0 else np.array([[-1, 0, 0, w], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1.]])):
            k.panel((0, 0, t / 2), (1, 0, 0), (0, 1, 0), w, h, m, [low, mid, pane], lm=48, turn=1); [field(k, rect(*q), [(0, t / 2), (.004, t / 2 + .005), (.014, t / 2 + .004), (.022, t / 2 - .006), (.030, t / 2 - .006), (.070, t / 2 - .0005)], m, lm=40) for q in (low, mid)]
            field(k, rect(*pane), [(0, t / 2), (.004, t / 2 + .003), (.012, t / 2 + .002), (.014, .003)], m, cap='h3pane', lm=30)
    k.box(0, 0, -t / 2, w, h, t / 2, m, skip='zZX', grain='y'); k.quad((w, 0, t / 2), (w, 0, -t / 2), (w, h, -t / 2), (w, h, t / 2), 'h3rim#c8a078', lm=20)            # the lock's edge is bare, lighter wood
    i = 'pl#d6cda8'; z = t / 2 + .004; x0, y0, x1, y1 = pane; X, Y = (lambda u: x0 + u), (lambda v: y0 + v)                              # the iron stands toward the room
    [flat(k, [(X(u), y0 + .004), (X(u), y1 - .004)], .013, z, i) for u in (.045, .098, .498)]; [flat(k, [(x0 + .036, y), (x1 - .020, y)], .013, z - .001, i) for y in (y0 + .010, y1 - .010)]; cx, cy = X(.298), (y0 + y1) / 2
    for s in (1, -1):                                              # one half and the same again, turned about the middle
        q = lambda *p: [(cx + s * (X(u) - cx), cy + s * (Y(v) - cy)) for u, v in p]; flat(k, q((.098, .180), (.112, .100), (.165, .034), (.225, .014)), .012, z + .001, i); flat(k, q((.225, .014), (.300, .050), (.352, .130), (.395, .228), (.412, .270)), .012, z + .0015, i); [flat(k, q(*p), .012, z + .001, i) for p in (((.098, .180), (.212, .222)), ((.212, .222), (.212, .330)), ((.360, .230), (.498, .296)))]
    for s in (1, -1):
        z = s * t / 2; k.box(.692 - .021, .84, min(z, z + s * .007), .692 + .021, 1.11, max(z, z + s * .007), 'gl#1b1f1e', r=.004, lm=0); k.box(.692 - .013, .86, min(z, z + s * .0095), .692 + .013, 1.09, max(z, z + s * .0095), 'h3silver#9a968c', r=.003, lm=0); k.cyl((.692, 1.035, z), (.692, 1.035, z + s * .052), .0100, 'h3silver#8d8a82', n=12, caps=False); stem(k, [(.692, 1.035, z + s * .050), (.665, 1.036, z + s * .056), (.610, 1.034, z + s * .055), (.572, 1.032, z + s * .054)], [.0105, .0110, .0105, .0095], 'h3silver#8d8a82', 3, 10); k.cyl((.692, .905, z + s * .009), (.692, .905, z + s * .016), .0085, 'h3silver#b8b4a8', n=12)
    k.box(w - .0005, .86, -.011, w + .0012, 1.09, .011, 'h3silver#b0a078', lm=0); [k.box(w + .001, a, -.005, w + .002 + (.006 if j == 0 else 0), b, .005, 'dark' if j else 'h3silver', lm=0) for j, (a, b) in enumerate(((1.045, 1.065), (.985, 1.005), (.900, .925)))]; k.solid((0, 0, -.03), (w, 2, .03))
def doors(k):
    f = 'h3frame'
    for x0, x1, s in ((D0, D0 + .055, 1), (D1 - .055, D1, -1)): k.box(x0, 0, -.125, x1, HD - .055, .012, f, r=.004, grain='y', lm=24); [k.box(x0 + a, 0, .012, x0 + a + w_, HD - .055 + (.0 if a else .0), .012 + d, f, r=.003, grain='y', lm=0) for a, w_, d in ((.006, .014, .008), (.024, .020, .0055), (.046, .006, .004))]
    k.box(D0, HD - .055, -.125, D1, HD, .012, f, r=.004, grain='x', lm=24); [k.box(D0 + .006, HD - .055 + a, .012, D1 - .006, HD - .055 + a + w_, .012 + d, f, r=.003, grain='x', lm=0) for a, w_, d in ((.035, .014, .008), (.011, .020, .0055), (.003, .006, .004))]
    with k.at(D1 - .070, .010, .030, ry=-89): doorleaf(k)
    # the steel door to the stair: cream bars with bows over dark glass, a band of small panes between (028, 029, 030)
    z0, _, z1, y1 = ENT; X = W + .03; c = 'pl#d2c9a2'; j = 'pl#a9a7b4'
    k.quad((X + .05, 0, z0), (X + .05, 0, z1), (X + .05, y1, z1), (X + .05, y1, z0), 'gl#59696c', lm=24); [k.box(X - .03, HY, z, X + .05, y1, z + .045, j, r=.004, lm=0) for z in (z0, z1 - .045)]; k.box(X - .03, y1 - .05, z0, X + .05, y1, z1, j, r=.004, lm=0); k.box(X - .010, HY, (z0 + z1) / 2 - .020, X + .03, y1 - .05, (z0 + z1) / 2 + .020, c, r=.003, lm=0)
    for a, b in ((z0 + .045, (z0 + z1) / 2 - .020), ((z0 + z1) / 2 + .020, z1 - .045)):
        [k.box(X - .008, y, a, X + .012, y + h, b, c, r=.002, lm=0) for y, h in ((HY, .045), (.74, .040), (.835, .040), (y1 - .090, .040))]; [k.box(X, .10, z, X + .012, .74, z + .012, 'gl#6d7c80', lm=0) for z in ((a + b) / 2 - .05, (a + b) / 2 + .04)]; m_ = (a + b) / 2; [k.box(X - .004, .78, z, X + .008, .835, z + .010, c, lm=0) for z in np.linspace(a + .01, b - .02, 5)]
        [k.box(X - .004, .875, z, X + .008, y1 - .09, z + .011, c, lm=0) for z in np.linspace(a + .035, b - .046, 4)]; [k.tube([(X - .002, y + s * .075 * math.sin(t), m_ + (b - a) * .34 * math.cos(t)) for t in np.linspace(0, math.pi, 13)], .0055, c, n=5, caps=False) for y, s in ((1.04, -1), (1.62, 1))]; k.box(X - .005, 1.30, a, X + .007, 1.312, b, c, lm=0)
    k.box(X - .055, .93, z1 - .100, X - .028, 1.12, z1 - .050, 'pl#6a6c70', r=.004, lm=0); k.cyl((X - .055, 1.05, z1 - .075), (X - .092, 1.05, z1 - .075), .008, 'steel', n=8); k.cyl((X - .088, 1.05, z1 - .080), (X - .088, 1.05, z1 - .180), .008, 'steel', n=8)
    # the hall's window: green glass behind cream bars, four scrolls about a cross (038, 043, 059)
    x0, y0, x1, y1 = HWIN; k.quad((x0, y0, HN - .10), (x1, y0, HN - .10), (x1, y1, HN - .10), (x0, y1, HN - .10), 'mint#8fbcae', lm=30); g = 'pl#c8c2a0'; z = HN - .03
    [k.box(x, y0, z, x + .010, y1, z + .010, g, lm=0) for x in np.linspace(x0, x1 - .010, 6)]; [k.box(x0, y, z - .004, x1, y + .010, z + .006, g, lm=0) for y in np.linspace(y0, y1 - .010, 6)]; c0, c1 = x0 + (x1 - x0) * .60, y0 + (y1 - y0) * .50
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(c0 + sx * (.006 + .062 * t ** .8 * 1.0 - .020 * max(0, t - .72) / .28), c1 + sy * (.112 * math.sin(t * 2.3) * .92 + (.0 if t < .8 else .020 * (t - .8) / .2)), z + .010) for t in np.linspace(0, 1, 12)], .0042, g, n=5, caps=False); k.tube([(c0 + sx * (.050 + .014 * math.cos(t)), c1 + sy * (.094 + .014 * math.sin(t)), z + .010) for t in np.linspace(-1.2, 3.8, 11)], .0038, g, n=5, caps=False)
def hall(k):
    y = HY; k.box(2.50, y, -.44, 3.12, y + .009, -.13, 'cl#8a1a22', lm=40)
    for x, z, ry, c in ((2.47, -.93, 30, '2a3550'), (2.53, -.80, 60, '3a3b40'), (2.76, -.97, -14, '5a3030'), (2.90, -.99, 8, '26262a'), (3.02, -.97, -8, '1f4a7a'), (3.14, -.99, 14, 'c84a72'), (2.80, -.58, 24, 'd05a7c'), (3.06, -.70, -24, 'd8a41c'), (3.13, -.60, 6, '9a8a62'), (3.27, -.66, 30, 'd8a41c'), (3.36, -.86, 18, '27405e'), (3.34, -.40, 70, '2c3444')):
        with k.at(x, y + .001, z, ry=ry): slipper(k, c)
    with k.at(2.60, y + .009, -.24): lump(k, .24, .17, .055, 'cl#cfd0ca', 5, rough=.6)
    with k.at(HW + .02, 1.5, -.6, ry=90): switch(k, .12, .075, 2)
    with k.at((HW + W) / 2, H - .10, -.6): k.lathe([(1e-3, 0), (.045, .012), (.05, .04), (.035, .07), (.03, .1)], 'gl#e6e6dc', 14)
def slipper(k, c, L=.245):
    """a pair of plastic slippers with a broad band, kicked off"""
    m = 'mt#' + c; g = R(int(c, 16) % 997)
    for s in (-1, 1):
        with k.at(s * .052, 0, g.uniform(-.03, .03), ry=s * -4 + g.uniform(-9, 9)):
            t = np.linspace(0, 2 * np.pi, 19)[:-1]; o = [((.0415 + .0045 * math.sin(a) - .0055 * math.cos(2 * a + .4)) * math.cos(a) * (1.06 if math.cos(a) * s < 0 else .96), L / 2 * math.sin(a)) for a in t]; k.extrude(o, 0, .017, m, lm=0, smooth=True); k.extrude([(x * .90, z * .95) for x, z in o], .017, .0195, m, lm=0)
            P = np.array([[(-.041 * math.cos(a) * (1 + .04 * q), .012 + (.046 - .010 * q) * math.sin(a) ** .8, .028 + q * .038 + .006 * math.sin(a)) for a in np.linspace(0, math.pi, 8)] for q in (-1., 0., 1.)]); k.net(P, 'mt2#' + c, two=True, thick=.004, lm=0)
M['mt2'] = dict(color='#ffffff', rough=.55, two=True)
# ─────────────────────────────────────────────── along the walls of the living room
def northwall(k):
    with k.at(.90, 2.575, 0): tubelamp(k, 1.24, 0, 'tube'); k.box(-.030, -.010, 0, .0, .045, .045, 'pl#b9ad74', r=.004, lm=0); k.box(1.24, -.010, 0, 1.272, .045, .045, 'pl#b9ad74', r=.004, lm=0)
    # the board of switches on the pier: clear plastic on four screws, a yellowed switch, sockets (031, 032); the wires along the ceiling and their box
    x0 = U3 + .068; k.box(x0, 1.045, .0, x0 + .112, 1.325, .009, 'pl#dfe0d6', r=.002, lm=30); [k.cyl((x0 + a, b, .009), (x0 + a, b, .0115), .004, 'steel', n=8) for a in (.010, .102) for b in (1.056, 1.314)]; [k.box(x0 + .012, y, .009, x0 + .052, y + h, .020, 'pl#' + c, r=.004, lm=0) for y, h, c in ((1.245, .054, 'cfc08a'), (1.072, .050, 'd8cda0'))]; k.box(x0 + .018, 1.258, .020, x0 + .046, 1.286, .0235, 'pl#e2d8b0', r=.002, lm=0); k.box(x0 + .012, 1.150, .009, x0 + .066, 1.212, .016, 'pl#eeeee6', r=.003, lm=0)
    [k.box(x0 + a, y, .0162, x0 + a + .005, y + .012, .0166, 'dark', lm=0) for a in (.026, .046) for y in (1.166, 1.186)]; [k.box(x0 + a, 1.090, .0202, x0 + a + .005, 1.104, .0206, 'dark', lm=0) for a in (.022, .036)]; k.box(3.425, 2.480, 0, 3.535, 2.560, .045, 'pl#dcd9c0', r=.004)
    for p in ([(2.17, 2.600, .010), (2.20, 2.655, .006), (2.75, 2.690, .006), (3.25, 2.690, .006), (3.56, 2.720, .008)], [(2.17, 2.590, .014), (2.22, 2.662, .010), (2.80, 2.700, .008), (3.24, 2.684, .010)], [(3.25, 2.690, .010), (3.262, 2.40, .008), (3.245, HD + .02, .014)], [(3.27, 2.690, .010), (3.290, 2.38, .008), (3.26, HD + .01, .014)], [(3.46, 2.560, .02), (3.48, 2.640, .012), (3.50, 2.560, .02)], [(3.25, 2.690, .010), (3.42, 2.735, .010), (3.56, 2.716, .010)],
              [(2.16, 2.572, .012), (2.150, 2.30, .010), (2.165, UT + .01, .012)], [(.88, 2.566, .012), (.70, 2.42, .008), (.52, 2.26, .008), (.30, 1.975, .012)], [(.93, 2.612, .012), (1.30, 2.640, .006), (1.75, 2.664, .006), (2.19, 2.656, .008)]): wire(k, p, '7c7e7d', .0021)
    [k.box(x - .006, y - .010, 0, x + .006, y + .010, .012, 'pl#c8c6b8', r=.002, lm=0) for x, y in ((2.225, 2.660), (3.250, 2.692), (3.545, 2.722))]
def altar(k, L=.80, dp=.34):
    """a shelf for the ancestors high on the wall: a board on two carved brackets, on it a bowl of sand with the red feet of burnt incense (011, 016: its under side, a bracket and the sticks are all that shows; the rest is a guess)"""
    m = 'h3set#e8b098'; k.box(-L / 2, 0, 0, L / 2, .024, dp, m, r=.004, grain='x', lm=48); k.box(-L / 2 + .01, -.034, dp - .030, L / 2 - .01, 0, dp - .014, m, r=.002, grain='x', lm=0)
    t = [(0, 0), (.27, 0), (.262, -.020), (.225, -.030), (.215, -.048), (.180, -.044), (.158, -.066), (.120, -.060), (.100, -.090), (.058, -.086), (.040, -.122), (0, -.130)]
    for s in (-1, 1):
        x = s * (L / 2 - .065)
        with k.at(x, 0, 0, ry=-90): o = [(z, y) for z, y in t][::-1]; field(k, o, [(0, -.009), (.0015, .009)], m)
        with k.at(x, 0, 0, ry=90): o = [(-z, y) for z, y in t]; field(k, o, [(0, -.009), (.0015, .009)], m)
    [k.cyl((s * (L / 2 - .065) + e * .0095, y, z), (s * (L / 2 - .065) + e * .0100, y, z), .011, 'mt#2c120a', n=10) for s in (-1, 1) for e in (-1, 1) for z, y in ((.055, -.040), (.105, -.030), (.155, -.022))]
    with k.at(0, .024, .17):
        k.lathe([(.040, 0), (.046, .004), (.050, .014), (.074, .050), (.078, .074), (.074, .086), (.080, .092), (.078, .097), (.070, .094), (.068, .080), (1e-4, .078)], 'gl#dfe4e8', 28); [k.lathe([(r, y), (r, y + .0025)], 'gl#3a5a9a', 28) for r, y in ((.0502, .014), (.0786, .073))]; g = R(7); [k.cyl((r * math.cos(a), .078, r * math.sin(a)), (r * 1.25 * math.cos(a), .078 + h, r * 1.25 * math.sin(a)), .0013, 'mt#a8242a', n=4) for a, r, h in zip(g.uniform(0, 6.28, 22), g.uniform(.0, .052, 22), g.uniform(.055, .10, 22))]
    for x in (-.20, .20):
        with k.at(x, .024, .15): k.lathe([(.024, 0), (.026, .004), (.018, .018), (.034, .060), (.036, .084), (.022, .118), (.018, .130), (.026, .146), (.024, .146), (.016, .130)], 'gl#e2e6ea', 20); [k.lathe([(r, y), (r, y + .002)], 'gl#3a5a9a', 20) for r, y in ((.0362, .082), (.0265, .004))]
    for x in (-.075, 0, .075):
        with k.at(x, .024, .285): cup(k, .017, .026, 'e6e9ec')
def westside(k):
    # two armchairs side by side; on the far one a big blue bag, on the near one a red cushion, blankets, and across its arms the keyboard with a biscuit tin (039, 041, 042, 044, 046)
    for z in (1.46, 2.22):
        with k.at(.050, 0, z, ry=90): armchair(k, D_=.595)
    with k.at(.345, .29, 1.47): sack(k, .44, .46, .235, 'h3bag#2a76c0', 3, 44, 22, crumple=.045)
    with k.at(.27, 0, .845, ry=90): stool(k)
    with k.at(.25, .2865, .845, ry=78): k.box(-.105, 0, -.075, .105, .012, .075, 'gl#b8202a', r=.001, lm=0, mats={'X': 'pa#e8e2d4', 'Z': 'pa#e8e2d4'}); k.box(-.085, .0122, -.052, .085, .0125, -.030, 'gl#f0ddc0', lm=0)            # a red book and a small white cloth on it (032)
    with k.at(.32, .299, .80, ry=30): lump(k, .13, .10, .030, 'cl#e4e6e4', 8, 16, .8)
    with k.at(.415, .291, 2.185, ry=90): u, v = np.meshgrid(np.linspace(-1, 1, 17), np.linspace(-1, 1, 17)); pillow(k, .47, .33, .115, 'h3pillow', 16, uv=np.stack([.23 + u * .235, .30 + v * .17], 2))
    with k.at(.305, .385, 2.20, ry=90): lump(k, .52, .46, .185, 'cl#4b4f2f', 21, 32, .5)
    for z, x, s, c in ((2.345, .425, 22, 'cl#d3d5d2'), (2.120, .440, 23, 'h3sprig')):                                    # two light cloths thrown over the blanket's front
        with k.at(x, .425, z, ry=90, rx=50): lump(k, .21, .22, .060, c, s, 24, .8)
    with k.at(.300, .581, 2.20, ry=90): keyboard(k)
    with k.at(.270, .581 + .1085, 2.43, ry=62, rx=0), k.at(rx=5.2): tin(k)
    with k.at(.32, 0, 2.30): hamper(k)
    with k.at(.30, .0, 1.985): basin(k, .27, .22, .115, '3fae92'); k.lathe([(.090, .115), (.096, .118), (.090, .121)], 'gl#4cbca0', 24); stem(k, [(.05, .118, -.02), (.10, .136, 0), (.05, .118, .03)], .008, 'gl#17181a', 5, 7)
    # the other keyboard on its stand (011, 044)
    with k.at(.215, 0, 3.145, ry=90): kbstand(k, .88, .60); 
    with k.at(.215, .60, 3.145, ry=90): keyboard(k, .94)
    with k.at(.36, .5815, 1.815, ry=84): u, v = np.meshgrid(np.linspace(-.5, .5, 7), np.linspace(-.5, .5, 9)); k.net(np.stack([u * .21, .001 + .010 * np.abs(np.sin(v * 3 + u)) , -v * .297], 2), 'pa2#eceff2', two=True)            # a sheet of paper on the arms where the two chairs meet (037)
    # the wall over it: the socket and its leads, the painting, the fan on its bracket; the certificate, the calendar (011-016)
    with k.at(.0, 1.36, 3.34, ry=90): k.box(-.062, -.042, 0, .062, .042, .010, 'pl#e8e6da', r=.003, lm=0); [k.box(x - .003, y - .010, .0102, x + .003, y + .010, .0106, 'dark', lm=0) for x in (-.034, -.018, .018, .034) for y in (0,)]; k.box(-.040, -.006, .010, -.012, .052, .046, 'pl#17181a', r=.005, lm=0); k.box(.012, -.020, .010, .038, .020, .040, 'pl#1c1d20', r=.005, lm=0)
    wire(k, [(.044, 1.35, 3.37), (.05, 1.14, 3.46), (.05, .84, 3.55), (.05, .72, 3.52)]); wire(k, [(.040, 1.34, 3.315), (.05, 1.10, 3.25), (.06, .86, 3.12), (.05, .70, 3.02)]); wire(k, [(.012, 2.20, 3.02), (.012, 1.98, 3.03)]); wire(k, [(.012, 1.58, 3.03), (.016, 1.30, 3.02), (.020, 1.05, 3.04), (.045, .82, 3.0), (.05, .70, 2.98)])
    with k.at(.004, 1.80, 3.04, ry=90, rx=2): framed(k, .43, .43, 'h3paint', 'black'); k.cyl((0, .215, .004), (0, .245, .001), .0025, 'steel', n=5)
    with k.at(.004, 1.87, 4.02, ry=90): framed(k, .35, .28, 'h3cert', 'wood', mount=.004)
    with k.at(.006, 1.18, 4.02, ry=90): u, v = np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 1, 12)); k.net(np.stack([-.19 + .38 * u, .60 * v, .003 + .010 * np.sin(v * 3.1) ** 2 + .004 * np.sin(u * 3.1)], 2), 'h3cal', uv='unit', lm=50); [k.cyl((-.20, y, .006), (.20, y, .006), .0085, 'gl#5a2a18', n=10) for y in (0, .60)]; wire(k, [(-.12, .60, .004), (0, .66, .002), (.12, .60, .004)], '3a3a3c', .0015)
    with k.at(.0, 2.27, 3.04, ry=90): k.box(-.05, -.09, 0, .05, .05, .06, 'pl#24262b', r=.008); k.cyl((0, -.02, .05), (0, .0, .19), .018, 'pl#24262b', n=10)
    with k.at(.27, 2.27, 3.04, ry=90, rx=12): fanhead(k, .20, '2a2d33', '33506a', '24262b', wires=36, move=None, back='24262b')
    with k.at(.0, 2.08, 1.45, ry=90): altar(k)
def boxfan(k):
    """a square fan of grey-beige plastic, level slats in its round opening, a broad disc in the middle, small keys on top (009, 012, 014, 015)"""
    c = 'pl#a9aa9d'; H_ = .455; o = rr(.385, H_, .028, 3); r = .158; t = np.linspace(0, 2 * np.pi, 41)[:-1]; hole = [(r * math.cos(a), -.012 + r * math.sin(a)) for a in t]
    with k.at(0, H_ / 2 + .012, 0):
        holed(k, [(x * .985, y * .985) for x, y in o], hole, .064, c, lambda p: p, 0); k.net(np.array([[(x * s, y * s, z) for x, y in (o + o[:1])] for s, z in ((1, -.060), (1, .052), (.985, .064))]), c, lm=0); k.quad((.19, -H_ / 2, -.060), (-.19, -H_ / 2, -.060), (-.19, H_ / 2, -.060), (.19, H_ / 2, -.060), 'pl#93958a', lm=0); lining(k, hole, .018, .064, 'pl#93958a'); k.cyl((0, -.012, .016), (0, -.012, .018), r, 'pl#34383a', n=26)
        for i in range(3): a = i * 2.094 + .4; k.net(np.array([[(q * math.cos(a + w), -.012 + q * math.sin(a + w), .024 + .010 * w) for w in np.linspace(-.52, .52, 5)] for q in (.03, .09, .145)]), 'pl#5a7088', two=True, lm=0)
        for y in np.arange(-.148, .150, .0135): w = math.sqrt(max(0, r * r - y * y)); [k.quad((x0, y - .012 - .003, .050), (x1, y - .012 - .003, .050), (x1, y - .012 + .004, .058), (x0, y - .012 + .004, .058), 'pl#c0c1b4', lm=0) for x0, x1 in (((-w, w),) if abs(y) > .046 else ((-w, -math.sqrt(.046 ** 2 - y * y)), (math.sqrt(.046 ** 2 - y * y), w)))]
        [k.box(s_ * x - .002, -.012 - math.sqrt(r * r - x * x), .049, s_ * x + .002, -.012 + math.sqrt(r * r - x * x), .057, 'pl#b4b5a8', lm=0) for x in (.052, .104) for s_ in (-1, 1)]; k.tube([(r * .99 * math.cos(a), -.012 + r * .99 * math.sin(a), .062) for a in t], .0045, 'pl#b9baad', n=5, closed=True)
        with k.at(0, -.012, .050, rx=90): k.lathe([(.047, 0), (.047, .010), (.040, .014), (.032, .012), (1e-4, .013)], 'pl#b4b6aa', 24)
        k.box(-.165, H_ / 2 - .004, -.025, .165, H_ / 2 + .010, .030, 'pl#85877c', r=.004, lm=0); [k.box(.075 + i * .019, H_ / 2 + .008, -.002, .089 + i * .019, H_ / 2 + .017, .014, 'pl#' + q, r=.002, lm=0) for i, q in enumerate(('b8342c', 'd8d8cc', 'd8d8cc', 'd8d8cc'))]; k.box(.085, H_ / 2 - .035, .0635, .150, H_ / 2 - .024, .0645, 'pl#5f7a6a', lm=0)
    [k.box(s_ * .13 - .032, 0, -.072, s_ * .13 + .032, .016, .080, 'pl#9b9d91', r=.005, lm=0) for s_ in (-1, 1)]
def telephone(k):
    c = 'pl#e4e6e1'; k.box(-.105, 0, -.10, .105, .030, .10, c, r=.012, lm=0); k.box(-.095, .030, -.092, .095, .040, .090, c, r=.010, lm=0); sweep(k, curve([(-.080, .072, -.085), (-.078, .078, -.050), (-.076, .070, 0), (-.078, .078, .050), (-.080, .072, .085)], 4), rr(.042, .030, .012, 3), 'pl#eceeea'); [k.box(.000 + (i % 3) * .026, .040, -.045 + (i // 3) * .024, .018 + (i % 3) * .026, .045, -.029 + (i // 3) * .024, 'pl#8f9492', r=.003, lm=0) for i in range(12)]; k.box(0, .040, -.082, .070, .043, -.058, 'gl#5a6a5a', lm=0); coil(k, [(-.100, .016, .070), (-.125, .012, .090), (-.150, -.012, .095), (-.156, -.080, .096), (-.150, -.170, .100), (-.135, -.205, .085), (-.128, -.150, .080), (-.125, -.050, .078), (-.118, .010, .060)], .0085, .0022, c, 30)
def coil(k, path, r, w, mat, turns):
    """a coiled cord along points"""
    P = curve(path, 24); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = turns * 6; q = np.linspace(0, L[-1], n + 1); C = np.stack([np.interp(q, L, P[:, i]) for i in range(3)], 1); t = nrm(np.gradient(C, axis=0)); a = nrm(np.cross(t, [0, 0, 1.])); b = np.cross(t, a); u = np.arange(n + 1) * 2 * np.pi / 6; k.tube(C + r * (np.cos(u)[:, None] * a + np.sin(u)[:, None] * b), w, mat, n=3, caps=False)
def lampfigure(k):
    """the lamp: on a cream-and-green china drum a bulging pot of brown glaze, from it a root, on the root a draped figure with both arms raised to her hair, over her a cone of dull red cloth (001, 009, 012, 014)"""
    k.lathe([(.090, 0), (.104, .010), (.112, .040), (.124, .110), (.124, .170), (.110, .235), (.100, .258), (.112, .268), (.112, .282), (1e-4, .282)], 'gl#c2c6b6', 30); b = 'gl#64806c'
    for i in range(7): a = i * 2 * np.pi / 7; [ballx(k, r * math.cos(a + d), y, r * math.sin(a + d), w, h, w, b, 7, 5) for d, y, r, h, w in ((0, .150, .1225, .024, .010), (.20, .145, .1225, .014, .008), (-.20, .145, .1225, .014, .008), (0, .098, .1215, .008, .012), (.32, .200, .1165, .006, .012))]; k.lathe([(.1128, .270), (.1128, .280)], b, 30)
    w = 'gl#6a3a14'; d = 'gl#331a0b'; k.lathe([(.098, .282), (.126, .300), (.136, .325), (.132, .350), (.112, .372), (.104, .380), (.108, .390), (.092, .400)], w, 30); [k.ball(.112 * math.cos(a), .378, .112 * math.sin(a), .0085, 'gl#8a5520', 6, 4) for a in np.linspace(0, 2 * np.pi, 29)[:-1]]
    g_ = R(9); k.lathe([(.094, .398), (.078, .425), (.060, .465), (.046, .52), (.040, .56)], d, 14); [stem(k, [(.090 * math.cos(a), .400, .090 * math.sin(a)), (.070 * math.cos(a + .3), .450, .070 * math.sin(a + .3)), (.042 * math.cos(a + .5), .545, .042 * math.sin(a + .5))], [.018, .014, .008], w if i % 2 else d, 3, 7) for i, a in enumerate(np.arange(7) * .9)]
    rows = np.array([(.52, .0, .040, .037), (.60, .004, .046, .042), (.70, .010, .053, .048), (.79, .014, .062, .056), (.85, .012, .066, .057), (.905, .005, .054, .047), (.95, -.002, .043, .039), (1.0, -.005, .048, .041), (1.055, -.005, .059, .042), (1.085, -.004, .054, .038), (1.105, -.003, .030, .028), (1.125, -.002, .0185, .0185), (1.150, -.002, .017, .017)]); q = curve(rows, 3); th = np.linspace(0, 2 * np.pi, 23); fold = lambda y: .10 * np.clip((.86 - y) / .12, 0, 1)
    k.net(np.array([[(x + rx_ * math.cos(a) * (1 + fold(y) * math.sin(8 * a + y * 14)), y, -rz_ * math.sin(a) * (1 + fold(y) * math.sin(8 * a + y * 14))) for a in th] for y, x, rx_, rz_ in q]), w); ballx(k, -.002, 1.180, .002, .027, .033, .029, w, 14, 10); ballx(k, -.004, 1.192, -.012, .031, .028, .028, d, 12, 8)
    [stem(k, [(s_ * .044, 1.072, 0), (s_ * .078, 1.098, .008), (s_ * .104, 1.130, .012), (s_ * .086, 1.170, .004), (s_ * .036, 1.196, -.006)], [.0175, .0155, .0130, .0125, .0100], w, 4, 9) for s_ in (-1, 1)]; stem(k, [(-.062, .865, .030), (.0, .840, .062), (.060, .800, .036), (.066, .74, .0)], [.012, .014, .013, .008], d, 4, 8)
    k.lathe([(.030, 1.205), (.052, 1.225), (.046, 1.240), (.020, 1.250), (.012, 1.30)], d, 16); t = np.linspace(0, 2 * np.pi, 41)
    for mat, inside in (('cl#8f382c', 0), ('cl#c98a74', 1)): P = np.array([[(r * math.cos(a), y, -r * math.sin(a)) for a in t] for r, y in ((.146, 1.250), (.104, 1.353), (.062, 1.455))]); k.net(P[::-1] * (.985, 1, .985) if inside else P, mat)
    [k.lathe([(r, y), (r + .0015, y + .003), (r, y + .006)], 'cl#742a22', 40) for r, y in ((.1465, 1.247), (.0622, 1.450))]; stem(k, [(.02, 1.24, .02), (.055, 1.10, .055), (.070, .90, .060), (.085, .70, .062), (.10, .52, .060)], .0022, 'pl#1c1c1e', 5, 5); k.solid((-.12, 0, -.12), (.12, 1.4, .12))
def corner(k):
    """the south-west corner: the metal computer desk with telephone, box fan and small things, papers and boxed games below, the lamp, the violin, the string of silk flowers (001, 009, 012, 014, 015)"""
    g = 'pl#bcc1be'; x0, x1, z0, z1 = .02, .40, 3.66, 4.30; Y = .738
    k.box(x0, Y - .020, z0, x1, Y, z1, 'gl#2b3431', r=.006, lm=40); k.box(x0 - .002, Y - .017, z0 - .003, x1 + .003, Y - .004, z1 + .003, 'pl#141516', r=.005, lm=0)
    for z in (z0 + .03, z1 - .045): k.box(x0 + .03, .02, z, x0 + .075, Y - .02, z + .014, g, lm=20); k.box(x1 - .10, .02, z, x1 - .055, Y - .02, z + .014, g, lm=20); k.box(x0 + .01, 0, z - .012, x1 - .02, .022, z + .026, g, r=.004, lm=0)
    a, b = z0 + .046, z1 - .046; [k.box(x0 + .02, y, a, x1 - .03, y + .010, b, g, lm=30) for y in (.450, .155)]; [k.box(x1 - .036, .460, a, x1 - .030, .500, b, g, lm=0), k.box(x0 + .02, .460, a, x0 + .026, .54, b, g, lm=0)]
    with k.at(.20, .461, 3.86): papers(k, .30, .26, .105, 9, 4, ('d8d2c0', 'c9bfa4', 'e6e2d6', '9a8a6a', 'efe9da', 'b8a67a', 'c8322c'))
    with k.at(.20, .461, 4.10, ry=8): papers(k, .27, .20, .070, 7, 14, ('b9a88a', '7a6a52', 'd6cfbc', 'a88a5a', 'efe9dc'))
    # the boxed games: a chess board, a blue case, a jigsaw; a black crate with a green pig on it
    with k.at(.205, .165, 3.84):
        k.box(-.16, 0, -.13, .16, .055, .13, 'pl#17181a', r=.004, lm=0); k.box(-.165, .056, -.125, .165, .104, .125, 'pa#d8b23a', r=.002, lm=0); k.box(.1652, .064, -.10, .1656, .096, .02, 'pa#2f4a8a', lm=0); k.box(.1652, .070, .035, .1656, .090, .11, 'pa#efe9da', lm=0); k.box(-.17, .105, -.13, .17, .150, .13, 'pl#1c2550', r=.003, lm=0); k.box(.1702, .124, -.12, .1706, .131, .12, 'pa#d8dce4', lm=0)
        k.box(-.16, .151, -.125, .16, .190, .125, 'h3rim#e8c08a', r=.002, lm=0); [k.box(-.13 + i * .0325, .1902, -.10 + n * .025, -.0975 + i * .0325, .1905, -.075 + n * .025, 'pa#22201e', lm=0) for i in range(8) for n in range(8) if (i + n) % 2]
    with k.at(.21, .165, 4.11): k.box(-.15, 0, -.115, .15, .15, .115, 'pl#1d1f21', r=.006, lm=0); [k.box(.1502, .02 + i * .030, -.10, .1515, .034 + i * .030, .10, 'pl#33373a', lm=0) for i in range(4)]
    with k.at(.24, .315, 4.10, ry=70): p_ = 'gl#5ab83a'; ballx(k, 0, .040, 0, .046, .038, .038, p_, 14, 9); ballx(k, 0, .042, .036, .016, .013, .012, 'gl#e8862a', 9, 6); [ballx(k, s_ * .022, .078, .010, .010, .014, .006, p_, 7, 5) for s_ in (-1, 1)]; [k.ball(s_ * .017, .058, .031, .006, 'gl#f2f2ea', 7, 5) for s_ in (-1, 1)]; [k.ball(s_ * .018, .059, .0355, .0032, 'gl#141416', 5, 4) for s_ in (-1, 1)]; [ballx(k, s_ * .024, .006, .012, .011, .008, .012, p_, 6, 4) for s_ in (-1, 1)]
    with k.at(.205, Y, 3.985, ry=112): boxfan(k)
    with k.at(.235, Y, 4.215, ry=74, s=.86): telephone(k)
    with k.at(.330, Y, 3.835): k.lathe([(.027, 0), (.0275, .003), (.0275, .072), (.0255, .077), (1e-4, .076)], 'gl#b51f1c', 18); k.lathe([(.0278, .020), (.0278, .052)], 'gl#d8b04a', 18)
    with k.at(.335, Y, 3.770): k.lathe([(.022, 0), (.026, .004), (.026, .060), (.020, .068)], 'cup', 16); k.lathe([(.0215, .066), (.0215, .080), (1e-4, .081)], 'pl#dfe2e0', 16, sharp=(1,))
    with k.at(.120, Y, 3.755, ry=6): k.box(-.085, 0, -.075, .085, .055, .075, 'pa#e6e8ea', r=.002, lm=0); k.box(.0852, .012, -.02, .0856, .042, .012, 'pa#c02a26', lm=0); k.box(-.095, .056, -.080, .095, .082, .082, 'cl#1c2a55', r=.002, lm=0, mats={'X': 'pa#e4e2d8'}); k.box(-.088, .083, -.076, .092, .103, .078, 'cl#24355f', r=.002, lm=0, mats={'X': 'pa#e8e6dc'})
    with k.at(.115, Y + .104, 3.745): k.lathe([(.046, 0), (.052, .006), (.054, .030), (.056, .034), (.054, .037)], 'pl#3fae8a', 20); k.lathe([(.054, .036), (.046, .060), (.026, .074), (1e-4, .078)], 'h3soft#a8e0cc', 20)
    k.solid((0, 0, z0), (.41, 1.2, z1))
    with k.at(.165, 0, 4.475): lampfigure(k)
    with k.at(.165, 1.80, D - .012, ry=180): violin(k)
    with k.at(.165, 2.34, D - .03): beam(k, (-.09, 0, 0), (0, .16, 0), .02, .014, 'h3rim'); beam(k, (.09, 0, 0), (0, .16, 0), .02, .014, 'h3rim'); beam(k, (-.09, 0, 0), (.09, 0, 0), .05, .014, 'h3rim')
    g = R(12)
    for s in range(30):                                             # silk leaves and small purple flowers hanging down in strings, thicker above
        x0_, z0_ = .165 + g.uniform(-.080, .080), D - .035 - g.uniform(0, .065); L = g.uniform(.20, .56); n = int(L / .019); dx, dz = g.normal(0, .03), -abs(g.normal(0, .02))
        for j in range(n): t = j / n; c = ('7a68a8', '9a8ac0', '6a5a98')[int(g.integers(3))] if g.random() < .34 else ('4f8a4a', '3f7a3f', '5f9a56', '356a3a')[int(g.integers(4))]; x, y, z = x0_ + dx * t + g.normal(0, .007), 2.37 - L * t, z0_ + dz * t + g.normal(0, .007); r_ = g.uniform(.007, .013); a = g.uniform(0, 6.28); k.add([[x + r_ * math.cos(a), y, z - r_ * math.sin(a)], [x, y + r_ * .8, z - .003], [x - r_ * math.cos(a), y, z + r_ * math.sin(a)], [x, y - r_ * 1.1, z - .002]], [[0, .2, -1.]] * 4, [[0, 0]] * 4, [[0, 1, 2], [0, 2, 3]], 'mt2#' + c, lm=0)
def violin(k):
    """a violin hung by its scroll: waist, f-holes, bridge, black fingerboard, four strings (009, 012, 014)"""
    v = 'gl#6f2a10'; t = np.linspace(0, 2 * np.pi, 61)[:-1]; o = []
    for a in t: y = .1775 * math.sin(a); up = y > 0; b = .083 if up else .104; x = b * abs(math.cos(a)) ** .62 * math.copysign(1, math.cos(a)); x *= 1 - .34 * math.exp(-((y - .012) / .036) ** 2); o.append((x, y))
    with k.at(0, -.10, 0): field(k, o, [(0, .0), (.0, .030), (.004, .034), (.018, .040), (.040, .043)], v)
    with k.at(0, -.10, 0):
        for s in (-1, 1): k.tube([(s * (.036 + .010 * math.sin(q * 1.6)), -.012 + .030 * q, .0432) for q in np.linspace(-1, 1, 9)], .0016, 'mt#120806', n=4); [k.ball(s * (.036 + .010 * math.sin(e * 1.6) - .003 * e), -.012 + .030 * e, .0428, .0034, 'mt#120806', 6, 4) for e in (-1, 1)]
        k.box(-.021, -.020, .042, .021, -.016, .070, 'gl#c89a5a', r=.001, lm=0); k.add([[-.011, -.155, .046], [.011, -.155, .046], [.020, -.052, .054], [-.020, -.052, .054]], [[0, 0, 1]] * 4, [[0, 0]] * 4, [[0, 1, 2], [0, 2, 3]], 'gl#14100e', lm=0); k.box(-.0125, .020, .048, .0125, .292, .056, 'gl#14100e', r=.003, lm=0); k.box(-.012, .17, .030, .012, .300, .050, v, r=.005, lm=0); [k.cyl((x, -.055, .056), (x * .8, .300, .0585), .0006, 'steel', n=3) for x in (-.0082, -.0027, .0027, .0082)]
        k.box(-.0115, .300, .030, .0115, .358, .052, v, r=.004, lm=0); k.cyl((-.013, .372, .036), (.013, .372, .036), .0155, v, n=14); [k.cyl((s * .010, .316 + i * .022, .042), (s * .036, .316 + i * .022, .042), .0034, 'gl#14100e', n=7) for i in range(2) for s in (-1, 1)]
def buddha(k):
    """a gilt laughing Buddha lying at his ease: his head up at one end, a hand on a pot of gold, a fan held up in the other, belly bare, a string of beads (001, 003, 004)"""
    au = 'h3gilt'; dk = 'h3gilt#a08a50'; k.box(-.125, 0, -.048, .140, .010, .048, au, r=.005, lm=0); g = R(4); [ballx(k, x, .010, .040 + g.uniform(-.004, .004), .020, .009, .012, au, 8, 5) for x in np.linspace(-.105, .125, 8)]
    ballx(k, .000, .052, .000, .066, .044, .044, au, 20, 12); ballx(k, .012, .054, .022, .044, .036, .032, au, 18, 11); ballx(k, .014, .054, .0535, .0050, .0055, .0025, dk, 7, 4)                   # chest and belly
    ballx(k, .088, .036, .000, .056, .030, .042, au, 18, 10); ballx(k, .058, .066, .006, .030, .030, .032, au, 14, 9); ballx(k, .132, .018, .018, .018, .012, .014, au, 10, 6); [stem(k, [(.030 + i * .018, .080 - i * .010, .018), (.052 + i * .020, .052 - i * .007, .044), (.076 + i * .016, .018, .046)], [.003, .0042, .003], dk, 3, 5) for i in range(4)]
    with k.at(-.100, 0, .012): k.lathe([(.024, .006), (.034, .018), (.036, .034), (.029, .048), (.033, .054), (.018, .062), (1e-4, .066)], au, 18); [stem(k, [(x, .060, .016), (x * 1.1, .078, .026), (x * 1.15, .064, .034)], [.0052, .0054, .0044], au, 3, 6) for x in (-.015, -.005, .005, .015)]
    stem(k, [(-.052, .086, .010), (-.082, .084, .018), (-.100, .074, .022)], [.017, .014, .010], au, 4, 9)
    ballx(k, -.048, .122, .004, .030, .031, .029, au, 18, 12); ballx(k, -.048, .110, .022, .021, .014, .014, au, 12, 8); [ballx(k, -.048 + s_ * .0300, .116, .002, .0060, .018, .008, au, 8, 6) for s_ in (-1, 1)]; ballx(k, -.048, .119, .0335, .0055, .0055, .0045, au, 7, 5); k.tube([(-.048 + .0145 * math.sin(t), .1085 - .0065 * math.cos(t), .0355 - .003 * abs(math.sin(t))) for t in np.linspace(-1.15, 1.15, 9)], .0017, dk, n=4); [k.tube([(-.048 + s_ * .012 + .0060 * math.cos(t), .1275 + .0030 * math.sin(t), .0315) for t in np.linspace(.2, 2.94, 6)], .0013, dk, n=4) for s_ in (-1, 1)]
    [k.ball(-.046 + .034 * math.cos(t), .093 - .017 * abs(math.sin(t)), .020 + .024 * math.sin(t), .0052, au, 7, 5) for t in np.linspace(.15, 2.99, 11)]                                                        # the beads
    stem(k, [(-.012, .092, .006), (.016, .086, .024), (.026, .092, .034)], [.016, .013, .009], au, 4, 9); a = np.linspace(.55, 2.35, 17); C = np.array([.026, .092, .036]); P = np.array([[(C[0] + q * math.cos(t), C[1] + q * math.sin(t), C[2] + .0022 * math.cos(t * 28)) for t in a[::-1]] for q in (.008, .040, .066)]); k.net(P, au, two=True, thick=.002, lm=0)
def cassette(k, w, h, c='17181b'):
    """an old radio with a cassette drawer and two loudspeakers (001, 002, 004)"""
    k.box(-w / 2, 0, -.10, w / 2, h, .0, 'gl#' + c, r=.006, lm=0); r = h * .33
    for s in (-1, 1):
        x = s * w * .34; k.net(np.array([[(x + q * math.cos(a), h * .40 + q * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, 25)] for q, z in ((r, .0004), (r * .97, .006), (r * .86, .006), (r * .82, .001))]), 'pl#33363b', lm=0); t = np.linspace(0, -2 * np.pi, 25); P = np.r_[[[x, h * .40, .0012]], [(x + r * .83 * math.cos(a), h * .40 + r * .83 * math.sin(a), .0012) for a in t]]; k.add(P, np.tile([0, 0, 1], (26, 1)), P[:, :2], [[0, 2 + i, 1 + i] for i in range(24)], 'h3dots#3f4247', lm=0)
    k.box(-w * .145, h * .10, 0, w * .145, h * .56, .004, 'pl#26282c', r=.002, lm=0); k.box(-w * .105, h * .20, .004, w * .105, h * .46, .005, 'gl#5a6066', lm=0); k.box(-w * .46, h * .80, 0, w * .46, h * .92, .002, 'gl#8d9a96', lm=0); [k.box(-w * .13 + i * w * .046, h * .63, 0, -w * .10 + i * w * .046, h * .72, .006, 'pl#9a9ea2', r=.001, lm=0) for i in range(6)]; [k.cyl((x, h * .68, 0), (x, h * .68, .010), .009, 'pl#8a8e92', n=12) for x in (-w * .36, w * .36)]; [k.box(s * w * .40 - .006, h, -.055, s * w * .40 + .006, h + .012, -.040, 'pl#24262a', lm=0) for s in (-1, 1)]; k.box(-w * .40, h + .010, -.053, w * .40, h + .018, -.042, 'pl#24262a', r=.003, lm=0)
def southside(k):
    """the partition: the brown frame open to the room behind, half window, half shelves; the bed along it (001-004)"""
    f = 'h3frame'; x0, y0, x1, y1 = WIN; za, zb = D - .015, P1 + .015; t = .045
    for a, b in ((x0 - .01, x0 + t), (x1 - t, x1 + .01)): k.box(a, y0, za, b, y1, zb, f, r=.004, grain='y')
    for a, b in ((y0 - .01, y0 + t * .8), (y1 - t, y1 + .01)): k.box(x0 - .01, a, za, x1 + .01, b, zb, f, r=.004, grain='x')
    xm = .785; k.box(xm, y0, za + .004, xm + .028, 1.74, zb - .004, f, r=.003, grain='y')
    for a, b, y in ((x0 + t, x1 - t, 1.74), (xm + .028, x1 - t, 1.39), (xm + .028, x1 - t, 1.07), (x0 + t, xm, 1.07)): k.box(a, y - .022, za + .004, b, y, zb - .004, f, r=.003, grain='x', lm=40)
    k.box(1.17, 1.74, za + .01, 1.19, y1 - t, zb - .01, f, r=.003, grain='y', lm=0); z = (za + zb) / 2; k.solid((x0, y0, za), (x1, y1, zb))
    # seen from the living room its left is the east: the Buddha, two old radios, books and boxes, trinkets above
    with k.at(1.31, 1.39, z - .004, ry=180): buddha(k)
    bk = 'pl#15161a'; y = 1.07
    with k.at(1.165, y, zb - .012): cassette(k, .275, .225, '1a1b1f')                                 # (its front to the room behind)
    for x, w_, h_ in ((1.385, .150, .235), (.940, .160, .235)): k.box(x - w_ / 2, y, za + .018, x + w_ / 2, y + h_, zb - .014, bk, r=.003, lm=0); k.box(x - w_ * .30, y + .05, za + .0165, x + w_ * .30, y + h_ - .05, za + .0180, 'pl#202126', lm=0); k.box(x - .020, y + .085, za + .014, x + .020, y + .110, za + .0165, 'pl#0c0c0e', lm=0)
    k.box(1.035, y + .012, za + .0165, 1.295, y + .213, za + .030, bk, lm=0); [k.box(1.055 + i * .030, y + .150, za + .015, 1.075 + i * .030, y + .195, za + .0165, 'pl#26282d', lm=0) for i in range(8)]; k.box(1.115, y + .070, za + .013, 1.215, y + .105, za + .0165, 'pl#2b2d33', lm=0); [k.box(1.121 + i * .023, y + .076, za + .0115, 1.137 + i * .023, y + .099, za + .013, 'gl#' + c, lm=0) for i, c in enumerate(('b02a24', '17181b', 'b02a24', '17181b'))]
    [stem(k, P, .0016, 'pl#' + c, 5, 4) for c, P in (('a82a26', [(1.130, y + .088, za + .010), (1.10, y + .055, za - .004), (1.02, y + .040, za + .002), (.945, y + .095, za + .012)]), ('a82a26', [(1.176, y + .088, za + .010), (1.23, y + .045, za - .006), (1.31, y + .060, za + .002), (1.383, y + .097, za + .012)]), ('1a1b1e', [(1.153, y + .088, za + .010), (1.11, y + .035, za - .006), (1.01, y + .055, za + .002), (.940, y + .097, za + .012)]), ('a82a26', [(1.199, y + .088, za + .010), (1.18, y + .020, za - .008), (1.25, y + .010, za - .004), (1.34, y + .040, za + .004), (1.388, y + .095, za + .012)]))]
    with k.at(1.30, y0 + .036, za + .060, ry=180): papers(k, .21, .115, .135, 7, 14, ('c8b23a', '2f4a8a', 'a83a30', 'e6e0d0', '7ab0c8', '3a6a4a', 'd8a24a'))
    with k.at(1.03, y0 + .036, za + .062): box(k, .17, .075, .09, 'c8983a'); box(k, .15, .055, .085, '6fb4ba', y=.0755); box(k, .11, .030, .07, 'd8d4c8', y=.131)
    U_ = 1.74; T = lambda x, h=U_: k.at(x, h, z, ry=180)
    with T(1.475): k.lathe([(.026, 0), (.028, .004), (.024, .040), (.018, .044)], 'gl#d8782a', 14)
    with T(1.395):                                                                       # a small roundabout, red and green
        k.lathe([(.034, 0), (.036, .006), (.030, .014), (.006, .016), (.006, .080)], 'gl#c22a24', 16); k.lathe([(.040, .078), (.030, .094), (.010, .104), (1e-4, .122)], 'gl#c22a24', 16); k.disc(.040, .078, 'gl#8a1c18', 16, up=False); [k.ball(.028 * math.cos(a), .040, .028 * math.sin(a), .010, 'gl#' + c, 8, 6) for a, c in ((.3, '2f8a4a'), (2.4, 'e8c23a'), (4.5, '2f8a4a'))]
    for x, c, s in ((1.325, 'd8cfc0', 1.), (1.285, '6a5a48', .8), (1.240, 'c8a878', .9)):                                 # china cats
        with T(x), k.at(s=s): ballx(k, 0, .022, 0, .014, .022, .016, 'gl#' + c, 10, 7); k.ball(0, .052, .004, .0125, 'gl#' + c, 10, 7); [ballx(k, q * .008, .063, .003, .0035, .006, .003, 'gl#' + c, 6, 4) for q in (-1, 1)]
    with T(1.115): k.lathe([(.022, 0), (.026, .02), (.020, .05), (.012, .066), (.014, .072)], 'gl#4a8a7a', 14)
    with T(1.055): ballx(k, 0, .030, 0, .020, .030, .017, 'gl#8a6a50', 11, 8); k.ball(0, .068, .003, .013, 'gl#c8a888', 9, 6)
    with T(.965): k.box(-.045, 0, -.025, .045, .052, .025, 'gl#1c1d21', r=.004, lm=0); k.cyl((0, .026, .025), (0, .026, .045), .017, 'gl#2c2e33', n=16); k.cyl((0, .026, .045), (0, .026, .046), .012, 'gl#0c0d10', n=14); k.box(-.030, .052, -.010, -.010, .058, .010, 'pl#8a8e92', lm=0)
    with T(.860): k.box(-.050, 0, -.030, .050, .055, .030, 'gl#8a5a30', r=.003, lm=0); [k.box(-.042 + i * .028, .010, .030, -.018 + i * .028, .045, .032, 'gl#b87a42', r=.001, lm=0) for i in range(3)]
    with T(.690): k.lathe([(.020, 0), (.030, .022), (.026, .048), (.016, .056), (.019, .062)], 'gl#2a4a7a', 14)
    with T(.520): k.box(-.036, 0, -.022, .036, .085, .022, 'gl#a8743a', r=.003, lm=0); k.box(-.028, .012, .022, .028, .072, .0235, 'pa#e8dcc0', lm=0)
    with T(.610, 1.07): k.lathe([(.026, 0), (.030, .018), (.022, .040), (.024, .046), (.010, .052), (1e-4, .056)], 'gl#c85a7a', 14)
    # the board of the switch, its duct up the wall; the other tube over the frame
    with k.at(1.80, 1.48, D, ry=180): k.box(-.055, -.07, 0, .055, .07, .013, 'pl#ebe9e0', r=.002); [k.box(x - .012, .010, .013, x + .012, .050, .018, 'pl#f6f5ee', r=.002, lm=0) for x in (-.018, .018)]; k.cyl((0, -.028, .013), (0, -.028, .0155), .024, 'pl#f1f0e8', n=20); [k.cyl((s * .009, -.028, .0155), (s * .009, -.028, .0158), .0035, 'dark', n=8) for s in (-1, 1)]; k.box(-.009, .07, 0, .009, H - 1.48, .010, 'pl#e6e7e0', lm=0)
    with k.at(1.42, 2.50, D, ry=180): tubelamp(k, 1.24, 0, 'tubeb')
    # the bed: low, on turned feet, a rail of yellow wood along its back, the bamboo mat
    a, b, z0, z1 = .42, 2.36, 3.05, D - .03; w = 'h3door'; y = .40
    for x in (a + .06, b - .06):
        for q in (z0 + .06, z1 - .08):
            with k.at(x, 0, q): k.box(-.045, 0, -.045, .045, .06, .045, w, r=.006); k.lathe([(.034, .06), (.045, .075), (.034, .09), (.05, .14), (.052, .17), (.034, .23), (.03, .25), (.045, .27), (.045, .342)], w, 18)
    w2 = 'h3rim#d8b894'; k.box(a, .338, z0, b, y + .002, z0 + .042, w2, r=.006, grain='x', lm=40); k.box(a, .338, z0 + .042, a + .042, y + .002, z1, w2, r=.006, grain='z', lm=40); k.box(b - .042, .338, z0 + .042, b, y + .002, z1, w2, r=.006, grain='z', lm=40); [k.box(x_, .345, z0 + .04, x_ + .035, y - .02, z1, 'pine', lm=0) for x_ in (a + .6, a + 1.25)]; k.box(a + .03, .33, z0 + .03, b - .03, y - .02, z1, 'pine', lm=8)
    k.box(a + .043, y - .02, z0 + .043, b - .043, y, z1 - .02, 'h3mat', r=.003, lm=60); p = 'pine#c9964e'; [k.box(x - .03, y - .03, z1 - .045, x + .03, .80, z1, p, r=.005, grain='y') for x in (a + .03, a + .66, a + 1.30, b - .03)]; k.box(a, .775, z1 - .05, b, .835, z1 + .004, p, r=.012, grain='x'); k.box(a, y + .02, z1 - .04, b, y + .075, z1 - .006, p, r=.004, grain='x'); k.box(a + .02, y + .07, z1 - .03, b - .02, .78, z1 - .014, 'pl#e4e4da', lm=24)
    with k.at(.72, y + .001, 4.38, ry=4): pillow(k, .50, .32, .15, 'h3redfl', 16)
    with k.at(2.02, y, 4.33, ry=182): folded(k, .50, .36, .15, 'cl#4d5230', 3, 31)
    with k.at(1.64, y, 4.33, ry=176): folded(k, .22, .30, .045, 'cl#93b48e', 2, 33)
    k.solid((a, 0, z0), (b, .6, D))
def matroll(k, r, L, mat='h3sedge', turns=2.6, flat_=.62):
    """a mat rolled up, lying along x: its end shows the coil"""
    t = np.linspace(0, turns * 2 * np.pi, 58); rad = r * (.42 + .58 * t / t[-1]); X = np.linspace(0, L, 7); P = np.array([[(x, r * flat_ + q * flat_ * math.sin(a), q * math.cos(a)) for q, a in zip(rad, t)] for x in X]); k.net(P, mat, two=True, thick=.004, lm=0)
def eastside(k):
    # behind the open leaf a narrow black stand; on it a folded mat of split bamboo in its clear wrapping, a pack of tissues, a black shoulder bag; on the mat a helmet and an officer's cap; before it a red bag with stars on a hook (031, 043, 045, 059)
    b = 'gl#17161a'; k.box(3.300, .672, .235, W - .012, .700, 1.085, b, r=.003, lm=30); [k.box(x, 0, z, x + .028, .672, z + .028, b, lm=0) for x in (3.307, W - .046) for z in (.242, 1.050)]; [k.box(3.315, y, .25, W - .02, y + .018, 1.07, b, lm=0) for y in (.12, .60)]; k.solid((3.300, 0, .235), (W, .72, 1.09)); t = .701
    with k.at(3.405, t, .485, rz=-1.2): sweep(k, [(0, y, 0) for y in (.004, .3, .6, .930)], rr(.180, .390, .050, 4), 'h3mat', (1, 0, 0)); S = np.array(rr(.196, .406, .055, 6)); S = np.r_[S, S[:1]]; ys = np.linspace(.0, .950, 22); P = np.array([[(q[0], y, -q[1]) for q in S] for y in ys]); P = P + film(P, 5, .015, (14, 70), 9)[..., None] * nrm(P * [1, 0, 1]); P[:, -1] = P[:, 0]; k.net(P, 'h3wrap')
    with k.at(3.360, t, .752, ry=14): lump(k, .13, .075, .032, 'gl#b8d0e6', 9, 14, .5); k.box(-.045, .026, -.018, .045, .034, .018, 'gl#eef2f4', r=.004, lm=0)
    with k.at(3.445, t - .004, .985, ry=-80, rx=-7):
        o = stadium(-.185, 0, .185, .225, .045); field(k, o, [(0, -.050), (0, .030), (.007, .046), (.024, .054)], 'cl#1c1d21'); field(k, stadium(-.190, .085, .190, .240, .055), [(0, .046), (.004, .062), (.018, .066)], 'cl#222328'); k.box(-.030, .088, .064, .030, .114, .070, 'pl#26272b', r=.004, lm=0); k.box(-.186, .232, -.045, .186, .248, .040, 'cl#1c1d21', r=.007, lm=0); stem(k, [(-.150, .235, .0), (-.09, .272, .030), (.0, .282, .05), (.09, .272, .030), (.150, .235, .0)], .009, 'cl#17181b', 5, 7)
    with k.at(W - .012, 0, .800, ry=-90):                                                          # on a nail a sheaf of old calendars, a crumpled white bag, the red bag, its long straps hanging in loops
        k.cyl((0, 1.70, 0), (0, 1.715, .075), .0035, 'steel', n=6); [k.box(-.165 + i * .004, 1.035 - i * .004, i * .008, .165 - i * .003, 1.700, i * .008 + .006, 'pa#' + c, lm=0) for i, c in enumerate(('dfe6ec', '7fa6cc', 'e6ebee', 'd4dfe8'))]; k.box(-.153, 1.045, .0302, .153, 1.30, .0306, 'pa#4f8fc4', lm=0); [k.box(-.13, 1.33 + i * .022, .0302, -.13 + w_, 1.340 + i * .022, .0306, 'pa#8fb4d4', lm=0) for i, w_ in enumerate((.20, .26, .14, .23))]
        with k.at(-.02, 1.655, .072): ballx(k, 0, .015, 0, .040, .052, .036, 'h3film#e6ebea', 9, 7); stem(k, [(0, .05, 0), (.012, .070, .0), (.020, .058, .004)], .006, 'h3film#e6ebea', 3, 6)
        u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 23), np.linspace(0, 1, 13)); q = np.interp(v, (0, .08, .30, .55, .80, .93, 1), (.03, .55, .97, 1., .62, .34, .26)); P = np.stack([.125 * q * np.cos(u) * (1 + .08 * np.sin(v * 9)), 1.300 + .325 * v + .012 * np.sin(u * 2 + 1), .082 - .055 * q * np.sin(u)], 2); P = P + film(P, 6, .020, (14, 46), 7)[..., None] * np.stack([np.cos(u), 0 * u, -np.sin(u)], 2); P[:, -1] = P[:, 0]; k.net(P, 'h3stars')
        for x, y0, a, e in ((-.045, .945, -.020, .030), (.050, 1.030, .020, .018)):
            q = np.linspace(0, 1, 11); L = np.concatenate([np.stack([x + a * q, 1.335 + (y0 - 1.335) * q, .085 + .010 * np.sin(q * 5)], 1), np.stack([x + a + e * np.sin(q * 3.1) + .004, y0 - .018 * np.sin(q * 3.14) + (1.20 - y0) * np.clip(q - .5, 0, 1) * 1.2, .083 - .012 * q], 1)[1:]]); k.net(np.stack([L + [-.017, 0, 0], L + [0, 0, .004], L + [.017, 0, 0]], 1)[::-1], 'h3stars', two=True)
    with k.at(3.465, 1.700, .500, ry=-20, rx=26, rz=-14):                                           # a half-shell helmet, pink above, black below
        k.lathe([(.119, -.030), (.123, .0), (.121, .032)], 'gl#1c1b1e', 26); k.lathe([(.1215, .030), (.1165, .062), (.098, .092), (.066, .113), (.030, .122), (1e-4, .124)], 'gl#c06a78', 26); k.disc(.117, -.024, 'cl#17181b', 26, up=False)
        [k.box(x - .005, .066, .098, x + .005, .092, .118, 'gl#2a2226', r=.002, lm=0) for x in (-.050, .050)]; stem(k, [(-.11, -.02, .02), (-.08, -.085, .05), (.0, -.115, .06), (.08, -.085, .05), (.11, -.02, .02)], .006, 'cl#1a1a1d', 4, 6)
    with k.at(3.392, 1.735, .425, ry=-14, rx=20, rz=38): cap(k)
    # the long bench of the set against the wall: the computer's monitor and a toy roundabout on its seat, and the low table lifted up on it to clear the floor, heaped with things (031, 038, 043, 045, 058)
    with k.at(3.518, 0, 2.075, ry=-86.5): armchair(k, 1.90, 3, .60)                                                     # (it stood a little askew: 4 degrees)
    s = .2905
    with k.at(3.090, s, 1.402, ry=-87): monitor(k)
    for P in ([(3.42, .56, 1.44), (3.34, .60, 1.55), (3.28, .52, 1.60), (3.27, .42, 1.62), (3.31, .37, 1.66), (3.35, .44, 1.72), (3.38, .56, 1.80)], [(3.42, .52, 1.42), (3.33, .58, 1.52), (3.27, .55, 1.58), (3.25, .44, 1.61), (3.27, .33, 1.66), (3.30, .30, 1.78)], [(3.43, .48, 1.42), (3.36, .36, 1.54), (3.28, .30, 1.66), (3.22, .295, 1.74)]): stem(k, P, .0036, 'pl#d9d8d0', 5, 5)
    with k.at(3.415, s, 1.760, ry=-90, rx=-5): k.box(-.085, 0, -.05, .085, .335, .05, 'me#8f9296', r=.003, lm=24); [k.box(-.070, .20 + i * .040, .050, .070, .232 + i * .040, .0525, 'pl#c8c6ba', r=.002, lm=0) for i in range(3)]
    with k.at(3.020, s, 1.866, ry=10, s=.86): carousel(k)
    with k.at(2.998, s + .007, 1.505, ry=28): k.box(-.030, -.006, -.009, .030, .006, .009, 'h3jelly#1f9a4a', r=.004, lm=0); k.box(.030, -.006, -.008, .046, .007, .008, 'h3silver', r=.002, lm=0); k.box(.036, .004, -.005, .046, .010, .005, 'gl#c02a22', lm=0)
    with k.at(3.245, s, 2.170, ry=-87): top = teatable(k, .98, .47)
    y = s + top
    # on the table: a blown-up toy let down a little, ribbed pink rubber with white flowers, black legs and a red end, a black crumpled bag, a pink one, sheets of white paper
    with k.at(3.225, y, 1.840, ry=-70):
        u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 41), np.linspace(0, 2 * np.pi, 13)); r_ = .046 * (1 + .10 * np.sin(u * 3 + .7) + .045 * np.sin(u * 20)); P = np.stack([(.105 + r_ * np.cos(v)) * np.cos(u), .046 + r_ * np.sin(v) * (.92 + .1 * np.sin(u * 2)), -(.105 + r_ * np.cos(v)) * np.sin(u) * .80], 2); P[..., 1] = np.maximum(P[..., 1], .001); k.net(P, 'h3rubber#ee5a9a'); g = R(3)
        for i in range(8): a = g.uniform(0, 6.28); b_ = g.uniform(.5, 1.9); [ballx(k, (.105 + .047 * math.cos(b_)) * math.cos(a) + .008 * math.cos(q), .046 + .047 * math.sin(b_), -(.105 + .047 * math.cos(b_)) * math.sin(a) * .8 + .008 * math.sin(q), .006, .0035, .006, 'gl#f4e6ec', 5, 3) for q in np.linspace(0, 6.283, 6)[:-1]]
        with k.at(-.02, .080, -.03): ballx(k, 0, .036, 0, .052, .046, .048, 'h3rubber#c81e26', 14, 9)
        ballx(k, .070, .102, .012, .030, .040, .030, 'h3rubber#ece8ea', 12, 8, lean=20); stem(k, [(.055, .055, .055), (.105, .050, .085), (.165, .040, .080), (.205, .034, .045)], [.024, .023, .024, .018], 'gl#111215', 4, 10); stem(k, [(-.12, .10, .02), (-.18, .10, .04), (-.225, .07, .03), (-.24, .03, .0)], [.012, .011, .011, .010], 'gl#111215', 4, 8)
    with k.at(3.29, y, 2.095): sack(k, .17, .16, .135, 'h3bag#141518', 12, 28, 13, ears=False, crumple=.030)
    with k.at(3.225, y, 2.315): sack(k, .24, .21, .125, 'h3film#c04a72', 41, 32, 15, crumple=.036)
    for i, (x, z, ry, h) in enumerate(((3.255, 2.505, 10, .0040), (3.235, 2.520, -7, .0022))):
        with k.at(x, y + .0005 + i * .0042, z, ry=ry): k.box(-.105, 0, -.1485, .105, h, .1485, 'pa#e9ecee', lm=30)
    with k.at(3.262, y + .0085, 2.512, ry=17): u, v = np.meshgrid(np.linspace(-.5, .5, 11), np.linspace(-.5, .5, 13)); k.net(np.stack([u * .21, .11 * np.clip(-u * .9 + v * .55 - .22, 0, 1) ** 1.6, -v * .297], 2), 'pa2#eef1f3', two=True, lm=40)
    # under the table, on the seat: boards and frames in a pile, on them bags; schoolbooks behind; a sedge mat standing against the back
    for i, (z0_, z1_, x0_, h, c) in enumerate(((2.06, 2.80, 3.025, .016, 'h3set#c89a8a'), (2.08, 2.82, 3.045, .020, 'pl#1c1d20'), (2.05, 2.78, 3.030, .018, 'pine#e2c27a'), (2.10, 2.83, 3.050, .026, 'h3door'), (2.12, 2.76, 3.035, .010, 'h3sedge'))): yy = s + sum((.016, .020, .018, .026, .010)[:i]) + i * .001; k.box(x0_, yy, z0_, 3.39, yy + h, z1_, c, r=.002, grain='z', lm=20)
    yy = s + .096
    with k.at(3.155, yy, 2.36, ry=12): sack(k, .26, .34, .125, 'h3film#4a93d0', 42, 34, 16, crumple=.040)
    with k.at(3.125, yy + .070, 2.52, ry=80): sack(k, .15, .17, .085, 'h3bag#c8202a', 45, 28, 13, crumple=.024)
    with k.at(3.020, s - .02, 2.090, ry=15, rx=6): sack(k, .15, .24, .165, 'h3film#c06a94', 44, 32, 16, ears=False, crumple=.040)
    with k.at(3.215, s, 1.905, ry=84): papers(k, .19, .24, .075, 7, 43, ('d8d2c0', 'e6e2d6', '3f6a4a', 'c8923a', 'efe9da', '8a3a32'))
    with k.at(W - .092, s, 2.40, ry=-90, rx=-9): u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 7)); k.net(np.stack([-.30 + .60 * u, .32 * v, .012 + .02 * np.sin(u * 5)], 2), 'h3sedge', two=True)
    # under the seat: a box of white card, a pink one, a mat rolled up
    k.box(3.005, 0, 1.62, 3.30, .125, 1.93, 'pa#e6e6e2', r=.002, lm=30); k.box(3.003, .100, 1.618, 3.302, .128, 1.932, 'pa#eeeeea', r=.002, lm=0); k.box(3.04, 0, 1.97, 3.28, .115, 2.17, 'pa#d8848c', r=.002, lm=30)
    with k.at(3.115, .002, 2.98, ry=90): matroll(k, .075, .80)
    with k.at(2.775, 0, 2.62, ry=78): tissuebox(k)
    # the wall: a city at dusk in dark gold, citations, the guitar's black bag, his guitar (058, 059)
    with k.at(W - .004, 1.900, 3.255, ry=-90, rx=2): framed(k, .50, .42, 'h3paint2', 'dark', mount=.028)
    with k.at(W - .004, 1.560, 3.255, ry=-90): framed(k, .36, .27, 'h3cert', 'gilt', mount=.006)
    with k.at(W - .004, 1.965, 3.830, ry=-90): framed(k, .42, .33, 'h3cert', 'wood', mount=.018)
    with k.at(W - .004, 1.640, 3.850, ry=-90): framed(k, .42, .30, 'h3cert2', 'dark', mount=.022)
    wire(k, [(W - .012, 2.42, 3.27), (W - .016, 2.0, 3.25), (W - .040, 1.7, 3.26), (W - .012, 1.36, 3.24)], 'e6e6e0', .0016)
    with k.at(W - .006, 1.235, 3.630, ry=-90, rz=2.5), k.at(m=np.diag([.90, 1, 1, 1.])): guitarbag(k)
    with k.at(W - .012, 1.46, 4.26, ry=-90), k.at(rz=90), k.at(rx=90), k.tinted(.50, .19, .40): guitar(k)                      # a dark red one, a sheet of music tucked under its strings
    with k.at(W - .122, 1.440, 4.255, ry=-90, rz=-24): u, v = np.meshgrid(np.linspace(-.5, .5, 7), np.linspace(-.5, .5, 9)); k.net(np.stack([u * .21, v * .297 + .10, .010 * np.sin(u * 3 + v * 2) + .012 * np.clip(-v, 0, 1)], 2), 'pa2#e9edf0', two=True)
    with k.at(W - .001, 1.300, 4.575, ry=-90): k.cyl((0, 0, 0), (0, 0, .020), .040, 'pl#e6e6de', n=20); k.cyl((0, 0, .020), (0, 0, .050), .022, 'pl#ecece6', n=14); k.cyl((0, 0, .050), (0, 0, .066), .010, 'pl#17181b', n=8)
    stem(k, [(W - .068, 1.300, 4.575), (W - .105, 1.24, 4.560), (W - .110, 1.02, 4.480), (W - .150, .60, 4.330), (W - .230, .22, 4.180), (W - .300, .025, 4.080)], .0032, 'pl#17181b', 6, 5)
    with k.at(W - .38, 0, 4.02): bigfan(k)
    with k.at(W - .22, 0, 4.42, ry=-90): dispenser(k)
M['h3balloon'] = dict(map='h3balloon', color='#ffffff', tile=[.34, .34], rough=.30); M['h3chips'] = dict(map='h3chips', color='#ffffff', tile=[1, 1], clamp=True, rough=.7, alpha='cut')
M['pa2'] = dict(color='#ffffff', rough=.88, two=True); M['h3stars'] = dict(map='h3stars', color='#ffffff', tile=[.12, .12], rough=.8, two=True); M['h3sprig'] = dict(map='h3sprig', color='#ffffff', tile=[.09, .09], rough=.9)
def guitarbag(k):
    """a soft black guitar bag: a broad side wall between two piped edges, a pocket with its flap, white letters (059)"""
    D0 = .128; o = np.array([(-.150, .030), (-.085, .0), (.085, .0), (.150, .030), (.192, .090), (.205, .180), (.190, .270), (.160, .335), (.152, .385), (.150, .440), (.128, .510), (.088, .570), (.062, .640), (.054, .760), (.052, .980), (.060, 1.030), (.060, 1.130), (.040, 1.165), (-.040, 1.165), (-.060, 1.130), (-.060, 1.030), (-.052, .980), (-.054, .760), (-.062, .640), (-.088, .570), (-.128, .510), (-.150, .440), (-.152, .385), (-.160, .335), (-.190, .270), (-.205, .180), (-.192, .090)]); q = curve(np.r_[o, o[:1]], 3)[:-1]; dp = lambda y: D0 - .045 * min(1, max(0, (y - .45) / .35))
    n = len(q); d = np.roll(q, -1, 0) - np.roll(q, 1, 0); nn = nrm(np.c_[d[:, 1], -d[:, 0]]); rows = [(0, .0, .86), (0, .008, 1.), (.0, .5, 1.02), (0, .955, 1.), (0, 1., .965)]; P = np.array([[(x * s if j else x * s, y if s == 1.02 else y, z * dp(y)) for x, y in np.r_[q, q[:1]]] for j, (_, z, s) in enumerate(rows)]); k.net(P, 'h3bagcloth'); import mapbox_earcut as E
    f = q * [.965, 1]; T = E.triangulate_float64(f.copy(), np.array([n], np.uint32)).reshape(-1, 3).astype(int); a, b, c = f[T[:, 0]], f[T[:, 1]], f[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; k.add(np.c_[f, [dp(y) for y in f[:, 1]]], np.tile([0, 0, 1], (n, 1)), f, T, 'h3bagcloth', f, 40)
    [k.tube([(x * sc, y, z * dp(y)) for x, y in q[::2]], .0052, 'gl#1b1c20', n=6, closed=True) for z, sc in ((.970, .985), (.030, 1.))]; k.tube([(x * .93, y, dp(y) + .001) for x, y in q[::3] if y < .60], .0016, 'pl#6a6d74', n=4)
    pk = [(-.108, .060), (.108, .060), (.120, .090), (.120, .300), (-.120, .300), (-.120, .090)]; z0 = D0; field(k, pk, [(0, z0), (.003, z0 + .034), (.010, z0 + .040)], 'h3bagcloth'); fl = [(-.122, .262), (-.080, .238), (.080, .238), (.122, .262), (.124, .352), (-.124, .352)]; field(k, fl, [(0, z0 + .030), (.002, z0 + .050), (.010, z0 + .058)], 'h3bagflap'); k.box(-.124, .348, z0 - .004, .124, .358, z0 + .048, 'h3bagcloth', r=.004, lm=0); face(k, -.116, .150, .116, .204, z0 + .0405, 'gig', mat='h3print'); k.box(-.045, 1.05, dp(1.05) - .002, .045, 1.09, dp(1.05) + .004, 'cl#17181b', r=.003, lm=0)
M['h3bagflap'] = dict(color='#55585f', nmap='weave_n', tile=[.12, .12], rough=.5, nk=.3); M['h3bagcloth'] = dict(color='#3b3d43', nmap='weave_n', tile=[.12, .12], rough=.62, nk=.35)
def bigfan(k):
    """a pale fan on a broad oval foot, a dark green window in its stem (058)"""
    c = 'pl#dfe3da'; t = np.linspace(0, 2 * np.pi, 37); rows = [(.0, .185, .150), (.012, .190, .155), (.022, .186, .150), (.034, .150, .115), (.052, .070, .055)]; k.net(np.array([[(a * math.cos(q), y, -b * math.sin(q)) for q in t] for y, a, b in rows]), c, lm=0); k.net(np.array([[(a * math.cos(q), y, -b * math.sin(q)) for q in t] for y, a, b in ((.0, .192, .157), (.010, .194, .159), (.013, .190, .155))]), 'gl#23302b', lm=0); [k.box(-.050 + i * .022, .033, .092, -.034 + i * .022, .044, .108, 'pl#33403a', r=.002, lm=0) for i in range(5)]
    k.box(-.034, .045, -.028, .034, .480, .028, c, r=.016, lm=0); field(k, stadium(-.022, .085, .022, .350, .0215), [(0, .027), (.002, .031), (.006, .033)], 'gl#1f3a2c'); k.cyl((0, .390, .027), (0, .390, .031), .011, 'gl#e6e8e2', n=14); k.cyl((0, .47, 0), (0, .80, 0), .0125, 'chrome', n=10, caps=False); k.lathe([(.024, .470), (.026, .485), (.018, .505)], c, 16); k.box(-.034, .775, -.050, .034, .885, .020, c, r=.014, lm=0)
    with k.at(0, .905, .020, ry=-70, rx=4): fanhead(k, .205, 'c8d0ce', 'b9c4bc', 'dfe3da', wires=54, back='dfe3da')
    k.solid((-.17, 0, -.17), (.17, 1.1, .17))
def dispenser(k):
    """the water filter of clear drums on its wire stand, glasses upside down on the shelf below (002, 005, 058)"""
    ch = 'chrome'
    for x in (-.17, .17): stem(k, [(x, .016, .15), (x * .84, .22, .128), (x * 1.08, .44, .142), (x * .95, .62, .14), (x * .95, .70, .14)], .008, ch, 5, 8)
    stem(k, [(0, .016, -.14), (0, .30, -.125), (0, .66, -.14)], .008, ch, 5, 8); [k.ball(x, .018, z, .020, 'pl#141416', 12, 8) for x, z in ((-.17, .15), (.17, .15), (0, -.14))]
    for y, r in ((.24, .165), (.62, .17), (.68, .175)): k.tube([(r * math.cos(a), y, r * .85 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)[:-1]], .005, ch, n=6, closed=True)
    [k.cyl((-.15, .243, z), (.15, .243, z), .0025, ch, n=5) for z in np.linspace(-.10, .10, 5)]; k.box(-.13, .245, -.09, .13, .258, .09, 'pl#eceae2', r=.006)
    for x in (-.08, 0, .08):
        for z in (-.045, .045):
            with k.at(x, .258, z): tumbler(k, .105, .027)
    stem(k, [(-.05, .258, 0), (-.05, .395, 0), (0, .412, 0), (.05, .395, 0), (.05, .258, 0)], .0065, 'pl#e2b8a8', 4, 7)
    c = 'pl#e6eae2'; k.box(-.172, .625, -.135, .172, .835, .130, c, r=.034, lm=0); k.box(-.105, .640, .118, .105, .815, .140, 'pl#eef1ea', r=.010, lm=0); [k.tube([(x + s_ * (.010 - .010 * math.cos(t)), .690 + .010 * math.sin(t), .1415) for t in np.linspace(0, 4.6, 9)], .0018, 'h3brass', n=4) for x in (-.045, -.015, .015, .045) for s_ in (-1, 1)]; k.box(-.045, .650, .1402, .045, .656, .1408, 'gl#b8a070', lm=0)
    k.cyl((0, .775, .130), (0, .775, .168), .013, 'pl#e6e9e6', n=12); stem(k, [(0, .780, .163), (0, .765, .180), (0, .738, .180)], .009, 'pl#e6e9e6', 3, 8); k.box(-.016, .742, .1402, .016, .756, .1412, 'gl#2f6ab8', lm=0); k.box(-.010, .783, .150, .010, .800, .190, 'pl#dfe3e2', r=.003, lm=0)
    k.lathe([(.152, .836), (.157, .855), (.160, 1.105), (.164, 1.112)], 'h3soft#aab6d4', 34); k.lathe([(.157, .845), (.158, .990)], 'h3soft#7f8db4', 34); k.lathe([(.060, .90), (.066, 1.00), (.058, 1.045), (.030, 1.062), (1e-4, 1.066)], 'pl#e6eaee', 22); k.lathe([(.105, .840), (.108, .900), (1e-4, .902)], 'pl#5a6272', 24); k.lathe([(.158, .988), (.1635, .993), (.1635, 1.004), (.158, 1.009)], 'pl#6a78b0', 34); k.tube([(.163 * math.cos(a), 1.112, .163 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 33)[:-1]], .0035, 'pl#8f9cc4', n=5, closed=True)
    n = 25; q = np.linspace(0, -2 * np.pi, n); P = np.r_[[[0, .930, .1635]], [(.034 * math.cos(a), .930 + .036 * math.sin(a), .1625) for a in q]]; k.add(P, np.tile([0, 0, 1], (n + 1, 1)), P[:, :2], [[0, 2 + i, 1 + i] for i in range(n - 1)], 'gl#e8ecf0', lm=0); k.box(-.024, .930, .1637, .024, .946, .1640, 'gl#c03028', lm=0); k.box(-.024, .912, .1637, .024, .926, .1640, 'gl#2f58a8', lm=0)
    with k.at(-.060, 1.055, -.175, rx=78): k.lathe([(.150, -.012), (.157, .0), (.150, .016), (.100, .030), (.040, .037), (1e-4, .038)], 'pl#e6eadf', 34); k.lathe([(.018, .036), (.020, .048), (1e-4, .054)], 'pl#e6eadf', 14); k.disc(.150, -.010, 'pl#d2d6cc', 34, up=False)
    k.solid((-.18, 0, -.16), (.18, 1.2, .18))
def ceil_(k):
    c = 'mint#93d0b2'
    with k.at(1.94, 0, 2.41):
        k.lathe([(.050, H - .001), (.055, H - .045), (.040, H - .066), (.016, H - .072)][::-1], c, 20); k.cyl((0, H - .27, 0), (0, H - .05, 0), .012, c, n=10, caps=False); k.lathe([(1e-4, H - .405), (.040, H - .403), (.070, H - .392), (.104, H - .365), (.108, H - .345), (.108, H - .310), (.070, H - .270), (.030, H - .258), (.014, H - .250)], c, 30, sharp=(4, 5)); k.lathe([(.1085, H - .345), (.110, H - .340), (.1085, H - .335)], 'steel', 30)
        for i in range(3):
            a = i * 2 * math.pi / 3 + .5; ca, sa = math.cos(a), math.sin(a); f = lambda r, w, y: (r * ca - w * sa, y, r * sa + w * ca); k.net(np.array([[f(r, w * (.050 + .024 * min(1, (r - .16) / .3)) * (1 if r < .60 else .80), H - .334 + w * .013 - (.006 * (1 - w * w))) for w in (-1, -.5, 0, .5, 1)] for r in (.16, .28, .42, .55, .60, .625)]), c, two=True, thick=.003); p, q = f(.09, 0, H - .340), f(.20, 0, H - .333); beam(k, p, q, .040, .006, 'steel'); [k.cyl(np.array(f(r, s * .012, H - .333)), np.array(f(r, s * .012, H - .328)), .005, 'steel', n=7) for r in (.175, .195) for s in (-1, 1)]
# ─────────────────────────────────────────────── the floor of that evening
def party(k):
    """newspapers spread out, the cake, a game in its box, sweets, jellies and fruit; balloons and the rubber deer beyond: each where the pictures have it, the floor laid flat (rays.py)"""
    for i, (x, z, ry, half, w_, d_) in enumerate(((1.71, 1.665, -2, 0, .80, .57), (2.330, 1.430, 8, 1, .60, .57), (2.270, 1.985, 92, 0, .80, .57), (1.730, 2.200, 3, 1, .80, .57), (1.930, 2.560, -4, 0, .80, .50))): sheetof(k, x, z, ry, half, .0010 + i * .0016, 61 + i, w_, d_, 1. if i else 1.5)
    y = .0095
    with k.at(1.845, y, 2.050, ry=-7): cake(k)
    with k.at(1.300, .001, 2.010, ry=-5): toybox(k)
    for x, z, ry, n, w_, h_, t, s, dy in ((1.655, 1.735, 12, 'back', .185, .255, .066, 1, 0), (1.600, 2.330, 32, 'ring', .190, .262, .070, 2, 0), (1.480, 2.520, -24, 'ring', .185, .255, .066, 3, 0), (2.205, 1.690, -52, 'chips', .185, .250, .064, 4, 0), (2.300, 2.520, 24, 'corn', .180, .245, .062, 5, 0), (1.765, 2.560, 76, 'back', .180, .250, .062, 6, 0)):
        with k.at(x, y + dy, z, ry=ry): packet(k, w_, h_, t, n, s)
    for i, (x, z, ry, n) in enumerate(((1.905, 1.770, 20, 'cake1'), (1.755, 2.330, -40, 'cake2'), (2.255, 1.860, 65, 'cake1'), (1.930, 2.385, 12, 'cake1'), (2.130, 2.370, -70, 'cake2'), (2.420, 2.080, 40, 'cake2'))):
        with k.at(x, y, z, ry=ry): packet(k, .135, .085, .028, n, 20 + i, fin=.008, nu=14, nv=12)
    jellies(k, ((1.830, 1.795, 11, .036), (1.605, 1.960, 8, .034), (1.985, 1.870, 6, .024), (1.700, 1.880, 6, .030), (2.060, 2.240, 6, .036), (1.640, 2.130, 5, .024)))
    with k.at(2.085, y, 1.830): melon(k)
    with k.at(2.170, y, 2.100): paperplate(k, .118); [(k.X.append(k.X[-1] @ np.array([[1, 0, 0, .062 * math.cos(a) * q], [0, 1, 0, .030 + (.044 if q < .5 else 0)], [0, 0, 1, .062 * math.sin(a) * q], [0, 0, 0, 1.]])), persimmon(k, .034, int(a * 100) + 3), k.X.pop()) for a, q in ((0, 1.), (1.05, 1.), (2.1, 1.), (3.14, 1.), (4.2, 1.), (5.24, 1.), (.5, .42), (2.6, .42))]
    with k.at(1.520, y, 2.720, ry=30): slices(k)
    for i in range(4):
        with k.at(2.440 + .002 * i, y + i * .0035, 1.780 - .002 * i, ry=i * 9): paperplate(k, .112)
    with k.at(2.440, y + .016, 1.785, ry=35): [k.box(-.004 + i * .007, .002 + i * .002, -.075, .002 + i * .007, .004 + i * .002, .080, 'pl#eceae0', r=.001, lm=0) for i in range(4)]
    with k.at(2.03, .0, .82): sack(k, .30, .24, .165, 'h3film#d07f9c', 51, 40, 20, crumple=.045)
    # two balloons by the unit's foot (032), the deer by the armchair (044-048)
    with k.at(1.075, .128, .900, ry=30, rz=62): balloon(k, .118, 'ffffff', 'h3balloon')
    with k.at(.850, .126, .985, ry=-40, rz=-70): balloon(k, .116, 'd8548c')
    with k.at(1.175, 0, 2.780, ry=-42): deer(k)
# ─────────────────────────────────────────────── the room behind, a step up (2/10/2010: 050-054, 058, 059)
def fridge(k):
    """a grey refrigerator of two doors, pictures of fruit stuck on it, a globe on its top; its front to -z (toward the living room)"""
    c = 'me#80878c'; W_, H_, D_ = .55, 1.50, .60
    with k.at(W_, 0, 0, ry=180):                                      # (turned: x runs from its hinge at the west, its front to +z at 0)
        k.box(0, .03, -D_, W_, H_, -.035, 'pl#5c6267', r=.010, lm=30); k.box(.02, 0, -D_ + .03, W_ - .02, .05, -.06, 'pl#26282b', lm=0); k.box(.006, .035, -.040, W_ - .006, .135, -.012, 'pl#454a4f', r=.004, lm=0); [k.box(.05 + i * .045, .055, -.012, .07 + i * .045, .115, -.0105, 'pl#2d3134', lm=0) for i in range(10)]
        for y0, y1 in ((.150, 1.075), (1.090, H_ - .004)):
            q = stadium(.003, y0, W_ - .003, y1, .016, 3); field(k, q, [(0, -.040), (0, -.006), (.003, .004), (.010, .010), (.022, .0125)], c, lm=70); k.box(W_ - .040, (y1 - .34 if y0 < 1 else y0 + .03), .012, W_ - .014, (y1 - .06 if y0 < 1 else y0 + .20), .026, 'pl#4a5055', r=.005, lm=0)
        k.box(.003, 1.0755, -.040, W_ - .003, 1.0895, -.012, 'pl#2b2e31', lm=0); z = .0130                                 # pictures cut out and stuck on: a dish of fruit below, a pale sheet above
        for n_, x0, y0, x1, y1, sh in (('fruit', .052, .285, .452, .985, 1), ('cool', .052, 1.135, .420, 1.470, 0)):              # each cut like a sail: straight above and along the hinge, bowed from the other corner down
            t = np.linspace(0, np.pi / 2, 15); q = [(x0, y0), *[(x0 + (x1 - x0) * math.sin(a) ** .92, y1 - (y1 - y0) * math.cos(a) ** .80 * (1 if sh else .96)) for a in t[1:]], (x0, y1)]; q = np.array(q); u0, v0 = uvof(n_)[0]; u1, v1 = uvof(n_)[2]; U = np.c_[u0 + (q[:, 0] - x0) / (x1 - x0) * (u1 - u0), v0 + (q[:, 1] - y0) / (y1 - y0) * (v1 - v0)]
            m_ = len(q); c0 = q.mean(0); T_i = [[i, (i + 1) % m_, m_] for i in range(m_)]; k.add(np.c_[np.r_[q, [c0]], np.full(m_ + 1, z)], np.tile([0, 0, 1], (m_ + 1, 1)), np.r_[U, [U.mean(0)]], T_i, 'h3gloss', np.r_[q, [c0]], 70)
    with k.at(.30, H_, .27, ry=200): globe(k, .125)
    with k.at(.12, H_, .33): box(k, .16, .10, .20, 'c8b890'); box(k, .13, .05, .16, '4a6a8a', y=.1005)
    k.solid((0, 0, 0), (W_, H_, D_))
def backpack(k):
    """a school bag, red and black, white piping in two bows, a mesh pocket at its side (050, 052)"""
    n, m = 34, 22; u, v = np.meshgrid(np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 1, m + 1)); prof_ = np.interp(v, (0, .05, .2, .5, .8, .93, 1), (.80, .97, 1.03, 1.0, .88, .62, .10)); sq = lambda c, p: np.sign(c) * np.abs(c) ** p; P = np.stack([.165 * prof_ * sq(np.cos(u), .62), .47 * np.interp(v, (0, .9, .97, 1), (0, .93, .99, 1.)), -.095 * prof_ * sq(np.sin(u), .62)], 2); P = P + film(P, 3, .014, (9, 30), 8)[..., None] * [1, 0, 1]; P[:, -1] = P[:, 0]; k.net(P, 'cl#17181c')
    # the front: a red shield bulging forward, a dark tongue down its middle, a pocket below
    def bulge(out, d, z0, mat, n=18, seed=1): t = np.array(out); c = t.mean(0); rows = [(c + (t - c) * q) for q in np.linspace(1, 0, 7)]; zz = [z0 + d * (1 - q ** 3.2) for q in np.linspace(1, 0, 7)]; P = np.array([np.c_[np.r_[r, r[:1]], np.full(len(r) + 1, z)] for r, z in zip(rows, zz)]); k.net(P, mat)
    sh = curve([(-.118, .20), (.0, .175), (.118, .20), (.128, .30), (.100, .40), (.050, .445), (-.050, .445), (-.100, .40), (-.128, .30), (-.118, .20)], 4)[:-1]; bulge(sh, .030, .092, 'cl#b01c26'); tg = curve([(-.030, .20), (.030, .20), (.050, .32), (.034, .43), (-.034, .43), (-.050, .32), (-.030, .20)], 4)[:-1]; bulge(tg, .012, .1225, 'cl#1d1e23')
    pk = curve([(-.128, .035), (.0, .02), (.128, .035), (.134, .11), (.122, .185), (.0, .205), (-.122, .185), (-.134, .11), (-.128, .035)], 4)[:-1]; bulge(pk, .036, .096, 'cl#8f1a22'); [stem(k, [(s * .062, .185, .134), (s * .088, .28, .130), (s * .070, .37, .124), (s * .034, .435, .112)], .0042, 'cl#e4e6e6', 5, 6) for s in (-1, 1)]; k.box(-.018, .395, .134, .018, .420, .139, 'gl#c9cccc', r=.002, lm=0)
    [k.box(-.060 + .004 * i, .150 - i * .016, .1335 - abs(i - 2) * .0008, .060 - .004 * i, .156 - i * .016, .1345, 'mt#e6d8d4', lm=0) for i in range(5)]; [k.box(x, .046, .131, x + .012, .046 + h, .1335, 'mt#e6d8d4', lm=0) for x, h in ((-.030, .020), (-.012, .030), (.006, .022), (.024, .016))]
    stem(k, [(-.035, .47, -.02), (-.020, .515, -.02), (.020, .515, -.02), (.035, .47, -.02)], .0095, 'cl#1c1d22', 4, 7); [stem(k, [(s * .06, .45, -.07), (s * .10, .30, -.125), (s * .10, .12, -.105)], .012, 'cl#1c1d22', 4, 7) for s in (-1, 1)]; k.net(np.array([[(.155 + .030 * math.sin(math.pi * b) , .05 + .17 * a, .06 - .12 * b) for b in np.linspace(0, 1, 7)] for a in (0, .5, 1)]), 'cl#2b2d33', two=True); k.solid((-.17, 0, -.12), (.17, .5, .14))
def pedfan(k, yaw=0):
    """the standing fan of grey plastic: a broad domed foot, a thick stem (050, 052)"""
    c = 'pl#6c757b'; k.lathe([(.188, 0), (.192, .008), (.186, .022), (.150, .050), (.085, .086), (.062, .110)], c, 36); k.lathe([(.055, .10), (.052, .40), (.047, .62), (.050, .64), (.050, .665), (.030, .672)], c, 24, sharp=(3,)); k.lathe([(.0555, .108), (.058, .118), (.0545, .130)], 'pl#5a6268', 24); k.cyl((0, .665, 0), (0, .86, 0), .0135, 'chrome', n=12, caps=False); k.box(-.038, .845, -.045, .038, .955, .035, c, r=.014, lm=0); [k.cyl((-.016 + i * .016, .945, .030), (-.016 + i * .016, .945, .042), .006, 'pl#d8dcdc', n=8) for i in range(3)]
    with k.at(0, 1.02, .03, ry=yaw, rx=3): fanhead(k, .20, '9aa3a8', '8fb0bc', '6c757b', wires=44, back='6c757b')
    k.solid((-.18, 0, -.18), (.18, 1.2, .18))
def schoolchair(k):
    """a school chair of white steel tube, its height set by holes in the legs, seat and back of blue plastic (051, 054)"""
    t = 'pl#ccd3d8'; b = 'gl#1d4ea6'
    for s in (-1, 1):
        x = s * .190; k.box(x - .017, .004, -.215, x + .017, .034, .215, t, r=.006, lm=0); [k.box(x - .0195, 0, q - .024, x + .0195, .0365, q + .024, 'pl#17181b', r=.004, lm=0) for q in (-.200, .200)]; k.box(x - .017, .034, -.045, x + .017, .270, .020, t, r=.004, lm=0); k.box(x - .013, .20, -.038, x + .013, .435, .013, 'pl#dfe5e8', r=.003, lm=0)
        for y in np.arange(.215, .41, .034): [k.cyl((x + e * .0131, y, -.012), (x + e * .0136, y, -.012), .0042, 'dark', n=7) for e in (-1, 1)]
        k.box(x - .013, .420, -.19, x + .013, .440, .15, t, r=.004, lm=0)
    k.cyl((-.19, .095, -.012), (.19, .095, -.012), .0135, t, n=12)
    # the back's hoop of round tube, the plate of the back held in it, a hole to grasp
    P = curve([(-.172, .438, -.150), (-.172, .50, -.196), (-.170, .62, -.214), (-.166, .76, -.232), (-.140, .815, -.240), (0, .825, -.242), (.140, .815, -.240), (.166, .76, -.232), (.170, .62, -.214), (.172, .50, -.196), (.172, .438, -.150)], 4); k.tube(P, .0112, t, n=9)
    u, v = np.meshgrid(np.linspace(-1, 1, 13), np.linspace(-1, 1, 9))
    top = np.stack([.186 * u * (1 - .08 * v ** 4), .4545 - .012 * np.exp(-((v - .15) / .6) ** 2) * (1 - u ** 2) - .022 * np.clip((-v - .72) / .28, 0, 1) ** 1.6, .000 - .200 * v * (1 - .06 * u ** 4)], 2); k.net(top, b); k.net((top - [0, .013, 0])[::-1], 'pl#173f88'); rim = np.r_[top[0], top[1:, -1], top[-1, ::-1][1:], top[::-1, 0][1:]]; k.net(np.stack([rim - [0, .013, 0], rim]), b, lm=0)
    with k.at(0, .690, -.203, rx=-7.5):
        o = stadium(-.176, -.095, .176, .120, .040); hl = stadium(-.045, .070, .045, .094, .0115); bend = lambda x: -.018 * (x / .176) ** 2 * -1
        for z, sg in ((.010, 1), (-.002, -1)):
            with k.at(m=np.eye(4) if sg > 0 else np.array([[-1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1.]])): holed(k, o, hl, z if sg > 0 else -z, b, lambda p: p, 40)
        q = np.array(o + o[:1]); k.net(np.array([[(x, y, z) for x, y in q] for z in (-.002, .010)]), b, lm=0); lining(k, hl, -.002, .010, b)
    k.solid((-.21, 0, -.24), (.21, .8, .21))
def matress(k, w, d, h, mat='h3plaid', seed=1):
    """a slab of foam in a checked cover: soft edges, a seam round its rim, a hollow where someone sat"""
    g = R(seed); nu, nv = 26, 16; u, v = np.meshgrid(np.linspace(-1, 1, nu + 1), np.linspace(-1, 1, nv + 1)); e = np.clip(1 - np.maximum(np.abs(u) ** 14, np.abs(v) ** 14), 0, 1) ** .55; dip = .014 * np.exp(-(((u - .2) / .4) ** 2 + (v / .5) ** 2)); y = h - .016 * (1 - e) - dip * e + film(np.stack([u * w / 2, 0 * u, v * d / 2], 2), seed, .006, (4, 13), 6) * e; P = np.stack([u * w / 2, y, -v * d / 2], 2); k.net(P, mat, uv=np.stack([u * w / 2 + 3, v * d / 2 + 3], 2), lm=60)
    r = np.r_[P[0], P[1:, -1], P[-1, ::-1][1:], P[::-1, 0][1:]]; c = r * [1, 0, 1]; nn = nrm(c * [1 / w, 0, 1 / d]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]); rows = [r * [1, 0, 1] - nn * .004 + [0, .0, 0], r * [1, 0, 1] + nn * .010 + [0, h * .22, 0], r * [1, 0, 1] + nn * .013 + [0, h * .55, 0], r + nn * .005 - [0, .006, 0], r]; V = (0, .03, .06, .09, .1); k.net(np.array(rows), mat, uv=np.array([np.c_[L, np.full(len(L), q * h * 10)] for q in V]), lm=40)
    k.tube([(x, y_ - .004, z) for (x, y_, z), n_ in zip(r[::2] + nn[::2] * .006, nn)], .0035, 'cl#c9b08c', n=5, closed=True); k.solid((-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def backroom(k):
    y = ST; w = 'h3set'
    with k.at(2.94, y, 5.82): fridge(k)
    # her bed along the partition: a dark board on its side, the mat of split bamboo in its brown band; pillow, sheet, clothes put down (051, 054)
    a, b, z0, z1 = .03, 2.0, P1 + .02, 6.22; k.box(a, y, z1 - .035, b, y + .42, z1, w, r=.007, grain='x'); k.box(b - .035, y, z0, b, y + .42, z1 - .035, w, r=.007, grain='z'); k.box(a, y + .33, z0, b - .035, y + .38, z1 - .035, 'pine', lm=10); k.box(a + .01, y + .38, z0 + .01, b - .040, y + .394, z1 - .040, 'h3mat', r=.003, lm=60); k.box(a, y + .06, z0 - .012, b, y + .82, z0 + .018, w, r=.006, grain='x', lm=30); k.solid((a, 0, z0), (b, .6, z1))
    with k.at(.36, y + .394, 5.14, ry=86): pillow(k, .56, .38, .13, 'h3redfl', 16)
    with k.at(.34, y + .394, 5.78, ry=94): pillow(k, .54, .36, .12, 'cl#d9dfe2', 16)
    with k.at(1.42, y + .394, 5.20, ry=4): folded(k, .56, .44, .10, 'cl#a9c0cc', 3, 61)
    with k.at(1.10, y + .394, 5.92, ry=22): lump(k, .40, .28, .10, 'cl#dfe6e6', 64, 30)
    with k.at(1.62, y + .394, 5.93, ry=-14): lump(k, .30, .22, .055, 'cl#7fb2c6', 65, 26)
    # the folding mattress on the floor below the window: its two halves, the far one doubled (051, 054)
    with k.at(1.86, y, 7.46): matress(k, 1.76, .76, .150, seed=4)
    with k.at(1.86, y, 6.69): matress(k, 1.76, .77, .086, seed=5)
    with k.at(1.42, y + .148, 7.36, ry=20): lump(k, .30, .20, .045, 'cl#82cc3e', 62, 26, .8)
    with k.at(1.96, y + .148, 7.44, ry=-24): lump(k, .62, .30, .060, 'cl#d9407a', 63, 34, .9)
    with k.at(2.22, y + .084, 6.66, ry=40): lump(k, .34, .24, .050, 'h3sprig', 66, 26, .8)
    # by the west wall: papers, folders and exercise books in a white rack, the school chair before it, the red and black bag, the fan, a black travelling case with a yellow shirt on its handle (050, 052, 054)
    t = 'pl#dbe0e2'; [k.box(.03, y + h, 6.52, .36, y + h + .016, 7.24, t, r=.002, lm=24) for h in (.015, .40, .78)]; [k.box(q, y, z, q + .022, y + .795, z + .022, t, lm=0) for q in (.03, .338) for z in (6.52, 7.218)]; [k.box(.034, y + h, z, .356, y + h + .014, z + .012, t, lm=0) for h in (.20, .58) for z in (6.525, 7.223)]
    cs = ('f0f0ec', '3a7a4a', 'd8322c', '3a5a9a', 'e8e6e0', 'e8c23a', 'c8ccd2', '8a4a8a', 'f0eeea', '2f6a5a', 'c86a2a')
    for h, s in ((.031, 1), (.416, 2)):
        for i in range(3):
            with k.at(.20, y + h, 6.665 + i * .225, ry=90): papers(k, .20, .29, .235 + .045 * ((i + s) % 3), 17, 70 + i + s * 10, cs)
        with k.at(.21, y + h + .30, 6.88 + .1 * s, ry=95): papers(k, .24, .32, .030, 3, 91 + s, ('cfe0e6', 'e6eef0', '5a8a9a'))
    with k.at(.30, y + .796, 7.20, ry=90): bookrow(k, .60, .21, .15, 77, .08)
    with k.at(.70, y, 6.94, ry=84): schoolchair(k)
    with k.at(.53, y, 6.41, ry=72, rx=-7): backpack(k)
    with k.at(.94, y, 6.13 + .27): pedfan(k, 128)
    with k.at(.235, y, 7.60):
        k.box(-.135, .035, -.245, .135, .665, .245, 'cl#1c1d21', r=.030, lm=30); [k.box(-.139, .10 + i * .19, -.200, .139, .112 + i * .19, .200, 'cl#26272c', r=.003, lm=0) for i in range(3)]; k.box(.100, .12, -.17, .150, .50, .17, 'cl#202126', r=.014, lm=0); [k.cyl((s * .108 - .012, .030, z), (s * .108 + .012, .030, z), .028, 'pl#141416', n=12) for s in (-1, 1) for z in (-.205, .205)]; stem(k, [(-.02, .665, -.07), (-.02, .690, -.05), (-.02, .690, .05), (-.02, .665, .07)], .010, 'pl#17181b', 4, 7); k.solid((-.14, 0, -.25), (.14, .7, .25))
        u, v = np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 17)); s_ = np.interp(v, (0, .40, .50, 1), (.42, .02, -.03, -.42)); P = np.stack([.156 + .010 * np.sin(u * 13) + .012 * np.sin(v * 5 + u * 4) - np.clip(v - .58, 0, 1) * .9 * .22, .675 - np.abs(v - .55) * .95 + .03 * np.sin(u * 8), -.13 + u * .26 + .02 * np.sin(v * 7)], 2); P[..., 0] = np.where(v > .55, .150 - (v - .55) * .55, P[..., 0]); P[..., 1] = np.where(v > .55, .672 + .006 * np.sin(u * 11), .672 - (.55 - v) * .80); k.net(P[:, ::-1], 'cl#dcd59a', two=True, thick=.002)
    with k.at(1.30, 2.42, B1, ry=180): tubelamp(k, 1.24, 0, 'tubep')
    wire(k, [(1.05, 2.45, B1 - .012), (.6, 2.62, B1 - .010), (.03, 2.66, B1 - .012), (.012, 2.66, 7.0), (.012, 2.63, 5.4), (.012, 2.66, P1 + .02)], 'e4e6e0', .004)
    with k.at(2.02, 1.42, P1): switch(k, .12, .075, 2)
    # the sliding window of white aluminium: a broad frame, four sashes in two tracks, dark rubber round the panes (053)
    x0, y0, x1, y1 = SW; al = 'aluw'; z = B1 + .05
    for a, b, c, d in ((x0, y0, x1, y0 + .038), (x0, y1 - .038, x1, y1), (x0, y0, x0 + .038, y1), (x1 - .038, y0, x1, y1)): k.box(a, b, z - .040, c, d, z + .040, al, r=.003, lm=12)
    [k.box(x0 + .038, y0 + .038, z + q - .002, x1 - .038, y0 + .048, z + q + .002, al, lm=0) for q in (-.028, 0, .028)]; k.box(x0 - .03, y0 - .020, B1 - .030, x1 + .03, y0 + .002, B1 + .02, 'concrete#d6d4ca', r=.004, lm=30); n = 4; pw = (x1 - x0 - .076) / n
    for i in range(n):
        a = x0 + .038 + i * pw; zz = z - .014 if i in (1, 2) else z + .014; q0, q1, h0, h1 = a - .006, a + pw + .006, y0 + .044, y1 - .040; [k.box(*q, al, r=.0025, lm=0) for q in ((q0, h0, zz - .012, q0 + .046, h1, zz + .012), (q1 - .046, h0, zz - .012, q1, h1, zz + .012), (q0 + .046, h0, zz - .012, q1 - .046, h0 + .056, zz + .012), (q0 + .046, h1 - .046, zz - .012, q1 - .046, h1, zz + .012))]; f = (q0 + .046, h0 + .056, q1 - .046, h1 - .046); [k.box(*q, 'pl#23262a', lm=0) for q in ((f[0], f[1], zz - .006, f[0] + .004, f[3], zz + .006), (f[2] - .004, f[1], zz - .006, f[2], f[3], zz + .006), (f[0], f[1], zz - .006, f[2], f[1] + .004, zz + .006), (f[0], f[3] - .004, zz - .006, f[2], f[3], zz + .006))]
        k.quad((f[2], f[1], zz), (f[0], f[1], zz), (f[0], f[3], zz), (f[2], f[3], zz), 'glass', lm=0); 
        if i in (1, 2): e = q0 + .023 if i == 1 else q1 - .023; k.box(e - .010, 1.30, zz - .022, e + .010, 1.40, zz - .012, 'pl#3a3e42', r=.003, lm=0)
    with k.at(.20, y1 - 1.62, B1 - .055): folds(k, .28, 1.66, 'cl#a9bf9f', 5, .026, 9); 
    k.cyl((.04, y1 + .045, B1 - .055), (2.62, y1 + .045, B1 - .055), .008, 'pl#d8dad6', n=8)
    x0, y0, x1, y1 = SD                                          # (the door stands open against the loggia's east wall: a guess, so that he can go out)
    [k.box(*q, al, r=.003, lm=0) for q in ((x0, y0, B1 + .01, x0 + .035, y1, B1 + .09), (x1 - .035, y0, B1 + .01, x1, y1, B1 + .09), (x0, y1 - .035, B1 + .01, x1, y1, B1 + .09))]; k.box(x0, y0 - .002, B1, x1, y0 + .012, L0, 'concrete#c4c1b6', lm=16)
    with k.at(x1 - .04, y0 + .014, L0 + .01 + x1 - x0, ry=88): w_, h_ = x1 - x0 - .02, y1 - y0 - .05; [k.box(*q, al, r=.003, lm=0) for q in ((0, 0, -.022, .075, h_, .022), (w_ - .075, 0, -.022, w_, h_, .022), (.075, 0, -.018, w_ - .075, .10, .018), (.075, h_ - .08, -.022, w_ - .075, h_, .022), (.075, .92, -.018, w_ - .075, .97, .018))]; k.box(.075, .10, -.006, w_ - .075, .92, .006, al, lm=14); [k.box(.075 + (i + .5) * (w_ - .15) / 6 - .002, .10, -.0085, .075 + (i + .5) * (w_ - .15) / 6 + .002, .92, .0085, 'pl#cfd3d2', lm=0) for i in range(6)]; k.box(.075, .97, -.004, w_ - .075, h_ - .08, .004, 'frost#c9d6d2', lm=14); k.box(.030, .98, -.052, .055, 1.10, -.022, 'steel', r=.004, lm=0); k.solid((0, 0, -.03), (w_, 2, .03))
# ─────────────────────────────────────────────── the loggia (053: a blue basin, a wire cage, washing on a line, bars; the rest is a guess)
def loggia(k):
    y = ST; w = 'h3wall#d2d4c4'; floor(k, 0, L0, W, L1, y, 'terracotta#c9a898', 24); ceiling(k, 0, L0, W, L1, H, 'ceil#d9d6cc'); wall(k, 'x', 0, L0, L1, y, H, 1, w); wall(k, 'x', W, L0, L1, y, H, -1, w); wall(k, 'z', L0, 0, W, y, H, 1, w, [SW, SD]); wall(k, 'z', L1, 0, W, y, y + .92, -1, w); k.box(0, y + .92, L1 - .05, W, y + .98, L1 + .14, 'concrete#b9b4a8', lm=16); k.box(0, y, L1 - .006, W, y + .10, L1, 'terracotta#b08d7c', lm=0)
    g = 'mt#6a665c'; [k.box(x, y + .98, L1 + .06, x + .013, H, L1 + .073, g, lm=0) for x in np.arange(.06, W, .125)]; [k.box(0, q, L1 + .055, W, q + .028, L1 + .062, g, lm=0) for q in (1.42, 2.05, H - .06)]
    for x in np.arange(.31, W, .50): [k.tube([(x + s * (.055 - .055 * math.cos(t)), 1.735 + .12 * math.sin(t) * (1 if s > 0 else -1), L1 + .066) for t in np.linspace(0, math.pi * 1.25, 11)], .0045, g, n=5, caps=False) for s in (-1, 1)]
    # the washing machine with its lid down, the blue basin on it (053: the basin stands level with the sill)
    with k.at(.42, y, 8.62):
        k.box(-.27, .03, -.27, .27, .80, .27, 'pl#dde1df', r=.018, lm=30); k.box(-.262, .80, -.262, .262, .84, .262, 'pl#c7ccca', r=.012, lm=0); k.box(-.20, .84, -.19, .20, .852, .14, 'gl#aab4b8', r=.006, lm=0); k.box(-.262, .84, -.262, .262, .888, -.200, 'pl#d2d6d4', r=.010, lm=0); [k.cyl((x, .862, -.200), (x, .862, -.184), .018, 'pl#8f979a', n=14) for x in (-.16, -.06, .06)]; [k.cyl((s * .22, 0, q), (s * .22, .035, q), .02, 'pl#26282a', n=8) for s in (-1, 1) for q in (-.22, .22)]; k.solid((-.27, 0, -.27), (.27, .85, .27))
        with k.at(.02, .852, .02): basin(k, .56, .42, .16, '3f9fb0')
    [k.box(x, y, 8.30, x + .018, y + 1.80, 8.318, 'pl#e6e9e7', lm=0) for x in (.80, 1.16)]; [k.box(x, y, 8.56, x + .018, y + 1.80, 8.578, 'pl#e6e9e7', lm=0) for x in (.80, 1.16)]                                   # a rack of white wire
    for h in (.30, .72, 1.14, 1.56): [k.cyl((.805, y + h, z), (1.172, y + h, z), .0028, 'pl#e6e9e7', n=5) for z in np.linspace(8.31, 8.57, 8)]; [k.cyl((x, y + h, 8.305), (x, y + h, 8.575), .004, 'pl#e6e9e7', n=5) for x in (.81, 1.168)]
    for h, n_, s in ((.30, 3, 5), (.72, 4, 6), (1.14, 3, 7)):
        q = R(s); [(k.X.append(k.X[-1] @ np.array([[1, 0, 0, .87 + i * .24 / n_ + .02], [0, 1, 0, y + h + .003], [0, 0, 1, 8.42 + q.uniform(-.05, .05)], [0, 0, 0, 1.]])), bottle(k, q.uniform(.16, .25), q.uniform(.026, .034), ('3a78b8', 'e8e4da', '3f9a5a', 'd8c23a', 'c8506a')[int(q.integers(5))], ('e4e6e6', 'd8322c', '2f5ab0')[int(q.integers(3))], .3), k.X.pop()) for i in range(n_)]
    k.cyl((.05, 2.36, 8.56), (W - .05, 2.36, 8.56), .006, 'steel', n=6); k.cyl((.05, 2.36, 8.86), (W - .05, 2.36, 8.86), .006, 'steel', n=6)
    for i, (x, z_, w_, h, c) in enumerate(((1.42, 8.56, .44, .64, 'e4e4de'), (1.92, 8.56, .40, .58, 'c9ccd2'), (2.34, 8.86, .30, .46, 'f0e0d0'), (1.66, 8.86, .42, .70, 'b9c8d8'), (.95, 8.86, .30, .52, 'e8c8c8'), (2.60, 8.56, .22, .40, 'd8e0d8'))):
        with k.at(x, 2.34 - h, z_, ry=(i * 7) % 11 - 5): shirt(k, w_, h, 'cl#' + c, 80 + i)
    from plants import bush
    for x, s, c in ((2.38, 1, 'a8603c'), (2.78, 2, 'c8c4b8'), (3.17, 3, 'a8603c')):
        with k.at(x, y, 8.90): k.lathe([(1e-3, 0), (.10, 0), (.13, .2), (.145, .205), (.145, .23), (.12, .23), (1e-3, .21)], 'mt#' + c, 16)
        bush(k, x - .17, 8.74, x + .17, 9.06, y + .25, (.42, .62, .36)[s - 1], 64, 'broad', .32, 90 + s)
    with k.at(1.62, y, 8.93): basin(k, .40, .30, .16, 'c8465a'); 
def shirt(k, w, h, mat, seed):
    """a shirt drying on its hanger: shoulders, sleeves hanging, soft folds"""
    g = R(seed); n, m = 18, 9; u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(0, 1, m + 1)); half = w / 2 * np.interp(v, (0, .72, .86, 1), (.86, .82, .92, .22)); a = .015 * np.sin(u * 7 + g.uniform(0, 6)) * (1 - v * .6) + .010 * np.sin(u * 13 + v * 2 + g.uniform(0, 6)); P = np.stack([u * half + .01 * np.sin(v * 5 + u * 3), v * h - .03 * u ** 2 * (v < .05), a], 2); k.net(P, mat, two=True, thick=.004)
    for s in (-1, 1): q = np.linspace(-1, 1, 5); r = np.linspace(0, 1, 5); L = h * .42; Q = np.array([[(s * (w * .44 + .05 * t + .014 * t * t) + .045 * p * (1 - .15 * t), h * .87 - L * t - (.028 * p * s), .012 * math.sin(p * 4 + t * 5 + seed) + .012) for p in q] for t in r[::-1]]); k.net(Q, mat, two=True, thick=.003)
    c = 'pl#3a6ab0'; k.tube([(-w * .40, h * .90, 0), (0, h + .015, 0), (w * .40, h * .90, 0)], .004, c, n=5); k.tube([(0, h + .015, 0), (0, h + .040, 0), (.014, h + .052, 0), (.022, h + .038, 0)], .003, c, n=5)
def outside(k):
    """what shows past the bars: the backs of the houses toward alley 34 and some leaves, as a plain far scene (a guess: which floor is not known)"""
    y0 = -7.; g = R(17)
    for x0, x1, z, h, c in ((-16, -6.5, 17, 1.0, 'c9b48a'), (-6, 1.5, 15.5, -.9, 'd6cfbe'), (2, 9, 18, 1.9, 'b9b4a4'), (9.5, 18, 16, .2, 'cfae86'), (-26, -16.5, 21, 2.6, 'a9a89c')):
        k.box(x0, y0, z, x1, h, z + 7, 'pa#' + c, lm=1.5, skip='y'); [k.box(x0, b - .12, z - .10, x1, b, z, 'pa#a8a294', lm=0) for b in np.arange(y0 + 3.1, h + .2, 3.1)]; k.box(x0 - .1, h, z - .15, x1 + .1, h + .12, z + 7, 'pa#8f8a7e', lm=1.5, skip='y')
        for a in np.arange(x0 + .8, x1 - 1.2, 2.3):
            for b in np.arange(y0 + 1.0, h - 1.4, 3.1): lit = g.random() < .30; k.box(a, b, z - .04, a + 1.1, b + 1.2, z, ('winlit' if lit else 'gl#39413f'), lm=0); k.box(a - .05, b - .06, z - .10, a + 1.15, b, z, 'pa#c8c4b8', lm=0); [k.box(q, b, z - .09, q + .03, b + 1.2, z - .06, 'mt#5a564c', lm=0) for q in np.arange(a + .05, a + 1.1, .24)]
        if h > 0: k.cyl(((x0 + x1) / 2, h + .12, z + 2), ((x0 + x1) / 2, h + 1.5, z + 2), .55, 'steel', n=18)
    k.quad((-40, y0, 40), (40, y0, 40), (40, y0, 9.5), (-40, y0, 9.5), 'concrete#6a675e', lm=1)
    from plants import bush
    bush(k, -4.5, 12.2, -1.5, 14.6, -3.2, 3.6, 420, 'broad', .8, 97); bush(k, 4.2, 12.6, 7., 15., -4.0, 3.4, 380, 'broad', .8, 98)
M['winlit'] = dict(color='#c8b890', rough=.5, emi=(1, .78, .45), lamp='win')
PARTS = (solids, shell, doors, hall, unit, ontheshelves, northwall, westside, corner, southside, eastside, ceil_, party, backroom, loggia, outside)
def home3():
    k = Kit(lm=48, seed=12)
    for f in PARTS:
        with k.tagged(f.__name__): f(k)
    return k
T_ = np.array([.93, 1.0, 1.03]); W_ = np.array([1., .74, .42]); LAMPS = dict(toi=dict(tube=T_ * .60, tubeb=T_ * .50, tubep=T_ * .30, win=W_ * .012), chieu=dict(tube=T_ * .60, tubeb=T_ * .50, tubep=T_ * .30), sang={})
def portals(): q = lambda c, u, v: [*c, *u, *v]; return [q((0, ST + .98, L1 + .12), (W, 0, 0), (0, H - ST - .98, 0)), q((HWIN[2], HWIN[1], HN - .09), (HWIN[0] - HWIN[2], 0, 0), (0, HWIN[3] - HWIN[1], 0))]
if __name__ == '__main__':
    k = home3(); m = k.done(); print(len(m['T']), 'triangles', len(m['P']), 'points', len(m['charts']), 'charts'); c = np.bincount(m['M']); print(sorted([(int(c[i]), n) for i, n in enumerate(m['mats'])])[-14:]); t = {}; [t.__setitem__(a, t.get(a, 0) + n) for a, n in k.tags]; print(t)
